# -*- coding: utf-8 -*-
"""bab15_c01.py — Bab 1 Buku 15: Ruang Koordinat Tiga Dimensi dan Titik dalam Ruang."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Ruang Koordinat Tiga Dimensi dan Titik dalam Ruang",
    "Bab ini membangun pembacaan oktan, kuadran, dan koordinat titik di R³ sebagai dasar seluruh geometri ruang. "
    "Tiap titik ditulis sebagai tiga bilangan berurutan, dan kedudukan titik itu dibaca dari tiga bidang koordinat "
    "yang saling tegak lurus.",
    "Tanpa perkalian silang, vektor satuan, dan persamaan bidang umum; ketiganya dibangun pada Bab 13 dan Buku 22.",
    s(
        "Tiga sumbu koordinat dan delapan oktan",
        "Pembaca mampu menyebutkan oktan tempat sebuah titik berada, lalu menjelaskan alasan penentunya dari tanda "
        "ketiga koordinat.",
        [
            "Penyusunan tiga sumbu x, y, dan z yang saling tegak lurus di titik asal",
            "Delapan oktan sebagai delapan kombinasi tanda koordinat",
            "Contoh titik (2, −3, 4) yang berada di oktan IV",
        ],
        "Ruang koordinat tiga dimensi dibentuk tiga sumbu bilangan yang saling tegak lurus dan berpotongan di titik "
        "asal. Kedelapan oktan adalah delapan daerah yang dibatasi tiga bidang koordinat, dan tanda ketiga "
        "koordinat menentukan oktannya.",
        "Pertama baca tanda koordinat x, lalu tanda y, kemudian tanda z, dan cocokkan urutannya dengan daftar "
        "delapan oktan, misalnya (2, −3, 4) bertanda +, −, + sehingga berada di oktan IV.",
        "Contoh: titik (2, −3, 4) berada di oktan IV karena tanda koordinatnya +, −, +, sedangkan (−1, −2, −3) "
        "berada di oktan VII. Latihan: tentukan oktan titik (3, 1, −2) dan (−2, 5, −1).",
        "Pembahasan membatasi diri pada ruang tiga dimensi berkoordinat real; ruang berdimensi lebih tinggi hanya "
        "disebut sebagai perluasan dan tidak digambar di sini.",
        "Subbab ini memakai garis bilangan Buku 01 Bab 1 dan menjadi dasar seluruh bab berikutnya.",
        "Menukar urutan koordinat sehingga titik ditempatkan pada kedudukan yang salah, misalnya membaca (2, −3, 4) "
        "sebagai y = 2 dan x = −3.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 ruang koordinat "
        "tiga dimensi.",
    ),
    s(
        "Menempatkan titik dari tiga koordinat",
        "Pembaca mampu menempatkan sebuah titik di ruang dengan berjalan menurut urutan x, y, lalu z, lalu "
        "memeriksa letaknya dari gambar.",
        [
            "Urutan berjalan: sejauh x ke arah sumbu x, lalu y sejajar sumbu y, lalu z sejajar sumbu z",
            "Bidang bantu xz, yz, dan xy sebagai pemeriksa letak",
            "Contoh titik (3, 2, 5) dan bayangannya pada bidang xy",
        ],
        "Menempatkan titik dilakukan berurutan: berjalan sejauh koordinat pertama, lalu sejajar sumbu kedua, lalu "
        "sejajar sumbu ketiga. Bayangan pada bidang koordinat dipakai memeriksa letak titik itu.",
        "Pertama tandai x pada sumbu x, lalu tarik garis sejajar sumbu y sepanjang y, kemudian naik sejajar sumbu z "
        "sepanjang z, misalnya (3, 2, 5) dicapai dari (3, 2, 0) dengan naik 5.",
        "Contoh: titik (3, 2, 5) berbayang di (3, 2, 0) pada bidang xy, sedangkan (0, 0, 4) terletak pada sumbu z. "
        "Latihan: tempatkan (2, 4, 1) dan sebutkan bayangannya pada bidang xy.",
        "Pembahasan tidak memakai gambar perspektif berskala; seluruh penempatan dikerjakan dengan bidang bantu "
        "dan koordinat, bukan dengan pengukuran gambar.",
        "Subbab ini memakai Subbab A dan menjadi dasar Subbab C sampai E.",
        "Menggambar titik dengan mengukur jarak miring pada gambar, sehingga letak titiknya tidak sesuai dengan "
        "koordinat yang ditulis.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.1 titik dalam ruang.",
    ),
    s(
        "Jarak dua titik dalam ruang",
        "Pembaca mampu menghitung jarak dua titik dalam ruang dengan perluasan rumus Pythagoras, lalu memeriksa "
        "kewajaran hasilnya.",
        [
            "Rumus jarak √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²)",
            "Penurunan rumus dari dua kali Pythagoras",
            "Contoh jarak (1, 2, 3) ke (4, 6, 3) yang bernilai 5",
        ],
        "Jarak dua titik dalam ruang adalah akar jumlah kuadrat selisih ketiga koordinatnya. Rumus itu diperoleh "
        "dengan menerapkan Pythagoras dua kali: sekali pada bidang dan sekali pada arah tegak.",
        "Pertama hitung selisih tiap koordinat, lalu kuadratkan dan jumlahkan, kemudian tarik akarnya, misalnya "
        "selisih (3, 4, 0) memberi √(9 + 16 + 0) = 5.",
        "Contoh: jarak (1, 2, 3) ke (4, 6, 3) adalah √(9 + 16 + 0) = 5, sedangkan jarak (0, 0, 0) ke (2, 3, 6) "
        "adalah 7. Latihan: hitung jarak (1, 1, 1) ke (3, 4, 5) dan jarak titik asal ke (1, 2, 2).",
        "Pembahasan tidak memakai hasil kali titik sebagai alat bantu; alat itu baru dipakai pada Buku 22 sehingga "
        "jarak di sini dihitung dari komponen.",
        "Subbab ini memakai Subbab B dan jarak bidang Buku 01 Bab 8.",
        "Menjumlahkan selisih tanpa mengkuadratkannya, sehingga hasilnya bisa negatif atau terlalu kecil.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 rumus jarak ruang.",
    ),
    s(
        "Titik tengah ruas garis dalam ruang",
        "Pembaca mampu menentukan titik tengah ruas garis ruang sebagai rata-rata tiap koordinat, lalu memeriksa "
        "hasilnya dengan jarak.",
        [
            "Titik tengah sebagai rata-rata tiga pasang koordinat",
            "Pemeriksaan dengan kesamaan dua jarak bagian",
            "Contoh titik tengah (1, 2, 3) dan (5, 4, 1)",
        ],
        "Titik tengah ruas garis dalam ruang adalah rata-rata koordinat kedua ujungnya. Sifat pemeriksanya: jarak "
        "titik tengah ke kedua ujung harus sama.",
        "Pertama jumlahkan koordinat sejenis, lalu bagi dua tiap jumlahnya, kemudian periksa dengan jarak, misalnya "
        "(1, 2, 3) dan (5, 4, 1) memberi (3, 3, 2).",
        "Contoh: titik tengah (1, 2, 3) dan (5, 4, 1) adalah (3, 3, 2), dan jaraknya ke kedua ujung sama-sama √6. "
        "Latihan: tentukan titik tengah (2, 0, 4) dan (6, 2, 8).",
        "Pembahasan tidak membahas titik pembagi dengan perbandingan selain 1 : 1; bentuk itu hanya disebut dan "
        "tidak dilatih di sini.",
        "Subbab ini memakai Subbab C dan titik tengah bidang Buku 01 Bab 8.",
        "Membagi jumlah dengan tiga, sehingga titik tengahnya bergeser ke dalam ruang dan jaraknya tidak lagi sama.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.1 titik tengah ruang.",
    ),
    s(
        "Persamaan bola dari pusat dan jari-jari",
        "Pembaca mampu menuliskan persamaan bola dari pusat dan jari-jarinya, lalu membaca kembali pusat dan jari-"
        "jari dari persamaannya.",
        [
            "Bentuk baku (x − a)² + (y − b)² + (z − c)² = r²",
            "Pembacaan pusat dan jari-jari dari bentuk baku",
            "Contoh bola berpusat (1, −2, 3) berjari-jari 4",
        ],
        "Bola adalah himpunan titik yang berjarak sama dari satu titik pusat. Persamaan bakunya memuat kuadrat "
        "selisih koordinat terhadap pusat dan berruas kanan kuadrat jari-jarinya.",
        "Pertama tulis selisih setiap koordinat terhadap pusat, lalu kuadratkan dan jumlahkan, kemudian samakan "
        "dengan kuadrat jari-jarinya, misalnya pusat (1, −2, 3) dan r = 4 memberi ruas kanan 16.",
        "Contoh: bola berpusat (1, −2, 3) berjari-jari 4 ditulis (x − 1)² + (y + 2)² + (z − 3)² = 16. Latihan: "
        "tuliskan persamaan bola berpusat (0, 3, −1) berjari-jari 5.",
        "Pembahasan tidak membahas bola sebagai permukaan berorientasi; pembahasan orientasi permukaan menjadi "
        "bahan Buku 21 dan Buku 27.",
        "Subbab ini memakai Subbab A sampai D dan menjadi dasar seluruh geometri permukaan.",
        "Menulis ruas kanan sebagai jari-jari, bukan kuadrat jari-jari, sehingga jari-jarinya tampak terlalu besar.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 persamaan bola.",
    ),
    s(
        "Kasus batas: titik pada bidang koordinat dan titik pada sumbu",
        "Pembaca mampu mengenali titik yang terletak pada bidang koordinat atau sumbu, lalu menjelaskan akibatnya "
        "pada penulisan jarak dan persamaan.",
        [
            "Ciri titik pada bidang xy: koordinat z bernilai nol",
            "Ciri titik pada sumbu: dua koordinat bernilai nol",
            "Contoh (3, 4, 0), (0, 0, 5), dan (2, 0, 0)",
        ],
        "Titik yang terletak pada bidang koordinat memiliki satu koordinat bernilai nol, dan titik pada sumbu "
        "memiliki dua koordinat bernilai nol. Ciri itu menyederhanakan rumus jarak karena satu atau dua sukunya "
        "hilang.",
        "Pertama periksa koordinat yang bernilai nol, lalu sebutkan bidang atau sumbu tempat titik itu berada, "
        "kemudian sederhanakan rumusnya, misalnya (3, 4, 0) memberi jarak 5 dari titik asal.",
        "Contoh: (3, 4, 0) berada pada bidang xy dan berjarak 5 dari titik asal, sedangkan (0, 0, 5) berada pada "
        "sumbu z dan berjarak 5. Latihan: tentukan letak (0, −2, 0) dan jaraknya dari titik asal.",
        "Pembahasan tidak membahas titik pada bidang miring seperti x + y = 1; bentuk itu memerlukan persamaan "
        "bidang yang baru dibangun pada Bab 13.",
        "Subbab ini memakai Subbab A dan C serta menyiapkan Bab 13.",
        "Menyebut titik (3, 4, 0) berada di sumbu x karena dua koordinat lainnya bukan nol pada posisi yang salah.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.1 bidang dan sumbu koordinat.",
    ),
)
