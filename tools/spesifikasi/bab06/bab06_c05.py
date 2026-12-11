# -*- coding: utf-8 -*-
"""bab06_c05.py — Bab 5 Buku 06: Sketsa Kurva dan Rentang Fungsi."""

from _umum import bab, s

BAB = bab(
    "Sketsa Kurva dan Rentang Fungsi",
    "Bab ini menggabungkan seluruh penanda dari Bab 1 sampai Bab 4 menjadi satu kurva yang utuh, "
    "lalu membaca rentang fungsi langsung dari gambar itu. Penekanannya pada urutan menggambar yang "
    "tidak melompat dan pada pemeriksaan bahwa gambar yang dihasilkan memang konsisten dengan tabel "
    "tanda.",
    s(
        "Urutan baku menggambar kurva dari tabel tanda",
        "Pembaca mampu menjalankan urutan baku sketsa kurva, yaitu menandai sumbu, titik penanda, "
        "garis bantu asimtot, lalu ruas antar-penanda.",
        [
            "Langkah satu sampai lima: domain, titik potong, titik kritis, titik belok, dan asimtot",
            "Penggambaran ruas per selang mengikuti pasangan tanda f′ dan f″",
            "Pemeriksaan akhir: apakah kurva memuat semua penanda dan tidak memotong garis bantu",
        ],
        "Sketsa baku adalah gambar kurva yang dibuat menurut urutan tetap: sumbu dan skala, titik "
        "penanda, garis bantu, ruas antar-penanda, lalu pemeriksaan. Urutan itu mencegah penggambaran "
        "ruas yang bertentangan dengan tanda turunan.",
        "Pertama gambar sumbu dengan skala yang memuat seluruh penanda, lalu tandai titik potong, "
        "titik kritis, dan titik belok, kemudian gambar garis bantu asimtot, dan terakhir tarik ruas "
        "di tiap selang sesuai tabel tanda, misalnya f(x) = x³ − 3x digambar melalui (−1, 2) dan "
        "(1, −2) dengan titik belok di (0, 0).",
        "Contoh: sketsa f(x) = x³ − 3x dimulai dari sumbu, lalu titik potong di 0 dan ±√3, titik "
        "kritis di ±1, titik belok di 0, dan empat ruas yang berturut-turut naik cekung ke bawah, "
        "turun cekung ke bawah, turun cekung ke atas, serta naik cekung ke atas. Latihan: susun "
        "sketsa f(x) = x⁴ − 4x² dengan urutan yang sama.",
        "Urutan ini bekerja untuk fungsi yang penandanya sudah diketahui; fungsi dengan asimtot "
        "miring dan fungsi implisit memerlukan langkah tambahan yang dibahas pada Bab 7 dan Bab 15.",
        "Subbab ini merangkum Bab 1 sampai Bab 4 dan menjadi acuan Bab 20, dengan garis bantu "
        "asimtot dipinjamkan dari Bab 6 sampai Bab 8.",
        "Menarik ruas kurva lebih dahulu lalu menyesuaikan titik penandanya, sehingga gambar akhir "
        "bertentangan dengan tanda turunan yang sudah dihitung.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "pedoman sketsa kurva.",
    ),
    s(
        "Sketsa fungsi polinomial berderajat tiga dan empat",
        "Pembaca mampu membuat sketsa lengkap polinomial berderajat tiga dan empat dengan "
        "memanfaatkan perilaku ujung dan titik penandanya.",
        [
            "Perilaku ujung polinomial: pangkat ganjil berlawanan arah, pangkat genap searah",
            "Penerapan tabel tanda pada polinomial berderajat tiga dan empat",
            "Contoh f(x) = x³ − 3x dan f(x) = x⁴ − 4x²",
        ],
        "Perilaku ujung adalah arah nilai polinomial ketika x menuju ∞ dan −∞. Arah itu ditentukan "
        "oleh suku berpangkat tertinggi, yaitu pangkat ganjil memberi arah berlawanan dan pangkat "
        "genap memberi arah sama.",
        "Pertama tentukan perilaku ujung dari suku berpangkat tertinggi, lalu susun titik penanda, "
        "kemudian gambar ruas di antaranya, misalnya f(x) = x³ − 3x menuju −∞ di kiri dan ∞ di kanan, "
        "sedangkan f(x) = x⁴ − 4x² menuju ∞ di kedua ujung.",
        "Contoh: f(x) = x⁴ − 4x² mempunyai titik potong di x = 0 dan ±2, titik kritis di x = 0 dan "
        "±√2, serta titik belok di x = ±√(2/3), dengan kedua ujung menuju ∞. Latihan: susun sketsa "
        "f(x) = x³ − 6x² + 9x.",
        "Pembahasan berbatas pada polinomial berderajat tiga dan empat; polinomial berderajat lebih "
        "tinggi dengan akar tak rasional hanya disketsa secara kasar mengikuti pola yang sama.",
        "Subbab ini memakai pemfaktoran Bab 2 dan perilaku ujung yang juga dibahas pada Buku 01 "
        "Bab 20.",
        "Menggambar ujung kurva sesuai kebiasaan, misalnya selalu naik di kanan, padahal arahnya "
        "ditentukan tanda koefisien suku tertinggi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.5 "
        "contoh sketsa polinomial.",
    ),
    s(
        "Membaca rentang fungsi dari sketsa",
        "Pembaca mampu menentukan rentang sebuah fungsi dari sketsa dan tabel tandanya, dengan "
        "memperhatikan nilai ekstrem serta perilaku ujungnya.",
        [
            "Penentuan nilai terkecil dan terbesar yang dicapai atau didekati",
            "Pembedaan nilai yang dicapai dari nilai yang hanya didekati sebagai limit",
            "Penulisan rentang dalam notasi selang",
        ],
        "Rentang fungsi adalah himpunan seluruh nilai yang dicapai. Pada sketsa, rentang dibaca dari "
        "nilai terendah sampai nilai tertinggi yang dilalui kurva, termasuk batas yang hanya didekati "
        "bila kurvanya menuju asimtot.",
        "Pertama cari nilai ekstrem lokal beserta perilaku ujungnya, lalu tentukan nilai terkecil "
        "dan terbesar yang benar-benar dicapai, kemudian tuliskan rentang sebagai selang, misalnya "
        "f(x) = x² + 1 mempunyai rentang [1, ∞).",
        "Contoh: f(x) = x³ − 3x mempunyai rentang seluruh bilangan real karena kedua ujungnya menuju "
        "tak hingga berlawanan arah, sedangkan f(x) = x² + 1 mempunyai rentang [1, ∞). Latihan: "
        "tentukan rentang f(x) = x⁴ − 4x².",
        "Pembacaan rentang di sini memakai sketsa; fungsi dengan asimtot datar memerlukan pemeriksaan "
        "batas yang hanya didekati, dan pembahasannya menjadi isi Bab 6 serta Bab 16.",
        "Subbab ini memakai nilai ekstrem Bab 4 dan menjadi bahan Subbab D serta Bab 16.",
        "Menuliskan batas yang didekati asimtot sebagai nilai yang termasuk rentang, sehingga "
        "selangnya seharusnya terbuka ditulis tertutup.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 rentang fungsi dari grafik.",
    ),
    s(
        "Memeriksa sketsa dengan nilai uji",
        "Pembaca mampu memeriksa kebenaran sebuah sketsa dengan menghitung nilai fungsi di beberapa "
        "titik uji dan mencocokkannya dengan gambar.",
        [
            "Pemilihan titik uji di tengah setiap selang, bukan di titik penandanya",
            "Pencocokan nilai hasil hitung dengan posisi kurva pada gambar",
            "Tindakan yang diambil ketika hasil hitung dan gambar tidak cocok",
        ],
        "Pemeriksaan sketsa dengan nilai uji adalah pencocokan antara gambar dan nilai fungsi yang "
        "dihitung di beberapa titik. Ketidakcocokan menandakan salah satu dari keduanya perlu "
        "diperbaiki, dan yang diperbaiki bukan gambarnya.",
        "Pertama pilih satu titik uji di tengah tiap selang, lalu hitung f di titik itu, kemudian "
        "bandingkan dengan posisi kurva pada gambar, dan bila berbeda periksa ulang tanda f′ atau f″, "
        "misalnya f(x) = x³ − 3x pada x = 2 harus bernilai 2.",
        "Contoh: pada f(x) = x³ − 3x, titik uji x = −2 memberi −2, x = 0 memberi 0, dan x = 2 memberi "
        "2, dan ketiga nilai itu harus tampak pada gambar. Latihan: periksa sketsa f(x) = x⁴ − 4x² "
        "dengan titik uji x = ±1 dan x = ±3.",
        "Pemeriksaan ini bersifat berangka sederhana; pemeriksaan dengan bantuan tabel atau grafik "
        "alat hitung dibahas pada Bab 17.",
        "Subbab ini melanjutkan pemeriksaan silang yang sudah dipakai pada Buku 05 Bab 20 Subbab D.",
        "Membetulkan gambar agar sesuai nilai uji tanpa memeriksa ulang turunannya, sehingga "
        "kesalahan hitung tanda tetap tersembunyi.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 pemeriksaan sketsa dengan "
        "nilai uji.",
    ),
    s(
        "Kasus batas: sketsa fungsi yang sangat curam di dekat titik terlarang",
        "Pembaca mampu menggambar fungsi yang nilainya membesar sangat cepat di dekat titik "
        "terlarang tanpa mengubah skalanya secara menyesatkan.",
        [
            "Perilaku nilai mendekati titik terlarang dan akibatnya pada skala gambar",
            "Pemilihan skala yang tetap memuat semua penanda penting",
            "Penandaan garis bantu sebagai pengganti penggambaran nilai yang tak berhingga",
        ],
        "Titik terlarang adalah titik yang tidak termasuk domain. Di dekatnya nilai fungsi dapat "
        "membesar tanpa batas, sehingga skala gambar harus dipilih agar penanda lain tetap terbaca.",
        "Pertama tentukan titik terlarang dan perilaku nilai di dekatnya, lalu pilih skala yang "
        "memuat seluruh penanda lain, kemudian gambar garis bantu tegak di titik terlarang itu, "
        "misalnya f(x) = 1/(x − 1)² membesar menuju tak hingga di kedua sisi x = 1.",
        "Contoh: f(x) = 1/(x − 1)² dengan skala 0 sampai 10 pada sumbu y tidak dapat memperlihatkan "
        "nilai di x = 1,2 yang sudah 25, sehingga garis bantu di x = 1 lebih jujur daripada kurva "
        "yang dipaksa muat. Latihan: gambar f(x) = 1/(x² − 1) dengan skala yang memuat penanda di "
        "x = ±1.",
        "Penggambaran perilaku di dekat titik terlarang secara rinci beserta asimtotnya menjadi isi "
        "Bab 8, dan pemilihan skala otomatis dengan alat hitung dibahas pada Bab 17.",
        "Subbab ini menutup Bab 5 dan menyiapkan Bab 6 sampai Bab 8 yang membahas asimtot secara "
        "khusus.",
        "Memperbesar skala sampai penanda lain hilang dari gambar, sehingga sketsa hanya "
        "memperlihatkan satu bagian kurva.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.6 "
        "pemilihan jendela gambar pada fungsi dengan asimtot.",
    ),
)
