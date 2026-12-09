# -*- coding: utf-8 -*-
"""bab14_c10.py — Bab 10 Buku 14: Nilai Rata-Rata pada Model Ekonomi dan Sosial."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Nilai Rata-Rata pada Model Ekonomi dan Sosial",
    "Bab ini memakai nilai rata-rata pada model ekonomi dan sosial. Yang ditekankan adalah pemilihan fungsi yang tepat dan "
    "penafsiran hasilnya, bukan teori ekonominya.",
    s(
        "Rata-rata laju produksi",
        "Pembaca mampu menghitung rata-rata laju produksi, lalu menafsirkannya sebagai kapasitas tetap yang setara.",
        [
            "Laju produksi sebagai fungsi waktu",
            "Rata-rata sebagai kapasitas tetap setara",
            "Contoh laju 100 + 10t satuan per jam pada [0, 4]",
        ],
        "Rata-rata laju produksi adalah kapasitas tetap yang menghasilkan jumlah produksi sama pada selang itu. Tafsiran "
        "itu memudahkan perencanaan karena satu angka mewakili seluruh selang.",
        "Pertama hitung jumlah produksinya, lalu bagi dengan panjang waktunya, kemudian tafsirkan, misalnya 100 + 10t.",
        "Contoh: laju 100 + 10t satuan per jam pada [0, 4] memiliki rata-rata 120 satuan per jam. Latihan: hitung rata-rata "
        "laju 80 + 5t pada [0, 6].",
        "Pembahasan tidak membahas perencanaan produksi secara rinci; bentuk itu menjadi bahan pelajaran manajemen.",
        "Subbab ini memakai Bab 8 Subbab D dan menjadi penerapan pertama.",
        "Mengambil laju pada akhir selang sebagai rata-ratanya, sehingga angkanya terlalu tinggi.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 rata-rata produksi.",
    ),
    s(
        "Rata-rata biaya per satuan",
        "Pembaca mampu menghitung rata-rata biaya per satuan, lalu membandingkannya dengan biaya pada satu titik.",
        [
            "Biaya total sebagai integral biaya marginal",
            "Rata-rata biaya per satuan",
            "Contoh biaya marginal 20 + 2x pada [0, 10]",
        ],
        "Biaya total diperoleh dari integral biaya marginal, dan rata-rata biaya per satuan adalah biaya total dibagi jumlah "
        "satuannya. Nilai itu berbeda dari biaya marginal pada satu titik.",
        "Pertama integralkan biaya marginalnya, lalu bagi dengan jumlah satuannya, kemudian tafsirkan, misalnya 20 + 2x.",
        "Contoh: biaya marginal 20 + 2x pada [0, 10] memberi biaya total 300 dan rata-rata 30 per satuan. Latihan: hitung "
        "rata-rata biaya untuk biaya marginal 10 + 4x pada [0, 4].",
        "Pembahasan tidak membahas biaya tetap; bentuk itu ditambahkan di luar integral.",
        "Subbab ini memakai Subbab A dan menjadi penerapan biaya.",
        "Menyebut biaya marginal pada satu titik sebagai rata-rata biaya per satuan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.5 rata-rata biaya.",
    ),
    s(
        "Rata-rata pada data penduduk dan kepadatan",
        "Pembaca mampu menghitung rata-rata kepadatan penduduk, lalu menafsirkannya pada wilayah memanjang.",
        [
            "Kepadatan sebagai fungsi jarak",
            "Rata-rata kepadatan sepanjang wilayah",
            "Contoh kepadatan 200 + 20x jiwa per kilometer pada [0, 5]",
        ],
        "Pada wilayah yang dimodelkan memanjang, kepadatan penduduk dinyatakan sebagai fungsi jarak. Rata-ratanya memberi "
        "gambaran satu angka yang mewakili seluruh wilayah.",
        "Pertama susun fungsi kepadatannya, lalu hitung rata-ratanya, kemudian tafsirkan, misalnya 200 + 20x.",
        "Contoh: kepadatan 200 + 20x jiwa per kilometer pada [0, 5] memiliki rata-rata 250 jiwa per kilometer. Latihan: "
        "hitung rata-rata kepadatan 150 + 30x pada [0, 4].",
        "Pembahasan tidak membahas wilayah dua dimensi; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Subbab A dan B dan menjadi penerapan sosial.",
        "Mengalikan kepadatan rata-rata dengan panjang wilayah tanpa memeriksa satuannya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 rata-rata kepadatan.",
    ),
    s(
        "Rata-rata pada fungsi yang naik tajam",
        "Pembaca mampu menafsirkan rata-rata pada fungsi yang naik tajam, lalu menjelaskan mengapa rata-rata lebih dekat ke "
        "nilai rendah.",
        [
            "Fungsi naik tajam di ujung selang",
            "Rata-rata lebih dekat ke nilai awal",
            "Contoh fungsi kuadrat pada selang lebar",
        ],
        "Pada fungsi yang naik tajam, rata-rata lebih dekat ke nilai awalnya karena sebagian besar selang ditempati nilai "
        "rendah. Tafsiran itu penting agar rata-rata tidak disalahartikan sebagai nilai tengah.",
        "Pertama hitung rata-ratanya, lalu bandingkan dengan nilai tengah selang, kemudian tafsirkan, misalnya fungsi "
        "kuadrat.",
        "Contoh: y = x² pada [0, 6] memiliki rata-rata 12, sedangkan nilai di tengah selang adalah 9 dan nilai di ujung "
        "36. Latihan: bandingkan rata-rata dan nilai tengah untuk y = x³ pada [0, 3].",
        "Pembahasan tidak membahas sebaran nilai fungsi; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Subbab A dan menjadi tafsiran hati-hati.",
        "Menyebut rata-rata sebagai nilai tengah selang, sehingga tafsirannya menyesatkan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 fungsi naik tajam.",
    ),
    s(
        "Kasus batas: rata-rata pada selang yang dipilih sembarang",
        "Pembaca mampu menunjukkan bagaimana rata-rata berubah ketika selangnya diubah, lalu menjelaskan akibatnya pada "
        "laporan.",
        [
            "Rata-rata bergantung pada selang",
            "Bahaya memilih selang yang menguntungkan",
            "Contoh laju pada dua selang berbeda",
        ],
        "Rata-rata fungsi bergantung pada selang yang dipilih. Melaporkan rata-rata tanpa menyebut selangnya membuat angkanya "
        "tidak dapat ditafsirkan, dan pemilihan selang yang menguntungkan dapat menyesatkan.",
        "Pertama tetapkan selangnya, lalu hitung rata-ratanya, kemudian sebutkan selang itu pada laporan, misalnya laju pada "
        "dua selang.",
        "Contoh: laju 100 + 10t memiliki rata-rata 105 pada [0, 1] dan 120 pada [0, 4]. Latihan: hitung rata-rata laju itu "
        "pada [0, 2].",
        "Pembahasan tidak membahas pemilihan selang yang sah secara statistik; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini menutup Bab 10 dan menjadi peringatan pelaporan.",
        "Melaporkan rata-rata tanpa selangnya, sehingga angkanya tidak dapat diperiksa.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 ketergantungan selang.",
    ),
)
