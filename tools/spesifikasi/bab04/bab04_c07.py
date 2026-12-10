# -*- coding: utf-8 -*-
"""bab04_c07.py — Bab 7 Buku 04: Turunan Tingkat Tinggi dan Pola Turunan Berulang."""

from _umum import bab, s

BAB = bab(
    "Turunan Tingkat Tinggi dan Pola Turunan Berulang",
    "Bab ini menurunkan turunan kedua, ketiga, dan seterusnya, lalu memeriksa pola yang muncul pada keluarga fungsi "
    "tertentu. Pengenalan pola itu penting karena banyak alat pada buku lain, mulai dari uji kecekungan sampai "
    "hampiran bertingkat, bergantung pada turunan orde tinggi.",
    s(
        "Turunan kedua dan notasi turunan tingkat tinggi",
        "Pembaca mampu menuliskan turunan kedua dan ketiga sebuah fungsi dalam notasi yang konsisten, lalu "
        "menjelaskan arti setiap lambangnya.",
        [
            "Notasi f″, y″, dan d²y/dx² yang setara",
            "Turunan ketiga dan seterusnya beserta batas pemakaiannya",
            "Contoh f(x) = x⁴ yang memberi f″ = 12x² dan f‴ = 24x",
        ],
        "Turunan kedua adalah turunan dari turunan pertama, dan turunan ketiga adalah turunan dari turunan kedua. "
        "Notasinya dapat ditulis dengan aksen atau dengan lambang d.",
        "Pertama turunkan sekali, lalu turunkan hasilnya sekali lagi, kemudian tuliskan hasilnya dengan notasi yang "
        "dipilih, misalnya x⁴ memberi 4x³, 12x², dan 24x.",
        "Contoh: f(x) = x⁴ mempunyai f″(1) = 12 dan f‴(1) = 24, sedangkan f⁗ = 24 konstan. Latihan: tentukan "
        "turunan kedua dan ketiga f(x) = x⁵.",
        "Pembahasan hanya sampai orde ketiga secara rinci; turunan orde tinggi untuk keperluan deret dibahas pada "
        "Buku 08 dan Buku 32.",
        "Subbab ini memakai turunan Bab 2 dan menjadi dasar Subbab B sampai E.",
        "Menuliskan turunan kedua sebagai kuadrat turunan pertama, sehingga arti lambangnya berubah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.1 notasi turunan "
        "tingkat tinggi.",
    ),
    s(
        "Turunan berulang fungsi pangkat dan polinomial",
        "Pembaca mampu menurunkan polinomial berulang sampai turunannya habis, lalu menentukan orde tempat turunan "
        "itu menjadi nol.",
        [
            "Penurunan berulang yang menurunkan pangkat satu per satu",
            "Orde tempat turunan polinomial berderajat n menjadi nol",
            "Contoh x⁵ yang turunannya nol pada orde keenam",
        ],
        "Turunan berulang polinomial menurunkan pangkat pada setiap langkah, sehingga akhirnya turunannya menjadi "
        "nol. Orde tempat hal itu terjadi sama dengan derajat polinomial ditambah satu.",
        "Pertama turunkan berulang sambil mencatat pangkatnya, lalu periksa orde ketika pangkatnya habis, kemudian "
        "simpulkan hasilnya, misalnya x⁵ menjadi nol pada turunan keenam.",
        "Contoh: f(x) = x⁵ mempunyai turunan kelima 120 dan turunan keenam 0, sedangkan f(x) = x² menjadi nol pada "
        "turunan ketiga. Latihan: tentukan orde tempat turunan x⁷ menjadi nol.",
        "Pembahasan tidak membahas polinomial yang diturunkan sebagian; yang dibahas hanya pola sampai turunannya "
        "habis.",
        "Subbab ini memakai subbab A dan menjadi bahan pola siklus pada subbab C.",
        "Menyimpulkan turunan polinomial tidak pernah nol karena pangkatnya besar, padahal setiap polinomial "
        "akhirnya habis.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.1 turunan berulang polinomial.",
    ),
    s(
        "Pola siklus turunan sinus, cosinus, dan fungsi eksponensial",
        "Pembaca mampu menjelaskan pola siklus empat langkah pada sinus dan cosinus, lalu memakainya untuk menuliskan "
        "turunan orde tinggi tanpa menurunkan berulang.",
        [
            "Siklus empat langkah sin → cos → −sin → −cos → sin",
            "Turunan orde tinggi e^x yang selalu sama",
            "Contoh turunan keempat sin x yang kembali menjadi sin x",
        ],
        "Pola siklus adalah keteraturan yang berulang setiap beberapa langkah penurunan. Pada sinus dan cosinus "
        "siklusnya empat langkah, sedangkan pada e^x tidak ada perubahan sama sekali.",
        "Pertama turunkan beberapa kali untuk melihat siklusnya, lalu tentukan panjang siklusnya, kemudian pakai sisa "
        "pembagian orde untuk menentukan hasilnya, misalnya turunan keempat sin x kembali sin x.",
        "Contoh: turunan ke-2025 sin x sama dengan turunannya pada orde 1, yaitu cos x, karena 2025 dibagi 4 bersisa 1. "
        "Latihan: tentukan turunan ke-100 cos x.",
        "Pembahasan tidak membahas pola pada fungsi hasil kali; pola semacam itu memerlukan aturan hasil kali "
        "berulang dan tidak dituntut pada tingkat ini.",
        "Subbab ini memakai subbab A dan menjadi bahan Bab 17.",
        "Menyimpulkan turunan orde genap sinus selalu sinus, padahal siklusnya empat langkah sehingga orde dua "
        "memberi hasil negatif.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 pola turunan berulang.",
    ),
    s(
        "Turunan tingkat tinggi dari hasil kali sederhana",
        "Pembaca mampu menurunkan hasil kali sederhana dua kali atau tiga kali dengan aturan hasil kali berulang, "
        "lalu memeriksa jumlah sukunya.",
        [
            "Aturan hasil kali yang dipakai berulang pada setiap penurunan",
            "Pertambahan jumlah suku pada setiap orde",
            "Contoh y = x² e^x yang memberi y″ = (x² + 4x + 2)e^x",
        ],
        "Turunan tingkat tinggi hasil kali diperoleh dengan menerapkan aturan hasil kali berulang. Jumlah sukunya "
        "bertambah pada setiap orde, sehingga hasilnya cepat memanjang.",
        "Pertama turunkan sekali dengan aturan hasil kali, lalu turunkan hasilnya dengan aturan yang sama, kemudian "
        "sederhanakan dengan mengeluarkan faktor bersama, misalnya x² e^x memberi (x² + 4x + 2)e^x pada orde dua.",
        "Contoh: y = x e^x mempunyai y′ = (x + 1)e^x dan y″ = (x + 2)e^x, sehingga turunan ke-n berbentuk (x + n)e^x. "
        "Latihan: tentukan y″ untuk y = x² ln x.",
        "Pembahasan tidak membahas rumus umum turunan ke-n hasil kali; rumus itu memerlukan penjumlahan bersuku "
        "banyak dan tidak termasuk cakupan buku ini.",
        "Subbab ini memakai aturan hasil kali Bab 3 dan menjadi bahan subbab E.",
        "Menurunkan hasil kali dua kali dengan aturan hasil kali hanya sekali, sehingga satu suku hilang pada orde "
        "kedua.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.2 aturan hasil kali "
        "berulang.",
    ),
    s(
        "Kasus batas: fungsi yang turunan tingkat tertentu berhenti ada",
        "Pembaca mampu menunjukkan fungsi yang turunan keduanya tidak ada di satu titik, lalu menjelaskan akibatnya "
        "pada pemakaian turunan orde tinggi.",
        [
            "Contoh f(x) = x^{4/3} yang turunan keduanya tidak terdefinisi di nol",
            "Perbedaan turunan pertama yang ada tetapi tidak terturunkan lagi",
            "Contoh fungsi yang turunan pertamanya tidak kontinu",
        ],
        "Turunan yang berhenti ada adalah keadaan ketika turunan pertama ada tetapi turunan berikutnya tidak. "
        "Akibatnya alat yang menuntut turunan kedua, seperti uji kecekungan, tidak dapat dipakai di titik itu.",
        "Pertama turunkan sekali dan periksa hasilnya, lalu turunkan lagi dan periksa titik yang bermasalah, "
        "kemudian catat batas pemakaiannya, misalnya x^{4/3} memberi turunan kedua yang tidak terdefinisi di 0.",
        "Contoh: f(x) = x^{4/3} mempunyai f′(0) = 0 tetapi f″ tidak terdefinisi di 0, sehingga uji turunan kedua "
        "gagal di titik itu. Latihan: periksa turunan kedua f(x) = x^{5/3} di titik asal.",
        "Pembahasan berhenti pada penunjukan keadaan itu; penggolongan tuntas titik tak terturunkan dibahas pada Bab "
        "11.",
        "Subbab ini menutup Bab 7 dan menyiapkan Bab 11.",
        "Memakai uji turunan kedua di titik yang turunannya tidak ada, sehingga kesimpulannya tidak sah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 turunan orde tinggi yang berhenti ada.",
    ),
)
