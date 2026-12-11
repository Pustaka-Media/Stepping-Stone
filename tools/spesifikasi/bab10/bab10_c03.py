# -*- coding: utf-8 -*-
"""bab10_c03.py — Bab 3 Buku 10: Definisi Integral Tentu melalui Batas Jumlah."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Definisi Integral Tentu melalui Batas Jumlah",
    "Bab ini menetapkan integral tentu sebagai batas jumlah Riemann ketika banyak potongan menuju tak hingga. "
    "Definisi itu menjadi rujukan seluruh perhitungan pada bab berikutnya.",
    s(
        "Definisi batas jumlah dan notasi integral tentu",
        "Pembaca mampu menuliskan integral tentu sebagai batas jumlah Riemann, lalu membaca setiap bagian "
        "lambangnya.",
        [
            "Batas n menuju tak hingga atas jumlah Riemann",
            "Batas bawah a, batas atas b, dan integran f(x) dx",
            "Contoh penulisan batas untuk y = x² pada [0, 1]",
        ],
        "Integral tentu dari a sampai b adalah batas jumlah Riemann ketika banyak potongan menuju tak hingga. "
        "Lambangnya memuat batas bawah, batas atas, integran, dan diferensial yang menandai peubah integrasinya.",
        "Pertama tetapkan selang dan integran, lalu tuliskan jumlah Riemannnya, kemudian ambil batasnya, misalnya "
        "x² pada [0, 1] memberi batas 1/3.",
        "Contoh: batas jumlah Riemann x² pada [0, 1] adalah 1/3, dan nilai itu ditulis ∫₀¹ x² dx = 1/3. Latihan: "
        "tuliskan integral tentu x³ pada [0, 2] dalam notasi itu.",
        "Pembahasan tidak membahas syarat keterintegralan secara formal; syarat itu disebutkan pada Subbab D.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi definisi pokok seluruh buku.",
        "Menuliskan batas jumlah tanpa menyebut batas bawah dan batas atas, sehingga integralnya tidak tertentu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 definisi integral "
        "tentu.",
    ),
    s(
        "Jumlah Riemann sebagai hampiran dan batas sebagai nilai",
        "Pembaca mampu membedakan jumlah Riemann berhingga dari integral tentu, lalu menunjukkan hubungan "
        "keduanya.",
        [
            "Jumlah berhingga bergantung pada n dan titik sampel",
            "Batasnya tidak lagi bergantung pada pilihan titik sampel",
            "Contoh jumlah kiri yang menuju 1/3",
        ],
        "Jumlah Riemann dengan n berhingga masih bergantung pada pilihan titik sampel. Batasnya tidak lagi bergantung "
        "pada pilihan itu, selama fungsinya terintegralkan.",
        "Pertama hitung jumlah untuk beberapa n, lalu amati arah nilainya, kemudian bandingkan dengan batasnya, "
        "misalnya jumlah kiri x² menuju 1/3.",
        "Contoh: jumlah kiri x² pada [0, 1] bernilai 0,21875; 0,2734; 0,3027 untuk n = 4, 8, 16 dan menuju 1/3. "
        "Latihan: hitung jumlah kiri untuk n = 32 dan bandingkan.",
        "Pembahasan tidak membuktikan ketidakbergantungan pada titik sampel; hal itu dinyatakan sebagai sifat.",
        "Subbab ini memakai Subbab A dan menjadi dasar sifat pada Bab 4.",
        "Menganggap satu jumlah Riemann berhingga sudah sama dengan integral tentu, sehingga nilai n diabaikan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.2 batas jumlah.",
    ),
    s(
        "Fungsi yang terintegralkan dan yang tidak",
        "Pembaca mampu menyebutkan ciri fungsi yang terintegralkan pada selang tertutup, lalu memberi contoh yang "
        "gagal.",
        [
            "Kekontinuan sebagai syarat cukup",
            "Fungsi terbatas dengan banyak loncatan terhingga",
            "Contoh fungsi dengan loncatan dan fungsi tak terbatas",
        ],
        "Fungsi kontinu pada selang tertutup selalu terintegralkan. Fungsi terbatas dengan banyak loncatan terhingga "
        "juga terintegralkan, sedangkan fungsi tak terbatas tidak termasuk cakupan definisi ini.",
        "Pertama periksa kekontinuan atau banyaknya loncatan, lalu periksa keterbatasan, kemudian simpulkan, misalnya "
        "fungsi tangga tetap terintegralkan.",
        "Contoh: fungsi tangga bernilai 0 lalu 1 pada [0, 1] terintegralkan dengan nilai 1, sedangkan 1/x tidak "
        "terbatas di 0. Latihan: tentukan keterintegralan fungsi bernilai 2 kecuali di satu titik.",
        "Pembahasan tidak membahas integral fungsi tak terbatas; bentuk itu menjadi bahan Buku 12.",
        "Subbab ini memakai Subbab A dan menjadi batas kejujuran definisi.",
        "Menganggap setiap fungsi terintegralkan, sehingga fungsi tak terbatas dipaksa masuk ke definisi.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.2 keterintegralan.",
    ),
    s(
        "Nilai integral tentu sebagai bilangan bertanda",
        "Pembaca mampu menjelaskan mengapa integral tentu dapat bernilai negatif, lalu menafsirkan tandanya.",
        [
            "Luas di bawah sumbu x dihitung negatif",
            "Tafsiran bertanda, bukan luas geometri",
            "Contoh ∫₀^{2π} sin x dx",
        ],
        "Integral tentu menjumlahkan tinggi fungsi yang bertanda, sehingga bagian di bawah sumbu x mengurangi hasil. "
        "Nilainya karena itu bukan luas geometri, melainkan luas bertanda.",
        "Pertama tentukan bagian yang berada di bawah sumbu x, lalu jumlahkan dengan tandanya, kemudian tafsirkan "
        "hasilnya, misalnya sin x pada satu periode.",
        "Contoh: ∫₀^{2π} sin x dx = 0 karena bagian positif dan negatif sama besar. Latihan: tentukan ∫₀^π sin x dx "
        "dan bandingkan.",
        "Pembahasan tidak membahas luas geometri; cara menghitungnya menjadi bahan Buku 13 Bab 1.",
        "Subbab ini memakai Subbab A dan menjadi bekal tafsiran Bab 4 dan Bab 9.",
        "Menganggap integral tentu selalu positif karena dianggap luas, sehingga tanda hasilnya diabaikan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.3 luas bertanda.",
    ),
    s(
        "Kasus batas: integral dengan batas terbalik dan batas sama",
        "Pembaca mampu menurunkan nilai integral untuk batas terbalik dan batas sama dari definisi jumlah, lalu "
        "memakainya sebagai sifat.",
        [
            "Batas sama menghasilkan nol",
            "Batas terbalik mengubah tanda",
            "Contoh ∫₀¹ x dx dan ∫₁⁰ x dx",
        ],
        "Bila kedua batas sama, lebar selangnya nol sehingga jumlahnya nol. Bila batasnya ditukar, lebar potongan "
        "menjadi negatif sehingga tandanya berubah.",
        "Pertama periksa kedua batasnya, lalu tentukan tandanya, kemudian hitung nilainya, misalnya ∫₁⁰ x dx = −½.",
        "Contoh: ∫₀¹ x dx = ½, sedangkan ∫₁⁰ x dx = −½ dan ∫₁¹ x dx = 0. Latihan: tentukan ∫₂² x³ dx tanpa "
        "menghitung.",
        "Pembahasan tidak membahas pembuktian formal kedua sifat itu; keduanya diturunkan dari definisi jumlah.",
        "Subbab ini menutup Bab 3 dan menjadi sifat pertama pada Bab 4.",
        "Membuang tanda negatif pada integral berbatas terbalik karena dianggap luas, sehingga hasilnya salah tanda.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 sifat batas "
        "terbalik.",
    ),
)
