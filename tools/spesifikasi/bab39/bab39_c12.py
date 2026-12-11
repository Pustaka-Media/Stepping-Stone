# -*- coding: utf-8 -*-
"""bab39_c12.py — Bab 12 Buku 39: Deret Bilangan: Sifat Formal dan Teorema Penunjang."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §3.3 deret dan kekonvergenan mutlak."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §2.7 deret bilangan."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Series*, uji kekonvergenan dan kekonvergenan mutlak."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.6 kekonvergenan mutlak."

BAB = bab(
    "Deret Bilangan: Sifat Formal dan Teorema Penunjang",
    "Bab ini merangkum sifat deret konvergen secara formal, termasuk kekonvergenan mutlak yang menjamin kebergantian suku, "
    "dengan istilah yang dipakai secara tegas.",
    "Pembahasan dibatasi pada deret bilangan real. Deret fungsi dan uji kekonvergenan lanjut dibahas pada bab berikutnya atau "
    "tidak dibahas.",
    s(
        "Deret sebagai limit jumlah bagian",
        "Pembaca mampu menyatakan deret sebagai limit jumlah bagiannya.",
        ["Jumlah bagian", "Kekonvergenan", "Nilai deret"],
        "Deret didefinisikan sebagai limit barisan jumlah bagiannya. Deret disebut konvergen bila limit itu ada dan berhingga, dan "
        "nilainya adalah limit tersebut.",
        "Susun barisan jumlah bagiannya, hitung limitnya, lalu simpulkan kekonvergenan dan nilainya.",
        "Contoh: deret satu per dua pangkat n memiliki jumlah bagian yang menuju satu sehingga nilainya satu. Latihan: hitung "
        "jumlah bagian keempat untuk memeriksa kecenderungannya.",
        "Pembahasan tidak membahas deret yang jumlahnya tak hingga; kasus konvergen dipakai.",
        "Subbab ini melanjutkan barisan Bab 2 dan menjadi definisi pokok.",
        "Menjumlahkan suku deret satu per satu tanpa mengambil limit jumlah bagiannya.",
        S3,
    ),
    s(
        "Syarat perlu kekonvergenan",
        "Pembaca mampu memakai syarat perlu kekonvergenan deret.",
        ["Suku menuju nol", "Bukan syarat cukup", "Contoh pembanding"],
        "Bila deret konvergen, sukunya harus menuju nol. Kebalikannya tidak berlaku: deret harmonik memiliki suku menuju nol tetapi "
        "jumlahnya tidak berhingga.",
        "Periksa limit sukunya, bila tidak nol simpulkan divergen, bila nol lanjutkan dengan pemeriksaan lain.",
        "Contoh: deret harmonik dengan sepuluh suku pertama berjumlah sekitar 2,9290 dan terus bertambah. Latihan: periksa syarat "
        "perlu untuk deret satu per akar n.",
        "Pembahasan tidak membahas uji lain secara rinci; syarat perlu dipakai sebagai saringan awal.",
        "Subbab ini melanjutkan Subbab A dan menjadi saringan pertama.",
        "Menyimpulkan konvergensi hanya karena sukunya menuju nol.",
        S1,
    ),
    s(
        "Deret positif dan perbandingan",
        "Pembaca mampu memakai perbandingan untuk deret positif.",
        ["Pembanding diketahui", "Ketaksamaan suku", "Kesimpulan"],
        "Untuk deret bersuku positif, perbandingan dengan deret yang kekonvergenannya sudah diketahui memberi kesimpulan langsung. "
        "Bila sukunya lebih kecil daripada deret konvergen, deretnya konvergen.",
        "Pilih deret pembanding, tunjukkan ketaksamaan sukunya, lalu simpulkan kekonvergenannya.",
        "Contoh: deret satu per n kuadrat berjumlah sekitar 1,6449, sedangkan jumlah sepuluh suku pertamanya sekitar 1,5498. "
        "Latihan: bandingkan deret satu per n pangkat tiga dengan deret itu.",
        "Pembahasan tidak membahas uji integral dan uji rasio secara rinci; perbandingan dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi alat pemeriksaan.",
        "Membandingkan dengan deret yang lebih kecil sehingga kesimpulannya terbalik.",
        S2,
    ),
    s(
        "Kekonvergenan mutlak dan bersyarat",
        "Pembaca mampu membedakan kekonvergenan mutlak dari kekonvergenan bersyarat.",
        ["Nilai mutlak suku", "Kebergantian suku", "Istilah tegas"],
        "Deret disebut konvergen mutlak bila deret nilai mutlak sukunya konvergen. Deret yang konvergen tetapi tidak mutlak disebut "
        "konvergen bersyarat, dan hanya pada deret semacam itu pengaturan ulang suku dapat mengubah nilainya.",
        "Periksa deret nilai mutlaknya, tentukan jenis kekonvergenannya, lalu tentukan apakah pengaturan ulang suku dibolehkan.",
        "Contoh: deret berganti tanda satu per n konvergen bersyarat sehingga nilai jumlahnya bergantung urutan sukunya. Latihan: "
        "tentukan jenis kekonvergenan deret berganti tanda satu per n kuadrat.",
        "Pembahasan tidak membahas bukti teorema pengaturan ulang; pemakaian istilahnya yang ditegaskan.",
        "Subbab ini melanjutkan Subbab C dan menjadi pembeda istilah penting.",
        "Memakai istilah berselang-seling untuk menyebut kekonvergenan bersyarat sehingga istilahnya tercampur.",
        S4,
    ),
    s(
        "Deret berganti tanda",
        "Pembaca mampu memakai uji deret berganti tanda.",
        ["Suku menurun", "Menuju nol", "Taksiran sisa"],
        "Deret berganti tanda yang sukunya menurun menuju nol selalu konvergen. Sisa setelah sejumlah suku dibatasi oleh besar suku "
        "berikutnya sehingga ketelitian taksirannya mudah.",
        "Periksa pola tandanya, periksa suku yang menurun menuju nol, lalu taksir sisanya dengan suku berikutnya.",
        "Contoh: deret berganti tanda satu per n faktorial konvergen sangat cepat sehingga suku kesebelas sudah memberi ketelitian "
        "sekitar satu per seratus juta. Latihan: taksir sisa setelah lima suku.",
        "Pembahasan tidak membahas uji lain untuk deret berganti tanda; syarat menurun dipakai.",
        "Subbab ini menutup Bab 12 dan menyambung ke deret fungsi Bab 13.",
        "Memakai uji deret berganti tanda pada deret yang sukunya tidak menurun.",
        S1,
    ),
)
