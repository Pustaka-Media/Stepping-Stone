# -*- coding: utf-8 -*-
"""bab02_c12.py — Bab 12 Buku 02: Komposisi fungsi dan pengulangan komposisi pada grafik."""

from _umum import bab, s

BAB = bab(
    "Komposisi fungsi dan pengulangan komposisi pada grafik",
    "Komposisi diperlakukan sebagai penerapan dua aturan secara berurutan, dengan keluaran aturan "
    "pertama menjadi masukan aturan kedua, dan bab ini melatih pembacaannya dari grafik kedua "
    "penyusunnya, dan domain komposisi ditentukan dari dua syarat yang berlaku berurutan, bukan "
    "dari satu domain saja, dan pengulangan komposisi sebuah fungsi terhadap dirinya sendiri "
    "diikuti sebagai perjalanan nilai yang dapat menetap, menjauh, atau berosilasi, dan komposisi "
    "yang penyusunnya tidak satu-satu dihadirkan sebagai yang tidak dapat dibalik. Operasi "
    "aljabar komposisi beserta dekomposisinya tuntas di Buku 01 Bab 13; pengulangan komposisi "
    "sebagai bentuk berulang digarap di Buku 03 Bab 15.",
    s(
        "Komposisi sebagai penerapan dua aturan secara berurutan",
        "Menetapkan komposisi sebagai penerapan dua aturan secara berurutan, yaitu keluaran aturan "
        "pertama menjadi masukan aturan kedua, beserta cara membacanya dari grafik kedua penyusunnya "
        "sebagai satu lompatan dua tahap",
        [
            "Penulisan komposisi dengan lambang lingkaran kecil",
            "Urutan pembacaan dari aturan yang dikerjakan lebih dulu",
            "Penelusuran satu masukan melewati kedua grafik",
            "Perbedaan komposisi dari perkalian dua fungsi pada masukan yang sama",
        ],
        "Komposisi dua fungsi adalah fungsi baru yang diperoleh dengan menerapkan fungsi pertama pada "
        "masukan lalu menerapkan fungsi kedua pada hasilnya, sehingga urutan penerapannya adalah "
        "bagian dari definisinya. f(x) = x + 1 dan g(x) = x²; komposisi g sesudah f pada x = 2 adalah "
        "g(f(2)) = g(3) = 9; komposisi f sesudah g pada x = 2 adalah f(g(2)) = f(4) = 5; keduanya "
        "berbeda sebesar 4.",
        "Pertama hitung aturan pertama pada masukan yaitu f(2) = 2 + 1 = 3, lalu jadikan hasil itu "
        "masukan aturan kedua sehingga g(3) = 3² = 9, kemudian balik urutannya yaitu g(2) = 4 lalu "
        "f(4) = 5, selanjutnya bandingkan 9 dengan 5, dan simpulkan bahwa komposisi bergantung pada "
        "urutan kedua penyusunnya",
        "Contoh: Contoh pertama menghitung komposisi g sesudah f pada x = 2 yang berlaku untuk x real "
        "dan memperoleh 9 melalui nilai antara 3; contoh kedua menghitung komposisi yang sama pada x "
        "= −1 yang berlaku untuk x real dan memperoleh 0 melalui nilai antara 0, sekaligus "
        "menunjukkan komposisi dapat bernilai nol tanpa masukannya nol. Latihan: tentukan (f ∘ g)(2) "
        "bila f(x) = x² + 1 dan g(x) = 3x.",
        "Komposisi dibahas pada dua fungsi garis dan kuadrat dengan penelusuran titik, sedangkan "
        "dekomposisi sebuah fungsi menjadi dua penyusun diserahkan kepada buku prasyarat tanpa "
        "digarap ulang. Keluaran aturan pertama selalu termasuk domain aturan kedua pada contoh yang "
        "dibahas, sedangkan kegagalan syarat itu sebagai penentu domain komposisi tidak dibahas di "
        "sini karena tuntas di: Subbab B di bab ini.",
        "Operasi aljabar fungsi beserta dekomposisinya secara simbolik diberikan di Buku 01 Bab 13, "
        "sedangkan pengulangan komposisi sebuah fungsi terhadap dirinya sendiri dikerjakan di Subbab "
        "D di bab ini",
        "Membaca lambang komposisi dari kiri seperti membaca kalimat sehingga aturan yang dikerjakan "
        "lebih dulu tertukar; mengalikan kedua aturan pada masukan yang sama dan menyebut hasilnya "
        "komposisi; melupakan nilai antara sehingga kesalahan pada tahap pertama tidak dapat ditunjuk "
        "tempatnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 komposisi fungsi.",
    ),
    s(
        "Domain komposisi dari irisan domain dan range kedua penyusunnya",
        "Menentukan domain sebuah komposisi dari dua syarat sekaligus, yaitu masukan termasuk domain "
        "penyusun pertama dan keluaran penyusun pertama termasuk domain penyusun kedua, dan membaca "
        "kedua syarat itu dari kedua grafiknya",
        [
            "Syarat pertama berupa domain penyusun dalam",
            "Syarat kedua berupa range penyusun dalam yang harus masuk domain penyusun luar",
            "Titik yang gugur karena keluaran antaranya tidak diterima",
            "Penulisan domain hasil sebagai irisan dua syarat",
        ],
        "Domain komposisi adalah himpunan masukan yang lolos kedua syarat berurutan yaitu diterima "
        "penyusun pertama dan hasil antaranya diterima penyusun kedua, sehingga domain itu tidak "
        "pernah lebih besar dari domain penyusun pertama. f(x) = akar(x) berdomain x ≥ 0 dan g(x) = 1 "
        "dibagi x berdomain x ≠ 0; komposisi g sesudah f berdomain x > 0 karena f(0) = 0 tidak "
        "diterima g; nilai pada x = 4 adalah g(2) = 0,5 sedangkan x = 0 gugur.",
        "Pertama tuliskan syarat penyusun dalam yaitu x ≥ 0 untuk f(x) = akar(x), lalu hitung "
        "keluaran antaranya pada calon masukan yaitu f(0) = 0 dan f(4) = 2, kemudian periksa "
        "penerimaan penyusun luar yaitu g menolak 0 dan menerima 2 sehingga g(2) = 0,5, selanjutnya "
        "gabungkan kedua syarat menjadi x > 0, dan simpulkan bahwa domain komposisi adalah irisan dua "
        "syarat berurutan itu",
        "Contoh: Contoh pertama menentukan domain komposisi g sesudah f untuk f(x) = akar(x) dan g(x) "
        "= 1 dibagi x yang berlaku untuk x > 0 dan memeriksa nilai 0,5 pada x = 4; contoh kedua "
        "menentukan domain komposisi yang penyusun dalamnya y = x − 3 dan penyusun luarnya akar yang "
        "berlaku untuk x ≥ 3 sehingga masukan 2 gugur karena nilai antaranya negatif. Latihan: "
        "tentukan (f ∘ g)(x) dan (g ∘ f)(x) untuk f(x) = x + 1 dan g(x) = x², lalu bandingkan.",
        "Domain ditentukan pada pasangan yang satu penyusunnya berakar atau berpenyebut, sedangkan "
        "penyelesaian pertidaksamaan yang timbul dari syarat kedua dikerjakan dengan membaca grafik "
        "dan bukan dengan aljabar lengkap. Range penyusun dalam terbaca dari grafiknya tanpa "
        "dibuktikan, sedangkan domain alami sebuah aturan aljabar dari syarat akar dan penyebut tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 11.",
        "Domain hasil operasi sebagai irisan kedua domain penyusunnya yang didefinisikan pada Bab 16 "
        "buku ini untuk operasi titik demi titik, sedangkan pengertian domain dan range sebuah "
        "pemetaan diberikan di Buku 01 Bab 11",
        "Hanya memeriksa domain penyusun pertama dan menganggap seluruh keluarannya otomatis diterima "
        "penyusun kedua; menuliskan domain komposisi sebagai gabungan dua domain padahal syaratnya "
        "harus berlaku bersamaan; memasukkan masukan yang nilai antaranya nol ke dalam komposisi yang "
        "penyusun luarnya berpenyebut",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 komposisi fungsi.",
    ),
    s(
        "Membaca grafik komposisi dari grafik kedua penyusunnya",
        "Melatih membaca grafik sebuah komposisi dari grafik kedua penyusunnya tanpa menurunkan "
        "rumusnya, yaitu dengan menelusuri masukan ke ketinggian kurva pertama lalu menjadikan "
        "ketinggian itu masukan pada kurva kedua",
        [
            "Penelusuran dua tahap pada sepasang gambar",
            "Pemindahan nilai antara dari sumbu keluaran gambar pertama ke sumbu masukan gambar kedua",
            "Pembacaan beberapa titik komposisi",
            "Penandaan masukan yang gugur di tengah jalan",
        ],
        "Nilai antara adalah keluaran penyusun pertama yang menjadi masukan penyusun kedua, dan "
        "menelusuri komposisi pada sebuah gambar berarti mengikuti masukan melewati nilai antara itu "
        "sampai ketinggian akhirnya terbaca. grafik f melalui (2, 3) untuk f(x) = x + 1; grafik g "
        "melalui (3, 9) untuk g(x) = x²; titik komposisi yang terbaca adalah (2, 9); pada masukan −1 "
        "nilai antaranya 0 dan hasil akhirnya 0.",
        "Pertama baca ketinggian kurva pertama pada masukan yang dipilih yaitu f(2) = 3 dari grafik "
        "f, lalu pindahkan angka 3 itu ke sumbu masukan grafik kedua, kemudian baca ketinggian kurva "
        "kedua di sana yaitu g(3) = 9, selanjutnya catat pasangan hasilnya (2, 9) dan ulangi pada "
        "masukan −1 yang memberi ( −1, 0), dan simpulkan bahwa titik komposisi diperoleh tanpa rumus "
        "gabungan",
        "Contoh: Contoh pertama menelusuri masukan 2 melewati f(x) = x + 1 lalu g(x) = x² yang "
        "berlaku untuk x real dan memperoleh titik komposisi (2, 9); contoh kedua menelusuri masukan "
        "0 dan 1 yang berlaku untuk x real dan memperoleh titik (0, 1) serta (1, 4) sehingga tiga "
        "titik komposisi dapat disketsa. Latihan: uraikan h(x) = (2x + 1)³ menjadi fungsi dalam dan "
        "fungsi luar.",
        "Pembacaan dilakukan pada tiga sampai empat masukan pilihan dengan kurva penyusun berupa "
        "garis dan parabola, sedangkan sketsa lengkap kurva komposisi dibangun hanya dari titik-titik "
        "yang sudah ditelusuri itu. Kedua grafik penyusun digambar pada skala yang terbaca dan nilai "
        "antaranya jatuh di dalam gambar kedua, sedangkan operasi grafik titik demi titik untuk "
        "jumlah dan hasil kali digarap tersendiri pada bab operasi grafik dan tidak ada materi yang "
        "didelegasikan di subbab ini.",
        "Menjumlahkan dan mengalikan grafik secara titik demi titik yang didefinisikan pada Bab 16 "
        "buku ini sebagai operasi gambar yang berbeda dari komposisi, sedangkan pengertian domain dan "
        "range sebuah pemetaan yang menjadi dasar pembacaan ini diberikan di Buku 01 Bab 11",
        "Membaca ketinggian kedua kurva pada masukan yang sama lalu menjumlahkannya dan menyebutnya "
        "komposisi; memindahkan nilai antara ke sumbu keluaran gambar kedua sehingga titik yang "
        "terbaca tidak bermakna; tetap menggambar titik komposisi untuk masukan yang nilai antaranya "
        "berada di luar domain gambar kedua",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 komposisi fungsi.",
    ),
    s(
        "Pengulangan komposisi sebuah fungsi terhadap dirinya sendiri",
        "Mengikuti pengulangan komposisi sebuah fungsi terhadap dirinya sendiri sebagai sebuah "
        "perjalanan nilai yang berpindah dari satu penerapan ke penerapan berikutnya, dan membaca "
        "perjalanan itu sebagai pola yang menetap, menjauh, atau berosilasi",
        [
            "Penulisan pengulangan kedua dan ketiga dengan menerapkan aturan yang sama berantai",
            "Penelusuran nilai dari titik awal pilihan",
            "Pola nilai yang kembali ke nilai sebelumnya",
            "Pembacaan perjalanan itu dari grafik dengan bantuan garis keluaran sama dengan masukan",
        ],
        "Pengulangan komposisi adalah penerapan satu fungsi pada keluarannya sendiri secara berantai, "
        "dan perjalanan nilai adalah daftar keluaran yang dihasilkan mulai dari satu titik awal yang "
        "dipilih. aturan x² − 1 dari titik awal 0 memberi 0, lalu −1, lalu 0, lalu −1 yang berosilasi "
        "dua nilai; aturan x + 2 dari titik awal 1 memberi 1, 3, 5, 7 yang menjauh; aturan setengah x "
        "dari titik awal 8 memberi 8, 4, 2, 1 yang mendekati 0.",
        "Pertama terapkan aturan pada titik awal yaitu 0² − 1 = −1, lalu terapkan aturan yang sama "
        "pada hasil itu yaitu (−1)² − 1 = 0, kemudian lanjutkan dua langkah lagi sehingga diperoleh 0 "
        "dan −1 bergantian, selanjutnya catat polanya sebagai osilasi dua nilai, dan simpulkan bahwa "
        "pengulangan dapat berputar tanpa pernah menetap pada satu nilai",
        "Contoh: Contoh pertama menelusuri aturan x² − 1 dari titik awal 0 yang berlaku untuk x real "
        "dan memperoleh perjalanan 0, −1, 0, −1; contoh kedua menelusuri aturan setengah x ditambah 1 "
        "dari titik awal 0 yang berlaku untuk x real dan memperoleh 0, 1, 1,5, 1,75 yang mendekati 2 "
        "tanpa pernah mencapainya dalam empat langkah. Latihan: tentukan domain (f ∘ g)(x) bila f(u) "
        "= √u dan g(x) = 9 − x².",
        "Pengulangan ditelusuri empat sampai lima langkah dari titik awal bulat, sedangkan pembuktian "
        "kekonvergenan sebuah perjalanan berulang diserahkan seluruhnya kepada buku barisan. Titik "
        "awal yang dipilih termasuk domain aturan dan seluruh nilai antaranya tetap termasuk domain "
        "itu, sedangkan kriteria kemonotonan dan kekonvergenan sebuah barisan berulang tidak dibahas "
        "di sini karena tuntas di: Buku 03 Bab 15 pada bentuk berulang dan nilainya.",
        "Sintesis memilih transformasi dan menilai sebuah sketsa yang didefinisikan pada Bab 22 buku "
        "ini menjadi tempat perjalanan berulang dinilai sebagai satu gambar utuh, sedangkan bentuk "
        "berulang dan cara menemukan nilainya dari grafik digarap di Buku 03 Bab 15",
        "Menganggap pengulangan kedua berarti aturan dikalikan dua atau dipangkatkan sebagai bilangan "
        "biasa; menghentikan penelusuran sesudah satu langkah lalu menyimpulkan pola seluruh "
        "perjalanannya; menyatakan perjalanan yang dua langkah pertamanya naik pasti menjauh "
        "selamanya tanpa memeriksa langkah berikutnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 komposisi fungsi.",
    ),
    s(
        "Kasus batas: komposisi yang tidak dapat dibalik karena penyusunnya tidak satu-satu",
        "Menguji komposisi yang tidak dapat dibalik karena salah satu penyusunnya tidak satu-satu, "
        "yaitu keadaan ketika dua masukan berbeda memberi keluaran yang sama sehingga arah baliknya "
        "tidak menentukan satu masukan asal",
        [
            "Syarat satu-satu sebagai syarat adanya aturan balik yang berupa fungsi",
            "Contoh parabola yang melipat dua masukan menjadi satu keluaran",
            "Akibatnya pada komposisi yang memuat penyusun itu",
            "Pembatasan domain sebagai jalan keluar yang menunda pembahasan invers",
        ],
        "Fungsi satu-satu adalah fungsi yang tidak pernah memberi keluaran yang sama untuk dua "
        "masukan yang berbeda, dan komposisi yang memuat penyusun tidak satu-satu tidak mempunyai "
        "aturan balik yang berupa fungsi pada domain penuhnya. g(x) = x² memberi g(−2) = 4 dan g(2) = "
        "4 dari dua masukan berbeda; komposisi g sesudah f dengan f(x) = x + 1 memberi nilai 9 pada "
        "masukan 2 dan juga pada masukan −4 karena f(−4) = −3 lalu (−3)² = 9.",
        "Pertama cari dua masukan yang dilipat penyusun tidak satu-satu yaitu −2 dan 2 yang sama-sama "
        "memberi 4 pada x², lalu susun komposisinya dan hitung pada masukan 2 sehingga f(2) = 3 dan "
        "g(3) = 9, kemudian cari masukan kedua yang memberi hasil sama yaitu −4 dengan f(−4) = −3 dan "
        "g(−3) = 9, selanjutnya nyatakan bahwa arah baliknya mempunyai dua calon masukan, dan "
        "simpulkan bahwa komposisi itu tidak dapat dibalik pada domain penuh",
        "Contoh: Contoh pertama menunjukkan komposisi g sesudah f dengan f(x) = x + 1 dan g(x) = x² "
        "yang berlaku untuk x real memberi 9 pada masukan 2 dan pada masukan −4; contoh kedua "
        "menunjukkan aturan |x| sesudah dikuadratkan yang berlaku untuk x real memberi 4 pada masukan "
        "−2 dan 2 sehingga arah baliknya tidak tunggal. Latihan: hitung (f ∘ g)(1) dan (g ∘ f)(1) "
        "untuk f(x) = 2x dan g(x) = x − 3.",
        "Ketidakmampuan membalik ditunjukkan dengan dua masukan dan bukan dengan teori fungsi invers, "
        "sedangkan syarat keabsahan pemisahan cabang sebuah akar dinyatakan sebagai milik buku "
        "prasyarat. Penyusun yang dibahas tidak satu-satu pada seluruh bilangan real, sedangkan "
        "pembatasan domain agar sebuah parabola dapat dibalik beserta cabang akarnya tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 19 pada restriksi domain fungsi invers.",
        "Komposisi sebagai penerapan dua aturan secara berurutan dikerjakan di Subbab A di bab ini, "
        "sedangkan relasi yang gagal menjadi fungsi beserta uji garis tegaknya diberikan di Buku 01 "
        "Bab 12",
        "Menganggap setiap komposisi dapat dibalik dengan menukar urutan dan membalik tiap penyusun "
        "tanpa memeriksa sifat satu-satunya; menyatakan parabola dapat dibalik pada seluruh bilangan "
        "real karena rumusnya dapat ditulis terbalik secara simbolik; mengira dua masukan yang "
        "memberi keluaran sama adalah kesalahan hitung dan bukan sifat penyusunnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 komposisi fungsi.",
    ),
)
