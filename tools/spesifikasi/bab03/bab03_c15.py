# -*- coding: utf-8 -*-
"""bab03_c15.py — Bab 15 Buku 03: Bentuk berulang, bersarang, dan rekursif."""

from _umum import bab, s

BAB = bab(
    "Bentuk berulang, bersarang, dan rekursif",
    "Nilai limit didekati melalui pengulangan sebuah aturan, yaitu akar bersarang, pecahan "
    "bersusun, dan relasi berulang ordo pertama yang calon nilainya diuji melalui titik tetap, "
    "dan pembaca mampu menyusun relasi berulang dari sebuah bentuk bersarang, memperkirakan "
    "nilainya lewat persamaan titik tetap, serta menjaga perkiraan itu dengan selang yang "
    "mengecil dan kemonotonan yang diperiksa lebih dulu, dan bukti umum kekonvergenan relasi "
    "berulang tidak dikerjakan di bab ini. Bukti umum kekonvergenan relasi berulang milik Buku "
    "29, dan kriteria kemonotonan disediakan oleh Bab 14 buku ini; yang digarap adalah cara "
    "menemukan nilainya.",
    s(
        "Mengenal bentuk yang mendefinisikan dirinya sendiri",
        "Menunjukkan bahwa sebuah bentuk dapat memuat dirinya sendiri di dalam dirinya, misalnya akar "
        "bersarang dan pecahan bersusun, sehingga bentuk semacam itu wajib dibaca sebagai sebuah "
        "proses pengulangan dan bukan sebagai ungkapan yang sudah selesai",
        [
            "Tiga wujud bentuk yang mendefinisikan dirinya sendiri yaitu akar bersarang, pecahan "
            "bersusun, dan relasi berulang ordo pertama",
            "Cara menuliskan tiap wujud sebagai aturan pengulangan",
            "Jumlah pengulangan yang terhingga sebagai hampiran",
            "Tanda yang menunjukkan sebuah bentuk tergolong wujud ini",
        ],
        "Akar bersarang adalah bentuk yang memuat akar dari dirinya sendiri; pecahan bersusun adalah "
        "pecahan yang penyebutnya memuat pecahan serupa; relasi berulang ordo pertama adalah aturan "
        "yang menentukan suku berikutnya dari satu suku sebelumnya saja. akar bersarang dua tingkat "
        "ditulis √(2 + √2), pecahan bersusun dua tingkat ditulis 1 + 1/(1 + 1), dan relasi berulang "
        "ditulis x berikutnya = √(2 + x) dengan nilai awalnya ditetapkan lebih dulu.",
        "Pertama tulis bentuknya sampai sejumlah tingkat yang terhingga, lalu hitung nilainya dari "
        "tingkat paling dalam ke luar, kemudian bandingkan hasilnya dengan nilai bentuk yang "
        "tingkatnya ditambah satu, selanjutnya nyatakan aturan pengulangannya sebagai x berikutnya = "
        "f(x) sehingga bentuk semula adalah titik tetap dari f, dan uji ulang apakah aturan itu "
        "menghasilkan nilai yang semakin mendekati sebuah bilangan tertentu",
        "Contoh: Contoh pertama menghitung √(2 + √2) untuk x awal = 0 sebagai bentuk dua tingkat yang "
        "nilainya 1,84775907 dan membandingkannya dengan √2 = 1,41421356 sebagai bentuk satu tingkat; "
        "contoh kedua menghitung pecahan bersusun tiga tingkat 1 + 1/(1 + 1/(1 + 1)) yang nilainya "
        "1,66666667 dan membandingkannya dengan bentuk dua tingkat yaitu 1,5 sehingga keduanya "
        "bergerak mendekati 1,61803399. Latihan: tentukan tiga suku pertama barisan a₁ = 1 dan aₙ₊₁ = "
        "(aₙ + 2)/2, lalu sebut dugaan limitnya.",
        "Bentuk dikenali dan ditulis ulang sebagai aturan pengulangan sampai pembaca dapat menyebut "
        "suku berikutnya dari satu suku sebelumnya, tanpa membahas kekonvergenannya lebih dulu. "
        "Penulisan bentuk bersarang hanya sah sebagai singkatan dari sebuah proses pengulangan yang "
        "jumlahnya terhingga, dan penafsirannya sebagai komposisi fungsi yang diulang tidak dibahas "
        "di sini karena tuntas di: Buku 02 Bab 12.",
        "Cara memperkirakan sebuah nilai lewat hitungan berhingga yang semakin rapat sudah dipakai "
        "sejak Bab 1 buku ini, sedangkan penulisan bentuk berulang sebagai komposisi yang diulang "
        "dijelaskan di Buku 02 Bab 12",
        "Membaca bentuk bersarang sebagai ungkapan yang sudah selesai padahal ia singkatan dari "
        "sebuah proses; menghitung nilainya dari luar ke dalam sehingga tingkat paling dalam "
        "terlewat; menyamakan bentuk yang tingkatnya terhingga dengan bentuk yang tingkatnya tak "
        "terhingga tanpa memeriksa kekonvergenannya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.",
    ),
    s(
        "Titik tetap sebagai calon nilai dan cara mengujinya",
        "Menetapkan bahwa nilai sebuah bentuk berulang adalah titik tetap dari aturan pengulangannya, "
        "sehingga nilainya dapat ditemukan dengan menyelesaikan persamaan titik tetap lalu menyaring "
        "akarnya memakai syarat tanda dan selangnya",
        [
            "Pengertian titik tetap sebuah aturan",
            "Persamaan yang diperoleh dengan mengganti bentuk itu dengan x",
            "Penyaringan akar yang tidak memenuhi syarat tanda",
            "Cara menguji calon nilai dengan substitusi balik",
            "Arti ketunggalan titik tetap bagi nilai bentuk semula",
        ],
        "Titik tetap sebuah aturan f adalah bilangan x yang memenuhi f(x) = x; calon nilai adalah "
        "sebuah akar persamaan titik tetap yang belum disaring; akar yang sah adalah akar yang "
        "terletak di selang tempat bentuk semula mengambil nilainya. persamaan titik tetap ditulis x "
        "= f(x), bentuk akar bersarang ditulis x = √(2 + x) sehingga kuadratnya menjadi x² = 2 + x, "
        "dan penyaringan akarnya ditulis dengan syarat x ≥ 0 karena akar kuadrat tidak bernilai "
        "negatif.",
        "Pertama ganti bentuk berulang itu dengan x sehingga diperoleh persamaan x = f(x), lalu "
        "pindahkan seluruh suku ke satu ruas agar persamaannya menjadi sebuah polinom, kemudian "
        "faktorkan polinom itu dan sebut semua akarnya, selanjutnya saring akarnya dengan syarat "
        "tanda dan dengan selang tempat bentuk semula berada, dan uji ulang akar yang tersisa dengan "
        "mensubstitusikannya balik ke aturan semula sebelum menyimpulkan nilainya",
        "Contoh: Contoh pertama menyelesaikan x = √(2 + x) untuk akar bersarang yang mengulang "
        "dirinya sehingga diperoleh x² − x − 2 = 0 dengan akar 2 dan −1, lalu syarat x ≥ 0 menyisakan "
        "x = 2 yang diuji balik sebagai √(2 + 2) = 2; contoh kedua menyelesaikan x = 1 + 1/x untuk "
        "pecahan bersusun sehingga diperoleh x² − x − 1 = 0 dengan akar positif (1 + √5)/2 = "
        "1,61803399 yang diuji balik sebagai 1 + 1/1,61803399 = 1,61803399. Latihan: tentukan limit "
        "barisan bersarang aₙ₊₁ = √(2aₙ) dengan a₁ = 1.",
        "Persamaan titik tetap diselesaikan sampai seluruh akarnya diperoleh lalu disaring dan diuji "
        "balik, tanpa membuktikan bahwa pengulangannya benar-benar menuju akar yang tersisa. "
        "Persamaan titik tetap hanya menghasilkan calon nilai dan tidak menjamin pengulangannya "
        "menuju calon itu, sedangkan jaminan ketunggalan titik tetap bagi sebuah aturan yang mengerut "
        "tidak dibahas di sini karena tuntas di: Buku 39 Bab 6.",
        "Kriteria kemonotonan yang menjamin pengulangan ini bergerak searah disediakan oleh Bab 14 "
        "buku ini, sedangkan ketunggalan titik tetap bagi sebuah aturan yang mengerut dibuktikan di "
        "Buku 39 Bab 6",
        "Menerima seluruh akar persamaan titik tetap tanpa menyaringnya dengan syarat tanda; menguji "
        "calon nilai hanya dengan menghitung akarnya tanpa mensubstitusikannya balik ke aturan "
        "semula; menganggap titik tetap yang tunggal otomatis membuat pengulangannya konvergen dari "
        "setiap nilai awal",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.",
    ),
    s(
        "Penjagaan nilai melalui selang yang mengecil",
        "Menjaga calon nilai sebuah bentuk berulang dengan sebuah selang yang panjangnya mengecil "
        "pada setiap langkah, sehingga pembaca dapat menyebut ketelitian perkiraannya dan tahu kapan "
        "pengulangannya boleh dihentikan",
        [
            "Cara membentuk selang yang memuat nilai sebenarnya dari dua perkiraan berurutan",
            "Panjang selang sebagai batas galat",
            "Syarat penghentian pengulangan berdasarkan ketelitian yang diminta",
            "Peran kemonotonan dalam menjamin selang itu benar-benar mengecil",
        ],
        "Selang penjagaan adalah selang yang memuat nilai sebenarnya dan kedua ujungnya berupa dua "
        "perkiraan berurutan; panjang selang adalah selisih kedua ujungnya; galat sebuah perkiraan "
        "adalah selisih antara perkiraan itu dan nilai sebenarnya yang besarnya tidak melebihi "
        "panjang selang. selang penjagaan ditulis [a; b] dengan a ≤ nilai sebenarnya ≤ b, panjangnya "
        "ditulis b − a, dan syarat penghentiannya ditulis b − a ≤ 0,0001 bila ketelitian empat angka "
        "di belakang koma yang diminta.",
        "Pertama hitung dua perkiraan berurutan dari aturan pengulangannya, lalu tentukan mana yang "
        "lebih kecil dan mana yang lebih besar dengan memeriksa kemonotonan pengulangannya, kemudian "
        "bentuk selang yang kedua ujungnya adalah kedua perkiraan itu dan hitung panjangnya sebagai b "
        "− a = selisih keduanya, selanjutnya bandingkan panjang selang tersebut dengan ketelitian "
        "yang diminta, dan nyatakan pengulangannya boleh dihentikan bila panjang selangnya sudah "
        "tidak melebihi ketelitian itu",
        "Contoh: Contoh pertama menjaga nilai pengulangan √(2 + x) untuk x awal = 0 dengan perkiraan "
        "berurutan 1,41421356 lalu 1,84775907 lalu 1,96157056 lalu 1,99036945 sehingga selang "
        "[1,99036945; 2] panjangnya 0,00963055; contoh kedua melanjutkan pengulangan itu satu langkah "
        "lagi yang memberi 1,99759091 sehingga selangnya menjadi [1,99759091; 2] dengan panjang "
        "0,00240909 dan ketelitiannya membaik. Latihan: tentukan limit aₙ₊₁ = 1 + 1/aₙ dengan a₁ = 1 "
        "bila limitnya ada.",
        "Penjagaan dikerjakan sampai pembaca dapat menuliskan selang beserta panjangnya pada setiap "
        "langkah, tanpa menurunkan laju kekonvergenan pengulangannya. Penjagaan ini mengandaikan "
        "nilai sebenarnya terletak di dalam selang yang dibentuk, dan jaminan adanya satu titik "
        "persekutuan bagi selang bersarang yang mengecil tidak dibahas di sini karena tuntas di: Buku "
        "39 Bab 4.",
        "Kemonotonan yang menjamin selang ini mengecil searah adalah kriteria yang dibangun pada Bab "
        "14 buku ini, sedangkan pengertian baris nilai yang menuju satu bilangan dituntaskan di Buku "
        "29 Bab 3",
        "Menyebut panjang selang sebagai nilai sebenarnya padahal ia hanyalah batas atas galatnya; "
        "menghentikan pengulangan sebelum panjang selangnya memenuhi ketelitian yang diminta; "
        "membentuk selang dari dua perkiraan yang tidak berurutan sehingga nilai sebenarnya dapat "
        "terletak di luarnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.",
    ),
    s(
        "Siklus dan pelarian nilai sebagai dua bentuk kegagalan",
        "Membedakan dua kegagalan sebuah pengulangan yaitu nilai yang berputar di antara beberapa "
        "bilangan dan nilai yang membesar tanpa batas, sehingga pembaca tidak menyebut salah satu "
        "dari keduanya sebagai kekonvergenan",
        [
            "Ciri sebuah siklus beserta periodenya, ciri pelarian nilai",
            "Cara mengenal keduanya dari beberapa suku pertama pengulangan",
            "Tindakan yang harus diambil sesudah kegagalan itu dikenali",
        ],
        "Siklus adalah keadaan ketika sebuah pengulangan kembali ke nilai yang sudah pernah muncul "
        "sehingga baris nilainya berulang dengan periode tertentu; pelarian nilai adalah keadaan "
        "ketika besar nilainya melewati setiap bilangan yang ditetapkan lebih dulu; periode adalah "
        "banyaknya langkah sebelum pengulangan kembali ke nilai semula. sebuah siklus berperiode dua "
        "ditulis sebagai baris nilai 2 lalu 0,5 lalu 2, pelarian ditulis |x| > M untuk setiap M yang "
        "diberikan, dan kegagalan kekonvergenan dinyatakan dengan menyebut bahwa baris nilainya tidak "
        "menuju satu bilangan.",
        "Pertama hitung beberapa suku pengulangan dari nilai awal yang ditetapkan, lalu bandingkan "
        "suku-suku itu untuk melihat apakah ada nilai yang muncul kembali, kemudian bila ada nilai "
        "yang berulang nyatakan pengulangannya bersiklus dan sebut periodenya sebagai p = banyaknya "
        "langkah sebelum nilainya kembali, selanjutnya bila nilainya membesar terus uji apakah ia "
        "melewati setiap bilangan M yang ditetapkan untuk menyatakan pelarian, dan simpulkan jenis "
        "kegagalannya sebelum memilih tindakan perbaikan",
        "Contoh: Contoh pertama mengulang aturan x berikutnya = 1/x untuk x awal = 2 sehingga "
        "memperoleh 0,5 lalu kembali ke 2 yang berarti pengulangannya bersiklus dengan periode dua "
        "dan tidak memiliki satu nilai tujuan; contoh kedua mengulang aturan x berikutnya = x² untuk "
        "x awal = 2 sehingga memperoleh 4, 16, dan 256 yang berarti nilainya melarikan diri karena "
        "melewati setiap bilangan yang ditetapkan. Latihan: tentukan dua suku pertama aₙ₊₁ = 3 − aₙ/2 "
        "dengan a₁ = 1, lalu tentukan limitnya.",
        "Kegagalan dikenali dengan menghitung beberapa suku pengulangan lalu membandingkannya, tanpa "
        "menurunkan syarat umum kekonvergenan sebuah relasi berulang. Pengenalan kegagalan ini "
        "bersandar pada sejumlah suku yang terhingga sehingga tidak dapat menggantikan sebuah syarat "
        "umum, dan syarat umum kekonvergenan sebuah relasi berulang tidak dibahas di sini karena "
        "tuntas di: Buku 29 Bab 3.",
        "Pelarian nilai yang membuat sebuah limit tidak berupa bilangan hingga sudah diuraikan pada "
        "Bab 12 buku ini, sedangkan syarat umum kekonvergenan sebuah relasi berulang dituntaskan di "
        "Buku 29 Bab 3",
        "Menyebut sebuah siklus sebagai kekonvergenan karena nilainya tetap berada di sekitar "
        "bilangan yang sama; menghentikan pengulangan pada suku pertama yang tampak besar lalu "
        "menyimpulkan pelarian tanpa memeriksa suku berikutnya; mengganti nilai awalnya tanpa "
        "mencatat bahwa jenis kegagalannya dapat berubah",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.",
    ),
    s(
        "Kasus batas: akar bersarang yang nilainya bilangan bulat",
        "Menguji seluruh alur bentuk berulang pada sebuah akar bersarang yang ternyata bernilai "
        "bilangan bulat, sehingga pembaca melihat bahwa titik tetap, selang penjagaan, dan "
        "kemonotonan menghasilkan angka yang tepat dan bukan sekadar hampiran",
        [
            "Persamaan titik tetap dari sebuah akar bersarang dengan angka 6",
            "Penyaringan kedua akarnya",
            "Pengulangan numerik yang menuju bilangan bulat itu",
            "Selang penjagaan pada tiap langkahnya",
            "Arti ketepatan ini bagi pembaca",
        ],
        "Akar bersarang bernilai bulat adalah bentuk berulang yang titik tetapnya berupa sebuah "
        "bilangan bulat; substitusi balik adalah pemeriksaan dengan memasukkan titik tetap itu ke "
        "aturan semula; suku pengulangan adalah nilai yang diperoleh pada tiap langkah pengulangan. "
        "bentuknya ditulis x = √(6 + x), persamaan titik tetapnya menjadi x² − x − 6 = 0 dengan akar "
        "3 dan −2, dan syarat x ≥ 0 menyisakan x = 3 sebagai satu-satunya calon nilai yang sah.",
        "Pertama tulis persamaan titik tetapnya sebagai x = √(6 + x), lalu kuadratkan kedua ruasnya "
        "sehingga diperoleh x² = 6 + x dan pindahkan seluruh suku agar menjadi x² − x − 6 = 0, "
        "kemudian faktorkan menjadi (x − 3)(x + 2) = 0 dan sebut kedua akarnya, selanjutnya saring "
        "dengan syarat x ≥ 0 sehingga tersisa x = 3, dan uji ulang dengan mensubstitusikan balik √(6 "
        "+ 3) = 3 sebelum menyimpulkan nilainya tepat 3",
        "Contoh: Contoh pertama mengulang x berikutnya = √(6 + x) untuk x awal = 0 sehingga "
        "memperoleh 2,44948974 lalu 2,9068006 lalu 2,98442634 lalu 2,99740327 yang jelas menuju 3; "
        "contoh kedua memeriksa selang penjagaan pada langkah keempatnya yaitu [2,99740327; 3] dengan "
        "panjang 0,00259673 sehingga ketelitiannya sudah mencapai tiga angka di belakang koma. "
        "Latihan: jelaskan mengapa barisan aₙ₊₁ = 2aₙ dengan a₁ = 1 tidak mempunyai limit berhingga.",
        "Kasus ini dihitung sampai nilai bulatnya terbukti lewat substitusi balik dan lewat empat "
        "suku pengulangan, tanpa membahas akar bersarang dengan angka yang lain. Bentuk akar "
        "bersarang di sini diartikan sebagai pengulangan yang jumlahnya tak terhingga dan nilainya "
        "ada, sedangkan jaminan keberadaan nilai itu bagi sebuah aturan yang mengerut tidak dibahas "
        "di sini karena tuntas di: Buku 39 Bab 6.",
        "Kemonotonan pengulangan ini yang membuat selang penjagaannya mengecil searah dijamin oleh "
        "kriteria pada Bab 14 buku ini, sedangkan operasi akar dan pangkat yang dipakai untuk "
        "menyaring akarnya disediakan di Buku 01 Bab 4",
        "Menganggap nilai bulat yang diperoleh berarti pengulangannya tidak perlu diperiksa lagi; "
        "menerima akar −2 sebagai nilai bentuk semula padahal syarat x ≥ 0 menolaknya; menghitung "
        "suku pengulangan dari dalam ke luar sehingga urutan nilainya terbalik",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.",
    ),
)
