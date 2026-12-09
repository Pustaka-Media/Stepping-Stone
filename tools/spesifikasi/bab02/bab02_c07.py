# -*- coding: utf-8 -*-
"""bab02_c07.py — Bab 7 Buku 02: Pergeseran tegak: menambah konstanta pada keluaran."""

from _umum import bab, s

BAB = bab(
    "Pergeseran tegak: menambah konstanta pada keluaran",
    "Menambah sebuah konstanta pada keluaran memindahkan seluruh kurva sejauh konstanta itu ke "
    "arah tegak tanpa mengubah bentuknya sama sekali, dan bab ini melatih pembacaan arah serta "
    "besar perpindahan itu dari tanda konstantanya, dan pembaca dilatih menggambar kurva hasil "
    "tanpa menghitung ulang titiknya dan membaca besar pergeseran dari dua gambar yang diberikan, "
    "dan pada fungsi yang range-nya terbatas, pergeseran itu memindahkan seluruh selang nilainya "
    "tanpa memperlebar selang tersebut. Operasi aljabar pada dua fungsi beserta domain irisannya "
    "tuntas di Buku 01 Bab 13.",
    s(
        "Pengaruh penambahan konstanta pada setiap titik sebuah kurva",
        "Menetapkan bahwa menambah konstanta pada keluaran memindahkan setiap titik kurva sejauh "
        "konstanta itu ke arah tegak, sehingga bentuk, lebar, dan kemiringan kurva tidak berubah sama "
        "sekali oleh pergeseran itu",
        [
            "Pengaruh penambahan konstanta positif dan negatif pada koordinat kedua tiap titik",
            "Perubahan persamaan dari y sama dengan f(x) menjadi y sama dengan f(x) tambah konstanta",
            "Akibatnya pada titik terendah serta titik potong sumbu",
        ],
        "Pergeseran tegak adalah pemindahan seluruh kurva sejajar sumbu keluaran tanpa mengubah "
        "bentuknya, dan besar pergeserannya adalah jarak tegak antara sebuah titik pada kurva asal "
        "dan titik padanannya pada kurva hasil. y = x² menjadi y = x² + 3; titik (0, 0) berpindah ke "
        "(0, 3); titik (1, 1) berpindah ke (1, 4); titik (2, 4) berpindah ke (2, 7); titik terendah "
        "berpindah dari (0, 0) ke (0, 3).",
        "Pertama ambil tiga titik pada kurva asal yaitu (0, 0), (1, 1), dan (2, 4), lalu tambahkan "
        "konstanta 3 pada koordinat kedua tiap titik sehingga diperoleh (0, 3), (1, 4), dan (2, 7), "
        "kemudian tulis persamaan hasilnya sebagai y = x² + 3 dan periksa x = 2 memberi y = 7, "
        "selanjutnya gambar kedua kurva pada satu bidang, dan simpulkan bahwa jarak tegak keduanya "
        "selalu 3 satuan",
        "Contoh: Contoh pertama menggeser y = x² naik 3 satuan yang berlaku untuk x real sehingga "
        "titik terendahnya berpindah dari (0, 0) ke (0, 3); contoh kedua menggeser y = akar(x) turun "
        "2 satuan yang berlaku untuk x ≥ 0 sehingga titik awalnya berpindah dari (0, 0) ke (0, −2) "
        "dan nilai pada x = 9 menjadi 1. Latihan: geser y = x² naik 2 satuan lalu sebutkan titik "
        "terendah yang baru.",
        "Pergeseran dibahas pada parabola dan kurva akar dengan konstanta bulat, sedangkan pergeseran "
        "pada fungsi sepotong yang tiap bagiannya ikut naik diserahkan kepada penerapan langsung "
        "tanpa dibuktikan ulang. Konstanta yang ditambahkan berupa bilangan real tetap yang sama "
        "untuk seluruh masukan, sedangkan operasi aljabar dua fungsi beserta domain irisannya tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 13.",
        "Penafsiran sebuah fungsi sebagai himpunan titik pada bidang dikerjakan di Bab 1 buku ini, "
        "sedangkan pengaruh penambahan konstanta pada keluaran sebagai operasi aljabar diberikan di "
        "Buku 01 Bab 13",
        "Menambahkan konstanta pada masukan padahal yang dimaksud adalah pergeseran tegak sehingga "
        "kurva berpindah ke arah yang salah; mengubah bentuk kurva saat menggesernya karena "
        "titik-titiknya tidak dipindah sejarak yang sama; menyatakan titik terendah kurva hasil tetap "
        "pada ketinggian semula",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pergeseran tegak.",
    ),
    s(
        "Arah dan besar pergeseran yang dibaca dari tanda konstantanya",
        "Melatih membaca arah dan besar sebuah pergeseran tegak langsung dari tanda dan nilai "
        "konstantanya, termasuk membedakan konstanta positif yang menaikkan kurva dari konstanta "
        "negatif yang menurunkannya",
        [
            "Hubungan tanda konstanta dengan arah perpindahan",
            "Pembacaan besar pergeseran sebagai jarak dua titik padanan",
            "Pengaruhnya pada range sebuah fungsi",
            "Keadaan khusus konstanta nol yang tidak memindahkan apa pun",
        ],
        "Arah pergeseran tegak adalah ke atas bila konstantanya positif dan ke bawah bila "
        "konstantanya negatif, sedangkan besar pergeserannya adalah nilai mutlak konstanta itu diukur "
        "dalam satuan sumbu keluaran. y = x² + 3 naik 3 satuan; y = x² − 1 turun 1 satuan dengan "
        "nilai −1 pada x = 0; y = x² + 0 berimpit dengan kurva asal; range y ≥ 0 berubah menjadi y ≥ "
        "3 untuk pergeseran naik 3.",
        "Pertama baca tanda konstanta pada persamaan hasilnya yaitu positif untuk y = x² + 3 dan "
        "negatif untuk y = x² − 1, lalu nyatakan arahnya sebagai naik 3 dan turun 1, kemudian periksa "
        "dengan satu titik padanan yaitu (0, 0) menjadi (0, 3) dan menjadi (0, −1), selanjutnya tulis "
        "perubahan range-nya dari y ≥ 0 menjadi y ≥ 3, dan simpulkan bahwa tanda konstanta selalu "
        "searah dengan perpindahan kurva",
        "Contoh: Contoh pertama membaca y = x² + 5 yang berlaku untuk x real sebagai kenaikan 5 "
        "satuan dengan titik terendah (0, 5); contoh kedua membaca y = |x| − 4 yang berlaku untuk x "
        "real sebagai penurunan 4 satuan dengan titik sudut (0, −4) dan nilai 0 pada x = −4 serta "
        "pada x = 4. Latihan: sebutkan arah dan besar pergeseran y = |x| + 3 dari grafik y = |x|.",
        "Pembacaan arah dilakukan pada konstanta bulat positif, negatif, dan nol, sedangkan konstanta "
        "yang bergantung pada masukan dinyatakan bukan pergeseran dan tidak digambar di subbab ini. "
        "Persamaan hasil ditulis dalam bentuk keluaran sama dengan aturan tambah konstanta, sedangkan "
        "pembacaan pergeseran dari dua gambar tanpa persamaan apa pun tidak dibahas di sini karena "
        "tuntas di: Subbab D di bab ini.",
        "Simetri terhadap sumbu tegak yang tidak rusak oleh pergeseran tegak dikerjakan di Bab 6 buku "
        "ini, sedangkan sifat nilai mutlak yang menjadi contoh kedua diberikan di Buku 01 Bab 2",
        "Membaca konstanta positif sebagai penurunan karena terbiasa dengan arah berlawanan pada "
        "pergeseran mendatar; menyatakan besar pergeseran dari selisih dua titik yang bukan titik "
        "padanan sehingga jaraknya keliru; menganggap konstanta nol tetap memindahkan kurva sejauh "
        "nol ke arah tertentu yang harus digambar ulang",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pergeseran tegak.",
    ),
    s(
        "Menggambar grafik yang digeser tanpa menghitung ulang titiknya",
        "Melatih menggambar grafik hasil pergeseran tegak tanpa menghitung ulang seluruh titiknya, "
        "yaitu dengan memindahkan titik-titik kunci kurva asal lalu melukis bentuk yang sama melalui "
        "titik-titik yang sudah berpindah itu",
        [
            "Pemilihan titik kunci yang dipindahkan lebih dulu yaitu titik terendah, titik potong sumbu, "
            "dan titik sudut",
            "Cara melukis ulang bentuk asal melalui titik hasil pindahan",
            "Pemeriksaan satu titik biasa sebagai penguji",
        ],
        "Titik kunci adalah titik yang letaknya menentukan gambar sebuah kurva, misalnya titik "
        "terendah sebuah parabola atau titik sudut sebuah kurva nilai mutlak, dan memindahkan kurva "
        "berarti memindahkan titik-titik kuncinya lebih dulu. kurva asal y = |x| bertitik sudut (0, "
        "0); hasil geser y = |x| + 2 bertitik sudut (0, 2); titik (3, 3) berpindah ke (3, 5); titik "
        "(−2, 2) berpindah ke (−2, 4).",
        "Pertama tandai titik kunci kurva asal yaitu titik sudut (0, 0) pada y = |x|, lalu pindahkan "
        "titik itu sejauh konstanta sehingga menjadi (0, 2) untuk y = |x| + 2, kemudian lukis dua "
        "ruas garis dengan kemiringan yang sama seperti asal yaitu naik 1 ke kanan dan turun 1 ke "
        "kiri, selanjutnya uji titik (3, 5) dengan aturannya yaitu |3| + 2 = 5, dan simpulkan bahwa "
        "gambar hasil diperoleh tanpa tabel baru",
        "Contoh: Contoh pertama menggambar y = x² − 3 yang berlaku untuk x real dengan memindahkan "
        "titik terendah (0, 0) ke (0, −3) lalu melukis parabola yang sama; contoh kedua menggambar y "
        "= akar(x) + 1 yang berlaku untuk x ≥ 0 dengan memindahkan titik awal (0, 0) ke (0, 1) dan "
        "titik (4, 2) ke (4, 3). Latihan: gambar y = x² − 4 dengan memindahkan titik terendahnya, "
        "bukan menghitung ulang setiap titik.",
        "Pelukisan dikerjakan pada parabola, kurva nilai mutlak, dan kurva akar, sedangkan titik "
        "kunci sebuah kurva yang belum dikenal bentuk dasarnya dicari dari tabel kecil dan bukan dari "
        "analisis. Bentuk kurva asal sudah dikenal dan titik kuncinya terbaca dari gambarnya, "
        "sedangkan pengenalan fungsi dasar di dalam sebuah rumus majemuk tidak dibahas di sini karena "
        "tuntas di: Bab 19 buku ini yang didefinisikan pada bab sketsa gabungan dari rumus ke gambar.",
        "Melukis separuh kurva lalu mencerminkannya dengan bantuan simetri dikerjakan di Bab 6 buku "
        "ini, sedangkan bentuk kurva akar sebagai fungsi dasar yang digeser diberikan di Buku 01 Bab "
        "4",
        "Menghitung ulang tabel lengkap untuk kurva hasil padahal bentuknya sama persis dengan kurva "
        "asal; memindahkan titik kunci tetapi mengubah kemiringan ruasnya sehingga bentuk hasil "
        "berbeda dari asalnya; lupa memindahkan titik potong sumbu sehingga gambar hasil tampak "
        "bergeser sebagian saja",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pergeseran tegak.",
    ),
    s(
        "Membaca besar pergeseran dari dua gambar yang diberikan",
        "Melatih membaca besar dan arah sebuah pergeseran tegak dari dua gambar yang diberikan tanpa "
        "persamaan apa pun, dengan membandingkan titik-titik padanan yang dikenali pada kedua gambar "
        "itu",
        [
            "Pemilihan titik yang dikenali pada kedua gambar yaitu titik terendah atau titik sudut",
            "Pengukuran jarak tegak antara keduanya",
            "Penentuan arah dari urutan letaknya",
            "Penulisan persamaan hasil bila persamaan asalnya diketahui",
        ],
        "Dua titik disebut padanan bila keduanya berasal dari masukan yang sama pada kurva asal dan "
        "pada kurva hasil, dan pergeseran tegak antara dua gambar adalah jarak tegak sebuah pasangan "
        "padanan mana pun karena jarak itu sama untuk semua pasangan. gambar asal bertitik terendah "
        "(0, 0); gambar hasil bertitik terendah (0, 3); jarak tegaknya 3 satuan; persamaan berubah "
        "dari y = x² menjadi y = x² + 3; titik padanan lain (2, 4) dan (2, 7).",
        "Pertama kenali satu titik pada kedua gambar yaitu titik terendah (0, 0) dan (0, 3), lalu "
        "ukur jarak tegaknya sehingga diperoleh 3 satuan ke atas, kemudian periksa pasangan padanan "
        "kedua yaitu (2, 4) dan (2, 7) yang jaraknya juga 3, selanjutnya nyatakan pergeserannya "
        "sebagai naik 3, dan simpulkan persamaan hasilnya yaitu y = x² + 3 bila asal adalah y = x²",
        "Contoh: Contoh pertama membandingkan parabola bertitik terendah (0, 0) dan (0, −2) yang "
        "berlaku untuk x real dan membaca pergeseran turun 2 satuan; contoh kedua membandingkan kurva "
        "nilai mutlak bertitik sudut (0, 1) dan (0, 4) yang berlaku untuk x real dan membaca "
        "pergeseran naik 3 satuan lalu memeriksanya pada titik (2, 3) dan (2, 6). Latihan: dua "
        "parabola bertitik terendah (0, 1) dan (0, −3); sebutkan besar pergeserannya.",
        "Kedua gambar yang dibandingkan mempunyai skala sumbu yang sama, dan pembacaan dinyatakan "
        "mustahil bila kedua gambar memakai skala yang berbeda tanpa keterangan tambahan. Kedua "
        "gambar digambar pada bidang dan skala yang sama serta bentuknya berimpit sesudah digeser, "
        "sedangkan penentuan skala sebuah sumbu dari dua titik bertanda tidak dibahas di sini karena "
        "tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik.",
        "Kalibrasi pembacaan grafik beserta skala sumbunya dikerjakan di Bab 2 buku ini, sedangkan "
        "pembacaan domain dan range yang ikut berpindah bersama kurvanya digarap di Buku 01 Bab 11",
        "Mengukur jarak dua titik yang bukan padanan sehingga besar pergeseran yang terbaca "
        "bergantung pada titik yang dipilih; membaca arah pergeseran dari letak kurva hasil tanpa "
        "memeriksa masukan yang sama; menyimpulkan dua gambar berbeda hanya bergeser padahal "
        "bentuknya juga berubah lebar",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pergeseran tegak.",
    ),
    s(
        "Kasus batas: pergeseran tegak pada fungsi yang range-nya terbatas",
        "Menguji batas pergeseran tegak pada fungsi yang range-nya terbatas, yaitu keadaan ketika "
        "seluruh kurva berpindah tetapi himpunan nilai yang tercapainya tetap sebuah selang terbatas "
        "yang hanya berganti tempat",
        [
            "Pergeseran sebuah gelombang yang nilainya terkurung antara dua batas",
            "Perubahan batas atas dan batas bawah range-nya",
            "Kurva datar yang bergeser tanpa berubah bentuk",
            "Akibatnya pada nilai terbesar yang dapat dicapai",
        ],
        "Range terbatas adalah himpunan nilai yang terkurung di antara satu batas bawah dan satu "
        "batas atas, dan menggeser kurva dengan range terbatas memindahkan kedua batas itu sejauh "
        "konstanta yang sama tanpa memperlebar selangnya. y = sin x mempunyai range −1 ≤ y ≤ 1; y = "
        "sin x + 2 mempunyai range 1 ≤ y ≤ 3; titik tertingginya berpindah dari ketinggian 1 ke "
        "ketinggian 3; kurva datar y = 1 menjadi y = 4 sesudah naik 3.",
        "Pertama baca batas range kurva asal yaitu −1 ≤ y ≤ 1 untuk y = sin x, lalu tambahkan "
        "konstanta 2 pada kedua batas sehingga diperoleh 1 ≤ y ≤ 3, kemudian periksa titik "
        "tertingginya yang berpindah dari 1 menjadi 3 dan titik terendahnya dari −1 menjadi 1, "
        "selanjutnya nyatakan lebar range sebelum dan sesudah yaitu tetap 2 satuan, dan simpulkan "
        "bahwa pergeseran memindahkan range tanpa mengubah lebarnya",
        "Contoh: Contoh pertama menggeser y = sin x naik 2 satuan yang berlaku untuk x real sehingga "
        "range-nya berubah dari −1 ≤ y ≤ 1 menjadi 1 ≤ y ≤ 3; contoh kedua menggeser gelombang yang "
        "terkurung antara −3 dan 3 turun 1 satuan yang berlaku untuk x real sehingga batasnya menjadi "
        "−4 dan 2 dengan nilai tengah −1. Latihan: sebutkan range y = cos x + 2 sesudah pergeseran "
        "tegak.",
        "Fungsi yang range-nya terbatas dibahas lewat gelombang sinus dan kurva datar, sedangkan "
        "pembuktian keterbatasan range sebuah aturan tidak dikerjakan karena keterbatasan itu dibaca "
        "dari gambarnya. Range kurva asal sudah terbaca dari gambarnya dan konstantanya tetap, "
        "sedangkan pembacaan puncak dan lembah sebuah grafik berosilasi tidak dibahas di sini karena "
        "tuntas di: Bab 17 buku ini yang didefinisikan pada bab pembacaan grafik fungsi berosilasi.",
        "Pembacaan range langsung dari sebuah grafik dikerjakan di Bab 3 buku ini, sedangkan "
        "gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di Buku 01 Bab 15",
        "Menyatakan range hasil pergeseran ikut melebar karena kurvanya tampak lebih tinggi dari "
        "sebelumnya; hanya memindahkan batas atas range dan membiarkan batas bawahnya tetap pada "
        "tempat semula; menganggap fungsi berange terbatas menjadi tak terbatas sesudah digeser naik "
        "berapa pun besar konstantanya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pergeseran tegak.",
    ),
)
