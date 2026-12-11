# -*- coding: utf-8 -*-
"""bab24_c02.py — Bab 2 Buku 24: Tafsir Kerja."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 kerja."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 kerja sepanjang lintasan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Work Integrals*."

BAB = bab(
    "Tafsir Kerja: Gaya sepanjang Lintasan",
    "Bab ini menurunkan kerja sebagai penjumlahan gaya sepanjang lintasan kecil.",
    "Tanpa kerja oleh gaya yang bergantung waktu; gaya selalu bergantung posisi saja.",
    s(
        "Kerja sebagai penjumlahan gaya sepanjang lintasan",
        "Pembaca mampu menurunkan rumus kerja, lalu menjelaskan mengapa hanya komponen searah yang bekerja.",
        ["Kerja kecil dW = F · dr", "Hanya komponen searah lintasan", "Contoh gaya miring pada perpindahan datar"],
        "Kerja pada potongan kecil lintasan sama dengan hasil kali titik gaya dan perpindahan potongan itu. Komponen gaya yang tegak "
        "lurus perpindahan tidak melakukan kerja.",
        "Pertama potong lintasannya, lalu proyeksikan gaya pada perpindahan, kemudian jumlahkan hasilnya, misalnya gaya miring pada "
        "perpindahan datar.",
        "Contoh: gaya ⟨3, 4⟩ newton pada perpindahan ⟨2, 0⟩ meter melakukan kerja 6 joule. Latihan: hitung kerja gaya ⟨0, 5⟩ pada "
        "perpindahan yang sama.",
        "Pembahasan tidak membahas kerja gaya yang berubah terhadap waktu; gaya yang dipakai hanya bergantung posisi.",
        "Subbab ini memakai integral medan Bab 1 dan hasil kali titik Buku 22 Bab 2.",
        "Mengalikan besar gaya dengan panjang lintasan meskipun arahnya berbeda.",
        S1,
    ),
    s(
        "Satuan kerja dan konsistensinya",
        "Pembaca mampu memeriksa satuan kerja, lalu menolak hasil yang satuannya tidak konsisten.",
        ["Satuan joule dari newton meter", "Konsistensi satuan komponen gaya", "Contoh gaya 3 N pada 2 m"],
        "Kerja bersatuan newton meter atau joule bila gaya dalam newton dan perpindahan dalam meter. Satuan hasil yang tidak sesuai "
        "menandakan kekeliruan pada komponen atau batas integral.",
        "Pertama periksa satuan gaya, lalu satuan perpindahan, kemudian cocokkan satuan hasilnya, misalnya gaya 3 N pada 2 m.",
        "Contoh: gaya tetap 3 N sepanjang 2 m melakukan kerja 6 J. Latihan: tentukan satuan hasil bila gaya dalam dyne dan "
        "perpindahan dalam sentimeter.",
        "Pembahasan tidak membahas konversi antarsistem satuan; satuan dibiarkan dalam sistem yang dipakai soal.",
        "Subbab ini memakai Subbab A dan satuan medan Buku 22 Bab 14.",
        "Menuliskan satuan kerja sebagai newton, sehingga besarannya tidak sesuai.",
        S2,
    ),
    s(
        "Kerja gaya berubah sepanjang garis lurus",
        "Pembaca mampu menghitung kerja gaya berubah, lalu memeriksanya dengan grafik gaya terhadap posisi.",
        ["Integral satu peubah pada garis lurus", "Luas di bawah grafik gaya", "Contoh gaya F = ⟨x, 0⟩"],
        "Pada lintasan lurus, kerja gaya berubah menjadi integral satu peubah dan setara dengan luas di bawah grafik gaya terhadap "
        "posisi. Pemeriksaan dengan luas itu menangkap kekeliruan batas.",
        "Pertama tuliskan gaya sebagai fungsi posisi, lalu integralkan sepanjang lintasannya, kemudian periksa dengan luas "
        "grafiknya, misalnya F = ⟨x, 0⟩.",
        "Contoh: gaya ⟨x, 0⟩ sepanjang sumbu x dari 0 ke 2 melakukan kerja 2 joule. Latihan: hitung kerja gaya ⟨x², 0⟩ dari 0 "
        "ke 3.",
        "Pembahasan tidak membahas gaya yang berubah arah sepanjang lintasan; contoh memakai lintasan lurus.",
        "Subbab ini memakai Subbab A dan integral tentu Buku 10 Bab 3.",
        "Mengalikan gaya di titik ujung dengan panjang lintasan, sehingga kerja gaya berubah salah.",
        S3,
    ),
    s(
        "Kerja pada lintasan melengkung",
        "Pembaca mampu menghitung kerja pada lintasan melengkung, lalu memakai parameterisasinya.",
        ["Parameterisasi lintasan", "Hasil kali titik dengan turunan parameter", "Contoh lintasan lingkaran"],
        "Pada lintasan melengkung, kerja dihitung dengan mengganti dr oleh turunan parameternya. Sudut antara gaya dan arah "
        "lintasan berubah di setiap titik sehingga hasilnya berbeda dari kasus lurus.",
        "Pertama parameterisasi lintasannya, lalu hitung turunannya, kemudian integralkan hasil kali titiknya, misalnya setengah "
        "lingkaran.",
        "Contoh: gaya ⟨−y, x⟩ sepanjang setengah lingkaran satuan dari (1, 0) ke (−1, 0) melakukan kerja π. Latihan: hitung kerja "
        "gaya ⟨0, x⟩ pada lintasan yang sama.",
        "Pembahasan tidak membahas lintasan yang memotong dirinya sendiri; lintasan pada contoh selalu sederhana.",
        "Subbab ini memakai Subbab A dan kurva parametrik Buku 21 Bab 1.",
        "Memakai panjang lintasan lurus sebagai pengganti panjang busur lengkung.",
        S1,
    ),
    s(
        "Kasus batas: kerja negatif dan gaya penghambat",
        "Pembaca mampu menafsirkan kerja negatif, lalu menjelaskan peran gaya penghambat.",
        ["Gaya berlawanan arah perpindahan", "Kerja negatif sebagai pengurangan energi", "Contoh gaya gesek tetap"],
        "Kerja negatif muncul ketika gaya berlawanan arah dengan perpindahan, misalnya gaya gesek. Kerja semacam itu mengurangi "
        "energi benda, bukan menambah.",
        "Pertama tentukan arah gaya terhadap perpindahan, lalu hitung hasilnya, kemudian tafsirkan tandanya, misalnya gaya gesek "
        "tetap.",
        "Contoh: gaya gesek ⟨−2, 0⟩ newton sepanjang 5 meter melakukan kerja −10 joule. Latihan: hitung kerja gaya gesek ⟨−3, 0⟩ "
        "sepanjang 4 meter.",
        "Pembahasan tidak membahas energi kinetik secara rinci; tafsiran energi hanya disebut sebagai akibat.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir kerja.",
        "Membuang tanda negatif karena menganggap kerja selalu menambah energi.",
        S2,
    ),
    s(
        "Kerja pada dua gaya yang bekerja bersamaan",
        "Pembaca mampu menjumlahkan kerja beberapa gaya, lalu menjelaskan mengapa hasilnya dapat dihitung terpisah.",
        ["Penjumlahan gaya sebelum atau sesudah integrasi", "Contoh gaya dorong dan gaya gesek", "Pemeriksaan tanda hasil gabungan"],
        "Beberapa gaya yang bekerja bersamaan menghasilkan kerja total yang sama dengan jumlah kerja masing-masing gaya. Penjumlahan "
        "itu boleh dilakukan sebelum maupun sesudah integrasi karena integral bersifat linear.",
        "Pertama hitung kerja tiap gaya, lalu jumlahkan hasilnya, kemudian periksa tandanya terhadap arah gerak, misalnya gaya "
        "dorong dan gaya gesek.",
        "Contoh: gaya dorong 5 newton dan gesek 2 newton sepanjang 4 meter memberi kerja 20 − 8 = 12 joule. Latihan: hitung bila "
        "geseknya 3 newton.",
        "Pembahasan tidak membahas gaya yang arahnya berubah terhadap waktu; gaya pada contoh tetap arahnya.",
        "Subbab ini memakai Subbab A dan kerja gaya hambat Bab 7.",
        "Menjumlahkan besar kedua gaya tanpa memperhatikan tandanya.",
        S3,
    ),
)
