# -*- coding: utf-8 -*-
"""bab17_c01.py — Bab 1 Buku 17: Gradien: Definisi, Notasi, dan Pembacaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 gradien."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 vektor dan gradien."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 gradien."

BAB = bab(
    "Gradien: Definisi, Notasi, dan Pembacaan",
    "Bab ini mendefinisikan gradien sebagai kumpulan turunan parsial dan melatih membacanya sebagai vektor laju. Modul "
    "vektor dasar disertakan lebih dahulu agar perkalian titik dan norma dapat dipakai tanpa prasyarat lain.",
    "Seluruh pernyataan dibatasi pada fungsi yang terdiferensialkan; vektor dasar hanya dibahas sebatas perkalian titik, "
    "norma, dan vektor arah, sedangkan operasi vektor lanjutan menjadi bahan Buku 22.",
    s(
        "Vektor dasar: komponen, norma, dan perkalian titik",
        "Pembaca mampu menghitung norma dan perkalian titik dua vektor bidang, lalu menafsirkan hasilnya.",
        [
            "Komponen vektor sebagai pasangan berurutan",
            "Norma sebagai akar jumlah kuadrat komponen",
            "Contoh (3, 4) bernorma 5 dan (3, 4) · (1, 2) = 11",
        ],
        "Norma vektor adalah panjangnya, yaitu akar jumlah kuadrat komponennya. Perkalian titik dua vektor adalah jumlah "
        "hasil kali komponen seletak, dan hasilnya berupa bilangan.",
        "Pertama kuadratkan tiap komponen lalu jumlahkan untuk norma, lalu kalikan komponen seletak dan jumlahkan untuk "
        "perkalian titik, misalnya (3, 4) · (1, 2) = 3 + 8 = 11.",
        "Contoh: vektor (3, 4) bernorma 5 dan (3, 4) · (1, 2) = 11, sedangkan (1, 0) · (0, 1) = 0. Latihan: hitung norma "
        "(6, 8) dan perkalian titiknya dengan (2, 1).",
        "Pembahasan tidak membahas perkalian silang dan proyeksi vektor ruang; keduanya menjadi bahan Buku 22.",
        "Subbab ini menjadi dasar bagi seluruh bab dan memakai jarak bidang Buku 15 Bab 3.",
        "Menjumlahkan komponen sebelum dikuadratkan saat menghitung norma, sehingga hasilnya terlalu kecil.",
        S1,
    ),
    s(
        "Vektor arah dan vektor satuan",
        "Pembaca mampu menyusun vektor satuan dari sebuah arah, lalu memeriksa panjangnya satu.",
        [
            "Vektor satuan sebagai vektor dibagi normanya",
            "Arah tanpa memperhatikan panjang",
            "Contoh (3, 4) menjadi (0,6; 0,8)",
        ],
        "Vektor satuan adalah vektor yang dibagi normanya sendiri sehingga panjangnya satu. Vektor satuan menyatakan arah "
        "saja, tanpa memperhatikan panjang asalnya.",
        "Pertama hitung normanya, lalu bagi tiap komponen dengan norma itu, kemudian periksa panjangnya, misalnya (3, 4) "
        "menjadi (0,6; 0,8).",
        "Contoh: vektor (3, 4) memiliki vektor satuan (0,6; 0,8), dan (−1, 0) memiliki vektor satuan (−1, 0). Latihan: "
        "susun vektor satuan dari (6, 8).",
        "Pembahasan tidak membahas vektor arah dalam ruang tiga dimensi; bentuk itu hanya disebut sebagai perluasan.",
        "Subbab ini memakai Subbab A dan menyiapkan turunan berarah Bab 3.",
        "Membagi komponen dengan salah satu komponen, bukan dengan norma, sehingga panjangnya tidak satu.",
        S2,
    ),
    s(
        "Definisi dan notasi gradien",
        "Pembaca mampu menyusun gradien sebuah fungsi dua peubah, lalu membacanya sebagai vektor dua komponen.",
        [
            "Gradien sebagai pasangan turunan parsial",
            "Lambang ∇f dan f_x i + f_y j",
            "Contoh f(x, y) = x² + 3xy",
        ],
        "Gradien fungsi dua peubah adalah vektor yang komponennya kedua turunan parsialnya. Lambangnya ∇f atau f_x i + "
        "f_y j, dan hasilnya bergantung pada titik yang dipakai.",
        "Pertama hitung kedua turunan parsialnya, lalu susun sebagai vektor berurutan, kemudian substitusikan titiknya, "
        "misalnya x² + 3xy memberi (2x + 3y, 3x).",
        "Contoh: f(x, y) = x² + 3xy memiliki ∇f = (2x + 3y, 3x), sehingga di (1, 2) nilainya (8, 3). Latihan: susun ∇f "
        "untuk f(x, y) = xy + y².",
        "Pembahasan tidak memakai operator diferensial secara formal; gradien ditulis sebagai vektor biasa.",
        "Subbab ini memakai turunan parsial Buku 16 Bab 3.",
        "Menukar urutan komponen sehingga gradien menunjuk arah yang salah.",
        S3,
    ),
    s(
        "Membaca gradien sebagai vektor laju",
        "Pembaca mampu membaca gradien sebagai vektor laju pada satu titik, lalu menafsirkan tandanya.",
        [
            "Komponen gradien sebagai laju pada tiap arah",
            "Tanda komponen sebagai arah kenaikan",
            "Contoh ∇f = (−2, 5) di satu titik",
        ],
        "Setiap komponen gradien menyatakan laju perubahan fungsi pada arah sumbu yang bersangkutan. Tanda positif "
        "berarti fungsi naik pada arah itu, dan tanda negatif berarti turun.",
        "Pertama baca tiap komponennya, lalu tafsirkan tandanya, kemudian simpulkan arah naik dan turunnya, misalnya "
        "(−2, 5) berarti turun pada arah x dan naik pada arah y.",
        "Contoh: ∇f = (−2, 5) di satu titik berarti fungsi turun 2 satuan per satuan x dan naik 5 satuan per satuan y di "
        "titik itu. Latihan: tafsirkan ∇f = (4, −1) di sebuah titik.",
        "Pembahasan tidak membahas laju pada arah miring; arah itu dibahas pada Bab 3.",
        "Subbab ini memakai Subbab C dan tafsir laju Buku 16 Bab 19.",
        "Menafsirkan gradien sebagai nilai fungsi, padahal gradien adalah vektor laju.",
        S1,
    ),
    s(
        "Gradien di titik tertentu dan pemeriksaannya",
        "Pembaca mampu menghitung gradien di satu titik, lalu memeriksanya dengan turunan berarah pada arah sumbu.",
        [
            "Substitusi titik setelah penurunan",
            "Pemeriksaan dengan turunan parsial di titik itu",
            "Contoh f(x, y) = x²y di (2, 3)",
        ],
        "Gradien di satu titik diperoleh dengan menurunkan lebih dahulu, lalu memasukkan koordinat titiknya. "
        "Pemeriksaannya memakai turunan parsial di titik yang sama.",
        "Pertama susun ∇f, lalu substitusikan titiknya, kemudian bandingkan dengan turunan parsial terpisah, misalnya x²y "
        "memberi (12, 4) di (2, 3).",
        "Contoh: f(x, y) = x²y memiliki ∇f = (2xy, x²), sehingga di (2, 3) nilainya (12, 4) dan f_x(2, 3) = 12. Latihan: "
        "hitung ∇f di (1, 2) untuk f(x, y) = xy².",
        "Pembahasan tidak membahas gradien pada titik yang tidak terdiferensialkan; titik seperti itu dibahas pada Bab 11.",
        "Subbab ini memakai Subbab C dan D.",
        "Memasukkan titik sebelum menurunkan, sehingga gradiennya menjadi vektor tetap.",
        S2,
    ),
    s(
        "Kasus batas: gradien nol",
        "Pembaca mampu mengenali gradien nol, lalu menjelaskan arti permukaan yang datar di titik itu.",
        [
            "Gradien nol sebagai vektor (0, 0)",
            "Permukaan yang tampak datar di titik itu",
            "Contoh f(x, y) = x² + y² di titik asal",
        ],
        "Gradien nol berarti kedua turunan parsialnya nol di titik itu. Di titik tersebut permukaan tampak datar, tetapi "
        "bentuknya belum tentu lembah atau bukit.",
        "Pertama hitung kedua turunan parsialnya, lalu cari titik yang membuat keduanya nol, kemudian simpulkan, misalnya "
        "x² + y² memberi gradien nol di titik asal.",
        "Contoh: f(x, y) = x² + y² memiliki ∇f = (0, 0) di titik asal dan permukaannya datar di sana. Latihan: cari titik "
        "dengan gradien nol pada f(x, y) = x² − y².",
        "Pembahasan tidak menentukan jenis titik dengan gradien nol; penentuan itu menjadi bahan Bab 13 dan Buku 18.",
        "Subbab ini memakai Subbab C sampai E dan menutup rangkaian pengenalan gradien.",
        "Menyimpulkan titik dengan gradien nol sebagai titik terendah, padahal jenisnya belum diketahui.",
        S3,
    ),
)
