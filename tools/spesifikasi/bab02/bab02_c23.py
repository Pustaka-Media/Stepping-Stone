# -*- coding: utf-8 -*-
"""bab02_c23.py — Bab 23 Buku 02: Grafik Fungsi Eksponen dan Logaritma serta Pergeseran Asimtotnya."""

from _umum import bab, s

BAB = bab(
    "Grafik Fungsi Eksponen dan Logaritma serta Pergeseran Asimtotnya",
    "Bab ini menerapkan seluruh alat transformasi pada dua keluarga fungsi yang paling sering "
    "muncul di kalkulus, yaitu eksponen dan logaritma. Yang ditekankan adalah pergeseran asimtot "
    "dan pembacaan domain, bukan penurunan sifat aljabarnya.",
    s(
        "Bentuk dasar y = aˣ dan pengaruh nilai a",
        "Pembaca mampu menggambar keluarga y = aˣ untuk beberapa nilai a, lalu menjelaskan pengaruh "
        "besar a terhadap kemiringan kurvanya.",
        [
            "Titik tetap (0, 1) pada semua anggota keluarga",
            "Pengaruh a > 1 dan 0 < a < 1 terhadap arah kurva",
            "Contoh y = 2ˣ, y = 3ˣ, dan y = (1/2)ˣ",
        ],
        "Keluarga y = aˣ selalu melalui (0, 1) dan berasimtot datar y = 0. Nilai a > 1 memberi kurva "
        "naik, sedangkan 0 < a < 1 memberi kurva turun.",
        "Pertama hitung tiga titik acuan yaitu x = −1, 0, dan 1, lalu gambar kurvanya, kemudian "
        "tandai asimtot datar y = 0, misalnya 2ˣ memberi 1/2, 1, dan 2.",
        "Contoh: y = 2ˣ melalui (−1; 0,5), (0; 1), (1; 2), sedangkan y = (1/2)ˣ melalui (−1; 2), (0; "
        "1), (1; 0,5). Latihan: gambar y = 3ˣ dan y = (1/3)ˣ pada satu bidang lalu bandingkan "
        "arahnya.",
        "Pembahasan tidak menurunkan bilangan e maupun sifat turunan eksponen; keduanya menjadi bahan "
        "Buku 01 Bab 17 dan Buku 04 Bab 6.",
        "Subbab ini memakai pergeseran Bab 7 dan menjadi dasar Subbab B sampai D.",
        "Menghubungkan titik-titik dengan garis lurus, sehingga kurva eksponen tampak sebagai "
        "poligon.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.4 "
        "grafik fungsi eksponen.",
    ),
    s(
        "Pergeseran tegak dan mendatar pada fungsi eksponen",
        "Pembaca mampu menggeser grafik eksponen, lalu menyatakan asimtot dan titik potong sumbu y "
        "yang baru.",
        [
            "Bentuk y = aˣ + k yang menggeser asimtot datar",
            "Bentuk y = a^(x − h) yang menggeser titik acuan",
            "Contoh y = 2ˣ + 3 dan y = 2^(x − 2)",
        ],
        "Menambah konstanta k pada aˣ menggeser seluruh grafik tegak dan memindahkan asimtot datarnya "
        "ke y = k. Mengganti x dengan x − h menggeser grafik mendatar tanpa mengubah asimtot.",
        "Pertama gambar bentuk dasarnya, lalu geser setiap titik acuan sesuai k atau h, kemudian "
        "tuliskan asimtot barunya, misalnya 2ˣ + 3 berasimtot y = 3.",
        "Contoh: y = 2ˣ + 3 melalui (0; 4) dan berasimtot y = 3, sedangkan y = 2^(x − 2) melalui (2; "
        "1) dan tetap berasimtot y = 0. Latihan: tentukan asimtot dan titik potong sumbu y dari y = "
        "3ˣ − 2.",
        "Pembahasan tidak membahas peregangan yang mengubah asimtot menjadi miring; bentuk itu di "
        "luar keluarga eksponen dasar dan tidak muncul pada latihan.",
        "Subbab ini memakai Subbab A dan pergeseran Bab 7 serta Bab 8.",
        "Menggeser grafik mendatar lalu menyimpulkan asimtotnya ikut bergeser, padahal pergeseran "
        "mendatar tidak mengubah asimtot datar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.5 transformasi fungsi eksponen.",
    ),
    s(
        "Grafik y = log_a x sebagai cermin eksponen",
        "Pembaca mampu menggambar logaritma sebagai hasil pencerminan eksponen terhadap garis y = x, "
        "lalu menyatakan asimtot tegaknya.",
        [
            "Pencerminan terhadap garis y = x",
            "Asimtot tegak x = 0 pada grafik logaritma",
            "Contoh y = log₂ x dan y = ln x",
        ],
        "Grafik y = log_a x adalah cermin grafik y = aˣ terhadap garis y = x, sehingga titik (0, 1) "
        "pada eksponen menjadi titik (1, 0) pada logaritma dan asimtot datar menjadi asimtot tegak x "
        "= 0.",
        "Pertama gambar eksponennya, lalu cerminkan setiap titik terhadap y = x, kemudian tandai "
        "asimtot tegaknya, misalnya 2ˣ melalui (0, 1) sehingga log₂ x melalui (1, 0).",
        "Contoh: y = log₂ x melalui (1; 0), (2; 1), (4; 2) dan berasimtot tegak x = 0, sedangkan y = "
        "ln x melalui (1; 0) dan (e; 1) dengan e ≈ 2,718. Latihan: gambar y = log₃ x dan sebutkan "
        "tiga titik acuan serta asimtotnya.",
        "Pembahasan tidak membahas perubahan basis pada gambar secara rinci; sifat aljabarnya sudah "
        "dibahas di Buku 01 Bab 17 dan tidak diulang.",
        "Subbab ini memakai Subbab A dan pencerminan Bab 13.",
        "Menggambar logaritma untuk x negatif, padahal domainnya hanya x > 0 sehingga asimtot "
        "tegaknya menjadi batas kiri kurva.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "grafik fungsi logaritma.",
    ),
    s(
        "Pergeseran dan peregangan pada grafik logaritma",
        "Pembaca mampu menggeser dan meregangkan grafik logaritma, lalu menyatakan titik potong sumbu "
        "x yang baru.",
        [
            "Bentuk y = log_a(x − h) yang menggeser asimtot tegak",
            "Bentuk y = log_a x + k yang menggeser titik potong sumbu x",
            "Contoh y = ln(x − 1) dan y = 2 ln x",
        ],
        "Mengganti x dengan x − h memindahkan asimtot tegak ke x = h, sedangkan menambah k "
        "memindahkan titik potong sumbu x ke ketinggian k. Peregangan tegak tidak mengubah asimtot "
        "maupun titik potong mendatarnya.",
        "Pertama tentukan asimtot tegaknya dari syarat argumen positif, lalu cari titik potong sumbu "
        "x, kemudian gambar kurvanya, misalnya ln(x − 1) berasimtot x = 1 dan memotong sumbu x di x = "
        "2.",
        "Contoh: y = ln(x − 1) memotong sumbu x di (2; 0) dan berasimtot x = 1, sedangkan y = log₂ x "
        "+ 1 memotong sumbu x di (0,5; 0). Latihan: tentukan asimtot dan titik potong sumbu x dari y "
        "= log₃(x + 2).",
        "Pembahasan tidak membahas nilai mutlak pada argumen logaritma; bentuk ln|x| disinggung pada "
        "Buku 01 Bab 17 dan tidak diulang di sini.",
        "Subbab ini memakai Subbab C dan pergeseran Bab 8.",
        "Menetapkan asimtot tegak pada x = 0 untuk setiap logaritma bergeser, sehingga kurvanya "
        "digambar di tempat yang salah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.3 transformasi logaritma.",
    ),
    s(
        "Kasus batas: domain dan asimtot pada bentuk gabungan",
        "Pembaca mampu menentukan domain dan asimtot pada bentuk gabungan seperti y = ln(x² − 4), "
        "lalu membedakan asimtot dari titik yang hanya tidak termasuk domain.",
        [
            "Domain dari syarat argumen positif pada bentuk kuadrat",
            "Dua asimtot tegak pada bentuk dengan dua titik nol",
            "Contoh y = ln(x² − 4) dan y = ln((x − 1)/(x + 1))",
        ],
        "Bentuk gabungan menuntut penyelesaian pertidaksamaan lebih dahulu agar domainnya diketahui. "
        "Setiap titik batas domain yang tidak termasuk domain menjadi asimtot tegak, sedangkan titik "
        "yang termasuk domain tetapi tidak terdefinisi tidak ada.",
        "Pertama selesaikan pertidaksamaan argumennya, lalu tentukan batas domainnya, kemudian tandai "
        "batas yang tidak termasuk sebagai asimtot tegak, misalnya x² − 4 > 0 memberi x < −2 atau x > "
        "2.",
        "Contoh: y = ln(x² − 4) berdomain (−∞, −2) ∪ (2, ∞) dengan asimtot tegak x = −2 dan x = 2. "
        "Latihan: tentukan domain dan asimtot y = ln((x − 1)/(x + 1)).",
        "Pembahasan tidak membahas titik potong sumbu x pada bentuk gabungan yang memerlukan "
        "penyelesaian persamaan logaritma; bentuk itu diserahkan pada latihan mandiri.",
        "Subbab ini memakai Subbab C dan Bab 3 Subbab A.",
        "Menuliskan domain sebagai seluruh bilangan real karena lupa bahwa argumen logaritma harus "
        "positif.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.5 domain fungsi logaritma "
        "gabungan.",
    ),
)
