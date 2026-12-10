# -*- coding: utf-8 -*-
"""bab05_x_a3.py — Subbab tambahan (opsi A) untuk tujuh bab Buku 05.

Tujuh subbab ini disisipkan tepat sesudah Subbab A pada bab-bab yang
memerlukan variasi jumlah subbab (Pasal 7). Semuanya memakai imbuhan "A3"
pada nama variabel agar mudah ditelusuri.
"""

from _umum import s

A3_C2 = s(
    "Membaca fungsi naik dan turun pada grafik sebelum menghitung",
    "Pembaca mampu memperkirakan letak selang naik dan turun sebuah fungsi hanya dengan membaca "
    "grafiknya, lalu memakai perkiraan itu sebagai pemeriksa hasil hitung tanda.",
    [
        "Pembacaan arah kurva per ruas antara dua titik kritis yang tampak pada grafik",
        "Pencocokan perkiraan grafik dengan garis bilangan hasil hitung pada Subbab A",
        "Penandaan ruas grafik yang datar sebagai calon titik kritis berderajat genap",
    ],
    "Perkiraan grafik adalah dugaan selang naik dan turun yang dibaca dari gambar kurva. Dugaan "
    "itu dipakai sebagai pembanding hasil hitung, bukan sebagai pengganti hitung.",
    "Pertama tandai titik puncak dan lembah yang tampak, lalu baca arah kurva di antara titik itu, "
    "kemudian cocokkan dengan garis bilangan titik kritis hasil hitung, misalnya grafik "
    "f(x) = x³ − 3x tampak naik di kiri −1, turun di antara −1 dan 1, dan naik sesudah 1.",
    "Contoh: pada grafik f(x) = x³ − 3x, arah kurva yang terbaca cocok dengan hasil hitung "
    "f′(x) = 3x² − 3 pada ketiga selang. Latihan: baca arah kurva f(x) = x³ − 3x² dari gambarnya, "
    "lalu cocokkan dengan hasil 3x(x − 2).",
    "Pembacaan grafik ini hanya dipakai sebagai pemeriksa; penentuan selang secara pasti tetap "
    "memakai tanda f′, dan penggambaran grafik lengkap beserta tabel tanda menjadi milik Buku 06 "
    "Bab 3.",
    "Subbab ini menyiapkan Subbab B dengan dugaan yang dapat diuji, dan memakai keterampilan "
    "membaca arah kurva dari Buku 02 Bab 2.",
    "Menyimpulkan selang naik dari grafik yang skalanya tidak seragam, sehingga ruas yang tampak "
    "turun sebenarnya naik sangat landai.",
    "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 membaca grafik turunan "
    "dari grafik fungsi.",
)

A3_C4 = s(
    "Menetapkan selang tertutup yang benar dari soal cerita",
    "Pembaca mampu menurunkan selang tertutup sebuah soal dari batas fisis yang disebut maupun "
    "yang tersirat, lalu mempertanggungjawabkan kedua ujungnya.",
    [
        "Batas fisis yang tersurat, misalnya panjang bahan yang tersedia",
        "Batas fisis yang tersirat, misalnya panjang dan lebar tidak boleh negatif",
        "Pemeriksaan bahwa fungsi sasaran terdefinisi di seluruh selang yang dipilih",
    ],
    "Batas fisis adalah batas nilai yang berasal dari keadaan nyata soal, bukan dari rumus. Selang "
    "tertutup yang sah adalah selang yang seluruh titiknya dapat diwujudkan menurut batas itu.",
    "Pertama sebut bahan atau ukuran yang tersedia, lalu turunkan batas peubah dari bahan itu, "
    "kemudian periksa tanda fungsi di ujung selang, misalnya karton 12 cm memberi 0 ≤ x ≤ 6 karena "
    "potongan lebih dari 6 cm membuat sisi alas negatif.",
    "Contoh: dari karton 12 cm × 12 cm, potongan sudut x harus memenuhi 0 ≤ x ≤ 6 sehingga "
    "V(x) = x(12 − 2x)² terdefinisi di seluruh selang itu. Latihan: tentukan selang tertutup untuk "
    "jari-jari tabung bervolume 1.000 cm³ yang tingginya tidak boleh melebihi 20 cm.",
    "Penetapan selang ini hanya memakai batas yang disebut atau tersirat pada soal; batas yang "
    "datang dari aturan luar seperti faktor keamanan dibahas pada Bab 13 Subbab E.",
    "Subbab ini memperbaiki kesalahan pemodelan yang disebut pada Bab 20 Subbab B, dan menjadi "
    "syarat sahnya prosedur Subbab C.",
    "Memilih selang dari kebiasaan, misalnya selalu 0 ≤ x ≤ 10, tanpa menurunkannya dari bahan "
    "yang benar-benar tersedia.",
    "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
    "penetapan daerah layak pada soal terapan.",
)

A3_C5 = s(
    "Membaca perilaku fungsi rasional di dekat titik kutub",
    "Pembaca mampu memperkirakan arah nilai fungsi rasional ketika x mendekati titik kutub dari "
    "kiri dan dari kanan, lalu memakainya untuk menolak calon jawaban yang salah.",
    [
        "Pembacaan tanda pembilang dan penyebut di dekat titik kutub",
        "Pembedaan nilai menuju positif tak hingga dan negatif tak hingga",
        "Penggunaan hasil pembacaan untuk menolak titik kutub sebagai jawaban",
    ],
    "Perilaku dekat titik kutub adalah kecenderungan nilai fungsi ketika x mendekati titik dengan "
    "penyebut nol. Nilainya tidak berhingga, dan tandanya ditentukan oleh tanda pembilang serta "
    "tanda penyebut di sisi itu.",
    "Pertama faktorkan penyebut untuk menemukan titik kutub, lalu periksa tanda pembilang dan "
    "penyebut di kiri dan kanan titik itu, kemudian simpulkan arah nilainya, misalnya "
    "f(x) = 1/(x − 2) menuju negatif tak hingga dari kiri dan positif tak hingga dari kanan.",
    "Contoh: f(x) = (x² + 1)/(x − 1) menuju negatif tak hingga ketika x mendekati 1 dari kiri dan "
    "positif tak hingga dari kanan, sehingga x = 1 tidak mungkin menjadi titik minimum. Latihan: "
    "tentukan arah nilai f(x) = 1/(x² − 4) di dekat x = 2 dari kedua sisi.",
    "Pembacaan di sini hanya dipakai sebagai penyaring calon; penggambaran asimtot tegak beserta "
    "perilaku ujung kurva secara lengkap menjadi milik Buku 06 Bab 8.",
    "Subbab ini menyiapkan Subbab A dan menutup celah yang ditinggalkan prosedur selang tertutup "
    "ketika titik kutub masuk selang.",
    "Menganggap nilai fungsi di dekat titik kutub sebagai bilangan sangat besar yang dapat "
    "dibandingkan, padahal nilainya tidak berhingga dan tidak dapat dipakai sebagai jawaban.",
    "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.6 "
    "perilaku fungsi rasional di dekat asimtot tegak.",
)

A3_C6 = s(
    "Penyusunan fungsi sasaran trigonometri dari keadaan geometris",
    "Pembaca mampu menyusun fungsi sasaran yang memuat sinus atau kosinus dari sebuah keadaan "
    "geometris, lalu menetapkan selang sudutnya.",
    [
        "Penyusunan panjang atau luas sebagai fungsi satu sudut",
        "Penetapan selang sudut yang masuk akal, misalnya 0 < θ < π/2",
        "Contoh segitiga dengan satu sisi tetap dan sudut yang boleh berubah",
    ],
    "Fungsi sasaran trigonometri adalah fungsi yang memuat sinus atau kosinus dari sudut yang "
    "menjadi peubah keputusan. Selang sudutnya ditetapkan dari keadaan geometris, bukan dari "
    "kebiasaan.",
    "Pertama pilih sudut sebagai peubah keputusan, lalu ungkapkan panjang sisi lain dengan sinus "
    "atau kosinus sudut itu, kemudian tetapkan selang sudutnya, misalnya segitiga siku-siku dengan "
    "sisi miring 10 cm memberi luas L(θ) = 50 sin θ cos θ untuk 0 < θ < π/2.",
    "Contoh: segitiga siku-siku bersisi miring tetap 10 cm mempunyai luas L(θ) = 50 sin θ cos θ, "
    "yang mencapai 25 cm² pada θ = 45°. Latihan: susun luas sebuah juring bersudut θ pada "
    "lingkaran berjari-jari 6 cm, yaitu 18θ, lalu jelaskan mengapa soal semacam itu tidak "
    "memerlukan turunan.",
    "Penyusunan berhenti pada fungsi dan selangnya; penyelesaiannya memakai Subbab A sampai D, dan "
    "penulisan bentuk gabungan sebagai satu sinus tergeser menjadi bahan Buku 02 Bab 14.",
    "Subbab ini menyiapkan Subbab B dan memakai perbandingan trigonometri dari Buku 01 Bab 15.",
    "Memakai sudut dalam derajat pada rumus turunan trigonometri, sehingga hasil turunannya salah "
    "sebesar faktor π/180.",
    "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 penyusunan fungsi sasaran "
    "trigonometri.",
)

A3_C7 = s(
    "Perbandingan luas dan keliling sebagai dua sasaran yang berlawanan",
    "Pembaca mampu menjelaskan mengapa memaksimumkan luas dan meminimumkan keliling pada bangun "
    "yang sama menuntut perumusan berbeda, lalu menyusun kedua rumusan itu.",
    [
        "Perumusan masalah keliling tetap dengan luas sebagai sasaran",
        "Perumusan masalah luas tetap dengan keliling sebagai sasaran",
        "Kesimpulan bahwa kedua masalah memberi bentuk optimum yang sama tetapi jalur hitungnya berbeda",
    ],
    "Dua sasaran berlawanan adalah dua masalah yang satu memaksimumkan besaran dan yang lain "
    "meminimumkan besaran pasangannya pada kendala yang sama. Pada persegi panjang, keduanya "
    "memberi jawaban berbentuk persegi.",
    "Pertama tulis kendala yang tetap, lalu pilih sasaran yang diminta soal, kemudian susun fungsi "
    "satu peubah untuk sasaran itu, misalnya keliling 40 cm memberi L = x(20 − x) yang "
    "dimaksimumkan, sedangkan luas 100 cm² memberi K = 2x + 200/x yang diminimumkan.",
    "Contoh: keliling 40 cm memberi luas terbesar 100 cm² pada persegi 10 × 10, dan luas 100 cm² "
    "memberi keliling terkecil 40 cm pada persegi yang sama. Latihan: tentukan ukuran persegi "
    "panjang berkeliling 60 cm yang luasnya terbesar, lalu tentukan ukuran berlawanannya.",
    "Perbandingan ini berbatas pada persegi panjang; pernyataan umum bahwa persegi paling hemat "
    "keliling di antara semua persegi panjang dibuktikan lewat pola yang sama, sedangkan "
    "perbandingan dengan bangun lain berada di luar rumpun ini.",
    "Subbab ini memperjelas langkah pertama Bab 1 Subbab A, yaitu menetapkan sasaran sebelum "
    "menyusun fungsi.",
    "Menukar sasaran dan kendala, sehingga yang dimaksimumkan justru besaran yang seharusnya tetap.",
    "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 dua "
    "rumusan masalah persegi panjang.",
)

A3_C8 = s(
    "Menyusun jarak sebagai fungsi satu peubah dari gambar",
    "Pembaca mampu menyusun jarak antara dua titik bergerak sebagai fungsi satu peubah dengan "
    "memakai gambar dan rumus Pythagoras.",
    [
        "Pemberian lambang pada posisi titik bergerak di sepanjang garis atau kurva",
        "Penyusunan jarak dengan selisih koordinat dan rumus Pythagoras",
        "Penetapan selang posisi yang masuk akal dari keadaan soal",
    ],
    "Jarak antara dua titik bergerak adalah panjang ruas yang menghubungkan keduanya, dihitung "
    "dari selisih koordinat. Bila kedua titik bergerak bersama satu peubah, jaraknya menjadi fungsi "
    "satu peubah.",
    "Pertama beri lambang posisi titik yang bergerak, lalu tulis selisih koordinat mendatar dan "
    "tegaknya, kemudian susun jarak dengan Pythagoras dan tetapkan selangnya, misalnya titik "
    "(x, 0) pada sumbu x dan titik tetap (1, 3) memberi d(x) = √((x − 1)² + 9).",
    "Contoh: jarak titik (x, 0) ke titik (1, 3) adalah d(x) = √((x − 1)² + 9) yang terkecil di "
    "x = 1 dengan nilai 3. Latihan: susun jarak titik (x, x²) ke titik (0, 2) dan sebutkan "
    "selang x yang masuk akal.",
    "Penyusunan berhenti pada fungsi jarak; pemakaian kuadrat jarak untuk menyederhanakan turunan "
    "dibahas pada Subbab A, dan penanganan kurva implisit diserahkan ke Buku 07.",
    "Subbab ini menyiapkan Subbab A sampai C dan memakai rumus jarak dari Buku 01 Bab 8.",
    "Menghitung jarak sebagai selisih satu koordinat saja, padahal kedua koordinat berubah "
    "bersama sehingga selisih tegak juga harus diperhitungkan.",
    "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 penyusunan fungsi jarak "
    "pada masalah terapan.",
)

A3_C3 = s(
    "Menyusun fungsi waktu dari gambar rute",
    "Pembaca mampu memindahkan sebuah rute ke gambar berskala, memberi lambang pada titik "
    "persinggahan, dan menyusun panjang tiap tahap dari gambar itu.",
    [
        "Penggambaran rute dengan sumbu mendatar sebagai tepian dan sumbu tegak sebagai arah menyeberang",
        "Pemberian lambang x pada jarak titik persinggahan dari titik proyeksi titik awal",
        "Penyusunan panjang tahap pertama dan tahap kedua dari gambar itu",
    ],
    "Gambar rute berskala adalah sketsa yang memuat semua titik penting dengan jarak sebenarnya "
    "tertulis. Titik persinggahan adalah titik tempat rute berpindah dari satu tahap ke tahap "
    "berikutnya.",
    "Pertama gambar rute dan tandai titik awal, titik akhir, serta titik persinggahan, lalu beri "
    "lambang x pada posisi persinggahan, kemudian susun panjang tiap tahap dengan Pythagoras atau "
    "selisih lurus, misalnya rute perahu 3 km tegak lurus tepian dan jalan kaki 8 km di tepian "
    "memberi tahap pertama √(9 + x²) dan tahap kedua 8 − x.",
    "Contoh: perahu menyeberang dari titik 3 km di seberang tepian dan berjalan 8 km di tepian "
    "menghasilkan panjang tahap √(9 + x²) dan 8 − x untuk x jarak titik persinggahan dari titik "
    "proyeksi awal. Latihan: susun panjang kedua tahap bila jarak menyeberang 4 km dan panjang "
    "tepian 10 km.",
    "Penyusunan di sini hanya menghasilkan panjang; pembagiannya dengan kecepatan dan pencarian "
    "waktu terpendek dikerjakan pada Subbab A, dan rute dengan lebih dari satu persinggahan tidak "
    "dibahas.",
    "Subbab ini menyiapkan Subbab A dan B dengan gambar yang sama, dan memakai Pythagoras dari "
    "Buku 01 Bab 8.",
    "Menuliskan panjang tahap pertama sebagai jarak mendatar saja, padahal perahu bergerak miring "
    "sehingga panjangnya adalah sisi miring segitiga.",
    "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
    "penyusunan gambar pada masalah waktu tempuh.",
)
