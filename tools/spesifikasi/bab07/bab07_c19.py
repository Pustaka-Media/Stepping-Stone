# -*- coding: utf-8 -*-
"""bab07_c19.py — Bab 19 Buku 07: Kasus Batas pada Fungsi Invers: Titik Ujung dan Asimtot."""

from _umum import bab, s

BAB = bab(
    "Kasus Batas pada Fungsi Invers: Titik Ujung dan Asimtot",
    "Bab ini membahas perilaku invers di batas domainnya, termasuk asimtot yang mewarisi perilaku ujung "
    "fungsi asal. Karena invers diperoleh dengan menukar peran masukan dan keluaran, jenis asimtot pun "
    "bertukar: asimtot datar menjadi tegak, dan sebaliknya.",
    s(
        "Pertukaran asimtot antara fungsi dan inversnya",
        "Pembaca mampu menjelaskan bahwa asimtot datar fungsi menjadi asimtot tegak pada inversnya, lalu "
        "memakainya untuk menentukan asimtot invers tanpa rumus eksplisit.",
        [
            "Aturan pertukaran: asimtot datar y = c menjadi asimtot tegak x = c",
            "Aturan pertukaran arah sebaliknya: asimtot tegak x = a menjadi asimtot datar y = a",
            "Contoh f(x) = e^x dan inversnya ln x",
        ],
        "Pertukaran asimtot adalah akibat pertukaran peran peubah pada pencerminan terhadap garis y = x. Garis "
        "mendatar menjadi garis tegak, dan garis tegak menjadi garis mendatar.",
        "Pertama catat asimtot fungsi asal, lalu tukar jenisnya dan tukar nilai tetapannya, kemudian periksa "
        "pada grafik inversnya, misalnya e^x berasimtot datar y = 0 sehingga ln x berasimtot tegak x = 0.",
        "Contoh: f(x) = 1/x berasimtot tegak x = 0 dan datar y = 0, dan inversnya juga 1/x sehingga asimtotnya "
        "sama; f(x) = e^x memberi ln x dengan asimtot tegak x = 0. Latihan: tentukan asimtot invers "
        "f(x) = 1/(x − 2).",
        "Pembahasan tidak membahas asimtot miring secara rinci; asimtot miring fungsi rasional sudah dibahas "
        "pada Buku 06 Bab 7 dan pada inversnya hanya bertukar jenis dengan pola yang sama.",
        "Subbab ini memakai asimtot Buku 06 Bab 6 dan Bab 8, lalu menjadi dasar Subbab B sampai E.",
        "Menukar nilai asimtot tanpa menukar jenisnya, sehingga invers fungsi eksponensial dikira berasimtot "
        "datar juga.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 asimtot fungsi "
        "invers.",
    ),
    s(
        "Perilaku invers di titik ujung domain",
        "Pembaca mampu menentukan perilaku invers di titik ujung domainnya, lalu menjelaskan mengapa di sana "
        "turunannya tidak berhingga.",
        [
            "Titik ujung domain fungsi asal menjadi titik ujung daerah hasil invers",
            "Turunan invers yang menuju tak hingga di titik ujung itu",
            "Contoh f(x) = x² pada [0, ∞) dan inversnya √x di x = 0",
        ],
        "Titik ujung domain adalah batas tempat fungsi berhenti terdefinisi. Pada inversnya, titik itu menjadi "
        "batas daerah hasil, dan turunannya di sana tidak berhingga karena kemiringan asal bernilai nol.",
        "Pertama tentukan titik ujung domain fungsi asal, lalu periksa kemiringan fungsi di titik itu, kemudian "
        "simpulkan perilaku inversnya, misalnya x² pada [0, ∞) berkemiringan nol di 0 sehingga √x bergaris "
        "singgung tegak di 0.",
        "Contoh: invers x² pada [0, ∞), yaitu √x, mempunyai turunan 1/(2√x) yang menuju tak hingga ketika x "
        "menuju 0. Latihan: tentukan perilaku invers f(x) = x⁴ pada [0, ∞) di titik asal.",
        "Pembahasan berhenti pada penetapan perilaku; penggambaran grafiknya mengikuti kaidah Buku 06 dan tidak "
        "diulang di sini.",
        "Subbab ini memakai Subbab A dan Bab 9 Subbab D, lalu menjadi bahan pemeriksaan Subbab D.",
        "Menyimpulkan invers tidak terdefinisi di titik ujung karena turunannya tak hingga, padahal nilainya "
        "tetap ada di sana.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 perilaku invers di titik ujung domain.",
    ),
    s(
        "Invers fungsi yang mempunyai asimtot tegak",
        "Pembaca mampu menentukan asimtot datar invers dari fungsi yang mempunyai asimtot tegak, lalu "
        "memeriksa hasilnya melalui nilai fungsi di sekitar titik itu.",
        [
            "Asimtot tegak x = a pada f menjadi asimtot datar y = a pada f⁻¹",
            "Pemeriksaan melalui nilai f di dekat a",
            "Contoh f(x) = 1/(x − 2) dan inversnya",
        ],
        "Invers fungsi berasimtot tegak mempunyai asimtot datar pada nilai a yang menjadi letak asimtot tegak "
        "itu. Nilai a muncul sebagai batas daerah hasil fungsi asal, sehingga menjadi batas domain inversnya.",
        "Pertama catat asimtot tegak fungsi asal, lalu tentukan batas daerah hasilnya, kemudian tuliskan asimtot "
        "datar inversnya, misalnya f(x) = 1/(x − 2) berasimtot tegak x = 2 sehingga inversnya berasimtot datar "
        "y = 2.",
        "Contoh: f(x) = 1/(x − 2) mempunyai invers f⁻¹(x) = 2 + 1/x yang berasimtot tegak x = 0 dan datar y = 2. "
        "Latihan: tentukan asimtot invers f(x) = 3/(x + 1).",
        "Pembahasan tidak mengulang penentuan asimtot tegak fungsi rasional yang sudah dibahas pada Buku 06 Bab "
        "8; di sini hanya pertukaran jenisnya yang dibahas.",
        "Subbab ini memakai pola Subbab A pada kasus yang konkret dan menjadi bahan Subbab D.",
        "Menuliskan asimtot datar invers sebagai y = 0, padahal tingginya ditentukan letak asimtot tegak fungsi "
        "asal.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §0.3 asimtot fungsi invers rasional.",
    ),
    s(
        "Menyusun sketsa invers dari sketsa fungsi",
        "Pembaca mampu menyusun sketsa invers hanya dengan mencerminkan sketsa fungsi dan menandai asimtot serta "
        "titik ujungnya.",
        [
            "Pencerminan seluruh ciri: titik potong, asimtot, dan titik ujung",
            "Pemeriksaan hasil melalui pertukaran koordinat beberapa titik",
            "Contoh sketsa invers f(x) = e^x dan f(x) = x² pada [0, ∞)",
        ],
        "Sketsa invers adalah gambar yang diperoleh dengan mencerminkan sketsa fungsi terhadap garis y = x. "
        "Setiap ciri ikut tercermin, termasuk asimtot yang bertukar jenis dan titik ujung yang bertukar peran.",
        "Pertama tandai ciri pada sketsa fungsi, lalu cerminkan setiap ciri terhadap y = x, kemudian periksa "
        "beberapa titik dengan menukar koordinatnya, misalnya e^x dengan asimtot y = 0 menjadi ln x dengan "
        "asimtot x = 0.",
        "Contoh: sketsa ln x diperoleh dari sketsa e^x dengan menukar sumbu; titik (0, 1) menjadi (1, 0) dan "
        "asimtot y = 0 menjadi x = 0. Latihan: susun sketsa invers f(x) = x² pada [0, ∞).",
        "Pembahasan tidak mengulang pencerminan grafik yang sudah dibahas pada Buku 02; di sini pencerminan "
        "dipakai sebagai cara menyusun sketsa invers.",
        "Subbab ini memakai sifat cermin Bab 2 Subbab C dan menjadi bahan pemeriksaan Bab 21.",
        "Mencerminkan kurva terhadap sumbu yang salah, sehingga sketsa inversnya menjadi gambar fungsi yang "
        "berbeda sama sekali.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 sketsa invers "
        "melalui pencerminan.",
    ),
    s(
        "Kasus batas: invers yang domainnya terbatas oleh asimtot",
        "Pembaca mampu menunjukkan invers yang domainnya dibatasi oleh asimtot fungsi asal, lalu menjelaskan "
        "akibatnya pada pemakaian rumus turunannya.",
        [
            "Contoh ln x yang berdomain x > 0 karena asimtot tegak f(x) = e^x tidak ada",
            "Contoh arctan yang berdomain seluruh bilangan walaupun daerah hasilnya terbatas",
            "Pemeriksaan domain sebelum memakai rumus turunan invers",
        ],
        "Domain terbatas oleh asimtot adalah keadaan ketika daerah hasil fungsi asal hanya mencakup sebagian "
        "bilangan. Pada keadaan itu inversnya hanya terdefinisi pada bagian itu, dan rumus turunannya pun "
        "demikian.",
        "Pertama tentukan daerah hasil fungsi asal, lalu tetapkan domain inversnya, kemudian periksa pemakaian "
        "rumusnya, misalnya e^x berdaerah hasil (0, ∞) sehingga ln x berdomain (0, ∞).",
        "Contoh: ln x hanya terdefinisi untuk x > 0, sedangkan arctan terdefinisi untuk semua x walaupun daerah "
        "hasilnya terbatas pada (−π/2, π/2). Latihan: tentukan domain invers f(x) = 2^x.",
        "Pembahasan berhenti pada penetapan domain; pemakaian rumus di luar domain itu tetap salah dan tidak "
        "diberi pengecualian.",
        "Subbab ini menutup Bab 19 dan menyiapkan aplikasi terpadu Bab 20.",
        "Memakai rumus turunan invers di luar domainnya, sehingga hasilnya berupa akar atau logaritma dari "
        "bilangan yang tidak sah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.4 domain invers yang dibatasi daerah hasil.",
    ),
)
