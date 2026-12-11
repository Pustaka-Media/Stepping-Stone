# -*- coding: utf-8 -*-
"""bab07_c10.py — Bab 10 Buku 07: Turunan Invers Trigonometri Dasar."""

from _umum import bab, s

BAB = bab(
    "Turunan Invers Trigonometri Dasar",
    "Bab ini mengembangkan turunan arcsin, arccos, dan arctan dari rumus invers umum beserta bentuk "
    "penyederhanaannya. Turunan di sini dibangun dari rumus invers yang sudah dibuktikan pada Bab 9, "
    "bukan dari pengantar Buku 04, sehingga batas perkenalan tetap berada di sana.",
    s(
        "Turunan arcsin dan arccos",
        "Pembaca mampu menurunkan arcsin dan arccos melalui rumus invers umum, lalu menjelaskan mengapa "
        "kedua hasilnya hanya berbeda tanda.",
        [
            "Hasil turunan arcsin sebesar 1/√(1 − x²)",
            "Hasil turunan arccos sebesar −1/√(1 − x²)",
            "Contoh penurunan arcsin melalui rumus 1/f′(g(x))",
        ],
        "Turunan arcsin x adalah 1/√(1 − x²) untuk |x| < 1, sedangkan turunan arccos x adalah −1/√(1 − x²). "
        "Keduanya berlaku hanya di dalam selang terbuka karena di x = ±1 garis singgungnya tegak.",
        "Pertama tulis f(x) = sin x dan g = arcsin beserta hubungan cos(g(x)) = √(1 − x²), lalu pakai rumus "
        "1/f′(g(x)), kemudian sederhanakan, misalnya 1/cos(arcsin x) = 1/√(1 − x²).",
        "Contoh: turunan arcsin x di x = 0,5 bernilai 1/√(1 − 0,25) = 1,1547, dan turunan arccos x di titik "
        "yang sama bernilai −1,1547. Latihan: turunkan arcsin(3x) dengan aturan rantai.",
        "Pembahasan tidak mengulang pengenalan invers trigonometri yang sudah ada pada Buku 04 Bab 10; di "
        "sini rumusnya diturunkan dari rumus invers umum dan diberi bentuk bakunya.",
        "Subbab ini memakai rumus invers Bab 9 Subbab B dan menjadi dasar Subbab B sampai E.",
        "Melupakan bahwa hasilnya hanya berlaku untuk |x| < 1, sehingga nilai di x = 1 dihitung seolah-olah "
        "terdefinisi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 turunan "
        "arcsin dan arccos.",
    ),
    s(
        "Turunan arctan dan bentuk bakunya",
        "Pembaca mampu menurunkan arctan melalui rumus invers umum, lalu menjelaskan mengapa hasilnya "
        "terdefinisi di seluruh garis bilangan.",
        [
            "Hasil turunan arctan sebesar 1/(1 + x²)",
            "Sebab hasilnya terdefinisi di semua x: 1 + tan² sudut = sec² sudut yang tak pernah nol",
            "Contoh turunan arctan(2x) dengan aturan rantai",
        ],
        "Turunan arctan x adalah 1/(1 + x²). Bentuk ini terdefinisi untuk setiap x karena penyebutnya selalu "
        "positif, berbeda dari arcsin dan arccos yang terbatas pada selang tertentu.",
        "Pertama tulis f(x) = tan x dan g = arctan, lalu pakai hubungan 1 + tan²(g(x)) = 1 + x², kemudian "
        "pakai rumus invers umum, misalnya hasilnya 1/(1 + x²).",
        "Contoh: turunan arctan x di x = 1 bernilai 0,5, dan turunan arctan(2x) bernilai 2/(1 + 4x²). "
        "Latihan: turunkan arctan(x/3).",
        "Pembahasan ini memakai bentuk baku sebagai hasil akhir; penyederhanaan lain melalui identitas "
        "trigonometri tidak dituntut.",
        "Subbab ini memakai hasil Subbab A sebagai pembanding dan menjadi bahan Subbab C.",
        "Menuliskan turunan arctan sebagai 1/(1 + x)² yang mengacaukan letak kuadrat.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 turunan arctan.",
    ),
    s(
        "Penerapan aturan rantai pada invers trigonometri",
        "Pembaca mampu menurunkan bentuk seperti arcsin(u(x)) dan arctan(u(x)) dengan menyertakan turunan "
        "fungsi dalamnya.",
        [
            "Bentuk umum turunan arcsin(u) sebesar u′/√(1 − u²)",
            "Bentuk umum turunan arctan(u) sebesar u′/(1 + u²)",
            "Contoh arcsin(x²) dan arctan(e^x)",
        ],
        "Bentuk umum turunan invers trigonometri adalah hasil kali turunan fungsi dalam dengan turunan bentuk "
        "dasarnya. Fungsi dalam boleh berupa polinomial, eksponensial, atau fungsi lain yang terturunkan.",
        "Pertama tandai fungsi dalam u(x), lalu hitung u′, kemudian kalikan dengan turunan bentuk dasarnya, "
        "misalnya arcsin(x²) menjadi 2x/√(1 − x⁴).",
        "Contoh: turunan arcsin(x²) adalah 2x/√(1 − x⁴) untuk |x| < 1, dan turunan arctan(e^x) adalah "
        "e^x/(1 + e^{2x}). Latihan: turunkan arccos(1 − x²).",
        "Pembahasan berbatas pada satu lapis komposisi; komposisi berlapis dengan invers di tengah dibahas "
        "pada Bab 12.",
        "Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi bahan Subbab D.",
        "Menurunkan fungsi dalam tetapi lupa membagi dengan akar, sehingga hasilnya tidak lagi berupa "
        "turunan invers trigonometri.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 komposisi dengan invers "
        "trigonometri.",
    ),
    s(
        "Pemeriksaan hasil melalui nilai di titik tertentu",
        "Pembaca mampu memeriksa turunan invers trigonometri dengan menghitung nilainya di satu atau dua "
        "titik dan membandingkannya dengan kemiringan yang terbaca pada grafik.",
        [
            "Pemeriksaan melalui nilai numerik di titik yang mudah dihitung",
            "Perbandingan dengan kemiringan grafik pada titik yang sama",
            "Contoh pemeriksaan turunan arcsin di x = 0 dan arctan di x = 1",
        ],
        "Pemeriksaan titik adalah cara memastikan hasil turunan dengan menghitung nilainya di titik yang "
        "mudah dan membandingkannya dengan kemiringan yang tampak pada grafik fungsi inversnya.",
        "Pertama pilih titik yang nilainya mudah, lalu hitung turunan menurut rumus, kemudian bandingkan "
        "dengan kemiringan grafik, misalnya turunan arcsin di x = 0 bernilai 1 dan grafiknya memang "
        "berkemiringan 1 di sana.",
        "Contoh: turunan arctan di x = 1 bernilai 0,5 dan grafik arctan di titik itu memang lebih landai "
        "daripada garis y = x. Latihan: periksa turunan arccos di x = 0 dengan cara yang sama.",
        "Pemeriksaan ini hanya memakai satu atau dua titik; jaminan berlaku di seluruh selang berasal dari "
        "penurunan pada Subbab A sampai C.",
        "Subbab ini menutup pemeriksaan Bab 10 dan menjadi kebiasaan yang dipakai pada Bab 21.",
        "Menyimpulkan rumus salah karena satu titik uji tidak cocok, padahal kesalahannya hanya pada "
        "pembulatan nilainya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 pemeriksaan "
        "turunan invers trigonometri.",
    ),
    s(
        "Kasus batas: turunan di titik ujung selang",
        "Pembaca mampu menunjukkan bahwa turunan arcsin dan arccos tidak terdefinisi di x = ±1, lalu "
        "menjelaskan hubungannya dengan garis singgung tegak pada grafiknya.",
        [
            "Penyebut √(1 − x²) yang menjadi nol di x = ±1",
            "Garis singgung tegak pada grafik arcsin di titik ujung",
            "Perbandingan dengan arctan yang turunannya terdefinisi di semua x",
        ],
        "Turunan invers trigonometri tidak terdefinisi di titik ujung selangnya karena penyebutnya menjadi "
        "nol. Secara geometri grafiknya bergaris singgung tegak di titik itu.",
        "Pertama periksa titik yang membuat penyebut nol, lalu periksa apakah titik itu termasuk daerah hasil "
        "yang dibahas, kemudian simpulkan sifatnya, misalnya arcsin tidak terturunkan di x = ±1.",
        "Contoh: grafik arcsin mendekati tegak ketika x mendekati 1, sedangkan grafik arctan tetap landai di "
        "mana pun. Latihan: tentukan titik tempat turunan arccos tidak terdefinisi dan jelaskan gambarnya.",
        "Pembahasan berhenti pada penetapan keadaan itu; perilaku asimtot dan titik ujung fungsi invers "
        "dibahas pada Bab 19.",
        "Subbab ini menutup Bab 10 dan menyiapkan Bab 11.",
        "Menyimpulkan arcsin tidak terdefinisi di x = 1, padahal nilainya ada, hanya turunannya yang tidak "
        "ada di sana.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 titik ujung pada turunan invers "
        "trigonometri.",
    ),
)
