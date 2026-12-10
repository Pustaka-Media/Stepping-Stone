# -*- coding: utf-8 -*-
"""bab02_c22.py — Bab 22 Buku 02: Sintesis: memilih transformasi dan menilai sebuah sketsa."""

from _umum import bab, s

BAB = bab(
    "Sintesis: memilih transformasi dan menilai sebuah sketsa",
    "Seluruh alat buku ini disatukan dalam satu peta keputusan yang memilih transformasi dari "
    "bentuk yang tampak, menuliskan aturan sebuah grafik beserta syarat keberlakuannya, dan "
    "menelaah satu fungsi dari gambar sampai persamaan lalu kembali ke gambar, dan sembilan "
    "sketsa keliru dihadirkan dengan titik kegagalan masing-masing yang berbeda supaya penilaian "
    "sebuah sketsa selalu menunjuk langkah yang gagal dan bukan sekadar menyatakan salah, dan bab "
    "ini tidak menambah konsep baru, dan grafik yang seluruh transformasinya saling meniadakan "
    "dihadirkan sebagai kasus batas penutup. Bab ini tidak menambah konsep baru dan tidak "
    "mengulang penurunan; bahan latihannya disusun dari Bab 1 sampai Bab 21 buku ini dan dari "
    "alat baca grafik Buku 01.",
    s(
        "Peta keputusan memilih transformasi dari bentuk yang tampak",
        "Menyediakan peta keputusan memilih transformasi dari bentuk yang tampak, yaitu urutan "
        "pertanyaan tentang fungsi dasar, titik kunci, skala, dan pencerminan yang dijawab satu demi "
        "satu sampai daftar transformasi lengkap",
        [
            "Empat pertanyaan berurutan beserta jawaban yang menunjuk transformasi berikutnya, keadaan "
            "ketika satu pertanyaan tidak dapat dijawab dari gambar, dan perbedaan peta keputusan ini "
            "dengan daftar langkah menggambar yang sudah dibakukan",
            "Peta yang sama juga menampung kalibrasi sumbu dan satuan, empat representasi fungsi, simetri "
            "dan bentuk tangga, komposisi dan pengulangannya, serta grafik berosilasi sebagai bahan yang "
            "ikut dinilai",
        ],
        "Peta keputusan adalah urutan pertanyaan yang dijawab berurutan untuk menentukan transformasi "
        "sebuah gambar, dan tiap jawaban pada peta itu menyempitkan pilihan langkah berikutnya sampai "
        "daftar transformasinya lengkap. gambar bertitik sudut (1, 3) dan melalui (0, 1) serta (3, "
        "−1) menjawab nilai mutlak, kanan 1 dan naik 3, skala 2, dan cermin; urutan pertanyaannya "
        "menghasilkan y = −2|x − 1| + 3 dengan nilai −1 pada x = 3.",
        "Pertama jawab pertanyaan fungsi dasar dari siluet gambar yaitu nilai mutlak karena kedua "
        "cabangnya lurus dan bertemu patah, lalu jawab pertanyaan titik kunci yaitu (1, 3) yang "
        "memberi kanan 1 dan naik 3, kemudian jawab pertanyaan skala dan cermin dari titik (0, 1) "
        "sehingga (1 − 3) dibagi 1 = −2, selanjutnya tuliskan daftar lengkapnya, dan simpulkan "
        "persamaannya yaitu y = −2|x − 1| + 3",
        "Contoh: Contoh pertama menjalankan peta keputusan pada gambar nilai mutlak bertitik sudut "
        "(1, 3) yang berlaku untuk x real dan memperoleh y = −2|x − 1| + 3; contoh kedua menjalankan "
        "peta yang sama pada parabola bertitik terendah (2, −1) yang berlaku untuk x real dan "
        "memperoleh y = 2(x − 2)² − 1 dari titik (0, 7). Latihan: jalankan peta keputusan pada gambar "
        "berbentuk V bertitik sudut (2, 1) lalu tuliskan rumusnya.",
        "Peta keputusan dipakai pada gambar parabola, nilai mutlak, akar, dan gelombang, sedangkan "
        "gambar yang fungsi dasarnya tidak dikenali dinyatakan berhenti pada pertanyaan pertama dan "
        "bukan diterka transformasinya. Gambar yang dinilai berasal dari satu fungsi dasar yang "
        "ditransformasikan, sedangkan memilih transformasi dan menilai sketsa pada bab ini adalah "
        "gabungan alat bab-bab sebelumnya dan tidak ada materi yang didelegasikan ke bab lain dari "
        "buku ini.",
        "Memilih fungsi dasar dari bentuk keseluruhan sebuah gambar dikerjakan di Bab 15 buku ini, "
        "sedangkan bentuk parabola beserta titik baliknya yang menjadi contoh peta keputusan "
        "diberikan di Buku 01 Bab 9",
        "Menjawab pertanyaan skala sebelum fungsi dasar dan titik kuncinya tetap sehingga skala yang "
        "terbaca tercampur pergeseran; melompati pertanyaan yang jawabannya tidak tampak lalu menebak "
        "transformasi yang seharusnya ditentukan olehnya; memakai peta keputusan sebagai daftar "
        "langkah menggambar sehingga urutan pengerjaan gambarnya kacau",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 sintesis transformasi.",
    ),
    s(
        "Menulis aturan sebuah grafik beserta syarat keberlakuannya",
        "Melatih menulis aturan sebuah grafik beserta syarat keberlakuannya dalam satu jawaban yang "
        "utuh, yaitu aturan, domain, dan satu kalimat tentang apa yang tidak diklaim oleh aturan "
        "tersebut di luar gambar yang tersedia",
        [
            "Penulisan aturan hasil peta keputusan",
            "Penulisan domain dari ujung dan lubang yang tampak",
            "Pernyataan batas berupa selang gambar atau rentang data",
            "Kalimat penutup yang menyebut pengujian yang sudah dilakukan",
        ],
        "Aturan beserta syarat keberlakuannya adalah penulisan satu fungsi bersama himpunan masukan "
        "tempat aturan itu dinyatakan berlaku, dan syarat itu adalah bagian dari jawaban dan bukan "
        "keterangan tambahan yang boleh dihilangkan. jawaban untuk gambar parabola adalah y = 2(x − "
        "2)² − 1 yang berlaku untuk x real dengan pengujian pada (4, 7); jawaban untuk gambar "
        "terpotong adalah aturan yang sama yang berlaku untuk 0 ≤ x ≤ 2; jawaban berlubang menuliskan "
        "x ≠ 1 untuk garis y = x + 1.",
        "Pertama tuliskan aturan hasil peta keputusan yaitu y = 2(x − 2)² − 1, lalu tuliskan "
        "domainnya dari gambar yaitu seluruh bilangan real bila gambar tidak berujung dan tidak "
        "berlubang, kemudian tuliskan batas keberlakuannya yaitu selang gambar 0 ≤ x ≤ 2 bila gambar "
        "terpotong, selanjutnya sebutkan titik pengujinya yaitu (4, 7) di luar selang atau (1, 1) di "
        "dalam selang, dan simpulkan bahwa jawaban itu lengkap karena aturan dan syaratnya tertulis "
        "bersama",
        "Contoh: Contoh pertama menuliskan y = −2|x − 1| + 3 yang berlaku untuk x real beserta "
        "pengujian pada x = 3 yang memberi −1; contoh kedua menuliskan y = x + 1 yang berlaku untuk x "
        "≠ 1 beserta lubang pada (1, 2) sebagai syarat yang tidak boleh hilang dari jawaban. Latihan: "
        "tuliskan aturan grafik garis melalui (0, 1) dan (2, 5) beserta syarat keberlakuannya.",
        "Jawaban utuh disusun untuk gambar kurva utuh dan untuk gambar terpotong, sedangkan jawaban "
        "untuk sebaran titik pengamatan menambahkan rentang data sebagai syarat utamanya. Gambar atau "
        "sebaran yang dijawab memuat keterangan tentang ujung, lubang, atau rentang datanya, "
        "sedangkan membangun persamaan fungsi dari grafiknya beserta titik kuncinya tidak dibahas di "
        "sini karena tuntas di: Bab 15 buku ini pada pembangunan persamaan dari grafik.",
        "Batas keberlakuan sebuah kecocokan pada rentang datanya dikerjakan di Bab 21 buku ini, "
        "sedangkan penyusunan sebuah fungsi model dari kendala yang berlaku di luar rentang gambar "
        "diberikan di Buku 01 Bab 24",
        "Menuliskan aturan tanpa domain sehingga lubang dan ujung gambar hilang dari jawaban; "
        "menyatakan keberlakuan pada seluruh bilangan real untuk aturan yang berasal dari gambar "
        "terpotong; menuliskan syarat keberlakuan tetapi tidak menyebutkan pengujian apa pun yang "
        "sudah dilakukan",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 sintesis transformasi.",
    ),
    s(
        "Satu fungsi ditelaah dari gambar sampai persamaan lalu kembali ke gambar",
        "Menelaah satu fungsi secara utuh dari gambar sampai persamaan lalu kembali ke gambar, yaitu "
        "menjalankan seluruh alur kerja buku ini pada satu contoh tanpa melompat satu langkah pun dan "
        "mencatat hasil tiap langkah",
        [
            "Pembacaan gambar awal, pemilihan fungsi dasar, penentuan transformasi, penulisan persamaan",
            "Penggambaran kembali dari persamaan",
            "Pembandingan gambar kedua dengan gambar awal titik demi titik",
        ],
        "Telaah utuh adalah pengerjaan satu fungsi melalui arah gambar ke persamaan dan kembali ke "
        "gambar, dan telaah itu selesai bila gambar yang dihasilkan dari persamaan berimpit dengan "
        "gambar asal pada titik-titik yang diperiksa. gambar awal bertitik sudut (1, 3) dan melalui "
        "(0, 1) serta (2, 1); persamaannya y = −2|x − 1| + 3; gambar kembali memberi (3, −1) dan (−1, "
        "−1); perbandingan pada lima masukan −1, 0, 1, 2, 3 memberi −1, 1, 3, 1, −1.",
        "Pertama baca gambar awal dan catat titik sudutnya (1, 3) beserta dua titik cabang (0, 1) dan "
        "(2, 1), lalu susun persamaannya sehingga diperoleh y = −2|x − 1| + 3, kemudian gambar "
        "kembali dari persamaan itu dengan menandai titik sudut dan titik cabangnya, selanjutnya "
        "bandingkan nilai pada lima masukan yaitu −1, 1, 3, 1, −1 untuk x = −1, 0, 1, 2, 3, dan "
        "simpulkan bahwa kedua gambar menyatakan fungsi yang sama",
        "Contoh: Contoh pertama menelaah gambar nilai mutlak bertitik sudut (1, 3) yang berlaku untuk "
        "x real sampai kembali ke gambar yang sama melalui y = −2|x − 1| + 3; contoh kedua menelaah "
        "parabola bertitik terendah (2, −1) yang berlaku untuk x real sampai kembali melalui y = 2(x "
        "− 2)² − 1 dengan pemeriksaan pada (4, 7). Latihan: telaah gambar parabola berpuncak (1, 2) "
        "sampai rumus lalu kembali ke gambar.",
        "Satu fungsi yang ditelaah adalah nilai mutlak bertransformasi tiga, sedangkan fungsi kedua "
        "yang ditelaah pembaca sendiri dinyatakan mengikuti alur yang sama dan tidak dibimbing "
        "langkahnya. Fungsi yang ditelaah mempunyai gambar dan persamaan yang keduanya dapat "
        "diperiksa pada titik yang sama, sedangkan grafik sebagai alat periksa hasil numerik dan "
        "aljabar tidak dibahas di sini karena tuntas di: Bab 20 buku ini pada grafik sebagai alat "
        "periksa.",
        "Membangun persamaan fungsi dari grafiknya dikerjakan di Bab 15 buku ini, sedangkan operasi "
        "aljabar pada dua fungsi yang menjadi dasar pemeriksaan titiknya diberikan di Buku 01 Bab 13",
        "Menghentikan telaah sesudah persamaan tersusun tanpa menggambarnya kembali sehingga "
        "kesalahan tanda tidak terlihat; membandingkan gambar kembali hanya pada titik kunci yang "
        "memang dipakai menyusun persamaan; menyatakan telaah selesai padahal satu cabang gambar "
        "kembali belum diperiksa",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 sintesis transformasi.",
    ),
    s(
        "Sembilan sketsa keliru dan titik kegagalan masing-masing",
        "Menghadirkan sembilan sketsa keliru yang titik kegagalannya masing-masing berbeda, yaitu "
        "latihan menilai gambar orang lain dengan menunjuk satu langkah alur kerja yang gagal dan "
        "bukan sekadar menyatakan sketsanya salah",
        [
            "Sembilan kegagalan yang meliputi fungsi dasar yang salah",
            "Arah pergeseran mendatar yang terbalik",
            "Skala yang terbaca dari ketinggian mutlak, lubang yang tertutup",
            "Loncatan yang dihubungkan ruas tegak",
            "Amplitudo yang dibaca dari puncak bersumbu terpotong",
            "Aturan yang diperpanjang keluar selang",
            "Titik sudut yang dilicinkan",
            "Domain hasil operasi yang ditulis sebagai gabungan",
        ],
        "Titik kegagalan sebuah sketsa adalah langkah paling awal pada alur kerja yang membuat sketsa "
        "itu menyimpang dari aturan atau gambar yang seharusnya, dan penilaian sebuah sketsa adalah "
        "penunjukan titik kegagalan itu beserta alasannya. sketsa keliru pertama melicinkan titik "
        "sudut (1, 3) dari y = −2|x − 1| + 3; sketsa kedua menutup lubang (1, 2) pada garis y = x + 1 "
        "untuk x ≠ 1; sketsa ketiga menghubungkan loncatan pada x = 2 dari 3 ke 5 dengan satu ruas "
        "tegak; ketiganya gagal pada tiga langkah yang berbeda.",
        "Pertama tentukan aturan atau gambar acuan sketsa misalnya y = −2|x − 1| + 3 dengan titik "
        "sudut (1, 3), lalu periksa sketsa langkah demi langkah mulai dari fungsi dasar sampai "
        "penandaan cacatnya, kemudian tandai langkah pertama yang menyimpang misalnya titik sudut "
        "yang dilicinkan, selanjutnya tuliskan perbaikannya dalam satu kalimat, dan simpulkan bahwa "
        "penilaian berhenti pada kegagalan pertama itu",
        "Contoh: Contoh pertama menilai sketsa yang menutup lubang (1, 2) yang berlaku untuk x ≠ 1 "
        "dan menunjuk langkah penandaan cacat sebagai kegagalannya; contoh kedua menilai sketsa yang "
        "menggeser y = (x − 2)² ke kiri yang berlaku untuk x real dan menunjuk arah pergeseran "
        "mendatar sebagai kegagalan pertamanya. Latihan: sebutkan titik kegagalan sketsa yang "
        "menghapus lubang pada x = 2.",
        "Tiap sketsa keliru dinilai dengan menunjuk langkah yang gagal dan perbaikan satu kalimat, "
        "sedangkan sketsa yang gagal pada lebih dari satu langkah dinyatakan gugur pada langkah "
        "pertamanya. Sketsa yang dinilai disertai aturan atau gambar acuannya, sedangkan membaca "
        "cacat sebuah gambar dari sketsa yang dibuat orang lain tidak dibahas di sini karena tuntas "
        "di: Bab 18 buku ini pada penandaan lubang dan loncatan.",
        "Membaca cacat sebuah gambar dari sketsa yang dibuat orang lain dikerjakan di Bab 18 buku "
        "ini, sedangkan fungsi rasional dan titik lubang terhapuskan yang menjadi salah satu cacat "
        "acuan diberikan di Buku 01 Bab 21",
        "Menyatakan sebuah sketsa salah tanpa menunjuk langkah yang gagal sehingga pembuatnya tidak "
        "tahu yang harus diperbaiki; memperbaiki langkah yang belakangan padahal langkah yang lebih "
        "awal sudah membuat seluruh sketsa menyimpang; menilai sketsa dari kesan keseluruhannya dan "
        "bukan dari titik yang dapat diperiksa",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 sintesis transformasi.",
    ),
    s(
        "Kasus batas: grafik yang seluruh transformasinya saling meniadakan",
        "Menghadirkan grafik yang seluruh transformasinya saling meniadakan, yaitu gabungan yang "
        "sesudah dihitung ternyata mengembalikan fungsi dasarnya sehingga gambar hasil berimpit "
        "dengan gambar asal dan daftar langkahnya tampak bekerja tanpa hasil",
        [
            "Pasangan pergeseran yang berlawanan arah dan sama besar",
            "Pasangan skala yang hasil kalinya satu",
            "Pencerminan yang diterapkan dua kali",
            "Cara menyederhanakan daftar langkah sebelum menggambar agar langkah yang meniadakan tidak "
            "digambar dua kali",
        ],
        "Transformasi yang saling meniadakan adalah dua transformasi yang diterapkan berurutan dan "
        "mengembalikan setiap titik ke tempatnya semula, sehingga gabungan keduanya sama dengan tidak "
        "melakukan apa pun pada kurva. geser kanan 2 lalu kiri 2 mengembalikan titik (1, 1) ke (1, "
        "1); skala tegak 2 lalu setengah memberi faktor hasil 2 dikali 0,5 = 1; cermin dua kali pada "
        "y = x² − 4 mengembalikan titik (0, −4) ke (0, −4); gabungan bersihnya adalah aturan asal.",
        "Pertama tuliskan daftar langkah gabungan pada y = x² misalnya kanan 2, naik 3, kiri 2, turun "
        "3, lalu pasangkan langkah yang berlawanan pada koordinat yang sama yaitu kanan 2 dengan kiri "
        "2 dan naik 3 dengan turun 3, kemudian coret kedua pasangan itu karena faktor bersihnya 2 "
        "dikali 0,5 = 1 untuk skala dan selisih pergeserannya 2 − 2 = 0, selanjutnya periksa titik "
        "(1, 1) yang kembali ke (1, 1) sesudah keempat langkah, dan simpulkan bahwa aturan bersihnya "
        "adalah fungsi dasar tanpa transformasi",
        "Contoh: Contoh pertama menyederhanakan gabungan kanan 2 dan kiri 2 pada y = x² yang berlaku "
        "untuk x real menjadi aturan asal dengan titik (1, 1) yang tidak berpindah; contoh kedua "
        "menyederhanakan skala tegak 2 yang diikuti skala tegak setengah pada sebuah gelombang yang "
        "berlaku untuk x real menjadi amplitudo semula yaitu 3. Latihan: jelaskan mengapa gabungan "
        "geser kanan 2 dan kiri 2 menghasilkan aturan asal.",
        "Peniadaan dibahas pada pasangan yang menyentuh koordinat yang sama dan pada pencerminan "
        "ganda, sedangkan gabungan tiga langkah yang hasil bersihnya satu langkah dinyatakan dibaca "
        "dari hasil penyederhanaan daftarnya. Pasangan yang meniadakan menyentuh koordinat yang sama "
        "dan tidak diselingi transformasi pada koordinat itu, sedangkan dua transformasi yang dapat "
        "ditukar tanpa mengubah hasil tidak dibahas di sini karena tuntas di: Bab 11 buku ini pada "
        "gabungan transformasi dan urutannya.",
        "Dua transformasi yang dapat ditukar tanpa mengubah hasil dikerjakan di Bab 11 buku ini, "
        "sedangkan operasi aljabar pada dua fungsi yang menjadi dasar daftar langkah itu diberikan di "
        "Buku 01 Bab 13",
        "Menggambar seluruh langkah yang saling meniadakan satu demi satu sehingga kesalahan gambar "
        "antara menumpuk tanpa guna; mencoret dua langkah yang berlawanan arah tetapi besarnya "
        "berbeda; menganggap gabungan yang hasilnya berimpit dengan asal berarti daftar langkahnya "
        "pasti kosong padahal langkahnya ada dan saling meniadakan",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 sintesis transformasi.",
    ),
)
