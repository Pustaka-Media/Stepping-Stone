# -*- coding: utf-8 -*-
"""bab06_c11.py — Bab 11 Buku 06: Ekstrem Fungsi Eksponensial, Logaritmik, dan Komposisi."""

from _umum import bab, s

BAB = bab(
    "Ekstrem Fungsi Eksponensial, Logaritmik, dan Komposisi",
    "Bab ini membaca bentuk kurva fungsi yang tumbuh atau mengecil sangat cepat, yaitu eksponensial, "
    "dan fungsi yang hanya hidup di sebelah kanan nol, yaitu logaritma. Keduanya tidak mempunyai "
    "asimtot tegak yang sama, dan titik ekstremnya sering terletak di satu nilai yang mudah "
    "dinyatakan, misalnya pada x = 1/e.",
    s(
        "Bentuk kurva fungsi eksponensial dan letak titik stasionernya",
        "Pembaca mampu menggambar bentuk dasar fungsi eksponensial dan menentukan titik stasioner "
        "fungsi yang memuat eksponensial dikali peubah.",
        [
            "Bentuk dasar e^x yang selalu naik dan e^{−x} yang selalu turun",
            "Titik stasioner fungsi x e^{−x} di x = 1",
            "Perilaku ujung yang tidak simetris, yaitu menuju nol di satu sisi",
        ],
        "Fungsi eksponensial adalah fungsi berbentuk a^x dengan a > 0, dan e^x adalah bentuk dengan "
        "a = e ≈ 2,71828. Turunannya sebanding dengan nilainya sendiri, sehingga titik stasionernya "
        "muncul hanya ketika fungsi itu dikalikan peubah.",
        "Pertama turunkan fungsi dengan aturan hasil kali, lalu selesaikan f′(x) = 0, kemudian tentukan "
        "jenisnya dengan tanda f″ atau tanda f′, misalnya f(x) = x e^{−x} memberi f′(x) = e^{−x}(1 − "
        "x) sehingga titik stasionernya x = 1.",
        "Contoh: f(x) = x e^{−x} mempunyai maksimum di x = 1 dengan nilai e^{−1} ≈ 0,368 dan menuju "
        "nol ketika x → ∞. Latihan: tentukan titik stasioner f(x) = x² e^{−x} beserta jenisnya.",
        "Pembahasan berbatas pada fungsi eksponensial berbasis tetap; fungsi dengan basis dan pangkat "
        "sama-sama peubah sudah dibahas pada Buku 04 Bab 11 dan tidak diulang, sedangkan perilaku ujung "
        "yang lebih rumit dibahas pada Bab 13.",
        "Subbab ini memakai turunan eksponensial Buku 04 Bab 6 dan menjadi bahan Subbab B serta C.",
        "Menurunkan e^{−x} sebagai e^{−x} tanpa faktor −1, sehingga titik stasionernya bergeser ke "
        "nilai yang salah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "ekstrem fungsi eksponensial.",
    ),
    s(
        "Bentuk kurva fungsi logaritma dan batas domainnya",
        "Pembaca mampu menggambar bentuk dasar fungsi logaritma beserta batas domainnya, lalu "
        "menentukan titik stasioner fungsi yang memuat logaritma dibagi peubah.",
        [
            "Domain logaritma yang hanya memuat bilangan positif beserta asimtot tegaknya",
            "Titik stasioner fungsi ln x / x di x = e",
            "Pertumbuhan logaritma yang sangat lambat dibandingkan pertumbuhan linear",
        ],
        "Fungsi logaritma ln x hanya terdefinisi untuk x > 0 dan mempunyai asimtot tegak di x = 0. "
        "Pertumbuhannya lebih lambat daripada pangkat apa pun yang positif, sehingga fungsi seperti "
        "ln x / x menuju nol di kejauhan.",
        "Pertama tetapkan domain, lalu turunkan dengan aturan hasil bagi, kemudian selesaikan "
        "f′(x) = 0 di dalam domain, misalnya f(x) = ln x / x memberi f′(x) = (1 − ln x)/x² sehingga "
        "titik stasionernya x = e.",
        "Contoh: f(x) = ln x / x mempunyai maksimum di x = e dengan nilai 1/e ≈ 0,368 dan menuju nol "
        "ketika x → ∞. Latihan: tentukan titik stasioner f(x) = x − ln x beserta jenisnya.",
        "Pembahasan berbatas pada logaritma natural; logaritma berbasis lain hanya berbeda konstanta "
        "pengali dan tidak dibahas terpisah, sedangkan perbandingan pertumbuhannya menjadi isi Bab 13.",
        "Subbab ini memakai turunan logaritma Buku 04 Bab 6 dan asimtot tegak Bab 8.",
        "Menurunkan ln x sebagai 1/x² atau mengabaikan batas domain, sehingga titik stasioner yang "
        "diperoleh berada di luar domain.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 bentuk kurva fungsi logaritma.",
    ),
    s(
        "Ekstrem fungsi komposisi yang memuat eksponensial dan logaritma",
        "Pembaca mampu menentukan titik ekstrem fungsi komposisi seperti e^{−x²} dan ln(x² + 1) dengan "
        "aturan rantai, lalu menyatakan letak ekstremnya.",
        [
            "Penurunan e^{−x²} yang memberi titik stasioner di x = 0",
            "Penurunan ln(x² + 1) yang memberi titik stasioner di x = 0 pula",
            "Pembedaan fungsi genap yang ekstremnya di titik nol dari fungsi yang ekstremnya di dua titik",
        ],
        "Fungsi komposisi adalah fungsi yang dibentuk dari dua fungsi atau lebih, misalnya e^{−x²} "
        "yang tersusun dari eksponensial dan kuadrat. Titik stasionernya ditetapkan dengan aturan "
        "rantai.",
        "Pertama kenali fungsi luar dan dalamnya, lalu turunkan dengan aturan rantai, kemudian "
        "selesaikan f′(x) = 0 di dalam domain, misalnya e^{−x²} memberi f′(x) = −2x e^{−x²} sehingga "
        "titik stasionernya x = 0.",
        "Contoh: f(x) = e^{−x²} mempunyai maksimum di x = 0 dengan nilai 1 dan menuju nol di kedua "
        "ujung; f(x) = ln(x² + 1) mempunyai minimum di x = 0 dengan nilai 0. Latihan: tentukan titik "
        "stasioner f(x) = e^{x² − 4x} beserta jenisnya.",
        "Pembahasan dibatasi pada komposisi dua lapis; komposisi tiga lapis atau lebih dikerjakan "
        "dengan pola yang sama dan sudah dilatih pada Buku 04 Bab 15, sedangkan analisis bentuk "
        "kurvanya diselesaikan pada Bab 12.",
        "Subbab ini memakai aturan rantai Buku 04 Bab 3 dan menjadi bahan Subbab D.",
        "Melewatkan turunan fungsi dalam, sehingga e^{−x²} dikira sebagai −e^{−x²} yang tidak pernah "
        "nol.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.5 penerapan aturan rantai "
        "pada fungsi transenden.",
    ),
    s(
        "Nilai maksimum dan minimum fungsi transenden pada selang tertutup",
        "Pembaca mampu mencari nilai terbesar dan terkecil fungsi transenden pada selang tertutup "
        "dengan membandingkan nilai di titik stasioner dan di titik ujung.",
        [
            "Penerapan prosedur selang tertutup pada fungsi transenden",
            "Pemeriksaan domain yang lebih sempit daripada selangnya, misalnya pada logaritma",
            "Contoh f(x) = x ln x pada [0,1; 2]",
        ],
        "Prosedur selang tertutup membandingkan nilai fungsi di titik stasioner dan di titik ujung. "
        "Pada fungsi transenden, selangnya harus berada seluruhnya di dalam domain fungsi itu.",
        "Pertama periksa apakah selang termuat dalam domain, lalu cari titik stasioner di dalam selang, "
        "kemudian hitung nilai fungsi di titik itu dan di kedua ujung, misalnya f(x) = x ln x pada "
        "[0,1; 2] memberi f′(x) = ln x + 1 sehingga titik stasionernya x = 1/e.",
        "Contoh: f(x) = x ln x pada [0,1; 2] mencapai minimum −1/e ≈ −0,368 di x = 1/e ≈ 0,368 dan "
        "maksimum 2 ln 2 ≈ 1,386 di x = 2. Latihan: tentukan nilai terbesar dan terkecil "
        "f(x) = e^{−x} sin x pada [0, π].",
        "Prosedur ini hanya membandingkan nilai pada calon yang diperoleh; pencarian nilai terbaik "
        "sebagai masalah optimasi sudah dibahas pada Buku 05 Bab 4, dan di sini penekanannya pada "
        "pemeriksaan domain.",
        "Subbab ini memakai prosedur selang tertutup Buku 05 Bab 4 pada keluarga fungsi transenden.",
        "Mengambil x = 0 sebagai titik ujung pada x ln x, padahal fungsinya tidak terdefinisi di sana "
        "sehingga nilainya harus dibaca sebagai limit.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.1 "
        "metode selang tertutup pada fungsi transenden.",
    ),
    s(
        "Kasus batas: fungsi transenden tanpa titik stasioner di dalam selang",
        "Pembaca mampu menunjukkan bahwa banyak fungsi transenden tidak mempunyai titik stasioner, "
        "lalu menyimpulkan bahwa nilai terbaiknya berada di titik ujung.",
        [
            "Contoh f(x) = e^x dan f(x) = ln x yang turunannya tidak pernah nol",
            "Kesimpulan bahwa nilai terbaik diambil dari titik ujung selang",
            "Pemeriksaan bahwa fungsi tetap monoton sehingga tidak ada puncak di tengah",
        ],
        "Tanpa titik stasioner berarti turunan fungsi tidak pernah bernilai nol di dalam domain. Pada "
        "keadaan itu bentuk kurvanya monoton, sehingga nilai terbesar dan terkecil hanya berada di "
        "titik ujung selang.",
        "Pertama periksa apakah f′ pernah nol di dalam selang, lalu bila tidak tentukan arah fungsi "
        "dari tanda f′, kemudian ambil nilai di titik ujung, misalnya e^x pada [0, 2] memberi minimum 1 "
        "di 0 dan maksimum e² ≈ 7,389 di 2.",
        "Contoh: f(x) = e^x pada [0, 2] mempunyai nilai terkecil 1 dan terbesar e² ≈ 7,389; f(x) = ln x "
        "pada [1, e] mempunyai nilai terkecil 0 dan terbesar 1. Latihan: tentukan nilai terbesar dan "
        "terkecil f(x) = 2^x pada [−1, 2].",
        "Pembahasan berhenti pada pemeriksaan keberadaan titik stasioner; perilaku ujung yang menuju "
        "tak hingga dibahas pada Bab 13, dan pemakaiannya pada optimasi sudah dibahas pada Buku 05.",
        "Subbab ini menutup Bab 11 dengan menegaskan bahwa titik ujung selalu calon, seperti pada "
        "Buku 05 Bab 4.",
        "Menyimpulkan tidak ada nilai terbesar hanya karena tidak ada titik stasioner, padahal pada "
        "selang tertutup nilai terbesar ada di titik ujung.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 kemonotonan fungsi transenden.",
    ),
)
