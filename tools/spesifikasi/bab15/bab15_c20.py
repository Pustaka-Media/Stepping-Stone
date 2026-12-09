# -*- coding: utf-8 -*-
"""bab15_c20.py — Bab 20 Buku 15: Latihan Konstruksi Permukaan dan Persamaan."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 soal konstruksi."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 menyusun contoh tandingan."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 menyusun persamaan "
S_03 += "permukaan."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 menyusun bidang dari syarat."
S_05 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 penalaran balik dari jawaban."
S_06 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 soal terbuka."

BAB = bab(
    "Latihan Konstruksi Permukaan dan Persamaan",
    "Bab ini membalik arah pengerjaan: pembaca diberi jawaban atau ciri, lalu menyusun soal, persamaan, atau contoh "
    "yang memenuhinya. Penalaran balik menguji pemahaman yang tidak terlihat pada soal hitung biasa.",
    "Tanpa soal konstruksi yang memerlukan optimasi atau pembuktian formal; keduanya menjadi bahan Buku 18 dan "
    "Buku 22.",
    s(
        "Menyusun persamaan dari jawaban yang diberikan",
        "Pembaca mampu menyusun persamaan permukaan yang memiliki jari-jari, pusat, atau luas tertentu, lalu "
        "memeriksanya.",
        [
            "Penyusunan dari ciri pusat dan jari-jari",
            "Penyusunan dari ciri luas penampang",
            "Contoh bola berpusat (2, −1, 0) berjari-jari 3",
        ],
        "Menyusun persamaan dari jawaban berarti menuliskan bentuk baku yang cirinya sesuai dengan yang diminta. "
        "Pemeriksaannya dilakukan dengan membaca kembali ciri dari persamaan yang disusun.",
        "Pertama tulis bentuk bakunya, lalu masukkan ciri yang diberikan, kemudian baca kembali cirinya sebagai "
        "pemeriksaan, misalnya pusat (2, −1, 0) dan jari-jari 3 memberi (x − 2)² + (y + 1)² + z² = 9.",
        "Contoh: bola berpusat (2, −1, 0) berjari-jari 3 adalah (x − 2)² + (y + 1)² + z² = 9. Latihan: susun bola "
        "berpusat (−1, 3, 2) berjari-jari 4.",
        "Pembahasan tidak membahas penyusunan persamaan dengan syarat berlebih; syarat yang diberikan selalu cukup.",
        "Subbab ini memakai bola Bab 2 dan klasifikasi Bab 10.",
        "Menuliskan jari-jari sebagai konstanta ruas kanan tanpa mengkuadratkannya.",
        S_01,
    ),
    s(
        "Menyusun contoh tandingan",
        "Pembaca mampu menyusun contoh tandingan terhadap pernyataan yang keliru, lalu menjelaskan mengapa contoh itu "
        "membantahnya.",
        [
            "Ciri pernyataan yang memerlukan contoh tandingan",
            "Penyusunan satu contoh yang cukup",
            "Contoh pernyataan semua permukaan kuadrat adalah bola",
        ],
        "Contoh tandingan adalah satu contoh yang memenuhi syarat pernyataan tetapi tidak memenuhi kesimpulannya. Satu "
        "contoh sudah cukup membantah pernyataan yang berbunyi semua.",
        "Pertama baca syarat pernyataannya, lalu susun satu contoh yang memenuhi syarat itu, kemudian tunjukkan "
        "kesimpulannya tidak berlaku, misalnya z = x² + y² bukan bola.",
        "Contoh: pernyataan semua permukaan dengan tiga suku kuadrat adalah bola dibantah oleh z = x² + y² yang bukan "
        "bola. Latihan: susun contoh tandingan untuk pernyataan semua silinder berjari-jari tetap.",
        "Pembahasan tidak membahas pembuktian umum; bab ini dibatasi pada bantahan dengan satu contoh.",
        "Subbab ini memakai klasifikasi Bab 10 dan silinder Bab 7.",
        "Menyusun contoh yang tidak memenuhi syarat pernyataan, sehingga bukan contoh tandingan.",
        S_02,
    ),
    s(
        "Menyusun soal dari gambar penampang",
        "Pembaca mampu menyusun soal permukaan dari gambar penampang yang diberikan, lalu memeriksa kesesuaiannya.",
        [
            "Pembacaan ciri dari gambar penampang",
            "Penyusunan persamaan yang menghasilkan penampang itu",
            "Contoh penampang lingkaran berjari-jari bertambah",
        ],
        "Gambar penampang memberi ciri yang dapat diterjemahkan menjadi persamaan. Persamaan yang disusun harus "
        "menghasilkan penampang yang sama pada arah yang digambarkan.",
        "Pertama baca ciri penampangnya, lalu pilih jenis permukaan yang sesuai, kemudian susun persamaannya, misalnya "
        "lingkaran yang membesar sebanding ketinggian memberi kerucut.",
        "Contoh: penampang mendatar berupa lingkaran berjari-jari 2 pada z = 2 dan 4 pada z = 4 memberi kerucut "
        "z² = x² + y². Latihan: susun permukaan yang penampang mendatarnya berjari-jari √z.",
        "Pembahasan tidak membahas penampang yang berubah bentuk dari lingkaran menjadi elips; bentuk itu menandakan "
        "kerucut elips.",
        "Subbab ini memakai kerucut Bab 8 dan penampang Bab 6.",
        "Memilih permukaan yang penampangnya sesuai pada satu ketinggian saja tanpa memeriksa ketinggian lain.",
        S_03,
    ),
    s(
        "Menyusun bidang dari syarat jarak",
        "Pembaca mampu menyusun persamaan bidang dari syarat jarak ke sebuah titik, lalu memeriksanya dengan rumus "
        "jarak.",
        [
            "Syarat jarak sebagai penentu konstanta bidang",
            "Penyetaraan koefisien agar jaraknya sesuai",
            "Contoh bidang sejajar z = 0 berjarak 3 dari titik asal",
        ],
        "Bidang dapat disusun dari syarat jaraknya ke sebuah titik. Koefisien dipilih lebih dahulu, lalu konstanta ruas "
        "kanan disesuaikan agar jaraknya sesuai.",
        "Pertama pilih koefisien yang diinginkan, lalu hitung konstanta dari syarat jarak, kemudian periksa dengan rumus "
        "jarak, misalnya bidang mendatar berjarak 3 dari titik asal adalah z = 3 atau z = −3.",
        "Contoh: bidang mendatar yang berjarak 3 dari titik asal adalah z = 3 dan z = −3, keduanya memenuhi rumus jarak. "
        "Latihan: susun bidang tegak berjarak 2 dari titik asal.",
        "Pembahasan tidak membahas seluruh bidang yang berjarak sama dari satu titik; jumlahnya tak hingga dan hanya "
        "beberapa contoh yang disusun.",
        "Subbab ini memakai jarak titik ke bidang Bab 14.",
        "Menyusun satu bidang saja padahal syarat jarak umumnya memberi dua bidang yang berlawanan sisi.",
        S_04,
    ),
    s(
        "Penalaran balik dari jawaban akhir",
        "Pembaca mampu menelusuri soal dari jawaban akhir, lalu menyusun langkah yang menghasilkan jawaban itu.",
        [
            "Jawaban akhir sebagai titik tolak",
            "Penyusunan langkah mundur menuju soal",
            "Contoh jarak 5 yang dihasilkan dua titik berjarak 5",
        ],
        "Penalaran balik bertolak dari jawaban akhir dan menyusun langkah mundur menuju soal. Cara ini menguji apakah "
        "setiap langkah benar-benar diperlukan untuk mencapai jawaban itu.",
        "Pertama tetapkan jawaban akhirnya, lalu susun satu langkah yang menghasilkannya, kemudian susun soal yang "
        "melibatkan langkah itu, misalnya jarak 5 dihasilkan titik (0, 0, 0) dan (3, 4, 0).",
        "Contoh: jawaban jarak 5 dapat dihasilkan soal jarak (0, 0, 0) ke (3, 4, 0) atau (1, 2, 3) ke (4, 6, 3). "
        "Latihan: susun dua soal berbeda yang jawabannya jari-jari 4.",
        "Pembahasan tidak membahas soal dengan jawaban tunggal yang unik; beberapa soal sah memiliki jawaban sama.",
        "Subbab ini memakai Bab 3 dan Bab 15.",
        "Menyusun soal yang jawabannya kebetulan sama tanpa memeriksa langkah yang menghasilkannya.",
        S_05,
    ),
    s(
        "Kasus batas: soal tanpa penyelesaian dan soal berlebih syarat",
        "Pembaca mampu menyusun soal yang tidak berpenyelesaian atau berlebih syarat, lalu menjelaskan akibatnya bagi "
        "pembaca soal.",
        [
            "Soal tanpa penyelesaian karena syarat bertentangan",
            "Soal berlebih syarat yang dapat diperiksa konsistensinya",
            "Contoh bola berjari-jari 2 melalui titik berjarak 5 dari pusat",
        ],
        "Soal tanpa penyelesaian muncul bila syaratnya bertentangan, sedangkan soal berlebih syarat memiliki lebih banyak "
        "syarat daripada yang diperlukan. Kedua jenis soal itu sah, tetapi harus dikenali agar tidak dipaksakan.",
        "Pertama periksa apakah syaratnya dapat dipenuhi bersama, lalu periksa apakah ada syarat berlebih, kemudian "
        "simpulkan, misalnya titik berjarak 5 tidak dapat terletak pada bola berjari-jari 2.",
        "Contoh: bola berjari-jari 2 tidak dapat melalui titik yang berjarak 5 dari pusatnya, sehingga soalnya tidak "
        "berpenyelesaian. Latihan: susun soal bidang yang berlebih syarat dan periksa konsistensinya.",
        "Pembahasan tidak membahas soal dengan syarat yang saling bergantung secara rumit; pemeriksaan konsistensi "
        "dibatasi pada dua syarat.",
        "Subbab ini memakai Bab 11 dan menutup rangkaian latihan konstruksi.",
        "Memaksakan jawaban pada soal yang syaratnya bertentangan, sehingga muncul jari-jari imaginer.",
        S_06,
    ),
)
