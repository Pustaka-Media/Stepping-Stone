# -*- coding: utf-8 -*-
"""bab01_c01.py — Bab 1 Buku 01: Sistem bilangan real dan garis bilangan."""

from _umum import bab, s

BAB = bab(
    "Sistem bilangan real dan garis bilangan",
    "Bab ini menata ulang pengertian bilangan yang sudah dipakai pembaca sejak sekolah dengan "
    "menegaskan hierarki ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ dan menempatkan garis bilangan sebagai alat baca nilai, "
    "urutan, dan jarak antar titik, sehingga pembaca mampu mengklasifikasikan sebuah bilangan ke "
    "himpunan terkecil yang memuatnya, menuliskan ruas garis dalam notasi interval, dan membaca "
    "jarak langsung dari gambarnya, dengan ℝ diterima secara intuitif sebagai garis tanpa celah "
    "sedangkan aksioma lapangan, pembuktian kelengkapan, dan pembuktian kerapatan ℚ pada ℝ tidak "
    "dikerjakan di sini karena menjadi milik Buku 39 Bab 1 sampai Bab 2.",
    s(
        "Hierarki himpunan bilangan dan keanggotaannya",
        "Pembaca dapat menempatkan sebuah bilangan pada himpunan terkecil yang memuatnya serta "
        "menjelaskan alasan rantai keanggotaan ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ.",
        [
            "Anggota dan bukan anggota ℕ, ℤ, ℚ, dan ℝ",
            "Letak nol dan bilangan negatif",
            "Contoh irasional √2 dan π",
            "Alasan setiap bilangan asli sekaligus bulat, rasional, dan real",
        ],
        "Bilangan asli ℕ adalah bilangan cacah positif 1, 2, 3, dan seterusnya; bilangan bulat ℤ "
        "menambahkan nol serta lawan negatif; bilangan rasional ℚ adalah hasil bagi dua bilangan "
        "bulat dengan penyebut tak nol; bilangan real ℝ memuat seluruh titik pada garis bilangan. ℕ, "
        "ℤ, ℚ, ℝ untuk himpunan bilangan; ∈ untuk keanggotaan; ⊂ untuk himpunan bagian sejati; √2 dan "
        "π sebagai contoh anggota ℝ yang bukan anggota ℚ.",
        "Uji berjenjang: bila x dapat ditulis p/q dengan p, q ∈ ℤ dan q ≠ 0 maka x ∈ ℚ; bila tidak "
        "dapat, x irasional; kedua jenis itu tetap anggota ℝ.",
        "Contoh: Klasifikasikan −7, 0, 3/4, 0,3 berulang, √5, dan π: didapat −7 ∈ ℤ, sedangkan 3/4 "
        "dan 0,3 berulang ∈ ℚ karena 0,3 berulang sama dengan 1/3, sementara √5 dan π ∈ ℝ tetapi "
        "bukan ℚ. Latihan: klasifikasikan 0,5; −3; √7; dan 0 ke himpunan terkecil yang memuatnya.",
        "Klasifikasi berjenjang disertai alasan satu kalimat per tingkat, tanpa pembuktian formal "
        "ketidakrasionalan √2 yang menjadi wewenang Buku 39. Pembicaraan dibatasi pada bilangan real "
        "satu dimensi; bilangan kompleks belum diperkenalkan di bab ini dan baru muncul sebagai akar "
        "polinomial pada Bab 6.",
        "Bab 2 buku ini memakai garis bilangan untuk menafsirkan jarak dua titik, dan penafsiran "
        "pemetaan sebagai kurva bidang dibahas di Buku 02 Bab 1.",
        "Menganggap ℚ dan ℝ himpunan yang sama sehingga √2 dikira rasional; menyebut nol bukan "
        "bilangan bulat; menulis rantai keanggotaan secara terbalik menjadi ℝ ⊂ ℚ.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "hierarki himpunan bilangan.",
    ),
    s(
        "Korespondensi bilangan dan titik serta kerapatan ℚ pada ℝ",
        "Pembaca memahami bahwa setiap bilangan real berkorespondensi dengan tepat satu titik pada "
        "garis dan setiap titik mewakili tepat satu bilangan real.",
        [
            "Korespondensi satu-satu bilangan dan titik",
            "Kerapatan ℚ yaitu di antara dua rasional selalu ada rasional lain",
            "Perbedaan rapat dan penuh saat menilai ada tidaknya celah",
        ],
        "Korespondensi satu-satu adalah pemasangan tepat satu antara anggota dua himpunan. Himpunan "
        "disebut rapat pada garis bila di antara dua anggotanya selalu ditemukan anggota lain dari "
        "himpunan yang sama. a dan b untuk dua bilangan dengan a < b; (a + b)/2 untuk titik tengah; ℚ "
        "dan ℝ sebagai dua himpunan yang dibandingkan tingkat kerapatannya.",
        "Ambil a < b di ℚ, maka m = (a + b)/2 memenuhi a < m < b dan m ∈ ℚ; pengulangan tanpa batas "
        "menunjukkan tidak ada dua rasional yang bersebelahan.",
        "Contoh: Antara 1/2 dan 3/5 terdapat m = (1/2 + 3/5)/2 = 11/20 = 0,55, lalu antara 11/20 dan "
        "3/5 ada 23/40 = 0,575, sehingga penyisipan rasional baru tidak pernah berhenti. Latihan: "
        "tentukan bilangan rasional di antara 1/3 dan 1/2 dengan titik tengahnya.",
        "Penjelasan intuitif dengan konstruksi titik tengah (a + b)/2 sebagai alasan kerapatan ℚ, "
        "tanpa topologi maupun barisan Cauchy. Garis dianggap membentang tak terbatas ke dua arah dan "
        "setiap titiknya berkoordinat real; klaim ℝ tanpa celah diterima secara intuitif dan bukan "
        "dibuktikan secara formal di buku ini.",
        "Bab 3 buku ini memakai garis bilangan yang terpartisi oleh pembuat nol, sedangkan landasan "
        "barisan dan kelengkapan real dibahas di Buku 29 Bab 3.",
        "Menyimpulkan kerapatan ℚ berarti ℚ menutupi seluruh garis, padahal titik √2 tidak pernah "
        "dicapai rasional mana pun berapa pun rapatnya penyisipan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "hierarki himpunan bilangan.",
    ),
    s(
        "Notasi interval dan penerjemahan pertidaksamaan",
        "Pembaca dapat menerjemahkan pertidaksamaan menjadi notasi interval, membedakan kurung buka "
        "dari kurung tutup, serta menggambarkannya pada garis bilangan.",
        [
            "Interval buka (a, b), tutup [a, b], dan setengah buka [a, b) maupun (a, b]",
            "Ruas tak terbatas (a, ∞) dan (−∞, b]",
            "Gabungan serta irisan dua interval",
        ],
        "Interval adalah himpunan bilangan real yang memuat semua nilai di antara dua ujungnya. Ujung "
        "yang ikut menjadi anggota ditandai kurung siku, sedangkan ujung yang tidak ikut ditandai "
        "kurung lengkung. (a, b), [a, b], [a, b), dan (a, b) untuk ruas terbatas; ∞ serta −∞ selalu "
        "berkabung lengkung; ∪ untuk gabungan dan ∩ untuk irisan.",
        "A ≤ x < b ditulis [a, b); x > a ditulis (a, ∞); irisan [1, 5] ∩ (3, 8] menghasilkan (3, 5]; "
        "gabungan [1, 5] ∪ (3, 8] menghasilkan [1, 8].",
        "Contoh: Himpunan penyelesaian −2 < x ≤ 7 ditulis (−2, 7] dan digambar sebagai bulatan kosong "
        "di −2, bulatan penuh di 7, serta ruas penghubung di antaranya. Latihan: tuliskan himpunan 1 "
        "≤ x < 6 dalam notasi interval dan gambarkan pada garis bilangan.",
        "Konversi dua arah antara pertidaksamaan, notasi interval, dan gambar ruas garis, termasuk "
        "alasan ∞ selalu dipasangi kurung lengkung. ∞ bukan bilangan real sehingga tidak pernah "
        "menjadi ujung tertutup; notasi interval hanya mewakili himpunan berbentuk satu ruas atau "
        "gabungan beberapa ruas.",
        "Bab 2 buku ini memakai notasi interval untuk menyatakan solusi pertidaksamaan nilai mutlak, "
        "dan penulisan domain fungsi memakainya kembali di Buku 03 Bab 3.",
        "Menulis [−2, ∞] dengan kurung siku pada ∞; tertukar antara (a, b) dan [a, b] saat ujungnya "
        "ikut menjadi anggota; mengira irisan dua interval selalu lebih panjang daripada gabungannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "hierarki himpunan bilangan.",
    ),
    s(
        "Garis tanpa celah sebagai kebutuhan intuitif menuju limit",
        "Pembaca memahami mengapa sifat garis real yang tanpa celah menjadi jaminan intuitif bahwa "
        "proses penyempitan nilai akan sampai pada satu nilai tujuan.",
        [
            "Penyekatan √2 oleh rasional 7/5 dan 3/2",
            "Gagasan penyempitan interval berulang yang menunjuk satu titik",
            "Kaitan sifat itu dengan kebutuhan konsep limit",
        ],
        "Celah adalah titik pada garis yang tidak ditempati bilangan dari himpunan yang sedang "
        "dipakai. Penyempitan interval adalah proses memperkecil ruas yang memuat nilai sasaran "
        "secara berulang. √2 sebagai titik sasaran; 7/5 dan 3/2 sebagai pengapit rasional; [7/5, 3/2] "
        "sebagai interval penyekat yang diperkecil pada setiap langkah.",
        "Perkecil interval memakai rasional tengah: (7/5 + 3/2)/2 = 29/20, lalu bandingkan dengan √2 "
        "melalui kuadratnya, yaitu (29/20)² = 841/400 = 2,1025 > 2 sehingga √2 < 29/20.",
        "Contoh: Karena (7/5)² = 49/25 = 1,96 < 2 dan (3/2)² = 9/4 = 2,25 > 2, maka √2 terletak di "
        "[7/5, 3/2]; tidak ada rasional yang tepat mengisi titik itu, tetapi titiknya tetap ada pada "
        "garis. Latihan: apit √5 dengan dua bilangan rasional berpenyebut 10, lalu periksa "
        "kuadratnya.",
        "Penjelasan intuitif berbasis contoh numerik penyempitan interval; tanpa definisi supremum, "
        "aksioma kelengkapan, maupun bukti eksistensi akar. Kelengkapan ℝ dipakai sebagai keyakinan "
        "intuitif bahwa setiap penyempitan bersarang menunjuk tepat satu titik; pembuktian formalnya "
        "berada di luar buku ini.",
        "Bab 23 buku ini memakai penyempitan hasil bagi beda hingga sebagai jembatan ke turunan, dan "
        "definisi limit yang memperketat intuisi ini milik Buku 03 Bab 2.",
        "Menyimpulkan √2 tidak ada karena tidak dapat ditulis sebagai pecahan; mengira contoh "
        "penyempitan interval sudah merupakan bukti formal keberadaan nilai limit.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "hierarki himpunan bilangan.",
    ),
    s(
        "Kasus batas: galat menganggap ℚ sama dengan ℝ dan √(x²) sama dengan x",
        "Pembaca mengenali dua galat klasifikasi yang paling sering muncul, yaitu menyamakan ℚ dengan "
        "ℝ serta melepas nilai mutlak dari bentuk √(x²).",
        [
            "Diagnosis √2 dan π sebagai titik yang hilang dari ℚ",
            "Identitas √(x²) = |x| dengan kasus x negatif",
            "Akibat galat pada penyederhanaan akar dan penyelesaian persamaan",
        ],
        "Nilai mutlak |x| adalah jarak x dari nol, bernilai x bila x ≥ 0 dan bernilai −x bila x < 0. "
        "Galat klasifikasi adalah kesalahan menempatkan bilangan pada himpunan yang tidak memuatnya. "
        "√(x²) = |x| untuk setiap x ∈ ℝ; syarat x < 0 sebagai kasus pembeda; pernyataan ℚ ⊂ ℝ "
        "sekaligus ℚ ≠ ℝ.",
        "Periksa tanda x sebelum melepas akar: √((−3)²) = √9 = 3 = |−3| dan bukan −3; hanya bila x "
        "dipastikan ≥ 0 barulah √(x²) = x.",
        "Contoh: Persamaan √(x²) = −5 tidak memiliki solusi karena ruas kiri selalu ≥ 0; bila nilai "
        "mutlak dilepas begitu saja menjadi x = −5, muncul solusi palsu yang tidak memenuhi persamaan "
        "asal. Latihan: jelaskan mengapa √(x²) = −x keliru untuk x = 4.",
        "Penyajian contoh salah, penjelasan sebab galat, lalu perbaikan langkah yang benar; tanpa "
        "pembuktian formal ketidakrasionalan bilangan. Pemeriksaan tanda wajib setiap kali akar "
        "kuadrat muncul dari ekspresi yang tandanya belum diketahui; bila x dijamin nonnegatif, tanda "
        "nilai mutlak boleh dilepas.",
        "Bab 4 buku ini mengulang syarat tanda saat menyederhanakan radikal dan Bab 18 buku ini "
        "menulis ulang |x| sebagai fungsi sepotong, sedangkan sifat |x| pada grafik dibahas di Buku "
        "02 Bab 13.",
        "Menulis √(x²) = x tanpa syarat tanda; menyebut ℚ dan ℝ secara bergantian; menyimpulkan "
        "persamaan √(x²) = −5 berakar x = −5.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "hierarki himpunan bilangan.",
    ),
)
