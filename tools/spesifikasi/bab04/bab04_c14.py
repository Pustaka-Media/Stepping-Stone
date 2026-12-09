# -*- coding: utf-8 -*-
"""bab04_c14.py — Bab 14 Buku 04: Laju Berkaitan pada Soal Geometri."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Laju Berkaitan pada Soal Geometri",
    "Bab ini menghubungkan dua laju perubahan yang terikat oleh satu persamaan geometri. Langkah tersulitnya selalu "
    "sama, yaitu memilih persamaan pengikat yang hanya memuat besaran yang berubah, lalu menurunkannya terhadap "
    "waktu.",
    s(
        "Laju berkaitan: menghubungkan laju dua besaran yang berubah bersama",
        "Pembaca mampu menjelaskan pengertian laju berkaitan, lalu menuliskan hubungan dua laju melalui penurunan "
        "persamaan pengikat terhadap waktu.",
        [
            "Pengertian laju berkaitan sebagai dua laju yang terikat satu persamaan",
            "Penurunan persamaan pengikat terhadap waktu, bukan terhadap peubah ruang",
            "Contoh luas persegi yang bertambah karena sisinya bertambah",
        ],
        "Laju berkaitan adalah pasangan laju perubahan yang dihubungkan oleh satu persamaan. Bila satu besaran "
        "berubah, besaran lain yang terikat harus ikut berubah dengan laju yang dapat dihitung.",
        "Pertama tulis persamaan pengikatnya, lalu turunkan kedua ruas terhadap waktu, kemudian masukkan laju yang "
        "diketahui, misalnya A = s² memberi dA/dt = 2s ds/dt.",
        "Contoh: bila sisi persegi bertambah 0,5 cm per detik pada s = 4 cm, luasnya bertambah 4 cm² per detik. "
        "Latihan: tentukan laju pertambahan luas persegi pada s = 10 cm bila sisinya bertambah 0,2 cm per detik.",
        "Pembahasan tidak membahas laju berkaitan pada besaran yang tidak terikat satu persamaan; keadaan itu "
        "memerlukan dua persamaan dan tidak termasuk cakupan bab ini.",
        "Subbab ini memakai aturan rantai Bab 3 dan menjadi dasar Subbab B sampai E.",
        "Menurunkan persamaan terhadap x bukan terhadap waktu, sehingga hasilnya bukan laju perubahan terhadap waktu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.9 laju berkaitan.",
    ),
    s(
        "Menyusun model laju berkaitan pada soal geometri",
        "Pembaca mampu menyusun model laju berkaitan dari soal cerita melalui lima langkah, mulai dari gambar sampai "
        "penyelesaian.",
        [
            "Langkah: gambar, tetapkan besaran, tulis persamaan, turunkan, masukkan nilai",
            "Penetapan besaran yang diketahui dan yang ditanyakan sebelum menurunkan",
            "Contoh tangga yang bersandar pada dinding",
        ],
        "Model laju berkaitan adalah susunan persamaan yang menghubungkan besaran-besaran pada soal. Penyusunannya "
        "menuntut penetapan besaran lebih dahulu agar penurunan tidak memuat besaran yang tidak berubah.",
        "Pertama gambar keadaannya, lalu tetapkan besaran yang berubah, kemudian tulis persamaan pengikatnya dan "
        "turunkan, misalnya tangga bersandar memberi x² + y² = 25.",
        "Contoh: tangga panjang 5 m yang kakinya bergeser 0,5 m per detik pada jarak 3 m membuat ujung atasnya turun "
        "0,375 m per detik. Latihan: tentukan laju turun ujung tangga ketika kakinya berjarak 4 m.",
        "Pembahasan berbatas pada soal yang persamaan pengikatnya sudah jelas dari gambar; soal yang menuntut "
        "persamaan tambahan tidak dibahas di sini.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Memasukkan nilai besaran yang berubah terlalu awal, sehingga persamaannya menjadi tetapan dan tidak dapat "
        "diturunkan.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.1 penyusunan model laju berkaitan.",
    ),
    s(
        "Laju berkaitan pada bangun ruang: tabung dan bola",
        "Pembaca mampu menyelesaikan soal laju berkaitan pada tabung dan bola, lalu menyatakan hasilnya dengan satuan "
        "yang tepat.",
        [
            "Persamaan isi tabung V = πr²h dengan jari-jari atau tinggi tetap",
            "Persamaan isi bola V = (4/3)πr³ untuk bola yang mengembang",
            "Contoh bola yang jari-jarinya bertambah 0,5 cm per detik",
        ],
        "Laju berkaitan pada bangun ruang menghubungkan laju perubahan isi dengan laju perubahan ukurannya. Persamaan "
        "pengikatnya adalah rumus isi bangun tersebut.",
        "Pertama tulis rumus isinya, lalu turunkan terhadap waktu dengan memperhatikan besaran mana yang berubah, "
        "kemudian masukkan nilainya, misalnya V = (4/3)πr³ memberi dV/dt = 4πr² dr/dt.",
        "Contoh: bola berjari-jari 10 cm yang jari-jarinya bertambah 0,5 cm per detik menambah isinya 200π ≈ 628,3 "
        "cm³ per detik. Latihan: tentukan laju pertambahan isi tabung berjari-jari 3 cm yang tingginya bertambah 2 "
        "cm per detik.",
        "Pembahasan tidak membahas soal dengan dua ukuran yang berubah sekaligus tanpa hubungan tambahan; keadaan itu "
        "memerlukan persamaan kedua dan tidak dibahas di sini.",
        "Subbab ini memakai Subbab B dan menjadi bahan Subbab D.",
        "Menurunkan rumus isi dengan menganggap jari-jari tetap, sehingga hasilnya nol dan soal tidak terselesaikan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.5 laju berkaitan pada bangun ruang.",
    ),
    s(
        "Memeriksa tanda dan kewajaran hasil laju berkaitan",
        "Pembaca mampu memeriksa tanda dan besar hasil laju berkaitan, lalu menjelaskan mengapa hasil yang tandanya "
        "salah pasti keliru.",
        [
            "Tanda negatif untuk besaran yang mengecil",
            "Pemeriksaan besar hasil melalui perbandingan dengan laju yang diketahui",
            "Contoh laju turun ujung tangga yang harus negatif",
        ],
        "Pemeriksaan kewajaran adalah kegiatan memastikan tanda dan besar hasil sesuai dengan keadaan soal. Tanda "
        "menunjukkan arah perubahan, sedangkan besar menunjukkan seberapa cepat.",
        "Pertama tentukan arah perubahan yang diharapkan, lalu bandingkan dengan tanda hasil, kemudian periksa "
        "besarnya, misalnya ujung tangga yang turun harus memberi tanda negatif.",
        "Contoh: pada tangga bersandar, hasil positif pada laju ujung atas menandakan kesalahan tanda, karena ujung "
        "itu seharusnya turun. Latihan: periksa tanda hasil laju isi bola yang mengempis.",
        "Pembahasan berhenti pada pemeriksaan tanda dan besar; pemeriksaan ketelitian angka tidak dituntut karena "
        "soal laju berkaitan biasanya memakai angka sederhana.",
        "Subbab ini memakai Subbab C dan menjadi kebiasaan pada Bab 17.",
        "Melaporkan laju sebagai bilangan positif tanpa arah, sehingga pembaca tidak tahu besaran itu membesar atau "
        "mengecil.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.9 pemeriksaan tanda "
        "pada laju berkaitan.",
    ),
    s(
        "Kasus batas: soal laju berkaitan yang menuntut jarak dan sudut",
        "Pembaca mampu menyelesaikan soal laju berkaitan yang memuat jarak dua benda atau sudut pandang, lalu "
        "menjelaskan peran aturan rantai di dalamnya.",
        [
            "Persamaan jarak dua benda yang bergerak tegak lurus",
            "Persamaan sudut pandang yang memuat tangen",
            "Contoh dua kapal yang bergerak saling tegak lurus",
        ],
        "Soal jarak dan sudut menuntut persamaan pengikat yang memuat akar atau fungsi trigonometri. Penurunannya "
        "memakai aturan rantai pada akar atau pada fungsi trigonometri tersebut.",
        "Pertama tulis persamaan jaraknya, lalu turunkan dengan aturan rantai, kemudian masukkan nilainya, misalnya "
        "D² = x² + y² memberi 2D dD/dt = 2x dx/dt + 2y dy/dt.",
        "Contoh: dua kapal pada jarak 3 km dan 4 km yang bergerak saling menjauh dengan laju 2 dan 3 km/jam membuat "
        "jaraknya bertambah 3,6 km/jam. Latihan: tentukan laju pertambahan jarak bila kedua kapal berjarak 6 km dan "
        "8 km.",
        "Pembahasan berhenti pada persamaan jarak dan sudut sederhana; soal yang menuntut geometri rumit tidak "
        "termasuk cakupan.",
        "Subbab ini menutup Bab 14 dan menyiapkan Bab 15.",
        "Menurunkan akar tanpa aturan rantai, sehingga penyebut 2D hilang dan hasilnya menjadi dua kali lipat.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.1 laju berkaitan pada jarak dan sudut.",
    ),
)
