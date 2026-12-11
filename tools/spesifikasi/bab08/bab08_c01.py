# -*- coding: utf-8 -*-
"""bab08_c01.py — Bab 1 Buku 08: Pengantar Aproksimasi dan Pengukuran Galat."""

from _umum import bab, s

BAB = bab(
    "Pengantar Aproksimasi dan Pengukuran Galat",
    "Bab ini membedakan galat absolut, galat relatif, dan toleransi hitung sebagai dasar menilai kualitas "
    "sebuah pendekatan. Pembedaan itu penting karena angka yang tampak kecil dapat berarti sangat besar "
    "ketika nilainya sendiri kecil, dan sebaliknya.",
    s(
        "Galat absolut dan galat relatif",
        "Pembaca mampu menghitung galat absolut dan galat relatif sebuah pendekatan, lalu menjelaskan kapan "
        "masing-masing ukuran dipakai.",
        [
            "Definisi galat absolut sebagai selisih nilai hampiran dan nilai acuan",
            "Definisi galat relatif sebagai galat absolut dibagi nilai acuan",
            "Contoh pendekatan π ≈ 3,14 dibandingkan nilai acuan 3,14159",
        ],
        "Galat absolut adalah besar selisih antara nilai hampiran dan nilai acuan, ditulis |hampiran − acuan|. "
        "Galat relatif adalah galat absolut dibagi nilai acuan, sehingga menyatakan besar kesalahan dalam "
        "perbandingan terhadap nilainya sendiri.",
        "Pertama tentukan nilai acuan, lalu hitung selisihnya untuk memperoleh galat absolut, kemudian bagi "
        "dengan nilai acuan untuk memperoleh galat relatif, misalnya π ≈ 3,14 memberi galat absolut 0,00159 "
        "dan galat relatif 0,000507.",
        "Contoh: pendekatan π ≈ 3,14 mempunyai galat relatif sekitar 5,07 × 10⁻⁴, sedangkan pendekatan 22/7 "
        "mempunyai galat relatif sekitar 4,03 × 10⁻⁴. Latihan: hitung kedua galat untuk pendekatan √2 ≈ 1,414.",
        "Pembahasan hanya memakai kedua ukuran galat itu; ukuran lain seperti galat baku tidak dibahas karena "
        "termasuk wilayah statistika dan tidak dipakai pada buku ini.",
        "Subbab ini memakai nilai mutlak Buku 01 Bab 3 dan menjadi dasar Subbab B sampai E.",
        "Menilai kualitas pendekatan hanya dari galat absolut, sehingga pendekatan untuk bilangan kecil "
        "dianggap lebih buruk padahal galat relatifnya sama.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 galat absolut dan galat "
        "relatif.",
    ),
    s(
        "Toleransi hitung dan kriteria berhenti",
        "Pembaca mampu menetapkan toleransi hitung sebuah pekerjaan pendekatan, lalu memakainya sebagai "
        "kriteria berhenti.",
        [
            "Toleransi sebagai batas galat yang masih dapat diterima",
            "Kriteria berhenti: pengulangan dihentikan ketika galat di bawah toleransi",
            "Contoh penetapan toleransi 0,001 pada penaksiran sebuah akar",
        ],
        "Toleransi hitung adalah batas galat terbesar yang masih dianggap memadai untuk keperluan tertentu. "
        "Toleransi itu menjadi kriteria berhenti, yaitu patokan kapan pekerjaan pendekatan dinyatakan cukup.",
        "Pertama tetapkan keperluan ketelitiannya, lalu pilih toleransi yang sesuai, kemudian hentikan "
        "pekerjaan ketika galat sudah di bawah toleransi itu, misalnya toleransi 0,001 pada penaksiran akar "
        "berarti empat angka di belakang koma sudah memadai.",
        "Contoh: penaksiran √2 dengan toleransi 0,001 cukup berhenti pada 1,414, sedangkan toleransi 0,00001 "
        "menuntut 1,41421. Latihan: tentukan banyak angka yang diperlukan untuk toleransi 10⁻⁶ pada ln 2.",
        "Pembahasan tidak membahas pemilihan toleransi berdasarkan analisis galat yang rumit; pemilihan itu "
        "diserahkan pada keperluan pemakainya dan tidak dinilai di sini.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta Bab 14.",
        "Memilih toleransi lebih kecil daripada ketelitian alat yang dipakai, sehingga pekerjaan tidak pernah "
        "mencapai kriteria berhentinya.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 toleransi dan kriteria "
        "berhenti.",
    ),
    s(
        "Tiga sumber galat dalam hitungan",
        "Pembaca mampu memisahkan tiga sumber galat, yaitu pemodelan, pemotongan, dan pembulatan, lalu "
        "menunjukkan mana yang dapat dikendalikan pada pekerjaan tangan.",
        [
            "Galat pemodelan yang berasal dari penyederhanaan gejala",
            "Galat pemotongan yang berasal dari pemakaian rumus terpotong",
            "Galat pembulatan yang berasal dari keterbatasan angka yang disimpan",
        ],
        "Galat pemodelan muncul karena gejala sebenarnya disederhanakan menjadi rumus. Galat pemotongan muncul "
        "karena rumus yang dipakai hanya sebagian, dan galat pembulatan muncul karena bilangan disimpan dengan "
        "jumlah angka terbatas.",
        "Pertama tandai tahap pekerjaan yang menghasilkan galat, lalu klasifikasikan sumbernya, kemudian "
        "tentukan mana yang dapat diperkecil dengan usaha wajar, misalnya toleransi ketat mengurangi galat "
        "pemotongan tetapi tidak mengurangi galat pemodelan.",
        "Contoh: pendekatan √(1 + x) ≈ 1 + x/2 pada x = 0,1 mengandung galat pemotongan dari suku x² dan galat "
        "pembulatan dari penulisan 0,1 itu sendiri. Latihan: sebutkan sumber galat pada penaksiran volume "
        "tabung dengan jari-jari yang diukur secara kasar.",
        "Pembahasan berhenti pada klasifikasi; penghitungan galat pemotongan secara rinci dibahas pada Bab 4 "
        "dan Bab 11.",
        "Subbab ini memakai Subbab A dan B dan menjadi kerangka seluruh buku ini.",
        "Menyalahkan pembulatan atas galat yang sebenarnya berasal dari pemotongan rumus, sehingga usahanya "
        "diarahkan ke tempat yang salah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 sumber galat pada hampiran.",
    ),
    s(
        "Membaca notasi galat dan tanda hampiran",
        "Pembaca mampu membaca notasi E(x), O(x²), dan tanda ± pada penulisan galat, lalu memakainya tanpa "
        "menyalahartikan artinya.",
        [
            "Penulisan galat sebagai E(x) beserta arti tanda mutlaknya",
            "Penulisan orde galat sebagai O(x²) dan artinya",
            "Contoh penulisan galat hampiran √(1 + x)",
        ],
        "Notasi galat adalah cara menuliskan besar dan laju penyusutan galat. E(x) menyatakan besar galat itu "
        "sendiri, sedangkan O(x²) menyatakan bahwa galat menyusut secepat x² ketika x menuju nol, tanpa "
        "menyebut tetapan pengalinya.",
        "Pertama tulis bentuk hampirannya, lalu hitung selisih terhadap nilai sebenarnya, kemudian nyatakan "
        "selisih itu dengan notasi yang sesuai, misalnya √(1 + x) = 1 + x/2 + E(x) dengan E(x) berorde x².",
        "Contoh: pada x = 0,1 hampiran 1 + x/2 memberi 1,05 sedangkan nilai sebenarnya 1,04881, sehingga "
        "galatnya sekitar 0,00119 yang berorde x². Latihan: tuliskan galat hampiran (1 + x)³ ≈ 1 + 3x beserta "
        "ordernya.",
        "Pembahasan tidak menuntut definisi formal notasi O; pengertiannya dipakai sebatas menyatakan laju "
        "penyusutan galat, dan definisi formalnya menjadi bahan Buku 32.",
        "Subbab ini memakai Subbab A sampai C dan menjadi bahan Bab 4.",
        "Membaca O(x²) sebagai galat yang besarnya tepat x², padahal notasi itu hanya menyatakan laju, bukan "
        "besaran.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 notasi orde galat.",
    ),
    s(
        "Kasus batas: hampiran yang lebih buruk daripada tebakan sederhana",
        "Pembaca mampu menunjukkan keadaan ketika hampiran resmi memberi hasil lebih buruk daripada tebakan "
        "sederhana, lalu menjelaskan penyebabnya.",
        [
            "Contoh hampiran linear yang gagal karena titik sentuh terlalu jauh dari titik hitung",
            "Contoh tebakan sederhana yang kebetulan lebih dekat",
            "Kesimpulan bahwa kualitas hampiran bergantung pada jarak, bukan pada kerumitan rumusnya",
        ],
        "Hampiran yang lebih buruk adalah keadaan ketika rumus hampiran memberi galat lebih besar daripada "
        "tebakan kasar. Penyebabnya jarak titik hitung ke titik sentuh yang terlalu jauh, sehingga suku orde "
        "tinggi tidak lagi kecil.",
        "Pertama hitung galat hampiran, lalu bandingkan dengan tebakan sederhana, kemudian periksa jarak titik "
        "hitung ke titik sentuh, misalnya √(1 + x) ≈ 1 + x/2 menjadi buruk ketika x besar.",
        "Contoh: hampiran √(9 + 1) ≈ 3 + 1/6 = 3,167 memberi galat 0,005, sedangkan tebakan 3,2 justru lebih "
        "jauh; namun hampiran √(9 + 6) ≈ 3 + 1 = 4 memberi galat 0,128 sehingga tebakan sederhana dapat lebih "
        "baik. Latihan: bandingkan hampiran √(16 + 4) dengan tebakan 4,2.",
        "Pembahasan berhenti pada satu contoh pembanding; analisis radius pemakaian hampiran secara rinci "
        "dibahas pada Bab 16.",
        "Subbab ini menutup Bab 1 dan menjadi peringatan bagi seluruh buku ini.",
        "Memakai hampiran linear untuk selisih besar tanpa memeriksa galatnya, sehingga hasilnya lebih buruk "
        "daripada tebakan kasar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 batas keberlakuan hampiran linear.",
    ),
)
