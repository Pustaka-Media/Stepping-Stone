# -*- coding: utf-8 -*-
"""bab03_c14.py — Bab 14 Buku 03: Kriteria keberadaan limit melalui kemonotonan."""

from _umum import bab, s

BAB = bab(
    "Kriteria keberadaan limit melalui kemonotonan",
    "Keteraturan nilai dipakai sebagai pengganti perhitungan angka, karena pada fungsi monoton "
    "yang terbatas limit satu sisi ada di setiap titik meskipun nilainya tidak dapat dituliskan, "
    "dan pembaca dapat memutuskan kemonotonan sebuah fungsi pada selang, memakai keterbatasan "
    "sebagai jaminan keberadaan limit satu sisi, dan mengenali fungsi monoton yang limitnya tetap "
    "tidak berhingga, dan teori kekonvergenan dan seluruh uji deret tidak digarap di sini, sebab "
    "yang diambil hanyalah kemonotonan sebagai kriteria keberadaan limit satu sisi.",
    s(
        "Fungsi naik dan turun pada selang sebagai keteraturan nilai",
        "Menetapkan pengertian fungsi naik dan fungsi turun pada sebuah selang sebagai keteraturan "
        "nilai yang diuji lewat dua titik sembarang, sehingga arah perubahan dapat diputuskan tanpa "
        "melihat bentuk grafiknya",
        [
            "Bunyi syarat naik dan syarat turun dengan dua titik sembarang",
            "Selang tempat syarat itu diuji",
            "Tanda selisih nilai yang menandai tiap arah",
            "Cara memutuskan kemonotonan sebuah fungsi pada selang yang diberikan",
        ],
        "Fungsi naik pada selang berarti setiap pasangan a dan b di selang itu dengan a < b memenuhi "
        "f(a) ≤ f(b); fungsi turun berarti f(a) ≥ f(b); monoton berarti salah satu dari kedua syarat "
        "itu berlaku untuk seluruh pasangan titik di selang tersebut. syarat naik ditulis a < b "
        "berakibat f(a) ≤ f(b), syarat turun ditulis a < b berakibat f(a) ≥ f(b), dan selang tempat "
        "syarat diuji ditulis [p; q] bila kedua ujungnya diikutkan atau (p; q) bila keduanya tidak "
        "diikutkan.",
        "Pertama ambil dua titik sembarang a dan b di selang yang diuji dengan syarat a < b, lalu "
        "bentuk selisih f(b) − f(a), kemudian faktorkan atau sederhanakan selisih itu sampai tandanya "
        "terbaca, selanjutnya nyatakan kesimpulannya sebagai f(b) − f(a) ≥ 0 untuk fungsi naik atau "
        "f(b) − f(a) ≤ 0 untuk fungsi turun, dan uji ulang apakah tanda itu berlaku untuk setiap "
        "pasangan titik sebelum menyimpulkan kemonotonannya",
        "Contoh: Contoh pertama menguji f(x) = x³ pada selang [−2; 2] dengan pasangan a = −1 dan b = "
        "2 sehingga f(a) = −1 dan f(b) = 8 yang memenuhi −1 ≤ 8, artinya fungsi itu naik; contoh "
        "kedua menguji g(x) = 1/x untuk x > 0 dengan pasangan a = 1 dan b = 4 sehingga g(a) = 1 dan "
        "g(b) = 0,25 yang memenuhi 1 ≥ 0,25, artinya fungsi itu turun pada selang (0; ∞). Latihan: "
        "tunjukkan bahwa barisan aₙ = 1 − 1/n naik dan terbatas, lalu sebutkan limitnya.",
        "Syarat diuji dengan membandingkan nilai pada dua titik lalu menentukan tanda selisihnya, "
        "tanpa memakai turunan karena alat itu belum tersedia pada buku ini. Keteraturan ini hanya "
        "menyatakan arah perubahan nilai dan sama sekali tidak memberi angka limitnya, sedangkan "
        "pengujian tanda selisih memakai turunan tidak dibahas di sini karena tuntas di: Buku 06 Bab "
        "3.",
        "Limit satu sisi yang keberadaannya dijamin oleh kemonotonan ini sudah diperkenalkan pada Bab "
        "3 buku ini, sedangkan penafsiran arah perubahan nilai dari sebuah grafik dikerjakan di Buku "
        "06 Bab 3",
        "Menyimpulkan kemonotonan dari bentuk grafik tanpa menguji dua titik sembarang; memeriksa "
        "hanya satu pasangan titik lalu menyatakan syaratnya berlaku untuk seluruh selang; melupakan "
        "bahwa syarat naik membolehkan f(a) = f(b) sehingga fungsi konstan juga tergolong naik; "
        "menguji kemonotonan pada selang yang memuat titik di luar domain fungsinya",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui "
        "kemonotonan.",
    ),
    s(
        "Jaminan keberadaan limit satu sisi pada fungsi monoton terbatas",
        "Menunjukkan bahwa fungsi monoton yang nilainya terbatas memiliki limit kiri dan limit kanan "
        "di setiap titik dalam selangnya, walaupun nilai kedua limit itu tidak selalu dapat "
        "dituliskan sebagai angka sederhana",
        [
            "Bunyi kriteria keberadaan limit satu sisi bagi fungsi monoton terbatas",
            "Alasan keterbatasan menyediakan batas atas terkecil dan batas bawah terbesar",
            "Bentuk nilai kedua limit pada sebuah titik loncat",
            "Batas kemampuan kriteria ini yang tidak menyebut angkanya",
        ],
        "Terbatas berarti ada bilangan M sehingga |f(x)| ≤ M untuk setiap x di selang itu; limit kiri "
        "di c adalah nilai yang didekati f(x) ketika x menuju c dari bawah; limit kanan di c adalah "
        "nilai yang didekati f(x) ketika x menuju c dari atas. keterbatasan ditulis |f(x)| ≤ M, limit "
        "kiri ditulis lim f(x) untuk x menuju c dari bawah, limit kanan ditulis lim f(x) untuk x "
        "menuju c dari atas, dan keberadaan keduanya dinyatakan sebagai satu kalimat tanpa menuliskan "
        "angkanya.",
        "Pertama pastikan fungsinya monoton pada selang yang memuat titik c, lalu pastikan pula "
        "nilainya terbatas sehingga ada M dengan |f(x)| ≤ M, kemudian nyatakan himpunan nilai di "
        "sebelah kiri c dan himpunan nilai di sebelah kanan c, selanjutnya ambil batas atas terkecil "
        "atau batas bawah terbesar dari himpunan yang bersangkutan sebagai nilai limit satu sisinya, "
        "dan uji ulang apakah kedua syarat tadi benar-benar terpenuhi sebelum menyimpulkan bahwa "
        "limit kiri dan limit kanan itu ada",
        "Contoh: Contoh pertama menelaah f(x) = floor(x)/2 pada selang [0; 4] yang monoton naik dan "
        "terbatas oleh M = 2 sehingga di c = 2 limit kirinya 0,5 dan limit kanannya 1, keduanya ada "
        "walaupun tidak sama; contoh kedua menelaah g(x) = x/(1 + x) untuk x ≥ 0 pada selang [0; 9] "
        "yang monoton naik dengan nilai 0,5 di x = 1, 0,75 di x = 3, dan 0,9 di x = 9 sehingga limit "
        "satu sisinya ada di setiap titik selang itu. Latihan: tunjukkan bahwa barisan aₙ = 2 + 1/n² "
        "turun dan terbatas di bawah.",
        "Kriteria diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan limit "
        "satu sisi, tanpa menurunkan buktinya dari himpunan pendekatan atau dari sifat kelengkapan. "
        "Kriteria ini menjamin keberadaan limit satu sisi tanpa memberi nilainya, dan landasan "
        "keberadaannya berupa sifat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: "
        "Buku 39 Bab 1.",
        "Selisih antara limit kiri dan limit kanan sebagai satu-satunya jenis keterputusan yang dapat "
        "muncul pada fungsi monoton sudah digolongkan pada Bab 10 buku ini, sedangkan jaminan adanya "
        "batas atas terkecil bagi himpunan nilai yang terbatas dijelaskan di Buku 39 Bab 4",
        "Menganggap keberadaan limit satu sisi sekaligus menjamin keduanya sama sehingga limit dua "
        "sisinya ikut ada; memakai kriteria ini pada fungsi yang monoton namun tidak terbatas "
        "nilainya; menyimpulkan sebuah angka dari kriteria ini padahal yang dijaminnya hanyalah "
        "keberadaan",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui "
        "kemonotonan.",
    ),
    s(
        "Batas atas dan batas bawah sebagai syarat yang tidak boleh dilewatkan",
        "Menegaskan bahwa keterbatasan merupakan syarat yang berdiri sendiri dan tidak otomatis "
        "mengikuti kemonotonan, sehingga kedua syarat itu wajib diperiksa satu per satu sebelum "
        "kriteria keberadaan dipakai",
        [
            "Pengertian batas atas dan batas bawah sebuah himpunan nilai",
            "Contoh fungsi monoton yang tidak memiliki batas atas hingga",
            "Contoh fungsi terbatas yang tidak monoton",
            "Cara memeriksa kedua syarat itu secara terpisah pada selang yang sama",
        ],
        "Batas atas sebuah himpunan nilai adalah bilangan M sehingga f(x) ≤ M untuk setiap x di "
        "selang itu; batas bawah adalah bilangan m sehingga m ≤ f(x) untuk setiap x di selang itu; "
        "terbatas berarti kedua bilangan semacam itu ada sekaligus. batas atas ditulis f(x) ≤ M, "
        "batas bawah ditulis m ≤ f(x), keterbatasan keduanya diringkas sebagai m ≤ f(x) ≤ M, dan "
        "ketiadaan batas atas dinyatakan dengan menunjukkan bahwa untuk setiap M ada x sehingga f(x) "
        "> M.",
        "Pertama tebak satu bilangan M sebagai calon batas atas, lalu uji apakah f(x) ≤ M berlaku "
        "untuk setiap x di selang yang ditinjau, kemudian bila ada satu saja x dengan f(x) > M "
        "nyatakan calon itu gugur dan naikkan tebakannya, selanjutnya ulangi pengujian yang sama "
        "untuk calon batas bawah m dengan syarat m ≤ f(x), dan simpulkan fungsi itu terbatas hanya "
        "bila kedua pengujian tersebut berhasil",
        "Contoh: Contoh pertama memeriksa g(x) = 1/x pada selang (0; 1] yang monoton turun namun "
        "tidak memiliki batas atas hingga karena g(0,1) = 10 dan g(0,01) = 100 menunjukkan nilainya "
        "dapat sebesar apa pun; contoh kedua memeriksa h(x) = x/(1 + x) untuk x ≥ 0 yang memenuhi 0 ≤ "
        "h(x) < 1 dengan nilai 0,5 di x = 1 dan 0,9 di x = 9 sehingga batas atas 1 dan batas bawah 0 "
        "keduanya ada. Latihan: tentukan limit barisan aₙ = 3 − 2/n memakai kemonotonan dan "
        "keterbatasan.",
        "Pemeriksaan dikerjakan sampai pembaca dapat menyebut satu bilangan M yang membatasi atau "
        "menunjukkan bahwa bilangan semacam itu tidak ada, tanpa masuk ke pembahasan batas atas "
        "terkecil sebagai sebuah bilangan. Selang yang ditinjau wajib disebutkan lebih dulu karena "
        "keterbatasan bergantung pada selangnya, dan pembahasan batas atas terkecil sebagai sebuah "
        "bilangan tidak dibahas di sini karena tuntas di: Buku 39 Bab 4.",
        "Perilaku fungsi yang nilainya membesar melewati setiap bilangan sudah diuraikan pada Bab 12 "
        "buku ini, sedangkan sifat hasil bagi yang menjadi sumber contoh tak terbatas di sini "
        "disediakan di Buku 01 Bab 13",
        "Menganggap setiap fungsi monoton otomatis terbatas tanpa memeriksa ujung selangnya; menyebut "
        "sebuah bilangan sebagai batas atas tanpa mengujinya untuk setiap x di selang itu; memeriksa "
        "keterbatasan pada selang yang lebih luas daripada selang yang dipakai dalam kriteria "
        "keberadaan",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui "
        "kemonotonan.",
    ),
    s(
        "Kegagalan kriteria ketika kemonotonan atau keterbatasan hilang",
        "Menunjukkan bahwa hilangnya salah satu dari kedua syarat sudah cukup untuk membuat kriteria "
        "keberadaan tidak dapat dipakai, dan bahwa kegagalan kriteria itu tidak berarti limitnya "
        "pasti tidak ada",
        [
            "Dua bentuk kegagalan yaitu fungsi terbatas yang tidak monoton dan fungsi monoton yang tidak "
            "terbatas",
            "Contoh angka masing-masing",
            "Arti kegagalan bagi alur kerja pembaca",
            "Teknik pengganti yang harus dipakai sesudah kegagalan itu dikenali",
        ],
        "Kegagalan kriteria berarti syarat kemonotonan atau syarat keterbatasan tidak terpenuhi "
        "sehingga keberadaan limit satu sisi tidak dapat dijamin oleh kriteria itu; kriteria yang "
        "tidak perlu berarti syaratnya cukup namun tidak wajib; melarikan diri berarti nilainya "
        "melewati setiap bilangan yang ditetapkan lebih dulu. ketiadaan jaminan ditulis sebagai "
        "kriteria tidak berlaku, syarat yang gagal disebut dengan namanya, dan pelarian nilai ditulis "
        "|f(x)| > M untuk setiap M yang diberikan.",
        "Pertama periksa apakah fungsinya monoton pada selang yang ditinjau dengan menguji dua titik "
        "sembarang, lalu periksa apakah nilainya terbatas dengan mencari calon M sehingga |f(x)| ≤ M, "
        "kemudian bila salah satu pemeriksaan itu gagal nyatakan kriteria ini tidak berlaku untuk "
        "fungsi tersebut, selanjutnya hitung nilai fungsinya pada beberapa titik yang mendekati titik "
        "tujuannya untuk melihat perilaku yang sebenarnya, dan simpulkan teknik pengganti mana yang "
        "harus dipakai sesudah kegagalan itu",
        "Contoh: Contoh pertama menelaah f(x) = x² pada selang [−1; 1] yang terbatas oleh M = 1 namun "
        "tidak monoton karena f(−0,5) = 0,25 lalu f(0) = 0 lalu f(0,5) = 0,25 sehingga kriteria tidak "
        "berlaku padahal limitnya tetap ada di setiap titik; contoh kedua menelaah g(x) = 1/x pada "
        "selang (0; 1] yang monoton turun namun tidak terbatas karena g(0,1) = 10 dan g(0,01) = 100 "
        "sehingga limitnya di 0 bukan sebuah bilangan hingga. Latihan: tunjukkan bahwa barisan aₙ = "
        "n/(n + 1) naik dan terbatas di atas oleh 1.",
        "Kegagalan dikenali lewat hitungan nilai pada beberapa titik dan lewat penolakan syaratnya, "
        "tanpa membuktikan ketiadaan limit secara formal dari ingkaran definisi. Kegagalan kriteria "
        "tidak menyimpulkan ketiadaan limit, dan alat untuk menolak keberadaan sebuah limit secara "
        "formal sudah tersedia pada Bab 2 buku ini sehingga tidak ada materi yang didelegasikan.",
        "Alat untuk menolak keberadaan sebuah limit secara formal adalah ingkaran definisi yang "
        "dibangun pada Bab 2 buku ini, sedangkan sifat pangkat dua sebuah bilangan real yang dipakai "
        "contoh pertama dijelaskan di Buku 01 Bab 18",
        "Menyimpulkan limitnya tidak ada hanya karena kriterianya gagal padahal kriteria itu tidak "
        "perlu; memakai kriteria ini pada fungsi yang monoton hanya di sebagian selangnya; "
        "mengabaikan bahwa sebuah fungsi terbatas yang tidak monoton masih dapat memiliki limit di "
        "setiap titik",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui "
        "kemonotonan.",
    ),
    s(
        "Kasus batas: fungsi lantai dengan loncatan sebanyak bilangan bulat",
        "Menguji kriteria kemonotonan pada fungsi lantai yang meloncat di setiap bilangan bulat, "
        "sehingga pembaca melihat bahwa banyaknya loncatan sekalipun tidak membatalkan keberadaan "
        "limit satu sisi",
        [
            "Perilaku floor(x) pada selang [0",
            "5] beserta kelima titik loncatnya, nilai limit kiri dan limit kanan di tiap loncatan, "
            "keterbatasan fungsi ini oleh ujung selangnya, dan arti kasus ini bagi fungsi monoton yang "
            "terputus di banyak titik sekaligus",
        ],
        "Fungsi lantai adalah fungsi yang memetakan x ke bilangan bulat terbesar yang tidak melebihi "
        "x; titik loncat adalah titik tempat limit kiri dan limit kanannya berbeda; banyaknya "
        "loncatan pada selang [0; 5] sama dengan banyaknya bilangan bulat di dalam selang itu. fungsi "
        "lantai ditulis floor(x), sebuah loncatan di c ditandai oleh floor(c) dikurangi limit kirinya "
        "sama dengan 1, dan himpunan titik loncatnya pada selang [0; 5] ditulis {1, 2, 3, 4, 5}.",
        "Pertama daftar bilangan bulat yang berada di dalam selang yang ditinjau, lalu hitung limit "
        "kiri di tiap bilangan bulat itu sebagai nilai lantai dari bilangan sebelumnya, kemudian "
        "hitung limit kanannya sebagai nilai lantai di bilangan itu sendiri, selanjutnya bandingkan "
        "keduanya untuk memastikan selisihnya tepat 1 yaitu floor(c) dikurangi limit kirinya = 1, dan "
        "uji ulang keterbatasannya dengan menyebut batas atas 5 serta batas bawah 0 sebelum "
        "menyimpulkan bahwa limit satu sisi ada di setiap titik",
        "Contoh: Contoh pertama menghitung floor(x) pada selang [0; 5] di c = 3 dengan limit kiri 2, "
        "limit kanan 3, dan nilai fungsinya 3 sehingga loncatannya berukuran 1; contoh kedua "
        "menghitung floor(x)/2 untuk x ≥ 0 pada selang yang sama di c = 3 dengan limit kiri 1 dan "
        "limit kanan 1,5 sehingga loncatannya berukuran 0,5 dan keterbatasannya tetap terjaga oleh "
        "batas atas 2,5. Latihan: jelaskan mengapa kemonotonan saja tidak cukup menjamin "
        "kekonvergenan tanpa keterbatasan.",
        "Kasus ini dihitung titiknya satu per satu sampai pembaca dapat menyebut nilai kedua limit "
        "satu sisi di setiap bilangan bulat, tanpa membuktikan kriteria itu secara umum. Fungsi "
        "lantai diterima sebagai fungsi yang sudah terdefinisi dengan baik di setiap bilangan real, "
        "dan pembahasannya sebagai sebuah fungsi sepotong tidak dibahas di sini karena tuntas di: "
        "Buku 02 Bab 5.",
        "Jenis keterputusan yang muncul di setiap loncatan ini adalah loncat hingga yang sudah "
        "dibedakan dari jenis lainnya pada Bab 10 buku ini, sedangkan pembacaan bentuk tangga pada "
        "grafik fungsi lantai dikerjakan di Buku 02 Bab 6",
        "Menganggap fungsi yang meloncat di banyak titik pasti kehilangan limit satu sisinya; "
        "menghitung limit kanan di sebuah bilangan bulat dengan nilai lantai dari bilangan "
        "sebelumnya; menyebut banyaknya loncatan pada selang buka dan pada selang tutup dengan angka "
        "yang sama",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui "
        "kemonotonan.",
    ),
)
