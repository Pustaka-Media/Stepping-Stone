# -*- coding: utf-8 -*-
"""bab01_c20.py — Bab 20 Buku 01: Perilaku grafik: akar, multiplisitas, dan ujung kurva."""

from _umum import bab, s

BAB = bab(
    "Perilaku grafik: akar, multiplisitas, dan ujung kurva",
    "Perkiraan grafik polinomial dibentuk tanpa alat turunan, yaitu dari akar beserta "
    "multiplisitasnya, koefisien utama, dan perilaku kedua ujung kurva, dan pembaca mampu "
    "menentukan titik potong sumbu, menafsirkan multiplisitas ganjil yang memotong dan genap yang "
    "menyinggung, memprediksi perilaku ujung dari suku berderajat tertinggi, lalu menguji dugaan "
    "sketsa dengan nilai uji, dan uji turunan pertama dan kedua tidak dipakai, dan perilaku ujung "
    "dijelaskan lewat tanda suku utama, bukan lewat notasi limit.",
    s(
        "Titik potong sumbu dan akar berulang",
        "Pembaca dapat menentukan seluruh titik potong grafik dengan kedua sumbu serta mengenali akar "
        "berulang dari bentuk faktorisasi sebuah polinomial.",
        [
            "Titik potong sumbu y dari nilai f(0)",
            "Titik potong sumbu x dari akar polinomial",
            "Akar berulang sebagai faktor berpangkat lebih dari satu",
            "Perbandingan banyaknya akar real dengan derajat",
        ],
        "Akar polinomial adalah nilai x yang membuat P(x) = 0 dan sekaligus menjadi absis titik "
        "potong grafik dengan sumbu x. Akar berulang adalah akar yang faktornya muncul lebih dari "
        "satu kali. P(x) = aₙ(x − c₁)^k₁(x − c₂)^k₂ dengan k sebagai multiplisitas; titik potong "
        "sumbu y ditulis (0, P(0)).",
        "Faktorkan P(x), daftarkan setiap faktor beserta pangkatnya sebagai multiplisitas, hitung "
        "P(0) untuk titik potong sumbu y, lalu tempatkan titik potong sumbu x pada garis bilangan.",
        "Contoh: Polinomial P(x) = (x + 1)²(x − 3) memotong sumbu x di (−1, 0) dan (3, 0) dengan "
        "multiplisitas 2 dan 1, serta memotong sumbu y di P(0) = 1 · (−3) = −3. Latihan: sebutkan "
        "titik potong sumbu x dan multiplisitasnya pada P(x) = (x − 1)²(x + 2).",
        "Penentuan titik potong pada tiga polinomial terfaktor, termasuk satu contoh berakar berulang "
        "dan satu contoh tanpa akar real. Hanya akar real yang menghasilkan titik potong; faktor "
        "kuadrat tak tereduksi tidak memotong sumbu x dan keberadaannya sudah dijelaskan pada Bab 6.",
        "Bab 5 buku ini menyediakan alat untuk menemukan akar yang dipakai di sini, dan Bab 6 "
        "menjelaskan faktor yang tidak menghasilkan titik potong, sedangkan sketsa lengkapnya "
        "diperiksa di Buku 06 Bab 5.",
        "Menghitung akar berulang sebagai dua titik potong berbeda; mencari titik potong sumbu y "
        "dengan menyamakan P(x) = 0; menyimpulkan polinomial derajat tiga pasti memotong sumbu x tiga "
        "kali.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §9.1 akar kuadrat dan nilai mutlak.",
    ),
    s(
        "Multiplisitas ganjil memotong dan genap menyinggung",
        "Pembaca dapat membedakan perilaku grafik di akar bermultiplisitas ganjil dari akar "
        "bermultiplisitas genap serta menjelaskan alasannya lewat tanda faktor.",
        [
            "Akar multiplisitas ganjil yang memotong sumbu x",
            "Akar multiplisitas genap yang menyinggung dan tidak berganti tanda",
            "Pengaruh besar multiplisitas terhadap kedataran kurva",
            "Verifikasi lewat nilai uji dua sisi",
        ],
        "Multiplisitas ganjil membuat faktor berubah tanda ketika melewati akarnya sehingga grafik "
        "memotong sumbu. Multiplisitas genap membuat faktor tetap bertanda sama sehingga grafik "
        "menyinggung sumbu. Faktor (x − c)^k dengan k ganjil atau genap; nilai uji x = c − t dan x = "
        "c + t untuk t positif yang kecil.",
        "Ambil nilai uji sedikit di kiri dan sedikit di kanan akar, hitung tanda faktor (x − c)^k "
        "pada keduanya, lalu simpulkan memotong bila tandanya berbeda dan menyinggung bila sama.",
        "Contoh: Pada P(x) = x²(x − 1)³ akar x = 0 bermultiplisitas 2 sehingga grafik menyinggung "
        "sumbu, terbukti dari P(−0,1) = 0,01 · (−1,331) dan P(0,1) = 0,01 · (−0,729) yang keduanya "
        "negatif. Latihan: jelaskan perilaku grafik P(x) = x³(x − 2)² di x = 0 dan x = 2.",
        "Penjelasan berbasis tanda faktor diikuti tiga contoh bermultiplisitas 1, 2, dan 3, "
        "masing-masing disertai dua nilai uji di sekitar akarnya. Kesimpulan ini berlaku untuk "
        "polinomial yang seluruh faktornya diketahui; pada fungsi non-polinomial perilaku di titik "
        "nol memerlukan pemeriksaan terpisah di Buku 06 Bab 4.",
        "Bab 3 buku ini menyediakan teknik tabel tanda yang menjadi dasar penjelasan tersebut, dan "
        "kedataran kurva di sekitar akar dikonfirmasi lewat turunan di Buku 06 Bab 4.",
        "Menyimpulkan grafik selalu memotong sumbu di setiap akar; menganggap multiplisitas besar "
        "membuat kurva semakin tajam padahal semakin datar; menguji tanda hanya pada satu sisi akar.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §9.1 akar kuadrat dan nilai mutlak.",
    ),
    s(
        "Perilaku ujung kurva dari suku berderajat tertinggi",
        "Pembaca dapat memprediksi arah kedua ujung grafik polinomial dari derajat dan tanda "
        "koefisien utamanya tanpa menghitung nilai fungsi yang sangat besar.",
        [
            "Dominasi suku aₙxⁿ untuk |x| besar",
            "Empat kombinasi derajat genap dan ganjil dengan koefisien positif dan negatif",
            "Perbandingan pertumbuhan antarsuku",
            "Tafsiran arah naik dan turun di ujung",
        ],
        "Perilaku ujung adalah arah nilai fungsi ketika x membesar tanpa batas ke arah positif maupun "
        "negatif. Suku utama adalah suku berderajat tertinggi yang mendominasi perilaku tersebut. "
        "P(x) mendekati aₙxⁿ untuk |x| besar; derajat genap memberi arah ujung yang sama di kedua "
        "sisi sedangkan derajat ganjil memberi arah yang berlawanan.",
        "Baca derajat n dan tanda aₙ: bila n genap dan aₙ > 0 kedua ujung naik, bila n genap dan aₙ < "
        "0 kedua ujung turun, dan bila n ganjil dengan aₙ > 0 ujung kiri turun sementara ujung kanan "
        "naik.",
        "Contoh: Polinomial P(x) = −2x⁴ + 5x³ − x + 7 berperilaku seperti −2x⁴ di kedua ujung "
        "sehingga nilainya menurun tanpa batas, terbukti dari P(10) = −20000 + 5000 − 10 + 7 = "
        "−15003. Latihan: tentukan perilaku ujung kurva P(x) = −3x⁵ + 2x².",
        "Empat kasus perilaku ujung diringkas lewat contoh numerik dengan x besar, disertai "
        "penjelasan mengapa suku berderajat lebih rendah boleh diabaikan. Kesimpulan ini hanya "
        "menggambarkan arah dan bukan nilai; untuk fungsi rasional perilaku ujung ditentukan "
        "perbandingan derajat pembilang dan penyebut pada Bab 21.",
        "Bab 4 buku ini menyediakan hukum pangkat untuk membandingkan pertumbuhan suku, dan penentuan "
        "nilai ujung secara formal lewat limit dikerjakan di Buku 06 Bab 8.",
        "Menentukan perilaku ujung dari suku yang ditulis paling akhir; mengabaikan tanda koefisien "
        "utama; menyamakan perilaku ujung fungsi rasional dengan perilaku polinomial.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §9.1 akar kuadrat dan nilai mutlak.",
    ),
    s(
        "Menguji dugaan sketsa dengan nilai uji dan pertidaksamaan",
        "Pembaca dapat memeriksa kebenaran sebuah sketsa grafik dengan menghitung nilai fungsi pada "
        "titik uji lalu membandingkannya dengan bentuk yang digambar.",
        [
            "Pemilihan titik uji di antara akar-akar",
            "Perhitungan nilai fungsi pada titik uji",
            "Pemeriksaan tanda dan letak relatif kurva terhadap sumbu",
            "Pemakaian pertidaksamaan untuk memastikan tidak ada potong tambahan",
        ],
        "Nilai uji adalah nilai fungsi pada titik yang dipilih di antara dua akar berturut-turut "
        "untuk memeriksa tanda dan kedudukan kurva terhadap sumbu x. Titik uji t pada interval (c₁, "
        "c₂); tanda P(t) sebagai penentu letak kurva; daftar hasil dituliskan sebagai pasangan (t, "
        "P(t)).",
        "Pilih satu titik di setiap interval antarakar, hitung P(t), bandingkan tandanya dengan "
        "dugaan sketsa, lalu perbaiki sketsa bila ditemukan selisih tanda atau kedudukan.",
        "Contoh: Untuk P(x) = (x + 2)(x − 1)(x − 3) dipilih uji x = −3, 0, 2, dan 4 yang memberi P = "
        "−24, 6, −4, dan 18 sehingga kurva berada di bawah sumbu pada (−∞, −2) dan (1, 3). Latihan: "
        "uji sketsa P(x) = (x + 3)(x − 1)(x − 2) dengan nilai uji x = −4, 0, dan 1,5.",
        "Prosedur verifikasi pada dua polinomial lengkap dengan daftar nilai uji, disertai kesimpulan "
        "apakah sketsa diterima atau perlu diperbaiki. Nilai uji tidak menjamin ketepatan bentuk di "
        "antara titik-titik yang diperiksa; penentuan puncak dan lembah kurva memerlukan alat turunan "
        "yang dibahas di Buku 06 Bab 4.",
        "Bab 3 buku ini menetapkan pemilihan nilai uji pada interval partisi, dan penentuan titik "
        "puncak serta lembah yang melengkapi sketsa dikerjakan di Buku 06 Bab 4.",
        "Memilih titik uji tepat pada akar sehingga nilainya nol dan tidak memberi informasi; "
        "menggambar sketsa tanpa satu pun nilai uji; menganggap sketsa benar karena arah ujungnya "
        "sudah sesuai.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §9.1 akar kuadrat dan nilai mutlak.",
    ),
    s(
        "Kasus batas: menganggap jumlah akar real sama dengan derajat",
        "Pembaca dapat menolak anggapan bahwa polinomial berderajat n selalu memiliki n akar real "
        "serta menghitung kekurangan akar real lewat faktor kuadrat tak tereduksi.",
        [
            "Contoh polinomial derajat tiga dengan satu akar real",
            "Contoh polinomial derajat empat tanpa akar real",
            "Peran pasangan akar kompleks",
            "Cara memastikan banyaknya akar real dari faktorisasi",
        ],
        "Akar real adalah akar bernilai bilangan real yang menghasilkan titik potong dengan sumbu x. "
        "Kekurangan akar real diisi oleh pasangan akar kompleks konjugat yang tidak memotong sumbu. "
        "Derajat n sebagai jumlah seluruh akar dengan multiplisitas di ℂ; banyaknya faktor linear "
        "real sebagai jumlah akar real; satu faktor kuadrat tak tereduksi menyumbang dua akar "
        "kompleks.",
        "Faktorkan polinomial atas ℝ, hitung banyaknya faktor linear beserta multiplisitasnya sebagai "
        "akar real, lalu selisihnya terhadap derajat adalah banyaknya akar kompleks.",
        "Contoh: Polinomial x⁴ + 1 tidak memiliki akar real karena x⁴ ≥ 0 sehingga x⁴ + 1 ≥ 1, namun "
        "memiliki empat akar kompleks, sedangkan x³ + x = x(x² + 1) hanya berakar real tunggal yaitu "
        "0. Latihan: jelaskan mengapa x⁴ + 4 tidak mempunyai akar real walaupun berderajat 4.",
        "Dua penyangkal penuh disertai faktorisasi lengkap, ditutup prosedur penghitungan banyaknya "
        "akar real dari daftar faktor yang tersedia. Penghitungan ini menuntut faktorisasi yang "
        "tuntas; tanpa faktorisasi, aturan tanda Descartes pada Bab 5 hanya memberi batas atas "
        "banyaknya akar positif.",
        "Bab 6 buku ini menjelaskan asal faktor kuadrat tak tereduksi dan Bab 5 menyediakan batas "
        "banyaknya akar lewat aturan tanda Descartes, sedangkan jaminan satu akar real pada derajat "
        "ganjil dibuktikan di Buku 03 Bab 8.",
        "Menyebut x⁴ + 1 memiliki empat akar real; mengira polinomial berderajat ganjil dapat tidak "
        "memiliki akar real; menghitung faktor kuadrat tak tereduksi sebagai dua akar real.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §9.1 akar kuadrat dan nilai mutlak.",
    ),
)
