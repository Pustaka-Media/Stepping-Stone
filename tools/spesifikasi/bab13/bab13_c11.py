# -*- coding: utf-8 -*-
"""bab13_c11.py — Bab 11 Buku 13: Aplikasi Luas pada Denah dan Penampang Nyata."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Aplikasi Luas pada Denah dan Penampang Nyata",
    "Bab ini membawa luas integral ke denah dan penampang nyata. Angka hasil integral diterjemahkan menjadi satuan "
    "lapangan, dan batas model diakui secara jujur.",
    s(
        "Membaca denah sebagai daerah antara kurva",
        "Pembaca mampu mengubah gambar denah menjadi daerah antara dua kurva, lalu menyusun integral luasnya.",
        [
            "Sumbu acuan pada denah",
            "Batas nyata sebagai batas integral",
            "Contoh denah berbentuk daerah antara dua jalan lurus",
        ],
        "Denah nyata diubah menjadi daerah antara dua kurva dengan menetapkan sumbu acuan dan satuan panjang. Batas nyata "
        "menjadi batas integral, dan lebar denah menjadi selisih kedua kurva.",
        "Pertama tetapkan sumbu acuannya, lalu tuliskan kedua batasnya sebagai fungsi, kemudian susun integralnya, misalnya "
        "denah antara dua jalan lurus.",
        "Contoh: denah yang lebarnya menyusut dari 40 m ke 20 m sepanjang 100 m dapat dimodelkan dengan lebar linear. "
        "Latihan: susun integral untuk denah yang lebarnya tetap 30 m sepanjang 120 m.",
        "Pembahasan tidak membahas denah dengan batas yang tidak dapat dinyatakan sebagai fungsi; bentuk itu dipecah "
        "menjadi beberapa bagian.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi gagasan pembuka.",
        "Menetapkan sumbu acuan tanpa satuan, sehingga hasil integralnya tidak memiliki makna lapangan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 penerapan luas.",
    ),
    s(
        "Satuan dan konversi pada hasil luas",
        "Pembaca mampu mengubah hasil integral menjadi satuan luas nyata, lalu memeriksa kewajarannya.",
        [
            "Satuan panjang pada sumbu sebagai penentu satuan luas",
            "Konversi hektar dan meter persegi",
            "Contoh luas 2.000 m²",
        ],
        "Satuan hasil integral adalah kuadrat satuan pada sumbunya. Konversi ke satuan lapangan, misalnya hektar, "
        "memerlukan faktor yang tepat agar angkanya bermakna.",
        "Pertama periksa satuan sumbunya, lalu hitung luasnya, kemudian konversikan, misalnya luas 2.000 m².",
        "Contoh: luas 2.000 m² setara 0,2 hektar. Latihan: konversikan luas 45.000 m² ke hektar.",
        "Pembahasan tidak membahas satuan nonmetrik; konversinya mengikuti faktor yang sama.",
        "Subbab ini memakai Subbab A dan menjadi keterampilan satuan.",
        "Mengalikan hasil dengan faktor konversi yang salah, sehingga luas lapangannya keliru sepuluh kali.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 satuan luas.",
    ),
    s(
        "Penampang nyata yang menyusut",
        "Pembaca mampu memodelkan penampang yang menyusut, lalu menghitung luasnya dengan integral.",
        [
            "Lebar sebagai fungsi posisi",
            "Model linear dan model kuadratik",
            "Contoh lebar menyusut dari 40 m ke 20 m",
        ],
        "Penampang yang menyusut dimodelkan dengan lebar sebagai fungsi posisi. Model linear memberi hasil yang setara "
        "lebar rata-rata dikali panjangnya, sedangkan model kuadratik memberi hasil lain.",
        "Pertama pilih model lebarnya, lalu susun integralnya, kemudian hitung dan tafsirkan, misalnya lebar menyusut "
        "linear.",
        "Contoh: lebar yang menyusut linear dari 40 m ke 20 m sepanjang 100 m memberi luas 3.000 m². Latihan: hitung luas "
        "bila lebarnya menyusut dari 30 m ke 10 m sepanjang 80 m.",
        "Pembahasan tidak membahas pemilihan model melalui data pengukuran; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Subbab A dan B dan menjadi penerapan model.",
        "Memakai lebar rata-rata tanpa integral, sehingga penampang yang menyusut dianggap persegi panjang.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.1 denah menyusut.",
    ),
    s(
        "Luas daerah yang dibatasi jalan dan sungai",
        "Pembaca mampu menghitung luas lahan yang dibatasi dua batas nyata, lalu menyatakan asumsi modelnya.",
        [
            "Batas lurus dan batas melengkung",
            "Asumsi bahwa batas dapat dimodelkan fungsi",
            "Contoh lahan antara jalan lurus dan sungai melengkung",
        ],
        "Lahan nyata sering dibatasi satu batas lurus dan satu batas melengkung. Perhitungannya menuntut asumsi bahwa "
        "batas melengkung dapat dinyatakan sebagai fungsi.",
        "Pertama tuliskan batas lurusnya, lalu tuliskan batas melengkungnya, kemudian susun integralnya, misalnya lahan "
        "antara jalan dan sungai.",
        "Contoh: lahan antara jalan y = 0 dan sungai y = 4 − x²/25 sepanjang 50 m dapat dihitung dengan integral. Latihan: "
        "susun integral untuk sungai y = 9 − x²/9 sepanjang 30 m.",
        "Pembahasan tidak membahas pengukuran lapangan; bentuk itu menjadi bahan pekerjaan survei.",
        "Subbab ini memakai Subbab A sampai C dan menjadi penerapan gabungan.",
        "Menganggap batas melengkung sebagai garis lurus, sehingga luasnya menyimpang jauh pada lahan panjang.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 lahan nyata.",
    ),
    s(
        "Batas keberlakuan model luas",
        "Pembaca mampu menyatakan batas keberlakuan model luas, lalu menjelaskan akibat melampaui batas itu.",
        [
            "Model yang hanya berlaku pada rentang terukur",
            "Bahaya melampaui rentang data",
            "Contoh penyusutan lebar yang berlanjut tanpa batas",
        ],
        "Model luas dibangun dari rentang pengukuran tertentu dan tidak otomatis berlaku di luar rentang itu. Melampaui "
        "batasnya dapat memberi hasil yang tidak masuk akal, misalnya lebar negatif.",
        "Pertama tentukan rentang berlakunya, lalu periksa hasil di ujung rentang, kemudian nyatakan batasnya, misalnya "
        "penyusutan lebar.",
        "Contoh: model lebar yang menyusut linear menjadi negatif setelah 200 m, sehingga tidak sah di luar 200 m. "
        "Latihan: tentukan batas berlaku model lebar 40 − 0,2x.",
        "Pembahasan tidak membahas perbaikan model melalui fungsi sepotong; bentuk itu dibahas pada Buku 10 Bab 12.",
        "Subbab ini memakai Subbab C dan D dan menjadi peringatan pemodelan.",
        "Memakai model di luar rentang pengukurannya, sehingga hasilnya tidak dapat dipertanggungjawabkan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 batas model.",
    ),
    s(
        "Kasus batas: denah yang tidak dapat dimodelkan fungsi tunggal",
        "Pembaca mampu memecah denah yang tidak dapat dimodelkan satu fungsi, lalu menghitung luas setiap bagiannya.",
        [
            "Batas yang berbalik arah",
            "Pemecahan menjadi beberapa bagian",
            "Contoh denah berbentuk huruf L",
        ],
        "Denah yang batasnya berbalik arah tidak dapat dimodelkan satu fungsi. Denah semacam itu dipecah menjadi beberapa "
        "bagian yang masing-masing dapat dimodelkan.",
        "Pertama pecah denahnya, lalu hitung setiap bagian, kemudian jumlahkan, misalnya denah berbentuk huruf L.",
        "Contoh: denah berbentuk huruf L dipecah menjadi dua persegi panjang yang masing-masing dihitung. Latihan: pecah "
        "denah berbentuk huruf T menjadi bagian yang dapat dimodelkan.",
        "Pembahasan tidak membahas pemecahan otomatis; pemecahan dilakukan berdasarkan bentuk denahnya.",
        "Subbab ini menutup Bab 11 dan menjadi peringatan bagi Bab 16.",
        "Memaksakan satu fungsi pada denah yang berbalik arah, sehingga sebagian luasnya hilang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 denah tidak tunggal.",
    ),
)
