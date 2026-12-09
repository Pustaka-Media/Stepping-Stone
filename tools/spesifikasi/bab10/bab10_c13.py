# -*- coding: utf-8 -*-
"""bab10_c13.py — Bab 13 Buku 10: Membaca Integral dari Grafik Laju dan Grafik Turunan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Membaca Integral dari Grafik Laju dan Grafik Turunan",
    "Bab ini melatih pembacaan integral dari gambar, bukan dari rumus. Kemampuan ini dipakai ketika data datang "
    "sebagai grafik, dan ketika hasil hitung perlu diperiksa kewajarannya.",
    s(
        "Luas bertanda pada grafik laju",
        "Pembaca mampu membaca perubahan bersih dari grafik laju dengan menghitung luas bertanda bagian di atas dan di "
        "bawah sumbu.",
        [
            "Bagian di atas sumbu menambah, di bawah sumbu mengurangi",
            "Perubahan bersih sebagai selisih luas",
            "Contoh grafik laju berbentuk segitiga",
        ],
        "Grafik laju menampilkan laju sebagai tinggi terhadap waktu. Integralnya adalah luas bertanda, sehingga bagian "
        "di bawah sumbu mengurangi hasil.",
        "Pertama tandai bagian positif dan negatif, lalu hitung luasnya dengan rumus geometri, kemudian kurangkan, "
        "misalnya laju berbentuk dua segitiga.",
        "Contoh: laju 2 satuan selama 3 detik lalu −1 satuan selama 2 detik memberi perubahan bersih 4. Latihan: "
        "hitung perubahan bersih laju 3 lalu −2 dengan lebar sama.",
        "Pembahasan tidak membahas laju yang garisnya melengkung; bentuk itu memerlukan penaksiran pada Bab 15.",
        "Subbab ini memakai Bab 9 Subbab B dan menjadi pola pembacaan grafik.",
        "Menjumlahkan semua luas sebagai positif, sehingga bagian negatif tidak mengurangi hasil.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 luas bertanda pada "
        "grafik laju.",
    ),
    s(
        "Grafik turunan dan perubahan fungsi asal",
        "Pembaca mampu menyimpulkan perubahan fungsi asal dari grafik turunannya, lalu menyatakan arah dan besarnya "
        "perubahan.",
        [
            "Tanda grafik turunan sebagai arah perubahan fungsi",
            "Luas di bawah grafik turunan sebagai besar perubahan",
            "Contoh turunan positif lalu negatif",
        ],
        "Grafik turunan memberi dua informasi sekaligus: tandanya menentukan arah perubahan fungsi, dan luas di "
        "bawahnya menentukan besarnya. Keduanya dibaca bersama.",
        "Pertama baca tandanya, lalu hitung luas bagian positif dan negatif, kemudian simpulkan perubahan bersih, "
        "misalnya turunan positif lalu negatif.",
        "Contoh: turunan bernilai 2 selama 3 satuan lalu −2 selama 1 satuan memberi perubahan bersih 4. Latihan: "
        "tentukan perubahan bersih dari turunan −1 lalu 3 dengan lebar sama.",
        "Pembahasan tidak membahas pemulihan bentuk fungsi asal dari grafik turunannya; hal itu memerlukan nilai awal.",
        "Subbab ini memakai Bab 9 Subbab A dan tafsiran turunan Buku 04 Bab 8.",
        "Membaca tinggi grafik turunan sebagai nilai fungsi asal, padahal yang diberikan adalah laju perubahannya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.3 grafik turunan.",
    ),
    s(
        "Menaksir integral dari grafik dengan potongan",
        "Pembaca mampu menaksir integral dari grafik tanpa rumus fungsi, lalu menyebutkan ketelitian taksirannya.",
        [
            "Penaksiran melalui potongan persegi panjang",
            "Pemilihan ketinggian wakil setiap potongan",
            "Contoh grafik dengan lima potongan",
        ],
        "Grafik tanpa rumus tetap dapat diintegrasikan melalui penaksiran. Ketinggian setiap potongan diambil dari "
        "gambar, dan ketelitian taksiran bergantung pada banyak serta lebar potongan.",
        "Pertama bagi sumbu mendatar menjadi potongan, lalu baca ketinggian wakilnya, kemudian jumlahkan hasil kalinya, "
        "misalnya lima potongan selebar 0,2.",
        "Contoh: grafik dengan ketinggian 1, 2, 3, 2, 1 pada lima potongan selebar 0,2 memberi taksiran 1,8. Latihan: "
        "taksir integral grafik yang ketinggiannya 2, 4, 2 pada tiga potongan.",
        "Pembahasan tidak membahas pengukuran galat gambar; batas galat numerik dibahas pada Bab 16.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi bekal Bab 15.",
        "Mengambil ketinggian dari ujung potongan secara tidak konsisten, sehingga taksiran bawah dan atas bercampur.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.2 penaksiran dari grafik.",
    ),
    s(
        "Grafik yang memuat nilai negatif dan pemeriksaan hasil",
        "Pembaca mampu memeriksa hasil hitung terhadap grafik, lalu menunjukkan ketidaksesuaian yang menandakan "
        "kekeliruan.",
        [
            "Perbandingan tanda hasil dengan tanda grafik",
            "Perbandingan besar hasil dengan luas perkiraan",
            "Contoh hasil yang bertanda salah",
        ],
        "Grafik memberi patokan murah untuk memeriksa hasil. Hasil yang bertanda berlawanan dengan daerah dominan "
        "grafik pasti salah, demikian pula hasil yang besarnya jauh melebihi luas gambar.",
        "Pertama periksa daerah dominan grafik, lalu bandingkan tanda hasil, kemudian bandingkan besarnya, misalnya "
        "grafik yang sebagian besar di atas sumbu.",
        "Contoh: hasil negatif untuk grafik yang seluruhnya di atas sumbu pasti salah. Latihan: periksa hasil 5 untuk "
        "grafik yang luasnya sekitar 2.",
        "Pembahasan tidak membahas pemeriksaan kuantitatif yang ketat; apitan pada Bab 5 memberi cara yang lebih "
        "tajam.",
        "Subbab ini memakai Subbab A dan B serta menjadi pemeriksaan cepat.",
        "Melewatkan pemeriksaan tanda sehingga hasil yang mustahil tetap dilaporkan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.2 membaca integral dari grafik.",
    ),
    s(
        "Kasus batas: grafik yang tidak dapat dibaca dengan tepat",
        "Pembaca mampu menilai kapan sebuah grafik terlalu kasar untuk dipakai, lalu memilih cara lain yang lebih "
        "dapat dipercaya.",
        [
            "Ciri grafik yang tidak memadai: skala kasar atau osilasi cepat",
            "Pilihan: data tabel atau perhitungan langsung",
            "Contoh grafik berosilasi cepat",
        ],
        "Grafik dengan skala kasar atau osilasi cepat tidak memberi taksiran yang dapat dipercaya. Pada keadaan itu, "
        "data tabel atau perhitungan langsung lebih baik dipakai.",
        "Pertama periksa skala dan kerapatan osilasi, lalu nilai kelayakan pembacaan, kemudian pilih cara lain bila "
        "perlu, misalnya grafik dengan banyak puncak sempit.",
        "Contoh: grafik berosilasi sepuluh kali pada satu satuan tidak dapat ditaksir dengan lima potongan. Latihan: "
        "tentukan banyak potongan minimum untuk grafik berosilasi empat kali.",
        "Pembahasan tidak membahas pembacaan grafik melalui perangkat lunak; hal itu menjadi bahan Bab 15.",
        "Subbab ini menutup Bab 13 dan menjadi peringatan bagi studi kasus.",
        "Memaksakan taksiran dari grafik kasar lalu melaporkannya seolah teliti, sehingga kesimpulannya menyesatkan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.1 keterbatasan bacaan "
        "grafik.",
    ),
)
