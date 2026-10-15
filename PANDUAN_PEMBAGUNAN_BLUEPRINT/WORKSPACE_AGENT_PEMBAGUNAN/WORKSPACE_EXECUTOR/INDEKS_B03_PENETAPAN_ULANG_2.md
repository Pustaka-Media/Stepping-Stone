# INDEKS BUKU 03 — PENETAPAN ULANG #2 (keluaran Auditor)

Diterbitkan: 2026-10-15 di branch Auditor `arena/efbcc74e-panduan-kerja-arena-agent`
Pemakai: Agent Eksekutor, `WORKSPACE_EXECUTOR/`
Status: **satu-satunya sumber indeks Buku 03 yang berlaku**, menggantikan indeks yang hilang bersama scratch

## 1. Sifat berkas ini (baca sebelum memakai)

Berkas ini **bukan salinan verbatim** indeks yang hilang. Indeks lama (`calc_b3.json` dan
`indeks_b03.py` hasil susunan ronde-ronde sebelumnya) tidak tersimpan di mana pun dalam repo
dan tidak tertinggal di konteks percakapan Auditor, sehingga tidak dapat disalin ulang
butir demi butir. Yang dilakukan Auditor di sini adalah **menetapkan kembali** indeks itu
atas mandat Pasal 39 huruf D.2 angka 1, yang sendiri memerintahkan bahwa bahan yang hilang
"harus diminta ulang kepada Auditor".

Konsekuensinya, setiap butir di bawah membawa salah satu dari tiga status berikut. Status
tidak ditulis di dalam blok mesin agar blok itu tetap dapat disuntik apa adanya; status
dicatat pada tabel Bagian 3.

    [T]  TERBUKTI DARI REPO — ada di dalam berkas yang sudah di-commit, dapat diperiksa ulang
    [F]  DITERBITKAN DARI FIELD — disusun dari 300 field Bab 1-6 yang byte-exact, sehingga
         indeks menyesuaikan isi, bukan isi menyesuaikan indeks
    [B]  BARU — Bab 7 sampai 17 belum pernah ditulis dalam bentuk field mana pun, jadi
         butisnya merupakan penetapan pertama, bukan pengiriman ulang

Yang **tidak** dilakukan Auditor: mengarang judul lalu menyebutnya "kiriman ulang", dan
mengubah isi 300 field yang sudah terbukti. Blok di Bagian 2 sudah lolos pemeriksaan
mekanik `periksa_indeks_b03.py` (Bagian 4), sehingga `cek_sendiri.py` tidak akan
memperpanjang daftar temuan akibat baris indeks.

## 2. Blok indeks (format yang diminta Eksekutor, satu baris per butir)

=== MULAI INDEKS ===

JUDUL BUKU: Limit dan Kekontinuan
META Fokus: Keberadaan dan nilai limit fungsi real satu peubah: gagasan pendekatan terukur, definisi epsilon-delta dan urutan kuantornya, limit satu sisi beserta syarat keterbatasannya, teknik pembuktian dan penolakan, bentuk tak tentu 0/0, teorema apit dan sumber geometrisnya, teorema nilai antara dan nilai ekstrem, kekontinuan titik demi titik dan kekontinuan seragam, perilaku tak hingga dua arah, serta kasus batas yang menolak setiap generalisasi yang terlalu luas.
META Level: Dasar hingga menengah
META Posisi dalam seri: Kluster 1: Fondasi dan Kalkulus Diferensial, Buku 03 dari 36. Menjadi pintu masuk kalkulus diferensial bagi Buku 04 sampai Buku 08 dan prasyarat langsung bagi seluruh buku integral pada Kluster 2.
META Prasyarat: Seluruh bab Buku 01, yaitu sistem bilangan real dan notasi interval, pertidaksamaan dan nilai mutlak, faktorisasi serta pecahan rasional, konsep pemetaan dan domain alami, trigonometri radian dan identitas kerja, fungsi sepotong dan tangga, serta hasil bagi beda hingga; ditambah kemampuan membaca grafik fungsi yang dibangun di Buku 02.
META Jalur inti dan pengayaan: Bab 1 sampai Bab 17 merupakan jalur inti tanpa bab pengayaan terpisah. Subbab E setiap bab menggarap kasus batas yang ditentukan khusus untuk bab itu (lihat daftar subbab E pada Bagian 3), bukan peran generik yang seragam. Bab 17 adalah bab sintesis yang tidak menambah konsep baru dan dilarang menjadi katalog ulang.
META Tujuan buku: Menjadikan pembaca mampu memutuskan sendiri apakah sebuah limit ada, membuktikannya dengan epsilon-delta atau menolaknya melalui dua wilayah pendekatan, dan menyatakan setiap kesimpulan beserta syarat keberlakuannya tanpa bergantung pada pembacaan tabel atau gambar.
META Cakupan: Gagasan limit dari kemiringan sekan dan pemisahan nilai di titik dari nilai di sekitarnya, definisi epsilon-delta dengan urutan kuantor dan pencarian delta, limit satu sisi dan titik ujung domain, teknik pembuktian dan penolakan klaim, bentuk tak tentu 0/0 lewat pembatalan faktor dan rasionalisasi, teorema apit dengan rantai luas lingkaran satuan, limit trigonometri khusus dan syarat radian, teorema nilai antara dan keberadaan akar, klasifikasi kekontinuan dan diskontinuitas, hukum aljabar limit dan komposisi, limit tak hingga dan limit di tak hingga, kekontinuan hasil operasi dan fungsi elementer, kriteria kemonotonan, bentuk berulang dan bersarang, teorema nilai ekstrem dan kekontinuan seragam, serta satu bab sintesis. Daftar kelompok konsep wajib buku ini: (1) pengertian limit sebagai pendekatan terukur; (2) definisi epsilon-delta dan urutan kuantornya; (3) limit satu sisi dan syarat keterbatasan limit; (4) teknik pembuktian limit dan penolakannya; (5) bentuk tak tentu 0/0 dan pembatalan faktor sekutu; (6) teorema apit dan batas geometris; (7) limit trigonometri khusus dan syarat radian; (8) teorema nilai antara dan keberadaan akar; (9) kekontinuan satu titik dan klasifikasi diskontinuitas; (10) diskontinuitas loncat, fungsi sepotong, dan nilai mutlak; (11) hukum aljabar limit dan limit komposisi; (12) perilaku tak hingga dua arah; (13) kekontinuan hasil operasi dan fungsi elementer; (14) kriteria keberadaan limit melalui kemonotonan; (15) bentuk berulang, bersarang, dan rekursif; (16) teorema nilai ekstrem dan kekontinuan seragam; (17) sintesis dan penilaian klaim.
META Batas cakupan: Tidak dibahas di buku ini karena tuntas di tempat lain: turunan dan seluruh aturan diferensiasi di Buku 04 dan Buku 07; penerapan turunan pada ekstrem dan optimasi di Buku 05; penentuan asimtot sebagai objek penggambaran kurva di Buku 06 Bab 6 sampai Bab 8; aproksimasi linear dan teorema nilai rata-rata di Buku 08; integral dan teorema dasar kalkulus di Buku 09 dan Buku 10; limit serta kekontinuan fungsi dua peubah di Buku 15; teori kekonvergenan barisan dan uji deret di Buku 26 dan Buku 27; deret pangkat dan deret Taylor di Buku 28; perambatan galat dan metode numerik di Buku 29; aksioma lapangan, konstruksi bilangan real, dan sifat kelengkapan di Buku 35 Bab 1 sampai Bab 3; pembuktian menyeluruh identitas trigonometri di berkas Trigonometri Buku 04 sampai Buku 07; serta pembacaan grafik dan tafsir visualnya di Buku 02. Dibahas di buku ini sampai tuntas: definisi epsilon-delta dan cara menyusun delta, syarat dua sisi, alat penolakan klaim limit, penghitungan bentuk tak tentu 0/0 beserta syarat domainnya, penggunaan teorema apit dan sumber geometrisnya, kekontinuan satu titik dan penggolongan kecacatan kurva, penularan kekontinuan melalui operasi aljabar dan komposisi, kriteria kemonotonan, bentuk berulang dan bersarang, teorema nilai antara, teorema nilai ekstrem, serta kekontinuan seragam beserta batas penerapannya.
META Hasil belajar: Pembaca mampu menuliskan definisi epsilon-delta sebagai urutan kuantor dan membuktikan limit fungsi linear dan kuadratik; menemukan delta sebagai fungsi epsilon dengan pembatasan awal yang sah; memutuskan keberadaan limit dua sisi dari kedua limit satu sisi; menghitung bentuk tak tentu 0/0 melalui pembatalan faktor sekutu, rasionalisasi konjugat, identitas jumlah pangkat, dan bentuk baku trigonometri sambil menuliskan syarat domain; menyusun serta menguji dua fungsi penjepit pada teorema apit; memakai teorema nilai antara untuk memastikan dan memperkecil letak akar; menggolongkan diskontinuitas terhapuskan, loncat, dan tak hingga pada rumus maupun kurva; menerapkan hukum aljabar limit beserta syarat keberlakuannya; menyatakan limit tak hingga dan limit di tak hingga dengan tanda yang benar pada tiap sisi; menurunkan kekontinuan fungsi elementer dari fungsi-fungsi penyusunnya; memakai kemonotonan sebagai jaminan keberadaan limit satu sisi; menangani bentuk berulang dan bersarang melalui titik tetap dan selang yang mengecil; menerapkan teorema nilai ekstrem; membedakan kekontinuan titik demi titik dari kekontinuan seragam; serta menolak klaim limit dengan argumen yang dapat dipertanggungjawabkan.
META Pola evaluasi: Soal pembuktian epsilon-delta pada fungsi linear dan kuadratik dengan penilaian atas ketepatan pembatasan delta; penentuan keberadaan limit satu sisi dan dua sisi pada fungsi sepotong; perhitungan bentuk tak tentu dengan kewajiban menuliskan syarat domain hasil pembatalan; penolakan klaim limit melalui dua wilayah pendekatan; penyusunan dan pengujian penjepit pada teorema apit; pemisahan letak akar melalui tabel tanda pada ujung subselang; penggolongan jenis diskontinuitas pada kurva dan pada rumus; penerapan hukum aljabar limit pada bentuk yang belum dapat dibagi langsung; penulisan limit tak hingga beserta tanda pada tiap sisi; uji keberlakuan teorema nilai ekstrem dan kekontinuan seragam pada selang yang disediakan; serta satu tugas sintesis berupa audit atas sembilan klaim limit yang keliru.

BAB 1
JUDUL: Pengertian limit sebagai pendekatan terukur
FOKUS: Kemiringan sekan, tabel nilai dari dua arah, dan pembacaan kecenderungan nilai fungsi di sekitar sebuah titik sebagai jalan masuk gagasan limit sebelum notasi epsilon-delta dipakai.
CAPAIAN: Pembaca dapat menuliskan dugaan limit sebuah fungsi di satu titik beserta alasan numeriknya, memisahkan nilai fungsi di titik dari nilai yang didekati di sekitarnya, dan menjelaskan mengapa limit tetap ada pada titik yang tidak termasuk domain.
BATAS: Tanpa definisi epsilon-delta dan tanpa urutan kuantor; ketelitian gagasan pendekatan ini didefinisikan pada Bab 2 buku ini, sedangkan penulisan domain alami sebuah bentuk aljabar menjadi milik Buku 01 Bab 11.
SUBBAB A: Kemiringan sekan sebagai sumber angka gagasan limit
SUBBAB B: Nilai fungsi di titik dan nilai yang didekati di sekitar titik
SUBBAB C: Dugaan limit dari tabel dua arah dan dari bacaan kurva
SUBBAB D: Fungsi tanpa nilai di titik dan syarat domain hasil penyederhanaan
SUBBAB E: Kasus batas: dua fungsi berbeda rumus dengan limit yang sama

BAB 2
JUDUL: Definisi epsilon-delta dan urutan kuantornya
FOKUS: Pembacaan kalimat limit formal sebagai urutan pilihan, yaitu epsilon diajukan lebih dulu, delta menjadi jawabannya, dan delta tidak boleh bergantung pada peubah masukan.
CAPAIAN: Pembaca dapat menerjemahkan pertidaksamaan bernilai mutlak menjadi selang buka dan pita nilai, menemukan rumus delta untuk fungsi linear dan kuadratik, serta menulis bukti yang berlaku untuk setiap epsilon sekaligus.
BATAS: Konstruksi bilangan real dan sifat kelengkapannya tidak diulang di sini karena tuntas di: Buku 35 Bab 1, sedangkan penolakan limit melalui dua wilayah pendekatan didefinisikan pada Bab 4 buku ini.
SUBBAB A: Urutan kuantor dan larangan delta bergantung pada x
SUBBAB B: Lingkungan dan pita nilai sebagai terjemahan geometris nilai mutlak
SUBBAB C: Delta sebagai fungsi epsilon pada dua keluarga fungsi
SUBBAB D: Menyusun bukti yang berlaku untuk setiap epsilon
SUBBAB E: Kasus batas: epsilon tunggal yang membuktikan terlalu sedikit

BAB 3
JUDUL: Limit satu sisi dan syarat keterbatasan limit
FOKUS: Pemisahan pendekatan menjadi wilayah kiri dan wilayah kanan pada selang buka yang tidak memuat titik itu sendiri, beserta syarat bahwa kedua sisi harus tersedia dan bernilai sama.
CAPAIAN: Pembaca dapat menuliskan limit kiri dan limit kanan dengan notasinya, memutuskan keberadaan limit dua sisi dari keduanya, dan menangani titik ujung domain yang hanya dapat didekati dari satu arah.
BATAS: Titik ujung domain diperlakukan sebagai batas wilayah, bukan sebagai kasus khusus limit; penggolongan kecacatan kurva di sebuah titik didefinisikan pada Bab 9 buku ini, dan notasi fungsi bertingkat menjadi milik Buku 01 Bab 18.
SUBBAB A: Lingkungan titik yang berlubang dan pembelahannya menjadi dua wilayah
SUBBAB B: Definisi limit kiri dan limit kanan beserta notasinya
SUBBAB C: Syarat kesamaan dua sisi bagi keberadaan limit
SUBBAB D: Titik ujung domain yang hanya memiliki satu arah pendekatan
SUBBAB E: Kasus batas: dua aturan yang bertemu di titik percabangan

BAB 4
JUDUL: Teknik pembuktian limit dan penolakannya
FOKUS: Dua arah kerja pada satu klaim limit, yaitu menyusun bukti epsilon-delta dengan penaksiran berjenjang, dan menolak klaim dengan menunjukkan dua himpunan pendekatan yang menghasilkan nilai berbeda.
CAPAIAN: Pembaca dapat membatasi delta lebih dulu agar faktor pengalnya terkendali, memilih angka pembulatan yang tidak merusak ketaksamaan akhir, dan merumuskan penolakan limit tanpa bergantung pada tabel yang terlalu jarang.
BATAS: Fungsi dua peubah dan perambatan galat pembulatan tidak dibahas di sini karena tuntas di: Buku 15 pada limit fungsi dua peubah serta Buku 29 pada galat numerik, sedangkan perilaku tak hingga yang menguji masukan ekstrem didefinisikan pada Bab 12 buku ini.
SUBBAB A: Klaim yang didukung tabel dan kewajiban pembuktian dua arah
SUBBAB B: Penaksiran berjenjang dengan pembatasan delta lebih dulu
SUBBAB C: Penolakan limit melalui dua himpunan pendekatan bernilai berbeda
SUBBAB D: Pengujian dugaan pada masukan yang ekstrem
SUBBAB E: Kasus batas: fungsi Dirichlet pemisah rasional dan irasional

BAB 5
JUDUL: Bentuk tak tentu 0/0 dan pembatalan faktor sekutu
FOKUS: Perhitungan limit pada pecahan yang pembilang dan penyebutnya sama-sama lenyap di titik tujuan, lewat pembatalan faktor sekutu, rasionalisasi konjugat, dan identitas jumlah pangkat.
CAPAIAN: Pembaca dapat memilih teknik penyederhanaan yang tepat untuk bentuk 0/0 yang memuat akar atau fungsi trigonometri, dan menuliskan syarat domain pada setiap hasil pembatalan.
BATAS: Aturan turunan sebagai alat hitung tidak dipakai di sini karena tuntas di: Buku 04, sedangkan aljabar pembatalan faktor dan pola selisih serta jumlah pangkat yang menjadi bahan bakunya tuntas di Buku 01 Bab 7 dan Buku 01 Bab 6.
SUBBAB A: Pembatalan faktor sekutu dan syarat yang wajib menyertainya
SUBBAB B: Rasionalisasi konjugat pada selisih akar kuadrat
SUBBAB C: Faktor sekawan pangkat tiga dan identitas jumlah pangkat
SUBBAB D: Bentuk 0/0 trigonometri tanpa aturan turunan
SUBBAB E: Kasus batas: pembatalan faktor yang menyingkirkan dua titik

BAB 6
JUDUL: Teorema apit dan batas geometris
FOKUS: Penjepitan sebuah fungsi di antara dua fungsi yang limitnya sudah diketahui, beserta rantai ketaksamaan dari perbandingan luas pada lingkaran satuan yang menjadi sumber penjepitnya.
CAPAIAN: Pembaca dapat menyusun dua penjepit yang layak, menolak usulan penjepit yang ketaksamaannya berbalik pada sebagian selang, dan memakai teorema apit pada fungsi yang berosilasi dengan amplitudo meredam.
BATAS: Teorema apit tidak dibuktikan dari sifat kelengkapan di sini dan pembuktiannya tuntas di: Buku 35 Bab 1, sedangkan limit trigonometri khusus yang menjadi pemakai pertama rantai ini didefinisikan pada Bab 7 buku ini.
SUBBAB A: Bunyi teorema apit dan kelonggaran syaratnya pada selang berlubang
SUBBAB B: Memilih dua fungsi penjepit yang limitnya sudah diketahui
SUBBAB C: Rantai luas pada lingkaran satuan sebagai sumber ketaksamaan
SUBBAB D: Penolakan usulan penjepit dengan mencari tempat ketaksamaan berbalik
SUBBAB E: Kasus batas: osilasi teredam pada x sin(1/x)

BAB 7
JUDUL: Limit trigonometri khusus dan syarat radian
FOKUS: Tiga limit baku pada fungsi trigonometri di titik nol, penyesuaian argumen dan koefisien, serta keharusan mengukur sudut dalam radian agar ketaksamaan penjepit tetap sah.
CAPAIAN: Pembaca dapat menurunkan nilai limit bentuk sinus per x, kosinus, dan tangen pada argumen yang sudah disetel, serta menjelaskan mengapa bentuk baku itu gagal ketika derajat dipakai.
BATAS: Identitas trigonometri tidak diturunkan di sini karena pembuktiannya tuntas di: berkas Trigonometri Buku 04 sampai Buku 07, dan penjepit geometris yang memayunginya disediakan oleh Bab 6 buku ini.
SUBBAB A: Limit sinus x per x dari rantai luas dan teorema apit
SUBBAB B: Limit kosinus dan bentuk selisih satu kurang kosinus
SUBBAB C: Limit tangen dan batas tempatnya terdefinisi
SUBBAB D: Penyesuaian argumen dan koefisien pada ketiga bentuk baku
SUBBAB E: Kasus batas: fungsi sinc dan nilai yang harus didefinisikan ulang

BAB 8
JUDUL: Teorema nilai antara dan keberadaan akar
FOKUS: Penggunaan sifat nilai antara pada fungsi yang kontinu di selang tertutup untuk memastikan keberadaan akar, mempersempit letaknya, dan membuktikan adanya akar real bagi polinomial berderajat ganjil.
CAPAIAN: Pembaca dapat memutuskan bahwa sebuah akar real ada di dalam selang yang ditentukan, memperkecil selang itu melalui tabel tanda, dan menjelaskan mengapa teorema tidak berbicara apa pun di luar syaratnya.
BATAS: Teorema dinyatakan dengan kekontinuan sebagai syarat yang diterima lebih dulu, sedangkan syarat kekontinuan itu sendiri didefinisikan pada Bab 9 buku ini; kepastian selang bersarang dituntaskan di Buku 35 Bab 1 sampai Bab 3.
SUBBAB A: Bunyi teorema nilai antara dan syarat selang tertutup
SUBBAB B: Pemisahan letak akar melalui tabel tanda pada ujung subselang
SUBBAB C: Keberadaan akar real bagi polinomial berderajat ganjil
SUBBAB D: Kegagalan teorema ketika kekontinuan terputus di tengah selang
SUBBAB E: Kasus batas: akar ganda dan tabel tanda yang tidak berubah

BAB 9
JUDUL: Kekontinuan satu titik dan klasifikasi diskontinuitas
FOKUS: Kekontinuan di sebuah titik sebagai kesamaan antara limit dan nilai fungsi, beserta penggolongan kecacatan ketika salah satu dari tiga syaratnya gagal dipenuhi.
CAPAIAN: Pembaca dapat menguji tiga syarat kekontinuan pada titik yang diberikan, memisahkan kecacatan yang dapat dihapus dari yang tidak dapat dihapus, dan membaca keduanya pada kurva maupun pada rumus.
BATAS: Kekontinuan per operasi fungsi dan kekontinuan keluarga fungsi elementer didefinisikan pada Bab 13 buku ini, sedangkan kasus fungsi yang aturannya berganti diserahkan ke bab berikutnya tanpa pengulangan di sini.
SUBBAB A: Tiga syarat kekontinuan di satu titik dan cara mengujinya
SUBBAB B: Diskontinuitas terhapuskan dan pengisian lubang pada kurva
SUBBAB C: Kekontinuan dari kiri dan dari kanan sebagai syarat terpisah
SUBBAB D: Klasifikasi kecacatan pada fungsi yang aturannya berubah
SUBBAB E: Kasus batas: fungsi Thomae dan kekontinuan di titik irasional

BAB 10
JUDUL: Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak
FOKUS: Bentuk kecacatan yang lahir ketika aturan fungsi berganti di sebuah titik, yaitu besarnya loncatan antara dua sisi, fungsi sepotong bersyarat, dan sudut pada grafik nilai mutlak.
CAPAIAN: Pembaca dapat menghitung besar loncatan, menuliskan aturan tiap wilayah dengan syarat yang tepat, dan memutuskan apakah sebuah titik sudut masih kontinu meskipun limit kemiringannya tidak ada.
BATAS: Notasi kurung kurawal serta grafik fungsi lantai dan fungsi atap diterima sebagai bahan baca yang sumbernya ada di Buku 01 Bab 18; pengujian kekontinuan di titik ujung kurva mengikuti Bab 9 buku ini tanpa pembuktian ulang.
SUBBAB A: Besar loncatan dan cara menghitungnya dari dua limit satu sisi
SUBBAB B: Fungsi sepotong dua aturan pada titik pergantian
SUBBAB C: Nilai mutlak sebagai sumber sudut dan loncatan kemiringan
SUBBAB D: Fungsi tangga dan keluarga loncatan yang berulang
SUBBAB E: Kasus batas: fungsi signum di titik nol

BAB 11
JUDUL: Hukum aljabar limit dan limit komposisi
FOKUS: Penghitungan limit melalui operasi jumlah, selisih, hasil kali, dan hasil bagi atas limit yang sudah ada, beserta syarat keberlakuan tiap hukum dan batasnya pada fungsi komposisi.
CAPAIAN: Pembaca dapat memecah bentuk rumit menjadi bagian-bagian yang limitnya diketahui, membatalkan penerapan hukum ketika salah satu bagiannya tidak memiliki limit, dan menguji syarat fungsi luar sebelum substitusi pada komposisi.
BATAS: Bukti tiap hukum tidak diulang di sini dan alat buktinya didefinisikan pada Bab 4 buku ini, sedangkan syarat kekontinuan fungsi luar yang menentukan sah atau tidaknya substitusi didefinisikan pada Bab 13 buku ini.
SUBBAB A: Hukum jumlah dan hasil kali beserta syarat keberadaannya
SUBBAB B: Hukum hasil bagi dan larangan membagi pada limit nol
SUBBAB C: Limit fungsi komposisi dan syarat pada fungsi luar
SUBBAB D: Pemecahan bentuk rumit sebelum substitusi langsung
SUBBAB E: Kasus batas: komposisi dengan fungsi lantai yang menolak substitusi

BAB 12
JUDUL: Perilaku tak hingga dua arah
FOKUS: Dua keadaan tanpa batas dalam satu bahasa, yaitu nilai fungsi yang membesar tanpa batas ketika x mendekati sebuah titik, dan nilai fungsi yang mendekati sebuah bilangan ketika x membesar tanpa batas.
CAPAIAN: Pembaca dapat menyatakan limit tak hingga dengan notasi yang benar beserta tanda pada tiap sisi titik, menghitung limit di tak hingga melalui pembagian suku dominan, dan menolak klaim konvergen pada fungsi yang berosilasi tanpa redaman.
BATAS: Penamaan asimtot sebagai objek penggambaran kurva bukan milik buku ini dan dituntaskan di Buku 06 Bab 6 sampai Bab 8; osilasi tanpa redaman yang di Bab 6 buku ini hanya disebut sebagai pembanding memperoleh bentuk penolakannya yang lengkap pada bab ini.
SUBBAB A: Limit tak hingga sebagai pola penyebut yang menuju nol
SUBBAB B: Tanda pada tiap sisi dan keharusan memisahkan arah
SUBBAB C: Limit di tak hingga melalui pembagian suku dominan
SUBBAB D: Bentuk tak hingga selisih akar yang menuntut perkalian sekawan
SUBBAB E: Kasus batas: sinus satu per x tanpa redaman di titik nol

BAB 13
JUDUL: Kekontinuan hasil operasi dan fungsi elementer
FOKUS: Penularan sifat kontinu melalui jumlah, hasil kali, hasil bagi, dan komposisi, sehingga kekontinuan seluruh fungsi elementer dapat dinyatakan dari sejumlah kecil fungsi dasar.
CAPAIAN: Pembaca dapat menurunkan kekontinuan sebuah fungsi baru dari fungsi-fungsi penyusunnya, menentukan selang tempat hasil bagi itu sah, dan menyatakan domain kekontinuan sebuah fungsi elementer majemuk.
BATAS: Dasar satu titik dan penggolongan kecacatannya sudah tuntas di Bab 8, Bab 9, dan Bab 10 buku ini, sedangkan kekontinuan seragam yang menguatkan klaim pada seluruh selang didefinisikan pada Bab 16 buku ini.
SUBBAB A: Kekontinuan jumlah dan hasil kali dari fungsi-fungsi kontinu
SUBBAB B: Kekontinuan hasil bagi dan syarat penyebut tidak lenyap
SUBBAB C: Kekontinuan komposisi dan batasnya pada fungsi luar
SUBBAB D: Domain kekontinuan keluarga fungsi elementer
SUBBAB E: Kasus batas: fungsi rasional di titik penyebutnya lenyap

BAB 14
JUDUL: Kriteria keberadaan limit melalui kemonotonan
FOKUS: Keteraturan nilai sebagai pengganti perhitungan angka, karena pada fungsi monoton yang terbatas limit satu sisi ada di setiap titik meskipun nilainya tidak dapat dituliskan.
CAPAIAN: Pembaca dapat memutuskan kemonotonan sebuah fungsi pada selang, memakai keterbatasan sebagai jaminan keberadaan limit satu sisi, dan mengenali fungsi monoton yang limitnya tetap tidak berhingga.
BATAS: Teori kekonvergenan barisan dan seluruh uji deret dituntaskan di Buku 26 dan Buku 27; yang digarap di sini hanyalah kemonotonan sebagai kriteria keberadaan limit satu sisi bagi fungsi pada sebuah selang.
SUBBAB A: Fungsi naik dan turun pada selang sebagai keteraturan nilai
SUBBAB B: Jaminan keberadaan limit satu sisi pada fungsi monoton terbatas
SUBBAB C: Batas atas dan batas bawah sebagai syarat yang tidak boleh dilewatkan
SUBBAB D: Kegagalan kriteria ketika kemonotonan atau keterbatasan hilang
SUBBAB E: Kasus batas: fungsi lantai dengan loncatan sebanyak bilangan bulat

BAB 15
JUDUL: Bentuk berulang, bersarang, dan rekursif
FOKUS: Nilai limit yang didekati melalui pengulangan sebuah aturan, yaitu akar bersarang, pecahan bersusun, dan relasi berulang ordo pertama yang calon nilainya diuji melalui titik tetap.
CAPAIAN: Pembaca dapat menyusun relasi berulang dari sebuah bentuk bersarang, memperkirakan nilainya melalui persamaan titik tetap, dan menjaga perkiraan itu dengan selang yang mengecil serta kemonotonan yang diperiksa lebih dulu.
BATAS: Bukti umum kekonvergenan relasi berulang menjadi milik Buku 26, dan kriteria kemonotonan yang dipakai di sini disediakan oleh Bab 14 buku ini; yang digarap di sini adalah cara menemukan nilainya dan memastikan batas mana yang berlaku.
SUBBAB A: Mengenal bentuk yang mendefinisikan dirinya sendiri
SUBBAB B: Titik tetap sebagai calon nilai dan cara mengujinya
SUBBAB C: Penjagaan nilai melalui selang yang mengecil
SUBBAB D: Siklus dan pelarian nilai sebagai dua bentuk kegagalan
SUBBAB E: Kasus batas: akar bersarang yang nilainya bilangan bulat

BAB 16
JUDUL: Teorema nilai ekstrem dan kekontinuan seragam
FOKUS: Dua sifat yang menuntut selang tertutup, yaitu tercapainya nilai terbesar dan terkecil, serta kekontinuan seragam yang menyediakan satu delta untuk seluruh titik sekaligus.
CAPAIAN: Pembaca dapat memutuskan kapan teorema nilai ekstrem berlaku, menjelaskan kegagalannya pada selang buka atau pada fungsi terputus, dan membedakan kekontinuan titik demi titik dari kekontinuan seragam.
BATAS: Kedua teorema tidak dibuktikan dari sifat kelengkapan di sini dan pembuktiannya tuntas di: Buku 35 Bab 1 sampai Bab 3; pengertian kekontinuan yang dipakai keduanya sudah didefinisikan pada Bab 9 dan Bab 13 buku ini.
SUBBAB A: Beda batas atas dan nilai yang benar-benar dicapai
SUBBAB B: Bunyi teorema nilai ekstrem dan syarat selang tertutup
SUBBAB C: Kekontinuan seragam dan satu delta untuk seluruh titik
SUBBAB D: Kegagalan pada selang buka dan pada fungsi yang terputus
SUBBAB E: Kasus batas: fungsi satu per x pada selang buka

BAB 17
JUDUL: Sintesis: memilih alat dan menilai klaim limit
FOKUS: Penyatuan seluruh alat buku ini dalam satu alur kerja, yaitu mengenali bentuk soal, memilih teknik, memutuskan ada atau tidaknya limit, dan menulis kesimpulan beserta syarat keberlakuannya.
CAPAIAN: Pembaca dapat menangani seorang diri sebuah klaim limit yang belum pernah dilihat, mulai dari dugaan numerik sampai bukti epsilon-delta atau penolakannya, tanpa perlu bertanya teknik mana yang seharusnya dipakai.
BATAS: Bab ini tidak menambah konsep baru dan tidak mengulang pembuktian yang sudah ada; bahan latihannya disusun dari Bab 1 sampai Bab 16 buku ini, dan rujukan keluar yang dipakai hanyalah tautan ke Buku 02 Bab 17 untuk pembacaan grafik osilasi.
SUBBAB A: Peta keputusan memilih alat dari bentuk yang tampak pada soal
SUBBAB B: Menulis klaim limit yang sah beserta syaratnya
SUBBAB C: Satu fungsi ditelaah menyeluruh dari sekan sampai kekontinuan seragam
SUBBAB D: Sembilan klaim keliru dan titik kegagalan masing-masing
SUBBAB E: Kasus batas: fungsi Dirichlet berskala x sebagai ujian akhir buku ini

=== AKHIR INDEKS ===

## 3. Tabel status per butir

| Butir | Status | Dasar |
| --- | --- | --- |
| `JUDUL BUKU: Limit dan Kekontinuan` | [T] | Baris `<summary><strong>Buku 03: ...` pada `Calculus.md` @`origin/ex3`; bukan karangan Auditor |
| 10 baris `META` | [B] | Isi META Buku 03 tidak pernah tersimpan di repo; disusun kembali mengikuti pola 10 label Buku 01 yang terbukti dari `calc_b1.json`, dengan `Cakupan` memuat 17 kelompok konsep wajib yang satu-lawan dengan 17 bab (Pasal 6 angka 3) |
| Judul Bab 3 | [T] | Satu-satunya judul bab yang tertulis verbatim di repo (docstring `b03_brief_03.py`) |
| Judul Bab 1, 2, 4-17 | [B] | Glos Eksekutor pada `indeks_b03.py` `JUDUL_BAB_GLOS` **diratifikasi** menjadi judul resmi; enam judul diperluas agar menyebut syarat yang benar-benar ditegakkan fieldnya (Bab 2, 5, 7, 10, 15, 17), sisanya dipakai apa adanya |
| 18 baris indeks Bab 1-6 (fokus, capaian, batas) | [F] | Disusun dari 300 field byte-exact; bila suatu ketika indeks lama ditemukan dan berbeda, **field yang menang** dan baris indeks yang disunting, kecuali untuk empat field yang sudah diperintahkan berubah pada Bagian 5 |
| 51 judul subbab Bab 1-6 | [F] | Diturunkan dari `Tujuan` dan `Cakupan` tiap subbab; `Auditor` menjamin judul tidak menambah atau mengurangi materi |
| 17 baris indeks Bab 7-17 + 55 judul subbab | [B] | Penetapan pertama; tidak ada isi field yang bertentangan karena fieldnya belum ada |
| Penetapan topik Subbab E Bab 7-17 | [B] | Memenuhi Q8 f: judul diawali `Kasus batas:` dan menyebut objek bernama yang unik antarbab |
| Slot osilasi | [T] | Bab 6 Subbab E = osilasi teredam (sudah tertulis pada field 6E); Bab 12 Subbab E = osilasi tanpa redaman; pemisahannya dinyatakan pada `BATAS` Bab 12 yang menunjuk ke belakang, sehingga tidak memakan kuota R1 Bab 6 |

## 4. Pemeriksaan mekanik atas blok ini

Perintah (dijalankan dari folder kerja Auditor):

    python3 periksa_indeks_b03.py

Yang diperiksa, semuanya memakai ambang yang sama dengan `cek_sendiri.py` dan `validate.py`
pada commit Eksekutor `58e3a8e`: satu baris per butir, panjang `fokus`/`capaian`/`batas`
minimal 60 karakter, tidak memuat `$`, `\frac`, `\sqrt`, elipsis, atau pranala Markdown;
fokus tidak identik dengan capaian dan batas tidak identik dengan keduanya; judul bab unik
dalam buku dan judul subbab unik dalam bab; seluruh judul Subbab E diawali `Kasus batas:`
dengan topik unik antarbab; keunikan kalimat lebih dari 30 karakter terhadap 300 field Buku 03
**dan** terhadap seluruh kalimat Buku 01 pada `calc_b1.json`; jumlah rujukan internal maju per
bab tidak melebihi tiga dan setiap rujukan maju diapit frasa `didefinisikan pada`; serta setiap
rujukan `Buku NN Bab M` menunjuk nomor buku 01-36 dan nomor bab di dalam rentang bab buku
tujuan menurut penetapan jumlah bab Kluster 1.

## 5. Yang wajib dikerjakan Eksekutor sebelum memakai blok ini

1. Simpan berkas ini apa adanya ke `WORKSPACE_EXECUTOR/` dengan nama
   `INDEKS_B03_PENETAPAN_ULANG_2.md`, lalu commit dan push pada ronde yang sama (Pasal 39 D.3 angka 3).
2. Bangun `calc_b3.json` dari blok `=== MULAI INDEKS ===` sampai `=== AKHIR INDEKS ===`,
   lalu **commit `calc_b3.json`** bersama spec itu (Pasal 39 D.5 angka 1). Spec tidak boleh
   lagi hanya hidup di scratch.
3. Jalankan `suntik.py`; penanda `PENDING_INDEKS_DARI_AUDITOR` sudah tidak ada pada blok ini,
   sehingga pengaman akan melepas suntikan. Setelah suntik, verifikasi enam checksum 300 field
   tetap cocok, dan tulis hasil verifikasi itu pada README status.
4. Jalankan `cek_sendiri.py calc_b3.json 3` dan `python3 -m blueprint_tools validate calc_b3.json`;
   temuan yang menyangkut baris indeks dan judul subbab adalah tanggung jawab Auditor dan
   dilaporkan balik, bukan diperbaiki sendiri oleh Eksekutor.
5. Anggaran R1 per bab dihitung dari **indeks + field** seperti yang dilakukan `cek_sendiri.py`;
   kuota rujukan maju yang masih tersedia untuk field dicetak oleh `periksa_indeks_b03.py`
   dan direkap pada `ANGGARAN_R1_B03.md`.

## 6. Keterbatasan yang wajib ikut terbaca bersama blok ini

1. Blok ini adalah **penetapan ulang**, bukan salinan. Auditor tidak lagi memegang teks indeks
   yang lama: konteks percakapan sesi ini telah diringkas platform, dan `calc_b3.json` tidak pernah
   masuk repo. Tidak ada gunanya mencari "perbedaan dengan yang asli"; yang berlaku adalah teks
   Bagian 2 ini, dan Lensa 6 (kesetiaan pada indeks) dinilai terhadap teks ini sejak ronde
   penerimaan blok ini.
2. Rujukan `Buku 02 Bab 17` pada BATAS Bab 17 dan pada field 6E bergantung pada indeks Buku 02
   yang masih ditahan menunggu tanda tangan Operator atas Q2. Bila Operator memindahkan slot
   osilasi, revisi dilakukan pada buku yang MERUJUK (Buku 03), bukan pada buku yang dirujuk, dan
   tanpa menghapus rujukan.
3. Rujukan `Buku 15 pada limit fungsi dua peubah` dan `Buku 29 pada galat numerik` sengaja ditulis
   tanpa nomor bab karena indeks kedua buku itu belum diterbitkan; nomornya ditambahkan lewat
   daftar tunggu, bukan dengan dikarang. Rujukan tanpa nomor bab tidak menghasilkan ERROR pada
   `validate.py`, tetapi wajib tercatat agar kelak tuntas.
4. Perbaikan atas field yang sudah terbukti (empat field Bab 5 Subbab E, kata kerja simpulan pada
   1E, syarat pada 3C, larangan istilah pada 4C) adalah perintah Auditor pada surat jawaban ronde
   ini; pelaksanaannya menjadi tanggung jawab Eksekutor sesudah blok indeks diterima, dan
   `angka_acuan_b03.md` harus dibangun ulang sesudahnya karena berkas itu hasil ekstraksi.
