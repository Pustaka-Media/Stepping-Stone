# -*- coding: utf-8 -*-
"""bab08_c12.py — Bab 12 Buku 08: Pendekatan Fungsi Eksponensial, Logaritma, dan Trigonometri."""

from _umum import bab, s

BAB = bab(
    "Pendekatan Fungsi Eksponensial, Logaritma, dan Trigonometri",
    "Bab ini menerapkan aproksimasi linear pada fungsi dasar pada titik-titik yang lazim dipakai perhitungan. "
    "Kelima fungsi dasar di sini dipakai berulang pada buku lain, sehingga pola hampirannya perlu dikenal sampai "
    "hafal beserta batas galatnya.",
    s(
        "Hampiran e^x ≈ 1 + x dan batas galatnya",
        "Pembaca mampu memakai hampiran e^x ≈ 1 + x di sekitar nol, lalu membatasi galatnya pada selang kecil.",
        [
            "Penyusunan hampiran dari titik sentuh a = 0",
            "Batas galat melalui turunan kedua e^x yang sama dengan fungsinya",
            "Contoh e^{0,1} dengan hampiran 1,1",
        ],
        "Hampiran eksponensial di sekitar nol adalah e^x ≈ 1 + x, karena e^0 = 1 dan turunannya di nol juga 1. "
        "Galatnya dibatasi oleh suku x²/2 kali nilai terbesar e^x pada selang.",
        "Pertama tulis hampirannya, lalu batasi e^x pada selang, kemudian susun batas galatnya, misalnya pada "
        "|x| ≤ 0,1 batas galatnya sekitar 0,0055.",
        "Contoh: e^{0,1} ≈ 1,1 sedangkan nilai sebenarnya 1,10517, sehingga galatnya 0,00517 dan batas x²e^{0,1}/2 "
        "= 0,00553 memang aman. Latihan: hampiri e^{−0,05} dan batasi galatnya.",
        "Pembahasan hanya sampai hampiran orde satu; hampiran kuadrat dan kubik untuk fungsi yang sama dibahas "
        "sebagai contoh pada Bab 11 dan tidak diulang di sini.",
        "Subbab ini memakai hampiran linear Bab 2 dan menjadi pola Subbab B sampai E.",
        "Memakai hampiran e^x ≈ 1 + x untuk x besar, sehingga hasilnya menyimpang sangat jauh.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 hampiran fungsi "
        "eksponensial.",
    ),
    s(
        "Hampiran ln(1 + x) ≈ x dan batas galatnya",
        "Pembaca mampu memakai hampiran ln(1 + x) ≈ x di sekitar nol, lalu membatasi galatnya dan menjelaskan "
        "arah penyimpangannya.",
        [
            "Penyusunan hampiran dari titik sentuh a = 0",
            "Arah penyimpangan: hampiran selalu lebih besar daripada nilai sebenarnya",
            "Contoh ln(1,1) dengan hampiran 0,1",
        ],
        "Hampiran logaritma di sekitar nol adalah ln(1 + x) ≈ x, karena turunan ln(1 + x) di nol sama dengan 1. "
        "Hampiran ini selalu melebihkan nilai sebenarnya untuk x > 0.",
        "Pertama tulis hampirannya, lalu periksa tanda galat melalui fungsi bantu, kemudian batasi besarnya, "
        "misalnya |ln(1 + x) − x| ≤ x²/2 pada selang kecil.",
        "Contoh: ln(1,1) ≈ 0,1 sedangkan nilai sebenarnya 0,09531, sehingga hampirannya melebihkan sekitar "
        "0,00469. Latihan: hampiri ln(0,95) dengan hampiran yang sama dan tentukan arah penyimpangannya.",
        "Pembahasan hanya sampai hampiran orde satu; ketaksamaan ln(1 + x) ≤ x sudah dibuktikan pada Bab 8 Subbab C "
        "dan tidak diulang.",
        "Subbab ini memakai Subbab A sebagai pembanding dan menjadi pola Subbab C.",
        "Melewatkan tanda negatif pada ln(1 + x) ketika x negatif, sehingga arah penyimpangannya terbalik.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 hampiran fungsi logaritma.",
    ),
    s(
        "Hampiran sin x ≈ x dan tan x ≈ x",
        "Pembaca mampu memakai hampiran sin x ≈ x dan tan x ≈ x untuk sudut kecil, lalu menjelaskan arah "
        "penyimpangan masing-masing.",
        [
            "Hampiran dari titik sentuh a = 0 dengan turunan 1",
            "Arah penyimpangan yang berlawanan antara sin dan tan",
            "Contoh sin 0,1 dan tan 0,1",
        ],
        "Hampiran sudut kecil menyatakan bahwa untuk x kecil, sin x dan tan x keduanya mendekati x. Penyimpangannya "
        "berlawanan arah: sin x lebih kecil daripada x, sedangkan tan x lebih besar.",
        "Pertama tulis hampirannya, lalu hitung nilai sebenarnya, kemudian tentukan arah penyimpangannya melalui "
        "suku berikutnya, misalnya sin x ≈ x − x³/6 dan tan x ≈ x + x³/3.",
        "Contoh: sin 0,1 ≈ 0,099833 sedangkan hampirannya 0,1, dan tan 0,1 ≈ 0,100335 sedangkan hampirannya juga "
        "0,1. Latihan: hampiri sin 0,05 dan tan 0,05 lalu bandingkan dengan nilai sebenarnya.",
        "Pembahasan tidak membahas hampiran untuk sudut yang tidak kecil; di luar selang kecil hampiran itu tidak "
        "lagi memadai, seperti dijelaskan pada Bab 16.",
        "Subbab ini memakai hampiran linear Bab 2 dan menjadi bahan Subbab D.",
        "Memakai hampiran sin x ≈ x dan tan x ≈ x secara bertukar, padahal arah penyimpangan keduanya berlawanan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 hampiran sudut kecil.",
    ),
    s(
        "Memilih titik sentuh yang lazim untuk tiap fungsi",
        "Pembaca mampu memilih titik sentuh yang lazim untuk setiap fungsi dasar, lalu menjelaskan alasan "
        "pemilihannya.",
        [
            "Titik sentuh nol untuk fungsi yang nilainya mudah dihitung di nol",
            "Titik sentuh lain untuk fungsi yang tidak terdefinisi di nol, misalnya ln x di a = 1",
            "Contoh ln x di sekitar 1 dan √x di sekitar 4",
        ],
        "Titik sentuh lazim adalah titik yang membuat nilai fungsi dan turunannya mudah dihitung. Untuk fungsi yang "
        "tidak terdefinisi di nol, titik itu digeser ke bilangan yang mudah, misalnya 1 untuk logaritma.",
        "Pertama periksa domain fungsi, lalu pilih titik yang nilainya mudah dihitung, kemudian susun hampirannya, "
        "misalnya ln x di a = 1 memberi ln x ≈ x − 1.",
        "Contoh: ln 1,05 ≈ 0,05 dengan titik sentuh 1, dan √4,2 ≈ 2,05 dengan titik sentuh 4. Latihan: pilih titik "
        "sentuh untuk hampiran ln 2,1 dan √8,3.",
        "Pembahasan tidak membahas fungsi yang tidak mempunyai titik sentuh mudah sama sekali; keadaan itu "
        "diselesaikan dengan pendekatan bertingkat dan tidak termasuk cakupan bab ini.",
        "Subbab ini memakai Subbab A sampai C dan menjadi bahan Subbab E.",
        "Memilih titik sentuh nol untuk ln x, sehingga hampirannya tidak dapat disusun karena fungsinya tidak "
        "terdefinisi di sana.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 pemilihan titik "
        "sentuh.",
    ),
    s(
        "Kasus batas: hampiran sudut kecil yang dipakai di luar selangnya",
        "Pembaca mampu menunjukkan penyimpangan hampiran sudut kecil ketika dipakai pada sudut besar, lalu "
        "menetapkan batas pemakaiannya.",
        [
            "Contoh sin 0,5 yang bergalat sekitar 0,0026",
            "Contoh sin 1,5 yang bergalat lebih dari 0,1",
            "Penetapan batas pemakaian berdasarkan galat yang masih diterima",
        ],
        "Pemakaian di luar selang adalah keadaan ketika hampiran sudut kecil dipakai pada sudut yang tidak lagi "
        "kecil. Penyimpangannya tumbuh secepat pangkat tiga sudut, sehingga cepat menjadi besar.",
        "Pertama hitung galat pada beberapa sudut, lalu tentukan sudut terbesar yang galatnya masih dapat diterima, "
        "kemudian tetapkan batasnya, misalnya galat 1% tercapai di sekitar 0,4 radian.",
        "Contoh: galat sin x ≈ x sekitar 0,0026 pada x = 0,5 dan sekitar 0,0707 pada x = 1,5, sehingga batas "
        "pemakaiannya jauh di bawah 1 radian. Latihan: tentukan sudut terbesar agar galat sin x ≈ x di bawah 0,01.",
        "Pembahasan berhenti pada penetapan batas melalui hitungan; jaminan formalnya memakai batas galat Bab 3.",
        "Subbab ini menutup Bab 12 dan menyiapkan Bab 13.",
        "Memakai hampiran sudut kecil pada sudut satu radian penuh, sehingga hasilnya menyimpang lebih dari 15%.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 batas pemakaian hampiran sudut kecil.",
    ),
)
