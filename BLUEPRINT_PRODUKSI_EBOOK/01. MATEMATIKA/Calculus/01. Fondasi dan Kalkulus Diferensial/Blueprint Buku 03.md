<h1>Limit dan Kekontinuan</h1>

<p><strong>Catatan:</strong> Batas: konsep limit dan kekontinuan tingkat kalkulus lewat grafik, tabel, dan teorema dasar, definisi dan bukti epsilon-delta tingkat kalkulus dibahas pada Bab 2 dan Bab 4, sedangkan bukti fondasional berbasis kelengkapan bilangan real menjadi milik Buku 39; turunan dan integral menjadi milik Buku 04 dan 09.</p>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Daftar bab Buku 03: Bab 1 Pengertian limit sebagai pendekatan terukur; Bab 2 Definisi epsilon-delta dan urutan kuantornya; Bab 3 Limit satu sisi dan syarat keterbatasan limit; Bab 4 Teknik pembuktian limit dan penolakannya; Bab 5 Bentuk tak tentu 0/0 dan pembatalan faktor sekutu; Bab 6 Teorema apit dan batas geometris; Bab 7 Limit trigonometri khusus dan syarat radian; Bab 8 Teorema nilai antara dan keberadaan akar; Bab 9 Kekontinuan satu titik dan klasifikasi diskontinuitas; Bab 10 Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak; Bab 11 Hukum aljabar limit dan limit komposisi; Bab 12 Perilaku tak hingga dua arah; Bab 13 Kekontinuan hasil operasi dan fungsi elementer; Bab 14 Kriteria keberadaan limit melalui kemonotonan; Bab 15 Bentuk berulang, bersarang, dan rekursif; Bab 16 Teorema nilai ekstrem dan kekontinuan seragam; Bab 17 Sintesis: memilih alat dan menilai klaim limit; Bab 18 Peta Alat Limit dan Latihan Terpadu Kekontinuan. Ke-18 bab itu seluruhnya menjadi cakupan buku ini, dan tiap bab menyatakan batasnya pada paragraf Catatan.</p>

<details>
<summary><h2>Bab 1: Pengertian limit sebagai pendekatan terukur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun gagasan limit melalui kemiringan sekan, tabel dua arah, dan pembacaan kurva sebelum notasi formal digunakan; definisi epsilon-delta dibahas pada Bab 2, sedangkan domain alami bentuk aljabar dibahas pada Buku 01 Bab 11.</p>

<details>
<summary><h3>A. Kemiringan sekan sebagai sumber angka gagasan limit</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas kecenderungan numerik, bukan pembuktian formal limit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun intuisi limit melalui kemiringan sekan kurva y = x² yang bergerak mendekati kemiringan garis singgung di titik (2; 4), tanpa menganggap titik-titik sekan berimpit.</p>
<h4>Poin bahasan</h4><p>Kemiringan sekan dari dua titik kurva; penyederhanaan hasil bagi selisih dengan syarat domain; kecenderungan angka ketika titik kedua mendekati titik pertama.</p>
<h4>Definisi &amp; notasi</h4><p>Garis sekan memotong kurva di dua titik berbeda. m(x) menyatakan kemiringan sekan dari (2; 4) ke (x; x²), sedangkan h = x − 2 menyatakan perubahan absis. Notasi x → 2 berarti x mendekati 2, bukan x = 2; karena itu, rumus sekan hanya berlaku saat x ≠ 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung m(x) = (x² − 4)/(x − 2) = ((x − 2)(x + 2))/(x − 2) = x + 2 untuk x ≠ 2. Pilih x yang makin dekat ke 2 dari kedua sisi, hitung m(x), lalu bandingkan hasilnya. Misalnya, untuk x = 1,9; 1,99; dan 1,999 diperoleh kemiringan 3,9; 3,99; dan 3,999, yang mendekati 4.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Sekan dari (2; 4) ke (1,9; 3,61) memiliki kemiringan (3,61 − 4)/(1,9 − 2) = (−0,39)/(−0,1) = 3,9. Verifikasi dengan bentuk sederhana memberi 1,9 + 2 = 3,9; jadi kedua perhitungan sesuai dan nilai kemiringan mendekati 4. Latihan: hitung kemiringan sekan y = x² dari (2; 4) ke titik kurva dengan absis 2,5 dan 2,1.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kecenderungan numerik, bukan pembuktian formal limit. Kurvanya y = x² dengan domain bilangan real; turunan dan penyusunan hasil bagi beda hingga untuk fungsi umum tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Subbab B membedakan nilai fungsi di titik dari nilai di sekitarnya, sedangkan hasil bagi beda hingga dikembangkan pada Buku 01 Bab 23. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 gagasan dan pendekatan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit fungsi lewat tabel dan grafik.</p>
</details>

<details>
<summary><h3>B. Nilai fungsi di titik dan nilai yang didekati di sekitar titik</h3></summary>
<p><strong>Catatan:</strong> Pembahasan memakai evaluasi langsung dan tabel sederhana, bukan penamaan formal jenis-jenis ketakselanjaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan nilai f(a), nilai yang didekati f(x) ketika x menuju a, serta kenyataan bahwa keduanya tidak harus sama atau sama-sama terdefinisi.</p>
<h4>Poin bahasan</h4><p>Evaluasi fungsi tepat di titik; perbandingan nilai dari sekitar titik melalui dua arah; limit dapat ada meskipun fungsi tidak terdefinisi di titik tersebut.</p>
<h4>Definisi &amp; notasi</h4><p>Nilai f(a) adalah keluaran fungsi untuk masukan tepat a. Nilai sekitar merujuk pada f(x) ketika x dekat dengan a tetapi x ≠ a. Notasi f(x) dengan x → a menunjukkan pendekatan, sedangkan g(x) = (x² − 4)/(x − 2) tidak memiliki g(2), sebab penyebutnya nol di sana.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk f(x) = 2x + 3, evaluasi langsung memberi f(1) = 5, sedangkan f(1,04) = 5,08. Untuk g(x) = (x² − 4)/(x − 2), faktorkan dan sederhanakan menjadi x + 2 dengan syarat x ≠ 2; kemudian g(1,99) = 3,99 dan g(2,01) = 4,01, sehingga nilai sekitar mendekati 4.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk g(x) = (x² − 4)/(x − 2), domainnya x ≠ 2 dan g(2) tidak terdefinisi. Namun, pada x = 1,9 diperoleh g(1,9) = (3,61 − 4)/(1,9 − 2) = (−0,39)/(−0,1) = 3,9; pada x = 2,1 diperoleh g(2,1) = (4,41 − 4)/(2,1 − 2) = 0,41/0,1 = 4,1. Kedua nilai mendekati 4 tanpa menetapkan nilai fungsi di x = 2. Latihan: bedakan nilai tepat di x = 2 dari nilai yang didekati untuk f(x) = (x² − 4)/(x − 2).</p>
<h4>Batas Cakupan</h4><p>Pembahasan memakai evaluasi langsung dan tabel sederhana, bukan penamaan formal jenis-jenis ketakselanjaran. Fungsi digunakan pada domain alaminya; cara menentukan domain dari penyebut dan akar dibahas pada Buku 01 Bab 11.</p>
<h4>Keterkaitan</h4><p>Subbab A memperkenalkan angka melalui kemiringan sekan, sementara notasi fungsi dan peubah bebas dibahas pada Buku 01 Bab 11. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 gagasan dan pendekatan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit fungsi lewat tabel dan grafik.</p>
</details>

<details>
<summary><h3>C. Dugaan limit dari tabel dua arah dan dari bacaan kurva</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan dari tabel dan grafik diperlakukan sebagai dugaan, bukan pembuktian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pembaca memperkirakan limit dari tabel nilai dua arah dan grafik, lalu menyatakan dugaan disertai angka yang mendukungnya.</p>
<h4>Poin bahasan</h4><p>Menyusun nilai dari kiri dan kanan; memilih masukan yang makin dekat ke titik; membandingkan tabel dengan bentuk kurva; mengenali bahwa titik uji yang jarang dapat menyamarkan perilaku fungsi.</p>
<h4>Definisi &amp; notasi</h4><p>Tabel dua arah mencantumkan f(x) untuk x yang mendekati a dari kiri dan kanan. Notasi x → a⁻ berarti x &lt; a, sedangkan x → a⁺ berarti x &gt; a. Dugaan limit L adalah nilai yang tampak dituju kedua arah; tanda perkiraan mengingatkan bahwa tabel sendiri belum membuktikan limit.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih beberapa x di kiri a dan beberapa di kanannya, dengan jarak yang makin kecil; hitung f(x), lalu bandingkan kedua lajur. Untuk sin x / x dengan x dalam radian dan x ≠ 0, nilai pada x = 0,1; 0,01; dan 0,001 berturut-turut sekitar 0,99833417; 0,99998333; dan 0,99999983, sehingga dugaan limitnya 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil f(x) = x/(x + 1), dengan domain x ≠ −1, dan periksa x di sekitar 1. Diperoleh f(0,9) = 0,9/1,9 ≈ 0,473684; f(0,99) = 0,99/1,99 ≈ 0,497487; f(1,01) = 1,01/2,01 ≈ 0,502488; serta f(1,1) = 1,1/2,1 ≈ 0,523810. Nilai dari kedua sisi mendekati 0,5, sesuai f(1) = 1/2. Latihan: buat tabel dua arah untuk fungsi tersebut dengan titik uji yang lebih dekat ke 1, lalu jelaskan apakah angka mendukung dugaan yang sama.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan dari tabel dan grafik diperlakukan sebagai dugaan, bukan pembuktian. Nilai trigonometri menggunakan radian; pengujian sistematis terhadap sketsa kurva dan perilaku grafik dibahas pada Buku 01 Bab 20.</p>
<h4>Keterkaitan</h4><p>Subbab B memberi kerangka untuk membedakan nilai di titik dan nilai sekitar, sementara pembacaan perilaku grafik dikembangkan pada Buku 01 Bab 20. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 gagasan dan pendekatan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit fungsi lewat tabel dan grafik.</p>
</details>

<details>
<summary><h3>D. Fungsi tanpa nilai di titik dan syarat domain hasil penyederhanaan</h3></summary>
<p><strong>Catatan:</strong> Pembatalan dilakukan dengan syarat domain yang eksplisit, tanpa mengembangkan klasifikasi formal titik lubang atau jenis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa fungsi dapat memiliki nilai yang didekati meskipun tidak terdefinisi di titik itu, sekaligus menegaskan pentingnya menjaga syarat domain saat menyederhanakan bentuk aljabar.</p>
<h4>Poin bahasan</h4><p>Faktorisasi pembilang dan penyebut; pembatalan faktor sekutu dengan syarat; pembandingan fungsi asal dengan bentuk sederhana yang berlaku pada domain berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Faktor sekutu adalah faktor yang muncul pada pembilang dan penyebut. Jika faktor tersebut bernilai nol pada suatu titik, fungsi pecahan asal tidak terdefinisi di titik itu, walaupun bentuk sederhana mungkin memiliki nilai. Untuk g(x) = (x² − x − 6)/(x − 3), domainnya x ≠ 3; bentuk sederhananya g*(x) = x + 2 berlaku pada domain tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan x² − x − 6 menjadi (x − 3)(x + 2). Untuk x ≠ 3, pembatalan faktor menghasilkan g(x) = x + 2; syarat ini tetap dicatat. Nilai g(2,9) = 4,9 dan g(3,1) = 5,1 menunjukkan pendekatan ke 5 ketika x mendekati 3.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk g(x) = (x² − x − 6)/(x − 3), domainnya x ≠ 3. Pada x = 2,9, g(2,9) = (8,41 − 2,9 − 6)/(−0,1) = (−0,49)/(−0,1) = 4,9; pada x = 3,1, g(3,1) = (9,61 − 3,1 − 6)/0,1 = 0,51/0,1 = 5,1. Bentuk sederhana x + 2 memverifikasi hasil yang sama dan menunjukkan nilai sekitar mendekati 5, tetapi g(3) tetap tidak terdefinisi. Latihan: buat tabel dari kiri dan kanan untuk f(x) = (√x − 2)/(x − 4) di sekitar x = 4, dengan x ≥ 0.</p>
<h4>Batas Cakupan</h4><p>Pembatalan dilakukan dengan syarat domain yang eksplisit, tanpa mengembangkan klasifikasi formal titik lubang atau jenis ketakselanjaran. Fungsi yang ditinjau berupa pecahan aljabar; fungsi rasional dibahas pada Buku 01 Bab 21.</p>
<h4>Keterkaitan</h4><p>Subbab C melatih pembacaan tabel nilai, sedangkan domain pecahan aljabar dibahas pada Buku 01 Bab 7. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 gagasan dan pendekatan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit fungsi lewat tabel dan grafik.</p>
</details>

<details>
<summary><h3>E. Kasus batas: dua fungsi berbeda rumus dengan limit yang sama</h3></summary>
<p><strong>Catatan:</strong> Perbandingan terbatas pada nilai dan tabel di sekitar x = 3; angka-angka tersebut mendukung dugaan, tetapi tidak menggantikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji pemahaman bahwa limit menggambarkan perilaku di sekitar titik, bukan kesamaan rumus atau kesamaan nilai fungsi tepat di titik tersebut.</p>
<h4>Poin bahasan</h4><p>Membandingkan dua fungsi di sekitar x = 3; memeriksa domain serta nilai keduanya di titik; menggunakan tabel dua arah untuk mengamati limit bersama.</p>
<h4>Definisi &amp; notasi</h4><p>Limit bersama adalah nilai yang didekati dua fungsi berbeda saat masukan mendekati titik yang sama. Kesamaan limit tidak mengharuskan kedua fungsi identik atau bernilai sama di titik. Bandingkan f(x) = x + 3, berdomain semua bilangan real, dengan g(x) = (x² − 9)/(x − 3), berdomain x ≠ 3.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung f(3) = 6, sedangkan g(3) tidak terdefinisi. Untuk x ≠ 3, faktorisasi memberi g(x) = x + 3; karena itu, g(2,9) = f(2,9) = 5,9 dan g(3,1) = f(3,1) = 6,1. Nilai dari kedua sisi mendukung dugaan bahwa keduanya mendekati 6.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x + 3, f(2,99) = 5,99 dan f(3,01) = 6,01, sementara f(3) = 6. Untuk g(x) = (x² − 9)/(x − 3), domainnya x ≠ 3; g(2,99) = (8,9401 − 9)/(−0,01) = 5,99 dan g(3,01) = (9,0601 − 9)/0,01 = 6,01. Hasil kedua fungsi cocok pada kedua masukan dan mendekati 6, tetapi g(3) tetap tidak ada. Latihan: bandingkan h(x) = x + 5 dan k(x) = (x² − 25)/(x − 5) pada x = 4,99 dan 5,01, lalu jelaskan mengapa limitnya di x = 5 sama meski k(5) tak ada.</p>
<h4>Batas Cakupan</h4><p>Perbandingan terbatas pada nilai dan tabel di sekitar x = 3; angka-angka tersebut mendukung dugaan, tetapi tidak menggantikan pembuktian formal. Fungsi sepotong dan notasinya dibahas pada Buku 01 Bab 18.</p>
<h4>Keterkaitan</h4><p>Subbab D menyiapkan contoh fungsi yang tidak bernilai di titik, sedangkan evaluasi fungsi sepotong dibahas pada Buku 01 Bab 18. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 gagasan dan pendekatan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit fungsi lewat tabel dan grafik.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Definisi epsilon-delta dan urutan kuantornya</h2></summary>
<p><strong>Catatan:</strong> Definisi limit dibaca dengan epsilon dipilih lebih dahulu dan delta sebagai jawabannya yang tidak bergantung pada x; bab ini menerjemahkan pertidaksamaan ke lingkungan dan pita nilai, mencari delta untuk fungsi linear dan kuadratik, serta menyusun bukti umum tanpa mengulang konstruksi bilangan real.</p>

<details>
<summary><h3>A. Urutan kuantor dan larangan delta bergantung pada x</h3></summary>
<p><strong>Catatan:</strong> Fokusnya ialah membaca urutan kuantor dan menerjemahkannya menjadi syarat jarak; aksioma kelengkapan dan konstruksi bilangan real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan definisi limit menjadi urutan pilihan yang jelas agar epsilon, delta, dan peubah x tidak tertukar perannya.</p>
<h4>Poin bahasan</h4><p>Urutan kuantor untuk setiap epsilon lalu terdapat delta; epsilon sebagai tantangan ketelitian; delta sebagai jawaban tetap; larangan membuat delta bergantung pada x.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap ε &gt; 0 terdapat δ &gt; 0 sehingga, untuk semua x, jika 0 &lt; |x − a| &lt; δ maka |f(x) − L| &lt; ε. Epsilon dipilih sebarang, sedangkan satu delta yang boleh bergantung pada epsilon harus bekerja serentak untuk semua x yang memenuhi syarat; titik a dikecualikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ε &gt; 0 sebarang, tetapkan δ berdasarkan ε dan konstanta fungsi, lalu buktikan implikasi untuk setiap x dengan 0 &lt; |x − a| &lt; δ. Pada f(x) = 2x + 3, a = 1 dan L = 5, identitas |f(x) − L| = 2|x − 1| menunjukkan bahwa δ = ε/2 cukup; δ tidak memuat x.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil ε = 0,1 dan δ = ε/2 = 0,05. Jika 0 &lt; |x − 1| &lt; 0,05, maka |f(x) − 5| = 2|x − 1| &lt; 0,1; misalnya x = 1,04 memberi f(x) = 5,08 dan |5,08 − 5| = 0,08 &lt; 0,1. Verifikasi: 0,04 &lt; 0,05 dan 0,08 &lt; 0,1. Latihan: Buktikan lim x→3 (2x + 1) = 7 dan tentukan delta saat ε = 0,02.</p>
<h4>Batas Cakupan</h4><p>Fokusnya ialah membaca urutan kuantor dan menerjemahkannya menjadi syarat jarak; aksioma kelengkapan dan konstruksi bilangan real tidak diturunkan. Fungsi bernilai real dan terdefinisi pada lingkungan a, kecuali mungkin di a sendiri.</p>
<h4>Keterkaitan</h4><p>Bab 1 menyiapkan intuisi pendekatan, sedangkan |x − a| menyatakan jarak pada garis bilangan. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 definisi presisi limit epsilon-delta; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 definisi presisi limit.</p>
</details>

<details>
<summary><h3>B. Lingkungan dan pita nilai sebagai terjemahan geometris nilai mutlak</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menerjemahkan pertidaksamaan limit menjadi selang dan pita, bukan membahas penyelesaian umum pertidaksamaan nilai mutlak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan pertidaksamaan nilai mutlak menjadi selang pada sumbu masukan dan pita pada sumbu nilai fungsi.</p>
<h4>Poin bahasan</h4><p>Lingkungan masukan berbentuk selang buka; pita nilai berpusat di L; kesetaraan antara nilai mutlak dan pertidaksamaan berujung eksplisit.</p>
<h4>Definisi &amp; notasi</h4><p>Lingkungan delta berlubang di sekitar a terdiri atas x yang memenuhi 0 &lt; |x − a| &lt; δ, yaitu a − δ &lt; x &lt; a + δ dengan x ≠ a. Pita epsilon di sekitar L terdiri atas nilai fungsi yang memenuhi L − ε &lt; f(x) &lt; L + ε. Kedua lingkungan mempunyai pusat berbeda: a pada sumbu masukan dan L pada sumbu nilai.</p>
<h4>Rumus &amp; prosedur</h4><p>Uraikan |x − a| &lt; δ menjadi −δ &lt; x − a &lt; δ, lalu tambahkan a sehingga a − δ &lt; x &lt; a + δ; terapkan syarat x ≠ a secara terpisah. Demikian pula, |f(x) − L| &lt; ε setara dengan L − ε &lt; f(x) &lt; L + ε. Untuk a = 1 dan δ = 0,05, lingkungan berlubangnya ialah (0,95; 1,05) tanpa x = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = 3x − 2, a = 2, L = 4, dan ε = 0,15, pita nilai ialah (3,85; 4,15). Jika δ = 0,05 dan 0 &lt; |x − 2| &lt; δ, maka 1,95 &lt; x &lt; 2,05 dan x ≠ 2; akibatnya 3,85 &lt; 3x − 2 &lt; 4,15. Verifikasi pada x = 2,04 menghasilkan f(x) = 4,12, yang berada dalam pita. Latihan: Tentukan delta yang menjamin |(3x − 2) − 4| &lt; 0,3 saat 0 &lt; |x − 2| &lt; δ.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menerjemahkan pertidaksamaan limit menjadi selang dan pita, bukan membahas penyelesaian umum pertidaksamaan nilai mutlak seperti |ax + b| &gt; c. Selang memakai titik koma agar tidak rancu dengan koma desimal.</p>
<h4>Keterkaitan</h4><p>Subbab A menetapkan urutan kuantor, sementara notasi interval dan jarak menjadi landasan pembacaan geometris. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 definisi presisi limit epsilon-delta; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 definisi presisi limit.</p>
</details>

<details>
<summary><h3>C. Delta sebagai fungsi epsilon pada dua keluarga fungsi</h3></summary>
<p><strong>Catatan:</strong> Contoh dibatasi pada fungsi linear dan kuadratik yang mempunyai taksiran aljabar sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan rumus delta untuk fungsi linear dan kuadratik, serta memahami kapan pembatasan awal diperlukan agar taksiran sah.</p>
<h4>Poin bahasan</h4><p>Delta fungsi linear berbanding lurus dengan epsilon; delta kuadratik memakai batas lingkungan; fungsi minimum menggabungkan beberapa syarat.</p>
<h4>Definisi &amp; notasi</h4><p>Delta eksplisit ialah bilangan positif yang dirumuskan dari ε dan konstanta, bukan dari x. Untuk f(x) = 2x + 3 di a = 1 dengan L = 5, pilihan δ = ε/2 langsung mengendalikan selisih nilai. Untuk g(x) = x² di a = 2 dengan L = 4, pembatasan δ ≤ 1 memberi 1 &lt; x &lt; 3 dan |x + 2| &lt; 5.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk fungsi linear, |2x + 3 − 5| = 2|x − 1|, sehingga δ = ε/2 cukup. Untuk kuadrat, faktorkan |x² − 4| = |x − 2||x + 2|; jika 0 &lt; |x − 2| &lt; 1, maka |x + 2| &lt; 5. Karena itu |x² − 4| &lt; 5|x − 2|, dan δ = min(1; ε/5) memenuhi kedua syarat sekaligus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk ε = 0,1 pada g(x) = x² di a = 2, pilih δ = min(1; 0,1/5) = 0,02. Jika 0 &lt; |x − 2| &lt; 0,02, maka |x + 2| &lt; 5 dan |x² − 4| &lt; 5(0,02) = 0,1. Pada x = 2,019, nilai g(x) = 4,076361 dan selisihnya 0,076361 &lt; 0,1. Verifikasi: |2,019 − 2| = 0,019 &lt; 0,02. Latihan: Susun bukti epsilon-delta untuk lim x→1 (5x − 3) = 2.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada fungsi linear dan kuadratik yang mempunyai taksiran aljabar sederhana. Pencarian delta untuk fungsi akar, trigonometri, atau fungsi lain yang memerlukan teknik berbeda tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab B menerjemahkan delta menjadi lingkungan masukan; pemfaktoran dan sifat nilai mutlak menyediakan taksiran yang diperlukan. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 definisi presisi limit epsilon-delta; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 definisi presisi limit.</p>
</details>

<details>
<summary><h3>D. Menyusun bukti yang berlaku untuk setiap epsilon</h3></summary>
<p><strong>Catatan:</strong> Bukti yang dibahas menggunakan manipulasi aljabar dan taksiran langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun bukti yang berlaku untuk setiap ε &gt; 0, bukan sekadar menguji beberapa nilai epsilon tertentu.</p>
<h4>Poin bahasan</h4><p>Kerja mundur dari kesimpulan menuju syarat; pemilihan delta sebagai rumus; penulisan bukti maju yang menguji implikasi secara umum.</p>
<h4>Definisi &amp; notasi</h4><p>Bukti limit harus menunjukkan bahwa untuk setiap ε &gt; 0 terdapat δ &gt; 0 sehingga semua x yang memenuhi 0 &lt; |x − a| &lt; δ juga memenuhi |f(x) − L| &lt; ε. Kerja mundur digunakan untuk menemukan pilihan δ; bukti akhir dimulai dengan ε sebarang dan menurunkan kesimpulan dari pilihan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk f(x) = 2x + 3, a = 1, dan L = 5, targetnya |2x + 3 − 5| &lt; ε, atau 2|x − 1| &lt; ε. Pilih δ = ε/2. Jika 0 &lt; |x − 1| &lt; δ, maka |f(x) − 5| = 2|x − 1| &lt; 2δ = ε. Langkah ini berlaku bagi setiap ε &gt; 0, bukan hanya epsilon tertentu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil ε &gt; 0 sebarang dan tetapkan δ = ε/4. Jika 0 &lt; |x − 3| &lt; δ, maka |(4x − 1) − 11| = 4|x − 3| &lt; 4δ = ε; jadi lim x→3 (4x − 1) = 11. Untuk ε = 0,2, δ = 0,05; x = 3,04 memberi nilai fungsi 11,16 dan selisih 0,16 &lt; 0,2, sesuai dengan bukti umum. Latihan: Tentukan delta untuk membuktikan lim x→2 x² = 4 dengan batas |x + 2| &lt; 5.</p>
<h4>Batas Cakupan</h4><p>Bukti yang dibahas menggunakan manipulasi aljabar dan taksiran langsung. Argumen yang memerlukan sifat kelengkapan, supremum, atau barisan Cauchy berada di luar cakupan subbab ini.</p>
<h4>Keterkaitan</h4><p>Subbab C menyediakan pilihan delta yang kemudian dipakai dalam bukti formal; pola ini menjadi dasar untuk membuktikan limit fungsi lain. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 definisi presisi limit epsilon-delta; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 definisi presisi limit.</p>
</details>

<details>
<summary><h3>E. Kasus batas: epsilon tunggal yang membuktikan terlalu sedikit</h3></summary>
<p><strong>Catatan:</strong> Kasus batas memakai fungsi kuadrat dan saksi numerik untuk membedakan pengujian dari bukti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa keberhasilan untuk satu epsilon tidak membuktikan limit, dan memperbaiki delta agar jaminannya berlaku untuk setiap epsilon.</p>
<h4>Poin bahasan</h4><p>Kandidat delta yang gagal pada epsilon ketat; penggunaan nilai x sebagai saksi; perbaikan melalui delta yang bergantung pada epsilon dan taksiran seragam.</p>
<h4>Definisi &amp; notasi</h4><p>Pilihan delta hanya sah jika menjamin kesimpulan untuk setiap x dalam lingkungannya. Menguji satu epsilon atau satu x tidak menggantikan bukti umum; sebaliknya, satu x yang melanggar syarat dapat membantah jaminan tertentu. Untuk g(x) = x² di a = 2, selisihnya ialah |x² − 4| = |x − 2||x + 2|.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji δ₀ = 0,05 dan ε = 0,1 dengan x = 2,049. Karena |x − 2| = 0,049 &lt; 0,05, tetapi |x² − 4| = |4,198401 − 4| = 0,198401 &gt; 0,1, δ₀ gagal. Untuk membuktikan limit, batasi δ ≤ 1 agar |x + 2| &lt; 5, lalu pilih δ = min(1; ε/5). Maka |x² − 4| &lt; 5|x − 2| &lt; 5δ ≤ ε.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk g(x) = x² di a = 3, L = 9, dan ε = 0,014, pilihan δ = min(1; ε/7) = 0,002. Jika 0 &lt; |x − 3| &lt; 0,002, maka 2 &lt; x &lt; 4 dan |x + 3| &lt; 7; akibatnya |x² − 9| &lt; 7(0,002) = 0,014. Pada x = 3,0015, x² = 9,00900225 dan selisihnya 0,00900225 &lt; 0,014; jaraknya 0,0015 &lt; 0,002. Verifikasi ini cocok dengan batas seragam. Latihan: Jelaskan mengapa δ = ε/2 tidak membuktikan lim x→0 1/x = 0.</p>
<h4>Batas Cakupan</h4><p>Kasus batas memakai fungsi kuadrat dan saksi numerik untuk membedakan pengujian dari bukti. Pembahasan tidak mengelompokkan seluruh jenis kegagalan pembuktian atau membahas fungsi dengan perilaku berbeda pada titik percabangan.</p>
<h4>Keterkaitan</h4><p>Subbab D menuntut bukti untuk setiap epsilon; contoh ini memperlihatkan mengapa pilihan delta harus memenuhi seluruh implikasi. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 definisi presisi limit epsilon-delta; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 definisi presisi limit.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Limit satu sisi dan syarat keterbatasan limit</h2></summary>
<p><strong>Catatan:</strong> Limit dua sisi ada jika limit kiri dan kanan tersedia serta sama, sedangkan di titik ujung domain hanya arah pendekatan yang tersedia yang diperiksa.</p>
<details>
<summary><h3>A. Lingkungan titik yang berlubang dan pembelahannya menjadi dua wilayah</h3></summary>
<p><strong>Catatan:</strong> Selang dituliskan dengan ujung numerik dan dapat digambarkan pada garis bilangan; penyelesaian pertidaksamaan yang membentuk selang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bahwa pendekatan ke a berlangsung pada lingkungan yang mengecualikan a dan terbagi menjadi wilayah kiri serta kanan.</p>
<h4>Poin bahasan</h4><p>Selang buka kiri dan kanan; gabungannya sebagai lingkungan berlubang; pemeriksaan domain fungsi pada tiap sisi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk δ &gt; 0, wilayah kiri adalah (a − δ; a), wilayah kanan (a; a + δ), dan lingkungan berlubang gabungannya, yaitu (a − δ; a + δ) tanpa a. Dalam bentuk pertidaksamaan, wilayah tersebut memenuhi a − δ &lt; x &lt; a atau a &lt; x &lt; a + δ.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan a dan δ, tuliskan kedua selang, lalu pastikan a tidak termasuk keduanya. Jika δ diperkecil, kedua wilayah menyempit dengan titik pusat yang sama, tetapi titik a tetap dikecualikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk a = 2 dan δ = 0,1, selang kiri (1,9; 2) dan kanan (2; 2,1), masing-masing lebarnya 0,1. Jika δ = 0,05, selangnya menjadi (1,95; 2) dan (2; 2,05), masing-masing lebarnya 0,05; kedua kali titik 2 tidak termasuk. Verifikasi: lebar gabungan berubah dari 0,2 menjadi 0,1, sesuai 2δ. Latihan: tentukan limit kiri dan kanan f(x) = x + 1 untuk x &lt; 2 dan f(x) = 3x − 3 untuk x ≥ 2 saat x menuju 2.</p>
<h4>Batas Cakupan</h4><p>Selang dituliskan dengan ujung numerik dan dapat digambarkan pada garis bilangan; penyelesaian pertidaksamaan yang membentuk selang tidak diulang. Pemisah titik koma menjaga koma desimal tetap terbaca. Pertidaksamaan nilai mutlak dibahas di Buku 01 Bab 2.</p>
<h4>Keterkaitan</h4><p>Bab 2 buku ini menerjemahkan δ menjadi selang pada sumbu masukan, sedangkan analisis tanda dibahas di Buku 01 Bab 3. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.3 limit satu sisi dan syarat keberadaan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit satu sisi.</p>
</details>
<details>
<summary><h3>B. Definisi limit kiri dan limit kanan beserta notasinya</h3></summary>
<p><strong>Catatan:</strong> Definisi kuantor diperkenalkan dan diterapkan pada fungsi lantai, tanpa membuktikan sifat aljabar limit satu sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan limit kiri dan kanan sebagai pendekatan pada satu wilayah, dengan notasi yang membedakan arah.</p>
<h4>Poin bahasan</h4><p>Notasi x → a⁻ dan x → a⁺; syarat pendekatan pada satu sisi; nilai limit satu sisi yang dapat berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Limit kiri f di a adalah L jika f(x) mendekati L ketika x mendekati a dengan x &lt; a; ditulis lim x → a⁻ f(x) = L. Limit kanan didefinisikan serupa untuk x &gt; a dan ditulis lim x → a⁺ f(x) = L. Dalam definisi ε-δ, untuk setiap ε &gt; 0 terdapat δ &gt; 0 sehingga 0 &lt; a − x &lt; δ pada sisi kiri, atau 0 &lt; x − a &lt; δ pada sisi kanan, mengakibatkan |f(x) − L| &lt; ε.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan pendekatan kiri dan kanan, gunakan nilai fungsi pada wilayah yang sesuai, lalu simpulkan nilai masing-masing limit. Untuk fungsi lantai ⌊x⌋ di a = 1, nilai di sekitar kiri adalah 0 dan di sekitar kanan 1; nilai tepat di titik tidak menentukan limit satu sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = ⌊x⌋ di a = 1, jika 0,99 &lt; x &lt; 1 maka ⌊x⌋ = 0, sehingga limit kiri 0; jika 1 &lt; x &lt; 2 maka ⌊x⌋ = 1, sehingga limit kanan 1. Verifikasi: ⌊0,99⌋ = 0 dan ⌊1,01⌋ = 1. Latihan: tentukan limit kiri dan kanan f(x) = |x − 3|/(x − 3) saat x menuju 3.</p>
<h4>Batas Cakupan</h4><p>Definisi kuantor diperkenalkan dan diterapkan pada fungsi lantai, tanpa membuktikan sifat aljabar limit satu sisi. Grafik fungsi lantai dibahas di Buku 01 Bab 18.</p>
<h4>Keterkaitan</h4><p>Bab 2 buku ini memperkenalkan definisi limit dua sisi; Buku 01 Bab 18 membahas fungsi bertingkat. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.3 limit satu sisi dan syarat keberadaan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit satu sisi.</p>
</details>
<details>
<summary><h3>C. Syarat kesamaan dua sisi bagi keberadaan limit</h3></summary>
<p><strong>Catatan:</strong> Syarat kesamaan diterapkan pada fungsi lantai dan 1/x; klasifikasi jenis keterputusan tidak dibahas di sini, tetapi pada Bab 9 buku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan syarat perlu dan cukup bagi keberadaan limit dua sisi serta menggunakannya untuk menguji klaim limit.</p>
<h4>Poin bahasan</h4><p>Kedua limit satu sisi harus ada; nilainya harus sama; kegagalan salah satu syarat menolak keberadaan limit dua sisi.</p>
<h4>Definisi &amp; notasi</h4><p>Limit dua sisi lim x → a f(x) ada jika dan hanya jika limit kiri L⁻ dan limit kanan L⁺ ada sebagai bilangan hingga dan L⁻ = L⁺. Jika nilainya berbeda atau salah satunya tidak ada sebagai bilangan hingga, limit dua sisi tidak ada.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung L⁻ dan L⁺ secara terpisah, bandingkan, lalu nyatakan kesimpulan. Untuk ⌊x⌋ di a = 1, L⁻ = 0 dan L⁺ = 1, sehingga tidak ada limit dua sisi. Untuk 1/x di a = 0, kedua sisi tidak mendekati bilangan hingga yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada f(x) = |x − 2|/(x − 2) di a = 2, untuk 1,99 &lt; x &lt; 2 diperoleh f(x) = −1, jadi L⁻ = −1; untuk 2 &lt; x &lt; 2,01 diperoleh f(x) = 1, jadi L⁺ = 1. Verifikasi: −1 ≠ 1, maka limit dua sisi tidak ada, meskipun kedua limit satu sisi ada. Latihan: tentukan limit kiri dan kanan ⌊x⌋ di x = 2, lalu putuskan apakah limit dua sisi ada.</p>
<h4>Batas Cakupan</h4><p>Syarat kesamaan diterapkan pada fungsi lantai dan 1/x; klasifikasi jenis keterputusan tidak dibahas di sini, tetapi pada Bab 9 buku ini.</p>
<h4>Keterkaitan</h4><p>Subbab B menyediakan notasi limit satu sisi, sedangkan analisis perilaku ujung kurva dibahas di Buku 01 Bab 20. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.3 limit satu sisi dan syarat keberadaan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit satu sisi.</p>
</details>
<details>
<summary><h3>D. Titik ujung domain yang hanya memiliki satu arah pendekatan</h3></summary>
<p><strong>Catatan:</strong> Contoh menggunakan akar kuadrat dan logaritma natural.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan limit di tepi domain dengan memeriksa hanya arah pendekatan yang tersedia.</p>
<h4>Poin bahasan</h4><p>Domain akar dan logaritma; arah limit yang sesuai; pembedaan limit berhingga dan perilaku tak berbatas.</p>
<h4>Definisi &amp; notasi</h4><p>Titik batas domain adalah tepi wilayah tempat fungsi terdefinisi. Jika domain hanya berada di satu sisi titik itu, limit yang relevan adalah limit satu sisi dari arah tersebut. Untuk √x dengan domain x ≥ 0 dan ln x dengan domain x &gt; 0, arah pendekatannya di 0 adalah x → 0⁺.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan domain terlebih dahulu, pilih arah yang tersedia, kemudian nilai perilaku f(x) saat x mendekati titik batas. Untuk √x, nilai menuju 0; untuk ln x, nilai menurun tanpa batas ketika x → 0⁺, sehingga tidak memiliki limit berhingga.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = √x, domainnya x ≥ 0. Saat x = 0,01, f(x) = 0,1; saat x = 0,0001, f(x) = 0,01. Karena nilai keluaran mendekati 0 ketika masukan mendekati 0 dari kanan, lim x → 0⁺ √x = 0. Verifikasi: √0,01 = 0,1 dan √0,0001 = 0,01. Latihan: tentukan limit satu sisi yang ada bagi f(x) = √(x − 3) di titik ujung domain x = 3⁺.</p>
<h4>Batas Cakupan</h4><p>Contoh menggunakan akar kuadrat dan logaritma natural. Penentuan domain alami dari penyebut, akar, dan logaritma dibahas di Buku 01 Bab 11.</p>
<h4>Keterkaitan</h4><p>Subbab A menetapkan wilayah pendekatan, sedangkan domain dan range ln x sebagai invers exp dibahas di Buku 01 Bab 17. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.3 limit satu sisi dan syarat keberadaan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit satu sisi.</p>
</details>
<details>
<summary><h3>E. Kasus batas: dua aturan yang bertemu di titik percabangan</h3></summary>
<p><strong>Catatan:</strong> Perhitungan menggunakan dua aturan linear dan membandingkan limit sisi dengan nilai di titik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung limit fungsi yang aturannya berubah di titik percabangan dengan memisahkan kedua sisi.</p>
<h4>Poin bahasan</h4><p>Fungsi dengan dua aturan; pemilihan aturan sesuai arah pendekatan; perbandingan limit sisi dengan nilai fungsi di titik.</p>
<h4>Definisi &amp; notasi</h4><p>Titik percabangan adalah titik tempat aturan fungsi berganti. Nilai f(a) ditentukan oleh aturan yang mencakup a, sedangkan limit kiri dan kanan dihitung dari aturan yang berlaku di masing-masing sisi. Contohnya, f(x) = x + 1 untuk x &lt; 2, f(2) = 4, dan f(x) = 2x untuk x &gt; 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan aturan kiri untuk menghitung L⁻, aturan kanan untuk L⁺, lalu bandingkan hasilnya dan, secara terpisah, nilai f(a). Pada contoh, L⁻ = 2 + 1 = 3 dan L⁺ = 2 · 2 = 4; karena keduanya berbeda, limit dua sisi tidak ada meskipun f(2) = 4.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x + 1 jika x &lt; 2 dan f(x) = 2x jika x &gt; 2, nilai kiri pada x = 1,9 adalah 2,9 dan pada x = 1,99 adalah 2,99, sehingga L⁻ = 3. Di kanan, f(2,01) = 4,02 dan f(2,1) = 4,2, sehingga L⁺ = 4. Verifikasi: aturan menghasilkan nilai yang mendekati 3 dari kiri dan 4 dari kanan, jadi limit dua sisi tidak ada. Latihan: tentukan lim x→0 f(x) jika f(x) = x untuk x &lt; 0 dan f(x) = x + 1 untuk x ≥ 0; jelaskan kesimpulanmu.</p>
<h4>Batas Cakupan</h4><p>Perhitungan menggunakan dua aturan linear dan membandingkan limit sisi dengan nilai di titik. Klasifikasi keterputusan dibahas pada Bab 9, sedangkan notasi fungsi bertingkat dibahas di Buku 01 Bab 18.</p>
<h4>Keterkaitan</h4><p>Subbab C memberikan syarat keberadaan limit dua sisi; pemisahan cabang kurva dibahas di Buku 01 Bab 12. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.3 limit satu sisi dan syarat keberadaan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit satu sisi.</p>
</details>
<details>
<summary><h3>F. Menyusun ulang bentuk sebelum menghitung nilai</h3></summary>
<p><strong>Catatan:</strong> Penyusunan ulang dibatasi pada bentuk aljabar dengan pembilang dan penyebut polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyederhanakan bentuk aljabar sebelum menghitung limit sambil mempertahankan perhatian pada domain asal.</p>
<h4>Poin bahasan</h4><p>Faktorisasi dan pencoretan faktor; penghindaran bentuk tak tentu; pembatasan kesetaraan pada domain yang sah.</p>
<h4>Definisi &amp; notasi</h4><p>Menyusun ulang berarti menulis ekspresi lain yang bernilai sama pada domain tempat kedua bentuk terdefinisi. Kesetaraan setelah penyederhanaan tidak otomatis memperluas domain bentuk awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa pembilang dan penyebut, faktorkan jika sesuai, sederhanakan hanya untuk x yang memenuhi domain awal, lalu hitung limit dengan bentuk ringkas. Misalnya, (x² − 1)/(x − 1) = (x − 1)(x + 1)/(x − 1) = x + 1 untuk x ≠ 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = (x² − 1)/(x − 1), faktorisasi memberi f(x) = x + 1 saat x ≠ 1. Karena itu, lim x→1 f(x) = 1 + 1 = 2. Verifikasi: pada x = 1,1, bentuk asal bernilai (1,21 − 1)/0,1 = 0,21/0,1 = 2,1, sama dengan bentuk ringkas 1,1 + 1 = 2,1; pada x = 1 bentuk asal tetap tidak terdefinisi. Latihan: tentukan lim x→8 (x² − 64)/(x − 8) dengan menyusun ulang bentuknya dan catat syarat x ≠ 8.</p>
<h4>Batas Cakupan</h4><p>Penyusunan ulang dibatasi pada bentuk aljabar dengan pembilang dan penyebut polinomial. Bentuk trigonometri dibahas pada Bab 5D dan Bab 7, sedangkan bentuk aljabar rasional dan akar dibahas pada Bab 5.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggunakan pemfaktoran aljabar dan menghubungkan penyederhanaan bentuk dengan perhitungan limit. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.3 limit satu sisi dan syarat keberadaan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 limit satu sisi.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Teknik pembuktian limit dan penolakannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun bukti epsilon-delta dengan penaksiran berjenjang dan menolak klaim limit melalui pendekatan yang memberi nilai berbeda, serta melatih pembatasan delta, pemilihan taksiran yang aman, dan pengujian masukan ekstrem; fungsi dua peubah dan perambatan galat pembulatan tidak dibahas.</p>

<details>
<summary><h3>A. Klaim yang didukung tabel dan kewajiban pembuktian dua arah</h3></summary>
<p><strong>Catatan:</strong> Bukti lengkap dibatasi pada fungsi linear dan kuadratik elementer; dasar kelengkapan bilangan real yang mendasari definisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menegaskan bahwa tabel dapat membantu membentuk atau memeriksa dugaan, tetapi klaim limit hanya terbukti jika memenuhi definisi untuk setiap epsilon positif.</p>
<h4>Poin bahasan</h4><p>Struktur bukti dari definisi; pemilihan delta untuk epsilon sebarang; perbedaan antara dukungan numerik dan pembuktian.</p>
<h4>Definisi &amp; notasi</h4><p>Klaim lim x → a f(x) = L berarti untuk setiap ε &gt; 0 terdapat δ &gt; 0 sehingga 0 &lt; |x − a| &lt; δ mengakibatkan |f(x) − L| &lt; ε. Bukti dimulai dengan epsilon sebarang dan menyatakan delta yang menjamin implikasi tersebut; beberapa nilai pada tabel tidak memenuhi kewajiban ini.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk f(x) = 2x + 3 saat x mendekati 1, |f(x) − 5| = 2|x − 1|, sehingga δ = ε/2. Untuk g(x) = x² saat x mendekati 2, batasi δ ≤ 1 agar 1 &lt; x &lt; 3 dan |x + 2| &lt; 5; lalu pilih δ = min(1; ε/5). Dalam kedua bukti, substitusikan batas jarak ke taksiran galat dan tunjukkan bahwa hasilnya kurang dari ε.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk ε = 0,1 pada f(x) = 5x − 4 di a = 2, ambil δ = 0,02. Jika 0 &lt; |x − 2| &lt; 0,02, maka |f(x) − 6| = 5|x − 2| &lt; 0,1; misalnya x = 2,015 memberi galat 0,075 &lt; 0,1. Untuk g(x) = x² + 1 di a = 3, δ = min(1; ε/7) pada ε = 0,14 memberi δ = 0,02; x = 3,01 menghasilkan |(x² + 1) − 10| = 0,0601 &lt; 0,14. Latihan: buktikan lim x→1 (4x + 3) = 7 dan nyatakan delta yang dipilih.</p>
<h4>Batas Cakupan</h4><p>Bukti lengkap dibatasi pada fungsi linear dan kuadratik elementer; dasar kelengkapan bilangan real yang mendasari definisi epsilon-delta tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4><p>Rumus delta untuk kedua fungsi menjadi bekal subbab berikutnya, sedangkan pertidaksamaan segitiga berperan sebagai alat penaksir jarak. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 teknik pembuktian dan penyangkalan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 pembuktian limit epsilon-delta.</p>
</details>

<details>
<summary><h3>B. Penaksiran berjenjang dengan pembatasan delta lebih dulu</h3></summary>
<p><strong>Catatan:</strong> Metode diperagakan pada polinomial kuadrat di selang terbatas; teori perambatan galat pembulatan dan pembulatan numerik tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun bukti tanpa penalaran melingkar dengan mengendalikan faktor yang bergantung pada x terlebih dahulu, lalu menyesuaikan delta terhadap epsilon.</p>
<h4>Poin bahasan</h4><p>Pembatasan awal pada delta; pengendalian faktor yang berubah terhadap x; pemilihan delta yang tidak merusak ketaksamaan akhir.</p>
<h4>Definisi &amp; notasi</h4><p>Penaksiran berjenjang menetapkan batas tetap bagi faktor yang berubah-ubah sebelum mengatur galatnya. Untuk limit x² menuju 4 saat x mendekati 2, pembatasan δ ≤ 1 memberi 1 &lt; x &lt; 3 dan |x + 2| &lt; 5; setelah itu δ = min(1; ε/5) memenuhi kedua kebutuhan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika 0 &lt; |x − 2| &lt; δ dan δ ≤ 1, maka 1 &lt; x &lt; 3, sehingga |x + 2| &lt; 5. Faktorkan |x² − 4| = |x + 2||x − 2|, lalu peroleh |x² − 4| &lt; 5|x − 2|. Pilih δ = min(1; ε/5), maka |x² − 4| &lt; 5δ ≤ ε; secara langsung, karena |x − 2| &lt; δ ≤ ε/5, galatnya benar-benar kurang dari ε. Untuk ε = 0,1, 4, dan 10, pilihan delta berturut-turut 0,02, 0,8, dan 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk h(x) = x² − 3 di a = 4, L = 13, batasi |x − 4| &lt; 1 sehingga |x + 4| &lt; 9; ambil ε = 0,18 dan δ = min(1; 0,18/9) = 0,02. Untuk x = 4,015, berlaku |x − 4| = 0,015 &lt; 0,02 dan |h(x) − 13| = 0,120225 &lt; 0,18, sesuai taksiran 9|x − 4| = 0,135. Jika ε = 12, δ = 1 tetap mengendalikan faktor. Latihan: buktikan dengan epsilon-delta bahwa lim x→0 x² = 0.</p>
<h4>Batas Cakupan</h4><p>Metode diperagakan pada polinomial kuadrat di selang terbatas; teori perambatan galat pembulatan dan pembulatan numerik tidak diturunkan.</p>
<h4>Keterkaitan</h4><p>Subbab A menetapkan kewajiban bukti, sedangkan subbab ini menunjukkan cara membuat taksiran yang memenuhi kewajiban itu melalui pembatasan wilayah. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 teknik pembuktian dan penyangkalan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 pembuktian limit epsilon-delta.</p>
</details>

<details>
<summary><h3>C. Penolakan limit melalui dua himpunan pendekatan bernilai berbeda</h3></summary>
<p><strong>Catatan:</strong> Contoh dibatasi pada fungsi sinus dari kebalikan x, dengan sudut dalam radian; penolakan limit dua peubah melalui kurva dan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menolak klaim limit dengan menunjukkan dua himpunan nilai x yang menuju titik sama, tetapi nilai fungsinya menuju hasil berbeda.</p>
<h4>Poin bahasan</h4><p>Pemilihan dua himpunan pendekatan; penghitungan nilai fungsi pada masing-masing himpunan; penarikan kesimpulan bahwa limit tidak ada.</p>
<h4>Definisi &amp; notasi</h4><p>Himpunan pendekatan adalah kumpulan nilai x yang menuju titik a. Jika limit ada, semua cara mendekati a harus menghasilkan nilai limit yang sama. Untuk sin(1/x) saat x mendekati 0, bandingkan x = 1/(2πk) dan x = 1/(π/2 + 2πk), dengan k bilangan bulat positif.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada x = 1/(2πk), berlaku 1/x = 2πk dan sin(1/x) = 0. Pada x = 1/(π/2 + 2πk), berlaku sin(1/x) = 1. Kedua keluarga x mendekati 0 saat k membesar, tetapi nilai fungsi tetap 0 pada keluarga pertama dan 1 pada keluarga kedua; karena 0 ≠ 1, limit tidak ada.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk k = 1, keluarga pertama memberi x = 1/(2π) ≈ 0,159155 dan sin(1/x) = sin(2π) = 0. Keluarga kedua memberi x = 1/(5π/2) ≈ 0,127324 dan sin(1/x) = sin(5π/2) = 1. Saat k membesar, kedua x tetap positif dan mendekati 0, sedangkan kedua nilai fungsi tetap berbeda, sehingga verifikasi ini menolak limit. Latihan: gunakan dua barisan nilai untuk menunjukkan bahwa lim x→0 sin(1/x) tidak ada.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada fungsi sinus dari kebalikan x, dengan sudut dalam radian; penolakan limit dua peubah melalui kurva dan pembuktian kriteria barisan tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Bab 3 menetapkan syarat kesamaan limit dari dua sisi, sedangkan ukuran radian menjelaskan periodisitas yang digunakan dalam contoh. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 teknik pembuktian dan penyangkalan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 pembuktian limit epsilon-delta.</p>
</details>

<details>
<summary><h3>D. Pengujian dugaan pada masukan yang ekstrem</h3></summary>
<p><strong>Catatan:</strong> Dua fungsi elementer diuji dengan angka, tetapi tabel tidak diperlakukan sebagai bukti formal; pembahasan formal perilaku tak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pengujian dugaan dengan masukan ekstrem agar kecenderungan fungsi, termasuk perilaku yang tidak mendekati bilangan berhingga, tidak terlewat.</p>
<h4>Poin bahasan</h4><p>Pemilihan masukan ekstrem dari arah yang relevan; pembacaan perubahan nilai fungsi; pembedaan kecenderungan tak hingga dari limit berhingga.</p>
<h4>Definisi &amp; notasi</h4><p>Masukan ekstrem dipilih untuk memperjelas perilaku fungsi di wilayah yang diuji. Nilai tan x dapat membesar saat x mendekati π/2 dari kiri, sedangkan eˣ mengecil saat x negatif membesar nilai mutlaknya. Angka desimal berfungsi sebagai pemeriksaan awal, bukan bukti formal limit.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tan x, uji berturut-turut x = 1,5; 1,57; 1,5707; dan 1,57079, yang menghasilkan sekitar 14,101; 1255,766; 10381,327; dan 158057,913. Untuk eˣ, uji x = −5; −10; dan −20, yang menghasilkan sekitar 6,738·10⁻³; 4,540·10⁻⁵; dan 2,061·10⁻⁹. Bandingkan arah perubahan nilai dan kaitkan hasil itu dengan titik atau arah pendekatan yang sedang diuji.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada tan x saat x mendekati π/2 dari kiri, x = 1,57 memberi tan x ≈ 1255,766 dan x = 1,5707 memberi tan x ≈ 10381,327; nilai meningkat tajam, bukan mendekati bilangan berhingga berdasarkan pengujian ini. Pada eˣ, x = −10 memberi sekitar 4,540·10⁻⁵ dan x = −20 memberi sekitar 2,061·10⁻⁹; nilai positifnya mengecil menuju 0. Latihan: buktikan lim x→2 (x² − 4)/(x − 2) = 4 dengan menyederhanakan bentuk terlebih dahulu.</p>
<h4>Batas Cakupan</h4><p>Dua fungsi elementer diuji dengan angka, tetapi tabel tidak diperlakukan sebagai bukti formal; pembahasan formal perilaku tak hingga dan penentuan asimtot tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab C menolak limit melalui pendekatan berbeda, sedangkan pengujian ekstrem membantu menemukan dugaan atau tanda perilaku yang perlu diperiksa secara formal. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 teknik pembuktian dan penyangkalan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 pembuktian limit epsilon-delta.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi modifikasi Dirichlet pemisah rasional dan irasional</h3></summary>
<p><strong>Catatan:</strong> Contoh membahas dua titik dan menerima kerapatan bilangan rasional serta irasional sebagai fakta; konstruksi fungsi yang lebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan fungsi yang memiliki limit di titik asal, tetapi tidak memiliki limit di titik mana pun selain asal.</p>
<h4>Poin bahasan</h4><p>Definisi fungsi berdasarkan kerasionalan masukan; pembuktian limit di asal; penolakan limit di titik selain asal dengan pendekatan rasional dan irasional.</p>
<h4>Definisi &amp; notasi</h4><p>Tetapkan fungsi modifikasi Dirichlet f(x) = x jika x ∈ ℚ dan f(x) = −x jika x ∉ ℚ (berbeda dari fungsi Dirichlet baku D(x) = 1/0 pada Bab 17D–17E). Bilangan rasional dan irasional sama-sama dapat mendekati setiap bilangan real. Karena itu, kedua aturan harus diuji terpisah pada titik yang sedang diperiksa.</p>
<h4>Rumus &amp; prosedur</h4><p>Di a = 0, untuk kedua jenis masukan berlaku |f(x)| = |x|. Jadi, untuk setiap ε &gt; 0, pilih δ = ε; jika 0 &lt; |x| &lt; δ, maka |f(x) − 0| = |x| &lt; ε, sehingga limitnya 0. Di a ≠ 0, ambil rasional x yang menuju a dan irasional x yang menuju a. Nilai fungsi masing-masing menuju a dan −a; karena a ≠ −a, limit tidak ada.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Di a = 0, masukan rasional x = 0,1 memberi f(x) = 0,1, sedangkan irasional x = √0,02 ≈ 0,141421 memberi f(x) ≈ −0,141421; kedua nilai mutlaknya masing-masing 0,1 dan 0,141421, sama dengan jarak masukan ke 0. Untuk ε = 0,15, keduanya kurang dari ε. Di a = 1, masukan rasional 1,01 memberi f = 1,01, sedangkan irasional 1 + √0,02 ≈ 1,141421 memberi f ≈ −1,141421; pendekatan lebih dekat dari kedua jenis tetap menuju 1 dan −1, jadi limit tidak ada. Latihan: jelaskan mengapa δ = 0 tidak sah dalam definisi limit.</p>
<h4>Batas Cakupan</h4><p>Contoh membahas dua titik dan menerima kerapatan bilangan rasional serta irasional sebagai fakta; konstruksi fungsi yang lebih patologis dan pembuktian kerapatan tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab C memberi prinsip penolakan melalui hasil berbeda, sedangkan kasus ini menerapkannya pada dua jenis masukan yang rapat di bilangan real. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.4 teknik pembuktian dan penyangkalan limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.5 pembuktian limit epsilon-delta.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Bentuk tak tentu 0/0 dan pembatalan faktor sekutu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas limit 0/0 melalui faktorisasi, rasionalisasi, identitas jumlah pangkat, dan limit trigonometri baku dengan tetap mencantumkan syarat domain; aturan turunan tidak digunakan.</p>

<details>
<summary><h3>A. Pembatalan faktor sekutu dan syarat yang wajib menyertainya</h3></summary>
<p><strong>Catatan:</strong> Contoh dibatasi pada pecahan polinomial yang dapat difaktorkan atas bilangan real; aturan hasil bagi limit dan pembahasan lubang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung limit 0/0 melalui pembatalan faktor sekutu tanpa menyamakan fungsi asal dengan bentuk sederhananya di titik yang dikecualikan.</p>
<h4>Poin bahasan</h4><p>Faktorisasi pembilang dan penyebut; pembatalan faktor bersama beserta syaratnya; pencatatan domain sebelum dan sesudah penyederhanaan.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk 0/0 terjadi saat pembilang dan penyebut sama-sama menuju nol, sehingga nilai limit belum dapat ditentukan dari substitusi langsung. Untuk f(x) = (x² − 4)/(x − 2), domainnya x ≠ 2; untuk g(x) = (x² − x − 6)/(x − 3), domainnya x ≠ 3.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan pembilang dan batalkan faktor yang sama hanya ketika faktor tersebut tidak nol. Maka f(x) = x + 2 untuk x ≠ 2 dan lim x→2 f(x) = 4; g(x) = x + 2 untuk x ≠ 3 dan lim x→3 g(x) = 5.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lim x→6 (x² − 36)/(x − 6) = lim x→6 [(x − 6)(x + 6)]/(x − 6) = lim x→6 (x + 6) = 12, dengan syarat pembatalan x ≠ 6; verifikasi, f(5,999) = 11,999 dan f(6,001) = 12,001, keduanya mendekati 12. Latihan: tentukan lim x→7 (x² − 49)/(x − 7) dan catat syarat pembatalannya.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada pecahan polinomial yang dapat difaktorkan atas bilangan real; aturan hasil bagi limit dan pembahasan lubang sebagai objek geometris tidak diturunkan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan faktorisasi dan syarat domain pada limit, sejalan dengan pengantar fungsi yang tidak terdefinisi di titik tertentu. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 bentuk tak tentu dan faktor sekutu; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 hukum limit dan penyederhanaan 0/0.</p>
</details>

<details>
<summary><h3>B. Rasionalisasi konjugat pada selisih akar kuadrat</h3></summary>
<p><strong>Catatan:</strong> Pembahasan terbatas pada akar kuadrat dengan radikan nonnegatif; rasionalisasi akar pangkat tiga ditangani pada subbab berikutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah selisih akar kuadrat menjadi bentuk aljabar yang dapat disederhanakan dengan mengalikan pembilang dan penyebut dengan konjugat.</p>
<h4>Poin bahasan</h4><p>Konjugat selisih akar; identitas selisih kuadrat; pembatalan faktor dengan syarat domain.</p>
<h4>Definisi &amp; notasi</h4><p>Konjugat a − b adalah a + b, dan hasil kalinya a² − b². Untuk bentuk (√x − 2)/(x − 4), domain asal mensyaratkan x ≥ 0 dan x ≠ 4; pengalian dengan (√x + 2)/(√x + 2) tidak mengubah nilainya pada domain tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan pembilang dan penyebut dengan konjugat, sederhanakan hasil kali pembilang memakai selisih kuadrat, lalu batalkan faktor bersama dengan mencatat titik yang dikecualikan. Diperoleh (√x − 2)/(x − 4) = 1/(√x + 2) untuk x ≥ 0 dan x ≠ 4, sehingga limit saat x→4 adalah 1/4.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lim x→4 (√x − 2)/(x − 4) = lim x→4 [(√x − 2)(√x + 2)]/[(x − 4)(√x + 2)] = lim x→4 1/(√x + 2) = 1/4 = 0,25; verifikasi, pada x = 3,99 nilai asal sekitar 0,250156 dan pada x = 4,01 sekitar 0,249844. Latihan: hitung lim x→0 (√(1 + x) − 1)/x dengan konjugat dan tuliskan domainnya.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada akar kuadrat dengan radikan nonnegatif; rasionalisasi akar pangkat tiga ditangani pada subbab berikutnya.</p>
<h4>Keterkaitan</h4><p>Rasionalisasi menghasilkan faktor yang kemudian dapat dibatalkan sesuai prinsip subbab A; teknik ini menggunakan identitas selisih kuadrat. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 bentuk tak tentu dan faktor sekutu; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 hukum limit dan penyederhanaan 0/0.</p>
</details>

<details>
<summary><h3>C. Faktor sekawan pangkat tiga dan identitas jumlah pangkat</h3></summary>
<p><strong>Catatan:</strong> Contoh mencakup akar pangkat tiga dan identitas selisih kubus; faktorisasi selisih atau jumlah pangkat yang lebih tinggi tidak dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung limit yang memuat selisih akar pangkat tiga menggunakan identitas selisih kubus dan faktor pengalinya.</p>
<h4>Poin bahasan</h4><p>Identitas selisih kubus; faktor pengali untuk selisih akar pangkat tiga; pembatalan dan evaluasi limit.</p>
<h4>Definisi &amp; notasi</h4><p>Identitas (a − b)(a² + ab + b²) = a³ − b³ menghilangkan akar pangkat tiga setelah a dan b dipilih sebagai akar dari bilangan yang bersesuaian. Akar pangkat tiga terdefinisi untuk setiap bilangan real.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk (∛x − 2)/(x − 8), kalikan pembilang dan penyebut dengan (∛x)² + 2∛x + 4. Pembilang menjadi x − 8; setelah faktor tersebut dibatalkan dengan syarat x ≠ 8, diperoleh 1/[(∛x)² + 2∛x + 4]. Substitusi x = 8 memberi limit 1/12.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lim x→8 (∛x − 2)/(x − 8) = lim x→8 1/[(∛x)² + 2∛x + 4] = 1/(4 + 4 + 4) = 1/12 ≈ 0,083333; verifikasi, pada x = 8,01 nilai bentuk sederhananya sekitar 0,083299 dan pada x = 7,99 sekitar 0,083368. Latihan: tentukan lim x→1 (√x − 1)/(x − 1) dengan mengalikan sekawan kuadrat.</p>
<h4>Batas Cakupan</h4><p>Contoh mencakup akar pangkat tiga dan identitas selisih kubus; faktorisasi selisih atau jumlah pangkat yang lebih tinggi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Subbab ini memperluas rasionalisasi akar kuadrat pada subbab B dengan identitas jumlah pangkat, sambil tetap menerapkan syarat pembatalan. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 bentuk tak tentu dan faktor sekutu; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 hukum limit dan penyederhanaan 0/0.</p>
</details>

<details>
<summary><h3>D. Bentuk 0/0 trigonometri tanpa aturan turunan</h3></summary>
<p><strong>Catatan:</strong> Argumen sudut harus dalam radian; limit baku digunakan, tetapi pembuktian geometrisnya tidak diturunkan di sini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung bentuk 0/0 trigonometri dengan limit baku dan identitas, tanpa menggunakan aturan turunan.</p>
<h4>Poin bahasan</h4><p>Limit baku sinus; penyesuaian koefisien pada argumen; identitas sudut rangkap untuk kosinus.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam radian, lim u→0 sin u/u = 1 dan lim u→0 (1 − cos u)/u² = 1/2. Identitas 1 − cos x = 2 sin²(x/2) mengubah limit kedua menjadi bentuk yang memakai limit sinus baku.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis sin 3x/x = 3(sin 3x)/(3x), sehingga limitnya 3. Selain itu, 2 sin²(x/2)/x² = 1/2 [sin(x/2)/(x/2)]², sehingga lim x→0 (1 − cos x)/x² = 1/2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lim x→0 sin 3x/x = 3 lim x→0 sin(3x)/(3x) = 3; verifikasi dalam radian, saat x = 0,01 nilai bentuk sekitar 2,999550 dan saat x = 0,001 sekitar 2,999996, mendekati 3. Latihan: hitung lim x→0 (1 − cos x)/x² dengan identitas sudut rangkap dan limit baku.</p>
<h4>Batas Cakupan</h4><p>Argumen sudut harus dalam radian; limit baku digunakan, tetapi pembuktian geometrisnya tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4><p>Manipulasi limit trigonometri menerapkan penyederhanaan aljabar yang dibahas sebelumnya dan menjadi dasar untuk limit trigonometri khusus. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 &amp; §3.3 bentuk tak tentu dan faktor sekutu; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 hukum limit dan penyederhanaan 0/0.</p>
</details>

<details>
<summary><h3>E. Kasus batas: pembatalan faktor yang menyingkirkan dua titik</h3></summary>
<p><strong>Catatan:</strong> Perbandingan domain berfokus pada dua titik yang terhapus oleh faktor sekutu; titik x = 3 tetap dikecualikan karena penyebut bentuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa pembatalan satu faktor dapat menghapus lebih dari satu titik dari domain fungsi asal, sehingga domain perlu diperiksa pada setiap titik.</p>
<h4>Poin bahasan</h4><p>Faktorisasi faktor sekutu; perbandingan domain fungsi asal dan hasil sederhana; evaluasi limit di titik terhapus.</p>
<h4>Definisi &amp; notasi</h4><p>Ambil p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)). Domain p mensyaratkan x ≠ −1, x ≠ 1, dan x ≠ 3. Setelah pembatalan, q(x) = (x + 2)/(x − 3) untuk x ≠ 3; q tidak sama dengan p pada titik yang dikeluarkan dari domain p.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan x² − 1 = (x − 1)(x + 1), lalu batalkan faktor x² − 1 hanya dengan syarat x ≠ −1 dan x ≠ 1. Untuk titik-titik tersebut, limit fungsi asal sama dengan nilai q: saat x→1, q(1) = 3/(−2) = −1,5; saat x→−1, q(−1) = 1/(−4) = −0,25.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: lim x→1 p(x) = lim x→1 (x + 2)/(x − 3) = −3/2 = −1,5; verifikasi, p(1,01) = 3,01/(−1,99) ≈ −1,512563 dan p(0,99) = 2,99/(−2,01) ≈ −1,487562, keduanya mendekati −1,5. Latihan: hitung lim x→1 ((x² − 1)(x − 2))/((x − 1)(x − 2)) dengan membatalkan dua faktor sekutu serta mencatat syarat x ≠ 1 dan x ≠ 2.</p>
<h4>Batas Cakupan</h4><p>Perbandingan domain berfokus pada dua titik yang terhapus oleh faktor sekutu; titik x = 3 tetap dikecualikan karena penyebut bentuk sederhana bernilai nol.</p>
<h4>Keterkaitan</h4><p>Kasus ini memperluas pencatatan syarat domain pada subbab A: pembatalan menyederhanakan rumus, tetapi tidak mengubah domain fungsi asal. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 bentuk tak tentu dan faktor sekutu; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 hukum limit dan penyederhanaan 0/0.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Teorema apit dan batas geometris</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai teorema apit untuk menyimpulkan limit dari dua penjepit yang menuju nilai sama, menelusuri sumber geometris ketaksamaan trigonometri, dan membatasi pembahasan tanpa menurunkan teorema dari kelengkapan bilangan real; pembuktian teorema dibahas di Buku 39 Bab 1 dan limit trigonometri terkait didefinisikan pada Bab 7 buku ini.</p>

<details>
<summary><h3>A. Bunyi teorema apit dan kelonggaran syaratnya pada selang berlubang</h3></summary>
<p><strong>Catatan:</strong> Teorema dinyatakan dan diterapkan pada satu fungsi berosilasi; pembuktiannya dari sifat kelengkapan bilangan real tidak dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatakan syarat teorema apit dan menunjukkan bahwa ketaksamaan penjepit cukup berlaku di sekitar titik, kecuali mungkin tepat di titik tersebut.</p>
<h4>Poin bahasan</h4><p>Bunyi teorema untuk tiga fungsi; ketaksamaan pada selang berlubang; kesimpulan limit fungsi tengah dari limit kedua penjepit.</p>
<h4>Definisi &amp; notasi</h4><p>Jika g(x) ≤ f(x) ≤ h(x) untuk 0 &lt; |x − a| &lt; δ, dengan δ &gt; 0, serta lim x→a g(x) = lim x→a h(x) = L, maka lim x→a f(x) = L. Ketaksamaan tidak harus berlaku di x = a. Untuk f(x) = x² sin(1/x), penjepitnya ialah g(x) = −x² dan h(x) = x², untuk x ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan −1 ≤ sin(1/x) ≤ 1, lalu kalikan dengan x² ≥ 0 untuk memperoleh −x² ≤ x² sin(1/x) ≤ x². Kedua penjepit menuju 0 saat x→0, sehingga teorema apit memberi limit fungsi tengah 0. Periksa bahwa pengalian dengan faktor tak negatif mempertahankan arah ketaksamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x = 0,1, f(x) = 0,01 sin(10) ≈ −0,00544021; penjepitnya −0,01 ≤ f(x) ≤ 0,01, yang terverifikasi karena −0,01 ≤ −0,00544021 ≤ 0,01. Pada x = 0,01, f(x) = 0,0001 sin(100) ≈ −0,00005064, juga berada di antara −0,0001 dan 0,0001. Kedua batas menuju 0, jadi limitnya 0. Latihan: tentukan lim x→0 x² sin(1/x) dengan teorema apit.</p>
<h4>Batas Cakupan</h4><p>Teorema dinyatakan dan diterapkan pada satu fungsi berosilasi; pembuktiannya dari sifat kelengkapan bilangan real tidak dibahas. Syarat ketaksamaan hanya berlaku di suatu selang berlubang sekitar titik.</p>
<h4>Keterkaitan</h4><p>Bab 4 buku ini menyediakan kerangka argumentasi limit, sedangkan pertidaksamaan segitiga sebagai alat penaksir jarak dibahas di Buku 01 Bab 2. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 teorema apit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 teorema apit dan batas fungsi.</p>
</details>

<details>
<summary><h3>B. Memilih dua fungsi penjepit yang limitnya sudah diketahui</h3></summary>
<p><strong>Catatan:</strong> Pembahasan membandingkan penjepit polinomial dan trigonometri pada fungsi yang dibatasi; perilaku fungsi rasional di tak hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pemilihan penjepit yang benar dan memastikan kedua fungsi batas memiliki limit sama sebelum teorema apit diterapkan.</p>
<h4>Poin bahasan</h4><p>Keterbatasan fungsi trigonometri sebagai sumber penjepit; penjepit polinomial; pemeriksaan ketaksamaan dan kesamaan limit kedua batas.</p>
<h4>Definisi &amp; notasi</h4><p>Penjepit sah memenuhi g(x) ≤ f(x) ≤ h(x) di sekitar titik dan lim g = lim h. Karena |sin(1/x)| ≤ 1 untuk x ≠ 0, diperoleh −x² ≤ x² sin(1/x) ≤ x². Contoh lain ialah cos x ≤ sin x/x ≤ 1 untuk 0 &lt; |x| &lt; π/2.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dari batas faktor terbatas, kalikan dengan faktor tak negatif agar arah ketaksamaan tetap, lalu tentukan limit kedua ujungnya. Untuk ±x², kedua limit di x = 0 ialah 0. Untuk penjepit trigonometri, cos x dan 1 masing-masing menuju 1; karena itu sin x/x juga menuju 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x⁴ cos(1/x) pada x = 0,1, nilai fungsi ialah 0,0001 cos(10) ≈ −0,00008391. Penjepitnya −x⁴ dan x⁴ bernilai −0,0001 dan 0,0001, sehingga −0,0001 ≤ −0,00008391 ≤ 0,0001. Kedua penjepit menuju 0, jadi limit f di 0 adalah 0. Sebagai pemeriksaan pasangan lain pada x = 0,01, cos x ≈ 0,99995000 ≤ sin x/x ≈ 0,99998333 ≤ 1. Latihan: tentukan lim x→0 x cos(1/x) dan nyatakan penjepitnya.</p>
<h4>Batas Cakupan</h4><p>Pembahasan membandingkan penjepit polinomial dan trigonometri pada fungsi yang dibatasi; perilaku fungsi rasional di tak hingga tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Subbab A menyatakan syarat teorema apit; suku, koefisien, dan derajat polinomial sebagai sumber penjepit dibahas di Buku 01 Bab 5. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 teorema apit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 teorema apit dan batas fungsi.</p>
</details>

<details>
<summary><h3>C. Rantai luas pada lingkaran satuan sebagai sumber ketaksamaan</h3></summary>
<p><strong>Catatan:</strong> Penurunan memakai sudut radian dan 0 &lt; x &lt; π/2; perlu penyesuaian atau simetri untuk sudut negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan ketaksamaan trigonometri dari perbandingan luas pada lingkaran satuan dan menghubungkannya dengan penjepit bagi limit trigonometri.</p>
<h4>Poin bahasan</h4><p>Luas segitiga dalam, juring, dan segitiga luar; hubungan sudut radian dengan luas juring; bentuk ketaksamaan sinus, sudut, dan tangen.</p>
<h4>Definisi &amp; notasi</h4><p>Pada lingkaran satuan, luas juring bersudut x radian adalah x/2. Untuk 0 &lt; x &lt; π/2, perbandingan luas memberi (sin x)/2 ≤ x/2 ≤ (tan x)/2, sehingga sin x ≤ x ≤ tan x. Bentuk lanjutannya ialah cos x ≤ sin x/x ≤ 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan perbandingan luas dengan 2 untuk memperoleh sin x ≤ x ≤ tan x. Bagi dengan sin x &gt; 0, lalu susun ulang: 1 ≤ x/sin x ≤ 1/cos x, yang setara dengan cos x ≤ sin x/x ≤ 1. Karena kedua batas menuju 1 saat x→0, teorema apit memberi lim x→0 sin x/x = 1; simetri memperluas kesimpulan ke sisi negatif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada x = 0,1 radian, sin x ≈ 0,09983342, x = 0,1, dan tan x ≈ 0,10033467, sehingga 0,09983342 ≤ 0,1 ≤ 0,10033467. Bentuk penjepitnya memberi cos(0,1) ≈ 0,99500417 ≤ sin(0,1)/0,1 ≈ 0,99833417 ≤ 1. Kedua ketaksamaan terverifikasi. Latihan: verifikasi ketaksamaan sin x &lt; x &lt; tan x pada x = π/6 radian dan jelaskan peran rantai luas lingkaran satuan.</p>
<h4>Batas Cakupan</h4><p>Penurunan memakai sudut radian dan 0 &lt; x &lt; π/2; perlu penyesuaian atau simetri untuk sudut negatif. Identitas trigonometri yang lebih luas tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab A menyediakan teorema yang menggunakan penjepit ini, sedangkan panjang busur s = rθ dan luas juring dibahas di Buku 01 Bab 15. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 teorema apit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 teorema apit dan batas fungsi.</p>
</details>

<details>
<summary><h3>D. Penolakan usulan penjepit dengan mencari tempat ketaksamaan berbalik</h3></summary>
<p><strong>Catatan:</strong> Pengujian memakai dua masukan simetris dan sifat ganjil sinus; penggolongan lengkap fungsi genap dan ganjil tidak diulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pemeriksaan arah ketaksamaan pada seluruh selang yang diperlukan agar penjepit yang gagal tidak dipakai untuk menarik kesimpulan limit.</p>
<h4>Poin bahasan</h4><p>Pengujian pada masukan positif dan negatif; sifat ganjil sinus; penyusunan alasan penolakan penjepit.</p>
<h4>Definisi &amp; notasi</h4><p>Penjepit cacat ialah usulan ketaksamaan yang tidak berlaku pada selang sekitar titik. Usulan sin x &lt; x berlaku untuk x &gt; 0, tetapi tidak untuk x &lt; 0. Sifat ganjil sinus adalah sin(−x) = −sin x.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji sin x &lt; x pada x = 0,1: sin(0,1) ≈ 0,09983342 &lt; 0,1. Uji pula pada x = −0,1: sin(−0,1) ≈ −0,09983342, sedangkan x = −0,1; maka −0,09983342 &gt; −0,1. Ketaksamaan berbalik pada sisi negatif, sehingga usulan hanya dapat dipakai pada x &gt; 0, bukan pada selang dua sisi sekitar nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x = −0,1, nilai sin x ≈ −0,09983342 dan ruas kanan x = −0,1. Karena −0,09983342 &gt; −0,1, pernyataan sin x &lt; x salah pada sisi negatif; jadi ia bukan penjepit yang sah untuk limit dua sisi. Sebaliknya, untuk x = 0,1, 0,09983342 &lt; 0,1, sehingga usulan benar pada sisi positif. Latihan: tentukan lim x→0 x sin(1/x²) dan jelaskan penjepit yang digunakan.</p>
<h4>Batas Cakupan</h4><p>Pengujian memakai dua masukan simetris dan sifat ganjil sinus; penggolongan lengkap fungsi genap dan ganjil tidak diulang.</p>
<h4>Keterkaitan</h4><p>Subbab C menurunkan rantai ketaksamaan yang benar; sifat fungsi ganjil yang menjelaskan pembalikan dibahas di Buku 01 Bab 14. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 teorema apit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 teorema apit dan batas fungsi.</p>
</details>

<details>
<summary><h3>E. Kasus batas: osilasi teredam pada x sin(1/x)</h3></summary>
<p><strong>Catatan:</strong> Pembahasan menunjukkan peredaman oleh faktor x; osilasi tanpa faktor peredam dan pembuktian ketiadaan limitnya tidak dikembangkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan teorema apit pada fungsi yang terus berosilasi tetapi amplitudonya mengecil, lalu menyimpulkan limitnya.</p>
<h4>Poin bahasan</h4><p>Penjepit untuk x sin(1/x); verifikasi numerik pada masukan yang mengecil; peran faktor yang menuju nol dalam meredam osilasi.</p>
<h4>Definisi &amp; notasi</h4><p>Osilasi teredam terjadi ketika faktor terbatas dikalikan faktor yang menuju nol. Untuk f(x) = x sin(1/x), x ≠ 0, berlaku −|x| ≤ x sin(1/x) ≤ |x| karena |sin(1/x)| ≤ 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan −1 ≤ sin(1/x) ≤ 1 dan kalikan dengan |x| ≥ 0. Kedua batas −|x| dan |x| menuju 0 saat x→0; teorema apit lalu memberi lim x→0 x sin(1/x) = 0. Nilai fungsi boleh berganti tanda, tetapi tetap berada dalam jarak paling besar |x| dari nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada x = 0,01, f(x) = 0,01 sin(100) ≈ −0,00506366, sedangkan batasnya −0,01 dan 0,01. Verifikasi: −0,01 ≤ −0,00506366 ≤ 0,01. Pada x = 0,001, f(x) = 0,001 sin(1000) ≈ 0,00082688, dan −0,001 ≤ 0,00082688 ≤ 0,001. Karena kedua batas makin dekat ke 0, limitnya 0. Latihan: jelaskan mengapa teorema apit tidak langsung menyimpulkan limit f(x) = 1/x di sekitar x = 0.</p>
<h4>Batas Cakupan</h4><p>Pembahasan menunjukkan peredaman oleh faktor x; osilasi tanpa faktor peredam dan pembuktian ketiadaan limitnya tidak dikembangkan.</p>
<h4>Keterkaitan</h4><p>Subbab A menyatakan teorema yang digunakan, sedangkan lingkaran satuan sebagai sumber keterbatasan sinus dibahas di Buku 01 Bab 15. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 teorema apit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 teorema apit dan batas fungsi.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Limit trigonometri khusus dan syarat radian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan limit sinus, kosinus, dan tangen di titik nol, menunjukkan penyesuaian argumen serta koefisien, dan menegaskan bahwa sudut harus diukur dalam radian; identitas trigonometri tidak diturunkan di sini karena dibahas di Buku 01 Bab 15–16, sedangkan penjepit geometrisnya tersedia di Bab 6 buku ini.</p>

<details>
<summary><h3>A. Limit sinus x per x dari rantai luas dan teorema apit</h3></summary>
<p><strong>Catatan:</strong> Penurunan berhenti pada nilai limit; pembuktian penjepit dari perbandingan luas tidak diulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan limit sin x/x di titik nol menggunakan rantai luas dan teorema apit, lalu memperluas hasilnya ke dua sisi dengan kegenapan fungsi.</p>
<h4>Poin bahasan</h4><p>Penjepit cos x &lt; sin x/x &lt; 1; limit kedua ujung dan penerapan teorema apit; perluasan hasil ke x negatif.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk baku ialah lim x→0 sin x/x = 1, sah untuk argumen dalam radian. Untuk 0 &lt; |x| &lt; π/2 berlaku cos x &lt; sin x/x &lt; 1, dan sin(−x)/(−x) = sin x/x.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk 0 &lt; x &lt; π/2, gunakan cos x &lt; sin x/x &lt; 1. Karena kedua ujung menuju 1 saat x→0, teorema apit memberi limit kanan 1; kegenapan memberi limit kiri yang sama. Pada x = 0,05, 0,99875026 &lt; 0,99958339 &lt; 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada x = 0,05, sin x/x = 0,99958339, terjepit antara cos x = 0,99875026 dan 1; selisih dari batas atas ialah 0,00041661 dan dari batas bawah 0,00083313, sehingga ketaksamaan terverifikasi. Untuk x = −0,2, sin(−0,2)/(−0,2) = 0,99334665, sama dengan nilai pada x = 0,2. Latihan: tentukan lim x→0 sin 3x/x.</p>
<h4>Batas Cakupan</h4><p>Penurunan berhenti pada nilai limit; pembuktian penjepit dari perbandingan luas tidak diulang. Radian diperlukan karena rumus luas juring x/2 bergantung pada satuan tersebut. Penentuan nilai fungsi dari lingkaran satuan dibahas di Buku 01 Bab 15.</p>
<h4>Keterkaitan</h4><p>Penjepit diturunkan di Bab 6 buku ini, sedangkan sifat genap dan ganjil dijelaskan di Buku 01 Bab 14. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.3 limit trigonometri khusus; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 limit sin x / x.</p>
</details>

<details>
<summary><h3>B. Limit kosinus dan bentuk selisih satu kurang kosinus</h3></summary>
<p><strong>Catatan:</strong> Kedua bentuk selisih diturunkan sampai nilai limitnya; taksiran orde lebih tinggi tidak dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan limit kosinus di titik nol dan menurunkan limit (1 − cos x)/x serta (1 − cos x)/x² yang kerap muncul dalam bentuk pembilang.</p>
<h4>Poin bahasan</h4><p>Limit kosinus dari penjepit; identitas sudut paruh; pembagian selisih dengan x dan x²; perilaku selisih pada orde dua.</p>
<h4>Definisi &amp; notasi</h4><p>Selisih 1 − cos x menuju nol saat x→0. Berlaku lim x→0 cos x = 1, identitas 1 − cos x = 2 sin²(x/2), lim x→0 (1 − cos x)/x = 0, dan lim x→0 (1 − cos x)/x² = 1/2.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan 1 − cos x = 2 sin²(x/2). Setelah dibagi x², diperoleh (1 − cos x)/x² = ½[sin(x/2)/(x/2)]²; bentuk baku Subbab A memberi limit 1/2. Untuk pembagian dengan x, tulis (1 − cos x)/x = x(1 − cos x)/x², sehingga limitnya 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada x = 0,1, (1 − cos 0,1)/0,01 = 0,49958347. Nilai ini berbeda dari 1/2 sebesar 0,00041653 dan mendekati 1/2; pada x = 0,02 hasilnya 0,49998333, dengan selisih 0,00001667. Latihan: tentukan lim x→1 sin(x − 1)/(x − 1).</p>
<h4>Batas Cakupan</h4><p>Kedua bentuk selisih diturunkan sampai nilai limitnya; taksiran orde lebih tinggi tidak dibahas. Identitas sudut paruh digunakan tanpa diturunkan, karena penurunannya dibahas di Buku 01 Bab 16.</p>
<h4>Keterkaitan</h4><p>Bentuk baku sinus per x ditetapkan di Subbab A, sedangkan identitas sudut paruh dijelaskan di Buku 01 Bab 16. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.3 limit trigonometri khusus; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 limit sin x / x.</p>
</details>

<details>
<summary><h3>C. Limit tangen dan batas tempatnya terdefinisi</h3></summary>
<p><strong>Catatan:</strong> Limit diturunkan di sekitar nol dan domainnya ditandai; perilaku tangen dekat titik yang tidak terdefinisi tidak ditelaah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan limit tan x/x di titik nol dari limit sinus dan kosinus serta membatasi penggunaannya pada daerah fungsi tangen terdefinisi.</p>
<h4>Poin bahasan</h4><p>Penguraian tangen menjadi sinus per kosinus; penggunaan dua limit baku; domain tangen dan titik yang dikecualikan.</p>
<h4>Definisi &amp; notasi</h4><p>tan x = sin x/cos x dan lim x→0 tan x/x = 1. Fungsi tangen tidak terdefinisi pada x = π/2 + kπ, dengan k bilangan bulat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk x ≠ 0 dan cos x ≠ 0, tulis tan x/x = (sin x/x)(1/cos x). Saat x→0, faktor pertama menuju 1 menurut Subbab A dan faktor kedua menuju 1 karena cos x→1; hasil kali pun menuju 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada x = 0,05, sin x/x = 0,99958339 dan 1/cos x = 1,00125130, sehingga hasil kalinya 1,00083417. Ini sama dengan tan(0,05)/0,05, sebab tan(0,05) = 0,05004171; selisih hasil bagi dari 1 ialah 0,00083417. Latihan: tentukan lim x→0 tan 2x/(5x).</p>
<h4>Batas Cakupan</h4><p>Limit diturunkan di sekitar nol dan domainnya ditandai; perilaku tangen dekat titik yang tidak terdefinisi tidak ditelaah. Tangen digunakan pada selang yang memuat nol tetapi tidak memuat π/2; domain hasil bagi dibahas di Buku 01 Bab 11.</p>
<h4>Keterkaitan</h4><p>Limit kosinus yang diperlukan ditetapkan di Subbab B, sedangkan nilai fungsi trigonometri dari lingkaran satuan dijelaskan di Buku 01 Bab 15. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.3 limit trigonometri khusus; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 limit sin x / x.</p>
</details>

<details>
<summary><h3>D. Penyesuaian argumen dan koefisien pada ketiga bentuk baku</h3></summary>
<p><strong>Catatan:</strong> Ketiga keluarga bentuk berkelipatan dihitung dengan penggantian peubah; syarat formal penggantian peubah tidak diturunkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyetel argumen dan koefisien agar bentuk yang diberikan dapat dikembalikan ke bentuk baku, serta mengenali perubahan hasil bila sudut dinyatakan dalam derajat.</p>
<h4>Poin bahasan</h4><p>Penggantian u = kx; penyesuaian faktor k pada sinus dan tangen; faktor k² pada selisih kosinus; perbedaan radian dan derajat.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk konstanta k, ambil u = kx sehingga u→0 saat x→0. Bentuk bakunya menghasilkan lim x→0 sin(kx)/x = k, lim x→0 tan(kx)/x = k, dan lim x→0 [1 − cos(kx)]/x² = k²/2.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis sin(kx)/x = k sin u/u dan tan(kx)/x = k tan u/u, sehingga masing-masing berlimit k. Untuk bentuk kosinus, keluarkan faktor k² dan gunakan limit (1 − cos u)/u² = 1/2, sehingga hasilnya k²/2. Sudut dalam derajat memberi skala π/180 terhadap bentuk baku radian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x = 0,05 dan k = 4, (1 − cos 0,2)/(0,05)² = 7,97336886, mendekati k²/2 = 8 dengan selisih 0,02663114. Sebagai verifikasi skala derajat, sin(0,1°)/0,1 = 0,01745328, mendekati π/180 = 0,01745329, bukan 1. Latihan: tentukan lim x→0 (sin 2x · sin 3x)/x².</p>
<h4>Batas Cakupan</h4><p>Ketiga keluarga bentuk berkelipatan dihitung dengan penggantian peubah; syarat formal penggantian peubah tidak diturunkan. Hasil tetap bergantung pada pemakaian radian. Hukum limit komposisi dibahas pada Bab 11 buku ini.</p>
<h4>Keterkaitan</h4><p>Bentuk tak tentu trigonometri yang memakai hasil ini dibahas di Bab 5 buku ini, sedangkan komposisi fungsi dijelaskan di Buku 01 Bab 13. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.3 limit trigonometri khusus; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 limit sin x / x.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi sinc dan nilai yang harus didefinisikan ulang</h3></summary>
<p><strong>Catatan:</strong> Pembahasan terbatas pada penetapan nilai di titik nol; klasifikasi diskontinuitas tidak diuraikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menelaah fungsi sinc yang tidak terdefinisi di nol meskipun limitnya ada, lalu menetapkan nilai di titik itu agar lubang pada grafik tertutup.</p>
<h4>Poin bahasan</h4><p>Bentuk tak tentu di nol; nilai limit sebagai nilai pengganti; galat untuk masukan kecil; nol fungsi sinc selain titik nol.</p>
<h4>Definisi &amp; notasi</h4><p>sinc(x) = sin x/x untuk x ≠ 0. Di x = 0, bentuknya 0/0 dan tidak terdefinisi, tetapi limitnya 1; fungsi dapat diperluas dengan menetapkan sinc(0) = 1. Nol lainnya berada pada x = ±π, ±2π, dan kelipatan bukan nol dari π.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa sinc(0) tidak terdefinisi, lalu gunakan lim x→0 sin x/x = 1. Menetapkan sinc(0) = 1 mengisi lubang. Untuk x = 0,2, galat terhadap 1 ialah 1 − 0,99334665 = 0,00665335; pada x = 0,02, galatnya turun menjadi 0,00006667.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada x = 0,02, sinc(x) = sin(0,02)/0,02 = 0,99993333; selisih dari nilai pengganti 1 ialah 0,00006667. Pada x = π, sinc(π) = 0 karena sin π = 0, sementara π ≠ 0, sehingga ini nol fungsi, bukan titik lubang. Latihan: jelaskan mengapa lim x→0 sin(x°)/x tidak sama dengan 1.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada penetapan nilai di titik nol; klasifikasi diskontinuitas tidak diuraikan. Sinc dibahas dalam bentuk tidak ternormalisasi di sekitar nol, sedangkan diskontinuitas terhapuskan dibahas pada Bab 9 buku ini.</p>
<h4>Keterkaitan</h4><p>Nilai pengganti bergantung pada bentuk baku Subbab A; lubang pada fungsi rasional dibahas di Buku 01 Bab 21. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §3.3 limit trigonometri khusus; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3 limit sin x / x.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Teorema nilai antara dan keberadaan akar</h2></summary>
<p><strong>Catatan:</strong> Teorema nilai antara menjamin keberadaan akar bagi fungsi kontinu yang berganti tanda pada selang tertutup, tetapi tidak menentukan jumlah akar maupun berlaku ketika kekontinuan gagal.</p>

<details>
<summary><h3>A. Bunyi teorema nilai antara dan syarat selang tertutup</h3></summary>
<p><strong>Catatan:</strong> Teorema dipakai sebagai pernyataan yang diterima, bukan diturunkan dari sifat kelengkapan bilangan real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatakan syarat teorema nilai antara dan memakai pergantian tanda untuk memastikan keberadaan akar tanpa mengklaim bahwa akarnya tunggal.</p>
<h4>Poin bahasan</h4><p>Syarat kekontinuan pada seluruh selang tertutup; tanda berlawanan pada kedua ujung; keberadaan akar di bagian dalam selang; batas kesimpulan teorema.</p>
<h4>Definisi &amp; notasi</h4><p>Akar fungsi f adalah bilangan c sehingga f(c) = 0. Selang tertutup [a; b] memuat kedua ujungnya, dengan a &lt; b. Jika f(a) × f(b) &lt; 0 dan f kontinu pada seluruh [a; b], teorema menjamin ada c di dalam (a; b) sehingga f(c) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kekontinuan f pada [a; b], hitung f(a) dan f(b), lalu uji f(a) × f(b) &lt; 0. Jika syarat terpenuhi, simpulkan bahwa setidaknya satu akar berada di (a; b); teorema tidak memberikan nilai akar atau memastikan jumlahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x² − 2 pada [1; 2], fungsi kontinu, f(1) = −1, f(2) = 2, dan hasil kalinya −2 &lt; 0. Jadi, ada akar c di (1; 2); pemeriksaan memberi f(1,4142) = 1,4142² − 2 = −0,00003836, sedangkan f(1,4143) = 1,4143² − 2 = 0,00024449, sehingga akar berada di (1,4142; 1,4143). Latihan: tunjukkan bahwa x³ − 2x − 5 memiliki akar di antara 2 dan 3.</p>
<h4>Batas Cakupan</h4><p>Teorema dipakai sebagai pernyataan yang diterima, bukan diturunkan dari sifat kelengkapan bilangan real. Kekontinuan harus berlaku di seluruh selang, bukan hanya pada ujungnya; definisi kekontinuan dikembangkan pada Bab 9 buku ini.</p>
<h4>Keterkaitan</h4><p>Syarat selang tertutup dan pergantian tanda menjadi dasar bagi pembagian selang pada Subbab B; latar sifat kelengkapan dibahas lebih lanjut di Buku 39, Bab 1 dan Bab 4. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 teorema nilai antara; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 teorema nilai antara.</p>
</details>

<details>
<summary><h3>B. Pemisahan letak akar melalui tabel tanda pada ujung subselang</h3></summary>
<p><strong>Catatan:</strong> Prosedur dijalankan hingga lebar selang memenuhi toleransi; pembuktian konvergensi proses tak berhingga tidak dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mempersempit perkiraan letak akar dengan membagi selang menjadi dua dan mempertahankan bagian yang ujung-ujungnya masih berganti tanda.</p>
<h4>Poin bahasan</h4><p>Titik tengah sebagai pembagi; pencatatan nilai dan tanda fungsi; pemilihan subselang yang tetap mengurung akar; penghentian berdasarkan toleransi lebar.</p>
<h4>Definisi &amp; notasi</h4><p>Titik tengah selang [a; b] ialah m = (a + b)/2, sedangkan lebarnya b − a. Tabel tanda mencatat nilai fungsi di ujung selang. Jika f(a) × f(m) &lt; 0, akar terkurung di [a; m]; jika f(m) × f(b) &lt; 0, akar terkurung di [m; b].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung m = (a + b)/2 dan f(m). Pertahankan bagian yang memiliki hasil kali nilai ujung negatif, lalu ulangi pada selang baru. Setelah n pembagian, lebar selang menjadi lebar awal dibagi 2ⁿ. Berhenti ketika lebar itu tidak melebihi toleransi yang ditetapkan, dengan asumsi fungsi kontinu pada selang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x² − 2 pada [1; 2], titik tengah 1,5 memberi f(1,5) = 0,25. Karena f(1) × f(1,5) = (−1)(0,25) = −0,25, akar berada di [1; 1,5]. Titik tengah berikutnya 1,25 memberi f(1,25) = −0,4375, sehingga akar berada di [1,25; 1,5]. Selanjutnya titik tengah 1,375 memberi f(1,375) = −0,109375, sehingga selang menjadi [1,375; 1,5], dengan lebar 0,125. Latihan: gunakan teorema nilai antara untuk memperoleh selang yang memuat akar x³ + x − 1 = 0.</p>
<h4>Batas Cakupan</h4><p>Prosedur dijalankan hingga lebar selang memenuhi toleransi; pembuktian konvergensi proses tak berhingga tidak dibahas. Nilai fungsi harus dihitung pada setiap titik tengah, dan pemilihan subselang tetap mensyaratkan kekontinuan.</p>
<h4>Keterkaitan</h4><p>Tabel nilai menjadi landasan dugaan numerik yang diperkenalkan pada Bab 1, sedangkan arti akar dan multiplisitas pada kurva polinomial dibahas di Buku 01, Bab 20. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 teorema nilai antara; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 teorema nilai antara.</p>
</details>

<details>
<summary><h3>C. Keberadaan akar real bagi polinomial berderajat ganjil</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan hanya menjamin sedikitnya satu akar real; penghitungan seluruh akar, faktorisasi, dan pembahasan akar kompleks tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa polinomial berkoefisien real dengan derajat ganjil memiliki sekurang-kurangnya satu akar real melalui perubahan tanda pada nilai-nilai yang cukup jauh.</p>
<h4>Poin bahasan</h4><p>Peran suku utama pada perilaku ujung; tanda berlawanan untuk nilai x yang cukup besar positif dan negatif; penerapan teorema pada selang tertutup; perbedaan antara keberadaan dan jumlah akar.</p>
<h4>Definisi &amp; notasi</h4><p>Derajat polinomial ialah pangkat tertinggi, dan suku utama ialah suku dengan pangkat tersebut. Untuk polinomial p berderajat ganjil dan koefisien utama bukan nol, nilai p(x) pada kedua arah akhirnya bertanda berlawanan. Kesimpulannya, ada c ∈ ℝ sehingga p(c) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih M cukup besar sehingga p(−M) dan p(M) bertanda berlawanan. Maka p(−M) × p(M) &lt; 0. Karena polinomial kontinu pada [−M; M], teorema nilai antara menjamin adanya c di dalam selang itu dengan p(c) = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil p(x) = x³ + 2x + 1. Pada ujung selang [−1; 0], diperoleh p(−1) = −1 − 2 + 1 = −2 dan p(0) = 1, sehingga hasil kalinya −2 &lt; 0 dan terdapat akar di (−1; 0). Pemeriksaan lebih lanjut memberi p(−0,5) = −0,125 − 1 + 1 = −0,125 dan p(−0,4) = −0,064 − 0,8 + 1 = 0,136; jadi akar berada di (−0,5; −0,4). Latihan: tunjukkan bahwa x³ − 2x − 5 memiliki akar real di antara 2 dan 3.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan hanya menjamin sedikitnya satu akar real; penghitungan seluruh akar, faktorisasi, dan pembahasan akar kompleks tidak termasuk. Argumen bergantung pada koefisien real dan derajat ganjil.</p>
<h4>Keterkaitan</h4><p>Syarat pergantian tanda dan selang tertutup sama dengan yang dijelaskan pada Subbab A; derajat, suku, dan koefisien polinomial dibahas di Buku 01, Bab 5. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 teorema nilai antara; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 teorema nilai antara.</p>
</details>

<details>
<summary><h3>D. Kegagalan teorema ketika kekontinuan terputus di tengah selang</h3></summary>
<p><strong>Catatan:</strong> Contoh dibatasi pada fungsi yang tidak terdefinisi atau meloncat; klasifikasi lengkap jenis ketakkontinuan tidak dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa pergantian tanda di ujung tidak cukup untuk menjamin akar jika fungsi tidak kontinu pada seluruh selang.</p>
<h4>Poin bahasan</h4><p>Fungsi yang tidak terdefinisi di dalam selang; fungsi yang meloncat; pemeriksaan syarat yang gagal; perbedaan antara perubahan tanda dan keberadaan akar.</p>
<h4>Definisi &amp; notasi</h4><p>Penyangkal ialah contoh yang memenuhi sebagian syarat suatu pernyataan tetapi tidak menghasilkan kesimpulannya. Untuk [a; b], pergantian tanda berarti f(a) × f(b) &lt; 0. Teorema tidak dapat diterapkan jika f tidak kontinu di suatu titik dalam selang.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan selang dan fungsi, hitung nilai pada kedua ujung, lalu uji hasil kalinya. Periksa apakah fungsi terdefinisi dan kontinu di seluruh selang; jika syarat gagal, jangan simpulkan adanya akar hanya dari pergantian tanda. Uji langsung apakah ada c dengan f(c) = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk g(x) = 1/x pada [−1; 1], g(−1) = −1 dan g(1) = 1, sehingga hasil kalinya −1 &lt; 0. Namun, g tidak terdefinisi pada x = 0 dan tidak memiliki akar, jadi syarat kekontinuan gagal. Sebagai contoh lain, tetapkan f(x) = −1 untuk x &lt; 0 dan f(x) = 1 untuk x ≥ 0. Pada [−1; 1], nilai ujungnya berlawanan tanda, tetapi fungsi meloncat di 0 dan tidak pernah bernilai nol. Latihan: jelaskan mengapa teorema nilai antara gagal menjamin akar bagi f(x) = 1/x pada [−1; 1] meskipun tanda di kedua ujung berlawanan.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada fungsi yang tidak terdefinisi atau meloncat; klasifikasi lengkap jenis ketakkontinuan tidak dibahas. Pemeriksaan harus mencakup setiap titik di antara kedua ujung.</p>
<h4>Keterkaitan</h4><p>Subbab ini menekankan syarat teorema pada Subbab A dan cara menguji klaim dengan menemukan syarat yang gagal, sebagaimana pola penalaran pada Bab 4. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 teorema nilai antara; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 teorema nilai antara.</p>
</details>

<details>
<summary><h3>E. Kasus batas: akar ganda dan tabel tanda yang tidak berubah</h3></summary>
<p><strong>Catatan:</strong> Contoh menunjukkan batas uji tanda pada akar bermultiplisitas genap; penurunan rumus umum multiplisitas dan metode lain untuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bahwa teorema nilai antara memberi jaminan ketika syarat tanda terpenuhi, tetapi tidak menyimpulkan ketiadaan akar jika tanda ujung sama.</p>
<h4>Poin bahasan</h4><p>Akar bermultiplisitas genap; kurva yang menyentuh sumbu tanpa memotongnya; tanda ujung yang tetap sama; keterbatasan metode bagi dua berbasis tanda.</p>
<h4>Definisi &amp; notasi</h4><p>Akar ganda adalah akar yang faktornya muncul setidaknya dua kali, misalnya (x − c)². Untuk h(x) = (x − c)², berlaku h(c) = 0, sementara h(a) &gt; 0 dan h(b) &gt; 0 jika a dan b berbeda dari c. Karena tanda ujung sama, uji pergantian tanda tidak berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung nilai fungsi di kedua ujung dan bandingkan tandanya. Jika keduanya sama, teorema nilai antara tidak memberi kesimpulan tentang ada atau tidaknya akar. Periksa bentuk fungsi atau nilai di titik lain untuk mendeteksi akar yang tidak mengubah tanda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk h(x) = (x − 1)² pada [0; 2], diperoleh h(0) = 1 dan h(2) = 1, sehingga hasil kalinya 1 &gt; 0. Namun, h(1) = 0, jadi akar berada di dalam selang tanpa pergantian tanda. Pada subselang [0,5; 1,5], kedua ujung juga memberi h(0,5) = 0,25 dan h(1,5) = 0,25, sehingga tabel tanda tetap tidak menunjukkan akar. Latihan: periksa h(x) = (x − 2)² pada [1; 3] dan jelaskan mengapa tabel tanda ujung selang tidak mendeteksi akar gandanya di x = 2.</p>
<h4>Batas Cakupan</h4><p>Contoh menunjukkan batas uji tanda pada akar bermultiplisitas genap; penurunan rumus umum multiplisitas dan metode lain untuk mencari seluruh akar tidak dibahas. Fungsi kuadrat tersebut tetap kontinu, sehingga teorema tidak dilanggar.</p>
<h4>Keterkaitan</h4><p>Tabel tanda pada subselang berkaitan dengan prosedur bagi dua pada Subbab B, sedangkan pengaruh multiplisitas genap terhadap bentuk kurva dibahas di Buku 01, Bab 20. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 teorema nilai antara; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 teorema nilai antara.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Kekontinuan satu titik dan klasifikasi diskontinuitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji tiga syarat kekontinuan di satu titik dan menggolongkan kecacatan yang dapat maupun tidak dapat dihapus, tanpa membahas kekontinuan operasi atau keluarga fungsi elementer.</p>

<details>
<summary><h3>A. Tiga syarat kekontinuan di satu titik dan cara mengujinya</h3></summary>
<p><strong>Catatan:</strong> Pengujian berakhir pada keputusan kontinu atau tidak kontinu beserta syarat yang gagal; pembuktian epsilon-delta dan penentuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kekontinuan di titik a dengan memeriksa domain, keberadaan limit dua sisi, dan kesamaan limit dengan nilai fungsi.</p>
<h4>Poin bahasan</h4><p>Tiga syarat kekontinuan; urutan pengujian yang efisien; contoh kegagalan syarat; sifat setempat dari kekontinuan.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi f kontinu di a jika f(a) terdefinisi, limit f(x) saat x mendekati a ada, dan limit tersebut sama dengan f(a). Kecacatan terjadi jika sekurang-kurangnya satu syarat gagal.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa f(a), hitung limit kiri dan kanan, pastikan keduanya menghasilkan limit dua sisi L, lalu bandingkan L dengan f(a). Catat syarat yang gagal; jika limit kiri dan kanan berbeda, limit dua sisi tidak ada.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = (x² − 6x + 5)/(x − 5) di a = 5, fungsi tidak terdefinisi karena penyebutnya 0. Untuk x ≠ 5, f(x) = x − 1, sehingga limitnya 4; syarat pertama gagal dan f tidak kontinu. Verifikasi: f(4,9) = 3,9 dan f(5,1) = 4,1, keduanya mendekati 4. Sebaliknya, untuk g(x) = x² di a = 2, g(2) = 4 dan limitnya 4, maka ketiga syarat terpenuhi. Latihan: tentukan titik ketakkontinuan f(x) = (x² − 6x + 5)/(x − 5) dan jenisnya.</p>
<h4>Batas Cakupan</h4><p>Pengujian berakhir pada keputusan kontinu atau tidak kontinu beserta syarat yang gagal; pembuktian epsilon-delta dan penentuan domain alami tidak dibahas. Penentuan domain dirujuk ke Buku 01 Bab 7.</p>
<h4>Keterkaitan</h4><p>Limit dua sisi ditentukan melalui limit kiri dan kanan sebagaimana dibahas pada Bab 3 buku ini. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan dan jenis diskontinuitas; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
</details>

<details>
<summary><h3>B. Diskontinuitas terhapuskan dan pengisian lubang pada kurva</h3></summary>
<p><strong>Catatan:</strong> Pengisian hanya menjamin kekontinuan di titik tersebut dan tidak mengubah domain fungsi asal di titik itu secara otomatis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali lubang yang dapat dihapus dengan menetapkan nilai fungsi pada titik yang hilang agar fungsi menjadi kontinu.</p>
<h4>Poin bahasan</h4><p>Faktor sekutu pada fungsi pecahan; koordinat lubang; penetapan nilai berdasarkan limit; perubahan kurva setelah lubang diisi.</p>
<h4>Definisi &amp; notasi</h4><p>Diskontinuitas terhapuskan terjadi ketika limit di a ada, tetapi nilai fungsi tidak terdefinisi atau tidak sama dengan limit. Jika limitnya L, lubang berada di (a; L), dan pengisian dilakukan dengan menetapkan f(a) = L.</p>
<h4>Rumus &amp; prosedur</h4><p>Sederhanakan fungsi dengan membatalkan faktor sekutu untuk x ≠ a, hitung limit bentuk sederhana saat x mendekati a, tetapkan f(a) sama dengan limit tersebut, lalu verifikasi ketiga syarat kekontinuan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = (x² − 7x + 12)/(x − 4), untuk x ≠ 4, dapat ditulis x − 3. Limitnya di 4 adalah 1, jadi tetapkan f(4) = 1. Verifikasi: untuk x ≠ 4 berlaku f(x) = x − 3, sedangkan f(4) = 1; maka limit di 4 dan nilai fungsi sama-sama 1, sehingga fungsi baru kontinu. Nilai di dekat titik juga sesuai: f(3,9) = 0,9 dan f(4,01) = 1,01. Latihan: tentukan k agar f(x) = (x² − 4)/(x − 2) untuk x ≠ 2 dan f(2) = k kontinu di x = 2.</p>
<h4>Batas Cakupan</h4><p>Pengisian hanya menjamin kekontinuan di titik tersebut dan tidak mengubah domain fungsi asal di titik itu secara otomatis. Pembatalan faktor berlaku untuk x ≠ a; teknik faktorisasi dirujuk ke Buku 01 Bab 6.</p>
<h4>Keterkaitan</h4><p>Bentuk 0/0 dapat ditangani dengan teknik limit pada Bab 5 buku ini, sedangkan lubang pada fungsi rasional dibahas di Buku 01 Bab 21. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan dan jenis diskontinuitas; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
</details>

<details>
<summary><h3>C. Kekontinuan dari kiri dan dari kanan sebagai syarat terpisah</h3></summary>
<p><strong>Catatan:</strong> Pengujian dilakukan pada satu titik, bukan untuk menentukan seluruh domain kekontinuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kekontinuan satu sisi secara terpisah, khususnya di titik percabangan dan ujung domain.</p>
<h4>Poin bahasan</h4><p>Kontinu kiri dan kontinu kanan; hubungan keduanya dengan kekontinuan dua sisi; arah yang tersedia di ujung domain; contoh fungsi yang kontinu dari satu sisi saja.</p>
<h4>Definisi &amp; notasi</h4><p>f kontinu dari kiri di a jika limit kiri sama dengan f(a), dan kontinu dari kanan jika limit kanan sama dengan f(a). Kekontinuan dua sisi memerlukan limit kiri = limit kanan = f(a). Di ujung domain mungkin hanya satu arah pendekatan yang tersedia.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan arah pendekatan yang berada dalam domain, hitung limit dari kiri dan kanan secara terpisah jika keduanya tersedia, lalu bandingkan setiap limit dengan f(a). Nyatakan apakah fungsi kontinu dari kiri, kanan, keduanya, atau tidak keduanya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan f(x) = x² untuk x &lt; 1 dan f(x) = 3 − x untuk x ≥ 1. Di a = 1, limit kiri adalah 1, limit kanan adalah 2, dan f(1) = 2. Jadi fungsi kontinu dari kanan, tetapi tidak dari kiri dan tidak kontinu dua sisi. Verifikasi: f(0,9) = 0,81 mendekati 1, sedangkan f(1,1) = 1,9 mendekati 2. Latihan: tentukan apakah f(x) = |x| kontinu di x = 0 dan jelaskan dengan limit kiri dan kanan.</p>
<h4>Batas Cakupan</h4><p>Pengujian dilakukan pada satu titik, bukan untuk menentukan seluruh domain kekontinuan. Nilai mutlak dan selang dipakai untuk menyatakan wilayah pendekatan; makna jarak nilai mutlak dirujuk ke Buku 01 Bab 2.</p>
<h4>Keterkaitan</h4><p>Pengujian satu sisi memisahkan syarat limit dua sisi pada Subbab A; evaluasi fungsi sepotong di titik percabangan dirujuk ke Buku 01 Bab 18. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan dan jenis diskontinuitas; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
</details>

<details>
<summary><h3>D. Klasifikasi kecacatan pada fungsi yang aturannya berubah</h3></summary>
<p><strong>Catatan:</strong> Klasifikasi dibatasi pada kecacatan di titik perubahan aturan, bukan inventaris semua jenis kecacatan fungsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggolongkan kecacatan fungsi yang berubah aturan di satu titik berdasarkan limit satu sisi dan nilai fungsinya.</p>
<h4>Poin bahasan</h4><p>Kecacatan terhapuskan dan tidak terhapuskan; perbandingan limit satu sisi; contoh lubang dan loncatan; cara melaporkan hasil klasifikasi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika limit dua sisi ada tetapi f(a) tidak terdefinisi atau berbeda dari limit, kecacatan terhapuskan. Jika limit kiri dan kanan berbeda, limit dua sisi tidak ada dan kecacatan tidak terhapuskan, misalnya loncatan. Jika salah satu limit satu sisi tidak berhingga atau tidak ada, perilakunya dapat berupa kecacatan tanpa batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis aturan dan syarat domain pada setiap wilayah, hitung limit kiri dan kanan di titik pergantian, lalu bandingkan keduanya dan f(a). Klasifikasikan berdasarkan kesamaan limit, perbedaan limit, atau kegagalan limit satu sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = (x² − 16)/(x − 4), dengan x ≠ 4, penyederhanaan memberi f(x) = x + 4. Limit kiri dan kanan di 4 sama-sama 8, tetapi f(4) tidak terdefinisi, sehingga kecacatannya terhapuskan. Verifikasi: f(3,9) = 7,9 dan f(4,1) = 8,1, keduanya mendekati 8. Sebagai pembanding, fungsi lantai di a = 1 memiliki limit kiri 0, limit kanan 1, dan f(1) = 1, sehingga terjadi loncatan. Latihan: tentukan titik ketakkontinuan f(x) = 1/(x² − 9) dan klasifikasikan.</p>
<h4>Batas Cakupan</h4><p>Klasifikasi dibatasi pada kecacatan di titik perubahan aturan, bukan inventaris semua jenis kecacatan fungsi. Notasi fungsi sepotong dirujuk ke Buku 01 Bab 18.</p>
<h4>Keterkaitan</h4><p>Limit satu sisi yang digunakan untuk klasifikasi dibahas pada Subbab C; perbedaan lubang dan penyebut nol tanpa faktor sekutu dirujuk ke Buku 01 Bab 21. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan dan jenis diskontinuitas; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi Thomae dan kekontinuan di titik irasional</h3></summary>
<p><strong>Catatan:</strong> Kasus ini menjelaskan perilaku melalui lingkungan dan nilai epsilon, tanpa bukti epsilon-delta lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis fungsi Thomae sebagai contoh yang kontinu di setiap titik irasional dan tidak kontinu di setiap titik rasional.</p>
<h4>Poin bahasan</h4><p>Aturan nilai pada pecahan paling sederhana; nilai pada titik irasional; kekontinuan di titik irasional; kegagalan kekontinuan di titik rasional.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi Thomae ditetapkan f(x) = 1/q jika x = p/q dalam bentuk paling sederhana, dan f(x) = 0 jika x irasional. Karena bilangan bulat n dapat ditulis n/1, f(n) = 1. Bentuk paling sederhana mensyaratkan p dan q tidak memiliki faktor sekutu.</p>
<h4>Rumus &amp; prosedur</h4><p>Sederhanakan masukan rasional menjadi p/q, gunakan penyebut positif q, lalu hitung 1/q; untuk masukan irasional, nilainya 0. Untuk menguji titik, perhatikan bahwa di dekat titik irasional pecahan dengan penyebut kecil dapat dihindari, sehingga nilai rasional yang tersisa dapat dibuat kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: 3/4 sudah paling sederhana, jadi f(3/4) = 1/4 = 0,25. Untuk 7/12, f(7/12) = 1/12 = 0,083333…. Pecahan 2/4 harus disederhanakan menjadi 1/2, sehingga f(2/4) = 1/2 = 0,5, bukan 1/4. Untuk irasional 1/√2, f(1/√2) = 0. Verifikasi untuk bilangan bulat: 9/3 = 3/1, maka f(3) = 1. Latihan: jelaskan mengapa f(x) = 1/(x − 1) tidak dapat dibuat kontinu di x = 1 hanya dengan menetapkan satu nilai di sana.</p>
<h4>Batas Cakupan</h4><p>Kasus ini menjelaskan perilaku melalui lingkungan dan nilai epsilon, tanpa bukti epsilon-delta lengkap. Penyederhanaan pecahan dianggap sudah dikuasai dan dirujuk ke Buku 01 Bab 7.</p>
<h4>Keterkaitan</h4><p>Bahasa lingkungan dan epsilon digunakan sebagaimana diperkenalkan pada Bab 2 buku ini; kerapatan bilangan rasional dirujuk ke Buku 39 Bab 2. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan dan jenis diskontinuitas; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 klasifikasi diskontinuitas.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ukuran loncatan dari dua limit satu sisi, fungsi sepotong pada titik pergantian, serta sudut nilai mutlak yang tetap kontinu; notasi kurung kurawal dan grafik fungsi lantai maupun atap dianggap telah dikenal.</p>

<details>
<summary><h3>A. Besar loncatan dan cara menghitungnya dari dua limit satu sisi</h3></summary>
<p><strong>Catatan:</strong> Perhitungan dibatasi pada limit satu sisi yang berhingga dan menghasilkan ukuran loncatan berupa bilangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan besar dan arah kecacatan loncat dengan menghitung selisih limit kanan dan limit kiri di suatu titik.</p>
<h4>Poin bahasan</h4><p>Definisi besar loncatan sebagai selisih dua limit satu sisi; arti tanda selisih untuk arah loncatan; perbedaan antara loncatan dan selisih nol.</p>
<h4>Definisi &amp; notasi</h4><p>Di titik a, limit kiri ditulis L₋ = limₓ→ₐ₋ f(x) dan limit kanan L₊ = limₓ→ₐ₊ f(x). Jika keduanya ada dan berbeda, fungsi mengalami loncatan; besar loncatan bertanda didefinisikan J = L₊ − L₋. Nilai J positif menunjukkan loncatan naik, nilai negatif menunjukkan loncatan turun, dan J = 0 berarti kedua limit sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung L₋ menggunakan perilaku fungsi saat x mendekati a dari kiri, lalu hitung L₊ dari kanan. Tentukan J = L₊ − L₋, pertahankan tandanya untuk menyatakan arah, kemudian simpulkan bahwa ada loncatan tepat ketika J ≠ 0. Nilai f(a) tidak menggantikan salah satu limit dalam perhitungan ini.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = ⌊x⌋ di a = 2, jika 1 &lt; x &lt; 2 maka f(x) = 1, sedangkan jika 2 &lt; x &lt; 3 maka f(x) = 2. Jadi L₋ = 1, L₊ = 2, dan J = 2 − 1 = 1; hasil positif sesuai dengan grafik yang naik satu satuan. Verifikasi: nilai fungsi tepat di 2 adalah 2, tetapi nilai itu tidak mengubah limit kiri 1 ataupun selisih limit. Latihan: hitung besar loncatan J bagi f(x) = ⌊x⌋ + 1 di x = 2 dari kedua limit satu sisinya.</p>
<h4>Batas Cakupan</h4><p>Perhitungan dibatasi pada limit satu sisi yang berhingga dan menghasilkan ukuran loncatan berupa bilangan. Penggolongan umum kecacatan tidak diulang; definisi serta grafik fungsi lantai sebagai contoh dianggap telah dibahas dalam Buku 01 Bab 18.</p>
<h4>Keterkaitan</h4><p>Perhitungan ini menggunakan limit kiri dan kanan yang dibahas pada Bab 3 buku ini, serta menyiapkan pengujian fungsi sepotong pada Subbab B. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan fungsi sepotong; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 diskontinuitas loncat.</p>
</details>

<details>
<summary><h3>B. Fungsi sepotong dua aturan pada titik pergantian</h3></summary>
<p><strong>Catatan:</strong> Contoh dibatasi pada fungsi dengan dua aturan dan satu titik pergantian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kekontinuan fungsi dengan dua aturan pada titik pergantian, sekaligus menentukan ketidakcocokan limit kedua sisinya.</p>
<h4>Poin bahasan</h4><p>Arti aturan beserta syarat wilayahnya; penentuan nilai fungsi tepat di titik pergantian; perhitungan limit kiri dan kanan dari aturan yang berlainan.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi sepotong memakai aturan berbeda pada wilayah masukan yang berbeda. Titik pergantian x = a menjadi batas wilayah tersebut. Aturan yang syaratnya memuat a menentukan f(a), sedangkan limit kiri dan kanan dihitung berdasarkan aturan yang berlaku di masing-masing sisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat kedua aturan dan syarat wilayahnya. Tentukan aturan yang memuat titik a untuk memperoleh f(a); hitung L₋ dari aturan sebelah kiri dan L₊ dari aturan sebelah kanan. Fungsi kontinu di a jika L₋ = L₊ = f(a). Jika L₋ ≠ L₊, besar loncatan bertanda ialah J = L₊ − L₋; jika limit sama tetapi tidak sama dengan f(a), fungsi tetap tidak kontinu, tetapi ketidakcacatannya bukan loncatan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Tetapkan f(x) = x + 1 untuk x &lt; 2 dan f(x) = 7 − x untuk x ≥ 2. Dari aturan kiri, L₋ = 2 + 1 = 3; dari aturan kanan, L₊ = 7 − 2 = 5; karena 2 masuk wilayah x ≥ 2, f(2) = 5. Maka J = 5 − 3 = 2, sehingga fungsi tidak kontinu di 2 dan nilai titiknya sama dengan limit kanan. Verifikasi: untuk x = 1,9 diperoleh f(x) = 2,9, sedangkan untuk x = 2,1 diperoleh f(x) = 4,9; hasil ini konsisten dengan pendekatan menuju 3 dari kiri dan 5 dari kanan. Latihan: tentukan limit kiri, limit kanan, f(2), dan besar loncatan untuk fungsi sepotong f(x) = 2x − 1 (x &lt; 2) dan f(x) = x + 3 (x ≥ 2).</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada fungsi dengan dua aturan dan satu titik pergantian. Syarat wilayah harus mencakup setiap masukan tanpa tumpang tindih; cara menyusun wilayah dari pertidaksamaan dianggap telah dipelajari dalam Buku 01 Bab 3.</p>
<h4>Keterkaitan</h4><p>Keputusan kontinu memakai tiga syarat yang sama dengan Bab 9 buku ini, sedangkan notasi kurung kurawal untuk aturan per wilayah dibahas dalam Buku 01 Bab 18. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan fungsi sepotong; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 diskontinuitas loncat.</p>
</details>

<details>
<summary><h3>C. Nilai mutlak sebagai sumber sudut dan loncatan kemiringan</h3></summary>
<p><strong>Catatan:</strong> Pembahasan berhenti pada kesimpulan bahwa titik sudut dapat kontinu tetapi tidak mulus; definisi turunan sebagai limit tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kekontinuan fungsi pada titik sudut dari keberadaan kemiringan yang sama di kedua sisi titik tersebut.</p>
<h4>Poin bahasan</h4><p>Representasi nilai mutlak sebagai fungsi sepotong; sudut pada grafik; kekontinuan di titik sudut; perbedaan kemiringan kiri dan kanan.</p>
<h4>Definisi &amp; notasi</h4><p>Titik sudut adalah titik tempat grafik berbelok tajam karena kemiringan dari kedua sisi berbeda. Nilai mutlak ditulis |x| = −x untuk x &lt; 0 dan |x| = x untuk x ≥ 0. Kemiringan kiri dan kanan di titik sudut dapat dibandingkan meskipun nilai fungsi dan limitnya sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Uraikan nilai mutlak menjadi dua aturan. Di titik yang diperiksa, bandingkan nilai fungsi dengan limit kiri dan kanan untuk menguji kekontinuan. Setelah itu, hitung kemiringan masing-masing aturan di titik tersebut. Jika ketiga nilai untuk uji kekontinuan sama tetapi kemiringan berbeda, fungsi kontinu dengan titik sudut; perubahan kemiringan bukan loncatan nilai fungsi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = |x| di x = 0, f(0) = 0. Jika x &lt; 0, f(x) = −x sehingga L₋ = 0; jika x &gt; 0, f(x) = x sehingga L₊ = 0. Karena L₋ = L₊ = f(0), fungsi kontinu. Kemiringan kiri adalah −1 dan kemiringan kanan 1, dengan selisih 1 − (−1) = 2; jadi terdapat sudut, bukan loncatan fungsi. Verifikasi: pada x = −0,1 diperoleh f(x) = 0,1 dan pada x = 0,1 juga diperoleh 0,1, keduanya mendekati 0. Latihan: lakukan pemeriksaan kekontinuan dan kemiringan untuk f(x) = |x − 2| di x = 2.</p>
<h4>Batas Cakupan</h4><p>Pembahasan berhenti pada kesimpulan bahwa titik sudut dapat kontinu tetapi tidak mulus; definisi turunan sebagai limit tidak diturunkan. Kemiringan dipakai sebagai rasio perubahan yang dianggap telah dikenal dari Buku 01 Bab 8.</p>
<h4>Keterkaitan</h4><p>Perbandingan perubahan di kedua sisi mengikuti gagasan selisih pada Subbab A, tetapi yang dibandingkan di sini adalah kemiringan, bukan nilai fungsi. Ketiadaan turunan di titik sudut dibahas dalam Buku 04 Bab 1. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan fungsi sepotong; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 diskontinuitas loncat.</p>
</details>

<details>
<summary><h3>D. Fungsi tangga dan keluarga loncatan yang berulang</h3></summary>
<p><strong>Catatan:</strong> Analisis dibatasi pada keluarga tangga dengan jarak titik loncatan tetap, terutama fungsi lantai dari 2x.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan letak dan ukuran loncatan pada fungsi tangga yang berulang, serta membedakannya dari wilayah tempat fungsi tetap kontinu.</p>
<h4>Poin bahasan</h4><p>Nilai konstan pada tiap anak wilayah; titik pergantian yang berulang dengan jarak teratur; ukuran loncatan dan kekontinuan di luar titik pergantian.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi tangga tetap bernilai konstan pada setiap wilayah dan berubah pada batas wilayah. Jarak antar titik loncatan berurutan adalah selisih koordinat titik tersebut. Untuk f(x) = ⌊2x⌋, titik loncatan berada pada kelipatan 0,5 dan tiap loncatan bernilai satu.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan nilai fungsi pada setiap wilayah dan cari batas saat aturannya berubah. Pada setiap batas a, hitung J = L₊ − L₋. Ulangi pemeriksaan untuk mengenali pola jarak dan ukuran. Di dalam wilayah yang nilai fungsinya tetap, limit kiri dan kanan sama dengan nilai fungsi; perubahan terjadi hanya pada batas-batasnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = ⌊2x⌋, batas-batas berurutan ialah x = 0,5; 1; 1,5; dan 2. Di x = 1, untuk 0,5 ≤ x &lt; 1 nilainya 1, sehingga L₋ = 1; untuk 1 ≤ x &lt; 1,5 nilainya 2, sehingga L₊ = 2. Maka J = 2 − 1 = 1. Verifikasi: di x = 0,9 diperoleh ⌊1,8⌋ = 1 dan di x = 1,1 diperoleh ⌊2,2⌋ = 2; nilai tersebut memastikan kenaikan satu satuan. Fungsi lantai biasa, ⌊x⌋, memiliki batas pada bilangan bulat dengan jarak 1. Latihan: tentukan titik-titik loncatan dan besar loncatan J bagi keluarga fungsi tangga f(x) = ⌊3x⌋ pada selang [0; 1].</p>
<h4>Batas Cakupan</h4><p>Analisis dibatasi pada keluarga tangga dengan jarak titik loncatan tetap, terutama fungsi lantai dari 2x. Pola yang jarak loncatannya makin kecil tidak dibahas; keteraturan pola dianggap telah dikenalkan dalam Buku 01 Bab 14.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan di tiap titik pergantian menerapkan prosedur Subbab B secara berulang. Sifat fungsi yang naik dan kaitannya dengan arah loncatan dibahas dalam Buku 06 Bab 3. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan fungsi sepotong; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 diskontinuitas loncat.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi signum di titik nol</h3></summary>
<p><strong>Catatan:</strong> Pembahasan hanya menentukan loncatan fungsi signum di nol dan kekontinuannya pada setiap sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa nilai yang ditetapkan tepat di titik nol tidak dapat menyamakan dua limit satu sisi fungsi signum.</p>
<h4>Poin bahasan</h4><p>Aturan signum pada bilangan negatif, nol, dan positif; nilai limit kiri dan kanan di nol; besar loncatan; perbedaan antara loncatan dan kecacatan yang dapat dihapus.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi signum memenuhi sgn(x) = −1 untuk x &lt; 0, sgn(0) = 0, dan sgn(x) = 1 untuk x &gt; 0. Untuk x ≠ 0, fungsi ini dapat ditulis sgn(x) = |x|/x. Limit kiri di nol adalah −1, sedangkan limit kanan adalah 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan aturan yang berlaku di kedua sisi titik, lalu hitung L₋ dan L₊ secara terpisah. Besar loncatan bertanda adalah J = L₊ − L₋. Bandingkan limit-limit itu dengan nilai fungsi di titik tersebut: jika limit kiri dan kanan berbeda, tidak ada pilihan tunggal untuk f(0) yang dapat membuat fungsi kontinu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sgn(x) di x = 0, dari sisi kiri nilainya selalu −1 sehingga L₋ = −1; dari sisi kanan nilainya selalu 1 sehingga L₊ = 1. Maka J = 1 − (−1) = 2, sementara sgn(0) = 0. Karena −1 ≠ 1, fungsi tidak kontinu di nol, berapa pun nilai yang ditetapkan tepat di nol. Verifikasi: untuk x = −2,5 diperoleh sgn(x) = −1 dan untuk x = 2,5 diperoleh sgn(x) = 1; nilai konstan pada masing-masing sisi sesuai dengan limit yang dihitung. Latihan: jelaskan mengapa lim x→0 sgn(x) tidak ada dan mengapa menetapkan nilai baru di x = 0 tidak dapat membuat sgn(x) kontinu.</p>
<h4>Batas Cakupan</h4><p>Pembahasan hanya menentukan loncatan fungsi signum di nol dan kekontinuannya pada setiap sisi. Bentuk nilai mutlak sebagai jarak dianggap telah dikenal dari Buku 01 Bab 2; sifat signum sebagai fungsi ganjil tidak dikembangkan.</p>
<h4>Keterkaitan</h4><p>Kasus ini menerapkan perhitungan besar loncatan pada Subbab A dan menguji penggolongan kecacatan yang diperkenalkan pada Bab 9 buku ini. Sifat fungsi signum sebagai fungsi ganjil dibahas dalam Buku 01 Bab 14. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan fungsi sepotong; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 diskontinuitas loncat.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Hukum aljabar limit dan limit komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum aljabar limit dengan syarat limit setiap bagian ada, serta hukum komposisi dengan syarat fungsi luar kontinu pada limit fungsi dalam; bukti hukum tidak diulang dan dirujuk ke Bab 4, sedangkan kekontinuan dibahas pada Bab 13.</p>

<details>
<summary><h3>A. Hukum jumlah dan hasil kali beserta syarat keberadaannya</h3></summary>
<p><strong>Catatan:</strong> Hukum dipakai sebagai pernyataan jadi; bukti epsilon-delta untuk tiap hukum dan landasan sifat aljabar bilangan real tidak diulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan hukum jumlah, selisih, dan hasil kali untuk menghitung limit dengan memastikan terlebih dahulu bahwa limit setiap bagian ada dan bernilai hingga.</p>
<h4>Poin bahasan</h4><p>Bunyi hukum jumlah, selisih, dan hasil kali; syarat keberadaan limit setiap bagian; alasan hukum tidak dapat dipakai jika suatu limit bagian tidak ada; penerapan berulang pada ekspresi yang terdiri atas beberapa suku.</p>
<h4>Definisi &amp; notasi</h4><p>Jika lim f(x) = L dan lim g(x) = M saat x menuju a, dengan L dan M bilangan hingga, maka lim (f(x) + g(x)) = L + M, lim (f(x) − g(x)) = L − M, dan lim (f(x)g(x)) = LM. Limit bagian adalah limit setiap fungsi yang dijumlahkan, dikurangkan, atau dikalikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan ekspresi menjadi bagian sederhana; hitung limit setiap bagian; pastikan semua limit itu ada dan hingga; terapkan hukum yang sesuai, lalu hitung operasi pada hasilnya. Untuk lebih dari dua bagian, terapkan hukum secara berulang. Jika suatu limit bagian tidak ada, hukum tersebut tidak memberikan kesimpulan tentang limit ekspresi gabungan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x menuju 2, lim (x² + 3x) = lim x² + lim 3x = 2² + 3(2) = 4 + 6 = 10. Verifikasi: jika x = 2 + h, dengan h menuju 0, ekspresinya menjadi (2 + h)² + 3(2 + h) = 10 + 7h + h²; suku 7h + h² menuju 0, sehingga limitnya 10. Latihan: tentukan lim (2x² − 5x + 1) saat x menuju 3 dengan hukum aljabar limit.</p>
<h4>Batas Cakupan</h4><p>Hukum dipakai sebagai pernyataan jadi; bukti epsilon-delta untuk tiap hukum dan landasan sifat aljabar bilangan real tidak diulang. Subbab ini menekankan pemeriksaan keberadaan limit, bukan bukti bahwa hukum tersebut berlaku.</p>
<h4>Keterkaitan</h4><p>Alat bukti hukum limit dikembangkan pada Bab 2 buku ini; operasi fungsi dan domain irisannya berkaitan dengan pembahasan fungsi pada Buku 01 Bab 13. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 &amp; §2.5 hukum aljabar limit dan limit komposisi; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3–2.4 hukum limit dan komposisi.</p>
</details>

<details>
<summary><h3>B. Hukum hasil bagi dan larangan membagi pada limit nol</h3></summary>
<p><strong>Catatan:</strong> Pembahasan mencakup keputusan boleh atau tidaknya hukum hasil bagi digunakan dan langkah awal penyederhanaan saat syaratnya gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan syarat penggunaan hukum hasil bagi dan mengenali bahwa limit penyebut yang nol membuat penerapan langsung hukum tersebut tidak sah.</p>
<h4>Poin bahasan</h4><p>Rumus hukum hasil bagi dan syarat penyebut; pemeriksaan limit pembilang serta penyebut secara terpisah; bentuk nol dibagi nol sebagai bentuk tak tentu; penyederhanaan yang diperlukan ketika syarat hukum gagal.</p>
<h4>Definisi &amp; notasi</h4><p>Jika lim f(x) = L dan lim g(x) = M saat x menuju a, dengan M ≠ 0, maka lim (f(x)/g(x)) = L/M. Jika M = 0, hukum hasil bagi tidak dapat digunakan, baik ketika L juga nol maupun ketika L bukan nol. Bentuk 0/0 disebut bentuk tak tentu karena nilainya tidak dapat disimpulkan hanya dari limit pembilang dan penyebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung limit pembilang dan penyebut secara terpisah; uji bahwa limit penyebut bukan nol; jika syarat terpenuhi, bagi kedua limit. Jika limit penyebut nol, hentikan penerapan hukum, sederhanakan ekspresi asal, misalnya dengan faktorisasi atau perkalian sekawan, lalu periksa kembali syarat pada bentuk yang setara di sekitar titik tujuan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x menuju 2, lim ((x² − 1)/(x + 1)) = (2² − 1)/(2 + 1) = 3/3 = 1, sebab limit penyebut 3 bukan nol. Verifikasi: untuk x ≠ −1, pecahan tersebut sama dengan x − 1; saat x menuju 2, x − 1 menuju 1, sesuai hasil pembagian. Sebaliknya, pada (x² − 4)/(x − 2), substitusi memberi 0/0 sehingga hukum hasil bagi tidak sah dan bentuk perlu disederhanakan. Latihan: tentukan lim √(x² + 5) saat x menuju 2 dan sebutkan alasan substitusi langsung sah.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mencakup keputusan boleh atau tidaknya hukum hasil bagi digunakan dan langkah awal penyederhanaan saat syaratnya gagal. Bukti epsilon-delta serta teori lengkap penyederhanaan pecahan dan domain tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Faktorisasi dan pembatalan faktor sekutu membantu menangani bentuk yang syarat hasil baginya gagal; teorema faktor berkaitan dengan pencarian faktor pembilang. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 &amp; §2.5 hukum aljabar limit dan limit komposisi; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3–2.4 hukum limit dan komposisi.</p>
</details>

<details>
<summary><h3>C. Limit fungsi komposisi dan syarat pada fungsi luar</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memeriksa syarat fungsi luar dan menerapkan aturan komposisi, tanpa membuktikan teorema limit komposisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kapan limit fungsi dalam dapat disubstitusikan ke fungsi luar, dengan memeriksa kekontinuan fungsi luar pada nilai yang didekati fungsi dalam.</p>
<h4>Poin bahasan</h4><p>Bentuk limit fungsi komposisi; peran fungsi dalam dan fungsi luar; syarat kekontinuan pada nilai limit fungsi dalam; perbedaan antara substitusi yang sah dan limit yang memerlukan pemeriksaan lain.</p>
<h4>Definisi &amp; notasi</h4><p>Pada f(g(x)), g adalah fungsi dalam dan f adalah fungsi luar. Jika lim g(x) = L saat x menuju a dan f kontinu di L, maka lim f(g(x)) = f(L). Kekontinuan pada L merupakan syarat substitusi; tanpa syarat itu, kesamaan tersebut belum dapat disimpulkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung L = lim g(x); periksa apakah f kontinu di L; jika ya, gunakan lim f(g(x)) = f(L). Jika kekontinuan tidak diketahui atau gagal, jangan menyimpulkan limit dari substitusi saja; kaji nilai f(g(x)) ketika x mendekati a dari kedua sisi dan tentukan apakah limitnya ada.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x menuju 3, lim √(x + 1) = √(lim (x + 1)) = √4 = 2 karena fungsi akar kontinu pada 4. Verifikasi: pada x = 3,1 diperoleh √4,1 ≈ 2,02484567, sedangkan pada x = 2,9 diperoleh √3,9 ≈ 1,97484177; keduanya mendekati 2 ketika x mendekati 3. Latihan: tentukan lim ((x² + 3x)/(2x − 1)) saat x menuju 1, serta nyatakan mengapa penyebut mengizinkan substitusi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa syarat fungsi luar dan menerapkan aturan komposisi, tanpa membuktikan teorema limit komposisi. Pengertian komposisi dan urutan penyusunan fungsi dalam serta fungsi luar dianggap telah dikenal.</p>
<h4>Keterkaitan</h4><p>Kekontinuan yang menentukan sahnya substitusi dikembangkan pada Bab 9 buku ini; kebutuhan syarat fungsi dalam aturan rantai berkaitan dengan turunan komposisi. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 &amp; §2.5 hukum aljabar limit dan limit komposisi; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3–2.4 hukum limit dan komposisi.</p>
</details>

<details>
<summary><h3>D. Pemecahan bentuk rumit sebelum substitusi langsung</h3></summary>
<p><strong>Catatan:</strong> Alur dibatasi pada penyederhanaan bentuk pecahan dan bentuk tak tentu yang muncul di dalamnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengembangkan alur untuk menangani substitusi langsung yang gagal: mengenali bentuknya, menyederhanakan ekspresi, lalu menghitung limit dan memeriksa syarat kembali.</p>
<h4>Poin bahasan</h4><p>Tanda kegagalan substitusi langsung, terutama bentuk 0/0; pemilihan faktorisasi, perkalian sekawan, atau penataan pecahan; pembatalan faktor dengan memperhatikan domain; pengujian ulang setelah penyederhanaan.</p>
<h4>Definisi &amp; notasi</h4><p>Pemecahan bentuk adalah penulisan ulang ekspresi menjadi bentuk yang limitnya lebih mudah dihitung. Pada pecahan dengan bentuk awal 0/0, faktor yang sama dapat dibatalkan pada x ≠ a; kesamaan bentuk yang disederhanakan berlaku di sekitar a, bukan berarti ekspresi asal terdefinisi di a. Limit ditentukan dari perilaku saat x mendekati a.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan titik tujuan untuk mengenali bentuk; pilih teknik yang sesuai; faktorkan, kalikan dengan sekawan, atau satukan pecahan; batalkan faktor bersama sambil mencatat pembatasan domain; hitung limit bentuk sederhana dan pastikan setiap hukum yang dipakai memenuhi syaratnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x menuju 2, (x³ − 8)/(x − 2) memberi 0/0. Faktorisasi selisih kubus memberi ((x − 2)(x² + 2x + 4))/(x − 2) = x² + 2x + 4 untuk x ≠ 2. Maka limitnya 2² + 2(2) + 4 = 12. Verifikasi: pada x = 2,1, bentuk sederhana bernilai 4,41 + 4,2 + 4 = 12,61; pada x = 1,9 nilainya 3,61 + 3,8 + 4 = 11,41. Nilai tersebut mendekati 12 saat x mendekati 2. Latihan: tentukan lim ((x² − 16)/(x² − 3x − 4)) saat x menuju 4.</p>
<h4>Batas Cakupan</h4><p>Alur dibatasi pada penyederhanaan bentuk pecahan dan bentuk tak tentu yang muncul di dalamnya. Teknik faktorisasi, rasionalisasi, serta penataan pecahan dianggap telah dipelajari dan tidak dibuktikan kembali.</p>
<h4>Keterkaitan</h4><p>Teknik menangani bentuk 0/0 dibahas pada Bab 5 buku ini; faktorisasi dan rasionalisasi menyediakan alat untuk menyederhanakan pembilang atau penyebut, sedangkan pecahan bersusun perlu ditata sebelum limit dihitung. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 &amp; §2.5 hukum aljabar limit dan limit komposisi; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3–2.4 hukum limit dan komposisi.</p>
</details>

<details>
<summary><h3>E. Kasus batas: komposisi dengan fungsi lantai yang menolak substitusi</h3></summary>
<p><strong>Catatan:</strong> Kasus ini menunjukkan satu kegagalan substitusi akibat loncatan fungsi lantai; pembahasan tidak mencakup klasifikasi seluruh fungsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperlihatkan bahwa limit komposisi dapat berbeda dari hasil substitusi ketika fungsi luar tidak kontinu pada limit fungsi dalam.</p>
<h4>Poin bahasan</h4><p>Fungsi lantai sebagai fungsi luar; pendekatan masukan ke bilangan bulat dari bawah; perbandingan nilai limit dengan hasil substitusi; pemeriksaan arah pendekatan dan kekontinuan.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi lantai floor(t) menghasilkan bilangan bulat terbesar yang tidak melebihi t. Jika masukan mendekati bilangan bulat L dari bawah, nilai fungsi lantai dapat tetap floor(L) − 1, sedangkan substitusi tepat di L menghasilkan floor(L). Karena itu, limit komposisi tidak otomatis sama dengan nilai hasil substitusi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan g(x) dan hitung L = lim g(x); periksa apakah L bilangan bulat; kaji nilai g(x) dari arah yang relevan dan hitung floor(g(x)); bandingkan limit tersebut dengan floor(L). Jika fungsi lantai tidak kontinu di L, jangan gunakan aturan komposisi melalui substitusi langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x menuju 0, g(x) = 1 − x² menuju 1. Jika x ≠ 0 dan cukup dekat dengan 0, maka 1 − x² &lt; 1 dan 1 − x² &gt; 0, sehingga floor(1 − x²) = 0. Jadi lim floor(1 − x²) = 0. Verifikasi: pada x = 0,5, floor(0,75) = 0; pada x = 0,1, floor(0,99) = 0. Namun, substitusi tepat memberi floor(1) = 1, berbeda satu dari nilai limit. Latihan: jelaskan mengapa hukum hasil bagi tidak dapat langsung diterapkan pada lim ((x − 2)/(x² − 4)) saat x menuju 2, lalu sederhanakan bentuknya.</p>
<h4>Batas Cakupan</h4><p>Kasus ini menunjukkan satu kegagalan substitusi akibat loncatan fungsi lantai; pembahasan tidak mencakup klasifikasi seluruh fungsi yang tidak kontinu. Penentuan limit tetap memerlukan pemeriksaan nilai fungsi di sekitar titik tujuan.</p>
<h4>Keterkaitan</h4><p>Loncatan fungsi lantai berkaitan dengan pembahasan kekontinuan pada Bab 10 buku ini; grafik fungsi lantai dan fungsi atap membantu menjelaskan perubahan nilainya di bilangan bulat. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.3 &amp; §2.5 hukum aljabar limit dan limit komposisi; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.3–2.4 hukum limit dan komposisi.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Perilaku tak hingga dua arah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas nilai fungsi yang membesar tanpa batas saat x mendekati titik tertentu, limit fungsi saat x membesar tanpa batas, pembagian suku dominan, dan osilasi tanpa redaman; penamaan asimtot tegak dan datar dipakai sebatas penanda batas grafik pada Bab 12 dan Bab 18D, sedangkan pelukisan kurva lengkap dibahas di Buku 06.</p>

<details>
<summary><h3>A. Limit tak hingga sebagai pola penyebut yang menuju nol</h3></summary>
<p><strong>Catatan:</strong> Fokusnya pengenalan pola dan notasi, bukan definisi epsilon untuk limit tak hingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatakan limit tak hingga dengan notasi yang tepat dan mengenali peran penyebut yang menuju nol.</p>
<h4>Poin bahasan</h4><p>Makna limit tak hingga; penyebut yang menuju nol; pembilang tetap atau ikut lenyap; pemeriksaan melalui nilai numerik.</p>
<h4>Definisi &amp; notasi</h4><p>Limit f(x) = ∞ saat x mendekati a berarti f(x) melampaui bilangan positif sebesar apa pun jika x cukup dekat ke a; f(x) = −∞ menyatakan nilai yang menurun tanpa batas. Tak hingga bukan bilangan. Untuk pecahan, periksa bahwa penyebut g(x) menuju 0 dan tidak bernilai 0 di sekitar a, lalu tentukan tanda pecahan. Penyebut menuju nol saja belum membuktikan limit tak hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis fungsi sebagai pecahan; hitung limit penyebut; periksa apakah pembilang tetap tak nol atau ikut menuju nol; tentukan tanda pecahan di sekitar titik; lalu uji dengan masukan yang makin dekat. Jika pembilang tak nol dan penyebut menuju nol dengan tanda tetap, nilai dapat membesar tanpa batas. Jika pembilang ikut menuju nol, perlu analisis lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = 1/x² saat x menuju 0, f(0,1) = 100, f(0,01) = 10.000, dan f(0,001) = 1.000.000; karena x² positif pada kedua sisi dan menuju 0, lim x→0 1/x² = ∞. Verifikasi: setiap nilai tabel lebih besar daripada nilai sebelumnya. Untuk −1/x², tanda semua nilai berbalik sehingga limitnya −∞. Latihan: tentukan lim x→2⁺ 1/(x − 2) dan lim x→2⁻ 1/(x − 2).</p>
<h4>Batas Cakupan</h4><p>Fokusnya pengenalan pola dan notasi, bukan definisi epsilon untuk limit tak hingga. Penamaan garis yang didekati kurva tidak dibahas di sini dan dituntaskan di Buku 06 Bab 8.</p>
<h4>Keterkaitan</h4><p>Penyebut yang lenyap berkaitan dengan bentuk limit pada Bab 5 buku ini, sedangkan pengecualian nilai dari domain dibahas di Buku 01 Bab 7. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 &amp; §2.6 limit tak hingga dan asimtot; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 &amp; §4.6 limit tak hingga dan perilaku di tak hingga.</p>
</details>

<details>
<summary><h3>B. Tanda pada tiap sisi dan keharusan memisahkan arah</h3></summary>
<p><strong>Catatan:</strong> Pembahasan berhenti setelah kedua limit satu sisi dinyatakan dengan benar, tanpa mengembangkan kasus titik ujung domain yang hanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan perilaku tak hingga dari kiri dan kanan secara terpisah karena kedua sisi dapat menghasilkan tanda berbeda.</p>
<h4>Poin bahasan</h4><p>Limit satu sisi; tanda penyebut pada tiap sisi; perilaku dua sisi yang berbeda; perilaku dua sisi yang sama.</p>
<h4>Definisi &amp; notasi</h4><p>Limit satu sisi menyatakan perilaku fungsi saat x mendekati a hanya dari satu arah. Notasi x→a⁺ menyatakan pendekatan dari kanan, sedangkan x→a⁻ menyatakan pendekatan dari kiri. Tanda limit ditentukan oleh tanda seluruh pecahan pada sisi yang diperiksa; kedua arah ditulis sebagai pernyataan terpisah bila perilakunya berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan arah kanan dan kiri; tentukan tanda penyebut dan pembilang pada masing-masing sisi; gabungkan tandanya untuk memperoleh ∞ atau −∞; kemudian periksa dengan nilai uji yang mendekati titik dari arah tersebut. Jangan simpulkan limit dua sisi hanya dari satu sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = 1/x, dari kanan f(0,1) = 10 dan f(0,01) = 100, sehingga lim x→0⁺ 1/x = ∞. Dari kiri f(−0,1) = −10 dan f(−0,01) = −100, sehingga lim x→0⁻ 1/x = −∞. Verifikasi tanda mengikuti tanda x pada tiap sisi, maka limit dua sisi tidak ada. Sebagai pembanding, 1/x² bernilai positif pada kedua sisi dan membesar tanpa batas. Latihan: tentukan lim x→0⁻ 1/x² dan lim x→∞ 1/x².</p>
<h4>Batas Cakupan</h4><p>Pembahasan berhenti setelah kedua limit satu sisi dinyatakan dengan benar, tanpa mengembangkan kasus titik ujung domain yang hanya memiliki satu arah pendekatan. Nilai mutlak sebagai ukuran jarak dijelaskan di Buku 01 Bab 2.</p>
<h4>Keterkaitan</h4><p>Pemisahan arah memakai pengertian limit satu sisi dari Bab 3 buku ini; selisih nilai sebagai jarak pada garis bilangan dibahas di Buku 01 Bab 2. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 &amp; §2.6 limit tak hingga dan asimtot; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 &amp; §4.6 limit tak hingga dan perilaku di tak hingga.</p>
</details>

<details>
<summary><h3>C. Limit di tak hingga melalui pembagian suku dominan</h3></summary>
<p><strong>Catatan:</strong> Teknik ini digunakan sampai diperoleh bilangan hingga atau perilaku tak hingga; pembuktian bahwa selisih fungsi dan limit menuju.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung nilai yang didekati fungsi saat masukannya membesar tanpa batas dengan membagi setiap suku oleh pangkat tertinggi penyebut.</p>
<h4>Poin bahasan</h4><p>Limit masukan di tak hingga; pembagian oleh suku dominan; hasil menurut derajat pembilang dan penyebut.</p>
<h4>Definisi &amp; notasi</h4><p>Suku dominan polinomial adalah suku dengan derajat tertinggi. Limit saat x→∞ menyatakan nilai yang didekati fungsi ketika x membesar tanpa batas, bukan nilai fungsi saat masukan bernilai tak hingga. Untuk fungsi rasional, perbandingan derajat menentukan apakah hasilnya nol, hasil bagi koefisien dominan, atau perilaku tak hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan derajat pembilang dan penyebut; bagi setiap suku pembilang dan penyebut dengan pangkat tertinggi penyebut; suku berpangkat negatif menuju 0 saat x→∞. Jika derajat pembilang lebih kecil, limitnya 0; jika sama, limitnya hasil bagi koefisien dominan; jika derajat pembilang lebih besar, nilai umumnya tidak memiliki limit hingga dan tanda perlu diperiksa.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = (3x² + 2x)/(x² − 5). Membagi semua suku dengan x² menghasilkan (3 + 2/x)/(1 − 5/x²), sehingga lim x→∞ f(x) = 3. Verifikasi: f(10) = 320/95 ≈ 3,368421; f(100) = 30.200/9.995 ≈ 3,021511; f(1.000) = 3.002.000/999.995 ≈ 3,002015. Nilai-nilai tersebut mendekati 3. Latihan: tentukan limit saat x→∞ untuk (x + 1)/(x² − 1), lalu bandingkan derajat pembilang dan penyebut.</p>
<h4>Batas Cakupan</h4><p>Teknik ini digunakan sampai diperoleh bilangan hingga atau perilaku tak hingga; pembuktian bahwa selisih fungsi dan limit menuju nol tidak dibahas. Penamaan garis yang didekati kurva dituntaskan di Buku 06 Bab 6.</p>
<h4>Keterkaitan</h4><p>Pola penyebut yang lenyap berkaitan dengan Subbab A, sedangkan perilaku ujung kurva berdasarkan suku berderajat tertinggi dibahas di Buku 01 Bab 20. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 &amp; §2.6 limit tak hingga dan asimtot; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 &amp; §4.6 limit tak hingga dan perilaku di tak hingga.</p>
</details>

<details>
<summary><h3>D. Bentuk tak hingga selisih akar yang menuntut perkalian sekawan</h3></summary>
<p><strong>Catatan:</strong> Contoh berfokus pada limit yang menjadi bilangan hingga setelah rasionalisasi; bentuk tak tentu lain tidak dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung limit selisih dua suku yang masing-masing membesar tanpa batas dengan mengubah bentuknya menggunakan sekawan.</p>
<h4>Poin bahasan</h4><p>Bentuk selisih akar; sekawan dan selisih kuadrat; penyederhanaan pecahan; penerapan pembagian suku dominan.</p>
<h4>Definisi &amp; notasi</h4><p>Sekawan √(x² + x) − x adalah √(x² + x) + x. Hasil kali kedua bentuk itu menghilangkan akar: (x² + x) − x² = x. Karena itu, untuk x positif, √(x² + x) − x dapat ditulis sebagai x/(√(x² + x) + x). Bentuk tak tentu ∞ − ∞ tidak dapat dihitung dengan mengurangkan dua tak hingga secara langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan dan bagi bentuk selisih dengan sekawannya; sederhanakan hasil kali akar menggunakan selisih kuadrat; bagi pembilang dan penyebut pecahan yang tersisa dengan pangkat dominan; hitung limit suku-suku yang menuju nol; lalu simpulkan nilai limit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x→∞, √(x² + x) − x = x/(√(x² + x) + x). Membagi pembilang dan penyebut dengan x menghasilkan 1/(√(1 + 1/x) + 1), sehingga limitnya 1/2. Verifikasi: pada x = 10 nilainya √110 − 10 ≈ 0,488088; pada x = 100 nilainya √10.100 − 100 ≈ 0,498756; pada x = 1.000 nilainya √1.001.000 − 1.000 ≈ 0,499875. Ketiganya mendekati 0,5. Latihan: hitung lim x→∞ (√(x² + 4x) − x) dengan mengalikan bentuk sekawan dan periksa nilainya pada x = 100.</p>
<h4>Batas Cakupan</h4><p>Contoh berfokus pada limit yang menjadi bilangan hingga setelah rasionalisasi; bentuk tak tentu lain tidak dibahas. Faktorisasi dan rasionalisasi diterima sebagai prasyarat dari Buku 01 Bab 6 dan Bab 4.</p>
<h4>Keterkaitan</h4><p>Rasionalisasi dengan sekawan berkaitan dengan teknik Bab 5 buku ini, sedangkan pola selisih kuadrat dijelaskan di Buku 01 Bab 4. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 &amp; §2.6 limit tak hingga dan asimtot; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 &amp; §4.6 limit tak hingga dan perilaku di tak hingga.</p>
</details>

<details>
<summary><h3>E. Kasus batas: kosinus satu per x tanpa redaman di titik nol</h3></summary>
<p><strong>Catatan:</strong> Penolakan limit cukup ditunjukkan melalui dua kelompok masukan dengan nilai berbeda; fungsi osilasi lain tidak dibahas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa fungsi dapat berosilasi tanpa mendekati satu nilai saat masukannya mendekati titik tertentu.</p>
<h4>Poin bahasan</h4><p>Kosinus dengan argumen membesar; dua kelompok masukan; bukti limit tidak ada; perbedaan osilasi tanpa redaman dan osilasi teredam.</p>
<h4>Definisi &amp; notasi</h4><p>Osilasi tanpa redaman terjadi ketika nilai fungsi terus berayun tanpa amplitudo menuju nol. Untuk f(x) = cos(1/x), x ≠ 0, nilai fungsi terus berosilasi saat x→0. Limit tidak ada jika ditemukan dua kelompok masukan yang menuju titik sama, tetapi nilai fungsinya menuju nilai berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih masukan agar 1/x menjadi 2πn atau π + 2πn; bentuk dua barisan masukan yang menuju 0; hitung nilai kosinus pada tiap barisan. Jika satu barisan memberi 1 dan yang lain memberi −1, limit tidak ada karena kedua perilaku tidak menuju nilai yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil xₙ = 1/(2πn); saat n membesar, xₙ→0 dan cos(1/xₙ) = 1. Ambil yₙ = 1/(π + 2πn); yₙ→0, tetapi cos(1/yₙ) = −1. Verifikasi: kedua penyebut membesar tanpa batas sehingga kedua masukan menuju 0, sementara nilai fungsi tetap berbeda; maka lim x→0 cos(1/x) tidak ada. Misalnya, untuk n = 1, kedua masukan sekitar 0,159155 dan 0,106103, dengan nilai fungsi 1 dan −1. Latihan: jelaskan mengapa lim x→0 1/x bukan limit bernilai ∞ dua sisi.</p>
<h4>Batas Cakupan</h4><p>Penolakan limit cukup ditunjukkan melalui dua kelompok masukan dengan nilai berbeda; fungsi osilasi lain tidak dibahas. Periodisitas kosinus dan sudut istimewa diterima sebagai prasyarat dari Buku 01 Bab 14 dan Bab 15.</p>
<h4>Keterkaitan</h4><p>Osilasi teredam sebagai pembanding dibahas melalui teorema penjepit pada Bab 6 buku ini. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2 &amp; §2.6 limit tak hingga dan asimtot; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2 &amp; §4.6 limit tak hingga dan perilaku di tak hingga.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Kekontinuan hasil operasi dan fungsi elementer</h2></summary>
<p><strong>Catatan:</strong> Kekontinuan diturunkan melalui operasi dan komposisi untuk menentukan domain kekontinuan fungsi elementer, sedangkan kekontinuan seragam dibahas pada Bab 16.</p>

<details>
<summary><h3>A. Kekontinuan jumlah dan hasil kali dari fungsi-fungsi kontinu</h3></summary>
<p><strong>Catatan:</strong> Sifat penularan digunakan tanpa pembuktian epsilon-delta; kekontinuan penyusun harus diketahui terlebih dahulu dan kesimpulan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kekontinuan jumlah dan hasil kali dari kekontinuan fungsi penyusunnya tanpa menguji definisi setiap kali.</p>
<h4>Poin bahasan</h4><p>Sifat penularan pada jumlah; sifat penularan pada hasil kali; penerapan pada polinomial dan syarat kekontinuan tiap penyusun.</p>
<h4>Definisi &amp; notasi</h4><p>Jika f dan g kontinu di a, maka f + g dan fg juga kontinu di a. Notasinya, (f + g)(x) = f(x) + g(x) dan (fg)(x) = f(x)g(x). Polinomial tersusun dari fungsi identitas dan konstanta melalui penjumlahan serta perkalian.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi fungsi penyusun; pastikan setiap penyusun kontinu pada titik yang diperiksa; gunakan sifat penularan untuk menyimpulkan jumlah atau hasil kalinya kontinu. Untuk polinomial, terapkan langkah tersebut berulang pada fungsi identitas dan konstanta.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil f(x) = x² dan g(x) = 3x + 1. Keduanya kontinu di seluruh bilangan real. Pada x = 2, f(2) = 4 dan g(2) = 7, sehingga (f + g)(2) = 4 + 7 = 11 dan (fg)(2) = 4 × 7 = 28; hasil ini sesuai langsung dengan substitusi ke rumus. Karena setiap polinomial terbentuk dari fungsi kontinu melalui jumlah dan perkalian, setiap polinomial kontinu di seluruh bilangan real. Latihan: tentukan selang kekontinuan f(x) = (x + 1)/(x² − 4).</p>
<h4>Batas Cakupan</h4><p>Sifat penularan digunakan tanpa pembuktian epsilon-delta; kekontinuan penyusun harus diketahui terlebih dahulu dan kesimpulan berlaku pada titik yang diperiksa.</p>
<h4>Keterkaitan</h4><p>Hukum aljabar limit mendasari penularan kekontinuan melalui operasi, sedangkan domain irisan untuk jumlah dan hasil kali menentukan tempat operasi terdefinisi. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan hasil operasi dan fungsi elementer; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 kekontinuan fungsi gabungan.</p>
</details>

<details>
<summary><h3>B. Kekontinuan hasil bagi dan syarat penyebut tidak lenyap</h3></summary>
<p><strong>Catatan:</strong> Penentuan domain kekontinuan dibatasi pada pengecualian titik yang membuat penyebut nol; jenis kecacatan pada titik tersebut tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kekontinuan hasil bagi dengan memperhatikan titik tempat penyebut bernilai nol.</p>
<h4>Poin bahasan</h4><p>Syarat kekontinuan hasil bagi; penentuan titik yang dikecualikan; domain kekontinuan fungsi rasional.</p>
<h4>Definisi &amp; notasi</h4><p>Jika f dan g kontinu di a serta g(a) ≠ 0, maka f/g kontinu di a. Fungsi rasional adalah hasil bagi dua polinomial; domain kekontinuannya terdiri dari titik-titik dengan penyebut tak nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis fungsi sebagai hasil bagi fungsi kontinu; selesaikan g(x) = 0 untuk menemukan titik terlarang; keluarkan titik tersebut dari domain, lalu nyatakan selang atau gabungan selang yang tersisa sebagai domain kekontinuan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = (x² + 1)/(x − 3), pembilang dan penyebut adalah polinomial kontinu, tetapi penyebut nol saat x = 3. Jadi f kontinu pada (−∞; 3) ∪ (3; ∞). Verifikasi: f(2) = (4 + 1)/(2 − 3) = −5 dan f(4) = (16 + 1)/(4 − 3) = 17; pada x = 3, penyebut bernilai 0 dan pembilang bernilai 10, sehingga fungsi tidak terdefinisi. Latihan: tentukan selang kekontinuan f(x) = √(x − 3).</p>
<h4>Batas Cakupan</h4><p>Penentuan domain kekontinuan dibatasi pada pengecualian titik yang membuat penyebut nol; jenis kecacatan pada titik tersebut tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Syarat hasil bagi melengkapi tiga syarat kekontinuan di suatu titik, sementara domain pecahan ditentukan dengan memastikan penyebut tidak nol. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan hasil operasi dan fungsi elementer; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 kekontinuan fungsi gabungan.</p>
</details>

<details>
<summary><h3>C. Kekontinuan komposisi dan batasnya pada fungsi luar</h3></summary>
<p><strong>Catatan:</strong> Sifat komposisi digunakan tanpa pembuktian umum epsilon-delta; domain fungsi luar tetap harus memuat nilai keluaran fungsi dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kekontinuan fungsi dalam dan fungsi luar untuk menyimpulkan kekontinuan komposisi, dengan menguji fungsi luar pada nilai keluaran fungsi dalam.</p>
<h4>Poin bahasan</h4><p>Sifat kekontinuan komposisi; nilai perantara fungsi dalam; syarat kekontinuan fungsi luar dan domain komposisi.</p>
<h4>Definisi &amp; notasi</h4><p>Komposisi ditulis (f ∘ g)(x) = f(g(x)), dengan g sebagai fungsi dalam dan f sebagai fungsi luar. Jika g kontinu di a dan f kontinu di g(a), maka f ∘ g kontinu di a. Syarat pada f diperiksa di g(a), bukan otomatis di a.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi fungsi dalam dan luar; pastikan fungsi dalam kontinu di a; hitung L = g(a); pastikan fungsi luar kontinu di L dan terdefinisi pada keluaran fungsi dalam; jika semua syarat terpenuhi, simpulkan komposisi kontinu di a.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk h(x) = √(x² + 1), fungsi dalam g(x) = x² + 1 kontinu untuk semua x dan fungsi luar f(u) = √u kontinu untuk u &gt; 0. Karena g(x) ≥ 1, komposisi terdefinisi dan kontinu untuk semua bilangan real. Verifikasi: h(0) = √1 = 1 dan h(3) = √10 ≈ 3,1623, sesuai substitusi ke rumus. Latihan: tentukan selang kekontinuan f(x) = ln(x − 1).</p>
<h4>Batas Cakupan</h4><p>Sifat komposisi digunakan tanpa pembuktian umum epsilon-delta; domain fungsi luar tetap harus memuat nilai keluaran fungsi dalam yang digunakan.</p>
<h4>Keterkaitan</h4><p>Syarat pada fungsi luar sejalan dengan hukum kekontinuan fungsi gabungan, dan menjadi prasyarat penting saat komposisi digunakan dalam aturan rantai. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan hasil operasi dan fungsi elementer; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 kekontinuan fungsi gabungan.</p>
</details>

<details>
<summary><h3>D. Domain kekontinuan keluarga fungsi elementer</h3></summary>
<p><strong>Catatan:</strong> Domain ditentukan dari syarat fungsi dasar dan operasi, tanpa menurunkan kekontinuan fungsi trigonometri dari definisinya atau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan domain kekontinuan fungsi elementer majemuk dari domain fungsi dasar dan syarat operasi yang digunakan.</p>
<h4>Poin bahasan</h4><p>Domain kekontinuan fungsi dasar; irisan domain penyusun; syarat akar, logaritma, dan penyebut; kekontinuan satu sisi di ujung domain.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi elementer dibentuk dari fungsi polinomial, rasional, akar, eksponensial, logaritma, dan trigonometri melalui sejumlah hingga operasi. Domain kekontinuan adalah himpunan titik tempat fungsi terdefinisi dan kontinu. Untuk akar kuadrat, radikannya harus memenuhi x ≥ 0; di ujung domain, kekontinuan dinilai dari sisi yang termasuk domain.</p>
<h4>Rumus &amp; prosedur</h4><p>Uraikan fungsi menjadi fungsi dasar; tentukan domain masing-masing; ambil irisan domain; keluarkan titik yang membuat penyebut nol atau melanggar syarat akar dan logaritma; periksa ujung domain dengan kekontinuan satu sisi, lalu nyatakan hasilnya sebagai selang atau gabungan selang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = √(4 − x²), syarat radikan adalah 4 − x² ≥ 0, setara dengan x² ≤ 4 dan −2 ≤ x ≤ 2. Fungsi kontinu pada [−2; 2]. Verifikasi: f(0) = √4 = 2, sedangkan f(−2) = f(2) = √0 = 0; pada x = 2,1 radikannya 4 − 4,41 = −0,41, sehingga fungsi tidak terdefinisi. Latihan: tentukan selang kekontinuan f(x) = √(x + 2)/(x − 1).</p>
<h4>Batas Cakupan</h4><p>Domain ditentukan dari syarat fungsi dasar dan operasi, tanpa menurunkan kekontinuan fungsi trigonometri dari definisinya atau mengembangkan sifat fungsi eksponensial dan logaritma.</p>
<h4>Keterkaitan</h4><p>Domain fungsi majemuk diperoleh dengan menggabungkan syarat fungsi penyusunnya; khususnya, penyebut harus tak nol dan radikan akar kuadrat harus tak negatif. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan hasil operasi dan fungsi elementer; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 kekontinuan fungsi gabungan.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi rasional di titik penyebutnya lenyap</h3></summary>
<p><strong>Catatan:</strong> Pembedaan didasarkan pada nilai pembilang dan penyebut serta perilaku limit; analisis grafik dan penamaan asimtot tidak dibahas di.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan lubang yang dapat dihapus dari perilaku tanpa batas pada titik tempat penyebut fungsi rasional lenyap.</p>
<h4>Poin bahasan</h4><p>Nilai pembilang di titik terlarang; pembatalan faktor sekutu; limit bentuk sederhana; tanda dan perilaku pada kedua sisi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika pembilang dan penyebut sama-sama nol, faktor sekutu mungkin dapat dibatalkan dan limitnya dapat bernilai hingga, meskipun fungsi asal tetap tidak terdefinisi di titik itu. Jika hanya penyebut yang nol, fungsi dapat membesar tanpa batas. Titik lubang dinyatakan (a, L), dengan L nilai limit bentuk sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan titik terlarang ke pembilang dan penyebut; jika keduanya nol, faktorkan dan sederhanakan tanpa mengubah domain fungsi asal; hitung limit bentuk sederhana. Jika hanya penyebut yang nol, periksa tanda dari kedua sisi untuk menentukan perilaku menuju ∞ atau −∞.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = (x² + x − 6)/(x − 2), di x = 2 pembilang dan penyebut sama-sama nol. Faktorkan x² + x − 6 = (x − 2)(x + 3), sehingga f(x) = x + 3 untuk x ≠ 2 dan limitnya saat x mendekati 2 adalah 5. Verifikasi: f(2,1) = (4,41 + 2,1 − 6)/0,1 = 5,1 dan f(1,9) = (3,61 + 1,9 − 6)/(−0,1) = 4,9; kedua nilai mendekati 5, tetapi f(2) tetap tidak terdefinisi. Latihan: jelaskan mengapa f(x) = √(x² − 1) tidak terdefinisi untuk −1 &lt; x &lt; 1.</p>
<h4>Batas Cakupan</h4><p>Pembedaan didasarkan pada nilai pembilang dan penyebut serta perilaku limit; analisis grafik dan penamaan asimtot tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Kasus ini memperjelas bahwa titik yang dikeluarkan dari domain hasil bagi dapat memiliki jenis perilaku berbeda; pembatalan faktor tidak mengembalikan titik tersebut ke domain fungsi asal. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.5 kekontinuan hasil operasi dan fungsi elementer; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.4 kekontinuan fungsi gabungan.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Kriteria keberadaan limit melalui kemonotonan</h2></summary>
<p><strong>Catatan:</strong> Fungsi monoton yang terbatas memiliki limit satu sisi, tetapi kemonotonan tanpa keterbatasan tidak memberi jaminan; bab ini menggunakan kriteria tersebut tanpa mengembangkan teori kekonvergenan atau uji deret.</p>

<details>
<summary><h3>A. Fungsi naik dan turun pada selang sebagai keteraturan nilai</h3></summary>
<p><strong>Catatan:</strong> Kemonotonan ditentukan melalui tanda selisih nilai, bukan turunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah fungsi naik atau turun pada suatu selang dengan membandingkan nilainya di setiap pasangan titik, tanpa bergantung pada grafik.</p>
<h4>Poin bahasan</h4><p>Syarat naik dan turun untuk dua titik sembarang; selang tempat syarat diuji; tanda selisih nilai; prosedur untuk menetapkan kemonotonan.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi naik pada selang jika setiap a dan b di selang itu dengan a &lt; b memenuhi f(a) ≤ f(b); fungsi turun jika f(a) ≥ f(b). Fungsi monoton memenuhi salah satu syarat tersebut untuk semua pasangan titik. Selang tertutup ditulis [p; q], sedangkan selang terbuka ditulis (p; q).</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil a dan b sembarang dalam selang dengan a &lt; b, lalu sederhanakan f(b) − f(a). Jika hasilnya selalu ≥ 0, fungsi naik; jika selalu ≤ 0, fungsi turun. Pastikan tanda berlaku untuk setiap pasangan sebelum menyimpulkan kemonotonan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x³, ambil a = −1 dan b = 2. Diperoleh f(a) = −1 dan f(b) = 8, sehingga f(a) ≤ f(b); ini memeriksa satu pasangan, sedangkan pembuktian bahwa fungsi naik memerlukan semua pasangan: f(b) − f(a) = b³ − a³ = (b − a)(b² + ab + a²) ≥ 0 untuk a &lt; b. Latihan: tunjukkan bahwa f(x) = 1 − 1/x naik dan terbatas pada [1; ∞), lalu tentukan limitnya saat x → ∞.</p>
<h4>Batas Cakupan</h4><p>Kemonotonan ditentukan melalui tanda selisih nilai, bukan turunan. Arah perubahan tidak dengan sendirinya memberikan nilai limit; penggunaan turunan untuk menguji tanda selisih berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Bab ini menggunakan konsep limit satu sisi yang telah diperkenalkan sebelumnya dan melengkapi pembacaan arah perubahan nilai pada grafik. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 teorema konvergensi monoton; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>B. Jaminan keberadaan limit satu sisi pada fungsi monoton terbatas</h3></summary>
<p><strong>Catatan:</strong> Kriteria digunakan sebagai teorema untuk menjamin keberadaan limit satu sisi; pembuktian berdasarkan kelengkapan bilangan real dan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bahwa fungsi monoton dan terbatas memiliki limit kiri serta limit kanan di setiap titik yang sesuai, meskipun nilai limitnya belum tentu mudah dituliskan.</p>
<h4>Poin bahasan</h4><p>Kriteria keberadaan limit satu sisi; peran keterbatasan dalam menjamin nilai limit; kemungkinan limit kiri dan kanan berbeda; perbedaan antara keberadaan limit dan penentuan nilainya.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi terbatas jika ada M sehingga |f(x)| ≤ M pada selang yang ditinjau. Limit kiri di c menggambarkan nilai yang didekati saat x mendekati c dari bawah, sedangkan limit kanan menggambarkan nilai yang didekati dari atas. Kriteria menjamin keberadaan kedua limit satu sisi pada titik dalam selang, bukan kesamaan keduanya.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan fungsi monoton dan terbatas pada selang yang memuat titik c. Periksa nilai fungsi di kiri dan kanan c; batas atas terkecil atau batas bawah terbesar dari nilai-nilai tersebut menentukan limit sisi yang bersangkutan. Dengan kedua syarat terpenuhi, limit kiri dan limit kanan ada, tetapi dapat berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil f(x) = floor(x)/2 pada [0; 4]. Fungsi ini naik dan memenuhi 0 ≤ f(x) ≤ 2. Di c = 2, untuk 1 ≤ x &lt; 2 berlaku f(x) = 0,5, sehingga limit kiri 0,5; untuk 2 ≤ x &lt; 3 berlaku f(x) = 1, sehingga limit kanan 1. Verifikasi keterbatasannya: 0 ≤ floor(x)/2 ≤ 2 pada selang tersebut. Latihan: tunjukkan bahwa f(x) = 2 + 1/x² turun dan terbatas di bawah pada [1; ∞), lalu tentukan batas bawahnya.</p>
<h4>Batas Cakupan</h4><p>Kriteria digunakan sebagai teorema untuk menjamin keberadaan limit satu sisi; pembuktian berdasarkan kelengkapan bilangan real dan penentuan angka limit yang lebih rumit tidak dikembangkan di sini.</p>
<h4>Keterkaitan</h4><p>Jika limit kiri dan kanan berbeda, fungsi mengalami loncatan dan limit dua sisi tidak ada. Kriteria ini menghubungkan keterbatasan dengan keberadaan limit, tanpa menyamakan limit satu sisi. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 teorema konvergensi monoton; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>C. Batas atas dan batas bawah sebagai syarat yang tidak boleh dilewatkan</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan keterbatasan berhenti setelah batas atas dan batas bawah ditemukan, atau setelah diperlihatkan bahwa batas semacam itu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan keterbatasan diperiksa terpisah dari kemonotonan, sebab fungsi monoton belum tentu terbatas dan kedua syarat diperlukan untuk memakai kriteria keberadaan limit.</p>
<h4>Poin bahasan</h4><p>Arti batas atas dan batas bawah; fungsi monoton yang tidak terbatas; fungsi terbatas yang tidak monoton; pemeriksaan syarat pada selang yang sama.</p>
<h4>Definisi &amp; notasi</h4><p>M adalah batas atas jika f(x) ≤ M untuk semua x dalam selang; m adalah batas bawah jika m ≤ f(x) untuk semua x. Fungsi terbatas jika ada kedua bilangan tersebut, sehingga m ≤ f(x) ≤ M. Tidak memiliki batas atas berarti untuk setiap M terdapat x dengan f(x) &gt; M.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan selang yang diperiksa. Uji calon batas atas M dengan memeriksa f(x) ≤ M untuk setiap x; uji calon batas bawah m dengan memeriksa m ≤ f(x) untuk setiap x. Jika salah satu syarat gagal, fungsi tidak terbatas pada selang itu dan kriteria fungsi monoton terbatas tidak dapat digunakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk g(x) = tan x pada [0; π/2), fungsi naik dan terbatas di bawah oleh 0, tetapi tidak memiliki batas atas hingga. Untuk M = 10, pilih x = 1,48 &lt; π/2 ≈ 1,5708; maka tan(1,48) ≈ 10,98 &gt; 10. Latihan: tentukan limit f(x) = 3 − 2/x saat x → ∞ pada [1; ∞) dengan memeriksa kemonotonan dan keterbatasannya.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan keterbatasan berhenti setelah batas atas dan batas bawah ditemukan, atau setelah diperlihatkan bahwa batas semacam itu tidak ada. Kesimpulan selalu terkait dengan selang yang dinyatakan; fungsi yang sama dapat terbatas pada satu selang dan tidak terbatas pada selang lain.</p>
<h4>Keterkaitan</h4><p>Keterbatasan perlu diperiksa sebelum memakai teorema limit fungsi monoton. Contoh tan x memperlihatkan bahwa nilai dapat melampaui setiap calon batas saat x mendekati π/2 dari kiri. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 teorema konvergensi monoton; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>D. Kegagalan kriteria ketika kemonotonan atau keterbatasan hilang</h3></summary>
<p><strong>Catatan:</strong> Contoh nilai digunakan untuk mengenali syarat yang gagal, bukan untuk membuktikan bahwa limit tidak ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kegagalan suatu kriteria dari ketiadaan limit: jika salah satu syarat gagal, teorema tidak memberi jaminan, tetapi limit mungkin tetap ada.</p>
<h4>Poin bahasan</h4><p>Fungsi terbatas yang tidak monoton; fungsi monoton yang tidak terbatas; makna kegagalan syarat; perlunya memakai cara lain untuk menyelidiki limit.</p>
<h4>Definisi &amp; notasi</h4><p>Kriteria gagal berlaku jika fungsi tidak monoton atau tidak terbatas pada selang yang ditinjau. Keadaan tersebut hanya meniadakan jaminan dari kriteria, bukan menyatakan bahwa limit tidak ada. Nilai yang tidak terbatas dapat dikenali dengan menunjukkan bahwa untuk setiap M &gt; 0 ada x sehingga |f(x)| &gt; M.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kemonotonan untuk semua pasangan titik, lalu periksa keterbatasan dengan mencari M yang memenuhi |f(x)| ≤ M. Jika salah satu syarat gagal, nyatakan bahwa kriteria tidak berlaku. Selanjutnya, selidiki perilaku fungsi di dekat titik tujuan menggunakan definisi limit atau teknik lain yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = x² pada [−1; 1] terbatas karena 0 ≤ x² ≤ 1, tetapi tidak monoton pada seluruh selang: f(−0,5) = 0,25, f(0) = 0, dan f(0,5) = 0,25. Meski kriteria gagal, limit f(x) saat x menuju 0 tetap 0, sebab |x² − 0| = |x|² menuju 0. Verifikasi keterbatasan: nilai terkecil 0 dan terbesar 1. Latihan: tunjukkan bahwa f(x) = x/(x + 1) naik dan terbatas di atas oleh 1 pada [0; ∞), lalu bandingkan dengan g(x) = |x| pada [−1; 1].</p>
<h4>Batas Cakupan</h4><p>Contoh nilai digunakan untuk mengenali syarat yang gagal, bukan untuk membuktikan bahwa limit tidak ada. Kesimpulan tentang limit harus didukung metode lain; kegagalan kriteria ini sendiri tidak cukup untuk menyatakan limit tiada.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini membantu memilih metode: gunakan kriteria hanya setelah kedua syarat diverifikasi, dan gunakan definisi limit bila kriteria tidak berlaku. Fungsi terbatas tetapi tidak monoton dapat tetap memiliki limit. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 teorema konvergensi monoton; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi lantai dengan loncatan sebanyak bilangan bulat</h3></summary>
<p><strong>Catatan:</strong> Perhitungan titik loncat menunjukkan nilai kedua limit satu sisi, tetapi tidak menggantikan teorema umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan kriteria pada fungsi lantai yang memiliki banyak titik loncat, untuk melihat bahwa fungsi monoton terbatas tetap mempunyai limit satu sisi di setiap titik yang sesuai.</p>
<h4>Poin bahasan</h4><p>Nilai fungsi lantai pada [0; 5]; titik loncat bilangan bulat; limit kiri dan kanan pada tiap loncatan; keterbatasan pada selang; keberadaan limit satu sisi meskipun fungsi tidak kontinu.</p>
<h4>Definisi &amp; notasi</h4><p>floor(x) adalah bilangan bulat terbesar yang tidak melebihi x. Pada [0; 5], fungsi ini naik dan memenuhi 0 ≤ floor(x) ≤ 5. Untuk setiap c = 1, 2, 3, 4, 5, limit kirinya c − 1 dan limit kanannya c; dengan demikian, selisih limit kanan dan kiri adalah 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Daftarkan titik bulat dalam selang. Di setiap c, tentukan nilai floor(x) untuk x sedikit di bawah c dan sedikit di atas c. Hasilnya masing-masing c − 1 dan c. Periksa juga batas bawah 0 dan batas atas 5; kemonotonan serta keterbatasan menjamin adanya limit satu sisi di seluruh titik yang memenuhi syarat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk floor(x) di c = 3, jika 2 ≤ x &lt; 3, floor(x) = 2, sehingga limit kiri 2; jika 3 ≤ x &lt; 4, floor(x) = 3, sehingga limit kanan 3. Nilai fungsi di c = 3 adalah 3, dan besar loncatan 3 − 2 = 1. Verifikasi keterbatasan pada [0; 5]: 0 ≤ floor(x) ≤ 5. Latihan: jelaskan mengapa kemonotonan saja tidak cukup menjamin adanya limit hingga tanpa keterbatasan.</p>
<h4>Batas Cakupan</h4><p>Perhitungan titik loncat menunjukkan nilai kedua limit satu sisi, tetapi tidak menggantikan teorema umum. Fungsi lantai diperlakukan berdasarkan definisinya; representasi sebagai fungsi sepotong dan pembuktian umum sifatnya tidak dikembangkan di sini.</p>
<h4>Keterkaitan</h4><p>Fungsi lantai memperlihatkan bahwa banyaknya titik loncat tidak menghalangi keberadaan limit satu sisi. Pada tiap loncatan, limit kiri dan kanan ada tetapi berbeda, sehingga limit dua sisi tidak ada di titik tersebut. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 teorema konvergensi monoton; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Bentuk berulang, bersarang, dan rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menemukan dan menguji calon limit akar bersarang, pecahan bersusun, dan relasi berulang melalui titik tetap, pengulangan berhingga, selang penjagaan, dan kemonotonan, tanpa membuktikan teorema umum kekonvergenan relasi berulang.</p>

<details>
<summary><h3>A. Mengenal bentuk yang mendefinisikan dirinya sendiri</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membatasi diri pada pengenalan bentuk, penulisan aturan, dan hitungan hingga tingkat terhingga; belum diputuskan apakah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali bentuk yang memuat salinan dirinya sendiri dan menafsirkannya sebagai aturan pengulangan yang dapat dihitung bertahap, bukan sebagai ungkapan tak berhingga yang langsung selesai.</p>
<h4>Poin bahasan</h4><p>Tiga wujud utama ialah akar bersarang, pecahan bersusun, dan relasi berulang ordo pertama; masing-masing dapat dinyatakan sebagai aturan untuk menghasilkan suku berikutnya; bentuk dengan tingkat terhingga memberikan hampiran yang dapat dibandingkan saat satu tingkat ditambahkan.</p>
<h4>Definisi &amp; notasi</h4><p>Akar bersarang memuat akar yang bentuknya serupa, pecahan bersusun memiliki penyebut yang memuat pecahan serupa, sedangkan relasi berulang ordo pertama menentukan setiap suku dari satu suku sebelumnya. Contohnya, √(2 + √2) memiliki dua tingkat dan aturan terkaitnya x berikutnya = √(2 + x); nilai awal diperlukan untuk menghitung suku relasi tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan bentuk hingga sejumlah tingkat tertentu, hitung dari bagian terdalam ke luar, lalu bandingkan hasilnya dengan bentuk yang ditambah satu tingkat. Nyatakan pengulangan sebagai x berikutnya = f(x); nilai yang tidak berubah oleh aturan itu memenuhi x = f(x). Penulisan berhingga memberi hampiran, bukan dengan sendirinya bukti bahwa bentuk tak berhingga memiliki nilai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dengan x₀ = 0 dan xₙ₊₁ = √(2 + xₙ), diperoleh x₁ = √2 = 1,41421356 dan x₂ = √(2 + √2) = 1,84775907; verifikasi langsung menunjukkan x₂² = 2 + x₁ = 3,41421356. Untuk pecahan bersusun, tiga tingkat 1 + 1/(1 + 1/(1 + 1)) = 5/3 = 1,66666667, sedangkan dua tingkat bernilai 3/2 = 1,5. Latihan: hitung tiga suku pertama a₁ = 1, aₙ₊₁ = (aₙ + 2)/2, lalu ajukan dugaan limit.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada pengenalan bentuk, penulisan aturan, dan hitungan hingga tingkat terhingga; belum diputuskan apakah pengulangan konvergen. Bentuk bersarang diperlakukan sebagai singkatan proses berhingga, dan komposisi fungsi yang diulang tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Hampiran berhingga menghubungkan bentuk bersarang dengan pendekatan limit, sedangkan komposisi fungsi berulang menjadi landasan untuk menuliskan aturannya. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 barisan rekursif dan konvergensi; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>B. Titik tetap sebagai calon nilai dan cara mengujinya</h3></summary>
<p><strong>Catatan:</strong> Persamaan diselesaikan, akarnya disaring, dan hasilnya diuji balik, tetapi tidak dibuktikan bahwa relasi berulang menuju akar tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah dugaan nilai bentuk berulang menjadi persamaan titik tetap, menyelesaikannya, lalu menyaring dan memeriksa akar yang sesuai dengan syarat bentuk semula.</p>
<h4>Poin bahasan</h4><p>Titik tetap memenuhi f(x) = x; mengganti bentuk berulang dengan x menghasilkan persamaan calon nilai; syarat tanda dan selang menyingkirkan akar yang tidak mungkin; substitusi balik memeriksa calon yang tersisa; persamaan titik tetap saja tidak membuktikan konvergensi.</p>
<h4>Definisi &amp; notasi</h4><p>Titik tetap aturan f adalah bilangan x yang memenuhi x = f(x). Untuk x = √(2 + x), penguadratan menghasilkan x² = 2 + x, tetapi syarat x ≥ 0 tetap wajib karena akar kuadrat tidak negatif. Calon nilai adalah akar persamaan sebelum syarat bentuk semula diterapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis x = f(x), susun semua suku pada satu ruas, selesaikan persamaan, lalu saring akar memakai syarat tanda dan selang yang mungkin bagi bentuk tersebut. Substitusikan akar yang tersisa ke aturan awal untuk memeriksa bahwa persamaan asal dipenuhi; simpulkan sebagai calon nilai, kecuali konvergensi telah dibuktikan terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari x = √(6 + x), diperoleh x² − x − 6 = 0, yakni (x − 3)(x + 2) = 0; akarnya 3 dan −2, tetapi syarat x ≥ 0 menyisakan 3. Verifikasi: √(6 + 3) = √9 = 3. Untuk x = 1 + 2/x dengan x &gt; 0, diperoleh x² − x − 2 = 0 dan calon positif 2; substitusi memberi 1 + 2/2 = 2. Latihan: tentukan calon limit aₙ₊₁ = √(2aₙ), a₁ = 1, dengan menyaring akar.</p>
<h4>Batas Cakupan</h4><p>Persamaan diselesaikan, akarnya disaring, dan hasilnya diuji balik, tetapi tidak dibuktikan bahwa relasi berulang menuju akar tersebut. Keberadaan atau ketunggalan titik tetap tidak menjamin konvergensi dari setiap nilai awal.</p>
<h4>Keterkaitan</h4><p>Kemonotonan dapat membantu menguji arah gerak suku, sementara teori titik tetap memberi syarat lebih kuat bagi keberadaan dan ketunggalan nilai. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 barisan rekursif dan konvergensi; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>C. Penjagaan nilai melalui selang yang mengecil</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghitung batas galat dari selang yang sudah terbukti memuat nilai sebenarnya; tidak menurunkan laju konvergensi atau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengapit nilai yang dicari dengan selang yang panjangnya mengecil agar ketelitian hampiran dapat dinyatakan dan penghentian pengulangan memiliki dasar terukur.</p>
<h4>Poin bahasan</h4><p>Dua perkiraan berurutan dapat menjadi ujung selang penjagaan bila nilai sebenarnya diketahui berada di antaranya; panjang selang membatasi galat; ketelitian menentukan kapan berhenti; kemonotonan membantu memastikan urutan dan pengecilan selang.</p>
<h4>Definisi &amp; notasi</h4><p>Selang penjagaan [a; b] memuat nilai sebenarnya L bila a ≤ L ≤ b. Panjangnya b − a, dan untuk perkiraan di dalam selang, galat mutlaknya tidak melebihi b − a. Ketelitian empat angka di belakang koma dapat dinyatakan dengan syarat b − a ≤ 0,0001, jika batas itu memang menjamin pembulatan yang diminta.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung suku berurutan, tentukan urutannya dengan memeriksa kemonotonan atau batas yang telah diketahui, lalu bentuk selang yang benar-benar memuat nilai sasaran. Hitung panjang b − a dan bandingkan dengan toleransi. Hentikan hanya jika syarat ketelitian terpenuhi; dua suku berurutan saja tidak otomatis mengapit limit.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x₀ = 1 dan xₙ₊₁ = (xₙ + 3)/2, suku awalnya x₁ = 2, x₂ = 2,5, x₃ = 2,75, dan x₄ = 2,875. Karena suku-suku meningkat dan tetap di bawah 3, nilai tetap 3 memberi selang [2,875; 3] dengan panjang 3 − 2,875 = 0,125. Langkah berikutnya x₅ = 2,9375 memberi selang [2,9375; 3] sepanjang 0,0625; perhitungan selisih memverifikasi bahwa selang kedua setengah panjang selang pertama. Latihan: cari calon limit aₙ₊₁ = 1 + 1/aₙ, a₁ = 1, lalu tentukan syarat selang untuk toleransi 0,001.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menghitung batas galat dari selang yang sudah terbukti memuat nilai sebenarnya; tidak menurunkan laju konvergensi atau membuktikan bahwa setiap pilihan suku membentuk selang sah. Keberadaan nilai di dalam selang memerlukan pembenaran tersendiri.</p>
<h4>Keterkaitan</h4><p>Kemonotonan membantu membuktikan arah pendekatan, sedangkan definisi konvergensi menjelaskan mengapa selang yang makin kecil dapat memberi ketelitian. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 barisan rekursif dan konvergensi; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>D. Siklus dan pelarian nilai sebagai dua bentuk kegagalan</h3></summary>
<p><strong>Catatan:</strong> Pola terhingga digunakan untuk mengenali kemungkinan siklus atau pelarian, tetapi tidak menggantikan pembuktian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan pengulangan yang berputar dalam siklus dari pengulangan yang nilainya tak terbatas, serta menghindari penyebutan keduanya sebagai konvergensi menuju satu bilangan.</p>
<h4>Poin bahasan</h4><p>Siklus mengulang nilai dengan periode tertentu; pelarian berarti besar nilai melampaui setiap batas yang ditetapkan; pemeriksaan beberapa suku dapat memberi petunjuk, tetapi tidak selalu membuktikan kegagalan; nilai awal merupakan bagian dari relasi yang diuji.</p>
<h4>Definisi &amp; notasi</h4><p>Siklus berperiode p terjadi bila pola suku kembali setelah p langkah dan berulang. Contoh periode dua ialah 2, 0,5, 2, 0,5. Pelarian menuju tak hingga berarti untuk setiap M &gt; 0, akhirnya |xₙ| &gt; M. Kedua pola tersebut tidak menuju satu limit hingga.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung sejumlah suku dari nilai awal yang ditentukan dan cari pengulangan yang tepat; bila pola berulang terbukti oleh aturan, catat periodenya. Untuk dugaan pelarian, tunjukkan bahwa suku pada akhirnya melampaui setiap batas M, bukan hanya bahwa beberapa suku awal membesar. Bedakan bukti umum dari kesan yang diperoleh lewat hitungan berhingga.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk x₀ = 2 dan xₙ₊₁ = 1/xₙ, diperoleh x₁ = 1/2 dan x₂ = 2; aturan mengembalikan pola 2, 1/2, sehingga periodenya dua dan tidak ada limit tunggal. Verifikasi: f(2) = 1/2 serta f(1/2) = 2. Untuk y₀ = 2 dan yₙ₊₁ = yₙ², diperoleh 2, 4, 16, 256; secara umum yₙ = 2^(2ⁿ), sehingga melampaui setiap M dan pelarian terbukti. Latihan: hitung dua suku setelah a₁ = 1 untuk aₙ₊₁ = 3 − aₙ/2, lalu uji apakah suku awal cukup untuk menyimpulkan limit.</p>
<h4>Batas Cakupan</h4><p>Pola terhingga digunakan untuk mengenali kemungkinan siklus atau pelarian, tetapi tidak menggantikan pembuktian. Kesimpulan pelarian perlu argumen berlaku bagi setiap batas, sementara syarat umum konvergensi relasi berulang berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Perilaku tak terbatas berkaitan dengan limit tak hingga, sedangkan siklus menunjukkan bahwa barisan tidak mendekati satu nilai. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 barisan rekursif dan konvergensi; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>

<details>
<summary><h3>E. Kasus batas: akar bersarang yang nilainya bilangan bulat</h3></summary>
<p><strong>Catatan:</strong> Contoh membuktikan nilai calon melalui substitusi dan menunjukkan hampiran serta batas numeriknya; perhitungan beberapa suku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan titik tetap, penyaringan akar, substitusi balik, pengulangan, dan selang penjagaan pada akar bersarang yang nilai tepatnya bilangan bulat.</p>
<h4>Poin bahasan</h4><p>Aturan akar bersarang menghasilkan persamaan titik tetap; persamaan kuadrat memiliki dua akar yang harus disaring; hitungan rekursif memberi hampiran; batas atas dan kemonotonan dapat mengapit nilai bulat yang tepat.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk aturan xₙ₊₁ = √(6 + xₙ), titik tetap memenuhi x = √(6 + x). Penguadratan menghasilkan x² − x − 6 = 0, dengan akar 3 dan −2; syarat x ≥ 0 menyisakan calon x = 3. Substitusi balik menguji calon pada aturan semula.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan x = √(6 + x), kuadratkan dengan tetap memeriksa syarat tanda, lalu faktorkan x² − x − 6 = (x − 3)(x + 2) = 0. Saring akar dan verifikasi √(6 + 3) = 3. Untuk mengapit pengulangan dari x₀ = 0, tunjukkan suku-sukunya meningkat dan tidak melebihi 3; bandingkan suku terakhir dengan 3 untuk memperoleh selang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dari x₀ = 0, x₁ = √6 = 2,44948974, x₂ = √(6 + x₁) ≈ 2,9068006, x₃ ≈ 2,98442634, dan x₄ ≈ 2,99740327. Verifikasi batasnya: x₄ &lt; 3 dan √(6 + 3) = 3; selang [2,99740327; 3] memiliki panjang 3 − 2,99740327 = 0,00259673. Jadi selang itu memberi hampiran kurang dari 0,003 dari nilai tepat 3. Latihan: jelaskan mengapa aₙ₊₁ = 2aₙ, a₁ = 1, menghasilkan barisan yang tidak memiliki limit berhingga.</p>
<h4>Batas Cakupan</h4><p>Contoh membuktikan nilai calon melalui substitusi dan menunjukkan hampiran serta batas numeriknya; perhitungan beberapa suku sendiri tidak membuktikan konvergensi. Jaminan umum keberadaan limit bagi aturan rekursif tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4><p>Kemonotonan membantu memastikan suku berada di bawah nilai tetap, sedangkan operasi akar dan pangkat digunakan untuk memperoleh persamaan serta memeriksa akar. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §2.4 barisan rekursif dan konvergensi; Strang &amp; Herman, <em>Calculus Volume 2</em>, OpenStax (2016), §5.1 barisan dan kemonotonan.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Teorema nilai ekstrem dan kekontinuan seragam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencapaian nilai ekstrem dan kekontinuan seragam pada selang kompak, membedakan syarat kedua teorema dari contoh kegagalannya, serta menerima teorema sebagai pernyataan jadi; definisi kekontinuan tersedia pada Bab 9 dan Bab 13, sedangkan pembuktian teorema terdapat di Buku 39 Bab 1, 4, dan 5.</p>

<details>
<summary><h3>A. Beda batas atas dan nilai yang benar-benar dicapai</h3></summary>
<p><strong>Catatan:</strong> Contoh menekankan bahwa pencapaian bergantung pada domain yang dinyatakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan batas atas dari nilai terbesar yang benar-benar dicapai, yang mensyaratkan adanya titik dalam domain tempat nilai itu terjadi.</p>
<h4>Poin bahasan</h4><p>Batas atas dan nilai terbesar; pencapaian pada selang buka dan selang tutup; pemeriksaan titik pencapaian.</p>
<h4>Definisi &amp; notasi</h4><p>M adalah batas atas jika f(x) ≤ M untuk semua x dalam selang. M adalah nilai terbesar yang dicapai jika syarat itu berlaku dan ada c dalam selang dengan f(c) = M. Jika f(x) &lt; M untuk setiap x, batas M tidak dicapai.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan calon M, periksa f(x) ≤ M di seluruh domain, lalu cari c dalam domain dengan f(c) = M. Jika tidak ada, tunjukkan bahwa semua nilai fungsi kurang dari M dan jelaskan peran jenis selangnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = x pada (0; 1), setiap x memenuhi x &lt; 1, sehingga 1 batas atas tetapi tidak dicapai; misalnya f(0,9) = 0,9 dan f(0,99) = 0,99. Pada [0; 1], f(1) = 1, sehingga nilai terbesar 1 dicapai. Verifikasi: semua x di kedua selang memenuhi x ≤ 1, dan hanya selang kedua memuat titik x = 1. Latihan: tentukan maksimum dan minimum f(x) = x² − 4x pada [0; 3], beserta titik pencapaiannya.</p>
<h4>Batas Cakupan</h4><p>Contoh menekankan bahwa pencapaian bergantung pada domain yang dinyatakan. Batas atas terkecil suatu himpunan nilai tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Keterbatasan dibahas pada Bab 14 buku ini, sedangkan batas atas terkecil dibahas di Buku 39 Bab 4. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §4.4 teorema nilai ekstrem dan kekontinuan seragam; Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.1 teorema nilai ekstrem.</p>
</details>

<details>
<summary><h3>B. Bunyi teorema nilai ekstrem dan syarat selang tertutup</h3></summary>
<p><strong>Catatan:</strong> Teorema diterima tanpa pembuktian dari kelengkapan bilangan real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyatakan teorema nilai ekstrem dan memeriksa syarat kekontinuan serta selang tertutup dan terbatas sebelum menerapkannya.</p>
<h4>Poin bahasan</h4><p>Bunyi teorema; syarat domain dan fungsi; contoh penerapan sah; contoh ketika syarat hilang; kesimpulan tentang nilai maksimum dan minimum.</p>
<h4>Definisi &amp; notasi</h4><p>Teorema nilai ekstrem menyatakan bahwa fungsi kontinu pada [a; b], dengan a dan b hingga, mencapai nilai terkecil dan terbesar. Kontinuitas harus berlaku di setiap titik, termasuk ujung dengan limit satu sisi yang sesuai. Kesimpulannya: ada c dan d di [a; b] sehingga f(c) ≤ f(x) ≤ f(d) untuk semua x di selang itu.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan domain berupa selang tertutup dan terbatas, lalu pastikan fungsi kontinu di seluruh selang termasuk kedua ujungnya. Setelah kedua syarat terpenuhi, teorema menjamin nilai ekstrem dicapai; hitung nilai fungsi untuk menentukan titik pencapaian dan verifikasi bahwa tidak ada nilai di luar rentang tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = x² − 2x kontinu pada [0; 3]. Tulis f(x) = (x − 1)² − 1, sehingga nilai minimum −1 dicapai di x = 1. Karena parabola terbuka ke atas, nilai terbesar pada selang terjadi di salah satu ujung: f(0) = 0 dan f(3) = 3; jadi maksimum 3 dicapai di x = 3. Verifikasi: untuk 0 ≤ x ≤ 3, nilai fungsi berada antara −1 dan 3. Sebaliknya, f(x) = x pada (0; 1) tidak mencapai nilai terbesar karena ujung 1 tidak termasuk. Latihan: tentukan maksimum dan minimum f(x) = x³ − 3x pada [−2; 2].</p>
<h4>Batas Cakupan</h4><p>Teorema diterima tanpa pembuktian dari kelengkapan bilangan real. Pembahasan di sini berfokus pada pemeriksaan syarat dan penggunaan kesimpulan, bukan pada pembuktian teorema.</p>
<h4>Keterkaitan</h4><p>Kekontinuan di titik telah ditetapkan pada Bab 9, sedangkan pencarian ekstrem dengan turunan dibahas di Buku 06 Bab 16. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §4.4 teorema nilai ekstrem dan kekontinuan seragam; Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.1 teorema nilai ekstrem.</p>
</details>

<details>
<summary><h3>C. Kekontinuan seragam dan satu delta untuk seluruh titik</h3></summary>
<p><strong>Catatan:</strong> Definisi dan contoh menjelaskan peran urutan kuantor serta domain yang diuji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kekontinuan titik demi titik dari kekontinuan seragam, yang menggunakan satu delta untuk seluruh titik pada domain.</p>
<h4>Poin bahasan</h4><p>Urutan epsilon dan delta; ketergantungan delta pada titik; contoh fungsi seragam kontinu; contoh fungsi kontinu tetapi tidak seragam pada selang buka.</p>
<h4>Definisi &amp; notasi</h4><p>Kekontinuan seragam berarti untuk setiap ε &gt; 0 ada δ &gt; 0 sehingga, untuk semua x dan y dalam domain, |x − y| &lt; δ mengakibatkan |f(x) − f(y)| &lt; ε. Delta hanya bergantung pada ε, bukan pada titik. Pada kekontinuan titik demi titik, delta boleh bergantung pada titik yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan ε lebih dahulu tanpa menentukan titik, lalu cari δ yang hanya bergantung pada ε. Uji implikasi |x − y| &lt; δ terhadap |f(x) − f(y)| &lt; ε untuk pasangan titik sembarang. Jika suatu calon δ gagal, cari delta yang lebih kecil; kegagalan satu calon saja tidak membuktikan fungsi tidak kontinu seragam.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = 2x pada garis real dan ε = 0,1, pilih δ = 0,05. Jika |x − y| &lt; 0,05, maka |f(x) − f(y)| = 2|x − y| &lt; 0,1, sehingga syarat terbukti untuk semua x dan y. Sebaliknya, g(x) = 1/x tidak kontinu seragam pada (0; 1): untuk ε = 1, pasangan x = 0,01 dan y = 0,011 berjarak 0,001, tetapi |g(x) − g(y)| = |100 − 90,90909091| = 9,09090909 &gt; 1. Dengan memilih pasangan yang makin dekat ke nol, selisih nilai tetap dapat melebihi ε untuk delta apa pun. Latihan: tentukan nilai ekstrem f(x) = |x − 1| pada [0; 2] dan jelaskan mengapa x = 1 perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Definisi dan contoh menjelaskan peran urutan kuantor serta domain yang diuji. Pembuktian bahwa fungsi kontinu pada selang tertutup dan terbatas kontinu seragam tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Urutan ε lalu δ bertumpu pada definisi kekontinuan di Bab 2; jaminan kekontinuan seragam pada selang tertutup dibuktikan di Buku 39 Bab 5. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §4.4 teorema nilai ekstrem dan kekontinuan seragam; Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.1 teorema nilai ekstrem.</p>
</details>

<details>
<summary><h3>D. Kegagalan pada selang buka dan pada fungsi yang terputus</h3></summary>
<p><strong>Catatan:</strong> Contoh menunjukkan dua jenis syarat yang dapat gagal, tetapi tidak menggantikan pembuktian umum tentang semua fungsi terputus atau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kegagalan pencapaian nilai ekstrem ketika domain tidak tertutup atau fungsi tidak kontinu, tanpa menyalahkan teorema.</p>
<h4>Poin bahasan</h4><p>Ujung selang yang tidak diikutkan; keterputusan berupa loncatan; pemeriksaan nilai pada contoh; perbaikan syarat teorema.</p>
<h4>Definisi &amp; notasi</h4><p>Selang buka tidak memuat ujungnya, sehingga nilai batas yang hanya terjadi di ujung mungkin tidak dicapai. Fungsi terputus di c jika kontinuitas gagal di titik itu; salah satu bentuknya adalah limit kiri dan kanan yang berbeda. Untuk memakai teorema nilai ekstrem, domain harus tertutup dan terbatas serta fungsi kontinu di seluruhnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi syarat yang tidak terpenuhi. Periksa nilai fungsi pada titik-titik mendekati ujung atau titik loncatan, lalu bandingkan dengan calon ekstrem dan tentukan apakah ada titik pencapaiannya. Jangan simpulkan teorema berlaku sebelum kedua syarat dipastikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada [0; 2], definisikan g(x) = x untuk x &lt; 1 dan g(x) = 0,5 untuk x ≥ 1. Fungsi ini terputus di x = 1: nilai di kiri mendekati 1, sedangkan g(1) = 0,5. Untuk x &lt; 1, g(x) &lt; 1, dan untuk x ≥ 1, g(x) = 0,5; jadi supremumnya 1 tetapi tidak ada nilai maksimum. Verifikasi: g(0,9) = 0,9 dan g(1) = 0,5. Sebagai pembanding, f(x) = x pada (0; 1) kontinu, tetapi tidak mencapai batas atas 1 karena domain tidak memuat x = 1. Latihan: tentukan nilai maksimum dan minimum f(x) = 1/(x + 1) pada [0; 2].</p>
<h4>Batas Cakupan</h4><p>Contoh menunjukkan dua jenis syarat yang dapat gagal, tetapi tidak menggantikan pembuktian umum tentang semua fungsi terputus atau semua selang buka. Fungsi sepotong dibahas di Buku 01 Bab 18.</p>
<h4>Keterkaitan</h4><p>Jenis keterputusan dibahas pada Bab 10, sedangkan fungsi sepotong dibahas di Buku 01 Bab 18. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §4.4 teorema nilai ekstrem dan kekontinuan seragam; Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.1 teorema nilai ekstrem.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi satu per x pada selang buka</h3></summary>
<p><strong>Catatan:</strong> Argumen aljabar menunjukkan ketakterbatasan tanpa mengandalkan grafik atau perilaku tak hingga sebagai bukti.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji fungsi 1/x pada (0; 1] untuk membedakan nilai ekstrem yang dicapai dari fungsi yang tidak terbatas di atas.</p>
<h4>Poin bahasan</h4><p>Ketakterbatasan dekat nol; minimum yang dicapai di ujung kanan; kegagalan syarat domain; perbandingan dengan selang tertutup di kedua ujung.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi tidak terbatas di atas jika untuk setiap bilangan M ada x dalam domain dengan f(x) &gt; M. Nilai minimum dicapai di c jika f(c) ≤ f(x) untuk semua x. Pada (0; 1], nol tidak termasuk, sedangkan satu termasuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menunjukkan 1/x tidak terbatas di atas pada (0; 1], ambil bilangan M positif dan pilih x = 1/(M + 1) jika M ≥ 0. Maka 0 &lt; x ≤ 1 dan f(x) = M + 1 &gt; M. Untuk minimum, gunakan x ≤ 1 yang positif, sehingga 1/x ≥ 1; kesamaan terjadi di x = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = 1/x pada (0; 1], diperoleh f(1) = 1, f(0,1) = 10, dan f(0,01) = 100. Jadi 1 adalah minimum karena 1/x ≥ 1 pada seluruh domain dan f(1) = 1. Tidak ada batas atas: untuk setiap M ≥ 0, x = 1/(M + 1) berada di (0; 1] dan f(x) = M + 1 &gt; M. Latihan: jelaskan mengapa teorema nilai ekstrem tidak dapat diterapkan pada f(x) = 1/x di [−1; 1], dengan memperhatikan domain fungsi.</p>
<h4>Batas Cakupan</h4><p>Argumen aljabar menunjukkan ketakterbatasan tanpa mengandalkan grafik atau perilaku tak hingga sebagai bukti. Nol tidak termasuk domain agar fungsi terdefinisi pada setiap titik selang.</p>
<h4>Keterkaitan</h4><p>Perilaku hasil bagi dengan penyebut mendekati nol dibahas pada Bab 12, sedangkan pembacaan grafik dibahas di Buku 06 Bab 8. Sumber: Abbott, <em>Understanding Analysis</em> 2e, Springer (2015), §4.4 teorema nilai ekstrem dan kekontinuan seragam; Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §4.1 teorema nilai ekstrem.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Sintesis: memilih alat dan menilai klaim limit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan cara mengenali bentuk soal, memilih alat, memutuskan keberadaan limit, dan menulis kesimpulan beserta syaratnya, tanpa memperkenalkan konsep baru atau mengulang pembuktian.</p>

<details>
<summary><h3>A. Mengaudit klaim limit dan mendiagnosis salah pilih alat</h3></summary>
<p><strong>Catatan:</strong> Peta ini memilih alat untuk limit fungsi satu peubah di titik tertentu atau di tak hingga; peta tidak mengulang penurunan teknik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji kebenaran langkah penyelesaian limit yang sudah diajukan serta mendiagnosis kesalahan pemilihan alat atau pelanggaran syarat teorema.</p>
<h4>Poin bahasan</h4><p>Memeriksa apakah alat yang dipilih sah pada syarat soal; mendeteksi pemakaian substitusi langsung pada bentuk 0/0; menguji syarat penyebut tak nol pada hukum hasil bagi; memverifikasi apakah fungsi berosilasi memerlukan apit.</p>
<h4>Definisi &amp; notasi</h4><p>Peta keputusan ialah urutan pertanyaan yang menentukan teknik. Bentuk tak tentu belum menetapkan hasil melalui substitusi langsung. Cabang peta mencatat apakah f(c) terdefinisi, penyebut bernilai nol, nilai berosilasi atau menetap, dan definisi tunggal atau terpecah.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan c terlebih dahulu. Jika penyebut nol dan pembilang bukan nol, telaah perilaku tak hingga. Jika keduanya nol, faktorkan dan sederhanakan untuk x ≠ c. Jika fungsi berosilasi, cari dua fungsi pengapit. Untuk jumlah, hasil kali, atau hasil bagi, gunakan hukum aljabar limit; untuk fungsi bersusun, gunakan limit komposisi. Jika aturan berulang atau bersarang, periksa kemonotonan dan keterbatasan sebelum menyimpulkan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Mengaudit klaim bahwa lim x→3 (x² + 2x − 15)/(x − 3) = 0 karena penyebut nol: diagnosis menunjukkan alat substitusi gagal pada bentuk 0/0; faktorisasi memberi (x − 3)(x + 5)/(x − 3) = x + 5 (x ≠ 3), sehingga limit sahnya 8. Verifikasi dua sisi: x = 2,9 memberi 7,9 dan x = 3,1 memberi 8,1. Latihan: tentukan a dan b agar limit f(x) saat x menuju 1 ada dan f kontinu di 1, jika f(x) = x² + a untuk x &lt; 1 dan f(x) = bx + 2 untuk x ≥ 1.</p>
<h4>Batas Cakupan</h4><p>Peta ini memilih alat untuk limit fungsi satu peubah di titik tertentu atau di tak hingga; peta tidak mengulang penurunan teknik. Cabangnya merujuk alat yang telah dibahas pada Bab 1 sampai Bab 16.</p>
<h4>Keterkaitan</h4><p>Peta merangkum teknik penyederhanaan dan pembuktian sebelumnya, termasuk pemeriksaan osilasi dan limit komposisi. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.5 sintesis alat dan verifikasi limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 pemilihan strategi limit.</p>
</details>

<details>
<summary><h3>B. Menulis klaim limit yang sah beserta syaratnya</h3></summary>
<p><strong>Catatan:</strong> Latihan berfokus pada kelengkapan penulisan klaim setelah teknik dipilih, bukan pembuktian ulang dari definisi epsilon-delta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menulis klaim limit yang dapat diuji dengan menyebut titik tujuan, arah pendekatan, nilai limit, dan syarat keberlakuannya.</p>
<h4>Poin bahasan</h4><p>Unsur wajib klaim limit; arah pendekatan untuk fungsi yang terpecah; pengecualian di titik tujuan; dan pemeriksaan klaim melalui nilai dekat titik tersebut.</p>
<h4>Definisi &amp; notasi</h4><p>Klaim limit menyatakan nilai yang didekati fungsi. Syarat keberlakuan menjelaskan arah pendekatan dan titik yang dikecualikan. Notasi lim f(x) = L saat x menuju c menyatakan nilai pendekatan, bukan harus nilai f(c); arah dapat berasal dari bawah atau dari atas.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebut c dan arah pendekatan, tulis nilai L yang diklaim, lalu cantumkan x ≠ c bila titik itu dikecualikan atau penyebut hasil bagi lenyap di sana. Periksa nilai fungsi dari arah yang dinyatakan. Hitungan dekat titik dapat mendukung atau menggugurkan klaim, tetapi pembuktiannya tetap memerlukan alat yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Untuk f(x) = (5x² − x)/(2x² + 7), bagi pembilang dan penyebut dengan x². Saat x menuju tak hingga, diperoleh (5 − 1/x)/(2 + 7/x²) menuju 5/2 = 2,5. Verifikasi: pada x = 10 nilainya 490/207 ≈ 2,3671; pada x = 100 nilainya 49 900/20 007 ≈ 2,4941; pada x = 1000 nilainya 4 999 000/2 000 007 ≈ 2,4995. Latihan: tentukan limit (√(x + 9) − 3)/x saat x menuju 0 dengan dua cara.</p>
<h4>Batas Cakupan</h4><p>Latihan berfokus pada kelengkapan penulisan klaim setelah teknik dipilih, bukan pembuktian ulang dari definisi epsilon-delta. Untuk fungsi yang terpecah, periksa limit dari tiap arah sebelum menyatakan limit dua sisi.</p>
<h4>Keterkaitan</h4><p>Klaim limit memakai syarat arah pendekatan dan pengecualian titik yang telah dibahas sebelumnya; untuk limit di tak hingga, tak hingga menyatakan arah pertumbuhan, bukan bilangan. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.5 sintesis alat dan verifikasi limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 pemilihan strategi limit.</p>
</details>

<details>
<summary><h3>C. Satu fungsi ditelaah menyeluruh dari sekan sampai kekontinuan seragam</h3></summary>
<p><strong>Catatan:</strong> Contoh memakai satu polinom pada selang tertutup dan menghasilkan keputusan di setiap tahap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menelaah satu fungsi secara berurutan, dari nilai sekan hingga limit, kekontinuan, nilai ekstrem, dan kekontinuan seragam pada selang tertentu.</p>
<h4>Poin bahasan</h4><p>Hitung nilai fungsi dan sekan; periksa limit serta kekontinuan di titik dalam; tentukan ekstrem pada selang tertutup; lalu uji kekontinuan seragam pada selang tersebut.</p>
<h4>Definisi &amp; notasi</h4><p>Sekan antara a dan b ialah (f(b) − f(a))/(b − a), dengan a ≠ b. Kekontinuan di c berarti limit f(x) saat x menuju c sama dengan f(c). Kekontinuan seragam menuntut satu δ yang sesuai untuk setiap pasangan titik pada selang, bagi setiap ε &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan selang, hitung beberapa nilai fungsi dan sekan, lalu periksa limit serta nilai fungsi di titik yang ditinjau. Pada selang tertutup, cari nilai terkecil dan terbesar. Untuk kekontinuan seragam, berikan δ yang bergantung pada ε, tetapi tidak bergantung pada titik yang dipilih.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil f(x) = x² pada [0; 2]. f(1) = 1 dan f(2) = 4, sehingga sekan keduanya ialah (4 − 1)/(2 − 1) = 3. Di x = 1, limit x² = 1 = f(1). Nilai terkecil pada selang ialah 0 di x = 0, sedangkan nilai terbesar ialah 4 di x = 2. Untuk x,y dalam [0; 2], |x² − y²| = |x − y||x + y| ≤ 4|x − y|; maka δ = ε/4 menjamin |x − y| &lt; δ memberi |f(x) − f(y)| &lt; ε. Jika ε = 0,1, δ = 0,025 dan 4δ = 0,1. Latihan: tentukan limit (x³ − 8)/(x² − 4) saat x menuju 2 dan jelaskan penyederhanaannya.</p>
<h4>Batas Cakupan</h4><p>Contoh memakai satu polinom pada selang tertutup dan menghasilkan keputusan di setiap tahap. Kekontinuan polinom diterima sebagai fakta; pembahasan tidak menggantikan syarat selang dengan kesimpulan umum untuk fungsi lain.</p>
<h4>Keterkaitan</h4><p>Penelaahan ini menggabungkan sekan, limit, kekontinuan, teorema nilai ekstrem, dan kekontinuan seragam. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.5 sintesis alat dan verifikasi limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 pemilihan strategi limit.</p>
</details>

<details>
<summary><h3>D. Sembilan klaim keliru dan titik kegagalan masing-masing</h3></summary>
<p><strong>Catatan:</strong> Setiap penolakan memakai hitungan atau contoh penyanggah, bukan pembuktian umum untuk semua kemungkinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali klaim keliru tentang limit dan kekontinuan dengan menunjukkan syarat yang dilanggar serta contoh penyanggah yang tepat.</p>
<h4>Poin bahasan</h4><p>Kenali sembilan klaim keliru; tandai syarat yang dilanggar; bangun contoh penyanggah yang memenuhi anggapan klaim; dan periksa kembali bentuk klaim setelah diperbaiki.</p>
<h4>Definisi &amp; notasi</h4><p>Sembilan klaim keliru beserta titik kegagalannya: (1) 0/0 selalu 0 (gagal bila limit bernilai lain/tak ada); (2) limit ada berarti fungsi terdefinisi (gagal di lubang); (3) fungsi terdefinisi berarti limit ada (gagal di loncatan); (4) fungsi terbatas pasti berlimit (gagal pada osilasi Dirichlet); (5) jumlah dua fungsi tanpa limit pasti tanpa limit (gagal jika saling meniadakan); (6) limit satu sisi ada berarti limit dua sisi ada (gagal bila kiri ≠ kanan); (7) ujung berlawanan tanda selalu punya akar (gagal bila tak kontinu); (8) lim f(g(x)) = f(lim g(x)) tanpa syarat (gagal bila f tak kontinu di limit g); (9) penyebut nol pasti asimtot tegak (gagal bila faktor sekutu terbatalkan).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis klaim dengan jelas, sebut syarat yang diduga dilanggar, lalu cari fungsi dan titik penyanggah. Hitung nilai yang relevan atau gunakan sifat fungsi untuk menunjukkan bahwa kesimpulan klaim tidak benar. Nyatakan syarat yang gagal dan uji apakah perbaikan klaim berlaku pada contoh yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Klaim “0/0 selalu bernilai 0” keliru. Untuk f(x) = (x² − 25)/(x − 5), saat x menuju 5, faktorisasi memberi x + 5 untuk x ≠ 5, sehingga limitnya 10, bukan 0. Verifikasi: pada x = 4,9, f(x) = 9,9; pada x = 5,1, f(x) = 10,1; keduanya mendekati 10. Klaim “fungsi terbatas pasti memiliki limit” juga gagal untuk fungsi Dirichlet, yang nilainya 0 atau 1 namun berosilasi di setiap lingkungan titik. Latihan: uji klaim keliru ke-2 dan ke-9 pada f(x) = (x² − 25)/(x − 5) di x = 5, lalu jelaskan perbaikannya.</p>
<h4>Batas Cakupan</h4><p>Setiap penolakan memakai hitungan atau contoh penyanggah, bukan pembuktian umum untuk semua kemungkinan. Contoh Dirichlet menggunakan fakta bahwa bilangan rasional dan irasional rapat di garis bilangan.</p>
<h4>Keterkaitan</h4><p>Penilaian klaim mengandalkan definisi limit dan kekontinuan, serta cara menunjukkan kegagalan melalui contoh yang memenuhi asumsi. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.5 sintesis alat dan verifikasi limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 pemilihan strategi limit.</p>
</details>

<details>
<summary><h3>E. Kasus batas: fungsi Dirichlet berskala x sebagai ujian akhir buku ini</h3></summary>
<p><strong>Catatan:</strong> Pembahasan memakai kerapatan bilangan rasional dan irasional sebagai fakta, tanpa mengembangkan teori himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menunjukkan bahwa fungsi Dirichlet tidak memiliki limit di titik mana pun, tetapi hasil kalinya dengan x memiliki limit nol di x = 0 melalui teorema apit.</p>
<h4>Poin bahasan</h4><p>Definisikan fungsi Dirichlet dan versi berskalanya; jelaskan osilasi fungsi asal; apit hasil kali dengan dua fungsi yang menuju nilai sama; verifikasi kesimpulan dengan nilai rasional dan irasional.</p>
<h4>Definisi &amp; notasi</h4><p>D(x) = 1 jika x rasional dan D(x) = 0 jika x irasional. Versi berskala ialah xD(x). Untuk setiap x berlaku −|x| ≤ xD(x) ≤ |x|; kedua pengapit menuju 0 saat x menuju 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Di setiap lingkungan titik terdapat bilangan rasional dan irasional, sehingga D(x) berulang kali bernilai 1 dan 0, dan tidak memiliki limit. Untuk versi berskala, gunakan −|x| ≤ xD(x) ≤ |x|. Karena kedua pengapit menuju 0 di x = 0, teorema apit memberi lim x→0 xD(x) = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada x = 0,5, yang rasional, xD(x) = 0,5. Pada x = √2/4 ≈ 0,353553, yang irasional, xD(x) = 0. Keduanya memenuhi |xD(x)| ≤ |x|; saat x menuju 0, batas atas |x| menuju 0, sehingga limitnya 0. Sebaliknya, D(x) tetap bernilai 0 atau 1 sedekat apa pun x dengan 0,5. Latihan: tentukan limit x² cos(2/x) saat x menuju 0 dengan teorema apit, dan jelaskan mengapa bentuk ini bukan 0/0.</p>
<h4>Batas Cakupan</h4><p>Pembahasan memakai kerapatan bilangan rasional dan irasional sebagai fakta, tanpa mengembangkan teori himpunan. Fokusnya adalah osilasi, pengapitan, dan kesimpulan limit.</p>
<h4>Keterkaitan</h4><p>Kasus ini merangkum cara menilai limit osilatif dan memakai teorema apit untuk memperoleh nilai limit yang pasti. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.5 sintesis alat dan verifikasi limit; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 pemilihan strategi limit.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Peta Alat Limit dan Latihan Terpadu Kekontinuan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pemilihan alat limit dan menerapkannya pada soal terpadu tentang kekontinuan, konstanta, dan asimtot.</p>

<details>
<summary><h3>A. Peta pemilihan alat limit</h3></summary>
<p><strong>Catatan:</strong> Peta ini mencakup substitusi langsung, pemfaktoran, sekawan, dan teorema apit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memilih alat limit berdasarkan bentuk soal dan menjelaskan alasan pemilihannya secara terarah.</p>
<h4>Poin bahasan</h4><p>Substitusi langsung untuk bentuk yang menghasilkan nilai terdefinisi; pemfaktoran untuk bentuk tak tentu dengan faktor sekutu; sekawan untuk ekspresi yang memuat selisih akar; teorema apit untuk fungsi berosilasi yang dapat dibatasi; pemeriksaan bentuk sebelum memilih alat.</p>
<h4>Definisi &amp; notasi</h4><p>Peta alat limit menghubungkan ciri bentuk soal dengan prosedur yang sesuai. Pemilihan dilakukan setelah substitusi awal dan pemeriksaan bentuk, bukan dengan mencoba semua teknik secara acak. Bentuk 0/0 menandakan perlunya penyederhanaan, tetapi bukan nilai limit itu sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai pendekatan terlebih dahulu. Jika hasilnya terdefinisi, gunakan sifat limit langsung. Jika muncul 0/0, faktorkan dan coret faktor yang sama untuk nilai di sekitar titik, atau kalikan dengan sekawan jika terdapat selisih akar. Jika faktor osilasi tidak memiliki limit tetapi seluruh ekspresi dapat dijepit oleh dua fungsi yang menuju nilai sama, gunakan teorema apit. Setelah menyederhanakan, hitung limit dan pastikan langkah berlaku di sekitar titik yang dituju.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: tentukan lim x→3 (x³ − 27)/(x − 3). Substitusi menghasilkan 0/0, sehingga peta alat memilih faktorisasi selisih kubus: x³ − 27 = (x − 3)(x² + 3x + 9). Untuk x ≠ 3, hasil bagi sama dengan x² + 3x + 9, maka lim x→3 (x² + 3x + 9) = 27. Verifikasi: x = 2,99 memberi 26,9101 dan x = 3,01 memberi 27,0901, keduanya mendekati 27. Latihan: pilih alat dan hitung lim x→3 (x − 3)/(x² − 9); jelaskan mengapa substitusi langsung belum memberi nilai.</p>
<h4>Batas Cakupan</h4><p>Peta ini mencakup substitusi langsung, pemfaktoran, sekawan, dan teorema apit. Aturan turunan sebagai alat menghitung limit berada di luar cakupan bab ini dan tidak diperlukan untuk contoh maupun latihan.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum alat dari bab-bab sebelumnya dan menjadi dasar pemilihan strategi pada latihan terpadu. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.6 peta alat limit dan kekontinuan; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 latihan terpadu limit dan kekontinuan.</p>
</details>

<details>
<summary><h3>B. Menetapkan konstanta agar fungsi kontinu: satu titik sambung</h3></summary>
<p><strong>Catatan:</strong> Pembahasan terbatas pada satu titik sambung dan satu konstanta yang belum diketahui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan satu konstanta pada fungsi sepotong agar fungsi kontinu di titik sambung, lalu memeriksa limit kedua sisi dan nilai fungsi di titik tersebut.</p>
<h4>Poin bahasan</h4><p>Syarat limit kiri sama dengan limit kanan; kecocokan limit bersama nilai fungsi di titik sambung; penetapan konstanta dari persamaan kesamaan; pemeriksaan bahwa cabang yang memuat titik benar-benar memberikan nilai yang sama.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi kontinu di x = a jika limit saat x mendekati a ada dan sama dengan f(a). Untuk fungsi sepotong, cabang di kiri menentukan limit kiri, sedangkan cabang di kanan menentukan limit kanan dan biasanya menentukan nilai di titik sesuai tanda batas interval. Kesamaan kedua limit saja belum cukup jika nilai fungsi berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung limit kiri dengan rumus yang berlaku untuk x &lt; a, lalu hitung limit kanan dan f(a) dari cabang yang mencakup a. Samakan ketiganya, selesaikan persamaan konstanta, kemudian substitusikan hasilnya kembali untuk memverifikasi setiap nilai. Jika cabang kanan mencakup a, nilai cabang itu harus sama dengan limit kiri.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = x + k untuk x &lt; 2 dan f(x) = 3x − 1 untuk x ≥ 2. Limit kiri di 2 ialah 2 + k, sedangkan limit kanan dan f(2) ialah 3(2) − 1 = 5. Syarat kekontinuan memberi 2 + k = 5, sehingga k = 3. Verifikasi: limit kiri = 2 + 3 = 5, limit kanan = 5, dan f(2) = 5; ketiganya sama. Latihan: tentukan k agar f(x) = kx + 1 untuk x &lt; 1 dan f(x) = x + 3 untuk x ≥ 1 kontinu di x = 1, lalu periksa ketiga nilainya.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada satu titik sambung dan satu konstanta yang belum diketahui. Fungsi dengan beberapa titik sambung memerlukan persamaan tambahan; kasus tersebut tidak dihitung dalam contoh ini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan definisi limit satu sisi dan syarat kekontinuan pada fungsi sepotong; hasilnya menjadi langkah dasar untuk sistem dua konstanta pada subbab berikutnya. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.6 peta alat limit dan kekontinuan; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 latihan terpadu limit dan kekontinuan.</p>
</details>

<details>
<summary><h3>C. Menetapkan dua konstanta pada dua titik sambung</h3></summary>
<p><strong>Catatan:</strong> Contoh berfokus pada sistem linear yang mempunyai satu pasangan penyelesaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membentuk dua syarat kekontinuan pada dua titik sambung, menyelesaikan sistem persamaan yang dihasilkan, dan memeriksa hasil di kedua titik.</p>
<h4>Poin bahasan</h4><p>Setiap titik sambung memberi persamaan dari kesamaan limit dan nilai fungsi; dua titik menghasilkan sistem dua persamaan; penyelesaian dapat dilakukan dengan substitusi; kedua syarat harus diverifikasi secara terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk fungsi sepotong dengan dua konstanta yang belum diketahui, kontinuitas di dua titik sambung menghasilkan dua persamaan. Konstanta a dan b ditentukan bersama dari sistem tersebut. Persamaan perlu dibangun menggunakan cabang yang berlaku di setiap sisi, termasuk cabang yang menetapkan nilai tepat pada titik sambung.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan limit kiri, limit kanan, dan nilai fungsi pada titik sambung pertama, lalu samakan semuanya untuk memperoleh persamaan pertama. Ulangi pada titik kedua untuk memperoleh persamaan kedua. Selesaikan sistem dengan substitusi atau eliminasi, lalu masukkan pasangan konstanta ke kedua persamaan asal dan periksa limit serta nilai fungsi di masing-masing titik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = x + a untuk x &lt; 1, f(x) = b untuk 1 ≤ x &lt; 3, dan f(x) = 2x + 1 untuk x ≥ 3. Di x = 1, limit kiri ialah 1 + a dan limit kanan serta nilai fungsi ialah b, sehingga 1 + a = b. Di x = 3, limit kiri ialah b dan limit kanan serta nilai fungsi ialah 2(3) + 1 = 7, sehingga b = 7. Maka a = 6. Verifikasi: di x = 1, limit kiri = 1 + 6 = 7, limit kanan = b = 7, dan f(1) = 7; di x = 3, limit kiri = 7, limit kanan = 7, dan f(3) = 7. Latihan: tentukan a dan b agar f(x) = ax + 1 untuk x &lt; 1, f(x) = b untuk 1 ≤ x &lt; 2, dan f(x) = x + 4 untuk x ≥ 2 kontinu di kedua titik sambung; verifikasi hasilnya.</p>
<h4>Batas Cakupan</h4><p>Contoh berfokus pada sistem linear yang mempunyai satu pasangan penyelesaian. Sistem tanpa penyelesaian atau dengan banyak penyelesaian tidak dianalisis, tetapi pembaca dapat mengenalinya dengan memeriksa persamaan yang terbentuk.</p>
<h4>Keterkaitan</h4><p>Subbab ini memperluas penetapan satu konstanta menjadi sistem dua persamaan dan mengandalkan pemahaman fungsi sepotong serta limit satu sisi. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.6 peta alat limit dan kekontinuan; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 latihan terpadu limit dan kekontinuan.</p>
</details>

<details>
<summary><h3>D. Latihan terpadu: limit, kekontinuan, dan asimtot dalam satu soal</h3></summary>
<p><strong>Catatan:</strong> Pembahasan mencakup fungsi rasional dengan asimtot datar yang dapat ditentukan dari derajat dan koefisien utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menganalisis fungsi rasional secara terpadu untuk menentukan limit yang relevan, titik ketakkontinuan, lubang, titik potong, serta asimtot tegak dan datar.</p>
<h4>Poin bahasan</h4><p>Faktorisasi pembilang dan penyebut; pembedaan faktor penyebut yang tersisa dari faktor sekutu; penentuan lubang dan asimtot tegak; penggunaan derajat atau perbandingan koefisien utama untuk asimtot datar; pemeriksaan titik potong.</p>
<h4>Definisi &amp; notasi</h4><p>Pada fungsi rasional, nol penyebut merupakan kandidat titik ketakkontinuan. Jika faktor penyebut tercoret dengan faktor pembilang, titik itu menghasilkan lubang pada grafik fungsi asal. Jika faktor penyebut tetap ada setelah penyederhanaan, titik tersebut dapat menjadi asimtot tegak. Nol pembilang yang tidak tercoret memberi titik potong sumbu x, sedangkan penyederhanaan limit di sekitar titik dapat digunakan untuk menguji perilaku fungsi.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan pembilang dan penyebut, lalu catat faktor yang sama sebelum menyederhanakan. Nilai yang membuat faktor penyebut tercoret nol menjadi lubang; nilai yang membuat faktor penyebut tersisa nol menjadi kandidat asimtot tegak. Tentukan titik potong sumbu x dari pembilang yang tersisa dan titik potong sumbu y dengan menghitung f(0), jika terdefinisi. Untuk derajat pembilang dan penyebut yang sama, asimtot datar adalah perbandingan koefisien utama. Verifikasi asimtot tegak dengan melihat bahwa penyebut tersisa nol sementara pembilang tidak nol di titik itu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: f(x) = (x² − 1)/(x² − 4) = (x − 1)(x + 1)/((x − 2)(x + 2)). Tidak ada faktor sekutu, sehingga x = 2 dan x = −2 menjadi asimtot tegak: pembilang bernilai 3 dan 3 pada kedua titik, sedangkan penyebut menuju nol. Titik potong sumbu x diperoleh dari x² − 1 = 0, yaitu x = −1 dan x = 1, sehingga titiknya (−1, 0) dan (1, 0). Nilai f(0) = (−1)/(−4) = 1/4, sehingga titik potong sumbu y adalah (0, 1/4). Karena derajat pembilang dan penyebut sama dan koefisien utamanya sama-sama 1, asimtot datarnya y = 1. Verifikasi: rasio suku utama x²/x² = 1 saat |x| membesar, sesuai dengan asimtot datar tersebut. Latihan: tentukan asimtot, titik potong, dan lubang f(x) = (x² − 4)/(x² − x − 2), dengan menunjukkan faktorisasi dan faktor yang tercoret.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mencakup fungsi rasional dengan asimtot datar yang dapat ditentukan dari derajat dan koefisien utama. Asimtot miring yang memerlukan pembagian polinom atau perangkat lain tidak dikembangkan di sini.</p>
<h4>Keterkaitan</h4><p>Subbab ini menggabungkan pemfaktoran, limit, kekontinuan, dan pembacaan grafik fungsi rasional; hasilnya menjadi latihan penerapan beberapa alat dalam satu rangkaian. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.6 peta alat limit dan kekontinuan; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 &amp; §4.6 latihan terpadu limit dan kekontinuan.</p>
</details>

<details>
<summary><h3>E. Kasus batas: kekontinuan yang tidak dapat dipaksakan dengan satu nilai</h3></summary>
<p><strong>Catatan:</strong> Pembahasan hanya menentukan apakah satu nilai di titik dapat membuat fungsi kontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membedakan ketakkontinuan yang dapat diperbaiki dengan menetapkan satu nilai dari ketakkontinuan loncat atau tak hingga yang tidak dapat diperbaiki dengan cara tersebut.</p>
<h4>Poin bahasan</h4><p>Keberadaan limit dua sisi sebagai syarat perbaikan; ketakkontinuan yang dapat dihilangkan dengan mendefinisikan ulang nilai fungsi; limit kiri dan kanan yang berbeda pada ketakkontinuan loncat; perilaku tak terbatas pada ketakkontinuan tak hingga.</p>
<h4>Definisi &amp; notasi</h4><p>Ketakkontinuan di x = a dapat diperbaiki dengan satu nilai jika limit dua sisi saat x mendekati a ada dan berhingga; nilai f(a) dapat ditetapkan sama dengan limit itu. Jika limit kiri dan kanan berbeda, limit dua sisi tidak ada. Jika fungsi membesar tanpa batas di dekat titik, tidak ada nilai berhingga yang dapat menjadikannya kontinu di titik tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung limit kiri dan kanan secara terpisah, lalu bandingkan. Jika keduanya sama dengan L yang berhingga, ketakkontinuan dapat diperbaiki dengan menetapkan f(a) = L. Jika keduanya berbeda atau salah satunya tidak berhingga, satu nilai f(a) tidak dapat menghasilkan kontinuitas. Untuk fungsi rasional, faktorkan dan sederhanakan hanya untuk menghitung limit di sekitar titik, tanpa menganggap pencoretan mengubah nilai fungsi asal tepat di titik itu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: g(x) = (x² + 3x − 10)/(x − 2) untuk x ≠ 2. Faktorisasi memberi g(x) = x + 5 ketika x ≠ 2, sehingga limit kiri dan kanan di 2 sama-sama 7. Menetapkan g(2) = 7 menghilangkan lubang dan membuat fungsi kontinu di 2. Verifikasi: limit kiri = 2 + 5 = 7, limit kanan = 7, dan nilai baru g(2) = 7. Sebaliknya, h(x) = |x|/x untuk x ≠ 0 memiliki limit kiri −1 dan limit kanan 1 di 0; karena keduanya berbeda, tidak ada satu nilai h(0) yang menyamakan kedua limit. Latihan: tentukan apakah ketakkontinuan (x² − 2x − 8)/(x − 4) di x = 4 dapat diperbaiki; hitung limit kiri, limit kanan, dan nilai yang perlu ditetapkan jika memungkinkan.</p>
<h4>Batas Cakupan</h4><p>Pembahasan hanya menentukan apakah satu nilai di titik dapat membuat fungsi kontinu. Perubahan rumus pada selang atau penyambungan dengan fungsi baru tidak dibahas, dan kasus limit tak berhingga cukup dikenali sebagai tidak dapat diperbaiki dengan nilai berhingga.</p>
<h4>Keterkaitan</h4><p>Subbab ini menerapkan limit satu sisi dan definisi kekontinuan untuk mengklasifikasikan ketakkontinuan, serta menghubungkan lubang fungsi rasional dengan penetapan nilai pada titik. Sumber: Stewart, Clegg &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §2.2–2.6 peta alat limit dan kekontinuan; Strang &amp; Herman, <em>Calculus Volume 1</em>, OpenStax (2016), §2.2–2.4 latihan terpadu limit dan kekontinuan.</p>
</details>
</details>
