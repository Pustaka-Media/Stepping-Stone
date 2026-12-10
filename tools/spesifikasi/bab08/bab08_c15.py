# -*- coding: utf-8 -*-
"""bab08_c15.py — Bab 15 Buku 08: Pendahuluan Deret Taylor: Dari Linear ke Orde Tinggi."""

from _umum import bab, s

BAB = bab(
    "Pendahuluan Deret Taylor: Dari Linear ke Orde Tinggi",
    "Bab ini menunjukkan bahwa aproksimasi linear adalah langkah pertama deret Taylor sebagai jembatan menuju Buku "
    "32. Jembatan ini menyatakan arah perkembangan, bukan penggantian: teorema Taylor beserta bentuk sisanya tetap "
    "milik Buku 32 Bab 7 dan tidak dibangun di sini.",
    s(
        "Pola suku demi suku dari linear ke orde tinggi",
        "Pembaca mampu menuliskan pola suku deret Taylor dari pengamatan pada orde satu sampai tiga, lalu "
        "menjelaskan peran setiap turunan.",
        [
            "Suku ke-n memuat f^(n)(a)(x − a)^n / n!",
            "Pertumbuhan pembagi faktorial yang membuat suku makin kecil",
            "Contoh deret e^x di a = 0 sampai orde empat",
        ],
        "Deret Taylor adalah penjumlahan suku-suku yang dibangun dari turunan fungsi di titik sentuh. Setiap suku "
        "memuat turunan ke-n, pangkat ke-n, dan pembagi faktorial n!.",
        "Pertama hitung turunan di titik sentuh secara berurutan, lalu susun sukunya dengan pembagi faktorial, "
        "kemudian tuliskan penjumlahannya, misalnya e^x di a = 0 memberi 1 + x + x²/2 + x³/6.",
        "Contoh: e^x di a = 0 sampai orde empat adalah 1 + x + x²/2 + x³/6 + x⁴/24, yang di x = 1 memberi 2,70833 "
        "sedangkan nilai sebenarnya 2,71828. Latihan: tuliskan deret sin x di a = 0 sampai orde lima.",
        "Pembahasan tidak membangun teorema Taylor beserta syarat kekonvergenannya; kedua hal itu menjadi milik Buku "
        "32 Bab 7 dan tidak diulang di sini.",
        "Subbab ini memakai pendekatan kuadrat dan kubik Bab 11 dan menjadi dasar Subbab B sampai E.",
        "Menghilangkan pembagi faktorial pada suku orde tinggi, sehingga penjumlahannya menyimpang jauh.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 pendahuluan deret "
        "Taylor.",
    ),
    s(
        "Membaca pola deret dari fungsi yang sudah dikenal",
        "Pembaca mampu membaca pola deret e^x, sin x, dan cos x dari beberapa suku pertamanya, lalu menuliskannya "
        "dalam bentuk umum.",
        [
            "Deret e^x yang memuat semua pangkat dengan pembagi faktorial",
            "Deret sin x yang hanya memuat pangkat ganjil dengan tanda berganti",
            "Deret cos x yang hanya memuat pangkat genap dengan tanda berganti",
        ],
        "Pola deret adalah keteraturan pangkat dan tanda pada suku-sukunya. Pola itu dibaca dari beberapa suku "
        "pertama, lalu dinyatakan dalam bentuk umum yang memuat penanda indeks.",
        "Pertama tuliskan empat suku pertama, lalu tandai pangkat yang muncul dan tanda yang berganti, kemudian "
        "nyatakan bentuk umumnya, misalnya sin x hanya memuat pangkat ganjil dengan tanda berganti.",
        "Contoh: sin x = x − x³/6 + x⁵/120 − … dan cos x = 1 − x²/2 + x⁴/24 − …, sehingga di x = 0,5 keduanya "
        "memberi nilai dekat ke nilai sebenarnya. Latihan: tuliskan tiga suku pertama deret ln(1 + x).",
        "Pembahasan hanya membaca pola, tidak membuktikan bahwa penjumlahannya sama dengan fungsinya; pembuktian itu "
        "menjadi milik Buku 32.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Menganggap pola yang terlihat pada empat suku berlaku selamanya tanpa memeriksa turunan berikutnya, "
        "sehingga tanda atau pangkatnya keliru.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §6.3 pola deret fungsi dasar.",
    ),
    s(
        "Membandingkan hampiran linear, kuadrat, dan deret pada satu titik",
        "Pembaca mampu membandingkan hasil hampiran linear, kuadrat, dan deret beberapa suku pada satu titik, lalu "
        "menjelaskan pola perbaikannya.",
        [
            "Perbandingan galat pada tiga tingkat hampiran",
            "Perbaikan yang makin kecil pada setiap penambahan suku",
            "Contoh e^{0,5} pada tiga tingkat",
        ],
        "Perbandingan tingkat hampiran adalah kegiatan menghitung beberapa hampiran pada satu titik untuk melihat "
        "seberapa cepat galatnya menyusut. Setiap penambahan suku biasanya memperbaiki hasil, tetapi perbaikannya "
        "makin kecil.",
        "Pertama hitung hampiran linear, lalu kuadrat, kemudian deret beberapa suku, lalu bandingkan galatnya "
        "masing-masing, misalnya e^{0,5} memberi 1,5; 1,625; dan 1,6487.",
        "Contoh: e^{0,5} dengan hampiran linear 1,5 bergalat 0,1487, dengan kuadrat 1,625 bergalat 0,0237, dan "
        "dengan empat suku 1,64844 bergalat 0,00028. Latihan: bandingkan tiga tingkat hampiran untuk sin 0,5.",
        "Pembahasan tidak menetapkan banyak suku yang diperlukan untuk mencapai ketelitian tertentu; penentuan itu "
        "memakai bentuk sisa Taylor yang menjadi bahan Buku 32.",
        "Subbab ini memakai Bab 11 Subbab A dan B serta Subbab A bab ini, lalu menjadi bahan Subbab D.",
        "Menyimpulkan penambahan suku tidak berguna karena perbaikan pada suku akhir kecil, padahal justru "
        "perbaikan itulah yang menurunkan galat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 perbandingan tingkat hampiran.",
    ),
    s(
        "Menyatakan arah pengembangan tanpa mengklaim teoremanya",
        "Pembaca mampu menyatakan bahwa deret Taylor melanjutkan pola hampiran linear, lalu membatasi diri dari "
        "klaim tentang kekonvergenan.",
        [
            "Pernyataan arah: hampiran linear adalah suku pertama deret Taylor",
            "Batas klaim: kekonvergenan dan bentuk sisa tidak dibuktikan di sini",
            "Contoh penulisan hasil sebagai hampiran bertingkat, bukan sebagai deret tak hingga",
        ],
        "Arah pengembangan adalah pernyataan bahwa pola hampiran bertingkat berlanjut tanpa batas orde. Menyatakan "
        "arah itu berbeda dari mengklaim bahwa penjumlahannya konvergen ke fungsinya, karena klaim kedua menuntut "
        "pembuktian tersendiri.",
        "Pertama tulis hampiran sampai orde tertentu, lalu nyatakan bahwa pola itu dapat diteruskan, kemudian hindari "
        "pernyataan tentang kekonvergenan, misalnya √(1 + x) ditulis sampai orde tiga dengan tanda elipsis.",
        "Contoh: √(1 + x) = 1 + x/2 − x²/8 + x³/16 + … ditulis sebagai arah pengembangan, sedangkan besar galatnya "
        "tetap dibatasi dengan cara Bab 11. Latihan: tuliskan arah pengembangan untuk (1 + x)^{1/3} sampai orde "
        "tiga.",
        "Teorema Taylor beserta bentuk sisanya, syarat kekonvergenan, dan deret pangkat secara umum menjadi milik "
        "Buku 32 Bab 7, sedangkan operasi pada deret menjadi milik Buku 31; keduanya tidak dibangun di sini.",
        "Subbab ini memakai Subbab A sampai C dan menjadi penutup isi bab ini.",
        "Menyimpulkan deret tak hingga sama dengan fungsinya hanya dari beberapa suku yang cocok, padahal kesamaan "
        "itu menuntut pembuktian kekonvergenan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 batas antara "
        "hampiran dan deret.",
    ),
    s(
        "Kasus batas: pola deret yang berhenti karena turunan menjadi nol",
        "Pembaca mampu menunjukkan fungsi yang deretnya berhenti pada orde tertentu, lalu menjelaskan mengapa pola "
        "umumnya tidak berlanjut.",
        [
            "Contoh polinomial yang turunannya nol setelah orde tertentu",
            "Kesimpulan bahwa deretnya berhingga dan sama dengan fungsinya",
            "Contoh x³ di a = 0 yang berhenti pada orde tiga",
        ],
        "Deret yang berhenti adalah deret yang sukunya menjadi nol setelah orde tertentu. Keadaan itu terjadi pada "
        "polinomial, karena turunannya lenyap setelah orde yang sama dengan derajatnya.",
        "Pertama hitung turunan berurutan, lalu periksa orde tempat turunannya menjadi nol, kemudian simpulkan "
        "deretnya berhingga, misalnya x³ memberi 0 + 0 + 0 + x³.",
        "Contoh: x³ di a = 0 hanya memuat satu suku, yaitu x³, sehingga hampirannya tepat sama dengan fungsinya di "
        "mana pun. Latihan: tuliskan deret x⁴ − 2x di a = 0 dan tentukan ordenya.",
        "Pembahasan berhenti pada polinomial; fungsi yang deretnya berhenti karena sebab lain tidak dibahas karena "
        "memerlukan alat Buku 32.",
        "Subbab ini menutup Bab 15 dan menegaskan bahwa deret Taylor adalah kelanjutan pola, bukan rumus baru.",
        "Menyimpulkan deret polinomial salah karena banyak sukunya nol, padahal nol itu memang bagian dari polanya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §6.3 deret berhingga pada polinomial.",
    ),
)
