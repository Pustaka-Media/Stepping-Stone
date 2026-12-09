# -*- coding: utf-8 -*-
"""bab04_c17.py — Bab 17 Buku 04: Pemeriksaan Kewajaran Hasil Turunan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pemeriksaan Kewajaran Hasil Turunan",
    "Bab ini mengumpulkan pemeriksaan murah yang dapat dijalankan setelah turunan dihitung, sebelum hasilnya "
    "dipakai. Pemeriksaan ini tidak menggantikan penurunan yang benar, tetapi menangkap sebagian besar kesalahan "
    "tanda, faktor, dan pangkat.",
    s(
        "Memeriksa tanda turunan pada fungsi yang diketahui naik atau turun",
        "Pembaca mampu memakai arah naik atau turun sebuah fungsi untuk menguji tanda turunannya, lalu menyimpulkan "
        "apakah hasil penurunan wajar.",
        [
            "Fungsi yang jelas naik di seluruh domainnya harus berturunan positif",
            "Fungsi yang jelas turun harus berturunan negatif",
            "Contoh e^x dan ln x sebagai pembanding tanda",
        ],
        "Pemeriksaan tanda memanfaatkan pengetahuan tentang bentuk fungsi sebelum menurunkan. Bila arah fungsi sudah "
        "diketahui, tanda turunan yang berlawanan menunjukkan kesalahan.",
        "Pertama tentukan arah fungsi dari bentuknya, lalu periksa tanda turunan hasil hitung, kemudian cari "
        "penyebabnya bila tandanya berlawanan, misalnya e^x selalu naik sehingga turunannya harus positif.",
        "Contoh: turunan e^x yang dilaporkan sebagai −e^x jelas salah karena fungsinya naik. Latihan: periksa tanda "
        "turunan y = ln x yang dilaporkan sebagai −1/x.",
        "Pemeriksaan ini hanya menangkap kesalahan tanda; kesalahan besar kecilnya nilai tidak tertangkap dan diperiksa "
        "pada Subbab B.",
        "Subbab ini memakai tafsiran laju Bab 8 dan menjadi pemeriksaan pertama pada Subbab B sampai F.",
        "Menerima hasil bertanda negatif untuk fungsi yang jelas naik karena bentuk aljabarnya tampak rapi.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §3.2 pemeriksaan tanda turunan.",
    ),
    s(
        "Menguji hasil pada satu titik dengan hasil bagi selisih",
        "Pembaca mampu membandingkan nilai turunan hasil hitung dengan hasil bagi selisih di sekitar sebuah titik, "
        "lalu menilai kewajarannya.",
        [
            "Hasil bagi selisih sebagai hampiran turunan di satu titik",
            "Pemilihan titik yang mudah dihitung",
            "Contoh pemeriksaan turunan x³ di x = 2",
        ],
        "Hasil bagi selisih menghampiri turunan dengan cukup baik pada selang kecil. Perbandingan keduanya menangkap "
        "kesalahan faktor dan kesalahan pangkat yang tidak terlihat dari pemeriksaan tanda.",
        "Pertama pilih titik yang nilainya mudah dihitung, lalu hitung hasil bagi selisih dengan selang kecil, kemudian "
        "bandingkan dengan turunan hasil hitung, misalnya x³ di sekitar x = 2 memberi sekitar 12.",
        "Contoh: turunan x³ di x = 2 adalah 12, dan hasil bagi selisih dengan h = 0,01 memberi 12,06 sehingga hasil 12 "
        "wajar. Latihan: periksa turunan x² di x = 3 yang dilaporkan 9.",
        "Pembahasan tidak membahas taksiran galat hampiran; hal itu dibahas pada Buku 08 Bab 2 dan Bab 3.",
        "Subbab ini memakai definisi turunan Bab 1 dan menjadi pemeriksaan kedua pada Subbab C.",
        "Memilih selang yang terlalu lebar, sehingga selisih hasil bagi besar walaupun turunannya benar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.1 pemeriksaan melalui hasil bagi selisih.",
    ),
    s(
        "Memeriksa satuan dan pangkat hasil turunan",
        "Pembaca mampu memeriksa satuan dan pangkat setiap suku hasil turunan, lalu menunjukkan suku yang tidak "
        "konsisten.",
        [
            "Satuan turunan sebagai hasil bagi satuan keluaran dan masukan",
            "Konsistensi pangkat pada suku-suku sejenis",
            "Contoh pemeriksaan turunan V(r) = (4/3)πr³",
        ],
        "Setiap suku hasil turunan harus memiliki satuan yang sama. Suku yang satuannya berbeda menunjukkan kesalahan "
        "pada penurunan atau pada penulisan soal.",
        "Pertama tulis satuan setiap suku, lalu bandingkan, kemudian periksa pangkat peubahnya, misalnya turunan "
        "V(r) = (4/3)πr³ bersatuan m² terhadap r bersatuan m.",
        "Contoh: V′(r) = 4πr² bersatuan m², dan suku tambahan bersatuan m akan langsung tampak salah. Latihan: periksa "
        "satuan turunan A(r) = πr² terhadap r.",
        "Pembahasan berhenti pada pemeriksaan satuan; penafsiran satuan secara lengkap sudah dibahas pada Bab 8 Subbab "
        "B dan C.",
        "Subbab ini memakai Bab 8 Subbab B dan menjadi pemeriksaan ketiga pada Subbab D.",
        "Menjumlahkan dua suku yang satuannya berbeda karena keduanya berbentuk angka tanpa satuan tertulis.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.7 pemeriksaan satuan.",
    ),
    s(
        "Membandingkan turunan hasil hitung dengan bentuk fungsi asalnya",
        "Pembaca mampu memperkirakan derajat dan bentuk turunan dari bentuk fungsi asalnya, lalu memeriksa apakah hasil "
        "hitung sesuai perkiraan itu.",
        [
            "Penurunan menurunkan derajat polinomial sebanyak satu",
            "Turunan hasil kali memuat dua suku dan turunan hasil bagi memuat pengurangan",
            "Contoh pemeriksaan pada y = x⁴ + 3x dan y = x e^x",
        ],
        "Bentuk turunan dapat diperkirakan sebelum dihitung. Perkiraan itu menjadi pembanding yang cepat dan menangkap "
        "kesalahan struktural seperti hilangnya satu suku.",
        "Pertama perkirakan derajat dan jumlah suku, lalu bandingkan dengan hasil hitung, kemudian periksa suku yang "
        "hilang, misalnya x⁴ + 3x harus menghasilkan derajat tiga dengan dua suku.",
        "Contoh: turunan x⁴ + 3x harus berbentuk ax³ + b, dan turunan x e^x harus memuat dua suku berbentuk e^x. Latihan: "
        "perkirakan bentuk turunan y = x² ln x.",
        "Pembahasan tidak membahas perkiraan bentuk untuk fungsi implisit atau parametrik; keduanya sudah dibahas pada "
        "Buku 07 dan Bab 13.",
        "Subbab ini memakai aturan pangkat dan hasil kali Bab 2 dan Bab 3 dan menjadi pemeriksaan keempat.",
        "Menerima turunan polinomial berderajat sama dengan aslinya karena hasilnya tampak masuk akal.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.2 pemeriksaan bentuk turunan.",
    ),
    s(
        "Menurunkan ulang dengan cara berbeda sebagai pemeriksaan silang",
        "Pembaca mampu memilih cara penurunan kedua yang setara, lalu membandingkan hasilnya dengan cara pertama.",
        [
            "Penyederhanaan lebih dahulu sebagai cara kedua",
            "Diferensiasi logaritmik sebagai pembanding pada hasil kali panjang",
            "Contoh pemeriksaan y = x²(x + 1) dengan dua cara",
        ],
        "Pemeriksaan silang memakai dua jalur yang berbeda untuk fungsi yang sama. Kesepakatan hasil keduanya memberi "
        "keyakinan jauh lebih besar daripada satu kali hitung.",
        "Pertama pilih jalur kedua yang setara, lalu kerjakan sampai bentuk akhirnya, kemudian samakan kedua hasil, "
        "misalnya x²(x + 1) diuraikan menjadi x³ + x² sehingga turunannya 3x² + 2x.",
        "Contoh: y = x²(x + 1) memberi 3x² + 2x baik melalui aturan hasil kali maupun melalui penguraian. Latihan: "
        "periksa y = x/(x + 1) dengan dua cara.",
        "Pembahasan tidak menganjurkan pemeriksaan silang untuk setiap soal; cara ini dipakai pada soal yang hasilnya "
        "diragukan atau dipakai untuk laporan.",
        "Subbab ini memakai Bab 15 Subbab C dan Bab 16 Subbab A dan menjadi pemeriksaan terakhir sebelum pelaporan.",
        "Memakai dua jalur yang sebenarnya sama, sehingga kesalahan yang sama terulang dan pemeriksaan kehilangan "
        "gunanya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §3.3 pemeriksaan silang hasil turunan.",
    ),
    s(
        "Kasus batas: pemeriksaan yang memberi kesan salah",
        "Pembaca mampu mengenali keadaan ketika pemeriksaan kewajaran menyesatkan, lalu memutuskan kapan pemeriksaan "
        "itu tidak dipakai.",
        [
            "Fungsi berosilasi yang tandanya berganti-ganti",
            "Fungsi dengan turunan nol di hampir semua titik yang diperiksa",
            "Contoh pemeriksaan pada sin x dan |x|",
        ],
        "Pemeriksaan kewajaran mengandalkan dugaan tentang bentuk fungsi. Pada fungsi berosilasi atau fungsi dengan "
        "titik tak terturunkan, dugaan itu dapat menyesatkan.",
        "Pertama periksa apakah fungsinya berosilasi atau memiliki titik tak terturunkan, lalu pilih pemeriksaan lain, "
        "kemudian catat alasan pemeriksaan tidak dipakai, misalnya sin x berturunan cos x yang tandanya berganti.",
        "Contoh: tanda turunan sin x memang berganti-ganti, sehingga pemeriksaan tanda tidak dapat dipakai; demikian "
        "pula pada |x| di x = 0. Latihan: tentukan pemeriksaan yang cocok untuk y = x sin x.",
        "Pembahasan berhenti pada pemilihan pemeriksaan; penggolongan titik tak terturunkan sudah dibahas pada Bab 10 "
        "sampai Bab 12.",
        "Subbab ini menutup Bab 17 dan menjadi bahan Bab 18 Subbab D.",
        "Memaksa pemeriksaan tanda pada fungsi berosilasi, lalu menyimpulkan turunannya salah padahal benar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.5 batas pemeriksaan kewajaran.",
    ),
)
