# -*- coding: utf-8 -*-
"""bab05_c02.py — Bab 2 Buku 05: Titik Kritis dan Uji Turunan Pertama."""

from _umum import bab, s
from bab05.bab05_x_a3 import A3_C2

BAB = bab(
    "Titik Kritis dan Uji Turunan Pertama",
    "Bab ini mengubah daftar calon dari Bab 1 menjadi keputusan yang pasti: setelah titik "
    "kritis ditemukan, tanda f′ di antara titik-titik itu menentukan apakah fungsi naik, "
    "turun, atau berhenti berbalik. Fokusnya penetapan jenis ekstrem dan pembuktian "
    "optimalitas; tabel tanda dan sketsa kurva yang lengkap menjadi milik Buku 06 Bab 3.",
    s(
        "Menyusun garis bilangan titik kritis dan selang uji",
        "Pembaca mampu memecah domain menjadi selang-selang yang dipisahkan titik kritis dan "
        "memilih satu titik uji di dalam tiap selang, sehingga tanda f′ dapat ditetapkan "
        "tanpa menggambar kurva.",
        [
            "Penataan titik kritis menaik pada garis bilangan sehingga domain terpecah menjadi "
            "selang terbuka yang tidak bertumpang tindih",
            "Pemilihan titik uji di dalam selang, bukan pada titik kritisnya, karena f′ "
            "bernilai nol atau tidak ada di titik itu",
            "Penulisan hasil sebagai tabel dua baris: selang dan tanda f′",
        ],
        "Titik uji adalah bilangan sembarang di dalam satu selang yang dipakai menghitung "
        "tanda f′ untuk seluruh selang itu. Garis bilangan titik kritis adalah garis yang "
        "memuat semua titik kritis secara menaik dan membagi domain menjadi selang-selang.",
        "Pertama urutkan titik kritis dari kecil ke besar, lalu tandai titik itu pada garis "
        "bilangan dan bentuk selang di antaranya, kemudian pilih satu titik uji per selang "
        "dan hitung tanda f′ di titik itu, misalnya f(x) = x³ − 3x dengan titik kritis −1 "
        "dan 1 menghasilkan selang (−∞, −1), (−1, 1), dan (1, ∞) dengan titik uji −2, 0, "
        "dan 2.",
        "Contoh: untuk f′(x) = 3(x − 1)(x + 1), titik uji x = 0 memberi f′(0) = −3 sehingga "
        "selang (−1, 1) bertanda negatif. Latihan: susun garis bilangan titik kritis "
        "f(x) = x³ − 3x² beserta titik uji tiap selangnya, yaitu 0 dan 2 dengan titik uji "
        "−1, 1, dan 3.",
        "Penyusunan berhenti pada penataan selang dan titik uji; penafsiran tanda sebagai "
        "kenaikan dan penurunan dibahas pada Subbab B, sedangkan gambar tabel tanda lengkap "
        "sebagai alat sketsa menjadi milik Buku 06 Bab 3.",
        "Garis bilangan ini dipakai Subbab B sampai Subbab E bab ini, dan bahan "
        "pertidaksamaan tanda yang melandasinya sudah dilatih pada Buku 01 Bab 3.",
        "Memilih titik kritis itu sendiri sebagai titik uji, sehingga f′ bernilai nol dan "
        "tanda selang tidak dapat ditentukan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 tabel tanda "
        "turunan pertama.",
    ),
    s(
        "Kemonotonan dari tanda turunan pertama",
        "Pembaca mampu menyimpulkan selang naik dan selang turun sebuah fungsi dari tanda "
        "f′ pada tiap selang uji, lalu menuliskannya sebagai pertidaksamaan yang dapat "
        "diperiksa.",
        [
            "Kaitan tanda f′ dengan arah fungsi: f′ > 0 berarti naik dan f′ < 0 berarti turun "
            "pada selang terbuka",
            "Penulisan kesimpulan sebagai daftar selang, bukan sebagai satu kalimat umum",
            "Kasus f′ bertanda sama di kiri dan kanan sebuah titik kritis sehingga fungsi "
            "tidak berbalik arah",
        ],
        "Fungsi f disebut naik pada selang I bila untuk setiap a < b di I berlaku "
        "f(a) < f(b). Fungsi f disebut turun pada I bila untuk setiap a < b di I berlaku "
        "f(a) > f(b). Tanda f′ pada selang terbuka menetapkan sifat itu.",
        "Pertama hitung tanda f′ di tiap selang uji, lalu terjemahkan tanda positif menjadi "
        "naik dan tanda negatif menjadi turun, kemudian tuliskan hasilnya sebagai gabungan "
        "selang, misalnya f(x) = x³ − 3x naik pada (−∞, −1) dan (1, ∞) serta turun pada "
        "(−1, 1).",
        "Contoh: f(x) = x² turun pada (−∞, 0) karena f′(x) = 2x negatif di sana, dan naik "
        "pada (0, ∞) karena f′(x) positif. Latihan: tentukan selang naik dan turun "
        "f(x) = x³ − 3x², yang memberi f′(x) = 3x(x − 2) sehingga naik pada (−∞, 0) dan "
        "(2, ∞) serta turun pada (0, 2).",
        "Kesimpulan dibatasi pada selang terbuka di antara titik kritis; penyajian gabungan "
        "kemonotonan dengan kecekungan dalam satu tabel sketsa menjadi milik Buku 06 Bab 3 "
        "dan Bab 5.",
        "Hasil kemonotonan ini menjadi bahan uji turunan pertama pada Subbab C, dan "
        "pembuktian hubungan tanda f′ dengan kemonotonan memakai teorema nilai rata-rata "
        "Buku 08 Bab 8.",
        "Menuliskan fungsi naik pada titik kritis karena f′ bernilai nol di sana, padahal "
        "sifat naik dan turun ditetapkan pada selang, bukan pada satu titik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.3 uji kenaikan dan penurunan.",
    ),
    s(
        "Uji turunan pertama untuk menetapkan jenis ekstrem",
        "Pembaca mampu menetapkan sebuah titik kritis sebagai maksimum lokal, minimum lokal, "
        "atau bukan ekstrem berdasarkan perubahan tanda f′ ketika melewati titik itu.",
        [
            "Aturan perubahan tanda: positif ke negatif berarti maksimum lokal, negatif ke "
            "positif berarti minimum lokal, tanda tetap berarti bukan ekstrem",
            "Penerapan aturan pada titik kritis yang lahir dari ketiadaan turunan",
            "Penyusunan kalimat kesimpulan yang menyebut titik dan nilainya sekaligus",
        ],
        "Uji turunan pertama menyatakan bahwa bila f kontinu di titik kritis c dan f′ "
        "berganti tanda dari positif ke negatif di c, maka f(c) adalah maksimum lokal; bila "
        "berganti dari negatif ke positif, f(c) adalah minimum lokal; bila tandanya tetap, "
        "f(c) bukan ekstrem.",
        "Pertama pastikan f kontinu di titik kritis, lalu baca tanda f′ tepat di kiri dan "
        "tepat di kanan titik itu dari garis bilangan Subbab A, kemudian terapkan aturan "
        "perubahan tanda dan hitung nilai f(c), misalnya f(x) = x³ − 3x memberi maksimum "
        "lokal di x = −1 dengan nilai 2 karena tanda berubah positif ke negatif.",
        "Contoh: f(x) = x³ − 3x mempunyai minimum lokal di x = 1 dengan nilai f(1) = −2 "
        "karena tanda f′ berubah negatif ke positif. Latihan: tetapkan jenis titik kritis "
        "f(x) = x + 4/x pada domain x > 0, yang memberi f′(x) = 1 − 4/x² sehingga x = 2 "
        "adalah minimum lokal dengan nilai 4.",
        "Uji ini hanya menetapkan status lokal; penetapan status global pada selang tertutup "
        "dikerjakan pada Bab 4 buku ini, sedangkan penggolongan titik kritis tempat f′ tidak "
        "ada secara umum menjadi milik Buku 04 Bab 12.",
        "Uji ini melanjutkan garis bilangan Subbab A dan menjadi alternatif yang lebih murah "
        "daripada uji turunan kedua pada Bab 3 bila f″ sulit dihitung.",
        "Menyimpulkan maksimum hanya karena f′ positif sebelum titik kritis tanpa memeriksa "
        "tanda sesudahnya, sehingga titik belok datar dikira maksimum.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 uji turunan pertama.",
    ),
    s(
        "Titik kritis di ujung domain dan titik tak terturunkan",
        "Pembaca mampu memperlakukan titik ujung domain dan titik tempat f′ tidak ada sebagai "
        "titik kritis yang wajib masuk pemeriksaan, termasuk pada fungsi yang domainnya "
        "terbatas.",
        [
            "Titik ujung selang tertutup sebagai calon ekstrem walaupun f′ tidak nol di sana",
            "Titik sudut dan titik ujung akar sebagai titik kritis tanpa turunan",
            "Pemeriksaan sepihak pada titik ujung, yaitu tanda f′ hanya dari satu arah",
        ],
        "Titik ujung domain adalah titik batas tempat fungsi masih terdefinisi tetapi "
        "lingkungan di sekitarnya tidak penuh. Titik tak terturunkan adalah titik tempat "
        "f′ tidak ada, sehingga uji berbasis nilai f′ tidak dapat dipakai dan pemeriksaan "
        "harus memakai perbandingan nilai fungsi.",
        "Pertama daftarkan titik kritis interior dan titik ujung domain, lalu periksa tanda "
        "f′ dari satu arah saja pada titik ujung, kemudian bandingkan nilai fungsi di semua "
        "calon itu, misalnya f(x) = √x pada 0 ≤ x ≤ 4 memberi titik kritis di x = 0 yang "
        "merupakan minimum.",
        "Contoh: f(x) = x pada 1 ≤ x ≤ 3 tidak punya titik kritis interior, sehingga "
        "nilai ekstremnya hanya di ujung, yaitu f(1) = 1 dan f(3) = 3; contoh kedua "
        "f(x) = |x| pada −1 ≤ x ≤ 2 memberi minimum f(0) = 0 pada titik tak terturunkan. "
        "Latihan: tentukan nilai minimum dan maksimum f(x) = x² pada [−1, 2] dengan "
        "memeriksa ujung dan titik kritisnya.",
        "Pemberlakuan titik ujung di sini masih dibahas sebagai pelengkap uji turunan "
        "pertama; prosedur baku membandingkan ujung dan titik kritis pada selang tertutup "
        "menjadi isi Bab 4 buku ini, dan klasifikasi titik tak terturunkan menjadi milik "
        "Buku 04 Bab 12.",
        "Subbab ini menjembatani uji turunan pertama dengan prosedur Bab 4, dan pemeriksaan "
        "sepihak yang dipakai sudah dilatih pada Buku 04 Bab 1 Subbab E.",
        "Melewati titik ujung karena f′ di sana tidak pernah nol, sehingga nilai terbesar "
        "pada selang tertutup tidak ditemukan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 metode selang tertutup.",
    ),
    s(
        "Kasus batas: perubahan tanda yang tidak menentu pada titik kritis berderajat genap",
        "Pembaca mampu menangani titik kritis yang tanda f′-nya sukar dibaca langsung karena "
        "faktor berpangkat genap, dengan memfaktorkan ulang dan menetapkan tanda lewat uji "
        "titik, bukan lewat dugaan.",
        [
            "Faktor berpangkat genap pada f′ yang tidak berganti tanda ketika dilewati",
            "Contoh f(x) = x⁴ dengan f′(x) = 4x³ dan f(x) = x⁵ dengan f′(x) = 5x⁴",
            "Pembacaan tanda lewat bentuk terfaktor, bukan lewat besar nilai f′",
        ],
        "Faktor berpangkat genap pada f′ adalah faktor (x − c) dengan pangkat 2, 4, 6, dan "
        "seterusnya. Faktor semacam itu tidak mengubah tanda f′ ketika x melewati c, "
        "sehingga titik c bukan titik balik arah fungsi.",
        "Pertama faktorkan f′ selengkap mungkin dan catat pangkat tiap faktor, lalu hitung "
        "tanda f′ di satu titik uji per selang tanpa menghitung nilainya secara penuh, "
        "kemudian simpulkan perubahan tanda hanya dari faktor berpangkat ganjil, misalnya "
        "f(x) = x⁵ memberi f′(x) = 5x⁴ yang bertanda positif di kedua sisi x = 0.",
        "Contoh: f(x) = x⁴ mempunyai titik kritis x = 0 yang bukan ekstrem karena f′(x) = "
        "4x³ negatif di kiri dan positif di kanan, sehingga sebenarnya x = 0 adalah minimum; "
        "sedangkan g(x) = x⁵ dengan g′(x) = 5x⁴ bertanda positif di kedua sisi sehingga "
        "x = 0 bukan ekstrem. Latihan: tetapkan jenis titik kritis f(x) = (x − 1)⁴.",
        "Pembacaan tanda lewat pangkat faktor berhenti pada fungsi polinomial terfaktor; "
        "analisis bentuk kurva di sekitar titik itu dan penamaan titik belok menjadi milik "
        "Buku 06 Bab 4.",
        "Subbab ini menutup Bab 2 dengan menunjukkan batas uji turunan pertama; kelanjutannya "
        "ialah uji turunan kedua pada Bab 3 yang memakai tanda f″, bukan tanda f′.",
        "Menyimpulkan ekstrem dari pangkat faktor yang tinggi, misalnya mengira x⁵ mempunyai "
        "titik belok karena kurvanya tampak datar di sekitar nol.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 pengaruh "
        "multiplisitas faktor turunan.",
    ),
    A3_C2,
)
