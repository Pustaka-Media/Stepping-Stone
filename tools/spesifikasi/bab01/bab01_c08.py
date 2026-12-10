# -*- coding: utf-8 -*-
"""bab01_c08.py — Bab 8 Buku 01: Geometri koordinat: jarak, kemiringan, dan persamaan garis."""

from _umum import bab, s

BAB = bab(
    "Geometri koordinat: jarak, kemiringan, dan persamaan garis",
    "Alat koordinat bidang disusun di sini, yaitu jarak dan titik tengah, kemiringan sebagai "
    "rasio perubahan, serta tiga bentuk persamaan garis beserta konversinya, dan pembaca mampu "
    "menghitung jarak dua titik, menentukan kemiringan dari dua titik atau dari persamaan, "
    "menuliskan persamaan garis dalam tiga bentuk, dan menguji kesejajaran maupun ketegaklurusan, "
    "dan kurva tidak dibahas, dan kemiringan garis ditempatkan sebagai pendahulu konsep turunan, "
    "bukan sebagai turunannya. Tanpa kurva; kemiringan garis ditempatkan sebagai pendahulu "
    "turunan, bukan sebagai turunannya. Irisan kerucut dikerjakan pada Bab 9 dan Bab 10.",
    s(
        "Jarak Euclidean dan titik tengah ruas garis",
        "Pembaca dapat menghitung jarak dua titik pada bidang koordinat dan menentukan koordinat "
        "titik tengah sebuah ruas garis dari kedua ujungnya.",
        [
            "Rumus jarak yang berasal dari teorema Pythagoras",
            "Rumus titik tengah",
            "Jarak titik ke sumbu koordinat",
            "Penerapan pada segitiga untuk menguji sifat sama kaki",
        ],
        "Jarak Euclidean antara dua titik adalah panjang ruas garis lurus yang menghubungkannya. "
        "Titik tengah adalah titik pada ruas garis yang berjarak sama dari kedua ujungnya. Titik "
        "A(x₁, y₁) dan B(x₂, y₂); Δx = x₂ − x₁ serta Δy = y₂ − y₁; titik tengah M((x₁ + x₂)/2, (y₁ + "
        "y₂)/2).",
        "Jarak |AB| = √((x₂ − x₁)² + (y₂ − y₁)²), sedangkan titik tengah diperoleh dengan "
        "merata-ratakan setiap koordinat secara terpisah.",
        "Contoh: Jarak A(1, 2) ke B(4, 6) adalah √(3² + 4²) = √25 = 5, dan titik tengah ruas AB "
        "adalah M(5/2, 4) yang berjarak 2,5 satuan dari masing-masing ujung secara mendatar. Latihan: "
        "tentukan jarak dan titik tengah A(−1, 2) dan B(3, 5).",
        "Penurunan ringkas rumus jarak lewat teorema Pythagoras diikuti tiga contoh hitung yang "
        "hasilnya disederhanakan ke bentuk akar paling ringkas. Bidang dianggap Euclidean datar "
        "dengan sumbu yang saling tegak lurus dan berskala sama; jarak selalu tidak negatif dan tidak "
        "bergantung urutan titik.",
        "Bab 1 buku ini menyediakan garis bilangan satu dimensi yang menjadi dasar Δx, dan panjang "
        "kurva yang bukan ruas garis dihitung ulang di Buku 13 Bab 5.",
        "Mengurangkan koordinat x dengan y secara silang; melupakan pengkuadratan sehingga selisih "
        "negatif membuat akar tidak terdefinisi; menghitung titik tengah sebagai selisih koordinat "
        "dibagi dua.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.6 pertidaksamaan nilai mutlak.",
    ),
    s(
        "Kemiringan sebagai Δy/Δx dan makna arah garis",
        "Pembaca memahami kemiringan sebagai rasio perubahan tegak terhadap perubahan mendatar serta "
        "dapat menafsirkan tanda dan besar nilainya.",
        [
            "Definisi m = Δy/Δx",
            "Kemiringan positif, negatif, nol, dan tak terdefinisi",
            "Perhitungan dari dua titik dan dari persamaan",
            "Makna kemiringan sebagai laju perubahan rata-rata",
        ],
        "Kemiringan adalah perbandingan perubahan nilai y terhadap perubahan nilai x antara dua titik "
        "pada sebuah garis. Laju perubahan rata-rata adalah sebutan kemiringan ketika x dan y "
        "mewakili besaran fisis. m untuk kemiringan; m = (y₂ − y₁)/(x₂ − x₁) dengan syarat x₁ ≠ x₂; m "
        "= 0 untuk garis datar; garis tegak tidak memiliki kemiringan yang terdefinisi.",
        "Ambil dua titik berbeda pada garis, hitung selisih y dibagi selisih x, lalu periksa "
        "konsistensinya memakai pasangan titik lain pada garis yang sama.",
        "Contoh: Garis melalui (−1, 3) dan (2, −3) memiliki m = (−3 − 3)/(2 − (−1)) = −6/3 = −2, "
        "sehingga setiap x bertambah satu satuan nilai y berkurang dua satuan. Latihan: tentukan "
        "kemiringan garis melalui (2, −1) dan (5, 8).",
        "Penafsiran geometris disertai contoh numerik dan penjelasan mengapa kemiringan tidak "
        "bergantung pada pasangan titik yang dipilih di garis yang sama. Kedua titik harus berbeda "
        "dan tidak segaris tegak; konsep ini hanya berlaku untuk garis lurus karena kemiringan kurva "
        "berubah dari titik ke titik.",
        "Bab 23 buku ini memakai rasio yang sama sebagai hasil bagi beda hingga, dan kemiringan garis "
        "sekan menjadi pendahulu langsung garis singgung di Buku 04 Bab 1.",
        "Membalik urutan menjadi Δx/Δy; menghitung (y₂ − y₁)/(x₁ − x₂) sehingga tandanya berlawanan; "
        "menyimpulkan kemiringan nol berarti garisnya tidak ada.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.6 pertidaksamaan nilai mutlak.",
    ),
    s(
        "Bentuk titik-gradien, kemiringan-iris, dan umum beserta konversinya",
        "Pembaca dapat menuliskan persamaan garis dalam tiga bentuk baku serta mengubah satu bentuk "
        "ke bentuk lain tanpa kehilangan informasi apa pun.",
        [
            "Bentuk y − y₁ = m(x − x₁)",
            "Bentuk y = mx + b",
            "Bentuk umum Ax + By + C = 0",
            "Konversi antarbentuk",
            "Penyusunan persamaan dari dua titik yang diketahui",
        ],
        "Irisan y adalah nilai y ketika x = 0, yaitu ordinat titik potong garis dengan sumbu tegak. "
        "Bentuk umum menuliskan persamaan garis sebagai kombinasi linear x, y, dan konstanta. m untuk "
        "kemiringan; b untuk irisan y; A, B, C untuk koefisien bentuk umum dengan syarat A dan B "
        "tidak keduanya nol; kemiringan bentuk umum m = −A/B bila B ≠ 0.",
        "Dari dua titik hitung m lalu substitusi ke y − y₁ = m(x − x₁); untuk bentuk umum pindahkan "
        "seluruh suku ke satu ruas sehingga tersusun Ax + By + C = 0.",
        "Contoh: Garis melalui (1, 2) dengan m = 3 ditulis y − 2 = 3(x − 1), lalu menjadi y = 3x − 1 "
        "dan akhirnya 3x − y − 1 = 0 dengan irisan y bernilai −1. Latihan: tuliskan persamaan garis "
        "melalui (2, 1) dengan kemiringan −3 dalam tiga bentuk.",
        "Setiap bentuk diturunkan dari bentuk lain lewat manipulasi aljabar, disertai tiga contoh "
        "konversi yang dikerjakan dua arah. Bentuk kemiringan-iris tidak dapat mewakili garis tegak; "
        "garis tegak ditulis x = k dan hanya tertampung dalam bentuk umum dengan koefisien B = 0.",
        "Bab 9 buku ini memakai teknik melengkapkan kuadrat untuk mengubah bentuk umum kurva menjadi "
        "bentuk standar, dan persamaan garis singgung kurva diturunkan di Buku 04 Bab 4.",
        "Menulis bentuk umum dengan tanda C yang terbalik; memaksakan bentuk kemiringan-iris untuk "
        "garis tegak; mengira b selalu positif karena letaknya setelah tanda sama dengan.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.6 pertidaksamaan nilai mutlak.",
    ),
    s(
        "Syarat sejajar dan tegak lurus dua garis",
        "Pembaca dapat menguji kesejajaran dan ketegaklurusan dua garis dari kemiringannya serta "
        "menyusun persamaan garis baru yang memenuhi syarat tersebut.",
        [
            "Syarat sejajar m₁ = m₂ dengan irisan berbeda",
            "Syarat tegak lurus m₁m₂ = −1",
            "Pasangan garis tegak dan datar yang tetap saling tegak lurus",
            "Penyusunan persamaan garis melalui satu titik",
        ],
        "Dua garis sejajar tidak berpotongan dan memiliki kemiringan yang sama. Dua garis tegak lurus "
        "berpotongan membentuk sudut siku-siku dan hasil kali kemiringannya bernilai −1. m₁ dan m₂ "
        "untuk kemiringan dua garis; syarat sejajar m₁ = m₂ dengan b₁ ≠ b₂; syarat tegak lurus m₂ = "
        "−1/m₁ dengan m₁ ≠ 0.",
        "Untuk garis melalui (x₁, y₁) yang sejajar garis bergradien m, pakai y − y₁ = m(x − x₁); "
        "untuk yang tegak lurus, ganti m dengan −1/m lalu terapkan bentuk yang sama.",
        "Contoh: Garis melalui (2, 5) yang tegak lurus y = 4x + 1 memiliki m = −1/4 sehingga "
        "persamaannya y − 5 = −1/4(x − 2) atau y = −x/4 + 11/2. Latihan: tentukan persamaan garis "
        "melalui (1, 2) yang sejajar dan yang tegak lurus y = 3x − 1.",
        "Kedua syarat dibenarkan lewat pengertian kemiringan, lalu dipakai pada tiga contoh "
        "penyusunan persamaan garis yang berbeda syaratnya. Syarat hasil kali −1 tidak berlaku bila "
        "salah satu garis tegak; pasangan garis tegak dan garis datar tetap saling tegak lurus walau "
        "salah satu kemiringannya tak terdefinisi.",
        "Bab 10 buku ini memakai garis bantu hiperbola yang kemiringannya ±b/a, dan garis normal "
        "sebagai garis yang tegak lurus garis singgung dibahas di Buku 04 Bab 4.",
        "Menyimpulkan dua garis sejajar hanya karena irisannya sama; memakai m₁ + m₂ = −1 sebagai "
        "syarat tegak lurus; lupa menangani kasus garis tegak secara terpisah.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.6 pertidaksamaan nilai mutlak.",
    ),
    s(
        "Kasus batas: garis vertikal dan kemiringan tak terdefinisi",
        "Pembaca dapat mengenali garis tegak sebagai kasus yang tidak tertampung bentuk "
        "kemiringan-iris lalu menanganinya lewat bentuk umum persamaan garis.",
        [
            "Persamaan x = k",
            "Pembagian oleh nol pada perhitungan kemiringan",
            "Perbedaan garis tegak dari garis yang tidak memotong sumbu y",
            "Domain dan range garis tegak",
        ],
        "Garis tegak adalah himpunan titik yang absisnya sama. Kemiringan tak terdefinisi berarti "
        "hasil bagi Δy/Δx tidak bermakna karena penyebutnya Δx bernilai nol. x = k dengan k ∈ ℝ; "
        "kondisi Δx = 0 sebagai penyebab; bentuk umum 1 · x + 0 · y − k = 0 yang mampu menampung "
        "garis tegak.",
        "Bila dua titik memiliki x₁ = x₂, jangan menghitung kemiringan; tulis langsung persamaan x = "
        "x₁ dan nyatakan bahwa bentuk kemiringan-iris tidak tersedia untuk kasus ini.",
        "Contoh: Garis melalui (3, −1) dan (3, 7) memiliki Δx = 0 sehingga kemiringannya tak "
        "terdefinisi dan persamaannya x = 3, bukan y = 3 maupun y = 0. Latihan: jelaskan mengapa "
        "kemiringan garis x = 4 tidak terdefinisi.",
        "Diagnosis pembagian oleh nol disertai tiga contoh, lalu penulisan ulang persamaan ke dalam "
        "bentuk umum yang tetap sah. Garis tegak bukan fungsi karena satu absis dipasangkan dengan "
        "banyak ordinat; pemeriksaan ini menjadi dasar uji garis vertikal yang dibahas terpisah pada "
        "Bab 12.",
        "Bab 11 buku ini membutuhkan kasus ini untuk menjelaskan domain sebuah pemetaan, Bab 12 "
        "memakainya sebagai dasar uji garis vertikal, dan garis singgung tegak pada kurva muncul di "
        "Buku 07 Bab 3.",
        "Menulis kemiringan garis tegak sebagai 0; menuliskan persamaan x = 3 menjadi y = 3; "
        "menyimpulkan garis tanpa kemiringan berarti tidak memiliki persamaan.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.6 pertidaksamaan nilai mutlak.",
    ),
)
