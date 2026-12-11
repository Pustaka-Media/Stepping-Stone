# -*- coding: utf-8 -*-
"""bab01_c09.py — Bab 9 Buku 01: Lingkaran dan parabola dalam bentuk standar."""

from _umum import bab, s

BAB = bab(
    "Lingkaran dan parabola dalam bentuk standar",
    "Dua kurva kuadrat paling dasar diturunkan unsur-unsurnya, yaitu lingkaran dan parabola, "
    "dengan melengkapkan kuadrat sebagai jembatan dari bentuk umum ke bentuk standar dan "
    "diskriminan nol sebagai syarat singgung, dan pembaca dapat menentukan pusat dan jari-jari "
    "lingkaran, mengubah persamaan parabola ke bentuk standar, lalu menetapkan titik puncak, arah "
    "bukaan, parameter p, dan fokusnya, dan eksentrisitas umum dan rotasi sumbu untuk mereduksi "
    "suku xy tidak dikerjakan. Tanpa eksentrisitas umum dan tanpa rotasi sumbu untuk mereduksi "
    "suku xy; penurunan sifat fokus-direktriks dirujuk ke berkas Geometri Buku 07.",
    s(
        "Lingkaran bentuk standar dengan pusat dan jari-jari",
        "Pembaca dapat membaca pusat dan jari-jari lingkaran dari bentuk standarnya serta menuliskan "
        "persamaan lingkaran dari kedua unsur tersebut.",
        [
            "Bentuk (x − h)² + (y − k)² = r²",
            "Pusat (h, k) dan jari-jari r",
            "Lingkaran berpusat di titik asal",
            "Kedudukan titik pada lingkaran, di dalam, dan di luarnya",
        ],
        "Lingkaran adalah himpunan titik yang berjarak sama dari satu titik tetap yang disebut pusat. "
        "Jarak tetap itu disebut jari-jari dan selalu bernilai positif. (h, k) untuk pusat; r > 0 "
        "untuk jari-jari; (x − h)² + (y − k)² = r² sebagai bentuk standar lingkaran.",
        "Bandingkan persamaan dengan bentuk standar untuk membaca h, k, dan r; perhatikan tanda "
        "karena (x + 3)² berarti h = −3 dan bukan 3.",
        "Contoh: Lingkaran (x − 2)² + (y + 5)² = 16 berpusat di (2, −5) dengan r = 4, dan titik (2, "
        "−1) terletak tepat padanya karena 0² + 4² = 16. Latihan: sebutkan pusat dan jari-jari (x + "
        "1)² + (y − 4)² = 9.",
        "Pembacaan unsur langsung dari persamaan dan penulisan persamaan dari unsur yang diketahui, "
        "disertai tiga contoh yang dikerjakan dua arah. Ruas kanan harus positif; bila r² = 0 kurva "
        "menyusut menjadi satu titik dan bila r² < 0 himpunan titiknya kosong pada bilangan real.",
        "Bab 8 buku ini menyediakan rumus jarak yang menjadi asal bentuk standar ini, Bab 12 "
        "memakainya untuk memisahkan lingkaran menjadi dua cabang fungsi, dan cakram lingkaran "
        "sebagai unsur volume benda putar dibahas di Buku 13 Bab 2.",
        "Membaca pusat (−2, 5) dari persamaan (x − 2)² + (y + 5)² = 16; menyebut jari-jarinya 16; "
        "menganggap persamaan dengan ruas kanan nol tetap menggambarkan lingkaran.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "pertidaksamaan segitiga.",
    ),
    s(
        "Melengkapkan kuadrat untuk mengubah bentuk umum ke standar",
        "Pembaca dapat mengubah persamaan kuadrat bentuk umum menjadi bentuk standar lingkaran dengan "
        "melengkapkan kuadrat pada kedua peubah sekaligus.",
        [
            "Bentuk umum x² + y² + Dx + Ey + F = 0",
            "Pengelompokan suku x dan suku y",
            "Penambahan konstanta pelengkap pada kedua ruas",
            "Pembacaan pusat dan jari-jari dari hasilnya",
        ],
        "Melengkapkan kuadrat adalah teknik menambahkan konstanta agar trinomial menjadi kuadrat "
        "sempurna, mengikuti pola x² + Dx + (D/2)² = (x + D/2)². Konstanta pelengkap (D/2)² dan "
        "(E/2)²; kedua ruas wajib menerima penambahan yang sama agar persamaan tetap setara.",
        "Kelompokkan suku x dan y, tambahkan (D/2)² serta (E/2)² pada kedua ruas, tulis sebagai "
        "jumlah dua kuadrat, lalu baca pusat dan jari-jari dari nilai ruas kanan.",
        "Contoh: X² + y² − 6x + 4y − 12 = 0 menjadi (x − 3)² + (y + 2)² = 12 + 9 + 4 = 25 sehingga "
        "pusatnya (3, −2) dan jari-jarinya 5. Latihan: ubah x² + y² + 4x − 6y − 3 = 0 menjadi bentuk "
        "standar.",
        "Prosedur lima langkah pada dua contoh, termasuk kasus koefisien x² dan y² bukan satu yang "
        "menuntut pembagian seluruh persamaan lebih dulu. Koefisien x² dan y² harus sama dan tak nol; "
        "bila keduanya berbeda, kurva bukan lingkaran dan penanganannya menjadi materi Bab 10.",
        "Bab 6 buku ini menyediakan pola kuadrat sempurna yang dipakai di sini, Bab 10 buku ini "
        "menyelesaikan bentuk standar kurva kuadrat lain dengan cara yang sama, sedangkan pelengkapan "
        "kuadrat pada persamaan bola dipakai di Buku 15 Bab 2.",
        "Menambahkan konstanta pelengkap hanya pada satu ruas; memakai D² sebagai pengganti (D/2)²; "
        "lupa membagi seluruh persamaan ketika koefisien x² dan y² bukan satu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "pertidaksamaan segitiga.",
    ),
    s(
        "Syarat singgung lewat substitusi dan diskriminan nol",
        "Pembaca dapat menentukan syarat agar sebuah garis menyinggung lingkaran dengan mensubstitusi "
        "persamaan garis lalu menuntut diskriminan bernilai nol.",
        [
            "Substitusi y = mx + c ke persamaan lingkaran",
            "Pembentukan kuadrat dalam x",
            "Syarat D = 0 untuk satu titik potong",
            "Penentuan parameter yang diminta",
            "Pembeda singgung, memotong, dan tidak memotong",
        ],
        "Garis singgung lingkaran adalah garis yang memotong lingkaran tepat di satu titik. "
        "Diskriminan nol menjadi tanda aljabar bahwa kuadrat hasil substitusi berakar kembar. y = mx "
        "+ c untuk garis; D = b² − 4ac untuk diskriminan; syarat singgung D = 0, dua titik potong "
        "bila D > 0, dan tidak berpotongan bila D < 0.",
        "Substitusi garis ke lingkaran, kumpulkan suku menjadi kuadrat dalam x, hitung D sebagai "
        "fungsi parameter, lalu selesaikan D = 0 untuk memperoleh nilai parameter itu.",
        "Contoh: Garis y = x + c menyinggung x² + y² = 8 bila substitusi memberi 2x² + 2cx + c² − 8 = "
        "0 dengan D = 4c² − 8(c² − 8) = 64 − 4c² = 0 sehingga c = ±4. Latihan: tentukan syarat c agar "
        "y = x + c menyinggung x² + y² = 16.",
        "Prosedur penuh pada dua contoh, termasuk penentuan persamaan garis singgung yang "
        "kemiringannya sudah diketahui lebih dulu. Metode ini menangani garis yang tidak tegak; garis "
        "singgung tegak x = h ± r diperiksa secara terpisah karena kemiringannya tak terdefinisi.",
        "Bab 3 buku ini memakai diskriminan untuk membaca banyaknya akar, dan garis singgung kurva "
        "umum yang diperoleh lewat turunan dibahas di Buku 04 Bab 4.",
        "Menuntut D > 0 sebagai syarat garis singgung; menghitung diskriminan sebelum koefisien "
        "dikumpulkan; melupakan kemungkinan garis singgung tegak pada lingkaran.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "pertidaksamaan segitiga.",
    ),
    s(
        "Parabola bukaan vertikal dan horizontal",
        "Pembaca dapat mengenali parabola dari pangkat peubahnya, menuliskan bentuk standar untuk "
        "bukaan vertikal maupun horizontal, lalu menentukan puncak dan parameter p.",
        [
            "Bentuk (x − h)² = 4p(y − k) untuk bukaan vertikal",
            "Bentuk (y − k)² = 4p(x − h) untuk bukaan horizontal",
            "Puncak (h, k)",
            "Tanda p sebagai penentu arah bukaan",
            "Fokus dan direktriks sebagai pembacaan dari p",
        ],
        "Parabola adalah kurva kuadrat yang satu peubahnya berpangkat dua sedangkan peubah lainnya "
        "berpangkat satu. Parameter p adalah jarak bertanda dari puncak ke fokus. (x − h)² = 4p(y − "
        "k) dan (y − k)² = 4p(x − h); p > 0 membuka ke atas atau ke kanan, sedangkan p < 0 membuka ke "
        "bawah atau ke kiri.",
        "Kenali peubah berpangkat dua, susun menjadi kuadrat sempurna yang sama dengan suku linear, "
        "sesuaikan koefisiennya menjadi 4p kali peubah lain, lalu baca nilai p.",
        "Contoh: Persamaan y = x² − 4x + 3 ditulis ulang menjadi (x − 2)² = y + 1 sehingga puncaknya "
        "(2, −1) dan 4p = 1 memberi p = 1/4 dengan fokus di (2, −3/4). Latihan: tentukan puncak dan "
        "arah bukaan y = x² − 6x + 5.",
        "Kedua bentuk dibandingkan lewat contoh, termasuk penentuan fokus dan direktriks tanpa "
        "menurunkan definisi tempat kedudukan titik. Sumbu parabola dianggap sejajar sumbu koordinat; "
        "parabola dengan suku xy memerlukan rotasi sumbu yang dirujuk ke berkas Geometri Buku 07.",
        "Bab 12 buku ini menetapkan bahwa hanya parabola bukaan vertikal yang merupakan fungsi, dan "
        "parabola sebagai lintasan proyektil dimodelkan di Buku 40 Bab 4.",
        "Menulis 4p sebagai p sehingga letak fokus bergeser empat kali lipat; menganggap parabola "
        "horizontal sebagai fungsi y atas x; membaca puncak dari konstanta sebelum melengkapkan "
        "kuadrat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "pertidaksamaan segitiga.",
    ),
    s(
        "Kasus batas: keliru membaca koefisien saat melengkapkan kuadrat",
        "Pembaca dapat mendeteksi galat koefisien pada melengkapkan kuadrat, khususnya ketika "
        "koefisien peubah bukan satu, lalu memperbaikinya dengan pemeriksaan balik.",
        [
            "Galat pada 2x² + 8x yang langsung dilengkapi tanpa dikeluarkan koefisiennya",
            "Galat menambah konstanta pada satu ruas saja",
            "Pemeriksaan dengan mengembangkan kembali bentuk standar",
        ],
        "Koefisien pengali adalah angka di depan kuadrat peubah yang harus dijadikan satu sebelum "
        "melengkapkan kuadrat. Pemeriksaan balik adalah pengembangan bentuk standar ke bentuk umum "
        "untuk memastikan kesetaraan. 2x² + 8x = 2(x² + 4x) = 2((x + 2)² − 4) = 2(x + 2)² − 8, dengan "
        "konstanta −8 sebagai koreksi yang wajib dipindah ke ruas lain.",
        "Keluarkan koefisien pengali lebih dulu, lengkapi kuadrat di dalam kurung, kalikan kembali "
        "dengan koefisien itu, lalu pindahkan konstanta koreksi ke ruas berlawanan dengan tanda yang "
        "benar.",
        "Contoh: Pada 2x² + 8x + y² − 4y = 4 pengelompokan memberi 2(x + 2)² − 8 + (y − 2)² − 4 = 4 "
        "sehingga 2(x + 2)² + (y − 2)² = 16 yang ternyata elips, bukan lingkaran. Latihan: temukan "
        "kekeliruan pada x² + y² + 2x = 4 yang ditulis sebagai (x + 1)² + y² = 4.",
        "Dua contoh salah yang dikoreksi langkah demi langkah, ditutup prosedur periksa tiga langkah "
        "yang dapat dipakai pada kurva kuadrat mana pun. Prosedur ini sah untuk setiap koefisien tak "
        "nol; bila koefisien x² dan y² berbeda tanda, kurva bukan lingkaran sehingga Bab 10 yang "
        "menanganinya.",
        "Bab 4 buku ini melatih hukum pangkat yang dipakai pada pengkuadratan, Bab 10 memakai hasil "
        "pelengkapan yang sama untuk elips dan hiperbola, pemeriksaan bentuk kurva dari persamaannya "
        "dikerjakan di Buku 06 Bab 4, dan klasifikasi kurva kuadrat lewat invarian dirujuk ke berkas "
        "Geometri Buku 07.",
        "Melengkapi 2x² + 8x menjadi 2(x + 4)²; menambah konstanta pelengkap pada ruas kiri saja; "
        "menyimpulkan kurva sebagai lingkaran tanpa memeriksa koefisien kedua kuadratnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "pertidaksamaan segitiga.",
    ),
)
