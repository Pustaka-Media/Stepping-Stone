# -*- coding: utf-8 -*-
"""bab35_c10.py — Bab 10 Buku 35: PDB dalam Model Kimia dan Laju Reaksi."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 model peluruhan dan laju perubahan besaran."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 penerapan peluruhan pada zat."
S3 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh tangki dan konsentrasi."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, model laju orde satu pada proses kimia sederhana."

BAB = bab(
    "PDB dalam Model Kimia dan Laju Reaksi",
    "Bab ini memakai persamaan orde satu pada proses kimia sederhana: peluruhan zat, reaksi orde satu, dan pencampuran "
    "dalam tangki.",
    "Model reaksi dibatasi pada orde satu terhadap satu zat. Reaksi berantai, kesetimbangan, dan pengaruh suhu tidak dibahas "
    "di sini.",
    s(
        "Peluruhan zat orde satu",
        "Pembaca mampu memformulasikan dan menyelesaikan model peluruhan zat orde satu.",
        ["Laju sebanding jumlah zat", "Tetapan laju", "Waktu paruh"],
        "Pada peluruhan orde satu, laju berkurangnya zat sebanding dengan jumlah zat yang tersisa. Penyelesaiannya "
        "eksponensial dengan tetapan laju negatif.",
        "Tulis A' = −kA, selesaikan dengan nilai awal, lalu hitung waktu paruh dari tetapan lajunya.",
        "Zat dengan waktu paruh 8 hari memberi k = 0,08664 per hari dan sisa 12,5 persen setelah 24 hari. Latihan: "
        "hitung sisa setelah 16 hari.",
        "Pembahasan tidak membahas peluruhan orde dua; hanya orde satu yang dipakai.",
        "Subbab ini melanjutkan solusi eksponensial Bab 3 dan menjadi model kimia pertama.",
        "Memakai waktu paruh sebagai tetapan laju sehingga hasilnya keliru.",
        S2,
    ),
    s(
        "Reaksi orde satu dan konsentrasi sisa",
        "Pembaca mampu menerapkan model orde satu pada konsentrasi zat yang bereaksi.",
        ["Konsentrasi sebagai besaran", "Tetapan laju", "Waktu untuk mencapai sisa tertentu"],
        "Pada reaksi orde satu, konsentrasi zat berkurang dengan laju sebanding konsentrasinya. Bentuk persamaannya sama "
        "dengan peluruhan, hanya besarannya konsentrasi.",
        "Tulis C' = −kC, selesaikan, lalu cari waktu saat konsentrasi mencapai nilai yang diminta.",
        "Konsentrasi awal 0,5 mol per liter dengan k = 0,1 per detik mencapai 0,25 mol per liter setelah 6,93 detik. "
        "Latihan: hitung waktu mencapai 0,1 mol per liter.",
        "Pembahasan tidak membahas pengaruh suhu terhadap tetapan laju; tetapan dianggap tetap.",
        "Subbab ini melanjutkan Subbab A dan menjadi penerapan kedua.",
        "Menganggap konsentrasi sisa bergantung pada konsentrasi awal melalui penjumlahan, bukan perkalian.",
        S1,
    ),
    s(
        "Pencampuran dan konsentrasi keluaran",
        "Pembaca mampu menghitung konsentrasi keluaran tangki yang berubah terhadap waktu.",
        ["Massa zat terlarut", "Volume tangki", "Konsentrasi sebagai hasil bagi"],
        "Konsentrasi keluaran adalah massa zat terlarut dibagi volume tangki pada saat itu. Karena keduanya berubah, "
        "konsentrasi keluaran juga berubah meskipun konsentrasi masukan tetap.",
        "Susun model massa, selesaikan, lalu hitung konsentrasi keluaran sebagai hasil bagi massa dengan volume.",
        "Model Q' = 6 − 0,03Q dari tangki 100 liter memberi Q(10) = 14,48 gram, sehingga konsentrasinya 0,1448 gram "
        "per liter. Latihan: hitung konsentrasi pada waktu 30.",
        "Pembahasan tidak membahas tangki dengan lebih dari satu masukan; satu masukan dipakai.",
        "Subbab ini melanjutkan model tangki Bab 2 dan Bab 6 serta menjadi penerapan ketiga.",
        "Memakai konsentrasi masukan sebagai konsentrasi keluaran sehingga modelnya tidak lagi bergantung pada Q.",
        S3,
    ),
    s(
        "Menuju konsentrasi tetap",
        "Pembaca mampu menentukan konsentrasi tetap yang dituju model pencampuran.",
        ["Nilai keseimbangan", "Penyelesaian Q' = 0", "Waktu mendekati tetap"],
        "Konsentrasi tetap tercapai ketika laju masuk sama dengan laju keluar sehingga Q tidak berubah. Nilai itu diperoleh "
        "dengan menyelesaikan persamaan laju sama dengan nol.",
        "Tulis laju sama dengan nol, selesaikan untuk Q, lalu bandingkan dengan hasil model pada waktu besar.",
        "Pada Q' = 6 − 0,03Q tercapai keseimbangan di Q = 200 gram, dan Q(30) = 19,25 gram masih jauh di bawahnya. "
        "Latihan: tentukan keseimbangan bila laju masuk menjadi 9 gram per menit.",
        "Pembahasan tidak membahas laju pendekatan keseimbangan secara formal; perbandingan nilai dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi tafsiran jangka panjang.",
        "Menganggap keseimbangan tercapai seketika sehingga waktu prosesnya diabaikan.",
        S4,
    ),
    s(
        "Memeriksa kesesuaian model kimia",
        "Pembaca mampu memeriksa apakah model kimia yang disusun masuk akal.",
        ["Satuan laju", "Tanda laju", "Nilai batas"],
        "Pemeriksaan model kimia mencakup satuan laju, tanda yang menunjukkan berkurangnya zat, dan nilai batas yang tidak "
        "melampaui jumlah zat awal.",
        "Periksa satuan, periksa tanda, lalu periksa apakah jawaban melampaui batas fisisnya.",
        "Pada peluruhan, jawaban tidak boleh melebihi jumlah awal atau bernilai negatif. Latihan: periksa satu model pilihan.",
        "Pembahasan tidak membahas pemeriksaan dengan data laboratorium; pemeriksaan kewajaran yang dilakukan.",
        "Subbab ini menutup Bab 10 dan menyambung ke model fisika Bab 11.",
        "Menerima jawaban negatif pada besaran yang seharusnya tidak negatif.",
        S2,
    ),
)
