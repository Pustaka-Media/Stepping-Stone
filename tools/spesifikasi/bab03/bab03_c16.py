# -*- coding: utf-8 -*-
"""bab03_c16.py — Bab 16 Buku 03: Teorema nilai ekstrem dan kekontinuan seragam."""

from _umum import bab, s

BAB = bab(
    "Teorema nilai ekstrem dan kekontinuan seragam",
    "Dua sifat yang menuntut sifat kompak selang tertutup [a, b] dibahas bersamaan, yaitu "
    "tercapainya nilai terbesar dan terkecil sebagai jaminan kontinu pada selang kompak — bukan "
    "sekadar syarat perlu domain tertutup — serta kekontinuan seragam yang menyediakan satu delta "
    "untuk seluruh titik dengan urutan tetap epsilon lebih dulu lalu delta yang hanya bergantung "
    "epsilon dan titik dipilih sesudah delta, sehingga pembaca dapat memutuskan kapan teorema "
    "nilai ekstrem berlaku, menjelaskan kegagalannya pada selang buka atau fungsi terputus, "
    "membedakan kekontinuan titik demi titik dari kekontinuan seragam, serta menilai bahwa "
    "kegagalan satu calon delta bukan bukti ketidakteraturan melainkan tanda delta itu kurang "
    "ketat, sedangkan kedua teorema diterima sebagai pernyataan jadi dan tidak dibuktikan dari "
    "kelengkapan bilangan real. Pembuktian kedua teorema tidak diulang di sini dan tuntas di: "
    "Buku 39 Bab 1, Bab 4, dan Bab 5; kekontinuan yang dipakai sudah didefinisikan pada Bab 9 dan "
    "Bab 13 buku ini.",
    s(
        "Beda batas atas dan nilai yang benar-benar dicapai",
        "Membedakan sebuah bilangan yang hanya membatasi nilai sebuah fungsi dari bilangan yang "
        "benar-benar dicapai sebagai nilai fungsi, sebab keduanya sering disamakan padahal yang kedua "
        "menuntut adanya titik tempat nilai itu terjadi",
        [
            "Pengertian batas atas dan pengertian nilai terbesar yang dicapai",
            "Contoh fungsi terbatas yang tidak mencapai batasnya pada selang buka",
            "Contoh fungsi yang mencapainya pada selang tutup",
            "Cara memeriksa pencapaian itu dengan mencari titiknya",
        ],
        "Batas atas adalah bilangan M dengan f(x) ≤ M untuk setiap x di selang itu; nilai terbesar "
        "yang dicapai adalah bilangan M dengan f(x) ≤ M untuk setiap x dan ada sebuah titik c di "
        "selang itu sehingga f(c) = M; selang buka tidak mengikutkan kedua ujungnya sedangkan selang "
        "tutup mengikutkannya. batas atas ditulis f(x) ≤ M, pencapaiannya ditulis f(c) = M dengan c "
        "berada di dalam selang, dan ketiadaan pencapaian dinyatakan dengan menunjukkan bahwa f(x) < "
        "M untuk setiap x di selang itu.",
        "Pertama tentukan satu calon batas atas M dari perilaku fungsinya, lalu uji apakah f(x) ≤ M "
        "berlaku untuk setiap x di selang yang ditinjau, kemudian cari sebuah titik c di selang itu "
        "yang memenuhi f(c) = M, selanjutnya bila titik semacam itu tidak ada tunjukkan bahwa f(x) < "
        "M untuk setiap x sehingga batasnya tidak pernah dicapai, dan simpulkan bedanya dengan "
        "menyebut selang mana yang mengizinkan pencapaian",
        "Contoh: Contoh pertama menelaah f(x) = x pada selang (0; 1) yang terbatas oleh 1 dengan "
        "f(0,9) = 0,9 dan f(0,99) = 0,99 namun tidak pernah mencapai 1 karena setiap titik di selang "
        "itu kurang dari 1; contoh kedua menelaah fungsi yang sama untuk x pada selang [0; 1] yang "
        "mencapai batasnya di c = 1 sebab f(1) = 1 walaupun kedua selang itu berisi titik yang hampir "
        "sama. Latihan: tentukan nilai maksimum dan minimum f(x) = x² − 4x pada [0, 3] beserta "
        "titiknya.",
        "Perbedaan ini ditunjukkan lewat dua selang yang isinya hampir sama sehingga pembaca dapat "
        "menyebut titik pencapaiannya atau menunjukkan bahwa titik semacam itu tidak ada. Perbedaan "
        "ini bergantung pada selang yang dipilih sehingga selangnya wajib disebut lebih dulu, dan "
        "pembahasan batas atas terkecil sebagai sebuah bilangan tidak dibahas di sini karena tuntas "
        "di: Buku 39 Bab 4.",
        "Keterbatasan sebagai syarat yang berdiri sendiri sudah diperiksa pada Bab 14 buku ini, "
        "sedangkan pengertian batas atas terkecil bagi sebuah himpunan nilai dijelaskan di Buku 39 "
        "Bab 4",
        "Menyebut sebuah batas atas sebagai nilai terbesar yang dicapai tanpa mencari titik "
        "pencapaiannya; memeriksa pencapaian pada selang buka yang kedua ujungnya tidak diikutkan; "
        "menganggap fungsi yang terbatas pasti memiliki nilai terbesar pada selang mana pun",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "teorema nilai ekstrem.",
    ),
    s(
        "Bunyi teorema nilai ekstrem dan syarat selang tertutup",
        "Menyatakan teorema nilai ekstrem beserta kedua syaratnya secara tepat, yaitu kekontinuan "
        "pada sebuah selang yang tertutup dan terbatas, sehingga pembaca dapat memutuskan kapan "
        "teorema itu boleh dipakai",
        [
            "Bunyi teorema nilai ekstrem",
            "Kedua syarat yang tidak boleh dilewatkan",
            "Contoh pemakaian yang sah pada sebuah polinom",
            "Contoh penolakan ketika salah satu syaratnya hilang",
            "Bentuk kesimpulan yang dihasilkan teorema ini",
        ],
        "Teorema nilai ekstrem menyatakan sebuah fungsi yang kontinu pada selang tertutup dan "
        "terbatas mencapai nilai terbesar dan nilai terkecilnya di selang itu; kontinu pada sebuah "
        "selang berarti kontinu di setiap titik dalam selang termasuk kedua ujungnya dengan limit "
        "satu sisi yang sesuai. selang tertutup dan terbatas ditulis [a; b] dengan a dan b berupa "
        "bilangan hingga, dan kesimpulan teoremanya ditulis ada c dan d di [a; b] sehingga f(c) ≤ "
        "f(x) ≤ f(d) untuk setiap x di selang itu.",
        "Pertama periksa apakah selangnya tertutup dan terbatas dengan menyebut kedua ujungnya "
        "sebagai bilangan hingga, lalu periksa kekontinuan fungsinya di setiap titik selang itu "
        "termasuk kedua ujungnya, kemudian bila kedua syarat itu terpenuhi nyatakan nilai terbesar "
        "dan nilai terkecilnya pasti dicapai, selanjutnya cari titik c dan d tempat keduanya dicapai "
        "sehingga f(c) ≤ f(x) ≤ f(d) dengan menghitung nilai fungsi pada titik-titik yang dicurigai, "
        "dan uji ulang bahwa tidak ada titik lain di selang itu yang memberi nilai lebih besar atau "
        "lebih kecil",
        "Contoh: Contoh pertama memakai teorema ini untuk f(x) = x² − 2x pada selang [0; 3] yang "
        "kontinu dan selangnya tertutup sehingga nilai terkecilnya −1 dicapai di x = 1 dan nilai "
        "terbesarnya 3 dicapai di x = 3 dengan f(0) = 0 serta f(2) = 0 sebagai pembanding; contoh "
        "kedua menolak pemakaiannya untuk g(x) = x pada selang (0; 1) karena selangnya tidak tertutup "
        "sehingga batas atas 1 tidak pernah dicapai walaupun fungsinya kontinu. Latihan: tentukan "
        "nilai maksimum dan minimum f(x) = x³ − 3x pada [−2, 2].",
        "Teorema diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan nilai "
        "terbesar dan nilai terkecil, tanpa menurunkannya dari sifat kelengkapan bilangan real. "
        "Teorema ini diterima tanpa pembuktian dari sifat kelengkapan bilangan real, dan pembuktian "
        "itu tidak dibahas di sini karena tuntas di: Buku 39 Bab 5.",
        "Kekontinuan di sebuah titik yang menjadi syarat pertama teorema ini sudah ditetapkan pada "
        "Bab 9 buku ini, sedangkan pencarian nilai ekstrem sebuah fungsi dengan alat turunan "
        "dikerjakan di Buku 06 Bab 16",
        "Memakai teorema ini pada sebuah selang buka lalu menyimpulkan nilai terbesarnya ada; "
        "memeriksa kekontinuan hanya di titik dalam dan melupakan kedua ujung selangnya; menyebut "
        "nilai terbesar sebagai sebuah batas atas tanpa menunjukkan titik pencapaiannya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "teorema nilai ekstrem.",
    ),
    s(
        "Kekontinuan seragam dan satu delta untuk seluruh titik",
        "Memperkenalkan kekontinuan seragam sebagai kekontinuan yang satu deltanya berlaku untuk "
        "seluruh titik di selang itu sekaligus, dan membedakannya dari kekontinuan titik demi titik "
        "yang deltanya boleh berbeda di tiap titik",
        [
            "Beda urutan penetapan delta dan epsilon pada kedua jenis kekontinuan",
            "Contoh fungsi yang kontinu seragam pada seluruh garis real",
            "Contoh fungsi yang kontinu namun tidak seragam pada sebuah selang buka",
            "Arti satu delta bagi seluruh selang",
        ],
        "Kekontinuan titik demi titik berarti untuk setiap titik dan setiap epsilon ada delta yang "
        "bergantung pada titik itu; kekontinuan seragam berarti untuk setiap epsilon ada satu delta "
        "yang berlaku untuk setiap pasangan titik di selang itu; delta seragam adalah delta yang "
        "tidak bergantung pada titiknya. kekontinuan seragam ditulis untuk setiap epsilon > 0 ada "
        "delta > 0 sehingga |x − y| < delta berakibat |f(x) − f(y)| < epsilon bagi setiap x dan y di "
        "selang itu, dan ketergantungan delta pada titiknya ditandai dengan menulis delta sebagai "
        "fungsi dari titik tersebut.",
        "Pertama tetapkan epsilon lebih dulu tanpa menyebut titiknya, lalu cari delta yang hanya "
        "bergantung pada epsilon, kemudian uji delta itu pada dua titik sembarang di selang dengan "
        "memeriksa apakah |x − y| < delta berakibat |f(x) − f(y)| < epsilon, selanjutnya bila satu "
        "calon delta gagal pada satu pasangan titik nyatakan bahwa calon delta itu kurang ketat dan "
        "cari delta baru yang tetap hanya bergantung epsilon, karena kegagalan satu calon delta bukan "
        "bukti ketidaksamaan sifat, dan simpulkan jenis kekontinuan yang dimiliki fungsi itu pada "
        "selang tersebut",
        "Contoh: Contoh pertama memeriksa f(x) = 2x pada seluruh garis real dengan epsilon = 0,1 "
        "sehingga delta = 0,05 berlaku untuk setiap pasangan titik karena |f(x) − f(y)| = 2|x − y| = "
        "2 × 0,05 = 0,1; contoh kedua memeriksa g(x) = 1/x pada selang (0; 1) yang kontinu di setiap "
        "titiknya namun tidak seragam sebab untuk epsilon = 0,1 pasangan x = 0,01 dan y = 0,011 "
        "memberi |x − y| = 0,001 dengan selisih nilai 100 − 90,90909091 = 9,09090909. Latihan: "
        "tentukan nilai ekstrem f(x) = |x − 1| pada [0, 2] dan jelaskan mengapa titik x = 1 ikut "
        "diperiksa.",
        "Perbedaan ini dijelaskan lewat urutan penetapan delta terhadap titiknya dan lewat satu "
        "contoh berangka, tanpa membuktikan teorema yang menyatakan selang tertutup menjamin "
        "kekontinuan seragam. Selang tempat kekontinuan seragam diuji wajib disebut karena sifat ini "
        "dapat hilang ketika selangnya diperluas, dan buktinya dari sifat kelengkapan tidak dibahas "
        "di sini karena tuntas di: Buku 39 Bab 5.",
        "Urutan penetapan epsilon lalu delta yang dibalik pada sifat ini berasal dari definisi yang "
        "dibangun pada Bab 2 buku ini, sedangkan pernyataan bahwa selang tertutup menjamin "
        "kekontinuan seragam dibuktikan di Buku 39 Bab 5",
        "Menyebut kekontinuan di setiap titik sebagai kekontinuan seragam tanpa memeriksa apakah satu "
        "delta berlaku untuk semuanya; mencari delta sesudah titiknya ditetapkan lalu mengklaim delta "
        "itu seragam; memperluas sebuah selang tanpa memeriksa ulang apakah delta seragamnya masih "
        "berlaku",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "teorema nilai ekstrem.",
    ),
    s(
        "Kegagalan pada selang buka dan pada fungsi yang terputus",
        "Menunjukkan dua jalan kegagalan teorema nilai ekstrem yaitu selang yang tidak menutup dan "
        "fungsi yang terputus, sehingga pembaca dapat mengenali sumber kegagalannya dan tidak "
        "menyalahkan teoremanya",
        [
            "Kegagalan karena ujung selangnya tidak diikutkan",
            "Kegagalan karena sebuah loncat hingga di dalam selang",
            "Contoh angka masing-masing jalan",
            "Cara memperbaiki syaratnya agar teorema itu kembali berlaku",
        ],
        "Selang buka adalah selang yang tidak mengikutkan ujungnya sehingga titik pencapaian dapat "
        "terletak di luar selang; fungsi terputus adalah fungsi yang memiliki sebuah titik tempat "
        "limit kiri dan limit kanannya tidak sama atau tidak sama dengan nilai fungsinya; loncat "
        "hingga adalah selisih antara kedua limit satu sisi yang berupa bilangan hingga. ketiadaan "
        "nilai terbesar ditulis tidak ada c di selang itu sehingga f(c) = M, keterputusan di c "
        "ditulis limit kiri di c tidak sama dengan limit kanan di c, dan perbaikan syaratnya ditulis "
        "dengan mengganti selang buka menjadi selang tutup.",
        "Pertama sebut syarat teorema yang diduga tidak terpenuhi, lalu tunjukkan kegagalannya dengan "
        "menghitung nilai fungsi pada titik-titik yang semakin mendekati ujung selang atau titik "
        "loncatannya, kemudian bandingkan nilai-nilai itu dengan calon nilai terbesar M untuk "
        "memperlihatkan bahwa f(x) ≠ M untuk setiap x di selang itu, selanjutnya perbaiki syaratnya "
        "dengan menutup selangnya atau dengan menghilangkan keterputusannya, dan uji ulang apakah "
        "sesudah perbaikan itu teoremanya kembali berlaku",
        "Contoh: Contoh pertama menelaah g(x) = x untuk x < 1 dan g(x) = 0,5 untuk x ≥ 1 pada selang "
        "[0; 2] yang tertutup namun terputus di x = 1 sehingga g(0,9) = 0,9 mendekati 1 tetapi g(1) = "
        "0,5 dan nilai terbesar 1 tidak pernah dicapai; contoh kedua menelaah f(x) = x pada selang "
        "(0; 1) yang kontinu namun selangnya buka sehingga f(0,99) = 0,99 dan nilai terbesar 1 "
        "terletak di ujung yang tidak diikutkan. Latihan: tentukan nilai maksimum f(x) = 1/(x + 1) "
        "pada [0, 2].",
        "Kegagalan ditunjukkan dengan menghitung nilai fungsi pada titik-titik yang semakin mendekati "
        "ujung selang atau titik loncatannya, tanpa membuktikan ketiadaan nilai terbesar secara "
        "formal. Kegagalan yang ditunjukkan di sini bersifat contoh dan tidak menggantikan sebuah "
        "penolakan formal, sedangkan fungsi sepotong sebagai sumber keterputusan yang paling sering "
        "muncul tidak dibahas di sini karena tuntas di: Buku 02 Bab 5.",
        "Jenis keterputusan yang membuat nilai terbesar tidak tercapai di sini sudah digolongkan pada "
        "Bab 10 buku ini, sedangkan fungsi sepotong sebagai sumber keterputusan itu dijelaskan di "
        "Buku 02 Bab 5",
        "Menyalahkan teoremanya padahal syarat selang tertutup atau syarat kekontinuan yang tidak "
        "terpenuhi; menganggap fungsi yang terputus pada satu titik saja masih dapat dijamin mencapai "
        "nilai terbesarnya; menutup sebuah selang tanpa memeriksa apakah fungsinya masih terdefinisi "
        "di kedua ujungnya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "teorema nilai ekstrem.",
    ),
    s(
        "Kasus batas: fungsi satu per x pada selang buka",
        "Menguji teorema nilai ekstrem pada fungsi satu per x yang selangnya buka di sebelah kiri, "
        "sehingga pembaca melihat kegagalan keterbatasan dan kegagalan pencapaian terjadi bersamaan "
        "pada satu objek",
        [
            "Perilaku 1/x pada selang (0",
            "1] yang tidak terbatas di atas, nilai terkecil yang tetap dicapai di ujung kanannya, arti "
            "kasus ini bagi kedua syarat teorema, dan perbandingannya dengan selang yang ditutup di kedua "
            "ujung",
        ],
        "Tidak terbatas di atas berarti untuk setiap bilangan M ada x di selang itu dengan f(x) > M; "
        "nilai terkecil yang dicapai berarti ada c di selang itu sehingga f(c) ≤ f(x) untuk setiap x "
        "di selang itu; ujung buka adalah ujung sebuah selang yang tidak diikutkan sebagai "
        "anggotanya. selangnya ditulis (0; 1] sehingga 0 tidak diikutkan namun 1 diikutkan, ketiadaan "
        "batas atas ditulis f(x) > M untuk setiap M yang diberikan, dan nilai terkecilnya ditulis "
        "f(1) = 1.",
        "Pertama tetapkan sebuah bilangan M sebesar apa pun sebagai calon batas atas, lalu pilih x = "
        "1/M bila M lebih besar dari 1 sehingga x tetap berada di dalam selang (0; 1], kemudian "
        "hitung f(x) = 1/x = M yang menunjukkan calon itu dapat dilampaui, selanjutnya periksa ujung "
        "kanan selangnya dengan menghitung f(1) = 1 dan bandingkan dengan nilai fungsi di titik lain, "
        "dan simpulkan bahwa nilai terkecilnya dicapai di x = 1 sementara nilai terbesarnya tidak ada",
        "Contoh: Contoh pertama menghitung f(x) = 1/x pada selang (0; 1] di tiga titik yaitu f(1) = "
        "1, f(0,1) = 10, dan f(0,01) = 100 sehingga calon batas atas M = 50 sudah terlampaui di x = "
        "0,1; contoh kedua memeriksa apakah nilai terkecilnya dicapai pada selang yang sama dan "
        "memperoleh f(1) = 1 yang tidak melebihi f(x) untuk setiap x di selang itu, sehingga nilai "
        "terkecilnya ada walaupun nilai terbesarnya tidak. Latihan: jelaskan mengapa f(x) = 1/x tidak "
        "memenuhi syarat teorema nilai ekstrem pada [−1, 1].",
        "Kasus ini dihitung pada tiga titik yang semakin dekat ke nol sehingga pembaca dapat menyebut "
        "bahwa tidak ada batas atas hingga, tanpa memakai perilaku tak hingga sebagai alat bukti. "
        "Selang yang ditinjau tidak memuat nol sehingga fungsinya terdefinisi di setiap titiknya, dan "
        "perilaku hasil bagi yang penyebutnya menuju nol sudah diuraikan pada Bab 12 buku ini "
        "sehingga tidak ada materi yang didelegasikan.",
        "Perilaku hasil bagi yang penyebutnya menuju nol sudah diuraikan pada Bab 12 buku ini, "
        "sedangkan pembacaan grafik sebuah fungsi yang meledak di ujung selang dikerjakan di Buku 06 "
        "Bab 8",
        "Menyebut fungsi ini terbatas karena nilainya kecil di dekat ujung kanan selangnya; "
        "menganggap nilai terkecil yang dicapai sekaligus menjamin adanya nilai terbesar; menutup "
        "selangnya di nol tanpa menyadari fungsinya tidak terdefinisi di titik itu",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "teorema nilai ekstrem.",
    ),
)
