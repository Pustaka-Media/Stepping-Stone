# -*- coding: utf-8 -*-
"""bab23_c18.py — Bab 18 Buku 23: Tinjauan dan Persiapan Teorema Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 tinjauan menuju teorema."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 rangkuman menuju teorema."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Preparing for the Integral Theorems*."

BAB = bab(
    "Tinjauan dan Persiapan Teorema Vektor",
    "Bab ini merangkum divergensi dan curl sebagai bekal teorema Green, Stokes, dan Gauss berikutnya.",
    "Tanpa pernyataan dan pembuktian teorema; ketiganya dibahas pada Buku 26 sampai Buku 28.",
    s(
        "Rangkuman dua operator",
        "Pembaca mampu membandingkan divergensi dan curl, lalu menyebutkan jenis hasil serta tafsirnya.",
        ["Divergensi skalar dan curl vektor", "Tafsir sumber dan putaran", "Contoh satu medan dengan keduanya"],
        "Divergensi dan curl bekerja pada medan vektor tetapi menghasilkan jenis berbeda. Divergensi membaca sumber, sedangkan "
        "curl membaca putaran.",
        "Pertama hitung divergensinya, lalu curl-nya, kemudian bandingkan tafsir keduanya, misalnya satu medan dengan keduanya.",
        "Contoh: F = ⟨x − y, x + y, 0⟩ berdivergensi 2 dan bercurl ⟨0, 0, 2⟩. Latihan: hitung keduanya untuk F = ⟨2x, −2y, 0⟩.",
        "Pembahasan tidak membahas medan dengan komponen tiga dimensi rumit; contoh memakai medan bidang.",
        "Subbab ini memakai Bab 2 dan Bab 6 serta menjadi dasar Subbab B.",
        "Menukar tafsir kedua operator, sehingga sumber dan putaran tertukar.",
        S1,
    ),
    s(
        "Medan yang memenuhi kedua syarat nol",
        "Pembaca mampu menemukan medan dengan divergensi dan curl nol, lalu menjelaskan artinya.",
        ["Medan seragam sebagai contoh paling sederhana", "Medan tak nol dengan kedua operator nol", "Contoh F = ⟨x, −y, 0⟩"],
        "Medan dengan divergensi dan curl nol sekaligus bersifat tak termampatkan dan irrotasional. Medan seragam memenuhi kedua "
        "syarat itu, tetapi ada pula medan tak seragam yang memenuhinya.",
        "Pertama hitung divergensinya, lalu curl-nya, kemudian periksa keduanya nol, misalnya F = ⟨y, −x, 0⟩.",
        "Contoh: F = ⟨x, −y, 0⟩ berdivergensi 0 dan bercurl nol. Latihan: periksa F = ⟨3, −1, 2⟩.",
        "Pembahasan tidak membahas medan harmonik vektor secara umum; contoh dibatasi medan sederhana.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 2.",
        "Menyimpulkan medan seragam satu-satunya yang memenuhi kedua syarat, padahal ada medan lain.",
        S2,
    ),
    s(
        "Peta teorema yang akan datang",
        "Pembaca mampu memakai peta teorema, lalu menempatkan setiap teorema pada besaran yang dihubungkannya.",
        ["Green menghubungkan garis dan luas", "Stokes menghubungkan garis dan permukaan", "Gauss menghubungkan permukaan dan volume"],
        "Peta teorema menunjukkan pasangan besaran yang dihubungkan setiap teorema. Peta itu disusun dari jenis integral yang "
        "muncul di kedua sisinya.",
        "Pertama kenali jenis integral pada kedua sisinya, lalu cocokkan dengan teoremanya, kemudian tempatkan pada buku yang "
        "sesuai, misalnya tiga teorema tersebut.",
        "Contoh: teorema Green menghubungkan integral garis tertutup dengan integral lipat dua, sedangkan teorema Gauss "
        "menghubungkan integral permukaan dengan integral lipat tiga. Latihan: tempatkan teorema Stokes pada pasangan yang tepat.",
        "Pembahasan tidak membahas syarat sah setiap teorema; syaratnya dijelaskan pada buku masing-masing.",
        "Subbab ini memakai Subbab A dan peta jembatan Buku 22 Bab 19.",
        "Menempatkan teorema Gauss pada pasangan garis dan permukaan, sehingga pasangannya tertukar.",
        S3,
    ),
    s(
        "Peran divergensi dan curl pada teorema",
        "Pembaca mampu menjelaskan peran tiap operator, lalu memilih operator yang muncul pada satu sisi teorema.",
        ["Divergensi muncul pada teorema Gauss", "Curl muncul pada teorema Stokes dan Green", "Contoh pemilihan operator"],
        "Divergensi muncul sebagai integran volume pada teorema Gauss, sedangkan curl muncul sebagai integran permukaan pada "
        "teorema Stokes dan Green. Pemilihan operator mengikuti sisi teorema yang dihitung.",
        "Pertama tentukan teoremanya, lalu tentukan sisi yang memuat operator, kemudian pilih operatornya, misalnya tiga teorema "
        "tersebut.",
        "Contoh: pada teorema Gauss sisi volume memuat divergensi, sedangkan pada teorema Stokes sisi permukaan memuat curl. "
        "Latihan: tentukan operator pada teorema Green bentuk sirkulasi.",
        "Pembahasan tidak membahas bentuk vektor teorema Green secara rinci; bentuknya ada pada Buku 26.",
        "Subbab ini memakai Subbab A sampai C dan Subbab C Bab 10.",
        "Memakai divergensi pada sisi permukaan teorema Stokes, sehingga integrannya salah.",
        S1,
    ),
    s(
        "Kasus batas: medan yang tidak memenuhi syarat teorema",
        "Pembaca mampu mengenali medan yang tidak memenuhi syarat, lalu menyebutkan akibatnya.",
        ["Komponen yang tidak halus", "Daerah asal berlubang", "Contoh medan kebalikan jarak"],
        "Teorema vektor menuntut komponen yang halus dan daerah yang sesuai. Medan dengan singularitas atau daerah berlubang tidak "
        "selalu memenuhi syarat sehingga hasilnya dapat menyimpang.",
        "Pertama periksa kehalusan komponennya, lalu periksa daerah asalnya, kemudian tentukan berlakunya teorema, misalnya medan "
        "kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² halus di luar titik asal tetapi daerahnya berlubang sehingga perlu penanganan khusus. "
        "Latihan: periksa syarat medan ⟨1/x, 0, 0⟩.",
        "Pembahasan tidak membahas penanganan lubang dengan lintasan bantu; bentuk itu ada pada Buku 26 Bab 6.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian persiapan teorema.",
        "Menerapkan teorema pada medan bersingularitas tanpa memeriksa syaratnya.",
        S2,
    ),
)
