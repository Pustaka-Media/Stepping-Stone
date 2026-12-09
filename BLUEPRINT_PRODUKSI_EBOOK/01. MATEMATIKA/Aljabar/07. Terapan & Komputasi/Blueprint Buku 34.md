<h1>Teori Kode Aljabar: Kode Linear, Kode Siklik, dan Koreksi Kesalahan</h1>

<h2>Daftar Bab Buku 34</h2>

<details>
<summary><h2>Bab 1: Alfabet berhingga dan kata kode</h2></summary>
<p><strong>Catatan:</strong> Sebuah code C adalah himpunan kata dengan panjang n atas alfabet hingga F_q; encoder memilih kata yang sah. Batas bab: Kanal, peluang noise, dan implementasi transmisi berada di luar batas Buku 34. Rujukan: R07-S01, R07-S14.</p>
<details>
<summary><h3>A. Alfabet simbol dan panjang kata</h3></summary>
<p><strong>Catatan:</strong> B34-01A — Alfabet simbol dan panjang kata: contoh exact terikat pada B34-01A-EX; fokusnya Sebuah code C adalah himpunan kata dengan panjang n atas alfabet hingga F_q; encoder memilih kata yang sah. Batas kasus: Kanal, peluang noise, dan implementasi transmisi berada di luar batas Buku 34. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Alfabet simbol dan panjang kata.</p>
<h4>Poin bahasan</h4>
  <p>• Alfabet simbol dan panjang kata; • besaran yang diperiksa pada data bab: alphabet_size.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Alfabet simbol dan panjang kata adalah subbab yang memeriksa alfabet simbol dan panjang kata dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Alfabet simbol dan panjang kata; besaran keluaran yang diamati ialah alphabet_size.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For F_5 and w=[0, 3, 4], the word length is 3 and the ambient space F_5^3 has 125 words. Pemeriksaan eksak: Check coordinate range, count tuple entries and compute 5^3 with integer arithmetic. [Bukti lokal terikat teks: B34-01A-EX]. Latihan terhitung: atas F₃, berapa banyak kata panjang 2? Kunci: 3²=9 kata. Latihan terhitung: atas F₃, berapa banyak kata panjang 2? Kunci: 3²=9 kata. Besaran kedua yang diperiksa pada bab ini ialah word, bernilai [0, 3, 4] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [0, 3, 4].</p>
<h4>Batas Cakupan</h4>
  <p>Kanal, peluang noise, dan implementasi transmisi berada di luar batas Buku 34. Jangan menyimpulkan bahwa himpunan kata sah dengan sendirinya menentukan model probabilitas kanal.</p>
<h4>Keterkaitan</h4>
  <p>Alat: —; Pemakai: B34-01B; bekal khas: Alfabet simbol dan panjang kata.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Keanggotaan kata pada C⊆F_q^n</h3></summary>
<p><strong>Catatan:</strong> B34-01B — Keanggotaan kata pada C⊆F_q^n: contoh exact terikat pada B34-01B-EX; fokusnya Sebuah code C adalah himpunan kata dengan panjang n atas alfabet hingga F_q; encoder memilih kata yang sah. Batas kasus: Kanal, peluang noise, dan implementasi transmisi berada di luar batas Buku 34. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Keanggotaan kata pada C⊆F_q^n.</p>
<h4>Poin bahasan</h4>
  <p>• Keanggotaan kata pada C⊆F_q^n; • besaran yang diperiksa pada data bab: word.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: keanggotaan kata pada C⊆F_q^n, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Keanggotaan kata pada C⊆F_q^n, relasi bab menghasilkan besaran word yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, word bernilai [0, 3, 4]. Sebagai latihan, hitunglah word dari data itu; kunci [0, 3, 4]. Fokusnya ialah Keanggotaan kata pada C⊆F_q^n. Data bab yang dirujuk: Contoh: For F_5 and w=[0, 3, 4], the word length is 3 and the ambient space F_5^3 has.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Keanggotaan kata pada C⊆F_q^n.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-01A; Pemakai: B34-01C; bekal: Keanggotaan kata pada C⊆F_q^n. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Encoder injektif dari pesan</h3></summary>
<p><strong>Catatan:</strong> B34-01C — Encoder injektif dari pesan: contoh exact terikat pada B34-01C-EX; fokusnya Sebuah code C adalah himpunan kata dengan panjang n atas alfabet hingga F_q; encoder memilih kata yang sah. Batas kasus: Kanal, peluang noise, dan implementasi transmisi berada di luar batas Buku 34. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Encoder injektif dari pesan.</p>
<h4>Poin bahasan</h4>
  <p>• Encoder injektif dari pesan; • besaran terhitung yang diamati: length.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji encoder injektif dari pesan memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Encoder injektif dari pesan, relasi bab diamati keluarannya melalui length.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran length pada data bab adalah 3. Hitung sebagai latihan dan cocokkan dengan kunci 3; subbab ini membacanya dari sudut Encoder injektif dari pesan. Data bab yang dirujuk: Contoh: For F_5 and w=[0, 3, 4], the word length is 3 and the ambient space F_5^3 has.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Encoder injektif dari pesan dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-01B; Pemakai: B34-01D; bekal: Encoder injektif dari pesan. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Ukuran codeword dan ruang pesan</h3></summary>
<p><strong>Catatan:</strong> B34-01D — Ukuran codeword dan ruang pesan: contoh exact terikat pada B34-01D-EX; fokusnya Sebuah code C adalah himpunan kata dengan panjang n atas alfabet hingga F_q; encoder memilih kata yang sah. Batas kasus: Kanal, peluang noise, dan implementasi transmisi berada di luar batas Buku 34. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Ukuran codeword dan ruang pesan.</p>
<h4>Poin bahasan</h4>
  <p>• Ukuran codeword dan ruang pesan; • besaran yang diperiksa pada data bab: ambient_words.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah ukuran codeword dan ruang pesan; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Ukuran codeword dan ruang pesan; besaran keluaran yang diamati ialah ambient_words.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan ambient_words pada data contoh bab. Kunci: 125. Penekanannya terletak pada Ukuran codeword dan ruang pesan, bukan pada penggantian data. Data bab yang dirujuk: Contoh: For F_5 and w=[0, 3, 4], the word length is 3 and the ambient space F_5^3 has.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Ukuran codeword dan ruang pesan; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-01C; Pemakai: B34-01E; bekal: Ukuran codeword dan ruang pesan. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Pemisahan code dari model kanal</h3></summary>
<p><strong>Catatan:</strong> B34-01E — Pemisahan code dari model kanal: contoh exact terikat pada B34-01E-EX; fokusnya Sebuah code C adalah himpunan kata dengan panjang n atas alfabet hingga F_q; encoder memilih kata yang sah. Batas kasus: Kanal, peluang noise, dan implementasi transmisi berada di luar batas Buku 34. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Pemisahan code dari model kanal.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan code dari model kanal; • keluaran data bab yang ditanyakan: symbols_in_Fq.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah pemisahan code dari model kanal; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pemisahan code dari model kanal, relasi bab menghasilkan besaran symbols_in_Fq yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: symbols_in_Fq. Pada contoh bab nilainya ya — hitunglah sebagai latihan, kunci ya. Data bab yang dirujuk: Contoh: For F_5 and w=[0, 3, 4], the word length is 3 and the ambient space F_5^3 has.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Pemisahan code dari model kanal: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-01D; Pemakai: B34-02A; bekal: Pemisahan code dari model kanal. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Kode blok dan parameter</h2></summary>
<p><strong>Catatan:</strong> Kode blok q-ary dengan panjang n dan ukuran M memuat M kata sepanjang n; parameter k hanya bermakna sebagai dimensi bila C linear. Batas bab: Jangan menyebut k=log_q M sebagai dimensi tanpa asumsi linearitas dan ukuran pangkat q. Rujukan: R07-S01, R07-S14.</p>
<details>
<summary><h3>A. Panjang blok n</h3></summary>
<p><strong>Catatan:</strong> B34-02A — Panjang blok n: contoh exact terikat pada B34-02A-EX; fokusnya Kode blok q-ary dengan panjang n dan ukuran M memuat M kata sepanjang n; parameter k hanya bermakna sebagai dimensi bila C linear. Batas kasus: Jangan menyebut k=log_q M sebagai dimensi tanpa asumsi linearitas dan ukuran pangkat q. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Panjang blok n.</p>
<h4>Poin bahasan</h4>
  <p>• Panjang blok n; • besaran yang diperiksa pada data bab: block_length.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Panjang blok n adalah subbab yang memeriksa panjang blok n dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Panjang blok n; besaran keluaran yang diamati ialah block_length.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: The listed code C=[[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]] is binary with block length n=3. Pemeriksaan eksak: Read the three coordinates of each explicitly listed word. [Bukti lokal terikat teks: B34-02A-EX]. Latihan: pada data contoh di atas, tentukan nilai block_length. Kunci: 3. Besaran kedua yang diperiksa pada bab ini ialah alphabet_size, bernilai 2 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 2.</p>
<h4>Batas Cakupan</h4>
  <p>Jangan menyebut k=log_q M sebagai dimensi tanpa asumsi linearitas dan ukuran pangkat q. Jangan menyimpulkan Parameter linear [n,k,d] tidak identik dengan parameter kode nonlinear.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-01E; Pemakai: B34-02B; bekal khas: Panjang blok n.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Ukuran code M</h3></summary>
<p><strong>Catatan:</strong> B34-02B — Ukuran code M: contoh exact terikat pada B34-02B-EX; fokusnya Kode blok q-ary dengan panjang n dan ukuran M memuat M kata sepanjang n; parameter k hanya bermakna sebagai dimensi bila C linear. Batas kasus: Jangan menyebut k=log_q M sebagai dimensi tanpa asumsi linearitas dan ukuran pangkat q. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Ukuran code M.</p>
<h4>Poin bahasan</h4>
  <p>• Ukuran code M; • besaran yang diperiksa pada data bab: alphabet_size.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Ukuran code M adalah subbab yang memeriksa ukuran code M dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Ukuran code M dan mengamati alphabet_size.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui alphabet_size, yang bernilai 2; latihan meminta pembaca memverifikasi angka itu dari data, kunci 2. Data bab yang dirujuk: Contoh: The listed code C=[[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]] is binary.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Ukuran code M; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-02A; Pemakai: B34-02C; bekal: Ukuran code M. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Jarak minimum d</h3></summary>
<p><strong>Catatan:</strong> B34-02C — Jarak minimum d: contoh exact terikat pada B34-02C-EX; fokusnya Kode blok q-ary dengan panjang n dan ukuran M memuat M kata sepanjang n; parameter k hanya bermakna sebagai dimensi bila C linear. Batas kasus: Jangan menyebut k=log_q M sebagai dimensi tanpa asumsi linearitas dan ukuran pangkat q. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Jarak minimum d.</p>
<h4>Poin bahasan</h4>
  <p>• Jarak minimum d; • keluaran data bab yang ditanyakan: block_length.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: jarak minimum d, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: block_length, dalam rangka Jarak minimum d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, block_length bernilai 3. Sebagai latihan, hitunglah block_length dari data itu; kunci 3. Fokusnya ialah Jarak minimum d. Data bab yang dirujuk: Contoh: The listed code C=[[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]] is binary.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Jarak minimum d; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-02B; Pemakai: B34-02D; bekal: Jarak minimum d. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Parameter linear [n,k,d]_q</h3></summary>
<p><strong>Catatan:</strong> B34-02D — Parameter linear [n,k,d]_q: contoh exact terikat pada B34-02D-EX; fokusnya Kode blok q-ary dengan panjang n dan ukuran M memuat M kata sepanjang n; parameter k hanya bermakna sebagai dimensi bila C linear. Batas kasus: Jangan menyebut k=log_q M sebagai dimensi tanpa asumsi linearitas dan ukuran pangkat q. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Parameter linear [n,k,d]_q.</p>
<h4>Poin bahasan</h4>
  <p>• Parameter linear [n,k,d]_q; • besaran terhitung yang diamati: alphabet_size.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji parameter linear [n,k,d]_q memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Parameter linear [n,k,d]_q, relasi bab diamati keluarannya melalui alphabet_size.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran alphabet_size pada data bab adalah 2. Hitung sebagai latihan dan cocokkan dengan kunci 2; subbab ini membacanya dari sudut Parameter linear [n,k,d]_q. Data bab yang dirujuk: Contoh: The listed code C=[[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]] is binary.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Parameter linear [n,k,d]_q; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-02C; Pemakai: B34-02E; bekal: Parameter linear [n,k,d]_q. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Perbandingan nonlinear dan linear</h3></summary>
<p><strong>Catatan:</strong> B34-02E — Perbandingan nonlinear dan linear: contoh exact terikat pada B34-02E-EX; fokusnya Kode blok q-ary dengan panjang n dan ukuran M memuat M kata sepanjang n; parameter k hanya bermakna sebagai dimensi bila C linear. Batas kasus: Jangan menyebut k=log_q M sebagai dimensi tanpa asumsi linearitas dan ukuran pangkat q. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Perbandingan nonlinear dan linear.</p>
<h4>Poin bahasan</h4>
  <p>• Perbandingan nonlinear dan linear; • pada data bab, yang diperiksa ialah block_length.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Perbandingan nonlinear dan linear adalah subbab yang memeriksa perbandingan nonlinear dan linear dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Perbandingan nonlinear dan linear, relasi bab diamati keluarannya melalui block_length.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan block_length pada data contoh bab. Kunci: 3. Penekanannya terletak pada Perbandingan nonlinear dan linear, bukan pada penggantian data. Data bab yang dirujuk: Contoh: The listed code C=[[0, 0, 0], [0, 1, 1], [1, 0, 1], [1, 1, 0]] is binary.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Perbandingan nonlinear dan linear.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-02D; Pemakai: B34-03A; bekal: Perbandingan nonlinear dan linear. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Bobot dan jarak Hamming</h2></summary>
<p><strong>Catatan:</strong> Bobot Hamming menghitung koordinat tak nol, sedangkan jarak Hamming menghitung posisi koordinat berbeda. Batas bab: Kesamaan jarak dengan bobot selisih memerlukan alfabet dan operasi kata yang dinyatakan. Rujukan: R07-S01, R07-S14.</p>
<details>
<summary><h3>A. Bobot kata biner</h3></summary>
<p><strong>Catatan:</strong> B34-03A — Bobot kata biner: contoh exact terikat pada B34-03A-EX; fokusnya Bobot Hamming menghitung koordinat tak nol, sedangkan jarak Hamming menghitung posisi koordinat berbeda. Batas kasus: Kesamaan jarak dengan bobot selisih memerlukan alfabet dan operasi kata yang dinyatakan. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Bobot kata biner.</p>
<h4>Poin bahasan</h4>
  <p>• Bobot kata biner; • besaran yang diperiksa pada data bab: weight_x.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Bobot kata biner adalah subbab yang memeriksa bobot kata biner dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Bobot kata biner; besaran keluaran yang diamati ialah weight_x.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: x=0111100, y=1110100: wt_H(x)=4, d_H(x,y)=2. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. [Bukti lokal terikat teks: B34-03A-EX]. Latihan: pada data contoh di atas, tentukan nilai weight_x. Kunci: 4. Besaran kedua yang diperiksa pada bab ini ialah distance_xy, bernilai 2 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 2. Satu hal lagi yang hanya ditanyakan di sini: kuadrat dari weight_x pada data bab, yaitu 4²=16 (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Kesamaan jarak dengan bobot selisih memerlukan alfabet dan operasi kata yang dinyatakan. Jangan menyimpulkan Jarak Hamming bukan jarak Euclidean pada representasi digit.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-02E; Pemakai: B34-03B; bekal khas: Bobot kata biner.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Bobot kata q-ary</h3></summary>
<p><strong>Catatan:</strong> B34-03B — Bobot kata q-ary: contoh exact terikat pada B34-03B-EX; fokusnya Bobot Hamming menghitung koordinat tak nol, sedangkan jarak Hamming menghitung posisi koordinat berbeda. Batas kasus: Kesamaan jarak dengan bobot selisih memerlukan alfabet dan operasi kata yang dinyatakan. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Bobot kata q-ary.</p>
<h4>Poin bahasan</h4>
  <p>• Bobot kata q-ary; • besaran terhitung yang diamati: distance_xy.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah bobot kata q-ary; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: distance_xy, dalam rangka Bobot kata q-ary.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui distance_xy=2. Latihan: peroleh kembali distance_xy dari data. Kunci: 2. Yang dibedakan di sini adalah Bobot kata q-ary. Data bab yang dirujuk: Contoh: x=0111100, y=1110100: wt_H(x)=4, d_H(x,y)=2. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Bobot kata q-ary.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-03A; Pemakai: B34-03C; bekal: Bobot kata q-ary. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Jarak sebagai bobot selisih</h3></summary>
<p><strong>Catatan:</strong> B34-03C — Jarak sebagai bobot selisih: contoh exact terikat pada B34-03C-EX; fokusnya Bobot Hamming menghitung koordinat tak nol, sedangkan jarak Hamming menghitung posisi koordinat berbeda. Batas kasus: Kesamaan jarak dengan bobot selisih memerlukan alfabet dan operasi kata yang dinyatakan. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Jarak sebagai bobot selisih.</p>
<h4>Poin bahasan</h4>
  <p>• Jarak sebagai bobot selisih; • besaran yang diperiksa pada data bab: weight_x.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini jarak sebagai bobot selisih diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Jarak sebagai bobot selisih, relasi bab menghasilkan besaran weight_x yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui weight_x, yang bernilai 4; latihan meminta pembaca memverifikasi angka itu dari data, kunci 4. Data bab yang dirujuk: Contoh: x=0111100, y=1110100: wt_H(x)=4, d_H(x,y)=2. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Jarak sebagai bobot selisih: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-03B; Pemakai: B34-03D; bekal: Jarak sebagai bobot selisih. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Invariansi translasi jarak</h3></summary>
<p><strong>Catatan:</strong> B34-03D — Invariansi translasi jarak: contoh exact terikat pada B34-03D-EX; fokusnya Bobot Hamming menghitung koordinat tak nol, sedangkan jarak Hamming menghitung posisi koordinat berbeda. Batas kasus: Kesamaan jarak dengan bobot selisih memerlukan alfabet dan operasi kata yang dinyatakan. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Invariansi translasi jarak.</p>
<h4>Poin bahasan</h4>
  <p>• Invariansi translasi jarak; • besaran yang diperiksa pada data bab: distance_xy.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: invariansi translasi jarak, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Invariansi translasi jarak; besaran keluaran yang diamati ialah distance_xy.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, distance_xy bernilai 2. Sebagai latihan, hitunglah distance_xy dari data itu; kunci 2. Fokusnya ialah Invariansi translasi jarak. Data bab yang dirujuk: Contoh: x=0111100, y=1110100: wt_H(x)=4, d_H(x,y)=2. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Invariansi translasi jarak dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-03C; Pemakai: B34-03E; bekal: Invariansi translasi jarak. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Segitiga untuk jarak Hamming</h3></summary>
<p><strong>Catatan:</strong> B34-03E — Segitiga untuk jarak Hamming: contoh exact terikat pada B34-03E-EX; fokusnya Bobot Hamming menghitung koordinat tak nol, sedangkan jarak Hamming menghitung posisi koordinat berbeda. Batas kasus: Kesamaan jarak dengan bobot selisih memerlukan alfabet dan operasi kata yang dinyatakan. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Segitiga untuk jarak Hamming.</p>
<h4>Poin bahasan</h4>
  <p>• Segitiga untuk jarak Hamming; • besaran terhitung yang diamati: weight_x.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji segitiga untuk jarak Hamming memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: weight_x, dalam rangka Segitiga untuk jarak Hamming.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran weight_x pada data bab adalah 4. Hitung sebagai latihan dan cocokkan dengan kunci 4; subbab ini membacanya dari sudut Segitiga untuk jarak Hamming. Data bab yang dirujuk: Contoh: x=0111100, y=1110100: wt_H(x)=4, d_H(x,y)=2. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Segitiga untuk jarak Hamming: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-03D; Pemakai: B34-04A; bekal: Segitiga untuk jarak Hamming. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Deteksi dan koreksi dari jarak minimum</h2></summary>
<p><strong>Catatan:</strong> Jarak minimum d_min menentukan pemisahan kata; koreksi semua pola hingga t error dijamin bila 2t&lt;d_min. Batas bab: Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Rujukan: R07-S01.</p>
<details>
<summary><h3>A. Syarat koreksi radius t</h3></summary>
<p><strong>Catatan:</strong> B34-04A — Syarat koreksi radius t: contoh exact terikat pada B34-04A-EX; fokusnya Jarak minimum d_min menentukan pemisahan kata; koreksi semua pola hingga t error dijamin bila 2t&lt;d_min. Batas kasus: Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Syarat koreksi radius t.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat koreksi radius t; • besaran yang diperiksa pada data bab: weight_x.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syarat koreksi radius t adalah subbab yang memeriksa syarat koreksi radius t dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Syarat koreksi radius t; besaran keluaran yang diamati ialah weight_x.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: x=1001111, y=0011001: wt_H(x)=5, d_H(x,y)=4. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. [Bukti lokal terikat teks: B34-04A-EX]. Latihan: pada data contoh di atas, tentukan nilai weight_x. Kunci: 5. Besaran kedua yang diperiksa pada bab ini ialah distance_xy, bernilai 4 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 4. Pembeda latihan subbab ini: dua kali distance_xy pada data bab, terhitung 2×4=8 (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Jangan menyimpulkan Kode yang mendeteksi t error tidak otomatis mengoreksi t error.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-03E; Pemakai: B34-04B; bekal khas: Syarat koreksi radius t.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Syarat deteksi radius s</h3></summary>
<p><strong>Catatan:</strong> B34-04B — Syarat deteksi radius s: contoh exact terikat pada B34-04B-EX; fokusnya Jarak minimum d_min menentukan pemisahan kata; koreksi semua pola hingga t error dijamin bila 2t&lt;d_min. Batas kasus: Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Syarat deteksi radius s.</p>
<h4>Poin bahasan</h4>
  <p>• Syarat deteksi radius s; • keluaran data bab yang ditanyakan: distance_xy.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: syarat deteksi radius s, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Syarat deteksi radius s dan mengamati distance_xy.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: distance_xy=4, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan distance_xy sendiri, dengan perhatian khusus pada Syarat deteksi radius s. Data bab yang dirujuk: Contoh: x=1001111, y=0011001: wt_H(x)=5, d_H(x,y)=4. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Syarat deteksi radius s; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-04A; Pemakai: B34-04C; bekal: Syarat deteksi radius s. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Bola Hamming yang terpisah</h3></summary>
<p><strong>Catatan:</strong> B34-04C — Bola Hamming yang terpisah: contoh exact terikat pada B34-04C-EX; fokusnya Jarak minimum d_min menentukan pemisahan kata; koreksi semua pola hingga t error dijamin bila 2t&lt;d_min. Batas kasus: Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Bola Hamming yang terpisah.</p>
<h4>Poin bahasan</h4>
  <p>• Bola Hamming yang terpisah; • keluaran data bab yang ditanyakan: weight_x.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Bola Hamming yang terpisah adalah subbab yang memeriksa bola Hamming yang terpisah dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Bola Hamming yang terpisah; besaran keluaran yang diamati ialah weight_x.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui weight_x=5. Latihan: peroleh kembali weight_x dari data. Kunci: 5. Yang dibedakan di sini adalah Bola Hamming yang terpisah. Data bab yang dirujuk: Contoh: x=1001111, y=0011001: wt_H(x)=5, d_H(x,y)=4. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Bola Hamming yang terpisah: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-04B; Pemakai: B34-04D; bekal: Bola Hamming yang terpisah. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Nearest-neighbor dan tie</h3></summary>
<p><strong>Catatan:</strong> B34-04D — Nearest-neighbor dan tie: contoh exact terikat pada B34-04D-EX; fokusnya Jarak minimum d_min menentukan pemisahan kata; koreksi semua pola hingga t error dijamin bila 2t&lt;d_min. Batas kasus: Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Nearest-neighbor dan tie.</p>
<h4>Poin bahasan</h4>
  <p>• Nearest-neighbor dan tie; • besaran terhitung yang diamati: distance_xy.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Nearest-neighbor dan tie adalah subbab yang memeriksa nearest-neighbor dan tie dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: distance_xy, dalam rangka Nearest-neighbor dan tie.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui distance_xy, yang bernilai 4; latihan meminta pembaca memverifikasi angka itu dari data, kunci 4. Data bab yang dirujuk: Contoh: x=1001111, y=0011001: wt_H(x)=5, d_H(x,y)=4. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Nearest-neighbor dan tie dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-04C; Pemakai: B34-04E; bekal: Nearest-neighbor dan tie. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Sertifikat jarak minimum</h3></summary>
<p><strong>Catatan:</strong> B34-04E — Sertifikat jarak minimum: contoh exact terikat pada B34-04E-EX; fokusnya Jarak minimum d_min menentukan pemisahan kata; koreksi semua pola hingga t error dijamin bila 2t&lt;d_min. Batas kasus: Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Sertifikat jarak minimum.</p>
<h4>Poin bahasan</h4>
  <p>• Sertifikat jarak minimum; • pada data bab, yang diperiksa ialah weight_x.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji sertifikat jarak minimum memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Sertifikat jarak minimum; besaran keluaran yang diamati ialah weight_x.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, weight_x bernilai 5. Sebagai latihan, hitunglah weight_x dari data itu; kunci 5. Fokusnya ialah Sertifikat jarak minimum. Data bab yang dirujuk: Contoh: x=1001111, y=0011001: wt_H(x)=5, d_H(x,y)=4. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Sertifikat jarak minimum.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-04D; Pemakai: B34-04F; bekal: Sertifikat jarak minimum. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>F. Batas radius koreksi unik t_max=floor((d_min−1)/2)</h3></summary>
<p><strong>Catatan:</strong> B34-04F — Batas radius koreksi unik t_max=floor((d_min−1)/2): contoh exact terikat pada B34-04F-EX; fokusnya Jarak minimum d_min menentukan pemisahan kata; koreksi semua pola hingga t error dijamin bila 2t&lt;d_min. Batas kasus: Jaminan berlaku untuk semua pola bobot yang dibatasi; bukan probabilitas kanal atau kinerja decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menguji kondisi tepi dan tandingan untuk dalam lingkup Batas radius koreksi unik t_max=floor((d_min−1)/2).</p>
<h4>Poin bahasan</h4>
  <p>• Batas radius koreksi unik t_max=floor((d_min−1)/2); • besaran terhitung yang diamati: distance_xy.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas radius koreksi unik t_max=floor((d_min−1)/2) memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Batas radius koreksi unik t_max=floor((d_min−1)/2), relasi bab menghasilkan besaran distance_xy yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran distance_xy pada data bab adalah 4. Hitung sebagai latihan dan cocokkan dengan kunci 4; subbab ini membacanya dari sudut Batas radius koreksi unik t_max=floor((d_min−1)/2). Data bab yang dirujuk: Contoh: x=1001111, y=0011001: wt_H(x)=5, d_H(x,y)=4. Pemeriksaan eksak: Direct coordinate count on seven binary symbols. . Latihan: pada data.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Batas radius koreksi unik t_max=floor((d_min−1)/2); batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-04E; Pemakai: B34-05A; bekal: Batas radius koreksi unik t_max=floor((d_min−1)/2). Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Kode linear sebagai subruang</h2></summary>
<p><strong>Catatan:</strong> Kode linear q-ary adalah subruang F_q^n; karena itu ia tertutup terhadap penjumlahan dan perkalian skalar. Batas bab: Aksioma subruang memakai field F_q dan operasi koordinat yang sama. Rujukan: R07-S01, R07-S14.</p>
<details>
<summary><h3>A. Uji penutupan penjumlahan</h3></summary>
<p><strong>Catatan:</strong> B34-05A — Uji penutupan penjumlahan: contoh exact terikat pada B34-05A-EX; fokusnya Kode linear q-ary adalah subruang F_q^n; karena itu ia tertutup terhadap penjumlahan dan perkalian skalar. Batas kasus: Aksioma subruang memakai field F_q dan operasi koordinat yang sama. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Uji penutupan penjumlahan.</p>
<h4>Poin bahasan</h4>
  <p>• Uji penutupan penjumlahan; • besaran yang diperiksa pada data bab: dimension.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Uji penutupan penjumlahan adalah subbab yang memeriksa uji penutupan penjumlahan dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Uji penutupan penjumlahan; besaran keluaran yang diamati ialah dimension.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: The kernel code has dimension 4 and 16 words; [1, 1, 0, 0, 1, 1, 0]+[1, 1, 0, 1, 0, 0, 1]=[0, 0, 0, 1, 1, 1, 1] remains in C, and scalar checks 0x=0, 1x=x hold. Pemeriksaan eksak: Enumerate the row-space kernel and verify the displayed closure operations over F_2. [Bukti lokal terikat teks: B34-05A-EX]. Latihan: pada data contoh di atas, tentukan nilai dimension. Kunci: 4. Besaran kedua yang diperiksa pada bab ini ialah code_size, bernilai 16 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 16.</p>
<h4>Batas Cakupan</h4>
  <p>Aksioma subruang memakai field F_q dan operasi koordinat yang sama. Jangan menyimpulkan Linear code tidak berarti setiap encoder yang ditulis sebagai matriks sudah injektif.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-04F; Pemakai: B34-05B; bekal khas: Uji penutupan penjumlahan.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Uji penutupan skalar</h3></summary>
<p><strong>Catatan:</strong> B34-05B — Uji penutupan skalar: contoh exact terikat pada B34-05B-EX; fokusnya Kode linear q-ary adalah subruang F_q^n; karena itu ia tertutup terhadap penjumlahan dan perkalian skalar. Batas kasus: Aksioma subruang memakai field F_q dan operasi koordinat yang sama. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Uji penutupan skalar.</p>
<h4>Poin bahasan</h4>
  <p>• Uji penutupan skalar; • pada data bab, yang diperiksa ialah code_size.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji uji penutupan skalar memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Uji penutupan skalar dan mengamati code_size.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, code_size terhitung 16. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Uji penutupan skalar. Data bab yang dirujuk: Contoh: The kernel code has dimension 4 and 16 words; [1, 1, 0, 0, 1, 1, 0]+[1, 1,. Sebagai pembeda dari subbab pasangannya, subbab ini menanyakan scalar_0_closed yang bernilai ya pada data bab (kunci: ya).</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Uji penutupan skalar.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-05A; Pemakai: B34-05C; bekal: Uji penutupan skalar. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Dimensi code linear</h3></summary>
<p><strong>Catatan:</strong> B34-05C — Dimensi code linear: contoh exact terikat pada B34-05C-EX; fokusnya Kode linear q-ary adalah subruang F_q^n; karena itu ia tertutup terhadap penjumlahan dan perkalian skalar. Batas kasus: Aksioma subruang memakai field F_q dan operasi koordinat yang sama. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Dimensi code linear.</p>
<h4>Poin bahasan</h4>
  <p>• Dimensi code linear; • besaran yang diperiksa pada data bab: zero_in_code.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji dimensi code linear memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Dimensi code linear dan mengamati zero_in_code.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: zero_in_code=ya, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan zero_in_code sendiri, dengan perhatian khusus pada Dimensi code linear. Data bab yang dirujuk: Contoh: The kernel code has dimension 4 and 16 words; [1, 1, 0, 0, 1, 1, 0]+[1, 1,. Ciri latihan subbab ini terletak pada scalar_1_closed: data bab memberi ya; kunci yang dicocokkan ialah ya.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Dimensi code linear.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-05B; Pemakai: B34-05D; bekal: Dimensi code linear. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Kardinalitas q^k</h3></summary>
<p><strong>Catatan:</strong> B34-05D — Kardinalitas q^k: contoh exact terikat pada B34-05D-EX; fokusnya Kode linear q-ary adalah subruang F_q^n; karena itu ia tertutup terhadap penjumlahan dan perkalian skalar. Batas kasus: Aksioma subruang memakai field F_q dan operasi koordinat yang sama. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Kardinalitas q^k.</p>
<h4>Poin bahasan</h4>
  <p>• Kardinalitas q^k; • besaran yang diperiksa pada data bab: addition_closed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah kardinalitas q^k; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Kardinalitas q^k, relasi bab menghasilkan besaran addition_closed yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui addition_closed=ya. Latihan: peroleh kembali addition_closed dari data. Kunci: ya. Yang dibedakan di sini adalah Kardinalitas q^k. Data bab yang dirujuk: Contoh: The kernel code has dimension 4 and 16 words; [1, 1, 0, 0, 1, 1, 0]+[1, 1,.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Kardinalitas q^k dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-05C; Pemakai: B34-05E; bekal: Kardinalitas q^k. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Kode linear dibanding subset umum</h3></summary>
<p><strong>Catatan:</strong> B34-05E — Kode linear dibanding subset umum: contoh exact terikat pada B34-05E-EX; fokusnya Kode linear q-ary adalah subruang F_q^n; karena itu ia tertutup terhadap penjumlahan dan perkalian skalar. Batas kasus: Aksioma subruang memakai field F_q dan operasi koordinat yang sama. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Kode linear dibanding subset umum.</p>
<h4>Poin bahasan</h4>
  <p>• Kode linear dibanding subset umum; • keluaran data bab yang ditanyakan: scalar_0_closed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kode linear dibanding subset umum adalah subbab yang memeriksa kode linear dibanding subset umum dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Kode linear dibanding subset umum, relasi bab diamati keluarannya melalui scalar_0_closed.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui scalar_0_closed, yang bernilai ya; latihan meminta pembaca memverifikasi angka itu dari data, kunci ya. Data bab yang dirujuk: Contoh: The kernel code has dimension 4 and 16 words; [1, 1, 0, 0, 1, 1, 0]+[1, 1,.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Kode linear dibanding subset umum.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-05D; Pemakai: B34-06A; bekal: Kode linear dibanding subset umum. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Matriks generator dan encoding</h2></summary>
<p><strong>Catatan:</strong> Baris-baris matriks generator G merentang code linear; encoding pesan baris m dapat ditulis c=mG. Batas bab: Representasi pesan mG injektif bila baris G bebas linear. Rujukan: R07-S01, R07-S14.</p>
<details>
<summary><h3>A. Ruang baris generator</h3></summary>
<p><strong>Catatan:</strong> B34-06A — Ruang baris generator: contoh exact terikat pada B34-06A-EX; fokusnya Baris-baris matriks generator G merentang code linear; encoding pesan baris m dapat ditulis c=mG. Batas kasus: Representasi pesan mG injektif bila baris G bebas linear. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Ruang baris generator.</p>
<h4>Poin bahasan</h4>
  <p>• Ruang baris generator; • besaran yang diperiksa pada data bab: banyaknya entri syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Ruang baris generator adalah subbab yang memeriksa ruang baris generator dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Ruang baris generator; besaran keluaran yang diamati ialah banyaknya entri syndrome_received.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan banyaknya entri syndrome_received senilai 3; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Ruang baris generator. Besaran kedua yang diperiksa pada bab ini ialah syndrome_error, bernilai [1, 1, 1] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [1, 1, 1].</p>
<h4>Batas Cakupan</h4>
  <p>Representasi pesan mG injektif bila baris G bebas linear. Jangan menyimpulkan Jumlah baris G tidak sama dengan dimensi jika barisnya bergantung.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-05E; Pemakai: B34-06B; bekal khas: Ruang baris generator.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Peringkat dan dimensi</h3></summary>
<p><strong>Catatan:</strong> B34-06B — Peringkat dan dimensi: contoh exact terikat pada B34-06B-EX; fokusnya Baris-baris matriks generator G merentang code linear; encoding pesan baris m dapat ditulis c=mG. Batas kasus: Representasi pesan mG injektif bila baris G bebas linear. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Peringkat dan dimensi.</p>
<h4>Poin bahasan</h4>
  <p>• Peringkat dan dimensi; • besaran terhitung yang diamati: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji peringkat dan dimensi memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Peringkat dan dimensi, relasi bab menghasilkan besaran syndrome_error yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai syndrome_error yang sah pada contoh bab: [1, 1, 1]. Pembaca menghitungnya sebagai latihan (kunci [1, 1, 1]) sambil menelaah Peringkat dan dimensi. Data bab yang dirujuk: Contoh bab memberikan banyaknya entri syndrome_received senilai 3; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Peringkat dan dimensi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-06A; Pemakai: B34-06C; bekal: Peringkat dan dimensi. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Encoding mG</h3></summary>
<p><strong>Catatan:</strong> B34-06C — Encoding mG: contoh exact terikat pada B34-06C-EX; fokusnya Baris-baris matriks generator G merentang code linear; encoding pesan baris m dapat ditulis c=mG. Batas kasus: Representasi pesan mG injektif bila baris G bebas linear. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Encoding mG.</p>
<h4>Poin bahasan</h4>
  <p>• Encoding mG; • besaran terhitung yang diamati: codeword_syndrome.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji encoding mG memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: codeword_syndrome, dalam rangka Encoding mG.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, codeword_syndrome terhitung [0, 0, 0]. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Encoding mG. Data bab yang dirujuk: Contoh bab memberikan banyaknya entri syndrome_received senilai 3; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Encoding mG; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-06B; Pemakai: B34-06D; bekal: Encoding mG. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Kernel encoder</h3></summary>
<p><strong>Catatan:</strong> B34-06D — Kernel encoder: contoh exact terikat pada B34-06D-EX; fokusnya Baris-baris matriks generator G merentang code linear; encoding pesan baris m dapat ditulis c=mG. Batas kasus: Representasi pesan mG injektif bila baris G bebas linear. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Kernel encoder.</p>
<h4>Poin bahasan</h4>
  <p>• Kernel encoder; • besaran yang diperiksa pada data bab: syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah kernel encoder; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Kernel encoder, relasi bab diamati keluarannya melalui syndrome_received.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: syndrome_received=[1, 1, 1], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan syndrome_received sendiri, dengan perhatian khusus pada Kernel encoder. Data bab yang dirujuk: Contoh bab memberikan banyaknya entri syndrome_received senilai 3; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Kernel encoder; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-06C; Pemakai: B34-06E; bekal: Kernel encoder. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Perubahan basis baris</h3></summary>
<p><strong>Catatan:</strong> B34-06E — Perubahan basis baris: contoh exact terikat pada B34-06E-EX; fokusnya Baris-baris matriks generator G merentang code linear; encoding pesan baris m dapat ditulis c=mG. Batas kasus: Representasi pesan mG injektif bila baris G bebas linear. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Perubahan basis baris.</p>
<h4>Poin bahasan</h4>
  <p>• Perubahan basis baris; • keluaran data bab yang ditanyakan: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji perubahan basis baris memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Perubahan basis baris, relasi bab diamati keluarannya melalui syndrome_error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui syndrome_error=[1, 1, 1]. Latihan: peroleh kembali syndrome_error dari data. Kunci: [1, 1, 1]. Yang dibedakan di sini adalah Perubahan basis baris. Data bab yang dirujuk: Contoh bab memberikan banyaknya entri syndrome_received senilai 3; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Perubahan basis baris; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-06D; Pemakai: B34-07A; bekal: Perubahan basis baris. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Bentuk sistematik dan pemulihan pesan</h2></summary>
<p><strong>Catatan:</strong> Bentuk sistematik menempatkan koordinat pesan eksplisit, misalnya G=[I_k|P], jika row operations serta permutasi koordinat mengizinkan bentuk itu. Batas bab: Tidak setiap susunan koordinat memberi blok identitas tanpa operasi/permutasi yang sesuai. Rujukan: R07-S01, R07-S14.</p>
<details>
<summary><h3>A. Blok identitas pada G</h3></summary>
<p><strong>Catatan:</strong> B34-07A — Blok identitas pada G: contoh exact terikat pada B34-07A-EX; fokusnya Bentuk sistematik menempatkan koordinat pesan eksplisit, misalnya G=[I_k|P], jika row operations serta permutasi koordinat mengizinkan bentuk itu. Batas kasus: Tidak setiap susunan koordinat memberi blok identitas tanpa operasi/permutasi yang sesuai. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Blok identitas pada G.</p>
<h4>Poin bahasan</h4>
  <p>• Blok identitas pada G; • besaran yang diperiksa pada data bab: data_block_is_identity.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Blok identitas pada G adalah subbab yang memeriksa blok identitas pada G dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Blok identitas pada G; besaran keluaran yang diamati ialah data_block_is_identity.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: With parity positions [1,2,4] and message positions [3,5,6,7], the data block of G is [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]; every row satisfies Hc^T=0. Pemeriksaan eksak: Exact binary elimination using the displayed parity-check matrix; coordinate permutation is stated explicitly. [Bukti lokal terikat teks: B34-07A-EX]. Latihan: pada data contoh di atas, apakah data_block_is_identity bernilai benar? Kunci: ya. Besaran kedua yang diperiksa pada bab ini ialah message_positions_1based, bernilai [3, 5, 6, 7] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [3, 5, 6, 7].</p>
<h4>Batas Cakupan</h4>
  <p>Tidak setiap susunan koordinat memberi blok identitas tanpa operasi/permutasi yang sesuai. Jangan menyimpulkan Mengubah baris G menjaga row space, tetapi mengubah kolom dapat mengubah urutan koordinat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-06E; Pemakai: B34-07B; bekal khas: Blok identitas pada G.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Penyusunan koordinat pesan</h3></summary>
<p><strong>Catatan:</strong> B34-07B — Penyusunan koordinat pesan: contoh exact terikat pada B34-07B-EX; fokusnya Bentuk sistematik menempatkan koordinat pesan eksplisit, misalnya G=[I_k|P], jika row operations serta permutasi koordinat mengizinkan bentuk itu. Batas kasus: Tidak setiap susunan koordinat memberi blok identitas tanpa operasi/permutasi yang sesuai. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Penyusunan koordinat pesan.</p>
<h4>Poin bahasan</h4>
  <p>• Penyusunan koordinat pesan; • besaran terhitung yang diamati: message_positions_1based.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Penyusunan koordinat pesan adalah subbab yang memeriksa penyusunan koordinat pesan dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Penyusunan koordinat pesan dan mengamati message_positions_1based.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan message_positions_1based senilai [3, 5, 6, 7]; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Penyusunan koordinat pesan. Data bab yang dirujuk: Contoh: With parity positions [1,2,4] and message positions [3,5,6,7], the data block of G is [[1, 0, 0,.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Penyusunan koordinat pesan.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-07A; Pemakai: B34-07C; bekal: Penyusunan koordinat pesan. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Reduksi baris ekuivalen</h3></summary>
<p><strong>Catatan:</strong> B34-07C — Reduksi baris ekuivalen: contoh exact terikat pada B34-07C-EX; fokusnya Bentuk sistematik menempatkan koordinat pesan eksplisit, misalnya G=[I_k|P], jika row operations serta permutasi koordinat mengizinkan bentuk itu. Batas kasus: Tidak setiap susunan koordinat memberi blok identitas tanpa operasi/permutasi yang sesuai. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Reduksi baris ekuivalen.</p>
<h4>Poin bahasan</h4>
  <p>• Reduksi baris ekuivalen; • besaran terhitung yang diamati: data_block_is_identity.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah reduksi baris ekuivalen; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Reduksi baris ekuivalen, relasi bab menghasilkan besaran data_block_is_identity yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai data_block_is_identity yang sah pada contoh bab: ya. Pembaca menghitungnya sebagai latihan (kunci ya) sambil menelaah Reduksi baris ekuivalen. Data bab yang dirujuk: Contoh: With parity positions [1,2,4] and message positions [3,5,6,7], the data block of G is [[1, 0, 0,.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Reduksi baris ekuivalen.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-07B; Pemakai: B34-07D; bekal: Reduksi baris ekuivalen. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Permutasi koordinat</h3></summary>
<p><strong>Catatan:</strong> B34-07D — Permutasi koordinat: contoh exact terikat pada B34-07D-EX; fokusnya Bentuk sistematik menempatkan koordinat pesan eksplisit, misalnya G=[I_k|P], jika row operations serta permutasi koordinat mengizinkan bentuk itu. Batas kasus: Tidak setiap susunan koordinat memberi blok identitas tanpa operasi/permutasi yang sesuai. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Permutasi koordinat.</p>
<h4>Poin bahasan</h4>
  <p>• Permutasi koordinat; • besaran terhitung yang diamati: all_generator_rows_in_kernel.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah permutasi koordinat; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Permutasi koordinat, relasi bab menghasilkan besaran all_generator_rows_in_kernel yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, all_generator_rows_in_kernel terhitung ya. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Permutasi koordinat. Data bab yang dirujuk: Contoh: With parity positions [1,2,4] and message positions [3,5,6,7], the data block of G is [[1, 0, 0,.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Permutasi koordinat; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-07C; Pemakai: B34-07E; bekal: Permutasi koordinat. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Batas bentuk sistematik</h3></summary>
<p><strong>Catatan:</strong> B34-07E — Batas bentuk sistematik: contoh exact terikat pada B34-07E-EX; fokusnya Bentuk sistematik menempatkan koordinat pesan eksplisit, misalnya G=[I_k|P], jika row operations serta permutasi koordinat mengizinkan bentuk itu. Batas kasus: Tidak setiap susunan koordinat memberi blok identitas tanpa operasi/permutasi yang sesuai. Rujukan: R07-S01, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas bentuk sistematik.</p>
<h4>Poin bahasan</h4>
  <p>• Batas bentuk sistematik; • besaran yang diperiksa pada data bab: pivot_positions_1based.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah batas bentuk sistematik; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: pivot_positions_1based, dalam rangka Batas bentuk sistematik.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: pivot_positions_1based=[1, 2, 4], diperoleh dari contoh bersama bab. Pembaca diminta menurunkan pivot_positions_1based sendiri, dengan perhatian khusus pada Batas bentuk sistematik. Data bab yang dirujuk: Contoh: With parity positions [1,2,4] and message positions [3,5,6,7], the data block of G is [[1, 0, 0,.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Batas bentuk sistematik; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-07D; Pemakai: B34-08A; bekal: Batas bentuk sistematik. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Matriks pemeriksa paritas</h2></summary>
<p><strong>Catatan:</strong> Matriks parity-check H mendeskripsikan code linear sebagai kernel kanan C={c:Hc^T=0}. Batas bab: Rumus rank dan ukuran nullspace mensyaratkan H berperingkat penuh pada konteks yang dinyatakan. Rujukan: R07-S01.</p>
<details>
<summary><h3>A. Kernel matriks H</h3></summary>
<p><strong>Catatan:</strong> B34-08A — Kernel matriks H: contoh exact terikat pada B34-08A-EX; fokusnya Matriks parity-check H mendeskripsikan code linear sebagai kernel kanan C={c:Hc^T=0}. Batas kasus: Rumus rank dan ukuran nullspace mensyaratkan H berperingkat penuh pada konteks yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kernel matriks H.</p>
<h4>Poin bahasan</h4>
  <p>• Kernel matriks H; • besaran yang diperiksa pada data bab: banyaknya entri syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kernel matriks H adalah subbab yang memeriksa kernel matriks H dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Kernel matriks H; besaran keluaran yang diamati ialah banyaknya entri syndrome_received.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan banyaknya entri syndrome_received pada data contoh bab. Kunci: 3. Penekanannya terletak pada Kernel matriks H, bukan pada penggantian data. Besaran kedua yang diperiksa pada bab ini ialah syndrome_error, bernilai [0, 1, 0] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [0, 1, 0].</p>
<h4>Batas Cakupan</h4>
  <p>Rumus rank dan ukuran nullspace mensyaratkan H berperingkat penuh pada konteks yang dinyatakan. Jangan menyimpulkan Hc^T=0 adalah syarat membership, bukan jaminan kata yang diterima bebas error.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-07E; Pemakai: B34-08B; bekal khas: Kernel matriks H.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Pemeriksaan GH^T=0</h3></summary>
<p><strong>Catatan:</strong> B34-08B — Pemeriksaan GH^T=0: contoh exact terikat pada B34-08B-EX; fokusnya Matriks parity-check H mendeskripsikan code linear sebagai kernel kanan C={c:Hc^T=0}. Batas kasus: Rumus rank dan ukuran nullspace mensyaratkan H berperingkat penuh pada konteks yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pemeriksaan GH^T=0.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan GH^T=0; • keluaran data bab yang ditanyakan: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah pemeriksaan GH^T=0; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pemeriksaan GH^T=0 dan mengamati syndrome_error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: syndrome_error. Pada contoh bab nilainya [0, 1, 0] — hitunglah sebagai latihan, kunci [0, 1, 0]. Data bab yang dirujuk: Latihan terhitung: tentukan banyaknya entri syndrome_received pada data contoh bab. Kunci: 3. Penekanannya terletak pada Kernel matriks H,.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Pemeriksaan GH^T=0 dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-08A; Pemakai: B34-08C; bekal: Pemeriksaan GH^T=0. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Rank H dan redundansi</h3></summary>
<p><strong>Catatan:</strong> B34-08C — Rank H dan redundansi: contoh exact terikat pada B34-08C-EX; fokusnya Matriks parity-check H mendeskripsikan code linear sebagai kernel kanan C={c:Hc^T=0}. Batas kasus: Rumus rank dan ukuran nullspace mensyaratkan H berperingkat penuh pada konteks yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Rank H dan redundansi.</p>
<h4>Poin bahasan</h4>
  <p>• Rank H dan redundansi; • besaran terhitung yang diamati: codeword_syndrome.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini rank H dan redundansi diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Rank H dan redundansi, relasi bab diamati keluarannya melalui codeword_syndrome.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan codeword_syndrome senilai [0, 0, 0]; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Rank H dan redundansi. Data bab yang dirujuk: Latihan terhitung: tentukan banyaknya entri syndrome_received pada data contoh bab. Kunci: 3. Penekanannya terletak pada Kernel matriks H,.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Rank H dan redundansi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-08B; Pemakai: B34-08D; bekal: Rank H dan redundansi. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Kolom pemeriksa paritas</h3></summary>
<p><strong>Catatan:</strong> B34-08D — Kolom pemeriksa paritas: contoh exact terikat pada B34-08D-EX; fokusnya Matriks parity-check H mendeskripsikan code linear sebagai kernel kanan C={c:Hc^T=0}. Batas kasus: Rumus rank dan ukuran nullspace mensyaratkan H berperingkat penuh pada konteks yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Kolom pemeriksa paritas.</p>
<h4>Poin bahasan</h4>
  <p>• Kolom pemeriksa paritas; • besaran yang diperiksa pada data bab: syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kolom pemeriksa paritas adalah subbab yang memeriksa kolom pemeriksa paritas dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Kolom pemeriksa paritas, relasi bab menghasilkan besaran syndrome_received yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai syndrome_received yang sah pada contoh bab: [0, 1, 0]. Pembaca menghitungnya sebagai latihan (kunci [0, 1, 0]) sambil menelaah Kolom pemeriksa paritas. Data bab yang dirujuk: Latihan terhitung: tentukan banyaknya entri syndrome_received pada data contoh bab. Kunci: 3. Penekanannya terletak pada Kernel matriks H,.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kolom pemeriksa paritas; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-08C; Pemakai: B34-08E; bekal: Kolom pemeriksa paritas. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Membership sebagai sertifikat</h3></summary>
<p><strong>Catatan:</strong> B34-08E — Membership sebagai sertifikat: contoh exact terikat pada B34-08E-EX; fokusnya Matriks parity-check H mendeskripsikan code linear sebagai kernel kanan C={c:Hc^T=0}. Batas kasus: Rumus rank dan ukuran nullspace mensyaratkan H berperingkat penuh pada konteks yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Membership sebagai sertifikat.</p>
<h4>Poin bahasan</h4>
  <p>• Membership sebagai sertifikat; • besaran yang diperiksa pada data bab: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah membership sebagai sertifikat; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Membership sebagai sertifikat; besaran keluaran yang diamati ialah syndrome_error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, syndrome_error terhitung [0, 1, 0]. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Membership sebagai sertifikat. Data bab yang dirujuk: Latihan terhitung: tentukan banyaknya entri syndrome_received pada data contoh bab. Kunci: 3. Penekanannya terletak pada Kernel matriks H,.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Membership sebagai sertifikat; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-08D; Pemakai: B34-09A; bekal: Membership sebagai sertifikat. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Syndrome sebagai kelas error</h2></summary>
<p><strong>Catatan:</strong> Untuk r=c+e dan Hc^T=0, syndrome Hr^T=He^T bergantung pada error e, bukan codeword c. Batas bab: Syndrome mengidentifikasi kelas coset; tidak selalu menentukan pola error tunggal. Rujukan: R07-S01.</p>
<details>
<summary><h3>A. Syndrome sebuah kata diterima</h3></summary>
<p><strong>Catatan:</strong> B34-09A — Syndrome sebuah kata diterima: contoh exact terikat pada B34-09A-EX; fokusnya Untuk r=c+e dan Hc^T=0, syndrome Hr^T=He^T bergantung pada error e, bukan codeword c. Batas kasus: Syndrome mengidentifikasi kelas coset; tidak selalu menentukan pola error tunggal. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Syndrome sebuah kata diterima.</p>
<h4>Poin bahasan</h4>
  <p>• Syndrome sebuah kata diterima; • besaran yang diperiksa pada data bab: banyaknya entri syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Syndrome sebuah kata diterima adalah subbab yang memeriksa syndrome sebuah kata diterima dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Syndrome sebuah kata diterima; besaran keluaran yang diamati ialah banyaknya entri syndrome_received.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran banyaknya entri syndrome_received pada data bab adalah 3. Hitung sebagai latihan dan cocokkan dengan kunci 3; subbab ini membacanya dari sudut Syndrome sebuah kata diterima. Besaran kedua yang diperiksa pada bab ini ialah syndrome_error, bernilai [1, 1, 0] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [1, 1, 0].</p>
<h4>Batas Cakupan</h4>
  <p>Syndrome mengidentifikasi kelas coset; tidak selalu menentukan pola error tunggal. Jangan menyimpulkan Syndrome nol hanya menyatakan r∈C, tidak membuktikan error tidak terjadi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-08E; Pemakai: B34-09B; bekal khas: Syndrome sebuah kata diterima.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Invariansi terhadap codeword</h3></summary>
<p><strong>Catatan:</strong> B34-09B — Invariansi terhadap codeword: contoh exact terikat pada B34-09B-EX; fokusnya Untuk r=c+e dan Hc^T=0, syndrome Hr^T=He^T bergantung pada error e, bukan codeword c. Batas kasus: Syndrome mengidentifikasi kelas coset; tidak selalu menentukan pola error tunggal. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Invariansi terhadap codeword.</p>
<h4>Poin bahasan</h4>
  <p>• Invariansi terhadap codeword; • besaran terhitung yang diamati: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah invariansi terhadap codeword; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Invariansi terhadap codeword dan mengamati syndrome_error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan syndrome_error pada data contoh bab. Kunci: [1, 1, 0]. Penekanannya terletak pada Invariansi terhadap codeword, bukan pada penggantian data. Data bab yang dirujuk: Besaran banyaknya entri syndrome_received pada data bab adalah 3. Hitung sebagai latihan dan cocokkan dengan kunci 3; subbab.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Invariansi terhadap codeword; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-09A; Pemakai: B34-09C; bekal: Invariansi terhadap codeword. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Kolom H sebagai single-error label</h3></summary>
<p><strong>Catatan:</strong> B34-09C — Kolom H sebagai single-error label: contoh exact terikat pada B34-09C-EX; fokusnya Untuk r=c+e dan Hc^T=0, syndrome Hr^T=He^T bergantung pada error e, bukan codeword c. Batas kasus: Syndrome mengidentifikasi kelas coset; tidak selalu menentukan pola error tunggal. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Kolom H sebagai single-error label.</p>
<h4>Poin bahasan</h4>
  <p>• Kolom H sebagai single-error label; • besaran terhitung yang diamati: codeword_syndrome.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji kolom H sebagai single-error label memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: codeword_syndrome, dalam rangka Kolom H sebagai single-error label.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: codeword_syndrome. Pada contoh bab nilainya [0, 0, 0] — hitunglah sebagai latihan, kunci [0, 0, 0]. Data bab yang dirujuk: Besaran banyaknya entri syndrome_received pada data bab adalah 3. Hitung sebagai latihan dan cocokkan dengan kunci 3; subbab.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kolom H sebagai single-error label; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-09B; Pemakai: B34-09D; bekal: Kolom H sebagai single-error label. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Tabrakan syndrome</h3></summary>
<p><strong>Catatan:</strong> B34-09D — Tabrakan syndrome: contoh exact terikat pada B34-09D-EX; fokusnya Untuk r=c+e dan Hc^T=0, syndrome Hr^T=He^T bergantung pada error e, bukan codeword c. Batas kasus: Syndrome mengidentifikasi kelas coset; tidak selalu menentukan pola error tunggal. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Tabrakan syndrome.</p>
<h4>Poin bahasan</h4>
  <p>• Tabrakan syndrome; • pada data bab, yang diperiksa ialah syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: tabrakan syndrome, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Tabrakan syndrome, relasi bab menghasilkan besaran syndrome_received yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan syndrome_received senilai [1, 1, 0]; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Tabrakan syndrome. Data bab yang dirujuk: Besaran banyaknya entri syndrome_received pada data bab adalah 3. Hitung sebagai latihan dan cocokkan dengan kunci 3; subbab.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Tabrakan syndrome dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-09C; Pemakai: B34-09E; bekal: Tabrakan syndrome. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Makna syndrome nol</h3></summary>
<p><strong>Catatan:</strong> B34-09E — Makna syndrome nol: contoh exact terikat pada B34-09E-EX; fokusnya Untuk r=c+e dan Hc^T=0, syndrome Hr^T=He^T bergantung pada error e, bukan codeword c. Batas kasus: Syndrome mengidentifikasi kelas coset; tidak selalu menentukan pola error tunggal. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Makna syndrome nol.</p>
<h4>Poin bahasan</h4>
  <p>• Makna syndrome nol; • pada data bab, yang diperiksa ialah syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Makna syndrome nol adalah subbab yang memeriksa makna syndrome nol dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Makna syndrome nol, relasi bab menghasilkan besaran syndrome_error yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai syndrome_error yang sah pada contoh bab: [1, 1, 0]. Pembaca menghitungnya sebagai latihan (kunci [1, 1, 0]) sambil menelaah Makna syndrome nol. Data bab yang dirujuk: Besaran banyaknya entri syndrome_received pada data bab adalah 3. Hitung sebagai latihan dan cocokkan dengan kunci 3; subbab.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Makna syndrome nol.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-09D; Pemakai: B34-10A; bekal: Makna syndrome nol. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Coset, coset leader, dan decoding</h2></summary>
<p><strong>Catatan:</strong> Dua kata berada pada coset C yang sama tepat bila selisihnya di C; untuk H full-rank kondisi itu setara dengan syndrome yang sama. Batas bab: Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Rujukan: R07-S01.</p>
<details>
<summary><h3>A. Kesamaan coset dan selisih</h3></summary>
<p><strong>Catatan:</strong> B34-10A — Kesamaan coset dan selisih: contoh exact terikat pada B34-10A-EX; fokusnya Dua kata berada pada coset C yang sama tepat bila selisihnya di C; untuk H full-rank kondisi itu setara dengan syndrome yang sama. Batas kasus: Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kesamaan coset dan selisih.</p>
<h4>Poin bahasan</h4>
  <p>• Kesamaan coset dan selisih; • besaran yang diperiksa pada data bab: banyaknya entri syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kesamaan coset dan selisih adalah subbab yang memeriksa kesamaan coset dan selisih dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Kesamaan coset dan selisih; besaran keluaran yang diamati ialah banyaknya entri syndrome_received.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, banyaknya entri syndrome_received bernilai 3. Sebagai latihan, hitunglah banyaknya entri syndrome_received dari data itu; kunci 3. Fokusnya ialah Kesamaan coset dan selisih. Besaran kedua yang diperiksa pada bab ini ialah syndrome_error, bernilai [0, 0, 1] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [0, 0, 1].</p>
<h4>Batas Cakupan</h4>
  <p>Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Jangan menyimpulkan Coset leader bukan kata kode yang telah dikirim.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-09E; Pemakai: B34-10B; bekal khas: Kesamaan coset dan selisih.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Pemetaan syndrome ke coset</h3></summary>
<p><strong>Catatan:</strong> B34-10B — Pemetaan syndrome ke coset: contoh exact terikat pada B34-10B-EX; fokusnya Dua kata berada pada coset C yang sama tepat bila selisihnya di C; untuk H full-rank kondisi itu setara dengan syndrome yang sama. Batas kasus: Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pemetaan syndrome ke coset.</p>
<h4>Poin bahasan</h4>
  <p>• Pemetaan syndrome ke coset; • besaran yang diperiksa pada data bab: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini pemetaan syndrome ke coset diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Pemetaan syndrome ke coset; besaran keluaran yang diamati ialah syndrome_error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran syndrome_error pada data bab adalah [0, 0, 1]. Hitung sebagai latihan dan cocokkan dengan kunci [0, 0, 1]; subbab ini membacanya dari sudut Pemetaan syndrome ke coset. Data bab yang dirujuk: Pada data contoh bab, banyaknya entri syndrome_received bernilai 3. Sebagai latihan, hitunglah banyaknya entri syndrome_received dari data itu;.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Pemetaan syndrome ke coset; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-10A; Pemakai: B34-10C; bekal: Pemetaan syndrome ke coset. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Pemilihan leader minimum</h3></summary>
<p><strong>Catatan:</strong> B34-10C — Pemilihan leader minimum: contoh exact terikat pada B34-10C-EX; fokusnya Dua kata berada pada coset C yang sama tepat bila selisihnya di C; untuk H full-rank kondisi itu setara dengan syndrome yang sama. Batas kasus: Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pemilihan leader minimum.</p>
<h4>Poin bahasan</h4>
  <p>• Pemilihan leader minimum; • keluaran data bab yang ditanyakan: codeword_syndrome.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemilihan leader minimum adalah subbab yang memeriksa pemilihan leader minimum dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Pemilihan leader minimum, relasi bab menghasilkan besaran codeword_syndrome yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan codeword_syndrome pada data contoh bab. Kunci: [0, 0, 0]. Penekanannya terletak pada Pemilihan leader minimum, bukan pada penggantian data. Data bab yang dirujuk: Pada data contoh bab, banyaknya entri syndrome_received bernilai 3. Sebagai latihan, hitunglah banyaknya entri syndrome_received dari data itu;.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Pemilihan leader minimum; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-10B; Pemakai: B34-10D; bekal: Pemilihan leader minimum. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Koreksi setelah menemukan leader</h3></summary>
<p><strong>Catatan:</strong> B34-10D — Koreksi setelah menemukan leader: contoh exact terikat pada B34-10D-EX; fokusnya Dua kata berada pada coset C yang sama tepat bila selisihnya di C; untuk H full-rank kondisi itu setara dengan syndrome yang sama. Batas kasus: Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Koreksi setelah menemukan leader.</p>
<h4>Poin bahasan</h4>
  <p>• Koreksi setelah menemukan leader; • pada data bab, yang diperiksa ialah syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Koreksi setelah menemukan leader adalah subbab yang memeriksa koreksi setelah menemukan leader dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Koreksi setelah menemukan leader, relasi bab menghasilkan besaran syndrome_received yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: syndrome_received. Pada contoh bab nilainya [0, 0, 1] — hitunglah sebagai latihan, kunci [0, 0, 1]. Data bab yang dirujuk: Pada data contoh bab, banyaknya entri syndrome_received bernilai 3. Sebagai latihan, hitunglah banyaknya entri syndrome_received dari data itu;.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Koreksi setelah menemukan leader: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-10C; Pemakai: B34-10E; bekal: Koreksi setelah menemukan leader. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Batas tabel decoding</h3></summary>
<p><strong>Catatan:</strong> B34-10E — Batas tabel decoding: contoh exact terikat pada B34-10E-EX; fokusnya Dua kata berada pada coset C yang sama tepat bila selisihnya di C; untuk H full-rank kondisi itu setara dengan syndrome yang sama. Batas kasus: Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas tabel decoding.</p>
<h4>Poin bahasan</h4>
  <p>• Batas tabel decoding; • besaran yang diperiksa pada data bab: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini batas tabel decoding diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Batas tabel decoding, relasi bab menghasilkan besaran syndrome_error yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan syndrome_error senilai [0, 0, 1]; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Batas tabel decoding. Data bab yang dirujuk: Pada data contoh bab, banyaknya entri syndrome_received bernilai 3. Sebagai latihan, hitunglah banyaknya entri syndrome_received dari data itu;.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas tabel decoding dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-10D; Pemakai: B34-10F; bekal: Batas tabel decoding. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>F. Tie coset leader dan decoding tidak unik</h3></summary>
<p><strong>Catatan:</strong> B34-10F — Tie coset leader dan decoding tidak unik: contoh exact terikat pada B34-10F-EX; fokusnya Dua kata berada pada coset C yang sama tepat bila selisihnya di C; untuk H full-rank kondisi itu setara dengan syndrome yang sama. Batas kasus: Leader unik hanya bila pilihan minimizer unik; decoding dengan tabel besar dapat tidak praktis. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menguji kondisi tepi dan tandingan untuk dalam lingkup Tie coset leader dan decoding tidak unik.</p>
<h4>Poin bahasan</h4>
  <p>• Tie coset leader dan decoding tidak unik; • besaran yang diperiksa pada data bab: codeword_syndrome.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah tie coset leader dan decoding tidak unik; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Tie coset leader dan decoding tidak unik; besaran keluaran yang diamati ialah codeword_syndrome.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai codeword_syndrome yang sah pada contoh bab: [0, 0, 0]. Pembaca menghitungnya sebagai latihan (kunci [0, 0, 0]) sambil menelaah Tie coset leader dan decoding tidak unik. Data bab yang dirujuk: Pada data contoh bab, banyaknya entri syndrome_received bernilai 3. Sebagai latihan, hitunglah banyaknya entri syndrome_received dari data itu;.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Tie coset leader dan decoding tidak unik dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-10E; Pemakai: B34-11A; bekal: Tie coset leader dan decoding tidak unik. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Batas packing Hamming</h2></summary>
<p><strong>Catatan:</strong> Bola Hamming radius t yang saling lepas mengharuskan |C|Σ_{i=0}^t binom(n,i)(q−1)^i≤q^n. Batas bab: Inequality ini adalah syarat packing; kesamaan tidak otomatis membangun decoder tertentu. Rujukan: R07-S01.</p>
<details>
<summary><h3>A. Ukuran bola radius t</h3></summary>
<p><strong>Catatan:</strong> B34-11A — Ukuran bola radius t: contoh exact terikat pada B34-11A-EX; fokusnya Bola Hamming radius t yang saling lepas mengharuskan |C|Σ_{i=0}^t binom(n,i)(q−1)^i≤q^n. Batas kasus: Inequality ini adalah syarat packing; kesamaan tidak otomatis membangun decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Ukuran bola radius t.</p>
<h4>Poin bahasan</h4>
  <p>• Ukuran bola radius t; • besaran yang diperiksa pada data bab: d_min.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Ukuran bola radius t adalah subbab yang memeriksa ukuran bola radius t dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Ukuran bola radius t; besaran keluaran yang diamati ialah d_min.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For this [7,4,3] kernel, t=1, V_2(7,1)=8, and |C|V_2(7,1)=128≤128. Pemeriksaan eksak: Enumerate the specified kernel, compute d_min and count the radius-one Hamming ball exactly. [Bukti lokal terikat teks: B34-11A-EX]. Latihan: pada data contoh di atas, tentukan nilai d_min. Kunci: 3. Besaran kedua yang diperiksa pada bab ini ialah unique_radius, bernilai 1 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 1.</p>
<h4>Batas Cakupan</h4>
  <p>Inequality ini adalah syarat packing; kesamaan tidak otomatis membangun decoder tertentu. Jangan menyimpulkan Menghitung bola hanya dengan binom(n,t) mengabaikan radius yang lebih kecil dan pilihan simbol nonnol.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-10F; Pemakai: B34-11B; bekal khas: Ukuran bola radius t.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Bola di sekitar codeword</h3></summary>
<p><strong>Catatan:</strong> B34-11B — Bola di sekitar codeword: contoh exact terikat pada B34-11B-EX; fokusnya Bola Hamming radius t yang saling lepas mengharuskan |C|Σ_{i=0}^t binom(n,i)(q−1)^i≤q^n. Batas kasus: Inequality ini adalah syarat packing; kesamaan tidak otomatis membangun decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Bola di sekitar codeword.</p>
<h4>Poin bahasan</h4>
  <p>• Bola di sekitar codeword; • besaran yang diperiksa pada data bab: unique_radius.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji bola di sekitar codeword memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Bola di sekitar codeword; besaran keluaran yang diamati ialah unique_radius.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, unique_radius bernilai 1. Sebagai latihan, hitunglah unique_radius dari data itu; kunci 1. Fokusnya ialah Bola di sekitar codeword. Data bab yang dirujuk: Contoh: For this [7,4,3] kernel, t=1, V_2(7,1)=8, and |C|V_2(7,1)=128≤128. Pemeriksaan eksak: Enumerate the specified kernel, compute d_min and.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Bola di sekitar codeword: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-11A; Pemakai: B34-11C; bekal: Bola di sekitar codeword. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Inequality packing</h3></summary>
<p><strong>Catatan:</strong> B34-11C — Inequality packing: contoh exact terikat pada B34-11C-EX; fokusnya Bola Hamming radius t yang saling lepas mengharuskan |C|Σ_{i=0}^t binom(n,i)(q−1)^i≤q^n. Batas kasus: Inequality ini adalah syarat packing; kesamaan tidak otomatis membangun decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Inequality packing.</p>
<h4>Poin bahasan</h4>
  <p>• Inequality packing; • besaran terhitung yang diamati: code_size.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji inequality packing memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Inequality packing dan mengamati code_size.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran code_size pada data bab adalah 16. Hitung sebagai latihan dan cocokkan dengan kunci 16; subbab ini membacanya dari sudut Inequality packing. Data bab yang dirujuk: Contoh: For this [7,4,3] kernel, t=1, V_2(7,1)=8, and |C|V_2(7,1)=128≤128. Pemeriksaan eksak: Enumerate the specified kernel, compute d_min and.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Inequality packing dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-11B; Pemakai: B34-11D; bekal: Inequality packing. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Kasus kesamaan dan perfect code</h3></summary>
<p><strong>Catatan:</strong> B34-11D — Kasus kesamaan dan perfect code: contoh exact terikat pada B34-11D-EX; fokusnya Bola Hamming radius t yang saling lepas mengharuskan |C|Σ_{i=0}^t binom(n,i)(q−1)^i≤q^n. Batas kasus: Inequality ini adalah syarat packing; kesamaan tidak otomatis membangun decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Kasus kesamaan dan perfect code.</p>
<h4>Poin bahasan</h4>
  <p>• Kasus kesamaan dan perfect code; • besaran terhitung yang diamati: ball_volume.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kasus kesamaan dan perfect code adalah subbab yang memeriksa kasus kesamaan dan perfect code dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Kasus kesamaan dan perfect code; besaran keluaran yang diamati ialah ball_volume.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan ball_volume pada data contoh bab. Kunci: 8. Penekanannya terletak pada Kasus kesamaan dan perfect code, bukan pada penggantian data. Data bab yang dirujuk: Contoh: For this [7,4,3] kernel, t=1, V_2(7,1)=8, and |C|V_2(7,1)=128≤128. Pemeriksaan eksak: Enumerate the specified kernel, compute d_min and.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Kasus kesamaan dan perfect code; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-11C; Pemakai: B34-11E; bekal: Kasus kesamaan dan perfect code. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Keterbatasan bound sebagai perlu-syarat</h3></summary>
<p><strong>Catatan:</strong> B34-11E — Keterbatasan bound sebagai perlu-syarat: contoh exact terikat pada B34-11E-EX; fokusnya Bola Hamming radius t yang saling lepas mengharuskan |C|Σ_{i=0}^t binom(n,i)(q−1)^i≤q^n. Batas kasus: Inequality ini adalah syarat packing; kesamaan tidak otomatis membangun decoder tertentu. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Keterbatasan bound sebagai perlu-syarat.</p>
<h4>Poin bahasan</h4>
  <p>• Keterbatasan bound sebagai perlu-syarat; • keluaran data bab yang ditanyakan: packed_volume.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: keterbatasan bound sebagai perlu-syarat, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: packed_volume, dalam rangka Keterbatasan bound sebagai perlu-syarat.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: packed_volume. Pada contoh bab nilainya 128 — hitunglah sebagai latihan, kunci 128. Data bab yang dirujuk: Contoh: For this [7,4,3] kernel, t=1, V_2(7,1)=8, and |C|V_2(7,1)=128≤128. Pemeriksaan eksak: Enumerate the specified kernel, compute d_min and.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Keterbatasan bound sebagai perlu-syarat: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-11D; Pemakai: B34-12A; bekal: Keterbatasan bound sebagai perlu-syarat. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Kode Hamming biner sebagai sertifikat</h2></summary>
<p><strong>Catatan:</strong> Matriks H berkolom tujuh vektor tak nol berbeda di F_2^3 memberi kode kernel berparameter [7,4,3]. Batas bab: Contoh ini memverifikasi satu kode konkret; bukan bukti setiap kode linear memiliki jarak tiga. Rujukan: R07-S01.</p>
<details>
<summary><h3>A. Kolom H sebagai label posisi</h3></summary>
<p><strong>Catatan:</strong> B34-12A — Kolom H sebagai label posisi: contoh exact terikat pada B34-12A-EX; fokusnya Matriks H berkolom tujuh vektor tak nol berbeda di F_2^3 memberi kode kernel berparameter [7,4,3]. Batas kasus: Contoh ini memverifikasi satu kode konkret; bukan bukti setiap kode linear memiliki jarak tiga. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kolom H sebagai label posisi.</p>
<h4>Poin bahasan</h4>
  <p>• Kolom H sebagai label posisi; • besaran yang diperiksa pada data bab: banyaknya entri syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kolom H sebagai label posisi adalah subbab yang memeriksa kolom H sebagai label posisi dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Kolom H sebagai label posisi; besaran keluaran yang diamati ialah banyaknya entri syndrome_received.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui banyaknya entri syndrome_received=3. Latihan: peroleh kembali banyaknya entri syndrome_received dari data. Kunci: 3. Yang dibedakan di sini adalah Kolom H sebagai label posisi. Besaran kedua yang diperiksa pada bab ini ialah syndrome_error, bernilai [0, 1, 1] pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci [0, 1, 1].</p>
<h4>Batas Cakupan</h4>
  <p>Contoh ini memverifikasi satu kode konkret; bukan bukti setiap kode linear memiliki jarak tiga. Jangan menyimpulkan Syndrome berbeda untuk satu error tidak membuat semua pola multi-error teridentifikasi.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-11E; Pemakai: B34-12B; bekal khas: Kolom H sebagai label posisi.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Dimensi kernel H</h3></summary>
<p><strong>Catatan:</strong> B34-12B — Dimensi kernel H: contoh exact terikat pada B34-12B-EX; fokusnya Matriks H berkolom tujuh vektor tak nol berbeda di F_2^3 memberi kode kernel berparameter [7,4,3]. Batas kasus: Contoh ini memverifikasi satu kode konkret; bukan bukti setiap kode linear memiliki jarak tiga. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Dimensi kernel H.</p>
<h4>Poin bahasan</h4>
  <p>• Dimensi kernel H; • besaran yang diperiksa pada data bab: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dimensi kernel H adalah subbab yang memeriksa dimensi kernel H dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Dimensi kernel H; besaran keluaran yang diamati ialah syndrome_error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui syndrome_error, yang bernilai [0, 1, 1]; latihan meminta pembaca memverifikasi angka itu dari data, kunci [0, 1, 1]. Data bab yang dirujuk: Dari pemeriksaan contoh bab diketahui banyaknya entri syndrome_received=3. Latihan: peroleh kembali banyaknya entri syndrome_received dari data. Kunci: 3..</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Dimensi kernel H: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-12A; Pemakai: B34-12C; bekal: Dimensi kernel H. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Jarak minimum dari bobot nonnol</h3></summary>
<p><strong>Catatan:</strong> B34-12C — Jarak minimum dari bobot nonnol: contoh exact terikat pada B34-12C-EX; fokusnya Matriks H berkolom tujuh vektor tak nol berbeda di F_2^3 memberi kode kernel berparameter [7,4,3]. Batas kasus: Contoh ini memverifikasi satu kode konkret; bukan bukti setiap kode linear memiliki jarak tiga. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Jarak minimum dari bobot nonnol.</p>
<h4>Poin bahasan</h4>
  <p>• Jarak minimum dari bobot nonnol; • besaran terhitung yang diamati: codeword_syndrome.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah jarak minimum dari bobot nonnol; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Jarak minimum dari bobot nonnol; besaran keluaran yang diamati ialah codeword_syndrome.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, codeword_syndrome bernilai [0, 0, 0]. Sebagai latihan, hitunglah codeword_syndrome dari data itu; kunci [0, 0, 0]. Fokusnya ialah Jarak minimum dari bobot nonnol. Data bab yang dirujuk: Dari pemeriksaan contoh bab diketahui banyaknya entri syndrome_received=3. Latihan: peroleh kembali banyaknya entri syndrome_received dari data. Kunci: 3..</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Jarak minimum dari bobot nonnol.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-12B; Pemakai: B34-12D; bekal: Jarak minimum dari bobot nonnol. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Radius koreksi satu bit</h3></summary>
<p><strong>Catatan:</strong> B34-12D — Radius koreksi satu bit: contoh exact terikat pada B34-12D-EX; fokusnya Matriks H berkolom tujuh vektor tak nol berbeda di F_2^3 memberi kode kernel berparameter [7,4,3]. Batas kasus: Contoh ini memverifikasi satu kode konkret; bukan bukti setiap kode linear memiliki jarak tiga. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Radius koreksi satu bit.</p>
<h4>Poin bahasan</h4>
  <p>• Radius koreksi satu bit; • besaran terhitung yang diamati: syndrome_received.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah radius koreksi satu bit; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Radius koreksi satu bit, relasi bab menghasilkan besaran syndrome_received yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran syndrome_received pada data bab adalah [0, 1, 1]. Hitung sebagai latihan dan cocokkan dengan kunci [0, 1, 1]; subbab ini membacanya dari sudut Radius koreksi satu bit. Data bab yang dirujuk: Dari pemeriksaan contoh bab diketahui banyaknya entri syndrome_received=3. Latihan: peroleh kembali banyaknya entri syndrome_received dari data. Kunci: 3..</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Radius koreksi satu bit: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-12C; Pemakai: B34-12E; bekal: Radius koreksi satu bit. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Kesamaan packing bound</h3></summary>
<p><strong>Catatan:</strong> B34-12E — Kesamaan packing bound: contoh exact terikat pada B34-12E-EX; fokusnya Matriks H berkolom tujuh vektor tak nol berbeda di F_2^3 memberi kode kernel berparameter [7,4,3]. Batas kasus: Contoh ini memverifikasi satu kode konkret; bukan bukti setiap kode linear memiliki jarak tiga. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Kesamaan packing bound.</p>
<h4>Poin bahasan</h4>
  <p>• Kesamaan packing bound; • besaran yang diperiksa pada data bab: syndrome_error.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji kesamaan packing bound memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Kesamaan packing bound dan mengamati syndrome_error.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan syndrome_error pada data contoh bab. Kunci: [0, 1, 1]. Penekanannya terletak pada Kesamaan packing bound, bukan pada penggantian data. Data bab yang dirujuk: Dari pemeriksaan contoh bab diketahui banyaknya entri syndrome_received=3. Latihan: peroleh kembali banyaknya entri syndrome_received dari data. Kunci: 3..</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Kesamaan packing bound: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-12D; Pemakai: B34-13A; bekal: Kesamaan packing bound. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Dual code dan ortogonalitas</h2></summary>
<p><strong>Catatan:</strong> Dual C^⊥ terdiri atas vektor yang hasil kali dalamnya nol terhadap setiap codeword; baris H merepresentasikan elemen dual. Batas bab: Orthogonality dan dimensi memakai hasil kali dalam koordinat atas field yang dinyatakan. Rujukan: R07-S01.</p>
<details>
<summary><h3>A. Definisi orthogonal complement</h3></summary>
<p><strong>Catatan:</strong> B34-13A — Definisi orthogonal complement: contoh exact terikat pada B34-13A-EX; fokusnya Dual C^⊥ terdiri atas vektor yang hasil kali dalamnya nol terhadap setiap codeword; baris H merepresentasikan elemen dual. Batas kasus: Orthogonality dan dimensi memakai hasil kali dalam koordinat atas field yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Definisi orthogonal complement.</p>
<h4>Poin bahasan</h4>
  <p>• Definisi orthogonal complement; • besaran yang diperiksa pada data bab: dim_C.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Definisi orthogonal complement adalah subbab yang memeriksa definisi orthogonal complement dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Definisi orthogonal complement; besaran keluaran yang diamati ialah dim_C.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: For the displayed H, dim C=4, row(H) has 8 words, all checked orthogonal to C; the dimensions sum to 7. Pemeriksaan eksak: Enumerate the binary kernel and row space, then check every displayed row-codeword dot product modulo 2. [Bukti lokal terikat teks: B34-13A-EX]. Latihan: pada data contoh di atas, tentukan nilai dim_C. Kunci: 4. Besaran kedua yang diperiksa pada bab ini ialah dim_dual_from_full_rank_H, bernilai 3 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 3.</p>
<h4>Batas Cakupan</h4>
  <p>Orthogonality dan dimensi memakai hasil kali dalam koordinat atas field yang dinyatakan. Jangan menyimpulkan Dual code bukan komplemen himpunan codeword.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-12E; Pemakai: B34-13B; bekal khas: Definisi orthogonal complement.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Baris H berada di C^⊥</h3></summary>
<p><strong>Catatan:</strong> B34-13B — Baris H berada di C^⊥: contoh exact terikat pada B34-13B-EX; fokusnya Dual C^⊥ terdiri atas vektor yang hasil kali dalamnya nol terhadap setiap codeword; baris H merepresentasikan elemen dual. Batas kasus: Orthogonality dan dimensi memakai hasil kali dalam koordinat atas field yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Baris H berada di C^⊥.</p>
<h4>Poin bahasan</h4>
  <p>• Baris H berada di C^⊥; • besaran yang diperiksa pada data bab: dim_dual_from_full_rank_H.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: baris H berada di C^⊥, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Baris H berada di C^⊥; besaran keluaran yang diamati ialah dim_dual_from_full_rank_H.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui dim_dual_from_full_rank_H=3. Latihan: peroleh kembali dim_dual_from_full_rank_H dari data. Kunci: 3. Yang dibedakan di sini adalah Baris H berada di C^⊥. Data bab yang dirujuk: Contoh: For the displayed H, dim C=4, row(H) has 8 words, all checked orthogonal to C; the dimensions.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Baris H berada di C^⊥.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-13A; Pemakai: B34-13C; bekal: Baris H berada di C^⊥. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Dimensi dual</h3></summary>
<p><strong>Catatan:</strong> B34-13C — Dimensi dual: contoh exact terikat pada B34-13C-EX; fokusnya Dual C^⊥ terdiri atas vektor yang hasil kali dalamnya nol terhadap setiap codeword; baris H merepresentasikan elemen dual. Batas kasus: Orthogonality dan dimensi memakai hasil kali dalam koordinat atas field yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Dimensi dual.</p>
<h4>Poin bahasan</h4>
  <p>• Dimensi dual; • pada data bab, yang diperiksa ialah dual_size.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Dimensi dual adalah subbab yang memeriksa dimensi dual dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: dual_size, dalam rangka Dimensi dual.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui dual_size, yang bernilai 8; latihan meminta pembaca memverifikasi angka itu dari data, kunci 8. Data bab yang dirujuk: Contoh: For the displayed H, dim C=4, row(H) has 8 words, all checked orthogonal to C; the dimensions.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Dimensi dual.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-13B; Pemakai: B34-13D; bekal: Dimensi dual. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Self-orthogonal code</h3></summary>
<p><strong>Catatan:</strong> B34-13D — Self-orthogonal code: contoh exact terikat pada B34-13D-EX; fokusnya Dual C^⊥ terdiri atas vektor yang hasil kali dalamnya nol terhadap setiap codeword; baris H merepresentasikan elemen dual. Batas kasus: Orthogonality dan dimensi memakai hasil kali dalam koordinat atas field yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Self-orthogonal code.</p>
<h4>Poin bahasan</h4>
  <p>• Self-orthogonal code; • besaran terhitung yang diamati: all_H_rows_orthogonal_to_C.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji self-orthogonal code memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Self-orthogonal code dan mengamati all_H_rows_orthogonal_to_C.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, all_H_rows_orthogonal_to_C bernilai ya. Sebagai latihan, hitunglah all_H_rows_orthogonal_to_C dari data itu; kunci ya. Fokusnya ialah Self-orthogonal code. Data bab yang dirujuk: Contoh: For the displayed H, dim C=4, row(H) has 8 words, all checked orthogonal to C; the dimensions.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Self-orthogonal code; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-13C; Pemakai: B34-13E; bekal: Self-orthogonal code. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Beda dual dan set complement</h3></summary>
<p><strong>Catatan:</strong> B34-13E — Beda dual dan set complement: contoh exact terikat pada B34-13E-EX; fokusnya Dual C^⊥ terdiri atas vektor yang hasil kali dalamnya nol terhadap setiap codeword; baris H merepresentasikan elemen dual. Batas kasus: Orthogonality dan dimensi memakai hasil kali dalam koordinat atas field yang dinyatakan. Rujukan: R07-S01.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Beda dual dan set complement.</p>
<h4>Poin bahasan</h4>
  <p>• Beda dual dan set complement; • pada data bab, yang diperiksa ialah dimension_sum.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Beda dual dan set complement adalah subbab yang memeriksa beda dual dan set complement dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Beda dual dan set complement; besaran keluaran yang diamati ialah dimension_sum.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Besaran dimension_sum pada data bab adalah 7. Hitung sebagai latihan dan cocokkan dengan kunci 7; subbab ini membacanya dari sudut Beda dual dan set complement. Data bab yang dirujuk: Contoh: For the displayed H, dim C=4, row(H) has 8 words, all checked orthogonal to C; the dimensions.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Beda dual dan set complement; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-13D; Pemakai: B34-14A; bekal: Beda dual dan set complement. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Cyclic shift dan quotient polynomial ring</h2></summary>
<p><strong>Catatan:</strong> Kata panjang n dipetakan ke polinomial derajat kurang dari n; cyclic shift sesuai perkalian x modulo x^n−1. Batas bab: Identifikasi koefisien dan arah shift harus dinyatakan; siklik berarti tertutup di bawah shift koordinat. Rujukan: R07-S02.</p>
<details>
<summary><h3>A. Pemetaan kata ke polinomial</h3></summary>
<p><strong>Catatan:</strong> B34-14A — Pemetaan kata ke polinomial: contoh exact terikat pada B34-14A-EX; fokusnya Kata panjang n dipetakan ke polinomial derajat kurang dari n; cyclic shift sesuai perkalian x modulo x^n−1. Batas kasus: Identifikasi koefisien dan arah shift harus dinyatakan; siklik berarti tertutup di bawah shift koordinat. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Pemetaan kata ke polinomial.</p>
<h4>Poin bahasan</h4>
  <p>• Pemetaan kata ke polinomial; • besaran yang diperiksa pada data bab: word.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemetaan kata ke polinomial adalah subbab yang memeriksa pemetaan kata ke polinomial dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Pemetaan kata ke polinomial; besaran keluaran yang diamati ialah word.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: m polynomial bits=1110, c=m(x)g(x)=1100010, cyclic shift=1000101 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite enumeration of all 16 messages. [Bukti lokal terikat teks: B34-14A-EX]. Latihan: pada data contoh di atas, apakah shift_in_code bernilai benar? Kunci: ya. Latihan lanjutan subbab ini memakai cyclic_shift: dari data bab diperoleh 1000101. Kunci lanjutan: 1000101. Besaran ini tidak ditanyakan pada subbab tetangga. Besaran kedua yang diperiksa pada bab ini ialah cyclic_shift, bernilai 1000101 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 1000101.</p>
<h4>Batas Cakupan</h4>
  <p>Identifikasi koefisien dan arah shift harus dinyatakan; siklik berarti tertutup di bawah shift koordinat. Jangan menyimpulkan Syarat gcd(n,q)=1 pada implementasi single-root Sage bukan definisi universal kode siklik.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-13E; Pemakai: B34-14B; bekal khas: Pemetaan kata ke polinomial.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Perkalian x modulo x^n−1</h3></summary>
<p><strong>Catatan:</strong> B34-14B — Perkalian x modulo x^n−1: contoh exact terikat pada B34-14B-EX; fokusnya Kata panjang n dipetakan ke polinomial derajat kurang dari n; cyclic shift sesuai perkalian x modulo x^n−1. Batas kasus: Identifikasi koefisien dan arah shift harus dinyatakan; siklik berarti tertutup di bawah shift koordinat. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Perkalian x modulo x^n−1.</p>
<h4>Poin bahasan</h4>
  <p>• Perkalian x modulo x^n−1; • pada data bab, yang diperiksa ialah cyclic_shift.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini perkalian x modulo x^n−1 diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: cyclic_shift, dalam rangka Perkalian x modulo x^n−1.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: cyclic_shift=1000101, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan cyclic_shift sendiri, dengan perhatian khusus pada Perkalian x modulo x^n−1. Data bab yang dirujuk: Contoh: m polynomial bits=1110, c=m(x)g(x)=1100010, cyclic shift=1000101 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Perkalian x modulo x^n−1; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-14A; Pemakai: B34-14C; bekal: Perkalian x modulo x^n−1. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Uji satu cyclic shift</h3></summary>
<p><strong>Catatan:</strong> B34-14C — Uji satu cyclic shift: contoh exact terikat pada B34-14C-EX; fokusnya Kata panjang n dipetakan ke polinomial derajat kurang dari n; cyclic shift sesuai perkalian x modulo x^n−1. Batas kasus: Identifikasi koefisien dan arah shift harus dinyatakan; siklik berarti tertutup di bawah shift koordinat. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Uji satu cyclic shift.</p>
<h4>Poin bahasan</h4>
  <p>• Uji satu cyclic shift; • besaran yang diperiksa pada data bab: shift_in_code.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: uji satu cyclic shift, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Uji satu cyclic shift, relasi bab menghasilkan besaran shift_in_code yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui shift_in_code=ya. Latihan: peroleh kembali shift_in_code dari data. Kunci: ya. Yang dibedakan di sini adalah Uji satu cyclic shift. Data bab yang dirujuk: Contoh: m polynomial bits=1110, c=m(x)g(x)=1100010, cyclic shift=1000101 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Uji satu cyclic shift; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-14B; Pemakai: B34-14D; bekal: Uji satu cyclic shift. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Iterasi shift dan penutupan</h3></summary>
<p><strong>Catatan:</strong> B34-14D — Iterasi shift dan penutupan: contoh exact terikat pada B34-14D-EX; fokusnya Kata panjang n dipetakan ke polinomial derajat kurang dari n; cyclic shift sesuai perkalian x modulo x^n−1. Batas kasus: Identifikasi koefisien dan arah shift harus dinyatakan; siklik berarti tertutup di bawah shift koordinat. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Iterasi shift dan penutupan.</p>
<h4>Poin bahasan</h4>
  <p>• Iterasi shift dan penutupan; • besaran terhitung yang diamati: word.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: iterasi shift dan penutupan, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Iterasi shift dan penutupan; besaran keluaran yang diamati ialah word.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui word, yang bernilai 1100010; latihan meminta pembaca memverifikasi angka itu dari data, kunci 1100010. Data bab yang dirujuk: Contoh: m polynomial bits=1110, c=m(x)g(x)=1100010, cyclic shift=1000101 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Iterasi shift dan penutupan: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-14C; Pemakai: B34-14E; bekal: Iterasi shift dan penutupan. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Batas asumsi single-root software</h3></summary>
<p><strong>Catatan:</strong> B34-14E — Batas asumsi single-root software: contoh exact terikat pada B34-14E-EX; fokusnya Kata panjang n dipetakan ke polinomial derajat kurang dari n; cyclic shift sesuai perkalian x modulo x^n−1. Batas kasus: Identifikasi koefisien dan arah shift harus dinyatakan; siklik berarti tertutup di bawah shift koordinat. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas asumsi single-root software.</p>
<h4>Poin bahasan</h4>
  <p>• Batas asumsi single-root software; • pada data bab, yang diperiksa ialah cyclic_shift.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas asumsi single-root software adalah subbab yang memeriksa batas asumsi single-root software dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Batas asumsi single-root software, relasi bab menghasilkan besaran cyclic_shift yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Pada data contoh bab, cyclic_shift bernilai 1000101. Sebagai latihan, hitunglah cyclic_shift dari data itu; kunci 1000101. Fokusnya ialah Batas asumsi single-root software. Data bab yang dirujuk: Contoh: m polynomial bits=1110, c=m(x)g(x)=1100010, cyclic shift=1000101 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas asumsi single-root software dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-14D; Pemakai: B34-15A; bekal: Batas asumsi single-root software. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Generator polynomial kode siklik</h2></summary>
<p><strong>Catatan:</strong> Di F_q[x]/(x^n−1), code siklik direpresentasikan oleh ideal; generator monik g membagi x^n−1 pada bentuk yang dibahas. Batas bab: Penggunaan formula software harus menyebut finite field dan batas single-root; kasus repeated-root tidak disimpulkan dari contoh. Rujukan: R07-S02.</p>
<details>
<summary><h3>A. Divisibilitas g terhadap x^n−1</h3></summary>
<p><strong>Catatan:</strong> B34-15A — Divisibilitas g terhadap x^n−1: contoh exact terikat pada B34-15A-EX; fokusnya Di F_q[x]/(x^n−1), code siklik direpresentasikan oleh ideal; generator monik g membagi x^n−1 pada bentuk yang dibahas. Batas kasus: Penggunaan formula software harus menyebut finite field dan batas single-root; kasus repeated-root tidak disimpulkan dari contoh. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Divisibilitas g terhadap x^n−1.</p>
<h4>Poin bahasan</h4>
  <p>• Divisibilitas g terhadap x^n−1; • besaran yang diperiksa pada data bab: word.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Divisibilitas g terhadap x^n−1 adalah subbab yang memeriksa divisibilitas g terhadap x^n−1 dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Divisibilitas g terhadap x^n−1; besaran keluaran yang diamati ialah word.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: m polynomial bits=0010, c=m(x)g(x)=0010110, cyclic shift=0101100 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite enumeration of all 16 messages. [Bukti lokal terikat teks: B34-15A-EX]. Latihan: pada data contoh di atas, apakah shift_in_code bernilai benar? Kunci: ya. Satu besaran lain yang menjadi ciri subbab ini adalah cyclic_shift dengan nilai 0101100 pada data bab; cocokan sebagai kunci kedua: 0101100. Besaran kedua yang diperiksa pada bab ini ialah cyclic_shift, bernilai 0101100 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 0101100.</p>
<h4>Batas Cakupan</h4>
  <p>Penggunaan formula software harus menyebut finite field dan batas single-root; kasus repeated-root tidak disimpulkan dari contoh. Jangan menyimpulkan Polinomial sembarang berderajat di bawah n tidak otomatis memberi code siklik berdimensi n−deg g.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-14E; Pemakai: B34-15B; bekal khas: Divisibilitas g terhadap x^n−1.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Normalisasi generator monik</h3></summary>
<p><strong>Catatan:</strong> B34-15B — Normalisasi generator monik: contoh exact terikat pada B34-15B-EX; fokusnya Di F_q[x]/(x^n−1), code siklik direpresentasikan oleh ideal; generator monik g membagi x^n−1 pada bentuk yang dibahas. Batas kasus: Penggunaan formula software harus menyebut finite field dan batas single-root; kasus repeated-root tidak disimpulkan dari contoh. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Normalisasi generator monik.</p>
<h4>Poin bahasan</h4>
  <p>• Normalisasi generator monik; • besaran terhitung yang diamati: cyclic_shift.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Normalisasi generator monik adalah subbab yang memeriksa normalisasi generator monik dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Normalisasi generator monik, relasi bab diamati keluarannya melalui cyclic_shift.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, cyclic_shift terhitung 0101100. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Normalisasi generator monik. Data bab yang dirujuk: Contoh: m polynomial bits=0010, c=m(x)g(x)=0010110, cyclic shift=0101100 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite. Satu hal lagi yang hanya ditanyakan di sini: nilai word pada data bab, yaitu 0010110 (kunci).</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Normalisasi generator monik; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-15A; Pemakai: B34-15C; bekal: Normalisasi generator monik. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Derajat g dan dimensi</h3></summary>
<p><strong>Catatan:</strong> B34-15C — Derajat g dan dimensi: contoh exact terikat pada B34-15C-EX; fokusnya Di F_q[x]/(x^n−1), code siklik direpresentasikan oleh ideal; generator monik g membagi x^n−1 pada bentuk yang dibahas. Batas kasus: Penggunaan formula software harus menyebut finite field dan batas single-root; kasus repeated-root tidak disimpulkan dari contoh. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Derajat g dan dimensi.</p>
<h4>Poin bahasan</h4>
  <p>• Derajat g dan dimensi; • pada data bab, yang diperiksa ialah shift_in_code.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Derajat g dan dimensi adalah subbab yang memeriksa derajat g dan dimensi dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Derajat g dan dimensi dan mengamati shift_in_code.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: shift_in_code=ya, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan shift_in_code sendiri, dengan perhatian khusus pada Derajat g dan dimensi. Data bab yang dirujuk: Contoh: m polynomial bits=0010, c=m(x)g(x)=0010110, cyclic shift=0101100 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Derajat g dan dimensi; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-15B; Pemakai: B34-15D; bekal: Derajat g dan dimensi. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Representasi ideal quotient</h3></summary>
<p><strong>Catatan:</strong> B34-15D — Representasi ideal quotient: contoh exact terikat pada B34-15D-EX; fokusnya Di F_q[x]/(x^n−1), code siklik direpresentasikan oleh ideal; generator monik g membagi x^n−1 pada bentuk yang dibahas. Batas kasus: Penggunaan formula software harus menyebut finite field dan batas single-root; kasus repeated-root tidak disimpulkan dari contoh. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Representasi ideal quotient.</p>
<h4>Poin bahasan</h4>
  <p>• Representasi ideal quotient; • keluaran data bab yang ditanyakan: word.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Representasi ideal quotient adalah subbab yang memeriksa representasi ideal quotient dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Representasi ideal quotient, relasi bab menghasilkan besaran word yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui word=0010110. Latihan: peroleh kembali word dari data. Kunci: 0010110. Yang dibedakan di sini adalah Representasi ideal quotient. Data bab yang dirujuk: Contoh: m polynomial bits=0010, c=m(x)g(x)=0010110, cyclic shift=0101100 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite. Pembaca juga diminta memeriksa shift_in_code; pada data bab hasilnya ya, dan angka itu menjadi kunci kedua subbab ini.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Representasi ideal quotient; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-15C; Pemakai: B34-15E; bekal: Representasi ideal quotient. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Repeated-root sebagai batas</h3></summary>
<p><strong>Catatan:</strong> B34-15E — Repeated-root sebagai batas: contoh exact terikat pada B34-15E-EX; fokusnya Di F_q[x]/(x^n−1), code siklik direpresentasikan oleh ideal; generator monik g membagi x^n−1 pada bentuk yang dibahas. Batas kasus: Penggunaan formula software harus menyebut finite field dan batas single-root; kasus repeated-root tidak disimpulkan dari contoh. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Repeated-root sebagai batas.</p>
<h4>Poin bahasan</h4>
  <p>• Repeated-root sebagai batas; • keluaran data bab yang ditanyakan: cyclic_shift.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji repeated-root sebagai batas memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Repeated-root sebagai batas, relasi bab diamati keluarannya melalui cyclic_shift.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Subbab ini membaca contoh bab melalui cyclic_shift, yang bernilai 0101100; latihan meminta pembaca memverifikasi angka itu dari data, kunci 0101100. Data bab yang dirujuk: Contoh: m polynomial bits=0010, c=m(x)g(x)=0010110, cyclic shift=0101100 belongs to C. Pemeriksaan eksak: Polynomial multiplication over F_2 and finite.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Repeated-root sebagai batas; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-15D; Pemakai: B34-16A; bekal: Repeated-root sebagai batas. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Check polynomial, roots, dan syndrome siklik</h2></summary>
<p><strong>Catatan:</strong> Check polynomial h=(x^n−1)/g menyatakan relasi pembagi; akar generator di extension field dapat dipakai untuk menyajikan defining set. Batas bab: Akar generator harus berada di extension field dan multiplicity tidak boleh diabaikan pada repeated-root cases. Rujukan: R07-S02.</p>
<details>
<summary><h3>A. Identitas generator dan check polynomial</h3></summary>
<p><strong>Catatan:</strong> B34-16A — Identitas generator dan check polynomial: contoh exact terikat pada B34-16A-EX; fokusnya Check polynomial h=(x^n−1)/g menyatakan relasi pembagi; akar generator di extension field dapat dipakai untuk menyajikan defining set. Batas kasus: Akar generator harus berada di extension field dan multiplicity tidak boleh diabaikan pada repeated-root cases. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Identitas generator dan check polynomial.</p>
<h4>Poin bahasan</h4>
  <p>• Identitas generator dan check polynomial; • besaran yang diperiksa pada data bab: generator_polynomial_mask.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Identitas generator dan check polynomial adalah subbab yang memeriksa identitas generator dan check polynomial dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Identitas generator dan check polynomial; besaran keluaran yang diamati ialah generator_polynomial_mask.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: g=x^3+x+1 and h=x^4+x^2+x+1; g h=x^7+1. In F_8, the root exponents are g: [1, 2, 4], h: [0, 3, 5, 6]; together they cover the seven roots of x^7+1. Pemeriksaan eksak: Exact binary polynomial division/multiplication and evaluation at every nonzero power of α in the specified quotient field. [Bukti lokal terikat teks: B34-16A-EX]. Latihan: pada data contoh di atas, tentukan nilai generator_polynomial_mask. Kunci: 11. Besaran kedua yang diperiksa pada bab ini ialah check_polynomial_mask, bernilai 23 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 23.</p>
<h4>Batas Cakupan</h4>
  <p>Akar generator harus berada di extension field dan multiplicity tidak boleh diabaikan pada repeated-root cases. Jangan menyimpulkan Akar yang diuji dalam F_q saja mungkin tidak mencakup seluruh defining set.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-15E; Pemakai: B34-16B; bekal khas: Identitas generator dan check polynomial.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Akar di extension field</h3></summary>
<p><strong>Catatan:</strong> B34-16B — Akar di extension field: contoh exact terikat pada B34-16B-EX; fokusnya Check polynomial h=(x^n−1)/g menyatakan relasi pembagi; akar generator di extension field dapat dipakai untuk menyajikan defining set. Batas kasus: Akar generator harus berada di extension field dan multiplicity tidak boleh diabaikan pada repeated-root cases. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Akar di extension field.</p>
<h4>Poin bahasan</h4>
  <p>• Akar di extension field; • pada data bab, yang diperiksa ialah check_polynomial_mask.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji akar di extension field memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: check_polynomial_mask, dalam rangka Akar di extension field.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai check_polynomial_mask yang sah pada contoh bab: 23. Pembaca menghitungnya sebagai latihan (kunci 23) sambil menelaah Akar di extension field. Data bab yang dirujuk: Contoh: g=x^3+x+1 and h=x^4+x^2+x+1; g h=x^7+1. In F_8, the root exponents are g: [1, 2, 4], h: [0,.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Akar di extension field: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-16A; Pemakai: B34-16C; bekal: Akar di extension field. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Defining set secara eksplisit</h3></summary>
<p><strong>Catatan:</strong> B34-16C — Defining set secara eksplisit: contoh exact terikat pada B34-16C-EX; fokusnya Check polynomial h=(x^n−1)/g menyatakan relasi pembagi; akar generator di extension field dapat dipakai untuk menyajikan defining set. Batas kasus: Akar generator harus berada di extension field dan multiplicity tidak boleh diabaikan pada repeated-root cases. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Defining set secara eksplisit.</p>
<h4>Poin bahasan</h4>
  <p>• Defining set secara eksplisit; • pada data bab, yang diperiksa ialah quotient.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: defining set secara eksplisit, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Defining set secara eksplisit, relasi bab diamati keluarannya melalui quotient.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, quotient terhitung 23. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Defining set secara eksplisit. Data bab yang dirujuk: Contoh: g=x^3+x+1 and h=x^4+x^2+x+1; g h=x^7+1. In F_8, the root exponents are g: [1, 2, 4], h: [0,.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Defining set secara eksplisit; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-16B; Pemakai: B34-16D; bekal: Defining set secara eksplisit. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Evaluasi polynomial codeword</h3></summary>
<p><strong>Catatan:</strong> B34-16D — Evaluasi polynomial codeword: contoh exact terikat pada B34-16D-EX; fokusnya Check polynomial h=(x^n−1)/g menyatakan relasi pembagi; akar generator di extension field dapat dipakai untuk menyajikan defining set. Batas kasus: Akar generator harus berada di extension field dan multiplicity tidak boleh diabaikan pada repeated-root cases. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Evaluasi polynomial codeword.</p>
<h4>Poin bahasan</h4>
  <p>• Evaluasi polynomial codeword; • keluaran data bab yang ditanyakan: division_remainder.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah evaluasi polynomial codeword; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Evaluasi polynomial codeword dan mengamati division_remainder.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: division_remainder=0, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan division_remainder sendiri, dengan perhatian khusus pada Evaluasi polynomial codeword. Data bab yang dirujuk: Contoh: g=x^3+x+1 and h=x^4+x^2+x+1; g h=x^7+1. In F_8, the root exponents are g: [1, 2, 4], h: [0,.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Evaluasi polynomial codeword: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-16C; Pemakai: B34-16E; bekal: Evaluasi polynomial codeword. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Batas multiplicity akar</h3></summary>
<p><strong>Catatan:</strong> B34-16E — Batas multiplicity akar: contoh exact terikat pada B34-16E-EX; fokusnya Check polynomial h=(x^n−1)/g menyatakan relasi pembagi; akar generator di extension field dapat dipakai untuk menyajikan defining set. Batas kasus: Akar generator harus berada di extension field dan multiplicity tidak boleh diabaikan pada repeated-root cases. Rujukan: R07-S02.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas multiplicity akar.</p>
<h4>Poin bahasan</h4>
  <p>• Batas multiplicity akar; • keluaran data bab yang ditanyakan: product_mask.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini batas multiplicity akar diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Batas multiplicity akar, relasi bab diamati keluarannya melalui product_mask.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Dari pemeriksaan contoh bab diketahui product_mask=129. Latihan: peroleh kembali product_mask dari data. Kunci: 129. Yang dibedakan di sini adalah Batas multiplicity akar. Data bab yang dirujuk: Contoh: g=x^3+x+1 and h=x^4+x^2+x+1; g h=x^7+1. In F_8, the root exponents are g: [1, 2, 4], h: [0,.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Batas multiplicity akar: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-16D; Pemakai: B34-17A; bekal: Batas multiplicity akar. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Encoding dan decoding kode siklik</h2></summary>
<p><strong>Catatan:</strong> Encoding dapat dibangun dari kelipatan m(x)g(x) modulo relasi panjang; pilihan sistematik menambahkan remainder pembagi. Batas bab: Metode encoding mengikuti konvensi posisi koefisien; decoding bergantung kode dan algoritma yang dipilih. Rujukan: R07-S02, R07-S14.</p>
<details>
<summary><h3>A. Kelipatan m(x)g(x)</h3></summary>
<p><strong>Catatan:</strong> B34-17A — Kelipatan m(x)g(x): contoh exact terikat pada B34-17A-EX; fokusnya Encoding dapat dibangun dari kelipatan m(x)g(x) modulo relasi panjang; pilihan sistematik menambahkan remainder pembagi. Batas kasus: Metode encoding mengikuti konvensi posisi koefisien; decoding bergantung kode dan algoritma yang dipilih. Rujukan: R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Kelipatan m(x)g(x).</p>
<h4>Poin bahasan</h4>
  <p>• Kelipatan m(x)g(x); • besaran yang diperiksa pada data bab: message_polynomial_mask.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Kelipatan m(x)g(x) adalah subbab yang memeriksa kelipatan m(x)g(x) dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Kelipatan m(x)g(x); besaran keluaran yang diamati ialah message_polynomial_mask.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Using coefficient masks low-degree first, c=m(x)g(x) has mask 44; a one-bit error at position 4 gives remainder syndrome 3, identifies that bit uniquely, and restores c. Pemeriksaan eksak: Exact GF(2) polynomial multiplication, division, and exhaustive comparison of seven single-bit error remainders. [Bukti lokal terikat teks: B34-17A-EX]. Latihan: pada data contoh di atas, tentukan nilai message_polynomial_mask. Kunci: 4. Besaran kedua yang diperiksa pada bab ini ialah generator_polynomial_mask, bernilai 11 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 11.</p>
<h4>Batas Cakupan</h4>
  <p>Metode encoding mengikuti konvensi posisi koefisien; decoding bergantung kode dan algoritma yang dipilih. Jangan menyimpulkan Satu prosedur syndrome tidak berarti seluruh decoder siklik memiliki kompleksitas atau jaminan identik.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-16E; Pemakai: B34-17B; bekal khas: Kelipatan m(x)g(x).. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Pembagian dengan check polynomial</h3></summary>
<p><strong>Catatan:</strong> B34-17B — Pembagian dengan check polynomial: contoh exact terikat pada B34-17B-EX; fokusnya Encoding dapat dibangun dari kelipatan m(x)g(x) modulo relasi panjang; pilihan sistematik menambahkan remainder pembagi. Batas kasus: Metode encoding mengikuti konvensi posisi koefisien; decoding bergantung kode dan algoritma yang dipilih. Rujukan: R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pembagian dengan check polynomial.</p>
<h4>Poin bahasan</h4>
  <p>• Pembagian dengan check polynomial; • pada data bab, yang diperiksa ialah generator_polynomial_mask.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: pembagian dengan check polynomial, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Pembagian dengan check polynomial; besaran keluaran yang diamati ialah generator_polynomial_mask.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan generator_polynomial_mask senilai 11; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Pembagian dengan check polynomial. Data bab yang dirujuk: Contoh: Using coefficient masks low-degree first, c=m(x)g(x) has mask 44; a one-bit error at position 4 gives remainder.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Pembagian dengan check polynomial.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-17A; Pemakai: B34-17C; bekal: Pembagian dengan check polynomial. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Pemeriksaan codeword hasil encode</h3></summary>
<p><strong>Catatan:</strong> B34-17C — Pemeriksaan codeword hasil encode: contoh exact terikat pada B34-17C-EX; fokusnya Encoding dapat dibangun dari kelipatan m(x)g(x) modulo relasi panjang; pilihan sistematik menambahkan remainder pembagi. Batas kasus: Metode encoding mengikuti konvensi posisi koefisien; decoding bergantung kode dan algoritma yang dipilih. Rujukan: R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pemeriksaan codeword hasil encode.</p>
<h4>Poin bahasan</h4>
  <p>• Pemeriksaan codeword hasil encode; • besaran terhitung yang diamati: codeword_mask.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji pemeriksaan codeword hasil encode memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pemeriksaan codeword hasil encode dan mengamati codeword_mask.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai codeword_mask yang sah pada contoh bab: 44. Pembaca menghitungnya sebagai latihan (kunci 44) sambil menelaah Pemeriksaan codeword hasil encode. Data bab yang dirujuk: Contoh: Using coefficient masks low-degree first, c=m(x)g(x) has mask 44; a one-bit error at position 4 gives remainder.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Pemeriksaan codeword hasil encode; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-17B; Pemakai: B34-17D; bekal: Pemeriksaan codeword hasil encode. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Syndrome polynomial</h3></summary>
<p><strong>Catatan:</strong> B34-17D — Syndrome polynomial: contoh exact terikat pada B34-17D-EX; fokusnya Encoding dapat dibangun dari kelipatan m(x)g(x) modulo relasi panjang; pilihan sistematik menambahkan remainder pembagi. Batas kasus: Metode encoding mengikuti konvensi posisi koefisien; decoding bergantung kode dan algoritma yang dipilih. Rujukan: R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Syndrome polynomial.</p>
<h4>Poin bahasan</h4>
  <p>• Syndrome polynomial; • besaran yang diperiksa pada data bab: single_error_position_1based.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji syndrome polynomial memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: single_error_position_1based, dalam rangka Syndrome polynomial.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, single_error_position_1based terhitung 4. Angka inilah kunci latihan subbab ini, dengan fokus bacaan Syndrome polynomial. Data bab yang dirujuk: Contoh: Using coefficient masks low-degree first, c=m(x)g(x) has mask 44; a one-bit error at position 4 gives remainder.</p>
<h4>Batas Cakupan</h4>
  <p>Khusus Syndrome polynomial: simpulan tidak keluar dari batas bab pada subbab pertama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-17C; Pemakai: B34-17E; bekal: Syndrome polynomial. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Batas decoding yang dipilih</h3></summary>
<p><strong>Catatan:</strong> B34-17E — Batas decoding yang dipilih: contoh exact terikat pada B34-17E-EX; fokusnya Encoding dapat dibangun dari kelipatan m(x)g(x) modulo relasi panjang; pilihan sistematik menambahkan remainder pembagi. Batas kasus: Metode encoding mengikuti konvensi posisi koefisien; decoding bergantung kode dan algoritma yang dipilih. Rujukan: R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Batas decoding yang dipilih.</p>
<h4>Poin bahasan</h4>
  <p>• Batas decoding yang dipilih; • pada data bab, yang diperiksa ialah received_mask.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji batas decoding yang dipilih memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Batas decoding yang dipilih, relasi bab menghasilkan besaran received_mask yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Kunci latihan subbab ini: received_mask=36, diperoleh dari contoh bersama bab. Pembaca diminta menurunkan received_mask sendiri, dengan perhatian khusus pada Batas decoding yang dipilih. Data bab yang dirujuk: Contoh: Using coefficient masks low-degree first, c=m(x)g(x) has mask 44; a one-bit error at position 4 gives remainder.</p>
<h4>Batas Cakupan</h4>
  <p>Simpulan dibatasi pada Batas decoding yang dipilih; batas bab pada subbab pertama tetap berlaku.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-17D; Pemakai: B34-18A; bekal: Batas decoding yang dipilih. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Generalized Reed–Solomon sebagai pembanding</h2></summary>
<p><strong>Catatan:</strong> GRS dibentuk dari evaluasi polinomial berbatas derajat pada titik berbeda dengan pengali kolom; d=n−k+1 pada syarat yang dinyatakan. Batas bab: GRS adalah keluarga linear berbasis evaluasi; tidak diasumsikan cyclic dan titik evaluasi harus berbeda. Rujukan: R07-S14.</p>
<details>
<summary><h3>A. Titik evaluasi berbeda</h3></summary>
<p><strong>Catatan:</strong> B34-18A — Titik evaluasi berbeda: contoh exact terikat pada B34-18A-EX; fokusnya GRS dibentuk dari evaluasi polinomial berbatas derajat pada titik berbeda dengan pengali kolom; d=n−k+1 pada syarat yang dinyatakan. Batas kasus: GRS adalah keluarga linear berbasis evaluasi; tidak diasumsikan cyclic dan titik evaluasi harus berbeda. Rujukan: R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Titik evaluasi berbeda.</p>
<h4>Poin bahasan</h4>
  <p>• Titik evaluasi berbeda; • besaran yang diperiksa pada data bab: n.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Titik evaluasi berbeda adalah subbab yang memeriksa titik evaluasi berbeda dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Titik evaluasi berbeda; besaran keluaran yang diamati ialah n.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Over F_13 choose points 0,…,5, k=3, and v_i=1 for every coordinate; the GRS distance formula gives d=4. Pemeriksaan eksak: Check six distinct residues and nonzero multipliers, then substitute n=6 and k=3 into the stated formula. [Bukti lokal terikat teks: B34-18A-EX]. Latihan: pada data contoh di atas, tentukan nilai n. Kunci: 6. Besaran kedua yang diperiksa pada bab ini ialah k, bernilai 3 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 3.</p>
<h4>Batas Cakupan</h4>
  <p>GRS adalah keluarga linear berbasis evaluasi; tidak diasumsikan cyclic dan titik evaluasi harus berbeda. Jangan menyimpulkan Rumus jarak GRS tidak boleh dipindahkan otomatis ke code evaluasi dengan titik berulang atau definisi lain.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-17E; Pemakai: B34-18B; bekal khas: Titik evaluasi berbeda.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Pengali koordinat v_i</h3></summary>
<p><strong>Catatan:</strong> B34-18B — Pengali koordinat v_i: contoh exact terikat pada B34-18B-EX; fokusnya GRS dibentuk dari evaluasi polinomial berbatas derajat pada titik berbeda dengan pengali kolom; d=n−k+1 pada syarat yang dinyatakan. Batas kasus: GRS adalah keluarga linear berbasis evaluasi; tidak diasumsikan cyclic dan titik evaluasi harus berbeda. Rujukan: R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pengali koordinat v_i.</p>
<h4>Poin bahasan</h4>
  <p>• Pengali koordinat v_i; • keluaran data bab yang ditanyakan: k.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: pengali koordinat v_i, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Subbab ini menerapkan relasi bab pada Pengali koordinat v_i dan mengamati k.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: k. Pada contoh bab nilainya 3 — hitunglah sebagai latihan, kunci 3. Data bab yang dirujuk: Contoh: Over F_13 choose points 0,…,5, k=3, and v_i=1 for every coordinate; the GRS distance formula gives d=4..</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Pengali koordinat v_i dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-18A; Pemakai: B34-18C; bekal: Pengali koordinat v_i. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Batas derajat polinomial</h3></summary>
<p><strong>Catatan:</strong> B34-18C — Batas derajat polinomial: contoh exact terikat pada B34-18C-EX; fokusnya GRS dibentuk dari evaluasi polinomial berbatas derajat pada titik berbeda dengan pengali kolom; d=n−k+1 pada syarat yang dinyatakan. Batas kasus: GRS adalah keluarga linear berbasis evaluasi; tidak diasumsikan cyclic dan titik evaluasi harus berbeda. Rujukan: R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Batas derajat polinomial.</p>
<h4>Poin bahasan</h4>
  <p>• Batas derajat polinomial; • besaran yang diperiksa pada data bab: d.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Batas derajat polinomial adalah subbab yang memeriksa batas derajat polinomial dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab diterapkan untuk Batas derajat polinomial; besaran keluaran yang diamati ialah d.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan d senilai 4; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Batas derajat polinomial. Data bab yang dirujuk: Contoh: Over F_13 choose points 0,…,5, k=3, and v_i=1 for every coordinate; the GRS distance formula gives d=4..</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Batas derajat polinomial dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-18B; Pemakai: B34-18D; bekal: Batas derajat polinomial. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Jarak n−k+1</h3></summary>
<p><strong>Catatan:</strong> B34-18D — Jarak n−k+1: contoh exact terikat pada B34-18D-EX; fokusnya GRS dibentuk dari evaluasi polinomial berbatas derajat pada titik berbeda dengan pengali kolom; d=n−k+1 pada syarat yang dinyatakan. Batas kasus: GRS adalah keluarga linear berbasis evaluasi; tidak diasumsikan cyclic dan titik evaluasi harus berbeda. Rujukan: R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Jarak n−k+1.</p>
<h4>Poin bahasan</h4>
  <p>• Jarak n−k+1; • keluaran data bab yang ditanyakan: points_distinct_mod_13.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Subbab ini mengkaji jarak n−k+1 memakai notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Jarak n−k+1, relasi bab menghasilkan besaran points_distinct_mod_13 yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai points_distinct_mod_13 yang sah pada contoh bab: ya. Pembaca menghitungnya sebagai latihan (kunci ya) sambil menelaah Jarak n−k+1. Data bab yang dirujuk: Contoh: Over F_13 choose points 0,…,5, k=3, and v_i=1 for every coordinate; the GRS distance formula gives d=4..</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Jarak n−k+1.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-18C; Pemakai: B34-18E; bekal: Jarak n−k+1. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. GRS dibanding cyclic code</h3></summary>
<p><strong>Catatan:</strong> B34-18E — GRS dibanding cyclic code: contoh exact terikat pada B34-18E-EX; fokusnya GRS dibentuk dari evaluasi polinomial berbatas derajat pada titik berbeda dengan pengali kolom; d=n−k+1 pada syarat yang dinyatakan. Batas kasus: GRS adalah keluarga linear berbasis evaluasi; tidak diasumsikan cyclic dan titik evaluasi harus berbeda. Rujukan: R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup GRS dibanding cyclic code.</p>
<h4>Poin bahasan</h4>
  <p>• GRS dibanding cyclic code; • besaran yang diperiksa pada data bab: multipliers_nonzero.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah gRS dibanding cyclic code; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: multipliers_nonzero, dalam rangka GRS dibanding cyclic code.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Untuk data bab, multipliers_nonzero terhitung ya. Angka inilah kunci latihan subbab ini, dengan fokus bacaan GRS dibanding cyclic code. Data bab yang dirujuk: Contoh: Over F_13 choose points 0,…,5, k=3, and v_i=1 for every coordinate; the GRS distance formula gives d=4..</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada GRS dibanding cyclic code.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-18D; Pemakai: B34-19A; bekal: GRS dibanding cyclic code. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>

<details>
<summary><h2>Bab 19: Batas ruang lingkup kode aljabar</h2></summary>
<p><strong>Catatan:</strong> Blueprint ini menekankan kode linear dan siklik, jarak Hamming, syndrome, serta bound lokal yang sumber dan hipotesisnya dicantumkan. Batas bab: Shannon theory, probabilitas kanal, parameter produksi, dan implementasi sistem tidak dibangun sebagai klaim di sini. Rujukan: R07-S01, R07-S02, R07-S14.</p>
<details>
<summary><h3>A. Daftar hipotesis yang diperlukan</h3></summary>
<p><strong>Catatan:</strong> B34-19A — Daftar hipotesis yang diperlukan: contoh exact terikat pada B34-19A-EX; fokusnya Blueprint ini menekankan kode linear dan siklik, jarak Hamming, syndrome, serta bound lokal yang sumber dan hipotesisnya dicantumkan. Batas kasus: Shannon theory, probabilitas kanal, parameter produksi, dan implementasi sistem tidak dibangun sebagai klaim di sini. Rujukan: R07-S01, R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengidentifikasi dan menuliskan notasi untuk dalam lingkup Daftar hipotesis yang diperlukan.</p>
<h4>Poin bahasan</h4>
  <p>• Daftar hipotesis yang diperlukan; • besaran yang diperiksa pada data bab: codewords.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Daftar hipotesis yang diperlukan adalah subbab yang memeriksa daftar hipotesis yang diperlukan dengan notasi bab yang ditetapkan di sini.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Relasi bab ditetapkan untuk Daftar hipotesis yang diperlukan; besaran keluaran yang diamati ialah codewords.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh: Enumerating the kernel code gives |C|=16 and d_min=3; its radius-one volume is 8, so |C|V_2(7,1)=128=2^7=128. Pemeriksaan eksak: Local exact enumeration of the specified binary parity-check kernel and binomial ball count; not a general coding theorem proof. [Bukti lokal terikat teks: B34-19A-EX]. Latihan: pada data contoh di atas, tentukan nilai codewords. Kunci: 16. Besaran kedua yang diperiksa pada bab ini ialah d_min, bernilai 3 pada data contoh; pembaca memverifikasinya sebagai latihan pendamping, kunci 3.</p>
<h4>Batas Cakupan</h4>
  <p>Shannon theory, probabilitas kanal, parameter produksi, dan implementasi sistem tidak dibangun sebagai klaim di sini. Jangan menyimpulkan Lolos satu enumerasi lokal bukan bukti keamanan atau generalisasi semua keluarga kode. (S1 , S2 , S3 )</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-18E; Pemakai: B34-19B; bekal khas: Daftar hipotesis yang diperlukan.. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>B. Pemisahan theorem dan contoh toy</h3></summary>
<p><strong>Catatan:</strong> B34-19B — Pemisahan theorem dan contoh toy: contoh exact terikat pada B34-19B-EX; fokusnya Blueprint ini menekankan kode linear dan siklik, jarak Hamming, syndrome, serta bound lokal yang sumber dan hipotesisnya dicantumkan. Batas kasus: Shannon theory, probabilitas kanal, parameter produksi, dan implementasi sistem tidak dibangun sebagai klaim di sini. Rujukan: R07-S01, R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Menghitung secara eksak dalam lingkup Pemisahan theorem dan contoh toy.</p>
<h4>Poin bahasan</h4>
  <p>• Pemisahan theorem dan contoh toy; • besaran terhitung yang diamati: d_min.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Pemisahan theorem dan contoh toy adalah subbab yang memeriksa pemisahan theorem dan contoh toy dengan notasi bab yang ditetapkan pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Diterapkan pada Pemisahan theorem dan contoh toy, relasi bab diamati keluarannya melalui d_min.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Latihan terhitung: tentukan d_min pada data contoh bab. Kunci: 3. Penekanannya terletak pada Pemisahan theorem dan contoh toy, bukan pada penggantian data. Data bab yang dirujuk: Contoh: Enumerating the kernel code gives |C|=16 and d_min=3; its radius-one volume is 8, so |C|V_2(7,1)=128=2^7=128. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Batas bab tetap berlaku; di sini penekanannya hanya pada Pemisahan theorem dan contoh toy.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-19A; Pemakai: B34-19C; bekal: Pemisahan theorem dan contoh toy. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>C. Pembacaan source scope</h3></summary>
<p><strong>Catatan:</strong> B34-19C — Pembacaan source scope: contoh exact terikat pada B34-19C-EX; fokusnya Blueprint ini menekankan kode linear dan siklik, jarak Hamming, syndrome, serta bound lokal yang sumber dan hipotesisnya dicantumkan. Batas kasus: Shannon theory, probabilitas kanal, parameter produksi, dan implementasi sistem tidak dibangun sebagai klaim di sini. Rujukan: R07-S01, R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Memverifikasi sertifikat untuk dalam lingkup Pembacaan source scope.</p>
<h4>Poin bahasan</h4>
  <p>• Pembacaan source scope; • pada data bab, yang diperiksa ialah ball_radius_1.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Fokus kajian subbab: pembacaan source scope, dibaca dengan notasi bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: ball_radius_1, dalam rangka Pembacaan source scope.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Perhatian subbab ini: ball_radius_1. Pada contoh bab nilainya 8 — hitunglah sebagai latihan, kunci 8. Data bab yang dirujuk: Contoh: Enumerating the kernel code gives |C|=16 and d_min=3; its radius-one volume is 8, so |C|V_2(7,1)=128=2^7=128. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Tidak ada perluasan simpulan melampaui Pembacaan source scope; batas bab pada subbab pertama mengikat.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-19B; Pemakai: B34-19D; bekal: Pembacaan source scope. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>D. Audit klaim terhadap metric</h3></summary>
<p><strong>Catatan:</strong> B34-19D — Audit klaim terhadap metric: contoh exact terikat pada B34-19D-EX; fokusnya Blueprint ini menekankan kode linear dan siklik, jarak Hamming, syndrome, serta bound lokal yang sumber dan hipotesisnya dicantumkan. Batas kasus: Shannon theory, probabilitas kanal, parameter produksi, dan implementasi sistem tidak dibangun sebagai klaim di sini. Rujukan: R07-S01, R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Membedakan batas berlaku pada dalam lingkup Audit klaim terhadap metric.</p>
<h4>Poin bahasan</h4>
  <p>• Audit klaim terhadap metric; • besaran yang diperiksa pada data bab: packed.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Di sini audit klaim terhadap metric diperiksa sebagai satu subbab tersendiri, dengan notasi bab dari subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Untuk Audit klaim terhadap metric, relasi bab menghasilkan besaran packed yang diamati di sini.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Contoh bab memberikan packed senilai 128; latihan menuntut nilai yang sama diturunkan dari data mentahnya. Aspek yang ditekankan: Audit klaim terhadap metric. Data bab yang dirujuk: Contoh: Enumerating the kernel code gives |C|=16 and d_min=3; its radius-one volume is 8, so |C|V_2(7,1)=128=2^7=128. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Audit klaim terhadap metric dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-19C; Pemakai: B34-19E; bekal: Audit klaim terhadap metric. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
<details>
<summary><h3>E. Rencana verifikasi lanjutan</h3></summary>
<p><strong>Catatan:</strong> B34-19E — Rencana verifikasi lanjutan: contoh exact terikat pada B34-19E-EX; fokusnya Blueprint ini menekankan kode linear dan siklik, jarak Hamming, syndrome, serta bound lokal yang sumber dan hipotesisnya dicantumkan. Batas kasus: Shannon theory, probabilitas kanal, parameter produksi, dan implementasi sistem tidak dibangun sebagai klaim di sini. Rujukan: R07-S01, R07-S02, R07-S14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
  <p>Mengintegrasikan langkah sebelumnya ke dalam dalam lingkup Rencana verifikasi lanjutan.</p>
<h4>Poin bahasan</h4>
  <p>• Rencana verifikasi lanjutan; • keluaran data bab yang ditanyakan: ambient.</p>
<h4>Definisi &amp; notasi</h4>
  <p>Yang diperiksa pada subbab ini ialah rencana verifikasi lanjutan; notasinya mengikuti penetapan bab pada subbab pertama.</p>
<h4>Rumus &amp; prosedur</h4>
  <p>Besaran keluaran relasi bab pada subbab ini: ambient, dalam rangka Rencana verifikasi lanjutan.</p>
<h4>Contoh &amp; latihan</h4>
  <p>Nilai ambient yang sah pada contoh bab: 128. Pembaca menghitungnya sebagai latihan (kunci 128) sambil menelaah Rencana verifikasi lanjutan. Data bab yang dirujuk: Contoh: Enumerating the kernel code gives |C|=16 and d_min=3; its radius-one volume is 8, so |C|V_2(7,1)=128=2^7=128. Pemeriksaan eksak:.</p>
<h4>Batas Cakupan</h4>
  <p>Untuk subbab ini, simpulan dibatasi pada Rencana verifikasi lanjutan dalam batas bab yang sama.</p>
<h4>Keterkaitan</h4>
  <p>Alat: B34-19D; Pemakai: —; bekal: Rencana verifikasi lanjutan. Sumber: Huffman &amp; Pless (2003), bagian topik bab ini.</p>
</details>
</details>
