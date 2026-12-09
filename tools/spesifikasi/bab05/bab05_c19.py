# -*- coding: utf-8 -*-
"""bab05_c19.py — Bab 19 Buku 05: Kasus Batas dan Analisis Sensitivitas."""

from _umum import bab, s

BAB = bab(
    "Kasus Batas dan Analisis Sensitivitas",
    "Bab ini menguji ketahanan jawaban optimasi: seberapa besar jawaban berubah ketika parameter "
    "model bergeser, kapan jawaban berpindah dari titik kritis ke batas, dan kapan jawaban tidak "
    "ada sama sekali. Alat yang dipakai tetap turunan; analisis statistik atas ketidakpastian "
    "parameter tidak dibahas dan menjadi bahan cabang Statistika.",
    s(
        "Analisis sensitivitas dengan menurunkan jawaban terhadap parameter",
        "Pembaca mampu menghitung seberapa cepat jawaban optimum berubah ketika satu parameter "
        "model berubah, dengan menurunkan titik optimum terhadap parameter itu.",
        [
            "Penulisan titik optimum sebagai fungsi parameter, misalnya x*(k) untuk kendala bertanda k",
            "Penurunan x*(k) terhadap k sebagai ukuran kepekaan",
            "Penerapan pada biaya bahan dan pada kendala keliling",
        ],
        "Analisis sensitivitas adalah pemeriksaan perubahan jawaban optimum ketika parameter model "
        "bergeser. Kepekaannya diukur oleh turunan titik optimum terhadap parameter, ditulis "
        "dx*/dk.",
        "Pertama tulis titik optimum sebagai fungsi parameter, lalu turunkan terhadap parameter, "
        "kemudian hitung nilainya pada parameter yang berlaku, misalnya meminimumkan A = 2s² + "
        "4V/s memberi s* = V^{1/3} sehingga ds*/dV = (1/3)V^{−2/3}.",
        "Contoh: pada kemasan bervolume V, titik optimum s* = V^{1/3}; bila V = 1.000 cm³ maka "
        "s* = 10 cm dan kenaikan volume sebesar 1 cm³ hanya menaikkan s* sekitar 0,033 cm. Latihan: "
        "hitung kepekaan s* terhadap V pada V = 512 cm³.",
        "Pembahasan berbatas pada satu parameter dan fungsi sederhana; kepekaan terhadap beberapa "
        "parameter sekaligus dengan matriks dan analisis statistik atas ketidakpastian menjadi "
        "bahan cabang Statistika dan Buku 18 Bab 8.",
        "Subbab ini memakai pengali Lagrange Bab 15 Subbab D sebagai pembanding, dan menjadi alat "
        "utama pada Bab 19.",
        "Menyimpulkan model tidak sensitif karena nilainya hanya berubah sedikit, tanpa "
        "menghitung turunannya pada parameter yang sebenarnya berubah.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 9 analisis statika komparatif.",
    ),
    s(
        "Pergeseran jawaban dari titik kritis ke batas",
        "Pembaca mampu menentukan nilai parameter ambang tempat jawaban berpindah dari titik "
        "kritis interior ke batas, lalu menyebutkan ambang itu secara eksplisit.",
        [
            "Contoh batas tinggi kemasan yang mulai aktif pada nilai H tertentu",
            "Penentuan ambang H tempat jawaban berpindah",
            "Pernyataan kesimpulan yang menyebut dua daerah perilaku",
        ],
        "Nilai parameter ambang adalah nilai parameter tempat jawaban optimum berpindah jenis, "
        "misalnya dari titik kritis interior ke batas. Di bawah ambang, jawaban interior; di atas "
        "ambang, jawaban di batas.",
        "Pertama cari jawaban tanpa batas sebagai fungsi parameter, lalu cari nilai parameter yang "
        "membuat jawaban itu tepat menyentuh batas, kemudian bandingkan dengan nilai di batas untuk "
        "parameter di atasnya, misalnya kemasan 1.000 cm³ memberi tinggi 10 cm sehingga ambangnya "
        "H = 10 cm.",
        "Contoh: pada kemasan bervolume 1.000 cm³, batas tinggi H mulai aktif pada H = 10 cm; untuk "
        "H ≥ 10 cm jawabannya interior dengan s ≈ 10 cm, sedangkan untuk H < 10 cm jawabannya di "
        "batas dengan s = √(250/H). Latihan: tentukan ambang batas tinggi untuk volume 512 cm³.",
        "Pembahasan berbatas pada satu batas sederhana; kasus beberapa batas yang aktif bersamaan "
        "memerlukan syarat komplementer yang menjadi bahan Buku 18 Bab 8.",
        "Subbab ini menghubungkan pemeriksaan batas pada Bab 7, Bab 9, dan Bab 13 menjadi satu "
        "kerangka analisis.",
        "Melaporkan jawaban di batas sebagai jawaban interior, sehingga pembaca tidak mengetahui "
        "bahwa kendalanya aktif.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 12 kendala aktif "
        "dan pengaruhnya pada penyelesaian.",
    ),
    s(
        "Jawaban yang tidak ada dan daerah layak kosong",
        "Pembaca mampu menunjukkan keadaan ketika masalah optimasi tidak mempunyai jawaban, "
        "membedakan sebabnya, dan menyatakan kesimpulan yang tepat.",
        [
            "Tiga sebab: daerah layak kosong, fungsi tak terbatas, dan nilai terbaik tidak tercapai",
            "Contoh tabung bervolume besar dengan bahan terbatas",
            "Pernyataan kesimpulan yang menyebut sebab, bukan hanya ketiadaan jawaban",
        ],
        "Masalah tanpa jawaban adalah masalah yang tidak mempunyai titik optimum pada daerah "
        "layaknya. Sebabnya dapat berupa daerah layak kosong, fungsi yang membesar tanpa batas di "
        "dalam daerah layak, atau nilai terbaik yang hanya didekati.",
        "Pertama periksa apakah ada titik yang memenuhi semua kendala, lalu periksa batas nilai "
        "fungsi di daerah layak, kemudian nyatakan sebab ketiadaan jawaban, misalnya tabung "
        "bervolume 10.000 cm³ dengan bahan paling banyak 500 cm² tidak mungkin dibuat.",
        "Contoh: tabung bervolume 10.000 cm³ memerlukan bahan paling sedikit sekitar 2.400 cm² pada "
        "keadaan optimum, sehingga batas bahan 500 cm² membuat daerah layaknya kosong. Latihan: "
        "periksa apakah kotak bervolume 1.000 cm³ dengan bahan paling banyak 400 cm² dapat dibuat.",
        "Pembahasan dibatasi pada penandaan tiga sebab; perlakuan formal daerah layak sebagai "
        "himpunan penyelesaian sistem pertidaksamaan menjadi bahan Buku 01 Bab 2 dan Buku 18.",
        "Subbab ini menutup rangkaian pemeriksaan atas jawaban, dan menjadi pemeriksaan pertama "
        "yang harus dijalankan sebelum optimasi dimulai.",
        "Melaporkan jawaban dari titik kritis walaupun tidak ada titik yang memenuhi semua kendala, "
        "sehingga jawaban itu tidak dapat dilaksanakan.",
        "Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 4 "
        "daerah layak kosong dan ketakterbatasan masalah.",
    ),
    s(
        "Ketahanan hasil terhadap galat pembulatan",
        "Pembaca mampu menjelaskan mengapa jawaban optimasi dapat kehilangan ketelitian karena "
        "pembulatan, dan memeriksa ketahanannya dengan mengubah angka masukan sedikit.",
        [
            "Perbedaan perilaku fungsi di dekat titik optimum yang umumnya datar",
            "Contoh fungsi kuadrat yang nilainya berubah sangat sedikit di sekitar puncak",
            "Pemeriksaan ketahanan dengan mengubah masukan sebesar satu persen",
        ],
        "Ketahanan hasil adalah sifat jawaban yang tidak berubah banyak ketika masukan berubah "
        "sedikit. Fungsi yang datar di dekat titik optimum menghasilkan nilai optimum yang tahan, "
        "tetapi titik optimumnya sendiri dapat bergeser cukup jauh.",
        "Pertama ubah satu angka masukan sebesar satu persen, lalu hitung ulang jawaban, kemudian "
        "bandingkan kedua hasilnya, misalnya laba maksimum pada model permintaan linear berubah "
        "kurang dari satu persen ketika biaya per unit naik satu persen.",
        "Contoh: pada π(q) = −0,5q² + 17q − 10, kenaikan biaya per unit dari 3 menjadi 3,03 "
        "menggeser q optimum dari 17 menjadi 16,985 dan menurunkan laba maksimum hanya sekitar "
        "0,255. Latihan: periksa ketahanan q optimum bila biaya per unit turun satu persen.",
        "Pembahasan berbatas pada pemeriksaan berangka; analisis galat yang dibuktikan dan galat "
        "pembulatan pada hitungan desimal menjadi bahan Buku 08 Bab 14.",
        "Subbab ini menghubungkan optimasi dengan pembahasan galat Buku 08 dan menutup pemeriksaan "
        "ketahanan Bab 19.",
        "Menyimpulkan jawaban tidak tahan karena nilai fungsinya berubah, padahal yang penting "
        "ialah besar perubahannya dibandingkan dengan besar perubahan masukan.",
        "Burden, Faires, dan Burden, *Numerical Analysis* 10e, Cengage (2016), Bab 1.2 galat "
        "pembulatan dan kepekaan hasil.",
    ),
    s(
        "Laporan sensitivitas: menyusun kesimpulan yang dapat diperiksa",
        "Pembaca mampu menyusun laporan singkat hasil analisis sensitivitas yang memuat parameter "
        "yang diuji, besar pergeseran, dan kesimpulan tindakan yang disarankan.",
        [
            "Susunan laporan tiga bagian: parameter yang diuji, hasil pergeseran, dan tindakan",
            "Contoh laporan pada model keuntungan Bab 9 dan model kemasan Bab 13",
            "Pemeriksaan bahwa setiap angka pada laporan dapat ditelusuri ke perhitungan",
        ],
        "Laporan sensitivitas adalah catatan hasil pengujian parameter yang menyebut nilai awal, "
        "nilai uji, jawaban pada kedua keadaan, dan kesimpulan yang diambil dari perbandingan itu.",
        "Pertama tetapkan parameter yang diuji beserta rentangnya, lalu catat jawaban pada setiap "
        "nilai uji, kemudian susun kesimpulan berupa tindakan yang masih aman, misalnya biaya per "
        "unit boleh naik sampai 4 sebelum laba puncak turun di bawah batas rencana.",
        "Contoh: pada π(q) = −0,5q² + (20 − c)q − 10 dengan c biaya per unit, q optimum = 10 − c/2 "
        "sehingga kenaikan c sebesar 1 menurunkan q optimum 0,5 unit dan laba maksimum sekitar 0,25. "
        "Latihan: susun laporan sensitivitas untuk kemasan bervolume tetap terhadap perubahan "
        "volume sebesar lima persen.",
        "Laporan di sini bersifat kualitatif dan berangka sederhana; penyajian statistik dan "
        "selang kepercayaan atas ketidakpastian parameter menjadi bahan cabang Statistika.",
        "Subbab ini merangkum Bab 19 dan menyiapkan laporan studi kasus terpadu pada Bab 20.",
        "Menuliskan kesimpulan tindakan tanpa menyebut angka parameter yang diuji, sehingga "
        "kesimpulannya tidak dapat diperiksa ulang.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 penafsiran hasil "
        "optimasi pada konteks terapan.",
    ),
)
