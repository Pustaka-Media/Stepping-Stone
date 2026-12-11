# -*- coding: utf-8 -*-
"""bab40_c04.py — Bab 4 Buku 40: Lintasan Parabola dan Model Proyektil."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.7 gerak proyektil."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan gerak parabola."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Projectile Motion*, lintasan parabola."
S4 = "Paul's Online Math Notes, *Calculus — Motion Problems*, contoh gerak proyektil."

BAB = bab(
    "Lintasan Parabola dan Model Proyektil",
    "Bab ini memodelkan lintasan parabola bukaan vertikal sebagai fungsi dan menerapkannya pada gerak proyektil tanpa hambatan "
    "udara.",
    "Pembahasan dibatasi pada gerak dua dimensi tanpa hambatan udara dan tanpa rotasi. Pengaruh angin hanya disebut sebagai "
    "batas model.",
    s(
        "Persamaan gerak dan lintasan parabola",
        "Pembaca mampu menurunkan persamaan lintasan proyektil berbentuk parabola.",
        ["Kecepatan awal", "Percepatan gravitasi", "Eliminasi waktu"],
        "Gerak proyektil memisah menjadi gerak mendatar berkecepatan tetap dan gerak tegak dipercepat gravitasi. Mengeliminasi "
        "waktu dari kedua persamaan memberi lintasan berbentuk parabola.",
        "Tulis kedua persamaan geraknya, eliminasi waktunya, lalu susun persamaan lintasannya.",
        "Contoh: kecepatan awal 20 dengan sudut 45 derajat dan gravitasi 9,8 memberi tinggi puncak sekitar 10,2041 dan jangkauan "
        "sekitar 40,8163. Latihan: hitung tinggi puncak untuk sudut 30 derajat.",
        "Pembahasan tidak membahas hambatan udara; gerak ideal dipakai.",
        "Subbab ini melanjutkan model sederhana Bab 3 dan menjadi inti model proyektil.",
        "Mengabaikan pemisahan gerak sehingga percepatan gravitasi dikenakan pada arah mendatar.",
        S3,
    ),
    s(
        "Tinggi puncak dan waktu terbang",
        "Pembaca mampu menghitung tinggi puncak dan waktu terbang proyektil.",
        ["Kecepatan tegak", "Waktu puncak", "Waktu total"],
        "Tinggi puncak dicapai ketika kecepatan tegaknya nol, dan waktu terbang pada bidang datar adalah dua kali waktu puncak. "
        "Keduanya dihitung dari komponen tegak kecepatan awal.",
        "Hitung komponen tegak kecepatannya, tentukan waktu puncaknya, lalu hitung tinggi dan waktu totalnya.",
        "Contoh: kecepatan tegak sekitar 14,1421 dengan gravitasi 9,8 memberi waktu puncak sekitar 1,4431 dan waktu terbang "
        "sekitar 2,8862. Latihan: hitung waktu terbang untuk kecepatan awal 30.",
        "Pembahasan tidak membahas peluncuran dari ketinggian awal; peluncuran dari tanah dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi besaran khas.",
        "Memakai waktu total sebagai waktu puncak sehingga tinggi yang dihitung menjadi salah.",
        S1,
    ),
    s(
        "Jangkauan dan pengaruh sudut",
        "Pembaca mampu menghitung jangkauan dan menjelaskan pengaruh sudut peluncuran.",
        ["Rumus jangkauan", "Sudut 45 derajat", "Sudut pasangan"],
        "Jangkauan pada bidang datar sebanding dengan sinus dua kali sudut peluncuran sehingga terbesar pada 45 derajat. Dua sudut "
        "yang berjumlah 90 derajat memberi jangkauan sama.",
        "Hitung jangkauannya dari komponen kecepatan, bandingkan beberapa sudut, lalu simpulkan pengaruhnya.",
        "Contoh: pada kecepatan awal 20, jangkauan 40,8163 tercapai pada 45 derajat, sedangkan 30 derajat hanya memberi sekitar "
        "35,3480. Latihan: hitung jangkauan untuk 60 derajat dan bandingkan.",
        "Pembahasan tidak membahas jangkauan pada medan miring; medan datar dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi tafsiran penting.",
        "Menyimpulkan sudut terbesar selalu memberi jangkauan terjauh.",
        S4,
    ),
    s(
        "Memilih parameter dari data lapangan",
        "Pembaca mampu menentukan parameter model dari data pengamatan sederhana.",
        ["Jangkauan terukur", "Tinggi terukur", "Perkiraan kecepatan awal"],
        "Parameter model dapat ditentukan dari data lapangan seperti jangkauan atau tinggi terukur. Nilai kecepatan awal yang "
        "diperoleh dari data itu biasanya berbeda dari nilai tercatat karena hambatan udara.",
        "Ukur jangkauannya, balik rumus jangkauan untuk memperoleh kecepatan awal, lalu bandingkan dengan nilai tercatat.",
        "Contoh: jangkauan terukur 40 dengan sudut 45 derajat memberi kecepatan awal sekitar 19,8, sedikit di bawah 20. Latihan: "
        "tentukan kecepatan awal dari jangkauan 25.",
        "Pembahasan tidak membahas pencocokan dengan banyak data; satu data dipakai.",
        "Subbab ini melanjutkan Subbab C dan menyiapkan verifikasi Bab 7.",
        "Menganggap selisih nilai tercatat dan nilai hasil hitungan sebagai kekeliruan hitung.",
        S2,
    ),
    s(
        "Batas model proyektil",
        "Pembaca mampu menyebutkan batas keberlakuan model proyektil.",
        ["Tanpa hambatan udara", "Benda titik", "Jarak terbatas"],
        "Model proyektil mengabaikan hambatan udara, menganggap benda sebagai titik, dan tidak memuat rotasi. Untuk jarak jauh dan "
        "benda ringan, penyimpangan model menjadi besar.",
        "Periksa jarak dan bentuk bendanya, periksa pengaruh angin, lalu tentukan apakah modelnya masih memadai.",
        "Contoh: bola ringan yang dilempar jauh menyimpang jauh dari lintasan parabola ideal. Latihan: sebutkan dua keadaan yang "
        "membuat model ini tidak memadai.",
        "Pembahasan tidak membahas model dengan hambatan udara; batasnya yang ditandai.",
        "Subbab ini menutup Bab 4 dan menyambung ke model biaya diskret Bab 5.",
        "Memakai model ideal untuk jarak sangat jauh tanpa peringatan.",
        S3,
    ),
)
