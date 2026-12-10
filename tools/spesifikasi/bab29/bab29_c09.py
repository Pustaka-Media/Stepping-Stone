# -*- coding: utf-8 -*-
"""bab29_c09.py — Bab 9 Buku 29: Pendahuluan Barisan Rekursif dan Pola Barisannya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan rekursif dan contoh Fibonacci."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 barisan yang didefinisikan secara rekursif."
S3 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian recursively defined sequences."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh iterasi titik tetap sederhana."

BAB = bab(
    "Pendahuluan Barisan Rekursif dan Pola Barisannya",
    "Bab ini memperkenalkan barisan yang didefinisikan lewat suku sebelumnya, menghitung suku-sukunya, lalu menebak "
    "perilaku jangka panjangnya.",
    "Pembahasan dibatasi pada barisan rekursif orde satu yang sederhana. Penyelesaian tertutup untuk barisan rekursif "
    "umum dan persamaan beda menjadi isi cabang lain.",
    s(
        "Bentuk rekursif dan syarat awal",
        "Pembaca mampu menuliskan barisan rekursif lengkap dengan syarat awalnya.",
        ["Rumus a_{n+1} dari a_n", "Syarat awal a_1", "Kecukupan data"],
        "Barisan rekursif menyatakan suku berikutnya sebagai fungsi suku sebelumnya. Tanpa syarat awal, barisan seperti "
        "ini tidak menentukan nilai apa pun.",
        "Tetapkan syarat awal, tulis rumus peralihannya, lalu hitung suku-suku berikut satu per satu.",
        "Contoh: a_1 = 2 dan a_{n+1} = 3a_n − 1 memberi 2; 5; 14; 41; ... Latihan: hitung empat suku pertama untuk "
        "b_1 = 1 dan b_{n+1} = b_n/2 + 1.",
        "Pembahasan tidak menuntut rumus tertutup; cukup nilai suku dan pola perilakunya.",
        "Subbab ini melanjutkan pola suku Bab 1 dan menjadi dasar Subbab B sampai E.",
        "Menuliskan rumus rekursif tanpa syarat awal sehingga barisannya tidak tertentu.",
        S1,
    ),
    s(
        "Iterasi: menghitung suku demi suku",
        "Pembaca mampu menghitung suku ke-n barisan rekursif secara berurutan tanpa melewatkan langkah.",
        ["Peralihan berurutan", "Tabel iterasi", "Pemeriksaan tiap langkah"],
        "Iterasi adalah pemakaian rumus peralihan berulang. Ketelitian pada setiap langkah penting karena galat satu "
        "langkah terbawa ke semua suku berikutnya.",
        "Susun tabel n dan a_n, hitung satu suku per baris, lalu periksa hasilnya dengan substitusi balik.",
        "Contoh: a_1 = 1 dan a_{n+1} = (a_n + 2)/2 memberi 1; 1,5; 1,75; 1,875; ... Latihan: iterasi lima langkah "
        "untuk c_1 = 4 dan c_{n+1} = √c_n.",
        "Pembahasan tidak membahas galat pembulatan secara rinci; hal itu menjadi isi Buku 33 Bab 14.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada pemeriksaan kestabilan di Bab 18.",
        "Menggunakan hasil suku lama karena tidak memperbarui nilai antar langkah.",
        S2,
    ),
    s(
        "Titik tetap dan arti limitnya",
        "Pembaca mampu menentukan titik tetap barisan rekursif dan menjelaskan hubungannya dengan nilai limit.",
        ["Persamaan L = f(L)", "Titik tetap sebagai calon limit", "Syarat tambahan"],
        "Titik tetap adalah nilai L yang memenuhi L = f(L), yaitu calon limit barisan rekursif a_{n+1} = f(a_n). "
        "Titik tetap baru menjadi limit bila barisannya memang konvergen ke sana.",
        "Tulis persamaan L = f(L), selesaikan, lalu periksa apakah barisannya mendekati titik tetap yang dipilih.",
        "Contoh: a_{n+1} = (a_n + 2)/2 memberi L = (L + 2)/2 sehingga L = 2, dan barisannya memang menuju 2. "
        "Latihan: cari titik tetap d_{n+1} = 0,5 d_n + 3.",
        "Pembahasan tidak membahas syarat cukup lewat turunan f; itu masuk Buku 33 Bab 4.",
        "Subbab ini melanjutkan Subbab B dan menjadi bekal nilai limit tanpa rumus tertutup pada Subbab D.",
        "Menyimpulkan titik tetap adalah limit tanpa memeriksa kekonvergenan barisannya.",
        S4,
    ),
    s(
        "Menentukan limit rekursif lewat titik tetap",
        "Pembaca mampu menentukan nilai limit barisan rekursif setelah keberadaan limitnya dijamin.",
        ["Jaminan keberadaan lebih dahulu", "Substitusi L ke rumus", "Pemilihan akar yang sah"],
        "Untuk menentukan nilai limit, keberadaan limit harus dijamin lebih dahulu, misalnya lewat teorema barisan "
        "monoton terbatas. Setelah itu nilai L dicari dari persamaan titik tetap.",
        "Tunjukkan kenaikan dan keterbatasan, tulis L = f(L), selesaikan, lalu buang akar yang tidak sesuai rentang suku.",
        "Contoh: a_1 = 1 dan a_{n+1} = √(2 + a_n) memberi L² = 2 + L sehingga L = 2 atau L = −1, dan yang sah L = 2. "
        "Latihan: tentukan limit b_1 = 2 dan b_{n+1} = √(6 + b_n).",
        "Pembahasan memakai teorema Bab 4 tanpa mengulang buktinya; pemilihan akar didasarkan pada tanda suku.",
        "Subbab ini melanjutkan Subbab C dan memakai teorema barisan monoton terbatas Bab 4 Subbab A.",
        "Mengambil akar negatif padahal semua suku barisannya positif.",
        S1,
    ),
    s(
        "Pola barisan rekursif klasik",
        "Pembaca mampu mengenali pola pada barisan rekursif terkenal dan menaksir pertumbuhannya.",
        ["Barisan Fibonacci", "Rasio suku berdekatan", "Pertumbuhan menyerupai geometri"],
        "Barisan Fibonacci a_1 = a_2 = 1 dan a_{n+1} = a_n + a_{n−1} tumbuh mengikuti pola geometri dengan rasio "
        "mendekati 1,618. Rasio suku berdekatan itulah yang konvergen, bukan suku-sukunya.",
        "Hitung beberapa suku, hitung rasio berdekatan, lalu amati arah rasio itu untuk n besar.",
        "Contoh: 1; 1; 2; 3; 5; 8; 13; 21 dengan rasio 1; 2; 1,5; 1,667; 1,6; 1,625; 1,615; ... Latihan: hitung lima "
        "rasio berikutnya dan bandingkan dengan 1,618.",
        "Pembahasan tidak menurunkan rumus Binet; cukup ditunjukkan pola rasionya.",
        "Subbab ini melengkapi Bab 9 dan menyiapkan pemeriksaan kekonvergenan pada Bab 12 serta studi kasus Bab 24.",
        "Menyimpulkan barisan Fibonacci konvergen padahal sukunya membesar tanpa batas.",
        S3,
    ),
)
