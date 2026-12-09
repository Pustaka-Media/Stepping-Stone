# -*- coding: utf-8 -*-
"""bab09_c11.py — Bab 11 Buku 09: Peta Bentuk Dasar dan Keterbacaan Notasi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Peta Bentuk Dasar dan Keterbacaan Notasi",
    "Bab ini mengumpulkan seluruh bentuk dasar yang sudah dibahas menjadi satu peta, sekaligus mengatur cara "
    "menuliskannya. Peta itu menjadi rujukan cepat pada bab-bab berikutnya.",
    s(
        "Peta bentuk dasar: dari pangkat sampai arctangen",
        "Pembaca mampu memilih bentuk dasar yang tepat untuk sebuah integran tanpa menelusuri seluruh bab, lalu "
        "menjelaskan dasar pemilihannya.",
        [
            "Pengelompokan bentuk dasar menurut jenis fungsi",
            "Urutan pemeriksaan yang efisien",
            "Contoh pemilihan bentuk untuk x⁵, e^x, sin x, dan 1/(x² + 1)",
        ],
        "Peta bentuk dasar menyusun seluruh antiturunan yang sudah dibahas menurut jenis fungsinya. Urutan "
        "pemeriksaan yang tetap membuat pemilihan berlangsung cepat dan dapat diperiksa ulang.",
        "Pertama tentukan jenis fungsi pada integran, lalu pilih kelompok bentuknya, kemudian cocokkan dengan bentuk "
        "baku, misalnya x⁵ masuk kelompok pangkat.",
        "Contoh: x⁵ memakai aturan pangkat, e^x memakai keluarga eksponensial, dan 1/(x² + 1) memakai arctangen. "
        "Latihan: tentukan bentuk dasar untuk 1/x³, cos x, dan 1/(x² + 9).",
        "Peta ini hanya memuat bentuk yang sudah dibahas; bentuk yang belum muncul diserahkan ke Buku 11.",
        "Subbab ini merangkum Bab 4 sampai Bab 9 dan menjadi rujukan Bab 19.",
        "Memilih bentuk dasar hanya dari kemiripan huruf tanpa memeriksa jenis fungsinya, sehingga 1/x² disamakan "
        "dengan 1/x.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 tabel rumus "
        "antiturunan dasar.",
    ),
    s(
        "Menuliskan hasil dalam bentuk yang paling terbaca",
        "Pembaca mampu memilih penulisan hasil yang paling mudah dibaca dan diperiksa, lalu menjelaskan alasan "
        "pilihannya.",
        [
            "Bentuk pangkat negatif atau pecahan",
            "Penggabungan pecahan dengan penyebut sama",
            "Contoh penulisan hasil ∫x^{−2} dx",
        ],
        "Bentuk hasil yang berbeda dapat sama nilainya, tetapi tidak sama keterbacaannya. Penulisan yang terbaik "
        "adalah yang paling mudah diperiksa dengan penurunan.",
        "Pertama periksa apakah hasilnya dapat digabung, lalu pilih bentuk yang paling sedikit memuat tanda, "
        "kemudian periksa dengan penurunan, misalnya −1/x ditulis sebagai −x^{−1}.",
        "Contoh: ∫x^{−2} dx dapat ditulis −1/x + C atau −x^{−1} + C, dan keduanya sah. Latihan: tuliskan hasil "
        "∫x^{−3} dx dalam dua bentuk.",
        "Pembahasan tidak menetapkan satu bentuk baku untuk seluruh buku; pilihan disesuaikan dengan pemakaian "
        "berikutnya.",
        "Subbab ini memakai Subbab A dan menjadi pedoman penulisan Bab 20.",
        "Menggabungkan pecahan dengan penyebut berbeda tanpa menyamakan penyebut, sehingga bentuknya berubah nilai.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 penulisan hasil antiturunan.",
    ),
    s(
        "Batas keberlakuan setiap bentuk dasar",
        "Pembaca mampu menyebutkan batas keberlakuan bentuk dasar yang dipakai, lalu menunjukkan contoh yang gagal "
        "bila batas itu dilanggar.",
        [
            "Batas pangkat pada n = −1",
            "Batas arctangen pada penyebut yang dapat difaktorkan",
            "Contoh 1/x² dan 1/(x² − 1)",
        ],
        "Setiap bentuk dasar memiliki syarat yang membatasinya. Batas itu tidak selalu tertulis pada tabel, sehingga "
        "harus diingat bersama bentuknya.",
        "Pertama baca bentuk dasarnya, lalu sebutkan syaratnya, kemudian periksa apakah integran memenuhi syarat "
        "itu, misalnya 1/x² tidak dapat memakai bentuk logaritma.",
        "Contoh: 1/x² memakai aturan pangkat, bukan logaritma, dan 1/(x² − 1) memakai pemfaktoran, bukan arctangen. "
        "Latihan: sebutkan batas bentuk arctangen.",
        "Pembahasan tidak membahas syarat analitis yang menuntut bukti; syarat di sini dinyatakan secara praktis.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 18 Subbab B.",
        "Memakai bentuk dasar di luar batasnya karena tabel hanya dibaca pada kolom hasil tanpa kolom syarat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 batas keberlakuan bentuk dasar.",
    ),
    s(
        "Konsistensi lambang dan penulisan konstanta",
        "Pembaca mampu menuliskan konstanta integrasi dengan lambang yang konsisten, lalu menjelaskan mengapa "
        "lambang yang berganti-ganti menyulitkan pembaca.",
        [
            "Satu lambang konstanta untuk satu hasil",
            "Penulisan C, C₁, dan C₂ ketika ada beberapa selang atau tahap",
            "Contoh penulisan hasil yang memuat dua kali integrasi",
        ],
        "Lambang konstanta yang berganti-ganti tanpa penjelasan membuat hasil sulit dibaca dan sering disalahartikan "
        "sebagai konstanta berbeda. Kesepakatan lambang menjaga keterbacaan.",
        "Pertama tetapkan lambang untuk konstanta, lalu gunakan lambang berbeda hanya bila memang berbeda, kemudian "
        "jelaskan perbedaannya, misalnya C₁ dan C₂ pada dua selang.",
        "Contoh: hasil pada dua selang ditulis dengan C₁ dan C₂, sedangkan hasil satu selang cukup dengan C. Latihan: "
        "tuliskan hasil dua kali integrasi berturut-turut pada x.",
        "Pembahasan tidak mengatur tata tulis buku secara menyeluruh; aturan di sini hanya berlaku pada penulisan "
        "antiturunan.",
        "Subbab ini memakai Subbab B dan menjadi pedoman Bab 16 sampai Bab 17.",
        "Menuliskan C dan K untuk hal yang sama dalam satu hasil, sehingga pembaca mengira keduanya berbeda peran.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.4 penulisan konstanta integrasi.",
    ),
    s(
        "Notasi mana yang dipakai pada penulisan lanjut",
        "Pembaca mampu memilih antara notasi integral dan notasi turunan terbalik pada penulisan lanjut, lalu "
        "menjelaskan kelebihan masing-masing.",
        [
            "Notasi ∫f(x) dx dan notasi F′(x) = f(x)",
            "Kelebihan notasi integral pada perhitungan bertahap",
            "Kelebihan notasi turunan terbalik pada pembuktian",
        ],
        "Notasi integral lebih ringkas untuk perhitungan, sedangkan notasi turunan terbalik lebih jelas untuk "
        "pembuktian dan pemeriksaan. Keduanya menyatakan hal yang sama.",
        "Pertama tentukan tujuan penulisannya, lalu pilih notasi yang sesuai, kemudian jaga konsistensi di dalam "
        "satu paragraf, misalnya pembuktian memakai F′(x) = f(x).",
        "Contoh: pembuktian memakai pernyataan F′(x) = f(x), sedangkan perhitungan memakai ∫f(x) dx = F(x) + C. "
        "Latihan: tuliskan antiturunan 4x³ dalam kedua notasi.",
        "Pembahasan tidak membahas notasi Leibniz pada tingkat lanjut; bentuk itu menjadi bahan Buku 11 Bab 3.",
        "Subbab ini memakai Subbab D dan menjadi jembatan ke penulisan formal Bab 16.",
        "Mencampur kedua notasi dalam satu persamaan, sehingga persamaan menjadi tidak sah secara penulisan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 notasi antiturunan "
        "dan notasi integral.",
    ),
    s(
        "Kasus batas: tabel yang memuat bentuk di luar cakupan buku ini",
        "Pembaca mampu mengenali bentuk pada tabel yang belum dibahas, lalu memutuskan untuk menundanya sampai "
        "Buku 11.",
        [
            "Bentuk yang memerlukan teknik khusus",
            "Tanda bahwa sebuah bentuk berada di luar cakupan",
            "Contoh bentuk yang ditunda ke Buku 11",
        ],
        "Tabel antiturunan yang lengkap memuat banyak bentuk yang belum dapat diturunkan dengan alat buku ini. "
        "Mengenali tanda itu mencegah pembaca memaksakan aturan yang tidak berlaku.",
        "Pertama periksa apakah bentuknya termasuk tujuh kelompok dasar, lalu periksa apakah penulisan ulang "
        "sederhana dapat menjangkaunya, kemudian tunda bila keduanya gagal, misalnya x sin x dan ln(x² + 1).",
        "Contoh: x sin x dan ln(x² + 1) memerlukan teknik pada Buku 11, sedangkan x² tetap terjangkau di sini. "
        "Latihan: tandai bentuk yang ditunda pada tabel yang memuat enam baris.",
        "Pembahasan tidak memberi jalan pintas untuk bentuk tunda; seluruhnya diserahkan ke Buku 11 Bab 1 sampai "
        "Bab 15.",
        "Subbab ini menutup Bab 11 dan menjadi peta jalan menuju buku berikutnya.",
        "Memaksakan aturan pangkat pada x sin x karena bentuknya memuat pangkat, sehingga hasilnya tidak dapat "
        "diperiksa.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 bentuk yang "
        "memerlukan teknik khusus.",
    ),
)
