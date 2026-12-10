# -*- coding: utf-8 -*-
"""bab03_c17.py — Bab 17 Buku 03: Sintesis: memilih alat dan menilai klaim limit."""

from _umum import bab, s

BAB = bab(
    "Sintesis: memilih alat dan menilai klaim limit",
    "Seluruh alat buku ini disatukan dalam satu alur kerja, yaitu mengenali bentuk soal, memilih "
    "teknik, memutuskan ada atau tidaknya limit, lalu menulis kesimpulan beserta syarat "
    "keberlakuannya, dan pembaca dituntut menangani seorang diri sebuah klaim limit yang belum "
    "pernah dilihat, mulai dari dugaan numerik sampai bukti epsilon-delta atau penolakannya, "
    "tanpa perlu bertanya teknik mana yang seharusnya dipakai, dan bab ini tidak menambah konsep "
    "baru dan tidak mengulang pembuktian yang sudah ada.",
    s(
        "Peta keputusan memilih alat dari bentuk yang tampak pada soal",
        "Menyatukan seluruh alat buku ini menjadi satu peta keputusan, sehingga bentuk yang tampak "
        "pada sebuah soal langsung menunjuk teknik yang harus dipakai tanpa mencoba-coba lebih dulu",
        [
            "Empat ciri bentuk yang paling menentukan yaitu nilai fungsi di titik tujuannya, perilaku "
            "penyebutnya, ada tidaknya osilasi, dan kepotongan definisinya",
            "Cabang keputusan bagi tiap ciri",
            "Teknik yang ditunjuk setiap cabang termasuk hukum aljabar limit dan limit komposisi untuk "
            "bentuk yang terpisah menjadi beberapa bagian serta bentuk berulang dan bersarang untuk "
            "aturan yang dibangun berkali-kali",
            "Urutan pemeriksaan yang menghemat hitungan",
        ],
        "Peta keputusan adalah urutan pertanyaan yang jawabannya menentukan teknik yang dipakai; "
        "bentuk tak tentu adalah bentuk yang hasilnya belum dapat dibaca dari substitusi langsung; "
        "sebuah cabang keputusan adalah jawaban atas satu pertanyaan di dalam peta itu. cabang "
        "pertama ditulis f(c) terdefinisi atau tidak, cabang kedua ditulis penyebutnya nol atau "
        "tidak, cabang ketiga ditulis nilainya berosilasi atau menetap, dan cabang keempat ditulis "
        "definisinya tunggal atau terpecah.",
        "Pertama substitusikan titik tujuannya c ke dalam fungsi lalu catat apakah hasilnya f(c) "
        "berupa sebuah bilangan hingga, kemudian bila penyebutnya nol sedangkan pembilangnya tidak "
        "nol simpulkan perilakunya tak hingga dan pakai alat Bab 12 buku ini, selanjutnya bila "
        "pembilang dan penyebutnya sama-sama nol faktorkan keduanya lalu batalkan faktor sekutunya "
        "dengan alat Bab 5 buku ini, dan bila nilainya berosilasi gunakan dua fungsi pengapit dengan "
        "alat Bab 6 buku ini, bila bentuknya terpisah menjadi jumlah, hasil kali, atau hasil bagi "
        "terapkan hukum aljabar limit dan untuk fungsi bersusun terapkan limit komposisi dengan alat "
        "Bab 11 buku ini, serta bila aturannya berulang atau bersarang uji kemonotonan dan "
        "keterbatasannya dengan alat Bab 15 buku ini sebelum menyimpulkan",
        "Contoh: Contoh pertama membaca bentuk (x² − 9)/(x − 3) di titik 3 sebagai cabang pembilang "
        "dan penyebut sama-sama nol sehingga alatnya adalah faktorisasi yang memberi limit 6, berlaku "
        "untuk setiap x ≠ 3; contoh kedua membaca bentuk 1/(x − 3) di titik 3 sebagai cabang penyebut "
        "nol dengan pembilang tidak nol sehingga alatnya adalah perilaku tak hingga yang memberi 10 "
        "dari x = 3,1 dan −10 dari x = 2,9. Latihan: tentukan nilai a dan b agar lim x→1 f(x) ada "
        "bila f(x) = x² + a untuk x < 1 dan f(x) = bx + 2 untuk x ≥ 1, dengan f kontinu di 1.",
        "Peta ini dipakai untuk memilih alat sampai pembaca dapat menyebut cabang yang benar pada "
        "sebuah soal yang belum pernah dilihat, tanpa mengulang penurunan tiap tekniknya. Peta ini "
        "mengandaikan soalnya berupa limit sebuah fungsi satu peubah di sebuah titik atau di tak "
        "hingga, dan seluruh alat yang menjadi cabangnya sudah tersedia pada Bab 1 sampai Bab 16 buku "
        "ini sehingga tidak ada materi yang didelegasikan.",
        "Seluruh cabang peta ini bersumber pada teknik pembuktian dan penyederhanaan yang dibangun "
        "pada Bab 4 buku ini, sedangkan pembacaan grafik osilasi yang menjadi salah satu cabangnya "
        "dikerjakan di Buku 02 Bab 17",
        "Memilih teknik sebelum membaca bentuknya sehingga faktorisasi dipakai pada soal yang "
        "sebenarnya berosilasi; berhenti pada substitusi langsung walaupun hasilnya berbentuk nol "
        "dibagi nol; mengabaikan kepotongan definisi sehingga cabang yang dipilih tidak berlaku di "
        "salah satu sisi titik tujuannya",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim "
        "limit.",
    ),
    s(
        "Menulis klaim limit yang sah beserta syaratnya",
        "Menetapkan bentuk penulisan sebuah klaim limit yang sah, yaitu klaim yang menyebut titik "
        "tujuannya, arah pendekatannya, nilainya, dan syarat keberlakuannya sehingga klaim itu dapat "
        "diuji oleh orang lain",
        [
            "Unsur wajib sebuah klaim limit",
            "Cara menyebut arah pendekatan pada titik yang fungsinya terpecah",
            "Cara menuliskan syarat keberlakuan berupa pengecualian di titik tujuan",
            "Dua contoh klaim yang lengkap beserta satu contoh klaim yang cacat",
        ],
        "Klaim limit adalah pernyataan yang menyebut sebuah nilai sebagai hasil pendekatan sebuah "
        "fungsi; syarat keberlakuan adalah keterangan tentang titik yang dikecualikan dan tentang "
        "arah pendekatan yang dipakai; klaim cacat adalah klaim yang unsurnya tidak lengkap atau yang "
        "nilainya tidak sesuai dengan arah pendekatannya. sebuah klaim lengkap ditulis lim f(x) = L "
        "untuk x menuju c dengan syarat x ≠ c, arah pendekatannya ditulis dari bawah atau dari atas, "
        "dan pengecualian di titik tujuan dinyatakan tanpa mengubah nilai fungsinya di titik itu.",
        "Pertama sebut titik tujuan dan arah pendekatannya secara eksplisit, lalu tulis nilai yang "
        "diklaim sebagai hasil pendekatannya dalam bentuk lim f(x) = L, kemudian tambahkan syarat "
        "keberlakuannya yaitu x ≠ c bila fungsinya tidak terdefinisi di c atau bila bentuknya sebuah "
        "hasil bagi yang penyebutnya lenyap, selanjutnya periksa klaim itu dengan menghitung dua "
        "nilai fungsi di dekat titik tujuannya dari arah yang disebut, dan nyatakan klaimnya sah "
        "hanya bila kedua hitungan itu mendukung nilai L yang ditulis",
        "Contoh: Contoh pertama menulis klaim lengkap lim (5x² − x)/(2x² + 7) = 2,5 untuk x menuju "
        "tak hingga dengan syarat penyebutnya tidak nol, yang didukung oleh nilai 2,36714976 di x = "
        "10, 2,49412706 di x = 100, dan 2,49949125 di x = 1000; contoh kedua mengoreksi klaim cacat "
        "yang menulis limit 1/(x − 3) di titik 3 sebagai tak hingga tanpa menyebut arahnya, sebab "
        "dari atas nilainya 10 di x = 3,1 sedangkan dari bawah −10 di x = 2,9. Latihan: tentukan lim "
        "x→0 (√(1 + x) − 1)/x dan sebutkan dua cara penyelesaiannya.",
        "Penulisan dilatih sampai pembaca dapat melengkapi sebuah klaim yang sebagian unsurnya "
        "hilang, tanpa menurunkan ulang buktinya dari definisi. Penulisan klaim ini mengandaikan "
        "pembaca sudah memilih teknik yang benar dari peta keputusan, dan alat untuk menolak sebuah "
        "klaim lewat ingkaran definisi sudah tersedia pada Bab 2 buku ini sehingga tidak ada materi "
        "yang didelegasikan.",
        "Penulisan tak hingga sebagai arah pertumbuhan dan bukan sebagai sebuah bilangan mengikuti "
        "kesepakatan yang ditetapkan pada Bab 12 buku ini, sedangkan penyajian klaim semacam itu pada "
        "sebuah grafik dikerjakan di Buku 02 Bab 17",
        "Menulis klaim tanpa menyebut arah pendekatan pada sebuah fungsi yang terpecah definisinya; "
        "menyebut nilai limit tanpa syarat pengecualian di titik tujuan sehingga klaimnya tidak dapat "
        "diuji; menuliskan tak hingga sebagai sebuah bilangan padahal ia hanya menyatakan arah "
        "pertumbuhan nilai",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim "
        "limit.",
    ),
    s(
        "Satu fungsi ditelaah menyeluruh dari sekan sampai kekontinuan seragam",
        "Mengerjakan satu penelaahan utuh atas sebuah fungsi tunggal, mulai dari nilai sekan antara "
        "dua titik sampai keputusan tentang kekontinuan seragamnya, sehingga seluruh alat buku ini "
        "terpakai pada satu objek",
        [
            "Urutan penelaahan yang dimulai dari nilai fungsi pada beberapa titik",
            "Dilanjutkan ke limit dan kekontinuan di sebuah titik",
            "Ke nilai ekstrem pada sebuah selang",
            "Diakhiri dengan keputusan tentang kekontinuan seragam pada selang yang sama",
        ],
        "Nilai sekan antara dua titik adalah hasil bagi selisih nilai fungsi dengan selisih titiknya; "
        "penelaahan menyeluruh adalah pemeriksaan berurutan atas limit, kekontinuan, nilai ekstrem, "
        "dan kekontinuan seragam pada satu fungsi; tiap tahap memakai syarat keberlakuannya sendiri. "
        "nilai sekan antara a dan b ditulis (f(b) − f(a))/(b − a), kekontinuan di c ditulis lim f(x) "
        "= f(c) untuk x menuju c, dan kekontinuan seragam pada sebuah selang ditulis dengan satu "
        "delta untuk setiap pasangan titik di selang itu.",
        "Pertama hitung nilai fungsi pada beberapa titik di selang yang ditinjau lalu catat seluruh "
        "nilainya, kemudian hitung nilai sekan antara dua titik terpilih sebagai (f(b) − f(a))/(b − "
        "a), selanjutnya periksa limit dan kekontinuan di sebuah titik dalam dengan memastikan lim "
        "f(x) = f(c), lalu tentukan nilai terbesar dan nilai terkecil pada selang tertutup itu, dan "
        "uji kekontinuan seragamnya dengan mencari satu delta yang hanya bergantung pada epsilon",
        "Contoh: Contoh pertama menelaah f(x) = x² pada selang [0; 2] dengan nilai f(1) = 1 dan f(2) "
        "= 4 sehingga sekan antara kedua titik itu bernilai (4 − 1)/(2 − 1) = 3 dan kekontinuannya di "
        "x = 1 terpenuhi karena limitnya sama dengan 1; contoh kedua menuntaskan penelaahan fungsi "
        "yang sama dengan menyebut nilai terkecil 0 di x = 0, nilai terbesar 4 di x = 2, dan "
        "kekontinuan seragam yang dipenuhi delta = epsilon/4 sehingga untuk epsilon = 0,1 berlaku "
        "delta = 0,025. Latihan: tentukan lim x→2 (x³ − 8)/(x² − 4) dan jelaskan pilihan "
        "penyederhanaannya.",
        "Penelaahan dikerjakan sampai setiap tahapnya menghasilkan sebuah angka atau sebuah "
        "keputusan, tanpa menambah objek kedua di dalam subbab ini. Objek yang ditelaah adalah sebuah "
        "polinom sehingga kekontinuannya di setiap titik dapat diterima tanpa bukti, dan seluruh "
        "tahap penelaahan ini memakai alat yang sudah dibangun pada Bab 9 dan Bab 16 buku ini "
        "sehingga tidak ada materi yang didelegasikan.",
        "Tahap terakhir penelaahan ini memakai teorema nilai ekstrem dan kekontinuan seragam yang "
        "dibangun pada Bab 16 buku ini, sedangkan pembacaan grafik fungsi yang sama sebagai pelengkap "
        "telaah numeriknya dikerjakan di Buku 02 Bab 17",
        "Menelaah sebuah fungsi tanpa menyebut selangnya sehingga keputusan tentang nilai ekstremnya "
        "tidak bermakna; memakai nilai sekan sebagai pengganti limit padahal keduanya menjawab "
        "pertanyaan yang berbeda; menyimpulkan kekontinuan seragam dari kekontinuan di tiap titik "
        "tanpa memeriksa apakah satu delta berlaku untuk seluruh selang",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim "
        "limit.",
    ),
    s(
        "Sembilan klaim keliru dan titik kegagalan masing-masing",
        "Membongkar sembilan klaim keliru yang paling sering muncul tentang limit dan kekontinuan "
        "dengan menyebut titik kegagalan masing-masing, sehingga pembaca dapat mengenalinya pada "
        "pekerjaannya sendiri",
        [
            "Sembilan klaim keliru beserta penolaknya",
            "Titik kegagalan tiap klaim yang berupa sebuah syarat yang dilanggar",
            "Cara memeriksa sebuah klaim sebelum memakainya",
            "Hubungan tiap klaim dengan bab yang menjadi sumber syaratnya",
        ],
        "Klaim keliru adalah sebuah pernyataan tentang limit yang melanggar salah satu syarat "
        "keberlakuannya; titik kegagalan adalah syarat yang dilanggar itu; contoh penyanggah adalah "
        "sebuah fungsi beserta sebuah titik yang membuat klaim tersebut salah. tiap klaim ditulis "
        "sebagai pasangan pernyataan dan penolaknya, syarat yang dilanggar disebut dengan nama bab "
        "tempat syarat itu dibangun, dan penolaknya ditunjukkan dengan sebuah nilai angka atau dengan "
        "sebuah fungsi tertentu.",
        "Pertama tulis klaimnya apa adanya lalu sebut syarat yang diduga dilanggarnya, kemudian cari "
        "satu contoh penyanggah berupa fungsi dan titik yang membuat klaim itu salah, selanjutnya "
        "hitung nilai fungsi tersebut pada dua titik di dekat titik yang dipilih untuk memperlihatkan "
        "bahwa nilai yang dihitung ≠ L yang diklaim, lalu nyatakan titik kegagalannya dengan merujuk "
        "bab yang menjadi sumber syaratnya, dan uji ulang apakah klaim yang sudah diperbaiki itu "
        "berlaku untuk contoh penyanggah tadi",
        "Contoh: Contoh pertama menolak klaim bahwa nol dibagi nol selalu bernilai nol dengan fungsi "
        "(x² − 4)/(x − 2) di titik 2 yang limitnya 4 dan bukan 0, berlaku untuk setiap x ≠ 2; contoh "
        "kedua menolak klaim bahwa sebuah fungsi yang terbatas di sekitar sebuah titik pasti memiliki "
        "limit di titik itu, dengan fungsi Dirichlet yang bernilai 1 pada setiap x rasional dan 0 "
        "pada setiap x irasional sehingga terbatas oleh 1 namun tidak memiliki limit di x = 0,5. "
        "Latihan: tentukan apakah f(x) = (x² − 4)/(x − 2) kontinu di x = 2 dan apa yang harus diubah.",
        "Setiap klaim ditolak dengan satu hitungan atau satu contoh penyanggah, tanpa menurunkan "
        "ulang bukti umum untuk tiap kasusnya. Kesembilan klaim ini disusun dari bahan Bab 1 sampai "
        "Bab 16 buku ini dan tidak menambah konsep baru, sehingga tidak ada materi yang "
        "didelegasikan.",
        "Syarat yang paling sering dilanggar oleh kesembilan klaim ini berasal dari definisi "
        "epsilon-delta yang dibangun pada Bab 2 buku ini, sedangkan penolakan sebuah klaim dengan "
        "membaca grafik osilasinya dikerjakan di Buku 02 Bab 17",
        "Menolak sebuah klaim tanpa menyebut syarat yang dilanggarnya sehingga penolakannya tidak "
        "dapat dipakai ulang; memakai contoh penyanggah yang sebenarnya tidak memenuhi anggapan "
        "klaimnya; memperbaiki sebuah klaim dengan menambahkan syarat yang terlalu kuat sehingga "
        "klaimnya menjadi tidak berguna",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim "
        "limit.",
    ),
    s(
        "Kasus batas: fungsi Dirichlet berskala x sebagai ujian akhir buku ini",
        "Menutup buku ini dengan sebuah fungsi yang gabungan dua sifatnya tampak bertentangan, yaitu "
        "fungsi Dirichlet yang tidak memiliki limit di mana pun namun sesudah dikalikan x menjadi "
        "memiliki limit nol, sehingga pembaca melihat kekuatan teorema apit",
        [
            "Definisi fungsi Dirichlet dan versi berskalanya",
            "Ketiadaan limit pada versi yang tidak berskala",
            "Keberadaan limit nol pada versi berskala beserta kedua fungsi pengapitnya",
            "Arti kasus ini sebagai ringkasan seluruh alat buku ini",
        ],
        "Fungsi Dirichlet adalah fungsi yang bernilai 1 pada setiap bilangan rasional dan bernilai 0 "
        "pada setiap bilangan irasional; versi berskalanya adalah hasil kali fungsi itu dengan x; dua "
        "fungsi pengapit adalah fungsi yang nilainya selalu berada di bawah dan di atas fungsi yang "
        "sedang ditelaah. versi tidak berskala ditulis D(x) dengan D(x) = 1 untuk x rasional dan D(x) "
        "= 0 untuk x irasional, versi berskalanya ditulis x × D(x), dan apitannya ditulis −|x| ≤ x × "
        "D(x) ≤ |x| untuk setiap x.",
        "Pertama tunjukkan bahwa di setiap selang sekitar sebuah titik ada bilangan rasional dan ada "
        "bilangan irasional sehingga D(x) mengambil nilai 1 dan nilai 0 bergantian, lalu simpulkan "
        "D(x) tidak memiliki limit di titik mana pun, kemudian bentuk versi berskalanya dan apit "
        "dengan −|x| ≤ x × D(x) ≤ |x| yang kedua pengapitnya menuju 0, selanjutnya terapkan teorema "
        "apit untuk menyimpulkan limit x × D(x) sama dengan 0 di titik 0, dan uji ulang kesimpulan "
        "itu dengan menghitung nilainya pada satu titik rasional dan satu titik irasional",
        "Contoh: Contoh pertama menghitung x × D(x) untuk x ≥ 0 di x = 0,5 yang rasional sehingga "
        "hasilnya 0,5 dan di x = 0,35355339 yang irasional sehingga hasilnya 0, dan keduanya menuju 0 "
        "ketika x menuju 0; contoh kedua menunjukkan ketiadaan limit pada versi tidak berskala di "
        "titik 0,5 karena di setiap selang sekitar titik itu D(x) mengambil nilai 1 dan nilai 0 "
        "sehingga tidak ada satu bilangan yang didekati. Latihan: nilai lim x→0 x² sin(1/x) dengan "
        "teorema apit, lalu jelaskan mengapa hasilnya bukan 0/0.",
        "Kasus ini dikerjakan sampai kedua pernyataannya terbukti dengan satu apitan dan satu "
        "pasangan nilai, tanpa membahas ukuran atau teori himpunan yang lebih dalam. Kepadatan "
        "bilangan rasional dan bilangan irasional diterima sebagai fakta yang sudah diketahui, dan "
        "seluruh alat yang dipakai pada kasus ini sudah tersedia pada Bab 6 dan Bab 12 buku ini "
        "sehingga tidak ada materi yang didelegasikan.",
        "Teorema apit yang menyelamatkan limit versi berskala ini dibangun pada Bab 6 buku ini, "
        "sedangkan pembacaan grafik sebuah fungsi yang berosilasi rapat seperti ini dikerjakan di "
        "Buku 02 Bab 17",
        "Menyimpulkan versi berskala tidak memiliki limit karena versi tidak berskalanya tidak "
        "memilikinya; mengabaikan bahwa kedua fungsi pengapit harus menuju nilai yang sama agar "
        "teorema apit berlaku; menyebut kepadatan bilangan rasional sebagai sesuatu yang harus "
        "dibuktikan lebih dulu di dalam buku ini",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim "
        "limit.",
    ),
)
