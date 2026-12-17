<h1>Representasi Relasi: Matriks dan Diagram Panah</h1>

<p><strong>Bidang:</strong> 01. Matematika<br>
<strong>Cabang:</strong> 05. Logika Matematika<br>
<strong>Rumpun:</strong> 05. Relasi dan Fungsi<br>
<strong>Buku:</strong> Blueprint Buku 27</p>

<p><strong>Batas Cakupan:</strong> representasi relasi lewat matriks relasi dan diagram panah; sifat relasi menjadi milik Buku 26, graf sebagai struktur diskrit menjadi milik cabang Matematika Diskrit, teori matriks sebagai struktur menjadi milik cabang Aljabar.</p>

<h2>Daftar Bab Buku 27</h2>

<ol>
  <li>Bab 1: Cara Merepresentasikan Relasi</li>
  <li>Bab 2: Diagram Panah</li>
  <li>Bab 3: Membaca Diagram Panah</li>
  <li>Bab 4: Matriks Relasi</li>
  <li>Bab 5: Menyusun Matriks dari Pasangan</li>
  <li>Bab 6: Matriks Relasi Refleksif</li>
  <li>Bab 7: Matriks Relasi Simetris</li>
  <li>Bab 8: Matriks Relasi Transitif</li>
  <li>Bab 9: Diagram Panah dan Sifat</li>
  <li>Bab 10: Relasi Invers dalam Matriks</li>
  <li>Bab 11: Komposisi Relasi dalam Matriks</li>
  <li>Bab 12: Representasi Relasi di Komputer</li>
  <li>Bab 13: Kesalahan Umum Representasi</li>
  <li>Bab 14: Latihan Diagram Panah</li>
  <li>Bab 15: Latihan Matriks Relasi</li>
  <li>Bab 16: Membandingkan Tiga Representasi</li>
  <li>Bab 17: Soal Cerita Representasi</li>
  <li>Bab 18: Kajian Kasus Jadwal Pelajaran</li>
</ol>

<details>
<summary><h2>Bab 1: Cara Merepresentasikan Relasi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan tiga cara standar menyajikan relasi biner hingga: daftar pasangan berurutan, matriks relasi $0$-$1$, dan diagram panah (graf berarah). Pembaca dibimbing melihat kapan masing-masing cara paling jelas dan ringkas. Sifat dasar relasi sendiri dibahas pada Buku 26.</p>
  <details>
  <summary><h3>A. Daftar Pasangan</h3></summary>
  <p><strong>Catatan:</strong> Daftar pasangan berurutan adalah bentuk paling langsung dan setia terhadap definisi matematis $R \subseteq A \times B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kelebihan dan keterbatasan penulisan relasi sebagai himpunan pasangan berurutan.</p>
  <h4>Poin bahasan</h4><p>Penulisan $R = \{(a_1,b_1), \dots\}$; keakuratan untuk relasi jarang (<em>sparse</em>); kesulitan membaca rantai panjang secara sekilas.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi <em>daftar pasangan</em> menuliskan seluruh elemen $(a,b) \in R$ di dalam kurung kurawal tanpa memuat pasangan yang berada di luar $R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi himpunan asal $A$ dan tujuan $B$. 2. Daftarkan hanya pasangan $(a,b)$ yang memenuhi relasi. 3. Urutkan secara leksikografis agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Relasi 'kurang dari' pada $A=\{1,2,3\}$ ditulis $R = \{(1,2),(1,3),(2,3)\}$ ($3$ pasangan, tanpa memuat $6$ pasangan yang tidak berlaku). <strong>Latihan:</strong> Tuliskan bentuk daftar pasangan untuk relasi '$a + b = 5$' dari $A=\{1,2,3\}$ ke $B=\{2,3,4\}$. <strong>Kunci:</strong> $R = \{(1,4),(2,3),(3,2)\}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas daftar pasangan sebagai salah satu cara penyajian; sifat R–S–A–T secara rinci dibahas pada Buku 26. <strong>Sumber:</strong> Rosen (2019), Bab 9.1, Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 dengan bentuk matriks (Subbab 1.B) dan diagram panah (Subbab 1.C).</p>
  <h4>Kesalahan umum</h4><p>Mengira daftar pasangan tetap nyaman dipakai ketika $|A|=10$ dan $|R|=80$, padahal matriks jauh lebih terstruktur.</p>
  </details>
  <details>
  <summary><h3>B. Matriks Relasi</h3></summary>
  <p><strong>Catatan:</strong> Matriks relasi $0$-$1$ menyusun informasi keanggotaan seluruh $A \times B$ dalam bentuk tabel baris-kolom padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan struktur dasar matriks relasi $M_R$ dengan entri bernilai $1$ bila $(a_i,b_j) \in R$ dan $0$ bila tidak.</p>
  <h4>Poin bahasan</h4><p>Baris untuk elemen $A$, kolom untuk elemen $B$; urutan tetap anggota; kemudahan memeriksa sifat refleksif dan simetris lewat pola entri.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A=\{a_1,\dots,a_m\}$ dan $B=\{b_1,\dots,b_n\}$, <em>matriks relasi</em> $M_R = [m_{ij}]$ berukuran $m \times n$ memiliki $m_{ij}=1$ jika $(a_i,b_j) \in R$ dan $m_{ij}=0$ jika $(a_i,b_j) \notin R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tetapkan urutan tetap baris ($A$) dan kolom ($B$). 2. Untuk tiap sel $(i,j)$, isi $1$ jika $(a_i,b_j) \in R$ dan $0$ jika tidak. 3. Pastikan jumlah angka $1$ sama dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{1,2\}$, $B=\{a,b\}$, dan $R=\{(1,b),(2,a),(2,b)\}$, matriks $M_R$ berukuran $2 \times 2$ adalah baris 1: $[0, 1]$ dan baris 2: $[1, 1]$. <strong>Latihan:</strong> Berapa ukuran matriks $M_R$ dan berapa jumlah total entri $0$ dan $1$ jika $|A|=4$ dan $|B|=3$? <strong>Kunci:</strong> Ukuran matriks adalah $4 \times 3$, dengan total $4 \times 3 = 12$ entri.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan konsep; teori matriks aljabar linear (determinan, invers aritmetika) berada di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 4–8 (penyusunan dan uji sifat lewat matriks).</p>
  <h4>Kesalahan umum</h4><p>Mengubah urutan baris atau kolom di tengah pengerjaan tanpa memperbarui label matriks.</p>
  </details>
  <details>
  <summary><h3>C. Diagram Panah</h3></summary>
  <p><strong>Catatan:</strong> Diagram panah menampilkan objek sebagai simpul (titik) dan hubungan sebagai anak panah berarah sehingga rantai dan arah balik langsung terlihat oleh mata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan diagram panah dua kolom ($A \to B$) dari graf berarah satu himpunan ($A \to A$ / <em>digraph</em>).</p>
  <h4>Poin bahasan</h4><p>Simpul (<em>vertex</em>) dan busur berarah (<em>directed edge</em>); panah diri (<em>loop</em>) untuk $(a,a)$; kemudahan melacak jalur dua langkah secara visual.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada <em>diagram panah</em> (graf berarah) untuk $R \subseteq A \times A$, setiap anggota $a \in A$ digambar sebagai satu titik dan setiap pasangan $(a,b) \in R$ digambar sebagai anak panah dari titik $a$ ke titik $b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar seluruh titik anggota $A$ (dan $B$ terpisah bila lintas himpunan). 2. Tarik anak panah $a \to b$ untuk tiap $(a,b) \in R$. 3. Gunakan panah melingkar (<em>loop</em>) ke titik sendiri untuk $(a,a)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $A=\{1,2,3\}$ dan $R=\{(1,1),(1,2),(2,3)\}$: terdapat satu <em>loop</em> di titik $1$, panah $1 \to 2$, dan panah $2 \to 3$. <strong>Latihan:</strong> Berapa jumlah anak panah (termasuk <em>loop</em>) pada diagram panah untuk relasi $R$ dengan $|R|=7$? <strong>Kunci:</strong> Tepat $7$ anak panah, karena satu pasangan berurutan di $R$ selalu diwakili satu panah berarah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagram panah sebagai representasi relasi; teori graf lanjut (pewarnaan, pohon rentang, Euler/Hamilton) menjadi milik cabang Matematika Diskrit. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan rinci diagram panah pada Bab 2–3 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan arah ujung panah sehingga pasangan $(a,b)$ tidak dapat dibedakan dari $(b,a)$.</p>
  </details>
  <details>
  <summary><h3>D. Memilih Cara yang Sesuai</h3></summary>
  <p><strong>Catatan:</strong> Tidak ada satu representasi terbaik untuk segala situasi; pilihan tepat bergantung pada ukuran himpunan, kepadatan pasangan, dan tujuan analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi yang paling efektif (daftar, matriks, atau diagram panah) untuk suatu skenario tugas.</p>
  <h4>Poin bahasan</h4><p>Kapan memakai daftar (relasi kecil/jarang); kapan memakai matriks (operasi komputer, invers, komposisi); kapan memakai diagram panah (visualisasi struktur kecil, jalur, siklus).</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan relasi $\rho = |R| / (|A|\cdot |B|)$ membantu pemilihan: $\rho$ kecil cenderung cocok dengan daftar/diagram; $\rho$ besar atau pemrosesan matriks cocok dengan $M_R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa ukuran $|A|$ dan $|B|$. 2. Hitung atau perkirakan banyak pasangan $|R|$. 3. Cocokkan dengan tujuan (audit visual, hitung komposisi, atau simpan ringkas). 4. Pilih representasi paling minim kesalahan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk memvisualisasikan alur prasyarat $4$ mata kuliah, diagram panah paling intuitif. Untuk menghitung komposisi $R \circ S$ pada komputer untuk $100$ simpul, matriks $M_R$ dan $M_S$ paling praktis. <strong>Latihan:</strong> Pilih representasi paling sesuai untuk relasi 'berteman' antara $2$ pasangan dalam $10$ siswa ($|R|=2$): daftar, matriks $10\times 10$, atau diagram? <strong>Kunci:</strong> Daftar pasangan paling efisien karena dari $100$ kemungkinan hanya ada $2$ pasangan (sangat jarang); matriks $10 \times 10$ akan dipenuhi $98$ angka nol.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan representasi praktis; perbandingan mendalam dilakukan pada Bab 16. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Memberikan orientasi penggunaan sebelum mendalami masing-masing representasi di Bab 2–11.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan gambar diagram panah yang kusut untuk $|A|=15$ dan $|R|=60$, sehingga arah panah sulit dibaca.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menggambar Diagram Panah Awal</h3></summary>
  <p><strong>Catatan:</strong> Latihan dini ini membantu membiasakan tangan dan mata mengubah pasangan $(a,b)$ menjadi panah berarah yang jelas dan tanpa persilangan berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang tata letak titik dan daftar panah untuk relasi kecil lintas himpunan maupun satu himpunan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan kolom kiri ($A$) dan kanan ($B$); penempatan titik $A$ membentuk segitiga/persegi untuk $A \to A$; pencatatan <em>loop</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pasangan $(a,b) \in R$ menghasilkan tepat satu panah dari ekor $a$ menuju kepala $b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar titik-titik himpunan dengan jarak lega. 2. Tarik panah sesuai daftar pasangan satu per satu. 3. Hitung ulang jumlah panah di gambar dan cocokkan dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{1,2\}$, $B=\{x,y,z\}$, dan $R=\{(1,x),(1,z),(2,y)\}$: gambar dua titik kiri ($1,2$), tiga titik kanan ($x,y,z$), lalu tarik tiga panah: $1\to x$, $1\to z$, dan $2\to y$. <strong>Latihan:</strong> Sebutkan seluruh panah (termasuk <em>loop</em> bila ada) yang harus digambar untuk $A=\{a,b,c\}$ dan $R=\{(a,b),(b,a),(b,b),(c,a)\}$. <strong>Kunci:</strong> Empat panah: $a \to b$, $b \to a$ (dua panah berlawanan arah), satu <em>loop</em> di $b$ ($b \to b$), dan panah $c \to a$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada sketsa teks/deskripsi diagram panah untuk himpunan kecil. <strong>Sumber:</strong> Hammack (2018), Bab 11 (§11.1); Rosen (2019), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan menggambar terstruktur pada Bab 2 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggambar satu garis dua kepala untuk $(a,b)$ dan $(b,a)$ lalu salah menghitung jumlah pasangan relasi.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa Isi Matriks Awal</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kesesuaian jumlah angka $1$ dan posisi baris-kolom mencegah kesalahan paling awal dalam penyusunan matriks relasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah matriks $0$-$1$ yang diberikan cocok dengan daftar pasangan $R$ tertentu.</p>
  <h4>Poin bahasan</h4><p>Cek dimensi $m \times n$; cek bahwa setiap entri hanya $0$ atau $1$; cek $\sum_{i,j} m_{ij} = |R|$; cek satu per satu lokasi entri $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat konsistensi dasar matriks relasi $M_R$: semua $m_{ij} \in \{0, 1\}$ dan $\sum_{i=1}^m \sum_{j=1}^n m_{ij} = |R|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan ukuran matriks sesuai $|A| \times |B|$. 2. Hitung seluruh angka $1$ di matriks dan bandingkan dengan $|R|$. 3. Cocokkan indeks $(i,j)$ tiap angka $1$ dengan pasangan $(a_i, b_j) \in R$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{1,2\}, B=\{3,4\}$ dan $R=\{(1,3),(2,3)\}$: matriks yang benar memiliki baris 1: $[1, 0]$ dan baris 2: $[1, 0]$ (total dua angka $1$). <strong>Latihan:</strong> Diberikan $A=\{1,2\}, B=\{1,2\}$ dan $M_R$ dengan baris 1: $[0, 1]$, baris 2: $[1, 0]$. Daftar pasangan $R$ apakah yang diwakilinya? <strong>Kunci:</strong> $R = \{(1,2), (2,1)\}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa konsistensi dasar matriks $0$-$1$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi kebiasaan pemeriksaan di seluruh bab matriks (Bab 4–8, 10–11, 15).</p>
  <h4>Kesalahan umum</h4><p>Menulis entri selain $0$ atau $1$ (misalnya angka $2$) di dalam matriks relasi biner.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Diagram Panah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komponen inti diagram panah—titik domain, titik kodomain/range, dan anak panah berarah—beserta prosedur menggambar yang bersih dan mudah diperiksa. Tata letak visual yang rapi mengurangi risiko panah terbalik atau pasangan terlewat.</p>
  <details>
  <summary><h3>A. Titik Domain dan Range</h3></summary>
  <p><strong>Catatan:</strong> Penempatan simpul yang teratur adalah langkah pertama agar diagram panah mudah dibaca dan bebas tumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan himpunan titik yang wajib digambar pada diagram panah, termasuk anggota yang tidak memiliki panah (titik terisolasi).</p>
  <h4>Poin bahasan</h4><p>Gambar dua oval terpisah ($A$ dan $B$) untuk relasi lintas himpunan; satu area titik $A$ untuk relasi pada satu himpunan; kewajiban menggambar unsur yang tak berpasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah titik yang digambar pada diagram panah dua kolom adalah $|A| + |B|$, sedangkan pada graf berarah satu himpunan adalah $|A|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan seluruh anggota $A$ (meski tidak muncul di $R$) sebagai titik berlabel. 2. Lakukan hal sama untuk $B$ bila relasi lintas himpunan. 3. Beri jarak antar-titik yang cukup untuk garis lengkung panah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{1,2,3\}$, $B=\{a,b\}$, dan $R=\{(1,a),(3,b)\}$: semua $3$ titik di $A$ (termasuk titik $2$ yang terisolasi) dan semua $2$ titik di $B$ tetap digambar. <strong>Latihan:</strong> Jika $A=\{p,q,r,s\}$ dan $R=\{(p,q),(q,r)\}$ adalah relasi pada $A$, berapa banyak titik yang harus digambar dan titik mana yang terisolasi? <strong>Kunci:</strong> $4$ titik ($p,q,r,s$), dengan titik $s$ sebagai titik terisolasi (tanpa panah masuk maupun keluar).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata letak titik untuk relasi hingga kecil. <strong>Sumber:</strong> Hammack (2018), Bab 11 (§11.1); Rosen (2019), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1.C dan menyiapkan penarikan anak panah pada Subbab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan anggota $A$ yang tidak memiliki pasangan dari gambar sehingga mengaburkan uji sifat refleksif.</p>
  </details>
  <details>
  <summary><h3>B. Anak Panah</h3></summary>
  <p><strong>Catatan:</strong> Anak panah berarah mengodekan urutan $(a,b)$ secara visual: pangkal di komponen pertama $a$ dan ujung kepala panah di komponen kedua $b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar panah searah, sepasang panah bolak-balik (dua kurva terpisah), dan panah diri (<em>loop</em>) secara tepat.</p>
  <h4>Poin bahasan</h4><p>Arah pangkal-ke-ujung ($a \to b$); pemisahan dua busur lengkung untuk $(a,b)$ dan $(b,a)$; gambar lingkaran kecil <em>loop</em> untuk $(a,a)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam graf berarah $G = (A, R)$, setiap pasangan $(a,b) \in R$ dengan $a \ne b$ adalah busur dari $a$ ke $b$, dan setiap $(a,a) \in R$ adalah <em>loop</em> pada titik $a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk $(a,b)$ dengan $a \ne b$, tarik garis berujung panah dari $a$ menuju $b$. 2. Jika $(b,a)$ juga ada, lengkungkan kedua panah ke sisi berlawanan agar tidak bertumpuk. 3. Untuk $(a,a)$, gambar lingkaran kecil berarah kembali ke $a$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pasangan $(1,2)$ dan $(2,1)$ digambar sebagai dua busur lengkung terpisah: satu melengkung ke atas ($1 \to 2$) dan satu melengkung ke bawah ($2 \to 1$). <strong>Latihan:</strong> Apa perbedaan gambar antara pasangan $(a,a)$ pada diagram dua kolom ($A \to A$ terpisah) dan pada graf berarah satu himpunan? <strong>Kunci:</strong> Pada diagram dua kolom, $(a,a)$ berupa panah mendatar dari titik $a$ kiri ke titik $a$ kanan. Pada graf berarah satu himpunan, $(a,a)$ berupa <em>loop</em> melingkar pada satu titik $a$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada representasi visual relasi biner tanpa bobot angka atau multi-panah ganda. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembacaan panah pada Bab 3 dan deteksi sifat visual pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk panah $a \to b$ dan $b \to a$ di garis lurus yang sama sehingga salah satu arah tak terbaca.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Relasi Kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan satu contoh dari daftar pasangan hingga gambar lengkap membantu memantapkan korespondensi satu-satu antara $R$ dan diagram panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan relasi berukuran 3–6 pasangan menjadi diagram panah satu himpunan maupun dua himpunan.</p>
  <h4>Poin bahasan</h4><p>Contoh lintas himpunan (siswa–hobi); contoh satu himpunan ($a \mid b$ pada $\{1,2,4\}$); verifikasi jumlah panah.</p>
  <h4>Definisi &amp; notasi</h4><p>Total panah (termasuk <em>loop</em>) pada diagram selalu tepat sama dengan $|R|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $A$ (dan $B$ jika ada). 2. Gambar seluruh titik. 3. Tarik satu panah per elemen di $R$. 4. Hitung total panah untuk memastikan sama dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $A=\{1,2,4\}$ dengan $R=\{(1,1),(1,2),(1,4),(2,2),(2,4),(4,4)\}$ ($|R|=6$): terdapat $3$ <em>loop</em> ($1,2,4$) dan $3$ panah antartitik ($1\to 2$, $1\to 4$, $2\to 4$). <strong>Latihan:</strong> Untuk $A=\{1,2,3\}$ dan $R=\{(1,2),(2,3),(3,1)\}$, jelaskan bentuk graf berarah yang terbentuk. <strong>Kunci:</strong> Terbentuk sebuah siklus segitiga berarah $1 \to 2 \to 3 \to 1$ dengan $3$ titik, $3$ panah, dan $0$ <em>loop</em>.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas relasi kecil agar gambar tetap rapi. <strong>Sumber:</strong> Hammack (2018), Bab 11 (§11.1); Rosen (2019), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan contoh sebelum tahap pemeriksaan gambar pada Subbab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis panah $4 \to 2$ alih-alih $2 \to 4$ pada relasi 'habis membagi'.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa Gambar Diagram Panah</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan akhir mencegah cacat visual yang sering menimbulkan salah baca seperti panah tanpa kepala, titik hilang, atau panah ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit diagram panah terhadap daftar pasangan aslinya dengan empat cek cepat.</p>
  <h4>Poin bahasan</h4><p>Cek jumlah titik vs $|A|$ (atau $|A|+|B|$); cek jumlah panah vs $|R|$; cek kejelasan arah ujung panah; cek kecocokan satu per satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram panah dinyatakan akurat jika terdapat korespondensi bijektif antara himpunan panah pada gambar dan himpunan pasangan $(a,b) \in R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah titik dan cocokkan dengan $|A|$ (atau $|A|+|B|$). 2. Hitung seluruh panah (termasuk <em>loop</em>) dan cocokkan dengan $|R|$. 3. Telusuri setiap pasangan $(a,b) \in R$ dan pastikan ada panah dari $a$ ke $b$. 4. Pastikan tidak ada panah ekstra.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $R = \{(1,2),(2,2),(2,3)\}$ ($|R|=3$), tetapi gambar hanya menunjukkan panah $1 \to 2$ dan $2 \to 3$, audit jumlah panah ($2 \ne 3$) langsung mengungkap <em>loop</em> $(2,2)$ yang terlupa. <strong>Latihan:</strong> Diagram sebuah relasi pada $A=\{1,2,3\}$ memiliki $3$ titik dan $4$ panah, tetapi $|R|=3$. Apa dua kemungkinan penyebab kesalahan gambar? <strong>Kunci:</strong> Kemungkinan: (1) satu pasangan $(a,b) \in R$ tergambar dua kali, atau (2) ada satu panah salah arah/tambahan yang tidak berasal dari $R$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit manual diagram relasi biner. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pemeriksaan isi matriks pada Subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung <em>loop</em> saat mencocokkan total panah dengan $|R|$.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Isi Matriks dari Diagram Panah</h3></summary>
  <p><strong>Catatan:</strong> Setiap panah $a_i \to b_j$ di diagram berkorespondensi langsung dengan satu angka $1$ pada baris $i$, kolom $j$ di matriks $M_R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah sebuah matriks $M_R$ cocok dengan diagram panah yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pemetaan <em>loop</em> ke diagonal utama ($m_{ii}=1$); pemetaan panah $a_i \to a_j$ ke sel $(i,j)$; perbandingan jumlah panah vs jumlah angka $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam graf berarah $G=(A,R)$ dengan urutan simpul $a_1,\dots,a_n$, berlaku: banyaknya <em>loop</em> = $\sum_{i=1}^n m_{ii}$ (<em>trace</em> matriks $0$-$1$), dan banyaknya seluruh panah = $\sum_{i,j} m_{ij}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan urutan simpul pada baris dan kolom matriks diketahui. 2. Hitung <em>loop</em> dan cocokkan dengan jumlah angka $1$ di diagonal utama. 3. Untuk tiap panah $a_i \to a_j$, pastikan sel baris $i$ kolom $j$ bernilai $1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf dengan $2$ <em>loop</em> (di $a_1, a_3$) dan panah $a_1 \to a_2$ harus menghasilkan matriks $3\times 3$ dengan $m_{11}=1, m_{33}=1, m_{12}=1$, dan seluruh $6$ sel lainnya bernilai $0$. <strong>Latihan:</strong> Sebuah diagram pada $\{a_1,a_2,a_3\}$ tidak memiliki <em>loop</em> sama sekali, tetapi matriks $M_R$ memiliki $m_{22}=1$. Apakah matriks tersebut cocok? <strong>Kunci:</strong> Tidak cocok. Nilai $m_{22}=1$ berarti terdapat pasangan $(a_2, a_2) \in R$ yang seharusnya muncul sebagai <em>loop</em> di titik $a_2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi silang antara diagram panah dan matriks relasi. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 langsung dengan Bab 4–6 (matriks relasi dan diagonal refleksif).</p>
  <h4>Kesalahan umum</h4><p>Membaca $a_i \to a_j$ sebagai sel $(j, i)$ (menukar baris dan kolom).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Membaca Diagram Panah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik arah kerja Bab 2: diberikan sebuah diagram panah yang sudah jadi, pembaca dilatih melacak setiap panah keluar dan panah masuk, menuliskannya kembali menjadi daftar pasangan berurutan $R$, serta mencatat domain dan range secara akurat.</p>
  <details>
  <summary><h3>A. Melacak Arah Panah</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan membaca diagram paling sering terjadi karena hanya melihat garis penghubung tanpa memperhatikan di titik mana ujung anak panah berada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan derajat keluar (<em>out-degree</em>), derajat masuk (<em>in-degree</em>), serta arah pasangan $(a,b)$ untuk tiap busur.</p>
  <h4>Poin bahasan</h4><p>Aturan ekor = komponen pertama ($a$), kepala = komponen kedua ($b$); membaca panah yang melengkung atau saling menyilang; menghitung panah keluar vs masuk per titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik $v$ dalam graf berarah, <em>derajat keluar</em> $\deg^+(v)$ adalah banyak panah yang berawal dari $v$, dan <em>derajat masuk</em> $\deg^-(v)$ adalah banyak panah yang berakhir di $v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pilih satu titik awal $a$. 2. Ikuti seluruh garis yang ekornya menempel di $a$ (termasuk <em>loop</em>). 3. Catat titik tujuan $b$ tempat ujung panah berada. 4. Ulangi untuk seluruh titik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika dari titik $2$ keluar panah menuju $3$ dan terdapat <em>loop</em> di $2$, maka $\deg^+(2) = 2$ (pasangan $(2,3)$ dan $(2,2)$). Bila tak ada panah lain masuk ke $2$, maka $\deg^-(2) = 1$ (dari <em>loop</em> saja). <strong>Latihan:</strong> Pada graf berarah dengan pasangan $R=\{(1,2),(1,3),(2,3),(3,3)\}$, tentukan $\deg^+(1)$ dan $\deg^-(3)$. <strong>Kunci:</strong> $\deg^+(1) = 2$ (panah ke $2$ dan $3$); $\deg^-(3) = 3$ (panah dari $1$, dari $2$, dan <em>loop</em> dari $3$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai konsep derajat keluar/masuk dasar untuk verifikasi pembacaan; teorema graf Euler tidak dibahas (cabang Matematika Diskrit). <strong>Sumber:</strong> Rosen (2019), Bab 9.3, Bab 10.2; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembacaan visual Subbab 3.A dengan pencatatan daftar pasangan Subbab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung <em>loop</em> sekali pada $\deg^+(v)$ dan sekali pada $\deg^-(v)$.</p>
  </details>
  <details>
  <summary><h3>B. Mencatat Pasangan dari Diagram</h3></summary>
  <p><strong>Catatan:</strong> Menyalin diagram panah menjadi daftar pasangan dilakukan secara sistematis per titik awal agar tidak ada satu pun panah yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah diagram panah mana pun menjadi himpunan pasangan $R$ yang lengkap beserta $\mathrm{Dom}(R)$ dan $\mathrm{Ran}(R)$.</p>
  <h4>Poin bahasan</h4><p>Metode sapuan per titik awal; pencatatan <em>loop</em> sebagai $(a,a)$; penarikan domain (titik dengan $\deg^+ \ge 1$) dan range (titik dengan $\deg^- \ge 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam graf berarah dari $R$: $\mathrm{Dom}(R) = \{v : \deg^+(v) \ge 1\}$ dan $\mathrm{Ran}(R) = \{v : \deg^-(v) \ge 1\}$. Selain itu, $\sum_v \deg^+(v) = \sum_v \deg^-(v) = |R|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan seluruh nama titik. 2. Untuk tiap titik $a$, catat semua panah keluar sebagai $(a,b)$. 3. Jumlahkan seluruh panah keluar dan cocokkan dengan total panah masuk serta $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari diagram dengan titik $\{1,2,3\}$: titik $1$ punya panah ke $1,2$; titik $2$ punya panah ke $3$; titik $3$ tanpa panah keluar. Hasil: $R = \{(1,1),(1,2),(2,3)\}$, $\mathrm{Dom}(R)=\{1,2\}$, $\mathrm{Ran}(R)=\{1,2,3\}$. <strong>Latihan:</strong> Jika sebuah diagram memiliki $\deg^+(A)=2$, $\deg^+(B)=0$, $\deg^+(C)=1$, berapakah total pasangan di $R$ dan apakah $B \in \mathrm{Dom}(R)$? <strong>Kunci:</strong> Total pasangan $|R| = 2 + 0 + 1 = 3$. Titik $B$ tidak berada di $\mathrm{Dom}(R)$ karena $\deg^+(B) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ekstraksi $R$, domain, dan range dari diagram panah. <strong>Sumber:</strong> Epp (2020), Bab 8 (§8.1); Rosen (2019), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke definisi domain dan range pada Buku 26 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik terisolasi ke dalam $\mathrm{Dom}(R)$ atau $\mathrm{Ran}(R)$ hanya karena titik tersebut tergambar di diagram.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Dua Panah (Berlawanan dan Berantai)</h3></summary>
  <p><strong>Catatan:</strong> Dua pola panah paling penting yang sering muncul adalah sepasang panah berlawanan ($a \rightleftarrows b$) dan sepasang panah berantai ($a \to b \to c$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kedua pola panah tersebut dan mencatat pasangan yang terbentuk tanpa mencampuradukkannya.</p>
  <h4>Poin bahasan</h4><p>Pola bolak-balik menghasilkan $(a,b)$ dan $(b,a)$ (petunjuk sifat simetris/bukan antisimetris); pola berantai menghasilkan $(a,b)$ dan $(b,c)$ (syarat uji transitif).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pola dua panah berlawanan antara $a$ dan $b$ ($a \ne b$), baik $(a,b)$ maupun $(b,a)$ berada di $R$. Pada pola berantai $a \to b \to c$, terdapat jalur panjang $2$ dari $a$ ke $c$ (membutuhkan pintas $a \to c$ agar transitif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi titik yang memiliki dua panah ke tetangga sama (berlawanan arah). 2. Identifikasi titik perantara yang punya panah masuk dan keluar (berantai). 3. Catat masing-masing sebagai dua pasangan terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Gambar memuat $1 \to 2$, $2 \to 1$, dan $2 \to 3$. Terdapat pola bolak-balik di $\{1,2\}$ dan pola berantai $1 \to 2 \to 3$ (serta $2 \to 1 \to 2$ dan $1 \to 2 \to 1$). <strong>Latihan:</strong> Jika sebuah diagram hanya memuat panah $p \to q$ dan $q \to r$, pasangan tambahan apa yang wajib ditambahkan agar terbentuk pintas transitif? <strong>Kunci:</strong> Pasangan $(p,r)$ (panah langsung $p \to r$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan pola 2 panah dasar. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.2).</p>
  <h4>Keterkaitan</h4><p>Menjadi persiapan langsung bagi Bab 9 (diagram panah dan sifat relasi).</p>
  <h4>Kesalahan umum</h4><p>Membaca rantai $a \to b \to c$ seolah panah $a \to c$ sudah otomatis digambar.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa Hasil Bacaan Diagram</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi dua arah (dari diagram ke daftar lalu cocokkan balik dengan hitungan derajat) menjamin hasil bacaan bebas salah salin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan daftar pasangan $R$ hasil pembacaan diagram panah.</p>
  <h4>Poin bahasan</h4><p>Uji jumlah $\sum \deg^+(v) = \sum \deg^-(v) = |R|$; uji duplikasi pasangan; uji balik satu-satu setiap panah.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar bacaan $R$ terverifikasi jika $|R|$ sama dengan total panah terhitung dan setiap pasangan $(a,b) \in R$ memang memiliki pangkal $a$ dan ujung $b$ pada gambar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah panah pada gambar. 2. Bandingkan dengan $|R|$. 3. Coret setiap panah sambil mencentang pasangan yang bersangkutan di daftar. 4. Pastikan tak ada yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari diagram $4$ panah, pembaca mencatat $R = \{(1,2),(2,3),(3,1)\}$ ($|R|=3$). Uji jumlah langsung gagal ($3 \ne 4$) sehingga ketahuan ada $1$ panah (mis. <em>loop</em>) yang belum tercatat. <strong>Latihan:</strong> Jika daftar hasil bacaan adalah $R = \{(1,2),(2,1),(2,3)\}$, periksa apakah $\sum \deg^+(v) = \sum \deg^-(v)$. <strong>Kunci:</strong> Derajat keluar: $1+2+0 = 3$. Derajat masuk: $1+1+1 = 3$. Cocok sama dengan $|R|=3$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi manual berbasis himpunan hingga. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus menggambar (Bab 2) dan membaca (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung $\deg^+(v)$ untuk memverifikasi tanpa mencocokkan $\deg^-(v)$.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Hasil Bacaan secara Terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Format catatan terpadu yang memuat urutan simpul, tabel derajat keluar/masuk, dan daftar pasangan memudahkan transisi ke matriks relasi di Bab 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan hasil pembacaan diagram panah dalam tabel ringkas yang rapi.</p>
  <h4>Poin bahasan</h4><p>Tabel simpul ($v$, Panah Keluar, $\deg^+(v)$, $\deg^-(v)$); daftar $R$ leksikografis; ringkasan $\mathrm{Dom}(R)$ dan $\mathrm{Ran}(R)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kolom $\deg^+(v)$ dan jumlah kolom $\deg^-(v)$ pada tabel dokumentasi keduanya wajib bernilai $|R|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis semua simpul di kolom pertama. 2. Catat semua tujuan panah keluar tiap simpul. 3. Isi $\deg^+(v)$ dan $\deg^-(v)$. 4. Gabungkan seluruh $(v, \text{tujuan})$ menjadi $R$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $R=\{(a,b),(b,a),(b,b)\}$ pada $\{a,b,c\}$: $a$: ke $b$ ($\deg^+=1,\deg^-=1$); $b$: ke $a,b$ ($\deg^+=2,\deg^-=2$); $c$: — ($\deg^+=0,\deg^-=0$). Total $=3=|R|$. <strong>Latihan:</strong> Catat baris simpul $2$ dari diagram $R = \{(1,2),(2,1),(2,2),(2,3)\}$. <strong>Kunci:</strong> Simpul $2$: tujuan keluar $\{1,2,3\}$, $\deg^+(2) = 3$, $\deg^-(2) = 2$ (dari $1$ dan dari <em>loop</em> $2$).</p>
  <h4>Batas Cakupan</h4><p>Format pencatatan teks/tabel sederhana. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi penyusunan matriks relasi $M_R$ pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan urutan simpul antarbaris sehingga pembacaan lanjutan ke matriks mudah tertukar.</p>
  </details>
</details>


<details>
<summary><h2>Bab 4: Matriks Relasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan secara sistematis struktur matriks relasi $0$-$1$ ($M_R$): penempatan domain pada baris, kodomain/range pada kolom, aturan pengisian angka $0$ dan $1$, serta contoh matriks kecil yang mudah dibaca ulang. Pembahasan aljabar matriks umum menjadi milik cabang Aljabar.</p>
  <details>
  <summary><h3>A. Baris untuk Domain</h3></summary>
  <p><strong>Catatan:</strong> Pada konvensi baku matriks relasi $M_R$, setiap baris mewakili satu elemen dari himpunan asal $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan label dan urutan baris matriks relasi dari himpunan asal $A$ secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Pemetaan indeks baris $i \leftrightarrow a_i \in A$; arti baris seluruh nol (elemen $a_i \notin \mathrm{Dom}(R)$); arti jumlah baris ($\sum_j m_{ij} = \deg^+(a_i)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A = \{a_1, a_2, \dots, a_m\}$ dan $R \subseteq A \times B$, baris ke-$i$ dari $M_R$ memuat seluruh indikator pasangan yang berawal dari $a_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan elemen $A$ menjadi $a_1, \dots, a_m$. 2. Tulis label $a_i$ di kiri setiap baris. 3. Pastikan semua anggota $A$ mendapat baris (termasuk yang tidak punya pasangan di $R$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{1,2,3\}$, $B=\{x,y\}$, dan $R=\{(1,x),(3,y)\}$, baris ke-$2$ (untuk elemen $2$) berisi $[0, 0]$ yang langsung memperlihatkan $2 \notin \mathrm{Dom}(R)$. <strong>Latihan:</strong> Jika baris ke-$3$ pada matriks $M_R$ bernilai $[1, 0, 1, 1]$, berapakah $\deg^+(a_3)$ dan apakah $a_3 \in \mathrm{Dom}(R)$? <strong>Kunci:</strong> $\deg^+(a_3) = 1+0+1+1 = 3$, dan karena jumlahnya $\ge 1$, maka $a_3 \in \mathrm{Dom}(R)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi baris matriks relasi $0$-$1$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan interpretasi kolom pada Subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan himpunan asal $A$ pada kolom dan tujuan $B$ pada baris tanpa menyebutkan perubahan konvensi.</p>
  </details>
  <details>
  <summary><h3>B. Kolom untuk Range</h3></summary>
  <p><strong>Catatan:</strong> Setiap kolom pada matriks relasi mewakili satu elemen dari himpunan tujuan $B$, sehingga pembacaan vertikal memberi informasi siapa saja yang dituju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan label dan urutan kolom matriks relasi dari himpunan tujuan $B$ serta membaca $\deg^-(b_j)$ dari jumlah kolom.</p>
  <h4>Poin bahasan</h4><p>Pemetaan indeks kolom $j \leftrightarrow b_j \in B$; arti kolom seluruh nol ($b_j \notin \mathrm{Ran}(R)$); arti jumlah kolom ($\sum_i m_{ij} = \deg^-(b_j)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks $M_R$ berukuran $m \times n$, kolom ke-$j$ merekam seluruh pasangan $(a_i, b_j)$ yang berakhir di $b_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Urutkan elemen $B$ menjadi $b_1, \dots, b_n$. 2. Tulis label $b_j$ di atas setiap kolom. 3. Pastikan semua elemen $B$ dicantumkan sebagai kolom meski bernilai nol semua.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika kolom untuk $b_2$ berisi $[1, 0, 1]^T$, maka elemen yang berelasi ke $b_2$ adalah $a_1$ dan $a_3$, serta $\deg^-(b_2) = 2$. <strong>Latihan:</strong> Jika sebuah matriks $M_R$ berukuran $3 \times 3$ memiliki kolom ke-$1$ seluruhnya bernilai $0$, apa artinya bagi $b_1$? <strong>Kunci:</strong> Tidak ada pasangan $(a_i, b_1)$ di $R$, sehingga $b_1 \notin \mathrm{Ran}(R)$ dan $\deg^-(b_1) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Membahas makna kolom pada matriks relasi biner. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4.A menuju pengisian entri $0$/$1$ pada Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan jumlah baris dengan jumlah kolom saat memeriksa apakah suatu elemen berada di domain atau range.</p>
  </details>
  <details>
  <summary><h3>C. Angka Nol dan Satu</h3></summary>
  <p><strong>Catatan:</strong> Matriks relasi biner hanya mengenal dua simbol: $1$ untuk 'berhubungan' dan $0$ untuk 'tidak berhubungan'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengartikan setiap sel $m_{ij} \in \{0, 1\}$ sebagai keputusan boolean keanggotaan pasangan $(a_i, b_j) \in R$.</p>
  <h4>Poin bahasan</h4><p>Definisi sepotong $m_{ij} = 1$ bila $(a_i, b_j) \in R$, $0$ bila $(a_i, b_j) \notin R$; tidak ada angka selain $0$ dan $1$; hubungan dengan komplemen relasi ($\overline{M_R}$ menukar $0$ dan $1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $1 \le i \le m$ dan $1 \le j \le n$, $m_{ij} = \mathbf{1}[(a_i, b_j) \in R] \in \{0, 1\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Untuk sel $(i,j)$, tanyakan apakah $(a_i, b_j) \in R$. 2. Jika Ya, tulis $1$. 3. Jika Tidak, tulis $0$. 4. Hitung total angka $1$ untuk memastikan sama dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $A = \{1,2\}, B = \{1,2\}$ dan $R = \{(1,1),(1,2)\}$, maka $m_{11}=1, m_{12}=1, m_{21}=0, m_{22}=0$. Komplemennya memiliki entri terbalik: $0, 0, 1, 1$. <strong>Latihan:</strong> Jika matriks $M_R$ berukuran $3 \times 4$ memuat tepat $5$ angka $1$, berapa banyak angka $0$ dan berapa ukuran relasi komplemen $\overline{R}$? <strong>Kunci:</strong> Total entri $= 3 \times 4 = 12$. Jumlah angka $0$ (sekaligus $|\overline{R}|$) adalah $12 - 5 = 7$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada matriks biner (Boolean) $0$-$1$; matriks berbobot bilangan real bukan cakupan buku ini. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan pengisian utama bagi Bab 5–8 dan Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan sel yang tidak berhubungan alih-alih menulis angka $0$, sehingga matriks menjadi ambigu.</p>
  </details>
  <details>
  <summary><h3>D. Contoh Matriks Kecil</h3></summary>
  <p><strong>Catatan:</strong> Contoh matriks $2 \times 3$ dan $3 \times 3$ memberi gambaran utuh bagaimana daftar pasangan berubah menjadi blok angka terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menuliskan matriks relasi berukuran $2 \times 2$, $2 \times 3$, dan $3 \times 3$ beserta daftar pasangannya.</p>
  <h4>Poin bahasan</h4><p>Penulisan rapi baris demi baris dengan label; pencocokan total baris, total kolom, dan $|R|$; matriks identitas $I_n$ sebagai matriks relasi sama dengan ($=$).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks relasi kesamaan pada $n$ unsur adalah <em>matriks identitas</em> $I_n$ yang memiliki $1$ pada seluruh diagonal utama ($i=j$) dan $0$ di semua sel lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cantumkan urutan $A$ dan $B$. 2. Susun baris demi baris sesuai pasangan yang berawal dari $a_i$. 3. Lakukan cek silang: jumlah baris + jumlah kolom + total $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $A=\{1,2,3\}$ dengan relasi $a \lt b$, matriks $M_R$ adalah baris 1: $[0,1,1]$, baris 2: $[0,0,1]$, baris 3: $[0,0,0]$ (matriks segitiga atas ketat dengan tiga angka $1$). <strong>Latihan:</strong> Tuliskan matriks $M_R$ untuk $A=\{1,2,3\}$ dengan relasi '$a \le b$' (urutan $1,2,3$). <strong>Kunci:</strong> Baris 1: $[1, 1, 1]$; Baris 2: $[0, 1, 1]$; Baris 3: $[0, 0, 1]$ (total $6$ angka $1$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada contoh ukuran kecil hingga $4 \times 4$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan penyusunan formal pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Pada relasi $a \lt b$, mengisi angka $1$ pada diagonal utama karena tertukar dengan relasi $\le$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menggambar Diagram Panah dari Matriks</h3></summary>
  <p><strong>Catatan:</strong> Mengubah matriks $M_R$ kembali menjadi diagram panah melatih koordinasi dua representasi visual sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram panah secara tepat langsung dari entri angka $1$ dalam matriks relasi.</p>
  <h4>Poin bahasan</h4><p>Setiap $m_{ij}=1$ dengan $i \ne j$ menjadi panah $a_i \to a_j$; setiap $m_{ii}=1$ menjadi <em>loop</em> di $a_i$; baris+kolom nol menjadi titik terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya panah pada diagram sama dengan banyaknya angka $1$ di $M_R$, dan banyaknya <em>loop</em> sama dengan banyaknya angka $1$ pada diagonal utama $M_R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar seluruh titik berlabel sesuai urutan $A$. 2. Pindai baris $i=1$ hingga $n$; tiap kali menemukan $m_{ij}=1$, tarik panah $a_i \to a_j$. 3. Hitung ulang panah untuk mencocokkan jumlah angka $1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari $M_R$ pada $\{1,2,3\}$ dengan baris 1: $[1,1,0]$, baris 2: $[0,0,1]$, baris 3: $[1,0,0]$: gambar <em>loop</em> di $1$, panah $1\to 2$, panah $2\to 3$, dan panah $3\to 1$. <strong>Latihan:</strong> Berapa jumlah <em>loop</em> dan panah antar-titik berbeda dari matriks $3\times 3$ dengan baris 1: $[1,0,1]$, baris 2: $[0,1,0]$, baris 3: $[1,0,1]$? <strong>Kunci:</strong> Terdapat $3$ <em>loop</em> ($m_{11}, m_{22}, m_{33}$) dan $2$ panah antar-titik ($1 \to 3$ dan $3 \to 1$); total $5$ panah.</p>
  <h4>Batas Cakupan</h4><p>Latihan sketsa teks/daftar panah dari matriks kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Memperkuat konversi dua arah antara Bab 2–3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membaca $m_{ij}=1$ sebagai panah terbalik $a_j \to a_i$.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa Isi Matriks secara Menyeluruh</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan tiga lapis menjamin matriks yang tersusun tidak mengandung salah baris, salah kolom, maupun angka $1$ yang tertinggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit kebenaran matriks $M_R$ melalui pengecekan dimensi, jumlah entri $1$, dan uji acak dua pasangan.</p>
  <h4>Poin bahasan</h4><p>Cek dimensi $|A| \times |B|$; cek $\sum m_{ij} = |R|$; cek $\sum_j m_{ij} = \deg^+(a_i)$; cek $\sum_i m_{ij} = \deg^-(b_j)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Total seluruh jumlah baris selalu sama dengan total seluruh jumlah kolom, dan keduanya sama dengan $|R|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah baris dan kolom matriks. 2. Jumlahkan angka $1$ tiap baris dan bandingkan dengan berapa kali $a_i$ muncul di kiri $R$. 3. Lakukan hal sama pada kolom untuk $b_j$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $R = \{(1,2),(1,3),(2,3)\}$ ($|R|=3$), jika sebuah matriks $3\times 3$ hanya memiliki jumlah baris $[2, 0, 1]$, maka langsung terdeteksi kesalahan karena seharusnya $[2, 1, 0]$. <strong>Latihan:</strong> Suatu matriks relasi $3\times 3$ memiliki jumlah baris $[1, 2, 1]$ dan jumlah kolom $[2, 1, 0]$. Apakah matriks tersebut mungkin benar? <strong>Kunci:</strong> Mustahil benar. Total baris adalah $1+2+1=4$, sedangkan total kolom adalah $2+1+0=3$; kedua total wajib sama.</p>
  <h4>Batas Cakupan</h4><p>Audit aritmetika dasar pada matriks $0$-$1$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pemeriksaan sebelum masuk ke penyusunan formal pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek total keseluruhan angka $1$ tanpa mengecek apakah tiap baris dan kolom sudah cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Menyusun Matriks dari Pasangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur langkah demi langkah membangun matriks relasi $M_R$ dari himpunan pasangan berurutan: menetapkan urutan anggota yang konsisten, mengisi angka $1$ lalu melengkapi sisanya dengan $0$, serta memverifikasi kelengkapan hasil.</p>
  <details>
  <summary><h3>A. Menentukan Urutan Anggota</h3></summary>
  <p><strong>Catatan:</strong> Satu relasi yang sama dapat menghasilkan matriks berbeda bila urutan anggota $A$ atau $B$ diganti; karena itu urutan wajib ditetapkan di awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan mendokumentasikan urutan baku anggota $A$ (baris) dan $B$ (kolom) sebelum mengisi matriks.</p>
  <h4>Poin bahasan</h4><p>Urutan alami (menaik untuk angka, alfabetis untuk huruf); penguncian urutan baris = urutan kolom untuk relasi pada satu himpunan $A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengubah urutan anggota $A$ menukar baris dan kolom matriks secara bersamaan (permutasi matriks), tetapi tidak mengubah sifat refleksif, simetris, atau transitif relasi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $A$ dalam urutan menaik/alfabetis sebagai $[a_1, a_2, \dots, a_m]$. 2. Jika relasi pada satu himpunan, pakai urutan yang sama persis untuk kolom. 3. Cantumkan label tersebut di atas dan kiri matriks.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A = \{c, a, b\}$, tetapkan urutan alfabetis $(a, b, c)$ untuk baris sekaligus kolom sehingga $m_{11}$ selalu mewakili $(a,a)$, $m_{22}$ mewakili $(b,b)$, dan $m_{33}$ mewakili $(c,c)$. <strong>Latihan:</strong> Jika pada relasi satu himpunan $A=\{1,2\}$, baris diurutkan $(1,2)$ tetapi kolom diurutkan $(2,1)$, masalah apa yang timbul? <strong>Kunci:</strong> Diagonal utama tidak lagi mewakili $(1,1)$ dan $(2,2)$, melainkan $(1,2)$ dan $(2,1)$, sehingga uji refleksif dan simetris berbasis matriks akan gagal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konsistensi indeks baris dan kolom. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib bagi Bab 6–8 (uji sifat matriks).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan urutan $(1,2,3)$ pada baris tetapi $(3,2,1)$ pada kolom pada relasi satu himpunan.</p>
  </details>
  <details>
  <summary><h3>B. Mengisi Angka Satu</h3></summary>
  <p><strong>Catatan:</strong> Metode paling minim kesalahan adalah menyiapkan kerangka berisi nol terlebih dahulu, lalu menimpa sel $(i,j)$ dengan angka $1$ untuk setiap pasangan $(a_i, b_j) \in R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah daftar pasangan $R$ menjadi matriks $M_R$ dengan memetakan setiap pasangan ke koordinat indeks $(i,j)$ secara tepat.</p>
  <h4>Poin bahasan</h4><p>Pemetaan $(a_i, b_j) \mapsto m_{ij} = 1$; pencoretan pasangan yang sudah masuk; pengisian seluruh sel tersisa dengan $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $(a_i, b_j) \in R$, entri baris ke-$i$ dan kolom ke-$j$ ditetapkan $m_{ij} = 1$, sedangkan semua entri lain bernilai $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Siapkan kisi kosong berukuran $m \times n$ berlabel. 2. Untuk tiap $(a_i, b_j) \in R$, cari baris $a_i$, geser ke kolom $b_j$, lalu tulis $1$. 3. Isi seluruh kotak kosong tersisa dengan $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{1,2,3\}$ dan $R=\{(1,2),(2,3),(3,1),(3,3)\}$: isi $m_{12}=1$, $m_{23}=1$, $m_{31}=1$, $m_{33}=1$; sisanya $0$. Hasil: baris 1 $[0,1,0]$, baris 2 $[0,0,1]$, baris 3 $[1,0,1]$. <strong>Latihan:</strong> Susun matriks $M_R$ untuk $A=\{a,b,c\}$ (urutan alfabetis) dan $R=\{(a,a),(a,c),(b,b),(c,a)\}$. <strong>Kunci:</strong> Baris 1 ($a$): $[1, 0, 1]$; Baris 2 ($b$): $[0, 1, 0]$; Baris 3 ($c$): $[1, 0, 0]$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penyusunan manual untuk matriks kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5.A dan menyiapkan verifikasi pada Subbab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Mengisi indeks terbalik $(j,i)$ sehingga menghasilkan matriks transpos $M_R^T$ alih-alih $M_R$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Hasil Matriks</h3></summary>
  <p><strong>Catatan:</strong> Uji baca-balik (merekonstruksi daftar pasangan dari matriks yang baru dibuat) adalah cara paling efektif memastikan nol salah posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi matriks buatannya dengan menghitung total angka $1$ dan membaca balik koordinatnya ke daftar pasangan.</p>
  <h4>Poin bahasan</h4><p>Uji baca-balik $M_R \to R'$; perbandingan himpunan $R' = R$; cek $|R'| = \sum m_{ij}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyusunan matriks dinyatakan bebas galat jika himpunan pasangan hasil baca-balik $R' = \{(a_i, b_j) : m_{ij}=1\}$ identik dengan $R$ semula.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung total angka $1$ dalam $M_R$ dan pastikan sama dengan $|R|$. 2. Pindai baris demi baris untuk menulis $R'$. 3. Bandingkan setiap pasangan $R'$ dengan $R$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $R=\{(1,3),(2,1)\}$ menghasilkan matriks dengan $m_{12}=1, m_{21}=1$, baca-balik memberi $R'=\{(1,2),(2,1)\} \ne R$, sehingga salah kolom pada baris $1$ langsung tertangkap. <strong>Latihan:</strong> Sebuah matriks $2\times 3$ yang mewakili $R=\{(1,b),(2,a),(2,c)\}$ terbaca $R'=\{(1,b),(2,a),(2,b)\}$. Di sel manakah kesalahan pengisian terjadi? <strong>Kunci:</strong> Pada baris $2$: angka $1$ salah diletakkan di kolom $b$ ($m_{22}$) dan seharusnya diletakkan di kolom $c$ ($m_{23}$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada verifikasi manual matriks $0$-$1$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan Subbab 5.D dan 5.E.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah baca-balik karena sudah merasa yakin jumlah angka $1$ sama dengan $|R|$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Bentuk dan Kepadatan Matriks</h3></summary>
  <p><strong>Catatan:</strong> Dari matriks yang sudah terverifikasi, pembaca dapat langsung membaca pola awal seperti kelengkapan diagonal, simetri visual, dan kepadatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan ringkasan singkat mengenai ukuran, jumlah angka $1$, kepadatan $\rho$, dan pengamatan awal diagonal matriks.</p>
  <h4>Poin bahasan</h4><p>Kepadatan $\rho = |R| / (mn)$; pengamatan matriks jarang (banyak $0$) vs padat (banyak $1$); pengamatan awal diagonal utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan matriks relasi $m \times n$ adalah $\rho = \frac{1}{mn} \sum_{i,j} m_{ij}$, dengan $0 \le \rho \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Sebutkan ukuran $m \times n$. 2. Hitung $|R|$ dan kepadatan $\rho = |R|/(mn)$. 3. Catat ada berapa angka $1$ pada diagonal utama (bila $m=n$ dengan urutan sama).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks $3 \times 3$ untuk $a \le b$ pada $\{1,2,3\}$ memiliki $6$ angka $1$ dari $9$ sel, sehingga $\rho = 6/9 \approx 66{,}7\%$, dan diagonal utamanya berisi $3/3$ angka $1$. <strong>Latihan:</strong> Hitung kepadatan matriks relasi $R = \{(1,2),(2,3)\}$ pada $A=\{1,2,3\}$ dan simpulkan apakah jarang atau padat. <strong>Kunci:</strong> $|R|=2$ dari $3 \times 3 = 9$ sel, sehingga $\rho = 2/9 \approx 22{,}2\%$ (tergolong jarang).</p>
  <h4>Batas Cakupan</h4><p>Belum masuk ke uji sifat formal penuh (dibahas khusus pada Bab 6–8). <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pengamatan visual untuk Bab 6 (refleksif) dan Bab 7 (simetris).</p>
  <h4>Kesalahan umum</h4><p>Membagi $|R|$ dengan $n$ alih-alih $n^2$ saat menghitung kepadatan matriks persegi.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Isi Matriks Berlabel</h3></summary>
  <p><strong>Catatan:</strong> Kebiasaan menyertakan baris dan kolom label nama pada setiap matriks menjaga agar matriks tetap mudah dibaca bahkan tanpa melihat kembali soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata tabel matriks lengkap dengan label baris, label kolom, dan kolom/baris jumlah total.</p>
  <h4>Poin bahasan</h4><p>Header kolom $b_1,\dots,b_n$; kolom kiri $a_1,\dots,a_m$; kolom kanan $\deg^+(a_i)$; baris bawah $\deg^-(b_j)$ dan pojok kanan bawah $|R|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah dari kolom kanan ($\sum_i \deg^+(a_i)$) dan jumlah dari baris bawah ($\sum_j \deg^-(b_j)$) wajib sama dengan $|R|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tambahkan label $a_i$ di kiri dan $b_j$ di atas. 2. Isi entri $0$/$1$. 3. Hitung jumlah per baris di kanan dan per kolom di bawah. 4. Pastikan kedua total akhir cocok.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada matriks $M_R$ untuk $R=\{(1,1),(1,2),(2,2)\}$ di $\{1,2\}$: jumlah baris adalah $[2, 1]$ (total $3$), jumlah kolom adalah $[1, 2]$ (total $3$). <strong>Latihan:</strong> Jika jumlah baris sebuah matriks $2\times 2$ adalah $[2, 0]$ dan jumlah kolom adalah $[1, 1]$, tuliskan matriks dan daftar pasangan $R$-nya. <strong>Kunci:</strong> Baris 1: $[1, 1]$; Baris 2: $[0, 0]$. Daftar pasangan: $R = \{(a_1, b_1), (a_1, b_2)\}$.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan tabel matriks sederhana. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi format standar matriks pada Bab 6–8 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan label baris dan kolom sehingga matriks tidak bisa diinterpretasikan kembali jika urutan anggota bukan angka $1,2,\dots$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Matriks Relasi Refleksif</h2></summary>
<p><strong>Catatan:</strong> Salah satu keunggulan utama matriks relasi adalah kemudahan memeriksa sifat refleksif dalam sekejap: cukup lihat diagonal utama dari kiri atas ke kanan bawah. Jika seluruh entri diagonal bernilai $1$, relasi pasti refleksif.</p>
  <details>
  <summary><h3>A. Diagonal Utama Terisi</h3></summary>
  <p><strong>Catatan:</strong> Sifat refleksif dalam bentuk matriks tidak memedulikan entri di luar diagonal—seluruh perhatian tertuju pada garis $m_{11}, m_{22}, \dots, m_{nn}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan kriteria refleksif berbasis matriks dan memeriksa apakah sebuah matriks $n \times n$ refleksif secara cepat.</p>
  <h4>Poin bahasan</h4><p>Definisi $m_{ii} = 1$ untuk setiap $i = 1, \dots, n$; kebebasan entri luar diagonal ($m_{ij} \in \{0,1\}$ untuk $i \ne j$); syarat mutlak urutan baris = urutan kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada himpunan $A$ (dengan urutan baris dan kolom identik) bersifat <em>refleksif</em> jika dan hanya jika seluruh entri diagonal utama matriks $M_R$ bernilai $1$, yakni $m_{ii} = 1$ untuk semua $1 \le i \le n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan urutan baris dan kolom identik. 2. Pindai seluruh entri diagonal $m_{11}, m_{22}, \dots, m_{nn}$. 3. Jika semuanya $1$, simpulkan refleksif; jika satu saja $0$, simpulkan tidak refleksif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada matriks $3\times 3$ dengan baris 1 $[1,0,1]$, baris 2 $[0,1,0]$, baris 3 $[1,1,1]$: diagonal utamanya adalah $(1, 1, 1)$. Putusan: refleksif. <strong>Latihan:</strong> Periksa apakah matriks $3\times 3$ dengan baris 1 $[1,1,1]$, baris 2 $[1,0,1]$, baris 3 $[1,1,1]$ bersifat refleksif. <strong>Kunci:</strong> Diagonal utamanya adalah $(1, 0, 1)$. Karena $m_{22} = 0$, relasi tidak refleksif (elemen penyangkal: $a_2$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sifat refleksif pada matriks; sifat irrefleksif ($m_{ii}=0$ untuk semua $i$) disebut sekilas sebagai pembanding. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 Bab 5 dengan representasi matriks Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh entri matriks harus $1$ (termasuk di luar diagonal) agar refleksif.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Pembanding Matriks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan matriks refleksif, tidak refleksif, dan irrefleksif secara berdampingan mempertajam pengenalan pola visual diagonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan matriks refleksif ($m_{ii}=1$ semua), tidak refleksif (ada $m_{ii}=0$), dan irrefleksif ($m_{ii}=0$ semua).</p>
  <h4>Poin bahasan</h4><p>Perbandingan matriks identitas $I_n$ (refleksif terkecil), matriks penuh $J_n$ (refleksif terbesar), dan matriks segitiga atas ketat (irrefleksif).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks $M_R$ adalah <em>irrefleksif</em> bila $m_{ii} = 0$ untuk seluruh $i$; <em>refleksif</em> bila $m_{ii} = 1$ untuk seluruh $i$; dan bukan keduanya bila diagonal memuat campuran $0$ dan $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekstraksi vektor diagonal $(m_{11}, \dots, m_{nn})$. 2. Jika semua $1 \to$ refleksif. 3. Jika semua $0 \to$ irrefleksif (dan tidak refleksif). 4. Jika campuran $\to$ tidak refleksif dan tidak irrefleksif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=3$: diagonal $(1,1,1)$ refleksif; diagonal $(0,0,0)$ irrefleksif (mis. relasi $\lt$); diagonal $(1,0,1)$ bukan keduanya. <strong>Latihan:</strong> Berikan satu contoh matriks $2 \times 2$ yang tidak refleksif tetapi juga tidak irrefleksif. <strong>Kunci:</strong> Baris 1: $[1, 0]$; Baris 2: $[0, 0]$. Diagonalnya $(1, 0)$ merupakan campuran $1$ dan $0$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada perbandingan pola diagonal utama. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.2).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan visual sebelum latihan pemeriksaan pada Subbab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan 'tidak refleksif' dengan 'diagonal harus nol semua' (irrefleksif).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Hasil Uji Refleksif Matriks</h3></summary>
  <p><strong>Catatan:</strong> Pengujian cepat dapat memakai jumlah diagonal (<em>trace</em>): untuk matriks $0$-$1$ berukuran $n \times n$, refleksif setara dengan $\sum_{i=1}^n m_{ii} = n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi sifat refleksif pada matriks $n \times n$ menggunakan uji <em>trace</em> dan menyebutkan indeks gagal pertama.</p>
  <h4>Poin bahasan</h4><p>Jumlah diagonal $\mathrm{tr}(M_R) = \sum m_{ii}$; perbandingan dengan $n$; kehati-hatian terhadap salah urutan label.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk matriks relasi $M_R$ berukuran $n \times n$ (dengan urutan baris = kolom), $R$ refleksif $\iff \mathrm{tr}(M_R) = n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan label baris dan kolom sama persis. 2. Hitung $\mathrm{tr}(M_R) = m_{11} + m_{22} + \dots + m_{nn}$. 3. Bandingkan dengan $n$: sama berarti refleksif, kurang berarti tidak refleksif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada matriks $4 \times 4$ dengan diagonal $(1, 1, 0, 1)$, $\mathrm{tr}(M_R) = 3 \lt 4$, sehingga langsung disimpulkan tidak refleksif dengan saksi $a_3$. <strong>Latihan:</strong> Jika sebuah matriks relasi $5 \times 5$ memiliki $\mathrm{tr}(M_R) = 5$, apakah pasti refleksif? Bagaimana jika $\mathrm{tr}(M_R) = 0$? <strong>Kunci:</strong> Ya, pasti refleksif (semua $5$ entri diagonal pasti $1$). Jika $\mathrm{tr}(M_R) = 0$, pasti irrefleksif (semua $5$ entri diagonal pasti $0$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada uji <em>trace</em> matriks $0$-$1$ tanpa teori trace aljabar linear. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menguatkan kecepatan pemeriksaan pada latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung diagonal terbalik (dari kanan atas ke kiri bawah / anti-diagonal) sebagai pengganti diagonal utama.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Sifat Refleksif dari Matriks</h3></summary>
  <p><strong>Catatan:</strong> Simpulan yang baik selalu merujuk elemen diagonal yang terisi atau indeks $i$ spesifik yang bernilai $0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kesimpulan refleksif berbasis matriks secara tepat beserta koreksi minimal agar matriks menjadi refleksif.</p>
  <h4>Poin bahasan</h4><p>Penyebutan $\mathrm{tr}(M_R)$ vs $n$; identifikasi sel $m_{ii}=0$ yang harus diubah menjadi $1$ (penutupan refleksif minimal).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mengubah matriks tidak refleksif $M_R$ menjadi matriks refleksif terkecil yang memuatnya, cukup ubah seluruh $m_{ii}=0$ menjadi $1$ (setara $M_R \lor I_n$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis status ('refleksif' atau 'tidak refleksif'). 2. Sertakan nilai $\mathrm{tr}(M_R)/n$. 3. Jika gagal, sebut elemen $a_i$ dengan $m_{ii}=0$ dan catat jumlah sel yang perlu diubah menjadi $1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $A=\{1,2,3\}$ dengan diagonal $(1,0,0)$: tidak refleksif ($\mathrm{tr}=1/3$). Koreksi minimal: ubah $m_{22}$ dan $m_{33}$ menjadi $1$ (menambah $(2,2)$ dan $(3,3)$). <strong>Latihan:</strong> Tulis simpulan dan koreksi minimal untuk matriks $3\times 3$ berlabel $(a,b,c)$ dengan baris 1 $[1,1,0]$, baris 2 $[0,0,1]$, baris 3 $[0,1,1]$. <strong>Kunci:</strong> Tidak refleksif ($\mathrm{tr}=2/3$) karena $m_{22}=0$ (saksi $b$). Koreksi minimal: ubah $m_{22}$ menjadi $1$ (menambah pasangan $(b,b)$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kesimpulan refleksif berbasis matriks. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dengan Bab 7 (matriks simetris) dan Bab 9 (<em>loop</em> pada diagram).</p>
  <h4>Kesalahan umum</h4><p>Menghapus angka $1$ di luar diagonal saat diminta membuat koreksi minimal menjadi refleksif.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Hasil Bacaan Diagonal Matriks</h3></summary>
  <p><strong>Catatan:</strong> Mencatat vektor diagonal secara terpisah membuat pemeriksaan refleksif pada matriks besar menjadi rapi dan mudah diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat catatan audit diagonal berisi indeks, label elemen, nilai $m_{ii}$, dan status.</p>
  <h4>Poin bahasan</h4><p>Daftar tupel $(a_i, m_{ii})$; kolom status; baris rekapitulasi $\mathrm{tr}(M_R)/n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan diagonal matriks $n \times n$ selalu memiliki tepat $n$ entri berurutan sesuai label baris/kolom.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ekstraksi pasangan $(a_i, m_{ii})$ untuk $i=1,\dots,n$. 2. Tandai $\checkmark$ bila $m_{ii}=1$ dan $\times$ bila $m_{ii}=0$. 3. Tulis ringkasan skor di baris bawah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{p,q,r\}$ dan diagonal $(1,1,0)$: $(p,1)\checkmark$, $(q,1)\checkmark$, $(r,0)\times$. Skor: $2/3$ (tidak refleksif). <strong>Latihan:</strong> Buat catatan diagonal untuk matriks $4\times 4$ pada $\{1,2,3,4\}$ dengan diagonal $(1,1,1,1)$. <strong>Kunci:</strong> $(1,1)\checkmark$, $(2,1)\checkmark$, $(3,1)\checkmark$, $(4,1)\checkmark$. Skor: $4/4$ (refleksif).</p>
  <h4>Batas Cakupan</h4><p>Pencatatan teks/tabel sederhana. <strong>Sumber:</strong> Epp (2020), Bab 8 (§8.2); Rosen (2019), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Berlanjut pada pencatatan simetri matriks pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencantumkan label elemen $a_i$ sehingga indeks $i$ sulit dipetakan kembali ke himpunan $A$.</p>
  </details>
</details>


<details>
<summary><h2>Bab 7: Matriks Relasi Simetris</h2></summary>
<p><strong>Catatan:</strong> Pada matriks relasi $M_R$ berukuran $n \times n$ (dengan urutan baris dan kolom identik), sifat simetris tampak sebagai pencerminan sempurna terhadap diagonal utama: sel di posisi $(i,j)$ selalu sama nilainya dengan sel di posisi $(j,i)$.</p>
  <details>
  <summary><h3>A. Matriks Sama dengan Transposnya</h3></summary>
  <p><strong>Catatan:</strong> Transpos matriks $M_R^T$ menukar baris menjadi kolom; ketika relasi simetris, penukaran tersebut tidak mengubah isi matriks sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan kriteria simetris berbasis matriks ($m_{ij} = m_{ji}$ atau $M_R = M_R^T$) dan mengujinya pada matriks $n \times n$.</p>
  <h4>Poin bahasan</h4><p>Definisi $m_{ij} = m_{ji}$ untuk seluruh $1 \le i, j \le n$; bentuk ringkas $M_R = M_R^T$; ketidakberpengaruhannya diagonal utama ($m_{ii}$ boleh $0$ maupun $1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada himpunan $A$ (urutan baris = kolom) bersifat <em>simetris</em> jika dan hanya jika matriks relasinya simetris, yakni $M_R = M_R^T$ (setara $m_{ij} = m_{ji}$ untuk semua $i, j$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan ukuran $n \times n$ dan urutan baris = kolom. 2. Bandingkan setiap pasangan sel pencerminan $(i,j)$ dan $(j,i)$ untuk $i \lt j$ (ada $\frac{n(n-1)}{2}$ pasangan). 3. Jika seluruhnya sama, simpulkan simetris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_R$ berukuran $3\times 3$ dengan baris 1 $[1,0,1]$, baris 2 $[0,0,1]$, baris 3 $[1,1,0]$: cek $m_{12}=m_{21}=0$, $m_{13}=m_{31}=1$, $m_{23}=m_{32}=1$. Jadi $M_R = M_R^T$ (simetris). <strong>Latihan:</strong> Periksa apakah matriks $3\times 3$ dengan baris 1 $[0,1,0]$, baris 2 $[1,1,1]$, baris 3 $[0,0,0]$ simetris. <strong>Kunci:</strong> Tidak simetris karena $m_{23} = 1$ tetapi $m_{32} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat simetris matriks relasi $0$-$1$; sifat matriks simetris real/eigenvalue berada di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 Bab 6 dengan transpos matriks pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kesamaan baris dengan dirinya sendiri atau membandingkan anti-diagonal alih-alih pencerminan diagonal utama.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Pembanding Matriks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan matriks simetris dan antisimetris berdampingan memperlihatkan perbedaan tegas pola angka $1$ di kedua sisi diagonal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan matriks simetris ($m_{ij}=m_{ji}$) dari matriks antisimetris ($m_{ij}=1 \implies m_{ji}=0$ untuk $i \ne j$).</p>
  <h4>Poin bahasan</h4><p>Pola simetris (cermin sama persis); pola antisimetris (tak ada pasangan $m_{ij}=m_{ji}=1$ untuk $i \ne j$); matriks diagonal yang memenuhi keduanya sekaligus.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi $R$ bersifat <em>antisimetris</em> pada matriks $M_R$ jika dan hanya jika untuk setiap $i \ne j$, tidak pernah terjadi $m_{ij} = 1$ dan $m_{ji} = 1$ secara bersamaan (setara $m_{ij} \cdot m_{ji} = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Abaikan diagonal utama untuk uji S maupun A. 2. Periksa setiap pasangan sel cermin $(m_{ij}, m_{ji})$ ($i \lt j$). 3. Simetris: hanya boleh $(0,0)$ atau $(1,1)$. Antisimetris: hanya boleh $(0,0)$, $(1,0)$, atau $(0,1)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks $2 \times 2$ baris 1 $[0,1]$, baris 2 $[0,1]$ memiliki pasangan cermin $(m_{12}, m_{21}) = (1,0)$: tidak simetris, tetapi antisimetris. <strong>Latihan:</strong> Pada matriks $3 \times 3$, pasangan cerminnya adalah $(1,1)$, $(0,0)$, dan $(1,0)$. Tentukan status simetris dan antisimetrisnya. <strong>Kunci:</strong> Tidak simetris (karena ada pasangan $(1,0)$) dan tidak antisimetris (karena ada pasangan $(1,1)$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan matriks simetris vs antisimetris. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Memperkuat pembedaan simetris vs antisimetris dari Buku 26 Bab 9 dalam bentuk visual matriks.</p>
  <h4>Kesalahan umum</h4><p>Mengira matriks yang memiliki $m_{ii}=1$ tidak bisa antisimetris.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Hasil Uji Simetris Matriks</h3></summary>
  <p><strong>Catatan:</strong> Jumlah pasangan sel cermin yang wajib diperiksa pada matriks $n \times n$ hanyalah segitiga atas (sebanyak $\frac{n(n-1)}{2}$ pasangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi simetri matriks secara sistematis dengan mencatat pasangan $(m_{ij}, m_{ji})$ untuk $i \lt j$.</p>
  <h4>Poin bahasan</h4><p>Efisiensi cek segitiga atas vs bawah; pengecekan jumlah baris $i$ sama dengan jumlah kolom $i$ sebagai syarat perlu (bukan syarat cukup).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $M_R$ simetris, maka $\deg^+(a_i) = \deg^-(a_i)$ untuk setiap $i$ (jumlah baris ke-$i$ sama dengan jumlah kolom ke-$i$). Namun kebalikannya tidak selalu berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah baris dan kolom tiap indeks $i$; jika ada yang berbeda, pasti tidak simetris. 2. Jika semua sama, tetap periksa seluruh pasangan cermin $(m_{ij}, m_{ji})$ untuk $i \lt j$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks siklus $3 \times 3$ baris 1 $[0,1,0]$, baris 2 $[0,0,1]$, baris 3 $[1,0,0]$ punya semua jumlah baris $=1$ dan jumlah kolom $=1$, tetapi tetap tidak simetris karena $m_{12}=1 \ne 0=m_{21}$. <strong>Latihan:</strong> Berapa banyak pasangan cermin segitiga atas yang harus diperiksa pada matriks $4 \times 4$? <strong>Kunci:</strong> $\frac{4 \times 3}{2} = 6$ pasangan sel cermin.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada uji simetri matriks relasi $0$-$1$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.2).</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian pemeriksaan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan matriks simetris hanya karena seluruh jumlah baris sama dengan jumlah kolom.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Sifat Simetris dari Matriks</h3></summary>
  <p><strong>Catatan:</strong> Simpulan akhir menyatakan secara tegas apakah $M_R = M_R^T$ serta menyebut satu pasangan indeks penyangkal bila tidak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kesimpulan simetri berbasis matriks beserta koreksi minimal (mengubah $m_{ji}=0$ menjadi $1$) bila diminta penutupan simetris.</p>
  <h4>Poin bahasan</h4><p>Putusan $M_R = M_R^T$; saksi $(i,j)$ dengan $m_{ij}=1, m_{ji}=0$; penutupan simetris $M_R \lor M_R^T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penutupan simetris terkecil bagi matriks relasi $M_R$ diperoleh dengan operasi OR biner elemen demi elemen terhadap transposnya: $M_R \lor M_R^T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis status ('simetris' atau 'tidak simetris'). 2. Jika gagal, sebutkan sel penyangkal $(i,j)$ dengan $m_{ij} \ne m_{ji}$. 3. Untuk perbaikan minimal, ubah setiap pasangan $(1,0)$ atau $(0,1)$ menjadi $(1,1)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada matriks $2\times 2$ baris 1 $[1,1]$, baris 2 $[0,0]$: tidak simetris karena $m_{12}=1 \ne 0=m_{21}$. Koreksi minimal: ubah $m_{21}$ menjadi $1$. <strong>Latihan:</strong> Tulis simpulan simetri dan koreksi minimal untuk matriks $3\times 3$ baris 1 $[0,1,0]$, baris 2 $[0,0,1]$, baris 3 $[0,1,0]$. <strong>Kunci:</strong> Tidak simetris karena $m_{12}=1 \ne 0=m_{21}$. Koreksi minimal: ubah $m_{21}$ menjadi $1$ (menambah pasangan $(a_2, a_1)$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesimpulan simetri matriks. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan Bab 10 (transpos matriks).</p>
  <h4>Kesalahan umum</h4><p>Menghapus entri $1$ padahal koreksi penutupan simetris menambah entri $1$ agar semua pasangan terbalas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menggambar Diagram Panah Simetris</h3></summary>
  <p><strong>Catatan:</strong> Dari matriks simetris, setiap angka $1$ di luar diagonal pasti hadir berpasangan sehingga diagram panahnya selalu memiliki panah bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram panah dari matriks simetris dan langsung mengenali apakah matriks tersebut juga refleksif.</p>
  <h4>Poin bahasan</h4><p>Konversi pasangan $(m_{ij}, m_{ji})=(1,1)$ menjadi dua panah berlawanan; konversi $m_{ii}=1$ menjadi <em>loop</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada diagram panah dari matriks simetris, tidak pernah ada satu pun panah tunggal antar-titik berbeda tanpa panah kembaran berlawanan arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Gambar seluruh titik anggota $A$. 2. Pindai diagonal untuk menggambar <em>loop</em>. 3. Pindai segitiga atas ($i \lt j$); tiap kali $m_{ij}=1$, gambar dua panah berlawanan $a_i \rightleftarrows a_j$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks simetris $3\times 3$ baris 1 $[1,1,0]$, baris 2 $[1,1,1]$, baris 3 $[0,1,1]$ menghasilkan $3$ <em>loop</em> ($1,2,3$) dan dua pasang panah bolak-balik ($1 \rightleftarrows 2$ dan $2 \rightleftarrows 3$). <strong>Latihan:</strong> Jika sebuah matriks simetris $3 \times 3$ memiliki diagonal $(0,0,0)$ dan tepat $4$ angka $1$ seluruhnya, berapa pasang panah bolak-balik yang tergambar? <strong>Kunci:</strong> $4 / 2 = 2$ pasang panah bolak-balik (tanpa <em>loop</em>).</p>
  <h4>Batas Cakupan</h4><p>Latihan sketsa teks/deskripsi diagram dari matriks simetris. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.2).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis visual penuh pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis tanpa kepala panah pada salah satu arah saat menyalin matriks simetris.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa Isi Matriks Simetris</h3></summary>
  <p><strong>Catatan:</strong> Daftar cek segitiga atas memudahkan audit cepat matriks simetris berukuran $3\times 3$ hingga $5\times 5$ tanpa bingung membandingkan ulang sel yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan pemeriksaan pasangan cermin $(i,j)$ vs $(j,i)$ secara terstruktur.</p>
  <h4>Poin bahasan</h4><p>Daftar baris $(i,j)$ dengan $i \lt j$, nilai $m_{ij}$, nilai $m_{ji}$, status Sama/Beda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk matriks $n \times n$, jumlah total baris pemeriksaan segitiga atas adalah $\binom{n}{2} = \frac{n(n-1)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Daftarkan semua pasangan indeks $(i,j)$ dengan $i \lt j$. 2. Isi $m_{ij}$ dan $m_{ji}$. 3. Beri tanda $\checkmark$ jika sama dan $\times$ jika berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada matriks $3\times 3$: periksa $(1,2)$ vs $(2,1)$, $(1,3)$ vs $(3,1)$, dan $(2,3)$ vs $(3,2)$. Semua $\checkmark$ berarti $M_R = M_R^T$. <strong>Latihan:</strong> Lengkapi cek segitiga atas untuk baris 1 $[1,0,1]$, baris 2 $[0,1,0]$, baris 3 $[0,0,1]$. <strong>Kunci:</strong> $(1,2)$ vs $(2,1)$: $0=0\,\checkmark$; $(1,3)$ vs $(3,1)$: $1 \ne 0\,\times$; $(2,3)$ vs $(3,2)$: $0=0\,\checkmark$. Putusan: tidak simetris.</p>
  <h4>Batas Cakupan</h4><p>Audit manual matriks berukuran kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Berlanjut pada uji sifat transitif dalam matriks pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pasangan diagonal $(i,i)$ ke dalam daftar cek simetri (yang tidak pernah bisa gagal).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Matriks Relasi Transitif</h2></summary>
<p><strong>Catatan:</strong> Berbeda dari refleksif dan simetris yang langsung terlihat mata dari satu lokasi matriks, sifat transitif membutuhkan pemeriksaan rantai melalui perkalian matriks Boolean $M_R^{[2]} = M_R \odot M_R$. Relasi transitif tepat ketika setiap angka $1$ pada $M_R^{[2]}$ juga bernilai $1$ pada $M_R$.</p>
  <details>
  <summary><h3>A. Memeriksa Rantai lewat Matriks</h3></summary>
  <p><strong>Catatan:</strong> Entri ke-$(i,k)$ pada hasil perkalian matriks Boolean $M_R^{[2]}$ bernilai $1$ jika dan hanya jika terdapat perantara $j$ sehingga $m_{ij}=1$ dan $m_{jk}=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung entri $M_R^{[2]} = M_R \odot M_R$ dan menggunakan syarat $M_R^{[2]} \le M_R$ untuk menguji transitivitas.</p>
  <h4>Poin bahasan</h4><p>Perkalian Boolean baris $i$ dan kolom $k$: $(M_R^{[2]})_{ik} = \bigvee_{j=1}^n (m_{ij} \land m_{jk})$; aturan $M_R^{[2]} \le M_R$ (setiap posisi bernilai $1$ di $M_R^{[2]}$ wajib bernilai $1$ di $M_R$).</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada himpunan $A$ bersifat <em>transitif</em> jika dan hanya jika setiap entri $(M_R^{[2]})_{ik} = 1$ diikuti oleh $(M_R)_{ik} = 1$, ditulis $M_R^{[2]} \le M_R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $M_R^{[2]} = M_R \odot M_R$ memakai OR ($\lor$) untuk penjumlahan dan AND ($\land$) untuk perkalian. 2. Bandingkan sel demi sel terhadap $M_R$. 3. Jika tidak ada posisi dengan $(M_R^{[2]})_{ik}=1$ dan $(M_R)_{ik}=0$, maka $R$ transitif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $R=\{(1,2),(2,3),(1,3)\}$: $M_R$ memiliki baris 1 $[0,1,1]$, baris 2 $[0,0,1]$, baris 3 $[0,0,0]$. Hasil $M_R^{[2]}$ hanya memiliki satu angka $1$ di posisi $(1,3)$. Karena $(M_R)_{13}=1$, maka $R$ transitif. <strong>Latihan:</strong> Apa arti jika pada suatu sel ditemukan $(M_R^{[2]})_{13} = 1$, tetapi $(M_R)_{13} = 0$? <strong>Kunci:</strong> Terdapat jalur $2$ langkah dari $a_1$ ke $a_3$ melalui perantara $a_j$, namun tidak ada jalur langsung $(a_1, a_3) \in R$. Jadi $R$ tidak transitif.</p>
  <h4>Batas Cakupan</h4><p>Membatasi bahasan pada uji transitif dengan $M_R^{[2]}$; algoritma Warshall untuk penutupan transitif penuh menjadi milik cabang Matematika Diskrit. <strong>Sumber:</strong> Rosen (2019), Bab 9.3–9.4; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 Bab 7 dan Bab 12 ($R^2 \subseteq R$) ke operasi matriks pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penjumlahan aritmetika biasa (sehingga muncul angka $2$ atau $3$) dan lupa mengubahnya menjadi $1$ pada perkalian Boolean.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Pembanding Matriks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan satu matriks transitif dan satu matriks tidak transitif yang nyaris identik memperlihatkan secara nyata mengapa satu angka $0$ di sel kritis bisa menggugurkan transitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $M_R^{[2]}$ untuk dua matriks pembanding $3 \times 3$ dan menunjukkan posisi perbedaan penentu.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kasus $(1,2),(2,3),(1,3)$ (transitif) vs $(1,2),(2,3)$ (tidak transitif); kasus siklus $1 \to 2 \to 1$ yang butuh diagonal $m_{11}=m_{22}=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks relasi simetris yang tidak refleksif seperti $M_R = \begin{bmatrix}0 & 1\\ 1 & 0\end{bmatrix}$, berlaku $M_R^{[2]} = I_2 \not\le M_R$, sehingga pasti tidak transitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $M_R^{[2]}$ masing-masing matriks. 2. Lingkari setiap sel bernilai $1$ pada $M_R^{[2]}$. 3. Pastikan sel pada posisi yang sama di $M_R$ juga bernilai $1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_1$ baris 1 $[0,1]$, baris 2 $[1,0]$: $M_1^{[2]}$ = baris 1 $[1,0]$, baris 2 $[0,1]$. Karena $(M_1^{[2]})_{11}=1$ tetapi $(M_1)_{11}=0$, $M_1$ tidak transitif. <strong>Latihan:</strong> Hitung $M_R^{[2]}$ untuk $M_R$ baris 1 $[0,1,0]$, baris 2 $[0,0,1]$, baris 3 $[0,0,0]$ dan putuskan transitivitasnya. <strong>Kunci:</strong> $M_R^{[2]}$ = baris 1 $[0,0,1]$, baris 2 $[0,0,0]$, baris 3 $[0,0,0]$. Karena $(M_R^{[2]})_{13}=1$ sedangkan $(M_R)_{13}=0$, maka tidak transitif.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada contoh matriks kecil $2\times 2$ dan $3\times 3$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi sebelum pemeriksaan penuh pada Subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa saat melihat diagonal utama penuh $0$ dan mengira matriksnya pasti tidak transitif; padahal matriks segitiga atas ketat ($\lt$) transitif walau diagonalnya $0$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Hasil Uji Transitif Matriks</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan paling umum dalam uji transitif matriks adalah salah mengira syaratnya $M_R^{[2]} = M_R$ padahal yang benar adalah ketaksamaan entri $M_R^{[2]} \le M_R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi perhitungan baris-kolom Boolean pada $M_R^{[2]}$ dan membandingkannya dengan benar terhadap $M_R$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan '$\le$' (boleh ada $1$ di $M_R$ yang bernilai $0$ di $M_R^{[2]}$) vs '$=$'; cek tiap posisi pelanggaran $(i,k)$ sekaligus mengidentifikasi perantara $j$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat $j$ sedemikian sehingga $m_{ij}=1$ dan $m_{jk}=1$ tetapi $m_{ik}=0$, maka tripel $(a_i, a_j, a_k)$ adalah saksi penyangkal transitivitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Periksa ulang perkalian Boolean tiap baris $i$ dengan kolom $k$. 2. Cari sel dengan $(M_R^{[2]})_{ik} = 1$ dan $(M_R)_{ik} = 0$. 3. Jika ada, tentukan indeks $j$ di mana $m_{ij}=m_{jk}=1$ sebagai bukti perantara.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks $M_R$ untuk $R=\{(1,2)\}$ pada $\{1,2\}$ memiliki $M_R^{[2]} = \mathbf{0}$ (semua nol). Karena $0 \le m_{ik}$ selalu benar, $M_R^{[2]} \le M_R$ terpenuhi ($R$ transitif secara hampa). <strong>Latihan:</strong> Jika sebuah matriks $M_R$ memiliki $(M_R)_{13} = 1$ tetapi $(M_R^{[2]})_{13} = 0$, apakah hal tersebut melanggar sifat transitif? <strong>Kunci:</strong> Tidak melanggar. Syarat $M_R^{[2]} \le M_R$ membolehkan sel $(i,k)$ bernilai $0$ di $M_R^{[2]}$ dan $1$ di $M_R$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi $M_R^{[2]} \le M_R$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3–9.4; Hammack (2018), Bab 11 (§11.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat $R^2 \subseteq R$ dari Buku 26 Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menolak status transitif hanya karena $M_R^{[2]} \ne M_R$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Sifat Transitif dari Matriks</h3></summary>
  <p><strong>Catatan:</strong> Simpulan transitif matriks yang tuntas menyajikan status akhir, perbandingan $M_R^{[2]}$ vs $M_R$, serta saksi indeks $(i,j,k)$ bila gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kesimpulan transitivitas dari matriks $M_R$ secara rapi dan mudah diverifikasi.</p>
  <h4>Poin bahasan</h4><p>Format putusan transitif berbasis matriks; menyebutkan jumlah sel pelanggaran; penandaan kasus ekuivalen/poset bila digabung dengan Bab 6 dan 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika matriks $M_R$ memenuhi $m_{ii}=1$ semua (Bab 6), $M_R = M_R^T$ (Bab 7), dan $M_R^{[2]} \le M_R$ (Bab 8), maka $R$ adalah relasi ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Nyatakan status ('transitif' atau 'tidak transitif'). 2. Tulis matriks $M_R^{[2]}$ hasil hitungan. 3. Jika gagal, sebutkan minimal satu sel pelanggar $(i,k)$ beserta perantara $j$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_R$ baris 1 $[1,1,0]$, baris 2 $[1,1,1]$, baris 3 $[0,1,1]$: diperoleh $(M_R^{[2]})_{13} = (1\land 0)\lor(1\land 1)\lor(0\land 1) = 1$, padahal $(M_R)_{13}=0$. Putusan: tidak transitif (saksi $a_1 \to a_2 \to a_3$). <strong>Latihan:</strong> Pada matriks di atas, apakah $R$ refleksif dan simetris? Apakah $R$ merupakan relasi ekuivalen? <strong>Kunci:</strong> Refleksif (diagonal $1,1,1$) dan simetris ($M_R=M_R^T$), tetapi bukan relasi ekuivalen karena tidak transitif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesimpulan transitif berbasis matriks. <strong>Sumber:</strong> Rosen (2019), Bab 9.3, Bab 9.5; Epp (2020), Bab 8 (§8.2–§8.3).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6, Bab 7, dan Bab 8 menjadi satu paket uji matriks lengkap.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'tidak transitif' tanpa menunjukkan sel $(i,k)$ mana yang melanggar $M_R^{[2]} \le M_R$.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Isi Matriks $M_R^{[2]}$</h3></summary>
  <p><strong>Catatan:</strong> Mencatat proses perkalian baris-kolom secara eksplisit mengurangi kesalahan hitung saat mengisi $M_R^{[2]}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun perhitungan rinci tiap entri $(M_R^{[2]})_{ik}$ dengan mengidentifikasi indeks perantara $j$.</p>
  <h4>Poin bahasan</h4><p>Rumus ekspansi $\bigvee_j (m_{ij} \land m_{jk})$; pelacakan cepat hanya pada entri bernilai $0$ di $M_R$ (untuk mencari pelanggaran).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menguji transitivitas saja, cukup hitung $(M_R^{[2]})_{ik}$ pada sel-sel di mana $(M_R)_{ik} = 0$, karena bila $(M_R)_{ik} = 1$ maka ketaksamaan $(M_R^{[2]})_{ik} \le 1$ pasti terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tandai seluruh sel $(i,k)$ yang bernilai $0$ di $M_R$. 2. Untuk tiap sel tersebut, hitung $\bigvee_j (m_{ij} \land m_{jk})$. 3. Begitu satu menghasilkan $1$, hentikan dan simpulkan tidak transitif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $(M_R)_{13}=0$, baris $1$ adalah $[1,1,0]$, dan kolom $3$ adalah $[0,1,1]^T$, maka pasangan $j=2$ memberi $1 \land 1 = 1$, sehingga langsung terbukti tidak transitif tanpa menghitung sel lain. <strong>Latihan:</strong> Mengapa kita tidak perlu menghitung $(M_R^{[2]})_{ik}$ apabila sudah diketahui $(M_R)_{ik} = 1$ saat menguji transitivitas? <strong>Kunci:</strong> Karena nilai $(M_R^{[2]})_{ik}$ hanya $0$ atau $1$, dan keduanya selalu $\le 1 = (M_R)_{ik}$, sehingga sel tersebut tidak mungkin melanggar syarat $M_R^{[2]} \le M_R$.</p>
  <h4>Batas Cakupan</h4><p>Trik pemeriksaan cepat matriks $0$-$1$ ukuran kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.3–9.4; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup kelompok uji matriks (Bab 6–8) sebelum berpindah ke uji visual diagram panah (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa angka hasil penggabungan OR adalah $1$, bukan jumlah perantara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Diagram Panah dan Sifat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan pemeriksaan sifat dari matriks ke diagram panah: setiap <em>loop</em> menandakan refleksif, setiap panah dua arah menandakan simetris (dan ketiadaannya menandakan antisimetris), serta segitiga pintas menandakan transitif.</p>
  <details>
  <summary><h3>A. Panah Balik untuk Simetris</h3></summary>
  <p><strong>Catatan:</strong> Pada diagram panah, sifat simetris sangat mudah dilihat: tidak boleh ada satu pun panah satu arah antar-titik berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan status simetris dan antisimetris suatu relasi langsung dari pola anak panah pada graf berarah.</p>
  <h4>Poin bahasan</h4><p>Simetris: setiap panah $a \to b$ ($a \ne b$) memiliki panah balik $b \to a$; antisimetris: tidak ada pasangan panah berlawanan $a \rightleftarrows b$ ($a \ne b$); <em>loop</em> diabaikan untuk keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berarah $G=(A,R)$: $R$ <em>simetris</em> $\iff$ setiap busur antar-simpul berbeda berpasangan dua arah; $R$ <em>antisimetris</em> $\iff$ tidak ada busur dua arah antar-simpul berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Abaikan semua <em>loop</em>. 2. Pindai tiap panah $a \to b$ antar-simpul berbeda. 3. Jika semua punya pasangan balik, simpulkan simetris; jika tak ada satu pun yang punya pasangan balik, simpulkan antisimetris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf dengan <em>loop</em> di $1$, panah $1 \to 2$, dan $2 \to 3$ (tanpa balik) langsung terlihat tidak simetris dan sekaligus antisimetris. <strong>Latihan:</strong> Jika sebuah graf berarah hanya memiliki $3$ titik dan $3$ <em>loop</em> (tanpa panah antartitik), apakah simetris dan antisimetris? <strong>Kunci:</strong> Ya, keduanya berlaku (simetris sekaligus antisimetris) karena tidak ada panah antar-simpul berbeda.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi visual sifat simetris dan antisimetris. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 Bab 6 &amp; Bab 9 serta Bab 7 buku ini ke representasi diagram panah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keberadaan <em>loop</em> membatalkan sifat antisimetris.</p>
  </details>
  <details>
  <summary><h3>B. Panah Diri untuk Refleksif</h3></summary>
  <p><strong>Catatan:</strong> Sifat refleksif pada diagram panah dikenali dalam satu pandangan: setiap titik tanpa terkecuali harus memakai 'topi' berupa <em>loop</em> melingkar ke dirinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji sifat refleksif pada diagram panah, termasuk mewaspadai titik terisolasi yang tidak memiliki <em>loop</em>.</p>
  <h4>Poin bahasan</h4><p>Hitung <em>loop</em> vs total titik $|A|$; kasus irrefleksif (tidak ada satu pun <em>loop</em> di gambar); kewaspadaan pada simpul terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada $A$ bersifat <em>refleksif</em> jika dan hanya jika setiap simpul $v \in A$ pada graf berarah $G=(A,R)$ memiliki tepat satu <em>loop</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah titik seluruhnya ($|A|$). 2. Hitung jumlah titik yang memiliki <em>loop</em>. 3. Jika sama persis ($|A|$ buah), refleksif; jika kurang, tunjuk titik tanpa <em>loop</em> sebagai penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Diagram pada $A=\{a,b,c\}$ dengan <em>loop</em> hanya di $a$ dan $b$ (titik $c$ tanpa <em>loop</em>) langsung terlihat tidak refleksif dengan saksi $c$. <strong>Latihan:</strong> Sebuah diagram panah untuk $|A|=4$ memiliki $3$ <em>loop</em> dan $5$ panah antartitik. Apakah relasi tersebut refleksif? <strong>Kunci:</strong> Tidak refleksif, karena hanya $3$ dari $4$ titik yang memiliki <em>loop</em> (ada $1$ titik tanpa <em>loop</em>).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada deteksi visual <em>loop</em> untuk sifat refleksif. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.2).</p>
  <h4>Keterkaitan</h4><p>Padanan visual langsung dari uji diagonal matriks pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan titik terisolasi saat menghitung apakah semua titik sudah memiliki <em>loop</em>.</p>
  </details>
  <details>
  <summary><h3>C. Contoh Pembanding Graf Berarah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat pola graf kecil—rantai terbuka, segitiga transitif, dua panah bolak-balik tanpa <em>loop</em>, dan klik penuh—memperjelas kaitan visual dengan sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan visual graf berarah yang transitif dari yang tidak transitif.</p>
  <h4>Poin bahasan</h4><p>Rantai terbuka $a \to b \to c$ (tidak transitif) vs segitiga pintas $a \to b \to c$ plus $a \to c$ (transitif); panah bolak-balik $a \rightleftarrows b$ tanpa <em>loop</em> (tidak transitif).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berarah, $R$ bersifat <em>transitif</em> jika setiap kali ada jalur dua panah $a \to b \to c$, terdapat pula panah pintas langsung $a \to c$ (atau <em>loop</em> di $a$ bila $a=c$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cari setiap simpul $b$ yang memiliki panah masuk ($a \to b$) dan panah keluar ($b \to c$). 2. Periksa apakah panah langsung $a \to c$ sudah tergambar. 3. Jika $a=c$, periksa apakah <em>loop</em> di $a$ sudah tergambar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf $1 \rightleftarrows 2$ tanpa <em>loop</em> tidak transitif karena jalur $1 \to 2 \to 1$ membutuhkan <em>loop</em> di titik $1$ (dan $2 \to 1 \to 2$ membutuhkan <em>loop</em> di $2$). <strong>Latihan:</strong> Pada graf $A=\{1,2,3\}$ dengan panah $1 \to 2$, $2 \to 3$, $1 \to 3$, $3 \to 1$: mengapa graf tersebut tidak transitif? <strong>Kunci:</strong> Karena jalur $2 \to 3 \to 1$ membutuhkan panah $2 \to 1$, dan jalur $1 \to 3 \to 1$ membutuhkan <em>loop</em> di $1$; keduanya tidak ada di gambar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pola graf berarah hingga kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pola dua panah Bab 3 Subbab C dengan uji transitif visual.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa <em>loop</em> saat dua simpul memiliki panah bolak-balik $a \rightleftarrows b$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Sifat dari Diagram Panah</h3></summary>
  <p><strong>Catatan:</strong> Simpulan visual yang rapi merangkum keempat sifat (R, S, A, T) beserta bukti grafisnya (<em>loop</em>, panah balik, panah pintas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kesimpulan R–S–A–T dan klasifikasi (ekuivalen / urutan parsial) langsung dari sebuah diagram panah.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi 4 syarat visual; penulisan bukti grafis yang jelas; pengenalan klaster penuh ber-<em>loop</em> (relasi ekuivalen).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berarah suatu relasi ekuivalen, setiap komponen terhubung merupakan graf lengkap ber-<em>loop</em> (seluruh pasangan simpul dalam satu kelompok saling terhubung dua arah dan memiliki <em>loop</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek <em>loop</em> di semua titik (R). 2. Cek apakah semua panah berpasangan dua arah (S). 3. Cek apakah tak ada panah dua arah (A). 4. Cek seluruh jalur $2$ langkah beserta pintasnya (T).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Graf pada $\{1,2,3\}$ dengan <em>loop</em> di semua titik, panah $1 \rightleftarrows 2$, dan titik $3$ hanya ber-<em>loop</em>: R=Ya, S=Ya, A=Tidak, T=Ya. Kategori: relasi ekuivalen (terbagi dua klaster: $\{1,2\}$ dan $\{3\}$). <strong>Latihan:</strong> Sebuah graf berarah $3$ titik memiliki $3$ <em>loop</em>, panah $1 \to 2$, $2 \to 3$, dan $1 \to 3$. Klasifikasikan relasi tersebut. <strong>Kunci:</strong> R=Ya, S=Tidak, A=Ya, T=Ya. Kategori: relasi urutan parsial (bahkan urutan total).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesimpulan sifat dasar dari diagram panah. <strong>Sumber:</strong> Hammack (2018), Bab 11 (§11.2–§11.3); Rosen (2019), Bab 9.3, Bab 9.5.</p>
  <h4>Keterkaitan</h4><p>Menyatukan visualisasi diagram (Bab 2–3, 9) dengan matriks (Bab 6–8).</p>
  <h4>Kesalahan umum</h4><p>Hanya menyebut 'gambar terlihat simetris' tanpa memverifikasi setiap panah antartitik berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Hasil Bacaan Sifat dari Diagram</h3></summary>
  <p><strong>Catatan:</strong> Lembar dokumentasi graf mencatat jumlah <em>loop</em>, status pasangan bolak-balik, dan jalur dua langkah yang ditemukan pada diagram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat catatan audit sifat graf berarah yang ringkas dan dapat diverifikasi ulang.</p>
  <h4>Poin bahasan</h4><p>Ringkasan: $(|A|, |R|, \text{jumlah loop}, \text{status R/S/A/T}, \text{saksi grafis})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya <em>loop</em> ditambah banyaknya panah non-<em>loop</em> selalu tepat sama dengan $|R|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis jumlah titik dan panah total. 2. Catat titik yang tidak memiliki <em>loop</em> (bila ada). 3. Catat panah satu arah (bila ada) atau pasangan bolak-balik (bila ada). 4. Catat jalur $2$ langkah tanpa pintas (bila ada).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $R=\{(1,1),(1,2),(2,3)\}$ di $\{1,2,3\}$: $|A|=3, |R|=3, \text{loop}=1$ ($1$). R=T (tanpa <em>loop</em>: $2,3$); S=T ($1\to 2$); A=Y; T=T ($1\to 2\to 3$ tanpa $1\to 3$). <strong>Latihan:</strong> Lengkapi catatan audit untuk graf $A=\{a,b\}$ dengan $R=\{(a,a),(b,b),(a,b),(b,a)\}$. <strong>Kunci:</strong> $|A|=2, |R|=4, \text{loop}=2$. R=Y, S=Y, A=T ($(a,b),(b,a)$), T=Y. Kategori: relasi ekuivalen.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan teks/tabel sederhana. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju operasi transpos dan perkalian matriks pada Bab 10–11.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan jumlah <em>loop</em> pada catatan sehingga pemeriksaan refleksif tidak punya jejak bukti.</p>
  </details>
</details>


<details>
<summary><h2>Bab 10: Relasi Invers dalam Matriks</h2></summary>
<p><strong>Catatan:</strong> Jika sebuah relasi $R$ disajikan sebagai matriks $M_R$, maka membalik seluruh pasangan menjadi relasi invers $R^{-1}$ setara dengan satu operasi matriks yang sangat bersih: transpos matriks ($M_{R^{-1}} = M_R^T$), yaitu menukar baris menjadi kolom.</p>
  <details>
  <summary><h3>A. Transpos Matriks</h3></summary>
  <p><strong>Catatan:</strong> Transpos memindahkan entri pada baris $i$, kolom $j$ menjadi entri pada baris $j$, kolom $i$ tanpa mengubah diagonal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan dan menerapkan rumus $M_{R^{-1}} = M_R^T$ untuk memperoleh matriks relasi invers dari $M_R$.</p>
  <h4>Poin bahasan</h4><p>Definisi $(M^T)_{ji} = m_{ij}$; perubahan ukuran dari $m \times n$ menjadi $n \times m$; sifat $(M^T)^T = M$; ketetapan diagonal utama pada matriks persegi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk relasi $R \subseteq A \times B$ dengan matriks $M_R$ berukuran $m \times n$, matriks relasi invers $R^{-1} \subseteq B \times A$ adalah transposnya: $M_{R^{-1}} = M_R^T$ berukuran $n \times m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil baris ke-$1$ dari $M_R$, lalu tulis tegak sebagai kolom ke-$1$ dari $M_R^T$. 2. Ulangi untuk seluruh baris hingga baris ke-$m$. 3. Tukar pula label himpunan baris ($A$) dan kolom ($B$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_R$ berukuran $2 \times 3$ dengan baris 1 $[1, 0, 1]$ dan baris 2 $[0, 1, 1]$, transposnya $M_R^T$ berukuran $3 \times 2$ adalah baris 1 $[1,0]$, baris 2 $[0,1]$, baris 3 $[1,1]$. <strong>Latihan:</strong> Jika $M_R$ berukuran $4 \times 2$ dan memiliki $3$ angka $1$, berapakah ukuran $M_{R^{-1}}$ dan berapa jumlah angka $1$ di dalamnya? <strong>Kunci:</strong> Ukuran $M_{R^{-1}}$ adalah $2 \times 4$ dengan jumlah angka $1$ tetap $3$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi transpos pada matriks relasi $0$-$1$; sifat determinan/invers aljabar linear berada di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 Bab 11 (relasi invers) dengan Bab 7 (matriks simetris $M_R = M_R^T$).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan baris dari bawah ke atas alih-alih menukar baris menjadi kolom.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Hitungan Transpos</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan satu contoh lengkap dari daftar $R \to M_R \to M_R^T \to R^{-1}$ membuktikan kesetaraan antara pembalikan pasangan dan transpos matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung transpos matriks relasi berukuran $2\times 3$ dan $3\times 3$ lalu membaca balik hasilnya ke daftar pasangan $R^{-1}$.</p>
  <h4>Poin bahasan</h4><p>Verifikasi dua jalur ($R \to R^{-1} \to M_{R^{-1}}$ vs $R \to M_R \to M_R^T$); perbandingan jumlah baris/kolom sebelum dan sesudah transpos.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah baris ke-$i$ pada $M_R$ ($\deg^+(a_i)$) berpindah menjadi jumlah kolom ke-$i$ pada $M_R^T$ ($\deg^-(a_i)$ pada $R^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun $M_R$ dari $R$. 2. Hitung $M_R^T$ dengan memindah baris menjadi kolom. 3. Baca balik sel bernilai $1$ pada $M_R^T$ sebagai pasangan $(b_j, a_i)$. 4. Cocokkan dengan $R^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $A=\{1,2,3\}$ dan $R=\{(1,2),(1,3),(2,3)\}$: $M_R$ baris $[0,1,1]$, $[0,0,1]$, $[0,0,0]$. Transposnya $M_R^T$ baris $[0,0,0]$, $[1,0,0]$, $[1,1,0]$, yang tepat terbaca $R^{-1}=\{(2,1),(3,1),(3,2)\}$. <strong>Latihan:</strong> Hitung $M_R^T$ untuk $M_R$ berukuran $3\times 3$ baris 1 $[1,1,0]$, baris 2 $[0,1,1]$, baris 3 $[0,0,1]$. <strong>Kunci:</strong> Baris 1: $[1, 0, 0]$; Baris 2: $[1, 1, 0]$; Baris 3: $[0, 1, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada contoh hitungan transpos matriks $0$-$1$ kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan hasil pada Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah entri diagonal utama saat melakukan transpos, padahal sel $m_{ii}$ selalu tetap di posisinya.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Hasil Transpos</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan cepat memastikan transpos yang dihasilkan tidak kehilangan angka $1$ dan mengembalikan matriks asli jika ditranspos ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi hasil $M_R^T$ dengan uji involusi, uji diagonal, dan uji jumlah baris/kolom.</p>
  <h4>Poin bahasan</h4><p>Cek $(M_R^T)^T = M_R$; cek diagonal utama tetap sama; cek total angka $1$ tetap sama; cek dimensi tertukar $m\times n \to n\times m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap matriks $M_R$ berukuran $m \times n$, berlaku $(M_R^T)^T = M_R$ dan jika $m=n$ maka $\mathrm{tr}(M_R^T) = \mathrm{tr}(M_R)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan ukuran $M_R^T$ adalah $n \times m$. 2. Pastikan jumlah angka $1$ sama dengan $M_R$. 3. Ambil baris ke-$1$ dari $M_R^T$ dan cocokkan dengan kolom ke-$1$ dari $M_R$. 4. Bila $m=n$, pastikan diagonal utama identik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $M_R$ memiliki kolom ke-$2$ bernilai $[1, 0, 1]^T$, maka baris ke-$2$ dari $M_R^T$ wajib bernilai $[1, 0, 1]$. Jika tertulis $[1, 1, 0]$, terjadi salah salin. <strong>Latihan:</strong> Diketahui $M_R$ adalah matriks $3\times 3$ dengan diagonal $(1, 0, 1)$, tetapi $M_R^T$ hasil hitungan siswa memiliki diagonal $(1, 1, 0)$. Benarkah hitungan tersebut? <strong>Kunci:</strong> Salah. Operasi transpos tidak pernah mengubah entri diagonal utama, sehingga diagonal $M_R^T$ wajib tetap $(1, 0, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Validasi manual transpos matriks biner. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan Subbab 10.B sebelum menyimpulkan sifat pada Subbab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek total angka $1$ tanpa mencocokkan diagonal utama atau baris-kolom.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan Sifat dari Matriks dan Transposnya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan $M_R$ dengan $M_R^T$ memberi satu kriteria terpadu untuk sifat simetris maupun antisimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menarik simpulan sifat simetris ($M_R = M_R^T$) dan antisimetris ($M_R \land M_R^T \le I_n$) langsung dari perbandingan kedua matriks.</p>
  <h4>Poin bahasan</h4><p>Kriteria simetris $M_R = M_R^T$; kriteria antisimetris (operasi AND elemen demi elemen $M_R \land M_R^T$ hanya boleh memuat $1$ di diagonal utama); sifat refleksif tak berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks relasi $M_R$ berukuran $n \times n$: (1) $R$ simetris $\iff M_R = M_R^T$; (2) $R$ antisimetris $\iff (M_R \land M_R^T)_{ij} = 0$ untuk semua $i \ne j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung $M_R^T$. 2. Bandingkan sel demi sel dengan $M_R$: identik berarti simetris. 3. Hitung $M_R \land M_R^T$ (isi $1$ hanya jika kedua sel sama-sama $1$). 4. Jika semua $1$ hanya ada di diagonal utama, maka antisimetris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_R$ baris $[1,1,0]$, $[0,1,0]$, $[1,0,1]$: $M_R^T$ baris $[1,0,1]$, $[1,1,0]$, $[0,0,1]$. Irisan AND hanya bernilai $1$ di diagonal $(1,1,1)$ $\implies$ tidak simetris, tetapi antisimetris. <strong>Latihan:</strong> Jika $M_R \land M_R^T = I_3$, apakah relasi $R$ bersifat refleksif dan antisimetris? <strong>Kunci:</strong> Ya. Karena hasil AND di diagonal adalah $1$ semua, maka $M_R$ sendiri pasti berdiagonal $1$ semua (refleksif). Karena hasil AND di luar diagonal adalah $0$ semua, maka $R$ antisimetris.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada simpulan sifat relasi lewat transpos. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.2).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6, Bab 7, dan Bab 10 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menulis $M_R \land M_R^T = \mathbf{0}$ sebagai syarat antisimetris; syarat nol seluruhnya adalah untuk asimetris.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menggambar Diagram Panah Invers</h3></summary>
  <p><strong>Catatan:</strong> Pada diagram panah, invers $R^{-1}$ diperoleh hanya dengan membalik arah ujung setiap anak panah (sedangkan <em>loop</em> tetap melingkar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram panah $R^{-1}$ dari diagram $R$ maupun dari $M_R^T$ dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Pembalikan arah tiap busur $a \to b$ menjadi $b \to a$; <em>loop</em> tidak berubah; pertukaran $\deg^+$ dan $\deg^-$ pada setiap simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf berarah $R^{-1}$, derajat keluar setiap simpul sama dengan derajat masuknya pada graf $R$: $\deg^+_{R^{-1}}(v) = \deg^-_R(v)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Salin seluruh titik tanpa mengubah posisinya. 2. Salin seluruh <em>loop</em> tanpa perubahan. 3. Gambar ulang setiap panah antartitik dengan posisi kepala dan ekor ditukar. 4. Cocokkan dengan $M_R^T$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika diagram $R$ memuat $1 \to 2$, $2 \to 3$, dan <em>loop</em> di $3$, maka diagram $R^{-1}$ memuat $2 \to 1$, $3 \to 2$, dan <em>loop</em> di $3$. <strong>Latihan:</strong> Jika pada graf $R$ titik $a$ memiliki $\deg^+(a)=0$ dan $\deg^-(a)=3$, bagaimana derajat titik $a$ pada graf $R^{-1}$? <strong>Kunci:</strong> Pada $R^{-1}$ nilainya bertukar: $\deg^+(a) = 3$ dan $\deg^-(a) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Latihan konversi visual diagram panah invers. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Memperkuat korespondensi grafis dan matriks transpos.</p>
  <h4>Kesalahan umum</h4><p>Menghapus <em>loop</em> saat membalik diagram panah.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa Isi Matriks Invers</h3></summary>
  <p><strong>Catatan:</strong> Audit silang antara matriks $M_R^T$ dan diagram $R^{-1}$ memastikan tidak ada salah arah pada salah satu representasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kecocokan antara daftar $R^{-1}$, diagram $R^{-1}$, dan matriks $M_R^T$.</p>
  <h4>Poin bahasan</h4><p>Cek tiga arah: $M_R^T$ vs $R^{-1}$ vs diagram panah; cek jumlah baris/kolom; cek sel cermin.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga representasi invers ($R^{-1}$, $M_R^T$, diagram balik) dinyatakan konsisten jika masing-masing memiliki himpunan pasangan terbalik yang identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung jumlah angka $1$ di $M_R^T$ dan bandingkan dengan jumlah panah di diagram $R^{-1}$. 2. Cocokkan $2$–$3$ pasangan acak antar-ketiga bentuk. 3. Pastikan semua indeks baris/kolom sesuai label.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $R=\{(a,b),(b,c)\}$ pada $\{a,b,c\}$: $R^{-1}=\{(b,a),(c,b)\}$, diagram balik $b\to a$ dan $c\to b$, dan $M_R^T$ punya $1$ hanya di sel $(2,1)$ dan $(3,2)$. Ketiganya cocok. <strong>Latihan:</strong> Jika pada $M_R^T$ sel $(3,1) = 1$, panah apa yang wajib ada pada diagram $R^{-1}$ dan pasangan apa di $R$ asli? <strong>Kunci:</strong> Pada diagram $R^{-1}$ ada panah $a_3 \to a_1$, dan pada $R$ asli ada pasangan $(a_1, a_3)$.</p>
  <h4>Batas Cakupan</h4><p>Audit manual konsistensi tiga representasi invers. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju perkalian matriks komposisi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara posisi sel di $M_R$ dan posisi sel di $M_R^T$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Komposisi Relasi dalam Matriks</h2></summary>
<p><strong>Catatan:</strong> Jika $R \subseteq A \times B$ disajikan oleh $M_R$ dan $S \subseteq B \times C$ disajikan oleh $M_S$, maka komposisi $S \circ R$ dapat dihitung secara otomatis dengan perkalian matriks Boolean $M_{S \circ R} = M_R \odot M_S$. Perhatikan urutan perkaliannya yang berkebalikan dari urutan penulisan komposisi fungsi.</p>
  <details>
  <summary><h3>A. Perkalian Matriks Logika (Boolean)</h3></summary>
  <p><strong>Catatan:</strong> Perkalian matriks Boolean meniru perkalian matriks biasa, tetapi mengganti tanda $+$ dengan OR ($\lor$) dan tanda $\times$ dengan AND ($\land$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan rumus entri $(M_R \odot M_S)_{ik} = \bigvee_j (m_{ij} \land s_{jk})$ serta menjaga urutan faktor $M_R \odot M_S$ untuk $S \circ R$.</p>
  <h4>Poin bahasan</h4><p>Syarat ukuran kompatibel ($m \times p$ dikali $p \times n$ menghasilkan $m \times n$); aturan $1 \lor 1 = 1$, $1 \lor 0 = 1$, $0 \lor 0 = 0$; aturan AND; urutan $M_{S \circ R} = M_R \odot M_S$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $R \subseteq A \times B$ (matriks $M_R$ ukuran $m \times p$) dan $S \subseteq B \times C$ (matriks $M_S$ ukuran $p \times n$), matriks komposisi $S \circ R$ diberikan oleh $M_{S \circ R} = M_R \odot M_S$ dengan entri $c_{ik} = \bigvee_{j=1}^p (r_{ij} \land s_{jk})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pastikan jumlah kolom $M_R$ sama dengan jumlah baris $M_S$ ($p$). 2. Ambil baris $i$ dari $M_R$ dan kolom $k$ dari $M_S$. 3. Pasangkan elemen demi elemen dengan AND ($\land$). 4. Gabungkan seluruh hasil dengan OR ($\lor$): bernilai $1$ bila ada minimal satu pasangan $(1,1)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Baris $[1, 0, 1]$ dikali Boolean dengan kolom $[0, 1, 1]^T$: $(1\land 0) \lor (0\land 1) \lor (1\land 1) = 0 \lor 0 \lor 1 = 1$. <strong>Latihan:</strong> Hitung hasil perkalian Boolean antara baris $[1, 1, 0]$ dan kolom $[1, 1, 1]^T$. <strong>Kunci:</strong> $(1\land 1) \lor (1\land 1) \lor (0\land 1) = 1 \lor 1 \lor 0 = 1$ (bukan $2$!).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perkalian Boolean untuk komposisi relasi; perkalian matriks bilangan real menjadi milik cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 Bab 12 (komposisi relasi) dan Bab 8 ($M_R^{[2]}$).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan menjadi $M_S \odot M_R$ ketika diminta menghitung $M_{S \circ R}$, sehingga dimensi atau hasilnya keliru.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Kecil Perkalian Boolean</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan satu contoh matriks $2 \times 2$ dan $3 \times 3$ secara menyeluruh membuktikan kecocokan antara jalur diagram panah dan perkalian matriks Boolean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh entri matriks hasil $M_R \odot M_S$ dan mencocokkannya dengan hasil komposisi $S \circ R$ dari daftar pasangan.</p>
  <h4>Poin bahasan</h4><p>Pengerjaan sel demi sel; pencocokan jalur $a_i \to b_j \to c_k$; pengamatan ketidakkomutatifan $M_R \odot M_S \ne M_S \odot M_R$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada perkalian matriks Boolean, urutan penulisan $M_{S \circ R} = M_R \odot M_S$ memastikan indeks baris $M_R$ berasal dari $A$ dan indeks kolom $M_S$ berakhir di $C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis $M_R$ di kiri dan $M_S$ di kanan. 2. Hitung tiap sel $(i,k)$ pada matriks hasil berukuran $m \times n$. 3. Baca balik matriks hasil ke daftar pasangan dan cocokkan dengan $S \circ R$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_R$ baris $[1,0]$, $[0,1]$ dan $M_S$ baris $[0,1]$, $[1,1]$: hasil $M_R \odot M_S$ adalah baris 1 $[0,1]$ dan baris 2 $[1,1]$. <strong>Latihan:</strong> Diberikan $M_R$ baris $[0,1]$, $[0,0]$ dan $M_S$ baris $[1,0]$, $[0,0]$. Tentukan $M_R \odot M_S$ dan $M_S \odot M_R$. <strong>Kunci:</strong> $M_R \odot M_S$ = baris 1 $[0,0]$, baris 2 $[0,0]$. $M_S \odot M_R$ = baris 1 $[0,1]$, baris 2 $[0,0]$. Terlihat jelas tidak komutatif.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada ukuran matriks kecil $2\times 2$ dan $3\times 3$. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Hammack (2018), Bab 11 (§11.1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan pemeriksaan pada Subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $1 \land 1$ dan $1 \land 1$ menjadi $2$ pada perkalian Boolean.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Hasil Perkalian Matriks</h3></summary>
  <p><strong>Catatan:</strong> Uji silang satu atau dua sel acak dengan melacak jalur $2$ langkah pada daftar pasangan/diagram mencegah kesalahan geser baris-kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi matriks $M_R \odot M_S$ melalui pengecekan dimensi, baris nol, kolom nol, dan jejak perantara.</p>
  <h4>Poin bahasan</h4><p>Jika baris $i$ dari $M_R$ nol semua, maka baris $i$ hasil pasti nol semua; jika kolom $k$ dari $M_S$ nol semua, maka kolom $k$ hasil pasti nol semua.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap sel $(i,k)$ bernilai $1$ pada $M_R \odot M_S$, wajib ada minimal satu indeks $j$ sehingga $r_{ij}=1$ dan $s_{jk}=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Cek dimensi hasil ($m \times n$). 2. Cek apakah baris nol di $M_R$ tetap nol di hasil dan kolom nol di $M_S$ tetap nol di hasil. 3. Uji acak $2$ sel bernilai $1$ dan $1$ sel bernilai $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika baris ke-$2$ dari $M_R$ adalah $[0,0,0]$, maka tanpa menghitung pun baris ke-$2$ dari $M_R \odot M_S$ dipastikan seluruhnya bernilai $0$. <strong>Latihan:</strong> Jika matriks hasil $M_R \odot M_S$ berukuran $2\times 3$, dan diketahui $M_R$ berukuran $2\times 4$, berapakah ukuran $M_S$ yang sah? <strong>Kunci:</strong> $M_S$ wajib berukuran $4 \times 3$.</p>
  <h4>Batas Cakupan</h4><p>Audit manual matriks komposisi Boolean. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan perkalian sebelum menyimpulkan sifat pada Subbab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dua matriks yang dimensi dalamnya tidak cocok ($m \times p$ dan $q \times n$ dengan $p \ne q$).</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan dari Komposisi Matriks</h3></summary>
  <p><strong>Catatan:</strong> Dalam bentuk matriks, tiga sifat penting komposisi terlihat sangat bersih: sifat asosiatif, aturan transpos hasil kali, dan uji transitif $M_R^{[2]} \le M_R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan sifat $(M_R \odot M_S)^T = M_S^T \odot M_R^T$ dan $M_R^{[2]} \le M_R$ dalam penarikan kesimpulan.</p>
  <h4>Poin bahasan</h4><p>Sifat transpos komposisi (membalik urutan, cocok dengan $(S \circ R)^{-1} = R^{-1} \circ S^{-1}$); sifat asosiatif; identitas $M_R \odot I_n = I_m \odot M_R = M_R$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk matriks relasi kompatibel $M_R$ dan $M_S$, berlaku $(M_R \odot M_S)^T = M_S^T \odot M_R^T$, yang mencerminkan aturan invers komposisi relasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi hubungan yang diuji (komposisi biasa, transpos komposisi, atau kuadrat Boolean). 2. Terapkan rumus yang tepat sambil menjaga urutan perkalian. 3. Tuliskan simpulan singkat yang merujuk hasil perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Karena $M_{S \circ R} = M_R \odot M_S$, maka $M_{(S \circ R)^{-1}} = (M_R \odot M_S)^T = M_S^T \odot M_R^T = M_{R^{-1} \circ S^{-1}}$. <strong>Latihan:</strong> Apa hasil dari $M_R \odot I_3$ untuk sebarang matriks relasi $M_R$ berukuran $3 \times 3$? <strong>Kunci:</strong> Tetap $M_R$ sendiri, karena $I_3$ adalah matriks identitas relasi kesamaan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesimpulan dasar komposisi matriks Boolean. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8, Bab 10, dan Bab 11 menjadi satu kerangka aljabar relasi matriks.</p>
  <h4>Kesalahan umum</h4><p>Menulis $(M_R \odot M_S)^T = M_R^T \odot M_S^T$ (lupa membalik urutan faktor saat mentranspos).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa Isi Matriks Komposisi</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan tabel kecil saksi perantara $j$ untuk tiap angka $1$ dalam $M_R \odot M_S$ memudahkan verifikasi ulang oleh pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencatat matriks komposisi beserta bukti indeks perantara untuk setiap entri bernilai $1$.</p>
  <h4>Poin bahasan</h4><p>Pasangan catatan $(i,k) \leftarrow j$; pengecekan kembali bahwa $r_{ij}=1$ dan $s_{jk}=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat $2$ perantara berbeda $j_1$ dan $j_2$ untuk sel $(i,k)$ yang sama, entri pada matriks Boolean tetap bernilai $1$ (bukan $2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tulis matriks $M_R \odot M_S$ akhir. 2. Di bawahnya, catat satu saksi perantara $j$ untuk setiap entri bernilai $1$. 3. Pastikan tidak ada entri bernilai $\gt 1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $M_R$ baris $[1,1],[0,0]$ dan $M_S$ baris $[1,0],[1,0]$: sel $(1,1)$ memiliki dua perantara ($j=1$ dan $j=2$), tetapi dalam matriks Boolean hasilnya tetap ditulis $1$. <strong>Latihan:</strong> Jika dalam perkalian matriks biasa entri $(1,2)$ bernilai $3$, berapakah nilai entri $(1,2)$ tersebut pada matriks Boolean $M_R \odot M_S$? <strong>Kunci:</strong> Bernilai $1$ (karena terdapat $3$ jalur perantara, yakni minimal satu jalur).</p>
  <h4>Batas Cakupan</h4><p>Pencatatan manual audit perkalian matriks Boolean. <strong>Sumber:</strong> Rosen (2019), Bab 9.3; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian aljabar matriks sebelum masuk ke representasi di komputer pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka $2$ atau $3$ sebagai entri matriks relasi hasil komposisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Representasi Relasi di Komputer</h2></summary>
<p><strong>Catatan:</strong> Di dunia komputasi nyata, konsep daftar pasangan dan matriks relasi muncul langsung dalam bentuk tabel basis data, daftar ketetanggaan (<em>adjacency list</em>), dan matriks ketetanggaan (<em>adjacency matrix</em>). Bab ini menghubungkan teori buku ini dengan praktik penyimpanan data sehari-hari secara ringkas.</p>
  <details>
  <summary><h3>A. Tabel Basis Data</h3></summary>
  <p><strong>Catatan:</strong> Tabel dua kolom dalam basis data atau lembar kerja elektronik pada hakikatnya adalah implementasi langsung dari daftar pasangan berurutan $R \subseteq A \times B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan baris tabel basis data ke pasangan $(a,b) \in R$ dan mengenali pentingnya menghindari baris duplikat.</p>
  <h4>Poin bahasan</h4><p>Kolom pertama sebagai kunci/asal $A$, kolom kedua sebagai tujuan $B$; tiap baris adalah satu pasangan $(a,b)$; aturan <em>primary key</em> gabungan mencegah duplikasi pasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah tabel relasional dua kolom tanpa baris ganda menyimpan relasi biner $R$ dengan memori sebanding dengan $|R|$ (bukan $|A|\cdot |B|$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi kolom entitas asal ($A$) dan tujuan ($B$). 2. Anggap tiap baris sebagai satu pasangan $(a,b) \in R$. 3. Pastikan tidak ada dua baris identik agar konsisten dengan definisi himpunan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tabel 'Mengambil_Matkul' berisi baris `(Ani, Matematika)`, `(Ani, Fisika)`, `(Budi, Matematika)` merepresentasikan tepat $3$ pasangan relasi $R$ tanpa membuang ruang untuk kombinasi yang tidak diambil. <strong>Latihan:</strong> Jika terdapat $1.000$ siswa dan $50$ mata kuliah, dan rata-rata siswa mengambil $5$ mata kuliah ($|R|=5.000$), manakah yang lebih hemat memori: tabel daftar pasangan atau matriks $1.000 \times 50$? <strong>Kunci:</strong> Tabel daftar pasangan ($5.000$ baris) jauh lebih hemat dibanding matriks penuh ($50.000$ sel, di mana $45.000$ sel berisi $0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengaitkan konsep tabel secara konseptual; bahasa SQL dan desain skema lanjut berada di cabang Ilmu Komputer. <strong>Sumber:</strong> Rosen (2019), Bab 9.2; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan daftar pasangan Bab 1 Subbab A dengan aplikasi komputasi modern.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan baris kembar di dalam tabel relasi sehingga hitungan jumlah pasangan menjadi lebih besar dari $|R|$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Dua Tabel</h3></summary>
  <p><strong>Catatan:</strong> Dua tabel yang memiliki kolom penghubung yang sama (mis. Tabel Siswa–Klub dan Tabel Klub–Pembina) secara alami memungkinkan operasi komposisi relasi (<em>join</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan penggabungan sederhana (<em>join</em>) dua tabel kecil untuk memperoleh hasil komposisi $S \circ R$.</p>
  <h4>Poin bahasan</h4><p>Kolom bersama $B$ sebagai perantara; mencocokkan nilai kolom kedua Tabel 1 dengan kolom pertama Tabel 2; membuang kolom perantara bila diminta hasil akhir $(a,c)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi <em>join</em> pada dua tabel relasi $R(A,B)$ dan $S(B,C)$ diikuti proyeksi ke $(A,C)$ menghasilkan persis relasi komposisi $S \circ R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil satu baris $(a,b)$ dari Tabel 1. 2. Cari seluruh baris $(b,c)$ di Tabel 2 dengan nilai $b$ yang sama. 3. Tulis pasangan hasil $(a,c)$. 4. Hapus duplikat baris hasil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tabel 1 (Siswa, Klub): `(Ani, Robotik)`, `(Budi, Musik)`. Tabel 2 (Klub, Ruang): `(Robotik, Lab A)`, `(Musik, Aula)`. Hasil komposisi (Siswa, Ruang): `(Ani, Lab A)`, `(Budi, Aula)`. <strong>Latihan:</strong> Jika Tabel 1 berisi `(Dina, Sains)`, `(Eko, Sains)` dan Tabel 2 berisi `(Sains, Ruang 2)`, tuliskan hasil komposisi `(Siswa, Ruang)`. <strong>Kunci:</strong> `(Dina, Ruang 2)` dan `(Eko, Ruang 2)`.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas operasi penggabungan konseptual dua tabel kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komposisi matriks Bab 11 ke dunia basis data nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus duplikat hasil saat seorang siswa terhubung ke satu ruang lewat dua klub berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa Hasil Penyimpanan Tabel</h3></summary>
  <p><strong>Catatan:</strong> Pada penyimpanan komputer, dua risiko utama adalah baris ganda dan nilai asing di luar himpunan $A$ atau $B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit konsistensi data tabel relasi dua kolom terhadap aturan himpunan $A$ dan $B$.</p>
  <h4>Poin bahasan</h4><p>Deteksi duplikat baris; deteksi nilai kosong/null; deteksi referensi di luar semesta (integritas referensial dasar).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel dua kolom merepresentasikan relasi sah $R \subseteq A \times B$ bila setiap nilai kolom 1 ada di $A$, setiap nilai kolom 2 ada di $B$, tidak ada sel kosong, dan tidak ada baris duplikat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Pindai duplikat baris identik. 2. Pastikan setiap entri kolom 1 terdaftar di $A$ dan kolom 2 terdaftar di $B$. 3. Hitung jumlah baris bersih dan cocokkan dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada tabel jadwal dengan daftar ruang sah `Lab A, Aula`, baris `(Ani, Ruang Z)` melanggar keanggotaan $B$ sehingga data tidak valid. <strong>Latihan:</strong> Tabel relasi untuk $A=\{1,2\}, B=\{a,b\}$ berisi baris `(1,a)`, `(2,b)`, dan `(1,a)`. Berapakah $|R|$ yang sebenarnya setelah dibersihkan? <strong>Kunci:</strong> $|R| = 2$ (baris duplikat `(1,a)` harus digabung menjadi satu elemen).</p>
  <h4>Batas Cakupan</h4><p>Audit konseptual data tabel kecil. <strong>Sumber:</strong> Rosen (2019), Bab 9.2; Epp (2020), Bab 8 (§8.1).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemeriksaan kualitas data pada Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah baris mentah tabel langsung sebagai $|R|$ tanpa memeriksa duplikasi.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Kegunaan Representasi Komputer</h3></summary>
  <p><strong>Catatan:</strong> Matriks ketetanggaan unggul untuk pengecekan cepat $(a_i, a_j) \in R$ dalam satu langkah, sedangkan tabel/daftar unggul untuk menghemat ruang pada data jarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kelebihan matriks $0$-$1$ vs tabel daftar pasangan dari sisi kecepatan cek dan kebutuhan ruang memori.</p>
  <h4>Poin bahasan</h4><p>Biaya ruang matriks $n^2$ vs daftar $|R|$; kecepatan cek keanggotaan langsung $O(1)$ pada matriks vs pencarian pada daftar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memeriksa apakah $(a_i, a_j) \in R$, matriks langsung mengakses sel $m_{ij}$ dalam waktu tetap, sedangkan daftar pasangan harus menelusuri elemen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tanyakan apakah relasi jarang ($|R| \ll n^2$) atau padat. 2. Tanyakan apakah operasi utama adalah cek keanggotaan cepat atau iterasi seluruh pasangan. 3. Pilih struktur yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada jaringan pertemanan $1.000.000$ pengguna, matriks $10^6 \times 10^6$ membutuhkan $10^{12}$ sel sehingga tidak realistis; tabel daftar pasangan/ketetanggaan jauh lebih praktis. <strong>Latihan:</strong> Untuk graf kecil lengkap berisi $5$ simpul ($|R|=25$), mengapa matriks $5\times 5$ sangat nyaman dipakai di komputer? <strong>Kunci:</strong> Karena ukurannya sangat kecil ($25$ sel) dan pengecekan ada-tidaknya koneksi antar-simpul dapat dilakukan seketika tanpa pencarian daftar.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan intuitif tanpa analisis kompleksitas algoritma asimtotik lanjut. <strong>Sumber:</strong> Rosen (2019), Bab 9.2–9.3, Bab 10.3.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar perbandingan tiga representasi pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira matriks selalu lebih cepat dan lebih hemat untuk segala ukuran data.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Hasil Bacaan Data Tabel</h3></summary>
  <p><strong>Catatan:</strong> Saat memindahkan data dari tabel komputer ke analisis matematis, pembaca perlu mencatat skema kolom, daftar unik $A$ dan $B$, serta hasil konversi ke matriks atau diagram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan dokumentasi dari tabel dua kolom menjadi $(A, B, R, |R|)$.</p>
  <h4>Poin bahasan</h4><p>Header skema tabel; daftar nilai unik kolom kiri/kanan; jumlah baris unik setelah dedup.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi tabel yang baik selalu memisahkan 'banyak baris mentah' dari 'banyak pasangan unik $|R|$'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat nama kolom 1 ($A$) dan kolom 2 ($B$). 2. Daftar nilai unik untuk $A$ dan $B$. 3. Hitung baris unik sebagai $|R|$. 4. Nyatakan apakah relasi berada pada satu himpunan atau dua himpunan berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari tabel (Pengirim, Penerima) berisi `(A,B),(B,C),(A,B)`: baris mentah $=3$, baris unik $|R|=2$, $A=\{A,B\}$, $B=\{B,C\}$. <strong>Latihan:</strong> Dari tabel (Guru, Kelas) berisi `(Bu Rina, 7A)`, `(Pak Budi, 7B)`, `(Bu Rina, 7B)`, tentukan daftar unik $A$, $B$, dan $|R|$. <strong>Kunci:</strong> $A = \{\text{Bu Rina}, \text{Pak Budi}\}$, $B = \{7A, 7B\}$, dan $|R| = 3$.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan ringkas data tabel sederhana. <strong>Sumber:</strong> Rosen (2019), Bab 9.2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk kajian kasus jadwal pelajaran (Guru–Kelas) pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah baris tabel mentah dengan $|A|$ atau $|B|$.</p>
  </details>
</details>


<details>
<summary><h2>Bab 13: Kesalahan Umum Representasi</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi dan memperbaiki kekeliruan tersering saat menyusun maupun membaca matriks relasi dan diagram panah.</p>
  <details>
  <summary><h3>A. Urutan anggota tak konsisten</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi pengindeksan baris dan kolom pada matriks relasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali dampak perubahan urutan anggota himpunan terhadap entri matriks relasi dan menjaga indeks tetap konsisten.</p>
  <h4>Poin bahasan</h4><p>Perbedaan matriks akibat permutasi baris/kolom; aturan pengurutan baku (menaik atau leksikografis); perbandingan dua matriks dari relasi yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A = \{a_1, a_2, \dots, a_m\}$ diurutkan ulang oleh permutasi $\pi$, entri $(i,j)$ matriks baru $M'_R$ mewakili pasangan $(a_{\pi(i)}, a_{\pi(j)})$ yang belum tentu sama dengan posisi $(i,j)$ semula.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan satu urutan baku untuk $A$ (dan $B$ jika $R \subseteq A \times B$). 2) Tulis label elemen di tepi kiri baris dan di atas kolom. 3) Sebelum membandingkan dua matriks relasi, pastikan label baris dan kolomnya identik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $A = \{1,2\}$ dengan $R = \{(1,2)\}$, urutan $(1,2)$ memberi baris $[0,1],[0,0]$, sedangkan urutan $(2,1)$ memberi baris $[0,0],[1,0]$. <strong>Latihan:</strong> Jika $A = \{a,b,c\}$ dan $R = \{(a,b),(b,c)\}$, tulis baris pertama $M_R$ untuk urutan $(a,b,c)$ dan urutan $(c,b,a)$. <strong>Kunci:</strong> Pada urutan $(a,b,c)$: baris $a$ adalah $[0,1,0]$. Pada urutan $(c,b,a)$: baris $c$ adalah $[0,0,0]$ (urutan label berubah, bukan relasinya).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada identifikasi dan perbaikan kesalahan representasi relasi (urutan anggota, pembacaan baris-kolom, dan arah panah); sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan Bab 5 (Menyusun Matriks dari Pasangan) dan Bab 16 (Membandingkan tiga representasi).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua matriks berbeda selalu mewakili dua relasi berbeda padahal hanya urutan labelnya yang tertukar.</p>
  </details>
  <details>
  <summary><h3>B. Salah membaca baris kolom</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembalikan makna indeks $(i,j)$ sebagai (kolom, baris) alih-alih (baris, kolom).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membaca entri $m_{ij} = 1$ secara tepat sebagai $(a_i, b_j) \in R$ tanpa menukar peran baris dan kolom.</p>
  <h4>Poin bahasan</h4><p>Konvensi $(baris, kolom)$ untuk pasangan $(asal, tujuan)$; gejala kesalahan saat matriks tidak simetris; hubungannya dengan transpos $M_R^T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam matriks relasi $M_R = [m_{ij}]$, indeks pertama $i$ selalu menunjuk baris (elemen asal $a_i$) dan indeks kedua $j$ selalu menunjuk kolom (elemen tujuan $b_j$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca label baris di sisi kiri sebagai elemen pertama pasangan. 2) Baca label kolom di atas sebagai elemen kedua pasangan. 3) Verifikasi setiap entri $1$ dengan menulis ulang himpunan pasangan $(a_i, b_j)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_R$ dengan baris $1:[0,1]$ dan baris $2:[0,0]$ pada $\{1,2\}$, entri $m_{12}=1$ berarti $(1,2)\in R$, bukan $(2,1)\in R$. <strong>Latihan:</strong> Pada $A=\{1,2,3\}$ dengan $m_{23}=1$ dan semua entri lain $0$, tentukan pasangan berurutan di $R$ dan di $R^{-1}$. <strong>Kunci:</strong> $R=\{(2,3)\}$ karena baris $2$ kolom $3$ bernilai $1$; $R^{-1}=\{(3,2)\}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada identifikasi dan perbaikan kesalahan representasi relasi (urutan anggota, pembacaan baris-kolom, dan arah panah); sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 4 (Matriks Relasi) dan Bab 10 (Relasi Invers dalam Matriks).</p>
  <h4>Kesalahan umum</h4><p>Membaca koordinat matriks seperti titik Kartesius $(x,y)$ sehingga arah pasangan terbalik menjadi $(b_j, a_i)$.</p>
  </details>
  <details>
  <summary><h3>C. Panah terbalik</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi dan mengoreksi kesalahan arah panah pada diagram panah maupun digraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan setiap anak panah berawal dari elemen pertama dan berakhir di elemen kedua pasangan berurutan.</p>
  <h4>Poin bahasan</h4><p>Arah panah untuk $(a,b)\in R$; perbedaan visual antara $(a,b)$ dan $(b,a)$; dampak pembalikan panah pada relasi asimetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan berurutan $(a,b)\in R$ digambarkan oleh panah berarah dari simpul $a$ (ekor) menuju simpul $b$ (ujung kepala panah), ditulis $a \to b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek satu per satu pasangan $(a,b)$: letakkan pensil di $a$, tarik garis ke $b$, beri kepala panah di $b$. 2) Untuk relasi antar dua himpunan $A$ ke $B$, pastikan kepala panah selalu berada di kolom $B$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pasangan $(\text{Adi}, \text{MTK})$ pada relasi 'mengambil mata kuliah' harus berpanah $\text{Adi} \to \text{MTK}$, bukan $\text{MTK} \to \text{Adi}$. <strong>Latihan:</strong> Tentukan apakah panah $4 \to 2$ tepat untuk relasi 'membagi' ($a \mid b$) pada $\{2,4\}$. <strong>Kunci:</strong> Tidak tepat; $2 \mid 4$ sehingga pasangan yang benar adalah $(2,4)$ dan panahnya $2 \to 4$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada identifikasi dan perbaikan kesalahan representasi relasi (urutan anggota, pembacaan baris-kolom, dan arah panah); sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 2 (Diagram Panah) dan Bab 10 (Relasi Invers dalam Matriks).</p>
  <h4>Kesalahan umum</h4><p>Menukar arah panah karena membaca kalimat 'b habis dibagi a' seolah-olah panah harus dimulai dari $b$.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Langkah sistematis mengaudit dan memperbaiki representasi relasi yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerapkan prosedur pemeriksaan silang untuk menemukan dan memperbaiki ketidakkonsistenan antara daftar pasangan, matriks, dan diagram panah.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa 4 tahap; mencocokkan kardinalitas $|R|$, jumlah angka $1$, dan jumlah panah; menguji pasangan kunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga representasi sah untuk relasi $R$ yang sama harus memenuhi invarian jumlah: $|R| = \sum_{i,j} m_{ij} = \text{jumlah panah berarah}$ (dengan tiap <em>loop</em> dihitung satu panah).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $|R|$, total entri $1$, dan total panah. 2) Jika tidak sama, cari pasangan hilang atau ganda. 3) Verifikasi label urutan baris-kolom. 4) Telusuri minimal semua pasangan asimetris untuk memastikan arah tidak terbalik.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $R$ punya $5$ pasangan, matriks memuat $5$ angka $1$, tetapi diagram hanya $4$ panah, berarti ada $1$ panah (sering kali <em>loop</em>) yang terlewat. <strong>Latihan:</strong> Daftar $R=\{(1,1),(1,2),(2,3)\}$ digambar dengan $2$ panah ($1\to 2, 2\to 3$) dan matriks berisi $3$ angka $1$. Apa yang salah dan bagaimana perbaikannya? <strong>Kunci:</strong> <em>Loop</em> $1 \to 1$ belum digambar pada diagram panah. Tambahkan panah melingkar dari simpul $1$ kembali ke $1$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada identifikasi dan perbaikan kesalahan representasi relasi (urutan anggota, pembacaan baris-kolom, dan arah panah); sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 13A–C ke Bab 14–15 (Latihan) dan Bab 16 (Perbandingan).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek total angka $1$ tanpa memeriksa apakah posisi $(i,j)$ dan arah panahnya benar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menggambar diagram panah</h3></summary>
  <p><strong>Catatan:</strong> Latihan terarah menggambar diagram panah tanpa kesalahan arah maupun kehilangan <em>loop</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggambar diagram panah yang rapi dan akurat untuk relasi pada satu himpunan maupun dua himpunan.</p>
  <h4>Poin bahasan</h4><p>Menggambar simpul dengan jarak proporsional; membedakan panah bolak-balik dan <em>loop</em>; memeriksa ulang setiap pasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram panah relasi $R$ pada $A$ terdiri atas himpunan simpul $A$ dan himpunan busur berarah $\{(a,b) \mid (a,b)\in R\}$, dengan <em>loop</em> di $a$ apabila $(a,a)\in R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot seluruh anggota $A$ sebagai simpul berlabel jelas. 2) Gambar seluruh <em>loop</em> terlebih dahulu. 3) Gambar panah antar simpul berbeda dengan lengkungan terpisah jika dua arah. 4) Beri tanda centang pada setiap pasangan di daftar $R$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $R=\{(1,1),(1,2),(2,1)\}$ pada $\{1,2\}$: gambar <em>loop</em> di $1$, panah melengkung atas $1\to 2$, dan panah melengkung bawah $2\to 1$. <strong>Latihan:</strong> Susun daftar panah (termasuk <em>loop</em>) untuk $R=\{(a,b)\in \{1,2,3\}^2 \mid a \le b\}$ dan hitung jumlah panah totalnya. <strong>Kunci:</strong> <em>Loop</em>: $1\to 1, 2\to 2, 3\to 3$ (3 buah). Panah berbeda: $1\to 2, 1\to 3, 2\to 3$ (3 buah). Total $6$ panah.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada identifikasi dan perbaikan kesalahan representasi relasi (urutan anggota, pembacaan baris-kolom, dan arah panah); sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Hammack (2018), <em>Book of Proof</em> (ed. ke-3.2), Bab 11 §11.1.</p>
  <h4>Keterkaitan</h4><p>Penguatan praktis untuk Bab 2 (Diagram Panah) dan Bab 14 (Latihan diagram panah).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan dua panah berlawanan $a\to b$ dan $b\to a$ menjadi garis tanpa kepala panah ganda yang ambigu.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi matriks</h3></summary>
  <p><strong>Catatan:</strong> Audit entri demi entri matriks relasi terhadap daftar pasangan maupun aturan predikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi entri $0$ atau $1$ yang salah tempat di dalam matriks relasi $M_R$.</p>
  <h4>Poin bahasan</h4><p>Pengecekan baris per baris; verifikasi diagonal utama; pencocokan entri $m_{ij}$ terhadap definisi relasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks $M_R = [m_{ij}]$ sah jika dan hanya jika untuk setiap pasangan $(i,j)$, berlaku $m_{ij}=1 \iff (a_i, b_j) \in R$ dan $m_{ij}=0 \iff (a_i, b_j) \notin R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa ukuran matriks ($|A|\times |B|$). 2) Uji setiap sel diagonal $(i,i)$ apakah $(a_i,a_i)\in R$. 3) Baca setiap sel bernilai $1$ dan pastikan memenuhi aturan $R$. 4) Pastikan jumlah total angka $1$ sama dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $R=\{(x,y)\in\{1,2,3\}^2 \mid x \lt y\}$, diagonal harus seluruhnya $0$, segitiga atas seluruhnya $1$ ($m_{12}=m_{13}=m_{23}=1$), dan segitiga bawah $0$. <strong>Latihan:</strong> Suatu matriks relasi untuk $x \lt y$ pada $\{1,2,3\}$ memiliki baris $1:[1,1,1]$, baris $2:[0,0,1]$, baris $3:[0,0,0]$. Entri mana yang salah? <strong>Kunci:</strong> Entri $m_{11}=1$ salah karena $1 \lt 1$ bernilai salah; seharusnya $m_{11}=0$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada identifikasi dan perbaikan kesalahan representasi relasi (urutan anggota, pembacaan baris-kolom, dan arah panah); sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 4 (Matriks Relasi) dan Bab 15 (Latihan matriks relasi).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan matriks berisi angka selain $0$ dan $1$ (misalnya $2$) atau mengosongkan sel yang seharusnya bernilai $0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Diagram Panah</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertingkat untuk menyusun, membaca, dan menganalisis sifat relasi melalui diagram panah.</p>
  <details>
  <summary><h3>A. Soal relasi kecil</h3></summary>
  <p><strong>Catatan:</strong> Latihan dasar menerjemahkan relasi beranggota sedikit ke dalam diagram panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun diagram panah yang tepat dari himpunan pasangan kecil maupun aturan kalimat sederhana.</p>
  <h4>Poin bahasan</h4><p>Relasi pada 2–4 elemen; relasi antara dua himpunan berbeda; verifikasi pasangan keluar dan masuk tiap simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk relasi $R \subseteq A \times B$ dengan $|A|, |B| \le 4$, diagram panah dua kolom menampilkan simpul $A$ di kiri, simpul $B$ di kanan, dan satu panah $a \to b$ untuk tiap $(a,b)\in R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan apakah domain dan kodomain sama atau berbeda. 2) Pilih diagram satu himpunan (untuk $A \times A$) atau dua kolom (untuk $A \times B$). 3) Gambar semua panah sesuai daftar pasangan. 4) Cocokkan jumlah panah dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{p,q\}$, $B=\{1,2,3\}$, $R=\{(p,1),(p,3),(q,2)\}$: gambar panah $p\to 1$, $p\to 3$, dan $q\to 2$ (total $3$ panah). <strong>Latihan:</strong> Diberikan $A=\{1,2,3\}$ dan $R=\{(1,2),(2,3),(3,1)\}$. Tentukan jumlah panah keluar dan panah masuk setiap simpul. <strong>Kunci:</strong> Setiap simpul ($1, 2, 3$) memiliki tepat $1$ panah keluar dan $1$ panah masuk; total ada $3$ panah membentuk siklus.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan, pembacaan, dan verifikasi sifat relasi melalui diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep Bab 2 (Diagram Panah) dan Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Menggambar simpul duplikat atau meletakkan panah dari kolom kanan ke kiri pada diagram $A \to B$.</p>
  </details>
  <details>
  <summary><h3>B. Soal sifat</h3></summary>
  <p><strong>Catatan:</strong> Menguji sifat refleksif, simetris, antisimetris, dan transitif secara visual dari diagram panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengidentifikasi ada tidaknya sifat dasar relasi hanya dengan mengamati pola panah pada diagram.</p>
  <h4>Poin bahasan</h4><p>Ciri visual refleksif (semua simpul ber-<em>loop</em>); simetris (tiap panah berpasangan dua arah); antisimetris (tidak ada dua arah antar simpul berbeda); transitif (jalan dua langkah memiliki jalan pintas).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada digraf relasi $R$ di $A$: refleksif $\iff$ tiap simpul punya <em>loop</em>; simetris $\iff$ tiap panah $a\to b$ ($a\ne b$) disertai $b\to a$; antisimetris $\iff$ tak ada pasangan panah $a\to b$ dan $b\to a$ dengan $a\ne b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa <em>loop</em> di semua simpul untuk refleksif. 2) Periksa pasangan dua arah untuk simetris dan antisimetris. 3) Untuk transitif, telusuri setiap rantai $a\to b\to c$ dan pastikan ada panah langsung $a\to c$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Diagram pada $\{1,2\}$ dengan <em>loop</em> di $1$, <em>loop</em> di $2$, serta panah $1\to 2$ bersifat refleksif, tidak simetris, antisimetris, dan transitif. <strong>Latihan:</strong> Diagram pada $\{a,b,c\}$ memuat <em>loop</em> di semua simpul serta panah $a\to b$ dan $b\to c$ tanpa $a\to c$. Tentukan keempat sifat utamanya. <strong>Kunci:</strong> Refleksif (ya, semua ber-<em>loop</em>), simetris (tidak), antisimetris (ya, tak ada dua arah), transitif (tidak, karena $a\to b\to c$ tanpa $a\to c$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan, pembacaan, dan verifikasi sifat relasi melalui diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 (Sifat relasi) dengan Bab 9 (Diagram Panah dan Sifat).</p>
  <h4>Kesalahan umum</h4><p>Mengira ketiadaan panah antar simpul berbeda menggagalkan sifat simetris atau transitif.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan terpadu yang memadukan pembacaan diagram panah, penulisan daftar pasangan, dan operasi invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyelesaikan soal gabungan yang menuntut konversi diagram panah ke daftar pasangan, komposisi sederhana, dan invers.</p>
  <h4>Poin bahasan</h4><p>Mengekstrak daftar $R$ dari deskripsi panah; menentukan $R^{-1}$ dengan membalik panah; menemukan pasangan yang harus ditambah agar memenuhi suatu sifat.</p>
  <h4>Definisi &amp; notasi</h4><p>Invers $R^{-1}$ diperoleh dengan membalik arah setiap panah $a\to b$ menjadi $b\to a$; <em>loop</em> $a\to a$ tetap tidak berubah.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar seluruh panah diagram awal sebagai pasangan $(a,b)$. 2) Untuk $R^{-1}$, tukar posisi menjadi $(b,a)$. 3) Untuk melengkapi suatu sifat, tambahkan panah minimum yang disyaratkan definisi sifat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $R$ punya panah $1\to 2, 2\to 3$, maka $R^{-1}$ punya $2\to 1, 3\to 2$, dan melengkapi sifat transitif memerlukan tambahan panah $1\to 3$. <strong>Latihan:</strong> Dari $R=\{(1,1),(1,2),(2,3)\}$ pada $\{1,2,3\}$, sebutkan panah minimum yang perlu ditambahkan agar $R$ refleksif sekaligus transitif. <strong>Kunci:</strong> Untuk refleksif: tambah $2\to 2$ dan $3\to 3$. Untuk transitif: tambah $1\to 3$ (karena $1\to 2\to 3$). Total $3$ panah tambahan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan, pembacaan, dan verifikasi sifat relasi melalui diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Hammack (2018), <em>Book of Proof</em> (ed. ke-3.2), Bab 11 §11.1.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5–10 ke dalam latihan menyeluruh sebelum Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan panah $3\to 1$ saat diminta melengkapi sifat transitif padahal yang diperlukan adalah $1\to 3$.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan langkah demi langkah beserta alasan formal setiap jawaban diagram panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengevaluasi langkah kerja sendiri dengan membandingkannya terhadap pembahasan terstruktur.</p>
  <h4>Poin bahasan</h4><p>Struktur jawaban ideal: daftar pasangan $\to$ sketsa panah $\to$ uji sifat; teknik memberi contoh penyangkal dari diagram.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk membantah suatu sifat pada diagram, cukup tunjukkan satu contoh penyangkal visual: satu simpul tanpa <em>loop</em> (bukan refleksif), satu panah searah tanpa balik (bukan simetris), satu pasang dua arah (bukan antisimetris), atau satu rantai $a\to b\to c$ tanpa pintas $a\to c$ (bukan transitif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis kembali himpunan dasar dan relasi. 2) Cek kecocokan jumlah panah. 3) Untuk setiap sifat yang ditolak, tuliskan pasangan penyangkal eksplisitnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Saat menolak sifat transitif pada $R=\{(a,b),(b,c)\}$, pembahasan menulis: $(a,b)\in R$ dan $(b,c)\in R$ tetapi $(a,c)\notin R$. <strong>Latihan:</strong> Berikan contoh penyangkal tunggal yang membuktikan relasi $R=\{(1,2),(2,1),(1,1)\}$ pada $\{1,2\}$ tidak antisimetris dan tidak transitif. <strong>Kunci:</strong> Tidak antisimetris: ada $(1,2)$ dan $(2,1)$ dengan $1\ne 2$. Tidak transitif: ada $(2,1)$ dan $(1,2)$ tetapi $(2,2)\notin R$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan, pembacaan, dan verifikasi sifat relasi melalui diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Mendukung refleksi mandiri setelah Bab 14A–C.</p>
  <h4>Kesalahan umum</h4><p>Menjawab 'tidak transitif' tanpa menyebut pasangan berurutan penyangkalnya secara spesifik.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi matriks</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi silang diagram panah dengan matriks relasi untuk memastikan konsistensi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengubah diagram panah hasil latihan menjadi matriks relasi $M_R$ dan memeriksa keakuratannya.</p>
  <h4>Poin bahasan</h4><p>Pemetaan panah $a_i \to a_j$ ke sel $m_{ij}=1$; perbandingan jumlah angka $1$ per baris dengan jumlah panah keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada representasi yang konsisten, jumlah angka $1$ pada baris $i$ sama dengan jumlah panah keluar dari simpul $a_i$, dan jumlah angka $1$ pada kolom $j$ sama dengan jumlah panah masuk ke simpul $a_j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung panah keluar (derajat keluar) tiap simpul pada diagram. 2) Hitung jumlah angka $1$ tiap baris di $M_R$. 3) Lakukan hal sama untuk panah masuk dan jumlah angka $1$ tiap kolom. 4) Cocokkan posisi <em>loop</em> dengan diagonal utama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika simpul $1$ memiliki <em>loop</em> $1\to 1$ dan panah $1\to 2$, maka baris $1$ matriks harus memiliki jumlah $2$ (yaitu $[1,1,0]$ pada $\{1,2,3\}$). <strong>Latihan:</strong> Pada diagram $R$ di $\{1,2,3\}$, simpul $2$ memiliki $0$ panah keluar dan $2$ panah masuk. Berapa jumlah angka $1$ pada baris $2$ dan kolom $2$ di $M_R$? <strong>Kunci:</strong> Baris $2$ memuat $0$ angka $1$; kolom $2$ memuat $2$ angka $1$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan, pembacaan, dan verifikasi sifat relasi melalui diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14 (Diagram panah) langsung ke Bab 15 (Matriks relasi).</p>
  <h4>Kesalahan umum</h4><p>Menukar antara jumlah baris dengan panah masuk dan jumlah kolom dengan panah keluar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Matriks Relasi</h2></summary>
<p><strong>Catatan:</strong> Latihan berjenjang menyusun matriks relasi, menguji sifat, menghitung transpos, serta mencatat hasil bacaan.</p>
  <details>
  <summary><h3>A. Soal menyusun</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyusun matriks biner $M_R$ dari himpunan pasangan maupun predikat matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengonstruksi matriks relasi berukuran $m \times n$ secara tepat sesuai urutan anggota yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Menentukan dimensi matriks; mengisi $1$ dan $0$ sesuai aturan; menjaga konsistensi label baris dan kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $|A|=m$ dan $|B|=n$, maka $M_R$ berukuran $m \times n$ dengan $m_{ij}=1$ apabila $(a_i,b_j)\in R$ dan $m_{ij}=0$ selainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis label baris ($A$) dan label kolom ($B$). 2) Untuk tiap pasangan $(a_i,b_j)$ di $R$, isi $1$ pada perpotongan baris $i$ dan kolom $j$. 3) Isi seluruh sel tersisa dengan $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $A=\{1,2\}$, $B=\{2,4,6\}$, $R=\{(a,b)\mid b = 2a\}$: baris $1$ adalah $[1,0,0]$ dan baris $2$ adalah $[0,1,0]$. <strong>Latihan:</strong> Susun matriks relasi $M_R$ untuk $A=\{1,2,3\}$ dan $R=\{(x,y)\mid x+y = 4\}$ dengan urutan $(1,2,3)$. <strong>Kunci:</strong> Baris $1$: $[0,0,1]$; baris $2$: $[0,1,0]$; baris $3$: $[1,0,0]$ (diagonal anti-utama berisi $1$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan matriks relasi biner, pengujian sifat, dan perhitungan transpos untuk invers; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung dari Bab 3 (Indeks baris-kolom) dan Bab 4 (Matriks Relasi).</p>
  <h4>Kesalahan umum</h4><p>Salah menentukan dimensi matriks saat $|A| \ne |B|$, misalnya menukar $m \times n$ menjadi $n \times m$.</p>
  </details>
  <details>
  <summary><h3>B. Soal memeriksa sifat</h3></summary>
  <p><strong>Catatan:</strong> Menguji sifat refleksif, simetris, antisimetris, dan transitif langsung melalui pola entri matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan sifat relasi dari matriks biner $M_R$ menggunakan aturan diagonal, simetri, dan perkalian Boolean.</p>
  <h4>Poin bahasan</h4><p>Uji refleksif ($m_{ii}=1$ semua $i$); uji simetris ($M_R = M_R^T$); uji antisimetris (tidak ada $m_{ij}=m_{ji}=1$ untuk $i \ne j$); uji transitif ($M_R \odot M_R \le M_R$).</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi $R$ pada $A$ bersifat refleksif $\iff \forall i, m_{ii}=1$; simetris $\iff M_R = M_R^T$; antisimetris $\iff \forall i\ne j, m_{ij}\land m_{ji}=0$; transitif $\iff M_R \odot M_R \le M_R$ (setiap $1$ di $M_R^{[2]}$ juga bernilai $1$ di $M_R$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek diagonal utama untuk refleksif. 2) Bandingkan $m_{ij}$ dengan $m_{ji}$ ($i\lt j$) untuk simetris dan antisimetris. 3) Hitung $M_R \odot M_R$ dan bandingkan posisi angka $1$ terhadap $M_R$ untuk transitif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Matriks identitas $I_3$ memenuhi keempat sifat sekaligus: refleksif, simetris, antisimetris, dan transitif. <strong>Latihan:</strong> Diketahui $M_R$ pada $\{1,2,3\}$: baris $1:[1,1,0]$, baris $2:[1,1,0]$, baris $3:[0,0,1]$. Uji keempat sifat utamanya. <strong>Kunci:</strong> Refleksif (ya, diagonal $[1,1,1]$), simetris (ya, $M_R=M_R^T$), antisimetris (tidak, $m_{12}=m_{21}=1$), transitif (ya, $M_R\odot M_R = M_R$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan matriks relasi biner, pengujian sifat, dan perhitungan transpos untuk invers; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 6–8 (Matriks Relasi Refleksif, Simetris, dan Transitif) dan Buku 26.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penjumlahan biasa alih-alih operasi Boolean $\lor$ saat menghitung kuadrat matriks relasi $M_R \odot M_R$.</p>
  </details>
  <details>
  <summary><h3>C. Soal transpos</h3></summary>
  <p><strong>Catatan:</strong> Latihan menghitung transpos matriks $M_R^T$ dan memaknainya sebagai relasi invers $R^{-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun transpos matriks relasi persegi maupun persegi panjang dan menuliskan relasi inversnya.</p>
  <h4>Poin bahasan</h4><p>Menukar baris menjadi kolom; perubahan ukuran $m\times n$ menjadi $n\times m$; hubungan $(M_R^T)^T = M_R$ dan simetri.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $M_R$ berukuran $m\times n$, maka $M_{R^{-1}} = M_R^T$ berukuran $n\times m$ dengan $(M_R^T)_{ji} = m_{ij}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil baris ke-$1$ dari $M_R$, jadikan kolom ke-$1$ di $M_R^T$. 2) Ulangi untuk semua baris. 3) Pastikan label baris $M_R^T$ adalah himpunan $B$ dan label kolomnya adalah $A$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika $M_R$ ($2\times 3$) punya baris $1:[1,0,1]$, baris $2:[0,1,0]$, maka $M_R^T$ ($3\times 2$) punya baris $1:[1,0]$, baris $2:[0,1]$, baris $3:[1,0]$. <strong>Latihan:</strong> Tentukan $M_R^T$ untuk $M_R$ berukuran $2\times 2$: baris $1:[1,1]$, baris $2:[0,0]$. Apakah $R = R^{-1}$? <strong>Kunci:</strong> $M_R^T$: baris $1:[1,0]$, baris $2:[1,0]$. Karena $M_R^T \ne M_R$, maka $R \ne R^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan matriks relasi biner, pengujian sifat, dan perhitungan transpos untuk invers; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 10 (Relasi Invers dalam Matriks).</p>
  <h4>Kesalahan umum</h4><p>Hanya membalik urutan elemen dalam satu baris (cermin horizontal) alih-alih menukar baris dengan kolom.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan terstruktur atas latihan penyusunan matriks, uji sifat, dan transpos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu meninjau ketepatan setiap langkah perhitungan entri matriks secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Verifikasi elemen kunci; cek simetri terhadap diagonal utama; dokumentasi pasangan penyangkal dari indeks $(i,j)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah uji matriks dianggap lengkap bila menyertakan: (a) konfirmasi dimensi, (b) nilai entri kunci $(i,j)$, dan (c) justifikasi sifat atau hasil transpos yang dirujuk kembali ke indeks anggota himpunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cocokkan baris demi baris dengan kunci jawaban. 2) Bila berbeda, terjemahkan indeks $(i,j)$ yang selisih menjadi pasangan $(a_i,b_j)$. 3) Cek ulang syarat predikat relasi untuk pasangan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Selisih pada $m_{13}$ untuk $A=\{1,2,3\}$ langsung diselesaikan dengan menguji apakah pasangan $(1,3)$ memenuhi aturan $R$. <strong>Latihan:</strong> Mengapa matriks $M_R$ dari relasi $R$ pada $\{1,2\}$ dengan baris $1:[0,1]$ dan baris $2:[0,0]$ tidak bisa dinyatakan simetris? <strong>Kunci:</strong> Karena $m_{12}=1$ sedangkan $m_{21}=0$, sehingga $M_R \ne M_R^T$ (ada pasangan $(1,2)$ tanpa $(2,1)$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan matriks relasi biner, pengujian sifat, dan perhitungan transpos untuk invers; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15A–C sebelum membandingkan tiga representasi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa kunci hanya secara visual tanpa memverifikasi pasangan indeks $(i,j)$ yang berselisih.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil bacaan</h3></summary>
  <p><strong>Catatan:</strong> Teknik mencatat rangkuman informasi penting yang dibaca dari sebuah matriks relasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun catatan ringkas dari matriks relasi yang memuat dimensi, total pasangan, derajat keluar/masuk, serta sifat yang terdeteksi.</p>
  <h4>Poin bahasan</h4><p>Format catatan bacaan baku; mengekstrak statistik baris dan kolom; menulis simpulan sifat dalam kalimat lugas.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan bacaan matriks relasi $M_R$ memuat lima unsur: (1) himpunan dasar dan urutannya, (2) ukuran matriks, (3) $|R| = \sum m_{ij}$, (4) baris/kolom berjumlah nol atau penuh, dan (5) status sifat (refleksif, simetris, antisimetris, transitif).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat label urutan baris dan kolom. 2) Jumlahkan entri $1$ per baris, per kolom, dan keseluruhan. 3) Tandai pola diagonal dan simetri. 4) Tulis simpulan sifat dalam satu paragraf singkat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Contoh catatan: 'Pada $\{1,2,3\}$ urutan menaik, $M_R$ ($3\times 3$) memuat $3$ angka $1$ tepat di diagonal utama; tiap elemen hanya berelasi dengan dirinya sendiri (relasi identitas).' <strong>Latihan:</strong> Buat catatan bacaan singkat (3 poin) untuk $M_R$ pada $\{1,2\}$ dengan baris $1:[1,1]$, baris $2:[1,1]$. <strong>Kunci:</strong> (1) Dimensi $2\times 2$ dengan total $4$ pasangan ($R = A\times A$, relasi penuh). (2) Setiap baris dan kolom memuat $2$ angka $1$. (3) Bersifat refleksif, simetris, transitif, tetapi tidak antisimetris.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada latihan penyusunan matriks relasi biner, pengujian sifat, dan perhitungan transpos untuk invers; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterampilan dokumentasi analitis untuk Bab 16–18 (Perbandingan dan kajian kasus).</p>
  <h4>Kesalahan umum</h4><p>Hanya menyalin ulang matriks ke catatan tanpa merangkum informasi struktur atau sifat utamanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Membandingkan Tiga Representasi</h2></summary>
<p><strong>Catatan:</strong> Membandingkan kelebihan dan keterbatasan daftar pasangan berurutan, matriks relasi, dan diagram panah agar pemilihan representasi tepat guna.</p>
  <details>
  <summary><h3>A. Kelebihan daftar</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi situasi ketika daftar pasangan berurutan menjadi representasi paling ringkas dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan keunggulan daftar pasangan berurutan terutama pada relasi renggang (<em>sparse</em>) atau himpunan tak berhingga.</p>
  <h4>Poin bahasan</h4><p>Kepadatan data $|R|$ dibanding $|A|\times |B|$; keterbacaan pada relasi berukuran besar namun berpasangan sedikit; representasi notasi pembentuk himpunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar pasangan berurutan menuliskan $R = \{(a_1,b_1), (a_2,b_2), \dots, (a_k,b_k)\}$ sehingga hanya membutuhkan ruang sebanding dengan $|R|$, bukan $|A|\cdot |B|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio kepadatan $\rho = |R| / (|A|\cdot |B|)$. 2) Jika $\rho$ sangat kecil atau himpunan dasar tak berhingga, pilih daftar pasangan atau notasi pembentuk himpunan. 3) Urutkan pasangan secara leksikografis agar mudah dicari.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Relasi 'ibu kota provinsi' untuk $38$ provinsi cukup ditulis sebagai $38$ pasangan berurutan, jauh lebih ringkas daripada matriks $38\times 38$ berisi $1.444$ sel yang $97\%$ di antaranya bernilai $0$. <strong>Latihan:</strong> Untuk $|A|=|B|=10$ dan $|R|=6$, bandingkan jumlah entri yang disimpan pada daftar pasangan versus matriks relasi penuh. <strong>Kunci:</strong> Daftar pasangan hanya menyimpan $6$ pasangan, sedangkan matriks $10\times 10$ menyimpan $100$ sel (mayoritas bernilai $0$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan efisiensi dan keterbacaan daftar pasangan, matriks relasi, serta diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 (Cara Merepresentasikan Relasi) dengan Bab 12 (Representasi Relasi di Komputer).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daftar pasangan acak tanpa urutan baku ketika jumlah pasangan mulai banyak sehingga menyulitkan pengecekan duplikat.</p>
  </details>
  <details>
  <summary><h3>B. Kelebihan matriks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan matriks relasi untuk komputasi, operasi Boolean, dan uji sifat sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali tugas matematis dan komputasi yang paling efisien diselesaikan dengan matriks relasi $M_R$.</p>
  <h4>Poin bahasan</h4><p>Akses langsung entri $(i,j)$ dalam waktu konstan $O(1)$; operasi invers ($M_R^T$), gabungan/irisan Boolean, dan komposisi ($M_R \odot M_S$); kecocokan pada relasi padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks biner $M_R$ menyimpan seluruh status keanggotaan $(a_i,b_j)\in R$ dalam larik dua dimensi berukuran $|A|\times |B|$ sehingga memungkinkan uji $m_{ij}=1$ tanpa menelusuri seluruh daftar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih matriks saat $|A|$ dan $|B|$ kecil hingga sedang atau relasi tergolong padat. 2) Gunakan transpos untuk invers dan perkalian Boolean untuk komposisi. 3) Terapkan uji diagonal dan simetri untuk refleksif/simetris.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk memeriksa apakah relasi $R$ pada $5$ elemen bersifat simetris, cukup membandingkan $10$ pasang entri di atas dan bawah diagonal pada $M_R$, bukan melacak bolak-balik daftar $25$ pasangan. <strong>Latihan:</strong> Operasi matriks apa yang paling cepat menjawab pertanyaan: 'Apakah ada pasangan $(a,b)\in R$ sekaligus $(b,a)\in R$ untuk $a\ne b$?' <strong>Kunci:</strong> Bandingkan $m_{ij}$ dengan $m_{ji}$ untuk setiap $i \lt j$; sifat antisimetris gagal bila ditemukan satu pasang dengan $m_{ij} = m_{ji} = 1$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan efisiensi dan keterbacaan daftar pasangan, matriks relasi, serta diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 4–8 dan Bab 10–12 (Operasi dan implementasi matriks).</p>
  <h4>Kesalahan umum</h4><p>Memakai matriks penuh untuk relasi pada himpunan tak berhingga (misalnya $\mathbb{Z}$), padahal matriks hanya berlaku langsung untuk himpunan berhingga.</p>
  </details>
  <details>
  <summary><h3>C. Kelebihan diagram</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan diagram panah dalam menampilkan pola, arah, siklus, dan komponen keterhubungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengidentifikasi situasi belajar dan analisis ketika diagram panah lebih intuitif dibanding daftar atau matriks.</p>
  <h4>Poin bahasan</h4><p>Persepsi visual langsung atas <em>loop</em>, siklus, rantai transitif, dan simpul terisolasi; ideal untuk himpunan kecil ($|A| \le 6$); komunikasi kepada pembaca non-teknis.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram panah menampilkan simpul sebagai objek visual dan relasi sebagai busur berarah sehingga struktur global seperti keterhubungan dua langkah ($a \to b \to c$) langsung terlihat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan diagram panah saat menyajikan relasi berukuran kecil dalam penjelasan atau presentasi. 2) Tata simpul agar persilangan panah minimal. 3) Hindari diagram padat saat panah sudah terlalu banyak bertumpuk.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada himpunan $\{1,2,3,4\}$, rantai prasyarat $1 \to 2 \to 3 \to 4$ terbaca dalam sekejap dari diagram panah, jauh lebih cepat daripada menelusuri matriks $4\times 4$. <strong>Latihan:</strong> Mengapa diagram panah kurang efektif untuk relasi penuh $A\times A$ ketika $|A|=8$? <strong>Kunci:</strong> Karena terdapat $8^2 = 64$ panah (termasuk $8$ <em>loop</em>) yang saling tumpang tindih sehingga sulit dibaca secara visual.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan efisiensi dan keterbacaan daftar pasangan, matriks relasi, serta diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Hammack (2018), <em>Book of Proof</em> (ed. ke-3.2), Bab 11 §11.1.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 2–3 (Diagram Panah) dan Bab 9 (Diagram Panah dan Sifat).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan diagram panah untuk himpunan besar sehingga informasi arah justru hilang akibat garis menumpuk.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria pemilihan representasi berdasarkan ukuran himpunan, kepadatan, dan tujuan analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu merumuskan rekomendasi representasi yang beralasan logis untuk suatu konteks relasi tertentu.</p>
  <h4>Poin bahasan</h4><p>Tabel keputusan ringkas: daftar (renggang/tak berhingga), matriks (padat/komputasi/uji aljabar), diagram panah (kecil/penjelasan visual).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga representasi pada himpunan berhingga bersifat isomorfik secara informasi (saling dapat dikonversi tanpa kehilangan pasangan), namun berbeda efisiensi ruang, kecepatan akses, dan keterbacaannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah himpunan berhingga atau tak berhingga. 2) Hitung perkiraan $|A|$ dan kepadatan $|R|/(|A|\cdot|B|)$. 3) Tetapkan tujuan utama (komunikasi visual, komputasi sifat, atau penyimpanan ringkas). 4) Pilih representasi utama dan satu representasi pendukung bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dalam laporan proyek kecil: simpan data relasi dalam daftar pasangan, hitung komposisi memakai matriks, lalu tampilkan hasilnya sebagai diagram panah bagi pembaca. <strong>Latihan:</strong> Pilih representasi terbaik untuk: (a) relasi '$x \lt y$' pada $\mathbb{R}$, (b) relasi prasyarat $4$ mata kuliah, (c) komputasi komposisi $R \circ S$ pada $5$ kota. <strong>Kunci:</strong> (a) Daftar/notasi pembentuk himpunan (karena $\mathbb{R}$ tak berhingga). (b) Diagram panah (kecil dan visual). (c) Matriks relasi (mudah dikomposisikan dengan $\odot$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan efisiensi dan keterbacaan daftar pasangan, matriks relasi, serta diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar keputusan bagi Bab 17 (Soal cerita) dan Bab 18 (Kajian kasus jadwal pelajaran).</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu representasi selalu paling unggul untuk semua kasus tanpa mempertimbangkan ukuran dan tujuan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menggambar diagram panah</h3></summary>
  <p><strong>Catatan:</strong> Latihan konversi dari perbandingan tiga representasi menuju gambar diagram panah yang bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengubah relasi yang awalnya disajikan dalam daftar atau matriks menjadi diagram panah yang rapi dan bebas persilangan berlebihan.</p>
  <h4>Poin bahasan</h4><p>Penempatan simpul melingkar atau berlapis; pemisahan panah dua arah; pelabelan simpul yang jelas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tata letak diagram panah memengaruhi keterbacaan tetapi tidak mengubah relasi: dua gambar dengan simpul dan pasangan berarah yang sama merepresentasikan relasi $R$ yang identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ekstrak seluruh pasangan dari daftar atau matriks. 2) Urutkan simpul mengikuti alur panah jika bersifat asiklik, atau melingkar jika ada siklus. 3) Gambar seluruh <em>loop</em> dan panah berarah. 4) Cocokkan jumlah panah dengan $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $M_R$ pada $\{1,2,3\}$ dengan baris $1:[0,1,0]$, baris $2:[0,0,1]$, baris $3:[0,0,0]$: tata simpul sejajar $1 \to 2 \to 3$ agar tidak ada garis bersilangan. <strong>Latihan:</strong> Dari $M_R$ pada $\{a,b,c\}$ dengan baris $a:[1,0,1]$, baris $b:[0,1,0]$, baris $c:[1,0,1]$, jelaskan tata letak terbaik diagram panahnya. <strong>Kunci:</strong> Semua simpul diberi <em>loop</em>; letakkan $a$ dan $c$ berdampingan dengan panah dua arah melengkung ($a\to c$ dan $c\to a$), serta pisahkan $b$ sebagai simpul terisolasi ber-<em>loop</em>.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan efisiensi dan keterbacaan daftar pasangan, matriks relasi, serta diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Hammack (2018), <em>Book of Proof</em> (ed. ke-3.2), Bab 11 §11.1.</p>
  <h4>Keterkaitan</h4><p>Penguatan lintas representasi dari Bab 13E dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan simpul secara acak sehingga panah memotong label simpul lain dan tampak seperti panah berhenti di sana.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa isi matriks</h3></summary>
  <p><strong>Catatan:</strong> Latihan memverifikasi kesetaraan informasi antara matriks relasi, daftar pasangan, dan diagram panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan sebuah matriks $M_R$ benar-benar ekuivalen dengan daftar pasangan dan diagram panah yang sedang dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Uji kesetaraan himpunan pasangan; pemeriksaan ulang entri $0$ dan $1$; audit konsistensi label.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks $M_R$ dan daftar $R$ ekuivalen jika dan hanya jika $\{(a_i,b_j) \mid m_{ij}=1\} = R$ dengan jumlah elemen sama persis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tuliskan kembali himpunan pasangan dari semua sel bernilai $1$ di $M_R$. 2) Bandingkan dengan daftar $R$ dan daftar panah diagram. 3) Perbaiki segera bila ada satu pun pasangan berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika daftar berisi $\{(1,2),(2,3)\}$ dan diagram memuat $1\to 2, 2\to 3$, maka matriks $3\times 3$ yang tepat wajib bernilai $1$ hanya pada $m_{12}$ dan $m_{23}$. <strong>Latihan:</strong> Apakah daftar $R=\{(a,b),(b,a)\}$ ekuivalen dengan matriks pada $(a,b)$ berupa baris $a:[0,1]$, baris $b:[1,0]$ dan diagram dengan satu panah $a\to b$? <strong>Kunci:</strong> Matriks dan daftar ekuivalen ($2$ pasangan sama), tetapi diagram tidak ekuivalen karena panah $b\to a$ hilang.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perbandingan efisiensi dan keterbacaan daftar pasangan, matriks relasi, serta diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Terkait Bab 13F dan Bab 15 (Latihan matriks relasi).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek sebagian pasangan yang tampak menonjol lalu menyimpulkan ketiga representasi sudah cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Soal Cerita Representasi</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pemodelan relasi dari masalah kontekstual sehari-hari ke dalam representasi yang tepat.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak himpunan asal, himpunan tujuan, dan aturan pasangan berurutan dari teks soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengubah kalimat masalah nyata menjadi definisi formal himpunan $A$, $B$, dan relasi $R \subseteq A \times B$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi entitas (simpul/label); kata kerja relasional sebagai aturan pasangan; penanganan informasi ganda atau ambigu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemodelan soal cerita memetakan kalimat 'objek $a$ memiliki hubungan tertentu dengan objek $b$' menjadi pasangan berurutan $(a,b) \in R \subseteq A \times B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Garis bawahi semua objek yang membentuk himpunan $A$ dan $B$. 2) Identifikasi arah kata kerja relasi agar urutan $(a,b)$ tidak terbalik. 3) Catat setiap pasangan yang disebutkan secara eksplisit. 4) Pastikan tidak ada duplikat pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Kalimat 'Rani dan Budi menyukai catur; Budi juga menyukai tenis' menghasilkan $A=\{\text{Rani},\text{Budi}\}$, $B=\{\text{catur},\text{tenis}\}$, dan $R=\{(\text{Rani},\text{catur}), (\text{Budi},\text{catur}), (\text{Budi},\text{tenis})\}$. <strong>Latihan:</strong> Dari kalimat 'Tim A mengalahkan Tim B dan Tim C; Tim C mengalahkan Tim B', tentukan $A$, $|R|$, dan daftar pasangan $R$. <strong>Kunci:</strong> $A=\{A,B,C\}$, $|R|=3$, $R=\{(A,B),(A,C),(C,B)\}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemodelan soal cerita relasi sehari-hari ke dalam representasi yang tepat dan tervalidasi; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 (Cara Merepresentasikan Relasi) menuju Bab 18 (Kajian kasus jadwal pelajaran).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan objek yang tidak berpasangan keluar dari himpunan $A$ atau $B$ padahal tetap anggota himpunan dasar.</p>
  </details>
  <details>
  <summary><h3>B. Memilih representasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah daftar pasangan, matriks relasi, atau diagram panah paling cocok untuk soal cerita yang dihadapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih representasi yang mempermudah menjawab pertanyaan spesifik pada soal cerita.</p>
  <h4>Poin bahasan</h4><p>Mencocokkan jenis pertanyaan dengan representasi: jalur/urutan (diagram panah), hitungan silang/komposisi (matriks), arsip sederhana (daftar).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan representasi yang tepat meminimalkan langkah kerja: jika pertanyaan menanyakan 'siapa saja yang terhubung dalam dua langkah', matriks ($M_R \odot M_R$) atau diagram panah lebih langsung daripada daftar.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca kalimat tanya di akhir soal cerita. 2) Tentukan apakah ukuran data kecil atau besar. 3) Pilih representasi yang membuat jawaban terlihat paling cepat. 4) Jelaskan singkat alasan pemilihan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk pertanyaan 'apakah ada rute tepat 2 transit antar 4 stasiun?', matriks ketetanggaan $M_R$ dan kuadrat Boolean $M_R \odot M_R$ memberi jawaban pasti tanpa risiko salah hitung jalur. <strong>Latihan:</strong> Sebuah soal cerita memuat $3$ mata kuliah dengan relasi prasyarat dan menanyakan mata kuliah mana yang harus diambil paling awal. Representasi mana yang paling tepat? <strong>Kunci:</strong> Diagram panah, karena mata kuliah paling awal langsung tampak sebagai simpul tanpa panah masuk (jika prasyarat diarahkan dari prasyarat ke lanjutannya).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemodelan soal cerita relasi sehari-hari ke dalam representasi yang tepat dan tervalidasi; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kriteria keputusan dari Bab 16D pada konteks masalah nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih representasi hanya karena kebiasaan tanpa menyesuaikan dengan pertanyaan yang diajukan soal.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi jawaban soal cerita kembali terhadap konteks dan fakta awal pada naskah soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguji apakah keluaran representasi sesuai dengan seluruh syarat dan batasan pada soal cerita.</p>
  <h4>Poin bahasan</h4><p>Uji balik tiap kalimat soal terhadap entri matriks/panah; pengecekan jumlah relasi per subjek; verifikasi arah makna relasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi model berarti setiap kalimat faktual pada soal bernilai benar pada representasi terpilih, dan tidak ada entri $1$ atau panah tambahan yang tidak didukung teks soal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca ulang soal kalimat demi kalimat. 2) Cocokkan setiap pernyataan dengan pasangan di $R$ atau sel $m_{ij}$. 3) Pastikan jawaban akhir menjawab satuan dan subjek yang ditanyakan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika soal menyatakan 'tidak ada tim yang mengalahkan dirinya sendiri', maka seluruh entri diagonal utama $m_{ii}$ wajib bernilai $0$ dan diagram tidak boleh memiliki <em>loop</em>. <strong>Latihan:</strong> Pada soal turnamen $3$ tim dengan $R=\{(A,B),(A,C),(C,B)\}$, jika tabel matriks mencatat $m_{BA}=1$, apakah hasil itu sah? <strong>Kunci:</strong> Tidak sah; teks soal menyebut $A$ mengalahkan $B$ ($m_{AB}=1$), bukan sebaliknya ($m_{BA}=0$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemodelan soal cerita relasi sehari-hari ke dalam representasi yang tepat dan tervalidasi; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prosedur audit Bab 13D dalam konteks soal cerita.</p>
  <h4>Kesalahan umum</h4><p>Berhenti setelah selesai menggambar tanpa membaca ulang apakah ada kalimat negatif/pengecualian di soal.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan temuan matematis dari matriks atau diagram kembali ke bahasa Indonesia yang mudah dipahami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menulis kesimpulan akhir soal cerita yang jelas, akurat, dan menjawab inti permasalahan.</p>
  <h4>Poin bahasan</h4><p>Konversi balik istilah formal (simetris, baris nol, <em>loop</em>) menjadi pernyataan kontekstual; menyebutkan pengecualian bila ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesimpulan kontekstual yang baik memetakan sifat formal ke makna nyata: misalnya 'baris $a$ seluruhnya $0$' berarti subjek $a$ tidak memiliki relasi keluar terhadap anggota mana pun di $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi temuan utama dari representasi. 2) Terjemahkan istilah teknis menjadi kalimat konteks soal. 3) Sertakan angka pendukung (misalnya jumlah relasi atau nama pasangan kunci).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari kolom $\text{tenis}$ yang hanya berisi satu angka $1$ pada baris $\text{Budi}$, disimpulkan: 'Hanya Budi yang menyukai tenis.' <strong>Latihan:</strong> Pada relasi 'mengikuti ekskul', kolom Pramuka bernilai $1$ untuk seluruh baris siswa. Apa kesimpulan kontekstualnya? <strong>Kunci:</strong> Seluruh siswa pada himpunan dasar mengikuti ekskul Pramuka.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemodelan soal cerita relasi sehari-hari ke dalam representasi yang tepat dan tervalidasi; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alur pemodelan dari Bab 17A–C sebelum masuk kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjawab hanya dengan simbol seperti '$m_{12}=1$' tanpa menjelaskan maknanya dalam konteks soal.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa isi matriks</h3></summary>
  <p><strong>Catatan:</strong> Pengecekan khusus akurasi matriks yang dibangun dari deskripsi soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan seluruh angka $1$ dan $0$ pada matriks soal cerita bebas dari salah ketik, salah baris, atau kehilangan kasus.</p>
  <h4>Poin bahasan</h4><p>Cocokkan jumlah baris dengan $|A|$ dan jumlah kolom dengan $|B|$; cek ulang setiap kalimat soal sebagai entri $1$; hitung total angka $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks soal cerita berukuran $|A|\times |B|$ akurat jika jumlah angka $1$ per baris sesuai dengan banyak objek yang disebutkan bagi subjek tersebut di soal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis nama asli (atau inisial jelas) pada label baris dan kolom. 2) Hitung total angka $1$ tiap baris dan bandingkan dengan teks soal. 3) Pastikan sel yang tidak disebut terisi $0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika soal menyebut Budi menyukai tepat $2$ hobi (catur, tenis), maka baris Budi harus berjumlah tepat $2$ angka $1$. <strong>Latihan:</strong> Dalam soal $A=\{\text{Rani},\text{Budi}\}$, $B=\{\text{catur},\text{tenis}\}$, matriks mencatat baris Rani $[1,0]$ dan baris Budi $[1,0]$. Mengapa matriks ini belum akurat? <strong>Kunci:</strong> Entri $(\text{Budi},\text{tenis})$ bernilai $0$ padahal Budi menyukai tenis; baris Budi seharusnya $[1,1]$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemodelan soal cerita relasi sehari-hari ke dalam representasi yang tepat dan tervalidasi; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 13F dan Bab 15 dalam penerapan kontekstual.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan inisial yang sama untuk dua orang berbeda (misalnya Budi dan Bima sama-sama 'B') sehingga baris tertukar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Jadwal Pelajaran</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus penutup yang memodelkan dan memeriksa relasi penugasan guru dan kelas menggunakan ketiga representasi.</p>
  <details>
  <summary><h3>A. Menyusun relasi guru dan kelas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan himpunan guru, himpunan kelas, dan relasi penugasan mengajar dari data jadwal sekolah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membangun relasi $R \subseteq G \times K$ dari tabel jadwal pelajaran sederhana secara lengkap tanpa duplikasi.</p>
  <h4>Poin bahasan</h4><p>Definisi $G$ (guru) dan $K$ (kelas); menyaring pasangan unik $(g,k)$ apabila guru mengajar kelas yang sama beberapa kali seminggu; menghitung beban kelas per guru.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $G$ adalah himpunan guru dan $K$ adalah himpunan kelas, maka relasi mengajar didefinisikan sebagai $R = \{(g,k) \in G \times K \mid \text{guru } g \text{ mengajar di kelas } k\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan seluruh anggota unik $G$ dan $K$. 2) Telusuri jadwal per hari dan catat pasangan $(g,k)$. 3) Hapus pasangan berulang karena relasi adalah himpunan. 4) Susun daftar akhir beserta kardinalitas $|R|$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Misalkan $G=\{\text{Pak Adi},\text{Bu Citra},\text{Pak Dedi}\}$ dan $K=\{\text{7A},\text{7B},\text{7C}\}$. Jadwal memberi $R=\{(\text{Adi},\text{7A}), (\text{Adi},\text{7B}), (\text{Citra},\text{7B}), (\text{Citra},\text{7C}), (\text{Dedi},\text{7A})\}$. <strong>Latihan:</strong> Dari daftar $R$ pada contoh di atas, kelas mana yang belum memiliki guru terpetakan pada himpunan pasangan tersebut? Cek lagi jika Pak Dedi juga mengajar 7C. <strong>Kunci:</strong> Pada daftar awal semua kelas sudah terpetakan ($7A, 7B, 7C$ masing-masing muncul). Jika Pak Dedi juga mengajar $7C$, maka $|R|$ bertambah dari $5$ menjadi $6$ pasangan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kajian kasus penugasan guru dan kelas menggunakan daftar pasangan, matriks, dan diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh konsep Bab 1–17 dalam satu kajian kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung frekuensi jam mengajar mingguan sebagai pasangan berulang di dalam himpunan relasi $R$ padahal himpunan tidak memuat duplikat.</p>
  </details>
  <details>
  <summary><h3>B. Memilih representasi</h3></summary>
  <p><strong>Catatan:</strong> Memilih dan menggabungkan representasi yang sesuai untuk kebutuhan staf kurikulum sekolah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan kapan jadwal guru–kelas lebih baik disajikan dalam matriks penugasan atau diagram panah dua kolom.</p>
  <h4>Poin bahasan</h4><p>Matriks untuk ringkasan beban mengajar dan kelas tanpa guru; diagram panah bipartit untuk alokasi cepat; daftar pasangan untuk basis data.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk relasi antar dua himpunan berbeda ($G \ne K$), matriks $M_R$ berukuran $|G|\times |K|$ memudahkan penjumlahan baris (banyak kelas per guru) dan penjumlahan kolom (banyak guru per kelas).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan matriks $M_R$ untuk analisis agregat (jumlah kelas per guru, cek kekosongan kelas). 2) Gunakan diagram panah dua kolom saat rapat kecil ($\le 5$ guru dan kelas). 3) Simpan catatan mentah sebagai daftar pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada kasus $3$ guru dan $3$ kelas, matriks $3\times 3$ menampilkan baris Adi $[1,1,0]$, Citra $[0,1,1]$, Dedi $[1,0,0]$ sehingga beban mengajar langsung terbaca ($2, 2, 1$). <strong>Latihan:</strong> Jika sekolah berkembang menjadi $25$ guru dan $30$ kelas, mengapa diagram panah tidak lagi cocok sebagai tampilan utama? <strong>Kunci:</strong> Karena puluhan simpul dan puluhan/ratusan panah akan saling bertumpuk; matriks atau tabel basis data jauh lebih rapi untuk audit beban mengajar.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kajian kasus penugasan guru dan kelas menggunakan daftar pasangan, matriks, dan diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kesimpulan perbandingan dari Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Memakai diagram satu himpunan untuk relasi guru–kelas padahal domain ($G$) dan kodomain ($K$) adalah himpunan berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit relasi jadwal terhadap aturan operasional sekolah (tanpa kelas kosong dan beban merata).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa apakah setiap kelas minimal memiliki satu guru dan mendeteksi ketimpangan beban melalui jumlah baris/kolom.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kolom nol (kelas tanpa guru); pemeriksaan baris nol (guru belum ditugaskan); validasi silang dengan daftar jadwal awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks penugasan $M_R$ ($|G|\times |K|$), kelas $k_j$ tanpa guru ditandai $\sum_i m_{ij} = 0$, sedangkan guru $g_i$ tanpa kelas ditandai $\sum_j m_{ij} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jumlahkan setiap baris matriks untuk melihat jumlah kelas per guru. 2) Jumlahkan setiap kolom matriks untuk melihat jumlah guru per kelas. 3) Verifikasi tidak ada baris atau kolom bernilai total $0$ bila aturan sekolah mewajibkan semua aktif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada baris Adi $[1,1,0]$, Citra $[0,1,1]$, Dedi $[1,0,0]$: jumlah baris adalah $(2,2,1)$ dan jumlah kolom (7A,7B,7C) adalah $(2,2,1)$ — seluruh guru dan kelas aktif. <strong>Latihan:</strong> Jika baris Pak Dedi berubah menjadi $[0,0,0]$ dan kolom 7C menjadi $[0,0,0]$, masalah jadwal apa yang terdeteksi? <strong>Kunci:</strong> Pak Dedi tidak memiliki penugasan kelas (baris nol), dan kelas 7C tidak memiliki guru pengajar (kolom nol).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kajian kasus penugasan guru dan kelas menggunakan daftar pasangan, matriks, dan diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan invarian baris-kolom dari Bab 14E dan audit Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Mengira penjumlahan baris saja sudah cukup untuk memastikan tidak ada kelas yang kosong.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan rekomendasi penugasan jadwal berdasarkan temuan matriks dan diagram panah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu merangkum hasil kajian kasus secara lugas dalam bentuk rekomendasi berbasis data bagi pihak sekolah.</p>
  <h4>Poin bahasan</h4><p>Ringkasan distribusi beban; deteksi selisih penugasan; saran penyeimbangan dengan tetap berpegang pada representasi relasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi penjadwalan didasarkan pada fakta terukur dari $M_R$: total pasangan $|R|$, rentang beban per guru ($\min$ dan $\max$ jumlah baris), serta ketercakupan setiap kolom kelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Laporkan ukuran relasi ($|G|, |K|, |R|$). 2) Sebutkan kelas atau guru yang kelebihan/kekurangan alokasi. 3) Ajukan penyesuaian pasangan $(g,k)$ yang meminimalkan ketimpangan tanpa melanggar kompetensi guru.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada data $(2,2,1)$, guru dengan beban terendah (Pak Dedi, $1$ kelas) menjadi kandidat utama bila ada kelas baru atau kelas 7C perlu guru pendamping. <strong>Latihan:</strong> Tulis simpulan 2 kalimat bila dari $3$ guru dan $3$ kelas diperoleh jumlah baris $(3,1,1)$ dan jumlah kolom $(2,2,1)$. <strong>Kunci:</strong> Seluruh kelas telah terlayani ($2, 2, 1$ guru per kelas), namun beban mengajar belum merata karena satu guru mengajar $3$ kelas sedangkan dua guru lainnya hanya $1$ kelas. Perlu dipertimbangkan pengalihan satu pasangan dari guru beban $3$ ke guru beban $1$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kajian kasus penugasan guru dan kelas menggunakan daftar pasangan, matriks, dan diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Epp (2020), <em>Discrete Mathematics with Applications</em> (ed. ke-5), Bab 8 §8.1.</p>
  <h4>Keterkaitan</h4><p>Puncak sintesis dari seluruh Bab 1–18 Buku 27 sebelum melangkah ke Buku 28 (Relasi Ekuivalen dan Urutan).</p>
  <h4>Kesalahan umum</h4><p>Memberikan saran perubahan jadwal tanpa menautkannya kembali ke angka jumlah baris atau kolom matriks.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil bacaan</h3></summary>
  <p><strong>Catatan:</strong> Menutup kajian kasus dengan dokumentasi standar hasil bacaan representasi relasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuat arsip catatan kajian kasus yang lengkap, rapi, dan mudah ditinjau ulang.</p>
  <h4>Poin bahasan</h4><p>Struktur arsip: identitas himpunan & urutan, matriks/daftar terverifikasi, statistik baris-kolom, status validasi, dan catatan tindak lanjut.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi hasil bacaan akhir menyatukan representasi formal ($R$, $M_R$, diagram panah) dengan temuan kuantitatif ($\sum m_{ij}$) sehingga pihak lain dapat memverifikasi ulang tanpa mengulang dari awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis label urutan baku $G$ dan $K$. 2) Cantumkan $|R|$ dan tabel ringkas jumlah baris/kolom. 3) Catat simpulan validasi serta pasangan yang diubah jika ada revisi jadwal. 4) Simpan referensi sumber dan tanggal pencatatan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Contoh catatan akhir: 'Kasus Jadwal v1: $G=\{\text{Adi},\text{Citra},\text{Dedi}\}$, $K=\{\text{7A},\text{7B},\text{7C}\}$, $|R|=5$, semua baris &amp; kolom $\ge 1$, siap ditinjau tim kurikulum.' <strong>Latihan:</strong> Sebutkan tiga unsur wajib yang harus ada dalam catatan hasil bacaan agar rekan lain bisa memverifikasi matriks $M_R$ kasus jadwal. <strong>Kunci:</strong> (1) Daftar dan urutan baku anggota $G$ serta $K$, (2) aturan definisi relasi $R$, dan (3) total pasangan $|R|$ atau jumlah angka $1$ tiap baris dan kolom.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kajian kasus penugasan guru dan kelas menggunakan daftar pasangan, matriks, dan diagram panah; sifat relasi dibahas di Buku 26, graf sebagai struktur diskrit di cabang Matematika Diskrit, dan teori matriks umum di cabang Aljabar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 9.3.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Buku 27 dan selaras dengan Bab 15E (Mencatat hasil bacaan).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hasil akhir tanpa mencantumkan urutan label baris dan kolom sehingga matriks tidak dapat ditafsirkan ulang.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (ed. ke-5, Metric Version). Cengage Learning. (Bab 8 §8.1–§8.3)</li>
  <li>Hammack, R. (2018). <em>Book of Proof</em> (ed. ke-3.2). Virginia Commonwealth University. <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">https://richardhammack.github.io/BookOfProof/Main.pdf</a> (Bab 11 §11.1–§11.4)</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill. <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a> (Bab 9.1, 9.3–9.4)</li>
</ul>
