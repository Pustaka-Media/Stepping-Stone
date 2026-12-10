# -*- coding: utf-8 -*-
"""bab07_c16.py — Bab 16 Buku 07: Turunan Implisit melalui Turunan Parsial."""

from _umum import bab, s

BAB = bab(
    "Turunan Implisit melalui Turunan Parsial",
    "Bab ini memperkenalkan rumus dy/dx = −(Fx/Fy) sebagai jalan pintas untuk persamaan F(x, y) = 0, dengan "
    "mendefinisikan turunan parsial Fx dan Fy secara lokal di bawah syarat F terturunkan secara sinambung dan "
    "Fy tidak nol. Pembuktian penuh rumus itu menjadi milik Buku 16 Bab 10, sehingga di sini rumus diterima "
    "sebagai pratinjau dan dipakai dengan hati-hati.",
    s(
        "Turunan parsial sebagai turunan dengan satu peubah ditahan",
        "Pembaca mampu menghitung Fx dan Fy dari sebuah fungsi dua peubah dengan menahan peubah lainnya, lalu "
        "membedakannya dari turunan biasa.",
        [
            "Pengertian Fx: turunkan terhadap x sambil menahan y",
            "Pengertian Fy: turunkan terhadap y sambil menahan x",
            "Contoh F(x, y) = x² + y² − 25 yang memberi Fx = 2x dan Fy = 2y",
        ],
        "Turunan parsial adalah turunan fungsi dua peubah terhadap satu peubah sementara peubah lain dianggap "
        "tetap. Fx adalah turunan terhadap x, dan Fy adalah turunan terhadap y.",
        "Pertama pilih peubah yang diturunkan, lalu perlakukan peubah lain sebagai tetapan, kemudian turunkan "
        "seperti biasa, misalnya F = x² + y² − 25 memberi Fx = 2x dan Fy = 2y.",
        "Contoh: F(x, y) = x²y + y³ memberi Fx = 2xy dan Fy = x² + 3y², sehingga di titik (1, 2) nilainya "
        "Fx = 4 dan Fy = 13. Latihan: hitung Fx dan Fy dari F(x, y) = x³y² − y.",
        "Pembahasan hanya memakai turunan parsial sebagai alat hitung; definisi formal, sifat, dan "
        "pembuktiannya menjadi isi Buku 16 Bab 10 dan tidak diulang di sini.",
        "Subbab ini memakai aturan turunan Buku 04 dan menjadi dasar Subbab B sampai E.",
        "Menurunkan terhadap x tetapi tetap menyertakan faktor dy/dx, sehingga hasilnya bukan turunan parsial "
        "melainkan turunan total.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan "
        "parsial tingkat pertama.",
    ),
    s(
        "Rumus dy/dx = −Fx/Fy dan syaratnya",
        "Pembaca mampu memakai rumus dy/dx = −Fx/Fy pada persamaan F(x, y) = 0, lalu memeriksa bahwa syarat "
        "Fy ≠ 0 terpenuhi sebelum rumus dipakai.",
        [
            "Bentuk rumus dan letak tanda negatifnya",
            "Syarat Fy ≠ 0 sebagai syarat keberlakuan",
            "Contoh x² + y² = 25 yang memberi dy/dx = −x/y",
        ],
        "Rumus turunan implisit melalui turunan parsial adalah dy/dx = −Fx/Fy untuk persamaan F(x, y) = 0. "
        "Rumus ini hanya berlaku bila Fy tidak nol, yaitu ketika kurvanya tidak bergaris singgung tegak.",
        "Pertama susun F sebagai selisih kedua ruas, lalu hitung Fx dan Fy, kemudian periksa Fy ≠ 0 dan "
        "hitung hasilnya, misalnya F = x² + y² − 25 memberi dy/dx = −2x/2y = −x/y.",
        "Contoh: pada x² + y² = 25 rumus memberi −x/y sehingga di titik (3, 4) nilainya −0,75, sama dengan "
        "hasil penurunan langsung. Latihan: pakai rumus itu pada x³ + y³ = 9 di titik (2, 1).",
        "Pembuktian penuh rumus ini, termasuk alasan tanda negatifnya, berada pada Buku 16 Bab 10; di sini "
        "rumus diterima dan dipakai dengan syarat yang sudah disebut.",
        "Subbab ini memakai Subbab A dan menjadi pemeriksa cepat bagi Bab 1 sampai Bab 5.",
        "Menghilangkan tanda negatif pada rumus, sehingga tanda kemiringan selalu berlawanan dengan yang "
        "sebenarnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 rumus turunan implisit melalui turunan "
        "parsial.",
    ),
    s(
        "Membandingkan hasil dengan penurunan langsung",
        "Pembaca mampu membandingkan hasil rumus turunan parsial dengan hasil penurunan langsung, lalu "
        "menjelaskan mengapa keduanya harus sama.",
        [
            "Perbandingan bentuk hasil pada dua persamaan berbeda",
            "Alasan kesamaan: keduanya menurunkan relasi yang sama",
            "Contoh perbandingan pada x²y + y³ = 8",
        ],
        "Kesamaan hasil adalah keadaan ketika rumus turunan parsial dan penurunan langsung memberi bentuk yang "
        "sama setelah penyederhanaan. Kesamaan itu harus terjadi karena keduanya menurunkan relasi yang sama.",
        "Pertama hitung dengan penurunan langsung, lalu hitung dengan rumus Fx dan Fy, kemudian bandingkan "
        "bentuknya, misalnya x²y + y³ = 8 memberi −2xy/(x² + 3y²) pada kedua cara.",
        "Contoh: pada x²y + y³ = 8 penurunan langsung dan rumus turunan parsial sama-sama memberi "
        "−2xy/(x² + 3y²). Latihan: bandingkan kedua cara pada x² + xy = 6.",
        "Pembahasan tidak membahas keadaan ketika kedua hasil tampak berbeda karena belum disederhanakan; "
        "perbandingan dilakukan setelah penyederhanaan.",
        "Subbab ini memakai hasil Bab 5 Subbab D dan menjadi jembatan ke Bab 17.",
        "Menyimpulkan rumus turunan parsial salah karena bentuknya berbeda, padahal perbedaannya hanya pada "
        "penyederhanaan yang belum dilakukan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.7 perbandingan dua cara turunan "
        "implisit.",
    ),
    s(
        "Rumus turunan parsial untuk turunan kedua",
        "Pembaca mampu memakai turunan parsial untuk memeriksa hasil turunan kedua secara cepat, lalu "
        "menjelaskan batas pemakaiannya.",
        [
            "Pemeriksaan tanda turunan kedua melalui Fx, Fy, dan turunan lanjutnya",
            "Batas pemakaian: hanya sebagai pemeriksaan, bukan pengganti penurunan penuh",
            "Contoh pemeriksaan pada x² + y² = 25",
        ],
        "Pemeriksaan turunan kedua melalui turunan parsial adalah cara memastikan tanda d²y/dx² tanpa menurunkan "
        "seluruh bentuk. Caranya memakai turunan parsial orde kedua dari F dan hasil dy/dx.",
        "Pertama hitung Fx, Fy, dan turunan parsial orde kedua yang diperlukan, lalu susun tanda d²y/dx², "
        "kemudian bandingkan dengan hasil penurunan penuh, misalnya x² + y² = 25 memberi tanda negatif pada "
        "cabang atas.",
        "Contoh: pada x² + y² = 25 di titik (3, 4) pemeriksaan itu memberi tanda negatif, sesuai dengan "
        "y″ = −25/64. Latihan: periksa tanda turunan kedua x²y + y³ = 8 di titik (1, 2).",
        "Pembahasan tidak menurunkan rumus turunan kedua secara penuh melalui turunan parsial; yang dipakai "
        "hanya pemeriksaan tanda, dan penurunannya menjadi bahan Buku 16.",
        "Subbab ini memakai Bab 4 Subbab D dan menjadi alat pemeriksaan Bab 21.",
        "Memakai pemeriksaan tanda sebagai nilai turunan kedua, sehingga angkanya tidak pernah cocok dengan "
        "hasil penurunan penuh.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 pemeriksaan "
        "turunan kedua melalui turunan parsial.",
    ),
    s(
        "Kasus batas: Fy = 0 dan hubungannya dengan garis singgung tegak",
        "Pembaca mampu menunjukkan bahwa rumus turunan parsial gagal ketika Fy = 0, lalu menghubungkan keadaan "
        "itu dengan garis singgung tegak.",
        [
            "Penyebut Fy = 0 yang membuat rumus tidak terdefinisi",
            "Hubungan Fy = 0 dengan garis singgung tegak pada kurva",
            "Contoh x² + y² = 25 di titik (0, ±5)",
        ],
        "Keadaan Fy = 0 menandakan bahwa rumus turunan parsial tidak dapat dipakai. Secara geometri keadaan "
        "itu berpadanan dengan garis singgung tegak, sehingga kemiringannya memang tidak berhingga.",
        "Pertama hitung Fy, lalu cari titik pada kurva yang membuatnya nol, kemudian tetapkan bahwa di titik "
        "itu garis singgungnya tegak, misalnya x² + y² = 25 memberi Fy = 2y yang nol di y = 0.",
        "Contoh: pada x² + y² = 25 titik (0, 5) dan (0, −5) membuat Fy = 0 sehingga rumus gagal dan garis "
        "singgungnya tegak. Latihan: cari titik dengan Fy = 0 pada x² + 4y² = 16.",
        "Pembahasan tidak membahas keadaan Fx = Fy = 0 yang menandakan titik singular; keadaan itu sudah "
        "dibahas pada Bab 6 dan tidak diulang.",
        "Subbab ini menutup Bab 16 dan menyambung Bab 3 Subbab A dengan Bab 6.",
        "Memakai rumus meskipun Fy = 0, sehingga hasilnya berupa pembagian oleh nol yang ditulis sebagai "
        "bilangan biasa.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.2 keadaan ketika Fy nol.",
    ),
)
