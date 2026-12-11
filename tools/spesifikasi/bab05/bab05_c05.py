# -*- coding: utf-8 -*-
"""bab05_c05.py — Bab 5 Buku 05: Optimasi Fungsi Rasional."""

from _umum import bab, s
from bab05.bab05_x_a3 import A3_C5

BAB = bab(
    "Optimasi Fungsi Rasional",
    "Bab ini menerapkan prosedur optimasi pada hasil bagi dua polinomial, dengan dua "
    "tambahan yang tidak muncul pada polinomial: domain berlubang di titik penyebut nol dan "
    "perilaku nilai fungsi yang membesar di dekat titik itu. Pembahasan berhenti pada "
    "penetapan ekstrem dan pemilihan jawaban yang sah; penggambaran asimtot beserta bentuk "
    "kurvanya menjadi milik Buku 06 Bab 6 sampai Bab 8.",
    s(
        "Domain fungsi rasional dan titik yang harus dikeluarkan dari calon",
        "Pembaca mampu menetapkan domain sebuah fungsi rasional lebih dahulu, lalu memastikan "
        "bahwa tidak satu pun titik kritis yang dilaporkan jatuh di luar domain itu.",
        [
            "Penentuan penyebut nol dan pengeluaran titik itu dari domain",
            "Pembedaan titik penyebut nol dari titik kritis, walaupun keduanya sama-sama "
            "membuat f′ tidak ada",
            "Penyaringan calon jawaban memakai domain, bukan memakai selang yang diberikan",
        ],
        "Fungsi rasional adalah fungsi berbentuk p(x)/q(x) dengan p dan q polinomial. "
        "Domainnya seluruh bilangan real kecuali titik dengan q(x) = 0; titik itu disebut "
        "titik kutub dan tidak pernah menjadi tempat nilai ekstrem.",
        "Pertama faktorkan penyebut dan kumpulkan akarnya sebagai titik terlarang, lalu "
        "tentukan domain sebagai garis bilangan tanpa titik itu, kemudian cari titik kritis "
        "hanya di dalam domain, misalnya f(x) = (x² + 1)/(x − 1) berdomain x ≠ 1 dan "
        "f′(x) = (x² − 2x − 1)/(x − 1)² sehingga titik kritisnya x = 1 ± √2.",
        "Contoh: f(x) = (x² + 1)/(x − 1) mempunyai titik kritis x = 1 + √2 ≈ 2,414 dan "
        "x = 1 − √2 ≈ −0,414, keduanya di dalam domain. Latihan: tentukan domain dan titik "
        "kritis f(x) = x/(x² + 1), yang memberi f′(x) = (1 − x²)/(x² + 1)² sehingga titik "
        "kritisnya x = −1 dan x = 1.",
        "Penetapan domain di sini dipakai sebagai penyaring calon; penggambaran perilaku "
        "fungsi di dekat titik kutub menjadi milik Buku 06 Bab 8 tentang asimtot tegak.",
        "Penyaringan domain melanjutkan pemeriksaan calon pada Bab 4 Subbab E, dan bahan "
        "penyederhanaan bentuk aljabar yang dipakai sudah dilatih pada Buku 01 Bab 7.",
        "Menyertakan titik penyebut nol sebagai calon jawaban karena f′ tidak ada di sana, "
        "padahal titik itu bukan anggota domain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§3.2 domain hasil bagi dan aturan hasil bagi.",
    ),
    s(
        "Turunan hasil bagi dan penyederhanaan sebelum mencari titik kritis",
        "Pembaca mampu menurunkan fungsi rasional dengan aturan hasil bagi, lalu "
        "menyederhanakan pembilangnya sampai titik kritisnya mudah dibaca.",
        [
            "Penerapan aturan hasil bagi pada p(x)/q(x) beserta penulisan hasilnya sebagai satu "
            "pecahan",
            "Penyederhanaan pembilang hasil turunan sampai berbentuk polinomial terfaktor",
            "Pemanfaatan bahwa penyebut kuadrat tidak pernah mengubah tanda, sehingga tanda f′ "
            "hanya ditentukan pembilang",
        ],
        "Aturan hasil bagi menyatakan bahwa turunan p/q adalah (p′q − pq′)/q². Karena q² "
        "selalu positif pada domain, tanda f′ sama dengan tanda p′q − pq′.",
        "Pertama tulis p, q, p′, dan q′ secara terpisah, lalu susun p′q − pq′ dan sederhanakan "
        "pembilangnya, kemudian tetapkan titik kritis dari pembilang itu saja, misalnya "
        "f(x) = (x² + 1)/(x − 1) memberi f′(x) = (x² − 2x − 1)/(x − 1)² sehingga titik "
        "kritisnya akar x² − 2x − 1 = 0.",
        "Contoh: f(x) = x/(x² + 1) memberi f′(x) = (1 − x²)/(x² + 1)² sehingga tanda f′ hanya "
        "ditentukan 1 − x², yaitu positif pada −1 < x < 1. Latihan: turunkan f(x) = (x − 2)/x² "
        "dan tentukan titik kritisnya, yang memberi f′(x) = (4 − x)/x³ sehingga x = 4 titik "
        "kritis.",
        "Penyederhanaan di sini berhenti pada bentuk yang cukup untuk membaca tanda; "
        "pemfaktoran lanjut dan penanganan akar tak rasional diserahkan ke Buku 01 Bab 6.",
        "Hasil turunan ini dipakai Subbab C sampai E, dan aturan hasil bagi yang dipakai "
        "sudah dibangun pada Buku 04 Bab 5.",
        "Mengembangkan pembilang secara berlebihan sampai kehilangan faktor bersama, sehingga "
        "titik kritis yang seharusnya tampak jelas menjadi tidak terbaca.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.3 aturan hasil "
        "bagi.",
    ),
    s(
        "Optimasi bentuk x + k/x dan penerapannya pada biaya",
        "Pembaca mampu mengoptimalkan keluarga fungsi x + k/x untuk k > 0, lalu memakainya "
        "menyelesaikan masalah biaya bahan dan biaya penyimpanan yang lazim berbentuk "
        "demikian.",
        [
            "Penurunan titik kritis x = √k dari f′(x) = 1 − k/x²",
            "Sifat bahwa titik kritis itu minimum global pada x > 0, dibuktikan dengan uji "
            "turunan kedua",
            "Penerapan pada biaya bahan yang berbentuk a·x + b/x",
        ],
        "Keluarga fungsi x + k/x dengan k > 0 dan x > 0 mencapai minimum di x = √k dengan nilai "
        "2√k. Bentuk ini muncul setiap kali satu suku biaya tumbuh sebanding x dan suku lain "
        "mengecil sebanding 1/x.",
        "Pertama turunkan f(x) = x + k/x sehingga f′(x) = 1 − k/x², lalu selesaikan "
        "f′(x) = 0 dan peroleh x = √k, kemudian periksa f″(x) = 2k/x³ > 0 untuk memastikan "
        "minimum, misalnya k = 4 memberi minimum di x = 2 dengan nilai 4.",
        "Contoh: biaya total pemesanan dan penyimpanan sebuah toko ditulis B(x) = 3x + 300/x "
        "ratus ribu rupiah untuk x kali pemesanan per tahun, sehingga B′(x) = 3 − 300/x² dan "
        "x = 10 memberi biaya 30 + 30 = 60 ratus ribu rupiah, yaitu nilai terkecil. Latihan: "
        "cari x yang meminimumkan B(x) = 5x + 245/x untuk x > 0.",
        "Bentuk yang digarap di sini hanya dua suku; bentuk biaya tiga suku atau bersuku "
        "pangkat lain diselesaikan dengan prosedur umum Subbab B, dan penafsiran ekonominya "
        "yang lebih lengkap menjadi milik Bab 9 buku ini.",
        "Subbab ini menjadi jembatan ke penerapan ekonomi Bab 9 dan Bab 10, sementara "
        "keterampilan turunan yang dipakai sudah tuntas di Buku 04 Bab 5.",
        "Melupakan syarat x > 0 lalu memakai titik kritis negatif −√k yang bukan anggota "
        "domain soal.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, "
        "McGraw-Hill (2005), Bab 9 optimasi fungsi satu peubah pada model biaya.",
    ),
    s(
        "Nilai ekstrem fungsi rasional pada selang terbatas",
        "Pembaca mampu menjalankan prosedur selang tertutup pada fungsi rasional, dengan "
        "memeriksa lebih dahulu bahwa selangnya tidak memuat titik kutub.",
        [
            "Pemeriksaan titik kutub terhadap selang sebelum prosedur dijalankan",
            "Penerapan prosedur tiga langkah Bab 4 pada fungsi rasional",
            "Pembacaan hasil ketika fungsi sangat curam di dekat ujung selang",
        ],
        "Fungsi rasional kontinu pada selang tertutup selama selang itu tidak memuat titik "
        "kutub. Bila memuat, teorema nilai ekstrem tidak berlaku dan prosedur selang tertutup "
        "tidak sah dipakai.",
        "Pertama periksa apakah q(x) = 0 terjadi di dalam [a, b], lalu bila tidak ada lanjutkan "
        "prosedur biasa dengan calon a, b, dan titik kritis interior, kemudian bandingkan "
        "nilainya, misalnya f(x) = (x² + 1)/(x − 1) pada [2, 4] memberi calon 2, 1 + √2, 4 "
        "dengan nilai 5, ≈ 4,83, dan ≈ 5,67 sehingga minimum di x = 1 + √2.",
        "Contoh: f(x) = (x² + 1)/(x − 1) pada [2, 4] mencapai minimum ≈ 4,828 di "
        "x = 1 + √2 ≈ 2,414 dan maksimum ≈ 5,667 di x = 4. Latihan: cari nilai maksimum dan "
        "minimum f(x) = x/(x² + 1) pada [0, 2], yang memberi calon 0, 1, 2 dengan nilai 0, "
        "0,5, dan 0,4.",
        "Prosedur ini hanya berlaku bila selang bersih dari titik kutub; bila titik kutub "
        "masuk selang, pembacaannya sebagai perilaku menuju tak hingga menjadi milik Buku 06 "
        "Bab 8.",
        "Subbab ini menerapkan prosedur Bab 4 pada keluarga fungsi Bab 5, dan pemeriksaan "
        "kekontinuan yang dipakai sudah dibangun pada Buku 03 Bab 9.",
        "Menjalankan prosedur selang tertutup pada selang yang memuat titik kutub lalu "
        "melaporkan nilainya sebagai maksimum, padahal nilainya tidak terhingga.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.1 penerapan metode selang tertutup pada fungsi rasional.",
    ),
    s(
        "Kasus batas: titik kritis yang berimpit dengan batas domain",
        "Pembaca mampu menangani fungsi rasional yang titik kritisnya berimpit dengan batas "
        "domain, sehingga pemeriksaan harus memakai limit, bukan nilai fungsi.",
        [
            "Contoh f(x) = x + 1/x pada x > 0 yang batas domainnya 0 dan titik kritisnya di "
            "dalam",
            "Perbandingan dengan g(x) = x + 1/x pada x ≥ 1 yang titik kritisnya di luar selang",
            "Kesimpulan bahwa batas domain terbuka harus diperiksa dengan limit",
        ],
        "Titik kritis berimpit dengan batas domain adalah titik kritis yang terletak tepat di "
        "ujung domain, tempat fungsi mungkin tidak terdefinisi. Pada keadaan itu nilai "
        "pembanding diambil dari limit satu sisi.",
        "Pertama tentukan batas domain dan titik kritis, lalu bandingkan letaknya, kemudian "
        "bila berimpit hitung limit satu sisi dan gunakan hasilnya sebagai pembanding, "
        "misalnya f(x) = x + 1/x pada x > 0 memberi limit ∞ di x → 0⁺ sehingga nilai minimum "
        "datang dari titik kritis x = 1.",
        "Contoh: f(x) = x + 1/x pada x > 0 memberi minimum 2 di x = 1 karena limit di batas "
        "kiri menuju tak hingga; sebaliknya pada selang 1 ≤ x ≤ 4 fungsi itu naik sehingga "
        "minimumnya di x = 1 bernilai 2 dan maksimumnya di x = 4 bernilai 4,25. Latihan: "
        "tentukan nilai minimum f(x) = x² + 4/x pada x > 0.",
        "Pemeriksaan limit di batas domain di sini hanya dipakai sebagai pembanding; "
        "penggambaran perilaku itu sebagai asimtot tegak menjadi milik Buku 06 Bab 8.",
        "Subbab ini menutup Bab 5 dan menyiapkan pola yang sama untuk fungsi trigonometri pada "
        "Bab 6, yaitu batas domain yang harus diperiksa dengan limit.",
        "Mengambil nilai fungsi di batas domain terbuka seolah-olah titik itu termasuk, "
        "padahal fungsinya tidak terdefinisi di sana.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.6 perilaku di batas "
        "domain fungsi rasional.",
    ),
    A3_C5,
)
