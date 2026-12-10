# -*- coding: utf-8 -*-
"""bab40_c11.py — Bab 11 Buku 40: Model Aliran dan Keseimbangan Masukan-Keluaran."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.1 persamaan diferensial sederhana."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan model tangki."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Mixing Problems*, model tangki dan keseimbangan."
S4 = "Paul's Online Math Notes, *Differential Equations — Modeling*, contoh model aliran."

BAB = bab(
    "Model Aliran dan Keseimbangan Masukan-Keluaran",
    "Bab ini memodelkan sistem tangki atau aliran dengan keseimbangan laju masukan dan keluaran, lalu menentukan keseimbangan "
    "serta waktu pendekatannya.",
    "Pembahasan dibatasi pada satu tangki dengan volume tetap dan laju sebanding. Sistem beberapa tangki hanya disebut sebagai "
    "perluasan ke Buku 37.",
    s(
        "Neraca laju masukan dan keluaran",
        "Pembaca mampu menyusun neraca laju untuk satu tangki.",
        ["Laju masuk", "Laju keluar", "Konsentrasi"],
        "Laju perubahan isi tangki adalah laju masuk dikurangi laju keluar. Pada tangki tercampur sempurna, laju keluar sebanding "
        "dengan isi tangki saat itu.",
        "Tetapkan laju masuknya, tentukan laju keluarnya, lalu susun neraca lajunya.",
        "Contoh: tangki dengan masukan 6 per jam dan keluaran sebanding isi dengan koefisien 0,03 memberi laju perubahan enam "
        "dikurangi 0,03 kali isinya. Latihan: susun neraca untuk koefisien keluaran 0,05.",
        "Pembahasan tidak membahas volume yang berubah; volume tetap dipakai.",
        "Subbab ini melanjutkan model ekonomi Bab 10 dan menjadi inti model aliran.",
        "Membalik tanda suku keluaran sehingga isinya tumbuh tanpa batas.",
        S3,
    ),
    s(
        "Menentukan keseimbangan",
        "Pembaca mampu menentukan isi keseimbangan tangki.",
        ["Laju perubahan nol", "Nisbah laju", "Tafsiran"],
        "Keseimbangan tercapai ketika laju perubahan isinya nol, yaitu ketika laju masuk sama dengan laju keluar. Isi "
        "keseimbangannya adalah nisbah laju masuk terhadap koefisien keluarannya.",
        "Tetapkan laju perubahannya nol, selesaikan persamaannya, lalu tafsirkan hasilnya bagi tangkinya.",
        "Contoh: masukan 6 dan koefisien keluaran 0,03 memberi isi keseimbangan 200. Latihan: tentukan keseimbangan untuk masukan "
        "10 dan koefisien 0,04.",
        "Pembahasan tidak membahas keseimbangan yang tidak stabil; model linear dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi hasil pertama.",
        "Menetapkan isi tangki nol, bukan laju perubahannya nol, saat mencari keseimbangan.",
        S1,
    ),
    s(
        "Waktu pendekatan keseimbangan",
        "Pembaca mampu menghitung waktu pendekatan keseimbangan.",
        ["Selisih mengecil", "Koefisien keluaran", "Waktu ciri"],
        "Selisih isi tangki terhadap keseimbangannya mengecil secara eksponensial dengan koefisien sebesar koefisien keluarannya. "
        "Waktu cirinya adalah kebalikan koefisien itu.",
        "Susun selisihnya terhadap keseimbangan, tentukan koefisien peluruhannya, lalu hitung waktu cirinya.",
        "Contoh: koefisien 0,03 memberi waktu ciri sekitar 33,33 jam, dan pada waktu itu isinya sudah mencapai sekitar 126,4241 dari "
        "keseimbangan 200. Latihan: hitung waktu ciri untuk koefisien 0,04.",
        "Pembahasan tidak membahas penyelesaian persamaan diferensial secara rinci; rujukan ke Buku 35 dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi besaran waktu.",
        "Menganggap keseimbangan tercapai tepat pada waktu cirinya.",
        S4,
    ),
    s(
        "Pengaruh perubahan laju masukan",
        "Pembaca mampu menjelaskan pengaruh perubahan laju masukan pada keseimbangan.",
        ["Keseimbangan bergeser", "Waktu pendekatan tetap", "Perbandingan"],
        "Perubahan laju masukan menggeser keseimbangan secara sebanding, sedangkan waktu pendekatannya tetap bila koefisien "
        "keluarannya tidak berubah. Kedua hal itu dipakai untuk merancang pengaturan tangki.",
        "Ubah laju masukannya, hitung keseimbangan barunya, lalu bandingkan waktu pendekatannya.",
        "Contoh: menggandakan masukan dari 6 menjadi 12 menggeser keseimbangan dari 200 menjadi 400 tanpa mengubah waktu cirinya. "
        "Latihan: hitung keseimbangan baru bila masukan menjadi 9.",
        "Pembahasan tidak membahas perubahan koefisien keluaran; masukan yang diubah.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran.",
        "Menganggap waktu pendekatan juga berubah sebanding dengan masukannya.",
        S2,
    ),
    s(
        "Batas model satu tangki",
        "Pembaca mampu menyebutkan batas model satu tangki.",
        ["Pencampuran sempurna", "Volume tetap", "Beberapa tangki"],
        "Model ini mengandaikan pencampuran sempurna dan volume tetap. Bila ada beberapa tangki yang saling terhubung, modelnya "
        "menjadi sistem persamaan yang dibahas pada Buku 37.",
        "Periksa asumsi pencampurannya, periksa volume tangkinya, lalu tentukan apakah modelnya perlu diperluas.",
        "Contoh: dua tangki terhubung tidak dapat dimodelkan dengan satu persamaan saja. Latihan: sebutkan dua asumsi yang dapat "
        "dilanggar pada tangki nyata.",
        "Pembahasan tidak membahas sistem beberapa tangki; batasnya yang ditandai.",
        "Subbab ini menutup Bab 11 dan menyambung ke pilihan model diskret atau kontinu Bab 12.",
        "Memakai model satu tangki untuk sistem yang jelas memuat dua tangki.",
        S3,
    ),
)
