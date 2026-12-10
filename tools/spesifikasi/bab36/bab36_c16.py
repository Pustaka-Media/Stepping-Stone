# -*- coding: utf-8 -*-
"""bab36_c16.py — Bab 16 Buku 36: Latihan Terpadu Persamaan Karakteristik dan Solusi Khusus."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Practice Problems*, latihan gabungan homogen dan tak homogen."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 latihan campuran."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 latihan solusi khusus."
S4 = "MIT OpenCourseWare 18.03SC, *Problem Sets*, latihan persamaan karakteristik dengan gaya luar."

BAB = bab(
    "Latihan Terpadu Persamaan Karakteristik dan Solusi Khusus",
    "Bab ini menyatukan homogen, gaya khusus, dan syarat awal dalam satu rangkaian latihan yang menuntut penyelesaian "
    "lengkap beserta pemeriksaannya.",
    "Pembahasan dibatasi pada soal yang dapat diselesaikan dengan tangan dalam beberapa langkah. Soal yang menuntut "
    "perangkat lunak tidak dipakai.",
    s(
        "Alur penyelesaian lengkap",
        "Pembaca mampu menjalani alur penyelesaian lengkap secara berurutan.",
        ["Homogen dahulu", "Solusi khusus", "Syarat awal"],
        "Alur penyelesaian lengkap dimulai dari persamaan homogen, dilanjutkan solusi khusus, dan ditutup penerapan syarat "
        "awal. Urutan itu mencegah penerapan syarat awal pada solusi yang belum lengkap.",
        "Tulis persamaan homogen, tentukan solusi khususnya, jumlahkan, lalu terapkan syarat awal dan periksa.",
        "Contoh: y'' + y = 2 dengan y(0) = 0 dan y'(0) = 1 memberi y = 2 − 2 cos t + sin t. Latihan: kerjakan alur yang sama "
        "untuk y'' + y = 3.",
        "Pembahasan tidak membahas soal dengan gaya berubah; gaya tetap bentuknya.",
        "Subbab ini melanjutkan seluruh bab metode dan menjadi kerangka latihan.",
        "Menerapkan syarat awal sebelum solusi khusus ditentukan.",
        S1,
    ),
    s(
        "Latihan akar real dan gaya polinomial",
        "Pembaca mampu menyelesaikan soal dengan akar real dan gaya polinomial.",
        ["Akar berbeda", "Tebakan polinomial", "Pemeriksaan"],
        "Soal jenis ini menggabungkan akar real berbeda dengan tebakan polinomial lengkap. Penyelesaiannya diperiksa dengan "
        "mensubstitusikan hasil akhir ke persamaan aslinya.",
        "Tentukan akar, susun solusi homogen, tebak polinomial lengkap, cocokkan koefisien, lalu periksa hasilnya.",
        "Contoh: y'' − 4y' − 12y = 12t memberi y = c₁e^{−2t} + c₂e^{6t} − t + 1/3. Latihan: selesaikan untuk gaya 6t².",
        "Pembahasan tidak membahas gaya polinomial berderajat tinggi; derajat satu dan dua dipakai.",
        "Subbab ini melanjutkan koefisien tak tentu Bab 5 dan latihan Subbab A.",
        "Menebak At saja untuk gaya 12t sehingga suku konstantanya tidak tercakup.",
        S2,
    ),
    s(
        "Latihan akar kompleks dan gaya sinus",
        "Pembaca mampu menyelesaikan soal dengan akar kompleks dan gaya sinus tanpa resonansi.",
        ["Akar kompleks", "Pasangan sinus-kosinus", "Amplitudo hasil"],
        "Soal jenis ini menuntut penanganan akar kompleks pada solusi homogen dan tebakan berpasangan pada solusi khusus. "
        "Amplitudo solusi khusus dibaca dari koefisien yang diperoleh.",
        "Tentukan akar kompleksnya, tebak pasangan sinus-kosinus, cocokkan koefisien, lalu hitung amplitudonya.",
        "Contoh: y'' − 4y' − 12y = sin 2t memberi yₚ = −(1/20) sin 2t + (1/40) cos 2t dengan amplitudo sekitar 0,056. Latihan: "
        "kerjakan untuk gaya cos 2t.",
        "Pembahasan tidak membahas resonansi pada latihan ini; kasus itu ditangani terpisah.",
        "Subbab ini melanjutkan gaya trigonometri Bab 6 dan Latihan Subbab A.",
        "Menghitung amplitudo dari salah satu koefisien saja, padahal amplitudo gabungan keduanya.",
        S3,
    ),
    s(
        "Latihan resonansi dengan syarat awal",
        "Pembaca mampu menyelesaikan soal resonansi beserta syarat awalnya.",
        ["Pengali t", "Syarat awal", "Pertumbuhan amplitudo"],
        "Soal resonansi menuntut tebakan yang dikalikan t. Syarat awalnya menentukan konstanta pada solusi homogen, sedangkan "
        "pertumbuhan amplitudo berasal dari solusi khususnya.",
        "Kalikan tebakan dengan t, cocokkan koefisien, jumlahkan dengan solusi homogen, lalu terapkan syarat awal.",
        "Contoh: y'' + 4y = sin 2t memberi y = C₂ sin 2t + (C₁ − t/4) cos 2t. Latihan: terapkan y(0) = 1 dan y'(0) = 0.",
        "Pembahasan tidak membahas redaman sebagai pembatas; sistem tanpa redaman dipakai.",
        "Subbab ini melanjutkan resonansi Bab 11 dan Latihan Subbab A.",
        "Menganggap solusi khusus resonansi tetap beramplitudo konstan.",
        S4,
    ),
    s(
        "Latihan Euler-Cauchy dan syarat awal",
        "Pembaca mampu menyelesaikan soal Euler-Cauchy dengan syarat awal.",
        ["Akar indikatif", "Bentuk pangkat", "Selang jawaban"],
        "Soal Euler-Cauchy diselesaikan lewat persamaan indikatif, lalu syarat awal diterapkan pada bentuk pangkatnya. "
        "Jawabannya disajikan bersama selang x positif.",
        "Susun persamaan indikatif, tentukan akarnya, terapkan syarat awal, lalu sebutkan selangnya.",
        "Contoh: x²y'' + 2xy' − 2y = 0 memberi y = C₁/x² + C₂x. Latihan: terapkan y(1) = 1 dan y'(1) = 0.",
        "Pembahasan tidak membahas syarat awal di x negatif; selang positif dipakai.",
        "Subbab ini melanjutkan bentuk Euler-Cauchy Bab 8 dan Latihan Subbab A.",
        "Menerapkan syarat awal pada x = 0 yang justru titik singularnya.",
        S1,
    ),
    s(
        "Memeriksa jawaban latihan",
        "Pembaca mampu memeriksa jawaban latihan secara sistematis.",
        ["Substitusi balik", "Pemeriksaan syarat", "Pemeriksaan jumlah konstanta"],
        "Pemeriksaan sistematis mencakup tiga hal: substitusi balik ke persamaan, pemenuhan syarat awal, dan jumlah konstanta "
        "yang sesuai orde. Ketiga hal itu menangkap sebagian besar kekeliruan.",
        "Substitusikan jawaban, periksa syarat awalnya, hitung konstantanya, lalu telusuri bagian yang gagal.",
        "Contoh: jawaban y = 2 − 2 cos t + sin t memenuhi y(0) = 0 dan persamaannya. Latihan: periksa jawaban Latihan Subbab "
        "D dengan syarat awal yang diberikan.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 16 dan menyambung ke latihan aplikasi Bab 17.",
        "Memeriksa hanya syarat awal tanpa memeriksa persamaannya.",
        S2,
    ),
)
