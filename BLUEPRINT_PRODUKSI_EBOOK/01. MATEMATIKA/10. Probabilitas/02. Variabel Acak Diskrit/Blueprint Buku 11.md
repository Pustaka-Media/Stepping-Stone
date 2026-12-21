<h1>Sebaran Diskrit Lanjutan: Hipergeometrik, Multinomial, dan Negatif Binomial</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> sebaran diskrit lanjutan mencakup hipergeometrik (pengambilan tanpa pengembalian), multinomial ($k \ge 3$ kategori saling lepas dengan $n$ tetap), dan binomial negatif (waktu tunggu hingga $r$ sukses, termasuk konvensi $T$ dan $Y$ serta kasus khusus geometrik $r=1$). Fondasi peluang dan pencacahan berada di Cabang 01 (Buku 01–06), distribusi diskrit dasar (Bernoulli, Binomial, Geometrik, Poisson) berada di Buku 07–10, variabel acak kontinu berada di Cabang 03 (Buku 12 ke atas), dan inferensi statistik formal berada di cabang Statistika.</p>

<details>
<summary><h2>Bab 1: Gagasan sebaran diskrit lanjutan</h2></summary>

<p><strong>Catatan:</strong> Membedakan situasi pengambilan tanpa pengembalian, percobaan berkategori lebih dari dua, dan penantian beberapa keberhasilan dari model Bernoulli/binomial dasar.</p>

  <details>
  <summary><h3>A. Pengambilan tanpa pengembalian dan hasil berkategori</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga perluasan utama dari model binomial dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan asumsi binomial (independen, dua hasil, banyak percobaan tetap) mulai dilanggar dan memilih perluasan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pelanggaran independensi (tanpa pengembalian → hipergeometrik); pelanggaran dua kategori (k ≥ 3 kategori → multinomial); pelanggaran n tetap (menunggu r sukses → binomial negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran diskrit lanjutan memperluas ruang Bernoulli $(n, p)$ ketika populasi terbatas tanpa pengembalian, kategori $k \ge 3$, atau jumlah percobaan $T$ acak (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek 3 asumsi: (1) Apakah ada pengembalian? (2) Berapa jumlah kategori hasil $k$? (3) Apakah $n$ tetap atau berhenti pada sukses ke-$r$?</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak 20 resistor (6 rusak), ambil 4 tanpa pengembalian → hipergeometrik; pilah komponen ke kategori baik/ringan/berat → multinomial; uji hingga 3 resistor baik → binomial negatif. Latihan: klasifikasikan 3 skenario gudang sesuai asumsi yang dilanggar.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan konsep tiga keluarga; rumus PMF lengkap dibahas di Bab 2, 5, dan 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk dari Buku 09–10 (Bernoulli/Binomial/Geometrik/Poisson) ke model diskrit lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan binomial pada setiap soal cacah diskrit tanpa menguji tiga asumsi inti.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus: memilih model dari cerita gudang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan saringan tiga asumsi pada satu lot komponen elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keluarga distribusi tepat untuk tiga pertanyaan berbeda pada lot gudang yang sama.</p>
  <h4>Poin bahasan</h4><p>Lot berisi 50 unit (8 cacat, 12 grade B, 30 grade A); bandingkan pertanyaan tanpa pengembalian, banyak kategori, dan penghentian saat target tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu populasi terbatas berukuran $N$ dengan proporsi kategori $p_j = K_j/N$ menghasilkan perilaku bergantung saat diambil tanpa pengembalian (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 1 lot $N=50$: pertanyaan (a) jumlah cacat pada $n=6$ tanpa pengembalian → $H(50,8,6)$; (b) cacah $(A,B,\text{cacat})$ dengan pengembalian → $\mathrm{Mult}(n; p_A, p_B, p_C)$; (c) nomor unit saat cacat ke-3 ditemukan → $\mathrm{NB}(r=3, p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $N=50, K=8, n=6$, peluang tanpa cacat adalah $H(50,8,6;0) = \binom{8}{0}\binom{42}{6}/\binom{50}{6} \approx 0{,}3301$, bukan $(42/50)^6 \approx 0{,}3040$. Latihan: identifikasi model untuk 3 pertanyaan tambahan pada lot buku cetak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi model, bukan penurunan ekspektasi atau varian.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada Bab 1.A dan menjadi jembatan ke kajian kasus Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu lot data hanya bisa dimodelkan oleh satu keluarga sebaran tunggal.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa kewajaran hasil pemilihan model</h3></summary>
  <p><strong>Catatan:</strong> Menguji kesesuaian dukungan (support) dan parameter sebelum menghitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas bawah dan atas peubah acak hasil pemilihan model.</p>
  <h4>Poin bahasan</h4><p>Uji rentang $k$ pada hipergeometrik, kendala jumlah $\sum X_j = n$ pada multinomial, dan batas bawah $t \ge r$ pada binomial negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Dukungan (support) $\mathcal{S}_X = \{x : P(X=x) \gt 0\}$ wajib sesuai struktur fisik eksperimen sebelum mengevaluasi PMF (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hipergeometrik: $\max(0, n-(N-K)) \le k \le \min(n, K)$. Multinomial: $x_j \in \{0,\dots,n\}$ dan $\sum x_j = n$. Binomial negatif (konvensi percobaan): $t \in \{r, r+1, \dots\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $H(12,5,4)$: batas bawah $\max(0, 4-7) = 0$ dan batas atas $\min(4,5) = 4$; bila $n=8, K=5, N=12$, batas bawah menjadi $\max(0, 8-7) = 1$, sehingga $k=0$ mustahil. Latihan: tentukan dukungan untuk $H(10,7,6)$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi dukungan diskrit; tidak membahas domain peubah kontinu.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada setiap bab perhitungan (Bab 2, 5, 7, 13, 14).</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang pada nilai $k$ di luar dukungan tanpa mengecek batas fisik.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan keluarga terpilih</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan alasan pemilihan model dalam format ringkas satu kalimat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis justifikasi formal pemilihan keluarga distribusi yang dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Komponen justifikasi: mekanisme sampling, jumlah kategori, kondisi berhenti, dan daftar parameter lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi model lengkap wajib menyebutkan nama keluarga, seluruh parameter, dan konvensi peubah yang diukur (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Templat: '$X \sim \text{Keluarga}(\text{parameter})$, mengukur [objek], dengan syarat [pengembalian/kategori/berhenti]'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh valid: '$X \sim H(20, 6, 4)$, menyatakan jumlah resistor rusak pada sampel 4 unit tanpa pengembalian dari lot 20 unit berisi 6 rusak.' Latihan: tulis justifikasi untuk model menunggu 4 penjualan sukses.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penyusunan spesifikasi model; belum membahas penaksiran parameter dari data.</p>
  <h4>Keterkaitan</h4><p>Menjadi format standar jawaban pada Bab 10, 15, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis '$X \sim \mathrm{NB}(3, 0{,}4)$' tanpa menyatakan apakah $X$ menghitung total percobaan atau total kegagalan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilahan cepat lima skenario nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilah skenario ke dalam hipergeometrik, multinomial, binomial negatif, atau kembali ke binomial.</p>
  <h4>Poin bahasan</h4><p>Lima skenario pendek: kartu bridge, survei 4 merek kopi, kontrol mutu 3 label, wawancara hingga 3 kandidat lolos, dan lempar koin 10 kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi sebaran bertumpu pada invariansi sifat eksperimen: independensi, jumlah kategori, dan aturan henti (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tandai (I/D) independen/dependen, (2/$k$) jumlah kategori, (F/R) $n$ tetap atau target $r$ sukses.</p>
  <h4>Contoh &amp; latihan</h4><p>(1) 5 kartu dari 52 tanpa kembali → (D,2,F) Hipergeometrik; (2) 20 pembeli memilih 4 merek bebas → (I,4,F) Multinomial; (3) wawancara hingga 3 lolos → (I,2,R) Binomial negatif; (4) lempar koin 10 kali → (I,2,F) Binomial. Latihan: klasifikasikan soal tiket lotre 100 lembar.</p>
  <h4>Batas Cakupan</h4><p>Hanya latihan klasifikasi tanpa perhitungan PMF penuh.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.A–1.D dan menjadi pengantar pohon keputusan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'mengambil 5 kartu sekaligus' sama dengan '5 kali independen'.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa validitas parameter</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar setiap parameter numerik berada dalam domain sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan bilangan bulat, batas positif, dan jumlah peluang sama dengan satu.</p>
  <h4>Poin bahasan</h4><p>Validasi $N, K, n$ pada hipergeometrik; $p_j \ge 0, \sum p_j = 1$ pada multinomial; $r \in \mathbb{N}$ dan $0 \lt p \le 1$ pada binomial negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter sah adalah syarat perlu agar PMF bernilai taknegatif dan berjumlah tepat $1$ (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek: $0 \le K \le N$, $0 \le n \le N$; $p_j \in [0,1]$ dengan $\sum_{j=1}^k p_j = 1$; $r \ge 1$ bulat dan $p \in (0,1]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Parameter $H(10, 12, 4)$ tidak sah ($K \gt N$); $\mathrm{Mult}(10; 0{,}5; 0{,}4; 0{,}2)$ tidak sah ($\sum p_j = 1{,}1 \ne 1$); $\mathrm{NB}(3, 0)$ tak terdefinisi karena sukses tak pernah terjadi. Latihan: audit 4 pasangan parameter.</p>
  <h4>Batas Cakupan</h4><p>Validasi parameter teoretis; estimasi parameter dari sampel ada di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai cek awal sebelum seluruh latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Langsung mensubstitusi angka soal ke rumus tanpa memeriksa apakah $\sum p_j = 1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Sebaran hipergeometrik</h2></summary>

<p><strong>Catatan:</strong> Membangun rumus PMF hipergeometrik dari prinsip pencacahan kombinasi serta menerapkannya pada populasi terbatas tanpa pengembalian.</p>

  <details>
  <summary><h3>A. Contoh pengambilan dari populasi kecil</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PMF hipergeometrik secara intuitif pada kotak kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang memperoleh tepat $k$ item sukses saat mengambil $n$ item tanpa pengembalian.</p>
  <h4>Poin bahasan</h4><p>Populasi $N$, sukses $K$, gagal $N-K$, ukuran sampel $n$; prinsip perkalian kombinasi $\binom{K}{k}\binom{N-K}{n-k}/\binom{N}{n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah acak $X \sim H(N, K, n)$ memiliki PMF $P(X=k) = \frac{\binom{K}{k}\binom{N-K}{n-k}}{\binom{N}{n}}$ untuk $\max(0,n-(N-K)) \le k \le \min(n,K)$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penyebut $\binom{N}{n}$; hitung pembilang $\binom{K}{k}\binom{N-K}{n-k}$; bagi dan periksa $\sum P(X=k)=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak $N=20, K=6, n=4$: $P(X=0)=\frac{\binom{6}{0}\binom{14}{4}}{\binom{20}{4}}=\frac{1001}{4845}\approx 0{,}2066$; $P(X=1)\approx 0{,}4508$; $P(X=2)\approx 0{,}2817$; $P(X=3)\approx 0{,}0578$; $P(X=4)\approx 0{,}0031$ (jumlah $=1{,}0000$). Latihan: hitung $P(X=2)$ untuk $H(12,5,4)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada PMF dua kelas (sukses vs gagal); perluasan banyak kelas menjadi hipergeometrik multivariat di luar cakupan inti.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kombinasi dari Buku 02–03 dan menjadi dasar Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan faktor urutan $n!$ padahal soal tidak memedulikan urutan pengambilan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil dengan identitas Vandermonde</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa seluruh peluang PMF berjumlah tepat satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan normalisasi tabel PMF hipergeometrik menggunakan identitas Vandermonde.</p>
  <h4>Poin bahasan</h4><p>Identitas $\sum_k \binom{K}{k}\binom{N-K}{n-k} = \binom{N}{n}$; cek simetri $H(N,K,n)$ dan $H(N,n,K)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Vandermonde $\sum_{k=0}^{n} \binom{K}{k}\binom{N-K}{n-k} = \binom{N}{n}$ menjamin total massa peluang hipergeometrik sama dengan $1$ (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan seluruh pembilang $\binom{K}{k}\binom{N-K}{n-k}$ untuk $k$ dalam dukungan; wajib sama persis dengan $\binom{N}{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H(20,6,4)$: pembilang berturut-turut $1001 + 2184 + 1365 + 280 + 15 = 4845 = \binom{20}{4}$. Tepat $1{,}0000$. Latihan: verifikasi identitas Vandermonde pada $H(12,5,4)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kombinatorial ringkas; tidak membahas fungsi pembangkit momen hipergeometrik.</p>
  <h4>Keterkaitan</h4><p>Menegaskan syarat sah PMF dari Buku 07 Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan tiap peluang terlalu dini lalu bingung karena jumlah tabel menjadi $0{,}9998$ atau $1{,}0002$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan peluang rentang (kumulatif)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang 'paling sedikit', 'paling banyak', dan 'di antara' dari PMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan frasa batas menjadi jumlah suku hipergeometrik yang paling efisien.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan komplemen $P(X \ge 1) = 1 - P(X=0)$ dan penjumlahan suku untuk $P(X \le c)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat $c$, $P(X \le c) = \sum_{k \le c} \frac{\binom{K}{k}\binom{N-K}{n-k}}{\binom{N}{n}}$ dan $P(X \ge 1) = 1 - P(X=0)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan banyaknya suku di kejadian utama vs komplemennya; pilih sisi dengan suku lebih sedikit.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari dek kartu $N=52$, ambil $n=5$, hitung peluang mendapat minimal 1 kartu hati ($K=13$): $P(X=0) = \frac{\binom{39}{5}}{\binom{52}{5}} \approx 0{,}2215$, sehingga $P(X \ge 1) = 1 - 0{,}2215 = 0{,}7785$. Latihan: hitung $P(X \le 1)$ pada $H(20,6,4)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya kumulatif eksak diskrit; pendekatan normal tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 07 Bab 3 (CDF diskrit) ke distribusi hipergeometrik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(X \ge 1)$ dengan menulis 1 − $P(X=1)$ alih-alih 1 − $P(X=0)$.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam tabel kerja terstandar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel distribusi hipergeometrik agar siap untuk hitung ekspektasi dan varian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat tabel kolom $k$, pembilang, $p(k)$, dan $F(k)$ yang bebas salah hitung.</p>
  <h4>Poin bahasan</h4><p>Format tabel 4 kolom dan pencatatan rasio pecahan sebelum desimal 4 angka.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyajian PMF berbentuk pecahan eksak menjaga ketelitian saat dihitung ulang oleh pembaca atau auditor (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom: $k \mid \binom{K}{k}\binom{N-K}{n-k} \mid P(X=k) \mid F(k)$. Sel terakhir $F(k_{\max})$ wajib bernilai $1{,}0000$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $H(12,5,4)$, $\binom{12}{4}=495$; pada $k=2$: $\binom{5}{2}\binom{7}{2}=10\times 21=210$, sehingga $P(X=2)=210/495\approx 0{,}4242$. Latihan: lengkapi tabel $k=0$ hingga $k=4$ untuk $H(12,5,4)$.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan tabel diskrit kecil; untuk $n$ besar gunakan perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan input langsung bagi perhitungan momen Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan baris $k=0$ atau $k_{\max}$ yang peluangnya kecil namun tidak nol.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa dualitas parameter (K dan n)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan simetri alami $H(N,K,n) \equiv H(N,n,K)$ untuk mempermudah hitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dan menguji mengapa menukar $K$ dan $n$ menghasilkan PMF identik.</p>
  <h4>Poin bahasan</h4><p>Simetri aljabar $\frac{\binom{K}{k}\binom{N-K}{n-k}}{\binom{N}{n}} = \frac{\binom{n}{k}\binom{N-n}{K-k}}{\binom{N}{K}}$; interpretasi 'memilih sampel' vs 'menandai sukses'.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran hipergeometrik bersifat simetris terhadap penukaran $(K, n)$ karena kedua himpunan bagian berukuran $K$ dan $n$ sama-sama dipilih dari $N$ elemen (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti $(K, n) \mapsto (n, K)$ lalu verifikasi $\binom{K}{k}\binom{N-K}{n-k}\binom{N}{K} = \binom{n}{k}\binom{N-n}{K-k}\binom{N}{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pada $N=20, k=2$: $H(20,6,4;2) = \frac{\binom{6}{2}\binom{14}{2}}{\binom{20}{4}} = \frac{1365}{4845} \approx 0{,}2817$; sedangkan $H(20,4,6;2) = \frac{\binom{4}{2}\binom{16}{4}}{\binom{20}{6}} = \frac{6\times 1820}{38760} = \frac{10920}{38760} \approx 0{,}2817$. Latihan: buktikan $H(52,13,5;2) = H(52,5,13;2)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada simetri PMF; tidak membahas sifat log-konkavitas hipergeometrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jalan pintas berguna pada soal kartu dan lot gudang Bab 13 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira menukar $K$ dan $n$ selalu mengubah peluang meski $N$ dan $k$ tetap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Harapan dan varian hipergeometrik</h2></summary>

<p><strong>Catatan:</strong> Menurunkan ekspektasi dan varian hipergeometrik dengan indikator serta memaknai faktor koreksi populasi terbatas (FPC).</p>

  <details>
  <summary><h3>A. Contoh kasus: ekspektasi dengan indikator</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $E[X] = nK/N$ tanpa menjumlahkan koefisien binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai harapan hipergeometrik memakai linearitas harapan atas indikator.</p>
  <h4>Poin bahasan</h4><p>Definisi indikator $I_j = 1$ jika tarikan ke-$j$ sukses; kesamaan peluang marginal $P(I_j=1)=K/N$; linearitas harapan tanpa independensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $X = \sum_{j=1}^n I_j$ dengan $I_j \sim \mathrm{Bern}(K/N)$ meskipun saling bergantung, maka $E[X] = n\frac{K}{N}$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Set $p = K/N$; hitung $E[X] = np = n(K/N)$; pastikan sama dengan $\sum k\,p(k)$ pada tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H(20,6,4)$: $p = 6/20 = 0{,}30$, maka $E[X] = 4 \times 0{,}30 = 1{,}20$. Cek tabel Bab 2.A: $0(0{,}2066)+1(0{,}4508)+2(0{,}2817)+3(0{,}0578)+4(0{,}0031) = 1{,}2001 \approx 1{,}20$. Latihan: hitung $E[X]$ untuk $H(50,8,6)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan linearitas harapan dan kovariansi indikator; tanpa pembuktian hipergeometrik tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Memakai sifat indikator dari Buku 07 dan kovariansi dasar Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengira $E[X] = nK/N$ hanya berlaku jika pengambilan dilakukan dengan pengembalian.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil varian dan FPC</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menghitung varian hipergeometrik dengan faktor koreksi populasi terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\mathrm{Var}(X)$ dan simpangan baku serta menafsirkan efek pengurangan varian akibat tanpa pengembalian.</p>
  <h4>Poin bahasan</h4><p>Kovariansi $\mathrm{Cov}(I_i, I_j) = -\frac{K(N-K)}{N^2(N-1)}$; faktor koreksi populasi terbatas $\mathrm{FPC} = \frac{N-n}{N-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Varian $X \sim H(N, K, n)$ ialah $\mathrm{Var}(X) = n\frac{K}{N}\left(1-\frac{K}{N}\right)\frac{N-n}{N-1}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $p = K/N$ dan $q = 1-p$; (2) hitung $npq$; (3) kalikan $\mathrm{FPC} = (N-n)/(N-1)$; (4) akar kuadratkan untuk $\mathrm{SD}(X)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H(20,6,4)$: $npq = 4(0{,}30)(0{,}70) = 0{,}84$; $\mathrm{FPC} = 16/19 \approx 0{,}8421$; $\mathrm{Var}(X) = 0{,}84 \times \frac{16}{19} \approx 0{,}7074$; $\mathrm{SD}(X) \approx 0{,}8411$. Latihan: hitung varian dan SD untuk $H(12,5,4)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus populasi terbatas $N \ge 2$; kasus $N=1$ bersifat degenerat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan selisih sebaran terhadap binomial pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor $\frac{N-n}{N-1}$ sehingga varian menjadi terlalu besar (sama dengan binomial).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan arti korelasi negatif antar-tarikan</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa mengambil tanpa pengembalian menekan ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara intuitif mengapa $\mathrm{Var}(H) \le \mathrm{Var}(\mathrm{Bin})$ untuk semua $n \ge 2$.</p>
  <h4>Poin bahasan</h4><p>Bila $I_i=1$, sisa item sukses berkurang menjadi $K-1$ dari $N-1$, sehingga $P(I_j=1|I_i=1) \lt P(I_j=1)$; kasus ekstrem $n=N \implies \mathrm{FPC}=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $N \gt 1$ dan $n \ge 2$, kovariansi negatif antar-indikator menyebabkan $\mathrm{Var}(X_{\mathrm{H}}) \lt \mathrm{Var}(X_{\mathrm{Bin}})$ dengan rasio tepat $\frac{N-n}{N-1}$ (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\mathrm{FPC}$ di tiga titik: $n=1$ ($\mathrm{FPC}=1$), $n=N/2$ ($\mathrm{FPC}\approx 0{,}5$), dan $n=N$ ($\mathrm{FPC}=0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengambil seluruh kotak ($n=20$ dari $N=20, K=6$), hasilnya pasti $X=6$, maka $\mathrm{FPC}=0/19=0$ dan $\mathrm{Var}(X)=0$. Saat $n=5$ dari $N=20$, $\mathrm{FPC}=15/19\approx 0{,}7895$ (varian turun $21{,}05\%$). Latihan: tafsirkan penurunan varian saat $n=10, N=20$.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi statistik; tidak membahas koreksi populasi terbatas pada estimator survei kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar aturan praktis Bab 4 ($n/N \le 0{,}05$ atau $0{,}10$).</p>
  <h4>Kesalahan umum</h4><p>Berpikir pengambilan tanpa pengembalian meningkatkan risiko keragaman hasil sampel.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil ringkasan momen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kartu ringkasan parameter dan momen hipergeometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan ringkasan $(E, \mathrm{Var}, \mathrm{SD}, \mathrm{FPC})$ yang teraudit.</p>
  <h4>Poin bahasan</h4><p>Template pelaporan empat metrik dan verifikasi numerik dengan definisi $\sum (k-\mu)^2 p(k)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang antara rumus tertutup $npq\cdot\mathrm{FPC}$ dan definisi langsung $\sum (k-\mu)^2 p(k)$ memastikan bebas kesalahan aljabar (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $N, K, n, p=K/N$, lalu $E[X]$, $\mathrm{FPC}$, $\mathrm{Var}(X)$, dan $\mathrm{SD}(X)$ hingga 4 desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu $H(50,8,6)$: $p=0{,}16$; $E[X]=0{,}96$; $\mathrm{FPC}=44/49\approx 0{,}8980$; $\mathrm{Var}(X)=6(0{,}16)(0{,}84)(44/49)\approx 0{,}7241$; $\mathrm{SD}(X)\approx 0{,}8509$. Latihan: buat kartu ringkasan $H(52,13,5)$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan dua momen pertama; kemencengan (skewness) dan kurtosis berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada laporan Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan satuan SD sebagai kuadrat unit (misal unit$^2$) padahal satuan SD sama dengan unit $E[X]$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: uji momen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hipergeometrik dan binomial dari pasangan $(E, \mathrm{Var})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis apakah pasangan rata-rata dan varian berasal dari sampel terbatas atau bebas.</p>
  <h4>Poin bahasan</h4><p>Bandingkan rasio $\mathrm{Var}(X)/E[X]$ terhadap $1-p$: pada binomial tepat $1-p$, sedangkan pada hipergeometrik sebesar $(1-p)\frac{N-n}{N-1} \lt 1-p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dispersi $\frac{\mathrm{Var}(X)}{E[X]} = (1-p)\mathrm{FPC}$ menjadi indikator kuat ketergantungan akibat populasi terbatas (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $d = \mathrm{Var}(X)/E[X]$; jika $d \lt 1-p$, selidiki kemungkinan sampling tanpa pengembalian dari $N$ kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu sampel $n=4, p=0{,}30$ menunjukkan $E[X]=1{,}20$ dan $\mathrm{Var}(X)=0{,}7074$: maka $d=0{,}5895 \lt 1-0{,}30=0{,}70$, mengindikasikan $\mathrm{FPC} = 0{,}5895/0{,}70 \approx 0{,}8421$ ($N=20$). Latihan: selidiki apakah $(E=2, \mathrm{Var}=1{,}6)$ pada $n=5$ sesuai binomial.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan indeks dispersi terhadap binomial; overdispersi Poisson/NB dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 ke evaluasi kelayakan model Bab 10 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathrm{Var}(X) \lt E[X]$ otomatis berarti hipergeometrik tanpa membandingkan dengan $1-p$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Hipergeometrik dan binomial</h2></summary>

<p><strong>Catatan:</strong> Mengukur kapan binomial cukup dekat untuk menghampiri hipergeometrik serta memeriksa galat numerik ketika populasi $N$ tidak cukup besar.</p>

  <details>
  <summary><h3>A. Contoh pembanding pada N=100 vs N=20</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan PMF hipergeometrik dan binomial pada proporsi $p$ yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung selisih absolut dan relatif antara $H(N,K,n)$ dan $\mathrm{Bin}(n, K/N)$.</p>
  <h4>Poin bahasan</h4><p>Tetapkan $p=K/N=0{,}20$ dan $n=5$; bandingkan $P(X=2)$ saat $N=100$ (rasio $n/N=5\%$) vs $N=20$ (rasio $n/N=25\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $N \to \infty$ dengan $K/N \to p$ tetap dan $n$ tetap, PMF hipergeometrik konvergen titik-demi-titik ke PMF $\mathrm{Bin}(n,p)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $p_H = H(N,K,n;k)$, $p_B = \mathrm{Bin}(n,K/N;k)$, galat absolut $|p_H - p_B|$, dan $\mathrm{FPC}=(N-n)/(N-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $p=0{,}20, n=5, k=2$: $\mathrm{Bin}(5;0{,}20;2)=0{,}2048$. Untuk $N=100, K=20$: $H(100,20,5;2)\approx 0{,}2073$ (galat $+0{,}0025$, $\mathrm{FPC}=0{,}9596$). Untuk $N=20, K=4$: $H(20,4,5;2) = \binom{4}{2}\binom{16}{3}/\binom{20}{5} \approx 0{,}2167$ (galat $+0{,}0119$). Latihan: bandingkan pada $k=0$ untuk kedua nilai $N$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan titik dan varian; pendekatan normal atau Poisson tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan FPC dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan $N$ besar hanya dengan melihat $N=100$ tanpa memeriksa rasio $n/N$.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil lewat rasio sampel terhadap populasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji aturan praktis $n/N \le 0{,}05$ (ketat) atau $0{,}10$ (longgar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah aproksimasi binomial layak berdasarkan batas galat varian.</p>
  <h4>Poin bahasan</h4><p>Batas fraksi sampling $f = n/N$; hubungan aproksimat $\mathrm{FPC} \approx 1 - n/N$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis yang lazim mensyaratkan $n/N \le 0{,}05$ (sehingga $\mathrm{FPC} \ge 0{,}95$) agar aproksimasi binomial tidak melebihkan varian lebih dari sekitar $5\%$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $f = n/N$ dan $\mathrm{FPC} = (N-n)/(N-1)$; tolak aproksimasi binomial bila $f \gt 0{,}10$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $N=500, n=25$, maka $f=0{,}05$ dan $\mathrm{FPC}=475/499\approx 0{,}9519$ (layak). Jika $N=50, n=10$, maka $f=0{,}20$ dan $\mathrm{FPC}=40/49\approx 0{,}8163$ (wajib pakai hipergeometrik eksak). Latihan: tentukan nilai $N$ minimal agar sampel $n=30$ memenuhi $f \le 0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis umum untuk estimasi varian; untuk ekor ekstrem gunakan eksak.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai gerbang keputusan pada Bab 10 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi binomial pada soal kartu $n=5$ dari $N=52$ ($f=9{,}6\%$) saat soal menuntut presisi eksak.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan arah bias aproksimasi binomial</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui mengapa binomial selalu melebih-lebihkan peluang ekor dan varian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arah bias ketika hipergeometrik diganti binomial.</p>
  <h4>Poin bahasan</h4><p>Nilai tengah sama ($E_H = E_B = np$); penyebaran binomial lebih lebar ($\mathrm{Var}_B \gt \mathrm{Var}_H$); peluang ekor ekstrem binomial lebih besar dari hipergeometrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggantian hipergeometrik dengan binomial mempertahankan ekspektasi $np$ tetapi menaikkan varian sebesar faktor $\frac{N-1}{N-n} \gt 1$ (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih varian: $\mathrm{Var}_B - \mathrm{Var}_H = npq\frac{n-1}{N-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $H(20,6,4)$: $\mathrm{Var}_B = 0{,}8400$ vs $\mathrm{Var}_H = 0{,}7074$, selisih tepat $0{,}84 \times \frac{3}{19} \approx 0{,}1326$. Pada kasus ekstrem $k=4$, $\mathrm{Bin}(4;0{,}3;4)=0{,}0081$ vs $H(20,6,4;4)=0{,}0031$ (binomial lebih dari $2{,}6$ kali lipat!). Latihan: bandingkan $P(X=5)$ untuk $H(20,5,5)$ dan $\mathrm{Bin}(5;0{,}25)$.</p>
  <h4>Batas Cakupan</h4><p>Analisis bias komparatif; tidak membahas batas Chernoff.</p>
  <h4>Keterkaitan</h4><p>Menjadi catatan penting pada audit risiko mutu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira selisih kecil di pusat ($k \approx \mu$) berarti selisih kecil juga di ekor ekstrem.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil perbandingan dalam tabel audit</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan dua kolom agar galat mudah dibaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan evaluasi eksak vs aproksimasi sebelum memutuskan model.</p>
  <h4>Poin bahasan</h4><p>Format tabel $k \mid P_H(k) \mid P_B(k) \mid \Delta k \mid \text{Galat relatif}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan galat absolut dan relatif secara berdampingan mencegah salah tafsir pada peluang kecil (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Delta = P_B(k) - P_H(k)$ dan galat relatif $\Delta / P_H(k) \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $H(20,6,4)$ vs $\mathrm{Bin}(4;0{,}3)$ pada $k=4$: $P_H = 0{,}0031$, $P_B = 0{,}0081$, $\Delta = +0{,}0050$ (terlihat kecil secara absolut, namun galat relatif $+161\%$). Latihan: susun baris perbandingan untuk $k=0$ dan $k=1$.</p>
  <h4>Batas Cakupan</h4><p>Tabel terbatas pada contoh diskrit terukur.</p>
  <h4>Keterkaitan</h4><p>Menjadi template lampiran Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa galat absolut dan mengabaikan galat relatif pada peluang ekor.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: eksak vs hampiran</h3></summary>
  <p><strong>Catatan:</strong> Melatih keputusan cepat antara eksak hipergeometrik dan hampiran binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode hitung paling tepat sesuai ukuran populasi dan toleransi galat.</p>
  <h4>Poin bahasan</h4><p>Lima skenario industri dengan rasio $n/N$ dari $0{,}2\%$ sampai $40\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $N$ kecil atau hasil menyangkut kepatuhan hukum/ekor ekstrem, distribusi eksak hipergeometrik wajib diutamakan (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek tiga syarat: $n/N \le 0{,}05$, tidak di ekor ekstrem, dan tujuan berupa taksiran awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Lot 10.000 baut uji 20 ($f=0{,}2\%$) → hampiran binomial aman. Kotak 15 vaksin uji 3 ($f=20\%$) → hipergeometrik eksak wajib. Latihan: putuskan untuk lot 200 botol uji 12.</p>
  <h4>Batas Cakupan</h4><p>Hanya keputusan binomial vs hipergeometrik; tidak membahas Poisson.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian langsung dari Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih binomial hanya karena rumusnya terasa lebih pendek meskipun $n/N=30\%$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameter ketika N menuju tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Mengecek konsistensi numerik limit $H(N, pN, n) \to \mathrm{Bin}(n, p)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan lewat angka bagaimana $H$ mendekati $\mathrm{Bin}$ saat $N$ naik.</p>
  <h4>Poin bahasan</h4><p>Jaga $p=K/N$ dan $n$ tetap; amati perubahan $P(X=k)$ dan $\mathrm{FPC}$ untuk $N=20, 50, 100, 1000$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada limit $N \to \infty$ dengan $K/N = p$, rasio $(K-i)/(N-i) \to p$ untuk setiap $i$ berhingga, menghasilkan konvergensi PMF hipergeometrik ke binomial (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan faktor perkalian berurutan $\frac{K}{N}\cdot\frac{K-1}{N-1}$ dengan $p^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $p=0{,}20$: peluang 2 sukses berturut-turut adalah $0{,}20\times 0{,}20 = 0{,}0400$ (binomial). Tanpa pengembalian: $N=20 \to (4/20)(3/19)\approx 0{,}0316$; $N=100 \to (20/100)(19/99)\approx 0{,}0384$; $N=1000 \to (200/1000)(199/999)\approx 0{,}0398$. Latihan: hitung untuk $N=50$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan intuitif limit diskrit tanpa teorema kekonvergenan ukuran.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian hipergeometrik sebelum masuk ke multinomial Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengubah $n$ ikut membesar bersama $N$ saat mengecek limit binomial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sebaran multinomial</h2></summary>

<p><strong>Catatan:</strong> Memperluas binomial dari dua kategori menjadi $k \ge 3$ kategori saling lepas dengan banyak percobaan tetap $n$.</p>

  <details>
  <summary><h3>A. Banyak kategori hasil</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan vektor cacah $(X_1, \dots, X_k)$ pada $n$ percobaan independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis struktur eksperimen multinomial dan mengaitkannya dengan ruang sampel berkategori.</p>
  <h4>Poin bahasan</h4><p>Percobaan independen berulang sebanyak $n$; tiap percobaan tepat jatuh ke satu dari $k$ kategori saling lepas dengan peluang $p_1, \dots, p_k$, $\sum p_j = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor acak $\mathbf{X}=(X_1,\dots,X_k) \sim \mathrm{Mult}(n; p_1,\dots,p_k)$ memiliki PMF bersama $P(X_1=x_1,\dots,X_k=x_k) = \frac{n!}{x_1!\cdots x_k!} p_1^{x_1}\cdots p_k^{x_k}$ dengan $\sum x_j = n$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $\sum p_j = 1$; (2) pastikan $\sum x_j = n$; (3) hitung koefisien multinomial $\frac{n!}{x_1!\cdots x_k!}$; (4) kalikan $\prod p_j^{x_j}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 3 kategori ($p=(0{,}5; 0{,}3; 0{,}2)$), $n=6$, hitung $P(3,2,1) = \frac{6!}{3!2!1!}(0{,}5)^3(0{,}3)^2(0{,}2)^1 = 60 \times 0{,}125 \times 0{,}09 \times 0{,}2 = 0{,}1350$. Latihan: hitung $P(2,2,2)$ untuk parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $n$ percobaan independen (atau populasi sangat besar); tidak membahas Dirichlet-multinomial.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung dari Binomial Buku 09 dan konsep distribusi bersama Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat bahwa seluruh kategori harus saling lepas dan lengkap ($\sum p_j = 1$).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus: inspeksi mutu tiga kelas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan PMF multinomial pada klasifikasi barang menjadi baik, cacat ringan, dan cacat berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang kombinasi cacah tertentu pada sampel kontrol mutu $n=10$.</p>
  <h4>Poin bahasan</h4><p>Proporsi produksi: baik ($0{,}70$), cacat ringan ($0{,}20$), cacat berat ($0{,}10$); hitung $P(7,2,1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien multinomial $\binom{n}{x_1,\dots,x_k} = \frac{n!}{x_1!\cdots x_k!}$ mencacah banyak urutan berbeda yang menghasilkan vektor cacah $(x_1,\dots,x_k)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pembatalan faktorial: $\frac{10!}{7!2!1!} = \frac{10\times 9\times 8}{2} = 360$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mathrm{Mult}(10; 0{,}7; 0{,}2; 0{,}1)$: $P(7,2,1) = 360 \times (0{,}7)^7(0{,}2)^2(0{,}1)^1 = 360 \times 0{,}0823543 \times 0{,}04 \times 0{,}1 \approx 0{,}1186$. Latihan: hitung peluang $P(8,2,0)$.</p>
  <h4>Batas Cakupan</h4><p>Satu titik hasil dan kejadian sederhana; uji kecocokan chi-kuadrat berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input untuk momen dan kovariansi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menulis $0! = 0$ alih-alih $0! = 1$ sehingga terjadi pembagian dengan nol.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan marginal binomial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap komponen tunggal $X_j$ berdistribusi binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan kategori selain $j$ menjadi 'bukan $j$' untuk mendapatkan marginal $X_j \sim \mathrm{Bin}(n, p_j)$.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan (lumping) kategori; $X_j \sim \mathrm{Bin}(n, p_j)$ dan $X_i + X_j \sim \mathrm{Bin}(n, p_i + p_j)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat penggabungan multinomial menyatakan setiap subset kategori yang digabung tetap menghasilkan sebaran multinomial berdimensi lebih rendah, dengan marginal $X_j \sim \mathrm{Bin}(n, p_j)$ (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa $X_1$, gabungkan kategori $2,\dots,k$ dengan peluang $1 - p_1$ lalu terapkan rumus binomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Mult}(10; 0{,}7; 0{,}2; 0{,}1)$, peluang tepat 1 cacat berat ($X_3=1$) adalah $\mathrm{Bin}(10;0{,}1;1) = 10(0{,}1)(0{,}9)^9 \approx 0{,}3874$. Latihan: hitung peluang gabungan cacat $P(X_2+X_3=2)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya marginalisasi linier; bersyarat antar-kategori dijelaskan singkat di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 08 Bab 3 (marjinal) ke vektor multinomial.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan tiga peluang marginal binomial untuk menghitung $P(X_1=x_1, X_2=x_2, X_3=x_3)$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan ketidakbebasan antar-kategori</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa komponen $(X_1, \dots, X_k)$ tidak pernah saling bebas bila $n \ge 1$ dan $p_j \in (0,1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan contoh angka nyata bahwa $P(X_1=n, X_2=n) = 0 
e P(X_1=n)P(X_2=n)$.</p>
  <h4>Poin bahasan</h4><p>Kendala deterministik $\sum_{j=1}^k X_j = n$; efek 'rebutan kuota' antar-kategori.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena jumlah $\sum_{j=1}^k X_j = n$ tetap, peristiwa $\{X_i = n\}$ dan $\{X_j = n\}$ ($i \ne j$) saling lepas sehingga tidak saling bebas (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $P(X_1=n, X_2=n)$ (selalu $0$) dengan $p_1^n p_2^n$ (positif).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Mult}(6;0{,}5;0{,}3;0{,}2)$: $P(X_1=6, X_2=6)=0$, tetapi $P(X_1=6)P(X_2=6) = (0{,}5)^6(0{,}3)^6 \approx 1{,}14\times 10^{-5} \gt 0$. Terbukti tidak bebas! Latihan: tunjukkan ketidakbebasan pada $(X_1=5, X_2=2)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian konseptual; besar kovariansi negatif dihitung pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan langsung mengapa $\mathrm{Cov}(X_i, X_j) \lt 0$ di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa karena tiap percobaan independen, maka total cacah per kategori juga independen.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameter dan penjumlahan kategori</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keutuhan partisi kategori termasuk kategori 'lain-lain'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada hasil eksperimen yang tercecer di luar daftar kategori.</p>
  <h4>Poin bahasan</h4><p>Verifikasi $\sum p_j = 1$; penutupan kategori sisa dengan $p_k = 1 - \sum_{j=1}^{k-1} p_j$; syarat $n \ge \sum_{j=1}^{k-1} x_j$.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi ruang sampel wajib bersifat saling lepas dan lengkap (mutually exclusive and collectively exhaustive) agar $\sum_{\mathbf{x}} P(\mathbf{X}=\mathbf{x}) = (p_1+\cdots+p_k)^n = 1$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek $\sum p_j = 1$ sebelum menghitung; bila hanya diberikan 2 dari 3 kategori, tetapkan $p_3 = 1 - p_1 - p_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Survei mencatat 45% produk A dan 35% produk B; otomatis kategori 'lainnya' wajib dibuat dengan $p_3 = 1 - 0{,}80 = 0{,}20$. Latihan: tentukan $x_3$ dan $p_3$ bila $n=12, x_1=5, x_2=4, p_1=0{,}4, p_2=0{,}35$.</p>
  <h4>Batas Cakupan</h4><p>Hanya verifikasi konsistensi parameter tetap.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan umum Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\mathrm{Mult}(n; p_1, p_2)$ tanpa kategori pelengkap saat $p_1+p_2 \lt 1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Harapan dan kovariansi multinomial</h2></summary>

<p><strong>Catatan:</strong> Menghitung mean, varian, kovariansi negatif, dan korelasi antar-pasangan kategori pada distribusi multinomial.</p>

  <details>
  <summary><h3>A. Contoh kasus: harapan dan varian tiap kategori</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $E[X_j]$ dan $\mathrm{Var}(X_j)$ langsung dari sifat marginal binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun vektor harapan dan vektor varian dari $\mathrm{Mult}(n; p_1, \dots, p_k)$.</p>
  <h4>Poin bahasan</h4><p>Gunakan $X_j \sim \mathrm{Bin}(n, p_j) \implies E[X_j] = np_j$ dan $\mathrm{Var}(X_j) = np_j(1-p_j)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\mathbf{X} \sim \mathrm{Mult}(n; p_1,\dots,p_k)$, $E[X_j] = np_j$ dan $\mathrm{Var}(X_j) = np_j(1-p_j)$ untuk setiap $j=1,\dots,k$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung untuk setiap kategori secara terpisah; periksa $\sum_{j=1}^k E[X_j] = n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Mult}(10; 0{,}7; 0{,}2; 0{,}1)$: $E[X]=(7; 2; 1)$ (jumlah $=10$); $\mathrm{Var}(X) = (10\cdot 0{,}7\cdot 0{,}3;\, 10\cdot 0{,}2\cdot 0{,}8;\, 10\cdot 0{,}1\cdot 0{,}9) = (2{,}1;\, 1{,}6;\, 0{,}9)$. Latihan: hitung $E$ dan $\mathrm{Var}$ untuk $\mathrm{Mult}(6; 0{,}5; 0{,}3; 0{,}2)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya momen pertama dan kedua tiap komponen; kovariansi silang di subbab B.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan marginal Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\sum \mathrm{Var}(X_j)$ harus sama dengan $\mathrm{Var}(n) = 0$ (padahal ada suku kovariansi negatif!).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil kovariansi negatif</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menghitung $\mathrm{Cov}(X_i, X_j) = -n p_i p_j$ untuk $i 
e j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keseimbangan matriks kovariansi sehingga $\mathrm{Var}(\sum X_j) = 0$.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari $\mathrm{Var}(X_i+X_j) = \mathrm{Var}(X_i)+\mathrm{Var}(X_j)+2\mathrm{Cov}(X_i,X_j)$ dengan $X_i+X_j \sim \mathrm{Bin}(n, p_i+p_j)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap pasangan kategori berbeda ($i \ne j$), $\mathrm{Cov}(X_i, X_j) = -n p_i p_j \lt 0$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\mathrm{Cov}(X_i, X_j) = -n p_i p_j$; uji jumlah seluruh elemen matriks kovariansi wajib sama dengan $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Mult}(10; 0{,}7; 0{,}2; 0{,}1)$: $\mathrm{Cov}(X_1,X_2)=-1{,}4$; $\mathrm{Cov}(X_1,X_3)=-0{,}7$; $\mathrm{Cov}(X_2,X_3)=-0{,}2$. Cek total matriks: $(2{,}1+1{,}6+0{,}9) + 2(-1{,}4-0{,}7-0{,}2) = 4{,}6 - 4{,}6 = 0$. Eksak! Latihan: uji identitas yang sama pada $\mathrm{Mult}(6; 0{,}5; 0{,}3; 0{,}2)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya pasangan dua kategori ($k$ bebas); tanpa dekomposisi spektral matriks kovariansi.</p>
  <h4>Keterkaitan</h4><p>Memakai rumus varian jumlah dua peubah dari Buku 08 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif pada $-np_ip_j$ atau lupa mengalikan faktor $2$ saat menjumlahkan pasangan tak berurut.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan korelasi multinomial bebas dari n</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa korelasi $\rho(X_i, X_j)$ hanya bergantung pada $p_i$ dan $p_j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien korelasi Pearson antar-dua kategori dan menafsirkan kasus $k=2$.</p>
  <h4>Poin bahasan</h4><p>Rumus $\rho(X_i, X_j) = -\sqrt{\frac{p_i p_j}{(1-p_i)(1-p_j)}}$; untuk $k=2$ ($p_2=1-p_1$), $\rho = -1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien korelasi antar-kategori multinomial tidak bergantung pada ukuran sampel $n$ karena faktor $n$ saling meniadakan (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi $\mathrm{Cov}(X_i,X_j) = -np_ip_j$ dengan $\sqrt{np_i(1-p_i)\cdot np_j(1-p_j)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Mult}(6; 0{,}5; 0{,}3; 0{,}2)$: $\mathrm{Cov}(X_1,X_2) = -0{,}9$, $\mathrm{SD}(X_1)=\sqrt{1{,}5}$, $\mathrm{SD}(X_2)=\sqrt{1{,}26}$, sehingga $\rho(X_1,X_2) = -\sqrt{\frac{0{,}5\times 0{,}3}{0{,}5\times 0{,}7}} = -\sqrt{3/7} \approx -0{,}6547$. Latihan: hitung $\rho(X_1,X_3)$.</p>
  <h4>Batas Cakupan</h4><p>Korelasi linier Pearson; tidak membahas korelasi rank Spearman.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 08 Bab 9 (korelasi teoretis) ke model multivariat.</p>
  <h4>Kesalahan umum</h4><p>Menyangka menaikkan $n$ akan melemahkan korelasi negatif antar-kategori multinomial.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam matriks kovariansi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks kovariansi $\Sigma$ berukuran $k \times k$ secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis seluruh varian di diagonal dan kovariansi di luar diagonal serta mengecek jumlah baris.</p>
  <h4>Poin bahasan</h4><p>Simetri $\Sigma_{ij}=\Sigma_{ji}$; jumlah setiap baris matriks $\Sigma$ wajib tepat bernilai $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah setiap baris matriks kovariansi multinomial sama dengan nol karena $\mathrm{Cov}(X_i, \sum_{j=1}^k X_j) = \mathrm{Cov}(X_i, n) = 0$ (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi diagonal $\Sigma_{jj}=np_j(1-p_j)$ dan luar diagonal $\Sigma_{ij}=-np_ip_j$; jumlahkan tiap baris untuk cek nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Mult}(10;0{,}7;0{,}2;0{,}1)$, baris 1: $2{,}1 + (-1{,}4) + (-0{,}7) = 0$; baris 2: $-1{,}4 + 1{,}6 + (-0{,}2) = 0$; baris 3: $-0{,}7 + (-0{,}2) + 0{,}9 = 0$. Latihan: susun matriks $3\times 3$ untuk $\mathrm{Mult}(6;0{,}5;0{,}3;0{,}2)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus matriks kecil $k=3$ atau $4$; kasus berdimensi tinggi ditangani komputasi matriks.</p>
  <h4>Keterkaitan</h4><p>Membantu pengecekan bebas salah hitung pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai $p_1$ dan $p_2$ saat mengisi posisi luar diagonal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: varian selisih dua kategori</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\mathrm{Var}(X_i - X_j)$ dengan memasukkan suku $-2\mathrm{Cov}(X_i,X_j)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa selisih dua kategori memiliki varian lebih besar daripada jumlah varian masing-masing.</p>
  <h4>Poin bahasan</h4><p>$\mathrm{Var}(X_i - X_j) = n(p_i + p_j) - n(p_i - p_j)^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\mathrm{Cov}(X_i,X_j) \lt 0$, variansi selisih $X_i - X_j$ bertambah sebesar $+2np_ip_j$ di atas $\mathrm{Var}(X_i)+\mathrm{Var}(X_j)$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\mathrm{Var}(X_i) + \mathrm{Var}(X_j) + 2np_ip_j$ dan periksa terhadap $n(p_i+p_j) - n(p_i-p_j)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{Mult}(10; 0{,}7; 0{,}2; 0{,}1)$: $\mathrm{Var}(X_1 - X_2) = 2{,}1 + 1{,}6 + 2(1{,}4) = 6{,}5$. Cek rumus ringkas: $10(0{,}9) - 10(0{,}5)^2 = 9 - 2{,}5 = 6{,}5$. Eksak! Latihan: hitung $\mathrm{Var}(X_2 - X_3)$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kombinasi linier dua kategori; tidak membahas uji beda proporsi inferensial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 ke analisis ketidakpastian selisih kategori pada Bab 14 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mathrm{Var}(X_1 - X_2) = \mathrm{Var}(X_1) - \mathrm{Var}(X_2)$ atau mengabaikan kovariansi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sebaran binomial negatif</h2></summary>

<p><strong>Catatan:</strong> Memodelkan waktu tunggu hingga tepat $r$ keberhasilan tercapai dalam barisan percobaan Bernoulli independen, termasuk ketegasan dua konvensi notasi.</p>

  <details>
  <summary><h3>A. Menunggu sejumlah keberhasilan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konvensi total percobaan $T$ vs total kegagalan $Y = T - r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan PMF binomial negatif dari syarat bahwa percobaan terakhir wajib sukses.</p>
  <h4>Poin bahasan</h4><p>Untuk $T=t$ ($t \ge r$): harus ada tepat $r-1$ sukses dalam $t-1$ percobaan pertama, lalu sukses pada percobaan ke-$t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada konvensi total percobaan $T \sim \mathrm{NB}_T(r, p)$, PMF bernilai $P(T=t) = \binom{t-1}{r-1} p^r (1-p)^{t-r}$ untuk $t = r, r+1, \dots$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan konvensi di awal ($T$ = total percobaan atau $Y=T-r$ = total gagal); pastikan indeks binomial adalah $\binom{t-1}{r-1}$ bukan $\binom{t}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r=3, p=0{,}4$: $P(T=3)=(0{,}4)^3=0{,}0640$; $P(T=4)=\binom{3}{2}(0{,}4)^3(0{,}6)=0{,}1152$; $P(T=5)=\binom{4}{2}(0{,}4)^3(0{,}6)^2=0{,}1382$; $P(T=6)=\binom{5}{2}(0{,}4)^3(0{,}6)^3=0{,}1382$. Latihan: hitung $P(T=7)$.</p>
  <h4>Batas Cakupan</h4><p>Dua konvensi dijelaskan berdampingan; parameterisasi $(r, p)$ kontinu/Gamma-Poisson berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung dari Geometrik Buku 09/10 ($r=1$).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\binom{t}{r}p^r(1-p)^{t-r}$ sehingga membolehkan sukses ke-$r$ terjadi sebelum percobaan terakhir.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus: target penjualan sales</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan binomial negatif pada skenario nyata mencapai kuota penjualan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang mencapai penjualan ke-4 tepat pada panggilan ke-10.</p>
  <h4>Poin bahasan</h4><p>Peluang sukses tiap panggilan independen $p=0{,}25$; target $r=4$; hitung $P(T=10)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam konvensi jumlah kegagalan $Y = T - r$, $P(Y=y) = \binom{y+r-1}{y} p^r (1-p)^y$ untuk $y=0,1,2,\dots$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $t=10, r=4, p=0{,}25$: hitung $\binom{9}{3} = 84$, lalu kalikan $(0{,}25)^4 (0{,}75)^6$.</p>
  <h4>Contoh &amp; latihan</h4><p>$P(T=10) = P(Y=6) = 84 \times 0{,}00390625 \times 0{,}1779785 \approx 0{,}0584$. Latihan: hitung peluang mencapai penjualan ke-4 tepat pada panggilan ke-4 dan ke-5.</p>
  <h4>Batas Cakupan</h4><p>Asumsi independensi dan $p$ konstan antar-panggilan; tren kelelahan di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memakai rumus konvensi ganda untuk persiapan Bab 8 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memasukkan $y=6$ ke rumus $\binom{t-1}{r-1}$ sehingga koefisien menjadi $\binom{5}{3}$ alih-alih $\binom{9}{3}$.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil lewat hubungan dengan binomial</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi peluang kumulatif $P(T \le t)$ melalui $P(B \ge r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang 'sukses ke-$r$ tercapai paling lambat di percobaan ke-$t$' memakai binomial.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan peristiwa $\{T \le t\} \equiv \{X_t \ge r\}$ dengan $X_t \sim \mathrm{Bin}(t, p)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $t \ge r$, peristiwa sukses ke-$r$ terjadi pada atau sebelum percobaan ke-$t$ tepat ekuivalen dengan terdapat minimal $r$ sukses dalam $t$ percobaan pertama (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah $P(T \le t)$ menjadi $P(X_t \ge r) = \sum_{k=r}^t \binom{t}{k} p^k (1-p)^{t-k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $r=3, p=0{,}4$, cek $P(T \le 5) = 0{,}0640 + 0{,}1152 + 0{,}1382 = 0{,}3174$. Cek binomial $X_5 \sim \mathrm{Bin}(5;0{,}4)$: $P(X_5 \ge 3) = \binom{5}{3}(0{,}4)^3(0{,}6)^2 + \binom{5}{4}(0{,}4)^4(0{,}6) + (0{,}4)^5 = 0{,}2304 + 0{,}0768 + 0{,}01024 = 0{,}31744 \approx 0{,}3174$. Eksak! Latihan: verifikasi $P(T \le 6)$.</p>
  <h4>Batas Cakupan</h4><p>Dualitas diskrit tepat; tidak melibatkan fungsi beta tak lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat cek silang utama pada latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $P(T \le t)$ dengan $P(X_t = r)$ alih-alih $P(X_t \ge r)$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan dua konvensi dalam satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan berdampingan antara konvensi $T$ (percobaan) dan $Y$ (gagal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari ambiguitas konvensi saat membaca literatur berbeda.</p>
  <h4>Poin bahasan</h4><p>Bandingkan dukungan ($t \ge r$ vs $y \ge 0$), PMF, mean ($r/p$ vs $r(1-p)/p$), dan varian (identik: $r(1-p)/p^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi $T$ dan $Y = T - r$ selalu terhubung oleh pergeseran deterministik $-r$, sehingga variannya identik tetapi ekspektasinya bergeser tepat sebesar $r$ (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek konvensi buku rujukan sebelum menyalin rumus $E[\cdot]$; selalu tuliskan $T$ atau $Y$ secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $r=3, p=0{,}4$: $E[T]=7{,}5$ dan $E[Y]=4{,}5$ (selisih tepat $3=r$), sedangkan $\mathrm{Var}(T)=\mathrm{Var}(Y)=11{,}25$. Latihan: konversikan 2 soal dari buku lain ke kedua konvensi.</p>
  <h4>Batas Cakupan</h4><p>Hanya dua konvensi klasik integer $r \ge 1$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 langsung ke Bab 8 dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan rumus mean dari konvensi $Y$ dengan dukungan dari konvensi $T$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: NB vs binomial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan eksperimen berbatas $n$ tetap vs target $r$ tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih binomial atau binomial negatif secara tepat pada soal berbunyi mirip.</p>
  <h4>Poin bahasan</h4><p>Bandingkan 'dari 10 percobaan, tepat 3 sukses' (binomial) vs 'perlu 10 percobaan untuk mencapai sukses ke-3' (binomial negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan kunci antara binomial dan binomial negatif terletak pada apakah yang acak adalah jumlah sukses ($n$ tetap) atau jumlah percobaan ($r$ tetap) (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanya: 'Apakah percobaan berhenti karena jatah $n$ habis, atau karena target $r$ tercapai?'</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang tepat 3 sukses dari 10 lemparan ($p=0{,}4$) adalah $\mathrm{Bin}(10;0{,}4;3) = \binom{10}{3}(0{,}4)^3(0{,}6)^7 \approx 0{,}2150$; sedangkan peluang sukses ke-3 terjadi di lemparan ke-10 adalah $\mathrm{NB}_T(3;0{,}4;10) = \binom{9}{2}(0{,}4)^3(0{,}6)^7 \approx 0{,}0645$ (tepat $3/10$ kali peluang binomial!). Latihan: buktikan rasio $r/t$ ini secara umum.</p>
  <h4>Batas Cakupan</h4><p>Hanya pemilahan binomial vs binomial negatif.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan umum Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus binomial $\binom{10}{3}$ untuk soal 'berhenti saat sukses ke-3 pada lemparan ke-10'.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameter dan kasus batas $p=1$</h3></summary>
  <p><strong>Catatan:</strong> Menguji perilaku binomial negatif saat $p$ mendekati $1$ atau sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan rumus tetap masuk akal di ekstrem parameter.</p>
  <h4>Poin bahasan</h4><p>Jika $p=1$, $P(T=r)=1$ dan $\mathrm{Var}(T)=0$; jika $p \to 0$, $E[T] \to \infty$ dan distribusi melebar tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kasus degenerat $p=1$, seluruh massa peluang terkonsentrasi di $t=r$ (konvensi $T$) atau $y=0$ (konvensi $Y$) (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji substitusi $p=1$ dan $p=0{,}01$ pada $E[T]=r/p$ serta $\mathrm{Var}(T)=r(1-p)/p^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r=3$: saat $p=1$, $E[T]=3, \mathrm{SD}(T)=0$; saat $p=0{,}05$, $E[T]=60, \mathrm{SD}(T)=\sqrt{3(0{,}95)/0{,}0025}\approx 33{,}76$. Latihan: hitung $E[T]$ dan $\mathrm{SD}(T)$ untuk $r=3, p=0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Hanya uji batas intuitif parameter; tidak membahas aproksimasi Poisson pada $r \to \infty, p \to 1$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesiapan parameter sebelum Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan $p=0$ sehingga terjadi pembagian dengan nol pada $E[T]=r/p$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Harapan dan varian binomial negatif</h2></summary>

<p><strong>Catatan:</strong> Menurunkan ekspektasi dan varian binomial negatif lewat penjumlahan $r$ peubah geometrik independen.</p>

  <details>
  <summary><h3>A. Contoh kasus: penjumlahan r waktu tunggu geometrik</h3></summary>
  <p><strong>Catatan:</strong> Memecah $T \sim \mathrm{NB}_T(r, p)$ menjadi $G_1 + G_2 + \dots + G_r$ yang saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $E[T]$ dan $\mathrm{Var}(T)$ secara cepat memakai sifat penjumlahan i.i.d. geometrik.</p>
  <h4>Poin bahasan</h4><p>Setiap $G_i \sim \mathrm{Geom}_T(p)$ menyatakan jumlah percobaan tambahan dari sukses ke-$(i-1)$ hingga sukses ke-$i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $T = \sum_{i=1}^r G_i$ dengan $G_i \stackrel{\text{i.i.d.}}{\sim} \mathrm{Geom}_T(p)$, maka $E[T] = \frac{r}{p}$ dan $\mathrm{Var}(T) = \frac{r(1-p)}{p^2}$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $E[G]=1/p$ dan $\mathrm{Var}(G)=(1-p)/p^2$, lalu kalikan masing-masing dengan $r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{NB}_T(3; 0{,}4)$: $E[G]=2{,}5$, $\mathrm{Var}(G)=0{,}6/0{,}16=3{,}75$; maka $E[T]=3\times 2{,}5=7{,}5$, $\mathrm{Var}(T)=3\times 3{,}75=11{,}25$, dan $\mathrm{SD}(T)\approx 3{,}3541$. Latihan: hitung $E[T], \mathrm{Var}(T), \mathrm{SD}(T)$ untuk $\mathrm{NB}_T(4; 0{,}25)$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan i.i.d. geometrik; tidak memerlukan penurunan fungsi pembangkit momen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat geometrik ke Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathrm{SD}(T) = r \cdot \mathrm{SD}(G)$ alih-alih $\sqrt{r}\cdot \mathrm{SD}(G)$.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil pada konvensi kegagalan Y</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesamaan varian dan pergeseran ekspektasi pada $Y = T - r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $E[Y]$ dan $\mathrm{Var}(Y)$ langsung dari sifat pergeseran linier.</p>
  <h4>Poin bahasan</h4><p>$E[Y] = E[T-r] = r/p - r = r(1-p)/p$; $\mathrm{Var}(Y) = \mathrm{Var}(T-r) = \mathrm{Var}(T) = r(1-p)/p^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Translasi konstan $-r$ menggeser nilai harapan sebesar $-r$ tetapi tidak mengubah varian: $\mathrm{Var}(Y)=\mathrm{Var}(T)=\frac{r(1-p)}{p^2}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek identitas $E[Y] / \mathrm{Var}(Y) = p$ dan $\mathrm{Var}(Y) \gt E[Y]$ untuk semua $0 \lt p \lt 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{NB}_T(3;0{,}4)$: $E[Y]=3(0{,}6)/0{,}4=4{,}5$, $\mathrm{Var}(Y)=11{,}25$; rasio $E[Y]/\mathrm{Var}(Y)=4{,}5/11{,}25=0{,}40=p$. Terbukti overdispersi ($\mathrm{Var}=11{,}25 \gt E=4{,}5$). Latihan: cek rasio yang sama untuk $\mathrm{NB}_Y(4;0{,}25)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya relasi dua momen pertama.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan rumus metode momen pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi varian dengan $r$ saat berpindah dari konvensi $T$ ke $Y$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan overdispersi dibanding Poisson</h3></summary>
  <p><strong>Catatan:</strong> Memaknai mengapa $\mathrm{Var}(Y) \gt E[Y]$ muncul secara alami pada binomial negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rasio dispersi $\mathrm{Var}(Y)/E[Y] = 1/p \gt 1$.</p>
  <h4>Poin bahasan</h4><p>Bandingkan tiga keluarga: Binomial ($\mathrm{Var} \lt E$), Poisson ($\mathrm{Var} = E$), Binomial Negatif $Y$ ($\mathrm{Var} \gt E$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dispersi konvensi kegagalan $Y$ selalu sebesar $\frac{\mathrm{Var}(Y)}{E[Y]} = \frac{1}{p} \gt 1$ untuk $p \in (0,1)$, sehingga menampilkan overdispersi terhadap Poisson (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung indeks dispersi $D = \mathrm{Var}(Y)/E[Y]$; bandingkan dengan $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target $r=4, p=0{,}25$: $E[Y]=12$, $\mathrm{Var}(Y)=48$, sehingga $D = 48/12 = 4{,}0 = 1/0{,}25$. Jauh lebih menyebar dibanding $\mathrm{Poisson}(12)$ yang variannya hanya $12$. Latihan: hitung $D$ saat $p=0{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan indeks dispersi konseptual; regresi binomial negatif tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan diagnostik pemilihan model pada Bab 10 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $D$ memakai $E[T]$ alih-alih $E[Y]$ lalu bingung karena pada $p=0{,}5$ tampak $\mathrm{Var}(T)=E[T]$.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam kartu momen dua konvensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan metrik numerik agar siap dipakai dalam perencanaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan $(E[T], E[Y], \mathrm{Var}, \mathrm{SD}, \mathrm{CV})$ dengan presisi 4 desimal.</p>
  <h4>Poin bahasan</h4><p>Koefisien variasi $\mathrm{CV}(T) = \sqrt{1-p}/\sqrt{r}$ turun seiring membesarnya target $r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien variasi $\mathrm{CV}(T) = \frac{\mathrm{SD}(T)}{E[T]} = \sqrt{\frac{1-p}{r}}$ mengecil sebanding dengan $1/\sqrt{r}$ (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kedua rata-rata, satu varian bersama, SD, dan $\mathrm{CV}(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=0{,}25$: saat $r=1$, $E[T]=4, \mathrm{SD}=\sqrt{12}\approx 3{,}464, \mathrm{CV}\approx 0{,}866$; saat $r=4$, $E[T]=16, \mathrm{SD}=\sqrt{48}\approx 6{,}928, \mathrm{CV}\approx 0{,}433$ (CV tepat setengahnya!). Latihan: buat kartu untuk $r=9, p=0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi variabilitas relatif.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perencanaan kapasitas Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CV sama untuk konvensi $T$ dan $Y$.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameter dari perbandingan mean dan SD</h3></summary>
  <p><strong>Catatan:</strong> Menemukan $(r, p)$ teoretis ketika hanya $E[Y]$ dan $\mathrm{Var}(Y)$ diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan sistem dua persamaan momen untuk $\mathrm{NB}_Y(r, p)$.</p>
  <h4>Poin bahasan</h4><p>Dari $\mu_Y = r(1-p)/p$ dan $\sigma^2 = r(1-p)/p^2$: diperoleh $p = \mu_Y / \sigma^2$ dan $r = \mu_Y^2 / (\sigma^2 - \mu_Y)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode momen membutuhkan syarat $\sigma^2 \gt \mu_Y \gt 0$ agar menghasilkan parameter valid $p \in (0,1)$ dan $r \gt 0$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cek $\sigma^2 \gt \mu_Y$; (2) hitung $p = \mu_Y/\sigma^2$; (3) hitung $r = \mu_Y p / (1-p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui $\mu_Y = 4{,}5$ dan $\sigma^2 = 11{,}25$: $p = 4{,}5/11{,}25 = 0{,}40$; $r = 4{,}5(0{,}40)/0{,}60 = 3$. Tepat kembali ke $\mathrm{NB}_Y(3;0{,}4)$. Latihan: pecahkan untuk $\mu_Y = 12, \sigma^2 = 48$.</p>
  <h4>Batas Cakupan</h4><p>Syarat aljabar momen eksak; estimasi sampel dengan pembulatan $r$ dibahas lebih rinci di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi Bab 19.A–19.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan sistem dengan $\sigma^2 \le \mu_Y$ sehingga muncul $p \ge 1$ atau $r \le 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Hubungan binomial negatif dan geometrik</h2></summary>

<p><strong>Catatan:</strong> Menegaskan posisi geometrik sebagai kasus khusus $r=1$ serta sifat konvolusi penjumlahan dua binomial negatif independen.</p>

  <details>
  <summary><h3>A. Contoh kasus: substitusi r=1</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi seluruh rumus binomial negatif ke geometrik saat $r=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aljabar bahwa $\mathrm{NB}_T(1, p) \equiv \mathrm{Geom}_T(p)$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $r=1$ pada $\binom{t-1}{r-1}p^r(1-p)^{t-r}$ menghasilkan $\binom{t-1}{0}p(1-p)^{t-1} = p(1-p)^{t-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran geometrik adalah kasus khusus $r=1$ dari sebaran binomial negatif dengan PMF $P(T=t) = p(1-p)^{t-1}$ untuk $t=1,2,\dots$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $r=1$ pada PMF, $E[T]$, dan $\mathrm{Var}(T)$, lalu bandingkan dengan tabel distribusi geometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=0{,}25, r=1$: $P(T=4) = (0{,}25)(0{,}75)^3 \approx 0{,}1055$; $E[T]=1/0{,}25=4$; $\mathrm{Var}(T)=0{,}75/0{,}0625=12$. Identik dengan $\mathrm{Geom}_T(0{,}25)$. Latihan: verifikasi reduksi yang sama pada konvensi kegagalan $Y$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada reduksi eksak $r=1$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 09/10 ke Bab 7–8 buku ini.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\binom{t-1}{0}=1$ dan malah menggantinya dengan $t-1$.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil penjumlahan dua NB independen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat penutupan (closure) $\mathrm{NB}(r_1,p) + \mathrm{NB}(r_2,p) = \mathrm{NB}(r_1+r_2, p)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan interpretasi waktu tunggu untuk menjumlahkan dua peubah NB berpeluang sukses $p$ yang sama.</p>
  <h4>Poin bahasan</h4><p>Menunggu $r_1$ sukses lalu melanjutkan menunggu $r_2$ sukses tambahan setara menunggu $r_1+r_2$ sukses total.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $T_1 \sim \mathrm{NB}_T(r_1,p)$ dan $T_2 \sim \mathrm{NB}_T(r_2,p)$ saling bebas dengan $p$ identik, maka $T_1+T_2 \sim \mathrm{NB}_T(r_1+r_2, p)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dua syarat mutlak: (1) saling bebas; (2) parameter $p$ sama persis. Jika terpenuhi, jumlahkan $r_1+r_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tim A menunggu 2 sukses ($p=0{,}4$) dan Tim B menunggu 3 sukses ($p=0{,}4$) secara independen; total percobaan $T_1+T_2 \sim \mathrm{NB}_T(5; 0{,}4)$ dengan $E=12{,}5$ dan $\mathrm{Var}=18{,}75$. Latihan: hitung $E$ dan $\mathrm{Var}$ untuk $r_1=1, r_2=3, p=0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Khusus parameter $p$ sama; jumlah NB dengan $p_1 
e p_2$ tidak lagi berdistribusi NB.</p>
  <h4>Keterkaitan</h4><p>Serupa sifat penutupan binomial dengan $p$ sama di Buku 09.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $\mathrm{NB}(2; 0{,}3) + \mathrm{NB}(3; 0{,}5)$ menjadi $\mathrm{NB}(5; 0{,}4)$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan hilangnya sifat tanpa ingatan untuk r>1</h3></summary>
  <p><strong>Catatan:</strong> Menguji mengapa sifat tanpa ingatan hanya dimiliki geometrik ($r=1$), bukan $r \ge 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bersyarat $P(T \gt s+t \mid T \gt s)$ vs $P(T \gt t)$ untuk $r=2$.</p>
  <h4>Poin bahasan</h4><p>Untuk $r=2$, kondisi $\{T \gt s\}$ bisa berarti 'belum ada sukses' atau 'sudah punya 1 sukses', sehingga progres masa lalu memengaruhi sisa tunggu.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat tanpa ingatan (memorylessness) $P(T \gt s+t \mid T \gt s) = P(T \gt t)$ hanya berlaku pada kasus $r=1$ (geometrik) di antara keluarga binomial negatif (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $P(T \gt 2 \mid T \gt 1)$ dengan $P(T \gt 1)$ pada $\mathrm{NB}_T(2, p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\mathrm{NB}_T(2; 0{,}5)$: $P(T \gt 1)=1$, sehingga $P(T \gt 2 \mid T \gt 1)=P(T \gt 2)=1 - P(T=2)=1 - 0{,}25 = 0{,}75$. Padahal $P(T \gt 1)=1{,}00 \ne 0{,}75$. Terbukti tidak tanpa ingatan! Latihan: ulangi uji pada $\mathrm{NB}_T(2; 0{,}4)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian counterexample diskrit; tidak membahas hazard rate kontinu.</p>
  <h4>Keterkaitan</h4><p>Menghindari perancuan dengan eksponensial Buku 12 Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sebaran waktu tunggu pasti memiliki sifat tanpa ingatan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam tabel hubungan antar-keluarga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jalur transformasi Geometrik → Binomial Negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan $r=1$ vs $r \ge 2$ pada lima aspek utama.</p>
  <h4>Poin bahasan</h4><p>Lima aspek: PMF, nilai harapan, varian, sifat tanpa ingatan, dan bentuk distribusi (menurun monoton vs unimodal).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $r \ge 2$, PMF binomial negatif umumnya naik lalu turun (unimodal), berbeda dari geometrik ($r=1$) yang selalu menurun monoton (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek modus $\mathrm{NB}_T(r,p)$: $t^* = r + \lfloor \frac{(r-1)(1-p)}{p} \rfloor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\mathrm{NB}_T(3; 0{,}4)$: $t^* = 3 + \lfloor \frac{2\times 0{,}6}{0{,}4} \rfloor = 3 + 3 = 6$ (dua puncak kembar di $t=5$ dan $t=6$ karena $(r-1)(1-p)/p = 3$ bilangan bulat: $P(5)=P(6)=0{,}1382$!). Latihan: cari modus $\mathrm{NB}_T(4;0{,}25)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perbandingan struktural diskrit.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan ringkasan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa pada $r=3$, nilai $t=3$ selalu merupakan modus tertinggi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: waktu tunggu bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan dekomposisi geometrik pada proses dua tahap yang saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sistem berurutan dengan peluang sukses berbeda vs sama.</p>
  <h4>Poin bahasan</h4><p>Bandingkan dua tahap dengan $p_1=p_2=0{,}4$ (menjadi $\mathrm{NB}_T(2;0{,}4)$) vs $p_1=0{,}4, p_2=0{,}2$ (bukan NB, tetapi $E$ dan $\mathrm{Var}$ tetap dijumlahkan!).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearitas harapan dan aditivitas varian untuk peubah bebas tetap berlaku walau $p_1 \ne p_2$, meski PMF gabungan tidak lagi berbentuk binomial negatif (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $p_1 \ne p_2$, hitung $E[T_1+T_2] = 1/p_1 + 1/p_2$ dan $\mathrm{Var}(T_1+T_2) = (1-p_1)/p_1^2 + (1-p_2)/p_2^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tahap 1 ($p_1=0{,}4$) + Tahap 2 ($p_2=0{,}2$): $E = 2{,}5 + 5 = 7{,}5$; $\mathrm{Var} = 3{,}75 + 20 = 23{,}75$. Beda dengan $\mathrm{NB}_T(2; 0{,}3)$ yang memiliki $E \approx 6{,}67$ dan $\mathrm{Var} \approx 15{,}56$. Latihan: hitung $E$ dan $\mathrm{Var}$ untuk 3 tahap $(0{,}5; 0{,}4; 0{,}2)$.</p>
  <h4>Batas Cakupan</h4><p>Dua sampai tiga tahap diskrit sederhana; tanpa rantai Markov.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan batas validitas sifat penutupan subbab B.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan $p_1$ dan $p_2$ lalu memakai rumus binomial negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Memilih keluarga yang tepat</h2></summary>

<p><strong>Catatan:</strong> Merangkum pohon keputusan praktis untuk membedakan hipergeometrik, multinomial, binomial negatif, binomial, dan geometrik.</p>

  <details>
  <summary><h3>A. Contoh pembanding lima skenario mirip</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan lima pertanyaan dengan angka $p$ dan $n$ hampir serupa tetapi model berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih secara tepat satu dari lima keluarga diskrit tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>Gunakan tiga pertanyaan penentu: (1) berapa kategori? (2) apakah $n$ tetap atau menunggu $r$ sukses? (3) dengan atau tanpa pengembalian?</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan klasifikasi model menjamin konsistensi antara narasi fisik eksperimen dan rumus PMF yang digunakan (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kategori $k \ge 3$ → Multinomial. Jika $k=2$ dan menunggu $r$ sukses → Geometrik ($r=1$) / Binomial Negatif ($r \ge 2$). Jika $k=2$ dan $n$ tetap → Hipergeometrik (tanpa pengembalian, $N$ kecil) / Binomial (dengan pengembalian atau $n/N \le 0{,}05$).</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario sama (lot baut, $20\%$ cacat): (1) ambil 5 tanpa kembali dari 20 → $H(20,4,5)$; (2) ambil 5 dengan kembali → $\mathrm{Bin}(5;0{,}2)$; (3) pilah 5 ke baik/ringan/berat → $\mathrm{Mult}$; (4) cari cacat pertama → $\mathrm{Geom}(0{,}2)$; (5) cari cacat ke-3 → $\mathrm{NB}(3;0{,}2)$. Latihan: petakan 3 skenario layanan pelanggan.</p>
  <h4>Batas Cakupan</h4><p>Mencakup 5 keluarga diskrit utama; Poisson sudah dituntaskan pada Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari teori (Bab 1–9) ke tabel &amp; latihan (Bab 11–18).</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari kata kunci 'cacat' tanpa membaca apakah sampel diambil dengan atau tanpa pengembalian.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil dengan aturan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menguji kembali jawaban pohon keputusan lewat tiga tanda bahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi salah pilih model sebelum menghabiskan waktu menghitung.</p>
  <h4>Poin bahasan</h4><p>Tanda bahaya: nilai $k \gt n$ pada binomial, nilai $t \lt r$ pada NB, atau kategori tidak saling lepas pada multinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan dukungan dan sifat korelasi (negatif pada multinomial/hipergeometrik, nol pada percobaan independen) adalah uji konsistensi wajib (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: 'Apakah mungkin hasil melebihi $n$?' 'Apakah hasil saling meniadakan?' 'Apakah bisa berhenti lebih awal?'</p>
  <h4>Contoh &amp; latihan</h4><p>Bila soal menanyakan 'berapa peluang proses selesai di hari ke-12 setelah 4 pesanan masuk', $t=12$ bisa lebih besar dari angka berhingga mana pun → pasti NB, bukan binomial. Latihan: temukan tanda bahaya pada 3 jawaban salah.</p>
  <h4>Batas Cakupan</h4><p>Audit pemilihan model secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Mencegah tiga kesalahan klasik Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menilai model hanya dari apakah rumus dapat dihitung dengan kalkulator.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kriteria pembeda antar-pasangan mirip</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pembeda cepat untuk tiga pasangan paling sering tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan Hipergeometrik vs Binomial, NB vs Binomial, dan Multinomial vs Binomial.</p>
  <h4>Poin bahasan</h4><p>Tiga baris pasangan; satu kalimat kunci pembeda + satu rumus pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontras berpasangan (minimal pair) mempercepat identifikasi struktur stokastik dalam soal cerita kompleks (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hipergeometrik vs Bin: ada/tidaknya FPC $\frac{N-n}{N-1}$. NB vs Bin: $r$ tetap vs $n$ tetap. Mult vs Bin: $k \ge 3$ vs $k=2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kontras: 'pilih 10 responden dari 25 karyawan' → FPC $= 15/24 = 0{,}625$ (wajib Hipergeometrik). 'Survei 10 pengunjung dari kota besar' → FPC $\approx 1$ (Binomial sah). Latihan: buat 1 pasang minimal untuk NB vs Geom.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konseptual tanpa perhitungan panjang.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kolom perbandingan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua soal yang menyebut kata 'sampel' pasti binomial.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam lembar keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan keputusan model beserta alasan dan asumsi cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat catatan keputusan model yang ringkas dan dapat diaudit ulang.</p>
  <h4>Poin bahasan</h4><p>Format 4 butir: keluarga, parameter, dukungan, dan asumsi yang harus diverifikasi di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pemodelan wajib mencantumkan asumsi penyederhanaan (misal independensi atau $p$ konstan) agar pembaca memahami batas berlakunya hasil (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 1 baris per butir sebelum memulai perhitungan numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh lembar untuk antrean verifikasi dokumen: 'Keluarga: $\mathrm{NB}_T(3;0{,}4)$; Dukungan: $t \ge 3$; Asumsi: peluang lolos antar-berkas independen dan homogen.' Latihan: tulis lembar serupa untuk uji petik kartu.</p>
  <h4>Batas Cakupan</h4><p>Format dokumentasi teks sederhana.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada laporan kasus Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka akhir tanpa mencantumkan asumsi $p$ konstan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: soal ambigu</h3></summary>
  <p><strong>Catatan:</strong> Menangani soal cerita yang belum menyebutkan apakah ada pengembalian atau ukuran populasi $N$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pertanyaan klarifikasi yang tepat sebelum menghitung.</p>
  <h4>Poin bahasan</h4><p>Dua kasus ambigu: (1) lot 'besar' tanpa angka $N$; (2) label 'gagal/lulus' yang masih bisa dipecah dua tingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika informasi krusial seperti ukuran populasi $N$ tidak diketahui, nyatakan asumsi hampiran (misal $n/N \le 0{,}05$) secara eksplisit (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi informasi yang hilang, nyatakan asumsi paling masuk akal, dan tandai sensitivitas bila asumsi gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila soal menyebut 'sebuah gudang menyimpan ribuan lampu dengan 5% rusak, periksa 8 lampu' tanpa menyebut $N$ pasti, sah memakai $\mathrm{Bin}(8;0{,}05)$ dengan catatan $n/N \ll 0{,}05$. Latihan: tulis catatan asumsi untuk soal survei 50 pelanggan.</p>
  <h4>Batas Cakupan</h4><p>Analisis asumsi pemodelan dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 ke praktik dunia nyata Bab 16–18.</p>
  <h4>Kesalahan umum</h4><p>Menebak angka $N$ sembarangan tanpa menjelaskan mengapa angka tersebut dipilih.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameter ketika berganti model</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konversi parameter benar saat menyederhanakan satu keluarga ke keluarga lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari salah konversi saat mereduksi $H \to \mathrm{Bin}$, $\mathrm{Mult} \to \mathrm{Bin}$, atau $\mathrm{NB} \to \mathrm{Geom}$.</p>
  <h4>Poin bahasan</h4><p>Tiga aturan pemetaan parameter: $p = K/N$ ($H \to \mathrm{Bin}$); $p = p_j$ ($\mathrm{Mult} \to \mathrm{Bin}$); $r = 1$ ($\mathrm{NB} \to \mathrm{Geom}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi parameter yang tepat menjaga konsistensi nilai harapan $E[X]$ di antara model asal dan model penyederhanaan (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi $E[\text{model asal}] = E[\text{model reduksi}]$ setelah memetakan parameter.</p>
  <h4>Contoh &amp; latihan</h4><p>$H(100,20,5)$ → $\mathrm{Bin}(5; 0{,}20)$: keduanya $E=1{,}00$. $\mathrm{Mult}(10;0{,}7;0{,}2;0{,}1)$ → $X_2 \sim \mathrm{Bin}(10;0{,}20)$: keduanya $E=2{,}00$. $\mathrm{NB}_T(1;0{,}25)$ → $\mathrm{Geom}_T(0{,}25)$: keduanya $E=4{,}00$. Latihan: uji reduksi $H(200,40,10)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya reduksi antar-lima keluarga diskrit buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bagian Teori sebelum Tabel Referensi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $(N, K, n)$ pada hipergeometrik dengan $(K, n/N)$ pada binomial.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel keluarga lanjutan</h2></summary>

<p><strong>Catatan:</strong> Menyusun tabel referensi ringkas berdampingan bagi hipergeometrik, multinomial, dan binomial negatif (beserta acuan binomial dan geometrik).</p>

  <details>
  <summary><h3>A. Kolom sebaran dan notasi baku</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan nama keluarga dan notasi parameter agar tidak membingungkan antar-bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan daftar baris tabel utama beserta simbol peubah acak masing-masing.</p>
  <h4>Poin bahasan</h4><p>Lima baris: $H(N,K,n)$, $\mathrm{Bin}(n,p)$, $\mathrm{Mult}(n;p_1,\dots,p_k)$, $\mathrm{NB}_T(r,p)$ (serta $\mathrm{NB}_Y$), dan $\mathrm{Geom}_T(p)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel referensi distribusi diskrit menyatukan notasi baku, dukungan, PMF, nilai harapan, dan varian untuk mempercepat verifikasi perhitungan (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat satu baris per keluarga dengan kolom seragam: Nama/Notasi, Parameter, Dukungan, PMF, $E[X]$, $\\mathrm{Var}(X)$, dan Syarat Utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris $H(N,K,n)$: dukungan $\\max(0,n-N+K)\\le k\\le\\min(n,K)$; baris $\\mathrm{NB}_T(r,p)$: dukungan $t\\ge r$; baris $\\mathrm{Geom}_T(p)$: kasus $r=1$. Latihan: tambahkan baris $\\mathrm{NB}_Y(r,p)$ lengkap dengan dukungannya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada 5 keluarga diskrit utama; Poisson sudah berada di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Mengumpulkan hasil Bab 2, 3, 5, 6, 7, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan notasi $T$ dan $Y$ dalam satu baris tanpa label pembeda.</p>
  </details>

  <details>
  <summary><h3>B. Kolom parameter dan syarat sah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas numerik yang wajib dipenuhi setiap parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi kolom syarat parameter secara tegas untuk audit cepat.</p>
  <h4>Poin bahasan</h4><p>$H$: $0\le K\le N, 0\le n\le N$ bulat; $\mathrm{Mult}$: $p_j\ge 0, \sum p_j=1$; $\mathrm{NB}$: $r\ge 1$ bulat, $0\lt p\le 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat domain parameter adalah prasyarat formal agar rumus PMF mendefinisikan ukuran peluang yang sah (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris, tuliskan tipe bilangan (bulat/real), batas bawah, batas atas, dan kendala jumlah jika ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh sel $\\mathrm{Mult}(n;p_1,\\dots,p_k)$: '$n\\in\\mathbb{Z}_{\\ge 0}$; $p_j\\in[0,1]$; $\\sum_{j=1}^k p_j=1$'. Latihan: isi syarat sah untuk $\\mathrm{Bin}(n,p)$ dan $\\mathrm{Geom}_T(p)$.</p>
  <h4>Batas Cakupan</h4><p>Parameter diskrit klasik; tidak membahas $r$ real positif.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke validasi Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Menulis syarat $p\ge 0$ untuk binomial negatif padahal $p=0$ membuat $E[T]$ tak terhingga.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian lengkap satu baris</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan pengisian presisi tinggi pada baris hipergeometrik dan binomial negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi satu baris referensi lengkap termasuk kasus khusus dan catatan koreksi.</p>
  <h4>Poin bahasan</h4><p>Bandingkan baris $H(20,6,4)$ ($E=1{,}20; \mathrm{Var}=0{,}7074$) dan $\mathrm{NB}_T(3;0{,}4)$ ($E=7{,}50; \mathrm{Var}=11{,}25$).</p>
  <h4>Definisi &amp; notasi</h4><p>Menyertakan contoh numerik terhitung pada tabel referensi membantu menguji ketepatan substitusi rumus (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan satu kolom 'Contoh Cepat' yang memuat 1 nilai PMF, 1 nilai $E$, dan 1 nilai $\\mathrm{Var}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel Contoh Cepat $H(20,6,4)$: $P(X=1)\\approx 0{,}4508$, $E=1{,}20$, $\\mathrm{FPC}=16/19\\approx 0{,}8421$, $\\mathrm{Var}\\approx 0{,}7074$. Latihan: isi kolom Contoh Cepat untuk $\\mathrm{Mult}(6;0{,}5;0{,}3;0{,}2)$.</p>
  <h4>Batas Cakupan</h4><p>Contoh mini 1 baris per keluarga.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang sebagai lembar bantu Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus varian tanpa menuliskan catatan $\mathrm{FPC}$ atau kovariansi silang.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil konsistensi antar-kolom</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa rumus $E$, $\mathrm{Var}$, dan reduksi antar-baris saling konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan tiga uji silang tabel: $N\to\infty$, $k=2$, dan $r=1$.</p>
  <h4>Poin bahasan</h4><p>Uji (1) $\mathrm{FPC}\to 1$ ubah $H$ ke $\mathrm{Bin}$; uji (2) $k=2$ ubah $\mathrm{Mult}$ ke $\mathrm{Bin}$; uji (3) $r=1$ ubah $\mathrm{NB}$ ke $\mathrm{Geom}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kasus batas menjamin tidak ada salah ketik pada eksponen atau koefisien faktorial tabel (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan tiga nilai batas ke tabel dan pastikan hasil aljabar tepat cocok dengan baris pasangannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\\mathrm{Mult}$ dengan $k=2, p_1=p, p_2=1-p$: $\\mathrm{Cov}(X_1,X_2)=-np(1-p)$, $\\rho=-1$, dan $P(x, n-x)=\\frac{n!}{x!(n-x)!}p^x(1-p)^{n-x}$ — identik dengan $\\mathrm{Bin}(n,p)$. Latihan: uji reduksi $r=1$ pada $\\mathrm{NB}_Y$.</p>
  <h4>Batas Cakupan</h4><p>Hanya uji konsistensi aljabar internal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dan Bab 9 ke tabel utama.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tabel tanpa memeriksa apakah eksponen $(t-r)$ dan $(1-p)^y$ benar.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameter dalam penggunaan tabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca tabel untuk masalah dunia nyata tanpa salah ambil baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan istilah bahasa sehari-hari dengan simbol kolom parameter tabel.</p>
  <h4>Poin bahasan</h4><p>Pemetaan istilah: 'isi lot'=$N$, 'cacat dalam lot'=$K$, 'ukuran uji petik'=$n$, 'target sukses'=$r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan paling umum dalam memakai tabel rumus bukan aljabar, melainkan salah memasangkan simbol parameter ke angka soal (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar kamus mini sebelum masuk ke perhitungan soal cerita Bab 15 dan 18.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada soal 'dari 40 paket berisi 6 rusak, periksa 5 paket': catat $N=40, K=6, n=5$ (bukan $N=40, n=6, K=5$). Latihan: petakan istilah 'mencapai 5 pembeli loyal dengan tingkat konversi 25%' ke simbol $\\mathrm{NB}$.</p>
  <h4>Batas Cakupan</h4><p>Panduan pemetaan istilah Bahasa Indonesia baku.</p>
  <h4>Keterkaitan</h4><p>Menjadi persiapan langsung menuju Bab 12–15.</p>
  <h4>Kesalahan umum</h4><p>Menukar $K$ (banyak sukses di populasi) dengan $n$ (ukuran sampel).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum keluarga lanjutan</h2></summary>

<p><strong>Catatan:</strong> Mendiagnosis dan memperbaiki tiga kesalahan paling sering terjadi pada hipergeometrik, multinomial, dan binomial negatif.</p>

  <details>
  <summary><h3>A. Memakai binomial untuk pengambilan tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan besarnya galat saat $\mathrm{Bin}(n, K/N)$ dipaksakan pada $N$ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keluaran salah (binomial) dan keluaran benar (hipergeometrik) secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Pada $H(20,6,4)$: $\mathrm{Var}_B = 0{,}8400$ vs $\mathrm{Var}_H = 0{,}7074$ (kelebihan $+18{,}7\%$); pada $k=4$, $\mathrm{Bin}$ lebih dari $2{,}6\times$ nilai eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengabaikan ketergantungan pada sampling tanpa pengembalian menyebabkan melebihkan varian sebesar faktor $\\frac{N-1}{N-n}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rasio $f=n/N$ dan selalu tanya: 'Apakah unit yang diuji dikembalikan ke lot sebelum tarikan berikutnya?'</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kartu: peluang 4 kartu hati dari 4 tarikan tanpa kembali adalah $\\frac{\\binom{13}{4}}{\\binom{52}{4}} = \\frac{715}{270725} \\approx 0{,}00264$, bukan $(1/4)^4 \\approx 0{,}00391$ (galat relatif $+48\\%$). Latihan: hitung galat serupa untuk 5 kartu as (0 mungkin di hipergeometrik vs positif di binomial!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan hipergeometrik vs binomial.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 4 dengan contoh kegagalan konkret.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $N=52$ selalu 'cukup besar' untuk semua perhitungan presisi.</p>
  </details>

  <details>
  <summary><h3>B. Salah menghitung kategori pada multinomial</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kesalahan melupakan kategori sisa atau mengalikan peluang marginal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi dua cacat multinomial: $\sum p_j \ne 1$ dan mengabaikan koefisien $\frac{n!}{x_1!\cdots x_k!}$.</p>
  <h4>Poin bahasan</h4><p>Dua contoh cacat: lupa kategori 'lainnya' dan mengira $P(x_1,x_2,x_3) = P(X_1=x_1)P(X_2=x_2)P(X_3=x_3)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena komponen vektor multinomial terikat oleh $\\sum X_j = n$, peluang bersama tidak sama dengan hasil kali peluang marginal binomial (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit: (1) pastikan $\\sum p_j = 1$; (2) pastikan $\\sum x_j = n$; (3) pastikan memakai koefisien multinomial tunggal, bukan perkalian tiga koefisien binomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\\mathrm{Mult}(6;0{,}5;0{,}3;0{,}2)$: nilai benar $P(3,2,1)=0{,}1350$. Jika salah mengalikan tiga binomial marginal: $0{,}3125\\times 0{,}3241\\times 0{,}3932 \\approx 0{,}0398$ (salah jauh!). Latihan: temukan kesalahan saat $p_1=0{,}4, p_2=0{,}3$ dihitung tanpa $p_3$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan PMF multinomial.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan yang diulas di Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan tiga koefisien $\binom{n}{x_1}\binom{n}{x_2}\binom{n}{x_3}$ sekaligus (menghitung ganda).</p>
  </details>

  <details>
  <summary><h3>C. Tertukar negatif binomial dan binomial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kalimat 'tepat $r$ sukses dalam $t$ percobaan' vs 'sukses ke-$r$ tepat di percobaan ke-$t$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki tertukarnya rumus $\binom{t}{r}$ dan $\binom{t-1}{r-1}$.</p>
  <h4>Poin bahasan</h4><p>Rasio tepat antara keduanya selalu $P(\mathrm{NB}_T=t) = \frac{r}{t} P(\mathrm{Bin}(t,p)=r)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas penghubung $P(\\mathrm{NB}_T(r,p)=t) = \\frac{r}{t} P(\\mathrm{Bin}(t,p)=r)$ menegaskan bahwa percobaan terakhir wajib terkunci sebagai sukses (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah urutan posisi sukses terakhir bebas (binomial) atau wajib sukses (binomial negatif).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $p=0{,}4, r=3, t=10$: $\\mathrm{Bin}(10;0{,}4;3) \\approx 0{,}2150$; $\\mathrm{NB}_T(3;0{,}4;10) = \\frac{3}{10}(0{,}2150) \\approx 0{,}0645$. Latihan: cek rasio $r/t$ pada $r=2, t=5, p=0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemisahan $\mathrm{NB}_T$ vs $\mathrm{Bin}$.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi $T$ dan $Y$ saat memakai identitas $r/t$.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki dengan daftar periksa audit</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan protokol 5 langkah untuk memperbaiki jawaban yang dicurigai salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit cepat atas spesifikasi model, dukungan, koefisien, normalisasi, dan momen.</p>
  <h4>Poin bahasan</h4><p>Lima langkah: (1) cek pengembalian; (2) cek jumlah kategori; (3) cek aturan henti; (4) cek konvensi $T/Y$; (5) cek kewajaran $(E, \mathrm{Var})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur perbaikan terstruktur memperkecil peluang galat berantai pada soal multi-tahap (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah peluang $\\gt 1$, negatif, atau $\\sum p \\ne 1$, hentikan dan telusuri langkah 1–5 dari awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan jawaban $P(\\mathrm{NB}_T(3;0{,}4)=2)=0{,}1$: langkah (4) langsung menangkap $t=2 \\lt r=3$ sehingga peluang wajib $0$. Latihan: audit 2 penyelesaian cacat menggunakan daftar 5 langkah.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa diagnostik umum.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada pembahasan latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengulang aritmetika kalkulator tanpa memeriksa apakah model dasarnya salah.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil audit kesalahan pribadi</h3></summary>
  <p><strong>Catatan:</strong> Membangun log kesalahan pribadi agar kekeliruan yang sama tidak berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat pola kesalahan, akar masalah, dan contoh tandingan dalam satu baris ringkas.</p>
  <h4>Poin bahasan</h4><p>Format log 4 kolom: Kode subbab, Kesalahan, Koreksi eksak, Contoh pemicu.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi koreksi berbasis contoh tandingan memperkuat retensi konseptual dalam pemodelan peluang (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis minimal 1 baris log setiap kali menemukan selisih $\\gt 0{,}01$ antara taksiran awal dan hasil eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh entri: 'Bab 12.C | Memakai $\\binom{10}{3}$ untuk sukses ke-3 di ke-10 | Ganti ke $\\binom{9}{2}$ | Kalimat \"tepat pada percobaan ke-10\"'. Latihan: buat 2 entri log dari kesalahan sendiri.</p>
  <h4>Batas Cakupan</h4><p>Format catatan kerja.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup bagian diagnosis sebelum latihan terarah Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'kurang teliti' tanpa mencatat akar salah model.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan hipergeometrik</h2></summary>

<p><strong>Catatan:</strong> Paket latihan berjenjang hipergeometrik mencakup kartu, bola dalam kotak, serta soal campuran kumulatif dan momen.</p>

  <details>
  <summary><h3>A. Soal kartu: menghitung peluang as dalam 5 kartu</h3></summary>
  <p><strong>Catatan:</strong> Melatih hipergeometrik klasik pada dek 52 kartu tanpa pengembalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $P(X=0), P(X=1), P(X=2)$ dan $P(X\ge 1)$ untuk jumlah kartu As.</p>
  <h4>Poin bahasan</h4><p>$N=52, K=4, n=5$; evaluasi peluang tepat dan komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah penarikan kartu tanpa pengembalian merupakan contoh kanonik hipergeometrik dengan $N=52$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\\binom{52}{5}=2.598.960$; lalu $\\binom{4}{k}\\binom{48}{5-k}/2.598.960$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil eksak: $P(X=0)\\approx 0{,}65884$; $P(X=1)\\approx 0{,}29947$; $P(X=2)\\approx 0{,}03993$; sehingga $P(X\\ge 1) = 1 - 0{,}65884 = 0{,}34116$. Latihan: hitung $P(X=3)$ dan $P(X=4)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya satu kelas target (As vs bukan As); bukan poker multi-kombinasi.</p>
  <h4>Keterkaitan</h4><p>Memakai rumus Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan faktor $5!$ karena mengira urutan pengambilan memengaruhi peluang.</p>
  </details>

  <details>
  <summary><h3>B. Soal kotak berisi bola merah dan biru</h3></summary>
  <p><strong>Catatan:</strong> Menyusun distribusi lengkap $H(15,6,5)$ dari kotak 15 bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seluruh PMF untuk $k=0,1,2,3,4,5$ dan menemukan modus.</p>
  <h4>Poin bahasan</h4><p>Kotak berisi 6 merah dan 9 biru ($N=15, K=6$), ambil 5 bola tanpa pengembalian.</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan penuh atas seluruh dukungan memungkinkan verifikasi normalisasi dan identifikasi modus secara langsung (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\\binom{15}{5}=3003$ dan masing-masing pembilang $\\binom{6}{k}\\binom{9}{5-k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>PMF: $P(0)\\approx 0{,}0420$, $P(1)\\approx 0{,}2517$, $P(2)\\approx 0{,}4196$ (modus), $P(3)\\approx 0{,}2398$, $P(4)\\approx 0{,}0450$, $P(5)\\approx 0{,}0020$. Jumlah $=1{,}0001$ (pembulatan). Latihan: hitung $E[X]$ dan $\\mathrm{Var}(X)$.</p>
  <h4>Batas Cakupan</h4><p>Satu kotak dua warna.</p>
  <h4>Keterkaitan</h4><p>Menerapkan tabel kerja Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap modus selalu sama dengan $E[X]=2{,}0$ tanpa memeriksa peluang tiap titik (kebetulan di sini memang $k=2$).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran: minimal satu dan momen</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan peluang komplemen dengan hitung $E, \mathrm{Var}, \mathrm{SD}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal lot $N=30, K=9, n=4$ dalam satu alur terpadu.</p>
  <h4>Poin bahasan</h4><p>Hitung $P(X\ge 1)$, $E[X]$, $\mathrm{FPC}$, $\mathrm{Var}(X)$, dan $\mathrm{SD}(X)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan perhitungan ekor komplemen dan dua momen pertama menguji penguasaan utuh model hipergeometrik (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $P(X\\ge 1)=1-P(X=0)$ dan $\\mathrm{Var}(X)=npq\\frac{N-n}{N-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>$P(X=0)=\\binom{21}{4}/\\binom{30}{4}=5985/27405\\approx 0{,}2184 \\implies P(X\\ge 1)\\approx 0{,}7816$. $E[X]=4(9/30)=1{,}20$; $\\mathrm{FPC}=26/29\\approx 0{,}8966$; $\\mathrm{Var}(X)\\approx 0{,}7531$; $\\mathrm{SD}(X)\\approx 0{,}8678$. Latihan: ulangi bila $K=6$.</p>
  <h4>Batas Cakupan</h4><p>Soal satu tahap tanpa seleksi bersyarat lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $\mathrm{FPC}=26/29$ saat menghitung varian.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kunci audit agar pembaca bisa mengecek perhitungan tanpa menebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi pembilang, penyebut, jumlah peluang, dan rasio dispersi.</p>
  <h4>Poin bahasan</h4><p>Cek hasil A–C dengan identitas Vandermonde dan batas $0\le \mathrm{Var}(H) \lt \mathrm{Var}(\mathrm{Bin})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit numerik dua jalur (definisi langsung dan rumus tertutup) meminimalkan kesalahan hitung aritmetika (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap jawaban akhir mencantumkan 4 angka desimal dan pecahan eksaknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek subbab C: $\\mathrm{Var}_{\\mathrm{Bin}}=4(0{,}3)(0{,}7)=0{,}8400$; rasio $0{,}7531/0{,}8400 \\approx 0{,}8965 = 26/29 = \\mathrm{FPC}$. Tepat cocok! Latihan: lakukan cek silang yang sama pada subbab B.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi aritmetika soal A–C.</p>
  <h4>Keterkaitan</h4><p>Melatih kebiasaan audit Bab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis desimal akhir tanpa menyimpan pecahan pembilang/penyebut.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: batas hipergeometrik</h3></summary>
  <p><strong>Catatan:</strong> Menguji kepekaan kapan soal berubah menjadi binomial atau multinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi perubahan kecil dalam redaksi soal yang mengubah model.</p>
  <h4>Poin bahasan</h4><p>Ubah kata 'tanpa kembali' → 'dengan kembali' (binomial); ubah 2 warna bola → 3 warna (hipergeometrik multivariat/multinomial bila kembali).</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan kecil pada klausul pengembalian atau cacah warna mengubah distribusi dan rumus varian secara drastis (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai kata kunci merah/biru/hijau serta kata 'dikembalikan'/'sekaligus'.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila dari kotak 15 bola diambil 5 bola <em>dengan</em> pengembalian dan 3 warna, maka model menjadi $\\mathrm{Mult}(5; p_1, p_2, p_3)$. Latihan: ubah soal A agar menjadi geometrik.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi perubahan model tanpa perhitungan panjang multivariat.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan terhadap hipergeometrik multivariat.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai rumus hipergeometrik dua kelas untuk soal tiga warna.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameter dan dukungan ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengecekan dukungan taktrivial saat $n$ mendekati $N$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas bawah dukungan $\max(0, n-(N-K))$ pada soal padat.</p>
  <h4>Poin bahasan</h4><p>Jika $N=10, K=7, n=6$, maka $N-K=3$, sehingga minimal harus ada $6-3=3$ sukses.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika ukuran sampel $n$ melebihi jumlah gagal $N-K$, peluang $P(X=k)=0$ secara otomatis untuk seluruh $k \\lt n-(N-K)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selalu $k_{\\min}=\\max(0,n-(N-K))$ dan $k_{\\max}=\\min(n,K)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $H(10,7,6)$: dukungan hanya $\\{3,4,5,6\\}$ (4 titik). $P(X=2)=0$ secara pasti karena hanya ada $3$ item gagal di seluruh populasi! Latihan: cari dukungan $H(12,8,7)$.</p>
  <h4>Batas Cakupan</h4><p>Dukungan populasi terbatas.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis dukungan dimulai dari $0$ padahal $N-K \lt n$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan multinomial dan negatif binomial</h2></summary>

<p><strong>Catatan:</strong> Paket latihan berjenjang untuk multinomial tiga kategori serta waktu tunggu binomial negatif beserta pembahasannya.</p>

  <details>
  <summary><h3>A. Soal tiga kategori multinomial</h3></summary>
  <p><strong>Catatan:</strong> Melatih hitung PMF, marginal, dan kovariansi pada $\mathrm{Mult}(8; 0{,}5; 0{,}25; 0{,}25)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $P(4,2,2)$, $E$, $\mathrm{Var}$, dan $\mathrm{Cov}(X_1,X_2)$.</p>
  <h4>Poin bahasan</h4><p>Sampel $n=8$ item independen diklasifikasi ke 3 kelas dengan proporsi $(0{,}50; 0{,}25; 0{,}25)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Soal tiga kategori menuntut ketelitian pada koefisien multinomial dan tanda negatif kovariansi (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\\frac{8!}{4!2!2!}=420$, lalu kalikan $(0{,}5)^4(0{,}25)^2(0{,}25)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>$P(4,2,2)=420\\times 0{,}0625\\times 0{,}0625\\times 0{,}0625 \\approx 0{,}1025$. $E=(4;2;2)$; $\\mathrm{Var}=(2; 1{,}5; 1{,}5)$; $\\mathrm{Cov}(X_1,X_2)=-8(0{,}5)(0{,}25)=-1{,}0$. Latihan: hitung $\\mathrm{Cov}(X_2,X_3)$ dan $\\rho(X_2,X_3)$.</p>
  <h4>Batas Cakupan</h4><p>Tiga kategori independen; tidak membahas uji chi-kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa jumlah baris matriks kovariansi sama dengan $0$ ($2-1-1=0$).</p>
  </details>

  <details>
  <summary><h3>B. Soal menunggu tiga keberhasilan (NB)</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan PMF dan momen $\mathrm{NB}_T(3; 0{,}30)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $P(T=3), P(T=5), P(T=8)$, $E[T]$, dan $\mathrm{Var}(T)$.</p>
  <h4>Poin bahasan</h4><p>Peluang sukses tiap percobaan $p=0{,}30$, target $r=3$ sukses (konvensi percobaan $T$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada binomial negatif, setiap peningkatan $t$ menambah faktor $(1-p)$ sekaligus memperbesar koefisien kombinasi $\\binom{t-1}{r-1}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $P(T=t)=\\binom{t-1}{2}(0{,}3)^3(0{,}7)^{t-3}$, $E[T]=r/p$, dan $\\mathrm{Var}(T)=r(1-p)/p^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>$P(T=3)=0{,}0270$; $P(T=5)=6(0{,}027)(0{,}49)\\approx 0{,}0794$; $P(T=8)=21(0{,}027)(0{,}16807)\\approx 0{,}0953$. $E[T]=10{,}0$; $\\mathrm{Var}(T)=3(0{,}7)/0{,}09\\approx 23{,}3333$; $\\mathrm{SD}(T)\\approx 4{,}8305$. Latihan: konversi $E[T]$ ke $E[Y]$.</p>
  <h4>Batas Cakupan</h4><p>Konvensi total percobaan $T$; sebutkan konversi $Y$ bila diminta.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Mengira $P(T=3)$ adalah nilai terbesar hanya karena $t=3$ adalah titik awal.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran: memilih antara Mult, NB, dan Bin</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemilihan model sebelum perhitungan pada dua soal kembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pertanyaan multinomial, binomial negatif, dan reduksi binomial.</p>
  <h4>Poin bahasan</h4><p>Dari pabrik sama ($p_A=0{,}5, p_B=0{,}3, p_C=0{,}2$): (i) 6 unit acak mendapat $(3,2,1)$ → Mult; (ii) unit ke-berapakah produk C ke-2 muncul → $\mathrm{NB}_T(2;0{,}2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu proses penghasil data yang sama dapat melahirkan distribusi multinomial maupun binomial negatif bergantung pada aturan penghentian pengamatan (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca klausa pertanyaan terakhir untuk menentukan apakah peubahnya vektor cacah atau waktu tunggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Bagian (i): $P(3,2,1)=0{,}1350$. Bagian (ii): $E[T]=2/0{,}2=10$ unit dan $P(T=5)=\\binom{4}{1}(0{,}2)^2(0{,}8)^3 \\approx 0{,}0819$. Latihan: hitung $P(T=2)$ dan $P(T=3)$ untuk bagian (ii).</p>
  <h4>Batas Cakupan</h4><p>Kombinasi dua model dari satu sumber data.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pohon keputusan Bab 10 ke latihan terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus binomial dengan $p=0{,}2$ untuk bagian (i) yang menanyakan seluruh 3 kategori sekaligus.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan cek silang dualitas</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil B memakai dualitas binomial $P(T\le t)=P(X_t\ge r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bebas kesalahan faktorial pada latihan A–C.</p>
  <h4>Poin bahasan</h4><p>Uji matriks kovariansi A dan cek $P(T\le 5)$ pada B menggunakan $\mathrm{Bin}(5; 0{,}30)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek silang dualitas $\\mathrm{NB}_T$ dan $\\mathrm{Bin}$ memberikan bukti independen terhadap kebenaran seluruh suku awal PMF (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jumlah $\\sum_{t=r}^5 P(T=t)$ dengan $\\sum_{k=r}^5 \\mathrm{Bin}(5,p;k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek soal A baris 1: $2 + (-1) + (-1) = 0$. Cek soal B: $P(T=4)=3(0{,}027)(0{,}7)=0{,}0567$; maka $P(T\\le 5)=0{,}0270+0{,}0567+0{,}0794=0{,}1631$. Cek $\\mathrm{Bin}(5;0{,}3;\\ge 3)=10(0{,}027)(0{,}49)+5(0{,}0081)(0{,}7)+0{,}00243=0{,}1323+0{,}02835+0{,}00243=0{,}16308\\approx 0{,}1631$. Eksak! Latihan: verifikasi $P(T\\le 4)$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi numerik latihan bab ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 7.C dan 12.D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek silang ketika merasa angka desimal 'tampak wajar'.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameter dan pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan angka desimal konsisten dan jumlah peluang mendekati $1{,}0000$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur pembulatan 4 angka desimal pada tahap akhir saja.</p>
  <h4>Poin bahasan</h4><p>Simpan minimal 6 desimal di langkah antara; bulatkan 4 desimal hanya pada jawaban akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembulatan dini pada pangkat desimal kecil seperti $(0{,}7)^5$ dapat menggeser hasil akhir lebih dari $1\%$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh pangkat terlebih dulu, kalikan dengan koefisien bulat, baru bulatkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\\mathrm{NB}_T(3;0{,}3)$ untuk $t=8$: $(0{,}7)^5=0{,}16807$; jika dibulatkan dini menjadi $0{,}17$, hasil berubah dari $0{,}0953$ menjadi $0{,}0964$ (+1,2% bias). Latihan: uji dampak pembulatan dini pada $P(4,2,2)$.</p>
  <h4>Batas Cakupan</h4><p>Disiplin numerik kalkulator/skrip.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat pembulatan pada laporan kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $(0{,}25)^2=0{,}0625$ menjadi $0{,}06$ sebelum dikalikan koefisien $420$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita pengambilan contoh dari gudang</h2></summary>

<p><strong>Catatan:</strong> Menyelesaikan satu soal cerita lengkap pengambilan sampel tanpa pengembalian dari lot gudang mulai dari pembacaan data hingga pencatatan keputusan.</p>

  <details>
  <summary><h3>A. Membaca data dari skenario gudang</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak parameter $N, K, n$ dan batas terima inspeksi dari narasi operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring angka relevan dan mengabaikan informasi pengganggu dalam soal cerita.</p>
  <h4>Poin bahasan</h4><p>Narasi: lot berisi 40 kotak keramik, diduga 6 kotak retak ($15\%$), tim mutu memeriksa 5 kotak acak tanpa pengembalian.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah pertama pemodelan terapan adalah memetakan fakta operasional ke notasi matematika formal secara bebas tafsir ganda (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat $N=40$, $K=6$, $n=5$, serta aturan keputusan: lot diterima jika maksimal 1 kotak retak ($X\\le 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Fraksi sampling $f = 5/40 = 12{,}5\\% \\gt 10\\%$ → tidak boleh memakai hampiran binomial! Wajib hipergeometrik eksak $H(40,6,5)$. Latihan: hitung fraksi sampling bila $n=2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekstraksi parameter; belum menghitung PMF.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1.F dan 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka $15\%$ berarti $p$ konstan independen dan langsung melupakan $N=40$.</p>
  </details>

  <details>
  <summary><h3>B. Memilih keluarga yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Menjustifikasi pemilihan $H(40,6,5)$ secara tertulis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan alasan mengapa hipergeometrik dipilih dan bukan binomial atau multinomial.</p>
  <h4>Poin bahasan</h4><p>Tiga alasan: tanpa pengembalian, $n/N=12{,}5\% \gt 5\%$, dan dua kategori hasil (retak vs utuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan model yang terdokumentasi menjelaskan secara transparan konsekuensi statistik atas varian dan peluang terima lot (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis spesifikasi lengkap: $X\\sim H(40,6,5)$, $X$ = jumlah kotak retak pada sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika nanti gudang memilah menjadi 3 kategori (utuh/retak ringan/pecah) pada sampel acak lot raksasa, model berubah menjadi multinomial. Latihan: tuliskan syarat agar model lot gudang boleh diganti binomial.</p>
  <h4>Batas Cakupan</h4><p>Justifikasi model tunggal.</p>
  <h4>Keterkaitan</h4><p>Mengikuti format Bab 1.D dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih hipergeometrik tanpa memeriksa apakah ukuran sampel $n\le N$.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung peluang terima lot dan momen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $P(X=0), P(X=1), P(X=2)$, peluang terima $P(X\le 1)$, $E[X]$, dan $\mathrm{Var}(X)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan seluruh angka eksak uji petik lot gudang.</p>
  <h4>Poin bahasan</h4><p>$H(40,6,5)$: evaluasi $\binom{40}{5}=658.008$ dan suku $k=0,1,2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang penerimaan lot $P(X \\le c)$ merupakan indikator inti dalam rencana uji petik penerimaan (acceptance sampling) berbasis hipergeometrik (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $P(X=0)+P(X=1)$ untuk peluang terima, serta $E=nK/N$ dan $\\mathrm{Var}=npq\\frac{N-n}{N-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>$P(X=0)\\approx 0{,}4229$; $P(X=1)\\approx 0{,}4229$; $P(X=2)\\approx 0{,}1364$. Maka peluang lot diterima $P(X\\le 1)\\approx 0{,}8458$ ($84{,}58\\%$). Momen: $E[X]=0{,}75$, $\\mathrm{FPC}=35/39\\approx 0{,}8974$, $\\mathrm{Var}(X)\\approx 0{,}5721$, $\\mathrm{SD}(X)\\approx 0{,}7564$. Latihan: hitung peluang tolak $P(X\\ge 2)$.</p>
  <h4>Batas Cakupan</h4><p>Satu aturan terima ($c=1$); kurva OC multi-nilai $K$ ada di literatur kontrol kualitas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data bagi keputusan Bab 15.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang terima sebagai $P(X=1)$ saja tanpa menambahkan $P(X=0)$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan risiko penerimaan lot cacat</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan $84{,}58\%$ menjadi bahasa keputusan bisnis yang jujur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa batas $n=5, c=1$ terlalu longgar jika $15\%$ retak dianggap buruk.</p>
  <h4>Poin bahasan</h4><p>Peluang menolak lot buruk hanya $1 - 0{,}8458 = 15{,}42\%$; rekomendasi menambah $n$ atau memperketat $c=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Interpretasi risiko konsumen (peluang meloloskan lot bermutu buruk) harus selalu disampaikan bersama angka peluang eksak (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan peluang tolak pada $c=1$ ($15{,}42\\%$) vs $c=0$ ($1-0{,}4229=57{,}71\\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika syarat terima diperketat menjadi 'tidak boleh ada satu pun kotak retak' ($c=0$), peluang lolos lot buruk langsung turun dari $84{,}58\\%$ ke $42{,}29\\%$. Latihan: tafsirkan implikasi biaya pemeriksaan ulang bila $c=0$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kebijakan uji petik sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hitungan peluang ke kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan lot pasti aman karena $E[X]=0{,}75 \lt 1$ padahal $15{,}42\%$ peluang muncul $\ge 2$ retak.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dalam lembar audit gudang</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh angka, asumsi, dan keputusan dalam satu tabel audit ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan temuan gudang agar siap ditinjau ulang manajer operasi.</p>
  <h4>Poin bahasan</h4><p>Lima baris: Model, Parameter, Peluang Terima/Tolak, Momen $(E,\mathrm{SD})$, Rekomendasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencatatan terstandar menjamin keterlacakan antara angka peluang dan kebijakan inspeksi operasional (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tanggal, ukuran lot, dan aturan terima tercatat eksplisit di atas angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan: '$H(40,6,5)$; terima jika $X\\le 1$; $P(\\text{terima})=84{,}58\\%$; $E=0{,}75, \\mathrm{SD}=0{,}76$; saran: naikkan $n$ atau gunakan $c=0$.' Latihan: buat catatan serupa untuk $n=8$.</p>
  <h4>Batas Cakupan</h4><p>Template dokumentasi operasional.</p>
  <h4>Keterkaitan</h4><p>Menjadi format dasar laporan Bab 18.D.</p>
  <h4>Kesalahan umum</h4><p>Mencatat persentase tanpa menuliskan ukuran sampel $n$ dan ukuran lot $N$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir peluang kategori</h2></summary>

<p><strong>Catatan:</strong> Menaksir vektor proporsi multinomial $\hat{\mathbf{p}}$ dari frekuensi sampel beserta simpangan baku dan kewajarannya.</p>

  <details>
  <summary><h3>A. Contoh pembanding proporsi tiga kategori</h3></summary>
  <p><strong>Catatan:</strong> Menghitung taksiran proporsi $\hat{p}_j = x_j/n$ dan galat bakunya pada survei $n=200$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\hat{p}_j$ dan $\mathrm{SE}(\hat{p}_j) = \sqrt{\hat{p}_j(1-\hat{p}_j)/n}$.</p>
  <h4>Poin bahasan</h4><p>Cacah sampel $n=200$: kategori A $=90$, B $=70$, C $=40$.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator frekuensi relatif $\\hat{p}_j = X_j/n$ merupakan estimator tak bias untuk parameter peluang multinomial dengan $\\mathrm{Var}(\\hat{p}_j)=p_j(1-p_j)/n$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi tiap $x_j$ dengan $n$; cek $\\sum \\hat{p}_j = 1$; hitung $\\mathrm{SE}(\\hat{p}_j)=\\sqrt{\\hat{p}_j(1-\\hat{p}_j)/n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>$\\hat{p}=(0{,}45; 0{,}35; 0{,}20)$ (jumlah $=1{,}00$). Galat baku: $\\mathrm{SE}(\\hat{p}_1)=\\sqrt{0{,}45\\cdot 0{,}55/200}\\approx 0{,}0352$; $\\mathrm{SE}(\\hat{p}_2)\\approx 0{,}0337$; $\\mathrm{SE}(\\hat{p}_3)\\approx 0{,}0283$. Latihan: hitung galat baku bila $n$ dinaikkan menjadi $800$.</p>
  <h4>Batas Cakupan</h4><p>Estimasi titik dan galat baku deskriptif; selang kepercayaan simultan berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan multinomial Bab 5–6 ke taksiran data.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $x_j$ alih-alih $n$ atau lupa mengambil akar kuadrat pada rumus SE.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran taksiran dan korelasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji sensitivitas proporsi terhadap ukuran sampel $n$ kecil vs besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah selisih antar-dua proporsi kategori lebih besar dari variasi acak.</p>
  <h4>Poin bahasan</h4><p>Saat $n=20$, satu pengamatan menggeser $\hat{p}_j$ sebesar $5$ poin persen; saat $n=200$, hanya $0{,}5$ poin persen.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\\mathrm{SE}(\\hat{p}_j)$ turun sebanding dengan $1/\\sqrt{n}$, memperkecil galat baku menjadi setengahnya membutuhkan sampel $4$ kali lipat (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih $|\\hat{p}_1 - \\hat{p}_2|$ dengan $\\mathrm{SE}(\\hat{p}_1)$ dan $\\mathrm{SE}(\\hat{p}_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=200$: $\\hat{p}_1-\\hat{p}_2=0{,}10$ (sekitar $2{,}8\\times \\mathrm{SE}_1$). Bila $n$ hanya $20$ dengan rasio sama $(9,7,4)$, $\\mathrm{SE}_1\\approx 0{,}1112$ — selisih $0{,}10$ masih tertutup derau sampel! Latihan: hitung $\\mathrm{SE}$ pada $n=50$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi kewajaran praktis tanpa uji hipotesis formal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan ketergantungan presisi terhadap $n$.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan $\hat{p}=0{,}45$ dari $n=20$ sama tepercayanya dengan $\hat{p}=0{,}45$ dari $n=200$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan stabilitas taksiran tiap kategori</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa kategori langka memiliki ketidakpastian relatif paling tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat baku relatif $\mathrm{SE}(\hat{p}_j)/\hat{p}_j$ untuk kategori kecil vs besar.</p>
  <h4>Poin bahasan</h4><p>Walaupun $\mathrm{SE}$ absolut terkecil ada di $\hat{p}_3=0{,}20$, galat relatifnya paling besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat baku relatif $\\frac{\\mathrm{SE}(\\hat{p}_j)}{\\hat{p}_j} = \\sqrt{\\frac{1-p_j}{np_j}}$ membesar tajam saat $p_j$ kecil (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi $\\mathrm{SE}(\\hat{p}_j)$ dengan $\\hat{p}_j$ untuk menilai presisi relatif kategori.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=200$: kategori A ($0{,}45$) punya galat relatif $0{,}0352/0{,}45\\approx 7{,}8\\%$; kategori C ($0{,}20$) punya galat relatif $0{,}0283/0{,}20\\approx 14{,}2\\%$ (hampir dua kali lipat lebih labil!). Latihan: hitung untuk kategori langka $p=0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan presisi deskriptif.</p>
  <h4>Keterkaitan</h4><p>Membantu perencanaan sampel Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melihat $\mathrm{SE}$ absolut kategori langka lebih kecil lalu menyimpulkan taksirannya paling akurat.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam tabel proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel kategori, frekuensi, proporsi, SE, dan SE relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan ringkasan multinomial empiris yang siap dikutip.</p>
  <h4>Poin bahasan</h4><p>Format 5 kolom teraudit dengan baris total ($n$, $1{,}0000$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan cacah mentah $x_j$ berdampingan dengan proporsi $\\hat{p}_j$ wajib agar pembaca dapat menghitung ulang galat baku (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi: Kategori | $x_j$ | $\\hat{p}_j$ | SE | SE relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Total baris pada contoh A: $x_1+x_2+x_3 = 90+70+40 = 200$; $\\sum \\hat{p}_j = 1{,}0000$. Latihan: lengkapi tabel untuk survei 4 kategori dengan $n=100$.</p>
  <h4>Batas Cakupan</h4><p>Tabel ringkasan deskriptif.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan pelaporan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya menampilkan persentase tanpa mencantumkan jumlah responden $n$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih keluarga lanjutan: saat kategori nol</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus satu kategori memiliki $x_j=0$ dalam sampel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa $\hat{p}_j=0$ tidak selalu berarti peluang sejati $p_j=0$.</p>
  <h4>Poin bahasan</h4><p>Aturan batas sederhana: tidak ada pengamatan bukan bukti kemustahilan; cek $(1-p)^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiadaan cacah ($X_j=0$) pada sampel berukuran $n$ tetap konsisten dengan peluang positif kecil $p_j$ karena $P(X_j=0)=(1-p_j)^n$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji peluang terlewat $(1-p_0)^n$ untuk kandidat nilai kecil $p_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=20$, bila suatu kategori sejatinya berpeluang $p=0{,}05$, peluang tidak muncul sama sekali adalah $(0{,}95)^{20}\\approx 0{,}3585$ ($35{,}9\\%$!). Latihan: hitung untuk $n=60, p=0{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Peringatan konseptual; tidak membahas estimator Laplace/Jeffreys secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kehati-hatian pada estimasi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $p_j=0$ permanen dalam model multinomial hanya karena $x_j=0$ di sampel kecil.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameter dan kovariansi sampel</h3></summary>
  <p><strong>Catatan:</strong> Menghitung taksiran kovariansi antar-proporsi $\widehat{\mathrm{Cov}}(\hat{p}_i,\hat{p}_j) = -\hat{p}_i\hat{p}_j/n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan efek trade-off ketika satu kategori naik maka kategori lain cenderung turun.</p>
  <h4>Poin bahasan</h4><p>Pembagian $\mathrm{Cov}(X_i,X_j)=-np_ip_j$ dengan $n^2$ menghasilkan $-p_ip_j/n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi sampel multinomial berkorelasi negatif tepat sebesar $\\mathrm{Cov}(\\hat{p}_i,\\hat{p}_j)=-\\frac{p_ip_j}{n}$ karena jumlahnya terkunci di $1$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\\hat{p}_i, \\hat{p}_j, n$ ke $-\\hat{p}_i\\hat{p}_j/n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=200, \\hat{p}_1=0{,}45, \\hat{p}_2=0{,}35$: $\\widehat{\\mathrm{Cov}}(\\hat{p}_1,\\hat{p}_2) = -0{,}45\\times 0{,}35/200 \\approx -0{,}0007875$. Latihan: cek jumlah baris 1 matriks kovariansi $\\hat{\\mathbf{p}}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya kovariansi proporsi sampel.</p>
  <h4>Keterkaitan</h4><p>Menurunkan langsung Bab 6.B ke skala proporsi.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $n^2$ (masih mengalikan dengan $n$ seperti pada cacah $X_j$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Sebaran lanjutan dan perencanaan</h2></summary>

<p><strong>Catatan:</strong> Menggunakan ekspektasi dan simpangan baku binomial negatif serta hipergeometrik untuk menyusun cadangan sumber daya yang realistis.</p>

  <details>
  <summary><h3>A. Contoh kasus: anggaran panggilan penjualan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata dan cadangan percobaan untuk meraih $r=5$ penjualan ($p=0{,}25$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan target anggaran panggilan memakai $E[T]$ dan $E[T]+2\,\mathrm{SD}(T)$.</p>
  <h4>Poin bahasan</h4><p>$T \sim \mathrm{NB}_T(5; 0{,}25)$; hitung rata-rata, varian, SD, dan cadangan praktis.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam perencanaan berbasis waktu tunggu acak, hanya menganggarkan tepat $E[T]$ memberi risiko meleset sekitar separuh waktu; cadangan $\\approx 2\\,\\mathrm{SD}(T)$ meredam fluktuasi normal (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $E[T]=r/p$, $\\mathrm{SD}(T)=\\sqrt{r(1-p)/p^2}$, lalu batas atas praktis $E[T]+2\\,\\mathrm{SD}(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r=5, p=0{,}25$: $E[T]=20$ panggilan; $\\mathrm{Var}(T)=5(0{,}75)/0{,}0625=60$; $\\mathrm{SD}(T)\\approx 7{,}746$; sehingga $E+2\\,\\mathrm{SD}\\approx 35{,}49$ (bulatkan ke $36$ panggilan). Latihan: hitung untuk $r=4, p=0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Aturan cadangan praktis dua simpangan baku; kuantil eksak dihitung dengan perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Memakai momen Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyiapkan persis 20 panggilan untuk target 5 penjualan lalu terkejut saat target meleset.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil dengan cek sensitivitas p</h3></summary>
  <p><strong>Catatan:</strong> Melihat seberapa besar cadangan membengkak bila $p$ turun sedikit dari asumsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan $E[T]$ dan $\mathrm{SD}(T)$ pada $p=0{,}25$ vs $p=0{,}20$.</p>
  <h4>Poin bahasan</h4><p>Penurunan kecil $p$ sebesar $5$ poin persen memperbesar $E[T]$ secara tak linier ($1/p$).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $E[T]=r/p$ dan $\\mathrm{SD}(T)\\propto 1/p$, perencanaan waktu tunggu sangat sensitif terhadap penurunan peluang sukses ketika $p$ kecil (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan skenario dasar $p_0$ dengan skenario pesimis $p_0 - 0{,}05$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r=5$: saat $p=0{,}25$, $E=20, \\mathrm{SD}\\approx 7{,}75$; saat $p=0{,}20$, $E=25$ (+25%) dan $\\mathrm{SD}=\\sqrt{5(0{,}8)/0{,}04}=10$ (+29%). Cadangan $E+2\\,\\mathrm{SD}$ melonjak dari $36$ ke $45$ panggilan! Latihan: hitung skenario optimis $p=0{,}30$.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas dua skenario.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ketidakpastian parameter Bab 16 ke perencanaan.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa penurunan $p$ sebesar $20\%$ hanya menaikkan kebutuhan panggilan sebesar $20\%$ (padahal naik $25\%$).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan batas kapasitas dengan hipergeometrik</h3></summary>
  <p><strong>Catatan:</strong> Merencanakan ukuran sampel uji petik agar cukup mendeteksi cacat dalam lot terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang mendeteksi minimal 1 cacat pada lot $N=40, K=6$ saat $n$ dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Bandingkan $P(X\ge 1)$ saat $n=5$ ($57{,}71\%$) vs $n=10$ vs $n=15$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengambilan tanpa pengembalian, kenaikan ukuran sampel $n$ memberikan jaminan deteksi meningkat cepat karena ukuran lot sisa ikut menyusut (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $P(\\text{deteksi})=1 - \\binom{N-K}{n}/\\binom{N}{n}$ untuk beberapa kandidat $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $N=40, K=6$: $n=5 \\implies 1 - \\frac{\\binom{34}{5}}{\\binom{40}{5}} \\approx 0{,}5771$; $n=10 \\implies 1 - \\frac{\\binom{30}{10}}{\\binom{40}{10}} \\approx 0{,}8226$ (loncatan besar!). Latihan: cari $n=12$ dan periksa apakah sudah melampaui $90\\%$.</p>
  <h4>Batas Cakupan</h4><p>Deteksi minimal satu cacat ($c=0$).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan soal gudang Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $1-(1-0{,}15)^n$ yang mengabaikan ukuran lot terbatas $N=40$.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam tabel skenario perencanaan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan skenario agar pengambil keputusan melihat trade-off biaya vs risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan kolom: Skenario, Usaha ($n$ atau panggilan), Rata-rata, Risiko Gagal.</p>
  <h4>Poin bahasan</h4><p>Format tiga skenario (hemat, standar, aman).</p>
  <h4>Definisi &amp; notasi</h4><p>Menyajikan trade-off kuantitatif antara biaya usaha dan risiko kegagalan mendukung keputusan operasional yang dapat dipertanggungjawabkan (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat satu baris per tingkat usaha; cantumkan angka eksak dan persen perubahan terhadap dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target $r=5, p=0{,}25$: anggaran 20 panggilan (hemat), 28 panggilan (+1 SD, standar), 36 panggilan (+2 SD, aman). Latihan: tambahkan skenario biaya per panggilan Rp15.000.</p>
  <h4>Batas Cakupan</h4><p>Format perencanaan statis.</p>
  <h4>Keterkaitan</h4><p>Siap dipakai pada laporan kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya memberi satu angka target tanpa mencantumkan risiko jika realisasi melampaui angka itu.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa parameter perencanaan dari data historis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan asumsi $p$ dan $N$ berasal dari data relevan, bukan tebakan optimistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa sebelum angka masuk ke lembar perencanaan.</p>
  <h4>Poin bahasan</h4><p>Cek homogenitas lot, independensi panggilan, dan kesesuaian periode waktu historis.</p>
  <h4>Definisi &amp; notasi</h4><p>Keandalan cadangan berbasis sebaran diskrit sangat bergantung pada kestabilan parameter $p$ selama horizon perencanaan (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah nilai historis $p$ berbeda tajam antar-musim atau antar-shift kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tingkat konversi akhir pekan ($0{,}30$) berbeda dari hari kerja ($0{,}18$), pisahkan dua rencana NB alih-alih merata-ratakan menjadi $0{,}25$. Latihan: identifikasi satu faktor pemisah pada kasus gudang.</p>
  <h4>Batas Cakupan</h4><p>Validasi asumsi perencanaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke estimasi parameter Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tingkat konversi hari promosi puncak sebagai asumsi sepanjang tahun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus uji petik barang tanpa pengembalian</h2></summary>

<p><strong>Catatan:</strong> Kajian kasus terpadu inspeksi lot $N=80$ unit ($K=10$ cacat potensial) dengan sampel $n=8$ tanpa pengembalian hingga penyusunan laporan akhir.</p>

  <details>
  <summary><h3>A. Membaca data kajian kasus</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh spesifikasi lot, sampel, dan ambang penerimaan dalam satu blok fakta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan data sebelum perhitungan dimulai.</p>
  <h4>Poin bahasan</h4><p>Lot kiriman $N=80$ unit; skenario mutu buruk memiliki $K=10$ unit cacat ($12{,}5\%$); uji petik $n=8$ tanpa pengembalian; batas terima $X\le 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kajian kasus penerimaan lot menggunakan model hipergeometrik eksak karena pengambilan bersifat merusak atau tanpa pengembalian dengan $n/N = 10\\%$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rasio $f=n/N=8/80=0{,}10$ dan hitung $\\mathrm{FPC}=72/79\\approx 0{,}9114$.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $\\mathrm{FPC}\\approx 0{,}9114$ (varian turun hampir $9\\%$ dibanding binomial), pemakaian model eksak $H(80,10,8)$ sangat disarankan. Latihan: tuliskan dukungan penuh $X$.</p>
  <h4>Batas Cakupan</h4><p>Satu skenario $K=10$ sebagai studi utama.</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh prosedur Bab 1–4 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan binomial hanya karena $n/N$ pas di ambang $10\%$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung distribusi, peluang tolak, dan momen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $P(X=0), P(X=1), P(X=2)$, peluang tolak $P(X\ge 2)$, $E[X]$, dan $\mathrm{Var}(X)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperoleh angka presisi 4 desimal untuk laporan inspeksi.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $H(80,10,8)$: $\binom{80}{8}$ serta suku $k=0,1,2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan eksak memisahkan risiko terima lot cacat $P(X\\le 1)$ dan daya deteksi penolakan $P(X\\ge 2) = 1 - P(X\\le 1)$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $P(X=0)$, $P(X=1)$, lalu $P(\\text{tolak}) = 1 - P(X=0) - P(X=1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil eksak: $P(X=0)\\approx 0{,}3257$; $P(X=1)\\approx 0{,}4135$; $P(X=2)\\approx 0{,}2035$. Peluang terima $P(X\\le 1)\\approx 0{,}7392$; peluang tolak $P(X\\ge 2)\\approx 0{,}2608$. Momen: $E[X]=1{,}00$; $\\mathrm{Var}(X)=8(0{,}125)(0{,}875)(72/79)\\approx 0{,}7975$; $\\mathrm{SD}(X)\\approx 0{,}8930$. Latihan: bandingkan dengan $\\mathrm{Bin}(8;0{,}125)$ pada $k=0$.</p>
  <h4>Batas Cakupan</h4><p>Skenario tunggal $K=10$.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis kesimpulan Bab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan $P(X=2)$ (tepat 2) dari $P(X\ge 2)$ (minimal 2).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan efektivitas uji petik</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah peluang tolak $26{,}08\%$ memadai untuk melindungi mutu pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menarik kesimpulan objektif mengenai kekuatan rencana uji petik $(N=80, n=8, c=1)$.</p>
  <h4>Poin bahasan</h4><p>Dengan peluang lolos $73{,}92\%$, rencana ini masih lemah untuk lot bercacat $12{,}5\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya penolakan $26{,}08\\%$ menunjukkan bahwa hampir tiga dari empat lot bermutu buruk ($K=10$) masih lolos jika batas terima dibiarkan $c=1$ (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dengan aturan ketat $c=0$: peluang tolak naik dari $26{,}08\\%$ menjadi $1 - 0{,}3257 = 67{,}43\\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekomendasi awal: turunkan batas terima menjadi $c=0$ atau naikkan sampel $n$ bila biaya inspeksi memungkinkan. Latihan: jelaskan trade-off jika lot sebenarnya sangat baik ($K=1$).</p>
  <h4>Batas Cakupan</h4><p>Interpretasi keputusan operasional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil eksak dengan rekomendasi praktis.</p>
  <h4>Kesalahan umum</h4><p>Menyebut uji petik sudah 'sangat aman' hanya karena $E[X]=1$ sama dengan ambang $c=1$.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan kajian kasus</h3></summary>
  <p><strong>Catatan:</strong> Merakit temuan A–C menjadi laporan 1 halaman yang rapi dan mudah dibaca pimpinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur laporan: Konteks, Model &amp; Asumsi, Hasil Numerik, Rekomendasi.</p>
  <h4>Poin bahasan</h4><p>Gunakan angka eksak dari B, perbandingan $c=1$ vs $c=0$, dan catatan FPC.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan pemodelan probabilistik yang baik memisahkan fakta data, hasil perhitungan matematis, dan pertimbangan risiko operasional (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan satu tabel ringkasan dan satu kalimat kesimpulan eksekutif di awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kesimpulan eksekutif: 'Rencana uji petik $n=8$ dari lot $80$ dengan batas $c=1$ hanya menolak $26{,}08\\%$ lot bercacat $12{,}5\\%$; menurunkan batas ke $c=0$ menaikkan daya deteksi menjadi $67{,}43\\%$.' Latihan: tambahkan paragraf keterbatasan asumsi pengacakan.</p>
  <h4>Batas Cakupan</h4><p>Format laporan singkat non-grafik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin dokumentasi Bab 15.E.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan daftar rumus panjang tanpa kalimat keputusan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil untuk audit arsip</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan parameter kunci dan keluaran eksak agar dapat dibandingkan dengan lot berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat identitas lot, hash/skrip hitung, serta status evaluasi.</p>
  <h4>Poin bahasan</h4><p>Template baris arsip: ID Lot | $N$ | $n$ | $c$ | $K$ asumsi | $P(\text{terima})$ | $P(\text{tolak})$ | Catatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip uji petik terstandar memungkinkan pemantauan konsistensi pemasok dari waktu ke waktu (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan satu baris baru per pengiriman dengan format 4 desimal seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris arsip: 'LOT-080 | 80 | 8 | 1 | 10 | 0,7392 | 0,2608 | Saran: c=0'. Latihan: siapkan baris pembanding untuk LOT-080 saat $c=0$.</p>
  <h4>Batas Cakupan</h4><p>Catatan arsip tabel.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus menuju estimasi parameter Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengarsipkan hanya hasil 'lulus/tolak' tanpa menyimpan nilai $n$ dan $c$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Menaksir parameter keluarga lanjutan</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan metode momen (MoM) sederhana untuk menaksir $K$ pada hipergeometrik dan $(r,p)$ pada binomial negatif dari data sampel.</p>

  <details>
  <summary><h3>A. Momen sebagai bahan taksiran</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kesamaan momen sampel dan momen teoretis untuk memperoleh taksiran awal parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip dasar metode momen secara ringkas dan intuitif.</p>
  <h4>Poin bahasan</h4><p>Samakan $\bar{x}$ dengan $E[X]$ (1 parameter) atau $(\bar{x}, s^2)$ dengan $(E[X], \mathrm{Var}(X))$ (2 parameter).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode momen (method of moments) menaksir parameter dengan menyamakan momen populasi teoretis terhadap momen sampel yang teramati (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $\\bar{x}$ dan $s^2$ sampel; (2) tulis rumus $E$ dan $\\mathrm{Var}$ model; (3) selesaikan untuk parameter tak diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Hipergeometrik ($N,n$ diketahui): $\\bar{x} = nK/N \\implies \\hat{K} = N\\bar{x}/n$. Binomial negatif ($Y$): $p = \\mu_Y/\\sigma^2$ dan $r = \\mu_Y^2/(\\sigma^2-\\mu_Y)$. Latihan: tulis rumus MoM untuk $p$ pada $\\mathrm{Geom}_T(p)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya metode momen pengantar; estimasi kemungkinan maksimum (MLE) formal berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Memakai rumus momen Bab 3 dan Bab 8.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus momen konvensi $T$ dengan rata-rata data konvensi $Y$.</p>
  </details>

  <details>
  <summary><h3>B. Contoh taksiran hipergeometrik</h3></summary>
  <p><strong>Catatan:</strong> Menaksir jumlah item bertanda $K$ di populasi terbatas $N=100$ dari sampel $n=20$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\hat{K}$ dan membulatkannya ke bilangan bulat terdekat yang valid.</p>
  <h4>Poin bahasan</h4><p>Dari beberapa uji petik berulang (atau satu sampel $x=3{,}2$ rata-rata) pada $N=100, n=20$: $\hat{K} = N\bar{x}/n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pemodelan populasi terbatas, estimator $\\hat{K} = N(\\bar{X}/n)$ tak bias untuk jumlah sukses sejati $K$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\\hat{K}=N\\bar{x}/n$, lalu periksa batas $0\\le \\hat{K}\\le N$ dan bulatkan ke bilangan bulat terdekat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $N=100, n=20$, dan rata-rata teramati $\\bar{x}=3{,}2$ unit cacat per sampel: $\\hat{K} = 100 \\times (3{,}2/20) = 16$ unit cacat di populasi. Latihan: taksir $\\hat{K}$ bila $\\bar{x}=2{,}7$ dan bulatkan secara wajar.</p>
  <h4>Batas Cakupan</h4><p>Estimasi titik tunggal; selang kepercayaan hipergeometrik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3.A ke aplikasi estimasi ukuran populasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah $\hat{K}$ melebihi $N$ akibat kesalahan ketik $\bar{x} \gt n$.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa kecocokan taksiran binomial negatif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode momen pada data overdispersi konvensi kegagalan $Y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $(\hat{p}, \hat{r})$ dari $(\bar{y}, s^2)$ dan memeriksa syarat $s^2 \gt \bar{y}$.</p>
  <h4>Poin bahasan</h4><p>Data kegagalan: rata-rata $\bar{y}=6{,}0$, varian sampel $s^2=15{,}0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator momen binomial negatif hanya menghasilkan parameter sah ($0 \\lt \\hat{p} \\lt 1$ dan $\\hat{r} \\gt 0$) apabila sampel menunjukkan overdispersi $s^2 \\gt \\bar{y}$ (Bertsekas &amp; Tsitsiklis, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek $s^2 \\gt \\bar{y}$; hitung $\\hat{p}=\\bar{y}/s^2$ dan $\\hat{r}=\\bar{y}^2/(s^2-\\bar{y})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena $15{,}0 \\gt 6{,}0$: $\\hat{p}=6{,}0/15{,}0=0{,}40$ dan $\\hat{r}=36/9=4{,}0$. Cek balik: $E[Y]=4(0{,}6)/0{,}4=6{,}0$ dan $\\mathrm{Var}(Y)=4(0{,}6)/0{,}16=15{,}0$. Eksak cocok! Latihan: hitung untuk $\\bar{y}=4{,}0, s^2=10{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya kasus $s^2 \gt \bar{y}$; saat $s^2 \le \bar{y}$ sarankan kembali ke Poisson atau binomial.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sistem persamaan Bab 8.E.</p>
  <h4>Kesalahan umum</h4><p>Meneruskan perhitungan $\hat{r}$ saat $s^2 \lt \bar{y}$ sehingga memperoleh angka negatif tak bermakna.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan parameter terpilih</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah hasil MoM bulat/pecahan layak dipakai dalam model diskrit baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan pembulatan $\hat{r}$ atau penyesuaian $\hat{p}$ bila dibutuhkan $r$ bulat.</p>
  <h4>Poin bahasan</h4><p>Bila $\hat{r}$ pecahan (misal $3{,}7$), bandingkan $r=3$ dan $r=4$ dengan menyesuaikan $\hat{p}=r/(r+\bar{y})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena model binomial negatif waktu tunggu klasik mensyaratkan $r$ bulat positif, pembulatan $\\hat{r}$ perlu disertai pembaruan $\\hat{p}$ agar rata-rata sampel tetap tepat terjaga (Feller, 1968).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $p(r) = r/(r+\\bar{y})$ untuk kandidat bulat di sekitar $\\hat{r}$, lalu bandingkan variannya terhadap $s^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\\bar{y}=6{,}0$ dan $\\hat{r}=3{,}7$: kandidat $r=4$ memberi $p=4/10=0{,}40$ dan $\\mathrm{Var}=15{,}0$; kandidat $r=3$ memberi $p=3/9\\approx 0{,}333$ dan $\\mathrm{Var}=18{,}0$. Jika $s^2=15{,}6$, $r=4$ jelas lebih dekat. Latihan: uji untuk $\\bar{y}=6{,}0, s^2=17{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan praktis pemodelan awal.</p>
  <h4>Keterkaitan</h4><p>Menutup keterkaitan antara momen teoretis dan model empiris.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\hat{r}$ tanpa menyesuaikan $\hat{p}$ sehingga rata-rata model bergeser dari data.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat nilai taksiran dalam kartu model</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan taksiran awal beserta ukuran sampel dan peringatan keterbatasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan parameter taksiran agar tidak disalahartikan sebagai nilai sejati.</p>
  <h4>Poin bahasan</h4><p>Cantumkan label 'taksiran awal (MoM)', ukuran sampel, momen asal, dan catatan asumsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Menandai taksiran titik sebagai hasil sampel mencegah pengguna mengabaikan ketidakpastian estimasi saat mengambil keputusan lanjutan (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis: Keluarga, $\\hat{\\theta}$, sumber $(\\bar{x}, s^2)$, $n$, dan tanggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kartu: '$\\mathrm{NB}_Y(\\hat{r}=4, \\hat{p}=0{,}40)$ — taksiran MoM dari $\\bar{y}=6{,}0, s^2=15{,}0$. Catatan: evaluasi ulang jika data bertambah.' Latihan: tulis kartu taksiran untuk contoh hipergeometrik subbab B.</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan akhir Cabang 02 ke pengantar Inferensi Statistik di buku lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\hat{p}=0{,}40$ tanpa keterangan bahwa angka itu berasal dari sampel.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa parameter akhir dan penutup buku</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan audit akhir konsistensi seluruh parameter sebelum melangkah ke Cabang 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kesiapan konsep diskrit lanjutan sebelum beralih ke variabel acak kontinu.</p>
  <h4>Poin bahasan</h4><p>Cek 3 keluarga (hipergeometrik, multinomial, binomial negatif), batas dukungan, dan transisi ke Buku 12 (variabel acak kontinu).</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi parameter akhir menutup rangkaian sebaran diskrit lanjutan dan menyiapkan transisi konseptual dari massa peluang diskrit $p(x)$ menuju kerapatan kontinu $f(x)$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa: apakah Anda dapat menjelaskan perbedaan $H$, $\\mathrm{Mult}$, dan $\\mathrm{NB}$ masing-masing dalam satu kalimat tanpa melihat tabel?</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan akhir: $H(N,K,n)$ untuk tanpa pengembalian; $\\mathrm{Mult}(n;\\mathbf{p})$ untuk $k\\ge 3$ kategori independen; $\\mathrm{NB}(r,p)$ untuk menunggu $r$ sukses independen. Latihan: tuliskan satu pertanyaan dunia nyata baru yang tidak bisa dijawab oleh distribusi diskrit (misal waktu tunggu kontinu dalam detik).</p>
  <h4>Batas Cakupan</h4><p>Penutup buku; tidak membahas integral PDF kontinu.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 11 (akhir Cabang 02) ke Buku 12 (awal Cabang 03: Variabel Acak Kontinu dan Bersama).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus $\sum p(x)=1$ dan $P(X=x)$ tetap sama persis pada variabel kontinu.</p>
  </details>

</details>

<h2>Daftar Rujukan</h2>
<ol>
  <li>Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific.</li>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC.</li>
  <li>Feller, W. (1968). <em>An Introduction to Probability Theory and Its Applications</em> (Vol. 1, 3rd ed.). Wiley.</li>
  <li>Grinstead, C. M., &amp; Snell, J. L. (2012). <em>Introduction to Probability</em> (2nd rev. ed.). American Mathematical Society.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (10th ed.). Pearson.</li>
</ol>
