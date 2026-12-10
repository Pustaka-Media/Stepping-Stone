# -*- coding: utf-8 -*-
"""bab08_c19.py — Bab 19 Buku 08: Studi Kasus: Memilih Aproksimasi yang Tepat."""

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Memilih Aproksimasi yang Tepat",
    "Bab ini membandingkan beberapa tingkat aproksimasi pada satu masalah nyata dan menentukan pilihan yang paling "
    "efisien. Spesifikasi kasusnya ditetapkan lebih dahulu, yaitu satu acuan analitik sebagai pembanding verifikasi "
    "hasil aproksimasi, sehingga penutup buku ini berakhir pada satu keputusan yang dapat diperiksa.",
    s(
        "Spesifikasi kasus dan acuan analitik",
        "Pembaca mampu menetapkan spesifikasi kasus pemilihan aproksimasi, yaitu besaran yang ditaksir, target "
        "akurasi, dan acuan analitiknya.",
        [
            "Penetapan besaran yang ditaksir dan target akurasinya",
            "Penetapan acuan analitik sebagai pembanding",
            "Contoh penaksiran √(1,2) dengan target galat 10⁻⁴",
        ],
        "Spesifikasi kasus adalah penetapan lebih dahulu apa yang ditaksir dan dengan ketelitian berapa. Acuan "
        "analitik adalah nilai yang dianggap benar dan dipakai untuk memeriksa hasil hampiran.",
        "Pertama tetapkan besarannya, lalu tetapkan target akurasinya, kemudian pilih acuan yang dapat dihitung "
        "dengan teliti, misalnya √(1,2) dengan acuan 1,0954451.",
        "Contoh: √(1,2) ditaksir dengan target galat 10⁻⁴ dan acuan analitik 1,0954451 dari perangkat hitung yang "
        "teliti. Latihan: tetapkan spesifikasi untuk ln 1,3 dan tuliskan acuannya.",
        "Pembahasan hanya menetapkan spesifikasi; perhitungan acuan dengan perangkat tidak dibahas karena bukan inti "
        "persoalan.",
        "Subbab ini memakai daftar keputusan Bab 18 Subbab E dan menjadi dasar Subbab B sampai F.",
        "Memilih acuan dari hampiran yang sedang diuji, sehingga pemeriksaan menjadi berputar.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 acuan analitik dan verifikasi.",
    ),
    s(
        "Membandingkan tingkat aproksimasi pada satu titik",
        "Pembaca mampu membandingkan galat hampiran linear, kuadrat, dan kubik pada satu titik, lalu memilih tingkat "
        "yang memenuhi target.",
        [
            "Penghitungan galat ketiga tingkat pada titik yang sama",
            "Pemilihan tingkat terkecil yang memenuhi target",
            "Contoh √(1,2) pada tiga tingkat",
        ],
        "Perbandingan tingkat adalah kegiatan menghitung beberapa hampiran pada satu titik dengan target yang sama. "
        "Tingkat dipilih sekecil mungkin, yaitu tingkat terkecil yang galatnya sudah di bawah target.",
        "Pertama hitung hampiran setiap tingkat, lalu hitung galatnya terhadap acuan, kemudian pilih tingkat "
        "terkecil yang memenuhi target, misalnya untuk target 10⁻⁴ tingkat kuadrat sudah cukup.",
        "Contoh: √(1,2) memberi galat sekitar 0,00466 pada hampiran linear, 0,000163 pada kuadrat, dan 0,0005 pada "
        "kubik dengan suku x³ bertanda keliru. Latihan: bandingkan tiga tingkat untuk ln 1,3 dengan target 10⁻³.",
        "Pembahasan hanya membandingkan tingkat satu sampai tiga; tingkat lebih tinggi menuntut teorema Taylor dan "
        "menjadi bahan Buku 32.",
        "Subbab ini memakai Bab 11 Subbab A dan B serta Subbab A bab ini, lalu menjadi bahan Subbab C.",
        "Memilih tingkat tertinggi tanpa alasan, padahal tingkat yang lebih rendah sudah memenuhi target.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 perbandingan tingkat "
        "hampiran.",
    ),
    s(
        "Menetapkan radius pemakaian untuk target yang dipilih",
        "Pembaca mampu menetapkan radius pemakaian hampiran terpilih pada target akurasi kasus ini, lalu "
        "memeriksanya terhadap titik yang hendak dihitung.",
        [
            "Penyusunan batas galat sebagai fungsi jarak",
            "Penyelesaian ketaksamaan untuk memperoleh radius",
            "Contoh radius untuk tingkat kuadrat dengan target 10⁻⁴",
        ],
        "Radius pemakaian pada kasus ini adalah jarak terjauh yang masih memenuhi target 10⁻⁴. Radius itu ditetapkan "
        "dari batas galat tingkat terpilih, bukan dari tingkat lainnya.",
        "Pertama susun batas galat tingkat terpilih, lalu selesaikan ketaksamaannya terhadap jarak, kemudian periksa "
        "apakah titik yang dihitung berada di dalam radius itu, misalnya jarak 0,2 masih memenuhi target.",
        "Contoh: untuk tingkat kuadrat √(1 + x) dengan batas M = 3/8, target 10⁻⁴ tercapai bila |x| ≤ 0,086, sehingga "
        "x = 0,2 memerlukan tingkat kubik. Latihan: tentukan radius tingkat kubik untuk target 10⁻⁵.",
        "Pembahasan hanya memakai batas galat tingkat tiga; penetapan radius untuk orde lebih tinggi memakai pola "
        "yang sama dengan bentuk sisa Buku 32.",
        "Subbab ini memakai Bab 16 Subbab C dan menjadi bahan keputusan Subbab D.",
        "Menetapkan radius dari galat sebenarnya di satu titik, sehingga radiusnya terlalu kecil atau terlalu besar.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 radius pemakaian pada target "
        "akurasi.",
    ),
    s(
        "Memilih pilihan paling efisien beserta alasannya",
        "Pembaca mampu memilih tingkat hampiran yang paling efisien untuk kasus ini, lalu menuliskan alasannya secara "
        "singkat dan dapat diperiksa.",
        [
            "Kriteria efisiensi: tingkat terkecil yang memenuhi target pada radius yang dibutuhkan",
            "Perbandingan biaya hitung antar-tingkat",
            "Contoh keputusan akhir untuk √(1,2) dengan target 10⁻⁴",
        ],
        "Efisiensi hampiran adalah perbandingan antara ketelitian yang dicapai dan usaha hitung yang diperlukan. "
        "Hampiran paling efisien adalah yang memenuhi target dengan tingkat dan usaha paling kecil.",
        "Pertama kumpulkan tingkat yang memenuhi target, lalu bandingkan usaha hitungnya, kemudian pilih yang paling "
        "sederhana, misalnya tingkat kuadrat dipilih karena hanya menuntut satu turunan kedua tambahan.",
        "Contoh: untuk √(1,2) dengan target 10⁻⁴, tingkat kuadrat memenuhi target dan hanya menuntut nilai f″ di titik "
        "sentuh, sehingga dipilih tanpa perlu tingkat kubik. Latihan: tentukan pilihan efisien untuk ln 1,3 dengan "
        "target 10⁻⁴.",
        "Pembahasan tidak membahas biaya hitung perangkat secara rinci; biaya diukur dari banyaknya turunan yang "
        "harus dihitung, bukan dari waktu komputasi.",
        "Subbab ini memakai Subbab B dan C dan menjadi keputusan akhir kasus.",
        "Memilih tingkat tertinggi karena dianggap selalu lebih akurat, padahal targetnya sudah terpenuhi pada "
        "tingkat lebih rendah.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 1 pertimbangan efisiensi pada "
        "aproksimasi.",
    ),
    s(
        "Memverifikasi hasil terhadap acuan analitik",
        "Pembaca mampu memverifikasi hampiran terpilih terhadap acuan analitik, lalu menyatakan hasilnya beserta "
        "batas galatnya.",
        [
            "Perbandingan hasil hampiran dengan acuan",
            "Pernyataan hasil beserta batas galat dan satuannya",
            "Pemeriksaan bahwa batas galat memang tidak dilampaui",
        ],
        "Verifikasi terhadap acuan adalah langkah terakhir yang memastikan hampiran terpilih benar-benar memenuhi "
        "target. Hasilnya dinyatakan sebagai nilai hampiran beserta batas galatnya.",
        "Pertama hitung hampiran terpilih, lalu bandingkan dengan acuan, kemudian nyatakan hasilnya beserta batas "
        "galat, misalnya 1,0954 dengan batas 0,0002.",
        "Contoh: hampiran kuadrat √(1,2) memberi 1,095375, sedangkan acuannya 1,0954451 sehingga galatnya 0,00007 dan "
        "batas yang dinyatakan 0,0002 memang tidak dilampaui. Latihan: verifikasi hampiran ln 1,3 yang Anda pilih.",
        "Pembahasan hanya memakai perbandingan langsung dengan acuan; analisis galat yang lebih rinci sudah dibahas "
        "pada Bab 14.",
        "Subbab ini memakai Subbab D dan menjadi bahan Subbab F.",
        "Menyatakan batas galat lebih kecil daripada galat sebenarnya, sehingga jaminannya tidak sah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.10 verifikasi hasil "
        "hampiran.",
    ),
    s(
        "Kasus batas: target yang tidak dapat dicapai dengan tingkat tiga",
        "Pembaca mampu menunjukkan keadaan ketika target akurasi tidak tercapai pada tingkat tiga di dalam radius "
        "yang dibutuhkan, lalu menentukan jalan keluar yang tersedia.",
        [
            "Contoh target 10⁻¹² dengan radius 0,5",
            "Jalan keluar: menambah tingkat, memperkecil radius, atau memakai acuan lain",
            "Pernyataan batas cakupan buku pada keadaan itu",
        ],
        "Target yang tidak tercapai adalah keadaan ketika batas galat tingkat tiga masih di atas target di dalam "
        "radius yang dibutuhkan. Pada keadaan itu pilihannya menambah tingkat, memperkecil radius, atau mengakui soal "
        "itu di luar cakupan buku.",
        "Pertama hitung batas galat tingkat tiga pada radius yang diminta, lalu bandingkan dengan target, kemudian "
        "tentukan jalan keluarnya, misalnya target 10⁻¹² menuntut tingkat jauh lebih tinggi.",
        "Contoh: target 10⁻¹² pada radius 0,5 tidak tercapai dengan tingkat tiga, sehingga soal itu diarahkan ke Buku "
        "32 untuk bentuk sisa umum. Latihan: tentukan tingkat yang diperlukan untuk target 10⁻⁸ pada radius 0,1.",
        "Pembahasan berhenti pada pengarahan; penambahan tingkat secara umum menuntut teorema Taylor dan menjadi "
        "bahan Buku 32.",
        "Subbab ini menutup buku dengan keputusan yang jujur tentang batas alat yang dibangun.",
        "Memaksakan tingkat tiga untuk target yang jauh lebih kecil, sehingga laporan menjanjikan ketelitian yang "
        "tidak dicapai.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), §1.3 batas ketelitian metode "
        "aproksimasi.",
    ),
)
