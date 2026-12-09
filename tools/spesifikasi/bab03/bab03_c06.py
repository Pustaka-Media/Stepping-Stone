# -*- coding: utf-8 -*-
"""bab03_c06.py — Bab 6 Buku 03: Teorema apit dan batas geometris."""

from _umum import bab, s

BAB = bab(
    "Teorema apit dan batas geometris",
    "Sebuah fungsi dijepit di antara dua fungsi yang limitnya sudah diketahui, dan rantai "
    "ketaksamaan dari perbandingan luas pada lingkaran satuan ditelusuri sebagai sumber "
    "penjepitnya, dan pembaca mampu menyusun dua penjepit yang layak, menolak usulan penjepit "
    "yang ketaksamaannya berbalik pada sebagian selang, serta memakai teorema apit pada fungsi "
    "yang berosilasi dengan amplitudo meredam, dan Teorema apit diterima sebagai pernyataan jadi "
    "dan penurunannya dari sifat dasar bilangan real tidak dikerjakan di sini. Teorema apit tidak "
    "dibuktikan dari kelengkapan di sini dan pembuktiannya tuntas di: Buku 39 Bab 1; limit "
    "trigonometri yang memakainya didefinisikan pada Bab 7 buku ini.",
    s(
        "Bunyi teorema apit dan kelonggaran syaratnya pada selang berlubang",
        "Menyatakan teorema apit beserta syarat ketaksamaannya dan menegaskan bahwa ketaksamaan itu "
        "cukup berlaku pada suatu selang sekitar titik, bukan di mana-mana",
        [
            "Bunyi teorema dengan tiga fungsi",
            "Syarat ketaksamaan pada selang berlubang",
            "Kesimpulan limit fungsi tengah dari limit kedua penjepitnya",
        ],
        "Teorema apit menyatakan bahwa bila g(x) ≤ f(x) ≤ h(x) pada suatu selang sekitar a kecuali "
        "mungkin di a, dan lim g = lim h = L, maka lim f = L juga. penjepit bawah g(x) = −x²; "
        "penjepit atas h(x) = x²; fungsi tengah f(x) = x² sin(1/x) dengan x ≠ 0.",
        "Pertama tulis −x² ≤ x² sin(1/x) ≤ x² untuk x ≠ 0, lalu hitung limit kedua penjepitnya yaitu "
        "−0² = 0 dan 0² = 0, kemudian terapkan teoremanya dan simpulkan limit fungsi tengahnya 0, "
        "selanjutnya uji pada x = 0,1 yang memberi −0,01 ≤ −0,00544021 ≤ 0,01",
        "Contoh: Contoh pertama memakai x² sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi "
        "−0,00544021 dan x = 0,01 memberi −0,00005064; contoh kedua memakai kedua penjepitnya yang "
        "berlaku pada selang (−0,1; 0,1) tanpa titik nol dengan −x² = −0,01 dan x² = 0,01 di ujung "
        "selang. Latihan: tentukan lim x→0 x² sin(1/x) memakai teorema apit.",
        "Teorema dinyatakan lalu dipakai pada satu fungsi berosilasi, sedangkan pembuktian teorema "
        "yang bersandar pada sifat kelengkapan tidak diturunkan di subbab ini. Ketaksamaan penjepit "
        "hanya dituntut pada selang sekitar titik, sedangkan pembuktian teorema apit dari sifat "
        "kelengkapan tidak dibahas di sini karena tuntas di: Buku 39 Bab 1.",
        "Bab 4 buku ini menyediakan kerangka argumentasi sahnya, sedangkan pertidaksamaan segitiga "
        "sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2",
        "Menuntut ketaksamaan penjepit berlaku untuk semua x real padahal cukup pada selang sekitar "
        "titik; memakai dua penjepit yang limitnya berbeda lalu tetap menyimpulkan limit fungsi "
        "tengah; melupakan syarat x ≠ 0 pada fungsi yang memuat 1/x",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.",
    ),
    s(
        "Memilih dua fungsi penjepit yang limitnya sudah diketahui",
        "Melatih pemilihan dua fungsi penjepit yang limitnya sudah diketahui lebih dulu, karena "
        "teorema apit hanya bekerja bila kedua ujungnya menuju bilangan yang sama",
        [
            "Sumber penjepit dari keterbatasan fungsi trigonometri",
            "Penjepit berbentuk polinomial",
            "Pemeriksaan bahwa kedua limit ujungnya benar-benar sama",
        ],
        "Penjepit sah adalah pasangan fungsi yang limitnya di titik itu sama dan yang ketaksamaannya "
        "benar pada suatu selang sekitar titik tersebut. |sin(1/x)| ≤ 1 untuk x ≠ 0 sehingga −x² ≤ x² "
        "sin(1/x) ≤ x²; pasangan lainnya cos x ≤ sin x / x ≤ 1 untuk 0 < |x| < π/2.",
        "Pertama mulai dari −1 ≤ sin(1/x) ≤ 1, lalu kalikan ketiga ruas dengan x² yang tidak negatif "
        "sehingga −x² ≤ x² sin(1/x) ≤ x², kemudian hitung limit kedua ujungnya yaitu 0 dan 0, "
        "selanjutnya bandingkan dengan pasangan cos x ≤ sin x / x ≤ 1 yang pada x = 0,1 memberi "
        "0,99500417 ≤ 0,99833417 ≤ 1 dan simpulkan kedua ujungnya menuju 1",
        "Contoh: Contoh pertama memakai penjepit ±x² yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi "
        "−0,0001 ≤ −0,00005064 ≤ 0,0001; contoh kedua memakai penjepit cos x dan 1 yang berlaku untuk "
        "0 < |x| < π/2 dengan x = 0,01 memberi 0,99995000 ≤ 0,99998333 ≤ 1. Latihan: tentukan lim x→0 "
        "x cos(1/x) dan sebutkan kedua fungsi pengapitnya.",
        "Dua pasangan penjepit dibandingkan pada satu fungsi sasaran, sedangkan penentuan limit "
        "fungsi rasional di tak hingga tidak diturunkan di subbab ini. Fungsi sasarannya berupa "
        "faktor terbatas yang dikalikan faktor menuju nol dengan x² ≥ 0 sehingga tanda tidak "
        "berbalik, sedangkan perilaku fungsi rasional di tak hingga tidak dibahas di sini karena "
        "tuntas di: bab perilaku tak hingga dua arah yang didefinisikan pada Bab 12 buku ini.",
        "Subbab A di bab ini menyatakan syarat teoremanya, sedangkan suku, koefisien, dan derajat "
        "polinomial sebagai sumber penjepit dijelaskan di Buku 01 Bab 5",
        "Memilih penjepit yang limitnya tidak sama sehingga teorema apit tidak dapat dipakai; "
        "mengalikan ketaksamaan dengan faktor yang bisa negatif tanpa membalik tandanya; memakai "
        "|sin(1/x)| ≤ 1 lalu menyimpulkan limit sin(1/x) ada",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.",
    ),
    s(
        "Rantai luas pada lingkaran satuan sebagai sumber ketaksamaan",
        "Menurunkan rantai ketaksamaan dari perbandingan luas pada lingkaran satuan, karena pola "
        "inilah yang menjadi sumber penjepit bagi banyak limit trigonometri",
        [
            "Tiga daerah pada lingkaran satuan, perbandingan luasnya",
            "Perubahan rantai luas menjadi rantai ketaksamaan bagi sinus, x, dan tangen",
        ],
        "Daerah juring adalah daerah yang dibatasi dua jari-jari dan sebuah busur, dan pada lingkaran "
        "satuan berjari-jari 1 luas juring bersudut x radian sama dengan x/2. sin x < x < tan x untuk "
        "0 < x < π/2; setelah dibagi sin x diperoleh 1 < x/sin x < 1/cos x; bentuk setaranya cos x < "
        "sin x / x < 1.",
        "Pertama bandingkan luas segitiga dalam sin x/2 ≤ luas juring x/2 ≤ luas segitiga luar tan "
        "x/2, lalu kalikan ketiga ruas dengan 2 sehingga sin x < x < tan x, kemudian bagilah dengan "
        "sin x yang positif sehingga 1 < x/sin x < 1/cos x, selanjutnya balikkan pecahannya dan "
        "simpulkan cos x < sin x / x < 1 yang pada x = 0,1 memberi 0,99500417 < 0,99833417 < 1",
        "Contoh: Contoh pertama memakai rantai sin x < x < tan x yang berlaku untuk 0 < x < π/2 "
        "dengan x = 0,1 memberi 0,09983342 < 0,1 < 0,10033467; contoh kedua memakai rantai cos x < "
        "sin x / x < 1 yang berlaku pada selang sama dengan x = 0,001 memberi 0,99999950 < 0,99999983 "
        "< 1. Latihan: tentukan lim x→0 (1 − cos x)/x² dengan mengalikan sekawan 1 + cos x.",
        "Rantai luas diturunkan sampai bentuk cos x ≤ sin x / x ≤ 1, sedangkan pembuktian identitas "
        "trigonometri yang lebih luas tidak dikerjakan di subbab ini. Sudut diukur dalam radian dan x "
        "berada pada selang 0 < x < π/2, sedangkan penurunan identitas trigonometri kerja kalkulus "
        "yang dipakai sebagai alat tidak dibahas di sini karena tuntas di: Buku 01 Bab 15 sampai Bab "
        "16.",
        "Subbab A di bab ini menyediakan bentuk teoremanya, sedangkan panjang busur s = rθ dan luas "
        "juring lingkaran dijelaskan di Buku 01 Bab 15",
        "Memakai rantai luas untuk x negatif tanpa menyesuaikan arah ketaksamaannya; membagi dengan "
        "sin x tanpa memastikan sin x positif pada selang yang dipakai; mengukur sudut dalam derajat "
        "sehingga luas juring tidak lagi x/2",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.",
    ),
    s(
        "Penolakan usulan penjepit dengan mencari tempat ketaksamaan berbalik",
        "Melatih penolakan sebuah usulan penjepit dengan menemukan bagian selang tempat "
        "ketaksamaannya berbalik, karena penjepit yang cacat menghasilkan kesimpulan yang cacat",
        [
            "Pengujian arah ketaksamaan pada x positif dan x negatif",
            "Pemakaian sifat ganjil sinus",
            "Penulisan alasan penolakan secara ringkas",
        ],
        "Penjepit cacat adalah pasangan fungsi yang ketaksamaannya benar di sebagian selang tetapi "
        "berbalik di bagian lain, sehingga teorema apit tidak berlaku pada selang itu. usulan sin x < "
        "x untuk x ≠ 0 diuji pada x = 0,1 dan pada x = −0,1; sifat ganjilnya ditulis sin(−x) = −sin "
        "x.",
        "Pertama uji usulan sin x < x untuk x ≠ 0 pada x = 0,1 yang memberi 0,09983342 < 0,1 sehingga "
        "benar, lalu uji pada x = −0,1 yang memberi sin(−0,1) = −0,09983342 sedangkan ruas kanannya "
        "−0,1, kemudian simpulkan −0,09983342 > −0,1 sehingga ketaksamaannya berbalik, selanjutnya "
        "batasi pemakaian usulan itu pada x > 0",
        "Contoh: Contoh pertama memakai x = 0,1 yang berlaku untuk x > 0 dengan sin 0,1 = 0,09983342 "
        "sehingga usulan penjepit sin x < x benar; contoh kedua memakai x = −0,1 yang berlaku untuk x "
        "< 0 dengan sin(−0,1) = −0,09983342 sehingga usulan itu berbalik dan harus ditolak. Latihan: "
        "tentukan lim x→0 x sin(1/x²) dan jelaskan mengapa batasnya nol.",
        "Satu usulan penjepit diuji pada dua titik yang simetris, sedangkan penggolongan lengkap "
        "fungsi genap dan fungsi ganjil tidak diulang di subbab ini. Pengujian dilakukan pada selang "
        "simetris sekitar nol, sedangkan pemakaian simetri untuk menyederhanakan lukisan kurva tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 14 pada kaitan simetri dengan kemudahan "
        "melukis kurva.",
        "Subbab C di bab ini menurunkan rantai yang benar, sedangkan uji aljabar fungsi ganjil yang "
        "menjelaskan pembalikan itu dikerjakan di Buku 01 Bab 14",
        "Menguji penjepit hanya pada x positif lalu memakainya pada selang yang memuat x negatif; "
        "mengabaikan sifat ganjil sinus sehingga arah ketaksamaannya terlewat; tetap menerapkan "
        "teorema apit walaupun salah satu ketaksamaannya gagal",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.",
    ),
    s(
        "Kasus batas: osilasi teredam pada x sin(1/x)",
        "Menerapkan teorema apit pada fungsi yang berosilasi tanpa henti tetapi amplitudonya teredam "
        "oleh faktor yang menuju nol, sehingga limitnya tetap ada",
        [
            "Fungsi x sin(1/x) beserta penjepitnya",
            "Perhitungan nilai pada tiga masukan yang mengecil",
            "Pembedaannya dari osilasi yang tidak teredam",
        ],
        "Osilasi teredam adalah keadaan ketika faktor pembatasnya menuju nol sedangkan faktor "
        "berosilasinya tetap terbatas, sehingga hasil kalinya tersapu menuju nol. f(x) = x sin(1/x) "
        "dengan x ≠ 0; penjepitnya −|x| ≤ x sin(1/x) ≤ |x| yang diperoleh dari |sin(1/x)| ≤ 1.",
        "Pertama tulis |sin(1/x)| ≤ 1 untuk x ≠ 0, lalu kalikan dengan |x| yang tidak negatif "
        "sehingga −|x| ≤ x sin(1/x) ≤ |x|, kemudian hitung limit kedua penjepitnya yaitu 0 dan 0, "
        "selanjutnya uji pada x = 0,1 yang memberi −0,1 ≤ −0,05440211 ≤ 0,1 dan simpulkan limitnya 0",
        "Contoh: Contoh pertama memakai x sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi "
        "−0,00506366 dan x = 0,001 memberi 0,00082688; contoh kedua memakai kedua penjepitnya yang "
        "berlaku pada selang (−0,01; 0,01) tanpa titik nol dengan −|x| = −0,01 dan |x| = 0,01 di "
        "ujung selang. Latihan: jelaskan mengapa teorema apit gagal diterapkan pada f(x) = 1/x di "
        "sekitar x = 0.",
        "Peredaman orde satu dikerjakan penuh dengan angka, sedangkan osilasi yang tidak teredam "
        "beserta ketiadaan limitnya tidak diturunkan di subbab ini. Faktor peredamnya berupa pangkat "
        "satu dari x, sedangkan osilasi tanpa peredaman yang membuat limitnya tidak ada tidak dibahas "
        "di sini karena tuntas di: Buku 03 Bab 12.",
        "Subbab A di bab ini menyatakan teorema yang memayunginya, sedangkan lingkaran satuan sebagai "
        "sumber keterbatasan sinus dijelaskan di Buku 01 Bab 15",
        "Menyimpulkan limit sin(1/x) ada hanya karena hasil kalinya menuju nol; memakai penjepit −1 ≤ "
        "x sin(1/x) ≤ 1 yang kedua ujungnya tidak menuju nol; mengabaikan tanda negatif pada nilai "
        "fungsi ketika memeriksa ketaksamaannya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.",
    ),
)
