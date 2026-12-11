# -*- coding: utf-8 -*-
"""bab30_c14.py — Bab 14 Buku 30: Konvergensi Mutlak dan Hubungannya dengan Kebergantian."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.5 konvergensi mutlak."
S2 = "Paul's Online Math Notes, *Calculus II — Absolute Convergence*, definisi dan hubungannya dengan konvergensi biasa."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.5 konvergensi mutlak dan bersyarat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret yang konvergen mutlak dan bersyarat."

BAB = bab(
    "Konvergensi Mutlak dan Hubungannya dengan Kebergantian",
    "Bab ini menetapkan konvergensi mutlak, menjelaskan mengapa konvergensi mutlak lebih kuat daripada konvergensi "
    "biasa, dan memisahkan deret bersyarat dari deret mutlak.",
    "Semua uji untuk deret positif dipakai ulang pada deret nilai mutlak. Bab ini tidak menambah uji baru, tetapi "
    "menata urutan pemeriksaan deret berganti tanda.",
    s(
        "Definisi konvergensi mutlak",
        "Pembaca mampu menyatakan definisi konvergensi mutlak dan menyebutkan akibatnya.",
        ["Deret nilai mutlak", "Konvergensi mutlak", "Akibat pada deret asli"],
        "Deret ∑ a_k disebut konvergen mutlak bila ∑ |a_k| konvergen. Konvergensi mutlak selalu mengakibatkan "
        "konvergensi deret aslinya.",
        "Bentuk deret nilai mutlaknya, uji dengan uji deret positif, lalu simpulkan konvergensi deret aslinya bila berhasil.",
        "Contoh: ∑ (−1)^k/k² konvergen mutlak karena ∑ 1/k² konvergen. Latihan: periksa ∑ (−1)^k/k³.",
        "Pembahasan tidak membuktikan implikasi mutlak ke konvergensi biasa; implikasi dipakai sebagai sifat.",
        "Subbab ini melanjutkan deret berganti tanda Bab 13 dan menjadi dasar Subbab B sampai E.",
        "Menyebut deret konvergen mutlak hanya karena deret aslinya konvergen.",
        S2,
    ),
    s(
        "Mengapa mutlak lebih kuat",
        "Pembaca mampu menjelaskan hubungan satu arah antara konvergensi mutlak dan konvergensi biasa.",
        ["Implikasi satu arah", "Contoh arah sebaliknya", "Kegunaan praktis"],
        "Konvergensi mutlak menjamin konvergensi biasa, tetapi tidak sebaliknya. Deret harmonik berganti tanda "
        "konvergen, sedangkan deret nilai mutlaknya divergen.",
        "Periksa kedua deretnya, bandingkan hasilnya, lalu tentukan jenis konvergensi yang berlaku.",
        "Contoh: ∑ (−1)^{k−1}/k konvergen bersyarat, sedangkan ∑ (−1)^{k−1}/k² konvergen mutlak. Latihan: klasifikasikan "
        "∑ (−1)^{k−1}/√k.",
        "Pembahasan tidak membahas deret yang penataannya diubah; topik itu di luar cakupan.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan urutan pemeriksaan pada Subbab D.",
        "Menyimpulkan konvergensi mutlak dari konvergensi biasa sehingga deret bersyarat salah golongkan.",
        S3,
    ),
    s(
        "Memakai uji deret positif pada nilai mutlak",
        "Pembaca mampu menerapkan uji banding, integral, rasio, dan akar pada deret nilai mutlak.",
        ["Uji banding pada |a_k|", "Uji rasio pada |a_k|", "Syarat suku tak negatif"],
        "Deret nilai mutlak selalu bersuku tak negatif, sehingga seluruh uji deret positif berlaku. Uji rasio pada nilai "
        "mutlak bahkan memberi sekaligus konvergensi mutlaknya.",
        "Ambil nilai mutlak, pilih uji positif yang sesuai bentuk, jalankan, lalu simpulkan jenis konvergensinya.",
        "Contoh: ∑ (−1)^k k/2^k konvergen mutlak karena uji rasio pada |a_k| memberi L = 1/2. Latihan: periksa "
        "∑ (−1)^k/k! dengan uji rasio.",
        "Pembahasan tidak memakai uji kebergantian untuk membuktikan konvergensi mutlak; uji itu tidak menentukan itu.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah utama pada Subbab D.",
        "Memakai uji kebergantian untuk menyimpulkan konvergensi mutlak.",
        S4,
    ),
    s(
        "Urutan pemeriksaan deret berganti tanda",
        "Pembaca mampu memilih urutan pemeriksaan yang efisien pada deret berganti tanda.",
        ["Nilai mutlak lebih dahulu", "Uji kebergantian sebagai cadangan", "Kesimpulan jenis konvergensi"],
        "Pemeriksaan dimulai dari deret nilai mutlak. Bila konvergen, deretnya konvergen mutlak dan selesai. Bila "
        "divergen, deret aslinya masih mungkin konvergen bersyarat dan diperiksa dengan uji kebergantian.",
        "Uji nilai mutlak, bila gagal lanjut ke uji kebergantian, lalu simpulkan jenis konvergensinya.",
        "Contoh: ∑ (−1)^k/k gagal di nilai mutlak tetapi lolos uji kebergantian sehingga konvergen bersyarat. Latihan: "
        "terapkan urutan ini pada ∑ (−1)^k/(2k + 1).",
        "Pembahasan tidak memaksa urutan ini bila uji kebergantian jelas lebih mudah; urutan dipilih demi kehematan.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi procedur baku pada latihan Bab 17.",
        "Menyimpulkan divergensi deret berganti tanda hanya karena deret nilai mutlaknya divergen.",
        S1,
    ),
    s(
        "Deret mutlak sebagai jaminan penataan ulang",
        "Pembaca mampu menjelaskan mengapa konvergensi mutlak membuat jumlah deret tidak bergantung pada urutan suku.",
        ["Penataan ulang suku", "Deret bersyarat sensitif urutan", "Kesimpulan praktis"],
        "Pada deret konvergen mutlak, penataan ulang suku tidak mengubah jumlahnya. Pada deret bersyarat, penataan "
        "ulang dapat mengubah jumlah, sehingga operasi seperti pengelompokan harus hati-hati.",
        "Periksa jenis konvergensinya, bila mutlak operasi penataan diizinkan, bila bersyarat operasi itu dihindari.",
        "Contoh: jumlah ∑ (−1)^k/k² tidak berubah walau suku ditata ulang, sedangkan deret harmonik berganti tanda "
        "berubah bila ditata ulang. Latihan: jelaskan mengapa pengelompokan pada deret bersyarat berisiko.",
        "Pembahasan tidak menyusun contoh penataan ulang yang mengubah jumlah secara rinci; cukup dinyatakan akibatnya.",
        "Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 16.",
        "Menata ulang suku deret bersyarat lalu menganggap jumlahnya tetap.",
        S3,
    ),
    s(
        "Menuliskan kesimpulan jenis konvergensi",
        "Pembaca mampu menuliskan kesimpulan yang membedakan mutlak, bersyarat, dan divergen.",
        ["Tiga jenis kesimpulan", "Alasan tiap kesimpulan", "Penulisan yang ringkas"],
        "Setiap deret berganti tanda diakhiri dengan salah satu dari tiga kesimpulan: konvergen mutlak, konvergen "
        "bersyarat, atau divergen. Alasan tiap kesimpulan harus disebut agar dapat diperiksa.",
        "Periksa nilai mutlak, periksa deret aslinya, lalu tulis kesimpulan beserta alasan dan uji yang dipakai.",
        "Contoh: ∑ (−1)^k/√k konvergen bersyarat karena nilai mutlaknya deret p dengan p = 0,5. Latihan: tulis "
        "kesimpulan untuk ∑ (−1)^k k/(k² + 1).",
        "Pembahasan tidak menuntut perhitungan nilai jumlah; hanya jenis konvergensinya.",
        "Subbab ini menutup Bab 14 dan menyambung ke uji perbandingan pada nilai mutlak Bab 15.",
        "Menuliskan kesimpulan tanpa menyebut uji yang dipakai sehingga tidak dapat diperiksa ulang.",
        S2,
    ),
)
