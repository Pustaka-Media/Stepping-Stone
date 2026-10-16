# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 9-10 - 100 field.

Judul dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md Bagian 4 (blok sha256 2590c6e2...).

ANGKA dihitung python3 2026-10-17:
  Bab 9: 2x^2 pada x = 0, 1, 2 memberi 0, 2, 8; setengah x^2 memberi 0, 0,5, 2;
    -3(x - 1)^2 + 2 bertitik tertinggi (1, 2) dan memberi -1 pada x = 0 serta x = 2.
  Bab 10: (2x)^2 = 4x^2 memberi 1 pada x = 0,5 dan 4 pada x = 1; (x/2)^2 memberi 1
    pada x = 2 dan 4 pada x = 4; sin(2x) berperiode pi yaitu 3,14159265 sedangkan
    sin(x/2) berperiode 4 pi.

ANGGARAN R1: Bab 9 satu maju (9E ke Bab 13 buku ini, berfrasa); Bab 10 satu maju
(10D ke Bab 14 buku ini, berfrasa). K-1: tiap Keterkaitan tepat dua rujukan.
"""

BRIEF = {
9: {
"A": {
 "Tujuan": "Menetapkan bahwa mengalikan keluaran dengan sebuah faktor memindahkan setiap titik kurva menjauhi atau mendekati sumbu masukan sejauh faktor itu, sehingga tinggi kurva berubah sedangkan letak titik potongnya dengan sumbu masukan tetap",
 "Cakupan": "Pengaruh perkalian keluaran pada koordinat kedua tiap titik, perbedaan faktor yang lebih besar dari satu dan yang lebih kecil dari satu, titik yang tidak berpindah yaitu titik pada sumbu masukan, dan akibatnya pada titik tertinggi sebuah kurva",
 "Kedalaman": "Skala dibahas dengan faktor 2, setengah, dan 3 pada parabola dan garis, sedangkan faktor yang bergantung pada masukan dinyatakan bukan skala dan tidak digambar di subbab ini",
 "Istilah dan definisi": "Skala tegak adalah perkalian seluruh keluaran dengan satu faktor tetap, dan jarak tegak tiap titik ke sumbu masukan pada kurva hasil adalah faktor itu dikalikan jarak tegaknya pada kurva asal",
 "Notasi": "y = x² menjadi y = 2x²; titik (1, 1) berpindah ke (1, 2); titik (2, 4) berpindah ke (2, 8); titik (0, 0) tetap; y = 0,5x² memberi 0,5 pada x = 1 dan 2 pada x = 2",
 "Persamaan atau metode": "pertama ambil titik (1, 1) dan (2, 4) pada y = x², lalu kalikan koordinat kedua tiap titik dengan faktor 2 sehingga diperoleh (1, 2) dan (2, 8), kemudian tulis persamaan hasilnya sebagai y = 2x² dan periksa x = 2 memberi y = 8, selanjutnya catat bahwa titik potong sumbu (0, 0) tidak berpindah, dan simpulkan bahwa lebar kurva tetap sedangkan tingginya berlipat",
 "Asumsi dan batas": "Faktor skala berupa bilangan positif tetap yang sama untuk seluruh masukan, sedangkan perkalian dua fungsi yang berbeda aturan tidak dibahas di sini karena tuntas di: Bab 16 buku ini yang didefinisikan pada bab penjumlahan dan perkalian grafik titik demi titik",
 "Contoh penerapan": "Contoh pertama menerapkan faktor 2 pada y = x² yang berlaku untuk x real sehingga titik (2, 4) berpindah ke (2, 8); contoh kedua menerapkan faktor 0,5 pada y = x² yang berlaku untuk x real sehingga titik (2, 4) turun ke (2, 2) dan titik tertinggi sebuah lengkung yang tingginya 6 menjadi 3",
 "Kesalahan umum": "mengalikan masukan padahal yang dimaksud skala tegak sehingga lebar kurva ikut berubah tanpa disadari; menggeser titik potong sumbu masukan seolah-olah titik itu ikut menjauhi sumbu; menganggap faktor setengah menaikkan kurva karena angkanya tertulis sebagai pengali",
 "Keterkaitan": "Pergeseran tegak sebagai pemindahan kurva yang tidak mengubah tingginya dikerjakan di Bab 7 buku ini, sedangkan perkalian keluaran sebagai operasi aljabar pada sebuah fungsi diberikan di Buku 01 Bab 13",
},
"B": {
 "Tujuan": "Membedakan faktor yang lebih besar dari satu sebagai peregangan yang menjauhkan kurva dari sumbu masukan dan faktor yang lebih kecil dari satu sebagai pemapatan yang mendekatkannya, beserta cara membaca faktor dari ketinggian sebuah titik",
 "Cakupan": "Pembacaan kata meregang dan memampat pada arah tegak, pengaruh faktor pada titik tertinggi dan terendah, pembagian ketinggian dua titik padanan sebagai cara memperoleh faktor, dan faktor satu sebagai keadaan tanpa perubahan",
 "Kedalaman": "Faktor yang dibaca berupa bilangan positif sederhana yaitu 3, 2, setengah, dan seperempat, sedangkan faktor negatif diperlakukan sebagai gabungan skala dan pencerminan pada bab pencerminan",
 "Istilah dan definisi": "Peregangan tegak adalah skala tegak dengan faktor lebih besar dari satu yang memperbesar jarak tiap titik ke sumbu masukan, sedangkan pemapatan tegak adalah skala tegak dengan faktor positif lebih kecil dari satu yang memperkecil jarak itu",
 "Notasi": "y = 3x² memberi 3 pada x = 1 dan 12 pada x = 2; y = 0,25x² memberi 1 pada x = 2; faktor dari pasangan (2, 4) dan (2, 8) adalah 8 dibagi 4 = 2; faktor 1 membuat y = x² tidak berubah",
 "Persamaan atau metode": "pertama pilih satu titik padanan pada kedua kurva yaitu (2, 4) dan (2, 8), lalu bagi ketinggian hasil dengan ketinggian asal sehingga 8 dibagi 4 = 2, kemudian nyatakan faktor 2 sebagai peregangan karena lebih besar dari satu, selanjutnya periksa titik kedua yaitu (1, 1) menjadi (1, 2) yang memberi faktor yang sama, dan simpulkan bahwa satu faktor berlaku untuk seluruh titik kurva",
 "Asumsi dan batas": "Titik padanan yang dibandingkan berasal dari masukan yang sama dan kurva asal tidak bernilai nol pada titik itu, sedangkan pembacaan faktor dari dua gambar tanpa persamaan tidak dibahas di sini karena tuntas di: Subbab D di bab ini",
 "Contoh penerapan": "Contoh pertama membaca faktor 3 pada y = 3x² yang berlaku untuk x real dari pasangan (1, 1) dan (1, 3); contoh kedua membaca faktor 0,25 pada kurva yang melalui (2, 1) yang berlaku untuk x real padahal kurva asalnya melalui (2, 4), sehingga bentuknya dinyatakan memampat menjadi seperempat tinggi semula",
 "Kesalahan umum": "menentukan faktor dari selisih ketinggian dua titik padanan padahal faktor adalah hasil bagi ketinggiannya; menyatakan faktor setengah sebagai peregangan karena kurva hasil tampak lebih lebar di gambar; memakai titik yang nilai asalnya nol untuk menghitung faktor sehingga hasil baginya tidak tentu",
 "Keterkaitan": "Skala tegak sebagai perkalian keluaran pada tiap titik dikerjakan di Subbab A di bab ini, sedangkan gelombang sinus yang tingginya menjadi bahan penerapan skala ini diberikan di Buku 01 Bab 15",
},
"C": {
 "Tujuan": "Melatih menggambar hasil skala tegak dari sebuah grafik dasar dengan mengalikan ketinggian titik-titik kuncinya, lalu melukis bentuk yang lebarnya sama tetapi tingginya berubah melalui titik-titik hasil itu",
 "Cakupan": "Pemilihan titik kunci yang dihitung ulang yaitu titik tertinggi, titik terendah, dan titik sudut, pelukisan kurva hasil dengan titik potong sumbu yang tetap, dan pemeriksaan satu titik biasa dengan aturan hasil",
 "Kedalaman": "Pelukisan dikerjakan pada parabola, kurva nilai mutlak, dan satu gelombang, sedangkan titik kunci kurva yang tidak dikenal bentuknya dicari lebih dulu dengan tabel kecil sebelum diskalakan",
 "Istilah dan definisi": "Menggambar hasil skala tegak berarti menempatkan titik-titik kunci yang ketinggiannya sudah dikalikan faktor lalu menghubungkannya dengan bentuk yang sama seperti kurva asal pada arah mendatar",
 "Notasi": "kurva asal y = |x| melalui (2, 2); hasil y = 3|x| melalui (2, 6) dan (1, 3); titik sudut (0, 0) tetap; parabola y = x² − 4 bertitik terendah (0, −4) menjadi y = 2x² − 8 bertitik terendah (0, −8)",
 "Persamaan atau metode": "pertama tandai titik kunci kurva asal yaitu titik sudut (0, 0) dan titik (2, 2) pada y = |x|, lalu kalikan ketinggian tiap titik dengan 3 sehingga diperoleh (0, 0) dan (2, 6), kemudian lukis dua ruas dengan kemiringan 3 dan −3 menggantikan kemiringan 1 dan −1, selanjutnya uji titik (1, 3) dengan y = 3|x| sehingga 3(1) = 3, dan simpulkan bahwa gambar hasil lebih curam tanpa lebih lebar",
 "Asumsi dan batas": "Faktor skala positif dan bentuk kurva asal dikenal dari gambarnya, sedangkan pencerminan yang menyertai faktor negatif tidak dibahas di sini karena tuntas di: Bab 13 buku ini yang didefinisikan pada bab pencerminan dan nilai mutlak",
 "Contoh penerapan": "Contoh pertama menggambar y = 2x² − 8 yang berlaku untuk x real dari parabola y = x² − 4 dengan memindahkan titik terendah (0, −4) ke (0, −8) dan titik (2, 0) tetap pada sumbu; contoh kedua menggambar gelombang yang tingginya 4 menjadi tingginya 2 yang berlaku untuk x real dengan faktor setengah lalu memeriksa puncak barunya pada ketinggian 2",
 "Kesalahan umum": "mengalikan kedua koordinat tiap titik sehingga kurva hasil melebar sekaligus meninggi; membiarkan kemiringan ruas kurva nilai mutlak tidak berubah sesudah ketinggiannya dilipatkan; memindahkan titik potong sumbu masukan karena mengira seluruh titik wajib berpindah tempat",
 "Keterkaitan": "Menggambar grafik yang digeser tegak tanpa menghitung ulang titiknya dikerjakan di Bab 7 buku ini, sedangkan bentuk gelombang sinus yang tingginya diskalakan di sini diberikan di Buku 01 Bab 15",
},
"D": {
 "Tujuan": "Melatih membaca faktor skala tegak dari dua gambar yang diberikan dengan membandingkan ketinggian sebuah titik yang dikenali pada kedua gambar, lalu menyatakan persamaan hasilnya bila persamaan asal diketahui",
 "Cakupan": "Pemilihan titik yang tingginya bukan nol pada kedua gambar, pembagian kedua ketinggian itu sebagai faktor, pembedaan hasil skala dari hasil pergeseran yang juga meninggikan kurva, dan pemeriksaan dengan titik kedua",
 "Kedalaman": "Kedua gambar memakai skala sumbu yang sama dan bentuk mendatarnya berimpit, dan pembacaan dinyatakan bukan skala murni bila titik potong sumbu masukan kedua gambar tidak berimpit",
 "Istilah dan definisi": "Faktor terbaca adalah hasil bagi ketinggian sebuah titik pada gambar hasil dengan ketinggian titik padanannya pada gambar asal, dan faktor itu hanya sah disebut skala tegak bila titik potong sumbu kedua gambar berimpit",
 "Notasi": "gambar asal melalui (2, 4); gambar hasil melalui (2, 12); faktornya 12 dibagi 4 = 3; gambar lain melalui (1, −2) dan (1, −1) memberi faktor 0,5; titik potong sumbu keduanya (0, 0)",
 "Persamaan atau metode": "pertama kenali titik padanan (2, 4) dan (2, 12) pada kedua gambar, lalu bagi ketinggiannya sehingga 12 dibagi 4 = 3 sebagai faktor terbaca, kemudian periksa titik kedua yaitu (1, 1) dan (1, 3) yang memberi faktor yang sama, selanjutnya pastikan titik potong sumbunya berimpit di (0, 0), dan simpulkan bahwa perubahan itu adalah skala tegak dengan faktor 3 dan bukan pergeseran",
 "Asumsi dan batas": "Kedua gambar digambar pada skala yang sama dan titik padanannya berasal dari masukan yang sama, sedangkan penentuan skala sebuah sumbu dari dua titik bertanda tidak dibahas di sini karena tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik",
 "Contoh penerapan": "Contoh pertama membandingkan parabola yang melalui (2, 4) dan (2, 12) yang berlaku untuk x real dan membaca faktor 3; contoh kedua membandingkan kurva yang melalui (1, −2) dan (1, −1) yang berlaku untuk x real dan membaca faktor 0,5 sekaligus mencatat bahwa titik terendahnya tidak berpindah tempat secara mendatar",
 "Kesalahan umum": "menyatakan setiap kurva yang lebih tinggi sebagai hasil pergeseran naik tanpa memeriksa apakah titik potong sumbunya berpindah; menghitung faktor dari dua titik yang bukan padanan sehingga faktornya berubah menurut titik yang dipilih; memakai titik pada sumbu masukan yang ketinggiannya nol sebagai pembagi",
 "Keterkaitan": "Membaca besar pergeseran tegak dari dua gambar yang diberikan dikerjakan di Bab 7 buku ini, sedangkan pembacaan amplitudo sebuah gelombang dari gambarnya digarap di Buku 02 Bab 14 pada transformasi grafik trigonometri",
},
"E": {
 "Tujuan": "Menguji skala tegak dengan faktor nol yang meratakan seluruh kurva menjadi sumbu masukan itu sendiri, sehingga terlihat bahwa skala adalah perkalian dan bukan penambahan dan bahwa faktor nol menghapus seluruh informasi ketinggian",
 "Cakupan": "Hasil perkalian seluruh keluaran dengan nol, kurva datar pada ketinggian nol sebagai gambar hasilnya, hilangnya titik tertinggi dan terendah sebagai ciri kurva, dan perbandingan faktor nol dengan faktor positif yang sangat kecil",
 "Kedalaman": "Faktor nol dibahas sebagai kasus batas konseptual tanpa aturan pembagian oleh nol, sedangkan faktor negatif yang membalik kurva ke bawah sumbu diserahkan kepada bab pencerminan",
 "Istilah dan definisi": "Skala tegak berfaktor nol adalah perkalian seluruh keluaran dengan nol yang memetakan setiap titik kurva ke titik pada sumbu masukan dengan masukan yang sama, sehingga kurva hasil adalah sumbu masukan itu sendiri",
 "Notasi": "y = 0 dikali x² memberi y = 0 untuk setiap x; titik (2, 4) berpindah ke (2, 0); titik (−1, 1) berpindah ke (−1, 0); faktor 0,01 memberi y = 0,04 pada x = 2 sebagai pembanding yang tidak rata",
 "Persamaan atau metode": "pertama ambil tiga titik pada y = x² yaitu (−1, 1), (0, 0), dan (2, 4), lalu kalikan ketinggian tiap titik dengan 0 sehingga diperoleh (−1, 0), (0, 0), dan (2, 0), kemudian nyatakan kurva hasilnya sebagai y = 0 pada seluruh domain, selanjutnya bandingkan dengan faktor 0,01 yang memberi (2, 0,04) dan tidak meratakan kurva, dan simpulkan bahwa hanya faktor nol yang menghapus seluruh ketinggian",
 "Asumsi dan batas": "Faktor yang dibahas tidak negatif supaya arah kurva tidak berbalik, sedangkan skala tegak dengan faktor negatif sebagai gabungan skala dan pencerminan tidak dibahas di sini karena tuntas di: Bab 13 buku ini yang didefinisikan pada bab pencerminan dan nilai mutlak",
 "Contoh penerapan": "Contoh pertama menerapkan faktor 0 pada y = x² yang berlaku untuk x real dan memperoleh garis y = 0 dengan seluruh titiknya pada sumbu masukan; contoh kedua menerapkan faktor 0 pada gelombang yang terkurung antara −3 dan 3 yang berlaku untuk x real dan memperoleh kurva datar yang tidak lagi mempunyai puncak maupun lembah",
 "Kesalahan umum": "menyatakan kurva berfaktor nol tetap menyimpan bentuk asal dalam keadaan sangat pipih padahal seluruh ketinggiannya tepat nol; mencampur faktor nol dengan faktor sangat kecil yang masih menyisakan ketinggian terukur; mengira titik-titik hasil perkalian nol berkumpul di titik asal padahal masukan tiap titik tidak berubah",
 "Keterkaitan": "Faktor lebih dari satu sebagai peregangan dan kurang dari satu sebagai pemapatan dikerjakan di Subbab B di bab ini, sedangkan perkalian keluaran sebagai operasi aljabar yang mendasari faktor negatif diberikan di Buku 01 Bab 13",
},
},
10: {
"A": {
 "Tujuan": "Menetapkan bahwa mengalikan masukan dengan sebuah faktor memampatkan atau meregangkan kurva pada arah mendatar secara terbalik, karena keluaran lama kini dicapai pada masukan yang lebih kecil atau lebih besar dari semula",
 "Cakupan": "Pengaruh perkalian masukan pada koordinat pertama tiap titik, perbandingan terbalik antara faktor masukan dan lebar kurva, titik yang tidak berpindah yaitu titik pada sumbu keluaran, dan akibatnya pada jarak dua akar sebuah parabola",
 "Kedalaman": "Skala dibahas dengan faktor 2 dan setengah pada parabola dan gelombang, sedangkan gabungannya dengan pergeseran mendatar ditunda sampai urutan transformasi dibakukan pada bab berikutnya",
 "Istilah dan definisi": "Skala mendatar adalah perkalian seluruh masukan dengan satu faktor tetap sebelum aturan diterapkan, dan lebar kurva hasil adalah lebar kurva asal dibagi faktor itu sehingga faktor yang besar memampatkan kurva",
 "Notasi": "y = x² menjadi y = (2x)² = 4x²; titik (1, 1) berpindah ke (0,5, 1); titik (2, 4) berpindah ke (1, 4); y = (x/2)² memberi 1 pada x = 2 dan 4 pada x = 4; titik (0, 0) tetap",
 "Persamaan atau metode": "pertama ambil titik (2, 4) pada y = x² yang berasal dari masukan 2, lalu cari masukan pada aturan baru yang memberi keluaran 4 yaitu (2x)² = 4 sehingga x = 1, kemudian catat titik padanannya (1, 4) dengan masukan separuh semula, selanjutnya nyatakan lebar kurva menyusut menjadi separuhnya untuk faktor 2, dan simpulkan bahwa faktor masukan bekerja terbalik terhadap lebar",
 "Asumsi dan batas": "Faktor skala masukan berupa bilangan positif tetap, sedangkan periode sebuah gelombang sebagai akibat skala mendatar pada argumennya tidak dibahas di sini karena tuntas di: Bab 14 buku ini yang didefinisikan pada bab transformasi grafik trigonometri",
 "Contoh penerapan": "Contoh pertama menerapkan faktor 2 pada masukan y = x² yang berlaku untuk x real sehingga titik (2, 4) berpindah ke (1, 4) dan lebar parabola menjadi separuhnya; contoh kedua menerapkan faktor setengah pada masukan sebuah gelombang yang berlaku untuk x real sehingga jarak dua puncak yang semula 6 menjadi 12",
 "Kesalahan umum": "mengira faktor 2 pada masukan meregangkan kurva menjadi dua kali lebih lebar padahal keluaran lama dicapai pada masukan separuhnya; mengalikan keluaran bersama masukan sehingga kurva berubah pada kedua arah sekaligus; membiarkan titik pada sumbu keluaran berpindah menyamping padahal masukannya nol",
 "Keterkaitan": "Skala tegak sebagai perkalian keluaran yang bekerja searah dengan tingginya dikerjakan di Bab 9 buku ini, sedangkan perkalian masukan sebagai penggantian peubah pada sebuah aturan diberikan di Buku 01 Bab 13",
},
"B": {
 "Tujuan": "Menjelaskan alasan faktor dua pada masukan memampatkan lebar kurva menjadi separuhnya, yaitu karena setiap keluaran asal kini diperoleh dari masukan yang setengahnya sehingga seluruh kurva terlipat mendekati sumbu keluaran",
 "Cakupan": "Penelusuran satu keluaran tetap dari aturan asal ke aturan berskala, pembacaan jarak dua titik padanan ke sumbu keluaran, generalisasi bagi faktor berapa pun, dan pemeriksaan alasan itu dengan titik kedua yang lebih jauh",
 "Kedalaman": "Alasan diberikan melalui penelusuran titik dan bukan melalui definisi dilasi bidang, dan faktor yang ditelusuri adalah bilangan bulat 2 dan 3 supaya perbandingannya terbaca tanpa pecahan berantai",
 "Istilah dan definisi": "Lebar kurva pada satu ketinggian adalah jarak mendatar antara dua titik kurva yang tingginya sama, dan lebar itu pada kurva berskala mendatar adalah lebar asal dibagi faktor masukannya",
 "Notasi": "pada ketinggian 4 kurva y = x² memuat x = −2 dan x = 2 sehingga lebarnya 4; kurva y = (2x)² memuat x = −1 dan x = 1 sehingga lebarnya 2; pada ketinggian 9 lebar berubah dari 6 menjadi 3",
 "Persamaan atau metode": "pertama tetapkan satu ketinggian yaitu y = 4, lalu cari masukan asal dari x² = 4 sehingga x = −2 dan x = 2 dengan lebar 4, kemudian cari masukan baru dari (2x)² = 4 sehingga x = −1 dan x = 1 dengan lebar 2, selanjutnya bagi kedua lebar itu yaitu 2 dibagi 4 = 0,5, dan simpulkan bahwa faktor 2 pada masukan membagi lebar dengan 2",
 "Asumsi dan batas": "Kurva yang ditelusuri simetris terhadap sumbu keluaran sehingga lebarnya terbaca dari dua akar, sedangkan penentuan lebar kurva yang tidak simetris tidak dibahas di sini karena tuntas di: Bab 6 buku ini pada simetri grafik",
 "Contoh penerapan": "Contoh pertama menelusuri ketinggian 9 pada y = x² dan y = (2x)² yang berlaku untuk x real dan menemukan lebar 6 menyusut menjadi 3; contoh kedua menelusuri gelombang yang puncaknya berjarak 8 pada aturan asal yang berlaku untuk x real dan menemukan jarak 4 sesudah masukannya dikalikan 2",
 "Kesalahan umum": "menjelaskan pemapatan dengan mengatakan kurva ditarik ke samping padahal yang terjadi adalah keluaran lama dicapai lebih awal; membandingkan lebar pada dua ketinggian yang berbeda sehingga perbandingannya tidak sah; menyimpulkan faktor membagi lebar hanya dari satu titik tanpa memeriksa lebar pada ketinggian lain",
 "Keterkaitan": "Alasan arah pergeseran mendatar berlawanan dengan tanda tertulisnya dikerjakan di Bab 8 buku ini dengan cara penelusuran yang sama, sedangkan jarak antar-puncak sebuah gelombang sebagai lebar yang terukur digarap di Buku 02 Bab 17 pada pembacaan grafik berosilasi",
},
"C": {
 "Tujuan": "Melatih menggambar hasil skala mendatar dari sebuah grafik dasar dengan membagi atau mengalikan masukan titik-titik kuncinya menurut faktor, lalu melukis kurva yang tingginya sama tetapi lebarnya berubah",
 "Cakupan": "Pemindahan titik kunci pada arah mendatar yaitu akar, titik awal, dan letak puncak, pelukisan kurva hasil dengan ketinggian titik kunci yang tidak berubah, perubahan domain yang terbaca dari titik awal hasil, dan pemeriksaan satu titik uji",
 "Kedalaman": "Pelukisan dikerjakan pada parabola, kurva akar, dan gelombang dengan faktor 2 dan setengah, sedangkan titik kunci yang letaknya tidak bulat dibaca dari gambar asal dengan ketelitian kalibrasi bab awal",
 "Istilah dan definisi": "Menggambar hasil skala mendatar berarti menempatkan titik-titik kunci yang masukannya sudah dibagi faktor lalu menghubungkannya dengan bentuk yang ketinggiannya sama seperti kurva asal",
 "Notasi": "kurva asal y = akar(x) melalui (4, 2) dan (9, 3); hasil y = akar(2x) melalui (2, 2) dan (4,5, 3); parabola y = x² − 4 berakar −2 dan 2 menjadi y = (2x)² − 4 berakar −1 dan 1 dengan titik terendah tetap (0, −4)",
 "Persamaan atau metode": "pertama tandai akar kurva asal yaitu x = −2 dan x = 2 pada y = x² − 4, lalu bagi tiap masukan dengan faktor 2 sehingga akarnya menjadi −1 dan 1, kemudian lukis parabola dengan titik terendah tetap (0, −4) melalui akar baru itu, selanjutnya uji titik (1, 0) dan titik (0,5, −3) dengan y = (2x)² − 4, dan simpulkan bahwa kurva menyempit tanpa berubah tingginya",
 "Asumsi dan batas": "Faktor skala masukan positif dan bentuk kurva asal dikenal, sedangkan gabungan skala mendatar dengan pergeseran mendatar digarap tersendiri sebagai penerapan urutan baku transformasi dan tidak ada materi yang didelegasikan di subbab ini",
 "Contoh penerapan": "Contoh pertama menggambar y = akar(2x) yang berlaku untuk x ≥ 0 dari kurva y = akar(x) dengan memindahkan titik (4, 2) ke (2, 2); contoh kedua menggambar gelombang yang jarak puncaknya 6 menjadi 12 yang berlaku untuk x real dengan faktor setengah pada masukan lalu memeriksa puncak ketiga tetap pada ketinggian yang sama",
 "Kesalahan umum": "mengalikan ketinggian titik kunci bersama masukannya sehingga kurva hasil berubah pada kedua arah; membiarkan akar kurva pada tempat semula padahal lebar kurva sudah berubah; menggambar kurva hasil lebih lebar untuk faktor yang lebih besar dari satu karena mengikuti kebiasaan skala tegak",
 "Keterkaitan": "Menggambar hasil skala tegak dari sebuah grafik dasar dikerjakan di Bab 9 buku ini sebagai bandingan arah perubahan bentuknya, sedangkan bentuk kurva akar yang menjadi contoh pertama diberikan di Buku 01 Bab 17",
},
"D": {
 "Tujuan": "Melatih membedakan skala mendatar dari skala tegak pada satu gambar hasil, yaitu dengan memeriksa apakah yang berubah adalah lebar kurva pada ketinggian tetap atau tinggi kurva pada masukan tetap",
 "Cakupan": "Dua pertanyaan pemeriksa yaitu nilai pada masukan tetap dan masukan pada nilai tetap, keadaan ketika kedua skala dipakai bersamaan, dan penulisan faktor masing-masing arah dari dua pasang titik padanan",
 "Kedalaman": "Pembedaan dilakukan pada parabola dan gelombang yang kedua gambarnya tersedia, sedangkan gambar hasil yang sekaligus bergeser dinyatakan belum dapat diputuskan faktornya sebelum titik kuncinya ditempatkan",
 "Istilah dan definisi": "Skala tegak terbaca dari perubahan ketinggian pada masukan yang sama, sedangkan skala mendatar terbaca dari perubahan masukan pada ketinggian yang sama, dan kedua pembacaan itu tidak dapat saling menggantikan",
 "Notasi": "kurva asal melalui (2, 4); hasil skala tegak melalui (2, 8); hasil skala mendatar melalui (1, 4); gabungan kedua skala melalui (1, 8); pada ketinggian 4 masukan berubah dari 2 menjadi 1 untuk skala mendatar faktor 2",
 "Persamaan atau metode": "pertama periksa ketinggian pada masukan tetap x = 2 yaitu 4 menjadi 8 sehingga faktor tegaknya 8 dibagi 4 = 2, lalu periksa masukan pada ketinggian tetap y = 4 yaitu 2 menjadi 1 sehingga faktor mendatarnya 2 dibagi 1 = 2, kemudian nyatakan kedua faktor itu secara terpisah, selanjutnya uji titik gabungan (1, 8) dengan y = 2(2x)², dan simpulkan bahwa satu gambar hasil dapat memuat dua faktor yang berbeda arah",
 "Asumsi dan batas": "Gambar asal dan gambar hasil digambar pada skala sumbu yang sama, sedangkan nilai fungsi trigonometri dalam radian yang menjadi dasar pembacaan sebuah gelombang tidak dibahas di sini karena tuntas di: Buku 01 Bab 15",
 "Contoh penerapan": "Contoh pertama membedakan parabola melalui (2, 8) yang berlaku untuk x real sebagai skala tegak faktor 2 dari parabola asal yang melalui (2, 4); contoh kedua membedakan gelombang yang jarak puncaknya berubah dari 8 menjadi 4 yang berlaku untuk x real sebagai skala mendatar faktor 2 karena ketinggian puncaknya tetap 3",
 "Kesalahan umum": "menyatakan satu faktor saja untuk gambar yang berubah tinggi dan lebarnya sekaligus; memeriksa perubahan tinggi pada dua masukan yang berbeda sehingga faktor tegak yang terbaca tercampur pergeseran; menganggap kurva yang menyempit otomatis juga memampat tingginya",
 "Keterkaitan": "Periode sebagai akibat skala mendatar pada argumen gelombang yang didefinisikan pada Bab 14 buku ini menjadi penerapan utama pembedaan ini, sedangkan perkalian keluaran sebagai operasi yang dibandingkan di sini diberikan di Buku 01 Bab 13",
},
"E": {
 "Tujuan": "Menguji skala mendatar dengan faktor negatif yang ternyata bukan skala murni, melainkan gabungan pemapatan dengan pencerminan terhadap sumbu keluaran karena tanda masukan yang berbalik menukar sisi kiri dan kanan kurva",
 "Cakupan": "Hasil faktor −2 pada masukan sebuah parabola simetris yang tampak tidak berubah, kurva tidak simetris yang sisi kirinya tertukar dengan sisi kanan, dan pemisahan faktor negatif menjadi nilai mutlaknya untuk lebar dan tanda negatifnya untuk cermin",
 "Kedalaman": "Faktor negatif dibahas sebagai pintu masuk bab pencerminan tanpa menurunkan seluruh aturan pencerminan, dan kurva yang diuji adalah kurva akar serta parabola yang bergeser dari sumbu keluaran",
 "Istilah dan definisi": "Skala mendatar berfaktor negatif adalah penggantian masukan dengan negatif faktor kali masukan, dan hasilnya sama dengan kurva yang lebarnya dibagi nilai mutlak faktor itu lalu dicerminkan terhadap sumbu keluaran",
 "Notasi": "y = (−2x)² = 4x² berimpit dengan y = (2x)² karena kuadrat menghapus tandanya; y = akar(−x) berdomain x ≤ 0 sebagai cermin y = akar(x); titik (4, 2) pada kurva asal berpindah ke (−4, 2)",
 "Persamaan atau metode": "pertama terapkan faktor −2 pada kurva simetris y = x² sehingga y = (−2x)² = 4x² dan gambarnya sama dengan faktor 2, lalu terapkan faktor −1 pada y = akar(x) sehingga diperoleh y = akar(−x) berdomain x ≤ 0, kemudian bandingkan titik (4, 2) yang berpindah ke (−4, 2) dengan ketinggian tetap, selanjutnya pisahkan faktor −2 menjadi lebar separuhnya dan cermin terhadap sumbu keluaran, dan simpulkan bahwa tanda negatif pada masukan selalu berarti pencerminan",
 "Asumsi dan batas": "Kurva asal yang tidak simetris dipakai untuk memperlihatkan tertukarnya sisi, sedangkan aturan lengkap pencerminan terhadap kedua sumbu digarap tersendiri pada bab pencerminan dan nilai mutlak dan tidak ada materi yang didelegasikan di subbab ini",
 "Contoh penerapan": "Contoh pertama menerapkan faktor −1 pada y = akar(x) yang berlaku untuk x ≤ 0 sesudah dicerminkan dan memperoleh cabang yang membuka ke kiri dengan titik ( −4, 2); contoh kedua menerapkan faktor −2 pada parabola yang titik terendahnya (1, 0) yang berlaku untuk x real sehingga titik terendahnya berpindah ke (−0,5, 0) dan lebarnya menjadi separuh",
 "Kesalahan umum": "menyatakan faktor negatif pada masukan hanya memampatkan kurva tanpa menukar sisi kiri dan kanannya; menyimpulkan faktor −2 dan faktor 2 selalu sama karena keduanya berimpit pada parabola simetris; membiarkan domain kurva akar tetap x ≥ 0 sesudah masukannya diganti negatifnya",
 "Keterkaitan": "Pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan yang didefinisikan pada Bab 13 buku ini, sedangkan sifat genap sebuah fungsi yang menjelaskan mengapa parabola tidak berubah oleh faktor negatif diberikan di Buku 01 Bab 14",
},
},
}
