# -*- coding: utf-8 -*-
"""bab03_c02.py — Bab 2 Buku 03: Definisi epsilon-delta dan urutan kuantornya."""

from _umum import bab, s

BAB = bab(
    "Definisi epsilon-delta dan urutan kuantornya",
    "Kalimat limit formal dibaca sebagai urutan pilihan, yaitu epsilon diajukan lebih dulu, delta "
    "menjadi jawabannya, dan delta tidak boleh bergantung pada peubah masukan, dan pembaca mampu "
    "menerjemahkan pertidaksamaan bernilai mutlak menjadi selang buka dan pita nilai, menemukan "
    "rumus delta untuk fungsi linear dan kuadratik, serta menulis bukti yang berlaku untuk setiap "
    "epsilon sekaligus, dan konstruksi bilangan real dan sifat kelengkapannya tidak diulang di "
    "sini.",
    s(
        "Urutan kuantor dan larangan delta bergantung pada x",
        "Membongkar kalimat definisi limit menjadi urutan kuantornya agar pembaca tahu mana yang "
        "dipilih lebih dulu dan mana yang tidak boleh bergantung pada pilihan tersebut",
        [
            "Urutan untuk-setiap dan terdapat",
            "Peran epsilon sebagai penantang",
            "Peran delta sebagai jawaban",
            "Larangan delta bergantung pada x",
        ],
        "Epsilon adalah bilangan positif sebarang yang menantang ketelitian, delta adalah bilangan "
        "positif jawaban yang menjamin tantangan itu terpenuhi, dan ketaktergantungan berarti satu "
        "delta bekerja untuk semua x di lingkungannya. ε > 0 dan δ > 0, kalimatnya dibaca untuk "
        "setiap ε > 0 terdapat δ > 0 sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε.",
        "Pertama tulis tantangan ε > 0, lalu nyatakan jawaban δ > 0 sebagai fungsi epsilon, kemudian "
        "uji implikasi 0 < |x − a| < δ maka |f(x) − L| < ε untuk f(x) = 2x + 3, selanjutnya periksa "
        "bahwa δ = ε/2 tidak memuat x, dan simpulkan urutan kuantornya sah",
        "Contoh: Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan L = 5 yang berlaku untuk semua "
        "x real sehingga tantangan ε = 0,1 dijawab δ = 0,05; contoh kedua memakai g(x) = x² di a = 2 "
        "dengan L = 4 yang berlaku untuk x pada selang [1; 3] sehingga ε = 0,1 dijawab δ = 0,02. "
        "Latihan: tuliskan bentuk epsilon-delta untuk membuktikan lim x→3 (2x + 1) = 7 dan tentukan "
        "delta untuk epsilon = 0,02.",
        "Kalimat kuantor dibaca kata per kata lalu diterjemahkan ke bahasa jarak, sedangkan keabsahan "
        "logis yang bersandar pada sifat kelengkapan bilangan real tidak diturunkan di subbab ini. "
        "Fungsi yang diuji bernilai real dengan domain memuat lingkungan a kecuali mungkin a sendiri, "
        "sedangkan aksioma kelengkapan dan konstruksi bilangan real tidak dibahas di sini karena "
        "tuntas di: Buku 39 Bab 1.",
        "Bab 1 buku ini menyiapkan intuisi pendekatannya, sedangkan tafsir |x − a| sebagai jarak dua "
        "titik pada garis bilangan dijelaskan di Buku 01 Bab 2",
        "Memilih δ yang masih memuat x sehingga tidak lagi menjadi satu bilangan tetap; menukar "
        "urutan kuantor dengan menetapkan δ lebih dulu sebelum ε datang; menuliskan |x − a| < δ tanpa "
        "syarat 0 < |x − a| sehingga titik a sendiri ikut teruji",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.",
    ),
    s(
        "Lingkungan dan pita nilai sebagai terjemahan geometris nilai mutlak",
        "Mengubah pertidaksamaan bersimbol nilai mutlak menjadi lingkungan berbentuk selang buka di "
        "sekitar titik, agar batas delta dapat dibaca langsung sebagai lebar selang",
        [
            "Bentuk |x − a| < δ sebagai selang buka pada sumbu masukan",
            "Bentuk |f(x) − L| < ε sebagai pita pada sumbu nilai",
            "Penerjemahan dua arah antara simbol dan selang",
        ],
        "Lingkungan delta dari a adalah selang buka (a − δ; a + δ) tanpa titik a itu sendiri, dan "
        "pita epsilon dari L adalah selang buka (L − ε; L + ε) pada sumbu nilai fungsi. 0 < |x − a| < "
        "δ setara dengan a − δ < x < a + δ dan x ≠ a, sedangkan |f(x) − L| < ε setara dengan L − ε < "
        "f(x) < L + ε.",
        "Pertama uraikan |x − a| < δ menjadi −δ < x − a < δ, lalu tambahkan a pada ketiga ruas "
        "sehingga a − δ < x < a + δ, kemudian sisihkan x = a karena syarat 0 < |x − a|, selanjutnya "
        "uji ujung selang dengan δ = 0,05 di a = 1 yang memberi (0,95; 1,05)",
        "Contoh: Contoh pertama memakai δ = 0,05 di sekitar a = 1 yang memberi selang (0,95; 1,05) "
        "dan berlaku untuk x ≠ 1, sedangkan contoh kedua memakai ε = 0,1 di sekitar L = 5 yang "
        "memberi pita (4,9; 5,1) dan berlaku untuk nilai f(x) = 2x + 3 pada selang itu. Latihan: "
        "tentukan delta terbesar yang memenuhi |(3x − 2) − 4| < 0,3 bila 0 < |x − 2| < delta.",
        "Setiap pertidaksamaan ditulis ulang sebagai selang dengan ujung yang eksplisit, sedangkan "
        "penyelesaian pertidaksamaan nilai mutlak bentuk umum tidak diulang karena sudah menjadi "
        "bekal prasyarat. Selang ditulis dengan pemisah titik koma agar tidak bentrok dengan koma "
        "desimal, sedangkan bentuk |ax + b| > c beserta penyelesaiannya tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak.",
        "Subbab A di bab ini menetapkan urutan kuantornya, sedangkan konversi sebuah pertidaksamaan "
        "ke notasi interval dikerjakan di Buku 01 Bab 1",
        "Menuliskan lingkungan delta sebagai selang tutup sehingga titik a ikut terhitung di "
        "dalamnya; lupa mengeluarkan x = a padahal definisi memakai syarat 0 < |x − a|; menggambar "
        "pita epsilon pada sumbu masukan dan bukan pada sumbu nilai fungsi",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.",
    ),
    s(
        "Delta sebagai fungsi epsilon pada dua keluarga fungsi",
        "Melatih pencarian delta sebagai fungsi dari epsilon untuk dua keluarga fungsi, yaitu fungsi "
        "linear yang langsung terpecahkan dan fungsi kuadratik yang menuntut pembatasan awal",
        [
            "Fungsi linear dengan delta berbanding lurus pada epsilon",
            "Fungsi kuadratik dengan delta berupa minimum dari dua syarat",
            "Alasan mengapa pembatasan awal diperlukan",
        ],
        "Delta eksplisit adalah rumus δ yang hanya memuat ε beserta konstanta, dan pembatasan awal "
        "adalah syarat tambahan seperti δ ≤ 1 yang membuat taksiran koefisien menjadi tetap. f(x) = "
        "2x + 3 dengan a = 1 dan L = 5, g(x) = x² dengan a = 2 dan L = 4, serta δ = min(1; ε/5) yang "
        "memakai fungsi minimum dua argumen.",
        "Untuk f(x) = 2x + 3 tulis |f(x) − 5| = |2x − 2| = 2|x − 1|, lalu pilih δ = ε/2 sehingga 2|x "
        "− 1| < 2δ = ε; untuk g(x) = x² batasi δ ≤ 1 agar |x + 2| ≤ 5, kemudian |x² − 4| = |x + 2||x "
        "− 2| ≤ 5|x − 2|, selanjutnya pilih δ = min(1; ε/5)",
        "Contoh: Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan ε = 0,1 yang memberi δ = 0,05 "
        "serta berlaku untuk semua x real sehingga x = 1,04 menghasilkan f = 5,08 dengan selisih "
        "0,08; contoh kedua memakai g(x) = x² di a = 2 dengan ε = 0,1 yang memberi δ = 0,02 serta "
        "berlaku untuk x pada selang [1; 3] sehingga x = 2,019 menghasilkan 4,076361. Latihan: susun "
        "bukti epsilon-delta untuk lim x→1 (5x − 3) = 2.",
        "Delta dinyatakan secara eksplisit lalu diuji numerik pada satu nilai epsilon, sedangkan "
        "pencarian delta untuk fungsi tak rasional dan fungsi trigonometri tidak dikerjakan di subbab "
        "ini. Fungsi yang diuji memiliki koefisien konstanta pada lingkungan titik, sedangkan "
        "pencarian delta untuk fungsi berbentuk akar tidak dibahas di sini karena tuntas di: bab "
        "teknik pembuktian limit yang didefinisikan pada Bab 4 buku ini.",
        "Subbab B di bab ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan "
        "penyederhanaan |2x − 2| menjadi 2|x − 1| memakai sifat nilai mutlak dari Buku 01 Bab 2",
        "Memilih δ = ε/5 untuk fungsi kuadratik tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 "
        "tidak sah; menghitung δ tanpa pernah menguji ulang implikasinya pada nilai konkret; menulis "
        "δ sebagai fungsi dari x padahal justru hal itu dilarang",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.",
    ),
    s(
        "Menyusun bukti yang berlaku untuk setiap epsilon",
        "Menyusun alur pembuktian yang berlaku untuk setiap epsilon sekaligus dan bukan memeriksa "
        "beberapa epsilon tertentu saja, sehingga klaim limit memiliki dasar yang umum",
        [
            "Strategi kerja mundur dari kesimpulan ke syarat",
            "Pemilihan delta dalam bentuk rumus",
            "Penulisan pembuktian sebagai paragraf deduktif yang runtut",
        ],
        "Kerja mundur adalah memulai dari target |f(x) − L| < ε lalu mencari syarat pada |x − a| yang "
        "menjaminnya, dan bukti umum adalah argumen yang berlaku untuk setiap ε > 0 tanpa "
        "pengecualian. Target ditulis |f(x) − L| < ε, syaratnya ditulis 0 < |x − a| < δ, dan "
        "pernyataan akhirnya ditulis δ = φ(ε) untuk menegaskan delta sebagai fungsi epsilon.",
        "Pertama tulis target |2x + 3 − 5| < ε, lalu sederhanakan menjadi 2|x − 1| < ε, kemudian "
        "bagilah kedua ruas dengan 2 sehingga |x − 1| < ε/2, selanjutnya nyatakan δ = ε/2 = 0,05 saat "
        "ε = 0,1, dan simpulkan pilihan itu menjamin target untuk setiap ε > 0 karena pertidaksamaan "
        "ketat pada |x − 1| yang menahan ketatnya kesimpulan",
        "Contoh: Contoh pertama adalah bukti limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk "
        "setiap ε > 0 dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05; contoh kedua adalah bukti "
        "limit g(x) = 1/x menuju 1 di a = 1 yang berlaku untuk x pada selang (0,5; 1,5) dengan δ = "
        "min(0,5; ε/2) sehingga ε = 0,2 memberi δ = 0,1 dan x = 1,09 menghasilkan 0,917431. Latihan: "
        "tentukan delta untuk membuktikan lim x→2 x² = 4 dengan epsilon = 0,05 memakai batas |x + 2| "
        "≤ 5.",
        "Pembuktian ditulis lengkap untuk dua fungsi elementer, sedangkan pembuktian yang memerlukan "
        "sifat kelengkapan atau supremum tidak dikerjakan di subbab ini. Fungsi yang dibuktikan "
        "memiliki taksiran aljabar yang dapat dinyatakan tanpa sifat kelengkapan, sedangkan pemakaian "
        "supremum dan barisan Cauchy tidak dibahas di sini karena tuntas di: Buku 39 Bab 1 dan Bab 4.",
        "Subbab C di bab ini menyediakan rumus delta untuk dua keluarga fungsi, sedangkan hasil bagi "
        "beda hingga sebagai objek yang kelak dibuktikan limitnya muncul di Buku 01 Bab 23",
        "Menguji tiga nilai epsilon lalu menyebutnya bukti padahal epsilon bersifat sebarang; "
        "menuliskan delta sebelum menuliskan target sehingga alur pembuktiannya terbalik; "
        "meninggalkan syarat 0 < |x − a| pada kalimat akhir pembuktian",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.",
    ),
    s(
        "Kasus batas: epsilon tunggal yang membuktikan terlalu sedikit",
        "Memperlihatkan bahwa keberhasilan pada satu epsilon tidak membuktikan apa pun, memakai "
        "fungsi yang lolos pada epsilon longgar tetapi gagal pada epsilon yang ketat",
        [
            "Satu kandidat delta yang tampak bekerja",
            "Pengujian ulang pada epsilon yang lebih kecil",
            "Perbaikan delta agar berlaku umum untuk setiap epsilon",
        ],
        "Delta tak sah adalah pilihan δ yang memenuhi target untuk satu ε tertentu tetapi tidak untuk "
        "ε yang lebih kecil, dan kegagalan semacam ini menandakan δ masih dirumuskan secara keliru. "
        "Kandidatnya ditulis δ₀ = 0,05, epsilon longgar ditulis ε₁ = 0,1, epsilon ketat ditulis ε₂ = "
        "0,01, dan fungsi ujinya adalah g(x) = x² di a = 2.",
        "Pertama uji δ₀ = 0,05 pada ε₁ = 0,1 untuk g(x) = x² di a = 2, lalu periksa x = 2,049 yang "
        "memberi 4,198401 dengan selisih 0,198401 > 0,1 sehingga gagal, kemudian perbaiki dengan δ = "
        "min(1; ε/5) yang pada ε₂ = 0,01 memberi δ = 0,002, selanjutnya tegaskan jaminannya seragam "
        "karena |x² − 4| = |x − 2||x + 2| < δ(4 + δ) sehingga batas atasnya 4δ + δ² = 0,008004 < 0,01 "
        "untuk setiap x dengan |x − 2| < δ, dan simpulkan hanya delta yang dirumuskan dari epsilon "
        "yang sah",
        "Contoh: Contoh pertama memakai δ₀ = 0,05 pada g(x) = x² di a = 2 dengan ε₁ = 0,1 yang gagal "
        "karena x = 2,049 memberi selisih 0,198401 dan berlaku untuk x pada selang [1; 3]; contoh "
        "kedua memakai δ = 0,002 pada ε₂ = 0,01 untuk memeriksa klaim bahwa delta itu memenuhi untuk "
        "setiap x dengan |x − 2| < δ, karena batas seragam 4δ + δ² = 0,008004 < 0,01 tidak tercapai "
        "pada selang terbuka sehingga x = 2,00195 dipakai sebagai saksi dekat ujung dengan |x − 2| = "
        "0,00195 yang memberi 4,0078038025 dan selisih 0,0078038, berlaku pada selang yang sama. "
        "Latihan: jelaskan mengapa memilih delta = epsilon/2 gagal membuktikan lim x→0 1/x = 0.",
        "Kegagalan ditunjukkan dengan angka eksplisit dan bukan dengan argumen abstrak, sedangkan "
        "penyusunan taksonomi jenis kegagalan pembuktian tidak dilakukan di subbab ini. Fungsi uji "
        "adalah g(x) = x² pada lingkungan a = 2 dengan pembatasan δ ≤ 1, sedangkan kegagalan pada "
        "fungsi yang tidak kontinu di titik percabangan tidak dibahas di sini karena tuntas di: Buku "
        "01 Bab 18 pada evaluasi tepat di titik percabangan.",
        "Subbab D di bab ini menuntut bukti yang berlaku umum, sedangkan identitas |x² − 4| = |x + "
        "2||x − 2| yang dipakai di sini berasal dari Buku 01 Bab 2",
        "Menganggap satu contoh epsilon yang berhasil sebagai bukti untuk semua epsilon; memperbesar "
        "delta agar tampak mencakup lebih banyak x tanpa memeriksa ulang targetnya; menyalahkan "
        "fungsi yang diuji padahal yang keliru adalah pilihan deltanya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.",
    ),
)
