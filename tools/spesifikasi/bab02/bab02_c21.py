# -*- coding: utf-8 -*-
"""bab02_c21.py — Bab 21 Buku 02: Pencocokan bentuk grafik pada sebaran titik pengamatan."""

from _umum import bab, s

BAB = bab(
    "Pencocokan bentuk grafik pada sebaran titik pengamatan",
    "Sebuah bentuk dasar beserta transformasinya dipilih agar cocok dengan sekumpulan titik "
    "pengamatan, dan kecocokan itu dinilai dari sisa yang tampak pada gambar tanpa menunggu "
    "ukuran yang lebih berat, dan pembaca dilatih menentukan pergeseran dan skala dari "
    "titik-titik terpilih, menuliskan rentang data bersama aturan yang diperoleh, dan menolak "
    "memperumum aturan itu keluar dari rentang pengamatannya, dan sebaran yang cocok pada satu "
    "rentang dan melenceng pada rentang lain dihadirkan sebagai alasan mempersempit keberlakuan. "
    "Fungsi model dari kendala geometri atau fisis tuntas di Buku 01 Bab 24; pencocokan kuadrat "
    "terkecil beserta galat numeriknya tidak digarap di buku ini.",
    s(
        "Sebaran titik dan bentuk dasar yang paling mungkin mewakilinya",
        "Melatih memilih bentuk dasar yang paling mungkin mewakili sebuah sebaran titik pengamatan, "
        "yaitu membaca kecenderungan titik-titik itu sebagai garis, parabola, atau gelombang sebelum "
        "transformasi apa pun ditentukan",
        [
            "Pembacaan kecenderungan naik, turun, berbalik arah",
            "Berulang pada sebaran titik",
            "Penolakan bentuk dasar yang kecenderungannya tidak sesuai",
            "Pengaruh satu titik yang menyimpang jauh pada pemilihan bentuk",
        ],
        "Sebaran titik pengamatan adalah himpunan titik hasil pengamatan yang tidak dihubungkan oleh "
        "kurva, dan bentuk dasar yang mewakilinya adalah keluarga kurva yang kecenderungan "
        "keseluruhannya sama dengan kecenderungan titik-titik itu. titik (0, 1), (1, 3), dan (2, 7) "
        "menunjukkan kenaikan yang semakin curam sehingga calonnya parabola; titik (0, 2), (1, 4), "
        "(2, 6) menunjukkan kenaikan tetap sehingga calonnya garis; titik yang berbalik arah pada (2, "
        "7) menolak calon garis.",
        "Pertama urutkan titik menurut masukannya yaitu (0, 1), (1, 3), dan (2, 7), lalu hitung "
        "kenaikan antar-titik yang berurutan yaitu 3 − 1 = 2 dan 7 − 3 = 4, kemudian nyatakan bahwa "
        "kenaikan yang membesar menolak bentuk garis dan menunjuk parabola, selanjutnya periksa titik "
        "berikutnya pada gambar untuk memastikan tidak ada perbalikan arah, dan simpulkan bentuk "
        "dasar yang paling mungkin",
        "Contoh: Contoh pertama memilih parabola untuk titik (0, 1), (1, 3), dan (2, 7) yang berlaku "
        "untuk masukan 0 sampai 2 karena kenaikannya membesar dari 2 menjadi 4; contoh kedua memilih "
        "garis untuk titik (0, 2), (1, 4), dan (2, 6) yang berlaku untuk masukan 0 sampai 2 karena "
        "kenaikannya tetap 2. Latihan: pilih bentuk dasar yang paling mungkin untuk titik (0, 1), (1, "
        "2), dan (2, 5).",
        "Sebaran yang dibaca memuat tujuh sampai sepuluh titik dengan kecenderungan yang terlihat, "
        "sedangkan sebaran yang titiknya tersebar tanpa kecenderungan dinyatakan tidak mempunyai "
        "bentuk dasar yang layak di subbab ini. Titik pengamatan dianggap bebas dari kesalahan catat "
        "yang besar, sedangkan penyusunan sebuah fungsi model dari kendala geometri atau fisis tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 24.",
        "Memilih fungsi dasar dari bentuk keseluruhan sebuah gambar yang berupa kurva utuh dikerjakan "
        "di Bab 15 buku ini, sedangkan penyusunan sebuah fungsi model dari kendala geometri atau "
        "fisis diberikan di Buku 01 Bab 24",
        "Menghubungkan titik pengamatan satu demi satu lalu menyebut garis patah itu sebagai bentuk "
        "dasarnya; memilih parabola hanya karena titiknya naik tanpa memeriksa apakah kenaikannya "
        "berubah; membiarkan satu titik yang menyimpang jauh menentukan bentuk bagi seluruh sebaran",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "pencocokan kurva pada sebaran titik.",
    ),
    s(
        "Menentukan pergeseran dan skala agar bentuknya cocok",
        "Menentukan pergeseran dan skala yang membuat sebuah bentuk dasar cocok dengan sebaran titik, "
        "yaitu menempatkan titik kunci bentuk itu pada tempat yang ditunjuk titik-titik pengamatan "
        "lalu menyesuaikan ketinggiannya",
        [
            "Pembacaan titik terendah atau titik awal sebaran sebagai titik kunci",
            "Pembacaan skala dari ketinggian satu titik yang jauh dari titik kunci",
            "Penyesuaian ulang bila titik ketiga menolak skala yang dipilih",
            "Pencatatan aturan hasil beserta rentang datanya",
        ],
        "Menentukan transformasi bagi sebuah sebaran berarti memilih pergeseran dan skala yang "
        "membuat bentuk dasar melewati atau melewati dekat titik-titik sebaran, dan kecocokan itu "
        "diukur dari sisa yang tertinggal pada tiap titik. dari titik (0, 1), (1, 3), (2, 7) terbaca "
        "titik kunci (0, 1) dan aturan y = x² + x + 1 yang cocok tepat pada ketiganya; skala dari "
        "titik (2, 7) adalah (7 − 1) dibagi 4 = 1,5 untuk calon parabola murni yang kemudian ditolak "
        "oleh titik (1, 3).",
        "Pertama ambil titik terendah sebaran sebagai titik kunci yaitu (0, 1), lalu calonkan aturan "
        "y = x² + x + 1 dari bentuk dasar parabola yang digeser naik 1, kemudian uji pada titik (1, "
        "3) sehingga 1 + 1 + 1 = 3 yang cocok, selanjutnya uji pada titik (2, 7) sehingga 4 + 2 + 1 = "
        "7 yang juga cocok, dan simpulkan bahwa transformasi yang dipilih cocok tepat pada ketiga "
        "titik",
        "Contoh: Contoh pertama menentukan y = x² + x + 1 yang berlaku untuk masukan 0 sampai 2 dari "
        "titik (0, 1), (1, 3), dan (2, 7); contoh kedua menentukan garis y = 2x + 2 yang berlaku "
        "untuk masukan 0 sampai 2 dari titik (0, 2), (1, 4), dan (2, 6) lalu memeriksa titik keempat "
        "(3, 8) yang cocok. Latihan: tentukan rumus garis melalui (0, 2) dan (2, 6) dari sebaran "
        "titik.",
        "Penyesuaian dilakukan dengan dua atau tiga titik yang dipilih dari sebaran, sedangkan "
        "penyesuaian yang memakai seluruh titik dengan cara kuadrat terkecil dinyatakan di luar "
        "wilayah buku ini. Sebaran mempunyai titik kunci yang terbaca dan sedikitnya tiga titik yang "
        "jelas, sedangkan pencocokan kuadrat terkecil beserta galat numeriknya tidak dibahas di sini "
        "karena tuntas di: tidak ada materi yang didelegasikan ke buku lain karena pencocokan kuadrat "
        "terkecil tidak digarap di buku ini.",
        "Titik kunci sebagai penentu besar tiap transformasi dikerjakan di Bab 15 buku ini, sedangkan "
        "penyusunan sebuah fungsi model dari kendala geometri atau fisis yang menjadi pembanding "
        "pencocokan ini diberikan di Buku 01 Bab 24",
        "Menentukan skala dari titik yang sangat dekat dengan titik kunci sehingga sisa kecil "
        "membesarkan kesalahan skala; menerima transformasi yang cocok pada dua titik tanpa menguji "
        "titik ketiga yang tersedia; tidak mencatat rentang data bersama aturan yang diperoleh "
        "sehingga aturan tampak berlaku di mana-mana",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "pencocokan kurva pada sebaran titik.",
    ),
    s(
        "Menilai kecocokan dari sisa yang tampak pada sebuah gambar",
        "Melatih menilai kecocokan sebuah bentuk terhadap sebaran titik dari sisa yang tampak pada "
        "gambar, yaitu jarak tegak tiap titik pengamatan ke kurva yang dipilih, tanpa menunggu angka "
        "ukuran kecocokan dari cara yang lebih berat",
        [
            "Pembacaan sisa bertanda pada tiap titik",
            "Pola sisa yang menumpuk pada satu sisi sebagai tanda bentuk yang salah",
            "Sisa yang berganti tanda secara berserak sebagai tanda kecocokan yang wajar",
            "Titik dengan sisa terbesar sebagai calon yang diperiksa ulang catatannya",
        ],
        "Sisa sebuah titik pengamatan adalah jarak tegak bertanda dari titik itu ke kurva terpilih "
        "pada masukan yang sama, dan kurva dinyatakan cocok secara wajar bila sisa titik-titiknya "
        "kecil dan berganti tanda tanpa pola yang jelas. untuk y = x² + x + 1 sisa pada (0, 1), (1, "
        "3), (2, 7) adalah 0, 0, dan 0; untuk calon y = 2x + 1 sisa pada ketiga titik itu adalah 0, "
        "0, dan 2; titik (3, 8) terhadap garis y = 2x + 2 mempunyai sisa 0.",
        "Pertama hitung nilai kurva terpilih pada tiap masukan pengamatan misalnya y = 2x + 1 memberi "
        "1, 3, dan 5, lalu kurangkan dari ketinggian pengamatan sehingga sisa pada (2, 7) adalah 7 − "
        "5 = 2, kemudian periksa pola tanda sisa itu yaitu menumpuk positif pada ujung kanan, "
        "selanjutnya nyatakan calon itu menolak bentuk garis, dan simpulkan bahwa bentuk parabola "
        "yang sisanya nol pada ketiga titik lebih cocok",
        "Contoh: Contoh pertama menilai calon garis y = 2x + 1 terhadap titik (0, 1), (1, 3), dan (2, "
        "7) yang berlaku untuk masukan 0 sampai 2 dan menemukan sisa 2 pada titik terakhir; contoh "
        "kedua menilai y = x² + x + 1 terhadap ketiga titik yang sama yang berlaku untuk rentang itu "
        "dan menemukan sisa nol pada semuanya. Latihan: nilai sisa calon garis y = 2x terhadap titik "
        "(1, 3).",
        "Penilaian dilakukan dari gambar dengan sisa yang terbaca dalam satuan sumbu, sedangkan "
        "perhitungan jumlah kuadrat sisa dinyatakan sebagai pekerjaan buku lain dan tidak dipakai "
        "menyimpulkan di sini. Kurva terpilih dapat dihitung nilainya pada tiap masukan pengamatan, "
        "sedangkan menilai kecocokan dari sisa yang tampak pada sebuah gambar tidak dibahas di sini "
        "karena tuntas di: tidak ada materi yang didelegasikan karena penilaian sisa gambar ini "
        "digarap tuntas di subbab ini.",
        "Grafik sebagai alat periksa hasil numerik dan aljabar dikerjakan di Bab 20 buku ini, "
        "sedangkan akibat galat penyederhanaan tanpa syarat domain pada sebuah pecahan aljabar "
        "diberikan di Buku 01 Bab 7",
        "Menilai kecocokan hanya dari titik yang sisanya paling kecil dan mengabaikan pola sisa titik "
        "lainnya; menyatakan kurva cocok karena melewati dua titik ujung padahal titik tengahnya "
        "menyisakan jarak besar; membuang titik bersisa terbesar tanpa memeriksa apakah catatannya "
        "memang keliru",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "pencocokan kurva pada sebaran titik.",
    ),
    s(
        "Batas keberlakuan sebuah kecocokan pada rentang datanya",
        "Menetapkan batas keberlakuan sebuah kecocokan bentuk pada rentang datanya, yaitu pernyataan "
        "bahwa aturan yang cocok pada titik-titik yang diamati tidak otomatis berlaku pada masukan di "
        "luar rentang pengamatan itu",
        [
            "Penulisan rentang data bersama aturan hasil pencocokan",
            "Ramalan di luar rentang sebagai pernyataan yang berstatus dugaan",
            "Dua aturan yang sama di dalam rentang tetapi berbeda di luarnya",
            "Penolakan pertanyaan yang menuntut nilai jauh di luar data",
        ],
        "Rentang data adalah selang antara masukan pengamatan terkecil dan terbesar, dan aturan hasil "
        "pencocokan hanya dinyatakan berlaku pada rentang itu sampai pengamatan baru "
        "memperpanjangnya. aturan y = x² + x + 1 cocok pada rentang 0 sampai 2 dan meramalkan 13 pada "
        "x = 3 serta 21 pada x = 4; calon garis y = 2x + 1 meramalkan 7 pada x = 3 sehingga kedua "
        "ramalan berselisih 6; pada x = 2 keduanya berselisih 2.",
        "Pertama tuliskan rentang data aturan yaitu masukan 0 sampai 2 untuk titik (0, 1), (1, 3), "
        "dan (2, 7), lalu hitung ramalan aturan terpilih di luar rentang yaitu x² + x + 1 pada x = 3 "
        "memberi 13, kemudian hitung ramalan calon lain pada masukan yang sama yaitu 2(3) + 1 = 7, "
        "selanjutnya nyatakan selisih kedua ramalan yaitu 6 sebagai ukuran ketidakpastian di luar "
        "rentang, dan simpulkan bahwa nilai pada x = 3 berstatus dugaan",
        "Contoh: Contoh pertama menyatakan ramalan y = x² + x + 1 pada x = 3 yang berlaku untuk "
        "masukan 0 sampai 2 sebagai dugaan bernilai 13; contoh kedua menolak menjawab nilai pada "
        "masukan 10 dari sebaran yang rentangnya 0 sampai 2 yang berlaku untuk rentang itu dan "
        "meminta pengamatan tambahan sebagai gantinya. Latihan: sebutkan batas keberlakuan kecocokan "
        "yang datanya hanya sampai x = 3.",
        "Batas dinyatakan untuk ramalan satu atau dua satuan di luar rentang dan untuk ramalan jauh, "
        "sedangkan teori ekstrapolasi dan galatnya tidak dibahas sama sekali di buku ini. Rentang "
        "data terbaca dari masukan pengamatan terkecil dan terbesar, sedangkan penyusunan fungsi "
        "model dari kendala yang berlaku di luar rentang tidak dibahas di sini karena tuntas di: Buku "
        "01 Bab 24.",
        "Dua aturan berbeda yang gambarnya sama pada selang terbatas dikerjakan di Bab 15 buku ini, "
        "sedangkan penyusunan sebuah fungsi model dari kendala geometri atau fisis diberikan di Buku "
        "01 Bab 24",
        "Menyatakan aturan hasil pencocokan berlaku untuk seluruh bilangan real karena rumusnya dapat "
        "dihitung di mana-mana; meramalkan jauh di luar rentang dengan keyakinan yang sama seperti di "
        "dalam rentang; tidak menuliskan rentang data pada jawaban sehingga pembaca mengira aturan "
        "itu sudah teruji di luar datanya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "pencocokan kurva pada sebaran titik.",
    ),
    s(
        "Kasus batas: sebaran titik yang cocok di satu rentang dan melenceng di rentang lain",
        "Menghadirkan sebaran titik yang cocok dengan satu bentuk pada satu rentang dan melenceng "
        "pada rentang lain, yaitu keadaan ketika kecocokan setempat tidak boleh diperumum dan rentang "
        "keberlakuan wajib dipersempit",
        [
            "Pembagian sebaran menjadi rentang yang cocok dan rentang yang melenceng dari satu kurva",
            "Pembacaan titik tempat pelencengan mulai tampak",
            "Penulisan aturan dengan rentang yang dipersempit",
            "Pilihan mengganti bentuk dasar untuk rentang kedua",
        ],
        "Sebaran yang melenceng pada rentang lain adalah sebaran yang sisa titiknya kecil pada satu "
        "bagian rentang dan membesar secara berpola pada bagian berikutnya, sehingga satu bentuk "
        "dasar tidak mewakili seluruh sebaran itu. titik (0, 1), (1, 3), (2, 7) cocok dengan y = x² + "
        "x + 1; titik berikutnya (3, 8) dan (4, 9) mempunyai sisa 8 − 13 = −5 dan 9 − 21 = −12 "
        "terhadap aturan yang sama; rentang kecocokan yang jujur adalah 0 sampai 2.",
        "Pertama hitung sisa tiap titik terhadap aturan y = x² + x + 1 yaitu sisa = 0 pada (0, 1), "
        "sisa = 0 pada (1, 3), dan sisa = 0 pada (2, 7), lalu lanjutkan pada titik berikutnya "
        "sehingga sisa pada (3, 8) adalah 8 − 13 = −5 dan pada (4, 9) adalah 9 − 21 = −12, kemudian "
        "tandai titik pertama yang sisanya membesar secara berpola yaitu (3, 8), selanjutnya "
        "persempit rentang keberlakuan aturan menjadi 0 sampai 2, dan simpulkan bahwa rentang kedua "
        "memerlukan bentuk lain",
        "Contoh: Contoh pertama mempersempit keberlakuan y = x² + x + 1 menjadi masukan 0 sampai 2 "
        "yang berlaku untuk rentang itu sesudah titik (3, 8) dan (4, 9) melenceng; contoh kedua "
        "membaca sebaran yang mendatar pada ketinggian 9 sesudah masukan 4 yang berlaku untuk masukan "
        "4 sampai 6 dan menyatakannya sebagai aturan sepotong dua bagian. Latihan: jelaskan mengapa "
        "kecocokan pada satu rentang tidak menjamin kecocokan di luar rentang itu.",
        "Pelencengan ditunjukkan pada sebaran yang enam titik pertamanya mengikuti parabola dan tiga "
        "titik berikutnya mendatar, sedangkan aturan sepotong untuk dua rentang dinyatakan sebagai "
        "jawaban yang sah. Sebaran memuat titik yang cukup pada kedua rentang untuk membaca polanya, "
        "sedangkan aturan sepotong beserta grafiknya untuk dua rentang yang berbeda tidak dibahas di "
        "sini karena tuntas di: Bab 5 buku ini pada fungsi sepotong dan aturan per bagiannya.",
        "Menilai kecocokan dari sisa yang tampak pada sebuah gambar dikerjakan di Subbab C di bab "
        "ini, sedangkan penyusunan sebuah fungsi model dari kendala geometri atau fisis yang "
        "membedakan dua rentang itu diberikan di Buku 01 Bab 24",
        "Mempertahankan satu bentuk untuk seluruh sebaran karena bentuk itu cocok sempurna pada "
        "bagian pertamanya; menghapus titik yang melenceng sebagai data buruk tanpa bukti catatan "
        "yang keliru; memperpanjang rentang keberlakuan sesudah pelencengan terlihat dengan alasan "
        "titiknya hanya sedikit",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 "
        "pencocokan kurva pada sebaran titik.",
    ),
)
