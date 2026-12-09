# -*- coding: utf-8 -*-
"""bab12_c01.py — Bab 1 Buku 12: Pengantar Integral Tak Wajar dan Klasifikasi Kasus."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pengantar Integral Tak Wajar dan Klasifikasi Kasus",
    "Bab ini membuka wilayah integral yang selangnya tidak berhingga atau integrannya meledak. Dua keadaan itu "
    "menuntut penulisan limit, dan penulisan limit menjadi syarat sah seluruh bab berikutnya.",
    s(
        "Dua jenis kejanggalan pada integral",
        "Pembaca mampu membedakan kejanggalan pada batas integrasi dari kejanggalan pada integran, lalu menggolongkan "
        "sebuah integral ke jenis yang tepat.",
        [
            "Selang tak berhingga sebagai sumber kejanggalan pertama",
            "Integran meledak sebagai sumber kejanggalan kedua",
            "Penggabungan kedua jenis pada satu integral",
        ],
        "Integral disebut tak wajar bila selangnya tak berhingga atau integrannya tidak terbatas di dalam selang. "
        "Kedua keadaan itu memerlukan penanganan limit, bukan penilaian langsung antiturunan.",
        "Pertama periksa panjang selangnya, lalu periksa perilaku integrannya, kemudian golongkan integralnya, misalnya "
        "∫₁^∞ dx/x dan ∫₀¹ dx/x.",
        "Contoh: ∫₁^∞ dx/x tergolong jenis pertama, sedangkan ∫₀¹ dx/x tergolong jenis kedua. Latihan: golongkan "
        "∫₀^∞ dx/(1 + x²).",
        "Pembahasan tidak membahas integral lipat tak wajar; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Buku 10 Bab 6 dan menjadi dasar seluruh buku.",
        "Menggolongkan integral hanya dari bentuk penulisannya tanpa memeriksa perilaku integran di dalam selang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 dua jenis integral tak "
        "wajar.",
    ),
    s(
        "Penulisan limit sebagai syarat sah",
        "Pembaca mampu menuliskan integral tak wajar sebagai limit, lalu menjelaskan mengapa penulisan itu tidak boleh "
        "dilewati.",
        [
            "Limit pada batas tak berhingga",
            "Limit pada titik kejanggalan",
            "Kedudukan limit terhadap antiturunan",
        ],
        "Integral tak wajar didefinisikan melalui limit, dan nilai integralnya adalah nilai limit itu bila ada. "
        "Penulisan limit menjaga keabsahan penilaian antiturunan yang dipakai.",
        "Pertama tuliskan integralnya sebagai limit, lalu cari antiturunannya, kemudian nilai limitnya, misalnya "
        "∫₁^∞ dx/x².",
        "Contoh: ∫₁^∞ dx/x² ditulis sebagai limit ∫₁^R dx/x² dengan R menuju tak hingga. Latihan: tuliskan "
        "∫₀¹ dx/√x sebagai limit.",
        "Pembahasan tidak membahas penulisan limit untuk kedua ujung sekaligus; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A dan Buku 10 Bab 3 Subbab C.",
        "Menilai antiturunan langsung pada batas tak berhingga seolah-olah tak berhingga adalah bilangan biasa.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 penulisan limit.",
    ),
    s(
        "Tiga kemungkinan hasil: konvergen, divergen, dan tak tentu",
        "Pembaca mampu menyimpulkan status integral dari nilai limitnya, lalu membedakan divergen menuju tak hingga dari "
        "divergen karena berayun.",
        [
            "Konvergen bila limit berhingga",
            "Divergen menuju tak hingga",
            "Divergen karena limit tidak ada",
        ],
        "Status integral tak wajar dibaca dari limit yang mendefinisikannya. Limit berhingga memberi konvergen, sedangkan "
        "limit tak berhingga atau tidak ada memberi divergen.",
        "Pertama hitung limitnya, lalu periksa keberhinggaannya, kemudian simpulkan statusnya, misalnya "
        "∫₁^∞ dx/x.",
        "Contoh: ∫₁^∞ dx/x divergen karena limit logaritmanya menuju tak hingga, sedangkan ∫₁^∞ dx/x² konvergen ke 1. "
        "Latihan: tentukan status ∫₀^∞ sin x dx.",
        "Pembahasan tidak membahas integral yang nilainya bergantung pada cara pengambilan limit; bentuk itu di luar "
        "cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 3.",
        "Menyimpulkan divergen hanya karena antiturunannya memuat tak hingga, tanpa memeriksa limitnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 status kekonvergenan.",
    ),
    s(
        "Mengapa antiturunan yang ada tidak menjamin konvergensi",
        "Pembaca mampu menunjukkan kasus antiturunan yang tersedia tetapi integralnya divergen, lalu menjelaskan "
        "sebabnya.",
        [
            "Antiturunan tersedia pada kedua contoh",
            "Peran perilaku di ujung selang",
            "Contoh ∫₁^∞ dx/x dan ∫₁^∞ dx/x²",
        ],
        "Ketersediaan antiturunan tidak menentukan kekonvergenan. Yang menentukan adalah perilaku antiturunan itu ketika "
        "batasnya didekati, dan perilaku tersebut dibaca melalui limit.",
        "Pertama cari antiturunannya, lalu periksa perilakunya di ujung, kemudian simpulkan, misalnya dx/x dan "
        "dx/x².",
        "Contoh: ∫₁^∞ dx/x divergen walaupun antiturunannya sederhana, sedangkan ∫₁^∞ dx/x² konvergen. Latihan: "
        "bandingkan ∫₂^∞ dx/x dan ∫₂^∞ dx/x³.",
        "Pembahasan tidak membahas klasifikasi melalui orde pertumbuhan secara formal; klasifikasi itu menjadi bahan "
        "Bab 4.",
        "Subbab ini memakai Subbab C dan menjadi peringatan bagi seluruh buku.",
        "Menganggap integral konvergen karena antiturunannya dapat ditulis dengan fungsi dasar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 antiturunan dan kekonvergenan.",
    ),
    s(
        "Satu integral dengan dua kejanggalan sekaligus",
        "Pembaca mampu memecah integral yang memuat kejanggalan batas dan kejanggalan integran, lalu memastikan setiap "
        "bagiannya konvergen.",
        [
            "Contoh ∫₀^∞ dx/x² yang meledak di nol",
            "Pemecahan di satu titik aman",
            "Kewajiban memeriksa kedua bagian",
        ],
        "Sebagian integral memuat kedua jenis kejanggalan sekaligus. Integral semacam itu dipecah di satu titik aman, "
        "dan setiap bagian dinilai sebagai integral tak wajar tersendiri.",
        "Pertama pecah integralnya di titik aman, lalu golongkan setiap bagian, kemudian nilai keduanya, misalnya dx/x² "
        "pada (0, ∞).",
        "Contoh: ∫₀^∞ dx/x² divergen karena bagian di dekat nol sudah divergen. Latihan: pecah ∫₀^∞ dx/x^{1,5} di titik "
        "x = 1.",
        "Pembahasan tidak membahas pemecahan di lebih dari satu titik; prinsipnya sama dan diulang.",
        "Subbab ini memakai Subbab A dan B serta Bab 3 Subbab A.",
        "Menilai integral campuran sebagai satu kesatuan, sehingga bagian yang divergen tidak terlihat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 kejanggalan ganda.",
    ),
    s(
        "Kedudukan buku ini terhadap deret dan landasan formal",
        "Pembaca mampu menempatkan isi buku ini di antara deret dan landasan formal, lalu menyebutkan batas cakupannya.",
        [
            "Deret dan uji konvergensinya bukan cakupan buku ini",
            "Landasan formal melalui integral Riemann tak wajar bukan cakupan buku ini",
            "Cakupan: penilaian dan uji praktis",
        ],
        "Buku ini menilai integral tak wajar dan menguji kekonvergenannya secara praktis. Deret beserta ujinya dibahas "
        "pada Buku 30, sedangkan landasan formalnya pada Buku 39.",
        "Pertama kenali batas cakupannya, lalu pilih alat yang tersedia, kemudian lanjutkan ke bab berikutnya, misalnya "
        "uji perbandingan.",
        "Contoh: uji perbandingan pada Bab 5 cukup untuk keperluan buku ini, sedangkan bukti formalnya ada pada Buku 39. "
        "Latihan: sebutkan dua topik yang tidak dibahas di buku ini.",
        "Pembahasan tidak membahas kaitan formal antara integral tak wajar dan deret; kaitan itu menjadi bahan Buku 30.",
        "Subbab ini menutup Bab 1 dan menetapkan batas cakupan buku.",
        "Mencari bukti formal di dalam buku ini, sehingga waktu terpakai pada bagian yang memang disediakan buku lain.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 batas cakupan integral tak wajar.",
    ),
)
