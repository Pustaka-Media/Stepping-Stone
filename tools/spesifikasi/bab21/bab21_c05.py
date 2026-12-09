# -*- coding: utf-8 -*-
"""bab21_c05.py — Bab 5 Buku 21: Orientasi dan Kurva Tertutup pada Integral Skalar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 orientasi integral skalar."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 orientasi kurva."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Orientation of Curves*, bagian integral skalar."

BAB = bab(
    "Orientasi dan Kurva Tertutup pada Integral Skalar",
    "Bab ini menunjukkan bahwa integral skalar tidak bergantung arah tempuh, berbeda dari kasus medan vektor.",
    "Tanpa integral medan vektor; perbandingan orientasi pada medan vektor ada di Buku 24.",
    s(
        "Integral skalar tidak bergantung arah",
        "Pembaca mampu menunjukkan bahwa integral skalar tidak bergantung arah, lalu menjelaskan sebabnya.",
        [
            "Unsur ds selalu positif",
            "Kurva terbalik memberi nilai sama",
            "Contoh f(x, y) = x pada ruas satuan",
        ],
        "Pada integral skalar, unsur ds selalu positif sehingga arah tempuh tidak mengubah nilai integralnya. Hal itu berbeda "
        "dari integral medan vektor yang memuat arah.",
        "Pertama hitung integral pada satu arah, lalu hitung pada arah sebaliknya, kemudian bandingkan hasilnya, misalnya "
        "f(x, y) = x pada ruas satuan.",
        "Contoh: integral x pada ruas dari (0, 0) ke (1, 0) dan sebaliknya sama-sama bernilai 1/2. Latihan: periksa arah pada "
        "integral y sepanjang ruas tegak satuan.",
        "Pembahasan tidak membahas integral yang memuat dx atau dy; bentuk itu termasuk integral medan vektor.",
        "Subbab ini memakai Subbab B Bab 2 dan orientasi kurva Bab 1.",
        "Membalik tanda hasil karena arah tempuhnya dibalik, padahal integral skalar tidak bergantung arah.",
        S1,
    ),
    s(
        "Kurva tertutup dan titik awal",
        "Pembaca mampu menangani kurva tertutup, lalu menjelaskan pengaruh pemilihan titik awalnya.",
        [
            "Titik awal dan akhir berimpit",
            "Nilai integral yang tidak bergantung titik awal",
            "Contoh lingkaran satuan",
        ],
        "Kurva tertutup memiliki titik awal dan akhir yang berimpit, tetapi integralnya tidak bergantung pada titik awal yang "
        "dipilih. Yang berubah hanya penulisan parameternya.",
        "Pertama pilih titik awalnya, lalu parameterisasi kurvanya, kemudian hitung integralnya, misalnya lingkaran satuan.",
        "Contoh: integral f = 2 pada lingkaran satuan bernilai 4π, berapa pun titik awalnya. Latihan: hitung integral x² pada "
        "lingkaran satuan.",
        "Pembahasan tidak membahas kurva tertutup dengan arah ganda; bentuk itu dihitung per lintasan.",
        "Subbab ini memakai Subbab A dan kurva tertutup Bab 1.",
        "Menganggap titik awal mengubah nilai integral, sehingga hasilnya dihitung ulang tanpa perlu.",
        S2,
    ),
    s(
        "Orientasi positif dan negatif",
        "Pembaca mampu menyebutkan orientasi positif kurva tertutup, lalu memakainya pada contoh.",
        [
            "Orientasi berlawanan arah jarum jam sebagai positif",
            "Orientasi searah jarum jam sebagai negatif",
            "Contoh lingkaran dan segitiga",
        ],
        "Orientasi positif kurva tertutup di bidang adalah berlawanan arah jarum jam. Penamaan itu dipakai pada teorema Green "
        "di buku berikutnya, meskipun tidak mengubah nilai integral skalar.",
        "Pertama periksa arah tempuhnya, lalu tentukan orientasinya, kemudian catat pada penulisan integralnya, misalnya "
        "lingkaran dan segitiga.",
        "Contoh: lingkaran r(t) = (cos t, sin t) berorientasi positif, sedangkan (cos t, −sin t) berorientasi negatif. Latihan: "
        "tentukan orientasi segitiga (0, 0), (1, 0), (0, 1) yang ditempuh berurutan.",
        "Pembahasan tidak membahas penentuan orientasi untuk kurva yang menempuh dirinya sendiri; bentuk itu tidak dipakai.",
        "Subbab ini memakai Subbab B dan arah putar Buku 02 Bab 6.",
        "Menyebut orientasi searah jarum jam sebagai positif, sehingga penulisan berikutnya terbalik.",
        S3,
    ),
    s(
        "Penggunaan notasi kurva tertutup",
        "Pembaca mampu memakai notasi kurva tertutup, lalu menjelaskannya pada pembaca naskah.",
        [
            "Lambang integral dengan lingkaran",
            "Kesamaan nilainya dengan integral biasa",
            "Contoh keliling lingkaran satuan",
        ],
        "Notasi kurva tertutup memakai lambang integral dengan lingkaran kecil di tengahnya. Nilainya sama dengan integral biasa "
        "sepanjang kurva itu, hanya menegaskan bahwa titik awalnya berimpit dengan titik akhirnya.",
        "Pertama tuliskan lambangnya, lalu sebutkan kurvanya, kemudian hitung seperti biasa, misalnya keliling lingkaran "
        "satuan.",
        "Contoh: integral f = 1 pada lingkaran satuan dengan notasi tertutup bernilai 2π, sama dengan kelilingnya. Latihan: "
        "hitung integral f = 3 pada lingkaran berjari-jari 2 dengan notasi tertutup.",
        "Pembahasan tidak membahas lambang orientasi pada notasi itu; orientasi dicatat terpisah.",
        "Subbab ini memakai Subbab B dan C serta notasi integral Buku 10 Bab 2.",
        "Menganggap notasi tertutup mengubah aturan perhitungan, sehingga langkahnya tertahan.",
        S1,
    ),
    s(
        "Perbandingan dengan integral medan vektor",
        "Pembaca mampu membandingkan integral skalar dengan integral medan vektor, lalu menyebutkan perbedaan utamanya.",
        [
            "Unsur ds pada integral skalar",
            "Unsur F · dr pada integral medan vektor",
            "Contoh kerja yang berubah tanda",
        ],
        "Integral medan vektor memuat hasil kali titik dengan arah, sehingga nilainya berubah tanda bila arah tempuh dibalik. "
        "Perbedaan itu menjadi alasan orientasi penting di buku berikutnya.",
        "Pertama periksa unsurnya, lalu periksa ketergantungan arahnya, kemudian bandingkan hasil keduanya, misalnya kerja "
        "sepanjang ruas.",
        "Contoh: kerja medan tetap sepanjang ruas berubah tanda bila arahnya dibalik, sedangkan integral skalarnya tetap. "
        "Latihan: sebutkan unsur yang membuat kerja berubah tanda.",
        "Pembahasan tidak membahas medan vektor secara rinci; pembahasannya ada pada Buku 24.",
        "Subbab ini memakai Subbab A dan jembatan medan vektor Bab 7.",
        "Membalik tanda integral skalar karena mengira aturannya sama dengan integral medan vektor.",
        S2,
    ),
    s(
        "Kasus batas: kurva tertutup yang berimpit dengan dirinya",
        "Pembaca mampu mengenali kurva tertutup yang berimpit dengan dirinya, lalu menjelaskan hasilnya.",
        [
            "Kurva yang menempuh keliling dua kali",
            "Nilai integral yang berlipat",
            "Contoh lingkaran ditempuh dua putaran",
        ],
        "Kurva yang menempuh kelilingnya dua kali memiliki panjang dua kali lipat sehingga integral skalar-nya ikut berlipat. "
        "Keadaan itu dikenali dari batas parameternya yang melebihi satu putaran.",
        "Pertama periksa batas parameternya, lalu hitung panjangnya, kemudian periksa hasil integralnya, misalnya lingkaran dua "
        "putaran.",
        "Contoh: integral f = 1 pada lingkaran satuan dengan 0 ≤ t ≤ 4π bernilai 4π, bukan 2π. Latihan: hitung integral yang "
        "sama untuk tiga putaran.",
        "Pembahasan tidak membahas kurva yang menempuh keliling ke arah berlawanan pada putaran berikutnya; bentuk itu dipecah.",
        "Subbab ini memakai Subbab B sampai E dan menutup rangkaian orientasi.",
        "Menganggap dua putaran memberi nilai yang sama dengan satu putaran, sehingga hasilnya terlalu kecil.",
        S3,
    ),
)
