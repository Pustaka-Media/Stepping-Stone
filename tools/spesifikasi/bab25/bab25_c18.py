# -*- coding: utf-8 -*-
"""bab25_c18.py — Bab 18 Buku 25: Studi Kasus Potensial dan Kerja."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 studi kasus potensial."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study with Potentials*."

BAB = bab(
    "Studi Kasus: Menghitung Potensial dan Kerja pada Model Fisika",
    "Bab ini menuntun analisis lengkap satu sistem gaya dari uji konservatif sampai energi potensialnya. Spesifikasi kasus: satu "
    "medan gaya bidang berkomponen polinomial dengan acuan energi yang ditetapkan pada soal.",
    "Kasus dibatasi pada medan gaya bidang konservatif berkomponen polinomial dan satu titik acuan energi yang sudah diberikan.",
    s(
        "Membaca model gaya kasus",
        "Pembaca mampu membaca model, lalu menyebutkan besaran yang akan dicari.",
        ["Komponen gaya kasus", "Besaran yang dicari", "Contoh F = ⟨3x², 2y⟩"],
        "Model kasus menyajikan medan gaya bidang dan satu titik acuan energi. Besaran yang dicari adalah potensial, kerja antara dua "
        "titik, dan energi potensial pada titik tertentu.",
        "Pertama tuliskan komponen gayanya, lalu catat acuan energinya, kemudian susun daftar besaran yang dicari, misalnya "
        "F = ⟨3x², 2y⟩.",
        "Contoh: model F = ⟨3x², 2y⟩ dengan acuan di (0, 0) meminta potensial dan kerja menuju (1, 2). Latihan: catat besaran yang "
        "dicari untuk model F = ⟨2x, 4y⟩.",
        "Pembahasan tidak membahas gaya yang bergantung waktu; model kasus tetap.",
        "Subbab ini memakai Subbab A Bab 1 dan kerja Buku 24 Bab 2.",
        "Melewati pencatatan acuan energi sehingga potensialnya tidak dapat ditetapkan.",
        S1,
    ),
    s(
        "Menguji sifat konservatif gaya kasus",
        "Pembaca mampu menjalankan uji, lalu menyimpulkan kelanjutan analisisnya.",
        ["Uji turunan silang", "Kesimpulan kelayakan potensial", "Contoh model kasus"],
        "Uji turunan silang menentukan apakah analisis dapat dilanjutkan ke pencarian potensial. Medan yang gagal uji dihentikan dan "
        "kerjanya dihitung langsung.",
        "Pertama hitung kedua turunan silangnya, lalu bandingkan, kemudian putuskan kelanjutannya, misalnya model kasus.",
        "Contoh: F = ⟨3x², 2y⟩ memiliki kedua turunan silang nol sehingga analisis dilanjutkan. Latihan: uji model "
        "F = ⟨3x², 2y + x⟩.",
        "Pembahasan tidak membahas uji curl pada kasus ruang; kasus dibatasi bidang.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab A.",
        "Melanjutkan pencarian potensial meski ujinya gagal.",
        S2,
    ),
    s(
        "Mencari potensial kasus",
        "Pembaca mampu mencari potensial, lalu menyesuaikannya dengan acuan energi.",
        ["Integrasi komponen pertama", "Penyesuaian konstanta acuan", "Contoh φ = x³ + y²"],
        "Potensial kasus dicari melalui integrasi bertahap lalu disesuaikan konstantanya agar bernilai nol di titik acuan. Langkah "
        "penyesuaian itu mengaitkan potensial matematis dengan energi kasus.",
        "Pertama integralkan komponen pertama, lalu tentukan fungsi sisanya, kemudian sesuaikan konstantanya, misalnya "
        "φ = x³ + y².",
        "Contoh: F = ⟨3x², 2y⟩ memberi potensial x³ + y² yang sudah nol di (0, 0). Latihan: cari potensial untuk acuan di (1, 0).",
        "Pembahasan tidak membahas pemilihan acuan yang tidak halus; acuan kasus selalu titik halus.",
        "Subbab ini memakai Subbab B dan prosedur Bab 6.",
        "Lupa menyesuaikan konstanta sehingga potensial tidak nol di titik acuan.",
        S3,
    ),
    s(
        "Menghitung kerja dan energi potensial kasus",
        "Pembaca mampu menghitung keduanya, lalu menafsirkan hasilnya.",
        ["Selisih potensial sebagai kerja", "Energi potensial pada satu titik", "Contoh kerja menuju (1, 2)"],
        "Kerja kasus dihitung sebagai selisih potensial, sedangkan energi potensial pada satu titik adalah nilai potensial di titik "
        "itu. Keduanya dipakai berdampingan dalam laporan kasus.",
        "Pertama hitung nilai potensial di kedua titik, lalu kurangkan untuk kerja, kemudian catat energi potensialnya, misalnya "
        "kerja menuju (1, 2).",
        "Contoh: potensial x³ + y² memberi kerja 1 + 4 = 5 menuju (1, 2) dan energi potensial 5 di titik itu. Latihan: hitung kerja "
        "menuju (2, 1).",
        "Pembahasan tidak membahas perubahan energi kinetik; tafsirannya dibatasi pada kerja dan energi potensial.",
        "Subbab ini memakai Subbab C dan Subbab A Bab 8.",
        "Menukar urutan pengurangan sehingga kerja menjadi negatif.",
        S1,
    ),
    s(
        "Laporan analisis kasus gaya",
        "Pembaca mampu menyusun laporan, lalu melengkapi kelima bagiannya.",
        ["Model, uji, potensial, kerja, verifikasi", "Pemeriksaan tiap bagian", "Contoh laporan lengkap"],
        "Laporan kasus memuat model gaya, hasil uji, potensial, kerja, dan verifikasi gradien. Kelima bagian itu diperiksa sebelum "
        "laporan ditutup.",
        "Pertama tuliskan modelnya, lalu hasil ujinya, kemudian potensial dan kerjanya, dan terakhir verifikasinya, misalnya laporan "
        "lengkap.",
        "Contoh: laporan memuat F = ⟨3x², 2y⟩, uji lolos, potensial x³ + y², kerja 5, dan verifikasi gradien. Latihan: susun laporan "
        "untuk model F = ⟨2x, 4y⟩.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup studi kasus buku ini.",
        "Melaporkan kerja tanpa verifikasi potensial sehingga kekeliruan tanda tidak terdeteksi.",
        S2,
    ),
)
