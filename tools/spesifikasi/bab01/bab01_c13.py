# -*- coding: utf-8 -*-
"""bab01_c13.py — Bab 13 Buku 01: Operasi aljabar fungsi dan dekomposisi komposisi."""

from _umum import bab, s

BAB = bab(
    "Operasi aljabar fungsi dan dekomposisi komposisi",
    "Aritmetika pemetaan dikerjakan lebih dulu, yaitu jumlah, selisih, hasil kali, dan hasil bagi "
    "fungsi beserta domain irisannya, lalu komposisi f ∘ g disusun dan diuraikan kembali menjadi "
    "fungsi dalam dan fungsi luar, dan pembaca dapat mengoperasikan dua fungsi, membedakan urutan "
    "komposisi, dan menentukan domain komposisi secara aljabar, dan turunan fungsi komposisi dan "
    "efek grafik akibat komposisi tidak dibahas. Tanpa turunan fungsi komposisi yang milik Buku "
    "04 Bab 3 dan tanpa efek grafik akibat komposisi di Buku 02; domain komposisi ditentukan "
    "secara aljabar.",
    s(
        "Jumlah, selisih, hasil kali, dan hasil bagi beserta domain irisannya",
        "Pembaca dapat membentuk empat operasi aljabar dari dua fungsi lalu menentukan domain hasil "
        "sebagai irisan domain keduanya dengan syarat tambahan pada hasil bagi.",
        [
            "Definisi (f + g)(x), (f − g)(x), (fg)(x), dan (f/g)(x)",
            "Domain sebagai irisan",
            "Syarat tambahan g(x) ≠ 0 pada hasil bagi",
            "Evaluasi hasil operasi pada satu titik tertentu",
        ],
        "Operasi aljabar fungsi adalah pembentukan fungsi baru dengan menjumlahkan, mengurangkan, "
        "mengalikan, atau membagi nilai kedua fungsi pada masukan yang sama. (f + g)(x) = f(x) + g(x) "
        "dan (f/g)(x) = f(x)/g(x) dengan syarat g(x) ≠ 0; domain hasil ditulis sebagai irisan D_f ∩ "
        "D_g.",
        "Hitung nilai kedua fungsi pada masukan yang sama, lakukan operasi yang diminta, lalu "
        "tentukan domain sebagai irisan domain asal dikurangi titik yang membuat penyebut nol.",
        "Contoh: Untuk f(x) = √x dan g(x) = 1/(x − 2), hasil bagi (f/g)(x) = √x(x − 2) memiliki "
        "domain [0, 2) ∪ (2, ∞) karena akar mensyaratkan x ≥ 0 dan penyebut mensyaratkan x ≠ 2. "
        "Latihan: tentukan (f − g)(x) beserta domainnya bila f(x) = √x dan g(x) = x − 4.",
        "Keempat operasi dikerjakan pada pasangan fungsi konkret disertai penentuan domain "
        "masing-masing dalam notasi interval. Operasi hanya terdefinisi pada irisan domain; bila "
        "irisannya kosong, fungsi hasil tidak memiliki domain sehingga operasinya tidak bermakna.",
        "Bab 7 buku ini melatih operasi pecahan yang menjadi dasar hasil bagi fungsi, dan aritmetika "
        "fungsi yang sama dipakai saat menurunkan aturan hasil kali di Buku 04 Bab 3.",
        "Menggabungkan domain dengan gabungan alih-alih irisan; melupakan syarat g(x) ≠ 0 pada hasil "
        "bagi; menghitung (f + g)(a) sebagai f(a) + g(b) dengan masukan berbeda.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.6 pertidaksamaan kuadrat sederhana.",
    ),
    s(
        "Komposisi f ∘ g dan perbedaan urutannya",
        "Pembaca dapat menyusun komposisi dua fungsi, mengevaluasinya pada masukan tertentu, dan "
        "menunjukkan bahwa komposisi tidak bersifat komutatif.",
        [
            "Definisi (f ∘ g)(x) = f(g(x))",
            "Urutan pengerjaan dari fungsi dalam ke fungsi luar",
            "Contoh pasangan yang tidak komutatif",
            "Komposisi tiga fungsi",
            "Komposisi fungsi dengan dirinya sendiri",
        ],
        "Komposisi fungsi adalah pembentukan fungsi baru yang menerapkan fungsi dalam lebih dulu lalu "
        "fungsi luar pada hasilnya. Fungsi dalam adalah g pada lambang f ∘ g. (f ∘ g)(x) = f(g(x)); "
        "simbol ∘ dibaca komposisi; posisi kiri pada lambang menandakan fungsi luar.",
        "Hitung g(x) lebih dulu sebagai masukan fungsi luar, substitusikan hasilnya ke aturan f, lalu "
        "sederhanakan; untuk tiga fungsi terapkan pengerjaan dari kanan ke kiri.",
        "Contoh: Untuk f(x) = x² + 1 dan g(x) = 2x − 3 didapat (f ∘ g)(x) = (2x − 3)² + 1 = 4x² − 12x "
        "+ 10, sedangkan (g ∘ f)(x) = 2(x² + 1) − 3 = 2x² − 1 yang jelas berbeda. Latihan: tentukan "
        "(f ∘ g)(x) dan (g ∘ f)(x) untuk f(x) = x + 2 dan g(x) = x².",
        "Dua komposisi dengan urutan berlawanan dihitung penuh lalu dibandingkan bentuknya, disertai "
        "satu contoh komposisi tiga fungsi. Komposisi hanya terdefinisi bila range g beririsan dengan "
        "domain f; tanpa irisan itu, (f ∘ g)(x) tidak dapat dihitung untuk masukan mana pun.",
        "Bab 11 buku ini menyediakan notasi f(x + h) yang bentuk substitusinya serupa komposisi, dan "
        "aturan rantai sebagai turunan komposisi dibahas di Buku 04 Bab 3.",
        "Menulis (f ∘ g)(x) sebagai hasil kali f(x) · g(x); mensubstitusi x ke f lebih dulu padahal g "
        "yang harus dikerjakan; menganggap komposisi komutatif karena penjumlahan fungsi komutatif.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.6 pertidaksamaan kuadrat sederhana.",
    ),
    s(
        "Menguraikan fungsi majemuk menjadi fungsi dalam dan fungsi luar",
        "Pembaca dapat memandang satu fungsi majemuk sebagai komposisi dua fungsi yang lebih "
        "sederhana serta memilih penguraian yang paling berguna untuk perhitungan berikutnya.",
        [
            "Strategi mengenali bagian yang dihitung terakhir sebagai fungsi luar",
            "Penguraian bentuk akar, pecahan, dan pangkat",
            "Kenyataan bahwa penguraian tidak tunggal",
            "Pemilihan penguraian paling sederhana",
        ],
        "Dekomposisi fungsi adalah penulisan sebuah fungsi majemuk h sebagai f ∘ g dengan f dan g "
        "yang lebih sederhana. Fungsi luar adalah operasi yang diterapkan terakhir pada nilai fungsi "
        "dalam. h(x) = f(g(x)) dengan g sebagai fungsi dalam dan f sebagai fungsi luar; contoh h(x) = "
        "√(3x + 1) diurai menjadi g(x) = 3x + 1 dan f(u) = √u.",
        "Tentukan operasi terakhir yang dikerjakan pada x, jadikan operasi itu fungsi luar, lalu "
        "sisanya menjadi fungsi dalam; verifikasi dengan mengomposisikan kembali keduanya.",
        "Contoh: Fungsi h(x) = 1/(x² + 5) dapat diurai menjadi g(x) = x² + 5 dengan f(u) = 1/u, atau "
        "menjadi g(x) = x² dengan f(u) = 1/(u + 5); keduanya memenuhi f(g(x)) = h(x). Latihan: "
        "uraikan h(x) = √(x² + 4) menjadi fungsi dalam dan fungsi luar.",
        "Empat fungsi majemuk diuraikan dengan dua cara berbeda lalu dibandingkan kesederhanaannya, "
        "tanpa mengubah hasil komposisi akhirnya. Penguraian tidak unik sehingga hasil berbeda tetap "
        "sah selama komposisinya memulihkan h; pemilihan diarahkan pada bentuk yang memudahkan "
        "perhitungan turunan nanti.",
        "Bab 19 buku ini memakai penguraian serupa saat mencari invers fungsi majemuk, dan "
        "dekomposisi ini menjadi langkah pertama penerapan aturan rantai di Buku 04 Bab 3.",
        "Menukar posisi fungsi dalam dan luar sehingga komposisinya berubah; menguraikan tanpa "
        "memverifikasi hasil lewat komposisi balik; memilih fungsi luar yang masih memuat x.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.6 pertidaksamaan kuadrat sederhana.",
    ),
    s(
        "Domain komposisi sebagai irisan bersyarat",
        "Pembaca dapat menentukan domain fungsi komposisi sebagai himpunan masukan yang sah bagi "
        "fungsi dalam sekaligus menghasilkan nilai yang sah bagi fungsi luar.",
        [
            "Syarat x ∈ D_g",
            "Syarat g(x) ∈ D_f",
            "Penyelesaian dua syarat menjadi satu interval",
            "Contoh komposisi dengan domain yang menyempit",
            "Penulisan domain komposisi sebagai satu ruas tertutup",
        ],
        "Domain komposisi adalah himpunan x yang membuat g(x) terdefinisi dan sekaligus membuat "
        "f(g(x)) terdefinisi. Syarat bersusun adalah syarat kedua yang dinyatakan dalam bentuk g(x). "
        "Domain komposisi ditulis sebagai himpunan x di D_g dengan syarat g(x) berada di D_f; kedua "
        "syarat dinyatakan sebagai pertidaksamaan terpisah pada x dan pada g(x).",
        "Tetapkan syarat pertama dari aturan g, tetapkan syarat kedua dari aturan f dengan "
        "menggantikan peubahnya oleh g(x), lalu selesaikan keduanya dan ambil irisannya.",
        "Contoh: Untuk f(u) = √u dan g(x) = 4 − x², komposisi (f ∘ g)(x) = √(4 − x²) memerlukan 4 − "
        "x² ≥ 0 sehingga domainnya [−2, 2] dan bukan seluruh ℝ. Latihan: tentukan domain (f ∘ g)(x) "
        "bila f(u) = √u dan g(x) = x − 5.",
        "Prosedur dua syarat pada tiga contoh, termasuk kasus akar di dalam akar yang menuntut "
        "pertidaksamaan bersusun. Kedua syarat wajib dipenuhi bersamaan; menyederhanakan bentuk "
        "komposisi lebih dulu dapat menyembunyikan syarat kedua sehingga domainnya tampak lebih "
        "lebar.",
        "Bab 3 buku ini menyediakan penyelesaian pertidaksamaan yang dipakai pada syarat kedua, dan "
        "Bab 11 menetapkan domain alami yang menjadi dasar syarat pertama serta dipakai ulang di Buku "
        "03 Bab 3.",
        "Memakai domain f sebagai domain komposisi; mengabaikan syarat fungsi dalam karena bentuk "
        "akhirnya tampak sederhana; menyelesaikan syarat kedua sebelum menyubstitusi g(x).",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.6 pertidaksamaan kuadrat sederhana.",
    ),
    s(
        "Kasus batas: menuliskan f(g(x)) sebagai g(f(x))",
        "Pembaca dapat mendeteksi galat penukaran urutan komposisi, menunjukkan akibatnya pada nilai "
        "dan domain, serta membiasakan verifikasi memakai satu nilai uji.",
        [
            "Perbandingan f(g(x)) dengan g(f(x)) pada pasangan fungsi konkret",
            "Perbedaan domain kedua hasil",
            "Pengaruh urutan terhadap bentuk aljabar akhir",
            "Verifikasi numerik pada satu titik",
        ],
        "Penukaran urutan komposisi adalah galat menerapkan fungsi luar lebih dulu sehingga hasilnya "
        "berbeda baik bentuk aljabar maupun domainnya. (f ∘ g)(x) dibaca f setelah g dan (g ∘ f)(x) "
        "dibaca g setelah f; tanda kurung wajib pada masukan berbentuk jumlah agar substitusi tidak "
        "terpotong.",
        "Kerjakan fungsi yang paling dekat dengan x lebih dulu, substitusikan hasilnya ke fungsi "
        "berikutnya, lalu bandingkan kedua urutan dengan mengevaluasi satu nilai x yang sama.",
        "Contoh: Untuk f(x) = √x dan g(x) = x − 4 diperoleh (f ∘ g)(x) = √(x − 4) dengan domain [4, "
        "∞), sedangkan (g ∘ f)(x) = √x − 4 dengan domain [0, ∞); pada x = 9 nilainya √5 berbanding "
        "−1. Latihan: hitung (f ∘ g)(2) dan (g ∘ f)(2) untuk f(x) = x² dan g(x) = x + 1.",
        "Satu contoh penuh yang menghitung kedua urutan lalu membandingkan nilai dan domainnya, "
        "ditutup prosedur periksa dua langkah. Pada pasangan fungsi tertentu kedua urutan kebetulan "
        "sama, misalnya f(x) = x + 1 dengan g(x) = x + 2, tetapi kesamaan itu tidak berlaku umum.",
        "Bab 11 buku ini menetapkan notasi evaluasi yang menjadi dasar substitusi berurutan, dan "
        "urutan operasi yang sama menentukan penerapan aturan rantai di Buku 04 Bab 3.",
        "Mensubstitusi aturan f ke dalam g padahal yang diminta f ∘ g; menyamakan domain kedua "
        "urutan; menguji kesamaan hanya pada pasangan fungsi yang kebetulan komutatif.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.6 pertidaksamaan kuadrat sederhana.",
    ),
)
