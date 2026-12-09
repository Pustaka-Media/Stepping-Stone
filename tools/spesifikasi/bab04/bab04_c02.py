# -*- coding: utf-8 -*-
"""bab04_c02.py — Bab 2 Buku 04: Menghitung Turunan dari Definisi: Fungsi Pangkat dan Fungsi Akar."""

from _umum import bab, s

BAB = bab(
    "Menghitung Turunan dari Definisi: Fungsi Pangkat dan Fungsi Akar",
    "Bab ini mengerjakan definisi limit pada keluarga fungsi yang hasil baginya dapat disederhanakan dengan "
    "aljabar. Pekerjaannya sekaligus menjadi latihan aljabar, karena setiap keluarga menuntut cara "
    "penyederhanaan yang berbeda sebelum limitnya dapat diambil.",
    s(
        "Turunan fungsi pangkat bulat dari definisi limit",
        "Pembaca mampu menurunkan fungsi pangkat bulat dari definisi dengan menguraikan selisih pangkat, lalu "
        "membaca pola hasilnya.",
        [
            "Penguraian (x + h)^n − x^n yang memuat suku h pada setiap bagiannya",
            "Pola hasil n x^{n−1} yang muncul dari definisi",
            "Contoh f(x) = x³ yang memberi f′(x) = 3x²",
        ],
        "Aturan pangkat menyatakan bahwa turunan x^n adalah n x^{n−1}. Dari definisi, hasil ini muncul karena "
        "penguraian selisih pangkat menyisakan satu suku yang memuat h pangkat satu.",
        "Pertama uraikan (x + h)^n, lalu kurangkan x^n sehingga suku tanpa h hilang, kemudian bagi dengan h dan "
        "ambil limitnya, misalnya x³ memberi 3x² + 3xh + h² yang menuju 3x².",
        "Contoh: f(x) = x³ mempunyai f′(x) = 3x² sehingga f′(2) = 12, diperoleh langsung dari definisi tanpa memakai aturan pangkat. Latihan: turunkan f(x) = x⁴ dari definisi.",
        "Pembahasan memakai penguraian binomial secara langsung tanpa menurunkan teorema binomial; teorema itu "
        "dibahas pada Buku 01 dan tidak diulang.",
        "Subbab ini memakai penguraian aljabar Buku 01 Bab 6 dan menjadi dasar Subbab B sampai E.",
        "Menghapus suku-suku yang masih memuat h sebelum membagi dengan h, sehingga hasilnya kehilangan suku "
        "yang seharusnya tersisa.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 turunan fungsi "
        "pangkat dari definisi.",
    ),
    s(
        "Turunan fungsi akar kuadrat lewat perkalian sekawan",
        "Pembaca mampu menurunkan fungsi akar kuadrat dari definisi dengan mengalikan pembilang dan penyebut "
        "dengan bentuk sekawannya.",
        [
            "Perkalian sekawan √(x + h) + √x sebagai cara menghilangkan bentuk 0/0",
            "Hasil 1/(2√x) beserta batas domainnya",
            "Contoh f(x) = √x di x = 4 yang memberi turunan 1/4",
        ],
        "Perkalian sekawan adalah cara mengalikan pembilang dan penyebut hasil bagi dengan bentuk yang sama "
        "tetapi berlawanan tanda, sehingga bentuk akar pada pembilang hilang.",
        "Pertama susun hasil bagi, lalu kalikan dengan sekawannya, kemudian sederhanakan dan ambil limitnya, "
        "misalnya √x memberi 1/(√(x + h) + √x) yang menuju 1/(2√x).",
        "Contoh: f(x) = √x mempunyai f′(x) = 1/(2√x) sehingga f′(4) = 0,25, dan turunannya tidak terdefinisi di "
        "x = 0. Latihan: turunkan f(x) = √(x + 1) dari definisi.",
        "Pembahasan tidak membahas turunan fungsi akar berderajat lain dari definisi; pangkat pecahan ditangani "
        "pada Subbab C dengan cara yang lebih umum.",
        "Subbab ini memakai perkalian sekawan Buku 01 Bab 8 dan menjadi dasar Subbab C.",
        "Mengalikan dengan sekawan pembilang tetapi lupa mengalikan penyebutnya, sehingga nilai hasil baginya "
        "berubah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.3 turunan akar kuadrat dari definisi.",
    ),
    s(
        "Turunan pangkat pecahan dan pangkat negatif dari definisi",
        "Pembaca mampu menurunkan fungsi berpangkat pecahan dan berpangkat negatif dari definisi, lalu "
        "menjelaskan mengapa hasilnya berlaku pada domain yang lebih sempit.",
        [
            "Penulisan ulang pangkat pecahan sebagai akar dan pangkat negatif sebagai kebalikan",
            "Hasil umum n x^{n−1} yang tetap berlaku untuk pangkat pecahan dan negatif",
            "Contoh x^{1/2} dan x^{−1} beserta domain turunannya",
        ],
        "Pangkat pecahan dan pangkat negatif adalah bentuk lain dari fungsi pangkat, sehingga aturan n x^{n−1} "
        "tetap berlaku. Domain turunannya dapat lebih sempit, misalnya pada x = 0 untuk pangkat setengah.",
        "Pertama tulis ulang fungsinya dalam bentuk pangkat, lalu terapkan aturan pangkat dengan hati-hati pada "
        "batas domain, kemudian periksa titik yang hilang, misalnya x^{1/2} memberi (1/2)x^{−1/2}.",
        "Contoh: f(x) = x^{1/3} mempunyai f′(x) = (1/3)x^{−2/3} yang tidak terdefinisi di x = 0, dan f(x) = 1/x "
        "mempunyai f′(x) = −1/x². Latihan: turunkan f(x) = x^{3/2} dan sebutkan domain turunannya.",
        "Pembahasan tidak membuktikan aturan pangkat untuk pangkat tak rasional; bukti umumnya memakai "
        "logaritma dan dibahas pada Bab 9.",
        "Subbab ini memakai aturan pangkat Subbab A dan menjadi bahan Bab 9.",
        "Memakai aturan pangkat tanpa memeriksa domain, sehingga turunan dihitung di titik yang sebenarnya tidak "
        "termasuk domain.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 aturan pangkat untuk pangkat pecahan.",
    ),
    s(
        "Turunan fungsi kebalikan satu per x dari definisi limit",
        "Pembaca mampu menurunkan f(x) = 1/x dari definisi dengan menyatukan penyebut, lalu menjelaskan bentuk "
        "hasilnya.",
        [
            "Penyatuan penyebut sebagai cara menyederhanakan hasil bagi",
            "Hasil −1/x² yang selalu negatif",
            "Contoh f(x) = 1/x di x = 2 yang memberi turunan −0,25",
        ],
        "Fungsi kebalikan adalah fungsi berbentuk 1/x. Turunannya diperoleh dengan menyatukan penyebut hasil "
        "bagi lebih dahulu, sehingga bentuk 0/0 dapat dihilangkan.",
        "Pertama susun hasil bagi 1/(x + h) − 1/x, lalu satukan penyebutnya, kemudian sederhanakan dan ambil "
        "limitnya, misalnya hasilnya −1/(x(x + h)) yang menuju −1/x².",
        "Contoh: f(x) = 1/x mempunyai f′(x) = −1/x² sehingga f′(2) = −0,25, dan nilainya selalu negatif pada "
        "kedua penggal domainnya. Latihan: turunkan f(x) = 1/(x + 1) dari definisi.",
        "Pembahasan tidak mengulang penggolongan titik terlarang yang sudah dibahas pada Buku 06; di sini yang "
        "dibahas hanya bentuk turunannya.",
        "Subbab ini memakai Subbab C dan menjadi bahan pemeriksaan Bab 17.",
        "Menyatukan penyebut tanpa mengubah pembilangnya, sehingga hasil baginya tidak lagi bernilai sama.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 turunan 1/x "
        "dari definisi.",
    ),
    s(
        "Kasus batas: pangkat pecahan yang domainnya menyempit di titik nol",
        "Pembaca mampu menunjukkan fungsi berpangkat pecahan yang turunannya tidak terdefinisi di titik asal "
        "walaupun fungsinya terdefinisi, lalu menjelaskan sebabnya.",
        [
            "Contoh x^{1/3} yang turunannya memuat x^{−2/3}",
            "Sebabnya: garis singgung tegak di titik asal",
            "Perbandingan dengan x^{2/3} yang turunannya juga bermasalah di nol",
        ],
        "Penyempitan domain turunan terjadi ketika pangkat pada turunan menjadi negatif. Pada keadaan itu "
        "turunannya tidak terdefinisi di nol, walaupun fungsi aslinya terdefinisi di sana.",
        "Pertama turunkan dengan aturan pangkat, lalu periksa pangkat pada hasilnya, kemudian tentukan titik yang "
        "hilang, misalnya x^{1/3} memberi pangkat −2/3 yang tidak terdefinisi di 0.",
        "Contoh: f(x) = x^{1/3} mempunyai turunan yang tidak terdefinisi di 0 dan grafiknya bergaris singgung "
        "tegak di sana, sedangkan f(x) = x² terturunkan di semua titik. Latihan: periksa domain turunan "
        "f(x) = x^{1/4}.",
        "Pembahasan berhenti pada penetapan penyempitan; penggolongan bentuk titik tak terturunkan dibahas pada "
        "Bab 11.",
        "Subbab ini menutup Bab 2 dan menyambung Bab 1 Subbab E dengan Bab 11.",
        "Menyimpulkan fungsi tidak terdefinisi di nol karena turunannya tidak ada, padahal fungsinya tetap "
        "terdefinisi di sana.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 domain turunan pangkat pecahan.",
    ),
)
