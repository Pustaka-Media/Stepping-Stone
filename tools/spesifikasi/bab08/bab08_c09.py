# -*- coding: utf-8 -*-
"""bab08_c09.py — Bab 9 Buku 08: Teorema Nilai Rata-Rata Cauchy."""

from _umum import bab, s

BAB = bab(
    "Teorema Nilai Rata-Rata Cauchy",
    "Bab ini memperluas teorema nilai rata-rata pada dua fungsi dan menyiapkan dasar bagi aturan bentuk tak "
    "tentu. Bentuk teoremanya menyerupai perbandingan dua laju rata-rata, dan justru perbandingan itu yang "
    "dipakai untuk membandingkan dua fungsi yang sama-sama menuju nol.",
    s(
        "Pernyataan teorema nilai rata-rata Cauchy",
        "Pembaca mampu menyatakan teorema nilai rata-rata Cauchy beserta syaratnya, lalu membedakannya dari "
        "teorema nilai rata-rata klasik.",
        [
            "Syarat: f dan g kontinu pada [a, b], terturunkan pada (a, b), dan g′ tidak nol",
            "Kesimpulan: ada c dengan f′(c)/g′(c) = (f(b) − f(a))/(g(b) − g(a))",
            "Contoh f(x) = x² dan g(x) = x³ pada [1, 2]",
        ],
        "Teorema nilai rata-rata Cauchy menyatakan bahwa perbandingan dua selisih nilai fungsi sama dengan "
        "perbandingan turunan keduanya di suatu titik. Berbeda dari bentuk klasik, yang dibandingkan adalah dua "
        "fungsi sekaligus.",
        "Pertama periksa syarat kedua fungsi, lalu hitung selisih nilai di kedua ujung, kemudian selesaikan "
        "persamaan perbandingan turunannya, misalnya x² dan x³ pada [1, 2] memberi 3/7.",
        "Contoh: f(x) = x² dan g(x) = x³ pada [1, 2] memberi perbandingan selisih 3/7, dan persamaan 2c/(3c²) = "
        "3/7 menghasilkan c = 14/9 ≈ 1,5556. Latihan: tentukan c untuk f(x) = sin x dan g(x) = cos x pada "
        "[0, π/2].",
        "Pembahasan tidak menuntut pembuktian teorema; pembuktiannya memakai fungsi bantu dan menjadi bahan Buku "
        "39, sedangkan di sini teorema dipakai sebagai alat.",
        "Subbab ini memakai Bab 6 Subbab B dan menjadi dasar Subbab B sampai E.",
        "Membagi dengan g(b) − g(a) yang mungkin nol, sehingga bentuk perbandingannya tidak terdefinisi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.4 teorema nilai "
        "rata-rata umum.",
    ),
    s(
        "Peran g′ yang tidak nol pada teorema",
        "Pembaca mampu menjelaskan mengapa syarat g′ tidak nol diperlukan, lalu menunjukkan akibatnya bila syarat "
        "itu dilanggar.",
        [
            "Alasan syarat: pembagian dengan g′ harus sah di titik c",
            "Contoh pelanggaran ketika g′(c) = 0 sehingga perbandingan tidak terdefinisi",
            "Contoh g(x) = x² pada selang simetris yang g′ nol di tengah",
        ],
        "Syarat g′ tidak nol menjamin bahwa perbandingan turunan di titik c selalu terdefinisi. Bila g′ nol di "
        "dalam selang, titik c yang dijamin teorema dapat jatuh tepat di sana dan perbandingannya menjadi tak "
        "berarti.",
        "Pertama periksa apakah g′ pernah nol di dalam selang, lalu bila ya geser selangnya, kemudian selesaikan "
        "perbandingannya, misalnya g(x) = x² pada [−1, 1] mempunyai g′(0) = 0 sehingga selangnya harus diubah.",
        "Contoh: untuk g(x) = x² pada [1, 2] syarat terpenuhi karena g′ = 2x tidak nol, sedangkan pada [−1, 1] "
        "syarat itu dilanggar di x = 0. Latihan: periksa syarat g′ untuk g(x) = cos x pada [0, π].",
        "Pembahasan hanya membahas syarat itu sebagai keperluan pembagian; pembahasan formal tentang titik singular "
        "tidak diulang dari Buku 06.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Mengabaikan syarat g′ tidak nol, sehingga hasil perbandingannya berupa pembagian oleh nol.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 syarat pada teorema nilai rata-rata umum.",
    ),
    s(
        "Hubungan dengan aturan bentuk tak tentu",
        "Pembaca mampu menjelaskan bagaimana teorema Cauchy mendasari aturan bentuk tak tentu 0/0, lalu memakainya "
        "pada satu contoh sederhana.",
        [
            "Bentuk 0/0 yang muncul ketika kedua selisih nol",
            "Penyusunan perbandingan turunan sebagai pengganti perbandingan nilai",
            "Contoh sin x/x ketika x menuju 0",
        ],
        "Bentuk tak tentu adalah perbandingan yang kedua bagiannya menuju nol atau tak hingga, sehingga nilainya "
        "tidak langsung terbaca. Teorema Cauchy menunjukkan bahwa perbandingan semacam itu dapat digantikan oleh "
        "perbandingan turunannya.",
        "Pertama pastikan bentuknya 0/0, lalu susun perbandingan turunan kedua fungsinya, kemudian hitung limitnya, "
        "misalnya sin x/x memberi cos x/1 yang menuju 1.",
        "Contoh: sin x/x pada x menuju 0 berbentuk 0/0, dan perbandingan turunannya cos x/1 menuju 1 sehingga "
        "limitnya 1. Latihan: tentukan limit (e^x − 1)/x ketika x menuju 0.",
        "Pembahasan hanya memakai aturan itu pada bentuk 0/0 dan tidak membahas bentuk ∞/∞ secara rinci; aturan "
        "L'Hôpital secara menyeluruh sudah dibahas pada Buku 03 Bab 14.",
        "Subbab ini memakai Subbab A dan menjadi bukti asal aturan yang sudah dipakai pada Buku 03.",
        "Memakai aturan bentuk tak tentu pada perbandingan yang bukan 0/0 atau ∞/∞, sehingga hasilnya tidak sah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 dasar aturan bentuk tak tentu.",
    ),
    s(
        "Membandingkan dua laju perubahan dengan teorema Cauchy",
        "Pembaca mampu membandingkan dua laju perubahan melalui teorema Cauchy, lalu menafsirkan hasilnya pada "
        "besaran terapan.",
        [
            "Perbandingan laju dua besaran yang berubah bersama",
            "Tafsiran hasil sebagai perbandingan kepekaan",
            "Contoh perbandingan laju dua model pertumbuhan",
        ],
        "Perbandingan laju adalah hasil bagi dua turunan yang menunjukkan besaran mana yang berubah lebih cepat "
        "pada titik tertentu. Teorema Cauchy menjamin perbandingan itu juga berlaku untuk rata-rata pada selang.",
        "Pertama tentukan kedua besaran sebagai fungsi peubah bersama, lalu susun perbandingan turunannya, kemudian "
        "tafsirkan hasilnya, misalnya perbandingan turunan x² dan x³ adalah 2/(3x).",
        "Contoh: untuk besaran x² dan x³ pada x = 2, perbandingan lajunya 2(2)/(3(4)) = 1/3 sehingga besaran ketiga "
        "berubah tiga kali lebih cepat. Latihan: bandingkan laju x dan ln x pada x = 2.",
        "Pembahasan tidak membahas perbandingan laju pada besaran yang tidak sepeubah; keadaan itu memerlukan "
        "bahan buku lanjutan dan tidak termasuk cakupan.",
        "Subbab ini memakai Subbab A dan menjadi bahan tafsiran Bab 18.",
        "Membalik perbandingan turunan, sehingga kesimpulan tentang besaran mana yang lebih cepat menjadi "
        "terbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.4 perbandingan laju "
        "melalui teorema Cauchy.",
    ),
    s(
        "Kasus batas: teorema Cauchy yang tidak dapat dipakai karena selangnya memuat titik stasioner g",
        "Pembaca mampu menunjukkan keadaan ketika teorema Cauchy tidak dapat dipakai, lalu memilih selang lain yang "
        "memenuhi syarat.",
        [
            "Contoh g dengan titik stasioner di dalam selang yang diminta",
            "Pemilihan selang baru yang menghindari titik itu",
            "Contoh g(x) = sin x pada selang yang memuat π/2",
        ],
        "Titik stasioner g adalah titik tempat g′ = 0. Bila titik itu berada di dalam selang, teorema Cauchy tidak "
        "dapat dipakai, sehingga selangnya harus dipecah atau digeser.",
        "Pertama cari titik tempat g′ = 0, lalu periksa apakah titik itu di dalam selang, kemudian pecah selangnya "
        "di titik itu, misalnya g(x) = sin x pada [0, π] harus dipecah di π/2.",
        "Contoh: untuk g(x) = sin x pada [0, π], titik π/2 membuat g′ = 0 sehingga teorema dipakai pada [0, π/2] "
        "atau [π/2, π] secara terpisah. Latihan: periksa penggunaan teorema Cauchy untuk g(x) = x² − 4x pada "
        "[1, 5].",
        "Pembahasan berhenti pada pemecahan selang; pemakaian teorema pada selang tak terbatas tidak dibahas karena "
        "di luar cakupan buku ini.",
        "Subbab ini menutup Bab 9 dan menyiapkan Bab 10.",
        "Memakai teorema pada selang yang memuat titik stasioner, sehingga hasilnya bergantung pada pembagian oleh "
        "nol.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 titik stasioner pada teorema Cauchy.",
    ),
)
