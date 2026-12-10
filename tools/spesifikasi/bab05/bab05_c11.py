# -*- coding: utf-8 -*-
"""bab05_c11.py — Bab 11 Buku 05: Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Optimasi dalam Fisika: Waktu dan Lintasan",
    "Bab ini mengoptimalkan waktu tempuh, bukan jarak, sehingga lintasan terpendek belum tentu "
    "tercepat. Prinsip Fermat dari Bab 8 dipakai kembali di sini untuk dua medium, dan masalah "
    "brakistokron diperkenalkan sebagai batas kemampuan alat turunan biasa. Mekanika gerak itu "
    "sendiri, yaitu hubungan posisi, kecepatan, dan percepatan, sudah dibangun pada cabang "
    "Fisika dan tidak diulang.",
    s(
        "Waktu tempuh sebagai fungsi posisi titik persinggahan",
        "Pembaca mampu menyusun waktu tempuh sebuah perjalanan dua tahap sebagai fungsi satu "
        "peubah dan menentukan posisi persinggahan yang membuat total waktunya paling singkat.",
        [
            "Penyusunan t(x) = jarak dibagi kecepatan untuk tiap tahap perjalanan",
            "Contoh perahu yang menyeberang sungai lalu berjalan di tepian",
            "Penyelesaian t′(x) = 0 beserta pemeriksaan titik ujung rute",
        ],
        "Waktu tempuh satu tahap adalah panjang lintasan dibagi kecepatan pada tahap itu. Total "
        "waktu tempuh adalah jumlah waktu seluruh tahap, dan bila rute melalui satu titik "
        "persinggahan berjarak x, total waktu itu menjadi fungsi t(x).",
        "Pertama gambar rute dan beri lambang x pada posisi persinggahan, lalu tulis panjang "
        "tiap tahap dengan rumus Pythagoras, kemudian bagi dengan kecepatan masing-masing dan "
        "jumlahkan, misalnya perahu 3 km dari tepian dengan kecepatan 5 km/jam dan jalan kaki "
        "4 km/jam sepanjang 8 km memberi t(x) = √(9 + x²)/5 + (8 − x)/4.",
        "Contoh: t(x) = √(9 + x²)/5 + (8 − x)/4 memberi t′(x) = x/(5√(9 + x²)) − 1/4 sehingga "
        "x = 1 km, dengan t(1) = 2,061 jam; bandingkan t(0) = 2,600 jam dan t(8) = 2,475 jam. "
        "Latihan: tentukan x terbaik bila kecepatan perahu 4 km/jam dan kecepatan jalan kaki "
        "5 km/jam pada rute yang sama.",
        "Pembahasan berbatas pada kecepatan tetap di tiap tahap dan rute dengan satu titik "
        "persinggahan; kecepatan yang berubah dan persinggahan lebih dari satu tidak "
        "diselesaikan dengan turunan biasa, dan perilaku gerak yang melahirkan kecepatan itu "
        "menjadi bahan cabang Fisika.",
        "Subbab ini memakai prinsip Fermat dari Bab 8 Subbab C dan rumus jarak dari Buku 01 "
        "Bab 8, lalu hasilnya dipakai Subbab B.",
        "Meminimumkan panjang lintasan total padahal yang dioptimalkan adalah waktu, sehingga "
        "rute yang lebih pendek tetapi lebih lambat justru terpilih.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 contoh perjalanan dua tahap.",
    ),
    s(
        "Hukum Snellius sebagai hasil optimasi waktu",
        "Pembaca mampu menurunkan hubungan sinus sudut datang dan sudut bias dari syarat waktu "
        "tempuh minimum, lalu menyatakan bentuk hukum Snellius yang diperoleh.",
        [
            "Penyusunan waktu tempuh lintasan cahaya melalui dua medium dengan kecepatan berbeda",
            "Penurunan syarat sin θ₁/v₁ = sin θ₂/v₂ dari turunan waktu terhadap posisi",
            "Pembacaan indeks bias n = c/v sebagai bentuk baku hukum Snellius",
        ],
        "Hukum Snellius menyatakan sin θ₁/sin θ₂ = v₁/v₂ = n₂/n₁, dengan θ sudut terhadap garis "
        "normal bidang batas. Hukum ini merupakan akibat prinsip Fermat ketika kecepatan cahaya "
        "berbeda di kedua medium.",
        "Pertama tulis waktu tempuh sebagai jumlah dua panjang dibagi kecepatan masing-masing, "
        "lalu turunkan terhadap posisi titik pada bidang batas, kemudian susun hasilnya sebagai "
        "perbandingan sinus, misalnya v₁ = 3×10⁸ m/det dan v₂ = 2×10⁸ m/det memberi "
        "sin θ₁/sin θ₂ = 1,5.",
        "Contoh: cahaya yang masuk air dengan v₂ = 2,25×10⁸ m/det dari udara v₁ = 3×10⁸ m/det "
        "dengan sudut datang 40° dibiaskan pada sin θ₂ = sin 40° × 2,25/3 ≈ 0,482 sehingga "
        "θ₂ ≈ 28,8°. Latihan: hitung sudut bias bila sudut datangnya 30° dan perbandingan "
        "kecepatannya 1,5.",
        "Pembahasan berhenti pada dua medium dengan bidang batas datar; medium berlapis dan "
        "pembiasan pada permukaan lengkung tidak dibahas, sedangkan gejala optiknya menjadi "
        "bahan cabang Fisika.",
        "Subbab ini menyempurnakan prinsip Fermat Bab 8 Subbab C dengan kecepatan berbeda, dan "
        "bahan trigonometri yang dipakai sudah dibangun pada Buku 01 Bab 15.",
        "Memakai perbandingan sudut secara langsung, yaitu θ₁/θ₂ = v₁/v₂, padahal yang "
        "sebanding adalah sinus sudutnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 penerapan prinsip Fermat "
        "pada dua medium.",
    ),
    s(
        "Jarak tempuh dan waktu pada gerak dengan laju tetap",
        "Pembaca mampu mengoptimalkan waktu tempuh perjalanan yang terdiri atas beberapa tahap "
        "dengan laju tetap, termasuk saat tahap yang lebih cepat dan lebih lambat disusun "
        "berurutan.",
        [
            "Penulisan waktu total sebagai jumlah panjang dibagi laju tiap tahap",
            "Pengaruh urutan tahap terhadap waktu total pada rute dengan laju berbeda",
            "Contoh perjalanan tiga tahap dengan satu tahap berkecepatan paling rendah",
        ],
        "Laju tetap berarti kecepatan tidak berubah selama satu tahap, sehingga waktu tahap itu "
        "sama dengan panjangnya dibagi lajunya. Waktu total bersifat menambah, bukan merata-ratakan "
        "laju.",
        "Pertama pecah rute menjadi tahap dengan laju masing-masing, lalu hitung waktu tiap "
        "tahap, kemudian jumlahkan dan bandingkan dengan rute alternatif, misalnya 6 km pada "
        "60 km/jam ditambah 2 km pada 20 km/jam memberi 0,1 + 0,1 = 0,2 jam.",
        "Contoh: rute A sepanjang 8 km seluruhnya pada 40 km/jam memerlukan 0,2 jam, sedangkan "
        "rute B 6 km pada 60 km/jam ditambah 2 km pada 20 km/jam juga 0,2 jam, sehingga kedua "
        "rute setara walaupun panjangnya berbeda. Latihan: bandingkan waktu rute 10 km pada "
        "50 km/jam dengan rute 8 km pada 40 km/jam.",
        "Pembahasan berbatas pada laju tetap per tahap; laju yang berubah terhadap waktu "
        "memerlukan integral yang belum dibahas pada rumpun ini dan menjadi bahan kalkulus "
        "integral.",
        "Subbab ini melengkapi pandangan waktu tempuh Subbab A dan memakai aritmetika laju dari "
        "Buku 01 Bab 23.",
        "Merata-ratakan laju kedua tahap, padahal waktu total dihitung dari jumlah panjang "
        "dibagi laju masing-masing tahap.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.5 masalah laju dan "
        "waktu tempuh.",
    ),
    s(
        "Masalah brakistokron sebagai batas alat turunan biasa",
        "Pembaca mampu menjelaskan mengapa lintasan tercepat antara dua titik bukan garis lurus "
        "dan menyatakan bahwa penentuan bentuk lintasannya memerlukan alat di luar turunan "
        "biasa.",
        [
            "Pernyataan masalah: lintasan mana yang memberi waktu terpendek bagi benda yang "
            "meluncur tanpa gesekan",
            "Alasan garis lurus bukan jawaban karena laju bertambah ketika benda turun",
            "Kurva siklois sebagai jawaban yang dikenal, disebut tanpa diturunkan",
        ],
        "Masalah brakistokron adalah masalah mencari kurva yang menghubungkan dua titik sehingga "
        "waktu luncur benda di bawah gaya berat paling singkat. Kata brakistokron berasal dari "
        "bahasa Yunani untuk waktu terpendek.",
        "Pertama bandingkan waktu pada garis lurus dan pada lintasan yang turun lebih dahulu, "
        "lalu tunjukkan bahwa lintasan yang turun dahulu membuat laju benda bertambah lebih awal, "
        "kemudian sebutkan bahwa penentuan bentuk pastinya memerlukan kalkulus variasi, misalnya "
        "lintasan turun tajam lebih dahulu mencapai titik akhir lebih cepat daripada garis lurus.",
        "Contoh: dua titik berjarak mendatar 1 m dan beda tinggi 1 m; lintasan lurus memerlukan "
        "waktu yang lebih panjang daripada kurva yang turun tajam lebih dahulu, dan bentuk "
        "pastinya adalah siklois. Latihan: jelaskan dengan kata sendiri mengapa garis lurus tidak "
        "mungkin menjadi lintasan tercepat.",
        "Bentuk kurva jawaban hanya disebut, tidak diturunkan; penurunannya memerlukan kalkulus "
        "variasi yang berada di luar rumpun ini dan tidak dibahas di buku mana pun pada rumpun 01.",
        "Subbab ini menutup pembahasan waktu tempuh dengan menyatakan batas alat, dan menjadi "
        "pengingat akan prinsip Fermat pada Bab 8 Subbab C.",
        "Menyimpulkan garis lurus selalu tercepat karena jaraknya terpendek, padahal yang "
        "dioptimalkan adalah waktu, bukan jarak.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 catatan sejarah masalah "
        "brakistokron.",
    ),
    s(
        "Kasus batas: titik persinggahan yang terpaksa jatuh di luar rute",
        "Pembaca mampu menyelesaikan masalah waktu tempuh ketika titik optimum hasil turunan "
        "tidak terletak pada rute yang diperbolehkan, sehingga jawabannya berpindah ke ujung "
        "rute.",
        [
            "Contoh titik optimum bernilai negatif padahal rute dimulai di x = 0",
            "Perbandingan waktu di ujung rute sebagai penentu jawaban",
            "Kesimpulan bahwa batas rute harus diperiksa sebelum melaporkan jawaban",
        ],
        "Titik persinggahan di luar rute adalah nilai x hasil turunan yang tidak terletak pada "
        "selang rute. Pada keadaan itu waktu terpendek diambil di salah satu ujung rute yang "
        "masih diperbolehkan.",
        "Pertama selesaikan t′(x) = 0 tanpa memperhatikan batas, lalu periksa apakah hasilnya "
        "terletak di dalam selang rute, kemudian bila tidak, bandingkan waktu di kedua ujung, "
        "misalnya t(x) = √(9 + x²)/3 + (2 − x)/5 memberi x = 2,25 yang di luar rute 0 ≤ x ≤ 2 "
        "sehingga jawabannya di x = 2.",
        "Contoh: pada t(x) = √(9 + x²)/3 + (2 − x)/5 dengan rute 0 ≤ x ≤ 2, titik kritis "
        "x = 2,25 jatuh di luar sehingga waktu terpendek ada di ujung x = 2 dengan t = 1,803 jam. "
        "Latihan: tentukan x terbaik bila rutenya dibatasi 0 ≤ x ≤ 1 pada fungsi yang sama.",
        "Pembahasan berhenti pada pemeriksaan ujung rute; cara menyatakan kendala secara "
        "sistematis dengan fungsi bantu menjadi isi Bab 14 dan Bab 15 buku ini.",
        "Subbab ini menutup Bab 11 dengan pesan yang sama seperti Bab 7 dan Bab 9: kendala dapat "
        "memindahkan jawaban dari titik kritis ke batas.",
        "Melaporkan titik kritis yang berada di luar rute, sehingga rute yang disarankan tidak "
        "dapat ditempuh.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 pemeriksaan batas pada masalah waktu tempuh.",
    ),
)
