# -*- coding: utf-8 -*-
"""bab19_c23.py — Bab 23 Buku 19: Latihan Aplikasi Lintas Topik dan Verifikasi Akhir."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 sampai §15.9 latihan akhir."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sampai §5.7 latihan penutup."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1* sampai *I.3*, latihan penutup."

BAB = bab(
    "Latihan Aplikasi Lintas Topik dan Verifikasi Akhir",
    "Bab ini menutup buku dengan latihan lintas topik beserta pemeriksaan hasil terhadap estimasi kasar.",
    "Tanpa koordinat kutub, silinder, dan bola; latihan penutup memakai koordinat kartesius dengan perubahan peubah umum.",
    s(
        "Latihan gabungan luas, volume, dan massa",
        "Pembaca mampu menyelesaikan latihan gabungan tiga besaran, lalu memeriksa konsistensi hasilnya.",
        [
            "Satu domain dengan tiga besaran",
            "Pemeriksaan silang antarbesaran",
            "Contoh persegi satuan berkepadatan 1 + x y",
        ],
        "Latihan gabungan menuntut luas, volume, dan massa dari satu domain. Ketiga hasilnya diperiksa silang agar saling "
        "konsisten.",
        "Pertama hitung luasnya, lalu hitung volumenya, kemudian hitung massanya, misalnya persegi satuan berkepadatan 1 + x y.",
        "Contoh: persegi satuan berluas 1 dengan kepadatan 1 + x y bermassa 5/4 dan volumenya di bawah z = 1 sama dengan 1. "
        "Latihan: hitung massa kepadatan 2 + x y pada persegi yang sama.",
        "Pembahasan tidak membahas domain tiga dimensi dengan kepadatan dan volume sekaligus; latihan dibatasi pada dua "
        "tingkat.",
        "Subbab ini memakai Bab 7, Bab 9, dan Bab 11.",
        "Membandingkan massa dengan volume padahal satuannya berbeda, sehingga pemeriksaan silangnya tidak bermakna.",
        S1,
    ),
    s(
        "Latihan perubahan peubah",
        "Pembaca mampu menyelesaikan latihan perubahan peubah, lalu memeriksa hasilnya dengan luas domain asal.",
        [
            "Pemilihan penggantian yang meluruskan batas",
            "Jacobian sebagai faktor luas",
            "Contoh u = x + y, v = x − y pada persegi satuan",
        ],
        "Latihan perubahan peubah menuntut pemilihan penggantian yang membuat batas menjadi datar. Hasilnya diperiksa dengan "
        "membandingkan luas domain asal dan luas bayangannya.",
        "Pertama pilih penggantiannya, lalu hitung Jacobiannya, kemudian periksa hasilnya, misalnya u = x + y dan v = x − y "
        "pada persegi satuan.",
        "Contoh: penggantian u = x + y dan v = x − y memiliki Jacobian −2 sehingga luasnya dihitung dengan faktor 2. Latihan: "
        "hitung Jacobian penggantian u = 2x, v = 3y.",
        "Pembahasan tidak membahas penggantian dengan Jacobian nol; bentuk itu dikecualikan pada Bab 8.",
        "Subbab ini memakai perubahan peubah Bab 8.",
        "Mengganti peubah tanpa menyesuaikan batasnya, sehingga domainnya ikut berubah.",
        S2,
    ),
    s(
        "Latihan taksiran dan hampiran",
        "Pembaca mampu menaksir integral, lalu membandingkan taksiran dengan hampiran numeriknya.",
        [
            "Selang taksiran dari nilai integran",
            "Hampiran titik tengah",
            "Contoh x² + y² pada persegi satuan",
        ],
        "Latihan taksiran memakai selang nilai integran dan hampiran titik tengah. Kedua hasil itu dibandingkan dengan nilai "
        "eksaknya bila tersedia.",
        "Pertama susun selang taksirannya, lalu hitung hampiran titik tengahnya, kemudian bandingkan keduanya, misalnya "
        "x² + y² pada persegi satuan.",
        "Contoh: x² + y² pada persegi satuan terletak antara 0 dan 2, dengan hampiran 0,625 dan nilai eksak 2/3. Latihan: "
        "susun selang taksiran untuk x y pada persegi satuan.",
        "Pembahasan tidak menurunkan orde galat hampiran; penurunannya ada pada Buku 33.",
        "Subbab ini memakai taksiran Bab 6 dan hampiran Bab 16.",
        "Menganggap hampiran sudah pasti benar hanya karena terletak di dalam selang taksirannya.",
        S3,
    ),
    s(
        "Verifikasi akhir: satuan dan tanda",
        "Pembaca mampu memverifikasi satuan dan tanda hasil, lalu memperbaiki jawaban yang menyimpang.",
        [
            "Satuan hasil sesuai besaran",
            "Tanda hasil sesuai tafsir",
            "Contoh luas dan massa pada satu domain",
        ],
        "Verifikasi akhir memeriksa satuan dan tanda setiap hasil. Luas dan massa harus positif, sedangkan momen boleh "
        "bertanda menurut letak massanya.",
        "Pertama periksa satuannya, lalu periksa tandanya, kemudian cocokkan dengan tafsirnya, misalnya luas dan massa harus "
        "positif.",
        "Contoh: momen −27/20 pada studi kasus Bab 22 sah karena massanya lebih banyak di sisi x negatif. Latihan: periksa "
        "tanda momen untuk kepadatan 2 − x pada domain yang sama.",
        "Pembahasan tidak membahas ketelitian angka; verifikasi dibatasi pada satuan, tanda, dan taksiran.",
        "Subbab ini memakai Subbab A sampai C dan pemeriksaan Bab 22.",
        "Membuang tanda negatif pada momen karena menganggapnya kekeliruan hitung.",
        S1,
    ),
    s(
        "Verifikasi akhir: taksiran kasar",
        "Pembaca mampu memverifikasi hasil dengan taksiran kasar, lalu menyaring kekeliruan besar.",
        [
            "Perbandingan dengan luas atau volume bangun pembanding",
            "Penyaringan kekeliruan satu orde",
            "Contoh volume 81/20 pada domain berluas 9/2",
        ],
        "Taksiran kasar membandingkan hasil dengan bangun pembandingnya. Cara itu menyaring kekeliruan besar, meskipun tidak "
        "membuktikan kebenaran hasil.",
        "Pertama tentukan bangun pembandingnya, lalu hitung nilai kasarnya, kemudian bandingkan, misalnya volume 81/20 pada "
        "domain berluas 9/2.",
        "Contoh: volume 81/20 = 4,05 masuk akal karena domain berluas 4,5 dengan tinggi rata-rata sekitar 0,9. Latihan: "
        "periksa hasil volume 40 untuk kasus yang sama.",
        "Pembahasan tidak membahas batas galat yang ketat; taksiran hanya dipakai sebagai penyaring.",
        "Subbab ini memakai Subbab D dan taksiran Bab 21.",
        "Menerima hasil yang berbeda satu orde dari taksirannya karena langkah aljabarnya rapi.",
        S2,
    ),
    s(
        "Penutup: kebiasaan memeriksa hasil",
        "Pembaca mampu menyusun kebiasaan memeriksa hasil, lalu menerapkannya pada soal baru.",
        [
            "Urutan pemeriksaan baku",
            "Pemeriksaan batas, satuan, tanda, dan taksiran",
            "Contoh penerapan pada satu soal baru",
        ],
        "Kebiasaan memeriksa hasil disusun berurutan: batas, satuan, tanda, lalu taksiran. Urutan itu dipakai pada setiap "
        "soal baru sebelum jawabannya ditutup.",
        "Pertama periksa batasnya, lalu satuannya, kemudian tandanya, dan terakhir taksirannya, misalnya soal massa pada "
        "domain lengkung.",
        "Contoh: soal massa pada domain lengkung diperiksa batasnya, lalu satuannya kg, tandanya positif, dan taksirannya "
        "masuk akal. Latihan: terapkan urutan itu pada soal volume di Bab 11.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; kebiasaan ini disusun untuk pemeriksaan manual.",
        "Subbab ini memakai Subbab D dan E serta menutup rangkaian buku.",
        "Memeriksa hasil hanya pada satu aspek, sehingga kekeliruan pada aspek lain tetap lolos.",
        S3,
    ),
)
