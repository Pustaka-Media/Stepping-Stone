# -*- coding: utf-8 -*-
"""bab08_c06.py — Bab 6 Buku 08: Teorema Nilai Rata-Rata Klasik."""

from _umum import bab, s

BAB = bab(
    "Teorema Nilai Rata-Rata Klasik",
    "Bab ini menghubungkan laju rata-rata sebuah fungsi dengan keberadaan laju sesaat di titik tertentu pada "
    "selangnya. Teorema ini menjadi induk bagi hampir seluruh isi buku, karena darinya diturunkan batas galat, "
    "ketaksamaan, dan sifat kemonotonan.",
    s(
        "Laju rata-rata dan laju sesaat",
        "Pembaca mampu menghitung laju rata-rata sebuah fungsi pada selang, lalu membandingkannya dengan laju "
        "sesaat di titik tertentu.",
        [
            "Laju rata-rata sebagai (f(b) − f(a))/(b − a)",
            "Laju sesaat sebagai f′(c) di satu titik",
            "Contoh f(x) = x² pada [0, 2] dengan laju rata-rata 2",
        ],
        "Laju rata-rata adalah kemiringan garis yang menghubungkan kedua ujung grafik pada selang. Laju sesaat "
        "adalah kemiringan garis singgung di satu titik. Teorema nilai rata-rata menyatakan keduanya bertemu di "
        "satu titik.",
        "Pertama hitung laju rata-rata pada selang, lalu hitung f′, kemudian cari titik yang membuat f′ sama "
        "dengan laju rata-rata itu, misalnya x² pada [0, 2] memberi laju rata-rata 2 dan titik c = 1.",
        "Contoh: f(x) = x² pada [0, 2] mempunyai laju rata-rata 2 dan laju sesaat 2 di c = 1, sedangkan pada "
        "[0, 3] laju rata-ratanya 3 dengan c = 1,5. Latihan: tentukan c untuk f(x) = x³ pada [0, 2].",
        "Pembahasan tidak membuktikan teorema; pembuktiannya memakai teorema Rolle dan menjadi bahan Buku 39, "
        "sedangkan di sini teorema dipakai sebagai alat.",
        "Subbab ini memakai teorema Rolle Bab 5 dan menjadi dasar Subbab B sampai E.",
        "Menyamakan laju rata-rata dengan nilai fungsi rata-rata, padahal yang pertama adalah kemiringan dan yang "
        "kedua adalah tinggi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 teorema nilai "
        "rata-rata.",
    ),
    s(
        "Pernyataan teorema dan ketiga syaratnya",
        "Pembaca mampu menyatakan teorema nilai rata-rata beserta syaratnya, lalu memeriksa syarat itu sebelum "
        "teorema dipakai.",
        [
            "Syarat kontinu pada [a, b] dan terturunkan pada (a, b)",
            "Kesimpulan: ada c di (a, b) dengan f′(c) = (f(b) − f(a))/(b − a)",
            "Contoh pemeriksaan syarat pada f(x) = √x di [1, 4]",
        ],
        "Teorema nilai rata-rata menyatakan bahwa bila f kontinu pada [a, b] dan terturunkan pada (a, b), maka "
        "terdapat c di dalam selang itu dengan f′(c) sama dengan laju rata-ratanya.",
        "Pertama periksa kekontinuan dan keterturunan, lalu hitung laju rata-ratanya, kemudian selesaikan "
        "persamaan f′(c) untuk c, misalnya √x pada [1, 4] memberi laju rata-rata 1/3 dan c = 9/4.",
        "Contoh: f(x) = √x pada [1, 4] memenuhi syarat MVT dan memberi c = 9/4 karena 1/(2√c) = 1/3. Latihan: "
        "tentukan c untuk f(x) = ln x pada [1, e].",
        "Pembahasan tidak membahas teorema pada selang tak terbatas; seluruh pemakaian di buku ini dibatasi pada "
        "selang tertutup terbatas.",
        "Subbab ini memakai Subbab A dan menjadi dasar Subbab C sampai E.",
        "Menyelesaikan f′(c) tanpa memeriksa apakah c yang diperoleh benar-benar berada di dalam selang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 pernyataan teorema nilai rata-rata.",
    ),
    s(
        "Teorema nilai rata-rata sebagai jaminan, bukan rumus titik",
        "Pembaca mampu menjelaskan bahwa teorema nilai rata-rata menjamin keberadaan titik tanpa memberi rumus "
        "menghitungnya, lalu memakai jaminan itu dengan benar.",
        [
            "Perbedaan jaminan keberadaan dan rumus penghitungan",
            "Pemakaian jaminan untuk menyimpulkan sifat fungsi tanpa mencari c",
            "Contoh penurunan batas galat yang tidak menuntut nilai c",
        ],
        "Jaminan keberadaan adalah pernyataan bahwa sesuatu ada, tanpa menyebut cara menghitungnya. Teorema nilai "
        "rata-rata bersifat demikian, dan justru jaminan itulah yang dipakai pada pembatasan galat serta "
        "pembuktian ketaksamaan.",
        "Pertama tandai besaran yang hendak dibatasi, lalu pakai jaminan keberadaan c untuk menyusun batasnya, "
        "kemudian hilangkan c dengan memakai batas turunannya, misalnya |f(b) − f(a)| = |f′(c)|(b − a) ≤ "
        "M(b − a).",
        "Contoh: bila |f′| ≤ 3 pada selang dengan panjang 0,5, maka selisih nilai fungsi di kedua ujung paling "
        "besar 1,5 tanpa perlu mengetahui letak c. Latihan: batasi selisih ln 1,1 dan ln 1 dengan cara ini.",
        "Pembahasan memakai jaminan ini sebagai dasar Bab 7 dan Bab 10; penurunan batas galat orde dua yang "
        "memerlukan teorema yang lebih umum dilakukan pada Bab 11.",
        "Subbab ini memakai Subbab B dan menjadi kunci seluruh buku ini.",
        "Berusaha menghitung c untuk setiap pemakaian teorema, padahal banyak kesimpulan tidak menuntut nilainya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 jaminan keberadaan pada teorema nilai "
        "rata-rata.",
    ),
    s(
        "Menafsirkan teorema pada gerak dan laju",
        "Pembaca mampu menafsirkan teorema nilai rata-rata pada besaran gerak, lalu menyatakan hasilnya dalam "
        "kalimat yang dapat diperiksa.",
        [
            "Tafsiran: laju rata-rata pada selang waktu dicapai sesaat di suatu waktu",
            "Pemeriksaan bahwa tafsiran itu masuk akal pada gerak yang berhenti di tengah",
            "Contoh perjalanan 120 km dalam 2 jam",
        ],
        "Tafsiran gerak adalah pembacaan teorema pada besaran jarak dan waktu. Teorema menjamin bahwa laju "
        "rata-rata sebuah perjalanan pernah terjadi sesaat, sekalipun lajunya berubah-ubah.",
        "Pertama hitung laju rata-rata perjalanan, lalu nyatakan jaminan teorema, kemudian periksa kasus khusus "
        "seperti kendaraan yang berhenti, misalnya 120 km dalam 2 jam berarti laju 60 km/jam pernah terjadi.",
        "Contoh: perjalanan 120 km dalam 2 jam memberi laju rata-rata 60 km/jam, sehingga pada suatu saat "
        "kecepatannya tepat 60 km/jam walaupun pernah berhenti. Latihan: tafsirkan teorema untuk perjalanan 90 km "
        "dalam 1,5 jam.",
        "Pembahasan tidak membahas gerak dengan laju yang tidak kontinu, misalnya loncatan kecepatan mendadak; "
        "syarat kontinu tetap dipegang.",
        "Subbab ini memakai Subbab C dan menjadi contoh penerapan Bab 18.",
        "Menyimpulkan kendaraan selalu bergerak 60 km/jam, padahal yang dijamin hanya adanya satu saat dengan laju "
        "itu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 tafsiran teorema "
        "nilai rata-rata pada gerak.",
    ),
    s(
        "Kasus batas: teorema yang tidak menjamin ketunggalan titik c",
        "Pembaca mampu menunjukkan fungsi dengan lebih dari satu titik c, lalu menjelaskan mengapa teorema tetap "
        "sah.",
        [
            "Contoh fungsi berosilasi dengan beberapa titik c",
            "Perbedaan jaminan keberadaan dan jaminan ketunggalan",
            "Contoh f(x) = x³ − 3x pada selang simetris",
        ],
        "Ketunggalan titik c adalah keadaan ketika hanya ada satu titik yang memenuhi kesimpulan teorema. Teorema "
        "nilai rata-rata tidak menjamin ketunggalan itu, sehingga keberadaan beberapa titik c tetap sah.",
        "Pertama hitung laju rata-rata, lalu selesaikan persamaan f′(c) sama dengan laju itu, kemudian periksa "
        "banyaknya jawaban di dalam selang, misalnya x³ − 3x pada [−2, 2] memberi laju rata-rata 1 dengan dua "
        "titik c.",
        "Contoh: f(x) = x³ − 3x pada [−2, 2] mempunyai laju rata-rata 1 dan dua titik c, yaitu ±2/√3. Latihan: "
        "tentukan banyak titik c untuk f(x) = sin x pada [0, 2π].",
        "Pembahasan berhenti pada contoh dua titik; fungsi dengan tak hingga titik c tidak dibahas karena tidak "
        "menambah pemahaman baru.",
        "Subbab ini menutup Bab 6 dan menyiapkan Bab 7.",
        "Menyimpulkan teorema salah karena ada dua titik c, padahal teoremanya hanya menjamin paling sedikit satu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 ketunggalan titik c pada teorema nilai "
        "rata-rata.",
    ),
)
