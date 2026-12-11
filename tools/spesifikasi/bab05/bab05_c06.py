# -*- coding: utf-8 -*-
"""bab05_c06.py — Bab 6 Buku 05: Optimasi Fungsi Trigonometri."""

from _umum import bab, s
from bab05.bab05_x_a3 import A3_C6

BAB = bab(
    "Optimasi Fungsi Trigonometri",
    "Bab ini memakai periodisitas dan simetri untuk mempersempit pencarian ekstrem "
    "trigonometri ke satu periode, lalu memeriksa titik ujung periode itu sebagai pembanding. "
    "Bentuk grafik berosilasi, amplitudo, dan fase tidak digambar ulang di sini karena sudah "
    "dibangun pada Buku 02 Bab 14; yang digarap hanya penetapan nilai terbaik beserta "
    "titiknya.",
    s(
        "Pembatasan pencarian pada satu periode",
        "Pembaca mampu mempersempit pencarian ekstrem fungsi trigonometri ke satu periode "
        "dasar, lalu menyatakan bahwa pola yang sama berulang pada periode berikutnya.",
        [
            "Penentuan periode dasar fungsi sinus dan kosinus beserta kelipatan sudut di "
            "dalamnya",
            "Penyusunan titik kritis x = π/2 + kπ untuk fungsi sinus sebagai daftar tak "
            "berhingga",
            "Pembatasan daftar ke satu periode, misalnya 0 ≤ x < 2π, tanpa kehilangan nilai "
            "terbesar",
        ],
        "Periode dasar fungsi sin x adalah 2π karena sin(x + 2π) = sin x. Bila f periodik "
        "dengan periode T, nilai ekstremnya berulang setiap T sehingga cukup dicari pada satu "
        "periode.",
        "Pertama tentukan periode dasar fungsi, lalu selesaikan f′(x) = 0 dan tulis jawabannya "
        "dengan penanda k bilangan bulat, kemudian pilih nilai k yang menempatkan titik kritis "
        "di dalam satu periode, misalnya f(x) = sin x memberi f′(x) = cos x = 0 pada "
        "x = π/2 + kπ sehingga dalam [0, 2π) diperoleh x = π/2 dan x = 3π/2.",
        "Contoh: f(x) = sin x pada [0, 2π] mencapai maksimum 1 di x = π/2 dan minimum −1 di "
        "x = 3π/2, serta bernilai 0 di kedua ujung. Latihan: tentukan titik kritis "
        "f(x) = cos x pada [0, 2π] beserta nilai maksimum dan minimumnya.",
        "Pembatasan pada satu periode hanya berlaku untuk fungsi periodik murni; fungsi "
        "trigonometri yang ditambah suku lain seperti x + sin x tidak periodik dan "
        "diselesaikan dengan prosedur umum Bab 4.",
        "Pembatasan ini memakai bahan periode yang sudah dibangun pada Buku 02 Bab 14, dan "
        "turunan fungsi trigonometri yang dipakai sudah tuntas di Buku 04 Bab 6.",
        "Menuliskan hanya satu titik kritis lalu mengabaikan titik kritis lain dalam periode "
        "yang sama, sehingga minimum di 3π/2 terlewat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 optimasi fungsi trigonometri pada selang tertutup.",
    ),
    s(
        "Simetri dan titik kritis trigonometri",
        "Pembaca mampu memakai simetri fungsi trigonometri untuk menurunkan jumlah titik "
        "kritis yang perlu diperiksa dan memeriksa hasilnya dengan nilai di titik simetrinya.",
        [
            "Simetri ganjil sin(−x) = −sin x dan simetri genap cos(−x) = cos x",
            "Pemanfaatan simetri untuk memeriksa nilai pada sudut negatif",
            "Pemeriksaan silang nilai pada sudut-sudut istimewa 0, π/6, π/4, π/3, π/2",
        ],
        "Simetri ganjil berarti grafik fungsi setangkup terhadap titik asal, simetri genap "
        "berarti setangkup terhadap sumbu tegak. Nilai fungsi trigonometri pada sudut istimewa "
        "dipakai sebagai pemeriksa hasil optimasi.",
        "Pertama kenali jenis simetri fungsi, lalu pakai simetri untuk menyimpulkan nilai di "
        "sudut negatif dari nilai di sudut positif, kemudian periksa hasil dengan nilai pada "
        "sudut istimewa, misalnya f(x) = sin x + cos x pada [0, π/2] memberi titik kritis "
        "x = π/4 dengan nilai √2 ≈ 1,414.",
        "Contoh: f(x) = sin x + cos x mencapai maksimum √2 di x = π/4 dan nilai di ujung "
        "f(0) = f(π/2) = 1, sehingga maksimum itu sah. Latihan: tentukan nilai maksimum "
        "f(x) = 2 sin x + cos x pada [0, π/2] dan periksa hasilnya dengan nilai di ujungnya.",
        "Simetri di sini dipakai untuk mempersingkat pemeriksaan, bukan untuk menggambar "
        "grafik; penggambaran bentuk gelombang beserta amplitudo dan fasenya tetap menjadi "
        "milik Buku 02 Bab 14.",
        "Subbab ini melanjutkan pembatasan periode Subbab A dan memakai nilai sudut istimewa "
        "yang dihitung pada Buku 01 Bab 15.",
        "Menganggap nilai maksimum selalu 1 karena ingat amplitudo fungsi sinus, padahal "
        "penjumlahan dua fungsi trigonometri dapat melampaui 1.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 turunan fungsi "
        "trigonometri lain dan penggunaannya pada optimasi.",
    ),
    s(
        "Nilai ekstrem fungsi berbentuk a sin x + b cos x",
        "Pembaca mampu menentukan nilai terbesar dan terkecil fungsi a sin x + b cos x beserta "
        "titiknya, dengan dua cara: lewat turunan dan lewat amplitudo gabungan.",
        [
            "Titik kritis dari penurunan a sin x + b cos x dan penyelesaian tan x = a/b",
            "Rumus amplitudo gabungan √(a² + b²) sebagai nilai ekstrem",
            "Pemeriksaan kesesuaian kedua cara sebagai verifikasi",
        ],
        "Fungsi a sin x + b cos x mempunyai nilai terbesar √(a² + b²) dan terkecil "
        "−√(a² + b²). Amplitudo gabungan itu disebut juga amplitudo resultan, dan titik "
        "ekstremnya memenuhi tan x = a/b.",
        "Pertama turunkan f(x) = a sin x + b cos x sehingga f′(x) = a cos x − b sin x, lalu "
        "selesaikan f′(x) = 0 menjadi tan x = a/b, kemudian hitung nilai fungsi di titik itu "
        "dan bandingkan dengan √(a² + b²), misalnya 2 sin x + cos x memberi amplitudo √5 ≈ "
        "2,236.",
        "Contoh: f(x) = 2 sin x + cos x mempunyai nilai maksimum √5 ≈ 2,236 dan minimum −√5, "
        "dengan titik maksimum memenuhi tan x = 2. Latihan: tentukan nilai maksimum "
        "f(x) = 3 sin x + 4 cos x beserta titiknya.",
        "Bentuk yang digarap dibatasi pada dua suku dengan sudut sama; penjumlahan tiga suku "
        "atau sudut berbeda diselesaikan dengan prosedur umum pada Subbab A, dan penulisan "
        "bentuk sebagai satu sinus tergeser menjadi bahan Buku 02 Bab 14.",
        "Subbab ini memberi jalan pintas yang diperiksa silang dengan turunan, sehingga "
        "memperkuat kebiasaan verifikasi yang dipakai lagi pada Bab 20.",
        "Menjumlahkan amplitudo kedua suku menjadi a + b, padahal amplitudo gabungan adalah "
        "√(a² + b²) yang selalu lebih kecil dari penjumlahan itu.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 nilai ekstrem fungsi "
        "trigonometri gabungan.",
    ),
    s(
        "Optimasi pada selang yang lebih lebar daripada satu periode",
        "Pembaca mampu menentukan nilai ekstrem fungsi trigonometri pada selang yang memuat "
        "beberapa periode dengan mendaftar seluruh titik kritis di dalamnya.",
        [
            "Pendaftaran titik kritis x = π/2 + kπ untuk setiap k yang menempatkannya di dalam "
            "selang",
            "Penghitungan nilai fungsi di seluruh titik itu beserta titik ujung",
            "Kesimpulan bahwa nilai terbesar berulang setiap periode sehingga dapat diperiksa "
            "pada satu periode saja",
        ],
        "Selang lebih lebar daripada satu periode adalah selang dengan panjang melebihi T. Pada "
        "selang semacam itu jumlah titik kritis bertambah, tetapi himpunan nilai fungsinya "
        "sama dengan himpunan nilai pada satu periode.",
        "Pertama tentukan periode T, lalu bagi selang menjadi kelipatan T dan daftar titik "
        "kritis pada tiap penggal, kemudian hitung nilainya dan pilih yang terbesar, misalnya "
        "f(x) = sin x pada [0, 4π] memberi maksimum 1 di x = π/2 dan x = 5π/2.",
        "Contoh: f(x) = sin x pada [0, 4π] mencapai maksimum 1 di dua titik, yaitu π/2 dan "
        "5π/2, dan minimum −1 di 3π/2 serta 7π/2. Latihan: sebutkan seluruh titik maksimum "
        "f(x) = cos x pada [0, 6π].",
        "Penanganan di sini berhenti pada daftar titik yang berhingga; selang tak berhingga "
        "tidak dibahas karena nilai ekstrem fungsi periodik berulang tanpa henti dan "
        "pertanyaannya berubah menjadi pertanyaan tentang himpunan nilai.",
        "Subbab ini memperluas Subbab A ke selang yang lebih panjang dan menyiapkan kesadaran "
        "bahwa jawaban optimasi dapat berupa lebih dari satu titik.",
        "Melaporkan satu titik saja sebagai jawaban padahal nilai terbesar tercapai di "
        "beberapa titik sekaligus.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 contoh optimasi pada selang beberapa periode.",
    ),
    s(
        "Kasus batas: titik kritis yang berimpit dengan titik ujung periode",
        "Pembaca mampu memeriksa nilai fungsi pada titik ujung periode dan menjelaskan mengapa "
        "titik ujung itu tidak boleh dilewati walaupun turunannya tidak nol di sana.",
        [
            "Contoh f(x) = cos x pada [0, π/2] yang nilai terbesarnya justru di titik ujung 0",
            "Perbandingan dengan selang [0, π] yang titik ujungnya bernilai paling kecil",
            "Kesimpulan bahwa periodisitas tidak membebaskan pemeriksaan titik ujung",
        ],
        "Titik ujung periode adalah batas selang yang diberikan soal, bukan selalu titik awal "
        "periode dasar. Nilai fungsi di titik ujung dapat menjadi jawaban walaupun f′ tidak "
        "nol di sana.",
        "Pertama daftar titik kritis di dalam selang, lalu tambahkan kedua titik ujung, "
        "kemudian hitung seluruh nilai dan pilih yang terbesar, misalnya f(x) = cos x pada "
        "[0, π/2] memberi nilai 1 di x = 0, 0,707 di x = π/4, dan 0 di x = π/2.",
        "Contoh: f(x) = cos x pada [0, π/2] mencapai maksimum 1 di titik ujung x = 0, "
        "sedangkan pada [0, π] nilai terbesarnya juga 1 di x = 0 tetapi nilai terkecilnya −1 "
        "di x = π. Latihan: tentukan nilai maksimum f(x) = sin x pada [π/6, 5π/6] dan "
        "sebutkan titiknya.",
        "Pemeriksaan titik ujung di sini menutup Bab 6; analisis lengkap perilaku fungsi "
        "periodik beserta titik beloknya menjadi milik Buku 06 Bab 10.",
        "Subbab ini menutup Bab 6 dengan mengulang pesan Bab 4: titik ujung selalu calon, dan "
        "meminjamkan analisis bentuk gelombangnya kepada Buku 06 Bab 10.",
        "Menganggap titik ujung periode selalu bernilai nol sehingga tidak perlu dihitung, "
        "padahal pada [0, π/2] titik ujung 0 justru memberi nilai terbesar.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.1 pemeriksaan titik "
        "ujung selang tertutup.",
    ),
    A3_C6,
)
