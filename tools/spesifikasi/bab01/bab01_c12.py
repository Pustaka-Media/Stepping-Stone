# -*- coding: utf-8 -*-
"""bab01_c12.py — Bab 12 Buku 01: Relasi bukan fungsi dan uji garis vertikal."""

from _umum import bab, s

BAB = bab(
    "Relasi bukan fungsi dan uji garis vertikal",
    "Relasi dipisahkan dari fungsi dengan uji garis vertikal sebagai kriteria geometris "
    "ketunggalan nilai beserta alasan aljabar yang membuatnya sah, lalu sebuah kurva dipecah "
    "menjadi cabang-cabang bernilai tunggal dengan syarat keabsahan pemisahan yang ditegaskan "
    "lebih dulu, dan pembaca mampu menguji kefungsiman sebuah kurva, menjelaskan kriteria itu, "
    "dan memisahkan lingkaran menjadi dua cabang fungsi, dan invers fungsional dan diferensiasi "
    "implisit tidak dikerjakan di sini. Tanpa invers fungsional yang milik Bab 19 dan tanpa "
    "diferensiasi implisit di Buku 07 Bab 1; lingkaran dipakai sebagai contoh pemisahan cabang, "
    "bukan irisan kerucut.",
    s(
        "Contoh relasi bukan fungsi dan alasan gagalnya pemetaan tunggal",
        "Pembaca dapat mengenali relasi yang bukan fungsi lalu menjelaskan kegagalan pemetaan tunggal "
        "lewat dua nilai keluaran untuk satu masukan yang sama.",
        [
            "Relasi y² = x",
            "Relasi x² + y² = r²",
            "Relasi berbentuk |y| = x",
            "Perbedaan relasi sebagai himpunan pasangan terurut dari fungsi sebagai aturan bernilai "
            "tunggal",
        ],
        "Relasi dari A ke B adalah sebarang himpunan pasangan terurut dengan anggota pertama di A dan "
        "anggota kedua di B. Fungsi adalah relasi yang setiap anggota A muncul tepat satu kali "
        "sebagai anggota pertama. Pasangan terurut (x, y) sebagai unsur relasi; contoh penolakan x = "
        "4 yang memberi y = 2 dan y = −2 pada relasi y² = x.",
        "Pilih satu nilai x yang sah, selesaikan persamaan terhadap y, lalu hitung banyaknya solusi; "
        "bila lebih dari satu, relasi itu bukan fungsi pada domain tersebut.",
        "Contoh: Pada x² + y² = 25, masukan x = 3 memberi y² = 16 sehingga y = 4 dan y = −4; karena "
        "dua keluaran muncul dari satu masukan, relasi itu bukan fungsi. Latihan: tunjukkan dengan "
        "satu masukan bahwa x² + y² = 16 bukan fungsi y atas x.",
        "Tiga contoh ditolak dengan menunjukkan dua keluaran untuk masukan yang sama, disertai "
        "penulisan alasan penolakan dalam satu kalimat. Penolakan cukup dengan satu masukan yang "
        "menghasilkan dua keluaran, tetapi pembenaran bahwa suatu relasi adalah fungsi menuntut "
        "pemeriksaan berlaku untuk seluruh domain.",
        "Bab 11 buku ini memberi definisi pemetaan yang dilanggar contoh-contoh tersebut, dan "
        "kriteria geometris untuk menolaknya dikerjakan pada Subbab B di bab ini dan digunakan "
        "kembali pada kalibrasi baca grafik di Buku 02 Bab 2.",
        "Menganggap setiap persamaan yang dapat digambar merupakan fungsi; menolak relasi hanya "
        "karena grafiknya tidak mulus; menyimpulkan y² = x bukan relasi sama sekali.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 titik partisi garis bilangan.",
    ),
    s(
        "Uji garis vertikal secara geometris dan alasan aljabarnya",
        "Pembaca dapat menerapkan uji garis vertikal pada sebuah grafik serta menjelaskan mengapa "
        "kriteria itu setara dengan syarat ketunggalan nilai pada definisi fungsi.",
        [
            "Pernyataan uji garis vertikal",
            "Penerapannya pada grafik lingkaran, parabola vertikal, dan parabola horizontal",
            "Kesetaraan kriteria dengan banyaknya solusi y untuk satu nilai x",
        ],
        "Uji garis vertikal menyatakan bahwa sebuah grafik merupakan grafik fungsi tepat bila setiap "
        "garis tegak memotongnya paling banyak di satu titik. Garis tegak x = a untuk setiap a yang "
        "diuji; banyaknya titik potong menjadi ukuran; syaratnya dinyatakan sebagai paling banyak "
        "satu titik potong.",
        "Bayangkan garis x = a digeser melintasi grafik, hitung titik potongnya pada setiap "
        "kedudukan, lalu simpulkan bukan fungsi bila ada satu kedudukan dengan dua titik potong atau "
        "lebih.",
        "Contoh: Grafik y = x² lulus uji karena garis x = a memotong tepat satu titik, sedangkan "
        "grafik x = y² gagal karena garis x = 4 memotong di (4, 2) dan (4, −2). Latihan: uji dengan "
        "garis vertikal apakah y² = x + 1 fungsi y atas x.",
        "Kriteria dipakai pada empat grafik berbeda disertai penjelasan aljabar satu kalimat untuk "
        "setiap kesimpulan yang diambil. Uji ini berlaku untuk grafik pada bidang dengan sumbu tegak "
        "sebagai sumbu y; untuk kurva parametrik pengujian dilakukan setelah bentuk Kartesiusnya "
        "diperoleh pada Bab 22.",
        "Bab 8 buku ini menyediakan pengertian garis tegak yang menjadi alat uji ini, Bab 11 "
        "memberikan definisi yang setara dengannya, dan garis singgung tegak yang tidak melanggar uji "
        "dibahas di Buku 07 Bab 3.",
        "Menolak kurva sebagai fungsi hanya karena dua titiknya berdekatan; memakai uji garis tegak "
        "pada sumbu vertikal; menganggap uji ini sekaligus menentukan domain fungsi.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 titik partisi garis bilangan.",
    ),
    s(
        "Syarat keabsahan pemisahan cabang kurva",
        "Pembaca dapat memisahkan sebuah kurva menjadi cabang-cabang bernilai tunggal serta "
        "menetapkan syarat yang membuat setiap cabang sah sebagai fungsi tersendiri.",
        [
            "Penyelesaian persamaan terhadap y sehingga muncul dua tanda akar",
            "Pemilihan cabang atas dan cabang bawah",
            "Penentuan domain tiap cabang",
            "Verifikasi ketunggalan nilai pada setiap cabang",
        ],
        "Cabang fungsi adalah bagian kurva yang memenuhi syarat ketunggalan nilai sehingga dapat "
        "dituliskan sebagai fungsi tersendiri dengan domain tertentu. Cabang atas y = +√(r² − x²) dan "
        "cabang bawah y = −√(r² − x²); domain keduanya [−r, r]; penomoran cabang ditulis f₁ dan f₂.",
        "Selesaikan persamaan terhadap y, pisahkan tanda akar menjadi dua aturan, tetapkan domain "
        "yang membuat isi akar nonnegatif, lalu uji ketunggalan nilai pada tiap aturan.",
        "Contoh: Lingkaran x² + y² = 9 dipisah menjadi f₁(x) = √(9 − x²) dan f₂(x) = −√(9 − x²) "
        "dengan domain [−3, 3]; pada x = 0 diperoleh f₁(0) = 3 dan f₂(0) = −3 yang masing-masing "
        "tunggal. Latihan: tuliskan dua cabang fungsi dari lingkaran x² + y² = 25 beserta domainnya.",
        "Prosedur pemisahan pada dua contoh lengkap dengan penulisan aturan cabang, domainnya, serta "
        "pemeriksaan bahwa setiap masukan memberi tepat satu keluaran. Pemisahan sah hanya bila "
        "setiap cabang diberi domain yang sama atau lebih kecil dari domain kurva asal, dan gabungan "
        "dua cabang tidak boleh dianggap satu fungsi.",
        "Bab 9 buku ini menyediakan persamaan lingkaran yang dipisah di sini, Bab 19 memakai cabang "
        "terpilih agar fungsi memiliki invers, dan cabang utama invers trigonometri dipilih dengan "
        "logika serupa di Buku 07 Bab 8.",
        "Menulis y = ±√(9 − x²) sebagai satu fungsi; melupakan syarat domain sehingga isi akar "
        "menjadi negatif; menganggap pemisahan cabang mengubah bentuk kurva asalnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 titik partisi garis bilangan.",
    ),
    s(
        "Kurva lingkaran sebagai dua cabang fungsi",
        "Pembaca dapat menganalisis lingkaran sebagai gabungan dua fungsi setengah lingkaran serta "
        "menghitung domain dan range tiap cabang secara eksplisit.",
        [
            "Setengah lingkaran atas dan bawah",
            "Lingkaran berpusat di (h, k)",
            "Domain serta range tiap cabang",
            "Penggabungan cabang untuk memulihkan kurva asal",
            "Penentuan titik potong cabang dengan sumbu koordinat",
        ],
        "Setengah lingkaran atas adalah himpunan titik lingkaran yang ordinatnya tidak kurang dari "
        "ordinat pusat. Setengah lingkaran bawah adalah pasangannya dengan ordinat tidak lebih dari "
        "ordinat pusat. y = k ± √(r² − (x − h)²) sebagai dua cabang; domain bersama [h − r, h + r]; "
        "range cabang atas [k, k + r] dan cabang bawah [k − r, k].",
        "Tulis (x − h)² + (y − k)² = r², isolasi (y − k)² = r² − (x − h)², ambil akar dengan dua "
        "tanda, lalu pisahkan menjadi cabang atas dan bawah beserta domain masing-masing.",
        "Contoh: Lingkaran (x − 1)² + (y − 2)² = 4 memberi cabang atas y = 2 + √(4 − (x − 1)²) dengan "
        "domain [−1, 3] dan range [2, 4], sedangkan cabang bawahnya memiliki range [0, 2]. Latihan: "
        "tuliskan cabang atas dan bawah lingkaran (x − 2)² + (y + 1)² = 9.",
        "Dua contoh lengkap untuk lingkaran berpusat di titik asal dan di (h, k), masing-masing "
        "disertai domain, range, dan pemeriksaan nilai pada titik ujung cabang. Setiap cabang "
        "merupakan fungsi pada domain tertutup [h − r, h + r]; pada kedua ujung domain nilainya sama "
        "dengan k sehingga kedua cabang bertemu di titik itu.",
        "Bab 9 buku ini menurunkan bentuk standar lingkaran yang dipakai di sini, dan Bab 22 "
        "menunjukkan kurva yang sama lebih ringkas lewat persamaan parametrik serta koordinat kutub "
        "di Buku 20 Bab 2.",
        "Menuliskan domain cabang sebagai seluruh ℝ; mengira range cabang atas adalah [k − r, k + r]; "
        "menganggap dua cabang yang digabung kembali otomatis menjadi satu fungsi.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 titik partisi garis bilangan.",
    ),
    s(
        "Kasus batas: menganggap setiap persamaan dua peubah sebagai fungsi",
        "Pembaca dapat menolak anggapan bahwa setiap persamaan dua peubah mendefinisikan fungsi serta "
        "membiasakan pemeriksaan ketunggalan sebelum memakai notasi f.",
        [
            "Persamaan x = y² dan x² + y² = 1 sebagai penyangkal",
            "Persamaan yang tampak sederhana tetapi bukan fungsi y atas x",
            "Kebiasaan menuliskan y = f(x) hanya setelah uji lolos",
        ],
        "Persamaan dua peubah adalah pernyataan kesamaan yang memuat x dan y tanpa menetapkan mana "
        "masukan dan mana keluaran. Notasi fungsi hanya sah bila satu peubah ditetapkan sebagai "
        "masukan tunggal. y = f(x) dipakai setelah ketunggalan terjamin; bentuk implisit x = y² "
        "ditulis sebagai dua cabang y = √x dan y = −√x dengan domain x ≥ 0.",
        "Selesaikan persamaan terhadap y, hitung banyaknya solusi untuk satu nilai x sembarang, lalu "
        "tuliskan notasi fungsi hanya bila banyaknya solusi tepat satu pada seluruh domain.",
        "Contoh: Persamaan x = y² bukan fungsi y atas x karena x = 9 memberi y = 3 dan y = −3, tetapi "
        "ia tetap fungsi x atas y sehingga sah ditulis x = g(y) = y². Latihan: jelaskan mengapa x = "
        "y² − 1 bukan fungsi y atas x.",
        "Dua penyangkal penuh disertai perbaikan berupa pemisahan cabang, ditutup daftar periksa tiga "
        "langkah sebelum menulis notasi fungsi. Pemeriksaan satu nilai x hanya sanggup menyangkal "
        "kefungsiman; untuk membenarkan, alasan harus berlaku umum, misalnya karena akar yang diambil "
        "bertanda tunggal.",
        "Bab 11 buku ini menetapkan definisi yang menjadi acuan penolakan tersebut, dan bentuk "
        "implisit yang tidak dapat dipisah secara aljabar ditangani lewat diferensiasi implisit di "
        "Buku 07 Bab 1.",
        "Menulis f(x) = ±√x sebagai notasi fungsi; menganggap bentuk implisit pasti dapat diubah "
        "menjadi fungsi tanpa pemisahan cabang; menukar peran x dan y tanpa menyatakan perubahan itu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 titik partisi garis bilangan.",
    ),
)
