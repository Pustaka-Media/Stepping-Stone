# -*- coding: utf-8 -*-
"""bab12_c18.py — Bab 18 Buku 12: Kesalahan Umum Menilai Integral Tak Wajar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kesalahan Umum Menilai Integral Tak Wajar",
    "Bab ini mengumpulkan kekeliruan yang paling sering muncul pada integral tak wajar. Setiap kekeliruan dikaitkan "
    "dengan pemeriksaan yang dapat menangkapnya sebelum hasil dilaporkan.",
    s(
        "Menilai langsung tanpa limit",
        "Pembaca mampu mendeteksi penilaian tanpa limit, lalu memperbaiki cara penulisannya.",
        [
            "Batas tak berhingga disubstitusikan sebagai bilangan",
            "Penulisan limit yang diwajibkan",
            "Contoh ∫₁^∞ dx/x²",
        ],
        "Menilai antiturunan langsung pada batas tak berhingga mengabaikan definisi integral tak wajar. Penulisan limit "
        "wajib agar hasilnya sah.",
        "Pertama tuliskan limitnya, lalu nilai antiturunannya, kemudian hitung limitnya, misalnya dx/x².",
        "Contoh: ∫₁^∞ dx/x² ditulis sebagai limit 1 − 1/R dengan R menuju tak hingga. Latihan: tuliskan penilaian "
        "∫₂^∞ dx/x³ dengan limit.",
        "Pembahasan tidak membahas penulisan limit melalui notasi ringkas; yang ditekankan adalah kehadiran limitnya.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi kekeliruan pertama.",
        "Menghilangkan penulisan limit, sehingga hasilnya tidak dapat diperiksa keabsahannya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 kesalahan penulisan "
        "limit.",
    ),
    s(
        "Menganggap antiturunan yang terbatas berarti konvergen",
        "Pembaca mampu membedakan keterbatasan antiturunan dari kekonvergenan integral, lalu menyimpulkan dengan benar.",
        [
            "Keterbatasan pada selang berhingga",
            "Perilaku di ujung sebagai penentu",
            "Contoh cos x pada [0, ∞)",
        ],
        "Antiturunan yang terbatas tidak menjamin kekonvergenan, karena yang menentukan adalah keberadaan limit antiturunan "
        "itu di ujung selang.",
        "Pertama periksa perilaku antiturunannya di ujung, lalu simpulkan, kemudian periksa kembali bila ragu, misalnya "
        "cos x.",
        "Contoh: antiturunan cos x adalah sin x yang terbatas, tetapi limitnya di tak berhingga tidak ada sehingga "
        "integralnya divergen. Latihan: periksa antiturunan sin 2x.",
        "Pembahasan tidak membahas nilai utama; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 2 Subbab E dan menjadi kekeliruan kedua.",
        "Menyimpulkan konvergen dari keterbatasan antiturunan tanpa memeriksa limitnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 antiturunan terbatas.",
    ),
    s(
        "Melewati titik kejanggalan di dalam selang",
        "Pembaca mampu mendeteksi titik kejanggalan yang terlewat, lalu memecah selangnya dengan benar.",
        [
            "Titik nol penyebut di dalam selang",
            "Contoh ∫₋₁¹ dx/x²",
            "Pemecahan sebagai perbaikan",
        ],
        "Titik kejanggalan di dalam selang tidak boleh dilewati, karena integralnya tidak terdefinisi di titik itu. "
        "Pemecahan selang adalah perbaikan yang wajib.",
        "Pertama cari titik nol penyebutnya, lalu pecah di titik itu, kemudian nilai setiap bagiannya, misalnya "
        "1/x² pada [−1, 1].",
        "Contoh: ∫₋₁¹ dx/x² divergen karena kedua bagiannya menuju tak berhingga. Latihan: periksa "
        "∫₀² dx/(x − 2)².",
        "Pembahasan tidak membahas pencarian titik kejanggalan melalui grafik; cara itu menjadi bahan Buku 13 Bab 8.",
        "Subbab ini memakai Bab 8 Subbab A dan menjadi kekeliruan ketiga.",
        "Menilai integral melalui antiturunan tanpa memeriksa titik nol penyebut di dalam selang.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 titik kejanggalan terlewat.",
    ),
    s(
        "Menjumlahkan dua bagian divergen",
        "Pembaca mampu menunjukkan bahaya penjumlahan dua bagian divergen, lalu menyusun penilaian yang sah.",
        [
            "Contoh ∫₋₁¹ dx/x",
            "Simetri yang menipu",
            "Kewajiban menilai setiap bagian",
        ],
        "Dua bagian divergen tidak dapat dijumlahkan menjadi nol, walaupun bentuknya simetris. Setiap bagian harus "
        "dinilai sendiri sebelum disimpulkan.",
        "Pertama nilai setiap bagian, lalu periksa keberhinggaannya, kemudian simpulkan, misalnya 1/x pada [−1, 1].",
        "Contoh: ∫₋₁¹ dx/x divergen karena kedua bagiannya menuju tak hingga. Latihan: periksa "
        "∫₋₂² dx/x³.",
        "Pembahasan tidak membahas nilai utama Cauchy; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 8 Subbab C dan menjadi kekeliruan keempat.",
        "Menjumlahkan hasil kedua bagian sebelum memeriksa keberhinggaannya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 penjumlahan tidak sah.",
    ),
    s(
        "Mengabaikan syarat uji perbandingan",
        "Pembaca mampu memeriksa syarat uji sebelum memakainya, lalu menghindari kesimpulan yang tidak sah.",
        [
            "Syarat tak negatif pada perbandingan langsung",
            "Syarat limit nisbah pada perbandingan limit",
            "Contoh sin x/x",
        ],
        "Setiap uji memiliki syarat yang harus dipenuhi lebih dahulu. Memakai uji tanpa memeriksa syaratnya menghasilkan "
        "kesimpulan yang tidak dapat dipertanggungjawabkan.",
        "Pertama periksa syaratnya, lalu pilih uji yang sah, kemudian simpulkan, misalnya sin x/x.",
        "Contoh: perbandingan langsung tidak dapat dipakai pada sin x/x tanpa nilai mutlak. Latihan: periksa syarat untuk "
        "cos x/x².",
        "Pembahasan tidak membahas uji yang dirancang khusus untuk integran bertanda; uji itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 5 Subbab A dan Bab 13 Subbab A.",
        "Memakai uji tanpa memeriksa syaratnya, sehingga kesimpulannya tidak sah walaupun hasil akhirnya kebetulan benar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 syarat uji.",
    ),
    s(
        "Membaca orde pangkat dari bentuk yang salah",
        "Pembaca mampu memeriksa orde pangkat integran dengan benar, lalu memperbaiki kesimpulan yang keliru.",
        [
            "Pangkat pada penyebut dan pengaruh logaritma",
            "Contoh 1/(x ln x)",
            "Pemeriksaan melalui nisbah",
        ],
        "Orde pangkat dibaca dari perilaku integran di ujung, bukan dari pangkat tertinggi yang tertulis. Faktor "
        "logaritma mengubah orde efektifnya.",
        "Pertama tuliskan integrannya dalam bentuk baku, lalu periksa faktor tambahannya, kemudian simpulkan, misalnya "
        "1/(x ln x).",
        "Contoh: 1/(x ln x) berorde satu tetapi integralnya divergen karena logaritma memperlambat peluruhannya. Latihan: "
        "periksa orde 1/(x^{1,5} ln x).",
        "Pembahasan tidak membahas orde efektif secara formal; pengertiannya dipakai secara praktis.",
        "Subbab ini memakai Bab 4 Subbab E dan Bab 7 Subbab C.",
        "Membaca orde dari pangkat tertinggi yang tertulis, sehingga bentuk dengan logaritma dinilai salah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 orde pangkat.",
    ),
    s(
        "Kasus batas: kekeliruan yang tidak tertangkap pemeriksaan nilai",
        "Pembaca mampu mengenali kekeliruan yang lolos dari pemeriksaan nilai, lalu memilih pemeriksaan tambahan.",
        [
            "Kekeliruan pada batas yang menghasilkan nilai mirip",
            "Pemeriksaan status melalui uji",
            "Contoh hasil yang tampak wajar",
        ],
        "Sebagian kekeliruan menghasilkan nilai yang tampak wajar sehingga lolos pemeriksaan kasar. Pemeriksaan status "
        "melalui uji menangkap kekeliruan semacam itu.",
        "Pertama periksa statusnya melalui uji, lalu bandingkan dengan hasil hitung, kemudian telusuri bila berbeda, "
        "misalnya hasil yang tampak wajar.",
        "Contoh: hasil berhingga pada integral yang seharusnya divergen menandakan titik kejanggalan yang terlewat. "
        "Latihan: periksa status ∫₀¹ dx/x sebelum menilainya.",
        "Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini menutup Bab 18 dan menjadi jembatan ke Bab 19.",
        "Menerima hasil karena nilainya tampak wajar, tanpa memeriksa status integralnya lebih dahulu.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 pemeriksaan status.",
    ),
)
