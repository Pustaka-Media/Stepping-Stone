# -*- coding: utf-8 -*-
"""bab02_c13.py — Bab 13 Buku 02: Pencerminan grafik, nilai mutlak, dan titik sudut tajam."""

from _umum import bab, s

BAB = bab(
    "Pencerminan grafik, nilai mutlak, dan titik sudut tajam",
    "Pencerminan terhadap kedua sumbu ditetapkan sebagai perkalian negatif pada keluaran dan "
    "sebagai penggantian tanda pada masukan, lalu dua peletakan nilai mutlak pada sebuah aturan "
    "dibedakan akibatnya pada gambar, dan nilai mutlak pada keluaran melipat bagian kurva yang "
    "berada di bawah sumbu ke atas, sedangkan nilai mutlak pada masukan melipat bagian kanan "
    "kurva ke sisi kiri, dan titik sudut tajam tempat dua bagian kurva bertemu dihadirkan sebagai "
    "ciri bentuk yang khas dari nilai mutlak. Sifat aljabar nilai mutlak tuntas di Buku 01 Bab 2; "
    "penulisannya sebagai aturan sepotong tuntas di Buku 01 Bab 18.",
    s(
        "Pencerminan terhadap sumbu mendatar sebagai perkalian negatif pada keluaran",
        "Menetapkan pencerminan terhadap sumbu mendatar sebagai perkalian negatif pada keluaran, "
        "yaitu membalik tanda ketinggian setiap titik sehingga bagian kurva di atas sumbu bertukar "
        "tempat dengan bagian di bawahnya",
        [
            "Pengaruh tanda negatif pada koordinat kedua tiap titik",
            "Titik yang tidak berpindah yaitu titik pada sumbu masukan",
            "Berubahnya titik tertinggi menjadi titik terendah",
            "Penulisan persamaan hasil pencerminan",
        ],
        "Pencerminan terhadap sumbu mendatar adalah pemetaan tiap titik kurva ke titik dengan masukan "
        "yang sama dan ketinggian berlawanan tanda, sehingga kurva hasil adalah bayangan cermin kurva "
        "asal pada sumbu masukan. y = x² − 4 menjadi y = −(x² − 4) = −x² + 4; titik (0, −4) berpindah "
        "ke (0, 4); titik (1, −3) berpindah ke (1, 3); akar −2 dan 2 tidak berpindah; titik tertinggi "
        "hasil adalah (0, 4).",
        "Pertama ambil titik (0, −4) dan (1, −3) pada y = x² − 4, lalu balik tanda ketinggian tiap "
        "titik sehingga diperoleh (0, 4) dan (1, 3), kemudian tulis persamaan hasilnya sebagai y = "
        "−(x² − 4) = −x² + 4 dan periksa x = 1 memberi y = 3, selanjutnya catat bahwa akar −2 dan 2 "
        "tetap pada tempatnya, dan simpulkan bahwa kurva berbalik arah buka",
        "Contoh: Contoh pertama mencerminkan y = x² − 4 yang berlaku untuk x real sehingga titik "
        "terendah (0, −4) menjadi titik tertinggi (0, 4); contoh kedua mencerminkan gelombang yang "
        "puncaknya 3 dan lembahnya −3 yang berlaku untuk x real sehingga puncak dan lembahnya "
        "bertukar tempat. Latihan: tentukan pencerminan grafik y = x² − 2 terhadap sumbu x.",
        "Pencerminan dibahas pada parabola dan kurva akar dengan satu tanda negatif, sedangkan "
        "pencerminan gabungan terhadap kedua sumbu sekaligus dinyatakan sebagai penerapan dua langkah "
        "dan bukan aturan baru. Kurva asal digambar lengkap pada selang yang dibahas, sedangkan sifat "
        "aljabar nilai mutlak yang berkaitan dengan pembalikan tanda tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 2.",
        "Skala tegak dengan faktor negatif sebagai gabungan skala dan pencerminan dikerjakan di Bab 9 "
        "buku ini, sedangkan perkalian keluaran sebagai operasi aljabar pada sebuah fungsi diberikan "
        "di Buku 01 Bab 13",
        "Membalik tanda masukan padahal yang dicerminkan adalah sumbu mendatar sehingga kurva "
        "tertukar sisi dan bukan terbalik tinggi; memindahkan akar kurva seolah-olah titik pada sumbu "
        "ikut menjauh dari sumbu; menuliskan persamaan hasil tanpa tanda kurung sehingga hanya suku "
        "pertama yang berbalik tanda",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pencerminan dan nilai mutlak.",
    ),
    s(
        "Pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan",
        "Menetapkan pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan, yaitu "
        "menukar sisi kiri dan sisi kanan kurva sedangkan ketinggian setiap titik yang berpindah "
        "tidak berubah sama sekali",
        [
            "Pengaruh penggantian masukan dengan negatifnya pada koordinat pertama tiap titik",
            "Titik yang tidak berpindah yaitu titik pada sumbu keluaran",
            "Tertukarnya ujung kiri dan ujung kanan sebuah cabang",
            "Hubungannya dengan sifat genap",
        ],
        "Pencerminan terhadap sumbu tegak adalah pemetaan tiap titik kurva ke titik dengan ketinggian "
        "yang sama dan masukan berlawanan tanda, sehingga kurva hasil adalah bayangan cermin kurva "
        "asal pada sumbu keluaran. y = akar(x) menjadi y = akar(−x) berdomain x ≤ 0; titik (4, 2) "
        "berpindah ke (−4, 2); titik (9, 3) berpindah ke (−9, 3); y = (x − 2)² bertitik terendah (2, "
        "0) menjadi y = (x + 2)² bertitik terendah (−2, 0).",
        "Pertama ambil titik (4, 2) dan (9, 3) pada y = akar(x), lalu balik tanda masukan tiap titik "
        "sehingga diperoleh (−4, 2) dan (−9, 3), kemudian tulis persamaan hasilnya sebagai y = "
        "akar(−x) dengan domain x ≤ 0, selanjutnya periksa bahwa ketinggian kedua titik tidak "
        "berubah, dan simpulkan bahwa cabang kurva kini membuka ke kiri",
        "Contoh: Contoh pertama mencerminkan y = akar(x) yang berlaku untuk x ≤ 0 sesudah dicerminkan "
        "dan memperoleh cabang yang melalui (−4, 2); contoh kedua mencerminkan parabola bertitik "
        "terendah (2, 0) yang berlaku untuk x real sehingga titik terendahnya berpindah ke (−2, 0) "
        "dan titik (4, 4) berpindah ke (−4, 4). Latihan: gambar y = |x − 1| lalu sebutkan titik "
        "sudutnya.",
        "Pencerminan dibahas pada kurva akar dan kurva bergeser yang tidak simetris, sedangkan "
        "parabola simetris dipakai sebagai contoh yang gambarnya tidak berubah oleh pencerminan ini. "
        "Kurva asal yang dicerminkan tidak harus simetris dan domain hasilnya ditulis ulang sesudah "
        "pencerminan, sedangkan uji aljabar sifat genap untuk kurva yang tidak berubah oleh "
        "pencerminan ini tidak dibahas di sini karena tuntas di: Buku 01 Bab 14.",
        "Simetri terhadap sumbu tegak yang menjelaskan kurva yang tidak berubah oleh pencerminan ini "
        "dikerjakan di Bab 6 buku ini, sedangkan domain sebuah fungsi akar yang berasal dari syarat "
        "di dalam akarnya diberikan di Buku 01 Bab 11",
        "Membalik tanda ketinggian padahal cerminnya adalah sumbu tegak sehingga kurva terbalik arah "
        "bukanya; menuliskan domain hasil pencerminan tetap x ≥ 0 padahal cabangnya kini membuka ke "
        "kiri untuk x ≤ 0; menganggap setiap kurva berubah gambarnya oleh pencerminan ini padahal "
        "kurva yang simetris terhadap sumbu itu berimpit dengan dirinya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pencerminan dan nilai mutlak.",
    ),
    s(
        "Nilai mutlak pada keluaran dan bagian kurva yang terlipat ke atas",
        "Menunjukkan bahwa nilai mutlak pada keluaran melipat bagian kurva yang berada di bawah sumbu "
        "masukan ke atas, sedangkan bagian yang sudah di atas dibiarkan, sehingga seluruh kurva hasil "
        "tidak pernah berada di bawah sumbu",
        [
            "Pembagian kurva pada titik potongnya dengan sumbu masukan",
            "Pelipatan ruas di bawah sumbu dengan membalik tandanya",
            "Berubahnya titik terendah menjadi titik sudut pada sumbu",
            "Range hasil yang seluruhnya tidak negatif",
        ],
        "Nilai mutlak pada keluaran mengganti setiap ketinggian negatif dengan lawannya dan "
        "mempertahankan ketinggian yang tidak negatif, sehingga kurva hasil adalah kurva asal dengan "
        "bagian bawahnya terlipat ke atas. |x² − 4| memberi 4 pada x = 0, 3 pada x = 1, 0 pada x = 2, "
        "dan 5 pada x = 3; bagian asal pada −2 < x < 2 berada di bawah sumbu; titik terendah asal (0, "
        "−4) menjadi titik sudut (0, 4) sesudah dilipat.",
        "Pertama cari akar kurva asal dari x² − 4 = 0 sehingga x = −2 dan x = 2, lalu tentukan ruas "
        "di antara kedua akar itu yang berada di bawah sumbu, kemudian balik tanda ketinggian ruas "
        "itu sehingga titik (0, −4) menjadi (0, 4) sedangkan ruas luar dibiarkan, selanjutnya periksa "
        "nilai pada x = 1 yaitu |1 − 4| = 3 dan pada x = 3 yaitu |9 − 4| = 5, dan simpulkan bahwa "
        "kurva hasil tidak mempunyai bagian di bawah sumbu",
        "Contoh: Contoh pertama melipat y = x² − 4 menjadi y = |x² − 4| yang berlaku untuk x real dan "
        "memperoleh titik sudut (0, 4) dengan nilai 0 pada x = −2 serta x = 2; contoh kedua melipat "
        "garis y = x − 3 menjadi y = |x − 3| yang berlaku untuk x real dan memperoleh titik sudut (3, "
        "0) dengan nilai 3 pada x = 0 dan pada x = 6. Latihan: tentukan rumus grafik yang merupakan "
        "cermin y = x³ terhadap sumbu y.",
        "Pelipatan dibahas pada parabola dengan dua akar dan pada satu garis yang memotong sumbu, "
        "sedangkan penulisan hasil lipatan sebagai aturan sepotong hanya disebut sebagai cara "
        "memeriksa dan bukan digarap penuh. Akar kurva asal dapat ditemukan dari gambar atau "
        "rumusnya, sedangkan penulisan nilai mutlak sebagai aturan sepotong beserta evaluasi "
        "aljabarnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18.",
        "Sifat aljabar nilai mutlak beserta penulisannya sebagai aturan sepotong diberikan di Buku 01 "
        "Bab 18, sedangkan simetri terhadap sumbu tegak yang tampak pada hasil lipatan parabola ini "
        "dikerjakan di Bab 6 buku ini",
        "Melipat seluruh kurva termasuk bagian yang sudah di atas sumbu sehingga bagian itu ikut "
        "terbalik ke bawah; menghapus bagian di bawah sumbu dan bukan melipatkannya sehingga kurva "
        "hasil kehilangan satu ruas; menyatakan range hasil lipatan masih memuat nilai negatif karena "
        "melihat gambar asalnya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pencerminan dan nilai mutlak.",
    ),
    s(
        "Nilai mutlak pada masukan dan bagian kurva yang terlipat ke samping",
        "Menunjukkan bahwa nilai mutlak pada masukan melipat bagian kurva yang berada di sisi kanan "
        "sumbu keluaran ke sisi kiri, sedangkan bagian kiri dibuang, sehingga kurva hasil selalu "
        "simetris terhadap sumbu keluaran",
        [
            "Penggantian masukan negatif dengan lawannya sebelum aturan diterapkan",
            "Pembuangan separuh kiri kurva asal",
            "Simetri hasil terhadap sumbu keluaran",
            "Perbedaan mendasar dengan nilai mutlak pada keluaran yang melipat ke arah tegak",
        ],
        "Nilai mutlak pada masukan membuat keluaran hanya bergantung pada jarak masukan dari nol, "
        "sehingga dua masukan yang berlawanan tanda selalu memberi keluaran yang sama dan kurvanya "
        "simetris terhadap sumbu keluaran. f(|x|) untuk f(t) = t² − 4 memberi 4 pada x = 0, −3 pada x "
        "= −1 dan x = 1, serta 0 pada x = −2 dan x = 2; separuh kiri kurva asal pada masukan negatif "
        "tidak dipakai; titik terendah hasil tetap (0, −4).",
        "Pertama ambil separuh kanan kurva asal yaitu titik (1, −3) dan (2, 0) pada y = x² − 4, lalu "
        "salin separuh itu ke sisi kiri dengan membalik tanda masukan sehingga diperoleh (−1, −3) dan "
        "(−2, 0), kemudian buang separuh kiri asal yang tidak sama dengan salinan itu, selanjutnya "
        "periksa f(|−1|) = 1 − 4 = −3 dan f(|2|) = 0, dan simpulkan bahwa kurva hasil simetris "
        "terhadap sumbu keluaran",
        "Contoh: Contoh pertama menerapkan nilai mutlak pada masukan y = x² − 4 yang berlaku untuk x "
        "real dan memperoleh nilai −3 pada x = −1 serta pada x = 1; contoh kedua menerapkan nilai "
        "mutlak pada masukan garis y = 2x − 2 yang berlaku untuk x real dan memperoleh huruf V "
        "bertitik terendah (0, −2) dengan nilai 2 pada x = −2 dan pada x = 2. Latihan: jelaskan "
        "mengapa |x| tidak dapat diganti dengan x tanpa memeriksa tanda.",
        "Pelipatan dibahas pada garis dan parabola yang separuh kanannya dikenal, sedangkan kurva "
        "asal yang hanya terdefinisi pada masukan negatif dinyatakan tidak mempunyai hasil lipatan "
        "yang bermakna di subbab ini. Separuh kanan kurva asal terdefinisi dan tergambar, sedangkan "
        "nilai mutlak pada keluaran yang melipat ke arah tegak tidak dibahas di sini karena tuntas "
        "di: Subbab C di bab ini.",
        "Nilai mutlak pada keluaran yang melipat kurva ke arah tegak dikerjakan di Subbab C di bab "
        "ini, sedangkan arti nilai mutlak sebagai jarak pada garis bilangan yang menjelaskan "
        "ketergantungan pada jarak diberikan di Buku 01 Bab 2",
        "Melipat separuh kiri kurva ke kanan padahal yang dipertahankan dan disalin adalah separuh "
        "kanannya; mencampur kedua peletakan nilai mutlak sehingga kurva yang digambar adalah lipatan "
        "keluaran; menyatakan hasil lipatan masukan tetap tidak simetris karena gambar asalnya tidak "
        "simetris",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pencerminan dan nilai mutlak.",
    ),
    s(
        "Kasus batas: titik sudut tajam tempat dua bagian kurva bertemu",
        "Menghadirkan titik sudut tajam sebagai tempat dua bagian kurva bertemu dengan arah yang "
        "berbeda, yaitu cacat bentuk yang timbul khas dari nilai mutlak dan yang tidak dapat "
        "dilicinkan oleh pergeseran atau skala mana pun",
        [
            "Ciri titik sudut tajam berupa pertemuan dua ruas dengan kemiringan berbeda pada satu titik",
            "Letaknya pada titik balik nilai mutlak",
            "Bedanya dengan titik terendah yang mulus pada parabola",
            "Akibatnya pada gambar hasil transformasi",
        ],
        "Titik sudut tajam adalah titik pada kurva tempat arah kurva berubah mendadak karena ruas "
        "kiri dan ruas kanannya mempunyai kemiringan yang berbeda, sehingga kurva tampak patah pada "
        "titik itu. y = |x − 4| bertitik sudut (4, 0); nilai pada x = 1 adalah 3, pada x = 4 adalah "
        "0, dan pada x = 7 adalah 3; kemiringan ruas kiri −1 dan ruas kanan 1; bandingannya y = (x − "
        "4)² bertitik terendah mulus (4, 0).",
        "Pertama hitung nilai pada tiga masukan yaitu |1 − 4| = 3, |4 − 4| = 0, dan |7 − 4| = 3, lalu "
        "gambar ruas kiri yang menurun dengan kemiringan −1 dan ruas kanan yang naik dengan "
        "kemiringan 1, kemudian tandai titik pertemuannya (4, 0) sebagai titik sudut, selanjutnya "
        "bandingkan dengan titik terendah parabola (4, 0) yang arahnya berubah berangsur, dan "
        "simpulkan bahwa kepatahan adalah ciri bentuk nilai mutlak",
        "Contoh: Contoh pertama menandai titik sudut y = |x − 4| pada (4, 0) yang berlaku untuk x "
        "real dengan nilai 3 pada kedua sisi yang berjarak 3; contoh kedua menandai titik sudut y = "
        "2|x + 1| + 3 pada (−1, 3) yang berlaku untuk x real dan menunjukkan skala 2 membuat kedua "
        "ruasnya lebih curam tanpa menghilangkan patahannya. Latihan: gambar y = −|x| + 2 lalu "
        "sebutkan titik sudut dan arah bukaannya.",
        "Titik sudut dibahas secara visual tanpa kemiringan garis singgung, sedangkan keadaan sebuah "
        "kurva tidak mempunyai garis singgung pada titik sudut diserahkan seluruhnya kepada buku "
        "turunan. Kemiringan ruas yang dibaca adalah kemiringan garis lurus pada tiap sisi titik "
        "sudut, sedangkan kemiringan garis singgung dan ketiadaan turunan pada titik sudut tidak "
        "dibahas di sini karena tuntas di: Buku 04 Bab 1 pada turunan dan kemiringan garis singgung.",
        "Penandaan lubang dan loncatan pada sebuah grafik yang didefinisikan pada Bab 18 buku ini "
        "menjadi tempat titik sudut dibedakan dari cacat gambar lain, sedangkan penulisan nilai "
        "mutlak sebagai aturan sepotong yang menjelaskan dua ruasnya diberikan di Buku 01 Bab 18",
        "Melicinkan gambar nilai mutlak pada titik sudutnya karena meniru bentuk parabola; menyatakan "
        "titik sudut hilang sesudah kurva digeser atau diskalakan padahal kepatahannya hanya "
        "berpindah tempat; menganggap titik sudut adalah lubang pada kurva padahal nilai fungsi pada "
        "titik itu ada dan tunggal",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "pencerminan dan nilai mutlak.",
    ),
)
