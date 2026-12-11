# -*- coding: utf-8 -*-
"""bab06_c03.py — Bab 3 Buku 06: Kemonotonan dan Uji Turunan Pertama."""

from _umum import bab, s

BAB = bab(
    "Kemonotonan dan Uji Turunan Pertama",
    "Bab ini menetapkan arah kurva pada setiap selang dan mengenali titik tempat arah itu berbalik. "
    "Berbeda dari Buku 05 Bab 2 yang memakai tanda f′ untuk memutuskan sebuah masalah optimasi, bab "
    "ini memakai tanda yang sama untuk menyusun gambaran menyeluruh atas fungsi, termasuk fungsi "
    "yang tidak sedang dioptimalkan.",
    s(
        "Definisi naik, turun, dan tetap yang dipakai analisis kurva",
        "Pembaca mampu menyatakan definisi fungsi naik, turun, dan tetap pada selang, lalu "
        "membedakannya dari sifat fungsi di satu titik.",
        [
            "Definisi naik dan turun melalui perbandingan dua nilai fungsi pada selang",
            "Pembedaan naik tegas dari naik longgar",
            "Alasan fungsi tidak dapat disebut naik pada satu titik saja",
        ],
        "Fungsi f naik tegas pada selang I bila untuk setiap a < b di I berlaku f(a) < f(b). Naik "
        "longgar berarti f(a) ≤ f(b). Sifat itu berlaku pada selang, bukan pada titik.",
        "Pertama ambil dua bilangan sembarang a < b pada selang, lalu bandingkan f(a) dengan f(b), "
        "kemudian simpulkan sifatnya untuk seluruh selang, misalnya f(x) = x² turun tegas pada "
        "x < 0 karena f(−3) > f(−1).",
        "Contoh: f(x) = x³ naik tegas pada seluruh garis bilangan walaupun f′(0) = 0, karena untuk "
        "setiap a < b berlaku a³ < b³. Latihan: nyatakan apakah f(x) = x² naik tegas pada [0, ∞) "
        "dan pada (0, ∞), serta jelaskan bedanya.",
        "Pembahasan definisi di sini berhenti pada sifat kemonotonan; pembuktian hubungannya dengan "
        "tanda turunan memakai teorema nilai rata-rata yang dibangun pada Buku 08 Bab 8.",
        "Definisi ini menjadi dasar Subbab B dan memakai bahan pertidaksamaan Buku 01 Bab 2.",
        "Menyimpulkan fungsi naik pada seluruh domain dari kenaikan di dua titik yang diperiksa, "
        "padahal definisinya menuntut semua pasangan titik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "definisi kenaikan dan penurunan fungsi.",
    ),
    s(
        "Uji tanda turunan dan batas berlakunya",
        "Pembaca mampu memakai tanda f′ untuk menetapkan selang naik dan turun, sekaligus menyebutkan "
        "syarat yang harus dipenuhi agar kesimpulan itu sah.",
        [
            "Pernyataan uji: f′ > 0 pada selang terbuka berarti naik, f′ < 0 berarti turun",
            "Syarat f kontinu pada selang tertutup yang menjadi ujung selang terbuka itu",
            "Kasus f′ = 0 pada bagian selang yang membuat fungsi tetap, bukan naik",
        ],
        "Uji kemonotonan menyatakan bahwa bila f kontinu pada [a, b] dan terturunkan pada (a, b), "
        "maka f′ > 0 di (a, b) berarti f naik pada [a, b], dan f′ < 0 berarti f turun.",
        "Pertama periksa kekontinuan dan keterdiferensialan pada selang, lalu tentukan tanda f′ di "
        "selang itu, kemudian simpulkan arah fungsi pada selang tertutupnya, misalnya f(x) = x² "
        "memberi f′ > 0 pada (0, ∞) sehingga f naik pada [0, ∞).",
        "Contoh: f(x) = x³ − 3x naik pada (−∞, −1] dan [1, ∞) serta turun pada [−1, 1] karena tanda "
        "f′(x) = 3x² − 3 sudah ditetapkan pada tiap selang. Latihan: tentukan selang naik dan turun "
        "f(x) = x³ − 3x² dengan uji ini.",
        "Uji ini hanya memberi kesimpulan pada selang tempat syaratnya terpenuhi; fungsi yang tidak "
        "terturunkan di dalam selang harus dipecah lebih dahulu, dan pembuktiannya diserahkan ke "
        "Buku 08 Bab 8.",
        "Subbab ini memakai bahan tanda turunan Buku 04 Bab 2 dan menjadi alat utama Subbab C.",
        "Menerapkan uji pada selang yang memuat titik tak terturunkan tanpa memecahnya, sehingga "
        "arah fungsi di sebagian selang tidak terbukti.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 uji kenaikan dan penurunan.",
    ),
    s(
        "Ekstrem lokal dari perubahan tanda turunan",
        "Pembaca mampu menetapkan titik ekstrem lokal sebuah fungsi dari perubahan tanda f′ dan "
        "menyebut nilai ekstremnya beserta jenisnya.",
        [
            "Maksimum lokal pada perubahan tanda positif ke negatif",
            "Minimum lokal pada perubahan tanda negatif ke positif",
            "Titik kritis tanpa perubahan tanda yang bukan ekstrem",
        ],
        "Ekstrem lokal adalah nilai f(c) yang lebih besar atau lebih kecil daripada nilai di "
        "sekitarnya. Jenisnya ditetapkan oleh perubahan tanda f′ ketika melewati c.",
        "Pertama cari titik kritis, lalu periksa tanda f′ di kiri dan kanan tiap titik, kemudian "
        "tetapkan jenisnya dan hitung nilai fungsinya, misalnya f(x) = x³ − 3x memberi maksimum "
        "lokal 2 di x = −1 dan minimum lokal −2 di x = 1.",
        "Contoh: f(x) = x⁴ − 4x² memberi f′(x) = 4x(x² − 2) sehingga maksimum lokal f(0) = 0 dan "
        "minimum lokal f(±√2) = −4. Latihan: tentukan seluruh ekstrem lokal f(x) = x³ − 6x² + 9x.",
        "Penetapan jenis di sini memakai uji turunan pertama; penggolongan dengan turunan kedua "
        "dibahas pada Bab 4, dan pencarian nilai terbaik global menjadi milik Buku 05 Bab 4.",
        "Subbab ini menghubungkan tanda f′ Bab 3 dengan kosakata ekstrem Bab 1 Buku 05 tanpa "
        "mengulang prosedur optimasinya.",
        "Menyebut titik kritis sebagai ekstrem tanpa memeriksa perubahan tanda, sehingga titik belok "
        "datar ikut dilaporkan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 uji turunan pertama "
        "pada analisis bentuk grafik.",
    ),
    s(
        "Fungsi dengan turunan yang tidak ada di dalam selang",
        "Pembaca mampu memecah domain pada titik tak terturunkan sebelum menetapkan arah fungsi, "
        "lalu menyimpulkan arah pada selang yang sah.",
        [
            "Titik tak terturunkan sebagai titik pemecah selang, bukan sebagai penghalang",
            "Contoh fungsi nilai mutlak dan fungsi berakar yang terturunkan kecuali di satu titik",
            "Penyusunan kesimpulan arah pada selang yang berbatas titik itu",
        ],
        "Titik pemecah selang adalah titik di dalam domain tempat f tidak terturunkan. Pada titik itu "
        "selang dipecah, sehingga uji kemonotonan dijalankan pada selang yang lebih kecil.",
        "Pertama cari titik tak terturunkan di dalam domain, lalu pecah selang pada titik itu, "
        "kemudian tentukan tanda f′ pada tiap penggal, misalnya f(x) = |x − 1| + x memberi pecahan "
        "selang di x = 1 dengan f′ = 0 untuk x < 1 dan f′ = 2 untuk x > 1.",
        "Contoh: f(x) = x^{2/3} terturunkan kecuali di x = 0 sehingga selangnya dipecah di titik itu, "
        "dan f turun pada (−∞, 0] serta naik pada [0, ∞). Latihan: tentukan selang naik dan turun "
        "f(x) = |x² − 4|.",
        "Pembahasan berhenti pada pemecahan selang; penggolongan tuntas titik tak terturunkan sudah "
        "dibahas pada Buku 04 Bab 12 dan tidak diulang di sini.",
        "Subbab ini memakai hasil ketakterturunan Buku 04 Bab 12 dan menjadi bahan Bab 9 tentang "
        "fungsi non-polinomial.",
        "Menghindari titik tak terturunkan dengan menghapusnya dari domain, sehingga selang yang "
        "seharusnya bersambung dianggap terputus.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "kemonotonan fungsi dengan titik tak terturunkan.",
    ),
    s(
        "Kasus batas: fungsi naik pada setiap titik tetapi tidak naik pada selangnya",
        "Pembaca mampu menunjukkan fungsi yang turunannya positif di setiap titik yang dapat "
        "diperiksa namun tetap tidak naik pada selangnya karena tidak kontinu.",
        [
            "Contoh fungsi dengan loncatan yang turunannya positif di setiap ruas",
            "Peran syarat kekontinuan pada uji kemonotonan",
            "Kesimpulan bahwa uji tanda turunan memerlukan kekontinuan pada selang",
        ],
        "Fungsi yang tidak kontinu dapat mempunyai turunan positif di setiap ruas tanpa menjadi naik "
        "pada seluruh selang, karena loncatannya menurunkan nilai fungsi. Keadaan itu menunjukkan "
        "syarat kekontinuan bukan hiasan.",
        "Pertama periksa kekontinuan pada seluruh selang, lalu bila ada loncatan hitung nilai "
        "sebelum dan sesudah loncatan itu, kemudian bandingkan dengan tanda f′, misalnya fungsi yang "
        "naik landai lalu meloncat turun satu satuan pada x = 1.",
        "Contoh: fungsi f yang sama dengan x pada [0, 1) dan x − 2 pada [1, 2] mempunyai turunan 1 "
        "di setiap titik yang dapat diperiksa, tetapi f(1) < f(0,99) sehingga f tidak naik pada "
        "[0, 2]. Latihan: susun contoh serupa dengan loncatan naik dan jelaskan akibatnya pada "
        "kesimpulan kemonotonan.",
        "Contoh ini hanya menunjukkan perlunya syarat kekontinuan; pembahasan fungsi sepotong secara "
        "umum sudah dibahas pada Buku 02 Bab 5, dan pembuktian teorema kemonotonan menjadi bahan "
        "Buku 08 Bab 8.",
        "Subbab ini menutup Bab 3 dengan menegaskan syarat Subbab B, dan menyiapkan pembacaan "
        "diskontinuitas pada Bab 8.",
        "Menganggap turunan positif di setiap titik selalu menjamin fungsi naik, tanpa memeriksa "
        "kekontinuannya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 syarat kekontinuan pada uji "
        "kemonotonan.",
    ),
)
