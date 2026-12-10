# -*- coding: utf-8 -*-
"""bab01_c02.py — Bab 2 Buku 01: Pertidaksamaan linear, interval, dan geometri nilai mutlak."""

from _umum import bab, s

BAB = bab(
    "Pertidaksamaan linear, interval, dan geometri nilai mutlak",
    "Pertidaksamaan diperlakukan sebagai penalaran tentang urutan dan bukan sebagai hafalan "
    "aturan, dengan dua pusat perhatian: kewajiban membalik tanda saat kedua ruas dikali "
    "konstanta negatif, serta tafsiran |x − a| sebagai jarak antara dua titik, dan pembaca "
    "dilatih menyelesaikan pertidaksamaan linear satu variabel, menerjemahkan |ax + b| < c maupun "
    "|ax + b| > c menjadi interval, lalu memeriksa hasilnya dengan nilai uji, dan pertidaksamaan "
    "kuadrat dan rasional yang menuntut analisis tanda tidak disentuh, begitu pula definisi limit "
    "ε-δ. Hanya pertidaksamaan linear dan nilai mutlak linear; pertidaksamaan kuadrat dan "
    "rasional milik Bab 3, limit ε-δ tidak disentuh.",
    s(
        "Sifat urutan dan aturan pembalikan tanda",
        "Pembaca menguasai aturan menambah, mengurang, mengali, dan membagi kedua ruas pertidaksamaan "
        "serta mengetahui tepat kapan arah tanda wajib dibalik.",
        [
            "Sifat transitif a < b dan b < c sehingga a < c",
            "Penjumlahan kedua ruas dengan bilangan yang sama",
            "Perkalian dan pembagian oleh konstanta positif serta negatif",
            "Akibatnya pada himpunan solusi",
        ],
        "Pertidaksamaan adalah kalimat matematika yang memakai relasi <, ≤, >, atau ≥. Membalik tanda "
        "berarti mengganti < menjadi > atau ≤ menjadi ≥ pada relasi yang sedang dikerjakan. x untuk "
        "peubah; a, b, c untuk konstanta real; relasi <, ≤, >, dan ≥; himpunan solusi dinyatakan "
        "dalam notasi interval.",
        "Bila a < b dan c > 0 maka ac < bc; bila a < b dan c < 0 maka ac > bc; menambah atau "
        "mengurang kedua ruas dengan bilangan berapa pun tidak mengubah arah tanda.",
        "Contoh: Selesaikan −3x + 6 ≤ 21: kurangi 6 menjadi −3x ≤ 15, bagi dengan −3 sambil membalik "
        "tanda sehingga x ≥ −5, dan solusinya adalah [−5, ∞). Latihan: selesaikan −4x + 3 > 11 dan "
        "sebutkan aturan pembalikan tanda yang dipakai.",
        "Aturan disertai contoh numerik yang memperlihatkan arah solusi berubah, tanpa pembuktian "
        "aksiomatik sifat urutan bilangan real. Tanda konstanta pengali harus diketahui sebelum "
        "operasi dilakukan; bila tandanya bergantung pada x, kasus perlu dipecah dan itu melampaui "
        "batas bab ini.",
        "Bab 3 buku ini meneruskan himpunan solusi ke pertidaksamaan non-linear lewat tabel tanda, "
        "dan penerapan pertidaksamaan pada penentuan domain fungsi muncul di Buku 03 Bab 3.",
        "Membagi kedua ruas dengan bilangan negatif tanpa membalik tanda; membalik tanda padahal "
        "operasi yang dilakukan hanya penjumlahan atau pengurangan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 garis bilangan real dan "
        "kerapatan rasional.",
    ),
    s(
        "|x − a| sebagai jarak dua titik pada garis bilangan",
        "Pembaca menafsirkan nilai mutlak sebagai jarak sehingga pertidaksamaan nilai mutlak dapat "
        "dibaca secara geometris, bukan hanya dikerjakan secara aljabar.",
        [
            "Definisi |x| per kasus tanda",
            "Makna |x − a| sebagai jarak x ke a",
            "Bentuk |x| < r sebagai interval (−r, r)",
            "Bentuk |x| > r sebagai gabungan dua ruas",
        ],
        "Nilai mutlak |x| adalah jarak tidak negatif dari x ke titik nol pada garis bilangan. Jarak "
        "antara dua titik a dan b adalah |a − b| dan bersifat simetris. |x − a| untuk jarak x ke a; r "
        "> 0 untuk jari-jari toleransi; (a − r, a + r) untuk interval di sekitar titik a.",
        "|x − a| < r setara dengan a − r < x < a + r; |x − a| > r setara dengan x < a − r atau x > a "
        "+ r; |x − a| = r memberi dua titik x = a ± r.",
        "Contoh: |x − 3| < 2 berarti jarak x ke titik 3 kurang dari 2, sehingga 1 < x < 5 dengan "
        "solusi (1, 5); titik tengahnya tetap 3 dan lebar total ruasnya 4. Latihan: tuliskan |x − 2| "
        "< 3 sebagai pertidaksamaan tanpa nilai mutlak lalu sebutkan selangnya.",
        "Penafsiran geometris yang selalu dipasangkan dengan terjemahan aljabar dua kasus; tanpa "
        "pertidaksamaan segitiga yang dikerjakan pada subbab D. r harus positif; bila r < 0 maka |x − "
        "a| < r tidak bersolusi dan |x − a| > r berlaku untuk seluruh ℝ, sedangkan r = 0 menuntut "
        "pemeriksaan titik tunggal.",
        "Bab 1 buku ini menyediakan garis bilangan yang menjadi dasar penafsiran jarak, dan konsep ε "
        "sebagai radius lingkungan sebuah titik dipakai di Buku 03 Bab 2.",
        "Mengubah |x − 3| < 2 menjadi x < 5 saja dan melupakan batas bawah; mengira |x − a| sama "
        "dengan |x| − a untuk setiap a.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 garis bilangan real dan "
        "kerapatan rasional.",
    ),
    s(
        "Bentuk |ax + b| < c dan |ax + b| > c",
        "Pembaca dapat menyelesaikan pertidaksamaan nilai mutlak dengan ruas linear lalu menyatakan "
        "hasilnya sebagai satu interval atau gabungan interval.",
        [
            "Reduksi |ax + b| < c menjadi −c < ax + b < c",
            "Reduksi |ax + b| > c menjadi dua pertidaksamaan terpisah",
            "Kasus c ≤ 0",
            "Bentuk dengan koefisien a negatif",
        ],
        "Pertidaksamaan nilai mutlak linear adalah pertidaksamaan yang satu ruasnya memuat |ax + b| "
        "dengan a ≠ 0 sedangkan ruas lainnya berupa konstanta c. |ax + b| < c dan |ax + b| ≥ c dengan "
        "syarat a ≠ 0; himpunan solusi ditulis sebagai interval tunggal atau gabungan interval "
        "memakai ∪.",
        "|ax + b| < c dengan c > 0 setara −c < ax + b < c; |ax + b| > c setara ax + b < −c atau ax + "
        "b > c; bila c < 0 maka bentuk pertama kosong dan bentuk kedua seluruh ℝ.",
        "Contoh: |2x − 1| ≤ 5 memberi −5 ≤ 2x − 1 ≤ 5, lalu −4 ≤ 2x ≤ 6, sehingga −2 ≤ x ≤ 3 dengan "
        "solusi [−2, 3]; uji x = 0 memenuhi |−1| = 1 ≤ 5. Latihan: selesaikan |3x + 1| ≥ 7.",
        "Prosedur tiga langkah yang ditutup pemeriksaan nilai uji; tanpa pertidaksamaan nilai mutlak "
        "bersarang atau berbentuk hasil kali dua faktor. Saat membagi dengan a, arah tanda wajib "
        "diperiksa; bila a negatif kedua ujung interval bertukar sehingga hasil akhirnya harus "
        "ditulis ulang dalam urutan menaik.",
        "Bab 3 buku ini memperluas teknik reduksi ke pertidaksamaan rasional yang solusinya tidak "
        "berupa satu ruas, Bab 18 buku ini menulis ulang |x| sebagai fungsi sepotong, dan ketaksamaan "
        "nilai mutlak dipakai menaksir galat aproksimasi di Buku 08 Bab 3.",
        "Menulis |2x − 1| ≤ 5 sebagai 2x − 1 ≤ 5 saja; lupa membagi seluruh ruas dengan a setelah "
        "tanda dipindah; tidak memeriksa kasus c negatif.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 garis bilangan real dan "
        "kerapatan rasional.",
    ),
    s(
        "Pertidaksamaan segitiga dan bentuk turunannya",
        "Pembaca dapat memakai pertidaksamaan segitiga untuk menaksir besar suatu ekspresi serta "
        "menurunkan bentuk selisih dua nilai mutlak.",
        [
            "Bentuk |a + b| ≤ |a| + |b| beserta syarat kesamaannya",
            "Bentuk ||a| − |b|| ≤ |a − b|",
            "Penerapan untuk memberi batas atas ekspresi dan menaksir galat",
        ],
        "Pertidaksamaan segitiga menyatakan bahwa nilai mutlak suatu jumlah tidak pernah melebihi "
        "jumlah nilai mutlak masing-masing sukunya. a, b ∈ ℝ; |a + b| ≤ |a| + |b|; ||a| − |b|| ≤ |a − "
        "b|; kesamaan terjadi bila ab ≥ 0.",
        "Kuadratkan kedua ruas: |a + b|² = (a + b)² = a² + 2ab + b² ≤ a² + 2|ab| + b² = (|a| + |b|)² "
        "karena ab ≤ |ab| selalu benar.",
        "Contoh: Taksir |x + 3| bila diketahui |x| ≤ 2: oleh pertidaksamaan segitiga |x + 3| ≤ |x| + "
        "3 ≤ 5, dan batas 5 benar-benar tercapai saat x = 2 sehingga taksiran itu tajam. Latihan: "
        "taksir |x + 5| bila diketahui |x| ≤ 3.",
        "Pernyataan, syarat kesamaan, dan dua contoh penaksiran; verifikasi dilakukan dengan "
        "pengkuadratan, bukan dengan geometri vektor. Pernyataan berlaku untuk bilangan real dan "
        "tetap benar di ℂ dengan modulus, tetapi bukti di ℂ memerlukan hasil kali konjugat sehingga "
        "berada di luar bab ini.",
        "Bab 23 buku ini memakai taksiran serupa saat menyederhanakan hasil bagi beda hingga, dan "
        "peran ε serta δ sebagai besaran yang ditaksir muncul di Buku 03 Bab 2.",
        "Menulis |a + b| = |a| + |b| sebagai kesamaan umum; memakai |a| − |b| ≤ |a − b| tanpa nilai "
        "mutlak di ruas kiri sehingga galat untuk a dan b bertukar peran.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 garis bilangan real dan "
        "kerapatan rasional.",
    ),
    s(
        "Kasus batas: lupa membalik tanda saat mengali konstanta negatif",
        "Pembaca dapat mendiagnosis galat pembalikan tanda pada penyelesaian pertidaksamaan lalu "
        "memperbaiki langkahnya dengan pemeriksaan nilai uji.",
        [
            "Contoh penyelesaian salah pada −2x > 8",
            "Penyebab galat yaitu memperlakukan pertidaksamaan seperti persamaan",
            "Strategi verifikasi memakai nilai dari dalam dan luar interval",
        ],
        "Galat tanda adalah kesalahan arah relasi setelah kedua ruas dikali atau dibagi konstanta "
        "negatif. Nilai uji adalah bilangan yang disubstitusi untuk memeriksa keanggotaan solusi. −2x "
        "> 8 sebagai kasus pemicu; x ∈ solusi dan x ∉ solusi untuk menandai hasil nilai uji; himpunan "
        "solusi benar ditulis (−∞, −4).",
        "−2x > 8 dibagi −2 dengan pembalikan tanda menghasilkan x < −4; uji x = −5 memberi 10 > 8 "
        "yang benar, uji x = 0 memberi 0 > 8 yang salah, sehingga (−∞, −4) terkonfirmasi.",
        "Contoh: Pada 5 − 3x ≥ 2x + 20, kumpulkan suku menjadi −5x ≥ 15, bagi −5 sambil membalik "
        "tanda sehingga x ≤ −3; uji x = −4 memberi 17 ≥ 12 yang benar. Latihan: selesaikan 2 − 5x ≤ "
        "3x + 10 dan sebutkan kekeliruan yang sering terjadi saat membagi dengan bilangan negatif.",
        "Diagnosis langkah demi langkah disertai koreksi dan dua nilai uji; tidak mengulang seluruh "
        "prosedur penyelesaian yang sudah diberikan pada subbab A. Pemeriksaan nilai uji hanya "
        "menguatkan dugaan himpunan solusi, bukan membuktikannya; alasan yang menentukan tetap aturan "
        "aljabar pembalikan tanda.",
        "Bab 1 buku ini menyediakan garis bilangan tempat solusi digambar dan nilai uji yang sama "
        "dipakai ulang pada tabel tanda di Buku 06 Bab 3.",
        "Menulis x ≥ −4 sebagai solusi akhir; membalik tanda padahal operasi yang dilakukan hanya "
        "penjumlahan; tidak menguji nilai sehingga galat lolos sampai hasil.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 garis bilangan real dan "
        "kerapatan rasional.",
    ),
)
