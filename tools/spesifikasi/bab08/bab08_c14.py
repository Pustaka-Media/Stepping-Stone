# -*- coding: utf-8 -*-
"""bab08_c14.py — Bab 14 Buku 08: Galat Pembulatan dan Propagasi Galat dalam Hitungan Nyata."""

from _umum import bab, s

BAB = bab(
    "Galat Pembulatan dan Propagasi Galat dalam Hitungan Nyata",
    "Bab ini menghitung pengaruh pembulatan operasi hitung terhadap galat akhir sebuah perhitungan berantai. "
    "Pesan utamanya sederhana: galat kecil pada masukan dapat membesar, mengecil, atau berbalik tanda setelah "
    "melewati beberapa operasi.",
    s(
        "Galat pembulatan pada satu operasi",
        "Pembaca mampu menaksir galat pembulatan satu operasi hitung, lalu menyatakan batasnya.",
        [
            "Batas galat pembulatan dari banyaknya angka yang disimpan",
            "Pembulatan setengah ke atas sebagai aturan yang dipakai",
            "Contoh pembulatan 1/3 pada empat angka",
        ],
        "Galat pembulatan adalah selisih antara nilai yang disimpan dan nilai sebenarnya akibat keterbatasan angka. "
        "Besarnya paling besar setengah satuan angka terakhir yang disimpan.",
        "Pertama tentukan banyak angka yang disimpan, lalu tetapkan satuan angka terakhirnya, kemudian ambil "
        "setengahnya sebagai batas galat, misalnya 1/3 pada empat angka memberi 0,3333 dengan batas galat "
        "0,00005.",
        "Contoh: 2/3 pada tiga angka disimpan sebagai 0,667 dengan galat 0,00033, sedangkan batasnya 0,0005 "
        "sehingga pembulatannya masih aman. Latihan: taksir galat pembulatan π pada dua dan empat angka.",
        "Pembahasan tidak membahas representasi bilangan di dalam komputer; yang dibahas hanya pembulatan pada "
        "hitungan tangan dan lembar hitung.",
        "Subbab ini memakai Subbab A Bab 1 dan menjadi dasar Subbab B sampai E.",
        "Menganggap pembulatan tidak menimbulkan galat karena angkanya tampak rapi, padahal setiap pembulatan "
        "menyimpan selisih.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 galat pembulatan.",
    ),
    s(
        "Propagasi galat pada penjumlahan dan pengurangan",
        "Pembaca mampu menghitung batas galat hasil penjumlahan dan pengurangan dari batas galat masukannya, lalu "
        "menjelaskan mengapa pengurangan dapat memperbesar galat relatif.",
        [
            "Batas galat jumlah: jumlah batas galat masing-masing",
            "Pengurangan dua bilangan berdekatan yang memperbesar galat relatif",
            "Contoh 1,234 − 1,232 dengan galat masing-masing 0,0005",
        ],
        "Propagasi galat adalah perambatan galat dari masukan ke hasil. Pada penjumlahan dan pengurangan, batas "
        "galat hasil adalah jumlah batas galat semua masukannya.",
        "Pertama catat batas galat setiap masukan, lalu jumlahkan untuk memperoleh batas galat hasil, kemudian "
        "periksa galat relatifnya bila hasilnya kecil, misalnya 1,234 − 1,232 = 0,002 dengan batas galat 0,001.",
        "Contoh: selisih 1,234 − 1,232 bernilai 0,002 tetapi batas galatnya 0,001, sehingga galat relatifnya "
        "mencapai 50%. Latihan: hitung batas galat dan galat relatif 5,67 − 5,65 dengan dua angka di belakang koma.",
        "Pembahasan hanya memakai aturan jumlah batas; pembahasan galat dalam arti statistika tidak dipakai karena "
        "di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C serta D.",
        "Menganggap pengurangan tidak menambah galat karena angkanya lebih kecil, padahal galat relatifnya justru "
        "membesar.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 propagasi galat pada "
        "penjumlahan.",
    ),
    s(
        "Propagasi galat pada perkalian dan pembagian",
        "Pembaca mampu menghitung batas galat relatif hasil perkalian dan pembagian, lalu memakainya untuk menilai "
        "ketelitian hasil.",
        [
            "Batas galat relatif perkalian: jumlah galat relatif masukan",
            "Batas galat relatif pembagian: juga jumlah galat relatif masukan",
            "Contoh 2,54 × 3,16 dengan galat masing-masing 0,005",
        ],
        "Pada perkalian dan pembagian, yang dijumlahkan bukan galat absolut melainkan galat relatif. Akibatnya hasil "
        "perkalian tidak dapat lebih teliti daripada masukan yang paling kasar.",
        "Pertama hitung galat relatif setiap masukan, lalu jumlahkan, kemudian kalikan dengan hasil untuk memperoleh "
        "batas galat absolutnya, misalnya 2,54 × 3,16 = 8,0264 dengan galat relatif sekitar 0,0036.",
        "Contoh: 2,54 × 3,16 dengan galat relatif masing-masing 0,002 dan 0,0016 memberi galat relatif hasil sekitar "
        "0,0036 sehingga hasilnya 8,03 ± 0,03. Latihan: hitung batas galat hasil 12,5/3,2 dengan galat relatif "
        "masing-masing 0,004.",
        "Pembahasan tidak membahas korelasi antar-masukan; seluruh masukan dianggap bebas sehingga batasnya "
        "dijumlahkan langsung.",
        "Subbab ini memakai Subbab B sebagai pembanding dan menjadi bahan Subbab D.",
        "Menjumlahkan galat absolut pada perkalian, sehingga batas galat hasilnya terlalu kecil.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 galat relatif pada "
        "perkalian.",
    ),
    s(
        "Propagasi galat melalui fungsi: diferensial sebagai alat",
        "Pembaca mampu memakai diferensial untuk menaksir galat hasil sebuah fungsi ketika masukannya bergalat, "
        "lalu menyatakan hasilnya dalam bentuk batas.",
        [
            "Bentuk taksiran galat: |dy| ≈ |f′(x)| |dx|",
            "Pemakaian batas turunan pada seluruh selang masukan",
            "Contoh galat luas lingkaran akibat galat jari-jari",
        ],
        "Propagasi melalui fungsi adalah perambatan galat masukan menjadi galat keluaran melalui turunan fungsi. "
        "Besarnya galat keluaran sebanding dengan galat masukan dikalikan besar turunannya.",
        "Pertama tentukan fungsi yang mengubah masukan menjadi keluaran, lalu hitung turunannya, kemudian kalikan "
        "dengan batas galat masukan, misalnya L = πr² memberi |dL| ≈ 2πr|dr|.",
        "Contoh: jari-jari 10 cm dengan galat 0,05 cm memberi galat luas sekitar 2π(10)(0,05) ≈ 3,14 cm². "
        "Latihan: taksir galat isi bola berjari-jari 5 cm dengan galat 0,02 cm.",
        "Pembahasan hanya memakai turunan pertama; galat orde lebih tinggi diabaikan dan pengabaian itu sah selama "
        "galat masukannya kecil.",
        "Subbab ini memakai diferensial Bab 2 Subbab B dan menjadi bahan Subbab E.",
        "Mengalikan galat masukan dengan fungsi itu sendiri, bukan dengan turunannya, sehingga taksiran galatnya "
        "salah besar.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 propagasi galat melalui diferensial.",
    ),
    s(
        "Kasus batas: galat yang saling membatalkan dan galat yang saling memperkuat",
        "Pembaca mampu menunjukkan keadaan ketika galat dua masukan saling membatalkan, lalu menjelaskan mengapa "
        "batas jumlah galat tetap dipakai.",
        [
            "Contoh pengurangan dua bilangan yang galatnya berlawanan tanda",
            "Batasan batas galat: selalu menganggap kasus terburuk",
            "Contoh perhitungan yang hasil sebenarnya lebih teliti daripada batasnya",
        ],
        "Galat yang saling membatalkan adalah keadaan ketika galat dua masukan berlawanan tanda sehingga hasilnya "
        "lebih teliti daripada batas. Karena tanda galat tidak diketahui, batas galat tetap disusun untuk kasus "
        "terburuk.",
        "Pertama hitung batas galat menurut aturan, lalu bandingkan dengan galat sebenarnya bila tanda galatnya "
        "diketahui, kemudian simpulkan bahwa batas tetap sah tetapi tidak ketat, misalnya 1,234 − 1,232 dengan galat "
        "berlawanan tanda memberi hasil yang lebih teliti.",
        "Contoh: bila kedua bilangan dibulatkan ke bawah, selisihnya justru lebih teliti daripada batas 0,001, "
        "sedangkan bila satu ke atas dan satu ke bawah, hasilnya tepat pada batas itu. Latihan: susun contoh "
        "penjumlahan yang galatnya saling memperkuat.",
        "Pembahasan berhenti pada pembedaan batas dan galat sebenarnya; penanganan galat secara statistika tidak "
        "dibahas karena di luar cakupan.",
        "Subbab ini menutup Bab 14 dan menegaskan bahwa batas galat selalu bersifat konservatif.",
        "Menyimpulkan batas galat salah karena hasil sebenarnya lebih teliti, padahal batas itu memang disusun untuk "
        "kasus terburuk.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.2 pembatalan galat dan batas "
        "terburuk.",
    ),
)
