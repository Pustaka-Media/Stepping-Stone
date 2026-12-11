# -*- coding: utf-8 -*-
"""bab18_c11.py — Bab 11 Buku 18: Kegagalan Syarat dan Kasus Khusus Pengali Lagrange."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 kasus khusus Lagrange."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kegagalan syarat."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 kasus tepi Lagrange."

BAB = bab(
    "Kegagalan Syarat dan Kasus Khusus Pengali Lagrange",
    "Bab ini menganalisis situasi ketika syarat kecukupan gagal atau kendala tidak memotong secara bersih. "
    "Keputusan akhir memeriksa nilai pada kandidat, uji orde dua, serta nilai pada batas.",
    "Tanpa pembahasan teori kendala singular tingkat lanjut; kasus khusus dibatasi pada kendala sejajar, kendala "
    "berujung, dan gradien kendala yang nol.",
    s(
        "Kendala sejajar yang membuat sistem gagal",
        "Pembaca mampu mengenali kendala sejajar, lalu menjelaskan mengapa sistemnya tidak memberi kandidat yang sah.",
        [
            "Dua kendala dengan gradien sejajar",
            "Tidak ada titik yang memenuhi keduanya",
            "Contoh x + y = 1 dan 2x + 2y = 6",
        ],
        "Kendala sejajar dengan konstanta berbeda tidak berpotongan, sehingga tidak ada kandidat yang sah. Metode Lagrange "
        "tidak dapat dipakai sebelum keadaan itu dikenali.",
        "Pertama bandingkan gradien kedua kendalanya, lalu bandingkan konstantanya, kemudian simpulkan, misalnya x + y = 1 "
        "dan 2x + 2y = 6 sejajar.",
        "Contoh: kendala x + y = 1 dan 2x + 2y = 6 memiliki gradien sejajar dan konstanta tidak sebanding sehingga tidak "
        "berpotongan. Latihan: periksa kendala x − y = 1 dan 3x − 3y = 6.",
        "Pembahasan tidak membahas kendala sejajar yang berimpit; bentuk itu hanya berisi satu kendala saja.",
        "Subbab ini memakai dua kendala Bab 9 dan bidang sejajar Bab 13 Buku 15.",
        "Memaksakan penyelesaian pada kendala sejajar, sehingga muncul jawaban palsu.",
        S1,
    ),
    s(
        "Kendala berujung dan optimum di ujung",
        "Pembaca mampu menangani kendala berujung, lalu memastikan optimum di ujungnya tidak terlewat.",
        [
            "Ujung kendala sebagai kandidat tambahan",
            "Pemeriksaan nilai di setiap ujung",
            "Contoh ruas garis x + y = 4 dengan 0 ≤ x ≤ 4",
        ],
        "Kendala berbentuk ruas garis memiliki ujung yang dapat menjadi tempat optimum. Ujung itu diperiksa terpisah karena "
        "tidak selalu memenuhi syarat gradien sejajar.",
        "Pertama tandai ujung kendalanya, lalu hitung nilai fungsi di setiap ujung, kemudian bandingkan dengan kandidat "
        "Lagrange, misalnya (0, 4) dan (4, 0).",
        "Contoh: f(x, y) = x pada kendala x + y = 4 dengan 0 ≤ x ≤ 4 mencapai nilai terbesar di ujung (4, 0). Latihan: "
        "periksa ujung kendala 0 ≤ y ≤ 3 pada x = 1.",
        "Pembahasan tidak membahas kendala dengan ujung lengkung; seluruh contoh memakai ruas garis.",
        "Subbab ini memakai Subbab A dan tafsir geometris Bab 10.",
        "Mengabaikan ujung kendala karena menganggap semua kandidat berasal dari gradien sejajar.",
        S2,
    ),
    s(
        "Gradien kendala nol di titik kandidat",
        "Pembaca mampu mengenali gradien kendala yang nol di titik kandidat, lalu memilih pemeriksaan pengganti.",
        [
            "Syarat ∇g tidak nol yang gagal",
            "Pemeriksaan langsung pada titik itu",
            "Contoh kendala x² + y² = 0",
        ],
        "Persamaan ∇f = λ ∇g tidak bermakna bila ∇g nol di titik yang diperiksa. Pemeriksaan dilakukan langsung pada "
        "titiknya, bukan melalui pengali.",
        "Pertama hitung ∇g di titik itu, lalu periksa apakah nol, kemudian periksa titiknya langsung, misalnya kendala "
        "x² + y² = 0 hanya berisi titik asal.",
        "Contoh: kendala x² + y² = 0 memiliki gradien nol di titik asal, sehingga nilai fungsinya diperiksa langsung di "
        "titik itu. Latihan: periksa kendala (x − 1)² + y² = 0.",
        "Pembahasan tidak membahas kendala singular yang membentuk kurva; pembahasan dibatasi pada satu titik.",
        "Subbab ini memakai Subbab A dan kasus gradien nol Bab 8.",
        "Menerapkan persamaan pengali pada kendala dengan gradien nol, sehingga sistemnya tidak bermakna.",
        S3,
    ),
    s(
        "Keputusan akhir: nilai, orde dua, dan batas",
        "Pembaca mampu mengambil keputusan akhir optimasi terbatas dengan tiga pemeriksaan, lalu menuliskan kesimpulannya.",
        [
            "Perbandingan nilai pada kandidat",
            "Uji orde dua untuk kandidat dalam",
            "Pemeriksaan nilai pada batas",
        ],
        "Keputusan akhir memerlukan tiga pemeriksaan: perbandingan nilai pada semua kandidat, uji orde dua untuk kandidat "
        "di dalam, dan pemeriksaan nilai pada batas daerah.",
        "Pertama kumpulkan seluruh kandidat, lalu bandingkan nilainya, kemudian periksa batasnya, misalnya nilai terbesar "
        "muncul pada kandidat batas.",
        "Contoh: pada masalah dengan satu kandidat dalam dan dua ujung batas, keputusan diambil setelah ketiga nilai "
        "dibandingkan. Latihan: susun urutan tiga pemeriksaan untuk masalah terbatas sederhana.",
        "Pembahasan tidak membahas bentuk orde dua berkendala secara penuh; uji orde dua dipakai pada arah bebas saja.",
        "Subbab ini memakai Subbab A sampai C dan uji turunan kedua Bab 4.",
        "Mengambil keputusan dari satu kandidat saja, sehingga optimum globalnya belum tentu benar.",
        S1,
    ),
    s(
        "Kasus batas: kandidat yang berimpit",
        "Pembaca mampu mengenali kandidat yang berimpit, lalu menjelaskan akibatnya bagi perbandingan nilai.",
        [
            "Dua kandidat pada titik yang sama",
            "Perbandingan nilai yang menjadi sia-sia",
            "Contoh kendala lingkaran dengan kandidat simetris",
        ],
        "Sebagian kandidat dapat berimpit karena simetri kendala, sehingga perbandingan nilainya tidak menambah informasi. "
        "Kandidat berimpit cukup dihitung satu kali.",
        "Pertama kumpulkan kandidatnya, lalu periksa apakah ada yang berimpit, kemudian hitung nilai tiap titik unik, "
        "misalnya kandidat simetris dapat berimpit.",
        "Contoh: kandidat (1, 1) dan (1, 1) dari dua persamaan berbeda cukup dihitung sekali dengan nilai yang sama. "
        "Latihan: periksa kandidat pada kendala lingkaran simetris.",
        "Pembahasan tidak membahas simetri kendala secara formal; pemeriksaan dilakukan dengan membandingkan koordinat.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus khusus.",
        "Menghitung kandidat berimpit dua kali lalu menyimpulkan ada dua nilai berbeda.",
        S2,
    ),
)
