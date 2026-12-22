<h1>Statistika Multivariat: Pengantar</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA · Cabang 11. Statistika · Rumpun 08. Survei, Deret Waktu, Multivariat, dan Komputasi · Blueprint Buku 35</p>

<p><strong>Batas Cakupan:</strong> Pengantar analisis multivariat terapan yang mencakup matriks data/kovarians/korelasi, pembakuan dan jarak antarpengamatan (Euclidean, Manhattan, Minkowski, Mahalanobis, Gower), dekomposisi eigen operasional, Analisis Komponen Utama (PCA), Analisis Faktor Eksploratori (EFA), Analisis Klaster (hierarkis aglomeratif &amp; K-means), serta Analisis Diskriminan Linier (LDA). Teori aljabar matriks/eigen abstrak menjadi milik cabang Aljabar; regresi linier berganda baku menjadi milik rumpun 05; teknik penarikan contoh/survei berada di Buku 33; deret waktu berada di Buku 34; simulasi, visualisasi terprogram, dan perangkat lunak komputasi berada di Buku 36; pembelajaran mesin nonlinier dan pemrograman menjadi milik bidang Ilmu Komputer; sedangkan CFA/SEM penuh berada di luar pengantar ini.</p>

<p><strong>Struktur:</strong> 20 bab, 105 subbab (variasi 5–6 subbab per bab), seluruh contoh numerik terverifikasi dengan presisi empat angka desimal serta rujukan eksplisit ke 5 buku teks primer statistika multivariat.</p>

<h2>Daftar Bab Buku 35</h2>

<details>
<summary><h2>Bab 1: Hakikat dan Tujuan Data Multivariat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan peralihan dari statistika univariat menuju analisis simultan p peubah pada n unit amatan, memetakan tujuan utama analisis multivariat, serta menegaskan batas disiplin terhadap cabang Aljabar, rumpun Regresi (05), dan komputasi Ilmu Komputer.</p>
  <details>
  <summary><h3>A. Dari pengukuran univariat ke vektor acak p-dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa analisis terpisah per peubah gagal menangkap struktur keterkaitan bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur pengamatan univariat dan multivariat serta mengidentifikasi ketika ketergantungan antarpeubah menuntut pendekatan vektor.</p>
  <h4>Poin bahasan</h4><p>Konsep n unit amatan dengan p peubah terukur serentak; hilangnya informasi kovarians saat melakukan p uji t atau ringkasan univariat terpisah; representasi pengamatan ke-i sebagai vektor kolom x_i di R^p.</p>
  <h4>Definisi &amp; notasi</h4><p>n menyatakan banyak pengamatan/unit; p menyatakan banyak peubah; x_i = (x_i1, x_i2, ..., x_ip)^T menyatakan vektor pengamatan ke-i; x_ij menyatakan nilai peubah ke-j pada pengamatan ke-i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun data ke dalam tabel n × p dengan baris mewakili unit dan kolom mewakili peubah; periksa apakah antarpeubah memiliki keterkaitan teoretis atau empiris sebelum memilih metode multivariat.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima mahasiswa dicatat jam belajar (X1) dan nilai ujian (X2): (2, 60), (4, 70), (6, 76), (8, 86), (10, 98). Latihan: tuliskan vektor x_3, nilai x_52, dan jelaskan mengapa merata-ratakan X1 serta X2 saja tidak mengungkapkan kecenderungan kenaikan bersama.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsep dasar vektor pengamatan tanpa menurunkan distribusi normal multivariat formal maupun teori ruang vektor abstrak (milik cabang Aljabar).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi pembentukan matriks data X pada Bab 2A dan merujuk Johnson &amp; Wichern (2007, Bab 1.1–1.3) serta Rencher &amp; Christensen (2012, Bab 1).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa adanya beberapa peubah otomatis membuat dua analisis regresi sederhana terpisah setara dengan analisis multivariat.</p>
  </details>
  <details>
  <summary><h3>B. Peta tujuan utama analisis multivariat</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan metode inti buku berdasarkan tujuan: reduksi dimensi, struktur laten, pengelompokan, dan klasifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih keluarga metode multivariat yang selaras dengan pertanyaan penelitian dan ketersediaan label kelompok.</p>
  <h4>Poin bahasan</h4><p>Empat tujuan utama dalam buku ini: reduksi dimensi (PCA), identifikasi faktor laten (EFA), pengelompokan tanpa label (Klaster), dan alokasi ke kelompok berlabel (Diskriminan); pembedaan metode interdependensi vs dependensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode interdependensi memperlakukan seluruh p peubah secara simetris tanpa peubah respons; metode dependensi memisahkan peubah respons atau label kelas G ∈ {1, ..., g} dari prediktor X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi terlebih dahulu: (1) apakah tersedia label kelas teramati? (2) apakah sasaran utamanya merangkum variansi, mencari konstruk laten, mengelompokkan objek, atau memisahkan kelas?</p>
  <h4>Contoh &amp; latihan</h4><p>Survei 12 unit layanan kampus dengan 4 skor mutu tanpa label cocok untuk PCA dan klaster, sedangkan pemetaan nasabah berstatus 'lancar' vs 'macet' cocok untuk diskriminan. Latihan: klasifikasikan 3 skenario penelitian nyata ke salah satu dari 4 metode inti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi linier berganda baku (milik rumpun 05), MANOVA penuh, maupun korelasi kanonis yang melampaui ruang pengantar buku ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke kerangka pemilihan metode di Bab 19A dan mengacu Hair dkk. (2019, Bab 1) serta Johnson &amp; Wichern (2007, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan analisis klaster untuk masalah yang sebenarnya sudah memiliki label kelas jelas, atau memaksakan EFA ketika tujuannya sekadar kompresi variansi.</p>
  </details>
  <details>
  <summary><h3>C. Skala pengukuran dan kelayakan peubah</h3></summary>
  <p><strong>Catatan:</strong> Meninjau dampak tipe skala nominal, ordinal, interval, dan rasio terhadap operasi rata-rata, jarak, dan kovarians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah sebuah peubah layak masuk ke matriks kovarians/korelasi standar atau memerlukan perlakuan jarak khusus.</p>
  <h4>Poin bahasan</h4><p>Empat skala pengukuran Stevens; konsekuensi perbedaan satuan fisik (cm vs kg vs rupiah) terhadap variansi; peubah kategorik nominal yang tidak memiliki jarak Euclidean bermakna bila dikodekan angka sembarang.</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah kontinu interval/rasio memungkinkan operasi selisih dan pembakuan; peubah biner asimetris/simetris dan nominal memerlukan koefisien kemiripan (dibahas pada Bab 4E).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit setiap kolom X: catat satuan, rentang teoretis, tipe skala, dan apakah kode angka hanya label kategori; keluarkan atau pisahkan kode identitas dan kode pos sebelum menghitung S atau R.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tabel pasien memuat umur (tahun), tekanan darah (mmHg), tinggi (cm), dan kode ruang (1=A, 2=B, 3=C). Latihan: tentukan kolom mana yang sah masuk ke PCA baku dan jelaskan alasan penolakan kolom kode ruang.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan analisis korespondensi dan metode khusus data kategorik multivariat diserahkan ke literatur lanjutan di luar pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pembakuan pada Bab 3 dan ukuran kemiripan Gower pada Bab 4E; merujuk Hair dkk. (2019, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Menghitung korelasi Pearson atau jarak Euclidean langsung terhadap kode kategori nominal seperti nomor jurusan atau kode wilayah.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan kualitas data: nilai hilang dan pencilan</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan langkah pra-pemeriksaan data sebelum seluruh teknik berbasis matriks diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi pola nilai hilang, pengamatan ganda, dan nilai ekstrem univariat awal yang dapat mendistorsi kovarians.</p>
  <h4>Poin bahasan</h4><p>Dampak penghapusan baris (listwise deletion) terhadap ukuran sampel efektif n; mekanisme MCAR, MAR, MNAR secara konseptual; kepekaan rata-rata, kovarians, dan PCA terhadap satu pencilan ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>n_lengkap menyatakan banyak baris tanpa nilai hilang; skor-$z$ univariat z_ij = (x_ij - x̄_j) / s_j dipakai sebagai saringan awal nilai ekstrem sebelum saringan multivariat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah saring awal: (1) hitung proporsi nilai hilang per kolom dan baris; (2) periksa duplikasi unit; (3) periksa nilai minimum/maksimum terhadap batas logis; (4) catat kandidat pencilan untuk uji jarak Mahalanobis pada Bab 4F.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1 dari 5 mahasiswa memiliki jam belajar tertulis 200 jam akibat salah ketik 20, variansi X1 melonjak drastis. Latihan: bandingkan dampak penghapusan baris vs koreksi kesalahan ketik terverifikasi pada rata-rata sampel.</p>
  <h4>Batas Cakupan</h4><p>Algoritma imputasi berganda (multiple imputation) dan estimasi kovarians robust (MCD) berada di luar cakupan pengantar dan dirujuk ke komputasi lanjutan (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Mendahului deteksi pencilan multivariat pada Bab 4F dan studi kasus Bab 20B; merujuk Johnson &amp; Wichern (2007, Bab 4.7) serta Hair dkk. (2019, Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh pencilan secara otomatis tanpa memeriksa apakah pengamatan tersebut merupakan kesalahan pencatatan atau fenomena sah yang penting.</p>
  </details>
  <details>
  <summary><h3>E. Posisi buku dan batas disiplin lintas cabang</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan garis pemisah tegas dengan Buku 33, Buku 34, Buku 36, cabang Aljabar, rumpun Regresi, dan Ilmu Komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas konsep yang diselesaikan di buku ini versus materi yang harus dirujuk ke buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Keterhubungan dalam rumpun 08 (Survei di Buku 33, Deret Waktu di Buku 34, Komputasi di Buku 36); pemisahan dari aljabar linier teoretis, pembelajaran mesin terawasi kompleks, dan model struktural (SEM).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengantar multivariat di buku ini berfokus pada formulasi matematis operasional, interpretasi statistik, serta perhitungan manual skala kecil yang dapat diverifikasi tanpa kode pemrograman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang studi: gunakan Buku 33 untuk merancang penarikan sampel, Buku 35 ini untuk menganalisis struktur simultan p peubah lintas seksi, dan Buku 36 untuk simulasi atau implementasi perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Data panel bulanan 5 indikator ekonomi memadukan deret waktu (Buku 34) dan multivariat (Buku 35). Latihan: petakan bagian mana dari laporan akhir yang termasuk ranah Buku 35 dan bagian mana yang milik Buku 33/34/36.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan sintaks R/Python, jaringan saraf, SVM, maupun pembuktian formal keberadaan spektral matriks simetris.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi seluruh buku serta jembatan ke Bab 2 dan Buku 36; merujuk Johnson &amp; Wichern (2007, Bab 1.1) dan Hair dkk. (2019, Bab 1).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan PCA deskriptif dengan algoritma reduksi nonlinier seperti t-SNE/UMAP tanpa menyebut perbedaan asumsi liniernya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Matriks Data, Vektor Rata-Rata, dan Matriks Kovarians</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun objek aljabar utama analisis multivariat: matriks data X, matriks terpusat X̃, vektor rata-rata x̄, matriks kovarians sampel S, matriks korelasi sampel R, serta ringkasan skalar |S| dan tr(S).</p>
  <details>
  <summary><h3>A. Matriks data X dan matriks pemusatan X̃</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan data multivariat dalam notasi matriks serta membentuk matriks simpangan terhadap rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks X berukuran n × p, menghitung vektor rata-rata x̄, dan membentuk matriks terpusat X̃.</p>
  <h4>Poin bahasan</h4><p>Dimensi baris n dan kolom p; vektor satuan 1_n; matriks pemusat H = I_n − (1/n)1_n 1_n^T; sifat idempoten dan simetri matriks H secara operasional.</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ R^{n×p}; x̄ = (1/n) X^T 1_n ∈ R^p; X̃ = H X = X − 1_n x̄^T; jumlah setiap kolom pada X̃ selalu sama dengan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung rata-rata setiap kolom x̄_j = (1/n) ∑_i x_ij; (2) kurangkan x̄_j dari setiap entri di kolom j untuk memperoleh X̃; (3) verifikasi ∑_i x̃_ij = 0 untuk setiap j.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X 5×2: (2, 60), (4, 70), (6, 76), (8, 86), (10, 98), diperoleh x̄ = (6, 78)^T dan baris pertama X̃ = (−4, −18). Latihan: lengkapi empat baris sisa X̃ dan buktikan jumlah kedua kolomnya nol.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum peringkat (rank) matriks idempoten diserahkan ke cabang Aljabar; di sini difokuskan pada perhitungan dan verifikasi numerik.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep vektor pengamatan dari Bab 1A dan menjadi masukan langsung bagi matriks S pada Bab 2B; merujuk Johnson &amp; Wichern (2007, Bab 3.2) serta Rencher &amp; Christensen (2012, Bab 3.2).</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan rata-rata baris alih-alih rata-rata kolom ketika memusatkan matriks pengamatan terhadap peubah.</p>
  </details>
  <details>
  <summary><h3>B. Matriks kovarians sampel S</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan menafsirkan entri diagonal (variansi) dan luar diagonal (kovarians) pada S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung matriks kovarians sampel S = (1/(n−1)) X̃^T X̃ serta menafsirkan tanda dan besar setiap entri.</p>
  <h4>Poin bahasan</h4><p>Perbedaan pembagi n−1 (tidak bias untuk kovarians populasi Σ) vs n (MLE/deskriptif); makna positif, negatif, dan nol pada kovarians s_jk; simetri s_jk = s_kj.</p>
  <h4>Definisi &amp; notasi</h4><p>S = (s_jk)_{p×p} = (1/(n−1)) X̃^T X̃; diagonal s_jj = s_j^2 adalah variansi sampel peubah j; s_jk adalah kovarians sampel peubah j dan k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bentuk X̃; (2) hitung produk dalam tiap pasangan kolom ∑_i x̃_ij x̃_ik; (3) bagi dengan n − 1; (4) periksa bahwa S simetris dan seluruh elemen diagonal tak negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data X 5×2 pada Bab 2A: s_11 = 40/4 = 10, s_12 = 184/4 = 46, s_22 = 856/4 = 214, sehingga S = [[10, 46], [46, 214]]. Latihan: hitung ulang s_12 dan tafsirkan mengapa nilainya positif namun jauh lebih besar dari s_11.</p>
  <h4>Batas Cakupan</h4><p>Distribusi Wishart dari (n−1)S tidak diturunkan di sini dan hanya relevan pada inferensi multivariat lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan X̃ dari Bab 2A dan menjadi dasar pembakuan ke matriks R pada Bab 2C serta PCA pada Bab 6; merujuk Rencher &amp; Christensen (2012, Bab 3.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagi n pada satu kolom dan n − 1 pada kolom lain, atau menafsirkan besar s_12 = 46 sebagai kekuatan hubungan tanpa memperhatikan satuan.</p>
  </details>
  <details>
  <summary><h3>C. Matriks korelasi sampel R</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan matriks korelasi bebas satuan dari matriks kovarians S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk matriks korelasi sampel R = D^{-1/2} S D^{-1/2} dan membedakan interpretasinya dari S.</p>
  <h4>Poin bahasan</h4><p>Matriks simpangan baku diagonal D^{1/2} = diag(s_1, ..., s_p); sifat 1 di seluruh diagonal R dan batas −1 ≤ r_jk ≤ 1; kepekaan korelasi Pearson terhadap hubungan linier.</p>
  <h4>Definisi &amp; notasi</h4><p>r_jk = s_jk / (s_j s_k); D = diag(s_11, ..., s_pp); R = D^{-1/2} S D^{-1/2} = (1/(n−1)) Z^T Z dengan Z matriks skor-z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung s_j = √s_jj untuk tiap kolom; (2) bagi setiap entri s_jk oleh s_j s_k; (3) pastikan diagonal bernilai 1 dan semua entri luar diagonal berada pada [−1, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari S = [[10, 46], [46, 214]]: s_1 = √10 ≈ 3,1623, s_2 = √214 ≈ 14,6287, sehingga r_12 = 46 / (3,1623 × 14,6287) ≈ 0,9944. Latihan: tunjukkan bahwa mengubah satuan X1 dari jam ke menit (×60) mengubah S tetapi tidak mengubah R.</p>
  <h4>Batas Cakupan</h4><p>Korelasi peringkat Spearman dan Kendall dibahas hanya sebagai alternatif nonparametrik bila data sangat menceng; fokus utama tetap korelasi Pearson.</p>
  <h4>Keterkaitan</h4><p>Menjembatani S dari Bab 2B menuju pembakuan pada Bab 3 dan PCA dari R pada Bab 7B; merujuk Johnson &amp; Wichern (2007, Bab 1.5 &amp; 3.2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap korelasi tinggi r_12 = 0,9944 membuktikan hubungan sebab-akibat langsung antara jam belajar dan nilai ujian.</p>
  </details>
  <details>
  <summary><h3>D. Total variansi tr(S) dan variansi tergeneralisasi |S|</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sebaran multivariat dalam dua besaran skalar utama beserta perbedaan kepekaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung serta membandingkan total variansi tr(S) dan variansi tergeneralisasi |S| (dan |R|).</p>
  <h4>Poin bahasan</h4><p>Total variansi sebagai jumlah elemen diagonal tanpa melihat korelasi; variansi tergeneralisasi sebagai volume elipsoid sebaran kuadrat; kondisi |S| = 0 saat kolinearitas sempurna atau n ≤ p.</p>
  <h4>Definisi &amp; notasi</h4><p>Total variansi = tr(S) = ∑_{j=1}^p s_jj; variansi tergeneralisasi = |S| = det(S); |R| = |S| / (∏ s_jj) ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tr(S) dengan menjumlahkan diagonal S; hitung |S| (untuk p=2: s_11 s_22 − s_12^2) dan |R| = 1 − r_12^2; periksa apakah |R| mendekati 0 sebagai indikasi kolinearitas kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = [[10, 46], [46, 214]]: tr(S) = 10 + 214 = 224, |S| = 10(214) − 46^2 = 2.140 − 2.116 = 24, dan |R| = 1 − 0,9944^2 ≈ 0,0112. Latihan: tafsirkan mengapa |R| sangat kecil meski tr(S) besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus volume hiper-elipsoid dalam koordinat bola gamma n-dimensi; cukup gunakan interpretasi geometrisnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal memahami pelestarian trace dan determinan oleh nilai eigen pada Bab 5C; merujuk Johnson &amp; Wichern (2007, Bab 3.4) dan Rencher &amp; Christensen (2012, Bab 3.6).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan data tidak memiliki variasi sama sekali hanya karena |S| = 0, padahal variasi tetap ada sepanjang subruang berdimensi lebih rendah.</p>
  </details>
  <details>
  <summary><h3>E. Sifat simetri dan semi-definit positif matriks S</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat aljabar yang menjamin variansi kombinasi linier apa pun tidak pernah negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah matriks 2×2 memenuhi syarat definit/semi-definit positif sebagai matriks kovarians yang sah.</p>
  <h4>Poin bahasan</h4><p>Bentuk kuadrat a^T S a = Var(a^T x) ≥ 0; syarat minor utama non-negatif; kaitan dengan tidak boleh ada |r_jk| &gt; 1 dan ketidaksamaan Cauchy-Schwarz.</p>
  <h4>Definisi &amp; notasi</h4><p>S bersifat semi-definit positif (S ⪰ 0) jika a^T S a ≥ 0 untuk setiap a ∈ R^p; definit positif (S ≻ 0) jika &gt; 0 untuk setiap a ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk matriks 2×2 [[a, b], [b, c]]: periksa (1) simetri; (2) a ≥ 0 dan c ≥ 0; (3) determinan ac − b^2 ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Matriks kandidat [[1, 0,9], [0,9, 1]] sah (det = 0,19 &gt; 0), tetapi [[1, 0,9, 0,9], [0,9, 1, −0,9], [0,9, −0,9, 1]] tidak sah karena |M| &lt; 0. Latihan: uji kelayakan matriks [[4, 5], [5, 6]].</p>
  <h4>Batas Cakupan</h4><p>Teorema Sylvester lengkap untuk p umum dirujuk ke Aljabar Linier; fokus di sini adalah deteksi matriks korelasi/kovarians tak sah.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat menjamin seluruh nilai eigen λ_k ≥ 0 pada Bab 5A dan invers S^{-1} pada jarak Mahalanobis Bab 4C; merujuk Rencher &amp; Christensen (2012, Bab 2.7).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai matriks korelasi hasil input manual atau penghapusan pasangan (pairwise deletion) yang sebenarnya tidak semi-definit positif.</p>
  </details>
  <details>
  <summary><h3>F. Kombinasi linier vektor peubah dan kovariansnya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata dan variansi kombinasi linier baru seperti indeks total atau selisih skor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata a^T x̄ dan variansi a^T S a serta kovarians a^T S b dari dua kombinasi linier.</p>
  <h4>Poin bahasan</h4><p>Aturan rata-rata dan variansi gabungan; peran suku kovarians 2 a_1 a_2 s_12 dalam memperbesar atau memperkecil ragam indeks; transisi menuju proyeksi PCA.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Y = a^T X, maka ȳ = a^T x̄ dan s_Y^2 = a^T S a; untuk Y_1 = a^T X dan Y_2 = b^T X, maka cov(Y_1, Y_2) = a^T S b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis vektor bobot a; (2) hitung a^T x̄; (3) hitung produk matriks a^T S a = ∑_j a_j^2 s_jj + 2∑_{j&lt;k} a_j a_k s_jk.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X 5×2 dan a = (1, 1)^T: ȳ = 6 + 78 = 84 dan s_Y^2 = 10 + 214 + 2(46) = 316. Untuk b = (1, −1)^T: s_{Y_2}^2 = 10 + 214 − 92 = 132. Latihan: hitung cov(Y_1, Y_2) = a^T S b.</p>
  <h4>Batas Cakupan</h4><p>Optimasi memilih a yang memaksimalkan a^T S a dengan kendala ||a|| = 1 dibahas khusus pada Bab 6A.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan sebagai rumus variansi komponen utama pada Bab 6A dan skor diskriminan pada Bab 17B; merujuk Johnson &amp; Wichern (2007, Bab 3.5).</p>
  <h4>Kesalahan umum</h4><p>Menghitung variansi jumlah dua peubah sebagai s_1^2 + s_2^2 dengan melupakan suku kovarians 2 s_12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pembakuan dan Transformasi Peubah Multivariat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mengapa skala dan kemencengan memengaruhi ukuran jarak serta komponen utama, kapan pembakuan skor-z wajib dilakukan, dan bagaimana memilih antara matriks S dan R.</p>
  <details>
  <summary><h3>A. Masalah dominasi skala dan satuan pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu peubah berskala besar menguasai total variansi dan jarak Euclidean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bias skala pada data multivariat ketika peubah diukur dalam satuan atau orde magnitudo berbeda.</p>
  <h4>Poin bahasan</h4><p>Invariansi terhadap perubahan satuan vs ketergantungan Euclidean/S-PCA pada skala; ilustrasi gaji dalam rupiah (variansi orde 10^{12}) vs masa kerja dalam tahun (variansi orde 10^1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_j′ = c X_j dengan c &gt; 0, maka s_{j′}^2 = c^2 s_j^2 dan r_{j′k} = r_jk; artinya variansi berubah kuadratik sedangkan korelasi tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio simpangan baku terbesar terhadap terkecil s_max / s_min; rasio yang besar (misalnya &gt; 3–5 dengan satuan berbeda) menandakan perlunya pembakuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X 5×2, s_1^2 = 10 (jam) sedangkan s_2^2 = 214 (poin nilai); X2 menyumbang 214/224 = 95,5% dari tr(S). Latihan: hitung porsi tr(S) bila X1 diubah menjadi menit (×60).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas normalisasi batch atau layer norm dalam pembelajaran mendalam (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan motivasi skor-z pada Bab 3B dan keputusan S vs R pada Bab 3E; merujuk Hair dkk. (2019, Bab 2) serta Jolliffe (2002, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa peubah dengan variansi numerik paling besar otomatis paling penting secara substantif bagi fenomena yang diteliti.</p>
  </details>
  <details>
  <summary><h3>B. Pembakuan skor-z multivariat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah setiap peubah agar memiliki rata-rata nol dan simpangan baku satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung matriks terstandardisasi Z dan memverifikasi bahwa kovarians Z identik dengan korelasi R.</p>
  <h4>Poin bahasan</h4><p>Transformasi linier skor-z kolom per kolom; efek pada pusat (menjadi 0) dan sebaran (variansi tiap kolom = 1); hilangnya informasi satuan asli dan perlu tidaknya dikembalikan saat interpretasi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>z_ij = (x_ij − x̄_j) / s_j; Z = X̃ D^{-1/2}; sifat: z̄ = 0 dan cov(Z) = (1/(n−1)) Z^T Z = R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung x̄_j dan s_j untuk setiap kolom; (2) ubah setiap entri menjadi (x_ij − x̄_j)/s_j; (3) periksa rata-rata tiap kolom = 0 dan variansi tiap kolom = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk obs 1 (2, 60) pada data X 5×2 (x̄=(6,78), s_1=3,1623, s_2=14,6287): z_11 = −4/3,1623 = −1,2649 dan z_12 = −18/14,6287 = −1,2305. Latihan: hitung skor-z untuk obs 5 (10, 98).</p>
  <h4>Batas Cakupan</h4><p>Pembakuan robust menggunakan median dan MAD tidak dibahas mendalam di sini dan dicatat sebagai alternatif saat banyak pencilan.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam jarak terstandardisasi pada Bab 4, PCA dari R pada Bab 7B, dan klaster pada Bab 13C; merujuk Rencher &amp; Christensen (2012, Bab 3.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan s_j populasi (pembagi n) lalu mencampur matriks hasilnya dengan kovarians sampel (pembagi n−1).</p>
  </details>
  <details>
  <summary><h3>C. Penskalaan min-maks dan keterbatasannya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penskalaan rentang [0, 1] terhadap skor-z ketika terdapat nilai ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penskalaan min-maks dan menilai sensitivitasnya terhadap nilai minimum/maksimum sampel.</p>
  <h4>Poin bahasan</h4><p>Rumus rentang [0, 1]; kecenderungan satu pencilan memampatkan mayoritas data ke selang sempit; perbandingan dengan skor-z yang masih mempertahankan struktur korelasi Pearson.</p>
  <h4>Definisi &amp; notasi</h4><p>x_ij* = (x_ij − min_j) / (max_j − min_j) ∈ [0, 1], dengan min_j dan max_j nilai ekstrem kolom j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rentang R_j = max_j − min_j untuk tiap peubah; lakukan pemetaan ke [0, 1]; periksa apakah ada pencilan tunggal yang membuat sebagian besar x_ij* menumpuk di sekitar 0 atau 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X1 = (2, 4, 6, 8, 10): min=2, max=10, sehingga skor min-maks adalah (0, 0,25, 0,50, 0,75, 1,00). Jika muncul satu nilai 42, maka nilai 2–10 terkompresi ke [0, 0,20]. Latihan: bandingkan simpangan baku hasil min-maks sebelum dan sesudah pencilan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penskalaan fitur spesifik algoritma jaringan saraf.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap skor-z pada Bab 3B dan persiapan jarak pada Bab 13C; merujuk Kaufman &amp; Rousseeuw (1990, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan min-maks pada data baru di luar rentang latih tanpa menyadari nilai dapat keluar dari [0, 1].</p>
  </details>
  <details>
  <summary><h3>D. Transformasi monoton: logaritma, akar, dan Box-Cox</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kemencengan dan menstabilkan ragam peubah positif sebelum menerapkan metode linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan menerapkan transformasi sederhana (ln x, √x) untuk mendekatkan distribusi marginal ke simetri.</p>
  <h4>Poin bahasan</h4><p>Masalah data menceng kanan (pendapatan, konsumsi, waktu tunggu); sifat transformasi logaritma mengubah hubungan multiplikatif menjadi aditif; ide parameter λ pada keluarga Box-Cox.</p>
  <h4>Definisi &amp; notasi</h4><p>y = ln(x) untuk x &gt; 0; transformasi Box-Cox: x^{(λ)} = (x^λ − 1)/λ untuk λ ≠ 0 dan ln(x) untuk λ = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan seluruh nilai positif (geser +c bila ada 0); (2) terapkan ln x atau √x; (3) periksa penurunan kemencengan dan perubahan matriks korelasi sebelum-sesudah transformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Data (10, 100, 1.000) sangat menceng kanan; setelah ln: (2,3026, 4,6052, 6,9078) berjarak sama. Latihan: hitung hasil Box-Cox untuk x = 4 dengan λ = 0,5 dan λ = 0.</p>
  <h4>Batas Cakupan</h4><p>Estimasi MLE simultan untuk vektor λ Box-Cox multivariat (Johnson &amp; Wichern, Bab 4.8) hanya disinggung sebagai bacaan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mendahului pemeriksaan kenormalan multivariat pada Bab 18C dan perbandingan Jacobian skala asli pada studi kasus; merujuk Johnson &amp; Wichern (2007, Bab 4.8).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan ln(x) langsung pada kolom yang berisi nilai nol atau negatif tanpa pergeseran domain yang dapat dipertanggungjawabkan.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria memilih matriks S versus R</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan aturan keputusan praktis untuk menentukan apakah analisis dijalankan pada data asli atau baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan penggunaan S atau R secara tepat berdasarkan kesamaan satuan, perbandingan variansi, dan tujuan substantif.</p>
  <h4>Poin bahasan</h4><p>Kondisi memilih S: semua peubah bersatuan sama dan perbedaan variansi bermakna (misalnya ukuran anatomi atau skor ujian dengan skala identik); kondisi memilih R: satuan berbeda atau variansi berbeda tajam sehingga satu peubah akan mendominasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis dari S mempertahankan pembobotan alami variansi; analisis dari R memberi bobot awal sama (1) bagi setiap peubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ajukan tiga pertanyaan: (1) apakah seluruh peubah bersatuan sama? (2) apakah variansi besar mencerminkan pentingnya peubah? (3) apakah hasil perlu langsung dalam skala asli? Jika satu saja 'tidak', prioritaskan R.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi kasus mutu layanan Bab 20 (empat skor 0–100 berskala sama), R tetap berguna untuk menyamakan bobot awal bila ragam fasilitas lebih lebar dari keramahan. Latihan: berikan keputusan S atau R pada 3 dataset berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks korelasi polikorik untuk data ordinal (ranah psikometri/CFA lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi pemilihan S vs R dalam PCA (Bab 6D) dan EFA (Bab 10); merujuk Jolliffe (2002, Bab 2.3) dan Johnson &amp; Wichern (2007, Bab 8.3).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan PCA pada S untuk gabungan peubah bersatuan rupiah, meter, dan persen sehingga komponen pertama hanya menyalin peubah rupiah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Geometri Ruang p-Dimensi dan Jarak Antarpengamatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi geometris jarak pada ruang berdimensi tinggi, membandingkan metrik Euclidean, Manhattan, Minkowski, Mahalanobis, serta Gower, dan menggunakannya untuk mendeteksi pencilan multivariat.</p>
  <details>
  <summary><h3>A. Jarak Euclidean dan Euclidean terbobot</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan jarak garis lurus di R^p dan modifikasinya dengan bobot invers variansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak Euclidean biasa dan jarak Euclidean terbobot antar dua pengamatan serta mengenali efek skalanya.</p>
  <h4>Poin bahasan</h4><p>Makna geometris d_E sebagai panjang vektor selisih x − y; ketidakinvariansi terhadap perubahan satuan; penyesuaian bobot 1/s_j^2 agar setara dengan Euclidean pada skor-z.</p>
  <h4>Definisi &amp; notasi</h4><p>d_E(x, y) = √[(x − y)^T (x − y)]; d_{EW}(x, y) = √[∑_{j=1}^p (x_j − y_j)^2 / s_j^2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih tiap komponen d_j = x_j − y_j; kuadratkan (dan bagi s_j^2 bila terbobot); jumlahkan lalu tarik akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk obs 1 (2, 60) dan obs 2 (4, 70): d_E = √[(−2)^2 + (−10)^2] = √104 ≈ 10,1980. Dengan s_1^2=10, s_2^2=214: d_{EW} = √[4/10 + 100/214] ≈ √0,8673 ≈ 0,9313. Latihan: hitung d_E dan d_{EW} antara obs 1 dan obs 5.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat ruang metrik formal lengkap (aksioma ketaksamaan segitiga abstrak) berada di cabang Analisis/Aljabar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi perbandingan jarak Mahalanobis (Bab 4C) dan matriks jarak klaster (Bab 13B); merujuk Johnson &amp; Wichern (2007, Bab 1.5 &amp; 12.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan d_E pada data belum dibakukan ketika satu peubah berskala ribuan dan peubah lain berskala satuan.</p>
  </details>
  <details>
  <summary><h3>B. Jarak Manhattan (L1) dan Minkowski (Lq)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga metrik norma-L_q sebagai alternatif yang lebih tahan terhadap selisih satu dimensi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak Manhattan dan Minkowski untuk q = 1, 2, 3 serta membandingkan perilakunya terhadap pencilan satu komponen.</p>
  <h4>Poin bahasan</h4><p>Jarak blok-kota (L_1) sebagai jumlah selisih mutlak; bentuk umum Minkowski (L_q); pergeseran perilaku dari q = 1 (tahan pencilan tunggal) ke q → ∞ (Chebyshev, dikuasai selisih maksimum).</p>
  <h4>Definisi &amp; notasi</h4><p>d_{L1}(x, y) = ∑_{j=1}^p |x_j − y_j|; d_{Lq}(x, y) = [∑_{j=1}^p |x_j − y_j|^q]^{1/q}, q ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai mutlak tiap selisih |x_j − y_j|; pangkatkan dengan q; jumlahkan seluruh p suku; tarik akar ke-q.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara (1, 1) dan (5, 4): d_{L1} = |−4| + |−3| = 7; d_{L2} = √(16+9) = 5; d_{L3} = (64+27)^{1/3} = 91^{1/3} ≈ 4,4979. Latihan: tunjukkan jarak Chebyshev untuk pasangan titik ini adalah 4.</p>
  <h4>Batas Cakupan</h4><p>Metrik fraksional (0 &lt; q &lt; 1) tidak memenuhi ketaksamaan segitiga dan berada di luar pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada perbandingan metrik klaster di Bab 13D; merujuk Kaufman &amp; Rousseeuw (1990, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jarak Manhattan selalu lebih kecil daripada jarak Euclidean (padahal d_{L1} ≥ d_{L2}).</p>
  </details>
  <details>
  <summary><h3>C. Jarak Mahalanobis D_M</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak statistik yang memperhitungkan baik perbedaan ragam maupun korelasi antarpeubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak Mahalanobis kuadrat D_M^2 dari vektor rata-rata x̄ dan menjelaskan mengapa ia bebas satuan.</p>
  <h4>Poin bahasan</h4><p>Kelebihan D_M dibanding Euclidean terbobot saat peubah saling berkorelasi; sifat invariansi terhadap transformasi linier nonsingular; syarat S harus dapat dibalik (nonsingular).</p>
  <h4>Definisi &amp; notasi</h4><p>D_M(x, y) = √[(x − y)^T S^{-1} (x − y)]; jarak terhadap pusat data D_M(x_i, x̄) = √[(x_i − x̄)^T S^{-1} (x_i − x̄)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung invers S^{-1}; (2) bentuk vektor selisih d = x − y; (3) hitung bentuk kuadrat d^T S^{-1} d; (4) tarik akar kuadrat untuk D_M.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X 5×2: S^{-1} = (1/24)[[214, −46], [−46, 10]]. Untuk obs 1 (2, 60), d = (−4, −18)^T → D_M^2 = 1,6667 dan D_M ≈ 1,2910. Sebaliknya untuk titik anomali (2, 95), d = (−4, 17)^T → D_M^2 = 523,75 dan D_M ≈ 22,8856! Latihan: periksa apakah titik (2, 95) tampak ekstrem secara univariat.</p>
  <h4>Batas Cakupan</h4><p>Jika S singular (kolinearitas sempurna atau n ≤ p), D_M standar tidak terdefinisi; regularisasi ridge tidak dibahas di pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi deteksi pencilan (Bab 4F) dan pemisahan kelompok LDA (Bab 17E); merujuk Johnson &amp; Wichern (2007, Bab 1.5) serta Rencher &amp; Christensen (2012, Bab 3.2).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor invers S^{-1} atau menganggap D_M sama dengan Euclidean terbobot ketika korelasi antarpeubah tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Elipsoid konsentrasi dan interpretasi korelasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konstanta jarak Mahalanobis dengan kontur elips berpusat di x̄.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan bentuk, orientasi, dan kemiringan elips konsentrasi 2D dari korelasi dan nilai eigen.</p>
  <h4>Poin bahasan</h4><p>Kontur D_M^2(x, x̄) = c^2 sebagai elips pada p=2 dan elipsoid pada p ≥ 3; hubungan sumbu panjang elips dengan korelasi positif/negatif; alasan titik tegak lurus terhadap sumbu utama cepat memiliki D_M besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan {x ∈ R^p : (x − x̄)^T S^{-1} (x − x̄) ≤ c^2} mendefinisikan elipsoid tertutup berpusat di x̄.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati tanda s_12: positif memiringkan sumbu utama ke kuadran I–III, negatif ke II–IV, dan nol menghasilkan sumbu sejajar koordinat; bandingkan titik di ujung sumbu panjang vs sumbu pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik (2, 60) terletak jauh dari (6, 78) secara Euclidean namun berada tepat di koridor tren (D_M = 1,2910), sedangkan (2, 95) memotong sumbu pendek sehingga D_M melonjak ke 22,8856. Latihan: gambarkan sketsa elips untuk r = 0, r = +0,9, dan r = −0,9.</p>
  <h4>Batas Cakupan</h4><p>Penggambaran elipsoid interaktif 3D berada di Buku 36; di sini difokuskan pada geometri 2D dan penalaran umum.</p>
  <h4>Keterkaitan</h4><p>Menjembatani jarak Mahalanobis (Bab 4C) dengan arah sumbu utama vektor eigen pada Bab 5B; merujuk Johnson &amp; Wichern (2007, Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Menggambar lingkaran sebagai batas jarak normal pada dua peubah yang berkorelasi kuat.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien kemiripan biner dan data campuran (Gower)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas gagasan kedekatan ke data biner, nominal, dan tipe campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien Jaccard untuk biner asimetris serta jarak Gower untuk data bertipe campuran.</p>
  <h4>Poin bahasan</h4><p>Mengapa kecocokan 0-0 (negative match) sering menyesatkan pada biner asimetris; beda Simple Matching Coefficient (SMC) vs Jaccard; rata-rata terbobot Gower pada [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jaccard: J = a / (a + b + c); SMC = (a+d)/(a+b+c+d); Gower: s_G(i, k) = [∑_j w_ijk s_ijk] / [∑_j w_ijk], jarak d_G = 1 − s_G.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk biner: bentuk tabel 2×2 hitungan (a=1-1, b=1-0, c=0-1, d=0-0) lalu pilih SMC (simetris) atau Jaccard (asimetris). Untuk campuran: hitung s_ijk tiap peubah pada [0, 1] lalu rata-ratakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pasien memiliki 2 gejala sama (a=2), 1 gejala hanya pada A (b=1), 1 hanya pada B (c=1), dan 6 gejala sama-sama tidak ada (d=6): J = 2/4 = 0,50 sedangkan SMC = 8/10 = 0,80. Latihan: hitung d_G untuk 1 peubah biner simetris dan 1 peubah kontinu rentang 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup seluruh varian koefisien taksonomi numerik (Dice, Tanimoto, Sokal-Michener).</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal pilihan metrik klaster campuran pada Bab 13D; merujuk Kaufman &amp; Rousseeuw (1990, Bab 1.2) dan Johnson &amp; Wichern (2007, Bab 12.2).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kesamaan 0-0 pada fitur langka sehingga dua objek tanpa atribut bersama tampak sangat mirip.</p>
  </details>
  <details>
  <summary><h3>F. Deteksi pencilan multivariat dengan kuantil χ²</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan D_M^2 terhadap ambang sebaran chi-kuadrat untuk menyaring anomali multivariat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan ambang χ²_{p; 1−α} untuk menandai kandidat pencilan multivariat dan membuat plot Q-Q chi-kuadrat secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Hampiran sebaran D_M^2 ~ χ²_p di bawah normalitas multivariat dan n cukup besar; sifat efek masking (pencilan ganda saling menyembunyikan) dan swamping; perlunya inspeksi substantif sebelum penghapusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria saringan awal: tandai pengamatan i sebagai kandidat pencilan jika D_M^2(x_i, x̄) &gt; χ²_{p; 0,975} atau χ²_{p; 0,99}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung D_M^2 untuk semua n baris; (2) urutkan naik; (3) bandingkan nilai terbesar terhadap kuantil χ²_p (misalnya untuk p=2: χ²_{2; 0,975} ≈ 7,38, χ²_{2; 0,99} ≈ 9,21); (4) tinjau baris yang melampaui ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data X 5×2, nilai titik anomali (2, 95) adalah D_M^2 = 523,75 &gt;&gt; 9,21 (p=2), terdeteksi jelas sebagai pencilan multivariat. Latihan: cari ambang χ²_{4; 0,99} = 13,28 untuk kasus 4 indikator pada Bab 20.</p>
  <h4>Batas Cakupan</h4><p>Koreksi sampel kecil (sebaran Beta untuk (n/(n−1)^2) D_M^2) hanya disebut sebagai catatan kehati-hatian.</p>
  <h4>Keterkaitan</h4><p>Melengkapi saringan awal Bab 1D dan dipakai langsung pada pemeriksaan data studi kasus Bab 20B; merujuk Johnson &amp; Wichern (2007, Bab 4.6–4.7).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan D_M^2 ketika satu pencilan ekstrem telah menarik x̄ dan menggembungkan S sehingga pencilan lain tampak normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Nilai Eigen, Vektor Eigen, dan Dekomposisi Spektral untuk Statistika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan perangkat aljabar eigen secara operasional — bukan teori abstrak — sebagai mesin penggerak PCA, analisis faktor, dan analisis diskriminan kanonis.</p>
  <details>
  <summary><h3>A. Dekomposisi spektral matriks simetris S dan R</h3></summary>
  <p><strong>Catatan:</strong> Memecah matriks kovarians/korelasi ke dalam pasangan nilai eigen riil tak negatif dan vektor eigen ortonormal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi pasangan (λ_k, e_k) dari persamaan karakteristik |S − λI| = 0 dan menuliskan faktorisasi S = P Λ P^T.</p>
  <h4>Poin bahasan</h4><p>Jaminan nilai eigen riil dan tak negatif untuk matriks simetris semi-definit positif; urutan λ_1 ≥ λ_2 ≥ ... ≥ λ_p ≥ 0; penulisan dekomposisi spektral sebagai jumlah matriks peringkat satu.</p>
  <h4>Definisi &amp; notasi</h4><p>S e_k = λ_k e_k dengan ||e_k|| = 1; S = P Λ P^T = ∑_{k=1}^p λ_k e_k e_k^T, dengan P = [e_1 ... e_p] ortogonal (P^T P = I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk p=2: (1) selesaikan det(S − λI) = 0; (2) urutkan λ_1 ≥ λ_2; (3) cari vektor nol (S − λ_k I)v_k = 0 lalu normalisasi e_k = v_k / ||v_k||; (4) verifikasi P Λ P^T = S.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = [[10, 46], [46, 214]]: λ^2 − 224λ + 24 = 0 → λ_1 ≈ 223,8928 dan λ_2 ≈ 0,1072; vektor eigen e_1 ≈ (0,2103, 0,9776)^T, e_2 ≈ (−0,9776, 0,2103)^T. Latihan: cek e_1^T e_2 = 0 dan e_1^T S e_1 = λ_1.</p>
  <h4>Batas Cakupan</h4><p>Bukti teorema spektral umum berada di cabang Aljabar; buku ini fokus pada pembacaan dan pemakaian statistiknya.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung penurunan PCA (Bab 6), perhitungan Bab 7, dan faktorisasi EFA (Bab 11A); merujuk Johnson &amp; Wichern (2007, Bab 2.3) serta Rencher &amp; Christensen (2012, Bab 2.11).</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalisasi vektor eigen sehingga ||e_k|| ≠ 1 dan akibatnya λ_k tidak lagi sama dengan variansi komponen.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi geometris sumbu utama ortonormal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan vektor eigen sebagai rotasi sistem koordinat baru yang menyelaraskan sumbu dengan arah variansi terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan arah e_1 dan e_2 sebagai rotasi sudut tanpa mengubah jarak Euclidean maupun bentuk data.</p>
  <h4>Poin bahasan</h4><p>Sifat matriks ortogonal P sebagai rotasi (atau refleksi) kaku; tidak ada distorsi jarak antar titik; ambiguitas tanda (±e_k) yang tidak mengubah arah sumbu utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk rotasi y = P^T x: ||y|| = ||x|| dan sudut antara dua vektor dipertahankan; e_k dan −e_k merepresentasikan garis sumbu yang identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut rotasi θ = arctan(e_{21}/e_{11}) pada 2D; interpretasikan arah tanda positif/negatif relatif antar elemen e_k, bukan tanda absolutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data X 5×2, e_1 ≈ (0,2103, 0,9776)^T membentuk sumbu utama hampir sejajar sumbu X2 (sudut ~77,9° terhadap sumbu X1). Latihan: tunjukkan bahwa −e_1 memberikan nilai λ_1 yang sama persis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas grup ortogonal O(p) atau teori Lie (cabang Aljabar/Geometri lanjut).</p>
  <h4>Keterkaitan</h4><p>Membantu membaca bobot dan biplot PCA pada Bab 9A–C; merujuk Jolliffe (2002, Bab 1.1).</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan tanda +/− pada seluruh elemen vektor eigen hasil dua perangkat lunak berarti solusi PCA berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan trace, determinan, dan nilai eigen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara operasional bahwa total variansi dan variansi tergeneralisasi diawetkan dalam nilai eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan identitas ∑ λ_k = tr(S) dan ∏ λ_k = |S| sebagai alat uji kebenaran hitung nilai eigen.</p>
  <h4>Poin bahasan</h4><p>Pelestarian trace sebagai kekekalan total variansi setelah rotasi; pelestarian determinan sebagai kekekalan volume elipsoid; penggunaan keduanya untuk verifikasi hitung manual.</p>
  <h4>Definisi &amp; notasi</h4><p>tr(S) = ∑_{k=1}^p λ_k; |S| = ∏_{k=1}^p λ_k; pada matriks korelasi R berlaku tr(R) = ∑_{k=1}^p λ_k = p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah menghitung semua nilai eigen: (1) jumlahkan dan cocokkan dengan tr(S) atau p; (2) kalikan dan cocokkan dengan |S| atau |R|; (3) jika selisih melebihi toleransi pembulatan, ulangi perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S = [[10, 46], [46, 214]]: λ_1 + λ_2 = 223,8928 + 0,1072 = 224,0000 = tr(S); λ_1 λ_2 = 223,8928 × 0,1072 ≈ 24,0000 = |S|. Latihan: cek identitas yang sama pada R_3×3 dengan λ = (2,4032, 0,4138, 0,1830).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas invers Moore-Penrose untuk kasus determinan nol.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk memverifikasi seluruh perhitungan PCA di Bab 7 dan proporsi variansi di Bab 8A; merujuk Rencher &amp; Christensen (2012, Bab 2.11).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan analisis proporsi variansi tanpa mengecek apakah jumlah nilai eigen sama dengan tr(S) atau p.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi nilai singular (SVD) matriks terpusat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hubungan langsung antara nilai singular X̃ dan nilai eigen S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan dekomposisi X̃ = U Σ_s V^T dengan vektor muatan PCA (V) dan nilai eigen S (σ_k^2 / (n−1)).</p>
  <h4>Poin bahasan</h4><p>Faktorisasi matriks persegi panjang X̃ tanpa perlu membentuk X̃^T X̃ terlebih dahulu; alasan perangkat lunak modern menggunakan SVD untuk kestabilan numerik; hubungan skor Z = U Σ_s.</p>
  <h4>Definisi &amp; notasi</h4><p>X̃_{n×p} = U_{n×r} Σ_{r×r} V_{r×p}^T, dengan U^T U = V^T V = I_r; maka S = (1/(n−1)) V Σ^2 V^T sehingga λ_k = σ_k^2 / (n−1) dan e_k = v_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan λ_k = σ_k^2/(n−1) untuk membaca keluaran SVD; identifikasi skor PC_k sebagai σ_k u_k dan bobot sebagai v_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X̃ 5×2 memiliki nilai eigen S sebesar 223,8928 dan 0,1072, maka nilai singularnya adalah σ_1 = √(4 × 223,8928) ≈ 29,9261 dan σ_2 = √(4 × 0,1072) ≈ 0,6548. Latihan: verifikasi σ_1^2 + σ_2^2 = 4 × tr(S) = 896.</p>
  <h4>Batas Cakupan</h4><p>Algoritma iteratif komputasi SVD (Golub-Reinsch, QR) tidak dibahas di sini dan merupakan ranah Ilmu Komputer/Analisis Numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aproksimasi rank-k Eckart-Young pada Bab 7E dan memperjelas hubungan ke Buku 36; merujuk Jolliffe (2002, Bab 3.5).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai singular σ_k sama langsung dengan nilai eigen λ_k tanpa mengkuadratkan dan membagi (n − 1).</p>
  </details>
  <details>
  <summary><h3>E. Kondisi multikolinearitas dan nilai eigen mendekati nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak korelasi sangat tinggi terhadap stabilitas invers S^{-1} dan angka kondisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali multikolinearitas parah dari nilai eigen terkecil λ_p yang sangat kecil dan angka kondisi κ = λ_1 / λ_p.</p>
  <h4>Poin bahasan</h4><p>Makna nilai eigen hampir nol sebagai dimensi redundan (kombinasi linier hampir tetap); pembesaran ekstrem galat inversi saat λ_p → 0; konsekuensi bagi D_M dan LDA namun peluang bagi PCA.</p>
  <h4>Definisi &amp; notasi</h4><p>Angka kondisi spektral matriks kovarians/korelasi: κ = λ_1 / λ_p (untuk λ_p &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio λ_1 / λ_p; bila κ sangat besar (misal &gt; 100 pada R), periksa peubah mana yang mendominasi vektor eigen terkecil e_p untuk mengidentifikasi kombinasi kolinear.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S 2×2: κ = 223,8928 / 0,1072 ≈ 2.088,6; pada R 2×2: κ = 1,9944 / 0,0056 ≈ 356,1, menandakan kolinearitas sangat kuat antara X1 dan X2. Latihan: interpretasikan e_2 = (−0,9776, 0,2103)^T sebagai hubungan linier hampir konstan.</p>
  <h4>Batas Cakupan</h4><p>Regresi ridge dan regularisasi penalti berada di luar ruang pengantar buku ini (lihat rumpun 05 dan komputasi lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa reduksi dimensi PCA (Bab 6) berhasil merangkum 99,7% variansi hanya dengan 1 komponen; merujuk Jolliffe (2002, Bab 3.4).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan invers S^{-1} dalam LDA atau D_M ketika λ_p ≈ 0 tanpa memeriksa stabilitas numerik maupun redundansi peubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gagasan dan Formulasi Analisis Komponen Utama (PCA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan PCA sebagai masalah optimasi variansi berkendala, menurunkan komponen utama secara berurutan, serta membandingkan PCA populasi vs sampel dan PCA dari S vs R.</p>
  <details>
  <summary><h3>A. Komponen utama pertama sebagai pemaksimum variansi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan PC_1 sebagai kombinasi linier berpanjang satu dengan variansi terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis masalah optimasi Rayleigh untuk a_1 dan membuktikan secara ringkas mengapa solusinya adalah vektor eigen e_1.</p>
  <h4>Poin bahasan</h4><p>Fungsi objektif max a_1^T S a_1 dengan kendala a_1^T a_1 = 1; pengali Lagrange λ_1; alasan kendala normalisasi mutlak diperlukan agar variansi tidak membesar tanpa batas.</p>
  <h4>Definisi &amp; notasi</h4><p>PC_1 = a_1^T x̃; L(a_1, λ_1) = a_1^T S a_1 − λ_1(a_1^T a_1 − 1); kondisi stasioner (S − λ_1 I) a_1 = 0 sehingga Var(PC_1) = λ_1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) turunkan L terhadap a_1 dan samakan dengan 0; (2) peroleh S a_1 = λ_1 a_1; (3) pilih pasangan dengan λ terbesar λ_1 sehingga a_1 = e_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S = [[10, 46], [46, 214]], memilih a = (1, 0)^T memberi variansi 10, memilih (0, 1)^T memberi 214, sedangkan e_1 = (0,2103, 0,9776)^T memberi maksimum 223,8928. Latihan: hitung variansi untuk a = (0,7071, 0,7071)^T dan bandingkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan bukti ketaksamaan Courant-Fischer penuh; cukup argumen pengali Lagrange standar.</p>
  <h4>Keterkaitan</h4><p>Menggunakan sifat variansi kombinasi linier Bab 2F dan dekomposisi spektral Bab 5A; merujuk Johnson &amp; Wichern (2007, Bab 8.2) dan Jolliffe (2002, Bab 1.1).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memaksimalkan a_1^T S a_1 tanpa kendala panjang vektor, sehingga tidak ada solusi terbatas.</p>
  </details>
  <details>
  <summary><h3>B. Komponen utama berikutnya dan sifat ketakberkorelasian</h3></summary>
  <p><strong>Catatan:</strong> Membangun PC_2 hingga PC_p yang saling ortogonal dan tidak berkorelasi satu sama lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dua syarat kendala PC_k (unit norm dan ortogonal terhadap PC_1,...,PC_{k−1}) serta membuktikan Cov(PC_j, PC_k) = 0.</p>
  <h4>Poin bahasan</h4><p>Kendala ortogonalitas e_k^T e_j = 0 untuk j &lt; k; konsekuensi Cov(PC_j, PC_k) = e_j^T S e_k = λ_k e_j^T e_k = 0; matriks kovarians skor komponen utama berbentuk diagonal Λ.</p>
  <h4>Definisi &amp; notasi</h4><p>PC_k = e_k^T x̃; Var(PC_k) = λ_k; Cov(PC_j, PC_k) = 0 (j ≠ k); Cov(Z) = Λ = diag(λ_1, ..., λ_p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah PC_1 ditemukan, tambahkan syarat a_2^T e_1 = 0 pada Lagrange dan lanjutkan iteratif sampai p komponen; periksa bahwa korelasi antar seluruh skor PC_j dan PC_k bernilai 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data X 5×2, PC_1 dan PC_2 memiliki variansi 223,8928 dan 0,1072 serta kovarians 0. Latihan: verifikasi secara numerik bahwa e_1^T S e_2 = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas PCA fungsional (FPCA) maupun sparse PCA.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan skor lengkap pada Bab 7C; merujuk Jolliffe (2002, Bab 1.1 &amp; 2.1).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ketakberkorelasian antar komponen utama berarti komponen tersebut selalu independen secara statistik pada data non-normal.</p>
  </details>
  <details>
  <summary><h3>C. PCA populasi versus PCA sampel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan parameter populasi (Σ, λ_k, γ_k) dari dugaan sampel (S, λ̂_k, ê_k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan notasi populasi dan sampel dalam PCA serta memahami sumber keragaman sampling.</p>
  <h4>Poin bahasan</h4><p>Definisi PCA populasi dari Σ; konsistensi sampel ketika n → ∞; ketidakstabilan vektor eigen bila dua nilai eigen berdekatan (λ_k ≈ λ_{k+1}); perlunya kehati-hatian pada rasio n/p kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Populasi: Σ = Γ Λ Γ^T dengan nilai eigen λ_k; Sampel: S = P Λ̂ P^T dengan dugaan λ̂_k dan vektor eigen ê_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu nyatakan apakah analisis bersifat deskriptif sampel (tanpa asumsi normalitas) atau inferensial populasi (membutuhkan n besar dan nilai eigen terpisah jelas).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sampel kecil n = 5, nilai λ̂_1 = 223,8928 bersifat deskriptif kuat bagi data amatan tetapi berfluktuasi tinggi bila diambil 5 mahasiswa lain. Latihan: jelaskan mengapa arah ê_2 dan ê_3 mudah bertukar jika λ_2 ≈ λ_3.</p>
  <h4>Batas Cakupan</h4><p>Uji hipotesis asimtotik kesamaan nilai eigen (Anderson) tidak diwajibkan pada pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas inferensi pada Bab 8 dan Bab 12; merujuk Johnson &amp; Wichern (2007, Bab 8.2–8.3).</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasikan bobot PCA dari sampel n = 10 secara mutlak ke populasi luas tanpa melaporkan ukuran sampel maupun kestabilan.</p>
  </details>
  <details>
  <summary><h3>D. PCA dari matriks kovarians S versus matriks korelasi R</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa PCA pada S dan PCA pada R menghasilkan komponen dan proporsi variansi yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil PCA dari S dan R pada dataset yang sama serta menjelaskan mengapa keduanya tidak saling terkait lewat penskalaan sederhana.</p>
  <h4>Poin bahasan</h4><p>Ketidaksederhanaan hubungan antara nilai eigen S dan R; dominasi peubah bervariansi besar pada S; sifat tr(R) = p dan bobot setara tiap peubah pada R.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari S: S e_k = λ_k e_k, total variansi ∑ λ_k = tr(S). Dari R: R a_k = μ_k a_k, total variansi ∑ μ_k = p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan PCA pada R jika satuan berbeda atau variansi tidak mencerminkan kepentingan; jalankan pada S hanya jika satuan seragam dan besar ragam memang bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data X 5×2: PVE PC_1 dari S adalah 223,8928/224 = 99,95% (didominasi X2 dengan bobot 0,9776), sedangkan dari R adalah 1,9944/2 = 99,72% dengan bobot seimbang (0,7071, 0,7071). Latihan: bandingkan kontribusi X1 pada kedua versi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas PCA dari matriks kovarians berbobot (weighted PCA).</p>
  <h4>Keterkaitan</h4><p>Merupakan penerapan langsung aturan S vs R dari Bab 3E; merujuk Jolliffe (2002, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Mengira bobot PCA dari R cukup diperoleh dengan membagi bobot PCA dari S oleh simpangan baku s_j.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakinvariansi skala dan asumsi linieritas</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan sifat-sifat dasar yang sering disalahpahami tentang PCA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dua keterbatasan struktural utama PCA: non-invariansi skala pada S dan pembatasan pada proyeksi linier.</p>
  <h4>Poin bahasan</h4><p>PCA pada S berubah bila satu kolom dikalikan konstanta; PCA hanya melihat korelasi linier (tidak menangkap struktur melengkung seperti lingkaran atau parabola); sensitivitas kuadratik terhadap pencilan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk transformasi diagonal D_c ≠ c I, nilai eigen D_c S D_c bukan kelipatan nilai eigen S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memakai PCA: (1) pastikan hubungan antarpeubah cukup linier lewat sebar pasangan; (2) tangani pembakuan jika skala berbeda; (3) periksa pencilan dengan D_M^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X1 = cos(t) dan X2 = sin(t) sepanjang lingkaran penuh, korelasi Pearson = 0 sehingga PCA gagal mereduksi 2 dimensi ke 1 sudut t. Latihan: jelaskan mengapa transformasi skala tidak memengaruhi PCA pada R.</p>
  <h4>Batas Cakupan</h4><p>Metode reduksi nonlinier (Kernel PCA, Isomap, UMAP) menjadi ranah pembelajaran mesin Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju peringatan interpretasi pada Bab 9D–E; merujuk Jolliffe (2002, Bab 1.1 &amp; 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PCA untuk menyimpulkan tidak ada struktur sama sekali ketika sebenarnya hubungannya berbentuk kurva nonlinier.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Perhitungan Langkah demi Langkah PCA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu eksekusi numerik penuh PCA mulai dari kasus 2 peubah (S dan R), penghitungan skor, korelasi muatan, rekonstruksi aproksimasi rank-k, hingga kasus 3 peubah terverifikasi.</p>
  <details>
  <summary><h3>A. Kasus 2 peubah dari matriks kovarians S</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai eigen, vektor eigen, dan proporsi variansi dari S 2×2 secara analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan karakteristik kuadrat untuk S 2×2 dan menentukan PC_1 serta PC_2 lengkap.</p>
  <h4>Poin bahasan</h4><p>Polinomial karakteristik λ^2 − (s_11+s_22)λ + (s_11 s_22 − s_12^2) = 0; rumus kuadrat; penentuan vektor eigen dari baris pertama (s_11 − λ)v_1 + s_12 v_2 = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>λ_{1,2} = [tr(S) ± √((s_11 − s_22)^2 + 4 s_12^2)] / 2; PVE_k = λ_k / tr(S).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung tr(S) dan |S|; (2) selesaikan λ_1, λ_2; (3) substitusikan λ_k ke (S − λ_k I)v = 0; (4) normalisasi v agar berpanjang 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = [[10, 46], [46, 214]]: tr=224, diskriminan = (−204)^2 + 4(46)^2 = 41.616 + 8.464 = 50.080, √50.080 ≈ 223,7856 → λ_1 = 223,8928 (99,95%), λ_2 = 0,1072 (0,05%). Latihan: kerjakan ulang untuk S = [[5, 2], [2, 2]].</p>
  <h4>Batas Cakupan</h4><p>Rumus analitik sederhana ini hanya berlaku praktis untuk p = 2; untuk p ≥ 3 gunakan bantuan komputasi atau contoh terstruktur.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh hitung utama bagi Bab 7C–E; merujuk Johnson &amp; Wichern (2007, Bab 8.2).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada −b ± √Δ atau lupa mengecek λ_1 + λ_2 = tr(S).</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2 peubah dari matriks korelasi R</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan rumus tertutup sangat sederhana untuk PCA pada R 2×2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menafsirkan solusi PCA baku untuk dua peubah dengan korelasi r.</p>
  <h4>Poin bahasan</h4><p>Hasil universal λ_1 = 1 + |r| dan λ_2 = 1 − |r|; vektor eigen konstan (±1/√2, 1/√2)^T tanpa memandang besar |r| (selama r ≠ 0); makna proporsi variansi (1 + |r|)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>R = [[1, r], [r, 1]]; λ_1 = 1 + |r|, λ_2 = 1 − |r|; untuk r &gt; 0, e_1 = (0,7071, 0,7071)^T dan e_2 = (−0,7071, 0,7071)^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tanda r; ambil e_1 searah tanda r dan e_2 tegak lurus; hitung PVE_1 = (1 + |r|)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X 5×2, r = 0,9944 → λ_1 = 1,9944 (99,72%), λ_2 = 0,0056 (0,28%), e_1 = (0,7071, 0,7071)^T. Latihan: tentukan PC_1 dan PVE jika r = −0,60.</p>
  <h4>Batas Cakupan</h4><p>Keunikan bentuk e_1 = (1/√2, 1/√2)^T hilang saat p ≥ 3 kecuali korelasi seluruh pasangan sama (equicorrelated).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan S vs R (Bab 6D) dengan hasil praktis; merujuk Jolliffe (2002, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan λ_1 = 1 + r ketika r bernilai negatif sehingga λ_1 justru menjadi nilai eigen terkecil.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung skor komponen utama Z = X̃ A</h3></summary>
  <p><strong>Catatan:</strong> Memproyeksikan setiap pengamatan terpusat ke sumbu komponen utama baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tabel skor komponen utama Z serta memverifikasi rata-rata nol dan variansi sama dengan λ_k.</p>
  <h4>Poin bahasan</h4><p>Rumus proyeksi baris z_ik = e_k^T x̃_i; verifikasi rata-rata kolom z̄_k = 0 dan variansi kolom s_{Z_k}^2 = λ_k; pemakaian skor Z sebagai koordinat plot 2D atau input analisis lanjutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Z_{n×p} = X̃_{n×p} P_{p×p}, dengan baris ke-i: z_ik = ∑_{j=1}^p e_jk x̃_ij.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan matriks data sudah terpusat (X̃ atau Z_baku); (2) kalikan tiap baris dengan kolom e_k; (3) cek rata-rata kolom skor = 0 dan variansi = λ_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X 5×2 (dari S), e_1 = (0,2103, 0,9776)^T, e_2 = (−0,9776, 0,2103)^T. Baris 1 x̃_1 = (−4, −18) → z_11 = −18,4387 dan z_12 = 0,1260. Seluruh PC_1: (−18,4387; −8,2417; −1,9553; 8,2417; 20,3940). Latihan: hitung skor PC_2 untuk obs 5 (4, 20).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan skor PC sebagai fitur model prediksi mesin (PCR/klasifikasi) dijelaskan batasnya agar tidak mencampuri cakupan rumpun 05/Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menggunakan vektor eigen Bab 7A dan dipakai pada interpretasi biplot Bab 9C; merujuk Johnson &amp; Wichern (2007, Bab 8.3).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan vektor eigen dengan data mentah X (belum terpusat), sehingga rata-rata skor tidak nol dan tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>D. Korelasi peubah asli dengan komponen (muatan komponen)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung korelasi antara X_j dan PC_k sebagai ukuran kontribusi yang mudah ditafsirkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung matriks muatan r_{X_j, PC_k} serta memverifikasi identitas jumlah kuadrat per baris dan kolom.</p>
  <h4>Poin bahasan</h4><p>Beda antara koefisien/bobot vektor eigen (e_jk) dan korelasi muatan (r_{X_j, PC_k}); sifat jumlah kuadrat sepanjang satu kolom = λ_k (untuk R); makna muatan besar mendekati ±1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari S: r_{X_j, PC_k} = e_jk √λ_k / √s_jj. Dari R: r_{X_j, PC_k} = a_jk √λ_k (karena s_jj = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan bobot e_jk dengan √λ_k dan bagi dengan √s_jj; periksa bahwa kuadrat seluruh muatan bagi satu peubah j lintas semua p komponen berjumlah tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R_3×3 dengan λ_1 = 2,4032 dan a_1 = (0,5787, 0,6036, 0,5485)^T: muatan PC_1 adalah (0,8970, 0,9356, 0,8503). Cek jumlah kuadrat: 0,8970^2 + 0,9356^2 + 0,8503^2 = 2,4032 = λ_1! Latihan: hitung r_{X_1, PC_1} pada data S 2×2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan istilah 'factor loading' EFA secara rancu; di sini disebut muatan komponen PCA.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar lingkaran korelasi (Bab 9B) dan titik sambung metode faktor PC pada Bab 11A; merujuk Johnson &amp; Wichern (2007, Bab 8.2).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai bobot e_jk dengan korelasi r_{X_j, PC_k} sehingga menafsirkan peubah dengan bobot 0,57 sebagai berkorelasi sedang padahal muatannya 0,90.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi data rank-k dan galat Frobenius</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa baik m komponen pertama merekonstruksi kembali matriks data asli X̃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung aproksimasi X̃_(m) = Z_(m) P_(m)^T dan besar galat kuadrat total (norma Frobenius).</p>
  <h4>Poin bahasan</h4><p>Proyeksi balik dari ruang berdimensi m ke R^p; hubungan tepat antara galat rekonstruksi total dan jumlah nilai eigen yang dibuang (n−1) ∑_{k=m+1}^p λ_k; arti praktis kompresi data.</p>
  <h4>Definisi &amp; notasi</h4><p>X̃_(m) = ∑_{k=1}^m z_k e_k^T; ||X̃ − X̃_(m)||_F^2 = (n − 1) ∑_{k=m+1}^p λ_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan skor PC_1 dengan e_1^T untuk mendapat X̃_(1); kurangkan dari X̃ untuk melihat residu; jumlahkan kuadrat semua residu dan cocokkan dengan (n−1)λ_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X 5×2, mempertahankan m = 1 memberi residu kuadrat total = 4 × λ_2 = 4 × 0,1072 = 0,4288 dibandingkan total energi data 4 × 224 = 896 (galat hanya 0,048%). Latihan: rekonstruksi baris 1 x̃_1 ≈ z_11 e_1^T = (−3,8777, −18,0257) dan bandingkan terhadap (−4, −18).</p>
  <h4>Batas Cakupan</h4><p>Teorema Eckart-Young-Mirsky dirujuk tanpa pembuktian formal penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan SVD Bab 5D ke evaluasi kualitas reduksi Bab 8A; merujuk Jolliffe (2002, Bab 3.5).</p>
  <h4>Kesalahan umum</h4><p>Mengira aproksimasi rank-1 selalu akurat pada setiap baris individu meskipun galat rata-rata globalnya kecil.</p>
  </details>
  <details>
  <summary><h3>F. Contoh terpadu PCA 3 peubah dari matriks R</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh langkah PCA (nilai eigen, vektor eigen, PVE, dan muatan) pada kasus 3×3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan dan menafsirkan output PCA lengkap pada matriks korelasi 3×3.</p>
  <h4>Poin bahasan</h4><p>Pembacaan keluaran nilai eigen terurut, pemeriksaan tr(R)=3, pemilihan m=1 atau m=2 berdasarkan PVE, serta interpretasi struktur bobot bersama (size component).</p>
  <h4>Definisi &amp; notasi</h4><p>R = [[1,00, 0,80, 0,60], [0,80, 1,00, 0,70], [0,60, 0,70, 1,00]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) verifikasi tr(R)=3; (2) periksa λ_1, λ_2, λ_3 dan PVE kumulatif; (3) tafsirkan vektor eigen e_1; (4) hitung muatan korelasi tiap peubah terhadap PC_1.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai eigen R_3×3 adalah λ = (2,4032; 0,4138; 0,1830) dengan PVE (80,11%; 13,79%; 6,10%). Karena e_1 = (0,5787, 0,6036, 0,5485)^T semua bertanda positif hampir setara, PC_1 adalah komponen ukuran/kinerja umum yang menyerap 80,11% variansi. Latihan: cek ∑ λ_k = 3,0000 dan bandingkan λ_1 vs kriteria Kaiser.</p>
  <h4>Batas Cakupan</h4><p>Menghitung akar polinomial kubik secara manual penuh tanpa perangkat lunak tidak diwajibkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dataset acuan berulang untuk pemilihan komponen (Bab 8) dan model faktor PC 1-faktor (Bab 11A); merujuk Johnson &amp; Wichern (2007, Bab 8.3).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen kedua yang mungkin menangkap kontras bermakna (misal X1 vs X3) bila tujuannya bukan sekadar skor gabungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemilihan Jumlah Komponen Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi objektif dan substantif untuk memutuskan berapa banyak komponen utama m yang dipertahankan, beserta kelebihan dan bias masing-masing aturan.</p>
  <details>
  <summary><h3>A. Proporsi variansi kumulatif (PVE)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ambang persen total variansi (misalnya 70%–85%) sebagai kriteria praktis utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung PVE individual dan kumulatif serta mengevaluasi kompromi antara keringkasan dan kehilangan informasi.</p>
  <h4>Poin bahasan</h4><p>PVE_k = λ_k / ∑ λ_j; PVE kumulatif C_m = ∑_{k=1}^m PVE_k; ketergantungan ambang pada bidang ilmu (ilmu alam sering &gt;85%, ilmu sosial sering 60%–75%).</p>
  <h4>Definisi &amp; notasi</h4><p>C_m = [∑_{k=1}^m λ_k] / [∑_{j=1}^p λ_j] × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel λ_k, PVE_k, dan C_m; tentukan m terkecil yang mencapai ambang target sembari memantau apakah komponen ke-(m+1) masih bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_3×3 (Bab 7F): C_1 = 80,11%, C_2 = 93,90%, C_3 = 100%. Dengan ambang 80%, m = 1 sudah memadai. Latihan: pada studi kasus Bab 20 (λ = 3,7562; 0,2257; 0,0174; 0,0007), tentukan m untuk ambang 90% dan 95%.</p>
  <h4>Batas Cakupan</h4><p>Ambang persen bersifat konvensi operasional, bukan hukum teoretis baku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perhitungan PCA Bab 7 ke kriteria pembanding di Bab 8B–D; merujuk Jolliffe (2002, Bab 6.1.1).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan ambang kaku 95% pada survei sikap berderau tinggi sehingga hampir tidak terjadi reduksi dimensi.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Kaiser (λ > 1 pada matriks R)</h3></summary>
  <p><strong>Catatan:</strong> Menilai aturan praktis yang mempertahankan komponen dengan variansi lebih besar dari satu peubah baku tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan Kaiser pada matriks korelasi R serta mengenali situasi ketika aturan ini terlalu banyak atau terlalu sedikit menahan komponen.</p>
  <h4>Poin bahasan</h4><p>Logika bahwa setiap peubah baku memiliki variansi 1 sehingga PC dengan λ &lt; 1 merangkum lebih sedikit informasi dari 1 peubah asli; kecenderungan *over-retention* saat p besar dan *boundary issue* di sekitar 0,98 vs 1,02.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PCA dari R: pertahankan k jika λ_k &gt; 1 (versi Jolliffe yang lebih longgar menyarankan 0,7 untuk sampel kecil, tetapi wajib dilaporkan eksplisit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiap λ_k hasil R dengan garis 1,0; catat jika ada nilai yang sangat dekat dengan 1,0 lalu uji silang dengan *scree plot* dan interpretabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_3×3 (λ = 2,4032; 0,4138; 0,1830), hanya λ_1 &gt; 1 sehingga Kaiser memilih m = 1. Latihan: jelaskan mengapa aturan λ &gt; 1 tidak sah diterapkan langsung pada matriks kovarians S.</p>
  <h4>Batas Cakupan</h4><p>Dilarang diterapkan pada matriks S (harus dibandingkan terhadap rata-rata diagonal tr(S)/p bila terpaksa).</p>
  <h4>Keterkaitan</h4><p>Melengkapi PVE (Bab 8A) dan dibandingkan dengan analisis paralel (Bab 8D); merujuk Jolliffe (2002, Bab 6.1.2) dan Hair dkk. (2019, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kriteria λ &gt; 1 pada PCA matriks kovarians S berskala rupiah sehingga seluruh komponen tampak 'penting'.</p>
  </details>
  <details>
  <summary><h3>C. Scree plot dan titik siku Cattell</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi titik perubahan kemiringan pada grafik nilai eigen terhadap nomor komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca *scree plot* untuk mengidentifikasi siku (*elbow*) dan memisahkan komponen struktur dari ekor derau (*scree*).</p>
  <h4>Poin bahasan</h4><p>Analogi lereng curam vs puing batuan (Cattell, 1966); sifat subjektif ketika terdapat dua siku atau penurunan landai; rekomendasi menahan komponen sebelum atau termasuk titik siku.</p>
  <h4>Definisi &amp; notasi</h4><p>Plot pasangan (k, λ_k) untuk k = 1, ..., p; periksa selisih penurunan Δ_k = λ_k − λ_{k+1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penurunan berurutan λ_k − λ_{k+1}; cari lokasi saat penurunan curam berubah menjadi mendatar; gabungkan pembacaan visual dengan PVE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus Bab 20 (λ = 3,7562; 0,2257; 0,0174; 0,0007), penurunan Δ_1 = 3,5305, Δ_2 = 0,2083, Δ_3 = 0,0167 — siku sangat tajam terjadi di k = 2 (menahan 1 komponen dominan). Latihan: sketsakan *scree plot* dari R_3×3 Bab 7F.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan grafik otomatis dibahas di Buku 36; di sini ditekankan kriteria pembacaannya.</p>
  <h4>Keterkaitan</h4><p>Berdampingan dengan analisis paralel pada Bab 8D; merujuk Jolliffe (2002, Bab 6.1.3) dan Johnson &amp; Wichern (2007, Bab 8.3).</p>
  <h4>Kesalahan umum</h4><p>Membuat keputusan m semata dari satu grafik *scree* yang landai tanpa memeriksa PVE atau makna tiap komponen.</p>
  </details>
  <details>
  <summary><h3>D. Analisis paralel Horn secara konseptual</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai eigen data aktual terhadap nilai eigen rata-rata dari data acak tak berkorelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja analisis paralel dan menggunakannya untuk menahan komponen yang melebihi derau sampling.</p>
  <h4>Poin bahasan</h4><p>Mengapa pada sampel kecil n, matriks korelasi data acak independen tetap memiliki λ_1 &gt; 1; ide membangkitkan B dataset acak (n × p) dan membandingkan λ_k aktual terhadap rata-rata/persentil-95 λ_k acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertahankan komponen k selama λ_k^{(aktual)} &gt; λ_k^{(acak, P95)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva *scree* aktual terhadap kurva acuan acak; titik potong terakhir di mana data aktual masih berada di atas acuan menentukan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12, p = 4 pada data acak independen, nilai eigen pertama sampel dapat dengan mudah melampaui 1,6 akibat derau ukuran sampel; hanya λ_1 aktual = 3,7562 yang tegas di atasnya. Latihan: jelaskan mengapa analisis paralel lebih ketat daripada Kaiser ketika p = 20 dan n = 50.</p>
  <h4>Batas Cakupan</h4><p>Eksekusi simulasi Monte Carlo penuh untuk menghasilkan kurva acak dirujuk ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai koreksi modern atas kelemahan Kaiser (Bab 8B); merujuk Hair dkk. (2019, Bab 3) dan Jolliffe (2002, Bab 6.1).</p>
  <h4>Kesalahan umum</h4><p>Menahan semua komponen dengan λ &gt; 1 pada data berukuran sampel kecil tanpa menyadari efek inflasi derau sampling.</p>
  </details>
  <details>
  <summary><h3>E. Validasi interpretabilitas substantif</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa keputusan m terakhir harus dapat dijelaskan dalam konteks disiplin asal data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan kriteria statistik (PVE, Kaiser, scree, paralel) dengan kejelasan makna komponen.</p>
  <h4>Poin bahasan</h4><p>Aturan bahwa komponen yang hanya mewakili satu peubah atau didominasi pencilan tidak stabil; keseimbangan parsimoni vs kelengkapan informasi; kewajiban melaporkan kriteria yang dipakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat akhir m = kesepakatan konsensus dari (1) PVE, (2) scree/paralel, dan (3) keterbacaan muatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat matriks perbandingan m dari tiap kriteria; periksa muatan komponen ke-m dan ke-(m+1); tolak komponen tambahan jika tidak memiliki pola substantif yang jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika PC_1 merangkum 80% dan PC_2 membedakan layanan ramah vs cepat dengan muatan jelas ±0,6, menahan m = 2 bisa dibenarkan meski λ_2 &lt; 1 bila tujuan studi memetakan dua sumbu layanan. Latihan: tulis 1 paragraf justifikasi m untuk kasus R_3×3.</p>
  <h4>Batas Cakupan</h4><p>Validasi ulang lintas sampel independen (split-sample) hanya dibahas konseptual.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantarkan interpretasi rinci di Bab 9; merujuk Jolliffe (2002, Bab 6.1).</p>
  <h4>Kesalahan umum</h4><p>Memilih m hanya demi mencapai satu angka ambang sewenang-wenang lalu memaksa memberi nama imajinatif pada komponen derau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interpretasi, Biplot, dan Keterbatasan PCA</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membaca makna komponen dari bobot dan korelasi muatan, menafsirkan biplot pengamatan-peubah secara akurat, serta mengantisipasi kerapuhan PCA terhadap pencilan dan nonlinieritas.</p>
  <details>
  <summary><h3>A. Membaca tanda dan magnitudo bobot: ukuran versus kontras</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pola komponen umum (ukuran) dan komponen pembeda (bentuk/kontras).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan bobot vektor eigen e_k secara tepat dengan membedakan komponen ukuran dan komponen kontras.</p>
  <h4>Poin bahasan</h4><p>Komponen ukuran: seluruh koefisien bertanda sama; komponen kontras/bentuk: campuran koefisien positif dan negatif; sifat relatif tanda (seluruh tanda boleh dibalik bersama).</p>
  <h4>Definisi &amp; notasi</h4><p>PC_k = ∑_{j=1}^p e_jk z_j; kontribusi relatif variansi peubah j ke arah e_k sebanding dengan e_jk^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda semua elemen e_k; urutkan |e_jk| dari terbesar ke terkecil; beri nama ringkas hanya dari peubah dengan bobot besar relatif terhadap rata-rata 1/√p.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bab 20 (4 indikator mutu), e_1 = (0,5123; 0,4945; 0,4803; 0,5121) semuanya positif ≈0,50 (indeks mutu menyeluruh), sedangkan e_2 = (−0,2354; −0,5961; 0,7615; 0,0969) mengontraskan keramahan (+) terhadap ketepatan (−). Latihan: beri label deskriptif bagi PC_1 dan PC_2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rotasi Varimax komponen utama (pengantar rotasi ditempatkan khusus di Analisis Faktor Bab 11D).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemilihan m Bab 8 dan diterapkan langsung pada studi kasus Bab 20C; merujuk Jolliffe (2002, Bab 4.2) dan Johnson &amp; Wichern (2007, Bab 8.3).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan bobot terbesar e_2 = +0,7615 sebagai 'semua indikator naik bersama' tanpa memperhatikan tanda negatif −0,5961.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran korelasi peubah-komponen</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi peubah pada bidang (PC_1, PC_2) berdasarkan korelasi muatan r_{X_j, PC_k}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kualitas representasi peubah dari jaraknya ke keliling lingkaran satuan serta sudut antarvektor peubah.</p>
  <h4>Poin bahasan</h4><p>Batas r_{X_j, PC_1}^2 + r_{X_j, PC_2}^2 ≤ 1; peubah dekat tepi lingkaran terwakili baik oleh 2 PC; sudut lancip ≈ korelasi positif tinggi, 90° ≈ tak berkorelasi, 180° ≈ korelasi negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang vektor peubah j di bidang (PC_1, PC_2) adalah √(r_{j1}^2 + r_{j2}^2) ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot titik (r_{j1}, r_{j2}) di dalam lingkaran jari-jari 1; hitung jaraknya ke pusat (kualitas representasi); tafsirkan sudut hanya bagi peubah yang dekat tepi lingkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_3×3, peubah X_2 memiliki muatan PC_1 = 0,9356 sehingga r_{21}^2 = 0,8754 (87,5% variansinya tertangkap hanya oleh 1 sumbu). Latihan: hitung panjang vektor dan kualitas representasi jika r_{j1}=0,40 dan r_{j2}=0,30.</p>
  <h4>Batas Cakupan</h4><p>Lingkaran satuan sempurna hanya berlaku pada PCA matriks korelasi R.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen peubah dalam biplot (Bab 9C); merujuk Jolliffe (2002, Bab 5.3).</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan korelasi antar dua peubah yang berada dekat titik asal (0, 0) padahal keduanya sebenarnya belum terwakili di bidang PC_1–PC_2.</p>
  </details>
  <details>
  <summary><h3>C. Membaca biplot secara operasional</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan plot skor pengamatan dan vektor peubah dalam satu bidang 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan posisi relatif pengamatan terhadap arah vektor peubah pada *distance biplot* dan *correlation biplot*.</p>
  <h4>Poin bahasan</h4><p>Dua jenis skala biplot (Gabriel, 1971): *row-metric preserving* (fokus jarak antar pengamatan) vs *column-metric preserving* (fokus korelasi antar peubah); aturan proyeksi tegak lurus titik ke arah panah peubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi matriks terpusat X̃ ≈ (U_2 Σ_2^α)(Σ_2^{1−α} V_2^T) dengan α = 1 untuk *distance biplot* dan α = 0 untuk *correlation biplot*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa terlebih dahulu jenis skala biplot dan total PVE bidang (PC_1 + PC_2); proyeksikan titik pengamatan tegak lurus ke garis panah peubah untuk mengurutkan perkiraan nilainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi kasus Bab 20, PVE (PC_1+PC_2) = 99,54% sehingga biplot sangat setia mewakili data asli 4D. Pengamatan dengan nilai skor PC_1 tinggi dan PC_2 positif memiliki mutu menyeluruh tinggi sekaligus unggul di keramahan. Latihan: bedakan apa yang boleh dibaca dari α=0 vs α=1.</p>
  <h4>Batas Cakupan</h4><p>Pembuatan grafik biplot dengan kode program diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menyatukan skor (Bab 7C) dan lingkaran korelasi (Bab 9B); merujuk Jolliffe (2002, Bab 5.3).</p>
  <h4>Kesalahan umum</h4><p>Membaca jarak antara sebuah titik pengamatan dan ujung panah peubah secara harfiah sebagai jarak Euclidean.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakstabilan PCA terhadap pencilan (leverage)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu titik ekstrem mampu memutar arah sumbu PC_1 sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis pengaruh pencilan terhadap orientasi vektor eigen dan membandingkan hasil sebelum-sesudah pengecualian.</p>
  <h4>Poin bahasan</h4><p>Karena PCA memaksimalkan ragam kuadratik, satu pengamatan jauh menciptakan kontribusi kuadratik sangat besar (*high leverage*); pemeriksaan silang terhadap D_M^2 dan plot skor PC.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi pengamatan i pada variansi PC_k adalah z_{ik}^2 / (n − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit pengaruh: (1) identifikasi titik dengan |z_{ik}| ekstrem; (2) hitung ulang PCA tanpa titik tersebut; (3) bandingkan sudut rotasi vektor eigen dan perubahan PVE.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan 1 mahasiswa anomali (2, 95) ke data X 5×2 mengubah korelasi dari +0,9944 turun tajam, sehingga memutar sumbu utama dan menghancurkan makna PC_1 semula. Latihan: hitung rasio kontribusi pengamatan ke-5 (z_51 = 20,3940) terhadap total ∑ z_{i1}^2 = 4×223,8928.</p>
  <h4>Batas Cakupan</h4><p>Metode *Robust PCA* (decomposition low-rank + sparse) berada di luar ruang pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menautkan kembali deteksi pencilan Bab 4F ke kualitas hasil PCA; merujuk Jolliffe (2002, Bab 10.2).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu komponen bermakna tinggi padahal sebenarnya komponen itu hanya melayani satu titik pencilan.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan asumsi dan jebakan interpretasi umum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas penerapan PCA sebelum beralih ke model laten Analisis Faktor (Bab 10).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi di mana PCA tidak tepat digunakan serta menuliskan peringatan keterbatasannya dalam laporan.</p>
  <h4>Poin bahasan</h4><p>PCA bersifat deskriptif tanpa model kesalahan acak; ketidaksesuaian untuk data biner/nominal mentah, hubungan nonlinier, dan tujuan pemisahan kelas optimal (PCA tidak melihat label kelas).</p>
  <h4>Definisi &amp; notasi</h4><p>Variansi maksimum belum tentu sama dengan pemisahan kelas maksimum (kontras terhadap LDA pada Bab 17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa sebelum melapor: (1) tipe skala sudah tepat? (2) R vs S telah dijustifikasi? (3) pencilan diperiksa? (4) PVE memadai? (5) apakah sebenarnya tujuan lebih cocok ke EFA atau LDA?</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kelompok terpisah sejajar di sumbu pendek elips memiliki variansi terbesar tegak lurus terhadap garis pemisah, sehingga PC_1 justru mencampur kedua kelas. Latihan: jelaskan mengapa EFA dibutuhkan bila peneliti mengasumsikan konstruk laten.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alternatif nonlinier seperti kernel PCA atau autoencoder.</p>
  <h4>Keterkaitan</h4><p>Menutup blok PCA (Bab 6–9) dan membuka transisi konseptual ke EFA (Bab 10); merujuk Jolliffe (2002, Bab 7 &amp; 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap PC_1 pasti menjadi prediktor terbaik untuk klasifikasi atau mereifikasi kombinasi statistik murni sebagai entitas psikologis nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Gagasan dan Model Analisis Faktor Eksploratori (EFA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih dari kompresi variansi PCA menuju pemodelan kovarians bersama oleh sejumlah kecil faktor laten yang tak teramati.</p>
  <details>
  <summary><h3>A. Perbedaan filosofis: variansi total versus variansi bersama</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan PCA (kombinasi linier dari X) dan EFA (model generatif X dari faktor laten F).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arah panah kausal konseptual dan isi diagonal matriks yang diuraikan antara PCA dan EFA.</p>
  <h4>Poin bahasan</h4><p>Pada PCA, X → PC (komponen adalah fungsi dari data) dan diagonal S/R = 1 utuh. Pada EFA, F → X (data dijelaskan oleh faktor bersama + galat spesifik) dan yang dimodelkan adalah korelasi/kovarians bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>PCA: z = P^T x̃ (menangkap 100% variansi). EFA: x − μ = L f + ε (memecah variansi menjadi bersama + unik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah sasaran utama adalah merangkum data secara deskriptif (PCA) atau memodelkan korelasi antarindikator oleh konstruk laten tak teramati (EFA)?</p>
  <h4>Contoh &amp; latihan</h4><p>Empat soal kuesioner kecemasan matematika diasumsikan didorong oleh satu konstruk laten 'kecemasan' ditambah keunikan tiap soal (EFA), bukan sekadar rata-rata tertimbang (PCA). Latihan: tuliskan 2 perbedaan utama pada matriks target kedua metode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Analisis Faktor Konfirmatori (CFA) dan SEM yang membutuhkan hipotesis struktur tetap sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Berpijak pada evaluasi keterbatasan PCA (Bab 9E) dan diperbandingkan kembali secara teknis di Bab 12E; merujuk Johnson &amp; Wichern (2007, Bab 9.1–9.2) serta Rencher &amp; Christensen (2012, Bab 13.1).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perangkat lunak berlabel 'Factor Analysis' yang default-nya PCA lalu melaporkannya seolah model faktor laten penuh.</p>
  </details>
  <details>
  <summary><h3>B. Model faktor ortogonal m-faktor</h3></summary>
  <p><strong>Catatan:</strong> Menulis persamaan linier model faktor umum beserta seluruh asumsi standarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan persamaan x − μ = L f + ε, dimensi setiap matriks, dan keempat asumsi ortogonalitas standar.</p>
  <h4>Poin bahasan</h4><p>Faktor bersama f (m × 1), faktor spesifik/galat ε (p × 1), matriks muatan faktor L (p × m); asumsi E(f)=0, Cov(f)=I_m, E(ε)=0, Cov(ε)=Ψ diagonal, dan Cov(f, ε)=0.</p>
  <h4>Definisi &amp; notasi</h4><p>x_{p×1} − μ_{p×1} = L_{p×m} f_{m×1} + ε_{p×1}, dengan m &lt; p dan Ψ = diag(ψ_1, ..., ψ_p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dimensi setiap suku dan pastikan asumsi ketakberkorelasian antara f dan ε serta antar galat ε_j dan ε_k (j ≠ k) disebutkan eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 3 indikator dan m = 1 faktor, model berbunyi x_j − μ_j = l_j1 f_1 + ε_j (j = 1, 2, 3), dengan 3 muatan faktor dan 3 variansi spesifik. Latihan: hitung banyak parameter yang harus diduga untuk p = 6, m = 2.</p>
  <h4>Batas Cakupan</h4><p>Model faktor oblik yang mengizinkan Cov(f) = Φ ≠ I dibahas pada tahap rotasi Bab 11E.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan struktur kovarians Σ pada Bab 10D; merujuk Johnson &amp; Wichern (2007, Bab 9.2).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku galat spesifik ε_j sehingga salah mengasumsikan indikator teramati bebas dari galat pengukuran.</p>
  </details>
  <details>
  <summary><h3>C. Komunalitas h² dan variansi spesifik ψ</h3></summary>
  <p><strong>Catatan:</strong> Memecah variansi masing-masing indikator menjadi bagian yang dijelaskan faktor bersama dan bagian unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komunalitas h_j^2 dan variansi spesifik ψ_j dari baris matriks muatan L.</p>
  <h4>Poin bahasan</h4><p>Definisi komunalitas h_j^2 = ∑_{k=1}^m l_jk^2 sebagai proporsi variansi indikator j yang dibagi bersama indikator lain (pada matriks R); hubungan h_j^2 + ψ_j = 1 pada skala baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Var(X_j) = σ_jj = h_j^2 + ψ_j, dengan h_j^2 = ∑_{k=1}^m l_jk^2; pada R berlaku 1 = h_j^2 + ψ_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris j matriks L: kuadratkan semua m muatan, jumlahkan untuk h_j^2, lalu kurangkan dari σ_jj (atau 1 pada R) untuk memperoleh ψ_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model 1-faktor untuk R_3×3 dengan L = (0,8970; 0,9356; 0,8503)^T: komunalitas h^2 = (0,8047; 0,8754; 0,7231) dan variansi spesifik ψ = (0,1953; 0,1246; 0,2769). Latihan: verifikasi setiap baris memenuhi h_j^2 + ψ_j = 1.</p>
  <h4>Batas Cakupan</h4><p>Komunalitas lebih dari 1 (kasus Heywood) dibahas sebagai anomali estimasi pada Bab 11C.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menilai kelayakan indikator dan mengecek kualitas dugaan awal PAF pada Bab 11B; merujuk Rencher &amp; Christensen (2012, Bab 13.2).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan ψ_j kecil sebagai indikator yang 'buruk', padahal justru menunjukkan variansi indikator tersebut hampir seluruhnya dijelaskan faktor bersama.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi matriks kovarians Σ = LLᵀ + Ψ</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh korelasi luar diagonal dihasilkan hanya oleh faktor bersama L L^T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan memverifikasi struktur Σ = L L^T + Ψ serta memeriksa derajat bebas identifikasi model.</p>
  <h4>Poin bahasan</h4><p>Variansi diagonal = komunalitas + spesifik; kovarians luar diagonal σ_jk = ∑ l_jr l_kr; non-keunikan L akibat rotasi ortogonal (L* = L T dengan T T^T = I); syarat batas banyak parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Σ = L L^T + Ψ; selisih derajat bebas d = (1/2)[(p − m)^2 − (p + m)] wajib ≥ 0 agar model dapat diidentifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah elemen unik Σ yaitu p(p+1)/2 dan bandingkan terhadap banyak parameter bebas pm + p − m(m−1)/2; pastikan d ≥ 0 sebelum menduga m faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 3, m = 1: elemen unik = 6, parameter model = 3 + 3 = 6 → d = 0 (just-identified). Untuk p = 3, m = 2: d = −1 (tidak teridentifikasi). Latihan: cari m maksimum yang masih teridentifikasi untuk p = 6.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kondisi perlu dan cukup identifikasi penuh (Anderson-Rubin) berada di literatur psikometri lanjut.</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan matriks residu pada Bab 12A dan kebebasan rotasi Bab 11D; merujuk Johnson &amp; Wichern (2007, Bab 9.2–9.3).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menduga m = 3 faktor hanya dari 4 indikator sehingga model overparameterized dan tidak teridentifikasi.</p>
  </details>
  <details>
  <summary><h3>E. Uji kelayakan faktor: KMO dan Bartlett secara konseptual</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah matriks korelasi R memiliki cukup keterkaitan bersama sebelum diekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan indeks kecukupan sampling Kaiser-Meyer-Olkin (KMO) dan uji sferisitas Bartlett.</p>
  <h4>Poin bahasan</h4><p>Uji Bartlett menguji H_0: R = I (tidak ada korelasi sama sekali); KMO membandingkan besar korelasi biasa vs korelasi parsial pada [0, 1]; ambang praktis KMO ≥ 0,60 (sangat baik ≥ 0,80).</p>
  <h4>Definisi &amp; notasi</h4><p>KMO = [∑_{j≠k} r_jk^2] / [∑_{j≠k} r_jk^2 + ∑_{j≠k} u_jk^2], dengan u_jk korelasi parsial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa matriks korelasi awal (ada cukup |r| ≥ 0,30?); jalankan uji Bartlett (harus menolak H_0 pada α = 0,05); pastikan KMO ≥ 0,60 sebelum ekstraksi faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika semua pasangan korelasi mendekati 0 (misal |r| &lt; 0,08), uji Bartlett gagal menolak H_0 dan KMO rendah — menandakan indikator tidak berbagi faktor laten. Latihan: jelaskan mengapa menolak Bartlett belum otomatis menjamin KMO tinggi pada n sangat besar.</p>
  <h4>Batas Cakupan</h4><p>Rumus koreksi chi-kuadrat penuh uji Bartlett hanya dirujuk ke Hair dkk. (2019, Bab 3) dan Johnson &amp; Wichern (2007, Bab 9.4).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang pra-analisis sebelum ekstraksi faktor Bab 11; merujuk Hair dkk. (2019, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ekstraksi faktor saat matriks korelasi hampir diagonal (R ≈ I) hanya karena menggunakan perangkat lunak otomatis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Estimasi Muatan Faktor dan Rotasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan tiga metode ekstraksi faktor utama (Principal Component Factor, Principal Axis Factoring, dan Maximum Likelihood) serta alasan dan mekanisme rotasi ortogonal Varimax dan rotasi oblik Promax.</p>
  <details>
  <summary><h3>A. Metode faktor komponen utama (PC factor)</h3></summary>
  <p><strong>Catatan:</strong> Menduga matriks muatan L dengan memotong dekomposisi spektral R pada m pasangan eigen terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dugaan muatan faktor L̂ = [√λ̂_1 ê_1 ... √λ̂_m ê_m], komunalitas ĥ_j^2, dan variansi spesifik ψ̂_j.</p>
  <h4>Poin bahasan</h4><p>Pemotongan spektral R ≈ ∑_{k=1}^m λ̂_k ê_k ê_k^T; sifat tidak perlunya iterasi dan bebas kasus Heywood; bias sedikit menaikkan muatan karena diagonal awal bernilai 1.</p>
  <h4>Definisi &amp; notasi</h4><p>L̂ = [√λ̂_1 ê_1 ... √λ̂_m ê_m]; ĥ_j^2 = ∑_{k=1}^m l̂_jk^2; ψ̂_j = r_jj − ĥ_j^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung pasangan eigen dari R; (2) ambil m terbesar; (3) skalakan vektor eigen dengan √λ̂_k; (4) hitung ĥ_j^2 dan ψ̂_j.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_3×3 (λ_1 = 2,4032, ê_1 = (0,5787; 0,6036; 0,5485)^T), dengan m = 1 diperoleh L̂ = (0,8970; 0,9356; 0,8503)^T, ĥ^2 = (0,8047; 0,8754; 0,7231), dan ψ̂ = (0,1953; 0,1246; 0,2769). Latihan: verifikasi ∑ l̂_j1^2 = 2,4032.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan matriks R baku; variasi skala kovarians S tidak diperinci.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil PCA Bab 7F dan diperbandingkan dengan PAF (Bab 11B); merujuk Johnson &amp; Wichern (2007, Bab 9.3).</p>
  <h4>Kesalahan umum</h4><p>Mengira metode PC factor sama persis secara konseptual dengan EFA sejati yang memodelkan variansi bersama murni.</p>
  </details>
  <details>
  <summary><h3>B. Metode faktor utama (PAF) dan dugaan awal komunalitas</h3></summary>
  <p><strong>Catatan:</strong> Mengganti angka 1 di diagonal R dengan dugaan awal komunalitas agar hanya variansi bersama yang diekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep *reduced correlation matrix* R* = R − Ψ̂ dan iterasi pembaruan komunalitas.</p>
  <h4>Poin bahasan</h4><p>Mengapa diagonal R diganti ĥ_0j^2 (biasanya R_j^2 kuadrat korelasi berganda atau max |r_jk|); pembaruan iteratif hingga konvergen; risiko nilai eigen negatif kecil pada R*.</p>
  <h4>Definisi &amp; notasi</h4><p>R* = R − Ψ̂_0 = [[ĥ_01^2, r_12, ...], [r_21, ĥ_02^2, ...], ...].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) isi diagonal R* dengan dugaan awal komunalitas; (2) ekstrak m pasangan eigen terbesar untuk menduga L̂; (3) perbarui ĥ_j^2 = baris kuadrat L̂; (4) ulangi hingga perubahan kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk R_3×3 dengan dugaan awal sederhana max |r_jk|: diagonal menjadi (0,80; 0,80; 0,70), bukan (1; 1; 1). Latihan: bandingkan mengapa muatan PAF umumnya sedikit lebih kecil daripada metode PC factor.</p>
  <h4>Batas Cakupan</h4><p>Konvergensi numerik algoritma iteratif dikerjakan oleh perangkat lunak (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pendekatan PC factor (Bab 11A) dan menjadi dasar perbandingan ML (Bab 11C); merujuk Rencher &amp; Christensen (2012, Bab 13.3).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan diagonal bernilai 1 lalu menamakannya analisis faktor utama (*principal axis*).</p>
  </details>
  <details>
  <summary><h3>C. Metode maximum likelihood (ML) dan kasus Heywood</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan estimasi ML di bawah asumsi normalitas multivariat beserta uji kecocokan jumlah faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kelebihan ML (invariansi skala dan uji rasio likelihood) serta mengenali anomali kasus Heywood.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan asumsi normalitas multivariat; invariansi terhadap perubahan satuan; munculnya kasus Heywood ketika dugaan ψ̂_j → 0 atau komunalitas ĥ_j^2 ≥ 1 akibat m terlalu besar atau n kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria ML meminimalkan fungsi ketidaksesuaian F_ML = ln|Σ̂| + tr(S Σ̂^{−1}) − ln|S| − p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa hasil keluaran ML: (1) apakah seluruh ψ̂_j &gt; 0? (2) adakah ĥ_j^2 ≈ 1,0 (Heywood)? (3) baca nilai p uji goodness-of-fit untuk kecukupan m faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah model 2-faktor pada p = 4 indikator menghasilkan ψ̂_3 = 0,000 (atau negatif), itu tanda *Heywood case* yang menuntut penyederhanaan m = 1 atau pemeriksaan pencilan. Latihan: sebutkan 2 penyebab utama kasus Heywood.</p>
  <h4>Batas Cakupan</h4><p>Optimasi kuasi-Newton untuk fungsi F_ML tidak diturunkan secara manual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan metode ekstraksi Bab 11A–B; merujuk Johnson &amp; Wichern (2007, Bab 9.3) dan Rencher &amp; Christensen (2012, Bab 13.3).</p>
  <h4>Kesalahan umum</h4><p>Tetap melaporkan model ML yang memiliki komunalitas &gt; 1 atau variansi spesifik negatif tanpa perbaikan.</p>
  </details>
  <details>
  <summary><h3>D. Rotasi ortogonal Varimax dan struktur sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memutar sumbu faktor secara tegak lurus agar setiap indikator bermuatan tinggi pada satu faktor saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip struktur sederhana Thurstone dan fungsi objektif Varimax (Kaiser) tanpa mengubah komunalitas.</p>
  <h4>Poin bahasan</h4><p>Ambiguitas rotasi L* = L T (T^T T = I); tujuan membuat kuadrat muatan mendekati 0 atau 1; kekekalan h_j^2 dan Σ̂ = L* L*^T + Ψ̂ di bawah rotasi ortogonal.</p>
  <h4>Definisi &amp; notasi</h4><p>Varimax memaksimalkan V = ∑_{k=1}^m [ (1/p)∑_{j=1}^p l̃_jk^4 − ((1/p)∑_{j=1}^p l̃_jk^2)^2 ] dengan l̃_jk = l*_jk / h_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ekstrak m ≥ 2 faktor; (2) lakukan rotasi Varimax; (3) periksa bahwa h_j^2 setiap baris tetap identik; (4) baca muatan besar (misal |l*_jk| ≥ 0,40 atau 0,50) dan periksa *cross-loading*.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kuesioner 4 butir memiliki muatan pra-rotasi (0,70; 0,50) dan (0,70; −0,50) sehingga h^2 = 0,74; setelah rotasi 45° menjadi (0,85; 0,14) dan (0,14; 0,85) dengan h^2 tetap ~0,74. Latihan: buktikan jumlah kuadrat tiap baris tidak berubah.</p>
  <h4>Batas Cakupan</h4><p>Rotasi hanya bermakna untuk m ≥ 2 faktor; algoritma sudut rotasi pasangan tidak dihitung manual.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan non-keunikan L dari Bab 10D; dibandingkan dengan rotasi oblik di Bab 11E; merujuk Johnson &amp; Wichern (2007, Bab 9.4) dan Hair dkk. (2019, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira rotasi Varimax mengubah nilai total variansi yang dijelaskan model atau mengubah komunalitas indikator.</p>
  </details>
  <details>
  <summary><h3>E. Rotasi oblik Promax: matriks pola dan struktur</h3></summary>
  <p><strong>Catatan:</strong> Mengizinkan antar-faktor saling berkorelasi saat konstruk laten secara teoretis memang berelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan *pattern matrix* dan *structure matrix* pada rotasi oblik serta menafsirkan matriks korelasi antar-faktor Φ.</p>
  <h4>Poin bahasan</h4><p>Alasan rotasi ortogonal sering terlalu memaksa pada ilmu sosial/pendidikan; definisi Φ = Cov(f); beda koefisien regresi unik (*pattern*) vs korelasi langsung (*structure* = P Φ).</p>
  <h4>Definisi &amp; notasi</h4><p>R ≈ P Φ P^T + Ψ; matriks struktur S_str = P Φ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rotasi oblik bila teori menduga faktor berkorelasi; periksa matriks Φ — jika semua |φ_ab| &lt; 0,20, rotasi ortogonal biasanya cukup; bila besar, laporkan baik P maupun S_str.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua faktor 'kecepatan' dan 'ketepatan' berkorelasi φ_12 = 0,65, memaksakan Varimax akan menimbulkan *cross-loading* buatan. Latihan: jelaskan perbedaan membaca entri 0,72 di matriks pola vs di matriks struktur.</p>
  <h4>Batas Cakupan</h4><p>Detail parameter pangkat κ algoritma Promax dan Direct Oblimin berada di dokumentasi perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan rotasi Varimax Bab 11D; merujuk Hair dkk. (2019, Bab 3) dan Rencher &amp; Christensen (2012, Bab 13.5).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan matriks pola oblik sebagai korelasi sederhana antara indikator dan faktor tanpa menyertakan matriks korelasi faktor Φ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Validasi, Skor Faktor, dan Perbandingan PCA vs EFA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup blok Analisis Faktor dengan evaluasi residu matriks korelasi, penentuan banyak faktor, penghitungan skor faktor, perbandingan tajam PCA vs EFA, serta batas cakupan menuju CFA.</p>
  <details>
  <summary><h3>A. Matriks residu korelasi S − (L̂ L̂ᵀ + Ψ̂)</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa akurat m faktor mereproduksi korelasi luar diagonal yang teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan mengevaluasi matriks residu R − (L̂ L̂^T + Ψ̂) untuk menilai kecukupan model faktor.</p>
  <h4>Poin bahasan</h4><p>Diagonal residu selalu nol pada estimasi PC factor/PAF; fokus pemeriksaan pada elemen luar diagonal r_jk − ∑ l̂_jr l̂_kr; batas praktis |residu| &lt; 0,05 atau 0,10.</p>
  <h4>Definisi &amp; notasi</h4><p>E = R − (L̂ L̂^T + Ψ̂); akar rata-rata kuadrat residu luar diagonal sebagai ukuran ringkas kecocokan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung L̂ L̂^T; kurangkan dari R; periksa apakah banyak pasangan luar diagonal menyisakan |e_jk| besar yang menandakan kurangnya faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_3×3 dengan 1 faktor PC (L̂ = (0,8970; 0,9356; 0,8503)^T), entri luar diagonal residu adalah e_12 = −0,0393, e_13 = −0,1628, e_23 = −0,0956. Residu e_13 = −0,1628 memberi sinyal bahwa satu faktor masih menyisakan perbedaan antara X1 dan X3. Latihan: hitung L̂ L̂^T entri (1, 3).</p>
  <h4>Batas Cakupan</h4><p>Uji chi-kuadrat residu penuh ML tidak diturunkan manual.</p>
  <h4>Keterkaitan</h4><p>Menguji asumsi dekomposisi Σ = LL^T + Ψ dari Bab 10D; merujuk Johnson &amp; Wichern (2007, Bab 9.3).</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat besar total variansi tanpa memeriksa residu korelasi antar pasangan indikator.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan jumlah faktor m</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kriteria nilai eigen awal, *scree plot*, residu, dan keterbacaan substantif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih m yang seimbang antara kecocokan matriks korelasi dan kejelasan makna tiap faktor laten.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kriteria Kaiser/scree/paralel pada EFA vs PCA; syarat minimal 3 indikator per faktor untuk kestabilan identifikasi; pemeriksaan *over-factoring* (faktor tunggal hanya berisi 1 item).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kesepakatan antara: analisis paralel, penurunan residu luar diagonal, dan bebas kasus Heywood.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji beberapa kandidat (m−1, m, m+1); periksa residu, *cross-loading*, dan jumlah indikator kuat tiap faktor; pilih solusi paling sederhana yang bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada R_3×3 (Bab 12A), meski Kaiser memilih m = 1, muncul residu e_13 = −0,1628; namun menambah m = 2 pada p = 3 tidak teridentifikasi (d = −1 pada Bab 10D). Latihan: simpulkan keterbatasan p = 3 untuk EFA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indeks kecocokan CFI/RMSEA/TLI yang khusus milik CFA.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep derajat bebas Bab 10D dan residu Bab 12A; merujuk Hair dkk. (2019, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan faktor kedua yang hanya memiliki 1 indikator bermuatan tinggi akibat *over-factoring*.</p>
  </details>
  <details>
  <summary><h3>C. Skor faktor: metode regresi Thomson dan Bartlett</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai faktor laten tiap pengamatan ketika skor hendak dipakai pada analisis berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan estimasi skor faktor regresi (Thomson) dan *weighted least squares* (Bartlett) secara operasional.</p>
  <h4>Poin bahasan</h4><p>Alasan skor faktor bersifat estimasi (ketidakpastian faktor / *factor indeterminacy*), berbeda dari skor PCA yang deterministik; rumus matriks regresi f̂ = L̂^T R^{−1} z.</p>
  <h4>Definisi &amp; notasi</h4><p>Thomson (regresi): f̂_i = L̂^T R^{−1} z_i; Bartlett: f̂_i = (L̂^T Ψ̂^{−1} L̂)^{−1} L̂^T Ψ̂^{−1} z_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Thomson untuk meminimalkan MSE prediksi skor; pilih Bartlett bila menginginkan penduga tak bias bersyarat terhadap nilai faktor sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk indikator dengan komunalitas sangat rendah (ψ_j tinggi), metode Bartlett memberi bobot 1/ψ_j lebih kecil dibandingkan indikator bermutu tinggi. Latihan: jelaskan mengapa skor faktor tidak pernah sama persis dengan skor PCA meskipun data sama.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian sifat minimum-variance-unbiased Bartlett dirujuk ke Johnson &amp; Wichern (2007, Bab 9.5).</p>
  <h4>Keterkaitan</h4><p>Berbeda dari skor PCA deterministik Bab 7C; merujuk Johnson &amp; Wichern (2007, Bab 9.5) dan Rencher &amp; Christensen (2012, Bab 13.6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap skor faktor terhitung sebagai pengukuran bebas galat dari konstruk laten.</p>
  </details>
  <details>
  <summary><h3>D. Pelabelan konstruk laten dan bahaya reifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menuntun penamaan faktor yang jujur secara ilmiah berdasarkan indikator bermuatan tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan label faktor yang proporsional serta menghindari kesalahan logika *reification*.</p>
  <h4>Poin bahasan</h4><p>Aturan memberi nama hanya setelah rotasi selesai; menimbang indikator bermuatan tertinggi dan tanda negatif; peringatan bahwa korelasi statistik tidak membuktikan keberadaan fisik konstruk laten.</p>
  <h4>Definisi &amp; notasi</h4><p>Label faktor = rangkuman deskriptif tema indikator dengan |l*_jk| terbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan indikator bermuatan kuat tiap faktor; cari benang merah konten; uji kembali apakah nama tersebut tetap jujur bila indikator bermuatan negatif dibalik skalanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 'kecepatan antre', 'ketepatan berkas', dan 'kesiapan ruang' sama-sama bermuatan &gt;0,8, label 'efisiensi operasional' lebih jujur daripada mengklaim 'kepuasan hidup'. Latihan: kritik label terlalu luas pada satu daftar indikator contoh.</p>
  <h4>Batas Cakupan</h4><p>Prosedur validasi konstruk psikometri penuh (konvergen/diskriminan) dibahas di Bidang 12 (Psikologi).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan rotasi Bab 11D–E; merujuk Hair dkk. (2019, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim faktor hasil EFA otomatis merupakan entitas kausal nyata tanpa validasi teori dan instrumen independen.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan teknis menyeluruh: PCA versus EFA</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh perbedaan operasional PCA dan EFA dalam satu kerangka keputusan tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan PCA dan EFA berdasarkan tujuan, model galat, diagonal matriks, keunikan solusi, dan rotasi.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan 7 dimensi: tujuan, arah relasi, isi diagonal, asumsi galat, skor (pasti vs tak pasti), efek perubahan m terhadap muatan, dan kegunaan rotasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PCA, menambah m tidak mengubah bobot komponen 1..m−1; pada EFA (PAF/ML), mengubah m dapat mengubah seluruh matriks muatan L̂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sebelum memilih: jika tujuan adalah kompresi data tanpa model laten → PCA; jika tujuan adalah menelusuri konstruk laten di balik korelasi → EFA.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi kasus Bab 20 (n = 12 unit layanan), karena n sangat kecil dan tujuannya merangkum kinerja, PCA jauh lebih tepat daripada EFA. Latihan: bandingkan hasil yang berubah jika m dinaikkan dari 1 ke 2 pada PCA vs ML-EFA.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan terhadap ICA (Independent Component Analysis) atau autoencoder.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6–9 dan Bab 10–12; merujuk Rencher &amp; Christensen (2012, Bab 13.7) serta Hair dkk. (2019, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengutip PCA dan EFA seolah nama alternatif untuk prosedur yang identik.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan menuju Analisis Faktor Konfirmatori (CFA)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan peneliti harus berpindah dari eksplorasi (EFA) ke pengujian hipotesis (CFA).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali batasan EFA dan mengidentifikasi informasi yang diperlukan untuk melangkah ke CFA.</p>
  <h4>Poin bahasan</h4><p>EFA bersifat induktif/eksploratori tanpa mengunci muatan nol; CFA menguji model tertentu dengan kendala muatan nol terencana dan indeks kecocokan global; kewajiban sampel independen untuk CFA.</p>
  <h4>Definisi &amp; notasi</h4><p>EFA: semua l_jk bebas diduga. CFA: sebagian l_jk dikunci = 0 menurut teori.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan EFA pada tahap pengembangan awal instrumen; setelah struktur terhipotesis jelas, uji pada sampel baru dengan CFA di literatur lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan data yang sama persis untuk menemukan struktur dengan EFA lalu langsung mengujinya dengan CFA menimbulkan *overfitting*. Latihan: susun urutan tahapan penelitian dari EFA ke CFA.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan CFA dan persamaan struktural (SEM) sepenuhnya di luar cakupan buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Analisis Faktor dan mengantarkan blok Pengelompokan (Klaster, Bab 13); merujuk Hair dkk. (2019, Bab 9) dan Rencher &amp; Christensen (2012, Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan EFA sebagai bukti konfirmasi teori hanya karena pola muatan tampak rapi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengantar Analisis Klaster dan Ukuran Ketidaksamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka blok pengelompokan tak terarah (unsupervised) dengan mendefinisikan struktur klaster, matriks ketidaksamaan, peran pembakuan, pilihan metrik, dan uji awal kecenderungan mengelompok.</p>
  <details>
  <summary><h3>A. Tujuan tak terarah dan definisi operasional klaster</h3></summary>
  <p><strong>Catatan:</strong> Membedakan klasterisasi (tanpa label) dari klasifikasi terawasi (berlabel) dan menjelaskan sifat homogenitas dalam klaster.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan tujuan pengelompokan tak terarah: meminimalkan keragaman dalam klaster dan memaksimalkan pemisahan antarklaster.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan peubah target Y atau label G; dua sifat ideal klaster (kohesi internal &amp; separasi eksternal); bahwa klaster bergantung pada pilihan peubah, skala, dan algoritma.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi C = {C_1, ..., C_K} yang saling lepas dan melingkupi seluruh n objek: ⋃ C_k = {1, ..., n}, C_j ∩ C_k = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan terlebih dahulu: (1) objek apa yang dikelompokkan; (2) peubah mana yang relevan secara substantif; (3) apakah hasil klaster harus dapat ditindaklanjuti.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengelompokkan 12 unit layanan kampus berdasarkan 4 indikator kinerja untuk menyusun program pembinaan berbeda adalah contoh klaster. Latihan: bedakan antara klaster dan pembagian kuartil sederhana pada 1 indikator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode berbasis kerapatan (DBSCAN) maupun model campuran Gaussian (GMM) penuh.</p>
  <h4>Keterkaitan</h4><p>Transisi dari blok reduksi dimensi (Bab 6–12) ke pengelompokan (Bab 13–16); merujuk Kaufman &amp; Rousseeuw (1990, Bab 1) dan Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan banyak peubah tak relevan (derau) ke dalam analisis klaster sehingga struktur kelompok sejati tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Matriks jarak dan ketidaksamaan simetris D</h3></summary>
  <p><strong>Catatan:</strong> Membangun matriks n × n sebagai masukan tunggal bagi algoritma hierarkis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks jarak simetris D berdiagonal nol dari data multivariat.</p>
  <h4>Poin bahasan</h4><p>Sifat matriks ketidaksamaan: d_ii = 0, d_ij ≥ 0, dan d_ij = d_ji; ukuran jumlah pasangan unik n(n−1)/2; penyimpanan segitiga bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>D = (d_ij)_{n×n} dengan d_ij = d(x_i, x_j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh n(n−1)/2 jarak berpasangan; isi diagonal 0; periksa simetri d_ij = d_ji sebelum menjalankan penggabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 4 objek C1=(1,1), C2=(2,1), C3=(5,4), C4=(6,5), matriks Euclidean adalah d_12=1,0000; d_13=5,0000; d_14=6,4031; d_23=4,2426; d_24=5,6569; d_34=1,4142. Latihan: hitung total pasangan unik untuk n = 12.</p>
  <h4>Batas Cakupan</h4><p>Matriks ketidaksamaan asimetris berada di luar pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan metrik Bab 4A–B dan menjadi input langsung Bab 14; merujuk Kaufman &amp; Rousseeuw (1990, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Salah membedakan matriks kemiripan (nilai besar = dekat) dengan matriks jarak (nilai kecil = dekat).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh skala dan pembakuan terhadap bentuk klaster</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu peubah berskala besar dapat menentukan seluruh keanggotaan klaster.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan pembakuan skor-z wajib dilakukan sebelum membentuk matriks jarak klaster.</p>
  <h4>Poin bahasan</h4><p>Dampak pembakuan dalam meratakan kontribusi peubah; kasus langka ketika pembakuan justru meredam pemisahan bimodus alami; peran bobot substantif.</p>
  <h4>Definisi &amp; notasi</h4><p>d_E(z_i, z_j) = √[∑_{k=1}^p ((x_ik − x_jk)/s_k)^2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sebaran/satuan semua peubah; lakukan skor-z bila satuan berbeda atau simpangan baku timpang; evaluasi perubahan hasil klaster sebelum-sesudah pembakuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika biaya kuliah (jutaan rupiah) digabung jarak rumah (km) tanpa pembakuan, pengelompokan mahasiswa semata-mata mengikuti biaya kuliah. Latihan: tunjukkan perubahan jarak relatif dua titik saat satu sumbu dikalikan 10.</p>
  <h4>Batas Cakupan</h4><p>Pembakuan dengan rentang (range) Milligan-Cooper hanya disinggung sebagai catatan perbandingan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3B–C ke konteks klaster; merujuk Hair dkk. (2019, Bab 4) dan Kaufman &amp; Rousseeuw (1990, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembakuan saat menggunakan K-means sehingga sentroid hanya meminimalkan selisih pada peubah berangka terbesar.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan metrik jarak untuk data kontinu dan campuran</h3></summary>
  <p><strong>Catatan:</strong> Memilih ukuran ketidaksamaan sesuai bentuk data: Euclidean, Manhattan, korelasi, atau Gower.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan metrik jarak yang paling selaras dengan tipe data dan definisi 'mirip' dalam masalah penelitian.</p>
  <h4>Poin bahasan</h4><p>Euclidean (peka nilai ekstrem), Manhattan (lebih tahan), jarak korelasi 1 − r (fokus pola profil bukan level), dan jarak Gower (campuran kontinu-nominal-biner).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak berbasis korelasi: d_corr(x_i, x_j) = 1 − r(x_i, x_j) ∈ [0, 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Euclidean/Manhattan untuk kesamaan level+bentuk; pilih 1 − r bila kesamaan pola naik-turun lebih penting dari besar mutlak; pilih Gower untuk data campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua profil skor (20, 40, 60) dan (40, 60, 80) memiliki d_E &gt; 0 cukup besar namun d_corr = 0 (bentuk identik). Latihan: tentukan metrik untuk data pelanggan berisi usia, pengeluaran, jenis kelamin, dan status keanggotaan.</p>
  <h4>Batas Cakupan</h4><p>Jarak untuk data urutan/teks (Levenshtein, cosine TF-IDF) berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4A, 4B, dan 4E; merujuk Kaufman &amp; Rousseeuw (1990, Bab 1.2) dan Johnson &amp; Wichern (2007, Bab 12.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak korelasi saat perbedaan level mutlak (misal tinggi vs rendah) sebenarnya sangat penting.</p>
  </details>
  <details>
  <summary><h3>E. Kecenderungan mengelompok dan statistik Hopkins konseptual</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah data memang memiliki struktur klaster alami atau justru seragam acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tujuan uji kecenderungan mengelompok dan tafsir nilai statistik Hopkins H.</p>
  <h4>Poin bahasan</h4><p>Peringatan bahwa setiap algoritma klaster akan selalu memaksa membentuk klaster meski data seragam acak; gagasan membandingkan jarak tetangga terdekat titik data asli vs titik acak seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>H = ∑ y_i / (∑ x_i + ∑ y_i) ∈ [0, 1]; H ≈ 0,5 menunjukkan acak seragam, H mendekati 0 atau 1 (bergantung konvensi jarak acak di pembilang) menunjukkan kecenderungan klaster kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan konvensi definisi H perangkat lunak yang dipakai; inspeksi juga sebar PC_1–PC_2 atau matriks jarak terurut sebelum percaya penuh pada solusi klaster.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dataset Bab 20 (3 grup jelas: kuat, lemah, ramah), plot PC_1–PC_2 langsung memperlihatkan pemisahan alami. Latihan: jelaskan risiko menjalankan K-means pada titik tersebar seragam di bujur sangkar [0,1]^2.</p>
  <h4>Batas Cakupan</h4><p>Rumus turunan distribusi Beta statistik Hopkins di luar pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Mendahului algoritma klaster Bab 14–15 dan terhubung ke peringatan Bab 16E; merujuk Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Langsung menafsirkan K klaster keluaran algoritma sebagai segmen nyata tanpa menguji apakah data memang memiliki kecenderungan mengelompok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Klaster Hierarkis Aglomeratif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi dendrogram dari bawah ke atas (aglomeratif) serta membandingkan empat kriteria tautan utama: single, complete, average (UPGMA), dan metode Ward.</p>
  <details>
  <summary><h3>A. Algoritma aglomeratif dasar dan dendrogram</h3></summary>
  <p><strong>Catatan:</strong> Memahami langkah penggabungan berturut-turut dari n klaster tunggal menjadi 1 klaster besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan alur aglomeratif pada n kecil dan membaca tinggi percabangan dendrogram untuk memilih jumlah klaster.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi n klaster berisi 1 objek; penggabungan pasangan terdekat pada tiap langkah (n − 1 iterasi); interpretasi sumbu vertikal tinggi penggabungan; pemotongan horizontal untuk memperoleh K klaster.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada langkah t, gabungkan pasangan (A, B) yang meminimalkan jarak tautan d(A, B); catat tinggi h_t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) buat matriks D; (2) gabungkan pasangan jarak terkecil; (3) perbarui jarak ke klaster baru sesuai metode tautan; (4) ulangi sampai semua objek menyatu; (5) gambar dendrogram.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek (C1=(1,1), C2=(2,1), C3=(5,4), C4=(6,5)): langkah 1 gabungkan {1,2} pada tinggi 1,0000; langkah 2 gabungkan {3,4} pada tinggi 1,4142; langkah 3 gabungkan keduanya. Latihan: potong dendrogram pada tinggi 2,5 untuk memperoleh K = 2.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan divisif (DIANA, atas-ke-bawah) tidak dibahas rinci pada pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Memakai matriks jarak Bab 13B dan menjadi dasar Bab 14B–E; merujuk Johnson &amp; Wichern (2007, Bab 12.3) dan Kaufman &amp; Rousseeuw (1990, Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Membaca urutan horizontal daun dendrogram sebagai urutan kedekatan mutlak antar objek yang bersebelahan.</p>
  </details>
  <details>
  <summary><h3>B. Single linkage dan efek rantai (chaining)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jarak terdekat antaranggota dua klaster beserta risiko terbentuknya klaster memanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak *single linkage* antar klaster dan mengenali gejala *chaining effect*.</p>
  <h4>Poin bahasan</h4><p>Definisi d_single(A, B) = min d(i, j); keunggulan mendeteksi bentuk memanjang/tak sferis; kelemahan rentan menggabungkan dua klaster terpisah melalui satu titik jembatan (*chaining*).</p>
  <h4>Definisi &amp; notasi</h4><p>d_single(A, B) = min_{i ∈ A, j ∈ B} d(i, j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai terkecil dari seluruh pasangan lintas klaster A dan B untuk memperbarui matriks D setelah penggabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek Bab 13B, jarak single antara {1, 2} dan {3, 4} adalah min(5,0000; 6,4031; 4,2426; 5,6569) = 4,2426 (pasangan 2–3). Latihan: tambahkan satu titik jembatan (3,5; 2,5) dan amati bagaimana kedua klaster menyatu dini.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas *minimum spanning tree* formal (lihat cabang Matematika Diskrit).</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan *complete linkage* (Bab 14C); merujuk Johnson &amp; Wichern (2007, Bab 12.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan *single linkage* saat menginginkan klaster kompak berbentuk bulat dan data mengandung banyak derau titik tengah.</p>
  </details>
  <details>
  <summary><h3>C. Complete linkage untuk klaster kompak</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jarak terjauh antaranggota dua klaster agar terbentuk kelompok padat berdiameter kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak *complete linkage* dan membandingkan tinggi penggabungannya dengan *single linkage*.</p>
  <h4>Poin bahasan</h4><p>Definisi d_complete(A, B) = max d(i, j); kecenderungan menghasilkan klaster sferis kompak berukuran seimbang; kepekaan terhadap pencilan di tepi klaster.</p>
  <h4>Definisi &amp; notasi</h4><p>d_complete(A, B) = max_{i ∈ A, j ∈ B} d(i, j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil nilai terbesar dari seluruh pasangan lintas klaster A dan B untuk memperbarui matriks D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek Bab 13B, jarak complete antara {1, 2} dan {3, 4} adalah max(5,0000; 6,4031; 4,2426; 5,6569) = 6,4031 (pasangan 1–4), jauh lebih tinggi dari *single* (4,2426). Latihan: jelaskan efek satu pencilan tepi pada diameter *complete*.</p>
  <h4>Batas Cakupan</h4><p>Variasi *radius* klaster non-Euclidean tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Berlawanan arah dengan *single linkage* Bab 14B; merujuk Johnson &amp; Wichern (2007, Bab 12.3) dan Kaufman &amp; Rousseeuw (1990, Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengira *complete linkage* bebas dari pengaruh pencilan, padahal pencilan memperbesar nilai maksimum.</p>
  </details>
  <details>
  <summary><h3>D. Average linkage (UPGMA)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan perilaku ekstrem *single* dan *complete* dengan rata-rata seluruh jarak pasangan lintas klaster.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak *average linkage* antar klaster dan memosisikannya di antara *single* dan *complete*.</p>
  <h4>Poin bahasan</h4><p>Definisi UPGMA (Unweighted Pair Group Method with Arithmetic Mean); stabilitas terhadap derau moderat; ketidakcocokan bila ukuran klaster sangat timpang dengan keragaman berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>d_avg(A, B) = [1 / (|A|·|B|)] ∑_{i ∈ A} ∑_{j ∈ B} d(i, j).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh |A|×|B| jarak pasangan lintas klaster lalu bagi dengan |A|·|B|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek Bab 13B, jarak average antara {1, 2} dan {3, 4} adalah (5,0000 + 6,4031 + 4,2426 + 5,6569) / 4 = 21,3026 / 4 ≈ 5,3257 — tepat di antara 4,2426 dan 6,4031. Latihan: cek rumus pembaruan Lance-Williams untuk average linkage.</p>
  <h4>Batas Cakupan</h4><p>Varian WPGMA (berbobot rata-rata sederhana) hanya disinggung sebagai catatan.</p>
  <h4>Keterkaitan</h4><p>Jembatan antara Bab 14B–C dan metode Ward Bab 14E; merujuk Johnson &amp; Wichern (2007, Bab 12.3).</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan jarak dari dua klaster besar-kecil tanpa memberi bobot ukuran |A| dan |B| saat menggabungkan iteratif.</p>
  </details>
  <details>
  <summary><h3>E. Metode Ward (minimisasi tambahan SSE)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pasangan klaster yang menghasilkan kenaikan terkecil jumlah kuadrat galat dalam klaster.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kriteria kenaikan SSE metode Ward dan sifatnya yang cenderung membentuk klaster kompak berukuran serupa.</p>
  <h4>Poin bahasan</h4><p>Fungsi objektif SSE total; rumus kenaikan ΔSSE(A, B) berbasis jarak antarsentroid; keunggulan pada data numerik sferis; kewajiban memakai jarak Euclidean kuadrat sebagai masukan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔSSE(A, B) = [|A|·|B| / (|A| + |B|)] ||x̄_A − x̄_B||^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sentroid tiap klaster; untuk setiap pasangan hitung ΔSSE; gabungkan pasangan dengan ΔSSE terkecil; plot tinggi penggabungan (atau √(2·ΔSSE)) pada dendrogram.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek Bab 13B: {1, 2} memiliki x̄_A = (1,5; 1,0) dan {3, 4} memiliki x̄_B = (5,5; 4,5). Kuadrat jarak antarsentroid = 4^2 + 3,5^2 = 28,25, sehingga ΔSSE = (2×2/4) × 28,25 = 28,25. Latihan: verifikasi SSE gabungan − (SSE_A + SSE_B) = 28,25.</p>
  <h4>Batas Cakupan</h4><p>Rumus umum rekursi Lance-Williams penuh dirujuk ke literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung menuju fungsi objektif WCSS K-means Bab 15A; merujuk Johnson &amp; Wichern (2007, Bab 12.3) dan Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan metode Ward langsung pada jarak Manhattan atau Gower sehingga interpretasi SSE tidak berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Klaster Non-Hierarkis: K-Means</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengelompokan partisi iteratif K-means melalui minimisasi WCSS, algoritma Lloyd, strategi inisialisasi, pemilihan jumlah klaster K, dan batas geometrisnya.</p>
  <details>
  <summary><h3>A. Fungsi objektif WCSS (SSE dalam klaster)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kualitas partisi K klaster sebagai total jumlah kuadrat jarak ke sentroid masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai WCSS sebuah partisi dan menjelaskan sifat turun monotonnya saat K bertambah.</p>
  <h4>Poin bahasan</h4><p>Definisi sentroid μ_k sebagai vektor rata-rata anggota klaster k; identitas TSS = WCSS + BCSS; mengapa WCSS selalu turun menuju 0 saat K → n.</p>
  <h4>Definisi &amp; notasi</h4><p>WCSS(C) = ∑_{k=1}^K ∑_{i ∈ C_k} ||x_i − μ_k||^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sentroid μ_k tiap klaster; hitung kuadrat jarak Euclidean tiap titik ke sentroidnya; jumlahkan ke seluruh K klaster.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek Bab 13B dengan partisi {1,2} dan {3,4}: μ_1=(1,5; 1,0), WCSS_1 = 0,25+0,25 = 0,5; μ_2=(5,5; 4,5), WCSS_2 = 0,5+0,5 = 1,0; sehingga WCSS total = 1,5. Latihan: hitung WCSS bila semua 4 titik disatukan (K = 1).</p>
  <h4>Batas Cakupan</h4><p>Bukti NP-hardness optimasi global K-means berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan kriteria SSE Ward Bab 14E; merujuk Johnson &amp; Wichern (2007, Bab 12.4) dan Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai K terbesar semata karena WCSS-nya paling kecil (padahal K = n selalu memberi WCSS = 0).</p>
  </details>
  <details>
  <summary><h3>B. Algoritma iteratif Lloyd (penugasan dan pembaruan)</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan langkah bolak-balik penugasan ke sentroid terdekat dan pembaruan posisi sentroid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan 2–3 iterasi manual K-means hingga penugasan klaster tidak lagi berubah (konvergen).</p>
  <h4>Poin bahasan</h4><p>Dua langkah alternatif: (E) tempatkan tiap titik ke sentroid terdekat; (M) hitung ulang rata-rata tiap klaster; jaminan WCSS tidak pernah naik tiap iterasi; konvergensi ke optimum lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>C_k^{(t)} = {i : ||x_i − μ_k^{(t)}||^2 ≤ ||x_i − μ_j^{(t)}||^2 ∀ j}; μ_k^{(t+1)} = (1/|C_k^{(t)}|) ∑_{i ∈ C_k^{(t)}} x_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih K titik awal; hitung jarak semua objek ke seluruh sentroid; tugaskan ke terdekat; perbarui sentroid; ulangi sampai keanggotaan stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek Bab 13B dengan titik awal salah (1,1) dan (2,1): objek 1 ke klaster 1, objek 2,3,4 ke klaster 2; sentroid baru (1,1) dan (4,33; 3,33); pada iterasi 2 objek 2 pindah ke klaster 1 dan solusi stabil pada {1,2} dan {3,4} dengan WCSS = 1,5. Latihan: ulangi dari titik awal (1,1) dan (6,5).</p>
  <h4>Batas Cakupan</h4><p>K-medoids (PAM, Kaufman &amp; Rousseeuw Bab 2) disinggung sebagai alternatif robust terhadap pencilan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan WCSS Bab 15A dan dilanjutkan ke strategi inisialisasi Bab 15C; merujuk Johnson &amp; Wichern (2007, Bab 12.4).</p>
  <h4>Kesalahan umum</h4><p>Berhenti sebelum memeriksa apakah masih ada objek yang berpindah klaster pada iterasi berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Inisialisasi acak berganda dan K-means++ konseptual</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi jebakan optimum lokal akibat pemilihan titik awal sentroid yang buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa K-means wajib dijalankan dengan banyak inisialisasi acak (multi-start) atau K-means++.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan solusi akhir pada tebakan awal; strategi memilih run dengan WCSS terkecil dari 25–100 pengulangan; prinsip K-means++ memilih sentroid baru jauh dari sentroid yang sudah ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang pemilihan titik x sebagai sentroid berikutnya pada K-means++ sebanding dengan D(x)^2 / ∑ D(x_i)^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan K-means minimal beberapa puluh kali dengan benih acak berbeda; bandingkan kestabilan partisi dan pilih solusi dengan WCSS minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua titik awal dipilih berdekatan di satu klaster besar, K-means bisa membelah satu klaster padat dan menggabungkan dua klaster terpisah. Latihan: jelaskan perbedaan menggunakan sentroid hasil klaster hierarkis Ward sebagai titik awal.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian batas hampiran O(log K) K-means++ berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan stabilitas algoritma Lloyd Bab 15B; merujuk Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Hanya menjalankan K-means sekali dengan satu benih acak lalu mengklaim hasilnya sebagai solusi global terbaik.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan jumlah klaster K: siku dan silhouette</h3></summary>
  <p><strong>Catatan:</strong> Memilih K optimal dengan menggabungkan grafik penurunan WCSS dan kualitas pemisahan *silhouette*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca *elbow plot* WCSS terhadap K dan memilih K yang didukung rata-rata *silhouette* tertinggi.</p>
  <h4>Poin bahasan</h4><p>Plot (K, WCSS) dan titik siku penurunan melambat; kelemahan siku bila kurva mulus; peran *average silhouette width* sebagai ukuran objektif pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>WCSS_K vs K; s̄(K) = (1/n) ∑_{i=1}^n s(i) ∈ [−1, 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji K = 2, 3, ..., K_max; catat WCSS dan s̄(K); pilih K pada titik siku yang sejalan dengan s̄(K) tinggi dan bermakna substantif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika WCSS turun tajam dari K=1 ke K=2 lalu melandai pada K=3 dan K=4, sementara s̄(2) paling tinggi, maka K = 2 adalah pilihan paling kokoh. Latihan: bandingkan cara memilih m di PCA (scree) dengan memilih K di K-means (elbow).</p>
  <h4>Batas Cakupan</h4><p>Statistik Gap (Tibshirani dkk.) hanya disebut sebagai metode lanjutan berbasis simulasi (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke perhitungan rinci *silhouette* pada Bab 16A; merujuk Kaufman &amp; Rousseeuw (1990, Bab 2.3) dan Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memilih K semata dari satu grafik siku yang kabur tanpa memverifikasi ukuran dan makna tiap klaster.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas terhadap pencilan dan bentuk non-sferis</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jenis data yang membuat K-means gagal membentuk pengelompokan yang bermakna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kondisi ketika K-means tidak cocok: pencilan ekstrem, klaster lonjong/konsentris, dan kepadatan berbeda.</p>
  <h4>Poin bahasan</h4><p>K-means memaksa batas Voronoi linier dan ukuran bola sferis; satu pencilan menarik rata-rata sentroid; alternatif praktis: pemangkasan pencilan, *single linkage*, atau PAM (K-medoids).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas keputusan antara dua sentroid μ_1 dan μ_2 adalah hiperbidang pembagi tegak lurus segmen μ_1 μ_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit hasil K-means pada proyeksi PC_1–PC_2; periksa adanya klaster berisi 1–2 titik ekstrem atau pemotongan garis lurus pada pita melengkung.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua cincin konsentris berpusat sama memiliki rata-rata identik sehingga K-means memotong keduanya menjadi setengah lingkaran, bukan memisahkan cincin dalam vs luar. Latihan: sebutkan 1 metode pengganti bila data memiliki pencilan pendapatan ekstrem.</p>
  <h4>Batas Cakupan</h4><p>Algoritma spectral clustering dan DBSCAN berada di ranah pembelajaran mesin lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas keterbatasan klaster sebelum evaluasi Bab 16; merujuk Kaufman &amp; Rousseeuw (1990, Bab 2) dan Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan K-means pada data campuran nominal-kontinu atau data penuh pencilan tanpa penyesuaian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Evaluasi dan Interpretasi Solusi Klaster</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan ukuran validitas internal klaster (silhouette dan Calinski-Harabasz), cara memprofilkan tiap klaster kembali ke satuan asli, uji stabilitas partisi, serta bahaya memaksakan klaster pada data homogen.</p>
  <details>
  <summary><h3>A. Koefisien silhouette s(i) titik dan rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa pas setiap objek berada di klasternya dibandingkan klaster tetangga terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai a(i), b(i), dan s(i) secara tepat serta menafsirkan rata-rata *silhouette* global.</p>
  <h4>Poin bahasan</h4><p>Definisi kohesi rata-rata dalam klaster a(i) dan separasi ke klaster terdekat lain b(i); rentang −1 ≤ s(i) ≤ 1; aturan interpretasi Kaufman &amp; Rousseeuw (&gt;0,70 kuat; 0,51–0,70 wajar; 0,26–0,50 lemah; ≤0,25 tidak ada struktur).</p>
  <h4>Definisi &amp; notasi</h4><p>s(i) = [b(i) − a(i)] / max(a(i), b(i)), dengan a(i) rata-rata jarak i ke anggota lain klasternya dan b(i) minimum rata-rata jarak i ke klaster lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap titik i: hitung a(i); hitung rata-rata jarak ke tiap klaster lain lalu ambil terkecil b(i); hitung s(i); rata-ratakan untuk s̄.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 objek Bab 13B ({1,2} vs {3,4}): untuk objek 1, a(1) = 1,0000, b(1) = (5,0000+6,4031)/2 = 5,7016, sehingga s(1) = 4,7016/5,7016 = 0,8246. Untuk objek 3, a(3) = 1,4142, b(3) = (5,0000+4,2426)/2 = 4,6213, sehingga s(3) = 3,2071/4,6213 = 0,6940. Latihan: tafsirkan mengapa s(1) &gt; s(3).</p>
  <h4>Batas Cakupan</h4><p>Untuk klaster tunggal |C_k| = 1, konvensi standar menetapkan s(i) = 0.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan pemilihan K dari Bab 15D dan diterapkan di Bab 20D; merujuk Kaufman &amp; Rousseeuw (1990, Bab 2.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan a(i) termasuk jarak ke dirinya sendiri (0) sehingga nilai a(i) menjadi terlalu kecil secara keliru.</p>
  </details>
  <details>
  <summary><h3>B. Indeks Calinski-Harabasz (rasio antara vs dalam)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keragaman antarsentroid terhadap keragaman dalam klaster secara mirip statistik F.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks CH(K) dan memilih K yang memaksimalkan pemisahan relatif terhadap sebaran internal.</p>
  <h4>Poin bahasan</h4><p>Hubungan TSS = BCSS + WCSS; penyesuaian derajat bebas (K−1) dan (n−K); sifat cenderung menyukai klaster sferis seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>CH(K) = [BCSS / (K − 1)] / [WCSS / (n − K)], terdefinisi untuk 2 ≤ K ≤ n − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung BCSS = ∑ |C_k| ||μ_k − x̄||^2 dan WCSS; bagi masing-masing dengan derajat bebasnya; bandingkan nilai CH(K) lintas kandidat K.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 4 objek Bab 13B dengan K = 2: x̄ = (3,5; 2,75), BCSS = 2(2^2+1,75^2) + 2(2^2+1,75^2) = 28,25, WCSS = 1,5, sehingga CH(2) = (28,25/1) / (1,5/2) = 37,67. Latihan: jelaskan mengapa CH tidak terdefinisi untuk K = 1.</p>
  <h4>Batas Cakupan</h4><p>Indeks Davies-Bouldin dan Dunn tidak diperinci pada pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Pembanding objektif terhadap *silhouette* (Bab 16A); merujuk Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan CH(K) sebagai uji F parametrik dengan nilai p, padahal klaster dibentuk dari data yang sama sehingga tidak mengikuti sebaran F baku.</p>
  </details>
  <details>
  <summary><h3>C. Profil rata-rata tiap klaster dalam skala asli</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan nomor klaster abstrak menjadi deskripsi praktis menggunakan rata-rata dan simpangan baku asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel profil klaster dalam satuan asli peubah dan memeriksa kejelasan pembeda antar klaster.</p>
  <h4>Poin bahasan</h4><p>Wajib mengembalikan data dari skor-z ke satuan asli agar pengambil keputusan memahami maknanya; pelaporan ukuran klaster |C_k| bersama rata-rata/median.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil klaster k = vektor rata-rata x̄_k = (x̄_{k1}, ..., x̄_{kp}) beserta ukuran n_k = |C_k|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan baris data asli menurut label klaster akhir; hitung rata-rata dan rentang tiap peubah; beri nama profil deskriptif yang akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data 4 objek ({1,2} vs {3,4}), profil Klaster 1 (n=2) adalah (1,5; 1,0) dan Klaster 2 (n=2) adalah (5,5; 4,5) — selisih jelas 4,0 pada X1 dan 3,5 pada X2. Latihan: susun narasi 2 kalimat untuk profil 3 klaster layanan Bab 20.</p>
  <h4>Batas Cakupan</h4><p>Uji ANOVA satu arah antar klaster untuk memvalidasi perbedaan rata-rata tidak boleh diperlakukan sebagai uji konfirmasi independen.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan interpretasi manajerial Bab 20E; merujuk Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya rata-rata skor-z tanpa menyertakan satuan asli sehingga sulit diterjemahkan ke kebijakan nyata.</p>
  </details>
  <details>
  <summary><h3>D. Uji stabilitas solusi lintas metode dan pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan klaster yang ditemukan tidak rapuh akibat satu metode tautan atau sedikit perubahan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kesepakatan dua metode klaster berbeda (misalnya Ward vs K-means) menggunakan tabel silang.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan memverifikasi apakah struktur klaster konsisten saat berpindah algoritma, membuang 5–10% titik acak, atau mengubah metrik; gagasan konseptual Rand Index.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel kontingensi K × K antara label klaster Metode A dan Metode B; kesepakatan tinggi bila mayoritas hitungan terkonsentrasi pada satu sel per baris/kolom.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan minimal dua algoritma berbeda (misalnya Ward dan K-means) dengan K sama; susun tabel silang keanggotaan; selidiki objek yang sering berpindah klaster.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada 12 unit layanan Bab 20, baik Ward maupun K-means menempatkan unit 1–4, 5–8, dan 9–12 pada grup identik, struktur 3 klaster sangat stabil. Latihan: tafsirkan apa artinya bila *single linkage* berbeda dari Ward.</p>
  <h4>Batas Cakupan</h4><p>Rumus Adjusted Rand Index (ARI) penuh hanya disinggung sebagai bacaan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketahanan hasil sebelum penulisan laporan; merujuk Kaufman &amp; Rousseeuw (1990, Bab 2) dan Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menerima satu hasil klaster tunggal sebagai kebenaran mutlak tanpa menguji sensitivitas terhadap algoritma dan pencilan.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya memaksakan klaster pada data homogen</h3></summary>
  <p><strong>Catatan:</strong> Menutup blok klaster dengan peringatan etis dan statistik tentang ilusi pengelompokan buatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda-tanda *over-clustering* dan risiko segmentasi sewenang-wenang pada populasi seragam.</p>
  <h4>Poin bahasan</h4><p>Bukti empiris bahwa data seragam/normal tunggal tetap terpotong rapi oleh K-means; pemeriksaan *silhouette* rendah (≤0,25); kewajiban melaporkan jika tidak ada struktur klaster alami.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda klaster lemah: s̄ &lt; 0,25, perpindahan besar lintas metode, dan tidak ada jurang jarak pada dendrogram.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan solusi K ≥ 2 terhadap hipotesis nol satu populasi homogen; jika s̄ rendah dan profil tidak terpisah jelas, laporkan ketiadaan klaster alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu kelas dengan nilai ujian tersebar normal mulus antara 60–85, memaksa K = 3 hanya menciptakan batas buatan yang berubah drastis jika 2 nilai bergeser 1 poin. Latihan: tulis 2 kriteria menolak solusi K-means.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji silang distribusi modalitas (*dip test*).</p>
  <h4>Keterkaitan</h4><p>Menutup blok klaster (Bab 13–16) dan membuka blok berlabel LDA (Bab 17); merujuk Kaufman &amp; Rousseeuw (1990, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pelabelan segmen 'kritis' vs 'unggul' pada data acak seragam hanya karena algoritma menghasilkan 2 nomor klaster.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Analisis Diskriminan Linier (LDA) Dua Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai klasifikasi terawasi klasik untuk dua kelompok berlabel menggunakan kriteria Fisher, matriks kovarians gabungan S_p, titik potong klasifikasi, dan jarak Mahalanobis antar kelompok.</p>
  <details>
  <summary><h3>A. Perbedaan klaster (tanpa label) versus diskriminan (berlabel)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan sasaran antara mencari grup baru dan memisahkan grup yang sudah diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan LDA dan analisis klaster dalam hal input data, fungsi objektif, dan keluaran operasional.</p>
  <h4>Poin bahasan</h4><p>Pada klaster label G tidak diketahui; pada LDA label G ∈ {1, 2} sudah diketahui sejak awal dan tujuannya mencari kombinasi linier yang memaksimalkan pemisahan serta aturan alokasi objek baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Data latih berpasangan {(x_i, g_i)}_{i=1}^n dengan g_i ∈ {1, 2}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan apakah kelompok didefinisikan secara eksternal sebelum analisis (LDA) atau dicari dari kemiripan data (Klaster).</p>
  <h4>Contoh &amp; latihan</h4><p>Memisahkan pasien 'terkonfirmasi' vs 'sehat' berdasarkan 4 hasil lab adalah LDA; mencari subtipe gejala tanpa diagnosis sebelumnya adalah Klaster. Latihan: bandingkan cara LDA vs PCA memilih arah proyeksi pada 2 kelompok sejajar.</p>
  <h4>Batas Cakupan</h4><p>Regresi logistik biner sebagai alternatif non-normal hanya dibandingkan secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung dari Bab 16 ke blok klasifikasi Bab 17–18; merujuk Johnson &amp; Wichern (2007, Bab 11.1–11.2) dan Rencher &amp; Christensen (2012, Bab 8.1).</p>
  <h4>Kesalahan umum</h4><p>Memakai PCA untuk mereduksi fitur terlebih dahulu tanpa menyadari PC_1 berpotensi menghilangkan arah pembeda terbaik antara Kelas 1 dan Kelas 2.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Fisher: memaksimalkan rasio ragam antara/dalam</h3></summary>
  <p><strong>Catatan:</strong> Mencari arah proyeksi linier w yang membuat rata-rata dua kelompok berjauhan sekaligus tiap kelompok rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan secara ringkas vektor koefisien Fisher w = S_p^{−1}(x̄_1 − x̄_2) dari rasio kuadrat selisih rata-rata dibagi ragam gabungan.</p>
  <h4>Poin bahasan</h4><p>Rata-rata proyeksi ȳ_1 = w^T x̄_1, ȳ_2 = w^T x̄_2; matriks kovarians gabungan S_p; maksimisasi rasio [w^T(x̄_1−x̄_2)]^2 / (w^T S_p w).</p>
  <h4>Definisi &amp; notasi</h4><p>S_p = [(n_1 − 1)S_1 + (n_2 − 1)S_2] / (n_1 + n_2 − 2); w = S_p^{−1}(x̄_1 − x̄_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung x̄_1, x̄_2, S_1, S_2; (2) gabungkan menjadi S_p; (3) hitung S_p^{−1}; (4) kalikan dengan (x̄_1 − x̄_2) untuk memperoleh w.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G1 = {(2,3),(3,4),(4,2),(3,3)} dan G2 = {(6,7),(7,8),(8,6),(7,7)}: x̄_1 = (3, 3)^T, x̄_2 = (7, 7)^T, S_p = [[0,6667; −0,3333], [−0,3333; 0,6667]], sehingga w = S_p^{−1}(−4, −4)^T = (−12, −12)^T. Latihan: verifikasi S_p w = x̄_1 − x̄_2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regularisasi LDA saat p &gt; n.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus inti perhitungan skor dan titik potong Bab 17C–D; merujuk Johnson &amp; Wichern (2007, Bab 11.3) dan Rencher &amp; Christensen (2012, Bab 8.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan S total (mencampur kedua kelas) alih-alih S_p (ragam dalam kelompok) sehingga arah pemisah menjadi bias.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi diskriminan linier dan skor pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung skor satu dimensi y = w^T x untuk setiap pengamatan lama dan pengamatan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung skor diskriminan y_i untuk seluruh anggota kedua kelompok serta mengurutkan pemisahannya.</p>
  <h4>Poin bahasan</h4><p>Skala w bersifat relatif (mengalikan w dengan konstanta positif tidak mengubah pemisahan); jarak rata-rata proyeksi ȳ_1 − ȳ_2 = D^2 Mahalanobis.</p>
  <h4>Definisi &amp; notasi</h4><p>y_i = w^T x_i = (x̄_1 − x̄_2)^T S_p^{−1} x_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan tiap vektor x_i ke dalam persamaan y_i = w^T x_i; hitung rata-rata skor ȳ_1 dan ȳ_2 untuk memverifikasi ȳ_1 − ȳ_2 = D^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Bab 17B (w = (−12, −12)^T): skor G1 = {−60, −84, −72, −72} dengan ȳ_1 = −72; skor G2 = {−156, −180, −168, −168} dengan ȳ_2 = −168. Selisih ȳ_1 − ȳ_2 = 96. Latihan: hitung skor untuk pengamatan baru x_0 = (5, 5)^T.</p>
  <h4>Batas Cakupan</h4><p>Fungsi kuadratik (QDA) ketika Σ_1 ≠ Σ_2 hanya disinggung batasnya di Bab 18C.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dengan titik potong Bab 17D; merujuk Johnson &amp; Wichern (2007, Bab 11.3).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan besar koefisien mentah w_j secara langsung sebagai kontribusi terpenting tanpa memperhatikan perbedaan satuan X_j.</p>
  </details>
  <details>
  <summary><h3>D. Titik potong klasifikasi, peluang awal, dan biaya salah</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ambang keputusan m untuk mengalokasikan pengamatan baru ke Kelompok 1 atau Kelompok 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung titik potong standar m = (1/2)w^T(x̄_1 + x̄_2) serta penyesuaiannya untuk peluang awal tak sama dan biaya salah klasifikasi.</p>
  <h4>Poin bahasan</h4><p>Asumsi peluang awal sama p_1 = p_2 = 0,5 dan biaya simetris c(1|2) = c(2|1); pergeseran ambang sebesar ln[(c(1|2)p_2)/(c(2|1)p_1)] saat kondisi tak seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan: alokasikan x_0 ke G1 jika w^T x_0 ≥ m, di mana m = (1/2)(ȳ_1 + ȳ_2) + ln[(c(1|2)p_2) / (c(2|1)p_1)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik tengah (ȳ_1 + ȳ_2)/2; tambahkan suku log rasio biaya-peluang bila tak seimbang; bandingkan y_0 = w^T x_0 terhadap m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bab 17C dengan peluang dan biaya sama: m = 0,5 × (−72 + (−168)) = −120,0. Titik x_0 = (5, 5)^T memiliki y_0 = −120,0 (tepat di batas). Jika p_1 = 0,8 dan p_2 = 0,2 (biaya sama), ambang bergeser sebesar ln(0,2/0,8) = −1,3863 sehingga m = −121,39 (lebih mudah masuk G1). Latihan: klasifikasikan (4, 5)^T.</p>
  <h4>Batas Cakupan</h4><p>Penurunan optimalitas aturan Bayes normal tidak diperluas ke kasus non-normal.</p>
  <h4>Keterkaitan</h4><p>Menyatukan skor Bab 17C dan evaluasi galat Bab 18D; merujuk Johnson &amp; Wichern (2007, Bab 11.2).</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai titik potong tengah 0,5 saat satu kelas mencakup 95% populasi dan biaya salah negatif jauh lebih mahal.</p>
  </details>
  <details>
  <summary><h3>E. Jarak Mahalanobis kuadrat D² antar kelompok</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa jauh pusat kedua kelompok terpisah relatif terhadap ragam gabungan dalam kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung D^2 = (x̄_1 − x̄_2)^T S_p^{−1}(x̄_1 − x̄_2) dan menaksir batas teoretis peluang salah klasifikasi.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung D^2 = ȳ_1 − ȳ_2; penggunaan Φ(−D/2) sebagai hampiran peluang salah klasifikasi optimal di bawah normalitas multivariat Σ_1 = Σ_2 dan p_1 = p_2.</p>
  <h4>Definisi &amp; notasi</h4><p>D^2 = (x̄_1 − x̄_2)^T S_p^{−1}(x̄_1 − x̄_2); hampiran galat Bayes ≈ Φ(−D/2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung D^2 = w^T(x̄_1 − x̄_2); tarik akar untuk D; lihat tabel normal baku di −D/2 untuk perkiraan kasar tingkat salah klasifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bab 17B: D^2 = (−12)(−4) + (−12)(−4) = 96,0 sehingga D = √96 ≈ 9,7980 dan −D/2 ≈ −4,899 (pemisahan nyaris sempurna). Latihan: berapa hampiran galat Bayes jika D = 2,0?</p>
  <h4>Batas Cakupan</h4><p>Kaitan D^2 ke uji T² Hotelling dua sampel tidak diturunkan penuh (cukup dirujuk ke inferensi multivariat lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan D_M Bab 4C dengan kekuatan pemisahan LDA; merujuk Rencher &amp; Christensen (2012, Bab 8.3) dan Johnson &amp; Wichern (2007, Bab 11.3).</p>
  <h4>Kesalahan umum</h4><p>Menghitung selisih rata-rata Euclidean ||x̄_1 − x̄_2|| tanpa mempertimbangkan sebaran dan korelasi S_p.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Diskriminan Multi-Kelompok dan Evaluasi Klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas LDA ke g ≥ 3 kelompok melalui dekomposisi sebaran W dan B, meninjau asumsi normalitas serta homogenitas ragam, dan menilai mutu prediksi menggunakan matriks konfusi serta validasi silang.</p>
  <details>
  <summary><h3>A. Matriks sebaran dalam (W) dan antara (B)</h3></summary>
  <p><strong>Catatan:</strong> Memecah keragaman total data berlabel g kelompok menjadi variasi internal dan variasi antarpusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan memverifikasi identitas matriks sebaran total T = B + W untuk g ≥ 2 kelompok.</p>
  <h4>Poin bahasan</h4><p>Definisi x̄_k (rata-rata grup k) dan x̄ (rata-rata global); matriks W (within-groups sum of squares and cross-products) dan B (between-groups); kaitan W/(n−g) = S_p.</p>
  <h4>Definisi &amp; notasi</h4><p>W = ∑_{k=1}^g ∑_{i ∈ G_k} (x_i − x̄_k)(x_i − x̄_k)^T; B = ∑_{k=1}^g n_k (x̄_k − x̄)(x̄_k − x̄)^T; T = B + W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap S_k dan kalikan (n_k − 1) untuk mendapat W; hitung simpangan x̄_k − x̄ berbobot n_k untuk mendapat B; periksa T = B + W.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 2 kelompok Bab 17B (n_1 = n_2 = 4): W = 6 S_p = [[4, −2], [−2, 4]] dan B = 4(−2,−2)^T(−2,−2) + 4(2,2)^T(2,2) = [[32, 32], [32, 32]]. Latihan: hitung matriks T = B + W dan verifikasi simetrinya.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum dekomposisi MANOVA Wilks' Lambda berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Fondasi fungsi diskriminan kanonis Bab 18B; merujuk Johnson &amp; Wichern (2007, Bab 11.5) dan Rencher &amp; Christensen (2012, Bab 8.4).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan kontribusi masing-masing kelompok pada B dengan ukuran sampel n_k.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi diskriminan kanonis (W⁻¹B)</h3></summary>
  <p><strong>Catatan:</strong> Mencari hingga min(g − 1, p) sumbu pemisah terbaik secara simultan bagi g kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas jumlah sumbu kanonis s = min(g − 1, p) serta cara membaca rasio pemisahan tiap nilai eigen W^{−1}B.</p>
  <h4>Poin bahasan</h4><p>Masalah eigen tak simetris W^{−1} B a = λ a; alasan paling banyak hanya min(g − 1, p) sumbu bukan nol (g titik rata-rata selalu terletak di subruang berdimensi ≤ g − 1); proporsi pemisahan λ_j / ∑ λ_k.</p>
  <h4>Definisi &amp; notasi</h4><p>Selesaikan B a = λ W a dengan normalisasi a^T S_p a = 1; s = min(g − 1, p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan s terlebih dahulu; ekstrak nilai eigen λ_1 ≥ ... ≥ λ_s dari W^{−1}B; hitung persentase daya pisah tiap fungsi kanonis dan plot pengamatan pada bidang (LD_1, LD_2) bila s ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk g = 3 kelompok dan p = 4 indikator (seperti studi kasus Bab 20 bila diberi label), jumlah maksimum fungsi diskriminan kanonis adalah min(2, 4) = 2. Latihan: berapa s maksimum untuk g = 2 kelompok dan p = 10 indikator?</p>
  <h4>Batas Cakupan</h4><p>Normalisasi numerik masalah eigen umum dikerjakan perangkat lunak (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Memperluas Fisher dua kelompok Bab 17B; merujuk Rencher &amp; Christensen (2012, Bab 8.4) dan Johnson &amp; Wichern (2007, Bab 11.5).</p>
  <h4>Kesalahan umum</h4><p>Mencari 3 atau 4 fungsi diskriminan pada kasus 3 kelompok, padahal sumbu ke-3 pasti tidak ada (rank B ≤ g − 1).</p>
  </details>
  <details>
  <summary><h3>C. Asumsi normalitas multivariat dan homogenitas Σ₁ = Σ₂</h3></summary>
  <p><strong>Catatan:</strong> Meninjau dua asumsi klasik LDA serta konsekuensi pelanggaran berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak ketidaknormalan dan ketidaksetaraan matriks kovarians serta peran uji Box's M secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Asumsi X|G=k ~ N_p(μ_k, Σ_k) dengan Σ_1 = ... = Σ_g = Σ; uji Box's M yang sangat sensitif terhadap ketidaknormalan dan n besar; kapan batas linier (LDA) perlu diganti batas kuadratik (QDA).</p>
  <h4>Definisi &amp; notasi</h4><p>H_0 (Box's M): Σ_1 = Σ_2 = ... = Σ_g.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sebar dan Q-Q plot tiap grup; bandingkan besar dan korelasi S_1 vs S_2 secara visual; hati-hati menolak H_0 Box's M pada sampel sangat besar jika selisih S_k kecil secara praktis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Kelas 1 memiliki ragam sangat sempit dan Kelas 2 tersebar luas melingkupi Kelas 1, garis lurus LDA gagal sedangkan kurva elips QDA memisahkan jauh lebih baik. Latihan: sebutkan 1 kelemahan uji Box's M.</p>
  <h4>Batas Cakupan</h4><p>Rumus chi-kuadrat/F penuh koreksi Box's M tidak dihitung manual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat S_p Bab 17B dengan batas pemakaian praktis; merujuk Johnson &amp; Wichern (2007, Bab 11.2) dan Hair dkk. (2019, Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai kesimpulan p-value uji Box's M yang sangat kecil pada n = 1.000 tanpa memeriksa perbedaan nyata antar S_k.</p>
  </details>
  <details>
  <summary><h3>D. Matriks konfusi dan galat klasifikasi semu (APER)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kinerja aturan klasifikasi dari tabel silang kelas aktual versus kelas prediksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks konfusi 2×2 atau g×g dan menghitung akurasi, sensitivitas, spesifisitas, serta APER.</p>
  <h4>Poin bahasan</h4><p>Elemen diagonal benar (TP, TN) vs luar diagonal salah (FP, FN); mengapa APER pada data latih bersifat terlalu optimistis (bias ke bawah) terutama bila p mendekati n.</p>
  <h4>Definisi &amp; notasi</h4><p>APER = (n_{12} + n_{21}) / (n_1 + n_2) pada 2 kelompok; Akurasi = 1 − APER.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun baris = kelas aktual dan kolom = kelas prediksi; jumlahkan sel luar diagonal lalu bagi total n untuk APER; bandingkan terhadap akurasi tebakan acak/proporsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 40 objek G1 (36 benar, 4 salah ke G2) dan 40 objek G2 (34 benar, 6 salah ke G1): APER = (4+6)/80 = 12,5% dan akurasi = 87,5%. Latihan: hitung sensitivitas dan spesifisitas jika G1 dianggap kelas positif.</p>
  <h4>Batas Cakupan</h4><p>Kurva ROC dan AUC penuh dibahas pada evaluasi klasifikasi Ilmu Komputer/Biostatistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding terhadap galat validasi silang pada Bab 18E; merujuk Johnson &amp; Wichern (2007, Bab 11.4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan APER dari data latih yang sama sebagai perkiraan jujur kinerja prediksi pada data masa depan.</p>
  </details>
  <details>
  <summary><h3>E. Validasi silang leave-one-out (Lachenbruch)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan bias optimistis APER dengan menguji setiap pengamatan pada model yang dilatih tanpa dirinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur *leave-one-out cross-validation* (LOOCV) dan menghitung perkiraan galat AER.</p>
  <h4>Poin bahasan</h4><p>Mengeluarkan 1 pengamatan i, membangun ulang x̄ dan S_p dari n−1 sisa data, lalu mengklasifikasikan pengamatan i; perbandingan selisih APER vs AER sebagai indikator *overfitting*.</p>
  <h4>Definisi &amp; notasi</h4><p>Ê(AER) = (n_{12}^{(cv)} + n_{21}^{(cv)}) / (n_1 + n_2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi untuk i = 1, ..., n: tahan x_i, latih LDA pada n−1 data lain, prediksi label x_i, catat benar/salah; jumlahkan kesalahan dan bagi n.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada 80 objek Bab 18D, APER = 12,5% tetapi LOOCV menghasilkan 16 kesalahan sehingga AER = 20,0%, selisih 7,5 poin persen menunjukkan adanya *overfitting* ringan. Latihan: mengapa LOOCV cocok saat ukuran sampel n kecil?</p>
  <h4>Batas Cakupan</h4><p>Validasi silang k-lipat acak untuk dataset besar dirujuk ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menutup blok LDA (Bab 17–18) dan mengantarkan latihan terpadu Bab 19; merujuk Johnson &amp; Wichern (2007, Bab 11.4) dan Rencher &amp; Christensen (2012, Bab 9.4).</p>
  <h4>Kesalahan umum</h4><p>Hanya memilih model dengan APER terkecil saat jumlah fitur p banyak padahal AER validasi silangnya memburuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Latihan Terpadu dan Pemilihan Metode Multivariat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan satu set latihan integratif lintas seluruh blok materi (PCA, EFA, Klaster, dan LDA) dengan penekanan pada ketepatan memilih metode sebelum berhitung.</p>
  <details>
  <summary><h3>A. Kerangka keputusan memilih PCA, EFA, Klaster, atau LDA</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan memetakan pertanyaan penelitian nyata ke metode multivariat yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan diagram keputusan 4 pertanyaan untuk memilih satu metode utama dan menyebutkan alasannya.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan saringan: (1) apakah ada label kelas? → LDA; (2) apakah ingin mengelompokkan unit? → Klaster; (3) apakah memodelkan konstruk laten? → EFA; (4) apakah sekadar mereduksi variansi? → PCA.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta 4 metode inti beserta prasyarat minimal skala data dan ukuran sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca skenario masalah; jawab 4 pertanyaan saringan; tulis 1 metode utama, 1 justifikasi singkat, dan 1 metode cadangan atau pemeriksaan awal wajib.</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario: (a) mengklasifikasikan pelamar 'diterima/ditolak' dari 5 skor tes → LDA; (b) memetakan 80 kota tanpa label berdasarkan 6 indikator ekonomi → PCA lalu Klaster; (c) memeriksa apakah 12 butir survei memuat 2 konstruk laten → EFA. Latihan: rancang keputusan untuk 2 skenario riset sendiri.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan model luar cakupan buku (MANOVA, SEM, regresi berganda, jaringan saraf).</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alur keputusan Bab 1–18; merujuk Hair dkk. (2019, Bab 1) dan Johnson &amp; Wichern (2007, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Memilih metode tercanggih sebelum memeriksa apakah data memang memenuhi skala dan tujuan metode tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Latihan pembakuan dan jarak Mahalanobis</h3></summary>
  <p><strong>Catatan:</strong> Latihan hitung mandiri transformasi skor-z, matriks S/R, dan identifikasi pencilan multivariat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan skor-z, D_E, D_{EW}, dan D_M^2 dari dataset 2 peubah baru.</p>
  <h4>Poin bahasan</h4><p>Perhitungan rata-rata, simpangan baku, kovarians, invers 2×2, dan perbandingan titik normal vs titik anomali terhadap kuantil χ²_{2; 0,99} = 9,21.</p>
  <h4>Definisi &amp; notasi</h4><p>D_M^2 = (x − x̄)^T S^{−1}(x − x̄); ambang saringan χ²_{2; 0,99} ≈ 9,21.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan: (1) hitung x̄ dan S; (2) cek |S| &gt; 0; (3) hitung S^{−1}; (4) evaluasi D_M^2 setiap titik; (5) tandai titik di atas ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan data X 5×2 Bab 2A dan uji titik x_a = (6, 78) dan x_b = (10, 62): untuk x_a, d = (0, 0) → D_M^2 = 0; untuk x_b, d = (4, −16)^T → hitung D_M^2 dan putuskan apakah ia pencilan multivariat. Latihan: bandingkan dengan jarak Euclidean biasa dari x̄.</p>
  <h4>Batas Cakupan</h4><p>Hanya dikerjakan untuk p = 2 agar dapat diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 2–4; merujuk Johnson &amp; Wichern (2007, Bab 1.5 &amp; 4.7).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagi n bukan n − 1 saat menghitung S lalu membandingkan hasilnya dengan kunci S sampel.</p>
  </details>
  <details>
  <summary><h3>C. Latihan PCA lengkap 2×2 dan verifikasi R 3×3</h3></summary>
  <p><strong>Catatan:</strong> Latihan end-to-end menentukan nilai eigen, vektor eigen, PVE, skor, dan muatan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan PCA penuh pada matriks kovarians 2×2 serta memverifikasi identitas spektral pada matriks korelasi 3×3.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tr(S) dan |S|, penentuan tanda konsisten, skor Z = X̃ P, dan korelasi muatan r_{X_j, PC_k}.</p>
  <h4>Definisi &amp; notasi</h4><p>tr(S) = ∑ λ_k, |S| = ∏ λ_k, PVE_k = λ_k / tr(S).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pasangan eigen; cek jumlah dan hasil kali; hitung skor PC_1 dan muatan; tentukan m yang mempertahankan ≥ 85% variansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan S = [[5, 2], [2, 2]]: tr(S) = 7, |S| = 6 → persamaan λ^2 − 7λ + 6 = 0 menghasilkan λ_1 = 6 (85,71%) dan λ_2 = 1 (14,29%)! Latihan: cari e_1, e_2 ortonormal dan verifikasi e_1^T S e_1 = 6.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan akar kubik manual untuk p ≥ 3 tidak diwajibkan.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 5–9; merujuk Jolliffe (2002, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Melupakan normalisasi e_1 sehingga tidak memenuhi ||e_1|| = 1 saat menghitung skor PC_1.</p>
  </details>
  <details>
  <summary><h3>D. Latihan EFA: muatan, komunalitas, dan residu</h3></summary>
  <p><strong>Catatan:</strong> Latihan menguraikan matriks korelasi ke dalam faktor bersama dan memeriksa residu luar diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komunalitas h_j^2, variansi spesifik ψ_j, dan matriks residu E = R − (L̂ L̂^T + Ψ̂).</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan identitas h_j^2 + ψ_j = 1, jumlah kuadrat kolom = λ_1, serta interpretasi apakah satu faktor cukup atau masih menyisakan residu besar.</p>
  <h4>Definisi &amp; notasi</h4><p>h_j^2 = ∑_{k=1}^m l̂_jk^2; ψ_j = 1 − h_j^2; e_jk = r_jk − ∑ l̂_jr l̂_kr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kuadrat setiap muatan untuk h_j^2; hitung reproduksi korelasi l̂_j1 l̂_k1; bandingkan terhadap R asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan 1 faktor menghasilkan muatan (0,80; 0,70; 0,60) pada R_3×3 dengan r_12=0,60; r_13=0,50; r_23=0,40. Maka h^2 = (0,64; 0,49; 0,36) dan reproduksi r̂_12 = 0,56 (residu +0,04), r̂_13 = 0,48 (residu +0,02), r̂_23 = 0,42 (residu −0,02). Latihan: hitung ψ_j dan simpulan kecukupan 1 faktor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengerjakan iterasi PAF penuh secara manual.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 10–12; merujuk Johnson &amp; Wichern (2007, Bab 9.3).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model 1-faktor gagal padahal seluruh residu luar diagonal sudah di bawah 0,05.</p>
  </details>
  <details>
  <summary><h3>E. Latihan klaster aglomeratif dan koefisien silhouette</h3></summary>
  <p><strong>Catatan:</strong> Latihan membangun dendrogram dengan *single*, *complete*, dan *average linkage* serta menghitung *silhouette*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tinggi penggabungan tiga metode tautan pada satu matriks jarak kecil dan menghitung s(i).</p>
  <h4>Poin bahasan</h4><p>Penggabungan bertahap 2–3 langkah; perbedaan tinggi *single* vs *average* vs *complete*; evaluasi kualitas K = 2 dengan s(i) dan s̄.</p>
  <h4>Definisi &amp; notasi</h4><p>d_single = min, d_complete = max, d_avg = rata-rata lintas klaster; s(i) = [b(i) − a(i)] / max(a(i), b(i)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis matriks jarak awal; gabungkan pasangan terdekat; perbarui baris-kolom menurut tiap metode tautan; potong untuk K = 2 lalu hitung s(i).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data 4 objek Bab 13B, ulangi penggabungan dengan menambahkan objek ke-5 di (1,5; 1,5). Latihan: hitung tinggi penggabungan terakhir dengan *single* vs *complete* serta nilai s(2) untuk partisi {1,2,5} dan {3,4}.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada n = 4–5 objek untuk akurasi hitung tangan.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 13–16; merujuk Kaufman &amp; Rousseeuw (1990, Bab 2 &amp; 5).</p>
  <h4>Kesalahan umum</h4><p>Salah mengambil jarak antar-objek yang sudah bergabung sebagai jarak ke klaster lain.</p>
  </details>
  <details>
  <summary><h3>F. Latihan LDA dua kelompok dan matriks konfusi</h3></summary>
  <p><strong>Catatan:</strong> Latihan menghitung koefisien Fisher, titik potong, skor pengamatan baru, dan APER.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan aturan alokasi LDA 2 kelompok lengkap dari ringkasan x̄_1, x̄_2, dan S_p.</p>
  <h4>Poin bahasan</h4><p>Hitung w, m, D^2; prediksi label 2 pengamatan baru; susun matriks konfusi 2×2 serta hitung akurasi, sensitivitas, dan spesifisitas.</p>
  <h4>Definisi &amp; notasi</h4><p>w = S_p^{−1}(x̄_1 − x̄_2); m = (1/2)w^T(x̄_1 + x̄_2); APER = (n_12 + n_21)/n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi S_p simetris dan dapat dibalik; hitung w dan m; evaluasi y_0 = w^T x_0 terhadap m; laporkan potensi bias APER.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan x̄_1=(3, 3)^T, x̄_2=(7, 7)^T, S_p = [[0,6667; −0,3333], [−0,3333; 0,6667]] (w=(−12,−12)^T, m=−120): klasifikasikan x_baru1 = (2, 4)^T dan x_baru2 = (6, 5)^T. Latihan: hitung berapa nilai m baru jika peluang awal p_1 = 0,25 dan p_2 = 0,75.</p>
  <h4>Batas Cakupan</h4><p>Validasi silang LOOCV penuh dilakukan konseptual untuk n besar.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 17–18; merujuk Johnson &amp; Wichern (2007, Bab 11.2–11.4).</p>
  <h4>Kesalahan umum</h4><p>Membalik arah tanda ketidaksetaraan (y_0 ≥ m vs y_0 ≤ m) tanpa mengecek apakah ȳ_1 &gt; ȳ_2 atau ȳ_1 &lt; ȳ_2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Menyeluruh: Pemetaan Mutu Layanan Kampus</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh alur kerja analisis multivariat pada satu kasus lengkap berukuran n = 12 unit layanan dan p = 4 indikator kinerja (kecepatan, ketepatan, keramahan, fasilitas) hingga penyusunan rekomendasi manajerial.</p>
  <details>
  <summary><h3>A. Desain studi kasus dan matriks data (n = 12, p = 4)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konteks masalah, definisi empat indikator mutu layanan, dan tabel data mentah lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pertanyaan evaluasi mutu layanan serta memeriksa skala dan kelengkapan dataset n = 12, p = 4.</p>
  <h4>Poin bahasan</h4><p>Empat indikator skala 0–100: Kecepatan (X1), Ketepatan (X2), Keramahan (X3), dan Fasilitas (X4); dua tujuan utama (meringkas indeks mutu dengan PCA dan mengelompokkan unit layanan untuk pembinaan dengan Klaster).</p>
  <h4>Definisi &amp; notasi</h4><p>X ∈ R^{12×4}; rata-rata kolom x̄ = (71,58; 72,25; 75,58; 71,92)^T; simpangan baku s = (11,49; 11,58; 9,56; 12,68)^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai hilang (0 hilang), verifikasi seluruh skor berada pada rentang [0, 100], dan putuskan analisis menggunakan matriks korelasi R agar keempat indikator berbobot awal setara.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua belas unit layanan: U1(88,90,85,86), U2(82,85,80,84), U3(91,92,88,90), U4(76,78,74,79), U5(60,62,65,58), U6(55,58,60,52), U7(64,65,68,61), U8(58,60,62,55), U9(72,70,82,75), U10(68,66,79,71), U11(75,73,84,78), U12(70,68,80,74). Latihan: hitung ulang rata-rata kolom X3 dan cocokkan dengan 75,58.</p>
  <h4>Batas Cakupan</h4><p>Dataset ilustratif terverifikasi untuk pembelajaran operasional, bukan data institusi riil.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1C–D dan Bab 2A; merujuk Hair dkk. (2019, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan analisis tanpa memeriksa apakah ada skala berbeda atau salah entri di luar [0, 100].</p>
  </details>
  <details>
  <summary><h3>B. Pemeriksaan kualitas, matriks R, dan jarak Mahalanobis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung korelasi antarindikator serta memeriksa potensi pencilan multivariat sebelum reduksi dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan matriks korelasi R_4×4 dan memverifikasi tidak adanya unit anomali ekstrem.</p>
  <h4>Poin bahasan</h4><p>Korelasi tinggi antar semua pasangan (terkuat X1–X2 r = 0,984; terlemah X2–X3 r = 0,791); sinyal kuat bahwa satu komponen umum akan mendominasi; saringan D_M^2 terhadap χ²_{4; 0,99} = 13,28.</p>
  <h4>Definisi &amp; notasi</h4><p>R = [[1,000; 0,984; 0,885; 0,977], [0,984; 1,000; 0,791; 0,935], [0,885; 0,791; 1,000; 0,935], [0,977; 0,935; 0,935; 1,000]].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda dan kekuatan seluruh 6 korelasi unik; bandingkan korelasi X2–X3 (0,791) terhadap X1–X2 (0,984) untuk mendeteksi potensi kontras keramahan vs ketepatan; cek D_M^2 setiap unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena r(X1, X2) = 0,984 sangat tinggi sedangkan r(X2, X3) = 0,791 relatif lebih rendah, dua kelompok unit berpotensi dibedakan oleh skor keramahan vs ketepatan pada PC_2. Latihan: identifikasi unit layanan dengan skor terendah pada seluruh indikator.</p>
  <h4>Batas Cakupan</h4><p>Pada n = 12 dan p = 4 (rasio n/p = 3), D_M^2 hanya berfungsi sebagai saringan deskriptif awal, bukan uji inferensial kuat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2C, 3E, dan 4F; merujuk Johnson &amp; Wichern (2007, Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rasio n/p yang kecil saat menafsirkan ambang asimtotik χ²_p secara kaku.</p>
  </details>
  <details>
  <summary><h3>C. Reduksi dimensi dengan PCA dan penentuan komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak nilai eigen, vektor eigen, dan PVE dari matriks R untuk memetakan mutu layanan ke 1–2 sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jumlah komponen m serta menafsirkan makna PC_1 dan PC_2 berdasarkan vektor eigennya.</p>
  <h4>Poin bahasan</h4><p>Nilai eigen λ = (3,7562; 0,2257; 0,0174; 0,0007) dengan PVE (93,90%; 5,64%; 0,44%; 0,02%); konsensus kriteria Kaiser/scree/PVE memilih m = 1 untuk indeks tunggal, namun m = 2 sangat berguna untuk pemetaan visual 99,54%.</p>
  <h4>Definisi &amp; notasi</h4><p>e_1 = (0,5123; 0,4945; 0,4803; 0,5121)^T; e_2 = (−0,2354; −0,5961; 0,7615; 0,0969)^T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ∑ λ_k = 4,0000; tafsirkan PC_1 sebagai indeks mutu menyeluruh (semua bobot ≈ +0,50); tafsirkan PC_2 sebagai kontras keramahan (+) terhadap ketepatan (−).</p>
  <h4>Contoh &amp; latihan</h4><p>Unit 1–4 akan menempati area skor PC_1 tinggi (kinerja unggul), Unit 5–8 di PC_1 rendah (perlu pembenahan menyeluruh), dan Unit 9–12 di PC_1 sedang dengan PC_2 positif tinggi (ramah namun ketepatan tertinggal). Latihan: verifikasi ||e_1||^2 ≈ 1,0000.</p>
  <h4>Batas Cakupan</h4><p>EFA tidak dijalankan pada n = 12 karena ukuran sampel jauh di bawah standar stabilitas estimasi faktor laten.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6–9; merujuk Jolliffe (2002, Bab 6.1) dan Johnson &amp; Wichern (2007, Bab 8.3).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan ekstraksi faktor laten (EFA) pada n = 12 unit hanya karena terdapat 4 indikator kuantitatif.</p>
  </details>
  <details>
  <summary><h3>D. Pengelompokan unit layanan dan evaluasi silhouette</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan 12 unit layanan menggunakan klaster hierarkis (Ward) dan K-means lalu membandingkan kestabilannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi jumlah klaster K = 3 berdasarkan konsistensi lintas metode dan interpretasi profil asli.</p>
  <h4>Poin bahasan</h4><p>Pembandingan hasil Ward vs K-means (multi-start) pada data skor-z; terbentuk 3 klaster alami: Unggul (U1–U4), Prioritas Pembenahan (U5–U8), dan Unggul Keramahan (U9–U12); cek kestabilan dan *silhouette*.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi K = 3 dengan tiga profil rata-rata terpisah jelas pada ruang 4D dan proyeksi PC_1–PC_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan K = 2 vs K = 3 menggunakan *silhouette* dan profil asli; periksa apakah tabel silang Ward vs K-means menunjukkan kesepakatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Rata-rata indikator U1–U4 sekitar 84–86 (unggul di semua aspek), U5–U8 sekitar 57–64 (rendah di semua aspek), sedangkan U9–U12 memiliki keramahan tinggi (~81,3) namun ketepatan sedang (~69,3). Latihan: hitung rata-rata X2 dan X3 khusus untuk klaster U9–U12.</p>
  <h4>Batas Cakupan</h4><p>Pembagian 3 klaster bersifat deskriptif operasional pada dataset ilustratif ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 13–16; merujuk Kaufman &amp; Rousseeuw (1990, Bab 2 &amp; 5) dan Hair dkk. (2019, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Hanya memilih K = 2 yang menggabungkan U9–U12 ke salah satu ujung sehingga hilangnya informasi kebutuhan pelatihan ketepatan.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi manajerial, keterbatasan, dan penyusunan laporan</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan menerjemahkan hasil numerik menjadi rekomendasi tindakan dan batasan metodologis jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan laporan multivariat yang memuat temuan PCA/Klaster, implikasi praktis, dan keterbatasan ukuran sampel.</p>
  <h4>Poin bahasan</h4><p>Prioritas intervensi berbeda tiap klaster (replikasi praktik baik U1–U4; perbaikan menyeluruh U5–U8; pelatihan ketepatan U9–U12); pencantuman keterbatasan n = 12, asumsi linier, dan ketiadaan generalisasi inferensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist laporan akhir: tujuan &amp; alasan metode, ringkasan S/R &amp; pencilan, PVE &amp; muatan PCA, profil asli &amp; *silhouette* klaster, serta batas cakupan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun laporan 1 halaman dengan urutan: (1) ringkasan data &amp; batas; (2) indeks PC_1–PC_2; (3) tabel profil 3 klaster skala asli; (4) rekomendasi spesifik per klaster.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekomendasi tepat sasaran: unit U9–U12 tidak perlu pelatihan keramahan (sudah 81,3), melainkan perbaikan SOP ketepatan (69,3). Latihan: tulis 1 paragraf keterbatasan studi kasus yang menjelaskan mengapa hasil ini tidak boleh dipakai langsung untuk uji hipotesis populasi.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan lanjutan dengan sampel besar atau simulasi komputasi (bootstrap/analisis paralel) dirujuk ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 35 sekaligus menjembatani ke Buku 36 (Komputasi Statistika).</p>
  <h4>Kesalahan umum</h4><p>Menyajikan tabel eigen dan dendrogram mentah tanpa menerjemahkannya ke profil skala asli dan batasan sampel.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Hair, J. F., Black, W. C., Babin, B. J., &amp; Anderson, R. E. (2019).</strong> <em>Multivariate Data Analysis</em> (8th ed.). Cengage Learning, EMEA. ISBN 978-1-4737-5654-0.</li>
  <li><strong>Johnson, R. A., &amp; Wichern, D. W. (2007).</strong> <em>Applied Multivariate Statistical Analysis</em> (6th ed.). Pearson Prentice Hall. ISBN 978-0-13-187715-3 (ISBN-10: 0-13-187715-1).</li>
  <li><strong>Jolliffe, I. T. (2002).</strong> <em>Principal Component Analysis</em> (2nd ed.). Springer Series in Statistics, Springer-Verlag New York. ISBN 978-0-387-95442-4 (ISBN-10: 0-387-95442-2). DOI: 10.1007/b98835.</li>
  <li><strong>Kaufman, L., &amp; Rousseeuw, P. J. (1990).</strong> <em>Finding Groups in Data: An Introduction to Cluster Analysis</em>. John Wiley &amp; Sons, New York. ISBN 0-471-87876-6 (edisi cetak ulang 2005/2009: ISBN 978-0-470-31748-8).</li>
  <li><strong>Rencher, A. C., &amp; Christensen, W. F. (2012).</strong> <em>Methods of Multivariate Analysis</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-470-17896-6.</li>
</ol>
