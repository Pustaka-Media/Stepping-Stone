# -*- coding: utf-8 -*-
"""bab13_c09.py — Bab 9 Buku 13: Luas Permukaan Benda Putar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Luas Permukaan Benda Putar",
    "Bab ini memutar kurva, bukan daerah, sehingga yang dijumlahkan adalah luas pita tipis. Pita itu mengikuti panjang "
    "busur, dan kelilingnya ditentukan jari-jari terhadap sumbu putar.",
    s(
        "Gagasan pita tipis dan peran panjang busur",
        "Pembaca mampu menjelaskan pembentukan pita tipis pada permukaan, lalu membedakannya dari cakram pada volume.",
        [
            "Pita dengan lebar ds, bukan dx",
            "Keliling pita 2πr",
            "Contoh y = x pada [0, 1] terhadap sumbu x",
        ],
        "Permukaan benda putar tersusun dari pita tipis yang lebarnya adalah unsur panjang busur. Keliling pita adalah "
        "2πr, dengan r jarak ke sumbu putar.",
        "Pertama tentukan jari-jari pitanya, lalu susun kelilingnya, kemudian kalikan dengan ds, misalnya y = x.",
        "Contoh: memutar y = x pada [0, 1] terhadap sumbu x memberi pita dengan jari-jari x dan lebar √2 dx. Latihan: "
        "tentukan jari-jari pita untuk y = x² terhadap sumbu x.",
        "Pembahasan tidak membahas permukaan tertutup yang dibentuk dua kurva; bentuk itu dijumlahkan dari dua bagian.",
        "Subbab ini memakai Bab 7 Subbab A dan menjadi gagasan pokok bab ini.",
        "Memakai dx sebagai lebar pita, sehingga permukaan miring terhitung lebih kecil dari seharusnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.2 luas permukaan.",
    ),
    s(
        "Rumus luas permukaan dan penerapannya",
        "Pembaca mampu menerapkan rumus luas permukaan, lalu menghitungnya untuk kurva sederhana.",
        [
            "S = 2π∫y√(1 + (y′)²) dx",
            "Peran jari-jari terhadap sumbu putar",
            "Contoh y = x pada [0, 1]",
        ],
        "Luas permukaan dihitung dari integral keliling pita dikali unsur panjang busur. Jari-jarinya diukur terhadap "
        "sumbu putar, bukan terhadap titik asal.",
        "Pertama susun jari-jarinya, lalu kalikan dengan unsur panjang busur, kemudian integralkan, misalnya y = x.",
        "Contoh: luas permukaan y = x pada [0, 1] terhadap sumbu x adalah π√2. Latihan: hitung luas permukaan y = 2x pada "
        "[0, 1].",
        "Pembahasan tidak membahas pemutaran terhadap garis mendatar lain; bentuk itu memerlukan penyesuaian jari-jari.",
        "Subbab ini memakai Subbab A dan menjadi rumus utama.",
        "Menghilangkan faktor 2π, sehingga hasilnya menjadi panjang busur dikali jari-jari saja.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 luas permukaan.",
    ),
    s(
        "Pemutaran terhadap sumbu y",
        "Pembaca mampu menyesuaikan rumus luas permukaan ketika pemutaran terhadap sumbu y, lalu menentukan jari-jari "
        "yang benar.",
        [
            "Jari-jari sebagai absis kurva",
            "Peubah integrasi yang menyesuaikan penyajian kurva",
            "Contoh x = y² pada [0, 1]",
        ],
        "Pemutaran terhadap sumbu y menjadikan absis sebagai jari-jari pita. Integralnya disusun terhadap peubah yang "
        "sesuai dengan penyajian kurvanya.",
        "Pertama tentukan jari-jarinya, lalu susun unsur panjangnya, kemudian integralkan, misalnya x = y².",
        "Contoh: memutar x = y² pada [0, 1] terhadap sumbu y memberi permukaan yang dihitung terhadap y. Latihan: susun "
        "jari-jari pita untuk x = √y terhadap sumbu y.",
        "Pembahasan tidak membahas kurva yang tidak dapat ditulis sebagai satu fungsi peubah; bentuk itu dipecah lebih "
        "dahulu.",
        "Subbab ini memakai Subbab B dan Bab 8 Subbab D.",
        "Memakai ordinat sebagai jari-jari padahal pemutarannya terhadap sumbu y.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.3 permukaan terhadap sumbu y.",
    ),
    s(
        "Permukaan yang dibentuk dua kurva",
        "Pembaca mampu menghitung luas permukaan yang dibentuk dua kurva berbeda, lalu menjumlahkan kedua bagiannya.",
        [
            "Dua bagian permukaan yang berbeda jari-jarinya",
            "Penjumlahan tanpa pengurangan",
            "Contoh daerah antara y = x dan y = x²",
        ],
        "Bila benda putar dibentuk dua kurva, permukaannya terdiri atas dua bagian dengan jari-jari berbeda. Kedua bagian "
        "dijumlahkan, bukan dikurangkan, karena keduanya permukaan luar.",
        "Pertama hitung bagian pertama, lalu hitung bagian kedua, kemudian jumlahkan, misalnya y = x dan y = x².",
        "Contoh: memutar daerah antara y = x dan y = x² terhadap sumbu x memberi dua permukaan yang dijumlahkan. Latihan: "
        "tentukan kedua jari-jari untuk daerah antara y = x² dan y = 4.",
        "Pembahasan tidak membahas bagian permukaan yang saling menutupi; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Bab 3 Subbab A.",
        "Mengurangkan kedua bagian permukaan, sehingga hasilnya bukan luas permukaan luar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 permukaan dua kurva.",
    ),
    s(
        "Pemeriksaan hasil melalui uji skala",
        "Pembaca mampu memeriksa hasil luas permukaan melalui uji skala, lalu menjelaskan mengapa hasilnya berubah "
        "sebanding kuadrat faktor skala.",
        [
            "Perubahan hasil bila kurva diperbesar",
            "Satuan luas dan satuan panjang",
            "Contoh y = x pada [0, 1] dan [0, 2]",
        ],
        "Bila seluruh ukuran diperbesar dengan faktor k, luas permukaan berubah sebanding k². Uji skala menangkap "
        "kekeliruan yang membuat hasilnya berubah secara linear.",
        "Pertama hitung hasil pada ukuran asli, lalu hitung pada ukuran yang diperbesar, kemudian bandingkan rasionya, "
        "misalnya y = x pada [0, 1] dan [0, 2].",
        "Contoh: memperbesar y = x dari [0, 1] ke [0, 2] menggandakan panjang dan jari-jari sehingga permukaannya menjadi "
        "empat kali. Latihan: periksa skala untuk y = 2x pada [0, 1].",
        "Pembahasan tidak membahas uji skala untuk bentuk yang tidak sebangun; bentuk itu tidak memenuhi syarat uji.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil.",
        "Menerima hasil yang berubah linear terhadap faktor skala, padahal luas seharusnya berubah kuadratik.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.2 uji skala permukaan.",
    ),
    s(
        "Kasus batas: kurva yang menyentuh sumbu putar",
        "Pembaca mampu menangani kurva yang menyentuh sumbu putar, lalu menjelaskan akibatnya pada bagian permukaan.",
        [
            "Jari-jari nol di satu titik",
            "Permukaan yang menutup di titik itu",
            "Contoh y = x³ di titik nol",
        ],
        "Kurva yang menyentuh sumbu putar memiliki jari-jari nol di titik itu. Permukaannya menutup di titik tersebut, dan "
        "rumusnya tetap berlaku tanpa penanganan khusus.",
        "Pertama periksa titik sentuhnya, lalu tetap pakai rumusnya, kemudian periksa bentuk permukaannya, misalnya "
        "y = x³.",
        "Contoh: y = x³ yang menyentuh sumbu di titik nol menghasilkan permukaan yang menutup di titik itu. Latihan: "
        "periksa titik sentuh untuk y = x⁴.",
        "Pembahasan tidak membahas permukaan yang hanya menyinggung sumbu di sepanjang selang; bentuk itu berarti "
        "jari-jarinya nol di seluruh selang.",
        "Subbab ini menutup Bab 9 dan menjadi jembatan ke Bab 10.",
        "Menganggap jari-jari nol membuat rumusnya tidak berlaku, sehingga bagian permukaannya dilewati.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 permukaan menyentuh sumbu.",
    ),
)
