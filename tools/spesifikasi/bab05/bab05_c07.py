# -*- coding: utf-8 -*-
"""bab05_c07.py — Bab 7 Buku 05: Aplikasi Optimasi dalam Geometri: Luas dan Volume."""

from _umum import bab, s
from bab05.bab05_x_a3 import A3_C7

BAB = bab(
    "Aplikasi Optimasi dalam Geometri: Luas dan Volume",
    "Bab ini menerapkan mesin Bab 4 sampai Bab 6 pada masalah geometri yang paling sering "
    "muncul di buku ajar: memaksimalkan luas pada keliling tetap dan meminimalkan bahan pada "
    "volume tetap. Penekanannya penerjemahan keadaan geometris menjadi fungsi satu peubah "
    "beserta selang yang benar, bukan penurunan rumus geometri dasarnya.",
    s(
        "Memaksimalkan luas persegi panjang dengan keliling tetap",
        "Pembaca mampu membuktikan bahwa persegi panjang berkeliling tetap mencapai luas "
        "terbesar ketika berbentuk persegi, dan menghitung luas terbesar itu.",
        [
            "Penyusunan L(x) = x(P/2 − x) dari keliling P yang diberikan",
            "Penetapan selang 0 < x < P/2 dan alasan bentuk selang itu terbuka",
            "Penetapan x = P/4 sebagai pemberi luas terbesar beserta nilai P²/16",
        ],
        "Keliling persegi panjang dengan panjang p dan lebar l adalah 2p + 2l = P, sehingga "
        "l = P/2 − p. Luasnya L(p) = p(P/2 − p) dengan 0 < p < P/2.",
        "Pertama tulis kendala keliling dan nyatakan lebar sebagai fungsi panjang, lalu susun "
        "fungsi luas satu peubah, kemudian turunkan dan selesaikan L′(p) = 0, misalnya P = 40 "
        "memberi L(p) = p(20 − p) sehingga L′(p) = 20 − 2p dan p = 10.",
        "Contoh: keliling 40 cm memberi luas terbesar L(10) = 10 × 10 = 100 cm² ketika panjang "
        "sama dengan lebar, yaitu persegi. Latihan: tentukan ukuran persegi panjang berkeliling "
        "60 m yang luasnya terbesar beserta luasnya.",
        "Bentuk yang dibuktikan hanya persegi panjang; segi banyak lain dengan keliling tetap "
        "tidak dibahas karena memerlukan peubah lebih dari satu, dan bukti bahwa persegi "
        "mengalahkan semua segi banyak diserahkan ke pembahasan isoperimetrik di luar rumpun "
        "ini.",
        "Hasil ini menerapkan prosedur Bab 4 pada fungsi kuadrat sederhana dan menjadi pola "
        "untuk Subbab B sampai E, sementara rumus keliling dan luas dipakai dari Buku 01 Bab 9.",
        "Menuliskan panjang dan lebar sebagai dua peubah bebas lalu mencari turunan parsial, "
        "padahal soal ini dapat diselesaikan dengan satu peubah setelah kendala dipakai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 contoh luas persegi panjang berkeliling tetap.",
    ),
    s(
        "Kotak tanpa tutup bervolume terbesar dari selembar karton",
        "Pembaca mampu menentukan ukuran potongan sudut yang membuat kotak tanpa tutup "
        "bervolume terbesar, beserta alasan mengapa jawabannya masuk akal secara geometris.",
        [
            "Penyusunan V(x) = x(s − 2x)² dari karton bersisi s",
            "Penetapan selang 0 < x < s/2 sebagai batas potongan yang masih mungkin",
            "Penyelesaian V′(x) = (s − 2x)(s − 6x) = 0 dan pemilihan x = s/6",
        ],
        "Kotak tanpa tutup dari karton bersisi s dengan potongan sudut x cm mempunyai volume "
        "V(x) = x(s − 2x)² dengan 0 < x < s/2. Volume terbesar dicapai pada x = s/6 dan "
        "besarnya 2s³/27.",
        "Pertama tuliskan dimensi alas s − 2x dan tinggi x, lalu susun fungsi volume, kemudian "
        "turunkan dengan aturan hasil kali sehingga V′(x) = (s − 2x)(s − 6x), lalu pilih akar "
        "yang masuk selang, misalnya s = 12 cm memberi x = 2 cm.",
        "Contoh: karton 12 cm × 12 cm menghasilkan kotak terbesar bila sudutnya dipotong 2 cm, "
        "dengan volume V(2) = 2 × 8² = 128 cm³. Latihan: tentukan ukuran potongan yang "
        "memaksimumkan volume kotak dari karton 18 cm × 18 cm beserta volumenya.",
        "Pembahasan berhenti pada karton persegi dengan potongan sudut persegi; karton persegi "
        "panjang dan potongan berbentuk lain diselesaikan dengan pola penyusunan yang sama pada "
        "Subbab D.",
        "Subbab ini memakai aturan hasil kali Buku 04 Bab 3 dan prosedur Bab 4, dan menjadi "
        "contoh baku yang dipakai lagi pada Bab 13 tentang desain kemasan.",
        "Memilih akar x = s/2 yang membuat alas berukuran nol, sehingga volumenya nol dan "
        "bukan maksimum.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 contoh kotak dari "
        "karton.",
    ),
    s(
        "Tabung bervolume tetap dengan bahan paling sedikit",
        "Pembaca mampu menentukan jari-jari dan tinggi tabung tertutup bervolume tetap yang "
        "meminimumkan luas permukaannya, dan menyatakan hubungan tinggi terhadap jari-jari "
        "pada keadaan optimum.",
        [
            "Penyusunan A(r) = 2πr² + 2V/r dari volume V yang tetap",
            "Penurunan A′(r) = 4πr − 2V/r² dan penyelesaian r³ = V/(2π)",
            "Hubungan h = 2r pada keadaan optimum dan pemeriksaan dengan uji turunan kedua",
        ],
        "Tabung tertutup berjari-jari r dan tinggi h bervolume V = πr²h, sehingga h = V/(πr²). "
        "Luas permukaannya A(r) = 2πr² + 2V/r. Keadaan optimum terjadi ketika h = 2r.",
        "Pertama nyatakan tinggi dari volume, lalu susun luas permukaan sebagai fungsi r, "
        "kemudian turunkan dan selesaikan A′(r) = 0, lalu periksa A″(r) > 0, misalnya "
        "V = 1.000 cm³ memberi r³ = 1000/(2π) sehingga r ≈ 5,42 cm dan h ≈ 10,84 cm.",
        "Contoh: tabung bervolume 1.000 cm³ paling hemat bahan ketika r ≈ 5,42 cm dan "
        "h ≈ 10,84 cm, yaitu tinggi dua kali jari-jari. Latihan: tentukan perbandingan tinggi "
        "terhadap jari-jari tabung tanpa tutup bervolume tetap yang meminimumkan bahannya.",
        "Yang digarap hanya tabung tegak berpenampang lingkaran; bentuk lain seperti kerucut "
        "dan kotak bersisi banyak diserahkan ke Bab 13, dan penurunan rumus luas permukaan "
        "tabung dipakai dari Buku 01 Bab 9.",
        "Subbab ini melengkapi pasangan masalah geometri klasik bersama Subbab B, dan menjadi "
        "rujukan pada Bab 12 ketika efisiensi alat pemanas dibahas.",
        "Menurunkan A(r) tanpa menyatakan h sebagai fungsi r lebih dahulu, sehingga turunannya "
        "masih memuat dua peubah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 contoh tabung bervolume tetap.",
    ),
    s(
        "Memilih bentuk wadah: kotak terbuka, kotak tertutup, dan silinder",
        "Pembaca mampu membandingkan bahan yang dibutuhkan beberapa bentuk wadah bervolume sama "
        "dan menyimpulkan bentuk mana yang paling hemat beserta alasan matematisnya.",
        [
            "Penyusunan fungsi bahan untuk kotak tertutup bervolume V, yaitu A(s) = 2s² + 4V/s",
            "Penyusunan fungsi bahan untuk silinder tertutup, yaitu A(r) = 2πr² + 2V/r",
            "Perbandingan angka bahan pada volume yang sama, misalnya V = 1.000 cm³",
        ],
        "Perbandingan bentuk wadah adalah perbandingan nilai minimum fungsi bahan masing-masing "
        "bentuk pada volume yang sama. Bentuk yang memberi nilai terkecil disebut paling hemat "
        "bahan untuk volume itu.",
        "Pertama susun fungsi bahan tiap bentuk, lalu cari nilai minimum masing-masing, kemudian "
        "bandingkan angkanya dan sebutkan bentuk pemenangnya, misalnya kotak tertutup "
        "bervolume 1.000 cm³ optimum pada sisi 10 cm dengan bahan 600 cm².",
        "Contoh: pada volume 1.000 cm³, kotak tertutup beraturan memerlukan 600 cm² bahan, "
        "sedangkan silinder tertutup optimum memerlukan sekitar 554 cm², sehingga silinder lebih "
        "hemat. Latihan: ulangi perbandingan untuk volume 500 cm³ dan sebutkan bentuk paling "
        "hemat.",
        "Perbandingan dibatasi pada tiga bentuk beraturan dengan tebal bahan yang dianggap "
        "seragam; biaya sambungan, ketebalan, dan bentuk tak beraturan menjadi isi Bab 13, "
        "sedangkan pembuktian bahwa bola paling hemat diserahkan ke cabang Geometri.",
        "Subbab ini memerlukan dua penyelesaian Subbab B dan C sekaligus, dan menjadi contoh "
        "awal penalaran perbandingan yang dipakai lagi pada Bab 19.",
        "Membandingkan nilai fungsi pada titik kritis tanpa memastikan kedua bentuk memang "
        "berada pada optimumnya masing-masing, sehingga perbandingannya tidak setara.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah terapan "
        "perbandingan wadah.",
    ),
    s(
        "Kasus batas: volume tetap yang tidak dapat dipenuhi bentuk yang diminta",
        "Pembaca mampu mengenali keadaan ketika kendala geometris membuat daerah layak kosong "
        "atau jawaban optimum jatuh di batas, lalu menyatakan kesimpulannya dengan benar.",
        [
            "Contoh tabung bervolume 1.000 cm³ yang tingginya dibatasi maksimum 10 cm",
            "Perhitungan jari-jari minimum yang masih memenuhi batas tinggi itu",
            "Kesimpulan bahwa jawaban berpindah dari titik kritis ke batas kendala",
        ],
        "Daerah layak kosong adalah keadaan ketika tidak ada ukuran yang memenuhi semua kendala "
        "sekaligus. Jawaban di batas kendala terjadi ketika titik kritis optimum jatuh di luar "
        "daerah layak sehingga nilai terbaik diambil di batas.",
        "Pertama tulis seluruh kendala sebagai pertidaksamaan, lalu periksa apakah titik kritis "
        "optimum memenuhinya, kemudian bila tidak, nilai terbaik dicari di batas kendala itu, "
        "misalnya h ≤ 10 cm pada V = 1.000 cm³ memaksa r ≥ √(1000/(10π)) ≈ 5,64 cm.",
        "Contoh: tabung bervolume 1.000 cm³ dengan tinggi paling banyak 10 cm tidak dapat "
        "memakai r ≈ 5,42 cm karena tingginya menjadi 10,84 cm, sehingga jawaban optimum "
        "berpindah ke r ≈ 5,64 cm dengan h = 10 cm. Latihan: tentukan ukuran tabung "
        "bervolume 500 cm³ bertinggi paling banyak 8 cm yang paling hemat bahan.",
        "Penanganan di sini memakai pemeriksaan langsung pada batas; penanganan kendala secara "
        "sistematis dengan fungsi bantu baru menjadi isi Bab 14 dan Bab 15 buku ini.",
        "Subbab ini menutup Bab 7 dan memberi alasan mengapa Bab 14 dan Bab 15 diperlukan, "
        "yaitu kendala yang tidak lagi dapat dihapus dengan substitusi sederhana.",
        "Mengabaikan batas kendala karena titik kritis sudah ditemukan, sehingga jawaban yang "
        "dilaporkan tidak dapat dibuat secara nyata.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 9 optimasi dengan kendala ketaksamaan pada batas daerah layak.",
    ),
    A3_C7,
)
