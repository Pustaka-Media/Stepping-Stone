# -*- coding: utf-8 -*-
"""bab06_c16.py — Bab 16 Buku 06: Nilai Ekstrem Global dan Batas Fungsi."""

from _umum import bab, s

BAB = bab(
    "Nilai Ekstrem Global dan Batas Fungsi",
    "Bab ini menetapkan apakah sebuah nilai ekstrem berlaku hanya di sekitar titiknya atau di seluruh "
    "domain. Perbedaannya ditentukan oleh perilaku di kejauhan dan oleh titik ujung domain, sehingga "
    "kesimpulan lokal dari Bab 3 dan Bab 4 belum cukup tanpa pemeriksaan tambahan.",
    s(
        "Ekstrem lokal dan ekstrem global",
        "Pembaca mampu membedakan ekstrem lokal dari ekstrem global dan menjelaskan mengapa satu "
        "kesimpulan tidak dengan sendirinya memberi kesimpulan yang lain.",
        [
            "Definisi ekstrem global yang menuntut perbandingan dengan semua nilai fungsi",
            "Definisi ekstrem lokal yang hanya membandingkan lingkungan sekitar titik",
            "Contoh kurva bergelombang yang puncak tertingginya bukan puncak dengan kemiringan nol pertama",
        ],
        "Ekstrem global adalah nilai terbesar atau terkecil fungsi pada seluruh domainnya, sedangkan "
        "ekstrem lokal hanya terbesar atau terkecil pada lingkungan sekitar titiknya. Setiap ekstrem "
        "global yang berada di dalam domain sekaligus ekstrem lokal, tetapi sebaliknya tidak berlaku.",
        "Pertama cari semua ekstrem lokal, lalu hitung nilai fungsi di titik ujung dan bandingkan dengan "
        "nilai di kejauhan, kemudian tetapkan yang terbesar atau terkecil, misalnya f(x) = x³ − 3x "
        "mempunyai maksimum lokal di x = −1 dan minimum lokal di x = 1 tanpa ekstrem global.",
        "Contoh: f(x) = x³ − 3x mempunyai maksimum lokal 2 di x = −1 dan minimum lokal −2 di x = 1, "
        "tetapi tidak mempunyai ekstrem global karena nilainya menembus kedua batas. Latihan: tentukan "
        "ekstrem lokal dan global f(x) = x⁴ − 4x².",
        "Pembahasan berbatas pada pembedaan kedua jenis ekstrem; pencarian nilai terbaik secara "
        "kuantitatif sudah dibahas pada Buku 05 Bab 4, dan di sini yang ditambah adalah pemeriksaan "
        "kejauhan.",
        "Subbab ini memakai hasil uji turunan pertama Bab 3 dan menjadi bahan Subbab B sampai E.",
        "Menyebut puncak tertinggi pada gambar sebagai maksimum global padahal gambar hanya memuat "
        "sebagian domain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 ekstrem "
        "lokal dan ekstrem absolut.",
    ),
    s(
        "Pemeriksaan perilaku kejauhan sebagai syarat ekstrem global",
        "Pembaca mampu memeriksa perilaku fungsi di kedua ujung tak hingga, lalu menyimpulkan apakah "
        "sebuah ekstrem lokal sekaligus ekstrem global.",
        [
            "Pemeriksaan limit di ∞ dan −∞ untuk fungsi tanpa batas domain",
            "Pembedaan tiga keadaan: menuju ∞, menuju −∞, dan menuju nilai berhingga",
            "Contoh f(x) = x² e^{−x} yang maksimum lokalnya sekaligus maksimum global",
        ],
        "Syarat kejauhan adalah syarat yang harus dipenuhi agar ekstrem lokal dapat dinaikkan menjadi "
        "ekstrem global. Bila fungsi menuju ∞ di salah satu ujung, maksimum global tidak ada; bila "
        "menuju nilai berhingga, maksimum global mungkin ada di titik lokal.",
        "Pertama hitung limit di kedua ujung, lalu tentukan apakah fungsi terbatas di atas atau di "
        "bawah, kemudian bandingkan nilai ekstrem lokal dengan nilai batas itu, misalnya "
        "f(x) = x² e^{−x} menuju nol di kedua ujung sehingga maksimum lokalnya menjadi maksimum global.",
        "Contoh: f(x) = x² e^{−x} mempunyai maksimum global 4e^{−2} ≈ 0,541 di x = 2 karena fungsinya "
        "menuju nol di kedua ujung. Latihan: tentukan apakah f(x) = x e^{−x²} mempunyai maksimum global.",
        "Pembahasan berbatas pada fungsi yang limit ujungnya dapat dihitung langsung; fungsi yang "
        "berosilasi di kejauhan memerlukan pemeriksaan tambahan seperti pada Bab 13 Subbab E.",
        "Subbab ini memakai limit di tak hingga Bab 6 dan hierarki pertumbuhan Bab 13.",
        "Menyimpulkan maksimum global ada hanya karena ada maksimum lokal, tanpa memeriksa apakah "
        "fungsinya menjulang lebih tinggi di kejauhan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 syarat keberadaan ekstrem "
        "global.",
    ),
    s(
        "Domain terbuka dan tertutup serta akibatnya pada keberadaan ekstrem",
        "Pembaca mampu menjelaskan mengapa domain terbuka dapat kehilangan nilai terbesar walaupun "
        "fungsinya terbatas, lalu membandingkannya dengan domain tertutup.",
        [
            "Contoh f(x) = x pada (0, 1) yang tidak mencapai nilai terbesar maupun terkecil",
            "Jaminan keberadaan nilai ekstrem pada domain tertutup terbatas",
            "Penanganan domain setengah terbuka seperti (0, 1] atau [0, 1)",
        ],
        "Domain terbuka tidak memuat titik ujungnya, sehingga nilai yang seharusnya menjadi ekstrem di "
        "ujung tidak pernah tercapai. Domain tertutup terbatas menjamin keberadaan nilai terbesar dan "
        "terkecil asalkan fungsinya kontinu.",
        "Pertama periksa apakah domainnya tertutup dan terbatas, lalu bila tidak periksa nilai batas di "
        "titik ujung yang hilang, kemudian simpulkan ada atau tidaknya ekstrem, misalnya f(x) = x pada "
        "(0, 1) tidak pernah mencapai 1.",
        "Contoh: f(x) = x pada (0, 1) tidak mempunyai nilai terbesar maupun terkecil, sedangkan pada "
        "[0, 1] keduanya ada di titik ujung, dan f(x) = 1/x pada (0, ∞) tidak terbatas di atas. Latihan: "
        "periksa keberadaan nilai ekstrem f(x) = x² pada (−1, 1).",
        "Pembahasan hanya membahas akibat domain pada keberadaan ekstrem; teorema nilai ekstrem secara "
        "formal dibuktikan pada Buku 08 Bab 9 dan tidak diulang.",
        "Subbab ini memakai prosedur selang tertutup Buku 05 Bab 4 dan menjadi bahan Subbab D.",
        "Menyimpulkan nilai terbesar tidak ada hanya karena turunannya tidak pernah nol, tanpa memeriksa "
        "titik ujung domain.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.3 domain terbuka dan ekstrem "
        "global.",
    ),
    s(
        "Menaikkan ekstrem lokal menjadi ekstrem global",
        "Pembaca mampu menyusun pemeriksaan tiga langkah untuk menaikkan ekstrem lokal menjadi ekstrem "
        "global, lalu menuliskannya sebagai kesimpulan yang dapat diperiksa.",
        [
            "Langkah satu: pastikan fungsi kontinu pada domain yang dibahas",
            "Langkah dua: bandingkan nilai semua ekstrem lokal dan nilai batas ujung",
            "Contoh f(x) = 2x³ − 9x² + 12x pada [0, 3]",
        ],
        "Menaikkan ekstrem lokal adalah pekerjaan membuktikan bahwa nilai lokal itu juga terbesar atau "
        "terkecil pada seluruh domain. Pekerjaan itu selesai bila semua calon, yaitu titik kritis, titik "
        "ujung, dan nilai batas kejauhan, sudah dibandingkan.",
        "Pertama kumpulkan semua calon nilai, lalu hitung nilai fungsi di setiap calon, kemudian pilih "
        "yang terbesar dan terkecil, misalnya f(x) = 2x³ − 9x² + 12x pada [0, 3] memberi nilai 0, 5, dan "
        "9 sebagai calon.",
        "Contoh: f(x) = 2x³ − 9x² + 12x pada [0, 3] mempunyai nilai terbesar 9 di x = 3 dan terkecil 0 di "
        "x = 0, sedangkan nilai di x = 2 hanya 4. Latihan: tentukan nilai terbesar dan terkecil "
        "f(x) = x³ − 3x pada [−2, 2].",
        "Prosedur ini sama bentuknya dengan Buku 05 Bab 4, tetapi di sini penekanannya pada alasan "
        "mengapa perbandingan itu sah, bukan pada penyusunan fungsi sasaran.",
        "Subbab ini menggabungkan Subbab A sampai C dan menjadi contoh baku pada Bab 20.",
        "Membandingkan hanya nilai di titik kritis, lalu melupakan nilai di titik ujung, sehingga nilai "
        "terbesar sering hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 metode "
        "selang tertutup.",
    ),
    s(
        "Fungsi yang tidak mempunyai ekstrem global",
        "Pembaca mampu menunjukkan tiga penyebab hilangnya ekstrem global, yaitu fungsi tak terbatas, "
        "domain tak terbatas, dan loncatan nilai, lalu memeriksanya satu per satu.",
        [
            "Contoh x³ yang tak terbatas di kedua arah",
            "Contoh 1/x pada (0, ∞) yang terbatas di bawah tetapi tak terbatas ke atas",
            "Contoh fungsi sepotong dengan loncatan yang tidak mencapai nilai batasnya",
        ],
        "Ekstrem global tidak ada bila fungsi tidak terbatas di salah satu arah, atau bila nilai "
        "terbesar hanya didekati tanpa pernah dicapai. Pemeriksaannya memisahkan tiga penyebab itu.",
        "Pertama periksa ketersediaan nilai di kejauhan, lalu periksa ketersediaan nilai di titik ujung "
        "yang hilang, kemudian periksa kesinambungan nilai, misalnya 1/x pada (0, ∞) tidak terbatas di "
        "atas sehingga maksimumnya tidak ada.",
        "Contoh: f(x) = x³ tidak mempunyai ekstrem global, f(x) = 1/x pada (0, ∞) terbatas di bawah "
        "dengan infimum 0 yang tidak tercapai, dan fungsi sepotong yang meloncat tidak mencapai nilai "
        "batas loncatannya. Latihan: tentukan penyebab hilangnya ekstrem global f(x) = x + 1/x pada "
        "(0, ∞).",
        "Pembahasan memakai istilah infimum dan supremum hanya sebagai sebutan; pengertian formalnya "
        "menjadi bahan Buku 08 Bab 2.",
        "Subbab ini menutup pemeriksaan keberadaan dan menyiapkan pemakaiannya pada model Bab 19.",
        "Menyebut fungsi tidak mempunyai nilai terkecil padahal nilai itu hanya tidak tercapai, bukan "
        "tidak ada batasnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 contoh fungsi tanpa ekstrem "
        "global.",
    ),
    s(
        "Kasus batas: ekstrem global pada fungsi dengan asimtot datar",
        "Pembaca mampu menetapkan ekstrem global fungsi yang mempunyai asimtot datar dengan "
        "membandingkan tinggi puncak terhadap tinggi asimtot.",
        [
            "Contoh x/(x² + 1) yang puncaknya lebih tinggi daripada asimtotnya",
            "Perbandingan nilai puncak dengan nilai batas di kejauhan",
            "Kesimpulan bahwa puncak itu maksimum global walaupun asimtotnya tidak pernah dicapai",
        ],
        "Pada fungsi berasimtot datar, nilai di kejauhan hanya didekati dan tidak pernah dicapai. Karena "
        "itu puncak yang lebih tinggi daripada tinggi asimtot langsung menjadi maksimum global.",
        "Pertama tentukan tinggi asimtot datar, lalu hitung tinggi puncak, kemudian bandingkan keduanya, "
        "misalnya x/(x² + 1) berpuncak 1/2 di x = 1 sedangkan asimtotnya y = 0.",
        "Contoh: f(x) = x/(x² + 1) mempunyai maksimum global 1/2 di x = 1 dan minimum global −1/2 di "
        "x = −1 karena asimtotnya hanya y = 0. Latihan: tentukan ekstrem global "
        "f(x) = (x² − 1)/(x² + 1).",
        "Pembahasan berbatas pada fungsi dengan asimtot datar; fungsi dengan asimtot miring tidak "
        "mempunyai batas atas atau bawah sehingga tidak dibahas di sini.",
        "Subbab ini menutup Bab 16 dan menyatukan Bab 6 dengan pemeriksaan keberadaan Subbab B.",
        "Menganggap asimtot datar sebagai nilai yang dicapai, sehingga puncak yang lebih tinggi daripada "
        "asimtot tidak diakui sebagai maksimum global.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.3 ekstrem global fungsi "
        "berasimtot datar.",
    ),
)
