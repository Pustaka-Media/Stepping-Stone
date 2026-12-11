# -*- coding: utf-8 -*-
"""bab33_c09.py — Bab 9 Buku 33: Pendekatan Turunan melalui Selisih Terhingga."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 definisi turunan sebagai limit."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 selisih terhingga untuk taksiran turunan."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Differentiation*, selisih maju, mundur, dan tengah."
S4 = "Paul's Online Math Notes, *Calculus I — Derivatives*, tafsiran selisih hasil bagi sebagai turunan hampiran."

BAB = bab(
    "Pendekatan Turunan melalui Selisih Terhingga",
    "Bab ini menaksir turunan dengan hasil bagi selisih, membandingkan tiga bentuk selisih, dan menjelaskan sumber galat "
    "pada masing-masing bentuk.",
    "Pembahasan dibatasi pada turunan pertama di titik dalam. Turunan orde tinggi hanya disinggung pada satu contoh dan "
    "tidak diturunkan rumusnya.",
    s(
        "Turunan sebagai limit hasil bagi selisih",
        "Pembaca mampu menghubungkan definisi turunan dengan taksiran selisih berhingga.",
        ["Hasil bagi selisih", "Pemilihan h kecil", "Batas pemilihan h"],
        "Turunan didefinisikan sebagai limit hasil bagi selisih ketika h menuju nol. Dalam perhitungan, h tidak dapat "
        "dibuat nol sehingga hasil bagi itu menjadi taksiran.",
        "Tulis hasil bagi selisih, pilih h kecil, hitung nilainya, lalu bandingkan dengan turunan eksaknya bila diketahui.",
        "Contoh: untuk e^x di 0 dengan h = 0,1, hasil bagi selisih maju memberi 1,0517 sedangkan nilai eksaknya 1. Latihan: "
        "hitung dengan h = 0,01 dan bandingkan.",
        "Pembahasan tidak membahas turunan sebagai operator pada ruang fungsi; hanya nilai di satu titik.",
        "Subbab ini melanjutkan definisi turunan pada kalkulus dasar dan menjadi titik tolak bab ini.",
        "Menganggap h yang sangat kecil selalu memberi hasil paling baik.",
        S1,
    ),
    s(
        "Selisih maju dan selisih mundur",
        "Pembaca mampu menghitung taksiran turunan dengan selisih maju dan mundur.",
        ["Rumus maju", "Rumus mundur", "Perbedaan hasil"],
        "Selisih maju memakai titik di kanan, sedangkan selisih mundur memakai titik di kiri. Keduanya berorde satu, "
        "sehingga galatnya sebanding dengan h.",
        "Hitung nilai fungsi di dua titik berdekatan, susun selisihnya, bagi dengan jaraknya, lalu catat arah pemakaiannya.",
        "Contoh: pada e^x di 0 dengan h = 0,1, selisih maju memberi 1,0517 dan selisih mundur memberi 0,9516. Latihan: "
        "hitung keduanya di x = 1.",
        "Pembahasan tidak menurunkan rumus galat kedua selisih; orde galat dibaca dari pola hasil.",
        "Subbab ini melanjutkan Subbab A dan menjadi pembanding selisih tengah.",
        "Memakai rumus maju untuk titik di ujung kanan selang sehingga titik yang diperlukan berada di luar data.",
        S3,
    ),
    s(
        "Selisih tengah dan keunggulannya",
        "Pembaca mampu menjelaskan mengapa selisih tengah lebih teliti daripada selisih satu sisi.",
        ["Titik kiri dan kanan", "Penghapusan suku galat", "Orde dua"],
        "Selisih tengah memakai titik di kedua sisi sehingga suku galat berorde satu saling meniadakan. Akibatnya galatnya "
        "berorde dua dan menyusut jauh lebih cepat.",
        "Ambil dua titik simetris terhadap titik yang ditinjau, susun selisihnya, bagi dua jaraknya, lalu bandingkan dengan "
        "selisih satu sisi.",
        "Contoh: pada e^x di 0 dengan h = 0,1, selisih tengah memberi 1,00167, jauh lebih dekat ke 1 daripada 1,0517. "
        "Latihan: ulangi dengan h = 0,05.",
        "Pembahasan tidak menuntut penurunan deret Taylor yang menjelaskan orde dua; hasilnya dibandingkan lewat angka.",
        "Subbab ini melanjutkan Subbab B dan menjadi bentuk yang dianjurkan.",
        "Memakai selisih tengah di titik ujung selang yang salah satu sisinya tidak tersedia.",
        S3,
    ),
    s(
        "Pengaruh pemilihan h",
        "Pembaca mampu menunjukkan adanya h terbaik dan menjelaskan mengapa h terlalu kecil merugikan.",
        ["Perbaikan awal", "Pemburukan karena pembulatan", "Nilai h yang wajar"],
        "Memperkecil h memperbaiki galat pemotongan, tetapi memperbesar galat pembulatan karena selisih dua bilangan hampir "
        "sama. Akibatnya ada nilai h yang memberi hasil paling baik.",
        "Hitung taksiran pada beberapa h menurun, catat galatnya, lalu tentukan h dengan galat terkecil.",
        "Contoh: pada e^x di 0, h = 0,01 memberi galat 0,00502 pada selisih maju, sedangkan h = 0,001 memberi galat "
        "0,0005. Latihan: amati pola penyusutannya.",
        "Pembahasan tidak menghitung galat pembulatan secara mesin; gejala penurunan perbaikan yang dibahas.",
        "Subbab ini melanjutkan Subbab B dan C dan menjadi batas praktis bab ini.",
        "Memilih h sekecil mungkin tanpa memeriksa apakah hasilnya masih membaik.",
        S2,
    ),
    s(
        "Turunan orde dua secara ringkas",
        "Pembaca mampu menaksir turunan kedua dengan selisih tengah orde dua.",
        ["Rumus selisih kedua", "Pembagi h kuadrat", "Kegunaan praktis"],
        "Turunan kedua ditaksir dengan selisih nilai di kiri dan kanan dikurangi dua kali nilai di titik itu, dibagi "
        "kuadrat jarak. Rumus ini dipakai ketika turunan kedua hanya tersedia lewat data.",
        "Ambil tiga titik berjarak sama, susun kombinasinya, bagi dengan kuadrat jarak, lalu bandingkan dengan nilai eksak.",
        "Contoh: pada e^x di 0 dengan h = 0,1 diperoleh 1,00083, sedangkan nilai eksaknya 1. Latihan: hitung dengan h = "
        "0,05.",
        "Pembahasan tidak membahas turunan orde tiga dan seterusnya; hanya turunan kedua yang dicontohkan.",
        "Subbab ini melanjutkan Subbab C dan menutup rangkaian selisih terhingga.",
        "Membagi dengan h, bukan h kuadrat, sehingga hasilnya terlalu besar.",
        S4,
    ),
    s(
        "Menerapkan taksiran turunan pada data pengukuran",
        "Pembaca mampu menaksir laju perubahan dari tabel data pengukuran.",
        ["Data berjarak sama", "Titik ujung", "Tafsiran laju"],
        "Dari tabel data, laju perubahan ditaksir dengan selisih nilai dibagi jarak waktu. Di titik ujung hanya selisih "
        "satu sisi yang tersedia, sedangkan di titik dalam selisih tengah dapat dipakai.",
        "Susun tabel, pilih bentuk selisih sesuai posisi titik, hitung laju, lalu tafsirkan dalam satuan data.",
        "Contoh: suhu pada tiga waktu berjarak 2 menit memberi laju perubahan 0,5 derajat per menit di titik tengah. "
        "Latihan: hitung laju di titik ujung dengan selisih satu sisi.",
        "Pembahasan tidak membahas pemulusan data berderau; data dianggap cukup teliti.",
        "Subbab ini menutup Bab 9 dan menyambung ke interpolasi Bab 11.",
        "Memakai selisih tengah di titik ujung sehingga memerlukan data yang tidak ada.",
        S2,
    ),
)
