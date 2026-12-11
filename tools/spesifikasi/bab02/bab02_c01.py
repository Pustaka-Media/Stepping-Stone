# -*- coding: utf-8 -*-
"""bab02_c01.py — Bab 1 Buku 02: Fungsi sebagai kurva bidang: dari pemetaan ke grafik."""

from _umum import bab, s

BAB = bab(
    "Fungsi sebagai kurva bidang: dari pemetaan ke grafik",
    "Bab ini memindahkan sudut pandang pembaca dari sebuah fungsi sebagai aturan hitung menjadi "
    "sebuah fungsi sebagai himpunan titik pada bidang, sehingga tiap titik pada kurva dibaca "
    "sebagai catatan satu pasangan masukan dan keluaran, dan pembaca dilatih mengubah aturan "
    "menjadi himpunan titik, menjelaskan arti tiap titik itu, dan menafsirkan bentuk keseluruhan "
    "kurva sebagai ringkasan perilaku fungsinya, dan sebuah kurva yang gagal menjadi grafik "
    "fungsi dikenali dari ciri visualnya, termasuk kasus seluruh titik yang terletak pada satu "
    "garis tegak. Definisi formal pemetaan dan domain alami tuntas di Buku 01 Bab 11; uji garis "
    "vertikal tuntas di Buku 01 Bab 12.",
    s(
        "Titik pada bidang sebagai catatan satu pasangan masukan dan keluaran",
        "Menetapkan bahwa sebuah titik pada bidang adalah catatan satu pasangan masukan dan keluaran, "
        "sehingga sebuah grafik tidak lain adalah kumpulan seluruh pasangan itu yang digambar "
        "bersamaan",
        [
            "Arti koordinat sebuah titik sebagai pasangan terurut",
            "Cara menempatkan satu titik dari satu pasangan nilai",
            "Arti kumpulan titik sebagai catatan seluruh pasangan",
            "Beda antara satu titik dan sebuah kurva",
        ],
        "Pasangan terurut adalah dua bilangan yang ditulis berurutan sehingga yang pertama disebut "
        "masukan dan yang kedua disebut keluaran; sebuah titik pada bidang adalah gambar satu "
        "pasangan terurut; kumpulan titik adalah seluruh pasangan yang dimiliki sebuah fungsi. "
        "pasangan terurut ditulis (x, y) dengan x sebagai masukan dan y sebagai keluaran, sebuah "
        "titik ditulis sebagai anggota bidang, dan kumpulan titik dari sebuah fungsi ditulis sebagai "
        "himpunan seluruh pasangan (x, f(x)).",
        "Pertama tetapkan aturan fungsinya, lalu pilih satu nilai masukan x, kemudian hitung "
        "keluarannya sehingga diperoleh y = f(x), selanjutnya tempatkan titik (x, y) pada bidang "
        "dengan berjalan sejauh x ke arah mendatar dan sejauh y ke arah tegak, dan uji ulang letaknya "
        "dengan membaca kembali koordinat titik itu dari kedua sumbu",
        "Contoh: Contoh pertama menempatkan titik-titik dari f(x) = 2x + 1 untuk x = −1, 0, 1, dan 2 "
        "sehingga diperoleh pasangan (−1, −1), (0, 1), (1, 3), dan (2, 5) yang keempatnya terletak "
        "pada satu garis lurus; contoh kedua menempatkan satu titik saja dari aturan yang sama untuk "
        "x = 3 yaitu (3, 7) dan menunjukkan bahwa satu titik belum memperlihatkan bentuk apa pun. "
        "Latihan: tentukan pasangan titik f(x) = 3x − 2 untuk x = −1, 0, 1, dan 2 lalu letakkan pada "
        "bidang.",
        "Penempatan titik dikerjakan sampai pembaca dapat menyebut pasangan nilai yang diwakili "
        "sebuah titik, tanpa membahas persamaan kurva yang melalui titik-titik itu. Bidang yang "
        "dipakai adalah bidang koordinat tegak lurus dengan skala yang sama pada kedua sumbu, dan "
        "pengertian fungsi sebagai sebuah pemetaan tidak dibahas di sini karena tuntas di: Buku 01 "
        "Bab 11.",
        "Kumpulan seluruh titik yang dibahas pada Subbab B di bab ini disusun dari aturan yang sama, "
        "sedangkan pengertian pemetaan beserta notasi fungsi yang menjadi sumber pasangannya "
        "dijelaskan di Buku 01 Bab 11",
        "Menukar urutan masukan dan keluaran sehingga titik ditempatkan pada kedudukan yang salah; "
        "menggambar sebuah titik tanpa menyebut aturan yang menghasilkannya sehingga titik itu tidak "
        "dapat diperiksa ulang; menganggap satu titik sudah cukup untuk menyimpulkan bentuk sebuah "
        "kurva",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "grafik fungsi.",
    ),
    s(
        "Dari aturan hitung ke himpunan titik lalu ke kurva",
        "Menunjukkan alur dari sebuah aturan hitung menjadi himpunan titik lalu menjadi kurva, "
        "sehingga pembaca menyadari bahwa menggambar grafik adalah menghitung pasangan dan bukan "
        "mengira-ngira bentuk",
        [
            "Urutan memilih masukan, menghitung keluaran, menempatkan titik, dan menyambungnya menjadi "
            "kurva",
            "Banyaknya titik yang wajar",
            "Pemilihan masukan yang mewakili bentuk",
            "Beda kurva dari rangkaian titik yang terputus",
        ],
        "Himpunan titik adalah seluruh pasangan yang sudah dihitung; kurva adalah gambar yang "
        "diperoleh ketika titik-titik yang berdekatan disambung karena aturannya berlaku untuk setiap "
        "masukan di antaranya; masukan yang mewakili adalah masukan yang memperlihatkan perubahan "
        "arah atau ujung sebuah selang. himpunan titik ditulis sebagai daftar pasangan (x, f(x)), "
        "kurva ditulis sebagai himpunan seluruh pasangan dengan x berjalan pada sebuah selang, dan "
        "penyambungan titik dinyatakan dengan menulis selang tempat aturan itu berlaku.",
        "Pertama tentukan selang masukan yang akan digambar, lalu pilih beberapa masukan yang "
        "mewakili termasuk ujung selang dan titik tempat bentuknya berubah, kemudian hitung keluaran "
        "tiap masukan sehingga diperoleh daftar pasangan (x, f(x)), selanjutnya tempatkan seluruh "
        "titik itu pada bidang, dan uji ulang dengan menghitung satu masukan tambahan di antara dua "
        "titik yang sudah ada sebelum menyambungnya menjadi kurva",
        "Contoh: Contoh pertama menggambar f(x) = x² − 1 untuk x pada selang [−2; 2] dengan masukan "
        "−2, −1, 0, 1, dan 2 sehingga diperoleh pasangan (−2, 3), (−1, 0), (0, −1), (1, 0), dan (2, "
        "3) yang tersambung menjadi sebuah lengkung; contoh kedua menambahkan masukan x = 0,5 yang "
        "memberi −0,75 untuk memastikan lengkung itu tidak berpatah di antara dua titik yang sudah "
        "ada. Latihan: gambar f(x) = x² + 1 pada selang [−2, 2] dengan lima masukan bulat dan "
        "sebutkan bentuk kurvanya.",
        "Alur dikerjakan sampai pembaca dapat menghasilkan sebuah kurva dari aturan yang diberikan, "
        "tanpa membahas cara memilih masukan yang optimal untuk fungsi yang rumit. Aturan yang "
        "digambar berlaku untuk setiap masukan pada selang yang dipilih sehingga penyambungan titik "
        "dapat dipertanggungjawabkan, dan cara membaca kedudukan titik pada bidang tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 8.",
        "Titik-titik yang dihasilkan alur ini dibaca kembali bentuknya pada Subbab C di bab ini, "
        "sedangkan penempatan titik pada bidang koordinat beserta pengertian jarak dua titik "
        "disediakan di Buku 01 Bab 8",
        "Menyambung titik-titik tanpa menghitung masukan tambahan di antaranya sehingga bentuk "
        "sebenarnya terlewat; memilih masukan yang seluruhnya berada di satu sisi titik balik "
        "sehingga bentuk kurvanya tidak tampak; menggambar kurva tanpa menyebut selang masukan yang "
        "diwakilinya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "grafik fungsi.",
    ),
    s(
        "Membaca bentuk kurva sebagai ringkasan perilaku sebuah fungsi",
        "Melatih pembacaan bentuk sebuah kurva sebagai ringkasan perilaku fungsinya, sehingga pembaca "
        "dapat menyebut di mana fungsinya naik, di mana turun, dan bagaimana perilakunya di ujung "
        "selang tanpa menghitung ulang",
        [
            "Ciri bentuk yang terbaca dari sebuah kurva yaitu arah naik dan turun, kedudukan titik "
            "tertinggi dan terendah, perilaku di kedua ujung, dan simetri yang tampak",
            "Cara menerjemahkan tiap ciri menjadi pernyataan tentang fungsinya",
        ],
        "Arah naik berarti keluarannya membesar ketika masukannya membesar pada selang yang ditinjau; "
        "titik tertinggi dan terendah adalah titik tempat arah itu berganti; perilaku ujung adalah "
        "kecenderungan kurva ketika masukannya mendekati ujung selangnya; simetri yang tampak adalah "
        "kesamaan bentuk pada dua bagian kurva. arah naik dinyatakan untuk sebuah selang dengan "
        "menyebut kedua ujungnya, titik tertinggi ditulis sebagai pasangan (x, y), dan perilaku ujung "
        "dinyatakan dengan menyebut arah keluaran ketika masukan mendekati ujung selang.",
        "Pertama sebut selang masukan yang digambar oleh kurva itu, lalu telusuri kurvanya dari kiri "
        "ke kanan dan catat setiap tempat arahnya berganti, kemudian nyatakan selang tempat kurvanya "
        "naik dan selang tempat kurvanya turun, selanjutnya sebut titik tertinggi dan terendah "
        "beserta pasangan koordinatnya dengan y = keluaran terbesar pada selang itu, dan uji ulang "
        "tiap pernyataan dengan memilih satu masukan di dalam selang yang dinyatakan lalu "
        "membandingkan keluarannya",
        "Contoh: Contoh pertama membaca kurva f(x) = x² untuk x pada selang [−2; 2] yang turun pada "
        "selang [−2; 0], naik pada selang [0; 2], dan memiliki titik terendah (0, 0) dengan nilai 4 "
        "di kedua ujungnya; contoh kedua membandingkannya dengan kurva g(x) = x³ pada selang yang "
        "sama yang naik di seluruh selang, bernilai 8 di x = 2, dan bernilai −8 di x = −2 sehingga "
        "bentuk keduanya berbeda walaupun selangnya sama. Latihan: baca dari gambar y = x² − 4 pada "
        "[−3, 3] selang tempat kurva turun dan titik terendahnya.",
        "Pembacaan dikerjakan sampai pembaca dapat membuat empat pernyataan tentang sebuah kurva yang "
        "diberikan, tanpa menurunkan pernyataan itu dari sebuah aturan aljabar. Kurva yang dibaca "
        "dianggap sudah digambar dengan skala yang benar pada kedua sumbu, dan penelaahan perilaku "
        "ujung kurva secara aljabar tidak dibahas di sini karena tuntas di: Buku 01 Bab 20.",
        "Bentuk kurva yang dibaca di sini digambar lebih dulu lewat alur pada Subbab B di bab ini, "
        "sedangkan perilaku akar, multiplisitas, dan ujung kurva secara aljabar digarap di Buku 01 "
        "Bab 20",
        "Menyebut sebuah kurva naik di seluruh selang hanya karena ujung kanannya lebih tinggi dari "
        "ujung kirinya; membaca titik tertinggi dari gambar tanpa memeriksa apakah titik itu berada "
        "di dalam selang yang digambar; menerjemahkan simetri yang tampak menjadi pernyataan aljabar "
        "tanpa mengujinya pada dua masukan yang berpasangan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "grafik fungsi.",
    ),
    s(
        "Ciri visual kurva yang gagal menjadi grafik sebuah fungsi",
        "Menunjukkan ciri visual sebuah kurva yang gagal menjadi grafik satu fungsi, yaitu adanya "
        "satu garis tegak yang memuat lebih dari satu titik kurva, tanpa mengambil alih uji formal "
        "yang sudah dimiliki buku lain",
        [
            "Ciri visual kegagalan berupa dua titik atau lebih yang segaris tegak",
            "Contoh sebuah kurva lingkaran yang memperlihatkan ciri itu",
            "Cara menunjukkan kegagalan cukup dengan satu masukan",
            "Penunjukan ke uji formal yang sudah ada",
        ],
        "Garis tegak adalah garis yang seluruh titiknya memiliki masukan yang sama; dua titik yang "
        "segaris tegak adalah dua titik dengan masukan sama namun keluaran berbeda; kegagalan menjadi "
        "grafik fungsi berarti ada satu masukan yang dipasangkan dengan lebih dari satu keluaran. dua "
        "titik yang segaris tegak ditulis (x, y) dan (x, z) dengan y ≠ z, kedudukan mendatar yang "
        "diperiksa disebut dengan nilai masukannya, dan kegagalan dinyatakan dengan menyebut masukan "
        "x yang memiliki dua keluaran berbeda.",
        "Pertama telusuri kurva dari kiri ke kanan sambil memperhatikan apakah ada kedudukan mendatar "
        "yang memuat dua titik atau lebih, lalu pilih satu kedudukan mendatar yang memuat dua titik "
        "dan catat masukan yang sama pada keduanya, kemudian bandingkan kedua keluarannya untuk "
        "memastikan y ≠ z pada kedua titik itu, selanjutnya nyatakan bahwa masukan itu memiliki lebih "
        "dari satu keluaran sehingga kurvanya gagal menjadi grafik sebuah fungsi, dan uji ulang "
        "dengan memilih kedudukan mendatar yang lain",
        "Contoh: Contoh pertama menunjukkan lingkaran x² + y² = 4 untuk x pada selang [−2; 2] yang di "
        "x = 0 memuat titik (0, 2) dan (0, −2) sehingga satu masukan memiliki dua keluaran yang "
        "berbeda; contoh kedua menunjukkan lingkaran yang sama di x = 1 memuat titik (1, 1,73205081) "
        "dan (1, −1,73205081) sehingga kegagalannya tidak hanya terjadi di satu kedudukan. Latihan: "
        "tunjukkan dengan satu masukan bahwa x² + y² = 9 gagal menjadi fungsi y atas x.",
        "Ciri visual dikenali sampai pembaca dapat menunjuk satu masukan yang memiliki dua keluaran, "
        "tanpa menurunkan atau mengulang uji formalnya. Ciri visual ini hanya menunjukkan kegagalan "
        "dan uji formalnya beserta seluruh pengecualiannya tidak dibahas di sini karena tuntas di: "
        "Buku 01 Bab 12.",
        "Kasus paling ekstrem dari ciri visual ini digarap pada Subbab E di bab ini, sedangkan uji "
        "formal atas relasi yang bukan fungsi beserta seluruh pengecualiannya dijelaskan di Buku 01 "
        "Bab 12",
        "Menyatakan sebuah kurva gagal menjadi grafik fungsi hanya karena bentuknya melengkung; "
        "menunjuk dua titik yang tidak segaris tegak sebagai bukti kegagalan; mengambil alih uji "
        "formal beserta pengecualiannya padahal uji itu milik buku lain",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "grafik fungsi.",
    ),
    s(
        "Kasus batas: kurva yang seluruh titiknya terletak pada satu garis tegak",
        "Menguji pengertian grafik fungsi pada kasus paling ekstrem yaitu sebuah kurva yang seluruh "
        "titiknya terletak pada satu garis tegak, sehingga pembaca melihat bahwa kegagalan itu dapat "
        "terjadi secara menyeluruh dan bukan hanya di satu dua tempat",
        [
            "Kurva berupa satu garis tegak beserta seluruh titiknya",
            "Alasan setiap masukan pada garis itu memiliki banyak keluaran",
            "Perbandingannya dengan kurva yang gagal hanya di beberapa tempat",
            "Arti kasus ini bagi pembacaan sebuah gambar",
        ],
        "Garis tegak sebagai kurva adalah himpunan seluruh titik dengan masukan yang sama; kegagalan "
        "menyeluruh berarti setiap titik pada kurva itu berbagi masukan yang sama dengan setiap titik "
        "lainnya; pembanding sebagian adalah kurva yang kegagalannya hanya terjadi pada beberapa "
        "kedudukan mendatar. garis tegak di masukan 3 ditulis sebagai himpunan titik (3, y) untuk "
        "setiap y yang diizinkan, tiga titik contohnya ditulis (3, −1), (3, 0), dan (3, 5), dan "
        "kegagalan menyeluruh dinyatakan dengan menyebut bahwa seluruh titik berbagi masukan 3.",
        "Pertama sebut masukan tunggal yang dimiliki seluruh titik kurva, lalu ambil tiga titik pada "
        "kurva itu dan tulis ketiga pasangannya, kemudian periksa bahwa ketiga masukan itu sama "
        "sehingga x = 3 pada ketiganya sedangkan ketiga keluarannya berbeda yaitu −1 ≠ 0 dan 0 ≠ 5, "
        "selanjutnya nyatakan bahwa setiap kedudukan mendatar pada kurva itu memuat lebih dari satu "
        "titik sehingga kegagalannya menyeluruh, dan uji ulang dengan membandingkannya terhadap "
        "sebuah kurva yang kegagalannya hanya terjadi di beberapa tempat",
        "Contoh: Contoh pertama memeriksa garis tegak di masukan 3 yang memuat titik (3, −1), (3, 0), "
        "dan (3, 5) sehingga satu masukan memiliki tiga keluaran berbeda dan kegagalannya berlaku di "
        "setiap titik kurva; contoh kedua membandingkannya dengan lingkaran x² + y² = 4 untuk x pada "
        "selang [−2; 2] yang kegagalannya hanya terjadi di kedudukan mendatar yang memotong lingkaran "
        "di dua titik, misalnya di x = 1 dengan y = 1,73205081 dan y = −1,73205081. Latihan: jelaskan "
        "mengapa garis x = 2 beserta seluruh titiknya bukan grafik fungsi y atas x.",
        "Kasus ini diperiksa pada tiga titik sehingga pembaca dapat menyebut bahwa kegagalannya "
        "terjadi di setiap titik kurva, tanpa membahas persamaan garis sebagai objek aljabar. Kurva "
        "pada kasus ini diperlakukan sebagai himpunan titik dan bukan sebagai grafik sebuah fungsi, "
        "dan penulisan sebuah garis sebagai persamaan atau sebagai kurva parametrik tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 22.",
        "Ciri visual yang membuat kasus ini gagal sudah dikenali pada Subbab D di bab ini, sedangkan "
        "penulisan sebuah garis sebagai kurva parametrik beserta parameter yang membebaskan masukan "
        "tetap dijelaskan di Buku 01 Bab 22",
        "Menganggap sebuah garis tegak tetap dapat menjadi grafik fungsi karena bentuknya lurus dan "
        "sederhana; memeriksa kegagalan hanya pada satu titik lalu menyimpulkan kurva itu sah di "
        "titik lain; menyamakan kegagalan menyeluruh pada garis tegak dengan kegagalan sebagian pada "
        "sebuah lingkaran",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "grafik fungsi.",
    ),
)
