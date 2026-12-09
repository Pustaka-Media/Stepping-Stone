# -*- coding: utf-8 -*-
"""bab03_c18.py — Bab 18 Buku 03: Peta Alat Limit dan Latihan Terpadu Kekontinuan."""

from _umum import bab, s

BAB = bab(
    "Peta Alat Limit dan Latihan Terpadu Kekontinuan",
    "Bab penutup ini menyatukan seluruh alat limit pada satu peta pemilihan, lalu menguji "
    "pemakaiannya lewat soal campuran yang menuntut penetapan nilai konstanta agar sebuah fungsi "
    "kontinu.",
    s(
        "Peta pemilihan alat limit",
        "Pembaca mampu memilih alat limit yang tepat berdasarkan bentuk soalnya, lalu menyebutkan "
        "alasan pemilihannya.",
        [
            "Empat alat: substitusi langsung, pemfaktoran, sekawan, dan teorema apit",
            "Ciri soal yang menuntut tiap alat",
            "Contoh pemilihan alat pada tiga bentuk berbeda",
        ],
        "Peta alat limit adalah daftar ciri bentuk soal yang dihubungkan dengan alat penyelesaiannya. "
        "Alat dipilih setelah bentuknya diperiksa, bukan dicoba satu per satu.",
        "Pertama coba substitusi langsung, lalu periksa apakah muncul bentuk tak tentu, kemudian "
        "pilih pemfaktoran bila ada faktor sekutu, sekawan bila ada akar, dan teorema apit bila "
        "fungsi berosilasi, misalnya (x² − 4)/(x − 2) menuntut pemfaktoran.",
        "Contoh: lim x→2 (x² − 4)/(x − 2) menuntut pemfaktoran, lim x→0 (√(x + 1) − 1)/x menuntut "
        "sekawan, dan lim x→0 x² sin(1/x) menuntut teorema apit. Latihan: pilih alat untuk lim x→3 (x "
        "− 3)/(x² − 9).",
        "Peta ini hanya memuat alat yang dibangun pada Buku 03; aturan turunan sebagai alat hitung "
        "limit menjadi cakupan Buku 04 dan tidak dipakai di sini.",
        "Subbab ini memakai Bab 5, Bab 6, dan Bab 11 serta menjadi ringkasan alat.",
        "Mencoba semua alat secara acak tanpa memeriksa bentuk soalnya, sehingga waktu habis pada "
        "bentuk yang sebenarnya sederhana.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Bab 2 "
        "ringkasan teknik limit.",
    ),
    s(
        "Menetapkan konstanta agar fungsi kontinu: satu titik sambung",
        "Pembaca mampu menentukan nilai konstanta pada fungsi sepotong agar kontinu di satu titik "
        "sambung, lalu memeriksa hasilnya dari kedua sisi.",
        [
            "Syarat kesamaan limit kiri dan limit kanan",
            "Penetapan konstanta dari satu persamaan",
            "Contoh f(x) = x + k untuk x < 2 dan f(x) = 3x − 1 untuk x ≥ 2",
        ],
        "Kekontinuan di titik sambung menuntut limit kiri, limit kanan, dan nilai fungsi di titik itu "
        "sama. Satu konstanta yang belum diketahui ditetapkan dari satu persamaan kesamaan itu.",
        "Pertama hitung limit kirinya, lalu hitung limit kanannya, kemudian samakan keduanya dan "
        "selesaikan persamaannya, misalnya limit kiri 2 + k dan limit kanan 5 memberi k = 3.",
        "Contoh: f(x) = x + k untuk x < 2 dan f(x) = 3x − 1 untuk x ≥ 2 kontinu di x = 2 bila k = 3, "
        "karena limit kiri 5 dan limit kanan 5. Latihan: tentukan k agar f(x) = kx + 1 untuk x < 1 "
        "dan f(x) = x + 3 untuk x ≥ 1 kontinu di x = 1.",
        "Pembahasan hanya membahas titik sambung tunggal; fungsi dengan dua titik sambung memerlukan "
        "dua persamaan dan diserahkan pada latihan mandiri.",
        "Subbab ini memakai Bab 9 Subbab B dan Bab 11.",
        "Menyamakan nilai fungsi di titik dengan limit kanan saja, sehingga konstanta ditetapkan dari "
        "satu sisi dan fungsi tetap tidak kontinu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 menetapkan konstanta "
        "kekontinuan.",
    ),
    s(
        "Menetapkan dua konstanta pada dua titik sambung",
        "Pembaca mampu menetapkan dua konstanta yang belum diketahui dari syarat kekontinuan di dua "
        "titik, lalu menyelesaikan sistem persamaannya.",
        [
            "Dua persamaan dari dua titik sambung",
            "Penyelesaian sistem linear dua peubah",
            "Contoh f(x) = x + a untuk x < 1, f(x) = b untuk 1 ≤ x < 3, dan f(x) = 2x + 1 untuk x ≥ 3",
        ],
        "Dua titik sambung memberi dua persamaan, sehingga dua konstanta dapat ditetapkan sekaligus. "
        "Penyelesaiannya adalah sistem linear yang dapat dikerjakan dengan substitusi.",
        "Pertama susun persamaan dari titik sambung pertama, lalu susun persamaan dari titik sambung "
        "kedua, kemudian selesaikan sistemnya dengan substitusi, misalnya titik x = 3 memberi b = 7.",
        "Contoh: f(x) = x + a untuk x < 1, f(x) = b untuk 1 ≤ x < 3, dan f(x) = 2x + 1 untuk x ≥ 3 "
        "kontinu bila b = 7 dan a = 6. Latihan: tentukan a dan b agar f(x) = ax + 1 untuk x < 1, f(x) "
        "= b untuk 1 ≤ x < 2, dan f(x) = x + 4 untuk x ≥ 2 kontinu.",
        "Pembahasan tidak membahas sistem yang tidak mempunyai penyelesaian; bentuk itu hanya "
        "ditandai sebagai kemungkinan dan tidak diuji pada latihan.",
        "Subbab ini memakai Subbab B dan fungsi sepotong Buku 01 Bab 18.",
        "Mengerjakan titik sambung pertama lebih dahulu lalu memakai hasilnya pada titik kedua tanpa "
        "memeriksa kembali titik pertama.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan fungsi sepotong.",
    ),
    s(
        "Latihan terpadu: limit, kekontinuan, dan asimtot dalam satu soal",
        "Pembaca mampu mengerjakan satu soal yang menuntut limit, klasifikasi ketakkontinuan, dan "
        "penentuan asimtot sekaligus.",
        [
            "Pembacaan bentuk fungsi rasional secara menyeluruh",
            "Penentuan asimtot tegak dari penyebut",
            "Contoh f(x) = (x² − 1)/(x² − 4)",
        ],
        "Satu soal terpadu menuntut pembacaan fungsi secara menyeluruh: pembuat nol pembilang memberi "
        "titik potong, pembuat nol penyebut memberi kandidat asimtot, dan faktor sekutu memberi "
        "lubang.",
        "Pertama faktorkan pembilang dan penyebut, lalu tandai faktor sekutu, kemudian tentukan "
        "asimtot dan titik potongnya, misalnya (x² − 1)/(x² − 4) berasimtot x = −2 dan x = 2 tanpa "
        "faktor sekutu.",
        "Contoh: f(x) = (x² − 1)/(x² − 4) berasimtot tegak x = −2 dan x = 2, memotong sumbu x di ±1, "
        "dan berasimtot datar y = 1. Latihan: tentukan asimtot, titik potong, dan lubang f(x) = (x² − "
        "4)/(x² − x − 2).",
        "Pembahasan tidak memakai aturan turunan untuk menentukan asimtot miring; bentuk itu "
        "diserahkan pada Buku 06 dan tidak muncul pada latihan.",
        "Subbab ini memakai Bab 5, Bab 9, dan Bab 12.",
        "Menyebut setiap pembuat nol penyebut sebagai asimtot, padahal pembuat nol yang berfaktor "
        "sekutu hanya menghasilkan lubang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.6 latihan terpadu "
        "limit.",
    ),
    s(
        "Kasus batas: kekontinuan yang tidak dapat dipaksakan dengan satu nilai",
        "Pembaca mampu menyatakan mengapa sebagian ketakkontinuan tidak dapat diperbaiki, lalu "
        "membedakannya dari ketakkontinuan yang dapat diperbaiki.",
        [
            "Ketakkontinuan yang dapat diperbaiki dengan satu nilai",
            "Ketakkontinuan loncat dan tak hingga yang tidak dapat diperbaiki",
            "Contoh (x² − 4)/(x − 2) dan |x|/x di x = 0",
        ],
        "Ketakkontinuan dapat diperbaiki hanya bila limitnya ada. Bila limit kiri dan kanan berbeda "
        "atau tak berhingga, tidak ada satu nilai pun yang dapat menyambung grafiknya.",
        "Pertama hitung limit kiri dan kanannya, lalu bandingkan, kemudian simpulkan dapat atau tidak "
        "dapat diperbaiki, misalnya |x|/x memberi −1 dari kiri dan 1 dari kanan sehingga tidak dapat "
        "diperbaiki.",
        "Contoh: (x² − 4)/(x − 2) dapat diperbaiki dengan menetapkan f(2) = 4, sedangkan |x|/x di x = "
        "0 tidak dapat diperbaiki karena limitnya tidak ada. Latihan: tentukan apakah ketakkontinuan "
        "(x² − 9)/(x − 3) di x = 3 dapat diperbaiki.",
        "Pembahasan tidak membahas penyambungan dengan fungsi sepotong baru; yang dinilai hanya ada "
        "tidaknya satu nilai yang menyambung.",
        "Subbab ini memakai Subbab B dan klasifikasi Bab 10.",
        "Menetapkan nilai fungsi sembarang untuk menutupi ketakkontinuan loncat, sehingga grafiknya "
        "tetap terputus.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 kasus batas kekontinuan.",
    ),
)
