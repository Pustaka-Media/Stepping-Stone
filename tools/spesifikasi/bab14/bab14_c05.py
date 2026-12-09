# -*- coding: utf-8 -*-
"""bab14_c05.py — Bab 5 Buku 14: Massa Kawat dan Kepadatan Linear."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Massa Kawat dan Kepadatan Linear",
    "Bab ini mengubah kepadatan linear menjadi massa. Kawat tipis diperlakukan sebagai garis, dan massa setiap potongan "
    "adalah kepadatan pada potongan itu dikali panjangnya.",
    s(
        "Gagasan kepadatan linear dan potongan kawat",
        "Pembaca mampu menjelaskan kepadatan linear, lalu menyusun potongan massa pada kawat tipis.",
        [
            "Kepadatan linear sebagai massa per panjang",
            "Potongan massa dm = λ(x) dx",
            "Contoh kawat dengan kepadatan tetap 2 g/cm",
        ],
        "Kepadatan linear menyatakan massa per satuan panjang. Massa setiap potongan kawat adalah kepadatan pada potongan "
        "itu dikali panjangnya, sehingga massa total menjadi integralnya.",
        "Pertama tentukan fungsi kepadatannya, lalu susun potongan massanya, kemudian integralkan, misalnya kepadatan tetap "
        "2 g/cm.",
        "Contoh: kawat 30 cm dengan kepadatan tetap 2 g/cm bermassa 60 g. Latihan: hitung massa kawat 25 cm dengan "
        "kepadatan 3 g/cm.",
        "Pembahasan tidak membahas kawat yang sangat tebal sehingga kepadatannya berubah pada penampang; bentuk itu di luar "
        "cakupan buku ini.",
        "Subbab ini memakai Bab 1 Subbab C dan menjadi dasar bab ini.",
        "Mengalikan kepadatan dengan panjang total padahal kepadatannya berubah sepanjang kawat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kepadatan linear.",
    ),
    s(
        "Massa kawat dengan kepadatan yang berubah",
        "Pembaca mampu menghitung massa kawat dengan kepadatan yang berubah, lalu memeriksa hasilnya dengan kepadatan "
        "rata-rata.",
        [
            "Massa total sebagai integral kepadatan",
            "Kepadatan rata-rata sebagai pembanding",
            "Contoh kepadatan 1 + 0,1x pada [0, 2]",
        ],
        "Massa kawat dengan kepadatan berubah dihitung dengan mengintegralkan kepadatannya sepanjang kawat. Hasilnya dapat "
        "diperiksa dengan mengalikan kepadatan rata-rata dengan panjangnya.",
        "Pertama susun kepadatannya, lalu integralkan pada panjangnya, kemudian periksa dengan rata-ratanya, misalnya "
        "1 + 0,1x.",
        "Contoh: kepadatan 1 + 0,1x gram per sentimeter pada x dari 0 sampai 20 cm memberi massa 40 gram. Latihan: "
        "hitung massa untuk kepadatan 2 + 0,5x gram per sentimeter pada x dari 0 sampai 10 cm.",
        "Pembahasan tidak membahas perubahan satuan panjang; bentuk itu harus diseragamkan lebih dahulu.",
        "Subbab ini memakai Subbab A dan menjadi penerapan utama.",
        "Mengabaikan satuan panjang yang berbeda antara kepadatan dan batas integral.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 massa kawat.",
    ),
    s(
        "Massa kawat yang berbentuk kurva",
        "Pembaca mampu menghitung massa kawat yang berbentuk kurva, lalu mengganti diferensial panjangnya dengan unsur "
        "busur.",
        [
            "Diferensial panjang menjadi ds",
            "Kepadatan per satuan panjang busur",
            "Contoh kawat lurus dan kawat melengkung",
        ],
        "Kawat yang berbentuk kurva memiliki panjang potongan sebesar ds, bukan dx. Massanya menjadi integral kepadatan "
        "terhadap unsur panjang busur itu.",
        "Pertama tentukan bentuk kurvanya, lalu susun unsur panjangnya, kemudian integralkan kepadatannya, misalnya kawat "
        "melengkung.",
        "Contoh: kawat berbentuk kurva dengan kepadatan tetap 2 g/cm sepanjang 10 cm bermassa 20 g. Latihan: susun integral "
        "massa kawat berbentuk parabola.",
        "Pembahasan tidak membahas penurunan rumus unsur panjang; rumus itu sudah dibahas pada Buku 13 Bab 7.",
        "Subbab ini memakai Subbab A dan Buku 13 Bab 7.",
        "Memakai dx sebagai panjang potongan pada kawat melengkung, sehingga massanya terlalu kecil.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 massa kawat melengkung.",
    ),
    s(
        "Kepadatan rata-rata dan tafsirannya",
        "Pembaca mampu menghitung kepadatan rata-rata kawat, lalu menafsirkan artinya pada bahan.",
        [
            "Kepadatan rata-rata sebagai massa dibagi panjang",
            "Perbedaan dengan kepadatan pada satu titik",
            "Contoh kepadatan linear yang bertambah",
        ],
        "Kepadatan rata-rata adalah massa total dibagi panjang total. Nilai itu berbeda dari kepadatan pada titik tertentu, "
        "dan perbedaannya penting pada bahan yang tidak seragam.",
        "Pertama hitung massa totalnya, lalu bagi dengan panjangnya, kemudian tafsirkan hasilnya, misalnya kepadatan yang "
        "bertambah.",
        "Contoh: kawat dengan kepadatan 1 + 0,1x gram per sentimeter pada [0, 20] cm memiliki kepadatan rata-rata "
        "2 gram per sentimeter. Latihan: hitung kepadatan rata-rata untuk kepadatan 2 + 0,5x pada [0, 10] cm.",
        "Pembahasan tidak membahas sebaran kepadatan secara statistik; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Subbab B dan menjadi tafsiran hasil.",
        "Menyebut kepadatan pada satu titik sebagai kepadatan rata-rata seluruh kawat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 kepadatan rata-rata.",
    ),
    s(
        "Kasus batas: kawat dengan kepadatan yang meledak di satu ujung",
        "Pembaca mampu mengenali kawat dengan kepadatan yang meledak di satu ujung, lalu menyatakan bahwa integralnya "
        "menjadi tak wajar.",
        [
            "Kepadatan yang menuju tak berhingga di ujung",
            "Peralihan ke integral tak wajar",
            "Contoh kepadatan 1/√x",
        ],
        "Kepadatan yang menuju tak berhingga di satu ujung membuat integral massa menjadi tak wajar. Status massanya "
        "ditentukan oleh orde ledakan itu, dan alatnya sudah dibahas pada Buku 12.",
        "Pertama periksa perilaku kepadatannya, lalu pilih alat integralnya, kemudian simpulkan massanya, misalnya 1/√x.",
        "Contoh: kepadatan 1/√x pada (0, 1] memberi massa berhingga 2. Latihan: tentukan status massa untuk kepadatan 1/x "
        "pada (0, 1].",
        "Pembahasan tidak membahas penilaian integral tak wajar secara rinci; cara itu sudah dibahas pada Buku 12 Bab 3.",
        "Subbab ini menutup Bab 5 dan menjadi jembatan ke Buku 12.",
        "Menilai integral biasa pada kepadatan yang meledak, sehingga hasilnya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kepadatan meledak.",
    ),
)
