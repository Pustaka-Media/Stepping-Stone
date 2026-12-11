# -*- coding: utf-8 -*-
"""bab05_c08.py — Bab 8 Buku 05: Aplikasi Optimasi dalam Geometri: Jarak dan Lintasan."""

from _umum import bab, s
from bab05.bab05_x_a3 import A3_C8

BAB = bab(
    "Aplikasi Optimasi dalam Geometri: Jarak dan Lintasan",
    "Bab ini menyelesaikan masalah jarak terpendek dan lintasan tercepat, termasuk pantulan "
    "yang dijelaskan prinsip Fermat. Verifikasi hasil dikerjakan secara geometris, yaitu "
    "membandingkan jawaban turunan dengan keadaan setangkup yang dapat dilihat langsung pada "
    "gambar, bukan hanya dengan uji turunan kedua.",
    s(
        "Jarak titik ke kurva dengan fungsi jarak kuadrat",
        "Pembaca mampu menentukan titik pada sebuah kurva yang terdekat ke titik tertentu "
        "dengan meminimumkan kuadrat jarak, lalu menyatakan alasan mengapa kuadrat jarak boleh "
        "dipakai sebagai pengganti jarak.",
        [
            "Rumus jarak dua titik dan penyusunan kuadrat jarak D(x) = (x − a)² + (f(x) − b)²",
            "Alasan meminimumkan kuadrat jarak setara dengan meminimumkan jarak karena akar "
            "kuadrat naik monoton",
            "Contoh titik (0, 2) terhadap parabola y = x² dan penurunan titik terdekatnya",
        ],
        "Jarak titik (a, b) ke titik (x, f(x)) pada kurva adalah √((x − a)² + (f(x) − b)²). "
        "Kuadrat jarak D(x) = (x − a)² + (f(x) − b)² mencapai minimum di titik yang sama "
        "dengan jarak itu.",
        "Pertama susun kuadrat jarak sebagai fungsi satu peubah x, lalu turunkan dan selesaikan "
        "D′(x) = 0, kemudian hitung jarak sebenarnya dengan akar kuadrat, misalnya titik (0, 2) "
        "ke y = x² memberi D(x) = x² + (x² − 2)² dan D′(x) = 2x(2x² − 3) sehingga x² = 3/2.",
        "Contoh: titik terdekat pada parabola y = x² ke titik (0, 2) adalah x = ±√1,5 ≈ ±1,2247 "
        "dengan y = 1,5, sehingga jaraknya √(1,5 + 0,25) ≈ 1,3229. Latihan: tentukan titik pada "
        "garis y = 2x yang terdekat ke titik (1, 0) beserta jaraknya.",
        "Pembahasan berhenti pada kurva yang dapat ditulis sebagai fungsi y = f(x); kurva "
        "implisit seperti lingkaran ditangani dengan turunan implisit pada Buku 07 Bab 1, dan "
        "jarak dalam ruang tiga dimensi tidak dibahas di rumpun ini.",
        "Subbab ini memakai rumus jarak dari Buku 01 Bab 8 dan menjadi contoh pertama "
        "penggunaan kuadrat jarak yang muncul lagi pada Bab 17 ketika galat minimum dicari.",
        "Meminimumkan jarak tanpa mengkuadratkannya lalu menurunkan bentuk berakar, sehingga "
        "turunannya menjadi jauh lebih rumit daripada perlu.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 contoh jarak titik ke kurva.",
    ),
    s(
        "Lintasan terpendek melalui dua titik dengan kendala garis",
        "Pembaca mampu menentukan titik pada sebuah garis yang meminimumkan jumlah jarak ke dua "
        "titik tetap, dan memeriksa hasilnya dengan gambar setangkup.",
        [
            "Penyusunan S(x) sebagai jumlah dua jarak dari titik pada garis ke dua titik tetap",
            "Penyelesaian S′(x) = 0 beserta kesulitan aljabarnya",
            "Verifikasi geometris memakai pencerminan salah satu titik terhadap garis",
        ],
        "Jumlah jarak terpendek dari dua titik tetap ke sebuah garis dicapai di titik potong "
        "garis itu dengan garis yang menghubungkan satu titik dengan cerminan titik lainnya. "
        "Sifat ini disebut sifat pantulan.",
        "Pertama susun jumlah jarak sebagai fungsi posisi titik pada garis, lalu cari titik "
        "kritisnya, kemudian periksa hasilnya dengan mencerminkan salah satu titik dan menarik "
        "garis lurus, misalnya titik (1, 3) dan (5, 3) ke sumbu x memberi titik terbaik x = 3.",
        "Contoh: titik A(1, 3) dan B(5, 3) dihubungkan melalui sebuah titik pada sumbu x; "
        "jumlah jarak terkecil terjadi di x = 3 dan besarnya 2√13 ≈ 7,211. Latihan: tentukan "
        "titik pada sumbu x yang meminimumkan jumlah jarak ke A(2, 4) dan B(8, 2).",
        "Pembahasan berhenti pada satu garis kendala; lintasan melalui dua garis atau melalui "
        "bidang lengkung tidak dibahas karena memerlukan kalkulus variasi yang berada di luar "
        "rumpun ini.",
        "Sifat pantulan yang dibuktikan di sini menjadi dasar Subbab C tentang prinsip Fermat, "
        "dan bahan pencerminan titik dipakai dari Buku 01 Bab 8.",
        "Menyelesaikan S′(x) = 0 dengan mengkuadratkan dua kali lalu memunculkan akar asing, "
        "sehingga jawaban yang diperoleh tidak memenuhi persamaan asal.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 masalah lintasan "
        "terpendek.",
    ),
    s(
        "Prinsip Fermat dan hukum pantulan",
        "Pembaca mampu menurunkan hukum pantulan, yaitu sudut datang sama dengan sudut pantul, "
        "dari prinsip Fermat yang menyatakan cahaya menempuh waktu terpendek.",
        [
            "Pernyataan prinsip Fermat: lintasan cahaya meminimumkan waktu tempuh",
            "Penyusunan waktu tempuh sebagai jumlah dua jarak dibagi kecepatan yang sama",
            "Penurunan hubungan sinar datang dan sinar pantul beserta kesimpulan sudutnya sama",
        ],
        "Prinsip Fermat menyatakan bahwa di antara semua lintasan yang mungkin, cahaya memilih "
        "lintasan dengan waktu tempuh paling singkat. Bila kecepatan di kedua ruas sama, "
        "lintasan tercepat sama dengan lintasan terpendek.",
        "Pertama nyatakan waktu tempuh sebagai jumlah dua panjang lintasan dibagi kecepatan, "
        "lalu turunkan terhadap posisi titik pantul, kemudian selesaikan persamaannya dan "
        "baca hasilnya sebagai perbandingan sudut, misalnya titik pantul pada cermin datar "
        "memenuhi sin θ₁ = sin θ₂ sehingga θ₁ = θ₂.",
        "Contoh: sumber cahaya di (1, 2) dan penerima di (5, 2) dengan cermin pada sumbu x "
        "memberi titik pantul x = 3 dan kedua sudut sama besar, yaitu sekitar 63,4°. Latihan: "
        "tentukan titik pantul bila sumber di (0, 3) dan penerima di (4, 1) terhadap sumbu x.",
        "Pembahasan hanya mencakup pantulan pada cermin datar dengan satu medium; pembiasan "
        "yang melibatkan dua kecepatan berbeda, yaitu hukum Snellius, diserahkan ke cabang "
        "Fisika, sedangkan pembuktian variasionalnya berada di luar rumpun ini.",
        "Prinsip ini menghubungkan Bab 8 dengan Bab 11 tentang waktu tempuh, dan bahan "
        "trigonometri yang dipakai sudah dibangun pada Buku 01 Bab 15.",
        "Menyimpulkan sudut datang sama dengan sudut pantul hanya dari gambar tanpa menurunkan "
        "persamaan waktunya, sehingga prinsip Fermat tidak benar-benar dipakai.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 prinsip Fermat dan "
        "hukum pantulan.",
    ),
    s(
        "Jarak terpendek pada bangun ruang sederhana",
        "Pembaca mampu menentukan jarak terpendek antara dua titik pada permukaan bangun ruang "
        "dengan membuka permukaan itu menjadi bidang datar, lalu memakai jarak garis lurus.",
        [
            "Pembukaan (net) permukaan kubus dan silinder menjadi bidang datar",
            "Penyusunan jarak garis lurus pada bidang hasil pembukaan sebagai fungsi posisi",
            "Contoh titik pada dua sisi kubus dan titik pada selimut silinder",
        ],
        "Jarak terpendek pada permukaan adalah panjang garis lurus pada bidang hasil pembukaan "
        "permukaan itu. Sifat ini berlaku karena pembukaan tidak mengubah panjang setiap ruas "
        "yang terletak di permukaan.",
        "Pertama pilih pembukaan yang memuat kedua titik, lalu gambarkan kedua titik itu pada "
        "bidang hasil pembukaan, kemudian hitung jarak garis lurusnya dengan rumus Pythagoras, "
        "misalnya kubus bersisi 1 dengan titik di dua sisi bersebelahan memberi jarak "
        "√(2² + 1²) = √5 ≈ 2,236.",
        "Contoh: pada kubus bersisi 1, jarak terpendek dari titik tengah rusuk alas ke titik "
        "tengah rusuk tegak di seberangnya adalah √5 ≈ 2,236 satuan melalui pembukaan dua sisi. "
        "Latihan: tentukan jarak terpendek sepanjang selimut silinder berjari-jari 3 cm dan "
        "tinggi 8 cm dari titik di tepi alas ke titik di tepi atas yang berseberangan.",
        "Pembahasan berhenti pada bangun yang permukaannya dapat dibuka menjadi bidang datar; "
        "permukaan lengkung ganda seperti bola memerlukan geometri diferensial yang berada di "
        "luar rumpun ini.",
        "Subbab ini memperluas jarak bidang ke permukaan bangun dan memakai rumus Pythagoras "
        "yang sudah dilatih pada Buku 01 Bab 8.",
        "Menghitung jarak lurus menembus bangun ruang, padahal lintasan yang diminta harus "
        "terletak di permukaan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah jarak pada "
        "permukaan.",
    ),
    s(
        "Kasus batas: titik terdekat yang tidak tunggal atau tidak ada",
        "Pembaca mampu menunjukkan keadaan ketika masalah jarak terpendek mempunyai lebih dari "
        "satu jawaban atau tidak mempunyai jawaban sama sekali, dan menjelaskan penyebabnya.",
        [
            "Contoh titik pusat lingkaran yang semua titik lingkarannya berjarak sama",
            "Contoh titik pada garis yang jaraknya menuju nol tanpa pernah tercapai",
            "Kesimpulan bahwa persamaan D′(x) = 0 dapat memberi banyak akar atau tak satu pun",
        ],
        "Jawaban tidak tunggal berarti ada lebih dari satu titik yang memberi jarak minimum. "
        "Jawaban tidak ada berarti jarak minimum hanya didekati sebagai limit tanpa pernah "
        "dicapai oleh titik mana pun pada kurva.",
        "Pertama selesaikan D′(x) = 0 dan hitung banyaknya akar, lalu periksa apakah nilai "
        "minimumnya tercapai di titik yang sah, kemudian nyatakan kesimpulan beserta alasannya, "
        "misalnya titik pusat lingkaran berjari-jari 5 memberi jarak 5 di semua titik sehingga "
        "jawabannya tidak tunggal.",
        "Contoh: jarak titik (0, 0) ke lingkaran x² + y² = 25 selalu 5 sehingga semua titik "
        "lingkaran itu sama jauhnya; jarak titik (0, 0) ke kurva y = 1/x tidak pernah nol "
        "walaupun dapat dibuat sekecil apa pun. Latihan: jelaskan mengapa jarak titik (0, 0) ke "
        "kurva y = x² + 1 mencapai minimum di x = 0.",
        "Pembahasan berhenti pada pengenalan keadaan jawaban banyak atau tiada; cara menyatakan "
        "keadaan itu secara formal sebagai himpunan penyelesaian menjadi bahan Buku 01 Bab 3, "
        "dan perilaku menuju nol di dekat asimtot menjadi milik Buku 06 Bab 8.",
        "Subbab ini menutup Bab 8 dengan mengingatkan bahwa persamaan turunan tidak selalu "
        "memberi satu jawaban, pesan yang diulang pada Bab 19.",
        "Menyimpulkan jawaban tidak ada hanya karena D′(x) = 0 tidak punya akar, padahal "
        "minimum dapat tercapai di titik ujung atau di titik tak terturunkan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), "
        "§4.7 catatan tentang masalah jarak tanpa jawaban tunggal.",
    ),
    A3_C8,
)
