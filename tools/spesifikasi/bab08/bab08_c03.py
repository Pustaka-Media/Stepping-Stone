# -*- coding: utf-8 -*-
"""bab08_c03.py — Bab 3 Buku 08: Ketaksamaan Nilai Mutlak dan Pembatasan Galat."""

from _umum import bab, s

BAB = bab(
    "Ketaksamaan Nilai Mutlak dan Pembatasan Galat",
    "Bab ini memakai ketaksamaan nilai mutlak untuk membatasi besar galat aproksimasi linear pada selang di "
    "sekitar titik sentuh. Hasilnya bukan angka galat yang tepat, melainkan batas aman yang tidak akan "
    "dilampaui, dan batas semacam itulah yang dibutuhkan dalam pekerjaan terapan.",
    s(
        "Ketaksamaan nilai mutlak yang dipakai berulang",
        "Pembaca mampu memakai ketaksamaan segitiga dan sifat nilai mutlak untuk menyusun batas atas suatu "
        "ungkapan.",
        [
            "Ketaksamaan segitiga |a + b| ≤ |a| + |b|",
            "Sifat |a b| = |a| |b| dan |a/b| = |a|/|b|",
            "Contoh penyusunan batas atas |x² − 1| pada selang [0; 0,1]",
        ],
        "Ketaksamaan segitiga menyatakan bahwa nilai mutlak jumlah tidak melebihi jumlah nilai mutlak. Sifat "
        "lain memungkinkan nilai mutlak dipindahkan ke setiap faktor secara terpisah.",
        "Pertama uraikan ungkapan menjadi suku-suku, lalu batasi setiap suku dengan nilai terbesarnya pada "
        "selang, kemudian jumlahkan batasnya, misalnya |x² − 1| ≤ |x|² + 1 ≤ 1,01 pada |x| ≤ 0,1.",
        "Contoh: pada selang |x| ≤ 0,1 diperoleh |3x² + 2x| ≤ 3(0,01) + 2(0,1) = 0,23. Latihan: batasi |x³ − "
        "2x| pada selang |x| ≤ 0,2.",
        "Pembahasan tidak membahas pembuktian ketaksamaan segitiga; sifat itu dipakai sebagai alat, dan "
        "pembuktiannya menjadi bahan Buku 39.",
        "Subbab ini memakai nilai mutlak Buku 01 Bab 3 dan menjadi dasar Subbab B sampai E.",
        "Membatasi setiap suku dengan nilai terbesar pada titik ujung yang berbeda, sehingga batas yang "
        "diperoleh terlalu ketat dan tidak sah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 ketaksamaan nilai mutlak.",
    ),
    s(
        "Batas galat hampiran linear pada satu selang",
        "Pembaca mampu menyusun batas atas galat hampiran linear pada sebuah selang dengan memakai batas turunan "
        "kedua.",
        [
            "Bentuk batas galat: |E(x)| ≤ (M/2)(x − a)² dengan M batas |f″|",
            "Penetapan M pada selang yang dibahas",
            "Contoh batas galat √(1 + x) pada selang |x| ≤ 0,1",
        ],
        "Batas galat hampiran linear adalah batas atas bagi selisih fungsi dan garis singgungnya. Bentuknya "
        "memuat batas turunan kedua M, sehingga batas itu bergantung pada kelengkungan fungsi di selang yang "
        "dibahas.",
        "Pertama hitung f″, lalu tentukan batas M = maks |f″| pada selang, kemudian susun batas galatnya, "
        "misalnya √(1 + x) mempunyai |f″| ≤ 1/4 pada |x| ≤ 0,1 sehingga batas galatnya 0,00125.",
        "Contoh: pada selang |x| ≤ 0,1 batas galat √(1 + x) sekitar 1,25 × 10⁻³, dan galat sebenarnya pada x = "
        "0,1 sekitar 1,19 × 10⁻³ sehingga batas itu memang aman. Latihan: batasi galat hampiran (1 + x)^{1/3} "
        "pada selang |x| ≤ 0,1.",
        "Pembahasan memakai batas turunan kedua sebagai jalan pintas; justifikasinya berasal dari teorema nilai "
        "rata-rata umum yang dibahas pada Bab 11 dan bentuk sisa Taylor pada Buku 32.",
        "Subbab ini memakai Subbab A dan menjadi hasil utama bab ini.",
        "Memakai nilai turunan kedua di titik sentuh saja sebagai M, padahal M harus batas pada seluruh selang "
        "yang dibahas.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 batas galat "
        "hampiran linear.",
    ),
    s(
        "Memilih titik sentuh yang memperkecil batas galat",
        "Pembaca mampu membandingkan batas galat beberapa titik sentuh, lalu memilih titik sentuh yang memberi "
        "batas terkecil.",
        [
            "Pengaruh jarak titik sentuh terhadap besar batas galat",
            "Pemilihan titik sentuh di antara bilangan yang mudah dihitung",
            "Contoh hampiran √10 dengan titik sentuh 9 dan 16",
        ],
        "Pemilihan titik sentuh adalah keputusan memilih a yang membuat batas galat kecil tanpa memerlukan "
        "hitungan yang sulit. Titik sentuh yang dekat memberi batas lebih kecil, tetapi titik yang mudah "
        "dihitung lebih praktis.",
        "Pertama tentukan beberapa calon titik sentuh, lalu hitung batas galat untuk masing-masing, kemudian "
        "pilih yang batasnya paling kecil atau paling praktis, misalnya √10 dihampiri dari a = 9 memberi batas "
        "lebih kecil daripada dari a = 16.",
        "Contoh: hampiran √10 dari a = 9 memberi L(10) = 3,1667 dengan batas galat sekitar 0,0046, sedangkan dari "
        "a = 16 memberi 4,25 dengan batas sekitar 0,0312. Latihan: pilih titik sentuh untuk menghampiri √26 dan "
        "bandingkan batasnya.",
        "Pembahasan tidak membahas pemilihan titik sentuh untuk fungsi yang tidak dapat dihitung tepat di titik "
        "mana pun; keadaan itu diserahkan pada Bab 12.",
        "Subbab ini memakai Subbab B dan menjadi bahan Subbab D.",
        "Memilih titik sentuh yang jauh hanya karena bilangannya bulat, sehingga batas galatnya membesar tanpa "
        "disadari.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 pemilihan titik sentuh hampiran.",
    ),
    s(
        "Membaca batas galat sebagai jaminan, bukan perkiraan",
        "Pembaca mampu membedakan batas galat dari galat sebenarnya, lalu memakai batas itu untuk menjamin "
        "ketelitian hasil.",
        [
            "Perbedaan batas galat dan galat sebenarnya",
            "Jaminan yang diberikan batas: galat tidak akan melampaui batas itu",
            "Contoh perbandingan batas dan galat sebenarnya pada √(1 + 0,1)",
        ],
        "Batas galat adalah angka yang menjamin galat tidak melampauinya, sedangkan galat sebenarnya adalah "
        "selisih yang terjadi pada satu titik. Batas biasanya lebih besar, dan justru karena itu dapat dipakai "
        "sebagai jaminan.",
        "Pertama hitung batas galat pada selang, lalu hitung galat sebenarnya di beberapa titik, kemudian "
        "bandingkan keduanya, misalnya batas 1,25 × 10⁻³ dengan galat sebenarnya 1,19 × 10⁻³.",
        "Contoh: pada hampiran √(1 + x) dengan |x| ≤ 0,1 batasnya 1,25 × 10⁻³ dan galat terbesar yang terjadi "
        "1,19 × 10⁻³, sehingga batas itu aman tetapi tidak ketat. Latihan: bandingkan batas dan galat sebenarnya "
        "pada hampiran sin x ≈ x untuk |x| ≤ 0,2.",
        "Pembahasan tidak menuntut batas terketat; yang dituntut hanya batas yang sah dan cukup kecil untuk "
        "keperluan yang dinyatakan.",
        "Subbab ini memakai Subbab B dan menjadi bahan Bab 11.",
        "Menganggap batas galat sebagai galat yang benar-benar terjadi, sehingga hasilnya dilaporkan terlalu "
        "pesimistis.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 batas galat dan galat "
        "sebenarnya.",
    ),
    s(
        "Kasus batas: selang yang memuat titik dengan turunan kedua tak terbatas",
        "Pembaca mampu menunjukkan keadaan ketika batas galat tidak dapat disusun karena turunan keduanya tak "
        "terbatas, lalu menyempitkan selang sebagai jalan keluar.",
        [
            "Contoh fungsi dengan turunan kedua membesar tanpa batas di dekat titik tertentu",
            "Penyempitan selang agar batas M menjadi berhingga",
            "Contoh √x di sekitar titik asal",
        ],
        "Turunan kedua tak terbatas adalah keadaan ketika |f″| membesar tanpa batas di dekat titik tertentu. Pada "
        "keadaan itu batas galat pada selang yang memuat titik tersebut tidak berhingga, sehingga selangnya harus "
        "disempitkan atau digeser.",
        "Pertama periksa apakah f″ terbatas pada selang, lalu bila tidak geser titik sentuh menjauhi titik itu, "
        "kemudian susun batasnya, misalnya √x di dekat 0 harus dihampiri dari titik sentuh yang cukup jauh.",
        "Contoh: hampiran √x di sekitar 0 tidak dapat dibatasi galatnya, tetapi di sekitar a = 1 dengan selang "
        "|x − 1| ≤ 0,1 batasnya berhingga. Latihan: periksa batas galat (1 + x)^{1/3} di sekitar x = −1.",
        "Pembahasan berhenti pada penyempitan selang; penanganan titik singular secara umum sudah dibahas pada "
        "Buku 06 dan tidak diulang.",
        "Subbab ini menutup Bab 3 dan menjadi peringatan bagi Bab 11.",
        "Memakai batas galat yang memuat M tak berhingga, sehingga batasnya tidak memberi jaminan apa pun.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 keterbatasan batas galat di dekat titik "
        "singular.",
    ),
)
