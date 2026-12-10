# -*- coding: utf-8 -*-
"""bab21_c08.py — Bab 8 Buku 21: Permukaan Parametrik dan Unsur Luas."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.6 permukaan parametrik."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 permukaan parametrik."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Parametrized Surfaces*."

BAB = bab(
    "Permukaan Parametrik dan Parameterisasi Permukaan",
    "Bab ini menyusun parameterisasi permukaan dari dua parameter bebas beserta domain parameternya. Vektor "
    "singgung dan hasil kali silang disediakan pada modul vektor dasar sebelum bagian ini, bukan diandaikan dari "
    "Buku 22.",
    "Tanpa luas permukaan hasil putar; bentuk itu menjadi milik Buku 13 Bab 6.",
    s(
        "Menuliskan permukaan dengan dua parameter",
        "Pembaca mampu menuliskan permukaan dengan dua parameter, lalu menyebutkan daerah parameternya.",
        [
            "Bentuk r(u, v) dengan dua parameter",
            "Daerah parameter di bidang uv",
            "Contoh bidang z = 2x + 3y",
        ],
        "Permukaan parametrik ditulis sebagai fungsi dua parameter. Daerah parameternya berupa wilayah di bidang uv yang "
        "petanya menutupi seluruh permukaan.",
        "Pertama pilih dua parameternya, lalu tuliskan ketiga koordinatnya, kemudian tentukan daerah parameternya, misalnya "
        "bidang z = 2x + 3y.",
        "Contoh: bidang z = 2x + 3y ditulis r(u, v) = (u, v, 2u + 3v) dengan daerah parameter seluruh bidang uv. Latihan: "
        "tuliskan bidang z = x − y.",
        "Pembahasan tidak membahas permukaan yang tidak dapat ditulis dengan dua parameter global; bentuk itu dipecah.",
        "Subbab ini memakai fungsi dua peubah Buku 15 Bab 1 dan Subbab A Bab 1.",
        "Memakai satu parameter untuk permukaan, sehingga hasilnya hanya berupa kurva.",
        S1,
    ),
    s(
        "Turunan parsial parameter dan vektor singgung",
        "Pembaca mampu menghitung turunan parsial parameter, lalu menafsirkan vektor singgungnya.",
        [
            "Turunan terhadap u dan terhadap v",
            "Dua vektor singgung pada permukaan",
            "Contoh bidang miring",
        ],
        "Turunan terhadap u dan v memberi dua vektor singgung pada permukaan. Kedua vektor itu menjadi dasar vektor normal dan "
        "unsur luas.",
        "Pertama turunkan terhadap u, lalu turunkan terhadap v, kemudian tafsirkan keduanya sebagai vektor singgung, misalnya "
        "bidang miring.",
        "Contoh: bidang r(u, v) = (u, v, 2u + 3v) memiliki r_u = (1, 0, 2) dan r_v = (0, 1, 3). Latihan: hitung kedua vektor "
        "singgung bidang z = x − y.",
        "Pembahasan tidak membahas titik tempat kedua vektor singgung sejajar; titik seperti itu disebutkan sebagai kasus khusus.",
        "Subbab ini memakai turunan parsial Buku 16 Bab 2 dan Subbab A.",
        "Menukar turunan terhadap u dan v, sehingga arah normalnya terbalik.",
        S2,
    ),
    s(
        "Vektor normal melalui hasil kali silang",
        "Pembaca mampu menghitung vektor normal, lalu memeriksa ketegaklurusannya terhadap kedua vektor singgung.",
        [
            "Hasil kali silang r_u × r_v",
            "Pemeriksaan hasil kali titik dengan vektor singgung",
            "Contoh normal bidang miring",
        ],
        "Vektor normal permukaan diperoleh dari hasil kali silang kedua vektor singgung. Ketegaklurusannya diperiksa dengan hasil "
        "kali titik yang harus nol.",
        "Pertama hitung hasil kali silangnya, lalu periksa hasil kali titiknya, kemudian tentukan arah normalnya, misalnya bidang "
        "miring.",
        "Contoh: normal bidang r(u, v) = (u, v, 2u + 3v) adalah (−2, −3, 1) dengan panjang √14. Latihan: hitung normal bidang "
        "z = x − y.",
        "Pembahasan tidak membahas pemilihan arah normal luar dan dalam; arah itu dibahas pada Bab 12.",
        "Subbab ini memakai hasil kali silang Buku 15 Bab 4 dan Subbab B.",
        "Memakai salah satu vektor singgung sebagai normal, sehingga unsurnya salah.",
        S3,
    ),
    s(
        "Unsur luas ‖r_u × r_v‖ dA",
        "Pembaca mampu menghitung unsur luas, lalu menjelaskan perannya sebagai faktor perluasan.",
        [
            "Panjang hasil kali silang sebagai faktor luas",
            "Unsur dA pada bidang parameter",
            "Contoh bidang dan silinder",
        ],
        "Unsur luas permukaan adalah panjang hasil kali silang dikali unsur luas parameter. Faktor itu berperan seperti Jacobian "
        "pada penggantian peubah.",
        "Pertama hitung hasil kali silangnya, lalu hitung panjangnya, kemudian kalikan dengan dA parameter, misalnya bidang dan "
        "silinder.",
        "Contoh: bidang miring dengan normal sepanjang √14 memiliki unsur luas √14 du dv. Latihan: hitung unsur luas silinder "
        "berjari-jari 2.",
        "Pembahasan tidak membahas permukaan dengan faktor luas yang bergantung kedua parameter sekaligus pada contoh panjang; "
        "contohnya dibatasi.",
        "Subbab ini memakai Subbab C dan Jacobian Buku 19 Bab 8.",
        "Menghilangkan panjang hasil kali silang, sehingga luasnya sama dengan luas daerah parameter.",
        S1,
    ),
    s(
        "Permukaan sebagai grafik z = f(x, y)",
        "Pembaca mampu menuliskan permukaan grafik, lalu memakai unsur luasnya yang baku.",
        [
            "Parameterisasi x = u dan y = v",
            "Unsur luas √(1 + f_x² + f_y²) dA",
            "Contoh z = x² + y²",
        ],
        "Permukaan grafik memakai x dan y sebagai parameternya. Unsurnya menjadi akar dari satu ditambah kuadrat kedua turunan "
        "parsialnya.",
        "Pertama tuliskan parameternya, lalu hitung kedua turunan parsialnya, kemudian susun unsurnya, misalnya z = x² + y².",
        "Contoh: permukaan z = x² + y² memiliki unsur luas √(1 + 4x² + 4y²) dA. Latihan: susun unsur luas z = x + y.",
        "Pembahasan tidak membahas permukaan grafik yang menutup dirinya sendiri; bentuk itu memerlukan parameterisasi lain.",
        "Subbab ini memakai Subbab D dan turunan parsial Buku 16 Bab 2.",
        "Memakai unsur √(1 + f_x²) saja, sehingga turunan terhadap y terlewat.",
        S2,
    ),
    s(
        "Kasus batas: permukaan dengan parameter yang berimpit",
        "Pembaca mampu mengenali parameter yang berimpit, lalu menjelaskan akibatnya pada unsur luas.",
        [
            "Parameter yang saling bergantung",
            "Hasil kali silang yang nol",
            "Contoh r(u, v) = (u, v, u + v) dengan v = u",
        ],
        "Bila kedua parameternya saling bergantung, hasil kali silangnya menjadi nol dan unsur luasnya hilang. Keadaan itu "
        "menandakan parameternya harus diganti.",
        "Pertama periksa kebebasan parameternya, lalu hitung hasil kali silangnya, kemudian ganti parameternya bila perlu, "
        "misalnya r(u, v) dengan v = u.",
        "Contoh: parameterisasi r(u, v) = (u, u, 2u) hanya menghasilkan kurva sehingga unsur luasnya nol. Latihan: periksa "
        "parameterisasi r(u, v) = (u, 2u, 3u).",
        "Pembahasan tidak membahas permukaan yang parameternya berimpit hanya di satu titik; titik itu tetap dihitung.",
        "Subbab ini memakai Subbab C dan D serta menutup rangkaian permukaan parametrik.",
        "Menerima unsur luas nol sebagai hasil yang wajar, padahal parameternya yang salah.",
        S3,
    ),
)
