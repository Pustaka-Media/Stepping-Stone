<h1>Limit dan Kekontinuan</h1>

<p><strong>Catatan:</strong> Batas: konsep limit dan kekontinuan tingkat kalkulus lewat grafik, tabel, dan teorema dasar, tanpa bukti epsilon-delta; bukti formal menjadi milik Buku 39, turunan dan integral menjadi milik Buku 04 dan 09.</p>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Daftar bab Buku 03: Bab 1 Pengertian limit sebagai pendekatan terukur; Bab 2 Definisi epsilon-delta dan urutan kuantornya; Bab 3 Limit satu sisi dan syarat keterbatasan limit; Bab 4 Teknik pembuktian limit dan penolakannya; Bab 5 Bentuk tak tentu 0/0 dan pembatalan faktor sekutu; Bab 6 Teorema apit dan batas geometris; Bab 7 Limit trigonometri khusus dan syarat radian; Bab 8 Teorema nilai antara dan keberadaan akar; Bab 9 Kekontinuan satu titik dan klasifikasi diskontinuitas; Bab 10 Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak; Bab 11 Hukum aljabar limit dan limit komposisi; Bab 12 Perilaku tak hingga dua arah; Bab 13 Kekontinuan hasil operasi dan fungsi elementer; Bab 14 Kriteria keberadaan limit melalui kemonotonan; Bab 15 Bentuk berulang, bersarang, dan rekursif; Bab 16 Teorema nilai ekstrem dan kekontinuan seragam; Bab 17 Sintesis: memilih alat dan menilai klaim limit; Bab 18 Peta Alat Limit dan Latihan Terpadu Kekontinuan. Ke-18 bab itu seluruhnya menjadi cakupan buku ini, dan tiap bab menyatakan batasnya pada paragraf Catatan.</p>

<details>
<summary><h2>Bab 1: Pengertian limit sebagai pendekatan terukur</h2></summary>

<p><strong>Catatan:</strong> Gagasan limit dimasuki lewat angka dan gambar lebih dulu, yaitu kemiringan sekan, tabel nilai dari dua arah, dan pembacaan kecenderungan nilai fungsi di sekitar sebuah titik, sebelum notasi epsilon-delta dipakai, dan pembaca dapat menuliskan dugaan limit sebuah fungsi di satu titik beserta alasan numeriknya, memisahkan nilai fungsi di titik dari nilai yang didekati di sekitarnya, dan memperkirakan nilai itu pada titik yang tidak termasuk domain, dan Definisi epsilon-delta dan urutan kuantor belum dipakai di bab ini. Tanpa definisi epsilon-delta dan urutan kuantor; ketelitian gagasan ini didefinisikan pada Bab 2 buku ini, dan domain alami bentuk aljabar milik Buku 01 Bab 11.</p>

  <details>
  <summary><h3>A. Kemiringan sekan sebagai sumber angka gagasan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menumbuhkan gagasan limit dari kebutuhan mengukur kemiringan garis singgung kurva y = x² di titik (2; 4) ketika garis sekan diputar mendekati titik singgung itu</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan sekan antara dua titik pada kurva</li>
    <li>Penyederhanaan hasil bagi selisihnya</li>
    <li>Pembacaan kecenderungan nilai saat titik kedua bergeser menuju titik pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Garis sekan adalah garis yang memotong kurva di dua titik berbeda, dan kemiringan garis singgung di satu titik adalah nilai yang didekati kemiringan sekan ketika titik kedua bergerak menuju titik pertama tanpa pernah berimpit. m(x) menyatakan kemiringan sekan dari (2; 4) ke (x; x²), h menyatakan selisih x − 2, dan tanda x → 2 dibaca x mendekati 2 serta bukan x sama dengan 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>M(x) = (x² − 4)/(x − 2) = ((x − 2)(x + 2))/(x − 2) = x + 2 selama x ≠ 2, lalu substitusikan x = 1,9 yang memberi m = 3,9, kemudian x = 1,99 yang memberi m = 3,99, selanjutnya x = 1,999 yang memberi m = 3,999 sehingga m mendekati 4 = 2 + 2</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai sekan dari (2; 4) ke (1,9; 3,61) yang memberi kemiringan 3,9 dan berlaku untuk setiap x ≠ 2, sedangkan contoh kedua memakai sekan ke (2,01; 4,0401) yang memberi kemiringan 4,01 lalu ke (2,1; 4,41) yang memberi 4,1. Latihan: tentukan kemiringan sekan y = x² dari (2, 4) ke titik x = 2,5 dan ke titik x = 2,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kecenderungan numerik dari tabel kemiringan sekan, sedangkan uji keabsahannya memakai definisi formal yang didefinisikan pada Bab 2 buku ini. Kurva yang dipakai adalah y = x² dengan domain seluruh bilangan real, sedangkan kemiringan garis singgung sebagai objek turunan tidak dibahas di sini karena tuntas di: Buku 01 Bab 23 pada penyederhanaan hasil bagi beda hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B di bab ini memisahkan nilai di titik dari nilai di sekitar titik, sedangkan penyusunan hasil bagi beda hingga untuk fungsi umum dikerjakan di Buku 01 Bab 23. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 gagasan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan (x² − 4)/(x − 2) menjadi x + 2 lalu menyebut kedua fungsi identik padahal domainnya berbeda; membagi dengan x − 2 tanpa menuliskan syarat x ≠ 2; membaca kemiringan sekan tepat di x = 2 sebagai nilai yang terdefinisi</p>

  </details>

  <details>
  <summary><h3>B. Nilai fungsi di titik dan nilai yang didekati di sekitar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tiga keadaan yang sering tercampur, yaitu nilai f(a), nilai yang didekati f(x) ketika x menuju a, dan ada tidaknya hubungan wajib antara keduanya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi tepat di titik</li>
    <li>Evaluasi di titik sekitar dari dua arah</li>
    <li>Kesimpulan bahwa keberadaan limit tidak menuntut fungsi terdefinisi di titik tersebut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai di titik adalah f(a), yaitu keluaran fungsi ketika masukannya tepat a, sedangkan nilai di sekitar titik adalah kumpulan keluaran f(x) untuk x yang dekat ke a tetapi x ≠ a. f(a) dipakai untuk nilai di titik, f(x) dengan x → a untuk nilai sekitar, dan g(x) = (x² − 4)/(x − 2) sebagai contoh fungsi yang tidak memiliki g(2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>F(x) = 2x + 3 memberi f(1) = 5 dan f(1,04) = 5,08 dengan selisih 0,08, sedangkan g(x) = (x² − 4)/(x − 2) tidak memuat g(2) tetapi g(1,99) = 3,99 dan g(2,01) = 4,01, lalu bandingkan keduanya dan simpulkan nilai sekitar g mendekati 4 = 2 + 2</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = 2x + 3 yang berlaku untuk setiap x real dengan f(0,96) = 4,92 dan f(1,04) = 5,08, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,9) = 3,9 dan g(2,1) = 4,1. Latihan: tentukan nilai f(2) dan nilai yang didekati f(x) di sekitar 2 bila f(x) = (x² − 4)/(x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai dua fungsi pembanding yang seluruh angkanya dihitung langsung dari tabel, sedangkan penamaan resmi keadaan ketika nilai di titik berbeda dari nilai sekitar tidak diberikan di subbab ini. Kedua fungsi pembanding dipakai pada domain alaminya masing-masing, sedangkan cara menentukan domain alami dari penyebut dan akar tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada pemetaan dan domain alami.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menyiapkan objek sekan sebagai sumber angkanya, sedangkan perbedaan notasi f(a) dari peubah bebas x dijelaskan di Buku 01 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 gagasan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan limit dengan nilai fungsi tanpa memeriksa lebih dulu apakah f(a) benar-benar ada; menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi; memakai nilai dari satu sisi saja lalu menyebutnya nilai sekitar titik</p>

  </details>

  <details>
  <summary><h3>C. Dugaan limit dari tabel dua arah dan dari bacaan kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembacaan kecenderungan nilai fungsi dari tabel angka dua arah dan dari bentuk kurva, lalu menuliskan dugaan limit beserta alasan numerik yang mendukungnya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan tabel nilai dari kiri dan kanan</li>
    <li>Pemilihan titik uji yang makin rapat</li>
    <li>Pembacaan kurva di sekitar titik</li>
    <li>Pengenalan dugaan keliru akibat tabel yang terlalu jarang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel dua arah adalah daftar nilai f(x) untuk x yang jaraknya mengecil ke a dari kiri dan dari kanan, sedangkan dugaan limit adalah nilai yang tampak dituju oleh kedua lajur tabel itu. Lajur kiri ditulis x → a⁻ dengan x < a, lajur kanan ditulis x → a⁺ dengan x > a, dan nilai dugaan ditulis L ≈ angka yang terbaca pada tabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun lajur kiri, lalu susun lajur kanan, kemudian bandingkan kedua ujungnya; untuk sin x / x berlaku x = 0,1 memberi 0,99833417 dan x = 0,01 memberi 0,99998333 serta x = 0,001 memberi 0,99999983 sehingga dugaannya L = 1</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai sin x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,1 memberi 0,99833417 dan x = 0,0001 memberi 1,00000000, sedangkan contoh kedua memakai 1/x yang berlaku untuk x > 0 dengan x = 10 memberi 0,1 dan x = 1000 memberi 0,001. Latihan: susun tabel nilai f(x) = x/(x + 1) pada x = 0,9; 0,99; 1,01; dan 1,1 lalu sebut dugaan limitnya di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Dugaan dari tabel diperlakukan sebagai dugaan dan bukan kesimpulan akhir, sehingga setiap angka yang muncul diminta untuk ditandai agar dapat diuji ulang pada bagian lain buku ini. Seluruh sudut dihitung dalam radian dan bukan derajat, sedangkan pengujian dugaan sketsa kurva memakai nilai uji tidak dibahas di sini karena tuntas di: Buku 01 Bab 20 pada perilaku grafik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B di bab ini menyediakan pemisahan nilai di titik dan nilai sekitar, sedangkan lukisan kurva dari akar dan perilaku ujungnya dibahas di Buku 01 Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 gagasan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik uji yang terlalu jarang sehingga tabel menyembunyikan lonjakan nilai fungsi; membaca grafik dengan skala sumbu yang tidak sama lalu menyimpulkan limit dari kesan visual semata; menuliskan dugaan sebagai kepastian tanpa tanda perkiraan</p>

  </details>

  <details>
  <summary><h3>D. Fungsi tanpa nilai di titik dan syarat domain hasil penyederhanaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa ketiadaan nilai fungsi di satu titik tidak menghalangi keberadaan limit, sekaligus melatih penulisan syarat domain setiap kali sebuah bentuk disederhanakan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk pecahan dengan faktor sekutu</li>
    <li>Pembatalan faktor yang menuntut syarat tambahan</li>
    <li>Penulisan ulang fungsi sederhana beserta domain barunya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor sekutu adalah faktor yang sama pada pembilang dan penyebut, dan titik yang membuat faktor sekutu bernilai nol adalah titik tempat fungsi asal tidak terdefinisi walaupun bentuk sederhananya terdefinisi. g(x) = (x² − x − 6)/(x − 3) dengan syarat x ≠ 3, bentuk sederhananya ditulis g*(x) = x + 2, dan tanda ≠ dipakai agar syarat domain tetap terlihat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan pembilang menjadi (x − 3)(x + 2), lalu batalkan faktor (x − 3) dengan syarat x ≠ 3, kemudian tulis g*(x) = x + 2, selanjutnya substitusikan x = 2,9 yang memberi 4,9 dan x = 3,1 yang memberi 5,1 sehingga nilai sekitarnya menuju 5 = 3 + 2</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1, sedangkan contoh kedua memakai h(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan h(1,999) = 3,999 dan h(2,001) = 4,001. Latihan: tentukan dugaan limit f(x) = (√x − 2)/(x − 4) di x = 4 memakai tabel dari kiri dan kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatalan faktor dilakukan secara aljabar penuh dengan syarat domain dituliskan eksplisit, sedangkan penamaan resmi titik lubang sebagai salah satu jenis keterputusan tidak diberikan di subbab ini. Fungsi yang dipakai berbentuk pecahan polinomial dengan koefisien konstanta, sedangkan koordinat lubang dan bedanya dari penyebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C di bab ini melatih pembacaan tabel nilainya, sedangkan penentuan domain keabsahan sebuah pecahan aljabar dijelaskan di Buku 01 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 gagasan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan faktor sekutu tanpa menuliskan syarat x ≠ 3 sehingga domain fungsi melebar; menyatakan g(3) = 5 padahal g tidak terdefinisi di titik itu; menyamakan fungsi asal dengan bentuk sederhananya sebagai dua objek yang identik</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua fungsi berbeda rumus dengan limit yang sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji pemahaman bahwa limit hanya merekam perilaku sekitar titik dengan membandingkan dua fungsi yang berbeda rumus dan berbeda nilai di titik tetapi berbagi limit yang sama</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua fungsi pembanding di sekitar x = 2</li>
    <li>Perhitungan nilai keduanya tepat di titik itu</li>
    <li>Tabel nilai sekitar yang memperlihatkan kesamaan nilai limit dua fungsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit bersama adalah nilai L yang dituju oleh dua fungsi berbeda ketika x mendekati titik yang sama, dan kesamaan limit tidak menyiratkan kesamaan fungsi maupun kesamaan nilai di titik. f(x) = x + 2 dengan domain seluruh bilangan real, g(x) = (x² − 4)/(x − 2) dengan domain x ≠ 2, dan keduanya dibandingkan di sekitar a = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f(2) = 4, lalu perhatikan bahwa g(2) tidak ada, kemudian bandingkan nilai sekitarnya yaitu g(1,9) = 3,9 sama dengan f(1,9) = 3,9 dan g(2,1) = 4,1 sama dengan f(2,1) = 4,1, selanjutnya perkirakan kedua fungsi menuju 4 = f(2)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = x + 2 yang berlaku untuk semua x real dengan f(2) = 4 dan f(1,99) = 3,99, sedangkan contoh kedua memakai g(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan g(1,99) = 3,99 lalu g(2,01) = 4,01. Latihan: tentukan tabel nilai f(x) = x² di x = 1,9; 1,99; 2,1; dan 2,01, lalu jelaskan mengapa tabel itu tidak menunjukkan perilaku dekat 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan dilakukan pada tingkat nilai dan tabel dan bukan pada tingkat pembuktian, sehingga pembaca diminta memperkirakan sendiri bahwa rumus berbeda tidak menghalangi limit yang sama. Kedua fungsi dibandingkan hanya di sekitar x = 2, sedangkan fungsi sepotong yang nilainya diatur berbeda pada tiap wilayah tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D di bab ini menyiapkan kasus fungsi tanpa nilai di titik, sedangkan evaluasi tepat di titik percabangan sebuah fungsi sepotong dibahas di Buku 01 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.2 gagasan limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua fungsi identik hanya karena limit keduanya sama di satu titik; memasukkan g(2) ke dalam tabel padahal nilai itu tidak terdefinisi; memakai kesamaan limit sebagai bukti kesamaan nilai di titik</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Definisi epsilon-delta dan urutan kuantornya</h2></summary>

<p><strong>Catatan:</strong> Kalimat limit formal dibaca sebagai urutan pilihan, yaitu epsilon diajukan lebih dulu, delta menjadi jawabannya, dan delta tidak boleh bergantung pada peubah masukan, dan pembaca mampu menerjemahkan pertidaksamaan bernilai mutlak menjadi selang buka dan pita nilai, menemukan rumus delta untuk fungsi linear dan kuadratik, serta menulis bukti yang berlaku untuk setiap epsilon sekaligus, dan konstruksi bilangan real dan sifat kelengkapannya tidak diulang di sini.</p>

  <details>
  <summary><h3>A. Urutan kuantor dan larangan delta bergantung pada x</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membongkar kalimat definisi limit menjadi urutan kuantornya agar pembaca tahu mana yang dipilih lebih dulu dan mana yang tidak boleh bergantung pada pilihan tersebut</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan untuk-setiap dan terdapat</li>
    <li>Peran epsilon sebagai penantang</li>
    <li>Peran delta sebagai jawaban</li>
    <li>Larangan delta bergantung pada x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Epsilon adalah bilangan positif sebarang yang menantang ketelitian, delta adalah bilangan positif jawaban yang menjamin tantangan itu terpenuhi, dan ketaktergantungan berarti satu delta bekerja untuk semua x di lingkungannya. ε > 0 dan δ > 0, kalimatnya dibaca untuk setiap ε > 0 terdapat δ > 0 sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis tantangan ε > 0, lalu nyatakan jawaban δ > 0 sebagai fungsi epsilon, kemudian uji implikasi 0 < |x − a| < δ maka |f(x) − L| < ε untuk f(x) = 2x + 3, selanjutnya periksa bahwa δ = ε/2 tidak memuat x, dan simpulkan urutan kuantornya sah</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan L = 5 yang berlaku untuk semua x real sehingga tantangan ε = 0,1 dijawab δ = 0,05; contoh kedua memakai g(x) = x² di a = 2 dengan L = 4 yang berlaku untuk x pada selang [1; 3] sehingga ε = 0,1 dijawab δ = 0,02. Latihan: tuliskan bentuk epsilon-delta untuk membuktikan lim x→3 (2x + 1) = 7 dan tentukan delta untuk epsilon = 0,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalimat kuantor dibaca kata per kata lalu diterjemahkan ke bahasa jarak, sedangkan keabsahan logis yang bersandar pada sifat kelengkapan bilangan real tidak diturunkan di subbab ini. Fungsi yang diuji bernilai real dengan domain memuat lingkungan a kecuali mungkin a sendiri, sedangkan aksioma kelengkapan dan konstruksi bilangan real tidak dibahas di sini karena tuntas di: Buku 39 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Bab 1 buku ini menyiapkan intuisi pendekatannya, sedangkan tafsir |x − a| sebagai jarak dua titik pada garis bilangan dijelaskan di Buku 01 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih δ yang masih memuat x sehingga tidak lagi menjadi satu bilangan tetap; menukar urutan kuantor dengan menetapkan δ lebih dulu sebelum ε datang; menuliskan |x − a| < δ tanpa syarat 0 < |x − a| sehingga titik a sendiri ikut teruji</p>

  </details>

  <details>
  <summary><h3>B. Lingkungan dan pita nilai sebagai terjemahan geometris nilai mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pertidaksamaan bersimbol nilai mutlak menjadi lingkungan berbentuk selang buka di sekitar titik, agar batas delta dapat dibaca langsung sebagai lebar selang</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk |x − a| < δ sebagai selang buka pada sumbu masukan</li>
    <li>Bentuk |f(x) − L| < ε sebagai pita pada sumbu nilai</li>
    <li>Penerjemahan dua arah antara simbol dan selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkungan delta dari a adalah selang buka (a − δ; a + δ) tanpa titik a itu sendiri, dan pita epsilon dari L adalah selang buka (L − ε; L + ε) pada sumbu nilai fungsi. 0 < |x − a| < δ setara dengan a − δ < x < a + δ dan x ≠ a, sedangkan |f(x) − L| < ε setara dengan L − ε < f(x) < L + ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uraikan |x − a| < δ menjadi −δ < x − a < δ, lalu tambahkan a pada ketiga ruas sehingga a − δ < x < a + δ, kemudian sisihkan x = a karena syarat 0 < |x − a|, selanjutnya uji ujung selang dengan δ = 0,05 di a = 1 yang memberi (0,95; 1,05)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai δ = 0,05 di sekitar a = 1 yang memberi selang (0,95; 1,05) dan berlaku untuk x ≠ 1, sedangkan contoh kedua memakai ε = 0,1 di sekitar L = 5 yang memberi pita (4,9; 5,1) dan berlaku untuk nilai f(x) = 2x + 3 pada selang itu. Latihan: tentukan delta terbesar yang memenuhi |(3x − 2) − 4| < 0,3 bila 0 < |x − 2| < delta.</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap pertidaksamaan ditulis ulang sebagai selang dengan ujung yang eksplisit, sedangkan penyelesaian pertidaksamaan nilai mutlak bentuk umum tidak diulang karena sudah menjadi bekal prasyarat. Selang ditulis dengan pemisah titik koma agar tidak bentrok dengan koma desimal, sedangkan bentuk |ax + b| > c beserta penyelesaiannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menetapkan urutan kuantornya, sedangkan konversi sebuah pertidaksamaan ke notasi interval dikerjakan di Buku 01 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan lingkungan delta sebagai selang tutup sehingga titik a ikut terhitung di dalamnya; lupa mengeluarkan x = a padahal definisi memakai syarat 0 < |x − a|; menggambar pita epsilon pada sumbu masukan dan bukan pada sumbu nilai fungsi</p>

  </details>

  <details>
  <summary><h3>C. Delta sebagai fungsi epsilon pada dua keluarga fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pencarian delta sebagai fungsi dari epsilon untuk dua keluarga fungsi, yaitu fungsi linear yang langsung terpecahkan dan fungsi kuadratik yang menuntut pembatasan awal</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi linear dengan delta berbanding lurus pada epsilon</li>
    <li>Fungsi kuadratik dengan delta berupa minimum dari dua syarat</li>
    <li>Alasan mengapa pembatasan awal diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta eksplisit adalah rumus δ yang hanya memuat ε beserta konstanta, dan pembatasan awal adalah syarat tambahan seperti δ ≤ 1 yang membuat taksiran koefisien menjadi tetap. f(x) = 2x + 3 dengan a = 1 dan L = 5, g(x) = x² dengan a = 2 dan L = 4, serta δ = min(1; ε/5) yang memakai fungsi minimum dua argumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f(x) = 2x + 3 tulis |f(x) − 5| = |2x − 2| = 2|x − 1|, lalu pilih δ = ε/2 sehingga 2|x − 1| < 2δ = ε; untuk g(x) = x² batasi δ ≤ 1 agar |x + 2| ≤ 5, kemudian |x² − 4| = |x + 2||x − 2| ≤ 5|x − 2|, selanjutnya pilih δ = min(1; ε/5)</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = 2x + 3 di a = 1 dengan ε = 0,1 yang memberi δ = 0,05 serta berlaku untuk semua x real sehingga x = 1,04 menghasilkan f = 5,08 dengan selisih 0,08; contoh kedua memakai g(x) = x² di a = 2 dengan ε = 0,1 yang memberi δ = 0,02 serta berlaku untuk x pada selang [1; 3] sehingga x = 2,019 menghasilkan 4,076361. Latihan: susun bukti epsilon-delta untuk lim x→1 (5x − 3) = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Delta dinyatakan secara eksplisit lalu diuji numerik pada satu nilai epsilon, sedangkan pencarian delta untuk fungsi tak rasional dan fungsi trigonometri tidak dikerjakan di subbab ini. Fungsi yang diuji memiliki koefisien konstanta pada lingkungan titik, sedangkan pencarian delta untuk fungsi berbentuk akar tidak dibahas di sini karena tuntas di: bab teknik pembuktian limit yang didefinisikan pada Bab 4 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B di bab ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan penyederhanaan |2x − 2| menjadi 2|x − 1| memakai sifat nilai mutlak dari Buku 01 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih δ = ε/5 untuk fungsi kuadratik tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 tidak sah; menghitung δ tanpa pernah menguji ulang implikasinya pada nilai konkret; menulis δ sebagai fungsi dari x padahal justru hal itu dilarang</p>

  </details>

  <details>
  <summary><h3>D. Menyusun bukti yang berlaku untuk setiap epsilon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur pembuktian yang berlaku untuk setiap epsilon sekaligus dan bukan memeriksa beberapa epsilon tertentu saja, sehingga klaim limit memiliki dasar yang umum</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi kerja mundur dari kesimpulan ke syarat</li>
    <li>Pemilihan delta dalam bentuk rumus</li>
    <li>Penulisan pembuktian sebagai paragraf deduktif yang runtut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerja mundur adalah memulai dari target |f(x) − L| < ε lalu mencari syarat pada |x − a| yang menjaminnya, dan bukti umum adalah argumen yang berlaku untuk setiap ε > 0 tanpa pengecualian. Target ditulis |f(x) − L| < ε, syaratnya ditulis 0 < |x − a| < δ, dan pernyataan akhirnya ditulis δ = φ(ε) untuk menegaskan delta sebagai fungsi epsilon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis target |2x + 3 − 5| < ε, lalu sederhanakan menjadi 2|x − 1| < ε, kemudian bagilah kedua ruas dengan 2 sehingga |x − 1| < ε/2, selanjutnya nyatakan δ = ε/2 = 0,05 saat ε = 0,1, dan simpulkan pilihan itu menjamin target untuk setiap ε > 0 karena pertidaksamaan ketat pada |x − 1| yang menahan ketatnya kesimpulan</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama adalah bukti limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk setiap ε > 0 dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05; contoh kedua adalah bukti limit g(x) = 1/x menuju 1 di a = 1 yang berlaku untuk x pada selang (0,5; 1,5) dengan δ = min(0,5; ε/2) sehingga ε = 0,2 memberi δ = 0,1 dan x = 1,09 menghasilkan 0,917431. Latihan: tentukan delta untuk membuktikan lim x→2 x² = 4 dengan epsilon = 0,05 memakai batas |x + 2| ≤ 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ditulis lengkap untuk dua fungsi elementer, sedangkan pembuktian yang memerlukan sifat kelengkapan atau supremum tidak dikerjakan di subbab ini. Fungsi yang dibuktikan memiliki taksiran aljabar yang dapat dinyatakan tanpa sifat kelengkapan, sedangkan pemakaian supremum dan barisan Cauchy tidak dibahas di sini karena tuntas di: Buku 39 Bab 1 dan Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C di bab ini menyediakan rumus delta untuk dua keluarga fungsi, sedangkan hasil bagi beda hingga sebagai objek yang kelak dibuktikan limitnya muncul di Buku 01 Bab 23. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji tiga nilai epsilon lalu menyebutnya bukti padahal epsilon bersifat sebarang; menuliskan delta sebelum menuliskan target sehingga alur pembuktiannya terbalik; meninggalkan syarat 0 < |x − a| pada kalimat akhir pembuktian</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: epsilon tunggal yang membuktikan terlalu sedikit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan bahwa keberhasilan pada satu epsilon tidak membuktikan apa pun, memakai fungsi yang lolos pada epsilon longgar tetapi gagal pada epsilon yang ketat</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu kandidat delta yang tampak bekerja</li>
    <li>Pengujian ulang pada epsilon yang lebih kecil</li>
    <li>Perbaikan delta agar berlaku umum untuk setiap epsilon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Delta tak sah adalah pilihan δ yang memenuhi target untuk satu ε tertentu tetapi tidak untuk ε yang lebih kecil, dan kegagalan semacam ini menandakan δ masih dirumuskan secara keliru. Kandidatnya ditulis δ₀ = 0,05, epsilon longgar ditulis ε₁ = 0,1, epsilon ketat ditulis ε₂ = 0,01, dan fungsi ujinya adalah g(x) = x² di a = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uji δ₀ = 0,05 pada ε₁ = 0,1 untuk g(x) = x² di a = 2, lalu periksa x = 2,049 yang memberi 4,198401 dengan selisih 0,198401 > 0,1 sehingga gagal, kemudian perbaiki dengan δ = min(1; ε/5) yang pada ε₂ = 0,01 memberi δ = 0,002, selanjutnya tegaskan jaminannya seragam karena |x² − 4| = |x − 2||x + 2| < δ(4 + δ) sehingga batas atasnya 4δ + δ² = 0,008004 < 0,01 untuk setiap x dengan |x − 2| < δ, dan simpulkan hanya delta yang dirumuskan dari epsilon yang sah</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai δ₀ = 0,05 pada g(x) = x² di a = 2 dengan ε₁ = 0,1 yang gagal karena x = 2,049 memberi selisih 0,198401 dan berlaku untuk x pada selang [1; 3]; contoh kedua memakai δ = 0,002 pada ε₂ = 0,01 untuk memeriksa klaim bahwa delta itu memenuhi untuk setiap x dengan |x − 2| < δ, karena batas seragam 4δ + δ² = 0,008004 < 0,01 tidak tercapai pada selang terbuka sehingga x = 2,00195 dipakai sebagai saksi dekat ujung dengan |x − 2| = 0,00195 yang memberi 4,0078038025 dan selisih 0,0078038, berlaku pada selang yang sama. Latihan: jelaskan mengapa memilih delta = epsilon/2 gagal membuktikan lim x→0 1/x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Kegagalan ditunjukkan dengan angka eksplisit dan bukan dengan argumen abstrak, sedangkan penyusunan taksonomi jenis kegagalan pembuktian tidak dilakukan di subbab ini. Fungsi uji adalah g(x) = x² pada lingkungan a = 2 dengan pembatasan δ ≤ 1, sedangkan kegagalan pada fungsi yang tidak kontinu di titik percabangan tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada evaluasi tepat di titik percabangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D di bab ini menuntut bukti yang berlaku umum, sedangkan identitas |x² − 4| = |x + 2||x − 2| yang dipakai di sini berasal dari Buku 01 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 definisi epsilon-delta.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu contoh epsilon yang berhasil sebagai bukti untuk semua epsilon; memperbesar delta agar tampak mencakup lebih banyak x tanpa memeriksa ulang targetnya; menyalahkan fungsi yang diuji padahal yang keliru adalah pilihan deltanya</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Limit satu sisi dan syarat keterbatasan limit</h2></summary>

<p><strong>Catatan:</strong> Pendekatan ke sebuah titik dibelah menjadi wilayah kiri dan wilayah kanan pada selang buka yang tidak memuat titik itu sendiri, lalu syarat bahwa kedua sisi harus tersedia dan bernilai sama ditetapkan sebagai penentu keberadaan limit, dan pembaca dapat menuliskan limit kiri dan limit kanan dengan notasinya, memutuskan keberadaan limit dua sisi dari keduanya, dan menangani titik ujung domain yang hanya dapat didekati dari satu arah, dan titik ujung diperlakukan sebagai batas wilayah dan bukan sebagai kasus khusus limit. Titik ujung domain diperlakukan sebagai batas wilayah; penggolongan kecacatan kurva didefinisikan pada Bab 9 buku ini, dan fungsi bertingkat milik Buku 01 Bab 18.</p>

  <details>
  <summary><h3>A. Lingkungan titik yang berlubang dan pembelahannya menjadi dua wilayah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa pendekatan ke satu titik berlangsung di dalam selang buka yang tidak memuat titik itu sendiri, terpisah menjadi wilayah kiri dan wilayah kanan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan selang buka kiri dan kanan dari sebuah delta</li>
    <li>Penggabungan keduanya sebagai lingkungan titik yang berlubang</li>
    <li>Pembacaan domain fungsi pada tiap wilayah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang buka kiri dari a adalah himpunan x dengan a − δ < x < a, selang buka kanannya adalah himpunan x dengan a < x < a + δ, dan gabungan keduanya disebut lingkungan berlubang dari a. (a − δ; a) untuk wilayah kiri, (a; a + δ) untuk wilayah kanan, dan (a − δ; a + δ) tanpa titik a untuk lingkungan berlubangnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan a = 2 dan δ = 0,1, lalu tulis selang kiri (1,9; 2) dan selang kanan (2; 2,1), kemudian perkecil δ menjadi 0,05 sehingga selangnya menyempit menjadi (1,95; 2) dan (2; 2,05), selanjutnya uji bahwa titik a = 2 sendiri tidak pernah termuat</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai a = 2 dengan δ = 0,1 yang berlaku untuk setiap x pada (1,9; 2) dan (2; 2,1), sedangkan contoh kedua memakai a = 2 dengan δ = 0,05 yang berlaku untuk x pada (1,95; 2) dan (2; 2,05) sehingga lebar totalnya menyusut dari 0,2 menjadi 0,1. Latihan: tentukan lim x→2⁻ dan lim x→2⁺ dari f(x) = x + 1 untuk x < 2 dan f(x) = 3x − 3 untuk x ≥ 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Selang dinyatakan dengan ujung numerik eksplisit lalu digambarkan sebagai garis bilangan, sedangkan penyelesaian pertidaksamaan yang menghasilkan selang itu tidak diulang di subbab ini. Selang memakai pemisah titik koma agar koma desimal tetap terbaca, sedangkan penyelesaian bentuk |ax + b| < c tidak dibahas di sini karena tuntas di: Buku 01 Bab 2 pada pertidaksamaan nilai mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Bab 2 buku ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan analisis tanda untuk menentukan wilayah positif dan negatif dikerjakan di Buku 01 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit satu sisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan selang pendekatan sebagai selang tutup sehingga titik a ikut menjadi anggota wilayah; memakai δ yang sama untuk kedua sisi padahal domain fungsi hanya tersedia di satu sisi; menggambar lingkungan berlubang tanpa menandai titik yang dikeluarkan</p>

  </details>

  <details>
  <summary><h3>B. Definisi limit kiri dan limit kanan beserta notasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan definisi limit kiri dan limit kanan sebagai pembatasan definisi epsilon-delta pada satu wilayah saja, beserta notasi superskrip yang membedakannya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk x → a⁻ dan x → a⁺</li>
    <li>Syarat delta yang hanya berlaku pada satu sisi</li>
    <li>Contoh fungsi yang kedua sisinya ada tetapi berbeda nilainya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit kiri adalah nilai L yang didekati f(x) ketika x menuju a dari arah x < a, dan limit kanan adalah nilai yang didekati ketika x menuju a dari arah x > a. lim x → a⁻ f(x) = L⁻ untuk limit kiri dan lim x → a⁺ f(x) = L⁺ untuk limit kanan, dengan fungsi lantai ditulis ⌊x⌋.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ⌊x⌋ di a = 1 tulis pendekatan kiri x = 0,99 yang memberi ⌊0,99⌋ = 0, lalu pendekatan kanan x = 1,01 yang memberi ⌊1,01⌋ = 1, kemudian nyatakan L⁻ = 0 dan L⁺ = 1, selanjutnya simpulkan kedua limit satu sisinya ada walaupun nilainya berbeda</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan ⌊0,99⌋ = 0 lalu ⌊1,01⌋ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi 100 dan x = −0,01 memberi −100. Latihan: tentukan limit kiri dan kanan f(x) = |x − 3|/(x − 3) di x = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi dituliskan lengkap dengan kuantornya lalu dipakai pada fungsi lantai, sedangkan pembuktian sifat aljabar limit satu sisi tidak dikerjakan di subbab ini. Fungsi yang diuji terdefinisi pada kedua sisi titik kecuali dinyatakan lain, sedangkan lukisan grafiknya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada fungsi lantai dan fungsi atap beserta grafiknya.</p>
  <h4>Keterkaitan</h4>
  <p>Bab 2 buku ini memberikan definisi dua sisinya, sedangkan cara membaca syarat wilayah pada sebuah fungsi bertingkat dijelaskan di Buku 01 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit satu sisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan limit kiri dengan notasi x → a tanpa superskrip sehingga arah pendekatannya hilang; menganggap ⌊1⌋ = 1 sebagai nilai limit kanan padahal yang dibutuhkan adalah nilai di sekitar titik; menyamakan limit satu sisi dengan nilai fungsi tepat di titik itu</p>

  </details>

  <details>
  <summary><h3>C. Syarat kesamaan dua sisi bagi keberadaan limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan bahwa limit dua sisi ada tepat ketika limit kiri dan limit kanan keduanya ada dan bernilai sama, lalu memakai syarat itu untuk menolak sebuah klaim limit</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan syarat kesamaan dua sisi</li>
    <li>Penolakan limit ketika kedua sisi berbeda</li>
    <li>Penolakan limit ketika salah satu sisi tidak tersedia sama sekali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit dua sisi ada jika dan hanya jika L⁻ = L⁺. Kedua limit satu sisi harus ada sebagai bilangan; nilai yang tidak hingga tidak dihitung sebagai limit yang ada, dan kegagalan syarat ini merupakan alasan sah untuk menyatakan limit tidak ada tanpa perlu mencari delta lagi. L⁻ = lim x → a⁻ f(x) dan L⁺ = lim x → a⁺ f(x), dengan pernyataan akhir ditulis limit ada bila L⁻ = L⁺ serta tidak ada bila L⁻ ≠ L⁺.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung L⁻ dan L⁺ secara terpisah, lalu bandingkan keduanya, kemudian simpulkan; untuk ⌊x⌋ di a = 1 diperoleh L⁻ = 0 dan L⁺ = 1 sehingga L⁻ ≠ L⁺, sedangkan untuk 1/x di a = 0 dari kanan nilainya melampaui setiap batas yang kita tetapkan dan dari kiri nilainya berada di bawah setiap batas yang kita tetapkan sehingga kedua sisinya tidak menuju bilangan yang sama</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai ⌊x⌋ di a = 1 yang berlaku untuk semua x real dengan L⁻ = 0 dan L⁺ = 1, sedangkan contoh kedua memakai 1/x di a = 0 yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi 10 dan x = −0,1 memberi −10 sehingga kedua contoh menolak keberadaan limit dua sisi. Latihan: tentukan limit kiri dan kanan fungsi lantai ⌊x⌋ di x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat dipakai sebagai alat keputusan pada dua fungsi penguji, sedangkan penamaan resmi jenis keterputusan yang muncul tidak diberikan di subbab ini. Fungsi penguji terdefinisi pada kedua sisi titik kecuali di titik itu sendiri, sedangkan penamaan jenis keterputusannya tidak dibahas di sini karena tuntas di: bab klasifikasi diskontinuitas yang didefinisikan pada Bab 9 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B di bab ini menyediakan notasi satu sisinya, sedangkan penelaahan perilaku ujung kurva dari suku berderajat tertinggi dibahas di Buku 01 Bab 20. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit satu sisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan limit tidak ada hanya karena f(a) tidak terdefinisi padahal kedua sisinya bisa saja sama; memeriksa satu sisi lalu langsung menyimpulkan limit dua sisi; menuliskan L⁻ = L⁺ tanpa pernah menghitung keduanya secara terpisah</p>

  </details>

  <details>
  <summary><h3>D. Titik ujung domain yang hanya memiliki satu arah pendekatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani titik yang hanya dapat didekati dari satu arah karena domain alami fungsi berhenti di sana, sehingga hanya satu limit satu sisi yang bermakna di titik itu</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain alami dari akar dan logaritma</li>
    <li>Pendekatan dari arah yang tersedia</li>
    <li>Penarikan kesimpulan limit pada titik batas domain tanpa menuntut sisi yang tidak ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik batas domain adalah tepi wilayah terdefinisi sebuah fungsi yang hanya dapat didekati dari satu arah, dan limit di titik batas domain adalah limit satu sisi pada arah yang tersedia itu. akar x dengan domain x ≥ 0 didekati lewat x → 0⁺, dan ln x dengan domain x > 0 juga didekati lewat x → 0⁺.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis domainnya, lalu susun tabel dari arah yang tersedia, kemudian hitung nilainya; untuk akar x berlaku x = 0,01 memberi 0,1 dan x = 0,0001 memberi 0,01 serta x = 0,000001 memberi 0,001 sehingga limitnya 0, sedangkan untuk ln x berlaku x = 0,1 memberi −2,3026 dan x = 0,001 memberi −6,9078 sehingga nilainya berada di bawah setiap batas yang kita tetapkan</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai akar x yang berlaku untuk x ≥ 0 dengan x = 0,01 memberi 0,1 dan x = 0,000001 memberi 0,001, sedangkan contoh kedua memakai ln x yang berlaku untuk x > 0 dengan x = 0,01 memberi −4,6052 dan x = 0,001 memberi −6,9078. Latihan: tentukan syarat pada a dan b agar f(x) = ax + 1 untuk x < 1 dan f(x) = bx² + 2 untuk x ≥ 1 mempunyai limit di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Dua fungsi titik batas domain dikerjakan dengan tabel numerik, sedangkan cara sistematis menentukan domain alami dari sebuah rumus tidak diulang di subbab ini. Fungsi yang dipakai adalah akar kuadrat dan logaritma natural dengan koefisien satuan, sedangkan penentuan domain alami dari penyebut tidak dibahas di sini karena tuntas di: Buku 01 Bab 11 pada domain alami dari penyebut, akar, dan logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menetapkan wilayah pendekatannya, sedangkan pasangan domain dan range dari ln x sebagai invers exp dijelaskan di Buku 01 Bab 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit satu sisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut limit kiri dari akar x di x = 0 padahal domainnya tidak memuat bilangan negatif; menulis limit ln x di x = 0 sebagai bilangan berhingga padahal nilainya berada di bawah setiap batas yang kita tetapkan; menyamakan titik batas domain dengan titik tempat fungsi tidak terdefinisi</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: dua aturan yang bertemu di titik percabangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan syarat dua sisi pada fungsi yang aturannya berganti tepat di titik percabangan, sehingga pembaca terbiasa memisahkan wilayah sebelum memutuskan limitnya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu fungsi sepotong dua aturan</li>
    <li>Perhitungan limit kiri dan kanan dari aturan yang benar</li>
    <li>Perbandingan keduanya dengan nilai fungsi di titik percabangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik percabangan adalah titik tempat aturan sebuah fungsi berganti, dan nilai fungsi di titik itu ditentukan oleh aturan yang secara eksplisit memuat titik tersebut. f(x) = x + 1 untuk x < 2, f(2) = 4, dan f(x) = 2x untuk x > 2, dengan titik percabangannya a = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil aturan kiri f(x) = x + 1 sehingga L⁻ = 2 + 1 = 3, lalu ambil aturan kanan f(x) = 2x sehingga L⁺ = 2 · 2 = 4, kemudian bandingkan dengan f(2) = 4, selanjutnya simpulkan L⁻ ≠ L⁺ sehingga limit dua sisi di a = 2 tidak ada walaupun f(2) terdefinisi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai sisi kiri f(x) = x + 1 yang berlaku untuk x < 2 dengan f(1,9) = 2,9 dan f(1,99) = 2,99, sedangkan contoh kedua memakai sisi kanan f(x) = 2x yang berlaku untuk x > 2 dengan f(2,01) = 4,02 dan f(2,1) = 4,2. Latihan: tentukan lim x→0 f(x) bila f(x) = x untuk x < 0 dan f(x) = x + 1 untuk x ≥ 0, lalu jelaskan sebab limitnya tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh nilai dihitung eksplisit dari kedua aturannya, sedangkan penggolongan keterputusan yang muncul dari selisih kedua sisi tidak dikerjakan di subbab ini. Kedua aturannya berupa fungsi linear dengan koefisien konstanta, sedangkan cara membaca notasi kurung kurawal tidak dibahas di sini karena tuntas di: Buku 01 Bab 18 pada notasi kurung kurawal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C di bab ini menyediakan syarat keputusannya, sedangkan syarat keabsahan pemisahan cabang sebuah kurva dijelaskan di Buku 01 Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 limit satu sisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan x > 2 untuk menghitung limit kiri sehingga hasilnya keliru; menganggap f(2) = 4 otomatis menjadi nilai limit hanya karena fungsinya terdefinisi di sana; melupakan bahwa aturan di titik percabangan berdiri sendiri dan bukan kelanjutan salah satu sisi</p>

  </details>

  <details>
  <summary><h3>F. Menyusun ulang bentuk sebelum menghitung nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ulang sebuah bentuk aljabar sebelum menghitung nilainya, lalu menyatakan alasan penyusunan ulang itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan bentuk yang lebih ringkas sebelum substitusi</li>
    <li>Penyusunan ulang yang menghindari bentuk tak tentu</li>
    <li>Contoh (x² − 1)/(x − 1) di sekitar x = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyusun ulang bentuk berarti mengubah penulisannya tanpa mengubah nilainya pada daerah asalnya. Bentuk yang lebih ringkas memudahkan hitungan, tetapi syarat daerah asalnya tetap melekat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk aslinya, lalu pilih penyusunan ulang yang menghilangkan bentuk tak tentu, kemudian hitung pada bentuk barunya dan periksa hasilnya pada bentuk asli, misalnya (x² − 1)/(x − 1) = x + 1 untuk x ≠ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x² − 1)/(x − 1) bernilai 2,1 pada x = 1,1 baik sebelum maupun sesudah disusun ulang, sedangkan pada x = 1 bentuk aslinya tidak terdefinisi. Latihan: tentukan limit (x² − 9)/(x − 3) dengan menyusun ulang bentuknya lebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan ulang dibatasi pada bentuk aljabar yang pembilang dan penyebutnya polinomial; bentuk trigonometri dan logaritma diserahkan pada Bab 15 sampai Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 dan Bab 8 Subbab A serta menutup rangkaian geometri. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 penyusunan ulang bentuk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun ulang bentuk lalu menyimpulkan nilainya berlaku juga di titik yang dikecualikan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik pembuktian limit dan penolakannya</h2></summary>

<p><strong>Catatan:</strong> Satu klaim limit dikerjakan dari dua arah, yaitu menyusun bukti epsilon-delta dengan penaksiran berjenjang, dan menolak klaim dengan menunjukkan dua himpunan pendekatan yang menghasilkan nilai berbeda, dan pembaca mampu membatasi delta lebih dulu agar faktor pengali terkendali, memilih angka pembulatan yang tidak merusak ketaksamaan akhir, serta merumuskan penolakan limit tanpa bergantung pada tabel yang terlalu jarang, dan fungsi dua peubah dan perambatan galat pembulatan tidak dibahas di bab ini.</p>

  <details>
  <summary><h3>A. Klaim yang didukung tabel dan kewajiban pembuktian dua arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa sebuah klaim limit baru sah bila dibuktikan dari definisi dan bukan hanya didukung tabel, sehingga kewajiban berjalan dua arah antara dugaan dan bukti</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur bukti dari definisi</li>
    <li>Kewajiban menunjukkan delta untuk epsilon sebarang</li>
    <li>Perbedaan antara dukungan numerik dengan pembuktian yang sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti dari definisi adalah argumen yang memulai dari epsilon sebarang lalu menghasilkan delta yang menjamin implikasi jarak, sedangkan dukungan numerik hanyalah pemeriksa yang tidak menggantikan argumen itu. klaimnya ditulis lim x → a f(x) = L; buktinya dimulai dengan ambil ε > 0 lalu diakhiri dengan δ = φ(ε) sehingga 0 < |x − a| < δ berakibat |f(x) − L| < ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil ε > 0, lalu untuk f(x) = 2x + 3 di a = 1 tulis |f(x) − 5| = 2|x − 1| dan pilih δ = ε/2, kemudian untuk g(x) = x² di a = 2 batasi δ ≤ 1 sehingga |x + 2| ≤ 5 dan pilih δ = min(1; ε/5), selanjutnya uji keduanya pada ε = 0,1 dan simpulkan buktinya selesai</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama membuktikan limit f(x) = 2x + 3 menuju 5 di a = 1 yang berlaku untuk semua x real dengan δ = ε/2 sehingga ε = 0,1 memberi δ = 0,05 dan x = 1,04 menghasilkan selisih 0,08; contoh kedua membuktikan limit g(x) = x² menuju 4 di a = 2 yang berlaku untuk x pada selang [1; 3] dengan δ = 0,02 sehingga x = 2,019 menghasilkan selisih 0,076361. Latihan: buktikan lim x→1 (4x + 3) = 7 dan tuliskan pilihan delta-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Dua bukti lengkap ditulis untuk fungsi linear dan fungsi kuadratik, sedangkan keabsahan logis definisi yang bersandar pada kelengkapan bilangan real tidak diturunkan di subbab ini. Fungsi yang dibuktikan elementer dengan koefisien konstanta, sedangkan keabsahan logis definisi epsilon-delta tidak dibahas di sini karena tuntas di: Buku 39 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Bab 2 buku ini menyediakan rumus delta untuk kedua fungsi itu, sedangkan tafsir pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut tabel numerik sebagai bukti padahal tabel hanya memeriksa beberapa epsilon; menuliskan delta sebelum mengambil epsilon sehingga urutan kuantornya terbalik; mengklaim sebuah limit tanpa pernah menyatakan delta secara eksplisit</p>

  </details>

  <details>
  <summary><h3>B. Penaksiran berjenjang dengan pembatasan delta lebih dulu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan penaksiran yang tidak melingkar, yaitu membatasi delta lebih dulu agar koefisiennya terkendali baru kemudian menyesuaikan sisanya dengan epsilon</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan awal pada delta</li>
    <li>Penaksiran faktor yang bergantung pada x</li>
    <li>Pemilihan angka pembulatan yang tidak merusak ketaksamaan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan pengendalian adalah susunan langkah yang menetapkan batas tetap bagi faktor yang berubah-ubah sebelum delta disesuaikan pada epsilon, sehingga tidak ada langkah yang memakai kesimpulan yang belum diperoleh. pembatasan awalnya ditulis δ ≤ 1; faktor terkendalinya ditulis |x + 2| ≤ 5; penyesuaian akhirnya ditulis δ = min(1; ε/5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan δ ≤ 1 sehingga 1 < x < 3, lalu dari 1 < x < 3 peroleh 1 < x² < 9 sehingga −4 < x² − 4 < 5 dan karenanya |x² − 4| < 5, kemudian tulis |x² − 4| = |x + 2||x − 2| dengan |x + 2| < 5 sehingga |x² − 4| < 5|x − 2|, selanjutnya paksa 5|x − 2| < ε dengan δ = ε/5, dan simpulkan δ = min(1; ε/5) yang pada ε = 0,1 memberi 0,02 lalu pada ε = 4 memberi 0,8 dan pada ε = 10 memberi 1</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai δ = min(1; ε/5) dengan ε = 0,1 yang berlaku untuk x pada selang [1; 3] sehingga δ = 0,02 dan x = 2,019 menghasilkan selisih 0,076361; contoh kedua memakai ε = 10 pada selang yang sama sehingga δ = 1 dan pembatasannya yang bekerja, bukan ε/5 = 2. Latihan: tunjukkan dengan epsilon-delta bahwa lim x→0 x² = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Urutan pengendalian diperagakan pada tiga nilai epsilon, sedangkan teori perambatan galat pada perhitungan numerik tidak diturunkan di subbab ini. Fungsi yang ditaksir berupa polinomial berderajat dua pada selang terbatas, sedangkan perambatan galat pembulatan tidak dibahas di sini karena tuntas di: Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menuntut bukti yang sah, sedangkan penentuan wilayah tempat sebuah faktor bernilai positif dikerjakan di Buku 01 Bab 3. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai δ = ε/5 tanpa pembatasan δ ≤ 1 sehingga taksiran |x + 2| ≤ 5 kehilangan dasarnya; membulatkan delta ke atas sehingga ketaksamaan akhirnya justru terlampaui; menyusun penaksiran yang melingkar karena memakai kesimpulan yang belum diperoleh</p>

  </details>

  <details>
  <summary><h3>C. Penolakan limit melalui dua himpunan pendekatan bernilai berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai dua himpunan pendekatan argumen yang sama-sama menuju satu titik tetapi memberi nilai fungsi berbeda sebagai alat penolak klaim limit yang paling langsung</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dua himpunan pendekatan argumen</li>
    <li>Perhitungan nilai fungsi pada tiap himpunan pendekatan</li>
    <li>Kesimpulan bahwa limitnya tidak ada karena nilainya tidak tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan pendekatan adalah kumpulan nilai x yang menuju titik a, dan penolakan dua himpunan pendekatan sah karena sebuah limit menuntut nilai yang sama pada setiap himpunan pendekatan yang menuju a. himpunan pendekatan pertama x = 1/(2πk) dengan k bilangan bulat positif; himpunan pendekatan kedua x = 1/(π/2 + 2πk); fungsi yang diuji adalah sin(1/x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil himpunan pendekatan x = 1/(2πk) sehingga 1/x = 2πk dan sin(1/x) = 0 untuk k = 1 lalu 2 lalu 3 dengan x = 0,159155 lalu 0,079577 lalu 0,053052, kemudian ambil himpunan pendekatan x = 1/(π/2 + 2πk) sehingga sin(1/x) = 1 untuk k = 1 lalu 2 lalu 3 dengan x = 0,127324 lalu 0,070736 lalu 0,048971, selanjutnya simpulkan 0 ≠ 1 sehingga limitnya tidak ada</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai himpunan pendekatan x = 1/(2πk) dengan k = 1 yang berlaku untuk x > 0 sehingga x = 0,159155 dan sin(1/x) = 0; contoh kedua memakai himpunan pendekatan x = 1/(π/2 + 2πk) dengan k = 1 yang berlaku untuk x > 0 sehingga x = 0,127324 dan sin(1/x) = 1. Latihan: tunjukkan dengan dua barisan nilai bahwa lim x→0 sin(1/x) tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Penolakan dikerjakan pada fungsi sinus dari kebalikan x, sedangkan penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dikerjakan di subbab ini, dan kriteria barisan untuk menolak limit tidak dibuktikan di buku ini karena menjadi milik Buku 29 serta Buku 39. Seluruh sudut diukur dalam radian dan k berupa bilangan bulat positif, sedangkan penolakan limit fungsi dua peubah lewat pendekatan berupa kurva tidak dibahas di sini karena tuntas di: Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Bab 3 buku ini menetapkan syarat kesamaan dua sisinya, sedangkan ukuran radian dan hubungan 2π = 360° dijelaskan di Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua himpunan pendekatan yang memberi nilai sama lalu menyimpulkan limitnya ada; memakai himpunan pendekatan yang tidak benar-benar menuju titik yang sedang diuji; menuliskan penolakan tanpa menghitung nilai fungsi pada tiap himpunan pendekatan</p>

  </details>

  <details>
  <summary><h3>D. Pengujian dugaan pada masukan yang ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membiasakan pengujian dugaan limit pada nilai masukan yang ekstrem, baik yang membesar tanpa batas maupun yang mengecil tanpa batas, sebelum sebuah klaim diajukan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan masukan ekstrem pada dua arah</li>
    <li>Pembacaan kecenderungan nilainya</li>
    <li>Pengenalan tanda bahwa yang terjadi bukanlah limit berhingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ekstrem adalah masukan yang jauh dari titik uji dalam arti besarnya, dan kecenderungan tanpa batas adalah keadaan ketika nilai fungsi terus membesar atau terus mengecil tanpa mendekati satu bilangan. tan x diuji pada x yang mendekati π/2 ≈ 1,570796; eˣ diuji pada x negatif yang besarnya bertambah; keduanya disajikan sebagai tabel nilai dan notasi ilmiah memakai ·10^ dan notasi ilmiah memakai ·10^.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uji tan x pada x = 1,5 lalu 1,57 lalu 1,5707 lalu 1,57079 yang memberi 14,101 lalu 1255,766 lalu 10381,327 lalu 158057,913, kemudian uji eˣ pada x = −5 lalu −10 lalu −20 yang memberi 6,738·10⁻³ lalu 4,540·10⁻⁵ lalu 2,061·10⁻⁹, selanjutnya simpulkan arah kecenderungannya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai tan x yang berlaku untuk x pada selang (0; π/2) dengan x = 1,57 memberi 1255,766 dan x = 1,5707 memberi 10381,327; contoh kedua memakai eˣ yang berlaku untuk semua x real dengan x = −10 memberi 4,540·10⁻⁵ dan x = −20 memberi 2,061·10⁻⁹. Latihan: buktikan lim x→2 (x² − 4)/(x − 2) = 4 dengan memakai penyederhanaan lebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Dua fungsi diuji pada tiga masukan ekstrem masing-masing, sedangkan kepastian bahwa nilai yang membesar tanpa batas bukan sebuah limit diberikan oleh bahasan perilaku tak hingga yang didefinisikan pada Bab 12 buku ini. Fungsi yang diuji elementer dan seluruh sudut diukur dalam radian, sedangkan penentuan asimtot melalui derajat dan uji formal tidak dibahas di sini karena tuntas di: Buku 06 Bab 6 sampai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C di bab ini menolak klaim lewat dua himpunan pendekatan, sedangkan fungsi aˣ dengan syarat a > 0 dan a ≠ 1 dijelaskan di Buku 01 Bab 17. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji dugaan hanya pada masukan yang dekat titik sehingga kecenderungan ekstremnya terlewat; membaca nilai yang membesar sebagai bukti adanya limit berhingga yang besar; menghentikan pengujian setelah tiga nilai pertama tampak teratur</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi Dirichlet pemisah rasional dan irasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan sebuah fungsi yang limitnya ada tepat di satu titik dan tidak ada di titik lain manapun, sehingga pembaca tidak mengira limit selalu tersedia di sebagian besar titik</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi dua aturan berdasarkan kerasionalan masukan</li>
    <li>Pengujian limit di titik asal</li>
    <li>Penolakan limit di titik selain asal lewat dua himpunan pendekatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pemisah rasional–irasional adalah fungsi yang bernilai x bila masukannya rasional dan bernilai −x bila masukannya irasional, sehingga kedua aturannya bertemu hanya di titik asal. f(x) = x untuk x ∈ ℚ dan f(x) = −x untuk x ∉ ℚ; titik yang diuji adalah a = 0 dan a = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uji di a = 0 dengan himpunan pendekatan rasional x = 0,1 lalu 0,01 yang memberi f = 0,1 lalu 0,01, kemudian uji himpunan pendekatan irasional x = 0,141421 lalu 0,014142 yang memberi f = −0,141421 lalu −0,014142, selanjutnya simpulkan keduanya menuju 0 sehingga limitnya ada di a = 0, lalu ulangi di a = 1 dengan x = 1,1 dan x = 1,01 yang memberi 1,1 dan 1,01 sedangkan x = 1,141421 dan x = 1,014142 memberi −1,141421 dan −1,014142 sehingga limitnya tidak ada</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai a = 0 yang berlaku untuk semua x real dengan x = 0,1 rasional memberi f = 0,1 dan x = 0,141421 irasional memberi f = −0,141421; contoh kedua memakai a = 1 yang berlaku untuk semua x real dengan x = 1,01 memberi f = 1,01 dan x = 1,014142 memberi f = −1,014142. Latihan: jelaskan mengapa penetapan delta = 0 tidak sah pada definisi limit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian dikerjakan dengan angka eksplisit pada dua titik, sedangkan konstruksi fungsi yang lebih patologis beserta sifat keterukurannya tidak dibahas di subbab ini. Kerapatan bilangan rasional dan irasional dipakai sebagai fakta yang diterima, sedangkan pembuktiannya tidak dibahas di sini karena tuntas di: Buku 39 Bab 2 pada pembuktian kerapatan ℚ pada ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C di bab ini menyediakan alat penolakannya, sedangkan uji aljabar fungsi ganjil yang memenuhi f(−x) = −f(x) dijelaskan di Buku 01 Bab 14. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.5 pembuktian limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi dua aturan tidak mungkin memiliki limit di titik manapun; menguji satu himpunan pendekatan rasional saja lalu menyimpulkan limitnya ada; lupa memeriksa bahwa kedua aturannya hanya bertemu di titik asal</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bentuk tak tentu 0/0 dan pembatalan faktor sekutu</h2></summary>

<p><strong>Catatan:</strong> Limit pada pecahan yang pembilang dan penyebutnya sama-sama lenyap di titik tujuan dihitung lewat pembatalan faktor sekutu, rasionalisasi konjugat, dan identitas jumlah pangkat, dan pembaca dapat memilih teknik penyederhanaan yang tepat untuk bentuk 0/0 yang memuat akar atau fungsi trigonometri, serta menuliskan syarat domain pada setiap hasil pembatalan, dan aturan turunan tidak dipakai sebagai alat hitung di bab ini. Aturan turunan sebagai alat hitung tuntas di: Buku 04; aljabar pembatalan faktor serta pola selisih dan jumlah pangkat tuntas di Buku 01 Bab 7 dan Buku 01 Bab 6.</p>

  <details>
  <summary><h3>A. Pembatalan faktor sekutu dan syarat yang wajib menyertainya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung limit bentuk 0/0 dengan membatalkan faktor sekutu sambil menegaskan bahwa fungsi hasil pembatalan tidak identik dengan fungsi asalnya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi pembilang dan penyebut</li>
    <li>Pembatalan faktor bersama beserta syaratnya</li>
    <li>Penulisan domain fungsi hasil penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk tak tentu 0/0 adalah keadaan ketika pembilang dan penyebut sama-sama menuju nol sehingga nilai limitnya belum dapat dibaca langsung dari bentuknya. f(x) = (x² − 4)/(x − 2) dengan x ≠ 2; g(x) = (x² − x − 6)/(x − 3) dengan x ≠ 3; bentuk sederhananya dituliskan setelah pembatalan faktor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama faktorkan pembilang menjadi (x − 2)(x + 2), lalu batalkan faktor (x − 2) dengan syarat x ≠ 2 sehingga f(x) = x + 2, kemudian substitusikan x = 2 yang memberi 4, selanjutnya ulangi pada g dengan faktorisasi (x − 3)(x + 2) sehingga g(x) = x + 2 untuk x ≠ 3 dengan g(2,9) = 4,9 lalu g(3,1) = 5,1 yang menuju 5</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan f(1,999) = 3,999 dan f(2,001) = 4,001; contoh kedua memakai g(x) = (x² − x − 6)/(x − 3) yang berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1. Latihan: tentukan lim x→3 (x² − 9)/(x − 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Dua bentuk pecahan dikerjakan sampai nilainya diperoleh, sedangkan aturan hasil bagi limit yang membenarkan langkah pembatalan tidak diturunkan di subbab ini. Pembilang dan penyebut berupa polinomial yang terfaktorkan atas bilangan real, sedangkan koordinat lubang sebagai objek geometris tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional.</p>
  <h4>Keterkaitan</h4>
  <p>Bab 1 buku ini memperkenalkan kasus fungsi tanpa nilai di titik, sedangkan pembatalan faktor sekutu pada sebuah pecahan aljabar dikerjakan di Buku 01 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 bentuk tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan f(2) = 4 setelah pembatalan padahal fungsi asalnya tidak terdefinisi di titik itu; membatalkan suku dan bukan faktor sehingga hasilnya salah; melupakan syarat domain setiap kali sebuah faktor dibatalkan</p>

  </details>

  <details>
  <summary><h3>B. Rasionalisasi konjugat pada selisih akar kuadrat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghilangkan bentuk tak tentu yang memuat selisih akar kuadrat dengan mengalikan konjugat, sehingga pembilangnya menjadi polinomial yang dapat difaktorkan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian konjugat pada pembilang atau penyebut</li>
    <li>Penyederhanaan selisih kuadrat</li>
    <li>Pembatalan faktor yang muncul setelah rasionalisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konjugat kuadrat dari a − b adalah a + b, dan perkalian keduanya menghasilkan selisih kuadrat a² − b² yang menghilangkan tanda akarnya. (√x − 2)/(x − 4) dikalikan (√x + 2)/(√x + 2); bentuk (√(1 + x) − 1)/x dikalikan (√(1 + x) + 1)/(√(1 + x) + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan (√x − 2)/(x − 4) dengan (√x + 2)/(√x + 2), lalu sederhanakan pembilangnya menjadi x − 4, kemudian batalkan faktor (x − 4) dengan syarat x ≠ 4 sehingga bentuknya menjadi 1/(√x + 2), selanjutnya substitusikan x = 4 yang memberi 1/4 = 0,25 dan uji dengan x = 4,01 yang memberi 0,249844</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai (√x − 2)/(x − 4) yang berlaku untuk x ≥ 0 dan x ≠ 4 dengan x = 4,01 memberi 0,249844 dan x = 3,99 memberi 0,250156; contoh kedua memakai (√(1 + x) − 1)/x yang berlaku untuk x > −1 dan x ≠ 0 dengan x = 0,01 memberi 0,498756 dan x = 0,001 memberi 0,499875. Latihan: tentukan lim x→2 (x³ − 8)/(x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Dua bentuk akar dikerjakan penuh sampai nilainya, sedangkan konjugat untuk akar pangkat tiga ditangani pada subbab berikutnya dalam bab ini. Basis akar diharuskan nonnegatif sehingga x ≥ 0, sedangkan cara menyederhanakan akar beserta syarat basisnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 4 pada menyederhanakan akar dan syarat basis nonnegatif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini melatih pembatalan faktor sekutunya, sedangkan pola sekawan kuadrat untuk merasionalkan penyebut dijelaskan di Buku 01 Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 bentuk tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan konjugat pada pembilang saja sehingga nilai pecahannya berubah; menuliskan √x − 2 sebagai konjugat dari √x − 2 sehingga perkaliannya tidak menghasilkan selisih kuadrat; membagi dengan x − 4 tanpa syarat x ≠ 4 setelah pembatalan</p>

  </details>

  <details>
  <summary><h3>C. Faktor sekawan pangkat tiga dan identitas jumlah pangkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas teknik rasionalisasi ke selisih akar pangkat tiga memakai identitas jumlah pangkat, sehingga bentuk 0/0 yang memuat akar kubik tetap dapat dihitung</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas selisih pangkat tiga beserta faktor pengalinya</li>
    <li>Penerapannya pada selisih akar pangkat tiga</li>
    <li>Perhitungan nilai limit setelah pembatalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengali akar pangkat tiga dari a − b adalah a² + ab + b², sehingga (a − b)(a² + ab + b²) = a³ − b³ dan tanda akarnya hilang. (∛x − 2)/(x − 8) dengan ∛x dibaca akar pangkat tiga dari x; faktor pengalinya ditulis ∛x² + 2∛x + 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kalikan (∛x − 2)/(x − 8) dengan (∛x² + 2∛x + 4)/(∛x² + 2∛x + 4), lalu ubah pembilangnya menjadi x − 8, kemudian batalkan dengan syarat x ≠ 8 sehingga bentuknya menjadi 1/(∛x² + 2∛x + 4), selanjutnya substitusikan x = 8 yang memberi 1/12 = 0,083333 dan uji dengan x = 8,01 yang memberi 0,083299</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai (∛x − 2)/(x − 8) yang berlaku untuk x ≠ 8 dengan x = 8,01 memberi 0,083299 dan x = 7,99 memberi 0,083368; contoh kedua memakai rumus 1/(3∛a²) dengan a = 8 yang berlaku untuk setiap a ≠ 0 sehingga hasilnya 1/12 = 0,083333. Latihan: tentukan lim x→1 (√x − 1)/(x − 1) dengan mengalikan sekawan.</p>
  <h4>Batas Cakupan</h4>
  <p>Satu bentuk akar kubik dikerjakan penuh dengan verifikasi numerik, sedangkan faktorisasi selisih dan jumlah pangkat yang lebih tinggi tidak diulang di subbab ini. Akar pangkat tiga terdefinisi untuk semua bilangan real sehingga tidak ada pembatasan tanda, sedangkan pola selisih dan jumlah pangkat tinggi tidak dibahas di sini karena tuntas di: Buku 01 Bab 6 pada pola selisih dan jumlah pangkat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B di bab ini menangani akar pangkat dua, sedangkan sekawan akar pangkat tiga dan pola jumlah pangkat dijelaskan di Buku 01 Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 bentuk tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai konjugat kuadrat ∛x + 2 untuk selisih akar pangkat tiga sehingga akarnya tidak hilang; melupakan suku tengah 2∛x pada faktor pengali; membatalkan x − 8 tanpa menuliskan syarat x ≠ 8</p>

  </details>

  <details>
  <summary><h3>D. Bentuk 0/0 trigonometri tanpa aturan turunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bentuk 0/0 yang memuat fungsi trigonometri lalu mengubahnya menjadi kombinasi dua limit baku, sehingga nilainya dapat dihitung tanpa aturan turunan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan bentuk 0/0 trigonometri</li>
    <li>Penyesuaian koefisien argumen</li>
    <li>Pemakaian identitas sudut rangkap untuk menurunkan pangkatnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit baku trigonometri adalah lim x → 0 sin x / x = 1 dan lim x → 0 (1 − cos x)/x² = 1/2, dan keduanya menjadi sasaran bentuk setelah manipulasi aljabar. sin 3x / x ditulis ulang sebagai 3 · sin 3x / 3x; bentuk (1 − cos x)/x² ditulis ulang memakai identitas 1 − cos x = 2 sin²(x/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis sin 3x / x = 3 · sin 3x / 3x, lalu substitusikan u = 3x sehingga bentuknya menjadi 3 · sin u / u, kemudian terapkan limit baku sehingga hasilnya 3 = 3 · 1, selanjutnya untuk (1 − cos x)/x² uraikan menjadi 2 sin²(x/2)/x² = 1/2 · (sin(x/2)/(x/2))² dan simpulkan hasilnya 1/2</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai sin 3x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,01 memberi 2,999550 dan x = 0,001 memberi 2,999996; contoh kedua memakai (1 − cos x)/x² yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,01 memberi 0,49999583 dan x = 0,001 memberi 0,49999996. Latihan: tentukan lim h→0 ((2 + h)³ − 8)/h.</p>
  <h4>Batas Cakupan</h4>
  <p>Tiga bentuk dikerjakan sampai nilainya, sedangkan alasan geometris mengapa kedua limit baku itu benar tidak diturunkan di subbab ini. Seluruh argumen diukur dalam radian dan x menuju nol, sedangkan nilai baku kedua limit itu dinyatakan di sini dan penurunan geometrisnya tidak dibahas di sini karena tuntas di: bab teorema apit dan batas geometris serta bab limit trigonometri khusus yang didefinisikan pada Bab 6 sampai Bab 7 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pembatalan faktor sekutu yang dilatih subbab sebelumnya memakai bentuk penurunan pangkat untuk kuadrat sinus yang dijelaskan di Buku 01 Bab 16, dan bentuk baku yang dipakainya didefinisikan pada Bab 7 buku ini. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 bentuk tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan limit baku sin u / u = 1 tanpa menyesuaikan koefisien argumennya; mengganti ukuran sudut ke derajat sehingga nilai tabelnya menyimpang dari 1; menguraikan 1 − cos x menjadi (1 − cos x)(1 + cos x) lalu lupa membagi dengan x² secara benar</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pembatalan faktor yang menyingkirkan dua titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa sebuah pecahan dapat kehilangan lebih dari satu titik domain ketika faktor sekutu dibatalkan, sehingga syarat domain harus diperiksa titik demi titik</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecahan dengan dua titik terhapus</li>
    <li>Pembatalan satu faktor sekutu</li>
    <li>Perbandingan domain fungsi asal dengan domain bentuk sederhananya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik terhapus adalah titik yang membuat penyebut bernilai nol tetapi faktornya habis dibatalkan dari pembilang dan penyebut, sehingga fungsi asal tidak terdefinisi di sana sedangkan bentuk sederhananya terdefinisi, dan pembatalan hanya sah pada titik yang faktornya benar-benar hilang. p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) dengan penyebut (x − 1)(x + 1)(x − 3); bentuk sederhananya q(x) = (x + 2)/(x − 3) dengan x ≠ 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama faktorkan penyebut menjadi (x − 1)(x + 1)(x − 3), lalu batalkan faktor (x² − 1) dengan syarat x ≠ 1 dan x ≠ −1 sehingga p(x) = (x + 2)/(x − 3), kemudian bandingkan domainnya yaitu p menolak x = −1, x = 1, dan x = 3 sedangkan q hanya menolak x = 3, selanjutnya substitusikan x = 1 pada q yang memberi 3/(−2) = −1,5 dan x = −1 yang memberi 1/(−4) = −0,25, dan uji dengan x = 1,01 yang memberi −1,512563 lalu x = −1,01 yang memberi −0,246883</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) yang berlaku untuk x ≠ −1, x ≠ 1, dan x ≠ 3 dengan x = 1,01 memberi −1,512563 dan x = 0,99 memberi −1,487562; contoh kedua memakai q(x) = (x + 2)/(x − 3) yang berlaku untuk x ≠ 3 dengan x = −1,01 memberi −0,246883 dan x = −0,99 memberi −0,253133 sehingga kedua titik terhapus itu terisi nilai. Latihan: tentukan lim x→0 (√(x + 4) − 2)/x dan jelaskan bentuk tak tentu yang muncul sebelum disederhanakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Domain kedua bentuk dibandingkan secara eksplisit pada dua titik, sedangkan penulisan domain hasil penyederhanaan untuk kasus umum tidak diulang di subbab ini. Kedua polinomial terfaktorkan penuh atas bilangan real, sedangkan perbedaan lubang dari penyebut nol tanpa faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada beda lubang dan penyebut nol tanpa faktor sekutu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menangani satu titik terhapus, sedangkan keharusan menuliskan syarat domain saat menyederhanakan dijelaskan di Buku 01 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 bentuk tak tentu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan domain q sebagai domain p padahal p menolak dua titik tambahan; menghitung p(1) = −1,5 tanpa menyadari bahwa p tidak terdefinisi di titik itu; membatalkan faktor yang sebenarnya tidak sekutu karena tanda atau pangkatnya berbeda</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema apit dan batas geometris</h2></summary>

<p><strong>Catatan:</strong> Sebuah fungsi dijepit di antara dua fungsi yang limitnya sudah diketahui, dan rantai ketaksamaan dari perbandingan luas pada lingkaran satuan ditelusuri sebagai sumber penjepitnya, dan pembaca mampu menyusun dua penjepit yang layak, menolak usulan penjepit yang ketaksamaannya berbalik pada sebagian selang, serta memakai teorema apit pada fungsi yang berosilasi dengan amplitudo meredam, dan Teorema apit diterima sebagai pernyataan jadi dan penurunannya dari sifat dasar bilangan real tidak dikerjakan di sini. Teorema apit tidak dibuktikan dari kelengkapan di sini dan pembuktiannya tuntas di: Buku 39 Bab 1; limit trigonometri yang memakainya didefinisikan pada Bab 7 buku ini.</p>

  <details>
  <summary><h3>A. Bunyi teorema apit dan kelonggaran syaratnya pada selang berlubang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan teorema apit beserta syarat ketaksamaannya dan menegaskan bahwa ketaksamaan itu cukup berlaku pada suatu selang sekitar titik, bukan di mana-mana</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi teorema dengan tiga fungsi</li>
    <li>Syarat ketaksamaan pada selang berlubang</li>
    <li>Kesimpulan limit fungsi tengah dari limit kedua penjepitnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema apit menyatakan bahwa bila g(x) ≤ f(x) ≤ h(x) pada suatu selang sekitar a kecuali mungkin di a, dan lim g = lim h = L, maka lim f = L juga. penjepit bawah g(x) = −x²; penjepit atas h(x) = x²; fungsi tengah f(x) = x² sin(1/x) dengan x ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis −x² ≤ x² sin(1/x) ≤ x² untuk x ≠ 0, lalu hitung limit kedua penjepitnya yaitu −0² = 0 dan 0² = 0, kemudian terapkan teoremanya dan simpulkan limit fungsi tengahnya 0, selanjutnya uji pada x = 0,1 yang memberi −0,01 ≤ −0,00544021 ≤ 0,01</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai x² sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,1 memberi −0,00544021 dan x = 0,01 memberi −0,00005064; contoh kedua memakai kedua penjepitnya yang berlaku pada selang (−0,1; 0,1) tanpa titik nol dengan −x² = −0,01 dan x² = 0,01 di ujung selang. Latihan: tentukan lim x→0 x² sin(1/x) memakai teorema apit.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema dinyatakan lalu dipakai pada satu fungsi berosilasi, sedangkan pembuktian teorema yang bersandar pada sifat kelengkapan tidak diturunkan di subbab ini. Ketaksamaan penjepit hanya dituntut pada selang sekitar titik, sedangkan pembuktian teorema apit dari sifat kelengkapan tidak dibahas di sini karena tuntas di: Buku 39 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Bab 4 buku ini menyediakan kerangka argumentasi sahnya, sedangkan pertidaksamaan segitiga sebagai alat penaksir jarak dijelaskan di Buku 01 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut ketaksamaan penjepit berlaku untuk semua x real padahal cukup pada selang sekitar titik; memakai dua penjepit yang limitnya berbeda lalu tetap menyimpulkan limit fungsi tengah; melupakan syarat x ≠ 0 pada fungsi yang memuat 1/x</p>

  </details>

  <details>
  <summary><h3>B. Memilih dua fungsi penjepit yang limitnya sudah diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pemilihan dua fungsi penjepit yang limitnya sudah diketahui lebih dulu, karena teorema apit hanya bekerja bila kedua ujungnya menuju bilangan yang sama</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber penjepit dari keterbatasan fungsi trigonometri</li>
    <li>Penjepit berbentuk polinomial</li>
    <li>Pemeriksaan bahwa kedua limit ujungnya benar-benar sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjepit sah adalah pasangan fungsi yang limitnya di titik itu sama dan yang ketaksamaannya benar pada suatu selang sekitar titik tersebut. |sin(1/x)| ≤ 1 untuk x ≠ 0 sehingga −x² ≤ x² sin(1/x) ≤ x²; pasangan lainnya cos x ≤ sin x / x ≤ 1 untuk 0 < |x| < π/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama mulai dari −1 ≤ sin(1/x) ≤ 1, lalu kalikan ketiga ruas dengan x² yang tidak negatif sehingga −x² ≤ x² sin(1/x) ≤ x², kemudian hitung limit kedua ujungnya yaitu 0 dan 0, selanjutnya bandingkan dengan pasangan cos x ≤ sin x / x ≤ 1 yang pada x = 0,1 memberi 0,99500417 ≤ 0,99833417 ≤ 1 dan simpulkan kedua ujungnya menuju 1</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai penjepit ±x² yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi −0,0001 ≤ −0,00005064 ≤ 0,0001; contoh kedua memakai penjepit cos x dan 1 yang berlaku untuk 0 < |x| < π/2 dengan x = 0,01 memberi 0,99995000 ≤ 0,99998333 ≤ 1. Latihan: tentukan lim x→0 x cos(1/x) dan sebutkan kedua fungsi pengapitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Dua pasangan penjepit dibandingkan pada satu fungsi sasaran, sedangkan penentuan limit fungsi rasional di tak hingga tidak diturunkan di subbab ini. Fungsi sasarannya berupa faktor terbatas yang dikalikan faktor menuju nol dengan x² ≥ 0 sehingga tanda tidak berbalik, sedangkan perilaku fungsi rasional di tak hingga tidak dibahas di sini karena tuntas di: bab perilaku tak hingga dua arah yang didefinisikan pada Bab 12 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menyatakan syarat teoremanya, sedangkan suku, koefisien, dan derajat polinomial sebagai sumber penjepit dijelaskan di Buku 01 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih penjepit yang limitnya tidak sama sehingga teorema apit tidak dapat dipakai; mengalikan ketaksamaan dengan faktor yang bisa negatif tanpa membalik tandanya; memakai |sin(1/x)| ≤ 1 lalu menyimpulkan limit sin(1/x) ada</p>

  </details>

  <details>
  <summary><h3>C. Rantai luas pada lingkaran satuan sebagai sumber ketaksamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rantai ketaksamaan dari perbandingan luas pada lingkaran satuan, karena pola inilah yang menjadi sumber penjepit bagi banyak limit trigonometri</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga daerah pada lingkaran satuan, perbandingan luasnya</li>
    <li>Perubahan rantai luas menjadi rantai ketaksamaan bagi sinus, x, dan tangen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daerah juring adalah daerah yang dibatasi dua jari-jari dan sebuah busur, dan pada lingkaran satuan berjari-jari 1 luas juring bersudut x radian sama dengan x/2. sin x < x < tan x untuk 0 < x < π/2; setelah dibagi sin x diperoleh 1 < x/sin x < 1/cos x; bentuk setaranya cos x < sin x / x < 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan luas segitiga dalam sin x/2 ≤ luas juring x/2 ≤ luas segitiga luar tan x/2, lalu kalikan ketiga ruas dengan 2 sehingga sin x < x < tan x, kemudian bagilah dengan sin x yang positif sehingga 1 < x/sin x < 1/cos x, selanjutnya balikkan pecahannya dan simpulkan cos x < sin x / x < 1 yang pada x = 0,1 memberi 0,99500417 < 0,99833417 < 1</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai rantai sin x < x < tan x yang berlaku untuk 0 < x < π/2 dengan x = 0,1 memberi 0,09983342 < 0,1 < 0,10033467; contoh kedua memakai rantai cos x < sin x / x < 1 yang berlaku pada selang sama dengan x = 0,001 memberi 0,99999950 < 0,99999983 < 1. Latihan: tentukan lim x→0 (1 − cos x)/x² dengan mengalikan sekawan 1 + cos x.</p>
  <h4>Batas Cakupan</h4>
  <p>Rantai luas diturunkan sampai bentuk cos x ≤ sin x / x ≤ 1, sedangkan pembuktian identitas trigonometri yang lebih luas tidak dikerjakan di subbab ini. Sudut diukur dalam radian dan x berada pada selang 0 < x < π/2, sedangkan penurunan identitas trigonometri kerja kalkulus yang dipakai sebagai alat tidak dibahas di sini karena tuntas di: Buku 01 Bab 15 sampai Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menyediakan bentuk teoremanya, sedangkan panjang busur s = rθ dan luas juring lingkaran dijelaskan di Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rantai luas untuk x negatif tanpa menyesuaikan arah ketaksamaannya; membagi dengan sin x tanpa memastikan sin x positif pada selang yang dipakai; mengukur sudut dalam derajat sehingga luas juring tidak lagi x/2</p>

  </details>

  <details>
  <summary><h3>D. Penolakan usulan penjepit dengan mencari tempat ketaksamaan berbalik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penolakan sebuah usulan penjepit dengan menemukan bagian selang tempat ketaksamaannya berbalik, karena penjepit yang cacat menghasilkan kesimpulan yang cacat</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian arah ketaksamaan pada x positif dan x negatif</li>
    <li>Pemakaian sifat ganjil sinus</li>
    <li>Penulisan alasan penolakan secara ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjepit cacat adalah pasangan fungsi yang ketaksamaannya benar di sebagian selang tetapi berbalik di bagian lain, sehingga teorema apit tidak berlaku pada selang itu. usulan sin x < x untuk x ≠ 0 diuji pada x = 0,1 dan pada x = −0,1; sifat ganjilnya ditulis sin(−x) = −sin x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uji usulan sin x < x untuk x ≠ 0 pada x = 0,1 yang memberi 0,09983342 < 0,1 sehingga benar, lalu uji pada x = −0,1 yang memberi sin(−0,1) = −0,09983342 sedangkan ruas kanannya −0,1, kemudian simpulkan −0,09983342 > −0,1 sehingga ketaksamaannya berbalik, selanjutnya batasi pemakaian usulan itu pada x > 0</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai x = 0,1 yang berlaku untuk x > 0 dengan sin 0,1 = 0,09983342 sehingga usulan penjepit sin x < x benar; contoh kedua memakai x = −0,1 yang berlaku untuk x < 0 dengan sin(−0,1) = −0,09983342 sehingga usulan itu berbalik dan harus ditolak. Latihan: tentukan lim x→0 x sin(1/x²) dan jelaskan mengapa batasnya nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Satu usulan penjepit diuji pada dua titik yang simetris, sedangkan penggolongan lengkap fungsi genap dan fungsi ganjil tidak diulang di subbab ini. Pengujian dilakukan pada selang simetris sekitar nol, sedangkan pemakaian simetri untuk menyederhanakan lukisan kurva tidak dibahas di sini karena tuntas di: Buku 01 Bab 14 pada kaitan simetri dengan kemudahan melukis kurva.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C di bab ini menurunkan rantai yang benar, sedangkan uji aljabar fungsi ganjil yang menjelaskan pembalikan itu dikerjakan di Buku 01 Bab 14. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji penjepit hanya pada x positif lalu memakainya pada selang yang memuat x negatif; mengabaikan sifat ganjil sinus sehingga arah ketaksamaannya terlewat; tetap menerapkan teorema apit walaupun salah satu ketaksamaannya gagal</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: osilasi teredam pada x sin(1/x)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema apit pada fungsi yang berosilasi tanpa henti tetapi amplitudonya teredam oleh faktor yang menuju nol, sehingga limitnya tetap ada</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi x sin(1/x) beserta penjepitnya</li>
    <li>Perhitungan nilai pada tiga masukan yang mengecil</li>
    <li>Pembedaannya dari osilasi yang tidak teredam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Osilasi teredam adalah keadaan ketika faktor pembatasnya menuju nol sedangkan faktor berosilasinya tetap terbatas, sehingga hasil kalinya tersapu menuju nol. f(x) = x sin(1/x) dengan x ≠ 0; penjepitnya −|x| ≤ x sin(1/x) ≤ |x| yang diperoleh dari |sin(1/x)| ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis |sin(1/x)| ≤ 1 untuk x ≠ 0, lalu kalikan dengan |x| yang tidak negatif sehingga −|x| ≤ x sin(1/x) ≤ |x|, kemudian hitung limit kedua penjepitnya yaitu 0 dan 0, selanjutnya uji pada x = 0,1 yang memberi −0,1 ≤ −0,05440211 ≤ 0,1 dan simpulkan limitnya 0</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai x sin(1/x) yang berlaku untuk x ≠ 0 dengan x = 0,01 memberi −0,00506366 dan x = 0,001 memberi 0,00082688; contoh kedua memakai kedua penjepitnya yang berlaku pada selang (−0,01; 0,01) tanpa titik nol dengan −|x| = −0,01 dan |x| = 0,01 di ujung selang. Latihan: jelaskan mengapa teorema apit gagal diterapkan pada f(x) = 1/x di sekitar x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Peredaman orde satu dikerjakan penuh dengan angka, sedangkan osilasi yang tidak teredam beserta ketiadaan limitnya tidak diturunkan di subbab ini. Faktor peredamnya berupa pangkat satu dari x, sedangkan osilasi tanpa peredaman yang membuat limitnya tidak ada tidak dibahas di sini karena tuntas di: Buku 03 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A di bab ini menyatakan teorema yang memayunginya, sedangkan lingkaran satuan sebagai sumber keterbatasan sinus dijelaskan di Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.3 teorema apit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limit sin(1/x) ada hanya karena hasil kalinya menuju nol; memakai penjepit −1 ≤ x sin(1/x) ≤ 1 yang kedua ujungnya tidak menuju nol; mengabaikan tanda negatif pada nilai fungsi ketika memeriksa ketaksamaannya</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Limit trigonometri khusus dan syarat radian</h2></summary>

<p><strong>Catatan:</strong> Tiga limit baku pada fungsi trigonometri di titik nol diturunkan, yaitu bentuk sinus per x, kosinus, dan tangen, lengkap dengan penyesuaian argumen dan koefisiennya, serta keharusan mengukur sudut dalam radian agar ketaksamaan penjepit tetap sah, dan pembaca dapat memperoleh nilai ketiganya pada argumen yang sudah disetel dan menjelaskan mengapa bentuk baku itu gagal ketika derajat yang dipakai, dan identitas trigonometri tidak diturunkan di bab ini. Identitas trigonometri tidak diturunkan di sini karena penurunannya tuntas di: Buku 01 Bab 15 sampai Bab 16; penjepit geometrisnya disediakan oleh Bab 6 buku ini.</p>

  <details>
  <summary><h3>A. Limit sinus x per x dari rantai luas dan teorema apit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai limit sinus x per x di titik nol dengan memasang rantai luas ke dalam teorema apit, sekaligus menegaskan bahwa kesimpulannya berupa limit dua sisi karena fungsinya genap</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan penjepit kosinus di kiri dan konstanta satu di kanan, limit kedua ujungnya</li>
    <li>Penerapan teorema apit pada fungsi tengah</li>
    <li>Perluasan hasilnya ke x negatif lewat kegenapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku pertama adalah pernyataan lim x menuju 0 dari sin x / x = 1 yang hanya sah pada argumen radian dan hanya boleh dipakai bila pembilang serta penyebutnya sama-sama menuju nol. penjepitnya cos x < sin x / x < 1 untuk 0 < |x| < π/2; bentuk bakunya ditulis lim sin x / x = 1 ketika x menuju 0; kegenapannya sin(−x)/(−x) = sin x / x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil rantai cos x < sin x / x < 1 yang sah untuk 0 < x < π/2, lalu hitung limit kedua ujungnya yaitu lim cos x = 1 dan lim 1 = 1, kemudian terapkan teorema apit sehingga lim sin x / x = 1 dari arah kanan, selanjutnya pakai kegenapan sin(−x)/(−x) = sin x / x untuk memperluas hasilnya ke arah kiri, dan uji pada x = 0,05 yang memberi 0,99875026 < 0,99958339 < 1</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai penjepit cos x < sin x / x < 1 yang berlaku untuk 0 < x < π/2 dengan x = 0,05 sehingga 0,99875026 < 0,99958339 < 1 dan kedua ujungnya berjarak 0,00124974; contoh kedua memakai x = −0,2 yang berlaku pada wilayah negatif sehingga sin(−0,2)/(−0,2) = 0,99334665 sama persis dengan nilainya di x = 0,2. Latihan: tentukan lim x→0 sin 3x/x.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan dikerjakan sampai nilai limitnya berupa angka pasti, sedangkan pembuktian rantai luas dari perbandingan tiga daerah pada lingkaran tidak diulang di subbab ini. Seluruh sudut diukur dalam radian karena luas juring x/2 hanya berlaku pada satuan itu, sedangkan penentuan nilai fungsi trigonometri dari lingkaran satuan tidak dibahas di sini karena tuntas di: Buku 01 Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Rantai ketaksamaan yang menjadi sumber penjepitnya diturunkan di Bab 6 buku ini, sedangkan sifat genap dan ganjil yang memperluas limitnya ke arah kiri dijelaskan di Buku 01 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk baku sinus x per x pada argumen yang tidak menuju nol sehingga hasilnya bukan satu; melupakan bahwa rantai penjepit hanya sah ketika sudutnya dinyatakan dalam radian; menyimpulkan limitnya hanya satu arah padahal kegenapan fungsinya menjamin kedua arah</p>

  </details>

  <details>
  <summary><h3>B. Limit kosinus dan bentuk selisih satu kurang kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan nilai limit kosinus di titik nol lalu menurunkan dua bentuk selisih satu kurang kosinus yang sering tampil sebagai pembilang, yaitu yang dibagi x dan yang dibagi x kuadrat</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit kosinus dari ujung kiri penjepit</li>
    <li>Pengubahan selisih menjadi kuadrat sinus sudut paruh</li>
    <li>Pembagian dengan x dan dengan x kuadrat</li>
    <li>Orde kecilnya selisih itu terhadap x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih satu kurang kosinus adalah ungkapan 1 − cos x yang menuju nol dari arah positif, dan sebutan orde dua baginya berarti selisih itu sebanding dengan x²/2 ketika x mengecil. lim cos x = 1 ketika x menuju 0; identitasnya 1 − cos x = 2 sin²(x/2); kedua bentuknya lim (1 − cos x)/x = 0 dan lim (1 − cos x)/x² = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis 1 − cos x = 2 sin²(x/2), lalu bagi kedua ruas dengan x² sehingga (1 − cos x)/x² = 2 sin²(x/2)/x², kemudian susun ulang ruas kanannya menjadi setengah dari kuadrat sin(x/2) dibagi (x/2), selanjutnya terapkan bentuk baku pertama pada argumen x/2 yang juga menuju nol dan simpulkan limitnya 1/2, terakhir uji pada x = 0,1 yang memberi (1 − cos 0,1)/0,01 = 0,49958347</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai (1 − cos x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,1 sehingga hasilnya 0,49958347 dan sudah berjarak 0,00041653 dari 1/2; contoh kedua memperkecil masukan menjadi x = 0,02 yang berlaku pada syarat yang sama sehingga hasilnya 0,49998333. Latihan: tentukan lim x→1 sin(x − 1)/(x − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Kedua bentuk selisih diturunkan sampai nilainya berupa pecahan pasti, sedangkan penaksiran orde yang lebih tinggi tidak disinggung di subbab ini. Identitas sudut paruh dipakai sebagai alat yang sudah terbukti kebenarannya, sedangkan penurunannya dari identitas sudut rangkap tidak dibahas di sini karena tuntas di: Buku 01 Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk baku pertama yang menjadi bahan penyusunnya ditetapkan di Subbab A di bab ini, sedangkan identitas kerja kalkulus yang memuat sudut paruh dijelaskan di Buku 01 Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih satu kurang kosinus dengan x lalu mengharapkan hasilnya setengah padahal bentuk itu menuju nol; mengganti 1 − cos x dengan x²/2 pada masukan yang besar sehingga taksirannya meleset jauh; lupa menuliskan syarat x ≠ 0 pada kedua bentuk selisih itu</p>

  </details>

  <details>
  <summary><h3>C. Limit tangen dan batas tempatnya terdefinisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai limit tangen x per x di titik nol dari dua bentuk yang sudah ada, sekaligus menandai tempat fungsi tangen tidak terdefinisi agar bentuk itu tidak dipakai di luar wilayahnya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian tangen menjadi hasil bagi sinus dan kosinus</li>
    <li>Pemakaian bentuk baku pertama bersama limit kosinus</li>
    <li>Pendaftaran titik yang mengeluarkan tangen dari domainnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik luar domain adalah nilai masukan yang membuat penyebut sebuah hasil bagi lenyap, dan bagi fungsi tangen titik itu berupa π/2 ditambah kelipatan bilangan bulat dari π. tan x = sin x / cos x; bentuk bakunya lim tan x / x = 1 ketika x menuju 0; domainnya x ≠ π/2 + kπ dengan k bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uraikan tan x / x = (sin x / x)(1 / cos x) untuk x ≠ 0 dan cos x ≠ 0, lalu pakai bentuk baku pertama sehingga sin x / x menuju 1, kemudian pakai limit kosinus di titik nol sehingga 1 / cos x juga menuju 1, selanjutnya kalikan kedua hasilnya dan simpulkan limit tangen x per x sama dengan satu, terakhir uji pada x = 0,05 yang memberi sin x / x = 0,99958339 dan 1 / cos x = 1,00125130 sehingga hasil kalinya = 1,00083417</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai tan x / x yang berlaku untuk 0 < |x| < π/2 dengan x = 0,05 sehingga tan 0,05 = 0,05004171 dan hasil baginya 1,00083417; contoh kedua mengambil x = 1,57 yang berlaku sangat dekat dengan titik luar domain karena π/2 = 1,57079633 sehingga tan 1,57 = 1255,7656 dan bentuk bakunya jelas tidak berlaku di situ. Latihan: tentukan lim x→0 tan 2x/(5x).</p>
  <h4>Batas Cakupan</h4>
  <p>Limitnya diturunkan sampai angka pasti dan wilayah pakainya ditandai, sedangkan perilaku tangen yang membesar tanpa batas di dekat titik luar domainnya tidak ditelaah di subbab ini. Fungsi tangen hanya dipakai pada selang yang memuat nol tetapi tidak memuat π/2, sedangkan penentuan domain alami sebuah hasil bagi fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Limit kosinus yang menjadi bahan penyusunnya ditetapkan di Subbab B di bab ini, sedangkan nilai fungsi trigonometri yang dibaca dari lingkaran satuan dijelaskan di Buku 01 Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bentuk baku tangen x per x di dekat π/2 padahal fungsinya membesar tanpa batas di sana; mengurai tangen lalu membaginya dengan kosinus yang sedang bernilai nol; menganggap domain tangen seluruh bilangan real hanya karena sinus dan kosinus terdefinisi di mana-mana</p>

  </details>

  <details>
  <summary><h3>D. Penyesuaian argumen dan koefisien pada ketiga bentuk baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyetelan argumen dan koefisien agar sebuah bentuk yang tampak berbeda dapat dikembalikan ke salah satu dari tiga bentuk baku, termasuk mengenali kegagalannya ketika sudut diukur dalam derajat</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian peubah pada argumen berkelipatan</li>
    <li>Penyesuaian koefisien pembilang dan penyebut</li>
    <li>Penerapan pada ketiga bentuk baku</li>
    <li>Perbandingan hasilnya ketika satuan derajat yang dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Argumen berkelipatan adalah susunan seperti sin kx atau tan kx dengan k sebuah konstanta, dan penyetelannya berarti mengalikan lalu membagi dengan k agar bentuk bakunya muncul utuh. penggantiannya u = kx sehingga u menuju nol ketika x menuju nol; ketiga hasilnya lim sin kx / x = k, lim tan kx / x = k, dan lim (1 − cos kx)/x² = k²/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama misalkan u = kx sehingga u menuju nol bersama x, lalu tulis sin kx / x = k sin u / u dan simpulkan limitnya k, kemudian terapkan pola yang sama pada tan kx / x = k, selanjutnya untuk (1 − cos kx)/x² keluarkan faktor k² dan peroleh k²/2, terakhir uji sin 3x / (2x) pada x = 0,1 yang memberi 1,47760103 menuju 3/2 = 1,5</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai (1 − cos 4x)/x² yang berlaku untuk x ≠ 0 dengan x = 0,05 sehingga hasilnya 7,97336886 dan menuju 8; contoh kedua memakai sudut dalam derajat yaitu sin x° / x yang berlaku pada satuan derajat dengan x = 0,1 sehingga hasilnya 0,01745328 menuju π/180 = 0,01745329 dan bukan menuju satu. Latihan: tentukan lim x→0 (sin 2x · sin 3x)/x².</p>
  <h4>Batas Cakupan</h4>
  <p>Tiga keluarga bentuk berkelipatan dikerjakan sampai nilainya berupa pecahan pasti, sedangkan penurunan syarat sah sebuah penggantian peubah pada limit tidak dikerjakan di subbab ini. Penggantian peubah pada limit dipakai sebagai alat yang sah tanpa dibuktikan di sini, sedangkan keabsahan limit fungsi komposisi beserta syarat pada fungsi luarnya tidak dibahas di sini karena tuntas di: bab hukum aljabar limit yang didefinisikan pada Bab 11 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk tak tentu trigonometri yang memakai ketiga hasil ini dikerjakan di Bab 5 buku ini, sedangkan penguraian sebuah fungsi menjadi komposisi dua fungsi yang lebih sederhana dijelaskan di Buku 01 Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetel pembilang tanpa menyetel penyebut sehingga faktor k hilang dari hasil akhir; mengganti peubah lalu lupa bahwa batas pendekatannya ikut berubah; tetap mengharapkan nilai satu ketika sudutnya dinyatakan dalam derajat padahal hasilnya π/180</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi sinc dan nilai yang harus didefinisikan ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelaah fungsi sinc yang tidak memiliki nilai di titik nol walaupun limitnya ada, lalu menetapkan nilai pengganti yang menutup lubang pada kurva fungsi itu</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk tak tentu pada fungsi sinc</li>
    <li>Nilai limit yang menjadi calon pengganti</li>
    <li>Galat antara nilai fungsi dan nilai pengganti itu</li>
    <li>Letak nol-nol fungsi sinc yang lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sinc adalah hasil bagi sin x / x yang domain aslinya menyingkirkan nol, dan nilai yang harus didefinisikan ulang adalah nilai di titik itu yang dipilih sama dengan limitnya. sinc(x) = sin x / x untuk x ≠ 0; bentuk tak tentunya di titik nol berupa sin 0 dibagi 0; nilai pengganti yang dipilih sinc(0) = 1; nol-nolnya di x = ±π dan x = ±2π.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa sinc(0) yang memberi sin 0 dibagi 0 sehingga tidak terdefinisi, lalu hitung limitnya memakai bentuk baku pertama dan peroleh 1, kemudian tetapkan sinc(0) = 1 sebagai nilai pengganti, selanjutnya ukur galatnya pada x = 0,2 yang memberi 1 − 0,99334665 = 0,00665335, dan simpulkan galat itu mengecil menjadi 0,00006667 ketika x = 0,02</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai sinc(x) yang berlaku untuk x ≠ 0 dengan x = 0,02 sehingga nilainya 0,99993333 dan hanya berbeda 0,00006667 dari nilai pengganti; contoh kedua mengambil x = π yang berlaku pada nol pertama fungsi dengan sin π = 0 sehingga sinc(π) = 0 padahal π = 3,14159265 bukan titik lubang. Latihan: jelaskan mengapa lim x→0 sin x°/x tidak sama dengan 1 bila sudut dinyatakan dalam derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Penelaahan berhenti pada penetapan satu nilai pengganti di titik nol, sedangkan penggolongan kecacatan kurva secara menyeluruh tidak dikerjakan di subbab ini. Fungsi sinc hanya ditelaah dalam bentuk tidak ternormalisasi di sekitar titik nol, sedangkan penggolongan diskontinuitas terhapuskan beserta cara pengisian lubangnya tidak dibahas di sini karena tuntas di: bab kekontinuan satu titik yang didefinisikan pada Bab 9 buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai pengganti di titik nol seluruhnya bergantung pada bentuk baku yang diturunkan di Subbab A di bab ini, sedangkan titik lubang terhapuskan pada fungsi rasional sebagai pembanding aljabarnya dijelaskan di Buku 01 Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.4 limit trigonometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut sinc(0) = 1 sebagai nilai asli fungsi padahal nilai itu hasil sebuah penetapan ulang; mengira lubang di titik nol membuat limit fungsi sinc tidak ada; menyamakan fungsi sinc dengan fungsi sinus sehingga nol-nolnya dianggap berada di tempat yang sama</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema nilai antara dan keberadaan akar</h2></summary>

<p><strong>Catatan:</strong> Sifat nilai antara pada fungsi yang kontinu di selang tertutup dipakai untuk memastikan keberadaan akar, mempersempit letaknya lewat tabel tanda, dan membuktikan adanya akar real bagi polinomial berderajat ganjil, dan pembaca dapat memutuskan bahwa sebuah akar real ada di dalam selang yang ditentukan, memperkecil selang itu, dan menjelaskan mengapa teorema tidak berbicara apa pun di luar syaratnya, dan kekontinuan diterima lebih dulu sebagai syarat, dan teorema tidak berlaku ketika syarat itu terputus di tengah selang. Kekontinuan diterima sebagai syarat teorema; syarat itu didefinisikan pada Bab 9 buku ini, dan kepastian selang bersarang dituntaskan di Buku 39 Bab 1, Bab 4, dan Bab 5.</p>

  <details>
  <summary><h3>A. Bunyi teorema nilai antara dan syarat selang tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan teorema nilai antara sebagai jaminan keberadaan akar bagi fungsi kontinu yang berganti tanda di ujung selang tertutup, sekaligus menegaskan bahwa yang dijamin hanyalah keberadaan dan bukan jumlahnya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi teorema beserta ketiga syaratnya</li>
    <li>Peran selang tertutup dan kekontinuan di seluruh bagiannya</li>
    <li>Arti pergantian tanda pada kedua ujung</li>
    <li>Pernyataan tegas tentang apa yang tidak dijanjikan teorema</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar adalah nilai c yang membuat f(c) = 0; selang tertutup memuat kedua ujungnya; pergantian tanda berarti nilai fungsi di kedua ujung berlainan tanda sehingga hasil kalinya negatif. selang tertutup ditulis [a; b] dengan a < b; pergantian tanda ditulis f(a) × f(b) < 0; kesimpulan keberadaannya ditulis ada c di dalam (a; b) sehingga f(c) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bahwa fungsinya kontinu pada [a; b], lalu hitung f(a) dan f(b), kemudian uji tanda hasil kalinya yaitu f(a) × f(b) < 0, selanjutnya simpulkan ada satu c di dalam (a; b) dengan f(c) = 0, dan terakhir catat bahwa teorema tidak memberi nilai c melainkan hanya keberadaannya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1) = −1 dan f(2) = 2 sehingga hasil kalinya −2 dan teorema menjamin satu akar di antara keduanya, yaitu 1,41421356; contoh kedua memakai g(x) = 1/x pada selang yang sama dan menunjukkan syaratnya gagal karena g tidak terdefinisi di x = 0. Latihan: tunjukkan bahwa x³ − 2x − 5 = 0 mempunyai akar di antara 2 dan 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan sebuah akar, sedangkan penurunannya dari sifat kelengkapan bilangan real tidak dikerjakan pada subbab ini. Kekontinuan pada seluruh selang diterima sebagai syarat yang sudah dipenuhi lebih dulu, dan penurunan teorema ini dari sifat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: Buku 39 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Lingkungan berlubang dan selang buka yang menjadi tempat pendekatan nilainya didefinisikan pada Bab 3 buku ini, sedangkan sifat kelengkapan yang menjamin kebenaran teorema ini dituntaskan di Buku 39 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema pada selang buka sehingga jaminan keberadaannya hilang; menganggap pergantian tanda sebagai jaminan bahwa akarnya tunggal padahal teorema tidak mengatakan itu; memeriksa kekontinuan hanya pada kedua ujung selang lalu melewatkan seluruh bagian dalamnya</p>

  </details>

  <details>
  <summary><h3>B. Pemisahan letak akar melalui tabel tanda pada ujung subselang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah jaminan keberadaan akar menjadi perkiraan letak yang makin sempit dengan membagi selang berulang kali dan mempertahankan subselang yang kedua ujungnya masih berganti tanda</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian selang pada titik tengahnya</li>
    <li>Penyusunan tabel tanda dari nilai kedua ujung</li>
    <li>Aturan pemilihan subselang yang dipertahankan</li>
    <li>Penghentian ketika lebarnya sudah cukup kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tengah adalah rata-rata kedua ujung selang; tabel tanda adalah daftar nilai fungsi pada ujung tiap subselang beserta tandanya; lebar selang adalah selisih ujung kanan dan ujung kirinya. titik tengah ditulis m = (a + b)/2; lebar selang sesudah n langkah adalah lebar awalnya dibagi 2 sebanyak n kali; syarat subselang yang dipertahankan ditulis f(a) × f(m) < 0 atau f(m) × f(b) < 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung titik tengah m = (a + b)/2, lalu evaluasi f(m), kemudian uji tanda hasil kali f(a) × f(m); bila negatif maka akarnya berada di [a; m], selanjutnya ganti ujung kanan dengan m dan ulangi langkah itu, lalu hentikan bila lebar selangnya sudah di bawah toleransi yang diminta</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memisahkan akar f(x) = x² − 2 pada selang tutup [1; 2] dengan f(1,5) = 0,25 sehingga hasil kali f(1) × f(1,5) = −0,25 dan akarnya pindah ke [1; 1,5], lalu f(1,25) = −0,4375 memindahkannya lagi ke [1,25; 1,5]; contoh kedua melanjutkan sampai f(1,4375) = 0,06640625 sehingga untuk toleransi 0,0625 selangnya tinggal [1,375; 1,4375]. Latihan: tentukan selang yang memuat akar x³ + x − 1 = 0 memakai teorema nilai antara.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode bagi dua dikerjakan sampai lebar selangnya berada di bawah batas yang ditetapkan pembaca, sedangkan jaminan konvergensinya sebagai proses tak berhingga tidak dibuktikan di sini. Fungsi yang dipisah letak akarnya diasumsikan kontinu pada seluruh selang yang dikerjakan, dan penyederhanaan bentuk pecahan yang sering diperlukan sebelum tabel tanda disusun tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Dugaan numerik dari tabel nilai dua arah yang menjadi pendahulu metode ini disusun pada Bab 1 buku ini, sedangkan pembacaan akar beserta multiplisitasnya dari bentuk kurva polinomial dijelaskan di Buku 01 Bab 20. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti kedua ujung selang sekaligus sehingga akar yang sudah terkurung hilang; berhenti membagi sebelum lebar selangnya mencapai toleransi yang ditetapkan; memakai titik tengah yang nilai fungsinya tidak dievaluasi sehingga tabel tandanya kosong</p>

  </details>

  <details>
  <summary><h3>C. Keberadaan akar real bagi polinomial berderajat ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa setiap polinomial berderajat ganjil dengan koefisien real pasti memiliki sekurang-kurangnya satu akar real, karena tanda nilainya di kedua ujung yang jauh selalu berlawanan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku suku berderajat tertinggi di kedua arah</li>
    <li>Pemilihan selang yang cukup lebar agar tandanya berlawanan</li>
    <li>Penerapan teorema nilai antara pada selang itu</li>
    <li>Arti kesimpulannya bagi jumlah akar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat polinomial adalah pangkat tertinggi di antara suku-sukunya; suku utama adalah suku berderajat tertinggi itu; akar real adalah bilangan real c yang membuat p(c) = 0. polinomialnya ditulis p(x) berderajat n dengan n ganjil; pernyataan keberadaannya ditulis ada c ∈ ℝ sehingga p(c) = 0; tanda kedua ujungnya ditulis p(M) > 0 dan p(−M) < 0 untuk M yang cukup besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil polinomial p(x) berderajat ganjil, lalu pilih M yang cukup besar sehingga p(M) > 0 dan p(−M) < 0, kemudian uji tanda hasil kalinya yaitu p(−M) × p(M) < 0, selanjutnya terapkan teorema pada selang [−M; M], dan simpulkan ada c dengan p(c) = 0</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai p(x) = x³ + 2x + 1 dengan p(−1) = −2 dan p(0) = 1 sehingga akarnya ada di dalam selang tutup [−1; 0], lalu pengecilan memberi p(−0,5) = −0,125 dan p(−0,4) = 0,136 sehingga akarnya berada di [−0,5; −0,4]; contoh kedua memakai q(x) = x³ − 3x + 1 dengan q(0) = 1 dan q(1) = −1 untuk selang [0; 1]. Latihan: tunjukkan bahwa f(x) = x² − 4x + 1 bernilai nol di antara 0 dan 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Argumen dikerjakan sampai jaminan satu akar real diperoleh, sedangkan penghitungan seluruh akar dan faktorisasi tuntas polinomialnya tidak dikerjakan pada subbab ini. Koefisien polinomialnya real dan derajatnya ganjil, sedangkan faktorisasi tuntas atas bilangan real beserta peran pasangan akar kompleks konjugat tidak dibahas di sini karena tuntas di: Buku 01 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat selang tertutup dan arti pergantian tanda yang dipakai di sini adalah syarat yang sama dengan Subbab A di bab ini, sedangkan pengertian derajat, suku, dan koefisien polinomial dijelaskan di Buku 01 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa akar realnya tepat satu padahal teorema hanya menjamin sekurang-kurangnya satu; memakai polinomial berderajat genap lalu mengharap tanda kedua ujungnya berlawanan; memilih selang yang terlalu sempit sehingga kedua ujungnya bertanda sama dan teoremanya tidak dapat dipakai</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan teorema ketika kekontinuan terputus di tengah selang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa pergantian tanda saja tidak cukup, karena tanpa kekontinuan di dalam selang kesimpulan teorema dapat gagal total walaupun kedua ujungnya bertanda lawan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua contoh penyangkal berupa fungsi yang tidak terdefinisi di tengah selang dan fungsi yang aturannya meloncat</li>
    <li>Penelusuran syarat mana yang gagal pada masing-masing contoh itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyangkal adalah contoh yang memenuhi sebagian syarat tetapi tidak menghasilkan kesimpulan teorema; terputus di tengah selang berarti ada titik di dalam (a; b) tempat fungsi tidak kontinu atau tidak terdefinisi. selang yang dipakai tetap [a; b] dengan a < b; kegagalannya ditandai oleh tidak adanya c di dalam (a; b) dengan f(c) = 0 walaupun f(a) × f(b) < 0 tetap terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis fungsi penyangkalnya beserta selangnya, lalu hitung f(a) dan f(b) dan pastikan hasil kalinya negatif, kemudian cari titik di dalam selang tempat fungsi itu tidak terdefinisi atau meloncat, selanjutnya uji apakah ada c dengan f(c) = 0, dan simpulkan syarat mana yang tidak dipenuhi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai g(x) = 1/x pada selang tutup [−1; 1] dengan g(−1) = −1 dan g(1) = 1 sehingga hasil kalinya −1, tetapi g tidak terdefinisi di x = 0 dan karenanya tidak punya akar; contoh kedua memakai fungsi yang bernilai −1 untuk x < 0 dan bernilai 1 untuk x ≥ 0 pada selang yang sama. Latihan: tentukan nilai c yang dijamin teorema nilai antara untuk f(x) = x² pada [0, 4] dengan nilai antara 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Kegagalan ditunjukkan dengan menghitung nilai kedua ujung dan memeriksa keabsahan fungsi di antara keduanya, tanpa penggolongan lengkap seluruh jenis kecacatan yang mungkin. Kedua contoh penyangkalnya memakai fungsi yang sudah dikenal pembaca, dan kepastian selang bersarang yang menjadi landasan teorema ini tidak dibahas di sini karena tuntas di: Buku 39 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Pola menolak sebuah klaim dengan menunjukkan syarat yang gagal dipenuhi mengikuti cara kerja Bab 4 buku ini, sedangkan notasi kurung kurawal untuk fungsi yang aturannya berganti dijelaskan di Buku 01 Bab 18. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pergantian tanda sebagai satu-satunya pemeriksaan lalu menyimpulkan akarnya pasti ada; memilih contoh penyangkal yang ternyata kontinu sehingga kegagalannya tidak tampak; lupa memeriksa apakah fungsinya terdefinisi di setiap titik dalam selang yang diuji</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: akar ganda dan tabel tanda yang tidak berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadarkan pembaca bahwa teorema nilai antara bekerja satu arah saja, sehingga tidak adanya pergantian tanda belum berarti tidak ada akar di dalam selang yang diperiksa</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar bermultiplisitas genap sebagai sumber kegagalan pembacaan tanda</li>
    <li>Bentuk kurva yang menyinggung sumbu tanpa memotongnya</li>
    <li>Cara lain yang harus dipakai untuk menemukan akar semacam itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar ganda adalah akar yang faktornya muncul lebih dari sekali pada faktorisasi; multiplisitas genap membuat kurva menyinggung sumbu; tabel tanda yang tidak berubah berarti kedua ujung subselang bertanda sama. akar ganda ditulis dari faktor (x − c)² sehingga fungsinya h(x) = (x − c)²; kedua ujung selangnya memberi h(a) > 0 dan h(b) > 0 walaupun di tengahnya h(c) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis fungsinya sebagai kuadrat sempurna h(x) = (x − c)², lalu hitung nilai kedua ujung selangnya, kemudian perhatikan bahwa keduanya positif sehingga hasil kalinya tidak negatif, selanjutnya uji titik di tengahnya yaitu h(c) = 0, dan simpulkan bahwa metode bagi dua tidak akan pernah menemukan akar itu</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai h(x) = (x − 1)² pada selang tutup [0; 2] dengan h(0) = 1 dan h(2) = 1 sehingga hasil kalinya 1 dan positif, padahal h(1) = 0 tepat di tengahnya; contoh kedua memeriksa h(0,5) = 0,25 dan h(1,5) = 0,25 untuk menunjukkan bahwa setiap subselang yang memuat akar ganda tetap bertanda sama. Latihan: jelaskan mengapa teorema nilai antara tidak menjamin akar f(x) = 1/x pada [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dikerjakan sampai pembaca mengenali tandanya pada tabel dan menyadari batas metode bagi dua, tanpa penurunan rumus umum multiplisitas sebuah akar polinomial. Fungsi yang dipakai tetap kontinu sehingga teoremanya tidak dilanggar sama sekali, dan uji akar rasional untuk menemukan akar semacam itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Tabel tanda pada ujung subselang yang tidak berubah ini adalah tabel yang sama dengan yang disusun di Subbab B di bab ini, sedangkan arti multiplisitas genap terhadap bentuk kurva dijelaskan di Buku 01 Bab 20. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 teorema nilai antara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada akar hanya karena tabel tandanya tidak berubah; menghapus akar ganda dari daftar penyelesaian karena tidak terlihat pada pemisahan letak; mengira metode bagi dua selalu menemukan setiap akar yang benar-benar ada di dalam selang</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kekontinuan satu titik dan klasifikasi diskontinuitas</h2></summary>

<p><strong>Catatan:</strong> Kekontinuan di sebuah titik ditegaskan sebagai kesamaan antara limit dan nilai fungsi, lalu kecacatan digolongkan menurut syarat mana dari tiga syarat itu yang gagal dipenuhi, dan pembaca mampu menguji tiga syarat kekontinuan pada titik yang diberikan, memisahkan kecacatan yang dapat dihapus dari yang tidak dapat dihapus, serta membaca keduanya pada kurva maupun pada rumus, dan kekontinuan per operasi fungsi dan kekontinuan keluarga fungsi elementer belum dikerjakan di bab ini.</p>

  <details>
  <summary><h3>A. Tiga syarat kekontinuan di satu titik dan cara mengujinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kekontinuan di satu titik sebagai kesamaan antara limit fungsi dan nilai fungsinya di titik itu, lalu memberi urutan pengujian tiga syarat yang dapat dijalankan pada rumus apa pun</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiga syarat itu satu per satu</li>
    <li>Urutan pemeriksaannya yang paling hemat</li>
    <li>Contoh kegagalan tiap syarat</li>
    <li>Penegasan bahwa kekontinuan selalu bersifat setempat pada satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontinu di titik a berarti ketiga syarat terpenuhi; nilai fungsi di a ditulis f(a); limit dua sisinya adalah nilai yang didekati dari kiri dan dari kanan; kecacatan adalah kegagalan salah satu syarat. ketiga syaratnya ditulis f(a) terdefinisi, lalu limit dua sisinya ada dan bernilai L, kemudian L = f(a); kegagalan syarat terakhirnya ditulis limit dua sisi ≠ f(a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah f(a) terdefinisi, lalu hitung limit dua sisinya dengan mendekati a dari kiri dan dari kanan, kemudian bandingkan keduanya yaitu apakah limit itu = f(a), selanjutnya uji tiap syarat satu per satu bila hasilnya tidak sama, dan simpulkan syarat mana yang gagal dipenuhi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menguji f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1,1) = 2,1 dan f(0,9) = 1,9 sehingga limitnya 2 tetapi f(1) tidak terdefinisi dan syarat pertama gagal; contoh kedua menguji g(x) = x² di a = 2 untuk fungsi yang memenuhi ketiganya karena g(2) = 4 dan limitnya juga 4. Latihan: tentukan titik ketakkontinuan f(x) = (x² − 1)/(x − 1) dan jenisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian dikerjakan sampai keputusan kontinu atau tidak kontinu diperoleh beserta syarat yang gagal, sedangkan pembuktian kekontinuan langsung dari definisi epsilon-delta tidak diulang. Fungsi yang diuji adalah fungsi satu peubah real bernilai real, dan penentuan domain keabsahan tempat fungsi semacam itu terdefinisi tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Limit dua sisi yang menjadi bahan syarat kedua diperoleh dari limit kiri dan limit kanan yang ditetapkan pada Bab 3 buku ini, sedangkan penentuan domain alami sebuah fungsi dari penyebut dan akarnya dijelaskan di Buku 01 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung limitnya lebih dulu tanpa memeriksa apakah nilai fungsinya di titik itu terdefinisi; menganggap kekontinuan di satu titik sebagai kekontinuan pada seluruh selang; menyamakan keberadaan limit dengan kekontinuan padahal syarat ketiganya bisa gagal</p>

  </details>

  <details>
  <summary><h3>B. Diskontinuitas terhapuskan dan pengisian lubang pada kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kecacatan yang masih dapat diperbaiki, yaitu lubang pada kurva yang timbul dari faktor sekutu, lalu menunjukkan cara mengisinya agar fungsinya menjadi kontinu di titik itu</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri aljabar lubang pada fungsi pecahan</li>
    <li>Koordinat titik yang hilang</li>
    <li>Pengisian nilai fungsi agar syarat terakhir terpenuhi</li>
    <li>Perubahan bentuk kurva sesudah pengisian itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diskontinuitas terhapuskan adalah kecacatan yang hilang begitu nilai fungsi di satu titik ditentukan ulang; lubang adalah titik yang koordinatnya muncul pada bentuk tersederhana tetapi tidak pada fungsi asal. lubang di x = a ditulis sebagai titik (a; L) dengan L adalah limit f(x) ketika x menuju a; fungsi hasil pengisian dinyatakan dengan syarat tambahan f(a) = L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sederhanakan fungsinya dengan membatalkan faktor sekutu, lalu hitung limit bentuk tersederhana itu di titik lubangnya, kemudian tetapkan nilai baru f(a) = L, selanjutnya uji ketiga syarat kekontinuan pada fungsi yang sudah diisi, dan simpulkan bahwa kecacatannya terhapus</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama mengisi lubang f(x) = (x² − 1)/(x − 1) di a = 1 dengan f(1) = 2 sehingga fungsi barunya kontinu dan cocok dengan f(1,01) = 2,01 serta f(0,9) = 1,9; contoh kedua memakai h(x) = (x² − 4)/(x − 2) untuk lubang di x = 2 yang koordinatnya (2; 4) karena h(2,1) = 4,1 dan h(1,9) = 3,9. Latihan: tentukan nilai k agar f(x) = (x² − 4)/(x − 2) untuk x ≠ 2 dan f(2) = k kontinu di x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengisian lubang dikerjakan sampai fungsi barunya kontinu di titik itu, sedangkan pembahasan apakah fungsi baru tersebut sama dengan fungsi asalnya di luar titik itu tidak dikerjakan. Pembatalan faktor sekutu hanya sah bila disertai syarat domain yang dicatat, dan pola faktorisasi yang dipakai untuk menemukan faktor sekutu itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk 0/0 yang menjadi sumber lubang ini diselesaikan dengan teknik yang dibangun pada Bab 5 buku ini, sedangkan titik lubang terhapuskan pada fungsi rasional dibahas tersendiri di Buku 01 Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi lubang dengan nilai sembarang yang tidak sama dengan limitnya sehingga kecacatannya berpindah jenis; menyatakan fungsi hasil pengisian sama dengan fungsi asal di seluruh domain; membatalkan faktor sekutu tanpa menuliskan syarat domain yang menyertainya</p>

  </details>

  <details>
  <summary><h3>C. Kekontinuan dari kiri dan dari kanan sebagai syarat terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan kekontinuan menjadi dua arah sehingga pembaca dapat memutuskan fungsi yang hanya kontinu dari kiri atau hanya dari kanan pada sebuah titik, terutama di ujung domain</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian kontinu kiri dan kontinu kanan</li>
    <li>Hubungan keduanya dengan kekontinuan dua sisi</li>
    <li>Penerapannya pada titik ujung domain</li>
    <li>Contoh fungsi yang memenuhi satu arah saja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontinu dari kiri di a berarti limit kiri sama dengan f(a); kontinu dari kanan berarti limit kanan sama dengan f(a); titik ujung domain hanya dapat didekati dari satu arah. limit kiri dan limit kanan ditulis terpisah sebagai dua nilai; syarat kontinu kiri ditulis limit kiri = f(a); syarat kontinu dua sisi ditulis limit kiri = limit kanan = f(a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah pendekatan yang tersedia di titik itu, lalu hitung limit dari arah kiri dan dari arah kanan secara terpisah, kemudian bandingkan masing-masing dengan f(a), selanjutnya uji apakah kedua kesamaan itu terpenuhi sekaligus, dan simpulkan fungsi itu kontinu kiri, kontinu kanan, atau kontinu dua sisi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai fungsi yang bernilai x² untuk x < 1 dan 3 − x untuk x ≥ 1 di titik a = 1 dengan limit kiri 1, limit kanan 2, dan f(1) = 2 sehingga fungsi itu kontinu dari kanan saja; contoh kedua memeriksa f(0,9) = 0,81 dan f(1,1) = 1,9 untuk menunjukkan kedua sisinya mendekati nilai yang berbeda. Latihan: tentukan apakah f(x) = |x| kontinu di x = 0 beserta alasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kedua arah diuji sampai keputusan diperoleh untuk satu titik, sedangkan penggabungan hasilnya menjadi domain kekontinuan sebuah fungsi tidak dikerjakan pada subbab ini. Nilai mutlak dan selang dipakai sebagai bahasa wilayah pendekatan, dan penafsiran nilai mutlak sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Ketiga syarat yang dipecah menjadi dua arah ini adalah syarat yang sama dengan Subbab A di bab ini, sedangkan evaluasi fungsi sepotong tepat di titik percabangannya dijelaskan di Buku 01 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut sebuah fungsi kontinu di titik ujung domain tanpa memeriksa arah pendekatan yang tersedia; memakai limit dua sisi pada titik yang hanya dapat didekati dari satu arah; menganggap kecocokan satu sisi saja sudah cukup untuk menyatakan kekontinuan</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi kecacatan pada fungsi yang aturannya berubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi penggolongan yang dapat dipakai atas kecacatan sebuah fungsi yang aturannya berubah di satu titik, sehingga pembaca dapat menyebut jenisnya dan bukan hanya menyatakan tidak kontinu</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua keluarga besar kecacatan yaitu yang dapat dihapus dan yang tidak dapat dihapus</li>
    <li>Ciri pembedanya pada limit satu sisi</li>
    <li>Contoh dari fungsi bercabang</li>
    <li>Cara melaporkan jenisnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecacatan yang dapat dihapus adalah kegagalan syarat pertama atau ketiga ketika limitnya tetap ada; kecacatan yang tidak dapat dihapus adalah kegagalan syarat kedua karena kedua limit satu sisinya berbeda. jenis kecacatannya diputuskan dari pasangan limit satu sisi; keduanya ada dan sama menandakan lubang, keduanya ada dan berbeda menandakan loncatan, dan salah satunya tidak ada menandakan perilaku tanpa batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis aturan tiap wilayah beserta syaratnya, lalu hitung limit kiri dan limit kanan di titik pergantian, kemudian bandingkan keduanya dengan nilai f(a), selanjutnya uji apakah limit dua sisinya ada, dan simpulkan jenis kecacatannya menurut hasil perbandingan itu</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menggolongkan f(x) = (x² − 4)/(x − 2) di a = 2 sebagai kecacatan yang dapat dihapus karena limitnya 4 sesuai f(2,1) = 4,1 dan f(1,9) = 3,9 tetapi f(2) tidak ada karena domain fungsinya mengecualikan x = 2; contoh kedua menggolongkan fungsi lantai di a = 1 sebagai loncatan karena limit kirinya 0, limit kanannya 1, dan f(1) = 1. Latihan: tentukan titik ketakkontinuan f(x) = 1/(x² − 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggolongan dikerjakan pada fungsi yang aturannya berubah di satu titik saja, tanpa pendaftaran seluruh jenis kecacatan yang mungkin muncul pada fungsi sembarang. Notasi kurung kurawal dan aturan per wilayah diterima sebagai bahan baca yang sudah dikenal, dan cara membaca notasi itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Pemisahan kekontinuan menjadi dua arah yang menjadi alat penggolongan ini dibangun di Subbab C di bab ini, sedangkan perbedaan antara lubang dan penyebut yang nol tanpa faktor sekutu dijelaskan di Buku 01 Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sebuah fungsi tidak kontinu tanpa menyebut jenis kecacatannya sehingga informasinya tidak dapat dipakai; menggolongkan lubang sebagai loncatan karena keduanya sama-sama tampak terputus pada gambar; memeriksa nilai fungsi saja tanpa menghitung kedua limit satu sisinya</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi Thomae dan kekontinuan di titik irasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji seluruh pengertian kekontinuan pada satu fungsi yang perilakunya berlawanan dengan intuisi, yaitu kontinu di setiap titik irasional dan terputus di setiap titik rasional</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan fungsi Thomae pada pecahan bentuk paling sederhana</li>
    <li>Nilainya di titik rasional dan di titik irasional</li>
    <li>Alasan kekontinuannya di titik irasional</li>
    <li>Sebab kegagalannya di titik rasional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Thomae bernilai satu dibagi q pada x = p/q yang sudah paling sederhana dan bernilai 0 pada x irasional; bentuk paling sederhana berarti p dan q tidak punya faktor sekutu. aturannya ditulis f(x) = 1/q untuk x = p/q paling sederhana dan f(x) = 0 untuk x irasional; nilai di bilangan bulat ditulis f(n) = 1 karena penyebutnya tinggal q = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sederhanakan pecahan yang menjadi masukan, lalu tetapkan penyebut q dari bentuk paling sederhananya, kemudian hitung f(x) = 1/q untuk masukan rasional dan f(x) = 0 untuk masukan irasional, selanjutnya uji nilai di sekitar titik yang diperiksa, dan simpulkan perilakunya dari mengecilnya nilai yang mungkin</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung f(3/4) = 0,25 dan f(7/12) = 0,08333333 untuk masukan rasional, lalu f(2/4) = 0,5 karena pecahan itu wajib disederhanakan lebih dulu menjadi 1/2; contoh kedua membandingkan f(9/3) = 1 karena penyebutnya tinggal satu dengan nilai 0 yang berlaku untuk masukan irasional misalnya pada 1 dibagi √2 yang hampiran desimalnya 0,70710678. Latihan: jelaskan mengapa f(x) = 1/(x − 1) tidak dapat dibuat kontinu di x = 1 dengan menetapkan satu nilai.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dikerjakan sampai pembaca dapat menjelaskan alasan kedua perilaku itu dengan bahasa lingkungan dan epsilon, tanpa penulisan bukti epsilon-delta yang lengkap. Penyederhanaan pecahan ke bentuk paling sederhana dianggap sudah dapat dilakukan, dan teknik penyederhanaannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Bahasa lingkungan dan epsilon yang dipakai untuk menjelaskan perilaku fungsi ini adalah bahasa yang ditetapkan pada Bab 2 buku ini, sedangkan kerapatan bilangan rasional di antara bilangan real dijelaskan di Buku 39 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai fungsi Thomae dari pecahan yang belum disederhanakan sehingga penyebutnya keliru; mengira fungsi yang terputus di banyak titik tidak mungkin kontinu di titik mana pun; menyamakan nilai 0 di titik irasional dengan ketiadaan nilai fungsi di titik itu</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak</h2></summary>

<p><strong>Catatan:</strong> Kecacatan yang lahir ketika aturan fungsi berganti di sebuah titik diperiksa satu per satu, yaitu besarnya loncatan antara dua sisi, fungsi sepotong bersyarat, dan sudut pada grafik nilai mutlak, dan pembaca dapat menghitung besar loncatan dari dua limit satu sisi, menuliskan aturan tiap wilayah dengan syarat yang tepat, serta memutuskan apakah sebuah titik sudut masih kontinu meskipun limit kemiringannya tidak ada, dan Notasi kurung kurawal dan grafik fungsi lantai maupun fungsi atap diterima sebagai bahan baca yang sudah tersedia.</p>

  <details>
  <summary><h3>A. Besar loncatan dan cara menghitungnya dari dua limit satu sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi ukuran tunggal bagi kecacatan yang tidak dapat dihapus, yaitu selisih antara limit kanan dan limit kiri, sehingga pembaca dapat menyatakan besarnya loncatan sebagai sebuah bilangan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian besar loncatan sebagai selisih dua limit satu sisi, cara menghitungnya</li>
    <li>Tafsiran tandanya sebagai arah loncatan</li>
    <li>Pembedaannya dari titik yang tidak meloncat sama sekali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Loncatan adalah kecacatan yang kedua limit satu sisinya ada tetapi tidak sama; besar loncatan adalah selisih limit kanan dikurangi limit kiri; titik tanpa loncatan memberi selisih nol. limit kiri dan limit kanan ditulis terpisah di titik a; besar loncatannya ditulis sebagai selisih keduanya dan diberi tanda; loncatan yang naik bernilai positif dan yang turun bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung limit kiri di titik yang diperiksa, lalu hitung limit kanannya, kemudian kurangkan keduanya yaitu besar loncatan = limit kanan − limit kiri, selanjutnya uji tanda selisih itu untuk menentukan arah loncatannya, dan simpulkan apakah titiknya meloncat atau tidak dari besar yang diperoleh</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung besar loncatan fungsi lantai di x = 2 dengan limit kiri 1 dan limit kanan 2 sehingga selisihnya 1 untuk loncatan yang naik; contoh kedua memeriksa titik x = 2,5 pada fungsi yang sama dan memperoleh limit kiri 2 serta limit kanan 2 sehingga selisihnya 0 dan titiknya tidak meloncat. Latihan: klasifikasikan ketakkontinuan f(x) = (x² − 1)/(x − 1) di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan dikerjakan sampai besarnya loncatan berupa angka, sedangkan penggolongan kecacatannya sendiri tidak diulang karena sudah ditetapkan pada subbab terdahulu di bab ini. Kedua limit satu sisi dianggap berhingga, dan notasi serta grafik fungsi lantai yang menjadi contoh utamanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Limit kiri dan limit kanan yang menjadi bahan perhitungannya ditetapkan pada Bab 3 buku ini, sedangkan penafsiran selisih dua nilai sebagai sebuah jarak dijelaskan di Buku 01 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung besar loncatan sebagai selisih nilai fungsi dan bukan sebagai selisih kedua limit satu sisinya; melupakan tanda selisihnya sehingga arah loncatan tidak terbaca; menyatakan sebuah titik meloncat padahal kedua limit satu sisinya sama</p>

  </details>

  <details>
  <summary><h3>B. Fungsi sepotong dua aturan pada titik pergantian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan perhitungan loncatan pada fungsi yang aturannya berganti di satu titik, sehingga pembaca dapat memutuskan kekontinuannya dan menyebutkan besar ketidakcocokan kedua sisinya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan notasi dua aturan beserta syarat wilayahnya</li>
    <li>Evaluasi tepat di titik pergantian</li>
    <li>Perhitungan kedua limit satu sisi dari aturan yang berbeda, dan keputusan akhirnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sepotong adalah fungsi yang aturannya bergantung pada wilayah masukan; titik pergantian adalah batas antara dua wilayah itu; aturan yang memuat titik pergantian menentukan nilai fungsinya. kedua aturannya ditulis dengan syarat wilayah masing-masing; titik pergantiannya ditulis x = a; nilai fungsinya di titik itu diambil dari aturan yang syaratnya memuat titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis kedua aturan beserta syarat wilayahnya, lalu tentukan aturan mana yang berlaku tepat di titik pergantian, kemudian hitung limit kiri dari aturan sebelah kiri dan limit kanan dari aturan sebelah kanan, selanjutnya uji kesamaannya dengan nilai f(a), dan simpulkan kontinu atau meloncat beserta besarnya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai fungsi bernilai x + 1 untuk x < 2 dan 7 − x untuk x ≥ 2 dengan limit kiri 3, limit kanan 5, dan f(2) = 5 sehingga loncatannya 2 dan fungsinya kontinu dari kanan saja; contoh kedua memeriksa f(1,9) = 2,9 dan f(2,1) = 4,9 untuk menunjukkan kedua sisi mendekati nilai yang berlainan. Latihan: klasifikasikan ketakkontinuan fungsi lantai di x = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dikerjakan pada fungsi dengan dua aturan saja, sedangkan keluarga fungsi yang aturannya berganti lebih dari sekali tidak dikerjakan pada subbab ini. Tiap aturan hanya berlaku pada wilayahnya sendiri, dan cara menetapkan wilayah itu dari sebuah pertidaksamaan tidak dibahas di sini karena tuntas di: Buku 01 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Tiga syarat yang diuji pada titik pergantian ini adalah syarat yang sama dengan yang dipakai pada Bab 9 buku ini, sedangkan notasi kurung kurawal untuk aturan per wilayah dijelaskan di Buku 01 Bab 18. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi titik pergantian dengan aturan wilayah sebelah kiri padahal syaratnya memuat wilayah kanan; menghitung kedua limit satu sisi dari aturan yang sama sehingga loncatannya tampak nol; menuliskan syarat wilayah yang tumpang tindih sehingga nilai fungsinya menjadi ganda</p>

  </details>

  <details>
  <summary><h3>C. Nilai mutlak sebagai sumber sudut dan loncatan kemiringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua perkara yang sering tertukar, yaitu fungsi yang tetap kontinu di sebuah titik tetapi kemiringannya meloncat di titik itu sehingga grafiknya membentuk sudut</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai mutlak sebagai fungsi sepotong</li>
    <li>Titik sudut pada grafiknya</li>
    <li>Kekontinuan yang tetap terpenuhi di titik itu</li>
    <li>Loncatan kemiringan yang membuat turunannya tidak ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik sudut adalah titik tempat grafik berbelok tajam karena kemiringan kedua sisinya berbeda; nilai mutlak mengubah setiap masukan negatif menjadi positif; kemiringan adalah rasio perubahan nilai terhadap perubahan masukan. nilai mutlak ditulis |x| dengan dua aturan yaitu −x untuk x < 0 dan x untuk x ≥ 0; kemiringan kiri dan kemiringan kanan di titik sudut ditulis sebagai dua bilangan yang berlawanan tanda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis nilai mutlak sebagai fungsi sepotong dengan dua aturan, lalu hitung nilai fungsinya di titik sudut yaitu |0| = 0, kemudian bandingkan dengan kedua limit satu sisinya yang keduanya juga 0, selanjutnya uji kemiringan kiri dan kanan di titik itu, dan simpulkan bahwa fungsinya kontinu tetapi kemiringannya meloncat</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memeriksa |x| di x = 0 dengan nilai fungsi 0, limit kiri 0, dan limit kanan 0 sehingga kontinu, tetapi kemiringan kirinya −1 dan kemiringan kanannya 1 untuk selisih 2; contoh kedua memeriksa |x − 2| di x = 2 yang juga bersudut di titik itu karena kemiringannya berpindah dari −1 ke 1. Latihan: klasifikasikan ketakkontinuan f(x) = 1/x² di x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dikerjakan sampai pembaca dapat menyatakan titik sudutnya kontinu tetapi tidak mulus, sedangkan pengertian turunan sebagai sebuah limit tidak diturunkan di sini. Pengertian kemiringan sebagai rasio perubahan diterima sebagai bahan yang sudah dikenal, dan penurunannya dari dua titik pada sebuah garis tidak dibahas di sini karena tuntas di: Buku 01 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Perhitungan selisih dua nilai satu sisi yang dipakai untuk menyatakan loncatan kemiringan ini mengikuti cara Subbab A di bab ini, sedangkan ketiadaan turunan di sebuah titik sudut dijelaskan di Buku 04 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan fungsi nilai mutlak tidak kontinu di titik sudut karena gambarnya tampak patah; menyamakan loncatan kemiringan dengan loncatan nilai fungsi; mengira setiap fungsi yang bersudut pasti gagal memenuhi syarat kekontinuan</p>

  </details>

  <details>
  <summary><h3>D. Fungsi tangga dan keluarga loncatan yang berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan bahwa loncatan tidak selalu tunggal, karena ada fungsi yang meloncat berulang kali dengan ukuran yang sama sehingga kecacatannya membentuk sebuah keluarga</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tangga sebagai pengulangan loncatan pada jarak yang teratur</li>
    <li>Cara menentukan letak tiap titik loncatannya, ukuran loncatannya</li>
    <li>Akibatnya terhadap kekontinuan di titik lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tangga adalah fungsi yang nilainya tetap pada tiap wilayah lalu meloncat di batas wilayah itu; jarak antar loncatan adalah selisih dua titik loncatan yang berurutan; ukuran tiap loncatannya sama. letak loncatan fungsi lantai dari 2x ditulis pada kelipatan 0,5; ukuran tiap loncatannya ditulis sebagai selisih dua nilai utuh yang berurutan yaitu 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis aturan fungsi tangganya, lalu tentukan himpunan titik tempat aturannya berganti, kemudian hitung limit kiri dan limit kanan di salah satu titik itu sehingga selisihnya = 1, selanjutnya uji apakah selisih yang sama muncul di setiap titik loncatan, dan simpulkan ukuran serta jarak yang berlaku bagi seluruh keluarganya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai fungsi lantai dari 2x yang meloncat di x = 0,5 lalu 1 lalu 1,5 lalu 2 dengan ukuran 1 di tiap titiknya, dan di x = 1 limit kirinya 1 serta limit kanannya 2 untuk selisih 1; contoh kedua membandingkannya dengan fungsi lantai biasa yang meloncat hanya di bilangan bulat sehingga jaraknya 1. Latihan: tentukan jenis ketakkontinuan f(x) = (x + 1)/(x² − 1) di x = −1 dan di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dikerjakan pada satu keluarga fungsi tangga dengan jarak loncatan yang tetap, sedangkan keluarga yang jarak loncatannya mengecil tidak dikerjakan pada subbab ini. Loncatan yang berulang ini dianggap teratur dengan jarak yang tetap, dan sifat keteraturan yang membuat polanya berulang tidak dibahas di sini karena tuntas di: Buku 01 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Pemeriksaan di satu titik pergantian yang kemudian diulang pada seluruh keluarga ini mengikuti cara Subbab B di bab ini, sedangkan alat yang memastikan sebuah fungsi selalu naik sehingga tiap loncatannya positif dijelaskan di Buku 06 Bab 3. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi tangga hanya punya satu titik loncatan karena gambar yang tersedia terlalu sempit; menghitung ukuran loncatan dari nilai fungsi dan bukan dari selisih kedua limit satu sisinya; menyatakan fungsi tangga tidak kontinu di setiap titik padahal ia kontinu di dalam tiap wilayahnya</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi signum di titik nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji sebuah fungsi yang loncatannya sebesar mungkin untuk nilainya yang terbatas, dan menunjukkan bahwa memberi nilai di titik nol tidak menghapus kecacatannya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan fungsi signum pada tiga wilayah</li>
    <li>Kedua limit satu sisinya di titik nol</li>
    <li>Nilai yang ditetapkan di titik itu</li>
    <li>Alasan kecacatannya tetap tidak dapat dihapus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi signum bernilai −1 untuk masukan negatif, bernilai 0 di titik nol, dan bernilai 1 untuk masukan positif; ia disebut juga fungsi tanda; loncatannya di titik nol berukuran 2. aturannya ditulis tiga baris dengan syarat wilayah x < 0, x = 0, dan x > 0; untuk x ≠ 0 fungsinya dapat ditulis sebagai nilai mutlak x dibagi x; kedua limit satu sisinya ditulis −1 dan 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis ketiga aturan fungsi signum beserta syarat wilayahnya, lalu hitung limit kiri di titik nol yang bernilai −1, kemudian hitung limit kanan yang bernilai 1, selanjutnya uji selisih keduanya yaitu 1 − (−1) = 2, dan simpulkan bahwa kecacatannya berupa loncatan yang tidak dapat dihapus</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memeriksa fungsi signum di x = 0 dengan limit kiri −1, limit kanan 1, dan nilai fungsi 0 sehingga selisih kedua sisinya 2 untuk loncatan yang tidak terhapus; contoh kedua memeriksa x = 2,5 dan x = −2,5 yang masing-masing memberi nilai 1 dan −1 sehingga fungsinya tetap di dalam tiap wilayahnya. Latihan: jelaskan mengapa ketakkontinuan tak hingga tidak dapat diperbaiki dengan menetapkan satu nilai fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dikerjakan sampai pembaca dapat memutuskan jenis kecacatannya dan menyadari bahwa pengisian nilai tidak menolong, tanpa pembahasan fungsi tanda pada bentuk lain. Nilai mutlak dipakai untuk menuliskan fungsi ini dalam satu rumus, dan sifat nilai mutlak sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Penggolongan kecacatan yang menempatkan kasus ini sebagai sebuah loncatan mengikuti penggolongan pada Bab 9 buku ini, sedangkan sifat fungsi signum sebagai fungsi ganjil dijelaskan di Buku 01 Bab 14. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penetapan nilai 0 di titik nol sudah membuat fungsi signum kontinu di sana; menyebut loncatan berukuran 2 sebagai kecacatan yang dapat dihapus karena nilainya terbatas; menulis fungsi signum sebagai nilai mutlak dibagi x tanpa mengecualikan titik nol dari domainnya</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Hukum aljabar limit dan limit komposisi</h2></summary>

<p><strong>Catatan:</strong> Limit dihitung melalui operasi jumlah, selisih, hasil kali, dan hasil bagi atas limit yang sudah ada, dengan syarat keberlakuan tiap hukum ditegaskan dan batasnya pada fungsi komposisi diperiksa, dan pembaca mampu memecah bentuk rumit menjadi bagian-bagian yang limitnya diketahui, membatalkan penerapan hukum ketika salah satu bagiannya tidak memiliki limit, serta menguji syarat fungsi luar sebelum substitusi pada komposisi, dan bukti tiap hukum tidak diulang di bab ini. Bukti tiap hukum tidak diulang di sini dan alat buktinya didefinisikan pada Bab 4 buku ini; syarat kekontinuan fungsi luar didefinisikan pada Bab 13 buku ini.</p>

  <details>
  <summary><h3>A. Hukum jumlah dan hasil kali beserta syarat keberadaannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan bahwa limit jumlah dan limit hasil kali boleh dihitung dari limit masing-masing bagiannya, dengan syarat kedua limit bagian itu benar-benar ada lebih dulu</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi hukum jumlah, selisih, dan hasil kali</li>
    <li>Syarat keberadaan limit tiap bagian</li>
    <li>Akibatnya bila salah satu bagian tidak memiliki limit</li>
    <li>Pemakaian berulang pada bentuk yang lebih panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Limit bagian adalah limit tiap suku yang dioperasikan; hukum jumlah menyatakan limit jumlah sama dengan jumlah limitnya; syarat keberadaan menuntut setiap limit bagian berupa bilangan hingga. hukum jumlah ditulis lim (f + g) = lim f + lim g; hukum hasil kali ditulis lim (f × g) = lim f × lim g; keduanya hanya sah bila setiap limit di ruas kanan ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pecah bentuknya menjadi bagian-bagian yang lebih sederhana, lalu hitung limit tiap bagian secara terpisah, kemudian pastikan setiap hasilnya berupa bilangan hingga, selanjutnya jumlahkan atau kalikan hasil-hasil itu sesuai hukumnya, dan simpulkan nilai bentuk semula yaitu lim (f + g) = lim f + lim g = 4 + 6 = 10</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung lim (x² + 3x) untuk x menuju 2 dengan memecahnya menjadi lim x² = 4 dan lim 3x = 6 sehingga jumlahnya 10; contoh kedua menghitung lim x²(x + 1) untuk x menuju 2 dengan hasil kali 4 × 3 = 12 dan menunjukkan syarat keberadaannya terpenuhi pada kedua bagiannya. Latihan: tentukan lim x→3 (2x² − 5x + 1) dengan hukum aljabar limit.</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum diterima sebagai pernyataan jadi lalu dipakai untuk menghitung, sedangkan bukti epsilon-delta atas tiap hukum tidak diulang pada subbab ini. Sifat aljabar bilangan real yang menjamin operasi pada ruas kanan sah dipakai begitu saja, dan landasan sifat itu tidak dibahas di sini karena tuntas di: Buku 39 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Alat bukti yang menjamin kebenaran tiap hukum ini dibangun pada Bab 2 buku ini, sedangkan operasi jumlah, selisih, hasil kali, dan hasil bagi atas dua fungsi beserta domain irisannya dijelaskan di Buku 01 Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hukum jumlah pada bentuk yang salah satu bagiannya tidak memiliki limit; menjumlahkan limit bagian tanpa memeriksa apakah keduanya berupa bilangan hingga; memecah bentuk menjadi bagian yang justru lebih rumit sehingga hukumnya tidak menyederhanakan apa pun</p>

  </details>

  <details>
  <summary><h3>B. Hukum hasil bagi dan larangan membagi pada limit nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas yang paling sering dilanggar pada hukum hasil bagi, yaitu bahwa pembagiannya hanya sah selama limit penyebutnya bukan nol</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi hukum hasil bagi beserta syaratnya</li>
    <li>Dua keadaan yang membuat syarat itu gagal</li>
    <li>Cara mengenali kegagalannya sebelum menghitung</li>
    <li>Akibatnya bagi bentuk yang tersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum hasil bagi menyatakan limit sebuah pecahan sama dengan pecahan dari kedua limitnya; penyebut lenyap berarti limit penyebutnya nol; bentuk yang tersisa sesudah kegagalan itu menuntut teknik lain. hukumnya ditulis lim f/g = lim f dibagi lim g dengan syarat lim g ≠ 0; kegagalan syaratnya ditandai oleh lim g = 0; keadaan pembilang yang juga nol disebut bentuk tak tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung limit pembilang dan limit penyebut secara terpisah, lalu uji apakah limit penyebutnya ≠ 0, kemudian hentikan penerapan hukum bila hasilnya nol, selanjutnya sederhanakan bentuk asalnya dengan faktorisasi atau sekawan, dan ulangi pemeriksaan syarat itu pada bentuk yang sudah sederhana</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung lim (x² − 1)/(x + 1) untuk x menuju 2 dengan limit pembilang 3 dan limit penyebut 3 sehingga hasilnya 1 karena syaratnya terpenuhi; contoh kedua menunjukkan lim (x² − 4)/(x − 2) untuk x menuju 2 yang memberi nol dibagi nol sehingga hukumnya wajib ditolak dan bentuknya disederhanakan lebih dulu. Latihan: tentukan lim x→2 √(x² + 5) dan sebutkan hukum yang dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan syarat dikerjakan sampai pembaca dapat memutuskan hukumnya boleh dipakai atau tidak, tanpa penurunan bukti dari definisi epsilon-delta. Penyederhanaan pecahan dan penentuan domain keabsahannya dianggap sudah dikuasai, dan keduanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Pembatalan faktor sekutu yang menjadi jalan keluar saat hukum ini gagal adalah teknik yang dibangun pada Bab 5 buku ini, sedangkan teorema sisa dan teorema faktor sebagai alat menemukan faktor pembilang dijelaskan di Buku 01 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan limit penyebut yang nol lalu memperoleh hasil tanpa batas dan menyebutnya sebagai sebuah nilai; menyederhanakan pecahan tanpa mencatat syarat domain yang menyertainya; menganggap setiap pecahan yang pembilangnya lenyap pasti bernilai nol</p>

  </details>

  <details>
  <summary><h3>C. Limit fungsi komposisi dan syarat pada fungsi luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kapan sebuah nilai limit boleh disubstitusikan langsung ke fungsi luar, yaitu hanya bila fungsi luar itu kontinu di titik yang menjadi limit fungsi dalam</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum limit komposisi</li>
    <li>Letak syarat pada fungsi luar</li>
    <li>Contoh substitusi yang sah</li>
    <li>Contoh substitusi yang gagal karena fungsi luarnya tidak kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dalam adalah fungsi yang nilainya lebih dulu dihitung; fungsi luar adalah fungsi yang menerima nilai itu sebagai masukannya; substitusi langsung berarti mengganti peubah dengan limit fungsi dalam. bentuknya ditulis lim f(g(x)) ketika x menuju a; syarat sahnya adalah f kontinu di L dengan L = lim g(x); bila syaratnya gagal maka lim f(g(x)) ≠ f(L).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung limit fungsi dalamnya yaitu L = lim g(x), lalu periksa apakah fungsi luar f kontinu di L, kemudian substitusikan bila syaratnya terpenuhi sehingga lim f(g(x)) = f(L), selanjutnya uji nilai di sekitar a dari dua arah bila syaratnya diragukan, dan simpulkan apakah substitusinya sah</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung lim √(x + 1) untuk x menuju 3 dengan limit fungsi dalam 4 dan fungsi luar yang kontinu di 4 sehingga hasilnya √4 = 2, cocok dengan √(3,1 + 1) = 2,02484567 dan √(2,9 + 1) = 1,97484177; contoh kedua memakai fungsi luar berupa fungsi lantai yang tidak kontinu sehingga substitusinya wajib ditolak. Latihan: tentukan lim x→1 (x² + 3x)/(2x − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan syarat fungsi luar dikerjakan sampai keputusan sah atau tidak sah diperoleh, tanpa bukti umum atas teorema limit komposisi. Pengertian komposisi serta urutan penyusunan fungsi dalam dan fungsi luar diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Tiga syarat kekontinuan yang menjadi penentu sah tidaknya substitusi ini adalah syarat yang ditetapkan pada Bab 9 buku ini, sedangkan kebutuhan syarat fungsi luar pada aturan rantai turunan komposisi dijelaskan di Buku 04 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyubstitusikan limit fungsi dalam ke fungsi luar tanpa memeriksa kekontinuan fungsi luarnya; mengira setiap fungsi luar boleh menerima substitusi langsung karena rumusnya tampak sederhana; menyimpulkan limitnya tidak ada padahal yang gagal hanyalah jalan substitusinya</p>

  </details>

  <details>
  <summary><h3>D. Pemecahan bentuk rumit sebelum substitusi langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih alur kerja yang benar pada bentuk yang substitusi langsungnya gagal, yaitu memecah atau menyederhanakan bentuknya lebih dulu lalu mengulang pemeriksaan syarat</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda bahwa substitusi langsung akan gagal</li>
    <li>Tiga teknik penyederhanaan yang tersedia, urutan pemakaiannya</li>
    <li>Pemeriksaan ulang syarat sesudah penyederhanaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemecahan bentuk adalah penulisan ulang sebuah ekspresi menjadi bagian-bagian yang limitnya diketahui; teknik yang tersedia meliputi faktorisasi, perkalian sekawan, dan penataan pecahan bersusun. bentuk asal ditulis sebagai pecahan yang memberi nol dibagi nol; bentuk sederhananya ditulis sesudah pembatalan dengan syarat x ≠ a; nilainya diperoleh dari substitusi pada bentuk sederhana itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan titik tujuannya lalu catat bentuk yang muncul, kemudian pilih teknik penyederhanaan yang sesuai dengan bentuk itu, selanjutnya faktorkan atau kalikan dengan sekawan, lalu batalkan faktor sekutu beserta syaratnya x ≠ a, dan uji ulang apakah limit penyebutnya sudah tidak nol sebelum menyimpulkan hasilnya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menyelesaikan lim (x³ − 8)/(x − 2) untuk x menuju 2 dengan memfaktorkan pembilangnya menjadi (x − 2)(x² + 2x + 4) sehingga hasilnya 4 + 4 + 4 = 12; contoh kedua menyelesaikan lim (1/x − 1/2)/(x − 2) untuk x menuju 2 dengan menyatukan pecahannya, yang nilainya mendekati −0,25 dari dua sisi yaitu −0,23809524 pada x = 2,1 dan −0,26315789 pada x = 1,9. Latihan: tentukan lim x→4 (x² − 16)/(x² − 3x − 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Alur dikerjakan sampai nilai limit diperoleh dari bentuk yang sudah sederhana, tanpa pembahasan bentuk tak tentu selain yang muncul dari sebuah pecahan. Teknik faktorisasi dan rasionalisasi yang menjadi bahan bakunya dianggap sudah tersedia, dan keduanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 6 untuk faktorisasi dan Buku 01 Bab 4 untuk rasionalisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk tak tentu nol dibagi nol yang menjadi pemicu seluruh alur ini dikerjakan tekniknya pada Bab 5 buku ini, sedangkan penataan pecahan bersusun menjadi satu pecahan tunggal dijelaskan di Buku 01 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teknik penyederhanaan sebelum mengenali bentuk yang muncul sehingga pekerjaannya berputar; membatalkan faktor sekutu tanpa menuliskan syarat pengecualiannya; berhenti pada bentuk sederhana tanpa mengulang pemeriksaan syarat limit penyebutnya</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: komposisi dengan fungsi lantai yang menolak substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sebuah fungsi luar yang membuat substitusi langsung menghasilkan nilai yang salah, sehingga pembaca terlatih memeriksa syarat dan bukan mengandalkan bentuk</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi lantai sebagai fungsi luar</li>
    <li>Masukan yang mendekati sebuah bilangan bulat dari bawah</li>
    <li>Nilai yang diberikan substitusi</li>
    <li>Nilai limit yang sebenarnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi lantai memetakan sebuah bilangan ke bilangan bulat terbesar yang tidak melebihinya; pendekatan dari bawah berarti seluruh nilai masukannya lebih kecil dari titik tujuannya. fungsi lantai ditulis floor(t); komposisinya ditulis floor(g(x)); hasil substitusinya floor(g(a)) sedangkan nilai limitnya lim floor(g(x)) dan keduanya tidak sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan fungsi dalamnya lalu hitung limitnya yaitu L, kemudian periksa apakah L berupa sebuah bilangan bulat, selanjutnya hitung nilai floor pada masukan yang mendekati L dari bawah, lalu bandingkan dengan floor(L) hasil substitusi, dan simpulkan bahwa substitusinya gagal karena fungsi luarnya tidak kontinu di L</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai komposisi floor(1 − x²) untuk x menuju 0 dengan limit fungsi dalam 1, tetapi pada masukan x = 0,5 nilainya floor(0,75) = 0 dan pada x = 0,1 nilainya floor(0,99) = 0 sehingga limitnya 0; contoh kedua membandingkannya dengan hasil substitusi floor(1) = 1 untuk menunjukkan selisih sebesar 1 antara keduanya. Latihan: jelaskan mengapa hukum hasil bagi limit tidak dapat dipakai langsung pada lim x→2 (x − 2)/(x² − 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dikerjakan sampai selisih antara hasil substitusi dan nilai limit yang benar tampak jelas, tanpa pendaftaran seluruh fungsi yang tidak kontinu. Pengertian pemetaan dan nilai sebuah fungsi di titik tertentu diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Loncatan pada fungsi lantai yang menjadi sebab kegagalan ini diukur besarnya dengan cara Bab 10 buku ini, sedangkan grafik dan notasi fungsi lantai beserta fungsi atap dijelaskan di Buku 01 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyubstitusikan langsung ke fungsi lantai tanpa memeriksa arah pendekatan masukannya; menganggap fungsi lantai kontinu karena grafiknya tersusun dari ruas garis; menyimpulkan limitnya tidak ada padahal nilainya ada tetapi berbeda dari hasil substitusi</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perilaku tak hingga dua arah</h2></summary>

<p><strong>Catatan:</strong> Dua keadaan tanpa batas disatukan dalam satu bahasa, yaitu nilai fungsi yang membesar tanpa batas ketika x mendekati sebuah titik, dan nilai fungsi yang mendekati sebuah bilangan ketika x membesar tanpa batas, dan pembaca dapat menyatakan limit tak hingga dengan notasi yang benar beserta tanda pada tiap sisi titik, menghitung limit di tak hingga melalui pembagian suku dominan, serta menolak klaim konvergen pada fungsi yang berosilasi tanpa redaman, dan penamaan asimtot sebagai objek penggambaran kurva bukan milik buku ini. Penamaan asimtot dituntaskan di Buku 06 Bab 6 sampai Bab 8; osilasi tanpa redaman yang di Bab 6 buku ini hanya sebagai pembanding, bentuk penolakannya lengkap di sini.</p>

  <details>
  <summary><h3>A. Limit tak hingga sebagai pola penyebut yang menuju nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dengan notasi yang benar keadaan nilai fungsi yang membesar tanpa batas, sekaligus mengenali pola penyebut yang menuju nol sebagai sumber utamanya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti sebuah pernyataan limit yang bernilai tak hingga</li>
    <li>Pola penyebut yang lenyap</li>
    <li>Perbedaan pembilang yang tetap dan yang ikut lenyap</li>
    <li>Cara memastikan pola itu dari nilai numerik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membesar tanpa batas berarti nilainya melewati bilangan sebesar apa pun bila masukannya cukup dekat ke titik tujuan; tak hingga bukan sebuah bilangan melainkan pernyataan tentang perilaku. pernyataannya ditulis lim f(x) = ∞ ketika x menuju a; bila pembilangnya negatif ditulis lim f(x) = −∞; penyebut yang lenyap ditandai oleh lim g(x) = 0 dengan g(x) ≠ 0 di sekitarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis fungsinya sebagai sebuah pecahan, lalu hitung limit penyebutnya dan pastikan hasilnya nol, kemudian periksa tanda pembilang di sekitar titik itu, selanjutnya susun daftar nilai untuk masukan yang makin dekat, dan simpulkan pernyataannya yaitu lim f(x) = ∞ atau lim f(x) = −∞ sesuai tandanya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = 1/x² untuk x menuju 0 dengan f(0,1) = 100, f(0,01) = 10000, dan f(0,001) = 1000000 sehingga nilainya membesar tanpa batas dari kedua sisi; contoh kedua memakai −1/x² untuk masukan yang sama guna menunjukkan tandanya berbalik menjadi negatif tanpa batas. Latihan: tentukan lim x→2⁺ 1/(x − 2) dan lim x→2⁻ 1/(x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan pola dikerjakan sampai pembaca dapat menuliskan pernyataannya dengan notasi yang benar, tanpa definisi epsilon untuk keadaan tanpa batas. Penamaan garis yang didekati sebuah kurva ketika nilainya membesar tanpa batas bukan milik buku ini dan tidak dibahas di sini karena tuntas di: Buku 06 Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Penyebut yang lenyap ketika pembilangnya tidak lenyap adalah kebalikan dari bentuk yang dikerjakan pada Bab 5 buku ini, sedangkan penyebut bernilai nol dan pengecualiannya dari domain dijelaskan di Buku 01 Bab 7. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tak hingga sebagai sebuah bilangan lalu mengoperasikannya seperti bilangan biasa; menyimpulkan limitnya tanpa batas hanya karena penyebutnya nol tanpa memeriksa pembilangnya; lupa memeriksa tanda sehingga arah membesarnya keliru</p>

  </details>

  <details>
  <summary><h3>B. Tanda pada tiap sisi dan keharusan memisahkan arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa perilaku tanpa batas di sebuah titik dapat berbeda arah pada sisi kiri dan sisi kanan, sehingga pernyataannya wajib dipisah untuk tiap arah</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan keadaan tanpa batas menjadi sisi kiri dan sisi kanan</li>
    <li>Penentuan tandanya dari tanda penyebut</li>
    <li>Contoh kedua sisi yang berbeda</li>
    <li>Contoh kedua sisi yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan tanpa batas satu sisi adalah pernyataan bahwa nilainya membesar tanpa batas ketika masukan mendekati titik hanya dari satu arah; tandanya ditentukan oleh tanda pecahan di sisi itu. sisi kanan ditulis lim f(x) = ∞ ketika x menuju a dari kanan dan sisi kiri diberi keterangan dari kiri; kedua arah yang berbeda ditulis sebagai dua pernyataan yang terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan kedua arah pendekatannya, lalu tentukan tanda penyebut pada masing-masing sisi, kemudian tentukan tanda pembilangnya, selanjutnya gabungkan kedua tanda itu untuk memperoleh arah membesarnya yaitu lim f(x) = ∞ atau lim f(x) = −∞, dan uji dengan daftar nilai pada masukan yang makin dekat dari tiap sisi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = 1/x untuk x menuju 0 dengan f(0,1) = 10 dan f(0,01) = 100 di sisi kanan tetapi f(−0,1) = −10 dan f(−0,01) = −100 di sisi kiri sehingga kedua arahnya berlawanan; contoh kedua memakai 1/x² untuk masukan yang sama guna menunjukkan kedua sisinya membesar ke arah positif yang sama. Latihan: tentukan lim x→0⁻ 1/x² dan lim x→∞ 1/x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pemisahan dikerjakan sampai kedua pernyataan satu sisi tertulis dengan benar, tanpa pembahasan titik ujung domain yang hanya memiliki satu arah. Nilai mutlak dipakai untuk mengukur jarak masukan ke titik tujuan, dan penafsirannya sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Pemisahan pendekatan menjadi dua arah ini memakai pengertian yang sama dengan Bab 3 buku ini, sedangkan penafsiran selisih dua nilai sebagai jarak pada garis bilangan dijelaskan di Buku 01 Bab 2. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu pernyataan tanpa batas untuk kedua sisi padahal tandanya berbeda; menentukan tanda hanya dari pembilang lalu mengabaikan tanda penyebut di sisi itu; menyamakan keadaan tanpa batas satu sisi dengan nilai fungsi di titik tersebut</p>

  </details>

  <details>
  <summary><h3>C. Limit di tak hingga melalui pembagian suku dominan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai yang didekati sebuah fungsi ketika masukannya membesar tanpa batas, dengan membagi setiap sukunya oleh suku berderajat tertinggi pada penyebut</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan arah tak hingga pada masukan dan pada nilai</li>
    <li>Pembagian oleh suku dominan</li>
    <li>Tiga kemungkinan hasil menurut derajat pembilang dan penyebut, serta pembacaan hasilnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku dominan adalah suku berderajat tertinggi pada sebuah polinomial; limit di tak hingga adalah nilai yang didekati sebuah fungsi ketika masukannya membesar tanpa batas. pernyataannya ditulis lim f(x) = L ketika x membesar tanpa batas; pembagiannya ditulis tiap suku dibagi pangkat tertinggi penyebutnya; hasilnya L berupa sebuah bilangan hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan suku dominan pada penyebutnya, lalu bagilah setiap suku pembilang dan penyebut dengan suku dominan itu, kemudian hitung limit tiap suku yang masih mengandung pembagi tersebut sehingga nilainya nol, selanjutnya sederhanakan pecahan yang tersisa, dan simpulkan nilai L = hasil bagi kedua koefisien dominannya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung f(x) = (3x² + 2x)/(x² − 5) untuk x yang membesar dengan membagi tiap suku oleh x² sehingga hasilnya 3, cocok dengan f(10) = 3,36842105, f(100) = 3,02151076, dan f(1000) = 3,00201501; contoh kedua menyatakan derajat pembilang yang lebih tinggi menghasilkan perilaku tanpa batas dan bukan sebuah bilangan hingga. Latihan: tentukan asimtot tegak f(x) = (x + 1)/(x² − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik dikerjakan sampai nilainya berupa bilangan hingga atau sebuah pernyataan tanpa batas, tanpa pembuktian bahwa selisihnya menuju nol. Penamaan garis yang didekati sebuah kurva pada arah ini bukan milik buku ini dan tidak dibahas di sini karena tuntas di: Buku 06 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Pola penyebut yang lenyap sebagai sumber perilaku tanpa batas adalah pola yang sama dengan Subbab A di bab ini, sedangkan pembacaan perilaku ujung kurva dari suku berderajat tertinggi dijelaskan di Buku 01 Bab 20. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hanya penyebutnya oleh suku dominan lalu membiarkan pembilangnya utuh; menyimpulkan hasilnya nol setiap kali pembaginya membesar tanpa memeriksa suku yang tersisa; keliru menentukan derajat tertinggi karena terpaku pada koefisien yang paling besar</p>

  </details>

  <details>
  <summary><h3>D. Bentuk tak hingga selisih akar yang menuntut perkalian sekawan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani bentuk selisih dua suku yang keduanya membesar tanpa batas, karena pengurangan dua keadaan tanpa batas tidak dapat disimpulkan secara langsung</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri sebuah bentuk selisih akar</li>
    <li>Perkalian dengan sekawan sebagai jalan keluarnya</li>
    <li>Penyederhanaan yang menghasilkan pecahan</li>
    <li>Penerapan teknik suku dominan sesudahnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih akar adalah bentuk pengurangan dua ekspresi yang masing-masing membesar tanpa batas; sekawannya adalah bentuk yang sama dengan tanda tengahnya dibalik; hasil keduanya menghilangkan akarnya. bentuknya ditulis √(x² + x) − x; sekawannya ditulis √(x² + x) + x; hasil kalinya (x² + x) − x² = x sehingga bentuk asalnya menjadi x dibagi sekawannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tuliskan bentuk selisih akarnya, lalu kalikan pembilang dan penyebut dengan sekawannya, kemudian sederhanakan hasil kalinya sehingga akarnya hilang, selanjutnya bagi tiap suku dengan suku dominan pada penyebut yang baru, dan simpulkan nilai akhirnya yaitu lim = 1/2</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung √(x² + x) − x untuk x yang membesar dan memperoleh 0,48808848 pada x = 10, 0,49875621 pada x = 100, serta 0,49987506 pada x = 1000 sehingga mendekati 1/2; contoh kedua menunjukkan pengurangan langsung tanpa sekawan memberi bentuk yang tidak dapat disimpulkan sehingga jalannya buntu. Latihan: tentukan lim x→3⁻ (x + 2)/(x − 3)².</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan dikerjakan sampai nilainya berupa bilangan hingga, tanpa pembahasan bentuk tak tentu lain yang melibatkan fungsi trigonometri. Perkalian sekawan dan pola selisih pangkat yang menjadi alat utamanya diterima sebagai bahan yang sudah tersedia, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 6 untuk faktorisasi dan Buku 01 Bab 4 untuk rasionalisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Rasionalisasi dengan sekawan yang menjadi kunci bentuk ini adalah teknik yang sama dengan Bab 5 buku ini, sedangkan sekawan kuadrat dan pola selisih kuadrat untuk merasionalkan dijelaskan di Buku 01 Bab 4. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan dua keadaan tanpa batas lalu menyimpulkan hasilnya nol; mengalikan dengan sekawan hanya pada salah satu ruas sehingga kesamaannya rusak; berhenti pada bentuk pecahan tanpa melanjutkan pembagian oleh suku dominannya</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: sinus satu per x tanpa redaman di titik nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup bab ini dengan sebuah fungsi yang berosilasi tanpa redaman di titik nol, untuk menunjukkan bahwa mendekati sebuah titik tidak selalu berarti mendekati satu nilai</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku sinus dengan argumen yang membesar tanpa batas</li>
    <li>Dua kelompok masukan yang memberi nilai berbeda</li>
    <li>Alasan limitnya tidak ada</li>
    <li>Pembedanya dari osilasi yang teredam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Osilasi tanpa redaman adalah keadaan nilai yang berayun antara dua batas tanpa selisih yang mengecil; redaman adalah faktor yang memaksa amplitudo ayunannya menuju nol. fungsinya ditulis sin(1/x) untuk x ≠ 0; kelompok masukan pertama memberi nilai 1 dan kelompok kedua memberi nilai −1; pernyataan penolakannya ditulis limitnya tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan masukan yang membuat argumennya sebuah kelipatan tertentu, lalu susun dua kelompok masukan yang keduanya menuju nol, kemudian hitung nilai fungsinya pada tiap kelompok yaitu sin(π/2) = 1 dan sin(3π/2) = −1, selanjutnya uji apakah kedua kelompok itu memberi nilai yang sama, dan simpulkan limitnya tidak ada</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai sin(1/x) dengan masukan x = 0,63661977 yang memberi argumen π/2 dan nilai 1, lalu masukan x = 0,21220659 yang memberi argumen 3π/2 dan nilai −1, padahal keduanya menuju nol; contoh kedua memakai masukan x = 0,31830989 yang memberi nilai 0 untuk menunjukkan ayunannya melewati setiap nilai di antara −1 dan 1. Latihan: jelaskan mengapa lim x→0 1/x tidak sama dengan tak hingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Penolakan dikerjakan sampai dua kelompok masukan dengan nilai berbeda ditemukan, tanpa pembahasan fungsi lain yang berosilasi tanpa batas. Sifat periodik sinus yang membuat ayunannya berulang diterima sebagai bahan baca, dan sifat itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Osilasi dengan amplitudo meredam yang menjadi pembanding kasus ini dijepit memakai teorema pada Bab 6 buku ini, sedangkan ukuran radian dan nilai eksak sudut istimewa pada sinus dijelaskan di Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot tegak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan limitnya nol karena fungsinya terbatas di antara −1 dan 1; mengira osilasi yang cepat sama saja dengan osilasi yang teredam; memakai tabel nilai yang terlalu jarang sehingga ayunannya tidak tampak sama sekali</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kekontinuan hasil operasi dan fungsi elementer</h2></summary>

<p><strong>Catatan:</strong> Sifat kontinu ditularkan melalui jumlah, hasil kali, hasil bagi, dan komposisi, sehingga kekontinuan seluruh fungsi elementer dapat dinyatakan dari sejumlah kecil fungsi dasar, dan pembaca mampu menurunkan kekontinuan sebuah fungsi baru dari fungsi-fungsi penyusunnya, menentukan selang tempat hasil bagi itu sah, serta menyatakan domain kekontinuan sebuah fungsi elementer majemuk, dan kekontinuan seragam yang menguatkan klaim pada seluruh selang belum dikerjakan di bab ini. Dasar satu titik dan penggolongan kecacatannya sudah tuntas di Bab 8, Bab 9, dan Bab 10 buku ini; kekontinuan seragam didefinisikan pada Bab 16 buku ini.</p>

  <details>
  <summary><h3>A. Kekontinuan jumlah dan hasil kali dari fungsi-fungsi kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menularkan sifat kontinu dari fungsi-fungsi penyusun ke fungsi hasil operasinya, sehingga sebuah fungsi baru tidak perlu diuji dari definisi setiap kali</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi sifat penularan pada jumlah dan hasil kali</li>
    <li>Syarat yang wajib dipenuhi tiap penyusun</li>
    <li>Contoh penerapannya pada polinomial</li>
    <li>Batas keberlakuan sifat itu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penularan sifat adalah penurunan kekontinuan sebuah fungsi baru dari kekontinuan penyusunnya; polinomial adalah jumlah hasil kali fungsi identitas dan fungsi konstan. bila f dan g kontinu di a maka (f + g) dan (f × g) ikut kontinu di a; jumlah keduanya ditulis (f + g)(x) = f(x) + g(x) dan hasil kalinya (f × g)(x) = f(x) × g(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar seluruh fungsi penyusunnya, lalu uji kekontinuan tiap penyusun di titik yang diperiksa, kemudian nyatakan bahwa jumlah dan hasil kalinya ikut kontinu yaitu (f + g)(a) = f(a) + g(a), selanjutnya susun fungsi barunya dari operasi yang tersedia, dan simpulkan kekontinuannya tanpa menghitung limit dari definisi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai f(x) = x² dan g(x) = 3x + 1 yang keduanya kontinu di mana pun, sehingga pada x = 2 diperoleh (f + g)(2) = 4 + 7 = 11 dan (f × g)(2) = 4 × 7 = 28 tanpa perlu menguji limitnya; contoh kedua menyimpulkan setiap polinomial kontinu untuk semua x karena tersusun dari fungsi identitas dan fungsi konstan. Latihan: tentukan selang kekontinuan f(x) = (x + 1)/(x² − 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Penularan dipakai sampai kekontinuan sebuah polinomial dinyatakan, tanpa bukti epsilon-delta atas sifat penularan itu sendiri. Sifat aljabar bilangan real yang menjadi landasan penularan ini diterima begitu saja, dan landasan itu tidak dibahas di sini karena tuntas di: Buku 39 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Hukum aljabar limit yang menjadi dasar penularan sifat ini ditetapkan pada Bab 11 buku ini, sedangkan jumlah, selisih, dan hasil kali dua fungsi beserta domain irisannya dijelaskan di Buku 01 Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan fungsi elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan penularan sifat pada penyusun yang kekontinuannya belum diuji; menganggap hasil kali dua fungsi yang tidak kontinu pasti tidak kontinu pula; lupa bahwa penularan ini berlaku titik demi titik dan bukan otomatis untuk seluruh selang</p>

  </details>

  <details>
  <summary><h3>B. Kekontinuan hasil bagi dan syarat penyebut tidak lenyap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi penularan sifat pada operasi bagi, dengan penekanan bahwa kekontinuan sebuah hasil bagi hanya berlaku di tempat penyebutnya tidak lenyap</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi sifat penularan pada hasil bagi, syarat penyebutnya</li>
    <li>Cara menentukan selang keberlakuannya</li>
    <li>Contoh fungsi rasional beserta domain kekontinuannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut lenyap berarti nilai penyebutnya nol di titik itu; domain kekontinuan adalah himpunan titik tempat fungsinya kontinu; fungsi rasional adalah hasil bagi dua polinomial. bila f dan g kontinu di a dan g(a) ≠ 0 maka f/g kontinu di a; domain kekontinuannya dinyatakan sebagai himpunan semua x dengan g(x) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis fungsinya sebagai hasil bagi dua fungsi yang sudah diketahui kontinu, lalu tentukan himpunan titik tempat penyebutnya lenyap yaitu g(x) = 0, kemudian keluarkan titik-titik itu dari domain kekontinuan, selanjutnya uji sebuah titik di dalam domain itu dengan tiga syarat kekontinuan, dan simpulkan selang tempat fungsinya kontinu</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai (x² + 1)/(x − 3) yang kontinu untuk setiap x kecuali 3, dengan nilai −5 pada x = 2 dan 17 pada x = 4; contoh kedua memeriksa titik x = 3 yang wajib dikeluarkan dari domain kekontinuan karena penyebutnya lenyap sedangkan pembilangnya bernilai 10. Latihan: tentukan selang kekontinuan f(x) = √(x − 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Penularan dikerjakan sampai domain kekontinuan sebuah fungsi rasional dinyatakan, tanpa pembahasan jenis kecacatan di titik yang dikecualikan. Penentuan tanda sebuah polinomial pada tiap interval dipakai untuk menyatakan selangnya, dan caranya tidak dibahas di sini karena tuntas di: Buku 01 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Tiga syarat yang diuji pada sebuah titik di dalam domain ini adalah syarat yang sama dengan Bab 9 buku ini, sedangkan penyebut bernilai nol dan penentuan domain keabsahan sebuah pecahan dijelaskan di Buku 01 Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan fungsi elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sebuah fungsi rasional kontinu di mana pun tanpa mengecualikan pembuat nol penyebutnya; mengira kekontinuan hasil bagi tetap berlaku selama pembilangnya tidak nol; menuliskan domain kekontinuan sebagai seluruh bilangan real karena rumusnya tampak sederhana</p>

  </details>

  <details>
  <summary><h3>C. Kekontinuan komposisi dan batasnya pada fungsi luar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan bahwa komposisi dua fungsi kontinu ikut kontinu, sekaligus menegaskan bahwa syaratnya terletak pada fungsi luar tepat di nilai yang didekati fungsi dalam</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi sifat penularan pada komposisi</li>
    <li>Letak syarat pada fungsi luar</li>
    <li>Contoh komposisi yang sah</li>
    <li>Contoh yang gagal karena fungsi luarnya tidak kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi adalah fungsi yang nilainya diperoleh dengan memasukkan keluaran fungsi dalam ke fungsi luar; syaratnya menuntut fungsi luar kontinu tepat di nilai yang didekati fungsi dalam. komposisinya ditulis (f ∘ g)(x) = f(g(x)); bila g kontinu di a dan f kontinu di g(a) maka f ∘ g kontinu di a; nilai perantaranya ditulis g(a) = L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama identifikasi fungsi dalam dan fungsi luarnya, lalu uji kekontinuan fungsi dalam di titik yang diperiksa, kemudian hitung nilai fungsi dalam di titik itu yaitu g(a) = L, selanjutnya uji kekontinuan fungsi luar tepat di L, dan simpulkan kekontinuan komposisinya bila keduanya terpenuhi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai √(x² + 1) yang merupakan komposisi fungsi dalam x² + 1 dan fungsi luar akar, keduanya kontinu sehingga hasilnya kontinu untuk semua x dengan nilai 1 pada x = 0 dan 3,16227766 pada x = 3; contoh kedua mengganti fungsi luarnya dengan fungsi lantai untuk menunjukkan sebuah komposisi yang gagal kontinu. Latihan: tentukan selang kekontinuan f(x) = ln(x − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Penularan dipakai sampai kekontinuan sebuah fungsi majemuk dinyatakan, tanpa bukti umum yang memakai urutan epsilon dan delta. Pengertian komposisi serta penguraian fungsi majemuk menjadi dua penyusunnya diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat pada fungsi luar yang dipakai di sini adalah syarat yang sama dengan yang ditetapkan pada Bab 11 buku ini, sedangkan peran syarat itu pada aturan rantai turunan sebuah komposisi dijelaskan di Buku 04 Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan fungsi elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kekontinuan fungsi luar di titik a dan bukan di nilai fungsi dalam pada titik itu; menganggap sebuah komposisi selalu kontinu karena kedua fungsinya tampak sederhana; lupa memeriksa domain fungsi luar sehingga komposisinya ditulis di luar daerah asalnya</p>

  </details>

  <details>
  <summary><h3>D. Domain kekontinuan keluarga fungsi elementer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan domain kekontinuan seluruh fungsi elementer dari sejumlah kecil fungsi dasar, sehingga pembaca tidak perlu menguji tiap fungsi dari definisinya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar fungsi dasar beserta domain kekontinuannya</li>
    <li>Cara menyusun fungsi majemuk dari daftar itu</li>
    <li>Perlakuan titik ujung domain</li>
    <li>Contoh penentuan domainnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi elementer adalah fungsi yang tersusun dari polinomial, rasional, akar, eksponensial, logaritma, dan trigonometri melalui sejumlah hingga operasi; domain kekontinuan adalah himpunan titik tempat fungsi itu kontinu. domain kekontinuan dinyatakan sebagai sebuah selang atau gabungan beberapa selang; titik ujung domain hanya dapat didekati dari satu arah sehingga syaratnya satu sisi; syarat sebuah akar ditulis x ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uraikan fungsi majemuk menjadi fungsi-fungsi dasarnya, lalu ambil domain kekontinuan tiap dasarnya, kemudian iris seluruh domain itu dan keluarkan titik yang membuat penyebut lenyap, selanjutnya periksa titik ujung domain dengan syarat satu sisi karena batasnya x ≥ 0, dan simpulkan himpunan akhirnya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menentukan domain kekontinuan √(4 − x²) dengan syarat 4 − x² ≥ 0 sehingga hasilnya −2 ≤ x ≤ 2, dengan nilai 2 pada x = 0 dan nilai 0 pada kedua ujungnya; contoh kedua menunjukkan x = 2,1 berada di luar domain karena 4 − 4,41 = −0,41 yang negatif sehingga akarnya tidak terdefinisi untuk masukan itu. Latihan: tentukan selang kekontinuan f(x) = (√(x + 2))/(x − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusunan daftar dikerjakan sampai domain kekontinuan sebuah fungsi majemuk dapat dinyatakan, tanpa penurunan kekontinuan fungsi trigonometri dari definisinya. Domain dan range fungsi eksponensial serta logaritma yang menjadi bagian daftar diterima dari sumbernya, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat penyebut tidak lenyap yang mempersempit domain ini adalah syarat yang sama dengan Subbab B di bab ini, sedangkan domain alami sebuah fungsi dari penyebut, akar, dan logaritma dijelaskan di Buku 01 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan fungsi elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan domain kekontinuan sama dengan domain fungsi tanpa memeriksa titik ujungnya; menggabungkan domain dengan gabungan dan bukan dengan irisan sehingga hasilnya terlalu lebar; lupa mengecualikan titik yang membuat penyebut lenyap pada sebuah fungsi majemuk</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi rasional di titik penyebutnya lenyap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua akibat yang sangat berbeda dari lenyapnya sebuah penyebut, yaitu lubang yang masih dapat dihapus dan perilaku tanpa batas yang tidak dapat dihapus</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua keluarga fungsi rasional di titik yang dikecualikan</li>
    <li>Ciri pembedanya pada pembilang, cara memutuskan jenisnya</li>
    <li>Nilai yang didekati pada tiap keluarga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembilang ikut lenyap berarti keduanya nol di titik itu sehingga faktor sekutunya dapat dibatalkan; pembilang tidak lenyap berarti hanya penyebutnya nol sehingga nilainya membesar tanpa batas. lubangnya ditulis sebagai titik (a; L) dengan L nilai bentuk tersederhana; perilaku tanpa batasnya ditulis lim f(x) = ∞ atau lim f(x) = −∞ pada sisi yang bersangkutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan titik yang dikecualikan ke pembilang dan penyebut, lalu catat apakah keduanya nol atau hanya penyebutnya, kemudian faktorkan bila keduanya nol dan batalkan faktor sekutunya, selanjutnya hitung nilai bentuk tersederhana di titik itu yaitu L = nilai yang didekati dari kedua sisi, dan simpulkan jenis kecacatannya dari hasil tersebut</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai (x² − 9)/(x − 3) di x = 3 yang pembilang dan penyebutnya sama-sama lenyap sehingga lubangnya bernilai 6, cocok dengan f(3,1) = 6,1 dan f(2,9) = 5,9; contoh kedua memakai (x + 1)/(x − 3) di x = 3 yang penyebutnya lenyap sendirian sehingga f(3,1) = 41 dan f(2,9) = −39 untuk perilaku tanpa batas. Latihan: jelaskan mengapa f(x) = √(x² − 1) tidak kontinu pada (−1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembedaan dikerjakan sampai jenis kecacatannya diputuskan dari nilai numerik di sekitar titik, tanpa penamaan garis yang didekati sebuah kurva. Penyederhanaan pecahan aljabar beserta syarat domain yang menyertainya diterima sebagai bahan yang sudah tersedia, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Penggolongan kecacatan yang menempatkan kedua keluarga ini pada jenis yang berbeda mengikuti Bab 9 buku ini, sedangkan faktor sekutu dan titik lubang terhapuskan pada fungsi rasional dijelaskan di Buku 01 Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan fungsi elementer.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan kedua keluarga itu sama-sama berlubang karena keduanya tidak terdefinisi di titik itu; membatalkan faktor sekutu lalu menganggap fungsi barunya identik dengan fungsi asalnya; menyimpulkan perilaku tanpa batas tanpa memeriksa tanda pada tiap sisinya</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kriteria keberadaan limit melalui kemonotonan</h2></summary>

<p><strong>Catatan:</strong> Keteraturan nilai dipakai sebagai pengganti perhitungan angka, karena pada fungsi monoton yang terbatas limit satu sisi ada di setiap titik meskipun nilainya tidak dapat dituliskan, dan pembaca dapat memutuskan kemonotonan sebuah fungsi pada selang, memakai keterbatasan sebagai jaminan keberadaan limit satu sisi, dan mengenali fungsi monoton yang limitnya tetap tidak berhingga, dan teori kekonvergenan dan seluruh uji deret tidak digarap di sini, sebab yang diambil hanyalah kemonotonan sebagai kriteria keberadaan limit satu sisi.</p>

  <details>
  <summary><h3>A. Fungsi naik dan turun pada selang sebagai keteraturan nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan pengertian fungsi naik dan fungsi turun pada sebuah selang sebagai keteraturan nilai yang diuji lewat dua titik sembarang, sehingga arah perubahan dapat diputuskan tanpa melihat bentuk grafiknya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi syarat naik dan syarat turun dengan dua titik sembarang</li>
    <li>Selang tempat syarat itu diuji</li>
    <li>Tanda selisih nilai yang menandai tiap arah</li>
    <li>Cara memutuskan kemonotonan sebuah fungsi pada selang yang diberikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi naik pada selang berarti setiap pasangan a dan b di selang itu dengan a < b memenuhi f(a) ≤ f(b); fungsi turun berarti f(a) ≥ f(b); monoton berarti salah satu dari kedua syarat itu berlaku untuk seluruh pasangan titik di selang tersebut. syarat naik ditulis a < b berakibat f(a) ≤ f(b), syarat turun ditulis a < b berakibat f(a) ≥ f(b), dan selang tempat syarat diuji ditulis [p; q] bila kedua ujungnya diikutkan atau (p; q) bila keduanya tidak diikutkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ambil dua titik sembarang a dan b di selang yang diuji dengan syarat a < b, lalu bentuk selisih f(b) − f(a), kemudian faktorkan atau sederhanakan selisih itu sampai tandanya terbaca, selanjutnya nyatakan kesimpulannya sebagai f(b) − f(a) ≥ 0 untuk fungsi naik atau f(b) − f(a) ≤ 0 untuk fungsi turun, dan uji ulang apakah tanda itu berlaku untuk setiap pasangan titik sebelum menyimpulkan kemonotonannya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menguji f(x) = x³ pada selang [−2; 2] dengan pasangan a = −1 dan b = 2 sehingga f(a) = −1 dan f(b) = 8 yang memenuhi −1 ≤ 8, artinya fungsi itu naik; contoh kedua menguji g(x) = 1/x untuk x > 0 dengan pasangan a = 1 dan b = 4 sehingga g(a) = 1 dan g(b) = 0,25 yang memenuhi 1 ≥ 0,25, artinya fungsi itu turun pada selang (0; ∞). Latihan: tunjukkan bahwa barisan aₙ = 1 − 1/n naik dan terbatas, lalu sebutkan limitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat diuji dengan membandingkan nilai pada dua titik lalu menentukan tanda selisihnya, tanpa memakai turunan karena alat itu belum tersedia pada buku ini. Keteraturan ini hanya menyatakan arah perubahan nilai dan sama sekali tidak memberi angka limitnya, sedangkan pengujian tanda selisih memakai turunan tidak dibahas di sini karena tuntas di: Buku 06 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Limit satu sisi yang keberadaannya dijamin oleh kemonotonan ini sudah diperkenalkan pada Bab 3 buku ini, sedangkan penafsiran arah perubahan nilai dari sebuah grafik dikerjakan di Buku 06 Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui kemonotonan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kemonotonan dari bentuk grafik tanpa menguji dua titik sembarang; memeriksa hanya satu pasangan titik lalu menyatakan syaratnya berlaku untuk seluruh selang; melupakan bahwa syarat naik membolehkan f(a) = f(b) sehingga fungsi konstan juga tergolong naik; menguji kemonotonan pada selang yang memuat titik di luar domain fungsinya</p>

  </details>

  <details>
  <summary><h3>B. Jaminan keberadaan limit satu sisi pada fungsi monoton terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa fungsi monoton yang nilainya terbatas memiliki limit kiri dan limit kanan di setiap titik dalam selangnya, walaupun nilai kedua limit itu tidak selalu dapat dituliskan sebagai angka sederhana</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi kriteria keberadaan limit satu sisi bagi fungsi monoton terbatas</li>
    <li>Alasan keterbatasan menyediakan batas atas terkecil dan batas bawah terbesar</li>
    <li>Bentuk nilai kedua limit pada sebuah titik loncat</li>
    <li>Batas kemampuan kriteria ini yang tidak menyebut angkanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terbatas berarti ada bilangan M sehingga |f(x)| ≤ M untuk setiap x di selang itu; limit kiri di c adalah nilai yang didekati f(x) ketika x menuju c dari bawah; limit kanan di c adalah nilai yang didekati f(x) ketika x menuju c dari atas. keterbatasan ditulis |f(x)| ≤ M, limit kiri ditulis lim f(x) untuk x menuju c dari bawah, limit kanan ditulis lim f(x) untuk x menuju c dari atas, dan keberadaan keduanya dinyatakan sebagai satu kalimat tanpa menuliskan angkanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pastikan fungsinya monoton pada selang yang memuat titik c, lalu pastikan pula nilainya terbatas sehingga ada M dengan |f(x)| ≤ M, kemudian nyatakan himpunan nilai di sebelah kiri c dan himpunan nilai di sebelah kanan c, selanjutnya ambil batas atas terkecil atau batas bawah terbesar dari himpunan yang bersangkutan sebagai nilai limit satu sisinya, dan uji ulang apakah kedua syarat tadi benar-benar terpenuhi sebelum menyimpulkan bahwa limit kiri dan limit kanan itu ada</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menelaah f(x) = floor(x)/2 pada selang [0; 4] yang monoton naik dan terbatas oleh M = 2 sehingga di c = 2 limit kirinya 0,5 dan limit kanannya 1, keduanya ada walaupun tidak sama; contoh kedua menelaah g(x) = x/(1 + x) untuk x ≥ 0 pada selang [0; 9] yang monoton naik dengan nilai 0,5 di x = 1, 0,75 di x = 3, dan 0,9 di x = 9 sehingga limit satu sisinya ada di setiap titik selang itu. Latihan: tunjukkan bahwa barisan aₙ = 2 + 1/n² turun dan terbatas di bawah.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan limit satu sisi, tanpa menurunkan buktinya dari himpunan pendekatan atau dari sifat kelengkapan. Kriteria ini menjamin keberadaan limit satu sisi tanpa memberi nilainya, dan landasan keberadaannya berupa sifat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: Buku 39 Bab 1.</p>
  <h4>Keterkaitan</h4>
  <p>Selisih antara limit kiri dan limit kanan sebagai satu-satunya jenis keterputusan yang dapat muncul pada fungsi monoton sudah digolongkan pada Bab 10 buku ini, sedangkan jaminan adanya batas atas terkecil bagi himpunan nilai yang terbatas dijelaskan di Buku 39 Bab 4. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui kemonotonan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keberadaan limit satu sisi sekaligus menjamin keduanya sama sehingga limit dua sisinya ikut ada; memakai kriteria ini pada fungsi yang monoton namun tidak terbatas nilainya; menyimpulkan sebuah angka dari kriteria ini padahal yang dijaminnya hanyalah keberadaan</p>

  </details>

  <details>
  <summary><h3>C. Batas atas dan batas bawah sebagai syarat yang tidak boleh dilewatkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa keterbatasan merupakan syarat yang berdiri sendiri dan tidak otomatis mengikuti kemonotonan, sehingga kedua syarat itu wajib diperiksa satu per satu sebelum kriteria keberadaan dipakai</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian batas atas dan batas bawah sebuah himpunan nilai</li>
    <li>Contoh fungsi monoton yang tidak memiliki batas atas hingga</li>
    <li>Contoh fungsi terbatas yang tidak monoton</li>
    <li>Cara memeriksa kedua syarat itu secara terpisah pada selang yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas sebuah himpunan nilai adalah bilangan M sehingga f(x) ≤ M untuk setiap x di selang itu; batas bawah adalah bilangan m sehingga m ≤ f(x) untuk setiap x di selang itu; terbatas berarti kedua bilangan semacam itu ada sekaligus. batas atas ditulis f(x) ≤ M, batas bawah ditulis m ≤ f(x), keterbatasan keduanya diringkas sebagai m ≤ f(x) ≤ M, dan ketiadaan batas atas dinyatakan dengan menunjukkan bahwa untuk setiap M ada x sehingga f(x) > M.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tebak satu bilangan M sebagai calon batas atas, lalu uji apakah f(x) ≤ M berlaku untuk setiap x di selang yang ditinjau, kemudian bila ada satu saja x dengan f(x) > M nyatakan calon itu gugur dan naikkan tebakannya, selanjutnya ulangi pengujian yang sama untuk calon batas bawah m dengan syarat m ≤ f(x), dan simpulkan fungsi itu terbatas hanya bila kedua pengujian tersebut berhasil</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memeriksa g(x) = 1/x pada selang (0; 1] yang monoton turun namun tidak memiliki batas atas hingga karena g(0,1) = 10 dan g(0,01) = 100 menunjukkan nilainya dapat sebesar apa pun; contoh kedua memeriksa h(x) = x/(1 + x) untuk x ≥ 0 yang memenuhi 0 ≤ h(x) < 1 dengan nilai 0,5 di x = 1 dan 0,9 di x = 9 sehingga batas atas 1 dan batas bawah 0 keduanya ada. Latihan: tentukan limit barisan aₙ = 3 − 2/n memakai kemonotonan dan keterbatasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dikerjakan sampai pembaca dapat menyebut satu bilangan M yang membatasi atau menunjukkan bahwa bilangan semacam itu tidak ada, tanpa masuk ke pembahasan batas atas terkecil sebagai sebuah bilangan. Selang yang ditinjau wajib disebutkan lebih dulu karena keterbatasan bergantung pada selangnya, dan pembahasan batas atas terkecil sebagai sebuah bilangan tidak dibahas di sini karena tuntas di: Buku 39 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Perilaku fungsi yang nilainya membesar melewati setiap bilangan sudah diuraikan pada Bab 12 buku ini, sedangkan sifat hasil bagi yang menjadi sumber contoh tak terbatas di sini disediakan di Buku 01 Bab 13. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui kemonotonan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi monoton otomatis terbatas tanpa memeriksa ujung selangnya; menyebut sebuah bilangan sebagai batas atas tanpa mengujinya untuk setiap x di selang itu; memeriksa keterbatasan pada selang yang lebih luas daripada selang yang dipakai dalam kriteria keberadaan</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan kriteria ketika kemonotonan atau keterbatasan hilang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa hilangnya salah satu dari kedua syarat sudah cukup untuk membuat kriteria keberadaan tidak dapat dipakai, dan bahwa kegagalan kriteria itu tidak berarti limitnya pasti tidak ada</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua bentuk kegagalan yaitu fungsi terbatas yang tidak monoton dan fungsi monoton yang tidak terbatas</li>
    <li>Contoh angka masing-masing</li>
    <li>Arti kegagalan bagi alur kerja pembaca</li>
    <li>Teknik pengganti yang harus dipakai sesudah kegagalan itu dikenali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan kriteria berarti syarat kemonotonan atau syarat keterbatasan tidak terpenuhi sehingga keberadaan limit satu sisi tidak dapat dijamin oleh kriteria itu; kriteria yang tidak perlu berarti syaratnya cukup namun tidak wajib; melarikan diri berarti nilainya melewati setiap bilangan yang ditetapkan lebih dulu. ketiadaan jaminan ditulis sebagai kriteria tidak berlaku, syarat yang gagal disebut dengan namanya, dan pelarian nilai ditulis |f(x)| > M untuk setiap M yang diberikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah fungsinya monoton pada selang yang ditinjau dengan menguji dua titik sembarang, lalu periksa apakah nilainya terbatas dengan mencari calon M sehingga |f(x)| ≤ M, kemudian bila salah satu pemeriksaan itu gagal nyatakan kriteria ini tidak berlaku untuk fungsi tersebut, selanjutnya hitung nilai fungsinya pada beberapa titik yang mendekati titik tujuannya untuk melihat perilaku yang sebenarnya, dan simpulkan teknik pengganti mana yang harus dipakai sesudah kegagalan itu</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menelaah f(x) = x² pada selang [−1; 1] yang terbatas oleh M = 1 namun tidak monoton karena f(−0,5) = 0,25 lalu f(0) = 0 lalu f(0,5) = 0,25 sehingga kriteria tidak berlaku padahal limitnya tetap ada di setiap titik; contoh kedua menelaah g(x) = 1/x pada selang (0; 1] yang monoton turun namun tidak terbatas karena g(0,1) = 10 dan g(0,01) = 100 sehingga limitnya di 0 bukan sebuah bilangan hingga. Latihan: tunjukkan bahwa barisan aₙ = n/(n + 1) naik dan terbatas di atas oleh 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Kegagalan dikenali lewat hitungan nilai pada beberapa titik dan lewat penolakan syaratnya, tanpa membuktikan ketiadaan limit secara formal dari ingkaran definisi. Kegagalan kriteria tidak menyimpulkan ketiadaan limit, dan alat untuk menolak keberadaan sebuah limit secara formal sudah tersedia pada Bab 2 buku ini sehingga tidak ada materi yang didelegasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Alat untuk menolak keberadaan sebuah limit secara formal adalah ingkaran definisi yang dibangun pada Bab 2 buku ini, sedangkan sifat pangkat dua sebuah bilangan real yang dipakai contoh pertama dijelaskan di Buku 01 Bab 18. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui kemonotonan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan limitnya tidak ada hanya karena kriterianya gagal padahal kriteria itu tidak perlu; memakai kriteria ini pada fungsi yang monoton hanya di sebagian selangnya; mengabaikan bahwa sebuah fungsi terbatas yang tidak monoton masih dapat memiliki limit di setiap titik</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi lantai dengan loncatan sebanyak bilangan bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kriteria kemonotonan pada fungsi lantai yang meloncat di setiap bilangan bulat, sehingga pembaca melihat bahwa banyaknya loncatan sekalipun tidak membatalkan keberadaan limit satu sisi</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku floor(x) pada selang [0</li>
    <li>5] beserta kelima titik loncatnya, nilai limit kiri dan limit kanan di tiap loncatan, keterbatasan fungsi ini oleh ujung selangnya, dan arti kasus ini bagi fungsi monoton yang terputus di banyak titik sekaligus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi lantai adalah fungsi yang memetakan x ke bilangan bulat terbesar yang tidak melebihi x; titik loncat adalah titik tempat limit kiri dan limit kanannya berbeda; banyaknya loncatan pada selang [0; 5] sama dengan banyaknya bilangan bulat di dalam selang itu. fungsi lantai ditulis floor(x), sebuah loncatan di c ditandai oleh floor(c) dikurangi limit kirinya sama dengan 1, dan himpunan titik loncatnya pada selang [0; 5] ditulis {1, 2, 3, 4, 5}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama daftar bilangan bulat yang berada di dalam selang yang ditinjau, lalu hitung limit kiri di tiap bilangan bulat itu sebagai nilai lantai dari bilangan sebelumnya, kemudian hitung limit kanannya sebagai nilai lantai di bilangan itu sendiri, selanjutnya bandingkan keduanya untuk memastikan selisihnya tepat 1 yaitu floor(c) dikurangi limit kirinya = 1, dan uji ulang keterbatasannya dengan menyebut batas atas 5 serta batas bawah 0 sebelum menyimpulkan bahwa limit satu sisi ada di setiap titik</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung floor(x) pada selang [0; 5] di c = 3 dengan limit kiri 2, limit kanan 3, dan nilai fungsinya 3 sehingga loncatannya berukuran 1; contoh kedua menghitung floor(x)/2 untuk x ≥ 0 pada selang yang sama di c = 3 dengan limit kiri 1 dan limit kanan 1,5 sehingga loncatannya berukuran 0,5 dan keterbatasannya tetap terjaga oleh batas atas 2,5. Latihan: jelaskan mengapa kemonotonan saja tidak cukup menjamin kekonvergenan tanpa keterbatasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dihitung titiknya satu per satu sampai pembaca dapat menyebut nilai kedua limit satu sisi di setiap bilangan bulat, tanpa membuktikan kriteria itu secara umum. Fungsi lantai diterima sebagai fungsi yang sudah terdefinisi dengan baik di setiap bilangan real, dan pembahasannya sebagai sebuah fungsi sepotong tidak dibahas di sini karena tuntas di: Buku 02 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Jenis keterputusan yang muncul di setiap loncatan ini adalah loncat hingga yang sudah dibedakan dari jenis lainnya pada Bab 10 buku ini, sedangkan pembacaan bentuk tangga pada grafik fungsi lantai dikerjakan di Buku 02 Bab 6. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 limit melalui kemonotonan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi yang meloncat di banyak titik pasti kehilangan limit satu sisinya; menghitung limit kanan di sebuah bilangan bulat dengan nilai lantai dari bilangan sebelumnya; menyebut banyaknya loncatan pada selang buka dan pada selang tutup dengan angka yang sama</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Bentuk berulang, bersarang, dan rekursif</h2></summary>

<p><strong>Catatan:</strong> Nilai limit didekati melalui pengulangan sebuah aturan, yaitu akar bersarang, pecahan bersusun, dan relasi berulang ordo pertama yang calon nilainya diuji melalui titik tetap, dan pembaca mampu menyusun relasi berulang dari sebuah bentuk bersarang, memperkirakan nilainya lewat persamaan titik tetap, serta menjaga perkiraan itu dengan selang yang mengecil dan kemonotonan yang diperiksa lebih dulu, dan bukti umum kekonvergenan relasi berulang tidak dikerjakan di bab ini. Bukti umum kekonvergenan relasi berulang milik Buku 29, dan kriteria kemonotonan disediakan oleh Bab 14 buku ini; yang digarap adalah cara menemukan nilainya.</p>

  <details>
  <summary><h3>A. Mengenal bentuk yang mendefinisikan dirinya sendiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa sebuah bentuk dapat memuat dirinya sendiri di dalam dirinya, misalnya akar bersarang dan pecahan bersusun, sehingga bentuk semacam itu wajib dibaca sebagai sebuah proses pengulangan dan bukan sebagai ungkapan yang sudah selesai</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga wujud bentuk yang mendefinisikan dirinya sendiri yaitu akar bersarang, pecahan bersusun, dan relasi berulang ordo pertama</li>
    <li>Cara menuliskan tiap wujud sebagai aturan pengulangan</li>
    <li>Jumlah pengulangan yang terhingga sebagai hampiran</li>
    <li>Tanda yang menunjukkan sebuah bentuk tergolong wujud ini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar bersarang adalah bentuk yang memuat akar dari dirinya sendiri; pecahan bersusun adalah pecahan yang penyebutnya memuat pecahan serupa; relasi berulang ordo pertama adalah aturan yang menentukan suku berikutnya dari satu suku sebelumnya saja. akar bersarang dua tingkat ditulis √(2 + √2), pecahan bersusun dua tingkat ditulis 1 + 1/(1 + 1), dan relasi berulang ditulis x berikutnya = √(2 + x) dengan nilai awalnya ditetapkan lebih dulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis bentuknya sampai sejumlah tingkat yang terhingga, lalu hitung nilainya dari tingkat paling dalam ke luar, kemudian bandingkan hasilnya dengan nilai bentuk yang tingkatnya ditambah satu, selanjutnya nyatakan aturan pengulangannya sebagai x berikutnya = f(x) sehingga bentuk semula adalah titik tetap dari f, dan uji ulang apakah aturan itu menghasilkan nilai yang semakin mendekati sebuah bilangan tertentu</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung √(2 + √2) untuk x awal = 0 sebagai bentuk dua tingkat yang nilainya 1,84775907 dan membandingkannya dengan √2 = 1,41421356 sebagai bentuk satu tingkat; contoh kedua menghitung pecahan bersusun tiga tingkat 1 + 1/(1 + 1/(1 + 1)) yang nilainya 1,66666667 dan membandingkannya dengan bentuk dua tingkat yaitu 1,5 sehingga keduanya bergerak mendekati 1,61803399. Latihan: tentukan tiga suku pertama barisan a₁ = 1 dan aₙ₊₁ = (aₙ + 2)/2, lalu sebut dugaan limitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk dikenali dan ditulis ulang sebagai aturan pengulangan sampai pembaca dapat menyebut suku berikutnya dari satu suku sebelumnya, tanpa membahas kekonvergenannya lebih dulu. Penulisan bentuk bersarang hanya sah sebagai singkatan dari sebuah proses pengulangan yang jumlahnya terhingga, dan penafsirannya sebagai komposisi fungsi yang diulang tidak dibahas di sini karena tuntas di: Buku 02 Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Cara memperkirakan sebuah nilai lewat hitungan berhingga yang semakin rapat sudah dipakai sejak Bab 1 buku ini, sedangkan penulisan bentuk berulang sebagai komposisi yang diulang dijelaskan di Buku 02 Bab 12. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca bentuk bersarang sebagai ungkapan yang sudah selesai padahal ia singkatan dari sebuah proses; menghitung nilainya dari luar ke dalam sehingga tingkat paling dalam terlewat; menyamakan bentuk yang tingkatnya terhingga dengan bentuk yang tingkatnya tak terhingga tanpa memeriksa kekonvergenannya</p>

  </details>

  <details>
  <summary><h3>B. Titik tetap sebagai calon nilai dan cara mengujinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan bahwa nilai sebuah bentuk berulang adalah titik tetap dari aturan pengulangannya, sehingga nilainya dapat ditemukan dengan menyelesaikan persamaan titik tetap lalu menyaring akarnya memakai syarat tanda dan selangnya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian titik tetap sebuah aturan</li>
    <li>Persamaan yang diperoleh dengan mengganti bentuk itu dengan x</li>
    <li>Penyaringan akar yang tidak memenuhi syarat tanda</li>
    <li>Cara menguji calon nilai dengan substitusi balik</li>
    <li>Arti ketunggalan titik tetap bagi nilai bentuk semula</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tetap sebuah aturan f adalah bilangan x yang memenuhi f(x) = x; calon nilai adalah sebuah akar persamaan titik tetap yang belum disaring; akar yang sah adalah akar yang terletak di selang tempat bentuk semula mengambil nilainya. persamaan titik tetap ditulis x = f(x), bentuk akar bersarang ditulis x = √(2 + x) sehingga kuadratnya menjadi x² = 2 + x, dan penyaringan akarnya ditulis dengan syarat x ≥ 0 karena akar kuadrat tidak bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama ganti bentuk berulang itu dengan x sehingga diperoleh persamaan x = f(x), lalu pindahkan seluruh suku ke satu ruas agar persamaannya menjadi sebuah polinom, kemudian faktorkan polinom itu dan sebut semua akarnya, selanjutnya saring akarnya dengan syarat tanda dan dengan selang tempat bentuk semula berada, dan uji ulang akar yang tersisa dengan mensubstitusikannya balik ke aturan semula sebelum menyimpulkan nilainya</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menyelesaikan x = √(2 + x) untuk akar bersarang yang mengulang dirinya sehingga diperoleh x² − x − 2 = 0 dengan akar 2 dan −1, lalu syarat x ≥ 0 menyisakan x = 2 yang diuji balik sebagai √(2 + 2) = 2; contoh kedua menyelesaikan x = 1 + 1/x untuk pecahan bersusun sehingga diperoleh x² − x − 1 = 0 dengan akar positif (1 + √5)/2 = 1,61803399 yang diuji balik sebagai 1 + 1/1,61803399 = 1,61803399. Latihan: tentukan limit barisan bersarang aₙ₊₁ = √(2aₙ) dengan a₁ = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan titik tetap diselesaikan sampai seluruh akarnya diperoleh lalu disaring dan diuji balik, tanpa membuktikan bahwa pengulangannya benar-benar menuju akar yang tersisa. Persamaan titik tetap hanya menghasilkan calon nilai dan tidak menjamin pengulangannya menuju calon itu, sedangkan jaminan ketunggalan titik tetap bagi sebuah aturan yang mengerut tidak dibahas di sini karena tuntas di: Buku 39 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Kriteria kemonotonan yang menjamin pengulangan ini bergerak searah disediakan oleh Bab 14 buku ini, sedangkan ketunggalan titik tetap bagi sebuah aturan yang mengerut dibuktikan di Buku 39 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima seluruh akar persamaan titik tetap tanpa menyaringnya dengan syarat tanda; menguji calon nilai hanya dengan menghitung akarnya tanpa mensubstitusikannya balik ke aturan semula; menganggap titik tetap yang tunggal otomatis membuat pengulangannya konvergen dari setiap nilai awal</p>

  </details>

  <details>
  <summary><h3>C. Penjagaan nilai melalui selang yang mengecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga calon nilai sebuah bentuk berulang dengan sebuah selang yang panjangnya mengecil pada setiap langkah, sehingga pembaca dapat menyebut ketelitian perkiraannya dan tahu kapan pengulangannya boleh dihentikan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara membentuk selang yang memuat nilai sebenarnya dari dua perkiraan berurutan</li>
    <li>Panjang selang sebagai batas galat</li>
    <li>Syarat penghentian pengulangan berdasarkan ketelitian yang diminta</li>
    <li>Peran kemonotonan dalam menjamin selang itu benar-benar mengecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang penjagaan adalah selang yang memuat nilai sebenarnya dan kedua ujungnya berupa dua perkiraan berurutan; panjang selang adalah selisih kedua ujungnya; galat sebuah perkiraan adalah selisih antara perkiraan itu dan nilai sebenarnya yang besarnya tidak melebihi panjang selang. selang penjagaan ditulis [a; b] dengan a ≤ nilai sebenarnya ≤ b, panjangnya ditulis b − a, dan syarat penghentiannya ditulis b − a ≤ 0,0001 bila ketelitian empat angka di belakang koma yang diminta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung dua perkiraan berurutan dari aturan pengulangannya, lalu tentukan mana yang lebih kecil dan mana yang lebih besar dengan memeriksa kemonotonan pengulangannya, kemudian bentuk selang yang kedua ujungnya adalah kedua perkiraan itu dan hitung panjangnya sebagai b − a = selisih keduanya, selanjutnya bandingkan panjang selang tersebut dengan ketelitian yang diminta, dan nyatakan pengulangannya boleh dihentikan bila panjang selangnya sudah tidak melebihi ketelitian itu</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menjaga nilai pengulangan √(2 + x) untuk x awal = 0 dengan perkiraan berurutan 1,41421356 lalu 1,84775907 lalu 1,96157056 lalu 1,99036945 sehingga selang [1,99036945; 2] panjangnya 0,00963055; contoh kedua melanjutkan pengulangan itu satu langkah lagi yang memberi 1,99759091 sehingga selangnya menjadi [1,99759091; 2] dengan panjang 0,00240909 dan ketelitiannya membaik. Latihan: tentukan limit aₙ₊₁ = 1 + 1/aₙ dengan a₁ = 1 bila limitnya ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjagaan dikerjakan sampai pembaca dapat menuliskan selang beserta panjangnya pada setiap langkah, tanpa menurunkan laju kekonvergenan pengulangannya. Penjagaan ini mengandaikan nilai sebenarnya terletak di dalam selang yang dibentuk, dan jaminan adanya satu titik persekutuan bagi selang bersarang yang mengecil tidak dibahas di sini karena tuntas di: Buku 39 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Kemonotonan yang menjamin selang ini mengecil searah adalah kriteria yang dibangun pada Bab 14 buku ini, sedangkan pengertian baris nilai yang menuju satu bilangan dituntaskan di Buku 29 Bab 3. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut panjang selang sebagai nilai sebenarnya padahal ia hanyalah batas atas galatnya; menghentikan pengulangan sebelum panjang selangnya memenuhi ketelitian yang diminta; membentuk selang dari dua perkiraan yang tidak berurutan sehingga nilai sebenarnya dapat terletak di luarnya</p>

  </details>

  <details>
  <summary><h3>D. Siklus dan pelarian nilai sebagai dua bentuk kegagalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua kegagalan sebuah pengulangan yaitu nilai yang berputar di antara beberapa bilangan dan nilai yang membesar tanpa batas, sehingga pembaca tidak menyebut salah satu dari keduanya sebagai kekonvergenan</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri sebuah siklus beserta periodenya, ciri pelarian nilai</li>
    <li>Cara mengenal keduanya dari beberapa suku pertama pengulangan</li>
    <li>Tindakan yang harus diambil sesudah kegagalan itu dikenali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus adalah keadaan ketika sebuah pengulangan kembali ke nilai yang sudah pernah muncul sehingga baris nilainya berulang dengan periode tertentu; pelarian nilai adalah keadaan ketika besar nilainya melewati setiap bilangan yang ditetapkan lebih dulu; periode adalah banyaknya langkah sebelum pengulangan kembali ke nilai semula. sebuah siklus berperiode dua ditulis sebagai baris nilai 2 lalu 0,5 lalu 2, pelarian ditulis |x| > M untuk setiap M yang diberikan, dan kegagalan kekonvergenan dinyatakan dengan menyebut bahwa baris nilainya tidak menuju satu bilangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung beberapa suku pengulangan dari nilai awal yang ditetapkan, lalu bandingkan suku-suku itu untuk melihat apakah ada nilai yang muncul kembali, kemudian bila ada nilai yang berulang nyatakan pengulangannya bersiklus dan sebut periodenya sebagai p = banyaknya langkah sebelum nilainya kembali, selanjutnya bila nilainya membesar terus uji apakah ia melewati setiap bilangan M yang ditetapkan untuk menyatakan pelarian, dan simpulkan jenis kegagalannya sebelum memilih tindakan perbaikan</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama mengulang aturan x berikutnya = 1/x untuk x awal = 2 sehingga memperoleh 0,5 lalu kembali ke 2 yang berarti pengulangannya bersiklus dengan periode dua dan tidak memiliki satu nilai tujuan; contoh kedua mengulang aturan x berikutnya = x² untuk x awal = 2 sehingga memperoleh 4, 16, dan 256 yang berarti nilainya melarikan diri karena melewati setiap bilangan yang ditetapkan. Latihan: tentukan dua suku pertama aₙ₊₁ = 3 − aₙ/2 dengan a₁ = 1, lalu tentukan limitnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kegagalan dikenali dengan menghitung beberapa suku pengulangan lalu membandingkannya, tanpa menurunkan syarat umum kekonvergenan sebuah relasi berulang. Pengenalan kegagalan ini bersandar pada sejumlah suku yang terhingga sehingga tidak dapat menggantikan sebuah syarat umum, dan syarat umum kekonvergenan sebuah relasi berulang tidak dibahas di sini karena tuntas di: Buku 29 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Pelarian nilai yang membuat sebuah limit tidak berupa bilangan hingga sudah diuraikan pada Bab 12 buku ini, sedangkan syarat umum kekonvergenan sebuah relasi berulang dituntaskan di Buku 29 Bab 3. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut sebuah siklus sebagai kekonvergenan karena nilainya tetap berada di sekitar bilangan yang sama; menghentikan pengulangan pada suku pertama yang tampak besar lalu menyimpulkan pelarian tanpa memeriksa suku berikutnya; mengganti nilai awalnya tanpa mencatat bahwa jenis kegagalannya dapat berubah</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: akar bersarang yang nilainya bilangan bulat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji seluruh alur bentuk berulang pada sebuah akar bersarang yang ternyata bernilai bilangan bulat, sehingga pembaca melihat bahwa titik tetap, selang penjagaan, dan kemonotonan menghasilkan angka yang tepat dan bukan sekadar hampiran</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan titik tetap dari sebuah akar bersarang dengan angka 6</li>
    <li>Penyaringan kedua akarnya</li>
    <li>Pengulangan numerik yang menuju bilangan bulat itu</li>
    <li>Selang penjagaan pada tiap langkahnya</li>
    <li>Arti ketepatan ini bagi pembaca</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akar bersarang bernilai bulat adalah bentuk berulang yang titik tetapnya berupa sebuah bilangan bulat; substitusi balik adalah pemeriksaan dengan memasukkan titik tetap itu ke aturan semula; suku pengulangan adalah nilai yang diperoleh pada tiap langkah pengulangan. bentuknya ditulis x = √(6 + x), persamaan titik tetapnya menjadi x² − x − 6 = 0 dengan akar 3 dan −2, dan syarat x ≥ 0 menyisakan x = 3 sebagai satu-satunya calon nilai yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis persamaan titik tetapnya sebagai x = √(6 + x), lalu kuadratkan kedua ruasnya sehingga diperoleh x² = 6 + x dan pindahkan seluruh suku agar menjadi x² − x − 6 = 0, kemudian faktorkan menjadi (x − 3)(x + 2) = 0 dan sebut kedua akarnya, selanjutnya saring dengan syarat x ≥ 0 sehingga tersisa x = 3, dan uji ulang dengan mensubstitusikan balik √(6 + 3) = 3 sebelum menyimpulkan nilainya tepat 3</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama mengulang x berikutnya = √(6 + x) untuk x awal = 0 sehingga memperoleh 2,44948974 lalu 2,9068006 lalu 2,98442634 lalu 2,99740327 yang jelas menuju 3; contoh kedua memeriksa selang penjagaan pada langkah keempatnya yaitu [2,99740327; 3] dengan panjang 0,00259673 sehingga ketelitiannya sudah mencapai tiga angka di belakang koma. Latihan: jelaskan mengapa barisan aₙ₊₁ = 2aₙ dengan a₁ = 1 tidak mempunyai limit berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dihitung sampai nilai bulatnya terbukti lewat substitusi balik dan lewat empat suku pengulangan, tanpa membahas akar bersarang dengan angka yang lain. Bentuk akar bersarang di sini diartikan sebagai pengulangan yang jumlahnya tak terhingga dan nilainya ada, sedangkan jaminan keberadaan nilai itu bagi sebuah aturan yang mengerut tidak dibahas di sini karena tuntas di: Buku 39 Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Kemonotonan pengulangan ini yang membuat selang penjagaannya mengecil searah dijamin oleh kriteria pada Bab 14 buku ini, sedangkan operasi akar dan pangkat yang dipakai untuk menyaring akarnya disediakan di Buku 01 Bab 4. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 bentuk rekursif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai bulat yang diperoleh berarti pengulangannya tidak perlu diperiksa lagi; menerima akar −2 sebagai nilai bentuk semula padahal syarat x ≥ 0 menolaknya; menghitung suku pengulangan dari dalam ke luar sehingga urutan nilainya terbalik</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Teorema nilai ekstrem dan kekontinuan seragam</h2></summary>

<p><strong>Catatan:</strong> Dua sifat yang menuntut sifat kompak selang tertutup [a, b] dibahas bersamaan, yaitu tercapainya nilai terbesar dan terkecil sebagai jaminan kontinu pada selang kompak — bukan sekadar syarat perlu domain tertutup — serta kekontinuan seragam yang menyediakan satu delta untuk seluruh titik dengan urutan tetap epsilon lebih dulu lalu delta yang hanya bergantung epsilon dan titik dipilih sesudah delta, sehingga pembaca dapat memutuskan kapan teorema nilai ekstrem berlaku, menjelaskan kegagalannya pada selang buka atau fungsi terputus, membedakan kekontinuan titik demi titik dari kekontinuan seragam, serta menilai bahwa kegagalan satu calon delta bukan bukti ketidakteraturan melainkan tanda delta itu kurang ketat, sedangkan kedua teorema diterima sebagai pernyataan jadi dan tidak dibuktikan dari kelengkapan bilangan real. Pembuktian kedua teorema tidak diulang di sini dan tuntas di: Buku 39 Bab 1, Bab 4, dan Bab 5; kekontinuan yang dipakai sudah didefinisikan pada Bab 9 dan Bab 13 buku ini.</p>

  <details>
  <summary><h3>A. Beda batas atas dan nilai yang benar-benar dicapai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sebuah bilangan yang hanya membatasi nilai sebuah fungsi dari bilangan yang benar-benar dicapai sebagai nilai fungsi, sebab keduanya sering disamakan padahal yang kedua menuntut adanya titik tempat nilai itu terjadi</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian batas atas dan pengertian nilai terbesar yang dicapai</li>
    <li>Contoh fungsi terbatas yang tidak mencapai batasnya pada selang buka</li>
    <li>Contoh fungsi yang mencapainya pada selang tutup</li>
    <li>Cara memeriksa pencapaian itu dengan mencari titiknya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas adalah bilangan M dengan f(x) ≤ M untuk setiap x di selang itu; nilai terbesar yang dicapai adalah bilangan M dengan f(x) ≤ M untuk setiap x dan ada sebuah titik c di selang itu sehingga f(c) = M; selang buka tidak mengikutkan kedua ujungnya sedangkan selang tutup mengikutkannya. batas atas ditulis f(x) ≤ M, pencapaiannya ditulis f(c) = M dengan c berada di dalam selang, dan ketiadaan pencapaian dinyatakan dengan menunjukkan bahwa f(x) < M untuk setiap x di selang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan satu calon batas atas M dari perilaku fungsinya, lalu uji apakah f(x) ≤ M berlaku untuk setiap x di selang yang ditinjau, kemudian cari sebuah titik c di selang itu yang memenuhi f(c) = M, selanjutnya bila titik semacam itu tidak ada tunjukkan bahwa f(x) < M untuk setiap x sehingga batasnya tidak pernah dicapai, dan simpulkan bedanya dengan menyebut selang mana yang mengizinkan pencapaian</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menelaah f(x) = x pada selang (0; 1) yang terbatas oleh 1 dengan f(0,9) = 0,9 dan f(0,99) = 0,99 namun tidak pernah mencapai 1 karena setiap titik di selang itu kurang dari 1; contoh kedua menelaah fungsi yang sama untuk x pada selang [0; 1] yang mencapai batasnya di c = 1 sebab f(1) = 1 walaupun kedua selang itu berisi titik yang hampir sama. Latihan: tentukan nilai maksimum dan minimum f(x) = x² − 4x pada [0, 3] beserta titiknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan ini ditunjukkan lewat dua selang yang isinya hampir sama sehingga pembaca dapat menyebut titik pencapaiannya atau menunjukkan bahwa titik semacam itu tidak ada. Perbedaan ini bergantung pada selang yang dipilih sehingga selangnya wajib disebut lebih dulu, dan pembahasan batas atas terkecil sebagai sebuah bilangan tidak dibahas di sini karena tuntas di: Buku 39 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Keterbatasan sebagai syarat yang berdiri sendiri sudah diperiksa pada Bab 14 buku ini, sedangkan pengertian batas atas terkecil bagi sebuah himpunan nilai dijelaskan di Buku 39 Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 teorema nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut sebuah batas atas sebagai nilai terbesar yang dicapai tanpa mencari titik pencapaiannya; memeriksa pencapaian pada selang buka yang kedua ujungnya tidak diikutkan; menganggap fungsi yang terbatas pasti memiliki nilai terbesar pada selang mana pun</p>

  </details>

  <details>
  <summary><h3>B. Bunyi teorema nilai ekstrem dan syarat selang tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan teorema nilai ekstrem beserta kedua syaratnya secara tepat, yaitu kekontinuan pada sebuah selang yang tertutup dan terbatas, sehingga pembaca dapat memutuskan kapan teorema itu boleh dipakai</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bunyi teorema nilai ekstrem</li>
    <li>Kedua syarat yang tidak boleh dilewatkan</li>
    <li>Contoh pemakaian yang sah pada sebuah polinom</li>
    <li>Contoh penolakan ketika salah satu syaratnya hilang</li>
    <li>Bentuk kesimpulan yang dihasilkan teorema ini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai ekstrem menyatakan sebuah fungsi yang kontinu pada selang tertutup dan terbatas mencapai nilai terbesar dan nilai terkecilnya di selang itu; kontinu pada sebuah selang berarti kontinu di setiap titik dalam selang termasuk kedua ujungnya dengan limit satu sisi yang sesuai. selang tertutup dan terbatas ditulis [a; b] dengan a dan b berupa bilangan hingga, dan kesimpulan teoremanya ditulis ada c dan d di [a; b] sehingga f(c) ≤ f(x) ≤ f(d) untuk setiap x di selang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah selangnya tertutup dan terbatas dengan menyebut kedua ujungnya sebagai bilangan hingga, lalu periksa kekontinuan fungsinya di setiap titik selang itu termasuk kedua ujungnya, kemudian bila kedua syarat itu terpenuhi nyatakan nilai terbesar dan nilai terkecilnya pasti dicapai, selanjutnya cari titik c dan d tempat keduanya dicapai sehingga f(c) ≤ f(x) ≤ f(d) dengan menghitung nilai fungsi pada titik-titik yang dicurigai, dan uji ulang bahwa tidak ada titik lain di selang itu yang memberi nilai lebih besar atau lebih kecil</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memakai teorema ini untuk f(x) = x² − 2x pada selang [0; 3] yang kontinu dan selangnya tertutup sehingga nilai terkecilnya −1 dicapai di x = 1 dan nilai terbesarnya 3 dicapai di x = 3 dengan f(0) = 0 serta f(2) = 0 sebagai pembanding; contoh kedua menolak pemakaiannya untuk g(x) = x pada selang (0; 1) karena selangnya tidak tertutup sehingga batas atas 1 tidak pernah dicapai walaupun fungsinya kontinu. Latihan: tentukan nilai maksimum dan minimum f(x) = x³ − 3x pada [−2, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan nilai terbesar dan nilai terkecil, tanpa menurunkannya dari sifat kelengkapan bilangan real. Teorema ini diterima tanpa pembuktian dari sifat kelengkapan bilangan real, dan pembuktian itu tidak dibahas di sini karena tuntas di: Buku 39 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Kekontinuan di sebuah titik yang menjadi syarat pertama teorema ini sudah ditetapkan pada Bab 9 buku ini, sedangkan pencarian nilai ekstrem sebuah fungsi dengan alat turunan dikerjakan di Buku 06 Bab 16. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 teorema nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teorema ini pada sebuah selang buka lalu menyimpulkan nilai terbesarnya ada; memeriksa kekontinuan hanya di titik dalam dan melupakan kedua ujung selangnya; menyebut nilai terbesar sebagai sebuah batas atas tanpa menunjukkan titik pencapaiannya</p>

  </details>

  <details>
  <summary><h3>C. Kekontinuan seragam dan satu delta untuk seluruh titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan kekontinuan seragam sebagai kekontinuan yang satu deltanya berlaku untuk seluruh titik di selang itu sekaligus, dan membedakannya dari kekontinuan titik demi titik yang deltanya boleh berbeda di tiap titik</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda urutan penetapan delta dan epsilon pada kedua jenis kekontinuan</li>
    <li>Contoh fungsi yang kontinu seragam pada seluruh garis real</li>
    <li>Contoh fungsi yang kontinu namun tidak seragam pada sebuah selang buka</li>
    <li>Arti satu delta bagi seluruh selang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan titik demi titik berarti untuk setiap titik dan setiap epsilon ada delta yang bergantung pada titik itu; kekontinuan seragam berarti untuk setiap epsilon ada satu delta yang berlaku untuk setiap pasangan titik di selang itu; delta seragam adalah delta yang tidak bergantung pada titiknya. kekontinuan seragam ditulis untuk setiap epsilon > 0 ada delta > 0 sehingga |x − y| < delta berakibat |f(x) − f(y)| < epsilon bagi setiap x dan y di selang itu, dan ketergantungan delta pada titiknya ditandai dengan menulis delta sebagai fungsi dari titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan epsilon lebih dulu tanpa menyebut titiknya, lalu cari delta yang hanya bergantung pada epsilon, kemudian uji delta itu pada dua titik sembarang di selang dengan memeriksa apakah |x − y| < delta berakibat |f(x) − f(y)| < epsilon, selanjutnya bila satu calon delta gagal pada satu pasangan titik nyatakan bahwa calon delta itu kurang ketat dan cari delta baru yang tetap hanya bergantung epsilon, karena kegagalan satu calon delta bukan bukti ketidaksamaan sifat, dan simpulkan jenis kekontinuan yang dimiliki fungsi itu pada selang tersebut</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama memeriksa f(x) = 2x pada seluruh garis real dengan epsilon = 0,1 sehingga delta = 0,05 berlaku untuk setiap pasangan titik karena |f(x) − f(y)| = 2|x − y| = 2 × 0,05 = 0,1; contoh kedua memeriksa g(x) = 1/x pada selang (0; 1) yang kontinu di setiap titiknya namun tidak seragam sebab untuk epsilon = 0,1 pasangan x = 0,01 dan y = 0,011 memberi |x − y| = 0,001 dengan selisih nilai 100 − 90,90909091 = 9,09090909. Latihan: tentukan nilai ekstrem f(x) = |x − 1| pada [0, 2] dan jelaskan mengapa titik x = 1 ikut diperiksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan ini dijelaskan lewat urutan penetapan delta terhadap titiknya dan lewat satu contoh berangka, tanpa membuktikan teorema yang menyatakan selang tertutup menjamin kekontinuan seragam. Selang tempat kekontinuan seragam diuji wajib disebut karena sifat ini dapat hilang ketika selangnya diperluas, dan buktinya dari sifat kelengkapan tidak dibahas di sini karena tuntas di: Buku 39 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Urutan penetapan epsilon lalu delta yang dibalik pada sifat ini berasal dari definisi yang dibangun pada Bab 2 buku ini, sedangkan pernyataan bahwa selang tertutup menjamin kekontinuan seragam dibuktikan di Buku 39 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 teorema nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut kekontinuan di setiap titik sebagai kekontinuan seragam tanpa memeriksa apakah satu delta berlaku untuk semuanya; mencari delta sesudah titiknya ditetapkan lalu mengklaim delta itu seragam; memperluas sebuah selang tanpa memeriksa ulang apakah delta seragamnya masih berlaku</p>

  </details>

  <details>
  <summary><h3>D. Kegagalan pada selang buka dan pada fungsi yang terputus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dua jalan kegagalan teorema nilai ekstrem yaitu selang yang tidak menutup dan fungsi yang terputus, sehingga pembaca dapat mengenali sumber kegagalannya dan tidak menyalahkan teoremanya</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan karena ujung selangnya tidak diikutkan</li>
    <li>Kegagalan karena sebuah loncat hingga di dalam selang</li>
    <li>Contoh angka masing-masing jalan</li>
    <li>Cara memperbaiki syaratnya agar teorema itu kembali berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selang buka adalah selang yang tidak mengikutkan ujungnya sehingga titik pencapaian dapat terletak di luar selang; fungsi terputus adalah fungsi yang memiliki sebuah titik tempat limit kiri dan limit kanannya tidak sama atau tidak sama dengan nilai fungsinya; loncat hingga adalah selisih antara kedua limit satu sisi yang berupa bilangan hingga. ketiadaan nilai terbesar ditulis tidak ada c di selang itu sehingga f(c) = M, keterputusan di c ditulis limit kiri di c tidak sama dengan limit kanan di c, dan perbaikan syaratnya ditulis dengan mengganti selang buka menjadi selang tutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebut syarat teorema yang diduga tidak terpenuhi, lalu tunjukkan kegagalannya dengan menghitung nilai fungsi pada titik-titik yang semakin mendekati ujung selang atau titik loncatannya, kemudian bandingkan nilai-nilai itu dengan calon nilai terbesar M untuk memperlihatkan bahwa f(x) ≠ M untuk setiap x di selang itu, selanjutnya perbaiki syaratnya dengan menutup selangnya atau dengan menghilangkan keterputusannya, dan uji ulang apakah sesudah perbaikan itu teoremanya kembali berlaku</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menelaah g(x) = x untuk x < 1 dan g(x) = 0,5 untuk x ≥ 1 pada selang [0; 2] yang tertutup namun terputus di x = 1 sehingga g(0,9) = 0,9 mendekati 1 tetapi g(1) = 0,5 dan nilai terbesar 1 tidak pernah dicapai; contoh kedua menelaah f(x) = x pada selang (0; 1) yang kontinu namun selangnya buka sehingga f(0,99) = 0,99 dan nilai terbesar 1 terletak di ujung yang tidak diikutkan. Latihan: tentukan nilai maksimum f(x) = 1/(x + 1) pada [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kegagalan ditunjukkan dengan menghitung nilai fungsi pada titik-titik yang semakin mendekati ujung selang atau titik loncatannya, tanpa membuktikan ketiadaan nilai terbesar secara formal. Kegagalan yang ditunjukkan di sini bersifat contoh dan tidak menggantikan sebuah penolakan formal, sedangkan fungsi sepotong sebagai sumber keterputusan yang paling sering muncul tidak dibahas di sini karena tuntas di: Buku 02 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Jenis keterputusan yang membuat nilai terbesar tidak tercapai di sini sudah digolongkan pada Bab 10 buku ini, sedangkan fungsi sepotong sebagai sumber keterputusan itu dijelaskan di Buku 02 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 teorema nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan teoremanya padahal syarat selang tertutup atau syarat kekontinuan yang tidak terpenuhi; menganggap fungsi yang terputus pada satu titik saja masih dapat dijamin mencapai nilai terbesarnya; menutup sebuah selang tanpa memeriksa apakah fungsinya masih terdefinisi di kedua ujungnya</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi satu per x pada selang buka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji teorema nilai ekstrem pada fungsi satu per x yang selangnya buka di sebelah kiri, sehingga pembaca melihat kegagalan keterbatasan dan kegagalan pencapaian terjadi bersamaan pada satu objek</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku 1/x pada selang (0</li>
    <li>1] yang tidak terbatas di atas, nilai terkecil yang tetap dicapai di ujung kanannya, arti kasus ini bagi kedua syarat teorema, dan perbandingannya dengan selang yang ditutup di kedua ujung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak terbatas di atas berarti untuk setiap bilangan M ada x di selang itu dengan f(x) > M; nilai terkecil yang dicapai berarti ada c di selang itu sehingga f(c) ≤ f(x) untuk setiap x di selang itu; ujung buka adalah ujung sebuah selang yang tidak diikutkan sebagai anggotanya. selangnya ditulis (0; 1] sehingga 0 tidak diikutkan namun 1 diikutkan, ketiadaan batas atas ditulis f(x) > M untuk setiap M yang diberikan, dan nilai terkecilnya ditulis f(1) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan sebuah bilangan M sebesar apa pun sebagai calon batas atas, lalu pilih x = 1/M bila M lebih besar dari 1 sehingga x tetap berada di dalam selang (0; 1], kemudian hitung f(x) = 1/x = M yang menunjukkan calon itu dapat dilampaui, selanjutnya periksa ujung kanan selangnya dengan menghitung f(1) = 1 dan bandingkan dengan nilai fungsi di titik lain, dan simpulkan bahwa nilai terkecilnya dicapai di x = 1 sementara nilai terbesarnya tidak ada</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung f(x) = 1/x pada selang (0; 1] di tiga titik yaitu f(1) = 1, f(0,1) = 10, dan f(0,01) = 100 sehingga calon batas atas M = 50 sudah terlampaui di x = 0,1; contoh kedua memeriksa apakah nilai terkecilnya dicapai pada selang yang sama dan memperoleh f(1) = 1 yang tidak melebihi f(x) untuk setiap x di selang itu, sehingga nilai terkecilnya ada walaupun nilai terbesarnya tidak. Latihan: jelaskan mengapa f(x) = 1/x tidak memenuhi syarat teorema nilai ekstrem pada [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dihitung pada tiga titik yang semakin dekat ke nol sehingga pembaca dapat menyebut bahwa tidak ada batas atas hingga, tanpa memakai perilaku tak hingga sebagai alat bukti. Selang yang ditinjau tidak memuat nol sehingga fungsinya terdefinisi di setiap titiknya, dan perilaku hasil bagi yang penyebutnya menuju nol sudah diuraikan pada Bab 12 buku ini sehingga tidak ada materi yang didelegasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Perilaku hasil bagi yang penyebutnya menuju nol sudah diuraikan pada Bab 12 buku ini, sedangkan pembacaan grafik sebuah fungsi yang meledak di ujung selang dikerjakan di Buku 06 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 teorema nilai ekstrem.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut fungsi ini terbatas karena nilainya kecil di dekat ujung kanan selangnya; menganggap nilai terkecil yang dicapai sekaligus menjamin adanya nilai terbesar; menutup selangnya di nol tanpa menyadari fungsinya tidak terdefinisi di titik itu</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sintesis: memilih alat dan menilai klaim limit</h2></summary>

<p><strong>Catatan:</strong> Seluruh alat buku ini disatukan dalam satu alur kerja, yaitu mengenali bentuk soal, memilih teknik, memutuskan ada atau tidaknya limit, lalu menulis kesimpulan beserta syarat keberlakuannya, dan pembaca dituntut menangani seorang diri sebuah klaim limit yang belum pernah dilihat, mulai dari dugaan numerik sampai bukti epsilon-delta atau penolakannya, tanpa perlu bertanya teknik mana yang seharusnya dipakai, dan bab ini tidak menambah konsep baru dan tidak mengulang pembuktian yang sudah ada.</p>

  <details>
  <summary><h3>A. Peta keputusan memilih alat dari bentuk yang tampak pada soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh alat buku ini menjadi satu peta keputusan, sehingga bentuk yang tampak pada sebuah soal langsung menunjuk teknik yang harus dipakai tanpa mencoba-coba lebih dulu</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat ciri bentuk yang paling menentukan yaitu nilai fungsi di titik tujuannya, perilaku penyebutnya, ada tidaknya osilasi, dan kepotongan definisinya</li>
    <li>Cabang keputusan bagi tiap ciri</li>
    <li>Teknik yang ditunjuk setiap cabang termasuk hukum aljabar limit dan limit komposisi untuk bentuk yang terpisah menjadi beberapa bagian serta bentuk berulang dan bersarang untuk aturan yang dibangun berkali-kali</li>
    <li>Urutan pemeriksaan yang menghemat hitungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan adalah urutan pertanyaan yang jawabannya menentukan teknik yang dipakai; bentuk tak tentu adalah bentuk yang hasilnya belum dapat dibaca dari substitusi langsung; sebuah cabang keputusan adalah jawaban atas satu pertanyaan di dalam peta itu. cabang pertama ditulis f(c) terdefinisi atau tidak, cabang kedua ditulis penyebutnya nol atau tidak, cabang ketiga ditulis nilainya berosilasi atau menetap, dan cabang keempat ditulis definisinya tunggal atau terpecah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan titik tujuannya c ke dalam fungsi lalu catat apakah hasilnya f(c) berupa sebuah bilangan hingga, kemudian bila penyebutnya nol sedangkan pembilangnya tidak nol simpulkan perilakunya tak hingga dan pakai alat Bab 12 buku ini, selanjutnya bila pembilang dan penyebutnya sama-sama nol faktorkan keduanya lalu batalkan faktor sekutunya dengan alat Bab 5 buku ini, dan bila nilainya berosilasi gunakan dua fungsi pengapit dengan alat Bab 6 buku ini, bila bentuknya terpisah menjadi jumlah, hasil kali, atau hasil bagi terapkan hukum aljabar limit dan untuk fungsi bersusun terapkan limit komposisi dengan alat Bab 11 buku ini, serta bila aturannya berulang atau bersarang uji kemonotonan dan keterbatasannya dengan alat Bab 15 buku ini sebelum menyimpulkan</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama membaca bentuk (x² − 9)/(x − 3) di titik 3 sebagai cabang pembilang dan penyebut sama-sama nol sehingga alatnya adalah faktorisasi yang memberi limit 6, berlaku untuk setiap x ≠ 3; contoh kedua membaca bentuk 1/(x − 3) di titik 3 sebagai cabang penyebut nol dengan pembilang tidak nol sehingga alatnya adalah perilaku tak hingga yang memberi 10 dari x = 3,1 dan −10 dari x = 2,9. Latihan: tentukan nilai a dan b agar lim x→1 f(x) ada bila f(x) = x² + a untuk x < 1 dan f(x) = bx + 2 untuk x ≥ 1, dengan f kontinu di 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta ini dipakai untuk memilih alat sampai pembaca dapat menyebut cabang yang benar pada sebuah soal yang belum pernah dilihat, tanpa mengulang penurunan tiap tekniknya. Peta ini mengandaikan soalnya berupa limit sebuah fungsi satu peubah di sebuah titik atau di tak hingga, dan seluruh alat yang menjadi cabangnya sudah tersedia pada Bab 1 sampai Bab 16 buku ini sehingga tidak ada materi yang didelegasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Seluruh cabang peta ini bersumber pada teknik pembuktian dan penyederhanaan yang dibangun pada Bab 4 buku ini, sedangkan pembacaan grafik osilasi yang menjadi salah satu cabangnya dikerjakan di Buku 02 Bab 17. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih teknik sebelum membaca bentuknya sehingga faktorisasi dipakai pada soal yang sebenarnya berosilasi; berhenti pada substitusi langsung walaupun hasilnya berbentuk nol dibagi nol; mengabaikan kepotongan definisi sehingga cabang yang dipilih tidak berlaku di salah satu sisi titik tujuannya</p>

  </details>

  <details>
  <summary><h3>B. Menulis klaim limit yang sah beserta syaratnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan bentuk penulisan sebuah klaim limit yang sah, yaitu klaim yang menyebut titik tujuannya, arah pendekatannya, nilainya, dan syarat keberlakuannya sehingga klaim itu dapat diuji oleh orang lain</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur wajib sebuah klaim limit</li>
    <li>Cara menyebut arah pendekatan pada titik yang fungsinya terpecah</li>
    <li>Cara menuliskan syarat keberlakuan berupa pengecualian di titik tujuan</li>
    <li>Dua contoh klaim yang lengkap beserta satu contoh klaim yang cacat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim limit adalah pernyataan yang menyebut sebuah nilai sebagai hasil pendekatan sebuah fungsi; syarat keberlakuan adalah keterangan tentang titik yang dikecualikan dan tentang arah pendekatan yang dipakai; klaim cacat adalah klaim yang unsurnya tidak lengkap atau yang nilainya tidak sesuai dengan arah pendekatannya. sebuah klaim lengkap ditulis lim f(x) = L untuk x menuju c dengan syarat x ≠ c, arah pendekatannya ditulis dari bawah atau dari atas, dan pengecualian di titik tujuan dinyatakan tanpa mengubah nilai fungsinya di titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama sebut titik tujuan dan arah pendekatannya secara eksplisit, lalu tulis nilai yang diklaim sebagai hasil pendekatannya dalam bentuk lim f(x) = L, kemudian tambahkan syarat keberlakuannya yaitu x ≠ c bila fungsinya tidak terdefinisi di c atau bila bentuknya sebuah hasil bagi yang penyebutnya lenyap, selanjutnya periksa klaim itu dengan menghitung dua nilai fungsi di dekat titik tujuannya dari arah yang disebut, dan nyatakan klaimnya sah hanya bila kedua hitungan itu mendukung nilai L yang ditulis</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menulis klaim lengkap lim (5x² − x)/(2x² + 7) = 2,5 untuk x menuju tak hingga dengan syarat penyebutnya tidak nol, yang didukung oleh nilai 2,36714976 di x = 10, 2,49412706 di x = 100, dan 2,49949125 di x = 1000; contoh kedua mengoreksi klaim cacat yang menulis limit 1/(x − 3) di titik 3 sebagai tak hingga tanpa menyebut arahnya, sebab dari atas nilainya 10 di x = 3,1 sedangkan dari bawah −10 di x = 2,9. Latihan: tentukan lim x→0 (√(1 + x) − 1)/x dan sebutkan dua cara penyelesaiannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Penulisan dilatih sampai pembaca dapat melengkapi sebuah klaim yang sebagian unsurnya hilang, tanpa menurunkan ulang buktinya dari definisi. Penulisan klaim ini mengandaikan pembaca sudah memilih teknik yang benar dari peta keputusan, dan alat untuk menolak sebuah klaim lewat ingkaran definisi sudah tersedia pada Bab 2 buku ini sehingga tidak ada materi yang didelegasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Penulisan tak hingga sebagai arah pertumbuhan dan bukan sebagai sebuah bilangan mengikuti kesepakatan yang ditetapkan pada Bab 12 buku ini, sedangkan penyajian klaim semacam itu pada sebuah grafik dikerjakan di Buku 02 Bab 17. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis klaim tanpa menyebut arah pendekatan pada sebuah fungsi yang terpecah definisinya; menyebut nilai limit tanpa syarat pengecualian di titik tujuan sehingga klaimnya tidak dapat diuji; menuliskan tak hingga sebagai sebuah bilangan padahal ia hanya menyatakan arah pertumbuhan nilai</p>

  </details>

  <details>
  <summary><h3>C. Satu fungsi ditelaah menyeluruh dari sekan sampai kekontinuan seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengerjakan satu penelaahan utuh atas sebuah fungsi tunggal, mulai dari nilai sekan antara dua titik sampai keputusan tentang kekontinuan seragamnya, sehingga seluruh alat buku ini terpakai pada satu objek</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan penelaahan yang dimulai dari nilai fungsi pada beberapa titik</li>
    <li>Dilanjutkan ke limit dan kekontinuan di sebuah titik</li>
    <li>Ke nilai ekstrem pada sebuah selang</li>
    <li>Diakhiri dengan keputusan tentang kekontinuan seragam pada selang yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekan antara dua titik adalah hasil bagi selisih nilai fungsi dengan selisih titiknya; penelaahan menyeluruh adalah pemeriksaan berurutan atas limit, kekontinuan, nilai ekstrem, dan kekontinuan seragam pada satu fungsi; tiap tahap memakai syarat keberlakuannya sendiri. nilai sekan antara a dan b ditulis (f(b) − f(a))/(b − a), kekontinuan di c ditulis lim f(x) = f(c) untuk x menuju c, dan kekontinuan seragam pada sebuah selang ditulis dengan satu delta untuk setiap pasangan titik di selang itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai fungsi pada beberapa titik di selang yang ditinjau lalu catat seluruh nilainya, kemudian hitung nilai sekan antara dua titik terpilih sebagai (f(b) − f(a))/(b − a), selanjutnya periksa limit dan kekontinuan di sebuah titik dalam dengan memastikan lim f(x) = f(c), lalu tentukan nilai terbesar dan nilai terkecil pada selang tertutup itu, dan uji kekontinuan seragamnya dengan mencari satu delta yang hanya bergantung pada epsilon</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menelaah f(x) = x² pada selang [0; 2] dengan nilai f(1) = 1 dan f(2) = 4 sehingga sekan antara kedua titik itu bernilai (4 − 1)/(2 − 1) = 3 dan kekontinuannya di x = 1 terpenuhi karena limitnya sama dengan 1; contoh kedua menuntaskan penelaahan fungsi yang sama dengan menyebut nilai terkecil 0 di x = 0, nilai terbesar 4 di x = 2, dan kekontinuan seragam yang dipenuhi delta = epsilon/4 sehingga untuk epsilon = 0,1 berlaku delta = 0,025. Latihan: tentukan lim x→2 (x³ − 8)/(x² − 4) dan jelaskan pilihan penyederhanaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Penelaahan dikerjakan sampai setiap tahapnya menghasilkan sebuah angka atau sebuah keputusan, tanpa menambah objek kedua di dalam subbab ini. Objek yang ditelaah adalah sebuah polinom sehingga kekontinuannya di setiap titik dapat diterima tanpa bukti, dan seluruh tahap penelaahan ini memakai alat yang sudah dibangun pada Bab 9 dan Bab 16 buku ini sehingga tidak ada materi yang didelegasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Tahap terakhir penelaahan ini memakai teorema nilai ekstrem dan kekontinuan seragam yang dibangun pada Bab 16 buku ini, sedangkan pembacaan grafik fungsi yang sama sebagai pelengkap telaah numeriknya dikerjakan di Buku 02 Bab 17. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menelaah sebuah fungsi tanpa menyebut selangnya sehingga keputusan tentang nilai ekstremnya tidak bermakna; memakai nilai sekan sebagai pengganti limit padahal keduanya menjawab pertanyaan yang berbeda; menyimpulkan kekontinuan seragam dari kekontinuan di tiap titik tanpa memeriksa apakah satu delta berlaku untuk seluruh selang</p>

  </details>

  <details>
  <summary><h3>D. Sembilan klaim keliru dan titik kegagalan masing-masing</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membongkar sembilan klaim keliru yang paling sering muncul tentang limit dan kekontinuan dengan menyebut titik kegagalan masing-masing, sehingga pembaca dapat mengenalinya pada pekerjaannya sendiri</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sembilan klaim keliru beserta penolaknya</li>
    <li>Titik kegagalan tiap klaim yang berupa sebuah syarat yang dilanggar</li>
    <li>Cara memeriksa sebuah klaim sebelum memakainya</li>
    <li>Hubungan tiap klaim dengan bab yang menjadi sumber syaratnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim keliru adalah sebuah pernyataan tentang limit yang melanggar salah satu syarat keberlakuannya; titik kegagalan adalah syarat yang dilanggar itu; contoh penyanggah adalah sebuah fungsi beserta sebuah titik yang membuat klaim tersebut salah. tiap klaim ditulis sebagai pasangan pernyataan dan penolaknya, syarat yang dilanggar disebut dengan nama bab tempat syarat itu dibangun, dan penolaknya ditunjukkan dengan sebuah nilai angka atau dengan sebuah fungsi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis klaimnya apa adanya lalu sebut syarat yang diduga dilanggarnya, kemudian cari satu contoh penyanggah berupa fungsi dan titik yang membuat klaim itu salah, selanjutnya hitung nilai fungsi tersebut pada dua titik di dekat titik yang dipilih untuk memperlihatkan bahwa nilai yang dihitung ≠ L yang diklaim, lalu nyatakan titik kegagalannya dengan merujuk bab yang menjadi sumber syaratnya, dan uji ulang apakah klaim yang sudah diperbaiki itu berlaku untuk contoh penyanggah tadi</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menolak klaim bahwa nol dibagi nol selalu bernilai nol dengan fungsi (x² − 4)/(x − 2) di titik 2 yang limitnya 4 dan bukan 0, berlaku untuk setiap x ≠ 2; contoh kedua menolak klaim bahwa sebuah fungsi yang terbatas di sekitar sebuah titik pasti memiliki limit di titik itu, dengan fungsi Dirichlet yang bernilai 1 pada setiap x rasional dan 0 pada setiap x irasional sehingga terbatas oleh 1 namun tidak memiliki limit di x = 0,5. Latihan: tentukan apakah f(x) = (x² − 4)/(x − 2) kontinu di x = 2 dan apa yang harus diubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap klaim ditolak dengan satu hitungan atau satu contoh penyanggah, tanpa menurunkan ulang bukti umum untuk tiap kasusnya. Kesembilan klaim ini disusun dari bahan Bab 1 sampai Bab 16 buku ini dan tidak menambah konsep baru, sehingga tidak ada materi yang didelegasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Syarat yang paling sering dilanggar oleh kesembilan klaim ini berasal dari definisi epsilon-delta yang dibangun pada Bab 2 buku ini, sedangkan penolakan sebuah klaim dengan membaca grafik osilasinya dikerjakan di Buku 02 Bab 17. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak sebuah klaim tanpa menyebut syarat yang dilanggarnya sehingga penolakannya tidak dapat dipakai ulang; memakai contoh penyanggah yang sebenarnya tidak memenuhi anggapan klaimnya; memperbaiki sebuah klaim dengan menambahkan syarat yang terlalu kuat sehingga klaimnya menjadi tidak berguna</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: fungsi Dirichlet berskala x sebagai ujian akhir buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menutup buku ini dengan sebuah fungsi yang gabungan dua sifatnya tampak bertentangan, yaitu fungsi Dirichlet yang tidak memiliki limit di mana pun namun sesudah dikalikan x menjadi memiliki limit nol, sehingga pembaca melihat kekuatan teorema apit</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi Dirichlet dan versi berskalanya</li>
    <li>Ketiadaan limit pada versi yang tidak berskala</li>
    <li>Keberadaan limit nol pada versi berskala beserta kedua fungsi pengapitnya</li>
    <li>Arti kasus ini sebagai ringkasan seluruh alat buku ini</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Dirichlet adalah fungsi yang bernilai 1 pada setiap bilangan rasional dan bernilai 0 pada setiap bilangan irasional; versi berskalanya adalah hasil kali fungsi itu dengan x; dua fungsi pengapit adalah fungsi yang nilainya selalu berada di bawah dan di atas fungsi yang sedang ditelaah. versi tidak berskala ditulis D(x) dengan D(x) = 1 untuk x rasional dan D(x) = 0 untuk x irasional, versi berskalanya ditulis x × D(x), dan apitannya ditulis −|x| ≤ x × D(x) ≤ |x| untuk setiap x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tunjukkan bahwa di setiap selang sekitar sebuah titik ada bilangan rasional dan ada bilangan irasional sehingga D(x) mengambil nilai 1 dan nilai 0 bergantian, lalu simpulkan D(x) tidak memiliki limit di titik mana pun, kemudian bentuk versi berskalanya dan apit dengan −|x| ≤ x × D(x) ≤ |x| yang kedua pengapitnya menuju 0, selanjutnya terapkan teorema apit untuk menyimpulkan limit x × D(x) sama dengan 0 di titik 0, dan uji ulang kesimpulan itu dengan menghitung nilainya pada satu titik rasional dan satu titik irasional</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Contoh pertama menghitung x × D(x) untuk x ≥ 0 di x = 0,5 yang rasional sehingga hasilnya 0,5 dan di x = 0,35355339 yang irasional sehingga hasilnya 0, dan keduanya menuju 0 ketika x menuju 0; contoh kedua menunjukkan ketiadaan limit pada versi tidak berskala di titik 0,5 karena di setiap selang sekitar titik itu D(x) mengambil nilai 1 dan nilai 0 sehingga tidak ada satu bilangan yang didekati. Latihan: nilai lim x→0 x² sin(1/x) dengan teorema apit, lalu jelaskan mengapa hasilnya bukan 0/0.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini dikerjakan sampai kedua pernyataannya terbukti dengan satu apitan dan satu pasangan nilai, tanpa membahas ukuran atau teori himpunan yang lebih dalam. Kepadatan bilangan rasional dan bilangan irasional diterima sebagai fakta yang sudah diketahui, dan seluruh alat yang dipakai pada kasus ini sudah tersedia pada Bab 6 dan Bab 12 buku ini sehingga tidak ada materi yang didelegasikan.</p>
  <h4>Keterkaitan</h4>
  <p>Teorema apit yang menyelamatkan limit versi berskala ini dibangun pada Bab 6 buku ini, sedangkan pembacaan grafik sebuah fungsi yang berosilasi rapat seperti ini dikerjakan di Buku 02 Bab 17. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.8 sintesis penilaian klaim limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan versi berskala tidak memiliki limit karena versi tidak berskalanya tidak memilikinya; mengabaikan bahwa kedua fungsi pengapit harus menuju nilai yang sama agar teorema apit berlaku; menyebut kepadatan bilangan rasional sebagai sesuatu yang harus dibuktikan lebih dulu di dalam buku ini</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Peta Alat Limit dan Latihan Terpadu Kekontinuan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh alat limit pada satu peta pemilihan, lalu menguji pemakaiannya lewat soal campuran yang menuntut penetapan nilai konstanta agar sebuah fungsi kontinu.</p>

  <details>
  <summary><h3>A. Peta pemilihan alat limit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat limit yang tepat berdasarkan bentuk soalnya, lalu menyebutkan alasan pemilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat alat: substitusi langsung, pemfaktoran, sekawan, dan teorema apit</li>
    <li>Ciri soal yang menuntut tiap alat</li>
    <li>Contoh pemilihan alat pada tiga bentuk berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta alat limit adalah daftar ciri bentuk soal yang dihubungkan dengan alat penyelesaiannya. Alat dipilih setelah bentuknya diperiksa, bukan dicoba satu per satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama coba substitusi langsung, lalu periksa apakah muncul bentuk tak tentu, kemudian pilih pemfaktoran bila ada faktor sekutu, sekawan bila ada akar, dan teorema apit bila fungsi berosilasi, misalnya (x² − 4)/(x − 2) menuntut pemfaktoran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lim x→2 (x² − 4)/(x − 2) menuntut pemfaktoran, lim x→0 (√(x + 1) − 1)/x menuntut sekawan, dan lim x→0 x² sin(1/x) menuntut teorema apit. Latihan: pilih alat untuk lim x→3 (x − 3)/(x² − 9).</p>
  <h4>Batas Cakupan</h4>
  <p>Peta ini hanya memuat alat yang dibangun pada Buku 03; aturan turunan sebagai alat hitung limit menjadi cakupan Buku 04 dan tidak dipakai di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5, Bab 6, dan Bab 11 serta menjadi ringkasan alat. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Bab 2 ringkasan teknik limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba semua alat secara acak tanpa memeriksa bentuk soalnya, sehingga waktu habis pada bentuk yang sebenarnya sederhana.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan konstanta agar fungsi kontinu: satu titik sambung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai konstanta pada fungsi sepotong agar kontinu di satu titik sambung, lalu memeriksa hasilnya dari kedua sisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kesamaan limit kiri dan limit kanan</li>
    <li>Penetapan konstanta dari satu persamaan</li>
    <li>Contoh f(x) = x + k untuk x < 2 dan f(x) = 3x − 1 untuk x ≥ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan di titik sambung menuntut limit kiri, limit kanan, dan nilai fungsi di titik itu sama. Satu konstanta yang belum diketahui ditetapkan dari satu persamaan kesamaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung limit kirinya, lalu hitung limit kanannya, kemudian samakan keduanya dan selesaikan persamaannya, misalnya limit kiri 2 + k dan limit kanan 5 memberi k = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + k untuk x < 2 dan f(x) = 3x − 1 untuk x ≥ 2 kontinu di x = 2 bila k = 3, karena limit kiri 5 dan limit kanan 5. Latihan: tentukan k agar f(x) = kx + 1 untuk x < 1 dan f(x) = x + 3 untuk x ≥ 1 kontinu di x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membahas titik sambung tunggal; fungsi dengan dua titik sambung memerlukan dua persamaan dan diserahkan pada latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 Subbab B dan Bab 11. Sumber: Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 menetapkan konstanta kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai fungsi di titik dengan limit kanan saja, sehingga konstanta ditetapkan dari satu sisi dan fungsi tetap tidak kontinu.</p>

  </details>

  <details>
  <summary><h3>C. Menetapkan dua konstanta pada dua titik sambung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan dua konstanta yang belum diketahui dari syarat kekontinuan di dua titik, lalu menyelesaikan sistem persamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua persamaan dari dua titik sambung</li>
    <li>Penyelesaian sistem linear dua peubah</li>
    <li>Contoh f(x) = x + a untuk x < 1, f(x) = b untuk 1 ≤ x < 3, dan f(x) = 2x + 1 untuk x ≥ 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua titik sambung memberi dua persamaan, sehingga dua konstanta dapat ditetapkan sekaligus. Penyelesaiannya adalah sistem linear yang dapat dikerjakan dengan substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun persamaan dari titik sambung pertama, lalu susun persamaan dari titik sambung kedua, kemudian selesaikan sistemnya dengan substitusi, misalnya titik x = 3 memberi b = 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x + a untuk x < 1, f(x) = b untuk 1 ≤ x < 3, dan f(x) = 2x + 1 untuk x ≥ 3 kontinu bila b = 7 dan a = 6. Latihan: tentukan a dan b agar f(x) = ax + 1 untuk x < 1, f(x) = b untuk 1 ≤ x < 2, dan f(x) = x + 4 untuk x ≥ 2 kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang tidak mempunyai penyelesaian; bentuk itu hanya ditandai sebagai kemungkinan dan tidak diuji pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan fungsi sepotong Buku 01 Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 kekontinuan fungsi sepotong.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengerjakan titik sambung pertama lebih dahulu lalu memakai hasilnya pada titik kedua tanpa memeriksa kembali titik pertama.</p>

  </details>

  <details>
  <summary><h3>D. Latihan terpadu: limit, kekontinuan, dan asimtot dalam satu soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu soal yang menuntut limit, klasifikasi ketakkontinuan, dan penentuan asimtot sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan bentuk fungsi rasional secara menyeluruh</li>
    <li>Penentuan asimtot tegak dari penyebut</li>
    <li>Contoh f(x) = (x² − 1)/(x² − 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu soal terpadu menuntut pembacaan fungsi secara menyeluruh: pembuat nol pembilang memberi titik potong, pembuat nol penyebut memberi kandidat asimtot, dan faktor sekutu memberi lubang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama faktorkan pembilang dan penyebut, lalu tandai faktor sekutu, kemudian tentukan asimtot dan titik potongnya, misalnya (x² − 1)/(x² − 4) berasimtot x = −2 dan x = 2 tanpa faktor sekutu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = (x² − 1)/(x² − 4) berasimtot tegak x = −2 dan x = 2, memotong sumbu x di ±1, dan berasimtot datar y = 1. Latihan: tentukan asimtot, titik potong, dan lubang f(x) = (x² − 4)/(x² − x − 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai aturan turunan untuk menentukan asimtot miring; bentuk itu diserahkan pada Buku 06 dan tidak muncul pada latihan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 5, Bab 9, dan Bab 12. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §1.6 latihan terpadu limit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap pembuat nol penyebut sebagai asimtot, padahal pembuat nol yang berfaktor sekutu hanya menghasilkan lubang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kekontinuan yang tidak dapat dipaksakan dengan satu nilai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan mengapa sebagian ketakkontinuan tidak dapat diperbaiki, lalu membedakannya dari ketakkontinuan yang dapat diperbaiki.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketakkontinuan yang dapat diperbaiki dengan satu nilai</li>
    <li>Ketakkontinuan loncat dan tak hingga yang tidak dapat diperbaiki</li>
    <li>Contoh (x² − 4)/(x − 2) dan |x|/x di x = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketakkontinuan dapat diperbaiki hanya bila limitnya ada. Bila limit kiri dan kanan berbeda atau tak berhingga, tidak ada satu nilai pun yang dapat menyambung grafiknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung limit kiri dan kanannya, lalu bandingkan, kemudian simpulkan dapat atau tidak dapat diperbaiki, misalnya |x|/x memberi −1 dari kiri dan 1 dari kanan sehingga tidak dapat diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (x² − 4)/(x − 2) dapat diperbaiki dengan menetapkan f(2) = 4, sedangkan |x|/x di x = 0 tidak dapat diperbaiki karena limitnya tidak ada. Latihan: tentukan apakah ketakkontinuan (x² − 9)/(x − 3) di x = 3 dapat diperbaiki.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyambungan dengan fungsi sepotong baru; yang dinilai hanya ada tidaknya satu nilai yang menyambung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan klasifikasi Bab 10. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.7 kasus batas kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan nilai fungsi sembarang untuk menutupi ketakkontinuan loncat, sehingga grafiknya tetap terputus.</p>

  </details>

</details>
