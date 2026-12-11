# -*- coding: utf-8 -*-
"""bab16_c13.py — Bab 13 Buku 16: Pemeriksaan Keterdiferensialan dan Hubungannya dengan Kekontinuan."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Pemeriksaan Keterdiferensialan dan Hubungannya dengan Kekontinuan",
    "Bab ini menilai kapan sebuah fungsi dijamin dapat didiferensialkan dan bagaimana hubungannya dengan kekontinuan. "
    "Urutan pemeriksaannya tetap: kontinuitas, keberadaan turunan parsial, lalu batas sisa terhadap jarak.",
    "Tanpa bukti epsilon-delta formal dan tanpa gradien; pemeriksaan memakai batas sisa terhadap jarak seperti pada Bab 6.",
    s(
        "Keterdiferensialan penuh menjamin kekontinuan",
        "Pembaca mampu menjelaskan mengapa keterdiferensialan penuh menjamin kekontinuan, lalu menyebutkan arah "
        "implikasi yang tidak berlaku balik.",
        [
            "Keterdiferensialan sebagai syarat lebih kuat",
            "Kekontinuan tidak menjamin keterdiferensialan",
            "Contoh f(x, y) = |x| di titik asal",
        ],
        "Fungsi yang terdiferensialkan penuh di satu titik pasti kontinu di titik itu. Sebaliknya, fungsi yang kontinu "
        "belum tentu terdiferensialkan.",
        "Pertama periksa keterdiferensialannya, lalu simpulkan kekontinuannya, kemudian periksa contoh kebalikannya, "
        "misalnya |x| kontinu tetapi tidak terdiferensialkan di titik asal.",
        "Contoh: f(x, y) = x² + y² terdiferensialkan penuh sehingga kontinu, sedangkan f(x, y) = |x| kontinu tetapi tidak "
        "terdiferensialkan di titik asal. Latihan: tentukan mana yang terdiferensialkan antara xy dan |y| di titik asal.",
        "Pembahasan tidak membuktikan implikasi itu secara formal; implikasi dipakai sebagai urutan pemeriksaan.",
        "Subbab ini memakai kekontinuan Bab 1 dan ketakterturunan Bab 6.",
        "Menyimpulkan fungsi terdiferensialkan karena kontinu, padahal implikasinya tidak berlaku balik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 keterdiferensialan dan "
        "kekontinuan.",
    ),
    s(
        "Urutan pemeriksaan keterdiferensialan",
        "Pembaca mampu menjalankan urutan pemeriksaan keterdiferensialan, lalu menyimpulkan pada langkah yang pertama "
        "gagal.",
        [
            "Langkah kontinuitas lebih dahulu",
            "Langkah keberadaan turunan parsial",
            "Langkah batas sisa terhadap jarak",
        ],
        "Pemeriksaan keterdiferensialan dijalankan berurutan: kontinuitas, keberadaan turunan parsial, lalu batas sisa "
        "terhadap jarak. Kegagalan pada satu langkah sudah cukup untuk menghentikan pemeriksaan.",
        "Pertama periksa kontinuitasnya, lalu periksa turunan parsialnya, kemudian periksa batas sisanya, misalnya "
        "xy/(x² + y²) gagal pada langkah pertama.",
        "Contoh: f(x, y) = xy/(x² + y²) gagal pada langkah kontinuitas, sehingga tidak perlu memeriksa dua langkah "
        "berikutnya. Latihan: jalankan urutan pemeriksaan pada x²/(x² + y²) di titik asal.",
        "Pembahasan tidak membahas pemeriksaan pada daerah; pemeriksaan selalu dilakukan di satu titik.",
        "Subbab ini memakai Subbab A dan ketakterturunan Bab 6.",
        "Memeriksa batas sisa lebih dahulu, sehingga langkah yang lebih sederhana terlewat.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 urutan pemeriksaan.",
    ),
    s(
        "Membedakan turunan parsial dari diferensial penuh",
        "Pembaca mampu membedakan keberadaan turunan parsial dari keterdiferensialan penuh, lalu menjelaskan akibatnya "
        "bagi pendekatan linear.",
        [
            "Turunan parsial sebagai syarat lemah",
            "Diferensial penuh sebagai syarat pendekatan linear",
            "Contoh xy/(x² + y²) dan x² + y²",
        ],
        "Keberadaan turunan parsial hanya menyatakan perilaku pada arah sumbu. Pendekatan linear yang sah memerlukan "
        "keterdiferensialan penuh.",
        "Pertama periksa turunan parsialnya, lalu periksa pendekatan linearnya, kemudian bandingkan hasilnya, misalnya "
        "xy/(x² + y²) memiliki turunan parsial tetapi tidak memiliki pendekatan linear.",
        "Contoh: f(x, y) = xy/(x² + y²) memiliki kedua turunan parsial nol di titik asal tetapi tidak dapat didekati "
        "secara linear di sana. Latihan: jelaskan mengapa x² + y² dapat didekati secara linear di titik asal.",
        "Pembahasan tidak membahas pendekatan linear orde dua; bentuk itu menjadi bahan Buku 18.",
        "Subbab ini memakai Subbab A dan B serta pendekatan linear Bab 7.",
        "Memakai turunan parsial sebagai koefisien pendekatan linear tanpa memeriksa keterdiferensialan penuh.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 pendekatan linear.",
    ),
    s(
        "Keterdiferensialan pada fungsi tiga peubah",
        "Pembaca mampu memeriksa keterdiferensialan penuh fungsi tiga peubah, lalu menyebutkan tambahan syarat "
        "dibandingkan fungsi dua peubah.",
        [
            "Tiga turunan parsial yang harus ada",
            "Sisa terhadap jarak ruang",
            "Contoh f(x, y, z) = x² + y² + z²",
        ],
        "Keterdiferensialan penuh fungsi tiga peubah memerlukan ketiga turunan parsial dan batas sisa terhadap jarak "
        "ruang. Struktur pemeriksaannya sama dengan dua peubah, hanya jumlah sukunya bertambah.",
        "Pertama periksa ketiga turunan parsialnya, lalu susun sisa terhadap pendekatan linear, kemudian bagi dengan jarak "
        "dan ambil batasnya, misalnya x² + y² + z² memberi sisa yang menuju nol.",
        "Contoh: f(x, y, z) = x² + y² + z² terdiferensialkan penuh di setiap titik karena sisanya menuju nol lebih cepat "
        "daripada jarak. Latihan: periksa keterdiferensialan xyz di titik asal.",
        "Pembahasan tidak membahas fungsi tiga peubah yang gagal hanya di satu kurva; bentuk itu hanya disebut sebagai "
        "kasus lanjutan.",
        "Subbab ini memakai Subbab A sampai C dan fungsi tiga peubah Bab 12.",
        "Memeriksa dua turunan parsial saja pada fungsi tiga peubah, sehingga satu arah terlewat.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 keterdiferensialan tiga peubah.",
    ),
    s(
        "Kasus batas: keterdiferensialan yang bergantung pada titik",
        "Pembaca mampu menentukan titik tempat keterdiferensialan gagal, lalu menyatakan akibatnya bagi pemakaian turunan "
        "di sekitar titik itu.",
        [
            "Pemeriksaan di beberapa titik berbeda",
            "Kegagalan yang hanya terjadi di satu titik",
            "Contoh f(x, y) = x²y/(x² + y²)",
        ],
        "Keterdiferensialan dapat bergantung pada titik yang diperiksa. Sebuah fungsi dapat terdiferensialkan di semua "
        "titik kecuali satu titik bermasalah.",
        "Pertama periksa titik bermasalahnya, lalu periksa satu titik lain, kemudian bandingkan hasilnya, misalnya "
        "x²y/(x² + y²) gagal di titik asal tetapi berhasil di (1, 1).",
        "Contoh: f(x, y) = x²y/(x² + y²) tidak terdiferensialkan penuh di titik asal tetapi terdiferensialkan di titik "
        "lain. Latihan: periksa keterdiferensialan xy/(x² + y²) di titik (1, 2).",
        "Pembahasan tidak membahas himpunan titik gagal yang membentuk kurva; seluruh contoh gagal di satu titik.",
        "Subbab ini memakai Subbab B dan D serta menutup rangkaian keterdiferensialan.",
        "Membuang seluruh fungsi karena gagal di satu titik, padahal turunannya tetap sah di titik lain.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.1 keterdiferensialan per titik.",
    ),
)
