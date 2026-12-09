# -*- coding: utf-8 -*-
"""bab11_c17.py — Bab 17 Buku 11: Rumus Reduksi dan Integrasi Bertahap."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Rumus Reduksi dan Integrasi Bertahap",
    "Bab ini menangani pangkat tinggi melalui pengulangan, bukan dengan menghafal rumus. Rumus reduksi diturunkan "
    "melalui integrasi parsial dan dipakai berulang sampai pangkatnya sederhana.",
    s(
        "Gagasan rumus reduksi",
        "Pembaca mampu menjelaskan gagasan rumus reduksi, lalu menuliskan bentuk umumnya.",
        [
            "Pangkat turun secara berulang",
            "Hubungan Iₙ dengan Iₙ₋₂",
            "Contoh rumus reduksi untuk sinus",
        ],
        "Rumus reduksi menyatakan integral berpangkat n melalui integral berpangkat lebih kecil. Pemakaian berulang "
        "menuntun pangkatnya sampai bentuk dasar.",
        "Pertama tuliskan hubungan antara dua pangkat, lalu pakai berulang, kemudian selesaikan bentuk dasarnya, misalnya "
        "∫sinⁿx dx.",
        "Contoh: ∫sinⁿx dx = −sin^{n−1}x cos x/n + (n − 1)/n ∫sin^{n−2}x dx. Latihan: tuliskan rumus untuk pangkat "
        "empat.",
        "Pembahasan tidak menurunkan rumus secara rinci; penurunannya memakai integrasi parsial Bab 4.",
        "Subbab ini memakai Bab 4 Subbab B dan menjadi dasar bab ini.",
        "Memakai rumus reduksi dengan arah yang salah, sehingga pangkatnya bertambah dan tidak pernah selesai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 rumus reduksi.",
    ),
    s(
        "Menerapkan rumus reduksi sampai selesai",
        "Pembaca mampu menerapkan rumus reduksi berulang sampai pangkatnya menjadi bentuk dasar, lalu menyusun hasil "
        "akhirnya.",
        [
            "Pengulangan sampai pangkat nol atau satu",
            "Penyusunan konstanta pada setiap tahap",
            "Contoh ∫sin⁴x dx melalui reduksi",
        ],
        "Penerapan rumus reduksi menuntut pencatatan konstanta pada setiap tahap. Kesalahan paling sering adalah "
        "kehilangan faktor dari tahap sebelumnya.",
        "Pertama terapkan rumus pada pangkat tertinggi, lalu ulangi, kemudian jumlahkan hasilnya, misalnya sin⁴x.",
        "Contoh: ∫sin⁴x dx diselesaikan dalam dua tahap reduksi sampai pangkat dua. Latihan: kerjakan ∫cos⁵x dx dengan "
        "reduksi.",
        "Pembahasan tidak membahas pangkat yang sangat tinggi; pengulangannya sama dan hasilnya menjadi panjang.",
        "Subbab ini memakai Subbab A dan menjadi penerapan utama.",
        "Menjumlahkan hasil tahap tanpa mengalikan dengan faktor dari tahap sebelumnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 penerapan rumus reduksi.",
    ),
    s(
        "Rumus reduksi untuk bentuk rasional",
        "Pembaca mampu memakai rumus reduksi pada bentuk rasional berpangkat, lalu menghitung integralnya secara "
        "bertahap.",
        [
            "Rumus reduksi untuk 1/(x² + a²)ⁿ",
            "Penurunan pangkat penyebut",
            "Contoh ∫dx/(x² + 1)²",
        ],
        "Bentuk rasional berpangkat juga memiliki rumus reduksi. Setiap penerapan menurunkan pangkat penyebut dan "
        "menyisakan suku yang lebih sederhana.",
        "Pertama terapkan rumus pada pangkat tertinggi, lalu hitung suku sisanya, kemudian jumlahkan, misalnya "
        "1/(x² + 1)².",
        "Contoh: ∫dx/(x² + 1)² = x/(2(x² + 1)) + ½ arctan x + C. Latihan: kerjakan ∫dx/(x² + 4)².",
        "Pembahasan tidak membahas penurunan rumusnya; penurunan itu memakai integrasi parsial dan identitas aljabar.",
        "Subbab ini memakai Subbab A dan Bab 9 Subbab C.",
        "Menurunkan pangkat tanpa menyesuaikan koefisien rumusnya, sehingga hasilnya tidak sesuai.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 rumus reduksi rasional.",
    ),
    s(
        "Pengulangan tanpa rumus: integrasi parsial bertingkat",
        "Pembaca mampu menyelesaikan pangkat tinggi melalui integrasi parsial berulang, lalu membandingkan efisiensinya "
        "dengan rumus reduksi.",
        [
            "Parsial berulang sebagai jalan alternatif",
            "Perbandingan panjang pekerjaan",
            "Contoh ∫x³ eˣ dx",
        ],
        "Rumus reduksi bukan satu-satunya jalan. Integrasi parsial berulang mencapai hasil yang sama dengan pekerjaan "
        "yang lebih panjang tetapi tanpa hafalan.",
        "Pertama pilih bagian yang diturunkan, lalu ulangi sampai bagian itu hilang, kemudian jumlahkan, misalnya "
        "x³ eˣ.",
        "Contoh: ∫x³ eˣ dx memerlukan tiga tahap parsial sampai x³ habis diturunkan. Latihan: kerjakan ∫x² sin x dx.",
        "Pembahasan tidak membahas pemendekan melalui tabel parsial; cara itu hanya alat bantu menghitung.",
        "Subbab ini memakai Subbab A dan Bab 4 Subbab C.",
        "Memilih bagian yang diintegrasikan sebagai bagian yang diturunkan, sehingga pangkatnya tidak pernah habis.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.1 parsial berulang.",
    ),
    s(
        "Kasus batas: pengulangan yang tidak berhenti",
        "Pembaca mampu mengenali pengulangan yang tidak berhenti, lalu memilih jalan penyelesaian yang berhingga.",
        [
            "Parsial pada eˣ sin x sebagai bentuk siklik",
            "Bedanya dengan pengulangan tak berhingga",
            "Pilihan: bentuk siklik atau rumus reduksi",
        ],
        "Tidak semua pengulangan berakhir dengan habisnya sebuah bagian. Pada bentuk siklik, pengulangan berhenti karena "
        "integran aslinya muncul kembali, bukan karena pangkatnya habis.",
        "Pertama periksa apakah bagian yang diturunkan akan habis, lalu kenali bentuk siklik, kemudian selesaikan secara "
        "aljabar, misalnya eˣ sin x.",
        "Contoh: eˣ sin x tidak pernah habis diturunkan, tetapi muncul kembali sehingga dapat diselesaikan secara "
        "aljabar. Latihan: tentukan jenis pengulangan pada x² eˣ.",
        "Pembahasan tidak membahas deret tak berhingga; bentuk itu menjadi bahan Buku 32.",
        "Subbab ini menutup Bab 17 dan menjadi peringatan bagi Bab 19.",
        "Mengulang parsial tanpa batas pada bentuk siklik, sehingga pekerjaan tidak pernah mencapai hasil.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 bentuk siklik.",
    ),
)
