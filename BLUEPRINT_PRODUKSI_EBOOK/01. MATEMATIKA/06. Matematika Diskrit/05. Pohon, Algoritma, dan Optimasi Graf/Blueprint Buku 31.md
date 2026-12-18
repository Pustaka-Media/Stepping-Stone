<h1>Aliran Jaringan dan Optimasi Graf</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> aliran jaringan — sumber <em>s</em>, sink <em>t</em>, kapasitas <em>c(e)</em>, syarat kapasitas dan konservasi aliran, nilai aliran |<em>f</em>|, jaringan residu <em>G<sub>f</sub></em>, jalur penambah, metode Ford–Fulkerson dan algoritma Edmonds–Karp, potongan <em>(s,t)-cut</em>, teorema Max-Flow Min-Cut, teorema integralitas, reduksi kecocokan bipartit ke aliran maksimum, serta kajian kasus jaringan distribusi air. Masalah kecocokan bipartit murni menjadi milik Buku 30, optimasi rute terpendek menjadi milik Buku 27, dan teori aliran biaya minimum serta multi-komoditas lanjut diserahkan ke cabang Matematika Terapan.</p>

<p><strong>Sumber Utama:</strong> (1) Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022), <em>Introduction to Algorithms</em> (4th ed.), MIT Press, Ch. 24.1–24.3 &amp; 25.1 — https://www.youseficlass.ir/wp-content/uploads/2023/07/Introduction.to_.Algorithms.4th.Leiserson.Stein_.Rivest.Cormen.MIT_.Press_.9780262046305.EBooksWorld.ir_.pdf; (2) Ahuja, R. K., Magnanti, T. L., &amp; Orlin, J. B. (1993), <em>Network Flows: Theory, Algorithms, and Applications</em>, Prentice Hall, Ch. 6–7 — https://www.dl.behinehyab.com/Ebooks/NETWORK/NET005_354338_www.behinehyab.com.pdf; (3) Hanzálek, Z. (2026), <em>Network Flows</em> (CTU Course KO Lecture Notes) — https://rtime.ciirc.cvut.cz/~hanzalek/KO/4_Flows_KO.pdf.</p>

<details>
<summary><h2>Bab 1: Gagasan Aliran Jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan jaringan berarah berkapasitas, sumber dan sink, serta notasi dasar untuk memodelkan aliran. Pembahasan dibatasi pada fondasi pemodelan; algoritma aliran maksimum, potongan, dan reduksi kecocokan dibahas pada bab berikutnya. Optimasi rute terpendek bukan cakupan buku ini.</p>
  <details>
  <summary><h3>A. Digraf berkapasitas, sumber s, dan sink t</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan struktur jaringan dan peran simpul sumber serta sink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jaringan aliran sebagai digraf dengan kapasitas pada setiap busur, serta membedakan sumber, sink, dan simpul perantara.</p>
  <h4>Poin bahasan</h4><p>Jaringan dinyatakan sebagai G = (V, E), dengan V himpunan simpul dan E himpunan busur berarah. Simpul s ∈ V adalah sumber aliran, sedangkan t ∈ V adalah sink, dengan s ≠ t. Simpul selain s dan t dapat menjadi simpul perantara. Kapasitas membatasi banyaknya aliran yang dapat melewati busur.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan berkapasitas adalah pasangan G = (V, E) beserta fungsi kapasitas c: E → ℝ<sub>≥0</sub> dan simpul berbeda s, t ∈ V. Untuk busur e = (u, v), c(u, v) menyatakan kapasitas busur dari u ke v, bukan kapasitas pada arah sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menyiapkan model, tentukan V, tentukan busur berarah E, tetapkan c(e) ≥ 0 untuk setiap e ∈ E, lalu pilih s dan t yang berbeda. Pada setiap simpul v ∉ {s, t}, aliran yang masuk nantinya harus sama dengan aliran yang keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil V = {s, a, t} dan E = {(s, a), (a, t)} dengan c(s, a) = 5 dan c(a, t) = 3. Sumbernya s, sink-nya t, dan nilai aliran yang mungkin tidak dapat melebihi 3 karena busur (a, t) berkapasitas 3. Latihan: tentukan sumber, sink, dan kapasitas terkecil pada jalur s → a → t jika kapasitasnya diganti menjadi 4 dan 6.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan struktur dan fungsi kapasitas, bukan membuktian teorema aliran maksimum atau menjalankan algoritma pencari jalur penambah.</p>
  <h4>Keterkaitan</h4><p>Notasi jaringan berkapasitas, sumber, dan sink menjadi dasar formulasi aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap busur (u, v) otomatis mencakup busur (v, u), atau mengizinkan s = t. Dalam digraf berarah, kedua arah merupakan busur yang berbeda dan sumber harus berbeda dari sink.</p>
  </details>
  <details>
  <summary><h3>B. Representasi panah dan kapasitas tak negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembacaan arah busur dan pencatatan kapasitas tanpa mencampur kapasitas dengan aliran aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca diagram dan daftar busur secara konsisten, serta memahami syarat kapasitas tak negatif.</p>
  <h4>Poin bahasan</h4><p>Panah menunjukkan arah busur; angka pada busur menyatakan kapasitas maksimum, bukan aliran yang sedang dikirim. Kapasitas boleh nol. Kapasitas negatif tidak memenuhi definisi jaringan aliran dalam buku ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Busur u → v ditulis (u, v) ∈ E. Kapasitasnya c(u, v) ≥ 0. Jika (v, u) juga ada, kapasitas c(v, u) dicatat secara terpisah dan tidak harus sama dengan c(u, v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap busur, catat pasangan terurut (u, v) dan nilai c(u, v). Periksa bahwa ujung awal dan ujung akhir busur adalah simpul dalam V serta c(u, v) ≥ 0. Dalam aliran f yang sah, syarat kapasitasnya adalah 0 ≤ f(u, v) ≤ c(u, v).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika terdapat busur a → b berkapasitas 7 dan busur b → a berkapasitas 2, keduanya merupakan busur berbeda. Aliran f(a, b) = 6 memenuhi batas kapasitas, sedangkan f(a, b) = 8 tidak. Latihan: periksa apakah f(b, a) = 0 memenuhi batas kapasitas untuk busur b → a tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas orientasi dan kapasitas dasar; kapasitas residu serta busur balik yang muncul dalam jaringan residu belum dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Representasi kapasitas pada busur dan batas 0 ≤ f(e) ≤ c(e) menjadi syarat dasar definisi aliran. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Membaca angka kapasitas sebagai aliran yang sudah terjadi, menghilangkan arah panah, atau menyamakan kapasitas dua busur yang berlawanan arah tanpa dasar model.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan aliran jaringan vs rute terpendek</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tujuan aliran jaringan dari pencarian lintasan dengan jumlah bobot minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pertanyaan optimasi yang dijawab oleh aliran maksimum dan membedakannya dari pertanyaan rute terpendek.</p>
  <h4>Poin bahasan</h4><p>Aliran maksimum mencari sebanyak mungkin unit yang dapat dikirim dari s ke t dengan mematuhi kapasitas dan konservasi aliran. Rute terpendek mencari lintasan dengan jumlah bobot atau panjang minimum. Kapasitas adalah batas pengiriman, bukan otomatis panjang atau biaya lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai aliran |f| mengukur jumlah bersih aliran yang keluar dari s. Sebaliknya, untuk bobot panjang ℓ(e), panjang lintasan P adalah ∑<sub>e∈P</sub> ℓ(e). Kedua besaran memiliki arti berbeda dan tidak dapat dipertukarkan tanpa model tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aliran maksimum, maksimalkan |f| dengan syarat kapasitas dan konservasi. Untuk lintasan terpendek, minimalkan ∑<sub>e∈P</sub> ℓ(e). Sebelum memilih metode, tentukan apakah pertanyaannya menyangkut kuantitas yang dapat dikirim atau panjang lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan ada satu lintasan s → a → t dengan kapasitas 2 pada kedua busur dan panjang 10 pada setiap busur, serta lintasan s → b → t dengan kapasitas 1 pada kedua busur dan panjang 1 pada setiap busur. Lintasan s → b → t lebih pendek, yakni panjang 2 dibanding 20, tetapi kapasitasnya hanya 1. Latihan: sebutkan lintasan dengan kapasitas yang lebih besar dan lintasan dengan panjang yang lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Algoritma dan teori rute terpendek tidak dibahas. Optimasi rute terpendek termasuk Buku 27; buku ini berfokus pada aliran jaringan.</p>
  <h4>Keterkaitan</h4><p>Formulasi aliran maksimum berpusat pada nilai aliran dan kapasitas, bukan jumlah bobot lintasan. Sumber: Cormen dkk. (2022), Ch. 24.1; Cormen dkk. (2022), Ch. 25.1 membahas masalah lintasan terpendek sebagai topik yang berbeda.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan terpendek selalu dapat membawa aliran terbanyak, atau menyebut kapasitas sebagai panjang lintasan tanpa definisi bobot tersendiri.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan awal pipa air, data, dan lalu lintas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerjemahkan sistem nyata menjadi simpul, busur berarah, dan kapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model jaringan dasar dari aliran fisik atau aliran barang, tanpa menyamakan model abstrak dengan seluruh detail sistem nyata.</p>
  <h4>Poin bahasan</h4><p>Simpul dapat mewakili persimpangan, stasiun pemrosesan, atau titik sambungan. Busur mewakili hubungan berarah yang memungkinkan perpindahan. Kapasitas menyatakan batas laju atau jumlah dalam satuan dan rentang waktu yang konsisten. Sumber dan sink mewakili titik asal serta tujuan aliran yang dikaji.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jaringan air, c(e) dapat dinyatakan dalam liter per detik; untuk jaringan data, dapat dinyatakan dalam bit per detik; untuk lalu lintas, dapat dinyatakan dalam kendaraan per jam. Nilai f(e) harus memakai satuan dan rentang waktu yang sama dengan c(e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi batas sistem, pilih satu sumber dan satu sink, catat titik sambungan sebagai simpul, dan arahkan setiap busur sesuai arah perpindahan yang diizinkan. Tetapkan kapasitas pada setiap busur, lalu periksa bahwa unit kapasitas dan aliran seragam dalam model.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pipa dari reservoir s ke titik a berkapasitas 8 liter per detik, dan pipa dari a ke t berkapasitas 5 liter per detik. Jika hanya ada kedua pipa tersebut dalam model, banyaknya aliran yang dapat dikirim melalui jalur itu paling banyak 5 liter per detik. Latihan: sebutkan simpul, busur, sumber, sink, dan unit kapasitas pada model tersebut.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini memodelkan batas kapasitas saja. Perubahan tekanan, penyimpanan, biaya aliran, dinamika waktu, dan hukum fisik terperinci berada di luar model dasar buku ini. Aliran biaya minimum lanjut termasuk cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Representasi sistem sebagai simpul, busur, dan kapasitas menjadi pijakan penerapan teori network flows pada masalah nyata. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan, menetapkan kapasitas pada simpul ketika yang dimodelkan adalah kapasitas pipa atau hubungan, atau menganggap model dasar sudah menjelaskan seluruh perilaku fisik sistem.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konsistensi simpul dan arah panah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberikan pemeriksaan formal untuk mencegah kesalahan struktur pada deskripsi jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan semua busur terhubung ke simpul yang terdaftar, arah busur sesuai model, dan pilihan s serta t konsisten.</p>
  <h4>Poin bahasan</h4><p>Setiap busur merupakan pasangan simpul terurut. Simpul sumber dan sink harus ada dalam V dan berbeda. Untuk jaringan sederhana berarah, busur paralel dan gelang tidak digunakan, sehingga tidak ada dua busur identik dan tidak ada busur (v, v).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap (u, v) ∈ E, harus berlaku u ∈ V dan v ∈ V. Gelang adalah busur (v, v). Busur paralel adalah beberapa busur berbeda dengan pasangan ujung dan arah yang sama; keduanya tidak diizinkan dalam asumsi jaringan sederhana buku ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa satu per satu bahwa ujung setiap busur merupakan anggota V, tidak ada u = v, dan tidak ada pasangan (u, v) yang dicatat lebih dari sekali. Kemudian periksa s, t ∈ V serta s ≠ t. Jika kedua arah diperlukan, catat (u, v) dan (v, u) sebagai busur terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V = {s, a, t} dan E = {(s, a), (a, t), (t, a)}, semua ujung busur terdaftar, tidak ada gelang, dan tidak ada busur paralel. Mengganti (t, a) menjadi (a, a) menghasilkan gelang dan melanggar asumsi jaringan sederhana. Latihan: periksa apakah busur (s, x) sah jika x ∉ V.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini menetapkan konvensi graf sederhana berarah untuk buku ini. Model dengan busur paralel dapat ditangani melalui konvensi tambahan, tetapi tidak menjadi asumsi dasar bab-bab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Definisi jaringan aliran menggunakan simpul, busur berarah, kapasitas, sumber, dan sink; validasi struktur mencegah data yang tidak sesuai definisi tersebut. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menerima busur yang memiliki ujung di luar V, menuliskan arah sebagai pasangan tak berurutan, atau menyangka dua arah pada satu hubungan merupakan satu busur.</p>
  </details>
  <details>
  <summary><h3>F. Peta notasi dan asumsi graf sederhana berarah dalam buku ini</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum notasi serta asumsi yang digunakan konsisten dalam pembahasan aliran berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan notasi simpul, busur, kapasitas, aliran, sumber, dan sink secara seragam saat membaca definisi dan hasil pada bab-bab selanjutnya.</p>
  <h4>Poin bahasan</h4><p>Himpunan simpul ditulis V, himpunan busur berarah E, kapasitas c, aliran f, sumber s, dan sink t. Buku ini menggunakan jaringan berhingga, kapasitas tak negatif, s ≠ t, serta graf sederhana berarah tanpa gelang dan busur paralel. Busur berlawanan arah, jika ada, tetap dicatat sebagai dua busur berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan ditulis G = (V, E, c, s, t). Untuk e ∈ E, kapasitasnya c(e) ≥ 0 dan alirannya f(e). Notasi f(u, v) berlaku jika (u, v) ∈ E. Nilai aliran |f| menyatakan aliran bersih keluar dari s; pada aliran yang memenuhi konservasi, nilai ini sama dengan aliran bersih masuk ke t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kapasitas adalah 0 ≤ f(u, v) ≤ c(u, v) untuk setiap (u, v) ∈ E. Syarat konservasi pada setiap v ∈ V \ {s, t} adalah ∑<sub>u:(u,v)∈E</sub> f(u, v) = ∑<sub>w:(v,w)∈E</sub> f(v, w). Nilai aliran dapat dihitung sebagai |f| = ∑<sub>w:(s,w)∈E</sub> f(s, w) − ∑<sub>u:(u,s)∈E</sub> f(u, s).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan s → a dengan aliran 4, a → t dengan aliran 4, dan kapasitas masing-masing sekurang-kurangnya 4, simpul a memenuhi konservasi karena aliran masuk dan keluarnya sama. Nilai aliran adalah |f| = 4 jika tidak ada busur masuk ke s. Latihan: nyatakan syarat konservasi untuk satu simpul perantara x dengan busur masuk (s, x), (a, x) dan busur keluar (x, t).</p>
  <h4>Batas Cakupan</h4><p>Notasi ini menjadi dasar pembahasan jaringan residu, jalur penambah, Ford–Fulkerson, Edmonds–Karp, potongan, teorema Max-Flow Min-Cut, integralitas, dan reduksi kecocokan bipartit ke aliran maksimum. Masalah kecocokan bipartit murni termasuk Buku 30.</p>
  <h4>Keterkaitan</h4><p>Syarat kapasitas, konservasi, dan nilai aliran digunakan dalam formulasi aliran maksimum serta teorema-teorema terkait. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3; Hanzálek (2026), Network Flows, CTU Course KO Lecture Notes.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan konservasi pada s atau t, menghitung nilai aliran tanpa mengurangkan aliran yang masuk ke s, atau menyamakan f(e) dengan c(e). Kapasitas adalah batas, sedangkan aliran adalah nilai yang memenuhi batas tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Syarat Aliran Sah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kendala kapasitas dan konservasi yang harus dipenuhi oleh fungsi aliran pada setiap busur dan simpul antara; pembahasan algoritme pencarian aliran maksimum berada di bab berikutnya.</p>
  <details>
  <summary><h3>A. Kendala Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah batas bawah dan batas atas aliran pada setiap busur berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah nilai aliran pada tiap busur berada dalam rentang yang diizinkan kapasitasnya.</p>
  <h4>Poin bahasan</h4><p>Jaringan berarah memiliki kapasitas nonnegatif c(u,v) pada busur (u,v). Aliran f harus memenuhi batas kapasitas untuk setiap busur.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap busur (u,v), c(u,v) ≥ 0 adalah kapasitas dan f(u,v) adalah aliran pada busur tersebut. Aliran sah memenuhi 0 ≤ f(u,v) ≤ c(u,v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap busur satu per satu: pastikan f(u,v) ≥ 0 dan f(u,v) ≤ c(u,v). Jika salah satu ketaksamaan gagal, fungsi tersebut bukan aliran sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika c(u,v) = 7 dan f(u,v) = 5, maka 0 ≤ 5 ≤ 7, sehingga kendala kapasitas terpenuhi. Jika f(u,v) = 8, kendala gagal karena 8 &gt; 7.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas kapasitas busur; konservasi di simpul dibahas pada subbab B.</p>
  <h4>Keterkaitan</h4><p>Kendala kapasitas menjadi salah satu syarat dasar fungsi aliran dalam formulasi aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas sebagai nilai aliran yang wajib dicapai; kapasitas adalah batas atas, sehingga aliran dapat bernilai lebih kecil, termasuk nol.</p>
  </details>
  <details>
  <summary><h3>B. Hukum Konservasi Aliran pada Simpul Antara</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesetaraan jumlah aliran masuk dan keluar pada setiap simpul selain sumber dan sink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji bahwa aliran tidak diciptakan atau hilang pada simpul antara.</p>
  <h4>Poin bahasan</h4><p>Sumber s mengirim aliran dan sink t menerima aliran; simpul selain s dan t disebut simpul antara. Di simpul antara berlaku hukum konservasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap simpul v ∉ {s,t}, jumlah aliran pada busur yang masuk ke v sama dengan jumlah aliran pada busur yang keluar dari v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap v ∉ {s,t}, hitung ∑<sub>u:(u,v)∈E</sub> f(u,v) dan ∑<sub>w:(v,w)∈E</sub> f(v,w); aliran memenuhi konservasi jika kedua jumlah itu sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simpul a, jika busur masuk membawa 4 dan 2 satuan, sedangkan busur keluar membawa 3 dan 3 satuan, maka total masuk 6 = total keluar 6 dan konservasi terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Persamaan konservasi tidak diterapkan pada s dan t; nilai aliran jaringan ditentukan dari aliran bersih pada sumber atau sink.</p>
  <h4>Keterkaitan</h4><p>Konservasi di simpul antara melengkapi kendala kapasitas dalam definisi aliran. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kesetaraan aliran masuk dan keluar pada sumber atau sink, padahal keduanya merupakan titik awal dan akhir aliran jaringan.</p>
  </details>
  <details>
  <summary><h3>C. Aliran Nol sebagai Aliran Sah Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah fungsi aliran nol dan syarat yang membuatnya sah sebagai keadaan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa pengalokasian nol pada seluruh busur memenuhi kendala dasar aliran.</p>
  <h4>Poin bahasan</h4><p>Untuk kapasitas nonnegatif, aliran nol memenuhi batas bawah dan batas atas. Pada setiap simpul antara, jumlah aliran masuk dan keluar sama-sama nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran nol adalah fungsi f₀ dengan f₀(u,v) = 0 untuk setiap (u,v) ∈ E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena c(u,v) ≥ 0, berlaku 0 ≤ f₀(u,v) = 0 ≤ c(u,v). Untuk setiap simpul antara v, ∑<sub>u</sub> f₀(u,v) = 0 = ∑<sub>w</sub> f₀(v,w).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kapasitas tiga busur berturut-turut 2, 0, dan 5, pemberian aliran nol pada ketiganya sah: masing-masing memenuhi 0 ≤ 0 ≤ c.</p>
  <h4>Batas Cakupan</h4><p>Aliran nol merupakan aliran sah awal, tetapi tidak selalu merupakan aliran maksimum jika terdapat jalur dari s ke t dengan kapasitas positif.</p>
  <h4>Keterkaitan</h4><p>Keabsahan aliran nol memberi titik awal bagi prosedur peningkatan aliran pada algoritme aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas nol menyebabkan aliran nol tidak sah; justru 0 ≤ 0 ≤ 0, sehingga busur berkapasitas nol tetap memenuhi kendala.</p>
  </details>
  <details>
  <summary><h3>D. Menguji Keabsahan Usulan Aliran dengan Tabel Neraca</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan sistematis atas kapasitas busur dan keseimbangan aliran di simpul antara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan cara pencatatan yang mengurangi risiko melewatkan busur atau simpul yang melanggar syarat aliran sah.</p>
  <h4>Poin bahasan</h4><p>Tabel busur membandingkan aliran dengan kapasitas; tabel neraca simpul membandingkan total masuk dengan total keluar pada setiap simpul antara.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca simpul v dapat ditulis sebagai b(v) = jumlah aliran masuk − jumlah aliran keluar. Konservasi terpenuhi tepat ketika b(v) = 0 untuk setiap v ∉ {s,t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat untuk tiap busur (u,v) nilai c(u,v) dan f(u,v), lalu tandai apakah 0 ≤ f(u,v) ≤ c(u,v). Setelah itu jumlahkan aliran masuk dan keluar setiap simpul antara; aliran sah jika semua pemeriksaan lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil busur s→a dengan kapasitas 5 dan aliran 3, a→t dengan kapasitas 4 dan aliran 3, serta s→t dengan kapasitas 2 dan aliran 1. Ketiga busur memenuhi kendala kapasitas. Di simpul a, aliran masuk 3 dan keluar 3, sehingga neracanya 0; usulan aliran sah.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini menentukan keabsahan usulan aliran, bukan apakah nilai alirannya maksimum.</p>
  <h4>Keterkaitan</h4><p>Formulasi kendala aliran sebagai batas kapasitas dan persamaan konservasi mendasari pemeriksaan tabel neraca. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kapasitas busur tanpa menghitung neraca simpul; aliran yang memenuhi semua batas kapasitas masih dapat melanggar konservasi.</p>
  </details>
  <details>
  <summary><h3>E. Mendeteksi Pelanggaran Kapasitas dan Kebocoran Simpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan kelebihan kapasitas pada busur dari ketidakseimbangan aliran pada simpul antara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jenis kegagalan pada usulan aliran dan menunjukkan pemeriksaan yang dapat menemukannya.</p>
  <h4>Poin bahasan</h4><p>Pelanggaran kapasitas terjadi ketika aliran negatif atau melebihi kapasitas. Kebocoran simpul terjadi ketika total aliran masuk tidak sama dengan total aliran keluar pada simpul antara.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk busur (u,v), pelanggaran kapasitas terjadi jika f(u,v) &lt; 0 atau f(u,v) &gt; c(u,v). Untuk simpul antara v, kebocoran terjadi jika b(v) ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda dan batas atas setiap f(u,v), kemudian hitung b(v) = ∑<sub>u</sub> f(u,v) − ∑<sub>w</sub> f(v,w). Aliran tidak sah jika setidaknya satu pemeriksaan gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika c(s,a) = 3 dan f(s,a) = 4, busur melanggar kapasitas karena 4 &gt; 3. Secara terpisah, jika simpul a menerima 2 satuan dan mengirim 1 satuan, b(a) = 2 − 1 = 1, sehingga terjadi kebocoran simpul. Masing-masing kegagalan cukup untuk menyatakan usulan aliran tidak sah.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mendiagnosis keabsahan, bukan memperbaiki aliran atau mencari jalur penambah.</p>
  <h4>Keterkaitan</h4><p>Pemisahan kendala kapasitas dan konservasi membantu menguji kelayakan aliran sebelum menerapkan teorema atau algoritme aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelebihan aliran pada satu busur dapat diimbangi oleh aliran yang kurang pada busur lain; setiap batas kapasitas berlaku per busur dan harus dipenuhi secara individual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Nilai Aliran dan Keseimbangan Total</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan nilai aliran sebagai aliran bersih dari sumber ke sink, membuktikan kesetaraan nilai bersih pada keduanya, dan menurunkan batas atas yang langsung diperoleh dari kapasitas sisi-sisi yang berdekatan dengan sumber atau sink.</p>
  <details>
  <summary><h3>A. Definisi Nilai Aliran |f| Keluar dari Sumber s</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan aliran bersih dari jumlah aliran yang sekadar meninggalkan sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan nilai aliran dengan memperhitungkan aliran yang masuk kembali ke sumber.</p>
  <h4>Poin bahasan</h4><p>Aliran pada jaringan berarah; kapasitas sisi; aliran bersih pada sumber; pembedaan nilai aliran dari total aliran keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jaringan berarah dengan aliran f, kapasitas c, sumber s, dan sink t, aliran memenuhi 0 ≤ f(u,v) ≤ c(u,v) pada setiap sisi (u,v). Nilai aliran didefinisikan sebagai |f| = ∑<sub>v:(s,v)∈E</sub> f(s,v) − ∑<sub>u:(u,s)∈E</sub> f(u,s). Dengan demikian, |f| adalah aliran bersih yang keluar dari s, bukan jumlah bruto aliran yang meninggalkannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan aliran pada semua sisi yang keluar dari s, lalu kurangi jumlah aliran pada semua sisi yang masuk ke s. Jika tidak ada sisi masuk ke s, suku kedua bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika aliran keluar dari s berjumlah 8 dan aliran masuk ke s berjumlah 2, maka |f| = 8 − 2 = 6. Tentukan nilai aliran bersih ketika jumlah tersebut berturut-turut 11 dan 3.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas definisi nilai aliran, bukan algoritma untuk mencari aliran maksimum atau pembuktian teorema max-flow min-cut.</p>
  <h4>Keterkaitan</h4><p>Definisi nilai aliran ini menjadi dasar untuk menyatakan konservasi pada simpul selain s dan t serta membandingkan nilai aliran dengan kapasitas potongan. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai aliran dengan total aliran keluar dari s tanpa mengurangkan aliran yang masuk ke s dapat menghasilkan nilai yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Aliran Keluar dari s Sama dengan Aliran Masuk ke t</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan kesetaraan aliran bersih pada sumber dan sink menggunakan konservasi di simpul-simpul perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa nilai aliran bersih yang keluar dari s sama dengan nilai aliran bersih yang masuk ke t.</p>
  <h4>Poin bahasan</h4><p>Konservasi aliran pada simpul v ∈ V \ {s,t}; penjumlahan persamaan konservasi; pembatalan kontribusi sisi internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap simpul v selain s dan t, konservasi berarti ∑<sub>u:(u,v)∈E</sub> f(u,v) = ∑<sub>w:(v,w)∈E</sub> f(v,w). Aliran bersih yang masuk ke t adalah ∑<sub>u:(u,t)∈E</sub> f(u,t) − ∑<sub>w:(t,w)∈E</sub> f(t,w).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan aliran keluar dikurangi aliran masuk pada semua simpul. Setiap sisi internal menyumbang sekali sebagai aliran keluar dan sekali sebagai aliran masuk, sehingga kontribusinya saling menghapus. Konservasi membuat jumlah tersebut nol untuk simpul selain s dan t; akibatnya, aliran bersih keluar dari s sama dengan aliran bersih masuk ke t. Jadi |f| = ∑<sub>u:(u,t)∈E</sub> f(u,t) − ∑<sub>w:(t,w)∈E</sub> f(t,w).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan tanpa sisi masuk ke s dan tanpa sisi keluar dari t, jika aliran keluar dari s berjumlah 7 dan semua simpul perantara memenuhi konservasi, maka aliran masuk ke t berjumlah 7. Jelaskan mengapa setiap sisi yang menghubungkan dua simpul perantara terhapus dari penjumlahan total.</p>
  <h4>Batas Cakupan</h4><p>Bukti menggunakan konservasi hanya pada simpul selain s dan t; konservasi tidak disyaratkan pada s maupun t.</p>
  <h4>Keterkaitan</h4><p>Kesetaraan ini memungkinkan nilai aliran dihitung dari sisi sumber ataupun sisi sink, dengan aliran masuk ke s dan keluar dari t tetap diperhitungkan sebagai kontribusi bersih. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran total yang masuk ke t selalu sama dengan nilai aliran tanpa memeriksa kemungkinan adanya sisi yang keluar dari t.</p>
  </details>
  <details>
  <summary><h3>C. Arus Balik Masuk ke s dan Keluar dari t</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pengaruh sisi yang masuk ke sumber atau keluar dari sink terhadap perhitungan nilai aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan definisi aliran bersih secara konsisten ketika jaringan memuat sisi masuk ke s atau sisi keluar dari t.</p>
  <h4>Poin bahasan</h4><p>Kontribusi sisi masuk ke sumber; kontribusi sisi keluar dari sink; kesetaraan nilai bersih pada kedua ujung jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi (u,s) dengan aliran positif mengurangi nilai aliran bersih dari s. Sisi (t,w) dengan aliran positif mengurangi aliran bersih yang masuk ke t. Kedua jenis sisi tersebut tetap tunduk pada batas kapasitas dan konservasi di simpul perantara yang terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |f| dari s dengan mengurangkan aliran masuk ke s dari aliran keluar s. Sebagai pemeriksaan, hitung juga aliran masuk ke t dikurangi aliran keluar dari t; berdasarkan konservasi keduanya harus sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika aliran keluar dari s berjumlah 9 dan aliran masuk ke s berjumlah 2, nilai aliran bersihnya 7. Jika aliran masuk ke t berjumlah 10 dan aliran keluar dari t berjumlah 3, nilai bersih pada t juga 7, sesuai kesetaraan pada jaringan yang memenuhi konservasi.</p>
  <h4>Batas Cakupan</h4><p>Keberadaan sisi-sisi tersebut tidak mengubah definisi nilai aliran. Subbab ini tidak mengubah jaringan menjadi jaringan tanpa sisi balik dan tidak membahas pengubahan jaringan.</p>
  <h4>Keterkaitan</h4><p>Perhitungan bersih diperlukan agar identitas antara nilai aliran pada sumber dan sink tetap berlaku tanpa asumsi bahwa semua sisi berarah menjauhi s atau menjauhi t. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisi yang masuk ke s atau keluar dari t sebagai tambahan terhadap nilai aliran, padahal keduanya mengurangi aliran bersih pada ujung terkait.</p>
  </details>
  <details>
  <summary><h3>D. Contoh Terhitung Jaringan Lima Simpul</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini memeriksa kapasitas, konservasi, dan nilai aliran bersih pada jaringan dengan lima simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai aliran pada jaringan konkret dan memverifikasi keseimbangan di setiap simpul perantara.</p>
  <h4>Poin bahasan</h4><p>Representasi sisi berarah dengan pasangan kapasitas dan aliran; pemeriksaan konservasi; penghitungan nilai aliran dari sumber dan sink.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan V = {s,a,b,c,t}. Sisi-sisinya adalah s→a dengan kapasitas 5 dan aliran 4; s→b dengan kapasitas 4 dan aliran 3; a→b dengan kapasitas 2 dan aliran 1; a→c dengan kapasitas 3 dan aliran 3; b→c dengan kapasitas 2 dan aliran 2; c→t dengan kapasitas 5 dan aliran 5; serta b→t dengan kapasitas 2 dan aliran 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada a, aliran masuk 4 sama dengan aliran keluar 1 + 3 = 4. Pada b, aliran masuk 3 + 1 = 4 sama dengan aliran keluar 2 + 1 = 3 ditambah? Pemeriksaan yang benar untuk b ialah aliran keluar 2 + 1 = 3, sehingga data tersebut belum memenuhi konservasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbaiki aliran pada sisi b→t menjadi 2. Kini di b, aliran masuk 3 + 1 = 4 sama dengan aliran keluar 2 + 2 = 4; di c, aliran masuk 3 + 2 = 5 sama dengan aliran keluar 5. Nilai aliran adalah 4 + 3 = 7 dari s dan 5 + 2 = 7 ke t. Semua aliran memenuhi kapasitas masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Contoh memverifikasi aliran layak dan nilainya; contoh ini tidak membuktikan bahwa aliran tersebut maksimum.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan simpul perantara dan kesamaan nilai pada sumber serta sink menerapkan definisi aliran dan konservasi yang digunakan dalam algoritma aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menerima aliran hanya karena setiap sisi mematuhi kapasitas, tanpa memeriksa konservasi pada simpul perantara.</p>
  </details>
  <details>
  <summary><h3>E. Batas Atas Cepat dari Derajat Kapasitas Keluar s dan Masuk t</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan batas atas nilai aliran dari jumlah kapasitas sisi yang keluar dari sumber atau masuk ke sink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kapasitas sisi-sisi yang berdekatan dengan s dan t untuk memperoleh batas atas langsung bagi nilai aliran.</p>
  <h4>Poin bahasan</h4><p>Jumlah kapasitas keluar dari s; jumlah kapasitas masuk ke t; pengaruh aliran balik; batas atas sebagai penyaring nilai aliran yang mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan δ<sup>+(s)</sup> adalah himpunan sisi keluar dari s dan δ<sup>−(t)</sup> adalah himpunan sisi masuk ke t. Kapasitas setiap sisi e ditulis c(e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena |f| = ∑<sub>e∈δ⁺(s)</sub> f(e) − ∑<sub>e∈δ⁻(s)</sub> f(e) dan f(e) ≥ 0, diperoleh |f| ≤ ∑<sub>e∈δ⁺(s)</sub> c(e). Dengan identitas nilai bersih pada t, diperoleh pula |f| ≤ ∑<sub>e∈δ⁻(t)</sub> c(e). Maka |f| ≤ min(∑<sub>e∈δ⁺(s)</sub> c(e), ∑<sub>e∈δ⁻(t)</sub> c(e)).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kapasitas sisi-sisi yang keluar dari s berjumlah 12 dan kapasitas sisi-sisi yang masuk ke t berjumlah 9, maka setiap aliran layak memenuhi |f| ≤ 9. Batas ini tidak menyatakan bahwa nilai 9 dapat dicapai.</p>
  <h4>Batas Cakupan</h4><p>Batas ini adalah batas atas cepat, bukan penentuan nilai aliran maksimum; ketercapaian batas memerlukan analisis jaringan secara keseluruhan.</p>
  <h4>Keterkaitan</h4><p>Jumlah kapasitas tersebut merupakan batas sederhana yang dapat dibandingkan dengan kapasitas potongan (s,t) ketika mempelajari teorema max-flow min-cut. Sumber: Cormen dkk. (2022), Ch. 24.1 dan 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas atas sama dengan nilai maksimum tanpa menunjukkan adanya aliran layak yang mencapai batas tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aliran Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan aliran maksimum pada jaringan berkapasitas, membedakan istilah maksimal dan maksimum, serta membahas solusi optimal, contoh lima simpul, dan batas atas yang diberikan oleh potongan.</p>
  <details>
  <summary><h3>A. Formulasi masalah aliran maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah model aliran dari sumber s ke sink t dengan kendala kapasitas dan konservasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan aliran maksimum sebagai persoalan optimasi pada graf berarah berkapasitas.</p>
  <h4>Poin bahasan</h4><p>Jaringan G = (V,E) memiliki sumber s, sink t, dan kapasitas c(e) ≥ 0 pada setiap sisi e. Aliran f harus memenuhi batas kapasitas dan konservasi di setiap simpul selain s dan t; tujuannya memaksimalkan nilai aliran dari s.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap sisi (u,v), 0 ≤ f(u,v) ≤ c(u,v). Untuk setiap v ∈ V \ {s,t}, ∑<sub>u:(u,v)∈E</sub> f(u,v) = ∑<sub>w:(v,w)∈E</sub> f(v,w). Nilai aliran ialah |f| = ∑<sub>v:(s,v)∈E</sub> f(s,v) − ∑<sub>u:(u,s)∈E</sub> f(u,s); dalam jaringan tanpa sisi masuk ke s, nilai ini sama dengan total aliran keluar s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masalahnya adalah memaksimalkan |f| dengan memenuhi kendala kapasitas dan konservasi. Untuk model dengan sisi antiparalel, kapasitas dan aliran ditetapkan per sisi berarah; jaringan residu merepresentasikan kemungkinan penambahan maupun pembatalan aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sisi s→a berkapasitas 4 dan a→t berkapasitas 3, aliran f(s,a) = f(a,t) = 3 layak dan bernilai 3. Latihan: verifikasi kendala untuk nilai aliran 2 dan tentukan batas atas yang langsung diperoleh dari kapasitas sisi a→t.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada aliran maksimum; optimasi rute terpendek termasuk Buku 27, sedangkan aliran biaya minimum lanjut termasuk cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Formulasi ini menjadi dasar jaringan residu, jalur penambah, dan algoritma aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas kapasitas saja cukup menjamin aliran layak; konservasi pada setiap simpul selain s dan t tetap wajib dipenuhi.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan aliran maksimal vs maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan sifat maksimal menurut keterurutan aliran dari optimalitas nilai aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan penggunaan istilah secara cermat agar sifat lokal suatu aliran tidak disamakan dengan pencapaian nilai optimal.</p>
  <h4>Poin bahasan</h4><p>Aliran maksimum adalah aliran layak yang nilai |f|-nya paling besar di antara semua aliran layak. Dalam pengertian keterurutan parsial, aliran maksimal adalah elemen maksimal: tidak ada aliran layak lain yang mendominasi f secara komponen demi komponen dengan setidaknya satu komponen lebih besar. Sifat maksimal tersebut tidak, dengan sendirinya, menyatakan bahwa nilai alirannya terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran g mendominasi f secara komponen demi komponen jika g(e) ≥ f(e) untuk semua e ∈ E dan g(e) &gt; f(e) untuk setidaknya satu sisi. Maksimum merujuk pada perbandingan nilai |f|, bukan dominasi komponen demi komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji maksimum, bandingkan nilai aliran terhadap batas atas yang sah, misalnya kapasitas suatu potongan. Dalam algoritma aliran maksimum, kriteria optimal yang digunakan adalah tidak adanya jalur penambah di jaringan residu, bukan sekadar tidak adanya aliran yang mendominasi secara komponen demi komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua aliran layak f dan g memiliki |f| = 5 dan |g| = 7, maka f bukan aliran maksimum, terlepas dari apakah g mendominasi f pada setiap sisi. Latihan: jelaskan mengapa perbandingan nilai aliran berbeda dari perbandingan komponen per sisi.</p>
  <h4>Batas Cakupan</h4><p>Istilah “maksimal” bergantung pada relasi yang dinyatakan; subbab ini tidak menyamakan elemen maksimal dalam keterurutan parsial dengan terminologi algoritma yang menyebut aliran maksimum.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ini membantu membaca kriteria jalur penambah dan teorema aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa suatu aliran maksimum hanya karena tidak ada aliran layak yang lebih besar pada setiap sisi secara serentak; optimalitas ditentukan oleh nilai total dan kriteria aliran maksimum.</p>
  </details>
  <details>
  <summary><h3>C. Keberadaan solusi optimal tak unik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah keberadaan nilai maksimum dan kemungkinan beberapa aliran berbeda mencapai nilai tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa masalah aliran maksimum berkapasitas hingga memiliki solusi optimal dan mengapa solusi optimal tidak harus tunggal.</p>
  <h4>Poin bahasan</h4><p>Untuk jaringan berhingga dengan kapasitas sisi berhingga dan tak-negatif, himpunan aliran layak tidak kosong karena aliran nol layak. Kendala kapasitas membatasi semua variabel aliran, dan kendala konservasi menentukan himpunan layak tertutup. Karena itu nilai aliran maksimum tercapai. Namun, beberapa penyaluran sisi dapat menghasilkan nilai maksimum yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi optimal ialah aliran layak f yang memaksimalkan |f|. Ketidakunikan terjadi jika terdapat f ≠ g dengan |f| = |g| = nilai maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan E berhingga, setiap f(e) berada pada interval tertutup [0,c(e)]; kendala konservasi berupa persamaan linear. Himpunan layak merupakan himpunan tertutup dan terbatas di ruang berdimensi |E|, sehingga kompak; fungsi objektif |f| linear dan kontinu, maka maksimum tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertimbangkan sisi s→a dan s→b, masing-masing berkapasitas 2; a→c dan b→c, masing-masing berkapasitas 2; serta c→t berkapasitas 3. Untuk setiap x ∈ [1,2], tetapkan f(s,a) = f(a,c) = x, f(s,b) = f(b,c) = 3 − x, dan f(c,t) = 3. Semua kendala terpenuhi dan |f| = 3, sehingga x = 1 dan x = 2 memberikan dua aliran optimal berbeda. Latihan: verifikasi kapasitas setiap sisi untuk kedua nilai x tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hasil keberadaan ini tidak menyatakan keunikan aliran optimal; pembahasan teorema integralitas untuk kapasitas bulat diberikan pada bagian terkait lainnya.</p>
  <h4>Keterkaitan</h4><p>Keberadaan solusi mendasari algoritma pencarian nilai maksimum, sedangkan ketidakunikan tampak pada banyak cara membagi aliran di antara jalur-jalur. Sumber: Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai maksimum yang tunggal berarti aliran optimalnya juga tunggal; nilai optimal dapat sama untuk beberapa penetapan aliran yang berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Contoh jaringan 5 simpul dengan beberapa opsi aliran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa aliran layak dan opsi penyaluran pada jaringan lima simpul yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan contoh berhingga untuk menerapkan kendala kapasitas, konservasi, dan perhitungan nilai aliran.</p>
  <h4>Poin bahasan</h4><p>Ambil V = {s,a,b,c,t} dan sisi s→a, s→b, a→c, b→c, c→t dengan kapasitas berturut-turut 2, 2, 2, 2, 3. Aliran masuk ke c harus sama dengan aliran keluar c; pada a dan b, aliran masuk harus sama dengan aliran keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Nyatakan x sebagai aliran pada s→a dan a→c, serta y sebagai aliran pada s→b dan b→c. Konservasi memberikan x pada a dan y pada b; jika c→t membawa x + y, maka 0 ≤ x,y ≤ 2 dan x + y ≤ 3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai aliran ialah |f| = x + y. Pilihan (x,y) = (1,1) menghasilkan nilai 2, sedangkan (x,y) = (2,1) menghasilkan nilai 3. Batas x + y ≤ 3 berasal dari kapasitas c→t, sehingga nilai 3 tercapai dan tidak dapat dilampaui.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (x,y) = (2,1), aliran pada sisi s→a, a→c, s→b, b→c, c→t berturut-turut adalah 2, 2, 1, 1, 3; semuanya memenuhi kapasitas dan konservasi. Latihan: tuliskan aliran untuk (x,y) = (1,2) dan buktikan bahwa nilainya juga 3.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini membahas aliran maksimum dan pembagian aliran pada jaringan kecil; contoh kecocokan bipartit murni termasuk Buku 30.</p>
  <h4>Keterkaitan</h4><p>Contoh ini memperlihatkan secara langsung batas kapasitas serta kemungkinan beberapa aliran bernilai sama. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung nilai aliran dari semua sisi jaringan sekaligus; nilai aliran dihitung sebagai aliran bersih keluar dari sumber, atau secara ekuivalen aliran bersih masuk ke sink.</p>
  </details>
  <details>
  <summary><h3>E. Bukti batas atas dari satu potongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bahwa kapasitas potongan mana pun membatasi nilai setiap aliran layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas atas nilai aliran menggunakan potongan (s,t)-cut.</p>
  <h4>Poin bahasan</h4><p>Potongan (s,t) adalah partisi V = S ∪ T dengan S ∩ T = ∅, s ∈ S, dan t ∈ T. Kapasitas potongan ialah jumlah kapasitas sisi yang berarah dari S ke T; sisi dari T ke S tidak termasuk dalam jumlah tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>δ<sup>+</sup>(S) = {(u,v) ∈ E : u ∈ S, v ∈ T}, dan c(S,T) = ∑<sub>e∈δ<sup>+</sup>(S)</sub> c(e). Aliran bersih dari S ke T sama dengan |f|, berdasarkan konservasi di simpul selain s dan t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap aliran layak f, |f| = ∑<sub>u∈S,v∈T</sub> f(u,v) − ∑<sub>u∈T,v∈S</sub> f(u,v) ≤ ∑<sub>u∈S,v∈T</sub> f(u,v) ≤ ∑<sub>e∈δ<sup>+</sup>(S)</sub> c(e) = c(S,T). Jadi setiap potongan memberi batas atas bagi nilai aliran; jika suatu aliran mencapai kapasitas suatu potongan, aliran itu maksimum dan potongan itu minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan subbab D, ambil S = {s,a,b,c} dan T = {t}. Sisi yang melintasi dari S ke T hanya c→t, sehingga kapasitas potongan 3. Karena aliran bernilai 3 telah ditunjukkan, tidak ada aliran bernilai lebih dari 3 dan nilai maksimum tepat 3. Latihan: hitung kapasitas potongan dengan S = {s}.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membuktikan batas atas potongan dan kriteria kesamaan; pernyataan kesetaraan umum antara nilai aliran maksimum dan kapasitas potongan minimum merupakan Teorema Max-Flow Min-Cut.</p>
  <h4>Keterkaitan</h4><p>Batas potongan memberi sertifikat optimalitas bagi aliran dan menjadi inti hubungan aliran maksimum dengan potongan minimum. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas sisi dari T ke S ke dalam kapasitas potongan; definisi kapasitas potongan hanya menjumlahkan sisi berarah dari S ke T.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Potongan Jaringan (s,t)-Cut</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas partisi simpul yang memisahkan sumber dari sink, kapasitas potongan, hubungan nilai aliran dengan potongan, ketimpangan lemah, dan pencarian potongan berkapasitas kecil. Fokusnya bukan algoritma rute terpendek atau aliran biaya minimum.</p>
  <details>
  <summary><h3>A. Partisi (S,T) dengan s∈S dan t∈T</h3></summary>
  <p><strong>Catatan:</strong> Potongan (s,t) ditentukan oleh partisi himpunan simpul menjadi dua bagian yang menempatkan s dan t pada sisi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan notasi potongan (s,t) dan mengidentifikasi simpul pada masing-masing sisi partisi.</p>
  <h4>Poin bahasan</h4><p>Untuk jaringan berarah G=(V,E), potongan (s,t) adalah partisi (S,T) dengan S∪T=V, S∩T=∅, s∈S, dan t∈T. Simpul antara dapat ditempatkan pada S atau T selama syarat partisi terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi potongan ialah sisi yang satu ujungnya berada di S dan ujung lainnya di T. Arah sisi menentukan apakah sisi itu maju dari S ke T atau mundur dari T ke S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membentuk potongan, pilih S⊆V dengan s∈S dan t∉S, lalu tetapkan T=V∖S. Pemeriksaan partisi dilakukan dengan memastikan S∩T=∅ dan S∪T=V.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada V={s,a,b,c,t}, pilihan S={s,a,c} dan T={b,t} membentuk potongan (s,t), sebab gabungannya V, irisannya kosong, s∈S, dan t∈T. Latihan: tuliskan semua pilihan S yang memenuhi syarat untuk V={s,a,t}.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada partisi dan penempatan simpul; pencarian potongan minimum dibahas pada subbab E.</p>
  <h4>Keterkaitan</h4><p>Definisi jaringan aliran dan potongan menjadi dasar pernyataan teorema max-flow min-cut. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap S harus hanya berisi s atau mengizinkan s dan t berada pada bagian yang sama; keduanya bertentangan dengan definisi potongan (s,t).</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas Potongan c(S,T) Hanya Sisi Maju</h3></summary>
  <p><strong>Catatan:</strong> Kapasitas potongan menjumlahkan kapasitas sisi berarah dari S ke T, bukan sisi yang arahnya dari T ke S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas potongan dengan memperhatikan arah setiap sisi yang melintasi partisi.</p>
  <h4>Poin bahasan</h4><p>Sisi maju melintasi potongan bila pangkalnya berada di S dan ujungnya di T. Sisi dari T ke S tidak masuk ke jumlah kapasitas potongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kapasitas sisi c(e), kapasitas potongan didefinisikan c(S,T)=∑<sub>u∈S, v∈T, (u,v)∈E</sub> c(u,v). Jika tidak ada sisi maju, kapasitasnya 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan sisi (u,v) dengan u∈S dan v∈T, lalu jumlahkan c(u,v). Jangan menambahkan kapasitas sisi (v,u) yang arahnya dari T ke S.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil S={s,a}, T={b,t}, dengan sisi s→b berkapasitas 2, a→b berkapasitas 1, a→t berkapasitas 2, dan b→a berkapasitas 7. Maka c(S,T)=2+1+2=5; sisi b→a tidak dijumlahkan. Latihan: hitung kapasitas potongan yang sama jika kapasitas a→t diubah menjadi 4.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kapasitas sisi maju; aliran bersih yang memperhitungkan sisi mundur dibahas pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Kapasitas potongan adalah batas atas nilai aliran yang dapat melintasi pemisah sumber dan sink. Sumber: Cormen dkk. (2022), Ch. 24.3; Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan semua sisi yang melintasi partisi tanpa memeriksa arahnya akan menghasilkan nilai yang bukan kapasitas potongan.</p>
  </details>
  <details>
  <summary><h3>C. Aliran Bersih Melintasi Potongan f(S,T)=|f|</h3></summary>
  <p><strong>Catatan:</strong> Aliran bersih melintasi potongan adalah jumlah aliran dari S ke T dikurangi jumlah aliran dari T ke S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan aliran bersih yang melintasi suatu potongan dengan nilai aliran jaringan.</p>
  <h4>Poin bahasan</h4><p>Pada aliran yang memenuhi konservasi di setiap simpul selain s dan t, aliran bersih melintasi setiap potongan (s,t) sama dengan nilai aliran |f|.</p>
  <h4>Definisi &amp; notasi</h4><p>f(S,T)=∑<sub>u∈S,v∈T</sub> f(u,v)−∑<sub>u∈T,v∈S</sub> f(u,v), dengan penjumlahan hanya atas sisi yang ada. Nilai aliran |f| adalah aliran keluar dari s dikurangi aliran masuk ke s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan sisi potongan menurut arah, jumlahkan aliran sisi S→T, kurangi jumlah aliran sisi T→S, lalu gunakan konservasi aliran pada simpul antara untuk memperoleh f(S,T)=|f|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sisi s→a berkapasitas 3, s→b berkapasitas 2, a→b berkapasitas 1, a→t berkapasitas 2, dan b→t berkapasitas 3, tetapkan f(s,a)=2, f(s,b)=2, f(a,b)=0, f(a,t)=2, dan f(b,t)=2. Untuk S={s,a}, T={b,t}, aliran bersihnya ialah f(s,b)+f(a,b)+f(a,t)−f(b,a)=2+0+2−0=4, sama dengan |f|=4.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan ini berlaku untuk aliran yang memenuhi konservasi pada simpul selain sumber dan sink; subbab ini tidak membahas aliran biaya minimum.</p>
  <h4>Keterkaitan</h4><p>Identitas aliran bersih pada potongan digunakan untuk membuktikan ketimpangan lemah dan teorema max-flow min-cut. Sumber: Cormen dkk. (2022), Ch. 24.3; Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah aliran sisi maju dengan aliran bersih tanpa mengurangi aliran sisi mundur dapat memberi hasil keliru.</p>
  </details>
  <details>
  <summary><h3>D. Ketimpangan Lemah |f|≤c(S,T)</h3></summary>
  <p><strong>Catatan:</strong> Nilai setiap aliran layak tidak melebihi kapasitas potongan mana pun yang memisahkan sumber dan sink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan batas atas nilai aliran dari kapasitas potongan.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap aliran layak f dan setiap potongan (S,T), nilai aliran sama dengan aliran bersih pada potongan. Aliran pada sisi maju tidak melebihi kapasitasnya, sedangkan aliran pada sisi mundur tidak negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketimpangan lemah menyatakan |f|=f(S,T)≤c(S,T). Kapasitas sisi memenuhi 0≤f(e)≤c(e), sehingga jumlah aliran maju paling besar jumlah kapasitas sisi maju.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari f(S,T)=∑<sub>S→T</sub>f(e)−∑<sub>T→S</sub>f(e)≤∑<sub>S→T</sub>f(e)≤∑<sub>S→T</sub>c(e)=c(S,T), diperoleh |f|≤c(S,T).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam jaringan pada subbab C, potongan S={s,a}, T={b,t} berkapasitas 5, sedangkan aliran yang diberikan bernilai 4; ketimpangan 4≤5 terpenuhi. Latihan: gunakan potongan yang sama untuk membatasi nilai aliran maksimum.</p>
  <h4>Batas Cakupan</h4><p>Ketimpangan ini memberi batas atas, tetapi tidak dengan sendirinya membuktikan bahwa batas tersebut dapat dicapai; kesetaraan maksimum dibahas melalui teorema max-flow min-cut.</p>
  <h4>Keterkaitan</h4><p>Ketimpangan lemah merupakan satu arah dari hubungan antara nilai aliran maksimum dan kapasitas potongan minimum. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap potongan memiliki kapasitas yang sama dengan aliran maksimum; yang dijamin oleh ketimpangan lemah hanya |f|≤c(S,T).</p>
  </details>
  <details>
  <summary><h3>E. Mencari Potongan Berkapasitas Kecil pada Contoh 5–6 Simpul</h3></summary>
  <p><strong>Catatan:</strong> Pencarian potongan berkapasitas kecil dilakukan dengan menguji partisi yang menempatkan s dan t pada sisi berbeda serta menjumlahkan kapasitas sisi maju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih evaluasi kapasitas beberapa potongan dan mengenali nilai minimum pada jaringan kecil.</p>
  <h4>Poin bahasan</h4><p>Untuk jaringan dengan n simpul dan sumber serta sink tetap, terdapat 2<sup>n−2</sup> pilihan himpunan S yang memuat s tetapi tidak memuat t. Perhitungan tiap pilihan memakai arah sisi sesuai definisi kapasitas potongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Potongan minimum adalah potongan (S,T) dengan kapasitas terkecil di antara semua potongan (s,t). Notasi min c(S,T) merujuk pada minimum atas seluruh partisi yang memenuhi syarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk kandidat S dengan s∈S dan t∉S, tetapkan T=V∖S, hitung c(S,T) dari sisi maju, lalu bandingkan hasilnya. Untuk jaringan kecil, enumerasi semua kandidat memberikan pemeriksaan langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil V={s,a,b,c,t} dan sisi s→a berkapasitas 3, s→b berkapasitas 2, a→b berkapasitas 1, a→t berkapasitas 2, b→t berkapasitas 3, c→t berkapasitas 1; simpul c tidak memiliki sisi masuk atau sisi keluar lain. Potongan S={s,a,b,c}, T={t} berkapasitas 2+3+1=6. Potongan S={s,a,b}, T={c,t} berkapasitas 2+3=5. Potongan S={s}, T={a,b,c,t} berkapasitas 3+2=5. Potongan S={s,a}, T={b,c,t} berkapasitas 2+1+2=5. Potongan S={s,b}, T={a,c,t} berkapasitas 3+3=6. Jadi kapasitas minimum adalah 5; potongan S={s,a} mencapai nilai itu. Latihan: hitung kapasitas potongan S={s,a,b}, T={c,t} dan bandingkan dengan potongan minimum.</p>
  <h4>Batas Cakupan</h4><p>Contoh membahas pencarian potongan minimum pada jaringan kecil melalui enumerasi; algoritma umum pencarian aliran maksimum dan reduksi kecocokan bipartit ke aliran maksimum berada di luar subbab ini.</p>
  <h4>Keterkaitan</h4><p>Potongan minimum memberi sertifikat batas atas yang, pada jaringan aliran, sama dengan nilai aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.3; Hanzálek (2026), Network Flows, CTU Course KO Lecture Notes.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sisi c→t pada potongan yang menempatkan c di S, atau menghitung sisi yang arahnya dari T ke S sebagai kapasitas maju.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Jaringan Residu dan Sisi Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membentuk dan memeriksa jaringan residu dari suatu aliran. Jaringan residu merepresentasikan kapasitas yang masih dapat digunakan dan aliran yang dapat dibatalkan; pembahasan tidak mencakup optimasi biaya aliran.</p>
  <details>
  <summary><h3>A. Kapasitas Residu Maju</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kapasitas yang tersisa pada sisi berarah asli setelah sebagian kapasitas digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapasitas residu maju setiap sisi asli dan membedakannya dari kapasitas awal sisi.</p>
  <h4>Poin bahasan</h4><p>Untuk sisi asli (u,v), kapasitas c(u,v) dan aliran f(u,v) memenuhi 0 ≤ f(u,v) ≤ c(u,v). Sisa kapasitas yang dapat dipakai untuk menambah aliran pada arah yang sama adalah c(u,v) − f(u,v).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas residu maju sisi (u,v) didefinisikan sebagai c_f(u,v) = c(u,v) − f(u,v). Sisi itu muncul di G_f jika c_f(u,v) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sisi asli, kurangkan aliran saat ini dari kapasitasnya. Jika c(u,v) = 9 dan f(u,v) = 4, maka c_f(u,v) = 5. Jika f(u,v) = c(u,v), kapasitas residu majunya nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sisi dengan c(a,b) = 7 dan f(a,b) = 2, hitung kapasitas residu maju dan tentukan apakah sisi (a,b) masuk G_f. Hasilnya adalah 5, sehingga sisi tersebut masuk G_f.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas sisa kapasitas pada arah sisi asli, bukan sisi balik. Penentuan aliran maksimum dibahas pada bab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Kapasitas residu maju menjadi dasar pencarian jalur penambah pada algoritma aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas residu sama dengan kapasitas awal, atau menghitungnya sebagai f(u,v) − c(u,v), membalik urutan pengurangan yang benar.</p>
  </details>
  <details>
  <summary><h3>B. Sisi Balik untuk Membatalkan Aliran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah makna dan kapasitas residu sisi balik yang memungkinkan sebagian aliran sebelumnya dibatalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan sisi balik dalam G_f tanpa menganggapnya sebagai sisi asli yang kapasitas awalnya bertambah.</p>
  <h4>Poin bahasan</h4><p>Untuk aliran f(u,v) pada sisi asli (u,v), G_f memuat sisi balik (v,u) dengan kapasitas residu f(u,v), jika nilai itu positif. Mengalirkan δ pada sisi balik mengurangi aliran asli dari u ke v sebesar δ.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas residu balik yang berasal dari sisi asli (u,v) adalah f(u,v). Kapasitas ini berbeda dari kapasitas awal c(v,u), apabila sisi asli (v,u) juga ada; kontribusi residu tiap sisi asli dicatat secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f(u,v) = 3, sisi balik (v,u) memiliki kapasitas residu 3. Mengirim δ = 2 melalui sisi balik menghasilkan aliran baru f′(u,v) = f(u,v) − 2 = 1, dengan 0 ≤ δ ≤ f(u,v).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sisi asli (p,q) membawa aliran 5 dari kapasitas 8, maka sisi balik (q,p) berkapasitas residu 5. Pembatalan sebesar 2 menyisakan aliran 3 pada (p,q).</p>
  <h4>Batas Cakupan</h4><p>Sisi balik dibahas sebagai perangkat representasi perubahan aliran, bukan sebagai perubahan kapasitas jaringan asli.</p>
  <h4>Keterkaitan</h4><p>Sisi balik memungkinkan algoritma memperbaiki keputusan aliran terdahulu melalui jalur penambah. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kapasitas residu balik f(u,v) dengan kapasitas awal c(v,u), atau menambah aliran asli ketika menggunakan sisi balik.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Sisi Balik Wajib Ada</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peran sisi balik dalam menghindari keputusan aliran awal yang menghalangi solusi lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa jalur penambah dapat membatalkan sebagian aliran lama agar kapasitas dialihkan ke rute lain.</p>
  <h4>Poin bahasan</h4><p>Tanpa sisi balik, algoritma yang lebih dahulu mengirim aliran pada suatu sisi dapat kehilangan cara untuk mengoreksi pilihan tersebut. Sisi balik merepresentasikan pembatalan yang tetap menjaga konservasi aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur penambah adalah jalur dari s ke t pada G_f yang setiap sisinya memiliki kapasitas residu positif. Kapasitas penambahnya adalah nilai minimum kapasitas residu pada sisi-sisi jalur itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada jalur penambah, tambahkan δ pada sisi yang searah sisi asli dan kurangi δ pada aliran asli jika jalur menggunakan sisi balik. Pilih δ sebagai kapasitas residu minimum jalur agar tidak melampaui batas kapasitas atau membatalkan aliran melebihi nilainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil sisi berkapasitas 1: s→a, a→b, b→t, a→c, c→d, d→t, dan b→d. Jika lebih dahulu dikirim 1 unit pada jalur s→a→b→d→t, jalur s→a→c→d→b→t tidak tersedia. Sisi balik d→b berkapasitas residu 1 memungkinkan jalur kedua membatalkan aliran b→d dan menghasilkan aliran 2: satu unit pada s→a→b→t dan satu unit pada s→a→c→d→t.</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada koreksi aliran melalui sisi balik; pembuktian optimalitas aliran maksimum tidak diulang di sini.</p>
  <h4>Keterkaitan</h4><p>Keberadaan jalur penambah dalam jaringan residu mendasari Ford–Fulkerson dan teorema Max-Flow Min-Cut. Sumber: Cormen dkk. (2022), Ch. 24.1–24.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisi balik sebagai aliran fisik baru pada jaringan asli, atau mengira sisi balik mengizinkan pembatalan melebihi aliran yang sedang dibawa sisi asalnya.</p>
  </details>
  <details>
  <summary><h3>D. Menggambar G_f dari Tabel Aliran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun jaringan residu secara sistematis dari daftar sisi asli, kapasitas, dan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah tabel aliran menjadi himpunan sisi residu maju dan balik beserta kapasitasnya.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap sisi asli (u,v), periksa dua kontribusi: sisi maju dengan kapasitas c(u,v) − f(u,v), dan sisi balik dengan kapasitas f(u,v). Gambarkan hanya kontribusi yang positif serta pertahankan arah masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>G_f memuat simpul jaringan dan sisi-sisi dengan kapasitas residu positif. Jika terdapat sisi asli antiparalel, catat asal setiap kontribusi residu agar kapasitas dari sisi asli yang berbeda tidak tertukar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris (u,v,c,f), hitung r⁺ = c − f dan r⁻ = f. Tambahkan (u,v) berlabel r⁺ jika r⁺ &gt; 0, lalu tambahkan (v,u) berlabel r⁻ jika r⁻ &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel sisi (s,a,5,3) dan (a,t,4,4) menghasilkan kontribusi residu s→a berkapasitas 2, a→s berkapasitas 3, dan t→a berkapasitas 4. Sisi a→t tidak muncul karena kapasitas residunya nol.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini membangun G_f dari aliran yang telah diberikan; penentuan apakah aliran tersebut maksimum berada di luar fokus subbab.</p>
  <h4>Keterkaitan</h4><p>Representasi jaringan residu mengubah pemeriksaan kemungkinan penambahan aliran menjadi pencarian jalur berkapasitas positif. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menggambar sisi residu berkapasitas nol, menghilangkan sisi balik, atau mencampur kontribusi residu dari sisi asli antiparalel tanpa mencatat asalnya.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Konsistensi Total Residu Maju dan Balik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa aritmetika residu untuk satu sisi asli dan memahami syarat berlakunya identitas jumlah kapasitas residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa kapasitas residu maju dan balik untuk sisi asli yang sama konsisten dengan kapasitas dan alirannya.</p>
  <h4>Poin bahasan</h4><p>Untuk satu sisi asli (u,v), jumlah kapasitas residu maju dan kontribusi residu baliknya adalah (c(u,v) − f(u,v)) + f(u,v) = c(u,v). Identitas ini berlaku untuk pasangan kontribusi yang berasal dari sisi asli tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan r⁺ = c(u,v) − f(u,v) dan r⁻ = f(u,v), diperoleh r⁺ + r⁻ = c(u,v). Batas 0 ≤ f(u,v) ≤ c(u,v) memastikan r⁺ ≥ 0 dan r⁻ ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa r⁺ = c − f, r⁻ = f, r⁺ ≥ 0, r⁻ ≥ 0, dan r⁺ + r⁻ = c untuk setiap sisi asli secara terpisah. Jangan menerapkan jumlah tersebut pada gabungan beberapa sisi asli yang arah ujungnya sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c(u,v) = 10 dan f(u,v) = 6, residu maju 4 dan residu balik 6, sehingga jumlahnya 10. Jika tabel mencatat residu maju 5 dan residu balik 6, jumlah 11 tidak konsisten dengan kapasitas 10.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini menguji konsistensi kapasitas residu per sisi asli; ia tidak menggantikan pemeriksaan konservasi aliran pada simpul.</p>
  <h4>Keterkaitan</h4><p>Identitas residu per sisi mendukung pembaruan aliran saat jalur penambah digunakan. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan identitas r⁺ + r⁻ = c pada dua sisi asli antiparalel sekaligus, atau menganggap jumlah kapasitas seluruh sisi G_f sama dengan kapasitas satu sisi asli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Jalur Penambah Aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jalur dari sumber ke sink pada jaringan residu, kapasitas botol, pembaruan aliran pada sisi maju dan balik, kenaikan nilai aliran, serta dua putaran augmentasi. Pembahasan dibatasi pada mekanisme jalur penambah dalam algoritma aliran maksimum.</p>
  <details>
  <summary><h3>A. Definisi Jalur s→t di Jaringan Residu G<sub>f</sub></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan arti jalur penambah berdasarkan sisi yang masih memiliki kapasitas residu positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan suatu jalur dapat digunakan untuk menambah aliran dari sumber s ke sink t.</p>
  <h4>Poin bahasan</h4><p>Jaringan residu G<sub>f</sub> memuat sisi residu yang kapasitasnya positif. Jalur penambah adalah jalur berarah dari s ke t pada G<sub>f</sub>; setiap sisinya memungkinkan aliran ditambah atau dialihkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sisi asli berarah (u,v) berkapasitas c(u,v) dengan aliran f(u,v), kapasitas residu maju ialah c<sub>f</sub>(u,v)=c(u,v)−f(u,v), sedangkan kapasitas residu balik ialah c<sub>f</sub>(v,u)=f(u,v). Sisi residu dimasukkan ke G<sub>f</sub> jika kapasitas residunya positif. Jalur penambah P ialah urutan sisi residu berarah yang menghubungkan s ke t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun G<sub>f</sub> dari kapasitas residu, lalu telusuri jalur berarah dari s ke t. Jalur yang ditemukan hanya sah sebagai jalur penambah jika setiap sisi (u,v) pada jalur memenuhi c<sub>f</sub>(u,v)&gt;0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika c(s,a)=4, f(s,a)=1, c(a,t)=3, dan f(a,t)=1, maka kapasitas residu s→a adalah 3 dan a→t adalah 2. Jalur s→a→t merupakan jalur penambah. Periksa apakah jalur t→a dapat digunakan untuk menambah aliran dari s ke t.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemilihan jalur berdasarkan struktur data atau analisis kompleksitas pencarian; sisi paralel dan sisi berlawanan arah pada jaringan asli juga tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Konsep jaringan residu dan jalur penambah menjadi dasar pembuktian serta algoritma aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1; Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sisi asli dapat dipakai dalam jalur penambah tanpa memeriksa kapasitas residu; sisi residu dengan kapasitas nol tidak dapat dilalui.</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas Botol c<sub>f</sub>(P)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan jumlah maksimum aliran yang dapat dikirim sekaligus melalui satu jalur penambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas penambahan aliran pada jalur penambah tertentu.</p>
  <h4>Poin bahasan</h4><p>Kapasitas botol jalur ditentukan oleh sisi residu dengan kapasitas paling kecil. Sisi tersebut menjadi batas bagi penambahan pada seluruh jalur.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jalur penambah P, kapasitas botolnya didefinisikan sebagai c<sub>f</sub>(P)=min{c<sub>f</sub>(u,v) : (u,v) ∈ P}. Karena P merupakan jalur penambah, c<sub>f</sub>(P)&gt;0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kapasitas residu setiap sisi pada P, lalu ambil nilai minimum. Nilai minimum itulah jumlah yang dapat ditambahkan pada jalur tersebut tanpa melampaui kapasitas residu salah satu sisinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kapasitas residu sisi-sisi pada P adalah 5, 2, dan 4, maka c<sub>f</sub>(P)=min{5,2,4}=2. Tentukan kapasitas botol untuk jalur dengan kapasitas residu 3, 3, dan 7.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menentukan kapasitas botol untuk jalur yang telah diketahui; pemilihan jalur penambah dibahas dalam konteks prosedur algoritma aliran maksimum.</p>
  <h4>Keterkaitan</h4><p>Kapasitas botol menentukan besar augmentasi yang menjaga kendala kapasitas pada jaringan residu. Sumber: Cormen dkk. (2022), Ch. 24.1; Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jumlah kapasitas residu pada jalur sebagai kapasitas botol, padahal kapasitas botol adalah nilai minimum, bukan jumlah atau rata-rata.</p>
  </details>
  <details>
  <summary><h3>C. Pembaruan Aliran Maju dan Balik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan perubahan aliran ketika augmentasi menggunakan sisi maju atau sisi balik dalam jaringan residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui aliran secara sah sebesar kapasitas botol jalur penambah.</p>
  <h4>Poin bahasan</h4><p>Penggunaan sisi maju menaikkan aliran pada sisi asli. Penggunaan sisi balik mengurangi aliran pada sisi asli yang berlawanan arah, sehingga aliran sebelumnya dapat dialihkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan δ=c<sub>f</sub>(P). Untuk sisi residu maju (u,v) yang mewakili sisi asli, tetapkan f′(u,v)=f(u,v)+δ. Untuk sisi residu balik (v,u) yang mewakili sisi asli (u,v), tetapkan f′(u,v)=f(u,v)−δ. Sisi asli yang tidak terlibat pada P mempertahankan alirannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri P dan identifikasi tiap sisi sebagai maju atau balik terhadap sisi asli. Tambahkan δ pada sisi asli yang dilalui maju dan kurangi δ pada sisi asli yang dilalui balik. Karena δ tidak melebihi kapasitas residu tiap sisi, kendala kapasitas tetap terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f(u,v)=3 dan P menggunakan sisi residu balik v→u dengan kapasitas residu 3, maka augmentasi sebesar δ=2 menghasilkan f′(u,v)=1. Jika P menggunakan sisi residu maju x→y dengan f(x,y)=1 dan δ=2, maka f′(x,y)=3, selama kapasitas residunya sekurang-kurangnya 2.</p>
  <h4>Batas Cakupan</h4><p>Pembaruan dibahas untuk jaringan berarah tanpa pasangan sisi asli antiparalel yang dapat mengaburkan identifikasi sisi balik.</p>
  <h4>Keterkaitan</h4><p>Pembaruan maju dan balik mempertahankan kelayakan aliran serta memungkinkan algoritma membatalkan sebagian keputusan sebelumnya. Sumber: Cormen dkk. (2022), Ch. 24.1; Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan aliran pada sisi asli ketika jalur memakai sisi residu balik; tindakan yang benar adalah mengurangi aliran pada sisi asli berlawanan arah.</p>
  </details>
  <details>
  <summary><h3>D. Kenaikan Nilai Aliran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan augmentasi pada jalur penambah dengan perubahan nilai aliran dari sumber ke sink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai aliran setelah satu augmentasi pada jalur penambah.</p>
  <h4>Poin bahasan</h4><p>Setiap augmentasi sebesar δ mengirimkan tambahan δ dari s ke t. Perubahan aliran pada sisi balik hanya mengalihkan aliran di bagian dalam jaringan dan tidak mengubah besar kenaikan nilai aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai aliran |f| adalah total aliran keluar dari s dikurangi total aliran masuk ke s. Jika f′ diperoleh dengan mengaugmentasi f pada jalur penambah P sebesar δ=c<sub>f</sub>(P), maka |f′|=|f|+c<sub>f</sub>(P).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung δ sebagai kapasitas botol, perbarui aliran pada P, lalu hitung nilai baru dengan |f′|=|f|+δ. Kesamaan ini berlaku karena P menghubungkan s ke t dan pembaruan mempertahankan konservasi aliran pada simpul selain s dan t.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika |f|=5 dan c<sub>f</sub>(P)=3, maka |f′|=5+3=8. Tentukan nilai aliran setelah augmentasi berkapasitas 4 jika nilai awalnya 7.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kenaikan nilai pada satu augmentasi, bukan kondisi berhentinya algoritma atau sertifikat optimalitas melalui potongan.</p>
  <h4>Keterkaitan</h4><p>Kenaikan nilai aliran menjadi ukuran kemajuan setiap iterasi Ford–Fulkerson dan Edmonds–Karp. Sumber: Cormen dkk. (2022), Ch. 24.1–24.2; Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kenaikan sebagai jumlah kapasitas residu semua sisi pada P; kenaikan nilai aliran sama dengan kapasitas botol jalur.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Lengkap Dua Putaran Augmentasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri dua augmentasi pada jaringan berkapasitas bilangan bulat dan memeriksa nilai aliran setelah setiap putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pencarian jalur penambah, perhitungan kapasitas botol, pembaruan aliran, dan perhitungan nilai aliran secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Jaringan memiliki simpul s, a, b, t dan sisi berkapasitas c(s,a)=3, c(a,t)=2, c(s,b)=2, serta c(b,t)=2. Semua aliran mula-mula nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap putaran, P menyatakan jalur penambah, δ=c<sub>f</sub>(P), dan f′ menyatakan aliran setelah augmentasi. Nilai aliran awal ialah |f<sub>0</sub>|=0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putaran pertama: pilih P<sub>1</sub>=s→a→t. Kapasitas residunya 3 dan 2, sehingga δ<sub>1</sub>=2. Perbarui f(s,a)=2 dan f(a,t)=2; nilai aliran menjadi |f<sub>1</sub>|=0+2=2. Putaran kedua: pilih P<sub>2</sub>=s→b→t. Kapasitas residunya 2 dan 2, sehingga δ<sub>2</sub>=2. Perbarui f(s,b)=2 dan f(b,t)=2; nilai aliran menjadi |f<sub>2</sub>|=2+2=4. Setelah dua putaran, seluruh kapasitas s→b dan b→t terpakai, sedangkan kapasitas s→a yang tersisa tidak dapat mencapai t karena a→t telah penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa bahwa setiap sisi memenuhi 0≤f(e)≤c(e) dan bahwa konservasi berlaku pada a dan b. Hitung kapasitas potongan dengan sisi {s→a, s→b}; kapasitasnya 3+2=5, sehingga dua putaran ini belum membuktikan aliran maksimum bernilai 4.</p>
  <h4>Batas Cakupan</h4><p>Contoh berhenti setelah dua augmentasi dan tidak menyatakan bahwa aliran yang diperoleh sudah maksimum. Penentuan optimalitas melalui potongan dan Teorema Max-Flow Min-Cut berada di luar contoh ini.</p>
  <h4>Keterkaitan</h4><p>Contoh memperlihatkan iterasi augmentasi yang digunakan algoritma aliran maksimum; pemilihan jalur tertentu dapat memengaruhi urutan iterasi, tetapi setiap augmentasi sah menaikkan nilai aliran. Sumber: Cormen dkk. (2022), Ch. 24.1–24.2; Hanzálek (2026), Network Flows, CTU Course KO Lecture Notes.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa aliran bernilai 4 maksimum hanya karena dua jalur telah digunakan; sisa kapasitas s→a tidak dapat dimanfaatkan pada aliran saat ini, tetapi argumen optimalitas memerlukan analisis jaringan residu atau potongan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Metode Ford–Fulkerson</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode Ford–Fulkerson untuk mencari aliran maksimum melalui pemilihan jalur penambah pada jaringan residu. Terminasi dijamin untuk kapasitas bulat, tetapi banyaknya iterasi dapat bergantung pada besar nilai aliran; untuk kapasitas irasional, metode tanpa aturan pemilihan jalur yang menjamin kemajuan dapat tidak terminasi.</p>
  <details>
  <summary><h3>A. Kerangka Umum Ford–Fulkerson</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada inisialisasi aliran nol, pembentukan jaringan residu, dan pengulangan augmentasi hingga tidak ada jalur residu dari s ke t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur Ford–Fulkerson dan menghubungkan berhentinya pencarian jalur penambah dengan kondisi optimal aliran.</p>
  <h4>Poin bahasan</h4><p>Mulai dengan f(e)=0 untuk setiap sisi; cari jalur s–t pada G<sub>f</sub>; augmentasikan aliran sebesar kapasitas residu minimum pada jalur; perbarui G<sub>f</sub>; berhenti ketika tidak ada jalur tersebut. Sisi balik dalam jaringan residu memungkinkan pembatalan sebagian aliran terdahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sisi berarah e=(u,v), kapasitas residu maju adalah c<sub>f</sub>(u,v)=c(u,v)−f(u,v), sedangkan sisi balik memiliki kapasitas residu f(u,v). Jalur penambah P adalah jalur s–t dengan kapasitas residu positif pada setiap sisinya; nilai penambah δ=min<sub>e∈P</sub>c<sub>f</sub>(e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap sisi maju pada P, tambahkan δ pada aliran; untuk setiap sisi balik, kurangi δ pada aliran sisi asalnya. Nilai aliran bertambah δ. Jika tak ada jalur penambah, teorema Max-Flow Min-Cut menyatakan aliran saat itu maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur s→u→t dengan kapasitas residu masing-masing 7 dan 4, δ=4. Setelah augmentasi, kapasitas residu kedua sisi menjadi 3 dan 0, sehingga nilai aliran bertambah 4.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kerangka algoritma, bukan pilihan struktur data pencarian jalur atau algoritma Edmonds–Karp secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Jaringan residu dan augmentasi menjadi dasar pembuktian optimalitas serta analisis terminasi pada subbab berikutnya. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sisi balik dapat membuat aliran yang telah dipilih tampak tidak dapat diperbaiki; kapasitas residu sisi balik bukan kapasitas asli sisi tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Terminasi pada Kapasitas Bulat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jaminan terminasi Ford–Fulkerson ketika semua kapasitas sisi bernilai bulat tak negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap iterasi augmentasi menaikkan nilai aliran sedikitnya satu satuan dan bahwa proses tidak dapat berlanjut tanpa batas.</p>
  <h4>Poin bahasan</h4><p>Jika kapasitas awal bulat, kapasitas residu tetap bulat setelah setiap augmentasi. Karena jalur penambah memiliki kapasitas residu positif bulat pada setiap sisinya, nilai δ juga bilangan bulat positif. Nilai aliran dibatasi oleh jumlah kapasitas sisi yang keluar dari s.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan U=∑<sub>(s,v)∈E</sub>c(s,v). Setiap aliran layak memenuhi 0≤|f|≤U. Untuk kapasitas bulat, setiap augmentasi memenuhi δ≥1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesudah k augmentasi, |f|≥k karena nilai awalnya nol dan setiap kenaikan sedikitnya satu. Maka k≤|f*|≤U, sehingga Ford–Fulkerson berhenti setelah paling banyak |f*| augmentasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jumlah kapasitas sisi keluar dari s adalah 13 dan semua kapasitas bulat, nilai aliran maksimum paling besar 13; karena setiap augmentasi menaikkan nilainya sekurang-kurangnya 1, jumlah augmentasi paling banyak 13.</p>
  <h4>Batas Cakupan</h4><p>Jaminan ini mensyaratkan kapasitas bulat dan tidak menyatakan bahwa jumlah iterasi polinomial terhadap panjang representasi masukan.</p>
  <h4>Keterkaitan</h4><p>Argumen kenaikan integral membedakan terminasi dari efisiensi waktu, yang dibahas pada subbab C. Sumber: Cormen dkk. (2022), Ch. 24.2.</p>
  <h4>Kesalahan umum</h4><p>Terminasi pada kapasitas bulat tidak berarti algoritma berjalan dalam waktu polinomial terhadap ukuran masukan; U dapat sangat besar dibandingkan jumlah bit yang diperlukan untuk menuliskan kapasitas.</p>
  </details>
  <details>
  <summary><h3>C. Risiko Waktu Semu-Polinomial</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas waktu yang bergantung pada nilai numerik aliran maksimum, bukan hanya ukuran representasi jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa batas jumlah augmentasi Ford–Fulkerson pada kapasitas bulat bersifat semu-polinomial.</p>
  <h4>Poin bahasan</h4><p>Dengan implementasi pencarian jalur yang memerlukan O(|E|) waktu per iterasi, dan kapasitas bulat, jumlah iterasi paling banyak |f*|. Karena itu, batas waktunya O(|E|·|f*|). Nilai |f*| dapat tumbuh eksponensial terhadap banyaknya bit yang digunakan untuk menyandikan kapasitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma disebut semu-polinomial apabila batas waktunya polinomial terhadap nilai numerik parameter masukan, tetapi belum tentu polinomial terhadap panjang representasi biner masukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kapasitas maksimum memiliki B bit, nilainya dapat mencapai 2<sup>B</sup>−1. Maka O(|E|·|f*|) tidak memberi batas polinomial dalam |E| dan B saja. Edmonds–Karp menghindari ketergantungan ini dengan memilih jalur penambah terpendek menurut jumlah sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kapasitas 1.000 memerlukan 10 bit dalam representasi biner, sebab 2<sup>9</sup>≤1.000&lt;2<sup>10</sup>. Batas O(|E|·|f*|) dapat memuat faktor numerik sebesar 1.000 meskipun kapasitas tersebut hanya memerlukan 10 bit.</p>
  <h4>Batas Cakupan</h4><p>Analisis ini menggunakan pencarian jalur O(|E|) per iterasi dan kapasitas bulat; batas tersebut bukan klaim bahwa setiap pilihan jalur mencapai waktu terburuk.</p>
  <h4>Keterkaitan</h4><p>Perbedaan antara nilai kapasitas dan panjang encoding menjelaskan motivasi untuk aturan jalur yang memberi batas polinomial, seperti Edmonds–Karp. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyebut O(|E|·|f*|) polinomial hanya karena berbentuk perkalian mengabaikan bahwa |f*| adalah nilai numerik, bukan panjang representasi kapasitas.</p>
  </details>
  <details>
  <summary><h3>D. Ilustrasi Kapasitas Besar C=1.000</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada makna batas semu-polinomial melalui jaringan berkapasitas besar dan perbedaan antara batas terburuk dengan jumlah iterasi pada pilihan jalur tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan secara kuantitatif faktor |f*| pada batas O(|E|·|f*|) ketika skala kapasitas adalah C=1.000.</p>
  <h4>Poin bahasan</h4><p>Jika nilai aliran maksimum |f*|=1.000, maka batas jumlah augmentasi dari argumen integral adalah 1.000. Dengan pencarian jalur O(|E|), batas kerja keseluruhannya O(1.000|E|). Angka ini adalah batas atas, bukan jumlah iterasi yang pasti terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>C menyatakan skala kapasitas yang dipakai dalam ilustrasi; |f*| menyatakan nilai aliran maksimum. Keduanya tidak harus sama pada setiap jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jaringan dengan |f*|=C=1.000 dan kapasitas bulat, banyak augmentasi ≤1.000. Jika satu jalur penambah membawa 250 satuan, empat augmentasi dapat menyalurkan 1.000 satuan, asalkan sesudah tiap augmentasi masih tersedia jalur residu dengan kapasitas residu yang memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu jalur s→u→t dengan kapasitas kedua sisi 1.000, satu augmentasi membawa 1.000 satuan dan mencapai nilai maksimum. Bandingkan dengan batas umum 1.000 augmentasi: batas itu tidak menyatakan bahwa contoh ini memerlukan 1.000 iterasi.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi ini menjelaskan skala batas, bukan mengklaim adanya jaringan tetap tertentu yang memaksa tepat 1.000 augmentasi.</p>
  <h4>Keterkaitan</h4><p>Perbandingan antara batas umum dan eksekusi satu jalur menunjukkan bahwa kinerja Ford–Fulkerson bergantung pada pemilihan jalur penambah. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas C=1.000 otomatis memaksa 1.000 iterasi keliru; jumlah iterasi ditentukan oleh kapasitas residu pada jalur yang dipilih di setiap tahap.</p>
  </details>
  <details>
  <summary><h3>E. Batas Terminasi pada Kapasitas Irasional</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kegagalan jaminan terminasi Ford–Fulkerson apabila kapasitas irasional dan pemilihan jalur penambah tidak dibatasi oleh aturan khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa argumen terminasi untuk kapasitas bulat tidak dapat langsung diterapkan pada kapasitas irasional.</p>
  <h4>Poin bahasan</h4><p>Pada kapasitas irasional, kenaikan δ dapat berupa bilangan positif yang makin kecil. Nilai aliran dapat terus meningkat tanpa mencapai nilai maksimum dalam jumlah iterasi berhingga untuk suatu urutan pilihan jalur penambah. Kegagalan ini berkaitan dengan urutan augmentasi, bukan dengan ketiadaan aliran maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas irasional adalah kapasitas yang bukan bilangan rasional; contohnya √2. Tidak ada batas bawah positif seragam bagi semua kenaikan δ hanya dari syarat δ&gt;0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kapasitas bulat, δ≥1 memberi batas jumlah iterasi. Untuk kapasitas irasional, δ&gt;0 saja tidak menghasilkan batas hingga bagi banyaknya iterasi; karena itu, prosedur berhenti hanya jika akhirnya tidak ditemukan jalur penambah.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan kapasitas yang melibatkan √2 untuk menelaah asumsi pembuktian terminasi: identifikasi langkah yang bergantung pada δ≥1, lalu jelaskan mengapa langkah tersebut tidak berlaku ketika δ dapat berupa bilangan positif yang mendekati nol.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menyatakan batas umum metode tanpa aturan pemilihan jalur yang menjamin terminasi; konstruksi rinci urutan augmentasi irasional dan metode alternatif berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Kasus irasional menegaskan bahwa keberadaan aliran maksimum dan terminasi suatu prosedur pencarian jalur adalah dua persoalan berbeda. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa Ford–Fulkerson selalu terminasi karena nilai aliran dibatasi kapasitas adalah keliru: barisan nilai yang meningkat dan terbatas dapat memiliki limit tanpa pernah mencapainya dalam langkah berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Algoritma Edmonds–Karp</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Ford–Fulkerson dengan aturan pemilihan jalur penambah yang selalu memilih jalur residu dengan jumlah sisi minimum. Pembahasan mencakup BFS, monotonisitas jarak residu, batas iterasi dan kompleksitas, pelacakan BFS, serta perbandingan dengan Ford–Fulkerson umum.</p>
  <details>
  <summary><h3>A. Memilih Jalur Residu Terpendek dalam Jumlah Sisi via BFS</h3></summary>
  <p><strong>Catatan:</strong> Jalur terpendek di sini berarti jalur dengan jumlah sisi paling sedikit dalam graf residu, bukan jalur dengan jumlah bobot atau kapasitas paling kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara BFS memilih jalur penambah dari s ke t dalam jaringan residu G<sub>f</sub>.</p>
  <h4>Poin bahasan</h4><p>BFS menelusuri sisi residu berkapasitas positif, memberi label jarak dalam jumlah sisi dari s, dan menghentikan pencarian ketika t ditemukan. Jika G<sub>f</sub> memuat beberapa jalur terpendek, salah satunya dapat dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan residu G<sub>f</sub> memuat sisi residu dengan kapasitas positif. Jarak d<sub>f</sub>(s,v) adalah jumlah sisi minimum dari s ke v di G<sub>f</sub>; jarak tidak terdefinisi jika v tidak terjangkau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan BFS dari s dengan hanya mengikuti sisi (u,v) yang kapasitas residunya c<sub>f</sub>(u,v) &gt; 0. Jika t tercapai, telusuri induk BFS dari t ke s untuk memperoleh jalur P; kapasitas penambahnya Δ = min{c<sub>f</sub>(u,v) : (u,v) ∈ P}.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sisi residu positifnya s→a, s→b, a→t, dan b→t, BFS menemukan jalur dengan dua sisi, yaitu s→a→t atau s→b→t. Keduanya sama panjang; kapasitas menentukan Δ setelah salah satu jalur dipilih.</p>
  <h4>Batas Cakupan</h4><p>Fokusnya adalah pemilihan jalur penambah terpendek dalam jumlah sisi; pencarian jalur berbobot dan optimasi rute terpendek berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>BFS menjadi aturan pemilihan jalur yang membedakan Edmonds–Karp dari Ford–Fulkerson umum. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap “terpendek” berarti kapasitas terbesar atau biaya terkecil; Edmonds–Karp mengukur panjang jalur hanya dengan jumlah sisi.</p>
  </details>
  <details>
  <summary><h3>B. Monotonisitas Jarak d<sub>f</sub>(s,v) Selama Iterasi</h3></summary>
  <p><strong>Catatan:</strong> Jarak yang dimaksud adalah jarak BFS pada graf residu sebelum setiap augmentasi, bukan jarak pada graf asli atau besar aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sifat monotonisitas jarak yang mendasari batas jumlah iterasi Edmonds–Karp.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap simpul v yang terjangkau, jarak residunya tidak menurun setelah satu augmentasi: d<sub>f′</sub>(s,v) ≥ d<sub>f</sub>(s,v), selama jarak di kedua graf terdefinisi. Bukti memanfaatkan jalur BFS terpendek dan perubahan sisi residu setelah augmentasi.</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah aliran sebelum augmentasi, f′ aliran sesudahnya, dan d<sub>f</sub>(s,v) adalah jarak BFS dalam G<sub>f</sub>. Sisi kritis pada jalur penambah adalah sisi yang kapasitas residunya habis setelah augmentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika d<sub>f</sub>(s,v) terdefinisi, maka d<sub>f′</sub>(s,v) ≥ d<sub>f</sub>(s,v). Secara intuitif, augmentasi hanya menambah sisi balik residu sepanjang jalur terpilih; sisi balik tersebut tidak menciptakan jalur ke simpul dengan jarak lebih pendek daripada jarak BFS sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan sebelum augmentasi d<sub>f</sub>(s,a)=1 dan d<sub>f</sub>(s,t)=2. Setelah augmentasi, jika t masih terjangkau dan jarak barunya 3, jarak t tidak menurun; nilai 1 untuk a juga tidak boleh menjadi 0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan menitikberatkan sifat jarak pada iterasi Edmonds–Karp, bukan analisis semua sifat potensial atau metode aliran biaya minimum.</p>
  <h4>Keterkaitan</h4><p>Monotonisitas jarak membantu membatasi berapa kali suatu sisi dapat menjadi sisi kritis. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa jarak setiap simpul harus bertambah ketat pada setiap iterasi; sifat yang dijamin adalah tidak menurun, dan beberapa jarak dapat tetap.</p>
  </details>
  <details>
  <summary><h3>C. Batas O(|V||E|) Iterasi Augmentasi dan Kompleksitas O(|V||E|²)</h3></summary>
  <p><strong>Catatan:</strong> Batas ini berlaku untuk Edmonds–Karp pada jaringan berhingga dengan BFS sebagai pencari jalur residu terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas polinomial jumlah augmentasi dan waktu total Edmonds–Karp.</p>
  <h4>Poin bahasan</h4><p>Setiap augmentasi menghabiskan kapasitas residu pada sedikitnya satu sisi jalur, yaitu sisi kritis. Monotonisitas jarak membatasi frekuensi sisi terarah tertentu menjadi sisi kritis; akibatnya jumlah augmentasi O(|V||E|). Setiap BFS memerlukan O(|E|) waktu dengan representasi daftar ketetanggaan residu, sehingga totalnya O(|V||E|²).</p>
  <h4>Definisi &amp; notasi</h4><p>|V| dan |E| menyatakan jumlah simpul dan sisi jaringan. Sisi balik residu dihitung dalam representasi graf residu; jumlah sisi residu tetap O(|E|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah augmentasi = O(|V||E|); waktu per BFS = O(|E|); maka waktu total = O(|V||E|) × O(|E|) = O(|V||E|²). Batas ini tidak bergantung pada besar nilai kapasitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |V|=10 dan |E|=20, batas asimtotik jumlah augmentasi berbentuk O(200), sedangkan waktu total berbentuk O(4.000) operasi sisi; angka ini bukan hitungan eksak, melainkan evaluasi bentuk batas.</p>
  <h4>Batas Cakupan</h4><p>Analisis dibatasi pada kompleksitas asimtotik Edmonds–Karp; perbandingan dengan algoritma aliran maksimum lain yang lebih lanjut tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Batas augmentasi mengikuti argumen sisi kritis dan monotonisitas jarak, sedangkan faktor O(|E|) per iterasi berasal dari BFS. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan waktu total O(|V||E|) tanpa mengalikan biaya BFS per iterasi, atau menganggap batas Edmonds–Karp bergantung linear pada nilai kapasitas maksimum.</p>
  </details>
  <details>
  <summary><h3>D. Penelusuran Tabel BFS Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Contoh menelusuri BFS pada jaringan kapasitas hingga diperoleh aliran maksimum; panjang jalur ditentukan oleh jumlah sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pencatatan antrean BFS, jalur terpilih, kapasitas penambah, dan perubahan aliran.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap iterasi, catat simpul yang ditemukan, induk BFS, jalur dari s ke t, dan minimum kapasitas residu pada jalur. Setelah augmentasi, perbarui kapasitas maju dan sisi balik residu.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan jaringan dengan sisi s→a berkapasitas 3, s→b berkapasitas 2, a→b berkapasitas 1, a→t berkapasitas 2, dan b→t berkapasitas 3; semua sisi lain tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi 1: BFS menemukan s→a→t, Δ=min(3,2)=2; aliran bernilai 2. Iterasi 2: BFS menemukan s→b→t, Δ=min(2,3)=2; aliran bernilai 4. Iterasi 3: BFS menemukan s→a→b→t, Δ=min(1,1,1)=1; aliran bernilai 5. Setelah itu s tidak memiliki sisi residu positif menuju simpul yang dapat mencapai t, sehingga tidak ada jalur penambah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada iterasi 1, simpul a dan b ditemukan dari s; t ditemukan dari a pada lapisan berikutnya. Latihan: verifikasi bahwa kapasitas keluar s berjumlah 5 dan kapasitas masuk t berjumlah 5, sehingga nilai aliran 5 tidak dapat ditingkatkan.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menunjukkan penelusuran BFS dan augmentasi saja; pembuktian umum optimalitas aliran dicakup dalam pembahasan teorema max-flow min-cut.</p>
  <h4>Keterkaitan</h4><p>Contoh memperlihatkan BFS berulang pada jaringan residu, termasuk penggunaan kapasitas residu setelah setiap augmentasi. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Tidak memperbarui sisi balik residu, atau menghitung Δ dengan menjumlahkan kapasitas sisi pada jalur, bukan mengambil nilai minimum.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Praktis Ford–Fulkerson vs Edmonds–Karp</h3></summary>
  <p><strong>Catatan:</strong> Edmonds–Karp adalah implementasi Ford–Fulkerson yang menentukan jalur penambah secara khusus dengan BFS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketergantungan kinerja Ford–Fulkerson umum pada pilihan jalur dari jaminan polinomial Edmonds–Karp.</p>
  <h4>Poin bahasan</h4><p>Ford–Fulkerson dapat memakai berbagai aturan pencarian jalur penambah; pada kapasitas bilangan bulat positif, augmentasi dapat dilakukan dengan nilai aliran bulat dan algoritma berhenti. Edmonds–Karp selalu memilih jalur dengan jumlah sisi minimum dan memiliki batas waktu O(|V||E|²), tanpa ketergantungan pada besar kapasitas. Untuk kapasitas irasional, pilihan jalur Ford–Fulkerson umum dapat menyebabkan proses tidak berhenti, sedangkan batas Edmonds–Karp tetap berlaku.</p>
  <h4>Definisi &amp; notasi</h4><p>Ford–Fulkerson merujuk pada metode augmentasi jalur; Edmonds–Karp merujuk pada metode tersebut dengan BFS untuk memilih jalur terpendek dalam jumlah sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan ringkas: Ford–Fulkerson umum bergantung pada aturan pemilihan jalur dan, untuk kapasitas bulat, jumlah augmentasinya paling banyak terkait dengan nilai aliran maksimum; Edmonds–Karp memakai BFS tiap iterasi dan memiliki kompleksitas O(|V||E|²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan berkapasitas bulat, dua aturan pemilihan jalur Ford–Fulkerson dapat menghasilkan jumlah augmentasi berbeda, tetapi jika keduanya berhenti tanpa jalur penambah, aliran yang diperoleh maksimum. Latihan: jelaskan mengapa batas O(|V||E|²) memberi jaminan lebih kuat terhadap ukuran nilai kapasitas daripada batas yang bergantung pada |f<sup>*</sup>|.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada Ford–Fulkerson dan Edmonds–Karp; algoritma aliran maksimum lain serta aliran biaya minimum lanjut berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Edmonds–Karp menetapkan aturan BFS pada metode Ford–Fulkerson untuk memperoleh batas waktu polinomial. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Ford–Fulkerson selalu memiliki kompleksitas polinomial tanpa menyebut asumsi kapasitas dan aturan pemilihan jalur, atau menganggap Edmonds–Karp mengoptimalkan biaya jalur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Teorema Max-Flow Min-Cut</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesetaraan nilai aliran maksimum dan kapasitas potongan minimum, konstruksi potongan minimum dari jaringan residu, serta verifikasi dan interpretasi hasilnya. Pembahasan dibatasi pada jaringan berkapasitas; algoritma pencarian jalur penambah dibahas pada bab tersendiri.</p>
  <details>
  <summary><h3>A. Pernyataan Kesetaraan Tiga Kondisi Optimalitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah tiga karakterisasi ekuivalen bagi aliran maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan suatu aliran layak dinyatakan maksimum dan kapan suatu potongan layak dinyatakan minimum.</p>
  <h4>Poin bahasan</h4><p>Untuk aliran layak f pada jaringan berhingga dengan kapasitas taknegatif, kondisi berikut ekuivalen: (1) f merupakan aliran maksimum; (2) tidak ada jalur penambah dari s ke t di G_f; (3) terdapat potongan (S,T) dengan s ∈ S, t ∈ T, dan |f| = c(S,T). Jika kesamaan pada (3) berlaku, nilai aliran sama dengan kapasitas potongan, sehingga f maksimum dan potongan itu minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Potongan (S,T) mempartisi simpul, dengan s ∈ S dan t ∈ T. Kapasitasnya c(S,T) = ∑ c(u,v), dijumlahkan atas sisi berarah (u,v) dengan u ∈ S dan v ∈ T. Nilai aliran memenuhi |f| ≤ c(S,T) untuk setiap potongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji aliran layak terlebih dahulu; kemudian periksa apakah G_f memiliki jalur s-ke-t. Jika tidak ada, ambil S sebagai simpul yang terjangkau dari s di G_f dan T sebagai komplemennya. Apabila |f| = c(S,T), kedua objek optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika aliran layak bernilai 5 dan ditemukan potongan berkapasitas 5, maka aliran itu maksimum dan potongan itu minimum. Latihan: buktikan batas |f| ≤ c(S,T) dengan menjumlahkan konservasi aliran pada simpul-simpul di S.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menyatakan teorema dan kriteria optimalitas; analisis rinci konstruksi potongan residu dan contoh numerik diberikan pada subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Teorema ini menghubungkan optimasi aliran dengan sertifikat potongan dan ketiadaan jalur penambah. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kapasitas potongan dengan jumlah kapasitas semua sisi yang melintasi partisi tanpa arah; hanya sisi dari S ke T yang masuk dalam c(S,T).</p>
  </details>
  <details>
  <summary><h3>B. Bukti Konstruktif Potongan Minimum dari Simpul Terjangkau di G_f</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah pembentukan potongan dari himpunan simpul yang terjangkau pada jaringan residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun potongan minimum secara konstruktif ketika tidak terdapat jalur penambah.</p>
  <h4>Poin bahasan</h4><p>Misalkan f aliran layak dan tidak ada jalur s-ke-t di G_f. Definisikan S sebagai simpul yang dapat dicapai dari s melalui sisi residu berkapasitas positif, dan T = V \ S. Maka s ∈ S dan t ∈ T. Untuk setiap sisi asli (u,v) dengan u ∈ S dan v ∈ T, kapasitas residunya harus nol; karena itu f(u,v) = c(u,v). Untuk setiap sisi asli (v,u) dengan v ∈ T dan u ∈ S, harus berlaku f(v,u) = 0, sebab jika positif, sisi residu balik (u,v) akan memungkinkan v dijangkau dari u.</p>
  <h4>Definisi &amp; notasi</h4><p>G_f memuat sisi residu maju dengan kapasitas c(u,v) − f(u,v) dan sisi residu balik dengan kapasitas f(u,v), untuk sisi asli yang relevan. S ialah himpunan semua simpul yang terjangkau dari s menggunakan sisi residu positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan konservasi aliran, |f| = ∑<sub>u∈S,v∈T</sub> f(u,v) − ∑<sub>v∈T,u∈S</sub> f(v,u). Kondisi kejenuhan sisi maju dan aliran nol pada sisi balik memberi |f| = ∑<sub>u∈S,v∈T</sub> c(u,v) = c(S,T). Berdasarkan teorema, f maksimum dan (S,T) minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Telusuri G_f mulai dari s, tandai setiap simpul yang tercapai melalui kapasitas residu positif, lalu bentuk T sebagai komplemen. Verifikasi bahwa t tidak tercapai dan bahwa kapasitas potongan sama dengan nilai aliran.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ini mengasumsikan aliran layak dan tidak adanya jalur penambah; ia tidak menetapkan cara memilih jalur penambah selama proses optimasi.</p>
  <h4>Keterkaitan</h4><p>Konstruksi ini menghasilkan sertifikat optimalitas langsung dari jaringan residu. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simpul yang tidak terjangkau sebagai bukti cukup tanpa memastikan t tidak terjangkau dan tanpa memeriksa kejenuhan serta aliran nol pada sisi-sisi potongan.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Sisi Jenuh Maju dan Sisi Kosong Balik pada Potongan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah kondisi sisi pada batas potongan yang dibentuk dari simpul terjangkau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa secara eksplisit mengapa sisi dari S ke T jenuh dan sisi dari T ke S membawa aliran nol pada potongan residu yang optimal.</p>
  <h4>Poin bahasan</h4><p>Untuk sisi asli (u,v) dengan u ∈ S dan v ∈ T, jika c(u,v) − f(u,v) &gt; 0, v akan terjangkau dari u; kontradiksi. Jadi f(u,v) = c(u,v). Untuk sisi asli (v,u) dengan v ∈ T dan u ∈ S, jika f(v,u) &gt; 0, sisi residu balik dari u ke v berkapasitas positif; kontradiksi. Jadi f(v,u) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi jenuh berarti f(e) = c(e). Sisi kosong berarti f(e) = 0. Sisi residu balik untuk sisi asli (v,u) merepresentasikan kemungkinan mengurangi aliran pada (v,u), bukan sisi asli baru yang kapasitasnya dihitung dalam potongan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setiap sisi asli yang melintasi partisi: untuk arah S → T, uji c(e) − f(e) = 0; untuk arah T → S, uji f(e) = 0. Kemudian gunakan |f| = aliran bersih melintasi batas untuk memperoleh |f| = c(S,T).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sisi a → b berkapasitas 4, a ∈ S, b ∈ T, dan f(a,b) = 4, sisi itu jenuh dan residu majunya nol. Jika sisi d → c membawa aliran 0, d ∈ T, c ∈ S, sisi itu kosong dan residu balik c → d bernilai 0.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan berlaku untuk sisi asli yang melintasi potongan; sisi yang kedua ujungnya berada pada sisi partisi yang sama tidak menentukan kapasitas potongan.</p>
  <h4>Keterkaitan</h4><p>Kondisi sisi ini menjadi langkah kunci dalam bukti bahwa nilai aliran sama dengan kapasitas potongan yang dibentuk dari G_f. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisi residu balik sebagai kapasitas sisi asli dalam potongan, atau menyebut sisi T → S jenuh padahal syaratnya ialah alirannya nol.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi Leher Botol Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah makna kapasitas potongan minimum sebagai batas atas struktural bagi aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan potongan minimum sebagai kumpulan sisi yang secara bersama membatasi jumlah aliran dari sumber ke sink.</p>
  <h4>Poin bahasan</h4><p>Setiap unit aliran bersih dari S ke T harus melewati sisi yang berarah dari S ke T. Karena total kapasitas sisi-sisi tersebut adalah c(S,T), aliran apa pun tidak dapat bernilai melebihi c(S,T). Potongan minimum menunjukkan batas paling ketat di antara semua partisi yang memisahkan s dan t.</p>
  <h4>Definisi &amp; notasi</h4><p>Leher botol kapasitas adalah interpretasi dari potongan (S,T) dengan kapasitas minimum; istilah ini bukan sisi tunggal, melainkan dapat berupa beberapa sisi yang kapasitasnya dijumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk semua aliran layak f dan semua potongan (S,T), berlaku |f| ≤ c(S,T). Pada optimum, terdapat pasangan aliran dan potongan sehingga |f<sup>*</sup>| = c(S<sup>*</sup>,T<sup>*</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika potongan memuat tiga sisi keluar berkapasitas 2, 3, dan 4, kapasitas potongannya 9; tidak ada aliran layak bernilai lebih dari 9. Latihan: bandingkan kapasitas dua potongan berbeda dan tentukan batas atas yang lebih kuat.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi ini membahas kapasitas dan aliran maksimum, bukan optimasi biaya, rute terpendek, atau perancangan jaringan distribusi.</p>
  <h4>Keterkaitan</h4><p>Sudut pandang leher botol memberi makna operasional pada kesetaraan aliran maksimum dan potongan minimum. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kapasitas maksimum jaringan dari satu sisi berkapasitas kecil tanpa membuktikan bahwa sisi itu memotong semua jalur dari s ke t.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung 6 Simpul Penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah verifikasi lengkap aliran maksimum bernilai 5 dan potongan minimum berkapasitas 5 pada jaringan enam simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung aliran layak, membentuk potongan, serta memverifikasi kesetaraan nilai aliran dan kapasitas potongan.</p>
  <h4>Poin bahasan</h4><p>Gunakan simpul V = {s,a,b,c,d,t} dan sisi berkapasitas: s → a (3), s → b (2), a → c (2), a → d (1), b → c (1), b → d (1), c → t (3), dan d → t (2). Tetapkan aliran pada setiap sisi sama dengan kapasitasnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran tersebut memenuhi batas 0 ≤ f(e) ≤ c(e). Di a, aliran masuk 3 sama dengan aliran keluar 2 + 1; di b, 2 = 1 + 1; di c, 2 + 1 = 3; dan di d, 1 + 1 = 2. Nilai aliran |f| = 3 + 2 = 5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil S = {s,a,b} dan T = {c,d,t}. Sisi dari S ke T ialah a → c, a → d, b → c, dan b → d; kapasitasnya 2 + 1 + 1 + 1 = 5. Tidak ada sisi dari T ke S. Karena |f| = c(S,T) = 5, aliran ini maksimum dan potongan ini minimum. Pada G_f, s tidak dapat mencapai a atau b karena s → a dan s → b jenuh; maka simpul terjangkau dari s hanya s, dan t tidak terjangkau.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa bahwa sisi-sisi potongan semuanya jenuh dan semua simpul selain s tidak terjangkau dari s pada G_f. Latihan: gunakan potongan {s} dan {a,b,c,d,t}; kapasitasnya 3 + 2 = 5, sehingga potongan itu juga minimum.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini hanya memverifikasi satu jaringan berkapasitas dengan aliran integral; contoh ini tidak membahas biaya aliran atau optimasi rute.</p>
  <h4>Keterkaitan</h4><p>Perhitungan ini memperlihatkan sertifikat optimalitas melalui kesamaan nilai aliran dan kapasitas potongan. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas potongan S = {s,a,b} dengan memasukkan sisi c → t atau d → t; kedua sisi itu berada sepenuhnya di T dan tidak melintasi potongan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Teorema Integralitas dan Kapasitas Bulat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keberadaan aliran maksimum bulat ketika kapasitas bulat, alasan integralitas tetap terjaga selama augmentasi, dan hubungan ringkasnya dengan kapasitas rasional serta unimodularitas total.</p>
  <details>
  <summary><h3>A. Pernyataan teorema Dantzig–Fulkerson untuk kapasitas bulat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah hubungan antara kapasitas bulat dan keberadaan aliran maksimum bernilai bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan teorema integralitas untuk jaringan berhingga dengan kapasitas bulat tak-negatif.</p>
  <h4>Poin bahasan</h4><p>Jika semua kapasitas c(e) adalah bilangan bulat, terdapat aliran maksimum f yang memenuhi f(e) bilangan bulat untuk setiap busur e. Pernyataan ini menjamin keberadaan aliran maksimum bulat, bukan bahwa setiap aliran maksimum harus bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan berarah G = (V,E) memiliki sumber s, sink t, dan kapasitas c : E → ℤ≥0. Aliran f memenuhi 0 ≤ f(e) ≤ c(e) serta konservasi aliran pada setiap simpul selain s dan t. Nilai aliran ialah |f|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema integralitas menyatakan bahwa jika c(e) ∈ ℤ≥0 untuk semua e ∈ E, maka ada aliran maksimum f dengan f(e) ∈ ℤ untuk semua e ∈ E. Algoritma Ford–Fulkerson yang memulai dari aliran nol dan memilih jalur penambah dalam jaringan residu menghasilkan aliran bulat pada setiap iterasi, sehingga pada jaringan berkapasitas bulat berhenti dengan aliran maksimum bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jaringan dengan satu busur s → t berkapasitas 5, aliran maksimum bernilai 5 dan bulat. Latihan: buktikan bahwa pada jaringan dengan kapasitas bulat, setiap potongan (s,t) memiliki kapasitas bulat, lalu jelaskan mengapa hal itu tidak dengan sendirinya menyatakan bahwa setiap aliran maksimum bulat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menyatakan teorema untuk aliran maksimum; tidak mengembangkan teorema integralitas bagi masalah optimasi aliran biaya minimum.</p>
  <h4>Keterkaitan</h4><p>Teorema ini melengkapi Teorema Max-Flow Min-Cut dan mendasari reduksi kecocokan bipartit ke aliran maksimum. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6–7; Cormen dkk. (2022), Ch. 24.1–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teorema menyatakan bahwa semua aliran maksimum pasti bulat. Kesimpulan yang tepat adalah bahwa setidaknya ada satu aliran maksimum yang bulat ketika seluruh kapasitas bulat.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa kapasitas residu dan botol tetap bulat tiap iterasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah pelestarian nilai bulat dalam jaringan residu dan pembaruan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara induktif mengapa augmentasi dari aliran bulat pada kapasitas bulat tetap menghasilkan aliran bulat.</p>
  <h4>Poin bahasan</h4><p>Kapasitas residu busur maju adalah c(e) − f(e), sedangkan kapasitas residu busur balik adalah f(e). Jika c(e) dan f(e) bulat, kedua kapasitas residu tersebut bulat. Karena itu, bottleneck jalur penambah, yaitu minimum kapasitas residu pada jalur, juga bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk busur e = (u,v), kapasitas residu maju ialah c_f(u,v) = c(u,v) − f(u,v), dan kapasitas residu balik ialah c_f(v,u) = f(u,v), dengan representasi residu yang memperhitungkan busur paralel sesuai definisi jaringan. Jalur penambah P terdiri atas busur dengan kapasitas residu positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari f(e) = 0. Pada setiap iterasi, tetapkan Δ = min{c_f(e) : e ∈ P}. Jika semua kapasitas residu bulat, Δ bulat. Tambahkan Δ pada aliran untuk busur maju di P dan kurangi Δ untuk busur balik di P. Nilai aliran pada setiap busur tetap bulat dan memenuhi batas kapasitas; konservasi tetap berlaku karena perubahan pada simpul internal jalur saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiga kapasitas residu pada suatu jalur adalah 4, 2, dan 7, maka bottleneck Δ = 2. Latihan: untuk jalur yang menggunakan busur balik dengan aliran saat ini 3 dan busur maju dengan kapasitas residu 5, tentukan bottleneck dan jelaskan perubahan alirannya jika tidak ada busur lain pada jalur.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengasumsikan kapasitas bulat dan augmentasi dilakukan dengan bottleneck jalur; pemilihan jalur tidak mengubah argumen integralitas.</p>
  <h4>Keterkaitan</h4><p>Argumen ini merupakan dasar operasional bagi teorema integralitas dan berlaku pada Ford–Fulkerson maupun Edmonds–Karp. Sumber: Cormen dkk. (2022), Ch. 24.1–24.2; Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kapasitas residu busur balik dengan kapasitas awal busur maju. Kapasitas residu balik ditentukan oleh aliran yang dapat dibatalkan, yakni f(e).</p>
  </details>
  <details>
  <summary><h3>C. Makna fisik pada aliran unit diskret</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah penafsiran aliran bulat ketika unit aliran merepresentasikan benda atau layanan diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan integralitas matematis dengan interpretasi kapasitas sebagai jumlah unit yang dapat dialirkan.</p>
  <h4>Poin bahasan</h4><p>Jika kapasitas menyatakan jumlah unit identik, seperti kendaraan, paket, atau pasangan yang dialokasikan, aliran bulat memberikan jumlah unit pada setiap busur tanpa pecahan unit. Konservasi menyatakan bahwa pada simpul antara, jumlah unit masuk sama dengan jumlah unit keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk unit diskret, f(e) ∈ ℤ≥0 menyatakan banyaknya unit yang melewati busur e, dan c(e) ∈ ℤ≥0 menyatakan kapasitas maksimum dalam unit yang sama. Nilai aliran |f| menyatakan jumlah unit bersih yang dikirim dari s ke t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan kapasitas bulat dan aliran maksimum bulat, setiap busur membawa bilangan bulat unit. Syarat 0 ≤ f(e) ≤ c(e) membatasi pemakaian kapasitas, sedangkan ∑ f masuk = ∑ f keluar pada simpul selain s dan t menjaga keseimbangan unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu busur memiliki kapasitas 3 kendaraan, nilai aliran bulat yang mungkin ialah 0, 1, 2, atau 3 kendaraan. Latihan: jelaskan mengapa aliran 1,5 kendaraan tidak sesuai dengan model unit kendaraan, lalu sebutkan asumsi kapasitas yang diperlukan agar teorema integralitas berlaku.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi unit diskret tidak berlaku otomatis jika aliran mewakili besaran kontinu, seperti volume air yang diukur secara kontinu; dalam model tersebut nilai pecahan dapat bermakna.</p>
  <h4>Keterkaitan</h4><p>Penafsiran unit diskret menjelaskan kegunaan teorema integralitas pada reduksi kecocokan bipartit, dengan kapasitas satu pada busur yang mewakili pemilihan. Sumber: Cormen dkk. (2022), Ch. 25.1; Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa semua aliran fisik harus bulat. Integralitas bergantung pada model dan kapasitas bulat; besaran kontinu tidak harus berupa unit diskret.</p>
  </details>
  <details>
  <summary><h3>D. Kasus kapasitas pecahan yang tetap berhenti dengan rasional</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah jaminan berhenti pada kapasitas rasional dan batasnya ketika kapasitas irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kapasitas rasional dapat menghasilkan proses augmentasi yang berhenti, meskipun nilai alirannya tidak harus bulat.</p>
  <h4>Poin bahasan</h4><p>Jika semua kapasitas rasional, ada penyebut bersama positif D sehingga D c(e) merupakan bilangan bulat untuk setiap busur. Mengalikan seluruh kapasitas dan aliran dengan D mengubah masalah menjadi jaringan berkapasitas bulat. Ford–Fulkerson dengan augmentasi bottleneck lalu berhenti dalam sejumlah langkah berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas rasional memenuhi c(e) ∈ ℚ≥0. Penyebut bersama D dipilih agar D c(e) ∈ ℤ≥0 untuk semua e. Dalam skala asli, setiap kenaikan aliran hasil augmentasi sekurang-kurangnya 1/D, sedangkan nilai aliran dibatasi oleh jumlah kapasitas yang meninggalkan s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skalakan c′(e) = D c(e) dan f′(e) = D f(e). Kapasitas c′ bulat, sehingga Ford–Fulkerson dengan bottleneck berhenti pada aliran maksimum; dengan membagi kembali nilai aliran oleh D, diperoleh aliran maksimum rasional pada jaringan semula. Argumen ini tidak memberi jaminan yang sama untuk kapasitas irasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu busur s → t berkapasitas 3/2, penyebut bersama D = 2 menghasilkan kapasitas terskala 3. Algoritma mengirim 3 unit terskala lalu berhenti; aliran pada skala asli bernilai 3/2. Latihan: skalakan kapasitas 1/2 dan 3/4 menggunakan penyebut bersama terkecil.</p>
  <h4>Batas Cakupan</h4><p>Jaminan berhenti dinyatakan untuk kapasitas rasional dan pemilihan jalur penambah dengan augmentasi bottleneck. Subbab ini tidak menyatakan bahwa Ford–Fulkerson selalu berhenti pada kapasitas irasional.</p>
  <h4>Keterkaitan</h4><p>Skala bersama mengubah argumen integralitas menjadi jaminan berhenti bagi kapasitas rasional; Edmonds–Karp memiliki jaminan waktu polinomial yang terpisah dari pilihan penyebut tersebut. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3; Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa kapasitas pecahan menyebabkan algoritma tidak berhenti. Kapasitas rasional dapat diskalakan menjadi kapasitas bulat; isu berhenti yang lebih rumit muncul pada kemungkinan kapasitas irasional.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan ringkas dengan unimodularitas total</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah penjelasan struktural ringkas tentang integralitas melalui matriks insidensi jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan sifat integralitas aliran dengan struktur matriks kendala, tanpa mengembangkan teori optimasi linear secara luas.</p>
  <h4>Poin bahasan</h4><p>Matriks insidensi berarah suatu graf adalah unimodular total: setiap submatriks persegi memiliki determinan 0, 1, atau −1. Untuk kendala aliran dengan ruas kanan bulat, sifat ini mendukung keberadaan solusi titik ekstrem yang bulat, apabila himpunan layak tak-kosong dan terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks A disebut unimodular total jika determinan setiap submatriks persegi A′ memenuhi det(A′) ∈ {−1, 0, 1}. Kendala konservasi aliran ditulis A f = b, dengan b berupa vektor ruas kanan yang ditentukan oleh nilai aliran pada sumber dan sink; batas kapasitas ditulis 0 ≤ f ≤ c.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika A adalah matriks insidensi berarah, ruas kanan dan batas variabel bulat, kendala aliran menghasilkan solusi titik ekstrem bulat pada poliedron layak yang terbatas. Karena fungsi objektif nilai aliran linear, solusi maksimum dapat dipilih pada titik ekstrem; hal ini memberi sudut pandang matriks terhadap integralitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan satu busur s → t dengan kapasitas 4, kendala 0 ≤ f ≤ 4 dan f ∈ ℝ memiliki titik ekstrem 0 dan 4, keduanya bulat. Latihan: jelaskan peran ruas kanan bulat dan batas kapasitas bulat dalam kesimpulan integralitas titik ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memberi kaitan konseptual untuk matriks insidensi jaringan; bukti umum unimodularitas total dan penerapannya pada masalah optimasi lain berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Unimodularitas total memberi penjelasan aljabar bagi integralitas yang juga diperoleh melalui augmentasi jalur penambah. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6–7; Hanzálek (2026), Network Flows, CTU Course KO Lecture Notes.</p>
  <h4>Kesalahan umum</h4><p>Menganggap matriks kendala apa pun otomatis unimodular total. Kesimpulan integralitas memerlukan struktur matriks yang sesuai serta ruas kanan dan batas yang bulat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Reduksi Kecocokan Bipartit ke Aliran Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mereduksi pencarian kecocokan bipartit maksimum menjadi aliran maksimum, lalu menggunakan potongan minimum untuk menurunkan Teorema Hall dan Teorema König. Pembahasan dibatasi pada reduksi dan konsekuensi teorema tersebut, bukan kajian kecocokan bipartit sebagai topik tersendiri.</p>
  <details>
  <summary><h3>A. Menambah sumber super s dan sink super t berkapasitas 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membangun jaringan berkapasitas satu dari graf bipartit tak berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan konstruksi jaringan yang nilai aliran maksimumnya sama dengan ukuran kecocokan maksimum pada graf bipartit.</p>
  <h4>Poin bahasan</h4><p>Misalkan G=(X∪Y,E) graf bipartit. Tambahkan sumber super s dan sink super t. Untuk setiap x∈X tambahkan busur s→x berkapasitas 1; untuk setiap sisi {x,y}∈E, dengan x∈X dan y∈Y, arahkan menjadi busur x→y berkapasitas 1; untuk setiap y∈Y tambahkan busur y→t berkapasitas 1. Semua kapasitas bernilai nonnegatif dan seluruh busur berkapasitas satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan hasil konstruksi ditulis N=(V,A,c), dengan V={s,t}∪X∪Y. Kapasitas busur a ditulis c(a)=1. Kecocokan M⊆E adalah himpunan sisi yang tidak memiliki titik ujung bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun tiga jenis busur: s→x, x→y, dan y→t. Jumlah busur keluar s adalah |X|, jumlah busur masuk t adalah |Y|, dan setiap sisi bipartit menghasilkan tepat satu busur berarah dari X ke Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X={x₁,x₂}, Y={y₁,y₂} dan E={{x₁,y₁},{x₂,y₁},{x₂,y₂}}, jaringan memiliki busur s→x₁, s→x₂, x₁→y₁, x₂→y₁, x₂→y₂, y₁→t, dan y₂→t; kapasitas masing-masing busur adalah 1. Periksa bahwa setiap lintasan s–t melewati tepat satu busur yang mewakili sisi E.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ini hanya membahas kecocokan bipartit tak berbobot dengan kapasitas satu. Kecocokan berbobot, kapasitas titik lebih dari satu, dan aliran biaya minimum berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Konstruksi ini menerapkan pemodelan aliran berkapasitas pada masalah kombinatorial. Sumber: Cormen dkk. (2022), Ch. 24.1–24.2; Ahuja dkk. (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Jangan menambahkan busur balik y→x untuk sisi bipartit, sebab hal itu mengubah jaringan berarah yang digunakan dalam reduksi. Jangan pula memberi kapasitas lebih dari 1 pada busur s→x atau y→t, karena setiap titik hanya boleh terlibat dalam satu pasangan.</p>
  </details>
  <details>
  <summary><h3>B. Arah sisi A→B dan bukti korespondensi |f|=|M|</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membuktikan bahwa aliran integral dan kecocokan saling mengodekan dengan nilai atau ukuran yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kesetaraan nilai aliran maksimum dan kardinalitas kecocokan maksimum.</p>
  <h4>Poin bahasan</h4><p>Aliran pada jaringan memenuhi batas kapasitas dan konservasi di setiap titik selain s dan t. Teorema integralitas menjamin adanya aliran maksimum integral karena semua kapasitas integral. Dengan kapasitas satu, nilai aliran pada setiap busur adalah 0 atau 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai aliran |f| adalah total aliran keluar s. Untuk aliran f integral, definisikan M_f={{x,y}∈E : f(x→y)=1}. Untuk kecocokan M, aliran f_M mengirim satu unit melalui lintasan s→x→y→t bagi setiap {x,y}∈M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika f integral, konservasi dan kapasitas satu pada s→x memastikan paling banyak satu busur x→y menerima aliran satu untuk setiap x. Kapasitas satu pada y→t memastikan paling banyak satu busur x→y menuju setiap y. Maka M_f adalah kecocokan dan |M_f|=|f|. Sebaliknya, untuk setiap M, aliran f_M yang bernilai satu pada busur lintasan pasangan dan nol pada busur lain memenuhi kapasitas serta konservasi, sehingga |f_M|=|M|. Dengan demikian, nilai aliran maksimum sama dengan ukuran kecocokan maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf Subbab A, pasangan M={{x₁,y₁},{x₂,y₂}} menghasilkan aliran satu pada s→x₁→y₁→t dan s→x₂→y₂→t, sehingga |f|=2=|M|. Verifikasi konservasi di x₁, x₂, y₁, dan y₂.</p>
  <h4>Batas Cakupan</h4><p>Korespondensi langsung ini memakai aliran integral. Untuk aliran pecahan, busur x→y yang beraliran positif belum tentu membentuk kecocokan; teorema integralitas diperlukan untuk menjamin solusi integral.</p>
  <h4>Keterkaitan</h4><p>Bukti ini menggabungkan reduksi kecocokan dengan teorema integralitas aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3; Ahuja dkk. (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa sembarang aliran maksimum pecahan langsung menentukan kecocokan. Pastikan penggunaan teorema integralitas, dan jangan menghitung setiap lintasan s–t seolah-olah bebas memakai titik yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan kembali Teorema Hall dari Max-Flow Min-Cut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan syarat Hall untuk adanya kecocokan yang menjenuhkan seluruh himpunan X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa |N(U)|≥|U| untuk setiap U⊆X ekuivalen dengan adanya kecocokan yang menjenuhkan X.</p>
  <h4>Poin bahasan</h4><p>Untuk U⊆X, N(U)={y∈Y : terdapat x∈U dengan {x,y}∈E}. Kecocokan yang menjenuhkan X berarti setiap x∈X dipasangkan dengan titik Y yang berbeda. Jika kecocokan demikian ada, maka setiap himpunan U memerlukan sedikitnya |U| tetangga berbeda, sehingga |N(U)|≥|U|.</p>
  <h4>Definisi &amp; notasi</h4><p>Potongan (s,t) adalah partisi (S,T) dengan s∈S dan t∈T; kapasitasnya c(S,T) adalah jumlah kapasitas busur dari S ke T. Untuk U⊆X dan V⊆Y, ambil S={s}∪U∪V. Kapasitas potongan ini adalah |X\\U|+e(U,Y\\V)+|V|, dengan e(U,Y\\V) jumlah sisi dari U ke Y\\V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Menurut Max-Flow Min-Cut dan korespondensi Subbab B, kecocokan menjenuhkan X ada tepat ketika setiap potongan memiliki kapasitas sekurang-kurangnya |X|. Jika ada U dengan |N(U)|&lt;|U|, ambil V=N(U); maka e(U,Y\\V)=0 dan kapasitas potongan adalah |X|−|U|+|N(U)|&lt;|X|, sehingga kecocokan yang menjenuhkan X tidak ada. Sebaliknya, jika setiap U⊆X memenuhi |N(U)|≥|U|, untuk potongan yang ditentukan oleh U,V, berlaku |N(U)|≤|V|+e(U,Y\\V), sebab setiap tetangga U berada di V atau terhubung oleh sisi yang dihitung dalam e. Maka kapasitas potongan sekurang-kurangnya |X|−|U|+|N(U)|≥|X|. Semua potongan memenuhi batas itu, sehingga aliran maksimum bernilai |X| dan terdapat kecocokan yang menjenuhkan X.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X={x₁,x₂} dan Y={y₁,y₂}, dengan sisi {{x₁,y₁},{x₂,y₁},{x₂,y₂}}, setiap U⊆X memenuhi |N(U)|≥|U|. Khususnya, N({x₁})={y₁}, N({x₂})={y₁,y₂}, dan N(X)={y₁,y₂}; kecocokan {{x₁,y₁},{x₂,y₂}} menjenuhkan X.</p>
  <h4>Batas Cakupan</h4><p>Teorema Hall di sini digunakan hanya untuk keberadaan kecocokan yang menjenuhkan X pada graf bipartit hingga. Pembahasan umum tentang algoritma dan struktur kecocokan bipartit berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Penurunan menggunakan rumus kapasitas potongan dan Teorema Max-Flow Min-Cut pada jaringan hasil reduksi. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3; Ahuja dkk. (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Jangan menguji syarat Hall hanya untuk U=X; syarat harus berlaku untuk setiap U⊆X. Jangan pula mengabaikan sisi dari U ke Y\\V ketika menghitung kapasitas potongan.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan kembali Teorema König dari potongan minimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan potongan minimum untuk membangun penutup titik minimum dan membuktikan kesamaan ukurannya dengan kecocokan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pada graf bipartit, ukuran kecocokan maksimum sama dengan ukuran penutup titik minimum.</p>
  <h4>Poin bahasan</h4><p>Penutup titik adalah himpunan titik yang menyentuh setiap sisi. Setiap penutup titik memiliki ukuran sekurang-kurangnya ukuran setiap kecocokan, sebab sisi-sisi dalam kecocokan tidak berbagi titik dan masing-masing memerlukan titik penutup yang berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil potongan minimum (S,T) jaringan reduksi, dengan s∈S dan t∈T. Definisikan U=S∩X dan V=S∩Y. Karena potongan minimum dapat dipilih sebagai potongan dari titik-titik yang terjangkau dari s pada jaringan residu aliran maksimum, tidak ada busur x→y dari U ke Y\\V yang melintasi potongan: busur tersebut berkapasitas satu dan akan meninggalkan sisi residu dari S ke T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun C=(X\\U)∪V. Setiap sisi memiliki ujung di C: jika ujung x berada di X\\U, sisi itu tertutup; jika x∈U, ketiadaan busur dari U ke Y\\V yang melintasi potongan mengharuskan ujung y berada di V. Karena tidak ada busur bipartit yang melintasi potongan, kapasitas potongan adalah |X\\U|+|V|=|C|. Teorema Max-Flow Min-Cut dan Subbab B memberi |C|=|M_max|. Bersama batas bawah bahwa setiap penutup titik berukuran sekurang-kurangnya |M_max|, diperoleh kesamaan ukuran penutup titik minimum dan kecocokan maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf di Subbab C, kecocokan maksimum berukuran 2. Himpunan C={y₁,y₂} menutup ketiga sisi dan berukuran 2; tidak ada penutup berukuran 1 karena sisi {x₁,y₁} dan {x₂,y₂} tidak berbagi titik.</p>
  <h4>Batas Cakupan</h4><p>Penurunan ini berlaku untuk graf bipartit dan jaringan unit yang dibangun pada Subbab A. Kesamaan tersebut tidak dinyatakan untuk graf umum yang tidak bipartit.</p>
  <h4>Keterkaitan</h4><p>Hasil ini merupakan konsekuensi kombinatorial Teorema Max-Flow Min-Cut pada jaringan reduksi kecocokan. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3; Ahuja dkk. (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengambil C=U∪V; himpunan itu belum tentu menutup sisi dari X\\U ke Y\\V. Penutup yang digunakan adalah (X\\U)∪V, dengan U dan V diambil dari sisi sumber potongan minimum.</p>
  </details>
  <details>
  <summary><h3>E. Batas kapan kembali ke Buku 30</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas editorial antara reduksi ke aliran dan kajian kecocokan bipartit sebagai pokok bahasan mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembahasan tetap berfokus pada aliran maksimum dan tidak menggandakan cakupan Buku 30.</p>
  <h4>Poin bahasan</h4><p>Bab ini mencakup konstruksi jaringan, kesetaraan nilai aliran dan ukuran kecocokan, penurunan Teorema Hall dan Teorema König, serta implikasi integralitas. Pembahasan berhenti setelah kecocokan maksimum dipahami sebagai keluaran aliran maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 30 merujuk pada pembahasan kecocokan bipartit murni, termasuk teori dan algoritma yang tidak diperlukan untuk menjelaskan reduksi aliran dalam bab ini. Notasi X,Y,E,M dan jaringan s–t tetap digunakan hanya untuk menjelaskan korespondensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan apakah suatu persoalan termasuk bab ini, periksa apakah sasaran utamanya adalah memodelkan kecocokan sebagai aliran, membuktikan |f_max|=|M_max|, atau menggunakan potongan minimum untuk memperoleh konsekuensi yang telah dibahas. Jika sasaran utamanya adalah teori kecocokan atau algoritma kecocokan sebagai topik mandiri, alihkan pembahasan ke Buku 30.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan yang sesuai: dari graf bipartit yang diberikan, bangun jaringan berkapasitas satu dan gunakan nilai aliran maksimum untuk menyimpulkan ukuran kecocokan maksimum. Latihan yang tidak dibahas di sini: menyajikan survei algoritma kecocokan sebagai tujuan utama tanpa menggunakan reduksi aliran.</p>
  <h4>Batas Cakupan</h4><p>Masalah kecocokan bipartit murni milik Buku 30. Optimasi rute terpendek milik Buku 27. Teori jaringan dan aliran biaya minimum lanjut berada pada cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Pembatasan ini menjaga reduksi sebagai penerapan teorema aliran maksimum, bukan pengganti kajian kecocokan bipartit. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3; Ahuja dkk. (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Jangan memperluas bab ini menjadi katalog algoritma kecocokan, masalah rute terpendek, atau optimasi aliran biaya minimum. Kaitkan kembali setiap hasil kecocokan dengan jaringan dan teorema aliran yang mendasarinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kapasitas Simpul dan Jaringan Multi-Sumber</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transformasi kapasitas simpul menjadi kapasitas sisi, pemodelan banyak sumber dan tujuan dengan simpul super, batas cakupan aliran berbatas bawah, serta satu contoh aliran maksimum yang dihitung lengkap.</p>
  <details>
  <summary><h3>A. Memecah Simpul Berkapasitas menjadi u_in → u_out</h3></summary>
  <p><strong>Catatan:</strong> Kapasitas pada simpul internal direpresentasikan sebagai kapasitas sisi yang menghubungkan salinan masuk dan keluar simpul tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara mengubah jaringan dengan batas kapasitas pada simpul menjadi jaringan yang hanya membatasi aliran melalui sisi.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap simpul internal u berkapasitas b(u), ganti u dengan u_in dan u_out, lalu tambahkan sisi u_in → u_out berkapasitas b(u). Sisi yang semula masuk ke u diarahkan ke u_in, sedangkan sisi yang semula keluar dari u berawal di u_out. Simpul sumber dan sink tidak dipecah kecuali batas kapasitasnya memang perlu dimodelkan.</p>
  <h4>Definisi &amp; notasi</h4><p>b(u) adalah batas maksimum aliran yang boleh melewati simpul u. Sisi u_in → u_out menjadi satu-satunya jalur melintasi simpul hasil pemecahan, sehingga total aliran yang melaluinya tidak melebihi b(u).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kendala 0 ≤ f(u_in,u_out) ≤ b(u). Untuk setiap sisi asal (x,u), gunakan (x,u_in); untuk setiap sisi asal (u,y), gunakan (u_out,y). Kapasitas sisi-sisi pengganti tetap sama dengan kapasitas sisi asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika b(u)=4 dan dua sisi masuk membawa aliran 2 dan 1, sementara sisi keluar membawa aliran 3, konservasi di u dipenuhi dan kapasitas simpul tidak terlampaui: 2+1=3≤4. Latihan: ubah simpul v berkapasitas 5 dengan dua sisi masuk dan tiga sisi keluar menggunakan aturan pemecahan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup transformasi kapasitas simpul menjadi kapasitas sisi, bukan optimasi kapasitas simpul dengan biaya atau kendala tambahan.</p>
  <h4>Keterkaitan</h4><p>Transformasi ini memungkinkan algoritma aliran maksimum standar menangani batas pada simpul. Sumber: Ahuja, Magnanti, &amp; Orlin (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sisi masuk dan keluar ke salinan yang keliru dapat melewati batas b(u). Sisi u_in → u_out harus menjadi satu-satunya penghubung dari sisi masuk menuju sisi keluar.</p>
  </details>
  <details>
  <summary><h3>B. Menambah Sumber Super S* untuk Banyak Sumber</h3></summary>
  <p><strong>Catatan:</strong> Beberapa simpul sumber dapat dimodelkan sebagai satu sumber melalui penambahan simpul super dan sisi berkapasitas tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persoalan dengan banyak sumber menjadi persoalan aliran maksimum dengan satu sumber.</p>
  <h4>Poin bahasan</h4><p>Tambahkan simpul baru S* dan sisi S* → s_i untuk setiap sumber s_i. Kapasitas sisi baru menentukan batas pasokan dari sumber tersebut; jika tidak ada batas pasokan khusus, kapasitas dapat dipilih cukup besar, misalnya jumlah kapasitas sisi yang keluar dari s_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan sumber asalnya s_1,…,s_k. Setelah transformasi, S* menjadi sumber tunggal dan sisi S* → s_i mengatur aliran yang dapat disuntikkan ke jaringan melalui s_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan 0 ≤ f(S*,s_i) ≤ a_i, dengan a_i batas pasokan sumber s_i. Nilai aliran dari S* sama dengan ∑ᵢ f(S*,s_i); konservasi berlaku pada setiap s_i yang bukan sink.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua sumber dengan batas pasokan 3 dan 5 dimodelkan oleh sisi S* → s_1 berkapasitas 3 dan S* → s_2 berkapasitas 5. Total aliran yang dapat disalurkan dari S* paling banyak 8. Latihan: tentukan kapasitas sisi super-sumber jika tiga sumber memiliki batas pasokan 2, 4, dan 7.</p>
  <h4>Batas Cakupan</h4><p>Transformasi ini menggabungkan sumber dengan batas pasokan eksplisit; pembahasan tidak mencakup penjadwalan pasokan menurut waktu.</p>
  <h4>Keterkaitan</h4><p>Penambahan sumber super mengubah jaringan multi-sumber menjadi bentuk sumber tunggal yang dapat diproses dengan algoritma aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3.</p>
  <h4>Kesalahan umum</h4><p>Memberi kapasitas tak terbatas pada sisi S* → s_i ketika sumber memiliki batas pasokan dapat menghasilkan nilai aliran yang tidak mungkin dicapai secara fisik.</p>
  </details>
  <details>
  <summary><h3>C. Menambah Sink Super T* untuk Banyak Tujuan</h3></summary>
  <p><strong>Catatan:</strong> Beberapa simpul tujuan dapat digabungkan menjadi satu sink melalui sisi dari setiap tujuan menuju simpul super.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan transformasi jaringan dengan banyak tujuan agar dapat dianalisis sebagai aliran menuju satu sink.</p>
  <h4>Poin bahasan</h4><p>Tambahkan simpul baru T* dan sisi t_j → T* untuk setiap tujuan t_j. Kapasitas sisi tersebut menyatakan batas penerimaan tujuan; tanpa batas khusus, kapasitasnya dapat ditetapkan sekurang-kurangnya sebesar jumlah kapasitas sisi yang masuk ke t_j.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tujuan t_1,…,t_m, simpul T* menjadi sink tunggal. Sisi t_j → T* memastikan aliran yang dihitung sebagai aliran akhir benar-benar masuk ke salah satu tujuan yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan 0 ≤ f(t_j,T*) ≤ d_j, dengan d_j batas penerimaan tujuan t_j. Nilai aliran ke T* adalah ∑ⱼ f(t_j,T*).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua tujuan dengan batas penerimaan 4 dan 6 dihubungkan ke T* melalui sisi berkapasitas 4 dan 6. Jumlah aliran yang diterima kedua tujuan tidak dapat melebihi 10. Latihan: buat transformasi untuk tiga tujuan dengan batas penerimaan masing-masing 3, 5, dan 8.</p>
  <h4>Batas Cakupan</h4><p>Transformasi dibatasi pada banyak tujuan dengan batas penerimaan tetap, bukan pemilihan tujuan berdasarkan biaya atau preferensi.</p>
  <h4>Keterkaitan</h4><p>Simpul super-sink memungkinkan algoritma aliran maksimum menangani beberapa tujuan tanpa mengubah konservasi aliran pada simpul jaringan asal. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sisi super-sink ke simpul yang bukan tujuan dapat membuat aliran dihitung sebagai terkirim meskipun belum mencapai tujuan yang sah.</p>
  </details>
  <details>
  <summary><h3>D. Batas Bawah Aliran sebagai Batas Cakupan</h3></summary>
  <p><strong>Catatan:</strong> Aliran dengan batas bawah pada sisi diakui sebagai variasi model, tetapi algoritma transformasinya tidak menjadi fokus bab ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan model kapasitas standar dari model yang mewajibkan aliran minimum pada sisi.</p>
  <h4>Poin bahasan</h4><p>Pada model standar, setiap sisi e memiliki batas bawah nol dan kapasitas atas c(e). Model berbatas bawah menetapkan l(e) ≤ f(e) ≤ c(e), dengan 0 ≤ l(e) ≤ c(e); batas bawah dapat mewakili kebutuhan minimum pengiriman.</p>
  <h4>Definisi &amp; notasi</h4><p>l(e) adalah batas bawah aliran pada sisi e, sedangkan c(e) adalah kapasitas atas. Konservasi tetap berlaku pada simpul selain sumber dan sink, sehingga batas bawah dapat memengaruhi kelayakan seluruh jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model standar memenuhi 0 ≤ f(e) ≤ c(e). Model berbatas bawah memenuhi l(e) ≤ f(e) ≤ c(e) untuk semua e; pemeriksaan kelayakan dan transformasi untuk menyelesaikan model tersebut berada di luar prosedur utama bab ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika l(e)=2 dan c(e)=5, nilai f(e)=1 tidak layak, sedangkan f(e)=2 dan f(e)=5 memenuhi batas sisi. Latihan: tentukan apakah f(e)=4 layak untuk l(e)=3 dan c(e)=4.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak mengembangkan reduksi, prosedur kelayakan, atau algoritma aliran dengan batas bawah; fokusnya adalah aliran maksimum dengan batas bawah nol.</p>
  <h4>Keterkaitan</h4><p>Aliran berbatas bawah merupakan perluasan model aliran jaringan yang memerlukan penanganan kendala kelayakan tambahan. Sumber: Ahuja, Magnanti, &amp; Orlin (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas atas saja cukup untuk menjamin kelayakan model berbatas bawah mengabaikan syarat l(e) ≤ f(e) pada setiap sisi.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Terhitung 2 Sumber 2 Sink</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini menghitung nilai aliran maksimum dengan satu sumber super dan satu sink super, termasuk batas pasokan dan penerimaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa secara numerik cara menggabungkan dua sumber dan dua tujuan serta membuktikan nilai aliran maksimum pada jaringan kecil.</p>
  <h4>Poin bahasan</h4><p>Gunakan sumber s_1,s_2 dan tujuan t_1,t_2. Kapasitas sisi internal adalah c(s_1,t_1)=2, c(s_1,t_2)=1, c(s_2,t_1)=1, dan c(s_2,t_2)=2. Batas pasokan masing-masing sumber adalah 3, sedangkan batas penerimaan masing-masing tujuan adalah 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahkan sisi S* → s_1 dan S* → s_2, masing-masing berkapasitas 3, serta sisi t_1 → T* dan t_2 → T*, masing-masing berkapasitas 2. Nilai aliran yang dicari adalah |f| dari S* ke T*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alirkan 1 unit pada s_1 → t_1, 1 unit pada s_1 → t_2, 1 unit pada s_2 → t_1, dan 1 unit pada s_2 → t_2. Aliran ini memenuhi kapasitas setiap sisi, menggunakan 2 unit dari tiap sumber, dan mengirim 2 unit ke tiap tujuan, sehingga |f|=4. Karena kapasitas total sisi masuk T* adalah 2+2=4, setiap aliran memenuhi |f|≤4; maka nilai maksimum tepat 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran pada empat sisi internal berturut-turut adalah (1,1,1,1), sehingga konservasi berlaku di s_1, s_2, t_1, dan t_2 setelah sisi super diperhitungkan. Latihan: jika kapasitas t_2 → T* diturunkan menjadi 1, buktikan bahwa nilai aliran maksimum menjadi paling banyak 3.</p>
  <h4>Batas Cakupan</h4><p>Contoh hanya memakai kapasitas sisi dan batas pasokan serta penerimaan; tidak mencakup biaya aliran, kapasitas yang berubah terhadap waktu, atau aliran berbatas bawah.</p>
  <h4>Keterkaitan</h4><p>Contoh memperlihatkan reduksi multi-sumber dan multi-tujuan ke aliran maksimum satu sumber-satu sink serta penggunaan batas potongan untuk sertifikat optimalitas. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa total kapasitas sumber sebesar 6 menjamin aliran bernilai 6 mengabaikan batas penerimaan tujuan yang totalnya hanya 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan Umum Aliran Jaringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit syarat kelayakan aliran, kapasitas potongan, jaringan residu, dan kriteria optimalitas; pembahasan dibatasi pada kesalahan yang dapat mengubah nilai atau kesimpulan aliran maksimum.</p>
  <details>
  <summary><h3>A. Lupa Syarat Konservasi di Simpul Antara</h3></summary>
  <p><strong>Catatan:</strong> Aliran pada setiap simpul selain sumber dan sink harus memenuhi konservasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan aliran dengan membedakan simpul sumber, sink, dan simpul antara.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap simpul antara v, jumlah aliran masuk harus sama dengan jumlah aliran keluar. Memenuhi batas kapasitas pada setiap sisi saja belum cukup untuk menjadikan suatu penugasan sebagai aliran yang layak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sisi berarah e, f(e) menyatakan aliran dan c(e) kapasitasnya. Syarat kapasitas ialah 0 ≤ f(e) ≤ c(e); untuk v ≠ s,t, konservasi ialah ∑<sub>e masuk v</sub> f(e) = ∑<sub>e keluar v</sub> f(e).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap simpul antara dengan menghitung total masuk dan total keluar secara terpisah. Aliran bernilai |f| = ∑<sub>e keluar s</sub> f(e) − ∑<sub>e masuk s</sub> f(e), dan konservasi mengharuskan nilai bersih yang sama pada sink dengan tanda berlawanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan s→a→t dengan kapasitas kedua sisi 2, penetapan f(s,a)=2 dan f(a,t)=1 memenuhi batas kapasitas, tetapi bukan aliran layak karena di a terdapat 2 unit masuk dan 1 unit keluar. Perbaiki penetapan itu atau jelaskan mengapa tidak ada aliran layak dengan nilai 2 pada dua sisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konservasi aliran biasa; keseimbangan suplai dan permintaan pada simpul selain s dan t tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan konservasi merupakan bagian dari definisi aliran dan menjadi dasar perhitungan nilainya. Sumber: Cormen dkk. (2022), Ch. 24.1; Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan aliran layak hanya karena setiap f(e) berada di antara 0 dan c(e), tanpa memeriksa keseimbangan pada simpul antara.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Sisi Balik dalam Kapasitas Potongan c(S,T)</h3></summary>
  <p><strong>Catatan:</strong> Kapasitas potongan dihitung dari sisi jaringan asli yang berarah dari S ke T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah sisi yang arahnya dari T ke S ikut dijumlahkan sebagai kapasitas potongan.</p>
  <h4>Poin bahasan</h4><p>Untuk potongan (S,T), dengan s ∈ S dan t ∈ T, kapasitas potongan ialah jumlah kapasitas sisi asli yang pangkalnya di S dan ujungnya di T. Sisi asli berarah dari T ke S tidak termasuk dalam jumlah itu.</p>
  <h4>Definisi &amp; notasi</h4><p>c(S,T) = ∑<sub>u∈S, v∈T</sub> c(u,v), dengan penjumlahan hanya atas sisi berarah asli u→v yang ada di jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan sisi asli satu per satu; masukkan sisi hanya jika pangkalnya berada di S dan ujungnya di T, lalu jumlahkan kapasitasnya. Jangan mengganti arah sisi berdasarkan posisi simpul pada gambar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika S={s}, T={t}, c(s,t)=3, dan c(t,s)=7, maka c(S,T)=3, bukan 10: sisi t→s berarah dari T ke S. Tentukan c(S,T) bila juga terdapat sisi asli s→t kedua dengan kapasitas 2.</p>
  <h4>Batas Cakupan</h4><p>Potongan dibahas untuk jaringan berarah dan kapasitas sisi asli; kapasitas residu tidak digunakan sebagai pengganti kapasitas potongan.</p>
  <h4>Keterkaitan</h4><p>Definisi potongan berarah diperlukan untuk menyatakan batas atas nilai aliran dan Teorema Max-Flow Min-Cut. Sumber: Cormen dkk. (2022), Ch. 24.2; Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan semua sisi yang menghubungkan kedua himpunan tanpa memperhatikan arah, atau memasukkan sisi T→S ke dalam c(S,T).</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan Sisi Balik saat Mencari Jalur Residu</h3></summary>
  <p><strong>Catatan:</strong> Sisi balik residu memungkinkan sebagian aliran yang telah dikirim dibatalkan dan dialihkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapasitas residu sisi maju dan sisi balik saat mencari jalur penambah.</p>
  <h4>Poin bahasan</h4><p>Untuk sisi asli u→v berkapasitas c(u,v) dengan aliran f(u,v), kapasitas residu maju ialah c(u,v)−f(u,v), sedangkan sisi balik residu v→u memiliki kapasitas f(u,v). Sisi balik residu bukan berarti kapasitas sisi asli v→u bertambah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan residu G<sub>f</sub> memuat gerakan yang masih dapat dilakukan: menambah aliran pada sisi maju atau mengurangi aliran pada sisi balik. Jalur penambah adalah jalur s-ke-t dengan kapasitas residu positif pada setiap sisinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jalur penambah P, δ = min{c<sub>f</sub>(u,v): (u,v) ∈ P}. Tambahkan δ pada sisi maju dan kurangi δ pada aliran sisi asli yang diwakili sisi balik; perbarui jaringan residu setelahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f(s,a)=1 dan c(s,a)=1, sisi maju s→a memiliki kapasitas residu 0, tetapi sisi balik a→s memiliki kapasitas residu 1. Mengapa sisi a→s dapat dipakai untuk membatalkan satu unit pada s→a tanpa melanggar batas aliran?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mencakup pembaruan aliran dan pencarian jalur pada jaringan residu, bukan aliran biaya minimum.</p>
  <h4>Keterkaitan</h4><p>Sisi balik residu memungkinkan algoritma memperbaiki pilihan aliran sebelumnya dan menjadi inti argumen jalur penambah. Sumber: Cormen dkk. (2022), Ch. 24.1–24.2; Hanzálek (2026), Network Flows, lecture notes.</p>
  <h4>Kesalahan umum</h4><p>Menghapus sisi balik dari G<sub>f</sub> atau memperlakukannya sebagai sisi asli berkapasitas baru, sehingga pembatalan aliran terdahulu tidak tercermin dengan benar.</p>
  </details>
  <details>
  <summary><h3>D. Menganggap Aliran Maksimal Lokal Pasti Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Tidak adanya langkah lanjutan pada pilihan lokal tertentu tidak membuktikan bahwa nilai aliran sudah maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan aliran layak yang tidak diperbaiki oleh pilihan lokal dari aliran maksimum global.</p>
  <h4>Poin bahasan</h4><p>Aliran maksimum adalah aliran layak dengan nilai terbesar di antara semua aliran layak. Kriteria optimalitas yang relevan ialah tidak adanya jalur penambah dari s ke t dalam G<sub>f</sub>, bukan sekadar tidak adanya pilihan pada jalur atau sisi yang sedang diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran f disebut maksimum jika tidak ada aliran layak g dengan |g| &gt; |f|. Teorema Max-Flow Min-Cut menyatakan nilai aliran maksimum sama dengan kapasitas minimum potongan (s,t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah setiap pembaruan, bangun G<sub>f</sub> dan cari seluruh kemungkinan jalur s-ke-t berkapasitas residu positif. Jika ditemukan jalur, aliran dapat ditambah; jika tidak ditemukan, aliran saat itu maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil sisi s→a, a→t, s→b, dan b→t, masing-masing berkapasitas 1. Aliran f(s,a)=f(a,t)=1 dengan aliran pada dua sisi melalui b bernilai 0 adalah layak dan menjenuhkan jalur s→a→t, tetapi nilainya 1; jalur residu s→b→t masih ada, sehingga nilai dapat dinaikkan menjadi 2.</p>
  <h4>Batas Cakupan</h4><p>Optimalitas dibuktikan melalui jalur residu dan potongan; optimasi rute terpendek tidak termasuk pembahasan.</p>
  <h4>Keterkaitan</h4><p>Kriteria tidak adanya jalur penambah menghubungkan algoritma aliran maksimum dengan Teorema Max-Flow Min-Cut. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3; Ahuja dkk. (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu jalur yang jenuh, atau kegagalan menemukan jalur dengan aturan pencarian yang terlalu terbatas, sebagai bukti bahwa tidak ada jalur penambah di seluruh jaringan residu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Mandiri 5 Langkah</h3></summary>
  <p><strong>Catatan:</strong> Lima pemeriksaan ini merangkum audit kelayakan, kapasitas potongan, jaringan residu, dan klaim maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan urutan pemeriksaan yang dapat diterapkan sebelum menyatakan suatu aliran layak atau maksimum.</p>
  <h4>Poin bahasan</h4><p>Periksa arah sisi, batas kapasitas, konservasi simpul antara, definisi kapasitas potongan, serta keberadaan jalur penambah dalam G<sub>f</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan f(e) untuk aliran, c(e) untuk kapasitas, G<sub>f</sub> untuk jaringan residu, dan c(S,T) untuk kapasitas potongan berarah dari S ke T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: pastikan setiap sisi ditulis dengan arah yang benar. Langkah 2: uji 0 ≤ f(e) ≤ c(e) untuk semua sisi. Langkah 3: uji ∑<sub>e masuk v</sub> f(e)=∑<sub>e keluar v</sub> f(e) untuk setiap v ≠ s,t. Langkah 4: hitung c(S,T) hanya dari sisi asli S→T. Langkah 5: cari jalur s-ke-t berkapasitas residu positif; jika tidak ada, aliran maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan s→a→t dengan kapasitas masing-masing 2 dan aliran 1 pada kedua sisi, pemeriksaan kapasitas dan konservasi lulus; jalur residu s→a→t masih memiliki kapasitas 1, sehingga langkah 5 menyatakan aliran belum maksimum. Terapkan kelima langkah pada jaringan kecil pilihan Anda dan tunjukkan hasil tiap pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini mengaudit aliran maksimum dalam jaringan berkapasitas; analisis kompleksitas algoritma dan optimasi aliran biaya minimum berada di luar fokus subbab.</p>
  <h4>Keterkaitan</h4><p>Urutan audit menggabungkan definisi aliran, jaringan residu, dan kriteria berhenti Ford–Fulkerson maupun Edmonds–Karp. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3; Ahuja dkk. (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Melewati salah satu pemeriksaan, terutama menguji kapasitas tanpa konservasi atau menyatakan maksimum tanpa memastikan bahwa G<sub>f</sub> tidak memiliki jalur penambah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Terpadu Aliran, Residu, dan Potongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pemodelan aliran, pembaruan jaringan residu, identifikasi potongan minimum, verifikasi hasil, dan perbandingan strategi pemilihan jalur penambah. Latihan dibatasi pada aliran maksimum; optimasi rute terpendek dan aliran biaya minimum tidak dibahas.</p>
  <details>
  <summary><h3>A. Latihan jaringan kecil 4–5 simpul</h3></summary>
  <p><strong>Catatan:</strong> Gunakan jaringan berarah dengan simpul V = {s, a, b, t} dan sisi berkapasitas c(s,a) = 3, c(s,b) = 2, c(a,b) = 1, c(a,t) = 2, dan c(b,t) = 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aliran layak, nilai aliran maksimum, dan jaringan residu setelah aliran maksimum tercapai.</p>
  <h4>Poin bahasan</h4><p>Periksa batas kapasitas dan konservasi di a serta b; hitung nilai aliran pada s; lalu identifikasi jalur penambah sebelum dan sesudah pembaruan residu.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran f memenuhi 0 ≤ f(u,v) ≤ c(u,v) untuk setiap sisi dan jumlah aliran masuk sama dengan jumlah aliran keluar pada setiap simpul selain s dan t. Nilai aliran ialah |f| = ∑<sub>v</sub> f(s,v) − ∑<sub>v</sub> f(v,s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari aliran nol. Untuk setiap jalur penambah P dalam G<sub>f</sub>, tambahkan δ = min{c<sub>f</sub>(e) : e ∈ P} pada sisi maju dan kurangi δ pada sisi balik. Salah satu hasil maksimum ialah f(s,a) = 3, f(s,b) = 2, f(a,b) = 1, f(a,t) = 2, dan f(b,t) = 3; nilai alirannya 5. Potongan S = {s,a}, T = {b,t} berkapasitas c(S,T) = c(s,b) + c(a,b) + c(a,t) = 2 + 1 + 2 = 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi konservasi di a: 3 = 1 + 2; di b: 2 + 1 = 3. Tunjukkan bahwa tidak ada jalur residu dari s ke t setelah aliran tersebut, dan cocokkan nilai aliran dengan kapasitas potongan yang ditemukan.</p>
  <h4>Batas Cakupan</h4><p>Latihan hanya membahas aliran maksimum pada jaringan kecil; tidak mencakup pencarian rute terpendek maupun biaya pada sisi.</p>
  <h4>Keterkaitan</h4><p>Latihan menerapkan definisi aliran, jaringan residu, jalur penambah, dan hubungan aliran maksimum dengan potongan minimum. Sumber: Cormen dkk. (2022), Ch. 24.1–24.2.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas sisi yang masuk ke t tanpa memeriksa apakah aliran dapat mencapai sisi tersebut; mengabaikan konservasi di simpul antara; atau menyebut aliran bernilai 5 maksimum tanpa sertifikat potongan berkapasitas 5.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menengah 6 simpul dengan sisi balik wajib</h3></summary>
  <p><strong>Catatan:</strong> Gunakan V = {s, a, b, c, d, t} dengan sisi s→a, s→b, a→c, a→d, b→c, c→t, dan d→t, masing-masing berkapasitas 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa sisi balik pada jaringan residu dapat diperlukan untuk menemukan aliran maksimum, sekalipun sisi balik itu bukan sisi asli jaringan.</p>
  <h4>Poin bahasan</h4><p>Telusuri urutan penambahan yang mula-mula mengirim aliran melalui a→c, kemudian menggunakan sisi residu balik c→a untuk mengalihkan aliran ke a→d.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sisi asli u→v membawa aliran f(u,v), jaringan residu memuat kapasitas maju c<sub>f</sub>(u,v) = c(u,v) − f(u,v) dan kapasitas balik c<sub>f</sub>(v,u) = f(u,v). Sisi balik memungkinkan pembatalan sebagian aliran sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penambahan pertama memakai jalur s→a→c→t dengan δ = 1. Penambahan kedua memakai jalur residu s→b→c→a→d→t dengan δ = 1; langkah c→a membatalkan aliran 1 pada a→c. Aliran akhir bernilai 2: f(s,a) = f(s,b) = f(a,d) = f(b,c) = f(c,t) = f(d,t) = 1, sedangkan f(a,c) = 0. Potongan S = {s}, T = {a,b,c,d,t} berkapasitas 2, sehingga aliran 2 maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Gambarkan G<sub>f</sub> setelah penambahan pertama dan tandai kapasitas residu c<sub>f</sub>(c,a) = 1. Buktikan bahwa penambahan kedua menjaga konservasi di c dan a, lalu hitung kapasitas potongan yang membatasi nilai aliran.</p>
  <h4>Batas Cakupan</h4><p>Sisi balik dibahas sebagai bagian jaringan residu, bukan sebagai perubahan orientasi atau penambahan kapasitas pada jaringan asli.</p>
  <h4>Keterkaitan</h4><p>Contoh ini memperlihatkan pembatalan aliran melalui sisi residu balik dalam metode jalur penambah. Sumber: Cormen dkk. (2022), Ch. 24.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap c→a sebagai sisi asli; menambah aliran pada sisi balik tanpa mengurangi aliran pada sisi aslinya; atau menghitung nilai aliran dengan menjumlahkan aliran internal.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menentukan potongan minimum (S,T) dari G<sub>f</sub> buntu</h3></summary>
  <p><strong>Catatan:</strong> Gunakan jaringan dengan V = {s, a, b, t} dan kapasitas c(s,a) = 4, c(s,b) = 3, c(a,b) = 1, c(a,t) = 2, dan c(b,t) = 4. Diberikan aliran f(s,a) = 3, f(s,b) = 3, f(a,b) = 1, f(a,t) = 2, dan f(b,t) = 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sisi yang melintasi potongan minimum dengan menelusuri simpul yang dapat dicapai dari s dalam jaringan residu buntu.</p>
  <h4>Poin bahasan</h4><p>Verifikasi bahwa aliran bernilai 6 dan layak, telusuri semua sisi residu dari simpul terjangkau, lalu hitung kapasitas potongan yang dihasilkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi (S,T) memenuhi s ∈ S dan t ∈ T. Kapasitas potongan berarah ialah c(S,T) = ∑<sub>u∈S, v∈T</sub> c(u,v). Pada jaringan residu buntu, S adalah himpunan simpul yang masih dapat dicapai dari s melalui sisi berkapasitas residu positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari s, sisi residu s→a berkapasitas 1 membuat a terjangkau. Dari a, sisi a→b dan a→t tidak memiliki kapasitas residu maju; sisi residu yang tersedia tidak membuka lintasan ke simpul baru. Maka S = {s,a} dan T = {b,t}. Kapasitas potongan ialah c(s,b) + c(a,b) + c(a,t) = 3 + 1 + 2 = 6, sama dengan |f| = 6; potongan ini minimum dan aliran maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa konservasi di a: 3 = 1 + 2, dan di b: 3 + 1 = 4. Tunjukkan bahwa kapasitas residu s→a bernilai 1, sedangkan setiap sisi asli dari S ke T jenuh oleh aliran yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Latihan menggunakan karakterisasi potongan melalui ketercapaian pada G<sub>f</sub>; tidak membahas algoritma pencarian potongan berbobot secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Himpunan simpul yang terjangkau dalam jaringan residu buntu menghasilkan sertifikat potongan minimum melalui Teorema Max-Flow Min-Cut. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap sisi dari S ke T harus memiliki kapasitas residu nol untuk menjadi sisi asli; yang harus jenuh ialah sisi asli yang melintasi potongan, sedangkan penelusuran S menggunakan sisi residu positif.</p>
  </details>
  <details>
  <summary><h3>D. Rubrik verifikasi neraca simpul dan sisi jenuh</h3></summary>
  <p><strong>Catatan:</strong> Rubrik ini digunakan untuk memeriksa klaim bahwa suatu aliran layak dan maksimum, termasuk hasil pada latihan A–C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara terpisah kelayakan aliran, nilai aliran, dan bukti optimalitas melalui potongan.</p>
  <h4>Poin bahasan</h4><p>Periksa batas kapasitas setiap sisi; neraca aliran pada simpul nonterminal; nilai aliran di sumber dan sink; serta kesamaan nilai aliran dengan kapasitas potongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk v ∉ {s,t}, neraca simpul ialah ∑<sub>u</sub> f(u,v) = ∑<sub>w</sub> f(v,w). Sisi u→v jenuh jika f(u,v) = c(u,v). Potongan (S,T) memiliki sisi keluar berarah dari S ke T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rubrik pemeriksaan: (1) untuk setiap sisi, pastikan 0 ≤ f(u,v) ≤ c(u,v); (2) untuk setiap simpul nonterminal, hitung selisih aliran masuk dan keluar dan pastikan bernilai 0; (3) hitung |f| di s dan cocokkan dengan aliran bersih masuk ke t; (4) pastikan s ∈ S dan t ∈ T; (5) jumlahkan kapasitas sisi asli dari S ke T; (6) jika |f| = c(S,T), nyatakan f maksimum dan (S,T) minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada latihan C, semua batas kapasitas terpenuhi, neraca a dan b seimbang, dan |f| = 6. Untuk S = {s,a}, kapasitas sisi s→b, a→b, dan a→t adalah 3 + 1 + 2 = 6; kesamaan ini memverifikasi optimalitas.</p>
  <h4>Batas Cakupan</h4><p>Rubrik memeriksa sertifikat aliran maksimum dalam jaringan berkapasitas; tidak menilai waktu eksekusi implementasi atau ketepatan struktur data.</p>
  <h4>Keterkaitan</h4><p>Kesamaan nilai aliran dan kapasitas potongan menjadi uji optimalitas yang mengikuti Teorema Max-Flow Min-Cut. Sumber: Cormen dkk. (2022), Ch. 24.3; Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan aliran maksimum hanya karena semua jalur yang telah dicoba gagal; menguji konservasi pada s atau t; atau menghitung kapasitas sisi yang masuk dari T ke S sebagai bagian c(S,T).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan kecepatan jalur BFS vs sembarang</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan membedakan pemilihan jalur sembarang pada Ford–Fulkerson dari pemilihan jalur terpendek menurut jumlah sisi menggunakan BFS pada Edmonds–Karp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak aturan pemilihan jalur terhadap jumlah penambahan dan batas waktu algoritma, tanpa menganggap BFS selalu mengurangi jumlah penambahan pada setiap contoh.</p>
  <h4>Poin bahasan</h4><p>Bandingkan jalur penambah sembarang dengan jalur terpendek dalam G<sub>f</sub>; bedakan jumlah penambahan pada satu masukan dari batas kompleksitas terburuk; perhatikan pengaruh kapasitas integral.</p>
  <h4>Definisi &amp; notasi</h4><p>Ford–Fulkerson memilih jalur penambah apa pun yang tersedia. Edmonds–Karp memilih jalur dengan jumlah sisi minimum menggunakan BFS pada jaringan residu. Misalkan V adalah himpunan simpul dan E adalah himpunan sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan kapasitas integral dan jalur sembarang, setiap penambahan menaikkan nilai aliran sedikitnya 1, sehingga batas waktu bergantung pada besar nilai maksimum |f*|, dengan implementasi pencarian jalur berbiaya O(E) per penambahan. Edmonds–Karp berjalan dalam O(VE²), terlepas dari besar nilai kapasitas. Pada kapasitas real, pemilihan jalur sembarang dapat menyebabkan Ford–Fulkerson tidak berhenti; aturan BFS Edmonds–Karp tetap memberi batas O(VE²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada latihan B, urutan sembarang yang memilih s→a→c→t lebih dahulu memerlukan penambahan kedua melalui sisi residu balik c→a. Telusuri kedua jalur dengan BFS, lalu bandingkan hasil aliran maksimum 2 dan jelaskan bahwa satu contoh tidak membuktikan keunggulan jumlah penambahan untuk semua jaringan.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada Ford–Fulkerson dan Edmonds–Karp untuk aliran maksimum; tidak membahas algoritma aliran biaya minimum atau optimasi rute terpendek.</p>
  <h4>Keterkaitan</h4><p>Edmonds–Karp menetapkan jalur penambah terpendek menurut jumlah sisi dan memiliki batas waktu polinomial O(VE²). Sumber: Cormen dkk. (2022), Ch. 24.2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Ford–Fulkerson selalu memiliki waktu polinomial; menyamakan jalur terpendek menurut jumlah sisi dengan jalur berbiaya minimum; atau menyimpulkan BFS selalu menghasilkan lebih sedikit penambahan pada setiap jaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir dan Membatasi Aliran Maksimum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun batas atas dan batas bawah aliran maksimum dari kapasitas sumber, kapasitas potongan, dan jalur yang tersedia. Batas tersebut mendukung estimasi dan keputusan awal, tetapi tidak selalu menentukan nilai maksimum secara tepat.</p>
  <details>
  <summary><h3>A. Batas atas dari jumlah kapasitas keluar s dan masuk t</h3></summary>
  <p><strong>Catatan:</strong> Batas atas diperoleh dengan menjumlahkan kapasitas seluruh busur yang keluar dari sumber atau masuk ke sink.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir nilai aliran maksimum tanpa terlebih dahulu mencari aliran optimal, dengan memakai kapasitas yang membatasi pengiriman dari s dan penerimaan di t.</p>
  <h4>Poin bahasan</h4><p>Setiap satuan aliran bernilai harus meninggalkan s melalui busur keluar s dan memasuki t melalui busur masuk t. Karena itu, jumlah kapasitas masing-masing kelompok busur merupakan batas atas; kedua batas dapat digabungkan dengan mengambil nilai yang lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jaringan berarah G=(V,E) dengan kapasitas c(e)≥0, δ⁺(s) adalah himpunan busur yang keluar dari s, sedangkan δ⁻(t) adalah himpunan busur yang masuk ke t. Nilai aliran |f| adalah aliran bersih yang keluar dari s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berlaku |f|≤∑<sub>e∈δ⁺(s)</sub>c(e) dan |f|≤∑<sub>e∈δ⁻(t)</sub>c(e), sehingga |f|≤min{∑<sub>e∈δ⁺(s)</sub>c(e), ∑<sub>e∈δ⁻(t)</sub>c(e)}. Hitung kedua jumlah dari daftar busur, lalu gunakan nilai yang lebih kecil sebagai batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kapasitas busur keluar s adalah 5 dan 3, sedangkan kapasitas busur masuk t adalah 4 dan 2, maka batas dari s adalah 8, batas dari t adalah 6, dan |f|≤6. Latihan: hitung batas atas ini untuk kapasitas keluar s sebesar 7 dan 2 serta kapasitas masuk t sebesar 3, 4, dan 5.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini tidak menguji apakah kapasitas tersebut terhubung melalui jalur yang dapat membawa aliran hingga t; batas atas dapat lebih besar daripada nilai aliran maksimum.</p>
  <h4>Keterkaitan</h4><p>Batas kapasitas sumber dan sink menjadi pemeriksaan awal sebelum pencarian jalur penambah dan analisis potongan. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas seluruh busur insiden pada s atau t tanpa membedakan arah, atau menganggap batas atas tersebut pasti dapat dicapai.</p>
  </details>
  <details>
  <summary><h3>B. Batas atas dari kapasitas potongan acak</h3></summary>
  <p><strong>Catatan:</strong> Setiap potongan (s,t) menghasilkan batas atas bagi semua aliran, dan potongan yang dipilih tidak harus minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan batas atas alternatif dengan memisahkan s dari t melalui suatu himpunan simpul.</p>
  <h4>Poin bahasan</h4><p>Potongan (s,t) adalah partisi V=S∪T dengan S∩T=∅, s∈S, dan t∈T. Kapasitas potongan hanya menjumlahkan busur berarah dari S ke T; busur dari T ke S tidak termasuk jumlah kapasitas potongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas potongan ditulis c(S,T)=∑<sub>u∈S,v∈T,(u,v)∈E</sub>c(u,v). Untuk setiap aliran layak f, berlaku |f|≤c(S,T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih S yang memuat s tetapi tidak memuat t, bentuk T=V∖S, lalu jumlahkan kapasitas semua busur dari S ke T. Kapasitas potongan yang lebih kecil memberikan batas atas yang lebih ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan busur dari S ke T memiliki kapasitas 3, 2, dan 4. Maka c(S,T)=3+2+4=9 dan setiap aliran layak memenuhi |f|≤9. Latihan: hitung kapasitas potongan jika kapasitas busur dari S ke T adalah 6 dan 5, sementara satu busur dari T ke S berkapasitas 100.</p>
  <h4>Batas Cakupan</h4><p>Potongan yang dipilih sembarang hanya menjamin batas atas; tanpa membandingkan potongan-potongan lain, belum dapat disimpulkan bahwa batas itu minimum.</p>
  <h4>Keterkaitan</h4><p>Ketaksamaan aliran-potongan mendasari batas atas, sedangkan Teorema Max-Flow Min-Cut menyatakan bahwa batas terbaik dari seluruh potongan sama dengan nilai aliran maksimum. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kapasitas busur dari T ke S ke dalam c(S,T), atau menganggap setiap potongan yang ditemukan langsung merupakan potongan minimum.</p>
  </details>
  <details>
  <summary><h3>C. Batas bawah dari satu jalur s→t tunggal</h3></summary>
  <p><strong>Catatan:</strong> Satu jalur dari s ke t memberi batas bawah dengan mengirimkan aliran sebesar kapasitas terkecil pada jalur tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aliran yang pasti dapat dicapai dari satu jalur, tanpa mengandalkan jalur lain dalam jaringan.</p>
  <h4>Poin bahasan</h4><p>Untuk jalur sederhana P dari s ke t, setiap busur pada P harus mampu membawa jumlah aliran yang sama. Kapasitas minimum pada jalur menjadi hambatan dan menentukan nilai aliran yang dapat dikirim melalui jalur itu.</p>
  <h4>Definisi &amp; notasi</h4><p>Bottleneck jalur P adalah b(P)=min<sub>e∈P</sub>c(e). Dengan mengirim b(P) pada setiap busur P dan nol pada busur lainnya, diperoleh aliran layak bernilai b(P).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jalur sederhana s→t, hitung b(P), lalu kirim b(P) pada semua busur jalur. Kapasitas terpenuhi karena b(P)≤c(e) untuk setiap e∈P; konservasi terpenuhi pada simpul antara karena aliran masuk sama dengan aliran keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jalur s→a→t dengan kapasitas berturut-turut 7 dan 4, b(P)=min{7,4}=4. Mengirim 4 unit pada kedua busur menghasilkan aliran layak bernilai 4. Latihan: tentukan batas bawah dari jalur dengan kapasitas 5, 3, dan 8.</p>
  <h4>Batas Cakupan</h4><p>Batas bawah dari satu jalur tidak memperhitungkan kontribusi jalur lain dan tidak menyatakan bahwa jalur yang dipilih paling baik.</p>
  <h4>Keterkaitan</h4><p>Pengiriman sebesar bottleneck merupakan langkah dasar augmentasi pada jaringan residu; jalur penambah dapat meningkatkan aliran yang sudah ada. Sumber: Cormen dkk. (2022), Ch. 24.2.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas busur pada satu jalur sebagai nilai aliran, padahal aliran jalur dibatasi oleh kapasitas busur terkecil.</p>
  </details>
  <details>
  <summary><h3>D. Menjepit [LB,UB] dari dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Batas bawah dari aliran layak dan batas atas dari kapasitas sumber, sink, atau potongan membentuk selang yang memuat nilai aliran maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan dua jenis bukti untuk mempersempit kemungkinan nilai aliran maksimum.</p>
  <h4>Poin bahasan</h4><p>Setiap aliran layak bernilai LB membuktikan bahwa nilai maksimum sekurang-kurangnya LB. Setiap batas atas UB membuktikan bahwa nilai maksimum tidak melebihi UB. Dengan demikian, LB≤F<sub>max</sub>≤UB.</p>
  <h4>Definisi &amp; notasi</h4><p>LB adalah nilai aliran layak yang telah dibangun, sedangkan UB adalah batas atas yang sah. Selang [LB,UB] mencakup nilai maksimum jika kedua batas dihitung dengan benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun aliran layak untuk memperoleh LB, hitung batas atas dari kapasitas busur atau potongan untuk memperoleh UB, lalu bandingkan keduanya. Jika LB=UB, nilai maksimum telah terbukti sama dengan angka tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil busur s→a berkapasitas 5, a→t berkapasitas 4, s→b berkapasitas 3, b→t berkapasitas 2, dan a→b berkapasitas 1. Jalur s→a→t memberi LB=4. Kapasitas busur masuk t adalah 4+2=6, sehingga UB=6 dan 4≤F<sub>max</sub>≤6. Latihan: gunakan potongan S={s,a,b} untuk memperketat selang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Selang dengan LB&lt;UB belum menentukan nilai maksimum secara tepat; diperlukan analisis tambahan, misalnya pencarian jalur penambah atau potongan yang lebih ketat.</p>
  <h4>Keterkaitan</h4><p>Kesamaan antara aliran layak dan kapasitas suatu potongan membuktikan optimalitas melalui Teorema Max-Flow Min-Cut. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menyebut suatu nilai sebagai nilai maksimum hanya karena telah menemukan aliran layak sebesar nilai itu, tanpa membuktikan batas atas yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Kapan estimasi cepat cukup untuk keputusan awal</h3></summary>
  <p><strong>Catatan:</strong> Selang batas berguna untuk menyaring pilihan awal ketika keputusan hanya memerlukan perbandingan terhadap ambang kapasitas tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan batas yang mudah dihitung sudah cukup untuk keputusan sementara dan kapan nilai maksimum harus dihitung lebih teliti.</p>
  <h4>Poin bahasan</h4><p>Jika LB≥Q, aliran layak yang telah dibangun sudah memenuhi kebutuhan Q. Jika UB&lt;Q, tidak ada aliran yang dapat memenuhi kebutuhan tersebut. Jika LB&lt;Q≤UB, batas yang tersedia belum memutuskan kelayakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah kebutuhan aliran yang ditetapkan. LB dan UB masing-masing menyatakan batas bawah dan batas atas bagi F<sub>max</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selang [LB,UB] dengan Q: LB≥Q membuktikan kecukupan; UB&lt;Q membuktikan ketidakcukupan; LB&lt;Q≤UB memerlukan analisis lanjutan. Untuk keputusan yang menuntut nilai maksimum tepat, selesaikan persoalan aliran maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika LB=4, UB=6, dan Q=7, maka UB&lt;Q sehingga kebutuhan tidak mungkin dipenuhi. Jika Q=4, maka LB≥Q dan kebutuhan telah dipenuhi oleh aliran layak yang diketahui. Jika Q=5, selang 4≤F<sub>max</sub>≤6 belum cukup untuk memutuskan. Latihan: klasifikasikan Q=6 untuk selang yang sama.</p>
  <h4>Batas Cakupan</h4><p>Keputusan berbasis batas hanya sah jika aliran pembentuk LB benar-benar layak dan UB berasal dari ketaksamaan yang berlaku untuk semua aliran. Analisis ini tidak mencakup biaya, keandalan, atau optimasi rute terpendek.</p>
  <h4>Keterkaitan</h4><p>Batas kapasitas dan potongan memberi penyaringan awal, sedangkan algoritma aliran maksimum menentukan nilai optimal ketika selang belum memutuskan. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kebutuhan Q tidak terpenuhi hanya karena LB&lt;Q; kesimpulan itu baru sah jika UB&lt;Q.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sintesis Aliran dan Potongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan definisi aliran, jaringan residu, jalur penambah, dan potongan untuk menganalisis serta meningkatkan aliran maksimum. Pembahasan dibatasi pada satu komoditas; aliran biaya minimum dan aliran multi-komoditas hanya diperkenalkan sebagai jembatan ke materi lanjutan.</p>
  <details>
  <summary><h3>A. Peta Implikasi Definisi Sah → Residu → Jalur Penambah → Max-Flow Min-Cut</h3></summary>
  <p><strong>Catatan:</strong> Rantai implikasi menghubungkan kelayakan aliran dengan sertifikat optimalitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana syarat kapasitas dan konservasi menghasilkan jaringan residu, serta bagaimana tidak adanya jalur penambah membuktikan optimalitas aliran.</p>
  <h4>Poin bahasan</h4><p>Aliran sah memenuhi 0 ≤ f(u,v) ≤ c(u,v) dan konservasi di setiap simpul selain s dan t. Jaringan residu memuat kapasitas sisa untuk menambah aliran dan kapasitas pembatalan untuk mengurangi aliran sebelumnya. Jalur s-ke-t dengan kapasitas residu positif memungkinkan augmentasi; bila tidak ada jalur demikian, teorema Max-Flow Min-Cut menyatakan nilai aliran sama dengan kapasitas suatu potongan minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai aliran |f| adalah aliran neto yang keluar dari s. Untuk sisi (u,v), kapasitas residu maju c_f(u,v)=c(u,v)−f(u,v), sedangkan kapasitas residu balik c_f(v,u)=f(u,v). Potongan (S,T) memenuhi S∪T=V, S∩T=∅, s∈S, t∈T; kapasitasnya c(S,T)=∑_{u∈S,v∈T}c(u,v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika P jalur penambah, δ=min_{e∈P}c_f(e)&gt;0. Tambahkan δ pada sisi yang dilalui searah dan kurangi δ pada sisi yang dilalui berlawanan arah. Ulangi sampai tidak ada jalur penambah. Pada terminasi, himpunan S simpul yang masih terjangkau dari s di jaringan residu membentuk potongan minimum dan |f|=c(S,V∖S).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan s→a berkapasitas 3, a→t berkapasitas 2, dan s→t berkapasitas 1, aliran maksimum bernilai 3. Potongan S={s,a} memiliki kapasitas 2+1=3. Verifikasi bahwa tidak ada aliran sah bernilai lebih dari kapasitas potongan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Potongan dibahas sebagai sertifikat batas atas dan optimalitas aliran maksimum; pemodelan aliran biaya minimum serta multi-komoditas tidak dikembangkan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum definisi jaringan residu, augmentasi, dan teorema Max-Flow Min-Cut. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisi residu balik sebagai kapasitas fisik pipa; sisi tersebut hanya menyatakan kemungkinan membatalkan sebagian aliran yang telah dikirim.</p>
  </details>
  <details>
  <summary><h3>B. Protokol 6 Tahap Analisis Jaringan Baru</h3></summary>
  <p><strong>Catatan:</strong> Protokol ini menata pemodelan, perhitungan, dan pemeriksaan hasil untuk jaringan aliran maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan kerja yang dapat diulang untuk menentukan aliran maksimum dan memvalidasi optimalitasnya.</p>
  <h4>Poin bahasan</h4><p>Enam tahap: (1) tetapkan simpul, sumber, sink, dan sisi berarah; (2) catat kapasitas nonnegatif; (3) tetapkan aliran awal sah, biasanya nol; (4) bangun jaringan residu dan cari jalur penambah; (5) augmentasikan hingga jalur penambah habis; (6) periksa konservasi, nilai aliran, dan potongan minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan adalah graf berarah G=(V,E) dengan sumber s, sink t, dan kapasitas c(e)≥0. Aliran f sah jika memenuhi batas kapasitas dan konservasi pada setiap simpul v∉{s,t}. Nilai |f| sama dengan total aliran keluar s dikurangi total aliran masuk s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap iterasi, pilih jalur P dari s ke t di jaringan residu, hitung δ=min_{e∈P}c_f(e), lalu perbarui aliran sepanjang P sebesar δ dengan memperhatikan arah residu. Setelah iterasi berhenti, hitung S sebagai simpul yang terjangkau dari s; verifikasi |f|=c(S,V∖S).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sisi s→a berkapasitas 4, a→t berkapasitas 3, dan s→t berkapasitas 2, tahap augmentasi dapat mengirim 2 melalui s→t dan 3 melalui s→a→t. Nilai aliran 5; potongan S={s,a} berkapasitas 2+3=5. Latihan: tuliskan aliran pada setiap sisi dan uji konservasi di a.</p>
  <h4>Batas Cakupan</h4><p>Protokol memakai Ford–Fulkerson atau Edmonds–Karp untuk aliran maksimum; pemilihan rute terpendek berbobot dan optimasi biaya tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Urutan augmentasi dan sertifikasi potongan mengacu pada algoritma aliran maksimum serta analisisnya. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan perhitungan setelah satu jalur habis kapasitas tanpa mencari jalur lain di jaringan residu.</p>
  </details>
  <details>
  <summary><h3>C. Menguji Kepekaan Jaringan saat Satu Pipa Rusak</h3></summary>
  <p><strong>Catatan:</strong> Kerusakan pipa dimodelkan sebagai pengurangan kapasitas, termasuk kasus kapasitas menjadi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai perubahan nilai aliran maksimum dan membedakan gangguan yang dapat diatasi dengan perutean ulang dari gangguan yang menurunkan kapasitas sistem.</p>
  <h4>Poin bahasan</h4><p>Ubah kapasitas sisi pipa yang rusak, lalu hitung kembali aliran maksimum pada jaringan residu yang sesuai. Aliran lama mungkin memerlukan pembatalan melalui sisi residu balik. Penurunan nilai maksimum ditentukan oleh potongan minimum baru, bukan hanya oleh besar aliran yang sebelumnya melewati pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pipa e mengalami kerusakan, kapasitas barunya c′(e) memenuhi 0≤c′(e)≤c(e); kerusakan total berarti c′(e)=0. Misalkan F dan F′ adalah nilai aliran maksimum sebelum dan sesudah kerusakan. Karena kapasitas tidak bertambah, F′≤F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui kapasitas pipa, buat aliran awal yang sah untuk jaringan baru, lalu jalankan augmentasi sampai tidak ada jalur penambah. Bandingkan F′ dengan F dan identifikasi potongan minimum baru. Untuk kerusakan kapasitas sebesar Δ pada satu sisi, penurunan nilai maksimum tidak melebihi Δ, sebab kapasitas setiap potongan turun paling banyak Δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil dua lintasan sisi-disjungtif: s→a→t dengan kapasitas 4 pada masing-masing sisi dan s→b→t dengan kapasitas 3 pada masing-masing sisi. Nilai maksimum awal 7. Jika kapasitas a→t turun dari 4 menjadi 0, lintasan melalui a tidak lagi mengalir dan nilai maksimum menjadi 3 melalui b. Latihan: hitung nilai maksimum jika kapasitas a→t hanya turun menjadi 2.</p>
  <h4>Batas Cakupan</h4><p>Analisis hanya mencakup satu perubahan kapasitas dan aliran maksimum deterministik; keandalan probabilistik serta penjadwalan pemeliharaan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Perubahan kapasitas dianalisis melalui jaringan residu dan batas potongan. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi nilai aliran maksimum tepat sebesar aliran yang melewati pipa rusak tanpa memeriksa kemungkinan perutean ulang.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas Pelebaran Kapasitas pada Sisi Jenuh Potongan Minimum</h3></summary>
  <p><strong>Catatan:</strong> Sisi jenuh pada potongan minimum merupakan calon intervensi, tetapi pelebaran satu sisi belum tentu menaikkan aliran maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan cara mengevaluasi pelebaran kapasitas dengan memakai potongan minimum sebagai alat diagnosis.</p>
  <h4>Poin bahasan</h4><p>Untuk aliran maksimum, semua sisi dari S ke V∖S pada potongan minimum jenuh. Penambahan kapasitas pada sisi yang melintasi potongan menaikkan kapasitas potongan itu, tetapi potongan lain mungkin tetap menjadi pembatas. Karena itu, evaluasi perlu menghitung ulang aliran maksimum dan potongan minimum setelah perubahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi e=(u,v) jenuh jika f(e)=c(e). Potongan minimum adalah potongan dengan kapasitas terkecil di antara semua potongan (s,t). Sebuah sisi disebut kritis terhadap nilai maksimum hanya jika perubahan kapasitasnya benar-benar mengubah nilai maksimum jaringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk usulan kenaikan kapasitas Δ pada sisi e, bentuk c′(e)=c(e)+Δ. Hitung F′ dan bandingkan dengan F. Kenaikan nilai aliran memenuhi F′−F≤Δ untuk satu sisi; kesamaan tidak dijamin. Prioritaskan usulan berdasarkan kenaikan aliran terhitung, biaya pelebaran, dan potongan minimum yang masih membatasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil sisi s→a dan s→b berkapasitas 2, serta a→t dan b→t berkapasitas 2. Nilai maksimum 4. Jika s→a dilebarkan menjadi 3, potongan S={s,b} tetap berkapasitas 2+2=4, sehingga nilai maksimum tetap 4. Latihan: tentukan satu perubahan kapasitas yang menaikkan nilai maksimum menjadi 5.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada pelebaran kapasitas untuk meningkatkan aliran maksimum; desain investasi jaringan berskala besar tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Potongan minimum memberi sertifikat kemacetan, sedangkan pengujian ulang memastikan dampak pelebaran. Sumber: Cormen dkk. (2022), Ch. 24.3; Ahuja, Magnanti, dan Orlin (1993), Ch. 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap kenaikan kapasitas pada sisi jenuh potongan minimum otomatis meningkatkan aliran maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jembatan ke Aliran Biaya Minimum dan Multi-Komoditas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan aliran maksimum satu komoditas dari dua keluarga masalah lanjutan tanpa mengembangkan algoritmanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan unsur model yang tetap dan berubah saat pembahasan beralih dari aliran maksimum ke aliran biaya minimum atau multi-komoditas.</p>
  <h4>Poin bahasan</h4><p>Aliran maksimum memaksimalkan |f| dengan batas kapasitas dan konservasi. Aliran biaya minimum menambahkan biaya per satuan aliran dan tujuan minimisasi biaya untuk kebutuhan aliran tertentu. Aliran multi-komoditas membedakan beberapa jenis aliran yang berbagi kapasitas sisi, sehingga setiap komoditas memiliki keseimbangan alirannya sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam model biaya minimum, biaya sisi dapat ditulis k(e), sedangkan biaya total adalah ∑_{e∈E}k(e)f(e). Dalam model multi-komoditas, f_i(e) menyatakan aliran komoditas i dan kapasitas bersama mensyaratkan ∑_i f_i(e)≤c(e). Notasi ini memperluas model satu komoditas, bukan mengubah definisi potongan minimum yang dipakai untuk aliran maksimum dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta belajar: kuasai kelayakan aliran, residu, augmentasi, dan potongan minimum; kemudian tambahkan fungsi biaya untuk masalah biaya minimum atau indeks komoditas dan kendala kapasitas bersama untuk model multi-komoditas. Algoritma serta teorema khusus kedua model lanjutan berada di luar prosedur Ford–Fulkerson dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu sisi berkapasitas 5 dipakai dua komoditas dengan aliran 2 dan 3, kendala kapasitas bersama terpenuhi karena 2+3=5. Jika kapasitasnya 4, pasangan aliran tersebut tidak layak. Latihan: bedakan tujuan memaksimalkan total aliran dari tujuan meminimalkan biaya untuk total aliran yang telah ditetapkan.</p>
  <h4>Batas Cakupan</h4><p>Aliran biaya minimum dan multi-komoditas hanya menjadi penunjuk arah ke cabang Matematika Terapan; teori, algoritma, dan aplikasi lanjutnya tidak dibahas. Optimasi rute terpendek tetap di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Perluasan model aliran dan persoalan jaringan lanjutan dibahas dalam teori aliran jaringan. Sumber: Ahuja, Magnanti, dan Orlin (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap algoritma aliran maksimum satu komoditas langsung menyelesaikan masalah biaya minimum atau multi-komoditas tanpa kendala dan tujuan tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus: Jaringan Distribusi Air</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan aliran air dari sumber s ke sink t pada enam simpul dan sembilan pipa berkapasitas bulat, menghitung aliran maksimum dengan Edmonds–Karp, memverifikasi neraca, menentukan potongan minimum, dan menyusun rekomendasi pelebaran pipa berdasarkan hasil model.</p>
  <details>
  <summary><h3>A. Data Jaringan dan Pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah representasi jaringan distribusi sebagai graf berarah berkapasitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan simpul, pipa, kapasitas, dan asumsi model yang digunakan pada perhitungan aliran.</p>
  <h4>Poin bahasan</h4><p>Jaringan memiliki V = {s, A, B, C, D, t} dan himpunan pipa E = {s→A, s→B, A→B, A→C, B→D, C→B, C→t, D→C, D→t}. Kapasitas berturut-turut adalah 10, 8, 3, 6, 7, 2, 8, 4, dan 7. Setiap pipa dimodelkan berarah sesuai orientasi yang tercantum; kapasitas menyatakan batas atas aliran, bukan laju aliran yang harus selalu tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan aliran adalah graf berarah G = (V,E) dengan sumber s, sink t, dan kapasitas c(e) ≥ 0 untuk setiap e ∈ E. Pada kasus ini, seluruh kapasitas adalah bilangan bulat, dan s ≠ t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pipa e, aliran memenuhi 0 ≤ f(e) ≤ c(e). Pemodelan menggunakan kapasitas yang diberikan tanpa menambahkan pipa balik sebagai pipa fisik; sisi balik yang muncul kemudian hanya bagian dari jaringan residu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: c(s→A) = 10 dan c(C→t) = 8. Latihan: tuliskan seluruh pipa yang keluar dari simpul D dan jumlah kapasitas keluarannya; jawabannya D→C dan D→t, dengan jumlah 4 + 7 = 11.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas model kapasitas statis. Perubahan tekanan, kebocoran, kebutuhan waktu, dan biaya operasi tidak dimodelkan sebagai variabel optimasi.</p>
  <h4>Keterkaitan</h4><p>Representasi graf berkapasitas menjadi dasar definisi aliran dan jaringan residu pada subbab berikutnya. Sumber: Cormen dkk. (2022), Ch. 24.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kapasitas pipa sebagai aliran aktual, mengabaikan arah pipa, atau memasukkan sisi residu sebagai pipa fisik baru.</p>
  </details>
  <details>
  <summary><h3>B. Menjalankan Edmonds–Karp Putaran demi Putaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penelusuran jalur penambah dengan pencarian breadth-first search (BFS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aliran maksimum dengan mencatat jalur penambah, kapasitas residu minimum, dan perubahan aliran pada setiap putaran.</p>
  <h4>Poin bahasan</h4><p>Edmonds–Karp memilih jalur penambah dengan jumlah sisi paling sedikit pada jaringan residu. Dengan urutan BFS yang mendahulukan A sebelum B, lalu C sebelum D, putaran pertama memilih s→A→C→t dan putaran kedua memilih s→B→D→t.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan residu G<sub>f</sub> memuat kapasitas maju c<sub>f</sub>(u,v) = c(u,v) − f(u,v), serta kapasitas balik f(u,v) untuk membatalkan sebagian aliran yang telah dikirim pada sisi u→v. Kapasitas penambah jalur P adalah min{c<sub>f</sub>(e) : e ∈ P}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Putaran 1: P₁ = s→A→C→t; kapasitas penambah min(10, 6, 8) = 6. Aliran ditambah 6 pada setiap sisi jalur, sehingga |f| = 6. Putaran 2: P₂ = s→B→D→t; kapasitas penambah min(8, 7, 7) = 7. Aliran ditambah 7, sehingga |f| = 13. Setelah putaran kedua, BFS dari s pada G<sub>f</sub> tidak mencapai t: s masih dapat mencapai A dan B, tetapi A→C dan B→D jenuh, sedangkan B→D tidak memiliki kapasitas residu maju.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada putaran pertama, kapasitas residu minimum adalah c(A→C) = 6, sehingga jalur tidak dapat menambah lebih dari 6 satuan. Latihan: hitung kapasitas residu s→A setelah dua putaran; jawabannya 10 − 6 = 4.</p>
  <h4>Batas Cakupan</h4><p>Urutan jalur yang dicatat mengikuti aturan pemecah seri BFS yang dinyatakan di atas. Subbab ini tidak membahas varian heuristik pemilihan jalur selain Edmonds–Karp.</p>
  <h4>Keterkaitan</h4><p>Jalur penambah dan kapasitas residu menjelaskan perubahan aliran dari satu putaran ke putaran berikutnya serta kondisi berhenti algoritma. Sumber: Cormen dkk. (2022), Ch. 24.2–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitas asli setelah suatu sisi telah dialiri, lupa memperbarui nilai aliran total, atau mengira jalur penambah wajib selalu menggunakan sisi yang belum pernah dilalui.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Neraca Aliran dan Nilai Total</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan batas kapasitas dan konservasi aliran terpenuhi pada setiap simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan aliran hasil Edmonds–Karp dan menghitung nilainya secara konsisten dari sumber maupun sink.</p>
  <h4>Poin bahasan</h4><p>Aliran tak nol hasil dua putaran adalah f(s→A) = 6, f(A→C) = 6, f(C→t) = 6, f(s→B) = 7, f(B→D) = 7, dan f(D→t) = 7. Aliran pada pipa lainnya bernilai 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap simpul v ∉ {s,t}, konservasi aliran mensyaratkan jumlah aliran masuk sama dengan jumlah aliran keluar. Nilai aliran |f| adalah aliran bersih yang keluar dari s, sama dengan aliran bersih yang masuk ke t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan kapasitas: 6 ≤ 10 pada s→A, 6 ≤ 6 pada A→C, 6 ≤ 8 pada C→t, 7 ≤ 8 pada s→B, 7 ≤ 7 pada B→D, dan 7 ≤ 7 pada D→t; sisi lain beraliran 0 dan memenuhi batas kapasitasnya. Neraca simpul: A menerima 6 dan mengirim 6; B menerima 7 dan mengirim 7; C menerima 6 dan mengirim 6; D menerima 7 dan mengirim 7. Nilai total |f*| = f(s→A) + f(s→B) = 6 + 7 = 13, sama dengan aliran masuk ke t, yaitu 6 + 7 = 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Di simpul C, aliran masuk adalah f(A→C) + f(D→C) = 6 + 0 = 6, sedangkan aliran keluar adalah f(C→t) + f(C→B) = 6 + 0 = 6. Latihan: verifikasi neraca di D; aliran masuk 7 dan aliran keluar 7.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi ini berlaku untuk aliran yang diperoleh dari dua jalur penambah di atas. Pengukuran aliran aktual pada pipa tidak termasuk dalam data kasus.</p>
  <h4>Keterkaitan</h4><p>Konservasi dan batas kapasitas memastikan bahwa nilai 13 berasal dari aliran layak; potongan minimum pada subbab berikutnya memberikan sertifikat optimalitas. Sumber: Cormen dkk. (2022), Ch. 24.1–24.3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung aliran masuk ke sink sebagai jumlah aliran pada semua pipa jaringan, atau memeriksa konservasi pada s dan t seolah-olah keduanya simpul perantara.</p>
  </details>
  <details>
  <summary><h3>D. Potongan Minimum dan Pipa Kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperoleh potongan minimum dari simpul yang masih terjangkau pada jaringan residu akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan potongan (s,t)-cut yang kapasitasnya sama dengan nilai aliran maksimum dan mengidentifikasi pipa yang membatasi kapasitas pengiriman.</p>
  <h4>Poin bahasan</h4><p>Potongan (S,T) mempartisi V dengan s ∈ S dan t ∈ T; kapasitasnya adalah jumlah kapasitas sisi berarah dari S ke T. Pada jaringan residu akhir, simpul yang terjangkau dari s adalah S = {s,A,B}, sehingga T = {C,D,t}.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas potongan ialah c(S,T) = ∑ c(u→v) untuk semua u ∈ S, v ∈ T, dan u→v ∈ E. Sisi-sisi dari S ke T pada kasus ini adalah A→C dan B→D.</p>
  <h4>Rumus &amp; prosedur</h4><p>c(S,T) = c(A→C) + c(B→D) = 6 + 7 = 13. Karena aliran layak bernilai 13 dan potongan berkapasitas 13, Teorema Max-Flow Min-Cut menyatakan nilai aliran maksimum sama dengan kapasitas potongan minimum: |f*| = c(S,T) = 13. Pipa A→C dan B→D adalah sisi potongan yang jenuh pada aliran akhir, sehingga keduanya merupakan pipa kritis terhadap potongan ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Potongan yang membagi hanya sumber, S = {s}, memiliki kapasitas c(s→A) + c(s→B) = 10 + 8 = 18, lebih besar daripada 13. Latihan: sebutkan dua pipa yang kapasitasnya dijumlahkan untuk memperoleh potongan minimum; jawabannya A→C dan B→D.</p>
  <h4>Batas Cakupan</h4><p>Potongan minimum menunjukkan batas kapasitas pada model yang diberikan, tetapi tidak menetapkan bahwa pelebaran salah satu pipa tertentu saja akan menaikkan aliran maksimum.</p>
  <h4>Keterkaitan</h4><p>Kesamaan nilai aliran dan kapasitas potongan memberikan bukti optimalitas aliran 13 serta dasar untuk mengidentifikasi kendala jaringan. Sumber: Cormen dkk. (2022), Ch. 24.3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kapasitas semua sisi yang menyentuh S, termasuk sisi dari T ke S; hanya sisi berarah dari S ke T yang masuk ke kapasitas potongan.</p>
  </details>
  <details>
  <summary><h3>E. Laporan Rekomendasi Pelebaran Pipa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan rekomendasi operasional yang didukung hasil aliran maksimum dan potongan minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyampaikan kepada pengelola air pipa mana yang perlu dikaji untuk pelebaran dan batas kesimpulan yang dapat ditarik dari model.</p>
  <h4>Poin bahasan</h4><p>Aliran maksimum model adalah 13 satuan aliran. Potongan minimum terdiri atas pipa A→C berkapasitas 6 dan B→D berkapasitas 7. Keduanya jenuh pada aliran maksimum yang dihitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kenaikan kapasitas hipotetis Δ pada pipa potongan, kapasitas potongan yang sama menjadi 13 + Δ apabila hanya kapasitas pipa itu yang ditambah dan pipa lain tidak berubah. Ini adalah nilai baru potongan tersebut, bukan jaminan bahwa nilai aliran maksimum jaringan naik sebesar Δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekomendasi: prioritaskan survei hidraulik dan kajian biaya untuk A→C dan B→D sebagai pipa kritis pada potongan minimum. Uji setiap usulan dengan memperbarui kapasitas, menghitung ulang aliran maksimum, dan memeriksa potongan minimum baru. Pelebaran satu pipa saja dapat memindahkan hambatan ke sisi potongan lainnya atau ke kendala lain; karena itu, besar kenaikan aliran dan kelayakan investasi harus ditetapkan melalui perhitungan ulang serta data lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kapasitas A→C secara hipotetis naik 2, kapasitas potongan (S,T) yang sama menjadi 8 + 7 = 15. Nilai 15 hanya batas atas dari potongan tersebut setelah perubahan; belum membuktikan adanya aliran layak sebesar 15. Latihan: jelaskan mengapa kenaikan kapasitas A→C sebesar 2 tidak cukup untuk menyimpulkan kenaikan aliran maksimum sebesar 2; potongan minimum baru dan kelayakan aliran perlu dihitung kembali.</p>
  <h4>Batas Cakupan</h4><p>Rekomendasi matematis ini tidak menggantikan analisis tekanan, topografi, permintaan, mutu air, biaya konstruksi, atau keselamatan. Optimasi biaya aliran dan teori jaringan terapan berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Potongan minimum menghubungkan kapasitas pipa kritis dengan batas teoritis pengiriman air; analisis lanjutan perlu memasukkan kondisi teknik dan biaya proyek. Sumber: Ahuja, Magnanti, &amp; Orlin (1993), Ch. 6–7.</p>
  <h4>Kesalahan umum</h4><p>Merekomendasikan pelebaran berdasarkan kapasitas masuk terbesar saja, menganggap satu pipa jenuh selalu menjadi satu-satunya hambatan, atau menjanjikan kenaikan aliran tanpa menghitung ulang jaringan.</p>
  </details>
</details>
