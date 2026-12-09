# -*- coding: utf-8 -*-
"""bab14_c15.py — Bab 15 Buku 14: Kesalahan Umum Model, Satuan, dan Batas Integral."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Model, Satuan, dan Batas Integral",
    "Bab ini mengumpulkan kekeliruan yang paling sering muncul pada besaran kumulatif. Setiap kekeliruan dikaitkan dengan "
    "pemeriksaan yang dapat menangkapnya sebelum hasil dilaporkan.",
    s(
        "Satuan yang tidak diselaraskan",
        "Pembaca mampu mendeteksi satuan yang tidak diselaraskan, lalu menyelaraskannya sebelum mengintegralkan.",
        [
            "Campuran meter dan sentimeter",
            "Contoh kepadatan per sentimeter dengan panjang meter",
            "Penyelarasan sebagai langkah pertama",
        ],
        "Satuan yang tidak diselaraskan membuat hasil integral keliru sebesar faktor konversi. Penyelarasan harus dilakukan "
        "sebelum integran disusun, bukan setelah hasilnya diperoleh.",
        "Pertama periksa satuan setiap besaran, lalu selaraskan, kemudian susun integrannya, misalnya kepadatan per "
        "sentimeter.",
        "Contoh: kepadatan 2 gram per sentimeter pada batang 3 meter harus diselaraskan menjadi batang 300 sentimeter. "
        "Latihan: selaraskan kepadatan 4 gram per meter pada batang 200 sentimeter.",
        "Pembahasan tidak membahas satuan nonmetrik; penyelarasan mengikuti faktor baku.",
        "Subbab ini memakai Bab 11 Subbab D dan menjadi kekeliruan pertama.",
        "Mengintegralkan satuan yang berbeda, sehingga hasilnya meleset sebesar faktor konversi.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 kesalahan satuan.",
    ),
    s(
        "Memakai gaya pada satu titik untuk seluruh jarak",
        "Pembaca mampu mendeteksi pemakaian gaya pada satu titik, lalu menggantinya dengan integral gaya.",
        [
            "Gaya terbesar sebagai pengganti seluruh gaya",
            "Akibat pada hasil kerja",
            "Contoh gaya linear",
        ],
        "Memakai gaya pada satu titik untuk seluruh jarak mengabaikan perubahan gaya. Kesalahan itu membuat kerja terlalu "
        "besar atau terlalu kecil bergantung titik yang dipilih.",
        "Pertama periksa apakah gayanya tetap, lalu susun integralnya bila berubah, kemudian periksa hasilnya, misalnya gaya "
        "linear.",
        "Contoh: gaya linear dari 0 N ke 20 N sepanjang 4 m memberi kerja 40 J, bukan 80 J. Latihan: hitung kerja gaya "
        "linear dari 0 N ke 30 N sepanjang 5 m.",
        "Pembahasan tidak membahas gaya yang berubah tidak linear; bentuk itu tetap memakai integral.",
        "Subbab ini memakai Bab 2 Subbab B dan menjadi kekeliruan kedua.",
        "Mengalikan gaya terbesar dengan jarak, sehingga kerja yang dilaporkan dua kali nilai sebenarnya pada gaya linear.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 kesalahan gaya tetap.",
    ),
    s(
        "Jarak angkat yang dipakai seragam",
        "Pembaca mampu mendeteksi jarak angkat yang dipakai seragam, lalu menyusunnya sebagai fungsi ketinggian.",
        [
            "Jarak angkat bergantung ketinggian lapisan",
            "Contoh tangki setinggi 4 m",
            "Pemeriksaan pada dua lapisan",
        ],
        "Memakai satu jarak angkat untuk semua lapisan mengabaikan posisi lapisan. Jarak angkat harus dinyatakan sebagai "
        "fungsi ketinggian, dan pemeriksaan pada dua lapisan menangkap kekeliruan itu.",
        "Pertama periksa jarak pada lapisan bawah, lalu periksa pada lapisan atas, kemudian susun fungsinya, misalnya tangki "
        "setinggi 4 m.",
        "Contoh: pada tangki setinggi 4 m, lapisan bawah diangkat 4 m dan lapisan atas 0 m. Latihan: tentukan jarak angkat "
        "lapisan pada ketinggian 1 m untuk tangki setinggi 6 m.",
        "Pembahasan tidak membahas tangki yang dipompa melewati bibir atas; bentuk itu menambah jarak tetap.",
        "Subbab ini memakai Bab 13 Subbab A dan menjadi kekeliruan ketiga.",
        "Memakai jarak angkat lapisan bawah untuk seluruh lapisan, sehingga kerjanya terlalu besar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 kesalahan jarak angkat.",
    ),
    s(
        "Momen yang dihitung tanpa lengan",
        "Pembaca mampu mendeteksi momen yang dihitung tanpa lengan, lalu memperbaikinya.",
        [
            "Momen sebagai massa kali jarak",
            "Akibat pada letak pusat massa",
            "Contoh pelat dengan dua jalur",
        ],
        "Momen selalu memuat lengan, yaitu jarak ke sumbu acuan. Menghilangkan lengan membuat pusat massa tidak bergeser "
        "walaupun sebaran massanya berubah.",
        "Pertama periksa apakah lengannya ada, lalu susun momennya, kemudian bagi dengan massanya, misalnya pelat dengan dua "
        "jalur.",
        "Contoh: pelat yang massanya menumpuk di satu sisi memiliki pusat massa bergeser ke sisi itu karena lengannya ikut "
        "dihitung. Latihan: periksa momen terhadap sumbu y untuk pelat simetris.",
        "Pembahasan tidak membahas momen inersia; bentuk itu menjadi bahan buku lanjutan.",
        "Subbab ini memakai Bab 7 Subbab A dan menjadi kekeliruan keempat.",
        "Menjumlahkan massa sebagai momen, sehingga pusat massanya selalu berada di titik tengah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 kesalahan momen.",
    ),
    s(
        "Batas integral yang tidak mengikuti benda",
        "Pembaca mampu mendeteksi batas integral yang tidak mengikuti benda, lalu menyesuaikannya dengan bentuk nyata.",
        [
            "Tinggi isi dan tinggi dinding",
            "Kedalaman dan ketinggian",
            "Contoh dinding terisi sebagian",
        ],
        "Batas integral harus mengikuti bagian benda yang benar-benar terlibat, misalnya tinggi isi pada dinding terisi "
        "sebagian. Memakai tinggi seluruh benda membuat hasilnya terlalu besar.",
        "Pertama periksa bagian benda yang terlibat, lalu susun batasnya, kemudian hitung, misalnya dinding terisi "
        "sebagian.",
        "Contoh: dinding berlebar 4 m dan tinggi 3 m yang terisi 2 m menerima gaya 78.400 newton, bukan gaya dinding penuh. "
        "Latihan: hitung gaya pada dinding berlebar 3 m dan tinggi 4 m yang terisi 2 m.",
        "Pembahasan tidak membahas benda yang terisi dua fluida; bentuk itu dijumlahkan dari dua bagian.",
        "Subbab ini memakai Bab 12 Subbab E dan menjadi kekeliruan kelima.",
        "Memakai tinggi benda sebagai batas integral walaupun hanya sebagian yang terlibat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 kesalahan batas.",
    ),
    s(
        "Rata-rata yang dibagi panjang yang salah",
        "Pembaca mampu mendeteksi pembagi yang salah pada nilai rata-rata, lalu memperbaikinya.",
        [
            "Panjang selang sebagai pembagi",
            "Banyak titik sampel sebagai pembagi yang keliru",
            "Contoh rata-rata y = x² pada [0, 3]",
        ],
        "Nilai rata-rata fungsi dibagi oleh panjang selangnya, bukan oleh banyak titik sampel. Pembagi yang salah membuat "
        "hasilnya tidak berdimensi sama dengan fungsinya.",
        "Pertama periksa pembaginya, lalu bagi integralnya, kemudian periksa satuannya, misalnya y = x² pada [0, 3].",
        "Contoh: rata-rata y = x² pada [0, 3] adalah 3, bukan 9 atau 1. Latihan: hitung rata-rata y = x² pada [0, 6] dengan "
        "pembagi yang benar.",
        "Pembahasan tidak membahas rata-rata berbobot; bentuk itu dibahas pada Bab 10.",
        "Subbab ini memakai Bab 8 Subbab B dan menjadi kekeliruan keenam.",
        "Membagi integral dengan banyak titik sampel, sehingga hasilnya tidak berdimensi fungsi.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.5 kesalahan pembagi.",
    ),
    s(
        "Kasus batas: dua kekeliruan yang saling menutupi",
        "Pembaca mampu mengenali dua kekeliruan yang saling menutupi, lalu memeriksa setiap komponen secara terpisah.",
        [
            "Contoh gaya terlalu besar dengan jarak terlalu kecil",
            "Pemeriksaan komponen satu per satu",
            "Bahaya hasil yang tampak wajar",
        ],
        "Dua kekeliruan dapat saling menutupi sehingga hasilnya tampak wajar. Pemeriksaan terpisah pada gaya, jarak, dan "
        "batas menemukan kekeliruan semacam itu.",
        "Pertama periksa gayanya, lalu periksa jaraknya, kemudian periksa batasnya, misalnya hasil yang tampak wajar.",
        "Contoh: gaya terbesar dengan jarak setengah dapat menghasilkan kerja yang mirip nilai sebenarnya. Latihan: periksa "
        "ketiga komponen pada hasil kerja memompa.",
        "Pembahasan tidak membahas pemeriksaan otomatis; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini menutup Bab 15 dan menjadi jembatan ke Bab 16.",
        "Menerima hasil karena angkanya tampak wajar, tanpa memeriksa komponennya satu per satu.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 kekeliruan menutupi.",
    ),
)
