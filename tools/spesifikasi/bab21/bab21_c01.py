# -*- coding: utf-8 -*-
"""bab21_c01.py — Bab 1 Buku 21: Tinjauan Kurva Parametrik dan Orientasi Kurva."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.1 dan §16.2 kurva parametrik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §3.1 kurva parametrik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Parametric Curves*, bagian parameterisasi."

BAB = bab(
    "Tinjauan Kurva Parametrik dan Orientasi Kurva",
    "Bab ini mengulang penulisan kurva parametrik dan arah tempuh sebagai dasar integral garis.",
    "Tanpa integral garis; penilaiannya dibahas pada Bab 2 dan Bab 3.",
    s(
        "Menuliskan kurva dengan satu parameter",
        "Pembaca mampu menuliskan kurva dengan satu parameter, lalu menyebutkan daerah asal parameternya.",
        [
            "Bentuk r(t) = (x(t), y(t)) atau (x(t), y(t), z(t))",
            "Daerah asal parameter beserta batasnya",
            "Contoh garis dari (0, 0) ke (2, 1)",
        ],
        "Kurva parametrik ditulis sebagai pasangan atau tripel fungsi satu parameter. Daerah asal parameternya menentukan "
        "potongan kurva yang dipakai.",
        "Pertama tentukan fungsi tiap koordinatnya, lalu tentukan batas parameternya, kemudian tuliskan kurvanya, misalnya "
        "garis dari (0, 0) ke (2, 1).",
        "Contoh: garis dari (0, 0) ke (2, 1) dapat ditulis r(t) = (2t, t) dengan 0 ≤ t ≤ 1. Latihan: tuliskan garis dari (1, 1) "
        "ke (3, 5).",
        "Pembahasan tidak membahas parameterisasi yang tidak satu-satu; bentuk seperti itu hanya disebut sebagai catatan.",
        "Subbab ini memakai fungsi vektor Buku 15 Bab 3 dan garis lurus Buku 01 Bab 9.",
        "Menuliskan kurva tanpa batas parameter, sehingga potongan kurvanya tidak jelas.",
        S1,
    ),
    s(
        "Orientasi dan arah tempuh",
        "Pembaca mampu menentukan orientasi kurva, lalu menjelaskan pengaruh arah parameter terhadapnya.",
        [
            "Arah tempuh mengikuti pertambahan parameter",
            "Kurva yang sama dengan parameter terbalik",
            "Contoh lingkaran satuan berlawanan arah jarum jam",
        ],
        "Orientasi kurva adalah arah tempuhnya ketika parameter bertambah. Membalik parameter menghasilkan kurva yang sama "
        "dengan orientasi berlawanan.",
        "Pertama periksa arah pertambahan parameternya, lalu tentukan arah tempuhnya, kemudian bandingkan dengan parameter "
        "terbalik, misalnya lingkaran satuan.",
        "Contoh: r(t) = (cos t, sin t) pada 0 ≤ t ≤ 2π menempuh lingkaran berlawanan arah jarum jam. Latihan: tentukan "
        "orientasi r(t) = (cos t, −sin t).",
        "Pembahasan tidak membahas kurva yang menempuh dirinya sendiri; bentuk itu dipecah pada latihan.",
        "Subbab ini memakai Subbab A dan sudut putar Buku 02 Bab 6.",
        "Menganggap orientasi tidak berpengaruh, padahal sebagian integral garis bergantung arah.",
        S2,
    ),
    s(
        "Kurva halus dan titik singular",
        "Pembaca mampu memeriksa kehalusan kurva, lalu menemukan titik tempat turunannya nol.",
        [
            "Turunan parameter yang tidak nol",
            "Titik singular dengan turunan nol",
            "Contoh r(t) = (t², t³) di t = 0",
        ],
        "Kurva halus memiliki turunan parameter yang tidak pernah nol. Titik dengan turunan nol disebut titik singular dan "
        "dikecualikan pada perhitungan panjang maupun integral garis.",
        "Pertama hitung turunan parameternya, lalu cari titik yang membuatnya nol, kemudian tentukan bagian kurva yang halus, "
        "misalnya r(t) = (t², t³).",
        "Contoh: kurva r(t) = (t², t³) memiliki turunan (2t, 3t²) yang nol di t = 0 sehingga titik asalnya singular. Latihan: "
        "periksa kehalusan r(t) = (t, t²) pada −1 ≤ t ≤ 1.",
        "Pembahasan tidak membahas penanganan titik singular secara formal; titik itu hanya dikecualikan.",
        "Subbab ini memakai turunan fungsi vektor Buku 16 Bab 2 dan Subbab A.",
        "Menganggap semua kurva halus, sehingga titik singularnya terlewat.",
        S3,
    ),
    s(
        "Panjang busur sebagai dasar integral garis",
        "Pembaca mampu menghitung panjang busur, lalu menjelaskan hubungannya dengan unsur ds.",
        [
            "Rumus panjang busur dengan ‖r′(t)‖",
            "Unsur ds sebagai ‖r′(t)‖ dt",
            "Contoh panjang kurva r(t) = (t, t²) pada 0 ≤ t ≤ 1",
        ],
        "Panjang busur dihitung dengan mengintegralkan panjang vektor turunannya. Unsur ds pada integral garis berasal dari "
        "besaran yang sama.",
        "Pertama hitung turunan parameternya, lalu hitung panjangnya, kemudian integralkan pada batas parameternya, misalnya "
        "r(t) = (t, t²).",
        "Contoh: kurva r(t) = (t, t²) pada 0 ≤ t ≤ 1 memiliki panjang ≈ 1,479. Latihan: hitung panjang r(t) = (2t, 3t) pada "
        "0 ≤ t ≤ 1.",
        "Pembahasan tidak membahas integral yang tidak memiliki antiturunan dasar; panjang seperti itu dihitung secara numerik.",
        "Subbab ini memakai panjang busur Buku 13 Bab 5 dan Subbab C.",
        "Menghitung panjang dengan selisih titik ujung saja, sehingga hasilnya berupa jarak lurus.",
        S1,
    ),
    s(
        "Parameterisasi ulang tanpa mengubah kurva",
        "Pembaca mampu melakukan parameterisasi ulang, lalu memastikan kurvanya tetap sama.",
        [
            "Penggantian parameter yang naik monoton",
            "Pengaruh pada orientasi dan panjang",
            "Contoh t = 2u pada r(t) = (t, t²)",
        ],
        "Parameterisasi ulang memakai fungsi naik monoton sehingga kurvanya tidak berubah. Panjangnya tetap, tetapi bentuk "
        "turunannya berubah.",
        "Pertama pilih penggantian parameternya, lalu hitung turunan barunya, kemudian periksa panjangnya, misalnya t = 2u pada "
        "r(t) = (t, t²).",
        "Contoh: penggantian t = 2u pada r(t) = (t, t²) memberi r(u) = (2u, 4u²) dengan panjang yang tetap. Latihan: "
        "parameterisasi ulang kurva yang sama dengan t = u + 1.",
        "Pembahasan tidak membahas penggantian yang tidak monoton; bentuk itu membalik orientasi kurva.",
        "Subbab ini memakai Subbab A dan D serta substitusi Buku 11 Bab 2.",
        "Memakai penggantian yang menurun, sehingga orientasi kurvanya terbalik tanpa disadari.",
        S2,
    ),
    s(
        "Kasus batas: kurva tertutup dan titik awal",
        "Pembaca mampu mengenali kurva tertutup, lalu menentukan titik awalnya.",
        [
            "Titik awal dan akhir yang berimpit",
            "Pengaruh pemilihan titik awal pada penulisan",
            "Contoh lingkaran mulai dari (1, 0)",
        ],
        "Kurva tertutup memiliki titik awal dan akhir yang berimpit. Pemilihan titik awal mengubah penulisan parameternya, "
        "tetapi tidak mengubah bentuk kurvanya.",
        "Pertama periksa titik awal dan akhirnya, lalu pilih titik awal yang diinginkan, kemudian tuliskan parameternya, "
        "misalnya lingkaran mulai dari (1, 0).",
        "Contoh: lingkaran satuan mulai dari (1, 0) ditulis r(t) = (cos t, sin t) dengan 0 ≤ t ≤ 2π. Latihan: tuliskan "
        "lingkaran itu mulai dari (0, 1).",
        "Pembahasan tidak membahas kurva tertutup dengan banyak lintasan; bentuk itu dihitung per lintasan.",
        "Subbab ini memakai Subbab B dan menutup tinjauan kurva parametrik.",
        "Menganggap titik awal mengubah bentuk kurva, padahal hanya penulisannya yang berubah.",
        S3,
    ),
)
