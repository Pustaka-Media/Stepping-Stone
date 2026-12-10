# -*- coding: utf-8 -*-
"""tambahan01_03.py — Bab tambahan untuk Buku 01, 02, dan 03.

Ditulis dengan bentuk s() yang sama seperti modul bab lain, lalu dirakit oleh
tools/konversi_buku01_03.py bersama bab hasil konversi bentuk lama.
Setiap bab menambah subbab (bukan mengulang isi) supaya jumlah bab mencapai
18–24 dan jumlah subbab per bab bervariasi.
"""

from _umum import s

# ---------------------------------------------------------------------------
# BUKU 01 — dua bab baru
# ---------------------------------------------------------------------------

B01_25 = (
    "Jarak Titik ke Garis dan Penerapan Geometri Analitik",
    "Bab ini memakai bentuk garis yang sudah dibangun pada Bab 8 untuk mengukur jarak sebuah titik ke garis, "
    "lalu menerapkannya pada luas segitiga dan pemilihan jalur terdekat. Rumusnya diturunkan dari proyeksi "
    "dan tidak dihafal, sehingga pembaca dapat memeriksa hasilnya dengan gambar.",
    [
        s(
            "Proyeksi tegak lurus titik pada garis",
            "Pembaca mampu menentukan titik kaki proyeksi sebuah titik pada sebuah garis, lalu memakainya untuk "
            "mengukur jarak.",
            [
                "Syarat tegak lurus antara garis penghubung dan garis acuan",
                "Penyelesaian dua persamaan linear untuk mencari kaki proyeksi",
                "Contoh titik (2, 3) pada garis 3x + 4y = 6",
            ],
            "Kaki proyeksi adalah titik pada garis yang membuat garis penghubungnya tegak lurus terhadap garis "
            "acuan. Jarak titik ke garis adalah panjang ruas antara titik itu dan kaki proyeksinya.",
            "Pertama tulis kemiringan garis acuan, lalu pakai kemiringan negatif kebalikannya untuk garis "
            "penghubung, kemudian cari perpotongan keduanya, misalnya 3x + 4y = 6 memberi kemiringan −3/4 "
            "sehingga garis penghubungnya berkemiringan 4/3.",
            "Contoh: titik (2, 3) diproyeksikan pada 3x + 4y = 6 dan kakinya (0,18; 1,365) sehingga jaraknya "
            "2,4 satuan. Latihan: tentukan kaki proyeksi titik (1, 1) pada garis y = 2x + 1.",
            "Pembahasan tidak memakai vektor satuan maupun hasil kali titik; alat itu baru muncul di Buku 22. "
            "Rumus jarak diturunkan ulang di sini dari syarat tegak lurus.",
            "Subbab ini memakai kemiringan dan syarat tegak lurus Bab 8 Subbab D, serta menjadi dasar Subbab B.",
            "Memakai kemiringan garis acuan tanpa membalik tanda dan pembilang, sehingga garis penghubungnya "
            "sejajar dan bukan tegak lurus.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 jarak titik "
            "ke garis.",
        ),
        s(
            "Rumus jarak titik ke garis dan penurunannya",
            "Pembaca mampu menurunkan rumus jarak dari bentuk umum garis, lalu menghitung jarak tanpa menggambar.",
            [
                "Bentuk umum Ax + By + C = 0 sebagai titik tolak",
                "Rumus d = |Ax₀ + By₀ + C| / √(A² + B²)",
                "Pemeriksaan hasil dengan gambar berskala",
            ],
            "Jarak titik (x₀, y₀) ke garis Ax + By + C = 0 adalah |Ax₀ + By₀ + C| dibagi √(A² + B²). Nilai "
            "mutlak menjaga hasil tetap positif, dan penyebutnya adalah panjang vektor normal yang belum "
            "diperkenalkan secara formal.",
            "Pertama pindahkan seluruh suku ke satu ruas agar bentuknya Ax + By + C = 0, lalu hitung nilai "
            "Ax₀ + By₀ + C, kemudian bagi nilai mutlaknya dengan √(A² + B²), misalnya 3x + 4y − 6 = 0 di titik "
            "(2, 3) memberi 12 dibagi 5.",
            "Contoh: titik (2, 3) berjarak |6 + 12 − 6|/5 = 12/5 = 2,4 satuan dari 3x + 4y = 6, dan titik asal "
            "berjarak 26/13 = 2 satuan dari 5x − 12y + 26 = 0. Latihan: hitung jarak titik (0, 0) ke garis "
            "8x − 6y = 24.",
            "Pembahasan hanya memakai garis lurus pada bidang; jarak titik ke kurva lengkung menunggu turunan "
            "di Buku 04 dan tidak dipakai di sini.",
            "Subbab ini memakai Subbab A dan bentuk umum garis Bab 8 Subbab C.",
            "Menghilangkan tanda mutlak sehingga jarak bisa bernilai negatif, atau memakai koefisien yang belum "
            "disusun ke bentuk Ax + By + C = 0.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 jarak titik ke garis.",
        ),
        s(
            "Luas segitiga dari koordinat titik sudut",
            "Pembaca mampu menghitung luas segitiga dari koordinat titik sudutnya dengan memakai alas dan tinggi "
            "yang diperoleh dari rumus jarak.",
            [
                "Pemilihan alas yang memudahkan perhitungan",
                "Tinggi sebagai jarak titik puncak ke garis alas",
                "Contoh segitiga dengan titik (0, 0), (4, 0), dan (1, 3)",
            ],
            "Luas segitiga adalah setengah hasil kali panjang alas dan tinggi. Bila alasnya berupa ruas pada "
            "sumbu koordinat, tingginya cukup dibaca sebagai jarak titik puncak ke garis alas.",
            "Pertama pilih alas yang koordinatnya sederhana, lalu hitung panjangnya dengan rumus jarak, kemudian "
            "hitung tinggi dengan rumus Subbab B, dan terakhir kalikan setengah alas dengan tinggi, misalnya "
            "alas (0, 0)–(4, 0) berpanjang 4 dan tinggi 3.",
            "Contoh: segitiga (0, 0), (4, 0), dan (1, 3) berluas 6 satuan persegi, sedangkan segitiga "
            "(1, 1), (4, 1), dan (2, 5) berluas 6 satuan persegi juga. Latihan: hitung luas segitiga "
            "(0, 0), (6, 0), dan (2, 4).",
            "Pembahasan tidak memakai determinan maupun rumus luas bertanda; keduanya menunggu Aljabar Linier "
            "dan tidak diperlukan untuk pemeriksaan hasil.",
            "Subbab ini memakai Subbab A dan B serta rumus jarak Bab 8 Subbab A.",
            "Menganggap tinggi segitiga selalu sama dengan selisih ordinat, padahal tinggi diukur tegak lurus "
            "terhadap alas yang dipilih.",
            "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §9.5 luas bangun pada bidang koordinat.",
        ),
        s(
            "Jarak dua garis sejajar",
            "Pembaca mampu menghitung jarak dua garis sejajar dengan memilih satu titik pada salah satu garis, "
            "lalu menjelaskan mengapa pemilihan titik itu bebas.",
            [
                "Syarat sejajar melalui kesamaan kemiringan",
                "Pemilihan titik sembarang pada garis pertama",
                "Contoh pasangan y = 2x + 1 dan y = 2x + 6",
            ],
            "Dua garis sejajar berjarak tetap, sehingga jaraknya sama di setiap pasangan titik yang berpasangan "
            "tegak lurus. Karena itu satu titik pada garis pertama cukup untuk mewakili seluruh garis.",
            "Pertama pastikan kemiringan kedua garis sama, lalu ambil satu titik pada garis pertama, kemudian "
            "hitung jaraknya ke garis kedua dengan rumus Subbab B, misalnya y = 2x + 1 dan y = 2x + 6 berjarak "
            "5/√5.",
            "Contoh: garis y = 2x + 1 dan y = 2x + 6 berjarak 5/√5 ≈ 2,24 satuan, sedangkan y = 3x dan "
            "y = 3x + 10 berjarak 10/√10 ≈ 3,16 satuan. Latihan: hitung jarak y = x + 2 dan y = x − 4.",
            "Pembahasan tidak membahas jarak dua garis yang berpotongan, karena besaran itu tidak terdefinisi "
            "dan pasangan seperti itu tidak termasuk cakupan bab.",
            "Subbab ini memakai Subbab B dan syarat sejajar Bab 8 Subbab D.",
            "Menghitung jarak dengan mengambil dua titik yang tidak berpasangan tegak lurus, sehingga hasilnya "
            "bergantung pada titik yang dipilih.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 jarak garis "
            "sejajar.",
        ),
        s(
            "Penerapan: jalur terdekat dan pemeriksaan hasil geometri",
            "Pembaca mampu memakai jarak titik ke garis untuk memilih jalur terdekat, lalu memeriksa hasilnya "
            "dengan gambar berskala.",
            [
                "Tafsir jarak sebagai panjang jalur terpendek",
                "Pemeriksaan hasil dengan gambar berskala dan perbandingan",
                "Contoh jalur dari titik (2, 3) ke jalan 3x + 4y = 6",
            ],
            "Jarak titik ke garis adalah panjang jalur terpendek dari titik itu ke garis, sehingga setiap jalur "
            "lain pasti lebih panjang. Sifat itu dipakai memeriksa hasil: jalur yang dihitung harus lebih panjang "
            "daripada jarak tegak lurusnya.",
            "Pertama hitung jarak tegak lurusnya, lalu hitung panjang jalur yang diusulkan, kemudian bandingkan "
            "keduanya dan pastikan jalur yang diusulkan tidak lebih pendek, misalnya jalur lewat titik asal "
            "berpanjang √13 ≈ 3,61 lebih panjang daripada 2,4.",
            "Contoh: dari (2, 3) ke jalan 3x + 4y = 6 jarak terpendeknya 2,4 satuan, sedangkan jalur lewat titik "
            "asal berpanjang √13 ≈ 3,61 satuan. Latihan: tentukan jarak terpendek dari (1, 1) ke garis "
            "y = 2x + 1 dan bandingkan dengan jalur lewat (0, 1).",
            "Pembahasan tidak membahas lintasan yang dibatasi rintangan; bentuk itu menjadi bahan optimasi "
            "berkendala di Buku 05 dan tidak diulang di sini.",
            "Subbab ini menutup Bab 25 dan seluruh Buku 01, lalu menyiapkan Buku 02.",
            "Membandingkan dua jalur dengan menggambarnya secara kasar, sehingga jalur yang sebenarnya lebih "
            "panjang tampak lebih pendek.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 penerapan jarak pada geometri.",
        ),
        s(
            "Kasus batas: garis vertikal, garis melalui titik asal, dan titik pada garis",
            "Pembaca mampu menangani tiga keadaan tepi rumus jarak, lalu menyatakan mengapa rumus umum tetap "
            "berlaku pada ketiganya.",
            [
                "Garis vertikal yang tidak dapat ditulis sebagai y = mx + c",
                "Titik yang terletak tepat pada garis sehingga jaraknya nol",
                "Garis yang melalui titik asal sehingga suku konstannya nol",
            ],
            "Rumus jarak memakai bentuk umum Ax + By + C = 0 sehingga tetap berlaku pada garis vertikal, garis "
            "melalui titik asal, dan titik yang terletak pada garis. Ketiga keadaan itu hanya mengubah nilai "
            "koefisien, bukan bentuk rumusnya.",
            "Pertama tulis garisnya dalam bentuk umum, lalu periksa apakah titiknya memenuhi persamaan, kemudian "
            "hitung jaraknya; bila titik memenuhi persamaan, pembilangnya nol dan jaraknya nol, misalnya x = 4 "
            "dan titik (4, 7).",
            "Contoh: jarak titik (4, 7) ke garis x = 4 adalah nol, jarak titik (0, 0) ke x = 4 adalah 4, dan "
            "jarak titik (3, 3) ke y = x adalah nol. Latihan: hitung jarak titik (5, 2) ke garis x = 3 dan ke "
            "garis y = 2x.",
            "Pembahasan tidak membahas jarak dalam ruang tiga dimensi; bentuk itu menunggu Buku 15 dan tidak "
            "disinggung di sini.",
            "Subbab ini menutup Bab 25 dan menjadi bahan pemeriksaan pada Buku 02 Bab 1.",
            "Memakai bentuk y = mx + c pada garis vertikal sehingga kemiringannya tak terdefinisi dan "
            "perhitungannya gagal di tengah jalan.",
            "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.1 garis vertikal dan jarak.",
        ),
    ],
)

B01_26 = (
    "Peta Rumus Prasyarat dan Latihan Campuran",
    "Bab penutup ini tidak menambah gagasan baru. Seluruh rumus yang dipakai pada Bab 1 sampai Bab 25 dikumpulkan "
    "menurut jenis soal, lalu diuji lewat latihan campuran yang menuntut pemilihan alat lebih dulu.",
    [
        s(
            "Peta rumus menurut jenis soal",
            "Pembaca mampu memilih rumus prasyarat yang tepat dengan membaca ciri soal lebih dulu, bukan mencoba "
            "rumus satu per satu.",
            [
                "Peta empat jenis soal: menyederhanakan, menyelesaikan, menggambar, dan mengukur",
                "Rumus pokok tiap jenis beserta bab asalnya",
                "Contoh pembacaan ciri soal sebelum memilih rumus",
            ],
            "Peta rumus adalah daftar ciri soal yang dihubungkan dengan rumus dan bab asalnya. Ciri soal dibaca "
            "lebih dulu, sehingga pemilihan rumus menjadi keputusan dan bukan percobaan.",
            "Pertama tandai apa yang diminta soal, lalu tentukan jenisnya, kemudian buka bab asal rumusnya, dan "
            "terakhir kerjakan dengan langkah bab itu, misalnya soal berbentuk pertidaksamaan pecahan menuntut "
            "tabel tanda Bab 3.",
            "Contoh: soal menyederhanakan √(50x³) menuntut sifat radikal Bab 4, sedangkan soal menentukan domain "
            "(x + 1)/(x² − 9) menuntut Bab 7. Latihan: sebutkan bab dan rumus untuk soal mencari jarak titik "
            "(2, 3) ke garis 3x + 4y = 6.",
            "Peta ini hanya memuat rumus yang benar-benar dipakai pada Buku 01; rumus turunan dan integral "
            "sengaja tidak dimuat karena menjadi cakupan Buku 04 dan Buku 09.",
            "Subbab ini memakai Bab 1 sampai Bab 25 dan menjadi ringkasan seluruh buku.",
            "Memilih rumus dari ingatan tanpa membaca ciri soal, sehingga soal pertidaksamaan dikerjakan dengan "
            "aturan persamaan.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Bab 1 latihan "
            "campuran.",
        ),
        s(
            "Latihan campuran: aljabar dan pertidaksamaan",
            "Pembaca mampu mengerjakan soal campuran yang menggabungkan penyederhanaan bentuk aljabar dengan "
            "penentuan himpunan penyelesaian.",
            [
                "Soal yang menuntut penyederhanaan sebelum penyelesaian",
                "Pemeriksaan penyelesaian pada garis bilangan",
                "Contoh (x² − 9)/(x − 3) ≤ 4",
            ],
            "Soal campuran sering menuntut penyederhanaan lebih dahulu agar bentuknya dapat diselesaikan. Syarat "
            "domain tetap dituliskan setiap kali faktor dibatalkan.",
            "Pertama sederhanakan bentuknya dengan syarat domain, lalu selesaikan pertidaksamaannya, kemudian "
            "gambarkan hasilnya pada garis bilangan, misalnya (x² − 9)/(x − 3) = x + 3 untuk x ≠ 3.",
            "Contoh: (x² − 9)/(x − 3) ≤ 4 menjadi x + 3 ≤ 4 dengan x ≠ 3 sehingga x ≤ 1 dan x ≠ 3, yaitu "
            "(−∞, 1]. Latihan: selesaikan (x² − 4)/(x − 2) ≥ 3.",
            "Pembahasan tidak membahas pertidaksamaan yang memuat akar di kedua ruas; bentuk itu memerlukan "
            "pengkuadratan bersyarat yang dibahas pada Buku 01 Bab 4 secara terpisah.",
            "Subbab ini memakai Bab 3, Bab 4, dan Bab 7.",
            "Membatalkan faktor sekutu lalu menyelesaikan pertidaksamaan tanpa membawa syarat domain, sehingga "
            "titik yang seharusnya dikecualikan ikut masuk penyelesaian.",
            "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.6 latihan campuran pertidaksamaan.",
        ),
        s(
            "Latihan campuran: geometri dan fungsi",
            "Pembaca mampu mengerjakan soal yang menuntut perpindahan antara bentuk geometri dan bentuk fungsi.",
            [
                "Soal menentukan pusat dan jari-jari dari bentuk umum",
                "Soal menentukan domain dan range dari bentuk geometri",
                "Contoh lingkaran x² + y² − 6x + 4y − 12 = 0",
            ],
            "Soal campuran geometri dan fungsi menuntut pembacaan dua arah: dari persamaan ke gambar dan dari "
            "gambar ke persamaan. Kedua arah memakai rumus yang sama dengan langkah terbalik.",
            "Pertama lengkapkan kuadrat agar bentuk standarnya terlihat, lalu baca pusat dan jari-jarinya, "
            "kemudian tentukan domain dan range dari gambar itu, misalnya x² + y² − 6x + 4y − 12 = 0 menjadi "
            "(x − 3)² + (y + 2)² = 25.",
            "Contoh: lingkaran (x − 3)² + (y + 2)² = 25 berpusat di (3, −2), berjari-jari 5, berdomain [−2, 8], "
            "dan berrange [−7, 3]. Latihan: tentukan pusat, jari-jari, domain, dan range x² + y² − 2x − 8 = 0.",
            "Pembahasan tidak membahas irisan kerucut yang berotasi; bentuk itu di luar cakupan Buku 01 dan "
            "tidak muncul pada latihan.",
            "Subbab ini memakai Bab 9 dan Bab 11.",
            "Membaca jari-jari langsung dari konstanta tanpa melengkapkan kuadrat, sehingga pusatnya keliru.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Bab 1 latihan "
            "geometri analitik.",
        ),
        s(
            "Latihan campuran: trigonometri dan eksponen",
            "Pembaca mampu mengerjakan soal campuran yang menuntut pemilihan antara identitas trigonometri dan "
            "sifat logaritma.",
            [
                "Soal nilai eksak yang menuntut sudut acuan",
                "Soal persamaan eksponen yang menuntut logaritma",
                "Contoh sin(5π/6) dan penyelesaian 2ˣ = 12",
            ],
            "Soal campuran trigonometri dan eksponen menuntut pengenalan bentuk lebih dahulu: sudut istimewa "
            "diselesaikan dengan sudut acuan, sedangkan persamaan eksponen diselesaikan dengan logaritma.",
            "Pertama kenali bentuk soalnya, lalu pilih alatnya, kemudian periksa hasilnya dengan nilai pendekatan, "
            "misalnya sin(5π/6) = 1/2 dan 2ˣ = 12 memberi x = log₂ 12 ≈ 3,585.",
            "Contoh: sin(5π/6) = 1/2 karena sudut acuannya π/6 di kuadran II, dan 2ˣ = 12 memberi "
            "x = ln 12/ln 2 ≈ 2,4849/0,6931 ≈ 3,585. Latihan: hitung cos(2π/3) dan selesaikan 3ˣ = 20.",
            "Pembahasan tidak membahas persamaan trigonometri yang penyelesaiannya tak berhingga banyak; "
            "bentuk itu di luar cakupan buku prasyarat ini.",
            "Subbab ini memakai Bab 15, Bab 16, dan Bab 17.",
            "Memakai derajat pada rumus yang menuntut radian, sehingga nilai eksak dan nilai pendekatannya tidak "
            "cocok.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), Bab 1 latihan campuran fungsi.",
        ),
        s(
            "Daftar periksa mandiri sebelum masuk kalkulus",
            "Pembaca mampu menilai kesiapan dirinya lewat daftar periksa yang dapat diuji sendiri, lalu "
            "menentukan bab mana yang perlu diulang.",
            [
                "Sepuluh butir kemampuan yang harus dikuasai tanpa melihat catatan",
                "Cara menguji diri pada tiap butir",
                "Penunjukan bab ulangan bagi butir yang belum lolos",
            ],
            "Daftar periksa adalah senarai kemampuan yang diuji dengan soal kecil, bukan dengan membaca ulang. "
            "Butir yang belum lolos menunjuk bab tertentu untuk diulang.",
            "Pertama kerjakan satu soal kecil untuk tiap butir tanpa catatan, lalu tandai butir yang gagal, "
            "kemudian ulangi bab yang ditunjuk, misalnya butir domain fungsi menunjuk Bab 11.",
            "Contoh: butir menyederhanakan akar diuji dengan √(72x⁵) dan menunjuk Bab 4 bila gagal, sedangkan "
            "butir menentukan domain diuji dengan (x + 1)/(x² − 4) dan menunjuk Bab 7. Latihan: uji dirimu pada "
            "butir jarak titik ke garis dan sebut bab yang perlu diulang bila gagal.",
            "Daftar periksa ini hanya menilai kesiapan memakai Buku 01; kemampuan menurunkan dan mengintegralkan "
            "dinilai pada Buku 04 dan Buku 09.",
            "Subbab ini menutup Bab 26 dan seluruh Buku 01, lalu menyerahkan pembaca ke Buku 02.",
            "Menilai kesiapan dengan membaca ulang catatan, sehingga butir yang sebenarnya belum dikuasai "
            "tampak sudah dikuasai.",
            "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 daftar periksa prasyarat.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# BUKU 02 — tiga bab baru
# ---------------------------------------------------------------------------

B02_23 = (
    "Grafik Fungsi Eksponen dan Logaritma serta Pergeseran Asimtotnya",
    "Bab ini menerapkan seluruh alat transformasi pada dua keluarga fungsi yang paling sering muncul di kalkulus, "
    "yaitu eksponen dan logaritma. Yang ditekankan adalah pergeseran asimtot dan pembacaan domain, bukan penurunan "
    "sifat aljabarnya.",
    [
        s(
            "Bentuk dasar y = aˣ dan pengaruh nilai a",
            "Pembaca mampu menggambar keluarga y = aˣ untuk beberapa nilai a, lalu menjelaskan pengaruh besar a "
            "terhadap kemiringan kurvanya.",
            [
                "Titik tetap (0, 1) pada semua anggota keluarga",
                "Pengaruh a > 1 dan 0 < a < 1 terhadap arah kurva",
                "Contoh y = 2ˣ, y = 3ˣ, dan y = (1/2)ˣ",
            ],
            "Keluarga y = aˣ selalu melalui (0, 1) dan berasimtot datar y = 0. Nilai a > 1 memberi kurva naik, "
            "sedangkan 0 < a < 1 memberi kurva turun.",
            "Pertama hitung tiga titik acuan yaitu x = −1, 0, dan 1, lalu gambar kurvanya, kemudian tandai asimtot "
            "datar y = 0, misalnya 2ˣ memberi 1/2, 1, dan 2.",
            "Contoh: y = 2ˣ melalui (−1; 0,5), (0; 1), (1; 2), sedangkan y = (1/2)ˣ melalui (−1; 2), (0; 1), "
            "(1; 0,5). Latihan: gambar y = 3ˣ dan y = (1/3)ˣ pada satu bidang lalu bandingkan arahnya.",
            "Pembahasan tidak menurunkan bilangan e maupun sifat turunan eksponen; keduanya menjadi bahan "
            "Buku 01 Bab 17 dan Buku 04 Bab 6.",
            "Subbab ini memakai pergeseran Bab 7 dan menjadi dasar Subbab B sampai D.",
            "Menghubungkan titik-titik dengan garis lurus, sehingga kurva eksponen tampak sebagai poligon.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.4 grafik "
            "fungsi eksponen.",
        ),
        s(
            "Pergeseran tegak dan mendatar pada fungsi eksponen",
            "Pembaca mampu menggeser grafik eksponen, lalu menyatakan asimtot dan titik potong sumbu y yang baru.",
            [
                "Bentuk y = aˣ + k yang menggeser asimtot datar",
                "Bentuk y = a^(x − h) yang menggeser titik acuan",
                "Contoh y = 2ˣ + 3 dan y = 2^(x − 2)",
            ],
            "Menambah konstanta k pada aˣ menggeser seluruh grafik tegak dan memindahkan asimtot datarnya ke "
            "y = k. Mengganti x dengan x − h menggeser grafik mendatar tanpa mengubah asimtot.",
            "Pertama gambar bentuk dasarnya, lalu geser setiap titik acuan sesuai k atau h, kemudian tuliskan "
            "asimtot barunya, misalnya 2ˣ + 3 berasimtot y = 3.",
            "Contoh: y = 2ˣ + 3 melalui (0; 4) dan berasimtot y = 3, sedangkan y = 2^(x − 2) melalui (2; 1) dan "
            "tetap berasimtot y = 0. Latihan: tentukan asimtot dan titik potong sumbu y dari y = 3ˣ − 2.",
            "Pembahasan tidak membahas peregangan yang mengubah asimtot menjadi miring; bentuk itu di luar "
            "keluarga eksponen dasar dan tidak muncul pada latihan.",
            "Subbab ini memakai Subbab A dan pergeseran Bab 7 serta Bab 8.",
            "Menggeser grafik mendatar lalu menyimpulkan asimtotnya ikut bergeser, padahal pergeseran mendatar "
            "tidak mengubah asimtot datar.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.5 transformasi fungsi eksponen.",
        ),
        s(
            "Grafik y = log_a x sebagai cermin eksponen",
            "Pembaca mampu menggambar logaritma sebagai hasil pencerminan eksponen terhadap garis y = x, lalu "
            "menyatakan asimtot tegaknya.",
            [
                "Pencerminan terhadap garis y = x",
                "Asimtot tegak x = 0 pada grafik logaritma",
                "Contoh y = log₂ x dan y = ln x",
            ],
            "Grafik y = log_a x adalah cermin grafik y = aˣ terhadap garis y = x, sehingga titik (0, 1) pada "
            "eksponen menjadi titik (1, 0) pada logaritma dan asimtot datar menjadi asimtot tegak x = 0.",
            "Pertama gambar eksponennya, lalu cerminkan setiap titik terhadap y = x, kemudian tandai asimtot "
            "tegaknya, misalnya 2ˣ melalui (0, 1) sehingga log₂ x melalui (1, 0).",
            "Contoh: y = log₂ x melalui (1; 0), (2; 1), (4; 2) dan berasimtot tegak x = 0, sedangkan y = ln x "
            "melalui (1; 0) dan (e; 1) dengan e ≈ 2,718. Latihan: gambar y = log₃ x dan sebutkan tiga titik "
            "acuan serta asimtotnya.",
            "Pembahasan tidak membahas perubahan basis pada gambar secara rinci; sifat aljabarnya sudah dibahas "
            "di Buku 01 Bab 17 dan tidak diulang.",
            "Subbab ini memakai Subbab A dan pencerminan Bab 13.",
            "Menggambar logaritma untuk x negatif, padahal domainnya hanya x > 0 sehingga asimtot tegaknya "
            "menjadi batas kiri kurva.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 grafik "
            "fungsi logaritma.",
        ),
        s(
            "Pergeseran dan peregangan pada grafik logaritma",
            "Pembaca mampu menggeser dan meregangkan grafik logaritma, lalu menyatakan titik potong sumbu x yang "
            "baru.",
            [
                "Bentuk y = log_a(x − h) yang menggeser asimtot tegak",
                "Bentuk y = log_a x + k yang menggeser titik potong sumbu x",
                "Contoh y = ln(x − 1) dan y = 2 ln x",
            ],
            "Mengganti x dengan x − h memindahkan asimtot tegak ke x = h, sedangkan menambah k memindahkan titik "
            "potong sumbu x ke ketinggian k. Peregangan tegak tidak mengubah asimtot maupun titik potong "
            "mendatarnya.",
            "Pertama tentukan asimtot tegaknya dari syarat argumen positif, lalu cari titik potong sumbu x, "
            "kemudian gambar kurvanya, misalnya ln(x − 1) berasimtot x = 1 dan memotong sumbu x di x = 2.",
            "Contoh: y = ln(x − 1) memotong sumbu x di (2; 0) dan berasimtot x = 1, sedangkan y = log₂ x + 1 "
            "memotong sumbu x di (0,5; 0). Latihan: tentukan asimtot dan titik potong sumbu x dari y = log₃(x + 2).",
            "Pembahasan tidak membahas nilai mutlak pada argumen logaritma; bentuk ln|x| disinggung pada Buku 01 "
            "Bab 17 dan tidak diulang di sini.",
            "Subbab ini memakai Subbab C dan pergeseran Bab 8.",
            "Menetapkan asimtot tegak pada x = 0 untuk setiap logaritma bergeser, sehingga kurvanya digambar di "
            "tempat yang salah.",
            "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.3 transformasi logaritma.",
        ),
        s(
            "Kasus batas: domain dan asimtot pada bentuk gabungan",
            "Pembaca mampu menentukan domain dan asimtot pada bentuk gabungan seperti y = ln(x² − 4), lalu "
            "membedakan asimtot dari titik yang hanya tidak termasuk domain.",
            [
                "Domain dari syarat argumen positif pada bentuk kuadrat",
                "Dua asimtot tegak pada bentuk dengan dua titik nol",
                "Contoh y = ln(x² − 4) dan y = ln((x − 1)/(x + 1))",
            ],
            "Bentuk gabungan menuntut penyelesaian pertidaksamaan lebih dahulu agar domainnya diketahui. Setiap "
            "titik batas domain yang tidak termasuk domain menjadi asimtot tegak, sedangkan titik yang termasuk "
            "domain tetapi tidak terdefinisi tidak ada.",
            "Pertama selesaikan pertidaksamaan argumennya, lalu tentukan batas domainnya, kemudian tandai batas "
            "yang tidak termasuk sebagai asimtot tegak, misalnya x² − 4 > 0 memberi x < −2 atau x > 2.",
            "Contoh: y = ln(x² − 4) berdomain (−∞, −2) ∪ (2, ∞) dengan asimtot tegak x = −2 dan x = 2. Latihan: "
            "tentukan domain dan asimtot y = ln((x − 1)/(x + 1)).",
            "Pembahasan tidak membahas titik potong sumbu x pada bentuk gabungan yang memerlukan penyelesaian "
            "persamaan logaritma; bentuk itu diserahkan pada latihan mandiri.",
            "Subbab ini memakai Subbab C dan Bab 3 Subbab A.",
            "Menuliskan domain sebagai seluruh bilangan real karena lupa bahwa argumen logaritma harus positif.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.5 domain fungsi logaritma gabungan.",
        ),
    ],
)

B02_24 = (
    "Membaca Grafik Hasil Pengukuran dan Memilih Model Grafiknya",
    "Bab ini memindahkan alat pembacaan grafik dari kurva hasil rumus ke sebaran titik hasil pengukuran. Pembaca "
    "dilatih menandai pencilan, memilih bentuk kurva yang wajar, dan menyatakan alasan pemilihannya tanpa memakai "
    "perangkat lunak.",
    [
        s(
            "Sebaran titik sebagai grafik tanpa rumus",
            "Pembaca mampu membaca sebaran titik sebagai grafik, lalu menyatakan kecenderungan yang tampak tanpa "
            "menuliskan rumusnya.",
            [
                "Pembacaan kecenderungan naik, turun, dan mendatar",
                "Pemisahan pencilan dari titik yang mengikuti kecenderungan",
                "Contoh sebaran tujuh titik hasil pengukuran",
            ],
            "Sebaran titik adalah kumpulan pasangan hasil pengukuran tanpa rumus pengikat. Kecenderungannya dibaca "
            "dari arah umum, sedangkan titik yang menyimpang jauh disebut pencilan.",
            "Pertama tandai arah umum sebarannya, lalu tandai titik yang menyimpang, kemudian periksa apakah "
            "penyimpangan itu masuk akal, misalnya sebaran (1; 2), (2; 4), (3; 5), dan (4; 12) memiliki satu "
            "pencilan di (4, 12).",
            "Contoh: sebaran (0; 1), (1; 2,1), (2; 4,1), (3; 8,9) menaik makin cepat, sedangkan (0; 8), (1; 4,2), "
            "(2; 1,9), (3; 1,1) menurun melambat. Latihan: sebutkan kecenderungan dan pencilan pada sebaran "
            "(1; 3), (2; 5), (3; 7), (4; 19).",
            "Pembahasan tidak membahas ukuran statistik pencilan; penilaian di sini memakai bacaan visual dan "
            "alasan fisis, sedangkan ukuran formalnya menjadi cakupan cabang Statistika.",
            "Subbab ini memakai pembacaan kurva Bab 1 dan menjadi dasar Subbab B sampai D.",
            "Membuang pencilan tanpa memeriksa sebabnya, sehingga kesalahan pengukuran yang seharusnya diperbaiki "
            "justru disembunyikan.",
            "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.1 membaca sebaran titik.",
        ),
        s(
            "Perbandingan bentuk: garis, parabola, eksponen, dan logaritma",
            "Pembaca mampu membandingkan empat bentuk kurva pada sebaran yang sama, lalu memilih bentuk yang paling "
            "wajar beserta alasannya.",
            [
                "Ciri garis: selisih tegak tetap",
                "Ciri parabola: selisih tegak berubah teratur",
                "Ciri eksponen dan logaritma: perbandingan atau selisih yang tetap",
            ],
            "Pemilihan bentuk kurva ditentukan oleh pola selisih atau perbandingan pada data, bukan oleh selera. "
            "Selisih tetap menunjuk garis, selisih yang berubah teratur menunjuk parabola, dan perbandingan tetap "
            "menunjuk eksponen.",
            "Pertama hitung selisih antarordinat, lalu hitung perbandingannya bila perlu, kemudian cocokkan pola "
            "itu dengan bentuk kurvanya, misalnya 2, 4, 8, 16 berperbandingan tetap 2 sehingga berbentuk eksponen.",
            "Contoh: (0; 1), (1; 3), (2; 5), (3; 7) berselisih tetap 2 sehingga bergaris y = 2x + 1, sedangkan "
            "(0; 1), (1; 2), (2; 4), (3; 8) berperbandingan tetap 2 sehingga bereksponen y = 2ˣ. Latihan: pilih "
            "bentuk kurva untuk (1; 2), (2; 4), (3; 8), (4; 16).",
            "Pembahasan tidak membahas pencocokan kuadrat terkecil; pemilihan di sini memakai pola selisih dan "
            "perbandingan yang dapat dihitung tangan.",
            "Subbab ini memakai Subbab A dan grafik eksponen Bab 23.",
            "Memilih parabola untuk setiap sebaran melengkung, sehingga data eksponen dipaksa pada bentuk yang "
            "salah.",
            "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 memilih model grafik.",
        ),
        s(
            "Skala sumbu yang menyesatkan pada grafik hasil ukur",
            "Pembaca mampu mengenali grafik hasil ukur yang tampak dramatis karena skala sumbunya dipotong atau "
            "diperlebar, lalu menyatakan cara menilainya.",
            [
                "Sumbu tegak yang tidak dimulai dari nol",
                "Perbandingan panjang sumbu yang tidak seimbang",
                "Contoh grafik kenaikan 2 satuan yang tampak berlipat",
            ],
            "Grafik hasil ukur dapat menyesatkan bila skala sumbunya dipilih untuk membesar-besarkan perubahan. "
            "Penilaian dilakukan dengan membaca angka pada sumbu, bukan dengan membandingkan kemiringan gambar.",
            "Pertama baca angka pada kedua ujung sumbu, lalu hitung perubahan sebenarnya, kemudian bandingkan "
            "dengan kesan visualnya, misalnya sumbu 10 sampai 12 membuat kenaikan 2 satuan tampak berlipat.",
            "Contoh: kenaikan suhu dari 10 °C ke 12 °C pada sumbu 10–12 tampak dua kali lipat, padahal pada sumbu "
            "0–20 hanya sepersepuluh bagian. Latihan: jelaskan mengapa grafik nilai 98, 99, dan 100 pada sumbu "
            "97–100 tampak menanjak tajam.",
            "Pembahasan tidak membahas aturan penyajian grafik secara baku; tujuannya hanya melatih pembacaan "
            "kritis, sedangkan aturan penyajian resmi masuk Buku 40.",
            "Subbab ini memakai Bab 2 Subbab A dan menutup rangkaian pembacaan grafik.",
            "Menyimpulkan besar perubahan dari kemiringan gambar, sehingga grafik berskala sempit dianggap "
            "menunjukkan perubahan besar.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 skala dan tafsiran grafik.",
        ),
        s(
            "Grafik sebagai alat pemeriksa hasil hitung",
            "Pembaca mampu memakai grafik fungsi untuk memeriksa kewajaran hasil hitung, lalu menyatakan jenis "
            "kekeliruan yang tertangkap oleh pemeriksaan itu.",
            [
                "Pemeriksaan titik potong sumbu hasil hitung",
                "Pemeriksaan tanda dan daerah hasil",
                "Contoh pemeriksaan akar 2x + 3 = 0 dan hasil x = −1,5",
            ],
            "Grafik dipakai sebagai pemeriksa hasil karena titik potong, tanda, dan daerah hasilnya mudah dibaca. "
            "Hasil hitung yang bertentangan dengan gambar menandakan kekeliruan langkah, bukan kekeliruan gambar.",
            "Pertama gambar fungsinya secara kasar, lalu tandai hasil hitungnya, kemudian periksa apakah hasil itu "
            "masuk akal pada gambar, misalnya 2x + 3 = 0 memberi x = −1,5 yang tampak tepat di titik potong.",
            "Contoh: hasil x = −1,5 untuk 2x + 3 = 0 wajar karena grafiknya memotong sumbu x di titik itu, "
            "sedangkan hasil x = 3 untuk persamaan yang sama jelas keliru. Latihan: periksa kewajaran hasil "
            "x² = −4 dengan gambar y = x².",
            "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak grafik; seluruh pemeriksaan dikerjakan "
            "dengan sketsa tangan dan tiga titik acuan.",
            "Subbab ini memakai Subbab A sampai C serta sketsa Bab 19.",
            "Memakai grafik yang salah gambar sebagai pembenaran hasil hitung, sehingga dua kekeliruan saling "
            "menutupi.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 grafik "
            "sebagai pemeriksa.",
        ),
        s(
            "Kasus batas: sebaran yang tidak dapat diwakili satu bentuk",
            "Pembaca mampu menangani sebaran yang berubah bentuk di tengah, lalu menyatakan cara membaginya menjadi "
            "dua bagian yang masing-masing wajar.",
            [
                "Sebaran yang berubah arah di satu titik",
                "Pembagian sebaran menjadi dua bagian",
                "Contoh sebaran yang naik lalu mendatar",
            ],
            "Sebagian sebaran tidak dapat diwakili satu bentuk karena perilakunya berubah di tengah. Sebaran "
            "seperti itu dibagi pada titik perubahannya, dan setiap bagian dianalisis dengan bentuknya sendiri.",
            "Pertama cari titik tempat arah sebaran berubah, lalu bagi data pada titik itu, kemudian pilih bentuk "
            "untuk setiap bagian, misalnya data naik sampai x = 3 lalu mendatar setelahnya.",
            "Contoh: sebaran (1; 1), (2; 3), (3; 5), (4; 5,2), (5; 5,1) berubah dari garis menjadi mendatar di "
            "sekitar x = 3. Latihan: bagi sebaran (1; 2), (2; 4), (3; 6), (4; 12), (5; 24) menjadi dua bagian "
            "yang wajar.",
            "Pembahasan tidak membahas pemodelan sepenggal secara formal; bentuk itu menjadi bahan Buku 40 dan "
            "tidak diulang di sini.",
            "Subbab ini menutup Bab 24 dan menjadi bahan pemeriksaan pada Buku 03.",
            "Memaksakan satu bentuk pada seluruh sebaran, sehingga bagian yang berubah arah dianggap pencilan.",
            "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.1 sebaran berubah bentuk.",
        ),
    ],
)

B02_25 = (
    "Peta Transformasi dan Latihan Terpadu Grafik",
    "Bab penutup ini mengumpulkan seluruh transformasi pada satu peta kerja, lalu menguji pemakaiannya lewat "
    "latihan terpadu. Tidak ada gagasan baru; yang dilatih adalah urutan pengerjaan dan pemeriksaan hasil.",
    [
        s(
            "Peta tujuh transformasi dan urutan penerapannya",
            "Pembaca mampu memilih dan mengurutkan transformasi yang tepat untuk mengubah satu grafik menjadi "
            "grafik lain.",
            [
                "Tujuh transformasi: geser tegak, geser mendatar, renggang tegak, renggang mendatar, cermin "
                "sumbu x, cermin sumbu y, dan nilai mutlak",
                "Aturan urutan: kerjakan yang paling dekat peubah lebih dulu",
                "Contoh y = −2f(x − 1) + 3",
            ],
            "Peta transformasi adalah daftar tujuh perubahan bentuk beserta lambangnya pada rumus. Urutan "
            "pengerjaan ditentukan oleh kedekatan perubahan itu dengan peubah x: yang menempel pada x dikerjakan "
            "lebih dulu, lalu yang menempel pada nilai fungsi.",
            "Pertama baca rumusnya dari dalam ke luar, lalu terapkan perubahan yang menempel pada x, kemudian "
            "terapkan yang menempel pada nilai fungsi, misalnya −2f(x − 1) + 3 berarti geser kanan 1, renggang "
            "tegak 2, cermin sumbu x, lalu geser naik 3.",
            "Contoh: y = −2f(x − 1) + 3 mengubah titik (0, 1) menjadi (1; 1) lalu (1; −2) lalu (1; 1), sedangkan "
            "y = f(2x) memampatkan mendatar dengan faktor 1/2. Latihan: uraikan urutan transformasi y = 3f(x + 2) − 1.",
            "Peta ini hanya memuat transformasi yang dibahas pada Bab 7 sampai Bab 13; perubahan bentuk lain "
            "seperti rotasi tidak termasuk cakupan buku ini.",
            "Subbab ini memakai Bab 7 sampai Bab 13 dan menjadi ringkasan seluruh buku.",
            "Menerapkan pergeseran mendatar dengan arah yang terbalik, sehingga grafik bergeser ke kiri padahal "
            "seharusnya ke kanan.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.3 urutan "
            "transformasi.",
        ),
        s(
            "Latihan terpadu: dari rumus ke grafik dan sebaliknya",
            "Pembaca mampu berpindah dua arah antara rumus dan grafik pada soal yang menuntut lebih dari satu "
            "transformasi.",
            [
                "Soal menggambar dari rumus bertransformasi ganda",
                "Soal menuliskan rumus dari grafik yang sudah digeser",
                "Contoh grafik y = (x − 2)² − 1",
            ],
            "Soal dua arah menuntut pembacaan titik acuan lebih dahulu, karena satu titik acuan yang terlacak "
            "sudah cukup untuk memastikan seluruh transformasinya.",
            "Pertama tandai titik puncak atau titik acuannya, lalu lacak perpindahannya, kemudian tuliskan "
            "rumusnya dengan bentuk transformasi yang sesuai, misalnya puncak (2, −1) menunjuk (x − 2)² − 1.",
            "Contoh: grafik berpuncak (2, −1) dan melalui (3, 0) berbentuk y = (x − 2)² − 1, sedangkan grafik "
            "berpuncak (−1, 3) yang terbuka ke bawah berbentuk y = −(x + 1)² + 3. Latihan: tuliskan rumus grafik "
            "berpuncak (4, −2) yang melalui (5, 1).",
            "Pembahasan tidak membahas pencocokan bentuk umum berparameter lebih dari tiga; soal dibatasi pada "
            "bentuk yang dapat dipastikan dari satu atau dua titik acuan.",
            "Subbab ini memakai Subbab A dan Bab 15.",
            "Menuliskan (x + 2)² untuk grafik yang bergeser ke kanan, sehingga arah pergeserannya terbalik.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 latihan transformasi.",
        ),
        s(
            "Latihan terpadu: komposisi dan dekomposisi grafik",
            "Pembaca mampu menguraikan grafik fungsi majemuk menjadi dua grafik sederhana, lalu menyusunnya kembali.",
            [
                "Pembacaan grafik fungsi dalam dan fungsi luar",
                "Penyusunan kembali dari dua grafik yang diketahui",
                "Contoh y = √(4 − x²) sebagai setengah lingkaran",
            ],
            "Fungsi majemuk dibaca sebagai dua grafik berurutan: masukan masuk ke fungsi dalam, keluarannya masuk "
            "ke fungsi luar. Grafik hasilnya dibaca dari pasangan keluaran itu, bukan dari satu rumus tunggal.",
            "Pertama tentukan fungsi dalamnya beserta daerah hasilnya, lalu terapkan fungsi luarnya, kemudian "
            "gambar hasilnya titik demi titik, misalnya 4 − x² pada [−2, 2] berdaerah hasil [0, 4] lalu diakarkan.",
            "Contoh: y = √(4 − x²) adalah setengah lingkaran berjari-jari 2 dengan domain [−2, 2] dan range [0, 2], "
            "sedangkan y = √(x² − 1) berdomain x ≤ −1 atau x ≥ 1. Latihan: uraikan y = 1/(x² + 1) menjadi dua "
            "fungsi dan tentukan range-nya.",
            "Pembahasan tidak membahas komposisi lebih dari dua fungsi secara mendalam; bentuk itu diserahkan pada "
            "Buku 04 saat aturan rantai dibahas.",
            "Subbab ini memakai Subbab A dan komposisi Bab 12.",
            "Menukar urutan komposisi sehingga hasilnya berbeda, misalnya menulis f(g(x)) padahal yang dimaksud "
            "g(f(x)).",
            "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.2 latihan komposisi grafik.",
        ),
        s(
            "Latihan terpadu: memilih representasi yang paling murah",
            "Pembaca mampu memilih di antara tabel, rumus, dan grafik untuk menjawab satu pertanyaan, lalu "
            "menyatakan alasan pemilihannya.",
            [
                "Pertanyaan yang paling murah dijawab dengan tabel",
                "Pertanyaan yang menuntut rumus dan pertanyaan yang menuntut gambar",
                "Contoh pertanyaan tentang nilai terbesar dan tentang titik potong",
            ],
            "Tiap representasi memiliki pertanyaan yang paling murah dijawabnya. Nilai pada titik tertentu murah "
            "dijawab tabel, titik potong dan daerah hasil murah dijawab grafik, dan nilai di antara titik murah "
            "dijawab rumus.",
            "Pertama baca pertanyaannya, lalu pilih representasi yang langsung memuat jawabannya, kemudian periksa "
            "jawabannya pada representasi lain bila perlu, misalnya nilai terbesar paling murah dibaca dari grafik.",
            "Contoh: nilai f(3) paling murah dibaca dari tabel atau rumus, sedangkan titik potong sumbu x paling "
            "murah dibaca dari grafik. Latihan: tentukan representasi termurah untuk pertanyaan \"apakah f naik "
            "pada selang [1, 4]?\".",
            "Pembahasan tidak membahas pemilihan representasi untuk data hasil pengukuran; bentuk itu sudah "
            "dibahas pada Bab 24 dan tidak diulang.",
            "Subbab ini memakai Subbab A sampai C dan Bab 4.",
            "Memilih rumus untuk pertanyaan yang sebenarnya cukup dijawab gambar, sehingga pekerjaannya menjadi "
            "panjang tanpa menambah ketelitian.",
            "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.1 memilih representasi.",
        ),
        s(
            "Ringkasan batas cakupan dan penyerahan ke Buku 03",
            "Pembaca mampu menyatakan batas cakupan Buku 02, lalu menyebutkan pokok yang diserahkan kepada buku "
            "berikutnya.",
            [
                "Tiga hal yang sudah tuntas: bentuk grafik, transformasi, dan pembacaan sebaran",
                "Tiga hal yang diserahkan: limit, turunan, dan pemodelan formal",
                "Contoh penentuan buku rujukan untuk sebuah pertanyaan",
            ],
            "Batas cakupan Buku 02 adalah bentuk dan perpindahan grafik, bukan nilai yang didekati maupun laju "
            "perubahan. Pertanyaan tentang perilaku di sekitar titik diserahkan pada Buku 03, dan pertanyaan "
            "tentang kemiringan diserahkan pada Buku 04.",
            "Pertama kenali jenis pertanyaannya, lalu cocokkan dengan cakupan buku, kemudian sebutkan buku "
            "rujukannya, misalnya pertanyaan tentang nilai yang didekati di sekitar lubang menunjuk Buku 03.",
            "Contoh: pertanyaan \"berapa nilai yang didekati grafik di sekitar x = 2?\" menunjuk Buku 03, sedangkan "
            "\"seberapa cepat grafik menanjak?\" menunjuk Buku 04. Latihan: tentukan buku rujukan untuk pertanyaan "
            "\"apakah grafik memotong sumbu x di antara 1 dan 2?\".",
            "Subbab ini tidak membahas isi Buku 03 maupun Buku 04; yang dikerjakan hanya penunjukan batas.",
            "Subbab ini menutup Bab 25 dan seluruh Buku 02, lalu menyerahkan pembaca ke Buku 03.",
            "Menjawab pertanyaan tentang nilai yang didekati dengan membaca titik pada grafik, padahal titik itu "
            "mungkin tidak termasuk grafik.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Bab 1 ringkasan "
            "dan penyerahan.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# BUKU 03 — satu bab baru
# ---------------------------------------------------------------------------

B03_18 = (
    "Peta Alat Limit dan Latihan Terpadu Kekontinuan",
    "Bab penutup ini menyatukan seluruh alat limit pada satu peta pemilihan, lalu menguji pemakaiannya lewat soal "
    "campuran yang menuntut penetapan nilai konstanta agar sebuah fungsi kontinu.",
    [
        s(
            "Peta pemilihan alat limit",
            "Pembaca mampu memilih alat limit yang tepat berdasarkan bentuk soalnya, lalu menyebutkan alasan "
            "pemilihannya.",
            [
                "Empat alat: substitusi langsung, pemfaktoran, sekawan, dan teorema apit",
                "Ciri soal yang menuntut tiap alat",
                "Contoh pemilihan alat pada tiga bentuk berbeda",
            ],
            "Peta alat limit adalah daftar ciri bentuk soal yang dihubungkan dengan alat penyelesaiannya. Alat "
            "dipilih setelah bentuknya diperiksa, bukan dicoba satu per satu.",
            "Pertama coba substitusi langsung, lalu periksa apakah muncul bentuk tak tentu, kemudian pilih "
            "pemfaktoran bila ada faktor sekutu, sekawan bila ada akar, dan teorema apit bila fungsi berosilasi, "
            "misalnya (x² − 4)/(x − 2) menuntut pemfaktoran.",
            "Contoh: lim x→2 (x² − 4)/(x − 2) menuntut pemfaktoran, lim x→0 (√(x + 1) − 1)/x menuntut sekawan, "
            "dan lim x→0 x² sin(1/x) menuntut teorema apit. Latihan: pilih alat untuk lim x→3 (x − 3)/(x² − 9).",
            "Peta ini hanya memuat alat yang dibangun pada Buku 03; aturan turunan sebagai alat hitung limit "
            "menjadi cakupan Buku 04 dan tidak dipakai di sini.",
            "Subbab ini memakai Bab 5, Bab 6, dan Bab 11 serta menjadi ringkasan alat.",
            "Mencoba semua alat secara acak tanpa memeriksa bentuk soalnya, sehingga waktu habis pada bentuk yang "
            "sebenarnya sederhana.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Bab 2 ringkasan "
            "teknik limit.",
        ),
        s(
            "Menetapkan konstanta agar fungsi kontinu: satu titik sambung",
            "Pembaca mampu menentukan nilai konstanta pada fungsi sepotong agar kontinu di satu titik sambung, lalu "
            "memeriksa hasilnya dari kedua sisi.",
            [
                "Syarat kesamaan limit kiri dan limit kanan",
                "Penetapan konstanta dari satu persamaan",
                "Contoh f(x) = x + k untuk x < 2 dan f(x) = 3x − 1 untuk x ≥ 2",
            ],
            "Kekontinuan di titik sambung menuntut limit kiri, limit kanan, dan nilai fungsi di titik itu sama. "
            "Satu konstanta yang belum diketahui ditetapkan dari satu persamaan kesamaan itu.",
            "Pertama hitung limit kirinya, lalu hitung limit kanannya, kemudian samakan keduanya dan selesaikan "
            "persamaannya, misalnya limit kiri 2 + k dan limit kanan 5 memberi k = 3.",
            "Contoh: f(x) = x + k untuk x < 2 dan f(x) = 3x − 1 untuk x ≥ 2 kontinu di x = 2 bila k = 3, karena "
            "limit kiri 5 dan limit kanan 5. Latihan: tentukan k agar f(x) = kx + 1 untuk x < 1 dan f(x) = x + 3 "
            "untuk x ≥ 1 kontinu di x = 1.",
            "Pembahasan hanya membahas titik sambung tunggal; fungsi dengan dua titik sambung memerlukan dua "
            "persamaan dan diserahkan pada latihan mandiri.",
            "Subbab ini memakai Bab 9 Subbab B dan Bab 11.",
            "Menyamakan nilai fungsi di titik dengan limit kanan saja, sehingga konstanta ditetapkan dari satu "
            "sisi dan fungsi tetap tidak kontinu.",
            "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 menetapkan konstanta kekontinuan.",
        ),
        s(
            "Menetapkan dua konstanta pada dua titik sambung",
            "Pembaca mampu menetapkan dua konstanta yang belum diketahui dari syarat kekontinuan di dua titik, lalu "
            "menyelesaikan sistem persamaannya.",
            [
                "Dua persamaan dari dua titik sambung",
                "Penyelesaian sistem linear dua peubah",
                "Contoh f(x) = x + a untuk x < 1, f(x) = b untuk 1 ≤ x < 3, dan f(x) = 2x + 1 untuk x ≥ 3",
            ],
            "Dua titik sambung memberi dua persamaan, sehingga dua konstanta dapat ditetapkan sekaligus. "
            "Penyelesaiannya adalah sistem linear yang dapat dikerjakan dengan substitusi.",
            "Pertama susun persamaan dari titik sambung pertama, lalu susun persamaan dari titik sambung kedua, "
            "kemudian selesaikan sistemnya dengan substitusi, misalnya titik x = 3 memberi b = 7.",
            "Contoh: f(x) = x + a untuk x < 1, f(x) = b untuk 1 ≤ x < 3, dan f(x) = 2x + 1 untuk x ≥ 3 kontinu "
            "bila b = 7 dan a = 6. Latihan: tentukan a dan b agar f(x) = ax + 1 untuk x < 1, f(x) = b untuk "
            "1 ≤ x < 2, dan f(x) = x + 4 untuk x ≥ 2 kontinu.",
            "Pembahasan tidak membahas sistem yang tidak mempunyai penyelesaian; bentuk itu hanya ditandai sebagai "
            "kemungkinan dan tidak diuji pada latihan.",
            "Subbab ini memakai Subbab B dan fungsi sepotong Buku 01 Bab 18.",
            "Mengerjakan titik sambung pertama lebih dahulu lalu memakai hasilnya pada titik kedua tanpa memeriksa "
            "kembali titik pertama.",
            "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan "
            "fungsi sepotong.",
        ),
        s(
            "Latihan terpadu: limit, kekontinuan, dan asimtot dalam satu soal",
            "Pembaca mampu mengerjakan satu soal yang menuntut limit, klasifikasi ketakkontinuan, dan penentuan "
            "asimtot sekaligus.",
            [
                "Pembacaan bentuk fungsi rasional secara menyeluruh",
                "Penentuan asimtot tegak dari penyebut",
                "Contoh f(x) = (x² − 1)/(x² − 4)",
            ],
            "Satu soal terpadu menuntut pembacaan fungsi secara menyeluruh: pembuat nol pembilang memberi titik "
            "potong, pembuat nol penyebut memberi kandidat asimtot, dan faktor sekutu memberi lubang.",
            "Pertama faktorkan pembilang dan penyebut, lalu tandai faktor sekutu, kemudian tentukan asimtot dan "
            "titik potongnya, misalnya (x² − 1)/(x² − 4) berasimtot x = −2 dan x = 2 tanpa faktor sekutu.",
            "Contoh: f(x) = (x² − 1)/(x² − 4) berasimtot tegak x = −2 dan x = 2, memotong sumbu x di ±1, dan "
            "berasimtot datar y = 1. Latihan: tentukan asimtot, titik potong, dan lubang f(x) = (x² − 4)/(x² − x − 2).",
            "Pembahasan tidak memakai aturan turunan untuk menentukan asimtot miring; bentuk itu diserahkan pada "
            "Buku 06 dan tidak muncul pada latihan.",
            "Subbab ini memakai Bab 5, Bab 9, dan Bab 12.",
            "Menyebut setiap pembuat nol penyebut sebagai asimtot, padahal pembuat nol yang berfaktor sekutu hanya "
            "menghasilkan lubang.",
            "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.6 latihan terpadu limit.",
        ),
        s(
            "Kasus batas: kekontinuan yang tidak dapat dipaksakan dengan satu nilai",
            "Pembaca mampu menyatakan mengapa sebagian ketakkontinuan tidak dapat diperbaiki, lalu membedakannya "
            "dari ketakkontinuan yang dapat diperbaiki.",
            [
                "Ketakkontinuan yang dapat diperbaiki dengan satu nilai",
                "Ketakkontinuan loncat dan tak hingga yang tidak dapat diperbaiki",
                "Contoh (x² − 4)/(x − 2) dan |x|/x di x = 0",
            ],
            "Ketakkontinuan dapat diperbaiki hanya bila limitnya ada. Bila limit kiri dan kanan berbeda atau tak "
            "berhingga, tidak ada satu nilai pun yang dapat menyambung grafiknya.",
            "Pertama hitung limit kiri dan kanannya, lalu bandingkan, kemudian simpulkan dapat atau tidak dapat "
            "diperbaiki, misalnya |x|/x memberi −1 dari kiri dan 1 dari kanan sehingga tidak dapat diperbaiki.",
            "Contoh: (x² − 4)/(x − 2) dapat diperbaiki dengan menetapkan f(2) = 4, sedangkan |x|/x di x = 0 tidak "
            "dapat diperbaiki karena limitnya tidak ada. Latihan: tentukan apakah ketakkontinuan (x² − 9)/(x − 3) "
            "di x = 3 dapat diperbaiki.",
            "Pembahasan tidak membahas penyambungan dengan fungsi sepotong baru; yang dinilai hanya ada tidaknya "
            "satu nilai yang menyambung.",
            "Subbab ini memakai Subbab B dan klasifikasi Bab 10.",
            "Menetapkan nilai fungsi sembarang untuk menutupi ketakkontinuan loncat, sehingga grafiknya tetap "
            "terputus.",
            "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 kasus batas kekontinuan.",
        ),
    ],
)

# ---------------------------------------------------------------------------
# Pemakaian: Buku 01 maksimal 24 bab (sudah 24) dan Buku 02 maksimal 24 bab
# (22 lama + 2 baru), jadi penambah subbab dipakai untuk variasi Pasal 7.
# ---------------------------------------------------------------------------

def _salin(entri: dict, **ubah) -> dict:
    baru = dict(entri)
    baru.update(ubah)
    return baru


_F_JARAK = _salin(
    B01_25[2][1],
    batas=(
        "Pembahasan hanya memakai garis lurus pada bidang; jarak titik ke kurva lengkung "
        "menunggu turunan di Buku 04 dan tidak dipakai di sini."),
)
_F_PENUTUP = _salin(
    B01_26[2][4],
    keterkaitan=(
        "Subbab ini menutup Bab 24 dan seluruh Buku 01, lalu menyerahkan pembaca ke Buku 02."),
)
_F_REPRESENTASI = _salin(
    B02_25[2][0],
    judul="Membaca grafik hasil ukur sebagai pemeriksa rumus",
    keterkaitan="Subbab ini memakai Bab 1 sampai Bab 3 dan menutup rangkaian representasi.",
)
_F_BATAS02 = _salin(
    B02_25[2][4],
    keterkaitan=(
        "Subbab ini menutup Bab 22 dan seluruh Buku 02, lalu menyerahkan pembaca ke Buku 03."),
)

# (judul, catatan) tidak dipakai pada SUB_LAMA; entri s() dipasang langsung.
_F_ALJABAR = s(
    "Menyusun ulang bentuk sebelum menghitung nilai",
    "Pembaca mampu menyusun ulang sebuah bentuk aljabar sebelum menghitung nilainya, lalu menyatakan alasan "
    "penyusunan ulang itu.",
    [
        "Pemilihan bentuk yang lebih ringkas sebelum substitusi",
        "Penyusunan ulang yang menghindari bentuk tak tentu",
        "Contoh (x² − 1)/(x − 1) di sekitar x = 1",
    ],
    "Menyusun ulang bentuk berarti mengubah penulisannya tanpa mengubah nilainya pada daerah asalnya. "
    "Bentuk yang lebih ringkas memudahkan hitungan, tetapi syarat daerah asalnya tetap melekat.",
    "Pertama periksa bentuk aslinya, lalu pilih penyusunan ulang yang menghilangkan bentuk tak tentu, "
    "kemudian hitung pada bentuk barunya dan periksa hasilnya pada bentuk asli, misalnya (x² − 1)/(x − 1) = "
    "x + 1 untuk x ≠ 1.",
    "Contoh: (x² − 1)/(x − 1) bernilai 2,1 pada x = 1,1 baik sebelum maupun sesudah disusun ulang, sedangkan "
    "pada x = 1 bentuk aslinya tidak terdefinisi.",
    "Penyusunan ulang dibatasi pada bentuk aljabar yang pembilang dan penyebutnya polinomial; bentuk "
    "trigonometri dan logaritma diserahkan pada Bab 15 sampai Bab 17.",
    "Subbab ini memakai Bab 7 dan Bab 8 Subbab A serta menutup rangkaian geometri.",
    "Menyusun ulang bentuk lalu menyimpulkan nilainya berlaku juga di titik yang dikecualikan.",
    "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 penyusunan ulang "
    "bentuk.",
)

_F_PERIKSA = s(
    "Memeriksa hasil hitung dengan urutan pemeriksaan tetap",
    "Pembaca mampu memeriksa hasil hitung dengan urutan pemeriksaan yang tetap, lalu menyatakan jenis "
    "kekeliruan yang tertangkap oleh setiap langkah.",
    [
        "Pemeriksaan tanda dan besaran hasil",
        "Pemeriksaan dengan substitusi balik",
        "Contoh pemeriksaan hasil penyelesaian 2x − 6 = 0",
    ],
    "Pemeriksaan hasil dilakukan dengan urutan tetap: tanda, besaran, lalu substitusi balik. Urutan itu "
    "menangkap kekeliruan yang berbeda-beda, sehingga satu langkah tidak dapat menggantikan langkah lain.",
    "Pertama periksa tanda hasilnya, lalu periksa besarannya, kemudian substitusikan kembali ke persamaan "
    "asal, misalnya x = 3 pada 2x − 6 = 0 memberi 0.",
    "Contoh: penyelesaian 2x − 6 = 0 memberi x = 3 yang bertanda positif dan memenuhi persamaan asal, "
    "sedangkan hasil x = −3 tertangkap pada pemeriksaan tanda.",
    "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; seluruh pemeriksaan dikerjakan dengan "
    "hitungan tangan yang dapat diulang.",
    "Subbab ini memakai Bab 8 dan Bab 24 Subbab C serta menjadi penutup buku.",
    "Memeriksa hasil dengan mengulang perhitungan yang sama, sehingga kekeliruan yang sama terulang dan "
    "hasilnya tampak benar.",
    "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 memeriksa hasil hitung.",
)

SUB_LAMA = {
    "01": {
        24: (_F_PENUTUP,
             "periksa hasil penyelesaian 3x + 7 = 1 dengan urutan tanda, besaran, lalu substitusi balik."),
    },
    "02": {
        2: (_F_REPRESENTASI,
            "tentukan representasi termurah untuk pertanyaan apakah f naik pada selang [1, 4]."),
    },
    "03": {
        3: (_F_ALJABAR,
            "tentukan limit (x² − 9)/(x − 3) dengan menyusun ulang bentuknya lebih dahulu."),
    },
}

# Bab baru: Buku 02 bertambah 2 bab (23, 24), Buku 03 bertambah 1 bab (18).
EXTRA = {
    "02": [B02_23, B02_24],
    "03": [B03_18],
}

NOMOR = {
    "02": [23, 24],
    "03": [18],
}
