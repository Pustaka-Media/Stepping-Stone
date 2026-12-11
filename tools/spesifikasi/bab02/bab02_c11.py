# -*- coding: utf-8 -*-
"""bab02_c11.py — Bab 11 Buku 02: Gabungan transformasi dan urutan yang menentukan hasil."""

from _umum import bab, s

BAB = bab(
    "Gabungan transformasi dan urutan yang menentukan hasil",
    "Beberapa transformasi yang diterapkan sekaligus memerlukan urutan yang disepakati, dan bab "
    "ini menetapkan urutan baku itu lalu memperlihatkan dua urutan yang memberi hasil berbeda "
    "beserta alasan perbedaannya, dan pembaca dilatih menerapkan urutan baku pada sebuah grafik "
    "dasar dan menguraikan sebuah gambar menjadi daftar transformasinya, dan dua transformasi "
    "yang menyentuh koordinat berbeda dihadirkan sebagai kasus batas yang ternyata dapat ditukar "
    "tanpa mengubah hasil. Dekomposisi sebuah fungsi menjadi komposisi dua fungsi tuntas di Buku "
    "01 Bab 13.",
    s(
        "Urutan baku penerapan beberapa transformasi sekaligus",
        "Menetapkan urutan baku menerapkan beberapa transformasi sekaligus pada satu kurva, yaitu "
        "skala dan pencerminan lebih dulu, lalu pergeseran, sehingga dua orang yang mengerjakan rumus "
        "yang sama memperoleh gambar yang sama",
        [
            "Bentuk umum keluaran sama dengan a f(b(x kurang c)) tambah d beserta arti keempat hurufnya",
            "Urutan penerapan dari dalam kurung ke luar untuk menggambar",
            "Urutan sebaliknya untuk membaca",
            "Kedudukan pencerminan di dalam kelompok skala",
        ],
        "Transformasi gabungan adalah penerapan beberapa pergeseran, skala, dan pencerminan pada satu "
        "kurva dasar, sedangkan urutan baku adalah kesepakatan urutan pengerjaannya yaitu skala dan "
        "pencerminan lebih dulu kemudian pergeseran. y = 2(x − 1)² + 3 memuat skala tegak 2, "
        "pergeseran mendatar ke kanan 1, dan pergeseran tegak naik 3; titik terendah hasilnya (1, 3); "
        "nilai pada x = 0, 1, 2, 3 adalah 5, 3, 5, 11.",
        "Pertama baca bentuknya sebagai y = 2(x − 1)² + 3 dan pisahkan hurufnya yaitu a = 2, c = 1, "
        "dan d = 3, lalu terapkan skala tegak 2 pada y = x² sehingga titik (1, 1) menjadi (1, 2), "
        "kemudian geser ke kanan 1 dan naik 3 sehingga titik terendahnya berpindah dari (0, 0) ke (1, "
        "3), selanjutnya uji x = 3 memberi 2(4) + 3 = 11, dan simpulkan urutan baku yang dipakai",
        "Contoh: Contoh pertama menerapkan urutan baku pada y = 2(x − 1)² + 3 yang berlaku untuk x "
        "real dan memperoleh titik terendah (1, 3) dengan nilai 11 pada x = 3; contoh kedua "
        "menerapkan urutan baku pada y = −0,5(x + 2)² + 4 yang berlaku untuk x real dan memperoleh "
        "titik tertinggi (−2, 4) dengan nilai 2 pada x = 0. Latihan: uraikan transformasi y = 2(x − "
        "1)² + 3 menurut urutan pengerjaannya.",
        "Urutan dibakukan pada gabungan tiga transformasi dengan konstanta bulat dan setengah, "
        "sedangkan pembuktian bahwa urutan lain pada umumnya berbeda diserahkan kepada subbab "
        "pembanding sesudah ini. Fungsi dasar yang dipakai mempunyai gambar yang dikenal dan keempat "
        "konstanta berupa bilangan tetap, sedangkan pengenalan fungsi dasar yang tersamar oleh sebuah "
        "faktor sekutu tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan "
        "pada bab sketsa gabungan dari rumus ke gambar.",
        "Gabungan pergeseran mendatar dan pergeseran tegak pada satu kurva dikerjakan di Bab 8 buku "
        "ini, sedangkan bentuk parabola beserta titik baliknya yang menjadi fungsi dasar contoh "
        "diberikan di Buku 01 Bab 9",
        "Menerapkan pergeseran lebih dulu lalu skala sehingga konstanta pergeseran ikut terkalikan "
        "tanpa disadari; membaca huruf c sebagai arah pergeseran yang searah dengan tandanya padahal "
        "pergeseran mendatar berlawanan arah; mencampurkan pencerminan ke dalam kelompok pergeseran "
        "sehingga tanda kurva hasil terbalik",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "gabungan transformasi.",
    ),
    s(
        "Dua urutan yang memberi hasil berbeda beserta alasan perbedaannya",
        "Memperlihatkan bahwa dua urutan yang berbeda dapat memberi hasil yang berbeda pada "
        "transformasi yang sama, dengan menelusuri satu titik kunci yang berpindah ke dua tempat "
        "berlainan menurut urutan yang dipilih",
        [
            "Perbandingan geser lalu skala melawan skala lalu geser pada keluaran",
            "Titik kunci yang berakhir pada ketinggian berbeda",
            "Alasan konstanta pergeseran ikut terkalikan bila skala diterapkan sesudahnya",
            "Cara memutuskan urutan dari bentuk tertulisnya",
        ],
        "Dua urutan disebut setara bila keduanya memberi gambar yang sama persis untuk setiap kurva "
        "dasar, dan tidak setara bila ada satu titik saja yang berakhir pada tempat yang berbeda "
        "menurut kedua urutan itu. urutan pertama y = x² digeser naik 3 lalu diskala 2 memberi y = "
        "2(x² + 3) = 2x² + 6 dengan titik terendah (0, 6); urutan kedua diskala 2 lalu digeser naik 3 "
        "memberi y = 2x² + 3 dengan titik terendah (0, 3); selisih titik terendahnya 3 satuan.",
        "Pertama kerjakan urutan geser lalu skala pada titik terendah (0, 0) sehingga titik itu "
        "menjadi (0, 3) lalu menjadi (0, 6) dan persamaannya y = 2x² + 6, lalu kerjakan urutan "
        "sebaliknya sehingga titik yang sama menjadi (0, 0) karena 2 × 0 = 0 kemudian menjadi (0, 3) "
        "dan persamaannya y = 2x² + 3, kemudian bandingkan kedua titik terendah itu yaitu (0, 6) "
        "melawan (0, 3), selanjutnya tuliskan kedua persamaan hasilnya, dan simpulkan bahwa urutan "
        "mengubah hasil",
        "Contoh: Contoh pertama membandingkan titik terendah (0, 6) hasil urutan geser lalu skala "
        "dengan (0, 3) hasil urutan sebaliknya yang berlaku untuk x real; contoh kedua membandingkan "
        "nilai pada x = 1 yaitu 2(1 + 3) = 8 melawan 2(1) + 3 = 5 yang berlaku untuk x real dan "
        "menunjukkan selisih yang sama besar yaitu 3. Latihan: jelaskan mengapa urutan geser lalu "
        "renggang berbeda hasilnya dari renggang lalu geser.",
        "Perbandingan dikerjakan pada satu parabola dengan konstanta 2 dan 3, sedangkan pasangan "
        "urutan yang melibatkan skala mendatar hanya disimpulkan polanya tanpa digambar satu per "
        "satu. Kedua transformasi yang dibandingkan menyentuh koordinat yang sama, sedangkan dua "
        "transformasi yang menyentuh koordinat berbeda dan ternyata dapat ditukar tidak dibahas di "
        "sini karena tuntas di: Subbab E di bab ini.",
        "Skala tegak sebagai perkalian keluaran yang mengalikan pula konstanta pergeseran dikerjakan "
        "di Bab 9 buku ini, sedangkan operasi aljabar pada dua fungsi yang menjadi dasar hitungan ini "
        "diberikan di Buku 01 Bab 13",
        "Menganggap urutan pengerjaan tidak penting karena operasi hitung biasa sering dapat ditukar; "
        "menerapkan skala pada persamaan yang sudah digeser tanpa mengalikan konstanta pergeserannya; "
        "menyimpulkan dua urutan setara hanya karena titik terendahnya kebetulan sama pada satu "
        "contoh",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "gabungan transformasi.",
    ),
    s(
        "Menerapkan urutan baku pada sebuah grafik dasar",
        "Melatih menerapkan urutan baku pada sebuah grafik dasar sampai menjadi gambar hasil yang "
        "utuh, dengan mencatat perpindahan titik kunci pada setiap langkah supaya kesalahan urutan "
        "terlihat pada langkah tempat ia terjadi",
        [
            "Lembar langkah berisi gambar antara sesudah tiap transformasi",
            "Pemindahan titik terendah dan dua titik biasa",
            "Pelukisan gambar akhir melalui titik-titik hasil",
            "Pemeriksaan akhir dengan satu nilai pada rumus gabungan",
        ],
        "Gambar antara adalah gambar kurva sesudah satu langkah transformasi dan sebelum langkah "
        "berikutnya, dan mencatat gambar antara berarti menuliskan letak titik kunci pada tiap "
        "langkah bukan hanya pada gambar akhir. mulai y = x² bertitik terendah (0, 0); sesudah skala "
        "2 titik (1, 1) menjadi (1, 2); sesudah geser kanan 1 dan naik 3 titik terendah menjadi (1, "
        "3); hasil akhir y = 2(x − 1)² + 3 memberi 5 pada x = 0.",
        "Pertama gambar kurva dasar y = x² dengan titik terendah (0, 0) dan titik (1, 1), lalu "
        "terapkan skala tegak 2 sehingga (1, 1) menjadi (1, 2), kemudian geser seluruh gambar ke "
        "kanan 1 sehingga titik terendah menjadi (1, 0), selanjutnya naikkan 3 menjadi (1, 3) dan "
        "lukis parabola akhirnya, dan simpulkan dengan menguji y = 2(0 − 1)² + 3 = 5 pada x = 0",
        "Contoh: Contoh pertama menerapkan tiga langkah pada y = x² yang berlaku untuk x real sampai "
        "menjadi y = 2(x − 1)² + 3 dengan titik terendah (1, 3); contoh kedua menerapkan skala "
        "setengah, cermin, dan geser pada y = x² yang berlaku untuk x real sampai menjadi y = −0,5(x "
        "+ 2)² + 4 dengan titik tertinggi (−2, 4). Latihan: gambar y = −(x + 2)² + 1 lalu sebutkan "
        "titik puncaknya.",
        "Penerapan dikerjakan pada parabola dan kurva nilai mutlak dengan tiga transformasi, "
        "sedangkan gambar antara boleh disketsa kasar karena yang diperiksa adalah letak titik "
        "kuncinya. Fungsi dasar digambar dari titik yang sudah diketahui tanpa tabel baru, sedangkan "
        "memilih transformasi dari bentuk yang tampak pada sebuah gambar asing digarap tersendiri "
        "pada bab sintesis penutup dan tidak ada materi yang didelegasikan di subbab ini.",
        "Menggambar hasil skala tegak dan skala mendatar dari sebuah grafik dasar dikerjakan di Bab 9 "
        "dan Bab 10 buku ini, sedangkan titik balik sebuah parabola sebagai titik kunci yang "
        "dipindahkan diberikan di Buku 01 Bab 9",
        "Melompat langsung ke gambar akhir sehingga kesalahan urutan tidak dapat ditunjuk langkahnya; "
        "menggeser gambar antara dengan konstanta yang sudah terkalikan oleh skala langkah "
        "sebelumnya; lupa mengubah letak titik potong sumbu pada langkah pergeseran mendatar",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "gabungan transformasi.",
    ),
    s(
        "Menguraikan sebuah gambar menjadi urutan transformasinya",
        "Melatih menguraikan sebuah gambar menjadi urutan transformasinya, yaitu membaca fungsi "
        "dasarnya, faktor skalanya, dan kedua pergeserannya dari letak titik kunci gambar itu "
        "dibandingkan dengan titik kunci dasarnya",
        [
            "Pembandingan titik terendah gambar dengan titik terendah fungsi dasar untuk memperoleh kedua "
            "pergeseran",
            "Pembagian ketinggian satu titik untuk memperoleh skala",
            "Tanda negatif sebagai petunjuk pencerminan",
            "Penulisan bentuk gabungan dari hasil bacaan itu",
        ],
        "Menguraikan sebuah gambar berarti menentukan daftar transformasi yang mengubah fungsi dasar "
        "menjadi gambar itu, dan daftar tersebut lengkap bila menerapkan daftarnya pada fungsi dasar "
        "menghasilkan gambar yang sama. gambar bertitik terendah (1, 3) dan melalui (0, 5) serta (3, "
        "11); fungsi dasar y = x² bertitik terendah (0, 0); pergeserannya kanan 1 dan naik 3; skala "
        "dari titik (3, 11) adalah (11 − 3) dibagi 4 = 2.",
        "Pertama baca titik terendah gambar yaitu (1, 3) dan bandingkan dengan (0, 0) sehingga "
        "pergeserannya kanan 1 dan naik 3, lalu ambil titik (3, 11) dan hitung ketinggiannya di atas "
        "titik terendah yaitu 11 − 3 = 8, kemudian bagi dengan nilai dasar pada masukan yang sama "
        "sesudah digeser yaitu (3 − 1)² = 4 sehingga skalanya 8 dibagi 4 = 2, selanjutnya tuliskan y "
        "= 2(x − 1)² + 3, dan simpulkan dengan menguji x = 0 memberi 5",
        "Contoh: Contoh pertama menguraikan parabola bertitik terendah (1, 3) yang berlaku untuk x "
        "real menjadi skala 2, geser kanan 1, dan naik 3; contoh kedua menguraikan kurva bertitik "
        "tertinggi (−2, 4) yang berlaku untuk x real menjadi cermin, skala setengah, geser kiri 2, "
        "dan naik 4 lalu menuliskannya sebagai y = −0,5(x + 2)² + 4. Latihan: tentukan rumus grafik "
        "yang diperoleh dari y = x² setelah digeser kanan 2 dan diperbesar 3 kali secara tegak.",
        "Gambar yang diuraikan berasal dari parabola dan kurva akar dengan tiga transformasi, "
        "sedangkan gambar yang fungsi dasarnya belum dikenali dikembalikan lebih dulu kepada bab "
        "pemilihan fungsi dasar. Fungsi dasar gambar dapat dikenali dari bentuk keseluruhannya, "
        "sedangkan memilih fungsi dasar dari bentuk sebuah gambar yang belum dikenal digarap "
        "tersendiri pada bab pembangunan persamaan dari grafik dan tidak ada materi yang "
        "didelegasikan di subbab ini.",
        "Membaca besar pergeseran dari dua gambar yang diberikan dikerjakan di Bab 7 buku ini, "
        "sedangkan perilaku kurva polinomial di sekitar akarnya yang menjadi bahan bacaan titik kunci "
        "diberikan di Buku 01 Bab 20",
        "Membaca pergeseran dari titik potong sumbu gambar dan bukan dari titik kuncinya sehingga "
        "skalanya ikut terbaca sebagai pergeseran; menentukan skala dari ketinggian mutlak sebuah "
        "titik tanpa mengurangkan ketinggian titik terendahnya; melupakan pencerminan karena gambar "
        "hasil tampak hanya lebih pipih dari fungsi dasarnya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "gabungan transformasi.",
    ),
    s(
        "Kasus batas: dua transformasi yang dapat ditukar tanpa mengubah hasil",
        "Menemukan pasangan transformasi yang ternyata dapat ditukar tanpa mengubah hasil, yaitu "
        "pasangan yang menyentuh koordinat yang berbeda, sehingga urutan baku tetap dipakai sebagai "
        "kebiasaan meskipun pada pasangan itu urutan tidak menentukan",
        [
            "Pasangan pergeseran tegak dengan pergeseran mendatar",
            "Pasangan skala tegak dengan skala mendatar",
            "Alasan keduanya tidak saling mengalikan",
            "Pasangan pada koordinat yang sama yang tetap tidak dapat ditukar sebagai pembanding",
        ],
        "Dua transformasi disebut dapat ditukar bila menerapkannya dalam urutan mana pun memberi "
        "gambar yang sama, dan dua transformasi yang menyentuh koordinat berbeda selalu dapat ditukar "
        "karena masing-masing hanya mengubah koordinatnya sendiri. titik (1, 1) digeser kanan 2 lalu "
        "naik 3 memberi (3, 4); dinaikkan 3 lalu digeser kanan 2 juga memberi (3, 4); skala tegak 2 "
        "dan skala mendatar 2 pada titik (2, 4) memberi (1, 8) dalam urutan mana pun; bandingannya "
        "geser naik 3 dan skala tegak 2 memberi (0, 6) melawan (0, 3).",
        "Pertama ambil titik umum (1, 1) pada y = x², lalu terapkan geser kanan 2 kemudian naik 3 "
        "sehingga diperoleh (3, 4), kemudian balik urutannya yaitu naik 3 menjadi (1, 4) lalu kanan 2 "
        "menjadi (3, 4), selanjutnya bandingkan hasilnya dan catat keduanya sama, dan simpulkan bahwa "
        "pasangan yang menyentuh koordinat berbeda dapat ditukar sedangkan pasangan sekoordinat tidak",
        "Contoh: Contoh pertama menukar urutan geser kanan 2 dan naik 3 pada y = x² yang berlaku "
        "untuk x real dan memperoleh titik (3, 4) dari titik (1, 1) pada kedua urutan; contoh kedua "
        "menukar skala tegak 2 dan skala mendatar 2 pada titik (2, 4) yang berlaku untuk aturan "
        "kuadrat dan memperoleh (1, 8) pada kedua urutan. Latihan: jelaskan kekeliruan pada "
        "pernyataan bahwa y = 2(x − 1)² digeser dengan urutan yang bebas.",
        "Ketertukaran dibuktikan dengan menelusuri satu titik umum dan bukan dengan aljabar simbolik, "
        "dan pasangan yang melibatkan pencerminan dibahas hanya untuk pencerminan pada koordinat yang "
        "berbeda dari pasangannya. Kedua transformasi pada pasangan hanya mengubah satu koordinat "
        "tetap masing-masing, sedangkan pasangan yang salah satu anggotanya gabungan beberapa "
        "transformasi tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan pada "
        "bab sketsa gabungan dari rumus ke gambar.",
        "Sketsa gabungan dari rumus ke gambar yang didefinisikan pada Bab 19 buku ini menjadi tempat "
        "ketertukaran ini dipakai dengan sadar, sedangkan operasi aljabar pada dua fungsi yang "
        "menjadi dasar hitung pasangan sekoordinat diberikan di Buku 01 Bab 13",
        "Menyimpulkan semua pasangan transformasi dapat ditukar karena pasangan contohnya kebetulan "
        "menyentuh koordinat berbeda; menganggap pergeseran mendatar dan skala tegak pasti bertukar "
        "padahal keduanya diperiksa terhadap koordinat yang benar lebih dulu; memakai ketertukaran "
        "sebagai alasan meninggalkan urutan baku pada gabungan tiga transformasi",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "gabungan transformasi.",
    ),
)
