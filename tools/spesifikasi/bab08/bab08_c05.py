# -*- coding: utf-8 -*-
"""bab08_c05.py — Bab 5 Buku 08: Teorema Rolle."""

from _umum import bab, s

BAB = bab(
    "Teorema Rolle",
    "Bab ini menyatakan dan membahas syarat teorema Rolle sebagai fondasi sebelum teorema nilai rata-rata. "
    "Teoremanya sederhana, yaitu bila kedua ujung bernilai sama maka ada titik dengan garis singgung mendatar, "
    "tetapi syaratnya justru bagian yang paling sering dilanggar dalam pemakaian.",
    s(
        "Pernyataan teorema Rolle dan ketiga syaratnya",
        "Pembaca mampu menyatakan teorema Rolle beserta ketiga syaratnya, lalu menjelaskan peran setiap syarat "
        "pada kesimpulan teorema.",
        [
            "Syarat kontinu pada selang tertutup [a, b]",
            "Syarat terturunkan pada selang terbuka (a, b) dan syarat f(a) = f(b)",
            "Kesimpulan: ada c di (a, b) dengan f′(c) = 0",
        ],
        "Teorema Rolle menyatakan bahwa bila f kontinu pada [a, b], terturunkan pada (a, b), dan f(a) = f(b), "
        "maka terdapat paling sedikit satu titik c di dalam (a, b) dengan f′(c) = 0.",
        "Pertama periksa ketiga syaratnya satu per satu, lalu pastikan kedua nilai ujung sama, kemudian cari titik "
        "dengan garis singgung mendatar, misalnya f(x) = x² − 4x + 3 pada [1, 3] memberi c = 2.",
        "Contoh: f(x) = x² − 4x + 3 memenuhi ketiga syarat pada [1, 3] karena f(1) = f(3) = 0, dan titik c = 2 "
        "memenuhi f′(2) = 0. Latihan: periksa syarat Rolle untuk f(x) = x³ − x pada [−1, 1].",
        "Pembahasan tidak menuntut pembuktian teorema; pembuktiannya bersandar pada teorema nilai ekstrem dan "
        "menjadi bahan Buku 39, sedangkan di sini teorema dipakai sebagai alat.",
        "Subbab ini memakai kekontinuan Buku 03 Bab 9 dan menjadi dasar Subbab B sampai E.",
        "Memakai teorema Rolle hanya dengan syarat f(a) = f(b), padahal kekontinuan dan keterturunan juga "
        "diperlukan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 teorema Rolle.",
    ),
    s(
        "Menunjukkan syarat yang gagal dan akibatnya",
        "Pembaca mampu menunjukkan contoh fungsi yang melanggar satu syarat Rolle sehingga kesimpulannya tidak "
        "berlaku, lalu menunjuk syarat mana yang gagal.",
        [
            "Pelanggaran kekontinuan di ujung selang",
            "Pelanggaran keterturunan di dalam selang, misalnya titik sudut",
            "Contoh f(x) = |x| pada [−1, 1] yang gagal karena tidak terturunkan di 0",
        ],
        "Syarat yang gagal adalah syarat yang tidak dipenuhi fungsi pada selang tertentu. Menunjukkan syarat yang "
        "gagal sekaligus menunjukkan mengapa kesimpulan teorema tidak berlaku pada fungsi tersebut.",
        "Pertama periksa ketiga syarat berurutan, lalu tandai syarat yang gagal, kemudian tunjukkan bahwa tidak ada "
        "titik dengan f′ = 0, misalnya |x| pada [−1, 1] tidak terturunkan di 0 dan tidak pernah mempunyai "
        "kemiringan nol.",
        "Contoh: f(x) = |x| pada [−1, 1] memenuhi f(−1) = f(1) = 1 dan kontinu, tetapi tidak terturunkan di 0 "
        "sehingga kesimpulan Rolle tidak berlaku. Latihan: tunjukkan syarat yang gagal pada f(x) = 1/x pada "
        "[−1, 1].",
        "Pembahasan berhenti pada penunjukan syarat; pembahasan tuntas titik tak terturunkan sudah ada pada Buku "
        "04 Bab 12 dan tidak diulang.",
        "Subbab ini memakai Bab 2 Subbab E dan menjadi bahan Subbab C.",
        "Menyimpulkan teorema Rolle salah karena satu contoh gagal, padahal yang gagal adalah syaratnya, bukan "
        "teoremanya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 syarat teorema Rolle.",
    ),
    s(
        "Menemukan seluruh titik c yang mungkin",
        "Pembaca mampu menemukan semua titik c yang memenuhi kesimpulan Rolle pada satu selang, lalu menjelaskan "
        "kemungkinan adanya lebih dari satu titik.",
        [
            "Penyelesaian f′(x) = 0 di dalam selang terbuka",
            "Kemungkinan lebih dari satu titik c pada fungsi berosilasi",
            "Contoh f(x) = sin x pada [0, 2π] yang memberi dua titik",
        ],
        "Titik c teorema Rolle adalah titik di dalam selang tempat turunan bernilai nol. Jumlahnya dapat lebih dari "
        "satu, dan teorema hanya menjamin adanya paling sedikit satu.",
        "Pertama turunkan fungsinya, lalu selesaikan f′(x) = 0, kemudian saring jawaban yang berada di dalam "
        "selang terbuka, misalnya sin x pada [0, 2π] memberi c = π/2 dan 3π/2.",
        "Contoh: f(x) = sin x pada [0, 2π] memenuhi Rolle dan mempunyai dua titik c, yaitu π/2 dan 3π/2. Latihan: "
        "temukan seluruh titik c untuk f(x) = x³ − 3x pada [−2, 2].",
        "Pembahasan tidak membahas fungsi dengan tak hingga titik c; keadaan itu jarang dipakai dan tidak "
        "menambah pemahaman baru.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab D.",
        "Berhenti pada satu titik c yang ditemukan, sehingga kemungkinan titik lain tidak pernah dilaporkan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 penentuan titik c pada teorema Rolle.",
    ),
    s(
        "Membaca teorema Rolle melalui gambar",
        "Pembaca mampu menjelaskan teorema Rolle melalui gambar kurva, lalu memakainya untuk menaksir letak titik "
        "dengan garis singgung mendatar.",
        [
            "Pembacaan titik tertinggi atau terendah di antara dua ujung yang sama tinggi",
            "Kemungkinan titik itu berupa puncak, lembah, atau keduanya",
            "Contoh kurva yang naik lalu turun dan kurva yang berbelok tiga kali",
        ],
        "Pembacaan melalui gambar adalah cara memahami Rolle secara visual: bila kedua ujung kurva sama tinggi, "
        "kurva harus berbalik arah di antaranya, dan di titik pembalikan itu garis singgungnya mendatar.",
        "Pertama gambar kurva beserta kedua ujung yang sama tinggi, lalu cari titik pembalikan arahnya, kemudian "
        "periksa dengan turunan, misalnya kurva yang naik lalu turun memberi satu puncak di antaranya.",
        "Contoh: pada kurva f(x) = x² − 4x + 3 antara x = 1 dan x = 3, kurva turun lalu naik sehingga titik "
        "pembalikannya di x = 2. Latihan: gambar f(x) = x³ − 3x pada [−1, 1] dan tandai titik Rolle-nya.",
        "Pembahasan memakai gambar sebagai penjelas, bukan bukti; kesimpulan tetap dinyatakan dari hitungan "
        "turunan.",
        "Subbab ini memakai Subbab C dan menjadi jembatan ke Bab 6.",
        "Menyimpulkan titik Rolle berada di titik tertinggi gambar walaupun ujungnya tidak sama tinggi, padahal "
        "syarat f(a) = f(b) tidak terpenuhi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 tafsiran gambar "
        "teorema Rolle.",
    ),
    s(
        "Kasus batas: fungsi yang mempunyai titik Rolle tetapi tidak memenuhi syarat",
        "Pembaca mampu menunjukkan fungsi yang tetap mempunyai titik dengan turunan nol walaupun satu syarat "
        "Rolle dilanggar, lalu menjelaskan mengapa hal itu tidak membatalkan teorema.",
        [
            "Contoh fungsi yang gagal di syarat kekontinuan ujung tetapi tetap mempunyai f′ = 0",
            "Alasan: teorema hanya memberi syarat cukup, bukan syarat perlu",
            "Contoh f(x) = x² pada (0, 1] yang tetap berpuncak datar di luar selang",
        ],
        "Syarat cukup adalah syarat yang menjamin kesimpulan bila dipenuhi, tanpa menjadi satu-satunya jalan. "
        "Teorema Rolle bersifat demikian, sehingga kegagalan syaratnya tidak berarti titik dengan f′ = 0 tidak "
        "ada.",
        "Pertama tunjukkan syarat yang gagal, lalu periksa apakah titik dengan f′ = 0 tetap ada, kemudian "
        "simpulkan bahwa teorema tidak dapat dipakai sebagai jaminan, misalnya x² pada [−1, 2] tetap mempunyai "
        "titik datar di 0.",
        "Contoh: f(x) = x² pada [−1, 2] mempunyai f(−1) ≠ f(2) sehingga Rolle tidak berlaku, tetapi f′(0) = 0 "
        "tetap ada. Latihan: periksa fungsi x³ pada [−1, 1] dan jelaskan hasilnya.",
        "Pembahasan berhenti pada pembedaan syarat cukup dan syarat perlu; pembahasan formalnya menjadi bahan "
        "Buku 39.",
        "Subbab ini menutup Bab 5 dan menyiapkan Bab 6.",
        "Menyimpulkan tidak ada titik datar karena syarat Rolle gagal, padahal titik itu mungkin tetap ada.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.4 syarat cukup pada teorema Rolle.",
    ),
)
