# -*- coding: utf-8 -*-
"""bab08_c18.py — Bab 18 Buku 08: Tinjauan Terpadu Aproksimasi dan Teorema Nilai Rata-Rata."""

from _umum import bab, s

BAB = bab(
    "Tinjauan Terpadu Aproksimasi dan Teorema Nilai Rata-Rata",
    "Bab ini merangkum alur dari pendekatan linear sampai teorema nilai rata-rata beserta kapan tiap alat dipakai. "
    "Isinya bukan ringkasan definisi, melainkan peta keputusan: pertanyaan apa yang dijawab alat mana, dan "
    "kesalahan apa yang muncul bila alatnya tertukar.",
    s(
        "Peta alat: hampiran, batas galat, ketaksamaan, dan teorema",
        "Pembaca mampu memetakan empat kelompok alat buku ini ke pertanyaan yang dijawabnya, lalu memilih alat yang "
        "tepat untuk satu pertanyaan.",
        [
            "Hampiran linear dan diferensial untuk menaksir nilai atau perubahan",
            "Batas galat dan ketaksamaan untuk menjamin ketelitian",
            "Teorema nilai rata-rata dan konsekuensinya untuk membuktikan sifat fungsi",
        ],
        "Peta alat adalah daftar yang menghubungkan setiap kelompok alat dengan jenis pertanyaan yang dijawabnya. "
        "Peta itu mencegah pemakaian alat yang sah tetapi tidak menjawab pertanyaan.",
        "Pertama tentukan jenis pertanyaannya, yaitu menaksir, menjamin, atau membuktikan, lalu pilih kelompok "
        "alatnya, kemudian jalankan langkah bakunya, misalnya pertanyaan \u201cseberapa teliti\u201d dijawab oleh "
        "batas galat.",
        "Contoh: pertanyaan tentang nilai √(4,1) dijawab hampiran linear, pertanyaan tentang ketelitiannya dijawab "
        "batas galat, dan pertanyaan tentang arah fungsi dijawab turunan. Latihan: tentukan alat untuk pertanyaan "
        "\u201capakah ln(1 + x) selalu di bawah x\u201d.",
        "Pembahasan tidak mengulang rincian setiap alat; peta ini hanya menunjukkan tempatnya, dan rinciannya tetap "
        "berada pada bab masing-masing.",
        "Subbab ini merangkum Bab 2 sampai Bab 11 dan menjadi kerangka Subbab B sampai E.",
        "Memakai hampiran untuk menjawab pertanyaan tentang jaminan, sehingga hasilnya berupa angka tanpa batas "
        "kesalahan.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 1 peta alat aproksimasi dan "
        "analisis galat.",
    ),
    s(
        "Alur kerja lengkap satu soal hampiran",
        "Pembaca mampu menjalankan alur kerja lima langkah untuk satu soal hampiran, mulai dari pemilihan titik "
        "sentuh sampai pelaporan batas galat.",
        [
            "Langkah satu sampai lima: titik sentuh, hampiran, galat, batas, dan laporan",
            "Pemeriksaan akhir bahwa batas galat tidak dilampaui",
            "Contoh alur lengkap untuk √(26)",
        ],
        "Alur kerja hampiran adalah urutan lima langkah yang dijalankan pada setiap soal hampiran. Urutan itu "
        "memastikan soal tidak berhenti pada angka tanpa keterangan ketelitian.",
        "Pertama pilih titik sentuh terdekat yang mudah dihitung, lalu susun hampirannya, kemudian hitung galat dan "
        "batasnya, dan tutup dengan laporan, misalnya √26 dari a = 25.",
        "Contoh: √26 dihampiri dari a = 25 dengan L(x) = 5 + (x − 25)/10 sehingga L(26) = 5,1, sedangkan nilai "
        "sebenarnya 5,09902 dan batas galat pada selang itu 0,01. Latihan: jalankan alur yang sama untuk ln 1,02.",
        "Pembahasan tidak menambah langkah lain; alur ini sudah mencakup kelima langkah yang dituntut buku ini.",
        "Subbab ini memakai Subbab A dan menjadi contoh baku Subbab C sampai E.",
        "Berhenti pada langkah kedua, sehingga hasilnya berupa angka tanpa keterangan ketelitian maupun batasnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 alur kerja "
        "hampiran.",
    ),
    s(
        "Alur kerja lengkap satu soal pembuktian",
        "Pembaca mampu menjalankan alur kerja empat langkah untuk soal pembuktian ketaksamaan atau kemonotonan, mulai "
        "dari fungsi bantu sampai kesimpulan.",
        [
            "Langkah satu sampai empat: fungsi bantu, titik awal, tanda turunan, kesimpulan",
            "Pemeriksaan selang keberlakuan sebelum menyimpulkan",
            "Contoh alur lengkap untuk e^x ≥ 1 + x",
        ],
        "Alur kerja pembuktian adalah urutan empat langkah yang dijalankan pada soal yang menuntut bukti, bukan "
        "taksiran. Urutan itu memastikan kesimpulan selalu disertai selang keberlakuannya.",
        "Pertama susun fungsi bantu, lalu periksa nilainya di titik awal, kemudian periksa tanda turunannya, dan "
        "tutup dengan kesimpulan berselang, misalnya e^x − 1 − x ≥ 0 untuk semua x.",
        "Contoh: untuk membuktikan e^x ≥ 1 + x, fungsi bantu e^x − 1 − x bernilai nol di 0, turunannya e^x − 1 "
        "berganti tanda di 0, sehingga ketaksamaannya berlaku untuk semua x. Latihan: jalankan alur yang sama untuk "
        "ln(1 + x) ≤ x.",
        "Pembahasan berbatas pada ketaksamaan satu fungsi bantu; soal yang menuntut lebih dari satu fungsi bantu "
        "dikerjakan bertahap dengan pola yang sama.",
        "Subbab ini memakai Bab 8 Subbab A dan menjadi contoh baku Subbab D.",
        "Menyimpulkan ketaksamaan tanpa menyebut selangnya, sehingga pernyataannya salah di luar selang itu.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 alur pembuktian ketaksamaan.",
    ),
    s(
        "Memilih antara menghampiri, menjamin, dan membuktikan",
        "Pembaca mampu memilih di antara tiga sikap kerja, yaitu menghampiri, menjamin, dan membuktikan, lalu "
        "menjelaskan akibat pemilihan yang keliru.",
        [
            "Menghampiri: menghasilkan angka dengan galat yang dilaporkan",
            "Menjamin: menghasilkan batas yang berlaku untuk semua titik",
            "Membuktikan: menghasilkan pernyataan yang berlaku di seluruh selang",
        ],
        "Tiga sikap kerja itu berbeda hasilnya. Menghampiri memberi satu angka, menjamin memberi batas, dan "
        "membuktikan memberi pernyataan umum, sehingga pertukaran di antaranya mengubah sifat hasil.",
        "Pertama periksa apa yang diminta soal, lalu pilih sikap kerjanya, kemudian periksa apakah hasilnya sesuai "
        "bentuk yang diminta, misalnya soal yang meminta bukti tidak dapat dijawab dengan satu angka hampiran.",
        "Contoh: soal \u201ctaksir √26\u201d dijawab dengan 5,099, soal \u201cjamin ketelitiannya\u201d dijawab "
        "dengan batas 0,01, dan soal \u201cbuktikan √(1 + x) ≤ 1 + x/2\u201d dijawab dengan fungsi bantu. Latihan: "
        "tentukan sikap kerja untuk soal \u201cperiksa apakah sin x ≤ x pada [0, 1]\u201d.",
        "Pembahasan tidak membahas soal yang menuntut ketiga sikap sekaligus; soal semacam itu dikerjakan bertahap "
        "dan tidak ditambah di sini.",
        "Subbab ini memakai Subbab A sampai C dan menjadi bahan daftar keputusan Subbab E.",
        "Menjawab soal pembuktian dengan satu contoh angka, sehingga pernyataannya tidak berlaku umum.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 1 perbedaan taksiran, jaminan, dan "
        "bukti.",
    ),
    s(
        "Daftar keputusan dan pemeriksaan akhir",
        "Pembaca mampu memakai daftar keputusan enam butir untuk memilih alat dan memeriksa hasil, lalu menjalankannya "
        "pada satu soal campuran.",
        [
            "Enam butir: jenis pertanyaan, titik sentuh, target akurasi, selang, alat, dan bentuk laporan",
            "Pemeriksaan akhir bahwa hasil sesuai bentuk yang diminta",
            "Contoh penerapan daftar itu pada satu soal campuran",
        ],
        "Daftar keputusan adalah rangkaian enam pertanyaan yang dijawab sebelum pekerjaan dimulai. Daftar itu "
        "menggabungkan pemilihan alat dengan penetapan selang dan bentuk laporan.",
        "Pertama tentukan jenis pertanyaannya, lalu tetapkan titik sentuh dan target akurasi bila perlu, kemudian "
        "tetapkan selang dan alatnya, dan terakhir tentukan bentuk laporannya.",
        "Contoh: soal \u201ctaksir ln 1,05 dan jamin ketelitiannya\u201d memilih hampiran linear dengan titik sentuh "
        "1, target 10⁻³, selang [1; 1,1], dan laporan berisi batas galat. Latihan: jalankan daftar keputusan untuk "
        "soal \u201cbuktikan x − x³/6 ≤ sin x pada [0, 1]\u201d.",
        "Pembahasan tidak menambah butir lain; keenam butir itu sudah mencakup seluruh keputusan yang dibahas pada "
        "buku ini.",
        "Subbab ini menutup Bab 18 dan menjadi bekal Bab 19.",
        "Melewati butir target akurasi, sehingga hasil akhirnya tidak dapat dinilai memadai atau tidak.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 pemeriksaan akhir pekerjaan analisis.",
    ),
    s(
        "Kasus batas: soal yang tidak dapat dijawab oleh alat mana pun dalam buku ini",
        "Pembaca mampu menunjukkan soal yang menuntut alat di luar cakupan buku ini, lalu menyebutkan ke mana soal "
        "itu diarahkan.",
        [
            "Contoh soal yang menuntut bentuk sisa Taylor untuk sembarang orde",
            "Contoh soal yang menuntut bukti formal epsilon-delta",
            "Pengarahan ke Buku 32 dan Buku 39",
        ],
        "Batas cakupan buku adalah kumpulan soal yang tidak dapat dijawab dengan alat yang dibangun di sini. "
        "Mengetahuinya penting agar pekerjaan tidak berhenti tanpa arah.",
        "Pertama periksa apakah soal menuntut jaminan orde tinggi atau bukti formal, lalu bila ya arahkan ke buku "
        "yang memuat alatnya, kemudian jelaskan alasannya, misalnya soal bentuk sisa orde lima diarahkan ke Buku 32.",
        "Contoh: soal \u201cbatasi galat hampiran orde lima\u201d tidak dapat dijawab dengan Bab 11 karena bentuk sisa "
        "umum ada di Buku 32, sedangkan bukti epsilon-delta ada di Buku 39. Latihan: arahkan soal \u201cbuktikan "
        "setiap fungsi kontinu di selang tertutup mencapai nilai maksimum\u201d ke buku yang tepat.",
        "Pembahasan berhenti pada pengarahan; isi buku tujuan tidak dijelaskan di sini karena menjadi cakupan buku "
        "itu sendiri.",
        "Subbab ini menutup Bab 18 dan menegaskan batas cakupan yang sudah dinyatakan pada awal buku.",
        "Memaksakan alat dari buku ini pada soal yang menuntutnya lebih, sehingga hasilnya berupa bukti yang tidak "
        "lengkap.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 batas antara "
        "hampiran bertingkat dan teorema Taylor.",
    ),
)
