# -*- coding: utf-8 -*-
"""bab03_c07.py — Bab 7 Buku 03: Limit trigonometri khusus dan syarat radian."""

from _umum import bab, s

BAB = bab(
    "Limit trigonometri khusus dan syarat radian",
    "Tiga limit baku pada fungsi trigonometri di titik nol diturunkan, yaitu bentuk sinus per x, "
    "kosinus, dan tangen, lengkap dengan penyesuaian argumen dan koefisiennya, serta keharusan "
    "mengukur sudut dalam radian agar ketaksamaan penjepit tetap sah, dan pembaca dapat "
    "memperoleh nilai ketiganya pada argumen yang sudah disetel dan menjelaskan mengapa bentuk "
    "baku itu gagal ketika derajat yang dipakai, dan identitas trigonometri tidak diturunkan di "
    "bab ini. Identitas trigonometri tidak diturunkan di sini karena penurunannya tuntas di: Buku "
    "01 Bab 15 sampai Bab 16; penjepit geometrisnya disediakan oleh Bab 6 buku ini.",
    s(
        "Limit sinus x per x dari rantai luas dan teorema apit",
        "Menurunkan nilai limit sinus x per x di titik nol dengan memasang rantai luas ke dalam "
        "teorema apit, sekaligus menegaskan bahwa kesimpulannya berupa limit dua sisi karena "
        "fungsinya genap",
        [
            "Susunan penjepit kosinus di kiri dan konstanta satu di kanan, limit kedua ujungnya",
            "Penerapan teorema apit pada fungsi tengah",
            "Perluasan hasilnya ke x negatif lewat kegenapan",
        ],
        "Bentuk baku pertama adalah pernyataan lim x menuju 0 dari sin x / x = 1 yang hanya sah pada "
        "argumen radian dan hanya boleh dipakai bila pembilang serta penyebutnya sama-sama menuju "
        "nol. penjepitnya cos x < sin x / x < 1 untuk 0 < |x| < π/2; bentuk bakunya ditulis lim sin x "
        "/ x = 1 ketika x menuju 0; kegenapannya sin(−x)/(−x) = sin x / x.",
        "Pertama ambil rantai cos x < sin x / x < 1 yang sah untuk 0 < x < π/2, lalu hitung limit "
        "kedua ujungnya yaitu lim cos x = 1 dan lim 1 = 1, kemudian terapkan teorema apit sehingga "
        "lim sin x / x = 1 dari arah kanan, selanjutnya pakai kegenapan sin(−x)/(−x) = sin x / x "
        "untuk memperluas hasilnya ke arah kiri, dan uji pada x = 0,05 yang memberi 0,99875026 < "
        "0,99958339 < 1",
        "Contoh: Contoh pertama memakai penjepit cos x < sin x / x < 1 yang berlaku untuk 0 < x < π/2 "
        "dengan x = 0,05 sehingga 0,99875026 < 0,99958339 < 1 dan kedua ujungnya berjarak 0,00124974; "
        "contoh kedua memakai x = −0,2 yang berlaku pada wilayah negatif sehingga sin(−0,2)/(−0,2) = "
        "0,99334665 sama persis dengan nilainya di x = 0,2. Latihan: tentukan lim x→0 sin 3x/x.",
        "Penurunan dikerjakan sampai nilai limitnya berupa angka pasti, sedangkan pembuktian rantai "
        "luas dari perbandingan tiga daerah pada lingkaran tidak diulang di subbab ini. Seluruh sudut "
        "diukur dalam radian karena luas juring x/2 hanya berlaku pada satuan itu, sedangkan "
        "penentuan nilai fungsi trigonometri dari lingkaran satuan tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 15.",
        "Rantai ketaksamaan yang menjadi sumber penjepitnya diturunkan di Bab 6 buku ini, sedangkan "
        "sifat genap dan ganjil yang memperluas limitnya ke arah kiri dijelaskan di Buku 01 Bab 14",
        "Memakai bentuk baku sinus x per x pada argumen yang tidak menuju nol sehingga hasilnya bukan "
        "satu; melupakan bahwa rantai penjepit hanya sah ketika sudutnya dinyatakan dalam radian; "
        "menyimpulkan limitnya hanya satu arah padahal kegenapan fungsinya menjamin kedua arah",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit "
        "trigonometri.",
    ),
    s(
        "Limit kosinus dan bentuk selisih satu kurang kosinus",
        "Menetapkan nilai limit kosinus di titik nol lalu menurunkan dua bentuk selisih satu kurang "
        "kosinus yang sering tampil sebagai pembilang, yaitu yang dibagi x dan yang dibagi x kuadrat",
        [
            "Limit kosinus dari ujung kiri penjepit",
            "Pengubahan selisih menjadi kuadrat sinus sudut paruh",
            "Pembagian dengan x dan dengan x kuadrat",
            "Orde kecilnya selisih itu terhadap x",
        ],
        "Selisih satu kurang kosinus adalah ungkapan 1 − cos x yang menuju nol dari arah positif, dan "
        "sebutan orde dua baginya berarti selisih itu sebanding dengan x²/2 ketika x mengecil. lim "
        "cos x = 1 ketika x menuju 0; identitasnya 1 − cos x = 2 sin²(x/2); kedua bentuknya lim (1 − "
        "cos x)/x = 0 dan lim (1 − cos x)/x² = 1/2.",
        "Pertama tulis 1 − cos x = 2 sin²(x/2), lalu bagi kedua ruas dengan x² sehingga (1 − cos "
        "x)/x² = 2 sin²(x/2)/x², kemudian susun ulang ruas kanannya menjadi setengah dari kuadrat "
        "sin(x/2) dibagi (x/2), selanjutnya terapkan bentuk baku pertama pada argumen x/2 yang juga "
        "menuju nol dan simpulkan limitnya 1/2, terakhir uji pada x = 0,1 yang memberi (1 − cos "
        "0,1)/0,01 = 0,49958347",
        "Contoh: Contoh pertama memakai (1 − cos x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,1 "
        "sehingga hasilnya 0,49958347 dan sudah berjarak 0,00041653 dari 1/2; contoh kedua "
        "memperkecil masukan menjadi x = 0,02 yang berlaku pada syarat yang sama sehingga hasilnya "
        "0,49998333. Latihan: tentukan lim x→1 sin(x − 1)/(x − 1).",
        "Kedua bentuk selisih diturunkan sampai nilainya berupa pecahan pasti, sedangkan penaksiran "
        "orde yang lebih tinggi tidak disinggung di subbab ini. Identitas sudut paruh dipakai sebagai "
        "alat yang sudah terbukti kebenarannya, sedangkan penurunannya dari identitas sudut rangkap "
        "tidak dibahas di sini karena tuntas di: Buku 01 Bab 16.",
        "Bentuk baku pertama yang menjadi bahan penyusunnya ditetapkan di Subbab A di bab ini, "
        "sedangkan identitas kerja kalkulus yang memuat sudut paruh dijelaskan di Buku 01 Bab 16",
        "Membagi selisih satu kurang kosinus dengan x lalu mengharapkan hasilnya setengah padahal "
        "bentuk itu menuju nol; mengganti 1 − cos x dengan x²/2 pada masukan yang besar sehingga "
        "taksirannya meleset jauh; lupa menuliskan syarat x ≠ 0 pada kedua bentuk selisih itu",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit "
        "trigonometri.",
    ),
    s(
        "Limit tangen dan batas tempatnya terdefinisi",
        "Menurunkan nilai limit tangen x per x di titik nol dari dua bentuk yang sudah ada, sekaligus "
        "menandai tempat fungsi tangen tidak terdefinisi agar bentuk itu tidak dipakai di luar "
        "wilayahnya",
        [
            "Penguraian tangen menjadi hasil bagi sinus dan kosinus",
            "Pemakaian bentuk baku pertama bersama limit kosinus",
            "Pendaftaran titik yang mengeluarkan tangen dari domainnya",
        ],
        "Titik luar domain adalah nilai masukan yang membuat penyebut sebuah hasil bagi lenyap, dan "
        "bagi fungsi tangen titik itu berupa π/2 ditambah kelipatan bilangan bulat dari π. tan x = "
        "sin x / cos x; bentuk bakunya lim tan x / x = 1 ketika x menuju 0; domainnya x ≠ π/2 + kπ "
        "dengan k bilangan bulat.",
        "Pertama uraikan tan x / x = (sin x / x)(1 / cos x) untuk x ≠ 0 dan cos x ≠ 0, lalu pakai "
        "bentuk baku pertama sehingga sin x / x menuju 1, kemudian pakai limit kosinus di titik nol "
        "sehingga 1 / cos x juga menuju 1, selanjutnya kalikan kedua hasilnya dan simpulkan limit "
        "tangen x per x sama dengan satu, terakhir uji pada x = 0,05 yang memberi sin x / x = "
        "0,99958339 dan 1 / cos x = 1,00125130 sehingga hasil kalinya = 1,00083417",
        "Contoh: Contoh pertama memakai tan x / x yang berlaku untuk 0 < |x| < π/2 dengan x = 0,05 "
        "sehingga tan 0,05 = 0,05004171 dan hasil baginya 1,00083417; contoh kedua mengambil x = 1,57 "
        "yang berlaku sangat dekat dengan titik luar domain karena π/2 = 1,57079633 sehingga tan 1,57 "
        "= 1255,7656 dan bentuk bakunya jelas tidak berlaku di situ. Latihan: tentukan lim x→0 tan "
        "2x/(5x).",
        "Limitnya diturunkan sampai angka pasti dan wilayah pakainya ditandai, sedangkan perilaku "
        "tangen yang membesar tanpa batas di dekat titik luar domainnya tidak ditelaah di subbab ini. "
        "Fungsi tangen hanya dipakai pada selang yang memuat nol tetapi tidak memuat π/2, sedangkan "
        "penentuan domain alami sebuah hasil bagi fungsi tidak dibahas di sini karena tuntas di: Buku "
        "01 Bab 11.",
        "Limit kosinus yang menjadi bahan penyusunnya ditetapkan di Subbab B di bab ini, sedangkan "
        "nilai fungsi trigonometri yang dibaca dari lingkaran satuan dijelaskan di Buku 01 Bab 15",
        "Memakai bentuk baku tangen x per x di dekat π/2 padahal fungsinya membesar tanpa batas di "
        "sana; mengurai tangen lalu membaginya dengan kosinus yang sedang bernilai nol; menganggap "
        "domain tangen seluruh bilangan real hanya karena sinus dan kosinus terdefinisi di mana-mana",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit "
        "trigonometri.",
    ),
    s(
        "Penyesuaian argumen dan koefisien pada ketiga bentuk baku",
        "Melatih penyetelan argumen dan koefisien agar sebuah bentuk yang tampak berbeda dapat "
        "dikembalikan ke salah satu dari tiga bentuk baku, termasuk mengenali kegagalannya ketika "
        "sudut diukur dalam derajat",
        [
            "Penggantian peubah pada argumen berkelipatan",
            "Penyesuaian koefisien pembilang dan penyebut",
            "Penerapan pada ketiga bentuk baku",
            "Perbandingan hasilnya ketika satuan derajat yang dipakai",
        ],
        "Argumen berkelipatan adalah susunan seperti sin kx atau tan kx dengan k sebuah konstanta, "
        "dan penyetelannya berarti mengalikan lalu membagi dengan k agar bentuk bakunya muncul utuh. "
        "penggantiannya u = kx sehingga u menuju nol ketika x menuju nol; ketiga hasilnya lim sin kx "
        "/ x = k, lim tan kx / x = k, dan lim (1 − cos kx)/x² = k²/2.",
        "Pertama misalkan u = kx sehingga u menuju nol bersama x, lalu tulis sin kx / x = k sin u / u "
        "dan simpulkan limitnya k, kemudian terapkan pola yang sama pada tan kx / x = k, selanjutnya "
        "untuk (1 − cos kx)/x² keluarkan faktor k² dan peroleh k²/2, terakhir uji sin 3x / (2x) pada "
        "x = 0,1 yang memberi 1,47760103 menuju 3/2 = 1,5",
        "Contoh: Contoh pertama memakai (1 − cos 4x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,05 "
        "sehingga hasilnya 7,97336886 dan menuju 8; contoh kedua memakai sudut dalam derajat yaitu "
        "sin x° / x yang berlaku pada satuan derajat dengan x = 0,1 sehingga hasilnya 0,01745328 "
        "menuju π/180 = 0,01745329 dan bukan menuju satu. Latihan: tentukan lim x→0 (sin 2x · sin "
        "3x)/x².",
        "Tiga keluarga bentuk berkelipatan dikerjakan sampai nilainya berupa pecahan pasti, sedangkan "
        "penurunan syarat sah sebuah penggantian peubah pada limit tidak dikerjakan di subbab ini. "
        "Penggantian peubah pada limit dipakai sebagai alat yang sah tanpa dibuktikan di sini, "
        "sedangkan keabsahan limit fungsi komposisi beserta syarat pada fungsi luarnya tidak dibahas "
        "di sini karena tuntas di: bab hukum aljabar limit yang didefinisikan pada Bab 11 buku ini.",
        "Bentuk tak tentu trigonometri yang memakai ketiga hasil ini dikerjakan di Bab 5 buku ini, "
        "sedangkan penguraian sebuah fungsi menjadi komposisi dua fungsi yang lebih sederhana "
        "dijelaskan di Buku 01 Bab 13",
        "Menyetel pembilang tanpa menyetel penyebut sehingga faktor k hilang dari hasil akhir; "
        "mengganti peubah lalu lupa bahwa batas pendekatannya ikut berubah; tetap mengharapkan nilai "
        "satu ketika sudutnya dinyatakan dalam derajat padahal hasilnya π/180",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit "
        "trigonometri.",
    ),
    s(
        "Kasus batas: fungsi sinc dan nilai yang harus didefinisikan ulang",
        "Menelaah fungsi sinc yang tidak memiliki nilai di titik nol walaupun limitnya ada, lalu "
        "menetapkan nilai pengganti yang menutup lubang pada kurva fungsi itu",
        [
            "Bentuk tak tentu pada fungsi sinc",
            "Nilai limit yang menjadi calon pengganti",
            "Galat antara nilai fungsi dan nilai pengganti itu",
            "Letak nol-nol fungsi sinc yang lain",
        ],
        "Fungsi sinc adalah hasil bagi sin x / x yang domain aslinya menyingkirkan nol, dan nilai "
        "yang harus didefinisikan ulang adalah nilai di titik itu yang dipilih sama dengan limitnya. "
        "sinc(x) = sin x / x untuk x ≠ 0; bentuk tak tentunya di titik nol berupa sin 0 dibagi 0; "
        "nilai pengganti yang dipilih sinc(0) = 1; nol-nolnya di x = ±π dan x = ±2π.",
        "Pertama periksa sinc(0) yang memberi sin 0 dibagi 0 sehingga tidak terdefinisi, lalu hitung "
        "limitnya memakai bentuk baku pertama dan peroleh 1, kemudian tetapkan sinc(0) = 1 sebagai "
        "nilai pengganti, selanjutnya ukur galatnya pada x = 0,2 yang memberi 1 − 0,99334665 = "
        "0,00665335, dan simpulkan galat itu mengecil menjadi 0,00006667 ketika x = 0,02",
        "Contoh: Contoh pertama memakai sinc(x) yang berlaku untuk x ≠ 0 dengan x = 0,02 sehingga "
        "nilainya 0,99993333 dan hanya berbeda 0,00006667 dari nilai pengganti; contoh kedua "
        "mengambil x = π yang berlaku pada nol pertama fungsi dengan sin π = 0 sehingga sinc(π) = 0 "
        "padahal π = 3,14159265 bukan titik lubang. Latihan: jelaskan mengapa lim x→0 sin x°/x tidak "
        "sama dengan 1 bila sudut dinyatakan dalam derajat.",
        "Penelaahan berhenti pada penetapan satu nilai pengganti di titik nol, sedangkan penggolongan "
        "kecacatan kurva secara menyeluruh tidak dikerjakan di subbab ini. Fungsi sinc hanya ditelaah "
        "dalam bentuk tidak ternormalisasi di sekitar titik nol, sedangkan penggolongan "
        "diskontinuitas terhapuskan beserta cara pengisian lubangnya tidak dibahas di sini karena "
        "tuntas di: bab kekontinuan satu titik yang didefinisikan pada Bab 9 buku ini.",
        "Nilai pengganti di titik nol seluruhnya bergantung pada bentuk baku yang diturunkan di "
        "Subbab A di bab ini, sedangkan titik lubang terhapuskan pada fungsi rasional sebagai "
        "pembanding aljabarnya dijelaskan di Buku 01 Bab 21",
        "Menyebut sinc(0) = 1 sebagai nilai asli fungsi padahal nilai itu hasil sebuah penetapan "
        "ulang; mengira lubang di titik nol membuat limit fungsi sinc tidak ada; menyamakan fungsi "
        "sinc dengan fungsi sinus sehingga nol-nolnya dianggap berada di tempat yang sama",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit "
        "trigonometri.",
    ),
)
