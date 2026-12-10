# -*- coding: utf-8 -*-
"""bab11_c04.py — Bab 4 Buku 11: Integrasi Parsial Berulang dan Bentuk Siklik."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integrasi Parsial Berulang dan Bentuk Siklik",
    "Bab ini menggarap dua keadaan lanjut: bentuk yang memerlukan beberapa kali parsial, dan bentuk yang kembali ke "
    "dirinya sendiri sehingga harus diselesaikan sebagai persamaan.",
    s(
        "Parsial berulang pada pangkat polinomial",
        "Pembaca mampu menerapkan integrasi parsial beberapa kali sampai pangkat polinomialnya habis, lalu menuliskan "
        "hasil lengkapnya.",
        [
            "Setiap kali parsial menurunkan pangkat polinomial sebanyak satu",
            "Pemeriksaan jumlah langkah",
            "Contoh ∫x² e^x dx",
        ],
        "Polinomial berpangkat n memerlukan n kali parsial agar pangkatnya habis. Setiap langkah menurunkan pangkat satu "
        "dan menambah satu suku pada hasil.",
        "Pertama tetapkan u sebagai polinomialnya, lalu ulangi parsial sampai pangkatnya nol, kemudian kumpulkan suku, "
        "misalnya x² e^x.",
        "Contoh: ∫x² e^x dx = (x² − 2x + 2)e^x + C. Latihan: kerjakan ∫x³ e^x dx.",
        "Pembahasan tidak membahas rumus tabel parsial berulang; pola langkah sudah cukup untuk kasus buku ini.",
        "Subbab ini memakai Bab 3 Subbab B dan menjadi penerapan berulang.",
        "Berhenti setelah satu kali parsial pada polinomial berpangkat dua, sehingga integral sisanya masih memuat x.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 parsial berulang.",
    ),
    s(
        "Bentuk siklik dan penyelesaian sebagai persamaan",
        "Pembaca mampu menyelesaikan bentuk siklik dengan memindahkan integral ke ruas kiri, lalu membagi dengan "
        "koefisiennya.",
        [
            "Ciri bentuk siklik: integral baru sama dengan integral awal",
            "Penyelesaian sebagai persamaan",
            "Contoh ∫e^x cos x dx",
        ],
        "Pada bentuk siklik, integrasi parsial mengembalikan integral awal. Integral itu diperlakukan sebagai peubah "
        "dalam sebuah persamaan, lalu diselesaikan dengan membagi koefisiennya.",
        "Pertama lakukan parsial dua kali, lalu tuliskan persamaan yang memuat integral awal, kemudian selesaikan, "
        "misalnya e^x cos x.",
        "Contoh: ∫e^x cos x dx = e^x(sin x + cos x)/2 + C. Latihan: kerjakan ∫e^x sin x dx.",
        "Pembahasan tidak membahas bentuk siklik yang memerlukan tiga kali parsial; bentuk itu diselesaikan dengan pola "
        "yang sama.",
        "Subbab ini memakai Bab 3 Subbab E dan menjadi inti bab ini.",
        "Membuang integral awal dari persamaan karena dianggap sudah selesai, sehingga hasilnya kehilangan separuh "
        "nilainya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.1 bentuk siklik.",
    ),
    s(
        "Bentuk siklik dengan koefisien dan pemeriksaan hasil",
        "Pembaca mampu menyelesaikan bentuk siklik berkoefisien, lalu memeriksa hasilnya melalui penurunan.",
        [
            "Perpindahan suku dengan koefisien",
            "Pembagian dengan koefisien hasil",
            "Contoh ∫e^{2x} sin x dx",
        ],
        "Koefisien pada bentuk siklik muncul dari turunan argumen dan harus dipindahkan dengan benar. Pemeriksaan "
        "penurunan memastikan pembagiannya tepat.",
        "Pertama lakukan dua kali parsial, lalu pindahkan suku ke ruas kiri, kemudian bagi dengan koefisiennya, misalnya "
        "e^{2x} sin x.",
        "Contoh: ∫e^{2x} sin x dx = e^{2x}(2 sin x − cos x)/5 + C. Latihan: kerjakan ∫e^{3x} cos x dx.",
        "Pembahasan tidak membahas bentuk siklik dengan argumen berbeda pada kedua fungsi; bentuk itu jarang dan "
        "diselesaikan dengan pola yang sama.",
        "Subbab ini memakai Subbab B dan menjadi latihan ketelitian.",
        "Lupa membagi dengan koefisien hasil, sehingga turunannya menjadi kelipatan dari integran.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.4 bentuk siklik berkoefisien.",
    ),
    s(
        "Parsial pada bentuk logaritma dan invers trigonometri",
        "Pembaca mampu menerapkan parsial pada integran yang hanya memuat logaritma atau invers trigonometri, lalu "
        "menyelesaikan hasilnya.",
        [
            "dv = dx ketika integran berupa satu fungsi",
            "Hasil yang memuat bentuk rasional",
            "Contoh ∫ln x dx dan ∫arctan x dx",
        ],
        "Integran yang hanya memuat satu fungsi masih dapat diparsialkan dengan mengambil dv = dx. Cara itu mengubah "
        "integran menjadi bentuk rasional yang lebih mudah.",
        "Pertama ambil u sebagai fungsinya dan dv = dx, lalu lakukan parsial, kemudian sederhanakan hasilnya, misalnya "
        "arctan x.",
        "Contoh: ∫arctan x dx = x arctan x − ½ ln(1 + x²) + C. Latihan: kerjakan ∫ln(2x) dx.",
        "Pembahasan tidak membahas bentuk yang memerlukan substitusi lebih dahulu; bentuk itu dibahas pada Bab 14.",
        "Subbab ini memakai Subbab A dan menjadi perluasan pemakaian parsial.",
        "Menganggap integran satu fungsi tidak dapat diparsialkan, sehingga bentuk itu ditinggalkan tanpa alasan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.1 parsial dengan dv = dx.",
    ),
    s(
        "Kasus batas: parsial berulang yang tidak pernah berhenti",
        "Pembaca mampu mengenali bentuk yang tidak berhenti setelah beberapa kali parsial, lalu memilih penyelesaian "
        "berupa persamaan atau penghentian.",
        [
            "Ciri: pangkat atau jenis fungsi tidak berkurang",
            "Pilihan: persamaan siklik atau deret",
            "Contoh ∫x³ sin x dx dan ∫e^{x²} dx",
        ],
        "Sebagian bentuk tidak berhenti setelah beberapa kali parsial karena jenis fungsinya tidak berubah. Pada bentuk "
        "semacam itu, penyelesaian berupa persamaan atau penghentian lebih tepat.",
        "Pertama periksa apakah pangkat berkurang, lalu periksa apakah bentuknya kembali ke awal, kemudian pilih "
        "penyelesaiannya, misalnya x³ sin x.",
        "Contoh: ∫x³ sin x dx berhenti setelah tiga kali parsial, sedangkan ∫e^{x²} dx tidak tertutup. Latihan: tentukan "
        "apakah ∫x² ln x dx berhenti.",
        "Pembahasan tidak membahas penyelesaian melalui deret; bentuk itu menjadi bahan Buku 32.",
        "Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 15.",
        "Mengulang parsial tanpa batas pada bentuk yang tidak tertutup, sehingga pekerjaan tidak pernah selesai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.1 batas parsial "
        "berulang.",
    ),
)
