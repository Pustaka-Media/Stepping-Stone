# -*- coding: utf-8 -*-
"""bab02_c09.py — Bab 9 Buku 02: Skala tegak: peregangan dan pemapatan grafik."""

from _umum import bab, s

BAB = bab(
    "Skala tegak: peregangan dan pemapatan grafik",
    "Mengalikan keluaran dengan sebuah faktor a menjauhkan atau mendekatkan tiap titik kurva "
    "terhadap sumbu masukan, di mana |a| > 1 memberi peregangan dan 0 < |a| < 1 memberi pemapatan "
    "sementara a < 0 menambahkan pencerminan terhadap sumbu masukan, sehingga pembaca dilatih "
    "menggambar hasil skala tegak dari sebuah grafik dasar dan membaca faktornya dari dua gambar "
    "yang diberikan, dengan a = 0 hanya menghasilkan himpunan {(x, 0) : x pada domain f}, bukan "
    "seluruh sumbu masukan kecuali f sendiri datar pada domainnya. Sifat perkalian bilangan real "
    "dan operasi aljabar pada fungsi tuntas di Buku 01 Bab 13.",
    s(
        "Perkalian keluaran dan akibatnya pada jarak tiap titik ke sumbu",
        "Menetapkan bahwa mengalikan keluaran dengan sebuah faktor memindahkan setiap titik kurva "
        "menjauhi atau mendekati sumbu masukan sejauh faktor itu, sehingga tinggi kurva berubah "
        "sedangkan letak titik potongnya dengan sumbu masukan tetap",
        [
            "Pengaruh perkalian keluaran pada koordinat kedua tiap titik",
            "Perbedaan faktor yang lebih besar dari satu dan yang lebih kecil dari satu",
            "Titik yang tidak berpindah yaitu titik pada sumbu masukan",
            "Akibatnya pada titik tertinggi sebuah kurva",
        ],
        "Skala tegak adalah perkalian seluruh keluaran dengan satu faktor tetap, dan jarak tegak tiap "
        "titik ke sumbu masukan pada kurva hasil adalah faktor itu dikalikan jarak tegaknya pada "
        "kurva asal. y = x² menjadi y = 2x²; titik (1, 1) berpindah ke (1, 2); titik (2, 4) berpindah "
        "ke (2, 8); titik (0, 0) tetap; y = 0,5x² memberi 0,5 pada x = 1 dan 2 pada x = 2.",
        "Pertama ambil titik (1, 1) dan (2, 4) pada y = x², lalu kalikan koordinat kedua tiap titik "
        "dengan faktor 2 sehingga diperoleh (1, 2) dan (2, 8), kemudian tulis persamaan hasilnya "
        "sebagai y = 2x² dan periksa x = 2 memberi y = 8, selanjutnya catat bahwa titik potong sumbu "
        "(0, 0) tidak berpindah, dan simpulkan bahwa lebar kurva tetap sedangkan tingginya berlipat",
        "Contoh: Contoh pertama menerapkan faktor 2 pada y = x² yang berlaku untuk x real sehingga "
        "titik (2, 4) berpindah ke (2, 8); contoh kedua menerapkan faktor 0,5 pada y = x² yang "
        "berlaku untuk x real sehingga titik (2, 4) turun ke (2, 2) dan titik tertinggi sebuah "
        "lengkung yang tingginya 6 menjadi 3. Latihan: terapkan faktor 3 pada y = x² lalu bandingkan "
        "jarak titik (1, 1) sebelum dan sesudahnya.",
        "Skala dibahas dengan faktor 2, setengah, dan 3 pada parabola dan garis, sedangkan faktor "
        "yang bergantung pada masukan dinyatakan bukan skala dan tidak digambar di subbab ini. Faktor "
        "skala berupa bilangan positif tetap yang sama untuk seluruh masukan, sedangkan perkalian dua "
        "fungsi yang berbeda aturan tidak dibahas di sini karena tuntas di: Bab 16 buku ini yang "
        "didefinisikan pada bab penjumlahan dan perkalian grafik titik demi titik.",
        "Pergeseran tegak sebagai pemindahan kurva yang tidak mengubah tingginya dikerjakan di Bab 7 "
        "buku ini, sedangkan perkalian keluaran sebagai operasi aljabar pada sebuah fungsi diberikan "
        "di Buku 01 Bab 13",
        "Mengalikan masukan padahal yang dimaksud skala tegak sehingga lebar kurva ikut berubah tanpa "
        "disadari; menggeser titik potong sumbu masukan seolah-olah titik itu ikut menjauhi sumbu; "
        "menganggap faktor setengah menaikkan kurva karena angkanya tertulis sebagai pengali",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "peregangan tegak.",
    ),
    s(
        "Faktor lebih dari satu sebagai peregangan dan kurang dari satu sebagai pemapatan",
        "Membedakan faktor yang lebih besar dari satu sebagai peregangan yang menjauhkan kurva dari "
        "sumbu masukan dan faktor yang lebih kecil dari satu sebagai pemapatan yang mendekatkannya, "
        "beserta cara membaca faktor dari ketinggian sebuah titik",
        [
            "Pembacaan kata meregang dan memampat pada arah tegak",
            "Pengaruh faktor pada titik tertinggi dan terendah",
            "Pembagian ketinggian dua titik padanan sebagai cara memperoleh faktor",
            "Faktor satu sebagai keadaan tanpa perubahan",
        ],
        "Peregangan tegak adalah skala tegak dengan faktor lebih besar dari satu yang memperbesar "
        "jarak tiap titik ke sumbu masukan, sedangkan pemapatan tegak adalah skala tegak dengan "
        "faktor positif lebih kecil dari satu yang memperkecil jarak itu. y = 3x² memberi 3 pada x = "
        "1 dan 12 pada x = 2; y = 0,25x² memberi 1 pada x = 2; faktor dari pasangan (2, 4) dan (2, 8) "
        "adalah 8 dibagi 4 = 2; faktor 1 membuat y = x² tidak berubah.",
        "Pertama pilih satu titik padanan pada kedua kurva yaitu (2, 4) dan (2, 8), lalu bagi "
        "ketinggian hasil dengan ketinggian asal sehingga 8 dibagi 4 = 2, kemudian nyatakan faktor 2 "
        "sebagai peregangan karena lebih besar dari satu, selanjutnya periksa titik kedua yaitu (1, "
        "1) menjadi (1, 2) yang memberi faktor yang sama, dan simpulkan bahwa satu faktor berlaku "
        "untuk seluruh titik kurva",
        "Contoh: Contoh pertama membaca faktor 3 pada y = 3x² yang berlaku untuk x real dari pasangan "
        "(1, 1) dan (1, 3); contoh kedua membaca faktor 0,25 pada kurva yang melalui (2, 1) yang "
        "berlaku untuk x real padahal kurva asalnya melalui (2, 4), sehingga bentuknya dinyatakan "
        "memampat menjadi seperempat tinggi semula. Latihan: sebutkan range y = 2x² untuk seluruh x "
        "real dan bandingkan dengan range y = x².",
        "Faktor yang dibaca berupa bilangan positif sederhana yaitu 3, 2, setengah, dan seperempat, "
        "sedangkan faktor negatif diperlakukan sebagai gabungan skala dan pencerminan pada bab "
        "pencerminan. Titik padanan yang dibandingkan berasal dari masukan yang sama dan kurva asal "
        "tidak bernilai nol pada titik itu, sedangkan pembacaan faktor dari dua gambar tanpa "
        "persamaan tidak dibahas di sini karena tuntas di: Subbab D di bab ini.",
        "Skala tegak sebagai perkalian keluaran pada tiap titik dikerjakan di Subbab A di bab ini, "
        "sedangkan gelombang sinus yang tingginya menjadi bahan penerapan skala ini diberikan di Buku "
        "01 Bab 15",
        "Menentukan faktor dari selisih ketinggian dua titik padanan padahal faktor adalah hasil bagi "
        "ketinggiannya; menyatakan faktor setengah sebagai peregangan karena kurva hasil tampak lebih "
        "lebar di gambar; memakai titik yang nilai asalnya nol untuk menghitung faktor sehingga hasil "
        "baginya tidak tentu",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "peregangan tegak.",
    ),
    s(
        "Menggambar hasil skala tegak dari sebuah grafik dasar",
        "Melatih menggambar hasil skala tegak dari sebuah grafik dasar dengan mengalikan ketinggian "
        "titik-titik kuncinya, lalu melukis bentuk yang lebarnya sama tetapi tingginya berubah "
        "melalui titik-titik hasil itu",
        [
            "Pemilihan titik kunci yang dihitung ulang yaitu titik tertinggi, titik terendah, dan titik "
            "sudut",
            "Pelukisan kurva hasil dengan titik potong sumbu yang tetap",
            "Pemeriksaan satu titik biasa dengan aturan hasil",
        ],
        "Menggambar hasil skala tegak berarti menempatkan titik-titik kunci yang ketinggiannya sudah "
        "dikalikan faktor lalu menghubungkannya dengan bentuk yang sama seperti kurva asal pada arah "
        "mendatar. kurva asal y = |x| melalui (2, 2); hasil y = 3|x| melalui (2, 6) dan (1, 3); titik "
        "sudut (0, 0) tetap; parabola y = x² − 4 bertitik terendah (0, −4) menjadi y = 2x² − 8 "
        "bertitik terendah (0, −8).",
        "Pertama tandai titik kunci kurva asal yaitu titik sudut (0, 0) dan titik (2, 2) pada y = "
        "|x|, lalu kalikan ketinggian tiap titik dengan 3 sehingga diperoleh (0, 0) dan (2, 6), "
        "kemudian lukis dua ruas dengan kemiringan 3 dan −3 menggantikan kemiringan 1 dan −1, "
        "selanjutnya uji titik (1, 3) dengan y = 3|x| sehingga 3(1) = 3, dan simpulkan bahwa gambar "
        "hasil lebih curam tanpa lebih lebar",
        "Contoh: Contoh pertama menggambar y = 2x² − 8 yang berlaku untuk x real dari parabola y = x² "
        "− 4 dengan memindahkan titik terendah (0, −4) ke (0, −8) dan titik (2, 0) tetap pada sumbu; "
        "contoh kedua menggambar gelombang yang tingginya 4 menjadi tingginya 2 yang berlaku untuk x "
        "real dengan faktor setengah lalu memeriksa puncak barunya pada ketinggian 2. Latihan: gambar "
        "y = 0,5x² dengan memakai tiga titik acuan.",
        "Pelukisan dikerjakan pada parabola, kurva nilai mutlak, dan satu gelombang, sedangkan titik "
        "kunci kurva yang tidak dikenal bentuknya dicari lebih dulu dengan tabel kecil sebelum "
        "diskalakan. Faktor skala positif dan bentuk kurva asal dikenal dari gambarnya, sedangkan "
        "pencerminan yang menyertai faktor negatif tidak dibahas di sini karena tuntas di: Bab 13 "
        "buku ini yang didefinisikan pada bab pencerminan dan nilai mutlak.",
        "Menggambar grafik yang digeser tegak tanpa menghitung ulang titiknya dikerjakan di Bab 7 "
        "buku ini, sedangkan bentuk gelombang sinus yang tingginya diskalakan di sini diberikan di "
        "Buku 01 Bab 15",
        "Mengalikan kedua koordinat tiap titik sehingga kurva hasil melebar sekaligus meninggi; "
        "membiarkan kemiringan ruas kurva nilai mutlak tidak berubah sesudah ketinggiannya "
        "dilipatkan; memindahkan titik potong sumbu masukan karena mengira seluruh titik wajib "
        "berpindah tempat",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "peregangan tegak.",
    ),
    s(
        "Membaca faktor skala tegak dari dua gambar yang diberikan",
        "Melatih membaca faktor skala tegak dari dua gambar yang diberikan dengan membandingkan "
        "ketinggian sebuah titik yang dikenali pada kedua gambar, lalu menyatakan persamaan hasilnya "
        "bila persamaan asal diketahui",
        [
            "Pemilihan titik yang tingginya bukan nol pada kedua gambar",
            "Pembagian kedua ketinggian itu sebagai faktor",
            "Pembedaan hasil skala dari hasil pergeseran yang juga meninggikan kurva",
            "Pemeriksaan dengan titik kedua",
        ],
        "Faktor terbaca adalah hasil bagi ketinggian sebuah titik pada gambar hasil dengan ketinggian "
        "titik padanannya pada gambar asal, dan faktor itu hanya sah disebut skala tegak bila titik "
        "potong sumbu kedua gambar berimpit. gambar asal melalui (2, 4); gambar hasil melalui (2, "
        "12); faktornya 12 dibagi 4 = 3; gambar lain melalui (1, −2) dan (1, −1) memberi faktor 0,5; "
        "titik potong sumbu keduanya (0, 0).",
        "Pertama kenali titik padanan (2, 4) dan (2, 12) pada kedua gambar, lalu bagi ketinggiannya "
        "sehingga 12 dibagi 4 = 3 sebagai faktor terbaca, kemudian periksa titik kedua yaitu (1, 1) "
        "dan (1, 3) yang memberi faktor yang sama, selanjutnya pastikan titik potong sumbunya "
        "berimpit di (0, 0), dan simpulkan bahwa perubahan itu adalah skala tegak dengan faktor 3 dan "
        "bukan pergeseran",
        "Contoh: Contoh pertama membandingkan parabola yang melalui (2, 4) dan (2, 12) yang berlaku "
        "untuk x real dan membaca faktor 3; contoh kedua membandingkan kurva yang melalui (1, −2) dan "
        "(1, −1) yang berlaku untuk x real dan membaca faktor 0,5 sekaligus mencatat bahwa titik "
        "terendahnya tidak berpindah tempat secara mendatar. Latihan: sebutkan faktor peregangan yang "
        "mengubah y = x² menjadi y = 4x².",
        "Kedua gambar memakai skala sumbu yang sama dan bentuk mendatarnya berimpit, dan pembacaan "
        "dinyatakan bukan skala murni bila titik potong sumbu masukan kedua gambar tidak berimpit. "
        "Kedua gambar digambar pada skala yang sama dan titik padanannya berasal dari masukan yang "
        "sama, sedangkan penentuan skala sebuah sumbu dari dua titik bertanda tidak dibahas di sini "
        "karena tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik.",
        "Membaca besar pergeseran tegak dari dua gambar yang diberikan dikerjakan di Bab 7 buku ini, "
        "sedangkan pembacaan amplitudo sebuah gelombang dari gambarnya digarap di Buku 02 Bab 14 pada "
        "transformasi grafik trigonometri",
        "Menyatakan setiap kurva yang lebih tinggi sebagai hasil pergeseran naik tanpa memeriksa "
        "apakah titik potong sumbunya berpindah; menghitung faktor dari dua titik yang bukan padanan "
        "sehingga faktornya berubah menurut titik yang dipilih; memakai titik pada sumbu masukan yang "
        "ketinggiannya nol sebagai pembagi",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "peregangan tegak.",
    ),
    s(
        "Kasus batas: skala tegak dengan faktor nol yang meratakan seluruh kurva",
        "Menguji skala tegak dengan faktor nol yang meratakan seluruh kurva menjadi sumbu masukan itu "
        "sendiri, sehingga terlihat bahwa skala adalah perkalian dan bukan penambahan dan bahwa "
        "faktor nol menghapus seluruh informasi ketinggian",
        [
            "Hasil perkalian seluruh keluaran dengan nol",
            "Kurva datar pada ketinggian nol sebagai gambar hasilnya",
            "Hilangnya titik tertinggi dan terendah sebagai ciri kurva",
            "Perbandingan faktor nol dengan faktor positif yang sangat kecil",
        ],
        "Skala tegak berfaktor nol adalah perkalian seluruh keluaran dengan nol yang memetakan setiap "
        "titik kurva ke titik pada sumbu masukan dengan masukan yang sama, sehingga kurva hasil "
        "adalah sumbu masukan itu sendiri. y = 0 dikali x² memberi y = 0 untuk setiap x; titik (2, 4) "
        "berpindah ke (2, 0); titik (−1, 1) berpindah ke (−1, 0); faktor 0,01 memberi y = 0,04 pada x "
        "= 2 sebagai pembanding yang tidak rata.",
        "Pertama ambil tiga titik pada y = x² yaitu (−1, 1), (0, 0), dan (2, 4), lalu kalikan "
        "ketinggian tiap titik dengan 0 sehingga diperoleh (−1, 0), (0, 0), dan (2, 0), kemudian "
        "nyatakan kurva hasilnya sebagai y = 0 pada seluruh domain, selanjutnya bandingkan dengan "
        "faktor 0,01 yang memberi (2, 0,04) dan tidak meratakan kurva, dan simpulkan bahwa hanya "
        "faktor nol yang menghapus seluruh ketinggian",
        "Contoh: Contoh pertama menerapkan faktor 0 pada y = x² yang berlaku untuk x real dan "
        "memperoleh garis y = 0 dengan seluruh titiknya pada sumbu masukan; contoh kedua menerapkan "
        "faktor 0 pada gelombang yang terkurung antara −3 dan 3 yang berlaku untuk x real dan "
        "memperoleh kurva datar yang tidak lagi mempunyai puncak maupun lembah. Latihan: jelaskan "
        "mengapa y = −x² bukan peregangan melainkan pencerminan.",
        "Faktor nol dibahas sebagai kasus batas konseptual tanpa aturan pembagian oleh nol, sedangkan "
        "faktor negatif yang membalik kurva ke bawah sumbu diserahkan kepada bab pencerminan. Faktor "
        "yang dibahas tidak negatif supaya arah kurva tidak berbalik, sedangkan skala tegak dengan "
        "faktor negatif sebagai gabungan skala dan pencerminan tidak dibahas di sini karena tuntas "
        "di: Bab 13 buku ini yang didefinisikan pada bab pencerminan dan nilai mutlak.",
        "Faktor lebih dari satu sebagai peregangan dan kurang dari satu sebagai pemapatan dikerjakan "
        "di Subbab B di bab ini, sedangkan perkalian keluaran sebagai operasi aljabar yang mendasari "
        "faktor negatif diberikan di Buku 01 Bab 13",
        "Menyatakan kurva berfaktor nol tetap menyimpan bentuk asal dalam keadaan sangat pipih "
        "padahal seluruh ketinggiannya tepat nol; mencampur faktor nol dengan faktor sangat kecil "
        "yang masih menyisakan ketinggian terukur; mengira titik-titik hasil perkalian nol berkumpul "
        "di titik asal padahal masukan tiap titik tidak berubah",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 "
        "peregangan tegak.",
    ),
)
