# -*- coding: utf-8 -*-
"""bab05_c13.py — Bab 13 Buku 05: Aplikasi Optimasi dalam Teknik dan Desain."""

from _umum import bab, s

BAB = bab(
    "Aplikasi Optimasi dalam Teknik dan Desain",
    "Bab ini membawa optimasi ke masalah perancangan: dimensi komponen, kapasitas wadah, dan "
    "pemilihan ukuran yang tunduk pada batas kekuatan atau kenyamanan. Bedanya dengan Bab 7 "
    "ialah adanya batas rencana yang datang dari luar matematika, misalnya tinggi maksimum "
    "meja atau lendutan yang diizinkan, sehingga pemeriksaan batas menjadi wajib.",
    s(
        "Optimasi dimensi balok dengan kekuatan bahan sebagai kendala",
        "Pembaca mampu menentukan dimensi penampang balok yang paling ringan atau paling murah "
        "pada kekuatan lentur yang ditetapkan, lalu menyatakan asumsi kekuatannya.",
        [
            "Pernyataan kekuatan lentur balok persegi panjang sebanding lebar dikali kuadrat "
            "tinggi, yaitu b·h²",
            "Susunan fungsi bahan atau berat dari luas penampang yang harus memenuhi kekuatan itu",
            "Penyelesaian nisbah optimum h terhadap b pada luas penampang minimum",
        ],
        "Kekuatan lentur balok berpenampang persegi panjang sebanding dengan b·h², dengan b lebar "
        "dan h tinggi penampang. Pada kekuatan yang ditetapkan, b·h² tetap sehingga bahan "
        "terhemat ketika nisbah h/b sebesar mungkin di dalam batas rencana.",
        "Pertama tulis syarat kekuatan b·h² = K, lalu susun luas penampang A = b·h sebagai fungsi "
        "satu peubah, kemudian minimumkan A dengan turunan, misalnya K = 32 memberi b = 4 cm dan "
        "h = 8 cm untuk A = 32 cm².",
        "Contoh: balok berkekuatan b·h² = 32 cm³ memerlukan bahan paling sedikit pada b = 4 cm dan "
        "h = 8 cm, yaitu A = 32 cm², sedangkan b = 8 cm dan h = 2 cm memberi kekuatan yang sama "
        "dengan A = 16 cm² tetapi bentuk yang jauh lebih rendah. Latihan: tentukan b dan h pada "
        "K = 54 cm³ yang meminimumkan luas penampang bila h paling banyak 9 cm.",
        "Pembahasan berbatas pada penampang persegi panjang dan kekuatan lentur yang "
        "disederhanakan; penampang I dan perhitungan tegangan lengkap menjadi bahan cabang Teknik "
        "Sipil.",
        "Subbab ini memakai pola kendala-substitusi Bab 7 dan bahan kuadrat yang dipakai sudah "
        "dibangun pada Buku 01 Bab 5.",
        "Meminimumkan luas penampang tanpa memeriksa syarat kekuatan, sehingga balok yang "
        "dihasilkan terlalu lemah untuk bebannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
        "contoh kekuatan balok.",
    ),
    s(
        "Desain kemasan dengan bahan dan batas tinggi",
        "Pembaca mampu merancang kotak kemasan bervolume tetap yang paling hemat bahan sambil "
        "memenuhi batas tinggi yang ditetapkan pengiriman.",
        [
            "Susunan fungsi bahan kotak tertutup bervolume V, yaitu A(s) = 2s² + 4V/s",
            "Penerapan batas tinggi h ≤ H sebagai pembatas tambahan",
            "Penentuan apakah jawaban jatuh di titik kritis atau di batas tinggi",
        ],
        "Kemasan hemat bahan adalah kemasan yang luas permukaannya terkecil pada volume yang "
        "ditetapkan. Batas tinggi adalah syarat tambahan h ≤ H yang dapat memindahkan jawaban "
        "dari titik kritis ke batas.",
        "Pertama tentukan ukuran optimum tanpa batas tinggi, lalu periksa apakah tingginya "
        "memenuhi h ≤ H, kemudian bila tidak, pakai h = H dan hitung turunannya ulang, misalnya "
        "V = 1.000 cm³ memberi sisi 10 cm dan tinggi 10 cm",
        "Contoh: kotak bervolume 1.000 cm³ paling hemat bahan berukuran 10 × 10 × 10 cm, tetapi "
        "bila tinggi maksimum 8 cm maka ukuran terbaik menjadi 11,18 × 11,18 × 8 cm dengan bahan "
        "sekitar 608 cm². Latihan: tentukan ukuran hemat bahan untuk volume 512 cm³ bertinggi "
        "paling banyak 4 cm.",
        "Pembahasan berbatas pada kotak bersisi tegak dan bahan seragam; kemasan bersisi miring, "
        "bertutup dalam, dan bergaya lipat menjadi bahan cabang Teknik Mesin.",
        "Subbab ini melanjutkan Subbab B Bab 7 dengan tambahan batas rencana, dan menjadi contoh "
        "baku pemeriksaan batas yang dipakai pada Bab 19.",
        "Memakai ukuran optimum tanpa batas lalu mengabaikan batas pengiriman, sehingga rancangan "
        "tidak dapat dipakai.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §3.4 masalah desain "
        "kemasan.",
    ),
    s(
        "Ukuran talang dan saluran dengan penampang optimum",
        "Pembaca mampu menentukan ukuran penampang talang atau saluran yang mengalirkan air "
        "terbanyak pada bahan yang tersedia, lalu menyatakan asumsi alirannya.",
        [
            "Susunan luas penampang talang dari selembar bahan panjang tetap",
            "Pemakaian asumsi aliran yang sebanding luas penampang, bukan keliling basah",
            "Penentuan ukuran optimum beserta pemeriksaan batas panjang lembaran",
        ],
        "Penampang optimum talang adalah penampang dengan luas terbesar pada panjang bahan yang "
        "tetap. Banyaknya air yang mengalir dianggap sebanding dengan luas penampang itu, "
        "sehingga masalahnya menjadi masalah luas maksimum.",
        "Pertama tulis keliling basah sebagai panjang bahan tetap, lalu nyatakan luas penampang "
        "sebagai fungsi satu sudut atau satu panjang, kemudian maksimumkan dengan turunan, "
        "misalnya lembaran 12 cm dilipat menjadi talang bersisi tegak memberi lebar 6 cm dan "
        "tinggi 3 cm dengan luas 18 cm².",
        "Contoh: lembaran 12 cm yang dilipat menjadi penampang persegi panjang bersisi tegak "
        "memberi luas terbesar 18 cm² pada lebar 6 cm dan tinggi 3 cm. Latihan: tentukan ukuran "
        "penampang terbesar bila lebar lembarannya 20 cm.",
        "Asumsi aliran sebanding luas penampang hanya berlaku pada kemiringan dan kekasaran yang "
        "sama; perhitungan debit sesungguhnya memakai rumus hidraulika yang menjadi bahan cabang "
        "Teknik Sipil.",
        "Subbab ini memakai pola luas maksimum Bab 7 Subbab A dan menjadi contoh asumsi "
        "penyederhanaan yang wajib dinyatakan pada kalimat jawaban.",
        "Memaksimumkan luas penampang tanpa menyatakan asumsi aliran, sehingga hasilnya dipakai "
        "untuk menyimpulkan debit yang tidak pernah dihitung.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.7 masalah penampang talang.",
    ),
    s(
        "Optimasi kekakuan dan berat pada batang penopang",
        "Pembaca mampu menentukan sudut penopang yang membuat gaya pada batang paling kecil, "
        "lalu menjelaskan mengapa sudut itu bukan sudut yang paling mudah dipasang.",
        [
            "Susunan gaya batang sebagai fungsi sudut penopang terhadap mendatar",
            "Penentuan sudut yang meminimumkan gaya tarik atau tekan batang",
            "Pembandingan sudut optimum dengan batas pemasangan yang praktis",
        ],
        "Gaya pada batang penopang bergantung pada sudutnya terhadap mendatar. Sudut optimum "
        "adalah sudut yang membuat gaya batang paling kecil, dan sudut itu belum tentu dapat "
        "dipasang pada bangunan nyata.",
        "Pertama nyatakan komponen gaya dari keseimbangan, lalu susun besar gaya batang sebagai "
        "fungsi sudut, kemudian cari sudut yang meminimumkannya, misalnya gaya batang sebanding "
        "1/sin θ sehingga θ = 90° memberi gaya terkecil tetapi pemasangan tegak jarang praktis.",
        "Contoh: batang penopang yang menahan beban 100 kg pada sudut 30° menerima gaya sekitar "
        "200 kg, sedangkan pada sudut 60° gayanya sekitar 115 kg. Latihan: tentukan sudut yang "
        "membuat gaya batang paling kecil bila batas pemasangan sudutnya antara 30° dan 60°.",
        "Pembahasan berbatas pada keseimbangan gaya dua dimensi dengan satu batang; rangka batang "
        "banyak titik simpul memerlukan aljabar linear dan menjadi bahan cabang Teknik Sipil.",
        "Subbab ini memakai trigonometri dari Buku 01 Bab 15 dan pola penentuan optimum pada "
        "selang tertutup dari Bab 4.",
        "Memilih sudut tegak karena memberi gaya terkecil, tanpa memeriksa apakah sudut itu dapat "
        "dipasang dan apakah bahannya tersedia.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.7 "
        "contoh gaya pada penopang.",
    ),
    s(
        "Kasus batas: faktor keamanan yang menggeser jawaban optimum",
        "Pembaca mampu menerapkan faktor keamanan pada hasil optimasi dan menjelaskan akibatnya "
        "terhadap ukuran akhir yang dipilih.",
        [
            "Pengertian faktor keamanan sebagai pengali pada beban atau pembagi pada kekuatan",
            "Pergeseran ukuran optimum ketika faktor keamanan diterapkan",
            "Penyusunan kalimat kesimpulan yang menyebut ukuran akhir beserta faktor keamanannya",
        ],
        "Faktor keamanan adalah bilangan lebih besar dari satu yang dipakai mengalikan beban "
        "rencana atau membagi kekuatan izin. Penerapannya membuat ukuran komponen membesar dari "
        "ukuran optimum teoretis.",
        "Pertama hitung ukuran optimum pada beban nominal, lalu kalikan beban itu dengan faktor "
        "keamanan, kemudian hitung ulang ukuran dan sebutkan keduanya, misalnya balok dengan "
        "K = 32 cm³ pada faktor keamanan 1,5 menuntut K = 48 cm³.",
        "Contoh: balok yang pada beban nominal cukup dengan b = 4 cm dan h = 8 cm memerlukan "
        "b = 4,62 cm dan h = 9,24 cm bila faktor keamanannya 1,5, karena K naik dari 32 menjadi "
        "48 cm³. Latihan: tentukan ukuran balok pada faktor keamanan 2 untuk beban nominal yang "
        "sama.",
        "Pembahasan berbatas pada faktor keamanan tunggal yang dikalikan pada beban; aturan "
        "keamanan bangunan yang memuat beberapa faktor sekaligus menjadi bahan cabang Teknik "
        "Sipil.",
        "Subbab ini menutup Bab 13 dan menyiapkan Bab 19 tentang sensitivitas, karena faktor "
        "keamanan adalah salah satu parameter yang perubahannya diuji di sana.",
        "Menerapkan faktor keamanan pada hasil akhir luas penampang, bukan pada beban, sehingga "
        "bentuk penampangnya tidak lagi optimum.",
        "Chiang dan Wainwright, *Fundamental Methods of Mathematical Economics* 4e, McGraw-Hill "
        "(2005), Bab 9 pengaruh parameter pada nilai optimum sebagai pola analisis sensitivitas.",
    ),
)
