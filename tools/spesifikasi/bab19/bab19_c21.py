# -*- coding: utf-8 -*-
"""bab19_c21.py — Bab 21 Buku 19: Aplikasi Terpadu: Luas, Massa, dan Pusat Massa dalam Satu Masalah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.5 dan §15.6 aplikasi terpadu."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.6 aplikasi terpadu."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.2: Applications*, bagian aplikasi gabungan."

BAB = bab(
    "Aplikasi Terpadu: Luas, Massa, dan Pusat Massa dalam Satu Masalah",
    "Bab ini menyelesaikan satu wilayah yang menuntut ketiga besaran dengan data yang saling terkait.",
    "Tanpa momen inersia; besaran yang dihitung dibatasi pada luas, massa, dan pusat massa.",
    s(
        "Menetapkan wilayah dan data kepadatan",
        "Pembaca mampu menetapkan wilayah dan data kepadatan, lalu menuliskan keduanya dalam satu model.",
        [
            "Wilayah dari batas kurva",
            "Kepadatan sebagai fungsi dua peubah",
            "Contoh segitiga (0, 0), (2, 0), (0, 2) dengan kepadatan 1 + x + y",
        ],
        "Model masalah memuat wilayah dan kepadatan sekaligus. Wilayah ditulis dengan ketaksamaan batas, sedangkan kepadatan "
        "ditulis sebagai fungsi yang berlaku pada seluruh wilayah itu.",
        "Pertama tuliskan batas wilayahnya, lalu tuliskan kepadatannya, kemudian periksa kesesuaian keduanya, misalnya "
        "segitiga dengan kepadatan 1 + x + y.",
        "Contoh: segitiga dengan titik (0, 0), (2, 0), dan (0, 2) memiliki batas y dari 0 sampai 2 − x. Latihan: tuliskan "
        "wilayah yang sama dengan tipe II.",
        "Pembahasan tidak membahas kepadatan yang berbeda antarbagian wilayah; kepadatan dianggap satu fungsi.",
        "Subbab ini memakai wilayah tipe I Bab 4 dan kepadatan Bab 9.",
        "Menuliskan kepadatan pada wilayah yang lebih luas daripada wilayah pelatnya, sehingga massanya kelebihan.",
        S1,
    ),
    s(
        "Menghitung luas wilayah",
        "Pembaca mampu menghitung luas wilayah, lalu memakainya sebagai pemeriksa massa.",
        [
            "Integran tetap 1 pada wilayah",
            "Pemeriksaan dengan rumus luas segitiga",
            "Contoh segitiga dengan alas 2 dan tinggi 2",
        ],
        "Luas wilayah dihitung lebih dahulu karena menjadi pembanding massa. Pada segitiga, luasnya diperiksa dengan rumus "
        "setengah alas kali tinggi.",
        "Pertama tuliskan batasnya, lalu integralkan fungsi 1, kemudian periksa dengan rumus bangunnya, misalnya segitiga "
        "dengan alas 2 dan tinggi 2.",
        "Contoh: segitiga (0, 0), (2, 0), (0, 2) memiliki luas 2, sama dengan setengah alas kali tinggi. Latihan: hitung luas "
        "segitiga (0, 0), (3, 0), (0, 3).",
        "Pembahasan tidak membahas luas permukaan lengkung; bentuk itu menjadi milik Buku 21.",
        "Subbab ini memakai luas wilayah Bab 7 dan Subbab A.",
        "Memakai luas bangun luar sebagai luas wilayah, sehingga pemeriksaan massanya ikut salah.",
        S2,
    ),
    s(
        "Menghitung massa dan momen",
        "Pembaca mampu menghitung massa dan momen, lalu memastikan satuannya sesuai.",
        [
            "Massa sebagai integral kepadatan",
            "Momen terhadap kedua sumbu",
            "Contoh kepadatan 1 + x + y pada segitiga",
        ],
        "Massa dihitung dari integral kepadatan, sedangkan momen dihitung dari kepadatan dikali jarak ke sumbunya. Keduanya "
        "memakai wilayah yang sama.",
        "Pertama hitung massanya, lalu hitung kedua momennya, kemudian periksa satuannya, misalnya kepadatan 1 + x + y pada "
        "segitiga.",
        "Contoh: kepadatan 1 + x + y pada segitiga tersebut memberi massa 14/3 dan momen 10/3 pada kedua sumbu. Latihan: "
        "hitung massa untuk kepadatan 2 + x pada segitiga yang sama.",
        "Pembahasan tidak membahas kepadatan yang berubah tanda; kepadatan selalu positif.",
        "Subbab ini memakai massa dan momen Bab 9 serta Subbab B.",
        "Menghitung momen dengan lengan yang tertukar, sehingga pusat massanya bercermin.",
        S3,
    ),
    s(
        "Menentukan pusat massa dan menafsirkannya",
        "Pembaca mampu menentukan pusat massa, lalu menafsirkan letaknya bagi keseimbangan pelat.",
        [
            "Pusat massa sebagai momen dibagi massa",
            "Pemeriksaan letak di dalam wilayah",
            "Contoh pusat massa (5/7; 5/7)",
        ],
        "Pusat massa adalah momen dibagi massa pada kedua arah. Letaknya menandakan titik tempat pelat seimbang bila "
        "ditumpu di titik itu.",
        "Pertama bagi momen dengan massanya, lalu periksa letaknya di dalam wilayah, kemudian tafsirkan, misalnya pusat massa "
        "(5/7; 5/7).",
        "Contoh: kepadatan 1 + x + y pada segitiga tersebut memberi pusat massa (5/7; 5/7) yang bergeser ke sisi miring. "
        "Latihan: tafsirkan pergeseran itu bila kepadatannya seragam.",
        "Pembahasan tidak membahas kestabilan pelat secara mekanika; tafsir dibatasi pada letak titik seimbang.",
        "Subbab ini memakai pusat massa Bab 9 dan Subbab C.",
        "Menyimpulkan pusat massa di titik berat segitiga, padahal kepadatannya tidak seragam.",
        S1,
    ),
    s(
        "Pemeriksaan menyeluruh ketiga besaran",
        "Pembaca mampu memeriksa ketiga besaran secara menyeluruh, lalu menolak hasil yang tidak konsisten.",
        [
            "Massa terletak antara kepadatan terkecil dan terbesar dikali luas",
            "Pusat massa di dalam wilayah",
            "Konsistensi satuan",
        ],
        "Ketiga besaran diperiksa bersama: massa harus terletak di antara kedua batas taksirannya, pusat massa harus di "
        "dalam wilayah, dan satuannya harus konsisten.",
        "Pertama periksa massa dengan taksiran, lalu periksa letak pusat massanya, kemudian periksa satuannya, misalnya massa "
        "14/3 pada luas 2.",
        "Contoh: massa 14/3 terletak antara 2·1 dan 2·5 sehingga masuk akal bagi kepadatan 1 + x + y. Latihan: periksa hasil "
        "massa 12 untuk kasus yang sama.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan pemeriksaan Bab 6.",
        "Menerima massa yang melebihi batas taksirannya karena momennya sudah benar.",
        S2,
    ),
    s(
        "Kasus batas: wilayah dengan kepadatan tetap",
        "Pembaca mampu menangani kasus kepadatan tetap, lalu menjelaskan hubungannya dengan titik berat.",
        [
            "Pusat massa yang berimpit dengan titik berat",
            "Penyederhanaan karena kepadatan dapat dikeluarkan",
            "Contoh kepadatan tetap 2 pada segitiga",
        ],
        "Pada kepadatan tetap, pusat massa berimpit dengan titik berat wilayahnya karena kepadatan dapat dikeluarkan dari "
        "integral. Kasus itu menjadi pemeriksa hasil pada kepadatan tidak tetap.",
        "Pertama keluarkan kepadatan tetapnya, lalu hitung titik berat wilayahnya, kemudian bandingkan dengan hasil kepadatan "
        "tidak tetap, misalnya kepadatan tetap 2 pada segitiga.",
        "Contoh: kepadatan tetap 2 pada segitiga tersebut memberi pusat massa (2/3; 2/3), yaitu titik beratnya. Latihan: "
        "bandingkan dengan hasil (5/7; 5/7) pada kepadatan 1 + x + y.",
        "Pembahasan tidak membahas kepadatan tetap yang hanya berlaku pada sebagian wilayah; bentuk itu dipecah.",
        "Subbab ini memakai Subbab D dan menutup rangkaian aplikasi terpadu.",
        "Menyimpulkan pusat massa sama dengan titik berat meskipun kepadatannya berubah.",
        S3,
    ),
)
