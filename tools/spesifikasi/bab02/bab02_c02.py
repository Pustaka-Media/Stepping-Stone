# -*- coding: utf-8 -*-
"""bab02_c02.py — Bab 2 Buku 02: Kalibrasi pembacaan grafik: skala sumbu dan satuan."""

from _umum import bab, s

BAB = bab(
    "Kalibrasi pembacaan grafik: skala sumbu dan satuan",
    "Ketelitian membaca grafik diperlakukan sebagai keterampilan yang dapat dilatih, mulai dari "
    "menentukan skala sebuah sumbu dari dua titik yang bertanda, memperkirakan nilai di antara "
    "dua tanda, sampai menyatakan batas ketelitian gambar itu sendiri, dan pembaca dilatih "
    "membaca satuan dan label sumbu sebelum menafsirkan nilai, serta memutuskan kapan sebuah "
    "gambar sudah tidak cukup dan hitungan wajib dipakai, dan kasus batasnya adalah sumbu yang "
    "tiap bagiannya mewakili selisih nilai yang berbeda. Pengertian fungsi dan cara menghitung "
    "nilainya dari aturan tuntas di Buku 01 Bab 11.",
    s(
        "Menentukan skala sebuah sumbu dari dua titik yang bertanda",
        "Menetapkan cara menentukan skala sebuah sumbu dari dua tanda yang tertulis padanya, sehingga "
        "setiap bagian di antara dua garis kisi dapat diberi nilai dan pembacaan tidak lagi "
        "bergantung pada perkiraan",
        [
            "Pengertian skala sebagai nilai satu bagian kisi",
            "Cara menghitungnya dari dua tanda dan banyaknya bagian di antaranya",
            "Skala yang berbeda pada sumbu masukan dan sumbu keluaran",
            "Pemeriksaan ulang skala yang sudah diperoleh",
        ],
        "Tanda sumbu adalah bilangan yang tertulis pada sebuah sumbu; bagian kisi adalah jarak antara "
        "dua garis kisi yang berdekatan; skala sebuah sumbu adalah nilai yang diwakili oleh satu "
        "bagian kisi pada sumbu itu. skala ditulis sebagai selisih dua tanda dibagi banyaknya bagian "
        "di antaranya, skala sumbu masukan dan skala sumbu keluaran disebut terpisah, dan hasil "
        "pembacaan sebuah titik ditulis dengan menyebut skala yang dipakai.",
        "Pertama cari dua tanda yang berdekatan pada sumbu yang akan ditentukan skalanya, lalu hitung "
        "selisih kedua tanda itu, kemudian hitung banyaknya bagian kisi di antara keduanya, "
        "selanjutnya bagilah selisih tanda dengan banyaknya bagian sehingga diperoleh skala = selisih "
        "tanda dibagi banyaknya bagian, dan uji ulang dengan mengalikan skala itu dengan banyaknya "
        "bagian dari tanda pertama ke sebuah titik lain lalu membandingkannya dengan tanda pada titik "
        "tersebut",
        "Contoh: Contoh pertama menentukan skala sebuah sumbu yang bertanda 0 dan 4 dengan delapan "
        "bagian kisi di antaranya sehingga skalanya 0,5 per bagian, berlaku untuk seluruh sumbu itu; "
        "contoh kedua menentukan skala sumbu lain yang bertanda 0 dan 10 dengan lima bagian sehingga "
        "skalanya 2 per bagian dan memperlihatkan bahwa kedua sumbu pada satu gambar dapat memiliki "
        "skala yang berbeda. Latihan: tentukan skala per bagian sumbu yang menandai 0 dan 4 dengan "
        "sepuluh bagian kisi di antaranya.",
        "Penentuan skala dikerjakan sampai pembaca dapat menyebut nilai satu bagian pada kedua sumbu, "
        "tanpa membahas pemilihan skala yang paling baik untuk menggambar. Kisi pada sumbu dianggap "
        "berjarak sama sehingga satu skala berlaku untuk seluruh sumbu, dan pengertian bilangan serta "
        "kedudukannya pada garis bilangan tidak dibahas di sini karena tuntas di: Buku 01 Bab 1.",
        "Skala yang diperoleh di sini dipakai langsung untuk memperkirakan nilai pada Subbab B di bab "
        "ini, sedangkan kedudukan sebuah bilangan pada garis bilangan beserta urutannya dijelaskan di "
        "Buku 01 Bab 1",
        "Menganggap kedua sumbu pada satu gambar selalu memiliki skala yang sama; menghitung "
        "banyaknya bagian kisi dari tanda nol sampai titik yang dibaca dan bukan antara dua tanda "
        "yang berdekatan; memakai skala tanpa mengujinya ulang pada tanda ketiga yang sudah tertulis",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala sumbu koordinat.",
    ),
    s(
        "Memperkirakan nilai di antara dua tanda dengan interpolasi baca",
        "Melatih perkiraan sebuah nilai yang letaknya di antara dua tanda dengan interpolasi baca, "
        "dan menetapkan kapan perkiraan itu boleh dipakai serta kapan ia wajib diganti dengan "
        "hitungan",
        [
            "Cara memperkirakan nilai di antara dua tanda dengan membandingkan kedudukannya",
            "Beda perkiraan pada kurva lurus dan pada kurva lengkung",
            "Besarnya galat yang wajar dari sebuah perkiraan baca",
            "Tanda bahwa sebuah perkiraan tidak dapat dipercaya",
        ],
        "Interpolasi baca adalah perkiraan nilai di antara dua tanda berdasarkan kedudukan titik pada "
        "gambar; perkiraan pada kurva lurus bernilai tepat bila kurvanya memang lurus di antara kedua "
        "tanda; galat baca adalah selisih antara nilai perkiraan dan nilai sebenarnya. nilai "
        "perkiraan ditulis dengan menyebut skala yang dipakai dan kedudukan titik relatif terhadap "
        "dua tanda terdekat, galat baca ditulis sebagai selisih nilai perkiraan dikurangi nilai "
        "sebenarnya, dan ketelitian baca dinyatakan dengan banyaknya angka di belakang koma yang "
        "masih dapat dipertanggungjawabkan.",
        "Pertama tentukan skala sumbunya lebih dulu, lalu cari dua tanda terdekat yang mengapit titik "
        "yang akan dibaca, kemudian perkirakan kedudukan titik itu sebagai pecahan dari jarak antara "
        "kedua tanda, selanjutnya hitung nilai perkiraannya sebagai tanda bawah ditambah pecahan itu "
        "dikalikan skala, dan uji ulang dengan membandingkan hasilnya terhadap nilai hitungan bila "
        "aturannya diketahui sehingga galatnya = nilai perkiraan dikurangi nilai sebenarnya",
        "Contoh: Contoh pertama memperkirakan nilai kurva y = 2x + 1 di x = 3 untuk x pada selang [2; "
        "4] dari gambar yang menandai x = 2 dengan y = 5 dan x = 4 dengan y = 9 sehingga titik tengah "
        "memberi 7, dan hitungannya memang memberi 7 karena kurvanya lurus; contoh kedua menunjukkan "
        "bahwa cara yang sama pada sebuah kurva lengkung dapat meleset, sebab kedudukan tengah pada "
        "sebuah lengkung tidak selalu memberi nilai tengah antara kedua ujungnya. Latihan: perkirakan "
        "nilai kurva linear di x = 3,5 bila gambar menandai (3, 5) dan (4, 7).",
        "Interpolasi baca dikerjakan sampai pembaca dapat menyebut nilai perkiraan beserta alasan "
        "kedudukannya, tanpa menurunkan rumus interpolasi yang lebih teliti. Perkiraan ini "
        "mengandaikan kurva tidak berubah arah di antara dua tanda yang dipakai, dan hasil bagi beda "
        "hingga sebagai ukuran laju perubahan rata-rata tidak dibahas di sini karena tuntas di: Buku "
        "01 Bab 23.",
        "Skala yang menjadi dasar perkiraan ini ditentukan pada Subbab A di bab ini, sedangkan hasil "
        "bagi beda hingga yang menjadi ukuran laju perubahan rata-rata antara dua titik dijelaskan di "
        "Buku 01 Bab 23",
        "Memakai interpolasi baca pada kurva yang berubah arah di antara dua tanda tanpa "
        "menyadarinya; menyatakan nilai perkiraan dengan lebih banyak angka desimal daripada yang "
        "dapat dipertanggungjawabkan oleh skalanya; mengganti hitungan dengan perkiraan baca padahal "
        "aturannya sudah diketahui",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala sumbu koordinat.",
    ),
    s(
        "Satuan, label sumbu, dan akibatnya pada penafsiran sebuah nilai",
        "Menegaskan bahwa sebuah angka pada grafik belum bermakna sebelum satuannya dan label "
        "sumbunya dibaca, sebab satuan yang berbeda menghasilkan tafsiran yang berbeda atas gambar "
        "yang sama",
        [
            "Letak dan arti label sumbu",
            "Akibat pergantian satuan pada tafsiran sebuah nilai",
            "Perbandingan dua gambar yang bentuknya sama namun satuannya berbeda",
            "Cara menyatakan sebuah nilai beserta satuannya agar maknanya tidak mendua",
        ],
        "Label sumbu adalah keterangan yang menyebut besaran dan satuan pada sebuah sumbu; satuan "
        "adalah ukuran yang membuat sebuah bilangan bermakna; dua gambar yang sebangun adalah dua "
        "gambar dengan bentuk kurva sama namun satuan atau skala yang berbeda. sebuah nilai ditulis "
        "sebagai bilangan diikuti satuannya, perbandingan dua satuan dinyatakan dengan faktor "
        "pengali, dan keterangan sumbu dibaca lebih dulu sebelum nilai pada sumbu itu disebut.",
        "Pertama baca label kedua sumbu dan catat besaran serta satuannya, lalu bandingkan satuan "
        "pada gambar yang sedang dibaca dengan satuan yang diminta oleh pertanyaannya, kemudian bila "
        "keduanya berbeda nyatakan faktor pengalinya, selanjutnya kalikan nilai yang terbaca dengan "
        "faktor itu sehingga nilai dalam satuan yang diminta = nilai terbaca × faktor pengali, dan "
        "uji ulang hasilnya dengan memastikan besarnya masuk akal terhadap keterangan pada label "
        "sumbunya",
        "Contoh: Contoh pertama membaca sebuah grafik yang sumbu keluarnya berlabel kilometer "
        "sehingga nilai 5 dibaca sebagai 5 km dan sama dengan 5000 m dengan faktor pengali 1000 yang "
        "berlaku untuk setiap nilai pada sumbu itu; contoh kedua menunjukkan dua gambar dengan bentuk "
        "kurva yang sama namun sumbu keluarannya berlabel kilometer pada yang pertama dan meter pada "
        "yang kedua, sehingga angka 5 pada gambar kedua berarti 5 m dan seribu kali lebih kecil. "
        "Latihan: sebuah grafik berlabel sumbu tegak dalam meter menunjukkan angka 3; sebutkan "
        "nilainya dalam sentimeter.",
        "Pemeriksaan satuan dikerjakan sampai pembaca dapat menyatakan sebuah nilai lengkap dengan "
        "satuannya, tanpa membahas konversi satuan yang rumit antar sistem pengukuran. Label sumbu "
        "dianggap tertulis dengan benar pada gambar yang dibaca, dan penyusunan sebuah fungsi model "
        "dari besaran fisis beserta pemilihan satuannya tidak dibahas di sini karena tuntas di: Buku "
        "01 Bab 24.",
        "Ketelitian angka yang dibaca bersama satuannya dibatasi pada Subbab D di bab ini, sedangkan "
        "penyusunan sebuah fungsi model dari besaran geometri dan fisis beserta pemilihan satuannya "
        "digarap di Buku 01 Bab 24",
        "Menyebut sebuah angka dari grafik tanpa menyebut satuannya sehingga nilainya tidak dapat "
        "dipakai; mengira dua gambar yang bentuknya sama pasti menyatakan besaran yang sama; "
        "mengalikan dengan faktor pengali yang arahnya terbalik sehingga hasilnya berbeda seribu kali",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala sumbu koordinat.",
    ),
    s(
        "Batas ketelitian sebuah gambar dan kapan hitungan wajib dipakai",
        "Menetapkan batas ketelitian sebuah gambar sebagai sumber angka, sehingga pembaca tahu kapan "
        "sebuah hasil baca sudah cukup dan kapan hitungan wajib menggantikan gambar",
        [
            "Sumber galat pada sebuah gambar yaitu ketebalan garis, skala kisi, dan ketajaman pembacaan",
            "Cara menaksir besar galat dari skala sumbunya",
            "Tanda bahwa pertanyaan menuntut ketelitian melebihi kemampuan gambar",
            "Keputusan memakai hitungan sebagai pengganti",
        ],
        "Batas ketelitian sebuah gambar adalah galat terbesar yang wajar dari sebuah pembacaan; "
        "ketebalan garis adalah lebar goresan yang membuat satu kedudukan mewakili sebuah selang "
        "kecil; tuntutan ketelitian adalah banyaknya angka di belakang koma yang diminta oleh sebuah "
        "pertanyaan. batas ketelitian dinyatakan sebagai setengah skala kisi, galat baca ditulis "
        "sebagai selisih nilai terbaca dan nilai sebenarnya, dan tuntutan ketelitian dinyatakan "
        "dengan banyaknya angka desimal yang diminta.",
        "Pertama tentukan skala kisi pada sumbu yang dibaca, lalu tetapkan batas ketelitiannya "
        "sebagai setengah skala itu, kemudian bandingkan batas ketelitian dengan tuntutan ketelitian "
        "yang diminta oleh pertanyaannya, selanjutnya bila batas ketelitian lebih besar dari tuntutan "
        "itu nyatakan gambar tidak cukup dan hitungan wajib dipakai, dan uji ulang keputusan itu "
        "dengan menghitung galat sebuah contoh baca yaitu galat = nilai terbaca dikurangi nilai "
        "sebenarnya",
        "Contoh: Contoh pertama membaca sebuah gambar berskala satu bagian kisi mewakili 0,2 satuan "
        "sehingga batas ketelitiannya 0,1 dan sebuah bacaan 2,3 dapat berarti nilai sebenarnya 2,31 "
        "dengan galat 0,01 yang masih di dalam batas; contoh kedua menunjukkan pertanyaan yang "
        "menuntut empat angka di belakang koma sehingga batas ketelitian 0,1 jelas tidak cukup dan "
        "hitungan wajib menggantikan pembacaan gambar untuk setiap masukan pada domain yang diminta. "
        "Latihan: sebutkan batas ketelitian gambar yang satu bagian kisinya mewakili 0,5 satuan.",
        "Penaksiran galat dikerjakan sampai pembaca dapat menyebut satu angka batas galat dari skala "
        "gambar, tanpa membahas analisis galat numerik secara umum. Gambar yang dibaca dianggap "
        "digambar dengan kisi yang berjarak sama, dan gagasan pendekatan terukur yang mendasari "
        "penilaian ketelitian tidak dibahas di sini karena tuntas di: Buku 03 Bab 1.",
        "Perkiraan nilai yang batas ketelitiannya dinilai di sini dikerjakan pada Subbab B di bab "
        "ini, sedangkan gagasan pendekatan terukur beserta tabel nilai dua arah yang menggantikannya "
        "dijelaskan di Buku 03 Bab 1",
        "Menyebut hasil baca gambar dengan banyak angka desimal seolah-olah ketelitiannya setinggi "
        "hitungan; memakai sebuah gambar untuk memutuskan kesamaan dua nilai yang selisihnya lebih "
        "kecil dari batas ketelitiannya; mengabaikan ketebalan garis sehingga satu kedudukan dibaca "
        "sebagai satu nilai tunggal",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala sumbu koordinat.",
    ),
    s(
        "Kasus batas: sumbu yang tiap bagiannya mewakili selisih nilai yang berbeda",
        "Menguji seluruh keterampilan kalibrasi pada sebuah sumbu yang tiap bagiannya mewakili "
        "selisih nilai yang berbeda, sehingga pembaca menyadari bahwa kisi yang tampak seragam dapat "
        "menyembunyikan skala yang tidak seragam",
        [
            "Ciri sumbu yang skalanya tidak seragam",
            "Cara mengenalinya dari tanda-tanda yang tertulis",
            "Akibatnya pada setiap pembacaan nilai",
            "Tindakan yang wajib diambil sebelum memakai gambar semacam itu",
        ],
        "Skala tidak seragam berarti satu bagian kisi mewakili selisih nilai yang berbeda dari bagian "
        "kisi yang lain; sumbu patah adalah sumbu yang sebagian rentangnya dipadatkan atau "
        "direntangkan; tanda pembanding adalah dua tanda tertulis yang selisihnya dapat dihitung dan "
        "dibandingkan dengan jaraknya. selisih antar-tanda ditulis sebagai pengurangan dua tanda yang "
        "berdekatan, ketidakseragaman dinyatakan dengan menunjukkan dua selisih yang tidak sama pada "
        "jarak kisi yang sama, dan sumbu patah ditandai dengan menyebut bagian mana yang skalanya "
        "berbeda.",
        "Pertama baca seluruh tanda yang tertulis pada sumbu itu, lalu hitung selisih tiap pasangan "
        "tanda yang berdekatan, kemudian bandingkan selisih-selisih itu untuk memeriksa apakah "
        "selisih pertama = selisih kedua padahal jarak kisinya sama, selanjutnya bila ada dua selisih "
        "yang berbeda nyatakan skalanya tidak seragam dan tunjukkan bagian mana yang berubah, dan uji "
        "ulang dengan memilih sebuah titik di bagian yang berubah lalu hitung nilainya memakai skala "
        "bagian itu dan bukan skala bagian yang lain",
        "Contoh: Contoh pertama memeriksa sebuah sumbu yang bagian pertamanya mewakili selisih 1 dan "
        "bagian keduanya mewakili selisih 10 sehingga sebuah titik yang tampak berada di tengah "
        "sebenarnya bernilai 10 dan bukan 5,5 dan ketidakseragaman itu berlaku untuk seluruh bagian "
        "sumbu; contoh kedua memeriksa sumbu bertanda 1, 10, dan 100 dengan jarak kisi yang sama "
        "sehingga selisihnya 9 lalu 90 dan ketidakseragamannya terbukti dari dua selisih yang berbeda "
        "pada jarak yang sama. Latihan: jelaskan mengapa sumbu yang bagian pertamanya mewakili 1 dan "
        "bagian keduanya mewakili 10 tidak dapat dipakai membaca nilai.",
        "Kasus ini diperiksa pada tiga tanda sehingga pembaca dapat menunjukkan bahwa selisih "
        "antar-tanda tidak sama, tanpa membahas pembangunan skala logaritmik sebagai sebuah sistem. "
        "Sumbu yang diperiksa dianggap memuat cukup tanda tertulis untuk membandingkan selisihnya, "
        "dan sifat fungsi logaritma yang menjadi dasar sebuah skala tidak seragam tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 17.",
        "Penentuan skala yang menjadi dasar pemeriksaan ini dikerjakan pada Subbab A di bab ini, "
        "sedangkan sifat fungsi logaritma yang menghasilkan selisih yang tampak seragam pada sumbu "
        "semacam itu dijelaskan di Buku 01 Bab 17",
        "Menganggap kisi yang jaraknya sama pasti mewakili selisih nilai yang sama; membaca sebuah "
        "titik dengan skala bagian lain pada sumbu yang patah; memakai gambar bersumbu tidak seragam "
        "untuk membandingkan dua nilai yang berdekatan",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala sumbu koordinat.",
    ),
    s(
        "Membaca grafik hasil ukur sebagai pemeriksa rumus",
        "Pembaca mampu memilih dan mengurutkan transformasi yang tepat untuk mengubah satu grafik "
        "menjadi grafik lain.",
        [
            "Tujuh transformasi: geser tegak, geser mendatar, renggang tegak, renggang mendatar, cermin "
            "sumbu x, cermin sumbu y, dan nilai mutlak",
            "Aturan urutan: kerjakan yang paling dekat peubah lebih dulu",
            "Contoh y = −2f(x − 1) + 3",
        ],
        "Peta transformasi adalah daftar tujuh perubahan bentuk beserta lambangnya pada rumus. Urutan "
        "pengerjaan ditentukan oleh kedekatan perubahan itu dengan peubah x: yang menempel pada x "
        "dikerjakan lebih dulu, lalu yang menempel pada nilai fungsi.",
        "Pertama baca rumusnya dari dalam ke luar, lalu terapkan perubahan yang menempel pada x, "
        "kemudian terapkan yang menempel pada nilai fungsi, misalnya −2f(x − 1) + 3 berarti geser "
        "kanan 1, renggang tegak 2, cermin sumbu x, lalu geser naik 3.",
        "Contoh: y = −2f(x − 1) + 3 mengubah titik (0, 1) menjadi (1; 1) lalu (1; −2) lalu (1; 1), "
        "sedangkan y = f(2x) memampatkan mendatar dengan faktor 1/2. Latihan: uraikan urutan "
        "transformasi y = 3f(x + 2) − 1. Latihan: tentukan representasi termurah untuk pertanyaan "
        "apakah f naik pada selang [1, 4].",
        "Peta ini hanya memuat transformasi yang dibahas pada Bab 7 sampai Bab 13; perubahan bentuk "
        "lain seperti rotasi tidak termasuk cakupan buku ini.",
        "Subbab ini memakai Bab 1 sampai Bab 3 dan menutup rangkaian representasi.",
        "Menerapkan pergeseran mendatar dengan arah yang terbalik, sehingga grafik bergeser ke kiri "
        "padahal seharusnya ke kanan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "urutan transformasi.",
    ),
)
