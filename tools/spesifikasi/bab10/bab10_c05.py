# -*- coding: utf-8 -*-
"""bab10_c05.py — Bab 5 Buku 10: Penaksiran Nilai Integral dan Sifat Perbandingan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Penaksiran Nilai Integral dan Sifat Perbandingan",
    "Bab ini melatih penaksiran integral tanpa menghitungnya. Kemampuan ini dipakai untuk memeriksa hasil, "
    "membandingkan dua pilihan, dan menilai kewajaran jawaban.",
    s(
        "Batas bawah dan atas dari batas integran",
        "Pembaca mampu menentukan batas nilai integral dari nilai terkecil dan terbesar integran pada selang, lalu "
        "memeriksa hasil hitungnya.",
        [
            "Rumus apitan: m(b − a) ≤ ∫ ≤ M(b − a)",
            "Penentuan m dan M pada selang tertutup",
            "Contoh apitan ∫₀² x² dx",
        ],
        "Nilai integral terletak di antara hasil kali nilai terkecil integran dengan panjang selang dan hasil kali "
        "nilai terbesarnya. Apitan ini murah dan cukup untuk memeriksa kewajaran hasil.",
        "Pertama tentukan nilai terkecil dan terbesar integran, lalu kalikan dengan panjang selang, kemudian apit "
        "nilai integralnya, misalnya x² pada [0, 2].",
        "Contoh: pada [0, 2] berlaku 0 ≤ x² ≤ 4 sehingga 0 ≤ ∫₀² x² dx ≤ 8, sedangkan nilai tepatnya 8/3. Latihan: "
        "apit ∫₀¹ (x + 1)² dx.",
        "Pembahasan tidak membahas apitan yang lebih tajam; batas galat numerik dibahas pada Bab 15 dan Bab 16.",
        "Subbab ini memakai Bab 4 Subbab C dan menjadi pemeriksaan pertama bab ini.",
        "Memakai nilai integran di salah satu ujung saja sebagai batas, padahal nilai terbesar mungkin di tengah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 sifat penaksiran.",
    ),
    s(
        "Memakai fungsi pembanding yang lebih sederhana",
        "Pembaca mampu mengganti integran dengan fungsi pembanding yang lebih sederhana, lalu memindahkan hasil "
        "perbandingan ke integral aslinya.",
        [
            "Perbandingan dengan fungsi yang integralnya diketahui",
            "Arah pertidaksamaan yang harus dijaga",
            "Contoh ∫₀¹ x³ dx dibandingkan dengan ∫₀¹ x² dx",
        ],
        "Fungsi pembanding yang lebih sederhana memberi nilai integral yang mudah dihitung. Perbandingan nilai "
        "integralnya diwarisi dari perbandingan integrannya.",
        "Pertama pilih fungsi pembanding, lalu pastikan arah pertidaksamaannya, kemudian pindahkan ke integral, "
        "misalnya x³ ≤ x² pada [0, 1].",
        "Contoh: karena x³ ≤ x² pada [0, 1], maka ∫₀¹ x³ dx ≤ ∫₀¹ x² dx = 1/3. Latihan: bandingkan ∫₀¹ √x dx dengan "
        "∫₀¹ 1 dx.",
        "Pembahasan tidak membahas perbandingan yang berbalik di tengah selang; fungsi semacam itu dipecah lebih "
        "dahulu.",
        "Subbab ini memakai Subbab A dan Bab 4 Subbab C.",
        "Membalik pertidaksamaan pada sebagian selang, sehingga kesimpulan perbandingannya tidak sah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.2 fungsi pembanding.",
    ),
    s(
        "Menaksir integral dari data terbatas",
        "Pembaca mampu menaksir integral ketika integran hanya diketahui di beberapa titik, lalu menyebutkan batas "
        "ketelitiannya.",
        [
            "Penaksiran dari beberapa nilai fungsi",
            "Kombinasi jumlah kiri, kanan, dan tengah",
            "Contoh penaksiran dari tabel lima titik",
        ],
        "Data terbatas hanya memberi informasi pada titik-titik tertentu. Penaksiran memakai data itu tetap berguna, "
        "asalkan ketelitiannya dinyatakan jujur.",
        "Pertama hitung jumlah kiri dan kanan dari data, lalu hitung jumlah tengahnya bila memungkinkan, kemudian "
        "apit hasilnya, misalnya tabel dengan lima titik.",
        "Contoh: dari data pada x = 0; 0,25; 0,5; 0,75; 1 jumlah kiri dan kanan mengapit nilai integralnya. Latihan: "
        "taksir integral dari tabel enam titik.",
        "Pembahasan tidak membahas penaksiran melalui pencocokan kurva; metode itu menjadi bahan Bab 16.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi latihan membaca data.",
        "Melaporkan satu angka taksiran tanpa menyebut rentang ketelitiannya, sehingga pembaca mengira hasilnya tepat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.2 penaksiran dari data.",
    ),
    s(
        "Penaksiran melalui simetri dan periode",
        "Pembaca mampu memakai simetri atau periode integran untuk mempersingkat penaksiran, lalu menjelaskan "
        "syaratnya.",
        [
            "Integran ganjil pada selang simetris bernilai nol",
            "Integran genap memberi dua kali integral separuh selang",
            "Contoh sin x pada [−π, π]",
        ],
        "Simetri mengubah nilai integral tanpa perlu menghitung antiturunannya. Syaratnya adalah selang yang simetris "
        "terhadap nol dan paritas fungsi yang sesuai.",
        "Pertama periksa paritas integran, lalu periksa keseimbangan selangnya, kemudian pakai sifat simetrinya, "
        "misalnya sin x pada [−π, π].",
        "Contoh: ∫₋π^π sin x dx = 0 dan ∫₋₁¹ x² dx = 2∫₀¹ x² dx = 2/3. Latihan: hitung ∫₋₂² x³ dx tanpa antiturunan.",
        "Pembahasan tidak membahas simetri terhadap titik selain nol; bentuk itu memerlukan penggeseran lebih dahulu.",
        "Subbab ini memakai Bab 4 Subbab B dan menjadi bekal Bab 11.",
        "Memakai sifat ganjil pada selang yang tidak simetris, sehingga hasil nolnya tidak sah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.2 simetri pada integral tentu.",
    ),
    s(
        "Kasus batas: penaksiran yang terlalu longgar",
        "Pembaca mampu menilai kapan sebuah penaksiran tidak berguna, lalu memilih cara penaksiran yang lebih tajam.",
        [
            "Apitan lebar yang tidak menyimpulkan apa pun",
            "Pemecahan selang untuk mempertajam apitan",
            "Contoh apitan pada fungsi yang berubah cepat",
        ],
        "Apitan yang terlalu lebar tidak memberi informasi yang berguna. Memecah selang menjadi beberapa bagian "
        "membuat apitan lebih tajam karena nilai terkecil dan terbesar dihitung per bagian.",
        "Pertama hitung apitan pada selang utuh, lalu pecah selang, kemudian jumlahkan apitan per bagian, misalnya "
        "fungsi yang naik cepat di dekat ujung.",
        "Contoh: apitan pada selang utuh memberi rentang lebar, sedangkan pemecahan menjadi empat bagian menyempitkan "
        "rentangnya. Latihan: pecah selang [0, 2] menjadi dua bagian untuk mempertajam apitan.",
        "Pembahasan tidak membahas pemilihan titik pemecah terbaik; pilihan itu bergantung pada bentuk fungsinya.",
        "Subbab ini menutup Bab 5 dan menjadi alasan keberadaan integrasi numerik Bab 15.",
        "Menerima apitan yang rentangnya lebih lebar daripada hasil hitungnya, sehingga tidak ada yang diperiksa.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 apitan yang "
        "dipertajam.",
    ),
)
