# -*- coding: utf-8 -*-
"""bab09_c01.py — Bab 1 Buku 09: Antiturunan sebagai Operasi Balik Turunan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Antiturunan sebagai Operasi Balik Turunan",
    "Bab pembuka ini menetapkan antiturunan sebagai pertanyaan balik: fungsi mana yang turunannya adalah "
    "fungsi yang diberikan. Seluruh isi buku bergantung pada pembacaan arah balik ini, sehingga "
    "penegasannya diletakkan paling awal.",
    s(
        "Membaca pertanyaan balik: dari turunan menuju fungsi asal",
        "Pembaca mampu menyatakan ulang sebuah turunan yang diketahui sebagai pertanyaan antiturunan, lalu "
        "memeriksa jawabannya dengan menurunkan kembali.",
        [
            "Arah maju dan arah balik pada operasi turunan",
            "Urutan pemeriksaan: turunkan jawaban, bandingkan dengan integran",
            "Contoh f(x) = 3x² yang meminta fungsi dengan turunan 3x²",
        ],
        "Antiturunan fungsi f adalah fungsi F yang turunannya sama dengan f pada suatu selang. Arah "
        "kerjanya terbalik: pada turunan, fungsi diketahui dan hasilnya dicari; pada antiturunan, hasil "
        "turunan diketahui dan fungsi asalnya dicari.",
        "Pertama tuliskan integran yang diketahui, lalu tebak atau susun fungsi yang turunannya sama, "
        "kemudian turunkan fungsi itu sebagai pemeriksaan, misalnya 3x² diperiksa dengan menurunkan x³.",
        "Contoh: karena turunan x³ adalah 3x², maka x³ adalah antiturunan 3x², dan turunan x³ + 5 juga 3x². "
        "Latihan: tentukan antiturunan 2x dan periksa dengan menurunkannya.",
        "Pembahasan belum memakai notasi integral dan belum menghasilkan rumus umum; keduanya dibahas pada "
        "Bab 2 dan Bab 4.",
        "Subbab ini memakai aturan pangkat Buku 04 Bab 2 dan menjadi dasar seluruh bab berikutnya.",
        "Menjawab dengan fungsi yang diturunkan sekali lagi, sehingga arah pertanyaannya terbalik dan "
        "hasilnya bukan antiturunan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 definisi "
        "antiturunan.",
    ),
    s(
        "Antiturunan tidak tunggal: mengapa muncul keluarga fungsi",
        "Pembaca mampu menunjukkan bahwa dua antiturunan fungsi yang sama hanya berbeda konstanta, lalu "
        "menjelaskan akibatnya pada penulisan jawaban.",
        [
            "Turunan konstanta sama dengan nol sebagai sumber ketunggalan yang hilang",
            "Setiap antiturunan berbeda dari yang lain dengan satu konstanta",
            "Contoh x², x² + 7, dan x² − 11 sebagai antiturunan 2x",
        ],
        "Jika F adalah antiturunan f pada sebuah selang, maka setiap antiturunan lain berbentuk F + C dengan "
        "C konstanta. Sifat ini muncul karena turunan setiap konstanta adalah nol, sehingga penambahan "
        "konstanta tidak mengubah turunan.",
        "Pertama temukan satu antiturunan, lalu tambahkan konstanta sembarang, kemudian periksa bahwa "
        "turunannya tetap sama, misalnya x² dan x² + 7 keduanya berturunan 2x.",
        "Contoh: antiturunan 2x adalah x² + C, sehingga x², x² + 7, dan x² − 11 semuanya sah. Latihan: "
        "sebutkan tiga antiturunan berbeda dari 6x².",
        "Pembahasan berhenti pada keluarga fungsi; penentuan satu anggota melalui nilai awal dibahas pada "
        "Bab 17.",
        "Subbab ini memakai Subbab A dan menjadi alasan keberadaan notasi pada Bab 2.",
        "Menuliskan hanya satu antiturunan lalu menganggapnya jawaban lengkap, sehingga konstanta hilang "
        "dari hasil.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.9 keluarga antiturunan.",
    ),
    s(
        "Selang keberlakuan: antiturunan selalu pada satu selang",
        "Pembaca mampu menentukan selang tempat sebuah antiturunan sah, lalu menunjukkan contoh yang gagal "
        "ketika selangnya diabaikan.",
        [
            "Syarat selang tanpa titik terputus",
            "Contoh 1/x yang terpisah menjadi dua selang",
            "Akibat pada penulisan konstanta: satu konstanta per selang",
        ],
        "Antiturunan didefinisikan pada selang, bukan pada himpunan titik yang terputus. Bila domain fungsi "
        "terbagi menjadi beberapa selang, konstanta pada setiap selang boleh berbeda.",
        "Pertama tentukan domain integran, lalu bagi menjadi selang yang bersambung, kemudian tuliskan "
        "konstanta terpisah untuk setiap selang, misalnya 1/x pada x < 0 dan x > 0.",
        "Contoh: antiturunan 1/x adalah ln|x| + C, tetapi C pada selang negatif boleh berbeda dari C pada "
        "selang positif. Latihan: sebutkan dua selang tempat antiturunan 1/x² sah.",
        "Pembahasan tidak membahas antiturunan yang melintasi titik terputus; kasus semacam itu ditangani "
        "secara terpisah pada Bab 12.",
        "Subbab ini memakai Subbab B dan menjadi peringatan bagi Bab 9 dan Bab 19.",
        "Menuliskan satu konstanta untuk seluruh domain yang terputus, seolah antiturunan dapat melintasi "
        "titik nol.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 selang antiturunan.",
    ),
    s(
        "Uji antiturunan melalui kemiringan dan grafik",
        "Pembaca mampu memeriksa sebuah antiturunan secara grafis dengan membandingkan kemiringan kurvanya "
        "terhadap nilai integran.",
        [
            "Nilai integran sebagai kemiringan kurva antiturunan",
            "Tanda integran menentukan arah naik atau turun kurva antiturunan",
            "Contoh pasangan grafik f(x) = 2x dan F(x) = x²",
        ],
        "Pemeriksaan grafis memanfaatkan tafsiran turunan sebagai kemiringan. Bila grafik antiturunan "
        "memiliki kemiringan yang sesuai dengan tinggi grafik integran di setiap titik, pasangan itu wajar.",
        "Pertama baca kemiringan kurva antiturunan di beberapa titik, lalu bandingkan dengan tinggi "
        "integran di titik yang sama, kemudian cari titik yang tidak sesuai, misalnya x² miring negatif di "
        "kiri nol dan 2x juga bernilai negatif di sana.",
        "Contoh: untuk f(x) = 2x, kurva F(x) = x² menurun di x < 0 dan menaik di x > 0, persis seperti tanda "
        "2x. Latihan: periksa apakah sin x merupakan antiturunan cos x.",
        "Pembahasan hanya memakai pemeriksaan kualitatif; penafsiran luas dan akumulasi belum dipakai "
        "karena integral tentu belum didefinisikan.",
        "Subbab ini memakai tafsiran kemiringan Buku 04 Bab 1 dan menjadi bekal pemeriksaan Bab 10.",
        "Membandingkan tinggi kedua grafik alih-alih kemiringan, sehingga pasangan yang benar dinyatakan "
        "salah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.1 pemeriksaan grafis "
        "antiturunan.",
    ),
    s(
        "Kasus batas: fungsi yang tidak memiliki antiturunan dasar",
        "Pembaca mampu mengenali integran yang antiturunannya tidak dapat ditulis dengan fungsi dasar, lalu "
        "memilih tindakan yang tepat.",
        [
            "Contoh e^{−x²} dan sin(x)/x sebagai integran tanpa antiturunan dasar",
            "Perbedaan antara tidak ada antiturunan dan antiturunan yang sulit dicari",
            "Pilihan tindakan: bentuk khusus, deret, atau nilai numerik",
        ],
        "Setiap fungsi kontinu memiliki antiturunan, tetapi tidak setiap antiturunan dapat ditulis dengan "
        "gabungan fungsi dasar. Pengenalan keadaan ini mencegah pembaca menghabiskan waktu pada bentuk "
        "yang memang tidak tertutup.",
        "Pertama periksa apakah bentuknya termasuk keluarga dasar, lalu periksa apakah teknik yang sudah "
        "dikenal berlaku, kemudian pilih jalan lain bila keduanya gagal, misalnya e^{−x²} diserahkan ke "
        "deret.",
        "Contoh: e^{−x²} mempunyai antiturunan, tetapi tidak dapat dinyatakan dengan fungsi dasar, sedangkan "
        "sin(x)/x juga demikian. Latihan: tentukan apakah x e^{x²} termasuk bentuk tertutup.",
        "Pembahasan tidak membahas deret maupun integrasi numerik; keduanya menjadi bahan Buku 10 Bab 17 "
        "dan Buku 32.",
        "Subbab ini menutup Bab 1 dan menandai batas yang dipegang sepanjang buku.",
        "Menyimpulkan bahwa fungsi tanpa antiturunan dasar tidak memiliki antiturunan sama sekali, sehingga "
        "soal ditinggalkan padahal jawabannya dapat dihampiri.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 fungsi tanpa "
        "antiturunan elementer.",
    ),
)
