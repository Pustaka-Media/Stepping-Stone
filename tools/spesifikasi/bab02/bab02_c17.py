# -*- coding: utf-8 -*-
"""bab02_c17.py — Bab 17 Buku 02: Membaca grafik fungsi berosilasi."""

from _umum import bab, s

BAB = bab(
    "Membaca grafik fungsi berosilasi",
    "Grafik yang nilainya berulang naik turun dibaca dari puncak, lembah, dan jarak "
    "antar-puncaknya, dan bab ini membedakan osilasi yang amplitudonya tetap dari yang "
    "amplitudonya mengecil maupun yang semakin rapat mendekati sebuah titik, dan pembaca dilatih "
    "membaca kekerapan pengulangan dari sebuah gambar dan menyatakan dengan tegas kesimpulan apa "
    "saja yang tidak boleh ditarik dari gambar semacam itu, dan bab ini adalah rujukan utama buku "
    "lain untuk pembacaan grafik berosilasi, jadi batas kesimpulannya dinyatakan berulang kali "
    "dengan sengaja. Keberadaan limit pada fungsi berosilasi beserta teorema apit tuntas di Buku "
    "03 Bab 6; perilaku osilasi tanpa redaman tuntas di Buku 03 Bab 12.",
    s(
        "Puncak, lembah, dan jarak antar-puncak pada sebuah gelombang",
        "Melatih membaca puncak dan lembah sebuah grafik berosilasi beserta jarak antar-puncak, yaitu "
        "tiga bacaan dasar yang menentukan apakah gelombang itu teratur dan berapa panjang satu "
        "pengulangan penuhnya",
        [
            "Pembacaan ketinggian puncak dan lembah dari gambar",
            "Jarak mendatar dua puncak berurutan sebagai periode terbaca",
            "Lembah yang terletak di tengah antara dua puncak",
            "Jumlah pengulangan yang termuat dalam gambar",
        ],
        "Puncak adalah titik tertinggi gelombang pada satu pengulangan dan lembah adalah titik "
        "terendahnya pada pengulangan yang sama, sedangkan jarak antar-puncak adalah jarak mendatar "
        "dua puncak yang berurutan. y = sin x berpuncak 1 pada x = pi/2 dan berlembah −1 pada x = 3 "
        "pi/2; puncak berikutnya pada x = pi/2 + 2 pi; jarak antar-puncaknya 2 pi; nilai pada x = 0 "
        "adalah 0 dan naik menuju puncak pertama.",
        "Pertama tandai puncak pertama pada gambar y = sin x yaitu (pi/2, 1), lalu tandai puncak "
        "berikutnya dan ukur jaraknya sehingga jaraknya = 2 pi sebagai periode terbaca, kemudian baca "
        "lembah di antaranya yaitu (3 pi/2, −1) dan periksa letaknya di tengah kedua puncak, "
        "selanjutnya hitung banyaknya pengulangan pada gambar, dan simpulkan bahwa gelombang itu "
        "teratur dengan amplitudo 1",
        "Contoh: Contoh pertama membaca y = sin x yang berlaku untuk x real dan menyatakan puncak 1, "
        "lembah −1, serta jarak antar-puncak 2 pi; contoh kedua membaca gelombang bukan sinus yang "
        "berpuncak 5 dan berlembah 1 dengan jarak antar-puncak 4 yang berlaku untuk x real dan "
        "menyatakan garis tengahnya pada ketinggian 3. Latihan: sebutkan puncak, lembah, dan jarak "
        "antar-puncak y = sin x.",
        "Pembacaan dilakukan pada gelombang sinus dan satu gelombang bukan sinus yang bentuknya "
        "berulang, sedangkan gelombang yang amplitudonya berubah diserahkan kepada subbab berikutnya "
        "dan hanya disebut sebagai pengecualian. Gambar memuat sedikitnya dua puncak dan satu lembah "
        "dengan skala sumbu yang terbaca, sedangkan keberadaan limit sebuah fungsi yang berosilasi "
        "tidak dibahas di sini karena tuntas di: Buku 03 Bab 6 pada teorema apit.",
        "Periode sebagai akibat skala mendatar pada argumen gelombang dikerjakan di Bab 14 buku ini, "
        "sedangkan gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di Buku 01 Bab 15",
        "Membaca jarak antar-puncak dari sebuah puncak ke lembah berikutnya sehingga panjang yang "
        "terbaca hanya separuh pengulangan; menyatakan amplitudo dari ketinggian puncak tanpa "
        "memperhatikan lembahnya; menghitung pengulangan dari banyaknya puncak tanpa memeriksa apakah "
        "pengulangan terakhir utuh",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik fungsi berosilasi.",
    ),
    s(
        "Osilasi dengan amplitudo tetap dan osilasi yang amplitudonya mengecil",
        "Membedakan osilasi yang amplitudonya tetap dari osilasi yang amplitudonya mengecil, yaitu "
        "dengan membandingkan ketinggian puncak pada beberapa pengulangan dan menyatakan apakah "
        "gelombang itu terkurung dalam pita yang menyempit",
        [
            "Pembacaan tiga puncak berurutan beserta selisihnya",
            "Pita pengurung yang dibentuk dua garis datar untuk amplitudo tetap dan dua garis miring yang "
            "mendekat untuk amplitudo mengecil",
            "Gelombang yang amplitudonya membesar sebagai kasus ketiga",
        ],
        "Osilasi beramplitudo mengecil adalah gelombang yang puncak-puncaknya semakin rendah dan "
        "lembah-lembahnya semakin tinggi dari pengulangan ke pengulangan, sehingga seluruh gelombang "
        "terkurung dalam pita yang semakin sempit. tiga puncak berurutan terbaca 3, 2, dan 1 dengan "
        "selisih −1 tiap pengulangan; lembahnya −3, −2, dan −1; gelombang pembanding berpuncak tetap "
        "3 pada ketiga pengulangan; pada pengulangan kelima puncak yang mengecil terbaca mendekati 0.",
        "Pertama baca tiga puncak berurutan pada gambar yaitu 3, 2, dan 1, lalu hitung selisihnya "
        "yaitu 2 − 3 = −1 dan 1 − 2 = −1, kemudian baca lembahnya yaitu −3, −2, dan −1 yang juga naik "
        "1 tiap pengulangan, selanjutnya nyatakan bahwa pita pengurungnya menyempit 2 satuan tiap "
        "pengulangan, dan simpulkan bahwa gelombang itu beramplitudo mengecil dan bukan tetap",
        "Contoh: Contoh pertama membaca tiga puncak 3, 2, dan 1 pada sebuah gelombang yang berlaku "
        "untuk x real dan menyimpulkan amplitudonya mengecil 1 satuan tiap pengulangan; contoh kedua "
        "membaca tiga puncak yang semuanya 4 pada gelombang lain yang berlaku untuk x real dan "
        "menyimpulkan amplitudonya tetap dengan pita pengurung −4 sampai 4. Latihan: sebutkan "
        "amplitudo tiap puncak pada gelombang berpuncak 4, 3, 2 lalu simpulkan arah perubahannya.",
        "Perbandingan dilakukan pada tiga sampai empat pengulangan yang terlihat pada gambar, "
        "sedangkan aturan yang menghasilkan pengecilan itu tidak diturunkan dan hanya disebut dari "
        "bentuk pitanya. Gambar memuat sedikitnya tiga pengulangan penuh, sedangkan teorema apit yang "
        "membuktikan limit sebuah osilasi yang terkurung tidak dibahas di sini karena tuntas di: Buku "
        "03 Bab 6.",
        "Amplitudo sebagai skala tegak pada sebuah gelombang dikerjakan di Bab 14 buku ini, sedangkan "
        "teorema apit yang mengatasi osilasi yang terkurung diberikan di Buku 03 Bab 6",
        "Menyimpulkan amplitudo mengecil dari dua puncak saja padahal puncak kedua dapat terbaca "
        "rendah karena gambarnya terpotong; membandingkan puncak gelombang dengan lembah tetangganya "
        "sehingga selisihnya tampak berubah; menyatakan gelombang yang garis tengahnya naik sebagai "
        "gelombang yang amplitudonya membesar",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik fungsi berosilasi.",
    ),
    s(
        "Membaca kekerapan pengulangan dari sebuah gambar",
        "Melatih membaca kekerapan pengulangan sebuah grafik berosilasi dari banyaknya pengulangan "
        "yang termuat dalam satu satuan panjang, dan membedakannya dari periode yang merupakan "
        "kebalikan bacaan itu",
        [
            "Penghitungan banyaknya puncak pada satu selang yang panjangnya diketahui",
            "Pembagian banyaknya pengulangan dengan panjang selangnya",
            "Hubungan terbalik antara kekerapan dan jarak antar-puncak",
            "Gelombang yang semakin rapat karena jarak antar-puncaknya menyusut",
        ],
        "Kekerapan pengulangan adalah banyaknya pengulangan penuh dalam satu satuan panjang sumbu "
        "masukan, dan kekerapan itu besar bila jarak antar-puncaknya kecil serta kecil bila jarak itu "
        "besar. pada selang panjang 12 terbaca 6 puncak sehingga kekerapannya 6 dibagi 12 = 0,5 per "
        "satuan dan jarak antar-puncaknya 2; gelombang lain memuat 3 puncak pada selang yang sama "
        "sehingga kekerapannya 0,25 per satuan dengan jarak antar-puncak 4.",
        "Pertama hitung puncak yang termuat pada selang yang dipilih yaitu 6 puncak pada panjang 12, "
        "lalu bagi banyaknya itu dengan panjang selangnya sehingga 6 dibagi 12 = 0,5 pengulangan per "
        "satuan, kemudian periksa jarak antar-puncaknya yaitu 12 dibagi 6 = 2, selanjutnya bandingkan "
        "dengan gelombang berjarak antar-puncak 4 yang kekerapannya separuhnya, dan simpulkan bahwa "
        "kekerapan dan jarak antar-puncak berbanding terbalik",
        "Contoh: Contoh pertama menghitung kekerapan gelombang yang memuat 6 puncak pada selang 12 "
        "yang berlaku untuk x real dan memperoleh 0,5 per satuan; contoh kedua menghitung kekerapan "
        "gelombang yang memuat 2 puncak pada selang 12 yang berlaku untuk x real dan memperoleh jarak "
        "antar-puncak 6 dengan kekerapan sepertiga dari contoh pertama. Latihan: hitung kekerapan "
        "gelombang yang memuat 8 puncak pada selang 16.",
        "Kekerapan dibaca pada gelombang teratur dengan puncak yang terhitung dalam satu gambar, "
        "sedangkan gelombang yang jarak antar-puncaknya berubah dinyatakan kekerapan setempatnya dan "
        "bukan satu angka. Selang yang dipilih memuat pengulangan penuh dan gambar tidak terpotong di "
        "tengah sebuah pengulangan, sedangkan skala mendatar pada argumen gelombang sebagai penyebab "
        "kekerapannya tidak dibahas di sini karena tuntas di: Bab 14 buku ini pada transformasi "
        "grafik trigonometri.",
        "Periode sebagai akibat skala mendatar pada argumen sebuah gelombang dikerjakan di Bab 14 "
        "buku ini, sedangkan sifat periodik sebuah fungsi sebagai pengulangan nilai dengan jarak "
        "tetap diberikan di Buku 01 Bab 14",
        "Menyatakan kekerapan sama dengan jarak antar-puncak sehingga gelombang yang rapat dinyatakan "
        "jarang; menghitung puncak pada selang yang ujungnya memotong sebuah pengulangan sehingga "
        "banyaknya kelebihan satu; mencampurkan kekerapan dengan amplitudo karena keduanya dibaca "
        "dari gambar yang sama",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik fungsi berosilasi.",
    ),
    s(
        "Kesimpulan yang tidak boleh ditarik dari sebuah grafik berosilasi",
        "Menetapkan kesimpulan yang tidak boleh ditarik dari sebuah grafik berosilasi, yaitu adanya "
        "limit, nilai pada sebuah titik yang tidak digambar, dan keteraturan di luar selang gambar, "
        "karena gambar yang berosilasi menyembunyikan perilaku pada skala yang lebih kecil",
        [
            "Tiga larangan berupa menyimpulkan limit hanya dari gambar yang tampak tenang",
            "Menganggap nilai pada titik yang terlewat pasti mengikuti pola tetangganya",
            "Memperpanjang keteraturan melewati tepi gambar",
            "Beserta alasan tiap larangan dari satu contoh penolak",
        ],
        "Kesimpulan yang tidak boleh ditarik adalah pernyataan tentang perilaku fungsi yang tidak "
        "ditentukan oleh gambar yang tersedia, dan sebuah gambar berosilasi selalu tidak menentukan "
        "perilaku pada masukan yang lebih rapat daripada ketelitian gambarnya. pada gambar terbaca "
        "puncak 3, 2, 1 yang menurun; dua aturan yang sama pada tiga puncak itu memberi nilai berbeda "
        "yaitu 0,5 dan 0,70710678 pada masukan di antara dua titik yang digambar; gambar berhenti "
        "pada x = 6 sedangkan pertanyaannya menanyakan x = 10.",
        "Pertama tuliskan kesimpulan yang hendak ditarik misalnya gelombang pasti menuju ketinggian "
        "nol, lalu cari pada gambar bagian yang tidak menentukan kesimpulan itu yaitu perilaku "
        "sesudah x = 6 yang tidak digambar, kemudian tunjukkan satu kemungkinan lain yang sama-sama "
        "cocok dengan gambar yaitu puncak berhenti menurun pada 1, selanjutnya nyatakan kesimpulan "
        "semula sebagai dugaan dan bukan bacaan, dan simpulkan batas yang boleh dinyatakan dari "
        "gambar itu",
        "Contoh: Contoh pertama menolak kesimpulan bahwa gelombang berpuncak 3, 2, 1 pasti menuju nol "
        "yang berlaku untuk x real karena gambarnya hanya sampai pengulangan ketiga; contoh kedua "
        "menolak penentuan nilai pada masukan di antara dua titik yang digambar yang berlaku untuk x "
        "pada selang gambar karena dua aturan yang cocok pada titik itu memberi 0,5 dan 0,70710678. "
        "Latihan: sebutkan satu kesimpulan yang tidak boleh ditarik dari gelombang yang baru tampak "
        "tiga kali pengulangan.",
        "Larangan ditunjukkan dengan membandingkan dua gambar yang tampak sama pada selang yang "
        "digambar tetapi berbeda di luarnya, sedangkan syarat formal keberadaan limit diserahkan "
        "seluruhnya kepada buku limit. Gambar yang tersedia terbatas pada satu selang dan ketelitian "
        "tertentu, sedangkan keberadaan limit pada fungsi berosilasi beserta cara membuktikannya "
        "tidak dibahas di sini karena tuntas di: Buku 03 Bab 12 pada perilaku osilasi tanpa redaman.",
        "Kesimpulan yang tidak boleh ditarik dari sebuah tabel berhingga baris dikerjakan di Bab 4 "
        "buku ini dengan alasan yang sama, sedangkan perilaku tak hingga dan osilasi tanpa redaman "
        "digarap di Buku 03 Bab 12",
        "Menyimpulkan sebuah limit dari gambar yang tampak mengecil padahal pengecilan itu baru "
        "terbaca tiga kali; memperpanjang pola puncak melewati tepi gambar lalu menyatakan nilai jauh "
        "di luar gambar; menganggap gambar yang rapat pasti menerus sampai titik yang ditanyakan "
        "karena tidak tampak putus",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik fungsi berosilasi.",
    ),
    s(
        "Kasus batas: osilasi yang semakin rapat ketika mendekati sebuah titik",
        "Menghadirkan osilasi yang semakin rapat ketika mendekati sebuah titik, yaitu keadaan ketika "
        "jarak antar-puncak menyusut tanpa batas pada gambar sehingga tidak ada pengulangan terakhir "
        "yang dapat ditandai sebelum titik itu",
        [
            "Pembacaan jarak antar-puncak yang menyusut dari kiri ke kanan gambar",
            "Ketidakmungkinan menghitung banyaknya pengulangan pada selang yang memuat titik tujuannya",
            "Amplitudo yang tetap pada osilasi yang merapat",
            "Sikap membaca yang hanya menyatakan apa yang tampak",
        ],
        "Osilasi yang merapat adalah gelombang yang jarak antar-puncaknya semakin kecil ketika "
        "masukan mendekati satu titik tertentu, sehingga pada setiap lingkungan titik itu terdapat "
        "pengulangan yang lebih rapat daripada yang sebelumnya. jarak antar-puncak terbaca 0,4 lalu "
        "0,2 lalu 0,1 pada gambar yang mendekati x = 0; puncak tetap pada ketinggian 1 dan lembah "
        "pada −1; pada selang 0 sampai 0,5 gambar memuat lebih dari sepuluh puncak yang tidak "
        "semuanya terlukis.",
        "Pertama ukur tiga jarak antar-puncak berurutan pada gambar yaitu 0,4, 0,2, dan 0,1, lalu "
        "nyatakan polanya sebagai menyusut menjadi kira-kira separuh tiap langkah, kemudian periksa "
        "bahwa puncak dan lembahnya tetap 1 dan −1 sehingga amplitudonya tidak mengecil, selanjutnya "
        "nyatakan bahwa banyaknya pengulangan sebelum x = 0 tidak dapat dihitung dari gambar, dan "
        "simpulkan bahwa yang boleh dinyatakan hanyalah pola perapatan itu",
        "Contoh: Contoh pertama membaca jarak antar-puncak 0,4, 0,2, dan 0,1 yang berlaku untuk x "
        "positif mendekati nol dan menyatakan osilasinya merapat dengan amplitudo tetap 1; contoh "
        "kedua membaca gelombang yang jarak antar-puncaknya tetap 0,1 pada seluruh gambar yang "
        "berlaku untuk x real dan menolak menyebutnya merapat karena jaraknya tidak menyusut. "
        "Latihan: jelaskan mengapa osilasi yang makin rapat tidak dapat dibaca puncaknya dari gambar "
        "berskala kasar.",
        "Osilasi yang merapat dibaca secara kualitatif dari sebuah gambar yang diberikan, sedangkan "
        "aturan yang menghasilkannya dan limitnya tidak diturunkan sama sekali di buku ini. Gambar "
        "dianggap jujur pada selang yang dilukis dan titik tujuannya berada pada tepi atau di dalam "
        "selang itu, sedangkan pembuktian bahwa osilasi semacam itu tidak mempunyai limit tidak "
        "dibahas di sini karena tuntas di: Buku 03 Bab 12.",
        "Membaca kekerapan pengulangan dari sebuah gambar dikerjakan di Subbab C di bab ini, "
        "sedangkan bentuk penolakan limit bagi osilasi tanpa redaman digarap di Buku 03 Bab 12",
        "Menyatakan osilasi yang merapat pasti berhenti pada titik tujuannya karena gambarnya tampak "
        "berakhir di sana; menghitung banyaknya pengulangan pada selang yang memuat titik tujuan lalu "
        "menyatakan angka itu sebagai sifat fungsinya; mencampurkan perapatan jarak antar-puncak "
        "dengan pengecilan amplitudo karena keduanya membuat gambar tampak menumpuk",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik fungsi berosilasi.",
    ),
)
