# -*- coding: utf-8 -*-
"""bab05_c15.py — Bab 15 Buku 05: Optimasi dengan Kendala (Pengali Lagrange)."""

from _umum import bab, s

BAB = bab(
    "Optimasi dengan Kendala (Pengali Lagrange)",
    "Bab ini memperkenalkan pengali Lagrange sebagai cara menyelesaikan masalah berkendala tanpa "
    "harus menyatakan satu peubah dari kendalanya. Perlakuan di sini sengaja dibatasi pada "
    "kendala satu persamaan dengan dua peubah dan pada penetapan titik stasioner; penggolongan "
    "lengkap dengan matriks Hessian berkait, kendala lebih dari satu, serta penafsiran pengali "
    "sebagai harga bayangan menjadi milik Aljabar Linier Buku 18 Bab 8 yang wajib dibaca untuk "
    "pemakaian teknis.",
    s(
        "Fungsi Lagrange dan syarat stasionernya",
        "Pembaca mampu menyusun fungsi Lagrange dari masalah berkendala dan menuliskan ketiga "
        "syarat stasioner yang harus dipenuhi bersama kendalanya.",
        [
            "Susunan fungsi Lagrange L(x, y, λ) = f(x, y) − λ(g(x, y) − c)",
            "Tiga syarat stasioner: Lx = 0, Ly = 0, dan Lλ = 0 yang mengembalikan kendala",
            "Pembacaan λ sebagai pengali, bukan sebagai peubah keputusan",
        ],
        "Fungsi Lagrange adalah L(x, y, λ) = f(x, y) − λ(g(x, y) − c) untuk masalah dengan kendala "
        "g(x, y) = c. Pengali Lagrange ditulis λ, dan syarat stasionernya ∂L/∂x = 0, ∂L/∂y = 0, "
        "serta ∂L/∂λ = 0.",
        "Pertama susun L dengan mengurangkan kendala yang sudah dipindah ruas, lalu turunkan L "
        "terhadap x, y, dan λ, kemudian selesaikan ketiga persamaan secara bersama, misalnya "
        "memaksimumkan x·y dengan kendala x + y = 10 memberi L = xy − λ(x + y − 10).",
        "Contoh: L = xy − λ(x + y − 10) memberi y − λ = 0, x − λ = 0, dan x + y = 10 sehingga "
        "x = y = 5 dan λ = 5. Latihan: susun fungsi Lagrange untuk memaksimumkan x²y dengan "
        "kendala x + y = 6.",
        "Penyusunan berhenti pada penulisan fungsi dan syaratnya; penyelesaian sistemnya "
        "dikerjakan pada Subbab B, dan syarat cukup orde kedua dengan matriks Hessian berkait "
        "tidak dibahas di sini karena menjadi milik Buku 18 Bab 8.",
        "Fungsi Lagrange memakai turunan parsial yang dibangun pada Buku 16 Bab 2, dan menjadi "
        "alat utama Bab 15.",
        "Menuliskan L = f + λ(g − c) lalu mengubah tanda λ pada penyelesaian tanpa menyadarinya, "
        "sehingga tanda pengalinya terbalik dari yang seharusnya.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 12 fungsi Lagrange.",
    ),
    s(
        "Menyelesaikan sistem syarat Lagrange pada kendala linear",
        "Pembaca mampu menyelesaikan sistem tiga persamaan Lagrange pada kendala linear dengan "
        "mengeliminasi pengali, lalu memeriksa bahwa jawabannya memenuhi kendala.",
        [
            "Eliminasi λ dengan menyamakan dua persamaan turunan parsial",
            "Penyelesaian pasangan persamaan yang tersisa bersama kendala",
            "Pemeriksaan jawaban dengan menyubstitusikan kembali ke kendala asal",
        ],
        "Mengeliminasi pengali berarti menyatakan λ dari satu persamaan lalu menyubstitusikannya "
        "ke persamaan lain, sehingga sistem tiga persamaan menyusut menjadi dua persamaan dalam "
        "x dan y.",
        "Pertama nyatakan λ dari persamaan Lx = 0, lalu substitusikan ke Ly = 0 sehingga diperoleh "
        "hubungan antara x dan y, kemudian pakai kendala untuk menutup sistem, misalnya "
        "memaksimumkan x²y dengan kendala x + y = 6 memberi 2xy = x² sehingga x = 2y dan "
        "y = 2, x = 4.",
        "Contoh: maksimum x²y dengan kendala x + y = 6 tercapai di x = 4 dan y = 2 dengan nilai 32 "
        "dan λ = 8. Latihan: minimumkan x² + y² dengan kendala x + 2y = 5.",
        "Penyelesaian dibatasi pada kendala linear dengan dua peubah; kendala lengkung "
        "diselesaikan pada Subbab C, dan kendala lebih dari satu diserahkan ke Buku 18 Bab 8.",
        "Subbab ini menjadi inti hitung Bab 15 dan memakai penyelesaian sistem persamaan linear "
        "dari Buku 01 Bab 5.",
        "Membagi dua persamaan tanpa memeriksa kemungkinan pembagi nol, sehingga kasus x = 0 atau "
        "y = 0 hilang dari jawaban.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 12 penyelesaian syarat orde pertama.",
    ),
    s(
        "Kendala lengkung dan penafsiran geometris garis singgung",
        "Pembaca mampu menyelesaikan masalah berkendala lengkung dengan pengali Lagrange dan "
        "menjelaskan hasilnya secara geometris, yaitu kurva sasaran yang menyinggung kurva kendala.",
        [
            "Penyelesaian sistem Lagrange pada kendala lingkaran atau hiperbola sederhana",
            "Penafsiran geometris: gradien f sejajar gradien g di titik optimum",
            "Perbandingan hasil dengan metode substitusi Bab 14",
        ],
        "Pada titik optimum berkendala, kurva tingkat f(x, y) = k menyinggung kurva kendala "
        "g(x, y) = c. Keadaan itu setara dengan gradien f sejajar gradien g, yaitu ∇f = λ∇g.",
        "Pertama susun L dan syarat stasionernya, lalu selesaikan sistemnya dengan memanfaatkan "
        "bentuk kendala, kemudian bandingkan hasilnya dengan penyelesaian substitusi, misalnya "
        "memaksimumkan x + y dengan x² + y² = 25 memberi 1 = 2λx dan 1 = 2λy sehingga x = y.",
        "Contoh: maksimum x + y pada lingkaran x² + y² = 25 tercapai di x = y = 5/√2 ≈ 3,536 "
        "dengan nilai 5√2 ≈ 7,071 dan λ = 1/(2·3,536) ≈ 0,1414. Latihan: maksimumkan x·y dengan "
        "kendala x² + y² = 8 dan bandingkan dengan hasil substitusi.",
        "Penafsiran geometris di sini hanya dipakai sebagai pemeriksa; penggambaran kurva tingkat "
        "dan gradien secara lengkap menjadi bahan Buku 16 dan Buku 18.",
        "Subbab ini memberi verifikasi silang terhadap Bab 14 dan menyiapkan penafsiran λ pada "
        "Subbab D.",
        "Menyimpulkan titik stasioner selalu titik optimum, padahal kesejajaran gradien juga "
        "terjadi pada titik minimum atau titik pelana berkendala.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 penafsiran geometris "
        "pengali Lagrange.",
    ),
    s(
        "Makna pengali Lagrange sebagai kepekaan nilai optimum",
        "Pembaca mampu menafsirkan nilai λ sebagai perkiraan perubahan nilai optimum ketika "
        "kendala dilonggarkan sedikit, dan memakainya menjawab pertanyaan \u201cberapa harga "
        "satu satuan tambahan\u201d.",
        [
            "Pernyataan bahwa λ mendekati perubahan nilai optimum per satuan perubahan kendala",
            "Penerapan pada kendala kapasitas atau anggaran yang dilonggarkan",
            "Pemeriksaan tanda λ sesuai arah pelonggaran kendala",
        ],
        "Pengali Lagrange λ mendekati laju perubahan nilai optimum f terhadap konstanta kendala c, "
        "yaitu λ ≈ Δf/Δc untuk perubahan kecil. Karena itu λ disebut harga bayangan dari kendala.",
        "Pertama selesaikan masalah pada nilai kendala c, lalu selesaikan lagi pada c + Δc, "
        "kemudian bandingkan selisih nilai optimumnya dengan λ pada jawaban pertama, misalnya "
        "memaksimumkan x·y dengan x + y = 10 memberi λ = 5 dan menaikkan kendala menjadi 10,2 "
        "menaikkan nilai optimum sekitar 1.",
        "Contoh: maksimum x·y dengan kendala x + y = 10 adalah 25 dengan λ = 5; bila anggaran "
        "kendala naik menjadi 11, nilai optimumnya 30,25 sehingga per satuan tambahan bernilai "
        "sekitar 5,25, berdekatan dengan λ pada titik awal. Latihan: tafsirkan λ = 8 pada masalah "
        "x²y dengan kendala x + y = 6 bila kendalanya dinaikkan menjadi 6,1.",
        "Penafsiran ini hanya perkiraan orde pertama dan berlaku untuk perubahan kendala yang "
        "kecil; perlakuan eksak dengan teorema selubung dan pembuktian formalnya menjadi milik "
        "Buku 18 Bab 8, sedangkan penerapan ekonominya yang lengkap dibahas pada cabang ekonomi.",
        "Subbab ini menjadi alasan mengapa pengali Lagrange penting di luar soal ujian, dan "
        "menyambung ke analisis sensitivitas Bab 19.",
        "Menganggap λ sebagai nilai optimumnya sendiri, padahal λ adalah laju perubahan nilai "
        "optimum terhadap kendala dan satuannya pun berbeda.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 12 tafsiran pengali Lagrange.",
    ),
    s(
        "Kasus batas: titik stasioner yang bukan optimum berkendala",
        "Pembaca mampu menunjukkan bahwa solusi syarat Lagrange dapat berupa minimum, maksimum, "
        "atau bukan keduanya, dan menyatakan bahwa penggolongan itu memerlukan pemeriksaan "
        "tambahan di luar bab ini.",
        [
            "Contoh kendala lingkaran dengan dua titik stasioner yang satu maksimum dan satu minimum",
            "Contoh kendala yang memberi titik stasioner bukan optimum, yaitu pada fungsi yang "
            "tidak terbatas",
            "Pernyataan bahwa penggolongan memerlukan matriks Hessian berkait dari Buku 18 Bab 8",
        ],
        "Titik stasioner berkendala adalah pasangan (x, y, λ) yang memenuhi ketiga syarat "
        "Lagrange. Titik itu baru dapat disebut optimum setelah syarat orde kedua diperiksa, dan "
        "pemeriksaan itu memakai matriks Hessian berkait.",
        "Pertama kumpulkan seluruh titik stasioner, lalu hitung nilai f di setiap titik, kemudian "
        "bandingkan nilainya untuk memilih yang terbesar dan terkecil di antara kandidat itu, "
        "misalnya x + y pada x² + y² = 25 memberi dua titik dengan nilai 7,071 dan −7,071.",
        "Contoh: pada x² + y² = 25, fungsi x + y mempunyai dua titik stasioner, yaitu "
        "(3,536; 3,536) dengan nilai 7,071 dan (−3,536; −3,536) dengan nilai −7,071, sehingga yang "
        "pertama maksimum dan yang kedua minimum. Latihan: tentukan kedua titik stasioner x·y pada "
        "x² + y² = 8 beserta jenisnya.",
        "Penggolongan lengkap dengan syarat orde kedua tidak dibuktikan dan tidak dijalankan di "
        "sini; pembaca diarahkan ke Aljabar Linier Buku 18 Bab 8 untuk matriks Hessian berkait, "
        "dan ke Bab 16 buku ini untuk gambaran ekstrem dua peubah.",
        "Subbab ini menutup Bab 15 dengan menyatakan batasnya secara tegas, sehingga bab ini "
        "berfungsi sebagai jembatan dan bukan sebagai sumber prasyarat.",
        "Memilih satu titik stasioner sebagai jawaban tanpa membandingkan nilainya dengan titik "
        "stasioner lain.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 12 syarat orde "
        "pertama dan orde kedua pada masalah berkendala persamaan.",
    ),
)
