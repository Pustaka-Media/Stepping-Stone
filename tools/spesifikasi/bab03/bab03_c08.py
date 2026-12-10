# -*- coding: utf-8 -*-
"""bab03_c08.py — Bab 8 Buku 03: Teorema nilai antara dan keberadaan akar."""

from _umum import bab, s

BAB = bab(
    "Teorema nilai antara dan keberadaan akar",
    "Sifat nilai antara pada fungsi yang kontinu di selang tertutup dipakai untuk memastikan "
    "keberadaan akar, mempersempit letaknya lewat tabel tanda, dan membuktikan adanya akar real "
    "bagi polinomial berderajat ganjil, dan pembaca dapat memutuskan bahwa sebuah akar real ada "
    "di dalam selang yang ditentukan, memperkecil selang itu, dan menjelaskan mengapa teorema "
    "tidak berbicara apa pun di luar syaratnya, dan kekontinuan diterima lebih dulu sebagai "
    "syarat, dan teorema tidak berlaku ketika syarat itu terputus di tengah selang. Kekontinuan "
    "diterima sebagai syarat teorema; syarat itu didefinisikan pada Bab 9 buku ini, dan kepastian "
    "selang bersarang dituntaskan di Buku 39 Bab 1, Bab 4, dan Bab 5.",
    s(
        "Bunyi teorema nilai antara dan syarat selang tertutup",
        "Menyatakan teorema nilai antara sebagai jaminan keberadaan akar bagi fungsi kontinu yang "
        "berganti tanda di ujung selang tertutup, sekaligus menegaskan bahwa yang dijamin hanyalah "
        "keberadaan dan bukan jumlahnya",
        [
            "Bunyi teorema beserta ketiga syaratnya",
            "Peran selang tertutup dan kekontinuan di seluruh bagiannya",
            "Arti pergantian tanda pada kedua ujung",
            "Pernyataan tegas tentang apa yang tidak dijanjikan teorema",
        ],
        "Akar adalah nilai c yang membuat f(c) = 0; selang tertutup memuat kedua ujungnya; pergantian "
        "tanda berarti nilai fungsi di kedua ujung berlainan tanda sehingga hasil kalinya negatif. "
        "selang tertutup ditulis [a; b] dengan a < b; pergantian tanda ditulis f(a) × f(b) < 0; "
        "kesimpulan keberadaannya ditulis ada c di dalam (a; b) sehingga f(c) = 0.",
        "Pertama periksa bahwa fungsinya kontinu pada [a; b], lalu hitung f(a) dan f(b), kemudian uji "
        "tanda hasil kalinya yaitu f(a) × f(b) < 0, selanjutnya simpulkan ada satu c di dalam (a; b) "
        "dengan f(c) = 0, dan terakhir catat bahwa teorema tidak memberi nilai c melainkan hanya "
        "keberadaannya",
        "Contoh: Contoh pertama memakai f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1) = −1 dan "
        "f(2) = 2 sehingga hasil kalinya −2 dan teorema menjamin satu akar di antara keduanya, yaitu "
        "1,41421356; contoh kedua memakai g(x) = 1/x pada selang yang sama dan menunjukkan syaratnya "
        "gagal karena g tidak terdefinisi di x = 0. Latihan: tunjukkan bahwa x³ − 2x − 5 = 0 "
        "mempunyai akar di antara 2 dan 3.",
        "Teorema diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan sebuah "
        "akar, sedangkan penurunannya dari sifat kelengkapan bilangan real tidak dikerjakan pada "
        "subbab ini. Kekontinuan pada seluruh selang diterima sebagai syarat yang sudah dipenuhi "
        "lebih dulu, dan penurunan teorema ini dari sifat kelengkapan bilangan real tidak dibahas di "
        "sini karena tuntas di: Buku 39 Bab 4.",
        "Lingkungan berlubang dan selang buka yang menjadi tempat pendekatan nilainya didefinisikan "
        "pada Bab 3 buku ini, sedangkan sifat kelengkapan yang menjamin kebenaran teorema ini "
        "dituntaskan di Buku 39 Bab 1",
        "Menerapkan teorema pada selang buka sehingga jaminan keberadaannya hilang; menganggap "
        "pergantian tanda sebagai jaminan bahwa akarnya tunggal padahal teorema tidak mengatakan itu; "
        "memeriksa kekontinuan hanya pada kedua ujung selang lalu melewatkan seluruh bagian dalamnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.",
    ),
    s(
        "Pemisahan letak akar melalui tabel tanda pada ujung subselang",
        "Mengubah jaminan keberadaan akar menjadi perkiraan letak yang makin sempit dengan membagi "
        "selang berulang kali dan mempertahankan subselang yang kedua ujungnya masih berganti tanda",
        [
            "Pembagian selang pada titik tengahnya",
            "Penyusunan tabel tanda dari nilai kedua ujung",
            "Aturan pemilihan subselang yang dipertahankan",
            "Penghentian ketika lebarnya sudah cukup kecil",
        ],
        "Titik tengah adalah rata-rata kedua ujung selang; tabel tanda adalah daftar nilai fungsi "
        "pada ujung tiap subselang beserta tandanya; lebar selang adalah selisih ujung kanan dan "
        "ujung kirinya. titik tengah ditulis m = (a + b)/2; lebar selang sesudah n langkah adalah "
        "lebar awalnya dibagi 2 sebanyak n kali; syarat subselang yang dipertahankan ditulis f(a) × "
        "f(m) < 0 atau f(m) × f(b) < 0.",
        "Pertama hitung titik tengah m = (a + b)/2, lalu evaluasi f(m), kemudian uji tanda hasil kali "
        "f(a) × f(m); bila negatif maka akarnya berada di [a; m], selanjutnya ganti ujung kanan "
        "dengan m dan ulangi langkah itu, lalu hentikan bila lebar selangnya sudah di bawah toleransi "
        "yang diminta",
        "Contoh: Contoh pertama memisahkan akar f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1,5) "
        "= 0,25 sehingga hasil kali f(1) × f(1,5) = −0,25 dan akarnya pindah ke [1; 1,5], lalu "
        "f(1,25) = −0,4375 memindahkannya lagi ke [1,25; 1,5]; contoh kedua melanjutkan sampai "
        "f(1,4375) = 0,06640625 sehingga untuk toleransi 0,0625 selangnya tinggal [1,375; 1,4375]. "
        "Latihan: tentukan selang yang memuat akar x³ + x − 1 = 0 memakai teorema nilai antara.",
        "Metode bagi dua dikerjakan sampai lebar selangnya berada di bawah batas yang ditetapkan "
        "pembaca, sedangkan jaminan konvergensinya sebagai proses tak berhingga tidak dibuktikan di "
        "sini. Fungsi yang dipisah letak akarnya diasumsikan kontinu pada seluruh selang yang "
        "dikerjakan, dan penyederhanaan bentuk pecahan yang sering diperlukan sebelum tabel tanda "
        "disusun tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.",
        "Dugaan numerik dari tabel nilai dua arah yang menjadi pendahulu metode ini disusun pada Bab "
        "1 buku ini, sedangkan pembacaan akar beserta multiplisitasnya dari bentuk kurva polinomial "
        "dijelaskan di Buku 01 Bab 20",
        "Mengganti kedua ujung selang sekaligus sehingga akar yang sudah terkurung hilang; berhenti "
        "membagi sebelum lebar selangnya mencapai toleransi yang ditetapkan; memakai titik tengah "
        "yang nilai fungsinya tidak dievaluasi sehingga tabel tandanya kosong",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.",
    ),
    s(
        "Keberadaan akar real bagi polinomial berderajat ganjil",
        "Menunjukkan bahwa setiap polinomial berderajat ganjil dengan koefisien real pasti memiliki "
        "sekurang-kurangnya satu akar real, karena tanda nilainya di kedua ujung yang jauh selalu "
        "berlawanan",
        [
            "Perilaku suku berderajat tertinggi di kedua arah",
            "Pemilihan selang yang cukup lebar agar tandanya berlawanan",
            "Penerapan teorema nilai antara pada selang itu",
            "Arti kesimpulannya bagi jumlah akar",
        ],
        "Derajat polinomial adalah pangkat tertinggi di antara suku-sukunya; suku utama adalah suku "
        "berderajat tertinggi itu; akar real adalah bilangan real c yang membuat p(c) = 0. "
        "polinomialnya ditulis p(x) berderajat n dengan n ganjil; pernyataan keberadaannya ditulis "
        "ada c ∈ ℝ sehingga p(c) = 0; tanda kedua ujungnya ditulis p(M) > 0 dan p(−M) < 0 untuk M "
        "yang cukup besar.",
        "Pertama ambil polinomial p(x) berderajat ganjil, lalu pilih M yang cukup besar sehingga p(M) "
        "> 0 dan p(−M) < 0, kemudian uji tanda hasil kalinya yaitu p(−M) × p(M) < 0, selanjutnya "
        "terapkan teorema pada selang [−M; M], dan simpulkan ada c dengan p(c) = 0",
        "Contoh: Contoh pertama memakai p(x) = x³ + 2x + 1 dengan p(−1) = −2 dan p(0) = 1 sehingga "
        "akarnya ada di dalam selang tutup [−1; 0], lalu pengecilan memberi p(−0,5) = −0,125 dan "
        "p(−0,4) = 0,136 sehingga akarnya berada di [−0,5; −0,4]; contoh kedua memakai q(x) = x³ − 3x "
        "+ 1 dengan q(0) = 1 dan q(1) = −1 untuk selang [0; 1]. Latihan: tunjukkan bahwa f(x) = x² − "
        "4x + 1 bernilai nol di antara 0 dan 1.",
        "Argumen dikerjakan sampai jaminan satu akar real diperoleh, sedangkan penghitungan seluruh "
        "akar dan faktorisasi tuntas polinomialnya tidak dikerjakan pada subbab ini. Koefisien "
        "polinomialnya real dan derajatnya ganjil, sedangkan faktorisasi tuntas atas bilangan real "
        "beserta peran pasangan akar kompleks konjugat tidak dibahas di sini karena tuntas di: Buku "
        "01 Bab 6.",
        "Syarat selang tertutup dan arti pergantian tanda yang dipakai di sini adalah syarat yang "
        "sama dengan Subbab A di bab ini, sedangkan pengertian derajat, suku, dan koefisien "
        "polinomial dijelaskan di Buku 01 Bab 5",
        "Menyimpulkan bahwa akar realnya tepat satu padahal teorema hanya menjamin sekurang-kurangnya "
        "satu; memakai polinomial berderajat genap lalu mengharap tanda kedua ujungnya berlawanan; "
        "memilih selang yang terlalu sempit sehingga kedua ujungnya bertanda sama dan teoremanya "
        "tidak dapat dipakai",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.",
    ),
    s(
        "Kegagalan teorema ketika kekontinuan terputus di tengah selang",
        "Menunjukkan bahwa pergantian tanda saja tidak cukup, karena tanpa kekontinuan di dalam "
        "selang kesimpulan teorema dapat gagal total walaupun kedua ujungnya bertanda lawan",
        [
            "Dua contoh penyangkal berupa fungsi yang tidak terdefinisi di tengah selang dan fungsi yang "
            "aturannya meloncat",
            "Penelusuran syarat mana yang gagal pada masing-masing contoh itu",
        ],
        "Penyangkal adalah contoh yang memenuhi sebagian syarat tetapi tidak menghasilkan kesimpulan "
        "teorema; terputus di tengah selang berarti ada titik di dalam (a; b) tempat fungsi tidak "
        "kontinu atau tidak terdefinisi. selang yang dipakai tetap [a; b] dengan a < b; kegagalannya "
        "ditandai oleh tidak adanya c di dalam (a; b) dengan f(c) = 0 walaupun f(a) × f(b) < 0 tetap "
        "terpenuhi.",
        "Pertama tulis fungsi penyangkalnya beserta selangnya, lalu hitung f(a) dan f(b) dan pastikan "
        "hasil kalinya negatif, kemudian cari titik di dalam selang tempat fungsi itu tidak "
        "terdefinisi atau meloncat, selanjutnya uji apakah ada c dengan f(c) = 0, dan simpulkan "
        "syarat mana yang tidak dipenuhi",
        "Contoh: Contoh pertama memakai g(x) = 1/x pada selang tutup [−1; 1] dengan g(−1) = −1 dan "
        "g(1) = 1 sehingga hasil kalinya −1, tetapi g tidak terdefinisi di x = 0 dan karenanya tidak "
        "punya akar; contoh kedua memakai fungsi yang bernilai −1 untuk x < 0 dan bernilai 1 untuk x "
        "≥ 0 pada selang yang sama. Latihan: tentukan nilai c yang dijamin teorema nilai antara untuk "
        "f(x) = x² pada [0, 4] dengan nilai antara 9.",
        "Kegagalan ditunjukkan dengan menghitung nilai kedua ujung dan memeriksa keabsahan fungsi di "
        "antara keduanya, tanpa penggolongan lengkap seluruh jenis kecacatan yang mungkin. Kedua "
        "contoh penyangkalnya memakai fungsi yang sudah dikenal pembaca, dan kepastian selang "
        "bersarang yang menjadi landasan teorema ini tidak dibahas di sini karena tuntas di: Buku 39 "
        "Bab 5.",
        "Pola menolak sebuah klaim dengan menunjukkan syarat yang gagal dipenuhi mengikuti cara kerja "
        "Bab 4 buku ini, sedangkan notasi kurung kurawal untuk fungsi yang aturannya berganti "
        "dijelaskan di Buku 01 Bab 18",
        "Memakai pergantian tanda sebagai satu-satunya pemeriksaan lalu menyimpulkan akarnya pasti "
        "ada; memilih contoh penyangkal yang ternyata kontinu sehingga kegagalannya tidak tampak; "
        "lupa memeriksa apakah fungsinya terdefinisi di setiap titik dalam selang yang diuji",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.",
    ),
    s(
        "Kasus batas: akar ganda dan tabel tanda yang tidak berubah",
        "Menyadarkan pembaca bahwa teorema nilai antara bekerja satu arah saja, sehingga tidak adanya "
        "pergantian tanda belum berarti tidak ada akar di dalam selang yang diperiksa",
        [
            "Akar bermultiplisitas genap sebagai sumber kegagalan pembacaan tanda",
            "Bentuk kurva yang menyinggung sumbu tanpa memotongnya",
            "Cara lain yang harus dipakai untuk menemukan akar semacam itu",
        ],
        "Akar ganda adalah akar yang faktornya muncul lebih dari sekali pada faktorisasi; "
        "multiplisitas genap membuat kurva menyinggung sumbu; tabel tanda yang tidak berubah berarti "
        "kedua ujung subselang bertanda sama. akar ganda ditulis dari faktor (x − c)² sehingga "
        "fungsinya h(x) = (x − c)²; kedua ujung selangnya memberi h(a) > 0 dan h(b) > 0 walaupun di "
        "tengahnya h(c) = 0.",
        "Pertama tulis fungsinya sebagai kuadrat sempurna h(x) = (x − c)², lalu hitung nilai kedua "
        "ujung selangnya, kemudian perhatikan bahwa keduanya positif sehingga hasil kalinya tidak "
        "negatif, selanjutnya uji titik di tengahnya yaitu h(c) = 0, dan simpulkan bahwa metode bagi "
        "dua tidak akan pernah menemukan akar itu",
        "Contoh: Contoh pertama memakai h(x) = (x − 1)² pada selang tutup [0; 2] dengan h(0) = 1 dan "
        "h(2) = 1 sehingga hasil kalinya 1 dan positif, padahal h(1) = 0 tepat di tengahnya; contoh "
        "kedua memeriksa h(0,5) = 0,25 dan h(1,5) = 0,25 untuk menunjukkan bahwa setiap subselang "
        "yang memuat akar ganda tetap bertanda sama. Latihan: jelaskan mengapa teorema nilai antara "
        "tidak menjamin akar f(x) = 1/x pada [−1, 1].",
        "Kasus ini dikerjakan sampai pembaca mengenali tandanya pada tabel dan menyadari batas metode "
        "bagi dua, tanpa penurunan rumus umum multiplisitas sebuah akar polinomial. Fungsi yang "
        "dipakai tetap kontinu sehingga teoremanya tidak dilanggar sama sekali, dan uji akar rasional "
        "untuk menemukan akar semacam itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 5.",
        "Tabel tanda pada ujung subselang yang tidak berubah ini adalah tabel yang sama dengan yang "
        "disusun di Subbab B di bab ini, sedangkan arti multiplisitas genap terhadap bentuk kurva "
        "dijelaskan di Buku 01 Bab 20",
        "Menyimpulkan tidak ada akar hanya karena tabel tandanya tidak berubah; menghapus akar ganda "
        "dari daftar penyelesaian karena tidak terlihat pada pemisahan letak; mengira metode bagi dua "
        "selalu menemukan setiap akar yang benar-benar ada di dalam selang",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.",
    ),
)
