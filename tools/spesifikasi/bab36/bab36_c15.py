# -*- coding: utf-8 -*-
"""bab36_c15.py — Bab 15 Buku 36: Kesalahan Umum PDB Orde Tinggi."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Undetermined Coefficients*, peringatan tentang tebakan yang tumpang tindih."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 kesalahan penulisan akar kompleks."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 kesalahan pada syarat awal dan solusi khusus."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Common Errors*, daftar kekeliruan mahasiswa pada persamaan orde tinggi."

BAB = bab(
    "Kesalahan Umum PDB Orde Tinggi",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada penyelesaian persamaan linear orde tinggi, mulai dari "
    "penulisan akar sampai penerapan syarat awal.",
    "Pembahasan dibatasi pada kekeliruan yang muncul dari contoh-contoh sebelumnya. Kekeliruan perhitungan aritmetika biasa "
    "tidak dibahas.",
    s(
        "Menulis akar kompleks secara keliru",
        "Pembaca mampu mengenali dan menghindari kekeliruan penulisan akar kompleks.",
        ["Tanda bagian imajiner", "Faktor eksponensial", "Pasangan konjugat"],
        "Kekeliruan lazim adalah menuliskan bagian imajiner dengan tanda yang salah atau melupakan faktor eksponensial dari "
        "bagian real akar. Keduanya mengubah bentuk solusi secara menyeluruh.",
        "Tulis akar lengkapnya, pisahkan bagian real dan imajiner, lalu susun sukunya dengan memeriksa tanda dan faktornya.",
        "Contoh: akar −1 ± 2i memberi e^{−t}(c₁ cos 2t + c₂ sin 2t), bukan cos 2t + sin 2t tanpa faktor. Latihan: perbaiki "
        "penulisan untuk akar −3 ± i.",
        "Pembahasan tidak membahas kekeliruan pada akar kompleks orde tinggi yang bercampur; contoh orde dua dipakai.",
        "Subbab ini melanjutkan akar kompleks Bab 3 dan menjadi kekeliruan pertama.",
        "Menuliskan bagian imajiner pada faktor eksponensial sehingga solusinya menjadi kompleks.",
        S2,
    ),
    s(
        "Solusi khusus yang tumpang tindih",
        "Pembaca mampu menghindari tebakan solusi khusus yang tumpang tindih dengan solusi homogen.",
        ["Pemeriksaan solusi homogen", "Pengali t", "Substitusi yang gagal"],
        "Tebakan solusi khusus yang sudah muncul pada solusi homogen akan lenyap saat disubstitusikan. Gejalanya adalah "
        "persamaan mustahil atau koefisien yang tidak dapat ditentukan.",
        "Periksa solusi homogen lebih dahulu, bila bentuk tebakan muncul di sana kalikan dengan t, lalu ulangi substitusinya.",
        "Contoh: gaya sin 2t pada y'' + 4y = sin 2t menuntut tebakan dikalikan t. Latihan: tentukan tebakan untuk gaya "
        "e^{−2t} pada y'' − 4y' − 12y = e^{−2t}.",
        "Pembahasan tidak membahas tumpang tindih berulang lebih dari sekali; satu pengulangan dipakai.",
        "Subbab ini melanjutkan koefisien tak tentu Bab 5 dan Bab 6 serta menjadi kekeliruan kedua.",
        "Menganggap persamaan mustahil berarti soalnya tidak memiliki solusi khusus.",
        S1,
    ),
    s(
        "Menerapkan syarat awal pada solusi yang salah",
        "Pembaca mampu menerapkan syarat awal pada solusi lengkap, bukan pada bagiannya.",
        ["Solusi lengkap dahulu", "Turunan solusi lengkap", "Pemeriksaan"],
        "Syarat awal harus diterapkan pada solusi lengkap yang sudah memuat solusi khusus. Menerapkannya pada solusi homogen "
        "menghasilkan konstanta yang tidak memenuhi persamaan aslinya.",
        "Susun solusi lengkap, turunkan bila perlu, terapkan syarat awal, lalu periksa hasilnya pada persamaan aslinya.",
        "Contoh: y(0) = 1 pada y = c₁e^{−2t} + c₂e^{6t} − (3/7)e^{5t} memberi c₁ + c₂ = 10/7. Latihan: terapkan y'(0) = 0 pada "
        "solusi itu.",
        "Pembahasan tidak membahas syarat batas dua titik; syarat awal satu titik dipakai.",
        "Subbab ini melanjutkan penyelesaian lengkap Bab 5 dan menjadi kekeliruan ketiga.",
        "Menghitung konstanta dari solusi homogen lalu menambahkan solusi khusus di akhir.",
        S3,
    ),
    s(
        "Mengabaikan jumlah konstanta yang diperlukan",
        "Pembaca mampu memastikan jumlah konstanta sesuai orde persamaan.",
        ["Jumlah konstanta", "Jumlah syarat", "Pemeriksaan akhir"],
        "Solusi umum orde n memuat tepat n konstanta bebas. Kekurangan konstanta biasanya berasal dari akar berulang yang "
        "ditulis sebagai satu suku.",
        "Hitung orde persamaannya, hitung konstanta pada solusinya, lalu lengkapi bila jumlahnya kurang.",
        "Contoh: orde tiga yang solusinya hanya memuat dua konstanta menandakan satu akar berulang diabaikan. Latihan: periksa "
        "jumlah konstanta pada solusi orde empat.",
        "Pembahasan tidak membahas ketergantungan antar konstanta; konstanta dianggap bebas.",
        "Subbab ini melanjutkan akar berulang Bab 2 dan Bab 4 serta menjadi kekeliruan keempat.",
        "Menambahkan konstanta baru tanpa dasar sehingga solusinya tidak lagi memenuhi persamaan.",
        S4,
    ),
    s(
        "Kekeliruan pada Euler-Cauchy",
        "Pembaca mampu menghindari kekeliruan khas pada bentuk Euler-Cauchy.",
        ["Faktor ln x", "Osilasi terhadap ln x", "Selang berlakunya"],
        "Pada bentuk Euler-Cauchy, akar berulang menuntut faktor ln x, bukan x, dan akar kompleks menghasilkan osilasi "
        "terhadap ln x. Kekeliruan pada kedua hal itu mengubah bentuk solusi.",
        "Periksa jenis akarnya, gunakan ln x pada kedua kasus itu, lalu sebutkan selang berlakunya.",
        "Contoh: akar −3 berulang memberi x^{−3}(c₁ + c₂ ln x). Latihan: perbaiki penulisan untuk akar ±2i.",
        "Pembahasan tidak membahas titik singular selain nol; selang positif dipakai.",
        "Subbab ini melanjutkan bentuk Euler-Cauchy Bab 8 dan menjadi kekeliruan kelima.",
        "Memakai faktor x pada akar berulang sehingga solusi keduanya bergantung linear.",
        S2,
    ),
    s(
        "Membaca kestabilan secara tergesa",
        "Pembaca mampu menghindari kesimpulan kestabilan yang terlalu cepat.",
        ["Semua akar diperiksa", "Bagian real terbesar", "Kasus batas"],
        "Kesimpulan kestabilan harus didasarkan pada semua akar, bukan pada satu akar yang mudah dihitung. Akar negatif yang "
        "besar tidak meniadakan pertumbuhan dari akar positif yang kecil.",
        "Daftar semua akar, tandai bagian realnya, lalu simpulkan berdasarkan bagian real terbesar.",
        "Contoh: akar −10 dan 0,1 tetap membuat solusi tumbuh. Latihan: simpulkan untuk akar −1, −2, dan 0.",
        "Pembahasan tidak membahas kestabilan terhadap gangguan parameter; tanda akar dipakai.",
        "Subbab ini menutup Bab 15 dan menyambung ke latihan terpadu Bab 16.",
        "Menyimpulkan stabil karena sebagian besar akar bernilai negatif.",
        S1,
    ),
)
