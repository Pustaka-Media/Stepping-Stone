# -*- coding: utf-8 -*-
"""bab08_c17.py — Bab 17 Buku 08: Kesalahan Umum Penulisan Galat dan Notasi Diferensial."""

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Penulisan Galat dan Notasi Diferensial",
    "Bab ini menghimpun kesalahan penulisan batas galat, salah tanda, dan tertukarnya diferensial dengan selisih "
    "terhingga. Kesalahan semacam ini jarang merusak gagasan, tetapi membuat hasil tidak dapat diperiksa, sehingga "
    "perbaikannya terutama menyangkut kerapian penulisan.",
    s(
        "Menulis batas galat sebagai galat yang pasti terjadi",
        "Pembaca mampu membedakan penulisan batas galat dari penulisan galat yang terukur, lalu menyusun kalimat "
        "yang benar untuk masing-masing.",
        [
            "Kata yang tepat: \u201cpaling besar\u201d untuk batas dan \u201csekitar\u201d untuk galat terukur",
            "Kesalahan lazim: menulis galat = batas",
            "Contoh penulisan batas dan galat sebenarnya pada satu hampiran",
        ],
        "Penulisan batas galat menuntut kata yang menyatakan jaminan, sedangkan penulisan galat terukur menuntut "
        "kata yang menyatakan perkiraan. Mencampur keduanya membuat hasil tidak dapat dibedakan mana yang dijamin "
        "dan mana yang diukur.",
        "Pertama tentukan apakah angka yang ditulis berasal dari batas atau dari pengukuran, lalu pilih kata yang "
        "sesuai, kemudian periksa apakah kalimatnya masih benar bila galatnya berubah, misalnya \u201cgalat paling "
        "besar 0,0012\u201d dan \u201cgalat sekitar 0,0011\u201d.",
        "Contoh: pada hampiran √(1 + 0,1) batas galatnya 0,00125 dan galat sebenarnya 0,00119, sehingga penulisan "
        "yang tepat membedakan keduanya. Latihan: perbaiki kalimat \u201cgalatnya 0,00125\u201d pada laporan "
        "hampiran itu.",
        "Pembahasan hanya menyangkut penulisan; perhitungan batas dan galatnya sendiri sudah dibahas pada Bab 3 dan "
        "tidak diulang.",
        "Subbab ini memakai Bab 3 Subbab D dan menjadi butir pertama daftar periksa Subbab E.",
        "Menuliskan batas sebagai galat yang pasti terjadi, sehingga laporan tampak memberi jaminan yang sebenarnya "
        "tidak ada.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 penulisan batas galat.",
    ),
    s(
        "Mencampur dx dengan Δx dan dy dengan Δy",
        "Pembaca mampu membedakan penulisan dx dan Δx, lalu menjelaskan kapan masing-masing dipakai pada perhitungan.",
        [
            "dx sebagai perubahan kecil yang dipakai dalam diferensial",
            "Δx sebagai perubahan sebenarnya yang berhingga",
            "Contoh y = x² dengan dx = 0,02 dan Δy = 0,1204",
        ],
        "dx adalah perubahan kecil yang dipakai di dalam rumus diferensial, sedangkan Δx adalah perubahan sebenarnya "
        "yang dapat berhingga. Pada perhitungan nyata keduanya sering bernilai sama, tetapi perannya berbeda.",
        "Pertama tentukan apakah perubahan itu dipakai sebagai masukan rumus atau sebagai selisih terukur, lalu "
        "pilih lambangnya, kemudian periksa hasilnya, misalnya dy = f′(x)dx tetapi Δy dihitung dari nilai fungsi.",
        "Contoh: pada y = x² dengan perubahan 0,02 diperoleh dy = 0,12 dan Δy = 0,1204, sehingga selisihnya 0,0004 "
        "adalah galat hampirannya. Latihan: hitung dy dan Δy untuk y = x³ dari 2 ke 2,01.",
        "Pembahasan tidak membahas dx sebagai bentuk diferensial dalam integral; pemakaian itu berada di buku "
        "lanjutan dan tidak termasuk cakupan.",
        "Subbab ini memakai Bab 2 Subbab B dan menjadi butir kedua daftar periksa Subbab E.",
        "Menuliskan Δy sebagai dy pada hasil pengukuran, sehingga selisih hampiran dan kenyataan tidak pernah "
        "terlihat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 perbedaan "
        "diferensial dan selisih terhingga.",
    ),
    s(
        "Kesalahan tanda pada galat dan pada batas galat",
        "Pembaca mampu menemukan kesalahan tanda pada penulisan galat, lalu memperbaikinya dengan memakai nilai "
        "mutlak.",
        [
            "Galat sebagai selisih bertanda dan sebagai jarak",
            "Kewajiban nilai mutlak pada batas galat",
            "Contoh galat −0,03 yang ditulis sebagai batas",
        ],
        "Galat dapat ditulis bertanda untuk menunjukkan arah penyimpangan, tetapi batas galat selalu berupa bilangan "
        "tak negatif karena menyatakan jarak. Mencampur keduanya membuat batas dapat bernilai negatif.",
        "Pertama tentukan apakah angka itu menyatakan arah atau jarak, lalu pakai tanda hanya untuk arah, kemudian "
        "pakai nilai mutlak untuk batas, misalnya galat −0,03 berarti hampiran terlalu kecil sebesar 0,03.",
        "Contoh: penulisan \u201cgalat ≤ −0,03\u201d tidak bermakna sebagai batas, sedangkan \u201cgalat = −0,03 "
        "dengan besar 0,03\u201d bermakna. Latihan: perbaiki penulisan \u201c|galat| ≥ 0,02\u201d pada laporan.",
        "Pembahasan tidak mengulang sifat nilai mutlak yang sudah dibahas pada Buku 01 Bab 3; yang ditekankan hanya "
        "pemakaiannya pada penulisan galat.",
        "Subbab ini memakai Subbab A dan menjadi butir ketiga daftar periksa Subbab E.",
        "Menuliskan batas galat negatif, sehingga pernyataannya tidak lagi menyatakan jaminan apa pun.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 penulisan galat bertanda dan tak bertanda.",
    ),
    s(
        "Menulis notasi orde galat secara berlebihan",
        "Pembaca mampu memakai notasi orde galat secara tepat, lalu menghindari pemakaian yang menyiratkan ketelitian "
        "yang tidak ada.",
        [
            "Arti O(x²) yang hanya menyatakan laju, bukan besaran",
            "Kesalahan lazim: menulis galat = O(x²) lalu memperlakukannya sebagai angka",
            "Contoh penulisan yang tepat pada hampiran fungsi",
        ],
        "Notasi orde menyatakan laju penyusutan galat, bukan besar galatnya. Menuliskannya sebagai angka membuat "
        "pembaca mengira ada jaminan kuantitatif padahal tidak ada.",
        "Pertama tentukan apakah yang dibutuhkan besaran atau laju, lalu pakai notasi orde hanya untuk laju, kemudian "
        "pakai batas galat untuk besaran, misalnya \u201cgalat berorde x²\u201d dan \u201cgalat paling besar "
        "0,0012\u201d.",
        "Contoh: penulisan \u201cgalat = O(x²) = 0,01\u201d keliru, sedangkan \u201cgalat berorde x² dan pada x = "
        "0,1 besarnya 0,00119\u201d tepat. Latihan: perbaiki kalimat \u201cgalatnya O(x³), yaitu 0,002\u201d.",
        "Pembahasan hanya menyangkut ketepatan penulisan; penurunan orde galat sudah dibahas pada Bab 4 dan tidak "
        "diulang.",
        "Subbab ini memakai Bab 1 Subbab D dan Bab 4 Subbab B, lalu menjadi butir keempat daftar periksa Subbab E.",
        "Memakai notasi orde sebagai pengganti angka, sehingga laporan tidak memuat jaminan yang dapat diperiksa.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 pemakaian notasi orde.",
    ),
    s(
        "Daftar periksa dan latihan memperbaiki laporan",
        "Pembaca mampu menjalankan daftar periksa lima butir pada sebuah laporan hampiran, lalu memperbaiki "
        "kesalahannya.",
        [
            "Lima butir periksa: kata batas, lambang dx dan Δx, tanda, notasi orde, dan satuan",
            "Latihan memperbaiki laporan yang sengaja dibuat salah",
            "Pencatatan kesalahan yang paling sering muncul pada laporan sendiri",
        ],
        "Daftar periksa laporan adalah rangkaian lima pertanyaan yang dijawab sebelum laporan diserahkan. Setiap "
        "butir merujuk satu kesalahan penulisan yang sudah dibahas pada subbab sebelumnya.",
        "Pertama jawab kelima butir secara tertulis, lalu cocokkan dengan laporan, kemudian perbaiki "
        "ketidakcocokannya, misalnya butir satuan menuntut satuan cm³ pada hasil taksiran isi.",
        "Contoh: laporan \u201cgalat ≤ 0,0012 dengan dy = 0,12\u201d lolos daftar periksa bila kata batas dan lambang "
        "diferensialnya sudah tepat. Latihan: perbaiki laporan yang menulis \u201cΔy = dy = 1,5\u201d untuk perubahan "
        "isi kubus.",
        "Pembahasan berbatas pada penulisan laporan hampiran; kesalahan hitungan itu sendiri diperiksa melalui "
        "langkah-langkah pada Bab 3 sampai Bab 14.",
        "Subbab ini menutup Bab 17 dan menjadi bekal pemeriksaan Bab 18 serta Bab 19.",
        "Menjalankan daftar periksa secara lisan tanpa menuliskannya, sehingga butir yang terlewat tidak pernah "
        "ketahuan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 pemeriksaan "
        "penulisan hasil hampiran.",
    ),
)
