# -*- coding: utf-8 -*-
"""bab11_c18.py — Bab 18 Buku 11: Perbandingan Efisiensi Teknik pada Contoh yang Sama."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Perbandingan Efisiensi Teknik pada Contoh yang Sama",
    "Bab ini membandingkan beberapa teknik pada satu integran yang sama. Perbandingan memperlihatkan bahwa hasil yang "
    "benar tidak selalu datang dari jalan terpendek, dan sebaliknya.",
    s(
        "Ukuran efisiensi: panjang langkah dan risiko keliru",
        "Pembaca mampu menilai efisiensi suatu teknik melalui jumlah langkah dan risiko kekeliruannya, lalu memilih "
        "teknik dengan pertimbangan itu.",
        [
            "Jumlah langkah sebagai ukuran kasar",
            "Risiko keliru pada setiap teknik",
            "Contoh ∫x cos x dx dengan dua cara",
        ],
        "Efisiensi teknik ditentukan oleh panjang langkah dan besar risiko keliru pada setiap langkah. Teknik dengan "
        "langkah lebih sedikit biasanya juga memiliki peluang keliru yang lebih kecil.",
        "Pertama hitung langkah setiap cara, lalu periksa titik rawan keliru, kemudian pilih yang paling ringkas, "
        "misalnya x cos x.",
        "Contoh: ∫x cos x dx selesai dengan satu kali parsial, sedangkan substitusi tidak berlaku sama sekali. Latihan: "
        "bandingkan dua cara untuk x sin x.",
        "Pembahasan tidak mengukur efisiensi melalui waktu komputasi; ukuran yang dipakai adalah langkah dan risiko.",
        "Subbab ini memakai Bab 14 Subbab A dan menjadi kerangka bab ini.",
        "Memilih cara dengan langkah paling banyak hanya karena lebih dikenal, sehingga pekerjaan menjadi panjang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 perbandingan teknik.",
    ),
    s(
        "Satu integran, dua teknik yang sama-sama sah",
        "Pembaca mampu menyelesaikan satu integran dengan dua teknik berbeda, lalu menunjukkan kesamaan hasil keduanya.",
        [
            "Contoh ∫x√(x + 1) dx",
            "Substitusi dan parsial pada integran yang sama",
            "Perbandingan hasil akhir",
        ],
        "Sebagian integran dapat diselesaikan dengan substitusi maupun parsial. Kedua jalan menghasilkan antiturunan yang "
        "sama, mungkin berbeda hanya pada bentuk aljabarnya.",
        "Pertama pilih satu teknik, lalu kerjakan, kemudian ulangi dengan teknik lain dan bandingkan, misalnya "
        "x√(x + 1).",
        "Contoh: ∫x√(x + 1) dx dapat diselesaikan dengan substitusi u = x + 1 atau dengan parsial. Latihan: kerjakan "
        "∫x√(x − 1) dx dengan dua cara.",
        "Pembahasan tidak membandingkan bentuk hasil yang tampak berbeda; kesamaannya dapat diperiksa melalui penurunan.",
        "Subbab ini memakai Subbab A dan Bab 1 Subbab A.",
        "Menyimpulkan salah satu cara salah karena bentuk hasilnya berbeda, padahal keduanya setara.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 dua teknik setara.",
    ),
    s(
        "Teknik yang tampak berlaku tetapi berbelit",
        "Pembaca mampu mengenali teknik yang secara teori berlaku tetapi terlalu berbelit, lalu beralih ke cara yang "
        "lebih sesuai.",
        [
            "Contoh 1/(1 + cos x) dengan tangen separuh",
            "Perbandingan dengan identitas setengah sudut",
            "Perkiraan panjang pekerjaan sebelum mulai",
        ],
        "Sebagian teknik berlaku secara teori tetapi menuntut pekerjaan jauh lebih panjang. Perkiraan panjang pekerjaan "
        "sebelum mulai menolong memilih cara yang lebih sesuai.",
        "Pertama perkirakan panjang setiap cara, lalu pilih yang paling ringkas, kemudian kerjakan, misalnya "
        "1/(1 + cos x).",
        "Contoh: 1/(1 + cos x) jauh lebih singkat dengan identitas setengah sudut daripada dengan tangen separuh. "
        "Latihan: bandingkan cara untuk 1/(1 + sin²x).",
        "Pembahasan tidak melarang teknik yang berbelit; yang dianjurkan adalah memilih dengan sadar.",
        "Subbab ini memakai Subbab A dan Bab 7 Subbab C.",
        "Memulai dengan teknik yang paling umum dikenal tanpa memperkirakan panjangnya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 teknik yang berbelit.",
    ),
    s(
        "Kesalahan hitung yang khas pada setiap teknik",
        "Pembaca mampu mengaitkan kekeliruan khas dengan teknik yang dipakai, lalu memeriksa titik rawan itu lebih "
        "dahulu.",
        [
            "Kekeliruan khas substitusi, parsial, dan pecahan parsial",
            "Pemeriksaan terarah pada titik rawan",
            "Contoh pemeriksaan hasil parsial",
        ],
        "Setiap teknik memiliki kekeliruan khasnya sendiri. Pemeriksaan yang diarahkan pada titik rawan itu lebih "
        "efisien daripada memeriksa seluruh pekerjaan.",
        "Pertama ingat kekeliruan khas tekniknya, lalu periksa titik itu, kemudian lanjutkan ke bagian lain, misalnya "
        "hasil parsial.",
        "Contoh: pada parsial, kekeliruan khas berupa tanda yang tertukar pada suku ∫v du. Latihan: sebutkan kekeliruan "
        "khas pada substitusi trigonometri.",
        "Pembahasan tidak memuat daftar lengkap kekeliruan; daftar itu menjadi bahan Bab 19.",
        "Subbab ini memakai Subbab A sampai C dan menjadi jembatan ke Bab 19.",
        "Memeriksa ulang seluruh pekerjaan tanpa arah, sehingga waktu habis pada bagian yang sudah benar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.5 kekeliruan khas per teknik.",
    ),
    s(
        "Perbandingan melalui penurunan hasil",
        "Pembaca mampu membandingkan hasil dua teknik melalui penurunan, lalu memutuskan hasil mana yang lebih mudah "
        "diperiksa.",
        [
            "Penurunan sebagai pembanding netral",
            "Bentuk hasil yang lebih mudah diturunkan",
            "Contoh perbandingan pada Subbab B",
        ],
        "Penurunan hasil memberi pembanding netral antara dua bentuk antiturunan. Bentuk yang lebih mudah diturunkan "
        "biasanya lebih mudah diperiksa.",
        "Pertama turunkan kedua hasil, lalu sederhanakan, kemudian bandingkan dengan integrannya, misalnya hasil "
        "Subbab B.",
        "Contoh: kedua bentuk hasil ∫x√(x + 1) dx menurun kembali menjadi x√(x + 1). Latihan: bandingkan bentuk hasil "
        "∫x√(x − 1) dx.",
        "Pembahasan tidak membahas kesetaraan bentuk melalui identitas aljabar secara rinci.",
        "Subbab ini memakai Subbab B dan Bab 15 Subbab D.",
        "Membandingkan bentuk hasil secara kasatmata, sehingga bentuk yang setara dianggap berbeda.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 pembanding penurunan.",
    ),
    s(
        "Kasus batas: integran yang hanya dapat diselesaikan satu cara",
        "Pembaca mampu mengenali integran yang hanya memiliki satu jalan penyelesaian, lalu menyatakan alasan "
        "ketunggalannya.",
        [
            "Contoh ln x dan arcsin x",
            "Parsial sebagai satu-satunya jalan dasar",
            "Pengakuan batas teknik yang tersedia",
        ],
        "Sebagian integran hanya dapat diselesaikan dengan satu teknik dasar. Mengenali keadaan itu mencegah pencarian "
        "cara lain yang tidak ada.",
        "Pertama periksa apakah bentuk dasar berlaku, lalu periksa substitusi, kemudian pilih satu-satunya jalan, "
        "misalnya ln x.",
        "Contoh: ln x dan arcsin x hanya dapat diselesaikan dengan parsial dalam kerangka buku ini. Latihan: tentukan "
        "jalan untuk arctan x.",
        "Pembahasan tidak membahas penyelesaian melalui deret; bentuk itu menjadi bahan Buku 32.",
        "Subbab ini menutup Bab 18 dan menjadi pengakuan batas.",
        "Mencari teknik alternatif pada integran yang hanya punya satu jalan, sehingga pekerjaan berputar tanpa hasil.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 integran satu jalan.",
    ),
)
