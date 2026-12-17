<h1>Representasi Graf: Matriks dan Daftar Ketetanggaan</h1>

<p><strong>Bidang:</strong> 01. Matematika<br>
<strong>Cabang:</strong> 06. Matematika Diskrit<br>
<strong>Rumpun:</strong> 04. Teori Graf Dasar<br>
<strong>Buku:</strong> Blueprint Buku 18</p>

<p><strong>Batas Cakupan:</strong> merepresentasikan graf dengan matriks adjasensi, daftar ketetanggaan, dan matriks insidensi; definisi serta terminologi menjadi milik Buku 17, teori matriks lanjut termasuk nilai eigen menjadi milik cabang Aljabar, penelusuran berbasis representasi menjadi milik Buku 28.</p>

<h2>Daftar Bab Buku 18</h2>

<details>
<summary><h2>Bab 1: Pilihan representasi</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan tiga cara baku merepresentasikan graf $G=(V,E)$ agar dapat disimpan, dibaca, dan diolah tanpa bergantung pada gambar.</p>
  <details>
  <summary><h3>A. Matriks ketetanggaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal ide matriks persegi $A=[a_{ij}]$ berukuran $|V|\times|V|$ untuk mencatat pasangan simpul bertetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan arti baris, kolom, dan isi sel $(i,j)$ pada matriks ketetanggaan.</p>
  <h4>Poin bahasan</h4><p>Urutan simpul $(v_1,\dots,v_n)$; ukuran $n\times n$; entri biner $0$/$1$ untuk graf sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana $G=(V,E)$ dengan $|V|=n$, matriks ketetanggaan $A=[a_{ij}]$ berukuran $n\times n$ memenuhi $a_{ij}=1$ jika $\{v_i,v_j\}\in E$ dan $a_{ij}=0$ jika tidak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan urutan baku simpul $v_1,\dots,v_n$. 2) Buat tabel $n\times n$. 3) Isi sel $(i,j)$ dengan $1$ bila ada sisi antara $v_i$ dan $v_j$, selainnya $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf jalur $P_3$ dengan simpul $(a,b,c)$ dan sisi $\{a,b\},\{b,c\}$ memiliki baris $a:[0,1,0]$, $b:[1,0,1]$, $c:[0,1,0]$. <strong>Latihan:</strong> Berapa ukuran matriks ketetanggaan dan banyak sel bernilai $1$ untuk graf segitiga $K_3$? <strong>Kunci:</strong> Ukuran $3\times 3$ ($9$ sel total) dengan $6$ sel bernilai $1$ (setiap dari $3$ sisi dicatat dua kali).</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konsep matriks adjasensi; operasi aljabar lanjut seperti nilai eigen dibahas di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar rinci matriks ketetanggaan pada Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tidak menetapkan urutan simpul terlebih dahulu sehingga posisi baris dan kolom membingungkan pembaca.</p>
  </details>
  <details>
  <summary><h3>B. Daftar ketetanggaan</h3></summary>
  <p><strong>Catatan:</strong> Mengenal daftar ketetanggaan $Adj$ sebagai larik berisi himpunan tetangga langsung untuk setiap simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan representasi daftar ketetanggaan dari deskripsi simpul dan sisi graf.</p>
  <h4>Poin bahasan</h4><p>Satu baris per simpul; pencatatan simpul tetangga; jumlah total entri $2|E|$ pada graf tak berarah.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar ketetanggaan graf $G=(V,E)$ terdiri atas $|V|$ daftar $Adj[v]$; untuk setiap $v\in V$, $Adj[v]$ memuat seluruh simpul $u$ yang terhubung langsung dengan $v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan semua simpul pada kolom kiri. 2) Untuk tiap simpul $v$, telusuri semua sisi yang menyentuh $v$. 3) Tuliskan simpul ujung lawannya dalam $Adj[v]$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $P_3$ dengan sisi $\{a,b\},\{b,c\}$: $a:[b]$, $b:[a,c]$, $c:[b]$. Total entri tetangga $=1+2+1=4=2|E|$. <strong>Latihan:</strong> Susun daftar ketetanggaan graf siklus $C_4$ dengan sisi $\{1,2\},\{2,3\},\{3,4\},\{4,1\}$ dan cek total entrinya. <strong>Kunci:</strong> $1:[2,4]$, $2:[1,3]$, $3:[2,4]$, $4:[1,3]$. Total entri $=8=2\times 4$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur data konseptual; implementasi pointer/memori bahasa pemrograman dibahas di Ilmu Komputer. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembahasan daftar ketetanggaan lengkap pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan $a$ di daftar $Adj[b]$ ketika sudah menuliskan $b$ di daftar $Adj[a]$ pada graf tak berarah.</p>
  </details>
  <details>
  <summary><h3>C. Matriks insidensi</h3></summary>
  <p><strong>Catatan:</strong> Mengenal matriks insidensi $M=[m_{ij}]$ berukuran $|V|\times|E|$ yang memetakan keterkaitan simpul dengan sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan peran baris (simpul) dan kolom (sisi) pada matriks insidensi.</p>
  <h4>Poin bahasan</h4><p>Penamaan sisi $e_1,\dots,e_m$; ukuran $n\times m$; arti $m_{ij}=1$ bila sisi $e_j$ menyentuh simpul $v_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf tak berarah $G=(V,E)$ dengan $|V|=n$ dan $|E|=m$, matriks insidensi $M=[m_{ij}]$ berukuran $n\times m$ bernilai $1$ bila sisi $e_j$ bersisian dengan simpul $v_i$, dan $0$ selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beri label simpul $v_1,\dots,v_n$ dan sisi $e_1,\dots,e_m$. 2) Buat tabel $n\times m$. 3) Pada kolom $e_j$, beri nilai $1$ pada dua simpul ujungnya (atau satu simpul bila gelang).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $P_3$ dengan $e_1=\{a,b\}, e_2=\{b,c\}$: baris $a:[1,0]$, $b:[1,1]$, $c:[0,1]$. <strong>Latihan:</strong> Berapa ukuran matriks insidensi graf $K_4$ ($4$ simpul, $6$ sisi) dan berapa banyak angka $1$ pada tiap kolom? <strong>Kunci:</strong> Ukuran $4\times 6$ ($24$ sel). Karena $K_4$ sederhana, setiap kolom memiliki tepat $2$ angka $1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan insidensi graf dasar; pemodelan graf dual atau hipergraf berada di luar cakupan buku ini. <strong>Sumber:</strong> Diestel (2005), <em>Graph Theory</em> (ed. ke-3), Bab 1.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan pembahasan mendalam matriks insidensi pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menukar dimensi baris dan kolom menjadi $|E|\times|V|$ sehingga tidak sesuai konvensi baku $|V|\times|E|$.</p>
  </details>
  <details>
  <summary><h3>D. Memilih cara yang sesuai</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kualitatif kapan matriks ketetanggaan, daftar ketetanggaan, atau matriks insidensi paling tepat dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih satu representasi yang efisien berdasarkan kerapatan sisi dan jenis pertanyaan graf.</p>
  <h4>Poin bahasan</h4><p>Cek keberadaan sisi ($O(1)$ pada matriks); enumerasi tetangga (hemat pada daftar); analisis sisi spesifik (matriks insidensi).</p>
  <h4>Definisi &amp; notasi</h4><p>Graf disebut jarang (*sparse*) jika $|E|\ll |V|^2$ dan rapat (*dense*) jika $|E|$ mendekati $|V|^2$ (untuk graf sederhana tak berarah, $|E|_{\max}=\binom{|V|}{2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Perkirakan rasio $|E|$ terhadap $|V|^2$. 2) Identifikasi operasi utama (cek sisi cepat vs telusur tetangga vs identifikasi sisi ganda). 3) Pilih representasi yang paling cocok.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jaringan jalan antarkota ($|V|=1000$, tiap kota terhubung ke $4$ kota lain, $|E|=2000$) jauh lebih hemat disimpan dengan daftar ketetanggaan daripada matriks $1000\times 1000$. <strong>Latihan:</strong> Pilih representasi paling sesuai untuk graf sederhana dengan $6$ simpul dan $14$ sisi (hampir lengkap) yang sering menanyakan apakah $\{u,v\}\in E$. <strong>Kunci:</strong> Matriks ketetanggaan $6\times 6$, karena graf sangat rapat ($14$ dari maksimal $15$ sisi) dan cek ketetanggaan langsung di sel $(u,v)$.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan berbasis kebutuhan representasi statis; detail analisis algoritma BFS/DFS menjadi milik Buku 28. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kuantitatif ukuran penyimpanan di Bab 6 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan matriks ketetanggaan untuk graf sangat jarang berukuran ribuan simpul sehingga sebagian besar sel berisi $0$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun tabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan terpadu menyusun ketiga tabel representasi dari satu graf kecil yang sama untuk membandingkan bentuknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonstruksi tabel matriks ketetanggaan, daftar, dan insidensi secara konsisten dari satu graf.</p>
  <h4>Poin bahasan</h4><p>Konsistensi label simpul dan sisi; pencocokan total sisi di ketiga representasi; kerapian penulisan tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga representasi sah untuk graf yang sama harus menyepakati nilai $|V|$, $|E|$, dan himpunan pasangan simpul yang bertetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat daftar $V$ dan $E$ secara eksplisit. 2) Susun daftar ketetanggaan. 3) Susun matriks ketetanggaan. 4) Beri label sisi lalu susun matriks insidensi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf $G$ dengan $V=\{1,2,3\}$ dan $E=\{e_1=\{1,2\}, e_2=\{2,3\}\}$: daftar $1:[2], 2:[1,3], 3:[2]$; matriks $A$ berisikan $a_{12}=a_{21}=a_{23}=a_{32}=1$; insidensi $M$ berisikan kolom $e_1=[1,1,0]^T, e_2=[0,1,1]^T$. <strong>Latihan:</strong> Susun daftar ketetanggaan untuk $V=\{p,q,r,s\}$ dan $E=\{\{p,q\},\{p,r\},\{r,s\}\}$, lalu hitung ukuran $A$ dan $M$. <strong>Kunci:</strong> $p:[q,r]$, $q:[p]$, $r:[p,s]$, $s:[r]$. Ukuran $A$ adalah $4\times 4$ dan ukuran $M$ adalah $4\times 3$.</p>
  <h4>Batas Cakupan</h4><p>Latihan penyusunan manual untuk graf kecil ($|V|\le 5$). <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman awal sebelum pendalaman tiap representasi di Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan satu simpul terpencil dari tabel matriks ketetanggaan atau daftar sehingga $|V|$ berkurang.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan cepat kebenaran isi sel dasar melalui penghitungan total angka $1$ pada tiap representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi salah ketik sel $0$/$1$ menggunakan invarian jumlah entri.</p>
  <h4>Poin bahasan</h4><p>Jumlah entri $1$ pada $A$ graf sederhana $=2|E|$; jumlah entri $Adj = 2|E|$; jumlah entri $1$ pada $M = 2|E|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana tak berarah dengan $|E|$ sisi: $\sum_{i,j} a_{ij} = 2|E|$, $\sum_v |Adj[v]| = 2|E|$, dan $\sum_{i,j} m_{ij} = 2|E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $|E|$ dari daftar sisi. 2) Jumlahkan seluruh entri $1$ (atau panjang daftar). 3) Pastikan nilainya sama persis dengan $2|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $K_4$ ($|E|=6$), total angka $1$ pada matriks ketetanggaan, total entri daftar, dan total angka $1$ pada matriks insidensi semuanya harus $12$. <strong>Latihan:</strong> Sebuah tabel matriks ketetanggaan graf sederhana dengan $5$ sisi memiliki total $9$ angka $1$. Apa kesimpulan Anda? <strong>Kunci:</strong> Pasti ada kesalahan isi sel (hilang $1$ angka $1$ atau salah simetri), sebab jumlah angka $1$ pada graf sederhana wajib genap dan bernilai $2\times 5 = 10$.</p>
  <h4>Batas Cakupan</h4><p>Audit invarian jumlah entri khusus untuk graf sederhana tak berarah. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka detail konstruksi matriks ketetanggaan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah angka $1$ pada matriks ketetanggaan graf tak berarah sama dengan $|E|$ alih-alih $2|E|$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Matriks ketetanggaan</h2></summary>
<p><strong>Catatan:</strong> Membahas tata cara penyusunan matriks ketetanggaan $A=[a_{ij}]$ secara cermat untuk graf sederhana tak berarah.</p>
  <details>
  <summary><h3>A. Baris dan kolom simpul</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pengindeksan baris $i$ dan kolom $j$ dengan urutan simpul yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memberi label baris dan kolom matriks ketetanggaan secara baku dan konsisten.</p>
  <h4>Poin bahasan</h4><p>Pengurutan abjad atau angka $v_1,\dots,v_n$; korespondensi satu-ke-satu indeks baris dan kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks ketetanggaan $A$ bergantung pada pemesanan (*ordering*) simpul $L=(v_1,v_2,\dots,v_n)$; mengubah urutan $L$ akan mempermutasi baris dan kolom sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Urutkan semua simpul secara alfabetis atau numerik naik. 2) Gunakan urutan yang sama persis untuk judul baris (atas ke bawah) dan judul kolom (kiri ke kanan). 3) Cantumkan urutan tersebut di dekat matriks.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $V=\{b,d,a,c\}$, tetapkan urutan baku $(a,b,c,d)$ untuk baris $1..4$ maupun kolom $1..4$. <strong>Latihan:</strong> Mengapa urutan $(a,b,c)$ pada baris tidak boleh dipasangkan dengan urutan $(c,b,a)$ pada kolom? <strong>Kunci:</strong> Karena sel diagonal $(1,1)$ akan mewakili pasangan $(a,c)$, bukan $(a,a)$, sehingga merusak sifat diagonal nol dan simetri matriks.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada urutan label simpul; isomorfisme antarpermutasi matriks dibahas di Buku 19. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Dasar mutlak sebelum mengisi entri $0$/$1$ pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menulis urutan baris menaik namun urutan kolom mengikuti urutan gambar secara acak.</p>
  </details>
  <details>
  <summary><h3>B. Isi nol atau satu</h3></summary>
  <p><strong>Catatan:</strong> Aturan penentuan nilai $a_{ij}\in\{0,1\}$ untuk setiap pasangan simpul pada graf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengisi seluruh sel $A$ secara akurat tanpa salah menandai sisi.</p>
  <h4>Poin bahasan</h4><p>Aturan $a_{ij}=1 \iff \{v_i,v_j\}\in E$; diagonal $a_{ii}=0$; pengisian bertahap per baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana tak berarah tanpa gelang dan tanpa sisi ganda, $a_{ij}=1$ bila terdapat sisi antara $v_i$ dan $v_j$, dan $a_{ij}=0$ bila tidak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Isi diagonal utama dengan $0$. 2) Untuk tiap pasangan $i\lt j$, cek apakah $\{v_i,v_j\}\in E$. 3) Tulis nilai yang sama pada $(i,j)$ dan $(j,i)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika sisi graf hanya $\{v_1,v_3\}$, maka $a_{13}=a_{31}=1$ dan seluruh sel lainnya bernilai $0$. <strong>Latihan:</strong> Pada graf sederhana $4$ simpul dengan sisi $\{1,2\},\{2,4\}$, sebutkan semua indeks $(i,j)$ yang bernilai $1$. <strong>Kunci:</strong> $(1,2),(2,1),(2,4),$ dan $(4,2)$; $12$ sel sisanya bernilai $0$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk graf sederhana; kasus gelang dan sisi ganda diulas di Bab 3B. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar contoh graf kecil Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka $1$ pada sel diagonal $a_{ii}$ untuk simpul sederhana yang tidak memiliki gelang.</p>
  </details>
  <details>
  <summary><h3>C. Contoh graf kecil</h3></summary>
  <p><strong>Catatan:</strong> Pengerjaan lengkap satu graf sederhana $4$ simpul dari daftar sisi hingga tabel matriks ketetanggaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun tabel matriks ketetanggaan utuh untuk graf sederhana berukuran $4$–$5$ simpul.</p>
  <h4>Poin bahasan</h4><p>Graf $4$ simpul $5$ sisi; pemetaan tiap sisi ke dua sel; pembacaan balik sisi dari matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sisi tak berarah $e=\{v_i,v_j\}$ dengan $i\ne j$ menghasilkan tepat dua entri bernilai $1$ pada matriks $A$, yaitu di posisi $(i,j)$ dan $(j,i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan simpul dan sisi. 2) Siapkan matriks nol $n\times n$. 3) Ubah pasangan $(i,j)$ dan $(j,i)$ menjadi $1$ untuk setiap sisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf dengan $V=\{a,b,c,d\}$ dan $E=\{\{a,b\},\{a,c\},\{b,c\},\{b,d\},\{c,d\}\}$ (graf $K_4$ minus $\{a,d\}$) memiliki baris $a:[0,1,1,0]$, $b:[1,0,1,1]$, $c:[1,1,0,1]$, $d:[0,1,1,0]$. <strong>Latihan:</strong> Dari matriks baris $1:[0,1,0,1]$, $2:[1,0,1,0]$, $3:[0,1,0,1]$, $4:[1,0,1,0]$, tuliskan himpunan sisi $E$ graf tersebut. <strong>Kunci:</strong> $E=\{\{1,2\},\{1,4\},\{2,3\},\{3,4\}\}$ (graf siklus $C_4$).</p>
  <h4>Batas Cakupan</h4><p>Graf sederhana berderajat kecil sebagai latihan dasar representasi. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 2A–B sebelum pemeriksaan akurasi Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Membaca dua sisi berbeda $\{a,b\}$ dan $\{b,a\}$ sebagai dua sisi ganda saat merekonstruksi graf dari matriks.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Uji keabsahan matriks ketetanggaan graf sederhana dengan tiga syarat wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memvalidasi bahwa suatu tabel biner sah sebagai matriks ketetanggaan graf sederhana.</p>
  <h4>Poin bahasan</h4><p>Syarat persegi $n\times n$; diagonal seluruhnya $0$; simetris $a_{ij}=a_{ji}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks biner $A$ merepresentasikan graf sederhana tak berarah jika dan hanya jika: (1) persegi $n\times n$, (2) $a_{ii}=0$ untuk semua $i$, dan (3) $a_{ij}=a_{ji}$ untuk semua $i,j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek ukuran baris $=$ kolom. 2) Periksa setiap elemen diagonal bernilai $0$. 3) Bandingkan segitiga atas terhadap segitiga bawah ($a_{ij}$ vs $a_{ji}$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks dengan baris $1:[0,1,0]$, $2:[0,0,1]$, $3:[0,1,0]$ tidak sah untuk graf tak berarah karena $a_{12}=1 \ne a_{21}=0$. <strong>Latihan:</strong> Apakah matriks $A$ dengan baris $1:[0,1,1]$, $2:[1,1,0]$, $3:[1,0,0]$ dapat mewakili graf sederhana? Jelaskan. <strong>Kunci:</strong> Tidak, karena $a_{22}=1$ menunjukkan adanya gelang pada simpul $2$, sehingga bukan graf sederhana.</p>
  <h4>Batas Cakupan</h4><p>Validasi struktural dasar sebelum masuk ke kasus graf khusus. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2C dengan Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek simetri tanpa memeriksa diagonal utama sehingga gelang tersembunyi lolos pemeriksaan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Prosedur audit sel-demi-sel dengan menghitung jumlah segitiga atas lalu mengalikannya dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menemukan cepat posisi sel yang terlewat atau tertukar pada matriks $A$.</p>
  <h4>Poin bahasan</h4><p>Penghitungan pasangan unik $(i\lt j)$; uji silang jumlah baris vs derajat; pencocokan total sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak sisi $|E|$ pada graf sederhana sama dengan jumlah seluruh angka $1$ di segitiga atas matriks ($i\lt j$), yaitu $\sum_{i=1}^{n}\sum_{j=i+1}^{n} a_{ij} = |E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung angka $1$ hanya pada segitiga atas ($i\lt j$). 2) Pastikan sama dengan $|E|$. 3) Pastikan tiap entri segitiga bawah sama dengan cerminannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf $K_4$ minus $\{a,d\}$ (Bab 2C), segitiga atas berisi: $a_{12}=1, a_{13}=1, a_{23}=1, a_{24}=1, a_{34}=1$ (total $5=|E|$). <strong>Latihan:</strong> Sebuah graf sederhana $5$ simpul memiliki jumlah $1$ di segitiga atas sebesar $7$. Berapa $|E|$ dan berapa jumlah semua sel matriks bernilai $1$? <strong>Kunci:</strong> $|E|=7$ dan jumlah seluruh sel bernilai $1$ adalah $2\times 7 = 14$ (dari $25$ sel total).</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan untuk graf sederhana tak berarah tanpa gelang. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka sifat-sifat matriks ketetanggaan pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Ikut menjumlahkan elemen diagonal ke dalam segitiga atas saat memeriksa $|E|$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sifat matriks ketetanggaan</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi sifat simetri, diagonal utama untuk gelang, dan multigraf pada matriks ketetanggaan.</p>
  <details>
  <summary><h3>A. Simetris pada graf tak berarah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dan membuktikan sifat $A = A^T$ untuk setiap graf tak berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan alasan matriks ketetanggaan graf tak berarah selalu simetris terhadap diagonal utama.</p>
  <h4>Poin bahasan</h4><p>Definisi transpos $A^T$; arti $\{v_i,v_j\}=\{v_j,v_i\}$; penghematan pencatatan cukup setengah segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks $A$ disebut simetris bila $a_{ij}=a_{ji}$ untuk setiap $1\le i,j\le n$ (ekuivalen $A=A^T$). Pada graf tak berarah, sisi $\{v_i,v_j\}$ sama dengan $\{v_j,v_i\}$, sehingga $A$ wajib simetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Lipat matriks secara imajiner sepanjang diagonal utama. 2) Pastikan setiap pasangan cermin $(i,j)$ dan $(j,i)$ sama persis. 3) Jika berbeda, tandai sebagai kesalahan atau graf berarah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada segitiga $K_3$, baris $1:[0,1,1]$, $2:[1,0,1]$, $3:[1,1,0]$ memenuhi $a_{12}=a_{21}=1$, $a_{13}=a_{31}=1$, $a_{23}=a_{32}=1$. <strong>Latihan:</strong> Lengkapi bagian segitiga bawah matriks simetris berikut jika segitiga atasnya $a_{12}=1, a_{13}=0, a_{14}=1, a_{23}=1, a_{24}=0, a_{34}=1$. <strong>Kunci:</strong> $a_{21}=1, a_{31}=0, a_{41}=1, a_{32}=1, a_{42}=0, a_{43}=1$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada graf tak berarah; graf berarah dibahas terpisah pada Bab 9. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Memperdalam pengamatan simetri dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai cermin secara tertukar baris ke kolom bersebelahan saat matriks berukuran $n\ge 5$.</p>
  </details>
  <details>
  <summary><h3>B. Diagonal untuk gelang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi pengisian diagonal $a_{ii}$ bila graf memiliki gelang (*self-loop*) serta pengaruhnya pada rumus derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mencatat gelang pada matriks ketetanggaan secara konsisten sesuai konvensi yang dipilih.</p>
  <h4>Poin bahasan</h4><p>Gelang $\{v_i,v_i\}$; konvensi Rosen ($a_{ii}=1$) vs konvensi derajat ($a_{ii}=2$); rumus derajat masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua konvensi umum untuk satu gelang di $v_i$: (1) Konvensi Rosen: tulis $a_{ii}=1$, sehingga $\deg(v_i)=\sum_{j\ne i} a_{ij} + 2a_{ii}$. (2) Konvensi jumlah derajat: tulis $a_{ii}=2$, sehingga $\deg(v_i)=\sum_{j=1}^n a_{ij}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu konvensi dan nyatakan eksplisit di atas matriks. 2) Untuk setiap gelang di $v_i$, tambahkan $1$ (Rosen) atau $2$ (derajat) pada $a_{ii}$. 3) Gunakan rumus derajat yang sesuai konvensi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Simpul $a$ punya satu sisi ke $b$ dan satu gelang di $a$. Konvensi Rosen: $a_{11}=1, a_{12}=1 \Rightarrow \deg(a)=1+2(1)=3$. Konvensi derajat: $a_{11}=2, a_{12}=1 \Rightarrow \deg(a)=2+1=3$. <strong>Latihan:</strong> Simpul $v_2$ memiliki sisi ke $v_1$ dan $v_3$, serta $2$ gelang pada dirinya sendiri. Tuliskan $a_{22}$ dan $\deg(v_2)$ menurut kedua konvensi. <strong>Kunci:</strong> Konvensi Rosen: $a_{22}=2$, $\deg(v_2)=(1+1)+2(2)=6$. Konvensi derajat: $a_{22}=4$, $\deg(v_2)=1+1+4=6$.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan konvensi untuk pseudograf; selalu nyatakan konvensi yang digunakan agar tidak ambigu. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan saat menghitung derajat dari matriks di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis $a_{ii}=1$ untuk gelang lalu menjumlah baris langsung dan mendapat derajat kurang $1$ dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan matriks ketetanggaan graf sederhana, multigraf (sisi ganda), dan pseudograf (gelang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan ketiga jenis graf hanya dari nilai entri matriks ketetanggaannya.</p>
  <h4>Poin bahasan</h4><p>Rentang nilai entri $\{0,1\}$ vs bilangan bulat $\ge 2$; ada tidaknya entri diagonal tak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A$ simetris: graf sederhana memiliki $a_{ij}\in\{0,1\}$ dan $a_{ii}=0$; multigraf tanpa gelang boleh memiliki $a_{ij}\ge 2$ ($i\ne j$) dengan $a_{ii}=0$; pseudograf boleh memiliki $a_{ii}\gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah ada entri $a_{ij}\gt 1$ untuk $i\ne j$ (sisi ganda). 2) Periksa apakah ada $a_{ii}\gt 0$ (gelang). 3) Klasifikasikan jenis graf.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks dengan baris $1:[0,2]$, $2:[2,0]$ adalah multigraf ($2$ sisi sejajar antara $v_1$ dan $v_2$), sedangkan $1:[1,1]$, $2:[1,0]$ (konvensi Rosen) adalah pseudograf. <strong>Latihan:</strong> Klasifikasikan graf dengan matriks simetris baris $1:[0,1,3]$, $2:[1,0,1]$, $3:[3,1,0]$. <strong>Kunci:</strong> Multigraf tanpa gelang, karena diagonal semuanya $0$ tetapi $a_{13}=a_{31}=3$ menunjukkan $3$ sisi sejajar.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi berbasis matriks ketetanggaan tanpa membahas multigraf berarah (dibahas singkat di Bab 9). <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan definisi Buku 17 dengan pola angka pada matriks.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap angka $2$ pada matriks selalu berarti gelang, padahal bila berada di luar diagonal artinya ada $2$ sisi sejajar.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Uji kewajaran matriks multigraf dan pseudograf memakai lemma jabat tangan (jumlah semua derajat genap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi ketidakkonsistenan data sisi pada matriks graf umum.</p>
  <h4>Poin bahasan</h4><p>Trace $\mathrm{tr}(A)=\sum a_{ii}$; jumlah entri luar diagonal; konfirmasi $2|E|$ genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam konvensi jumlah derajat ($a_{ii}=2$ per gelang), $\sum_{i,j} a_{ij} = 2|E|$ selalu genap; dalam konvensi Rosen ($a_{ii}=1$ per gelang), $\sum_{i,j} a_{ij} + \mathrm{tr}(A) = 2|E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah semua entri di $A$. 2) Jika memakai konvensi Rosen, tambahkan kembali $\mathrm{tr}(A)$. 3) Pastikan hasilnya genap dan sama dengan $2|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada contoh Bab 3B ($a_{11}=1, a_{12}=1, a_{21}=1, a_{22}=0$, konvensi Rosen): total entri $=3$, $\mathrm{tr}(A)=1$, sehingga $3+1=4=2|E|$ ($|E|=2$: satu sisi dan satu gelang). <strong>Latihan:</strong> Sebuah pseudograf memakai konvensi Rosen dengan $2$ simpul: $a_{11}=1, a_{12}=1, a_{21}=1, a_{22}=1$. Hitung $|E|$. <strong>Kunci:</strong> Total entri $=4$, $\mathrm{tr}(A)=2$, maka $2|E|=4+2=6 \Rightarrow |E|=3$ (satu sisi biasa dan dua gelang).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk graf tak berarah. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung ke Bab 7 (Derajat dari representasi).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan $\mathrm{tr}(A)$ pada konvensi Rosen sehingga $|E|$ tampak seperti bilangan pecahan.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mencatat dimensi $|V|\times|V|$ dan rentang nilai sel matriks ketetanggaan sebagai metadata arsip graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan spesifikasi ukuran dan tipe isi matriks secara ringkas dan jelas.</p>
  <h4>Poin bahasan</h4><p>Dimensi $n\times n$; jumlah total sel $n^2$; catatan tipe (sederhana/multigraf/konvensi gelang).</p>
  <h4>Definisi &amp; notasi</h4><p>Metadata matriks ketetanggaan memuat: (1) $|V|=n$, (2) ukuran $n\times n$ ($n^2$ sel), (3) urutan simpul, dan (4) konvensi entri (biner atau hitungan sisi/gelang).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $|V|$ dan $n^2$. 2) Cantumkan urutan label simpul. 3) Catat sifat graf (tak berarah, ada/tidaknya gelang).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Contoh catatan: 'Matriks $A$ ukuran $5\times 5$ ($25$ sel), urutan $(a,b,c,d,e)$, graf sederhana tak berarah (simetris, diagonal $0$).' <strong>Latihan:</strong> Tuliskan catatan ukuran dan sifat lengkap untuk matriks ketetanggaan graf $K_6$ sederhana. <strong>Kunci:</strong> 'Matriks $A$ ukuran $6\times 6$ ($36$ sel), graf sederhana tak berarah ($|E|=15$, $30$ sel bernilai $1$, diagonal $0$, simetris).'</p>
  <h4>Batas Cakupan</h4><p>Standarisasi pencatatan metadata representasi. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka Bab 4 (Daftar ketetanggaan).</p>
  <h4>Kesalahan umum</h4><p>Mencatat $|E|$ sebagai ukuran kolom matriks ketetanggaan (tercampur dengan matriks insidensi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Daftar ketetanggaan</h2></summary>
<p><strong>Catatan:</strong> Menyusun dan mengaudit representasi daftar ketetanggaan ($Adj$) untuk graf sederhana tak berarah beserta simpul terpencil.</p>
  <details>
  <summary><h3>A. Menuliskan tetangga tiap simpul</h3></summary>
  <p><strong>Catatan:</strong> Aturan pencatatan simpul tetangga di dalam daftar $Adj[v]$ secara terurut dan tanpa duplikasi untuk graf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun daftar $Adj[v]$ yang rapi, terurut, dan memuat seluruh tetangga tiap simpul.</p>
  <h4>Poin bahasan</h4><p>Urutan daftar simpul; penulisan simpul terpencil dengan daftar kosong $[\,]$; konsistensi bolak-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana tak berarah $G=(V,E)$, $u \in Adj[v] \iff \{u,v\}\in E \iff v \in Adj[u]$. Jika $v$ terpencil, maka $Adj[v]=\emptyset$ (ditulis $[\,]$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis semua simpul $v\in V$ sebagai kunci baris. 2) Cari semua sisi yang memuat $v$. 3) Catat ujung pasangannya ke dalam $Adj[v]$ secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf dengan $V=\{a,b,c,d\}$ dan $E=\{\{a,b\},\{b,c\}\}$ memiliki $a:[b]$, $b:[a,c]$, $c:[b]$, dan $d:[\,]$ ($d$ terpencil). <strong>Latihan:</strong> Dari $V=\{1,2,3,4,5\}$ dan $E=\{\{1,3\},\{3,5\},\{2,4\}\}$, tuliskan $Adj[v]$ untuk setiap simpul. <strong>Kunci:</strong> $1:[3]$, $2:[4]$, $3:[1,5]$, $4:[2]$, $5:[3]$. Total entri $=6=2\times 3$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk graf tak berarah sederhana; daftar keluar/masuk berarah dibahas di Bab 9B. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan pengenalan Bab 1B menjadi prosedur sistematis.</p>
  <h4>Kesalahan umum</h4><p>Menghapus simpul terpencil $d$ dari tabel karena daftar tetangganya kosong.</p>
  </details>
  <details>
  <summary><h3>B. Contoh graf</h3></summary>
  <p><strong>Catatan:</strong> Pengerjaan lengkap satu graf tak berarah $5$ simpul termasuk simpul berderajat tinggi dan simpul daun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun daftar ketetanggaan lengkap dari sebuah graf $5$ simpul dan membaca derajat tiap simpul.</p>
  <h4>Poin bahasan</h4><p>Graf bintang/pohon kecil; hubungan panjang daftar $|Adj[v]|$ dengan $\deg(v)$; verifikasi jumlah entri.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana tak berarah, panjang daftar tetangga sama persis dengan derajat simpul: $|Adj[v]| = \deg(v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi semua sisi graf. 2) Bangun $Adj[v]$ untuk tiap simpul $v$. 3) Hitung panjang tiap daftar untuk memperoleh $\deg(v)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf $G$ dengan $V=\{a,b,c,d,e\}$ dan $E=\{\{a,b\},\{a,c\},\{a,d\},\{b,e\},\{c,d\}\}$ menghasilkan $a:[b,c,d]$ ($3$), $b:[a,e]$ ($2$), $c:[a,d]$ ($2$), $d:[a,c]$ ($2$), $e:[b]$ ($1$). Total $=10=2|E|$. <strong>Latihan:</strong> Sebuah graf memiliki daftar $p:[q,r,s]$, $q:[p]$, $r:[p,s]$, $s:[p,r]$. Berapa $|V|$, $|E|$, dan simpul mana berderajat maksimum? <strong>Kunci:</strong> $|V|=4$, total entri $=3+1+2+2=8 \Rightarrow |E|=4$. Simpul berderajat maksimum adalah $p$ ($\deg(p)=3$).</p>
  <h4>Batas Cakupan</h4><p>Daftar ketetanggaan tidak berbobot; versi berbobot dibahas pada Bab 10B. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan Bab 4A pada kasus graf majemuk.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan salah satu ujung sisi saat simpul pusat memiliki banyak cabang.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan simetri daftar ($u\in Adj[v] \iff v\in Adj[u]$) dan kelengkapan panjang total $2|E|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menemukan entri hilang atau entri satu arah pada daftar ketetanggaan.</p>
  <h4>Poin bahasan</h4><p>Uji keanggotaan timbal balik; uji total panjang $=2|E|$; cek duplikasi dalam satu baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar ketetanggaan graf sederhana tak berarah valid jika dan hanya jika: (1) tidak ada $v\in Adj[v]$, (2) tidak ada elemen ganda dalam $Adj[v]$, dan (3) $u\in Adj[v] \iff v\in Adj[u]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa tiap baris tidak memuat nama simpulnya sendiri. 2) Pastikan setiap pasangan $(v,u)$ muncul berpasangan dengan $(u,v)$. 3) Jumlahkan panjang semua daftar dan cocokkan dengan $2|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada daftar $a:[b,c]$, $b:[a]$, $c:[a,b]$, ditemukan cacat: $b\in Adj[c]$ tetapi $c\notin Adj[b]$. <strong>Latihan:</strong> Temukan kesalahan pada daftar graf sederhana berikut: $1:[2,3]$, $2:[1,2]$, $3:[1]$. <strong>Kunci:</strong> Ada gelang/self-loop ilegal $2\in Adj[2]$ (padahal graf sederhana tidak boleh memiliki gelang).</p>
  <h4>Batas Cakupan</h4><p>Audit untuk graf sederhana tak berarah. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4B dengan simpulan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung total entri genap tanpa mengecek simetri, sehingga pasangan salah tulis tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunggulan dan keterbatasan daftar ketetanggaan dibandingkan matriks ketetanggaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan pertukaran (*trade-off*) antara hemat ruang dan kecepatan cek sisi.</p>
  <h4>Poin bahasan</h4><p>Ruang $\Theta(|V|+|E|)$; enumerasi tetangga $\Theta(\deg(v))$; cek sisi $\{u,v\}$ memerlukan pemindaian $Adj[u]$ $O(\deg(u))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada daftar ketetanggaan, kebutuhan ruang sebanding dengan $|V|+|E|$ (sangat hemat untuk graf jarang), tetapi pemeriksaan apakah $\{u,v\}\in E$ memerlukan waktu $O(\deg(u))$ (lebih lambat dari $O(1)$ pada matriks).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan $|E|$ dengan $|V|^2$. 2) Nilai apakah operasi lebih sering menelusuri tetangga atau mengecek pasangan acak. 3) Rumuskan pilihan representasi beserta alasannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk jejaring pertemanan dengan $10^6$ pengguna dan rata-rata $100$ teman, daftar ketetanggaan hanya menyimpan $\approx 10^8$ entri, bukan $10^{12}$ sel matriks. <strong>Latihan:</strong> Kapan matriks ketetanggaan lebih disukai daripada daftar ketetanggaan untuk cek cepat keberadaan sisi? <strong>Kunci:</strong> Saat graf cukup kecil atau rapat ($|E|\approx |V|^2$) dan operasi utamanya adalah mengecek keberadaan sisi $\{u,v\}\in E$ secara acak dalam waktu $O(1)$.</p>
  <h4>Batas Cakupan</h4><p>Analisis efisiensi dasar; pembahasan algoritma penelusuran menjadi milik Buku 28. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis komparatif Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan daftar ketetanggaan selalu lebih cepat untuk semua operasi termasuk pengecekan $\{u,v\}\in E$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun tabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengonversi sketsa relasi bertetangga menjadi tabel daftar ketetanggaan terurut abjad.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu merapikan data sisi acak menjadi daftar ketetanggaan baku.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan per simpul; pengurutan anggota $Adj[v]$; pengecekan jumlah entri akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurutkan elemen di dalam setiap $Adj[v]$ tidak mengubah graf, tetapi memudahkan pemeriksaan timbal balik dan pencarian manual.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Buat daftar kosong untuk tiap simpul. 2) Untuk tiap sisi $\{x,y\}$, tambahkan $y$ ke $Adj[x]$ dan $x$ ke $Adj[y]$. 3) Urutkan isi setiap baris secara alfabetis.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari sisi $\{d,a\},\{b,d\},\{a,c\},\{c,b\}$: $a:[c,d]$, $b:[c,d]$, $c:[a,b]$, $d:[a,b]$. <strong>Latihan:</strong> Susun daftar ketetanggaan terurut abjad dari sisi $\{e,b\},\{a,e\},\{c,a\},\{b,c\},\{e,c\}$ (simpul $a,b,c,d,e$). <strong>Kunci:</strong> $a:[c,e]$, $b:[c,e]$, $c:[a,b,e]$, $d:[\,]$, $e:[a,b,c]$. Total entri $=10=2\times 5$.</p>
  <h4>Batas Cakupan</h4><p>Latihan kerapian pencatatan manual untuk graf kecil. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur konstruksi sebelum audit Bab 4F.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurutkan sehingga dua sisi yang sama tak sengaja ditulis dua kali di satu baris.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat daftar ketetanggaan dengan mencocokkan total panjang baris terhadap dua kali banyak sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memverifikasi kelengkapan data dalam tabel daftar ketetanggaan.</p>
  <h4>Poin bahasan</h4><p>Jumlah baris $=|V|$; jumlah elemen $=2|E|$; cek baris kosong untuk simpul terpencil.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian daftar ketetanggaan graf tak berarah sederhana: $|Adj|=|V|$ dan $\sum_{v\in V} |Adj[v]| = 2|E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah baris (harus $=|V|$). 2) Jumlahkan banyaknya nama simpul pada kolom kanan. 3) Bagi dua; pastikan sama dengan $|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal Bab 4E ($5$ simpul, $5$ sisi): jumlah baris $=5$, panjang baris $=2+2+3+0+3=10$, maka $10/2=5=|E|$. <strong>Latihan:</strong> Sebuah daftar ketetanggaan graf sederhana memiliki panjang baris $3, 2, 2, 1, 1$. Apakah daftar tersebut mungkin sah? <strong>Kunci:</strong> Tidak mungkin, karena total panjang $=9$ (ganjil), bertentangan dengan lemma jabat tangan ($2|E|$ wajib genap).</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan paritas dan hitungan dasar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka Bab 5 (Matriks insidensi).</p>
  <h4>Kesalahan umum</h4><p>Menganggap baris kosong tidak perlu dihitung saat mencocokkan $|V|$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Matriks insidensi</h2></summary>
<p><strong>Catatan:</strong> Menyusun matriks insidensi $M=[m_{ij}]$ berukuran $|V|\times|E|$ untuk mencatat keterkaitan antara simpul dan sisi.</p>
  <details>
  <summary><h3>A. Baris simpul kolom sisi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dimensi $|V|\times|E|$ serta pelabelan unik untuk setiap simpul dan setiap sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun kerangka baris (simpul) dan kolom (sisi) matriks insidensi tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>Urutan simpul $v_1,\dots,v_n$ sebagai baris; urutan sisi $e_1,\dots,e_m$ sebagai kolom; dukungan alami untuk sisi ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf tak berarah $G=(V,E)$ dengan $V=\{v_1,\dots,v_n\}$ dan $E=\{e_1,\dots,e_m\}$, matriks insidensi $M=[m_{ij}]$ berukuran $n\times m$ memiliki $n$ baris simpul dan $m$ kolom sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Urutkan semua simpul $v_1,\dots,v_n$. 2) Beri label unik tiap sisi $e_1,\dots,e_m$ (termasuk bila ada sisi ganda). 3) Buat kisi tabel $n$ baris kali $m$ kolom.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf $4$ simpul $5$ sisi memiliki matriks insidensi berukuran $4\times 5$ ($20$ sel), berbeda dari matriks ketetanggaan yang berukuran $4\times 4$. <strong>Latihan:</strong> Berapa ukuran matriks insidensi untuk graf jalur $P_5$ ($5$ simpul, $4$ sisi) dan graf bintang $K_{1,4}$ ($5$ simpul, $4$ sisi)? <strong>Kunci:</strong> Keduanya berukuran $5\times 4$ ($20$ sel), karena masing-masing memiliki $5$ simpul dan $4$ sisi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada struktur dasar matriks insidensi graf tak berarah. <strong>Sumber:</strong> Diestel (2005), <em>Graph Theory</em> (ed. ke-3), Bab 1.</p>
  <h4>Keterkaitan</h4><p>Membedakan struktur $|V|\times|E|$ dari matriks ketetanggaan $|V|\times|V|$ pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan sisi ganda dari label kolom sehingga jumlah kolom lebih kecil dari $|E|$.</p>
  </details>
  <details>
  <summary><h3>B. Isi tanda kejadian</h3></summary>
  <p><strong>Catatan:</strong> Aturan penentuan entri $m_{ij}$ untuk sisi biasa ($1$ pada dua simpul ujung), gelang, serta sisi berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengisi nilai entri matriks insidensi dengan tepat pada graf tak berarah sederhana, gelang, dan berarah.</p>
  <h4>Poin bahasan</h4><p>Graf tak berarah ($m_{ij}\in\{0,1\}$); konvensi gelang ($1$ pada Rosen vs $2$ pada konvensi derajat); graf berarah ($-1$ keluar, $+1$ masuk).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf tak berarah tanpa gelang, $m_{ij}=1$ bila $v_i$ adalah ujung $e_j$, dan $0$ selainnya. Pada graf berarah tanpa gelang (konvensi CLRS 22.1-7), $m_{ij}=-1$ bila $e_j$ meninggalkan $v_i$, $+1$ bila memasuki $v_i$, dan $0$ selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan jenis graf (tak berarah atau berarah) dan konvensi gelang. 2) Untuk tiap kolom sisi $e_j$, isi simpul ujungnya. 3) Isi sel lain pada kolom itu dengan $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk sisi tak berarah $e_1=\{a,b\}$, kolom $e_1$ berisi $1$ di baris $a$ dan $b$. Jika berarah $e_1=(a\to b)$ (CLRS), kolom $e_1$ berisi $-1$ di baris $a$ dan $+1$ di baris $b$. <strong>Latihan:</strong> Tulis isi kolom untuk sisi tak berarah $e_2=\{v_2,v_4\}$ pada graf $4$ simpul $(v_1,v_2,v_3,v_4)$. <strong>Kunci:</strong> $[0, 1, 0, 1]^T$.</p>
  <h4>Batas Cakupan</h4><p>Catatan konvensi gelang wajib disebutkan: Rosen memakai $1$, sedangkan buku yang menginginkan jumlah baris $=\deg(v_i)$ memakai $2$. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan derajat dan audit kolom pada Bab 5D–E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan tanda $+1$ dan $-1$ pada graf berarah sehingga kolom tidak berjumlah $0$.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks insidensi lengkap untuk graf segitiga dengan satu sisi ganda (multigraf $3$ simpul, $4$ sisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan keunggulan matriks insidensi dalam membedakan sisi ganda secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Dua kolom identik menandakan sisi ganda; penjumlahan baris; pelacakan sisi $e_1..e_4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf tak berarah, dua sisi sejajar $e_a, e_b$ yang menghubungkan pasangan simpul sama menghasilkan dua kolom matriks insidensi yang identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Labeli semua simpul dan sisi satu per satu. 2) Isi setiap kolom sesuai kedua simpul ujungnya. 3) Identifikasi bila ada dua kolom identik (bukti sisi ganda).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Simpul $(a,b,c)$ dengan $e_1=\{a,b\}, e_2=\{a,b\}, e_3=\{b,c\}, e_4=\{a,c\}$: baris $a:[1,1,0,1]$, $b:[1,1,1,0]$, $c:[0,0,1,1]$. Kolom $e_1$ dan $e_2$ identik. <strong>Latihan:</strong> Pada matriks insidensi baris $1:[1,0,1]$, $2:[1,1,0]$, $3:[0,1,1]$, tuliskan semua sisi dan kenali nama grafnya. <strong>Kunci:</strong> $e_1=\{1,2\}$, $e_2=\{2,3\}$, $e_3=\{1,3\}$, yaitu graf segitiga $K_3$ (atau $C_3$).</p>
  <h4>Batas Cakupan</h4><p>Contoh graf kecil untuk menunjukkan perilaku kolom sisi ganda. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3C yang membahas sisi ganda pada matriks ketetanggaan.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua kolom identik menjadi satu kolom berisi angka $2$, yang merusak definisi matriks insidensi.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Uji keabsahan matriks insidensi melalui aturan jumlah tiap kolom dan jumlah tiap baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menemukan kesalahan sel matriks insidensi menggunakan jumlah kolom dan baris.</p>
  <h4>Poin bahasan</h4><p>Jumlah kolom tak berarah tanpa gelang $=2$; jumlah kolom berarah tanpa gelang $=0$; jumlah baris $=\deg(v_i)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf tak berarah tanpa gelang: $\sum_{i=1}^n m_{ij} = 2$ untuk setiap kolom $j$, dan $\sum_{j=1}^m m_{ij} = \deg(v_i)$ untuk setiap baris $i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan setiap kolom (harus $2$ untuk graf tak berarah tanpa gelang, atau $0$ untuk graf berarah). 2) Jumlahkan setiap baris untuk memperoleh derajat tiap simpul. 3) Cocokkan total semua baris dengan $2|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada contoh Bab 5C: jumlah kolom $=2,2,2,2$; jumlah baris $a=3, b=3, c=2$; total $=8=2\times 4$. <strong>Latihan:</strong> Kolom $e_3$ pada matriks insidensi graf tak berarah sederhana berisi $[1, 0, 1, 1]^T$. Apa kesalahannya? <strong>Kunci:</strong> Jumlah kolom bernilai $3 \ne 2$; satu sisi graf hanya dapat bersisian dengan tepat $2$ simpul berbeda (bukan $3$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Audit jumlah baris/kolom untuk graf tanpa gelang (dan dengan gelang bila konvensi dinyatakan). <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5C sebelum pencatatan audit akhir Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap baris wajib berjumlah $2$, padahal yang wajib berjumlah $2$ adalah setiap kolom.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan ketidaksesuaian jumlah entri matriks insidensi dengan total derajat dan identifikasi gelang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi sel gelang atau sel salah tanda pada matriks insidensi.</p>
  <h4>Poin bahasan</h4><p>Deteksi kolom berjumlah $1$ (gelang konvensi Rosen); deteksi kolom nol (tidak sah); uji total $=2|E|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam matriks insidensi graf tak berarah tanpa gelang, tidak boleh ada kolom seluruhnya $0$ dan total semua sel bernilai $1$ tepat sama dengan $2|E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pindai setiap kolom untuk mencari jumlah $0$, $1$, atau $\ge 3$. 2) Tandai kolom berjumlah $1$ sebagai gelang (bila konvensi Rosen) atau kesalahan (bila graf sederhana). 3) Pastikan $\sum_{i,j} m_{ij}=2m$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf sederhana $3$ simpul $3$ sisi ($K_3$), matriks $3\times 3$ memuat $9$ sel: $6$ sel bernilai $1$ dan $3$ sel bernilai $0$. <strong>Latihan:</strong> Matriks insidensi graf $5$ simpul $6$ sisi tanpa gelang berukuran $5\times 6$ ($30$ sel). Berapa banyak sel bernilai $1$ dan berapa sel bernilai $0$? <strong>Kunci:</strong> Sel bernilai $1$ sebanyak $2\times 6 = 12$ sel, sehingga sel bernilai $0$ sebanyak $30 - 12 = 18$ sel.</p>
  <h4>Batas Cakupan</h4><p>Audit khusus matriks insidensi biner graf tak berarah tanpa gelang. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka perbandingan ukuran penyimpanan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa matriks insidensi graf jarang berisikan sangat banyak angka $0$ (setiap kolom hanya punya $2$ angka $1$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Membandingkan ukuran penyimpanan</h2></summary>
<p><strong>Catatan:</strong> Membandingkan kebutuhan sel penyimpanan antara matriks ketetanggaan, daftar ketetanggaan, dan matriks insidensi berdasarkan $|V|$ dan $|E|$.</p>
  <details>
  <summary><h3>A. Matriks untuk graf rapat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa matriks ketetanggaan efisien pada graf rapat ketika $|E|$ mendekati $|V|^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan keunggulan ukuran dan kepadatan informasi matriks ketetanggaan pada graf rapat.</p>
  <h4>Poin bahasan</h4><p>Jumlah sel tetap $n^2$; perbandingan $n^2$ vs $2m$; ambang kepadatan $m \approx \binom{n}{2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks ketetanggaan selalu memerlukan $n^2$ sel. Pada graf rapat seperti $K_n$ dengan $m=\frac{n(n-1)}{2}$ sisi, proporsi sel bernilai $1$ mendekati $100\%$ (hanya diagonal yang $0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $n^2$ dan $m_{\max}=\binom{n}{2}$. 2) Hitung kepadatan $D=\frac{2m}{n(n-1)}$. 3) Jika $D$ tinggi, catat efisiensi matriks ketetanggaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $K_{10}$ ($n=10, m=45$): matriks ketetanggaan memakai $100$ sel (berisi $90$ angka $1$), jauh lebih ringkas daripada matriks insidensi ($10\times 45=450$ sel). <strong>Latihan:</strong> Hitung kepadatan $D$ dan banyak sel matriks ketetanggaan vs matriks insidensi untuk graf lengkap $K_8$ ($n=8, m=28$). <strong>Kunci:</strong> $D=\frac{2(28)}{8\times 7}=1$ ($100\%$ rapat). Matriks ketetanggaan: $64$ sel; matriks insidensi: $8\times 28=224$ sel.</p>
  <h4>Batas Cakupan</h4><p>Analisis hitungan sel dasar (bukan optimasi bit-packing tingkat lanjut). <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Memberi dasar kuantitatif untuk pilihan representasi pada Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengira matriks insidensi lebih kecil dari matriks ketetanggaan pada graf rapat.</p>
  </details>
  <details>
  <summary><h3>B. Daftar untuk graf jarang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efisiensi ruang daftar ketetanggaan ($\Theta(|V|+|E|)$) ketika graf jarang ($|E|\ll |V|^2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung penghematan ruang daftar ketetanggaan dibandingkan matriks ketetanggaan pada graf jarang.</p>
  <h4>Poin bahasan</h4><p>Ruang $n + 2m$ entri (tak berarah); perbandingan dengan $n^2$; contoh pohon $|E|=|V|-1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar ketetanggaan memerlukan $n$ kepala daftar ditambah total $2m$ entri tetangga (graf tak berarah) atau $m$ entri (graf berarah), sehingga ukurannya $\Theta(|V|+|E|)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $n + 2m$ untuk daftar tak berarah. 2) Hitung $n^2$ untuk matriks ketetanggaan. 3) Hitung rasio penghematan $n^2 / (n+2m)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada pohon dengan $n=100$ simpul ($m=99$ sisi): matriks butuh $100^2=10.000$ sel, sedangkan daftar hanya butuh $100+198=298$ entri ($\approx 33\times$ lebih ringkas). <strong>Latihan:</strong> Bandingkan ukuran daftar ($n+2m$) dan matriks ($n^2$) untuk graf siklus $C_{50}$ ($n=50, m=50$). <strong>Kunci:</strong> Daftar: $50+2(50)=150$ entri; Matriks: $50^2=2.500$ sel (daftar $\approx 16{,}7\times$ lebih hemat).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran konseptual jumlah entri; overhead pointer memori dibahas di Ilmu Komputer. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung dari Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $m$ dengan $2$ saat menghitung total entri daftar ketetanggaan tak berarah.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Tabel perbandingan langsung ukuran ketiga representasi pada tiga kelas graf: pohon, siklus, dan graf lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membandingkan secara numerik $n^2$, $n+2m$, dan $n\cdot m$ pada ukuran $n$ yang sama.</p>
  <h4>Poin bahasan</h4><p>Pohon ($m=n-1$); graf moderat ($m=3n$); graf lengkap ($m=n(n-1)/2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ simpul dan $m$ sisi tak berarah: matriks ketetanggaan $=n^2$ sel, daftar ketetanggaan $=n+2m$ entri, dan matriks insidensi $=nm$ sel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $n$ dan $m$ untuk tiap kasus graf. 2) Hitung ketiga rumus $n^2$, $n+2m$, dan $nm$. 3) Urutkan dari paling ringkas ke paling besar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=10$: (a) pohon $m=9$: matriks $100$, daftar $28$, insidensi $90$; (b) rapat $m=45$: matriks $100$, daftar $100$, insidensi $450$. <strong>Latihan:</strong> Untuk $n=20$ dan $m=30$, hitung ukuran matriks ketetanggaan ($n^2$), daftar ($n+2m$), dan matriks insidensi ($nm$). <strong>Kunci:</strong> Matriks ketetanggaan $=400$ sel; daftar ketetanggaan $=20+60=80$ entri; matriks insidensi $=20\times 30=600$ sel.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan murni berbasis jumlah sel/entri. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman Bab 6A–B sebelum penarikan simpulan Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap matriks insidensi selalu berada di tengah antara daftar dan matriks ketetanggaan (padahal saat $m\gt n$, insidensi justru paling besar).</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aturan keputusan cepat pemilihan representasi berdasarkan rasio $|E|$ terhadap $|V|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan representasi terhemat secara cepat dengan ambang matematis sederhana.</p>
  <h4>Poin bahasan</h4><p>Ambang $n+2m \lt n^2 \iff m \lt \frac{n(n-1)}{2}$; matriks insidensi lebih kecil dari $n^2$ hanya jika $m \lt n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam jumlah entri: daftar ($n+2m$) selalu lebih kecil daripada matriks ketetanggaan ($n^2$) selama $m \lt \frac{n(n-1)}{2}$ (dan sama tepat di graf lengkap $K_n$), sementara matriks insidensi ($nm$) lebih kecil dari $n^2$ hanya saat $m \lt n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan $m$ dengan $n$ (untuk insidensi vs adjasensi). 2) Bandingkan $m$ dengan $\frac{n(n-1)}{2}$ (untuk kepadatan). 3) Pertimbangkan pula kebutuhan operasi (cek sisi vs daftar tetangga).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $n=100$ dan $m=80$, maka $nm=8.000 \lt n^2=10.000$, tetapi daftar tetap jauh lebih kecil ($n+2m=260$). <strong>Latihan:</strong> Untuk $n=12$, mulai berapa banyak sisi $m$ ukuran matriks insidensi ($nm$) menjadi lebih besar dari matriks ketetanggaan ($n^2$)? <strong>Kunci:</strong> Mulai $m = 13$ sisi, karena $12\times 13 = 156 \gt 12^2 = 144$.</p>
  <h4>Batas Cakupan</h4><p>Aturan jumlah entri teoretis tanpa menghitung faktor konstan bahasa pemrograman. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan penaksiran skala besar pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghafal 'daftar selalu lebih baik' tanpa memperhatikan kemudahan cek sisi $O(1)$ pada matriks rapat.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan taksiran jumlah sel dan kepadatan graf dalam catatan perbandingan representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menulis ringkasan komparatif $|V|, |E|, n^2, n+2m,$ dan $nm$ secara rapi.</p>
  <h4>Poin bahasan</h4><p>Format catatan spesifikasi: $|V|$, $|E|$, kepadatan $D$, pilihan representasi, dan alasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan perbandingan memuat keempat metrik dasar ($|V|$, $|E|$, kepadatan $D$, dan ukuran tiap opsi) sehingga keputusan dapat diaudit ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat $|V|$ dan $|E|$. 2) Hitung $n^2$, $n+2m$, dan $nm$. 3) Tulis pilihan representasi disertai satu kalimat alasan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Catatan contoh: 'Jaringan $|V|=50, |E|=75$ ($D=6{,}1\%$): $n^2=2500$, $n+2m=200$, $nm=3750$. Dipilih daftar ketetanggaan (hemat $92\%$ dibanding matriks).' <strong>Latihan:</strong> Hitung persentase penghematan daftar ketetanggaan dibanding matriks ketetanggaan pada jaringan $|V|=10, |E|=15$. <strong>Kunci:</strong> $n^2=100$, daftar $=10+30=40$. Penghematan $= (100-40)/100 = 60\%$.</p>
  <h4>Batas Cakupan</h4><p>Standar pencatatan efisiensi ruang. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan membuka Bab 7 (Derajat dari representasi).</p>
  <h4>Kesalahan umum</h4><p>Menulis persentase penghematan dengan pembagi $n+2m$ bukan $n^2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Derajat dari representasi</h2></summary>
<p><strong>Catatan:</strong> Membaca derajat simpul $\deg(v)$ secara langsung dari matriks ketetanggaan, daftar ketetanggaan, dan matriks insidensi.</p>
  <details>
  <summary><h3>A. Menjumlah baris matriks</h3></summary>
  <p><strong>Catatan:</strong> Menghitung derajat setiap simpul dengan menjumlahkan baris (atau kolom) matriks ketetanggaan dan matriks insidensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan barisan derajat graf langsung dari matriks tanpa menggambar ulang grafnya.</p>
  <h4>Poin bahasan</h4><p>Graf sederhana tak berarah: $\deg(v_i)=\sum_j a_{ij}$; dengan gelang konvensi Rosen: $+2a_{ii}$; matriks insidensi: $\sum_j m_{ij}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana tak berarah: $\deg(v_i) = \sum_{j=1}^n a_{ij} = \sum_{j=1}^n a_{ji}$ (dari matriks ketetanggaan) dan $\deg(v_i) = \sum_{j=1}^m m_{ij}$ (dari matriks insidensi tanpa gelang).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih baris milik simpul $v_i$. 2) Jumlahkan seluruh entri baris tersebut. 3) Bila ada gelang dengan konvensi Rosen ($a_{ii}=1$), tambahkan $1$ lagi agar setiap gelang terhitung $2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada matriks $K_4$ minus $\{a,d\}$ (baris $a:[0,1,1,0]$, $b:[1,0,1,1]$, $c:[1,1,0,1]$, $d:[0,1,1,0]$): $\deg(a)=2, \deg(b)=3, \deg(c)=3, \deg(d)=2$. <strong>Latihan:</strong> Hitung derajat tiap simpul dari matriks insidensi baris $1:[1,1,0,0]$, $2:[1,0,1,1]$, $3:[0,1,1,0]$, $4:[0,0,0,1]$. <strong>Kunci:</strong> $\deg(1)=2$, $\deg(2)=3$, $\deg(3)=2$, $\deg(4)=1$. Total derajat $=8=2\times 4$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk graf tak berarah; derajat masuk dan keluar graf berarah dibahas di Bab 9. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep derajat Buku 17 dengan tabel matriks Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kolom matriks insidensi ketika hendak mencari derajat simpul (padahal jumlah kolom selalu $2$).</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil pembacaan derajat satu graf yang sama dari tiga representasi berbeda sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan bahwa matriks ketetanggaan, daftar, dan insidensi menghasilkan vektor derajat identik.</p>
  <h4>Poin bahasan</h4><p>Vektor derajat $d=(d_1,\dots,d_n)$; pencocokan dengan $|Adj[v_i]|$; kasus pseudograf dengan gelang.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap representasi yang valid bagi graf $G$ wajib menghasilkan vektor derajat $d=(\deg(v_1),\dots,\deg(v_n))$ yang sama persis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\deg(v_i)$ dari jumlah baris $A$ (perhatikan konvensi gelang). 2) Hitung $|Adj[v_i]|$. 3) Hitung jumlah baris $M$. 4) Bandingkan ketiganya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $G$ dengan $V=\{a,b,c\}$ dan $E=\{e_1=\{a,b\}, e_2=\{b,c\}\}$: jumlah baris $A=(1,2,1)$, panjang $Adj=(1,2,1)$, jumlah baris $M=(1,2,1)$. <strong>Latihan:</strong> Suatu graf memiliki baris matriks $A$ berjumlah $(2, 3, 3, 2, 0)$ (tanpa gelang). Sebutkan sifat simpul ke-$5$ dan hitung $|E|$. <strong>Kunci:</strong> Simpul ke-$5$ adalah simpul terpencil ($\deg=0$). Total derajat $=10 \Rightarrow |E|=10/2=5$ sisi.</p>
  <h4>Batas Cakupan</h4><p>Kasus graf kecil hingga menengah untuk verifikasi silang. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menguji konsistensi Bab 7A pada ketiga representasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa simpul berderajat $0$ tetap memiliki satu baris berisi seluruhnya nol di tabel.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi vektor derajat hasil pembacaan matriks memakai lemma jabat tangan dan batas derajat graf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menangkap salah hitung jumlah baris lewat uji paritas dan uji batas $\deg(v)\le n-1$.</p>
  <h4>Poin bahasan</h4><p>Uji $\sum \deg(v_i)=2|E|$ genap; uji $0\le \deg(v_i)\le n-1$ untuk graf sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana dengan $n$ simpul, setiap derajat memenuhi $0 \le \deg(v_i) \le n-1$, dan jumlah seluruh derajat bernilai genap ($2|E|$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan tidak ada derajat negatif atau melebihi $n-1$ (untuk graf sederhana). 2) Jumlahkan seluruh komponen vektor derajat. 3) Bagi $2$ dan cocokkan dengan $|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika vektor derajat graf sederhana $5$ simpul adalah $(4,3,2,1,0)$, jumlahnya $=10$ ($|E|=5$) dan semua $\le 4$. Secara angka memenuhi syarat dasar. <strong>Latihan:</strong> Pemeriksaan graf sederhana $4$ simpul menghasilkan vektor derajat $(3, 3, 2, 1)$. Mungkinkah ini benar? <strong>Kunci:</strong> Tidak mungkin, karena jumlah derajat $=9$ (ganjil), pasti ada kesalahan penjumlahan baris atau kesalahan entri matriks.</p>
  <h4>Batas Cakupan</h4><p>Uji dasar lemma jabat tangan dan batas derajat maksimum. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7B dengan simpulan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengira graf sederhana $4$ simpul boleh memiliki simpul berderajat $4$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum biaya membaca derajat satu simpul $\deg(v)$ pada setiap representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membandingkan kemudahan membaca derajat pada daftar ketetanggaan, matriks ketetanggaan, dan matriks insidensi.</p>
  <h4>Poin bahasan</h4><p>Biaya baca $O(n)$ di baris $A$; $O(\deg(v))$ atau $O(1)$ bila panjang disimpan di $Adj$; $O(m)$ di baris $M$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mengetahui $\deg(v_i)$: pada matriks ketetanggaan kita memindai $n$ sel baris $i$, pada matriks insidensi kita memindai $m$ sel baris $i$, sedangkan pada daftar ketetanggaan cukup menghitung panjang $Adj[v_i]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi apakah pertanyaan butuh derajat satu simpul atau semua simpul. 2) Catat kompleksitas pindai per representasi. 3) Pilih representasi sesuai kebutuhan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk graf jarang ($n=1000, m=1500$), membaca semua derajat lewat daftar membutuhkan $\Theta(n+m)=2500$ langkah, sedangkan matriks ketetanggaan membutuhkan $\Theta(n^2)=10^6$ langkah. <strong>Latihan:</strong> Jika hanya diketahui $n=50$ dan $m=40$, representasi matriks manakah yang lebih sedikit selnya untuk menghitung derajat semua simpul? <strong>Kunci:</strong> Matriks insidensi ($50\times 40 = 2000$ sel) lebih sedikit daripada matriks ketetanggaan ($50\times 50 = 2500$ sel), walau daftar ($50+80=130$) tetap paling ringkas.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan operasional pembacaan derajat tanpa membahas modifikasi dinamis. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 6 dan Bab 7 sebelum latihan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa daftar ketetanggaan jauh lebih cepat menghitung derajat seluruh simpul pada graf jarang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun tabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan melengkapi kolom ringkasan derajat pada tabel matriks ketetanggaan dan daftar ketetanggaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menambahkan kolom audit derajat dan total $|E|$ ke dalam tabel representasi.</p>
  <h4>Poin bahasan</h4><p>Penambahan kolom `Deg` di kanan matriks; baris total $\sum=2|E|$; deteksi simpul teratur ($k$-regular).</p>
  <h4>Definisi &amp; notasi</h4><p>Graf disebut teratur berderajat $k$ (*$k$-regular*) jika seluruh jumlah baris matriks ketetanggaannya sama dengan $k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tambahkan kolom jumlah di kanan tiap baris. 2) Isi nilai $\deg(v_i)$ untuk setiap baris. 3) Jumlahkan kolom `Deg` di baris bawah dan tulis $|E|=\text{Total}/2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $C_4$, kolom `Deg` berisi $[2,2,2,2]^T$ (graf $2$-regular), baris total $=8$, sehingga $|E|=4$. <strong>Latihan:</strong> Sebuah graf sederhana $5$ simpul memiliki jumlah tiap baris matriks ketetanggaan berturut-turut $2, 2, 2, 2, 2$. Graf apa ini dan berapa $|E|$? <strong>Kunci:</strong> Graf $2$-regular dengan $5$ simpul (pasti siklus $C_5$ jika terhubung), dan $|E|=10/2=5$ sisi.</p>
  <h4>Batas Cakupan</h4><p>Latihan penyajian tabel terstruktur dengan kolom derajat. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Penguatan keterampilan audit sebelum Bab 7F.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua total kolom `Deg` ketika mencatat $|E|$.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi silang jumlah baris dan jumlah kolom pada matriks ketetanggaan graf tak berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan bahwa jumlah baris $i$ harus sama dengan jumlah kolom $i$ pada matriks ketetanggaan tak berarah.</p>
  <h4>Poin bahasan</h4><p>Uji $\sum_j a_{ij} = \sum_j a_{ji}$; deteksi salah cermin; konfirmasi konsistensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $A$ simetris pada graf tak berarah, maka untuk setiap indeks $i\in\{1,\dots,n\}$ berlaku $\sum_{j=1}^n a_{ij} = \sum_{j=1}^n a_{ji}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah baris ke-$i$. 2) Hitung jumlah kolom ke-$i$. 3) Bila berbeda, sel $(i,j)$ dan $(j,i)$ pasti ada yang tidak simetris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada matriks $3\times 3$ baris $1:[0,1,1]$, $2:[1,0,0]$, $3:[0,0,0]$: jumlah baris $1=2$, tetapi jumlah kolom $1=1$. Kesalahan terdeteksi pada $(1,3)$ vs $(3,1)$. <strong>Latihan:</strong> Jika jumlah baris $k$ adalah $4$ dan jumlah kolom $k$ adalah $3$ pada matriks graf tak berarah, apa penyebabnya? <strong>Kunci:</strong> Ada sedikitnya satu sisi yang dicatat pada baris $k$ tetapi tidak dicerminkan di kolom $k$ (atau sebaliknya).</p>
  <h4>Batas Cakupan</h4><p>Teknik cepat deteksi galat simetri matriks tak berarah. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan membuka Bab 8 (Lintasan lewat matriks).</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan 'jumlah baris = jumlah kolom' pada graf berarah (padahal pada graf berarah keduanya bisa berbeda).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Lintasan lewat matriks</h2></summary>
<p><strong>Catatan:</strong> Menggunakan perkalian matriks ketetanggaan $A^k$ untuk menghitung banyak jalan (*walk*) sepanjang $k$ antar dua simpul.</p>
  <details>
  <summary><h3>A. Pangkat matriks ketetanggaan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dan membuktikan teorema bahwa entri $(A^k)_{ij}$ sama dengan banyak jalan (*walk*) panjang $k$ dari $v_i$ ke $v_j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan arti $(A^k)_{ij}$ dan membedakan jalan (*walk*) dari lintasan sederhana (*simple path*).</p>
  <h4>Poin bahasan</h4><p>Perkalian matriks $A^2 = A\cdot A$; arti $(A^2)_{ij}=\sum_r a_{ir}a_{rj}$; perbedaan *walk* vs *simple path*.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A$ matriks ketetanggaan graf $G$, maka untuk setiap bilangan bulat $k\ge 1$, entri $(i,j)$ dari $A^k$ menyatakan banyak **jalan (*walk*)** berbeda panjang $k$ dari $v_i$ ke $v_j$ (simpul dan sisi boleh berulang).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $A^2 = A\cdot A$ dengan perkalian baris kali kolom biasa. 2) Baca sel $(i,j)$ untuk banyak jalan panjang $2$ dari $v_i$ ke $v_j$. 3) Ulangi $A^k = A^{k-1}\cdot A$ bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $A^2$, suku $a_{ir}a_{rj}=1$ jika dan hanya jika ada jalan panjang $2$ berbentuk $v_i \to v_r \to v_j$. Menjumlahkan semua $r$ memberi total jalan panjang $2$. <strong>Latihan:</strong> Mengapa $(A^2)_{ii}$ pada graf sederhana tak berarah selalu sama dengan $\deg(v_i)$? <strong>Kunci:</strong> Karena setiap tetangga $v_r$ dari $v_i$ memberi satu jalan bolak-balik $v_i \to v_r \to v_i$ panjang $2$, sehingga totalnya tepat $\deg(v_i)$.</p>
  <h4>Batas Cakupan</h4><p>Pembatasan ketat: $A^k$ menghitung *walk* (bukan *simple path*!). Teori spektral dan diagonalisasi $A$ dibahas di cabang Aljabar. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung matriks ketetanggaan Bab 2 pada konektivitas graf.</p>
  <h4>Kesalahan umum</h4><p>Mengira $(A^2)_{ij}$ hanya menghitung lintasan sederhana tanpa mengulang simpul.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kecil</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan manual lengkap $A^2$ dan $A^3$ pada graf kecil $3$–$4$ simpul dan pencocokan daftar jalan aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung $A^2$ dengan tepat dan mendaftarkan seluruh jalan panjang $2$ yang diwakilinya.</p>
  <h4>Poin bahasan</h4><p>Graf $P_3$ atau $K_3$; perkalian baris-kolom manual; pencacahan seluruh *walk* panjang $2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf jalur $P_3$ ($1-2-3$), matriks $A$ memiliki baris $1:[0,1,0]$, $2:[1,0,1]$, $3:[0,1,0]$. Hasil $A^2$ memiliki baris $1:[1,0,1]$, $2:[0,2,0]$, $3:[1,0,1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $A$ di kiri dan kanan. 2) Hitung tiap sel $(A^2)_{ij} = \sum_r a_{ir}a_{rj}$. 3) Verifikasi minimal dua sel dengan menuliskan seluruh urutan simpul jalannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $P_3$ di atas: $(A^2)_{13}=1$ mewakili $1-2-3$; $(A^2)_{22}=2$ mewakili dua jalan bolak-balik $2-1-2$ dan $2-3-2$. <strong>Latihan:</strong> Hitung $(A^2)_{11}$ dan $(A^2)_{12}$ untuk graf segitiga $K_3$ ($a_{ij}=1$ untuk $i\ne j$, $0$ di diagonal). <strong>Kunci:</strong> $(A^2)_{11}=0^2+1^2+1^2=2$ ($1-2-1$ dan $1-3-1$). $(A^2)_{12}=0\cdot 1+1\cdot 0+1\cdot 1=1$ ($1-3-2$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan manual terbatas untuk $n\le 4$ dan $k\le 3$. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.4.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teorema Bab 8A pada contoh konkret sebelum pemeriksaan Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Mengira $(A^2)_{12}=0$ pada $K_3$ hanya karena $1$ dan $2$ bertetangga langsung (padahal ada jalan panjang $2$: $1-3-2$).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Uji keabsahan hasil perkalian $A^2$ dengan sifat simetri dan diagonal sama dengan derajat simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa kesalahan hitung aritmetika pada matriks $A^2$ secara cepat.</p>
  <h4>Poin bahasan</h4><p>Sifat $A^2$ simetris bila $A$ simetris; diagonal $(A^2)_{ii}=\deg(v_i)$ untuk graf sederhana; uji daftar jalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana tak berarah: (1) $A^2$ selalu simetris, (2) diagonal $(A^2)_{ii} = \deg(v_i)$, dan (3) $\mathrm{tr}(A^2) = \sum_i \deg(v_i) = 2|E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah $(A^2)_{ij}=(A^2)_{ji}$. 2) Cocokkan diagonal $(A^2)_{ii}$ dengan derajat tiap simpul di $A$. 3) Pastikan $\mathrm{tr}(A^2)=2|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $K_3$ (Bab 8B), diagonal $A^2$ adalah $(2,2,2)$, sehingga $\mathrm{tr}(A^2)=6=2\times 3=2|E|$. <strong>Latihan:</strong> Sebuah perhitungan $A^2$ graf sederhana $4$ simpul $5$ sisi menghasilkan diagonal $(2, 3, 2, 2)$. Di mana letak kecacatan hasil? <strong>Kunci:</strong> $\mathrm{tr}(A^2)=9 \ne 2|E|=10$, jadi pasti terdapat minimal satu salah hitung perkalian baris-kolom pada diagonal $A^2$.</p>
  <h4>Batas Cakupan</h4><p>Audit aritmetika cepat untuk pangkat matriks $k=2$. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7A dengan pemeriksaan Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira diagonal $A^2$ graf sederhana tetap harus bernilai nol seperti diagonal $A$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kegunaan $A^k$ untuk membaca keterjangkauan jarak $k$ sekaligus memperingatkan batasannya terhadap lintasan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menafsirkan arti entri nol dan tak nol pada $A^k$ dalam konteks keterhubungan graf.</p>
  <h4>Poin bahasan</h4><p>Arti $(A^k)_{ij}\gt 0$; interpretasi jumlah jalan tertutup $(A^3)_{ii}$ sebagai $2\times$ banyak segitiga; batas *walk*.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana tak berarah, $(A^3)_{ii}$ sama dengan dua kali banyaknya segitiga ($C_3$) yang melewati simpul $v_i$, dan $\frac{1}{6}\mathrm{tr}(A^3)$ adalah total banyaknya segitiga dalam graf.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca tanda $(A^k)_{ij}\gt 0$ sebagai bukti adanya jalan panjang $k$. 2) Untuk $k=3$, hitung $\mathrm{tr}(A^3)/6$ bila ingin menghitung total segitiga. 3) Selalu tekankan istilah *walk*.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada segitiga $K_3$, setiap simpul punya $(A^3)_{ii}=2$ (dua arah mengitari segitiga: $1-2-3-1$ dan $1-3-2-1$). Maka $\mathrm{tr}(A^3)=6$, sehingga banyak segitiga $=6/6=1$. <strong>Latihan:</strong> Jika sebuah graf sederhana memiliki $\mathrm{tr}(A^3)=18$, berapa banyak segitiga ($C_3$) berbeda yang ada di dalam graf tersebut? <strong>Kunci:</strong> $18 / 6 = 3$ buah segitiga.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi kombinatorik $A^2$ dan $A^3$; lintasan terpendek dengan algoritma dibahas di Buku 28. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.4.</p>
  <h4>Keterkaitan</h4><p>Menutup inti graf tak berarah Bab 2–8 sebelum masuk graf berarah Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membagi $\mathrm{tr}(A^3)$ dengan $3$ alih-alih $6$ (lupa bahwa setiap segitiga dapat ditelusuri searah maupun berlawanan jarum jam).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit entri spesifik $(A^k)_{ij}$ dengan enumerasi manual seluruh *walk* panjang $k$ dari $v_i$ ke $v_j$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan kebenaran satu angka pada $A^2$ atau $A^3$ lewat daftar jalan eksplisit.</p>
  <h4>Poin bahasan</h4><p>Pencacahan cabang langkah $1, 2, \dots, k$; pemastian tidak ada jalan terlewat; verifikasi simpul berulang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap entri $(A^k)_{ij}$ yang dihitung lewat perkalian matriks harus tepat sama dengan banyaknya barisan simpul $(u_0,u_1,\dots,u_k)$ dengan $u_0=v_i, u_k=v_j$, dan $\{u_{t-1},u_t\}\in E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu sel $(i,j)$ dari $A^2$ atau $A^3$. 2) Daftar semua tetangga $v_i$, lalu dari sana daftar tetangga yang menuju $v_j$. 3) Cocokkan jumlah totalnya dengan angka di sel.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $K_3$, verifikasi $(A^3)_{12}=3$: jalan panjang $3$ dari $1$ ke $2$ adalah $(1-2-1-2)$, $(1-2-3-2)$, dan $(1-3-1-2)$ (total tepat $3$). <strong>Latihan:</strong> Daftarkan semua jalan (*walk*) panjang $2$ dari simpul $1$ ke simpul $3$ pada graf $C_4$ ($1-2-3-4-1$) dan cocokkan dengan $(A^2)_{13}$. <strong>Kunci:</strong> Jalan panjang $2$: $(1-2-3)$ dan $(1-4-3)$. Total $=2$, sehingga $(A^2)_{13}=2$.</p>
  <h4>Batas Cakupan</h4><p>Audit enumerasi manual untuk verifikasi kecil. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan membuka Bab 9 (Representasi graf berarah).</p>
  <h4>Kesalahan umum</h4><p>Mencoret jalan $(1-2-1-2)$ saat memverifikasi $(A^3)_{12}$, padahal jalan tersebut sah sebagai *walk*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Representasi graf berarah</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan matriks ketetanggaan dan daftar ketetanggaan untuk graf berarah (*digraph*) yang memiliki pasangan terurut $(u,v)$.</p>
  <details>
  <summary><h3>A. Matriks tak simetris</h3></summary>
  <p><strong>Catatan:</strong> Aturan pengisian matriks ketetanggaan graf berarah di mana baris adalah simpul asal dan kolom adalah simpul tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun matriks ketetanggaan graf berarah dan membedakan $(u,v)$ dari $(v,u)$.</p>
  <h4>Poin bahasan</h4><p>Baris = simpul asal, kolom = simpul tujuan; $a_{ij}=1 \iff (v_i,v_j)\in E$; jumlah baris $=\deg^+$, jumlah kolom $=\deg^-$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf berarah $G=(V,E)$, entri $a_{ij}=1$ jika terdapat busur berarah dari $v_i$ ke $v_j$ ($(v_i,v_j)\in E$), dan $0$ selainnya. Umumnya $A \ne A^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan urutan simpul untuk baris (asal) dan kolom (tujuan). 2) Untuk tiap busur $(u\to v)$, isi $a_{uv}=1$. 3) Biarkan $a_{vu}=0$ kecuali ada busur balik $(v\to u)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf berarah $V=\{a,b,c\}$ dengan busur $(a,b),(b,c),(a,c)$ memiliki baris $a:[0,1,1]$, $b:[0,0,1]$, $c:[0,0,0]$. Tidak simetris. <strong>Latihan:</strong> Pada graf berarah dengan baris $1:[0,1,0]$, $2:[0,0,1]$, $3:[1,0,0]$, hitung $\deg^+(v_i)$ dan $\deg^-(v_i)$ tiap simpul. <strong>Kunci:</strong> Jumlah baris ($\deg^+$): $(1,1,1)$. Jumlah kolom ($\deg^-$): $(1,1,1)$. Ini adalah siklus berarah $1\to 2\to 3\to 1$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk graf berarah tanpa sisi ganda (bila ada sisi ganda, isi dengan banyak busur). <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung terhadap sifat simetri graf tak berarah Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $a_{ji}=1$ secara refleks saat hanya terdapat busur satu arah $(v_i\to v_j)$.</p>
  </details>
  <details>
  <summary><h3>B. Daftar keluar dan masuk</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar tetangga keluar ($Adj^+$) dan daftar tetangga masuk ($Adj^-$) untuk graf berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun daftar keluar dan daftar masuk serta menghitung total panjang masing-masing.</p>
  <h4>Poin bahasan</h4><p>$Adj^+[u]$ berisi simpul tujuan dari $u$; $Adj^-[v]$ berisi simpul asal menuju $v$; total panjang $=|E|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berarah, $v\in Adj^+[u] \iff (u,v)\in E \iff u\in Adj^-[v]$. Berlaku $\sum_u |Adj^+[u]| = \sum_v |Adj^-[v]| = |E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk daftar keluar, telusuri panah yang meninggalkan $u$. 2) Untuk daftar masuk, telusuri panah yang memasuki $v$. 3) Cocokkan kedua total panjang dengan $|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada contoh Bab 9A ($a\to b, b\to c, a\to c$): $Adj^+$ adalah $a:[b,c], b:[c], c:[\,]$; $Adj^-$ adalah $a:[\,], b:[a], c:[a,b]$. Total keduanya $=3=|E|$. <strong>Latihan:</strong> Susun $Adj^-$ jika diberikan $Adj^+$: $1:[2,3]$, $2:[3]$, $3:[1]$. <strong>Kunci:</strong> $1:[3]$, $2:[1]$, $3:[1,2]$. Total panjang $Adj^+$ dan $Adj^-$ sama-sama $4=|E|$.</p>
  <h4>Batas Cakupan</h4><p>Daftar keluar adalah bentuk baku CLRS; daftar masuk berguna untuk memantau simpul tujuan dan derajat masuk. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Perluasan daftar ketetanggaan Bab 4 ke graf berarah.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan total panjang $Adj^+$ sama dengan $2|E|$, padahal untuk graf berarah totalnya tepat $|E|$.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan matriks dan daftar graf berarah pada jaringan alur satu arah kecil ($4$ simpul, $5$ busur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membaca simpul sumber (*source*) dan simpul muara (*sink*) langsung dari representasi graf berarah.</p>
  <h4>Poin bahasan</h4><p>Simpul sumber ($\deg^-=0$); simpul muara ($\deg^+=0$); keterkaitan baris nol vs kolom nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks ketetanggaan graf berarah: baris seluruhnya nol berarti simpul muara ($\deg^+=0$), sedangkan kolom seluruhnya nol berarti simpul sumber ($\deg^-=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun matriks $A$ dari daftar busur. 2) Cari baris yang seluruhnya $0$ (muara). 3) Cari kolom yang seluruhnya $0$ (sumber).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jaringan $V=\{1,2,3,4\}$ dengan busur $(1,2),(1,3),(2,4),(3,4),(2,3)$: kolom $1$ seluruhnya $0$ ($1$ sumber), baris $4$ seluruhnya $0$ ($4$ muara). <strong>Latihan:</strong> Pada graf berarah $4$ simpul, baris $3$ seluruhnya $0$ dan kolom $2$ seluruhnya $0$. Sebutkan peran simpul $2$ dan simpul $3$. <strong>Kunci:</strong> Simpul $2$ adalah sumber ($\deg^-(2)=0$, tidak ada busur masuk) dan simpul $3$ adalah muara ($\deg^+(3)=0$, tidak ada busur keluar).</p>
  <h4>Batas Cakupan</h4><p>Identifikasi sumber/muara dasar; algoritma sink universal di CLRS dibahas di Ilmu Komputer. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 9A–B.</p>
  <h4>Kesalahan umum</h4><p>Menukar arti baris nol (tidak punya sisi keluar) dengan kolom nol (tidak punya sisi masuk).</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Uji keabsahan representasi graf berarah menggunakan kesamaan jumlah semua $\deg^+$ dan semua $\deg^-$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memvalidasi matriks dan daftar graf berarah dengan teorema jumlah derajat berarah.</p>
  <h4>Poin bahasan</h4><p>$\sum \deg^+ = \sum \deg^- = |E|$; konsistensi transpos $A^T$ sebagai graf balik $G^T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap graf berarah berlaku $\sum_{v\in V} \deg^+(v) = \sum_{v\in V} \deg^-(v) = |E|$, dan matriks ketetanggaan graf balik $G^T$ adalah transpos $A^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah seluruh baris ($\sum \deg^+$). 2) Hitung jumlah seluruh kolom ($\sum \deg^-$). 3) Pastikan keduanya sama persis dengan $|E|$ dan cocok dengan $Adj^+$ maupun $Adj^-$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $|E|=5$, maka $\sum$ seluruh entri matriks $A$ harus $5$, dan total panjang $Adj^+$ maupun $Adj^-$ juga harus $5$. <strong>Latihan:</strong> Sebuah daftar $Adj^+$ memiliki panjang baris $(2, 1, 2, 0)$ dan $Adj^-$ memiliki panjang baris $(1, 1, 1, 1)$. Validkah pasangan tersebut? <strong>Kunci:</strong> Tidak valid, karena total $\deg^+=5$ sedangkan total $\deg^-=4$; pasti ada satu busur yang hilang di $Adj^-$ atau kelebihan di $Adj^+$.</p>
  <h4>Batas Cakupan</h4><p>Audit konsistensi untuk graf berarah. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pencatatan ukuran graf berarah Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan simetri $A=A^T$ untuk menolak matriks graf berarah yang sebenarnya sah.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mencatat ukuran matriks dan daftar graf berarah beserta pembeda $m$ (bukan $2m$) pada total panjang daftar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menulis ringkasan ruang penyimpanan graf berarah secara akurat.</p>
  <h4>Poin bahasan</h4><p>Matriks $n\times n$ ($n^2$ sel); $Adj^+$ ($n+m$ entri); $Adj^+$ + $Adj^-$ ($2n+2m$ entri).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf berarah dengan $n$ simpul dan $m$ busur: matriks membutuhkan $n^2$ sel, satu daftar ($Adj^+$) membutuhkan $n+m$ entri, dan menyimpan keduanya ($Adj^+, Adj^-$) membutuhkan $2n+2m$ entri.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat $|V|=n$ dan $|E|=m$. 2) Tulis ukuran $n^2$ untuk matriks dan $n+m$ untuk daftar keluar. 3) Tambahkan $n+m$ lagi bila $Adj^-$ ikut disimpan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf berarah $n=100, m=300$: matriks $=10.000$ sel; $Adj^+$ saja $=400$ entri; pasangan $Adj^+, Adj^-$ $=800$ entri. <strong>Latihan:</strong> Berapa total entri untuk menyimpan daftar keluar $Adj^+$ saja pada graf berarah dengan $25$ simpul dan $40$ busur? <strong>Kunci:</strong> $25 + 40 = 65$ entri (bukan $25+80=105$, karena setiap busur berarah hanya dicatat sekali di simpul asalnya).</p>
  <h4>Batas Cakupan</h4><p>Standar pencatatan ukuran graf berarah. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka Bab 10 (Representasi graf berbobot).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $|E|$ dengan $2$ saat menghitung ukuran daftar keluar $Adj^+$ graf berarah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Representasi graf berbobot</h2></summary>
<p><strong>Catatan:</strong> Menyimpan bobot numerik $w(e)$ (jarak, biaya, atau waktu) pada matriks bobot dan daftar pasangan berbobot.</p>
  <details>
  <summary><h3>A. Isi bobot pada matriks</h3></summary>
  <p><strong>Catatan:</strong> Aturan pengisian matriks bobot $W=[w_{ij}]$ dengan penanda $\infty$ (atau `-`) untuk pasangan tanpa sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun matriks bobot graf tak berarah maupun berarah tanpa mencampur angka $0$ dan ketiadaan sisi.</p>
  <h4>Poin bahasan</h4><p>Matriks bobot $W$; $w_{ii}=0$ untuk jarak ke diri sendiri (atau `-`); $\infty$ untuk tidak ada sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf berbobot $(V,E,w)$, matriks bobot $W=[w_{ij}]$ menyimpan $w(v_i,v_j)$ bila sisi ada, dan $\infty$ (atau tanda `-`) bila tidak ada sisi. Nilai $0$ pada $i\ne j$ dicadangkan khusus bagi sisi nyata berbobot $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan urutan simpul. 2) Isi sel $(i,j)$ dengan bobot $w(v_i,v_j)$ jika sisi ada. 3) Isi pasangan tanpa sisi dengan $\infty$ (atau `-`), jangan dengan $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jaringan $V=\{a,b,c\}$ dengan $w(a,b)=5$, $w(b,c)=2$ (tidak ada sisi $a-c$): baris $a:[0, 5, \infty]$, $b:[5, 0, 2]$, $c:[\infty, 2, 0]$. <strong>Latihan:</strong> Mengapa menulis $0$ di sel $(a,c)$ ketika tidak ada jalan antara $a$ dan $c$ merupakan kesalahan serius pada graf biaya/jarak? <strong>Kunci:</strong> Karena $0$ akan dibaca sebagai adanya jalan langsung gratis (jarak $0$) antara $a$ dan $c$, bukan ketiadaan jalan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada representasi bobot statis; algoritma lintasan terpendek (Dijkstra/Floyd–Warshall) dibahas di Buku 29–30. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Perluasan matriks ketetanggaan Bab 2 ke data numerik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka $0$ sebagai penanda 'tidak ada sisi' padahal bobot sisi bisa bernilai $0$ atau sangat kecil.</p>
  </details>
  <details>
  <summary><h3>B. Daftar pasangan berbobot</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan setiap tetangga bersama bobotnya dalam bentuk pasangan terurut `(simpul, bobot)` pada daftar ketetanggaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun daftar ketetanggaan berbobot dengan notasi pasangan yang rapi.</p>
  <h4>Poin bahasan</h4><p>Entri `(v, w(u,v))`; efisiensi ruang tetap $\Theta(|V|+|E|)$; kasus bobot tak berarah vs berarah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada daftar ketetanggaan berbobot, tiap item dalam $Adj[u]$ berbentuk pasangan $(v, w(u,v))$. Untuk graf tak berarah, $(v, w)$ dicatat di $Adj[u]$ dan $(u, w)$ dicatat di $Adj[v]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan semua simpul pada kolom kunci. 2) Untuk tiap sisi $\{u,v\}$ berbobot $c$, masukkan `(v, c)` ke $Adj[u]$ dan `(u, c)` ke $Adj[v]$. 3) Periksa kesamaan bobot cerminannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk contoh Bab 10A ($w(a,b)=5, w(b,c)=2$): $a:[(b,5)]$, $b:[(a,5),(c,2)]$, $c:[(b,2)]$. <strong>Latihan:</strong> Susun daftar ketetanggaan berbobot tak berarah untuk sisi $\{1,2\}$ (bobot $4$), $\{2,3\}$ (bobot $7$), dan $\{1,3\}$ (bobot $3$). <strong>Kunci:</strong> $1:[(2,4),(3,3)]$, $2:[(1,4),(3,7)]$, $3:[(1,3),(2,7)]$.</p>
  <h4>Batas Cakupan</h4><p>Notasi pasangan `(tetangga, bobot)` baku untuk algoritma graf berbobot. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Perluasan Bab 4 ke graf berbobot.</p>
  <h4>Kesalahan umum</h4><p>Mencatat bobot $w$ yang berbeda di $Adj[u]$ dan $Adj[v]$ untuk sisi tak berarah yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks bobot dan daftar berbobot sekaligus untuk jaringan rute $4$ kota dengan jarak berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerjemahkan tabel jarak antarkota ke kedua representasi graf berbobot secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Konsistensi satuan bobot (km, menit, rupiah); simetri matriks jarak; penghapusan jalur tak tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi graf berbobot harus menyertakan keterangan satuan bobot (misal km atau menit) dan menjaga nilai $w(u,v)$ sama di kedua representasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan satuan bobot. 2) Bangun matriks $W$ dengan penanda `-`/`\infty` untuk rute kosong. 3) Bangun daftar pasangan berbobot. 4) Cocokkan tiap sisi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rute: $A-B$ ($10\text{ km}$), $A-C$ ($15\text{ km}$), $B-D$ ($12\text{ km}$), $C-D$ ($8\text{ km}$). Daftar: $A:[(B,10),(C,15)]$, $B:[(A,10),(D,12)]$, $C:[(A,15),(D,8)]$, $D:[(B,12),(C,8)]$. <strong>Latihan:</strong> Dari daftar $A:[(B,6),(C,9)]$, $B:[(A,6),(C,2)]$, $C:[(A,9),(B,2)]$, berapa total bobot seluruh sisi graf tak berarah tersebut? <strong>Kunci:</strong> Ada $3$ sisi unik dengan bobot $6, 9,$ dan $2$, sehingga total bobot $= 6+9+2 = 17$ (bukan $34$).</p>
  <h4>Batas Cakupan</h4><p>Contoh jaringan kecil untuk integrasi kedua representasi. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10A–B pada kasus nyata sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh angka bobot di daftar ketetanggaan tanpa membagi dua sehingga total bobot terhitung ganda.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Audit matriks bobot dan daftar berbobot terhadap salah tanda satuan, bobot tak simetris, atau pasangan kosong tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi ketidakkonsistenan bobot antarrepresentasi pada graf tak berarah.</p>
  <h4>Poin bahasan</h4><p>Uji $W=W^T$ untuk graf tak berarah; uji `len` sisi berhingga $=2|E|$; uji kecocokan tiap pasangan `(v, w)`.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berbobot tak berarah, pasangan $(u,v)$ dan $(v,u)$ wajib memiliki status ada/tidaknya sisi dan nilai bobot yang identik: $w_{ij}=w_{ji}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek simetri matriks $W$ (termasuk posisi $\infty$). 2) Jumlahkan semua bobot berhingga luar diagonal dan bagi $2$. 3) Bandingkan dengan daftar sisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada kasus $W$ dengan $w_{12}=10$ dan $w_{21}=12$ di graf tak berarah, langsung terdeteksi ketidakkonsistenan (kecuali memang rute berarah berbeda biaya pergi vs pulang). <strong>Latihan:</strong> Jika $W$ graf tak berarah memiliki $8$ sel bobot berhingga luar diagonal (tanpa gelang), berapa banyak sisi $|E|$ yang ada? <strong>Kunci:</strong> $8 / 2 = 4$ buah sisi berbobot.</p>
  <h4>Batas Cakupan</h4><p>Audit data numerik graf berbobot sebelum operasi penaksiran atau konversi. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi sebelum latihan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan satuan (misal satu sisi dalam jam, sisi lain dalam menit) dalam satu matriks $W$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun tabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyusun matriks bobot untuk jaringan berarah (biaya pergi tidak sama dengan biaya pulang).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggabungkan konsep graf berarah (Bab 9) dan bobot (Bab 10) dalam satu tabel.</p>
  <h4>Poin bahasan</h4><p>Matriks $W$ tak simetris; arti `w(u,v) != w(v,u)`; penandaan $\infty$ bila jalur balik tidak tersedia.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berbobot berarah, entri $w_{ij}$ adalah bobot busur $v_i\to v_j$ dan tidak perlu sama dengan $w_{ji}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan tabel $n\times n$ berisi $\infty$ di luar diagonal dan $0$ di diagonal. 2) Untuk tiap busur $(u\to v, c)$, ubah hanya sel $(u,v)$ menjadi $c$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika ongkos $A\to B$ adalah $5$ dan $B\to A$ adalah $8$, maka $w_{AB}=5$ dan $w_{BA}=8$ (tidak simetris). <strong>Latihan:</strong> Susun baris $X$ dari matriks bobot berarah bila busur dari $X$ adalah $(X\to Y, 4)$ dan $(X\to Z, 11)$ (urutan $X,Y,Z$). <strong>Kunci:</strong> Baris $X:[0, 4, 11]$.</p>
  <h4>Batas Cakupan</h4><p>Latihan gabungan graf berarah dan berbobot ukuran kecil. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9A dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai $w_{AB}$ ke $w_{BA}$ pada soal rute satu arah atau biaya tidak simetris.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir sel matriks bobot dan pasangan daftar berbobot untuk memastikan penanda $\infty$ dan bobot $0$ tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa apakah setiap sel kosong ditandai konsisten tanpa angka nol palsu.</p>
  <h4>Poin bahasan</h4><p>Verifikasi diagonal; verifikasi ketiadaan sisi dengan $\infty$; uji jumlah entri daftar $=2|E|$ (tak berarah) atau $|E|$ (berarah).</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian graf berbobot: setiap entri berhingga luar diagonal pada $W$ berkorespondensi satu-ke-satu dengan satu pasangan $(v,w)$ pada daftar ketetanggaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung banyak sel berhingga luar diagonal pada $W$. 2) Hitung total pasangan pada $Adj$. 3) Pastikan angkanya sama persis beserta nilai bobotnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf berarah $4$ simpul dengan $5$ busur berbobot wajib memiliki tepat $5$ sel berhingga luar diagonal pada $W$ dan tepat $5$ pasangan `(v, w)` pada $Adj^+$. <strong>Latihan:</strong> Pada suatu matriks bobot graf tak berarah $3\times 3$, terdapat $4$ sel $\infty$, $3$ sel $0$ di diagonal, dan $2$ sel bernilai $7$. Berapa $|E|$? <strong>Kunci:</strong> Ada $2$ sel berhingga luar diagonal bernilai $7$, maka $|E| = 2/2 = 1$ sisi berbobot $7$.</p>
  <h4>Batas Cakupan</h4><p>Audit akhir Bab 10 sebelum konversi antarrepresentasi Bab 11. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka Bab 11 (Mengubah antar representasi).</p>
  <h4>Kesalahan umum</h4><p>Menghitung sel diagonal bernilai $0$ sebagai sisi saat mengaudit jumlah sisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Mengubah antar representasi</h2></summary>
<p><strong>Catatan:</strong> Prosedur sistematis mengonversi matriks ketetanggaan menjadi daftar ketetanggaan, dan sebaliknya, tanpa kehilangan sisi.</p>
  <details>
  <summary><h3>A. Matriks menjadi daftar</h3></summary>
  <p><strong>Catatan:</strong> Algoritma baris-demi-baris untuk mengubah matriks ketetanggaan $A$ menjadi daftar ketetanggaan $Adj$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonversi matriks $A$ berukuran $n\times n$ menjadi daftar $Adj$ secara cepat dan bebas salah.</p>
  <h4>Poin bahasan</h4><p>Pemindaian baris $i$; mencatat indeks kolom $j$ dengan $a_{ij}\ne 0$; biaya waktu $\Theta(n^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mengonversi matriks ketetanggaan $A=[a_{ij}]$ berukuran $n\times n$ ke daftar $Adj$, setiap simpul $v_i$ diisi daftar $Adj[v_i] = \{v_j : a_{ij} \gt 0\}$ (dengan pengulangan bila multigraf).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca baris ke-$i$ dari kiri ke kanan. 2) Setiap kali menemukan $a_{ij}=1$, tambahkan label simpul $v_j$ ke $Adj[v_i]$. 3) Jika seluruh baris $0$, tulis $[\,]$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari baris $1:[0,1,0,1]$, $2:[1,0,1,0]$, $3:[0,1,0,1]$, $4:[1,0,1,0]$ diperoleh $1:[2,4]$, $2:[1,3]$, $3:[2,4]$, $4:[1,3]$. <strong>Latihan:</strong> Konversikan baris $a:[0,1,1,0]$, $b:[0,0,1,1]$, $c:[0,0,0,0]$, $d:[1,0,0,0]$ (graf berarah) menjadi $Adj^+$. <strong>Kunci:</strong> $a:[b,c]$, $b:[c,d]$, $c:[\,]$, $d:[a]$.</p>
  <h4>Batas Cakupan</h4><p>Konversi untuk graf sederhana/berarah; untuk graf berbobot ganti syarat $a_{ij}\gt 0$ menjadi $w_{ij}\ne \infty$ dan $i\ne j$. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2 dan Bab 4 menjadi prosedur konversi baku.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan baris kosong `c: []` untuk simpul muara atau terpencil saat memindai matriks.</p>
  </details>
  <details>
  <summary><h3>B. Daftar menjadi matriks</h3></summary>
  <p><strong>Catatan:</strong> Algoritma mengonversi daftar ketetanggaan $Adj$ menjadi matriks ketetanggaan $A$ berukuran $n\times n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun matriks ketetanggaan yang sah dari daftar ketetanggaan acak.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi matriks nol $n\times n$; pengisian $a_{uv}=1$ untuk tiap $v\in Adj[u]$; biaya $\Theta(n^2)$ (dominan inisialisasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mengubah daftar $Adj$ menjadi matriks $A$ berukuran $n\times n$: mulai dengan $A = 0_{n\times n}$, lalu untuk setiap $u\in V$ dan setiap $v\in Adj[u]$, tetapkan $a_{uv}=1$ (atau tambahkan $1$ bila multigraf).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan urutan baku simpul $v_1,\dots,v_n$. 2) Buat tabel $n\times n$ berisi semua $0$. 3) Untuk setiap pasangan $(u,v)$ dengan $v\in Adj[u]$, ubah sel $(u,v)$ menjadi $1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari daftar $a:[b,c], b:[a], c:[a]$: baris $a:[0,1,1]$, $b:[1,0,0]$, $c:[1,0,0]$. <strong>Latihan:</strong> Susun matriks ketetanggaan untuk daftar $1:[2,3]$, $2:[1,3]$, $3:[1,2]$. <strong>Kunci:</strong> Baris $1:[0,1,1]$, $2:[1,0,1]$, $3:[1,1,0]$ (matriks graf lengkap $K_3$).</p>
  <h4>Batas Cakupan</h4><p>Prosedur umum berlaku baik bagi graf tak berarah maupun berarah. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Kebalikan langsung dari Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Salah menukar baris dan kolom ketika mengonversi daftar graf berarah ke matriks.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Konversi pulang-pergi (*round-trip*) pada satu graf $4$ simpul $5$ sisi melalui ketiga representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonversi $A \to Adj \to M$ secara konsisten tanpa mengubah struktur graf asal.</p>
  <h4>Poin bahasan</h4><p>Pelabelan sisi unik saat masuk ke $M$; penghindaran duplikasi sisi $\{u,v\}$ dan $\{v,u\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat mengonversi daftar tak berarah $Adj$ menjadi matriks insidensi $M$, setiap sisi $\{v_i,v_j\}$ hanya dibuat satu kolom dengan syarat indeks $i \lt j$ (agar tidak terduplikasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Dari $A$, baca seluruh entri $1$ di baris untuk menyusun $Adj$. 2) Dari $Adj$, ambil hanya pasangan $(u,v)$ dengan urutan indeks $u \lt v$ sebagai kolom $e_1,\dots,e_m$. 3) Isi $M$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari $Adj$: $1:[2,3]$, $2:[1,3]$, $3:[1,2,4]$, $4:[3]$, pasangan $u\lt v$ adalah $e_1=\{1,2\}, e_2=\{1,3\}, e_3=\{2,3\}, e_4=\{3,4\}$ (tepat $4$ kolom di $M$). <strong>Latihan:</strong> Jika suatu daftar tak berarah memiliki $10$ entri total ($2|E|=10$), berapa banyak kolom yang harus terbentuk saat diubah ke matriks insidensi $M$? <strong>Kunci:</strong> Tepat $5$ kolom ($|E|=10/2=5$), dengan masing-masing kolom berisi tepat $2$ angka $1$.</p>
  <h4>Batas Cakupan</h4><p>Konversi graf tak berarah sederhana antara ketiga representasi. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membuat satu kolom untuk $(1,2)$ dan satu kolom lagi untuk $(2,1)$ saat menyusun $M$ sehingga kolom menjadi dua kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Uji kesetaraan graf sebelum dan sesudah konversi memakai vektor derajat, $|V|$, dan $|E|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan konversi tidak menghilangkan, menambah, atau membalik arah sisi.</p>
  <h4>Poin bahasan</h4><p>Cocokkan $|V|$; cocokkan $|E|$; cocokkan derajat tiap simpul; uji sampel $3$ sisi acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi representasi dari $R_1$ ke $R_2$ dianggap setara (*lossless*) jika dan hanya jika $|V|$, $|E|$, derajat tiap simpul, dan setiap pasangan tetangga bernilai identik di $R_1$ dan $R_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan $|V|$ dan $|E|$ kedua representasi. 2) Bandingkan barisan derajat berurutan per simpul. 3) Cek langsung $2$–$3$ pasangan sisi acak.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada contoh Bab 11C, vektor derajat di $Adj$ adalah $(2,2,3,1)$; jumlah baris di $M$ juga wajib $(2,2,3,1)$. <strong>Latihan:</strong> Setelah mengubah $A$ ke $Adj$, jumlah baris $A$ adalah $(3,2,2,1)$ tetapi panjang $Adj$ adalah $(3,2,1,1)$. Apa yang hilang? <strong>Kunci:</strong> Satu entri pada $Adj[v_3]$ terlewat saat memindai baris ke-$3$ matriks $A$ (total turun dari $8$ menjadi $7$).</p>
  <h4>Batas Cakupan</h4><p>Prosedur verifikasi hasil konversi. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup alur konversi Bab 11A–C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek total $|E|$ tanpa membandingkan derajat per simpul sehingga pertukaran dua sisi tak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat hasil konversi graf berarah melalui perbandingan jumlah baris/kolom matriks dan $Adj^+$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi tertukarnya $A$ dan $A^T$ saat mengonversi graf berarah.</p>
  <h4>Poin bahasan</h4><p>Cek $(u\to v)$ pada $(u,v)$ bukan $(v,u)$; cek derajat keluar $\deg^+(u) = |Adj^+[u]|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $v\in Adj^+[u]$, maka setelah konversi ke matriks berarah wajib berlaku $a_{uv}=1$ (bukan $a_{vu}=1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu simpul asal $u$ dengan $\deg^+(u) \ne \deg^-(u)$. 2) Pastikan panjang $Adj^+[u]$ sama dengan jumlah **baris** $u$ (bukan kolom $u$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $a:[b,c]$ dan $b:[\,]$, maka baris $a$ berjumlah $2$ dan baris $b$ berjumlah $0$; bila terbalik, matriks yang terbentuk adalah $A^T$. <strong>Latihan:</strong> Pada graf berarah dengan $1\to 2$ saja, jika seseorang menulis $a_{21}=1$, representasi apa yang sebenarnya ia buat? <strong>Kunci:</strong> Matriks graf transpos $G^T$ (arah busur terbalik menjadi $2\to 1$).</p>
  <h4>Batas Cakupan</h4><p>Audit orientasi busur pada hasil konversi graf berarah. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka Bab 12 (Kesalahan umum representasi).</p>
  <h4>Kesalahan umum</h4><p>Hanya memilih simpul berderajat seimbang ($\deg^+=\deg^-$) untuk menguji apakah $A$ tertukar dengan $A^T$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum representasi</h2></summary>
<p><strong>Catatan:</strong> Mendaftar kesalahan klasik saat menyusun dan membaca matriks serta daftar ketetanggaan beserta langkah perbaikannya.</p>
  <details>
  <summary><h3>A. Salah indeks simpul</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kesalahan umum tertukarnya nomor baris/kolom akibat urutan label simpul tidak konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi dan memperbaiki kesalahan pemetaan label simpul ke indeks matriks.</p>
  <h4>Poin bahasan</h4><p>Label huruf vs angka ($1$-based vs $0$-based); urutan berbeda antara baris dan kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan indeks terjadi ketika simpul $v_i$ tidak lagi menempati baris $i$ dan kolom $i$ secara konsisten, misalnya akibat mencampur indeks mulai $0$ dan mulai $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis nama simpul eksplisit di tepi kiri baris dan tepi atas kolom. 2) Cek setiap diagonal apakah benar $(v_i,v_i)$. 3) Gunakan satu konvensi indeks saja.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf dengan label $V=\{v_0,v_1,v_2\}$, mencatat sisi $\{v_0,v_2\}$ di posisi $(1,2)$ mengakibatkan graf yang salah seluruhnya. <strong>Latihan:</strong> Mengapa mencantumkan header nama simpul $(a,b,c,d)$ di samping matriks sangat disarankan saat mengerjakan soal manual? <strong>Kunci:</strong> Untuk mencegah pergeseran indeks saat melompati simpul yang tidak bertetangga dan memudahkan pemeriksaan silang.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan kesalahan teknis pencatatan. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Mengingat kembali aturan pengurutan Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan judul baris dan kolom pada kertas kerja lalu salah membaca baris ke-$3$ sebagai simpul ke-$2$.</p>
  </details>
  <details>
  <summary><h3>B. Lupa simetri</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus lupa mencerminkan entri $(i,j)$ ke $(j,i)$ pada graf tak berarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menemukan entri asimetris pada matriks atau daftar graf tak berarah dan memperbaikinya.</p>
  <h4>Poin bahasan</h4><p>Uji pasangan $(i,j)$ vs $(j,i)$; uji total entri ganjil; koreksi cermin ke daftar sisi asli.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu entri asimetris ($a_{ij}=1, a_{ji}=0$) pada graf tak berarah merusak lemma jabat tangan dan menghasilkan hasil salah saat menghitung derajat maupun $A^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan setiap $a_{ij}$ dengan $a_{ji}$. 2) Bila berbeda, **jangan menebak** — rujuk kembali ke daftar sisi atau gambar graf asli. 3) Samakan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika gambar graf menunjukkan sisi $\{2,4\}$, namun matriks menulis $a_{24}=1$ dan $a_{42}=0$, perbaiki menjadi $a_{42}=1$. <strong>Latihan:</strong> Pada graf tak berarah $3$ simpul, baris $1:[0,1,1]$, $2:[1,0,0]$, $3:[0,0,0]$. Pasangan indeks mana yang asimetris? <strong>Kunci:</strong> Pasangan $(1,3)$ dan $(3,1)$, karena $a_{13}=1$ sedangkan $a_{31}=0$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk graf tak berarah. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3A dengan audit kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Menghapus angka $1$ yang asimetris tanpa memeriksa gambar/soal asli (padahal seharusnya sisi itu ada).</p>
  </details>
  <details>
  <summary><h3>C. Salah membaca kolom</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kekeliruan umum saat membaca baris vs kolom pada matriks berarah atau matriks insidensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan pembacaan baris (asal/derajat) dan kolom (tujuan/sisi) secara tepat.</p>
  <h4>Poin bahasan</h4><p>Graf berarah: baris $=\deg^+$, kolom $=\deg^-$; insidensi: baris = simpul, kolom = sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks ketetanggaan berarah, sel $(i,j)$ berarti busur **dari baris $i$ ke kolom $j$**. Pada matriks insidensi, sel $(i,j)$ berarti keterkaitan **simpul baris $i$ dengan sisi kolom $j$**.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan arah panah kecil di sudut tabel (`Baris → Kolom`) untuk graf berarah. 2) Untuk matriks insidensi, beri label `e1, e2, ...` di atas kolom.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Siswa sering membaca $a_{13}=1$ sebagai busur $3\to 1$; padahal aturan baku menyatakan baris adalah asal ($1$) dan kolom adalah tujuan ($3$), yaitu $1\to 3$. <strong>Latihan:</strong> Pada matriks insidensi $M$ berukuran $4\times 6$, apakah angka $m_{25}=1$ berarti ada sisi antara simpul $2$ dan simpul $5$? <strong>Kunci:</strong> Tidak; $m_{25}=1$ berarti **simpul ke-$2$** merupakan salah satu ujung dari **sisi $e_5$** (grafnya bahkan hanya memiliki $4$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kekeliruan semantik baris-kolom. <strong>Sumber:</strong> Diestel (2005), <em>Graph Theory</em> (ed. ke-3), Bab 1.</p>
  <h4>Keterkaitan</h4><p>Menghindari percampuran Bab 5 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membaca kolom matriks insidensi sebagai simpul kedua alih-alih sebagai label sisi.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa 4 langkah terstruktur untuk memperbaiki tabel representasi graf yang terlanjur salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu melakukan perbaikan menyeluruh pada matriks/daftar graf tanpa meninggalkan galat sisa.</p>
  <h4>Poin bahasan</h4><p>Validasi $|V|$ & $|E|$; rujuk sumber primer; perbaiki lalu hitung ulang vektor derajat; uji silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur perbaikan efektif terdiri dari: (1) cocokkan $|V|$ & $|E|$, (2) periksa tiap sisi terhadap sumber asli, (3) pastikan sifat (simetri/diagonal/konvensi bobot), (4) hitung ulang derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tandai semua sel yang melanggar invarian (asimetri, diagonal salah, kolom insidensi $\ne 2$). 2) Cocokkan masing-masing ke soal asal. 3) Setelah diperbaiki, jalankan ulang uji jumlah total $=2|E|$ (atau $|E|$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menemukan $\sum a_{ij}=9$ pada graf tak berarah: periksa pasangan asimetris, temukan $a_{31}=0$ padahal $a_{13}=1$, cek soal ($\{1,3\}\in E$), ubah $a_{31}=1$, cek ulang $\sum a_{ij}=10$. <strong>Latihan:</strong> Mengapa memperbaiki entri yang salah tanpa mengecek ulang total derajat berisiko menyisakan galat kedua? <strong>Kunci:</strong> Karena dua kesalahan berlawanan (satu sisi hilang dan satu sisi palsu) dapat saling menutupi bila tidak dicek baris per baris.</p>
  <h4>Batas Cakupan</h4><p>Prosedur perbaikan manual umum sebelum mengerjakan latihan Bab 13–14. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Sintesis dari aturan pemeriksaan Bab 2–11.</p>
  <h4>Kesalahan umum</h4><p>Menambal satu angka supaya totalnya genap tanpa merujuk kembali daftar sisi soal.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mencatat laporan singkat audit kesalahan dan perbaikan beserta ukuran representasi final.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendokumentasikan alasan revisi sel dan memastikan metadata ukuran tetap akurat.</p>
  <h4>Poin bahasan</h4><p>Format catatan revisi: sel salah, nilai lama vs baru, dasar perbaikan, ukuran akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan audit yang baik menjelaskan *apa* yang diubah, *mengapa* diubah (mengacu invarian atau soal asal), dan *verifikasi akhir* ukuran maupun total derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat jenis kesalahan (indeks/simetri/bobot/baris-kolom). 2) Tulis sel yang diperbaiki. 3) Catat $|V|, |E|,$ dan ukuran representasi final.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Catatan contoh: 'Revisi sel $a_{31}: 0 \to 1$ karena $\{1,3\}\in E$ dan $a_{13}=1$. Hasil akhir: matriks $4\times 4$, simetris, $\sum a_{ij}=10=2|E|$.' <strong>Latihan:</strong> Sebutkan tiga elemen minimal dalam catatan perbaikan agar pembaca lain mudah mengaudit ulang. <strong>Kunci:</strong> (1) Lokasi sel/baris yang diperbaiki, (2) nilai sebelum dan sesudah beserta alasannya, dan (3) hasil cek ulang $|E|$ atau vektor derajat.</p>
  <h4>Batas Cakupan</h4><p>Standar pencatatan revisi. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka blok latihan intensif Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan alasan perbaikan sehingga kesalahan sama berulang pada kasus berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan matriks ketetanggaan</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan terarah menyusun, membaca, dan mengaudit matriks ketetanggaan dari berbagai deskripsi graf.</p>
  <details>
  <summary><h3>A. Soal menggambar</h3></summary>
  <p><strong>Catatan:</strong> Latihan menerjemahkan himpunan simpul $V$ dan sisi $E$ menjadi matriks ketetanggaan beserta sketsa grafnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonstruksi matriks ketetanggaan dari spesifikasi graf tak berarah dan berarah.</p>
  <h4>Poin bahasan</h4><p>Graf bintang $K_{1,3}$; graf roda kecil $W_4$; graf jalur $P_4$; identifikasi posisi $1$ dan $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf bintang $K_{1,k}$ dengan pusat $v_1$ dan daun $v_2,\dots,v_{k+1}$, baris $1$ berisi $[0,1,1,\dots,1]$ dan setiap baris daun $i\ge 2$ hanya memiliki satu angka $1$ di kolom $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar sketsa sederhana atau tuliskan daftar pasangan sisi. 2) Urutkan label simpul. 3) Isi matriks $A$ dan cek jumlah baris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf bintang $K_{1,3}$ ($V=\{1,2,3,4\}$, pusat $1$): baris $1:[0,1,1,1]$, baris $2,3,4:[1,0,0,0]$. <strong>Latihan:</strong> Susun matriks ketetanggaan graf jalur $P_4$ dengan urutan simpul $(1,2,3,4)$ dan sisi $\{1,2\},\{2,3\},\{3,4\}$. <strong>Kunci:</strong> Baris $1:[0,1,0,0]$, $2:[1,0,1,0]$, $3:[0,1,0,1]$, $4:[0,0,1,0]$. Total entri $1$ adalah $6=2\times 3$.</p>
  <h4>Batas Cakupan</h4><p>Latihan visual-ke-matriks pada graf standar berukuran kecil. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 2–3.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $a_{14}=a_{41}=1$ pada graf jalur $P_4$ sehingga tanpa sengaja menjadi siklus $C_4$.</p>
  </details>
  <details>
  <summary><h3>B. Soal membaca</h3></summary>
  <p><strong>Catatan:</strong> Latihan membaca kembali daftar sisi, derajat simpul, dan jenis graf dari sebuah matriks ketetanggaan yang diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu merekonstruksi struktur graf secara utuh hanya dari matriks ketetanggaannya.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi sisi dari segitiga atas; identifikasi simpul terpencil/daun; cek simetri dan gelang.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari matriks ketetanggaan $A$ tak berarah, himpunan sisi unik dibaca dari seluruh pasangan $(i,j)$ dengan $i\le j$ yang memenuhi $a_{ij}\gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah $A$ simetris (tak berarah) atau tidak (berarah). 2) Baca seluruh entri tak nol di segitiga atas ($i\le j$). 3) Tuliskan $V$, $E$, dan derajat tiap simpul.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks $4\times 4$ simetris baris $a:[0,1,1,0]$, $b:[1,0,0,0]$, $c:[1,0,0,0]$, $d:[0,0,0,0]$ menggambarkan graf dengan sisi $\{a,b\},\{a,c\}$ dan simpul terpencil $d$. <strong>Latihan:</strong> Baca $|V|$, $|E|$, dan himpunan sisi dari matriks berarah baris $1:[0,1,0]$, $2:[0,0,1]$, $3:[1,1,0]$. <strong>Kunci:</strong> $|V|=3$, $|E|=4$, himpunan busur $E=\{(1,2),(2,3),(3,1),(3,2)\}$.</p>
  <h4>Batas Cakupan</h4><p>Latihan pembacaan terbalik dari matriks ke struktur graf. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7 dan Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa pada graf berarah kita harus membaca seluruh sel matriks, bukan hanya segitiga atas.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan menggabungkan sifat matriks ketetanggaan dengan multigraf, gelang, atau bobot sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih aturan entri yang tepat saat soal mencampurkan lebih dari satu fitur graf.</p>
  <h4>Poin bahasan</h4><p>Konvensi gelang Rosen; bobot $\infty$ untuk sisi kosong; pembeda multigraf vs graf berbobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk soal campuran, periksa lebih dulu tiga atribut graf: (1) berarah/tak berarah, (2) ada/tidaknya gelang atau sisi ganda, dan (3) ada/tidaknya bobot.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Klasifikasikan jenis graf dari bunyi soal. 2) Nyatakan konvensi penulisan yang dipakai (mis. $\infty$ atau konvensi Rosen). 3) Isi tabel dan hitung $|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf tak berarah berbobot $3$ simpul: $\{a,b\}$ bobot $4$, $\{b,c\}$ bobot $9$ (tanpa $a-c$): baris $a:[0,4,\infty]$, $b:[4,0,9]$, $c:[\infty,9,0]$. <strong>Latihan:</strong> Graf tak berarah $3$ simpul memakai konvensi Rosen memiliki $1$ gelang di $a$, $2$ sisi sejajar antara $a$ dan $b$, serta $1$ sisi antara $b$ dan $c$. Tulis baris $a$ dan hitung $\deg(a)$. <strong>Kunci:</strong> Baris $a:[1, 2, 0]$. Derajat $\deg(a) = 2(1) + 2 + 0 = 4$.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis kecil untuk menguji ketelitian memilih konvensi. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3B–C dengan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlah baris $a:[1,2,0]$ langsung menjadi $3$ alih-alih $4$ saat memakai konvensi Rosen.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur pembahasan langkah demi langkah yang jelas dan dapat diaudit untuk soal matriks ketetanggaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyajikan jawaban soal matriks lengkap dengan alasan dan verifikasi invarian.</p>
  <h4>Poin bahasan</h4><p>Format pembahasan: klasifikasi graf, urutan simpul, tabel matriks, uji total/derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembahasan soal representasi dinyatakan lengkap bila memuat urutan simpul eksplisit, matriks final yang simetris/berarah sesuai soal, dan satu baris uji verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan jenis graf dan urutan simpul. 2) Sajikan tabel matriks. 3) Cantumkan cek jumlah entri dan derajat tiap simpul.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal $P_4$ (Bab 13A): jelaskan urutan $(1,2,3,4)$, tunjukkan matriks simetris dengan diagonal $0$, lalu cek $\sum a_{ij}=6=2|E|$ dan derajat $(1,2,2,1)$. <strong>Latihan:</strong> Sebutkan kesalahan paling fatal bila dalam pembahasan soal matriks bobot kita lupa menuliskan arti tanda `-` atau $\infty$. <strong>Kunci:</strong> Pembaca dapat mengira sel kosong sebagai bobot $0$, sehingga tidak jelas apakah sisi benar-benar tidak ada atau ada dengan biaya nol.</p>
  <h4>Batas Cakupan</h4><p>Standar dokumentasi pembahasan soal. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan kebiasaan verifikasi dari Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis tabel angka tanpa menuliskan urutan label simpul di sampingnya.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun tabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan merancang sendiri satu matriks ketetanggaan graf $5$ simpul yang memenuhi syarat derajat tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun matriks ketetanggaan graf sederhana dari barisan derajat target.</p>
  <h4>Poin bahasan</h4><p>Target barisan derajat sederhana; pengisian simetris tanpa gelang; verifikasi jumlah baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memenuhi barisan derajat target $(d_1,\dots,d_n)$ pada graf sederhana, isi baris dari derajat terbesar terlebih dahulu secara simetris dan periksa sisa kebutuhan derajat tiap simpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah $\sum d_i$ genap dan semua $d_i \le n-1$. 2) Hubungkan simpul berderajat terbesar ke simpul berderajat tertinggi berikutnya. 3) Isi $a_{ij}=a_{ji}=1$ dan cocokkan jumlah baris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk derajat $(2,2,2,2)$ pada $4$ simpul: isi siklus $C_4$ dengan baris $1:[0,1,0,1]$, $2:[1,0,1,0]$, $3:[0,1,0,1]$, $4:[1,0,1,0]$. <strong>Latihan:</strong> Susun satu matriks ketetanggaan graf sederhana $4$ simpul dengan barisan derajat $(3, 1, 1, 1)$. <strong>Kunci:</strong> Graf bintang $K_{1,3}$: baris $1:[0,1,1,1]$, $2:[1,0,0,0]$, $3:[1,0,0,0]$, $4:[1,0,0,0]$.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi graf sederhana berukuran kecil dari spesifikasi derajat. <strong>Sumber:</strong> Van Dooren (UCLouvain), <em>Graph Theory and Applications</em>.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7E dengan latihan konstruksi balik.</p>
  <h4>Kesalahan umum</h4><p>Mengisi angka $1$ pada diagonal ketika kehabisan pasangan simpul berbeda untuk memenuhi derajat.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir seluruh soal latihan Bab 13 dengan mencocokkan total entri dan simetri matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memvalidasi sendiri akurasi seluruh jawaban matriks ketetanggaan yang telah dikerjakan.</p>
  <h4>Poin bahasan</h4><p>Daftar cek: dimensi $n\times n$, diagonal, simetri (bila tak berarah), $\sum$ baris vs derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap matriks ketetanggaan yang benar pada graf sederhana harus lolos serentak keempat uji: persegi, diagonal $0$, simetris, dan $\sum a_{ij}=2|E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung dimensi. 2) Pindai diagonal. 3) Uji cermin $(i,j)$ vs $(j,i)$. 4) Verifikasi total angka $1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal bintang $K_{1,3}$ Bab 13E: ukuran $4\times 4$, diagonal $0$, simetris, total entri $=6=2\times 3$. <strong>Latihan:</strong> Jika dalam audit graf sederhana $5$ simpul ditemukan $a_{44}=1$ dan $\sum a_{ij}=9$, dua kesalahan apa yang terjadi? <strong>Kunci:</strong> (1) Diagonal tidak nol ($a_{44}=1$, gelang ilegal pada graf sederhana), dan (2) ada ketidaksimetrisan karena jumlah seluruh entri ganjil.</p>
  <h4>Batas Cakupan</h4><p>Checklist audit mandiri penutup Bab 13. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka Bab 14 (Latihan daftar ketetanggaan).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek cermin sel jauh dari diagonal seperti $(1,5)$ dan $(5,1)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan daftar ketetanggaan</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan menyusun, membaca, dan memverifikasi daftar ketetanggaan untuk graf tak berarah, berarah, dan berbobot.</p>
  <details>
  <summary><h3>A. Soal menyusun</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyusun daftar ketetanggaan terurut dari sekumpulan sisi acak maupun graf standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengubah daftar sisi mentah menjadi daftar ketetanggaan terurut yang bebas duplikasi.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan per simpul; pengurutan anggota; penyertaan simpul terpencil.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar ketetanggaan yang rapi menuliskan simpul kunci berurutan serta elemen setiap $Adj[v]$ berurutan naik tanpa pengulangan (untuk graf sederhana).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan baris kosong untuk semua $v\in V$. 2) Masukkan ujung pasangan untuk tiap sisi. 3) Urutkan anggota setiap baris dan hapus duplikat tak sengaja.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf siklus $C_5$ ($1-2-3-4-5-1$): $1:[2,5]$, $2:[1,3]$, $3:[2,4]$, $4:[3,5]$, $5:[1,4]$. <strong>Latihan:</strong> Susun daftar ketetanggaan terurut untuk graf $V=\{a,b,c,d,e\}$ dengan sisi $\{e,a\},\{b,d\},\{a,b\},\{c,b\}$. <strong>Kunci:</strong> $a:[b,e]$, $b:[a,c,d]$, $c:[b]$, $d:[b]$, $e:[a]$. Total entri $=8=2\times 4$.</p>
  <h4>Batas Cakupan</h4><p>Latihan penyusunan manual graf kecil hingga sedang. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan sisi $\{a,b\}$ hanya di baris $a$ dan lupa menambahkannya di baris $b$.</p>
  </details>
  <details>
  <summary><h3>B. Soal membaca</h3></summary>
  <p><strong>Catatan:</strong> Latihan mengekstrak jumlah sisi, simpul terpencil, derajat maksimum, dan pasangan bertetangga dari daftar $Adj$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjawab pertanyaan struktur graf langsung dari tabel daftar ketetanggaan.</p>
  <h4>Poin bahasan</h4><p>Hitung $|E|=\frac{1}{2}\sum |Adj[v]|$ (tak berarah) atau $\sum |Adj^+[v]|$ (berarah); cari simpul terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari daftar $Adj$ graf tak berarah sederhana, simpul $u$ dan $v$ bertetangga jika dan hanya jika $v\in Adj[u]$, dan simpul berderajat tertinggi adalah simpul dengan $|Adj[v]|$ terbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung panjang setiap baris $Adj[v]$. 2) Jumlahkan seluruh panjang baris (bagi $2$ bila tak berarah). 3) Identifikasi baris kosong (terpencil) dan baris terpanjang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $1:[2,3,4], 2:[1], 3:[1,4], 4:[1,3], 5:[\,]$: $|V|=5$, $|E|=8/2=4$, simpul terpencil $=5$, derajat maksimum simpul $1$ ($\deg=3$). <strong>Latihan:</strong> Dari daftar $Adj^+$ graf berarah $a:[b,c], b:[c], c:[d], d:[a,b]$, tentukan $|V|$, $|E|$, dan $\deg^+(d)$. <strong>Kunci:</strong> $|V|=4$, $|E|=2+1+1+2=6$ busur, $\deg^+(d)=2$.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan langsung tanpa perlu menggambar matriks. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4B dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Membagi dua total panjang daftar $Adj^+$ pada soal graf berarah.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan gabungan daftar ketetanggaan berarah berbobot dan konversinya ke daftar balik ($Adj^-$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengolah pasangan `(simpul, bobot)` pada graf berarah dan membalik arahnya secara tepat.</p>
  <h4>Poin bahasan</h4><p>Entri `(v, w)` pada $Adj^+[u]$; pembentukan $Adj^-$ dengan membalik `(u, w)` ke baris `v`.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berarah berbobot, $(v, w)\in Adj^+[u] \iff (u, w)\in Adj^-[v]$; bobot busur tetap tidak berubah saat berpindah ke daftar masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Siapkan baris kosong $Adj^-$ untuk semua simpul. 2) Untuk setiap $(v,w)$ di $Adj^+[u]$, tambahkan $(u,w)$ ke $Adj^-[v]$. 3) Verifikasi jumlah pasangan sama dengan $|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $Adj^+$ adalah $1:[(2,5),(3,2)]$, $2:[(3,4)]$, $3:[\,]$, maka $Adj^-$ adalah $1:[\,]$, $2:[(1,5)]$, $3:[(1,2),(2,4)]$. <strong>Latihan:</strong> Dari $Adj^+$ berbobot $A:[(B,8)]$, $B:[(C,3),(A,6)]$, $C:[\,]$, susun $Adj^-$ lengkap beserta bobotnya. <strong>Kunci:</strong> $A:[(B,6)]$, $B:[(A,8)]$, $C:[(B,3)]$.</p>
  <h4>Batas Cakupan</h4><p>Latihan integrasi Bab 9B dan Bab 10B. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep graf transpos $G^T$ CLRS 22.1-3 dengan bobot.</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai bobot $(A\to B, 8)$ dan $(B\to A, 6)$ saat menyusun daftar masuk.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun format pembahasan ringkas dan terverifikasi untuk soal daftar ketetanggaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyajikan jawaban daftar ketetanggaan disertai bukti kelengkapan $|V|, |E|,$ dan simetri/paritas.</p>
  <h4>Poin bahasan</h4><p>Format: tabel $Adj$ terurut, kolom panjang baris, verifikasi total $=2|E|$ (atau $|E|$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pembahasan daftar ketetanggaan yang lengkap mencantumkan seluruh simpul (termasuk yang kosong), total panjang daftar, dan uji minimal satu pasangan bolak-balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Sajikan $Adj$ urut abjad/angka. 2) Cantumkan $|Adj[v]|$ di tiap baris. 3) Tulis total dan nilai $|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada soal Bab 14A: $a:[b,e]$ ($2$), $b:[a,c,d]$ ($3$), $c:[b]$ ($1$), $d:[b]$ ($1$), $e:[a]$ ($1$). Total $=8 \Rightarrow |E|=4$. <strong>Latihan:</strong> Mengapa mengurutkan isi setiap $Adj[v]$ sangat membantu dalam pembahasan bersama? <strong>Kunci:</strong> Karena dua orang yang benar akan memperoleh teks daftar yang persis sama sehingga mudah dibandingkan baris demi baris.</p>
  <h4>Batas Cakupan</h4><p>Standar kerapian pembahasan soal. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Tidak menampilkan jumlah panjang baris sehingga entri yang hilang sulit terlihat.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat daftar ketetanggaan untuk menemukan duplikasi tetangga, gelang tersembunyi, atau pasangan satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengaudit satu tabel $Adj$ dan melaporkan secara presisi baris mana yang bermasalah.</p>
  <h4>Poin bahasan</h4><p>Cek `v not in Adj[v]`; cek tidak ada duplikat; cek $u\in Adj[v] \iff v\in Adj[u]$ (tak berarah).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga cek cepat daftar tak berarah sederhana: (1) tidak memuat nama simpul sendiri, (2) setiap simpul muncul paling banyak sekali per baris, (3) keanggotaan bersifat simetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pindai tiap baris mencari duplikat atau diri sendiri. 2) Untuk setiap $u\in Adj[v]$ dengan $v\lt u$, pastikan $v\in Adj[u]$. 3) Cocokkan total panjang dengan $2|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $a:[b,c,b], b:[a], c:[a]$: ditemukan duplikat `b` di baris `a` (total $5$ ganjil). <strong>Latihan:</strong> Temukan dua kesalahan pada daftar graf sederhana tak berarah: $1:[2,3]$, $2:[1,4]$, $3:[1]$, $4:[2,4]$. <strong>Kunci:</strong> (1) Gelang ilegal `4` ada di dalam `Adj[4]`, dan (2) total panjang $=7$ (ganjil) akibat gelang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Audit mandiri daftar ketetanggaan sederhana. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka soal cerita peta jaringan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek baris pertama dan mengabaikan baris terakhir tempat gelang tersembunyi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita peta jaringan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pilihan representasi graf pada soal cerita peta jaringan jalan, koneksi komputer, dan rute transportasi.</p>
  <details>
  <summary><h3>A. Membaca data sambungan</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak simpul, sisi, arah jalan (dua arah/satu arah), dan bobot jarak dari narasi soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun spesifikasi formal $(V,E,w)$ beserta status arah dari teks peta jaringan.</p>
  <h4>Poin bahasan</h4><p>Identifikasi simpul lokasi; ruas jalan satu arah vs dua arah; pencatatan satuan jarak/waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemodelan soal cerita graf menetapkan empat unsur: (1) himpunan simpul $V$, (2) himpunan sisi/busur $E$, (3) sifat berarah atau tak berarah, dan (4) fungsi bobot $w$ beserta satuannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Garis bawahi semua nama lokasi ($V$). 2) Daftarkan setiap sambungan beserta kata kunci 'dua arah' atau 'satu arah'. 3) Catat jarak atau waktu tempuh bila disebutkan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Narasi 'Halte $A$ terhubung dua arah ke $B$ ($4\text{ km}$) dan satu arah dari $B$ ke $C$ ($3\text{ km}$)' menghasilkan graf berarah berbobot dengan busur $(A\to B,4), (B\to A,4), (B\to C,3)$. <strong>Latihan:</strong> Sebuah jaringan pipa air memiliki $5$ tandon dan $6$ pipa penghubung dua arah dengan debit berbeda. Sebutkan $|V|$, $|E|$, sifat arah, dan jenis bobotnya. <strong>Kunci:</strong> $|V|=5$, $|E|=6$, tak berarah (dua arah), berbobot kapasitas/debit aliran.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada tahap ekstraksi data sebelum memilih tabel representasi. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan Buku 17 dengan teknik representasi Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kata 'satu arah' sehingga seluruh sambungan dimodelkan tak berarah.</p>
  </details>
  <details>
  <summary><h3>B. Memilih representasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah peta jaringan sebaiknya disimpan memakai matriks ketetanggaan/bobot, daftar ketetanggaan, atau matriks insidensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membenarkan pemilihan representasi peta jaringan berdasarkan ukuran $|V|, |E|,$ dan kebutuhan kueri.</p>
  <h4>Poin bahasan</h4><p>Jaringan jarang (daftar); jaringan kecil rapat (matriks); fokus atribut per ruas jalan (insidensi).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta jalan kota dan jaringan internet umumnya bersifat jarang (setiap persimpangan hanya terhubung ke $2$–$5$ persimpangan lain), sehingga daftar ketetanggaan paling hemat ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio $|E|$ terhadap $\binom{|V|}{2}$ (atau $|V|(|V|-1)$ bila berarah). 2) Tinjau pertanyaan utama pengguna (cek sambungan langsung vs baca semua rute keluar). 3) Pilih representasi optimal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Peta $200$ stasiun kereta dengan $250$ ruas rel dua arah ($D = \frac{500}{200\times 199}\approx 1{,}26\%$): daftar ketetanggaan hanya $200+500=700$ entri vs matriks $40.000$ sel. <strong>Latihan:</strong> Pilih representasi untuk matriks tarif pesawat langsung antar $6$ bandara yang seluruh rutenya saling terhubung ($30$ rute berarah). <strong>Kunci:</strong> Matriks bobot $6\times 6$ ($36$ sel), karena graf sangat rapat ($100\%$ rute ada) dan pencarian tarif $i\to j$ langsung di sel $(i,j)$.</p>
  <h4>Batas Cakupan</h4><p>Keputusan pemilihan representasi statis tanpa implementasi basis data fisik. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6D pada konteks dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Selalu memilih matriks bobot untuk peta jalan berskala ratusan hingga ribuan persimpangan.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keakuratan tabel jaringan terhadap narasi soal (tidak ada ruas hilang, terbalik arah, atau salah satuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu melakukan uji silang tabel peta jaringan terhadap kalimat asli soal cerita.</p>
  <h4>Poin bahasan</h4><p>Uji hitung jumlah ruas; uji arah jalan satu arah; uji konsistensi bobot bolak-balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kalimat sambungan pada soal cerita harus berkorespondensi tepat satu-ke-satu dengan entri pada representasi yang dibangun.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Centang setiap ruas jalan yang disebut di soal satu per satu. 2) Cek kembali ruas satu arah tidak tertulis dua arah. 3) Verifikasi seluruh nilai bobot dan satuannya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada contoh Bab 15A ($A\leftrightarrow B$ $4\text{ km}$, $B\to C$ $3\text{ km}$): total busur berarah $=3$ (bukan $2$ atau $4$), dan $w_{CB}=\infty$ (tidak ada jalur balik). <strong>Latihan:</strong> Jika peta berarah memiliki $4$ jalan dua arah dan $3$ jalan satu arah, berapa banyak entri berhingga luar diagonal pada matriks bobot $W$? <strong>Kunci:</strong> $2(4) + 3 = 11$ sel berhingga luar diagonal.</p>
  <h4>Batas Cakupan</h4><p>Audit ketepatan pemodelan soal cerita. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan data sebelum penarikan simpulan Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jalan dua arah sebagai $1$ busur saja saat mengaudit graf berarah campuran.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menjawab pertanyaan analitis dasar (simpul paling ramai, rute langsung, isolasi) langsung dari tabel representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyimpulkan fakta jaringan dari derajat, tetangga langsung, dan keberadaan sisi pada tabel.</p>
  <h4>Poin bahasan</h4><p>Simpul penghubung utama ($\deg$ terbesar); cek sambungan langsung; identifikasi simpul buntu/terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada peta jaringan, simpul dengan derajat tertinggi berperan sebagai hub utama, sedangkan simpul berderajat $1$ (tak berarah) berperan sebagai titik ujung/buntuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung vektor derajat dari representasi. 2) Identifikasi nilai maksimum (hub) dan minimum (ujung/terisolasi). 3) Jawab pertanyaan soal dalam kalimat lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada jaringan $A:[(B,5),(C,8),(D,3)], B:[(A,5)], C:[(A,8)], D:[(A,3)]$, kota $A$ adalah hub utama ($\deg=3$) dan $B,C,D$ adalah kota ujung. <strong>Latihan:</strong> Dari daftar $Adj^+$ jaringan jalan $P:[Q,R], Q:[S], R:[S], S:[\,]$, persimpangan mana yang tidak memiliki jalan keluar (buntu)? <strong>Kunci:</strong> Simpul $S$ ($\deg^+(S)=0$, tidak ada busur keluar).</p>
  <h4>Batas Cakupan</h4><p>Interpretasi struktur jaringan dasar; penentuan lintasan terpendek dibahas di Buku 29–30. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil Bab 7 dan Bab 9C ke konteks peta.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan simpul $S$ terisolasi padahal ada jalan masuk dari $Q$ dan $R$ ke $S$.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan spesifikasi jaringan, alasan pemilihan representasi, dan jumlah sel yang digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun ringkasan teknis satu paragraf untuk hasil pemodelan soal cerita peta jaringan.</p>
  <h4>Poin bahasan</h4><p>Ringkasan: $|V|, |E|$, arah/bobot, representasi terpilih, ukuran sel, dan perbandingan alternatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan pemodelan peta jaringan wajib mencantumkan dimensi ruang ($n^2$ vs $n+2m$ atau $n+m$) agar efisiensi dapat diverifikasi pembaca.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat $|V|$, $|E|$, dan sifat graf. 2) Tulis ukuran representasi terpilih dan perbandingannya. 3) Tambahkan satu kalimat simpulan hub/konektivitas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ringkasan: 'Jaringan $10$ halte, $12$ jalur dua arah berbobot ($D=26{,}7\%$): disimpan dengan daftar berbobot ($10+24=34$ entri), hemat $66\%$ dibanding matriks $10\times 10$.' <strong>Latihan:</strong> Berapa jumlah entri daftar keluar $Adj^+$ vs sel matriks untuk peta berarah $15$ simpul dan $20$ busur satu arah? <strong>Kunci:</strong> Daftar keluar: $15+20=35$ entri; Matriks: $15^2=225$ sel (daftar hemat $\approx 84{,}4\%$).</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi hasil pemodelan jaringan. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka penaksiran ukuran skala besar Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa membandingkan ukuran $Adj^+$ ($n+m$) terhadap $n^2$ menggunakan basis persen yang tepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir ukuran penyimpanan</h2></summary>
<p><strong>Catatan:</strong> Menghitung dan menaksir kebutuhan sel penyimpanan ketiga representasi saat jumlah simpul $|V|=n$ membesar.</p>
  <details>
  <summary><h3>A. Menghitung banyak sel</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus eksak jumlah sel/entri matriks ketetanggaan ($n^2$), daftar ($n+2m$ atau $n+m$), dan matriks insidensi ($nm$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung tepat jumlah sel penyimpanan untuk sembarang ukuran graf $(n,m)$.</p>
  <h4>Poin bahasan</h4><p>Matriks $n^2$; daftar tak berarah $n+2m$ (berarah $n+m$); insidensi $nm$; substitusi bilangan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf dengan $n=|V|$ simpul dan $m=|E|$ sisi: matriks ketetanggaan $=n^2$ sel, matriks insidensi $=nm$ sel, daftar tak berarah $=n+2m$ entri, dan daftar berarah $=n+m$ entri.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi apakah graf berarah atau tak berarah. 2) Substitusikan nilai $n$ dan $m$ ke masing-masing rumus. 3) Verifikasi satuan (sel atau entri).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk graf tak berarah $n=500, m=1000$: matriks ketetanggaan $=250.000$ sel; matriks insidensi $=500.000$ sel; daftar $=500+2000=2.500$ entri. <strong>Latihan:</strong> Hitung jumlah sel ketiga representasi untuk graf tak berarah dengan $n=100$ simpul dan $m=400$ sisi. <strong>Kunci:</strong> Matriks ketetanggaan $=10.000$ sel; daftar ketetanggaan $=100+800=900$ entri; matriks insidensi $=100\times 400=40.000$ sel.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan jumlah sel/entri konseptual tanpa menghitung ukuran byte spesifik tipe data. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Perluasan kuantitatif langsung dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $n+2m$ pada graf berarah yang hanya menyimpan daftar keluar $Adj^+$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pertumbuhan ruang saat $n$ digandakan ($n \to 2n$) pada graf jarang ($m=2n$) versus graf rapat ($m\approx n^2/4$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memprediksi pelipatan ukuran penyimpanan ketika ukuran graf bertambah dua kali lipat.</p>
  <h4>Poin bahasan</h4><p>Penskalaan kuadratik ($4\times$) pada $n^2$; penskalaan linear ($2\times$) pada daftar graf jarang; penskalaan kuadratik/kubik pada $nm$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika $n$ dilipatduakan ($n\to 2n$): ukuran matriks ketetanggaan $n^2$ selalu naik menjadi $4\times$ lipat. Pada graf jarang ($m=cn$), ukuran daftar naik hanya $2\times$ lipat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ukuran awal $(n,m)$ dan ukuran baru $(2n,m')$. 2) Bagi ukuran baru dengan ukuran awal untuk mencari faktor skala. 3) Bandingkan faktor skala antarrepresentasi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf jarang $m=2n$: saat $n=100\to 200$, matriks melonjak $10.000\to 40.000$ ($4\times$), sedangkan daftar naik $500\to 1.000$ ($2\times$). <strong>Latihan:</strong> Jika graf berupa pohon ($m=n-1$) dan $n$ dinaikkan dari $50$ menjadi $100$, berapa kali lipat kenaikan ukuran matriks insidensi ($nm$)? <strong>Kunci:</strong> Awal: $50\times 49=2.450$. Baru: $100\times 99=9.900$. Naik $\approx 4{,}04\times$ lipat (kuadratik).</p>
  <h4>Batas Cakupan</h4><p>Analisis penskalaan diskrit sederhana tanpa notasi limit lanjut. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menguatkan intuisi efisiensi ruang Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran daftar pada graf rapat ikut naik linear $2\times$ (padahal saat $m=\Theta(n^2)$, daftar juga naik $4\times$).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit kewajaran hasil taksiran penyimpanan dengan mengecek batas maksimum $m\le \binom{n}{2}$ untuk graf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menolak taksiran ukuran graf sederhana yang melanggar batas maksimum sisi.</p>
  <h4>Poin bahasan</h4><p>Batas $m_{\max}=n(n-1)/2$ (tak berarah) dan $n(n-1)$ (berarah); cek rasio $m/n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana tak berarah dengan $n$ simpul, nilai $m$ tidak pernah melebihi $\frac{n(n-1)}{2}$, sehingga $n+2m \le n^2$ selalu berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $m_{\max}=\frac{n(n-1)}{2}$ (atau $n(n-1)$ jika berarah). 2) Pastikan $m \le m_{\max}$. 3) Pastikan taksiran daftar tak berarah tidak melebihi $n^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Seseorang melaporkan graf sederhana tak berarah $n=10$ dengan daftar berukuran $n+2m=120 \gt 10^2=100$. Ini pasti salah karena $m_{\max}=45$ ($n+2m_{\max}=100$). <strong>Latihan:</strong> Mungkinkah sebuah graf sederhana tak berarah memiliki $n=8$ dan matriks insidensi berukuran $8\times 30 = 240$ sel? <strong>Kunci:</strong> Tidak mungkin, karena maksimum sisi graf sederhana $8$ simpul adalah $\binom{8}{2}=28 \lt 30$.</p>
  <h4>Batas Cakupan</h4><p>Audit batas kombinasi sisi graf sederhana. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 16A–B dengan validasi numerik.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa batas $m_{\max}$ untuk graf berarah adalah $n(n-1)$, dua kali lipat batas tak berarah.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pedoman praktis penaksiran kapasitas penyimpanan untuk berbagai kelas jaringan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyimpulkan strategi penyimpanan hemat memori berdasarkan orde pertumbuhan $|V|$ dan $|E|$.</p>
  <h4>Poin bahasan</h4><p>Orde ruang $\Theta(n^2)$ vs $\Theta(n+m)$ vs $\Theta(nm)$; catatan dampak ruang kosong ($0$/$\infty$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf jarang berskala besar, persentase sel bernilai $0$ (kosong) dalam matriks ketetanggaan mendekati $100\%$, yaitu $1 - \frac{2m}{n^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kepadatan $D=\frac{2m}{n(n-1)}$ (tak berarah). 2) Hitung proporsi sel terbuang ($1-\frac{2m}{n^2}$). 3) Rumuskan rekomendasi penyimpanan dalam satu kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=1000, m=3000$: kepadatan hanya $0{,}6\%$, artinya $99{,}4\%$ dari $1.000.000$ sel matriks berisi angka $0$. <strong>Latihan:</strong> Hitung persentase sel bernilai $0$ pada matriks ketetanggaan graf tak berarah $n=20, m=20$ (misal siklus $C_{20}$). <strong>Kunci:</strong> Total sel $=400$, sel bernilai $1$ sebanyak $2(20)=40$, jadi sel bernilai $0$ sebanyak $360/400 = 90\%$.</p>
  <h4>Batas Cakupan</h4><p>Pedoman efisiensi ruang tingkat pemodelan diskrit. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi skala penyimpanan sebelum latihan Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung persentase sel bernilai $1$ dengan membagi $m$ (bukan $2m$) terhadap $n^2$ pada graf tak berarah.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyusun tabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyusun tabel perbandingan ukuran penyimpanan untuk $n=10, 50,$ dan $100$ pada kepadatan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengisi tabel komparatif $n^2$, $n+2m$, dan $nm$ secara rapi dan akurat.</p>
  <h4>Poin bahasan</h4><p>Tabel $3$ baris skenario; perhitungan rasio penghematan; penentuan pemenang efisiensi ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan ukuran selalu mencantumkan parameter $(n,m)$, tiga kolom jumlah sel/entri, dan satu kolom pilihan terhemat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan nilai $(n,m)$ tiap baris skenario. 2) Hitung $n^2$, $n+2m$, dan $nm$. 3) Tandai nilai terkecil di tiap baris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $(n=10, m=15)$: $n^2=100$, $n+2m=40$ (terhemat), $nm=150$. <strong>Latihan:</strong> Lengkapi satu baris tabel untuk graf tak berarah $(n=40, m=60)$: hitung $n^2$, $n+2m$, dan $nm$. <strong>Kunci:</strong> $n^2 = 1.600$ sel, $n+2m = 40+120 = 160$ entri (terhemat), $nm = 40\times 60 = 2.400$ sel.</p>
  <h4>Batas Cakupan</h4><p>Latihan komputasi tabel komparatif. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menguji kelancaran Bab 16A–D sebelum audit Bab 16F.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai $m=60$ tanpa mengalikannya dua saat menghitung kolom daftar tak berarah.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit akhir perhitungan ukuran dan persentase penghematan pada tabel perbandingan Bab 16E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi salah hitung nol atau pembagi persen pada tabel taksiran penyimpanan.</p>
  <h4>Poin bahasan</h4><p>Uji silang $n\times n$ dan $n\times m$; uji urutan besar ($n+2m \le n^2$); uji ulang pembagian persen.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek kewajaran cepat: jika $m \gt n$, maka pada tabel taksiran wajib berlaku $nm \gt n^2 \ge n+2m$ (untuk graf sederhana tak berarah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa posisi angka nol pada perkalian puluhan/ratusan. 2) Cek pertidaksamaan $n+2m \le n^2$. 3) Cek apakah $nm \gt n^2$ tepat saat $m \gt n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada baris $(n=40, m=60)$: karena $m=60 \gt n=40$, benar bahwa $2.400 \gt 1.600 \gt 160$. <strong>Latihan:</strong> Mengapa hasil hitungan $n^2=1.600, n+2m=160, nm=240$ untuk $(n=40, m=60)$ langsung ketahuan salah? <strong>Kunci:</strong> Karena $m=60 \gt n=40$ mewajibkan $nm \gt n^2$, sedangkan $240 \lt 1.600$ (kurang satu angka nol pada $40\times 60=2.400$).</p>
  <h4>Batas Cakupan</h4><p>Audit kewajaran orde dan angka nol. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka sintesis gabungan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Salah menempatkan nol pada perkalian puluhan tanpa melakukan cek perbandingan orde.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan representasi</h2></summary>
<p><strong>Catatan:</strong> Sintesis lengkap membaca satu graf, menyusunnya dalam dua representasi berbeda, lalu membuktikan kesesuaiannya.</p>
  <details>
  <summary><h3>A. Membaca graf</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis spesifikasi graf secara utuh: simpul, sisi, arah, gelang/sisi ganda, dan bobot sebelum memilih dua representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menginventarisasi seluruh atribut graf dari gambar atau narasi soal secara lengkap.</p>
  <h4>Poin bahasan</h4><p>Inventaris $|V|, |E|$, sifat arah, kesederhanaan, dan bobot; pemilihan dua representasi saling melengkapi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebelum menyusun dua representasi bagi satu graf $G=(V,E)$, kita menetapkan secara tegas: daftar terurut $V$, daftar berlabel $E$, arah sisi, dan konvensi bobot/gelang.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung dan urutkan seluruh simpul $V$. 2) Daftarkan seluruh sisi $E$ beserta bobot/arahnya. 3) Tetapkan dua representasi yang akan dibangun (mis. matriks ketetanggaan dan daftar ketetanggaan).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf jaringan $V=\{a,b,c,d\}$ dengan sisi tak berarah $\{a,b\},\{a,c\},\{b,c\},\{c,d\}$ ($|V|=4, |E|=4$, sederhana). <strong>Latihan:</strong> Dari narasi 'empat server terhubung membentuk cincin dengan satu sambungan diagonal', tentukan $|V|$, $|E|$, dan sifat grafnya. <strong>Kunci:</strong> $|V|=4$, $|E|=5$ ($4$ sisi cincin + $1$ diagonal), tak berarah, sederhana ($K_4$ minus satu sisi).</p>
  <h4>Batas Cakupan</h4><p>Tahap inventarisasi sebelum konstruksi ganda Bab 17B. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh konsep Bab 1–10.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengisi tabel sebelum memastikan jumlah sisi dan urutan simpul.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun dua cara</h3></summary>
  <p><strong>Catatan:</strong> Membangun matriks ketetanggaan $A$ dan daftar ketetanggaan $Adj$ (atau matriks insidensi $M$) untuk graf yang sama secara paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghasilkan dua representasi berbeda yang akurat dari satu graf.</p>
  <h4>Poin bahasan</h4><p>Konstruksi matriks $A$ dan daftar $Adj$ (atau insidensi $M$); menjaga urutan label identik di keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua representasi berbeda $R_1$ dan $R_2$ dari graf yang sama wajib memakai urutan simpul yang sama agar pemeriksaan silang baris-ke-baris langsung terlihat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun representasi pertama ($A$ atau $M$). 2) Susun representasi kedua ($Adj$) dari daftar sisi asli — jangan menyalin buta dari $R_1$ agar kesalahan awal tidak ikut terbawa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf Bab 17A ($V=\{a,b,c,d\}$, $E=\{\{a,b\},\{a,c\},\{b,c\},\{c,d\}\}$): matriks $A$ baris $a:[0,1,1,0], b:[1,0,1,0], c:[1,1,0,1], d:[0,0,1,0]$; daftar $a:[b,c], b:[a,c], c:[a,b,d], d:[c]$. <strong>Latihan:</strong> Susun matriks ketetanggaan $A$ dan daftar $Adj$ untuk graf $K_4$ minus satu sisi $\{a,d\}$ (urutan $a,b,c,d$). <strong>Kunci:</strong> $A$: $a:[0,1,1,0], b:[1,0,1,1], c:[1,1,0,1], d:[0,1,1,0]$. $Adj$: $a:[b,c], b:[a,c,d], c:[a,b,d], d:[b,c]$.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi dua arah secara independen untuk mencegah galat berantai. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2, Bab 4, dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyusun $Adj$ hanya dengan menyalin baris $A$ yang sudah terlanjur salah ketik.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa kesesuaian</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi silang baris-demi-baris antara dua representasi untuk memastikan keduanya benar-benar merepresentasikan graf identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan kesetaraan dua representasi memakai vektor derajat, total sisi, dan pencocokan tetangga.</p>
  <h4>Poin bahasan</h4><p>Uji vektor derajat identik; uji jumlah entri ($2|E|$ atau $|E|$); uji pasangan simpul tiap baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua representasi $R_1$ dan $R_2$ konsisten jika dan hanya jika untuk setiap simpul $v_i\in V$, himpunan tetangga yang dikodekan di baris $i$ pada $R_1$ tepat sama dengan himpunan tetangga pada $R_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cocokkan vektor derajat $(d_1,\dots,d_n)$ keduanya. 2) Cocokkan jumlah sisi $|E|$. 3) Periksa kecocokan indeks kolom bernilai $1$ pada $A$ dengan nama simpul di $Adj$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada Bab 17B: vektor derajat $A$ adalah $(2,2,3,1)$ dan panjang $Adj$ juga $(2,2,3,1)$; baris $c$ pada $A$ aktif di kolom $1,2,4$ sesuai $Adj[c]=[a,b,d]$. <strong>Latihan:</strong> Pada graf tak berarah, baris $b$ pada $A$ adalah $[1,0,1,0]$ sedangkan $Adj[b]=[a,d]$. Di mana letak ketidaksesuaiannya? <strong>Kunci:</strong> Pada $A$ tetangga $b$ adalah $\{a,c\}$ (kolom $1$ dan $3$), sedangkan pada $Adj$ tertulis $\{a,d\}$; salah satu dari keduanya keliru menulis $c$ vs $d$.</p>
  <h4>Batas Cakupan</h4><p>Audit kesesuaian dua representasi. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menguatkan metode verifikasi Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Merasa cukup hanya karena jumlah derajat kedua representasi sama $(2,2,3,1)$ tanpa memeriksa apakah label tetangganya identik.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan representasi mana yang lebih unggul untuk disimpan pada graf yang baru diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih dan mempertahankan satu representasi terbaik berdasarkan ukuran dan kebutuhan akses.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ukuran ($n^2$ vs $n+2m$); kemudahan cek sisi $O(1)$ vs iterasi tetangga.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan akhir representasi menyandingkan fakta ruang penyimpanan, kecepatan kueri utama, dan sifat kerapatan graf.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat ukuran numerik kedua representasi. 2) Sebutkan operasi utama yang dibutuhkan kasus tersebut. 3) Nyatakan pilihan akhir beserta satu alasan kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada graf $4$ simpul $4$ sisi: matriks butuh $16$ sel sedangkan daftar butuh $4+8=12$ entri; daftar lebih ringkas dan mudah ditelusuri, namun matriks sangat praktis untuk menghitung $A^2$. <strong>Latihan:</strong> Untuk graf lengkap $K_{20}$ ($n=20, m=190$), bandingkan ukuran $A$ ($n^2$) dan daftar ($n+2m$). Mana yang lebih cocok untuk cek cepat $\{u,v\}\in E$? <strong>Kunci:</strong> $n^2 = 400$ sel dan $n+2m = 20+380 = 400$ entri (sama besar). Matriks $A$ jelas lebih unggul karena cek $\{u,v\}\in E$ berlangsung dalam $O(1)$.</p>
  <h4>Batas Cakupan</h4><p>Sintesis pemilihan representasi. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan integrasi Bab 17 sebelum kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyertakan perbandingan angka ketika memberikan rekomendasi representasi.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi sel</h3></summary>
  <p><strong>Catatan:</strong> Audit terakhir kelengkapan label, konvensi, dan verifikasi jumlah sel pada kedua tabel representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan seluruh tabel representasi bebas kesalahan teknis sebelum masuk kajian kasus penutup.</p>
  <h4>Poin bahasan</h4><p>Uji label simpul; uji konvensi gelang/bobot; uji simetri; uji total $=2|E|$ (atau $|E|$).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel representasi siap arsip memuat: judul/urutan simpul, konvensi tanda ($0$/$1$/$\infty$/arah), seluruh sel terisi tanpa kosong ambigu, dan baris audit total.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek label baris dan kolom. 2) Pastikan tidak ada sel kosong tak terdefinisi. 3) Tandai lulus setelah total entri cocok $|E|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Arsip lulus uji untuk graf Bab 17A: urutan $(a,b,c,d)$, tak berarah sederhana, matriks simetris $4\times 4$ ($\sum=8$), daftar panjang $(2,2,3,1)$ ($\sum=8$). <strong>Latihan:</strong> Sebutkan satu syarat penting sebelum tabel matriks bobot boleh diarsipkan bersama daftar berbobot. <strong>Kunci:</strong> Pastikan satuan bobot (mis. km/menit) serta arti simbol untuk 'tidak ada sisi' ($\infty$ atau `-`) tertulis jelas di keduanya.</p>
  <h4>Batas Cakupan</h4><p>Audit kelayakan akhir Bab 17. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 10 §10.3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyisakan sel kosong tanpa tanda `-` atau $\infty$ sehingga membingungkan apakah data belum diisi atau sisi memang tidak ada.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus basis data rute</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus penutup memodelkan basis data rute antarkota nyata menggunakan representasi graf berarah berbobot dan evaluasi kapasitas ruang.</p>
  <details>
  <summary><h3>A. Membaca daftar rute</h3></summary>
  <p><strong>Catatan:</strong> Mengurai tabel data rute (asal, tujuan, jarak/waktu) menjadi parameter graf $(V, E, w)$ lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengidentifikasi simpul kota, busur berarah, duplikasi rute, dan satuan bobot dari data mentah.</p>
  <h4>Poin bahasan</h4><p>Kolom `Asal`, `Tujuan`, `Jarak (km)`; deteksi rute satu arah vs dua arah; hitungan $|V|$ dan $|E|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel basis data rute `(Asal, Tujuan, Bobot)` merupakan representasi **daftar sisi (*edge list*)** yang memetakan setiap baris ke satu busur berarah berbobot $(u\to v, w)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kumpulkan seluruh nama kota unik dari kolom `Asal` dan `Tujuan` untuk memperoleh $|V|$. 2) Hitung baris rute valid sebagai $|E|$. 3) Periksa apakah terdapat pasangan balik $(v\to u)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Data $5$ baris rute antar $4$ kota $(A,B,C,D)$: $(A\to B,120), (B\to A,120), (A\to C,85), (B\to D,150), (C\to D,95)$ memiliki $|V|=4, |E|=5$ (rute $A\leftrightarrow B$ dua arah, lainnya satu arah). <strong>Latihan:</strong> Dari tabel rute $(P\to Q, 10), (Q\to R, 25), (R\to P, 15), (P\to R, 30)$, tentukan $|V|$, $|E|$, serta kota yang memiliki rute keluar terbanyak. <strong>Kunci:</strong> $|V|=3$, $|E|=4$. Kota $P$ memiliki rute keluar terbanyak ($\deg^+(P)=2$: ke $Q$ dan $R$).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan tabel rute mentah tanpa membahas bahasa kueri SQL. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Penerapan puncak Bab 9, Bab 10, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan rute $A\to B$ dan $B\to A$ secara keliru sehingga mengira $|E|=4$ bukan $5$ busur berarah.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun representasi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan daftar rute menjadi matriks bobot berarah $W$ dan daftar keluar berbobot $Adj^+$ sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun dua representasi produksi basis data rute secara akurat dari data mentah.</p>
  <h4>Poin bahasan</h4><p>Matriks $W$ dengan diagonal $0$ dan sisi tak ada $=\infty$; daftar $Adj^+$ berisi pasangan `(tujuan, jarak)`.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada basis data rute berarah, setiap baris rute `(u, v, w)` menghasilkan entri $W[u][v] = w$ serta pasangan `(v, w)` di dalam $Adj^+[u]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Inisialisasi matriks $W$ berukuran $|V|\times|V|$ dengan diagonal $0$ dan luar diagonal $\infty$. 2) Isi tiap busur `(u, v, w)` ke $W$ dan $Adj^+[u]$. 3) Pertahankan satuan jarak secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk data Bab 18A: $Adj^+$ adalah $A:[(B,120),(C,85)]$, $B:[(A,120),(D,150)]$, $C:[(D,95)]$, $D:[\,]$. Pada $W$, baris $D$ adalah $[\infty,\infty,\infty,0]$. <strong>Latihan:</strong> Tuliskan baris $Q$ dari matriks $W$ dan $Adj^+[Q]$ untuk data soal Bab 18A (urutan $P,Q,R$). <strong>Kunci:</strong> Baris $Q$ pada $W$: $[\infty, 0, 25]$. Daftar $Adj^+[Q]:[(R, 25)]$.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ganda representasi rute antarkota. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9B, Bab 10A–B, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengisi $W[D][B]=150$ padahal rute dari $B$ ke $D$ bersifat satu arah saja.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Audit menyeluruh konsistensi antara daftar rute asal, matriks $W$, dan daftar keluar $Adj^+$ beserta jumlah derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan tidak ada rute hilang, bobot salah ketik, atau arah terbalik.</p>
  <h4>Poin bahasan</h4><p>Uji $\sum \deg^+ = \sum \deg^- = |E|$; uji jumlah sel berhingga luar diagonal $=|E|$; uji sampel bobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga representasi (daftar rute, matriks $W$, dan $Adj^+$) dinyatakan sinkron bila total busur, total bobot seluruh busur, dan seluruh pasangan $(u,v,w)$ identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung total busur di ketiga sumber (harus $=|E|$). 2) Jumlahkan seluruh bobot di daftar rute dan cocokkan dengan jumlah sel berhingga luar diagonal $W$ serta $Adj^+$. 3) Pastikan kota tanpa rute keluar memiliki $Adj^+=[\,]$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada kasus Bab 18A–B: $|E|=5$, total bobot $=120+120+85+150+95=570\text{ km}$ pada daftar rute, $W$, maupun $Adj^+$. <strong>Latihan:</strong> Bila jumlah sel berhingga luar diagonal pada $W$ adalah $5$ tetapi total bobotnya $560\text{ km}$ (seharusnya $570\text{ km}$), apa tindakan yang tepat? <strong>Kunci:</strong> Bandingkan satu per satu bobot pada tiap baris `W` dengan daftar rute asal untuk menemukan sel yang kurang $10\text{ km}$ (salah salin angka).</p>
  <h4>Batas Cakupan</h4><p>Audit integritas numerik basis data rute. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menjamin kebenaran penuh sebelum simpulan Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek banyak rute $|E|=5$ tanpa menjumlahkan bobot sehingga salah salin jarak lolos.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan evaluasi pemilihan representasi terbaik untuk basis data rute berskala kecil vs nasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyimpulkan trade-off ruang dan kueri antara matriks bobot dan daftar keluar berbobot.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $n^2$ vs $n+m$; skenario $n=4$ (kecil) vs $n=500, m=1500$ (nasional).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk basis data rute nasional yang jarang ($m \ll n^2$), daftar keluar berbobot $\Theta(n+m)$ jauh lebih hemat ruang daripada matriks bobot $\Theta(n^2)$ yang didominasi $\infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan ukuran kedua opsi untuk skala kecil dan skala besar. 2) Catat jenis kueri utama (tampilkan semua rute dari kota $X$ vs cek jarak langsung $X\to Y$). 3) Tarik rekomendasi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada skala $n=4, m=5$: $W=16$ sel vs $Adj^+=9$ entri (selisih tipis). Pada skala $n=500, m=1500$: $W=250.000$ sel ($99{,}4\%$ berisi $\infty$) vs $Adj^+=2.000$ entri (hemat $99{,}2\%$). <strong>Latihan:</strong> Kapan matriks bobot $W$ lebih tepat dipilih daripada daftar keluar pada kasus basis data rute? <strong>Kunci:</strong> Ketika jumlah kota relatif kecil dan hampir seluruh pasangan kota memiliki rute langsung (graf rapat) serta aplikasi sering menanyakan tarif langsung $X\to Y$ dalam $O(1)$.</p>
  <h4>Batas Cakupan</h4><p>Simpulan strategis berbasis bukti numerik. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan konsep Buku 18 (*Representasi Graf*).</p>
  <h4>Kesalahan umum</h4><p>Menganjurkan matriks bobot $n\times n$ tanpa menghitung berapa persen selnya akan terisi $\infty$.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat ukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengarsipkan ringkasan akhir kajian kasus: metadata graf, hasil audit bobot, dan perbandingan ukuran ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun dokumentasi akhir yang lengkap, rapi, dan siap diteruskan ke buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Struktur arsip akhir: $|V|, |E|$, total bobot, ukuran $W$ vs $Adj^+$, rekomendasi, dan rujukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip kajian kasus akhir memuat identitas jaringan, satuan bobot, hasil verifikasi konsistensi ($|E|$ dan total bobot), serta metrik ruang penyimpanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat $|V|, |E|,$ arah, dan satuan bobot. 2) Tulis ukuran $W$, $Adj^+$, dan persentase penghematan. 3) Simpan hasil audit bobot dan rujukan sumber primer.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Arsip: 'Basis Data Rute ($4$ kota, $5$ busur berarah, total $570\text{ km}$): $W=16$ sel, $Adj^+=9$ entri (hemat $43{,}8\%$). Proyeksi $500$ kota/$1500$ rute: $Adj^+$ hemat $99{,}2\%$. Terverifikasi.' <strong>Latihan:</strong> Sebutkan tiga metrik wajib pada catatan akhir kajian kasus agar pembaca dapat mereproduksi keputusan pemilihan representasi. <strong>Kunci:</strong> (1) Ukuran graf $|V|$ dan $|E|$ beserta sifat arah/bobotnya, (2) jumlah sel/entri masing-masing representasi ($n^2$ vs $n+m$), dan (3) persentase penghematan atau proporsi sel kosong ($\infty$).</p>
  <h4>Batas Cakupan</h4><p>Penutup dokumentatif seluruh Blueprint Buku 18. <strong>Sumber:</strong> Cormen et al. (2009), <em>Introduction to Algorithms</em> (ed. ke-3), Bab 22 §22.1.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 18 dalam rumpun 04. Teori Graf Dasar cabang Matematika Diskrit (persiapan Buku 19–23 dan Buku 28).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tabel tanpa mencatat satuan bobot dan total hasil audit.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2009). <em>Introduction to Algorithms</em> (ed. ke-3). MIT Press. (Bab 22 §22.1: Representations of Graphs)</li>
  <li>Diestel, R. (2005). <em>Graph Theory</em> (ed. ke-3). Springer. <a href="https://www.dcs.fmph.uniba.sk/~macajova/TG/DiestelGraphTheoryIII.pdf">https://www.dcs.fmph.uniba.sk/~macajova/TG/DiestelGraphTheoryIII.pdf</a> (Bab 1: The Basics — matriks ketetanggaan dan insidensi)</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill. <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a> (Bab 10 §10.3: Representing Graphs and Graph Isomorphism; §10.4: Connectivity)</li>
  <li>Van Dooren, P. (UCLouvain). <em>Graph Theory and Applications</em>. <a href="https://perso.uclouvain.be/paul.vandooren/DublinCourse.pdf">https://perso.uclouvain.be/paul.vandooren/DublinCourse.pdf</a> (Matriks ketetanggaan, insidensi, dan jumlah jalan panjang k melalui A^k)</li>
</ul>
