# Limit dan Kekontinuan

## DAFTAR JUDUL EBOOK

> PRATINJAU HASIL RENDER - BUKAN BERKAS TARGET.
> Dibangun oleh `bangun_pratinjau.py` dari `calc_b3.json` memakai mesin render
> `blueprint_tools` yang sama dengan perintah `run`. Memuat Buku 03 Bab 1 sampai
> Bab 7, yaitu 350 field dari 350 field terisi seluruh buku.
> Berkas target `BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Calculus/01. Fondasi dan Kalkulus Diferensial/Blueprint Buku 03.md` belum boleh
> ditulis sebelum seluruh 850 field ada; buktinya pada docstring pembangun ini.
> Jangan disunting tangan; jalankan ulang `python3 bangun_pratinjau.py 7`.

<details>
<summary><strong>Buku 03: Limit dan Kekontinuan</strong></summary>

**Fokus:** Keberadaan dan nilai limit fungsi real satu peubah: gagasan pendekatan terukur, definisi epsilon-delta dan urutan kuantornya, limit satu sisi beserta syarat keterbatasannya, teknik pembuktian dan penolakan, bentuk tak tentu 0/0, teorema apit dan sumber geometrisnya, teorema nilai antara dan nilai ekstrem, kekontinuan titik demi titik dan kekontinuan seragam, perilaku tak hingga dua arah, serta kasus batas yang menolak setiap generalisasi yang terlalu luas.

**Level:** Dasar hingga menengah

**Posisi dalam seri:** Kluster 1: Fondasi dan Kalkulus Diferensial, Buku 03 dari 36. Menjadi pintu masuk kalkulus diferensial bagi Buku 04 sampai Buku 08 dan prasyarat langsung bagi seluruh buku integral pada Kluster 2.

**Prasyarat:** Seluruh bab Buku 01, yaitu sistem bilangan real dan notasi interval, pertidaksamaan dan nilai mutlak, faktorisasi serta pecahan rasional, konsep pemetaan dan domain alami, trigonometri radian dan identitas kerja, fungsi sepotong dan tangga, serta hasil bagi beda hingga; ditambah kemampuan membaca grafik fungsi yang dibangun di Buku 02.

**Jalur inti dan pengayaan:** Bab 1 sampai Bab 17 merupakan jalur inti tanpa bab pengayaan terpisah. Subbab E setiap bab menggarap kasus batas yang ditentukan khusus untuk bab itu (lihat daftar subbab E pada Bagian 3), bukan peran generik yang seragam. Bab 17 adalah bab sintesis yang tidak menambah konsep baru dan dilarang menjadi katalog ulang.

**Tujuan buku:** Menjadikan pembaca mampu memutuskan sendiri apakah sebuah limit ada, membuktikannya dengan epsilon-delta atau menolaknya melalui dua wilayah pendekatan, dan menyatakan setiap kesimpulan beserta syarat keberlakuannya tanpa bergantung pada pembacaan tabel atau gambar.

**Cakupan:** Gagasan limit dari kemiringan sekan dan pemisahan nilai di titik dari nilai di sekitarnya, definisi epsilon-delta dengan urutan kuantor dan pencarian delta, limit satu sisi dan titik ujung domain, teknik pembuktian dan penolakan klaim, bentuk tak tentu 0/0 lewat pembatalan faktor dan rasionalisasi, teorema apit dengan rantai luas lingkaran satuan, limit trigonometri khusus dan syarat radian, teorema nilai antara dan keberadaan akar, klasifikasi kekontinuan dan diskontinuitas, hukum aljabar limit dan komposisi, limit tak hingga dan limit di tak hingga, kekontinuan hasil operasi dan fungsi elementer, kriteria kemonotonan, bentuk berulang dan bersarang, teorema nilai ekstrem dan kekontinuan seragam, serta satu bab sintesis. Daftar kelompok konsep wajib buku ini: (1) pengertian limit sebagai pendekatan terukur; (2) definisi epsilon-delta dan urutan kuantornya; (3) limit satu sisi dan syarat keterbatasan limit; (4) teknik pembuktian limit dan penolakannya; (5) bentuk tak tentu 0/0 dan pembatalan faktor sekutu; (6) teorema apit dan batas geometris; (7) limit trigonometri khusus dan syarat radian; (8) teorema nilai antara dan keberadaan akar; (9) kekontinuan satu titik dan klasifikasi diskontinuitas; (10) diskontinuitas loncat, fungsi sepotong, dan nilai mutlak; (11) hukum aljabar limit dan limit komposisi; (12) perilaku tak hingga dua arah; (13) kekontinuan hasil operasi dan fungsi elementer; (14) kriteria keberadaan limit melalui kemonotonan; (15) bentuk berulang, bersarang, dan rekursif; (16) teorema nilai ekstrem dan kekontinuan seragam; (17) sintesis dan penilaian klaim.

**Batas cakupan:** Tidak dibahas di buku ini karena tuntas di tempat lain: turunan dan seluruh aturan diferensiasi di Buku 04 dan Buku 07; penerapan turunan pada ekstrem dan optimasi di Buku 05; penentuan asimtot sebagai objek penggambaran kurva di Buku 06 Bab 6 sampai Bab 8; aproksimasi linear dan teorema nilai rata-rata di Buku 08; integral dan teorema dasar kalkulus di Buku 09 dan Buku 10; limit serta kekontinuan fungsi dua peubah di Buku 15; teori kekonvergenan barisan dan uji deret di Buku 26 dan Buku 27; deret pangkat dan deret Taylor di Buku 28; perambatan galat dan metode numerik di Buku 29; aksioma lapangan, konstruksi bilangan real, dan sifat kelengkapan di Buku 35 Bab 1 sampai Bab 3; pembuktian menyeluruh identitas trigonometri di berkas Trigonometri Buku 04 sampai Buku 07; serta pembacaan grafik dan tafsir visualnya di Buku 02. Dibahas di buku ini sampai tuntas: definisi epsilon-delta dan cara menyusun delta, syarat dua sisi, alat penolakan klaim limit, penghitungan bentuk tak tentu 0/0 beserta syarat domainnya, penggunaan teorema apit dan sumber geometrisnya, kekontinuan satu titik dan penggolongan kecacatan kurva, penularan kekontinuan melalui operasi aljabar dan komposisi, kriteria kemonotonan, bentuk berulang dan bersarang, teorema nilai antara, teorema nilai ekstrem, serta kekontinuan seragam beserta batas penerapannya.

**Hasil belajar:** Pembaca mampu menuliskan definisi epsilon-delta sebagai urutan kuantor dan membuktikan limit fungsi linear dan kuadratik; menemukan delta sebagai fungsi epsilon dengan pembatasan awal yang sah; memutuskan keberadaan limit dua sisi dari kedua limit satu sisi; menghitung bentuk tak tentu 0/0 melalui pembatalan faktor sekutu, rasionalisasi konjugat, identitas jumlah pangkat, dan bentuk baku trigonometri sambil menuliskan syarat domain; menyusun serta menguji dua fungsi penjepit pada teorema apit; memakai teorema nilai antara untuk memastikan dan memperkecil letak akar; menggolongkan diskontinuitas terhapuskan, loncat, dan tak hingga pada rumus maupun kurva; menerapkan hukum aljabar limit beserta syarat keberlakuannya; menyatakan limit tak hingga dan limit di tak hingga dengan tanda yang benar pada tiap sisi; menurunkan kekontinuan fungsi elementer dari fungsi-fungsi penyusunnya; memakai kemonotonan sebagai jaminan keberadaan limit satu sisi; menangani bentuk berulang dan bersarang melalui titik tetap dan selang yang mengecil; menerapkan teorema nilai ekstrem; membedakan kekontinuan titik demi titik dari kekontinuan seragam; serta menolak klaim limit dengan argumen yang dapat dipertanggungjawabkan.

**Pola evaluasi:** Soal pembuktian epsilon-delta pada fungsi linear dan kuadratik dengan penilaian atas ketepatan pembatasan delta; penentuan keberadaan limit satu sisi dan dua sisi pada fungsi sepotong; perhitungan bentuk tak tentu dengan kewajiban menuliskan syarat domain hasil pembatalan; penolakan klaim limit melalui dua wilayah pendekatan; penyusunan dan pengujian penjepit pada teorema apit; pemisahan letak akar melalui tabel tanda pada ujung subselang; penggolongan jenis diskontinuitas pada kurva dan pada rumus; penerapan hukum aljabar limit pada bentuk yang belum dapat dibagi langsung; penulisan limit tak hingga beserta tanda pada tiap sisi; uji keberlakuan teorema nilai ekstrem dan kekontinuan seragam pada selang yang disediakan; serta satu tugas sintesis berupa audit atas sembilan klaim limit yang keliru.

<details>
<summary><strong>Bab 1: Pengertian limit sebagai pendekatan terukur</strong></summary>

**Fokus bab:** Kemiringan sekan, tabel nilai dari dua arah, dan pembacaan kecenderungan nilai fungsi di sekitar sebuah titik sebagai jalan masuk gagasan limit sebelum notasi epsilon-delta dipakai.

**Capaian bab:** Pembaca dapat menuliskan dugaan limit sebuah fungsi di satu titik beserta alasan numeriknya, memisahkan nilai fungsi di titik dari nilai yang didekati di sekitarnya, dan menjelaskan mengapa limit tetap ada pada titik yang tidak termasuk domain.

**Batas bab:** Tanpa definisi epsilon-delta dan tanpa urutan kuantor; ketelitian gagasan pendekatan ini didefinisikan pada Bab 2 buku ini, sedangkan penulisan domain alami sebuah bentuk aljabar menjadi milik Buku 01 Bab 11.

<details>
<summary><strong>A. Kemiringan sekan sebagai sumber angka gagasan limit</strong></summary>

**Brief:**
- **Tujuan:** Menumbuhkan gagasan limit dari kebutuhan mengukur kemiringan garis singgung kurva y = x² di titik (2; 4) ketika garis sekan diputar mendekati titik singgung itu
- **Cakupan:** Kemiringan sekan antara dua titik pada kurva, penyederhanaan hasil bagi selisihnya, dan pembacaan kecenderungan nilai saat titik kedua bergeser menuju titik pertama
- **Kedalaman:** Subbab ini berhenti pada kecenderungan numerik dari tabel kemiringan sekan, sedangkan uji keabsahannya memakai definisi formal yang didefinisikan pada Bab 2 buku ini
- **Istilah dan definisi:** Garis sekan adalah garis yang memotong kurva di dua titik berbeda, dan kemiringan garis singgung di satu titik adalah nilai yang didekati kemiringan sekan ketika titik kedua bergerak menuju titik pertama tanpa pernah berimpit
- **Notasi:** m(x) menyatakan kemiringan sekan dari (2; 4) ke (x; x²), h menyatakan selisih x − 2, dan tanda x → 2 dibaca x mendekati 2 serta bukan x sama dengan 2
- **Persamaan atau metode:** m(x) = (x² − 4)/(x − 2) = ((x − 2)(x + 2))/(x − 2) = x + 2 selama x ≠ 2, lalu substitusikan x = 1,9 yang memberi m = 3,9, kemudian x = 1,99 yang memberi m = 3,99, selanjutnya x = 1,999 yang memberi m = 3,999 sehingga m mendekati 4 = 2 + 2
- **Asumsi dan batas:** Kurva yang dipakai adalah y = x² dengan domain seluruh bilangan real, sedangkan kemiringan garis singgung sebagai objek turunan tidak dibahas di sini karena tuntas di: Buku 01 Bab 23 pada penyederhanaan hasil bagi beda hingga
- **Contoh penerapan:** Contoh pertama memakai sekan dari (2; 4) ke (1,9; 3,61) yang memberi kemiringan 3,9 dan berlaku untuk setiap x ≠ 2, sedangkan contoh kedua memakai sekan ke (2,01; 4,0401) yang memberi kemiringan 4,01 lalu ke (2,1; 4,41) yang memberi 4,1
- **Kesalahan umum:** menyederhanakan (x² − 4)/(x − 2) menjadi x + 2 lalu menyebut kedua fungsi identik padahal domainnya berbeda; membagi dengan x − 2 tanpa menuliskan syarat x ≠ 2; membaca kemiringan sekan tepat di x = 2 sebagai nilai yang terdefinisi
- **Keterkaitan:** Subbab B di bab ini memisahkan nilai di titik dari nilai di sekitar titik, sedangkan penyusunan hasil bagi beda hingga untuk fungsi umum dikerjakan di Buku 01 Bab 23

</details>

<details>
<summary><strong>B. Nilai fungsi di titik dan nilai yang didekati di sekitar titik</strong></summary>

**Brief:**
- **Tujuan:** Membedakan tiga keadaan yang sering tercampur, yaitu nilai f(a), nilai yang didekati f(x) ketika x menuju a, dan ada tidaknya hubungan wajib antara keduanya
- **Cakupan:** Evaluasi tepat di titik, evaluasi di titik sekitar dari dua arah, dan kesimpulan bahwa keberadaan limit tidak menuntut fungsi terdefinisi di titik tersebut
- **Kedalaman:** Pembahasan memakai dua fungsi pembanding yang seluruh angkanya dihitung langsung dari tabel, sedangkan penamaan resmi keadaan ketika nilai di titik berbeda dari nilai sekitar tidak diberikan di subbab ini
- **Istilah dan definisi:** Nilai di titik adalah f(a), yaitu keluaran fungsi ketika masukannya tepat a, sedangkan nilai di sekitar titik adalah kumpulan keluaran f(x) untuk x yang dekat ke a tetapi x ≠ a
- **Notasi:** f(a) dipakai untuk nilai di titik, f(x) dengan x → a untuk nilai sekitar, dan g(x) = (x² − 4)/(x − 2) sebagai contoh fungsi yang tidak memiliki g(2)
- **Persamaan atau metode:** f(x) = 2x + 3 memberi f(1) = 5 dan f(1,04) = 5,08 dengan selisih 0,08, sedangkan g(x) = (x² − 4)/(x − 2) tidak memuat g(2) tetapi g(1,99) = 3,99 dan g(2,01) = 4,01, lalu bandingkan keduanya dan simpulkan nilai sekitar g mendekati 4 = 2 + 2
- **Asumsi dan batas:** Kedua fungsi pembanding dipakai pada domain alaminya masing-masing, sedangkan cara menentukan domain alami dari penyebut dan akar tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada pemetaan dan domain alami
- **Contoh penerapan:** Contoh pertama memakai f(x) = 2x + 3 yang berlaku untuk setiap x real dengan f(0,96) = 4,92 dan f(1,04) = 5,08, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,9) = 3,9 dan g(2,1) = 4,1
- **Kesalahan umum:** menyamakan limit dengan nilai fungsi tanpa memeriksa lebih dulu apakah f(a) benar-benar ada; menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi; memakai nilai dari satu sisi saja lalu menyebutnya nilai sekitar titik
- **Keterkaitan:** Subbab A di bab ini menyiapkan objek sekan sebagai sumber angkanya, sedangkan perbedaan notasi f(a) dari peubah bebas x dijelaskan di Buku 01 Bab 11

</details>

<details>
<summary><strong>C. Dugaan limit dari tabel dua arah dan dari bacaan kurva</strong></summary>

**Brief:**
- **Tujuan:** Melatih pembacaan kecenderungan nilai fungsi dari tabel angka dua arah dan dari bentuk kurva, lalu menuliskan dugaan limit beserta alasan numerik yang mendukungnya
- **Cakupan:** Penyusunan tabel nilai dari kiri dan kanan, pemilihan titik uji yang makin rapat, pembacaan kurva di sekitar titik, dan pengenalan dugaan keliru akibat tabel yang terlalu jarang
- **Kedalaman:** Dugaan dari tabel diperlakukan sebagai dugaan dan bukan kesimpulan akhir, sehingga setiap angka yang muncul diminta untuk ditandai agar dapat diuji ulang pada bagian lain buku ini
- **Istilah dan definisi:** Tabel dua arah adalah daftar nilai f(x) untuk x yang jaraknya mengecil ke a dari kiri dan dari kanan, sedangkan dugaan limit adalah nilai yang tampak dituju oleh kedua lajur tabel itu
- **Notasi:** Lajur kiri ditulis x → a⁻ dengan x < a, lajur kanan ditulis x → a⁺ dengan x > a, dan nilai dugaan ditulis L ≈ angka yang terbaca pada tabel
- **Persamaan atau metode:** pertama susun lajur kiri, lalu susun lajur kanan, kemudian bandingkan kedua ujungnya; untuk sin x / x berlaku x = 0,1 memberi 0,99833417 dan x = 0,01 memberi 0,99998333 serta x = 0,001 memberi 0,99999983 sehingga dugaannya L = 1
- **Asumsi dan batas:** Seluruh sudut dihitung dalam radian dan bukan derajat, sedangkan pengujian dugaan sketsa kurva memakai nilai uji tidak dibahas di sini karena tuntas di: Buku 01 Bab 20 pada perilaku grafik
- **Contoh penerapan:** Contoh pertama memakai sin x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,1 memberi 0,99833417 dan x = 0,0001 memberi 1,00000000, sedangkan contoh kedua memakai 1/x yang berlaku untuk x > 0 dengan x = 10 memberi 0,1 dan x = 1000 memberi 0,001
- **Kesalahan umum:** memilih titik uji yang terlalu jarang sehingga tabel menyembunyikan lonjakan nilai fungsi; membaca grafik dengan skala sumbu yang tidak sama lalu menyimpulkan limit dari kesan visual semata; menuliskan dugaan sebagai kepastian tanpa tanda perkiraan
- **Keterkaitan:** Subbab B di bab ini menyediakan pemisahan nilai di titik dan nilai sekitar, sedangkan lukisan kurva dari akar dan perilaku ujungnya dibahas di Buku 01 Bab 20

</details>

<details>
<summary><strong>D. Fungsi tanpa nilai di titik dan syarat domain hasil penyederhanaan</strong></summary>

**Brief:**
- **Tujuan:** Menunjukkan bahwa ketiadaan nilai fungsi di satu titik tidak menghalangi keberadaan limit, sekaligus melatih penulisan syarat domain setiap kali sebuah bentuk disederhanakan
- **Cakupan:** Bentuk pecahan dengan faktor sekutu, pembatalan faktor yang menuntut syarat tambahan, dan penulisan ulang fungsi sederhana beserta domain barunya
- **Kedalaman:** Pembatalan faktor dilakukan secara aljabar penuh dengan syarat domain dituliskan eksplisit, sedangkan penamaan resmi titik lubang sebagai salah satu jenis keterputusan tidak diberikan di subbab ini
- **Istilah dan definisi:** Faktor sekutu adalah faktor yang sama pada pembilang dan penyebut, dan titik yang membuat faktor sekutu bernilai nol adalah titik tempat fungsi asal tidak terdefinisi walaupun bentuk sederhananya terdefinisi
- **Notasi:** g(x) = (x² − x − 6)/(x − 3) dengan syarat x ≠ 3, bentuk sederhananya ditulis g*(x) = x + 2, dan tanda ≠ dipakai agar syarat domain tetap terlihat
- **Persamaan atau metode:** faktorkan pembilang menjadi (x − 3)(x + 2), lalu batalkan faktor (x − 3) dengan syarat x ≠ 3, kemudian tulis g*(x) = x + 2, selanjutnya substitusikan x = 2,9 yang memberi 4,9 dan x = 3,1 yang memberi 5,1 sehingga nilai sekitarnya menuju 5 = 3 + 2
- **Asumsi dan batas:** Fungsi yang dipakai berbentuk pecahan polinomial dengan koefisien konstanta, sedangkan koordinat lubang dan bedanya dari penyebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional
- **Contoh penerapan:** Contoh pertama memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1, sedangkan contoh kedua memakai h(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan h(1,999) = 3,999 dan h(2,001) = 4,001
- **Kesalahan umum:** membatalkan faktor sekutu tanpa menuliskan syarat x ≠ 3 sehingga domain fungsi melebar; menyatakan g(3) = 5 padahal g tidak terdefinisi di titik itu; menyamakan fungsi asal dengan bentuk sederhananya sebagai dua objek yang identik
- **Keterkaitan:** Subbab C di bab ini melatih pembacaan tabel nilainya, sedangkan penentuan domain keabsahan sebuah pecahan aljabar dijelaskan di Buku 01 Bab 7

</details>

<details>
<summary><strong>E. Kasus batas: dua fungsi berbeda rumus dengan limit yang sama</strong></summary>

**Brief:**
- **Tujuan:** Menguji pemahaman bahwa limit hanya merekam perilaku sekitar titik dengan membandingkan dua fungsi yang berbeda rumus dan berbeda nilai di titik tetapi berbagi limit yang sama
- **Cakupan:** Dua fungsi pembanding di sekitar x = 2, perhitungan nilai keduanya tepat di titik itu, dan tabel nilai sekitar yang memperlihatkan kesamaan nilai limit dua fungsi
- **Kedalaman:** Perbandingan dilakukan pada tingkat nilai dan tabel dan bukan pada tingkat pembuktian, sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi limit yang sama
- **Istilah dan definisi:** Limit bersama adalah nilai L yang dituju oleh dua fungsi berbeda ketika x mendekati titik yang sama, dan kesamaan limit tidak menyiratkan kesamaan fungsi maupun kesamaan nilai di titik
- **Notasi:** f(x) = x + 2 dengan domain seluruh bilangan real, g(x) = (x² − 4)/(x − 2) dengan domain x ≠ 2, dan keduanya dibandingkan di sekitar a = 2
- **Persamaan atau metode:** pertama hitung f(2) = 4, lalu perhatikan bahwa g(2) tidak ada, kemudian bandingkan nilai sekitarnya yaitu g(1,9) = 3,9 sama dengan f(1,9) = 3,9 dan g(2,1) = 4,1 sama dengan f(2,1) = 4,1, selanjutnya perkirakan kedua fungsi menuju 4 = f(2)
- **Asumsi dan batas:** Kedua fungsi dibandingkan hanya di sekitar x = 2, sedangkan fungsi sepotong yang nilainya diatur berbeda pada tiap wilayah tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal
- **Contoh penerapan:** Contoh pertama memakai f(x) = x + 2 yang berlaku untuk semua x real dengan f(2) = 4 dan f(1,99) = 3,99, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,99) = 3,99 lalu g(2,01) = 4,01
- **Kesalahan umum:** menyimpulkan dua fungsi identik hanya karena limit keduanya sama di satu titik; memasukkan g(2) ke dalam tabel padahal nilai itu tidak terdefinisi; memakai kesamaan limit sebagai bukti kesamaan nilai di titik
- **Keterkaitan:** Subbab D di bab ini menyiapkan kasus fungsi tanpa nilai di titik, sedangkan evaluasi tepat di titik percabangan sebuah fungsi sepotong dibahas di Buku 01 Bab 18

</details>

</details>

<details>
<summary><strong>Bab 2: Definisi epsilon-delta dan urutan kuantornya</strong></summary>

**Fokus bab:** Pembacaan kalimat limit formal sebagai urutan pilihan, yaitu epsilon diajukan lebih dulu, delta menjadi jawabannya, dan delta tidak boleh bergantung pada peubah masukan.

**Capaian bab:** Pembaca dapat menerjemahkan pertidaksamaan bernilai mutlak menjadi selang buka dan pita nilai, menemukan rumus delta untuk fungsi linear dan kuadratik, serta menulis bukti yang berlaku untuk setiap epsilon sekaligus.

**Batas bab:** Konstruksi bilangan real dan sifat kelengkapannya tidak diulang di sini karena tuntas di: Buku 35 Bab 1, sedangkan penolakan limit melalui dua wilayah pendekatan didefinisikan pada Bab 4 buku ini.

<details>
<summary><strong>A. Urutan kuantor dan larangan delta bergantung pada x</strong></summary>

**Brief:**
- **Tujuan:** Membongkar kalimat definisi limit menjadi urutan kuantornya agar pembaca tahu mana yang dipilih lebih dulu dan mana yang tidak boleh bergantung pada pilihan tersebut
- **Cakupan:** Urutan untuk-setiap dan terdapat, peran epsilon sebagai penantang, peran delta sebagai jawaban, dan larangan delta bergantung pada x
- **Kedalaman:** Kalimat kuantor dibaca kata per kata lalu diterjemahkan ke bahasa jarak, sedangkan keabsahan logis yang bersandar pada sifat kelengkapan bilangan real tidak diturunkan di subbab ini
- **Istilah dan definisi:** Epsilon adalah bilangan positif sebarang yang menantang ketelitian, delta adalah bilangan positif jawaban yang menjamin tantangan itu terpenuhi, dan ketaktergantungan berarti satu delta bekerja untuk semua x di lingkungannya
- **Notasi:** ε > 0 dan δ > 0, kalimatnya dibaca untuk setiap ε > 0 terdapat δ > 0 sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε
- **Persamaan atau metode:** pertama tulis tantangan ε > 0, lalu nyatakan jawaban δ > 0 sebagai fungsi epsilon, kemudian uji implikasi 0 < |x − a| < δ maka |f(x) − L| < ε untuk f(x) = 2x + 3, selanjutnya periksa bahwa δ = ε/2 tidak memuat x, dan simpulkan urutan kuantornya sah
- **Asumsi dan batas:** Fungsi yang diuji bernilai real dengan domain memuat lingkungan a kecuali mungkin a sendiri, sedangkan aksioma kelengkapan dan konstruksi bilangan real tidak dibahas di sini karena tuntas di: Buku 35 Bab 1
- **Contoh penerapan:** Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan L = 5 yang berlaku untuk semua x real sehingga tantangan ε = 0,1 dijawab δ = 0,05; contoh kedua memakai g(x) = x² di a = 2 dengan L = 4 yang berlaku untuk x pada selang [1; 3] sehingga ε = 0,1 dijawab δ = 0,02
- **Kesalahan umum:** memilih δ yang masih memuat x sehingga tidak lagi menjadi satu bilangan tetap; menukar urutan kuantor dengan menetapkan δ lebih dulu sebelum ε datang; menuliskan |x − a| < δ tanpa syarat 0 < |x − a| sehingga titik a sendiri ikut teruji
- **Keterkaitan:** Bab 1 buku ini menyiapkan intuisi pendekatannya, sedangkan tafsir |x − a| sebagai jarak dua titik pada garis bilangan dijelaskan di Buku 01 Bab 2

</details>

<details>
<summary><strong>B. Lingkungan dan pita nilai sebagai terjemahan geometris nilai mutlak</strong></summary>

**Brief:**
- **Tujuan:** Mengubah pertidaksamaan bersimbol nilai mutlak menjadi lingkungan berbentuk selang buka di sekitar titik, agar batas delta dapat dibaca langsung sebagai lebar selang
- **Cakupan:** Bentuk |x − a| < δ sebagai selang buka pada sumbu masukan, bentuk |f(x) − L| < ε sebagai pita pada sumbu nilai, dan penerjemahan dua arah antara simbol dan selang
- **Kedalaman:** Setiap pertidaksamaan ditulis ulang sebagai selang dengan ujung yang eksplisit, sedangkan penyelesaian pertidaksamaan nilai mutlak bentuk umum tidak diulang karena sudah menjadi bekal prasyarat
- **Istilah dan definisi:** Lingkungan delta dari a adalah selang buka (a − δ; a + δ) tanpa titik a itu sendiri, dan pita epsilon dari L adalah selang buka (L − ε; L + ε) pada sumbu nilai fungsi
- **Notasi:** 0 < |x − a| < δ setara dengan a − δ < x < a + δ dan x ≠ a, sedangkan |f(x) − L| < ε setara dengan L − ε < f(x) < L + ε
- **Persamaan atau metode:** pertama uraikan |x − a| < δ menjadi −δ < x − a < δ, lalu tambahkan a pada ketiga ruas sehingga a − δ < x < a + δ, kemudian sisihkan x = a karena syarat 0 < |x − a|, selanjutnya uji ujung selang dengan δ = 0,05 di a = 1 yang memberi (0,95; 1,05)
- **Asumsi dan batas:** Selang ditulis dengan pemisah titik koma agar tidak bentrok dengan koma desimal, sedangkan bentuk |ax + b| > c beserta penyelesaiannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak
- **Contoh penerapan:** Contoh pertama memakai δ = 0,05 di sekitar a = 1 yang memberi selang (0,95; 1,05) dan berlaku untuk x ≠ 1, sedangkan contoh kedua memakai ε = 0,1 di sekitar L = 5 yang memberi pita (4,9; 5,1) dan berlaku untuk nilai f(x) = 2x + 3 pada selang itu
- **Kesalahan umum:** menuliskan lingkungan delta sebagai selang tutup sehingga titik a ikut terhitung di dalamnya; lupa mengeluarkan x = a padahal definisi memakai syarat 0 < |x − a|; menggambar pita epsilon pada sumbu masukan dan bukan pada sumbu nilai fungsi
- **Keterkaitan:** Subbab A di bab ini menetapkan urutan kuantornya, sedangkan konversi sebuah pertidaksamaan ke notasi interval dikerjakan di Buku 01 Bab 1

</details>

<details>
<summary><strong>C. Delta sebagai fungsi epsilon pada dua keluarga fungsi</strong></summary>

**Brief:**
- **Tujuan:** Melatih pencarian delta sebagai fungsi dari epsilon untuk dua keluarga fungsi, yaitu fungsi linear yang langsung terpecahkan dan fungsi kuadratik yang menuntut pembatasan awal
- **Cakupan:** Fungsi linear dengan delta berbanding lurus pada epsilon, fungsi kuadratik dengan delta berupa minimum dari dua syarat, dan alasan mengapa pembatasan awal diperlukan
- **Kedalaman:** Delta dinyatakan secara eksplisit lalu diuji numerik pada satu nilai epsilon, sedangkan pencarian delta untuk fungsi tak rasional dan fungsi trigonometri tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Delta eksplisit adalah rumus δ yang hanya memuat ε beserta konstanta, dan pembatasan awal adalah syarat tambahan seperti δ ≤ 1 yang membuat taksiran koefisien menjadi tetap
- **Notasi:** f(x) = 2x + 3 dengan a = 1 dan L = 5, g(x) = x² dengan a = 2 dan L = 4, serta δ = min(1; ε/5) yang memakai fungsi minimum dua argumen
- **Persamaan atau metode:** untuk f(x) = 2x + 3 tulis |f(x) − 5| = |2x − 2| = 2|x − 1|, lalu pilih δ = ε/2 sehingga 2|x − 1| < 2δ = ε; untuk g(x) = x² batasi δ ≤ 1 agar |x + 2| ≤ 5, kemudian |x² − 4| = |x + 2||x − 2| ≤ 5|x − 2|, selanjutnya pilih δ = min(1; ε/5)
- **Asumsi dan batas:** Fungsi yang diuji memiliki koefisien konstanta pada lingkungan titik, sedangkan pencarian delta untuk fungsi berbentuk akar tidak dibahas di sini karena tuntas di: bab teknik pembuktian limit yang didefinisikan pada Bab 4 buku ini
- **Contoh penerapan:** Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan ε = 0,1 yang memberi δ = 0,05 serta berlaku untuk semua x real sehingga x = 1,04 menghasilkan f = 5,08 dengan selisih 0,08; contoh kedua memakai g(x) = x² di a = 2 dengan ε = 0,1 yang memberi δ = 0,02 serta berlaku untuk x pada selang [1; 3] sehingga x = 2,019 menghasilkan 4,076361
- **Kesalahan umum:** memilih δ = ε/5 untuk fungsi kuadratik tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 tidak sah; menghitung δ tanpa pernah menguji ulang implikasinya pada nilai konkret; menulis δ sebagai fungsi dari x padahal justru hal itu dilarang
- **Keterkaitan:** Subbab B di bab ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan penyederhanaan |2x − 2| menjadi 2|x − 1| memakai sifat nilai mutlak dari Buku 01 Bab 2

</details>

<details>
<summary><strong>D. Menyusun bukti yang berlaku untuk setiap epsilon</strong></summary>

**Brief:**
- **Tujuan:** Menyusun alur pembuktian yang berlaku untuk setiap epsilon sekaligus dan bukan memeriksa beberapa epsilon tertentu saja, sehingga klaim limit memiliki dasar yang umum
- **Cakupan:** Strategi kerja mundur dari kesimpulan ke syarat, pemilihan delta dalam bentuk rumus, dan penulisan pembuktian sebagai paragraf deduktif yang runtut
- **Kedalaman:** Pembuktian ditulis lengkap untuk dua fungsi elementer, sedangkan pembuktian yang memerlukan sifat kelengkapan atau supremum tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Kerja mundur adalah memulai dari target |f(x) − L| < ε lalu mencari syarat pada |x − a| yang menjaminnya, dan bukti umum adalah argumen yang berlaku untuk setiap ε > 0 tanpa pengecualian
- **Notasi:** Target ditulis |f(x) − L| < ε, syaratnya ditulis 0 < |x − a| < δ, dan pernyataan akhirnya ditulis δ = φ(ε) untuk menegaskan delta sebagai fungsi epsilon
- **Persamaan atau metode:** pertama tulis target |2x + 3 − 5| < ε, lalu sederhanakan menjadi 2|x − 1| < ε, kemudian bagilah kedua ruas dengan 2 sehingga |x − 1| < ε/2, selanjutnya nyatakan δ = ε/2 = 0,05 saat ε = 0,1, dan simpulkan pilihan itu menjamin target untuk setiap ε > 0 karena pertidaksamaan ketat pada |x − 1| yang menahan ketatnya kesimpulan
- **Asumsi dan batas:** Fungsi yang dibuktikan memiliki taksiran aljabar yang dapat dinyatakan tanpa sifat kelengkapan, sedangkan pemakaian supremum dan barisan Cauchy tidak dibahas di sini karena tuntas di: Buku 35 Bab 1 sampai Bab 3
- **Contoh penerapan:** Contoh pertama adalah bukti limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk setiap ε > 0 dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05; contoh kedua adalah bukti limit g(x) = 1/x menuju 1 di a = 1 yang berlaku untuk x pada selang (0,5; 1,5) dengan δ = min(0,5; ε/2) sehingga ε = 0,2 memberi δ = 0,1 dan x = 1,09 menghasilkan 0,917431
- **Kesalahan umum:** menguji tiga nilai epsilon lalu menyebutnya bukti padahal epsilon bersifat sebarang; menuliskan delta sebelum menuliskan target sehingga alur pembuktiannya terbalik; meninggalkan syarat 0 < |x − a| pada kalimat akhir pembuktian
- **Keterkaitan:** Subbab C di bab ini menyediakan rumus delta untuk dua keluarga fungsi, sedangkan hasil bagi beda hingga sebagai objek yang kelak dibuktikan limitnya muncul di Buku 01 Bab 23

</details>

<details>
<summary><strong>E. Kasus batas: epsilon tunggal yang membuktikan terlalu sedikit</strong></summary>

**Brief:**
- **Tujuan:** Memperlihatkan bahwa keberhasilan pada satu epsilon tidak membuktikan apa pun, memakai fungsi yang lolos pada epsilon longgar tetapi gagal pada epsilon yang ketat
- **Cakupan:** Satu kandidat delta yang tampak bekerja, pengujian ulang pada epsilon yang lebih kecil, dan perbaikan delta agar berlaku umum untuk setiap epsilon
- **Kedalaman:** Kegagalan ditunjukkan dengan angka eksplisit dan bukan dengan argumen abstrak, sedangkan penyusunan taksonomi jenis kegagalan pembuktian tidak dilakukan di subbab ini
- **Istilah dan definisi:** Delta tak sah adalah pilihan δ yang memenuhi target untuk satu ε tertentu tetapi tidak untuk ε yang lebih kecil, dan kegagalan semacam ini menandakan δ masih dirumuskan secara keliru
- **Notasi:** Kandidatnya ditulis δ₀ = 0,05, epsilon longgar ditulis ε₁ = 0,1, epsilon ketat ditulis ε₂ = 0,01, dan fungsi ujinya adalah g(x) = x² di a = 2
- **Persamaan atau metode:** pertama uji δ₀ = 0,05 pada ε₁ = 0,1 untuk g(x) = x² di a = 2, lalu periksa x = 2,049 yang memberi 4,198401 dengan selisih 0,198401 > 0,1 sehingga gagal, kemudian perbaiki dengan δ = min(1; ε/5) yang pada ε₂ = 0,01 memberi δ = 0,002, selanjutnya simpulkan hanya delta yang dirumuskan dari epsilon yang sah
- **Asumsi dan batas:** Fungsi uji adalah g(x) = x² pada lingkungan a = 2 dengan pembatasan δ ≤ 1, sedangkan kegagalan pada fungsi yang tidak kontinu di titik percabangan tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada evaluasi tepat di titik percabangan
- **Contoh penerapan:** Contoh pertama memakai δ₀ = 0,05 pada g(x) = x² di a = 2 dengan ε₁ = 0,1 yang gagal karena x = 2,049 memberi selisih 0,198401 dan berlaku untuk x pada selang [1; 3]; contoh kedua memakai δ = 0,002 pada ε₂ = 0,01 untuk memeriksa klaim bahwa delta itu memenuhi untuk setiap x dengan |x − 2| < δ, karena x = 2,00195 memberi 4,0078038025 dengan selisih 0,0078038 dan berlaku pada selang yang sama
- **Kesalahan umum:** menganggap satu contoh epsilon yang berhasil sebagai bukti untuk semua epsilon; memperbesar delta agar tampak mencakup lebih banyak x tanpa memeriksa ulang targetnya; menyalahkan fungsi yang diuji padahal yang keliru adalah pilihan deltanya
- **Keterkaitan:** Subbab D di bab ini menuntut bukti yang berlaku umum, sedangkan identitas |x² − 4| = |x + 2||x − 2| yang dipakai di sini berasal dari Buku 01 Bab 2

</details>

</details>

<details>
<summary><strong>Bab 3: Limit satu sisi dan syarat keterbatasan limit</strong></summary>

**Fokus bab:** Pemisahan pendekatan menjadi wilayah kiri dan wilayah kanan pada selang buka yang tidak memuat titik itu sendiri, beserta syarat bahwa kedua sisi harus tersedia dan bernilai sama.

**Capaian bab:** Pembaca dapat menuliskan limit kiri dan limit kanan dengan notasinya, memutuskan keberadaan limit dua sisi dari keduanya, dan menangani titik ujung domain yang hanya dapat didekati dari satu arah.

**Batas bab:** Titik ujung domain diperlakukan sebagai batas wilayah, bukan sebagai kasus khusus limit; penggolongan kecacatan kurva di sebuah titik didefinisikan pada Bab 9 buku ini, dan notasi fungsi bertingkat menjadi milik Buku 01 Bab 18.

<details>
<summary><strong>A. Lingkungan titik yang berlubang dan pembelahannya menjadi dua wilayah</strong></summary>

**Brief:**
- **Tujuan:** Menegaskan bahwa pendekatan ke satu titik berlangsung di dalam selang buka yang tidak memuat titik itu sendiri, terpisah menjadi wilayah kiri dan wilayah kanan
- **Cakupan:** Penulisan selang buka kiri dan kanan dari sebuah delta, penggabungan keduanya sebagai lingkungan titik yang berlubang, dan pembacaan domain fungsi pada tiap wilayah
- **Kedalaman:** Selang dinyatakan dengan ujung numerik eksplisit lalu digambarkan sebagai garis bilangan, sedangkan penyelesaian pertidaksamaan yang menghasilkan selang itu tidak diulang di subbab ini
- **Istilah dan definisi:** Selang buka kiri dari a adalah himpunan x dengan a − δ < x < a, selang buka kanannya adalah himpunan x dengan a < x < a + δ, dan gabungan keduanya disebut lingkungan berlubang dari a
- **Notasi:** (a − δ; a) untuk wilayah kiri, (a; a + δ) untuk wilayah kanan, dan (a − δ; a + δ) tanpa titik a untuk lingkungan berlubangnya
- **Persamaan atau metode:** pertama tetapkan a = 2 dan δ = 0,1, lalu tulis selang kiri (1,9; 2) dan selang kanan (2; 2,1), kemudian perkecil δ menjadi 0,05 sehingga selangnya menyempit menjadi (1,95; 2) dan (2; 2,05), selanjutnya uji bahwa titik a = 2 sendiri tidak pernah termuat
- **Asumsi dan batas:** Selang memakai pemisah titik koma agar koma desimal tetap terbaca, sedangkan penyelesaian bentuk |ax + b| < c tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak
- **Contoh penerapan:** Contoh pertama memakai a = 2 dengan δ = 0,1 yang berlaku untuk setiap x pada (1,9; 2) dan (2; 2,1), sedangkan contoh kedua memakai a = 2 dengan δ = 0,05 yang berlaku untuk x pada (1,95; 2) dan (2; 2,05) sehingga lebar totalnya menyusut dari 0,2 menjadi 0,1
- **Kesalahan umum:** menuliskan selang pendekatan sebagai selang tutup sehingga titik a ikut menjadi anggota wilayah; memakai δ yang sama untuk kedua sisi padahal domain fungsi hanya tersedia di satu sisi; menggambar lingkungan berlubang tanpa menandai titik yang dikeluarkan
- **Keterkaitan:** Bab 2 buku ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan analisis tanda untuk menentukan wilayah positif dan negatif dikerjakan di Buku 01 Bab 3

</details>

<details>
<summary><strong>B. Definisi limit kiri dan limit kanan beserta notasinya</strong></summary>

**Brief:**
- **Tujuan:** Memberikan definisi limit kiri dan limit kanan sebagai pembatasan definisi epsilon-delta pada satu wilayah saja, beserta notasi superskrip yang membedakannya
- **Cakupan:** Bentuk x → a⁻ dan x → a⁺, syarat delta yang hanya berlaku pada satu sisi, serta contoh fungsi yang kedua sisinya ada tetapi berbeda nilainya
- **Kedalaman:** Definisi dituliskan lengkap dengan kuantornya lalu dipakai pada fungsi lantai, sedangkan pembuktian sifat aljabar limit satu sisi tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Limit kiri adalah nilai L yang didekati f(x) ketika x menuju a dari arah x < a, dan limit kanan adalah nilai yang didekati ketika x menuju a dari arah x > a
- **Notasi:** lim x → a⁻ f(x) = L⁻ untuk limit kiri dan lim x → a⁺ f(x) = L⁺ untuk limit kanan, dengan fungsi lantai ditulis ⌊x⌋
- **Persamaan atau metode:** untuk ⌊x⌋ di a = 1 tulis pendekatan kiri x = 0,99 yang memberi ⌊0,99⌋ = 0, lalu pendekatan kanan x = 1,01 yang memberi ⌊1,01⌋ = 1, kemudian nyatakan L⁻ = 0 dan L⁺ = 1, selanjutnya simpulkan kedua limit satu sisinya ada walaupun nilainya berbeda
- **Asumsi dan batas:** Fungsi yang diuji terdefinisi pada kedua sisi titik kecuali dinyatakan lain, sedangkan lukisan grafiknya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada fungsi lantai dan fungsi atap beserta grafiknya
- **Contoh penerapan:** Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan ⌊0,99⌋ = 0 lalu ⌊1,01⌋ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi 100 dan x = −0,01 memberi −100
- **Kesalahan umum:** menuliskan limit kiri dengan notasi x → a tanpa superskrip sehingga arah pendekatannya hilang; menganggap ⌊1⌋ = 1 sebagai nilai limit kanan padahal yang dibutuhkan adalah nilai di sekitar titik; menyamakan limit satu sisi dengan nilai fungsi tepat di titik itu
- **Keterkaitan:** Bab 2 buku ini memberikan definisi dua sisinya, sedangkan cara membaca syarat wilayah pada sebuah fungsi bertingkat dijelaskan di Buku 01 Bab 18

</details>

<details>
<summary><strong>C. Syarat kesamaan dua sisi bagi keberadaan limit</strong></summary>

**Brief:**
- **Tujuan:** Menetapkan bahwa limit dua sisi ada tepat ketika limit kiri dan limit kanan keduanya ada dan bernilai sama, lalu memakai syarat itu untuk menolak sebuah klaim limit
- **Cakupan:** Pernyataan syarat kesamaan dua sisi, penolakan limit ketika kedua sisi berbeda, dan penolakan limit ketika salah satu sisi tidak tersedia sama sekali
- **Kedalaman:** Syarat dipakai sebagai alat keputusan pada dua fungsi penguji, sedangkan penamaan resmi jenis keterputusan yang muncul tidak diberikan di subbab ini
- **Istilah dan definisi:** Limit dua sisi ada jika dan hanya jika L⁻ = L⁺. Kedua limit satu sisi harus ada sebagai bilangan; nilai yang tidak hingga tidak dihitung sebagai limit yang ada, dan kegagalan syarat ini merupakan alasan sah untuk menyatakan limit tidak ada tanpa perlu mencari delta lagi
- **Notasi:** L⁻ = lim x → a⁻ f(x) dan L⁺ = lim x → a⁺ f(x), dengan pernyataan akhir ditulis limit ada bila L⁻ = L⁺ serta tidak ada bila L⁻ ≠ L⁺
- **Persamaan atau metode:** pertama hitung L⁻ dan L⁺ secara terpisah, lalu bandingkan keduanya, kemudian simpulkan; untuk ⌊x⌋ di a = 1 diperoleh L⁻ = 0 dan L⁺ = 1 sehingga L⁻ ≠ L⁺, sedangkan untuk 1/x di a = 0 dari kanan nilainya melampaui setiap batas yang kita tetapkan dan dari kiri nilainya berada di bawah setiap batas yang kita tetapkan sehingga kedua sisinya tidak menuju bilangan yang sama
- **Asumsi dan batas:** Fungsi penguji terdefinisi pada kedua sisi titik kecuali di titik itu sendiri, sedangkan penamaan jenis keterputusannya tidak dibahas di sini karena tuntas di: bab klasifikasi diskontinuitas yang didefinisikan pada Bab 9 buku ini
- **Contoh penerapan:** Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan L⁻ = 0 dan L⁺ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi 10 dan x = −0,1 memberi −10 sehingga kedua contoh menolak keberadaan limit dua sisi
- **Kesalahan umum:** menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi padahal kedua sisinya bisa saja sama; memeriksa satu sisi lalu langsung menyimpulkan limit dua sisi; menuliskan L⁻ = L⁺ tanpa pernah menghitung keduanya secara terpisah
- **Keterkaitan:** Subbab B di bab ini menyediakan notasi satu sisinya, sedangkan penelaahan perilaku ujung kurva dari suku berderajat tertinggi dibahas di Buku 01 Bab 20

</details>

<details>
<summary><strong>D. Titik ujung domain yang hanya memiliki satu arah pendekatan</strong></summary>

**Brief:**
- **Tujuan:** Menangani titik yang hanya dapat didekati dari satu arah karena domain alami fungsi berhenti di sana, sehingga hanya satu limit satu sisi yang bermakna di titik itu
- **Cakupan:** Domain alami dari akar dan logaritma, pendekatan dari arah yang tersedia, dan penarikan kesimpulan limit pada titik batas domain tanpa menuntut sisi yang tidak ada
- **Kedalaman:** Dua fungsi titik batas domain dikerjakan dengan tabel numerik, sedangkan cara sistematis menentukan domain alami dari sebuah rumus tidak diulang di subbab ini
- **Istilah dan definisi:** Titik batas domain adalah tepi wilayah terdefinisi sebuah fungsi yang hanya dapat didekati dari satu arah, dan limit di titik batas domain adalah limit satu sisi pada arah yang tersedia itu
- **Notasi:** akar x dengan domain x ≥ 0 didekati lewat x → 0⁺, dan ln x dengan domain x > 0 juga didekati lewat x → 0⁺
- **Persamaan atau metode:** pertama tulis domainnya, lalu susun tabel dari arah yang tersedia, kemudian hitung nilainya; untuk akar x berlaku x = 0,01 memberi 0,1 dan x = 0,0001 memberi 0,01 serta x = 0,000001 memberi 0,001 sehingga limitnya 0, sedangkan untuk ln x berlaku x = 0,1 memberi −2,3026 dan x = 0,001 memberi −6,9078 sehingga nilainya berada di bawah setiap batas yang kita tetapkan
- **Asumsi dan batas:** Fungsi yang dipakai adalah akar kuadrat dan logaritma natural dengan koefisien satuan, sedangkan penentuan domain alami dari penyebut tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada domain alami dari penyebut, akar, dan logaritma
- **Contoh penerapan:** Contoh pertama memakai akar x yang berlaku untuk x ≥ 0 dengan x = 0,01 memberi 0,1 dan x = 0,000001 memberi 0,001, sedangkan contoh kedua memakai ln x yang berlaku untuk x > 0 dengan x = 0,01 memberi −4,6052 dan x = 0,001 memberi −6,9078
- **Kesalahan umum:** menuntut limit kiri dari akar x di x = 0 padahal domainnya tidak memuat bilangan negatif; menulis limit ln x di x = 0 sebagai bilangan berhingga padahal nilainya berada di bawah setiap batas yang kita tetapkan; menyamakan titik batas domain dengan titik tempat fungsi tidak terdefinisi
- **Keterkaitan:** Subbab A di bab ini menetapkan wilayah pendekatannya, sedangkan pasangan domain dan range dari ln x sebagai invers exp dijelaskan di Buku 01 Bab 17

</details>

<details>
<summary><strong>E. Kasus batas: dua aturan yang bertemu di titik percabangan</strong></summary>

**Brief:**
- **Tujuan:** Menerapkan syarat dua sisi pada fungsi yang aturannya berganti tepat di titik percabangan, sehingga pembaca terbiasa memisahkan wilayah sebelum memutuskan limitnya
- **Cakupan:** Satu fungsi sepotong dua aturan, perhitungan limit kiri dan kanan dari aturan yang benar, serta perbandingan keduanya dengan nilai fungsi di titik percabangan
- **Kedalaman:** Seluruh nilai dihitung eksplisit dari kedua aturannya, sedangkan penggolongan keterputusan yang muncul dari selisih kedua sisi tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Titik percabangan adalah titik tempat aturan sebuah fungsi berganti, dan nilai fungsi di titik itu ditentukan oleh aturan yang secara eksplisit memuat titik tersebut
- **Notasi:** f(x) = x + 1 untuk x < 2, f(2) = 4, dan f(x) = 2x untuk x > 2, dengan titik percabangannya a = 2
- **Persamaan atau metode:** pertama ambil aturan kiri f(x) = x + 1 sehingga L⁻ = 2 + 1 = 3, lalu ambil aturan kanan f(x) = 2x sehingga L⁺ = 2 · 2 = 4, kemudian bandingkan dengan f(2) = 4, selanjutnya simpulkan L⁻ ≠ L⁺ sehingga limit dua sisi di a = 2 tidak ada walaupun f(2) terdefinisi
- **Asumsi dan batas:** Kedua aturannya berupa fungsi linear dengan koefisien konstanta, sedangkan cara membaca notasi kurung kurawal tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal
- **Contoh penerapan:** Contoh pertama memakai sisi kiri f(x) = x + 1 yang berlaku untuk x < 2 dengan f(1,9) = 2,9 dan f(1,99) = 2,99, sedangkan contoh kedua memakai sisi kanan f(x) = 2x yang berlaku untuk x > 2 dengan f(2,01) = 4,02 dan f(2,1) = 4,2
- **Kesalahan umum:** memakai aturan x > 2 untuk menghitung limit kiri sehingga hasilnya keliru; menganggap f(2) = 4 otomatis menjadi nilai limit hanya karena fungsinya terdefinisi di sana; melupakan bahwa aturan di titik percabangan berdiri sendiri dan bukan kelanjutan salah satu sisi
- **Keterkaitan:** Subbab C di bab ini menyediakan syarat keputusannya, sedangkan syarat keabsahan pemisahan cabang sebuah kurva dijelaskan di Buku 01 Bab 12

</details>

</details>

<details>
<summary><strong>Bab 4: Teknik pembuktian limit dan penolakannya</strong></summary>

**Fokus bab:** Dua arah kerja pada satu klaim limit, yaitu menyusun bukti epsilon-delta dengan penaksiran berjenjang, dan menolak klaim dengan menunjukkan dua himpunan pendekatan yang menghasilkan nilai berbeda.

**Capaian bab:** Pembaca dapat membatasi delta lebih dulu agar faktor pengalnya terkendali, memilih angka pembulatan yang tidak merusak ketaksamaan akhir, dan merumuskan penolakan limit tanpa bergantung pada tabel yang terlalu jarang.

**Batas bab:** Fungsi dua peubah dan perambatan galat pembulatan tidak dibahas di sini karena tuntas di: Buku 15 pada limit fungsi dua peubah serta Buku 29 pada galat numerik, sedangkan perilaku tak hingga yang menguji masukan ekstrem didefinisikan pada Bab 12 buku ini.

<details>
<summary><strong>A. Klaim yang didukung tabel dan kewajiban pembuktian dua arah</strong></summary>

**Brief:**
- **Tujuan:** Menegaskan bahwa sebuah klaim limit baru sah bila dibuktikan dari definisi dan bukan hanya didukung tabel, sehingga kewajiban berjalan dua arah antara dugaan dan bukti
- **Cakupan:** Struktur bukti dari definisi, kewajiban menunjukkan delta untuk epsilon sebarang, dan perbedaan antara dukungan numerik dengan pembuktian yang sah
- **Kedalaman:** Dua bukti lengkap ditulis untuk fungsi linear dan fungsi kuadratik, sedangkan keabsahan logis definisi yang bersandar pada kelengkapan bilangan real tidak diturunkan di subbab ini
- **Istilah dan definisi:** Bukti dari definisi adalah argumen yang memulai dari epsilon sebarang lalu menghasilkan delta yang menjamin implikasi jarak, sedangkan dukungan numerik hanyalah pemeriksa yang tidak menggantikan argumen itu
- **Notasi:** klaimnya ditulis lim x → a f(x) = L; buktinya dimulai dengan ambil ε > 0 lalu diakhiri dengan δ = φ(ε) sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε
- **Persamaan atau metode:** pertama ambil ε > 0, lalu untuk f(x) = 2x + 3 di a = 1 tulis |f(x) − 5| = 2|x − 1| dan pilih δ = ε/2, kemudian untuk g(x) = x² di a = 2 batasi δ ≤ 1 sehingga |x + 2| ≤ 5 dan pilih δ = min(1; ε/5), selanjutnya uji keduanya pada ε = 0,1 dan simpulkan buktinya selesai
- **Asumsi dan batas:** Fungsi yang dibuktikan elementer dengan koefisien konstanta, sedangkan keabsahan logis definisi epsilon-delta tidak dibahas di sini karena tuntas di: Buku 35 Bab 1
- **Contoh penerapan:** Contoh pertama membuktikan limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk semua x real dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05 dan x = 1,04 menghasilkan selisih 0,08; contoh kedua membuktikan limit g(x) = x² menuju 4 di a = 2 yang berlaku untuk x pada selang [1; 3] dengan δ = 0,02 sehingga x = 2,019 menghasilkan selisih 0,076361
- **Kesalahan umum:** menyebut tabel numerik sebagai bukti padahal tabel hanya memeriksa beberapa epsilon; menuliskan delta sebelum mengambil epsilon sehingga urutan kuantornya terbalik; mengklaim sebuah limit tanpa pernah menyatakan delta secara eksplisit
- **Keterkaitan:** Bab 2 buku ini menyediakan rumus delta untuk kedua fungsi itu, sedangkan tafsir pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2

</details>

<details>
<summary><strong>B. Penaksiran berjenjang dengan pembatasan delta lebih dulu</strong></summary>

**Brief:**
- **Tujuan:** Menyusun urutan penaksiran yang tidak melingkar, yaitu membatasi delta lebih dulu agar koefisiennya terkendali baru kemudian menyesuaikan sisanya dengan epsilon
- **Cakupan:** Pembatasan awal pada delta, penaksiran faktor yang bergantung pada x, dan pemilihan angka pembulatan yang tidak merusak ketaksamaan akhir
- **Kedalaman:** Urutan pengendalian diperagakan pada tiga nilai epsilon, sedangkan teori perambatan galat pada perhitungan numerik tidak diturunkan di subbab ini
- **Istilah dan definisi:** Urutan pengendalian adalah susunan langkah yang menetapkan batas tetap bagi faktor yang berubah-ubah sebelum delta disesuaikan pada epsilon, sehingga tidak ada langkah yang memakai kesimpulan yang belum diperoleh
- **Notasi:** pembatasan awalnya ditulis δ ≤ 1; faktor terkendalinya ditulis |x + 2| ≤ 5; penyesuaian akhirnya ditulis δ = min(1; ε/5)
- **Persamaan atau metode:** pertama tetapkan δ ≤ 1 sehingga 1 < x < 3, lalu dari 1 < x < 3 peroleh 1 < x² < 9 sehingga −4 < x² − 4 < 5 dan karenanya |x² − 4| < 5, kemudian tulis |x² − 4| = |x + 2||x − 2| dengan |x + 2| < 5 sehingga |x² − 4| < 5|x − 2|, selanjutnya paksa 5|x − 2| < ε dengan δ = ε/5, dan simpulkan δ = min(1; ε/5) yang pada ε = 0,1 memberi 0,02 lalu pada ε = 4 memberi 0,8 dan pada ε = 10 memberi 1
- **Asumsi dan batas:** Fungsi yang ditaksir berupa polinomial berderajat dua pada selang terbatas, sedangkan perambatan galat pembulatan tidak dibahas di sini karena tuntas di: Buku 29
- **Contoh penerapan:** Contoh pertama memakai δ = min(1; ε/5) dengan ε = 0,1 yang berlaku untuk x pada selang [1; 3] sehingga δ = 0,02 dan x = 2,019 menghasilkan selisih 0,076361; contoh kedua memakai ε = 10 pada selang yang sama sehingga δ = 1 dan pembatasannya yang bekerja, bukan ε/5 = 2
- **Kesalahan umum:** memakai δ = ε/5 tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 kehilangan dasarnya; membulatkan delta ke atas sehingga ketaksamaan akhirnya justru terlampaui; menyusun penaksiran yang melingkar karena memakai kesimpulan yang belum diperoleh
- **Keterkaitan:** Subbab A di bab ini menuntut bukti yang sah, sedangkan penentuan wilayah tempat sebuah faktor bernilai positif dikerjakan di Buku 01 Bab 3

</details>

<details>
<summary><strong>C. Penolakan limit melalui dua himpunan pendekatan bernilai berbeda</strong></summary>

**Brief:**
- **Tujuan:** Memakai dua himpunan pendekatan argumen yang sama-sama menuju satu titik tetapi memberi nilai fungsi berbeda sebagai alat penolak klaim limit yang paling langsung
- **Cakupan:** Pemilihan dua himpunan pendekatan argumen, perhitungan nilai fungsi pada tiap himpunan pendekatan, dan kesimpulan bahwa limitnya tidak ada karena nilainya tidak tunggal
- **Kedalaman:** Penolakan dikerjakan pada fungsi sinus dari kebalikan x, sedangkan penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dikerjakan di subbab ini, dan kriteria barisan untuk menolak limit tidak dibuktikan di buku ini karena menjadi milik Buku 26 serta Buku 35
- **Istilah dan definisi:** Himpunan pendekatan adalah kumpulan nilai x yang menuju titik a, dan penolakan dua himpunan pendekatan sah karena sebuah limit menuntut nilai yang sama pada setiap himpunan pendekatan yang menuju a
- **Notasi:** himpunan pendekatan pertama x = 1/(2πk) dengan k bilangan bulat positif; himpunan pendekatan kedua x = 1/(π/2 + 2πk); fungsi yang diuji adalah sin(1/x)
- **Persamaan atau metode:** pertama ambil himpunan pendekatan x = 1/(2πk) sehingga 1/x = 2πk dan sin(1/x) = 0 untuk k = 1 lalu 2 lalu 3 dengan x = 0,159155 lalu 0,079577 lalu 0,053052, kemudian ambil himpunan pendekatan x = 1/(π/2 + 2πk) sehingga sin(1/x) = 1 untuk k = 1 lalu 2 lalu 3 dengan x = 0,127324 lalu 0,070736 lalu 0,048971, selanjutnya simpulkan 0 ≠ 1 sehingga limitnya tidak ada
- **Asumsi dan batas:** Seluruh sudut diukur dalam radian dan k berupa bilangan bulat positif, sedangkan penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dibahas di sini karena tuntas di: Buku 15
- **Contoh penerapan:** Contoh pertama memakai himpunan pendekatan x = 1/(2πk) dengan k = 1 yang berlaku untuk x > 0 sehingga x = 0,159155 dan sin(1/x) = 0; contoh kedua memakai himpunan pendekatan x = 1/(π/2 + 2πk) dengan k = 1 yang berlaku untuk x > 0 sehingga x = 0,127324 dan sin(1/x) = 1
- **Kesalahan umum:** memilih dua himpunan pendekatan yang memberi nilai sama lalu menyimpulkan limitnya ada; memakai himpunan pendekatan yang tidak benar-benar menuju titik yang sedang diuji; menuliskan penolakan tanpa menghitung nilai fungsi pada tiap himpunan pendekatan
- **Keterkaitan:** Bab 3 buku ini menetapkan syarat kesamaan dua sisinya, sedangkan ukuran radian dan hubungan 2π = 360° dijelaskan di Buku 01 Bab 15

</details>

<details>
<summary><strong>D. Pengujian dugaan pada masukan yang ekstrem</strong></summary>

**Brief:**
- **Tujuan:** Membiasakan pengujian dugaan limit pada nilai masukan yang ekstrem, baik yang membesar tanpa batas maupun yang mengecil tanpa batas, sebelum sebuah klaim diajukan
- **Cakupan:** Pemilihan masukan ekstrem pada dua arah, pembacaan kecenderungan nilainya, dan pengenalan tanda bahwa yang terjadi bukanlah limit berhingga
- **Kedalaman:** Dua fungsi diuji pada tiga masukan ekstrem masing-masing, sedangkan kepastian bahwa nilai yang membesar tanpa batas bukan sebuah limit diberikan oleh bahasan perilaku tak hingga yang didefinisikan pada Bab 12 buku ini
- **Istilah dan definisi:** Nilai ekstrem adalah masukan yang jauh dari titik uji dalam arti besarnya, dan kecenderungan tanpa batas adalah keadaan ketika nilai fungsi terus membesar atau terus mengecil tanpa mendekati satu bilangan
- **Notasi:** tan x diuji pada x yang mendekati π/2 ≈ 1,570796; eˣ diuji pada x negatif yang besarnya bertambah; keduanya disajikan sebagai tabel nilai dan notasi ilmiah memakai ·10^ dan notasi ilmiah memakai ·10^
- **Persamaan atau metode:** pertama uji tan x pada x = 1,5 lalu 1,57 lalu 1,5707 lalu 1,57079 yang memberi 14,101 lalu 1255,766 lalu 10381,327 lalu 158057,913, kemudian uji eˣ pada x = −5 lalu −10 lalu −20 yang memberi 6,738·10⁻³ lalu 4,540·10⁻⁵ lalu 2,061·10⁻⁹, selanjutnya simpulkan arah kecenderungannya
- **Asumsi dan batas:** Fungsi yang diuji elementer dan seluruh sudut diukur dalam radian, sedangkan penentuan asimtot melalui derajat dan uji formal tidak dibahas di sini karena tuntas di: Buku 06 Bab 6 sampai Bab 8
- **Contoh penerapan:** Contoh pertama memakai tan x yang berlaku untuk x pada selang (0; π/2) dengan x = 1,57 memberi 1255,766 dan x = 1,5707 memberi 10381,327; contoh kedua memakai eˣ yang berlaku untuk semua x real dengan x = −10 memberi 4,540·10⁻⁵ dan x = −20 memberi 2,061·10⁻⁹
- **Kesalahan umum:** menguji dugaan hanya pada masukan yang dekat titik sehingga kecenderungan ekstremnya terlewat; membaca nilai yang membesar sebagai bukti adanya limit berhingga yang besar; menghentikan pengujian setelah tiga nilai pertama tampak teratur
- **Keterkaitan:** Subbab C di bab ini menolak klaim lewat dua himpunan pendekatan, sedangkan fungsi aˣ dengan syarat a > 0 dan a ≠ 1 dijelaskan di Buku 01 Bab 17

</details>

<details>
<summary><strong>E. Kasus batas: fungsi Dirichlet pemisah rasional dan irasional</strong></summary>

**Brief:**
- **Tujuan:** Memperlihatkan sebuah fungsi yang limitnya ada tepat di satu titik dan tidak ada di titik lain manapun, sehingga pembaca tidak mengira limit selalu tersedia di sebagian besar titik
- **Cakupan:** Definisi fungsi dua aturan berdasarkan kerasionalan masukan, pengujian limit di titik asal, dan penolakan limit di titik selain asal lewat dua himpunan pendekatan
- **Kedalaman:** Pengujian dikerjakan dengan angka eksplisit pada dua titik, sedangkan konstruksi fungsi yang lebih patologis beserta sifat keterukurannya tidak dibahas di subbab ini
- **Istilah dan definisi:** Fungsi pemisah rasional–irasional adalah fungsi yang bernilai x bila masukannya rasional dan bernilai −x bila masukannya irasional, sehingga kedua aturannya bertemu hanya di titik asal
- **Notasi:** f(x) = x untuk x ∈ ℚ dan f(x) = −x untuk x ∉ ℚ; titik yang diuji adalah a = 0 dan a = 1
- **Persamaan atau metode:** pertama uji di a = 0 dengan himpunan pendekatan rasional x = 0,1 lalu 0,01 yang memberi f = 0,1 lalu 0,01, kemudian uji himpunan pendekatan irasional x = 0,141421 lalu 0,014142 yang memberi f = −0,141421 lalu −0,014142, selanjutnya simpulkan keduanya menuju 0 sehingga limitnya ada di a = 0, lalu ulangi di a = 1 dengan x = 1,1 dan x = 1,01 yang memberi 1,1 dan 1,01 sedangkan x = 1,141421 dan x = 1,014142 memberi −1,141421 dan −1,014142 sehingga limitnya tidak ada
- **Asumsi dan batas:** Kerapatan bilangan rasional dan irasional dipakai sebagai fakta yang diterima, sedangkan pembuktiannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 1 pada korespondensi bilangan dan titik serta kerapatan ℚ pada ℝ
- **Contoh penerapan:** Contoh pertama memakai a = 0 yang berlaku untuk semua x real dengan x = 0,1 rasional memberi f = 0,1 dan x = 0,141421 irasional memberi f = −0,141421; contoh kedua memakai a = 1 yang berlaku untuk semua x real dengan x = 1,01 memberi f = 1,01 dan x = 1,014142 memberi f = −1,014142
- **Kesalahan umum:** menganggap fungsi dua aturan tidak mungkin memiliki limit di titik manapun; menguji satu himpunan pendekatan rasional saja lalu menyimpulkan limitnya ada; lupa memeriksa bahwa kedua aturannya hanya bertemu di titik asal
- **Keterkaitan:** Subbab C di bab ini menyediakan alat penolakannya, sedangkan uji aljabar fungsi ganjil yang memenuhi f(−x) = −f(x) dijelaskan di Buku 01 Bab 14

</details>

</details>

<details>
<summary><strong>Bab 5: Bentuk tak tentu 0/0 dan pembatalan faktor sekutu</strong></summary>

**Fokus bab:** Perhitungan limit pada pecahan yang pembilang dan penyebutnya sama-sama lenyap di titik tujuan, lewat pembatalan faktor sekutu, rasionalisasi konjugat, dan identitas jumlah pangkat.

**Capaian bab:** Pembaca dapat memilih teknik penyederhanaan yang tepat untuk bentuk 0/0 yang memuat akar atau fungsi trigonometri, dan menuliskan syarat domain pada setiap hasil pembatalan.

**Batas bab:** Aturan turunan sebagai alat hitung tidak dipakai di sini karena tuntas di: Buku 04, sedangkan aljabar pembatalan faktor dan pola selisih serta jumlah pangkat yang menjadi bahan bakunya tuntas di Buku 01 Bab 7 dan Buku 01 Bab 6.

<details>
<summary><strong>A. Pembatalan faktor sekutu dan syarat yang wajib menyertainya</strong></summary>

**Brief:**
- **Tujuan:** Menghitung limit bentuk 0/0 dengan membatalkan faktor sekutu sambil menegaskan bahwa fungsi hasil pembatalan tidak identik dengan fungsi asalnya
- **Cakupan:** Faktorisasi pembilang dan penyebut, pembatalan faktor bersama beserta syaratnya, dan penulisan domain fungsi hasil penyederhanaan
- **Kedalaman:** Dua bentuk pecahan dikerjakan sampai nilainya diperoleh, sedangkan aturan hasil bagi limit yang membenarkan langkah pembatalan tidak diturunkan di subbab ini
- **Istilah dan definisi:** Bentuk tak tentu 0/0 adalah keadaan ketika pembilang dan penyebut sama-sama menuju nol sehingga nilai limitnya belum dapat dibaca langsung dari bentuknya
- **Notasi:** f(x) = (x² − 4)/(x − 2) dengan x ≠ 2; g(x) = (x² − x − 6)/(x − 3) dengan x ≠ 3; bentuk sederhananya dituliskan setelah pembatalan faktor
- **Persamaan atau metode:** pertama faktorkan pembilang menjadi (x − 2)(x + 2), lalu batalkan faktor (x − 2) dengan syarat x ≠ 2 sehingga f(x) = x + 2, kemudian substitusikan x = 2 yang memberi 4, selanjutnya ulangi pada g dengan faktorisasi (x − 3)(x + 2) sehingga g(x) = x + 2 untuk x ≠ 3 dengan g(2,9) = 4,9 lalu g(3,1) = 5,1 yang menuju 5
- **Asumsi dan batas:** Pembilang dan penyebut berupa polinomial yang terfaktorkan atas bilangan real, sedangkan koordinat lubang sebagai objek geometris tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional
- **Contoh penerapan:** Contoh pertama memakai f(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan f(1,999) = 3,999 dan f(2,001) = 4,001; contoh kedua memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1
- **Kesalahan umum:** menuliskan f(2) = 4 setelah pembatalan padahal fungsi asalnya tidak terdefinisi di titik itu; membatalkan suku dan bukan faktor sehingga hasilnya salah; melupakan syarat domain setiap kali sebuah faktor dibatalkan
- **Keterkaitan:** Bab 1 buku ini memperkenalkan kasus fungsi tanpa nilai di titik, sedangkan pembatalan faktor sekutu pada sebuah pecahan aljabar dikerjakan di Buku 01 Bab 7

</details>

<details>
<summary><strong>B. Rasionalisasi konjugat pada selisih akar kuadrat</strong></summary>

**Brief:**
- **Tujuan:** Menghilangkan bentuk tak tentu yang memuat selisih akar kuadrat dengan mengalikan konjugat, sehingga pembilangnya menjadi polinomial yang dapat difaktorkan
- **Cakupan:** Perkalian konjugat pada pembilang atau penyebut, penyederhanaan selisih kuadrat, dan pembatalan faktor yang muncul setelah rasionalisasi
- **Kedalaman:** Dua bentuk akar dikerjakan penuh sampai nilainya, sedangkan konjugat untuk akar pangkat tiga ditangani pada subbab berikutnya dalam bab ini
- **Istilah dan definisi:** Konjugat kuadrat dari a − b adalah a + b, dan perkalian keduanya menghasilkan selisih kuadrat a² − b² yang menghilangkan tanda akarnya
- **Notasi:** (√x − 2)/(x − 4) dikalikan (√x + 2)/(√x + 2); bentuk (√(1 + x) − 1)/x dikalikan (√(1 + x) + 1)/(√(1 + x) + 1)
- **Persamaan atau metode:** pertama kalikan (√x − 2)/(x − 4) dengan (√x + 2)/(√x + 2), lalu sederhanakan pembilangnya menjadi x − 4, kemudian batalkan faktor (x − 4) dengan syarat x ≠ 4 sehingga bentuknya menjadi 1/(√x + 2), selanjutnya substitusikan x = 4 yang memberi 1/4 = 0,25 dan uji dengan x = 4,01 yang memberi 0,249844
- **Asumsi dan batas:** Basis akar diharuskan nonnegatif sehingga x ≥ 0, sedangkan cara menyederhanakan akar beserta syarat basisnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 4 pada menyederhanakan akar dan syarat basis nonnegatif
- **Contoh penerapan:** Contoh pertama memakai (√x − 2)/(x − 4) yang berlaku untuk x ≥ 0 dan x ≠ 4 dengan x = 4,01 memberi 0,249844 dan x = 3,99 memberi 0,250156; contoh kedua memakai (√(1 + x) − 1)/x yang berlaku untuk x > −1 dan x ≠ 0 dengan x = 0,01 memberi 0,498756 dan x = 0,001 memberi 0,499875
- **Kesalahan umum:** mengalikan konjugat pada pembilang saja sehingga nilai pecahannya berubah; menuliskan √x − 2 sebagai konjugat dari √x − 2 sehingga perkaliannya tidak menghasilkan selisih kuadrat; membagi dengan x − 4 tanpa syarat x ≠ 4 setelah pembatalan
- **Keterkaitan:** Subbab A di bab ini melatih pembatalan faktor sekutunya, sedangkan pola sekawan kuadrat untuk merasionalkan penyebut dijelaskan di Buku 01 Bab 4

</details>

<details>
<summary><strong>C. Faktor sekawan pangkat tiga dan identitas jumlah pangkat</strong></summary>

**Brief:**
- **Tujuan:** Memperluas teknik rasionalisasi ke selisih akar pangkat tiga memakai identitas jumlah pangkat, sehingga bentuk 0/0 yang memuat akar kubik tetap dapat dihitung
- **Cakupan:** Identitas selisih pangkat tiga beserta faktor pengalinya, penerapannya pada selisih akar pangkat tiga, dan perhitungan nilai limit setelah pembatalan
- **Kedalaman:** Satu bentuk akar kubik dikerjakan penuh dengan verifikasi numerik, sedangkan faktorisasi selisih dan jumlah pangkat yang lebih tinggi tidak diulang di subbab ini
- **Istilah dan definisi:** Faktor pengali akar pangkat tiga dari a − b adalah a² + ab + b², sehingga (a − b)(a² + ab + b²) = a³ − b³ dan tanda akarnya hilang
- **Notasi:** (∛x − 2)/(x − 8) dengan ∛x dibaca akar pangkat tiga dari x; faktor pengalinya ditulis ∛x² + 2∛x + 4
- **Persamaan atau metode:** pertama kalikan (∛x − 2)/(x − 8) dengan (∛x² + 2∛x + 4)/(∛x² + 2∛x + 4), lalu ubah pembilangnya menjadi x − 8, kemudian batalkan dengan syarat x ≠ 8 sehingga bentuknya menjadi 1/(∛x² + 2∛x + 4), selanjutnya substitusikan x = 8 yang memberi 1/12 = 0,083333 dan uji dengan x = 8,01 yang memberi 0,083299
- **Asumsi dan batas:** Akar pangkat tiga terdefinisi untuk semua bilangan real sehingga tidak ada pembatasan tanda, sedangkan pola selisih dan jumlah pangkat tinggi tidak dibahas di sini karena tuntas di: Buku 01 Bab 6 pada pola selisih dan jumlah pangkat tinggi
- **Contoh penerapan:** Contoh pertama memakai (∛x − 2)/(x − 8) yang berlaku untuk x ≠ 8 dengan x = 8,01 memberi 0,083299 dan x = 7,99 memberi 0,083368; contoh kedua memakai rumus 1/(3∛a²) dengan a = 8 yang berlaku untuk setiap a ≠ 0 sehingga hasilnya 1/12 = 0,083333
- **Kesalahan umum:** memakai konjugat kuadrat ∛x + 2 untuk selisih akar pangkat tiga sehingga akarnya tidak hilang; melupakan suku tengah 2∛x pada faktor pengali; membatalkan x − 8 tanpa menuliskan syarat x ≠ 8
- **Keterkaitan:** Subbab B di bab ini menangani akar pangkat dua, sedangkan sekawan akar pangkat tiga dan pola jumlah pangkat dijelaskan di Buku 01 Bab 4

</details>

<details>
<summary><strong>D. Bentuk 0/0 trigonometri tanpa aturan turunan</strong></summary>

**Brief:**
- **Tujuan:** Mengenali bentuk 0/0 yang memuat fungsi trigonometri lalu mengubahnya menjadi kombinasi dua limit baku, sehingga nilainya dapat dihitung tanpa aturan turunan
- **Cakupan:** Pengenalan bentuk 0/0 trigonometri, penyesuaian koefisien argumen, dan pemakaian identitas sudut rangkap untuk menurunkan pangkatnya
- **Kedalaman:** Tiga bentuk dikerjakan sampai nilainya, sedangkan alasan geometris mengapa kedua limit baku itu benar tidak diturunkan di subbab ini
- **Istilah dan definisi:** Limit baku trigonometri adalah lim x → 0 sin x / x = 1 dan lim x → 0 (1 − cos x)/x² = 1/2, dan keduanya menjadi sasaran bentuk setelah manipulasi aljabar
- **Notasi:** sin 3x / x ditulis ulang sebagai 3 · sin 3x / 3x; bentuk (1 − cos x)/x² ditulis ulang memakai identitas 1 − cos x = 2 sin²(x/2)
- **Persamaan atau metode:** pertama tulis sin 3x / x = 3 · sin 3x / 3x, lalu substitusikan u = 3x sehingga bentuknya menjadi 3 · sin u / u, kemudian terapkan limit baku sehingga hasilnya 3 = 3 · 1, selanjutnya untuk (1 − cos x)/x² uraikan menjadi 2 sin²(x/2)/x² = 1/2 · (sin(x/2)/(x/2))² dan simpulkan hasilnya 1/2
- **Asumsi dan batas:** Seluruh argumen diukur dalam radian dan x menuju nol, sedangkan nilai baku kedua limit itu dinyatakan di sini dan penurunan geometrisnya tidak dibahas di sini karena tuntas di: bab teorema apit dan batas geometris serta bab limit trigonometri khusus yang didefinisikan pada Bab 6 sampai Bab 7 buku ini
- **Contoh penerapan:** Contoh pertama memakai sin 3x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,01 memberi 2,999550 dan x = 0,001 memberi 2,999996; contoh kedua memakai (1 − cos x)/x² yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,01 memberi 0,49999583 dan x = 0,001 memberi 0,49999996
- **Kesalahan umum:** menerapkan limit baku sin u / u = 1 tanpa menyesuaikan koefisien argumennya; mengganti ukuran sudut ke derajat sehingga nilai tabelnya menyimpang dari 1; menguraikan 1 − cos x menjadi (1 − cos x)(1 + cos x) lalu lupa membagi dengan x² secara benar
- **Keterkaitan:** Subbab A di bab ini melatih pembatalan faktor sekutu, sedangkan bentuk penurunan pangkat untuk kuadrat sinus dijelaskan di Buku 01 Bab 16, dan bentuk baku yang dipakainya didefinisikan pada Bab 7 buku ini

</details>

<details>
<summary><strong>E. Kasus batas: pembatalan faktor yang menyingkirkan dua titik</strong></summary>

**Brief:**
- **Tujuan:** Menunjukkan bahwa sebuah pecahan dapat kehilangan lebih dari satu titik domain ketika faktor sekutu dibatalkan, sehingga syarat domain harus diperiksa titik demi titik
- **Cakupan:** Pecahan dengan dua titik terhapus, pembatalan satu faktor sekutu, dan perbandingan domain fungsi asal dengan domain bentuk sederhananya
- **Kedalaman:** Domain kedua bentuk dibandingkan secara eksplisit pada dua titik, sedangkan penulisan domain hasil penyederhanaan untuk kasus umum tidak diulang di subbab ini
- **Istilah dan definisi:** Titik terhapus adalah titik yang membuat penyebut bernilai nol tetapi faktornya habis dibatalkan dari pembilang dan penyebut, sehingga fungsi asal tidak terdefinisi di sana sedangkan bentuk sederhananya terdefinisi, dan pembatalan hanya sah pada titik yang faktornya benar-benar hilang
- **Notasi:** p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) dengan penyebut (x − 1)(x + 1)(x − 3); bentuk sederhananya q(x) = (x + 2)/(x − 3) dengan x ≠ 3
- **Persamaan atau metode:** pertama faktorkan penyebut menjadi (x − 1)(x + 1)(x − 3), lalu batalkan faktor (x² − 1) dengan syarat x ≠ 1 dan x ≠ −1 sehingga p(x) = (x + 2)/(x − 3), kemudian bandingkan domainnya yaitu p menolak x = −1, x = 1, dan x = 3 sedangkan q hanya menolak x = 3, selanjutnya substitusikan x = 1 pada q yang memberi 3/(−2) = −1,5 dan x = −1 yang memberi 1/(−4) = −0,25, dan uji dengan x = 1,01 yang memberi −1,512563 lalu x = −1,01 yang memberi −0,246883
- **Asumsi dan batas:** Kedua polinomial terfaktorkan penuh atas bilangan real, sedangkan perbedaan lubang dari penyebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada beda lubang dan penyebut nol tanpa faktor sekutu
- **Contoh penerapan:** Contoh pertama memakai p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) yang berlaku untuk x ≠ −1, x ≠ 1, dan x ≠ 3 dengan x = 1,01 memberi −1,512563 dan x = 0,99 memberi −1,487562; contoh kedua memakai q(x) = (x + 2)/(x − 3) yang berlaku untuk x ≠ 3 dengan x = −1,01 memberi −0,246883 dan x = −0,99 memberi −0,253133 sehingga kedua titik terhapus itu terisi nilai
- **Kesalahan umum:** menyatakan domain q sebagai domain p padahal p menolak dua titik tambahan; menghitung p(1) = −1,5 tanpa menyadari bahwa p tidak terdefinisi di titik itu; membatalkan faktor yang sebenarnya tidak sekutu karena tanda atau pangkatnya berbeda
- **Keterkaitan:** Subbab A di bab ini menangani satu titik terhapus, sedangkan keharusan menuliskan syarat domain saat menyederhanakan dijelaskan di Buku 01 Bab 7

</details>

</details>

<details>
<summary><strong>Bab 6: Teorema apit dan batas geometris</strong></summary>

**Fokus bab:** Penjepitan sebuah fungsi di antara dua fungsi yang limitnya sudah diketahui, beserta rantai ketaksamaan dari perbandingan luas pada lingkaran satuan yang menjadi sumber penjepitnya.

**Capaian bab:** Pembaca dapat menyusun dua penjepit yang layak, menolak usulan penjepit yang ketaksamaannya berbalik pada sebagian selang, dan memakai teorema apit pada fungsi yang berosilasi dengan amplitudo meredam.

**Batas bab:** Teorema apit tidak dibuktikan dari sifat kelengkapan di sini dan pembuktiannya tuntas di: Buku 35 Bab 1, sedangkan limit trigonometri khusus yang menjadi pemakai pertama rantai ini didefinisikan pada Bab 7 buku ini.

<details>
<summary><strong>A. Bunyi teorema apit dan kelonggaran syaratnya pada selang berlubang</strong></summary>

**Brief:**
- **Tujuan:** Menyatakan teorema apit beserta syarat ketaksamaannya dan menegaskan bahwa ketaksamaan itu cukup berlaku pada suatu selang sekitar titik, bukan di mana-mana
- **Cakupan:** Bunyi teorema dengan tiga fungsi, syarat ketaksamaan pada selang berlubang, dan kesimpulan limit fungsi tengah dari limit kedua penjepitnya
- **Kedalaman:** Teorema dinyatakan lalu dipakai pada satu fungsi berosilasi, sedangkan pembuktian teorema yang bersandar pada sifat kelengkapan tidak diturunkan di subbab ini
- **Istilah dan definisi:** Teorema apit menyatakan bahwa bila g(x) ≤ f(x) ≤ h(x) pada suatu selang sekitar a kecuali mungkin di a, dan lim g = lim h = L, maka lim f = L juga
- **Notasi:** penjepit bawah g(x) = −x²; penjepit atas h(x) = x²; fungsi tengah f(x) = x² sin(1/x) dengan x ≠ 0
- **Persamaan atau metode:** pertama tulis −x² ≤ x² sin(1/x) ≤ x² untuk x ≠ 0, lalu hitung limit kedua penjepitnya yaitu −0² = 0 dan 0² = 0, kemudian terapkan teoremanya dan simpulkan limit fungsi tengahnya 0, selanjutnya uji pada x = 0,1 yang memberi −0,01 ≤ −0,00544021 ≤ 0,01
- **Asumsi dan batas:** Ketaksamaan penjepit hanya dituntut pada selang sekitar titik, sedangkan pembuktian teorema apit dari sifat kelengkapan tidak dibahas di sini karena tuntas di: Buku 35 Bab 1
- **Contoh penerapan:** Contoh pertama memakai x² sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi −0,00544021 dan x = 0,01 memberi −0,00005064; contoh kedua memakai kedua penjepitnya yang berlaku pada selang (−0,1; 0,1) tanpa titik nol dengan −x² = −0,01 dan x² = 0,01 di ujung selang
- **Kesalahan umum:** menuntut ketaksamaan penjepit berlaku untuk semua x real padahal cukup pada selang sekitar titik; memakai dua penjepit yang limitnya berbeda lalu tetap menyimpulkan limit fungsi tengah; melupakan syarat x ≠ 0 pada fungsi yang memuat 1/x
- **Keterkaitan:** Bab 4 buku ini menyediakan kerangka argumentasi sahnya, sedangkan pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2

</details>

<details>
<summary><strong>B. Memilih dua fungsi penjepit yang limitnya sudah diketahui</strong></summary>

**Brief:**
- **Tujuan:** Melatih pemilihan dua fungsi penjepit yang limitnya sudah diketahui lebih dulu, karena teorema apit hanya bekerja bila kedua ujungnya menuju bilangan yang sama
- **Cakupan:** Sumber penjepit dari keterbatasan fungsi trigonometri, penjepit berbentuk polinomial, dan pemeriksaan bahwa kedua limit ujungnya benar-benar sama
- **Kedalaman:** Dua pasangan penjepit dibandingkan pada satu fungsi sasaran, sedangkan penentuan limit fungsi rasional di tak hingga tidak diturunkan di subbab ini
- **Istilah dan definisi:** Penjepit sah adalah pasangan fungsi yang limitnya di titik itu sama dan yang ketaksamaannya benar pada suatu selang sekitar titik tersebut
- **Notasi:** |sin(1/x)| ≤ 1 untuk x ≠ 0 sehingga −x² ≤ x² sin(1/x) ≤ x²; pasangan lainnya cos x ≤ sin x / x ≤ 1 untuk 0 < |x| < π/2
- **Persamaan atau metode:** pertama mulai dari −1 ≤ sin(1/x) ≤ 1, lalu kalikan ketiga ruas dengan x² yang tidak negatif sehingga −x² ≤ x² sin(1/x) ≤ x², kemudian hitung limit kedua ujungnya yaitu 0 dan 0, selanjutnya bandingkan dengan pasangan cos x ≤ sin x / x ≤ 1 yang pada x = 0,1 memberi 0,99500417 ≤ 0,99833417 ≤ 1 dan simpulkan kedua ujungnya menuju 1
- **Asumsi dan batas:** Fungsi sasarannya berupa faktor terbatas yang dikalikan faktor menuju nol dengan x² ≥ 0 sehingga tanda tidak berbalik, sedangkan perilaku fungsi rasional di tak hingga tidak dibahas di sini karena tuntas di: bab perilaku tak hingga dua arah yang didefinisikan pada Bab 12 buku ini
- **Contoh penerapan:** Contoh pertama memakai penjepit ±x² yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi −0,0001 ≤ −0,00005064 ≤ 0,0001; contoh kedua memakai penjepit cos x dan 1 yang berlaku untuk 0 < |x| < π/2 dengan x = 0,01 memberi 0,99995000 ≤ 0,99998333 ≤ 1
- **Kesalahan umum:** memilih penjepit yang limitnya tidak sama sehingga teorema apit tidak dapat dipakai; mengalikan ketaksamaan dengan faktor yang bisa negatif tanpa membalik tandanya; memakai |sin(1/x)| ≤ 1 lalu menyimpulkan limit sin(1/x) ada
- **Keterkaitan:** Subbab A di bab ini menyatakan syarat teoremanya, sedangkan suku, koefisien, dan derajat polinomial sebagai sumber penjepit dijelaskan di Buku 01 Bab 5

</details>

<details>
<summary><strong>C. Rantai luas pada lingkaran satuan sebagai sumber ketaksamaan</strong></summary>

**Brief:**
- **Tujuan:** Menurunkan rantai ketaksamaan dari perbandingan luas pada lingkaran satuan, karena pola inilah yang menjadi sumber penjepit bagi banyak limit trigonometri
- **Cakupan:** Tiga daerah pada lingkaran satuan, perbandingan luasnya, dan perubahan rantai luas menjadi rantai ketaksamaan bagi sinus, x, dan tangen
- **Kedalaman:** Rantai luas diturunkan sampai bentuk cos x ≤ sin x / x ≤ 1, sedangkan pembuktian identitas trigonometri yang lebih luas tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Daerah juring adalah daerah yang dibatasi dua jari-jari dan sebuah busur, dan pada lingkaran satuan berjari-jari 1 luas juring bersudut x radian sama dengan x/2
- **Notasi:** sin x < x < tan x untuk 0 < x < π/2; setelah dibagi sin x diperoleh 1 < x/sin x < 1/cos x; bentuk setaranya cos x < sin x / x < 1
- **Persamaan atau metode:** pertama bandingkan luas segitiga dalam sin x/2 ≤ luas juring x/2 ≤ luas segitiga luar tan x/2, lalu kalikan ketiga ruas dengan 2 sehingga sin x < x < tan x, kemudian bagilah dengan sin x yang positif sehingga 1 < x/sin x < 1/cos x, selanjutnya balikkan pecahannya dan simpulkan cos x < sin x / x < 1 yang pada x = 0,1 memberi 0,99500417 < 0,99833417 < 1
- **Asumsi dan batas:** Sudut diukur dalam radian dan x berada pada selang 0 < x < π/2, sedangkan pembuktian menyeluruh identitas trigonometri tidak dibahas di sini karena tuntas di: Trigonometri buku 04 sampai 07
- **Contoh penerapan:** Contoh pertama memakai rantai sin x < x < tan x yang berlaku untuk 0 < x < π/2 dengan x = 0,1 memberi 0,09983342 < 0,1 < 0,10033467; contoh kedua memakai rantai cos x < sin x / x < 1 yang berlaku pada selang sama dengan x = 0,001 memberi 0,99999950 < 0,99999983 < 1
- **Kesalahan umum:** memakai rantai luas untuk x negatif tanpa menyesuaikan arah ketaksamaannya; membagi dengan sin x tanpa memastikan sin x positif pada selang yang dipakai; mengukur sudut dalam derajat sehingga luas juring tidak lagi x/2
- **Keterkaitan:** Subbab A di bab ini menyediakan bentuk teoremanya, sedangkan panjang busur s = rθ dan luas juring lingkaran dijelaskan di Buku 01 Bab 15

</details>

<details>
<summary><strong>D. Penolakan usulan penjepit dengan mencari tempat ketaksamaan berbalik</strong></summary>

**Brief:**
- **Tujuan:** Melatih penolakan sebuah usulan penjepit dengan menemukan bagian selang tempat ketaksamaannya berbalik, karena penjepit yang cacat menghasilkan kesimpulan yang cacat
- **Cakupan:** Pengujian arah ketaksamaan pada x positif dan x negatif, pemakaian sifat ganjil sinus, dan penulisan alasan penolakan secara ringkas
- **Kedalaman:** Satu usulan penjepit diuji pada dua titik yang simetris, sedangkan penggolongan lengkap fungsi genap dan fungsi ganjil tidak diulang di subbab ini
- **Istilah dan definisi:** Penjepit cacat adalah pasangan fungsi yang ketaksamaannya benar di sebagian selang tetapi berbalik di bagian lain, sehingga teorema apit tidak berlaku pada selang itu
- **Notasi:** usulan sin x < x untuk x ≠ 0 diuji pada x = 0,1 dan pada x = −0,1; sifat ganjilnya ditulis sin(−x) = −sin x
- **Persamaan atau metode:** pertama uji usulan sin x < x untuk x ≠ 0 pada x = 0,1 yang memberi 0,09983342 < 0,1 sehingga benar, lalu uji pada x = −0,1 yang memberi sin(−0,1) = −0,09983342 sedangkan ruas kanannya −0,1, kemudian simpulkan −0,09983342 > −0,1 sehingga ketaksamaannya berbalik, selanjutnya batasi pemakaian usulan itu pada x > 0
- **Asumsi dan batas:** Pengujian dilakukan pada selang simetris sekitar nol, sedangkan pemakaian simetri untuk menyederhanakan lukisan kurva tidak dibahas di sini karena tuntas di: Buku 01 Bab 14 pada kaitan simetri dengan kemudahan melukis kurva
- **Contoh penerapan:** Contoh pertama memakai x = 0,1 yang berlaku untuk x > 0 dengan sin 0,1 = 0,09983342 sehingga usulan penjepit sin x < x benar; contoh kedua memakai x = −0,1 yang berlaku untuk x < 0 dengan sin(−0,1) = −0,09983342 sehingga usulan itu berbalik dan harus ditolak
- **Kesalahan umum:** menguji penjepit hanya pada x positif lalu memakainya pada selang yang memuat x negatif; mengabaikan sifat ganjil sinus sehingga arah ketaksamaannya terlewat; tetap menerapkan teorema apit walaupun salah satu ketaksamaannya gagal
- **Keterkaitan:** Subbab C di bab ini menurunkan rantai yang benar, sedangkan uji aljabar fungsi ganjil yang menjelaskan pembalikan itu dikerjakan di Buku 01 Bab 14

</details>

<details>
<summary><strong>E. Kasus batas: osilasi teredam pada x sin(1/x)</strong></summary>

**Brief:**
- **Tujuan:** Menerapkan teorema apit pada fungsi yang berosilasi tanpa henti tetapi amplitudonya teredam oleh faktor yang menuju nol, sehingga limitnya tetap ada
- **Cakupan:** Fungsi x sin(1/x) beserta penjepitnya, perhitungan nilai pada tiga masukan yang mengecil, dan pembedaannya dari osilasi yang tidak teredam
- **Kedalaman:** Peredaman orde satu dikerjakan penuh dengan angka, sedangkan osilasi yang tidak teredam beserta ketiadaan limitnya tidak diturunkan di subbab ini
- **Istilah dan definisi:** Osilasi teredam adalah keadaan ketika faktor pembatasnya menuju nol sedangkan faktor berosilasinya tetap terbatas, sehingga hasil kalinya tersapu menuju nol
- **Notasi:** f(x) = x sin(1/x) dengan x ≠ 0; penjepitnya −|x| ≤ x sin(1/x) ≤ |x| yang diperoleh dari |sin(1/x)| ≤ 1
- **Persamaan atau metode:** pertama tulis |sin(1/x)| ≤ 1 untuk x ≠ 0, lalu kalikan dengan |x| yang tidak negatif sehingga −|x| ≤ x sin(1/x) ≤ |x|, kemudian hitung limit kedua penjepitnya yaitu 0 dan 0, selanjutnya uji pada x = 0,1 yang memberi −0,1 ≤ −0,05440211 ≤ 0,1 dan simpulkan limitnya 0
- **Asumsi dan batas:** Faktor peredamnya berupa pangkat satu dari x, sedangkan osilasi tanpa peredaman yang membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: Buku 02 Bab 17
- **Contoh penerapan:** Contoh pertama memakai x sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi −0,00506366 dan x = 0,001 memberi 0,00082688; contoh kedua memakai kedua penjepitnya yang berlaku pada selang (−0,01; 0,01) tanpa titik nol dengan −|x| = −0,01 dan |x| = 0,01 di ujung selang
- **Kesalahan umum:** menyimpulkan limit sin(1/x) ada hanya karena hasil kalinya menuju nol; memakai penjepit −1 ≤ x sin(1/x) ≤ 1 yang kedua ujungnya tidak menuju nol; mengabaikan tanda negatif pada nilai fungsi ketika memeriksa ketaksamaannya
- **Keterkaitan:** Subbab A di bab ini menyatakan teorema yang memayunginya, sedangkan lingkaran satuan sebagai sumber keterbatasan sinus dijelaskan di Buku 01 Bab 15

</details>

</details>

<details>
<summary><strong>Bab 7: Limit trigonometri khusus dan syarat radian</strong></summary>

**Fokus bab:** Tiga limit baku pada fungsi trigonometri di titik nol, penyesuaian argumen dan koefisien, serta keharusan mengukur sudut dalam radian agar ketaksamaan penjepit tetap sah.

**Capaian bab:** Pembaca dapat menurunkan nilai limit bentuk sinus per x, kosinus, dan tangen pada argumen yang sudah disetel, serta menjelaskan mengapa bentuk baku itu gagal ketika derajat dipakai.

**Batas bab:** Identitas trigonometri tidak diturunkan di sini karena pembuktiannya tuntas di: berkas Trigonometri Buku 04 sampai Buku 07, dan penjepit geometris yang memayunginya disediakan oleh Bab 6 buku ini.

<details>
<summary><strong>A. Limit sinus x per x dari rantai luas dan teorema apit</strong></summary>

**Brief:**
- **Tujuan:** Menurunkan nilai limit sinus x per x di titik nol dengan memasang rantai luas ke dalam teorema apit, sekaligus menegaskan bahwa kesimpulannya berupa limit dua sisi karena fungsinya genap
- **Cakupan:** Susunan penjepit kosinus di kiri dan konstanta satu di kanan, limit kedua ujungnya, penerapan teorema apit pada fungsi tengah, dan perluasan hasilnya ke x negatif lewat kegenapan
- **Kedalaman:** Penurunan dikerjakan sampai nilai limitnya berupa angka pasti, sedangkan pembuktian rantai luas dari perbandingan tiga daerah pada lingkaran tidak diulang di subbab ini
- **Istilah dan definisi:** Bentuk baku pertama adalah pernyataan lim x menuju 0 dari sin x / x = 1 yang hanya sah pada argumen radian dan hanya boleh dipakai bila pembilang serta penyebutnya sama-sama menuju nol
- **Notasi:** penjepitnya cos x < sin x / x < 1 untuk 0 < |x| < π/2; bentuk bakunya ditulis lim sin x / x = 1 ketika x menuju 0; kegenapannya sin(−x)/(−x) = sin x / x
- **Persamaan atau metode:** pertama ambil rantai cos x < sin x / x < 1 yang sah untuk 0 < x < π/2, lalu hitung limit kedua ujungnya yaitu lim cos x = 1 dan lim 1 = 1, kemudian terapkan teorema apit sehingga lim sin x / x = 1 dari arah kanan, selanjutnya pakai kegenapan sin(−x)/(−x) = sin x / x untuk memperluas hasilnya ke arah kiri, dan uji pada x = 0,05 yang memberi 0,99875026 < 0,99958339 < 1
- **Asumsi dan batas:** Seluruh sudut diukur dalam radian karena luas juring x/2 hanya berlaku pada satuan itu, sedangkan penentuan nilai fungsi trigonometri dari lingkaran satuan tidak dibahas di sini karena tuntas di: Buku 01 Bab 15
- **Contoh penerapan:** Contoh pertama memakai penjepit cos x < sin x / x < 1 yang berlaku untuk 0 < x < π/2 dengan x = 0,05 sehingga 0,99875026 < 0,99958339 < 1 dan kedua ujungnya berjarak 0,00124974; contoh kedua memakai x = −0,2 yang berlaku pada wilayah negatif sehingga sin(−0,2)/(−0,2) = 0,99334665 sama persis dengan nilainya di x = 0,2
- **Kesalahan umum:** memakai bentuk baku sinus x per x pada argumen yang tidak menuju nol sehingga hasilnya bukan satu; melupakan bahwa rantai penjepit hanya sah ketika sudutnya dinyatakan dalam radian; menyimpulkan limitnya hanya satu arah padahal kegenapan fungsinya menjamin kedua arah
- **Keterkaitan:** Rantai ketaksamaan yang menjadi sumber penjepitnya diturunkan di Bab 6 buku ini, sedangkan sifat genap dan ganjil yang memperluas limitnya ke arah kiri dijelaskan di Buku 01 Bab 14

</details>

<details>
<summary><strong>B. Limit kosinus dan bentuk selisih satu kurang kosinus</strong></summary>

**Brief:**
- **Tujuan:** Menetapkan nilai limit kosinus di titik nol lalu menurunkan dua bentuk selisih satu kurang kosinus yang sering tampil sebagai pembilang, yaitu yang dibagi x dan yang dibagi x kuadrat
- **Cakupan:** Limit kosinus dari ujung kiri penjepit, pengubahan selisih menjadi kuadrat sinus sudut paruh, pembagian dengan x dan dengan x kuadrat, serta orde kecilnya selisih itu terhadap x
- **Kedalaman:** Kedua bentuk selisih diturunkan sampai nilainya berupa pecahan pasti, sedangkan penaksiran orde yang lebih tinggi tidak disinggung di subbab ini
- **Istilah dan definisi:** Selisih satu kurang kosinus adalah ungkapan 1 − cos x yang menuju nol dari arah positif, dan sebutan orde dua baginya berarti selisih itu sebanding dengan x²/2 ketika x mengecil
- **Notasi:** lim cos x = 1 ketika x menuju 0; identitasnya 1 − cos x = 2 sin²(x/2); kedua bentuknya lim (1 − cos x)/x = 0 dan lim (1 − cos x)/x² = 1/2
- **Persamaan atau metode:** pertama tulis 1 − cos x = 2 sin²(x/2), lalu bagi kedua ruas dengan x² sehingga (1 − cos x)/x² = 2 sin²(x/2)/x², kemudian susun ulang ruas kanannya menjadi setengah dari kuadrat sin(x/2) dibagi (x/2), selanjutnya terapkan bentuk baku pertama pada argumen x/2 yang juga menuju nol dan simpulkan limitnya 1/2, terakhir uji pada x = 0,1 yang memberi (1 − cos 0,1)/0,01 = 0,49958347
- **Asumsi dan batas:** Identitas sudut paruh dipakai sebagai alat yang sudah terbukti kebenarannya, sedangkan penurunan menyeluruh identitas trigonometri tidak dibahas di sini karena tuntas di: berkas Trigonometri buku 04 sampai buku 07
- **Contoh penerapan:** Contoh pertama memakai (1 − cos x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,1 sehingga hasilnya 0,49958347 dan sudah berjarak 0,00041653 dari 1/2; contoh kedua memperkecil masukan menjadi x = 0,02 yang berlaku pada syarat yang sama sehingga hasilnya 0,49998333
- **Kesalahan umum:** membagi selisih satu kurang kosinus dengan x lalu mengharapkan hasilnya setengah padahal bentuk itu menuju nol; mengganti 1 − cos x dengan x²/2 pada masukan yang besar sehingga taksirannya meleset jauh; lupa menuliskan syarat x ≠ 0 pada kedua bentuk selisih itu
- **Keterkaitan:** Bentuk baku pertama yang menjadi bahan penyusunnya ditetapkan di Subbab A di bab ini, sedangkan identitas kerja kalkulus yang memuat sudut paruh dijelaskan di Buku 01 Bab 16

</details>

<details>
<summary><strong>C. Limit tangen dan batas tempatnya terdefinisi</strong></summary>

**Brief:**
- **Tujuan:** Menurunkan nilai limit tangen x per x di titik nol dari dua bentuk yang sudah ada, sekaligus menandai tempat fungsi tangen tidak terdefinisi agar bentuk itu tidak dipakai di luar wilayahnya
- **Cakupan:** Penguraian tangen menjadi hasil bagi sinus dan kosinus, pemakaian bentuk baku pertama bersama limit kosinus, dan pendaftaran titik yang mengeluarkan tangen dari domainnya
- **Kedalaman:** Limitnya diturunkan sampai angka pasti dan wilayah pakainya ditandai, sedangkan perilaku tangen yang membesar tanpa batas di dekat titik luar domainnya tidak ditelaah di subbab ini
- **Istilah dan definisi:** Titik luar domain adalah nilai masukan yang membuat penyebut sebuah hasil bagi lenyap, dan bagi fungsi tangen titik itu berupa π/2 ditambah kelipatan bilangan bulat dari π
- **Notasi:** tan x = sin x / cos x; bentuk bakunya lim tan x / x = 1 ketika x menuju 0; domainnya x ≠ π/2 + kπ dengan k bilangan bulat
- **Persamaan atau metode:** pertama uraikan tan x / x = (sin x / x)(1 / cos x) untuk x ≠ 0 dan cos x ≠ 0, lalu pakai bentuk baku pertama sehingga sin x / x menuju 1, kemudian pakai limit kosinus di titik nol sehingga 1 / cos x juga menuju 1, selanjutnya kalikan kedua hasilnya dan simpulkan limit tangen x per x sama dengan satu, terakhir uji pada x = 0,05 yang memberi sin x / x = 0,99958339 dan 1 / cos x = 1,00125130 sehingga hasil kalinya = 1,00083417
- **Asumsi dan batas:** Fungsi tangen hanya dipakai pada selang yang memuat nol tetapi tidak memuat π/2, sedangkan penentuan domain alami sebuah hasil bagi fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 11
- **Contoh penerapan:** Contoh pertama memakai tan x / x yang berlaku untuk 0 < |x| < π/2 dengan x = 0,05 sehingga tan 0,05 = 0,05004171 dan hasil baginya 1,00083417; contoh kedua mengambil x = 1,57 yang berlaku sangat dekat dengan titik luar domain karena π/2 = 1,57079633 sehingga tan 1,57 = 1255,7656 dan bentuk bakunya jelas tidak berlaku di situ
- **Kesalahan umum:** memakai bentuk baku tangen x per x di dekat π/2 padahal fungsinya membesar tanpa batas di sana; mengurai tangen lalu membaginya dengan kosinus yang sedang bernilai nol; menganggap domain tangen seluruh bilangan real hanya karena sinus dan kosinus terdefinisi di mana-mana
- **Keterkaitan:** Limit kosinus yang menjadi bahan penyusunnya ditetapkan di Subbab B di bab ini, sedangkan nilai fungsi trigonometri yang dibaca dari lingkaran satuan dijelaskan di Buku 01 Bab 15

</details>

<details>
<summary><strong>D. Penyesuaian argumen dan koefisien pada ketiga bentuk baku</strong></summary>

**Brief:**
- **Tujuan:** Melatih penyetelan argumen dan koefisien agar sebuah bentuk yang tampak berbeda dapat dikembalikan ke salah satu dari tiga bentuk baku, termasuk mengenali kegagalannya ketika sudut diukur dalam derajat
- **Cakupan:** Penggantian peubah pada argumen berkelipatan, penyesuaian koefisien pembilang dan penyebut, penerapan pada ketiga bentuk baku, dan perbandingan hasilnya ketika satuan derajat yang dipakai
- **Kedalaman:** Tiga keluarga bentuk berkelipatan dikerjakan sampai nilainya berupa pecahan pasti, sedangkan penurunan syarat sah sebuah penggantian peubah pada limit tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Argumen berkelipatan adalah susunan seperti sin kx atau tan kx dengan k sebuah konstanta, dan penyetelannya berarti mengalikan lalu membagi dengan k agar bentuk bakunya muncul utuh
- **Notasi:** penggantiannya u = kx sehingga u menuju nol ketika x menuju nol; ketiga hasilnya lim sin kx / x = k, lim tan kx / x = k, dan lim (1 − cos kx)/x² = k²/2
- **Persamaan atau metode:** pertama misalkan u = kx sehingga u menuju nol bersama x, lalu tulis sin kx / x = k sin u / u dan simpulkan limitnya k, kemudian terapkan pola yang sama pada tan kx / x = k, selanjutnya untuk (1 − cos kx)/x² keluarkan faktor k² dan peroleh k²/2, terakhir uji sin 3x / (2x) pada x = 0,1 yang memberi 1,47760103 menuju 3/2 = 1,5
- **Asumsi dan batas:** Penggantian peubah pada limit dipakai sebagai alat yang sah tanpa dibuktikan di sini, sedangkan keabsahan limit fungsi komposisi beserta syarat pada fungsi luarnya tidak dibahas di sini karena tuntas di: bab hukum aljabar limit yang didefinisikan pada Bab 11 buku ini
- **Contoh penerapan:** Contoh pertama memakai (1 − cos 4x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,05 sehingga hasilnya 7,97336886 dan menuju 8; contoh kedua memakai sudut dalam derajat yaitu sin x° / x yang berlaku pada satuan derajat dengan x = 0,1 sehingga hasilnya 0,01745328 menuju π/180 = 0,01745329 dan bukan menuju satu
- **Kesalahan umum:** menyetel pembilang tanpa menyetel penyebut sehingga faktor k hilang dari hasil akhir; mengganti peubah lalu lupa bahwa batas pendekatannya ikut berubah; tetap mengharapkan nilai satu ketika sudutnya dinyatakan dalam derajat padahal hasilnya π/180
- **Keterkaitan:** Bentuk tak tentu trigonometri yang memakai ketiga hasil ini dikerjakan di Bab 5 buku ini, sedangkan penguraian sebuah fungsi menjadi komposisi dua fungsi yang lebih sederhana dijelaskan di Buku 01 Bab 13

</details>

<details>
<summary><strong>E. Kasus batas: fungsi sinc dan nilai yang harus didefinisikan ulang</strong></summary>

**Brief:**
- **Tujuan:** Menelaah fungsi sinc yang tidak memiliki nilai di titik nol walaupun limitnya ada, lalu menetapkan nilai pengganti yang menutup lubang pada kurva fungsi itu
- **Cakupan:** Bentuk tak tentu pada fungsi sinc, nilai limit yang menjadi calon pengganti, galat antara nilai fungsi dan nilai pengganti itu, serta letak nol-nol fungsi sinc yang lain
- **Kedalaman:** Penelaahan berhenti pada penetapan satu nilai pengganti di titik nol, sedangkan penggolongan kecacatan kurva secara menyeluruh tidak dikerjakan di subbab ini
- **Istilah dan definisi:** Fungsi sinc adalah hasil bagi sin x / x yang domain aslinya menyingkirkan nol, dan nilai yang harus didefinisikan ulang adalah nilai di titik itu yang dipilih sama dengan limitnya
- **Notasi:** sinc(x) = sin x / x untuk x ≠ 0; bentuk tak tentunya di titik nol berupa sin 0 dibagi 0; nilai pengganti yang dipilih sinc(0) = 1; nol-nolnya di x = ±π dan x = ±2π
- **Persamaan atau metode:** pertama periksa sinc(0) yang memberi sin 0 dibagi 0 sehingga tidak terdefinisi, lalu hitung limitnya memakai bentuk baku pertama dan peroleh 1, kemudian tetapkan sinc(0) = 1 sebagai nilai pengganti, selanjutnya ukur galatnya pada x = 0,2 yang memberi 1 − 0,99334665 = 0,00665335, dan simpulkan galat itu mengecil menjadi 0,00006667 ketika x = 0,02
- **Asumsi dan batas:** Fungsi sinc hanya ditelaah dalam bentuk tidak ternormalisasi di sekitar titik nol, sedangkan penggolongan diskontinuitas terhapuskan beserta cara pengisian lubangnya tidak dibahas di sini karena tuntas di: bab kekontinuan satu titik yang didefinisikan pada Bab 9 buku ini
- **Contoh penerapan:** Contoh pertama memakai sinc(x) yang berlaku untuk x ≠ 0 dengan x = 0,02 sehingga nilainya 0,99993333 dan hanya berbeda 0,00006667 dari nilai pengganti; contoh kedua mengambil x = π yang berlaku pada nol pertama fungsi dengan sin π = 0 sehingga sinc(π) = 0 padahal π = 3,14159265 bukan titik lubang
- **Kesalahan umum:** menyebut sinc(0) = 1 sebagai nilai asli fungsi padahal nilai itu hasil sebuah penetapan ulang; mengira lubang di titik nol membuat limit fungsi sinc tidak ada; menyamakan fungsi sinc dengan fungsi sinus sehingga nol-nolnya dianggap berada di tempat yang sama
- **Keterkaitan:** Nilai pengganti di titik nol seluruhnya bergantung pada bentuk baku yang diturunkan di Subbab A di bab ini, sedangkan titik lubang terhapuskan pada fungsi rasional sebagai pembanding aljabarnya dijelaskan di Buku 01 Bab 21

</details>

</details>

</details>

---

