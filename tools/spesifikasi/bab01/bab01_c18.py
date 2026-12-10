# -*- coding: utf-8 -*-
"""bab01_c18.py — Bab 18 Buku 01: Fungsi sepotong-sepotong dan fungsi tangga."""

from _umum import bab, s

BAB = bab(
    "Fungsi sepotong-sepotong dan fungsi tangga",
    "Kurva dengan aturan berbeda per wilayah dibaca dari notasi kurung kurawal, dengan penekanan "
    "pada evaluasi tepat di titik percabangan serta pada fungsi lantai dan fungsi atap sebagai "
    "contoh baku fungsi tangga, dan pembaca mampu mengevaluasi fungsi sepotong di sekitar dan "
    "tepat pada titik batas, lalu menggambar fungsi lantai dan nilai mutlak sebagai fungsi "
    "sepotong, dan kekontinuan dan klasifikasi diskontinuitas tidak dibahas, karena fungsi "
    "sepotong di sini diperkenalkan sebagai aturan dan bukan sebagai objek limit. Tanpa definisi "
    "kekontinuan dan klasifikasi diskontinuitas yang milik Buku 03 Bab 9 sampai Bab 10; fungsi "
    "sepotong diperkenalkan sebagai aturan, bukan objek limit.",
    s(
        "Notasi kurung kurawal dan cara membaca syarat wilayah",
        "Pembaca dapat membaca definisi fungsi sepotong dari notasi kurung kurawal lalu menentukan "
        "aturan mana yang berlaku untuk sebuah masukan tertentu.",
        [
            "Bentuk notasi kurung kurawal dengan syarat di sebelah kanan",
            "Urutan pemeriksaan syarat",
            "Wilayah yang saling lepas dan yang menutupi seluruh domain",
            "Masukan yang tidak tercakup syarat mana pun",
        ],
        "Fungsi sepotong adalah fungsi yang aturannya berbeda pada wilayah domain yang berbeda. "
        "Syarat wilayah adalah pertidaksamaan yang menentukan aturan mana yang dipakai untuk sebuah "
        "masukan. Kurung kurawal membuka daftar aturan; setiap baris memuat rumus diikuti syaratnya; "
        "gabungan seluruh syarat membentuk domain fungsi itu.",
        "Untuk masukan a, periksa syarat tiap baris dari atas, pilih baris pertama yang syaratnya "
        "dipenuhi a, lalu hitung nilainya memakai rumus pada baris tersebut.",
        "Contoh: Fungsi f(x) = x + 1 untuk x < 2 dan f(x) = 5 untuk x ≥ 2 memberi f(0) = 1, f(1,5) = "
        "2,5, serta f(2) = 5 karena masukan x = 2 memenuhi syarat baris kedua. Latihan: hitung f(0), "
        "f(2), dan f(5) untuk f(x) = x + 1 bila x < 2 dan f(x) = 3x bila x ≥ 2.",
        "Pembacaan notasi pada tiga contoh beraturan dua dan tiga, disertai penentuan domain total "
        "dari gabungan seluruh syarat wilayah. Syarat antarwilayah harus saling lepas agar fungsi "
        "bernilai tunggal; bila dua syarat tumpang tindih dengan rumus berbeda, definisinya cacat dan "
        "harus diperbaiki.",
        "Bab 3 buku ini menyediakan penyelesaian pertidaksamaan yang menjadi syarat wilayah, dan "
        "perlakuan titik percabangan sebagai calon diskontinuitas dibahas di Buku 03 Bab 9.",
        "Memakai aturan baris pertama untuk semua masukan; menganggap domain hanya wilayah baris "
        "pertama; menghitung f(2) dengan rumus x + 1 karena letak barisnya lebih atas.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 merasionalkan penyebut.",
    ),
    s(
        "Evaluasi tepat di titik percabangan",
        "Pembaca dapat mengevaluasi fungsi sepotong tepat di titik percabangan serta membedakan nilai "
        "fungsi di titik itu dari nilai pada kedua sisi sekitarnya.",
        [
            "Pemakaian syarat yang memuat tanda kesamaan",
            "Perhitungan nilai kiri dan nilai kanan titik percabangan secara terpisah",
            "Kasus titik percabangan yang tidak termasuk domain",
            "Penulisan kesimpulan yang tegas",
        ],
        "Titik percabangan adalah nilai peubah tempat aturan fungsi berganti. Nilai di titik "
        "percabangan adalah f(c) yang ditentukan oleh aturan yang syaratnya memuat c. c sebagai titik "
        "percabangan; f(c) ditentukan syarat yang memuat kesamaan; nilai sekitar c dihitung dari "
        "aturan wilayah kiri dan kanan secara terpisah.",
        "Periksa syarat mana yang memuat c dengan tanda sama, pakai rumus pada baris itu, lalu hitung "
        "pula nilai untuk masukan sedikit di kiri dan sedikit di kanan c sebagai pembanding.",
        "Contoh: Untuk f(x) = x² bila x < 1, f(x) = 3 bila x = 1, dan f(x) = 2x + 1 bila x > 1 "
        "diperoleh f(1) = 3, sedangkan nilai yang didekati dari kiri adalah 1 dan dari kanan adalah "
        "3. Latihan: tentukan f(1) pada f(x) = x² bila x < 1, f(x) = 4 bila x = 1, dan f(x) = 2x bila "
        "x > 1.",
        "Tiga contoh evaluasi di titik percabangan dengan jenis syarat berbeda, termasuk kasus titik "
        "yang dikecualikan dari domain fungsi. Bila tidak ada syarat yang memuat c, maka f(c) tidak "
        "terdefinisi walaupun kedua sisi sekitarnya dapat dihitung; keadaan ini wajib dinyatakan "
        "secara eksplisit.",
        "Bab 11 buku ini menetapkan bahwa satu masukan hanya boleh memiliki satu keluaran, dan "
        "perbandingan nilai kiri kanan ini menjadi bahan penyusun definisi kekontinuan di Buku 03 Bab "
        "9.",
        "Menghitung f(c) dari aturan sisi kiri karena letaknya lebih dulu; menyatakan f(c) tidak ada "
        "padahal ada syarat yang memuat kesamaan; menyamakan nilai kedua sisi dengan nilai di titik.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 merasionalkan penyebut.",
    ),
    s(
        "Fungsi lantai dan fungsi atap beserta grafiknya",
        "Pembaca dapat mengevaluasi fungsi lantai dan fungsi atap serta menjelaskan mengapa grafiknya "
        "berbentuk tangga dengan lompatan di setiap bilangan bulat.",
        [
            "Definisi ⌊x⌋ sebagai bilangan bulat terbesar yang tidak melebihi x",
            "Definisi ⌈x⌉ sebagai bilangan bulat terkecil yang tidak kurang dari x",
            "Evaluasi pada masukan bulat dan non-bulat",
            "Hubungan ⌈x⌉ = −⌊−x⌋",
        ],
        "Fungsi lantai ⌊x⌋ memetakan x ke bilangan bulat terbesar yang tidak lebih dari x. Fungsi "
        "atap ⌈x⌉ memetakan x ke bilangan bulat terkecil yang tidak kurang dari x. ⌊x⌋ dan ⌈x⌉ "
        "sebagai lambang lantai dan atap; contoh ⌊2,7⌋ = 2, ⌊−2,7⌋ = −3, ⌈2,1⌉ = 3, dan ⌈−2,1⌉ = −2; "
        "domain ℝ dengan range ℤ.",
        "Untuk x bukan bulat, lantai adalah pembulatan ke bawah dan atap pembulatan ke atas; untuk x "
        "bulat keduanya sama dengan x itu sendiri sehingga tidak terjadi lompatan di titik itu.",
        "Contoh: Hitung ⌊−1,2⌋ = −2 karena −2 adalah bilangan bulat terbesar yang tidak melebihi "
        "−1,2, sedangkan ⌈−1,2⌉ = −1 sehingga jumlah keduanya −3. Latihan: hitung ⌊3,9⌋, ⌊−2,1⌋, dan "
        "⌈−0,3⌉.",
        "Evaluasi pada delapan masukan berbeda diikuti penjelasan bentuk grafik tangga dan letak "
        "titik lompatannya pada setiap bilangan bulat. Kedua fungsi bernilai bulat sehingga tidak "
        "tunduk pada sifat linear; bentuk ⌊x + y⌋ tidak selalu sama dengan ⌊x⌋ + ⌊y⌋ dan wajib "
        "diperiksa per kasus.",
        "Bab 1 buku ini menetapkan ℤ sebagai himpunan range fungsi ini, dan fungsi tangga sebagai "
        "model besaran diskret dipakai pada pemodelan biaya di Buku 40 Bab 5.",
        "Menulis ⌊−1,2⌋ = −1 karena mengabaikan arah pembulatan pada bilangan negatif; menganggap ⌊x⌋ "
        "= x untuk setiap x; mengira ⌊2x⌋ = 2⌊x⌋ berlaku umum padahal x = 1,5 menyangkalnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 merasionalkan penyebut.",
    ),
    s(
        "Nilai mutlak ditulis sebagai fungsi sepotong",
        "Pembaca dapat menulis ulang fungsi nilai mutlak sebagai fungsi sepotong dua aturan lalu "
        "memakai bentuk itu untuk mengevaluasi dan menggambar grafiknya.",
        [
            "Bentuk |x| = x untuk x ≥ 0 dan −x untuk x < 0",
            "Penerapan pada |2x − 3|",
            "Penggabungan dengan fungsi lain",
            "Pembacaan grafik berbentuk V dari dua aturan linear",
        ],
        "Penulisan ulang nilai mutlak adalah penggantian lambang |u| dengan dua aturan linear "
        "bersyarat agar operasi aljabar dapat dikerjakan tanpa lambang mutlak. |u| = u bila u ≥ 0 dan "
        "|u| = −u bila u < 0; titik percabangan diperoleh dari u = 0; contoh |2x − 3| bercabang di x "
        "= 3/2.",
        "Selesaikan u = 0 untuk memperoleh titik percabangan, lalu tulis aturan u pada wilayah u ≥ 0 "
        "dan aturan −u pada wilayah u < 0 sebagai fungsi sepotong dua baris.",
        "Contoh: Fungsi f(x) = |2x − 3| ditulis sebagai 2x − 3 untuk x ≥ 3/2 dan 3 − 2x untuk x < 3/2 "
        "sehingga f(2) = 1, f(1) = 1, dan f(3/2) = 0. Latihan: tuliskan |3x − 6| sebagai fungsi "
        "sepotong.",
        "Dua contoh penulisan ulang lengkap dengan penentuan titik percabangan serta evaluasi pada "
        "tiga masukan di kedua sisi titik itu. Bentuk sepotong hanya memudahkan manipulasi aljabar; "
        "nilainya tetap sama dengan bentuk mutlak asal sehingga tidak ada informasi yang hilang "
        "maupun bertambah.",
        "Bab 2 buku ini menafsirkan |u| sebagai jarak dan Bab 4 menetapkan syarat tanda ketika "
        "melepas akar, sedangkan grafik berbentuk V dan titik sudut tajamnya dibahas di Buku 02 Bab "
        "13.",
        "Menulis |2x − 3| = 2x − 3 tanpa syarat wilayah; menetapkan titik percabangan dari persamaan "
        "2x − 3 = 3; menggambar grafik V dengan puncak di titik asal tanpa memeriksa pergeserannya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 merasionalkan penyebut.",
    ),
    s(
        "Kasus batas: memakai aturan wilayah yang salah di titik batas",
        "Pembaca dapat mendiagnosis galat pemilihan aturan pada titik batas wilayah lalu "
        "memperbaikinya dengan menajamkan tanda ketidaksamaan pada syaratnya.",
        [
            "Galat memakai aturan x < c pada masukan x = c",
            "Galat akibat dua syarat yang tumpang tindih",
            "Perbaikan dengan menajamkan syarat",
            "Pemeriksaan ulang titik batas di sekitar setiap cabang",
        ],
        "Aturan wilayah yang salah adalah pemakaian rumus dari baris yang syaratnya tidak dipenuhi "
        "masukan. Syarat tajam adalah syarat yang memakai tanda ketidaksamaan tegas sehingga "
        "wilayahnya saling lepas. Pasangan syarat x < 2 dan x ≥ 2 sebagai contoh syarat tajam; "
        "pasangan x ≤ 2 dan x ≥ 2 sebagai contoh tumpang tindih di x = 2 yang harus dihindari.",
        "Daftarkan seluruh titik batas, periksa aturan mana yang berlaku padanya, lalu tulis ulang "
        "syarat agar setiap titik batas tercakup oleh tepat satu aturan.",
        "Contoh: Definisi f(x) = x + 1 untuk x ≤ 2 dan f(x) = 2x untuk x ≥ 2 memberi dua nilai di x = "
        "2 yaitu 3 dan 4 sehingga bukan fungsi; perbaikan syarat aturan pertama menjadi x < 2. "
        "Latihan: jelaskan mengapa f(x) = x + 1 untuk x ≤ 2 dan f(x) = 2x untuk x ≥ 2 bukan fungsi.",
        "Dua contoh salah dikoreksi lengkap dengan penulisan ulang syarat wilayah, ditutup prosedur "
        "periksa tiga langkah yang berlaku umum. Pemeriksaan titik batas saja tidak cukup untuk "
        "memastikan definisi sahih; seluruh domain harus tercakup dan tidak boleh ada masukan yang "
        "memenuhi dua aturan berbeda.",
        "Bab 11 buku ini menetapkan syarat ketunggalan nilai yang dilanggar contoh tersebut, Bab 12 "
        "menyediakan uji grafik untuk melihat akibatnya, dan loncatan nilai di titik batas "
        "diklasifikasikan di Buku 03 Bab 10.",
        "Memakai aturan sisi kiri pada titik yang syaratnya hanya memuat ketidaksamaan tegas; "
        "membiarkan dua syarat tumpang tindih; memeriksa definisi hanya pada masukan yang jauh dari "
        "titik batas.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 merasionalkan penyebut.",
    ),
)
