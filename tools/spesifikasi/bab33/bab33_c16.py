# -*- coding: utf-8 -*-
"""bab33_c16.py — Bab 16 Buku 33: Latihan Terpadu Pendekatan Akar dan Integral."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.8 dan §7.7 sebagai bahan latihan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.9 dan §3.6 soal gabungan metode akar dan integrasi."
S3 = "MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal campuran akar dan integral."
S4 = "Paul's Online Math Notes, *Calculus II — Approximating Integrals*, latihan berjenjang aturan trapesium dan Simpson."

BAB = bab(
    "Latihan Terpadu Pendekatan Akar dan Integral",
    "Bab ini menyatukan metode akar dan integrasi numerik dalam rangkaian soal berjenjang, dari yang langsung sampai yang "
    "menuntut pemilihan metode sendiri.",
    "Semua soal dikerjakan dengan perhitungan tangan atau tabel. Penyelesaian dituntut menyertakan batas galat, bukan hanya "
    "angka akhir.",
    s(
        "Soal akar dengan pemeriksaan tanda",
        "Pembaca mampu menyelesaikan soal akar yang menuntut pemeriksaan tanda sebelum iterasi.",
        ["Pemeriksaan tanda fungsi", "Pemilihan selang", "Iterasi terbatas"],
        "Soal jenis ini menuntut pemeriksaan tanda fungsi di beberapa titik agar selang pengapit akar diketahui. Setelah itu "
        "iterasi dijalankan dengan jumlah langkah terbatas.",
        "Hitung tanda fungsi di beberapa titik, tentukan selang pengapit, jalankan iterasi, lalu tulis hasilnya.",
        "Contoh: f(x) = x³ − x − 1 berganti tanda antara 1 dan 2, dan bagi dua 10 langkah memberi 1,3247. Latihan: "
        "lanjutkan tiga langkah lagi.",
        "Pembahasan tidak menuntut jumlah langkah minimum; yang dinilai ketepatan prosedur.",
        "Subbab ini melanjutkan metode akar Bab 2 sampai Bab 5 dalam bentuk latihan.",
        "Memilih selang tanpa memeriksa tanda sehingga akarnya tidak terkurung.",
        S3,
    ),
    s(
        "Soal integral dengan antiturunan yang tidak elementer",
        "Pembaca mampu memilih aturan integrasi yang sesuai untuk fungsi tanpa antiturunan elementer.",
        ["Pengenalan antiturunan", "Pilihan aturan", "Batas galat"],
        "Untuk fungsi tanpa antiturunan elementer, aturan integrasi dipilih berdasarkan kemulusan fungsi dan ketelitian yang "
        "diminta. Simpson dipilih bila fungsi mulus dan ketelitiannya tinggi.",
        "Periksa antiturunannya, pilih aturan, tentukan n dari batas galat, lalu hitung dan sajikan hasilnya.",
        "Contoh: ∫ dari 0 sampai 1 sin(x²) dx ditaksir dengan Simpson n = 4 memberi 0,30994. Latihan: hitung dengan n = 8.",
        "Pembahasan tidak membahas integral lipat; hanya integral tentu satu variabel.",
        "Subbab ini melanjutkan aturan integrasi Bab 6 dan Bab 7 dalam bentuk latihan.",
        "Memilih n tanpa memeriksa apakah batas galatnya memenuhi ketelitian yang diminta.",
        S1,
    ),
    s(
        "Soal gabungan: akar di dalam integral",
        "Pembaca mampu menyelesaikan soal yang menuntut akar lebih dahulu, lalu integrasi.",
        ["Akar sebagai batas integral", "Urutan pengerjaan", "Penyajian hasil"],
        "Soal gabungan menuntut akar ditentukan lebih dahulu karena menjadi batas integrasi. Setelah batasnya diketahui, "
        "integral ditaksir dengan aturan yang sesuai.",
        "Tentukan akarnya, pakai sebagai batas, pilih aturan integrasi, lalu hitung dan sajikan kedua hasil.",
        "Contoh: batas ∫ dari 0 sampai a e^{−x} dx dengan a akar x² − 2 = 0 adalah 1,41421, dan integralnya 0,75688. Latihan: "
        "hitung dengan a dari akar x³ − 2 = 0.",
        "Pembahasan tidak menuntut akar dengan ketelitian lebih tinggi daripada integralnya; ketelitian disetarakan.",
        "Subbab ini menggabungkan Bab 2 sampai Bab 8 dalam satu soal.",
        "Menghitung integral dengan batas yang masih berupa hampiran kasar tanpa memperbaruinya.",
        S2,
    ),
    s(
        "Soal perbandingan dua aturan integrasi",
        "Pembaca mampu membandingkan dua aturan integrasi pada soal yang sama dan menyimpulkan pilihannya.",
        ["Tabel dua aturan", "Selisih terhadap acuan", "Kesimpulan pilihan"],
        "Perbandingan menuntut tabel berisi hasil kedua aturan pada jumlah subselang sama, selisihnya terhadap acuan, dan "
        "kesimpulan aturan yang dipilih beserta alasannya.",
        "Susun tabel, hitung kedua taksiran, bandingkan terhadap acuan, lalu tulis kesimpulan beralasan.",
        "Contoh: pada ∫ dari 0 sampai 1 e^{−x²} dx, trapesium n = 4 memberi 0,742984 dan Simpson n = 4 memberi 0,746855 "
        "dengan acuan 0,746824. Latihan: ulangi dengan n = 8.",
        "Pembahasan tidak membahas uji statistik; perbandingan angka langsung dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan C serta melatih pengambilan keputusan.",
        "Membandingkan dua aturan dengan jumlah subselang berbeda tanpa menyebutkannya.",
        S4,
    ),
    s(
        "Soal mandiri: memilih metode untuk soal baru",
        "Pembaca mampu memilih sendiri metode untuk soal yang belum pernah dijumpai.",
        ["Pembacaan soal", "Pemilihan metode", "Pemeriksaan hasil"],
        "Soal mandiri menuntut pembacaan yang cermat untuk menentukan apakah yang dicari akar, integral, atau keduanya. "
        "Setelah itu metode dipilih dan hasilnya diperiksa dengan acuan sederhana.",
        "Baca soal, tandai besaran yang dicari, pilih metode, hitung, lalu periksa hasil dengan acuan atau taksiran kasar.",
        "Contoh: soal menanyakan luas daerah di bawah kurva dengan batas berupa akar, sehingga menuntut akar dan integral. "
        "Latihan: susun rencana penyelesaian tanpa menghitung.",
        "Pembahasan tidak menyediakan kunci jawaban tunggal; rencana penyelesaian yang dinilai.",
        "Subbab ini menutup Bab 16 dan menyambung ke latihan turunan dan interpolasi Bab 17.",
        "Mulai menghitung sebelum menandai besaran yang dicari sehingga metode terpilih keliru.",
        S3,
    ),
)
