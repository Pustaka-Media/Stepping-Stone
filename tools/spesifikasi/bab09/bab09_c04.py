# -*- coding: utf-8 -*-
"""bab09_c04.py — Bab 4 Buku 09: Aturan Pangkat dan Pengaruh Pangkat Khusus −1."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Aturan Pangkat dan Pengaruh Pangkat Khusus −1",
    "Bab ini menyusun aturan pangkat terbalik beserta satu pengecualian yang menjadi sumber kesalahan "
    "terbanyak: pangkat −1. Pengecualian itu dibahas sebagai akibat pembagian dengan nol, bukan sebagai "
    "hafalan terpisah.",
    s(
        "Aturan pangkat terbalik untuk pangkat selain −1",
        "Pembaca mampu menerapkan aturan pangkat terbalik pada pangkat bulat dan pecahan, lalu memeriksa "
        "hasilnya dengan penurunan.",
        [
            "Aturan umum: pangkat naik satu, dibagi pangkat baru",
            "Keberlakuan untuk pangkat negatif dan pecahan",
            "Contoh ∫x⁴ dx dan ∫x^{−3} dx",
        ],
        "Untuk n ≠ −1, antiturunan x^n adalah x^{n+1}/(n+1) ditambah konstanta. Aturan ini berlaku untuk "
        "pangkat bulat, negatif, maupun pecahan selama x^n terdefinisi pada selang yang dibicarakan.",
        "Pertama tambahkan satu pada pangkat, lalu bagi dengan pangkat baru, kemudian periksa dengan menurunkan "
        "hasilnya, misalnya x⁴ menjadi x⁵/5.",
        "Contoh: ∫x⁴ dx = x⁵/5 + C, dan ∫x^{−3} dx = −x^{−2}/2 + C. Latihan: hitung ∫x^{−2} dx dan ∫x^{7} dx.",
        "Pembahasan tidak membahas pangkat tak rasional yang memerlukan penulisan ulang; bentuk semacam itu "
        "muncul pada Bab 14.",
        "Subbab ini memakai aturan pangkat Buku 04 Bab 2 dan menjadi dasar Bab 5 dan Bab 7.",
        "Membagi dengan pangkat lama alih-alih pangkat baru, sehingga hasilnya terlalu besar dengan faktor "
        "(n + 1)/n.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 aturan pangkat.",
    ),
    s(
        "Mengapa pangkat −1 ditangani terpisah",
        "Pembaca mampu menjelaskan kegagalan rumus pangkat pada n = −1 melalui pembagian dengan nol, lalu "
        "menyebutkan bentuk penggantinya.",
        [
            "Pembagian dengan nol sebagai sumber kegagalan",
            "Pangkat baru n + 1 = 0 yang tidak dapat menjadi penyebut",
            "Bentuk pengganti: logaritma natural nilai mutlak",
        ],
        "Rumus pangkat menuntut pembagian dengan n + 1. Pada n = −1, pembagi itu bernilai nol sehingga rumus "
        "tidak dapat dipakai, dan antiturunannya berpindah ke keluarga logaritma.",
        "Pertama periksa pangkatnya, lalu pilih aturan yang berlaku, kemudian periksa hasil dengan penurunan, "
        "misalnya x^{−1} berpindah ke ln|x|.",
        "Contoh: ∫x^{−1} dx tidak dapat ditulis x⁰/0, melainkan ln|x| + C. Latihan: jelaskan mengapa "
        "∫x^{−1,0001} dx masih dapat memakai rumus pangkat.",
        "Pembahasan tidak menurunkan bentuk logaritma dari definisi; penurunannya dibahas pada Subbab C.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 9 Subbab A.",
        "Menuliskan hasil x⁰/0 sebagai nol karena pangkatnya nol, padahal bentuk itu tidak terdefinisi.",
        "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §1.6 kasus khusus pangkat −1.",
    ),
    s(
        "Memeriksa antiturunan 1/x melalui penurunan logaritma",
        "Pembaca mampu memeriksa bahwa turunan ln|x| sama dengan 1/x pada kedua selang, lalu memakai hasil itu "
        "sebagai antiturunan.",
        [
            "Turunan ln x untuk x > 0 dan ln(−x) untuk x < 0",
            "Peran nilai mutlak dalam menyatukan kedua selang",
            "Contoh ∫(1/x) dx dan ∫(3/x) dx",
        ],
        "Turunan ln|x| sama dengan 1/x pada setiap selang tempat fungsi itu terdefinisi. Nilai mutlak "
        "diperlukan agar hasilnya sah pada x negatif sekaligus.",
        "Pertama periksa selang tanda x, lalu turunkan ln|x| pada selang itu, kemudian tuliskan hasilnya dengan "
        "konstanta, misalnya 3/x menghasilkan 3 ln|x|.",
        "Contoh: ∫(1/x) dx = ln|x| + C, dan ∫(3/x) dx = 3 ln|x| + C. Latihan: hitung ∫(−2/x) dx.",
        "Pembahasan tidak membahas penggabungan dua konstanta pada domain terputus; hal itu sudah dibahas pada "
        "Bab 1 Subbab C.",
        "Subbab ini memakai Subbab B dan menjadi dasar Bab 9.",
        "Menuliskan ln x tanpa nilai mutlak, sehingga hasilnya tidak sah untuk x negatif.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.3 antiturunan 1/x.",
    ),
    s(
        "Pangkat pecahan dan penulisan akar sebelum integrasi",
        "Pembaca mampu menulis ulang akar sebagai pangkat pecahan, lalu menerapkan aturan pangkat pada hasil "
        "penulisan itu.",
        [
            "Penulisan √x sebagai x^{1/2} dan ∛x sebagai x^{1/3}",
            "Penulisan 1/√x sebagai x^{−1/2}",
            "Contoh ∫√x dx dan ∫dx/∛x",
        ],
        "Aturan pangkat hanya berlaku pada bentuk pangkat. Akar yang ditulis sebagai pangkat pecahan dapat "
        "diintegrasikan langsung tanpa aturan tambahan.",
        "Pertama ubah akar menjadi pangkat, lalu terapkan aturan pangkat, kemudian tuliskan kembali sebagai akar "
        "bila perlu, misalnya √x menjadi (2/3)x^{3/2}.",
        "Contoh: ∫√x dx = (2/3)x^{3/2} + C, dan ∫dx/∛x = (3/2)x^{2/3} + C. Latihan: hitung ∫dx/√x.",
        "Pembahasan tidak membahas akar yang berada di dalam akar; penulisan ulang bentuk semacam itu menjadi "
        "bahan Bab 14.",
        "Subbab ini memakai Subbab A dan menjadi bekal Bab 7.",
        "Membagi dengan pangkat baru yang masih berbentuk pecahan tanpa menyederhanakan, sehingga hasilnya "
        "ditulis sebagai pecahan bertingkat yang sulit dibaca.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 pangkat pecahan.",
    ),
    s(
        "Kasus batas: selang yang memuat nol pada pangkat negatif",
        "Pembaca mampu menentukan selang tempat antiturunan pangkat negatif sah, lalu menunjukkan contoh yang "
        "gagal bila nol ikut disertakan.",
        [
            "Ketidakterdefinisian x^n di nol untuk n negatif",
            "Pemecahan selang di sekitar nol",
            "Contoh ∫x^{−2} dx pada selang yang memuat nol",
        ],
        "Pangkat negatif tidak terdefinisi di nol, sehingga antiturunannya hanya sah pada selang yang tidak "
        "memuat nol. Menyertakan nol membuat hasil tidak bermakna.",
        "Pertama periksa apakah nol termasuk selang, lalu pecah selang bila perlu, kemudian tulis konstanta "
        "terpisah, misalnya x^{−2} pada (−∞, 0) dan (0, ∞).",
        "Contoh: antiturunan x^{−2} adalah −1/x + C, tetapi C pada dua selang di sekitar nol boleh berbeda. "
        "Latihan: tentukan selang sah antiturunan x^{−3}.",
        "Pembahasan tidak membahas antiturunan yang mengambil nilai berbeda pada kedua sisi nol; kasus itu "
        "termasuk fungsi sepotong pada Bab 12.",
        "Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 18.",
        "Menganggap hasil −1/x berlaku di seluruh garis bilangan, termasuk di nol yang tidak termasuk domain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.9 selang "
        "keberlakuan antiturunan pangkat negatif.",
    ),
)
