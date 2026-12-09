# -*- coding: utf-8 -*-
"""bab05_c12.py — Bab 12 Buku 05: Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Optimasi dalam Fisika: Daya dan Efisiensi",
    "Bab ini mengoptimalkan daya yang dipindahkan dan efisiensi sebuah sistem dengan menurunkan "
    "rumus terhadap satu parameter rangkaian atau mesin, lalu memeriksa hasilnya dengan satuan "
    "dan dengan batas fisis yang wajar. Hukum rangkaian yang dipakai, yaitu hukum Ohm dan hukum "
    "daya listrik, diambil dari cabang Kelistrikan dan tidak diturunkan ulang.",
    s(
        "Daya pada beban sebagai fungsi hambatan beban",
        "Pembaca mampu menyusun daya yang diserap sebuah beban sebagai fungsi hambatan beban, "
        "lalu menentukan nilai hambatan yang membuat dayanya terbesar.",
        [
            "Susunan arus I = V/(R + r) pada rangkaian sumber V dengan hambatan dalam r",
            "Daya beban P(R) = I²R sehingga P(R) = V²R/(R + r)²",
            "Penurunan P′(R) = 0 menjadi R = r beserta nilai daya terbesarnya V²/(4r)",
        ],
        "Daya yang diserap beban berhambatan R pada rangkaian dengan sumber V dan hambatan dalam "
        "r adalah P(R) = V²R/(R + r)². Daya itu terbesar ketika R = r, dan keadaan itu disebut "
        "kesesuaian hambatan.",
        "Pertama tulis arus dari hukum Ohm, lalu susun daya beban, kemudian turunkan terhadap R "
        "dan selesaikan P′(R) = 0, misalnya V = 12 volt dan r = 2 ohm memberi P′(R) = 0 pada "
        "R = 2 ohm dengan daya 18 watt.",
        "Contoh: sumber 12 volt berhambatan dalam 2 ohm memberi daya terbesar 18 watt pada beban "
        "2 ohm, sedangkan beban 6 ohm hanya menerima 13,5 watt. Latihan: tentukan hambatan beban "
        "yang menyerap daya terbesar pada sumber 9 volt berhambatan dalam 1,5 ohm beserta dayanya.",
        "Pembahasan berbatas pada rangkaian arus searah dengan satu sumber dan beban resistif; "
        "rangkaian arus bolak-balik dan beban reaktif tidak dibahas, sedangkan hukum Ohm yang "
        "dipakai menjadi bahan cabang Kelistrikan.",
        "Subbab ini menjadi pola bagi Subbab B sampai E dan memakai bentuk fungsi rasional Bab 5 "
        "sebagai pembanding hasil.",
        "Menyimpulkan daya terbesar terjadi pada hambatan beban paling besar, padahal setelah "
        "R = r daya justru menurun kembali.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 contoh daya listrik pada beban.",
    ),
    s(
        "Efisiensi rangkaian dan trade-off dengan daya",
        "Pembaca mampu menghitung efisiensi rangkaian sebagai nisbah daya beban terhadap daya "
        "total, lalu menunjukkan bahwa efisiensi tertinggi tidak berimpit dengan daya terbesar.",
        [
            "Rumus efisiensi η = R/(R + r) pada rangkaian sumber tunggal",
            "Perbandingan daya terbesar di R = r dengan efisiensi 50 persen",
            "Pembacaan efisiensi ketika R jauh lebih besar daripada r",
        ],
        "Efisiensi rangkaian adalah nisbah daya yang diserap beban terhadap daya total yang "
        "dikeluarkan sumber, yaitu η = R/(R + r). Pada kesesuaian hambatan R = r efisiensinya "
        "tepat 50 persen.",
        "Pertama hitung daya total V²/(R + r), lalu bagi daya beban dengan daya total, kemudian "
        "amati kecenderungannya ketika R membesar, misalnya R = 2 ohm dan r = 2 ohm memberi "
        "η = 0,5 sedangkan R = 18 ohm memberi η = 0,9.",
        "Contoh: pada r = 2 ohm, beban 2 ohm memberi daya terbesar 18 watt dengan efisiensi 50 "
        "persen, sedangkan beban 18 ohm hanya menerima 6,48 watt tetapi efisiensinya 90 persen. "
        "Latihan: tentukan efisiensi beban 8 ohm pada r = 2 ohm dan bandingkan dengan dayanya.",
        "Pembahasan dibatasi pada rugi daya di hambatan dalam; rugi daya pada saluran panjang dan "
        "pada mesin berputar tidak dibahas, sedangkan model saluran transmisi menjadi bahan "
        "cabang Kelistrikan.",
        "Subbab ini menunjukkan bahwa optimasi dua sasaran dapat memberi jawaban berbeda, sehingga "
        "sasaran wajib dinyatakan lebih dahulu sebagaimana ditegaskan pada Bab 1 Subbab A.",
        "Menganggap daya terbesar selalu berarti efisiensi terbaik, padahal pada R = r efisiensi "
        "baru mencapai 50 persen.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 efisiensi dan rugi daya.",
    ),
    s(
        "Daya maksimum pada saluran dengan hambatan tetap",
        "Pembaca mampu mengoptimalkan daya yang sampai ke ujung saluran berhambatan tetap dengan "
        "memilih tegangan kirim yang sesuai, lalu menyatakan asumsi yang dipakai.",
        [
            "Susunan daya terkirim P(V) = V²R/(R + r)² dengan r hambatan saluran yang tetap",
            "Penurunan syarat optimum dan pembacaan hasilnya sebagai perbandingan tegangan",
            "Pemeriksaan batas tegangan yang diizinkan peralatan",
        ],
        "Daya terkirim ke beban berhambatan tetap R melalui saluran berhambatan r bergantung pada "
        "tegangan kirim V. Fungsi P(V) naik sebanding V², sehingga pada saluran dengan r dan R "
        "tetap daya terkirim tidak mempunyai maksimum interior dan dibatasi oleh batas tegangan.",
        "Pertama tulis P sebagai fungsi V, lalu periksa apakah turunannya pernah nol, kemudian "
        "bila tidak, tetapkan jawaban di batas tegangan yang diizinkan, misalnya peralatan "
        "berbatas 24 volt memberi daya terbesar pada V = 24 volt.",
        "Contoh: beban 10 ohm melalui saluran 1 ohm pada tegangan 24 volt menerima daya "
        "≈ 47,6 watt, dan tegangan yang lebih tinggi selalu menaikkan daya itu sehingga batas "
        "peralatan yang menentukan. Latihan: hitung daya terkirim pada tegangan 12 volt dan "
        "bandingkan dengan 24 volt pada susunan yang sama.",
        "Pembahasan berhenti pada hambatan saluran yang dianggap tetap; saluran yang memanas "
        "sehingga hambatannya berubah menjadi persoalan gabungan yang berada di luar rumpun ini.",
        "Subbab ini memberi contoh masalah tanpa maksimum interior, berbeda dengan Subbab A, dan "
        "menyiapkan pemeriksaan batas pada Subbab E.",
        "Mencari titik kritis fungsi yang sebenarnya naik monoton, lalu menyimpulkan tidak ada "
        "jawaban padahal jawabannya ada di batas.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.3 optimasi tanpa titik "
        "kritis interior.",
    ),
    s(
        "Optimasi daya angkat dan kecepatan pada mesin sederhana",
        "Pembaca mampu menyusun daya keluaran sebuah mesin sederhana sebagai hasil gaya dan "
        "kecepatan, lalu menentukan kecepatan kerja yang memberi daya terbesar.",
        [
            "Susunan daya P(v) = F(v)·v dengan gaya yang menurun ketika kecepatan bertambah",
            "Contoh gaya dorong F(v) = 200 − 5v yang memberi P(v) = 200v − 5v²",
            "Penentuan kecepatan optimum dan pemeriksaan satuannya",
        ],
        "Daya mekanik adalah hasil gaya dan kecepatan, P = F·v. Bila gaya yang tersedia menurun "
        "ketika kecepatan bertambah, daya mencapai puncak pada kecepatan tertentu dan menurun "
        "setelahnya.",
        "Pertama tulis gaya sebagai fungsi kecepatan, lalu susun daya sebagai hasil kalinya, "
        "kemudian turunkan dan selesaikan P′(v) = 0, misalnya F(v) = 200 − 5v memberi "
        "P(v) = 200v − 5v² sehingga v = 20 dan P = 2.000 satuan daya.",
        "Contoh: mesin dengan gaya dorong 200 − 5v satuan menghasilkan daya terbesar 2.000 satuan "
        "pada v = 20 satuan kecepatan; pada v = 30 dayanya turun menjadi 1.500. Latihan: tentukan "
        "kecepatan yang memberi daya terbesar bila gaya dorongnya 120 − 3v.",
        "Pembahasan berbatas pada model gaya linear terhadap kecepatan; gaya yang bergantung pada "
        "kecepatan pangkat dua seperti hambatan udara ditangani dengan pola penyusunan yang sama "
        "pada Subbab E.",
        "Subbab ini memakai aturan hasil kali dan turunan polinomial dari Buku 04 Bab 2, dan "
        "menjadi contoh model daya yang paling sederhana pada bab ini.",
        "Menghitung daya pada kecepatan tertinggi karena mengira mesin selalu memberi daya "
        "terbesar pada kecepatan maksimum.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 1 contoh "
        "memaksimumkan besaran hasil kali dua fungsi yang berlawanan arah.",
    ),
    s(
        "Kasus batas: efisiensi yang didekati tetapi tidak pernah dicapai",
        "Pembaca mampu menunjukkan bahwa efisiensi rangkaian mendekati 100 persen tanpa pernah "
        "mencapainya, dan menjelaskan akibatnya pada pemilihan hambatan beban.",
        [
            "Limit η = R/(R + r) ketika R menuju tak hingga",
            "Penurunan daya beban menuju nol pada limit yang sama",
            "Kesimpulan bahwa efisiensi sempurna bukan sasaran yang dapat dicapai",
        ],
        "Efisiensi batas adalah nilai yang didekati η ketika satu parameter menuju tak hingga "
        "atau nol, tanpa pernah dicapai oleh nilai berhingga. Pada rangkaian sumber tunggal, "
        "efisiensi batasnya 100 persen ketika R menuju tak hingga.",
        "Pertama tulis η sebagai fungsi R, lalu hitung limitnya ketika R menuju tak hingga, "
        "kemudian periksa daya beban pada keadaan yang sama, misalnya R = 1.000 ohm dan r = 2 ohm "
        "memberi η ≈ 0,998 tetapi dayanya hanya ≈ 0,14 watt.",
        "Contoh: pada r = 2 ohm, beban 1.000 ohm memberi efisiensi 99,8 persen tetapi daya hanya "
        "0,143 watt, sedangkan beban 2 ohm memberi daya 18 watt dengan efisiensi 50 persen. "
        "Latihan: tentukan efisiensi dan daya beban 200 ohm pada r = 2 ohm dengan sumber 12 volt.",
        "Pembahasan berhenti pada penandaan limit; perhitungan limit di tak hingga secara formal "
        "sudah dibahas pada Buku 03 Bab 12 dan bentuk kurvanya dibaca pada Buku 06 Bab 6.",
        "Subbab ini menutup Bab 12 dengan pesan bahwa sasaran optimasi dapat berupa nilai batas "
        "yang hanya didekati, berbeda dari jawaban titik kritis pada Subbab A.",
        "Melaporkan efisiensi 100 persen sebagai hasil yang tercapai, padahal nilai itu hanya "
        "limit ketika hambatan beban tak berhingga.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 catatan tentang nilai batas yang tidak tercapai.",
    ),
)
