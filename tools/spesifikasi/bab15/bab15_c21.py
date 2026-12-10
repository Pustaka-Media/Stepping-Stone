# -*- coding: utf-8 -*-
"""bab15_c21.py — Bab 21 Buku 15: Studi Kasus: Menerjemahkan Kondisi Ruang ke Persamaan Permukaan."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 penerjemahan kondisi "
S_01 += "ruang."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 kondisi berjarak tetap."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 permukaan dari kondisi "
S_03 += "verba."
S_04 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 studi kasus permukaan."
S_05 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 studi kasus daerah ruang."

BAB = bab(
    "Studi Kasus: Menerjemahkan Kondisi Ruang ke Persamaan Permukaan",
    "Bab ini menuntun penyelesaian masalah geometri ruang dari data verbal sampai persamaan akhir. Setiap kasus "
    "dikerjakan dengan urutan yang sama: baca kondisi, pilih bentuk, susun persamaan, lalu periksa dengan satu titik.",
    "Tanpa kasus yang memerlukan optimasi atau penentuan nilai terbaik; optimasi menjadi bahan Buku 18.",
    s(
        "Kasus tempat kedudukan berjarak tetap dari satu titik",
        "Pembaca mampu menerjemahkan kondisi berjarak tetap dari satu titik menjadi persamaan bola, lalu memeriksanya "
        "dengan satu titik.",
        [
            "Pembacaan kata berjarak tetap sebagai jari-jari",
            "Penyusunan persamaan dari pusat dan jarak",
            "Contoh menara pemancar berjangkauan 8 km",
        ],
        "Kata berjarak tetap dari satu titik menyatakan bola dengan pusat di titik itu dan jari-jari sebesar jaraknya. "
        "Persamaan disusun dari rumus jarak, bukan dari gambar.",
        "Pertama tetapkan pusatnya, lalu tetapkan jaraknya, kemudian susun persamaannya dan periksa satu titik, misalnya "
        "pusat (0, 0, 0) dan jarak 8 memberi x² + y² + z² = 64.",
        "Contoh: pemancar di titik asal berjangkauan 8 km memberi x² + y² + z² = 64, yang memuat titik (8, 0, 0). "
        "Latihan: susun persamaan jangkauan 5 dari pusat (1, 2, 0).",
        "Pembahasan tidak membahas jangkauan yang dibatasi medan; seluruh kasus dianggap berjangkauan penuh ke segala "
        "arah.",
        "Subbab ini memakai bola Bab 2 dan jarak Bab 3.",
        "Menuliskan jari-jari pada ruas kanan tanpa dikuadratkan, sehingga jangkauannya menjadi terlalu besar.",
        S_01,
    ),
    s(
        "Kasus tempat kedudukan berjarak sama dari dua titik",
        "Pembaca mampu menerjemahkan kondisi berjarak sama dari dua titik menjadi persamaan bidang, lalu memeriksanya "
        "dengan dua titik yang diketahui.",
        [
            "Dua jarak yang disamakan sebagai persamaan",
            "Penyederhanaan menjadi persamaan linear",
            "Contoh titik tengah dua menara pada ketinggian berbeda",
        ],
        "Titik yang berjarak sama dari dua titik tetap membentuk bidang datar yang tegak lurus ruas penghubung kedua "
        "titik itu. Persamaannya diperoleh dengan menyamakan dua rumus jarak.",
        "Pertama tulis kedua jarak, lalu samakan dan kuadratkan, kemudian sederhanakan sampai menjadi linear, misalnya "
        "berjarak sama dari (0, 0, 0) dan (4, 0, 0) memberi x = 2.",
        "Contoh: titik berjarak sama dari (0, 0, 0) dan (4, 0, 0) membentuk bidang x = 2, yang memuat (2, 1, 1). "
        "Latihan: tentukan bidang titik berjarak sama dari (1, 0, 0) dan (5, 0, 0).",
        "Pembahasan tidak membahas bidang bagi untuk tiga titik atau lebih; kasus itu menjadi bahan Buku 22.",
        "Subbab ini memakai jarak Bab 3 dan bidang datar Bab 13.",
        "Berhenti pada bentuk kuadrat yang belum disederhanakan, sehingga bidangnya tidak terlihat.",
        S_02,
    ),
    s(
        "Kasus jarak ke bidang dan tebal lapisan",
        "Pembaca mampu menerjemahkan kondisi jarak ke bidang menjadi pasangan bidang sejajar, lalu menentukan tebal "
        "lapisan yang diminta.",
        [
            "Pasangan bidang berjarak sama di dua sisi",
            "Tebal lapisan sebagai dua kali jarak",
            "Contoh lapisan berjarak 2 dari bidang z = 5",
        ],
        "Titik yang berjarak tertentu dari sebuah bidang terletak pada dua bidang sejajar di kedua sisi bidang asal. "
        "Tebal lapisan di antara keduanya adalah dua kali jarak itu.",
        "Pertama tentukan jarak yang diminta, lalu susun kedua bidang sejajarnya, kemudian hitung tebal lapisannya, "
        "misalnya jarak 2 dari z = 5 memberi z = 3 dan z = 7.",
        "Contoh: titik berjarak 2 dari bidang z = 5 memenuhi z = 3 atau z = 7, sehingga tebal lapisannya 4. Latihan: "
        "tentukan pasangan bidang berjarak 3 dari x = 1.",
        "Pembahasan tidak membahas lapisan yang dibatasi bidang miring dengan koefisien berbeda; seluruh contoh memakai "
        "bidang koordinat.",
        "Subbab ini memakai jarak titik ke bidang Bab 14.",
        "Menyusun satu bidang saja padahal syarat jarak memberi dua bidang pada sisi berlawanan.",
        S_03,
    ),
    s(
        "Kasus permukaan dari kondisi verbal",
        "Pembaca mampu memilih jenis permukaan yang sesuai dengan kondisi verbal, lalu menyusun persamaannya.",
        [
            "Kata kunci untuk bola, silinder, kerucut, dan paraboloid",
            "Penyusunan persamaan dari kata kunci",
            "Contoh tangki berbentuk silinder tegak berjari-jari 2",
        ],
        "Kata kunci pada soal menunjuk jenis permukaan tertentu: berjarak tetap dari satu titik menunjuk bola, berjarak "
        "tetap dari sebuah garis menunjuk silinder, dan berjarak sama dari titik dan bidang menunjuk paraboloid.",
        "Pertama tandai kata kuncinya, lalu pilih jenis permukaannya, kemudian susun persamaannya, misalnya tangki "
        "silinder tegak berjari-jari 2 memberi x² + y² = 4.",
        "Contoh: tangki silinder tegak berjari-jari 2 dengan tinggi 5 adalah x² + y² = 4 untuk 0 ≤ z ≤ 5. Latihan: susun "
        "persamaan permukaan yang berjarak 3 dari sumbu z.",
        "Pembahasan tidak membahas permukaan yang dibatasi dua kondisi sekaligus selain contoh tangki; bentuk itu "
        "disusun sebagai irisan dua syarat.",
        "Subbab ini memakai silinder Bab 7 dan kerucut Bab 8.",
        "Memilih jenis permukaan dari gambar soal tanpa memeriksa kata kuncinya, sehingga salah memilih persamaan.",
        S_04,
    ),
    s(
        "Kasus daerah ruang dari kondisi campuran",
        "Pembaca mampu menyusun daerah ruang dari dua kondisi campuran, lalu memeriksa satu titik pada daerah itu.",
        [
            "Penggabungan syarat bola dengan syarat bidang",
            "Penulisan daerah sebagai irisan pertidaksamaan",
            "Contoh belahan bola di atas lantai z = 0",
        ],
        "Kondisi campuran menghasilkan daerah ruang yang dibatasi beberapa permukaan sekaligus. Daerah itu ditulis "
        "sebagai irisan pertidaksamaan, dan pemeriksaannya dilakukan dengan satu titik di dalamnya.",
        "Pertama tulis syarat tiap kondisi, lalu iriskan, kemudian periksa satu titik, misalnya bola berjari-jari 3 di "
        "atas lantai memberi x² + y² + z² ≤ 9 dengan z ≥ 0.",
        "Contoh: kubah berbentuk belahan bola berjari-jari 3 di atas lantai adalah x² + y² + z² ≤ 9 dengan z ≥ 0, yang "
        "memuat titik (0, 0, 3). Latihan: susun daerah tabung berjari-jari 2 setinggi 4.",
        "Pembahasan tidak membahas perhitungan luas permukaan maupun volume daerah itu; keduanya menunggu Buku 19 dan "
        "Buku 20.",
        "Subbab ini memakai Bab 16 dan menutup rangkaian studi kasus.",
        "Menuliskan daerah sebagai satu pertidaksamaan saja, sehingga batas lantainya hilang.",
        S_05,
    ),
)
