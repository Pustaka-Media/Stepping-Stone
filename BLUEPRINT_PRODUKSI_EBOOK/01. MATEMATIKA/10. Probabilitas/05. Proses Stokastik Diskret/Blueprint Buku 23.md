<h1>Proses Stokastik dan Rantai Markov: Pengantar</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas definisi proses stokastik dan rantai Markov waktu diskret homogen: ruang keadaan, sifat Markov, matriks transisi satu langkah (konvensi stokastik baris), diagram transisi, peluang transisi dua langkah, persamaan Chapman-Kolmogorov, sebaran awal dan evolusi sebaran beberapa langkah, tabel transisi empiris, kesalahan umum, latihan terstruktur, peramalan pangsa jangka pendek, serta kajian kasus perpindahan tiga merek. Klasifikasi keadaan (rekuren/transien/periodik) dan teorema limit distribusi stasioner menjadi milik Buku 24; proses waktu kontinu menjadi milik Buku 30-31; teori matriks abstrak menjadi milik cabang Aljabar.</p>

<h2>Daftar Bab Buku 23</h2>
<ol>
<li>Bab 1: Gagasan proses stokastik</li>
<li>Bab 2: Ruang keadaan</li>
<li>Bab 3: Sifat Markov</li>
<li>Bab 4: Matriks transisi satu langkah</li>
<li>Bab 5: Diagram transisi</li>
<li>Bab 6: Peluang transisi dua langkah</li>
<li>Bab 7: Persamaan Chapman-Kolmogorov</li>
<li>Bab 8: Sebaran awal dan sebaran setelah n langkah</li>
<li>Bab 9: Menghitung sebaran beberapa langkah</li>
<li>Bab 10: Contoh penerapan sederhana</li>
<li>Bab 11: Tabel transisi</li>
<li>Bab 12: Kesalahan umum rantai Markov</li>
<li>Bab 13: Latihan matriks transisi</li>
<li>Bab 14: Latihan dua langkah rantai Markov</li>
<li>Bab 15: Soal cerita perpindahan pelanggan</li>
<li>Bab 16: Menaksir pangsa setelah beberapa bulan</li>
<li>Bab 17: Rantai Markov dan peramalan jangka pendek</li>
<li>Bab 18: Kajian kasus perpindahan merek</li>
<li>Bab 19: Daftar periksa induk dan jembatan ke Buku 24</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan proses stokastik</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan proses stokastik sebagai kumpulan peubah acak berindeks waktu agar pembaca memahami peralihan dari satu kejadian acak menuju lintasan waktu.</p>
  <details>
  <summary><h3>A. Dari peubah acak tunggal ke barisan berindeks waktu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan satu pengamatan acak X dari keluarga peubah acak {X_t : t in T} yang bergerak mengikuti indeks waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan definisi formal proses stokastik dan mengidentifikasi indeks waktu serta nilai peubah acaknya pada tiga konteks nyata.</p>
  <h4>Poin bahasan</h4><p>Pengertian keluarga peubah acak $\{X_t : t \in T\}$; pembedaan waktu diskret $T = \{0, 1, 2, \text{dan seterusnya}\}$ vs waktu kontinu $T = [0, \infty)$; contoh antrean harian, cuaca, dan harga saham [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Proses stokastik $\{X_t\}_{t \in T}$ adalah himpunan peubah acak yang didefinisikan pada ruang peluang $(\Omega, \mathcal{F}, P)$ dengan indeks $t$ dalam himpunan parameter $T$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap $\omega \in \Omega$, fungsi $t \mapsto X_t(\omega)$ membentuk satu lintasan realisasi (sample path). Pada waktu diskret, barisan ditulis $(X_0, X_1, X_2)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jumlah pelanggan di kasir pada akhir tiap jam $t = 0, 1, 2, 3$ membentuk proses waktu diskret $(X_0, X_1, X_2, X_3)$, misalnya $(2, 5, 3, 1)$. Latihan: klasifikasikan indeks waktu dan nilai untuk suhu ruangan per detik, jumlah gagal mesin per minggu, dan saldo rekening tiap akhir bulan.</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya pada waktu diskret $T = \mathbb{N}_0$; proses stokastik waktu kontinu dibahas pada Buku 30 dan Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep barisan peubah acak dari Buku 14 menuju ruang keadaan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proses stokastik sekadar rata-rata dari beberapa pengamatan bebas tanpa urutan waktu.</p>
  </details>
  <details>
  <summary><h3>B. Lintasan sampel dan ruang lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan antara mengamati satu nilai X_n pada waktu tertentu dan mengamati seluruh urutan realisasi (X_0, X_1, X_2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan himpunan seluruh lintasan mungkin untuk proses pendek $n = 2$ atau $n = 3$ langkah dan menghitung peluang satu lintasan spesifik.</p>
  <h4>Poin bahasan</h4><p>Konsep realisasi tunggal (trajectory); percabangan pohon keputusan waktu; perkalian peluang bersyarat berantai untuk satu lintasan; perbedaan antara distribusi marginal $X_n$ dan distribusi lintasan penuh [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan berhingga sepanjang $n$ langkah adalah tupel terurut $(x_0, x_1, \dots, x_n)$ yang muncul dengan peluang $P(X_0=x_0, X_1=x_1, \dots, X_n=x_n)$ [S1]; sebagai ilustrasi untuk $n=2$, lintasan ditulis $(x_0, x_1, x_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rantai umum: $P(X_0=x_0, X_1=x_1, X_2=x_2) = P(X_0=x_0)P(X_1=x_1 \mid X_0=x_0)P(X_2=x_2 \mid X_0=x_0, X_1=x_1)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila cuaca memiliki dua keadaan Cerah ($C$) dan Hujan ($H$), untuk $n=2$ terdapat $2^2 = 4$ lintasan mulai dari $C$: $(C,C,C)$, $(C,C,H)$, $(C,H,C)$, $(C,H,H)$. Latihan: hitung banyaknya lintasan 4 langkah pada 3 keadaan jika langkah awal diketahui.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi ukuran peluang pada ruang lintasan tak terhingga (teorema ekstensi Kolmogorov).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pohon transisi untuk menghitung peluang bersyarat pada Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan banyaknya keadaan dengan banyaknya lintasan yang mungkin terjadi dalam $n$ langkah.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi bersama berhingga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa struktur peluang proses diskret ditentukan oleh distribusi bersama dari potongan waktu (X_0, X_1, X_2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan informasi yang termuat dalam distribusi satu waktu $P(X_n = j)$ dengan distribusi bersama $P(X_0=i, X_n=j)$.</p>
  <h4>Poin bahasan</h4><p>Keluarga distribusi bersama $P(X_{t_1}=x_1, X_{t_2}=x_2)$; syarat konsistensi marginalisasi; mengapa korelasi antarwaktu membedakan proses acak dari barisan i.i.d. [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi berhingga dimensi (finite-dimensional distribution) adalah hukum peluang bersama vektor $(X_{t_1}, X_{t_2})$ untuk pilihan indeks waktu $t_1 \lt  t_2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Marginalisasi dari distribusi bersama: $P(X_2 = j) = \sum_i P(X_1 = i, X_2 = j)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua proses bisa sama-sama memiliki $P(X_n = 1) = 0{,}5$ untuk tiap $n$, namun proses pertama i.i.d. ($P(X_1=1, X_2=1)=0{,}25$) sementara proses kedua selalu bergantian ($P(X_1=1, X_2=1)=0$). Latihan: berikan contoh dua proses 2-keadaan dengan distribusi marjinal identik tetapi peluang bertahan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fungsi kovariansi proses stasioner lebar (wide-sense stationary) tidak dibahas di buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan marginalisasi diskret dari Buku 10 dan Buku 11 ke pasangan waktu berurutan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira barisan peubah acak sudah teridentifikasi penuh hanya dengan menyebutkan $P(X_n = j)$ untuk setiap $n$.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi awal waktu dan nilai proses</h3></summary>
  <p><strong>Catatan:</strong> Memetakan empat kuadran proses stokastik berdasarkan sifat indeks waktu (diskret/kontinu) dan ruang keadaan (diskret/kontinu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan enam contoh proses dunia nyata ke dalam matriks $2\times 2$ waktu diskret/kontinu vs nilai diskret/kontinu.</p>
  <h4>Poin bahasan</h4><p>Empat jenis: rantai Markov waktu diskret (DTMC), rantai Markov waktu kontinu (CTMC), barisan deret waktu kontinu (AR(1)), dan gerak Brown; posisi spesifik Buku 23 pada kuadran diskret-diskret [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks waktu $T$ menentukan apakah pergantian keadaan dicatat per langkah ($t \in \mathbb{N}_0$) atau setiap saat ($t \ge 0$); ruang keadaan $S$ menentukan apakah nilainya tercacah atau berupa selang real [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji klasifikasi dua langkah: (1) periksa apakah selang waktu bersifat langkah diskret; (2) periksa apakah nilai keadaan berupa bilangan bulat/kategori terhingga atau ukuran kontinu [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: status mesin tiap akhir giliran kerja (Aktif/Rusak) = diskret-diskret (DTMC); waktu tepat mesin rusak = kontinu-diskret (CTMC); return harian indeks saham = diskret-kontinu. Latihan: klasifikasikan jumlah panggilan masuk ke pusat layanan dalam tiap jam dan posisi GPS kendaraan tiap detik.</p>
  <h4>Batas Cakupan</h4><p>Buku 23 membatasi diri secara penuh pada kuadran waktu diskret dan ruang keadaan diskret.</p>
  <h4>Keterkaitan</h4><p>Membingkai peta jalan dari Rumpun 05 (Buku 23-27) ke Rumpun 06 (Buku 28-31).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembulatan waktu pengamatan menjadi bulanan otomatis mengubah proses fisik kontinu menjadi bebas dari efek jeda.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan proses i.i.d. dengan proses bergantung</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa barisan lemparan koin bebas adalah kasus paling sederhana, sementara ketergantungan antarlangkah membutuhkan model transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan proses bebas identik (i.i.d.) dari proses bergantung riwayat seperti jalan acak dan perpindahan pelanggan.</p>
  <h4>Poin bahasan</h4><p>Ciri barisan i.i.d. $P(X_{n+1}=j \mid X_n=i) = P(X_{n+1}=j)$; contoh jalan acak sederhana $S_n = S_{n-1} + Z_n$ yang bergantung pada posisi terakhir; motivasi ekonomi dan teknik untuk ketergantungan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan i.i.d. memenuhi kebebasan penuh antarwaktu, sedangkan proses bergantung memiliki peluang bersyarat yang berubah menurut keadaan sebelumnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kebebasan satu langkah: bandingkan $P(X_1 = j \mid X_0 = i_1)$ dan $P(X_1 = j \mid X_0 = i_2)$; bila berbeda untuk suatu $i_1 \neq i_2$, proses bukan i.i.d. [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelanggan merek A bertahan di A dengan peluang $0{,}8$, sedangkan pelanggan merek B pindah ke A dengan peluang $0{,}3$. Karena $0{,}8 \neq 0{,}3$, proses ini bergantung. Latihan: uji apakah proses lempar dadu berulang dan jumlah akumulasi skor dadu termasuk i.i.d.</p>
  <h4>Batas Cakupan</h4><p>Ketergantungan jangka panjang di luar satu langkah (ordo-$k$ dengan $k \ge 2$) hanya disinggung singkat di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Membuka kebutuhan mendefinisikan ruang keadaan rapi di Bab 2 dan sifat Markov di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyebut jalan acak $S_n$ sebagai proses i.i.d. hanya karena kenaikannya $Z_n$ bersifat i.i.d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ruang keadaan</h2></summary>
<p><strong>Catatan:</strong> Membahas cara merumuskan himpunan semua nilai yang mungkin ditempati sistem (ruang keadaan S) agar bersih, saling lepas, dan lengkap.</p>
  <details>
  <summary><h3>A. Syarat saling lepas dan lengkap pada ruang keadaan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap kondisi nyata sistem tepat jatuh ke satu keadaan di himpunan S tanpa tumpang tindih atau celah kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dan memperbaiki daftar keadaan sistem agar memenuhi sifat partisi lengkap dan saling lepas.</p>
  <h4>Poin bahasan</h4><p>Keadaan saling lepas ($i \neq j$ tak dapat terjadi bersamaan); sifat lengkap (seluruh skenario tercakup); penambahan keadaan serap atau kategori lainnya bila perlu [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang keadaan $S$ adalah himpunan terhitung berisi seluruh label keadaan yang mungkin diambil $X_n$ untuk setiap $n \ge 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat partisi pada setiap waktu $n$: $\sum_{i \in S} P(X_n = i) = 1$ dengan $P(X_n = i \text{ dan } X_n = j) = 0$ untuk $i \neq j$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: status pesanan toko daring dengan label {Diproses, Dikirim, Selesai} belum lengkap jika pesanan dapat dibatalkan; tambahkan keadaan {Dibatalkan}. Latihan: perbaiki ruang keadaan status kredit {Lancar, Menunggak 30 hari, Menunggak 60 hari} agar saling lepas dan lengkap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang keadaan kontinu tak terhitung (seperti seluruh garis real $\mathbb{R}$).</p>
  <h4>Keterkaitan</h4><p>Menyambung ruang sampel kejadian diskret dan menjadi basis baris/kolom matriks transisi Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan label tumpang tindih seperti {Pelanggan Baru, Pelanggan Aktif} sebagai dua keadaan terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Ruang keadaan terhingga vs tercacah tak terhingga</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sistem berkapasitas terbatas (seperti 3 merek atau 5 kursi) dari sistem tanpa batas atas (seperti jalan acak di bilangan bulat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kardinalitas ruang keadaan $S$ serta dampak pemodelannya terhadap ukuran matriks transisi.</p>
  <h4>Poin bahasan</h4><p>Ruang terhingga $|S| = m$ (cuaca, perpindahan merek, inventori kapasitas $K$); ruang tercacah tak terhingga ($S = \mathbb{N}_0$ atau $\mathbb{Z}$) pada antrean terbuka dan jalan acak; strategi pemotongan kapasitas $K$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang keadaan terhingga memiliki $m \lt  \infty$ keadaan sehingga matriks $P$ berukuran $m \times m$; ruang tercacah tak terhingga membutuhkan indeks $i \in \mathbb{N}_0$ atau $\mathbb{Z}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan identifikasi: bila ada batas atas fisik $K$ (rak, buffer, populasi), gunakan $S = \{0, 1, \text{hingga } K\}$ dengan $|S| = K + 1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang tunggu bengkel dengan kapasitas 4 mobil memiliki $S = \{0, 1, 2, 3, 4\}$ ($|S|=5$, termasuk keadaan kosong $0$). Latihan: tuliskan $S$ untuk saldo poin bulat tanpa batas dan untuk status 2 lampu lalu lintas yang masing-masing bisa hidup atau mati.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan antrean tak terhingga (kriteria Foster-Lyapunov) tidak dibahas pada buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menentukan dimensi matriks transisi pada Bab 4 dan gambar simpul diagram pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan keadaan nol ($0$ unit) sehingga jumlah keadaan hanya $K$ alih-alih $K + 1$.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan pengodean indeks dan label keadaan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan indeks keadaan yang konsisten agar baris ke-i dan kolom ke-j pada matriks tidak pernah tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat kamus pengodean label ke indeks bilangan bulat $0, 1, 2$ atau $1, 2, 3$ yang konsisten lintas tabel dan matriks.</p>
  <h4>Poin bahasan</h4><p>Peta bijektif antara label bermakna (Cerah, Berawan, Hujan) dan indeks angka (1, 2, 3); penempatan keadaan terurut alami (misalnya jumlah stok menaik); pemisahan jelas antara keadaan aktif dan keadaan akhir [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kamus keadaan adalah tabel pasangan $(i, \text{label}_i)$ yang mengunci arti tiap baris dan kolom sepanjang pemodelan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol baku: (1) daftar semua label; (2) urutkan secara logis; (3) tetapkan indeks tetap; (4) cantumkan label di pinggir setiap matriks transisi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk inventori kapasitas 3 unit, indeks $0, 1, 2, 3$ langsung cocok dengan jumlah unit fisik. Untuk tiga merek, tetapkan $1=\text{Merek A}$, $2=\text{Merek B}$, $3=\text{Merek C}$. Latihan: susun kamus keadaan untuk status kesehatan mesin {Prima, Aus Ringan, Aus Berat, Gagal}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pengodean basis data atau skema perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembacaan matriks transisi Bab 4 dan tabel transisi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan label di tengah perhitungan sehingga baris 2 tiba-tiba mewakili keadaan yang berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Keadaan gabungan untuk meringkas riwayat pendek</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik mengubah proses bergantung 2 langkah terakhir menjadi rantai Markov satu langkah melalui pasangan keadaan (X_{n-1}, X_n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun ruang keadaan pasangan $Y_n = (X_{n-1}, X_n)$ untuk memodelkan ketergantungan dua hari berturut-turut.</p>
  <h4>Poin bahasan</h4><p>Masalah cuaca bergantung dua hari terakhir; perluasan ruang keadaan dari $|S|=m$ menjadi $|S^2| = m^2$; larangan transisi yang tidak cocok secara urutan misalnya $(C, H) \to (C, C)$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan diperluas (augmented state) adalah pasangan terurut $Y_n = (X_{n-1}, X_n) \in S \times S$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari keadaan $(a, b)$, transisi satu langkah hanya mungkin menuju keadaan berbentuk $(b, c)$ dengan elemen tengah sama; peluang ke $(a', c)$ dengan $a' \neq b$ wajib bernilai $0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cuaca $\{C, H\}$ bergantung 2 hari memiliki $2^2 = 4$ keadaan: $(C,C), (C,H), (H,C), (H,H)$. Dari $(C,H)$ sistem hanya bisa berpindah ke $(H,C)$ atau $(H,H)$. Latihan: hitung ukuran ruang keadaan diperluas untuk proses 3 keadaan yang bergantung 2 langkah.</p>
  <h4>Batas Cakupan</h4><p>Pembesaran ukuran $m^k$ untuk ordo besar menjadi mahal secara komputasi; di sini dibatasi pada $k = 2$ dan $m \le 3$.</p>
  <h4>Keterkaitan</h4><p>Memberikan solusi praktis bagi batasan sifat Markov ordo-1 yang diulas di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengisi peluang positif dari $(C, H)$ ke $(C, C)$ padahal hari kemarin adalah Hujan, bukan Cerah.</p>
  </details>
  <details>
  <summary><h3>E. Penggabungan keadaan dan syarat kelumpabilitas</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan kapan beberapa keadaan boleh digabung tanpa merusak sifat Markov dan kapan penggabungan justru menghancurkan akurasi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah penggabungan dua keadaan mempertahankan peluang keluar yang sama menuju kelompok keadaan lain.</p>
  <h4>Poin bahasan</h4><p>Definisi penggabungan (lumping) keadaan; intuisi syarat kelumpabilitas (lumpability): jumlah peluang ke kelompok tujuan harus sama dari tiap keadaan asal di dalam kelompok; contoh berhasil vs contoh gagal [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi ruang keadaan $\{A_1, A_2\}$ disebut lumpable jika untuk setiap $i, i' \in A_r$ dan setiap kelompok $A_s$, berlaku $\sum_{j \in A_s} p_{ij} = \sum_{j \in A_s} p_{i'j}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat penggabungan: hitung jumlah peluang pindah dari setiap anggota $A_r$ ke $A_s$; jika hasilnya berbeda, gabungan tersebut tidak lagi bersifat Markov [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal $A_1 = \{\text{Cerah}, \text{Berawan}\}$ dan $A_2 = \{\text{Hujan}\}$. Jika dari Cerah peluang hujan $0{,}1$ sementara dari Berawan peluang hujan $0{,}5$, penggabungan $A_1$ menghilangkan informasi penting sehingga gagal bersifat Markov. Latihan: uji kelumpabilitas matriks $3\times 3$ simetris dengan baris $(0{,}5; 0{,}3; 0{,}2)$, $(0{,}3; 0{,}5; 0{,}2)$, dan $(0{,}4; 0{,}4; 0{,}2)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema kelumpabilitas lemah (weak lumpability) dari teori matriks lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 Subbab A dengan prinsip menjaga sifat Markov pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kategori pelanggan hanya demi memperkecil tabel tanpa mengecek kesamaan tingkat berpindahnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sifat Markov</h2></summary>
<p><strong>Catatan:</strong> Membahas inti dari rantai Markov waktu diskret: ketergantungan masa depan hanya pada keadaan sekarang, sifat homogenitas waktu, serta batas penerapannya.</p>
  <details>
  <summary><h3>A. Rumusan matematis sifat tak berdaya ingat satu langkah</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan bahwa seluruh riwayat masa lalu sebelum waktu n menjadi mubazir begitu keadaan X_n diketahui secara pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi formal sifat Markov waktu diskret dan menyederhanakan peluang bersyarat riwayat panjang menjadi satu langkah.</p>
  <h4>Poin bahasan</h4><p>Peluang bersyarat masa depan $X_{n+1}$ diberikan $(X_n, X_{n-1}, X_0)$; makna praktis masa depan bebas dari masa lalu jika masa kini diketahui; perbandingan dengan sifat tanpa memori eksponensial [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Proses $\{X_n\}_{n\ge 0}$ memenuhi sifat Markov jika $P(X_{n+1}=j \mid X_n=i, X_{n-1}=i_{n-1}, \text{hingga } X_0=i_0) = P(X_{n+1}=j \mid X_n=i)$ untuk setiap $n \ge 0$ dan semua keadaan valid [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibat langsung aturan rantai: $P(X_0=i_0, X_1=i_1, X_2=i_2) = P(X_0=i_0)\,P(X_1=i_1\mid X_0=i_0)\,P(X_2=i_2\mid X_1=i_1)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada permainan monopoli sederhana, posisi bidak setelah lemparan dadu berikutnya hanya bergantung pada petak sekarang ($X_n$), tidak pada rute 5 giliran sebelumnya. Latihan: tuliskan penyederhanaan $P(X_4=2 \mid X_3=1, X_2=0, X_1=2, X_0=1)$ jika proses bersifat Markov.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat Markov kuat (strong Markov property) terhadap waktu henti acak.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari lintasan Bab 1 menuju entri matriks $p_{ij}$ pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan sifat Markov sebagai masa depan tidak dipengaruhi keadaan sekarang (itu proses bebas, bukan Markov).</p>
  </details>
  <details>
  <summary><h3>B. Homogenitas waktu pada peluang transisi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rantai Markov homogen (aturan transisi konstan sepanjang waktu) dari rantai tak homogen (aturan berubah menurut waktu n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan notasi $p_{ij}$ dari $p_{ij}(n)$ dan mengidentifikasi kapan asumsi homogenitas waktu masuk akal.</p>
  <h4>Poin bahasan</h4><p>Definisi $P(X_{n+1}=j \mid X_n=i) = p_{ij}$ bebas dari indeks $n$; contoh nyata yang homogen vs musiman (seperti ritel saat hari raya atau cuaca lintas musim); konsekuensi terhadap penggunaan pangkat matriks $P^n$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai Markov disebut homogen waktu (time-homogeneous) jika peluang transisi satu langkah $p_{ij} = P(X_{n+1}=j \mid X_n=i)$ tidak bergantung pada nilai $n$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rantai homogen, cukup satu matriks $P$ untuk setiap langkah. Bila tak homogen, setiap langkah memakai matriks berbeda $P^{(n)}$ sehingga transisi 2 langkah adalah $P^{(0)}P^{(1)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: loyalitas merek sabun dalam periode 6 bulan normal cenderung homogen; peralihan moda transportasi saat jam sibuk pagi vs tengah malam tidak homogen. Latihan: nilai apakah perpindahan siswa antarkelas per semester dari tahun ke tahun dapat diasumsikan homogen.</p>
  <h4>Batas Cakupan</h4><p>Hampir seluruh isi Buku 23 mengasumsikan homogenitas waktu; model tak homogen hanya dipakai sebagai pembanding konseptual.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keabsahan pemakaian satu matriks tetap $P$ di Bab 4 dan pangkat matriks $P^2$ di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $P^n$ pada data yang jelas memiliki lonjakan musiman tanpa memeriksa asumsi homogenitas.</p>
  </details>
  <details>
  <summary><h3>C. Uji nalar apakah sebuah fenomena bersifat Markov</h3></summary>
  <p><strong>Catatan:</strong> Memberikan daftar periksa tiga pertanyaan untuk menilai apakah riwayat lama benar-benar masih memengaruhi langkah berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi pelanggaran sifat Markov pada narasi sistem dan mengusulkan perbaikan perumusan keadaan.</p>
  <h4>Poin bahasan</h4><p>Tiga pertanyaan uji: (1) apakah usia di keadaan sekarang memengaruhi keluar? (2) apakah tren dua langkah terakhir berpengaruh? (3) apakah ada informasi tersembunyi di luar label? [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran Markov terjadi bila ada dua riwayat berbeda yang berakhir di keadaan $i$ yang sama tetapi menghasilkan peluang berbeda menuju $j$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kontradiksi: cari apakah $P(X_{n+1}=j \mid X_n=i, X_{n-1}=a) \neq P(X_{n+1}=j \mid X_n=i, X_{n-1}=b)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengambilan bola tanpa pengembalian dari kotak berisi 3 merah dan 2 biru: mengetahui warna bola sekarang saja tidak cukup karena peluang berikutnya bergantung pada berapa bola merah yang sudah terambil. Latihan: uji sifat Markov untuk (a) mesin tanpa penuaan, (b) stok kartu remi tanpa pengocokan ulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji statistik formal chi-kuadrat untuk menguji hipotesis ordo Markov dari data sampel.</p>
  <h4>Keterkaitan</h4><p>Menyambung trik perluasan keadaan Bab 2 Subbab D dan mencegah kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua fenomena acak berurutan otomatis memenuhi sifat Markov tanpa memeriksa memori tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Mengenal rantai Markov ordo dua secara intuitif</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan situasi di mana besok bergantung pada cuaca hari ini sekaligus kemarin, serta cara mengembalikan masalah ke ordo satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali persamaan ordo dua dan memetakannya ke matriks transisi pasangan keadaan berukuran $m^2 \times m^2$.</p>
  <h4>Poin bahasan</h4><p>Definisi $P(X_{n+1}=j \mid X_n=i, X_{n-1}=k)$; contoh dua hari hujan berturut-turut meningkatkan peluang hujan esok; reduksi ke ordo satu melalui $Y_n = (X_{n-1}, X_n)$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai Markov ordo-$k$ hanya bergantung pada $k$ nilai keadaan terakhir $(X_n, X_{n-1}, \text{hingga } X_{n-k+1})$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi ordo-2: $P(Y_{n+1} = (i, j) \mid Y_n = (k, i)) = P(X_{n+1} = j \mid X_n = i, X_{n-1} = k)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem $\{C, H\}$, bila hujan 2 hari berturut-turut membuat peluang hujan ke-3 sebesar $0{,}7$, sedangkan $(C, H)$ menuju $H$ hanya $0{,}4$, proses ini berordo-2. Latihan: tuliskan baris untuk keadaan $(C, H)$ dalam matriks $4\times 4$ jika $P(H \mid C, H) = 0{,}4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi contoh reduksi kecil ordo-2; estimasi parameter model ordo tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konstruksi keadaan gabungan dari Bab 2 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung peluang 2 hari berturut-turut dengan matriks $2\times 2$ biasa padahal peluang transisi bergantung pada dua hari terakhir.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan sifat Markov dengan prediksi satu langkah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan manfaat praktis sifat Markov: peramalan besok hanya memerlukan posisi sekarang dan satu baris matriks transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang keadaan esok hari langsung dari baris matriks yang sesuai dengan keadaan hari ini.</p>
  <h4>Poin bahasan</h4><p>Sederhananya perhitungan $P(X_{n+1}=j \mid \text{riwayat}) = p_{ij}$; efisiensi penyimpanan data hanya sebesar $m^2$ parameter dibanding $m^{n+1}$; keterbatasan bila informasi eksternal diabaikan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor prediksi satu langkah dari keadaan $i$ adalah baris ke-$i$ matriks transisi, yaitu $\mathbf{p}_{i\cdot} = (p_{i1}, p_{i2}, \text{hingga } p_{im})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prediksi satu langkah ketika diketahui pasti $X_n = i$: $\pi^{(n+1)}_j = p_{ij}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila mesin hari ini berada di keadaan Aus Ringan (indeks 2) dan baris 2 adalah $(0; 0{,}6; 0{,}3; 0{,}1)$, peluang besok Aus Berat adalah $0{,}3$ berapa pun lama mesin telah dipakai sebelumnya. Latihan: hitung peluang mesin tidak Gagal besok hari bila hari ini Aus Ringan.</p>
  <h4>Batas Cakupan</h4><p>Prediksi banyak langkah (beberapa hari ke depan) ditangani secara formal mulai Bab 6-9.</p>
  <h4>Keterkaitan</h4><p>Menutup landasan konseptual Bab 1-3 dan mengantarkan langsung ke struktur matriks Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai kolom matriks alih-alih baris matriks saat membaca peluang berpindah keluar dari keadaan sekarang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Matriks transisi satu langkah</h2></summary>
<p><strong>Catatan:</strong> Membangun objek hitung utama rantai Markov: matriks stokastik baris P beserta syarat entri, cara membaca arah baris-ke-kolom, dan sifat penjumlahan baris.</p>
  <details>
  <summary><h3>A. Definisi entri p_ij dan konvensi baris ke kolom</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan secara tegas bahwa baris i selalu menunjukkan keadaan asal dan kolom j menunjukkan keadaan tujuan pada satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan membaca setiap entri matriks transisi $P = [p_{ij}]$ dengan arah asal-ke-tujuan yang benar.</p>
  <h4>Poin bahasan</h4><p>Notasi baku $p_{ij} = P(X_{n+1} = j \mid X_n = i)$; entri diagonal $p_{ii}$ adalah peluang bertahan; entri luar diagonal $p_{ij}$ ($i \neq j$) adalah peluang berpindah; catatan perbedaan dengan konvensi kolom di beberapa buku fisika [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks transisi satu langkah $P$ berukuran $m \times m$ memiliki entri baris $i$, kolom $j$ berupa $p_{ij} = P(X_{n+1} = j \mid X_n = i)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah baca wajib: **dari baris $i$ menuju kolom $j$**. Sebagai contoh, $p_{12}$ dibaca dari keadaan 1 pindah ke keadaan 2 dalam satu langkah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cuaca $\{1=\text{Cerah}, 2=\text{Hujan}\}$, bila dari Cerah ke Hujan $0{,}3$ dan dari Hujan ke Cerah $0{,}4$, maka $P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$. Latihan: identifikasi arti nilai $0{,}4$ dan hitung peluang bertahan Hujan ($p_{22}$).</p>
  <h4>Batas Cakupan</h4><p>Seluruh Buku 23 memakai konvensi **stokastik baris** (vektor peluang di kiri: $\pi P$), bukan konvensi kolom ($P\pi$).</p>
  <h4>Keterkaitan</h4><p>Mewujudkan peluang bersyarat Bab 3 dalam bentuk matriks yang siap digambar di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membaca $p_{12}$ sebagai peluang pindah dari keadaan 2 ke keadaan 1.</p>
  </details>
  <details>
  <summary><h3>B. Dua syarat sah matriks stokastik baris</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan uji wajib keabsahan matriks transisi: seluruh entri tak-negatif dan setiap baris berjumlah tepat 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah suatu matriks angka layak menjadi matriks transisi rantai Markov dan menemukan baris yang cacat.</p>
  <h4>Poin bahasan</h4><p>Syarat 1: $0 \le p_{ij} \le 1$ untuk semua $i, j$; Syarat 2: $\sum_{j=1}^m p_{ij} = 1$ untuk setiap baris $i$; alasan mengapa jumlah kolom TIDAK harus bernilai $1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks persegi $P$ disebut stokastik baris (row-stochastic) bila semua entrinya tak-negatif dan jumlah setiap barisnya tepat sama dengan $1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua langkah: (1) periksa $\min_{i,j} p_{ij} \ge 0$; (2) hitung $r_i = \sum_j p_{ij}$ untuk setiap $i = 1, 2, \text{hingga } m$ dan pastikan semua $r_i = 1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: matriks $P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$ sah karena jumlah baris 1 dan 2 sama dengan $1$ (meski jumlah kolom 1 adalah $1{,}1$ dan kolom 2 adalah $0{,}9$). Latihan: uji kelayakan matriks $\begin{pmatrix} 0{,}5 & 0{,}4 & 0{,}1 \\ 0{,}2 & 0{,}6 & 0{,}1 \\ 0{,}3 & 0{,}3 & 0{,}4 \end{pmatrix}$ dan perbaiki baris yang gagal.</p>
  <h4>Batas Cakupan</h4><p>Sifat spektral nilai eigen matriks stokastik ($\lambda_1 = 1$) tidak diturunkan di sini; cukup di cabang Aljabar dan Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjamin aksioma peluang terpenuhi saat mengoperasikan perkalian matriks di Bab 6-9.</p>
  <h4>Kesalahan umum</h4><p>Menolak matriks transisi yang sah hanya karena jumlah kolomnya tidak sama dengan $1$.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun matriks dari data proporsi perpindahan</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi tabel cacah transisi hasil pengamatan lapangan menjadi matriks peluang transisi empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah matriks frekuensi perpindahan $N = [n_{ij}]$ menjadi matriks stokastik baris $\hat{P} = [n_{ij} / n_{i\cdot}]$.</p>
  <h4>Poin bahasan</h4><p>Menghitung total baris $n_{i\cdot} = \sum_j n_{ij}$; pembagian tiap entri baris oleh $n_{i\cdot}$; perlakuan khusus saat baris memiliki total nol (tidak ada pengamatan); pembulatan yang menjaga jumlah baris $1{,}00$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran frekuensi maksimum untuk peluang transisi adalah $\hat{p}_{ij} = \frac{n_{ij}}{\sum_k n_{ik}}$ dengan syarat $\sum_k n_{ik} > 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan tiap baris tabel cacah untuk mendapat $n_{i\cdot}$; (2) bagi setiap $n_{ij}$ dengan $n_{i\cdot}$; (3) cek jumlah tiap baris sama dengan $1{,}00$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 200 pelanggan Merek A bulan lalu, 160 bertahan di A dan 40 pindah ke B; dari 100 pelanggan B, 30 pindah ke A dan 70 bertahan di B. Maka $\hat{P} = \begin{pmatrix} 160/200 & 40/200 \\ 30/100 & 70/100 \end{pmatrix} = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$. Latihan: susun $\hat{P}$ untuk data 3 kelas dengan total baris 50, 80, dan 120.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas selang kepercayaan maupun uji kebaikan suai untuk taksiran $\hat{p}_{ij}$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input angka nyata untuk tabel transisi Bab 11 dan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membagi $n_{ij}$ dengan total seluruh pengamatan $N$ alih-alih total baris asal $n_{i\cdot}$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus khusus: matriks identitas, deterministik, dan serap</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola ekstrem matriks transisi yang sering muncul sebagai contoh dasar maupun jebakan soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan makna fisis dari baris satuan, matriks identitas, dan matriks permutasi deterministik.</p>
  <h4>Poin bahasan</h4><p>Keadaan serap ($p_{ii} = 1$, sekali masuk tak bisa keluar); matriks identitas $I$ (sistem beku); matriks dengan entri hanya $0$ dan $1$ (evolusi deterministik); baris bernilai sama semua (barisan i.i.d.) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan $i$ disebut keadaan serap (absorbing) apabila $p_{ii} = 1$ sehingga seluruh $p_{ij} = 0$ untuk $j \neq i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ciri baca cepat: jika semua baris $P$ identik ($\mathbf{r}_1 = \mathbf{r}_2$), proses sebenarnya i.i.d.; jika $p_{ii} = 1$, proses berhenti di keadaan $i$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem status akun {Aktif, Ditutup}, akun yang sudah ditutup tidak aktif kembali sehingga baris 2 adalah $(0, 1)$, misal $P = \begin{pmatrix} 0{,}95 & 0{,}05 \\ 0 & 1 \end{pmatrix}$. Latihan: tafsirkan dinamika dari matriks permutasi $P = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4><p>Teorema waktu serap rata-rata dan probabilitas penyerapan dibahas secara penuh pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh batas yang memperjelas pembacaan diagram di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira matriks dengan angka $0$ dan $1$ selalu salah karena terlihat tidak memiliki unsur acak.</p>
  </details>
  <details>
  <summary><h3>E. Matriks stokastik ganda sebagai kasus khusus simetris</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sekilas matriks di mana jumlah baris maupun jumlah kolom sama-sama bernilai 1 sebagai pembeda dari matriks biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali matriks stokastik ganda (doubly stochastic) dan membedakannya dari syarat wajib stokastik baris.</p>
  <h4>Poin bahasan</h4><p>Definisi $\sum_j p_{ij} = 1$ sekaligus $\sum_i p_{ij} = 1$; contoh matriks simetris 2-keadaan dan jalan acak melingkar; catatan penting bahwa stokastik ganda bersifat opsional, bukan syarat sah [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks stokastik ganda adalah matriks stokastik baris yang setiap jumlah kolomnya juga tepat sama dengan $1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ganda: cek $\sum_j p_{ij} = 1$ untuk semua $i$ dan $\sum_i p_{ij} = 1$ untuk semua $j$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}3 & 0{,}7 \end{pmatrix}$ bersifat stokastik ganda karena tiap baris dan kolom berjumlah $1$. Latihan: cari nilai $x, y$ agar $\begin{pmatrix} 0{,}5 & 0{,}2 & 0{,}3 \\ x & 0{,}6 & 0{,}2 \\ 0{,}3 & y & 0{,}5 \end{pmatrix}$ menjadi stokastik ganda.</p>
  <h4>Batas Cakupan</h4><p>Bukti bahwa sebaran stasioner stokastik ganda selalu seragam diberikan pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pembedaan syarat baris vs kolom dari Bab 4 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memaksa matriks data pelanggan yang tidak simetris agar jumlah kolomnya dipaksakan menjadi $1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Diagram transisi</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan matriks transisi menjadi graf berarah berlabel peluang agar struktur alur, putaran sendiri, dan jalan pintas sistem langsung terlihat secara visual.</p>
  <details>
  <summary><h3>A. Aturan dasar simpul, panah berarah, dan bobot peluang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan komponen baku graf transisi: lingkaran sebagai keadaan, panah sebagai transisi positif, dan angka di panah sebagai p_ij.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram transisi yang bersih dan lengkap dari matriks $2\times 2$ maupun $3\times 3$.</p>
  <h4>Poin bahasan</h4><p>Satu simpul per keadaan; panah berarah $i \to j$ hanya digambar jika $p_{ij} > 0$; bobot $p_{ij}$ diletakkan dekat panah asal; larangan menggambar panah untuk entri bernilai $0$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram transisi adalah graf berarah berbobot $G = (S, E)$ dengan himpunan simpul $S$ dan sisi berarah $(i, j) \in E$ bila dan hanya bila $p_{ij} > 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cek gambar: untuk setiap simpul $i$, jumlah bobot seluruh panah yang keluar dari $i$ (termasuk putaran balik $i \to i$) wajib tepat sama dengan $1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$, gambar 2 simpul (1 dan 2), panah $1\to 2$ berbobot $0{,}3$, $2\to 1$ berbobot $0{,}4$, serta putaran balik $1\to 1$ ($0{,}7$) dan $2\to 2$ ($0{,}6$). Latihan: gambar diagram untuk matriks 3 keadaan dengan dua entri nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak graf otomatis untuk sistem puluhan keadaan; cukup gambar manual rapi hingga 5 simpul.</p>
  <h4>Keterkaitan</h4><p>Menyajikan tampilan visual dari matriks Bab 4 sebelum menghitung lintasan dua langkah di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggambar putaran balik (self-loop) untuk peluang bertahan $p_{ii} > 0$ sehingga jumlah panah keluar kurang dari $1$.</p>
  </details>
  <details>
  <summary><h3>B. Mengubah diagram transisi kembali ke matriks P</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembacaan terbalik dari graf berarah menuju matriks stokastik baris tanpa kehilangan satu pun entri nol atau self-loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak matriks $P$ eksak dari sebarang diagram transisi 3-4 simpul dan memverifikasi jumlah setiap baris.</p>
  <h4>Poin bahasan</h4><p>Memilih satu simpul asal $i$ pada satu waktu; mencatat seluruh panah keluar beserta bobotnya ke kolom $j$; mengisi angka $0$ pada pasangan tanpa panah; audit akhir jumlah baris [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi diagram-ke-matriks adalah pemetaan setiap sisi berarah $i \xrightarrow{w} j$ menjadi entri $p_{ij} = w$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 4 langkah: (1) kunci urutan simpul untuk baris dan kolom; (2) fokus ke simpul $i$; (3) salin bobot semua panah keluar ke baris $i$; (4) isi $0$ untuk sisanya lalu jumlahkan baris [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika simpul 3 hanya memiliki panah $3 \to 1$ berbobot $0{,}25$ dan putaran $3 \to 3$ berbobot $0{,}75$ (tanpa panah ke 2), baris 3 adalah $(0{,}25; 0; 0{,}75)$. Latihan: susun matriks $4\times 4$ dari diagram rantai linier dengan pantulan di kedua ujung.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas representasi daftar ketetanggaan (adjacency list) untuk pemrograman komputer.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konversi matriks-ke-diagram di subbab A untuk penguatan timbal balik.</p>
  <h4>Kesalahan umum</h4><p>Membaca panah yang masuk ke simpul $i$ alih-alih panah yang keluar dari simpul $i$ saat mengisi baris $i$.</p>
  </details>
  <details>
  <summary><h3>C. Membaca struktur jalan pintas dan keadaan buntu</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram untuk langsung mengenali pola satu arah, keadaan terisolasi, atau putaran tertutup tanpa melakukan perkalian matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi simpul serap, transisi satu arah, dan rute terpendek antardua keadaan langsung dari diagram.</p>
  <h4>Poin bahasan</h4><p>Simpul serap tampak sebagai lingkaran dengan satu putaran balik bernilai $1$ tanpa panah keluar lain; jalur satu arah membentuk jembatan tak terbalikkan; jumlah langkah minimum dari simpul $i$ ke $j$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan $j$ dapat dicapai dari $i$ dalam $k$ langkah jika terdapat lintasan berarah sepanjang $k$ sisi dari $i$ ke $j$ dengan semua bobot positif [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji visual ketercapaian: telusuri panah berarah dari $i$; jika tidak ada jalan keluar dari suatu himpunan simpul $C$, sistem akan terperangkap di dalam $C$ begitu memasukinya [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem kredit {Lancar, Menunggak, Gagal Bayar}, bila Gagal Bayar hanya memiliki putaran balik $1{,}0$, status itu langsung dikenali sebagai keadaan buntu. Latihan: tentukan panjang rute terpendek dari simpul 1 ke simpul 4 pada diagram rantai 4 keadaan.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi formal kelas komunikasi, sifat periodik, dan rekuren/transien dipelajari secara penuh di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi visual sebelum menghitung peluang dua langkah lewat penjumlahan rute di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua simpul saling terhubung dua arah padahal panah yang ada hanya satu arah.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung bobot rute 2 langkah dari diagram</h3></summary>
  <p><strong>Catatan:</strong> Memakai graf untuk mendaftar seluruh rute dua langkah i -> k -> j lalu mengalikan bobot dan menjumlahkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan peluang transisi dua langkah $p_{ij}^{(2)}$ langsung dari diagram dengan menjumlahkan hasil kali bobot semua rute 2 langkah.</p>
  <h4>Poin bahasan</h4><p>Daftar setiap simpul perantara $k$; perkalian bobot sepanjang rute $p_{ik} \cdot p_{kj}$; penjumlahan seluruh rute menuju $j$; penekanan bahwa rute $i \to i \to j$ dan $i \to j \to j$ termasuk rute 2 langkah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot satu rute 2 langkah $i \to k \to j$ adalah hasil kali $p_{ik} p_{kj}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus rute: $p_{ij}^{(2)} = \sum_{k \in S} p_{ik} p_{kj}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$, dua rute 2 langkah dari $1$ ke $2$ adalah $1\to 1\to 2$ ($0{,}7 \times 0{,}3 = 0{,}21$) dan $1\to 2\to 2$ ($0{,}3 \times 0{,}6 = 0{,}18$). Total $p_{12}^{(2)} = 0{,}39$. Latihan: hitung $p_{21}^{(2)}$ dengan metode penjumlahan rute serupa.</p>
  <h4>Batas Cakupan</h4><p>Untuk lebih dari 3 langkah atau lebih dari 4 simpul, daftar rute manual cepat membesar sehingga wajib beralih ke perkalian matriks di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif terkuat menuju penurunan aljabar Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan rute yang menggunakan putaran balik di simpul awal atau simpul tujuan.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan efisiensi diagram dan matriks</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kapan sebaiknya memakai diagram transisi dan kapan harus beralih ke matriks P saat memodelkan dan mempresentasikan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi yang paling efektif (diagram vs matriks) sesuai jumlah keadaan dan tujuan analisis.</p>
  <h4>Poin bahasan</h4><p>Kelebihan diagram untuk komunikasi, deteksi nol, dan cek rute pendek pada $|S| \le 5$; keunggulan matriks untuk hitungan $n$-langkah, aljabar komputer, dan $|S| \ge 6$; praktik baik menampilkan keduanya berdampingan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan graf adalah rasio jumlah panah positif terhadap maksimum $m^2$ entri matriks [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pilih: pakai diagram untuk menjelaskan struktur ($m \le 5$ atau matriks jarang); pakai matriks untuk perhitungan numerik, verifikasi jumlah baris, dan ekspansi pangkat $P^n$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model inventori 4 tingkat lebih mudah dipahami tim operasional lewat diagram panah, tetapi hitungan peluang stok kosong bulan ke-12 lebih cepat lewat perkalian matriks. Latihan: pilih representasi utama dan pendukung untuk sistem 10 status antrean.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pustaka visualisasi kode tertentu seperti Graphviz atau NetworkX.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian representasi visual Bab 5 sebelum masuk ke perhitungan aljabar Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan menggambar seluruh panah pada matriks padat $8\times 8$ sehingga diagram menjadi benang kusut tak terbaca.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peluang transisi dua langkah</h2></summary>
<p><strong>Catatan:</strong> Menurunkan peluang berpindah dari keadaan i ke keadaan j dalam tepat dua langkah lewat hukum peluang total dan perkalian matriks P^2.</p>
  <details>
  <summary><h3>A. Penurunan peluang dua langkah lewat hukum peluang total</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara formal mengapa p_ij^(2) sama dengan jumlah p_ik dikali p_kj untuk semua keadaan perantara k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus $p_{ij}^{(2)} = \sum_k p_{ik} p_{kj}$ dari partisi keadaan di langkah pertama dan sifat Markov.</p>
  <h4>Poin bahasan</h4><p>Definisi $p_{ij}^{(2)} = P(X_2 = j \mid X_0 = i)$; partisi atas semua $X_1 = k$; penerapan sifat Markov untuk menghapus syarat $X_0 = i$ pada faktor kedua; pengaitan dengan perkalian baris kali kolom [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang transisi dua langkah adalah $p_{ij}^{(2)} = P(X_{n+2} = j \mid X_n = i)$, yang tidak bergantung pada $n$ untuk rantai homogen [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$p_{ij}^{(2)} = \sum_{k \in S} P(X_2=j \mid X_1=k, X_0=i)P(X_1=k \mid X_0=i) = \sum_{k \in S} p_{ik} p_{kj}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$, peluang pelanggan merek 1 kembali berada di merek 1 setelah 2 bulan adalah $p_{11}^{(2)} = (0{,}8)(0{,}8) + (0{,}2)(0{,}3) = 0{,}64 + 0{,}06 = 0{,}70$. Latihan: buktikan $p_{22}^{(2)} = 0{,}55$ dengan mempartisi $X_1 = 1$ dan $X_1 = 2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk rantai Markov homogen; pada rantai tak homogen gunakan $p_{ik}(0) p_{kj}(1)$.</p>
  <h4>Keterkaitan</h4><p>Menyambung intuisi rute Bab 5 Subbab D ke bukti formal yang diperumum di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengkuadratkan setiap entri matriks secara langsung ($(p_{ij})^2$) alih-alih mengalikan baris dengan kolom.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung matriks P kuadrat dari perkalian baris kali kolom</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan seluruh entri matriks P^2 untuk ukuran 2x2 dan 3x3 secara rapi dan minim salah hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P^2 = P \cdot P$ tanpa salah indeks dan memverifikasi bahwa jumlah setiap barisnya tetap $1$.</p>
  <h4>Poin bahasan</h4><p>Pola perkalian baris $i$ dengan kolom $j$; sifat tertutup matriks stokastik (hasil kali dua matriks stokastik baris tetap stokastik baris); pengecekan cepat jumlah baris $P^2$ sebagai detektor salah hitung [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks transisi dua langkah adalah kuadrat matriks $P^{(2)} = P^2$ dengan entri $(i, j)$ sebesar $p_{ij}^{(2)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $2\times 2$: jika $P = \begin{pmatrix} 1-a & a \\ b & 1-b \end{pmatrix}$, maka $P^2 = \begin{pmatrix} (1-a)^2+ab & a(2-a-b) \\ b(2-a-b) & (1-b)^2+ab \end{pmatrix}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $a=0{,}2, b=0{,}3$, diperoleh $P^2 = \begin{pmatrix} 0{,}70 & 0{,}30 \\ 0{,}45 & 0{,}55 \end{pmatrix}$; cek baris 1 $= 1{,}00$ dan baris 2 $= 1{,}00$. Latihan: hitung $P^2$ untuk matriks 3 keadaan dengan baris $(0{,}5; 0{,}5; 0)$, $(0{,}2; 0{,}5; 0{,}3)$, dan $(0; 0{,}4; 0{,}6)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma perkalian matriks cepat (Strassen) atau komputasi matriks besar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan batu loncatan menuju persamaan Chapman-Kolmogorov di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Tertukar saat mengalikan kolom $i$ dengan baris $j$ (menghitung $P^T$ bukan $P^2$).</p>
  </details>
  <details>
  <summary><h3>C. Menafsirkan makna entri diagonal dan luar diagonal P^2</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bertahan terus selama 2 langkah dari berada di keadaan yang sama lagi pada langkah ke-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan matematis dan fisis antara $p_{ii}^{(2)}$ dan $(p_{ii})^2$.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $p_{ii}^{(2)} = p_{ii}^2 + \sum_{k \neq i} p_{ik} p_{ki}$; makna suku kedua sebagai peluang keluar lalu balik lagi; perbandingan $p_{ii}^{(2)} \ge p_{ii}^2$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang bertahan murni 2 langkah adalah $P(X_1=i, X_2=i \mid X_0=i) = p_{ii}^2$, sedangkan peluang kembali di langkah 2 adalah $p_{ii}^{(2)} = P(X_2=i \mid X_0=i)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih kembalian: $p_{ii}^{(2)} - p_{ii}^2 = \sum_{k \neq i} p_{ik} p_{ki} \ge 0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$, peluang pelanggan tetap di merek 1 selama dua bulan penuh tanpa pindah adalah $0{,}8^2 = 0{,}64$, tetapi peluang berada di merek 1 pada bulan ke-2 adalah $0{,}70$ (selisih $0{,}06$ berasal dari yang pindah ke 2 lalu kembali). Latihan: hitung peluang kembali setelah sempat pindah pada matriks cuaca $a=0{,}3, b=0{,}4$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan peluang kunjungan pertama (first passage probability) $f_{ij}^{(2)}$ diulas singkat pada latihan Bab 14 dan mendalam di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kebingungan klasik yang sering muncul saat membandingkan bab ini dengan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjawab $p_{ii}^{(2)}$ saat soal secara eksplisit menanyakan peluang tetap di keadaan $i$ tanpa pernah berpindah.</p>
  </details>
  <details>
  <summary><h3>D. Peluang dua langkah pada matriks dengan banyak nol</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana entri nol pada P dapat terisi menjadi positif pada P^2 melalui keadaan perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menandai posisi yang baru terisi di $P^2$ dengan memanfaatkan visualisasi jembatan dua langkah.</p>
  <h4>Poin bahasan</h4><p>Fenomena pengisian nol (fill-in): $p_{ij} = 0$ tidak berarti $p_{ij}^{(2)} = 0$; contoh rantai linier $1 \leftrightarrow 2 \leftrightarrow 3$; sifat paritas pada rantai bipartit (tetap nol pada langkah genap/ganjil tertentu) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan $(i, j)$ mengalami transisi tak langsung 2 langkah apabila $p_{ij} = 0$ namun $p_{ij}^{(2)} > 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: $p_{ij}^{(2)} > 0$ bila dan hanya bila terdapat minimal satu $k$ sedemikian sehingga $p_{ik} > 0$ dan $p_{kj} > 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = \begin{pmatrix} 0 & 1 & 0 \\ 0{,}5 & 0 & 0{,}5 \\ 0 & 1 & 0 \end{pmatrix}$, meskipun $p_{13} = 0$, diperoleh $p_{13}^{(2)} = 1 \times 0{,}5 = 0{,}5$; sedangkan $p_{11}^{(2)} = 0{,}5$ dan $p_{12}^{(2)} = 0$ karena setiap langkah selalu berpindah kelompok paritas. Latihan: tentukan pola nol dan positif $P^2$ pada siklus 4 simpul.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formal periodisitas graf ($d(i)$) dipelajari pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menyambung rute terpendek diagram Bab 5 Subbab C dengan hitungan aljabar matriks.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan nol pada $P$ bersifat permanen pada seluruh pangkat $P^n$.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan silang dua langkah lewat pohon peluang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perhitungan matriks P^2 dengan diagram pohon bercabang dua tingkat untuk memastikan tidak ada kesalahan hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat pohon peluang dua tingkat dari satu keadaan awal dan memverifikasi kecocokan jumlah cabangnya dengan satu baris $P^2$.</p>
  <h4>Poin bahasan</h4><p>Pembangunan pohon 2 tingkat dari $X_0 = i$; perkalian peluang di tiap cabang; penjumlahan daun berujung sama $X_2 = j$; cek total semua daun sama dengan $1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon dua langkah adalah representasi bertingkat dari semua lintasan $(i, k, j)$ dengan bobot $p_{ik}p_{kj}$ di tiap daun [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi silang: jumlah bobot daun berakhir di $j$ wajib sama persis dengan entri baris $i$, kolom $j$ pada $P^2$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $X_0 = 1$ pada cuaca $P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$, empat daun adalah $(1,1,1)=0{,}49$, $(1,1,2)=0{,}21$, $(1,2,1)=0{,}12$, $(1,2,2)=0{,}18$; gabung berujung 1 $=0{,}61$ dan berujung 2 $=0{,}39$, tepat sama dengan baris 1 matriks $P^2$. Latihan: cek baris 2 matriks $P^2$ memakai pohon 2 tingkat.</p>
  <h4>Batas Cakupan</h4><p>Pohon menjadi terlalu lebar untuk $|S| \ge 4$ atau $n \ge 3$, sehingga hanya dipakai sebagai alat verifikasi awal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan mandiri Bab 14 dan membuka generalisasi $m + n$ langkah di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan cabang yang berbeda pada langkah ke-1 tanpa menjumlahkan peluang daunnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persamaan Chapman-Kolmogorov</h2></summary>
<p><strong>Catatan:</strong> Memperumum aturan dua langkah menjadi identitas fundamental p_ij^(m+n) = sum_k p_ik^(m) p_kj^(n) serta hubungan matriks P^(m+n) = P^m P^n.</p>
  <details>
  <summary><h3>A. Rumusan dan bukti persamaan Chapman-Kolmogorov</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas pemisahan waktu m + n menjadi dua segmen berurutan m langkah dan n langkah melalui keadaan perantara k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan membuktikan persamaan Chapman-Kolmogorov untuk rantai Markov waktu diskret homogen.</p>
  <h4>Poin bahasan</h4><p>Peluang transisi $n$-langkah $p_{ij}^{(n)} = P(X_n = j \mid X_0 = i)$; partisi atas keadaan di waktu perantara $X_m = k$; penerapan sifat Markov dan homogenitas; notasi matriks ringkas $P^{(m+n)} = P^{(m)} P^{(n)}$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua bilangan bulat tak-negatif $m, n \ge 0$ dan semua $i, j \in S$, persamaan Chapman-Kolmogorov berbunyi $p_{ij}^{(m+n)} = \sum_{k \in S} p_{ik}^{(m)} p_{kj}^{(n)}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam bentuk matriks (dengan $P^{(0)} = I$): $P^{(m+n)} = P^{(m)} P^{(n)}$. Konsekuensi induksi: $P^{(n)} = P^n$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang transisi 4 langkah dari $i$ ke $j$ dapat dihitung melalui $P^4 = P^2 \cdot P^2$, menghemat perkalian dibandingkan menghitung $P \cdot P \cdot P \cdot P$ secara berurutan. Latihan: tunjukkan bahwa $P^{(3)} = P \cdot P^2$ dan $P^2 \cdot P$ menghasilkan matriks identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bentuk diferensial persamaan Chapman-Kolmogorov (persamaan maju/mundur Kolmogorov) untuk waktu kontinu.</p>
  <h4>Keterkaitan</h4><p>Memperumum Bab 6 dan menjadi mesin utama perhitungan Bab 8-9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $p_{ij}^{(m+n)}$ dengan menjumlahkan $p_{ij}^{(m)} + p_{ij}^{(n)}$ alih-alih mengalikan matriks.</p>
  </details>
  <details>
  <summary><h3>B. Sifat tertutup dan asosiatif pada pangkat matriks P^n</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa urutan pengelompokan perkalian matriks tidak mengubah hasil serta cara memanfaatkan perpangkatan biner untuk n besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P^4$, $P^6$, atau $P^8$ dengan jumlah perkalian matriks minimum memakai hukum asosiatif.</p>
  <h4>Poin bahasan</h4><p>Sifat asosiatif $(P^a P^b) P^c = P^a (P^b P^c)$; strategi squaring berulang ($P \to P^2 \to P^4 \to P^8$); jumlah baris setiap $P^n$ tetap $1$ sebagai audit numerik [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perpangkatan biner (exponentiation by squaring) menghitung $P^n$ dalam sekitar $\log_2 n$ perkalian matriks [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n = 6$: hitung $P^2 = P\cdot P$, lalu $P^4 = P^2 \cdot P^2$, lalu $P^6 = P^4 \cdot P^2$ (hanya 3 kali perkalian matriks, bukan 5) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$, $P^2 = \begin{pmatrix} 0{,}70 & 0{,}30 \\ 0{,}45 & 0{,}55 \end{pmatrix}$ dan $P^4 = (P^2)^2 = \begin{pmatrix} 0{,}625 & 0{,}375 \\ 0{,}5625 & 0{,}4375 \end{pmatrix}$. Latihan: susun urutan perkalian paling hemat untuk menghitung $P^{10}$.</p>
  <h4>Batas Cakupan</h4><p>Diagonalisasi matriks $P = VDV^{-1}$ untuk rumus tertutup umum $P^n$ hanya dikenalkan singkat pada subbab C.</p>
  <h4>Keterkaitan</h4><p>Mempercepat seluruh perhitungan peramalan beberapa bulan pada Bab 9 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa perkalian matriks secara umum tidak komutatif saat bekerja dengan rantai tak homogen ($P^{(0)}P^{(1)} \neq P^{(1)}P^{(0)}$).</p>
  </details>
  <details>
  <summary><h3>C. Rumus tertutup P^n untuk rantai dua keadaan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksplisit pangkat ke-n matriks 2x2 agar pembaca dapat melihat langsung pola peluruhan menuju keseimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rumus tertutup $P^n$ untuk matriks $2\times 2$ guna menghitung peluang setelah sembarang langkah $n$.</p>
  <h4>Poin bahasan</h4><p>Parameterisasi $a = p_{12}, b = p_{21}$ dengan $0 \lt  a + b \le 2$; faktor peluruhan $(1 - a - b)^n$; nilai batas saat $n$ membesar menuju $(b/(a+b), a/(a+b))$; cek konsistensi di $n = 0$ dan $n = 1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $P = \begin{pmatrix} 1-a & a \\ b & 1-b \end{pmatrix}$ dengan $a+b > 0$, laju peluruhan memori adalah $\lambda = 1 - a - b$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus tertutup: $P^n = \frac{1}{a+b}\begin{pmatrix} b & a \\ b & a \end{pmatrix} + \frac{(1-a-b)^n}{a+b}\begin{pmatrix} a & -a \\ -b & b \end{pmatrix}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $a=0{,}2, b=0{,}3$, maka $a+b=0{,}5$ dan $1-a-b=0{,}5$. Untuk $n=4$: $p_{11}^{(4)} = 0{,}6 + 0{,}4(0{,}5)^4 = 0{,}6 + 0{,}025 = 0{,}625$, tepat cocok dengan hasil squaring. Latihan: hitung $p_{21}^{(5)}$ menggunakan rumus tertutup tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian teori sebaran stasioner umum untuk $m \ge 3$ berada pada cakupan Buku 24.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti cepat mengapa ketergantungan awal menghilang eksponensial seiring bertambahnya $n$.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus saat $a = b = 0$ (pembagian oleh nol), padahal saat itu $P = I$ sehingga $P^n = I$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung peluang bersyarat lintas jarak waktu berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memakai sifat Markov dan Chapman-Kolmogorov untuk menghitung P(X_7 = j | X_3 = i, X_1 = r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan peluang bersyarat antara dua waktu sembarang menjadi entri $p_{ij}^{(t_2 - t_1)}$ pada rantai homogen.</p>
  <h4>Poin bahasan</h4><p>Pergeseran waktu $P(X_{t+n}=j \mid X_t=i) = p_{ij}^{(n)}$; penghapusan kondisi masa lalu yang lebih awal dari $t_1$; kasus gabungan kejadian $P(X_2=k, X_5=j \mid X_0=i) = p_{ik}^{(2)} p_{kj}^{(3)}$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih waktu $n = t_2 - t_1 > 0$ adalah satu-satunya parameter waktu yang menentukan peluang transisi homogen dari $t_1$ ke $t_2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan segmen berantai: $P(X_a=u, X_b=v \mid X_0=i) = p_{iu}^{(a)} p_{uv}^{(b-a)}$ untuk $0 \lt  a \lt  b$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila rantai homogen memiliki $P^2$ dan $P^3$ diketahui, maka $P(X_5=1, X_2=2 \mid X_0=1) = p_{12}^{(2)} \cdot p_{21}^{(3)}$. Latihan: sederhanakan $P(X_{10}=3 \mid X_6=1, X_4=2, X_1=3)$ menjadi entri satu pangkat matriks.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghalusan mundur (backward smoothing) $P(X_a = u \mid X_0 = i, X_b = v)$ secara mendalam; cukup dibedakan dari transisi maju.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat Markov Bab 3 langsung ke penerapan prediksi bertahap di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pangkat $P^5$ alih-alih $P^3$ saat menghitung transisi dari $X_2$ ke $X_5$.</p>
  </details>
  <details>
  <summary><h3>E. Menguji kewajaran numerik hasil P^n</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa singkat untuk memastikan matriks pangkat tinggi bebas dari salah perkalian maupun salah pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit hasil $P^n$ menggunakan tiga cek cepat: batas interval $[0,1]$, jumlah baris tepat $1$, dan kecenderungan penyusutan perbedaan antarbaris.</p>
  <h4>Poin bahasan</h4><p>Pengecekan $0 \le p_{ij}^{(n)} \le 1$; pengecekan jumlah tiap baris $1 \pm 10^{-4}$ akibat pembulatan; pengamatan selisih baris maksimum $\max_{i,r} |p_{ij}^{(n)} - p_{rj}^{(n)}|$ yang tidak pernah membesar [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kolom ke-$j$ pada langkah $n$ adalah $\Delta_j^{(n)} = \max_i p_{ij}^{(n)} - \min_i p_{ij}^{(n)}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat kontraksi: untuk setiap matriks stokastik baris $P$, berlaku $\Delta_j^{(n+1)} \le \Delta_j^{(n)}$ untuk semua kolom $j$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $a=0{,}2, b=0{,}3$, rentang kolom 1 menyusut dari $0{,}50$ ($P^1$) menjadi $0{,}25$ ($P^2$) lalu $0{,}0625$ ($P^4$). Jika hitung manual menghasilkan rentang membesar, pasti ada salah hitung. Latihan: periksa apakah matriks hasil $P^2$ dengan baris $(0{,}6; 0{,}45)$ lulus audit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema koefisien ergodik Dobrushin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin audit angka sebelum menyusun distribusi keadaan di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan entri $P^2$ ke satu desimal sebelum mengalikannya kembali untuk mencari $P^4$ (galat pembulatan menumpuk).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sebaran awal dan sebaran setelah n langkah</h2></summary>
<p><strong>Catatan:</strong> Memperluas pertanyaan dari jika mulai di keadaan tertentu i menjadi jika keadaan awal mengikuti sebaran peluang pi^(0) melalui perkalian vektor baris pi^(n) = pi^(0) P^n.</p>
  <details>
  <summary><h3>A. Vektor sebaran awal pi^(0) sebagai titik tolak</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peluang awal seluruh keadaan sistem dalam satu vektor baris berjumlah 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan vektor sebaran awal $\pi^{(0)}$ baik untuk keadaan awal pasti maupun keadaan awal acak.</p>
  <h4>Poin bahasan</h4><p>Definisi $\pi^{(0)} = (\pi^{(0)}_1, \pi^{(0)}_2, \text{hingga } \pi^{(0)}_m)$ dengan $\pi^{(0)}_i = P(X_0 = i)$; kasus awal pasti sebagai vektor basis satuan $e_i$; kasus awal berupa pangsa pasar saat ini [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran awal (initial distribution) adalah vektor baris tak-negatif $\pi^{(0)}$ yang memenuhi $\sum_{i \in S} \pi^{(0)}_i = 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika diketahui pasti $X_0 = 2$ pada 3 keadaan, tulis $\pi^{(0)} = (0, 1, 0)$. Jika pangsa pasar awal 50%, 30%, 20%, tulis $\pi^{(0)} = (0{,}5; 0{,}3; 0{,}2)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sistem cuaca 2 keadaan dengan ramalan hari ini 80% Cerah dan 20% Hujan, maka $\pi^{(0)} = (0{,}8; 0{,}2)$. Latihan: susun $\pi^{(0)}$ untuk 4 status antrean jika sistem baru mulai dalam keadaan kosong.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas inferensi sebaran awal yang tak teramati (filter HMM); di sini $\pi^{(0)}$ diketahui.</p>
  <h4>Keterkaitan</h4><p>Menyambung distribusi marjinal awal Bab 1 ke peramalan vektor pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $\pi^{(0)}$ sebagai vektor kolom lalu mencoba mengalikannya di sebelah kiri matriks $P$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung sebaran satu langkah pi^(1) = pi^(0) P</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sebaran keadaan pada waktu 1 sebagai kombinasi linear baris-baris matriks P berbobot peluang awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\pi^{(1)} = \pi^{(0)} P$ dan menafsirkan tiap komponennya sebagai peluang tak bersyarat $P(X_1 = j)$.</p>
  <h4>Poin bahasan</h4><p>Penerapan hukum peluang total $\pi^{(1)}_j = \sum_i \pi^{(0)}_i p_{ij}$; bentuk perkalian vektor baris dengan matriks; interpretasi sebagai pergeseran massa peluang antar-keadaan; cek $\sum_j \pi^{(1)}_j = 1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran langkah pertama adalah vektor baris $\pi^{(1)}$ dengan entri $\pi^{(1)}_j = P(X_1 = j)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\pi^{(1)}_j = \sum_{i=1}^m \pi^{(0)}_i p_{ij} \iff \pi^{(1)} = \pi^{(0)} P$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $\pi^{(0)} = (0{,}4; 0{,}6)$ dan $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$, maka $\pi^{(1)}_1 = 0{,}4(0{,}8)+0{,}6(0{,}3) = 0{,}50$ dan $\pi^{(1)}_2 = 0{,}4(0{,}2)+0{,}6(0{,}7) = 0{,}50$. Latihan: hitung $\pi^{(1)}$ bila $\pi^{(0)} = (0{,}7; 0{,}3)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai konvensi vektor baris di kiri matriks stokastik baris.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rumus rekursif langkah-demi-langkah di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan komponen $\pi^{(0)}$ dengan baris $P$ alih-alih kolom $P$.</p>
  </details>
  <details>
  <summary><h3>C. Rumus rekursif pi^(n) dan rumus langsung pi^(0) P^n</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua jalur ekuivalen: iterasi vektor pi^(n) = pi^(n-1) P versus perpangkatan matriks pi^(n) = pi^(0) P^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih cara paling efisien antara iterasi vektor atau perpangkatan matriks sesuai kebutuhan soal.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi $\pi^{(n)} = \pi^{(n-1)}P = \pi^{(0)}P^n$; iterasi vektor hemat hitungan ($O(m^2)$ per langkah) untuk satu $\pi^{(0)}$; perpangkatan matriks unggul bila banyak skenario $\pi^{(0)}$ diuji sekaligus [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran setelah $n$ langkah adalah vektor baris $\pi^{(n)}$ dengan entri $\pi^{(n)}_j = P(X_n = j)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi: $\pi^{(1)} = \pi^{(0)}P, \ \pi^{(2)} = \pi^{(1)}P, \ \pi^{(3)} = \pi^{(2)}P$. Langsung: $\pi^{(n)} = \pi^{(0)}P^n$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melanjutkan $\pi^{(1)} = (0{,}50; 0{,}50)$ dengan $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$, maka $\pi^{(2)} = (0{,}50; 0{,}50)P = (0{,}55; 0{,}45)$ dan $\pi^{(3)} = (0{,}575; 0{,}425)$. Latihan: buktikan $\pi^{(2)}$ sama persis bila dihitung dengan $\pi^{(0)}P^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan waktu kontinu dengan matriks generator $Q$ dan eksponensial matriks $e^{Qt}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Chapman-Kolmogorov Bab 7 dengan latihan terapan Bab 9 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\pi^{(n)}$ dengan mengalikan pangkat skalar $(\pi^{(0)})^n P$.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah keadaan awal pasti menjadi vektor basis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa membaca satu baris P^n setara dengan mengalikan matriks P^n oleh vektor basis e_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatukan dua pertanyaan, yaitu peluang bersyarat dari keadaan $i$ dan peluang tak bersyarat dari $\pi^{(0)}$, dalam satu kerangka vektor.</p>
  <h4>Poin bahasan</h4><p>Identitas $e_i P^n =$ baris ke-$i$ dari $P^n$; makna campuran baris saat $\pi^{(0)}$ memiliki lebih dari satu komponen positif; latihan menerjemahkan soal cerita menjadi $e_i$ vs $\pi^{(0)}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor basis standar $e_i$ berisi angka $1$ di posisi ke-$i$ dan $0$ di semua posisi lainnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sebarang $i \in S$: $P(X_n = j \mid X_0 = i) = (e_i P^n)_j = p_{ij}^{(n)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pelanggan diketahui pasti memakai merek 2 hari ini, gunakan $\pi^{(0)} = (0, 1)$, sehingga $\pi^{(2)} = (0, 1)P^2 = (0{,}45; 0{,}55)$ (langsung baris 2 dari $P^2$). Latihan: tafsirkan beda makna antara $e_1 P^3$ dan $(0{,}5; 0{,}5)P^3$.</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya pada ruang keadaan berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyatukan sudut pandang Bab 6-7 dengan sudut pandang distribusi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $\pi^{(0)} = (0{,}5; 0{,}5)$ padahal soal secara eksplisit menyatakan keadaan awal diketahui pasti.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung peluang gabungan lintasan dari sebaran awal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pi^(0) dengan entri-entri transisi untuk menentukan peluang tepat satu urutan keadaan (X_0, X_1, X_2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang lintasan penuh $P(X_0=i_0, X_1=i_1, X_2=i_2)$ dengan mengalikan peluang awal dan peluang transisi berurutan.</p>
  <h4>Poin bahasan</h4><p>Rumus produk $\pi^{(0)}_{i_0} p_{i_0 i_1} p_{i_1 i_2}$; perbedaan antara peluang satu lintasan spesifik dan peluang hanya ujung akhir $\pi^{(2)}_{i_2}$; cek penjumlahan seluruh lintasan sama dengan $1$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang lintasan adalah fungsi massa bersama atas barisan $(X_0, X_1, \text{hingga } X_n)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X_0=i_0, X_1=i_1, X_2=i_2) = \pi^{(0)}_{i_0} \cdot p_{i_0 i_1} \cdot p_{i_1 i_2}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\pi^{(0)} = (0{,}4; 0{,}6)$ dan $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$, peluang lintasan $(1 \to 2 \to 1)$ adalah $0{,}4 \times 0{,}2 \times 0{,}3 = 0{,}024$. Latihan: hitung peluang lintasan $(2 \to 2 \to 1)$ lalu bandingkan dengan total $P(X_2 = 1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Viterbi untuk mencari lintasan paling mungkin pada model tersembunyi.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus lengkap dari lintasan Bab 1 hingga vektor distribusi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor $\pi^{(0)}_{i_0}$ saat menghitung peluang tak bersyarat dari suatu lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menghitung sebaran beberapa langkah</h2></summary>
<p><strong>Catatan:</strong> Berfokus pada teknik praktis, tabel penjejakan evolusi pi^(n), pengamatan laju konvergensi jangka pendek, serta batas akurasi numerik untuk n = 1 sampai 6.</p>
  <details>
  <summary><h3>A. Memilih metode iterasi vektor vs perpangkatan matriks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan beban operasi hitung tangan antara iterasi pi^(n) dan menghitung P^n terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan secara tepat kapan memakai iterasi vektor baris dan kapan memakai $P^n$ berdasarkan jumlah skenario awal.</p>
  <h4>Poin bahasan</h4><p>Biaya iterasi vektor $m^2$ perkalian per langkah; biaya perkalian dua matriks $m^3$ perkalian; aturan praktis satu titik awal vs banyak titik awal; efisiensi pada matriks jarang (sparse) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Beban hitung (arithmetic count) diukur dari banyaknya perkalian skalar yang diperlukan hingga memperoleh hasil $\pi^{(n)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 1 vektor awal dan $n = 4$ pada $m = 3$: iterasi butuh $4 \times 9 = 36$ perkalian, sedangkan hitung $P^2, P^4$ lalu $\pi^{(0)}P^4$ butuh $27 + 27 + 9 = 63$ perkalian [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meramal pangsa pasar 1 produk untuk 5 bulan ke depan dari pangsa sekarang lebih cepat dengan iterasi $\pi^{(1)} \to \pi^{(5)}$. Sebaliknya, jika manajemen ingin membandingkan 10 skenario pangsa awal, hitung $P^5$ sekali saja. Latihan: bandingkan jumlah perkalian untuk $m=2, n=4$ dengan kedua metode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompleksitas asimtotik komputasi lanjut untuk matriks berukuran ribuan.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan rumus Bab 8 Subbab C dalam kerja hitung harian.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P^4$ secara manual untuk satu skenario $\pi^{(0)}$ padahal iterasi vektor jauh lebih singkat dan minim galat.</p>
  </details>
  <details>
  <summary><h3>B. Tabel pelacakan evolusi pi^(n) dari n = 0 hingga n = 6</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel jejak terstruktur yang menampilkan baris pi^(n), jumlah baris, dan besar perubahan antarlangkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel evolusi distribusi $\pi^{(n)}$ untuk $n=0$ sampai $n=5$ lengkap dengan kolom verifikasi jumlah dan selisih perubahan.</p>
  <h4>Poin bahasan</h4><p>Kolom standar: $n$, $\pi^{(n)}_1, \pi^{(n)}_2, \pi^{(n)}_3$, kolom cek jumlah $=1$, dan norma perubahan $d_n = \max_j |\pi^{(n)}_j - \pi^{(n-1)}_j|$; deteksi arah tren naik/turun tiap keadaan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan langkah maksimum $d_n = \max_{j \in S} |\pi^{(n)}_j - \pi^{(n-1)}_j|$ mengukur seberapa dekat distribusi sudah mulai melandai [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap baris baru dihitung dari baris di atasnya: $\pi^{(n)} = \pi^{(n-1)} P$; segera periksa $\sum_j \pi^{(n)}_j = 1$ sebelum menghitung baris berikutnya [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\pi^{(0)}=(0{,}4; 0{,}6)$ dan $P=\begin{pmatrix}0{,}8&0{,}2\\0{,}3&0{,}7\end{pmatrix}$: $n=0: (0{,}400; 0{,}600)$; $n=1: (0{,}500; 0{,}500)$ ($d_1=0{,}100$); $n=2: (0{,}550; 0{,}450)$ ($d_2=0{,}050$); $n=3: (0{,}575; 0{,}425)$ ($d_3=0{,}025$). Latihan: lanjutkan tabel hingga $n=5$ dan amati pola penyusutan $d_n$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat eksistensi limit jangka panjang $\lim_{n\to\infty} \pi^{(n)}$ diulas lengkap di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menyediakan templat kerja langsung untuk soal cerita pelanggan Bab 15 dan peramalan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan kolom jumlah sehingga kesalahan ketik satu angka merembet ke seluruh baris berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung sebaran rataan di dalam jendela waktu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata proporsi waktu sistem berada di tiap keadaan selama n langkah pertama (occupancy proportion).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rataan waktu tinggal $\bar{\pi}_j(N) = \frac{1}{N} \sum_{n=0}^{N-1} \pi^{(n)}_j$ dari tabel evolusi.</p>
  <h4>Poin bahasan</h4><p>Pembedaan antara peluang tepat di waktu $N$ ($\pi^{(N)}_j$) dan rata-rata fraksi waktu selama $0$ hingga $N-1$; kaitan dengan ekspektasi jumlah kunjungan $E[N_j(N)] = \sum_{n=0}^{N-1} \pi^{(n)}_j$ [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspektasi banyak kunjungan ke keadaan $j$ dalam $N$ periode (termasuk $n=0$) adalah $m_j(N) = \sum_{n=0}^{N-1} P(X_n = j)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rantai homogen dengan sebaran awal $\pi^{(0)}$: $E[N_j(N)] = \sum_{n=0}^{N-1} \pi^{(n)}_j$ dan proporsi rata-rata adalah $E[N_j(N)]/N$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari tabel $n=0..3$ subbab B ($\pi^{(n)}_1 = 0{,}400; 0{,}500; 0{,}550; 0{,}575$), ekspektasi jumlah bulan seorang pelanggan berada di merek 1 dalam 4 bulan tersebut adalah $2{,}025$ bulan (proporsi $50{,}6\%$). Latihan: hitung ekspektasi jumlah bulan di merek 2 dalam jendela 4 bulan yang sama dan pastikan jumlah keduanya tepat $4{,}000$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema ergodik jangka panjang $N \to \infty$ (milik Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menyambung linearitas harapan dengan vektor distribusi $\pi^{(n)}$ Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai akhir $\pi^{(3)}_1 = 0{,}575$ sebagai rata-rata untuk seluruh jendela 4 bulan.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung sebaran pada kasus matriks jarang 3x3</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan cepat pada rantai Markov 3 keadaan yang banyak mengandung angka nol seperti sistem stok atau status proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan skalar ringkas untuk tiap komponen $\pi^{(n)}_j$ dan mengiterasinya dengan cepat tanpa menulis perkalian nol.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan suku nol menjadi 3 persamaan rekursif ringkas; eliminasi satu variabel memakai $\pi^{(n)}_3 = 1 - \pi^{(n)}_1 - \pi^{(n)}_2$; pengurangan risiko salah tulis [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks jarang (sparse transition matrix) adalah matriks yang sebagian besar entrinya bernilai nol [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji eliminasi: tulis rumus hanya untuk suku positif, lalu gunakan komponen terakhir sebagai cek silang $\pi^{(n)}_3 = 1 - \pi^{(n)}_1 - \pi^{(n)}_2$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = \begin{pmatrix} 0{,}6 & 0{,}4 & 0 \\ 0{,}2 & 0{,}5 & 0{,}3 \\ 0 & 0{,}4 & 0{,}6 \end{pmatrix}$, persamaan cukup $\pi_1' = 0{,}6\pi_1 + 0{,}2\pi_2$ dan $\pi_3' = 0{,}3\pi_2 + 0{,}6\pi_3$. Dari $\pi^{(0)}=(1,0,0)$ didapat $\pi^{(1)}=(0{,}6;0{,}4;0)$ dan $\pi^{(2)}=(0{,}44;0{,}44;0{,}12)$. Latihan: hitung $\pi^{(3)}$ menggunakan persamaan ringkas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format penyimpanan matriks jarang di memori komputer (CSR/CSC).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penyelesaian latihan Bab 13 dan kajian kasus inventori Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan salah satu suku positif kecil sehingga total peluang perlahan menyimpang dari $1$.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari osilasi dan salah baca pada rantai berkala</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tidak semua pi^(n) langsung melandai mulus; pada rantai berpola bolak-balik, nilainya bisa berayun antarlangkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola ayunan (osilasi) pada barisan $\pi^{(n)}$ dan memahami mengapa berayun bukan berarti salah hitung.</p>
  <h4>Poin bahasan</h4><p>Contoh rantai $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ yang selalu berbalik tiap langkah; contoh ayunan meredam pada matriks dengan $a + b > 1$ (misal $1-a-b \lt  0$); pembedaan osilasi murni vs osilasi meredam [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi meredam terjadi pada rantai 2 keadaan bila $a + b > 1$ sehingga faktor $(1 - a - b)^n$ berganti tanda positif-negatif sambil mengecil menuju nol [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a = 0{,}8, b = 0{,}7$: $1 - a - b = -0{,}5$, sehingga tanda penyimpangan dari keseimbangan $(0{,}467; 0{,}533)$ berganti tiap langkah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\pi^{(0)} = (1, 0)$ dan $a=0{,}8, b=0{,}7$, urutan $\pi^{(n)}_1$ adalah $1{,}000 \to 0{,}200 \to 0{,}600 \to 0{,}400 \to 0{,}500$ (berayun naik-turun sambil mendekati $7/15 \approx 0{,}467$). Latihan: periksa urutan $\pi^{(0)} \to \pi^{(3)}$ bila $P = \begin{pmatrix} 0{,}1 & 0{,}9 \\ 0{,}8 & 0{,}2 \end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formal rantai aperiodik dan periodik menjadi topik inti Buku 24.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rumus tertutup $2\times 2$ Bab 7 Subbab C dan mencegah kepanikan saat angka tidak monoton.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka yang naik lalu turun di tabel $\pi^{(n)}$ pasti akibat salah perkalian matriks.</p>
  </details>
  <details>
  <summary><h3>F. Mengendalikan galat pembulatan saat iterasi manual</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan jumlah angka di belakang koma selama iterasi agar ketelitian akhir tetap terjaga hingga langkah ke-6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan penyimpanan 4 desimal selama proses hitung antara dan pembulatan 2-3 desimal hanya di baris akhir.</p>
  <h4>Poin bahasan</h4><p>Mengapa pembulatan dini memicu penyimpangan jumlah baris; aturan simpan minimal 4 desimal di langkah antara; penyesuaian pembulatan akhir transparan bila jumlah tiga komponen menjadi $0{,}99$ atau $1{,}01$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pembulatan kumulatif adalah selisih $|\sum \tilde{\pi}^{(n)}_j - 1|$ yang muncul bila hasil tiap langkah dipangkas terlalu dini [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Protokol hitung: (1) simpan pecahan eksak atau minimal 4 desimal di memori/tabel antara; (2) bulatkan laporan akhir ke 2-3 desimal; (3) cantumkan catatan pembulatan bila perlu [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tiga keadaan dengan nilai eksak $1/3$, membulatkan menjadi $0{,}33$ memberi jumlah $0{,}99$; jika dipakai ulang 5 kali, galat bisa membesar. Latihan: bandingkan hasil $\pi^{(3)}$ bila $P$ memiliki entri $1/3$ dan $2/3$ dengan pembulatan 2 desimal vs 4 desimal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis stabilitas titik mengambang IEEE-754 tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambung validasi numerik Bab 7 Subbab E sebelum menerapkan seluruh teknik pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung dengan angka dibulatkan 1 desimal pada langkah antara lalu melaporkan jawaban hingga 3 desimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Contoh penerapan sederhana</h2></summary>
<p><strong>Catatan:</strong> Memperlihatkan bagaimana satu kerangka rantai Markov yang sama dapat memodelkan cuaca, stok gudang kecil, keandalan mesin, perpindahan pekerja, dan permainan papan.</p>
  <details>
  <summary><h3>A. Model cuaca harian dua dan tiga keadaan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan transisi cuaca Cerah-Hujan serta perluasan ke Cerah-Berawan-Hujan untuk ramalan 2-3 hari ke depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks cuaca, menafsirkan persistensi cuaca, dan menghitung peluang cuaca akhir pekan dari hari ini.</p>
  <h4>Poin bahasan</h4><p>Model 2 keadaan $\{C, H\}$; model 3 keadaan $\{C, B, H\}$; makna angka diagonal tinggi sebagai persistensi cuaca; perhitungan peluang hujan 3 hari lagi bila hari ini cerah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Persistensi cuaca adalah besarnya entri diagonal $p_{ii}$ yang mengukur kecenderungan cuaca hari ini bertahan esok hari [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari hari ini Cerah ($\pi^{(0)} = (1, 0, 0)$), peluang hujan $n$ hari lagi adalah komponen ke-3 dari $\pi^{(n)} = \pi^{(0)}P^n$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $P = \begin{pmatrix} 0{,}7 & 0{,}2 & 0{,}1 \\ 0{,}3 & 0{,}4 & 0{,}3 \\ 0{,}2 & 0{,}3 & 0{,}5 \end{pmatrix}$ untuk $\{C, B, H\}$, mulai dari Cerah maka esok $(0{,}7; 0{,}2; 0{,}1)$ dan lusa peluang hujan adalah $0{,}7(0{,}1)+0{,}2(0{,}3)+0{,}1(0{,}5) = 0{,}18$. Latihan: hitung peluang Cerah pada hari ke-3 bila hari ini Hujan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan faktor musim, tekanan udara, atau model meteorologi fisis.</p>
  <h4>Keterkaitan</h4><p>Menyajikan penerapan awal sebelum contoh inventori di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang hujan 2 hari lagi sama dengan $0{,}1$ hanya karena hari ini cerah.</p>
  </details>
  <details>
  <summary><h3>B. Model persediaan sederhana dengan batas pesan ulang (s, S)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tingkat stok barang di akhir minggu sebagai rantai Markov berkapasitas S berdasarkan distribusi permintaan mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun matriks transisi inventori kebijakan $(s, S)$ dari sebaran permintaan diskret sederhana.</p>
  <h4>Poin bahasan</h4><p>Aturan kebijakan: jika stok akhir $i \le s$, pesan hingga menjadi $S$; jika $i > s$, tidak memesan; hubungan transisi $X_{n+1} = \max(0, \text{stok setelah pesan} - D_{n+1})$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Stok akhir minggu $X_n \in \{0, 1, \text{hingga } S\}$ dan permintaan acak mingguan i.i.d. $D_{n+1}$ dengan peluang $P(D = k) = d_k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $i \le s$: $p_{ij} = P(\max(0, S - D) = j)$. Untuk $i > s$: $p_{ij} = P(\max(0, i - D) = j)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebijakan $(s=1, S=3)$ dengan $P(D=0)=0{,}2, P(D=1)=0{,}5, P(D=2)=0{,}3$. Dari stok $i=0$ atau $i=1$, sistem memesan jadi $3$, sehingga baris 0 dan baris 1 identik: $(0; 0{,}3; 0{,}5; 0{,}2)$ untuk stok akhir $(0, 1, 2, 3)$. Latihan: lengkapi baris untuk $i=2$ dan $i=3$ lalu verifikasi jumlah tiap baris.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup waktu tunggu pengiriman (lead time > 0) maupun permintaan tertunda (backorder negatif).</p>
  <h4>Keterkaitan</h4><p>Menerapkan penyusunan matriks dari sebaran diskret Buku 10-11 ke manajemen operasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan kasus permintaan melebihi stok ke keadaan $0$ (kehabisan stok).</p>
  </details>
  <details>
  <summary><h3>C. Model status mesin dan pemeliharaan preventif</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan degradasi kondisi mesin antarhari dari Baik, Aus, hingga Rusak beserta dampak perbaikan yang mengembalikannya ke Baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan siklus degradasi-perbaikan mesin dan membandingkan peluang gagal 2 periode dengan tanpa perbaikan.</p>
  <h4>Poin bahasan</h4><p>Ruang keadaan {Baik, Aus, Rusak}; peluang memburuk per siklus; perbaikan memaksa transisi dari Rusak kembali ke Baik dengan peluang $1$ (atau peluang selesai perbaikan $r$); perhitungan peluang mesin berada di keadaan Baik 2 minggu lagi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju perbaikan satu siklus $r = p_{\text{Rusak},\text{Baik}}$ adalah peluang mesin rusak selesai diperbaiki dan kembali beroperasi normal pada siklus berikutnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tidak ada perbaikan ($r = 0$), keadaan Rusak menjadi serap. Dengan perbaikan preventif dari Aus ke Baik, baris 2 berubah memiliki peluang positif ke Baik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = \begin{pmatrix} 0{,}8 & 0{,}2 & 0 \\ 0 & 0{,}7 & 0{,}3 \\ 1 & 0 & 0 \end{pmatrix}$ untuk {Baik, Aus, Rusak}, dari kondisi Baik peluang rusak dalam 2 siklus adalah $0{,}2 \times 0{,}3 = 0{,}06$. Latihan: hitung ulang $\pi^{(2)}$ jika perbaikan dari Rusak hanya selesai dengan peluang $r = 0{,}6$ (sisanya tetap Rusak $0{,}4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung optimasi biaya pemeliharaan jangka panjang berbasis matriks stasioner (milik Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep keadaan serap dan transisi kembali dari Bab 4 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peluang rusak pada minggu ke-2 dengan peluang rusak kumulatif dalam 2 minggu pertama.</p>
  </details>
  <details>
  <summary><h3>D. Model perpindahan kelas kredit atau segmen pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pergerakan pelanggan antar segmen loyalitas (Tinggi, Sedang, Rendah) dalam satu matriks transisi bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memproyeksikan komposisi segmen pelanggan 2 kuartal ke depan dari data proporsi saat ini.</p>
  <h4>Poin bahasan</h4><p>Definisi segmen saling lepas berdasarkan frekuensi belanja; matriks retensi dan migrasi; interpretasi kolom ke-1 sebagai kemampuan akuisisi/pemulihan ke segmen Tinggi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat retensi segmen $i$ adalah $p_{ii}$, sedangkan tingkat penurunan (churn/downgrade) adalah $\sum_{j > i} p_{ij}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika jumlah awal pelanggan $N$ terbagi menurut $\pi^{(0)}$, maka proyeksi jumlah pelanggan tiap segmen setelah $n$ kuartal adalah $N \cdot \pi^{(n)} = N \cdot \pi^{(0)} P^n$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 1.000 pelanggan dengan $\pi^{(0)}=(0{,}2; 0{,}5; 0{,}3)$ dan $P = \begin{pmatrix} 0{,}7 & 0{,}2 & 0{,}1 \\ 0{,}2 & 0{,}6 & 0{,}2 \\ 0{,}1 & 0{,}3 & 0{,}6 \end{pmatrix}$, kuartal depan segmen Tinggi menjadi $1000 \times [0{,}2(0{,}7)+0{,}5(0{,}2)+0{,}3(0{,}1)] = 270$ pelanggan. Latihan: hitung proyeksi jumlah pelanggan di ketiga segmen untuk kuartal ke-2.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan total populasi pelanggan tetap $N$ (tanpa arus masuk pelanggan baru dari luar sistem).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jalan langsung menuju soal cerita pelanggan Bab 15 dan kajian merek Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka peluang sebagai jumlah pelanggan tanpa mengalikannya dengan ukuran populasi $N$.</p>
  </details>
  <details>
  <summary><h3>E. Model permainan papan sederhana dan jalan acak berbatas</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pergerakan bidak pada lintasan 4 atau 5 petak dengan lemparan koin/dadu sebagai ilustrasi intuitif Markov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan matriks transisi untuk jalan acak berbatas dinding pantul maupun dinding serap.</p>
  <h4>Poin bahasan</h4><p>Ruang posisi $S = \{0, 1, 2, 3, 4\}$; aturan gerak kanan $p$ dan kiri $1-p$; beda aturan di ujung (dinding serap $p_{00}=p_{44}=1$ vs dinding pantul $p_{01}=1, p_{43}=1$); peluang menang/sampai di 4 dalam 2 langkah [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jalan acak sederhana (simple random walk) pada segmen berbatas bergerak $+1$ dengan peluang $p$ dan $-1$ dengan peluang $q = 1-p$ pada keadaan dalam [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $0 \lt  i \lt  K$: $p_{i, i+1} = p$ dan $p_{i, i-1} = 1 - p$; batas $i=0$ dan $i=K$ ditentukan oleh aturan serap atau pantul [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada permainan 5 petak $\{0,1,2,3,4\}$ dengan koin adil ($p=0{,}5$) dan batas serap 0 (kalah) serta 4 (menang), dari petak 2 peluang menang tepat dalam 2 langkah adalah $p_{23}p_{34} = 0{,}5 \times 0{,}5 = 0{,}25$. Latihan: susun matriks lengkap $5\times 5$ untuk dinding pantul di kedua ujung.</p>
  <h4>Batas Cakupan</h4><p>Rumus peluang kehancuran penjudi (gambler's ruin) umum dibahas secara lengkap pada Buku 24 dan Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menyambung jalan acak Bab 1 Subbab E ke matriks jarang Bab 9 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan peluang $0{,}5$ ke luar batas $S$ (misal ke petak $-1$ atau $5$) pada ujung lintasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel transisi</h2></summary>
<p><strong>Catatan:</strong> Menyajikan cara menyusun, membaca, dan mengaudit tabel perpindahan frekuensi maupun tabel peluang bersyarat sebelum diubah menjadi matriks P.</p>
  <details>
  <summary><h3>A. Format baku tabel frekuensi perpindahan dua arah</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan keadaan waktu t pada baris dan keadaan waktu t+1 pada kolom dilengkapi kolom total baris dan kolom total kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel kontingensi perpindahan $n_{ij}$ dari pasangan data berurutan $(x_0, x_1), (x_1, x_2)$.</p>
  <h4>Poin bahasan</h4><p>Pasangan transisi berurutan dari satu deret panjang ($N$ pengamatan menghasilkan $N-1$ transisi); perbedaan total baris $n_{i\cdot}$ vs total kolom $n_{\cdot j}$; verifikasi total grand $T = \sum_{i,j} n_{ij}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel cacah transisi mencatat banyaknya perpindahan $n_{ij} = \#\{t : X_t = i \text{ dan } X_{t+1} = j\}$ pada jendela observasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu barisan data sepanjang $L$ pengamatan, jumlah seluruh entri tabel $T$ wajib sama dengan $L - 1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: deret cuaca 8 hari $(C, C, H, C, C, C, H, H)$ menghasilkan 7 transisi: $C\to C = 3$, $C\to H = 2$, $H\to C = 1$, $H\to H = 1$. Total baris $C$ adalah $5$ dan total baris $H$ adalah $2$. Latihan: susun tabel cacah untuk deret 10 bulan status stok $\{0, 1, 2\}$ buatan sendiri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas agregasi data yang memiliki pengamatan hilang (missing values) di tengah deret.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 Subbab C dengan prosedur pencacahan data mentah.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah total transisi sama dengan panjang deret $L$ alih-alih $L - 1$.</p>
  </details>
  <details>
  <summary><h3>B. Normalisasi baris tabel menjadi peluang transisi</h3></summary>
  <p><strong>Catatan:</strong> Membagi tiap baris cacah dengan total barisnya agar setiap baris menghasilkan distribusi peluang keluar yang berjumlah 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghasilkan tabel peluang transisi $\hat{p}_{ij} = n_{ij} / n_{i\cdot}$ dan menyimpannya ke format matriks stokastik baris.</p>
  <h4>Poin bahasan</h4><p>Pembagian tiap sel baris $i$ oleh $n_{i\cdot}$; pencegahan pembagian dengan nol bila suatu keadaan tidak pernah dikunjungi; pembandingan pola retensi antarbaris [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi baris adalah transformasi $n_{ij} \mapsto \hat{p}_{ij} = n_{ij} / n_{i\cdot}$ sehingga $\sum_j \hat{p}_{ij} = 1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $n_{CC}=3, n_{CH}=2, n_{HC}=1, n_{HH}=1$: $\hat{p}_{CC}=3/5=0{,}6$, $\hat{p}_{CH}=0{,}4$, $\hat{p}_{HC}=0{,}5$, $\hat{p}_{HH}=0{,}5$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabel normalisasi untuk contoh subbab A memberi matriks $\hat{P} = \begin{pmatrix} 0{,}6 & 0{,}4 \\ 0{,}5 & 0{,}5 \end{pmatrix}$ dengan kedua baris berjumlah tepat $1{,}0$. Latihan: normalisasi tabel cacah 3 keadaan dengan baris $(40, 10, 0)$, $(15, 30, 15)$, dan $(5, 20, 25)$.</p>
  <h4>Batas Cakupan</h4><p>Estimasi Bayesian dengan prior Dirichlet untuk baris berdata nol berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik tabel bersyarat dan mempersiapkan input bagi Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi berdasarkan total kolom alih-alih total baris sehingga arah waktu terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Membaca sel nol dan sel jarang pada tabel empiris</h3></summary>
  <p><strong>Catatan:</strong> Membedakan nol struktural (transisi mustahil secara aturan fisik) dari nol sampel (transisi mungkin tetapi kebetulan belum terjadi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah angka $0$ pada tabel empiris harus tetap ditulis $0$ atau diberi catatan keterbatasan ukuran sampel.</p>
  <h4>Poin bahasan</h4><p>Nol struktural (misalnya dari akun Ditutup ke Aktif); nol sampel (misalnya baru ada 5 pengamatan); risiko menganggap sistem buntu akibat sampel kecil [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Nol struktural adalah $p_{ij} = 0$ secara teoretis, sedangkan nol sampel adalah $\hat{p}_{ij} = 0$ meski sebenarnya $p_{ij} > 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan audit: tandai sel nol dengan huruf (S) untuk struktural atau (K) untuk sampel kecil sebelum memakai matriks untuk proyeksi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada status pinjaman {Lancar, Menunggak, Lunas}, transisi Lunas ke Menunggak adalah nol struktural; bila belum ada data Lancar ke Gagal Bayar pada 20 sampel, itu kemungkinan nol sampel. Latihan: klasifikasikan tiga sel nol pada data 30 pelanggan paket berlangganan.</p>
  <h4>Batas Cakupan</h4><p>Teknik penghalusan Laplace (add-one smoothing) hanya disinggung sebagai catatan praktis, bukan materi utama.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesimpulan salah tentang keadaan serap pada Bab 4 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu keadaan bersifat serap hanya karena dari 3 pengamatan belum pernah ada yang keluar.</p>
  </details>
  <details>
  <summary><h3>D. Menguji kesamaan matriks antarperiode secara deskriptif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tabel transisi periode pertama dan kedua untuk melihat apakah asumsi homogenitas waktu cukup masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua tabel peluang $\hat{P}_1$ dan $\hat{P}_2$ menggunakan selisih maksimum sel untuk menilai kestabilan waktu.</p>
  <h4>Poin bahasan</h4><p>Menghitung selisih mutlak $\delta_{ij} = |\hat{p}_{ij}^{(1)} - \hat{p}_{ij}^{(2)}|$; mencari deviasi terbesar $\max_{i,j}\delta_{ij}$; menafsirkan lonjakan musiman atau dampak kampanye promosi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih maksimum antartabel adalah $\Delta_{\max} = \max_{i,j} |\hat{p}_{ij}^{(1)} - \hat{p}_{ij}^{(2)}|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) susun tabel terpisah untuk dua periode; (2) normalisasi baris masing-masing; (3) hitung matriks selisih $|\hat{P}_1 - \hat{P}_2|$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika retensi merek A turun dari $0{,}85$ di kuartal 1 menjadi $0{,}62$ di kuartal 2 ($\Delta = 0{,}23$) saat pesaing meluncurkan diskon besar, asumsi homogenitas waktu tidak lagi aman untuk jangka panjang. Latihan: hitung $\Delta_{\max}$ antara dua matriks cuaca $2\times 2$ musim kemarau dan hujan.</p>
  <h4>Batas Cakupan</h4><p>Uji hipotesis formal rasio kemungkinan atau uji chi-kuadrat homogenitas berada di Buku statistika inferensi.</p>
  <h4>Keterkaitan</h4><p>Menguji secara empiris asumsi homogenitas yang diperkenalkan di Bab 3 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan data sebelum dan sesudah perubahan kebijakan besar menjadi satu matriks tunggal tanpa mengecek pergeseran.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun tabel ringkas bagi pembaca nonteknis</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan matriks peluang ke dalam format persentase berlabel jelas dan kolom interpretasi bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan matriks $P$ menjadi tabel laporan persentase yang mudah dipahami pemangku kepentingan nonteknis.</p>
  <h4>Poin bahasan</h4><p>Penggunaan persen bulat atau satu desimal; penamaan sumbu eksplisit (Dari Bulan Ini / Ke Bulan Depan); menyoroti diagonal utama sebagai tingkat bertahan; menambahkan ukuran sampel baris $n_{i\cdot}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel pelaporan eksekutif menambahkan label bahasa alami, satuan persen (%), dan baris catatan jumlah data asal [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penyajian: tampilkan $100 \cdot \hat{p}_{ij}\%$ dengan jumlah tepat $100\%$ per baris serta cantumkan basis jumlah pengamatan di samping nama baris [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alih-alih menulis $(0{,}80; 0{,}20)$ tanpa keterangan, tulis baris Merek A (basis $n=200$): bertahan di A $80\%$, pindah ke B $20\%$. Latihan: ubah matriks $3\times 3$ segmen pelanggan Bab 10 Subbab D ke format tabel laporan siap presentasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prinsip desain grafis atau pembuatan dasbor perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menutup bab pengolahan tabel sebelum masuk ke daftar jebakan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan basis ukuran sampel $n_{i\cdot}$ sehingga persentase $100\%$ dari 2 orang tampak sama meyakinkan dengan dari 2.000 orang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum rantai Markov</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan lima kekeliruan paling sering terjadi saat memodelkan dan menghitung rantai Markov waktu diskret beserta cara mengoreksinya.</p>
  <details>
  <summary><h3>A. Tertukar baris dan kolom pada matriks maupun vektor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak langsung dari menulis kolom sebagai asal atau mengalikan P di sebelah kiri vektor baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan orientasi baris-kolom hanya dari uji jumlah baris dan dimensi perkalian matriks.</p>
  <h4>Poin bahasan</h4><p>Arah baku baris asal $\to$ kolom tujuan; tanda bahaya saat jumlah baris tidak sama dengan $1$ tetapi jumlah kolom sama dengan $1$; urutan perkalian $\pi^{(0)} P$ vs $P \pi^{(0)}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat transpos terjadi ketika pembaca menggunakan $P^T$ alih-alih $P$ untuk konvensi vektor baris [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dimensi: vektor baris $(1 \times m)$ dikali matriks $(m \times m)$ menghasilkan vektor baris $(1 \times m)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$ dan $\pi^{(0)}=(1,0)$, maka $\pi^{(0)}P=(0{,}8;0{,}2)$; jika tertukar memakai $P^T$, hasilnya $(0{,}8;0{,}3)$ yang berjumlah $1{,}1 \neq 1$. Latihan: diagnosis kesalahan pada tabel yang kolom-kolomnya berjumlah $1$ tetapi barisnya tidak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan galat konvensi baris; bila memakai buku fisika berkonvensi kolom, cukup transpos seluruh matriks dan vektor.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali konvensi Bab 4 Subbab A dan Bab 8 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi baris dari satu sumber dengan konvensi kolom dari sumber lain dalam satu soal.</p>
  </details>
  <details>
  <summary><h3>B. Mengkuadratkan entri langsung alih-alih perkalian matriks</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki salah kaprah bahwa peluang dua langkah adalah p_ij dikuadratkan secara elemen demi elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa $(P^2)_{ij} \neq (p_{ij})^2$ menggunakan contoh numerik sederhana.</p>
  <h4>Poin bahasan</h4><p>Perbedaan produk Hadamard ($p_{ij}^2$) dan produk matriks ($\sum_k p_{ik}p_{kj}$); mengapa mengkuadratkan entri membuat jumlah baris jatuh di bawah $1$; penekanan pada seluruh rute perantara [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Produk elemen demi elemen $(p_{ij})^2$ mengabaikan seluruh perpindahan melalui keadaan lain $k \neq i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $p_{11} = 0{,}8, p_{12} = 0{,}2$: kuadrat elemen memberi $0{,}64 + 0{,}04 = 0{,}68 \neq 1$ (bukan sebaran peluang!) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada matriks permutasi $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, kuadrat elemen menghasilkan matriks yang sama $P$, padahal dalam 2 langkah sistem pasti kembali ke awal sehingga $P^2 = I$. Latihan: tunjukkan pelanggaran jumlah baris dari kuadrat elemen matriks cuaca $3\times 3$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pangkat bilangan bulat positif $n \ge 2$.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman aturan perkalian Bab 6 Subbab B dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis $p_{12}^{(n)} = (p_{12})^n$ seolah-olah transisi $n$ langkah tidak boleh melewati keadaan lain.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan memori tersembunyi dan pelanggaran Markov</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan risiko memaksakan model Markov ordo-1 pada proses yang sebenarnya mengingat lebih dari satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber memori tersembunyi seperti usia komponen, kuota habis, atau pengambilan tanpa pengembalian.</p>
  <h4>Poin bahasan</h4><p>Contoh kesalahan umum: jumlah pelanggan tanpa mencatat lama antre; status penyakit tanpa mencatat durasi sakit; stok tanpa mencatat pesanan yang sedang dikirim [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran sifat Markov muncul ketika variabel keadaan yang dipilih belum cukup merangkum seluruh informasi masa lalu yang relevan bagi distribusi masa depan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji perbaikan: bila ada peubah tersembunyi $Z_n$ yang memengaruhi $X_{n+1}$, perluas ruang keadaan menjadi pasangan $(X_n, Z_n)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang seorang pasien sembuh bergantung pada apakah ia sudah minum antibiotik 1 hari atau 5 hari. Label {Sakit, Sehat} saja melanggar Markov; perbaiki menjadi {Sakit-Hari1, Sakit-Hari2, Sehat}. Latihan: usulkan perbaikan ruang keadaan untuk mesin yang peluang rusaknya naik seiring usia pakai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model semi-Markov secara formal di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 Subbab D dan Bab 3 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap data deret waktu otomatis valid dimodelkan sebagai rantai Markov 1 langkah.</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan peluang keadaan ke-n dengan peluang pertama kali</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tajam antara berada di j pada waktu n dan pertama kali mencapai j tepat pada waktu n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pertanyaan $p_{ij}^{(n)} = P(X_n = j \mid X_0 = i)$ dari pertanyaan kunjungan pertama $f_{ij}^{(n)}$.</p>
  <h4>Poin bahasan</h4><p>Contoh rute $i \to j \to j$ dihitung di $p_{ij}^{(2)}$ tetapi tidak dihitung di $f_{ij}^{(2)}$; dekomposisi $p_{ij}^{(2)} = p_{ij}p_{jj} + \sum_{k \neq j} p_{ik}p_{kj}$ dengan suku kedua sebagai kunjungan pertama [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang kunjungan pertama pada langkah $n$ adalah $f_{ij}^{(n)} = P(X_n=j, X_{n-1}\neq j, \text{hingga } X_1 \neq j \mid X_0 = i)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n = 2$: $f_{ij}^{(2)} = \sum_{k \neq j} p_{ik} p_{kj} = p_{ij}^{(2)} - p_{ij} p_{jj} \le p_{ij}^{(2)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cuaca $P = \begin{pmatrix} 0{,}7 & 0{,}3 \\ 0{,}4 & 0{,}6 \end{pmatrix}$, dari Cerah (1) peluang Hujan (2) di hari ke-2 adalah $p_{12}^{(2)} = 0{,}39$, tetapi peluang pertama kali hujan tepat di hari ke-2 adalah $f_{12}^{(2)} = p_{11}p_{12} = 0{,}7 \times 0{,}3 = 0{,}21$. Latihan: hitung $f_{21}^{(2)}$ dan bandingkan dengan $p_{21}^{(2)}$.</p>
  <h4>Batas Cakupan</h4><p>Teorema waktu rata-rata kunjungan pertama $m_{ij}$ dipelajari mendalam di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menyambung makna diagonal Bab 6 Subbab C dan menyiapkan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai $p_{ij}^{(2)}$ untuk menjawab pertanyaan berapa peluang pertama kali sampai ke $j$ pada langkah kedua.</p>
  </details>
  <details>
  <summary><h3>E. Menafsirkan hasil 3-5 langkah sebagai keseimbangan permanen</h3></summary>
  <p><strong>Catatan:</strong> Mencegah klaim terlalu dini bahwa angka pi^(3) sudah merupakan batas jangka panjang saat laju peluruhan masih lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa besar perubahan $d_n = \max_j |\pi^{(n)}_j - \pi^{(n-1)}_j|$ sebelum berani menyatakan distribusi mulai stabil.</p>
  <h4>Poin bahasan</h4><p>Perbedaan peramalan jangka pendek ($n=1..5$) dan sebaran stasioner ($n\to\infty$); bahaya matriks berkorelasi tinggi ($p_{ii} = 0{,}98$) yang sangat lambat bergerak; keharusan mengecek tren $d_n$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan lambat terjadi pada rantai 2 keadaan bila $|1 - a - b|$ mendekati $1$ (misalnya $0{,}95$), sehingga memori bertahan puluhan langkah [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rantai 2 keadaan dengan $a=0{,}02, b=0{,}03$: faktor peluruhan adalah $0{,}95^n$; pada $n=3$, masih tersisa $0{,}95^3 \approx 85{,}7\%$ dari jarak awal ke keseimbangan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pelanggan sangat setia ($p_{11}=0{,}98, p_{22}=0{,}97$), pangsa pasar setelah 3 bulan hampir tidak bergeser dari awal; jangan sebut nilai bulan ke-3 sebagai keseimbangan permanen. Latihan: hitung berapa langkah diperlukan agar $(0{,}8)^n \lt  0{,}2$.</p>
  <h4>Batas Cakupan</h4><p>Teorema konvergensi limit dan perhitungan sebaran stasioner adalah inti Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi pagar pembatas bagi peramalan jangka pendek Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melihat dua angka bulan berturut-turut tampak mirip lalu menyimpulkan sistem pasti sudah stasioner selamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan matriks transisi</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap untuk menguasai penyusunan, validasi, konversi diagram, dan interpretasi matriks transisi satu langkah.</p>
  <details>
  <summary><h3>A. Latihan uji keabsahan dan perbaikan baris matriks</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketelitian memeriksa syarat entri tak-negatif dan jumlah baris sama dengan 1 pada berbagai kandidat matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyortir kandidat matriks sah vs cacat dan memperbaiki satu entri yang hilang agar baris berjumlah tepat $1$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi entri negatif, entri melebihi $1$, dan jumlah baris kurang/lebih dari $1$; mencari nilai parameter $x$ pada baris matriks [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai pelengkap baris ke-$i$ adalah $x = 1 - \sum_{j \neq k} p_{ij}$ dengan syarat $0 \le x \le 1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat sah: $0 \le p_{ij} \le 1$ dan $\sum_j p_{ij} = 1$ untuk setiap baris $i$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika baris 2 adalah $(0{,}25; x; 0{,}45)$, maka $x = 1 - 0{,}70 = 0{,}30$. Jika baris 3 adalah $(0{,}6; 0{,}5; -0{,}1)$, matriks tidak sah meski jumlahnya $1{,}0$. Latihan: tentukan nilai $a$ dan $b$ agar $\begin{pmatrix} 2a & a & 0{,}4 \\ 0{,}3 & b & 2b \end{pmatrix}$ memiliki baris berjumlah $1$ (lengkapi jadi $3\times 3$ dengan baris ke-3 bebas yang sah).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguji manipulasi aljabar nilai eigen matriks.</p>
  <h4>Keterkaitan</h4><p>Melatih ulang konsep Bab 4 Subbab B sebelum masuk latihan pemodelan di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menerima matriks dengan entri negatif hanya karena jumlah barisnya kebetulan sama dengan $1$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menerjemahkan soal cerita menjadi matriks P</h3></summary>
  <p><strong>Catatan:</strong> Mengubah deskripsi verbal perpindahan kondisi menjadi matriks transisi lengkap dengan label baris dan kolom yang rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks $3\times 3$ secara tepat dari kalimat persentase retensi dan perpindahan pada soal cerita.</p>
  <h4>Poin bahasan</h4><p>Membaca kata kunci tetap/bertahan untuk diagonal utama; membaca berpindah dari X ke Y untuk baris X kolom Y; menghitung sisa untuk melengkapi baris [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kalimat retensi $r\%$ di keadaan $i$ langsung memetakan ke entri diagonal $p_{ii} = r/100$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan pengerjaan: (1) daftar label dan indeks; (2) isi entri yang disebutkan eksplisit; (3) isi sisa yang dibagi rata atau menjadi komplemen ke-1; (4) cek ulang jumlah tiap baris [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari pelanggan Paket Dasar, 60% tetap, 30% naik ke Pro, sisanya berhenti. Maka baris Dasar = $(0{,}6; 0{,}3; 0{,}1)$. Latihan: lengkapi matriks untuk status {Dasar, Pro, Berhenti} jika pelanggan Pro 75% tetap, 15% turun ke Dasar, 10% berhenti, sedangkan pelanggan Berhenti 5% kembali ke Dasar dan 95% tetap Berhenti.</p>
  <h4>Batas Cakupan</h4><p>Seluruh soal diasumsikan homogen satu langkah tanpa variabel eksternal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 Subbab C dan Bab 4 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan persentase naik dari Dasar ke Pro di baris Pro kolom Dasar.</p>
  </details>
  <details>
  <summary><h3>C. Latihan bolak-balik antara diagram dan matriks</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat ketepatan translasi visual-aljabar pada graf 3 dan 4 simpul dengan entri nol dan putaran balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah matriks $4\times 4$ menjadi diagram rapi dan memverifikasi hasil dengan mengekstrak ulang matriks dari diagramnya.</p>
  <h4>Poin bahasan</h4><p>Audit satu-ke-satu jumlah panah positif = jumlah entri $p_{ij} > 0$; pengecekan jumlah bobot keluar tiap simpul [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi bolak-balik (round-trip check) menyatakan $P \to G(P) \to \tilde{P}$ wajib menghasilkan $\tilde{P} = P$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya entri positif $E$; pastikan gambar tepat memiliki $E$ buah panah (termasuk self-loop) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: matriks $3\times 3$ dengan 6 entri positif menghasilkan diagram dengan 6 panah berlabel. Latihan: gambar diagram untuk $P = \begin{pmatrix} 0{,}5 & 0{,}5 & 0 & 0 \\ 0{,}2 & 0{,}3 & 0{,}5 & 0 \\ 0 & 0{,}4 & 0{,}2 & 0{,}4 \\ 0 & 0 & 0 & 1 \end{pmatrix}$, lalu tutup matriks aslinya dan susun ulang hanya dari gambar.</p>
  <h4>Batas Cakupan</h4><p>Graf dibatasi hingga 4 simpul agar tetap rapi digambar tangan.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh keterampilan representasi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyalin self-loop $p_{44} = 1$ untuk simpul serap 4.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menyusun matriks dari tabel data cacah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung matriks transisi empiris dari urutan pengamatan mentah maupun tabel ringkas frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memproses deret observasi 12-15 langkah menjadi tabel cacah, menormalisasinya, dan mencatat jumlah data tiap baris.</p>
  <h4>Poin bahasan</h4><p>Menghitung pasangan berturutan tanpa terlewat; memeriksa total transisi $= L - 1$; normalisasi baris menjadi pecahan dan desimal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran empiris $\hat{p}_{ij}$ disajikan beserta total baris $n_{i\cdot}$ agar keandalan angkanya transparan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat: $\sum_{i=1}^m n_{i\cdot} = L - 1$ untuk satu deret tunggal sepanjang $L$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada deret 9 titik $(A, B, A, A, B, B, A, B, A)$ ada 8 transisi: $A\to A=1, A\to B=3$ ($n_A=4$); $B\to A=3, B\to B=1$ ($n_B=4$), sehingga $\hat{P} = \begin{pmatrix} 0{,}25 & 0{,}75 \\ 0{,}75 & 0{,}25 \end{pmatrix}$. Latihan: susun $\hat{P}$ dari deret 11 hari status mesin $(B, B, A, B, B, A, R, B, B, A, R)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung interval kepercayaan untuk setiap entri $\hat{p}_{ij}$.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keterampilan pengolahan data Bab 11 Subbab A-B.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan satu pasangan transisi di bagian tengah deret sehingga total cacah kurang dari $L - 1$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca matriks khusus dan keadaan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konstruksi keadaan pasangan (X_{n-1}, X_n) pada latihan singkat proses bergantung dua langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan matriks $4\times 4$ untuk proses 2 keadaan yang bergantung 2 hari berturut-turut dan mengecek semua entri nol wajibnya.</p>
  <h4>Poin bahasan</h4><p>Daftar 4 keadaan $(C,C), (C,H), (H,C), (H,H)$; penempatan 8 angka nol struktural yang pasti mustahil; mengisi 8 entri peluang transisi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks ordo-2 yang direduksi untuk $m=2$, tepat separuh ($8$ dari $16$) entri matriks wajib bernilai nol struktural [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Baris $(a, b)$ hanya dapat mengisi kolom $(b, C)$ dan $(b, H)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $P(H \mid C,C)=0{,}2$, $P(H \mid H,C)=0{,}3$, $P(H \mid C,H)=0{,}5$, dan $P(H \mid H,H)=0{,}8$, maka baris $(C,C)$ menuju $((C,C),(C,H),(H,C),(H,H))$ adalah $(0{,}8; 0{,}2; 0; 0)$. Latihan: lengkapi tiga baris sisanya dan verifikasi jumlah setiap baris sama dengan $1$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada $m=2, k=2$ agar ukuran matriks tetap $4\times 4$.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang konsep perluasan keadaan Bab 2 Subbab D dan Bab 3 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan peluang transisi dari $(C, H)$ di kolom $(C, H)$ alih-alih di kolom $(H, H)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan dua langkah rantai Markov</h2></summary>
<p><strong>Catatan:</strong> Latihan terfokus untuk menguasai perhitungan P^2, Chapman-Kolmogorov dua segmen, pohon verifikasi, dan perbedaan p_ij^(2) vs f_ij^(2).</p>
  <details>
  <summary><h3>A. Latihan hitung manual P^2 untuk matriks 2x2 dan 3x3</h3></summary>
  <p><strong>Catatan:</strong> Melatih akurasi perkalian baris kali kolom dan verifikasi cepat jumlah baris hasil P^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh entri $P^2$ secara eksak (pecahan atau 4 desimal) pada tiga tipe matriks berbeda.</p>
  <h4>Poin bahasan</h4><p>Perhitungan matriks simetris, asimetris, dan segitiga atas/bawah; verifikasi jumlah baris $= 1$ sesudah tiap baris selesai [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Entri hasil $(P^2)_{ij} = \sum_{k=1}^m p_{ik} p_{kj}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat sesudah selesai: untuk setiap $i$, pastikan $\sum_j p_{ij}^{(2)} = 1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $P = \begin{pmatrix} 0{,}5 & 0{,}5 \\ 0{,}2 & 0{,}8 \end{pmatrix}$, maka $p_{11}^{(2)} = 0{,}25 + 0{,}10 = 0{,}35$, $p_{12}^{(2)} = 0{,}65$; $p_{21}^{(2)} = 0{,}10 + 0{,}16 = 0{,}26$, $p_{22}^{(2)} = 0{,}74$. Latihan: hitung $P^2$ untuk $P = \begin{pmatrix} 0{,}6 & 0{,}4 & 0 \\ 0{,}3 & 0{,}4 & 0{,}3 \\ 0 & 0{,}5 & 0{,}5 \end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perhitungan manual hingga ukuran $3\times 3$.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 6 Subbab B dan menyiapkan latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tidak mengecek jumlah baris sehingga satu salah kali kecil terbawa ke langkah $P^4$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menghitung satu entri P^2 tanpa seluruh matriks</h3></summary>
  <p><strong>Catatan:</strong> Menghemat waktu saat soal hanya menanyakan satu peluang spesifik seperti P(X_2 = 3 | X_0 = 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tepat satu baris asal dan satu kolom tujuan untuk menghitung $p_{ij}^{(2)}$ secara langsung.</p>
  <h4>Poin bahasan</h4><p>Perkalian titik antara baris ke-$i$ dan kolom ke-$j$ dari $P$; pengecekan silang lewat diagram rute 2 langkah; menghemat 75% hitungan pada $m = 4$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan terarah mengambil tepat satu produk titik $\mathbf{r}_i \cdot \mathbf{c}_j$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$p_{ij}^{(2)} = p_{i1}p_{1j} + p_{i2}p_{2j} + \text{hingga } p_{im}p_{mj}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada matriks $3\times 3$ di subbab A, untuk mencari $p_{13}^{(2)}$ cukup kalikan baris 1 $(0{,}6; 0{,}4; 0)$ dengan kolom 3 $(0; 0{,}3; 0{,}5)$: hasilnya $0 + 0{,}12 + 0 = 0{,}12$. Latihan: hitung langsung $p_{31}^{(2)}$ tanpa menghitung seluruh $P^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila seluruh vektor $\pi^{(2)}$ dibutuhkan sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 Subbab D dengan teknik hitung cepat Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan baris $i$ dengan baris $j$ alih-alih baris $i$ dengan kolom $j$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan membandingkan bertahan murni vs kembali lagi</h3></summary>
  <p><strong>Catatan:</strong> Menajamkan pemahaman antara peluang tetap berada di i sepanjang waktu 0-2 dan peluang berakhir di i pada waktu 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketiga besaran: bertahan murni $(p_{ii})^2$, keluar-lalu-kembali $p_{ii}^{(2)} - p_{ii}^2$, dan total $p_{ii}^{(2)}$.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi kejadian $\{X_2 = i \mid X_0 = i\}$ menjadi dua kejadian saling lepas ($X_1 = i$ dan $X_1 \neq i$); interpretasi praktis loyalitas pelanggan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang kembali tidak langsung dalam 2 langkah adalah $P(X_1 \neq i, X_2 = i \mid X_0 = i) = \sum_{k \neq i} p_{ik} p_{ki}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas: $p_{ii}^{(2)} = p_{ii}^2 + \sum_{k \neq i} p_{ik} p_{ki}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $P = \begin{pmatrix} 0{,}6 & 0{,}4 \\ 0{,}3 & 0{,}7 \end{pmatrix}$, bertahan murni 2 langkah di 1 adalah $0{,}36$, sempat pindah ke 2 lalu kembali adalah $0{,}12$, dan total $p_{11}^{(2)} = 0{,}48$. Latihan: lakukan dekomposisi serupa untuk keadaan 2 dan keadaan 1 pada matriks $3\times 3$ subbab A.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada horizon 2 langkah.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 Subbab C dan mencegah kekeliruan Bab 12 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang keluar-lalu-kembali dengan $(1 - p_{ii})^2$ padahal peluang kembali ditentukan oleh baris keadaan tujuan.</p>
  </details>
  <details>
  <summary><h3>D. Latihan kunjungan pertama f_ij^(2) dari matriks P</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan latihan singkat menghitung peluang tiba untuk pertama kalinya di j tepat pada langkah ke-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dan menghitung $f_{ij}^{(2)}$ versus $p_{ij}^{(2)}$ pada rantai 2 dan 3 keadaan.</p>
  <h4>Poin bahasan</h4><p>Membuang rute yang sudah menyentuh $j$ di langkah 1 ($X_1 = j$); rumus cepat $f_{ij}^{(2)} = p_{ij}^{(2)} - p_{ij}p_{jj}$; kasus khusus $p_{ij} = 0$ di mana $f_{ij}^{(2)} = p_{ij}^{(2)}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang tiba pertama di $j$ pada langkah 2 dari $i$ adalah $f_{ij}^{(2)} = P(X_1 \neq j, X_2 = j \mid X_0 = i)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{ij}^{(2)} = \sum_{k \neq j} p_{ik} p_{kj} = p_{ij}^{(2)} - p_{ij} p_{jj}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = \begin{pmatrix} 0{,}5 & 0{,}5 \\ 0{,}2 & 0{,}8 \end{pmatrix}$, $p_{12}^{(2)} = 0{,}65$ sementara $f_{12}^{(2)} = p_{11}p_{12} = 0{,}5 \times 0{,}5 = 0{,}25$ (selisihnya $0{,}5 \times 0{,}8 = 0{,}40$ sudah tiba di langkah 1). Latihan: hitung $f_{13}^{(2)}$ pada matriks $3\times 3$ subbab A dan jelaskan mengapa nilainya sama dengan $p_{13}^{(2)}$.</p>
  <h4>Batas Cakupan</h4><p>Generalisasi $f_{ij}^{(n)}$ dan rataan waktu tunggu $m_{ij}$ dipelajari penuh di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti peringatan Bab 12 Subbab D secara operasional.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $p_{ij}$ alih-alih $p_{ij} p_{jj}$ dari $p_{ij}^{(2)}$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan verifikasi dua langkah dengan sebaran awal acak</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca lancar menghitung P(X_2 = j) dengan dua cara berbeda: pi^(0) P^2 dan (pi^(0) P) P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil $\pi^{(2)}$ menggunakan kedua metode perkalian dan mencocokkan keduanya hingga 4 desimal.</p>
  <h4>Poin bahasan</h4><p>Jalur kiri-ke-kanan $(\pi^{(0)}P)P$; jalur pangkat matriks $\pi^{(0)}(P^2)$; pemanfaatan hukum asosiatif untuk uji bebas galat [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji asosiatif memeriksa apakah $(\pi^{(0)}P)P = \pi^{(0)}(P^2)$ menghasilkan vektor baris identik [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\pi^{(0)} = (0{,}3; 0{,}7)$ dan $P = \begin{pmatrix} 0{,}5 & 0{,}5 \\ 0{,}2 & 0{,}8 \end{pmatrix}$, kedua jalur wajib menghasilkan vektor yang sama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\pi^{(1)} = (0{,}29; 0{,}71)$, lalu $\pi^{(2)} = (0{,}29; 0{,}71)P = (0{,}287; 0{,}713)$. Cek lewat $P^2$: $0{,}3(0{,}35)+0{,}7(0{,}26) = 0{,}105+0{,}182 = 0{,}287$. Cocok persis! Latihan: lakukan uji dua jalur serupa untuk $\pi^{(0)} = (0{,}5; 0{,}3; 0{,}2)$ pada matriks $3\times 3$ subbab A.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada 2 langkah; perluasan ke banyak bulan berada di Bab 15-16.</p>
  <h4>Keterkaitan</h4><p>Menutup blok latihan inti sebelum masuk ke soal cerita kontekstual Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\pi^{(1)}$ terlalu dini sehingga uji dua jalur tampak tidak cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita perpindahan pelanggan</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan seluruh perangkat rantai Markov ke dalam soal cerita bisnis perpindahan pelanggan antar merek atau paket langganan.</p>
  <details>
  <summary><h3>A. Merumuskan matriks retensi dan akuisisi pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah data survei bulanan dua dan tiga operator layanan menjadi matriks transisi dan vektor pangsa awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak $P$, $\pi^{(0)}$, dan ukuran populasi $N$ dari narasi studi pasar singkat.</p>
  <h4>Poin bahasan</h4><p>Identifikasi periode waktu (bulanan/triwulanan); membedakan retensi pelanggan sendiri ($p_{ii}$) dari pangsa pasar saat ini ($\pi^{(0)}_i$); cek jumlah populasi konstan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju churn keluar dari merek $i$ dalam satu periode adalah $1 - p_{ii} = \sum_{j \neq i} p_{ij}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksi jumlah pelanggan merek $j$ di periode $n$: $C_j^{(n)} = N \cdot \pi_j^{(n)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 10.000 pelanggan, Operator A menguasai 60% dan B 40%. Tiap bulan, 85% pelanggan A bertahan dan 20% pelanggan B pindah ke A. Diperoleh $\pi^{(0)}=(0{,}6; 0{,}4)$ dan $P = \begin{pmatrix} 0{,}85 & 0{,}15 \\ 0{,}20 & 0{,}80 \end{pmatrix}$. Latihan: hitung jumlah pelanggan A dan B tepat 1 bulan ke depan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan pelanggan baru masuk dari luar pasar atau keluar total dari industri (diasumsikan pasar tertutup).</p>
  <h4>Keterkaitan</h4><p>Menerapkan model segmen Bab 10 Subbab D ke skenario pangsa pasar.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka pangsa awal $0{,}60$ sebagai entri retensi $p_{11}$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung perpindahan pelanggan setelah 2 dan 3 bulan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan proyeksi jumlah pelanggan sekaligus mengukur laju kenaikan atau penurunan pangsa per bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\pi^{(1)}, \pi^{(2)}, \pi^{(3)}$ serta selisih perolehan bersih pelanggan tiap bulan.</p>
  <h4>Poin bahasan</h4><p>Iterasi vektor pangsa; konversi ke jumlah kepala pelanggan; memisahkan arus masuk (inflow) dari pesaing dan arus keluar (outflow) ke pesaing [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus masuk bersih merek $j$ pada bulan $n$ adalah $N \cdot (\pi_j^{(n)} - \pi_j^{(n-1)})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Arus masuk merek 1 = $N \pi_2^{(n-1)} p_{21}$; arus keluar merek 1 = $N \pi_1^{(n-1)} p_{12}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melanjutkan subbab A, bulan 1: $\pi^{(1)}_A = 0{,}6(0{,}85)+0{,}4(0{,}20) = 0{,}59$ (turun 100 pelanggan: 900 keluar, 800 masuk). Bulan 2: $\pi^{(2)}_A = 0{,}59(0{,}85)+0{,}41(0{,}20) = 0{,}5835$ (5.835 pelanggan). Latihan: hitung proyeksi bulan ke-3 dan amati mengecilnya penurunan bersih.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan matriks $P$ tetap selama 3 bulan tanpa perang harga mendadak.</p>
  <h4>Keterkaitan</h4><p>Memakai tabel pelacakan Bab 9 Subbab B pada konteks pemasaran.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penurunan bersih sebagai angka konstan linear 100 pelanggan setiap bulan.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan skenario promosi retensi vs akuisisi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rantai Markov untuk menguji apakah lebih menguntungkan menaikkan p_AA atau menaikkan p_BA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodifikasi tepat satu baris matriks transisi lalu membandingkan pangsa bulan ke-3 kedua skenario.</p>
  <h4>Poin bahasan</h4><p>Skenario 1 (program loyalitas): menaikkan $p_{AA}$ dari $0{,}85$ ke $0{,}90$; Skenario 2 (promo pindah operator): menaikkan $p_{BA}$ dari $0{,}20$ ke $0{,}25$; perbandingan pertambahan pelanggan bulan ke-3 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas jangka pendek adalah selisih $\Delta C_A^{(3)} = C_{A,\text{skenario}}^{(3)} - C_{A,\text{awal}}^{(3)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah hanya parameter target, jaga jumlah baris tetap $1$, lalu jalankan iterasi 3 bulan dari $\pi^{(0)}$ yang sama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\pi^{(0)}=(0{,}6; 0{,}4)$ dan $N=10.000$, menaikkan $p_{AA}$ sebesar $+0{,}05$ langsung menyelamatkan $0{,}05 \times 6.000 = 300$ pelanggan di bulan 1, sedangkan menaikkan $p_{BA}$ sebesar $+0{,}05$ hanya menarik $0{,}05 \times 4.000 = 200$ pelanggan di bulan 1. Latihan: hitung selisih kedua skenario pada bulan ke-3 untuk melihat efek majemuknya.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan berbasis volume pelanggan; analisis biaya kampanye per pelanggan dan CLV ditambahkan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pengambilan keputusan kuantitatif bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $p_{AA}$ tanpa mengurangi $p_{AB}$ sehingga jumlah baris matriks melebihi $1$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung peluang pelanggan setia vs pelanggan berpindah</h3></summary>
  <p><strong>Catatan:</strong> Menjawab pertanyaan di tingkat individu pelanggan seperti berapa peluang seorang pelanggan A tidak pernah pindah selama 3 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peluang loyal murni $(p_{AA})^3$ dari peluang kembali berada di A setelah 3 bulan $p_{AA}^{(3)}$.</p>
  <h4>Poin bahasan</h4><p>Peluang loyal penuh $n$ bulan $= (p_{ii})^n$; peluang pernah berpindah minimal sekali $= 1 - (p_{ii})^n$; perbandingan pada data operator A [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat retensi kumulatif murni $n$ periode adalah $R_i(n) = (p_{ii})^n$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n = 3$ bulan: $P(\text{setia terus 3 bulan}) = p_{AA}^3$ dan $P(\text{pernah pindah}) = 1 - p_{AA}^3$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $p_{AA} = 0{,}85$, peluang pelanggan A tetap setia 3 bulan berturut-turut tanpa pindah adalah $0{,}85^3 \approx 0{,}614$ ($61{,}4\%$), sedangkan peluang pernah pindah minimal sekali mencapai $38{,}6\%$. Latihan: hitung peluang pelanggan B sempat pindah ke A lalu kembali ke B pada bulan ke-2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan durasi tinggal Weibull yang bergantung pada usia langganan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali pembedaan Bab 6 Subbab C dan Bab 14 Subbab C pada konteks nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan retensi bulanan $85\%$ dengan retensi kumulatif 3 bulan.</p>
  </details>
  <details>
  <summary><h3>E. Menambahkan keadaan keluar pasar sebagai keadaan serap</h3></summary>
  <p><strong>Catatan:</strong> Memperluas pasar dua merek menjadi tiga keadaan dengan menambahkan kategori Tidak Berlangganan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan arus keluar permanen pelanggan ke luar pasar tanpa mengorbankan syarat stokastik baris.</p>
  <h4>Poin bahasan</h4><p>Penambahan kolom/baris ke-3 {Keluar}; jika pelanggan keluar tak bisa kembali maka baris 3 adalah $(0, 0, 1)$; bila bisa reaktivasi maka $p_{31} > 0$; dampak terhadap menyusutnya total pelanggan aktif [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan keluar pasar permanen dimodelkan sebagai keadaan serap ($p_{33} = 1$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Total pelanggan aktif di pasar setelah $n$ bulan adalah $N \cdot (\pi_1^{(n)} + \pi_2^{(n)}) = N \cdot (1 - \pi_3^{(n)})$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika tiap bulan $5\%$ pelanggan A dan $10\%$ pelanggan B berhenti total dari layanan, baris 1 misalnya $(0{,}80; 0{,}15; 0{,}05)$ dan baris 2 $(0{,}20; 0{,}70; 0{,}10)$. Latihan: dari $\pi^{(0)}=(0{,}6; 0{,}4; 0)$, hitung persentase pelanggan yang masih aktif pada bulan ke-2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung waktu rata-rata sampai berhenti berlangganan (mean time to absorption, topik Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menjembatani soal cerita sederhana Bab 15 ke kajian pasar lebih realistis di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai matriks $2\times 2$ yang barisnya hanya berjumlah $0{,}95$ tanpa menambahkan keadaan Keluar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir pangsa setelah beberapa bulan</h2></summary>
<p><strong>Catatan:</strong> Memperdalam teknik penaksiran pangsa pasar jangka pendek 3 hingga 6 bulan termasuk ketidakpastian akibat galat taksiran matriks transisi.</p>
  <details>
  <summary><h3>A. Menaksir matriks transisi dari survei panel bulanan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan responden yang sama selama dua bulan berturut-turut untuk mengisi sel perpindahan antar merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kebutuhan data panel (melacak individu sama) dari data penampang lintang (survei terpisah tanpa ID pelanggan).</p>
  <h4>Poin bahasan</h4><p>Mengapa data pangsa bulanan agregat saja tidak cukup untuk menentukan $P$ secara unik; syarat pelacakan ID responden di $t$ dan $t+1$; penyesuaian bobot bila ada responden putus pantau (attrition) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Data panel transisi memuat pasangan $(X_t^{(r)}, X_{t+1}^{(r)})$ untuk setiap responden $r = 1, 2, \text{hingga } R$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksiran sel: $\hat{p}_{ij} = n_{ij} / n_{i\cdot}$ dari responden yang lengkap teramati pada kedua periode [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua survei terpisah menunjukkan pangsa merek A tetap 50% di bulan 1 dan 2. Kondisi ini cocok dengan matriks identitas (0% pindah) maupun matriks pertukaran penuh ($p_{12}=p_{21}=1$). Hanya data panel yang dapat membedakannya. Latihan: jelaskan dua matriks berbeda yang sama-sama mempertahankan $\pi^{(0)} = (0{,}6; 0{,}4)$ menjadi $\pi^{(1)} = (0{,}6; 0{,}4)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode kuadrat terkecil terbatas (restricted least squares) untuk mengestimasi $P$ hanya dari data agregat.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 11 Subbab A-B dengan praktik riset pasar nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menaksir matriks transisi hanya dari grafik pangsa pasar bulanan agregat.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung pangsa pasar untuk horizon 3 hingga 6 bulan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel proyeksi enam bulan lengkap dengan kolom selisih dari bulan sebelumnya dan jarak ke titik keseimbangan sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung proyeksi $\pi^{(1)}$ hingga $\pi^{(6)}$ untuk pasar 3 merek menggunakan iterasi terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Menyimpan 4 desimal selama iterasi 6 langkah; memantau apakah pangsa merek utama sedang naik atau melandai; pemeriksaan jumlah 3 merek selalu tepat $1{,}0000$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Horizon peramalan jangka pendek $H$ pada pengantar ini berkisar $H = 3$ sampai $6$ periode [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekursi bulanan: $\pi^{(h)} = \pi^{(h-1)} \hat{P}$ untuk $h = 1, 2, \text{hingga } 6$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\pi^{(0)}=(0{,}50; 0{,}30; 0{,}20)$ dan $\hat{P} = \begin{pmatrix} 0{,}80 & 0{,}15 & 0{,}05 \\ 0{,}10 & 0{,}75 & 0{,}15 \\ 0{,}10 & 0{,}20 & 0{,}70 \end{pmatrix}$, bulan 1 memberi $\pi^{(1)} = (0{,}450; 0{,}340; 0{,}210)$ dan bulan 2 memberi $\pi^{(2)} = (0{,}415; 0{,}3645; 0{,}2205)$. Latihan: hitung proyeksi bulan ke-3 hingga bulan ke-4 dan catat merek yang paling cepat bertumbuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklaim hasil bulan ke-6 sebagai pangsa jangka panjang permanen.</p>
  <h4>Keterkaitan</h4><p>Menggunakan format tabel evolusi Bab 9 Subbab B untuk pasar tiga merek.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan hasil tiap bulan ke 2 desimal lalu mengalikannya lagi untuk bulan berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Analisis sensitivitas terhadap perubahan kecil retensi</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa besar proyeksi pangsa bulan ke-6 berubah bila nilai retensi taksiran meleset sebesar +-0,05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rentang skenario pesimis, dasar, dan optimis akibat ketidakpastian $\hat{p}_{ii}$.</p>
  <h4>Poin bahasan</h4><p>Membangun skenario bawah ($p_{11} - 0{,}05$), dasar ($p_{11}$), dan atas ($p_{11} + 0{,}05$); menghitung ulang $\pi^{(3)}$ atau $\pi^{(6)}$ untuk masing-masing; menilai lebar pita ketidakpastian [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar sensitivitas pangsa pada bulan ke-$h$ adalah selisih $W_h = \pi_{1,\text{atas}}^{(h)} - \pi_{1,\text{bawah}}^{(h)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengubah $p_{11}$ sebesar $\pm \delta$, kurangi atau tambahkan $\delta$ secara proporsional ke entri luar diagonal baris 1 agar jumlah baris tetap $1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pasar 2 merek $P = \begin{pmatrix} 0{,}85 & 0{,}15 \\ 0{,}20 & 0{,}80 \end{pmatrix}$ dari $\pi^{(0)}=(0{,}6; 0{,}4)$, bila $p_{11}$ berayun di rentang $[0{,}80; 0{,}90]$, maka pada bulan 1 pangsa merek 1 sudah merentang $[0{,}56; 0{,}62]$ (lebar 6 poin persen). Latihan: hitung lebar rentang tersebut pada bulan ke-3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi bootstrap multivariat Dirichlet untuk interval kepercayaan formal.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 15 Subbab C tentang modifikasi skenario parameter.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan proyeksi satu angka tunggal hingga 4 desimal tanpa menyebutkan sensitivitas terhadap galat survei.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur perbedaan hasil peramalan terhadap realisasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan angka ramalan pi^(h) dengan pangsa aktual bulan ke-h untuk menilai apakah matriks P masih relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat absolut rata-rata (MAE) antara pangsa aktual dan pangsa ramalan rantai Markov.</p>
  <h4>Poin bahasan</h4><p>Selisih tiap merek $e_j^{(h)} = \pi_{j,\text{aktual}}^{(h)} - \pi_{j,\text{ramalan}}^{(h)}$; rumus MAE $= \frac{1}{m}\sum_{j=1}^m |e_j^{(h)}|$; pemicu untuk mengkalibrasi ulang $\hat{P}$ bila galat membesar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak rata-rata peramalan pangsa di bulan $h$ adalah $\mathrm{MAE}_h = \frac{1}{m}\sum_{j=1}^m |\pi_{j,\text{akt}}^{(h)} - \pi_{j,\text{ram}}^{(h)}|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek jumlah galat bertanda: karena kedua vektor berjumlah $1$, selalu berlaku $\sum_{j=1}^m e_j^{(h)} = 0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ramalan bulan 2 adalah $(0{,}415; 0{,}365; 0{,}220)$ sedangkan aktualnya $(0{,}440; 0{,}350; 0{,}210)$, galat bertanda adalah $(+0{,}025; -0{,}015; -0{,}010)$ (jumlah $0$), sehingga $\mathrm{MAE}_2 = 0{,}050/3 \approx 0{,}0167$ ($1{,}67$ poin persen). Latihan: hitung MAE jika aktual bulan 3 melenceng 4 poin persen pada merek utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik evaluasi deret waktu non-probabilistik lain atau uji Diebold-Mariano.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan evaluasi model peramalan jangka pendek pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata galat bertanda (yang selalu nol) sebagai ukuran akurasi ramalan.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir dampak peluncuran produk pesaing baru</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan cara menyisipkan satu baris dan kolom baru untuk merek pendatang baru ke dalam matriks transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperluas matriks $2\times 2$ menjadi $3\times 3$ saat merek baru masuk pasar dan menghitung proyeksi awal pangsa pendatang tersebut.</p>
  <h4>Poin bahasan</h4><p>Pangsa awal merek baru biasanya $\pi_3^{(0)} = 0$ (atau kecil saat uji coba); pengambilan proporsi pindah dari merek lama ke merek 3; penyesuaian retensi awal merek 3 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi ruang keadaan menambah satu indeks baru $m+1$ beserta satu baris transisi keluar dan satu kolom transisi masuk [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $P_{2\times 2}$ lama memiliki baris 1 $(p_{11}, p_{12})$ dan tingkat kebocoran $c_1$ ke merek baru, baris 1 baru menjadi $((1-c_1)p_{11}, (1-c_1)p_{12}, c_1)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $P = \begin{pmatrix} 0{,}85 & 0{,}15 \\ 0{,}20 & 0{,}80 \end{pmatrix}$, jika 10% pelanggan A dan B mencoba merek baru C ($c_1=c_2=0{,}10$), baris 1 baru menjadi $(0{,}765; 0{,}135; 0{,}100)$ dan baris 2 menjadi $(0{,}180; 0{,}720; 0{,}100)$. Latihan: lengkapi baris 3 dengan retensi awal merek C sebesar $0{,}50$ dan hitung pangsa C setelah 2 bulan dari $\pi^{(0)}=(0{,}6; 0{,}4; 0)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kurva difusi Bass atau kejenuhan iklan bertahap.</p>
  <h4>Keterkaitan</h4><p>Menutup bab penaksiran pangsa sebelum merangkum peramalan jangka pendek di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memotong nilai $c_1$ hanya dari entri diagonal sambil membiarkan perpindahan ke pesaing lama tak berubah secara tidak proporsional.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Rantai Markov dan peramalan jangka pendek</h2></summary>
<p><strong>Catatan:</strong> Menilai secara kritis kekuatan dan batas rantai Markov sebagai alat peramalan jangka pendek dibandingkan model sederhana lainnya.</p>
  <details>
  <summary><h3>A. Kelebihan rantai Markov dibanding ekstrapolasi linear</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa proyeksi Markov selalu menjaga pangsa di antara 0 dan 1 serta melandai alami, tidak menembus 100% seperti garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kurva proyeksi Markov terhadap tren garis lurus pada horizon 1-6 periode.</p>
  <h4>Poin bahasan</h4><p>Jaminan aksioma peluang $0 \le \pi_j^{(n)} \le 1$ dan jumlah $1$; efek peredaman otomatis saat pangsa mendekati keseimbangan; pemisahan mekanisme retensi dan akuisisi [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ekstrapolasi linear mengasumsikan perubahan konstan $\pi_j^{(n)} = \pi_j^{(0)} + n \cdot \Delta$, sementara Markov memakai perubahan meluruh proporsional terhadap jarak ke keseimbangan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada rantai 2 keadaan: $\pi_1^{(n)} - \pi_1^* = (1 - a - b)^n (\pi_1^{(0)} - \pi_1^*)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan 100 pelanggan dari bulan 0 ke bulan 1 ($0{,}60 \to 0{,}59$) jika diekstrapolasi lurus menjadi $0{,}54$ di bulan 6; dengan Markov ($a=0{,}15, b=0{,}20$), penurunannya melandai sehingga bulan 6 hanya sekitar $0{,}574$. Latihan: jelaskan situasi di mana ekstrapolasi linear bahkan menghasilkan angka negatif yang mustahil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan secara penuh dengan model ARIMA atau smoothing eksponensial.</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil peramalan Bab 16 dengan keterbatasan asumsi homogenitas di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan pangsa bulan pertama akan berulang dengan besar sama persis setiap bulan.</p>
  </details>
  <details>
  <summary><h3>B. Kapan asumsi homogenitas waktu gagal dalam praktik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga pemicu eksternal yang membuat matriks P bulan lalu tidak lagi berlaku untuk bulan depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit tiga risiko nyata kegagalan ramalan Markov: musiman, guncangan harga/pesaing, dan perubahan perilaku konsumen.</p>
  <h4>Poin bahasan</h4><p>Faktor musiman (hari raya, musim hujan); guncangan kebijakan (perubahan tarif atau regulasi); pergeseran segmen pelanggan (bias bertahan hidup); kebutuhan jendela estimasi bergulir [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran struktural (regime shift) terjadi ketika matriks transisi sesungguhnya berubah dari $P$ menjadi $P_{\text{baru}} \neq P$ di tengah horizon ramalan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk skenario dengan perubahan kebijakan diketahui di bulan $k$: gunakan $\pi^{(n)} = \pi^{(0)} P^k P_{\text{baru}}^{n-k}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memodelkan perpindahan merek minuman dingin dengan matriks musim kemarau untuk meramal bulan Desember berisiko meleset besar. Latihan: identifikasi apakah kenaikan tarif tol mendadak memengaruhi retensi transportasi umum melalui matriks tak homogen.</p>
  <h4>Batas Cakupan</h4><p>Teori rantai Markov tersembunyi pergantian rezim (Markov-switching models) berada di luar cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menyambung uji selisih antartabel Bab 11 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memakai matriks rata-rata 5 tahun lalu tanpa memeriksa apakah struktur pasar saat ini masih serupa.</p>
  </details>
  <details>
  <summary><h3>C. Batas horizon peramalan dan nilai informatif awal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa semakin jauh horizon n, ramalan semakin bergeser dari kondisi hari ini menuju perilaku umum matriks P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan kapan informasi $\pi^{(0)}$ masih mendominasi ramalan dan kapan matriks $P$ yang mulai mendominasi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan suku keseimbangan dan suku peluruhan $\lambda^n$ pada $2\times 2$; waktu paruh memori $n_{1/2} = \frac{\ln(0{,}5)}{\ln|1-a-b|}$; implikasi untuk keputusan operasional bulanan vs tahunan [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu paruh memori adalah jumlah langkah $n_{1/2}$ yang dibutuhkan agar pengaruh keadaan awal berkurang menjadi separuhnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$n_{1/2} = \frac{\ln(0{,}5)}{\ln|1 - a - b|}$ untuk $0 \lt  |1 - a - b| \lt  1$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $a=0{,}15, b=0{,}20$, maka $1-a-b = 0{,}65$ dan $n_{1/2} = \ln(0{,}5)/\ln(0{,}65) \approx 1{,}61$ bulan (kurang dari 2 bulan, separuh dampak posisi awal sudah hilang!). Latihan: hitung $n_{1/2}$ bila loyalitas jauh lebih tinggi ($a=0{,}05, b=0{,}05$).</p>
  <h4>Batas Cakupan</h4><p>Nilai eigen kedua umum $\lambda_2$ untuk matriks $m \ge 3$ dibahas di Buku 24 dan cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus tertutup Bab 7 Subbab C dengan intuisi horison peramalan.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai ramalan 12 bulan ke depan memiliki tingkat ketajaman yang sama dengan ramalan 1 bulan ke depan.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan peramalan pembanding (naive baseline)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan galat ramalan Markov terhadap dua patokan sederhana: pangsa bulan lalu tetap sama dan rata-rata historis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah model rantai Markov benar-benar memberi nilai tambah dibandingkan ramalan naif bertahan tetap.</p>
  <h4>Poin bahasan</h4><p>Ramalan naif $\hat{\pi}_{\text{naif}}^{(h)} = \pi^{(0)}$; perbandingan $\mathrm{MAE}_{\text{Markov}}$ vs $\mathrm{MAE}_{\text{naif}}$ pada data uji; syarat minimal model layak dipakai dalam laporan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan relatif model terhadap baseline naif diukur dari penurunan galat $\Delta \mathrm{MAE} = \mathrm{MAE}_{\text{naif}} - \mathrm{MAE}_{\text{Markov}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\mathrm{MAE}_{\text{Markov}} \lt  \mathrm{MAE}_{\text{naif}}$, model transisi berhasil menangkap dinamika perpindahan yang bernilai tambah [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada contoh Bab 16 Subbab D, aktual bulan 2 adalah $(0{,}440; 0{,}350; 0{,}210)$, awal $(0{,}500; 0{,}300; 0{,}200)$ sehingga $\mathrm{MAE}_{\text{naif}} = (0{,}060+0{,}050+0{,}010)/3 = 0{,}040$, sedangkan $\mathrm{MAE}_{\text{Markov}} = 0{,}0167$ (galat turun lebih dari separuh!). Latihan: hitung penurunan persentase galat pada kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas validasi silang deret waktu bertingkat besar.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus evaluasi akurasi Bab 16 Subbab D sebelum kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim model akurat tanpa pernah membandingkannya dengan ramalan sederhana bulan lalu tetap sama.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa etika dan komunikasi ketidakpastian ramalan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan laporan proyeksi rantai Markov mencantumkan asumsi, batas data, dan skenario agar tidak menyesatkan keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis paragraf batasan metode yang ringkas dan jujur menyertai setiap tabel proyeksi pangsa.</p>
  <h4>Poin bahasan</h4><p>Menyebut ukuran sampel tiap baris $n_{i\cdot}$; menyatakan asumsi pasar tertutup dan matriks konstan; melampirkan pita sensitivitas bawah-atas; membedakan proyeksi skenario dari janji kepastian [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Transparansi model mencakup dokumentasi eksplisit atas asumsi homogenitas, independensi ordo-1, dan ukuran data sumber [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Empat butir wajib catatan kaki ramalan: (1) periode data sumber; (2) total sampel per baris; (3) asumsi homogenitas; (4) rentang sensitivitas [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proyeksi bulan 1-3 didasarkan pada data panel 200 responden/merek periode Januari-Maret dengan asumsi tidak ada perubahan harga besar; perubahan retensi +-0,05 menggeser pangsa bulan ke-3 sebesar +-3 poin persen. Latihan: perbaiki kalimat klaim pasti pangsa pasti menjadi 58% pada bulan ke-6.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada etika pelaporan kuantitatif bisnis dan riset dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan standar laporan profesional bagi kajian kasus utuh Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan keluaran perkalian matriks sebagai ramalan pasti tanpa mencantumkan asumsi utamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus perpindahan merek</h2></summary>
<p><strong>Catatan:</strong> Menjalankan satu kajian kasus lengkap tiga merek dari data mentah panel, penyusunan diagram dan matriks, proyeksi 4 bulan, perbandingan intervensi biaya, hingga rekomendasi keputusan.</p>
  <details>
  <summary><h3>A. Deskripsi kasus dan pembentukan ruang keadaan tiga merek</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan data survei panel 1.000 pelanggan atas tiga merek minuman kemasan (A, B, C) selama satu bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengodekan ruang keadaan $\{1=\text{A}, 2=\text{B}, 3=\text{C}\}$, menetapkan pangsa awal $\pi^{(0)}$, dan membangun tabel cacah transisi lengkap.</p>
  <h4>Poin bahasan</h4><p>Populasi pelanggan $N = 10.000$ diwakili panel 1.000 pelanggan; pangsa awal A = 450 (45%), B = 350 (35%), C = 200 (20%); tabel cacah perpindahan lengkap untuk seluruh 9 sel [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks frekuensi kasus: dari 450 pelanggan A menjadi (360, 63, 27); dari 350 pelanggan B menjadi (49, 245, 56); dari 200 pelanggan C menjadi (20, 40, 140) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek total baris: $360+63+27=450$; $49+245+56=350$; $20+40+140=200$; grand total $= 1.000$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari data tersebut, langsung tampak merek A memiliki retensi tertinggi ($360/450 = 80\%$) dibanding B ($245/350 = 70\%$) dan C ($140/200 = 70\%$). Latihan: hitung total pelanggan tiap merek pada akhir bulan ke-1 langsung dari penjumlahan kolom tabel cacah.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan tidak ada pelanggan baru atau keluar pasar selama 4 bulan kajian.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 2 Subbab C dan Bab 11 Subbab A dalam satu kasus terpadu.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke normalisasi sebelum memverifikasi total baris dan grand total tabel cacah.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi matriks transisi dan diagram alur kasus</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tabel cacah 1.000 responden menjadi matriks stokastik baris P beserta identifikasi arus perpindahan terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menormalisasi tabel kasus menjadi matriks $P$ eksak dan menggambarkan diagram 3 simpul lengkap dengan bobot keluarnya.</p>
  <h4>Poin bahasan</h4><p>Hasil normalisasi baris: baris A $(0{,}80; 0{,}14; 0{,}06)$, baris B $(0{,}14; 0{,}70; 0{,}16)$, baris C $(0{,}10; 0{,}20; 0{,}70)$; cek setiap baris tepat berjumlah $1{,}00$; pemetaan panah terbesar [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kasus $P = \begin{pmatrix} 0{,}80 & 0{,}14 & 0{,}06 \\ 0{,}14 & 0{,}70 & 0{,}16 \\ 0{,}10 & 0{,}20 & 0{,}70 \end{pmatrix}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek baris 1: $0{,}80+0{,}14+0{,}06=1{,}00$; baris 2: $0{,}14+0{,}70+0{,}16=1{,}00$; baris 3: $0{,}10+0{,}20+0{,}70=1{,}00$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari diagram, panah lintas merek terbesar secara proporsi adalah C ke B ($0{,}20$) dan B ke C ($0{,}16$), menunjukkan persaingan paling intens terjadi antara merek B dan merek C. Latihan: hitung total bobot panah masuk ke merek A (bukan 1!) dan jelaskan maknanya.</p>
  <h4>Batas Cakupan</h4><p>Seluruh 9 entri positif sehingga diagram cukup padat; fokus pada label panah rapi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4 dan Bab 5 pada angka kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai $p_{32} = 0{,}20$ berarti merek C kehilangan lebih banyak pelanggan secara jumlah absolut dibanding B (cek $0{,}20\times 200 = 40$ vs $0{,}16\times 350 = 56$).</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi pangsa dan jumlah pelanggan empat bulan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung evolusi pangsa pasar dari bulan 0 hingga bulan 4 memakai iterasi vektor 4 desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel proyeksi 4 bulan untuk ketiga merek dan melacak perubahan jumlah pelanggan tiap bulan.</p>
  <h4>Poin bahasan</h4><p>Bulan 0: $(0{,}4500; 0{,}3500; 0{,}2000)$; Bulan 1: $(0{,}4290; 0{,}3480; 0{,}2230)$; Bulan 2: $(0{,}4142; 0{,}3483; 0{,}2375)$; lanjutan ke bulan 3 dan 4 [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi ke skala pasar dilakukan dengan mengalikan tiap entri $\pi^{(n)}$ oleh $N = 10.000$ pelanggan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek bulan 1 untuk A: $0{,}45(0{,}80)+0{,}35(0{,}14)+0{,}20(0{,}10) = 0{,}360+0{,}049+0{,}020 = 0{,}4290$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun merek A memiliki retensi tertinggi ($80\%$), pangsa A justru turun dari $45{,}0\%$ ke $42{,}9\%$ (bulan 1) dan $41{,}4\%$ (bulan 2), sementara C tumbuh pesat dari $20{,}0\%$ ke $23{,}8\%$. Latihan: hitung proyeksi bulan 3 dan bulan 4 sampai 4 desimal dan pastikan jumlah baris tepat $1{,}0000$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung limit stasioner eksak $\pi^*$ (dibahas di Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik iterasi Bab 9 Subbab B dan proyeksi Bab 16 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan merek A pasti terus bertumbuh hanya karena retensinya paling tinggi ($80\%$).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung peluang loyalitas individu dua bulan</h3></summary>
  <p><strong>Catatan:</strong> Menjawab pertanyaan di tingkat individu: peluang pelanggan B beralih ke A dalam tepat 2 bulan dan peluang tetap setia di A selama 2 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung satu entri spesifik $p_{21}^{(2)}$ dan $p_{11}^{(2)}$ langsung dari $P$ untuk menjawab pertanyaan strategi loyalitas.</p>
  <h4>Poin bahasan</h4><p>Peluang pelanggan B berakhir di A pada bulan ke-2 ($p_{21}^{(2)}$); dekomposisi rute $B\to A\to A$, $B\to B\to A$, $B\to C\to A$; peluang loyal murni A selama 2 bulan ($0{,}80^2 = 0{,}64$) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang akuisisi tidak langsung 2 langkah dari B ke A melalui C adalah $p_{23}p_{31}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$p_{21}^{(2)} = (0{,}14)(0{,}80) + (0{,}70)(0{,}14) + (0{,}16)(0{,}10) = 0{,}112 + 0{,}098 + 0{,}016 = 0{,}226$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari pelanggan B saat ini, $22{,}6\%$ akan berada di merek A dua bulan lagi (dengan $1{,}6\%$ di antaranya sempat mampir ke C lebih dulu). Bandingkan dengan peluang bertahan murni A sebesar $64{,}0\%$ dan peluang kembali berada di A $p_{11}^{(2)} = 0{,}64 + 0{,}0196 + 0{,}006 = 0{,}6656$. Latihan: hitung $p_{31}^{(2)}$ dan $f_{31}^{(2)}$ lalu tafsirkan selisihnya.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada horizon 2 bulan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan latihan Bab 14 langsung ke konteks keputusan merek.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan rute transit melalui merek ketiga C saat menghitung $p_{21}^{(2)}$.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan dua strategi pemasaran merek A</h3></summary>
  <p><strong>Catatan:</strong> Memakai matriks modifikasi untuk mengevaluasi mana yang lebih efektif bagi merek A: program retensi atau promosi tarik pelanggan dari B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan pertambahan jumlah pelanggan merek A pada bulan ke-2 di bawah dua skenario intervensi.</p>
  <h4>Poin bahasan</h4><p>Strategi 1 (Retensi): naikkan $p_{AA}$ dari $0{,}80$ ke $0{,}85$ (turunkan $p_{AB}$ ke $0{,}09$); Strategi 2 (Akuisisi B): naikkan $p_{BA}$ dari $0{,}14$ ke $0{,}19$ (turunkan $p_{BB}$ ke $0{,}65$); perbandingan dampak bersih pada $N = 10.000$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak intervensi pada bulan ke-2 adalah selisih jumlah pelanggan merek A terhadap skenario dasar ($4.142$ pelanggan) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bulan 1 Strategi 1: tambahan $0{,}05 \times 4.500 = +225$ pelanggan (total $4.515$). Bulan 1 Strategi 2: tambahan $0{,}05 \times 3.500 = +175$ pelanggan (total $4.465$) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahkan di bulan 1 saja, perubahan $+5$ poin pada retensi A langsung unggul $+50$ pelanggan atas perubahan $+5$ poin pada akuisisi dari B karena basis awal A lebih besar. Latihan: hitung hasil bulan ke-2 untuk kedua strategi dan periksa apakah keunggulan Strategi 1 makin melebar.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan biaya pelaksanaan kedua strategi setara; bila biaya berbeda jauh, bandingkan per rupiah anggaran.</p>
  <h4>Keterkaitan</h4><p>Memperluas perbandingan skenario Bab 15 Subbab C ke pasar tiga merek.</p>
  <h4>Kesalahan umum</h4><p>Hanya meninjau besaran kenaikan parameter ($+0{,}05$) tanpa mengalikannya dengan ukuran basis pelanggan masing-masing baris.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan eksekutif dan rekomendasi berbasis bukti</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh angka kasus menjadi satu rekomendasi keputusan yang dilengkapi asumsi dan syarat pemantauan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan manajerial satu paragraf berisi diagnosis tren, strategi terpilih, perkiraan hasil, dan batas asumsi.</p>
  <h4>Poin bahasan</h4><p>Diagnosis penurunan alami merek A dari $45\%$ ke $41{,}4\%$ dalam 2 bulan akibat arus pindah dari basis besar; rekomendasi prioritas retensi; catatan pemantauan ulang apabila pesaing C melancarkan promo baru [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan keputusan menyertakan metrik utama, horizon waktu, pembanding baseline, dan pemicu kalibrasi ulang [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Format keputusan: [Temuan tren] + [Pilihan strategi & selisih pelanggan] + [Asumsi pasar tertutup & homogen] + [Indikator pantau] [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kondisi pasar saat ini, pangsa merek A diproyeksikan turun dari 45,0% ke 41,4% dalam 2 bulan meski retensinya tertinggi. Menaikkan retensi A sebesar 5 poin persen memberi +225 pelanggan di bulan pertama (unggul atas strategi akuisisi dari B sebesar +175). Evaluasi ulang matriks transisi wajib dilakukan setiap kuartal. Latihan: tuliskan catatan risiko utama jika survei panel awal hanya melibatkan 100 responden.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi anggaran iklan multikanal atau analisis profitabilitas per unit produk.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh kajian terapan Buku 23 sebelum rangkuman akhir di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memberikan rekomendasi tanpa menyebutkan syarat homogenitas dan ketidakpastian survei panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Daftar periksa induk dan jembatan ke Buku 24</h2></summary>
<p><strong>Catatan:</strong> Merangkum audit kompetensi inti rantai Markov waktu diskret pengantar sekaligus memetakan jembatan menuju klasifikasi keadaan dan distribusi stasioner di Buku 24.</p>
  <details>
  <summary><h3>A. Daftar periksa pemodelan dari narasi ke matriks P</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan lima uji wajib sebelum mempercayai rumusan model rantai Markov yang baru dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit model rantai Markov baru menggunakan lima poin: indeks waktu, partisi ruang keadaan, uji Markov, homogenitas, dan validitas matriks.</p>
  <h4>Poin bahasan</h4><p>Langkah 1 waktu diskret; Langkah 2 $S$ saling lepas dan lengkap; Langkah 3 cukup ordo-1 tanpa memori tersembunyi; Langkah 4 homogenitas masuk akal; Langkah 5 $p_{ij} \ge 0$ dan jumlah tiap baris $= 1$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Audit model praproyeksi memeriksa struktur stokastik sebelum menjalankan satu pun perkalian matriks [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat 5 titik: lulus semua baru lanjut menghitung $P^2$, $P^n$, atau $\pi^{(n)}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum menghitung proyeksi kredit 3 kuartal, pastikan status Lunas/Gagal Bayar tidak terlupakan, urutan label konsisten, dan ketiga baris berjumlah tepat $1{,}00$. Latihan: audit salah satu soal buatan sendiri dari Bab 10 memakai kelima poin tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji statistik lanjutan untuk memverifikasi asumsi dari data sampel besar.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1-4 dan Bab 12 dalam satu protokol ringkas.</p>
  <h4>Kesalahan umum</h4><p>Langsung melakukan perkalian matriks $P^4$ sebelum mengecek jumlah baris matriks $P$ awal.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa perhitungan dua dan n langkah</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pemeriksaan akurasi aritmetika untuk p_ij^(2), Chapman-Kolmogorov, pi^(n), dan kunjungan pertama f_ij^(2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kekeliruan hitung pada $P^n$ maupun $\pi^{(n)}$ secara mandiri memakai tiga uji silang.</p>
  <h4>Poin bahasan</h4><p>Cek arah perkalian $\pi^{(0)} P^n$ (vektor baris di kiri); cek jumlah baris $P^n$ dan jumlah entri $\pi^{(n)}$ sama dengan $1$; cek penyusutan rentang kolom $\Delta_j^{(n+1)} \le \Delta_j^{(n)}$; pembedaan $p_{ij}^{(2)}$ vs $f_{ij}^{(2)}$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol mutu numerik memastikan setiap langkah antara bebas dari galat ketik maupun pembulatan dini [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu simpan 4 desimal antara, bulatkan 2-3 desimal hanya saat menyajikan tabel akhir [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $\pi^{(3)}$ berjumlah $0{,}97$, segera lacak langkah terakhir alih-alih melanjutkan ke $\pi^{(4)}$. Latihan: periksa kembali satu tabel proyeksi Bab 16 menggunakan ketiga uji silang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi hitungan tangan dan lembar kerja dasar.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 6-9 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan iterasi padahal jumlah baris langkah sebelumnya sudah menyimpang jauh dari $1$.</p>
  </details>
  <details>
  <summary><h3>C. Peta perbedaan Buku 23 dan Buku 24</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas transisi dari dinamika jangka pendek (Buku 23) menuju perilaku jangka panjang dan klasifikasi keadaan (Buku 24).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pertanyaan yang sudah tuntas di Buku 23 dari pertanyaan yang akan dipelajari di Buku 24.</p>
  <h4>Poin bahasan</h4><p>Cakupan Buku 23: $P$, diagram, $P^n$, $\pi^{(n)}$ untuk $n$ berhingga. Cakupan Buku 24: ketercapaian, kelas komunikasi, rekuren vs transien, periodisitas, sebaran stasioner $\pi = \pi P$, dan teorema limit [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran stasioner adalah vektor peluang baris $\pi$ yang tidak berubah sesudah satu langkah: $\pi P = \pi$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan inti jembatan menuju Buku 24: $\pi P = \pi$ dengan syarat $\sum_{i \in S} \pi_i = 1$ dan $\pi_i \ge 0$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada contoh kasus Bab 18, Buku 23 menghitung proyeksi bulan 1-4; Buku 24 akan mencari tepat nilai keseimbangan akhir $\pi^*$ ketika $n \to \infty$ dan membuktikan keunikannya. Latihan: uji secara langsung apakah $\pi = (0{,}6; 0{,}4)$ memenuhi $\pi P = \pi$ untuk $P = \begin{pmatrix} 0{,}8 & 0{,}2 \\ 0{,}3 & 0{,}7 \end{pmatrix}$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian keberadaan dan ketunggalan $\pi^*$ dilakukan secara penuh pada Buku 24, bukan di sini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 Subbab C dan Bab 17 Subbab C langsung ke pembuka Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari keseimbangan hanya dengan mengalikan $P$ sampai langkah ke-50 secara manual tanpa memahami syarat ergodisitas.</p>
  </details>
  <details>
  <summary><h3>D. Tiga latihan jembatan menuju sebaran stasioner</h3></summary>
  <p><strong>Catatan:</strong> Memberikan pratinjau ringan atas penyelesaian persamaan pi P = pi pada rantai dua keadaan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecahkan sistem dua persamaan untuk $\pi = (\pi_1, \pi_2)$ dan mencocokkannya dengan limit rumus tertutup Bab 7 Subbab C.</p>
  <h4>Poin bahasan</h4><p>Menulis $\pi_1 = \pi_1(1-a) + \pi_2 b$; menyederhanakan ke $a\pi_1 = b\pi_2$; substitusi $\pi_1 + \pi_2 = 1$; verifikasi hasil $(b/(a+b), a/(a+b))$ [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan keseimbangan global (balance equation) menyatakan total peluang masuk ke keadaan $j$ sama dengan total peluang berada di $j$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rantai 2 keadaan dengan $a+b > 0$: $\pi_1 = \frac{b}{a+b}$ dan $\pi_2 = \frac{a}{a+b}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = \begin{pmatrix} 0{,}85 & 0{,}15 \\ 0{,}20 & 0{,}80 \end{pmatrix}$ ($a=0{,}15, b=0{,}20$), diperoleh $\pi_1 = 0{,}20/0{,}35 = 4/7 \approx 0{,}5714$ dan $\pi_2 = 3/7 \approx 0{,}4286$. Nilai ini tepat menjadi sasaran yang didekati proyeksi bulan 1-3 di Bab 15. Latihan: cari keseimbangan untuk matriks cuaca $a=0{,}3, b=0{,}4$ dan cocokkan dengan arah gerak $\pi^{(n)}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyelesaikan sistem persamaan $m \ge 3$ maupun kasus banyak kelas tertutup.</p>
  <h4>Keterkaitan</h4><p>Menyambung hasil empiris Bab 15-16 dengan teori keseimbangan Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan persamaan normalisasi $\pi_1 + \pi_2 = 1$ sehingga sistem tampak memiliki solusi tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Rencana belajar lanjutan menuju Buku 24-27</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh alur Rumpun 05 (Proses Stokastik Diskret) agar pembaca melihat posisi Buku 23 dalam gambar besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau kesiapan prasyarat dirinya dari Buku 23 sebelum melanjutkan ke Buku 24 (Klasifikasi dan Stasioner) hingga Buku 27.</p>
  <h4>Poin bahasan</h4><p>Urutan penguasaan: Buku 23 (fondasi & $n$-langkah) -> Buku 24 (klasifikasi & sebaran stasioner) -> Buku 25 (rantai serap & waktu kunjungan) -> Buku 26-27 (aplikasi proses diskret lanjutan); tiga indikator kesiapan mandiri [S1][S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat minimum lanjut ke Buku 24 adalah kelancaran menyusun $P$, membaca diagram, dan menghitung $P^n$ maupun $\pi^{(n)}$ tanpa salah arah baris-kolom [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga uji diagnostik akhir: (1) bangun matriks & diagram dari narasi; (2) hitung $P^2$ dan $\pi^{(3)}$; (3) jelaskan beda $p_{ij}^{(2)}$ dan $f_{ij}^{(2)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila pembaca telah dapat menyelesaikan keseluruhan kajian kasus tiga merek Bab 18 secara mandiri beserta audit jumlah barisnya, fondasi untuk memasuki klasifikasi keadaan dan teorema limit di Buku 24 sudah siap. Latihan: tandai satu subbab tersulit dari Bab 1-18 untuk diulang sebelum membuka Buku 24.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas materi teknis dari Buku 24-27 di sini; hanya memberikan peta transisi belajar.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 23 secara tuntas dan membuka jalan langsung ke Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke klasifikasi rekuren/transien Buku 24 saat belum lancar membaca arah panah keluar dan perkalian baris-kolom pada matriks $P$.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Sumber primer dan buku teks baku teori peluang yang digunakan pada buku ini.</p>
<ol>
<li><strong>[S1]</strong> Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (ed. ke-2). Chapman &amp; Hall/CRC Press. ISBN 978-1-138-36991-7. <a href="https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ">https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ</a></li>
<li><strong>[S2]</strong> Ross, S. M. (2018). <em>A First Course in Probability</em> (ed. ke-10). Pearson. ISBN 978-0-13-475311-9. <a href="https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889">https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889</a></li>
<li><strong>[S3]</strong> Grimmett, G., &amp; Stirzaker, D. (2020). <em>Probability and Random Processes</em> (ed. ke-4). Oxford University Press. ISBN 978-0-19-884760-1. <a href="https://global.oup.com/academic/product/probability-and-random-processes-9780198847601">https://global.oup.com/academic/product/probability-and-random-processes-9780198847601</a></li>
</ol>
</details>
