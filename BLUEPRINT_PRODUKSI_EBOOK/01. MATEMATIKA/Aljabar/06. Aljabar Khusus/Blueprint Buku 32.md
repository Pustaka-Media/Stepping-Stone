<h1>Aljabar Boolean: Logika, Himpunan, dan Rangkaian Digital</h1>
<h2>Daftar Bab Buku 32</h2>
<details><summary><h2>Bab 1: Aljabar Boolean sebagai struktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aljabar Boolean sebagai struktur aljabar dengan operasi irisan logis, gabungan logis, komplemen, serta unsur terkecil 0 dan terbesar 1. Kisi umum dibahas pada Buku 33, sedangkan pembuktian logika, ekuivalensi proposisi, bentuk normal, dan fungsi Boolean dibahas dalam cabang Logika Matematika Buku 06–07. Daftar pustaka inti: B. A. Davey &amp; H. A. Priestley, <em>Introduction to Lattices and Order</em>, ed. ke-2 (Cambridge Univ. Press, 2002); S. Givant &amp; P. Halmos, <em>Introduction to Boolean Algebras</em> (Springer, 2009); M. M. Mano &amp; M. D. Ciletti, <em>Digital Design</em>, ed. ke-5 (Pearson, 2013).</p>
<details><summary><h3>A. Data struktur Boolean</h3></summary>
<p><strong>Catatan:</strong> Himpunan kuasa P({1, 2}) memberi contoh terbatas tentang himpunan pembawa, operasi, dan konstanta aljabar Boolean. Contoh ini membantu mengenali struktur, tetapi bukan bukti bagi semua aljabar Boolean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyebut himpunan pembawa, dua operasi biner, operasi komplemen, serta konstanta 0 dan 1. Pembaca juga dapat memeriksa bahwa hasil operasi tetap berada dalam himpunan pembawa.</p>
<h4>Poin bahasan</h4>
<p>Kenali himpunan pembawa dan lima operasi atau konstanta; periksa ketertutupan operasi; bedakan struktur matematis dari ungkapan tertulis yang mewakilinya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aljabar Boolean B adalah kisi berbatas, distributif, dan berkomplemen dengan operasi ∧, ∨, komplemen a′, serta unsur 0 dan 1; pada struktur tak trivial, 0 ≠ 1. Untuk U = {1, 2}, tetapkan B = P(U), dengan 0 = ∅ dan 1 = U.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Daftarkan B = {∅, {1}, {2}, {1, 2}}. Langkah 2: Tafsirkan A ∧ C sebagai A ∩ C dan A ∨ C sebagai A ∪ C, serta A′ sebagai U\A. Langkah 3: Pastikan hasil irisan, gabungan, dan komplemen selalu anggota B, lalu kenali 0 = ∅ dan 1 = U.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = {1} dan C = {2}, A ∧ C = ∅, A ∨ C = {1, 2}, dan A′ = {2}; ketiganya anggota B. Latihan: Hitung komplemen {2} dalam U = {1, 2} (Kunci: {1}).</p>
<h4>Batas Cakupan</h4>
<p>Contoh himpunan kuasa hanya memperagakan definisi dan ketertutupan pada satu model. Sifat umum aljabar Boolean harus diturunkan dari aksioma, bukan disimpulkan dari contoh ini saja.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengenalkan unsur dan operasi yang dipakai pada identitas struktur berikutnya. Dalam contoh himpunan, operasi tersebut berupa irisan, gabungan, dan komplemen relatif terhadap U.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>B. Identitas struktur</h3></summary>
<p><strong>Catatan:</strong> Identitas komutatif, asosiatif, idempoten, dan penyerapan membantu menyederhanakan ungkapan operasi. Ilustrasi pada himpunan kuasa bukan pengganti pembuktian identitas untuk semua unsur aljabar Boolean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan komutativitas, keasosiatifan, idempoten, dan penyerapan. Pembaca juga dapat membedakan hukum dasar kisi dari hukum distributif.</p>
<h4>Poin bahasan</h4>
<p>Perhatikan urutan dan pengelompokan operasi; kenali identitas idempoten; gunakan penyerapan tanpa menganggapnya sebagai hukum distributif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk a, b ∈ B, berlaku a ∧ b = b ∧ a dan a ∨ b = b ∨ a, serta hukum asosiatif untuk masing-masing operasi. Hukum idempoten ialah a ∧ a = a dan a ∨ a = a, sedangkan hukum penyerapan ialah a ∧ (a ∨ b) = a dan a ∨ (a ∧ b) = a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Kenali bahwa a ≤ a ∨ b. Langkah 2: Karena a adalah batas bawah terbesar bagi a dan a ∨ b, peroleh a ∧ (a ∨ b) = a. Langkah 3: Gunakan cara serupa pada a ∧ b ≤ a untuk memperoleh a ∨ (a ∧ b) = a, lalu bedakan hasil ini dari distributivitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1, 2}), ambil A = {1} dan C = {2}; A ∩ (A ∪ C) = {1} ∩ {1, 2} = {1} = A. Latihan: Sederhanakan C ∪ (C ∩ A) untuk A = {1} dan C = {2} (Kunci: {2}).</p>
<h4>Batas Cakupan</h4>
<p>Identitas ini berlaku dalam aljabar Boolean, tetapi tidak berarti setiap kisi memenuhi distributivitas. Pemeriksaan satu contoh hanya menunjukkan kesesuaian contoh dengan identitas, bukan membuktikan hukum umum.</p>
<h4>Keterkaitan</h4>
<p>Identitas struktur menyediakan cara membaca operasi sebagai pertemuan dan gabungan kisi. Subbab berikutnya menelaah peran khusus unsur terkecil dan terbesar dalam operasi tersebut.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>C. Unsur terkecil dan terbesar</h3></summary>
<p><strong>Catatan:</strong> Aljabar Boolean berbatas memiliki unsur terkecil 0 dan unsur terbesar 1. Lambang 1 menyatakan unsur terbesar dalam struktur, bukan selalu bilangan satu atau himpunan singleton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji identitas operasi dengan 0 dan 1 serta menentukan kedua unsur pembatas dalam suatu model. Pembaca juga dapat membedakan unsur terbesar dari isi himpunan pembawa.</p>
<h4>Poin bahasan</h4>
<p>Gunakan 0 ≤ a ≤ 1; periksa hukum identitas dan hukum penyerap; tafsirkan lambang 0 dan 1 sesuai struktur yang sedang dibahas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur 0 adalah unsur terkecil dan 1 unsur terbesar, sehingga 0 ≤ a ≤ 1 untuk setiap a ∈ B. Akibatnya, a ∧ 1 = a, a ∨ 0 = a, a ∧ 0 = 0, dan a ∨ 1 = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan relasi urutan dan unsur terkecil serta terbesar dalam model. Langkah 2: Gunakan 0 ≤ a ≤ 1 untuk menghitung a ∧ 1 dan a ∨ 0. Langkah 3: Periksa hukum penyerap a ∧ 0 = 0 dan a ∨ 1 = 1, lalu tafsirkan lambangnya dalam model.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P(U), dengan U = {a, b, c} dan A = {a}, diperoleh 0 = ∅, 1 = {a, b, c}, A ∩ 1 = {a}, dan A ∪ 0 = {a}. Latihan: Tentukan 0 dan 1 pada P({x, y}) (Kunci: 0 = ∅ dan 1 = {x, y}).</p>
<h4>Batas Cakupan</h4>
<p>Pada himpunan kuasa, unsur terbesar adalah seluruh himpunan dasar U, sehingga nilainya bergantung pada U. Jangan menyamakan lambang 1 dengan singleton {1} tanpa memeriksa definisi model.</p>
<h4>Keterkaitan</h4>
<p>Hukum unsur pembatas mendukung pemeriksaan operasi sebelum sifat distributif dan komplemen dibahas. Dalam model himpunan kuasa, batas-batas itu masing-masing berupa ∅ dan U.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>D. Sifat distributif</h3></summary>
<p><strong>Catatan:</strong> Sifat distributif membedakan aljabar Boolean dari kisi berbatas berkomplemen yang tidak distributif. Kisi berlian M₃ menjadi contoh bahwa keberadaan komplemen saja tidak menjamin sifat Boolean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memeriksa hukum distributif dan menggunakan contoh penyangkal untuk menunjukkan bahwa suatu kisi tidak distributif. Pembaca dapat membedakan sifat distributif dari keberadaan komplemen.</p>
<h4>Poin bahasan</h4>
<p>Uji a ∧ (b ∨ c) = (a ∧ b) ∨ (a ∧ c); periksa peran komplemen secara terpisah; berikan perhitungan yang menunjukkan kegagalan distributivitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi distributif memenuhi a ∧ (b ∨ c) = (a ∧ b) ∨ (a ∧ c) untuk semua a, b, c, dan hukum dualnya. Dalam M₃, unsur 0 dan 1 mengapit tiga atom berbeda p, q, r; gabungan dua atom berbeda adalah 1 dan irisan dua atom berbeda adalah 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih tiga unsur dan hitung b ∨ c. Langkah 2: Hitung a ∧ (b ∨ c) serta kedua hasil kali a ∧ b dan a ∧ c. Langkah 3: Bandingkan kedua ruas; jika berbeda, kisi tersebut tidak distributif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam M₃, pilih a = p, b = q, dan c = r; p ∧ (q ∨ r) = p ∧ 1 = p, sedangkan (p ∧ q) ∨ (p ∧ r) = 0 ∨ 0 = 0. Latihan: Dalam kisi pentagon N₅ dengan 0 &lt; a &lt; b &lt; 1, c tak sebanding dengan a dan b, serta a ∨ c = 1 dan a ∧ c = 0, uji b, a, c (Kunci: b ∧ (a ∨ c) = b, sedangkan (b ∧ a) ∨ (b ∧ c) = a ≠ b).</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan pada M₃ hanya menunjukkan kegagalan distributivitas pada kisi tersebut, meskipun unsur-unsurnya berkomplemen. Untuk memastikan sifat suatu aljabar, hukum distributif harus berlaku umum bagi semua unsur.</p>
<h4>Keterkaitan</h4>
<p>Sifat distributif merupakan salah satu syarat penting dalam definisi aljabar Boolean. Subbab berikutnya membahas syarat lain, yaitu keberadaan komplemen bagi setiap unsur.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>E. Keberadaan komplemen</h3></summary>
<p><strong>Catatan:</strong> Dalam aljabar Boolean, setiap unsur a memiliki komplemen a′ yang memenuhi a ∧ a′ = 0 dan a ∨ a′ = 1. Contoh pada himpunan kuasa memperlihatkan makna syarat tersebut melalui komplemen relatif terhadap himpunan dasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan komplemen suatu unsur dalam model himpunan kuasa dan memeriksa dua persamaan yang mendefinisikannya. Pembaca juga dapat membedakan keberadaan komplemen dari pembuktian keunikannya.</p>
<h4>Poin bahasan</h4>
<p>Periksa bahwa irisan unsur dengan komplemennya adalah 0; pastikan gabungannya adalah 1; uji keberadaan komplemen untuk unsur yang dipilih.</p>
<h4>Definisi &amp; notasi</h4>
<p>Komplemen b bagi a dalam kisi berbatas memenuhi a ∧ b = 0 dan a ∨ b = 1. Untuk A ⊆ U, komplemen relatifnya ialah A′ = U\A, sehingga A ∩ A′ = ∅ dan A ∪ A′ = U.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan unsur a dan unsur 0 serta 1 dalam model. Langkah 2: Cari b yang memenuhi a ∧ b = 0. Langkah 3: Periksa a ∨ b = 1; jika kedua persamaan berlaku, b adalah komplemen a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1, 2}), komplemen A = {1} ialah {2}, sebab {1} ∩ {2} = ∅ dan {1} ∪ {2} = {1, 2}. Latihan: Tentukan komplemen {a, c} dalam U = {a, b, c} (Kunci: {b}).</p>
<h4>Batas Cakupan</h4>
<p>Contoh tersebut menunjukkan keberadaan komplemen pada himpunan kuasa, bukan bukti bahwa setiap kisi berbatas memiliki komplemen. Sifat Boolean memerlukan syarat komplemen dan distributivitas sekaligus.</p>
<h4>Keterkaitan</h4>
<p>Keberadaan komplemen melengkapi sifat distributif dan unsur pembatas dalam gambaran struktur Boolean. Keunikan komplemen dapat dibuktikan dengan menggunakan distributivitas bersama dua persamaan definisi komplemen.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
</details>
<details><summary><h2>Bab 2: Urutan yang ditentukan oleh operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan operasi aljabar Boolean dengan urutan parsial yang ditentukannya. Untuk a dan b dalam B, a ≤ b jika dan hanya jika a ∧ b = a, atau, secara ekuivalen, a ∨ b = b; unsur 0 dan 1 tetap unsur B, bukan bilangan pembanding.</p>

<details><summary><h3>A. Kesetaraan dua rumus urutan</h3></summary>
<p><strong>Catatan:</strong> Dua persamaan yang mendefinisikan urutan dapat saling diturunkan menggunakan hukum absorpsi. Contoh pada himpunan kuasa membantu memeriksa perhitungan, tetapi pembuktian berlaku untuk setiap aljabar Boolean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa a ∧ b = a setara dengan a ∨ b = b. Setiap arah dibuktikan terpisah agar kesimpulan tidak diasumsikan sejak awal.</p>
<h4>Poin bahasan</h4>
<p>Gunakan hukum absorpsi untuk membuktikan kedua implikasi, lalu simpulkan bahwa kedua rumus menentukan relasi yang sama. Perhatikan urutan unsur dalam persamaan dan jangan menyamakan relasi ini dengan perbandingan numerik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada aljabar Boolean B, definisikan a ≤ b apabila a ∧ b = a. Notasi a ∨ b = b merupakan kriteria setara, sedangkan ∧ dan ∨ menyatakan temu dan gabung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Andaikan a ∧ b = a, lalu gunakan hukum absorpsi untuk memperoleh (a ∧ b) ∨ b = b. Langkah 2: Dari persamaan itu, simpulkan a ∨ b = b. Langkah 3: Jika a ∨ b = b, maka a ∧ b = a ∧ (a ∨ b) = a, sehingga kedua kriteria setara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan kuasa {1, 2, 3}, A = {1} dan B = {1, 3} memenuhi A ∩ B = {1} dan A ∪ B = {1, 3}, jadi A ≤ B. Latihan: Uji A = {1, 2} dan B = {2, 3}; (Kunci: A ∩ B = {2} ≠ A dan A ∪ B = {1, 2, 3} ≠ B, maka A bukan ≤ B.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian hanya memakai hukum aljabar Boolean dan tidak mengandaikan bahwa unsur B berupa angka atau himpunan. Contoh himpunan kuasa merupakan model untuk memahami rumus, bukan batas penerapannya.</p>
<h4>Keterkaitan</h4>
<p>Bekal dari subbab ini ialah penggunaan hukum absorpsi untuk memeriksa kriteria urutan. Subbab B mengembangkan relasi tersebut menjadi urutan parsial dengan membuktikan refleksivitas, antisimetris, dan transitivitas.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 1, Bab 4; Givant &amp; Halmos (2009) Bab 3.</p>
</details>

<details><summary><h3>B. Urutan parsial dari temu</h3></summary>
<p><strong>Catatan:</strong> Relasi a ≤ b yang didefinisikan melalui a ∧ b = a memenuhi sifat urutan parsial. Refleksivitas, antisimetris, dan transitivitas masing-masing mengikuti hukum idempoten, komutatif, dan asosiatif temu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan ketiga sifat urutan parsial langsung dari hukum operasi temu. Contoh himpunan digunakan untuk menguji makna relasi, bukan menggantikan pembuktian aljabar.</p>
<h4>Poin bahasan</h4>
<p>Idempoten memberikan refleksivitas, komutatif memberikan antisimetris, dan asosiatif memberikan transitivitas. Pembuktian membedakan fungsi setiap hukum agar alasan bagi tiap sifat dapat dikenali.</p>
<h4>Definisi &amp; notasi</h4>
<p>Relasi pada B ditentukan oleh a ≤ b jika dan hanya jika a ∧ b = a. Urutan parsial adalah relasi yang refleksif, antisimetris, dan transitif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena a ∧ a = a, diperoleh a ≤ a. Langkah 2: Jika a ≤ b dan b ≤ a, maka a ∧ b = a dan b ∧ a = b; komutativitas memberi a = b. Langkah 3: Jika a ≤ b dan b ≤ c, maka a ∧ c = (a ∧ b) ∧ c = a ∧ (b ∧ c) = a, sehingga a ≤ c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan kuasa {p, q}, A = {p} dan B = {p, q} memenuhi A ∩ B = A, jadi A ≤ B; jika juga B ≤ A, maka kedua himpunan harus sama. Latihan: Buktikan transitivitas untuk A = {p}, B = {p, q}, C = {p, q, r}; (Kunci: A ∩ B = A dan B ∩ C = B, serta A ∩ C = A.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku bagi setiap aljabar Boolean, tanpa memerlukan tafsir unsur sebagai himpunan. Himpunan kuasa hanya memberi model konkret bagi operasi temu.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan kriteria urutan yang ekuivalen, sedangkan hasil subbab ini memastikan bahwa relasi tersebut benar-benar urutan parsial. Subbab C memakai relasi itu untuk menafsirkan temu dan gabung sebagai batas.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 1, Bab 4; Givant &amp; Halmos (2009) Bab 3.</p>
</details>

<details><summary><h3>C. Temu dan gabung sebagai batas</h3></summary>
<p><strong>Catatan:</strong> Dalam urutan yang ditentukan oleh operasi, a ∧ b adalah batas bawah terbesar bagi a dan b, sedangkan a ∨ b adalah batas atas terkecilnya. Pernyataan ini menjelaskan hubungan antara operasi dan sifat urutan, bukan sekadar memberi nama lain bagi operasi tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa bahwa hasil temu dan gabung memenuhi sifat ekstrem yang menentukan batas. Pembuktian mencakup sifat batas dan perbandingan dengan semua batas lain.</p>
<h4>Poin bahasan</h4>
<p>Buktikan bahwa a ∧ b berada di bawah kedua unsur dan bahwa setiap batas bawah berada di bawahnya. Gunakan argumen dual untuk a ∨ b sebagai batas atas terkecil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur m adalah batas bawah a dan b jika m ≤ a serta m ≤ b; m terbesar jika setiap batas bawah x memenuhi x ≤ m. Batas atas dan batas atas terkecil didefinisikan secara dual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan m = a ∧ b; hukum idempoten memberi m ∧ a = m dan m ∧ b = m, jadi m ≤ a dan m ≤ b. Langkah 2: Jika x ≤ a dan x ≤ b, maka x ∧ m = (x ∧ a) ∧ b = x, sehingga x ≤ m. Langkah 3: Dengan argumen dual, a ∨ b merupakan batas atas dan setiap batas atas bersama berada di atasnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk A = {1, 2} dan B = {2, 3}, pada himpunan kuasa {1, 2, 3, 4}, batas bawah bersama adalah ∅ dan {2}; batas bawah terbesar ialah {2}. Gabungnya {1, 2, 3} menjadi batas atas terkecil. Latihan: Tentukan batas bawah terbesar dan batas atas terkecil bagi {1} dan {1, 3}; (Kunci: keduanya adalah {1} untuk temu dan {1, 3} untuk gabung.)</p>
<h4>Batas Cakupan</h4>
<p>Batas dicari dalam aljabar B yang sedang dibahas. Jika himpunan pembawa diperbesar, unsur tambahan dapat menjadi kandidat batas, sehingga konteks perlu dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Subbab B memberi sifat urutan yang dipakai dalam pemeriksaan batas. Subbab D menggunakan makna urutan tersebut untuk membuktikan bahwa temu dan gabung monoton terhadap setiap argumen.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 1, Bab 4; Givant &amp; Halmos (2009) Bab 3.</p>
</details>

<details><summary><h3>D. Sifat monoton operasi</h3></summary>
<p><strong>Catatan:</strong> Temu dan gabung mempertahankan urutan ketika argumen lain dipertahankan tetap. Sifat monoton tidak berarti bahwa relasi ketat selalu dipertahankan, sebab operasi dapat menghasilkan nilai yang sama untuk argumen berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan monotonisitas temu dan gabung dengan menggunakan definisi urutan. Pembaca juga mampu membedakan kesimpulan monoton dari kesimpulan yang lebih kuat tentang urutan ketat.</p>
<h4>Poin bahasan</h4>
<p>Untuk temu, gunakan bahwa hasilnya berada di bawah kedua argumen; untuk gabung, gunakan bahwa hasilnya berada di atas keduanya. Argumen berlaku pada setiap unsur tetap c dalam B.</p>
<h4>Definisi &amp; notasi</h4>
<p>Operasi f monoton jika a ≤ b mengakibatkan f(a) ≤ f(b). Bentuk yang dibahas ialah a ∧ c ≤ b ∧ c dan a ∨ c ≤ b ∨ c, dengan c tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari a ≤ b, unsur a ∧ c berada di bawah a dan c, sehingga juga berada di bawah b dan c. Langkah 2: Karena b ∧ c adalah batas bawah terbesar b dan c, diperoleh a ∧ c ≤ b ∧ c. Langkah 3: Secara dual, b ∨ c merupakan batas atas a dan c, sehingga a ∨ c ≤ b ∨ c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil A = {1}, B = {1, 2}, dan C = {2, 3}; maka A ⊆ B, A ∩ C = ∅ ⊆ {2} = B ∩ C, dan A ∪ C = {1, 2, 3} = B ∪ C. Latihan: Ambil A = ∅, B = {1}, C = {2}; periksa apakah temu mempertahankan pertidaksamaan ketat; (Kunci: A ⊊ B, tetapi A ∩ C = B ∩ C = ∅, jadi tidak selalu ketat.)</p>
<h4>Batas Cakupan</h4>
<p>Unsur c dipertahankan tetap dan tidak diasumsikan bahwa pemetaan a ↦ a ∧ c atau a ↦ a ∨ c bersifat satu-ke-satu. Karena itu, monotonisitas tidak menjamin bahwa unsur berbeda tetap berbeda.</p>
<h4>Keterkaitan</h4>
<p>Hasil batas pada subbab C menjadi dasar ringkas untuk membandingkan temu dan gabung. Subbab E memakai definisi urutan serta komplemen untuk memberi kriteria lain yang setara dengan a ≤ b.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 1, Bab 4; Givant &amp; Halmos (2009) Bab 3.</p>
</details>

<details><summary><h3>E. Urutan setara dengan syarat peniadaan</h3></summary>
<p><strong>Catatan:</strong> Dalam aljabar Boolean, a ≤ b jika dan hanya jika a ∧ b′ = 0, dengan b′ komplemen b. Kriteria dualnya adalah a′ ∨ b = 1; kedua bentuk memeriksa urutan melalui hubungan unsur dan komplemennya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguraikan a menggunakan b dan komplemennya, lalu membuktikan kriteria a ≤ b jika dan hanya jika a ∧ b′ = 0. Pembaca dapat memeriksa syarat tersebut pada contoh terhitung.</p>
<h4>Poin bahasan</h4>
<p>Gunakan hukum distributif dan b ∨ b′ = 1 untuk menguraikan a. Jika komponen a ∧ b′ lenyap, a berada di bawah b; sebaliknya, urutan memaksa komponen itu sama dengan 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Komplemen b ditulis b′ dan memenuhi b ∧ b′ = 0 serta b ∨ b′ = 1. Kriteria yang dibuktikan ialah a ≤ b jika dan hanya jika a ∧ b′ = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Distribusikan a terhadap b ∨ b′ untuk memperoleh a = a ∧ (b ∨ b′) = (a ∧ b) ∨ (a ∧ b′). Langkah 2: Jika a ∧ b′ = 0, persamaan itu memberi a = a ∧ b, jadi a ≤ b. Langkah 3: Jika a ≤ b, monotonisitas memberi a ∧ b′ ≤ b ∧ b′ = 0, sehingga a ∧ b′ = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan kuasa U = {1, 2, 3, 4}, ambil A = {2} dan B = {1, 2}; karena B′ = {3, 4}, A ∩ B′ = ∅ dan A ⊆ B. Latihan: Uji C = {2, 4} terhadap B yang sama; (Kunci: C ∩ B′ = {4} ≠ ∅, jadi C bukan bagian dari B.)</p>
<h4>Batas Cakupan</h4>
<p>Komplemen ditentukan relatif terhadap unsur terbesar 1 atau, dalam model himpunan, terhadap semesta U yang dinyatakan. Mengubah semesta dapat mengubah komplemen dan hasil pemeriksaan.</p>
<h4>Keterkaitan</h4>
<p>Subbab D menyediakan sifat monotonisitas yang membantu menunjukkan bahwa a ∧ b′ berada di bawah 0. Hasil ini melengkapi dua kriteria urutan pada subbab A dan dapat dipakai untuk menguji hubungan urutan melalui komplemen.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 1, Bab 4; Givant &amp; Halmos (2009) Bab 3.</p>
</details>
</details>
<details><summary><h2>Bab 3: Keunikan Komplemen dan Hukum De Morgan</h2></summary>
<p><strong>Catatan:</strong> Keunikan komplemen dibuktikan dengan distributivitas, bukan hanya dengan adanya elemen terkecil dan terbesar. Dalam bab ini, b dan c adalah komplemen a jika a∧b=a∧c=0 serta a∨b=a∨c=1; jangan simpulkan bahwa komplemen tunggal berlaku pada setiap kisi yang memiliki komplemen.</p>
<details><summary><h3>A. Bukti keunikan</h3></summary>
<p><strong>Catatan:</strong> Jika b dan c sama-sama komplemen a dalam aljabar Boolean, distributivitas menunjukkan b=b∧c dan c=b∧c, sehingga b=c. Contoh himpunan membantu membaca bukti, tetapi tidak menggantikan pembuktian umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa dua komplemen dari unsur yang sama harus setara dengan memakai identitas dan distributivitas.</p>
<h4>Poin bahasan</h4>
<p>Gunakan a∨c=1 untuk menulis b=b∧(a∨c); uraikan dengan distributivitas, lalu ulangi argumen dengan menukar b dan c.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur b merupakan komplemen a jika a∧b=0 dan a∨b=1. Dalam pembuktian, b dan c keduanya memenuhi syarat tersebut, sedangkan 0 dan 1 adalah unsur terkecil dan terbesar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis b=b∧1=b∧(a∨c). Langkah 2: Distribusikan untuk memperoleh b=(b∧a)∨(b∧c)=0∨(b∧c)=b∧c. Langkah 3: Tukar b dan c sehingga c=b∧c, lalu simpulkan b=c.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam himpunan kuasa {u,v,w}, komplemen A={u,w} ialah {v}; jika C juga komplemen A, maka C=C∩(A∪{v})=C∩{v}, sehingga C⊆{v}. Latihan: Gunakan C∪A={u,v,w} untuk memperoleh {v}⊆C dan simpulkan C={v} (Kunci: Karena v∈C∪A dan v∉A, maka v∈C).</p>
<h4>Batas Cakupan</h4>
<p>Keberadaan komplemen diasumsikan dari struktur aljabar Boolean; keunikannya diturunkan, bukan ditambahkan sebagai aksioma baru. Distributivitas diperlukan dalam argumen ini.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi dasar pembuktian komplemen ganda, pembalikan urutan, dan hukum De Morgan. Jangan memakai hasil tersebut untuk kisi berkomplemen yang tidak diketahui distributif.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>B. Komplemen ganda</h3></summary>
<p><strong>Catatan:</strong> Setelah keunikan komplemen dibuktikan, dapat ditunjukkan bahwa komplemen dari komplemen a adalah a sendiri. Pertukaran 0 dan 1 merupakan konsekuensi langsung definisi, bukan pengganti pembuktian umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan sifat involutif pemetaan komplemen dan menentukan komplemen unsur terkecil serta terbesar.</p>
<h4>Poin bahasan</h4>
<p>Komutativitas menunjukkan a sebagai komplemen a′; keunikan kemudian memberikan (a′)′=a. Definisi juga menentukan 0′=1 dan 1′=0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Notasi a′ menyatakan komplemen tunggal a. Sifat involutif berarti menerapkan pemetaan komplemen dua kali mengembalikan unsur semula.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari a∧a′=0 dan a∨a′=1, gunakan komutativitas untuk memperoleh a′∧a=0 dan a′∨a=1. Langkah 2: Jadi a merupakan komplemen a′. Langkah 3: Dengan keunikan komplemen, simpulkan (a′)′=a; dari definisi diperoleh 0′=1 dan 1′=0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam himpunan kuasa {u,v}, jika A={u}, maka A′={v} dan A″={u}; selain itu, ∅′={u,v} dan {u,v}′=∅. Latihan: Tentukan komplemen ganda B={v} dan verifikasi hasilnya (Kunci: B′={u}, sehingga B″={v}).</p>
<h4>Batas Cakupan</h4>
<p>Keunikan komplemen dari subbab sebelumnya dipakai untuk menyimpulkan involusi. Contoh dua unsur hanya mengilustrasikan sifat, bukan membuktikannya bagi semua aljabar Boolean.</p>
<h4>Keterkaitan</h4>
<p>Involusi diperlukan untuk membuktikan arah balik pada pembalikan urutan. Sifat ini juga membantu mengubah pernyataan tentang komplemen menjadi pernyataan tentang unsur semula.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>C. Pembalikan urutan</h3></summary>
<p><strong>Catatan:</strong> Pemetaan komplemen membalik urutan: jika a≤b, maka b′≤a′. Hasil ini menyatakan anti-isomorfisme pada aljabar Boolean, bukan pemetaan yang mempertahankan urutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa komplemen membalik urutan serta memperoleh arah balik menggunakan sifat involutif.</p>
<h4>Poin bahasan</h4>
<p>Dari a≤b, tunjukkan b′∧a=0 lalu b′≤a′. Sebaliknya, gunakan involusi untuk memperoleh a≤b dari b′≤a′.</p>
<h4>Definisi &amp; notasi</h4>
<p>Relasi a≤b berarti a∧b=a, dan komplemen ditulis dengan tanda prima. Pembalikan urutan berarti a≤b tepat jika b′≤a′.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari a≤b, monotonisitas meet memberi b′∧a≤b′∧b=0, sehingga b′∧a=0. Langkah 2: Karena b′∧a=0, hukum penyerapan dan distributivitas memberi b′=b′∧(a∨a′)=b′∧a′, maka b′≤a′. Langkah 3: Terapkan hasil yang sama pada b′≤a′ dan gunakan involusi untuk memperoleh a≤b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan kuasa {u,v,w}, A={u}⊆B={u,v}, sedangkan B′={w}⊆A′={v,w}. Latihan: Untuk A={u,v} dan B={u,v,w}, hitung komplemen dan periksa pembalikan urutan (Kunci: B′=∅ dan A′={w}, sehingga B′⊆A′).</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku dalam aljabar Boolean dengan komplemen relatif terhadap unsur terbesar yang tetap. Komplemen bukan pemetaan monoton biasa karena arah urutan berbalik.</p>
<h4>Keterkaitan</h4>
<p>Pembalikan urutan memperkuat pemahaman tentang komplemen, tetapi hukum De Morgan dibuktikan langsung dengan memeriksa dua syarat komplemen. Involusi dari subbab sebelumnya diperlukan untuk arah balik.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>D. Hukum De Morgan untuk meet</h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan (a∧b)′=a′∨b′, tunjukkan bahwa a′∨b′ memenuhi kedua syarat sebagai komplemen a∧b. Kesamaan diperoleh dari keunikan komplemen dan distributivitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan hukum De Morgan dengan menguji meet nol dan join satu bagi calon komplemen.</p>
<h4>Poin bahasan</h4>
<p>Calon komplemen a∧b adalah a′∨b′. Setelah dua persamaan syarat komplemen dibuktikan, keunikan memberikan rumus De Morgan; bentuk dual diperoleh dengan pertukaran meet dan join.</p>
<h4>Definisi &amp; notasi</h4>
<p>Meet ditulis ∧, join ditulis ∨, dan komplemen unsur x ditulis x′. Unsur c merupakan komplemen x tepat jika x∧c=0 dan x∨c=1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan c=a′∨b′. Langkah 2: Distribusikan untuk memperoleh (a∧b)∧c=(a∧b∧a′)∨(a∧b∧b′)=0. Langkah 3: Gunakan dualitas distributif, (a∧b)∨c=(a∨c)∧(b∨c)=1, sehingga c=(a∧b)′.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan kuasa {u,v,w,z}, ambil A={u,v} dan B={v,w}; maka (A∩B)′={u,w,z}=A′∪B′. Latihan: Hitung kedua sisi (A∪B)′=A′∩B′ untuk pasangan itu (Kunci: A∪B={u,v,w}, sehingga kedua sisi sama dengan {z}).</p>
<h4>Batas Cakupan</h4>
<p>Distributivitas digunakan untuk menunjukkan syarat meet nol dan join satu. Tanda prima adalah operasi komplemen, bukan operasi yang didistribusikan seperti penjumlahan.</p>
<h4>Keterkaitan</h4>
<p>Keunikan komplemen dari subbab A mengubah pemeriksaan dua syarat menjadi persamaan. Rumus dual diperoleh dengan menukar meet dan join serta menukar 0 dan 1.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>E. Contoh ketidakunikan</h3></summary>
<p><strong>Catatan:</strong> Kisi M₃ menunjukkan bahwa komplemen tidak selalu tunggal jika distributivitas tidak berlaku. Contoh ini menjelaskan mengapa syarat distributivitas dalam bukti keunikan penting.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menemukan dua komplemen berbeda bagi satu unsur pada M₃ dan mengenali kegagalan distributivitas.</p>
<h4>Poin bahasan</h4>
<p>Kisi M₃ memiliki unsur terkecil 0, unsur terbesar 1, dan tiga atom a, b, c yang berbeda. Setiap dua atom berbeda memiliki meet 0 dan join 1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Komplemen x adalah unsur y dengan x∧y=0 dan x∨y=1. M₃ adalah kisi dengan lima unsur 0, 1, a, b, c, dengan ketiga atom saling tak sebanding.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih atom a dan dua atom lain b serta c. Langkah 2: Periksa a∧b=a∧c=0 dan a∨b=a∨c=1. Langkah 3: Karena b≠c, a memiliki lebih dari satu komplemen; selain itu, a∧(b∨c)=a sedangkan (a∧b)∨(a∧c)=0, sehingga distributivitas gagal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada M₃, b dan c sama-sama komplemen a, tetapi b≠c; perhitungan distributivitas pada subbab ini memberi a≠0. Latihan: Hitung b∨c dan bandingkan a∧(b∨c) dengan (a∧b)∨(a∧c) (Kunci: b∨c=1; hasilnya a dan 0, jadi keduanya berbeda).</p>
<h4>Batas Cakupan</h4>
<p>M₃ bukan aljabar Boolean karena tidak distributif. Contoh ini tidak membantah keunikan komplemen dalam aljabar Boolean, yang memenuhi syarat distributivitas.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menegaskan bahwa distributivitas pada subbab A bukan syarat yang dapat dihilangkan. Gunakan M₃ sebagai saksi ketidakunikan, bukan sebagai model aljabar Boolean.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4; Givant &amp; Halmos (2009) Bab 2, Bab 4.</p>
</details>
</details>
<details><summary><h2>Bab 4: Dualitas Boolean</h2></summary>
<p><strong>Catatan:</strong> Dualitas menukar operasi ∧ dengan ∨ serta 0 dengan 1, sementara komplemen tetap dipertahankan. Bab ini membahas dualitas struktur kisi Boolean, bukan semantik sistem pembuktian proposisional.</p>
<details><summary><h3>A. Aksioma dual</h3></summary>
<p><strong>Catatan:</strong> Kisi dual Bᵒᵖ membalik urutan dan menukar peran batas bawah serta batas atas. Penukaran ini membantu memeriksa mengapa struktur Boolean tetap memenuhi aksioma yang sesuai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan operasi dan batas pada Bᵒᵖ serta menjelaskan mengapa Bᵒᵖ tetap merupakan aljabar Boolean. Pembaca juga mampu membedakan penukaran operasi dari perubahan unsur.</p>
<h4>Poin bahasan</h4>
<p>• Urutan dibalik; • hasil kali kisi dan gabungan bertukar; • batas 0 dan 1 bertukar; • aksioma Boolean tetap berlaku.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Bᵒᵖ, a∧ᵒᵖb=a∨b dan a∨ᵒᵖb=a∧b; batas bawahnya 1 dan batas atasnya 0. Komplemen a tetap a′, sebab a∧a′=0 dan a∨a′=1 dalam B menghasilkan persamaan komplemen yang sesuai setelah operasi dan batas ditukar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tukar ∧ dengan ∨ serta 0 dengan 1. Langkah 2: Periksa aksioma kisi, distributivitas, dan persamaan komplemen dalam urutan terbalik. Langkah 3: Simpulkan bahwa Bᵒᵖ Boolean karena semua aksioma hasil penukaran dipenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: pada B={0,1}, ambil a=0; dalam Bᵒᵖ berlaku a∧ᵒᵖa′=0∨1=1, yaitu batas bawah Bᵒᵖ, dan a∨ᵒᵖa′=0∧1=0, yaitu batas atasnya. Latihan: hitung kedua operasi itu untuk a=1 (Kunci: 1∧ᵒᵖ0=1 dan 1∨ᵒᵖ0=0).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan mengasumsikan B adalah aljabar Boolean berbatas dan distributif dengan komplemen. Struktur yang gagal memenuhi salah satu aksioma tidak termasuk dalam kesimpulan ini.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjadi dasar untuk menghasilkan identitas dual dan membuktikan sifat komplemen. Penukaran harus diterapkan konsisten pada seluruh persamaan, termasuk batas dan operasi.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 4; Davey &amp; Priestley (2002) Bab 1, Bab 4.</p>
</details>
<details><summary><h3>B. Menghasilkan identitas dual</h3></summary>
<p><strong>Catatan:</strong> Identitas dual diperoleh dengan menukar operasi dan konstanta pada kedua sisi persamaan. Variabel tidak diganti dengan komplemennya, dan setiap langkah pembuktian harus ditransformasikan secara konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghasilkan identitas dual dari identitas Boolean yang diketahui. Pembaca juga dapat menerangkan mengapa identitas hasil penukaran berlaku.</p>
<h4>Poin bahasan</h4>
<p>• Menukar ∧ dan ∨; • menukar 0 dan 1; • mempertahankan variabel; • memeriksa setiap langkah pembuktian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dual suatu suku diperoleh dengan mengganti setiap ∧ menjadi ∨, setiap ∨ menjadi ∧, setiap 0 menjadi 1, dan setiap 1 menjadi 0. Misalnya, dual a∧1=a ialah a∨0=a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis identitas asal beserta seluruh variabelnya. Langkah 2: Tukar semua operasi dan konstanta secara serentak pada kedua sisi. Langkah 3: Gunakan dualitas aksioma untuk memastikan identitas baru berlaku dalam setiap aljabar Boolean.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: untuk A={1} dan U={1,2}, A∩U={1}; identitas dualnya A∪∅={1}. Latihan: dualkan A∪∅=A dan hitung kedua sisi untuk A={2} (Kunci: A∩U=A; kedua sisi bernilai {2}).</p>
<h4>Batas Cakupan</h4>
<p>Aturan ini berlaku untuk identitas yang diturunkan dari aksioma Boolean dan pembuktiannya. Penukaran simbol yang tidak mencakup seluruh persamaan atau langkah alasan tidak menjamin hasil yang benar.</p>
<h4>Keterkaitan</h4>
<p>Aksioma dual pada subbab sebelumnya membenarkan prosedur penukaran ini. Identitas yang dihasilkan menjadi bekal untuk menggunakan hukum De Morgan dan memeriksa arah urutan.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 4; Davey &amp; Priestley (2002) Bab 1, Bab 4.</p>
</details>
<details><summary><h3>C. Anti-isomorfisme oleh komplemen</h3></summary>
<p><strong>Catatan:</strong> Pemetaan komplemen menukar gabungan dengan irisan, serta membalik urutan. Karena pemetaan ini menukar 0 dan 1, pemetaan tersebut bukan homomorfisme Boolean yang mempertahankan batas pada urutan asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan hukum De Morgan untuk menunjukkan (a∨b)′=a′∧b′. Pembaca juga dapat menjelaskan bahwa pemetaan komplemen merupakan bijeksi yang membalik urutan.</p>
<h4>Poin bahasan</h4>
<p>• Hukum De Morgan; • komplemen sebagai involusi; • pembalikan urutan; • pertukaran batas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tetapkan C(a)=a′. Hukum De Morgan menyatakan (a∨b)′=a′∧b′ dan (a∧b)′=a′∨b′; selain itu, (a′)′=a, sehingga C merupakan bijeksi dari B ke B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan hukum De Morgan pada gabungan atau irisan. Langkah 2: Gunakan (a′)′=a untuk menunjukkan bahwa C memiliki invers yang sama. Langkah 3: Periksa bahwa C(0)=1 dan C(1)=0, sehingga operasi serta batas bertukar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: pada himpunan semesta U={1,2,3}, ambil A={1} dan B={1,2}; (A∪B)ᶜ={3}, sedangkan Aᶜ∩Bᶜ={2,3}∩{3}={3}. Latihan: hitung kedua sisi untuk A={2}, B={3} (Kunci: keduanya {1}).</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian menggunakan hukum De Morgan dan sifat involusi dalam aljabar Boolean. Kesimpulan tidak menyatakan bahwa komplemen mempertahankan operasi atau batas pada urutan asal.</p>
<h4>Keterkaitan</h4>
<p>Identitas dual dari subbab sebelumnya menyediakan cara memeriksa hukum De Morgan. Pembalikan urutan oleh komplemen menjadi dasar untuk menurunkan ketaksamaan dual.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 4; Davey &amp; Priestley (2002) Bab 1, Bab 4.</p>
</details>
<details><summary><h3>D. Ketaksamaan dual</h3></summary>
<p><strong>Catatan:</strong> Prinsip dualitas membalik arah ketaksamaan dengan menukar operasi ∧ dan ∨ serta menukar konstanta 0 dan 1. Pada aljabar dual Bᵒᵖ, setiap pertidaksamaan x ≤ y berubah menjadi x ≥ y, sehingga ketaksamaan dasar seperti a ∧ b ≤ a langsung melahirkan dualnya a ∨ b ≥ a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menurunkan ketaksamaan dual dari suatu ketaksamaan Boolean melalui pertukaran operasi ∧ dan ∨ serta pembalikan relasi urutan. Pembaca juga dapat memverifikasi pasangan ketaksamaan dual tersebut pada model himpunan kuasa.</p>
<h4>Poin bahasan</h4>
<p>• Pertukaran ∧ dan ∨ pada ketaksamaan; • pembalikan arah ≤ menjadi ≥ dalam Bᵒᵖ; • pasangan dual batas bawah a ∧ b ≤ a dan batas atas a ≤ a ∨ b; • dualitas sifat monoton.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam aljabar Boolean B, relasi x ≤ y setara dengan x ∧ y = x dan x ∨ y = y. Pernyataan dual diperoleh dengan mengganti ∧ ↔ ∨, 0 ↔ 1, dan ≤ ↔ ≥.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil ketaksamaan yang sah di semua aljabar Boolean, misalnya a ∧ b ≤ a. Langkah 2: Tukar setiap ∧ dengan ∨ dan balik arah ≤ menjadi ≥ untuk memperoleh a ∨ b ≥ a. Langkah 3: Uji kedua ketaksamaan pada pasangan himpunan atau elemen konkret.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: pada U={1,2,3}, ambil A={1,2} dan B={2,3}; ketaksamaan asal memberi A∩B={2}⊆{1,2}=A, sedangkan dualnya memberi A∪B={1,2,3}⊇{1,2}=A. Latihan: tuliskan dual dari ketaksamaan jika a ≤ b maka a ∧ c ≤ b ∧ c (Kunci: jika a ≥ b maka a ∨ c ≥ b ∨ c, atau dengan menjaga ≤: jika a ≤ b maka a ∨ c ≤ b ∨ c).</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya membahas dualitas ketaksamaan melalui pertukaran operasi dan relasi urutan, bukan pembalikan urutan oleh komplemen (a ≤ b ⇔ b′ ≤ a′) yang telah dibahas pada Bab 3C.</p>
<h4>Keterkaitan</h4>
<p>Anti-isomorfisme menuju Bᵒᵖ pada subbab sebelumnya menjadi dasar pembalikan tanda urutan di sini. Subbab berikutnya memakai prinsip dualitas ini untuk mengaudit pembuktian identitas.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 4; Davey &amp; Priestley (2002) Bab 1, Bab 4.</p>
</details>
<details><summary><h3>E. Audit argumen dual</h3></summary>
<p><strong>Catatan:</strong> Audit argumen dual memastikan setiap operasi, konstanta, persamaan, dan alasan dalam pembuktian asal memiliki pasangan dual yang benar. Mengganti beberapa tanda saja tidak cukup untuk membuktikan identitas baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memetakan suatu pembuktian ke argumen dual dan memeriksa setiap langkahnya. Pembaca dapat membedakan transformasi yang sah dari penggantian simbol secara acak.</p>
<h4>Poin bahasan</h4>
<p>• Mengaudit setiap langkah; • memakai aksioma dual; • menjaga variabel; • memeriksa hasil akhir secara mandiri.</p>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi dual diterapkan pada keseluruhan persamaan dan alasan, bukan hanya pada kesimpulan. Jika satu langkah menggunakan distributivitas, langkah pasangannya harus menggunakan hukum distributivitas dual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uraikan bukti menjadi persamaan dan alasan yang digunakan. Langkah 2: Tukar ∧ dengan ∨ serta 0 dengan 1 pada setiap persamaan. Langkah 3: Cocokkan setiap alasan dengan aksioma atau identitas dual, lalu periksa kesimpulannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: dari b∧(a∨c), dualnya ialah b∨(a∧c); dengan b=1, a=0, c=1, nilai suku asal ialah 1∧(0∨1)=1 dan nilai dualnya 1∨(0∧1)=1. Latihan: dualkan b∨(a∧c) dan hitung untuk nilai yang sama (Kunci: b∧(a∨c)=1).</p>
<h4>Batas Cakupan</h4>
<p>Audit ini memeriksa konsistensi dualitas dalam aljabar Boolean, bukan menggantikan pembuktian setiap identitas asal. Setiap penggunaan aksioma tetap harus dinyatakan atau dapat dikenali dengan jelas.</p>
<h4>Keterkaitan</h4>
<p>Seluruh subbab sebelumnya menyediakan aturan yang diperlukan untuk audit: penukaran aksioma, pembentukan identitas dual, hukum komplemen, dan pembalikan urutan. Prinsip yang sama dapat dipakai saat memeriksa pembuktian pada topik aljabar Boolean berikutnya.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 4; Davey &amp; Priestley (2002) Bab 1, Bab 4.</p>
</details>
</details>
<details><summary><h2>Bab 5: Homomorfisme Boolean</h2></summary>
<p><strong>Catatan:</strong> Homomorfisme Boolean mempertahankan operasi ∧ dan ∨ serta konstanta 0 dan 1; pelestarian komplemen mengikuti keunikan komplemen. Struktur yang dibahas berupa aljabar Boolean berbatas, distributif, dan berkomplemen; pengecualian untuk kuosien satu unsur dinyatakan bila diperlukan.</p>
<details><summary><h3>A. Pelestarian operasi</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan data yang harus dipertahankan oleh homomorfisme Boolean dan menunjukkan akibatnya bagi komplemen. Pemetaan konstan bernilai 0 ke aljabar Boolean tak trivial hanya menjadi contoh kegagalan, bukan bukti umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji pelestarian ∧, ∨, 0, dan 1 oleh pemetaan f:B→C. Pembaca juga dapat menurunkan f(a′)=f(a)′ dari keunikan komplemen.</p>
<h4>Poin bahasan</h4>
<p>Uji persamaan f(a∧b)=f(a)∧f(b) dan f(a∨b)=f(a)∨f(b), lalu periksa f(0)=0 dan f(1)=1. Pelestarian komplemen bukan syarat tambahan karena mengikuti persamaan tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisme Boolean f:B→C mempertahankan kedua operasi kisi dan kedua konstanta batas. Lambang a′ menyatakan komplemen a, sedangkan f(a)′ menyatakan komplemen citranya di C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa pelestarian ∧, ∨, 0, dan 1. Langkah 2: Hitung f(a)∧f(a′)=f(0)=0 dan f(a)∨f(a′)=f(1)=1. Langkah 3: Gunakan keunikan komplemen di C untuk memperoleh f(a′)=f(a)′.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk C={0,1}, pemetaan konstan f(x)=0 memenuhi f(0)=0, tetapi f(1)=0≠1, sehingga bukan homomorfisme Boolean. Latihan: Jika f mempertahankan operasi dan konstanta, tentukan f(a′). (Kunci: f(a′)=f(a)′.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen menggunakan struktur Boolean berbatas dan keunikan komplemen. Contoh pemetaan konstan hanya menunjukkan bahwa kegagalan menjaga 1 dapat menggagalkan syarat homomorfisme.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini digunakan pada subbab B untuk membuktikan sifat monoton, kemudian pada subbab C untuk membahas ker0 f. Pemeriksaan operasi dan konstanta tidak boleh diganti dengan dugaan berdasarkan satu contoh.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>B. Kemonotonan terhadap urutan parsial</h3></summary>
<p><strong>Catatan:</strong> Setiap homomorfisme Boolean monoton terhadap urutan parsial. Sebaliknya, pemetaan monoton saja belum tentu mempertahankan operasi atau konstanta, sehingga kedua sifat itu harus dibedakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan hubungan a≤b untuk membuktikan f(a)≤f(b). Pembaca dapat membedakan akibat homomorfisme dari syarat monoton semata.</p>
<h4>Poin bahasan</h4>
<p>Dalam aljabar Boolean, a≤b setara dengan a∧b=a. Menerapkan f pada persamaan itu menghasilkan hubungan urutan yang sama bagi citra.</p>
<h4>Definisi &amp; notasi</h4>
<p>Urutan parsial ditentukan oleh a≤b jika dan hanya jika a∧b=a. Pemetaan f monoton jika a≤b mengakibatkan f(a)≤f(b).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis a≤b sebagai a∧b=a. Langkah 2: Terapkan f sehingga f(a)∧f(b)=f(a). Langkah 3: Gunakan definisi urutan pada C untuk menyimpulkan f(a)≤f(b).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk himpunan A={1} dan B={1,2}, berlaku A⊆B; pemetaan yang mempertahankan irisan mengirim hubungan ini menjadi f(A)⊆f(B). Latihan: Dari a∧b=a, simpulkan hubungan citra untuk homomorfisme f. (Kunci: f(a)≤f(b).)</p>
<h4>Batas Cakupan</h4>
<p>Bukti hanya menunjukkan bahwa homomorfisme Boolean bersifat monoton. Tidak disimpulkan bahwa setiap pemetaan monoton merupakan homomorfisme atau mempertahankan komplemen.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi bekal untuk menunjukkan bahwa ker0 f tertutup ke bawah pada subbab C. Sifat monoton juga membantu menerangkan mengapa unsur di bawah unsur kernel tetap berada dalam kernel.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>C. Kernel sebagai ideal</h3></summary>
<p><strong>Catatan:</strong> Kernel nol homomorfisme, ditulis ker0 f, adalah himpunan unsur yang dipetakan ke 0. Kernel ini merupakan ideal: memuat 0, tertutup ke bawah, dan tertutup terhadap gabungan berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk ker0 f={a∈B:f(a)=0} dan memeriksa sifat idealnya. Pembaca juga dapat membedakan kernel nol dari relasi kernel pada pasangan unsur.</p>
<h4>Poin bahasan</h4>
<p>Karena f(0)=0, unsur 0 berada dalam kernel. Kemonotonan memberi ketertutupan ke bawah, sedangkan pelestarian ∨ memberi ketertutupan terhadap gabungan berhingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk homomorfisme f:B→C, ker0 f={a∈B:f(a)=0}. Ideal adalah himpunan yang memuat 0, tertutup ke bawah, dan tertutup terhadap ∨ berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil a∈ker0 f dan x≤a; monotonisitas memberi f(x)≤f(a)=0, jadi x∈ker0 f. Langkah 2: Untuk a,b∈ker0 f, hitung f(a∨b)=0∨0=0. Langkah 3: Catat bahwa 0∈ker0 f, sehingga semua syarat ideal terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada f:P({1,2})→P({2}) dengan f(A)=A∩{2}, ker0 f={∅,{1}}; himpunan ini tertutup ke bawah dan terhadap gabungan. Latihan: Jika f(a)=f(b)=0, tentukan f(a∨b). (Kunci: f(a∨b)=0.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan menggunakan pelestarian operasi dan monotonisitas homomorfisme. Kernel nol bukan dengan sendirinya relasi pada pasangan; relasi f(a)=f(b) dibahas melalui selisih simetris.</p>
<h4>Keterkaitan</h4>
<p>Subbab D memakai ideal ker0 f untuk menguji keinjektifan. Definisi ini juga menjadi bekal bagi kuosien dan teorema isomorfisme pada pembahasan lanjutan.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>D. Keinjektifan melalui kernel nol</h3></summary>
<p><strong>Catatan:</strong> Homomorfisme Boolean injektif tepat ketika kernel nolnya hanya memuat 0. Pembuktian menggunakan selisih simetris; kriteria ini tidak boleh digeneralisasi tanpa pembuktian ke semua pemetaan kisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat memakai selisih simetris untuk menghubungkan kesamaan citra dengan unsur kernel. Pembaca dapat membuktikan bahwa ker0 f={0} mengakibatkan f injektif.</p>
<h4>Poin bahasan</h4>
<p>Selisih simetris a△b=(a∧b′)∨(a′∧b) bernilai 0 tepat ketika a=b. Homomorfisme mempertahankan selisih simetris karena mempertahankan operasi dan komplemen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selisih simetris dua unsur adalah a△b=(a∧b′)∨(a′∧b). Pemetaan f injektif jika f(a)=f(b) selalu mengakibatkan a=b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Andaikan f(a)=f(b). Langkah 2: Pelestarian operasi memberi f(a△b)=f(a)△f(b)=0, sehingga a△b∈ker0 f. Langkah 3: Jika ker0 f={0}, maka a△b=0 dan a=b; karena itu f injektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1,2}), {1}△{1,2}={2}, yang bukan ∅; jadi kedua himpunan berbeda. Latihan: Jika ker0 f={0} dan f(a)=f(b), apa kesimpulannya? (Kunci: a△b=0, maka a=b.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti memerlukan homomorfisme Boolean dan identitas selisih simetris. Tanpa pelestarian operasi serta komplemen, langkah yang menghasilkan f(a△b)=0 tidak dapat diasumsikan.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menyediakan definisi kernel nol yang digunakan dalam kriteria ini. Subbab E melanjutkan kajian homomorfisme dengan membahas citra serta invers bagi homomorfisme bijektif.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>E. Citra dan invers isomorfisme</h3></summary>
<p><strong>Catatan:</strong> Citra homomorfisme Boolean tertutup terhadap operasi dan konstanta, sehingga membentuk subaljabar. Jika homomorfisme itu bijektif, inversnya juga mempertahankan operasi dan konstanta, maka pemetaan tersebut merupakan isomorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan bahwa citra homomorfisme membentuk subaljabar. Pembaca dapat membuktikan bahwa invers homomorfisme bijektif juga merupakan homomorfisme.</p>
<h4>Poin bahasan</h4>
<p>Pelestarian operasi memastikan hasil operasi dua unsur citra tetap berada dalam citra. Pelestarian 0, 1, dan komplemen memastikan citra memuat konstanta serta komplemen yang diperlukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Citra f ditulis Im f={f(a):a∈B}. Isomorfisme Boolean adalah homomorfisme bijektif yang inversnya juga mempertahankan struktur Boolean.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis dua unsur citra sebagai f(a) dan f(b), lalu hitung f(a)∧f(b)=f(a∧b) dan f(a)∨f(b)=f(a∨b). Langkah 2: Gunakan f(0)=0, f(1)=1, dan f(a′)=f(a)′ untuk memperoleh ketertutupan citra. Langkah 3: Jika f bijektif, tulis u=f(a), v=f(b); maka f⁻¹(u∧v)=a∧b, dan demikian pula untuk ∨ serta konstanta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan identitas pada P({1,2}) memiliki citra seluruh P({1,2}) dan inversnya juga identitas, sehingga merupakan isomorfisme. Latihan: Jika f bijektif dan f(a∧b)=f(a)∧f(b), nyatakan f⁻¹(f(a)∧f(b)). (Kunci: a∧b.)</p>
<h4>Batas Cakupan</h4>
<p>Ketertutupan citra berlaku bagi homomorfisme Boolean sebagaimana didefinisikan pada awal bab. Pernyataan tentang invers memerlukan kebijektifan; homomorfisme yang tidak surjektif tidak memiliki invers pada seluruh kodomain.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi bekal untuk membangun isomorfisme antara kuosien oleh kernel dan citra. Kernel pada subbab C dan kriteria keinjektifan pada subbab D melengkapi pembahasan struktur homomorfisme.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
</details>
<details><summary><h2>Bab 6: Subaljabar dan struktur yang dibangkitkan</h2></summary>
<p><strong>Catatan:</strong> Subaljabar S dari aljabar Boolean B harus memuat 0 dan 1 serta tertutup terhadap ∧, ∨, dan komplemen ′; ketertutupan terhadap gabungan saja tidak cukup. Struktur yang dibangkitkan oleh A, ditulis 〈A〉, adalah irisan semua subaljabar yang memuat A; bab ini membahas struktur subaljabar, bukan bentuk normal umum semua rumus proposisional.</p>

<details><summary><h3>A. Uji subaljabar himpunan kuasa</h3></summary>
<p><strong>Catatan:</strong> Himpunan {∅, {1}, {1,2}} merupakan contoh untuk menguji ketertutupan, bukan bukti umum tentang semua subhimpunan. Periksa khususnya komplemen dan hasil kali berupa irisan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menguji apakah suatu subhimpunan dari himpunan kuasa merupakan subaljabar dengan memeriksa konstanta serta ketertutupan terhadap operasi Boolean.</p>
<h4>Poin bahasan</h4>
<p>Periksa 0, 1, irisan, gabungan, dan komplemen; bedakan subaljabar dari keluarga yang hanya tertutup terhadap gabungan atau irisan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk B = P(X), operasi Boolean adalah irisan, gabungan, dan komplemen relatif terhadap X; 0 = ∅ dan 1 = X. S ⊆ B merupakan subaljabar bila memuat 0 dan 1 serta tertutup terhadap ketiga operasi tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan S memuat ∅ dan X. Langkah 2: Uji irisan dan gabungan setiap pasangan unsur S. Langkah 3: Uji komplemen setiap unsur terhadap X; satu hasil di luar S cukup untuk menolak subaljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil X = {1,2} dan S = {∅, {1}, {1,2}}; komplemen {1} adalah {2}, yang tidak termasuk S, sehingga S bukan subaljabar. Latihan: Apakah {∅, X} subaljabar P(X)? (Kunci: Ya, karena memuat kedua konstanta dan tertutup terhadap irisan, gabungan, serta komplemen.)</p>
<h4>Batas Cakupan</h4>
<p>Uji ini berlaku pada aljabar Boolean; jangan menyimpulkan bahwa keluarga yang tertutup terhadap satu operasi otomatis merupakan subaljabar. Contoh dipakai sebagai pemeriksaan konkret, bukan pengganti pembuktian kriteria umum.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini dipakai pada subbab B untuk memeriksa subaljabar {0,1}, lalu pada subbab C–E untuk menguji struktur yang dibangkitkan dan membedakan subaljabar dari ideal.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 7–8; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>

<details><summary><h3>B. Subaljabar dua elemen</h3></summary>
<p><strong>Catatan:</strong> Himpunan {0,1} selalu merupakan subaljabar tak kosong terkecil dalam aljabar Boolean tak trivial. Unsur 1 menjadi atom di dalam subaljabar ini, meskipun belum tentu merupakan atom di seluruh B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa {0,1} tertutup terhadap operasi Boolean dan menjelaskan mengapa setiap subaljabar memuatnya.</p>
<h4>Poin bahasan</h4>
<p>Tabel operasi pada dua konstanta; subaljabar terkecil; perbedaan atom relatif terhadap subaljabar dan atom di aljabar induk.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam aljabar Boolean, 0 ∧ 1 = 0, 0 ∨ 1 = 1, 0′ = 1, dan 1′ = 0; operasi dengan dua salinan unsur yang sama juga menghasilkan unsur itu. Subaljabar harus memuat 0 dan 1 menurut definisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Catat hasil operasi pada setiap pasangan dari {0,1}. Langkah 2: Periksa komplemen kedua unsur. Langkah 3: Simpulkan ketertutupan dan gunakan keharusan memuat konstanta untuk membuktikan bahwa {0,1} termuat dalam setiap subaljabar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1,2}), {∅,{1,2}} tertutup, sebab komplemen menukar kedua unsur dan irisan serta gabungan tetap berada di dalamnya. Latihan: Sebutkan komplemen 0 dan 1 dalam {0,1}. (Kunci: 0′ = 1 dan 1′ = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan bahwa {0,1} merupakan subaljabar memakai definisi aljabar Boolean dengan konstanta dan operasi yang sama. Sifat atom yang dibahas di sini bersifat relatif terhadap subaljabar, bukan klaim bahwa 1 selalu atom di B.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memberikan cara menguji ketertutupan; hasil subbab ini menjadi bagian dari subbab C, ketika struktur yang dibangkitkan oleh satu unsur ditentukan.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 7–8; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>

<details><summary><h3>C. Struktur yang dibangkitkan oleh satu unsur</h3></summary>
<p><strong>Catatan:</strong> Untuk a ∈ B, subaljabar yang dibangkitkan oleh a adalah {0, a, a′, 1}; bila a = 0 atau a = 1, beberapa unsur pada daftar tersebut berimpit. Jika a bukan 0 maupun 1, keempat unsur berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan subaljabar yang dibangkitkan oleh satu unsur dan mengenali kasus ketika unsur-unsur pembentuknya berimpit.</p>
<h4>Poin bahasan</h4>
<p>Himpunan {0,a,a′,1}; ketertutupan terhadap operasi; kasus batas a = 0 atau a = 1; minimalitas struktur yang dibangkitkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>〈a〉 adalah irisan semua subaljabar B yang memuat a. Setiap subaljabar memuat 0 dan 1 serta, karena tertutup terhadap komplemen, memuat a′.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk himpunan {0,a,a′,1}. Langkah 2: Gunakan a ∧ a′ = 0, a ∨ a′ = 1, dan hukum komplemen untuk memeriksa ketertutupan. Langkah 3: Karena setiap subaljabar yang memuat a harus memuat keempat unsur itu, simpulkan bahwa himpunan tersebut sama dengan 〈a〉.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika a ∉ {0,1}, maka a′ juga berbeda dari 0 dan 1 serta a′ ≠ a; jadi 〈a〉 memiliki empat unsur. Latihan: Tentukan 〈0〉. (Kunci: {0,1}, sebab 0′ = 1 dan 0,1 wajib termuat.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini berlaku untuk satu unsur dalam aljabar Boolean dan tidak menyatakan bahwa setiap subaljabar hanya memiliki paling banyak empat unsur. Untuk beberapa pembangkit, diperlukan analisis partisi pada subbab D.</p>
<h4>Keterkaitan</h4>
<p>Uji ketertutupan dari subbab A dan subaljabar {0,1} dari subbab B menjadi dasar untuk membuktikan rumus satu pembangkit ini; subbab D memperluasnya ke sejumlah pembangkit berhingga.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 7–8; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>

<details><summary><h3>D. Struktur yang dibangkitkan dan partisi terhingga</h3></summary>
<p><strong>Catatan:</strong> Untuk pembangkit a₁,…,aₙ, bentuk irisan yang memilih masing-masing aᵢ atau komplemennya, lalu abaikan irisan bernilai 0. Irisan tak nol yang tersisa saling lepas dan gabungannya 1; semua unsur subaljabar yang dibangkitkan merupakan gabungan irisan-irisan tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk bagian-bagian dasar dari pembangkit berhingga, membuktikan bahwa bagian itu saling lepas dan menutupi 1, lalu menjelaskan bentuk unsur yang dibangkitkan.</p>
<h4>Poin bahasan</h4>
<p>Bagian dasar berupa irisan aᵢ atau aᵢ′; bagian tak nol saling lepas; gabungan bagian-bagian membentuk seluruh unsur subaljabar yang dibangkitkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ε ∈ {0,1}ⁿ, bagian dasar bε adalah irisan n literal, dengan literal aᵢ jika εᵢ = 1 dan aᵢ′ jika εᵢ = 0. Pertahankan hanya bε ≠ 0; bagian-bagian itu membentuk partisi aljabar dari 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk seluruh irisan pilihan aᵢ atau aᵢ′. Langkah 2: Buang hasil yang sama dengan 0 dan periksa bahwa dua pilihan berbeda memiliki irisan 0. Langkah 3: Gunakan distributivitas untuk menunjukkan gabungan semua bagian adalah 1; subaljabar yang dibangkitkan terdiri atas semua gabungan bagian tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk pembangkit tunggal a, bagian dasarnya adalah a dan a′; bila keduanya tak nol, keduanya saling lepas dan gabungannya 1, sehingga gabungannya menghasilkan 0, a, a′, dan 1. Latihan: Untuk pembangkit a,b, berapa banyak kemungkinan irisan dasar sebelum bagian nol dibuang? (Kunci: Empat, yaitu a∧b, a∧b′, a′∧b, dan a′∧b′.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini membahas struktur yang dibangkitkan oleh sejumlah berhingga unsur dan susunan bagian-bagian dasarnya. Pembahasan tidak meluas ke teori fungsi atau bentuk normal rumus logika di luar kebutuhan untuk menetapkan bagian tersebut.</p>
<h4>Keterkaitan</h4>
<p>Partisi yang diperoleh dapat dipakai untuk memahami subaljabar sebagai keluarga gabungan bagian-bagian, termasuk pembahasan subaljabar dari suatu partisi pada bab lain.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 7–8; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>

<details><summary><h3>E. Subaljabar dan ideal</h3></summary>
<p><strong>Catatan:</strong> Subaljabar wajib memuat 1, sedangkan ideal sejati tidak memuat 1. Karena itu, meskipun keduanya merupakan subhimpunan yang memenuhi aturan ketertutupan berbeda, ideal sejati bukan subaljabar unital.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membedakan syarat subaljabar dan ideal serta menggunakan konstanta 1 untuk menunjukkan bahwa ideal sejati bukan subaljabar.</p>
<h4>Poin bahasan</h4>
<p>Ideal tertutup ke bawah dan terhadap gabungan; subaljabar memuat 0 dan 1 serta tertutup terhadap operasi Boolean; ideal sejati tidak memuat 1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam aljabar Boolean himpunan kuasa, ideal memuat ∅, tertutup terhadap gabungan, dan memuat setiap subhimpunan dari anggotanya. Ideal sejati I memenuhi 1 ∉ I, sedangkan subaljabar S wajib memenuhi 1 ∈ S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa ketertutupan ke bawah dan terhadap gabungan untuk menguji ideal. Langkah 2: Periksa apakah 1 berada di dalam ideal. Langkah 3: Jika ideal sejati, gunakan 1 ∉ I dan 1 ∈ S untuk menyimpulkan I bukan subaljabar unital.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), I = {∅,{1}} merupakan ideal karena tertutup ke bawah dan terhadap gabungan, tetapi bukan subaljabar karena tidak memuat {1,2} dan tidak tertutup terhadap komplemen {1}. Latihan: Apakah {∅,{2}} ideal sejati dalam P({1,2})? (Kunci: Ya; himpunan itu tertutup ke bawah dan terhadap gabungan, tetapi tidak memuat 1 = {1,2}, sehingga bukan subaljabar.)</p>
<h4>Batas Cakupan</h4>
<p>Contoh memakai urutan inklusi pada himpunan kuasa dan pengertian ideal yang sesuai untuk aljabar Boolean. Jangan menyamakan ideal dengan subaljabar: syarat penutupannya berbeda, dan ideal sejati tidak memenuhi syarat memuat 1.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–D memeriksa subaljabar dan struktur yang dibangkitkan; perbandingan ini menegaskan bahwa ideal adalah jenis subhimpunan lain dengan tujuan dan syarat berbeda.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 7–8; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>
</details>
<details><summary><h2>Bab 7: Hasil kali Boolean dan interval</h2></summary>
<p><strong>Catatan:</strong> Hasil kali aljabar Boolean memakai operasi pada setiap koordinat, sedangkan interval [0,a] memakai a sebagai unsur terbesar dan memiliki komplemen relatif x↦a∧x′. Bab ini membahas operasi, proyeksi, interval, pemisahan oleh unsur, serta penghitungan hasil kali terhingga; interval [0,0] hanya memiliki satu unsur.</p>
<details><summary><h3>A. Hasil kali pada setiap koordinat</h3></summary>
<p><strong>Catatan:</strong> Pada B×C, operasi dan konstanta ditentukan pada setiap koordinat. Contoh hasil kali dua aljabar Boolean dua unsur memiliki empat pasangan, tetapi contoh itu hanya mengilustrasikan definisi, bukan bukti umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pertemuan, gabungan, dan komplemen pada setiap koordinat hasil kali. Pembaca juga dapat mengenali unsur terkecil dan terbesar hasil kali.</p>
<h4>Poin bahasan</h4>
<p>Periksa identitas aljabar Boolean pada tiap koordinat; kenali konstanta (0,0) dan (1,1); hitung komplemen (x,y)′=(x′,y′). Kesamaan dua pasangan ditentukan oleh kesamaan pada kedua koordinatnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk aljabar Boolean B dan C, B×C berisi pasangan (x,y), dengan x∈B dan y∈C. Operasinya ialah (x,y)∧(u,v)=(x∧u,y∧v) dan (x,y)∨(u,v)=(x∨u,y∨v), dengan komplemen serta konstanta juga ditentukan per koordinat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung operasi pada koordinat pertama dan kedua secara terpisah. Langkah 2: Bentuk pasangan hasil, lalu gunakan konstanta dan komplemen masing-masing faktor. Langkah 3: Periksa identitas dengan membandingkan kedua koordinat; identitas berlaku karena berlaku di B dan C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika B=C={0,1}, maka |B×C|=2·2=4, dan (1,0)∧(1,1)=(1,0). Latihan: Hitung (1,0)′ dan sebutkan unsur terbesar hasil kali (Kunci: (0,1); (1,1)).</p>
<h4>Batas Cakupan</h4>
<p>Anggap B dan C aljabar Boolean, sehingga operasi, komplemen, serta konstanta pada kedua faktor telah tersedia. Contoh dua unsur tidak menggantikan pembuktian identitas umum yang dilakukan per koordinat.</p>
<h4>Keterkaitan</h4>
<p>Bekal dari subbab ini adalah pemeriksaan operasi pada setiap koordinat. Pada subbab B, bekal tersebut digunakan untuk memeriksa bahwa proyeksi hasil kali menjaga operasi dan konstanta.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 9; Davey &amp; Priestley (2002) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>B. Proyeksi hasil kali</h3></summary>
<p><strong>Catatan:</strong> Proyeksi mengambil satu koordinat dan menjaga operasi, komplemen, serta konstanta aljabar Boolean. Sebaliknya, penyisipan b↦(b,0) tidak menjaga unsur terbesar jika C tidak trivial, sehingga bukan homomorfisme yang menjaga konstanta.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa proyeksi hasil kali menjaga operasi dan konstanta. Pembaca juga dapat menentukan kernel nol proyeksi serta membedakan penyisipan yang menjaga operasi dari homomorfisme yang menjaga unsur terbesar.</p>
<h4>Poin bahasan</h4>
<p>Periksa proyeksi π<sub>B</sub>:B×C→B; tentukan kernel nolnya; bandingkan proyeksi dengan penyisipan b↦(b,0). Perhatikan bahwa homomorfisme yang tidak menjaga unsur terbesar berbeda dari homomorfisme aljabar Boolean unital.</p>
<h4>Definisi &amp; notasi</h4>
<p>Proyeksi koordinat pertama didefinisikan oleh π<sub>B</sub>(x,y)=x, sedangkan proyeksi kedua mengirim (x,y) ke y. Kernel nol π<sub>B</sub> ialah himpunan pasangan yang dipetakan ke 0, yaitu {0}×C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Terapkan π<sub>B</sub> pada kedua sisi operasi per koordinat. Langkah 2: Pastikan π<sub>B</sub>((x,y)∧(u,v))=x∧u dan π<sub>B</sub>((x,y)∨(u,v))=x∨u; komplemen dan konstanta juga terjaga. Langkah 3: Selesaikan π<sub>B</sub>(x,y)=0, sehingga x=0 dan kernel nolnya {0}×C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk B=C={0,1}, π<sub>B</sub>((1,0)∧(1,1))=π<sub>B</sub>(1,0)=1. Latihan: Tentukan kernel nol π<sub>B</sub> jika C={0,1} (Kunci: {(0,0),(0,1)}).</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan ini berlaku bagi proyeksi faktor pada hasil kali aljabar Boolean. Jika C tidak trivial, penyisipan b↦(b,0) mengirim 1 ke (1,0), bukan ke (1,1), sehingga tidak menjaga unsur terbesar.</p>
<h4>Keterkaitan</h4>
<p>Proyeksi memperlihatkan bahwa operasi hasil kali dapat diperiksa melalui koordinat. Bekal ini dan pemeriksaan interval pada subbab C membantu menjelaskan pemetaan pemisah pada subbab D.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 9; Davey &amp; Priestley (2002) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>C. Interval Boolean</h3></summary>
<p><strong>Catatan:</strong> Untuk a∈B, interval [0,a]={x∈B:x≤a} mempunyai unsur terbesar a, bukan 1 pada umumnya. Komplemen relatif x di dalam interval ialah a∧x′; karena itu interval tersebut merupakan aljabar Boolean dengan konstanta atas a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan operasi dan komplemen relatif pada [0,a]. Pembaca dapat memeriksa bahwa komplemen relatif memenuhi persamaan dengan unsur terkecil 0 dan unsur terbesar a.</p>
<h4>Poin bahasan</h4>
<p>Batasi pertemuan dan gabungan pada unsur x≤a; gunakan r=a∧x′ sebagai komplemen relatif x. Periksa x∧r=0 dan x∨r=a dengan mengingat bahwa unsur terbesar interval ialah a.</p>
<h4>Definisi &amp; notasi</h4>
<p>Interval [0,a] memuat semua x∈B dengan 0≤x≤a, dan operasi pertemuan serta gabungannya diwarisi dari B. Komplemen relatif dalam interval ditulis x* = a∧x′, dengan x′ komplemen x di B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan x≤a dan definisikan r=a∧x′. Langkah 2: Gunakan distributivitas untuk memperoleh x∧r=x∧a∧x′=0. Langkah 3: Hitung x∨r=(x∨a)∧(x∨x′)=a∧1=a, sehingga r merupakan komplemen relatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada himpunan kuasa P({1,2,3}), ambil A={1,2}; interval [∅,A] berisi ∅, {1}, {2}, dan {1,2}, dengan unsur terbesar A. Latihan: Tentukan komplemen relatif {1} pada interval itu (Kunci: {2}).</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini menggunakan bahwa B adalah aljabar Boolean dan a∈B. Himpunan [0,a] bisa hanya berisi 0 jika a=0; unsur terbesar relatifnya tetap a.</p>
<h4>Keterkaitan</h4>
<p>Interval [0,a] dan [0,a′] menjadi faktor dalam pemisahan aljabar Boolean pada subbab D. Proyeksi dari subbab B membantu membaca koordinat hasil pemisahan tersebut.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 9; Davey &amp; Priestley (2002) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>D. Pemisahan oleh suatu unsur</h3></summary>
<p><strong>Catatan:</strong> Setiap a dalam aljabar Boolean B menentukan pemetaan x↦(x∧a,x∧a′). Pemetaan ini memisahkan x ke dua interval, dan inversnya menggabungkan kedua koordinat dengan gabungan; kesimpulan tersebut bergantung pada distributivitas dan a∨a′=1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun pemetaan dari B ke [0,a]×[0,a′] dan membuktikan bahwa pemetaan itu mempunyai invers. Pembaca juga dapat menjelaskan mengapa operasi terjaga pada kedua koordinat.</p>
<h4>Poin bahasan</h4>
<p>Gunakan F(x)=(x∧a,x∧a′) dan G(u,v)=u∨v; pastikan u≤a serta v≤a′. Buktikan kedua komposisi menjadi pemetaan identitas, lalu periksa bahwa pertemuan, gabungan, dan komplemen sesuai dengan operasi pada hasil kali.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan F:B→[0,a]×[0,a′] diberikan oleh F(x)=(x∧a,x∧a′), sedangkan G(u,v)=u∨v. Kedua komponen F(x) berada pada interval masing-masing karena x∧a≤a dan x∧a′≤a′.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk F(x) dan G(u,v) seperti yang didefinisikan. Langkah 2: Hitung G(F(x))=(x∧a)∨(x∧a′)=x∧(a∨a′)=x. Langkah 3: Gunakan u≤a, v≤a′, dan a∧a′=0 untuk memperoleh F(G(u,v))=(u,v); distributivitas juga memastikan operasi terjaga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1,2}), pilih A={1}; unsur {1,2} dikirim ke ({1},{2}), dan gabungan kedua koordinat mengembalikan {1,2}. Latihan: Jika x={2} dengan A={1}, tentukan F(x) (Kunci: (∅,{2})).</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian memakai hukum aljabar Boolean, khususnya distributivitas, a∨a′=1, dan a∧a′=0. Identifikasi ini adalah isomorfisme aljabar Boolean antara B dan hasil kali kedua interval.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan menunjukkan bagaimana satu unsur membagi struktur menjadi dua faktor. Pada subbab E, gagasan hasil kali digunakan untuk menghitung banyaknya unsur dan mengenali atom pada faktor-faktor.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 9; Davey &amp; Priestley (2002) Bab 2, Bab 4.</p>
</details>
<details><summary><h3>E. Penghitungan hasil kali terhingga</h3></summary>
<p><strong>Catatan:</strong> Banyaknya pasangan dalam hasil kali himpunan terhingga B×C ialah |B|·|C|. Untuk himpunan terhingga X dan Y yang saling lepas, himpunan kuasa gabungannya berkorespondensi dengan hasil kali himpunan kuasa masing-masing melalui pembatasan ke setiap bagian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kardinalitas hasil kali aljabar Boolean terhingga. Pembaca juga mampu menjelaskan letak atom dalam hasil kali dan menghubungkan hasil kali himpunan kuasa dengan gabungan saling lepas.</p>
<h4>Poin bahasan</h4>
<p>Hitung pasangan dengan mengalikan kardinalitas faktor; kenali bahwa atom hasil kali hanya muncul pada satu koordinat; gunakan pembatasan himpunan sebagai bijeksi untuk gabungan saling lepas. Pada hasil kali dua faktor, atom berbentuk (p,0) atau (0,q), dengan p dan q atom faktor terkait.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kardinalitas himpunan berhingga B ditulis |B|, sedangkan P(X) menyatakan himpunan kuasa X. Jika X dan Y saling lepas, pemetaan S↦(S∩X,S∩Y) menghubungkan P(X∪Y) dengan P(X)×P(Y).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung banyak unsur setiap faktor dan kalikan, sehingga |B×C|=|B|·|C|. Langkah 2: Untuk gabungan saling lepas, petakan setiap himpunan ke irisan dengan tiap bagian. Langkah 3: Pulihkan himpunan semula dengan mengambil gabungan kedua koordinat; periksa atom dengan memastikan tepat satu koordinatnya tidak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika X={p,q} dan Y={r}, maka |P(X∪Y)|=2³=8, sedangkan |P(X)×P(Y)|=4·2=8; pembatasan memberi bijeksi. Latihan: Hitung |P({a,b})×P({c})| (Kunci: 4·2=8).</p>
<h4>Batas Cakupan</h4>
<p>Penghitungan dengan |B|·|C| berlaku untuk himpunan berhingga, sedangkan rumus atom di atas mengasumsikan faktor aljabar Boolean memiliki atom. Untuk himpunan yang tidak saling lepas, gunakan salinan bertanda agar bagian-bagian menjadi saling lepas.</p>
<h4>Keterkaitan</h4>
<p>Hasil kali dan bijeksi melalui pembatasan mendukung penghitungan aljabar Boolean terhingga serta himpunan kuasa. Pemisahan pada subbab D menyediakan bentuk struktural yang dapat dipakai untuk menerapkan penghitungan tersebut.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 9; Davey &amp; Priestley (2002) Bab 2, Bab 4.</p>
</details></details>
<details><summary><h2>Bab 8: Ideal Boolean</h2></summary>
<p><strong>Catatan:</strong> Ideal Boolean adalah himpunan tak kosong yang tertutup ke bawah dan terhadap gabungan berhingga. Bab ini membahas ideal utama, gabungan ideal yang dibangkitkan, irisan ideal, ketidaktertutupan terhadap komplemen, serta prapeta ideal oleh homomorfisme.</p>
<details><summary><h3>A. Membuktikan ideal utama</h3></summary>
<p><strong>Catatan:</strong> Untuk a dalam aljabar Boolean B, ideal utama ↓a berisi semua x dengan x ≤ a. Contoh pada himpunan kuasa P({1, 2}) membantu memeriksa definisi, tetapi pembuktian berlaku bagi setiap a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa ↓a merupakan ideal dan a adalah pembangkitnya. Bukti memeriksa ketertutupan ke bawah serta gabungan.</p>
<h4>Poin bahasan</h4>
<p>Ketertutupan ke bawah; ketertutupan terhadap gabungan; pembangkit ideal utama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal adalah himpunan tak kosong yang tertutup ke bawah dan terhadap gabungan berhingga. Notasi ↓a = {x ∈ B : x ≤ a}; unsur a disebut pembangkit ideal tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena 0 ≤ a, maka 0 ∈ ↓a. Langkah 2: Jika y ≤ x dan x ≤ a, maka y ≤ a. Langkah 3: Jika x, y ≤ a, sifat batas atas terkecil memberi x ∨ y ≤ a, sehingga x ∨ y ∈ ↓a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1, 2}), untuk a = {1}, diperoleh ↓a = {∅, {1}}; gabungan dua anggotanya tetap berada di dalam himpunan itu. Latihan: Tentukan ↓{2} pada P({1, 2}). (Kunci: {∅, {2}}.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku pada aljabar Boolean, dengan urutan parsial yang ditentukan oleh kisi. Contoh hingga hanya menggambarkan definisi dan bukan pengganti bukti umum.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini digunakan pada subbab B untuk membangun ideal yang memuat dua ideal tertentu. Pada subbab berikutnya, gabungan unsur-unsur ideal menggantikan gabungan himpunan biasa.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17–18; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>B. Jumlah ideal yang dibangkitkan</h3></summary>
<p><strong>Catatan:</strong> Gabungan dua ideal belum tentu merupakan ideal, sebab gabungan itu mungkin tidak memuat gabungan anggotanya. Jumlah ideal yang dibangkitkan adalah ideal terkecil yang memuat keduanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan jumlah dua ideal dan membuktikan bahwa rumus itu menghasilkan ideal terkecil yang memuat kedua ideal. Bedakan hasil ini dari gabungan himpunan biasa.</p>
<h4>Poin bahasan</h4>
<p>Gabungan berhingga; ketertutupan ke bawah; sifat terkecil; kegagalan gabungan biasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ideal I dan J, jumlahnya ialah I ∨ J = {x ∈ B : x ≤ i ∨ j untuk suatu i ∈ I dan j ∈ J}. Karena ideal memuat 0, rumus ini mencakup setiap unsur I maupun J.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Jika y ≤ x ≤ i ∨ j, maka y berada dalam I ∨ J. Langkah 2: Jika x ≤ i₁ ∨ j₁ dan y ≤ i₂ ∨ j₂, maka x ∨ y ≤ (i₁ ∨ i₂) ∨ (j₁ ∨ j₂), dengan i₁ ∨ i₂ ∈ I dan j₁ ∨ j₂ ∈ J. Langkah 3: Setiap ideal yang memuat I dan J memuat i ∨ j serta semua unsur di bawahnya, sehingga memuat I ∨ J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1, 2}), ambil I = ↓{1} dan J = ↓{2}; gabungannya tidak memuat {1, 2}, tetapi I ∨ J = P({1, 2}) karena {1} ∨ {2} = {1, 2}. Latihan: Tentukan I ∨ J jika I = ↓∅ dan J = ↓{1}. (Kunci: ↓{1}.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus ini membahas jumlah dua ideal; jumlah keluarga ideal yang lebih besar memerlukan gabungan berhingga dari unsur-unsur keluarga. Gabungan biasa tidak dapat menggantikan ideal yang dibangkitkan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan ketertutupan ideal utama yang dipakai dalam konstruksi ini. Subbab C membahas operasi kebalikannya, yaitu irisan, yang langsung mempertahankan syarat-syarat ideal.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17–18; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>C. Irisan ideal</h3></summary>
<p><strong>Catatan:</strong> Irisan sebarang keluarga ideal tetap merupakan ideal, sebab setiap syarat ketertutupan berlaku di setiap anggota keluarga. Irisan kosong ditetapkan sama dengan B, ideal terbesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memeriksa bahwa irisan ideal memuat 0 dan tertutup ke bawah serta terhadap gabungan. Memahami pula peran irisan kosong.</p>
<h4>Poin bahasan</h4>
<p>Irisan keluarga ideal; pemeriksaan dua syarat ketertutupan; ideal terbesar; kasus aljabar hingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk keluarga ideal (Iₖ), irisan ⋂ₖ Iₖ berisi unsur yang berada dalam setiap Iₖ. Ideal terbesar adalah B; secara konvensi, irisan keluarga kosong sama dengan B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Setiap ideal memuat 0, sehingga irisan keluarga tak kosong memuat 0. Langkah 2: Jika x berada dalam irisan dan y ≤ x, maka y berada dalam setiap Iₖ. Langkah 3: Jika x dan y berada dalam irisan, maka x ∨ y berada dalam setiap Iₖ, sehingga berada dalam irisan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({1, 2}), ↓{1} ∩ ↓{2} = {∅}, yang merupakan ideal. Latihan: Tentukan irisan ↓{1} dan P({1, 2}). (Kunci: ↓{1}.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk keluarga ideal berhingga maupun tak berhingga. Untuk keluarga kosong, kesimpulan mengikuti konvensi bahwa irisannya adalah B.</p>
<h4>Keterkaitan</h4>
<p>Irisan menyediakan cara membentuk ideal terkecil yang memuat himpunan tertentu, dengan mengiris semua ideal yang memuatnya. Subbab E menggunakan syarat ketertutupan ideal untuk membuktikan bahwa prapeta ideal tetap ideal.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17–18; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>D. Ideal tidak tertutup terhadap komplemen</h3></summary>
<p><strong>Catatan:</strong> Ideal sejati tidak dapat tertutup terhadap komplemen. Jika suatu unsur dan komplemennya sama-sama berada dalam ideal, gabungannya adalah 1, sehingga ideal itu menjadi seluruh aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa ideal sejati tidak memuat pasangan unsur yang saling berkomplemen. Mengenali alasan syarat ketertutupan terhadap komplemen bertentangan dengan kesajatian ideal.</p>
<h4>Poin bahasan</h4>
<p>Komplemen a′; identitas a ∨ a′ = 1; ketertutupan gabungan; ideal sejati.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal I disebut sejati jika I ≠ B, atau secara setara jika 1 ∉ I. Komplemen unsur a ditulis a′, dengan a ∨ a′ = 1 dan a ∧ a′ = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Andaikan a dan a′ berada dalam I. Langkah 2: Ketertutupan terhadap gabungan memberi a ∨ a′ = 1 ∈ I. Langkah 3: Karena setiap x ∈ B memenuhi x ≤ 1, ketertutupan ke bawah memberi I = B, bertentangan dengan kesajatian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1, 2}), I = ↓{1} tidak memuat komplemen {2} dari {1}, sebab {2} ∉ I. Latihan: Jika 0 ∈ I dan 1 ∈ I, apa kesimpulannya? (Kunci: I = B karena setiap unsur ≤ 1.)</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan ini tidak melarang ideal memuat unsur yang komplemennya tidak berada dalam ideal. Kesimpulan hanya menyatakan bahwa ideal sejati tidak dapat memuat keduanya sekaligus.</p>
<h4>Keterkaitan</h4>
<p>Pemetaan a ke a′ menghubungkan ideal dengan filter dual, tetapi pembuktian sifat filter memerlukan pemeriksaan tersendiri. Hasil ini memberi alasan bahwa ideal sejati tidak memuat pasangan berkomplemen.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17–18; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>E. Prapeta ideal</h3></summary>
<p><strong>Catatan:</strong> Homomorfisme aljabar Boolean mempertahankan urutan dan gabungan. Karena itu, prapeta suatu ideal merupakan ideal; jika homomorfisme mempertahankan 1, prapeta ideal sejati juga sejati.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa prapeta ideal di bawah homomorfisme merupakan ideal. Menjelaskan syarat yang menjamin prapeta ideal sejati tetap sejati.</p>
<h4>Poin bahasan</h4>
<p>Prapeta; pelestarian urutan; pelestarian gabungan; homomorfisme yang mempertahankan 1; inti.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk homomorfisme f: B → C dan ideal J ⊆ C, prapeta f⁻¹(J) = {x ∈ B : f(x) ∈ J}. Inti f adalah prapeta ideal {0}, yaitu ker f = f⁻¹({0}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena f(0) = 0 ∈ J, prapeta memuat 0. Langkah 2: Jika x ≤ y dan y ∈ f⁻¹(J), maka f(x) ≤ f(y) ∈ J, sehingga f(x) ∈ J. Langkah 3: Jika x, y ∈ f⁻¹(J), maka f(x ∨ y) = f(x) ∨ f(y) ∈ J; jadi prapeta tertutup terhadap gabungan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk homomorfisme identitas pada P({1, 2}) dan J = ↓{1}, prapeta J adalah ↓{1}. Latihan: Jika f mempertahankan 1 dan J sejati, buktikan f⁻¹(J) sejati. (Kunci: f(1) = 1 ∉ J, maka 1 ∉ f⁻¹(J).)</p>
<h4>Batas Cakupan</h4>
<p>Prapeta ideal tetap ideal tanpa asumsi bahwa f mempertahankan 1. Syarat mempertahankan 1 diperlukan untuk menyimpulkan bahwa prapeta ideal sejati juga sejati.</p>
<h4>Keterkaitan</h4>
<p>Kasus J = {0} menunjukkan bahwa inti homomorfisme merupakan ideal. Ideal inti menjadi dasar pembentukan kuosien dan teorema isomorfisme pertama bagi aljabar Boolean.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17–18; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
</details>
<details><summary><h2>Bab 9: Kuosien Boolean melalui selisih simetris</h2></summary>
<p><strong>Catatan:</strong> Relasi kesetaraan dibangun dari ideal sebelum operasi pada kelas didefinisikan. Tetapkan a△b=(a∧b′)∨(a′∧b) dan a~ᵢb jika dan hanya jika a△b∈I; kuosien B/I menjadi satu elemen jika I=B, sebagai kasus degenerat.</p>
<details><summary><h3>A. Kesetaraan modulo ideal</h3></summary>
<p><strong>Catatan:</strong> Selisih simetris memenuhi a△a=0, bersifat simetris, dan memenuhi a△c≤(a△b)∨(b△c). Sifat terakhir membantu membuktikan transitivitas relasi modulo ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan sifat refleksif dan simetris selisih simetris, serta ketaksamaan segitiga, untuk membuktikan transitivitas relasi modulo ideal.</p>
<h4>Poin bahasan</h4>
<p>Sifat a△a=0; simetri a△b=b△a; ketaksamaan a△c≤(a△b)∨(b△c); transitivitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selisih simetris didefinisikan sebagai a△b=(a∧b′)∨(a′∧b). Untuk ideal I, tulis a~ᵢb jika dan hanya jika a△b∈I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan a△a=0 dan simetri selisih simetris. Langkah 2: Buktikan a△c≤(a△b)∨(b△c) dengan memisahkan kasus menurut b dan b′. Langkah 3: Jika a△b,b△c∈I, gunakan ketertutupan ideal terhadap gabungan (∨) dan elemen yang lebih kecil untuk memperoleh a△c∈I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk himpunan A={1,2} dan B={2,3}, A△B={1,3}, sehingga A△B=B△A dan A△A=∅. Latihan: Jika a△b,b△c∈I, simpulkan a~ᵢc. (Kunci: a△c≤(a△b)∨(b△c)∈I, maka a△c∈I.)</p>
<h4>Batas Cakupan</h4>
<p>I adalah ideal dalam aljabar Boolean B; jika I=B, semua elemen saling setara dan kuosiennya hanya memiliki satu elemen. Kesimpulan tidak diperluas ke struktur lain tanpa pembuktian.</p>
<h4>Keterkaitan</h4>
<p>Bekal untuk subbab B ialah kesetaraan modulo ideal dan ketaksamaan segitiga; hasilnya digunakan untuk memastikan operasi pada kelas tidak bergantung pada pilihan wakil.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 18–19; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>B. Kecocokan operasi pada kuosien</h3></summary>
<p><strong>Catatan:</strong> Operasi pada kelas kuosien terdefinisi dengan baik jika mengganti wakil tidak mengubah kelas hasilnya. Ketaksamaan selisih simetris untuk operasi hasil kali dan operasi gabungan menjadi alat pembuktiannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa operasi hasil kali dan gabungan pada kuosien tidak bergantung pada wakil yang dipilih.</p>
<h4>Poin bahasan</h4>
<p>Ketaksamaan untuk hasil kali; bentuk dual untuk gabungan; kesesuaian komplemen; operasi kelas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika a~ᵢb dan c~ᵢd, diperlukan kesetaraan [a∧c]=[b∧d] dan [a∨c]=[b∨d]. Tanda [a] menyatakan kelas a modulo I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan (a∧c)△(b∧d)≤(a△b)∨(c△d). Langkah 2: Karena kedua selisih di ruas kanan berada dalam I, ketertutupan ideal memberi selisih ruas kiri dalam I. Langkah 3: Terapkan argumen dual untuk gabungan, lalu gunakan kesesuaian komplemen untuk mendefinisikan operasi kuosien.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil X={1,2,3}, I=P({1}), dan wakil S={2}, T={1,2}; karena S△T={1}∈I, keduanya satu kelas, dan gabungan keduanya dengan C={3} menghasilkan kelas yang sama, yaitu [{2,3}]. Latihan: Jika a~ᵢb, tunjukkan a′~ᵢb′. (Kunci: a′△b′=a△b∈I.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk ideal aljabar Boolean dan operasi yang dinyatakan. Ketaksamaan tersebut tidak dipakai pada struktur lebih umum tanpa syarat tambahan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan relasi kesetaraan dan ketertutupan ideal; subbab C memakai kecocokan operasi untuk mendefinisikan proyeksi ke kuosien.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 18–19; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>C. Proyeksi dan kelas nol</h3></summary>
<p><strong>Catatan:</strong> Proyeksi kuosien mengirim setiap elemen ke kelasnya sendiri. Kecocokan operasi memastikan pemetaan ini mempertahankan operasi, sedangkan kelas nol tepat terdiri atas elemen ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan proyeksi ke kuosien dan menentukan prapeta kelas nol.</p>
<h4>Poin bahasan</h4>
<p>Pemetaan q(a)=[a]; operasi pada kelas; pemetaan yang mempertahankan operasi; kriteria [a]=[0].</p>
<h4>Definisi &amp; notasi</h4>
<p>Definisikan q:B→B/I dengan q(a)=[a]. Kelas nol adalah [0], yaitu kelas semua elemen yang setara dengan 0 modulo I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan q(a)=[a] untuk setiap a∈B. Langkah 2: Gunakan kecocokan pada subbab B untuk memastikan operasi kelas terdefinisi dan q mempertahankan operasi. Langkah 3: Hitung a△0=a, sehingga [a]=[0] jika dan hanya jika a∈I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada B=P({1,2,3}) dan I=P({1}), ada empat kelas yang ditentukan oleh bagian dari {2,3}; karena {2,3}△{3}={2}, berlaku [{2,3}]△[{3}]=[{2}]. Latihan: Tentukan syarat [a]=[0]. (Kunci: a∈I.)</p>
<h4>Batas Cakupan</h4>
<p>Jika I={0}, proyeksi mengidentifikasi B dengan B/I; jika I=B, kuosien hanya memiliki satu elemen. Kedua keadaan tersebut mengikuti definisi kelas.</p>
<h4>Keterkaitan</h4>
<p>Subbab A dan B membenarkan relasi serta operasi kuosien; hasil subbab ini menjadi bekal untuk teorema isomorfisme pertama aljabar Boolean.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 18–19; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>D. Teorema isomorfisme pertama aljabar Boolean</h3></summary>
<p><strong>Catatan:</strong> Untuk homomorfisme Boolean f, prapeta 0 membentuk ideal. Kesetaraan yang ditentukan ideal tersebut memungkinkan kuosien dipetakan secara bijektif ke citra f.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan ideal kerf={a∈B:f(a)=0} untuk membangun isomorfisme B/kerf dengan citra f.</p>
<h4>Poin bahasan</h4>
<p>Ideal kerf; kesetaraan nilai f; pemetaan kelas ke citra; bijeksi yang mempertahankan operasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk homomorfisme f:B→C, definisikan kerf={a∈B:f(a)=0}. Pemetaan yang diinginkan ialah f̄:B/kerf→f(B), dengan f̄([a])=f(a).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa bahwa kerf adalah ideal. Langkah 2: Gunakan f(a)=f(b) jika dan hanya jika f(a△b)=0, sehingga f̄ terdefinisi dengan baik dan injektif. Langkah 3: Karena setiap unsur f(B) berbentuk f(a), f̄ surjektif dan mempertahankan operasi; jadi f̄ adalah isomorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemetaan f:P({1,2,3})→P({1,2}) dengan f(S)=S∩{1,2} memiliki kerf=P({3})={∅,{3}}; citranya P({1,2}) beranggota 4 dan kuosiennya memiliki 8/2=4 kelas, sesuai dengan |P({1,2})|=4. Latihan: Nyatakan hubungan f(a)=f(b) dengan kerf. (Kunci: f(a)=f(b) jika dan hanya jika a△b∈kerf.)</p>
<h4>Batas Cakupan</h4>
<p>f harus merupakan homomorfisme aljabar Boolean. Isomorfisme yang diperoleh menghubungkan kuosien dengan citra, bukan selalu dengan seluruh kodomain.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menyediakan proyeksi dan kriteria kelas nol; subbab E menerapkan gagasan kuosien pada himpunan kuasa.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 18–19; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
<details><summary><h3>E. Kuosien himpunan kuasa</h3></summary>
<p><strong>Catatan:</strong> Untuk A⊆X, ideal P(A) dalam P(X) menghasilkan kuosien yang isomorfik dengan P(X\A). Pemetaan yang membuang bagian di A menunjukkan secara langsung unsur yang diabaikan oleh kuosien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa P(X)/P(A) isomorfik dengan P(X\A) melalui pemetaan penghapusan.</p>
<h4>Poin bahasan</h4>
<p>Ideal P(A); pemetaan r(S)=S\A; kernel; surjektivitas; isomorfisme kuosien.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil A⊆X, I=P(A)⊆P(X), lalu definisikan r:P(X)→P(X\A) dengan r(S)=S\A. Operasi pada kedua himpunan kuasa adalah irisan, gabungan, dan komplemen relatif terhadap himpunan dasarnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa bahwa r mempertahankan irisan, gabungan, komplemen relatif, dan unsur terkecil serta terbesar. Langkah 2: Amati bahwa r(S)=∅ jika dan hanya jika S⊆A, sehingga ker r=P(A). Langkah 3: Karena r surjektif, teorema isomorfisme pertama memberi P(X)/P(A)≅P(X\A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk X={1,2,3} dan A={1}, setiap kelas ditentukan oleh S\{1}; hasilnya empat kelas, sesuai dengan P({2,3}). Latihan: Jika S={1,3}, tentukan r(S). (Kunci: r(S)={3}.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk A⊆X dan ideal P(A). Hasilnya tidak menyatakan bahwa setiap kuosien himpunan kuasa memiliki bentuk ini tanpa syarat.</p>
<h4>Keterkaitan</h4>
<p>Subbab D memberi teorema isomorfisme pertama yang digunakan di sini; contoh ini memperlihatkan cara kuosien menghapus bagian yang berada dalam A.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 18–19; Davey &amp; Priestley (2002) Bab 6.</p>
</details>
</details>
<details><summary><h2>Bab 10: Filter dan ideal maksimal pada aljabar Boolean terhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan dual antara ideal dan filter serta klasifikasi filter maksimal dan ideal maksimal dalam aljabar Boolean terhingga. Kesimpulan tentang filter utama dan atom tidak diperluas ke aljabar tak terhingga; tidak digunakan lema ultrafilter untuk kasus tak terhingga.</p>
<details><summary><h3>A. Ideal dual menjadi filter</h3></summary>
<p><strong>Catatan:</strong> Pemetaan ideal melalui komplemen menghasilkan filter, bukan selisih himpunan B\I. Kesetaraan tersebut mengikuti hukum De Morgan dan pembalikan urutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan ideal I menjadi filter F={a′:a∈I} serta menjelaskan perubahan sifat ketertutupan melalui komplemen.</p>
<h4>Poin bahasan</h4>
<p>Komplemen membalik urutan; hukum De Morgan menukar hasil gabungan dengan irisan; sifat proper terjaga di bawah pemetaan dual.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ideal I tak kosong, tertutup ke bawah dan terhadap hasil gabungan berhingga; filter F tak kosong, tertutup ke atas dan terhadap irisan berhingga. Untuk setiap a∈B, a′ menyatakan komplemen a, dengan 0′=1 dan 1′=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan F={a′:a∈I}. Langkah 2: Gunakan a≤b jika dan hanya jika b′≤a′ untuk memperoleh ketertutupan ke atas. Langkah 3: Gunakan a′∧b′=(a∨b)′ untuk memperoleh ketertutupan terhadap irisan, lalu periksa bahwa 0∈F jika dan hanya jika 1∈I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam B={0,1}, ambil I={0}; maka F={1}, filter proper. Latihan: tentukan filter dari I=B (Kunci: F={0,1}, bukan filter proper).</p>
<h4>Batas Cakupan</h4>
<p>Pemetaan ini berlaku pada aljabar Boolean; klaim tentang filter utama pada subbab berikut memerlukan B terhingga. Proper berarti filter tidak memuat 0.</p>
<h4>Keterkaitan</h4>
<p>Bekal dari subbab ini digunakan untuk menghubungkan filter utama dan ideal melalui komplemen pada subbab D. Jangan menafsirkan {a′:a∈I} sebagai selisih set-teoretis B\I.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17, Bab 20; Davey &amp; Priestley (2002) Bab 10.</p>
</details>
<details><summary><h3>B. Filter terhingga adalah filter utama</h3></summary>
<p><strong>Catatan:</strong> Dalam aljabar Boolean terhingga, setiap filter tak kosong memiliki irisan seluruh anggotanya sebagai anggota filter. Unsur irisan itu membangkitkan filter tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa setiap filter pada aljabar Boolean terhingga berbentuk ↑a={x∈B:a≤x} untuk suatu a∈B.</p>
<h4>Poin bahasan</h4>
<p>Irisan berhingga anggota filter tetap berada di dalam filter; unsur terkecilnya membangkitkan filter; filter utama proper tepat ketika pembangkitnya bukan 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk filter F pada B terhingga, tetapkan a=∧{x:x∈F}. Notasi ↑a berarti himpunan semua x∈B yang memenuhi a≤x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Karena B terhingga dan F tak kosong, bentuk a sebagai irisan semua anggota F. Langkah 2: Ketertutupan terhadap irisan memberi a∈F, dan definisi a memberi a≤x untuk setiap x∈F. Langkah 3: Ketertutupan ke atas memberi ↑a⊆F, sehingga F=↑a; F proper jika dan hanya jika a≠0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada himpunan kuasa {1,2,3}, filter ↑{2} berisi {2}, {1,2}, {2,3}, dan {1,2,3}; irisan keempatnya adalah {2}. Latihan: tentukan pembangkit filter yang memuat semua himpunan bagian dari {1,2,3} (Kunci: pembangkitnya ∅ dan filternya seluruh himpunan kuasa).</p>
<h4>Batas Cakupan</h4>
<p>Argumen memakai keterhinggaan B untuk menjamin irisan semua anggota filter merupakan irisan berhingga. Hasil ini tidak menyatakan bahwa setiap filter pada aljabar Boolean tak terhingga adalah filter utama.</p>
<h4>Keterkaitan</h4>
<p>Subbab C memakai bentuk F=↑a untuk mengidentifikasi filter maksimal dengan pembangkit atom. Hasil subbab A menyediakan dualitas yang menghubungkan filter dan ideal.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17, Bab 20; Davey &amp; Priestley (2002) Bab 10.</p>
</details>
<details><summary><h3>C. Filter maksimal dan atom</h3></summary>
<p><strong>Catatan:</strong> Pada aljabar Boolean terhingga, filter utama yang dibangkitkan oleh atom merupakan filter maksimal. Sebaliknya, pembangkit filter maksimal harus berupa atom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa ↑p maksimal di antara filter proper jika p atom, dan bahwa pembangkit filter maksimal pada aljabar terhingga adalah atom.</p>
<h4>Poin bahasan</h4>
<p>Atom adalah unsur minimal tak nol; setiap unsur berada di bawah tepat satu pilihan di antara anggota filter dan komplemennya; maksimalitas memaksa pembangkit menjadi atom.</p>
<h4>Definisi &amp; notasi</h4>
<p>Unsur p adalah atom jika p≠0 dan tidak ada x dengan 0&lt;x&lt;p. Filter proper F maksimal jika tidak terdapat filter proper yang memuat F secara ketat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil atom p dan filter ↑p. Langkah 2: Untuk setiap x, gunakan p=(p∧x)∨(p∧x′); karena p atom, salah satu suku sama dengan p, sehingga x∈↑p atau x′∈↑p. Langkah 3: Filter proper yang lebih besar harus memuat x atau x′ beserta pasangan komplemennya, sehingga tidak proper; sebaliknya, jika F=↑a maksimal dan a bukan atom, pilih 0&lt;x&lt;a untuk membentuk filter proper yang lebih besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada himpunan kuasa {1,2}, atom {1} membangkitkan filter yang memuat {1} dan {1,2}; filter itu maksimal proper. Latihan: apakah ↑∅ proper maksimal? (Kunci: tidak, sebab ↑∅ memuat ∅ dan bukan filter proper).</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi ini menggunakan fakta bahwa setiap filter pada B terhingga memiliki pembangkit. Keberadaan atau klasifikasi filter maksimal pada kasus tak terhingga tidak dibuktikan di sini.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini memberi bentuk atom bagi filter maksimal yang berpasangan dengan ideal maksimal pada subbab D. Untuk menggunakan arah sebaliknya, periksa keterhinggaan sebelum menerapkan argumen pembangkit.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17, Bab 20; Davey &amp; Priestley (2002) Bab 10.</p>
</details>
<details><summary><h3>D. Ideal maksimal pada aljabar Boolean terhingga</h3></summary>
<p><strong>Catatan:</strong> Komplemen anggota filter maksimal membentuk ideal maksimal. Jika filter itu dibangkitkan oleh atom p, ideal pasangannya terdiri atas unsur yang tidak memuat p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan filter maksimal dengan ideal maksimal serta memahami hasil kuosien dua unsur yang diperoleh dari evaluasi pada atom.</p>
<h4>Poin bahasan</h4>
<p>Dualitas ideal-filter mempertahankan sifat maksimal; ideal yang berpasangan dengan ↑p adalah Iₚ={x∈B:p≰x}; evaluasi pada p mempunyai kernel Iₚ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk atom p, tetapkan Iₚ={x∈B:p≰x}. Evaluasi eₚ:B→{0,1} didefinisikan dengan eₚ(x)=1 jika p≤x dan eₚ(x)=0 jika p≰x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil filter maksimal ↑p dari atom p, lalu bentuk dualnya Iₚ={x′:x∈↑p}. Langkah 2: Dengan hukum komplemen, Iₚ sama dengan {x∈B:p≰x}. Langkah 3: Evaluasi eₚ mempertahankan ∧, ∨, dan komplemen; kernelnya Iₚ dan citranya {0,1}, sehingga kuosien B/Iₚ mempunyai tepat dua unsur dan Iₚ maksimal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada himpunan kuasa {1,2}, ambil p={2}; Iₚ={∅,{1}} dan evaluasi bernilai 1 tepat pada himpunan yang memuat 2. Latihan: tentukan nilai eₚ({1}) (Kunci: 0).</p>
<h4>Batas Cakupan</h4>
<p>Argumen evaluasi di sini menggunakan atom p dan struktur aljabar Boolean; klasifikasi semua ideal maksimal dinyatakan dalam lingkup aljabar Boolean terhingga. Kuosien yang dimaksud adalah kuosien aljabar Boolean.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menyediakan filter maksimal berbentuk ↑p, sedangkan subbab A menjelaskan dualitas yang menghasilkan Iₚ. Hasil kuosien dua unsur juga berkaitan dengan ideal dalam pembahasan gelanggang Boolean.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17, Bab 20; Davey &amp; Priestley (2002) Bab 10.</p>
</details>
<details><summary><h3>E. Batas pendekatan atom untuk filter tak terhingga</h3></summary>
<p><strong>Catatan:</strong> Pada aljabar Boolean tak terhingga, filter dapat tidak memiliki pembangkit dan irisan semua anggotanya dapat gagal menjadi anggota filter. Filter komplemen-terhingga pada himpunan bilangan asli menunjukkan batas pendekatan yang digunakan untuk aljabar terhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan hasil tentang filter pada aljabar terhingga dari kasus tak terhingga melalui contoh filter komplemen-terhingga.</p>
<h4>Poin bahasan</h4>
<p>Filter komplemen-terhingga tertutup terhadap irisan berhingga; irisan semua anggotanya kosong; karena itu bukti filter utama pada subbab B tidak dapat diterapkan begitu saja.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam himpunan kuasa ℘(ℕ), filter komplemen-terhingga terdiri atas semua A⊆ℕ yang komplemennya terhingga. Filter ini memuat ℕ dan tidak memuat ∅.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil sejumlah hingga himpunan komplemen-terhingga; irisannya tetap komplemen-terhingga. Langkah 2: Untuk setiap n∈ℕ, himpunan ℕ\\{n} adalah anggota filter, tetapi irisan seluruh himpunan tersebut kosong. Langkah 3: Karena ∅ bukan anggota filter, irisan seluruh anggotanya tidak menjadi pembangkit; jangan gunakan kesimpulan subbab B untuk kasus ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Himpunan ℕ\\{1} dan ℕ\\{2} berada dalam filter, sedangkan irisannya ℕ\\{1,2} juga berada di dalamnya. Latihan: apakah irisan ℕ\\{n} untuk semua n∈ℕ berada dalam filter? (Kunci: tidak, irisannya ∅).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini hanya menunjukkan kegagalan langkah mengambil irisan seluruh anggota filter; contoh ini tidak membuktikan atau menyangkal keberadaan filter maksimal. Tidak digunakan lema ultrafilter untuk kasus tak terhingga.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini membatasi penerapan hasil subbab B dan menutup pembahasan filter serta ideal pada bab ini. Contohnya berfungsi sebagai pembanding, bukan sebagai teorema klasifikasi.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 17, Bab 20; Davey &amp; Priestley (2002) Bab 10.</p>
</details>
</details>
<details><summary><h2>Bab 11: Atom dan Dekomposisi Terhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa setiap unsur tak nol dalam aljabar Boolean terhingga memiliki atom di bawahnya, lalu menunjukkan bahwa setiap unsur merupakan hasil gabung atom-atom di bawahnya. Asumsi keterhinggaan penting untuk keberadaan atom dan hasil gabung yang digunakan.</p>
<details><summary><h3>A. Keberadaan Atom di Bawah Unsur Tak Nol</h3></summary>
<p><strong>Catatan:</strong> Untuk membuktikan keberadaan atom, pilih unsur minimal tak nol di antara unsur-unsur yang berada di bawah b. Keterhinggaan menjamin bahwa pilihan minimal tersebut ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap b ≠ 0 dalam aljabar Boolean terhingga memiliki atom p dengan p ≤ b.</p>
<h4>Poin bahasan</h4>
<p>Pertimbangkan himpunan unsur tak nol di bawah b; pilih unsur minimalnya, lalu gunakan minimalitas untuk membuktikan bahwa unsur tersebut atom.</p>
<h4>Definisi &amp; notasi</h4>
<p>Atom p memenuhi p ≠ 0 dan tidak ada x dengan 0 &lt; x &lt; p. Untuk b ≠ 0, himpunan {x : 0 &lt; x ≤ b} tak kosong karena memuat b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Bentuk himpunan F = {x : 0 &lt; x ≤ b}, yang tak kosong dan terhingga. Langkah 2: Pilih unsur minimal p dalam F. Langkah 3: Jika 0 &lt; y &lt; p, maka y ∈ F, bertentangan dengan minimalitas p; jadi p atom dan p ≤ b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam himpunan kuasa P({r, s, t}), untuk b = {r, t}, unsur p = {r} tak nol dan tak memiliki unsur tak nol yang lebih kecil, sehingga p atom dan p ⊆ b. Latihan: Sebutkan atom di bawah {s, t}. (Kunci: {s} dan {t}.)</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini menggunakan aljabar Boolean terhingga dan b ≠ 0. Unsur minimal yang dipilih tidak harus menjadi unsur terkecil dari semua kandidat.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini dipakai untuk memilih atom di bawah unsur residual pada subbab C. Subbab berikutnya membuktikan bahwa dua atom berbeda memiliki hasil temu nol.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14.</p>
</details>
<details><summary><h3>B. Atom Berbeda Memiliki Hasil Temu Nol</h3></summary>
<p><strong>Catatan:</strong> Hasil temu dua unsur berada di bawah masing-masing unsur. Karena atom tidak memiliki unsur tak nol yang lebih kecil, hasil temu dua atom tak nol harus sama dengan setiap atom yang bersangkutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa jika p dan q atom berbeda, maka p ∧ q = 0.</p>
<h4>Poin bahasan</h4>
<p>Gunakan p ∧ q ≤ p; jika hasil temu tak nol, sifat atom memaksa p ∧ q = p. Ulangi alasan untuk q, lalu simpulkan p = q.</p>
<h4>Definisi &amp; notasi</h4>
<p>Atom adalah unsur minimal tak nol. Dua atom berbeda berarti p ≠ q; hasil temu p ∧ q berada di bawah p dan q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan r = p ∧ q; maka r ≤ p dan r ≤ q. Langkah 2: Andaikan r ≠ 0; karena p atom, r = p, dan karena q atom, r = q. Langkah 3: Maka p = q, bertentangan dengan perbedaan keduanya; jadi p ∧ q = 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({r, s, t}), atom {r} dan {s} berbeda, serta {r} ∩ {s} = ∅. Latihan: Jika p dan q atom serta p ∧ q ≠ 0, tentukan hubungan p dan q. (Kunci: p = q.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku bagi atom dalam aljabar Boolean yang sama dan tidak memerlukan keterhinggaan aljabar. Kesimpulan ini tidak berlaku bagi unsur tak nol sembarang.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini digunakan untuk membuktikan ketunggalan representasi sebagai hasil gabung atom pada subbab E. Bersama subbab A, hasil ini juga mendukung argumen tentang atom di bawah hasil gabung berhingga.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14.</p>
</details>
<details><summary><h3>C. Hasil Gabung Semua Atom di Bawah b</h3></summary>
<p><strong>Catatan:</strong> Dalam aljabar Boolean terhingga, atom-atom di bawah b membentuk himpunan terhingga sehingga hasil gabungnya ada. Jika hasil gabung itu belum sama dengan b, selisihnya menyediakan unsur tak nol yang memuat atom, sehingga timbul kontradiksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap unsur b sama dengan hasil gabung semua atom yang berada di bawahnya.</p>
<h4>Poin bahasan</h4>
<p>Misalkan s adalah hasil gabung atom-atom di bawah b. Jika s &lt; b, maka b ∧ s′ tak nol; pilih atom di bawah unsur tersebut dan tunjukkan bahwa atom itu seharusnya sudah tercakup dalam s.</p>
<h4>Definisi &amp; notasi</h4>
<p>Definisikan s = ∨{p : p atom dan p ≤ b}. Untuk b = 0, hasil gabung himpunan kosong ditetapkan sebagai 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Setiap atom dalam hasil gabung s berada di bawah b, jadi s ≤ b. Langkah 2: Andaikan s ≠ b; karena s ≤ b, unsur b ∧ s′ tak nol. Langkah 3: Pilih atom q ≤ b ∧ s′ menurut subbab A; maka q ≤ b sehingga q ≤ s, tetapi q ≤ s′ juga, bertentangan dengan q ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({r, s, t}), untuk b = {r, t}, atom-atom di bawah b ialah {r} dan {t}; hasil gabungnya {r} ∪ {t} = {r, t}. Latihan: Tentukan hasil gabung semua atom di bawah b = {s}. (Kunci: {s}.)</p>
<h4>Batas Cakupan</h4>
<p>Keterhinggaan memastikan keluarga atom di bawah b memiliki hasil gabung berhingga dan memungkinkan penerapan subbab A pada unsur residual. Bukti ini tidak menyatakan bahwa setiap aljabar Boolean tak terhingga memiliki atom di bawah setiap unsur tak nol.</p>
<h4>Keterkaitan</h4>
<p>Hasil dekomposisi ini menjadi dasar representasi unsur melalui himpunan atom. Subbab D menyediakan sifat atom yang diperlukan untuk membandingkan hasil gabung berhingga.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14.</p>
</details>
<details><summary><h3>D. Atom di Bawah Hasil Gabung Berhingga</h3></summary>
<p><strong>Catatan:</strong> Jika atom p berada di bawah hasil gabung berhingga, hukum distributif menyatakan bahwa p merupakan hasil gabung hasil temu dengan setiap suku. Setiap hasil temu itu nol atau p, sehingga setidaknya satu suku berada di atas p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa atom di bawah hasil gabung berhingga berada di bawah sekurang-kurangnya satu suku.</p>
<h4>Poin bahasan</h4>
<p>Terapkan hukum distributif pada p ∧ (a₁ ∨ ⋯ ∨ aₙ). Karena p atom, setiap hasil temu p ∧ aᵢ bernilai 0 atau p; hasil gabungnya tak nol, jadi salah satunya p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan p atom dan p ≤ a₁ ∨ ⋯ ∨ aₙ, dengan n terhingga. Hasil gabung kosong bernilai 0 sehingga tidak dapat berada di atas atom.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Dari p ≤ ∨ᵢaᵢ, diperoleh p = p ∧ (∨ᵢaᵢ). Langkah 2: Dengan distributivitas, p = ∨ᵢ(p ∧ aᵢ). Langkah 3: Setiap p ∧ aᵢ bernilai 0 atau p; karena hasil gabungnya p ≠ 0, ada i dengan p ∧ aᵢ = p, jadi p ≤ aᵢ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di P({r, s, t}), atom {s} berada di bawah {r} ∪ {s, t}; atom itu juga berada di bawah suku {s, t}. Latihan: Jika atom p ≤ a ∨ b, sebutkan kesimpulan yang diperoleh. (Kunci: p ≤ a atau p ≤ b.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini untuk hasil gabung berhingga dan tidak menyatakan sifat serupa bagi hasil gabung sebarang dalam aljabar tak terhingga. Distributivitas aljabar Boolean merupakan bagian penting dari bukti.</p>
<h4>Keterkaitan</h4>
<p>Subbab E menggunakan sifat ini untuk membandingkan dua himpunan atom yang menghasilkan unsur sama. Subbab B kemudian memastikan bahwa atom berbeda memiliki hasil temu nol.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14.</p>
</details>
<details><summary><h3>E. Ketunggalan Himpunan Atom</h3></summary>
<p><strong>Catatan:</strong> Setiap unsur dalam aljabar Boolean terhingga merupakan hasil gabung atom-atom di bawahnya. Himpunan atom yang menghasilkan unsur tersebut tunggal: jika dua hasil gabung sama, setiap atom pada salah satunya harus berada di bawah atom pada yang lain, dan atom berbeda memiliki hasil temu nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa dua himpunan atom dengan hasil gabung sama harus merupakan himpunan yang sama.</p>
<h4>Poin bahasan</h4>
<p>Ambil atom p pada satu himpunan; kesamaan hasil gabung dan sifat subbab D menempatkan p di bawah atom pada himpunan lain. Gunakan subbab B untuk menyamakan kedua atom, lalu lakukan penalaran yang sama dengan membalik peran kedua himpunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan atom terhingga S, tulis ∨S bagi hasil gabung semua anggotanya. Jika S kosong, ∨S = 0; yang dibuktikan ialah ∨S = ∨T mengakibatkan S = T.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil p ∈ S; dari p ≤ ∨S = ∨T dan subbab D, ada q ∈ T dengan p ≤ q. Langkah 2: Karena p dan q atom, p ≤ q memaksa p = q, sehingga p ∈ T. Langkah 3: Maka S ⊆ T; dengan menukar S dan T diperoleh T ⊆ S, jadi S = T.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({r, s, t}), hasil gabung {{r}, {t}} ialah {r, t}; menambahkan atom {s} menghasilkan {r, s, t}, bukan unsur yang sama. Latihan: Jika ∨S = 0 dan S merupakan himpunan atom, apa nilai S? (Kunci: S = ∅.)</p>
<h4>Batas Cakupan</h4>
<p>Himpunan atom yang dibahas terhingga, sebagaimana aljabar Boolean dalam bab ini. Bukti memakai keberadaan hasil gabung dan sifat atom pada hasil gabung berhingga.</p>
<h4>Keterkaitan</h4>
<p>Subbab A sampai D membangun keberadaan, pemisahan, dan perilaku atom yang digunakan dalam bukti ini. Hasilnya memberi representasi unik setiap unsur sebagai hasil gabung himpunan atom di bawahnya.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14.</p>
</details>
</details>
<details><summary><h2>Bab 12: Representasi himpunan kuasa berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa setiap aljabar Boolean berhingga isomorfik dengan himpunan kuasa dari himpunan atomnya. Untuk X = At(B), tetapkan Φ(b) = {p ∈ X : p ≤ b} dan Ψ(S) = ∨p∈S p; pembahasan terbatas pada B berhingga dan tak trivial, sehingga X tidak kosong.</p>
<details><summary><h3>A. Dua pemetaan invers pada atom</h3></summary>
<p><strong>Catatan:</strong> Uraian ini menetapkan pemetaan dari unsur aljabar ke himpunan atom di bawahnya dan pemetaan balik melalui gabungan atom. Contoh tiga atom menghasilkan delapan unsur untuk memperjelas gagasan, bukan menggantikan bukti umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan penguraian setiap unsur menjadi gabungan atom dan membuktikan bahwa kedua pemetaan saling invers. Hasil ini menjadi dasar representasi B sebagai himpunan kuasa X.</p>
<h4>Poin bahasan</h4>
<p>Setiap unsur b merupakan gabungan semua atom yang berada di bawahnya; setiap atom yang berada di bawah gabungan atom tersebut berasal dari salah satu atom dalam gabungan. Kedua fakta itu memberi ΨΦ(b) = b dan ΦΨ(S) = S.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil X = At(B), Φ(b) = {p ∈ X : p ≤ b}, dan Ψ(S) = ∨p∈S p untuk S ⊆ X; gabungan kosong bernilai 0. Atom ialah unsur minimal tak nol, sedangkan ∨ menyatakan gabungan dalam kisi B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uraikan b sebagai gabungan semua atom p dengan p ≤ b, sehingga Ψ(Φ(b)) = b. Langkah 2: Gunakan sifat atom untuk menunjukkan bahwa p ≤ ∨S tepat ketika p termasuk S. Langkah 3: Simpulkan Φ(Ψ(S)) = S, termasuk saat S kosong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika X = {p, q, r}, maka Ψ({p, r}) = p ∨ r dan Φ(p ∨ r) = {p, r}; himpunan kuasanya memiliki 2³ = 8 unsur. Latihan: Hitung Ψ(∅) dan Φ(0) (Kunci: Ψ(∅) = 0 dan Φ(0) = ∅).</p>
<h4>Batas Cakupan</h4>
<p>Bukti memakai keterhinggaan B agar setiap unsur bukan nol berada di atas atom dan dapat diuraikan sebagai gabungan atom. Kesimpulan bab ini tidak menyatakan bahwa aljabar Boolean tak berhingga selalu sama dengan himpunan kuasa atomnya.</p>
<h4>Keterkaitan</h4>
<p>Alat: definisi atom dan penguraian unsur sebagai gabungan atom; Pemakai: subbab B–E. Pada subbab B, fakta bahwa Φ mencatat atom di bawah unsur digunakan untuk mengubah temu menjadi irisan.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>B. Pelestarian temu oleh pemetaan atom</h3></summary>
<p><strong>Catatan:</strong> Pemetaan Φ mengubah temu dua unsur menjadi irisan himpunan atom yang bersesuaian. Argumen ini hanya memerlukan definisi Φ dan tidak memerlukan koordinat tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan Φ(a ∧ b) = Φ(a) ∩ Φ(b) melalui kriteria ketercakupan atom. Pembaca juga dapat memperoleh Φ(0) = ∅ dari definisi atom.</p>
<h4>Poin bahasan</h4>
<p>Suatu atom berada di bawah a ∧ b tepat ketika atom itu berada di bawah a sekaligus di bawah b. Karena itu, anggota Φ(a ∧ b) persis anggota yang sama-sama berada dalam Φ(a) dan Φ(b).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk a, b ∈ B, simbol a ∧ b menyatakan temu dan Φ(a) = {p ∈ X : p ≤ a}. Irisan Φ(a) ∩ Φ(b) memuat tepat atom yang berada di bawah kedua unsur.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil atom p dan gunakan p ≤ a ∧ b tepat ketika p ≤ a dan p ≤ b. Langkah 2: Terjemahkan kedua syarat itu sebagai p ∈ Φ(a) dan p ∈ Φ(b). Langkah 3: Simpulkan Φ(a ∧ b) = Φ(a) ∩ Φ(b), serta Φ(0) = ∅ karena tidak ada atom di bawah 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada B = P({u, v}), atomnya {u} dan {v}; untuk a = {u, v} dan b = {v}, diperoleh Φ(a ∩ b) = {{v}} = Φ(a) ∩ Φ(b). Latihan: Tentukan Φ({u} ∩ {v}) (Kunci: ∅, sebab irisan unsur itu kosong).</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan ini mengikuti langsung dari definisi temu dan berlaku bagi unsur dalam aljabar Boolean yang dibahas. Pernyataan tersebut tidak dengan sendirinya membuktikan pelestarian gabungan atau komplemen.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A dan kriteria p ≤ a ∧ b; Pemakai: subbab C–E. Pada subbab C, perhatikan bahwa gabungan atom memerlukan argumen berbeda, yakni sifat atom sebagai unsur gabungan-prima.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>C. Pelestarian gabungan oleh pemetaan atom</h3></summary>
<p><strong>Catatan:</strong> Pemetaan Φ mengubah gabungan dua unsur menjadi gabungan himpunan atom. Langkah pentingnya ialah menggunakan sifat gabungan-prima atom dalam aljabar Boolean distributif, bukan menukar gabungan dengan temu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan Φ(a ∨ b) = Φ(a) ∪ Φ(b) dan membedakannya dari rumus pelestarian temu. Pembaca juga memahami bahwa sifat atom yang digunakan bergantung pada struktur Boolean.</p>
<h4>Poin bahasan</h4>
<p>Atom p berada di bawah a ∨ b tepat ketika p ≤ a atau p ≤ b. Dengan menerjemahkan kedua kemungkinan ke keanggotaan himpunan, diperoleh rumus gabungan yang tepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Simbol a ∨ b menyatakan gabungan dalam B, sedangkan Φ(a) memuat atom yang berada di bawah a. Sifat gabungan-prima berarti p ≤ a ∨ b mengakibatkan p ≤ a atau p ≤ b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan bahwa p ≤ a atau p ≤ b mengakibatkan p ≤ a ∨ b. Langkah 2: Untuk arah sebaliknya, gunakan distributivitas dan sifat atom agar p ≤ a ∨ b memaksa p ≤ a atau p ≤ b. Langkah 3: Ubah kesetaraan keanggotaan itu menjadi Φ(a ∨ b) = Φ(a) ∪ Φ(b).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({u, v, w}), ambil a = {u} dan b = {w}; maka Φ(a ∪ b) = {{u}, {w}} = Φ(a) ∪ Φ(b). Latihan: Hitung Φ({u} ∪ {v}) (Kunci: {{u}, {v}}).</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian berlaku dalam aljabar Boolean dan memanfaatkan distributivitasnya. Pada kisi distributif umum, jangan menyimpulkan rumus yang sama tanpa memeriksa bahwa unsur atom yang dipakai memang gabungan-prima.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A–B dan sifat gabungan-prima atom; Pemakai: subbab D–E. Pada subbab D, gabungan a ∨ a′ membantu menunjukkan bahwa setiap atom berada di bawah salah satu dari a atau a′.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>D. Pelestarian komplemen oleh pemetaan atom</h3></summary>
<p><strong>Catatan:</strong> Setiap atom berada di bawah tepat satu di antara a dan komplemennya a′. Karena itu, pemetaan Φ mengubah komplemen menjadi komplemen relatif terhadap himpunan seluruh atom X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan Φ(a′) = X \ Φ(a) dengan memisahkan pembuktian bahwa setiap atom tercakup dan bahwa kedua kemungkinan tidak bertumpang tindih. Pembaca juga dapat memeriksa nilai Φ pada 0 dan 1.</p>
<h4>Poin bahasan</h4>
<p>Dari a ∨ a′ = 1 dan sifat atom, setiap atom berada di bawah a atau a′. Kedua kemungkinan tidak dapat terjadi bersamaan karena a ∧ a′ = 0 dan atom bukan nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Komplemen a′ memenuhi a ∧ a′ = 0 dan a ∨ a′ = 1. Komplemen himpunan Φ(a) relatif terhadap X ditulis X \ Φ(a), yaitu atom yang tidak berada di bawah a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Untuk atom p, gunakan p = p ∧ 1 = (p ∧ a) ∨ (p ∧ a′) dan sifat atom untuk memperoleh p ≤ a atau p ≤ a′. Langkah 2: Gunakan a ∧ a′ = 0 untuk menolak kemungkinan p ≤ a dan p ≤ a′ sekaligus. Langkah 3: Simpulkan Φ(a′) = X \ Φ(a), Φ(0) = ∅, dan Φ(1) = X.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada P({u, v}), ambil a = {u}; komplemennya {v}, sehingga Φ({v}) = {{v}} = X \ Φ({u}). Latihan: Tentukan Φ(1′) (Kunci: Φ(0) = ∅).</p>
<h4>Batas Cakupan</h4>
<p>Komplemen yang digunakan adalah komplemen relatif terhadap unsur terbesar 1 dalam B. Kesimpulan ini menyatakan pelestarian komplemen, bukan bahwa setiap pemetaan antara himpunan sembarang otomatis melestarikan operasi Boolean.</p>
<h4>Keterkaitan</h4>
<p>Alat: subbab A–C dan identitas a ∧ a′ = 0 serta a ∨ a′ = 1; Pemakai: subbab E. Di sana, pelestarian gabungan, temu, dan komplemen melengkapi pembuktian bahwa Φ merupakan isomorfisme.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>E. Penggolongan aljabar Boolean berhingga</h3></summary>
<p><strong>Catatan:</strong> Pemetaan Φ dan Ψ saling invers serta melestarikan operasi Boolean, sehingga setiap aljabar Boolean berhingga tak trivial isomorfik dengan himpunan kuasa atomnya. Akibatnya, hingga isomorfisme, aljabar Boolean berhingga ditentukan oleh banyaknya atom.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyimpulkan B ≅ P(X) dengan menggabungkan hasil tentang pemetaan invers dan pelestarian operasi. Pembaca dapat pula menjelaskan mengapa jumlah atom, bukan nama atom, menentukan jenis isomorfisme.</p>
<h4>Poin bahasan</h4>
<p>Isomorfisme diperoleh dengan menggabungkan subbab A–D, sedangkan arah sebaliknya diperiksa dengan operasi himpunan pada P(X). Dua aljabar Boolean berhingga isomorfik tepat ketika banyak atomnya sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Notasi B ≅ P(X) menyatakan bahwa B isomorfik dengan himpunan kuasa X melalui pemetaan yang melestarikan operasi Boolean. Himpunan kuasa P(X) berisi semua bagian X, dengan temu berupa irisan, gabungan berupa gabungan, dan komplemen relatif terhadap X.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan subbab A untuk menunjukkan Φ dan Ψ saling invers. Langkah 2: Gunakan subbab B–D untuk memeriksa bahwa Φ melestarikan temu, gabungan, komplemen, 0, dan 1. Langkah 3: Simpulkan B ≅ P(X) dan, karena kardinalitas P(X) adalah 2ⁿ untuk n atom, bahwa n menentukan kelas isomorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika B memiliki tiga atom, maka B ≅ P({p, q, r}) dan memiliki 2³ = 8 unsur; pelabelan ulang atom tidak mengubah kelas isomorfismenya. Latihan: Berapa unsur aljabar Boolean berhingga dengan empat atom? (Kunci: 2⁴ = 16 unsur).</p>
<h4>Batas Cakupan</h4>
<p>Penggolongan ini berlaku untuk aljabar Boolean berhingga; banyak atomnya positif jika aljabar tidak trivial. Aljabar Boolean tak berhingga memerlukan pernyataan representasi dan pertimbangan tambahan, sehingga tidak dicakup oleh bukti ini.</p>
<h4>Keterkaitan</h4>
<p>Alat: seluruh subbab A–D; Pemakai: pembahasan aljabar Boolean sebagai kasus khusus. Representasi sebagai himpunan kuasa menjelaskan hubungan langsung antara atom, bagian himpunan, dan operasi Boolean.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
</details>
<details><summary><h2>Bab 13: Kardinalitas dan partisi subaljabar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aljabar Boolean berhingga tak trivial, banyak atomnya n ≥ 1, serta subaljabar pada himpunan kuasa berhingga. Ukuran aljabar Boolean berhingga adalah 2ⁿ karena setiap unsur ditentukan oleh himpunan atom yang berada di bawahnya; klasifikasi ini tidak mencakup fungsi Boolean atau bentuk normal baru.</p>
<details><summary><h3>A. Ukuran yang mungkin</h3></summary>
<p><strong>Catatan:</strong> Contoh terkecil, aljabar Boolean dengan dua unsur, menggambarkan bahwa setiap unsur berkaitan dengan himpunan atom tertentu. Contoh ini membantu memahami penghitungan, tetapi pembuktian ukuran umum memakai korespondensi dengan himpunan kuasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung kardinalitas aljabar Boolean berhingga tak trivial dari banyak atomnya. Pembaca juga dapat menjelaskan mengapa ukuran enam tidak mungkin.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung himpunan bagian atom; • memperoleh rumus ∣B∣ = 2ⁿ; • mengenali ukuran yang mungkin dan tidak mungkin bagi aljabar Boolean berhingga tak trivial.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan B aljabar Boolean berhingga tak trivial dan At(B) himpunan atomnya, dengan n = ∣At(B)∣ ≥ 1. Setiap unsur b ditentukan oleh atom-atom yang berada di bawah b.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Petakan setiap b ∈ B ke himpunan atom a dengan a ≤ b. Langkah 2: Gunakan dekomposisi setiap unsur sebagai gabungan atom untuk memperoleh korespondensi satu-satu antara B dan P(At(B)). Langkah 3: Hitung ∣B∣ = ∣P(At(B))∣ = 2ⁿ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika n = 3, maka ∣B∣ = 2³ = 8; karena 6 bukan pangkat dua, tidak ada aljabar Boolean berhingga tak trivial berukuran 6. Latihan: tentukan ukuran aljabar dengan empat atom (Kunci: 2⁴ = 16).</p>
<h4>Batas Cakupan</h4>
<p>Rumus klasifikasi berlaku bagi aljabar Boolean berhingga tak trivial; aljabar trivial tidak termasuk karena n ≥ 1. Contoh himpunan kuasa dalam bab ini juga memakai himpunan berhingga.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini dipakai pada subbab B untuk menghitung unsur interval dengan menghitung atom di bawah suatu unsur. Selanjutnya, penghitungan tersebut mendukung uraian subaljabar yang ditentukan oleh partisi.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>B. Ukuran interval dan ideal</h3></summary>
<p><strong>Catatan:</strong> Interval di bawah unsur a ditentukan oleh atom-atom yang berada di bawah a. Jika ada r atom demikian, interval dan ideal utama yang dibangkitkan oleh a masing-masing memiliki 2ʳ unsur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung ukuran interval di bawah a dan menjelaskan kaitannya dengan ideal utama. Pembaca juga dapat menggunakan top relatif a, bukan menganggap top interval selalu 1.</p>
<h4>Poin bahasan</h4>
<p>• Menghitung atom u dengan u ≤ a; • mengenali interval sebagai himpunan bagian atom tersebut; • menentukan ukuran ideal utama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis At(a) = {u ∈ At(B) : u ≤ a} dan r = ∣At(a)∣. Interval ↓a = {b ∈ B : b ≤ a} memiliki top a, sedangkan ideal utama yang dibangkitkan oleh a terdiri atas unsur-unsur b dengan b ≤ a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan semua atom u yang memenuhi u ≤ a. Langkah 2: Petakan setiap b ≤ a ke himpunan atom di bawah b; himpunan itu merupakan bagian dari At(a). Langkah 3: Gunakan korespondensi dengan P(At(a)) untuk memperoleh ∣↓a∣ = 2ʳ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam B₈, ambil a sebagai gabungan dua dari tiga atom; maka r = 2 dan ideal utama di bawah a memiliki 2² = 4 unsur, yaitu 0, dua atom itu, dan a. Latihan: jika a memuat tiga atom, berapa unsur ideal utamanya? (Kunci: 2³ = 8).</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan berlaku untuk aljabar Boolean berhingga dan unsur a yang ditinjau. Hasilnya tidak langsung diperluas ke struktur tak berhingga tanpa argumen tambahan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan korespondensi antara unsur dan himpunan atom. Hasil penghitungan ini membantu memahami atom sebagai blok pada partisi dalam subbab C.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>C. Subaljabar dari partisi</h3></summary>
<p><strong>Catatan:</strong> Partisi Π pada himpunan berhingga X menentukan subaljabar himpunan kuasa P(X). Unsur subaljabar itu adalah semua gabungan blok Π, termasuk gabungan kosong dan seluruh X.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk subaljabar dari suatu partisi dan memeriksa ketertutupan terhadap gabungan, irisan, dan komplemen relatif terhadap X. Pembaca juga dapat mengenali blok sebagai atom subaljabar.</p>
<h4>Poin bahasan</h4>
<p>• Membentuk semua gabungan blok; • memeriksa operasi aljabar Boolean; • mengidentifikasi atom subaljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Partisi Π adalah keluarga blok tak kosong, saling lepas, dan menutupi X. Tuliskan SΠ = {gabungan blok-blok Π}; unsur 0 adalah ∅ dan unsur 1 adalah X.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Daftarkan blok partisi yang saling lepas dan gabungannya yang menutupi X. Langkah 2: Bentuk semua gabungan blok, termasuk ∅ dan X. Langkah 3: Periksa bahwa gabungan dan irisan tetap merupakan gabungan blok serta komplemen relatif X juga demikian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk X = {1, 2, 3, 4} dan Π = {{1, 2}, {3, 4}}, diperoleh SΠ = {∅, {1, 2}, {3, 4}, X}, sehingga subaljabar memiliki 4 unsur dan dua atom. Latihan: berapa unsur subaljabar jika partisi memiliki tiga blok? (Kunci: 2³ = 8).</p>
<h4>Batas Cakupan</h4>
<p>Uraian ini berlaku bagi partisi berhingga dan subaljabar yang dibentuk oleh gabungan bloknya. Pembahasan tidak mengklasifikasikan kisi sembarang.</p>
<h4>Keterkaitan</h4>
<p>Penghitungan atom dan interval dari subbab sebelumnya membantu menghitung unsur subaljabar ini. Subbab D membalik sudut pandang dengan memperoleh partisi dari subaljabar yang telah diberikan.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>D. Partisi dari subaljabar</h3></summary>
<p><strong>Catatan:</strong> Setiap subaljabar S dari P(X), untuk X berhingga, menentukan partisi: blok-bloknya adalah atom-atom S. Setiap unsur S merupakan gabungan blok, sehingga partisi itu memulihkan seluruh subaljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menemukan atom subaljabar sebagai himpunan bagian tak kosong X dan membuktikan bahwa atom-atom tersebut membentuk partisi. Pembaca dapat memulihkan S dari partisi itu.</p>
<h4>Poin bahasan</h4>
<p>• Menentukan atom S; • membuktikan bahwa atom-atom saling lepas dan menutupi X; • menyatakan kembali setiap unsur sebagai gabungan blok.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan S subaljabar berhingga dari P(X), dengan operasi gabungan, irisan, dan komplemen relatif terhadap X. Atom S adalah unsur tak kosong minimal dalam S terhadap inklusi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih semua atom S; setiap atom merupakan himpunan bagian tak kosong X. Langkah 2: Gunakan bahwa irisan dua atom berbeda harus kosong, dan bahwa gabungan semua atom adalah X. Langkah 3: Nyatakan setiap unsur S sebagai gabungan atom-atom yang berada di dalamnya; atom-atom itu menjadi blok partisi yang memulihkan S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika S = {∅, {1, 2}, {3, 4}, X} pada X = {1, 2, 3, 4}, atomnya ialah {1, 2} dan {3, 4}; keduanya saling lepas dan gabungannya X. Latihan: berapa blok partisi yang ditentukan subaljabar dengan 8 unsur? (Kunci: 3 blok, sebab 2³ = 8).</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi ini berlaku untuk subaljabar berhingga P(X), dengan X berhingga. Kesimpulan tidak menyatakan klasifikasi bagi kisi atau aljabar Boolean sembarang.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menunjukkan cara membentuk subaljabar dari partisi; subbab ini menunjukkan arah sebaliknya. Kedua arah memberi korespondensi antara partisi X dan subaljabar P(X).</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
<details><summary><h3>E. Pemurnian dan inklusi</h3></summary>
<p><strong>Catatan:</strong> Partisi Π memurnikan partisi Σ jika setiap blok Π termuat dalam suatu blok Σ. Partisi yang lebih halus menghasilkan lebih banyak gabungan blok, sehingga subaljabarnya memuat subaljabar yang ditentukan oleh partisi lebih kasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membandingkan dua partisi melalui pemurnian dan menentukan arah inklusi subaljabar yang bersesuaian. Pembaca dapat memeriksa hubungan itu dengan menghitung gabungan blok.</p>
<h4>Poin bahasan</h4>
<p>• Menguji pemurnian; • menentukan arah inklusi; • menghubungkan jumlah blok dengan ukuran subaljabar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Π memurnikan Σ apabila setiap blok Σ merupakan gabungan blok Π. Gunakan SΠ dan SΣ untuk subaljabar yang terdiri atas semua gabungan blok masing-masing partisi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa apakah setiap blok Σ dapat ditulis sebagai gabungan blok Π. Langkah 2: Jika ya, setiap gabungan blok Σ juga merupakan gabungan blok Π, sehingga SΣ ⊆ SΠ. Langkah 3: Periksa arah sebaliknya secara terpisah; inklusi SΣ ⊆ SΠ setara dengan setiap blok Σ merupakan gabungan blok Π.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada X = {1, 2, 3}, partisi Σ = {{1, 2}, {3}} memiliki 2² = 4 gabungan, sedangkan partisi Π = {{1}, {2}, {3}} memiliki 2³ = 8; Π memurnikan Σ dan SΣ ⊆ SΠ. Latihan: jika Π memurnikan partisi satu blok {X}, apakah SΠ memuat SΣ? (Kunci: Ya, karena SΣ = {∅, X} dan keduanya selalu berada dalam SΠ).</p>
<h4>Batas Cakupan</h4>
<p>Hubungan yang dibahas terbatas pada partisi himpunan berhingga dan subaljabar himpunan kuasanya. Pemurnian tidak berarti kedua partisi sama; kesamaan hanya terjadi jika masing-masing memurnikan yang lain.</p>
<h4>Keterkaitan</h4>
<p>Subbab C dan D memberi korespondensi antara partisi dan subaljabar; subbab ini menerangkan cara inklusi subaljabar mencerminkan urutan parsial pemurnian. Penerapan berikutnya dapat memakai prapeta untuk memeriksa homomorfisme antarhimpunan kuasa.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15.</p>
</details>
</details>
<details><summary><h2>Bab 14: Homomorfisme Himpunan Kuasa dan Prapeta</h2></summary>
<p><strong>Catatan:</strong> Arah fungsi antarkumpulan berlawanan dengan arah homomorfisme Boolean yang dihasilkannya melalui prapeta. Bab ini membahas himpunan tak kosong berhingga, homomorfisme Boolean unital, dan cara mengenali fungsi yang mendasarinya tanpa menyamakan prapeta dengan citra langsung.</p>
<details><summary><h3>A. Prapeta sebagai homomorfisme</h3></summary>
<p><strong>Catatan:</strong> Untuk fungsi u:Y→X, prapeta u⁻¹ mengirim himpunan bagian X ke himpunan bagian Y. Citra langsung tidak selalu mempertahankan irisan; misalnya, fungsi yang tidak injektif dapat mengirim dua himpunan saling lepas ke himpunan yang beririsan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa prapeta mempertahankan gabungan, irisan, komplemen, himpunan kosong, dan himpunan semesta. Dengan demikian, pembaca dapat menunjukkan bahwa u⁻¹:P(X)→P(Y) merupakan homomorfisme Boolean unital.</p>
<h4>Poin bahasan</h4>
<p>• Prapeta mempertahankan gabungan dan irisan karena keanggotaan diperiksa melalui nilai u(y). • Prapeta komplemen adalah komplemen prapeta. • Himpunan semesta dan himpunan kosong dipetakan ke himpunan semesta dan himpunan kosong.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A⊆X, tetapkan u⁻¹(A)={y∈Y: u(y)∈A}; fungsi ini disebut prapeta yang dibangkitkan oleh u:Y→X. Himpunan kuasa P(X) dengan operasi gabungan, irisan, dan komplemen merupakan aljabar Boolean.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa y∈u⁻¹(A∩B) jika dan hanya jika u(y)∈A dan u(y)∈B. Langkah 2: Gunakan pemeriksaan keanggotaan yang sama untuk memperoleh prapeta gabungan dan komplemen. Langkah 3: Periksa u⁻¹(X)=Y dan u⁻¹(∅)=∅, lalu simpulkan bahwa prapeta mempertahankan operasi Boolean unital.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika u:{a,b}→{1,2} mengirim a dan b ke 1, maka u⁻¹({1})={a,b}, u⁻¹({2})=∅, dan u⁻¹({1}∪{2})={a,b}. Latihan: Tentukan u⁻¹({1}∩{2}) untuk fungsi tersebut. (Kunci: ∅, sama dengan u⁻¹({1})∩u⁻¹({2}).)</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku untuk fungsi u apa pun, tanpa syarat injektif atau surjektif. Yang dibuktikan ialah sifat prapeta, bukan bahwa citra langsung setiap fungsi merupakan homomorfisme Boolean.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan alat untuk memulihkan fungsi dari homomorfisme pada subbab B. Bedakan arah u:Y→X dari arah homomorfisme prapetanya, yaitu P(X)→P(Y).</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11, Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>B. Memulihkan fungsi titik</h3></summary>
<p><strong>Catatan:</strong> Misalkan f:P(X)→P(Y) homomorfisme Boolean unital dan X,Y berhingga tak kosong. Citra singleton pada X menentukan fungsi u:Y→X, sebab setiap titik Y berada dalam tepat satu citra singleton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa himpunan f({x}) untuk x∈X saling lepas dan gabungannya Y. Pembaca kemudian dapat menetapkan u(y)=x ketika y∈f({x}), serta menunjukkan bahwa f(A)=u⁻¹(A).</p>
<h4>Poin bahasan</h4>
<p>• Singleton berbeda saling lepas dan gabungannya X. • Homomorfisme unital mempertahankan irisan dan gabungan berhingga. • Keanggotaan pada citra sembarang A ditentukan oleh singleton penyusunnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap x∈X, tulis Fₓ=f({x}). Jika x≠x′, maka {x}∩{x′}=∅ sehingga Fₓ∩Fₓ′=∅; selain itu, gabungan semua Fₓ adalah f(X)=Y. Karena itu, setiap y∈Y menentukan tepat satu x dengan y∈Fₓ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan pemeliharaan irisan untuk membuktikan bahwa Fₓ saling lepas. Langkah 2: Gunakan X=⋃ₓ∈X{x} dan f(X)=Y untuk membuktikan bahwa gabungannya Y. Langkah 3: Tetapkan u(y)=x jika y∈Fₓ, lalu tulis A sebagai gabungan singleton untuk memperoleh f(A)=u⁻¹(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil u:{a,b,c}→{1,2} dengan u(a)=u(b)=1 dan u(c)=2; homomorfisme prapetanya memenuhi f({1})={a,b} dan f({2})={c}. Maka f({1,2})={a,b,c}, sedangkan f({1})∩f({2})=∅. Latihan: Tentukan f({2}) dan f(∅). (Kunci: {c} dan ∅.)</p>
<h4>Batas Cakupan</h4>
<p>Keberhinggaan memastikan setiap A⊆X merupakan gabungan berhingga singleton, sehingga pemeliharaan gabungan berhingga cukup. Kesimpulan ini tidak menyatakan bahwa setiap fungsi antarkumpulan mempertahankan operasi Boolean.</p>
<h4>Keterkaitan</h4>
<p>Subbab A membuktikan bahwa setiap fungsi u menghasilkan homomorfisme prapeta; subbab ini membuktikan arah sebaliknya untuk homomorfisme unital pada himpunan kuasa berhingga. Subbab C memakai fungsi yang dipulihkan ini untuk membandingkan arah komposisi.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11, Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>C. Komposisi berarah berlawanan</h3></summary>
<p><strong>Catatan:</strong> Prapeta membalik urutan komposisi fungsi. Karena itu, pencocokan daerah asal dan daerah kawan harus dilakukan sebelum menuliskan komposisi homomorfisme yang bersesuaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan identitas prapeta komposisi dengan memeriksa keanggotaan titik demi titik. Pembaca juga dapat menjelaskan mengapa urutan komposisi homomorfisme berlawanan dengan urutan komposisi fungsi.</p>
<h4>Poin bahasan</h4>
<p>• Prapeta komposisi sama dengan komposisi prapeta dalam urutan terbalik. • Kesamaan dapat diuji pada setiap titik. • Daerah asal dan daerah kawan tiap fungsi menentukan apakah komposisi terdefinisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil u:Y→X dan v:X→Z, sehingga v∘u:Y→Z. Untuk A⊆Z, prapeta (v∘u)⁻¹(A) adalah himpunan titik y∈Y yang memenuhi v(u(y))∈A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil A⊆Z dan y∈Y. Langkah 2: Uraikan y∈(v∘u)⁻¹(A) menjadi v(u(y))∈A, yang setara dengan u(y)∈v⁻¹(A). Langkah 3: Simpulkan (v∘u)⁻¹(A)=u⁻¹(v⁻¹(A)), sehingga komposisi fungsi berpadanan dengan komposisi prapeta berurutan terbalik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan u:{a,b}→{1,2} dengan u(a)=1 dan u(b)=2, serta v:{1,2}→{p,q} dengan v(1)=p dan v(2)=q. Untuk A={p}, diperoleh (v∘u)⁻¹(A)={a}=u⁻¹(v⁻¹(A)). Latihan: Hitung kedua sisi untuk A={q}. (Kunci: {b}.)</p>
<h4>Batas Cakupan</h4>
<p>Identitas ini berlaku bagi komposisi fungsi dengan daerah asal dan daerah kawan yang cocok, tanpa syarat bahwa fungsi-fungsi tersebut bijektif. Identitas tersebut tidak membenarkan penghilangan pemeriksaan arah pemetaan.</p>
<h4>Keterkaitan</h4>
<p>Subbab B menunjukkan cara memperoleh fungsi dari homomorfisme, sedangkan subbab ini menerangkan perilaku komposisinya. Subbab D dan E menggunakan hubungan antara sifat fungsi dan sifat injektif atau surjektif homomorfisme prapeta.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11, Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>D. Kriteria injektif untuk homomorfisme</h3></summary>
<p><strong>Catatan:</strong> Untuk u:Y→X dan f=u⁻¹:P(X)→P(Y), injektivitas f setara dengan surjektivitas u. Bukti memakai dua arah: titik yang dicapai u membedakan himpunan berbeda, sedangkan titik X yang tidak dicapai membuat dua prapeta sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa f injektif jika dan hanya jika u surjektif. Contoh berukuran kecil membantu memeriksa mengapa banyak titik Y saja tidak menjamin u surjektif.</p>
<h4>Poin bahasan</h4>
<p>• Jika u surjektif, setiap titik X memiliki prapeta. • Titik dalam selisih simetris dua himpunan membedakan prapetanya. • Jika u tidak surjektif, singleton titik yang terlewat dan himpunan kosong memiliki prapeta sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Injektivitas f berarti f(A)=f(B) mengakibatkan A=B. Surjektivitas u berarti untuk setiap x∈X terdapat y∈Y dengan u(y)=x; selisih simetris A△B memuat titik yang berada tepat pada salah satu dari A dan B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Andaikan u surjektif dan A≠B, lalu pilih x∈A△B. Langkah 2: Pilih y∈Y dengan u(y)=x; titik y berada tepat pada salah satu u⁻¹(A) dan u⁻¹(B), sehingga prapeta berbeda. Langkah 3: Jika u tidak surjektif, pilih x yang tidak dicapai; maka u⁻¹({x})=u⁻¹(∅)=∅, sehingga f tidak injektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Fungsi dari Y={a,b} ke X={1,2,3} tidak mungkin surjektif, sebab dua titik hanya dapat mencapai paling banyak dua titik X. Akibatnya, homomorfisme prapetanya tidak injektif. Latihan: Apakah fungsi dari {a,b,c} ke {1,2} dapat surjektif? (Kunci: Dapat, misalnya a↦1, b↦1, c↦2.)</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan ini berlaku untuk homomorfisme yang berasal dari fungsi u melalui prapeta. Argumen tidak mengandalkan pilihan ukuran tertentu selain keberadaan titik yang terlewat pada arah kedua.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi representasi dari subbab B dengan mengaitkan sifat homomorfisme pada prapeta dengan sifat fungsi dasarnya. Kriteria pasangannya untuk surjektivitas homomorfisme dibuktikan pada subbab E.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11, Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>E. Kriteria surjektif untuk homomorfisme</h3></summary>
<p><strong>Catatan:</strong> Untuk f=u⁻¹:P(X)→P(Y), surjektivitas f setara dengan injektivitas u. Jika u injektif, setiap himpunan bagian Y merupakan prapeta suatu himpunan bagian X; jika dua titik Y memiliki nilai u yang sama, prapeta tidak dapat memisahkan keduanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa f surjektif jika dan hanya jika u injektif. Pembaca juga dapat menggunakan tabrakan nilai u untuk menunjukkan bahwa singleton tertentu tidak berada dalam citra f.</p>
<h4>Poin bahasan</h4>
<p>• Jika u injektif, himpunan bagian Y dapat diperoleh sebagai prapeta citra langsungnya. • Jika u tidak injektif, dua titik yang berbagi nilai u selalu muncul bersama dalam setiap prapeta. • Kedua arah membentuk kriteria yang setara.</p>
<h4>Definisi &amp; notasi</h4>
<p>Surjektivitas f berarti setiap T⊆Y sama dengan u⁻¹(A) untuk suatu A⊆X. Injektivitas u berarti u(y)=u(y′) hanya jika y=y′; citra langsung u(T) adalah {u(y):y∈T} dan tidak perlu mempertahankan operasi Boolean.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Andaikan u injektif dan ambil T⊆Y. Langkah 2: Tetapkan A=u(T); injektivitas memastikan u⁻¹(A)=T. Langkah 3: Jika u tidak injektif, pilih y≠y′ dengan u(y)=u(y′); setiap prapeta yang memuat y juga memuat y′, sehingga {y} tidak tercapai dan f tidak surjektif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk u:{a,b,c}→{1,2}, dengan u(a)=u(b)=1 dan u(c)=2, setiap prapeta himpunan bagian X memuat a dan b bersama-sama atau tidak memuat keduanya. Jadi {a} bukan nilai f, sehingga f tidak surjektif. Latihan: Apakah fungsi identitas u:{a,b}→{a,b} menghasilkan homomorfisme prapeta surjektif? (Kunci: Ya, setiap T⊆{a,b} ialah u⁻¹(T).)</p>
<h4>Batas Cakupan</h4>
<p>Kriteria ini berlaku untuk homomorfisme unital pada himpunan kuasa berhingga yang direpresentasikan sebagai prapeta. Contoh fungsi yang tidak injektif menunjukkan kegagalan surjektivitas homomorfisme, bukan kegagalan sifat homomorfisme.</p>
<h4>Keterkaitan</h4>
<p>Subbab D memberikan pasangan kriteria untuk injektivitas homomorfisme; keduanya menunjukkan bahwa sifat homomorfisme berubah berlawanan dengan sifat fungsi dasarnya. Bersama subbab A dan B, hasil ini melengkapi deskripsi homomorfisme Boolean unital di antara himpunan kuasa.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11, Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
</details>
<details><summary><h2>Bab 15: Automorfisme dan simetri atom</h2></summary>
<p><strong>Catatan:</strong> Pada aljabar Boolean terhingga B yang isomorfik dengan himpunan kuasa P(X), setiap automorfisme ditentukan oleh permutasi atom-atomnya, dan setiap permutasi atom menentukan tepat satu automorfisme. Bab ini membahas akibatnya bagi orbit dan penstabil unsur; simetri struktur tidak dengan sendirinya menyatakan simetri pengawatan atau waktu.</p>
<details><summary><h3>A. Atom tetap di bawah isomorfisme</h3></summary>
<p><strong>Catatan:</strong> Isomorfisme kisi mempertahankan urutan parsial dan karena itu membawa atom ke atom. Contoh unsur puncak bukan atom untuk |X| lebih dari satu hanya membantu membedakan unsur puncak dari atom, bukan membuktikan pernyataan umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa automorfisme mempertahankan atom dan mengapa tindakannya pada atom merupakan permutasi. Atom ialah unsur minimal tak nol dalam aljabar Boolean.</p>
<h4>Poin bahasan</h4>
<p>Isomorfisme mempertahankan hubungan ≤ dan unsur nol. Karena itu, citra atom tetap minimal di antara unsur tak nol, dan kebalikan isomorfisme memastikan semua atom tercakup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk p atom, interval [0,p] hanya memuat 0 dan p. Automorfisme f mempertahankan urutan, sehingga f memetakan interval tersebut secara bijektif ke [0,f(p)].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil atom p dan perhatikan [0,p]={0,p}. Langkah 2: Terapkan f untuk memperoleh [0,f(p)]={0,f(p)}. Langkah 3: Simpulkan f(p) atom; karena f bijektif, pembatasannya pada himpunan atom adalah permutasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam B=P({a,b,c}), unsur {a} adalah atom dan setiap automorfisme mengirimnya ke salah satu dari tiga atom. Latihan: Berapa banyak atom B? (Kunci: Tiga, yaitu {a}, {b}, dan {c}.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku bagi isomorfisme aljabar Boolean, termasuk aljabar terhingga yang dibahas di sini. Contoh unsur puncak bukan atom ketika |X| lebih dari satu bukan pengganti bukti bahwa semua atom dipertahankan.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini digunakan pada subbab B untuk membangun automorfisme dari permutasi atom. Pembedaan antara unsur puncak dan atom juga mencegah kekeliruan saat menafsirkan interval [0,p].</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>B. Memperluas permutasi atom</h3></summary>
<p><strong>Catatan:</strong> Permutasi atom diperluas dengan mengirim setiap unsur ke gabungan atom-atom yang merupakan bagiannya. Contoh pertukaran dua atom pada B₄ mengilustrasikan cara kerja tersebut, sedangkan pemeriksaan operasi membuktikan bahwa pemetaan itu automorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun automorfisme dari permutasi atom dan memeriksa bahwa pemetaan itu mempertahankan gabungan, irisan, komplemen, nol, serta unsur puncak.</p>
<h4>Poin bahasan</h4>
<p>Unsur dipandang sebagai himpunan atom penyusunnya. Pemetaan yang menerapkan permutasi pada setiap atom penyusun mempertahankan operasi himpunan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan σ permutasi himpunan atom dan Φ(a) himpunan atom di bawah a. Tetapkan f(a) sebagai unsur dengan atom penyusun σ[Φ(a)]; dalam P(X), rumusnya f(S)={σ(x): x∈S}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Nyatakan a sebagai gabungan atom-atom di bawahnya. Langkah 2: Ganti setiap atom p dengan σ(p) untuk memperoleh f(a). Langkah 3: Gunakan kebijektifan σ untuk memastikan gabungan, irisan, dan komplemen dipertahankan, sehingga f automorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam P({a,b}), pertukaran a dan b mengirim {a} ke {b}, {b} ke {a}, dan {a,b} ke dirinya sendiri. Latihan: Pada P({a, b, c}), ke mana {a, c} dipetakan jika σ menukar a dan b serta menetapkan c? (Kunci: {b, c}.)</p>
<h4>Batas Cakupan</h4>
<p>Konstruksi ini menggunakan representasi unsur sebagai gabungan atom, yang berlaku bagi aljabar Boolean terhingga. Untuk aljabar tanpa atom, langkah tersebut tidak dapat diterapkan begitu saja.</p>
<h4>Keterkaitan</h4>
<p>Subbab A memastikan bahwa automorfisme memang menginduksi permutasi atom; subbab ini membuktikan arah sebaliknya. Subbab C menggunakan kedua arah itu untuk menetapkan banyaknya automorfisme.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>C. Ketunggalan perluasan</h3></summary>
<p><strong>Catatan:</strong> Setiap unsur aljabar Boolean terhingga merupakan gabungan atom-atom di bawahnya. Akibatnya, citra atom menentukan citra setiap unsur, sehingga perluasan permutasi atom menjadi automorfisme bersifat tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bahwa automorfisme ditentukan sepenuhnya oleh tindakannya pada atom dan memperoleh Aut(B) ≅ Sₙ apabila B memiliki n atom.</p>
<h4>Poin bahasan</h4>
<p>Penguraian unsur menjadi atom memberikan keunikan citra. Setiap permutasi atom memiliki tepat satu perluasan, dan komposisi perluasan sesuai dengan komposisi permutasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis Φ(a)={p: p atom dan p≤a}. Untuk B terhingga, a=∨Φ(a), dengan gabungan kosong bernilai 0; Aut(B) menyatakan grup automorfisme B dan Sₙ grup permutasi atas n objek.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Uraikan a sebagai gabungan atom-atom p≤a. Langkah 2: Untuk automorfisme f, hitung f(a)=∨{f(p): p≤a}. Langkah 3: Gunakan subbab B untuk memperoleh perluasan bagi setiap permutasi; keunikan dan kesesuaian komposisi memberi Aut(B) ≅ Sₙ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika B memiliki tiga atom, maka |Aut(B)|=3!=6, bukan 2⁶; keenam automorfisme tepat berasal dari enam permutasi atom. Latihan: Hitung |Aut(B)| untuk empat atom. (Kunci: 4!=24.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan mengandaikan B terhingga dan setiap unsur merupakan gabungan atom di bawahnya. Rumus banyaknya automorfisme tidak menyatakan bahwa setiap permutasi unsur B adalah automorfisme.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menjadi dasar pengelompokan unsur menurut orbit pada subbab D. Penentuan penstabil pada subbab E kemudian menggunakan grup permutasi Sₙ.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>D. Orbit unsur berhingga</h3></summary>
<p><strong>Catatan:</strong> Dalam himpunan kuasa dengan n atom, permutasi atom mempertahankan banyaknya atom di bawah setiap unsur. Sebaliknya, dua unsur dengan banyak atom yang sama saling dipetakan oleh suatu permutasi, sehingga orbit tepat dikelompokkan menurut kardinalitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggolongkan orbit unsur di bawah tindakan grup automorfisme. Memahami mengapa kardinalitas himpunan atom penyusun menjadi invarian orbit yang lengkap.</p>
<h4>Poin bahasan</h4>
<p>Permutasi mempertahankan kardinalitas himpunan. Untuk dua himpunan bagian dengan kardinalitas sama, bijeksi antara keduanya dan antara komplemennya dapat digabung menjadi permutasi seluruh atom.</p>
<h4>Definisi &amp; notasi</h4>
<p>Orbit a ialah himpunan {f(a): f∈Aut(B)}. Jika B=P(X), ukuran orbit suatu unsur bergantung pada banyaknya anggota himpunan bagian yang mewakilinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung r, banyaknya atom di bawah a. Langkah 2: Untuk unsur b dengan r atom di bawahnya, pilih bijeksi antara atom di bawah a dan b serta antara komplemennya. Langkah 3: Gabungkan kedua bijeksi menjadi permutasi; perluas menurut subbab B untuk memperoleh f(a)=b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada P({a,b,c}), orbit unsur berukuran satu ialah {{a},{b},{c}} dan mempunyai tiga anggota. Latihan: Berapa banyak unsur dalam orbit unsur berukuran dua pada P({a,b,c,d})? (Kunci: Banyak himpunan bagian berukuran dua ialah 4!/(2!2!)=6.)</p>
<h4>Batas Cakupan</h4>
<p>Penggolongan ini berlaku bagi aljabar Boolean terhingga dengan tindakan penuh grup automorfismenya. Jika hanya sebagian automorfisme diperbolehkan, unsur dengan kardinalitas sama belum tentu berada dalam satu orbit.</p>
<h4>Keterkaitan</h4>
<p>Subbab C menyediakan semua permutasi atom yang diperlukan untuk membuktikan kesamaan orbit. Subbab E menghitung penstabil suatu unsur dan memeriksa ukuran orbit melalui teorema orbit-penstabil.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
<details><summary><h3>E. Penstabil unsur</h3></summary>
<p><strong>Catatan:</strong> Jika unsur a memuat r dari n atom, permutasi yang menstabilkan a harus mempertahankan himpunan atom di bawah a dan komplemennya. Kedua bagian dapat dipermutasi secara bebas, sehingga penstabilnya isomorfik dengan Sᵣ × Sₙ₋ᵣ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penstabil unsur berdasarkan pemisahan atom di dalam dan di luar unsur. Memeriksa hasilnya dengan teorema orbit-penstabil.</p>
<h4>Poin bahasan</h4>
<p>Penstabil mempertahankan kedua himpunan atom secara terpisah. Ukurannya adalah r!(n−r)!, sedangkan ukuran orbitnya adalah banyaknya himpunan bagian berukuran r.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penstabil a ialah {f∈Aut(B): f(a)=a}. Jika Φ(a) memuat r dari n atom, maka |Stab(a)|=r!(n−r)! dan |Aut(B)|=n!.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pisahkan atom menjadi Φ(a) dan komplemennya. Langkah 2: Pilih secara bebas permutasi pada masing-masing bagian, sehingga penstabil isomorfik dengan Sᵣ × Sₙ₋ᵣ. Langkah 3: Hitung indeks n!/[r!(n−r)!] untuk mendapatkan ukuran orbit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada P({a,b,c,d}), unsur {a} memiliki penstabil berukuran 1!3!=6 dan orbit berukuran 24/6=4. Latihan: Untuk unsur {a,b}, hitung orde penstabil dan ukuran orbit. (Kunci: Orde penstabil 2!2!=4 dan ukuran orbit 24/4=6.)</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk grup penuh automorfisme aljabar Boolean terhingga. Penstabil dihitung sebagai grup permutasi yang mempertahankan unsur, bukan sebagai himpunan semua unsur yang memiliki ukuran sama.</p>
<h4>Keterkaitan</h4>
<p>Subbab D mengidentifikasi orbit berdasarkan banyak atom penyusun; hasil penstabil ini mengonfirmasi ukurannya melalui teorema orbit-penstabil. Materi berikutnya dapat menggunakan gagasan orbit tanpa menganggap contoh bab ini sebagai teorema baru.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 15; Davey &amp; Priestley (2002) Bab 5.</p>
</details>
</details>
<details><summary><h2>Bab 16: Gelanggang Boolean dan karakteristik dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hubungan antara kisi Boolean dan gelanggang Boolean secara aljabar, tanpa mengandaikan bentuk normal logika. Pada gelanggang Boolean unital, penjumlahan ditulis a+b dan perkalian ab, dengan a+b sebagai selisih simetris serta ab sebagai irisan; syarat utamanya ialah x²=x untuk setiap x. Gelanggang nol hanya muncul sebagai kuosien degenerat, bukan sebagai gelanggang Boolean taktrivial.</p>
<details><summary><h3>A. Penjumlahan selisih simetris</h3></summary>
<p><strong>Catatan:</strong> Penjumlahan pada himpunan kuasa dapat dipahami sebagai selisih simetris, tetapi contoh itu hanya ilustrasi. Untuk menjelaskan sifat asosiatif, tinjau delapan bagian saling lepas yang ditentukan oleh keanggotaan pada tiga himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan asosiativitas penjumlahan, unsur nol, dan persamaan a+a=0, lalu mengenali struktur grup abelian aditif.</p>
<h4>Poin bahasan</h4><p>Penjumlahan sebagai selisih simetris; delapan bagian keanggotaan; komutativitas, unsur nol, dan invers aditif.</p>
<h4>Definisi &amp; notasi</h4><p>Pada himpunan kuasa, A+B=A△B, yaitu unsur yang berada tepat pada salah satu dari A dan B. Dalam gelanggang Boolean, notasi a+b menyatakan penjumlahan tersebut, sedangkan 0 menyatakan unsur nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bagi semesta menjadi delapan bagian menurut keanggotaan pada A, B, dan C. Langkah 2: Pada kedua pengelompokan (A△B)△C dan A△(B△C), suatu bagian terpilih tepat ketika jumlah keanggotaannya ganjil. Langkah 3: Gunakan definisi untuk memperoleh asosiativitas; periksa pula A△B=B△A, A△∅=A, dan A△A=∅.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Jika A={1,2} dan B={2,3}, maka A△B={1,3}; selanjutnya (A△B)△B={1,2}=A. Latihan: hitung {1,2}△{2,3}△{3,4} dengan dua pengelompokan (Kunci: {1,4} untuk keduanya).</p>
<h4>Batas Cakupan</h4><p>Argumen delapan bagian menggambarkan sifat selisih simetris pada himpunan, bukan pengganti pembuktian bagi setiap struktur abstrak. Kesimpulan grup aditif berlaku setelah operasi memenuhi aksioma yang dibahas.</p>
<h4>Keterkaitan</h4><p>Alat: definisi selisih simetris; pemakai: subbab B–F. Bekal ini membantu membaca distribusi pada subbab B, sedangkan hasil tentang karakteristik dua pada subbab C dipakai untuk membuktikan komutativitas pada subbab D.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 19; Davey &amp; Priestley (2002) Bab 4.</p></details>
<details><summary><h3>B. Distributivitas gelanggang</h3></summary>
<p><strong>Catatan:</strong> Perkalian berupa irisan dan penjumlahan berupa selisih simetris pada himpunan memberi cara konkret untuk memahami distributivitas. Pembuktian umum tetap harus bertumpu pada pemisahan suku-suku, bukan pada satu contoh himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menunjukkan bahwa perkalian mendistribusikan terhadap penjumlahan dan menerapkan identitas a(b+c)=ab+ac.</p>
<h4>Poin bahasan</h4><p>Ekspansi selisih simetris; pemisahan bagian yang saling lepas; distributivitas kiri dan kanan pada gelanggang Boolean komutatif.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan a+b untuk penjumlahan gelanggang, ab untuk perkalian, dan a′ untuk komplemen dalam gambaran kisi. Pada himpunan, operasi itu masing-masing bersesuaian dengan △, irisan, dan komplemen.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tulis b△c sebagai gabungan bagian b∩c′ dan b′∩c yang saling lepas. Langkah 2: Iris masing-masing bagian dengan a; hasilnya ab∩c′ dan ab′∩c. Langkah 3: Gabungkan kedua bagian dengan selisih simetris untuk memperoleh a(b+c)=ab+ac; gunakan komutativitas perkalian untuk bentuk distributif lainnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Ambil a={1,2}, b={1}, dan c={2}; maka b△c={1,2}, sehingga a∩(b△c)={1,2}, sama dengan (a∩b)△(a∩c). Latihan: periksa identitas untuk a={1,2,3}, b={1,2}, c={2,3} (Kunci: kedua ruas sama dengan {1,3}).</p>
<h4>Batas Cakupan</h4><p>Pemisahan menjadi dua bagian bergantung pada operasi selisih simetris dan komplemen dalam contoh himpunan. Untuk gelanggang abstrak, distributivitas harus dinyatakan atau diturunkan dari aksioma yang sesuai.</p>
<h4>Keterkaitan</h4><p>Alat: subbab A dan identitas operasi himpunan; pemakai: subbab E dan F. Distributivitas diperlukan untuk memeriksa rumus operasi kisi dari operasi gelanggang serta untuk memastikan pemetaan mempertahankan operasi.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 19; Davey &amp; Priestley (2002) Bab 4.</p></details>
<details><summary><h3>C. Karakteristik dua gelanggang Boolean</h3></summary>
<p><strong>Catatan:</strong> Sifat idempoten x²=x memaksa setiap gelanggang Boolean unital memiliki karakteristik dua. Penurunan ini memakai ekspansi kuadrat dan tidak mengasumsikan gelanggang komutatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menurunkan 2x=0 dari sifat idempoten dan menyimpulkan bahwa dua kali unsur satuan sama dengan nol.</p>
<h4>Poin bahasan</h4><p>Substitusi x+1; ekspansi kuadrat; penghapusan suku yang sama; karakteristik dua.</p>
<h4>Definisi &amp; notasi</h4><p>Gelanggang Boolean unital memenuhi x²=x untuk setiap x dan mempunyai unsur satuan 1. Karakteristik dua berarti 1+1=0, sehingga x+x=0 untuk setiap unsur x.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah 1: Terapkan sifat idempoten pada x+1, sehingga (x+1)²=x+1. Langkah 2: Ekspansi memberi x²+x+x+1=x+1. Langkah 3: Gunakan x²=x dan sederhanakan kedua ruas untuk memperoleh x+x=0; dengan x=1 diperoleh 1+1=0.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada himpunan kuasa {∅,{1}}, penjumlahannya △; untuk A={1}, berlaku A△A=∅, yaitu unsur nol, dan ∅△∅=∅. Latihan: hitung 1+1 dalam gelanggang Boolean dengan unsur satuan 1 (Kunci: 0).</p>
<h4>Batas Cakupan</h4><p>Kesimpulan karakteristik dua menggunakan satuan dan syarat x²=x bagi semua unsur. Jangan menyimpulkan bahwa setiap gelanggang berkarakteristik dua adalah gelanggang Boolean, sebab syarat idempoten tetap diperlukan.</p>
<h4>Keterkaitan</h4><p>Alat: identitas idempoten dan ekspansi gelanggang; pemakai: subbab D–F. Hasil 2x=0 mengubah persamaan xy+yx=0 menjadi xy=yx, sehingga menjadi bekal langsung bagi pembuktian berikutnya.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 19; Davey &amp; Priestley (2002) Bab 4.</p></details>
<details><summary><h3>D. Komutativitas gelanggang Boolean</h3></summary>
<p><strong>Catatan:</strong> Komutativitas perkalian tidak perlu diasumsikan dalam subbab ini. Sifat idempoten dan karakteristik dua cukup untuk menurunkannya secara langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat memakai sifat idempoten pada x+y untuk membuktikan bahwa xy=yx.</p>
<h4>Poin bahasan</h4><p>Ekspansi (x+y)²; pembatalan suku kuadrat; hubungan xy+yx=0; penggunaan karakteristik dua.</p>
<h4>Definisi &amp; notasi</h4><p>Anggap penjumlahan gelanggang komutatif dan setiap unsur memenuhi x²=x. Hasil subbab C memberi z+z=0 untuk setiap unsur z, tanpa prasyarat komutativitas perkalian.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah 1: Terapkan idempotensi pada x+y dan kembangkan (x+y)²=x+y menjadi x²+xy+yx+y²=x+y. Langkah 2: Ganti x² dengan x dan y² dengan y, lalu kurangi suku yang sama untuk memperoleh xy+yx=0. Langkah 3: Karena −yx=yx dalam karakteristik dua, simpulkan xy=yx.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pada himpunan kuasa {1,2}, ambil A={1} dan B={1,2}; maka A∩B={1}=B∩A, dan A△B={2}. Latihan: bandingkan A∩B dengan B∩A untuk A={2,3} dan B={1,2} (Kunci: keduanya {2}).</p>
<h4>Batas Cakupan</h4><p>Pembuktian berlaku pada gelanggang Boolean dengan penjumlahan gelanggang biasa dan sifat idempoten bagi setiap unsur. Komutativitas yang diperoleh adalah sifat perkalian, bukan asumsi awal.</p>
<h4>Keterkaitan</h4><p>Alat: subbab C; pemakai: subbab E dan F. Komutativitas membenarkan perlakuan simetris terhadap hasil kali dalam rumus irisan dan mendukung pemulihan operasi kisi dari operasi gelanggang.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 19; Davey &amp; Priestley (2002) Bab 4.</p></details>
<details><summary><h3>E. Memulihkan operasi kisi</h3></summary>
<p><strong>Catatan:</strong> Operasi kisi Boolean dapat dibentuk kembali dari operasi gelanggang, sehingga kedua gambaran tersebut memuat informasi yang sama. Rumus-rumusnya harus diperiksa dengan identitas gelanggang, bukan hanya diuji pada contoh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menentukan irisan, gabungan, dan komplemen menggunakan perkalian, penjumlahan, serta unsur satuan gelanggang Boolean.</p>
<h4>Poin bahasan</h4><p>Rumus x∧y=xy, x∨y=x+y+xy, dan x′=1+x; pemeriksaan komplemen; pemulihan operasi selisih simetris.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk gelanggang Boolean unital, tetapkan x∧y=xy, x∨y=x+y+xy, dan x′=1+x. Simbol ∧, ∨, dan ′ menyatakan operasi kisi yang hendak dipulihkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah 1: Periksa x(1+x)=x+x²=0, sehingga x dan x′ saling lepas. Langkah 2: Hitung x∨x′=x+(1+x)+x(1+x)=1. Langkah 3: Gunakan distributivitas dan idempotensi untuk memeriksa hukum kisi; selisih simetris kembali menjadi penjumlahan gelanggang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Dalam gelanggang himpunan kuasa P({1,2}), untuk A={1} dan B={2}, diperoleh A∧B=∅, A∨B={1,2}, dan A′={2}. Latihan: tentukan komplemen {2} di P({1,2}) (Kunci: {1}).</p>
<h4>Batas Cakupan</h4><p>Rumus tersebut memerlukan gelanggang Boolean unital; unsur 1 diperlukan untuk mendefinisikan komplemen. Hukum kisi dan sifat distributif tetap perlu dibuktikan dari aksioma, tidak cukup dinyatakan berdasarkan notasi.</p>
<h4>Keterkaitan</h4><p>Alat: subbab B–D; pemakai: subbab F dan pembahasan pemetaan. Rumus operasi kisi menjelaskan cara beralih antara bahasa gelanggang dan bahasa kisi Boolean tanpa mengubah struktur yang dikaji.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 19; Davey &amp; Priestley (2002) Bab 4.</p></details>
<details><summary><h3>F. Pemetaan Boolean dan gelanggang</h3></summary>
<p><strong>Catatan:</strong> Kesepadanan antara kisi Boolean dan gelanggang Boolean berlaku pula bagi pemetaannya, asalkan operasi dan unsur satuan yang relevan dipertahankan. Rumus pada subbab E menunjukkan operasi mana yang harus diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menerjemahkan homomorfisme Boolean menjadi homomorfisme gelanggang unital dan menjelaskan arah baliknya.</p>
<h4>Poin bahasan</h4><p>Pemeliharaan irisan dan selisih simetris; pemeliharaan gabungan serta komplemen; korespondensi pemetaan dua arah.</p>
<h4>Definisi &amp; notasi</h4><p>Homomorfisme Boolean mempertahankan operasi kisi dan komplemen. Homomorfisme gelanggang unital mempertahankan penjumlahan, perkalian, dan unsur satuan; gunakan rumus subbab E untuk menghubungkan kedua pengertian.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah 1: Misalkan f mempertahankan penjumlahan, perkalian, dan 1; maka f(xy)=f(x)f(y) serta f(1+x)=1+f(x). Langkah 2: Gunakan x∨y=x+y+xy untuk memperoleh f(x∨y)=f(x)∨f(y), sementara operasi irisan dipertahankan melalui perkalian. Langkah 3: Sebaliknya, pemeliharaan operasi Boolean memberi pemeliharaan selisih simetris dan irisan, sehingga menghasilkan homomorfisme gelanggang.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: Pemetaan identitas pada P({1,2}) mempertahankan irisan, selisih simetris, gabungan, komplemen, dan ∅; karenanya menjadi homomorfisme Boolean maupun gelanggang. Latihan: apakah pemetaan identitas mempertahankan unsur satuan {1,2} (Kunci: ya).</p>
<h4>Batas Cakupan</h4><p>Pernyataan dua arah mensyaratkan pemetaan mempertahankan operasi yang disebutkan, dan arah gelanggang unital mensyaratkan f(1)=1. Pemetaan yang tidak memenuhi syarat itu tidak otomatis menjadi homomorfisme dalam kedua bahasa.</p>
<h4>Keterkaitan</h4><p>Alat: subbab E; pemakai: pembahasan pemetaan dan hasil kali gelanggang pada bab berikutnya. Periksa setiap operasi melalui rumus yang sesuai, bukan hanya menyimpulkan bahwa pemetaan menjaga struktur dari satu sifat saja.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 19; Davey &amp; Priestley (2002) Bab 4.</p></details>
</details>
<details><summary><h2>Bab 17: Pemecahan melalui idempoten</h2></summary>
<p><strong>Catatan:</strong> Dalam gelanggang Boolean, setiap unsur a memenuhi a²=a dan komplemennya adalah a′=1+a; kedua idempoten ini saling ortogonal dan memungkinkan pemecahan gelanggang menjadi hasil kali dua ideal. Bab ini membahas pemecahan tersebut dalam gelanggang Boolean unital, bukan teori pemecahan umum untuk semua gelanggang komutatif.</p>
<details><summary><h3>A. Idempoten ortogonal</h3></summary>
<p><strong>Catatan:</strong> Idempoten a dan komplemennya a′=1+a menghasilkan pasangan yang saling mengannihilasi. Perhitungan ini berlaku karena gelanggang Boolean memiliki karakteristik 2 dan a²=a.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan aa′=0 dan a+a′=1, lalu menjelaskan mengapa aR dan a′R saling ortogonal.</p>
<h4>Poin bahasan</h4><p>Subbab ini membahas komplemen idempoten, hasil kali nol, jumlah yang menghasilkan unit, serta hubungan kedua ideal utama yang bersesuaian.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan R gelanggang Boolean unital (misalnya 𝔽₂×𝔽₂ dengan 𝔽₂={0,1} berpenjumlahan dan perkalian modulo 2) dan a∈R; definisikan a′=1+a. Idempoten berarti a²=a, sedangkan dua ideal ortogonal bila hasil kali setiap unsur dari ideal pertama dengan unsur dari ideal kedua bernilai nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan aa′=a(1+a)=a+a²=0 dan a+a′=a+(1+a)=1. Langkah 1: tetapkan a²=a; Langkah 2: kembangkan aa′ dan gunakan karakteristik 2; Langkah 3: simpulkan aR·a′R=0 serta periksa jumlah kedua idempoten.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam R=𝔽₂×𝔽₂, ambil a=(1,0), sehingga a′=(0,1), aa′=(0,0), dan a+a′=(1,1). Latihan: hitung hasil kali dan jumlah untuk a=(0,1) (Kunci: a′=(1,0), aa′=(0,0), dan a+a′=(1,1)).</p>
<h4>Batas Cakupan</h4><p>Argumen mengandaikan gelanggang Boolean unital, perkalian asosiatif, dan setiap unsur idempoten. Gelanggang nol hanya dibahas sebagai kasus degenerat, bukan sebagai contoh utama pemecahan.</p>
<h4>Keterkaitan</h4><p>Bekal ini digunakan pada subbab B untuk membangun pemetaan hasil kali r↦(ar,a′r). Fokusnya adalah identitas ortogonal; pembuktian bahwa pemetaan tersebut merupakan isomorfisme dilakukan pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 9; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>
<details><summary><h3>B. Pemetaan hasil kali gelanggang</h3></summary>
<p><strong>Catatan:</strong> Pemetaan yang dibangun dari dua idempoten ortogonal memisahkan setiap unsur gelanggang menjadi dua komponen. Inversnya menjumlahkan komponen, dan kedua pemetaan mempertahankan operasi gelanggang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa F(r)=(ar,a′r) merupakan isomorfisme R ke hasil kali aR×a′R, dengan invers G(u,v)=u+v.</p>
<h4>Poin bahasan</h4><p>Bahasan mencakup kodomain pemetaan, pemeriksaan invers pada kedua arah, serta pelestarian penjumlahan dan perkalian dengan menggunakan aa′=0.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk idempoten a dan a′=1+a, tulis aR={ar:r∈R} dan a′R={a′r:r∈R}. Definisikan F:R→aR×a′R dengan F(r)=(ar,a′r) dan G(u,v)=u+v.</p>
<h4>Rumus &amp; prosedur</h4><p>GF(r)=ar+a′r=(a+a′)r=r, sedangkan FG(u,v)=F(u+v)=(a(u+v),a′(u+v))=(au+av,a′u+a′v)=(u,v), sebab untuk u∈aR dan v∈a′R berlaku au=u, a′u=0, a′v=v, dan av=0. Langkah 1: periksa F bernilai dalam kedua ideal; Langkah 2: gunakan aa′=0 untuk membuktikan F mempertahankan operasi; Langkah 3: verifikasi GF=id dan FG=id.</p>
<h4>Contoh &amp; latihan</h4><p>Pada R=𝔽₂×𝔽₂ dengan a=(1,0), F(1,1)=((1,0),(0,1)) dan G((1,0),(0,1))=(1,1). Latihan: hitung F(1,0) dan terapkan G (Kunci: F(1,0)=((1,0),(0,0)); G mengembalikan (1,0)).</p>
<h4>Batas Cakupan</h4><p>Isomorfisme berlaku bagi gelanggang Boolean unital dengan idempoten a dan komplemen a′. Pasangan pada hasil kali adalah unsur aR dan a′R, bukan pasangan sembarang dari R×R.</p>
<h4>Keterkaitan</h4><p>Subbab A menyediakan identitas aa′=0 dan a+a′=1 yang diperlukan untuk pemeriksaan pemetaan. Hasil subbab ini digunakan pada subbab C untuk mengenali ideal utama sebagai interval di bawah a.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 9; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>
<details><summary><h3>C. Identifikasi ideal utama</h3></summary>
<p><strong>Catatan:</strong> Dalam urutan Boolean, hasil kali berperan sebagai operasi temu, sehingga r≤a tepat ketika ar=r. Akibatnya, interval semua unsur di bawah a sama dengan ideal utama aR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan kriteria r≤a jika dan hanya jika ar=r, lalu memperoleh ↓a=aR.</p>
<h4>Poin bahasan</h4><p>Subbab ini menghubungkan urutan kisi dengan perkalian gelanggang, membuktikan kesamaan interval dan ideal utama, serta menafsirkan a sebagai unit relatif pada aR.</p>
<h4>Definisi &amp; notasi</h4><p>Urutan Boolean didefinisikan oleh r≤a jika dan hanya jika r∧a=r; dalam gelanggang Boolean, r∧a=ra. Notasi ↓a berarti {r∈R:r≤a}, sedangkan aR={at:t∈R}.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika r≤a, maka ra=r; sebaliknya, ra=r langsung memberi r≤a. Langkah 1: gunakan definisi urutan melalui temu; Langkah 2: untuk r=at, hitung ar=a²t=r; Langkah 3: jika r≤a, tulis r=ar sehingga r∈aR dan simpulkan ↓a=aR.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam F₂×F₂, ambil a=(1,0); unsur di bawah a adalah (0,0) dan (1,0), tepat sama dengan aR. Latihan: tentukan ↓a untuk a=(0,1) (Kunci: {(0,0),(0,1)}=aR).</p>
<h4>Batas Cakupan</h4><p>Kesamaan ini menyangkut ideal utama yang dibangkitkan oleh satu idempoten dalam gelanggang Boolean. Kesimpulan tersebut tidak menyatakan bahwa setiap ideal, terutama ideal tak terhingga, merupakan ideal utama.</p>
<h4>Keterkaitan</h4><p>Subbab B memberi pemecahan menjadi dua ideal utama, sedangkan kriteria urutan di sini menjelaskan unsur-unsur tiap bagian. Subbab E menggunakan kriteria tersebut untuk membaca komponen dalam contoh dua koordinat.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 9; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>
<details><summary><h3>D. Kuosien gelanggang Boolean</h3></summary>
<p><strong>Catatan:</strong> Setiap kuosien gelanggang Boolean oleh suatu ideal tetap merupakan gelanggang Boolean. Kelas-kelasnya dapat dikenali melalui relasi keanggotaan selisih simetris dalam ideal tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan sifat Boolean pada R/I dan menghubungkan kesamaan kelas kuosien dengan keanggotaan selisih simetris dalam I.</p>
<h4>Poin bahasan</h4><p>Bahasan meliputi operasi kelas, idempoten pada kuosien, relasi kesetaraan kelas, dan batas simpulan untuk kuosien oleh ideal maksimal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk ideal I⊆R, tulis [r]=r+I dan R/I untuk gelanggang kuosien. Dalam gelanggang Boolean, penjumlahan sama dengan selisih simetris, yang ditulis r△s.</p>
<h4>Rumus &amp; prosedur</h4><p>[r]²=[r²]=[r], sehingga setiap kelas idempoten; selain itu, [r]=[s] tepat ketika r+s∈I, atau setara dengan r△s∈I. Langkah 1: hitung kuadrat kelas menggunakan a²=a; Langkah 2: gunakan kriteria kesamaan kelas; Langkah 3: ganti r+s dengan r△s karena karakteristiknya 2.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil R=F₂×F₂ dan I=F₂×{0}; kuosiennya memiliki dua kelas, [(0,0)]=[(1,0)] dan [(0,1)]=[(1,1)]. Latihan: tentukan apakah (0,1) dan (1,1) mewakili kelas sama (Kunci: ya, selisih simetrisnya (1,0)∈I).</p>
<h4>Batas Cakupan</h4><p>Sifat Boolean pada kuosien berlaku untuk setiap ideal I. Kuosien oleh ideal maksimal menjadi F₂ bila kuosien tersebut tak nol; tidak setiap kuosien oleh ideal sembarang harus memiliki dua unsur.</p>
<h4>Keterkaitan</h4><p>Subbab A memberi identitas idempoten yang mendasari sifat Boolean, sementara subbab ini memperluasnya pada kelas kuosien. Bersama subbab E, contoh dua koordinat memperlihatkan pemecahan dan pengambilan kuosien secara konkret.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 9; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>
<details><summary><h3>E. Contoh dua koordinat</h3></summary>
<p><strong>Catatan:</strong> Gelanggang F₂×F₂ memperlihatkan pemecahan melalui idempoten koordinat. Contoh ini menguji secara langsung komplemen, ideal utama, dan pemetaan hasil kali yang dibuktikan pada subbab sebelumnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung kedua ideal utama dan memeriksa pemetaan pemecah gelanggang untuk idempoten a=(1,0).</p>
<h4>Poin bahasan</h4><p>Contoh ini membahas operasi koordinat modulo 2, komplemen idempoten, dua ideal utama, dan pemetaan yang mempunyai invers berupa penjumlahan.</p>
<h4>Definisi &amp; notasi</h4><p>Ambil R=F₂×F₂ dengan operasi per koordinat, unit 1=(1,1), dan a=(1,0). Komplemennya a′=1+a=(0,1); hasil kali serta jumlah pasangan dihitung modulo 2 pada masing-masing koordinat.</p>
<h4>Rumus &amp; prosedur</h4><p>Diperoleh aR=F₂×{0}, a′R={0}×F₂, aa′=(0,0), dan a+a′=(1,1). Langkah 1: hitung a′=1+a; Langkah 2: kalikan a dan a′ dengan keempat unsur R untuk menentukan ideal; Langkah 3: petakan (r₁,r₂) ke ((r₁,0),(0,r₂)) dan jumlahkan kembali untuk memperoleh invers.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk r=(1,1), pemetaan memberi ((1,0),(0,1)), lalu invers menghasilkan (1,0)+(0,1)=(1,1). Latihan: hitung citra r=(0,1) dan gunakan invers (Kunci: citranya ((0,0),(0,1)); inversnya (0,1)).</p>
<h4>Batas Cakupan</h4><p>Contoh terbatas pada hasil kali dua salinan F₂, dengan penjumlahan dan perkalian koordinat modulo 2. Perhitungan ini menggambarkan teorema umum, tetapi tidak menggantikan pembuktian untuk gelanggang Boolean lain.</p>
<h4>Keterkaitan</h4><p>Subbab A–D menyediakan identitas ortogonal, pemetaan hasil kali, kriteria ideal utama, dan sifat kuosien yang diuji di sini. Bab berikutnya beralih ke penelusuran jalur pada rangkaian seri-paralel; contoh ini bukan prasyarat untuk hasil rangkaian tersebut.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 6, Bab 9; Davey &amp; Priestley (2002) Bab 4–5.</p>
</details>
</details>
<details><summary><h2>Bab 18: Model rangkaian seri-paralel</h2></summary>
<p><strong>Catatan:</strong> Rangkaian dimodelkan berdasarkan perilaku pensaklaran ideal, bukan bentuk diagramnya. Masukan bernilai 0 atau 1; hubungan seri memakai ∧, hubungan paralel memakai ∨, dan kontak berkomplemen ditulis a′; dua rangkaian setara jika keluarannya sama untuk setiap masukan. Bab ini tidak membahas waktu tunda, bahaya logika, tegangan, atau kebenaran fisik.</p>
<details><summary><h3>A. Makna rangkaian seri</h3></summary>
<p><strong>Catatan:</strong> Dua kontak seri menghantarkan arus hanya jika keduanya tertutup. Contoh ini mengenalkan hubungan seri dalam model ideal, bukan bukti bahwa semua rangkaian fisik berperilaku tanpa gangguan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan keluaran hubungan seri dari dua masukan dan memeriksanya melalui seluruh pasangan nilai.</p>
<h4>Poin bahasan</h4>
<p>Telusuri jalur tertutup, hubungkan seri dengan konjungsi, dan periksa empat pasangan masukan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Masukan a dan b berada dalam {0, 1}; hubungan seri dinyatakan a ∧ b dan bernilai 1 tepat ketika a = 1 serta b = 1. Jalur tertutup berarti keluaran bernilai 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Daftarkan pasangan (0, 0), (0, 1), (1, 0), dan (1, 1). Langkah 2: Tentukan apakah kedua kontak tertutup pada setiap pasangan. Langkah 3: Catat keluarannya sebagai 0, 0, 0, 1, sesuai a ∧ b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = 1 dan b = 0, hubungan seri memberi 1 ∧ 0 = 0; tabel lengkap menghasilkan 0, 0, 0, 1 pada urutan pasangan di atas. Latihan: Hitung keluaran seri untuk a = 0 dan b = 1. (Kunci: 0.)</p>
<h4>Batas Cakupan</h4>
<p>Model hanya menggunakan masukan dua nilai dan rangkaian kombinasi ideal. Hasilnya tidak menyatakan apa pun tentang waktu tunda, bahaya logika, atau biaya fisik.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini dipakai pada hubungan paralel untuk menentukan keluaran ketika setidaknya satu jalur tertutup, lalu pada evaluasi dan penyederhanaan rangkaian. Penalaran berlaku bagi fungsi ideal, bukan sebagai asumsi tentang kinerja perangkat nyata.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2; Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details><summary><h3>B. Makna rangkaian paralel</h3></summary>
<p><strong>Catatan:</strong> Hubungan paralel menghantarkan arus jika setidaknya satu kontak tertutup. Penggandaan kontak yang sama memperlihatkan idempoten a ∨ a = a, tetapi contoh tersebut tidak menggantikan pemeriksaan identitas lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan keluaran hubungan paralel dan mengaitkannya dengan operasi disjungsi.</p>
<h4>Poin bahasan</h4>
<p>Periksa empat pasangan masukan, kenali kondisi adanya jalur tertutup, dan gunakan hukum idempoten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk masukan a, b ∈ {0, 1}, hubungan paralel dinyatakan a ∨ b. Keluarannya 1 jika a = 1 atau b = 1, termasuk ketika keduanya bernilai 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Susun pasangan (0, 0), (0, 1), (1, 0), dan (1, 1). Langkah 2: Beri keluaran 1 jika setidaknya satu kontak tertutup. Langkah 3: Peroleh tabel 0, 1, 1, 1 dan pastikan a ∨ a = a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = 0 dan b = 1, hubungan paralel menghasilkan 0 ∨ 1 = 1; untuk a = b = 1, hasilnya tetap 1. Latihan: Tentukan hasil 1 ∨ 0 dan sederhanakan a ∨ a. (Kunci: 1 dan a.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku pada model kombinasi ideal dengan nilai masukan 0 dan 1. Tidak ada klaim tentang waktu tunda, bahaya logika, atau kinerja fisik.</p>
<h4>Keterkaitan</h4>
<p>Makna hubungan paralel melengkapi hubungan seri dan menyediakan cara membaca operasi ∨ pada diagram. Keduanya menjadi dasar untuk mendefinisikan fungsi keluaran dan membandingkan rangkaian.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2; Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details><summary><h3>C. Kesetaraan diagram dan fungsi</h3></summary>
<p><strong>Catatan:</strong> Diagram berbeda dapat mewakili fungsi Boolean yang sama. Kesetaraan ditetapkan dengan membandingkan keluaran untuk setiap penetapan masukan, bukan dengan membandingkan rupa diagram.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mendefinisikan fungsi keluaran diagram dan membuktikan kesetaraan dua diagram melalui evaluasi masukan.</p>
<h4>Poin bahasan</h4>
<p>Evaluasi setiap diagram, kesetaraan fungsi, dan penggantian bagian rangkaian yang setara.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis E(D) untuk fungsi keluaran diagram D yang memetakan penetapan masukan ke {0, 1}. Diagram D₁ dan D₂ setara jika E(D₁) = E(D₂) pada semua penetapan masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tentukan semua penetapan masukan yang relevan. Langkah 2: Hitung keluaran setiap diagram pada tiap penetapan. Langkah 3: Nyatakan setara jika seluruh keluaran cocok; penggantian subfungsi setara mempertahankan fungsi keseluruhan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Fungsi a ∨ (a ∧ b) dan a bernilai 0 saat a = 0, serta bernilai 1 saat a = 1, baik untuk b = 0 maupun b = 1; keduanya setara. Latihan: Apakah a ∧ b setara dengan b ∧ a? (Kunci: Ya, keluaran keduanya sama pada keempat pasangan masukan.)</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan yang dibahas adalah kesamaan fungsi keluaran dalam model ideal. Kesamaan fungsi tidak dengan sendirinya membuktikan kesamaan bentuk, biaya, waktu tunda, atau kinerja rangkaian fisik.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi fungsi menyediakan dasar untuk membuktikan penyederhanaan tanpa bergantung pada bentuk diagram. Pada subbab berikutnya, identitas penyerapan digunakan untuk menghapus cabang yang tidak mengubah fungsi.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2; Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details><summary><h3>D. Penghapusan cabang berlebih</h3></summary>
<p><strong>Catatan:</strong> Hukum penyerapan menunjukkan bahwa a ∨ (a ∧ b) = a. Identitas ini membuktikan bahwa satu cabang tidak mengubah fungsi ideal, bukan bahwa rangkaian hasil penyederhanaan selalu lebih murah atau lebih baik secara fisik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menerapkan hukum penyerapan dan membuktikan bahwa cabang tertentu tidak memengaruhi keluaran.</p>
<h4>Poin bahasan</h4>
<p>Gunakan identitas penyerapan, periksa kedua nilai a, dan bedakan kesetaraan logis dari penghematan fisik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ekspresi yang diperiksa adalah D = a ∨ (a ∧ b), dengan a dan b bernilai 0 atau 1. Cabang disebut berlebih dalam model ini jika penghapusannya mempertahankan keluaran untuk semua masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Jika a = 0, maka a ∧ b = 0 dan D = 0. Langkah 2: Jika a = 1, suku pertama membuat D = 1 untuk kedua nilai b. Langkah 3: Simpulkan D = a dan catat bahwa bukti ini menyangkut fungsi, bukan biaya perangkat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = 1 dan b = 0, D = 1 ∨ (1 ∧ 0) = 1; untuk a = 0 dan b = 1, D = 0 ∨ (0 ∧ 1) = 0. Latihan: Hitung D saat a = 1 dan b = 1. (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Hukum penyerapan membuktikan kesetaraan fungsi dalam aljabar Boolean. Hukum ini tidak menyatakan bahwa penghapusan cabang mengurangi biaya atau memperbaiki perilaku perangkat nyata.</p>
<h4>Keterkaitan</h4>
<p>Penyerapan dapat dipakai bersama hukum distributif untuk menyederhanakan fungsi yang memuat beberapa cabang. Langkah berikutnya menggabungkan identitas aljabar dengan tabel masukan sebagai sertifikat kesetaraan.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2; Davey &amp; Priestley (2002) Bab 4.</p>
</details>
<details><summary><h3>E. Sertifikat kesetaraan pensaklaran</h3></summary>
<p><strong>Catatan:</strong> Sertifikat kesetaraan dapat memadukan manipulasi identitas dan pemeriksaan seluruh masukan. Bukti fungsi ideal tidak membuktikan bahwa rancangan memiliki biaya minimum atau kinerja fisik tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyederhanakan ekspresi dan mendukung hasilnya dengan pemeriksaan tabel masukan lengkap.</p>
<h4>Poin bahasan</h4>
<p>Gunakan hukum distributif dan komplemen, verifikasi empat pasangan masukan, serta pisahkan bukti aljabar dari klaim rekayasa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk a, b ∈ {0, 1}, komplemen b ditulis b′ dan memenuhi b ∧ b′ = 0. Ekspresi yang dikaji ialah D = (a ∨ b) ∧ (a ∨ b′) ∧ (a ∨ b).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Gunakan hukum distributif untuk memperoleh (a ∨ b) ∧ (a ∨ b′) = a ∨ (b ∧ b′) = a. Langkah 2: Maka D = a ∧ (a ∨ b) = a, berdasarkan penyerapan. Langkah 3: Periksa tabel lengkap dan pastikan keluarannya mengikuti nilai a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk (a, b) = (0, 1), D = (0 ∨ 1) ∧ (0 ∨ 0) ∧ (0 ∨ 1) = 0; pada keempat pasangan, keluarannya 0, 0, 1, 1. Latihan: Tentukan keluaran D saat (a, b) = (1, 0). (Kunci: 1.)</p>
<h4>Batas Cakupan</h4>
<p>Identitas dan tabel membuktikan kesetaraan pada rangkaian kombinasi ideal dua nilai. Keduanya tidak membuktikan ketiadaan bahaya logika, biaya minimum, waktu tunda, atau kebenaran fisik.</p>
<h4>Keterkaitan</h4>
<p>Sertifikat ini merangkum cara membaca seri dan paralel, mengevaluasi diagram, serta menggunakan penyerapan. Prinsipnya dapat mendukung perbandingan fungsi dalam pembahasan gerbang, tetapi klaim kinerja harus dibuktikan secara terpisah.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2; Davey &amp; Priestley (2002) Bab 4.</p>
</details></details>
<details><summary><h2>Bab 19: Gerbang NAND dan penerapan identitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai gerbang NAND untuk membangun fungsi dasar dalam rangkaian kombinasi ideal dua nilai. NAND(a, b) = (a ∧ b)′; pembahasan berfokus pada konstruksi, penghitungan gerbang dengan asumsi pembagian keluaran yang dinyatakan, dan pemeriksaan kesetaraan fungsi, bukan kelengkapan logis atau perilaku perangkat fisik.</p>
<details><summary><h3>A. Negasi dari NAND</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan kedua masukan NAND ke a menghasilkan komplemen a. Ini merupakan penerapan langsung hukum idempoten, bukan klaim tentang semua rangkaian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghubungkan kedua masukan ke a dan membuktikan bahwa keluaran gerbang adalah a′.</p>
<h4>Poin bahasan</h4>
<p>Hubungkan kedua masukan; gunakan a ∧ a = a; nyatakan keluaran sebagai komplemen a.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gunakan N(a, b) = (a ∧ b)′ untuk gerbang NAND. Rangkaian ideal memakai nilai 0 dan 1, serta mengabaikan waktu tunda dan gangguan sinyal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hubungkan kedua masukan gerbang ke a. Langkah 2: Tulis keluarannya sebagai N(a, a) = (a ∧ a)′. Langkah 3: Terapkan hukum idempoten sehingga N(a, a) = a′.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika a = 1, maka N(1, 1) = (1 ∧ 1)′ = 0 = a′. Latihan: Hitung N(0, 0) dan jelaskan hukumnya. (Kunci: 1 = 0′, berdasarkan 0 ∧ 0 = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil berlaku untuk gerbang NAND ideal dua nilai. Bab ini tidak membahas waktu tunda, gangguan, kebutuhan arus, atau keoptimalan rancangan fisik.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini digunakan untuk membangun hasil kali dua masukan dan untuk memperoleh komplemen masukan saat membangun gabungan. Penghitungan rangkaian berikutnya memakai asumsi pembagian keluaran yang dinyatakan secara eksplisit.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2–3; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>B. Hasil kali dua tahap</h3></summary>
<p><strong>Catatan:</strong> Dua gerbang NAND cukup untuk membangun a ∧ b dalam model rangkaian ideal. Jumlah ini menjelaskan konstruksi yang diberikan, bukan teorema keoptimalan umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menggunakan keluaran NAND pertama sebagai masukan terikat pada NAND kedua untuk memperoleh hasil kali a dan b.</p>
<h4>Poin bahasan</h4>
<p>Gerbang pertama menghasilkan komplemen hasil kali; gerbang kedua mengomplemenkannya kembali; satu keluaran dapat dibagi sesuai asumsi model.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tetapkan z = N(a, b) = (a ∧ b)′. Mengikat kedua masukan gerbang kedua ke z memberikan N(z, z).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Masukkan a dan b ke gerbang pertama sehingga z = (a ∧ b)′. Langkah 2: Hubungkan z ke kedua masukan gerbang kedua. Langkah 3: Hitung N(z, z) = z′ = a ∧ b menggunakan hukum komplemen ganda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = 1 dan b = 0, gerbang pertama menghasilkan z = (1 ∧ 0)′ = 1, lalu N(1, 1) = 0 = a ∧ b. Latihan: Jika a = b = 1, tentukan z dan keluaran kedua. (Kunci: z = 0 dan N(0, 0) = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Konstruksi memakai dua gerbang dan menganggap keluaran z dapat dihubungkan ke dua masukan. Tidak ada klaim bahwa dua gerbang selalu merupakan rancangan paling hemat dalam semua model.</p>
<h4>Keterkaitan</h4>
<p>Konstruksi ini memakai negasi dari subbab A dan menjadi dasar untuk membedakan fungsi rangkaian yang setara dari rangkaian yang salah pengawatan. Jumlah gerbang bergantung pada aturan pembagian keluaran yang digunakan.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2–3; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>C. Gabungan melalui hukum De Morgan</h3></summary>
<p><strong>Catatan:</strong> Tiga gerbang NAND membangun a ∨ b apabila komplemen masukan belum tersedia. Dua gerbang pertama menghasilkan komplemen masing-masing masukan, lalu gerbang ketiga menerapkan hukum De Morgan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membangun a ∨ b dari dua masukan biasa menggunakan komplemen dan satu gerbang NAND tambahan.</p>
<h4>Poin bahasan</h4>
<p>Hasilkan a′ dan b′ dengan masukan NAND terikat; masukkan keduanya ke gerbang ketiga; sederhanakan dengan hukum De Morgan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan N(a, b) = (a ∧ b)′, tulis keluaran rangkaian sebagai z = N(N(a, a), N(b, b)). Setiap gerbang di dalam kurung menghasilkan komplemen satu masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung N(a, a) = a′ dan N(b, b) = b′. Langkah 2: Hubungkan kedua keluaran itu ke gerbang NAND ketiga. Langkah 3: Sederhanakan z = (a′ ∧ b′)′ = a ∨ b.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = 0 dan b = 1, keluaran gerbang pertama dan kedua adalah 1 dan 0; gerbang ketiga memberi N(1, 0) = 1 = a ∨ b. Latihan: Hitung keluaran saat a = b = 0. (Kunci: kedua komplemen bernilai 1, sehingga N(1, 1) = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Penghitungan tiga gerbang mengandaikan komplemen a dan b belum tersedia. Jika komplemen telah disediakan, jumlah gerbang tambahan dapat berbeda.</p>
<h4>Keterkaitan</h4>
<p>Konstruksi memakai negasi dari subbab A dan hukum De Morgan. Pada subbab D, pembagian satu keluaran ke beberapa masukan dibedakan dari pembuatan gerbang tambahan.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2–3; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>D. Menilai pembagian keluaran</h3></summary>
<p><strong>Catatan:</strong> Dalam model penghitungan gerbang ideal, satu keluaran dapat dipakai pada dua masukan tanpa menghitung ulang gerbang penghasilnya. Asumsi ini tidak menjamin kemampuan perangkat fisik menggerakkan beberapa masukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung gerbang yang benar dengan membedakan satu keluaran bersama dari dua gerbang penghasil keluaran yang sama.</p>
<h4>Poin bahasan</h4>
<p>Kenali simpul keluaran yang dipakai bersama; hitung gerbang penghasilnya sekali; nyatakan asumsi pembagian keluaran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pembagian keluaran berarti satu simpul z dihubungkan ke lebih dari satu masukan. Masukan terikat N(z, z) tetap memakai satu gerbang NAND, bukan dua gerbang penghasil z.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tandai setiap gerbang yang menghasilkan simpul keluaran. Langkah 2: Catat semua masukan yang memakai simpul tersebut. Langkah 3: Hitung setiap gerbang penghasil satu kali, dengan menyebutkan asumsi pembagian keluaran.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk z = N(1, 0) = 1, gerbang N(z, z) memakai simpul z dua kali; jumlahnya dua gerbang, bukan tiga. Latihan: Pada z = N(0, 0), lalu w = N(z, z), berapa gerbang yang dipakai? (Kunci: Dua gerbang, satu untuk z dan satu untuk w.)</p>
<h4>Batas Cakupan</h4>
<p>Penghitungan ini berlaku dalam model rangkaian ideal dengan pembagian keluaran yang diizinkan. Kemampuan arus, batas beban, dan kebutuhan penguat tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Asumsi pembagian keluaran diperlukan untuk menafsirkan jumlah gerbang pada konstruksi NAND. Saat membandingkan rangkaian, sebutkan apakah keluaran yang sama boleh dipakai bersama.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2–3; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
<details><summary><h3>E. Kesalahan pengawatan tertukar</h3></summary>
<p><strong>Catatan:</strong> Menukar pengawatan konstruksi gerbang NAND untuk AND dan OR menghasilkan fungsi keluaran yang berbeda meskipun memakai masukan yang sama. Masukan (1, 0) menjadi saksi sederhana untuk membedakan rangkaian N(N(a, b), N(a, b)) dan N(N(a, a), N(b, b)).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menunjukkan dengan satu masukan bahwa pengawatan gerbang NAND untuk AND dan OR yang tertukar tidak menghasilkan fungsi yang sama.</p>
<h4>Poin bahasan</h4>
<p>Evaluasi N(N(a, b), N(a, b)) dan N(N(a, a), N(b, b)) pada masukan yang sama; bandingkan keluaran; gunakan perbedaan itu untuk menguji kesetaraan fungsi NAND.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gerbang NAND ditulis N(x, y) = (x ∧ y)′. Susunan N(N(a, b), N(a, b)) mewujudkan a ∧ b, sedangkan susunan N(N(a, a), N(b, b)) mewujudkan a ∨ b; keluaran berbeda pada satu pasangan masukan cukup membuktikan keduanya tidak setara.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pilih masukan a = 1 dan b = 0. Langkah 2: Hitung keluaran AND-NAND, yaitu N(N(1, 0), N(1, 0)) = N(1, 1) = 0. Langkah 3: Hitung keluaran OR-NAND, yaitu N(N(1, 1), N(0, 0)) = N(0, 1) = 1, lalu nyatakan bahwa kedua pengawatan tidak setara.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada masukan (1, 0), pengawatan N(N(1, 0), N(1, 0)) menghasilkan 0, sedangkan pengawatan N(N(1, 1), N(0, 0)) menghasilkan 1; karena 0 ≠ 1, pengawatan NAND yang tertukar mengubah fungsi. Latihan: Bandingkan kedua pengawatan NAND tersebut pada masukan (0, 1). (Kunci: N(N(0, 1), N(0, 1)) = 0 dan N(N(0, 0), N(1, 1)) = 1, sehingga keduanya tidak setara.)</p>
<h4>Batas Cakupan</h4>
<p>Satu masukan pembeda cukup untuk menyangkal kesetaraan dua rangkaian NAND, tetapi tidak cukup untuk membuktikan kesetaraan pada seluruh kombinasi masukan. Pembahasan ini tidak mencakup tata letak fisik rangkaian.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini menegaskan bahwa penggantian suatu blok gerbang NAND harus mempertahankan fungsi keluarannya. Konstruksi NAND pada subbab sebelumnya dinilai berdasarkan kesetaraan fungsi, bukan sekadar kemiripan bentuk atau jumlah gerbang.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2–3; Givant &amp; Halmos (2009) Bab 1–2.</p>
</details>
</details>
<details><summary><h2>Bab 20: Multiplekser dan isolasi blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji cara multiplekser memilih salah satu masukan data melalui nilai selektor, serta alasan kesetaraan fungsi memungkinkan penggantian blok dalam rangkaian. Untuk masukan bernilai Boolean, M(s, a, b) = (s ∧ a) ∨ (s′ ∧ b); pembahasan terbatas pada rangkaian kombinatorial ideal, tanpa analisis waktu, bahaya pensaklaran, atau rangkaian berurutan.</p>
<details><summary><h3>A. Dua keadaan selektor</h3></summary>
<p><strong>Catatan:</strong> Multiplekser dua masukan menggunakan s sebagai selektor: ketika s = 1, masukan a diteruskan, sedangkan ketika s = 0, masukan b diteruskan. Evaluasi ini berlaku pada aljabar Boolean dengan nilai 0 dan 1, bukan pada selektor kontinu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi M(s, a, b) untuk kedua nilai s dan menjelaskan mengapa keluaran sama dengan salah satu masukan data. Pembaca juga dapat membedakan peran selektor dari peran masukan data.</p>
<h4>Poin bahasan</h4>
<p>• Substitusi s = 1 dan s = 0. • Penerapan komplemen dan unsur netral. • Penafsiran keluaran dalam domain Boolean.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ditulis M(s, a, b) = (s ∧ a) ∨ (s′ ∧ b), dengan s′ sebagai komplemen s. Operasi ∧ berarti konjungsi dan ∨ berarti disjungsi; setiap variabel bernilai 0 atau 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tetapkan nilai selektor s tanpa mengubah a dan b. Langkah 2: Jika s = 1, gunakan s′ = 0 sehingga M = a ∨ 0 = a; jika s = 0, gunakan s′ = 1 sehingga M = 0 ∨ b = b. Langkah 3: Periksa bahwa keluaran sama dengan masukan yang dipilih.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk a = 1 dan b = 0, nilai M(1, 1, 0) = 1 dan M(0, 1, 0) = 0. Latihan: Hitung M(0, 0, 1). (Kunci: 1, sebab s = 0 memilih b.)</p>
<h4>Batas Cakupan</h4>
<p>Hasil hanya menyatakan perilaku logis multiplekser ideal untuk nilai Boolean. Tidak dibahas waktu tunda, perubahan masukan, atau kemungkinan bahaya pada perangkat fisik.</p>
<h4>Keterkaitan</h4>
<p>Bekal ini digunakan pada subbab B untuk membuktikan bahwa kedua cabang tidak aktif bersamaan, dan pada subbab berikutnya untuk menguji masukan data yang sama atau saling berkomplemen. Fokusnya adalah evaluasi fungsi, bukan rancangan rangkaian tertentu.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 4; Givant &amp; Halmos (2009) Bab 1–2 (hukum distributif dan komplemen).</p></details>
<details><summary><h3>B. Cabang saling lepas</h3></summary>
<p><strong>Catatan:</strong> Dua suku pada rumus multiplekser mewakili cabang yang dikendalikan oleh s dan s′. Karena suatu nilai Boolean tidak dapat sekaligus bernilai 1 bersama komplemennya, kedua cabang tidak mungkin aktif serentak dalam model aljabar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan bahwa hasil kali kedua cabang bernilai 0. Pembaca juga dapat membedakan kesalinglepasan aljabar dari jaminan perilaku waktu pada rangkaian nyata.</p>
<h4>Poin bahasan</h4>
<p>• Penetapan u = s ∧ a dan v = s′ ∧ b. • Penggunaan hukum komplemen s ∧ s′ = 0. • Batas kesimpulan terhadap bahaya pensaklaran.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan u = s ∧ a dan v = s′ ∧ b adalah cabang pertama dan kedua. Cabang disebut saling lepas secara aljabar apabila u ∧ v = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Tulis u ∧ v = (s ∧ a) ∧ (s′ ∧ b). Langkah 2: Gunakan komutativitas dan pengelompokan untuk memperoleh (s ∧ s′) ∧ a ∧ b = 0 ∧ a ∧ b = 0. Langkah 3: Simpulkan bahwa kedua cabang tidak aktif serentak secara logis, tanpa menyimpulkan bahwa rangkaian fisik bebas bahaya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika s = 1, a = 1, dan b = 1, maka u = 1 dan v = 0 sehingga u ∧ v = 0; jika s = 0, maka u = 0 dan v = 1. Latihan: Untuk s = 1, a = 0, dan b = 1, tentukan u ∧ v. (Kunci: 0, karena u = 0 dan v = 0.)</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian menggunakan hukum komplemen dalam aljabar Boolean dan tidak memodelkan perubahan nilai selama perpindahan selektor. Bahaya pensaklaran memerlukan analisis rangkaian dan waktu yang berbeda.</p>
<h4>Keterkaitan</h4>
<p>Identitas ini memperjelas cara kerja dua cabang yang diperkenalkan pada subbab A. Pada subbab C, pembaca menggunakan hukum Boolean yang sama untuk menyederhanakan multiplekser ketika kedua masukan datanya sama.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 4; Givant &amp; Halmos (2009) Bab 1–2 (hukum distributif dan komplemen).</p></details>
<details><summary><h3>C. Multiplekser dengan data sama</h3></summary>
<p><strong>Catatan:</strong> Jika kedua masukan data sama, nilai selektor tidak memengaruhi keluaran. Secara aljabar, identitas ini diperoleh dengan memfaktorkan data dan menggunakan hukum s ∨ s′ = 1.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyederhanakan M(s, a, a) menjadi a dan menunjukkan setiap tahap identitasnya. Pembaca memahami bahwa penggantian rangkaian dengan kawat berlaku untuk perilaku masukan-keluaran ideal yang setara.</p>
<h4>Poin bahasan</h4>
<p>• Substitusi b = a. • Pemfaktoran a dan penerapan hukum komplemen. • Penafsiran penyederhanaan sebagai kesetaraan fungsi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multiplekser dengan data sama ditulis M(s, a, a) = (s ∧ a) ∨ (s′ ∧ a). Notasi ini mempertahankan selektor, tetapi memberikan nilai a yang sama pada kedua masukan data.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan b = a ke rumus multiplekser. Langkah 2: Faktorkan a sehingga diperoleh a ∧ (s ∨ s′). Langkah 3: Gunakan s ∨ s′ = 1 dan a ∧ 1 = a, jadi M(s, a, a) = a.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk s = 0 dan a = 1, M(0, 1, 1) = (0 ∧ 1) ∨ (1 ∧ 1) = 1, sama dengan a. Latihan: Hitung M(1, 0, 0) dan bandingkan dengan a. (Kunci: 0, sama dengan a.)</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan berlaku ketika kedua masukan data benar-benar sama dan rangkaian dipandang sebagai fungsi ideal. Kesetaraan fungsi tidak mengharuskan susunan gerbang atau sambungan internal rangkaian sama.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menjelaskan pemilihan data untuk setiap nilai selektor, sedangkan subbab B menunjukkan kedua cabang saling lepas. Identitas ini menggunakan hukum komplemen untuk menyederhanakan keseluruhan keluaran dan menjadi contoh penggantian blok setara pada subbab E.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 4; Givant &amp; Halmos (2009) Bab 1–2 (hukum distributif dan komplemen).</p></details>
<details><summary><h3>D. Multiplekser dengan data saling berkomplemen</h3></summary>
<p><strong>Catatan:</strong> Jika masukan kedua merupakan komplemen masukan pertama, keluaran ditentukan oleh gabungan nilai selektor dan data pertama. Hubungan khusus ini merupakan penyederhanaan fungsi, bukan pembahasan lengkap semua fungsi Boolean.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengganti b dengan a′, menentukan keluaran untuk nilai selektor tertentu, dan memeriksa pasangan nilai yang menghasilkan 1. Pembaca juga mengenali bahwa setelah substitusi, b tidak lagi bebas dipilih.</p>
<h4>Poin bahasan</h4>
<p>• Substitusi b = a′. • Evaluasi untuk s = 0 dan s = 1. • Pemeriksaan empat pasangan nilai s dan a.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multiplekser dengan data saling berkomplemen ditulis M(s, a, a′) = (s ∧ a) ∨ (s′ ∧ a′). Karena a′ ditentukan oleh a, hanya s dan a yang bebas dipilih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Substitusikan b = a′ ke dalam rumus M. Langkah 2: Untuk s = 1, keluaran a; untuk s = 0, keluaran a′. Langkah 3: Uji empat pasangan (s, a): keluaran 1 pada (1, 1) dan (0, 0), serta 0 pada dua pasangan lainnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika s = 0 dan a = 1, maka a′ = 0 dan M(0, 1, 0) = 0. Latihan: Tentukan M(1, 0, 1). (Kunci: 0, sebab s = 1 memilih a.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk hubungan khusus b = a′ dan masukan Boolean. Tidak dibahas klasifikasi lengkap fungsi Boolean atau realisasi rangkaian alternatif.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi selektor dari subbab A tetap menjadi dasar, sementara subbab B menjelaskan mengapa hanya satu cabang berkontribusi pada setiap evaluasi. Contoh ini juga menunjukkan bahwa perubahan hubungan antarmasukan data mengubah fungsi yang dihasilkan.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 4; Givant &amp; Halmos (2009) Bab 1–2 (hukum distributif dan komplemen).</p></details>
<details><summary><h3>E. Komposisi blok rangkaian</h3></summary>
<p><strong>Catatan:</strong> Blok rangkaian dapat diganti dengan blok lain yang menghasilkan keluaran antarmuka sama untuk setiap masukan. Kesetaraan fungsi ini menjaga keluaran rangkaian yang lebih besar, meskipun susunan internal kedua blok berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menjelaskan syarat penggantian subrangkaian dan alasan kesetaraan keluaran tetap berlaku setelah komposisi. Pembaca juga dapat menyebutkan pentingnya masukan dan keluaran antarmuka yang sama.</p>
<h4>Poin bahasan</h4>
<p>• Kesetaraan keluaran antarmuka untuk setiap penetapan masukan. • Penggantian subrangkaian dalam konteks rangkaian. • Perbedaan kesetaraan fungsi dan kesamaan susunan internal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan D dan D′ adalah dua blok dengan masukan antarmuka sama, dan E(D) serta E(D′) menyatakan fungsi keluarannya. Jika E(D) = E(D′) pada setiap masukan, keduanya setara secara fungsional; C(D) menyatakan rangkaian konteks yang memuat D.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Pastikan D dan D′ mempunyai antarmuka masukan dan keluaran yang sesuai. Langkah 2: Buktikan E(D) = E(D′) untuk setiap penetapan masukan. Langkah 3: Ganti D dengan D′ di dalam C; gerbang berikutnya menerima nilai yang sama, sehingga keluaran keseluruhan tetap sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Blok D menghasilkan x ∧ 1 = x, sedangkan D′ hanya meneruskan x; keduanya memberi keluaran yang sama untuk x = 0 maupun x = 1. Latihan: Apakah blok yang menghasilkan x ∨ 0 setara dengan kawat yang meneruskan x? (Kunci: Ya, sebab x ∨ 0 = x untuk kedua nilai Boolean.)</p>
<h4>Batas Cakupan</h4>
<p>Argumen ini berlaku untuk rangkaian kombinatorial ideal dan penggantian yang mempertahankan fungsi antarmuka. Kesamaan fungsi tidak menyatakan kesamaan rancangan internal, biaya, waktu tunda, atau sifat fisik lainnya.</p>
<h4>Keterkaitan</h4>
<p>Identitas pada subbab C memberi contoh blok yang dapat disederhanakan, sedangkan subbab D menunjukkan evaluasi fungsi dengan data saling berkomplemen. Prinsip penggantian blok menjadi dasar untuk membandingkan realisasi rangkaian yang berbeda berdasarkan keluarannya.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 4; Givant &amp; Halmos (2009) Bab 1–2 (hukum distributif dan komplemen).</p></details>
</details>
<details><summary><h2>Bab 21: Struktur Boolean dan pensaklaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan klasifikasi aljabar Boolean terhingga, perilaku kuosien dan homomorfisme, serta model rangkaian dua nilai. Klasifikasi atom dibahas untuk aljabar Boolean terhingga tak trivial; rangkaian diperlakukan sebagai model ideal, tanpa optimasi fisik, bentuk normal, teori model, atau dualitas Stone untuk kasus tak terhingga. Daftar pustaka inti: B. A. Davey &amp; H. A. Priestley, <em>Introduction to Lattices and Order</em>, ed. ke-2 (Cambridge Univ. Press, 2002); S. Givant &amp; P. Halmos, <em>Introduction to Boolean Algebras</em> (Springer, 2009); M. M. Mano &amp; M. D. Ciletti, <em>Digital Design</em>, ed. ke-5 (Pearson, 2013).</p>

<details><summary><h3>A. Aljabar Boolean dengan tiga atom</h3></summary>
<p><strong>Catatan:</strong> Himpunan kuasa dari tiga unsur memberi contoh aljabar Boolean beranggota delapan. Contoh ini membantu memahami atom dan ideal utama, tetapi tidak menggantikan pembuktian klasifikasi umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membangun P({p, q, r}), mengenali atom, menghitung komplemen, dan menentukan ideal utama yang dibangkitkan oleh {p, q}.</p>
<h4>Poin bahasan</h4>
<p>Atomnya adalah {p}, {q}, dan {r}; setiap himpunan merupakan gabungan atom yang terkandung di dalamnya. Komplemen diambil terhadap semesta {p, q, r}, sedangkan ideal utama memuat semua bagian dari pembangkitnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis B = P({p, q, r}), dengan P menyatakan himpunan kuasa. Atom adalah unsur tak nol yang tidak memiliki unsur tak nol lebih kecil; ideal utama ↓x = {y ∈ B : y ⊆ x}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Daftarkan tiga atom berupa himpunan tunggal. Langkah 2: Petakan setiap A ∈ B ke atom-atom yang terkandung di dalam A. Langkah 3: Bentuk ↓{p, q} dari semua bagian {p, q}, lalu hitung komplemen terhadap semesta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: B memiliki 2³ = 8 unsur; ↓{p, q} = {∅, {p}, {q}, {p, q}}, sehingga kardinalitas ideal itu 4 dan {p, q}′ = {r}. Latihan: tentukan komplemen {p, r} dan banyak unsur ↓{p}. (Kunci: {q}; 2 unsur.)</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini berlaku pada contoh terhingga tersebut. Klasifikasi umum dengan atom memerlukan asumsi aljabar Boolean terhingga dan tak trivial; contoh tidak membuktikan hasil itu dengan sendirinya.</p>
<h4>Keterkaitan</h4>
<p>Bekal dari subbab ini digunakan untuk memahami kuosien pada subbab B. Notasi himpunan kuasa dan atom juga membantu membaca pemetaan pada subbab C.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 5; Givant &amp; Halmos (2009) Bab 14–15 (atom dan klasifikasi aljabar Boolean terhingga).</p>
</details>

<details><summary><h3>B. Kuosien yang menghapus dua atom</h3></summary>
<p><strong>Catatan:</strong> Kuosien P({w, x, y, z})/P({w, x}) mengidentifikasi himpunan yang berbeda hanya pada unsur w atau x. Contoh ini memperlihatkan kelas nol beranggota empat sedangkan kuosiennya memiliki empat kelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung kelas kuosien P({w, x, y, z})/P({w, x}) dan menjelaskan pengaruh ideal terhadap penghapusan dua atom sekaligus.</p>
<h4>Poin bahasan</h4>
<p>Ideal I = P({w, x}) memuat 4 anggota. Pemetaan ke P({y, z}) menghapus w dan x; setiap hasil memiliki 4 prapeta, sehingga terdapat 16/4 = 4 kelas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua unsur A dan C setara modulo I apabila selisih simetrisnya A △ C berada di I. Kuosien B/I terdiri atas kelas-kelas kesetaraan itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Ambil I = P({w, x}) ⊆ P({w, x, y, z}). Langkah 2: Petakan A ke A\{w, x}, yaitu bagian A yang berada di {y, z}. Langkah 3: Kelompokkan prapeta yang sama; kelas nol adalah P({w, x}) dan jumlah kelas adalah 2⁴ / 2² = 4.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Himpunan {y}, {w, y}, {x, y}, dan {w, x, y} semuanya dipetakan ke {y}, jadi berada dalam satu kelas; keempat kelas hasilnya bersesuaian dengan ∅, {y}, {z}, dan {y, z}. Latihan: tuliskan semua anggota kelas yang memuat {z}. (Kunci: {{z}, {w, z}, {x, z}, {w, x, z}}.)</p>
<h4>Batas Cakupan</h4>
<p>Penghapusan w dan x menjelaskan contoh kuosien beranggota 16 ini. Sifat umum kuosien oleh ideal tidak disimpulkan hanya dari satu perhitungan.</p>
<h4>Keterkaitan</h4>
<p>Subbab A menyediakan struktur himpunan kuasa; contoh ini memperluas kuosien Bab 9 ke himpunan 4 unsur tanpa mengulang kasus 3 unsur pada 9E.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 18–19; Davey &amp; Priestley (2002) Bab 6 (ideal dan aljabar kuosien).</p>
</details>

<details><summary><h3>C. Homomorfisme prapeta empat ke tiga</h3></summary>
<p><strong>Catatan:</strong> Prapeta mempertahankan operasi himpunan kuasa dan membalik arah pemetaan. Pemetaan surjektif dari himpunan 4 unsur ke 3 unsur menghasilkan homomorfisme injektif dengan citra beranggota 8 di dalam aljabar beranggota 16.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membentuk homomorfisme prapeta dari fungsi 4-ke-3 unsur dan menguji sifat injektif dan surjektifnya.</p>
<h4>Poin bahasan</h4>
<p>Gunakan u:{s, t, u₀, v}→{1, 2, 3} dengan u(s)=u(t)=1, u(u₀)=2, dan u(v)=3. Homomorfisme terkait memetakan X ⊆ {1, 2, 3} ke u⁻¹(X) ⊆ {s, t, u₀, v}.</p>
<h4>Definisi &amp; notasi</h4>
<p>Prapeta u⁻¹(X) adalah {x : u(x) ∈ X}. Pemetaan prapeta mempertahankan gabungan, irisan, dan komplemen; arah homomorfisme berlawanan dengan arah u.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung serat u⁻¹({1}) = {s, t}, u⁻¹({2}) = {u₀}, dan u⁻¹({3}) = {v}. Langkah 2: Bentuk prapeta setiap bagian kodomain dengan menggabungkan serat yang sesuai. Langkah 3: Verifikasi bahwa ke-8 himpunan bagian {1, 2, 3} memiliki prapeta berbeda, sedangkan {s} tidak muncul di citra.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: P({1, 2, 3}) memiliki 2³ = 8 unsur yang dipetakan secara injektif ke subaljabar beranggota 8 dalam P({s, t, u₀, v}) beranggota 16; f tidak surjektif karena setiap prapeta memuat s dan t bersama-sama sehingga {s} bukan nilai f. Latihan: tentukan prapeta {2, 3}. (Kunci: {u₀, v}.)</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan injektif dan tidak surjektif berlaku untuk fungsi u yang diberikan tanpa mengklasifikasikan seluruh homomorfisme tak terhingga.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan dualitas arah fungsi dan homomorfisme pada himpunan 4-ke-3 unsur, melanjutkan kriteria umum pada Bab 14.</p>
<p><strong>Sumber:</strong> Givant &amp; Halmos (2009) Bab 11, Bab 15; Davey &amp; Priestley (2002) Bab 5 (homomorfisme himpunan kuasa).</p>
</details>

<details><summary><h3>D. Sintesis rangkaian gerbang majemuk</h3></summary>
<p><strong>Catatan:</strong> Tabel kebenaran memverifikasi fungsi logika majemuk yang memadukan gerbang NAND dan multiplekser 2-ke-1 tanpa mengklaim minimalitas jumlah gerbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengevaluasi rangkaian majemuk F(s, a, b) = M(s, a′, NAND(a, b)) dan memverifikasi tabel kebenarannya pada model dua nilai.</p>
<h4>Poin bahasan</h4>
<p>Kombinasi komplemen a′ dan gerbang NAND(a, b) = (a ∧ b)′ sebagai dua masukan data pada multiplekser M(s, d₁, d₀).</p>
<h4>Definisi &amp; notasi</h4>
<p>Nilai masukan dan keluaran berada dalam {0, 1}. Mengikuti konvensi Bab 20, M(s, d₁, d₀) = (s ∧ d₁) ∨ (s′ ∧ d₀), sehingga untuk s = 1 keluarannya d₁ = a′ dan untuk s = 0 keluarannya d₀ = NAND(a, b).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Hitung d₁ = a′ dan d₀ = NAND(a, b) untuk pasangan (a, b). Langkah 2: Pilih d₁ jika s = 1 atau d₀ jika s = 0. Langkah 3: Verifikasi bahwa pada (a, b) = (1, 1), F(1, 1, 1) = M(1, 1′, NAND(1, 1)) = 1′ = 0 dan F(0, 1, 1) = M(0, 1′, NAND(1, 1)) = NAND(1, 1) = 0, serta AND(1, 1) = NAND(NAND(1, 1), NAND(1, 1)) = NAND(0, 0) = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk (s, a, b) = (0, 1, 0), s = 0 memilih d₀ = NAND(1, 0) = 1 sehingga F(0, 1, 0) = 1; untuk (s, a, b) = (1, 0, 1), s = 1 memilih d₁ = 0′ = 1 sehingga F(1, 0, 1) = 1. Adapun uji gerbang AND(1, 1) memberi NAND(0, 0) = 1. Latihan: hitung F(0, 1, 1) dan F(1, 0, 0). (Kunci: F(0, 1, 1) = 0; F(1, 0, 0) = 1.)</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan yang diperiksa hanya menyangkut perilaku logis ideal dua nilai tanpa optimasi rangkaian fisik, waktu tunda, atau bukti jumlah gerbang minimum.</p>
<h4>Keterkaitan</h4>
<p>Memadukan gerbang NAND dari Bab 19 dan multiplekser dari Bab 20 dengan konvensi selektor M yang seragam dalam satu rangkaian majemuk terpadu.</p>
<p><strong>Sumber:</strong> Mano &amp; Ciletti (2013) Bab 2–4 (gerbang NAND, multiplekser, dan rangkaian kombinatorial).</p>
</details>

<details><summary><h3>E. Peta cakupan struktur Boolean</h3></summary>
<p><strong>Catatan:</strong> Aljabar Boolean setara dengan kisi berbatas yang distributif dan setiap unsurnya memiliki komplemen. Pernyataan ini merangkum hubungan struktural, sementara bentuk normal logika, teori kisi umum, dan model pensaklaran memiliki cakupan pembahasan masing-masing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan hubungan aljabar Boolean dengan kisi distributif berbatas berkomplemen serta membedakannya dari topik yang berdekatan.</p>
<h4>Poin bahasan</h4>
<p>Struktur Boolean menggabungkan operasi kisi dan komplemen. Kisi umum, kesetaraan proposisional, serta rangkaian digital berkaitan dengannya, tetapi tidak boleh dianggap sebagai satu pembahasan yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kisi berbatas memiliki unsur terkecil 0 dan terbesar 1. Kisi distributif memenuhi hukum distributif untuk ∧ dan ∨; komplemen x′ memenuhi x ∧ x′ = 0 dan x ∨ x′ = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah 1: Periksa keberadaan unsur terkecil dan terbesar. Langkah 2: Uji hukum distributif serta keberadaan komplemen bagi setiap unsur. Langkah 3: Nyatakan struktur sebagai aljabar Boolean dan pisahkan kesimpulan itu dari pembahasan bentuk normal atau realisasi rangkaian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam P({1, 2}), unsur terkecil ∅ dan terbesar {1, 2}; komplemen {1} adalah {2}, dengan irisan ∅ dan gabungan {1, 2}. Latihan: apakah {1, 2} memiliki komplemen dalam himpunan kuasa itu? (Kunci: Ya, komplemennya ∅.)</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak mengembangkan dualitas Stone untuk struktur tak terhingga, teori model, atau bentuk normal logika. Rangkaian dibatasi pada perilaku ideal dua nilai.</p>
<h4>Keterkaitan</h4>
<p>Subbab A–D menyediakan contoh himpunan, kuosien, pemetaan, dan penerapan gerbang. Untuk teori kisi umum, rujuk Buku 33; jangan memperluas contoh terhingga ini tanpa bukti yang sesuai.</p>
<p><strong>Sumber:</strong> Davey &amp; Priestley (2002) Bab 4–5; Givant &amp; Halmos (2009) Bab 1–2 (aksioma kisi distributif berkomplemen).</p>
</details>
</details>
