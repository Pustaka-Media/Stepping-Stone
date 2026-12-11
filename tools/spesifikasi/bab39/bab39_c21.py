# -*- coding: utf-8 -*-
"""bab39_c21.py — Bab 21 Buku 39: Tinjauan Rantai: Dari Aksioma Kelengkapan ke Teorema Kalkulus."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), ringkasan ketergantungan teorema."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §1.1 dan peta ketergantungan."
S3 = "MIT OpenCourseWare 18.100A, *Summary Notes*, urutan teorema dari kelengkapan."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan landasan teorema kalkulus."

BAB = bab(
    "Tinjauan Rantai: Dari Aksioma Kelengkapan ke Teorema Kalkulus",
    "Bab ini menyusun urutan ketergantungan seluruh teorema dari aksiomatisasi sampai teorema inti kalkulus dalam satu rantai "
    "yang dapat ditelusuri.",
    "Pembahasan bersifat merangkum dan tidak memperkenalkan teorema baru. Pembuktian tiap mata rantai ada pada babnya masing-"
    "masing.",
    s(
        "Akar rantai: kelengkapan",
        "Pembaca mampu menempatkan kelengkapan sebagai akar seluruh rantai.",
        ["Aksioma", "Hasil konstruksi", "Semua bergantung padanya"],
        "Kelengkapan menjadi akar rantai karena semua teorema berikutnya bergantung padanya, baik langsung maupun melalui teorema "
        "perantara. Kelengkapan sendiri diterima sebagai hasil konstruksi pada Bab 1.",
        "Tandai kelengkapan sebagai akar, daftar teorema yang bergantung langsung padanya, lalu hubungkan dengan mata rantai "
        "berikutnya.",
        "Contoh: teorema nilai ekstrem bergantung langsung pada kelengkapan melalui supremum. Latihan: sebutkan dua teorema lain "
        "yang bergantung langsung padanya.",
        "Pembahasan tidak membahas konstruksi lain; potongan Dedekind yang dipakai.",
        "Subbab ini melanjutkan Bab 1 dan menjadi titik awal tinjauan.",
        "Menempatkan teorema nilai antara sebagai akar sehingga rantainya melingkar.",
        S3,
    ),
    s(
        "Mata rantai pertama: supremum dan selang",
        "Pembaca mampu menempatkan supremum dan selang bersarang dalam rantai.",
        ["Supremum", "Jaminan selang", "Penerus ke kekontinuan"],
        "Supremum dan jaminan selang bersarang merupakan mata rantai pertama. Keduanya meneruskan kelengkapan menjadi alat bukti "
        "bagi teorema kekontinuan.",
        "Tempatkan supremum dan jaminan selang, lalu hubungkan dengan teorema kekontinuan di atasnya.",
        "Contoh: jaminan selang bersarang dipakai membuktikan teorema nilai antara. Latihan: sebutkan teorema lain yang memakai "
        "jaminan itu.",
        "Pembahasan tidak membahas pembuktian tiap mata rantai; urutannya yang ditunjukkan.",
        "Subbab ini melanjutkan Subbab A dan Bab 2 serta Bab 4.",
        "Menempatkan jaminan selang bersarang sesudah teorema yang memakainya.",
        S1,
    ),
    s(
        "Mata rantai kedua: kekontinuan dan turunan",
        "Pembaca mampu menempatkan teorema kekontinuan dan turunan dalam rantai.",
        ["Teorema nilai antara", "Teorema nilai ekstrem", "Teorema nilai rata-rata"],
        "Teorema nilai antara dan teorema nilai ekstrem berdiri di atas jaminan selang, sedangkan teorema nilai rata-rata berdiri di "
        "atas teorema nilai ekstrem dan definisi turunan.",
        "Susun urutannya, hubungkan tiap teorema dengan yang di bawahnya, lalu tandai ketergantungannya.",
        "Contoh: teorema Rolle bergantung pada teorema nilai ekstrem, lalu teorema nilai rata-rata bergantung pada Rolle. Latihan: "
        "susun rantai untuk akibat kemonotonan.",
        "Pembahasan tidak membahas seluruh akibat teorema nilai rata-rata; rantai utamanya dipakai.",
        "Subbab ini melanjutkan Subbab B dan Bab 5 sampai Bab 10.",
        "Menempatkan teorema Rolle di bawah teorema nilai ekstrem padahal Rolle bergantung padanya.",
        S2,
    ),
    s(
        "Mata rantai ketiga: deret dan integral",
        "Pembaca mampu menempatkan deret dan integral dalam rantai.",
        ["Kriteria keterintegralkan", "Teorema dasar kalkulus", "Keseragaman"],
        "Kriteria keterintegralkan berdiri di atas kekontinuan, sedangkan teorema dasar kalkulus berdiri di atas kriteria itu dan "
        "akibat antiturunan. Keseragaman barisan dan deret fungsi menambah mata rantai bagi deret fungsi.",
        "Tempatkan kriteria, teorema dasar, dan keseragaman dalam urutan yang benar, lalu hubungkan dengan klaim akhirnya.",
        "Contoh: teorema dasar kalkulus bagian kedua bergantung pada bagian pertama dan akibat selisih antiturunan. Latihan: "
        "tempatkan kekonvergenan seragam pada rantai.",
        "Pembahasan tidak membahas seluruh teorema deret; mata rantai utamanya dipakai.",
        "Subbab ini melanjutkan Subbab C dan Bab 11 sampai Bab 15.",
        "Menempatkan teorema dasar kalkulus sebelum kriteria keterintegralkan yang menjadi dasarnya.",
        S3,
    ),
    s(
        "Peta akhir dan klaim puncak",
        "Pembaca mampu menyusun peta akhir rantai beserta klaim puncaknya.",
        ["Peta menyeluruh", "Klaim puncak", "Titik yang masih diterima"],
        "Peta akhir memperlihatkan kelengkapan di akar, supremum dan selang sebagai penerus, lalu kekontinuan, turunan, deret, dan "
        "integral, dengan teorema dasar kalkulus sebagai klaim puncaknya.",
        "Susun petanya, tandai klaim puncaknya, lalu sebutkan titik yang masih diterima tanpa bukti.",
        "Contoh: klaim puncak rantai ini adalah teorema dasar kalkulus dari sifat kelengkapan. Latihan: sebutkan dua titik yang "
        "masih diterima tanpa bukti rinci.",
        "Pembahasan tidak membahas seluruh percabangan akibat; peta utamanya dipakai.",
        "Subbab ini menutup Bab 21 dan menyambung ke peta kepemilikan Bab 22.",
        "Menyebut seluruh rantai sudah terbukti penuh padahal ada titik yang masih diterima.",
        S1,
    ),
)
