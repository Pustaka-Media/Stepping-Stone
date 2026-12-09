# -*- coding: utf-8 -*-
"""bab02_c03.py — Bab 3 Buku 02: Membaca domain dan range langsung dari grafik."""

from _umum import bab, s

BAB = bab(
    "Membaca domain dan range langsung dari grafik",
    "Domain dan range dibaca sebagai bayangan sebuah kurva pada sumbu masukan dan pada sumbu "
    "keluaran, sehingga keduanya dapat dinyatakan dalam notasi selang tanpa menyelesaikan "
    "pertidaksamaan apa pun, dan pembaca dilatih membedakan ujung yang diikutkan dari ujung yang "
    "ditinggalkan, menjelaskan mengapa sebagian nilai tidak tercapai, dan mengenali kurva yang "
    "domainnya berupa gabungan dua selang terpisah, dan yang digarap hanyalah pembacaan dari "
    "gambar, bukan penentuan domain dari sebuah aturan aljabar. Domain alami dari aturan aljabar "
    "tuntas di Buku 01 Bab 11; domain pecahan aljabar tuntas di Buku 01 Bab 7.",
    s(
        "Domain sebagai bayangan sebuah kurva pada sumbu masukan",
        "Menetapkan bahwa domain sebuah fungsi dapat dibaca sebagai bayangan kurvanya pada sumbu "
        "masukan, sehingga pembaca dapat menyatakannya dalam notasi selang tanpa menyelesaikan "
        "pertidaksamaan apa pun",
        [
            "Bayangan sebuah kurva pada sumbu masukan",
            "Cara menyatakan bayangan itu sebagai selang atau gabungan selang",
            "Kedudukan ujung yang diikutkan dan yang tidak",
            "Pemeriksaan ulang domain hasil bacaan terhadap aturan fungsinya",
        ],
        "Bayangan pada sumbu masukan adalah himpunan nilai masukan yang benar-benar dipakai oleh "
        "titik-titik kurva; domain hasil bacaan adalah bayangan itu yang dinyatakan sebagai selang; "
        "ujung yang diikutkan adalah ujung selang yang titiknya ada pada kurva. domain ditulis dalam "
        "notasi selang dengan kurung siku untuk ujung yang diikutkan dan kurung lengkung untuk ujung "
        "yang tidak, gabungan dua selang ditulis dengan kata atau, dan bayangan pada sumbu masukan "
        "ditandai dengan menyebut titik paling kiri dan paling kanan pada kurva.",
        "Pertama cari titik paling kiri dan titik paling kanan pada kurva yang digambar, lalu baca "
        "masukan pada kedua titik itu sebagai kedua ujung domainnya, kemudian periksa apakah kedua "
        "ujung itu termasuk kurva sehingga domainnya memenuhi a ≤ x ≤ b untuk setiap titik pada "
        "kurva, selanjutnya tuliskan domainnya sebagai selang dengan jenis kurung yang sesuai yaitu "
        "[a; b] bila kedua ujungnya termasuk atau (a; b) bila keduanya tidak termasuk, dan uji ulang "
        "dengan memilih satu nilai di dalam selang lalu memastikan kurvanya memiliki titik pada nilai "
        "itu",
        "Contoh: Contoh pertama membaca sebuah kurva yang titik paling kirinya berada di x = −2 dan "
        "paling kanannya di x = 4 dengan kedua ujungnya termasuk sehingga domainnya [−2; 4] dan "
        "panjang rentangnya 6; contoh kedua membaca kurva f(x) = 1/x untuk x pada selang [1; 4] yang "
        "titik paling kirinya di x = 1 dengan nilai 1 dan paling kanannya di x = 4 dengan nilai 0,25 "
        "sehingga domain bacaannya [1; 4] dan bukan seluruh bilangan positif. Latihan: tentukan "
        "domain kurva yang titik paling kirinya (−3, 1) dan paling kanannya (5, 2) dengan kedua ujung "
        "termasuk.",
        "Pembacaan domain dikerjakan sampai pembaca dapat menuliskannya dalam notasi selang, tanpa "
        "menurunkan domain alami dari sebuah aturan aljabar. Kurva yang dibaca dianggap sudah "
        "menggambarkan seluruh domain fungsinya dan tidak terpotong oleh tepi gambar, dan penentuan "
        "domain alami dari sebuah aturan aljabar beserta syarat penyebut dan akarnya tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 11.",
        "Ujung selang yang jenisnya ditentukan di sini dibedakan lebih rinci pada Subbab C di bab "
        "ini, sedangkan penentuan domain alami dari sebuah aturan aljabar beserta syarat penyebut dan "
        "akarnya dijelaskan di Buku 01 Bab 11",
        "Menyatakan domain dari tepi gambar dan bukan dari ujung kurva sehingga domainnya terlalu "
        "lebar; menuliskan ujung yang tidak termasuk dengan kurung siku karena tidak memeriksa "
        "tandanya; menerima sebuah domain hasil bacaan tanpa mengujinya pada satu nilai di dalam "
        "selang itu",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "domain dan range dari grafik.",
    ),
    s(
        "Range sebagai bayangan sebuah kurva pada sumbu keluaran",
        "Menetapkan bahwa range sebuah fungsi dapat dibaca sebagai bayangan kurvanya pada sumbu "
        "keluaran, sehingga pembaca dapat menyebut nilai keluaran yang benar-benar tercapai dan yang "
        "tidak",
        [
            "Bayangan sebuah kurva pada sumbu keluaran",
            "Cara menemukannya dari titik tertinggi dan terendah",
            "Beda range dari domain pada kurva yang sama",
            "Pemeriksaan ulang range hasil bacaan terhadap aturan fungsinya",
        ],
        "Bayangan pada sumbu keluaran adalah himpunan nilai keluaran yang benar-benar dicapai oleh "
        "titik-titik kurva; titik tertinggi dan terendah adalah titik yang menentukan kedua ujung "
        "range pada sebuah kurva yang tidak memotong dirinya sendiri; range hasil bacaan adalah "
        "bayangan itu yang dinyatakan sebagai selang. range ditulis dalam notasi selang dengan jenis "
        "kurung yang sama aturannya seperti pada domain, titik tertinggi dan terendah ditulis sebagai "
        "pasangan (x, y), dan bayangan pada sumbu keluaran ditandai dengan menyebut nilai keluaran "
        "terkecil dan terbesar.",
        "Pertama cari titik terendah dan titik tertinggi pada kurva yang digambar, lalu baca keluaran "
        "pada kedua titik itu sebagai kedua ujung range-nya, kemudian periksa apakah kedua ujung itu "
        "benar-benar dicapai oleh sebuah titik pada kurva sehingga range-nya memenuhi keluaran "
        "terkecil ≤ f(x) ≤ keluaran terbesar, selanjutnya tuliskan range-nya sebagai selang dengan "
        "jenis kurung yang sesuai, dan uji ulang dengan memilih satu nilai di dalam selang lalu "
        "memastikan ada titik pada kurva yang keluarannya sebesar nilai itu",
        "Contoh: Contoh pertama membaca kurva f(x) = x² − 1 untuk x pada selang [−2; 2] yang titik "
        "terendahnya (0, −1) dan titik tertingginya (−2, 3) serta (2, 3) sehingga range-nya [−1; 3]; "
        "contoh kedua memperlihatkan bahwa domain dan range tidak harus sama dengan membaca kurva "
        "yang sama yang domainnya [−2; 2] sedangkan range-nya [−1; 3] walaupun kedua selang itu "
        "berasal dari satu gambar. Latihan: tentukan range kurva f(x) = x² + 2 pada selang [−1, 3].",
        "Pembacaan range dikerjakan sampai pembaca dapat menuliskannya dalam notasi selang, tanpa "
        "menurunkan range secara aljabar dari sebuah aturan. Kurva yang dibaca dianggap digambar "
        "sampai titik tertinggi dan terendahnya terlihat, dan penelaahan ujung kurva secara aljabar "
        "yang dapat memperlihatkan nilai yang tidak tampak pada gambar tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 20.",
        "Domain yang dibaca berdampingan dengan range ini ditentukan pada Subbab A di bab ini, "
        "sedangkan penelaahan ujung kurva yang dapat memperlihatkan nilai tidak tampak pada gambar "
        "digarap di Buku 01 Bab 20",
        "Membaca range dari titik paling kiri dan paling kanan sehingga yang diperoleh justru "
        "domainnya; menyatakan sebuah nilai sebagai anggota range padahal tidak ada titik kurva yang "
        "mencapainya; menganggap range selalu berupa satu selang padahal sebuah kurva dapat "
        "mencapainya dalam dua selang terpisah",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "domain dan range dari grafik.",
    ),
    s(
        "Ujung terbuka dan ujung tertutup pada pembacaan sebuah selang",
        "Membedakan ujung selang yang diikutkan dari ujung yang tidak diikutkan pada sebuah hasil "
        "bacaan, sebab beda satu titik ujung mengubah domain dan range yang dinyatakan",
        [
            "Tanda sebuah titik ujung termasuk kurva atau tidak",
            "Akibat perbedaan itu pada notasi selang",
            "Contoh dua selang yang hampir sama namun berbeda keanggotaannya",
            "Cara memeriksa ulang jenis kurung yang dipilih",
        ],
        "Ujung yang diikutkan adalah ujung selang yang titiknya benar-benar ada pada kurva; ujung "
        "yang tidak diikutkan adalah ujung yang didekati oleh kurva namun tidak dicapai; notasi "
        "selang adalah cara menuliskan sebuah rentang dengan menyebut kedua ujungnya dan jenis "
        "keanggotaannya. ujung yang diikutkan ditulis dengan kurung siku seperti [a; b], ujung yang "
        "tidak diikutkan ditulis dengan kurung lengkung seperti (a; b), dan selang campuran ditulis "
        "seperti (a; b] atau [a; b) sesuai ujung mana yang termasuk.",
        "Pertama tentukan kedua ujung selang yang akan dinyatakan, lalu periksa satu per satu apakah "
        "titik pada ujung itu benar-benar ada pada kurva, kemudian pilih kurung siku untuk ujung yang "
        "titiknya ada sehingga x = a termasuk dan kurung lengkung untuk ujung yang titiknya tidak ada "
        "sehingga x = b tidak termasuk, selanjutnya tuliskan selangnya sebagai [a; b], (a; b), [a; "
        "b), atau (a; b] sesuai hasil pemeriksaan, dan uji ulang dengan memasukkan nilai ujung itu ke "
        "aturan fungsinya bila aturannya diketahui",
        "Contoh: Contoh pertama membandingkan kurva f(x) = x² − 1 untuk x pada selang [0; 4] yang "
        "mencapai nilai −1 di x = 0 sehingga range-nya [−1; 15] dengan kurva yang sama untuk x pada "
        "selang (0; 4] yang tidak memuat x = 0 sehingga range-nya (−1; 15]; contoh kedua menunjukkan "
        "bahwa beda satu titik ujung itu mengubah jenis kurung pada kedua selang walaupun bentuk "
        "kurvanya tidak berubah sama sekali. Latihan: bandingkan range f(x) = x² pada [0, 3] dengan "
        "range-nya pada [−3, 3].",
        "Pembedaan dikerjakan sampai pembaca dapat memilih jenis kurung yang benar untuk kedua ujung "
        "sebuah selang, tanpa membahas notasi himpunan yang lebih umum. Tanda keanggotaan ujung "
        "dianggap terlihat pada gambar yang dibaca, dan notasi interval beserta operasi pada interval "
        "secara aljabar tidak dibahas di sini karena tuntas di: Buku 01 Bab 2.",
        "Domain dan range yang ujungnya dibedakan di sini dibaca pada Subbab A dan Subbab B di bab "
        "ini, sedangkan notasi interval beserta operasi pada interval secara aljabar dijelaskan di "
        "Buku 01 Bab 2",
        "Memakai kurung siku untuk setiap ujung karena lebih mudah ditulis tanpa memeriksa "
        "keanggotaannya; menganggap sebuah selang buka dan sebuah selang tutup menyatakan hal yang "
        "sama karena panjang keduanya sama; memeriksa keanggotaan ujung pada satu selang saja lalu "
        "menyalin hasilnya ke selang yang lain",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "domain dan range dari grafik.",
    ),
    s(
        "Nilai yang tidak tercapai beserta alasan geometrinya",
        "Menjelaskan mengapa sebagian nilai tidak tercapai oleh sebuah fungsi dengan menunjuk alasan "
        "geometrinya, sehingga pembaca tidak menyangka setiap nilai di dalam sebuah rentang pasti "
        "dicapai",
        [
            "Nilai yang tidak tercapai pada sebuah kurva beserta letaknya",
            "Alasan geometris berupa celah atau loncatan pada kurva",
            "Cara menyatakan nilai yang tidak tercapai itu di dalam notasi range",
            "Pemeriksaan ulang dengan mencoba mencapai nilai tersebut",
        ],
        "Nilai yang tidak tercapai adalah sebuah bilangan yang tidak menjadi keluaran dari masukan "
        "mana pun di dalam domain; celah pada kurva adalah bagian sumbu keluaran yang tidak dipotong "
        "oleh kurva; alasan geometris adalah keterangan yang menunjuk bagian kurva yang menyebabkan "
        "celah itu. nilai yang tidak tercapai dinyatakan dengan mengeluarkannya dari range, celah "
        "pada sumbu keluaran ditandai dengan menyebut kedua ujung celahnya, dan pemeriksaan dilakukan "
        "dengan mencoba menyelesaikan f(x) = nilai itu untuk x di dalam domain.",
        "Pertama baca range dari kurva lalu sebut selang nilai keluaran yang tampak, kemudian "
        "telusuri sumbu keluaran untuk mencari bagian yang tidak dipotong oleh kurva, selanjutnya "
        "bila ada celah nyatakan kedua ujungnya dan keluarkan nilai-nilai di dalamnya dari range, "
        "lalu uji ulang dengan mencoba mencari masukan x sehingga f(x) sama dengan sebuah nilai di "
        "dalam celah itu, dan simpulkan nilai tersebut tidak tercapai bila pencarian itu tidak "
        "menghasilkan x di dalam domain",
        "Contoh: Contoh pertama membaca kurva f(x) = 1/x untuk x pada selang [1; 4] yang keluarannya "
        "1 di x = 1, 0,5 di x = 2, dan 0,25 di x = 4 sehingga range-nya [0,25; 1] dan setiap nilai di "
        "luar selang itu tidak tercapai; contoh kedua menunjukkan nilai 2 yang tidak tercapai pada "
        "kurva yang sama karena persamaan 1/x = 2 memberi x = 0,5 yang berada di luar domain [1; 4] "
        "yang sedang ditinjau. Latihan: tentukan range f(x) = 2/x untuk x pada selang [1, 4].",
        "Penjelasan dikerjakan sampai pembaca dapat menyebut nilai yang tidak tercapai beserta alasan "
        "geometrinya, tanpa membahas klasifikasi keterputusan secara formal. Kurva yang dibaca "
        "dianggap digambar lengkap pada rentang yang ditinjau, dan domain sebuah pecahan aljabar "
        "beserta syarat penyebutnya tidak nol tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.",
        "Range yang di dalamnya dicari celah ini dibaca pada Subbab B di bab ini, sedangkan domain "
        "sebuah pecahan aljabar beserta syarat penyebutnya tidak nol dijelaskan di Buku 01 Bab 7",
        "Menyatakan range sebagai seluruh bilangan di antara dua ujung tanpa memeriksa apakah ada "
        "celah di antaranya; menyebut sebuah nilai tidak tercapai tanpa mencoba mencari masukan yang "
        "menghasilkannya; mengira celah pada sebuah gambar selalu berarti celah pada fungsinya "
        "padahal gambar itu mungkin terpotong tepi kertas",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "domain dan range dari grafik.",
    ),
    s(
        "Kasus batas: kurva yang domainnya berupa gabungan dua selang terpisah",
        "Menguji pembacaan domain dan range pada sebuah kurva yang domainnya berupa gabungan dua "
        "selang terpisah, sehingga pembaca terbiasa menyatakan dua selang sekaligus dan tidak "
        "memaksanya menjadi satu",
        [
            "Kurva dengan dua cabang yang terpisah",
            "Cara menyatakan domainnya sebagai gabungan dua selang",
            "Akibat pemisahan itu pada range-nya",
            "Pemeriksaan ulang tiap cabang secara terpisah",
        ],
        "Dua selang terpisah adalah dua rentang masukan yang tidak bersambung dan dipisahkan oleh "
        "sebuah celah; cabang kurva adalah bagian kurva yang terletak pada satu selang; gabungan dua "
        "selang dinyatakan dengan menyebut keduanya sebagai domain yang sah. domain dua selang "
        "ditulis sebagai gabungan dengan kata atau, misalnya x ≤ −2 atau x ≥ 2, tiap cabang diperiksa "
        "terpisah, dan celah di antara kedua selang dinyatakan dengan menyebut kedua ujungnya.",
        "Pertama periksa apakah kurvanya terdiri dari satu bagian atau lebih, lalu tentukan "
        "ujung-ujung tiap bagian secara terpisah, kemudian tuliskan domainnya sebagai gabungan selang "
        "dengan kata atau sehingga x ≤ −2 atau x ≥ 2 bila kedua bagian itu tidak bersambung, "
        "selanjutnya baca range dari seluruh cabang sekaligus karena dua cabang dapat menyumbang "
        "keluaran yang sama, dan uji ulang tiap cabang dengan memilih satu nilai di dalam selangnya "
        "lalu memastikan kurvanya memiliki titik pada nilai itu",
        "Contoh: Contoh pertama membaca kurva f(x) = √(x² − 4) yang memiliki dua cabang sehingga "
        "domainnya x ≤ −2 atau x ≥ 2 dengan nilai 0 di x = 2, nilai 0 di x = −2, dan nilai 2,23606798 "
        "di x = 3 maupun di x = −3; contoh kedua memeriksa satu titik di dalam tiap cabang untuk "
        "domain yang sama dengan menghitung f(2,5) = 1,5 pada cabang kanan dan memastikan cabang kiri "
        "memberi nilai yang sama di x = −2,5 sehingga range-nya dimulai dari 0. Latihan: tentukan "
        "domain dan range f(x) = √(x² − 9).",
        "Kasus ini dikerjakan sampai pembaca dapat menuliskan domain dua selang beserta range "
        "gabungannya, tanpa membahas syarat aljabar di balik bentuk akar yang menyebabkannya. Kurva "
        "pada kasus ini digambar lengkap pada kedua cabangnya, dan syarat aljabar yang membuat sebuah "
        "bentuk akar terdefinisi tidak dibahas di sini karena tuntas di: Buku 01 Bab 4.",
        "Pemisahan domain menjadi dua selang ini memakai jenis kurung yang dibedakan pada Subbab C di "
        "bab ini, sedangkan syarat aljabar yang membuat sebuah bentuk akar terdefinisi beserta "
        "rasionalisasi konjugatnya dijelaskan di Buku 01 Bab 4",
        "Memaksa dua selang yang terpisah menjadi satu selang sehingga celah di antaranya hilang dari "
        "domain; memeriksa satu cabang saja lalu menyimpulkan domainnya berlaku untuk cabang yang "
        "lain; membaca range dari satu cabang padahal cabang yang lain menyumbang keluaran yang "
        "berbeda",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "domain dan range dari grafik.",
    ),
)
