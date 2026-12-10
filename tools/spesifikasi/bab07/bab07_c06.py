# -*- coding: utf-8 -*-
"""bab07_c06.py — Bab 6 Buku 07: Titik Singular dan Geometri Kurva Implisit."""

from _umum import bab, s

BAB = bab(
    "Titik Singular dan Geometri Kurva Implisit",
    "Bab ini mengenali titik pada kurva implisit yang turunannya tidak ada atau tidak tunggal, beserta "
    "bentuk geometrinya seperti simpul dan puncak tajam. Pekerjaannya bertumpu pada satu pemeriksaan, "
    "yaitu apakah pembilang dan penyebut hasil turunan sama-sama nol, lalu dilanjutkan dengan membaca "
    "bentuk kurva di sekitarnya.",
    s(
        "Mengenali titik singular melalui bentuk 0/0",
        "Pembaca mampu menemukan titik singular pada kurva implisit dengan memeriksa titik tempat "
        "pembilang dan penyebut hasil turunan sama-sama nol.",
        [
            "Syarat titik singular: terletak pada kurva sekaligus membuat penyebut turunan nol",
            "Contoh y² = x³ di titik asal",
            "Pembedaan titik singular dari titik bergaris singgung tegak biasa",
        ],
        "Titik singular adalah titik pada kurva yang membuat hasil turunan implisit berbentuk 0/0. Titik "
        "itu harus memenuhi persamaan kurva, tetapi arah kurvanya belum dapat ditetapkan dari rumus "
        "turunan.",
        "Pertama hitung hasil turunan implisit, lalu cari titik yang membuat penyebutnya nol, kemudian "
        "periksa apakah titik itu terletak pada kurva, misalnya y² = x³ memberi y′ = 3x²/(2y) yang "
        "berbentuk 0/0 di (0, 0).",
        "Contoh: kurva y² = x³ mempunyai titik singular di (0, 0), sedangkan lingkaran x² + y² = 25 tidak "
        "mempunyai titik singular walaupun ada titik bergaris singgung tegak. Latihan: cari titik singular "
        "pada y² = x²(x + 1).",
        "Pembahasan hanya menetapkan keberadaan titik singular; penggolongan bentuknya dikerjakan pada "
        "Subbab B sampai D, dan pemeriksaan lanjut dengan turunan parsial ditunda ke Bab 16.",
        "Subbab ini memakai Bab 3 Subbab E dan menjadi dasar Subbab B sampai E.",
        "Menyebut setiap titik dengan penyebut nol sebagai titik singular, padahal pada lingkaran titik itu "
        "hanya bergaris singgung tegak dan arahnya tetap jelas.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 titik "
        "singular kurva implisit.",
    ),
    s(
        "Puncak tajam dan bentuknya",
        "Pembaca mampu mengenali puncak tajam pada kurva implisit dengan membandingkan arah cabang di kedua "
        "sisi titik singular.",
        [
            "Ciri puncak tajam: kedua cabang datang dari arah yang sama lalu berbalik",
            "Contoh y² = x³ yang berpuncak tajam di titik asal menghadap ke kanan",
            "Pemeriksaan melalui penyelesaian y sebagai akar x",
        ],
        "Puncak tajam adalah titik singular tempat kurva membentuk satu ujung runcing, karena kedua "
        "cabangnya datang dari arah yang sama lalu berbalik. Bahasanya berasal dari bentuk yang menyerupai "
        "paruh burung.",
        "Pertama selesaikan y sebagai akar, lalu periksa tanda kedua cabangnya di satu sisi titik, kemudian "
        "simpulkan bentuknya, misalnya y = ±x^{3/2} untuk x ≥ 0 memberi dua cabang yang bertemu di titik "
        "asal.",
        "Contoh: y² = x³ hanya terdefinisi untuk x ≥ 0 dan kedua cabangnya bertemu tegak lurus sumbu x di "
        "(0, 0), membentuk puncak tajam. Latihan: tentukan bentuk titik asal pada y² = x⁵.",
        "Pembahasan memakai penyelesaian akar sebagai alat pemeriksaan, bukan sebagai cara umum; kurva "
        "yang tidak dapat diselesaikan diperiksa dengan uji titik seperti pada Subbab D.",
        "Subbab ini memakai Subbab A dan menjadi bahan pembanding Subbab C.",
        "Menyebut puncak tajam sebagai titik belok, padahal titik belok menuntut kurva yang melewati titik "
        "itu, bukan berbalik di sana.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 bentuk puncak tajam kurva implisit.",
    ),
    s(
        "Simpul dan perpotongan diri",
        "Pembaca mampu mengenali simpul pada kurva implisit, yaitu titik tempat kurva melewati dirinya "
        "sendiri dengan dua arah berbeda.",
        [
            "Ciri simpul: dua cabang datang dan pergi dengan arah berbeda",
            "Contoh y² = x²(x + 1) yang bersimpul di titik asal",
            "Pembedaan simpul dari puncak tajam melalui jumlah arah",
        ],
        "Simpul adalah titik singular tempat kurva melewati dirinya sendiri, sehingga di titik itu terdapat "
        "dua arah datang yang berbeda. Berbeda dari puncak tajam, kurva di simpul melanjutkan perjalanannya "
        "melewati titik itu.",
        "Pertama tuliskan persamaan dalam bentuk y = ±√(…) untuk melihat dua cabang, lalu periksa "
        "kemiringan kedua cabang di titik singular, kemudian simpulkan bentuknya, misalnya y² = x²(x + 1) "
        "memberi y = ±x√(x + 1) dengan kemiringan ±1 di titik asal.",
        "Contoh: y² = x²(x + 1) bersimpul di (0, 0) dengan dua garis singgung y = x dan y = −x, sedangkan "
        "y² = x³ berpuncak tajam dengan satu arah saja. Latihan: periksa apakah y² = x²(1 − x) bersimpul di "
        "titik asal.",
        "Pembahasan tidak membahas penghitungan kemiringan cabang melalui deret; cara yang dipakai hanya "
        "penyelesaian akar dan uji titik.",
        "Subbab ini memakai Subbab B sebagai pembanding dan menyiapkan penggolongan pada Subbab D.",
        "Menganggap kurva bersimpul sebagai dua kurva terpisah, sehingga titik potongnya tidak diakui "
        "sebagai bagian dari satu kurva.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 simpul pada kurva implisit.",
    ),
    s(
        "Pemeriksaan bentuk melalui uji titik di sekitar singularitas",
        "Pembaca mampu memeriksa bentuk kurva di sekitar titik singular dengan menguji titik pada beberapa "
        "arah, tanpa memerlukan penyelesaian akar.",
        [
            "Pemilihan arah uji: mendatar, tegak, dan dua arah miring",
            "Pembacaan hasil uji sebagai peta keberadaan kurva di sekitar titik",
            "Contoh uji titik pada x² − y² = 0 dan pada x² + y² = 0",
        ],
        "Uji titik di sekitar singularitas adalah pemeriksaan keberadaan kurva pada arah tertentu dengan "
        "memasukkan nilai x atau y yang sangat dekat ke titik singular. Hasilnya memberi peta kasar bentuk "
        "kurva tanpa menyelesaikan persamaan.",
        "Pertama pilih beberapa arah dari titik singular, lalu uji apakah persamaan mempunyai jawaban nyata "
        "pada arah itu, kemudian susun petanya, misalnya x² − y² = 0 memberi dua garis lurus sedangkan "
        "x² + y² = 0 hanya memberi satu titik.",
        "Contoh: pada x² + y² = 0 hanya titik (0, 0) yang memenuhi, sehingga kurvanya berupa titik tunggal, "
        "sedangkan pada x² − y² = 0 kurvanya dua garis yang berpotongan. Latihan: uji bentuk x² + 4y² = 0 di "
        "sekitar titik asal.",
        "Pembahasan hanya memakai uji titik sederhana; pembacaan bentuk melalui suku berderajat terendah "
        "tidak dituntut, dan pemeriksaan dengan turunan parsial menjadi isi Bab 16.",
        "Subbab ini memakai uji titik Buku 02 Bab 3 dan menjadi alat Subbab E.",
        "Menyimpulkan bentuk kurva dari satu arah uji saja, sehingga kurva yang hanya hidup di arah lain "
        "dikira tidak ada.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.5 pemeriksaan "
        "bentuk di sekitar titik singular.",
    ),
    s(
        "Kasus batas: kurva yang hanya berupa satu titik atau satu garis",
        "Pembaca mampu menunjukkan persamaan implisit yang kurvanya bukan lengkung sama sekali, lalu "
        "menjelaskan mengapa pemeriksaan turunan tidak bermakna pada kurva semacam itu.",
        [
            "Contoh x² + y² = 0 yang kurvanya satu titik",
            "Contoh x² − y² = 0 yang kurvanya dua garis berpotongan",
            "Akibatnya pada pemakaian dy/dx: tidak ada lengkung yang dapat disinggung",
        ],
        "Kurva merosot adalah persamaan implisit yang himpunan penyelesaiannya bukan lengkung, melainkan "
        "titik tunggal, garis, atau gabungan beberapa garis. Pada kurva semacam itu pemeriksaan kemiringan "
        "tidak berlaku umum.",
        "Pertama periksa apakah persamaan dapat difaktorkan, lalu tentukan himpunan penyelesaiannya, "
        "kemudian simpulkan bentuknya, misalnya x² − y² = (x − y)(x + y) = 0 memberi dua garis y = x dan "
        "y = −x.",
        "Contoh: x² + y² = 0 hanya dipenuhi (0, 0) sehingga kurvanya satu titik, dan x² − y² = 0 memberi dua "
        "garis lurus, bukan lengkung. Latihan: tentukan bentuk kurva x² − 4y² = 0.",
        "Pembahasan berhenti pada pengenalan kurva merosot; penggolongan lengkap irisan kerucut sudah "
        "dibahas pada Buku 02 Bab 11 dan tidak diulang.",
        "Subbab ini menutup Bab 6 dan menyiapkan audit cabang pada Bab 7.",
        "Menggambar kurva merosot sebagai elips atau hiperbola karena bentuk persamaannya mirip, padahal "
        "himpunan penyelesaiannya hanya titik atau garis.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 kurva merosot pada persamaan "
        "implisit.",
    ),
)
