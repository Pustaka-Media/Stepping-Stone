# -*- coding: utf-8 -*-
"""bab38_c18.py — Bab 18 Buku 38: Tinjauan Terpadu Kalkulus Variasi."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Summary Notes*, peta masalah variasi dan syaratnya."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan penerapan variasi."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), ringkasan turunan dan integral."
S4 = "Paul's Online Math Notes, *Differential Equations — Summary*, ringkasan persamaan orde dua."

BAB = bab(
    "Tinjauan Terpadu Kalkulus Variasi",
    "Bab ini merangkum masalah, persamaan, syarat batas, dan kendala integral dalam satu kerangka yang dapat dipakai untuk memilih "
    "jalur penyelesaian.",
    "Pembahasan bersifat merangkum dan tidak memperkenalkan teknik baru. Perluasan ke fungsi dua peubah hanya disebut sebagai "
    "pengayaan.",
    s(
        "Peta masalah dan pembobotnya",
        "Pembaca mampu memetakan jenis masalah ke bentuk pembobotnya.",
        ["Panjang busur", "Waktu tempuh", "Energi lentur"],
        "Setiap masalah variasi memiliki pembobot khas: panjang busur untuk lintasan terpendek, kebalikan kecepatan untuk waktu "
        "tempuh, dan kuadrat kelengkungan untuk energi lentur. Pengenalan pembobot menunjuk jalur penyelesaiannya.",
        "Kenali ukuran yang dinilai, tulis pembobotnya, lalu cocokkan dengan jalur penyelesaian yang sesuai.",
        "Contoh: pembobot kebalikan kecepatan menuntun pada masalah brakistokron dengan jawaban sikloide. Latihan: tentukan "
        "pembobot untuk masalah permukaan putar dengan luas terkecil.",
        "Pembahasan tidak membahas pembobot gabungan; satu ukuran dipakai.",
        "Subbab ini merangkum Bab 3 dan Bab 13 serta menjadi pintu tinjauan.",
        "Memilih pembobot dari bentuk jawaban yang diinginkan, bukan dari ukuran yang dinilai.",
        S1,
    ),
    s(
        "Peta kasus khusus",
        "Pembaca mampu memetakan kasus khusus pembobot ke jalur penyelesaiannya.",
        ["Tanpa peubah bebas", "Tanpa fungsi", "Kasus umum"],
        "Pembobot tanpa peubah bebas diselesaikan dengan identitas Beltrami, pembobot tanpa fungsi dengan ketetapan momentum, dan "
        "pembobot umum dengan persamaan Euler-Lagrange langsung. Peta ini mempercepat pemilihan jalur.",
        "Periksa kedua turunan parsialnya, tentukan kasusnya, lalu pilih jalurnya.",
        "Contoh: pembobot yang hanya memuat turunan fungsi memenuhi kedua kasus khusus sehingga jalur mana pun berlaku. Latihan: "
        "petakan pembobot fungsi ditambah kuadrat turunan.",
        "Pembahasan tidak membahas kasus yang memenuhi syarat secara tersamar; bentuk eksplisit dipakai.",
        "Subbab ini merangkum Bab 5 dan Bab 6 serta menjadi peta kedua.",
        "Memakai identitas Beltrami pada pembobot yang hanya memenuhi syarat momentum.",
        S2,
    ),
    s(
        "Peta syarat batas",
        "Pembaca mampu memetakan jenis ujung ke syarat yang diperlukan.",
        ["Ujung terikat", "Ujung bebas", "Ujung pada kurva"],
        "Ujung terikat menuntut nilai fungsi, ujung bebas menuntut syarat alami berupa turunan parsial nol, dan ujung pada kurva "
        "menuntut syarat transversalitas. Peta itu membantu memastikan jumlah syaratnya cukup.",
        "Tentukan status tiap ujungnya, tetapkan syaratnya, lalu hitung jumlah syarat terhadap jumlah konstanta.",
        "Contoh: masalah dengan satu ujung bebas dan satu ujung terikat memerlukan satu syarat alami. Latihan: petakan syarat untuk "
        "masalah dengan kedua ujung bebas.",
        "Pembahasan tidak membahas ujung yang bebas tetapi terhalang; kasus bebas dipakai.",
        "Subbab ini merangkum Bab 8 dan menjadi peta ketiga.",
        "Memberi syarat batas biasa pada ujung bebas sehingga syaratnya berlebihan.",
        S3,
    ),
    s(
        "Peta kendala dan pengali",
        "Pembaca mampu memetakan kendala integral ke bentuk fungsional gabungannya.",
        ["Satu kendala", "Pengali tetap", "Penentuan pengali"],
        "Kendala integral dimasukkan melalui fungsional gabungan dengan satu pengali tetap. Pengalinya ditentukan dari nilai "
        "kendala, bukan dari syarat batasnya.",
        "Tulis kendalanya, susun fungsional gabungannya, selesaikan, lalu tentukan pengalinya dari nilai kendalanya.",
        "Contoh: kendala keliling tetap pada masalah luas memberi lingkaran dengan jari-jari bergantung kelilingnya. Latihan: "
        "petakan kendala pada masalah volume dan luas permukaan.",
        "Pembahasan tidak membahas kendala pertaksamaan; kendala kesamaan dipakai.",
        "Subbab ini merangkum Bab 9 dan menjadi peta keempat.",
        "Menentukan pengali dari syarat batas sehingga kendalanya tidak terpenuhi.",
        S4,
    ),
    s(
        "Peta pemeriksaan jawaban",
        "Pembaca mampu memetakan langkah pemeriksaan jawaban.",
        ["Syarat perlu", "Syarat batas", "Variasi kedua"],
        "Pemeriksaan jawaban berjalan dari pemenuhan persamaan Euler-Lagrange, pemenuhan syarat batas, sampai tanda variasi "
        "keduanya. Ketiga langkah itu memberi keyakinan yang lebih besar daripada satu langkah saja.",
        "Periksa persamaannya, periksa syarat batasnya, lalu periksa tanda variasi keduanya.",
        "Contoh: jawaban yang memenuhi ketiganya dapat disebut minimum pada kelas fungsinya. Latihan: terapkan peta ini pada jawaban "
        "Bab 13.",
        "Pembahasan tidak membuktikan syarat cukup secara menyeluruh; peta praktis dipakai.",
        "Subbab ini merangkum Bab 12 dan menjadi peta kelima.",
        "Melewati pemeriksaan variasi kedua karena jawabannya tampak wajar.",
        S1,
    ),
    s(
        "Arah lanjutan setelah buku ini",
        "Pembaca mampu menyebutkan arah lanjutan setelah buku ini.",
        ["Fungsi dua peubah", "Kendali optimal", "Pendekatan numerik"],
        "Setelah buku ini, pembaca dapat melanjutkan ke variasi fungsi dua peubah, kendali optimal, dan pendekatan numerik. Ketiga "
        "arah itu menuntut tambahan teori di luar batas buku ini.",
        "Catat hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan arah lanjutannya.",
        "Contoh: variasi fungsi dua peubah sudah disinggung sebagai pengayaan pada Bab 10. Latihan: sebutkan dua arah lanjutan yang "
        "paling menarik bagi Anda.",
        "Pembahasan tidak merinci isi arah lanjutan; kaitannya yang ditunjukkan.",
        "Subbab ini menutup Bab 18 dan menyambung ke studi kasus Bab 19.",
        "Menganggap buku ini sudah mencakup variasi fungsi dua peubah secara penuh.",
        S2,
    ),
)
