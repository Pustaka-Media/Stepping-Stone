# -*- coding: utf-8 -*-
"""bab28_c13.py — Bab 13 Buku 28: Verifikasi Dua Jalur."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 verifikasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Verifying Gauss by Two Routes*."

BAB = bab(
    "Verifikasi Hasil: Dua Jalur Perhitungan yang Harus Sama",
    "Bab ini memeriksa hasil teorema dengan membandingkan jalur volume dan permukaannya.",
    "Tanpa pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.",
    s(
        "Menyusun dua jalur perhitungan",
        "Pembaca mampu menyusun kedua jalur, lalu membandingkan hasilnya.",
        ["Jalur permukaan per bagian", "Jalur volume dengan divergensi", "Contoh kubus satuan"],
        "Verifikasi disusun dengan menghitung jalur permukaan dan jalur volume secara terpisah. Kesamaan hasil kedua jalur menjadi bukti "
        "kecocokan perhitungan.",
        "Pertama hitung jalur permukaannya, lalu jalur volumenya, kemudian bandingkan hasilnya, misalnya kubus satuan.",
        "Contoh: medan ⟨x, y, z⟩ pada kubus satuan memberi 3 dari kedua jalur. Latihan: verifikasi medan ⟨2x, 2y, 2z⟩ pada kubus yang "
        "sama.",
        "Pembahasan tidak membahas verifikasi pada permukaan gabungan; contoh memakai bangun baku.",
        "Subbab ini memakai Subbab A Bab 11 dan Subbab A Bab 5.",
        "Membandingkan dua jalur yang sebenarnya memakai volume berbeda.",
        S1,
    ),
    s(
        "Memeriksa tanda dan orientasi",
        "Pembaca mampu memeriksa tanda, lalu melacak sumber perbedaannya.",
        ["Tanda dari arah normal", "Tanda dari batas volume", "Contoh dua orientasi"],
        "Perbedaan tanda antara kedua jalur biasanya berasal dari arah normal atau susunan batas volume. Keduanya diperiksa lebih dulu "
        "sebelum mencari penyebab lain.",
        "Pertama periksa arah normalnya, lalu susunan batasnya, kemudian bandingkan tandanya, misalnya dua orientasi berbeda.",
        "Contoh: hasil 4π dan −4π menandakan normal yang mengarah ke dalam. Latihan: perbaiki hasil −12π pada medan radial.",
        "Pembahasan tidak membahas penyebab aljabar lain; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 10.",
        "Membuang tanda negatif tanpa melacak sumbernya.",
        S2,
    ),
    s(
        "Perbandingan dua jalur pada bangun bersegmen",
        "Pembaca mampu membandingkan hasil, lalu melacak selisih pada satu sisi bangun.",
        ["Bangun bersegmen dengan enam sisi", "Selisih hasil per sisi", "Contoh balok berukuran dua"],
        "Bangun bersegmen memudahkan pelacakan selisih karena tiap sisi dapat diperiksa sendiri. Selisih hasil biasanya berasal dari satu "
        "sisi yang normalnya terbalik.",
        "Pertama hitung jalur volumenya, lalu jalur permukaannya per sisi, kemudian cari sisi yang selisihnya berasal, misalnya balok "
        "berukuran dua.",
        "Contoh: balok berukuran dua dengan medan ⟨x, y, z⟩ memberi 24 pada kedua jalur. Latihan: lacak selisih 2 pada balok yang "
        "sama.",
        "Pembahasan tidak membahas bangun dengan sisi lengkung; contoh memakai balok.",
        "Subbab ini memakai Subbab A Bab 11 dan Subbab A Bab 9.",
        "Menjumlahkan sisi tanpa mencocokkannya satu per satu dengan jalur volume.",
        S3,
    ),
    s(
        "Pemeriksaan melalui taksiran volume dan luas",
        "Pembaca mampu menaksir hasil, lalu memakai taksiran sebagai batas pemeriksaan.",
        ["Batas hasil dari divergensi terbesar", "Perbandingan dengan luas permukaan", "Contoh bangun baku"],
        "Hasil kedua jalur diperiksa dengan taksiran kasar dari divergensi terbesar dan volume bangunnya. Taksiran itu menolak hasil yang "
        "jauh menyimpang.",
        "Pertama taksir batas atasnya, lalu bandingkan dengan hasil, kemudian periksa ulang bila melampaui batas, misalnya bangun baku.",
        "Contoh: divergensi 3 pada volume 8 memberi batas atas 24 sehingga hasil 6 masih wajar. Latihan: periksa hasil 30 pada data yang "
        "sama.",
        "Pembahasan tidak membahas taksiran galat relatif; perbandingan memakai batas atas saja.",
        "Subbab ini memakai Subbab A dan taksiran Bab 5.",
        "Menerima hasil yang melampaui batas atas tanpa memeriksa normalnya.",
        S1,
    ),
    s(
        "Kasus batas: verifikasi yang cocok secara kebetulan",
        "Pembaca mampu mengenali kecocokan palsu, lalu menambah pemeriksaan ketiga.",
        ["Divergensi nol pada sebagian volume", "Pemeriksaan pada bagian lebih kecil", "Contoh volume terbagi"],
        "Kecocokan dua jalur dapat terjadi secara kebetulan bila divergensinya nol pada sebagian volume. Pemeriksaan pada bagian yang "
        "meragukan memunculkan kekeliruan yang tersisa.",
        "Pertama hitung kedua jalur, lalu ulangi pada bagian lebih kecil, kemudian bandingkan hasilnya, misalnya volume terbagi.",
        "Contoh: volume yang dibagi dua memberi hasil sama pada kedua jalur meski salah pada satu bagian. Latihan: periksa bagian "
        "atasnya secara terpisah.",
        "Pembahasan tidak membahas pemeriksaan menyeluruh; pemeriksaan tambahan dilakukan pada bagian yang meragukan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian verifikasi.",
        "Berhenti pada satu kecocokan tanpa memeriksa bagian yang divergensinya nol.",
        S2,
    ),
)
