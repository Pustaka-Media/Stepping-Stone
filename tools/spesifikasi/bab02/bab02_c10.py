# -*- coding: utf-8 -*-
"""bab02_c10.py — Bab 10 Buku 02: Skala mendatar: peregangan dan pemapatan pada masukan."""

from _umum import bab, s

BAB = bab(
    "Skala mendatar: peregangan dan pemapatan pada masukan",
    "Mengalikan masukan dengan sebuah faktor b bekerja terbalik terhadap lebar kurva di mana |b| "
    "> 1 memampatkan lebar dan 0 < |b| < 1 meregangkannya sementara b < 0 merupakan gabungan "
    "pemapatan dengan pencerminan terhadap sumbu keluaran, sehingga pembaca dilatih menggambar "
    "hasil skala mendatar dari grafik dasarnya serta membedakan skala mendatar dari skala tegak "
    "pada satu gambar hasil, dengan skala masukan b = 0 ditangani hanya bila f(0) terdefinisi. "
    "Penggantian peubah pada sebuah persamaan beserta penyelesaiannya tuntas di Buku 01 Bab 2.",
    s(
        "Perkalian masukan dan perbandingan terbalik pada lebar sebuah kurva",
        "Menetapkan bahwa mengalikan masukan dengan sebuah faktor memampatkan atau meregangkan kurva "
        "pada arah mendatar secara terbalik, karena keluaran lama kini dicapai pada masukan yang "
        "lebih kecil atau lebih besar dari semula",
        [
            "Pengaruh perkalian masukan pada koordinat pertama tiap titik",
            "Perbandingan terbalik antara faktor masukan dan lebar kurva",
            "Titik yang tidak berpindah yaitu titik pada sumbu keluaran",
            "Akibatnya pada jarak dua akar sebuah parabola",
        ],
        "Skala mendatar adalah perkalian seluruh masukan dengan satu faktor tetap sebelum aturan "
        "diterapkan, dan lebar kurva hasil adalah lebar kurva asal dibagi faktor itu sehingga faktor "
        "yang besar memampatkan kurva. y = x² menjadi y = (2x)² = 4x²; titik (1, 1) berpindah ke "
        "(0,5, 1); titik (2, 4) berpindah ke (1, 4); y = (x/2)² memberi 1 pada x = 2 dan 4 pada x = "
        "4; titik (0, 0) tetap.",
        "Pertama ambil titik (2, 4) pada y = x² yang berasal dari masukan 2, lalu cari masukan pada "
        "aturan baru yang memberi keluaran 4 yaitu (2x)² = 4 sehingga x = 1, kemudian catat titik "
        "padanannya (1, 4) dengan masukan separuh semula, selanjutnya nyatakan lebar kurva menyusut "
        "menjadi separuhnya untuk faktor 2, dan simpulkan bahwa faktor masukan bekerja terbalik "
        "terhadap lebar",
        "Contoh: Contoh pertama menerapkan faktor 2 pada masukan y = x² yang berlaku untuk x real "
        "sehingga titik (2, 4) berpindah ke (1, 4) dan lebar parabola menjadi separuhnya; contoh "
        "kedua menerapkan faktor setengah pada masukan sebuah gelombang yang berlaku untuk x real "
        "sehingga jarak dua puncak yang semula 6 menjadi 12. Latihan: terapkan faktor 1/2 pada "
        "masukan y = x² sehingga menjadi y = (2x)², lalu sebutkan efeknya pada titik (2, 4).",
        "Skala dibahas dengan faktor 2 dan setengah pada parabola dan gelombang, sedangkan "
        "gabungannya dengan pergeseran mendatar ditunda sampai urutan transformasi dibakukan pada bab "
        "berikutnya. Faktor skala masukan berupa bilangan positif tetap, sedangkan periode sebuah "
        "gelombang sebagai akibat skala mendatar pada argumennya tidak dibahas di sini karena tuntas "
        "di: Bab 14 buku ini yang didefinisikan pada bab transformasi grafik trigonometri.",
        "Skala tegak sebagai perkalian keluaran yang bekerja searah dengan tingginya dikerjakan di "
        "Bab 9 buku ini, sedangkan perkalian masukan sebagai penggantian peubah pada sebuah aturan "
        "diberikan di Buku 01 Bab 13",
        "Mengira faktor 2 pada masukan meregangkan kurva menjadi dua kali lebih lebar padahal "
        "keluaran lama dicapai pada masukan separuhnya; mengalikan keluaran bersama masukan sehingga "
        "kurva berubah pada kedua arah sekaligus; membiarkan titik pada sumbu keluaran berpindah "
        "menyamping padahal masukannya nol",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 peregangan mendatar.",
    ),
    s(
        "Alasan faktor dua pada masukan memampatkan lebar menjadi separuhnya",
        "Menjelaskan alasan faktor dua pada masukan memampatkan lebar kurva menjadi separuhnya, yaitu "
        "karena setiap keluaran asal kini diperoleh dari masukan yang setengahnya sehingga seluruh "
        "kurva terlipat mendekati sumbu keluaran",
        [
            "Penelusuran satu keluaran tetap dari aturan asal ke aturan berskala",
            "Pembacaan jarak dua titik padanan ke sumbu keluaran",
            "Generalisasi bagi faktor berapa pun",
            "Pemeriksaan alasan itu dengan titik kedua yang lebih jauh",
        ],
        "Lebar kurva pada satu ketinggian adalah jarak mendatar antara dua titik kurva yang tingginya "
        "sama, dan lebar itu pada kurva berskala mendatar adalah lebar asal dibagi faktor masukannya. "
        "pada ketinggian 4 kurva y = x² memuat x = −2 dan x = 2 sehingga lebarnya 4; kurva y = (2x)² "
        "memuat x = −1 dan x = 1 sehingga lebarnya 2; pada ketinggian 9 lebar berubah dari 6 menjadi "
        "3.",
        "Pertama tetapkan satu ketinggian yaitu y = 4, lalu cari masukan asal dari x² = 4 sehingga x "
        "= −2 dan x = 2 dengan lebar 4, kemudian cari masukan baru dari (2x)² = 4 sehingga x = −1 dan "
        "x = 1 dengan lebar 2, selanjutnya bagi kedua lebar itu yaitu 2 dibagi 4 = 0,5, dan simpulkan "
        "bahwa faktor 2 pada masukan membagi lebar dengan 2",
        "Contoh: Contoh pertama menelusuri ketinggian 9 pada y = x² dan y = (2x)² yang berlaku untuk "
        "x real dan menemukan lebar 6 menyusut menjadi 3; contoh kedua menelusuri gelombang yang "
        "puncaknya berjarak 8 pada aturan asal yang berlaku untuk x real dan menemukan jarak 4 "
        "sesudah masukannya dikalikan 2. Latihan: jelaskan mengapa y = (3x)² memampatkan grafik "
        "mendatar dan bukan meregangkannya.",
        "Alasan diberikan melalui penelusuran titik dan bukan melalui definisi dilasi bidang, dan "
        "faktor yang ditelusuri adalah bilangan bulat 2 dan 3 supaya perbandingannya terbaca tanpa "
        "pecahan berantai. Kurva yang ditelusuri simetris terhadap sumbu keluaran sehingga lebarnya "
        "terbaca dari dua akar, sedangkan penentuan lebar kurva yang tidak simetris tidak dibahas di "
        "sini karena tuntas di: Bab 6 buku ini pada simetri grafik.",
        "Alasan arah pergeseran mendatar berlawanan dengan tanda tertulisnya dikerjakan di Bab 8 buku "
        "ini dengan cara penelusuran yang sama, sedangkan jarak antar-puncak sebuah gelombang sebagai "
        "lebar yang terukur digarap di Buku 02 Bab 17 pada pembacaan grafik berosilasi",
        "Menjelaskan pemapatan dengan mengatakan kurva ditarik ke samping padahal yang terjadi adalah "
        "keluaran lama dicapai lebih awal; membandingkan lebar pada dua ketinggian yang berbeda "
        "sehingga perbandingannya tidak sah; menyimpulkan faktor membagi lebar hanya dari satu titik "
        "tanpa memeriksa lebar pada ketinggian lain",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 peregangan mendatar.",
    ),
    s(
        "Menggambar hasil skala mendatar dari sebuah grafik dasar",
        "Melatih menggambar hasil skala mendatar dari sebuah grafik dasar dengan membagi atau "
        "mengalikan masukan titik-titik kuncinya menurut faktor, lalu melukis kurva yang tingginya "
        "sama tetapi lebarnya berubah",
        [
            "Pemindahan titik kunci pada arah mendatar yaitu akar, titik awal, dan letak puncak",
            "Pelukisan kurva hasil dengan ketinggian titik kunci yang tidak berubah",
            "Perubahan domain yang terbaca dari titik awal hasil",
            "Pemeriksaan satu titik uji",
        ],
        "Menggambar hasil skala mendatar berarti menempatkan titik-titik kunci yang masukannya sudah "
        "dibagi faktor lalu menghubungkannya dengan bentuk yang ketinggiannya sama seperti kurva "
        "asal. kurva asal y = akar(x) melalui (4, 2) dan (9, 3); hasil y = akar(2x) melalui (2, 2) "
        "dan (4,5, 3); parabola y = x² − 4 berakar −2 dan 2 menjadi y = (2x)² − 4 berakar −1 dan 1 "
        "dengan titik terendah tetap (0, −4).",
        "Pertama tandai akar kurva asal yaitu x = −2 dan x = 2 pada y = x² − 4, lalu bagi tiap "
        "masukan dengan faktor 2 sehingga akarnya menjadi −1 dan 1, kemudian lukis parabola dengan "
        "titik terendah tetap (0, −4) melalui akar baru itu, selanjutnya uji titik (1, 0) dan titik "
        "(0,5, −3) dengan y = (2x)² − 4, dan simpulkan bahwa kurva menyempit tanpa berubah tingginya",
        "Contoh: Contoh pertama menggambar y = akar(2x) yang berlaku untuk x ≥ 0 dari kurva y = "
        "akar(x) dengan memindahkan titik (4, 2) ke (2, 2); contoh kedua menggambar gelombang yang "
        "jarak puncaknya 6 menjadi 12 yang berlaku untuk x real dengan faktor setengah pada masukan "
        "lalu memeriksa puncak ketiga tetap pada ketinggian yang sama. Latihan: gambar y = (0,5x)² "
        "pada selang [−4, 4] dengan tiga titik acuan.",
        "Pelukisan dikerjakan pada parabola, kurva akar, dan gelombang dengan faktor 2 dan setengah, "
        "sedangkan titik kunci yang letaknya tidak bulat dibaca dari gambar asal dengan ketelitian "
        "kalibrasi bab awal. Faktor skala masukan positif dan bentuk kurva asal dikenal, sedangkan "
        "gabungan skala mendatar dengan pergeseran mendatar digarap tersendiri sebagai penerapan "
        "urutan baku transformasi dan tidak ada materi yang didelegasikan di subbab ini.",
        "Menggambar hasil skala tegak dari sebuah grafik dasar dikerjakan di Bab 9 buku ini sebagai "
        "bandingan arah perubahan bentuknya, sedangkan bentuk kurva akar yang menjadi contoh pertama "
        "diberikan di Buku 01 Bab 4",
        "Mengalikan ketinggian titik kunci bersama masukannya sehingga kurva hasil berubah pada kedua "
        "arah; membiarkan akar kurva pada tempat semula padahal lebar kurva sudah berubah; menggambar "
        "kurva hasil lebih lebar untuk faktor yang lebih besar dari satu karena mengikuti kebiasaan "
        "skala tegak",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 peregangan mendatar.",
    ),
    s(
        "Membedakan skala mendatar dari skala tegak pada satu gambar",
        "Melatih membedakan skala mendatar dari skala tegak pada satu gambar hasil, yaitu dengan "
        "memeriksa apakah yang berubah adalah lebar kurva pada ketinggian tetap atau tinggi kurva "
        "pada masukan tetap",
        [
            "Dua pertanyaan pemeriksa yaitu nilai pada masukan tetap dan masukan pada nilai tetap",
            "Keadaan ketika kedua skala dipakai bersamaan",
            "Penulisan faktor masing-masing arah dari dua pasang titik padanan",
        ],
        "Skala tegak terbaca dari perubahan ketinggian pada masukan yang sama, sedangkan skala "
        "mendatar terbaca dari perubahan masukan pada ketinggian yang sama, dan kedua pembacaan itu "
        "tidak dapat saling menggantikan. kurva asal melalui (2, 4); hasil skala tegak melalui (2, "
        "8); hasil skala mendatar melalui (1, 4); gabungan kedua skala melalui (1, 8); pada "
        "ketinggian 4 masukan berubah dari 2 menjadi 1 untuk skala mendatar faktor 2.",
        "Pertama periksa ketinggian pada masukan tetap x = 2 yaitu 4 menjadi 8 sehingga faktor "
        "tegaknya 8 dibagi 4 = 2, lalu periksa masukan pada ketinggian tetap y = 4 yaitu 2 menjadi 1 "
        "sehingga faktor mendatarnya 2 dibagi 1 = 2, kemudian nyatakan kedua faktor itu secara "
        "terpisah, selanjutnya uji titik gabungan (1, 8) dengan y = 2(2x)², dan simpulkan bahwa satu "
        "gambar hasil dapat memuat dua faktor yang berbeda arah",
        "Contoh: Contoh pertama membedakan parabola melalui (2, 8) yang berlaku untuk x real sebagai "
        "skala tegak faktor 2 dari parabola asal yang melalui (2, 4); contoh kedua membedakan "
        "gelombang yang jarak puncaknya berubah dari 8 menjadi 4 yang berlaku untuk x real sebagai "
        "skala mendatar faktor 2 karena ketinggian puncaknya tetap 3. Latihan: sebutkan perubahan "
        "lebar grafik y = x² bila diganti menjadi y = (4x)².",
        "Pembedaan dilakukan pada parabola dan gelombang yang kedua gambarnya tersedia, sedangkan "
        "gambar hasil yang sekaligus bergeser dinyatakan belum dapat diputuskan faktornya sebelum "
        "titik kuncinya ditempatkan. Gambar asal dan gambar hasil digambar pada skala sumbu yang "
        "sama, sedangkan nilai fungsi trigonometri dalam radian yang menjadi dasar pembacaan sebuah "
        "gelombang tidak dibahas di sini karena tuntas di: Buku 01 Bab 15.",
        "Periode sebagai akibat skala mendatar pada argumen gelombang yang didefinisikan pada Bab 14 "
        "buku ini menjadi penerapan utama pembedaan ini, sedangkan perkalian keluaran sebagai operasi "
        "yang dibandingkan di sini diberikan di Buku 01 Bab 13",
        "Menyatakan satu faktor saja untuk gambar yang berubah tinggi dan lebarnya sekaligus; "
        "memeriksa perubahan tinggi pada dua masukan yang berbeda sehingga faktor tegak yang terbaca "
        "tercampur pergeseran; menganggap kurva yang menyempit otomatis juga memampat tingginya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 peregangan mendatar.",
    ),
    s(
        "Kasus batas: skala mendatar dengan faktor negatif sebagai gabungan skala dan cermin",
        "Menguji skala mendatar dengan faktor negatif yang ternyata bukan skala murni, melainkan "
        "gabungan pemapatan dengan pencerminan terhadap sumbu keluaran karena tanda masukan yang "
        "berbalik menukar sisi kiri dan kanan kurva",
        [
            "Hasil faktor −2 pada masukan sebuah parabola simetris yang tampak tidak berubah",
            "Kurva tidak simetris yang sisi kirinya tertukar dengan sisi kanan",
            "Pemisahan faktor negatif menjadi nilai mutlaknya untuk lebar dan tanda negatifnya untuk "
            "cermin",
        ],
        "Skala mendatar berfaktor negatif adalah penggantian masukan dengan negatif faktor kali "
        "masukan, dan hasilnya sama dengan kurva yang lebarnya dibagi nilai mutlak faktor itu lalu "
        "dicerminkan terhadap sumbu keluaran. y = (−2x)² = 4x² berimpit dengan y = (2x)² karena "
        "kuadrat menghapus tandanya; y = akar(−x) berdomain x ≤ 0 sebagai cermin y = akar(x); titik "
        "(4, 2) pada kurva asal berpindah ke (−4, 2).",
        "Pertama terapkan faktor −2 pada kurva simetris y = x² sehingga y = (−2x)² = 4x² dan "
        "gambarnya sama dengan faktor 2, lalu terapkan faktor −1 pada y = akar(x) sehingga diperoleh "
        "y = akar(−x) berdomain x ≤ 0, kemudian bandingkan titik (4, 2) yang berpindah ke (−4, 2) "
        "dengan ketinggian tetap, selanjutnya pisahkan faktor −2 menjadi lebar separuhnya dan cermin "
        "terhadap sumbu keluaran, dan simpulkan bahwa tanda negatif pada masukan selalu berarti "
        "pencerminan",
        "Contoh: Contoh pertama menerapkan faktor −1 pada y = akar(x) yang berlaku untuk x ≤ 0 "
        "sesudah dicerminkan dan memperoleh cabang yang membuka ke kiri dengan titik ( −4, 2); contoh "
        "kedua menerapkan faktor −2 pada parabola yang titik terendahnya (1, 0) yang berlaku untuk x "
        "real sehingga titik terendahnya berpindah ke (−0,5, 0) dan lebarnya menjadi separuh. "
        "Latihan: sebutkan domain y = √(2x) dan bandingkan dengan domain y = √x.",
        "Faktor negatif dibahas sebagai pintu masuk bab pencerminan tanpa menurunkan seluruh aturan "
        "pencerminan, dan kurva yang diuji adalah kurva akar serta parabola yang bergeser dari sumbu "
        "keluaran. Kurva asal yang tidak simetris dipakai untuk memperlihatkan tertukarnya sisi, "
        "sedangkan aturan lengkap pencerminan terhadap kedua sumbu digarap tersendiri pada bab "
        "pencerminan dan nilai mutlak dan tidak ada materi yang didelegasikan di subbab ini.",
        "Pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan yang didefinisikan "
        "pada Bab 13 buku ini, sedangkan sifat genap sebuah fungsi yang menjelaskan mengapa parabola "
        "tidak berubah oleh faktor negatif diberikan di Buku 01 Bab 14",
        "Menyatakan faktor negatif pada masukan hanya memampatkan kurva tanpa menukar sisi kiri dan "
        "kanannya; menyimpulkan faktor −2 dan faktor 2 selalu sama karena keduanya berimpit pada "
        "parabola simetris; membiarkan domain kurva akar tetap x ≥ 0 sesudah masukannya diganti "
        "negatifnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.2 peregangan mendatar.",
    ),
)
