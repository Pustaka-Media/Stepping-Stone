# -*- coding: utf-8 -*-
"""bab03_c04.py — Bab 4 Buku 03: Teknik pembuktian limit dan penolakannya."""

from _umum import bab, s

BAB = bab(
    "Teknik pembuktian limit dan penolakannya",
    "Satu klaim limit dikerjakan dari dua arah, yaitu menyusun bukti epsilon-delta dengan "
    "penaksiran berjenjang, dan menolak klaim dengan menunjukkan dua himpunan pendekatan yang "
    "menghasilkan nilai berbeda, dan pembaca mampu membatasi delta lebih dulu agar faktor pengali "
    "terkendali, memilih angka pembulatan yang tidak merusak ketaksamaan akhir, serta merumuskan "
    "penolakan limit tanpa bergantung pada tabel yang terlalu jarang, dan fungsi dua peubah dan "
    "perambatan galat pembulatan tidak dibahas di bab ini.",
    s(
        "Klaim yang didukung tabel dan kewajiban pembuktian dua arah",
        "Menegaskan bahwa sebuah klaim limit baru sah bila dibuktikan dari definisi dan bukan hanya "
        "didukung tabel, sehingga kewajiban berjalan dua arah antara dugaan dan bukti",
        [
            "Struktur bukti dari definisi",
            "Kewajiban menunjukkan delta untuk epsilon sebarang",
            "Perbedaan antara dukungan numerik dengan pembuktian yang sah",
        ],
        "Bukti dari definisi adalah argumen yang memulai dari epsilon sebarang lalu menghasilkan "
        "delta yang menjamin implikasi jarak, sedangkan dukungan numerik hanyalah pemeriksa yang "
        "tidak menggantikan argumen itu. klaimnya ditulis lim x → a f(x) = L; buktinya dimulai dengan "
        "ambil ε > 0 lalu diakhiri dengan δ = φ(ε) sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε.",
        "Pertama ambil ε > 0, lalu untuk f(x) = 2x + 3 di a = 1 tulis |f(x) − 5| = 2|x − 1| dan pilih "
        "δ = ε/2, kemudian untuk g(x) = x² di a = 2 batasi δ ≤ 1 sehingga |x + 2| ≤ 5 dan pilih δ = "
        "min(1; ε/5), selanjutnya uji keduanya pada ε = 0,1 dan simpulkan buktinya selesai",
        "Contoh: Contoh pertama membuktikan limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk "
        "semua x real dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05 dan x = 1,04 menghasilkan "
        "selisih 0,08; contoh kedua membuktikan limit g(x) = x² menuju 4 di a = 2 yang berlaku untuk "
        "x pada selang [1; 3] dengan δ = 0,02 sehingga x = 2,019 menghasilkan selisih 0,076361. "
        "Latihan: buktikan lim x→1 (4x + 3) = 7 dan tuliskan pilihan delta-nya.",
        "Dua bukti lengkap ditulis untuk fungsi linear dan fungsi kuadratik, sedangkan keabsahan "
        "logis definisi yang bersandar pada kelengkapan bilangan real tidak diturunkan di subbab ini. "
        "Fungsi yang dibuktikan elementer dengan koefisien konstanta, sedangkan keabsahan logis "
        "definisi epsilon-delta tidak dibahas di sini karena tuntas di: Buku 39 Bab 3.",
        "Bab 2 buku ini menyediakan rumus delta untuk kedua fungsi itu, sedangkan tafsir "
        "pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2",
        "Menyebut tabel numerik sebagai bukti padahal tabel hanya memeriksa beberapa epsilon; "
        "menuliskan delta sebelum mengambil epsilon sehingga urutan kuantornya terbalik; mengklaim "
        "sebuah limit tanpa pernah menyatakan delta secara eksplisit",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.",
    ),
    s(
        "Penaksiran berjenjang dengan pembatasan delta lebih dulu",
        "Menyusun urutan penaksiran yang tidak melingkar, yaitu membatasi delta lebih dulu agar "
        "koefisiennya terkendali baru kemudian menyesuaikan sisanya dengan epsilon",
        [
            "Pembatasan awal pada delta",
            "Penaksiran faktor yang bergantung pada x",
            "Pemilihan angka pembulatan yang tidak merusak ketaksamaan akhir",
        ],
        "Urutan pengendalian adalah susunan langkah yang menetapkan batas tetap bagi faktor yang "
        "berubah-ubah sebelum delta disesuaikan pada epsilon, sehingga tidak ada langkah yang memakai "
        "kesimpulan yang belum diperoleh. pembatasan awalnya ditulis δ ≤ 1; faktor terkendalinya "
        "ditulis |x + 2| ≤ 5; penyesuaian akhirnya ditulis δ = min(1; ε/5).",
        "Pertama tetapkan δ ≤ 1 sehingga 1 < x < 3, lalu dari 1 < x < 3 peroleh 1 < x² < 9 sehingga "
        "−4 < x² − 4 < 5 dan karenanya |x² − 4| < 5, kemudian tulis |x² − 4| = |x + 2||x − 2| dengan "
        "|x + 2| < 5 sehingga |x² − 4| < 5|x − 2|, selanjutnya paksa 5|x − 2| < ε dengan δ = ε/5, dan "
        "simpulkan δ = min(1; ε/5) yang pada ε = 0,1 memberi 0,02 lalu pada ε = 4 memberi 0,8 dan "
        "pada ε = 10 memberi 1",
        "Contoh: Contoh pertama memakai δ = min(1; ε/5) dengan ε = 0,1 yang berlaku untuk x pada "
        "selang [1; 3] sehingga δ = 0,02 dan x = 2,019 menghasilkan selisih 0,076361; contoh kedua "
        "memakai ε = 10 pada selang yang sama sehingga δ = 1 dan pembatasannya yang bekerja, bukan "
        "ε/5 = 2. Latihan: tunjukkan dengan epsilon-delta bahwa lim x→0 x² = 0.",
        "Urutan pengendalian diperagakan pada tiga nilai epsilon, sedangkan teori perambatan galat "
        "pada perhitungan numerik tidak diturunkan di subbab ini. Fungsi yang ditaksir berupa "
        "polinomial berderajat dua pada selang terbatas, sedangkan perambatan galat pembulatan tidak "
        "dibahas di sini karena tuntas di: Buku 33.",
        "Subbab A di bab ini menuntut bukti yang sah, sedangkan penentuan wilayah tempat sebuah "
        "faktor bernilai positif dikerjakan di Buku 01 Bab 3",
        "Memakai δ = ε/5 tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 kehilangan dasarnya; "
        "membulatkan delta ke atas sehingga ketaksamaan akhirnya justru terlampaui; menyusun "
        "penaksiran yang melingkar karena memakai kesimpulan yang belum diperoleh",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.",
    ),
    s(
        "Penolakan limit melalui dua himpunan pendekatan bernilai berbeda",
        "Memakai dua himpunan pendekatan argumen yang sama-sama menuju satu titik tetapi memberi "
        "nilai fungsi berbeda sebagai alat penolak klaim limit yang paling langsung",
        [
            "Pemilihan dua himpunan pendekatan argumen",
            "Perhitungan nilai fungsi pada tiap himpunan pendekatan",
            "Kesimpulan bahwa limitnya tidak ada karena nilainya tidak tunggal",
        ],
        "Himpunan pendekatan adalah kumpulan nilai x yang menuju titik a, dan penolakan dua himpunan "
        "pendekatan sah karena sebuah limit menuntut nilai yang sama pada setiap himpunan pendekatan "
        "yang menuju a. himpunan pendekatan pertama x = 1/(2πk) dengan k bilangan bulat positif; "
        "himpunan pendekatan kedua x = 1/(π/2 + 2πk); fungsi yang diuji adalah sin(1/x).",
        "Pertama ambil himpunan pendekatan x = 1/(2πk) sehingga 1/x = 2πk dan sin(1/x) = 0 untuk k = "
        "1 lalu 2 lalu 3 dengan x = 0,159155 lalu 0,079577 lalu 0,053052, kemudian ambil himpunan "
        "pendekatan x = 1/(π/2 + 2πk) sehingga sin(1/x) = 1 untuk k = 1 lalu 2 lalu 3 dengan x = "
        "0,127324 lalu 0,070736 lalu 0,048971, selanjutnya simpulkan 0 ≠ 1 sehingga limitnya tidak "
        "ada",
        "Contoh: Contoh pertama memakai himpunan pendekatan x = 1/(2πk) dengan k = 1 yang berlaku "
        "untuk x > 0 sehingga x = 0,159155 dan sin(1/x) = 0; contoh kedua memakai himpunan pendekatan "
        "x = 1/(π/2 + 2πk) dengan k = 1 yang berlaku untuk x > 0 sehingga x = 0,127324 dan sin(1/x) = "
        "1. Latihan: tunjukkan dengan dua barisan nilai bahwa lim x→0 sin(1/x) tidak ada.",
        "Penolakan dikerjakan pada fungsi sinus dari kebalikan x, sedangkan penolakan limit fungsi "
        "dua peubah lewat pendekatan berupa kurva tidak dikerjakan di subbab ini, dan kriteria "
        "barisan untuk menolak limit tidak dibuktikan di buku ini karena menjadi milik Buku 29 serta "
        "Buku 39. Seluruh sudut diukur dalam radian dan k berupa bilangan bulat positif, sedangkan "
        "penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dibahas di sini karena "
        "tuntas di: Buku 15.",
        "Bab 3 buku ini menetapkan syarat kesamaan dua sisinya, sedangkan ukuran radian dan hubungan "
        "2π = 360° dijelaskan di Buku 01 Bab 15",
        "Memilih dua himpunan pendekatan yang memberi nilai sama lalu menyimpulkan limitnya ada; "
        "memakai himpunan pendekatan yang tidak benar-benar menuju titik yang sedang diuji; "
        "menuliskan penolakan tanpa menghitung nilai fungsi pada tiap himpunan pendekatan",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.",
    ),
    s(
        "Pengujian dugaan pada masukan yang ekstrem",
        "Membiasakan pengujian dugaan limit pada nilai masukan yang ekstrem, baik yang membesar tanpa "
        "batas maupun yang mengecil tanpa batas, sebelum sebuah klaim diajukan",
        [
            "Pemilihan masukan ekstrem pada dua arah",
            "Pembacaan kecenderungan nilainya",
            "Pengenalan tanda bahwa yang terjadi bukanlah limit berhingga",
        ],
        "Nilai ekstrem adalah masukan yang jauh dari titik uji dalam arti besarnya, dan kecenderungan "
        "tanpa batas adalah keadaan ketika nilai fungsi terus membesar atau terus mengecil tanpa "
        "mendekati satu bilangan. tan x diuji pada x yang mendekati π/2 ≈ 1,570796; eˣ diuji pada x "
        "negatif yang besarnya bertambah; keduanya disajikan sebagai tabel nilai dan notasi ilmiah "
        "memakai ·10^ dan notasi ilmiah memakai ·10^.",
        "Pertama uji tan x pada x = 1,5 lalu 1,57 lalu 1,5707 lalu 1,57079 yang memberi 14,101 lalu "
        "1255,766 lalu 10381,327 lalu 158057,913, kemudian uji eˣ pada x = −5 lalu −10 lalu −20 yang "
        "memberi 6,738·10⁻³ lalu 4,540·10⁻⁵ lalu 2,061·10⁻⁹, selanjutnya simpulkan arah "
        "kecenderungannya",
        "Contoh: Contoh pertama memakai tan x yang berlaku untuk x pada selang (0; π/2) dengan x = "
        "1,57 memberi 1255,766 dan x = 1,5707 memberi 10381,327; contoh kedua memakai eˣ yang berlaku "
        "untuk semua x real dengan x = −10 memberi 4,540·10⁻⁵ dan x = −20 memberi 2,061·10⁻⁹. "
        "Latihan: buktikan lim x→2 (x² − 4)/(x − 2) = 4 dengan memakai penyederhanaan lebih dahulu.",
        "Dua fungsi diuji pada tiga masukan ekstrem masing-masing, sedangkan kepastian bahwa nilai "
        "yang membesar tanpa batas bukan sebuah limit diberikan oleh bahasan perilaku tak hingga yang "
        "didefinisikan pada Bab 12 buku ini. Fungsi yang diuji elementer dan seluruh sudut diukur "
        "dalam radian, sedangkan penentuan asimtot melalui derajat dan uji formal tidak dibahas di "
        "sini karena tuntas di: Buku 06 Bab 6 sampai Bab 8.",
        "Subbab C di bab ini menolak klaim lewat dua himpunan pendekatan, sedangkan fungsi aˣ dengan "
        "syarat a > 0 dan a ≠ 1 dijelaskan di Buku 01 Bab 17",
        "Menguji dugaan hanya pada masukan yang dekat titik sehingga kecenderungan ekstremnya "
        "terlewat; membaca nilai yang membesar sebagai bukti adanya limit berhingga yang besar; "
        "menghentikan pengujian setelah tiga nilai pertama tampak teratur",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.",
    ),
    s(
        "Kasus batas: fungsi Dirichlet pemisah rasional dan irasional",
        "Memperlihatkan sebuah fungsi yang limitnya ada tepat di satu titik dan tidak ada di titik "
        "lain manapun, sehingga pembaca tidak mengira limit selalu tersedia di sebagian besar titik",
        [
            "Definisi fungsi dua aturan berdasarkan kerasionalan masukan",
            "Pengujian limit di titik asal",
            "Penolakan limit di titik selain asal lewat dua himpunan pendekatan",
        ],
        "Fungsi pemisah rasional–irasional adalah fungsi yang bernilai x bila masukannya rasional dan "
        "bernilai −x bila masukannya irasional, sehingga kedua aturannya bertemu hanya di titik asal. "
        "f(x) = x untuk x ∈ ℚ dan f(x) = −x untuk x ∉ ℚ; titik yang diuji adalah a = 0 dan a = 1.",
        "Pertama uji di a = 0 dengan himpunan pendekatan rasional x = 0,1 lalu 0,01 yang memberi f = "
        "0,1 lalu 0,01, kemudian uji himpunan pendekatan irasional x = 0,141421 lalu 0,014142 yang "
        "memberi f = −0,141421 lalu −0,014142, selanjutnya simpulkan keduanya menuju 0 sehingga "
        "limitnya ada di a = 0, lalu ulangi di a = 1 dengan x = 1,1 dan x = 1,01 yang memberi 1,1 dan "
        "1,01 sedangkan x = 1,141421 dan x = 1,014142 memberi −1,141421 dan −1,014142 sehingga "
        "limitnya tidak ada",
        "Contoh: Contoh pertama memakai a = 0 yang berlaku untuk semua x real dengan x = 0,1 rasional "
        "memberi f = 0,1 dan x = 0,141421 irasional memberi f = −0,141421; contoh kedua memakai a = 1 "
        "yang berlaku untuk semua x real dengan x = 1,01 memberi f = 1,01 dan x = 1,014142 memberi f "
        "= −1,014142. Latihan: jelaskan mengapa penetapan delta = 0 tidak sah pada definisi limit.",
        "Pengujian dikerjakan dengan angka eksplisit pada dua titik, sedangkan konstruksi fungsi yang "
        "lebih patologis beserta sifat keterukurannya tidak dibahas di subbab ini. Kerapatan bilangan "
        "rasional dan irasional dipakai sebagai fakta yang diterima, sedangkan pembuktiannya tidak "
        "dibahas di sini karena tuntas di: Buku 39 Bab 2 pada pembuktian kerapatan ℚ pada ℝ.",
        "Subbab C di bab ini menyediakan alat penolakannya, sedangkan uji aljabar fungsi ganjil yang "
        "memenuhi f(−x) = −f(x) dijelaskan di Buku 01 Bab 14",
        "Menganggap fungsi dua aturan tidak mungkin memiliki limit di titik manapun; menguji satu "
        "himpunan pendekatan rasional saja lalu menyimpulkan limitnya ada; lupa memeriksa bahwa kedua "
        "aturannya hanya bertemu di titik asal",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.",
    ),
)
