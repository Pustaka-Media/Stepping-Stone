# -*- coding: utf-8 -*-
"""bab02_c18.py — Bab 18 Buku 02: Menandai lubang dan loncatan pada sebuah grafik."""

from _umum import bab, s

BAB = bab(
    "Menandai lubang dan loncatan pada sebuah grafik",
    "Dua cacat gambar yang wajib ditandai dengan benar dibakukan di sini, yaitu titik yang "
    "dikecualikan dengan lingkaran terbuka dan loncatan sebagai dua ujung kurva yang terpisah ke "
    "arah tegak, dan pembaca dilatih membedakan lingkaran penuh dari lingkaran terbuka pada satu "
    "masukan yang sama dan membaca cacat pada sketsa yang dibuat orang lain, dan sebuah grafik "
    "yang memuat lubang dan loncatan sekaligus pada dua masukan berbeda dihadirkan sebagai kasus "
    "batas yang menuntut dua lambang yang tidak tertukar. Titik lubang terhapuskan pada fungsi "
    "rasional tuntas di Buku 01 Bab 21; penggolongan jenis diskontinuitas digarap di Buku 03 Bab "
    "9 dan Buku 03 Bab 10.",
    s(
        "Lingkaran terbuka sebagai tanda sebuah titik yang dikecualikan",
        "Menetapkan lingkaran terbuka sebagai tanda sebuah titik yang dikecualikan dari grafik, yaitu "
        "masukan yang nilai fungsinya tidak ada meskipun kurva mendekati satu ketinggian tertentu "
        "pada masukan itu",
        [
            "Pembacaan lingkaran terbuka pada ujung sebuah ruas dan di tengah sebuah kurva",
            "Perbedaan titik yang dikecualikan dari titik yang tidak terjangkau karena gambar terpotong",
            "Penulisan pengecualian itu dalam domain terbaca",
        ],
        "Lingkaran terbuka adalah lingkaran kecil kosong yang digambar pada tempat sebuah titik "
        "seharusnya berada, dan lingkaran itu menyatakan bahwa titik tersebut bukan anggota grafik "
        "meskipun kurva melewati tempatnya. (x² − 1) dibagi (x − 1) sama dengan x + 1 untuk x ≠ 1; "
        "pada x = 1 ketinggian yang didekati adalah 2 dan digambar lingkaran terbuka pada (1, 2); "
        "nilai pada x = 0 adalah 1 dan pada x = 2 adalah 3 yang keduanya titik penuh.",
        "Pertama sederhanakan aturannya yaitu (x² − 1) dibagi (x − 1) = x + 1 dengan syarat x ≠ 1, "
        "lalu hitung ketinggian garis itu pada masukan yang dikecualikan yaitu 1 + 1 = 2, kemudian "
        "gambar garis lengkap lalu kosongkan titik (1, 2) sebagai lingkaran terbuka, selanjutnya "
        "nyatakan domain terbacanya yaitu seluruh real kecuali 1, dan simpulkan bahwa kurva utuh "
        "kecuali satu titiknya",
        "Contoh: Contoh pertama menandai lubang (x² − 1) dibagi (x − 1) pada (1, 2) yang berlaku "
        "untuk x ≠ 1 dengan lingkaran terbuka; contoh kedua menandai ujung terbuka sebuah aturan "
        "sepotong pada (2, 5) yang berlaku untuk x < 2 sedangkan nilai pada x = 2 berasal dari bagian "
        "berikutnya. Latihan: tandai lubang grafik f(x) = (x² − 9)/(x − 3) beserta koordinatnya.",
        "Tanda dibaca pada kurva yang berasal dari fungsi rasional dan dari aturan sepotong, "
        "sedangkan penyebab aljabar titik itu hilang dibaca dari penyebut dan bukan dibuktikan di "
        "subbab ini. Titik yang dikecualikan berasal dari penyederhanaan yang syaratnya tercatat, "
        "sedangkan titik lubang terhapuskan pada fungsi rasional beserta faktor sekutunya tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 21.",
        "Ujung yang diikutkan dan ujung yang ditinggalkan pada tiap bagian sebuah fungsi sepotong "
        "dikerjakan di Bab 5 buku ini, sedangkan fungsi rasional dan titik lubang terhapuskan yang "
        "menjadi sumber contoh diberikan di Buku 01 Bab 21",
        "Menggambar titik yang dikecualikan sebagai titik penuh karena garisnya tampak menerus "
        "melewati tempat itu; menandai setiap ujung gambar yang terpotong sebagai lingkaran terbuka "
        "padahal gambar hanya berhenti; menyatakan nilai fungsi pada titik berlubang sama dengan "
        "ketinggian lingkaran terbukanya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "lubang dan loncatan.",
    ),
    s(
        "Lingkaran penuh dan lingkaran terbuka yang bertemu pada satu masukan",
        "Membedakan lingkaran penuh dan lingkaran terbuka yang bertemu pada satu masukan yang sama, "
        "yaitu keadaan ketika sebuah kurva mendekati satu ketinggian tetapi nilai fungsinya adalah "
        "ketinggian lain pada masukan itu",
        [
            "Pembacaan pasangan tanda pada satu garis tegak",
            "Penentuan nilai fungsi dari lingkaran penuhnya",
            "Ketinggian pendekatan dari lingkaran terbukanya",
            "Akibatnya bagi gambar yang dibaca tergesa-gesa sebagai kurva menerus",
        ],
        "Pasangan lingkaran penuh dan terbuka pada satu masukan adalah tanda bahwa nilai fungsi dan "
        "ketinggian yang didekati kurva berbeda, dan hanya lingkaran penuh yang menyatakan nilai "
        "fungsi pada masukan itu. pada x = 2 lingkaran terbuka pada ketinggian 5 dan lingkaran penuh "
        "pada ketinggian 3 sehingga nilai fungsinya 3; bagian kiri memberi 5 sebagai nilai yang "
        "didekati dari 2x + 1 pada x = 2; bagian kanan memberi 3 dari aturan datar.",
        "Pertama tarik garis tegak pada masukan yang ditanyakan yaitu x = 2, lalu catat kedua tanda "
        "yang dilewatinya yaitu lingkaran terbuka pada 5 dan lingkaran penuh pada 3, kemudian "
        "nyatakan nilai fungsinya dari lingkaran penuh yaitu 3, selanjutnya sebutkan ketinggian "
        "pendekatan dari sisi kiri yaitu 5, dan simpulkan bahwa kedua angka itu menjawab dua "
        "pertanyaan yang berbeda",
        "Contoh: Contoh pertama membaca nilai fungsi pada x = 2 sebagai 3 yang berlaku untuk aturan "
        "sepotong dengan lingkaran terbuka pada 5; contoh kedua membaca titik yang dipindahkan pada "
        "kurva garis yang nilainya diubah menjadi 7 pada satu masukan yang berlaku untuk masukan itu "
        "saja sedangkan lingkaran terbuka tetap pada ketinggian garisnya yaitu 4. Latihan: tentukan "
        "nilai fungsi di x = 2 pada aturan yang bernilai 5 untuk x ≠ 2 dan 3 untuk x = 2.",
        "Pasangan tanda dibahas pada aturan sepotong dengan dua bagian dan pada satu titik yang "
        "nilainya dipindahkan, sedangkan pasangan yang berasal dari loncatan dengan dua ruas panjang "
        "dibahas pada subbab berikutnya. Gambar memuat kedua tanda pada masukan yang sama dengan "
        "skala yang terbaca, sedangkan pengujian kekontinuan satu titik dari nilai dan pendekatannya "
        "tidak dibahas di sini karena tuntas di: Buku 03 Bab 9.",
        "Ujung yang diikutkan dan ditinggalkan pada sebuah aturan sepotong dikerjakan di Bab 5 buku "
        "ini, sedangkan pengujian kekontinuan satu titik dari nilai dan ketinggian pendekatannya "
        "digarap di Buku 03 Bab 9",
        "Membaca nilai fungsi dari lingkaran terbuka karena letaknya segaris dengan ruas yang lebih "
        "panjang; menyatakan fungsi mempunyai dua nilai pada satu masukan karena kedua tanda terlihat "
        "bersamaan; menghapus salah satu tanda saat menyalin gambar sehingga nilai dan pendekatan "
        "tertukar",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "lubang dan loncatan.",
    ),
    s(
        "Loncatan sebagai dua ujung kurva yang terpisah ke arah tegak",
        "Menetapkan loncatan sebagai dua ujung kurva yang terpisah ke arah tegak pada satu masukan, "
        "yaitu cacat gambar yang terjadi bila ketinggian pendekatan dari kiri dan dari kanan berbeda "
        "dan kurva berganti ruas pada ketinggian yang lain",
        [
            "Pembacaan dua ujung yang tidak bertemu pada satu garis tegak",
            "Jarak tegak di antara keduanya sebagai besar loncatan",
            "Ketiadaan ruas penghubung di antara keduanya",
            "Loncatan pada fungsi lantai sebagai contoh yang berulang",
        ],
        "Loncatan adalah terpisahnya dua ujung kurva pada satu masukan dengan ketinggian yang "
        "berbeda, dan besar loncatan adalah jarak tegak antara kedua ujung itu yang tidak pernah "
        "menjadi bagian kurva. pada x = 2 ujung kiri pada ketinggian 3 dan ujung kanan pada "
        "ketinggian 5 sehingga besar loncatannya 5 − 3 = 2; pada fungsi lantai setiap bilangan bulat "
        "memuat loncatan sebesar 1; ujung kiri anak tangga pada x = 1 adalah (1, 0) terbuka dan ujung "
        "kanannya (1, 1) penuh.",
        "Pertama tarik garis tegak pada masukan yang dicurigai yaitu x = 2, lalu baca ujung ruas kiri "
        "yaitu 3 dan ujung ruas kanan yaitu 5, kemudian hitung besar loncatannya yaitu 5 − 3 = 2, "
        "selanjutnya periksa bahwa tidak ada titik kurva pada ketinggian di antara 3 dan 5 untuk "
        "masukan itu, dan simpulkan bahwa gambar itu meloncat dan bukan sekadar curam",
        "Contoh: Contoh pertama mengukur loncatan aturan sepotong pada x = 2 dari ketinggian 3 ke 5 "
        "yang berlaku untuk x real dan memperoleh besar loncatan 2; contoh kedua mengukur loncatan "
        "fungsi lantai pada x = 1, 2, dan 3 yang berlaku untuk x real dan memperoleh besar 1 pada "
        "ketiga tempat itu. Latihan: ukur besar loncatan fungsi yang bernilai −1 untuk x < 2 dan 4 "
        "untuk x ≥ 2.",
        "Loncatan dibaca pada aturan sepotong dua bagian dan pada anak tangga, sedangkan loncatan "
        "yang terjadi di dalam satu aturan tanpa titik ganti dinyatakan terbaca dari gambarnya saja. "
        "Kedua ujung yang dibandingkan berada pada masukan yang sama persis, sedangkan penggolongan "
        "loncatan sebagai satu jenis diskontinuitas tidak dibahas di sini karena tuntas di: Buku 03 "
        "Bab 10.",
        "Fungsi lantai sebagai aturan sepotong dengan tak hingga bagian dikerjakan di Bab 5 buku ini, "
        "sedangkan klasifikasi diskontinuitas loncat beserta syaratnya digarap di Buku 03 Bab 10",
        "Menggambar ruas tegak penghubung dua ujung loncatan sehingga satu masukan tampak mempunyai "
        "banyak nilai; menyatakan ruas yang sangat curam sebagai loncatan padahal kedua ujungnya "
        "bertemu pada satu titik; mengukur besar loncatan dari dua masukan yang berbeda sehingga "
        "selisihnya tercampur kemiringan ruasnya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "lubang dan loncatan.",
    ),
    s(
        "Membaca cacat sebuah gambar dari sketsa yang dibuat orang lain",
        "Melatih membaca cacat sebuah gambar dari sketsa yang dibuat orang lain, yaitu menemukan "
        "lubang dan loncatan yang ditandai maupun yang lupa ditandai pada sketsa itu sebelum sketsa "
        "tersebut dipakai lebih lanjut",
        [
            "Pemeriksaan tiap titik ganti dan tiap tempat penyebut bernilai nol pada sketsa orang lain",
            "Daftar cacat yang ditemukan beserta tandanya",
            "Cacat yang seharusnya ada tetapi tidak digambar",
            "Keputusan menerima atau mengembalikan sketsa",
        ],
        "Membaca cacat sebuah gambar berarti menentukan pada masukan mana kurva kehilangan titik atau "
        "meloncat, dan sebuah cacat disebut tertandai bila sketsa memuat lingkaran terbuka, lingkaran "
        "penuh, atau dua ujung terpisah pada masukan itu. sketsa yang diperiksa memuat lingkaran "
        "terbuka pada (1, 2) dan dua ujung pada x = 2 yaitu 3 dan 5; cacat yang lupa ditandai "
        "terletak pada x = 3 karena penyebutnya nol di sana; daftar cacat terbaca berisi tiga masukan "
        "yaitu 1, 2, dan 3.",
        "Pertama daftar tempat yang wajib diperiksa yaitu tiap titik ganti aturan dan tiap masukan "
        "yang membuat penyebut nol misalnya x = 1, 2, dan 3, lalu periksa tanda pada tiap tempat itu "
        "satu demi satu, kemudian catat cacat yang tertandai yaitu lubang pada (1, 2) dan loncatan "
        "sebesar 2 pada x = 2, selanjutnya catat cacat yang tidak tertandai pada x = 3, dan simpulkan "
        "bahwa sketsa belum dapat diterima sebelum tanda ketiga ditambahkan",
        "Contoh: Contoh pertama memeriksa sketsa aturan sepotong yang berlaku untuk x real dan "
        "menemukan loncatan pada x = 2 yang tertandai tetapi lubang pada x = 1 yang tidak; contoh "
        "kedua memeriksa sketsa fungsi lantai pada selang 0 sampai 3 yang berlaku untuk x real dan "
        "menemukan loncatan pada x = 3 yang digambar sebagai ruas tegak penghubung. Latihan: periksa "
        "sketsa yang menandai loncatan tetapi tidak menandai lubang, lalu sebut cacatnya.",
        "Sketsa yang diperiksa memuat satu sampai dua cacat dari jenis yang sudah dibakukan, "
        "sedangkan sketsa yang fungsi dasarnya sendiri salah dinyatakan gugur sebelum cacatnya "
        "diperiksa. Aturan yang digambar orang lain tersedia untuk dibandingkan dengan sketsanya, "
        "sedangkan menilai benar atau salahnya sebuah sketsa secara keseluruhan tidak dibahas di sini "
        "karena tuntas di: Bab 22 buku ini yang didefinisikan pada bab sintesis memilih transformasi "
        "dan menilai sketsa.",
        "Sembilan sketsa keliru dan titik kegagalan masing-masing yang didefinisikan pada Bab 22 buku "
        "ini menjadi lanjutan pemeriksaan sketsa ini, sedangkan titik lubang terhapuskan pada fungsi "
        "rasional yang menjadi sumber salah satu cacat diberikan di Buku 01 Bab 21",
        "Hanya memeriksa cacat yang sudah ditandai sehingga cacat yang lupa digambar lolos dari "
        "pemeriksaan; menyatakan sketsa salah seluruhnya karena satu tanda hilang padahal bentuk dan "
        "cacat lainnya benar; memeriksa titik ganti tanpa memeriksa tempat penyebut bernilai nol yang "
        "tidak tampak pada gambar",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "lubang dan loncatan.",
    ),
    s(
        "Kasus batas: grafik dengan lubang dan loncatan sekaligus pada satu fungsi",
        "Menghadirkan grafik yang memuat lubang dan loncatan sekaligus pada satu fungsi, yaitu "
        "keadaan ketika satu gambar mempunyai dua jenis cacat pada dua masukan berbeda dan keduanya "
        "wajib ditandai dengan lambang yang tidak tertukar",
        [
            "Satu fungsi dengan lubang pada satu masukan dan loncatan pada masukan lain",
            "Urutan pemeriksaan kedua tempat itu",
            "Nilai fungsi yang ada pada loncatan tetapi tidak pada lubang",
            "Domain terbaca yang kehilangan tepat satu titik",
        ],
        "Grafik bercacat ganda adalah grafik yang memuat lebih dari satu cacat pada masukan yang "
        "berbeda, dan tiap cacat pada grafik itu ditandai menurut jenisnya sendiri tanpa meminjam "
        "lambang cacat yang lain. lubang pada (1, 2) dari aturan (x² − 1) dibagi (x − 1); loncatan "
        "pada x = 3 dari ketinggian 4 ke ketinggian 6 dengan besar 2; nilai fungsi pada x = 3 adalah "
        "6 dari ruas kanan; domain terbaca seluruh real kecuali 1.",
        "Pertama periksa masukan tempat penyebut nol yaitu x = 1 dan tandai lubang pada ketinggian 1 "
        "+ 1 = 2, lalu periksa titik ganti aturan yaitu x = 3 dan baca kedua ujungnya yaitu 4 dan 6, "
        "kemudian hitung besar loncatannya yaitu 6 − 4 = 2 dan nyatakan nilai fungsinya 6 dari "
        "lingkaran penuh, selanjutnya tuliskan domain terbaca yaitu seluruh real kecuali 1, dan "
        "simpulkan bahwa kedua cacat itu berdiri sendiri-sendiri",
        "Contoh: Contoh pertama menandai lubang pada (1, 2) dan loncatan sebesar 2 pada x = 3 yang "
        "berlaku untuk x ≠ 1 pada satu fungsi gabungan; contoh kedua menandai loncatan pada x = 0 "
        "dari ketinggian −1 ke 1 dan lubang pada (2, 3) yang berlaku untuk x ≠ 2 pada fungsi lain "
        "lalu menyatakan nilai pada x = 0 adalah 1. Latihan: sebutkan cacat yang tampak pada fungsi "
        "yang berlubang di x = 1 dan meloncat di x = 3.",
        "Gabungan dua cacat dibahas pada fungsi yang ruasnya berasal dari penyederhanaan rasional dan "
        "aturan sepotong, sedangkan gabungan yang memuat titik sudut tajam disebut hanya sebagai "
        "cacat bentuk yang berbeda jenis. Kedua cacat terjadi pada masukan yang berbeda, sedangkan "
        "titik sudut tajam sebagai cacat bentuk yang bukan cacat keberadaan titik tidak dibahas di "
        "sini karena tuntas di: Bab 13 buku ini pada pencerminan dan nilai mutlak.",
        "Lingkaran terbuka sebagai tanda titik yang dikecualikan dikerjakan di Subbab A di bab ini, "
        "sedangkan penggolongan kedua cacat ini sebagai jenis diskontinuitas yang berbeda digarap di "
        "Buku 03 Bab 10",
        "Menandai loncatan dengan satu lingkaran terbuka saja sehingga nilai fungsi pada titik "
        "gantinya hilang dari gambar; menganggap ditemukannya satu cacat berarti pemeriksaan selesai "
        "sehingga cacat kedua tidak dicari; menuliskan domain yang mengecualikan masukan tempat "
        "loncatan padahal nilai fungsi pada masukan itu ada",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 "
        "lubang dan loncatan.",
    ),
)
