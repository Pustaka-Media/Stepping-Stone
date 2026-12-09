# -*- coding: utf-8 -*-
"""bab31_c11.py — Bab 11 Buku 31: Latihan Menentukan Radius dan Interval Konvergensi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 soal latihan radius dan interval."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, himpunan latihan radius dan interval."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal latihan interval konvergensi."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal radius bertingkat."

BAB = bab(
    "Latihan Menentukan Radius dan Interval Konvergensi",
    "Bab ini menghimpun latihan penentuan radius dan interval konvergensi dengan berbagai bentuk koefisien, disertai "
    "pemeriksaan titik ujung.",
    "Setiap latihan menuntut dua langkah lengkap: penentuan radius dan pemeriksaan kedua titik ujung. Jawaban yang hanya "
    "menyebut radius dianggap belum selesai.",
    s(
        "Latihan koefisien berbentuk pangkat",
        "Pembaca mampu menentukan radius deret dengan koefisien berbentuk pangkat tetap.",
        ["Koefisien a^k", "Radius 1/|a|", "Pemeriksaan ujung"],
        "Pada koefisien berbentuk a^k, uji akar memberi L = |a| sehingga radiusnya 1/|a|. Titik ujungnya tetap harus "
        "diperiksa karena suku umumnya belum tentu menuju nol.",
        "Tentukan a, hitung radiusnya, tulis selang terbuka, lalu periksa kedua titik ujungnya.",
        "Contoh: ∑ (x/3)^k memiliki radius 3 dan divergen di kedua titik ujung. Latihan: tentukan interval "
        "∑ k (x/2)^k.",
        "Pembahasan tidak memakai koefisien dengan pangkat bergantung pada k; kasus itu memakai uji rasio.",
        "Subbab ini merangkum Bab 2 dan Bab 3 dalam bentuk soal.",
        "Berhenti pada radius tanpa memeriksa kedua titik ujungnya.",
        S2,
    ),
    s(
        "Latihan koefisien berfaktorial",
        "Pembaca mampu menentukan radius deret dengan koefisien berfaktorial lewat uji rasio.",
        ["Nisbah koefisien", "Radius tak hingga atau nol", "Kesimpulan lengkap"],
        "Koefisien berfaktorial biasanya memberi radius tak hingga bila berada di penyebut, dan radius nol bila berada di "
        "pembilang. Kasus radius tak hingga tidak memerlukan pemeriksaan titik ujung.",
        "Susun nisbah koefisiennya, hitung L, tentukan radiusnya, lalu periksa apakah titik ujung masih perlu diperiksa.",
        "Contoh: ∑ x^k/k! memiliki radius tak hingga sehingga intervalnya seluruh garis real. Latihan: tentukan radius "
        "∑ (2k)! x^k.",
        "Pembahasan tidak menuntut perhitungan faktorial yang besar; pembatalan faktor sudah cukup.",
        "Subbab ini merangkum Bab 2 Subbab D dalam bentuk soal.",
        "Memeriksa titik ujung pada deret beradius tak hingga padahal tidak ada titik ujung.",
        S1,
    ),
    s(
        "Latihan deret berpusat bukan nol",
        "Pembaca mampu menentukan interval deret yang pusatnya bukan nol dan menuliskannya dalam notasi selang.",
        ["Bentuk (x − a)^k", "Selang bergeser", "Pemeriksaan ujung"],
        "Pada deret berpusat di a, selangnya bergeser menjadi (a − R, a + R). Titik ujungnya menjadi a − R dan a + R, "
        "bukan −R dan R.",
        "Tentukan pusat dan radius, tulis selang bergesernya, lalu periksa kedua titik ujung barunya.",
        "Contoh: ∑ (x − 2)^k/k memiliki radius 1 dan interval [1, 3). Latihan: tentukan interval ∑ (x + 1)^k/k².",
        "Pembahasan tidak memakai pusat yang bukan bilangan bulat; contoh dibatasi pada pusat bulat.",
        "Subbab ini merangkum Bab 3 dan Bab 8 dalam bentuk soal.",
        "Memakai titik ujung −R dan R padahal pusatnya bukan nol.",
        S3,
    ),
    s(
        "Latihan substitusi dan penggeseran",
        "Pembaca mampu menangani deret yang memerlukan substitusi sebelum penentuan radius.",
        ["Substitusi u", "Radius baru", "Kembali ke x"],
        "Deret dengan bentuk pangkat tergeser atau berskala lebih mudah diselesaikan setelah substitusi. Radiusnya "
        "dihitung dalam u lalu diterjemahkan kembali ke x.",
        "Tentukan substitusi, hitung radius dalam u, terjemahkan ke x, lalu periksa titik ujungnya.",
        "Contoh: ∑ (2x − 1)^k setelah substitusi u = 2x − 1 memberi radius 1/2. Latihan: tentukan interval "
        "∑ (3x + 2)^k.",
        "Pembahasan tidak memakai substitusi tak linear; hanya substitusi linear yang dibahas.",
        "Subbab ini merangkum Bab 8 dalam bentuk soal.",
        "Menerjemahkan radius ke x tanpa membagi dengan faktor skala.",
        S4,
    ),
    s(
        "Latihan menulis jawaban lengkap",
        "Pembaca mampu menuliskan jawaban radius dan interval dalam bentuk yang dapat diperiksa.",
        ["Pusat dan radius", "Interval dengan notasi tepat", "Alasan titik ujung"],
        "Jawaban lengkap memuat pusat, radius, interval dengan notasi selang yang tepat, dan alasan konvergensi di tiap "
        "titik ujung. Bentuk ini memudahkan pemeriksaan ulang.",
        "Tulis pusat, radius, interval, lalu alasan tiap titik ujung beserta uji yang dipakai.",
        "Contoh: 'pusat 0, radius 1, interval [−1, 1), ujung kiri konvergen lewat uji kebergantian'. Latihan: tulis "
        "jawaban lengkap untuk ∑ x^k/k³.",
        "Pembahasan tidak mengatur urutan penulisan secara baku; kelengkapan unsurnya yang menjadi acuan.",
        "Subbab ini menutup Bab 11 dan menjadi bekal operasi deret Bab 12.",
        "Menuliskan interval tanpa alasan titik ujung sehingga jawabannya tidak dapat diperiksa.",
        S2,
    ),
)
