<h1>Logika Predikat: Predikat, Variabel, dan Domain</h1>

<h2>Daftar Bab Buku 08</h2>

<p>Buku ini meletakkan fondasi logika predikat orde pertama tanpa kuantor sebagai jembatan antara logika proposisional (Buku 07: <em>Bentuk Normal dan Fungsi Boolean</em>) dan teori kuantor (Buku 09: <em>Kuantor Universal dan Eksistensial</em>). Seluruh bab menekankan pemisahan tegas antara sintaksis (aturan penulisan simbol) dan semantik (evaluasi nilai kebenaran pada domain tak kosong), dilengkapi contoh terhitung, soal latihan, serta kajian kasus evaluasi daftar nilai siswa.</p>

<details>
<summary><h2>Bab 1: Batas Logika Proposisional</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan titik jenuh logika proposisional saat menghadapi struktur internal kalimat tunggal, hubungan antarobjek, dan pola penalaran kategoris sebelum memperkenalkan predikat.</p>

  <details>
  <summary><h3>A. Atom proposisional sebagai kotak hitam</h3></summary>

  <p><strong>Catatan:</strong> Bab pembuka memeriksa mengapa huruf proposisi memperlakukan kalimat utuh sebagai satu unit nilai benar atau salah tanpa menembus subjek dan predikat di dalamnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi batas representasi proposisional ketika sebuah kalimat tunggal memuat nama objek dan sifat spesifik.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan subjek dan predikat pada kalimat deklaratif; sifat atomis huruf proposisi p, q, dan r; hilangnya informasi kesamaan objek antar-kalimat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proposisi atomis adalah simbol tunggal p ∈ {B, S} yang tidak memuat perangkai maupun struktur argumen internal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang kalimat menjadi huruf proposisi. 2. Bandingkan apakah dua kalimat berbagi subjek atau sifat. 3. Tandai informasi yang hilang akibat penyederhanaan kotak hitam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat '17 adalah bilangan prima' (p) dan '19 adalah bilangan prima' (q) tampak tak berkaitan dalam logika proposisional padahal berbagi sifat keprimaan. Latihan: Tentukan pasangan huruf proposisi untuk 'Surabaya terletak di Jawa Timur' dan 'Malang terletak di Jawa Timur', lalu catat objek dan sifat yang tersembunyi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ulang tabel kebenaran maupun bentuk normal disjungtif/konjungtif yang sudah tuntas di Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemodelan atom Buku 07 menuju kebutuhan penguraian internal pada subbab berikutnya (Magnus et al., 2025; Baronett, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap huruf p dan q dapat dibandingkan isinya secara otomatis tanpa aturan semantik tambahan.</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan validitas silogisme dalam bahasa proposisional</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguji argumen deduktif klasik menggunakan translasi proposisional untuk menunjukkan mengapa bentuk argumen yang secara intuitif valid justru tampak tidak valid.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara formal bahwa argumen 'Socrates manusia' tidak dapat disahkan hanya dengan modus ponens proposisional tanpa mengurai struktur kalimat.</p>
  <h4>Poin bahasan</h4>
  <p>Terjemahan premis kategoris ke p, q, r; penyusunan tabel kebenaran baris tandingan; alasan kebocoran struktur inferensi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Argumen dinyatakan valid secara proposisional hanya jika setiap penugasan nilai kebenaran yang membuat semua premis B juga membuat kesimpulan B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kodekan premis 1, premis 2, dan kesimpulan sebagai p, q, r. 2. Tetapkan p = B, q = B, r = S. 3. Simpulkan ketidakcukupan bahasa proposisional karena baris tandingan tersebut konsisten secara sintaktis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Hatta adalah penulis', 'Semua penulis gemar membaca', maka 'Hatta gemar membaca' menjadi p, q ⊢ r yang digagalkan oleh penugasan (B, B, S). Latihan: Buat penugasan baris tandingan serupa untuk premis '7 bilangan ganjil' dan 'Semua bilangan ganjil tidak habis dibagi 2'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperkenalkan simbol kuantor universal ∀ maupun aturan instansiasi universal yang dibahas di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat temuan subbab A tentang keterbatasan atom kotak hitam sebagai motivasi ke subbab C (Baronett, 2016; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan premis 'Semua penulis gemar membaca' menjadi implikasi p → r padahal p dan r tidak memuat variabel bebas.</p>

  </details>

  <details>
  <summary><h3>C. Dua kalimat dengan subjek berbeda dan sifat sama</h3></summary>

  <p><strong>Catatan:</strong> Fokus pemeriksaan berada pada pemisahan komponen individu tetap dan kerangka sifat berulang pada pasangan kalimat berpola identik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedah dua pernyataan berstruktur sejajar menjadi satu templat sifat dan dua nama individu yang berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Ekstraksi frasa benda sebagai konstanta; ekstraksi frasa kerja atau sifat sebagai pola; perbandingan efisiensi penulisan untuk 100 subjek sekaligus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Templat sifat ditulis sebagai fragmen kalimat berlubang '___ adalah X' sebelum diberi notasi simbolik formal pada Bab 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sejajarkan dua kalimat dalam kolom. 2. Lingkari bagian yang berubah sebagai kandidat argumen. 3. Salin bagian yang tetap sebagai kandidat predikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Bandung beriklim sejuk' dan 'Batu beriklim sejuk' menghasilkan pola '___ beriklim sejuk' dengan pengisi Bandung dan Batu. Latihan: Ekstrak satu pola sifat dan tiga pengisi dari 'Besi konduktor panas', 'Tembaga konduktor panas', dan 'Aluminium konduktor panas'.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menulis notasi formal huruf kapital berargumen seperti K(b) yang dimulai pada Bab 2 dan Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh argumen subbab B dengan gagasan fungsi pernyataan pada subbab D (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan kata sambung seperti 'dan' atau 'atau' ke dalam satu pola sifat tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Alasan lahirnya logika predikat orde pertama</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa lompatan daya ekspresi dari bahasa proposisional ke bahasa orde pertama yang memisahkan objek, sifat, dan relasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tiga komponen dasar yang dibutuhkan bahasa logika baru untuk menggantikan atom proposisional.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan nama objek (konstanta dan variabel); kebutuhan simbol sifat dan relasi (predikat); pemisahan sintaksis dari semesta interpretasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahasa predikat dasar (tanpa kuantor) tersusun atas himpunan simbol konstanta C, variabel V, simbol predikat P_n beraritas n, serta perangkai logika proposisional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar objek yang dibicarakan. 2. Tentukan sifat satu-tempat dan relasi banyak-tempat. 3. Gabungkan kembali memakai perangkai ¬, ∧, ∨, → bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam katalog buku, kalimat 'Buku Karsa terbit sebelum Buku Loka' membutuhkan konstanta karsa, loka, serta relasi Sebelum(x, y), bukan huruf proposisi p. Latihan: Klasifikasikan objek, sifat, dan relasi dari kalimat 'Dina meminjam novel Arus dari Perpustakaan Kota'.</p>
  <h4>Batas Cakupan</h4>
  <p>Simbol fungsi matematis seperti f(x) dan identitas kesetaraan mendalam diserahkan ke bab-bab lanjutan di luar fokus pengenalan dasar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk membangun fungsi pernyataan formal di Bab 2 (Enderton, 2001; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan predikat orde pertama dengan fungsi numerik f(x) yang mengeluarkan angka, bukan nilai kebenaran.</p>

  </details>

  <details>
  <summary><h3>E. Audit ekspresi bahasa alami ke komponen logika</h3></summary>

  <p><strong>Catatan:</strong> Latihan diagnostik ini melatih pembaca menyaring kalimat biasa apakah sudah cukup dimodelkan secara proposisional atau wajib dinaikkan ke level predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan enam kalimat uji ke dalam kategori proposisional-memadai atau butuh-predikat disertai alasan struktural.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator kalimat yang butuh dekomposisi predikat; keberadaan relasi urutan atau kepemilikan; perbandingan kalimat majemuk tetap versus kalimat terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria klasifikasi: butuh-predikat jika penalaran memerlukan pemecahan subjek, pembandingan dua objek, atau substitusi nilai dari suatu himpunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca tujuan penalaran dari pasangan kalimat. 2. Uji apakah objek di dalamnya diacu ulang pada kalimat lain. 3. Tentukan tingkat representasi minimum yang tidak membuang informasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika hujan turun maka jalan basah; hujan turun' memadai dengan p → q, p ⊢ q; tetapi 'Rina lebih tinggi dari Sinta dan Sinta lebih tinggi dari Tono' membutuhkan relasi Tinggi(x, y). Latihan: Audit empat kalimat tentang jadwal kereta api dan tentukan mana yang cukup memakai huruf proposisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai nilai benar-salah kalimat faktual maupun melakukan penarikan kesimpulan transitif formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengarahkan pembaca langsung menuju konstruksi formal predikat sebagai fungsi pernyataan di Bab 2 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kalimat panjang otomatis membutuhkan logika predikat padahal mungkin sekadar konjungsi proposisi tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Predikat sebagai Fungsi Pernyataan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformulasikan predikat sebagai fungsi bernilai kebenaran (fungsi proposisional), memperkenalkan konsep aritas, dan membedakan skema kalimat terbuka dari proposisi jadi.</p>

  <details>
  <summary><h3>A. Predikat sebagai templat berlubang bernilai kebenaran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan mekanisme predikat sebagai pemetaan dari himpunan objek ke himpunan nilai kebenaran {B, S}.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan sebuah predikat satu tempat sebagai fungsi P: D → {B, S} yang baru bernilai setelah argumennya diisi.</p>
  <h4>Poin bahasan</h4>
  <p>Makna istilah fungsi pernyataan (propositional function); slot kosong sebagai parameter; perbedaan status kebenaran sebelum dan sesudah substitusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi P(x) dibaca 'x memenuhi sifat P', dengan keluaran P(a) ∈ {B, S} untuk setiap elemen a ∈ D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan aturan pengujian P(x). 2. Pilih satu elemen a dari himpunan objek D. 3. Gantikan x dengan a lalu evaluasi apakah pernyataan hasilnya benar atau salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan G(x): 'x habis dibagi 4' pada D = {4, 6, 12}. Maka G(4) = B, G(6) = S, dan G(12) = B. Latihan: Definisikan T(x): 'x memiliki panjang huruf lebih dari 5' lalu hitung T('logika') dan T('set').</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas himpunan kebenaran secara menyeluruh (ditunda ke Bab 11) maupun variabel bebas bertingkat (Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan intuisi pola sifat Bab 1C ke definisi fungsional Rosen (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'G(x) = B' tanpa menetapkan nilai x tertentu atau konteks substitusi.</p>

  </details>

  <details>
  <summary><h3>B. Membedah predikat bilangan prima pada bilangan bulat</h3></summary>

  <p><strong>Catatan:</strong> Kajian contoh terfokus pada predikat matematika Prima(n) untuk menajamkan ketelitian syarat batas domain ketika mengevaluasi nilai kebenaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi Prima(n) secara tepat termasuk pada kasus tepi seperti 0, 1, 2, dan bilangan bulat negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi tepat bilangan prima (bulat n ≥ 2 dengan pembagi positif hanya 1 dan n); uji faktor hingga √n; kasus batas n ≤ 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prima(n) bernilai B jika dan hanya jika n ∈ ℤ, n ≥ 2, dan tidak ada bilangan bulat k dengan 2 ≤ k ≤ ⌊√n⌋ sehingga k | n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah n ≥ 2; bila tidak, langsung bernilai S. 2. Hitung ⌊√n⌋. 3. Uji pembagian n oleh bilangan bulat 2 sampai ⌊√n⌋.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Prima(1) = S karena tidak memenuhi n ≥ 2; Prima(2) = B; Prima(29) = B karena tak habis dibagi 2, 3, 5; Prima(91) = S karena 91 = 7 × 13. Latihan: Evaluasi Prima(n) untuk n ∈ {-3, 0, 37, 49, 51}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ketakterhinggaan bilangan prima maupun teorema dasar aritmetika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan contoh numerik bagi Bab 5 dan Bab 9 (Rosen, 2019; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 1 sebagai bilangan prima atau lupa menguji pembagi prima selain 2, 3, dan 5 (seperti 7 pada 91).</p>

  </details>

  <details>
  <summary><h3>C. Aritas dan klasifikasi predikat berargumen banyak</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan jumlah tempat kosong (aritas) yang membedakan predikat unari, binari, ternari, hingga n-ari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan aritas sebuah simbol predikat dan menyusun urutan argumen yang konsisten dengan definisinya.</p>
  <h4>Poin bahasan</h4>
  <p>Istilah aritas (0-ari, 1-ari/unari, 2-ari/binari, 3-ari/ternari, n-ari); pemetaan D^n → {B, S}; ketidaktertukaran jumlah argumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat R beraritas n dilambangkan R(x₁, x₂, …, xₙ) sebagai fungsi R: D₁ × D₂ × … × Dₙ → {B, S}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi seluruh kata benda atau slot nilai yang diperlukan agar kalimat utuh. 2. Hitung banyak slot berbeda sebagai aritas n. 3. Tetapkan urutan baca baku dalam definisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Antara(x, y, z): 'y berada di antara x dan z pada garis bilangan' beraritas 3; Antara(2, 5, 9) = B sedangkan Antara(2, 9, 5) = S. Latihan: Tentukan aritas dan definisi terurut untuk predikat 'membeli', 'habis membagi', dan 'ganjil'.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi pasangan berurutan relasi binari secara mendalam akan diperluas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas predikat satu tempat subbab A ke relasi umum (Enderton, 2001; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi predikat binari seperti Membagi(x, y) hanya dengan satu argumen.</p>

  </details>

  <details>
  <summary><h3>D. Uji kelayakan predikat: hasil harus tegas benar atau salah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memeriksa apakah sebuah kalimat terbuka layak dijadikan predikat logika klasik berdasarkan ketegasan evaluasi (prinsip bivalensi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan predikat matematis yang terdefinisi tegas dari ekspresi subjektif, ambigu, atau bukan pernyataan.</p>
  <h4>Poin bahasan</h4>
  <p>Uji ketegasan definisi; masalah predikat samar (vague predicates) seperti 'tinggi' atau 'mahal'; cara mengubah sifat kabur menjadi predikat ambang tegas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat klasik P(x) harus memenuhi prinsip bivalensi: untuk setiap a ∈ D, tepat satu di antara P(a) = B atau P(a) = S yang berlaku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ajukan satu objek uji dari domain. 2. Periksa apakah semua pengamat akan menyepakati B atau S berdasarkan aturan eksplisit. 3. Tambahkan ambang numerik jika sifat masih kabur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kota x ramai' bersifat kabur, tetapi 'Populasi kota x ≥ 500.000 jiwa' tegas. Latihan: Ubah 'x adalah buku tebal' dan 'nilai x bagus' menjadi predikat formal berambang terukur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika kabur (fuzzy logic) atau logika bernilai banyak.</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan kejelasan semantik sebelum memasuki variabel dan domain di Bab 3–4 (Baronett, 2016; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kalimat tanya ('Apakah x prima?') atau perintah sebagai predikat logika.</p>

  </details>

  <details>
  <summary><h3>E. Konstruksi tabel evaluasi fungsi pernyataan</h3></summary>

  <p><strong>Catatan:</strong> Latihan terstruktur untuk menyusun tabel keluaran nilai kebenaran dari suatu predikat terhadap daftar terbatas objek masukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel evaluasi yang akurat untuk predikat satu tempat maupun dua tempat pada himpunan uji berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Format baris-kolom tabel evaluasi; penelusuran sistematis seluruh elemen domain; pembacaan cepat proporsi kasus B dan S.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain berhingga D = {a₁, …, aₖ}, tabel evaluasi unari memuat k baris pasangan (aᵢ, P(aᵢ)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh elemen D pada kolom kiri. 2. Substitusi elemen satu per satu ke aturan predikat. 3. Catat hasil B atau S pada kolom kanan tanpa melewatkan satu elemen pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk K(x): 'x² ≤ 10' pada D = {-4, -3, 0, 2, 4}, tabel menghasilkan S, B, B, B, S. Latihan: Buat tabel evaluasi 3×3 untuk R(x, y): 'x + y = 5' pada D = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memformulasikan notasi himpunan kebenaran {x ∈ D | P(x)} yang akan dipelajari di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke pemisahan variabel dan konstanta di Bab 3 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan bilangan negatif saat mengevaluasi pertidaksamaan kuadrat seperti x² ≤ 10.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Variabel dan Konstanta</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara sintaktis dan semantis antara variabel individu sebagai penanda tempat kosong, konstanta individu sebagai penunjuk tetap, serta gabungan term sederhana.</p>

  <details>
  <summary><h3>A. Variabel individu sebagai penanda posisi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas peran huruf kecil akhir alfabet (x, y, z) sebagai peubah yang dapat menerima sembarang nilai dari domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali variabel individu dan membedakannya dari variabel proposisional yang dipakai pada logika sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi huruf x, y, z, u, v, w; fungsi variabel sebagai placeholder objek (bukan nilai benar/salah); kepekaan terhadap penamaan ulang konsisten.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel individu x merujuk pada anggota tak tentu dari semesta D, berbeda dengan variabel proposisi p ∈ {B, S}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa posisi simbol: di dalam kurung predikat berarti term individu. 2. Pastikan seluruh kemunculan variabel yang sama menunjuk objek yang sama dalam satu kalimat. 3. Lakukan uji substitusi seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam H(x): 'x habis dibagi x', kedua x harus diganti nilai yang sama (misalnya x = 5 → H(5) = B, bukan mencampur 5 dan 3). Latihan: Identifikasi seluruh variabel individu pada rumus P(x, y) ∧ Q(y, z).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variabel terikat oleh kuantor karena kuantor berada di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti slot kosong pada fungsi pernyataan Bab 2 (Enderton, 2001; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua variabel berbeda (x dan y) wajib diisi oleh dua objek yang berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Konstanta individu sebagai penunjuk objek tetap</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan huruf kecil awal alfabet (a, b, c) sebagai nama resmi bagi satu objek tertentu di dalam domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan nama diri atau bilangan spesifik ke konstanta individu dengan referensi yang unik.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi huruf a, b, c, d atau label singkat; satu konstanta menunjuk tepat satu elemen domain dalam satu interpretasi; kasus sinonim nama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan interpretasi menetapkan I(a) ∈ D untuk setiap simbol konstanta a yang muncul dalam kalimat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua nama diri atau bilangan tetap dalam wacana. 2. Beri simbol konstanta berbeda bagi tiap nama (mis. a = Andi, b = Budi). 3. Catat kamus denotasi secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan a = 2, b = 3, dan P(x): 'x ganjil', maka P(a) = S dan P(b) = B. Latihan: Susun kamus konstanta untuk kalimat 'Candi Borobudur berada di Magelang dan Candi Prambanan berada di Sleman'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isu dua konstanta berbeda yang menunjuk objek sama secara mendalam melalui aksioma identitas.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan variabel subbab A sebelum digabungkan pada subbab C (Magnus et al., 2025; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai huruf konstanta yang sama untuk dua orang berbeda dalam satu soal yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Ekspresi campuran konstanta dan variabel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih pembaca menganalisis predikat banyak tempat yang sebagian argumennya sudah terisi konstanta dan sebagian masih berupa variabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi status kebenaran (terbuka atau tertutup) dari ekspresi predikat campuran.</p>
  <h4>Poin bahasan</h4>
  <p>Pengikatan parsial argumen; perubahan dari relasi dua tempat menjadi fungsi pernyataan satu variabel; identifikasi slot tersisa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika R(x, y) binari dan a konstanta, maka R(a, y) adalah ekspresi bervariabel bebas y (kalimat terbuka), bukan proposisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tiap argumen di dalam tanda kurung predikat. 2. Tandai mana konstanta dan mana variabel. 3. Jika minimal satu variabel bebas tersisa, tandai kalimat sebagai terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = ℤ dengan L(x, y): 'x &lt; y', bentuk L(5, y) adalah kalimat terbuka '5 &lt; y', sedangkan L(5, 8) tertutup dan bernilai B. Latihan: Tentukan status terbuka/tertutup untuk M(a, x), M(x, y), M(b, c), dan M(a, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas penyisipan kuantor pada variabel bebas yang tersisa (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman kalimat terbuka pada Bab 12 dan pengisian sebagian parameter di Bab 16 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira R(a, y) sudah bernilai benar atau salah hanya karena argumen pertamanya telah diisi konstanta.</p>

  </details>

  <details>
  <summary><h3>D. Disiplin pembedaan variabel, konstanta, dan predikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum uji cepat untuk mencegah tertukarnya peran sintaktis ketiga jenis simbol utama dalam logika predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi ekspresi simbolik yang salah tempat seperti menukar huruf predikat dengan argumen.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori sintaktis: predikat (kapital), konstanta (kecil awal), variabel (kecil akhir); posisi fungsi versus argumen; uji pembacaan balik ke kalimat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam notasi baku: Predikat(term₁, …, termₙ) hanya menerima konstanta atau variabel di dalam tanda kurung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca simbol di luar kurung: harus simbol predikat. 2. Baca simbol di dalam kurung: harus term (konstanta/variabel). 3. Terjemahkan kembali ke Bahasa Indonesia untuk uji kewajaran gramatikal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi a(P) keliru secara sintaktis karena konstanta a bukan predikat; bentuk benarnya adalah P(a). Latihan: Perbaiki empat ekspresi salah: x(b), 3(G), P(Q(x)), dan b = G(y).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas logika orde kedua yang memperbolehkan predikat menjadi argumen predikat lain.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk pemeriksaan atom sah pada Bab 7 (Enderton, 2001; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis P(x) = B lalu mengoperasikannya dengan tanda kurung bersarang seperti P(Q(x)).</p>

  </details>

  <details>
  <summary><h3>E. Konvensi penamaan term dan kamus simbol</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menetapkan tata cara penyusunan legenda atau kamus simbolik agar translasi logika tidak menimbulkan ambiguitas pembaca.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kamus simbol lengkap (domain, konstanta, variabel, predikat) sebelum menuliskan rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan penulisan legenda yang baku; pemilihan huruf mnemonik yang aman; konsistensi huruf besar-kecil sepanjang satu dokumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format legenda baku memuat tiga baris: D = {...}, konstanta/variabel = ..., dan P(x) = '...'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis definisi domain D lebih dahulu. 2. Daftarkan setiap konstanta dengan rujukan tunggalnya. 3. Daftarkan setiap predikat beserta arti argumennya sesuai urutan posisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D = {anggota klub catur}; a = Arman, b = Bima; M(x, y) = 'x pernah mengalahkan y'. Rumus M(a, b) ∧ ¬M(b, a) terbaca jernih tanpa tafsiran ganda. Latihan: Buat kamus simbol lengkap untuk situasi pertandingan bulu tangkis tunggal putra.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar penulisan kode program tipe data statis yang dikaji pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca pada pemilihan semesta pembicaraan yang menjadi inti Bab 4 (Baronett, 2016; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan huruf yang sama sebagai konstanta dan sekaligus sebagai nama predikat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Domain Pembicaraan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji semesta pembicaraan (domain of discourse) sebagai syarat mutlak sebelum menilai kebenaran predikat, termasuk efek penyempitan maupun perluasan domain.</p>

  <details>
  <summary><h3>A. Konsep semesta pembicaraan tak kosong</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mendefinisikan domain sebagai himpunan seluruh objek yang sah menjadi nilai substitusi variabel dalam suatu pembahasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan himpunan semesta pembicaraan yang relevan dan menjelaskan syarat tak-kosong dalam logika klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Istilah domain of discourse (D atau U); syarat D ≠ ∅ pada logika orde pertama standar; perbedaan jenis domain (bilangan, manusia, kota, string).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam interpretasi klasik, domain D adalah himpunan tak kosong (D ≠ ∅) yang menjadi asal seluruh nilai konstanta dan variabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jenis objek yang disebut dalam predikat. 2. Tentukan batas himpunan D paling alami. 3. Pastikan minimal ada satu elemen anggota D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk predikat T(x): 'x habis dibagi 3', domain yang sah adalah ℤ atau ℕ, bukan himpunan buah-buahan. Latihan: Tentukan domain paling tepat untuk masing-masing predikat: 'x ibu kota provinsi', 'x bilangan rasional positif', dan 'x sudut lancip'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori model untuk domain kosong (free logic) yang berada di luar logika klasik standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi seluruh evaluasi predikat pada Bab 5 hingga Bab 18 (Enderton, 2001; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kalimat predikat tanpa menyatakan himpunan domainnya terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Menyempitkan domain ke himpunan bagian spesifik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperlihatkan dampak praktis memilih domain kecil atau khusus seperti himpunan siswa kelas tertentu atau bilangan prima kurang dari 20.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempersempit domain dari himpunan besar ke himpunan bagian tertentu tanpa merusak keabsahan substitusi konstanta.</p>
  <h4>Poin bahasan</h4>
  <p>Domain lokal vs domain luas; syarat semua konstanta aktif tetap berada di dalam D; kepraktisan evaluasi menyeluruh pada domain berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika D₁ ⊂ D₂, konstanta a hanya sah dievaluasi pada D₁ apabila I(a) ∈ D₁.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi objek yang benar-benar terlibat dalam masalah. 2. Pangkas elemen di luar konteks untuk membentuk D₁. 3. Verifikasi setiap konstanta dalam rumus masih termasuk anggota D₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat membahas skor kuis Kelas 10A, memilih D₁ = {siswa Kelas 10A} lebih ringkas daripada D₂ = {seluruh manusia}, selama tidak ada siswa Kelas 10B yang disebut. Latihan: Tentukan apakah konstanta x = 15 sah dalam domain D = {bilangan genap antara 1 dan 20}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan domain untuk pernyataan berkuantor ('semua x ∈ S') akan dipelajari khusus pada Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik pemeriksaan anggota himpunan kebenaran pada Bab 11 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan konstanta di luar domain yang sudah dipersempit sehingga predikat menjadi tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh perubahan domain terhadap keterdefinisian predikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis bagaimana pergantian domain mengubah status kebenaran, keterbagian, bahkan keabsahan operasi di dalam predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan hasil evaluasi satu rumus predikat pada dua domain berbeda seperti ℕ, ℤ, dan ℝ.</p>
  <h4>Poin bahasan</h4>
  <p>Operasi yang tertutup vs gagal (mis. akar kuadrat, pembagian); perubahan ada/tidaknya solusi persamaan; pergeseran nilai kebenaran pada kasus batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan E(x): 'x² = 2'. Solusi bernilai B tidak ada di ℚ, tetapi muncul sebagai √2 dan -√2 di ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan teks predikat tanpa diubah. 2. Ganti domain dari D₁ ke D₂. 3. Periksa ulang apakah hasil operasi tetap berada di dalam D₂ dan catat perubahannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Predikat F(x): 'x - 5 ≥ 0' untuk x = 3 tidak bermasalah dievaluasi (S) di ℤ, tetapi ungkapan 'x - 5' bukan anggota domain bila dibatasi pada ℕ. Latihan: Bandingkan kelayakan predikat 'x / 2 adalah bilangan bulat' pada domain D₁ = {2, 4, 6} dan D₂ = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas bilangan kompleks ℂ untuk akar negatif kecuali sekadar batas luar ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat domain matematika dengan kasus pembagian nol di Bab 9 dan Bab 16 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan hasil evaluasi pada domain ℝ selalu berlaku identik pada domain ℤ.</p>

  </details>

  <details>
  <summary><h3>D. Domain bilangan asli, cacah, bulat, dan rasional</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyamakan konvensi notasi himpunan bilangan standar yang paling sering muncul dalam soal logika predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan konvensi simbol ℕ, ℤ, ℚ, dan ℝ secara tepat serta mewaspadai perbedaan definisi 0 ∈ ℕ.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar himpunan standar: ℕ = {1, 2, 3, …} vs ℕ₀ = {0, 1, 2, …}, ℤ, ℚ, ℝ; tanda positif ℤ⁺ dan non-negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku buku ini: ℕ = {1, 2, 3, …}, ℕ₀ = {0, 1, 2, …}, ℤ = {…, -1, 0, 1, …}, dan ℚ = {p/q | p, q ∈ ℤ, q ≠ 0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan eksplisit apakah nol masuk domain atau tidak. 2. Pilih simbol paling presisi (mis. ℤ⁺ untuk bilangan bulat positif). 3. Periksa titik kritis x = 0 dan x = -1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Predikat '1/x terdefinisi' bernilai B untuk semua x ∈ ℕ, tetapi gagal pada x = 0 dalam ℕ₀ atau ℤ. Latihan: Tentukan nilai mana dari {-2, 0, 1/2, √3, 5} yang sah masuk ke masing-masing domain ℕ, ℕ₀, ℤ, ℚ, dan ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi Dedekind cut atau aksioma Peano untuk membangun sistem bilangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konvensi notasi seragam bagi Bab 5, Bab 9, dan seluruh latihan numerik buku ini (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan definisi ℕ dengan atau tanpa nol di tengah pengerjaan satu soal.</p>

  </details>

  <details>
  <summary><h3>E. Domain berbilang jenis (many-sorted) dalam kasus nyata</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan pemisahan praktis ketika satu kalimat melibatkan dua jenis objek berbeda, misalnya mahasiswa dan mata kuliah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara satu domain gabungan atau domain berpasangan D₁ × D₂ agar argumen relasi tidak tertukar.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep produk Kartesius D₁ × D₂ untuk relasi dua jenis objek; mencegah kalimat tak bermakna seperti 'Kalkulus mengambil Budi'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat lintas-jenis Ambil(m, k) didefinisikan sebagai fungsi D_mahasiswa × D_matkul → {B, S}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kelas objek berbeda yang terlibat. 2. Tetapkan domain khusus untuk tiap posisi argumen. 3. Tolak substitusi yang menyilang kelas objek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan M = {Ani, Bela} dan K = {Logika, Stat}, Ambil(Ani, Logika) sah dievaluasi, sedangkan Ambil(Logika, Ani) melanggar domain posisi. Latihan: Tentukan pasangan domain untuk relasi Menulis(p, b) antara penulis dan buku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori tipe formal lanjutan dalam ilmu komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Meluaskan konteks ke relasi keluarga di Bab 10 dan basis data di Bab 16 (Huth & Ryan, 2004; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan semua jenis objek ke satu semesta tanpa aturan penempatan posisi argumen.</p>

  </details>

  <details>
  <summary><h3>F. Uji kasus batas domain pada evaluasi predikat</h3></summary>

  <p><strong>Catatan:</strong> Latihan integratif menguji kepekaan pembaca dalam memvalidasi masukan tepi terhadap domain yang telah ditetapkan sebelum menyimpulkan nilai B/S.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap kesalahan substitusi di luar domain dan mengevaluasi kasus batas dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi masukan ilegal (out-of-domain); evaluasi elemen ekstrem (terkecil, terbesar, negatif, nol); pelaporan tiga status: B, S, atau tak-terdefinisi di domain.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi hanya sah apabila a ∈ D; jika a ∉ D maka substitusi P(a) ditolak sebagai pelanggaran domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa keanggotaan a ∈ D lebih dahulu. 2. Jika tidak termasuk, hentikan evaluasi dan beri catatan 'di luar domain'. 3. Jika termasuk, terapkan aturan predikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {x ∈ ℤ | 1 ≤ x ≤ 10}, P(x): 'x kelipatan 3' menghasilkan P(9) = B, P(10) = S, dan P(12) ditolak (di luar domain). Latihan: Uji masukan {-1, 0, 1, 7, 11} pada domain D = {x ∈ ℕ | x ≤ 10} dengan predikat 'x + 2 ≥ 5'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme penanganan eksepsi perangkat lunak seperti try-catch.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fondasi domain dan membuka Bab 5 tentang kalimat berpredikat satu tempat (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa menulis P(12) = B hanya karena 12 kelipatan 3 padahal 12 tidak ada dalam domain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kalimat Berpredikat Satu Tempat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara khusus predikat unari P(x) yang menyatakan sifat tunggal sebuah objek, cara mengevaluasinya pada domain, serta penggabungannya dengan perangkai dasar.</p>

  <details>
  <summary><h3>A. Struktur kalimat sifat tunggal dengan satu argumen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas pola bahasa alami yang mereduksi kalimat bersubjek tunggal menjadi predikat satu tempat P(a).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kalimat deklaratif bersubjek tunggal menjadi bentuk simbolik P(a) yang ringkas dan setia makna.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan subjek tunggal dari kata sifat/benda predikatif; kesesuaian makna antara subjek aktif dan argumen tunggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat unari tertutup berbentuk P(a) dengan P: D → {B, S} dan a konstanta pada D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan siapa atau apa subjek tunggalnya. 2. Ekstrak sifat yang disandangnya. 3. Tulis P(a) beserta definisi P dan a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Merkurius adalah planet dalam' dimodelkan sebagai D_planet(m) dengan m = Merkurius dan D_planet(x) = 'x adalah planet dalam'. Latihan: Modelkan '29 bilangan prima', 'Segitiga siku-siku memiliki satu sudut 90°', dan 'Jakarta berada di Pulau Jawa'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan kalimat berelasi antar dua benda (masuk Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan notasi Bab 2–4 secara langsung ke bentuk paling sederhana (Magnus et al., 2025; Baronett, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah satu istilah majemuk seperti 'bilangan ganjil' menjadi dua argumen padahal tetap satu sifat.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi predikat satu tempat pada daftar objek berhingga</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih penelusuran nilai kebenaran satu predikat sifat pada domain kecil secara cepat dan bebas salah hitung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai B atau S untuk setiap elemen dalam domain berhingga dan meringkas jumlah elemen yang memenuhi.</p>
  <h4>Poin bahasan</h4>
  <p>Prosedur evaluasi baris demi baris; verifikasi ulang syarat definisi; penghitungan frekuensi B dan S.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain D = {d₁, …, dₘ}, fungsi P menghasilkan tepat m nilai kebenaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Salin seluruh elemen domain. 2. Hitung kondisi uji untuk setiap elemen. 3. Tandai B atau S lalu periksa jumlah baris sama dengan |D|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {10, 15, 20, 25, 30}, predikat E(x): 'x habis dibagi 10' bernilai B, S, B, S, B (3 elemen benar). Latihan: Evaluasi K(x): 'x adalah kuadrat sempurna' pada D = {1, 4, 8, 9, 12, 16, 20}.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menulis hasil sebagai himpunan bagian {1, 4, 9, 16} dengan notasi formal himpunan kebenaran (Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk analisis sifat genap/ganjil pada subbab C dan himpunan kebenaran di Bab 11 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 0 atau 1 bukan kuadrat sempurna padahal 0 = 0² dan 1 = 1².</p>

  </details>

  <details>
  <summary><h3>C. Kasus khusus predikat bilangan genap dan kelipatan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah definisi formal predikat paritas genap agar mampu diuji pada bilangan positif, nol, dan negatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji paritas genap G(n) melalui representasi n = 2k tanpa bergantung pada intuisi digit terakhir saja.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi n genap ⇔ ∃k ∈ ℤ sehingga n = 2k (dijabarkan sebagai uji keberadaan faktor bulat, bukan topik kuantor formal); kasus nol dan negatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>G(n) bernilai B jika dan hanya jika sisa pembagian n oleh 2 adalah 0 (n mod 2 = 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi n dengan 2. 2. Periksa apakah hasil baginya bilangan bulat tanpa sisa. 3. Tetapkan G(n) = B jika sisa 0, selainnya S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: G(0) = B karena 0 = 2(0); G(-14) = B karena -14 = 2(-7); G(-7) = S. Latihan: Evaluasi G(n) dan H(n): 'n kelipatan 3' pada D = {-9, -6, -4, 0, 5, 12}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian umum seperti 'jumlah dua genap adalah genap' yang memakai kuantor dan pembuktian di Buku 09/14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan sifat aritmetika sebelum Bab 9 memperluas ke prima, komposit, dan geometri (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bilangan nol tidak genap atau bingung memberi tanda minus pada bilangan genap negatif.</p>

  </details>

  <details>
  <summary><h3>D. Menggabungkan predikat unari dengan perangkai negasi dan konjungsi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menghubungkan kembali materi Buku 07 dengan membentuk kalimat majemuk atas satu objek yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi ¬P(a), P(a) ∧ Q(a), dan P(a) ∨ Q(a) dengan memisahkan evaluasi atom dari operasi kebenaran.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi dua tahap: hitung atom dulu, lalu terapkan tabel kebenaran perangkai; pembacaan bahasa alami dari kombinasi sifat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk objek tetap a ∈ D, nilai P(a) ∧ Q(a) adalah B tepat ketika P(a) = B dan Q(a) = B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi masing-masing predikat atom pada konstanta a. 2. Gantikan atom dengan B atau S. 3. Hitung nilai akhir memakai aturan perangkai Buku 07.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan G(x): 'x genap' dan K(x): 'x &gt; 10', untuk a = 8: G(8) = B, K(8) = S, sehingga G(8) ∧ ¬K(8) = B ∧ B = B. Latihan: Evaluasi ¬G(a) ∨ K(a) untuk a = 5, 10, 12, dan 15.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyederhanaan bentuk normal panjang atas kalimat terbuka (cakupan Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 07 ke kalimat majemuk berpredikat pada Bab 15 (Huth & Ryan, 2004; Baronett, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ¬(P(a) ∧ Q(a)) seakan setara dengan ¬P(a) ∧ ¬Q(a) padahal melanggar hukum De Morgan.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi silang hasil evaluasi dengan contoh penyangkal</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih kebiasaan menguji apakah klaim satu tempat yang dibuat tetap konsisten saat diberi nilai ekstrem.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil evaluasi unari dengan substitusi balik dan mendeteksi kekeliruan hitung tanda.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi balik ke kalimat bahasa alami; pengujian titik negatif, nol, dan pecahan jika diizinkan domain; daftar periksa akurasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kebenaran: setiap kesimpulan P(a) = B wajib cocok dengan fakta numerik atau definisi setelah a disubstitusikan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil hasil klaim evaluasi. 2. Masukkan kembali angka a ke pernyataan verbal aslinya. 3. Periksa tanda negatif, ketidaksamaan tegas (&lt; vs ≤), dan keanggotaan domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 'x = 4 memenuhi x &lt; 4' terbantahkan seketika saat membaca ulang '4 lebih kecil dari 4' (S). Latihan: Verifikasi empat klaim evaluasi untuk pertidaksamaan tegas versus tak tegas pada D = {-2, 0, 2, 4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pembuktian formal untuk seluruh domain tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan peralihan ke predikat dua tempat (relasi) di Bab 6 (Epp, 2020; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara tanda &lt; (kurang dari) dan ≤ (kurang dari atau sama dengan) tepat pada titik batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Predikat Dua Tempat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas predikat satu tempat menjadi relasi binari R(x, y) antara dua objek, menekankan pentingnya urutan argumen, dan melatih evaluasi pasangan terurut.</p>

  <details>
  <summary><h3>A. Konsep relasi binari antar dua objek</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan mengapa kalimat yang menghubungkan dua benda tidak dapat dipisah menjadi dua sifat satu tempat yang terlepas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hubungan dua objek dalam notasi R(x, y) dan membedakannya dari konjungsi P(x) ∧ Q(y).</p>
  <h4>Poin bahasan</h4>
  <p>Relasi sebagai pasangan terurut (x, y) ∈ D₁ × D₂; alasan tidak bisa direduksi ke sifat terpisah; contoh relasi simetris dan asimetris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat binari R(x, y) memetakan pasangan terurut (x, y) ∈ D₁ × D₂ ke {B, S}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan dua objek yang dihubungkan. 2. Identifikasi kata penghubung relasinya. 3. Tulis R(x, y) dengan aturan baca baku 'x [relasi] y'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '7 membagi habis 21' menjadi B(7, 21), bukan dua sifat lepas. Latihan: Ubah 'Mars mengorbit Matahari', '6 berbeda dengan 9', dan 'Raka duduk di samping Dewi' menjadi notasi relasi binari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sifat aljabar relasi ekuivalensi (refleksif, simetris, transitif) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan aritas Bab 2C ke praktik penuh relasi binari (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memecah kalimat 'Ani lebih tua dari Budi' menjadi dua predikat unari yang kehilangan perbandingan.</p>

  </details>

  <details>
  <summary><h3>B. Analisis urutan argumen pada relasi lebih besar dari</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan relasi ketaksamaan L(x, y): 'x &gt; y' untuk membuktikan bahwa pertukaran posisi argumen mengubah nilai kebenaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi pasangan terurut (a, b) vs (b, a) dan menjelaskan sifat ketidaktertukaran urutan argumen.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan (a, b) dan (b, a); kasus simetri kebetulan vs asimetri; uji diagonal (a, a) pada relasi tegas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain ℝ dengan L(x, y): 'x &gt; y', berlaku jika L(a, b) = B maka L(b, a) = S dan L(a, a) = S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca posisi pertama sebagai sisi kiri ketaksamaan dan posisi kedua sebagai sisi kanan. 2. Evaluasi nilai kebenaran L(a, b). 3. Tukar argumen menjadi L(b, a) lalu bandingkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L(9, 4) = B, tetapi L(4, 9) = S dan L(4, 4) = S. Latihan: Evaluasi pasangan (3, 7), (7, 3), (-5, -2), (-2, -5), dan (0, 0) untuk relasi 'x &gt; y' dan 'x ≥ y'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan aksioma urutan medan bilangan real.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan subbab C untuk membandingkan relasi tak-simetris dan simetris (Enderton, 2001; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah arah pada bilangan negatif, misalnya mengira -5 &gt; -2.</p>

  </details>

  <details>
  <summary><h3>C. Relasi simetris melalui contoh pertemanan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan contoh relasi yang mempertahankan nilai kebenaran saat kedua argumennya ditukar posisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan relasi simetris seperti 'bersahabat dengan' dari relasi satu arah seperti 'mengagumi'.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri relasi simetris (nilai R(a, b) selalu sama dengan R(b, a)); representasi graf tak berarah sederhana untuk daftar kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi R dikatakan simetris pada domain uji bila untuk setiap pasangan (a, b), R(a, b) ↔ R(b, a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kalimat 'a [relasi] b'. 2. Uji kalimat kebalikannya 'b [relasi] a'. 3. Tentukan apakah secara logis kebenarannya selalu sejalan atau bisa berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Sama paritas dengan' simetris karena SP(4, 8) = B dan SP(8, 4) = B; sebaliknya 'mengirim pesan ke' tidak otomatis simetris. Latihan: Klasifikasikan enam relasi sehari-hari (sekota, kakak dari, berseberangan, sekelas, meminjam buku dari, sejajar) ke dalam simetris atau tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi relasi partisi atau kelas ekuivalensi formal.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kontras terhadap relasi urutan subbab B sebelum diuji pada pasangan di subbab D (Baronett, 2016; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua relasi sosial bersifat simetris (misalnya menganggap 'mengikuti akun' selalu timbal balik).</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi pasangan berurutan dengan matriks tabel</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih penyajian sistematis semua kombinasi nilai R(a, b) pada domain berhingga menggunakan matriks kisi B/S.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks evaluasi ukuran n × n untuk relasi binari dan membaca diagonal maupun simetrinya.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi baris = argumen pertama (x), kolom = argumen kedua (y); membaca simetri terhadap diagonal utama; menghitung total pasangan bernilai B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks evaluasi M untuk R pada D = {d₁, …, dₙ} berukuran n × n dengan entri Mᵢⱼ = R(dᵢ, dⱼ) ∈ {B, S}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis elemen domain sebagai label baris dan kolom. 2. Isi sel (i, j) dengan mengevaluasi R(dᵢ, dⱼ). 3. Periksa diagonal dan pencerminan untuk melihat pola relasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk R(x, y): 'x | y' (x habis membagi y) pada D = {1, 2, 3, 4}, baris x=2 bernilai (S, B, S, B), sedangkan seluruh diagonal utama bernilai B. Latihan: Buat matriks 4×4 untuk relasi R(x, y): 'x + y ganjil' pada D = {1, 2, 3, 4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas perkalian matriks Boolean atau komposisi relasi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengekstensikan tabel satu tempat Bab 2E ke bentuk dua dimensi (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar indeks baris dan kolom saat mengisi sel matriks untuk relasi yang tidak simetris.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun kalimat binari majemuk dan relasi terbalik</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum cara menyatakan hubungan dua arah atau larangan relasi memakai kombinasi perangkai dan pembalikan posisi argumen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan mengevaluasi ekspresi majemuk seperti R(a, b) ∧ ¬R(b, a) untuk membedakan relasi searah.</p>
  <h4>Poin bahasan</h4>
  <p>Pembalikan argumen R(b, a); pembedaan 'a dan b saling R' dari 'hanya a yang R ke b'; penyambungan dua relasi berbeda atas pasangan sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan searah murni ditulis R(a, b) ∧ ¬R(b, a), sedangkan hubungan timbal balik ditulis R(a, b) ∧ R(b, a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pecah klaim gabungan menjadi dua pernyataan atom berarah. 2. Terjemahkan masing-masing ke R(a, b) dan R(b, a). 3. Hubungkan dengan perangkai yang sesuai dan evaluasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kota a dapat ditempuh langsung ke b tetapi belum ada rute balik' ditulis T(a, b) ∧ ¬T(b, a). Latihan: Terjemahkan dan evaluasi tiga kalimat majemuk atas graf penerbangan empat kota.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menulis simbol kuantor untuk menyatakan definisi simetri secara umum (Bab 9 di Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan pembahasan atom formal dalam logika predikat di Bab 7 (Magnus et al., 2025; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ¬R(a, b) sama maknanya dengan R(b, a).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Atom dalam Logika Predikat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan tata bahasa (sintaksis) rumus atomis dalam logika predikat orde pertama tanpa kuantor, termasuk aturan penulisan argumen, pohon sintaksis, dan uji validitas bentuk.</p>

  <details>
  <summary><h3>A. Definisi formal rumus atomis terisi dan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merumuskan kriteria gramatikal agar sebuah deretan simbol dapat disebut rumus atomis (atomic formula) yang sah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rumus atomis tertutup (kalimat atomis) dari rumus atomis terbuka yang masih menyimpan variabel.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian term dasar (konstanta atau variabel); komposisi simbol predikat n-ari diikuti tepat n term; pembedaan atom tertutup vs terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika P adalah simbol predikat beraritas n dan t₁, …, tₙ adalah term, maka P(t₁, …, tₙ) adalah rumus atomis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi simbol predikat dan aritasnya n. 2. Hitung banyak term di dalam tanda kurung. 3. Pastikan semua term valid; jika tak ada variabel, atom tersebut tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada signature {G/1, S/2, a, b}, G(a) adalah atom tertutup, S(a, x) adalah atom terbuka, sedangkan G(a, b) bukan atom sah karena aritas G adalah 1. Latihan: Klasifikasikan enam ekspresi menjadi atom tertutup, atom terbuka, atau bukan rumus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan simbol fungsi majemuk seperti f(g(x)) ke dalam definisi term dasar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi realisasi sintaktis langsung dari Bab 3 dan Bab 6 (Enderton, 2001; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut rumus yang memuat perangkai seperti P(a) ∧ Q(b) sebagai satu rumus atomis padahal itu rumus majemuk.</p>

  </details>

  <details>
  <summary><h3>B. Aturan penulisan huruf predikat dan tanda kurung baku</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan notasi tanda kurung standar P(a, b) dengan notasi ringkas Pab serta alasan buku ini memilih notasi berkurung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis rumus atomis menggunakan konvensi berkurung modern tanpa ambiguitas pemisahan argumen.</p>
  <h4>Poin bahasan</h4>
  <p>Huruf kapital untuk predikat; tanda kurung wajib dan koma pemisah; keuntungan notasi R(a, b) saat memakai nama konstanta panjang atau indeks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku (mengikuti forall x: Calgary &amp; Enderton): P(t₁, t₂, …, tₙ) tanpa spasi antara P dan tanda kurung buka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis huruf kapital predikat sesuai kamus. 2. Buka kurung tepat sesudah nama predikat. 3. Pisahkan tiap term dengan koma dan tutup kurung dengan pasangan yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi 'Ali membantu Budi' ditulis B(a, b) atau Bantu(ali, budi) sehingga tetap jelas walau nama objek lebih dari satu huruf. Latihan: Ubah lima notasi ringkas bergaya lama (Pa, Rab, Gc, Kxy, Mabc) ke notasi berkurung baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata bahasa parser formal (BNF) secara mendalam meski strukturnya sejalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan gaya penulisan seluruh sisa buku mengikuti edisi modern forall x: Calgary (Magnus et al., 2025; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh spasi liar atau lupa tanda koma antara dua argumen sehingga S(ab) terbaca sebagai satu argumen.</p>

  </details>

  <details>
  <summary><h3>C. Katalog contoh rumus atomis sah pada beragam aritas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyajikan pola rumus atomis valid lintas bidang—bilangan, geometri, kimia, dan transaksi—agar pembaca terbiasa membaca struktur simbol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi dan memverifikasi rumus atomis sah beraritas 1, 2, dan 3 dalam konteks domain nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar tanda tangan (signature) berbeda; pencocokan aritas antara kamus dan rumus; pengecekan ulang makna posisi argumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validitas sintaktis hanya bergantung pada kecocokan signature: aritas(P) = jumlah argumen dalam kurung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan signature berisi daftar (simbol, aritas). 2. Rakit rumus sesuai keperluan informasi. 3. Uji satu per satu terhadap tabel signature.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada signature {Gas/1, Bereaksi/2, Campuran/3}, Gas(o2), Bereaksi(h2, o2), dan Campuran(air, garam, larutan) semuanya sah. Latihan: Rancang signature dan tiga rumus atomis sah untuk jadwal rumah sakit.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mengevaluasi nilai benar/salah fakta kimia atau medis di balik rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan pembaca sebelum menyaring contoh salah pada subbab D (Huth & Ryan, 2004; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu simbol predikat yang sama untuk aritas 1 dan aritas 2 dalam satu signature.</p>

  </details>

  <details>
  <summary><h3>D. Diagnosis kesalahan sintaktis pada rumus atomis</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih ketelitian menemukan empat galat sintaktis paling umum: salah aritas, tanda kurung tak seimbang, huruf terbalik, dan sisipan perangkai ilegal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan penulisan pada delapan contoh rumus atomis cacat.</p>
  <h4>Poin bahasan</h4>
  <p>Galat aritas (kurang/lebih argumen); galat kategori (predikat di dalam kurung); galat tanda baca; sisipan simbol logika di posisi term.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perangkai proposisional ¬, ∧, ∨, → hanya boleh menggabungkan rumus dengan rumus, tidak boleh masuk di dalam kurung argumen predikat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek huruf luar: harus predikat. 2. Cek isi kurung: harus murni term dipisah koma. 3. Cocokkan jumlah term dengan aritas dan keseimbangan kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P(a ∧ b) salah secara sintaktis karena a ∧ b bukan term; maksud yang benar biasanya P(a) ∧ P(b). Latihan: Identifikasi jenis galat dan perbaiki: R(a), Q(P(x)), ¬(a), S(a; b), dan g(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas galat semantik seperti kalimat 'Batu merasa lapar' yang sah secara sintaktis namun janggal maknanya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin sintaksis sebelum siswa menerjemahkan kalimat utuh di Bab 8 (Magnus et al., 2025; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'a ∧ b memenuhi P' sebagai P(a ∧ b) akibat terbawa pola bahasa sehari-hari.</p>

  </details>

  <details>
  <summary><h3>E. Membaca struktur atom dengan diagram pohon parse sederhana</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menggunakan pohon sintaksis kecil untuk memvisualisasikan bagaimana atom bertindak sebagai daun dalam rumus majemuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar pohon parse dari rumus predikat tanpa kuantor dan mengenali batas setiap atom di dalamnya.</p>
  <h4>Poin bahasan</h4>
  <p>Akar pohon = perangkai utama; cabang = subrumus; daun = rumus atomis (beserta cabang argumennya); penghitungan jumlah atom unik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah rumus tanpa kuantor dibangun induktif dari atom: jika φ dan ψ rumus, maka ¬φ, (φ ∧ ψ), (φ ∨ ψ), dan (φ → ψ) juga rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan perangkai utama di luar semua kurung. 2. Pecah ke cabang kiri dan kanan. 3. Ulangi sampai setiap ujung berupa rumus atomis P(t₁, …, tₙ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rumus (P(a) ∧ Q(b)) → R(a, b), perangkai utamanya adalah → dengan dua anak (P(a) ∧ Q(b)) dan R(a, b); terdapat 3 atom berbeda. Latihan: Gambar pohon parse dan tentukan perangkai utama dari ¬(L(a, b) ∨ ¬G(a)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan simpul kuantor ∀x atau ∃x karena baru dipelajari di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menghubungkan sintaksis formal ke keterampilan menerjemahkan kalimat di Bab 8 (Enderton, 2001; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan negasi di dalam kurung sebagai perangkai utama padahal dilingkupi konjungsi di luar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Menerjemahkan Kalimat Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu langkah sistematis penerjemahan kalimat deklaratif Bahasa Indonesia tanpa kuantor ke dalam bahasa logika predikat beserta uji terjemahan balik.</p>

  <details>
  <summary><h3>A. Menemukan predikat inti dari struktur kalimat Bahasa Indonesia</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih pembaca memisahkan subjek, kata kerja transitif/intransitif, kata sifat, dan keterangan tempat untuk menentukan predikat inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak frasa predikat yang bersih dan menentukan aritasnya dari kalimat Bahasa Indonesia baku maupun inversi.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi S-P-O; penanganan kalimat pasif ('ditulis oleh') ke bentuk aktif terstandar; pemisahan kata bantu seperti 'adalah' dan 'merupakan'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat pasif 'b ditulis oleh a' memiliki struktur relasi yang sama dengan kalimat aktif 'a menulis b', yaitu M(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah kalimat pasif atau inversi ke susunan S-P(-O) normal. 2. Hapus kata kopula 'adalah'. 3. Rumuskan kalimat terbuka berlubang sebagai definisi predikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Novel Laskar Pelangi ditulis oleh Andrea Hirata' distandarkan menjadi 'Andrea Hirata menulis Laskar Pelangi' lalu dimodelkan M(a, l). Latihan: Ekstrak predikat dan aritas dari 'Di meja itu terletak kamus', '5 bukan bilangan genap', dan 'Peta itu digambar Rina'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan kalimat berkuantor seperti 'setiap mahasiswa' atau 'ada buku yang...' (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai dasar aritas Bab 2C untuk mengolah teks alami (Baronett, 2016; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dua predikat berbeda untuk kalimat aktif dan pasif yang sebenarnya menyatakan relasi yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan konstanta dan variabel secara konsisten</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memfokuskan tahap kedua translasi: memetakan setiap nama objek ke simbol tunggal dan mendeteksi kata ganti rujukan (anafora).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak kata ganti seperti 'ia', 'nya', atau 'tersebut' agar merujuk ke konstanta atau variabel yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Pengenalan rujukan anafora dalam kalimat majemuk; pemilihan konstanta unik; penandaan objek belum bernama sebagai variabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kata ganti 'ia' mengacu pada konstanta a yang disebut di klausa awal, keduanya wajib memakai simbol a yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Garis bawahi semua nama diri dan bilangan tertentu. 2. Petakan tiap kata ganti ke nama yang dirujuknya. 3. Daftarkan kamus konstanta sebelum menulis simbol logika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Dodi menelepon Citra sebelum ia berangkat' ambigu; jika 'ia' merujuk Dodi maka S(d, c) ∧ B(d), bila merujuk Citra maka S(d, c) ∧ B(c). Latihan: Petakan rujukan objek pada kalimat 'Budi meminjam buku dari Rani dan ia segera mengembalikannya'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori representasi wacana otomatis untuk resolving anafora.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi langkah identifikasi predikat subbab A menuju perakitan rumus pada subbab C (Magnus et al., 2025; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat konstanta baru untuk kata ganti yang jelas-jelas merujuk ke tokoh sebelumnya.</p>

  </details>

  <details>
  <summary><h3>C. Merakit rumus simbolik dengan perangkai yang tepat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengajarkan penggabungan atom predikat menjadi kalimat majemuk saat terdapat kata 'tetapi', 'maupun', 'kecuali', atau 'hanya jika'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kalimat gabungan berpredikat ke rumus logika memakai perangkai ¬, ∧, ∨, →, dan ↔ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Padanan kata hubung bahasa alami: 'tetapi/namun' → ∧; 'baik ... maupun ...' → ∧; 'tidak ... maupun ...' → ¬(...) ∧ ¬(...); 'hanya jika' → →.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola terjemahan khas: 'a bukan P maupun Q' diterjemahkan ¬P(a) ∧ ¬Q(a) (setara ¬(P(a) ∨ Q(a))).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis masing-masing klausa sebagai atom terpisah. 2. Identifikasi kata penghubung logisnya. 3. Pasang tanda kurung pengelompokan sesuai hierarki kalimat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '12 genap tetapi tidak prima' menjadi G(12) ∧ ¬P(12). Latihan: Terjemahkan 'Bima tidak menyukai kopi maupun teh' dan 'Jika Sari hadir maka Rudi juga hadir'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang pembuktian ekuivalensi hukum De Morgan (sudah dibahas di Buku 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi translasi proposisional Buku 07 dengan atom Bab 7 (Baronett, 2016; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan 'tetapi' sebagai perangkai khusus di luar ∧ atau membalik arah implikasi 'hanya jika'.</p>

  </details>

  <details>
  <summary><h3>D. Uji terjemahan balik (back-translation) untuk memeriksa akurasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan teknik validasi dua arah: membaca kembali rumus jadi secara harfiah guna mendeteksi kehilangan makna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah rumus hasil terjemahannya setara makna dengan kalimat sumber tanpa menambah asumsi tersembunyi.</p>
  <h4>Poin bahasan</h4>
  <p>Metode baca harfiah simbol per simbol; perbandingan kesetaraan makna dengan kalimat asli; pemeriksaan arah relasi dan posisi negasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus φ akurat apabila terjemahan balik harfiah dari φ menghasilkan kalimat yang setara secara kondisi kebenaran dengan teks sumber.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tutup kalimat asli sementara. 2. Baca rumus φ ke Bahasa Indonesia memakai kamus simbol. 3. Bandingkan kedua kalimat dan catat selisih sekecil apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kalimat 'Hanya Tono yang menang' tidak cukup ditulis M(t) saja karena bacaan baliknya hanya 'Tono menang', belum melarang pemain lain. Latihan: Lakukan uji terjemahan balik pada tiga rumus hasil translasi kalimat lomba debat.</p>
  <h4>Batas Cakupan</h4>
  <p>Menangani kata eksklusif 'hanya' secara umum untuk seluruh domain memerlukan kuantor di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat koreksi mandiri sebelum mengerjakan latihan translasi campuran di Bab 14 (Magnus et al., 2025; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan posisi tanda kurung sehingga jangkauan negasi melenceng.</p>

  </details>

  <details>
  <summary><h3>E. Menangani kalimat elipsis dan subjek gabungan</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membahas kalimat ringkas yang menyembunyikan pengulangan subjek atau predikat, seperti 'Rama dan Sinta belajar matematika'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurai kalimat elipsis menjadi konjungsi atom utuh agar tidak kehilangan informasi atau merusak aritas.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi subjek ganda ('a dan b adalah P'); pembedaan kolektif ('a dan b seberat 100 kg') dari distributif ('a dan b hadir').</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat distributif 'a dan b adalah P' menjadi P(a) ∧ P(b), sedangkan sifat kolektif 'a dan b berteman' menjadi T(a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah sifat berlaku pada masing-masing individu secara terpisah. 2. Jika distributif, pecah menjadi konjungsi dua atom. 3. Jika kolektif/relasional, pakai predikat dua tempat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Adi dan Nia datang tepat waktu' → T(a) ∧ T(n), tetapi 'Adi dan Nia bersaudara' → B(a, n). Latihan: Tentukan apakah kalimat berikut distributif atau kolektif lalu terjemahkan: '4 dan 6 bilangan genap', '4 dan 6 saling relatif prima', serta 'Siti dan Lala sekamar'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalimat jamak berkuantor ('semua pasangan bilangan').</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menyiapkan contoh terapan matematika pada Bab 9 (Baronett, 2016; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memodelkan relasi simetris 'a dan b saling mengenal' menjadi K(a) ∧ K(b).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Predikat dan Sifat Matematika</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempraktikkan logika predikat langsung pada tiga bidang matematika sekolah dan awal kuliah: paritas bilangan, keprimaan/komposit, serta relasi garis pada bidang.</p>

  <details>
  <summary><h3>A. Predikat paritas genap dan ganjil beserta kombinasinya</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis pasangan predikat Genap(n) dan Ganjil(n) pada ℤ serta mengevaluasi ekspresi penjumlahan dan perkalian sederhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kebenaran predikat paritas pada ekspresi bilangan bulat dan mengenali sifat saling melengkapi di ℤ.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Ganjil(n) sebagai n = 2k + 1 (atau sisa 1 modulo 2); hubungan Genap(n) ↔ ¬Ganjil(n) khusus pada domain ℤ; kegagalan pada domain ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ∈ ℤ: Genap(n) ⇔ n mod 2 = 0 dan Ganjil(n) ⇔ n mod 2 = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan n ∈ ℤ terlebih dahulu. 2. Hitung sisa bagi n terhadap 2. 3. Evaluasi atom Genap/Ganjil lalu gabungkan dengan perangkai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 15 ∈ ℤ, Ganjil(15) = B dan ¬Genap(15) = B; tetapi untuk x = 2,5 ∈ ℝ, baik Genap(2,5) maupun Ganjil(2,5) keduanya S. Latihan: Evaluasi Genap(a+b) → (Genap(a) ↔ Genap(b)) untuk pasangan (3, 5), (4, 6), dan (3, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan pembuktian aljabar umum untuk semua a, b ∈ ℤ (masuk rumpun Pembuktian Matematis).</p>
  <h4>Keterkaitan</h4>
  <p>Meluaskan Bab 5C dengan mempertemukan kedua jenis paritas dan batas domain (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ¬Genap(x) selalu berarti Ganjil(x) padahal domain sedang memakai bilangan real ℝ.</p>

  </details>

  <details>
  <summary><h3>B. Predikat prima, komposit, dan kasus istimewa bilangan 1</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedakan tiga kategori bilangan bulat positif: prima, komposit, dan unit (1), yang sering disalahpahami sebagai dikotomi dua arah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi Prima(n) dan Komposit(n) secara akurat serta menjelaskan mengapa ¬Prima(1) tidak berarti Komposit(1).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi Komposit(n): n ∈ ℤ, n &gt; 1, dan ada faktor a, b ∈ ℤ dengan 1 &lt; a, b &lt; n sehingga n = ab; trikotomi di ℤ⁺.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℤ⁺ berlaku tiga kelas saling lepas: {1}, {n | Prima(n)}, dan {n | Komposit(n)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah n ≤ 1; bila ya, Prima(n) = S dan Komposit(n) = S. 2. Jika n ≥ 2, cari pembagi d dengan 2 ≤ d ≤ ⌊√n⌋. 3. Jika ditemukan, Komposit(n) = B; jika tidak, Prima(n) = B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 1: Prima(1) = S dan Komposit(1) = S. Untuk n = 57 = 3 × 19: Prima(57) = S dan Komposit(57) = B. Latihan: Evaluasi Prima(n), Komposit(n), dan ¬Prima(n) ∧ ¬Komposit(n) untuk n ∈ {1, 2, 15, 23, 51, 87}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma uji keprimaan probabilistik (Miller-Rabin).</p>
  <h4>Keterkaitan</h4>
  <p>Menajamkan Bab 2B dengan menambahkan komplemen semantik komposit (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan ¬Prima(n) menjadi Komposit(n) tanpa mengecualikan n = 1 dan bilangan ≤ 0.</p>

  </details>

  <details>
  <summary><h3>C. Predikat keterbagian d | n dan syarat penyebut tak nol</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji relasi dua tempat HabisMembagi(d, n) dan pentingnya menjaga syarat d ≠ 0 agar tidak terjebak pembagian nol.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi relasi keterbagian pada bilangan bulat positif, negatif, dan nol dengan urutan argumen yang benar.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan baca d | n ('d membagi habis n'); keterbagian n oleh 0 vs 0 oleh n; perbedaan istilah 'faktor dari' dan 'kelipatan dari'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d, n ∈ ℤ dengan d ≠ 0, HabisMembagi(d, n) bernilai B jika dan hanya jika n = d · k untuk suatu k ∈ ℤ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa argumen pertama d: pastikan bukan 0 bila memakai definisi pembagian. 2. Cek apakah n kelipatan bulat dari d. 3. Verifikasi dengan mengalikan balik d × k = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: HabisMembagi(3, 18) = B, HabisMembagi(18, 3) = S, HabisMembagi(5, 0) = B (karena 0 = 5 × 0), sedangkan HabisMembagi(0, 5) = S. Latihan: Isi tabel nilai untuk pasangan (2, 8), (8, 2), (-4, 12), (4, 0), dan (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat transitivitas umum atau algoritma Euclidean untuk FPB.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh unggulan relasi matematis non-simetris dari Bab 6 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi pembagi dan yang dibagi atau menganggap 5 habis membagi 0 bernilai salah.</p>

  </details>

  <details>
  <summary><h3>D. Predikat geometri: sejajar dan tegak lurus pada bidang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerapkan predikat relasi binari pada garis di bidang Kartesius memakai kriteria gradien dan kasus garis vertikal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi Sejajar(ℓ₁, ℓ₂) dan TegakLurus(ℓ₁, ℓ₂) termasuk ketika salah satu atau kedua garis berbentuk vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria gradien m₁ = m₂ (dengan syarat garis berbeda atau konvensi berimpit dijelaskan tegas); kriteria m₁ · m₂ = -1; pengecualian garis vertikal x = c dan horizontal y = d.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk garis non-vertikal ℓ₁: y = m₁x + c₁ dan ℓ₂: y = m₂x + c₂, TegakLurus(ℓ₁, ℓ₂) ⇔ m₁m₂ = -1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah masing-masing garis vertikal atau tidak. 2. Jika keduanya vertikal, sejajar (bila berbeda). 3. Jika satu vertikal dan satu horizontal, tegak lurus. 4. Selain itu hitung m₁ dan m₂ lalu uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis ℓ₁: x = 3 (vertikal) dan ℓ₂: y = -2 (horizontal) menghasilkan TegakLurus(ℓ₁, ℓ₂) = B meskipun gradien ℓ₁ tak terdefinisi. Latihan: Evaluasi Sejajar dan TegakLurus untuk pasangan garis 2x + 4y = 8 dan x + 2y = 5, serta y = 3x - 1 dan x + 3y = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jarak antar garis maupun geometri ruang tiga dimensi (dirujuk ke bidang Geometri).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan fleksibilitas logika predikat pada objek non-bilangan (Enderton, 2001; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak menyatakan x = 3 dan y = 5 tegak lurus hanya karena gagal mengalikan gradiennya.</p>

  </details>

  <details>
  <summary><h3>E. Merumuskan klaim matematika sederhana ke simbol predikat</h3></summary>

  <p><strong>Catatan:</strong> Latihan sintesis merangkum terjemahan klaim bilangan dan geometri tanpa kuantor ke rumus majemuk yang siap dievaluasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan dan menilai kebenaran empat pernyataan matematika gabungan menggunakan kamus simbol terpadu.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan domain tepat (ℤ, ℤ⁺, atau himpunan garis bidang); kombinasi atom prima, paritas, keterbagian, dan gradien; pemeriksaan akhir B/S.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi rumus gabungan mengikuti urutan prioritas perangkai: ¬, ∧, ∨, →, ↔.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan domain dan predikat atom. 2. Terjemahkan klaim ke simbol. 3. Hitung nilai tiap atom lalu reduksi hingga tersisa satu nilai B atau S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jika 18 genap maka 3 membagi habis 18' → Genap(18) → HabisMembagi(3, 18) = B → B = B. Latihan: Terjemahkan dan evaluasi '9 ganjil tetapi bukan prima, dan 3 membagi habis 9' serta 'Jika 2 prima maka 2 ganjil'.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan definisi berkuantor seperti definisi limit atau kontinuitas (cakupan Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengarahkan pembaca pada relasi non-numerik yakni silsilah keluarga di Bab 10 (Rosen, 2019; Baronett, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai 'Jika 2 prima maka 2 ganjil' sebagai B karena lupa bahwa 2 adalah satu-satunya bilangan prima genap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Predikat dan Hubungan Keluarga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memodelkan struktur silsilah keluarga sebagai domain relasi nyata untuk melatih pembedaan argumen, negasi relasi, dan komposisi deskriptif tanpa kuantor.</p>

  <details>
  <summary><h3>A. Predikat orang tua: ayah dari dan ibu dari</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mendefinisikan predikat binari Ayah(x, y) dan Ibu(x, y) pada domain manusia serta aturan arah hubungan generasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan arah baca 'x adalah ayah dari y' dari 'y adalah ayah dari x' dan mengevaluasi pasangan pada data silsilah.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat asimetris dan non-refleksif; penempatan subjek generasi lebih tua di slot pertama; pemisahan jenis kelamin melalui predikat unari bila perlu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ayah(x, y) bernilai B jika dan hanya jika x berjenis kelamin laki-laki dan x orang tua biologis/resmi dari y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sepakati arah baku slot pertama sebagai orang tua dan slot kedua sebagai anak. 2. Tandai tiap pasangan pada diagram silsilah dengan panah berarah. 3. Uji apakah pasangan (a, b) sesuai arah panah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Hendra ayah dari Dara, maka Ayah(hendra, dara) = B, Ayah(dara, hendra) = S, dan Ayah(hendra, hendra) = S. Latihan: Dari silsilah tiga generasi (6 orang), tuliskan seluruh pasangan benar untuk Ayah(x, y) dan Ibu(x, y).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merumuskan aturan rekursif leluhur (ancestor) secara umum karena memerlukan induksi atau logika orde lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data silsilah dasar yang dipakai ulang di subbab B–E (Baronett, 2016; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca Ayah(a, b) sebagai 'ayahnya a adalah b' padahal definisi baku menyatakan 'a adalah ayah dari b'.</p>

  </details>

  <details>
  <summary><h3>B. Predikat saudara: kakak dari dan adik dari</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengkaji relasi intragenerasi Kakak(x, y) yang menggabungkan syarat kesamaan orang tua dengan perbandingan usia.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi Kakak(x, y), Adik(x, y), dan hubungan terbaliknya pada anggota keluarga kandung.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan Kakak(x, y) dari Saudara(x, y); kesetaraan Kakak(a, b) ↔ Adik(b, a) untuk kasus tanpa kembar identik waktu lahir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan usia U(x), Kakak(a, b) bernilai B bila a dan b bersaudara kandung serta a lahir lebih dahulu daripada b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kedua objek berbagi orang tua. 2. Bandingkan urutan kelahiran keduanya. 3. Periksa kembali bahwa Kakak(a, a) selalu S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Tari lahir 2002 dan Bimo lahir 2005 (sekandung), maka Kakak(tari, bimo) = B dan Adik(bimo, tari) = B, namun Kakak(bimo, tari) = S. Latihan: Evaluasi empat pasangan atas keluarga dengan tiga anak (tahun lahir 1999, 2003, 2007).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas saudara tiri atau angkat secara hukum kecuali dinyatakan tegas dalam kamus domain.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih komparasi relasi asimetris yang terbalik (converse relation) (Enderton, 2001; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap relasi 'kakak dari' sama dengan 'saudara dari' sehingga memperlakukannya simetris.</p>

  </details>

  <details>
  <summary><h3>C. Membaca pohon silsilah tiga generasi ke himpunan fakta</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih konversi grafik pohon silsilah visual menjadi basis fakta (fact base) berisi daftar rumus atomis tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun basis fakta lengkap dari diagram keluarga tanpa satu pun relasi inti yang terlewat atau berbalik arah.</p>
  <h4>Poin bahasan</h4>
  <p>Ekstraksi pasangan berarah dari garis vertikal (orang tua–anak) dan garis horizontal (pasangan); penamaan konstanta singkat tanpa bentrok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis fakta adalah himpunan terbatas {φ₁, φ₂, …, φₘ} berisi rumus atomis tertutup yang dianggap bernilai B pada model tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua simpul orang sebagai konstanta. 2. Baca setiap garis hubungan satu per satu menjadi atom tertutup. 3. Hitung ulang jumlah tepi diagram dibanding jumlah fakta yang ditulis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pohon keluarga Hadi &amp; Wati (orang tua) → Rafi &amp; Sinta (anak) menghasilkan 4 fakta OrangTua, 2 fakta Pasangan, dan 2 fakta Saudara. Latihan: Ubah pohon keluarga tiga generasi dengan 7 anggota menjadi daftar fakta atomis terstruktur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bahasa pemrograman logika Prolog secara sintaktis (cukup intuisi basis fakta).</p>
  <h4>Keterkaitan</h4>
  <p>Mengenalkan gagasan interpretasi berhingga yang menjadi jembatan ke Bab 11 dan Bab 16 (Huth & Ryan, 2004; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis fakta 'Paman' atau 'Kakek' secara salah generasi akibat lupa melacak dua langkah panah vertikal.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun deskripsi hubungan turunan tanpa kuantor</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara mengekspresikan fakta kakek atau bibi untuk individu tertentu memakai perantara bernama eksplisit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis konjungsi atom seperti Ayah(k, p) ∧ Ibu(p, c) untuk menjelaskan mengapa k adalah kakek c pada suatu model.</p>
  <h4>Poin bahasan</h4>
  <p>Peran simpul perantara bernama; perbedaan menuliskan 'k adalah ayah dari p dan p adalah ibu dari c' versus definisi umum kakek.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga konstanta spesifik k, p, c: fakta 'k kakek dari c lewat p' dinyatakan Ayah(k, p) ∧ (Ayah(p, c) ∨ Ibu(p, c)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari simpul perantara p di antara k dan c pada silsilah. 2. Tulis dua atom yang menyambungkan k→p dan p→c. 3. Gabungkan dengan ∧ lalu evaluasi pada basis fakta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui Ayah(surya, dewi) = B dan Ibu(dewi, arif) = B; maka rantai Ayah(surya, dewi) ∧ Ibu(dewi, arif) bernilai B, membenarkan Surya sebagai kakek Arif. Latihan: Susun rantai fakta serupa untuk membuktikan hubungan paman dan sepupu pada data subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendefinisikan aturan umum ∀x∀y(Kakek(x, y) ↔ ∃z(...)) karena kuantor berada di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi mengapa kuantor eksistensial akan sangat membantu pada Buku 09 (Magnus et al., 2025; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengasumsikan perantara z sebagai variabel bebas yang langsung bernilai benar tanpa mengikatnya.</p>

  </details>

  <details>
  <summary><h3>E. Audit konsistensi basis fakta keluarga</h3></summary>

  <p><strong>Catatan:</strong> Latihan penutup bab menguji kemampuan menemukan kontradiksi biologis atau usia pada sekumpulan pernyataan predikat keluarga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketidakkonsistenan seperti siklus orang tua atau konflik kakak-adik di dalam sebuah daftar fakta.</p>
  <h4>Poin bahasan</h4>
  <p>Uji anti-siklus generasi (Ayah(a, b) ∧ Ayah(b, a)); uji keunikan jenis kelamin pada predikat Ayah vs Ibu; uji konsistensi urutan lahir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis fakta konsisten bila tidak memuat dua atom atau implikasi yang berujung pada kontradiksi B ∧ S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar ulang diagram panah dari daftar fakta mentah. 2. Cari panah dua arah pada relasi asimetris atau lingkaran tertutup. 3. Laporkan pasangan fakta yang saling bertentangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ditemukan Ayah(r, s) = B, Ayah(s, t) = B, dan Ayah(t, r) = B membentuk siklus 3 generasi yang mustahil. Latihan: Temukan dua kontradiksi tersembunyi pada basis fakta berisi 8 pernyataan keluarga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan algoritma pendeteksi siklus graf DFS secara komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan memperkenalkan konsep himpunan kebenaran formal pada Bab 11 (Baronett, 2016; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima fakta 'Ayah(a, b)' dan 'Ibu(a, b)' sekaligus benar pada model konvensional tanpa menandainya konflik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Himpunan Kebenaran Predikat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan predikat satu tempat dan dua tempat ke dalam himpunan bagian dari domain (truth set), serta mengaitkan operasi logika dengan operasi himpunan.</p>

  <details>
  <summary><h3>A. Definisi himpunan kebenaran dari suatu predikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mendefinisikan himpunan kebenaran (truth set) sebagai kumpulan seluruh anggota domain yang membuat predikat bernilai benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan himpunan kebenaran sebuah predikat dalam notasi pembentuk himpunan {x ∈ D | P(x)}.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi pembentuk himpunan; sifat T(P) ⊆ D; keterkaitan langsung dengan tabel evaluasi Bab 2E.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan kebenaran P pada domain D didefinisikan sebagai T(P) = {x ∈ D | P(x) = B}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan domain D. 2. Uji setiap x ∈ D pada predikat P(x). 3. Kumpulkan seluruh x yang menghasilkan B ke dalam kurung kurawal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {1, 2, 3, 4, 5, 6}, jika P(x): 'x membagi habis 6', maka T(P) = {1, 2, 3, 6}. Latihan: Tentukan himpunan kebenaran untuk Q(x): 'x² - 9 = 0' pada domain ℕ dan domain ℤ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kardinalitas himpunan tak hingga seperti ℵ₀.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan daftar nilai B/S pada Bab 5B ke bahasa teori himpunan baku (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai di luar domain (seperti -3 saat D = ℕ) ke dalam himpunan kebenaran.</p>

  </details>

  <details>
  <summary><h3>B. Himpunan kebenaran kosong dan himpunan penuh</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menganalisis dua kasus ekstrem: saat tak satu pun anggota domain memenuhi predikat (∅) dan saat seluruh anggota memenuhinya (D).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kondisi yang menghasilkan T(P) = ∅ dan T(P) = D tanpa bingung membedakannya dari kegagalan sintaksis.</p>
  <h4>Poin bahasan</h4>
  <p>Predikat tak terpenuhi pada domain tertentu (kontradiktif lokal); predikat selalu benar pada domain (tautologis lokal); perbedaan {∅} dan ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T(P) = ∅ berarti tak ada a ∈ D dengan P(a) = B; T(P) = D berarti setiap a ∈ D memenuhi P(a) = B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa syarat batas domain terhadap rumus predikat. 2. Cari apakah ada setidaknya satu saksi (witness) atau satu penyangkal. 3. Simpulkan ∅, D, atau himpunan bagian sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {x ∈ ℤ | x &gt; 0}, P(x): 'x &lt; 0' menghasilkan T(P) = ∅, sedangkan Q(x): 'x ≥ 1' menghasilkan T(Q) = D. Latihan: Tentukan mana dari empat predikat pada D = {2, 4, 6, 8} yang menghasilkan ∅ dan mana yang menghasilkan D.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menulis simbol ∀x P(x) atau ¬∃x P(x) yang menjadi bahasan utama Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan semantik langsung menuju konsep kuantor di Buku 09 (Epp, 2020; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis himpunan kosong sebagai {0} atau {∅} alih-alih ∅.</p>

  </details>

  <details>
  <summary><h3>C. Operasi logika sebagai irisan, gabungan, dan komplemen</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan padanan isomorfis antara perangkai logika (∧, ∨, ¬) pada predikat dan operasi himpunan (∩, ∪, komplemen).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung T(P ∧ Q), T(P ∨ Q), dan T(¬P) langsung dari T(P) dan T(Q) tanpa mengevaluasi ulang seluruh domain.</p>
  <h4>Poin bahasan</h4>
  <p>Korespondensi T(P ∧ Q) = T(P) ∩ T(Q), T(P ∨ Q) = T(P) ∪ T(Q), dan T(¬P) = D \ T(P); visualisasi diagram Venn sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang predikat unari P dan Q pada D: T(P ∧ Q) = T(P) ∩ T(Q); T(P ∨ Q) = T(P) ∪ T(Q); T(¬P) = D \ T(P).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan dulu T(P) dan T(Q) sebagai himpunan bagian D. 2. Lakukan irisan untuk ∧, gabungan untuk ∨, dan selisih dari D untuk ¬. 3. Verifikasi satu elemen sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {1..6}, jika T(P) = {2, 4, 6} dan T(Q) = {3, 6}, maka T(P ∧ Q) = {6}, T(P ∨ Q) = {2, 3, 4, 6}, dan T(¬P) = {1, 3, 5}. Latihan: Hitung T(¬(P ∨ Q)) dan T(P ∧ ¬Q) dari himpunan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian hukum aljabar himpunan secara aksiomatis (rumpun Teori Himpunan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perangkai Bab 5D dengan representasi ekstensional (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil komplemen T(¬P) terhadap seluruh ℤ padahal domain soal terbatas pada {1..6}.</p>

  </details>

  <details>
  <summary><h3>D. Himpunan kebenaran untuk predikat dua tempat (pasangan terurut)</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperluas konsep himpunan kebenaran ke relasi binari sebagai himpunan bagian produk Kartesius D₁ × D₂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar seluruh pasangan terurut dalam T(R) ⊆ D₁ × D₂ untuk domain berhingga kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Ekstensi relasi sebagai himpunan pasangan (a, b); urutan elemen dalam kurung biasa (a, b) ≠ (b, a); penghitungan kardinalitas |T(R)|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan kebenaran relasi binari R adalah T(R) = {(x, y) ∈ D₁ × D₂ | R(x, y) = B}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun semua pasangan berurutan (a, b) dari D₁ × D₂. 2. Saring pasangan yang memenuhi R(a, b). 3. Tulis hasilnya sebagai himpunan pasangan terurut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {1, 2, 3} dengan R(x, y): 'x &lt; y', maka T(R) = {(1,2), (1,3), (2,3)} sehingga |T(R)| = 3. Latihan: Tentukan T(R) untuk R(x, y): 'x + y = 4' pada D = {1, 2, 3, 4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat komposisi relasi R ∘ S atau penutup transitif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan pandangan ekstensional dari matriks relasi Bab 6D (Enderton, 2001; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kurung kurawal {1, 2} alih-alih kurung pasangan terurut (1, 2) sehingga urutan hilang.</p>

  </details>

  <details>
  <summary><h3>E. Menguji kesetaraan dua predikat melalui himpunan kebenaran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memakai perbandingan himpunan kebenaran untuk memastikan apakah dua ekspresi predikat yang berbeda bentuk memiliki arti ekstensional sama pada domain D.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan atau menyangkal kesetaraan dua predikat pada domain uji dengan membandingkan T(P) dan T(Q).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep ekuivalensi ekstensional pada domain D; pencarian elemen pembeda di selisih simetris T(P) Δ T(Q).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua predikat P dan Q setara secara ekstensional pada domain D jika dan hanya jika T(P) = T(Q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung T(P) dan T(Q) secara terpisah pada D. 2. Bandingkan anggota keduanya. 3. Jika berbeda, sebutkan minimal satu elemen saksi yang ada di satu himpunan tetapi tidak di himpunan lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {0, 1, 2, 3}, P(x): 'x² = x' memiliki T(P) = {0, 1} dan Q(x): 'x ≤ 1' memiliki T(Q) = {0, 1} sehingga setara di D; namun jika D diperluas ke {-1, 0, 1}, Q(-1) = B sedangkan P(-1) = S. Latihan: Uji kesetaraan 'x &gt; 2' dan 'x ≥ 3' pada D = ℤ dan D = ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesetaraan logis universal yang menuntut T(P) = T(Q) di seluruh struktur mungkin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali ketergantungan domain Bab 4C dengan analisis ekstensional (Huth & Ryan, 2004; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'x &gt; 2' dan 'x ≥ 3' selalu setara tanpa memperhatikan apakah domainnya ℤ atau ℝ.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kelengkapan anggota himpunan kebenaran</h3></summary>

  <p><strong>Catatan:</strong> Latihan verifikasi ini mencegah pembaca kehilangan anggota yang memenuhi atau menyusupkan anggota yang salah ke dalam T(P).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit kandidat himpunan kebenaran terhadap aturan predikat dan memperbaiki elemen yang keliru.</p>
  <h4>Poin bahasan</h4>
  <p>Audit dua arah: soundness (semua elemen dalam daftar benar) dan completeness (tidak ada elemen domain benar yang tertinggal).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim S = T(P) tepat jika (i) ∀a ∈ S, P(a) = B dan (ii) ∀a ∈ D \ S, P(a) = S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji setiap elemen di dalam kandidat S (cek tak ada penyusup). 2. Uji setiap elemen di komplemen D \ S (cek tak ada yang tertinggal). 3. Perbaiki daftar S bila salah satu uji gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk D = {-3..3} dan P(x): '|x| ≥ 2', kandidat {-3, 2, 3} gagal uji kelengkapan karena -2 tertinggal; hasil sahnya {-3, -2, 2, 3}. Latihan: Audit tiga kandidat himpunan kebenaran untuk predikat kuadrat dan nilai mutlak.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit domain berhingga yang bisa diperiksa manual satu per satu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan mempersiapkan perbedaan kalimat terbuka dari tertutup pada Bab 12 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa bahwa elemen di daftar benar tanpa mengecek elemen domain yang terlupakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Predikat Tanpa Isi dan Variabel Bebas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara khusus kalimat terbuka (open sentence), identifikasi variabel bebas, serta mekanisme substitusi atau penugasan nilai untuk menutup kalimat tersebut.</p>

  <details>
  <summary><h3>A. Mengenali kemunculan variabel bebas dalam rumus</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menjelaskan ciri variabel bebas (free variable) pada bahasa tanpa kuantor dan himpunan FV(φ) dari sebuah rumus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar seluruh variabel bebas yang muncul pada rumus atomis maupun majemuk.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi himpunan variabel bebas FV(φ); pengamatan bahwa tanpa kuantor, setiap variabel individu yang muncul berstatus bebas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara rekursif (tanpa kuantor): FV(P(t₁,…,tₙ)) = semua variabel di {t₁,…,tₙ}; FV(¬φ) = FV(φ); FV(φ ⋆ ψ) = FV(φ) ∪ FV(ψ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai seluruh term di dalam setiap atom rumus. 2. Abaikan konstanta. 3. Kumpulkan semua variabel unik sebagai FV(φ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk φ = R(a, x) → (P(y) ∧ ¬Q(x)), maka FV(φ) = {x, y}. Latihan: Tentukan FV(φ) untuk empat rumus majemuk yang mencampur konstanta a, b, c dan variabel x, y, z.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan pengikatan variabel oleh kuantor ∀/∃ (yang mengurangi FV) dipelajari penuh di Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan perbedaan ekspresi terbuka/tertutup dari Bab 3C (Enderton, 2001; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung konstanta seperti a atau b ke dalam himpunan variabel bebas.</p>

  </details>

  <details>
  <summary><h3>B. Hakikat kalimat terbuka: bermakna namun belum bernilai</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menegaskan perbedaan krusial antara kalimat yang bermakna secara tata bahasa tetapi tidak bisa diberi label B/S selama variabel bebasnya belum diisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa kalimat terbuka seperti 'x adalah ibu kota negara' tidak memiliki nilai kebenaran tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan kalimat terbuka vs proposisi tertutup; contoh persamaan aljabar 'x + 3 = 7' sebagai kalimat terbuka; ketergantungan nilai pada penugasan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi φ adalah kalimat terbuka jika FV(φ) ≠ ∅, dan kalimat tertutup (sentence) jika FV(φ) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung himpunan FV(φ). 2. Jika kosong, nilai kebenaran dapat ditentukan pada interpretasi. 3. Jika tidak kosong, tandai sebagai kalimat terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'x + 3 = 7' terbuka (bisa B untuk x = 4, S untuk x = 2); '4 + 3 = 7' tertutup dan bernilai B. Latihan: Kelompokkan enam kalimat matematika dan sehari-hari ke dalam terbuka atau tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode pencarian akar persamaan polinomial.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan kesalahpahaman klasik yang juga dikaji ulang pada Bab 13A (Epp, 2020; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab 'benar' atau 'salah' pada persamaan 'x + 3 = 7' sebelum nilai x diberikan.</p>

  </details>

  <details>
  <summary><h3>C. Penugasan variabel (variable assignment) pada domain</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkenalkan fungsi penugasan s: Var → D yang memberi nilai sementara pada setiap variabel bebas sehingga kalimat terbuka dapat dievaluasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kebenaran kalimat terbuka terhadap berbagai fungsi penugasan s₁, s₂ yang berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi penugasan s = {x ↦ 3, y ↦ 5}; evaluasi serentak seluruh kemunculan variabel; pengaruh perubahan nilai satu variabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ terbuka dengan FV(φ) ⊆ dom(s), maka nilai kebenaran φ[s] diperoleh dengan mengganti tiap x ∈ FV(φ) oleh s(x) ∈ D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis tabel pasangan variabel → nilai dari penugasan s. 2. Substitusikan serentak seluruh variabel di dalam φ. 3. Evaluasi atom dan perangkai sampai selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = ℤ, untuk φ = (x &lt; y) ∧ G(y) dengan G(n): 'n genap', penugasan s₁ = {x↦2, y↦6} menghasilkan B, sedangkan s₂ = {x↦2, y↦5} menghasilkan S. Latihan: Evaluasi φ untuk tiga penugasan berbeda atas domain {1, 2, 3, 4, 5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembaruan penugasan s[x ↦ d] dalam definisi semantik Tarski untuk kuantor (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan formal bagi substitusi pada subbab D dan pemanggilan fungsi di Bab 16 (Enderton, 2001; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti x di atom pertama dengan 2 lalu mengganti x di atom kedua dengan 5 dalam satu penugasan.</p>

  </details>

  <details>
  <summary><h3>D. Substitusi konstanta untuk menutup kalimat terbuka</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mempraktikkan notasi substitusi sintaktis φ[x := a] yang menggantikan seluruh kemunculan variabel bebas x dengan konstanta a.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan substitusi seragam dan menjelaskan beda substitusi tunggal dari substitusi simultan.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi φ[x := a]; substitusi bertahap pada dua variabel (x dulu, lalu y); kasus penggantian variabel tak ada dalam FV(φ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi φ[x := a] mengganti setiap kemunculan bebas x di dalam φ oleh konstanta a tanpa mengubah variabel lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sorot seluruh kemunculan x pada φ. 2. Ganti setiap sorotan dengan a. 3. Periksa kembali apakah FV berkurang tepat satu anggota.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika φ = L(x, y) ∧ P(x), maka φ[x := 4] = L(4, y) ∧ P(4) masih terbuka di y, lalu (φ[x := 4])[y := 9] = L(4, 9) ∧ P(4) tertutup. Latihan: Lakukan substitusi berurutan pada tiga rumus dua variabel dan evaluasi hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isu 'variable capture' saat substitusi menembus kuantor (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan penugasan semantik subbab C (Huth & Ryan, 2004; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengganti kemunculan pertama variabel x dan membiarkan kemunculan berikutnya tetap berupa x.</p>

  </details>

  <details>
  <summary><h3>E. Latihan menutup kalimat terbuka menjadi proposisi teruji</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengintegrasikan penentuan FV, pemilihan konstanta dalam domain, substitusi, dan evaluasi nilai akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kalimat terbuka bervariabel ganda menjadi kalimat tertutup yang bernilai B sekaligus yang bernilai S.</p>
  <h4>Poin bahasan</h4>
  <p>Pencarian penugasan pembuat-benar (satisfying assignment) dan penugasan pembuat-salah (falsifying assignment); pengecekan keanggotaan domain.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah penugasan s disebut memenuhi φ (ditulis s ⊨ φ) bila hasil substitusi φ[s] bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar FV(φ). 2. Rancang nilai konstanta dari D yang diprediksi menghasilkan B lalu buktikan dengan evaluasi. 3. Rancang nilai lain yang menghasilkan S dan buktikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {1, 2, 3, 4}, φ = (x ≠ y) ∧ (x + y = 5) dipenuhi oleh s = {x↦2, y↦3} (B) dan digagalkan oleh s = {x↦1, y↦1} (S). Latihan: Cari satu penugasan B dan satu penugasan S untuk tiga kalimat terbuka dua variabel pada D = ℤ.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas algoritma SAT solver atau pencarian otomatis ruang penugasan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan mengantarkan pembaca ke audit kesalahan umum di Bab 13 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai di luar domain D demi memaksakan kalimat terbuka menjadi benar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dalam Logika Predikat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengumpulkan jebakan konseptual dan sintaktis yang paling kerap muncul saat pemula beralih dari logika proposisional ke predikat, lengkap dengan protokol koreksi cepat.</p>

  <details>
  <summary><h3>A. Kekeliruan menganggap predikat terbuka sudah bernilai</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengulas sumber miskonsepsi ketika pembaca langsung melabeli P(x) sebagai benar atau salah tanpa substitusi atau konteks domain.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki klaim premature yang menilai kalimat terbuka sebagai proposisi.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan psikologis dari kebiasaan aljabar sekolah; pembedaan identitas aljabar vs kalimat terbuka biasa; cara menyatakan jawaban sah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi P(x) dengan variabel bebas x tidak memiliki nilai di {B, S} sampai diberikan substitusi a ∈ D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah masih terdapat variabel bebas di rumus. 2. Jika ada, tolak label B/S tunggal. 3. Ganti jawaban menjadi 'kalimat terbuka; bernilai B untuk ... dan S untuk ...'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjawab 'Salah' untuk P(x): 'x habis dibagi 5' adalah keliru; jawaban tepat: terbuka (B untuk x = 10, S untuk x = 7). Latihan: Koreksi empat jawaban siswa yang langsung melabeli kalimat terbuka sebagai benar atau salah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantifikasi implisit dalam teorema matematika (dibahas pada Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali konsep Bab 12B dengan diagnosis error praktis (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memberi nilai tunggal 'Salah' hanya karena menemukan satu contoh yang tidak memenuhi.</p>

  </details>

  <details>
  <summary><h3>B. Kekeliruan melalaikan atau salah memilih domain</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah kasus di mana jawaban soal berubah total akibat domain tersembunyi tidak ditulis atau keliru dipilih.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menelusuri kontradiksi jawaban antar-pembaca yang berasal dari asumsi domain yang berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Konflik ℕ vs ℤ vs ℝ pada operasi akar, pembagian, dan ketaksamaan; kewajiban menyatakan D di awal solusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (P, D₁) dan (P, D₂) adalah dua fungsi pernyataan berbeda apabila D₁ ≠ D₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari apakah soal menyebutkan himpunan semesta secara eksplisit. 2. Jika berbeda antara dua jawaban, bandingkan elemen penyebab selisih. 3. Tetapkan domain baku sebelum memutuskan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 'x² = 2 tak punya solusi' benar di ℚ tetapi salah di ℝ. Latihan: Temukan dua jawaban bertentangan yang keduanya 'benar' tergantung domainnya untuk 'x + 5 = 2' dan 'x membagi 6'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas semantik model non-standar dalam logika tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali disiplin Bab 4 pada situasi pemecahan soal nyata (Enderton, 2001; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis himpunan kebenaran tanpa mencantumkan domain asal tempat elemen diambil.</p>

  </details>

  <details>
  <summary><h3>C. Tertukarnya urutan argumen pada relasi tak simetris</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah galat klasik membalik posisi (x, y) pada predikat seperti 'lebih besar', 'membagi habis', 'ayah dari', atau 'mengirim ke'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap pembalikan argumen melalui uji baca kalimat harfiah dan substitusi angka tak simetris.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan R(a, b) dan R(b, a); daftar relasi rawan terbalik dalam matematika dan bahasa sehari-hari; penggunaan uji sampel ekstrem.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk relasi tak simetris R, secara umum R(a, b) tidak ekuivalen dengan R(b, a).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca definisi kamus simbol R(x, y) persis kata demi kata. 2. Ganti x dengan argumen kiri dan y dengan argumen kanan secara mekanis. 3. Cek apakah kalimat hasilnya cocok dengan soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika M(x, y) = 'x membagi y', maka menerjemahkan '15 kelipatan 3' menjadi M(15, 3) terbalik; yang benar adalah M(3, 15). Latihan: Deteksi dan perbaiki pembalikan argumen pada lima contoh relasi bilangan dan keluarga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas relasi terner penuh untuk seluruh transformasi permutasi argumen.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pelajaran urutan argumen dari Bab 6B dan Bab 9C (Baronett, 2016; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan kalimat berdasarkan urutan muncul kata di soal tanpa memeriksa kalimat aktif/pasif.</p>

  </details>

  <details>
  <summary><h3>D. Salah tempat perangkai di dalam tanda kurung predikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini mengoreksi kebiasaan memasukkan kata sambung 'dan', 'atau', serta tanda negasi langsung ke dalam slot argumen predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merombak ekspresi tidak gramatikal seperti G(2 ∧ 4) atau P(¬a) menjadi rumus predikat majemuk yang sah.</p>
  <h4>Poin bahasan</h4>
  <p>Batas tegas antara term (objek) dan formula (pernyataan); distribusi ulang klausa ke beberapa atom predikat terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perangkai ¬, ∧, ∨, → hanya menghubungkan rumus dengan rumus, bukan objek dengan objek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari tanda perangkai di dalam tanda kurung predikat. 2. Pecah predikat menjadi beberapa salinan sesuai jumlah konstanta. 3. Pindahkan perangkai ke luar kurung sebagai penghubung antar-atom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: '3 dan 7 adalah ganjil' ditulis G(3) ∧ G(7), bukan G(3 ∧ 7). Latihan: Perbaiki empat rumus cacat sintaktis: Prima(5 ∨ 7), ¬(a), L(a, ¬b), dan (Genap ∧ Prima)(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas operasi bitwise pada bahasa pemrograman yang memang memakai simbol serupa.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang aturan sintaksis Bab 7D dengan pola pemulihan cepat (Huth & Ryan, 2004; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanda ∧ dalam kurung sah sebagai singkatan resmi bagi dua objek sekaligus.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa diagnostik empat langkah sebelum finalisasi</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merangkum protokol audit mandiri untuk memeriksa setiap hasil translasi dan evaluasi sebelum diserahkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan empat cek berurutan (Domain, Aritas/Urutan, Variabel Bebas, Sintaksis) pada jawaban sendiri.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist Domain; Checklist Aritas &amp; Urutan; Checklist Status Terbuka/Tertutup; Checklist Terjemahan Balik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah solusi logika predikat layak dikumpulkan bila lolos keempat pos pemeriksaan tanpa pengecualian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan D eksplisit dan tak kosong. 2. Pastikan aritas dan urutan tiap atom sesuai kamus. 3. Pastikan tak ada variabel bebas yang dilabeli B/S. 4. Lakukan uji baca balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penerapan checklist pada jawaban 'Prima(9, 11) = S' langsung menangkap dua galat sekaligus: salah aritas (Prima beraritas 1) dan salah format gabungan. Latihan: Gunakan checklist empat langkah untuk menilai tiga lembar jawaban simulasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan auditor pembuktian formal untuk teorema berkuantor (Buku 09–14).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mempersiapkan latihan translasi campuran di Bab 14 (Magnus et al., 2025; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah terjemahan balik karena merasa simbol sudah terlihat rapi secara visual.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Menerjemahkan Lintas Konteks</h2></summary>

<p><strong>Catatan:</strong> Bab ini merupakan bengkel latihan intensif yang menggabungkan penerjemahan predikat satu tempat, dua tempat, dan kalimat majemuk tanpa kuantor disertai kunci pembahasan bertahap.</p>

  <details>
  <summary><h3>A. Paket latihan predikat satu tempat lintas bidang</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menyajikan soal translasi kalimat sifat tunggal dari konteks astronomi, biologi, kimia, dan aritmetika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang kamus simbol ringkas dan menerjemahkan enam kalimat unari beserta negasinya secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan subjek dan sifat teknis; penanganan negasi kata depan ('non-', 'bukan', 'tidak'); evaluasi jika fakta tersedia.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Negasi sifat 'a bukan P' diterjemahkan ¬P(a) selama predikat P telah didefinisikan positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat kamus konstanta dan predikat unari. 2. Tandai kata penyangkal. 3. Tulis rumus simbolik dan periksa kembali keabsahan sintaktisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Helium bukan logam' menjadi ¬L(he) dengan L(x) = 'x adalah logam'. Latihan: Terjemahkan lima kalimat: 'Pluto bukan planet utama', '23 bilangan ganjil', 'Air bukan senyawa ionik', 'Segitiga sama kaki tidak selalu sama sisi', dan '1997 bukan tahun kabisat'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan kuantor pada kalimat kategoris umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih konsistensi Bab 5 dan Bab 8 pada kosakata lintas disiplin (Baronett, 2016; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan kata 'bukan logam' sebagai predikat baru B(x) padahal negasi ¬L(x) sudah tersedia di kamus.</p>

  </details>

  <details>
  <summary><h3>B. Paket latihan predikat dua tempat dan tiga tempat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menantang pembaca menyusun rumus relasional dengan memperhatikan arah panah aktif-pasif serta urutan argumen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan enam kalimat berelasi binari dan ternari secara presisi termasuk kalimat pasif.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi pasif ke aktif; penataan posisi argumen ke-1, ke-2, ke-3; pembedaan relasi satu arah dan timbal balik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi ternari seperti K(x, y, z) = 'x mengirim paket y ke z' mewajibkan pengisian ketiga slot secara berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Standarkan kalimat ke pola aktif. 2. Tetapkan definisi urutan argumen eksplisit. 3. Rakit atom relasional lalu cek setiap posisi term.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Surat undangan dikirimkan Dina kepada Raka' → K(dina, undangan, raka). Latihan: Terjemahkan lima kalimat relasional tentang transaksi perbankan, rute kereta, dan peringkat turnamen catur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi relasi ternari menjadi beberapa relasi binari.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 6 dan Bab 7C pada variasi konteks nyata (Magnus et al., 2025; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan objek langsung dan penerima pada posisi terbalik dibanding definisi kamus.</p>

  </details>

  <details>
  <summary><h3>C. Paket latihan kalimat majemuk campuran berpredikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memadukan predikat unari, binari, rujukan kata ganti, dan seluruh perangkai proposisional dalam satu kalimat panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah kalimat kompleks menjadi struktur logika bercabang dengan tanda kurung pengelompokan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan prioritas perangkai; pemetaan kata 'kecuali jika', 'hanya bila', 'baik ... maupun ...'; penyatuan atom berulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ungkapan 'P(a) kecuali jika Q(b)' dimodelkan sebagai ¬Q(b) → P(a) (setara P(a) ∨ Q(b)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan klausa utama dari anak kalimat syarat. 2. Konversi tiap klausa menjadi atom. 3. Susun kembali dengan perangkai serta tanda kurung eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Bila Reza lebih tua dari Tio dan Tio tidak hadir, maka Reza menggantikannya' → (Tua(r, t) ∧ ¬H(t)) → G(r, t). Latihan: Terjemahkan empat kalimat bersyarat ganda dari skenario administrasi kampus.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memakai simbol kuantor untuk pernyataan 'siapa pun yang hadir'.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 8C–E ke tingkat kompleksitas menengah (Baronett, 2016; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda kurung sehingga (P ∧ Q) → R tertukar maknanya dengan P ∧ (Q → R).</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan bertahap dan perbandingan variasi jawaban sah</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membedah kunci jawaban dari latihan sebelumnya sekaligus memperlihatkan bahwa dua penulisan simbolik bisa sama-sama sah bila ekuivalen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai mengapa suatu alternatif terjemahan diterima (ekuivalen) atau ditolak (melenceng makna).</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan ¬P(a) ∧ ¬Q(a) dengan ¬(P(a) ∨ Q(a)); penamaan konstanta bebas selama konsisten; uji kesetaraan tabel kebenaran lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua rumus terjemahan φ dan ψ atas atom yang sama sah dipilih keduanya apabila φ ↔ ψ merupakan tautologi proposisional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil dua versi jawaban berbeda atas kalimat yang sama. 2. Pastikan kamus simbolnya identik. 3. Uji kesetaraan dengan tabel kebenaran atau terjemahan balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ani tidak lulus maupun hadir' sah ditulis ¬L(a) ∧ ¬H(a) maupun ¬(L(a) ∨ H(a)), tetapi salah bila ditulis ¬(L(a) ∧ H(a)). Latihan: Tentukan mana pasangan rumus alternatif berikut yang ekuivalen dan mana yang tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian derivasi deduksi alami untuk ekuivalensi tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali keterampilan ekuivalensi Buku 07 untuk menilai jawaban Bab 14A–C (Epp, 2020; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak jawaban yang benar hanya karena urutan penulisan konjungsi Q(b) ∧ P(a) berbeda dari kunci P(a) ∧ Q(b).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi waktu dan ketepatan translasi mandiri</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup bab memuat rubrik penilaian mandiri agar pembaca dapat mengukur kesiapannya sebelum maju ke Bab 15.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor akurasi translasi memakai empat kriteria rubrik dan mengidentifikasi jenis kesalahan dominannya.</p>
  <h4>Poin bahasan</h4>
  <p>Rubrik 4 dimensi (kamus, aritas/urutan, perangkai/kurung, uji balik); target ketuntasan minimal 80%; pencatatan pola galat pribadi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor tiap soal = jumlah dimensi terpenuhi dari 4; ketuntasan bab tercapai jika rata-rata ≥ 3,2/4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kerjakan 5 soal campuran tanpa membuka catatan. 2. Nilai tiap jawaban dengan rubrik 4 dimensi. 3. Ulangi subbab terkait untuk dimensi dengan skor terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siswa yang selalu benar pada perangkai tetapi keliru dua kali pada urutan argumen langsung diarahkan meninjau ulang Bab 6B dan Bab 13C. Latihan: Terapkan rubrik pada paket evaluasi mandiri 5 soal di akhir bab.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan soal berkuantor yang baru akan diuji pada Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka jembatan transisi formal dari proposisional ke predikat di Bab 15 (Rosen, 2019; Baronett, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa kecocokan huruf dengan kunci tanpa menilai konsistensi kamus simbol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Transisi dari Proposisional ke Predikat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mensintesis ulang seluruh keterhubungan antara logika proposisional (Buku 07) dan logika predikat dasar melalui teknik dekomposisi atom dan evaluasi hibrida.</p>

  <details>
  <summary><h3>A. Mengurai ulang huruf proposisi menjadi atom predikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan prosedur sistematis membuka kotak hitam huruf proposisi p, q, r menjadi struktur P(a) atau R(a, b).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan rumus proposisional yang sudah ada ke tingkat predikat tanpa mengubah kerangka perangkainya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan penggantian seragam p ↦ P(a); pelestarian struktur pohon parse luar; identifikasi predikat bersama antar-huruf.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ(p, q) adalah rumus proposisional dan p ↦ α, q ↦ β memetakan huruf ke atom predikat, maka φ(α, β) mewarisi kerangka kebenaran φ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan seluruh perangkai dan tanda kurung asli. 2. Ganti setiap huruf proposisi dengan atom predikat yang sesuai. 3. Evaluasi atom lalu perangkai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p → q dengan p = '8 genap' dan q = '8 habis dibagi 4' dinaikkan menjadi Genap(8) → HabisMembagi(4, 8). Latihan: Urai tiga rumus proposisional (p ∧ ¬q, p ∨ r, p ↔ q) menjadi rumus berpredikat pada domain {1..10}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengenalan kuantor saat mengurai klausa umum (dibahas pada subbab B secara konseptual lalu formal di Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung materi Buku 07 dengan notasi Bab 7 (Magnus et al., 2025; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah perangkai implikasi menjadi konjungsi saat melakukan penguraian atom.</p>

  </details>

  <details>
  <summary><h3>B. Membedah klaim umum ke konjungsi kasus pada domain kecil</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperlihatkan intuisi pra-kuantor bahwa klaim 'semua elemen di D memenuhi P' pada domain berhingga identik dengan konjungsi panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ekspansi konjungsi P(d₁) ∧ P(d₂) ∧ … ∧ P(dₙ) dan disjungsi P(d₁) ∨ … ∨ P(dₙ) pada domain kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi domain berhingga sebagai jembatan menuju kuantor; keterbatasan pendekatan ini saat |D| sangat besar atau tak hingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk domain berhingga D = {d₁, …, dₙ}: klaim universal setara ∧ᵢ P(dᵢ), klaim eksistensial setara ∨ᵢ P(dᵢ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh elemen D = {d₁, …, dₙ}. 2. Tulis satu atom P(dᵢ) untuk tiap elemen. 3. Rangkai dengan ∧ (untuk semua) atau ∨ (untuk ada minimal satu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = {2, 4, 6}, klaim 'seluruh elemen D genap' menjadi G(2) ∧ G(4) ∧ G(6) = B ∧ B ∧ B = B. Latihan: Tulis ekspansi konjungsi dan disjungsi untuk predikat 'x &gt; 3' pada D = {1, 2, 3, 4, 5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperkenalkan simbol formal ∀ dan ∃ beserta aturan negasinya (topik inti Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menciptakan jembatan konseptual terkuat menuju Buku 09 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendaftar konjungsi lengkap untuk domain tak hingga seperti ℕ atau ℝ.</p>

  </details>

  <details>
  <summary><h3>C. Studi perbandingan: kapan proposisional kalah dari predikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membandingkan dua argumen bertema sama—satu terpecahkan proposisional dan satu wajib memakai struktur predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keuntungan efisiensi serta ketepatan inferensi predikat pada sistem berisi banyak objek.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jumlah simbol yang dibutuhkan; deteksi kesamaan subjek antar-premis; kejelasan pemeliharaan aturan ketika objek baru masuk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan satu objek baru di model predikat cukup menambah baris fakta P(a_baru), tidak perlu menulis ulang seluruh aturan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan dua model untuk skenario 3 objek. 2. Skala skenario menjadi 50 objek. 3. Ukur ledakan jumlah aturan proposisional dibanding efisiensi predikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memeriksa kelulusan 50 siswa cukup memakai satu aturan predikat Lulus(x): 'nilai(x) ≥ 75', bukan 50 huruf proposisi lepas. Latihan: Bandingkan kedua pendekatan untuk aturan validasi peminjaman buku di perpustakaan beranggotakan 200 orang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kompleksitas waktu algoritmis notasi Big-O.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kembali persoalan pembuka Bab 1 dengan bukti kuantitatif (Baronett, 2016; Enderton, 2001).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kedua sistem selalu setara karena sama-sama berakhir pada nilai B atau S.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa keterpeliharaan tautologi proposisional</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memverifikasi bahwa setiap tautologi proposisional (seperti modus ponens dan hukum De Morgan) tetap sah saat hurufnya diganti atom predikat tertutup.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali instansiasi tautologi proposisional di dalam rumus berpredikat tanpa harus membuat tabel kebenaran baru.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep instansiasi tautologi (substitusi seragam); contoh modus ponens atomis, De Morgan, dan kontraposisi pada predikat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika φ adalah tautologi proposisional, maka setiap hasil substitusi huruf proposisi di φ oleh rumus predikat tertutup tetap bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Abstraksikan tiap atom unik di rumus predikat menjadi huruf p, q, r. 2. Periksa pola rumus abstrak terhadap daftar tautologi Buku 07. 3. Simpulkan kebenaran pola tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (P(a) ∧ R(a, b)) → P(a) memiliki pola abstrak (p ∧ q) → p yang selalu benar (tautologi) di interpretasi mana pun. Latihan: Abstraksikan dan uji tiga rumus predikat majemuk apakah merupakan instansiasi tautologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validitas logis yang melibatkan kuantor (cakupan Buku 09–10).</p>
  <h4>Keterkaitan</h4>
  <p>Mengukuhkan pewarisan sah dari Buku 07 ke logika orde pertama (Enderton, 2001; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabstraksikan dua atom berbeda P(a) dan P(b) menjadi huruf proposisi p yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan evaluasi hibrida dengan tabel atom terstruktur</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup bab melatih penyelesaian cepat rumus hibrida panjang dengan memisahkan tabel nilai atom dari tabel evaluasi perangkai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akhir rumus berpredikat berisi hingga 4 atom berbeda tanpa salah salin nilai.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuatan tabel nilai atom sementara; substitusi bertahap lapis demi lapis sesuai urutan kurung; pengecekan ulang nilai perangkai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi hibrida memisahkan fase semantik (menghitung atom pada D) dari fase sintaktis-Boolean (menghitung perangkai).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua atom unik dan hitung B/S masing-masing dari domain. 2. Gantikan atom dalam rumus dengan B/S. 3. Reduksi kurung terdalam hingga selesai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan P(a)=B, Q(b)=S, R(a,b)=B, evaluasi ¬(P(a) → Q(b)) ∧ R(a,b) = ¬(B→S) ∧ B = ¬S ∧ B = B. Latihan: Selesaikan tiga rumus hibrida 4-atom pada domain D = {1, 2, 3, 4}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas minimisasi gerbang rangkaian fisik dari ekspresi tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi jembatan teknis menuju implementasi fungsi Boolean di program komputer pada Bab 16 (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan urutan evaluasi negasi di luar kurung dengan negasi di dalam kurung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Predikat dalam Program Komputer</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep predikat matematika ke dalam fungsi Boolean pada pemrograman dan klausa penyaring data agar pembaca melihat penerapan langsungnya dalam komputasi.</p>

  <details>
  <summary><h3>A. Fungsi Boolean sebagai wujud langsung predikat logika</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memadankan predikat satu tempat dan dua tempat ke fungsi yang mengembalikan nilai Boolean (True/False) di bahasa pemrograman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis padanan fungsi Boolean sederhana dari definisi predikat matematika beserta tipe parameternya.</p>
  <h4>Poin bahasan</h4>
  <p>Signature fungsi sebagai representasi aritas dan domain; nilai balik bool ↔ {B, S}; penamaan fungsi predikat (is_even, is_prime, divides).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat P: D → {B, S} berpadanan langsung dengan fungsi f(x: TipeD) -> bool yang tanpa efek samping (pure function).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terjemahkan domain D ke tipe data masukan. 2. Tulis syarat predikat sebagai ekspresi Boolean di badan fungsi. 3. Pastikan fungsi selalu mengembalikan True atau False.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Predikat Genap(n) di ℤ ditulis sebagai `def is_genap(n: int) -> bool: return n % 2 == 0`. Latihan: Tulis fungsi Boolean dalam pseudokode atau Python untuk predikat 'x kelipatan 3 atau 5' dan 'a membagi habis b (a ≠ 0)'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek samping, mutasi variabel global, atau paradigma pemrograman berorientasi objek.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi fungsional Bab 2A dengan praktik rekayasa perangkat lunak dasar (Huth & Ryan, 2004; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat fungsi predikat yang mencetak teks 'Ya/Tidak' ke layar alih-alih mengembalikan nilai Boolean.</p>

  </details>

  <details>
  <summary><h3>B. Uji bilangan dengan komposisi fungsi predikat</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara merangkai beberapa fungsi predikat kecil memakai operator logika program (and, or, not) untuk uji syarat kompleks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan predikat unari kecil menjadi aturan validasi gabungan yang mudah dibaca dan diuji.</p>
  <h4>Poin bahasan</h4>
  <p>Operator `and`, `or`, `not` sebagai padanan ∧, ∨, ¬; evaluasi singkat (short-circuit evaluation) untuk mencegah galat pembagian nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk `(a != 0) and (b % a == 0)` aman dijalankan di program karena uji kiri menahan pembagian saat a = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan aturan kompleks menjadi 2–3 predikat atom kecil. 2. Gabungkan dengan `and`, `or`, `not`. 3. Letakkan penjaga domain (guard) di sisi paling kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Predikat `is_tahun_kabisat(y)` dirangkai dari `(y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)`. Uji: 2000 → True, 1900 → False, 2024 → True. Latihan: Rancang komposisi predikat `is_pembagi_aman(a, b)` untuk menguji apakah a pembagi sejati b.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kompiler tingkat mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan syarat penyebut Bab 9C dengan teknik pengamanan short-circuit komputasi (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis `(b % a == 0) and (a != 0)` sehingga program tetap memicu galat pembagian nol saat a = 0.</p>

  </details>

  <details>
  <summary><h3>C. Menyaring daftar data menjadi himpunan kebenaran</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memadankan operasi filter pada koleksi data dengan pembangunan himpunan kebenaran T(P) dari Bab 11.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak keluaran operasi filter maupun klausa WHERE SQL sederhana sebagai implementasi langsung {x ∈ D | P(x)}.</p>
  <h4>Poin bahasan</h4>
  <p>Padanan `{x ∈ D | P(x)}` dengan `[x for x in D if P(x)]` dan `SELECT x FROM D WHERE P(x)`; urutan elemen dan duplikat pada daftar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi `filter(P, D)` mengembalikan seluruh elemen d ∈ D yang memenuhi P(d) = True.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan koleksi masukan D. 2. Terapkan fungsi predikat P ke setiap elemen secara berurutan. 3. Kumpulkan elemen yang mengembalikan True ke koleksi hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = [1, 2, 3, 4, 5, 6, 7, 8], filter `is_genap` menghasilkan [2, 4, 6, 8], sejalan dengan T(Genap). Latihan: Telusuri keluaran dari `filter(lambda x: x &gt; 3 and x % 2 == 1, [1, 2, 3, 5, 6, 7, 9])`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi indeks basis data B-tree atau rencana eksekusi kueri SQL.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan korespondensi langsung Bab 11A dengan pemrograman fungsional dan SQL (Huth & Ryan, 2004; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi filter mengubah elemen nilainya (seperti fungsi map), bukan sekadar memilih elemen.</p>

  </details>

  <details>
  <summary><h3>D. Merancang kasus uji (unit test) mencakup batas domain</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih penyusunan pasangan input dan keluaran yang diharapkan untuk menguji kebenaran implementasi predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun minimal lima kasus uji mencakup nilai normal benar, normal salah, titik batas, nol, dan negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep uji partisi ekuivalensi dan nilai batas (boundary testing); tabel kasus uji (masukan, ekspektasi, alasan pemilihan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji memadai harus mencakup elemen dari T(P), elemen dari D \ T(P), serta kasus ekstrem batas domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar kondisi batas dari definisi predikat. 2. Pilih masukan tepat di batas bawah, tepat di luar batas, dan nilai umum. 3. Verifikasi keluaran fungsi terhadap definisi matematika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk `is_prima(n)`, kasus uji wajib mencakup n = -5 (False), 0 (False), 1 (False), 2 (True), 4 (False), 9 (False), dan 17 (True). Latihan: Susun tabel 6 kasus uji untuk predikat `is_valid_skor(s)` dengan syarat 0 ≤ s ≤ 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kerangka uji otomatis seperti pytest secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan disiplin kasus batas Bab 4F dan Bab 9B dengan praktik verifikasi perangkat lunak (Epp, 2020; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji bilangan positif biasa sehingga gagal menangkap bug pada n = 0, 1, atau bilangan negatif.</p>

  </details>

  <details>
  <summary><h3>E. Kelebihan dan batas predikat murni dalam kode nyata</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup bab mengevaluasi kapan abstraksi predikat membuat kode lebih bersih dan kapan perlu dipecah lebih lanjut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah suatu ekspresi logika di dalam percabangan kode sebaiknya diekstrak menjadi fungsi predikat bernama.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbacaan kode melalui penamaan predikat deskriptif; keterlacakan uji unit; pencegahan pengulangan kondisi di banyak baris.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis: ekstrak syarat ke fungsi predikat bila dipakai berulang atau memuat ≥ 3 operator logika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau kondisi `if` yang panjang atau berulang. 2. Beri nama predikat sesuai arti bisnisnya. 3. Ganti ekspresi mentah dengan pemanggilan fungsi predikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kondisi `if (umur &gt;= 17 and punya_ktp and not diblokir):` lebih jelas bila diringkas `if boleh_memilih(warga):`. Latihan: Evaluasi dua cuplikan percabangan kode dan usulkan nama serta signature fungsi predikat yang bersih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pola desain arsitektur perangkat lunak skala besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menyiapkan penyelesaian soal cerita terstruktur pada Bab 17 (Huth & Ryan, 2004; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat nama predikat samar seperti `cek(x)` sehingga arti kebenarannya tetap tidak jelas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Soal Cerita Berpredikat</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih alur lengkap penyelesaian masalah kontekstual tanpa kuantor: membaca wacana, menetapkan domain, menulis predikat dan fakta, lalu mengevaluasi pertanyaan.</p>

  <details>
  <summary><h3>A. Mengekstrak fakta dan pertanyaan dari wacana cerita</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menguraikan teknik menandai informasi relevan dan membuang detail dekoratif dari soal cerita berlogika predikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan daftar objek, daftar fakta pasti, dan target pertanyaan dari sebuah paragraf cerita.</p>
  <h4>Poin bahasan</h4>
  <p>Penyaringan kalimat informatif vs naratif; penomoran fakta atomis; pengenalan jenis pertanyaan (apakah B/S, atau siapa saja yang memenuhi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur baku pemodelan soal cerita: (Objek, Domain, Kamus Predikat, Basis Fakta, Target Evaluasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lingkari seluruh nama objek atau nilai. 2. Garis bawahi setiap syarat atau hubungan. 3. Tulis ulang pertanyaan akhir dalam bentuk ekspresi predikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari cerita tiga kurir (Aji, Bima, Ciko) dan status pengiriman tepat waktu, pisahkan nama kurir dari klaim syarat ketepatan waktu dan target pertanyaan 'apakah Bima tepat waktu?'. Latihan: Ekstrak objek, fakta, dan target dari sebuah soal cerita antrean klinik berkapasitas 4 pasien.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memecahkan soal cerita yang memerlukan kuantor bertingkat (cakupan Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik ekstraksi Bab 8A–B dalam format penyelesaian masalah utuh (Baronett, 2016; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kata batas seperti 'paling sedikit' atau 'hanya' saat menyederhanakan kalimat cerita.</p>

  </details>

  <details>
  <summary><h3>B. Menetapkan domain dan skema predikat paling ringkas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini melatih pemilihan himpunan semesta dan daftar simbol predikat minimum agar model tidak kelebihan definisi yang mubazir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang domain serta kamus predikat yang ringkas namun cukup mewakili seluruh pertanyaan soal cerita.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip parsimoni simbol (jangan buat predikat baru bila negasi atau konjungsi predikat lama sudah cukup); pemisahan tipe domain bila perlu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model minimal adalah model dengan jumlah simbol predikat paling sedikit yang masih membedakan seluruh kasus pada soal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan sifat yang saling menegasikan agar cukup memakai 1 predikat (mis. Hadir dan ¬Hadir). 2. Tetapkan domain seketat mungkin. 3. Uji apakah seluruh kalimat soal dapat diterjemahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam jadwal piket, status 'libur' dan 'bertugas' cukup memakai satu predikat Bertugas(x) selama setiap orang tepat pada salah satu status. Latihan: Rancang kamus minimal untuk soal cerita pemilihan pengurus OSIS dengan 3 syarat kelayakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan basis data relasional normalisasi (3NF).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih efisiensi desain sebelum menuliskan seluruh pernyataan pada subbab C (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat dua predikat terpisah `Lulus(x)` dan `TidakLulus(x)` tanpa menyatakan hubungan negasinya.</p>

  </details>

  <details>
  <summary><h3>C. Menerjemahkan syarat cerita menjadi daftar rumus atom dan majemuk</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memandu pengkodean setiap fakta cerita menjadi kumpulan rumus predikat tertutup dan aturan penghubung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun himpunan premis predikat yang setia terhadap teks soal tanpa menambah asumsi tersirat.</p>
  <h4>Poin bahasan</h4>
  <p>Transisi fakta eksplisit ke rumus; pelabelan nomor premis (P1, P2, ...); pengecekan ulang setiap kalimat cerita sudah terwakili.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Premis hasil translasi harus berkorespondensi 1-ke-1 dengan syarat informatif pada teks cerita.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis premis satu baris per kalimat soal. 2. Gunakan simbol dari kamus subbab B secara konsisten. 3. Tandai kalimat cerita yang sudah selesai diterjemahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Syarat 'Dina mendapat tiket hanya jika ia sudah mendaftar dan membayar' ditulis T(d) → (D(d) ∧ B(d)). Latihan: Terjemahkan 5 syarat peminjaman ruang laboratorium menjadi daftar premis P1–P5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan inferensi aturan derivasi formal bertingkat seperti resolusi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan translasi Bab 14 ke skenario pemecahan kasus lengkap (Magnus et al., 2025; Baronett, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan salah satu kalimat syarat pendek di tengah paragraf cerita.</p>

  </details>

  <details>
  <summary><h3>D. Menilai pertanyaan soal cerita berdasarkan fakta yang terkumpul</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara mengevaluasi klaim target langsung dari fakta atomis dan aturan majemuk yang sudah tersusun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjawab pertanyaan B/S sekaligus menyusun himpunan kebenaran objek yang memenuhi seluruh syarat cerita.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi fakta atom ke dalam aturan implikasi/konjungsi; penyaringan kandidat domain satu per satu; penulisan kesimpulan verbal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Objek a memenuhi kriteria cerita apabila konjungsi seluruh syarat S₁(a) ∧ S₂(a) ∧ … ∧ Sₖ(a) bernilai B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan fakta atom yang diketahui ke rumus target. 2. Hitung nilai tiap syarat. 3. Jika pertanyaan meminta 'siapa saja', uji seluruh anggota domain satu per satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada domain {Ari, Bea, Cici}, hanya Bea memenuhi `Terdaftar(x) ∧ Lunas(x) ∧ ¬Terblokir(x)` sehingga himpunan penerima kartu adalah {Bea}. Latihan: Selesaikan penilaian untuk 4 peserta lomba dengan 3 syarat kelulusan administrasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengerjakan soal teka-teki logika kombinatorial besar yang butuh tabel pencarian cabang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus pemodelan sebelum diterapkan pada studi kasus besar di Bab 18 (Epp, 2020; Rosen, 2019).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab hanya dalam bentuk simbol `B` atau `{b}` tanpa menerjemahkan kembali kesimpulannya ke konteks cerita.</p>

  </details>

  <details>
  <summary><h3>E. Menguji ketahanan solusi cerita terhadap perubahan fakta</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup bab melatih analisis sensitivitas: mengamati bagaimana kesimpulan berubah jika satu fakta pada cerita diperbarui.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi secara tepat apakah kesimpulan berubah atau tetap saat satu atom fakta dibalik nilainya.</p>
  <h4>Poin bahasan</h4>
  <p>Uji skenario 'bagaimana jika' (what-if analysis); identifikasi fakta penentu (bottleneck) yang membalik hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu fakta atom F disebut penentu bagi hasil Q pada model saat ini apabila membalik nilai F ikut membalik nilai Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu fakta atom pada basis fakta. 2. Ubah nilainya (B ke S atau S ke B). 3. Evaluasi ulang rumus target dan catat apakah kesimpulan bergeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada syarat `T(d) → (D(d) ∧ B(d))`, jika status `B(d)` dibalik dari B menjadi S, maka `D(d) ∧ B(d)` ikut S sehingga Dina kehilangan kelayakan. Latihan: Lakukan uji perubahan satu fakta pada soal peminjaman ruang laboratorium dari subbab C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas analisis sensitivitas probabilistik atau numerik kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Membekali pola pikir evaluatif untuk kajian kasus akhir daftar nilai siswa di Bab 18 (Huth & Ryan, 2004; Baronett, 2016).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan satu syarat pada konjungsi tetap menghasilkan B selama syarat lainnya masih B.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Daftar Nilai Siswa</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh perangkat Buku 08—domain, predikat unari dan binari, himpunan kebenaran, variabel bebas, serta fungsi Boolean—pada satu dataset daftar nilai siswa yang utuh.</p>

  <details>
  <summary><h3>A. Menetapkan domain dan kamus predikat evaluasi kelas</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini merancang struktur model logika formal untuk mengelola daftar nilai 8 siswa beserta komponen tugas, UTS, UAS, dan kehadiran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan domain berhingga kelas, tipe skor, serta kamus predikat unari dan binari yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Domain S = {8 siswa}; domain skor [0, 100]; definisi predikat `TuntasUjian(x)`, `HadirCukup(x)`, `Lulus(x)`, dan relasi `LebihTinggi(x, y)`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh definisi tegas: HadirCukup(x) ⇔ kehadiran(x) ≥ 75%; TuntasUjian(x) ⇔ skor_akhir(x) ≥ 70; Lulus(x) ⇔ TuntasUjian(x) ∧ HadirCukup(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan 8 nama siswa sebagai konstanta unik. 2. Tetapkan aturan ambang angka untuk tiap predikat. 3. Pastikan tidak ada ambang yang tumpang tindih atau samar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan skor_akhir(x) = 0,3·Tugas + 0,3·UTS + 0,4·UAS, setiap siswa memiliki nilai tunggal di [0, 100] sehingga semua predikat memenuhi prinsip bivalensi. Latihan: Tambahkan satu predikat unari `BerhakRemedial(x)` dengan syarat 55 ≤ skor_akhir(x) &lt; 70 ∧ HadirCukup(x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merumuskan aturan statistik kelas seperti rata-rata simpangan baku (rumpun Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan definisi domain Bab 4 dan ketegasan predikat Bab 2D (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan ambang kabur seperti 'nilai memuaskan' atau membiarkan celah skor tepat pada angka 70.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung tabel evaluasi seluruh predikat atas 8 siswa</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini membangun tabel kebenaran praktis yang memetakan setiap siswa pada predikat `TuntasUjian`, `HadirCukup`, `Lulus`, dan `BerhakRemedial`.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi tabel evaluasi lengkap 8 baris dengan akurat termasuk siswa pada skor batas tepat 70 dan kehadiran tepat 75%.</p>
  <h4>Poin bahasan</h4>
  <p>Data skor nyata 8 siswa (termasuk kasus batas 70/75%, lulus ujian tapi absen tinggi, skor 68, dan skor 45); pengisian B/S berurutan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi kolom `Lulus(x)` dihitung memakai operasi Boolean `TuntasUjian(x) ∧ HadirCukup(x)` per baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung skor akhir tiap siswa. 2. Isi kolom `TuntasUjian(x)` dan `HadirCukup(x)`. 3. Hitung kolom gabungan `Lulus(x)` dan `BerhakRemedial(x)`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siswa Citra (skor 78, hadir 68%) bernilai `TuntasUjian = B`, `HadirCukup = S`, sehingga `Lulus = S` dan `BerhakRemedial = S`. Siswa Dodi (skor 70, hadir 75%) tepat di batas sehingga `Lulus = B`. Latihan: Lengkapi baris ke-7 dan ke-8 dengan skor buatan sendiri di rentang 50–69 dan evaluasi seluruh kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan rumus spreadsheet kompleks; cukup tabel evaluasi logika dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan tabel evaluasi Bab 2E dan kombinasi perangkai Bab 5D (Epp, 2020; Huth & Ryan, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan siswa dengan skor tepat 70 atau kehadiran tepat 75% tidak lulus akibat salah membaca tanda ≥ sebagai &gt;.</p>

  </details>

  <details>
  <summary><h3>C. Membentuk himpunan kebenaran dan operasi antar-kelompok</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini menerjemahkan tabel evaluasi kelas ke dalam himpunan bagian T(Lulus), T(TuntasUjian), T(HadirCukup), dan selisihnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk himpunan siswa berdasarkan kriteria logika memakai operasi irisan, gabungan, dan komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>Pembangunan T(Lulus) = T(TuntasUjian) ∩ T(HadirCukup); pencarian siswa yang tuntas nilai namun gagal hadir: T(TuntasUjian) \ T(HadirCukup).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelompok yang wajib mengulang penuh = S \ (T(Lulus) ∪ T(BerhakRemedial)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Salin nama siswa yang bernilai B di tiap kolom ke himpunan terpisah. 2. Hitung irisan dan selisih sesuai kebutuhan laporan wali kelas. 3. Cek jumlah seluruh kategori saling lepas sama dengan 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila T(Lulus) = {Adi, Dodi, Eka, Hana} dan T(BerhakRemedial) = {Budi, Gani}, maka T(Mengulang) = {Citra, Fajar} (total 4+2+2 = 8 siswa). Latihan: Hitung himpunan kebenaran untuk predikat `¬TuntasUjian(x) ∨ ¬HadirCukup(x)` dan pastikan sama dengan komplemen T(Lulus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan visualisasi grafik batang atau analisis distribusi normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teorema operasi himpunan kebenaran Bab 11C (Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan siswa yang lulus nilai namun kurang hadir ke kelompok berhak remedial tanpa memeriksa syarat `HadirCukup`.</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan relasi dua tempat peringkat dan perbandingan skor</h3></summary>

  <p><strong>Catatan:</strong> Subbab ini memperkaya kajian kasus dengan relasi binari `LebihTinggi(x, y)` untuk menguji pasangan siswa dan mengidentifikasi posisi teratas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kebenaran perbandingan antar-siswa dan menyusun rantai fakta urutan skor tanpa kuantor.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi pasangan (a, b) pada skor akhir berbeda maupun seri; sifat non-refleksif dan asimetris; pendeteksian pasangan seri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LebihTinggi(a, b) bernilai B jika dan hanya jika skor_akhir(a) &gt; skor_akhir(b); jika seri, keduanya S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil pasangan siswa dari tabel skor. 2. Bandingkan skor akhir keduanya secara tegas. 3. Catat rantai urutan skor tertinggi ke terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Adi = 88, Eka = 85, Hana = 85, maka LebihTinggi(adi, eka) = B, sedangkan LebihTinggi(eka, hana) = S dan LebihTinggi(hana, eka) = S (seri). Latihan: Tulis tiga fakta relasi `LebihTinggi` yang bernilai B dan satu fakta yang bernilai S pada daftar 8 siswa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan algoritma pengurutan (sorting) seperti quicksort atau mergesort.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan relasi binari Bab 6B–D ke dalam dataset nyata (Enderton, 2001; Magnus et al., 2025).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menulis LebihTinggi(eka, hana) = B hanya karena nama Eka muncul lebih dahulu di absen saat skor keduanya seri.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun kesimpulan administratif dan jembatan ke Buku 09</h3></summary>

  <p><strong>Catatan:</strong> Subbab penutup merangkum temuan evaluasi kelas menjadi rekomendasi tindakan bagi wali kelas sekaligus memperlihatkan batas bahasa tanpa kuantor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan laporan evaluasi berbasis logika predikat yang terverifikasi dan merumuskan satu kebutuhan kuantor untuk buku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Penyusunan ringkasan keputusan siswa (lulus/remedial/mengulang); verifikasi konsistensi total siswa; catatan batas ekspresi 'semua siswa yang lulus telah hadir cukup'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan ringkasan kelas 'seluruh siswa yang lulus memenuhi syarat hadir' menjadi pengantar langsung menuju ∀x (Lulus(x) → HadirCukup(x)) di Buku 09.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sajikan daftar akhir keputusan per kategori dari himpunan kebenaran. 2. Lakukan audit total kategori = |S|. 3. Tuliskan kalimat umum kelas yang membutuhkan kuantor pada langkah berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 8 siswa, 4 lulus langsung, 2 berhak remedial, dan 2 mengulang penuh; kalimat 'Setiap siswa yang lulus memiliki kehadiran ≥ 75%' dapat diuji secara manual di kelas kecil ini namun membutuhkan kuantor universal di Buku 09 untuk sekolah berisi 1.000 siswa. Latihan: Susun satu kalimat klaim universal dan satu klaim eksistensial yang muncul dari data 8 siswa tersebut sebagai persiapan memasuki Buku 09.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memulai pembahasan aturan negasi kuantor maupun inferensi silogisme berkuantor yang menjadi isi Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Buku 08 secara utuh dan mengarahkan pembaca langsung menuju Buku 09: Kuantor Universal dan Eksistensial (Magnus et al., 2025; Rosen, 2019; Epp, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup laporan hanya dengan daftar B/S mentah tanpa menerjemahkan hasilnya menjadi keputusan kelas yang jelas.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>

<ol>
  <li>Baronett, S. (2016). <em>Logic</em> (3rd ed., Chapter 9: Predicate Logic). New York: Oxford University Press. ISBN 978-0-19-938340-5.</li>
  <li>Enderton, H. B. (2001). <em>A Mathematical Introduction to Logic</em> (2nd ed., Chapter 2: First-Order Logic). San Diego: Academic Press. ISBN 978-0-12-238452-3.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (5th ed., Section 3.1: Predicates and Quantified Statements I). Boston: Cengage Learning. ISBN 978-1-337-69419-3.</li>
  <li>Huth, M., &amp; Ryan, M. (2004). <em>Logic in Computer Science: Modelling and Reasoning about Systems</em> (2nd ed., Chapter 2: Predicate Logic). Cambridge: Cambridge University Press. ISBN 978-0-521-54310-1.</li>
  <li>Magnus, P. D., Button, T., Thomas-Bolduc, A., &amp; Zach, R. (2025). <em>forall x: Calgary — An Introduction to Formal Logic</em>. Open Logic Project (CC BY 4.0). Tersedia di https://forallx.openlogicproject.org/</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed., Section 1.4: Predicates and Quantifiers). New York: McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
</ol>
