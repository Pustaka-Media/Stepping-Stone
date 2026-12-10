# -*- coding: utf-8 -*-
"""bab36_c07.py — Bab 7 Buku 36: Metode Hapus dan Pengurangan Orde Lanjutan."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Reduction of Order*, pengurangan orde dengan substitusi peubah."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 pengurangan orde lanjutan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan persamaan yang tidak memuat y atau t."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Higher Order ODEs*, substitusi untuk menurunkan orde."

BAB = bab(
    "Metode Hapus dan Pengurangan Orde Lanjutan",
    "Bab ini melanjutkan teknik pengurangan orde pada dua keadaan: persamaan yang tidak memuat peubah tak bebas dan "
    "persamaan yang tidak memuat peubah bebas.",
    "Pembahasan dibatasi pada persamaan linear orde dua dan tiga yang dapat diturunkan ordenya dengan substitusi sederhana.",
    s(
        "Persamaan tanpa peubah tak bebas",
        "Pembaca mampu menurunkan orde persamaan yang tidak memuat y secara eksplisit.",
        ["Substitusi v = y′", "Orde turun satu", "Pengembalian peubah"],
        "Bila persamaan tidak memuat y, substitusi v = y' mengubahnya menjadi persamaan orde satu untuk v. Setelah v "
        "diperoleh, y didapat dengan integrasi.",
        "Substitusikan v = y', selesaikan persamaan untuk v, lalu integrasikan untuk memperoleh y.",
        "Contoh: y'' = 2t dapat diselesaikan dengan substitusi v = y' sehingga v = t² + c dan y = t³/3 + ct + d. Latihan: "
        "selesaikan y'' = e^{t}.",
        "Pembahasan tidak membahas persamaan yang memuat y secara tersamar; bentuk eksplisit dipakai.",
        "Subbab ini melanjutkan pengurangan orde Bab 1 dan menjadi kasus pertama bab ini.",
        "Mensubstitusikan v = y' tanpa menghapus suku y yang masih ada, sehingga persamaannya tidak lagi orde satu.",
        S3,
    ),
    s(
        "Persamaan tanpa peubah bebas",
        "Pembaca mampu menurunkan orde persamaan yang tidak memuat t secara eksplisit.",
        ["Substitusi v = y′", "Turunan berantai", "Persamaan orde satu"],
        "Bila persamaan tidak memuat t, substitusi v = y' dengan dv/dt = v dv/dy mengubahnya menjadi persamaan orde satu "
        "dalam v terhadap y.",
        "Substitusikan v dan turunannya, selesaikan persamaan dalam v dan y, lalu integrasikan untuk memperoleh y terhadap t.",
        "Contoh: y'' = y dapat ditulis v dv/dy = y sehingga v² = y² + c. Latihan: selesaikan persamaan itu untuk c = 0.",
        "Pembahasan tidak membahas pemilihan tanda akar secara rinci; tanda dipilih dari syarat awal.",
        "Subbab ini melanjutkan Subbab A dan menjadi kasus kedua bab ini.",
        "Menurunkan v terhadap t, bukan terhadap y, sehingga muncul dua peubah bebas sekaligus.",
        S4,
    ),
    s(
        "Rumus v dv/dy dan pemeriksaannya",
        "Pembaca mampu memakai rumus turunan berantai dengan benar dan memeriksanya.",
        ["Rumus turunan berantai", "Substitusi berurutan", "Pemeriksaan dimensi"],
        "Rumus y'' = v dv/dy berasal dari aturan rantai pada v yang bergantung pada y dan y bergantung pada t. Pemeriksaan "
        "rumus itu dilakukan dengan menurunkan kembali hasilnya.",
        "Tulis y'' = v dv/dy, substitusikan, selesaikan, lalu periksa dengan menurunkan hasilnya terhadap t.",
        "Contoh: v dv/dy = y memberi v² = y² + c, dan menurunkan hasil itu terhadap t mengembalikan persamaan asalnya. Latihan: "
        "periksa langkah serupa untuk y'' = −y.",
        "Pembahasan tidak membahas aturan rantai dari awal; pembaca dianggap sudah mengenalnya.",
        "Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan langkah.",
        "Menukar peran y dan t pada turunan berantai sehingga rumusnya terbalik.",
        S1,
    ),
    s(
        "Memilih substitusi yang tepat",
        "Pembaca mampu memilih substitusi berdasarkan peubah mana yang hilang.",
        ["Ketiadaan y", "Ketiadaan t", "Ketiadaan keduanya"],
        "Pilihan substitusi ditentukan oleh peubah yang hilang: tanpa y dipakai v = y', sedangkan tanpa t dipakai v = y' dengan "
        "turunan terhadap y. Bila keduanya hilang, persamaan sudah sangat sederhana.",
        "Periksa peubah yang hilang, pilih substitusi yang sesuai, lalu kerjakan sampai selesai.",
        "Contoh: y'' = 2t tidak memuat y sehingga dipakai v = y', sedangkan y'' = y tidak memuat t sehingga dipakai v dv/dy. "
        "Latihan: pilih substitusi untuk y'' = y'.",
        "Pembahasan tidak membahas persamaan yang kehilangan peubah setelah penggantian lain; dua kasus itu dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi patokan pilihan.",
        "Memakai substitusi yang sama untuk kedua kasus sehingga langkahnya menjadi berbelit.",
        S2,
    ),
    s(
        "Menerapkan pengurangan orde pada masalah nilai awal",
        "Pembaca mampu menyelesaikan masalah nilai awal lewat pengurangan orde.",
        ["Syarat awal pada v", "Pengembalian syarat", "Pemeriksaan hasil"],
        "Pengurangan orde mengubah syarat awal pada y menjadi syarat pada v. Syarat y'(t₀) menjadi nilai v(t₀), dan syarat "
        "y(t₀) dipakai setelah integrasi.",
        "Ubah syarat awal ke bentuk v, selesaikan, integrasikan, lalu terapkan syarat y dan periksa hasilnya.",
        "Contoh: y'' = 2t dengan y'(0) = 0 dan y(0) = 1 memberi y = t³/3 + 1. Latihan: selesaikan dengan y'(0) = 2.",
        "Pembahasan tidak membahas syarat awal di dua titik berbeda; satu titik dipakai.",
        "Subbab ini menutup Bab 7 dan menyambung ke persamaan Euler-Cauchy Bab 8.",
        "Menerapkan syarat y' pada persamaan untuk y sehingga konstantanya keliru.",
        S3,
    ),
)
