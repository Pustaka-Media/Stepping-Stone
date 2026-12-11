# -*- coding: utf-8 -*-
"""bab38_c12.py — Bab 12 Buku 38: Menilai dan Menguji Apakah Solusi Benar-Benar Meminimumkan."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Second Variation*, syarat perlu dan cukup untuk minimum."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pemeriksaan minimum."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 uji turunan kedua."
S4 = "Paul's Online Math Notes, *Calculus — Second Derivative Test*, uji turunan kedua sebagai pembanding."

BAB = bab(
    "Menilai dan Menguji Apakah Solusi Benar-Benar Meminimumkan",
    "Bab ini mengantar pemeriksaan variasi kedua sebagai syarat minimum yang lebih kuat, sekaligus membedakan minimum, "
    "maksimum, dan titik stasioner yang bukan keduanya.",
    "Pembahasan bersifat pengantar. Penurunan syarat cukup secara menyeluruh tidak dilakukan, dan istilah titik pelana dipakai "
    "tanpa menyebutnya titik belok fungsional.",
    s(
        "Mengapa syarat perlu belum cukup",
        "Pembaca mampu menjelaskan mengapa persamaan Euler-Lagrange belum menjamin minimum.",
        ["Syarat perlu", "Titik stasioner", "Kemungkinan maksimum"],
        "Persamaan Euler-Lagrange hanya menyatakan bahwa nilai fungsionalnya stasioner. Keadaan itu dapat berupa minimum, "
        "maksimum, atau titik pelana sehingga jawabannya masih perlu diuji.",
        "Periksa pemenuhan persamaannya, tandai bahwa syaratnya hanya perlu, lalu lanjutkan ke pemeriksaan tambahan.",
        "Contoh: fungsi yang memenuhi persamaan Euler-Lagrange dapat memberi nilai fungsional terbesar, bukan terkecil. Latihan: "
        "berikan satu contoh pembanding sederhana.",
        "Pembahasan tidak membahas bukti formal syarat cukup; pengantarnya yang dipakai.",
        "Subbab ini melanjutkan persamaan Euler-Lagrange Bab 4 dan menjadi alasan bab ini.",
        "Menyimpulkan minimum hanya karena persamaan Euler-Lagrange terpenuhi.",
        S1,
    ),
    s(
        "Variasi kedua",
        "Pembaca mampu menjelaskan gagasan variasi kedua.",
        ["Turunan kedua fungsional", "Tanda", "Syarat minimum"],
        "Variasi kedua adalah turunan kedua nilai fungsional terhadap parameter variasi. Untuk minimum, variasi kedua harus "
        "bernilai positif untuk semua variasi yang lenyap di ujungnya.",
        "Susun nilai fungsionalnya sebagai fungsi parameter, turunkan dua kali, lalu periksa tandanya di parameter nol.",
        "Contoh: pembobot turunan kuadrat memberi variasi kedua yang selalu positif sehingga jawabannya minimum. Latihan: periksa "
        "tanda variasi kedua untuk pembobot dengan tanda berlawanan.",
        "Pembahasan tidak membahas penurunan rumus variasi kedua secara panjang; pemakaiannya yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat utama bab.",
        "Memeriksa tanda variasi pertama, padahal variasi pertama bernilai nol pada titik stasioner.",
        S2,
    ),
    s(
        "Membedakan minimum, maksimum, dan titik pelana",
        "Pembaca mampu membedakan tiga kemungkinan titik stasioner fungsional.",
        ["Tanda positif", "Tanda negatif", "Tanda berubah"],
        "Variasi kedua yang selalu positif menandakan minimum, selalu negatif menandakan maksimum, dan yang tandanya berubah "
        "menandakan titik pelana. Titik pelana tetap stasioner tetapi bukan ekstrem.",
        "Periksa tanda variasi keduanya, bandingkan dengan tiga kemungkinan, lalu simpulkan jenis titiknya.",
        "Contoh: pembobot yang memuat suku negatif dapat memberi variasi kedua bertanda berubah sehingga titiknya pelana. Latihan: "
        "golongkan titik untuk pembobot yang variasi keduanya nol di sebagian arah.",
        "Pembahasan tidak membahas kasus variasi kedua bernilai nol secara rinci; kasus tanda tegas dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi hasil pembedaan.",
        "Menyebut titik pelana sebagai titik belok fungsional sehingga istilahnya tercampur.",
        S3,
    ),
    s(
        "Contoh titik stasioner yang bukan minimum",
        "Pembaca mampu memberi contoh titik stasioner yang bukan minimum.",
        ["Contoh sederhana", "Perbandingan nilai", "Pelajaran"],
        "Contoh sederhana dapat disusun dari pembobot yang memuat selisih dua suku sehingga fungsionalnya dapat diperbesar dengan "
        "mengubah lintasan. Pada kasus semacam itu, persamaan Euler-Lagrange tetap terpenuhi tetapi jawabannya bukan minimum.",
        "Pilih pembobot semacam itu, selesaikan persamaan Euler-Lagrange, lalu bandingkan dengan kandidat lain yang lebih baik.",
        "Contoh: pembobot turunan kuadrat dikurangi fungsi kuadrat memberi fungsi sinus yang stasioner tetapi bukan minimum. "
        "Latihan: bandingkan nilainya dengan lintasan garis lurus.",
        "Pembahasan tidak membahas contoh yang lebih rumit; contoh pembanding sederhana dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi peringatan praktis.",
        "Menganggap setiap jawaban persamaan Euler-Lagrange adalah minimum.",
        S4,
    ),
    s(
        "Peran ujung dalam kestabilan jawaban",
        "Pembaca mampu menjelaskan pengaruh panjang selang pada sifat jawaban.",
        ["Panjang selang", "Perubahan tanda", "Contoh pembanding"],
        "Pada sebagian masalah, jawaban yang minimum untuk selang pendek berubah menjadi titik pelana untuk selang yang lebih "
        "panjang. Perubahan itu terjadi ketika variasi kedua berubah tanda.",
        "Periksa variasi kedua sebagai fungsi panjang selang, cari titik perubahan tandanya, lalu simpulkan batas keberlakuannya.",
        "Contoh: fungsi sinus dengan selang lebih panjang daripada satu periode memberi variasi kedua bertanda berubah. Latihan: "
        "tentukan panjang selang yang membuat tanda variasi keduanya berubah.",
        "Pembahasan tidak membahas analisis kestabilan secara menyeluruh; contoh perubahan tanda dipakai.",
        "Subbab ini melanjutkan Subbab B dan D serta menjadi catatan penting.",
        "Menganggap jawaban yang minimum pada satu selang selalu minimum pada selang lain.",
        S1,
    ),
    s(
        "Ringkasan pemeriksaan",
        "Pembaca mampu menyusun daftar periksa untuk menilai jawaban masalah variasi.",
        ["Syarat perlu", "Syarat cukup", "Pemeriksaan nilai"],
        "Daftar periksa memuat pemenuhan persamaan Euler-Lagrange, pemenuhan syarat batas, tanda variasi kedua, dan perbandingan "
        "nilai fungsional dengan kandidat lain. Keempat butir itu memberi gambaran yang lebih lengkap.",
        "Periksa keempat butir itu secara berurutan, lalu susun kesimpulan beserta batasnya.",
        "Contoh: jawaban yang memenuhi semua butir dapat disebut minimum pada kelas fungsi yang dibandingkan. Latihan: terapkan "
        "daftar ini pada jawaban Bab 7.",
        "Pembahasan tidak menjanjikan bukti menyeluruh; daftar periksa praktis dipakai.",
        "Subbab ini menutup Bab 12 dan menyambung ke masalah klasik Bab 13.",
        "Melewati pemeriksaan nilai karena jawabannya sudah memenuhi persamaan.",
        S2,
    ),
)
