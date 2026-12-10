# -*- coding: utf-8 -*-
"""bab15_c07.py — Bab 7 Buku 15: Silinder: Persamaan yang Melibatkan Satu Peubah Bebas."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Silinder: Persamaan yang Melibatkan Satu Peubah Bebas",
    "Bab ini membaca permukaan yang persamaannya tidak memuat salah satu peubah. Peubah yang hilang menandakan arah "
    "panjang permukaan, sehingga bentuknya dapat digambar dari satu kurva bidang yang digeser.",
    "Tanpa pembahasan permukaan putar yang dibangun dengan integral; luas permukaan putar menjadi bahan Buku 14.",
    s(
        "Ciri persamaan silinder: satu peubah tidak muncul",
        "Pembaca mampu mengenali persamaan silinder dari peubah yang tidak muncul, lalu menyebutkan arah panjang "
        "permukaannya.",
        [
            "Peubah yang hilang sebagai arah geser",
            "Kurva bidang sebagai acuan bentuk",
            "Contoh x² + z² = 9 tanpa peubah y",
        ],
        "Persamaan yang tidak memuat salah satu peubah menyatakan permukaan silinder. Peubah yang hilang menandakan "
        "arah geser, sedangkan persamaan dua peubah yang tersisa menentukan bentuk kurvanya.",
        "Pertama periksa peubah yang tidak muncul, lalu gambar kurvanya pada bidang dua peubah yang tersisa, kemudian "
        "geser kurva itu sepanjang sumbu yang hilang, misalnya x² + z² = 9 digeser sepanjang sumbu y.",
        "Contoh: x² + z² = 9 adalah silinder lingkaran berjari-jari 3 yang panjangnya searah sumbu y, sedangkan "
        "y = x² adalah silinder parabola searah sumbu z. Latihan: sebutkan arah panjang silinder z = y².",
        "Pembahasan tidak membahas silinder miring; seluruh silinder pada bab ini memiliki arah geser sejajar sumbu "
        "koordinat.",
        "Subbab ini memakai penampang potong Bab 6 dan menjadi dasar seluruh bab.",
        "Menganggap peubah yang hilang sebagai peubah bernilai nol, sehingga permukaannya disalahartikan sebagai kurva.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 silinder.",
    ),
    s(
        "Silinder lingkaran dan jari-jarinya",
        "Pembaca mampu menentukan jari-jari silinder lingkaran dari persamaannya, lalu menuliskan titik-titik yang "
        "terletak padanya.",
        [
            "Jari-jari sebagai akar konstanta ruas kanan",
            "Sumbu silinder dari peubah yang hilang",
            "Contoh x² + z² = 9 dengan jari-jari 3",
        ],
        "Silinder lingkaran memiliki persamaan dua kuadrat berjumlah tetap, dengan jari-jari sebesar akar konstanta "
        "itu. Sumbunya adalah sumbu peubah yang tidak muncul pada persamaan.",
        "Pertama baca konstanta ruas kanan, lalu tarik akarnya untuk memperoleh jari-jari, kemudian tentukan sumbunya "
        "dari peubah yang hilang, misalnya x² + z² = 9 berjari-jari 3 bersumbu y.",
        "Contoh: x² + z² = 9 berjari-jari 3 dan memuat titik (3, 0, 0), (0, 5, 3), serta (0, −2, −3). Latihan: "
        "tentukan jari-jari dan sumbu silinder y² + z² = 25.",
        "Pembahasan tidak membahas silinder dengan penampang elips; bentuk itu dibahas pada Subbab C.",
        "Subbab ini memakai Subbab A dan lingkaran Buku 01 Bab 9.",
        "Menganggap jari-jarinya sama dengan konstanta ruas kanan tanpa menarik akar.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 silinder lingkaran.",
    ),
    s(
        "Silinder elips dan silinder parabola",
        "Pembaca mampu membedakan silinder elips dari silinder parabola, lalu menyebutkan bentuk penampang tegaknya.",
        [
            "Koefisien berbeda pada silinder elips",
            "Satu kuadrat saja pada silinder parabola",
            "Contoh 4x² + z² = 16 dan z = x²",
        ],
        "Silinder elips memiliki dua suku kuadrat dengan koefisien berbeda, sedangkan silinder parabola hanya memuat "
        "satu suku kuadrat. Bentuk penampang tegaknya mengikuti kurva yang menjadi acuan.",
        "Pertama periksa jumlah suku kuadrat, lalu bandingkan koefisiennya, kemudian tentukan bentuk penampangnya, "
        "misalnya 4x² + z² = 16 menjadi elips dengan setengah sumbu 2 dan 4.",
        "Contoh: 4x² + z² = 16 adalah silinder elips dengan penampang berukuran 2 kali 4, sedangkan z = x² adalah "
        "silinder parabola searah sumbu y. Latihan: sebutkan jenis silinder 9y² + z² = 36.",
        "Pembahasan tidak membahas silinder hiperbola; bentuk itu muncul pada Bab 9 bersama hiperboloid.",
        "Subbab ini memakai Subbab B dan elips serta parabola Buku 01 Bab 9.",
        "Menyebut silinder elips sebagai silinder lingkaran karena bentuk penampangnya dianggap serupa.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 silinder elips.",
    ),
    s(
        "Titik pada silinder dan pemeriksaan cepat",
        "Pembaca mampu memeriksa apakah sebuah titik terletak pada silinder, lalu memakai pemeriksaan itu melacak "
        "kekeliruan gambar.",
        [
            "Substitusi dua koordinat yang tersisa",
            "Peubah yang hilang tidak memengaruhi keanggotaan",
            "Contoh titik (3, 7, 0) pada x² + z² = 9",
        ],
        "Sebuah titik terletak pada silinder bila koordinat pada dua peubah yang tersisa memenuhi persamaannya. "
        "Koordinat pada peubah yang hilang tidak berpengaruh.",
        "Pertama ambil dua koordinat yang tersisa, lalu substitusikan ke persamaan silinder, kemudian simpulkan, "
        "misalnya (3, 7, 0) memenuhi 9 + 0 = 9.",
        "Contoh: titik (3, 7, 0) dan (0, −4, 3) terletak pada x² + z² = 9, sedangkan (3, 0, 3) tidak. Latihan: periksa "
        "apakah (2, 1, 5) terletak pada y² + z² = 25.",
        "Pembahasan tidak membahas jarak titik ke silinder; jarak itu memerlukan optimasi pada Buku 18.",
        "Subbab ini memakai Subbab B dan C serta pemeriksaan titik pada bola Bab 2.",
        "Memasukkan koordinat peubah yang hilang ke dalam persamaan lalu menyimpulkan titik tidak terletak pada "
        "silinder.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.1 pemeriksaan titik pada permukaan.",
    ),
    s(
        "Kasus batas: silinder menyusut menjadi garis",
        "Pembaca mampu menangani silinder yang jari-jarinya nol, lalu menjelaskan mengapa permukaannya menyusut "
        "menjadi garis.",
        [
            "Ruas kanan nol pada persamaan silinder",
            "Himpunan penyelesaian berupa satu sumbu",
            "Contoh x² + z² = 0",
        ],
        "Bila ruas kanan silinder bernilai nol, kedua kuadratnya harus nol, sehingga yang tersisa hanyalah garis sumbu "
        "peubah yang hilang. Permukaan silinder karena itu menyusut menjadi satu garis.",
        "Pertama periksa tanda ruas kanan, lalu simpulkan bentuk himpunannya, kemudian tuliskan sebagai garis, misalnya "
        "x² + z² = 0 memberi garis sumbu y.",
        "Contoh: x² + z² = 0 hanya dipenuhi titik dengan x = 0 dan z = 0, yaitu seluruh sumbu y. Latihan: tentukan "
        "himpunan penyelesaian y² + (z − 1)² = 0.",
        "Pembahasan tidak membahas silinder dengan ruas kanan negatif; seperti pada bola, bentuk itu memberi himpunan "
        "kosong.",
        "Subbab ini memakai Subbab B dan kasus batas bola Bab 2.",
        "Menuliskan himpunan kosong untuk ruas kanan nol, padahal himpunannya berupa satu garis.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 kasus tepi silinder.",
    ),
)
