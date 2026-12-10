# -*- coding: utf-8 -*-
"""bab18_c04.py — Bab 4 Buku 18: Matriks Hessian dan Uji Turunan Kedua."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 uji turunan kedua."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 matriks Hessian."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 uji determinan."

BAB = bab(
    "Matriks Hessian dan Uji Turunan Kedua",
    "Bab ini membentuk matriks turunan kedua dan memakai determinannya untuk mengklasifikasikan titik kritis. Uji "
    "dua kali dua memakai D dan fxx; untuk dimensi umum klasifikasikan lewat definiteness matriks, bukan determinan "
    "saja.",
    "Tanpa pembahasan aljabar linear nilai eigen secara rinci; sifat tanda matriks hanya dipakai lewat pemeriksaan "
    "langsung pada kasus dua dan tiga peubah.",
    s(
        "Menyusun matriks Hessian",
        "Pembaca mampu menyusun matriks Hessian sebuah fungsi dua peubah, lalu menghitungnya di satu titik kritis.",
        [
            "Empat turunan orde dua sebagai entri matriks",
            "Kesamaan turunan campuran pada fungsi mulus",
            "Contoh f(x, y) = x² + 4y²",
        ],
        "Matriks Hessian memuat turunan parsial orde dua tersusun dalam bentuk dua kali dua. Pada fungsi mulus, kedua entri "
        "campurannya sama sehingga matriksnya simetris.",
        "Pertama hitung keempat turunan orde duanya, lalu susun matriksnya, kemudian substitusikan titik kritisnya, "
        "misalnya x² + 4y² memberi matriks diagonal (2, 8).",
        "Contoh: f(x, y) = x² + 4y² memiliki Hessian dengan entri 2, 0, 0, dan 8 di setiap titik. Latihan: susun Hessian "
        "f(x, y) = x² + y² + xy.",
        "Pembahasan tidak membahas Hessian untuk fungsi lebih dari tiga peubah; bentuk itu hanya disebut sebagai perluasan.",
        "Subbab ini memakai turunan orde dua Buku 16 Bab 5.",
        "Menempatkan turunan campuran pada posisi yang salah, sehingga matriksnya tidak simetris.",
        S1,
    ),
    s(
        "Determinan Hessian dan perannya",
        "Pembaca mampu menghitung determinan Hessian, lalu menjelaskan perannya pada uji turunan kedua.",
        [
            "Determinan sebagai selisih hasil kali silang",
            "Nilai determinan positif, negatif, atau nol",
            "Contoh f(x, y) = x² + 4y² dan x² − y²",
        ],
        "Determinan Hessian adalah f_xx f_yy dikurangi kuadrat f_xy. Nilai positif atau negatifnya menjadi penanda pertama "
        "jenis titik kritis.",
        "Pertama hitung keempat entri Hessian, lalu susun determinannya, kemudian periksa tandanya, misalnya x² + 4y² "
        "memberi 16.",
        "Contoh: f(x, y) = x² + 4y² memiliki determinan 16 yang positif, sedangkan x² − y² memiliki determinan −4 yang "
        "negatif. Latihan: hitung determinan Hessian f(x, y) = x² + y² + xy.",
        "Pembahasan tidak membahas determinan untuk matriks tiga kali tiga secara rinci; kasus itu dibahas pada Bab 14.",
        "Subbab ini memakai Subbab A dan turunan campuran Buku 16 Bab 5.",
        "Menjumlahkan entri diagonal sebagai determinan, sehingga tandanya tidak bermakna.",
        S2,
    ),
    s(
        "Uji turunan kedua dengan determinan dan f_xx",
        "Pembaca mampu mengklasifikasikan titik kritis dengan uji turunan kedua, lalu menuliskan kesimpulan tiap kasus.",
        [
            "Determinan positif dan f_xx positif sebagai lembah",
            "Determinan positif dan f_xx negatif sebagai puncak",
            "Determinan negatif sebagai pelana",
        ],
        "Bila determinan positif, jenis titik ditentukan tanda f_xx: positif memberi lembah, negatif memberi puncak. Bila "
        "determinan negatif, titiknya berupa pelana.",
        "Pertama hitung determinan dan f_xx, lalu cocokkan dengan tiga kasus, kemudian simpulkan, misalnya x² + 4y² memberi "
        "lembah.",
        "Contoh: f(x, y) = x² + 4y² memiliki determinan 16 dan f_xx = 2 sehingga titik asal lembah, sedangkan x² − y² "
        "memiliki determinan −4 sehingga titik asal pelana. Latihan: klasifikasikan titik kritis f(x, y) = −x² − y².",
        "Pembahasan tidak membahas kasus determinan nol; keadaan itu dibahas pada Bab 5.",
        "Subbab ini memakai Subbab B dan titik kritis Bab 3.",
        "Memakai tanda determinan saja tanpa memeriksa tanda f_xx, sehingga puncak disalahartikan sebagai lembah.",
        S3,
    ),
    s(
        "Pemeriksaan hasil uji dengan nilai di sekitar titik",
        "Pembaca mampu memeriksa hasil uji turunan kedua dengan nilai fungsi di sekitar titik, lalu memastikan "
        "kesimpulannya.",
        [
            "Nilai fungsi pada beberapa titik di sekitar",
            "Perbandingan dengan nilai di titik kritis",
            "Contoh f(x, y) = x² + 4y² di titik asal",
        ],
        "Hasil uji turunan kedua diperiksa dengan menghitung nilai fungsi pada beberapa titik di sekitar titik kritis. "
        "Kesimpulan uji harus sesuai dengan pola nilai tersebut.",
        "Pertama hitung nilai di titik kritis, lalu hitung nilai di beberapa titik sekitar, kemudian bandingkan, misalnya "
        "x² + 4y² selalu lebih besar daripada nilai di titik asal.",
        "Contoh: f(x, y) = x² + 4y² bernilai 0 di titik asal dan positif di semua titik lain, sesuai kesimpulan lembah. "
        "Latihan: periksa kesimpulan pelana pada f(x, y) = x y.",
        "Pembahasan tidak membahas pemeriksaan dengan kurva tingkat; pemeriksaan memakai nilai pada beberapa titik saja.",
        "Subbab ini memakai Subbab C dan pemeriksaan geometris Bab 3.",
        "Memilih titik pemeriksa yang kebetulan bernilai sama, sehingga kesimpulannya tidak meyakinkan.",
        S1,
    ),
    s(
        "Kasus batas: determinan nol dan uji yang gagal",
        "Pembaca mampu mengenali determinan nol, lalu menjelaskan mengapa uji turunan kedua tidak memberi kesimpulan.",
        [
            "Determinan nol sebagai kasus tak pasti",
            "Kebutuhan uji alternatif",
            "Contoh f(x, y) = x⁴ + y⁴ dan x y di titik asal",
        ],
        "Determinan Hessian nol membuat uji turunan kedua tidak memberi kesimpulan. Jenis titik kritis harus ditentukan "
        "dengan pemeriksaan lain di sekitar titik itu.",
        "Pertama hitung determinannya, lalu periksa apakah nilainya nol, kemudian pilih pemeriksaan alternatif, misalnya "
        "x⁴ + y⁴ memberi determinan nol di titik asal.",
        "Contoh: f(x, y) = x⁴ + y⁴ memiliki determinan Hessian nol di titik asal, sehingga jenis titiknya ditentukan dengan "
        "pemeriksaan nilai di sekitarnya. Latihan: periksa determinan Hessian x y di titik asal.",
        "Pembahasan tidak membahas uji lanjutan dengan turunan orde lebih tinggi; kasus tak pasti hanya diserahkan ke "
        "Bab 5.",
        "Subbab ini memakai Subbab C dan menutup rangkaian uji turunan kedua.",
        "Menyimpulkan titik kritis sebagai pelana hanya karena determinannya nol.",
        S2,
    ),
)
