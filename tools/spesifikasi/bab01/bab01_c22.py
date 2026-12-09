# -*- coding: utf-8 -*-
"""bab01_c22.py — Bab 22 Buku 01: Kurva parametrik dan koordinat kutub dasar."""

from _umum import bab, s

BAB = bab(
    "Kurva parametrik dan koordinat kutub dasar",
    "Kurva yang dibangkitkan oleh sebuah parameter dibaca beserta arah grafiknya, lalu kedudukan "
    "titik yang dinyatakan lewat jarak dan sudut dikenalkan, dan konversi antarkedua representasi "
    "itu serta Kartesius dikerjakan, dan pembaca mampu mengeliminasi parameter dengan syarat "
    "wilayahnya dan mengubah persamaan antara koordinat kutub, parametrik, serta Kartesius, dan "
    "panjang busur dan integral lipat pada koordinat kutub tidak dikerjakan, dan konversinya "
    "dibatasi pada kurva dasar.",
    s(
        "Parameter sebagai peubah bantu dan grafik berarah",
        "Pembaca memahami peran parameter sebagai peubah yang membangkitkan koordinat titik serta "
        "dapat menentukan arah pergerakan grafik ketika parameternya bertambah.",
        [
            "Bentuk x = f(t) dan y = g(t)",
            "Domain parameter",
            "Arah grafik dari nilai t yang menaik",
            "Contoh garis dan parabola parametrik",
            "Perbedaan grafik parametrik dari grafik fungsi biasa",
        ],
        "Parameter adalah peubah bantu yang nilainya menentukan koordinat sebuah titik pada kurva. "
        "Grafik berarah adalah kurva parametrik yang ditelusuri menurut urutan naiknya parameter. x = "
        "f(t) dan y = g(t) dengan t ∈ [a, b]; tanda arah pada kurva untuk menyatakan penelusuran; "
        "titik awal (f(a), g(a)) dan titik akhir (f(b), g(b)).",
        "Hitung pasangan (x, y) untuk beberapa nilai t yang berurutan, plot titik-titiknya, lalu "
        "hubungkan menurut urutan t sehingga arah penelusuran kurvanya terlihat jelas.",
        "Contoh: Kurva x = t dan y = t² − 1 dengan t ∈ [−2, 2] menghasilkan parabola y = x² − 1 yang "
        "ditelusuri dari (−2, 3) menuju (2, 3) searah x yang menaik. Latihan: tentukan pasangan (x, "
        "y) untuk x = t + 1 dan y = t² pada t = 0, 1, dan 2.",
        "Tabel nilai untuk lima nilai t pada dua contoh kurva, diikuti penentuan arah penelusuran dan "
        "bentuk grafiknya. Satu kurva parametrik boleh dilintasi lebih dari satu kali bila "
        "parameternya periodik; domain parameter harus dinyatakan agar titik awal dan akhirnya "
        "tertentu.",
        "Bab 11 buku ini menetapkan syarat ketunggalan nilai yang mungkin dilanggar kurva parametrik, "
        "Bab 12 menyediakan uji untuk memeriksanya, dan turunan kurva parametrik sebagai laju "
        "perubahan posisi dibahas di Buku 04 Bab 7.",
        "Menggambar kurva parametrik tanpa arah sehingga lintasan periodik keliru dibaca; menganggap "
        "setiap kurva parametrik merupakan grafik fungsi y atas x; melupakan domain parameter saat "
        "menentukan titik ujung.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 pembagian polinomial.",
    ),
    s(
        "Eliminasi parameter beserta syarat wilayahnya",
        "Pembaca dapat mengeliminasi parameter untuk memperoleh persamaan Kartesius sebuah kurva "
        "serta mempertahankan syarat wilayah yang diwarisi dari domain parameter.",
        [
            "Penyelesaian t dari salah satu persamaan",
            "Substitusi ke persamaan lainnya",
            "Pemindahan syarat domain t menjadi syarat pada x atau y",
            "Kasus parameter trigonometri yang memakai identitas",
        ],
        "Eliminasi parameter adalah penghapusan peubah t dari dua persamaan koordinat sehingga "
        "diperoleh satu persamaan dalam x dan y. Syarat wilayah adalah batasan pada x atau y yang "
        "diwarisi dari domain t. t = h(x) sebagai hasil penyelesaian sementara; substitusinya ke y = "
        "g(t); domain t ∈ [a, b] dipetakan menjadi rentang x yang bersesuaian.",
        "Selesaikan salah satu persamaan terhadap t, substitusikan ke persamaan lainnya, lalu "
        "terjemahkan batas domain t menjadi batas pada x agar bentuk Kartesiusnya tidak melebar.",
        "Contoh: Kurva x = t² dan y = 2t dengan t ≥ 0 memberi t = y/2 sehingga x = y²/4, tetapi "
        "syarat t ≥ 0 membatasi y ≥ 0 sehingga hanya cabang atas yang termasuk kurva. Latihan: "
        "eliminasi parameter x = t − 2 dan y = t² dengan syarat t ≥ 0.",
        "Tiga contoh eliminasi dengan jenis parameter berbeda, masing-masing disertai pernyataan "
        "syarat wilayah pada hasil akhirnya. Eliminasi tidak selalu mempertahankan domain karena "
        "kurva hasil bisa lebih luas daripada kurva parametrik asal sehingga pemeriksaan rentang "
        "wajib dilakukan.",
        "Bab 12 buku ini memakai pemisahan cabang untuk menuliskan hasil eliminasi yang bukan fungsi, "
        "dan restriksi domain yang menjadi dasar syarat wilayah dibahas pada Bab 19 buku ini serta "
        "Buku 07 Bab 2.",
        "Membuang syarat domain t sehingga grafik Kartesius melebar; mengeliminasi tanpa "
        "menyelesaikan t lebih dulu; menganggap hasil eliminasi selalu setara penuh dengan kurva "
        "parametrik.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 pembagian polinomial.",
    ),
    s(
        "Hubungan x = r cos θ, y = r sin θ, dan r² = x² + y²",
        "Pembaca dapat mengubah persamaan antara koordinat kutub dan Kartesius memakai tiga hubungan "
        "dasar serta mengenali bentuk paling sederhana di tiap sistem.",
        [
            "Tiga hubungan dasar konversi",
            "Perubahan persamaan lingkaran dan garis ke kutub",
            "Perubahan persamaan kutub ke Kartesius",
            "Pemakaian r² = x² + y² untuk menghindari tanda akar",
        ],
        "Koordinat kutub menyatakan kedudukan titik lewat jarak r dari titik asal dan sudut θ "
        "terhadap sumbu x positif. Koordinat Kartesius menyatakan kedudukan lewat jarak tegak lurus "
        "ke kedua sumbu. x = r cos θ; y = r sin θ; r² = x² + y²; tan θ = y/x dengan syarat x ≠ 0; "
        "nilai r boleh negatif dan θ boleh lebih dari 2π.",
        "Ganti x dan y dengan r cos θ dan r sin θ untuk menuju bentuk kutub, atau ganti r² dan r cos "
        "θ dengan x² + y² dan x untuk menuju Kartesius, lalu sederhanakan hasilnya.",
        "Contoh: Persamaan kutub r = 4 cos θ dikali r menjadi r² = 4r cos θ sehingga x² + y² = 4x, "
        "yaitu (x − 2)² + y² = 4 yang merupakan lingkaran berpusat (2, 0) berjari-jari 2. Latihan: "
        "ubah r = 6 sin θ menjadi persamaan Cartesius.",
        "Empat contoh konversi dua arah dengan penyederhanaan akhir, disertai penjelasan mengapa "
        "sebuah persamaan dapat tampak lebih rumit di satu sistem koordinat. Konversi memakai tan θ = "
        "y/x hanya sah untuk x ≠ 0; titik asal memiliki θ yang tidak tunggal sehingga setiap θ dengan "
        "r = 0 menyatakan titik yang sama.",
        "Bab 15 buku ini menyediakan nilai cos θ dan sin θ dari lingkaran satuan, Bab 9 mengenali "
        "bentuk lingkaran hasil konversi, dan integrasi pada koordinat kutub dikerjakan di Buku 20 "
        "Bab 2.",
        "Mengganti r dengan √(x² + y²) lalu membiarkan akar pada kedua ruas; memakai tan θ = y/x "
        "tanpa syarat x ≠ 0; menganggap r negatif tidak sah sehingga sebagian titik kurva hilang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 pembagian polinomial.",
    ),
    s(
        "Kurva r konstan serta garis yang melalui titik asal",
        "Pembaca dapat mengenali dan melukis dua keluarga kurva kutub paling dasar, yaitu lingkaran "
        "berjari-jari konstan dan garis lurus yang melalui titik asal.",
        [
            "Kurva r = a sebagai lingkaran berpusat di titik asal",
            "Kurva θ = c sebagai garis melalui titik asal",
            "Persamaan gabungan yang membatasi wilayah sudut",
            "Konversi keduanya ke bentuk Kartesius",
        ],
        "Kurva r konstan adalah himpunan titik yang berjarak sama dari titik asal sehingga berbentuk "
        "lingkaran. Garis θ konstan adalah himpunan titik yang arah sudutnya tetap sehingga berupa "
        "garis lurus melalui titik asal. r = a dengan a > 0 sebagai lingkaran berjari-jari a; θ = c "
        "sebagai garis berkemiringan tan c; rentang θ dapat dibatasi misalnya 0 ≤ θ ≤ π untuk "
        "setengah lingkaran.",
        "Ubah r = a menjadi x² + y² = a² dengan mengkuadratkan hubungan r² = x² + y², dan ubah θ = c "
        "menjadi y = x tan c dengan memakai tan θ = y/x.",
        "Contoh: Kurva r = 3 dengan 0 ≤ θ ≤ π menghasilkan setengah lingkaran atas x² + y² = 9 dengan "
        "y ≥ 0, sedangkan θ = π/4 menghasilkan garis y = x pada kuadran pertama dan ketiga. Latihan: "
        "sebutkan bentuk kurva r = 5 untuk 0 ≤ θ ≤ 2π.",
        "Kedua keluarga kurva dikonversi ke Kartesius dan dilukis lewat tabel nilai, disertai "
        "penjelasan pengaruh pembatasan rentang θ terhadap hasilnya. Garis θ = c dengan pembatasan "
        "rentang θ hanya menghasilkan sinar dan bukan garis penuh; keadaan ini wajib dinyatakan agar "
        "lukisan kurvanya tepat.",
        "Bab 8 buku ini menyediakan kemiringan garis yang muncul pada konversi θ = c, Bab 9 "
        "menetapkan persamaan lingkaran sebagai hasil konversi r = a, dan luas daerah kutub dihitung "
        "di Buku 20 Bab 2.",
        "Melukis r = 3 dengan θ terbatas sebagai lingkaran penuh; menulis θ = π/4 sebagai garis y = "
        "−x; mengkuadratkan r = a tanpa memeriksa bahwa r negatif juga memenuhi persamaan "
        "Kartesiusnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 pembagian polinomial.",
    ),
    s(
        "Kasus batas: eliminasi parameter yang melebarkan domain dan tafsir r negatif",
        "Pembaca dapat mendeteksi dua galat representasi kurva, yaitu eliminasi parameter yang "
        "melebarkan domain serta penolakan terhadap r negatif pada koordinat kutub.",
        [
            "Contoh eliminasi yang menghasilkan kurva lebih luas",
            "Contoh titik dengan r negatif beserta padanannya",
            "Prosedur memeriksa kesetaraan dua representasi",
            "Penulisan kembali syarat wilayah yang hilang",
        ],
        "Pelebaran domain adalah keadaan ketika bentuk hasil eliminasi memuat titik yang tidak pernah "
        "dibangkitkan parameter. Titik dengan r negatif terletak pada arah berlawanan dari sudut θ "
        "sejauh |r|. Titik (−r, θ) setara dengan (r, θ + π); kurva x = t² dan y = t³ dengan t ∈ [−1, "
        "1] sebagai contoh yang wilayahnya menyempit setelah eliminasi.",
        "Bandingkan rentang nilai x dan y yang dibangkitkan parameter dengan rentang pada bentuk "
        "hasil eliminasi; bila berbeda, tambahkan syarat wilayah pada bentuk Kartesiusnya.",
        "Contoh: Kurva x = t² dan y = t³ dengan t ∈ [−1, 1] memberi y² = x³, tetapi bentuk itu juga "
        "memuat titik (4, 8) yang tidak pernah dibangkitkan karena x terbatas pada [0, 1]. Latihan: "
        "jelaskan mengapa eliminasi parameter dapat melebarkan domain kurva.",
        "Dua contoh diagnosis lengkap dengan koreksinya, ditutup prosedur periksa tiga langkah untuk "
        "memastikan kesetaraan representasi sebuah kurva. Pemeriksaan rentang wajib dilakukan setiap "
        "kali parameter dieliminasi karena tanpa pemeriksaan itu bentuk Kartesius dapat memuat titik "
        "yang bukan bagian kurva asal.",
        "Bab 11 buku ini menetapkan domain sebagai bagian dari identitas sebuah fungsi, Bab 19 "
        "menjelaskan restriksi yang memperbaiki galat pelebaran, dan tafsir r negatif dipakai pada "
        "lukisan kurva kutub di Buku 20 Bab 2.",
        "Menyatakan bentuk hasil eliminasi setara penuh dengan kurva parametrik; menolak r negatif "
        "sehingga separuh kurva hilang; memeriksa kesetaraan hanya pada satu titik saja.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 pembagian polinomial.",
    ),
)
