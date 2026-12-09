# -*- coding: utf-8 -*-
"""bab09_c16.py — Bab 16 Buku 09: Peran Konstanta Integrasi pada Keluarga Kurva."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Peran Konstanta Integrasi pada Keluarga Kurva",
    "Bab ini menelaah konstanta integrasi sebagai satu derajat kebebasan pada keluarga fungsi. Pemahaman ini "
    "menjadi dasar penentuan konstanta dari data pada bab berikutnya.",
    s(
        "Satu derajat kebebasan pada setiap antiturunan",
        "Pembaca mampu menjelaskan bahwa setiap antiturunan menambah tepat satu derajat kebebasan, lalu menunjukkan "
        "akibatnya pada banyaknya data yang diperlukan.",
        [
            "Satu konstanta untuk setiap kali integrasi",
            "Dua kali integrasi menghasilkan dua konstanta",
            "Contoh integrasi x dua kali berturut-turut",
        ],
        "Setiap kali integrasi menambahkan satu konstanta sembarang, sehingga jumlah konstanta sama dengan jumlah "
        "integrasi. Karena itu, menetapkan antiturunan secara tunggal memerlukan sejumlah data yang sama banyaknya.",
        "Pertama hitung berapa kali integrasi dilakukan, lalu tuliskan konstanta sebanyak itu, kemudian periksa "
        "perannya masing-masing, misalnya integrasi x dua kali menghasilkan dua konstanta.",
        "Contoh: integrasi x dua kali memberi x³/6 + C₁x + C₂, dengan dua konstanta berbeda peran. Latihan: sebutkan "
        "banyak konstanta pada integrasi tiga kali.",
        "Pembahasan tidak membahas persamaan diferensial orde tinggi; penyelesaiannya menjadi bahan Buku 35.",
        "Subbab ini memakai Bab 2 Subbab C dan menjadi dasar Bab 17.",
        "Memakai satu konstanta untuk dua kali integrasi, sehingga satu derajat kebebasan hilang dan hasilnya tidak "
        "umum.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 konstanta pada "
        "integrasi berulang.",
    ),
    s(
        "Keluarga kurva sebagai satu bentuk dengan banyak salinan",
        "Pembaca mampu menggambarkan keluarga antiturunan sebagai salinan sejajar, lalu menjelaskan mengapa anggota "
        "keluarga tidak berpotongan.",
        [
            "Jarak tegak antaranggotakan keluarga tetap",
            "Tidak ada perpotongan antaranggotakan",
            "Contoh keluarga x³/3 + C",
        ],
        "Anggota keluarga antiturunan berbeda hanya pada geseran tegak, sehingga jarak tegak antaranggota tetap. "
        "Akibatnya dua anggota keluarga tidak pernah berpotongan.",
        "Pertama gambar satu anggota, lalu geser tegak sebesar selisih konstanta, kemudian periksa jaraknya, misalnya "
        "x³/3 dan x³/3 + 2 selalu berjarak 2.",
        "Contoh: keluarga x³/3 + C untuk C = 0, 2, dan −3 menghasilkan tiga kurva sejajar yang tidak berpotongan. "
        "Latihan: tentukan jarak tegak antara x²/2 + 1 dan x²/2 − 4.",
        "Pembahasan hanya membahas geseran tegak; perubahan bentuk kurva tidak termasuk anggota keluarga yang sama.",
        "Subbab ini memakai Bab 2 Subbab C dan menjadi bekal Subbab C.",
        "Menggambar anggota keluarga sebagai kurva yang berpotongan, sehingga sifat keluarga antiturunan menjadi "
        "tidak konsisten.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.1 keluarga kurva.",
    ),
    s(
        "Memilih anggota keluarga yang memenuhi syarat tambahan",
        "Pembaca mampu menetapkan konstanta dari satu syarat tambahan, lalu memeriksa bahwa hasilnya memenuhi syarat "
        "itu.",
        [
            "Syarat satu titik sebagai penentu konstanta",
            "Substitusi titik ke bentuk umum",
            "Contoh antiturunan 2x yang melalui titik (1, 5)",
        ],
        "Syarat tambahan berupa satu titik menetapkan nilai konstanta secara tunggal. Langkahnya adalah menyubstitusi "
        "titik itu ke bentuk umum, bukan menebak nilainya.",
        "Pertama tuliskan bentuk umum, lalu substitusi titik yang diketahui, kemudian selesaikan konstantanya, misalnya "
        "x² + C melalui (1, 5) memberi C = 4.",
        "Contoh: antiturunan 2x yang melalui (1, 5) adalah x² + 4. Latihan: tentukan antiturunan 6x yang melalui "
        "(2, 10).",
        "Pembahasan tidak membahas syarat berupa nilai kemiringan; syarat semacam itu memerlukan integrasi kedua pada "
        "Bab 17.",
        "Subbab ini memakai Subbab A dan menjadi pratinjau Bab 17.",
        "Menebak konstanta dari gambar tanpa menghitung, sehingga titik yang diketahui tidak benar-benar dipenuhi.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.1 penentuan konstanta dari satu titik.",
    ),
    s(
        "Konstanta integrasi pada hasil yang memakai nilai mutlak",
        "Pembaca mampu menuliskan konstanta terpisah pada setiap selang antiturunan yang memuat nilai mutlak, lalu "
        "menjelaskan alasannya.",
        [
            "Satu konstanta per selang yang bersambung",
            "Kebebasan memilih konstanta berbeda pada selang berbeda",
            "Contoh antiturunan 1/x pada dua selang",
        ],
        "Antiturunan pada domain terputus boleh memakai konstanta berbeda pada setiap selang. Kebebasan itu berasal "
        "dari sifat turunan yang hanya ditentukan di dalam selang.",
        "Pertama bagi domain menjadi selang bersambung, lalu beri konstanta pada setiap selang, kemudian periksa "
        "hasilnya, misalnya 1/x pada (−∞, 0) dan (0, ∞).",
        "Contoh: antiturunan 1/x ditulis ln|x| + C₁ pada selang negatif dan ln|x| + C₂ pada selang positif. Latihan: "
        "tuliskan antiturunan 1/x² pada dua selang.",
        "Pembahasan tidak membahas penyatuan konstanta melalui syarat sambung; hal itu dibahas pada Bab 12 Subbab B.",
        "Subbab ini memakai Subbab A dan Bab 12 Subbab B.",
        "Memakai satu konstanta untuk dua selang terputus, seolah antiturunan melintasi titik nol.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 konstanta per selang.",
    ),
    s(
        "Konstanta yang hilang saat hasil diturunkan",
        "Pembaca mampu menunjukkan bahwa penurunan selalu menghapus konstanta, lalu menjelaskan akibatnya pada "
        "pemeriksaan hasil.",
        [
            "Turunan konstanta sama dengan nol",
            "Akibat: pemeriksaan tidak dapat menemukan nilai konstanta",
            "Contoh pemeriksaan pada x² + C",
        ],
        "Penurunan menghapus konstanta, sehingga pemeriksaan balik tidak dapat menetapkan nilainya. Konstanta hanya "
        "dapat ditentukan melalui syarat tambahan di luar turunan.",
        "Pertama turunkan hasil beserta konstantanya, lalu amati bahwa konstanta hilang, kemudian tetapkan konstanta "
        "melalui syarat lain, misalnya x² + C diturunkan menjadi 2x untuk semua C.",
        "Contoh: x² + 4 dan x² − 7 sama-sama berturunan 2x, sehingga pemeriksaan balik tidak dapat memilih di antara "
        "keduanya. Latihan: jelaskan mengapa C pada x³/3 + C tidak dapat diperiksa.",
        "Pembahasan tidak membahas penentuan konstanta dari data terukur; hal itu dibahas pada Bab 17 dan Buku 14.",
        "Subbab ini memakai Subbab A dan menutup rangkaian konstanta.",
        "Menganggap pemeriksaan balik dapat membuktikan nilai konstanta, sehingga konstanta yang salah tetap dilaporkan "
        "benar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 konstanta yang hilang pada penurunan.",
    ),
    s(
        "Kasus batas: dua antiturunan yang tampak berbeda",
        "Pembaca mampu menunjukkan bahwa dua hasil yang tampak berbeda dapat sama sampai konstanta, lalu memeriksanya "
        "dengan pengurangan.",
        [
            "Selisih dua antiturunan sebagai konstanta",
            "Pemeriksaan melalui penurunan selisih",
            "Contoh sin²x/2 dan −cos²x/2",
        ],
        "Dua antiturunan fungsi yang sama selalu berbeda dengan konstanta. Pemeriksaan selisihnya menunjukkan hal itu "
        "tanpa harus menyamakan bentuk keduanya.",
        "Pertama kurangkan kedua hasil, lalu turunkan selisihnya, kemudian periksa apakah hasilnya nol, misalnya "
        "sin²x/2 ditambah cos²x/2 sama dengan ½.",
        "Contoh: sin²x/2 dan −cos²x/2 berbeda dengan konstanta ½ karena jumlahnya ½. Latihan: periksa kesetaraan "
        "−cos 2x/4 dan sin²x/2.",
        "Pembahasan tidak membahas pembuktian identitas trigonometri; identitas yang dipakai ada pada buku "
        "trigonometri.",
        "Subbab ini menutup Bab 16 dan menjadi latihan penting bagi Bab 20.",
        "Menyimpulkan salah satu hasil pasti salah karena bentuknya berbeda, padahal keduanya sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 kesetaraan bentuk "
        "antiturunan.",
    ),
)
