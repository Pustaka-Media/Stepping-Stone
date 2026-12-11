# -*- coding: utf-8 -*-
"""bab36_c18.py — Bab 18 Buku 36: Tinjauan Terpadu PDB Orde Tinggi."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Second Order ODEs*, ringkasan metode homogen dan tak homogen."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1–17.3 ringkasan bab."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6–4.7 ringkasan metode."
S4 = "MIT OpenCourseWare 18.03SC, *Summary Notes*, peta metode persamaan linear orde tinggi."

BAB = bab(
    "Tinjauan Terpadu PDB Orde Tinggi",
    "Bab ini merangkum karakteristik, solusi khusus, dan klasifikasi perilaku dalam satu peta yang dapat dipakai untuk memilih "
    "metode dengan cepat.",
    "Pembahasan bersifat merangkum dan tidak memperkenalkan metode baru. Perluasan ke sistem menjadi urusan Bab 19.",
    s(
        "Peta keputusan memilih metode",
        "Pembaca mampu memilih metode berdasarkan bentuk persamaan yang dihadapi.",
        ["Koefisien tetap atau variabel", "Homogen atau tak homogen", "Bentuk gaya"],
        "Pemilihan metode bergantung pada tiga pertanyaan berurutan: apakah koefisiennya tetap, apakah persamaannya homogen, dan "
        "bila tak homogen, berbentuk apa gayanya. Jawaban itu menunjuk satu jalur penyelesaian.",
        "Ajukan tiga pertanyaan itu berurutan, catat jawabannya, lalu ikuti jalur yang sesuai.",
        "Contoh: koefisien tetap, tak homogen, gaya sinus tanpa resonansi menunjuk jalur tebakan berpasangan. Latihan: tentukan "
        "jalur untuk persamaan berkoefisien variabel berbentuk Euler-Cauchy.",
        "Pembahasan tidak membahas persamaan di luar kelas yang dipelajari; jalur untuk kelas itu yang dipetakan.",
        "Subbab ini merangkum Bab 2 sampai Bab 12 dan menjadi pintu tinjauan.",
        "Memilih metode dari bentuk gaya saja tanpa memeriksa koefisiennya.",
        S4,
    ),
    s(
        "Peta akar karakteristik",
        "Pembaca mampu memetakan jenis akar ke bentuk solusi.",
        ["Real berbeda", "Real berulang", "Kompleks konjugat"],
        "Tiga jenis akar memberi tiga bentuk solusi: eksponensial berbeda, eksponensial dengan faktor t, dan eksponensial "
        "dikalikan kosinus-sinus. Peta ini berlaku untuk orde dua maupun orde lebih tinggi.",
        "Tentukan jenis akarnya, cocokkan dengan bentuk solusinya, lalu tuliskan sukunya.",
        "Contoh: akar −2 dan 6 memberi dua eksponensial, sedangkan akar −1 ± 2i memberi kosinus-sinus bereksponensial. Latihan: "
        "petakan akar −3 berulang.",
        "Pembahasan tidak membahas akar yang sangat berdekatan; kasus itu tetap dianggap berbeda.",
        "Subbab ini merangkum Bab 2 sampai Bab 4 dan menjadi peta inti.",
        "Menggabungkan dua akar berbeda menjadi satu suku karena keduanya negatif.",
        S1,
    ),
    s(
        "Peta gaya dan tebakan",
        "Pembaca mampu memetakan bentuk gaya ke bentuk tebakan yang diperlukan.",
        ["Polinomial", "Eksponen", "Sinus dan kosinus"],
        "Setiap kelas gaya memiliki bentuk tebakan baku: polinomial memakai polinomial lengkap, eksponen memakai eksponensial, "
        "dan sinus-kosinus memakai pasangan keduanya. Pengali t ditambahkan bila tebakan muncul pada solusi homogen.",
        "Kenali kelas gayanya, tulis tebakan bakunya, periksa tumpang tindih, lalu cocokkan koefisiennya.",
        "Contoh: gaya sin 2t memakai tebakan A sin 2t + B cos 2t, dan pada persamaan y'' + 4y = sin 2t tebakan itu dikalikan t. "
        "Latihan: petakan gaya t²e^{t} bila dianggap gabungan dua kelas.",
        "Pembahasan tidak membahas gaya di luar tiga kelas itu; batas metode ditandai.",
        "Subbab ini merangkum Bab 5 dan Bab 6 serta menjadi peta kedua.",
        "Memakai tebakan polinomial lengkap untuk gaya eksponen.",
        S2,
    ),
    s(
        "Peta kestabilan",
        "Pembaca mampu memetakan tanda bagian real akar ke perilaku jangka panjang.",
        ["Semua negatif", "Ada yang positif", "Semua nol bagian real"],
        "Peta kestabilan menyatakan bahwa semua bagian real negatif berarti meluruh, adanya bagian real positif berarti tumbuh, "
        "dan bagian real nol berarti berdenyut tetap. Peta ini dipakai sebelum menghitung solusi lengkap.",
        "Hitung akarnya, tandai bagian realnya, lalu letakkan hasilnya pada salah satu dari tiga golongan.",
        "Contoh: akar −1 ± 2i masuk golongan meluruh, sedangkan akar ±3i masuk golongan berdenyut tetap. Latihan: letakkan akar "
        "0 dan −2 pada peta.",
        "Pembahasan tidak membahas kestabilan tak linear; tanda akar pada model linear yang dipakai.",
        "Subbab ini merangkum Bab 13 dan menjadi peta ketiga.",
        "Menempatkan akar imajiner murni pada golongan meluruh karena bagian realnya kecil.",
        S3,
    ),
    s(
        "Kaitan dengan model terapan",
        "Pembaca mampu mengaitkan setiap metode dengan model terapan yang memakainya.",
        ["Getaran mekanis", "Rangkaian listrik", "Lendutan balok"],
        "Metode yang dipelajari dipakai berulang pada model terapan: getaran mekanis dan rangkaian listrik memakai orde dua, "
        "sedangkan lendutan balok memakai orde empat. Pengenalan model membantu memilih besaran yang ditafsirkan.",
        "Kenali modelnya, tentukan ordenya, pilih metode yang sesuai, lalu tetapkan besaran yang akan ditafsirkan.",
        "Contoh: model pegas-massa memakai orde dua dan menafsirkan simpangan, sedangkan lendutan balok memakai orde empat dan "
        "menafsirkan lendutan. Latihan: tentukan besaran yang ditafsirkan pada rangkaian RLC.",
        "Pembahasan tidak membahas model berderajat banyak; model satu derajat kebebasan dipakai.",
        "Subbab ini merangkum Bab 9 sampai Bab 14 dan menjadi peta keempat.",
        "Memakai metode orde dua pada persamaan orde empat tanpa menambah syarat.",
        S1,
    ),
    s(
        "Daftar periksa sebelum menutup soal",
        "Pembaca mampu memakai daftar periksa untuk memastikan jawaban lengkap.",
        ["Jumlah konstanta", "Syarat awal", "Pemeriksaan substitusi"],
        "Daftar periksa memuat tiga butir: jumlah konstanta sesuai orde, syarat awal terpenuhi, dan hasil memenuhi persamaan "
        "aslinya. Ketiga butir itu menangkap kekeliruan yang paling sering terjadi.",
        "Hitung konstanta, periksa syarat awal, substitusikan hasilnya, lalu perbaiki bagian yang gagal.",
        "Contoh: solusi orde dua dengan tiga konstanta langsung menandakan kekeliruan pada penulisan akar berulang. Latihan: "
        "periksa jawaban Latihan Bab 16 dengan daftar ini.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 18 dan menyambung ke jembatan sistem Bab 19.",
        "Melewati pemeriksaan substitusi karena jawabannya tampak rapi.",
        S4,
    ),
)
