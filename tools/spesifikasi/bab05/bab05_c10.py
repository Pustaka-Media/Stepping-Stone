# -*- coding: utf-8 -*-
"""bab05_c10.py — Bab 10 Buku 05: Aplikasi Optimasi dalam Ekonomi: Elastisitas dan Pendapatan."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Optimasi dalam Ekonomi: Elastisitas dan Pendapatan",
    "Bab ini menghubungkan perubahan harga dengan perubahan penerimaan melalui elastisitas "
    "permintaan, lalu memakainya untuk menentukan harga yang memaksimumkan penerimaan. Model "
    "yang dipakai tetap model satu produk dari Bab 9; keuntungan sudah dibahas di sana dan "
    "tidak diulang, sedangkan pembahasan elastisitas sebagai nisbah turunan ditekankan di sini.",
    s(
        "Elastisitas permintaan sebagai nisbah perubahan relatif",
        "Pembaca mampu menghitung elastisitas permintaan pada suatu harga dan menafsirkan "
        "angkanya sebagai ukuran kepekaan jumlah yang diminta.",
        [
            "Rumus elastisitas titik E = (p/q)(dq/dp) beserta tanda negatifnya",
            "Penulisan elastisitas dengan nilai mutlak dan arti elastis, inelastis, dan unit",
            "Contoh q = 20 − 2p pada p = 5 yang memberi E = −1",
        ],
        "Elastisitas permintaan titik adalah E = (p/q)·(dq/dp), yaitu perubahan relatif jumlah "
        "dibagi perubahan relatif harga. Karena permintaan turun ketika harga naik, E bernilai "
        "negatif; nilai mutlaknya dipakai untuk menamai keadaan.",
        "Pertama nyatakan q sebagai fungsi p, lalu hitung dq/dp, kemudian substitusikan p dan q "
        "pada titik yang ditanyakan, misalnya q = 20 − 2p memberi dq/dp = −2 sehingga pada p = 5 "
        "dan q = 10 diperoleh E = (5/10)(−2) = −1.",
        "Contoh: q = 20 − 2p pada p = 5 memberi E = −1, yaitu permintaan berelastisitas unit; "
        "pada p = 8 dan q = 4 diperoleh E = −2, yaitu permintaan elastis. Latihan: hitung "
        "elastisitas q = 30 − 3p pada p = 4 dan pada p = 9, lalu sebutkan keadaannya.",
        "Yang digarap hanya elastisitas titik pada fungsi permintaan linear dan sederhana; "
        "elastisitas busur dan elastisitas silang antarproduk berada di luar rumpun ini, "
        "sedangkan penurunan rumus melalui logaritma menjadi bahan Bab 15.",
        "Subbab ini memakai turunan hasil bagi dan aturan rantai dari Buku 04 Bab 3, dan "
        "hasilnya dipakai pada Subbab B sampai E.",
        "Menuliskan rumus elastisitas terbalik menjadi (q/p)(dp/dq) lalu menyimpulkan permintaan "
        "elastis padahal hasilnya inelastis.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 8 elastisitas titik.",
    ),
    s(
        "Penerimaan total dan pengaruh harga",
        "Pembaca mampu menentukan harga yang memaksimumkan penerimaan total dan menjelaskan "
        "mengapa titik itu terjadi tepat ketika elastisitasnya satu.",
        [
            "Penyusunan R(p) = p·q(p) sebagai fungsi harga",
            "Penurunan syarat R′(p) = 0 dan hubungannya dengan E = −1",
            "Contoh R(p) = 20p − 2p² dengan puncak di p = 5",
        ],
        "Penerimaan total adalah R(p) = p·q(p). Penerimaan mencapai maksimum ketika elastisitas "
        "permintaan bernilai −1, yaitu pada batas antara daerah elastis dan inelastis.",
        "Pertama susun R sebagai fungsi p, lalu turunkan dan selesaikan R′(p) = 0, kemudian "
        "periksa bahwa E = −1 di titik itu, misalnya q = 20 − 2p memberi R(p) = 20p − 2p² "
        "sehingga R′(p) = 20 − 4p = 0 dan p = 5.",
        "Contoh: q = 20 − 2p memberi penerimaan terbesar R(5) = 50 satuan uang pada p = 5, dan "
        "di titik itu E = −1. Latihan: tentukan harga yang memaksimumkan penerimaan bila "
        "q = 30 − 3p, beserta penerimaan terbesarnya.",
        "Pembahasan berhenti pada penerimaan; biaya produksi tidak dimasukkan sehingga harga "
        "optimum di sini belum tentu sama dengan harga yang memaksimumkan keuntungan pada Bab 9.",
        "Subbab ini melanjutkan model Bab 9 dan hasilnya dibandingkan dengan keuntungan "
        "maksimum pada Subbab C.",
        "Menyimpulkan harga tertinggi selalu memberi penerimaan terbesar, padahal pada "
        "permintaan elastis kenaikan harga justru menurunkan penerimaan.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 8 penerimaan total dan penerimaan marginal.",
    ),
    s(
        "Membandingkan harga penerimaan maksimum dan harga keuntungan maksimum",
        "Pembaca mampu menunjukkan bahwa harga yang memaksimumkan penerimaan tidak sama dengan "
        "harga yang memaksimumkan keuntungan, dan menghitung selisihnya pada satu model.",
        [
            "Penyusunan keuntungan sebagai fungsi harga, yaitu π(p) = R(p) − C(q(p))",
            "Perbandingan titik optimum kedua sasaran pada model yang sama",
            "Penjelasan mengapa biaya membuat harga optimum keuntungan lebih tinggi",
        ],
        "Harga penerimaan maksimum adalah p yang memaksimumkan R(p). Harga keuntungan maksimum "
        "adalah p yang memaksimumkan π(p). Keduanya berbeda bila biaya produksi bergantung pada "
        "jumlah yang terjual.",
        "Pertama susun R(p) dan C(q(p)), lalu susun π(p), kemudian cari p optimum masing-masing "
        "dan bandingkan, misalnya q = 20 − 2p dengan C = 3q + 10 memberi harga penerimaan "
        "maksimum 5 dan harga keuntungan maksimum 6,5.",
        "Contoh: pada q = 20 − 2p dan C(q) = 3q + 10, penerimaan terbesar di p = 5 sedangkan "
        "keuntungan terbesar di p = 6,5 dengan q = 7 dan π = 14,5. Latihan: bandingkan kedua "
        "harga optimum bila q = 30 − 3p dan C(q) = 4q + 8.",
        "Perbandingan dibatasi pada biaya linear; biaya yang naik tidak sebanding menuntut "
        "penyelesaian persamaan yang lebih rumit dan hanya disinggung pada Bab 19.",
        "Subbab ini menyatukan Bab 9 dan Bab 10 dan menjadi contoh bahwa sasaran optimasi wajib "
        "dinyatakan lebih dahulu, sebagaimana ditegaskan pada Bab 1 Subbab A.",
        "Menganggap harga optimum selalu sama untuk semua sasaran, sehingga laporan menghitung "
        "satu harga saja untuk dua pertanyaan berbeda.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 contoh penerimaan dan keuntungan pada model harga.",
    ),
    s(
        "Elastisitas dan keputusan harga pada daerah elastis dan inelastis",
        "Pembaca mampu memakai tanda elastisitas untuk memutuskan arah perubahan harga yang "
        "menaikkan penerimaan, lalu menyatakan syarat berlakunya keputusan itu.",
        [
            "Aturan arah: pada permintaan inelastis kenaikan harga menaikkan penerimaan, pada "
            "permintaan elastis penurunan harga menaikkan penerimaan",
            "Pembacaan aturan dari tanda turunan R terhadap p",
            "Contoh keputusan harga pada q = 20 − 2p di p = 2 dan di p = 8",
        ],
        "Daerah inelastis adalah keadaan dengan |E| < 1, daerah elastis dengan |E| > 1, dan "
        "elastisitas unit dengan |E| = 1. Pada daerah inelastis, kenaikan harga menaikkan R; "
        "pada daerah elastis, penurunan harga menaikkan R.",
        "Pertama hitung E pada harga yang berlaku, lalu tentukan daerahnya, kemudian putuskan "
        "arah perubahan harga, misalnya pada q = 20 − 2p di p = 2 diperoleh E = −0,2 sehingga "
        "harga layak dinaikkan.",
        "Contoh: pada q = 20 − 2p, harga p = 2 memberi |E| = 0,2 sehingga kenaikan harga "
        "menaikkan penerimaan dari 32 menjadi lebih besar, sedangkan p = 8 memberi |E| = 4 "
        "sehingga penurunan harga justru menaikkan penerimaan. Latihan: tentukan arah perubahan "
        "harga yang menaikkan penerimaan pada q = 50 − 5p di p = 4.",
        "Aturan ini hanya berlaku untuk perubahan harga kecil dan fungsi permintaan yang tetap; "
        "perubahan besar yang melewati titik elastisitas unit harus dihitung ulang dengan fungsi "
        "penerimaan, dan pajak per unit menjadi bahan Bab 19.",
        "Subbab ini menutup rangkaian ekonomi Bab 9 dan Bab 10 dan memakai aturan tanda "
        "turunan yang sama seperti uji turunan pertama pada Bab 2.",
        "Membalik aturan, yaitu menaikkan harga pada permintaan elastis dan berharap penerimaan "
        "naik, padahal yang terjadi sebaliknya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah penerimaan "
        "dan kepekaan harga.",
    ),
    s(
        "Kasus batas: elastisitas yang tidak terdefinisi pada harga nol dan jumlah nol",
        "Pembaca mampu menunjukkan titik tempat rumus elastisitas gagal dipakai, yaitu pada "
        "harga nol dan pada jumlah nol, serta menyatakan kesimpulan yang benar untuk titik itu.",
        [
            "Pembagian oleh nol pada rumus E = (p/q)(dq/dp) ketika q = 0",
            "Penerimaan nol pada harga nol dan pada jumlah nol tanpa perubahan tanda",
            "Kesimpulan bahwa elastisitas titik bukan alat untuk dua titik ujung itu",
        ],
        "Elastisitas titik tidak terdefinisi pada q = 0 karena rumusnya memuat pembagian oleh q. "
        "Pada harga nol penerimaannya juga nol, sehingga titik itu bukan titik optimum.",
        "Pertama periksa apakah q = 0 pada harga yang ditanyakan, lalu bila ya nyatakan "
        "elastisitas tidak terdefinisi, kemudian nilai penerimaan langsung dari R(p), misalnya "
        "q = 20 − 2p memberi q = 0 pada p = 10 sehingga penerimaannya nol.",
        "Contoh: q = 20 − 2p memberi R(0) = 0 dan R(10) = 0, sedangkan penerimaan terbesar "
        "R(5) = 50 berada di antaranya. Latihan: jelaskan mengapa elastisitas q = 30 − 3p tidak "
        "terdefinisi pada p = 10.",
        "Pembahasan berhenti pada penandaan titik gagal; perlakuan formal pembagian oleh nol dan "
        "limitnya sudah dibahas pada Buku 03 Bab 5, dan perilaku penerimaan di ujung harga "
        "sebagai grafik dibaca pada Buku 06 Bab 16.",
        "Subbab ini menutup Bab 10 dengan mengingatkan batas keberlakuan rumus, pola yang diulang "
        "pada Bab 17 ketika pembagi nol pada metode Newton dibahas.",
        "Memasukkan nilai q = 0 ke rumus elastisitas lalu melaporkan hasilnya sebagai bilangan "
        "tak hingga yang bermakna, padahal rumusnya tidak terdefinisi di sana.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 8 batas keberlakuan elastisitas titik.",
    ),
)
