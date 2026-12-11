# -*- coding: utf-8 -*-
"""bab08_c04.py — Bab 4 Buku 08: Selisih Pangkat dan Galat Orde Tinggi."""

from _umum import bab, s

BAB = bab(
    "Selisih Pangkat dan Galat Orde Tinggi",
    "Bab ini mengenali bahwa galat pendekatan mengecil secepat pangkat selisih, dengan selisih kuadrat dan "
    "kubik sebagai pola pembuka. Pengenalan pola itu memungkinkan penaksiran galat tanpa menghitung bentuk "
    "sisanya secara penuh.",
    s(
        "Pola penyusutan galat pada pangkat dua dan tiga",
        "Pembaca mampu menunjukkan bahwa galat hampiran linear menyusut secepat kuadrat selisih, lalu memakai "
        "pola itu untuk menaksir galat di titik lain.",
        [
            "Perbandingan galat pada selisih yang diperkecil sepuluh kali",
            "Faktor penyusutan sekitar seratus kali pada pola kuadrat",
            "Contoh galat hampiran √(1 + x) pada x = 0,1 dan x = 0,01",
        ],
        "Pola penyusutan galat adalah keteraturan besar galat ketika jarak titik hitung ke titik sentuh "
        "diperkecil. Pada hampiran linear galatnya sebanding dengan kuadrat jarak, sehingga jarak yang menjadi "
        "sepersepuluh membuat galat menjadi sekitar seperseratus.",
        "Pertama hitung galat pada dua jarak berbeda, lalu bandingkan nisbahnya, kemudian periksa apakah nisbah "
        "itu mendekati kuadrat nisbah jaraknya, misalnya galat pada x = 0,1 dan 0,01 berbanding sekitar 100.",
        "Contoh: pada √(1 + x) galat di x = 0,1 sekitar 1,19 × 10⁻³ dan di x = 0,01 sekitar 1,25 × 10⁻⁵ dengan "
        "nisbah sekitar 95, dekat ke 100. Latihan: periksa pola itu pada hampiran ln(1 + x) ≈ x.",
        "Pembahasan hanya menunjukkan pola melalui hitungan; jaminan formalnya berasal dari teorema nilai "
        "rata-rata umum dan bentuk sisa, yang dibahas pada Bab 11 dan Buku 32.",
        "Subbab ini memakai Bab 2 Subbab D dan menjadi dasar Subbab B sampai E.",
        "Menyimpulkan galat berbanding lurus dengan jarak, sehingga taksiran galatnya terlalu besar.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 orde galat hampiran linear.",
    ),
    s(
        "Membaca orde galat dari bentuk hampirannya",
        "Pembaca mampu membaca orde galat langsung dari suku pertama yang dihilangkan pada bentuk hampiran, lalu "
        "menuliskannya dengan notasi O.",
        [
            "Suku pertama yang dihilangkan sebagai penentu orde galat",
            "Contoh √(1 + x) = 1 + x/2 + E(x) dengan E berorde x²",
            "Penulisan hasil dengan notasi O(x²) atau O(x³)",
        ],
        "Orde galat adalah pangkat terkecil dari selisih yang muncul pada suku pertama yang dihilangkan. Orde itu "
        "dibaca dari bentuk hampirannya, tanpa perlu menghitung galat sebenarnya.",
        "Pertama uraikan fungsi sampai beberapa suku, lalu tandai suku pertama yang tidak dipakai, kemudian "
        "tetapkan ordenya dari pangkat selisih pada suku itu, misalnya ln(1 + x) ≈ x − x²/2 meninggalkan galat "
        "berorde x³.",
        "Contoh: √(1 + x) ≈ 1 + x/2 meninggalkan galat berorde x², sedangkan (1 + x)³ ≈ 1 + 3x + 3x² meninggalkan "
        "galat berorde x³. Latihan: tentukan orde galat hampiran sin x ≈ x − x³/6.",
        "Pembahasan tidak menurunkan uraian itu dari teorema Taylor; uraian dipakai sebagai pola yang diperiksa "
        "melalui hitungan, dan penurunannya menjadi bahan Buku 32.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Mengambil pangkat tertinggi pada bentuk hampiran sebagai orde galat, padahal yang menentukan adalah suku "
        "pertama yang dihilangkan.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 orde galat.",
    ),
    s(
        "Menaksir galat melalui satu pengukuran",
        "Pembaca mampu menaksir galat pada jarak baru dengan memakai satu galat yang sudah diukur dan orde "
        "galatnya.",
        [
            "Aturan penaksiran: galat baru ≈ galat lama × (jarak baru/jarak lama)^p",
            "Pemakaian p = 2 untuk hampiran linear dan p = 3 untuk hampiran kuadrat",
            "Contoh penaksiran galat √(1 + x) pada x = 0,05 dari galat di x = 0,1",
        ],
        "Penaksiran galat melalui satu pengukuran adalah cara memperkirakan galat di jarak lain dengan memakai "
        "orde galat sebagai patokan. Caranya membandingkan pangkat nisbah jaraknya.",
        "Pertama catat galat pada satu jarak, lalu tentukan orde galatnya, kemudian kalikan dengan pangkat nisbah "
        "jarak, misalnya galat 1,19 × 10⁻³ pada x = 0,1 memberi taksiran 2,98 × 10⁻⁴ pada x = 0,05.",
        "Contoh: galat hampiran √(1 + x) di x = 0,05 ditaksir 1,19 × 10⁻³ × (0,5)² ≈ 2,98 × 10⁻⁴, sedangkan "
        "nilai sebenarnya sekitar 3,09 × 10⁻⁴. Latihan: taksir galat hampiran sin x ≈ x di x = 0,05 dari galat di "
        "x = 0,1.",
        "Penaksiran ini hanya memberi perkiraan; jaminan tetap memakai batas galat Bab 3, dan keduanya dipakai "
        "bersama pada Bab 16.",
        "Subbab ini memakai Subbab B dan menjadi bahan pemeriksaan Bab 11.",
        "Memakai nisbah jarak tanpa pangkat, sehingga taksiran galatnya terlalu besar.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 penaksiran galat "
        "melalui orde.",
    ),
    s(
        "Galat orde tinggi pada hampiran kuadrat dan kubik",
        "Pembaca mampu menunjukkan bahwa penambahan satu suku menurunkan orde galat satu tingkat, lalu memakainya "
        "untuk memilih tingkat hampiran.",
        [
            "Hampiran kuadrat yang meninggalkan galat berorde x³",
            "Hampiran kubik yang meninggalkan galat berorde x⁴",
            "Contoh perbandingan galat ketiga tingkat pada √(1 + x)",
        ],
        "Galat orde tinggi adalah galat yang tersisa setelah beberapa suku dipakai. Setiap penambahan satu suku "
        "menurunkan orde galat satu tingkat, sehingga galatnya menyusut lebih cepat.",
        "Pertama susun hampiran dengan tingkat yang diinginkan, lalu tandai suku pertama yang dihilangkan, "
        "kemudian tetapkan orde galatnya, misalnya hampiran kuadrat √(1 + x) ≈ 1 + x/2 − x²/8 meninggalkan galat "
        "berorde x³.",
        "Contoh: pada x = 0,1 hampiran linear √(1 + x) bergalat sekitar 1,19 × 10⁻³, hampiran kuadrat sekitar 1,2 "
        "× 10⁻⁴, dan hampiran kubik sekitar 1,3 × 10⁻⁵. Latihan: bandingkan ketiga tingkat pada (1 + x)^{1/3} di "
        "x = 0,1.",
        "Pembahasan hanya sampai tingkat tiga; teorema Taylor beserta bentuk sisa yang umum menjadi milik Buku 32 "
        "dan tidak dibangun di sini.",
        "Subbab ini memakai Subbab B dan menjadi landasan Bab 11.",
        "Menyimpulkan penambahan suku selalu memperbaiki hasil, padahal pada jarak besar penambahannya dapat "
        "memperburuk hampiran.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 galat orde tinggi pada hampiran bertingkat.",
    ),
    s(
        "Kasus batas: jarak yang cukup besar sehingga orde galat tidak lagi berlaku",
        "Pembaca mampu menunjukkan jarak tempat pola orde galat berhenti berlaku, lalu menjelaskan tandanya pada "
        "hitungan.",
        [
            "Contoh x = 1 pada hampiran √(1 + x) yang memberi galat jauh lebih besar daripada taksiran",
            "Sebabnya: suku berorde tinggi tidak lagi kecil dibandingkan suku utama",
            "Kesimpulan bahwa pola orde galat hanya berlaku untuk jarak kecil",
        ],
        "Batas keberlakuan orde galat adalah jarak tempat suku berorde tinggi tidak lagi dapat diabaikan. Di luar "
        "jarak itu, pola penyusutan masih cenderung berlaku tetapi taksirannya menjadi jauh dari kenyataan.",
        "Pertama hitung galat pada jarak yang cukup besar, lalu bandingkan dengan taksiran berdasarkan orde, "
        "kemudian simpulkan batas keberlakuannya, misalnya x = 1 memberi galat 0,086 pada √(1 + x) sedangkan "
        "taksiran berorde x² memberi 0,25.",
        "Contoh: pada √(1 + x) di x = 1 nilai sebenarnya 1,41421 dan hampiran linear 1,5, sehingga galatnya 0,0858 "
        "— lebih kecil daripada taksiran 0,25 tetapi jauh lebih besar daripada pola di jarak kecil. Latihan: "
        "periksa galat hampiran ln(1 + x) ≈ x di x = 1.",
        "Pembahasan berhenti pada satu contoh; pemilihan radius pemakaian hampiran secara menyeluruh dibahas pada "
        "Bab 16.",
        "Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 11 serta Bab 16.",
        "Memakai taksiran orde galat untuk jarak yang jauh, sehingga hasilnya menyesatkan ke arah yang tidak "
        "dapat dipastikan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 batas keberlakuan taksiran galat.",
    ),
)
