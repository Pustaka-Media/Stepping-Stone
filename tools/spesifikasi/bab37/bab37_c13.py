# -*- coding: utf-8 -*-
"""bab37_c13.py — Bab 13 Buku 37: Model Kompetisi dan Kerja Sama Populasi."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Modeling*, catatan interaksi dua spesies."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh kompetisi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan model dua spesies."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Population Models*, kompetisi dan kerja sama dua spesies."

BAB = bab(
    "Model Kompetisi dan Kerja Sama Populasi",
    "Bab ini menganalisis dua spesies yang bersaing atau saling menguntungkan melalui sistem persamaannya, dengan penekanan "
    "pada tanda suku interaksi.",
    "Pembahasan dibatasi pada dua spesies dengan daya dukung tetap. Model dengan lebih dari dua spesies dan model dengan "
    "penundaan waktu tidak dibahas.",
    s(
        "Model kompetisi dengan daya dukung",
        "Pembaca mampu menyusun model kompetisi dua spesies dengan daya dukung.",
        ["Daya dukung", "Suku interaksi negatif", "Bentuk persamaan"],
        "Pada model kompetisi, kedua populasi tumbuh sampai batas daya dukungnya dan saling mengurangi melalui suku interaksi "
        "negatif. Bentuknya menyerupai model logistik dengan tambahan suku interaksi.",
        "Tetapkan daya dukung masing-masing, tulis suku interaksi negatifnya, lalu susun kedua persamaannya.",
        "Contoh: x' = x(3 − x − 2y) dan y' = y(2 − y − x) merupakan model kompetisi dua spesies. Latihan: susun model dengan "
        "daya dukung 4 dan 5.",
        "Pembahasan tidak membahas koefisien kompetisi yang tidak seimbang secara panjang; contoh sederhana dipakai.",
        "Subbab ini melanjutkan formulasi interaksi Bab 3 dan menjadi model pertama bab ini.",
        "Memberi tanda positif pada suku interaksi kompetisi sehingga kedua spesies justru saling membantu.",
        S4,
    ),
    s(
        "Empat titik keseimbangan kompetisi",
        "Pembaca mampu menentukan keempat titik keseimbangan model kompetisi.",
        ["Keduanya nol", "Salah satu nol", "Keduanya positif"],
        "Model kompetisi dua spesies umumnya memiliki empat titik keseimbangan: keduanya nol, masing-masing hidup sendiri, dan "
        "keduanya hidup bersama. Titik hidup bersama hanya bermakna bila keduanya bernilai positif.",
        "Tetapkan kedua turunan nol, selesaikan untuk tiap kemungkinan, lalu saring titik yang bernilai positif.",
        "Contoh: model x' = x(3 − x − 2y) dan y' = y(2 − y − x) memiliki titik (0, 0), (3, 0), (0, 2), dan (1, 1). Latihan: cari "
        "titik untuk model pada Subbab A.",
        "Pembahasan tidak membahas titik keseimbangan negatif; daerah populasi positif dipakai.",
        "Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6.",
        "Menerima titik keseimbangan bernilai negatif sebagai keadaan yang bermakna.",
        S1,
    ),
    s(
        "Klasifikasi melalui pelinearan",
        "Pembaca mampu mengklasifikasikan keempat titik keseimbangan melalui pelinearan.",
        ["Matriks Jacobi", "Tanda nilai", "Pelana dan simpul"],
        "Setiap titik keseimbangan diklasifikasikan dengan melinearkan modelnya di titik itu. Tanda nilai karakteristik matriks "
        "hasil pelinearan menentukan apakah titik itu menarik, menolak, atau pelana.",
        "Susun matriks Jacobinya, evaluasi di tiap titik, hitung nilainya, lalu klasifikasikan tiap titik.",
        "Contoh: titik (3, 0) dan (0, 2) pada model kompetisi memberi nilai negatif sehingga keduanya menarik. Latihan: "
        "klasifikasikan titik (1, 1).",
        "Pembahasan tidak membahas pelinearan yang gagal; titik dengan matriks tak singular dipakai.",
        "Subbab ini melanjutkan Subbab B dan kestabilan Bab 7.",
        "Mengklasifikasikan titik dari gambar saja tanpa memeriksa tanda nilainya.",
        S3,
    ),
    s(
        "Model kerja sama dan akibatnya",
        "Pembaca mampu menyusun model kerja sama dan menjelaskan akibatnya.",
        ["Suku interaksi positif", "Pertumbuhan bersama", "Batas daya dukung"],
        "Pada model kerja sama, suku interaksi bertanda positif pada kedua persamaan sehingga kedua populasi saling menambah. "
        "Pertumbuhan itu tetap dibatasi daya dukung sehingga tidak berlangsung tanpa batas.",
        "Tetapkan tanda positif pada kedua suku interaksi, susun persamaannya, lalu periksa titik keseimbangannya.",
        "Contoh: x' = x(1 − x + 0,5y) dan y' = y(1 − y + 0,5x) merupakan model kerja sama. Latihan: cari titik keseimbangan "
        "positifnya.",
        "Pembahasan tidak membahas kerja sama yang berujung pada pertumbuhan tak terbatas; daya dukung dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk interaksi kedua.",
        "Menghilangkan daya dukung sehingga populasi tumbuh tanpa batas.",
        S2,
    ),
    s(
        "Membaca hasil kompetisi",
        "Pembaca mampu membaca hasil model kompetisi bagi keberlangsungan kedua spesies.",
        ["Hidup bersama", "Salah satu kalah", "Ketergantungan parameter"],
        "Hasil kompetisi bergantung pada nilai parameter: kedua spesies dapat hidup bersama, atau salah satu mendesak yang lain. "
        "Titik hidup bersama yang menarik menandakan keduanya dapat bertahan.",
        "Klasifikasikan titik-titiknya, bandingkan daya tariknya, lalu simpulkan keadaan yang bertahan.",
        "Contoh: titik (1, 1) pada model kompetisi bersifat pelana sehingga hidup bersama rapuh. Latihan: simpulkan hasil bila "
        "koefisien kompetisi dinaikkan.",
        "Pembahasan tidak membahas peramalan jumlah populasi; kesimpulan kualitatif yang dipakai.",
        "Subbab ini menutup Bab 13 dan menyambung ke sistem tak homogen Bab 14.",
        "Menyimpulkan salah satu spesies pasti punah tanpa memeriksa nilai parameternya.",
        S1,
    ),
)
