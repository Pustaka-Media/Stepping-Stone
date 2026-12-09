# -*- coding: utf-8 -*-
"""bab07_c11.py — Bab 11 Buku 07: Turunan arccot, arcsec, dan arccsc."""

from _umum import bab, s

BAB = bab(
    "Turunan arccot, arcsec, dan arccsc",
    "Bab ini menghitung turunan arccot, arcsec, dan arccsc, membandingkan tanda hasilnya dengan kelompok "
    "dasar, serta menegaskan konvensi cabang dan pemakaian nilai mutlak pada turunan sekan invers. Ketiga "
    "fungsi ini jarang dipakai, sehingga kesalahan kecil pada tanda dan nilai mutlak mudah lolos tanpa "
    "diperiksa.",
    s(
        "Turunan arccot dan konvensi cabangnya",
        "Pembaca mampu menurunkan arccot beserta tanda hasilnya, lalu menjelaskan mengapa tanda itu "
        "bergantung pada konvensi cabang yang dipilih.",
        [
            "Hasil turunan arccot sebesar −1/(1 + x²)",
            "Dua konvensi cabang arccot yang mengubah tanda hasil",
            "Contoh perbandingan dengan turunan arctan",
        ],
        "Turunan arccot x adalah −1/(1 + x²) pada konvensi cabang (0, π). Konvensi lain memilih cabang "
        "berbeda sehingga tandanya berubah, dan pilihan konvensi harus disebutkan.",
        "Pertama tentukan konvensi cabang yang dipakai, lalu turunkan melalui rumus invers umum, kemudian "
        "periksa tandanya terhadap arctan, misalnya arccot x = π/2 − arctan x pada satu konvensi sehingga "
        "turunannya −1/(1 + x²).",
        "Contoh: dengan arccot x = π/2 − arctan x diperoleh turunan −1/(1 + x²), yang besarnya sama dengan "
        "turunan arctan tetapi tandanya berlawanan. Latihan: turunkan arccot(2x) dan periksa tandanya.",
        "Pembahasan tidak memilih satu konvensi sebagai satu-satunya yang sah; yang dituntut hanya "
        "konsistensi pemakaian konvensi di dalam satu pekerjaan.",
        "Subbab ini memakai rumus invers Bab 9 Subbab B dan melengkapi kelompok dasar Bab 10.",
        "Menyalin turunan arctan untuk arccot tanpa memeriksa tanda, sehingga hasilnya berlawanan dengan "
        "yang seharusnya pada konvensi yang dipakai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 turunan "
        "arccot dan konvensi cabangnya.",
    ),
    s(
        "Nilai mutlak pada turunan arcsec dan arccsc",
        "Pembaca mampu menurunkan arcsec dan arccsc beserta nilai mutlak pada penyebutnya, lalu menjelaskan "
        "asal nilai mutlak itu.",
        [
            "Hasil turunan arcsec sebesar 1/(|x|√(x² − 1))",
            "Hasil turunan arccsc sebesar −1/(|x|√(x² − 1))",
            "Asal nilai mutlak dari tanda sekan yang bergantung pada kuadran",
        ],
        "Nilai mutlak pada turunan arcsec muncul karena sekan bernilai positif di kuadran pertama dan negatif "
        "di kuadran kedua, sedangkan hasil turunannya harus berlaku di kedua cabang sekaligus.",
        "Pertama turunkan melalui rumus invers umum, lalu periksa tanda sekan di kedua bagian domain, "
        "kemudian tulis hasilnya dengan nilai mutlak, misalnya turunan arcsec adalah 1/(|x|√(x² − 1)).",
        "Contoh: turunan arcsec di x = 2 bernilai 1/(2√3) ≈ 0,2887, dan di x = −2 bernilai sama karena "
        "nilai mutlaknya. Latihan: turunkan arccsc(3x).",
        "Pembahasan tidak menurunkan ulang sifat sekan di kedua kuadran; sifat itu sudah dibahas pada Buku 02 "
        "Bab 14 dan hanya dipakai sebagai alasan nilai mutlak.",
        "Subbab ini memakai hasil Subbab A dan menjadi bahan perbandingan Subbab C.",
        "Menghilangkan nilai mutlak pada penyebut, sehingga turunan di x negatif menjadi bertanda salah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 turunan arcsec dan arccsc.",
    ),
    s(
        "Membandingkan tanda hasil dengan kelompok dasar",
        "Pembaca mampu menyusun tabel pembanding tanda keenam turunan invers trigonometri, lalu memakainya "
        "untuk memeriksa hasil sendiri.",
        [
            "Tabel tanda: arcsin positif, arccos negatif, arctan positif, arccot negatif",
            "Tanda arcsec positif dan arccsc negatif pada kedua bagian domain",
            "Contoh pemeriksaan cepat melalui tabel itu",
        ],
        "Tabel pembanding tanda adalah daftar keenam turunan invers trigonometri beserta tandanya. Tabel itu "
        "memudahkan pemeriksaan hasil, karena kekeliruan tanda adalah kesalahan paling sering pada kelompok "
        "fungsi ini.",
        "Pertama tulis hasil turunan yang diperoleh, lalu bandingkan tandanya dengan tabel, kemudian periksa "
        "ulang penurunannya bila tandanya berbeda, misalnya turunan arccos harus negatif di seluruh selang.",
        "Contoh: turunan arccot yang ditulis positif langsung ketahuan keliru dari tabel, dan turunan arccsc "
        "yang ditulis positif juga keliru. Latihan: periksa tanda hasil turunan keenam fungsi itu pada x = 2.",
        "Tabel ini tidak menggantikan penurunan; ia hanya alat pemeriksaan cepat sebelum hasil dipakai lebih "
        "lanjut.",
        "Subbab ini menyatukan Bab 10 dan Bab 11 dalam satu tabel pemeriksaan.",
        "Memakai tabel sebagai pengganti penurunan, sehingga fungsi dengan argumen bersusun diturunkan tanpa "
        "aturan rantai.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 tabel turunan invers "
        "trigonometri.",
    ),
    s(
        "Domain dan batas keberlakuan ketiga turunan",
        "Pembaca mampu menetapkan domain setiap turunan pada kelompok ini, lalu menjelaskan mengapa batasnya "
        "berbeda dari kelompok dasar.",
        [
            "Domain arcsec dan arccsc: |x| > 1 sehingga penyebutnya tak pernah nol",
            "Domain arccot: seluruh bilangan karena penyebutnya 1 + x²",
            "Contoh pemeriksaan nilai di x = 1 dan x = 0,5 pada arcsec",
        ],
        "Domain turunan pada kelompok ini berbeda-beda. Turunan arcsec dan arccsc hanya berlaku untuk |x| > 1, "
        "sedangkan turunan arccot berlaku di seluruh bilangan.",
        "Pertama periksa penyebut hasil turunan, lalu tentukan nilai yang membuatnya nol atau tak terdefinisi, "
        "kemudian tuliskan domainnya, misalnya arcsec memerlukan |x| > 1.",
        "Contoh: turunan arcsec tidak terdefinisi di x = 1 dan tidak berlaku untuk |x| < 1, sedangkan turunan "
        "arccot terdefinisi di semua x. Latihan: tentukan domain turunan arccsc(2x).",
        "Pembahasan hanya pada penetapan domain; perilaku grafik di dekat batas domain dibahas pada Bab 19.",
        "Subbab ini melengkapi Subbab A dan B dan menyiapkan pemeriksaan pada Subbab E.",
        "Memakai turunan arcsec di x = 0,5 tanpa memeriksa domain, padahal di sana fungsinya tidak "
        "terdefinisi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 domain "
        "turunan fungsi invers trigonometri.",
    ),
    s(
        "Kasus batas: turunan yang berubah tanda di antara dua cabang",
        "Pembaca mampu menunjukkan bahwa turunan arcsec dan arccsc berubah tanda di antara cabang positif dan "
        "negatif, lalu menjelaskan cara menuliskannya dengan benar.",
        [
            "Dua cabang arcsec: x ≥ 1 dan x ≤ −1",
            "Penulisan hasil dengan nilai mutlak yang menyatukan kedua cabang",
            "Contoh perbandingan penulisan dengan dan tanpa nilai mutlak",
        ],
        "Perubahan tanda antara dua cabang adalah keadaan ketika hasil turunan berbeda tanda pada x positif "
        "dan x negatif. Nilai mutlak pada penyebut menyatukan kedua bentuk itu menjadi satu rumus.",
        "Pertama hitung turunan pada cabang positif, lalu hitung pada cabang negatif, kemudian bandingkan "
        "hasilnya dan tuliskan bentuk bersamanya, misalnya arcsec memberi 1/(x√(x² − 1)) di cabang positif "
        "dan −1/(x√(x² − 1)) di cabang negatif.",
        "Contoh: di x = 2 turunan arcsec bernilai 1/(2√3), dan di x = −2 bernilai 1/(2√3) pula karena |x| = 2, "
        "sehingga penulisan tanpa nilai mutlak akan memberi tanda berlawanan. Latihan: periksa penulisan "
        "turunan arccsc di x = −3.",
        "Pembahasan berhenti pada penyatuan penulisan; turunan fungsi invers trigonometri yang lebih rumit "
        "dibahas sejauh diperlukan pada Bab 12.",
        "Subbab ini menutup Bab 11 dan menegaskan pentingnya nilai mutlak.",
        "Menuliskan satu rumus tanpa nilai mutlak lalu memakainya di kedua cabang, sehingga turunan di x "
        "negatif bertanda salah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.8 penyatuan dua cabang turunan sekan "
        "invers.",
    ),
)
