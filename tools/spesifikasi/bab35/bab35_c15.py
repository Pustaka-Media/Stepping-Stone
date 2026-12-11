# -*- coding: utf-8 -*-
"""bab35_c15.py — Bab 15 Buku 35: Analisis Dimensi dan Kesesuaian Model PDB."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan satuan pada model diferensial."
S2 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, pemeriksaan satuan pada model tangki."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 satuan pada model pertumbuhan."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, pemeriksaan dimensi pada persamaan diferensial."

BAB = bab(
    "Analisis Dimensi dan Kesesuaian Model PDB",
    "Bab ini memakai satuan sebagai alat pemeriksaan: memastikan kedua ruas sepadan, menebak satuan tetapan, dan menolak "
    "model yang suku-sukunya tidak sejenis.",
    "Pembahasan dibatasi pada pemeriksaan satuan dasar. Penurunan besaran tak berdimensi secara lengkap tidak dibahas di sini.",
    s(
        "Kesepadanan satuan pada kedua ruas",
        "Pembaca mampu memeriksa kesepadanan satuan kedua ruas persamaan diferensial.",
        ["Satuan ruas kiri", "Satuan tiap suku", "Penolakan model"],
        "Ruas kiri persamaan diferensial memiliki satuan besaran dibagi satuan waktu, sehingga setiap suku di ruas kanan harus "
        "memiliki satuan yang sama. Suku yang tidak sepadan menandakan model keliru.",
        "Tulis satuan ruas kiri, tulis satuan tiap suku kanan, bandingkan, lalu tolak model yang tidak sepadan.",
        "Contoh: pada Q' = 6 − 0,03Q, ruas kiri bersatuan gram per menit, dan suku 6 serta 0,03Q juga gram per menit. Latihan: "
        "periksa satuan model pendinginan.",
        "Pembahasan tidak membahas sistem satuan selain yang dipakai pada contoh; satuan dasar dianggap cukup.",
        "Subbab ini melanjutkan pemeriksaan satuan Bab 2 dan menjadi alat utama bab ini.",
        "Menjumlahkan suku bersatuan berbeda karena angkanya dianggap cukup.",
        S2,
    ),
    s(
        "Menebak satuan tetapan dari model",
        "Pembaca mampu menebak satuan tetapan laju dari bentuk persamaannya.",
        ["Tetapan laju", "Satuan waktu terbalik", "Tetapan pada model logistik"],
        "Tetapan laju pada model eksponensial bersatuan satu per waktu, sedangkan tetapan pembatas pada model logistik "
        "bersatuan satu per besaran per waktu. Satuan itu dapat ditebak dari kesepadanan ruas.",
        "Tulis persamaan, susun kesepadanan satuan, lalu selesaikan satuan tetapan yang belum diketahui.",
        "Contoh: pada y' = ky dengan y bersatuan gram, k harus bersatuan satu per detik. Latihan: tentukan satuan k pada "
        "persamaan pendinginan.",
        "Pembahasan tidak membahas tetapan yang bergantung pada beberapa besaran; satu tetapan dipakai per model.",
        "Subbab ini melanjutkan Subbab A dan menjadi kegunaan praktis analisis dimensi.",
        "Menganggap tetapan laju tak bersatuan sehingga hasil akhirnya tidak dapat ditafsirkan.",
        S1,
    ),
    s(
        "Skala waktu dan besaran khas",
        "Pembaca mampu menentukan skala waktu khas dari tetapan model.",
        ["Kebalikan tetapan", "Tafsiran waktu", "Perbandingan dengan data"],
        "Kebalikan tetapan laju memberi skala waktu khas proses itu, yaitu waktu yang diperlukan untuk perubahan berarti. "
        "Skala waktu membantu menilai kewajaran tetapan hasil penyesuaian data.",
        "Hitung kebalikan tetapan, tafsirkan sebagai waktu perubahan berarti, lalu bandingkan dengan selang pengamatan.",
        "Contoh: tetapan 0,03 per menit memberi skala waktu sekitar 33 menit, sedangkan waktu paruh Q terhadap keseimbangannya sekitar 23,1 menit. Latihan: "
        "tentukan skala waktu untuk tetapan 0,2 per jam.",
        "Pembahasan tidak membahas skala waktu pada model tak linear secara formal; tetapan linear dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi tafsiran praktis.",
        "Menganggap tetapan kecil selalu berarti proses cepat tanpa menghitung kebalikannya.",
        S4,
    ),
    s(
        "Menolak model yang tidak sepadan",
        "Pembaca mampu menolak model yang gagal pemeriksaan satuan sebelum menghitung.",
        ["Pemeriksaan awal", "Penghematan kerja", "Perbaikan model"],
        "Pemeriksaan satuan dilakukan sebelum penyelesaian karena model yang tidak sepadan pasti salah. Penolakan awal "
        "menghemat pekerjaan dan memusatkan perhatian pada formulasi.",
        "Periksa satuan, tolak model yang gagal, perbaiki formulasi, lalu periksa kembali sebelum menyelesaikan.",
        "Model yang menambahkan laju aliran langsung ke massa zat tanpa mengalikan konsentrasi gagal pemeriksaan satuan. "
        "Latihan: perbaiki satu model yang gagal.",
        "Pembahasan tidak membahas model yang lolos pemeriksaan satuan namun tetap salah secara fisis; hal itu menjadi "
        "batas analisis dimensi.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi kebiasaan kerja.",
        "Menyelesaikan model yang jelas tidak sepadan lalu membuang hasilnya setelah menghabiskan waktu.",
        S2,
    ),
    s(
        "Batas analisis dimensi",
        "Pembaca mampu menjelaskan hal yang tidak dapat dipastikan oleh analisis dimensi.",
        ["Kesepadanan bukan kebenaran", "Tetapan tetap bebas", "Perlu data"],
        "Analisis dimensi hanya memastikan kesepadanan satuan, bukan kebenaran model. Model yang sepadan masih dapat salah "
        "karena tetapan dan bentuk hubungannya keliru.",
        "Periksa satuan, lalu periksa kebenaran bentuk hubungan dengan data atau penalaran fisis.",
        "Model pertumbuhan linear dan eksponensial keduanya sepadan satuannya, tetapi hanya satu yang sesuai data. Latihan: "
        "sebutkan satu model sepadan yang tetap salah.",
        "Pembahasan tidak membahas uji kecocokan data secara rinci; pemberian contoh yang ditekankan.",
        "Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16.",
        "Menyimpulkan model benar hanya karena satuannya sepadan.",
        S3,
    ),
)
