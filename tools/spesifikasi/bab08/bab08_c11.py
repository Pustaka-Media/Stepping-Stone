# -*- coding: utf-8 -*-
"""bab08_c11.py — Bab 11 Buku 08: Pendekatan Kuadrat dan Kubik serta Pembatasan Galatnya."""

from _umum import bab, s

BAB = bab(
    "Pendekatan Kuadrat dan Kubik serta Pembatasan Galatnya",
    "Bab ini membangun pendekatan derajat dua dan tiga serta membatasi sisa galatnya dengan ketaksamaan. Batas "
    "cakupannya tegas: pendekatan kuadrat dan kubik beserta batas sisa hanya sampai contoh polinomial, sedangkan "
    "teorema Taylor dan bentuk sisa umum menjadi milik Buku 32 dan operasi deret menjadi milik Buku 31.",
    s(
        "Menyusun pendekatan kuadrat di titik sentuh",
        "Pembaca mampu menyusun pendekatan kuadrat sebuah fungsi di titik sentuh dengan menyamakan nilai, "
        "kemiringan, dan kecekungannya.",
        [
            "Bentuk P₂(x) = f(a) + f′(a)(x − a) + f″(a)(x − a)²/2",
            "Tiga kesamaan di titik sentuh: nilai, kemiringan, dan kecekungan",
            "Contoh √(1 + x) ≈ 1 + x/2 − x²/8",
        ],
        "Pendekatan kuadrat adalah polinomial derajat dua yang meniru fungsi di titik sentuh sampai turunan kedua. "
        "Bentuknya memuat pembagi 2 karena turunan kedua dari (x − a)² adalah 2.",
        "Pertama hitung f(a), f′(a), dan f″(a), lalu susun P₂ dengan pembagi yang sesuai, kemudian periksa "
        "kesamaannya di titik sentuh, misalnya √(1 + x) memberi 1 + x/2 − x²/8.",
        "Contoh: P₂(0,1) = 1 + 0,05 − 0,00125 = 1,04875, sedangkan nilai sebenarnya 1,04881 sehingga galatnya "
        "sekitar 6 × 10⁻⁵. Latihan: susun pendekatan kuadrat ln(1 + x) di a = 0.",
        "Pembahasan hanya sampai orde dua; pembangunan deret umum beserta pembuktian bentuknya menjadi milik Buku "
        "32 dan tidak dibangun di sini.",
        "Subbab ini memakai turunan kedua Buku 04 dan menjadi dasar Subbab B sampai E.",
        "Menghilangkan pembagi 2 pada suku kuadrat, sehingga kecekungan hamirannya tidak lagi sama dengan fungsi "
        "aslinya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 pendekatan "
        "kuadrat.",
    ),
    s(
        "Menyusun pendekatan kubik dan memeriksa keempat kesamaannya",
        "Pembaca mampu menyusun pendekatan kubik, lalu memeriksa bahwa nilai, kemiringan, kecekungan, dan turunan "
        "ketiganya sama di titik sentuh.",
        [
            "Bentuk P₃(x) dengan tambahan suku f‴(a)(x − a)³/6",
            "Empat kesamaan di titik sentuh sampai turunan ketiga",
            "Contoh (1 + x)^{1/2} dengan pendekatan kubik",
        ],
        "Pendekatan kubik adalah polinomial derajat tiga yang meniru fungsi sampai turunan ketiga di titik sentuh. "
        "Pembaginya 6 karena turunan ketiga dari (x − a)³ adalah 6.",
        "Pertama hitung turunan sampai ketiga, lalu susun P₃ dengan pembagi yang sesuai, kemudian periksa keempat "
        "kesamaannya, misalnya √(1 + x) memberi tambahan suku x³/16.",
        "Contoh: pendekatan kubik √(1 + x) adalah 1 + x/2 − x²/8 + x³/16, yang di x = 0,1 memberi 1,0488125 dengan "
        "galat sekitar 2 × 10⁻⁶. Latihan: susun pendekatan kubik sin x di a = 0.",
        "Pembahasan hanya sampai orde tiga; penambahan suku lebih tinggi menuntut teorema Taylor dan menjadi bahan "
        "Buku 32.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta D.",
        "Menghilangkan pembagi 6 pada suku kubik, sehingga turunan ketiganya tidak lagi sama di titik sentuh.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pendekatan kubik pada titik sentuh.",
    ),
    s(
        "Membatasi galat pendekatan kuadrat",
        "Pembaca mampu membatasi galat pendekatan kuadrat dengan memakai batas turunan ketiga pada selang yang "
        "dibahas.",
        [
            "Bentuk batas: |E₂| ≤ (M/6)|x − a|³ dengan M batas |f‴|",
            "Penetapan M pada selang",
            "Contoh batas galat √(1 + x) pada |x| ≤ 0,1",
        ],
        "Batas galat pendekatan kuadrat adalah batas atas bagi selisih fungsi dan polinomial kuadratnya. Bentuknya "
        "memuat batas turunan ketiga, karena suku pertama yang dihilangkan berderajat tiga.",
        "Pertama hitung f‴, lalu tentukan batas M pada selang, kemudian susun batas galatnya, misalnya √(1 + x) "
        "mempunyai |f‴| ≤ 3/8 pada |x| ≤ 0,1 sehingga batasnya sekitar 5 × 10⁻⁵.",
        "Contoh: pada |x| ≤ 0,1 batas galat pendekatan kuadrat √(1 + x) sekitar 5 × 10⁻⁵, sedangkan galat "
        "sebenarnya pada x = 0,1 sekitar 6 × 10⁻⁵ — batas itu masih perlu diperiksa dengan M yang lebih tepat. "
        "Latihan: batasi galat pendekatan kuadrat ln(1 + x) pada |x| ≤ 0,1.",
        "Pembahasan memakai bentuk batas ini sebagai jalan pintas; justifikasinya berasal dari teorema nilai "
        "rata-rata berulang dan bentuk sisa Taylor pada Buku 32.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab D.",
        "Memakai nilai turunan ketiga di titik sentuh sebagai M, padahal M harus batas pada seluruh selang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 batas galat pendekatan kuadrat.",
    ),
    s(
        "Membatasi galat pendekatan kubik",
        "Pembaca mampu membatasi galat pendekatan kubik dengan memakai batas turunan keempat, lalu membandingkan "
        "batas itu dengan batas pendekatan kuadrat.",
        [
            "Bentuk batas: |E₃| ≤ (M/24)|x − a|⁴ dengan M batas |f⁗|",
            "Perbandingan batas kuadrat dan kubik pada selang yang sama",
            "Contoh batas galat sin x dengan pendekatan kubik",
        ],
        "Batas galat pendekatan kubik adalah batas atas bagi selisih fungsi dan polinomial kubiknya. Bentuknya "
        "memuat batas turunan keempat dan pembagi 24.",
        "Pertama hitung f⁗, lalu tentukan batas M pada selang, kemudian susun batasnya, misalnya sin x mempunyai "
        "|f⁗| ≤ 1 sehingga batas galatnya |x|⁴/24.",
        "Contoh: pada |x| ≤ 0,2 batas galat pendekatan kubik sin x sekitar 6,7 × 10⁻⁵, sedangkan galat sebenarnya "
        "sekitar 2,6 × 10⁻⁶. Latihan: batasi galat pendekatan kubik cos x pada |x| ≤ 0,2.",
        "Pembahasan hanya sampai orde tiga; bentuk sisa umum untuk sembarang orde menjadi milik Buku 32 dan tidak "
        "dibangun di sini.",
        "Subbab ini memakai Subbab C sebagai pembanding dan menjadi bahan Subbab E.",
        "Memakai pembagi 6 pada batas galat kubik, padahal pembaginya 24 karena turunan keempat dari (x − a)⁴ "
        "adalah 24.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 batas galat "
        "pendekatan kubik.",
    ),
    s(
        "Kasus batas: batas galat yang dilampaui karena M ditetapkan terlalu kecil",
        "Pembaca mampu menunjukkan keadaan ketika batas galat dilampaui, lalu menjelaskan bahwa penyebabnya adalah "
        "M yang tidak benar-benar batas.",
        [
            "Contoh M yang diambil dari titik ujung saja",
            "Perbandingan batas dengan galat sebenarnya yang lebih besar",
            "Cara memperbaiki M dengan memeriksa seluruh selang",
        ],
        "Batas yang dilampaui adalah keadaan ketika galat sebenarnya melebihi batas yang dilaporkan. Penyebabnya "
        "bukan rumus batasnya, melainkan M yang ditetapkan lebih kecil daripada nilai sebenarnya pada selang.",
        "Pertama bandingkan batas dengan galat sebenarnya, lalu bila batas dilampaui periksa kembali M pada seluruh "
        "selang, kemudian perbaiki batasnya, misalnya turunan ketiga yang membesar di ujung selang harus dipakai "
        "sebagai M.",
        "Contoh: bila |f‴| pada √(1 + x) diambil 1/2 padahal nilai terbesarnya 3/8 pada selang sempit, batasnya "
        "tetap aman; sebaliknya mengambil 1/8 membuat batas dilampaui. Latihan: periksa apakah M = 1/4 cukup untuk "
        "√(1 + x) pada |x| ≤ 0,2.",
        "Pembahasan berhenti pada pemeriksaan M; pemilihan selang yang lebih sempit sebagai jalan lain dibahas pada "
        "Bab 16.",
        "Subbab ini menutup Bab 11 dan menegaskan bahwa batas galat hanya sah bila M benar-benar batas.",
        "Mengambil M dari titik sentuh, sehingga batas galatnya terlalu kecil dan jaminannya tidak sah.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 penetapan batas M pada selang.",
    ),
)
