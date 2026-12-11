# -*- coding: utf-8 -*-
"""bab01_c24.py — Bab 24 Buku 01: Formulasi fungsi model dari kendala geometri dan fisis."""

from _umum import bab, s

BAB = bab(
    "Formulasi fungsi model dari kendala geometri dan fisis",
    "Deskripsi verbal dan gambar diterjemahkan menjadi fungsi satu peubah melalui pemilihan "
    "peubah, pemakaian kendala geometri atau fisis untuk mengeliminasi peubah kedua, serta "
    "pembatasan domain sesuai makna besarannya, dan pembaca mampu menyusun fungsi model dari soal "
    "kendala, menentukan domain fisis beserta alasannya, dan menguji model dengan dimensi serta "
    "kasus batas, dan optimasi melalui turunan dan laju berkaitan tidak dikerjakan, karena "
    "modelnya dibatasi pada satu peubah bebas. Tanpa optimasi melalui turunan yang milik Buku 05 "
    "Bab 3 dan tanpa laju berkaitan di Buku 04 Bab 7; model dibatasi pada satu peubah bebas.",
    s(
        "Memilih peubah dan menuliskan relasi awal",
        "Pembaca dapat memilih peubah yang paling efisien dalam sebuah soal kendala lalu menuliskan "
        "relasi awal yang menghubungkan seluruh besaran yang disebutkan.",
        [
            "Pemilihan peubah bebas dan peubah terikat",
            "Penulisan besaran sasaran sebagai ungkapan dua peubah lebih dulu",
            "Pencatatan satuan setiap besaran",
            "Pendataan relasi yang tersedia dari soal",
        ],
        "Peubah bebas adalah besaran yang nilainya boleh dipilih dalam domain model. Peubah terikat "
        "adalah besaran yang nilainya ditentukan oleh peubah bebas melalui kendala yang diberikan "
        "soal. x untuk peubah bebas yang dipilih; y atau lambang lain untuk peubah terikat; setiap "
        "lambang disertai satuannya dalam kalimat yang diawali kata misalkan.",
        "Definisikan peubah beserta satuannya, tulis besaran sasaran sebagai ungkapan dua peubah, "
        "lalu daftar seluruh hubungan yang diberikan soal sebagai bahan eliminasi.",
        "Contoh: Untuk pagar persegi panjang dengan kawat 40 m, misalkan x lebarnya sehingga "
        "panjangnya 20 − x dan luasnya L(x) = x(20 − x) dalam satuan meter persegi. Latihan: tuliskan "
        "relasi awal untuk pagar persegi panjang berkawat 60 m dengan lebar x.",
        "Prosedur empat langkah pada tiga soal kendala berbeda jenis, masing-masing berhenti pada "
        "relasi dua peubah sebelum eliminasi dikerjakan. Model dibatasi pada satu peubah bebas; bila "
        "soal memberi dua peubah bebas tanpa kendala tambahan, formulasi satu peubah tidak mungkin "
        "dilakukan.",
        "Bab 11 buku ini menetapkan domain dan aturan fungsi yang menjadi bentuk akhir model, Bab 23 "
        "memakai fungsi model untuk mengukur laju perubahan rata-rata, dan optimasi nilainya "
        "dikerjakan di Buku 05 Bab 3.",
        "Memilih dua peubah bebas tanpa rencana eliminasi; menuliskan besaran sasaran tanpa satuan; "
        "mendefinisikan peubah setelah persamaannya disusun sehingga artinya kabur.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 teorema akar rasional.",
    ),
    s(
        "Kendala geometri untuk mengeliminasi variabel kedua",
        "Pembaca dapat memakai kendala geometri atau fisis dalam soal untuk menghapus peubah kedua "
        "sehingga model tersisa sebagai fungsi satu peubah.",
        [
            "Kendala keliling dan luas",
            "Kendala teorema Pythagoras pada bentuk segitiga",
            "Kendala perbandingan pada bangun serupa",
            "Substitusi hasil penyelesaian kendala ke relasi awal",
        ],
        "Kendala adalah hubungan tambahan yang diberikan soal sehingga peubah terikat dapat "
        "dinyatakan melalui peubah bebas. Eliminasi adalah substitusi hubungan itu ke dalam relasi "
        "awal. Kendala dituliskan sebagai persamaan, misalnya 2x + 2y = 40; hasil penyelesaiannya y = "
        "20 − x disubstitusi ke relasi sasaran L = xy.",
        "Selesaikan kendala terhadap peubah terikat, substitusikan ke relasi sasaran, lalu "
        "sederhanakan sehingga diperoleh fungsi satu peubah berbentuk polinomial atau rasional.",
        "Contoh: Kotak tanpa tutup bervolume 32 m³ beralas persegi x dan tinggi t; kendala x²t = 32 "
        "memberi t = 32/x² sehingga luas permukaannya L(x) = x² + 4x(32/x²) = x² + 128/x. Latihan: "
        "eliminasi peubah kedua pada kotak tanpa tutup bervolume 27 m³ beralas persegi.",
        "Tiga contoh eliminasi lengkap dengan penulisan fungsi satu peubah hasil akhirnya beserta "
        "penyederhanaan aljabar yang menyertainya. Kendala harus berupa persamaan yang dapat "
        "diselesaikan; bila kendala berbentuk pertidaksamaan, perannya membatasi domain dan bukan "
        "mengeliminasi peubah.",
        "Bab 7 buku ini melatih penyederhanaan pecahan yang muncul pada model hasil eliminasi, Bab 8 "
        "menyediakan alat geometri koordinat untuk kendala berbentuk jarak, dan optimasi modelnya "
        "dikerjakan di Buku 05 Bab 3.",
        "Mengeliminasi sebelum kendala diselesaikan terhadap peubah terikat; memakai kendala "
        "pertidaksamaan sebagai persamaan; lupa menyederhanakan hasil substitusi sehingga modelnya "
        "sulit dipakai.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 teorema akar rasional.",
    ),
    s(
        "Batas domain fisis dan alasan penetapannya",
        "Pembaca dapat menentukan domain model dari makna fisis peubahnya serta menjelaskan alasan "
        "setiap batas yang diberlakukan pada domain itu.",
        [
            "Syarat besaran panjang dan waktu yang tidak negatif",
            "Syarat penyebut tidak nol pada model rasional",
            "Batas atas dari kendala bahan atau kapasitas",
            "Penulisan domain beserta alasan tiap ujungnya",
        ],
        "Domain fisis adalah himpunan nilai peubah yang masuk akal dalam konteks soal dan biasanya "
        "lebih sempit daripada domain aljabar fungsi yang bersangkutan. Domain dituliskan sebagai "
        "interval, misalnya 0 < x < 20; ujung yang tidak tercapai ditandai kurung lengkung beserta "
        "alasan fisis yang menyertainya.",
        "Daftarkan seluruh syarat fisis dan syarat aljabar, selesaikan masing-masing menjadi "
        "interval, lalu ambil irisannya sebagai domain model dan nyatakan alasan setiap ujungnya.",
        "Contoh: Model L(x) = x(20 − x) untuk pagar berkawat 40 m berdomain 0 < x < 20 karena x = 0 "
        "dan x = 20 membuat salah satu sisinya hilang sehingga tidak terbentuk persegi panjang. "
        "Latihan: tentukan batas domain fisis model pagar berkawat 60 m.",
        "Penentuan domain pada tiga model berbeda dengan alasan tiap batas dinyatakan dalam satu "
        "kalimat, termasuk kasus interval terbuka di ujung atas. Bila domain fisisnya kosong, model "
        "itu tidak menggambarkan situasi yang mungkin sehingga pemilihan peubah atau pembacaan "
        "soalnya perlu ditinjau ulang.",
        "Bab 2 buku ini menyediakan penyelesaian pertidaksamaan yang menghasilkan interval domain, "
        "Bab 11 menetapkan domain alami sebagai pembandingnya, dan optimasi pada interval tertutup "
        "dikerjakan di Buku 05 Bab 4.",
        "Memakai domain aljabar penuh untuk besaran fisis; menulis domain [0, 20] padahal kedua "
        "ujungnya tidak menghasilkan bangun; melupakan syarat penyebut tidak nol pada model rasional.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 teorema akar rasional.",
    ),
    s(
        "Uji dimensi serta uji kasus batas model",
        "Pembaca dapat memeriksa kewajaran sebuah model fungsi melalui kesesuaian satuan setiap "
        "sukunya dan melalui perilakunya pada kasus batas domain.",
        [
            "Pemeriksaan satuan setiap suku",
            "Uji kasus batas ketika peubah mendekati ujung domain",
            "Pembandingan nilai model dengan taksiran kasar",
            "Tindakan yang diambil bila salah satu uji gagal",
        ],
        "Uji dimensi adalah pemeriksaan bahwa seluruh suku pada sebuah ungkapan memiliki satuan yang "
        "sama. Kasus batas adalah nilai peubah di ujung domain atau nilai ekstrim yang membuat model "
        "mudah ditaksir. Satuan dituliskan di samping lambang, misalnya meter dan detik; kasus batas "
        "ditandai dengan menyubstitusi x yang mendekati nol atau mendekati ujung atas domain.",
        "Periksa satuan setiap suku lebih dulu, lalu hitung nilai model pada dua kasus batas, dan "
        "bandingkan hasilnya dengan taksiran yang wajar dari konteks soal.",
        "Contoh: Model L(x) = x² + 128/x untuk kotak bervolume 32 m³ lolos uji dimensi karena x² "
        "bersatuan m² dan 128/x juga m², sedangkan kasus batas x mendekati nol membuat L membesar "
        "tanpa batas. Latihan: uji dimensi model V(x) = x(30 − 2x) untuk kotak dari karton persegi.",
        "Kedua uji diterapkan pada tiga model lengkap dengan kesimpulan diterima atau ditolak, "
        "disertai perbaikan bila ditemukan ketidaksesuaian. Kedua uji hanya menyaring model yang "
        "jelas keliru; model yang lolos uji tetap memerlukan pemeriksaan terhadap seluruh syarat yang "
        "diberikan soal.",
        "Bab 20 buku ini memakai perilaku ujung untuk menafsirkan model polinomial, Bab 23 mengukur "
        "laju perubahan model yang sama, dan verifikasi model terhadap data nyata dibahas di Buku 40 "
        "Bab 7.",
        "Menjumlahkan suku bersatuan meter dengan suku bersatuan meter persegi; menguji model hanya "
        "pada satu nilai tengah; menganggap model benar karena aljabarnya rapi tanpa memeriksa "
        "konteksnya.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 teorema akar rasional.",
    ),
    s(
        "Kasus batas: memakai domain aljabar penuh untuk besaran fisis",
        "Pembaca dapat menunjukkan akibat pemakaian domain aljabar penuh pada model besaran fisis "
        "lalu memperbaiki domain beserta tafsiran hasil yang diperoleh.",
        [
            "Contoh model luas dengan domain aljabar seluruh ℝ",
            "Nilai negatif yang tidak bermakna sebagai besaran",
            "Titik ujung yang menghasilkan bangun degenerasi",
            "Penulisan ulang domain beserta alasan fisisnya",
        ],
        "Domain aljabar adalah himpunan nilai yang membuat ungkapan fungsi terdefinisi. Bangun "
        "degenerasi adalah bangun yang salah satu ukurannya nol sehingga luas atau volumenya hilang. "
        "L(x) = x(20 − x) dengan domain aljabar ℝ; domain fisis (0, 20); nilai L(−5) = −125 sebagai "
        "contoh hasil yang tidak bermakna bagi besaran luas.",
        "Tentukan domain aljabar lebih dulu, lalu saring dengan syarat fisis berupa tanda dan makna "
        "besaran, dan tuliskan domain akhir beserta alasan setiap batasnya.",
        "Contoh: Model L(x) = x(20 − x) terdefinisi untuk semua x secara aljabar, tetapi L(−5) = "
        "(−5)(25) = −125 m² tidak bermakna sebagai luas sehingga domain fisisnya (0, 20). Latihan: "
        "jelaskan mengapa domain aljabar model luas tidak semuanya bermakna fisis.",
        "Satu contoh penuh yang membandingkan domain aljabar dengan domain fisis, ditutup prosedur "
        "periksa tiga langkah untuk model satu peubah. Penyaringan syarat fisis tidak mengubah bentuk "
        "fungsinya; yang berubah hanya wilayah tempat fungsi itu boleh dipakai sebagai model situasi "
        "nyata.",
        "Bab 2 buku ini menyediakan penyelesaian pertidaksamaan yang menyaring domain, Bab 11 "
        "membedakan domain alami dari domain yang ditetapkan, dan optimasi model pada domain fisis "
        "dikerjakan di Buku 05 Bab 4.",
        "Melaporkan solusi pada x negatif sebagai jawaban soal; menguji model hanya pada domain "
        "aljabar; menulis domain fisis tanpa alasan sehingga batasnya tidak dapat "
        "dipertanggungjawabkan.",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §7.1 teorema akar rasional.",
    ),
    s(
        "Daftar periksa mandiri sebelum masuk kalkulus",
        "Pembaca mampu menilai kesiapan dirinya lewat daftar periksa yang dapat diuji sendiri, lalu "
        "menentukan bab mana yang perlu diulang.",
        [
            "Sepuluh butir kemampuan yang harus dikuasai tanpa melihat catatan",
            "Cara menguji diri pada tiap butir",
            "Penunjukan bab ulangan bagi butir yang belum lolos",
        ],
        "Daftar periksa adalah senarai kemampuan yang diuji dengan soal kecil, bukan dengan membaca "
        "ulang. Butir yang belum lolos menunjuk bab tertentu untuk diulang.",
        "Pertama kerjakan satu soal kecil untuk tiap butir tanpa catatan, lalu tandai butir yang "
        "gagal, kemudian ulangi bab yang ditunjuk, misalnya butir domain fungsi menunjuk Bab 11.",
        "Contoh: butir menyederhanakan akar diuji dengan √(72x⁵) dan menunjuk Bab 4 bila gagal, "
        "sedangkan butir menentukan domain diuji dengan (x + 1)/(x² − 4) dan menunjuk Bab 7. Latihan: "
        "uji dirimu pada butir jarak titik ke garis dan sebut bab yang perlu diulang bila gagal. "
        "Latihan: periksa hasil penyelesaian 3x + 7 = 1 dengan urutan tanda, besaran, lalu substitusi "
        "balik.",
        "Daftar periksa ini hanya menilai kesiapan memakai Buku 01; kemampuan menurunkan dan "
        "mengintegralkan dinilai pada Buku 04 dan Buku 09.",
        "Subbab ini menutup Bab 24 dan seluruh Buku 01, lalu menyerahkan pembaca ke Buku 02.",
        "Menilai kesiapan dengan membaca ulang catatan, sehingga butir yang sebenarnya belum dikuasai "
        "tampak sudah dikuasai.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 daftar periksa prasyarat.",
    ),
)
