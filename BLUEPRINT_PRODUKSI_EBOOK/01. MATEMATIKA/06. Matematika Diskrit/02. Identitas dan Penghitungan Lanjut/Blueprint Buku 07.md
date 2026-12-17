<h1>Teorema Binomial dan Segitiga Pascal</h1>

<h2>Daftar Bab Buku 07</h2>
<p><strong>Identitas Buku:</strong> Bidang 01. Matematika, Cabang 06. Matematika Diskrit, Rumpun 02. Identitas dan Penghitungan Lanjut, Kode Berkas <code>Blueprint Buku 07.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Fokus buku ini adalah teorema binomial untuk pangkat bilangan bulat taknegatif, segitiga Pascal, koefisien binomial, identitas koefisien dasar (simetri, Pascal, Vandermonde, jumlah baris, jumlah bergantian, tongkat hoki), serta pembuktian kombinatorial dan aljabar elementer. Manipulasi pangkat aljabar dasar berada pada cabang Aljabar Buku 02, perluasan teorema multinomial berada pada Buku 08, prinsip sarang merpati dan inklusi-eksklusi lanjut pada Buku 09 sampai Buku 11, dan distribusi peluang binomial pada cabang Probabilitas.</p>
<p><strong>Konvensi Notasi &amp; Rujukan Utama:</strong> Seluruh koefisien binomial ditulis $\binom{n}{k} = C(n,k) = \frac{n!}{k!(n-k)!}$ dengan $n \in \mathbb{Z}_{\ge 0}$ dan $0 \le k \le n$; konvensi $0! = 1$ dan $\binom{n}{k} = 0$ untuk $k \lt 0$ atau $k \gt n$ dinyatakan eksplisit bila diperlukan. Rujukan utama meliputi [S1] Rosen (2019), [S2] Levin (2021), [S3] Graham, Knuth, dan Patashnik (1994), serta [S4] Lehman, Leighton, dan Meyer (2015/2018).</p>
<ol>
<li>Bab 1: Gagasan ekspansi binomial</li>
<li>Bab 2: Segitiga Pascal</li>
<li>Bab 3: Koefisien binomial</li>
<li>Bab 4: Teorema binomial</li>
<li>Bab 5: Suku umum ekspansi</li>
<li>Bab 6: Koefisien suku tertentu</li>
<li>Bab 7: Identitas Pascal</li>
<li>Bab 8: Identitas Vandermonde</li>
<li>Bab 9: Jumlah seluruh koefisien</li>
<li>Bab 10: Jumlah dengan tanda bergantian</li>
<li>Bab 11: Bukti kombinatorial identitas binomial</li>
<li>Bab 12: Kesalahan umum binomial</li>
<li>Bab 13: Latihan ekspansi</li>
<li>Bab 14: Latihan suku tertentu</li>
<li>Bab 15: Soal cerita koefisien</li>
<li>Bab 16: Pascal dan kombinasi</li>
<li>Bab 17: Gabungan identitas</li>
<li>Bab 18: Kajian kasus pembagian hadiah</li>
<li>Bab 19: Sintesis identitas, audit hasil, dan jembatan ke multinomial</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan ekspansi binomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan makna kombinatorial dari perkalian berulang dua suku $(x+y)^n$ sehingga pembaca melihat koefisien bukan sebagai hafalan aljabar, melainkan hasil penghitungan pilihan faktor.</p>
  <details>
  <summary><h3>A. Perkalian berulang dua suku</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan $(x+y)^n$ sebagai $n$ faktor identik dan menghitung total istilah mentah sebelum pengelompokan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan $(x+y)^n$ untuk $n \in \{1,2,3,4\}$ sebagai hasil pemilihan satu suku dari tiap faktor dan menentukan banyak suku mentah $2^n$.</p>
  <h4>Poin bahasan</h4><p>Representasi $(x+y)^n = (x+y)(x+y)\cdots(x+y)$; pohon pemilihan dua cabang per faktor; pengelompokan suku sejenis berdasarkan derajat $y$; hubungan dengan barisan biner panjang $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Binomial adalah jumlahan dua suku $x+y$; suku mentah adalah hasil kali $n$ pilihan berurutan $z_1 z_2 \cdots z_n$ dengan $z_i \in \{x,y\}$; $n \in \mathbb{Z}_{\ge 0}$ menyatakan pangkat ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekspansi: (1) tulis $n$ tanda kurung $(x+y)$; (2) daftar semua $2^n$ kata atas alfabet $\{x,y\}$; (3) terapkan sifat komutatif perkalian sehingga urutan hilang; (4) jumlahkan banyak kata dengan tepat $k$ huruf $y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $(a+b)^3$, terdapat $2^3 = 8$ suku mentah: $aaa, aab, aba, baa, abb, bab, bba, bbb$. Kelompok dengan satu $b$ memuat 3 suku ($aab, aba, baa$), menghasilkan $a^3 + 3a^2b + 3ab^2 + b^3$. Latihan: daftar semua suku mentah $(p+q)^4$ (16 suku) dan kelompokkan untuk memperoleh $p^4 + 4p^3q + 6p^2q^2 + 4pq^3 + q^4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas $n$ bulat taknegatif dengan dua suku komutatif; sifat eksponen rasional atau matriks nonkomutatif tidak dicakup di sini.</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip perkalian dari Buku 01 dan konsep kombinasi dari Buku 05; langsung mendasari konstruksi baris awal pada Bab 2 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $(x+y)^n = x^n + y^n$ karena mengabaikan seluruh suku silang yang memuat campuran $x$ dan $y$.</p>
  </details>
  <details>
  <summary><h3>B. Munculnya pola koefisien dari pilihan faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa jumlah suku sejenis $x^{n-k}y^k$ bergantung tepat pada pemilihan $k$ posisi faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerjemahkan pencarian koefisien $x^{n-k}y^k$ menjadi masalah memilih $k$ indeks dari himpunan $\{1,\dots,n\}$.</p>
  <h4>Poin bahasan</h4><p>Korespondensi satu-ke-satu antara suku mentah berbentuk $x^{n-k}y^k$ dan subhimpunan berukuran $k$ dari himpunan indeks faktor; simetri antara memilih $x$ dan memilih $y$.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $I = \{1,2,\dots,n\}$ adalah indeks faktor; $S \subseteq I$ dengan $|S|=k$ menandai faktor yang menyumbang $y$, sedangkan $I \setminus S$ menyumbang $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan derajat $k$ bagi $y$ (otomatis derajat $x$ adalah $n-k$); (2) nyatakan koefisien sebagai $|\{S \subseteq I : |S|=k\}|$; (3) evaluasi menggunakan tabel nilai atau pencacahan langsung untuk $n \le 5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x+y)^4$, suku $x^2y^2$ berasal dari memilih 2 kurung dari 4: $\{1,2\}, \{1,3\}, \{1,4\}, \{2,3\}, \{2,4\}, \{3,4\}$, sehingga koefisiennya $6$. Latihan: tentukan semua subhimpunan indeks untuk suku $x^3y^2$ dalam $(x+y)^5$ dan verifikasi koefisien bernilai $10$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penentuan asal-usul koefisien secara intuitif; rumus faktorial tertutup diperdalam pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pengamatan Bab 1.A dengan notasi formal $\binom{n}{k}$ pada Bab 3 [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menghitung urutan pemilihan faktor seolah-olah permutasi, misalnya menghasilkan $4 \times 3 = 12$ alih-alih $6$ untuk $x^2y^2$ pada $(x+y)^4$.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi pangkat kecil dan tafsir geometris</h3></summary>
  <p><strong>Catatan:</strong> Menautkan $(a+b)^2$ dan $(a+b)^3$ dengan luas persegi serta volume kubus bersisi $a+b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan suku-suku $(a+b)^2$ dan $(a+b)^3$ melalui dekomposisi persegi dan kubus dengan panjang sisi positif.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi persegi bersisi $a+b$ menjadi empat bagian ($a^2, ab, ab, b^2$); dekomposisi kubus menjadi delapan balok; keterbatasan intuisi ruang untuk $n \ge 4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a,b \gt 0$, luas $L=(a+b)^2$ dan volume $V=(a+b)^3$; setiap suku monomial berkorespondensi dengan potongan bangun berdimensi $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan sisi menjadi dua segmen $a$ dan $b$: (1) potong pada tiap sumbu tegak lurus; (2) hitung volume tiap blok $a^{n-k}b^k$; (3) kelompokkan blok kongruen. Untuk $n=2$: $a^2+2ab+b^2$; untuk $n=3$: $a^3+3a^2b+3ab^2+b^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $a=7$ cm dan $b=3$ cm: persegi memiliki luas $10^2 = 100\text{ cm}^2$, sama dengan $49 + 2(21) + 9 = 100\text{ cm}^2$. Untuk kubus: $10^3 = 1000$, sama dengan $343 + 3(147) + 3(63) + 27 = 1000$. Latihan: verifikasi $(a+b)^3$ untuk $a=5, b=2$ ($343 = 125+150+60+8$).</p>
  <h4>Batas Cakupan</h4><p>Tafsir geometris langsung hanya berlaku untuk $a,b \gt 0$ dan mudah digambar pada $n \in \{1,2,3\}$.</p>
  <h4>Keterkaitan</h4><p>Menyediakan intuisi konkret sebelum pembaca beralih ke pola segitiga pada Bab 2 dan generalisasi aljabar pada Bab 4 [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua suku $ab$ pada $(a+b)^2$ berasal dari satu persegi panjang ganda dan melupakan pembedaan orientasi horizontal versus vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi pangkat nol dan pangkat satu</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kasus batas $n=0$ dan $n=1$ agar rekurensi dan teorema umum konsisten di seluruh domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan $(x+y)^0 = 1$ dan $(x+y)^1 = x+y$ dalam kerangka pemilihan kosong serta konsistensi dengan puncak segitiga Pascal.</p>
  <h4>Poin bahasan</h4><p>Produk kosong bernilai $1$; satu-satunya cara memilih nol objek dari himpunan kosong; konsistensi substitusi $(x+y)^0$ saat $x+y \ne 0$ maupun sebagai identitas polinomial formal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk polinomial formal, $(x+y)^0 = 1$ dan $\binom{0}{0} = 1$; untuk evaluasi numerik, syarat $x+y \ne 0$ mencegah bentuk tak tentu $0^0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan dasar: $n=0 \implies$ hanya ada $1$ suku yaitu $1$; $n=1 \implies$ ada $2$ suku yaitu $1\cdot x + 1\cdot y$. Cocokkan baris ke-0 $(1)$ dan baris ke-1 $(1,1)$ pada tabel koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi $(3+5)^0 = 1$ dan $(3+5)^1 = 3+5 = 8$. Jika $x=2, y=-2$, hindari substitusi langsung $0^0$ kecuali dalam konteks polinomial formal yang mendefinisikan $0^0 := 1$. Latihan: jelaskan mengapa baris puncak segitiga Pascal berisi tepat satu angka $1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perdebatan analisis real mengenai limit bentuk tak tentu $0^0$.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis induksi matematika untuk pembuktian teorema binomial di Bab 4 [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menulis $(x+y)^0 = 0$ atau menyatakan bahwa baris paling atas segitiga Pascal bernilai $0$.</p>
  </details>
  <details>
  <summary><h3>E. Membaca dan memeriksa kewajaran hasil ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan uji cepat untuk mendeteksi kekeliruan koefisien, derajat, maupun tanda sejak tahap awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi ekspansi binomial sederhana dengan uji jumlah derajat homogen, simetri koefisien, dan substitusi uji $x=1, y=1$.</p>
  <h4>Poin bahasan</h4><p>Invarian derajat total $n$ pada setiap suku; uji simetri kiri-kanan untuk $(x+y)^n$; uji jumlah koefisien bernilai $2^n$; uji tanda bergantian saat $y=-1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Polinomial homogen derajat $n$ berarti setiap suku $c_k x^{n-k} y^k$ memenuhi $(n-k)+k=n$. Jumlah koefisien adalah $S = \sum_{k=0}^n c_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist verifikasi 3 langkah: (1) pastikan banyak suku adalah $n+1$ untuk $(x+y)^n$ dengan $x,y$ bebas; (2) periksa derajat tiap suku tepat $n$; (3) substitusi $x=y=1$ dan cocokkan dengan $2^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat ekspansi $(x+y)^4 = x^4 + 4x^3y + 5x^2y^2 + 4xy^3 + y^4$: jumlah koefisiennya $1+4+5+4+1 = 15 \ne 16 = 2^4$, sehingga langsung terdeteksi salah pada suku tengah (seharusnya $6$). Latihan: uji $(a-b)^3 = a^3 - 3a^2b + 3ab^2 - b^3$ dengan $a=1, b=1$ ($0$) dan $a=2, b=1$ ($1 = 8-12+6-1$).</p>
  <h4>Batas Cakupan</h4><p>Uji substitusi $x=y=1$ hanya merupakan syarat perlu; dua koefisien yang salah saling meniadakan masih bisa lolos sehingga perlu uji tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar praktis menuju identitas jumlah baris (Bab 9) dan jumlah tanda bergantian (Bab 10) [S2] [S4].</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan uji $x=y=1$ saja tanpa memeriksa apakah derajat dan pasangan koefisien simetris sudah benar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Segitiga Pascal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun segitiga Pascal baris demi baris, memaparkan aturan penjumlahan lokal, simetri, diagonal, serta pembacaan pola bilangan secara sistematis.</p>
  <details>
  <summary><h3>A. Konstruksi segitiga Pascal dari baris nol</h3></summary>
  <p><strong>Catatan:</strong> Menyusun baris 0 sampai baris 8 dengan indeks baris dan kolom yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun Segitiga Pascal dari baris $n=0$ sampai $n=8$ tanpa meleset indeks baris maupun posisi kolom $k$.</p>
  <h4>Poin bahasan</h4><p>Pengindeksan berbasis nol ($n=0,1,\dots$ dan $k=0,1,\dots,n$); nilai batas tepi selalu $1$; aturan pengisian entri dalam sebagai jumlah dua entri tepat di atasnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Entri baris $n$ kolom $k$ ditulis $T(n,k)$ atau $\binom{n}{k}$. Baris ke-$n$ memiliki $n+1$ entri: $T(n,0), T(n,1), \dots, T(n,n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan konstruksi: $T(n,0) = T(n,n) = 1$, dan untuk $1 \le k \le n-1$, $T(n,k) = T(n-1,k-1) + T(n-1,k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris 0: `1`; Baris 1: `1, 1`; Baris 2: `1, 2, 1`; Baris 3: `1, 3, 3, 1`; Baris 4: `1, 4, 6, 4, 1`; Baris 5: `1, 5, 10, 10, 5, 1`; Baris 6: `1, 6, 15, 20, 15, 6, 1`. Latihan: lanjutkan hingga Baris 8 (`1, 8, 28, 56, 70, 56, 28, 8, 1`) dan cek jumlahnya $256 = 2^8$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat entri bilangan bulat taknegatif; perluasan segitiga ke indeks negatif tidak dibahas pada buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyediakan tabel visual bagi teorema binomial (Bab 4) dan bukti identitas Pascal (Bab 7) [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Memulai penomoran baris dari $1$ sehingga baris `1, 3, 3, 1` keliru dianggap berkorespondensi dengan $(x+y)^4$.</p>
  </details>
  <details>
  <summary><h3>B. Membaca tepi dan entri interior segitiga</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku kolom tetap kecil ($k=0,1,2$) dari entri tengah baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa kolom $k=0$ konstan $1$, kolom $k=1$ berupa bilangan asli, dan kolom $k=2$ berupa bilangan segitiga.</p>
  <h4>Poin bahasan</h4><p>Barisan konstan $1,1,1,\dots$; barisan linear $1,2,3,4,\dots$; barisan kuadratik bilangan segitiga $1,3,6,10,15,\dots$; barisan tetrahedral pada kolom $k=3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan segitiga ke-$m$ adalah $t_m = \frac{m(m+1)}{2} = \binom{m+1}{2}$; bilangan tetrahedral adalah $\binom{m+2}{3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membaca nilai di kolom tetap $k$: catat indeks baris $n \ge k$, lalu gunakan rumus eksplisit $k=1: n$, $k=2: n(n-1)/2$, $k=3: n(n-1)(n-2)/6$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kolom $k=2$, baris $n=6$ memberi $T(6,2) = \frac{6 \cdot 5}{2} = 15$, yang sama dengan bilangan segitiga ke-$5$ ($1+2+3+4+5=15$). Latihan: hitung $T(9,2)$ dan $T(7,3)$ tanpa menggambar sembilan baris penuh (hasil: $36$ dan $35$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau interpretasi kolom $k \le 3$; pola polinomial derajat tinggi dicatat sebagai rujukan di [S3].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri segitiga Pascal dengan rumus kombinatorial pada Bab 3 [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan segitiga ke-$n$ berada di baris $n$ kolom $2$, padahal berada di baris $n+1$ kolom $2$.</p>
  </details>
  <details>
  <summary><h3>C. Sumbu simetri dan pasangan kembar</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat cermin kiri-kanan segitiga untuk memangkas perhitungan menjadi setengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi entri kembar di tiap baris dan membuktikan keberadaannya melalui pembalikan urutan penjumlahan.</p>
  <h4>Poin bahasan</h4><p>Simetri horizontal $T(n,k) = T(n,n-k)$; perbedaan baris genap (memiliki satu entri puncak tengah) dan baris ganjil (memiliki dua entri puncak kembar).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada baris genap $n=2m$, puncak tunggal berada di $k=m$; pada baris ganjil $n=2m+1$, dua puncak sama besar berada di $k=m$ dan $k=m+1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $k \gt n/2$, ganti $k$ dengan $n-k$ sebelum mencari atau menghitung nilainya. Verifikasi: jumlah indeks pasangan selalu tepat $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baris $n=8$: $T(8,6) = T(8,2) = 28$, dan puncak tunggalnya $T(8,4) = 70$. Pada baris $n=7$: dua puncak kembar adalah $T(7,3) = T(7,4) = 35$. Latihan: sederhanakan pencarian $T(12,9)$ menjadi $T(12,3) = 220$.</p>
  <h4>Batas Cakupan</h4><p>Simetri berlaku bagi koefisien binomial $(x+y)^n$; saat $x$ dan $y$ memiliki koefisien numerik berbeda (misal $2x+3y$), suku akhirnya tidak lagi simetris.</p>
  <h4>Keterkaitan</h4><p>Diperkuat bukti faktorial dan kombinatorial pada Bab 3 dan Bab 11 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua suku terakhir dan pertama sama besar untuk $(2x+y)^4$ hanya karena koefisien binomialnya simetris.</p>
  </details>
  <details>
  <summary><h3>D. Pola jumlah baris dan kaitannya dengan pangkat dua</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah seluruh entri pada setiap baris dan mengamati penggandaan tiap langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa jumlah entri baris ke-$n$ selalu tepat dua kali jumlah baris ke-$(n-1)$.</p>
  <h4>Poin bahasan</h4><p>Pola $1, 2, 4, 8, 16, 32, \dots$; mekanisme sumbangan ganda: setiap entri baris $n-1$ ditambahkan dua kali ke baris $n$ (sekali ke kiri bawah, sekali ke kanan bawah).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah baris ke-$n$ ditulis $R_n = \sum_{k=0}^{n} T(n,k)$ dengan nilai awal $R_0 = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekurensi: $R_n = 2R_{n-1}$ untuk $n \ge 1$, yang menghasilkan rumus tertutup $R_n = 2^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris 5 (`1, 5, 10, 10, 5, 1`) berjumlah $1+5+10+10+5+1 = 32 = 2^5$, tepat dua kali jumlah baris 4 ($1+4+6+4+1 = 16$). Latihan: periksa apakah baris `1, 7, 21, 35, 35, 21, 7, 1` memenuhi $R_7 = 128 = 2^7$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau jumlah tak berbobot; jumlah dengan tanda bergantian ditangani khusus di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Versi aljabar dan kombinatorial formal identitas ini diselesaikan pada Bab 9 [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menulis jumlah baris ke-$n$ sebagai $2^{n-1}$ karena salah memulai indeks baris dari $1$.</p>
  </details>
  <details>
  <summary><h3>E. Diagonal tongkat hoki dan jejak penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali identitas penjumlahan diagonal yang membentuk pola batang dan mata tongkat hoki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah entri sepanjang diagonal segitiga Pascal menggunakan satu entri berbelok di baris berikutnya.</p>
  <h4>Poin bahasan</h4><p>Pola penjumlahan diagonal mulai dari tepi $T(r,r)$ hingga $T(n,r)$ sama dengan $T(n+1,r+1)$; penafsiran visual sebagai tongkat hoki (hockey-stick identity).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat $0 \le r \le n$, diagonal miring kanan berisi $T(r,r), T(r+1,r), \dots, T(n,r)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas: $\sum_{i=r}^{n} \binom{i}{r} = \binom{n+1}{r+1}$. Dapat dicek dengan menerapkan aturan Pascal berulang (efek teleskopik).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $r=2, n=5$: $\binom{2}{2} + \binom{3}{2} + \binom{4}{2} + \binom{5}{2} = 1 + 3 + 6 + 10 = 20 = \binom{6}{3}$. Latihan: hitung $\binom{3}{3} + \binom{4}{3} + \binom{5}{3} + \binom{6}{3}$ menggunakan tongkat hoki (hasil: $\binom{7}{4} = 35$).</p>
  <h4>Batas Cakupan</h4><p>Syarat mutlak adalah diagonal dimulai tepat dari tepi segitiga ($i=r$); bila terpotong di tengah, hasilnya berupa selisih dua koefisien binomial.</p>
  <h4>Keterkaitan</h4><p>Memperdalam manipulasi diagonal yang dibahas formal di Bab 7 dan [S3] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\binom{n+1}{r+1}$ pada penjumlahan yang tidak dimulai dari $i=r$ sehingga kehilangan suku awal.</p>
  </details>
  <details>
  <summary><h3>F. Paritas entri dan pengenalan pola Sierpinski</h3></summary>
  <p><strong>Catatan:</strong> Menandai entri ganjil dan genap pada segitiga Pascal untuk melihat keteraturan modular sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu entri baris kecil ganjil atau genap serta mengenali baris yang seluruh entrinya ganjil.</p>
  <h4>Poin bahasan</h4><p>Pewarnaan modulo 2 pada baris $0$ sampai $15$; pengamatan bahwa baris $n = 2^m - 1$ seluruhnya ganjil; kaitan dengan penjumlahan modulo 2 ($1+1 \equiv 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Paritas $T(n,k) \bmod 2 \in \{0,1\}$; $1$ menandakan ganjil dan $0$ menandakan genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rekurensi $T(n,k) \equiv T(n-1,k-1) + T(n-1,k) \pmod 2$ untuk mengisi tabel paritas cepat tanpa menghitung bilangan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris 0: `1`; Baris 1: `1,1`; Baris 2: `1,0,1`; Baris 3: `1,1,1,1` ($n=2^2-1$, semua ganjil); Baris 4: `1,0,0,0,1`. Latihan: buat tabel paritas baris 5 sampai 7 dan buktikan baris 7 seluruhnya ganjil.</p>
  <h4>Batas Cakupan</h4><p>Teorema Lucas umum untuk modulo prima $p$ tidak dibuktikan secara lengkap; bahasan dibatasi pada pengamatan visual modulo $2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan pengayaan pola dalam segitiga sebelum beralih ke teori bilangan lanjut dan [S3] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh entri pada baris ganjil pasti ganjil (counterexample: baris 5 memiliki entri $10$ yang genap).</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Koefisien binomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan definisi formal koefisien binomial $\binom{n}{k}$, sifat-sifat dasarnya, teknik penyederhanaan faktorial, dan batas konvensi indeks.</p>
  <details>
  <summary><h3>A. Definisi faktorial dan notasi baku</h3></summary>
  <p><strong>Catatan:</strong> Memahami definisi $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ dan penyetaraan notasi antar-literatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\binom{n}{k}$ memakai faktorial serta menerjemahkan notasi $C(n,k)$, $_nC_k$, dan $\binom{n}{k}$ secara setara.</p>
  <h4>Poin bahasan</h4><p>Arti kombinatorial banyak subhimpunan $k$-elemen; derivasi pembagian permutasi $P(n,k)$ oleh $k!$; ekuivalensi notasi dalam buku teks diskrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n,k \in \mathbb{Z}$ dengan $0 \le k \le n$, $\binom{n}{k} = \frac{n!}{k!(n-k)!}$, di mana $0! = 1$ dan $m! = \prod_{j=1}^{m} j$ untuk $m \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah efisien: (1) tulis pembilang sebagai hasil kali menurun $k$ faktor dari $n$; (2) bagi dengan $k!$; (3) coret faktor persekutuan sebelum mengalikan agar angka tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $\binom{10}{3} = \frac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 10 \cdot 3 \cdot 4 = 120$. Latihan: evaluasi $\binom{11}{4}$ dengan pencoretan (hasil: $\frac{11\cdot 10\cdot 9\cdot 8}{24} = 330$).</p>
  <h4>Batas Cakupan</h4><p>Rumus faktorial hanya dipakai untuk $n$ bulat taknegatif; koefisien binomial diperumum untuk $n \in \mathbb{R}$ tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti perhitungan kombinasi pada Buku 05 dan menjadi fondasi Bab 4 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $\binom{n}{k} = \frac{n!}{(n-k)!}$ (melupakan faktor $k!$) sehingga menghasilkan permutasi alih-alih kombinasi.</p>
  </details>
  <details>
  <summary><h3>B. Kasus khusus indeks batas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cepat $\binom{n}{0}$, $\binom{n}{n}$, $\binom{n}{1}$, dan $\binom{n}{n-1}$ tanpa perhitungan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan langsung nilai empat kasus tepi koefisien binomial beserta alasan kombinatorialnya.</p>
  <h4>Poin bahasan</h4><p>Satu cara memilih himpunan kosong; satu cara memilih seluruh himpunan; $n$ cara memilih satu elemen atau menyisakan satu elemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $n \in \mathbb{Z}_{\ge 0}$: $\binom{n}{0} = \binom{n}{n} = 1$; untuk $n \ge 1$: $\binom{n}{1} = \binom{n}{n-1} = n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan langsung dengan definisi faktorial: $\binom{n}{0} = \frac{n!}{0!n!} = 1$, $\binom{n}{1} = \frac{n!}{1!(n-1)!} = n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=25$: $\binom{25}{0}=1$, $\binom{25}{1}=25$, $\binom{25}{24}=25$, $\binom{25}{25}=1$. Latihan: sederhanakan ekspresi $\binom{m}{0} + \binom{m}{1} + \binom{m}{m-1} + \binom{m}{m}$ untuk $m \ge 2$ (hasil: $2m+2$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk $n \ge 0$ (untuk $n=0$, $\binom{0}{1}$ dan $\binom{0}{-1}$ bernilai $0$, bukan $0$).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan koefisien suku awal dan akhir ekspansi pada Bab 4 serta Bab 5 [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\binom{n}{0} = 0$ karena mengira memilih nol objek tidak menghasilkan pilihan apa pun.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi nol di luar rentang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan $\binom{n}{k}=0$ saat $k \lt 0$ atau $k \gt n$ untuk memuluskan penulisan identitas sigma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan konvensi $\binom{n}{k}=0$ saat batas indeks melampaui $[0,n]$ agar tidak terjadi pembagian nol maupun kesalahan batas sigma.</p>
  <h4>Poin bahasan</h4><p>Alasan kombinatorial (mustahil memilih lebih dari $n$ objek atau kurang dari nol objek); manfaat aljabar pada pembuktian identitas Pascal dan Vandermonde.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \in \mathbb{Z}_{\ge 0}$ dan $k \in \mathbb{Z}$: jika $k \lt 0$ atau $k \gt n$, ditetapkan $\binom{n}{k} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mengevaluasi jumlahan $\sum_{k=a}^{b} \binom{n}{k}$, pangkas rentang indeks efektif menjadi $[\max(a,0), \min(b,n)]$ sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi $\sum_{k=-1}^{5} \binom{3}{k}$: suku $k=-1, 4, 5$ bernilai $0$, sehingga jumlahnya $\binom{3}{0}+\binom{3}{1}+\binom{3}{2}+\binom{3}{3} = 1+3+3+1 = 8$. Latihan: tentukan nilai $\binom{4}{6}$ dan $\binom{4}{-2}$ (keduanya $0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk $n$ bulat taknegatif; definisi faktorial negatif tidak terdefinisi.</p>
  <h4>Keterkaitan</h4><p>Krusiall untuk menghindari pengecualian batas pada Bab 7 (Pascal) dan Bab 8 (Vandermonde) [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung $(-2)!$ saat menghadapi $\binom{4}{-2}$ alih-alih langsung memakai konvensi $0$.</p>
  </details>
  <details>
  <summary><h3>D. Sifat simetri dan rasio berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien berdekatan dengan cepat menggunakan rasio $\binom{n}{k+1}/\binom{n}{k}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh baris $\binom{n}{k}$ secara bertahap dengan mengalikan rasio $(n-k)/(k+1)$ serta menentukan nilai maksimum baris.</p>
  <h4>Poin bahasan</h4><p>Bukti aljabar $\binom{n}{k} = \binom{n}{n-k}$; penurunan rasio berurutan $\binom{n}{k+1} = \frac{n-k}{k+1}\binom{n}{k}$; sifat unimodalitas baris koefisien binomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio langkah ke kanan $r_k = \frac{n-k}{k+1}$ untuk $0 \le k \le n-1$. Nilai $r_k \gt 1$ saat $k \lt (n-1)/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari $\binom{n}{0}=1$. Iterasi: kalikan nilai sebelumnya dengan $\frac{n-k}{k+1}$. Puncak maksimum dicapai pada $k = \lfloor n/2 \rfloor$ (dan $\lceil n/2 \rceil$ bila $n$ ganjil).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=6$: mulai $1$; $k=0: 1 \cdot 6/1 = 6$; $k=1: 6 \cdot 5/2 = 15$; $k=2: 15 \cdot 4/3 = 20$. Dengan simetri diperoleh `1, 6, 15, 20, 15, 6, 1`. Latihan: bangkitkan baris $n=9$ hingga puncak (`1, 9, 36, 84, 126`) memakai rasio berurutan.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk koefisien binomial murni; rasio suku pada $(ax+by)^n$ harus turut mengalikan faktor $b/a$.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali saat mencari suku terbesar pada Bab 6 dan komputasi efisien [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Mengira puncak maksimum selalu tunggal atau keliru menulis rasio sebagai $\frac{n-k+1}{k+1}$.</p>
  </details>
  <details>
  <summary><h3>E. Penyederhanaan ekspresi rasio dan persamaan binomial</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan sederhana yang memuat $\binom{n}{k}$ dengan syarat domain ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan pecahan koefisien binomial dan menyelesaikan persamaan untuk variabel $n$ atau $k$ dengan memeriksa syarat validitas.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan $\binom{n}{k}/\binom{n-1}{k-1} = n/k$; penyelesaian persamaan $\binom{n}{2} = c$ menjadi persamaan kuadrat; pemeriksaan akar bulat taknegatif dan $n \ge k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain penyelesaian persamaan mengharuskan $n, k \in \mathbb{Z}$ dan $0 \le k \le n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis syarat domain; (2) ubah koefisien menjadi ekspresi polinomial atau rasio faktorial; (3) selesaikan persamaan aljabar; (4) eliminasi akar negatif atau melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan $\binom{n}{2} = 45$ dengan $n \ge 2$: $\frac{n(n-1)}{2} = 45 \implies n^2 - n - 90 = 0 \implies (n-10)(n+9) = 0$. Karena $n \ge 2$, maka $n = 10$. Latihan: selesaikan $\binom{n}{2} = 2\binom{n}{1}$ untuk $n \ge 2$ (hasil: $n = 5$).</p>
  <h4>Batas Cakupan</h4><p>Persamaan yang menghasilkan polinomial derajat $\ge 3$ diselesaikan melalui faktorisasi rasional atau uji nilai bulat kecil.</p>
  <h4>Keterkaitan</h4><p>Melatih manipulasi aljabar koefisien yang dipakai di Bab 7 dan Bab 8 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan akar negatif $n=-9$ atau membagi kedua ruas oleh $n$ tanpa memastikan $n \ne 0$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Teorema binomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan Teorema Binomial secara formal, membuktikannya dengan dua pendekatan (kombinatorial dan induksi), serta melatih substitusi variabel negatif dan kompleks.</p>
  <details>
  <summary><h3>A. Pernyataan formal teorema binomial</h3></summary>
  <p><strong>Catatan:</strong> Memahami notasi sigma lengkap untuk $(x+y)^n$ beserta syarat pangkat dan domain variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan Teorema Binomial dalam bentuk sigma dengan indeks naik ($y^k$) maupun indeks turun ($x^k$) secara ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Dua bentuk penulisan ekuivalen via substitusi $j = n-k$; syarat $n \in \mathbb{Z}_{\ge 0}$; berlaku bagi $x, y$ yang saling komutatif ($xy = yx$).</p>
  <h4>Definisi &amp; notasi</h4><p>$(x+y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k = \sum_{j=0}^{n} \binom{n}{j} x^j y^{n-j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengekspansi: (1) identifikasi suku pertama $x$, suku kedua $y$, dan pangkat $n$; (2) jalankan $k$ dari $0$ hingga $n$; (3) hitung $\binom{n}{k}$, pangkat $x^{n-k}$, dan pangkat $y^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ekspansi $(x+y)^5 = \sum_{k=0}^5 \binom{5}{k}x^{5-k}y^k = x^5 + 5x^4y + 10x^3y^2 + 10x^2y^3 + 5xy^4 + y^5$. Latihan: tulis $(a+b)^6$ dalam bentuk sigma dan jabarkan seluruh $7$ sukunya.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk $n$ bulat taknegatif; deret binomial Newton untuk pangkat negatif atau pecahan tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1 sampai Bab 3 dan membuka Bab 5 serta Bab 6 [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menulis batas atas sigma sampai $n-1$ atau menukar urutan eksponen tanpa menyesuaikan pasangan koefisien.</p>
  </details>
  <details>
  <summary><h3>B. Bukti kombinatorial teorema binomial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa koefisien $x^{n-k}y^k$ tepat bernilai $\binom{n}{k}$ lewat penghitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti kombinatorial Teorema Binomial dengan argumen pemilihan faktor.</p>
  <h4>Poin bahasan</h4><p>Menulis $(x+y)^n$ sebagai perkalian $n$ faktor identik; membentuk monomial dengan memilih $x$ atau $y$ dari tiap faktor; mengelompokkan monomial identik dengan $k$ pilihan $y$.</p>
  <h4>Definisi &amp; notasi</h4><p>Misalkan $F_1, \dots, F_n$ masing-masing adalah $(x+y)$. Setiap string pilihan di $\{x,y\}^n$ dengan bobot $k$ (banyak $y$) berkorespondensi bijektif dengan subhimpunan berukuran $k$ dari $\{1,\dots,n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerangka bukti 3 langkah: (1) nyatakan ekspansi sebagai jumlahan atas semua $2^n$ pilihan; (2) tunjukkan sifat komutatif menyatukan semua pilihan berbobot $k$ menjadi $x^{n-k}y^k$; (3) simpulkan banyaknya adalah $\binom{n}{k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x+y)^4$, kata `yxyx` dan `xxyy` sama-sama menghasilkan $x^2y^2$ karena $xy = yx$; ada $\binom{4}{2} = 6$ kata demikian. Latihan: tuliskan bukti kombinatorial lengkap untuk kasus khusus koefisien $x^3y^2$ pada $(x+y)^5$.</p>
  <h4>Batas Cakupan</h4><p>Bukti mengandaikan perkalian komutatif; pada matriks tak-komutatif $AB \ne BA$, $(A+B)^2 = A^2 + AB + BA + B^2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh perdana metode bukti hitung ganda yang diperdalam di Bab 11 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah circular ("karena koefisiennya koefisien binomial") tanpa memetakan pilihan faktor ke subhimpunan indeks.</p>
  </details>
  <details>
  <summary><h3>C. Bukti melalui induksi matematika</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Teorema Binomial secara aljabar menggunakan basis $n=0$ dan identitas Pascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan langkah induksi dari $n$ ke $n+1$ dengan menggeser indeks sigma dan memakai identitas Pascal.</p>
  <h4>Poin bahasan</h4><p>Basis induksi $n=0$; hipotesis induksi untuk $n$; perkalian $(x+y)\sum_{k=0}^n \binom{n}{k}x^{n-k}y^k$; pergeseran indeks $m = k+1$; penyatuan suku via identitas Pascal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan $P(n): (x+y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah induksi: pisahkan suku $x^{n+1}$ dan $y^{n+1}$; gabungkan dua jumlahan untuk $1 \le k \le n$ menjadi $\sum_{k=1}^{n} \left[\binom{n}{k} + \binom{n}{k-1}\right] x^{n+1-k}y^k$; terapkan $\binom{n}{k}+\binom{n}{k-1} = \binom{n+1}{k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi transisi $n=2 \to n=3$: $(x+y)(x^2+2xy+y^2) = x^3 + (2+1)x^2y + (1+2)xy^2 + y^3 = x^3+3x^2y+3xy^2+y^3$. Latihan: lengkapi detail pergeseran indeks dari $\sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^{k+1}$ menjadi $\sum_{j=1}^{n+1} \binom{n}{j-1} x^{n+1-j} y^j$.</p>
  <h4>Batas Cakupan</h4><p>Induksi pada buku ini terbatas untuk $n \in \mathbb{Z}_{\ge 0}$; perluasan ke $n \in \mathbb{Z}_{\lt 0}$ memerlukan deret takhingga.</p>
  <h4>Keterkaitan</h4><p>Menggunakan identitas Pascal secara formal yang dibuktikan terpisah di Bab 7 [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Lupa menyesuaikan batas bawah dan atas sigma saat melakukan pergeseran indeks $j = k+1$.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi selisih binomial $(x-y)^n$</h3></summary>
  <p><strong>Catatan:</strong> Menangani tanda negatif secara konsisten melalui substitusi $y \mapsto -y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan $(x-y)^n$ dengan pola tanda bergantian $(-1)^k$ tanpa kehilangan tanda pada pangkat ganjil.</p>
  <h4>Poin bahasan</h4><p>Substitusi $(x+(-y))^n$; faktor $(-1)^k$ bernilai $+1$ untuk $k$ genap dan $-1$ untuk $k$ ganjil; uji cepat substitusi $x=1, y=1$ menghasilkan $0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$(x-y)^n = \sum_{k=0}^{n} \binom{n}{k} (-1)^k x^{n-k} y^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis suku dengan $x^{n-k}y^k$ positif; (2) kalikan tiap suku dengan $(-1)^k$; (3) periksa bahwa suku pertama selalu positif dan tanda berganti setiap kenaikan derajat $y$.</p>
  <h4>Contoh &amp; latihan</h4><p>$(a-b)^4 = a^4 - 4a^3b + 6a^2b^2 - 4ab^3 + b^4$. Uji dengan $a=3, b=1$: $(3-1)^4 = 16$, sedangkan $81 - 108 + 54 - 12 + 1 = 16$. Latihan: ekspansi $(2p-q)^4$ (hasil: $16p^4 - 32p^3q + 24p^2q^2 - 8pq^3 + q^4$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk selisih dua suku; ekspansi $(x-y-z)^n$ masuk ranah multinomial Buku 08.</p>
  <h4>Keterkaitan</h4><p>Substitusi $x=1, y=1$ pada $(x-y)^n$ menjadi dasar langsung Bab 10 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $(-y)^k = -y^k$ untuk semua $k$, padahal saat $k$ genap hasilnya $+y^k$.</p>
  </details>
  <details>
  <summary><h3>E. Substitusi suku berpangkat dan konstanta numerik</h3></summary>
  <p><strong>Catatan:</strong> Mengekspansi binomial seperti $(2x + 3)^n$ atau $(x^2 - 1/x)^n$ dengan disiplin kurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti $x$ dan $y$ pada teorema binomial dengan ekspresi monomial berpangkat atau pecahan tanpa mencampur koefisien dengan pangkat.</p>
  <h4>Poin bahasan</h4><p>Penggunaan kurung pelindung $(ax)^{n-k} = a^{n-k}x^{n-k}$; penyederhanaan eksponen negatif atau pecahan; pendekatan numerik $(100+2)^3$ dengan teorema binomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $(ax+by)^n$, setiap suku berpola $\binom{n}{k} a^{n-k} b^k x^{n-k} y^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) definisikan $U = ax$ dan $V = by$; (2) terapkan $\sum_{k=0}^n \binom{n}{k} U^{n-k} V^k$; (3) distribusikan pangkat ke konstanta dan variabel secara terpisah; (4) gabungkan faktor numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $102^3 = (100+2)^3 = 100^3 + 3(100^2)(2) + 3(100)(2^2) + 2^3 = 1{.}000{.}000 + 60{.}000 + 1{.}200 + 8 = 1{.}061{.}208$. Latihan: uraikan $(3x-2)^3$ menjadi $27x^3 - 54x^2 + 36x - 8$ dan uji pada $x=1$ ($1 = 27-54+36-8$).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi deret takhingga seperti $(1+0.01)^{1/2}$ berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting ke pencarian suku tertentu pada Bab 5 dan Bab 6 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $(2x)^3 = 2x^3$ karena lupa memangkatkan konstanta $2$ menjadi $8$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Suku umum ekspansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhatian pada rumus suku ke-$(k+1)$ agar pembaca dapat langsung melompat ke suku mana pun tanpa menjabarkan seluruh ekspansi.</p>
  <details>
  <summary><h3>A. Rumus suku umum dan indeks ke-$(k+1)$</h3></summary>
  <p><strong>Catatan:</strong> Membedakan nomor urut suku $r$ dari indeks eksponen $k = r-1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan mengevaluasi suku ke-$r$ dari $(x+y)^n$ dengan benar menggunakan $T_{k+1} = \binom{n}{k} x^{n-k} y^k$.</p>
  <h4>Poin bahasan</h4><p>Alasan indeks dimulai dari $k=0$ sehingga suku pertama adalah $T_1$ ($k=0$); hubungan urutan suku $r$ dan indeks $k=r-1$; susunan derajat menurun pada $x$ dan menaik pada $y$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $0 \le k \le n$, suku ke-$(k+1)$ adalah $T_{k+1} = \binom{n}{k} x^{n-k} y^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jika diminta suku ke-$r$, tetapkan $k = r-1$; (2) periksa $0 \le k \le n$; (3) substitusi $k$ ke rumus $T_{k+1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Suku ke-$4$ dari $(x+2y)^7$ memiliki $k = 4-1 = 3$: $T_4 = \binom{7}{3} x^{4} (2y)^3 = 35 \cdot 8 x^4 y^3 = 280 x^4 y^3$. Latihan: cari suku ke-$5$ dari $(a-3b)^6$ (hasil: $T_5 = \binom{6}{4} a^2 (-3b)^4 = 15 \cdot 81 a^2 b^4 = 1215 a^2 b^4$).</p>
  <h4>Batas Cakupan</h4><p>Urutan suku mengasumsikan penulisan standar $(x+y)^n$ dengan pangkat $x$ menurun; jika urutan dibalik $(y+x)^n$, suku ke-$r$ berbeda.</p>
  <h4>Keterkaitan</h4><p>Menurunkan alat langsung bagi pencarian suku tengah, bebas variabel, dan koefisien spesifik di Bab 6 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $k=4$ untuk mencari suku ke-$4$, sehingga memperoleh suku ke-$5$.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan suku tengah pada pangkat genap dan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menemukan satu suku tengah untuk $n$ genap dan dua suku tengah untuk $n$ ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi posisi serta menghitung nilai tepat suku tengah dari $(x+y)^n$ berdasarkan paritas $n$.</p>
  <h4>Poin bahasan</h4><p>Jumlah total suku adalah $n+1$: ganjil saat $n$ genap (satu suku tengah), genap saat $n$ ganjil (dua suku tengah).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $n=2m$: suku tengah tunggal adalah $T_{m+1}$ ($k=m$). Jika $n=2m+1$: dua suku tengah adalah $T_{m+1}$ ($k=m$) dan $T_{m+2}$ ($k=m+1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek paritas $n$: bila genap, $k=n/2$; bila ganjil, $k=(n-1)/2$ dan $k=(n+1)/2$. Evaluasi $T_{k+1}$ masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x+y)^8$, $n$ genap sehingga $k=4$: $T_5 = \binom{8}{4}x^4y^4 = 70x^4y^4$. Pada $(2x-1)^7$, dua suku tengah berada di $k=3$ dan $k=4$: $T_4 = \binom{7}{3}(2x)^4(-1)^3 = -560x^4$ dan $T_5 = \binom{7}{4}(2x)^3(-1)^4 = 280x^3$. Latihan: tentukan suku tengah dari $(a+3b)^6$ (hasil: $540a^3b^3$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas suku tengah berdasarkan posisi urutan indeks, bukan suku bernilai numerik terbesar (lihat Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti sifat puncak baris segitiga Pascal di Bab 2.C [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua suku tengah pada $(2x-1)^7$ selalu memiliki koefisien numerik yang sama besar.</p>
  </details>
  <details>
  <summary><h3>C. Suku konstan (bebas variabel)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai indeks $k$ yang membuat pangkat total variabel tepat nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecahkan persamaan pangkat untuk menemukan apakah suku konstan ada dalam ekspansi $(x^p + c x^{-q})^n$ serta menghitung nilainya.</p>
  <h4>Poin bahasan</h4><p>Penyusunan persamaan eksponen $(n-k)p - kq = 0$; syarat keberadaan solusi $k \in \mathbb{Z}$ dan $0 \le k \le n$; kasus tidak adanya suku konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku bebas $x$ adalah suku yang eksponen bersih $x$-nya sama dengan $0$, yaitu $k = \frac{np}{p+q}$ (untuk $p+q \ne 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis eksponen $x$ pada $T_{k+1}$; (2) samakan dengan $0$ dan cari $k$; (3) jika $k$ pecahan atau di luar $[0,n]$, simpulkan koefisien suku konstan adalah $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x^2 + \frac{1}{x})^9$: eksponen $x$ adalah $2(9-k) - k = 18 - 3k = 0 \implies k = 6$. Jadi suku konstan adalah $T_7 = \binom{9}{6} = 84$. Latihan: cek apakah $(x^2 + \frac{1}{x})^7$ memiliki suku konstan ($14-3k=0$ tak punya solusi bulat, sehingga koefisiennya $0$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada binomial satu variabel berpangkat rasional/bulat sehingga persamaan eksponen linear dalam $k$.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke target eksponen sembarang $m$ pada Bab 6 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Membulatkan nilai $k$ pecahan ke bilangan bulat terdekat alih-alih menyimpulkan suku konstan tidak ada.</p>
  </details>
  <details>
  <summary><h3>D. Suku dari akhir ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi indeks suku ke-$r$ dari belakang menjadi indeks $k$ standar dari depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung suku ke-$r$ dari akhir $(x+y)^n$ baik melalui konversi indeks maupun membalik posisi $(y+x)^n$.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan suku ke-$r$ dari belakang $(x+y)^n$ dengan suku ke-$r$ dari depan $(y+x)^n$; rumus konversi $k = n - r + 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku terakhir ($r=1$) bersesuaian dengan $k=n$; suku ke-$r$ dari belakang bersesuaian dengan $k = n - r + 1$ untuk $1 \le r \le n+1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode cepat: tukar posisi kedua suku menjadi $(y+x)^n$, lalu hitung $T_r$ menggunakan $k = r-1$. Pastikan tanda negatif tetap melekat pada suku yang bertanda minus.</p>
  <h4>Contoh &amp; latihan</h4><p>Suku ke-$3$ dari belakang pada $(2x-y)^6$: tukar menjadi $(-y+2x)^6$ dan ambil $k=2$: $\binom{6}{2}(-y)^4(2x)^2 = 15 \cdot 4 x^2 y^4 = 60 x^2 y^4$. Latihan: hitung suku ke-$4$ dari belakang pada $(a+2b)^8$ (hasil: $k=5$, $\binom{8}{5}a^3(2b)^5 = 1792 a^3 b^5$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk ekspansi baku yang disusun menurut eksponen $x$ menurun.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat simetri $\binom{n}{n-r+1} = \binom{n}{r-1}$ dari Bab 3 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $k = n - r$ alih-alih $k = n - r + 1$ saat mengonversi dari akhir.</p>
  </details>
  <details>
  <summary><h3>E. Suku dengan pangkat variabel gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan suku umum pada ekspansi dua variabel berbeda dengan pangkat awal tak-satuan seperti $(2x^2 - 3y^3)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan koefisien numerik, tanda, dan pangkat masing-masing variabel pada suku umum ekspansi majemuk.</p>
  <h4>Poin bahasan</h4><p>Struktur tiga lapis dalam $T_{k+1}$: lapis tanda $(-1)^k$, lapis koefisien $\binom{n}{k} a^{n-k} b^k$, dan lapis variabel $x^{p(n-k)} y^{qk}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $(ax^p + by^q)^n$, $T_{k+1} = \binom{n}{k} a^{n-k} b^k x^{p(n-k)} y^{qk}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) petakan nilai $a, b, p, q, n$; (2) tentukan $k$ dari salah satu syarat eksponen; (3) periksa konsistensi eksponen variabel kedua; (4) hitung lapis numerik terpisah dari variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(2x^2 - 3y)^5$, cari suku yang memuat $x^6 y^2$: $2(5-k)=6 \implies k=2$, cocok dengan $y^2$. Suku adalah $\binom{5}{2} 2^3 (-3)^2 x^6 y^2 = 10 \cdot 8 \cdot 9 x^6 y^2 = 720 x^6 y^2$. Latihan: cek apakah ada suku $x^5 y^3$ pada ekspansi yang sama (tidak ada karena eksponen $x$ selalu genap).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua suku; perluasan ke tiga suku seperti $(x+y+z)^n$ ditangani di Buku 08 (Multinomial).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi soal ekstraksi koefisien lanjut di Bab 6 [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menghitung koefisien tanpa memverifikasi apakah eksponen kedua variabel konsisten pada nilai $k$ yang sama.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Koefisien suku tertentu</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik mengekstraksi koefisien target dari satu binomial maupun hasil kali dua ekspansi, serta menemukan suku bernilai numerik terbesar.</p>
  <details>
  <summary><h3>A. Ekstraksi koefisien target eksponen $x^m$</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan persamaan eksponen untuk mengekstrak koefisien $x^m$ secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan koefisien $x^m$ dalam $(ax^p + bx^q)^n$ tanpa menjabarkan seluruh suku ekspansi.</p>
  <h4>Poin bahasan</h4><p>Penyusunan persamaan linear $p(n-k) + qk = m$; syarat keberadaan $k \in \{0,1,\dots,n\}$; pembedaan koefisien numerik dari seluruh suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi ekstraksi $[x^m]P(x)$ menyatakan koefisien dari $x^m$ pada polinomial $P(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis $T_{k+1} = \binom{n}{k} a^{n-k} b^k x^{p(n-k)+qk}$; (2) selesaikan $k = \frac{m - pn}{q - p}$ (untuk $q \ne p$); (3) bila $k$ bulat dalam $[0,n]$, hitung $\binom{n}{k} a^{n-k} b^k$; bila tidak, hasilnya $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari $[x^{11}](x^2 - 2x)^7$: $2(7-k)+k = 14-k = 11 \implies k = 3$. Koefisiennya $\binom{7}{3}(1)^4(-2)^3 = 35(-8) = -280$. Latihan: tentukan $[x^5](2x^2 + 3/x)^7$ ($14-3k=5 \implies k=3$; hasil: $\binom{7}{3} 2^4 3^3 = 35 \cdot 16 \cdot 27 = 15{.}120$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk eksponen $p \ne q$ sehingga persamaan linear menghasilkan paling banyak satu solusi $k$.</p>
  <h4>Keterkaitan</h4><p>Meneruskan penggunaan suku umum Bab 5 dan menyiapkan masalah perkalian dua binomial pada subbab berikutnya [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyertakan variabel $x^m$ ketika soal hanya meminta koefisien numerik, atau keliru menghitung tanda $(-2)^3$.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien dalam hasil kali dua binomial</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan suku-suku berpasangan dari $(a+bx)^m(c+dx)^n$ agar total eksponen tepat $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $[x^t]P(x)Q(x)$ dengan menjumlahkan seluruh pasangan indeks $(i,j)$ yang memenuhi $i+j=t$.</p>
  <h4>Poin bahasan</h4><p>Konvolusi diskret dua polinomial; pembatasan rentang indeks $0 \le i \le m$ dan $0 \le j \le n$; pencatatan pasangan dalam tabel sistematis.</p>
  <h4>Definisi &amp; notasi</h4><p>$[x^t]\bigl(P(x)Q(x)\bigr) = \sum_{i+j=t} ([x^i]P(x))([x^j]Q(x))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) daftar semua pasangan bilangan bulat taknegatif $(i,j)$ dengan $i+j=t$, $i \le m$, $j \le n$; (2) hitung koefisien tiap faktor untuk pasangan tersebut; (3) kalikan per pasangan dan jumlahkan seluruh hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari $[x^3](1+2x)^4(1-x)^5$: pasangan $(i,j)$ adalah $(0,3),(1,2),(2,1),(3,0)$. Nilai masing-masing: $1\cdot(-10) + 8\cdot 10 + 24\cdot(-5) + 32\cdot 1 = -10 + 80 - 120 + 32 = -18$. Latihan: hitung $[x^2](1+x)^3(1+2x)^4$ (hasil: $1\cdot 24 + 3\cdot 8 + 3\cdot 1 = 51$).</p>
  <h4>Batas Cakupan</h4><p>Hasil kali dibatasi pada dua faktor binomial; konvolusi banyak faktor mengarah ke fungsi pembangkit pada rumpun berikutnya.</p>
  <h4>Keterkaitan</h4><p>Pola konvolusi ini menjadi akar langsung identitas Vandermonde di Bab 8 [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa salah satu pasangan indeks seperti $(0,t)$ atau $(t,0)$ saat membuat daftar konvolusi.</p>
  </details>
  <details>
  <summary><h3>C. Koefisien dalam hasil kali binomial dan trinomial sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menangani ekspresi berbentuk $(c_0 + c_1 x + c_2 x^2)(a+bx)^n$ tanpa merujuk ke multinomial umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendistribusikan faktor polinomial pendek ke ekspansi binomial untuk memperoleh koefisien target.</p>
  <h4>Poin bahasan</h4><p>Distribusi langsung menjadi maksimal tiga suku ekstraksi binomial; penyelarasan pangkat $x^t, x^{t-1}, x^{t-2}$; verifikasi tanda minus pada faktor pengali.</p>
  <h4>Definisi &amp; notasi</h4><p>$[x^t]\bigl((c_0 + c_1 x + c_2 x^2)(a+bx)^n\bigr) = c_0[x^t](a+bx)^n + c_1[x^{t-1}](a+bx)^n + c_2[x^{t-2}](a+bx)^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan faktor depan menjadi konstanta pengali, lalu tarik tiga koefisien yang bersesuaian dari $(a+bx)^n$ memakai rumus $T_{k+1}$. Pastikan indeks negatif menghasilkan $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari $[x^4](2 - 3x + x^2)(1+x)^6$: hitung $2\binom{6}{4} - 3\binom{6}{3} + 1\binom{6}{2} = 2(15) - 3(20) + 15 = 30 - 60 + 15 = -15$. Latihan: tentukan $[x^3](1 + 2x^2)(1-x)^5$ (hasil: $\binom{5}{3}(-1)^3 + 2\binom{5}{1}(-1)^1 = -10 - 10 = -20$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila faktor kedua adalah binomial murni dan faktor pertama berderajat rendah eksplisit.</p>
  <h4>Keterkaitan</h4><p>Menjembatani soal koefisien lanjutan sebelum pembaca memasuki multinomial pada Buku 08 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengambil $[x^{t+1}]$ alih-alih $[x^{t-1}]$ saat mengalikan dengan $x$.</p>
  </details>
  <details>
  <summary><h3>D. Suku numerik terbesar dalam ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan indeks $k$ yang memaksimumkan nilai suku $\binom{n}{k} a^{n-k} b^k$ pada $a,b \gt 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan pertidaksamaan rasio suku berdekatan untuk mencari satu atau dua suku bernilai numerik terbesar.</p>
  <h4>Poin bahasan</h4><p>Syarat $T_{k+1} \ge T_k$ ekuivalen dengan $\frac{n-k+1}{k}\frac{b}{a} \ge 1$; interpretasi saat batas $k^*$ tepat bilangan bulat (dua suku terbesar sama besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a, b \gt 0$, ambang indeks adalah $M = \frac{(n+1)b}{a+b}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $M = \frac{(n+1)b}{a+b}$; (2) jika $M$ bukan bulat, suku terbesar tunggal pada $k = \lfloor M \rfloor$ (yaitu $T_{\lfloor M \rfloor + 1}$); (3) jika $M$ bulat, terdapat dua suku terbesar sama besar pada $k = M-1$ dan $k = M$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(1+2x)^7$ saat $x=1$ ($a=1, b=2, n=7$): $M = \frac{8 \cdot 2}{1+2} = \frac{16}{3} \approx 5{,}33$, sehingga $k=5$. Suku $T_6 = \binom{7}{5} 2^5 = 21 \cdot 32 = 672$ (cek tetangga: $T_5 = 35 \cdot 16 = 560$, $T_7 = 7 \cdot 64 = 448$). Latihan: cari suku terbesar dari $(2+3)^4$ ($M = 15/5 = 3$, jadi $k=2$ dan $k=3$ sama-sama bernilai $216$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk nilai $a, b \gt 0$; jika salah satu bernilai negatif, bandingkan nilai mutlak $|T_{k+1}|$.</p>
  <h4>Keterkaitan</h4><p>Memperluas rasio berurutan Bab 3.D ke binomial berbobot [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira suku bernilai terbesar selalu sama dengan suku tengah, padahal bobot $b \ne a$ menggeser puncak.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi koefisien dari jumlah deret binomial berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menangani jumlahan seperti $(1+x)^m + (1+x)^{m+1} + \dots + (1+x)^n$ menggunakan identitas geometris atau tongkat hoki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak $[x^k]$ dari deret berhingga pangkat binomial berurutan secara ringkas.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan langsung $[x^k]$ menghasilkan deret tongkat hoki $\sum_{i=m}^{n} \binom{i}{k}$; alternatif aljabar melalui rumus deret geometri $\frac{(1+x)^{n+1}-(1+x)^m}{x}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $0 \le k \le m \le n$, $S(x) = \sum_{i=m}^{n} (1+x)^i$ dan $[x^k]S(x) = \binom{n+1}{k+1} - \binom{m}{k+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa apakah $m \le k$ (bila ya, ganti batas bawah menjadi $k$); (2) gunakan tongkat hoki untuk menyederhanakan selisih dua koefisien binomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari $[x^3]\bigl((1+x)^3 + (1+x)^4 + \dots + (1+x)^7\bigr) = \sum_{i=3}^{7} \binom{i}{3} = \binom{8}{4} = 70$. Latihan: cari $[x^2]\bigl((1+x)^4 + (1+x)^5 + (1+x)^6\bigr) = \binom{7}{3} - \binom{4}{3} = 35 - 4 = 31$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk deret berhingga dengan rasio $(1+x)$; kasus deret takhingga di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ekstraksi koefisien dengan identitas tongkat hoki Bab 2.E dan Bab 7 [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\binom{n+1}{k+1}$ saja tanpa mengurangkan bagian awal $\binom{m}{k+1}$ ketika $m \gt k$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Identitas Pascal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Identitas Pascal $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ secara tuntas dari bukti aljabar, bukti kombinatorial, perluasan berulang, hingga efek teleskopik.</p>
  <details>
  <summary><h3>A. Pernyataan dan syarat indeks identitas Pascal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan bentuk baku identitas Pascal beserta domain indeks yang valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan identitas Pascal dalam indeks $(n,k)$ maupun $(n+1,k)$ dan memeriksa batas berlakunya.</p>
  <h4>Poin bahasan</h4><p>Dua bentuk baku: $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$ dan $\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}$; kasus tepi $k=0$ dan $k=n$ di bawah konvensi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 1$ dan $1 \le k \le n-1$ (atau semua $k \in \mathbb{Z}$ dengan konvensi nol di luar rentang), entri bawah sama dengan jumlah dua entri atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pasangan atas: kurangi indeks atas ($n$) sebesar $1$, lalu pertahankan indeks bawah ($k$) untuk suku kedua dan kurangi $1$ ($k-1$) untuk suku pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=9, k=4$: $\binom{8}{3} + \binom{8}{4} = 56 + 70 = 126 = \binom{9}{4}$. Latihan: nyatakan $\binom{15}{7}$ sebagai jumlah dua koefisien baris $14$ dan verifikasi secara numerik ($3003 + 3432 = 6435$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk bilangan bulat taknegatif $n$; kasus $n=0, k=0$ gagal jika tidak memakai konvensi khusus karena $\binom{-1}{0}$ belum didefinisikan di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menformalkan aturan konstruksi segitiga pada Bab 2.A [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $\binom{n-1}{k} + \binom{n-1}{k+1} = \binom{n}{k}$ (salah menempatkan indeks bawah suku kanan, seharusnya $\binom{n}{k+1}$).</p>
  </details>
  <details>
  <summary><h3>B. Bukti aljabar dengan manipulasi faktorial</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas Pascal melalui penyamaan penyebut faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyederhanakan jumlah dua pecahan faktorial menjadi tepat $\frac{n!}{k!(n-k)!}$ tanpa kesalahan pemfaktoran.</p>
  <h4>Poin bahasan</h4><p>Menulis $k! = k(k-1)!$ dan $(n-k)! = (n-k)(n-k-1)!$; memilih penyebut persekutuan terkecil $k!(n-k)!$; menjumlahkan pembilang $k + (n-k) = n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruas kanan $RK = \frac{(n-1)!}{(k-1)!(n-k)!} + \frac{(n-1)!}{k!(n-k-1)!}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) kalikan suku pertama dengan $k/k$; (2) kalikan suku kedua dengan $(n-k)/(n-k)$; (3) faktorkan $(n-1)!$; (4) sederhanakan $n(n-1)! = n!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji numerik proses untuk $n=5, k=2$: $\frac{4!}{1!3!} + \frac{4!}{2!2!} = \frac{2\cdot 4!}{2!3!} + \frac{3\cdot 4!}{2!3!} = \frac{5\cdot 4!}{2!3!} = \frac{5!}{2!3!} = 10$. Latihan: ulangi langkah penyamaan penyebut aljabar untuk membuktikan $\binom{n+1}{k+1} = \binom{n}{k} + \binom{n}{k+1}$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan $1 \le k \le n-1$ agar seluruh faktorial bernilai bulat taknegatif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti aljabar yang berdampingan dengan bukti kombinatorial di subbab berikut [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan pembilang dan penyebut pecahan secara langsung atau lupa mengalikan faktor $(n-k)$ pada suku kedua.</p>
  </details>
  <details>
  <summary><h3>C. Bukti kombinatorial argumen elemen khusus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas Pascal lewat pemisahan kasus satu elemen bertanda $a^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun argumen dua kasus saling lepas (memuat atau tidak memuat elemen khusus $a^*$) untuk membuktikan identitas Pascal.</p>
  <h4>Poin bahasan</h4><p>Pemilihan satu elemen penentu $a^* \in S$ ($|S|=n$); partisi koleksi subhimpunan berukuran $k$ menjadi kelas $A$ (memuat $a^*$) dan kelas $B$ (tidak memuat $a^*$); aturan penjumlahan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{P}_k(S) = A \sqcup B$ dengan $A = \{T \in \mathcal{P}_k(S) : a^* \in T\}$ dan $B = \{T \in \mathcal{P}_k(S) : a^* \notin T\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: $|A| = \binom{n-1}{k-1}$ (sisa $k-1$ dipilih dari $n-1$); $|B| = \binom{n-1}{k}$ (seluruh $k$ dipilih dari $n-1$); karena $A \cap B = \emptyset$, maka $|\mathcal{P}_k(S)| = |A| + |B|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari tim $\{\text{Adi, Budi, Citra, Dina}\}$ dipilih 2 orang ($\binom{4}{2}=6$). Jika Adi adalah elemen khusus: kasus memuat Adi ada $\binom{3}{1}=3$ ({Adi,Budi}, {Adi,Citra}, {Adi,Dina}); tidak memuat Adi ada $\binom{3}{2}=3$ ({Budi,Citra}, {Budi,Dina}, {Citra,Dina}). Total $3+3=6$. Latihan: tuliskan bukti serupa untuk memilih $3$ dari $6$ buku.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah jika kedua kasus benar-benar saling lepas dan mencakup seluruh kemungkinan tanpa sisa.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi utama seluruh teknik bukti kombinatorial pada Bab 11 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengklaim dua kasus saling lepas padahal elemen khusus masih diikutkan kembali dalam pemilihan kelas kedua.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi berulang identitas Pascal</h3></summary>
  <p><strong>Catatan:</strong> Memecah satu koefisien menjadi jumlah beberapa koefisien pada baris lebih atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan $\binom{n}{k}$ dua atau tiga tingkat ke atas menjadi kombinasi linear koefisien baris $n-2$ atau $n-3$.</p>
  <h4>Poin bahasan</h4><p>Aplikasi dua tingkat: $\binom{n}{k} = \binom{n-2}{k-2} + 2\binom{n-2}{k-1} + \binom{n-2}{k}$; munculnya bobot koefisien binomial baris ke-$m$ saat diuraikan $m$ tingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Generalisasi $m$ tingkat ($1 \le m \le n$): $\binom{n}{k} = \sum_{j=0}^{m} \binom{m}{j} \binom{n-m}{k-j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan identitas Pascal ke kedua suku hasil pecahan pertama, lalu kumpulkan suku sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=7, k=3$ dengan $m=2$: $\binom{7}{3} = \binom{5}{1} + 2\binom{5}{2} + \binom{5}{3} = 5 + 2(10) + 10 = 35$. Latihan: uraikan $\binom{8}{4}$ tiga tingkat ke baris $5$ dan verifikasi $1\cdot 5 + 3\cdot 10 + 3\cdot 10 + 1\cdot 5 = 70$.</p>
  <h4>Batas Cakupan</h4><p>Penerapan rumus umum mensyaratkan konvensi nol bila $k-j \lt 0$ atau $k-j \gt n-m$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Identitas Vandermonde pada Bab 8 [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor pengali $2$ pada suku tengah $\binom{n-2}{k-1}$ saat menguraikan dua tingkat.</p>
  </details>
  <details>
  <summary><h3>E. Penurunan identitas tongkat hoki secara teleskopik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas tongkat hoki lewat penulisan ulang tiap suku sebagai selisih dua koefisien Pascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan identitas Pascal dalam bentuk selisih $\binom{i}{r} = \binom{i+1}{r+1} - \binom{i}{r+1}$ untuk menyederhanakan deret koefisien.</p>
  <h4>Poin bahasan</h4><p>Transformasi teleskopik; pembatalan berurutan antar-suku berdekatan; hasil akhir berupa suku ujung atas dikurangi suku ujung bawah yang bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $i \ge r \ge 0$: $\binom{i}{r} = \binom{i+1}{r+1} - \binom{i}{r+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis setiap suku dari $i=r$ sampai $i=n$ sebagai selisih, jumlahkan, coret pasangan berlawanan tanda, dan gunakan $\binom{r}{r+1} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $\sum_{i=2}^{5} \binom{i}{2}$: $(\binom{3}{3}-\binom{2}{3}) + (\binom{4}{3}-\binom{3}{3}) + (\binom{5}{3}-\binom{4}{3}) + (\binom{6}{3}-\binom{5}{3}) = \binom{6}{3} - 0 = 20$. Latihan: sederhanakan $\sum_{i=4}^{9} \binom{i}{4}$ menjadi satu koefisien binomial (hasil: $\binom{10}{5} = 252$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk indeks bawah $r$ tetap; jika indeks atas tetap dan bawah berubah, identitas ini tidak langsung berlaku.</p>
  <h4>Keterkaitan</h4><p>Menyajikan bukti formal bagi pola diagonal visual Bab 2.E [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda pengurangan menjadi $\binom{i}{r+1} - \binom{i+1}{r+1}$ sehingga hasilnya negatif.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi identitas Pascal pada jumlah pangkat bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\sum_{k=1}^{n} k$ dan $\sum_{k=1}^{n} k^2$ memakai koefisien binomial dan tongkat hoki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekspresikan polinomial kecil dalam basis koefisien binomial untuk menjumlahkan deret bilangan asli dan kuadrat.</p>
  <h4>Poin bahasan</h4><p>Representasi $k = \binom{k}{1}$ dan $k^2 = 2\binom{k}{2} + \binom{k}{1}$; penerapan tongkat hoki menghasilkan rumus tertutup baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 1$: $\sum_{k=1}^{n} \binom{k}{1} = \binom{n+1}{2}$ dan $\sum_{k=1}^{n} k^2 = 2\binom{n+1}{3} + \binom{n+1}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) uraikan suku $k^m$ sebagai kombinasi linear $\binom{k}{j}$; (2) tukar urutan jumlahan; (3) terapkan tongkat hoki pada tiap $\sum \binom{k}{j}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=5$: $\sum_{k=1}^5 k^2 = 2\binom{6}{3} + \binom{6}{2} = 2(20) + 15 = 55$ (cocok: $1+4+9+16+25=55$). Latihan: hitung $\sum_{k=1}^6 k^2$ dengan cara yang sama (hasil: $2(35)+21 = 91$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pangkat kecil ($m \le 3$); bilangan Bernoulli untuk $m$ umum berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan daya guna identitas Pascal di luar ekspansi binomial [S3] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $k^2 = 2\binom{k}{2}$ tanpa menambahkan suku linear $+\binom{k}{1}$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Identitas Vandermonde</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Identitas Vandermonde sebagai konvolusi dua baris segitiga Pascal, pembuktian aljabar dan kombinatorialnya, serta kasus khusus jumlah kuadrat baris.</p>
  <details>
  <summary><h3>A. Pernyataan dan struktur identitas Vandermonde</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pemilihan $r$ elemen dari gabungan dua himpunan terpisah melahirkan konvolusi Vandermonde.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan Identitas Vandermonde secara tepat dan memverifikasinya pada nilai $m, n, r$ kecil.</p>
  <h4>Poin bahasan</h4><p>Arti ruas kiri $\binom{m+n}{r}$; arti tiap suku ruas kanan $\binom{m}{k}\binom{n}{r-k}$; batas indeks $k$ dengan konvensi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m, n, r \in \mathbb{Z}_{\ge 0}$: $\binom{m+n}{r} = \sum_{k=0}^{r} \binom{m}{k} \binom{n}{r-k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi ukuran kelompok pertama ($m$), kelompok kedua ($n$), dan total yang dipilih ($r$). Rentang indeks aktif adalah $\max(0, r-n) \le k \le \min(r, m)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $m=3, n=4, r=3$: $\binom{7}{3} = 35$. Ruas kanan: $\binom{3}{0}\binom{4}{3} + \binom{3}{1}\binom{4}{2} + \binom{3}{2}\binom{4}{1} + \binom{3}{3}\binom{4}{0} = 1(4) + 3(6) + 3(4) + 1(1) = 4+18+12+1 = 35$. Latihan: verifikasi $m=4, n=5, r=2$ (hasil: $\binom{9}{2}=36$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk parameter bulat taknegatif; versi Chu-Vandermonde untuk indeks real/kompleks tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyambung ide konvolusi Bab 6.B dengan prinsip perkalian dan penjumlahan Buku 01 [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengubah batas jumlah indeks bawah kedua menjadi $r+k$ atau lupa memeriksa rentang aktif saat $r \gt m$.</p>
  </details>
  <details>
  <summary><h3>B. Bukti kombinatorial dua kelompok terpisah</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas Vandermonde lewat skenario pemilihan panitia dari dua himpunan saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti hitung ganda Vandermonde dengan membagi pilihan menurut banyak anggota dari kelompok pertama.</p>
  <h4>Poin bahasan</h4><p>Misalkan $A$ dan $B$ saling lepas dengan $|A|=m, |B|=n$; menghitung subhimpunan $r$-elemen dari $A \cup B$ secara langsung dan secara partisi berdasarkan $k = |T \cap A|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas $C_k = \{T \subseteq A \cup B : |T|=r \text{ dan } |T \cap A|=k\}$ untuk $k=0,1,\dots,r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerangka bukti: (1) ruas kiri menghitung $|\mathcal{P}_r(A \cup B)| = \binom{m+n}{r}$; (2) kelas $C_k$ saling lepas dan menghabiskan seluruh pilihan; (3) menurut aturan kali, $|C_k| = \binom{m}{k}\binom{n}{r-k}$; (4) jumlahkan terhadap $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah klub memiliki $5$ anggota senior dan $6$ junior; dipilih tim beranggotakan $4$ orang. Jumlah langsung $\binom{11}{4}=330$. Rincian menurut banyak senior ($0$ sampai $4$): $15 + 100 + 150 + 60 + 5 = 330$. Latihan: tuliskan bukti serupa untuk memilih $5$ buah dari $4$ apel dan $6$ jeruk.</p>
  <h4>Batas Cakupan</h4><p>Himpunan $A$ dan $B$ wajib saling lepas ($A \cap B = \emptyset$); bila beririsan, penghitungan memerlukan inklusi-eksklusi.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus unggulan pada Bab 11 (Bukti kombinatorial) [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menghitung pasangan pilihan dua kelompok secara terpisah lalu menjumlahkannya alih-alih mengalikan $\binom{m}{k}$ dan $\binom{n}{r-k}$.</p>
  </details>
  <details>
  <summary><h3>C. Bukti aljabar melalui perbandingan koefisien</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas Vandermonde dari persamaan polinomial $(1+x)^{m+n} = (1+x)^m (1+x)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan kesamaan dua polinomial untuk mengekstrak $[x^r]$ dari kedua ruas dan memperoleh identitas Vandermonde.</p>
  <h4>Poin bahasan</h4><p>Ekspansi ruas kiri $(1+x)^{m+n}$; ekspansi produk ruas kanan $\left(\sum_k \binom{m}{k}x^k\right)\left(\sum_j \binom{n}{j}x^j\right)$; syarat $k+j=r \implies j=r-k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua polinomial identik memiliki koefisien sama di setiap derajat $x^r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis $(1+x)^{m+n} = (1+x)^m(1+x)^n$; (2) terapkan Teorema Binomial pada ketiga ekspresi; (3) samakan koefisien $x^r$ kedua ruas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $m=2, n=3, r=2$: $(1+x)^5$ memiliki $[x^2] = 10$. Dari $(1+2x+x^2)(1+3x+3x^2+x^3)$, suku $x^2$ muncul dari $1(3x^2) + 2x(3x) + x^2(1) = (3+6+1)x^2 = 10x^2$. Latihan: ulangi ekstraksi $[x^3]$ untuk $m=2, n=3$ (hasil: $1(1)+2(3)+1(3)=10$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk eksponen $m, n$ bulat taknegatif; metode fungsi pembangkit deret kuasa diperluas pada rumpun berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menyajikan pasangan aljabar bagi bukti kombinatorial Bab 8.B [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Salah mencocokkan derajat hasil kali dua monomial sehingga menyamakan $[x^r]$ dengan jumlah suku yang derajatnya tidak tepat $r$.</p>
  </details>
  <details>
  <summary><h3>D. Akibat khusus jumlah kuadrat baris segitiga Pascal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa $\sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$ adalah kasus khusus Vandermonde.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menerapkan rumus jumlah kuadrat seluruh entri baris ke-$n$ segitiga Pascal.</p>
  <h4>Poin bahasan</h4><p>Substitusi $m=n, r=n$ ke identitas Vandermonde; penggunaan sifat simetri $\binom{n}{n-k} = \binom{n}{k}$; verifikasi nilai untuk $n=0$ sampai $n=5$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$ untuk semua $n \in \mathbb{Z}_{\ge 0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis Vandermonde dengan $m=n, r=n$; (2) ganti $\binom{n}{n-k}$ dengan $\binom{n}{k}$; (3) simpulkan hasil sama dengan entri tengah baris $2n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$ (baris `1, 4, 6, 4, 1`): $1^2 + 4^2 + 6^2 + 4^2 + 1^2 = 1 + 16 + 36 + 16 + 1 = 70 = \binom{8}{4}$. Latihan: hitung $1^2 + 5^2 + 10^2 + 10^2 + 5^2 + 1^2$ dengan rumus tertutup (hasil: $\binom{10}{5} = 252$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pangkat dua (kuadrat); jumlah pangkat tiga $\sum \binom{n}{k}^3$ tidak memiliki bentuk satu koefisien binomial sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dengan aplikasi jalur kisi dan bilangan Catalan pada rujukan [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menulis jumlah kuadrat baris $n$ sebagai $(2^n)^2 = 4^n$ (padahal $4^n$ adalah kuadrat dari jumlah baris, bukan jumlah kuadrat entri).</p>
  </details>
  <details>
  <summary><h3>E. Variasi indeks balik dan tiga kelompok sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus Vandermonde saat indeks kedua berjalan searah ($\binom{n}{r+k}$) atau diterapkan dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah bentuk $\sum_k \binom{m}{k}\binom{n}{r+k}$ menjadi Vandermonde baku memakai simetri $\binom{n}{r+k} = \binom{n}{n-r-k}$.</p>
  <h4>Poin bahasan</h4><p>Trik simetri untuk membalik tanda indeks $+k$ menjadi $-k$; iterasi Vandermonde pada tiga himpunan terpisah $m+n+p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $0 \le r \le n$: $\sum_{k} \binom{m}{k}\binom{n}{r+k} = \sum_{k} \binom{m}{k}\binom{n}{n-r-k} = \binom{m+n}{n-r}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa tanda $k$ di kedua faktor; (2) bila kedua indeks $k$ sama-sama positif, balik salah satunya menggunakan $\binom{n}{j} = \binom{n}{n-j}$; (3) baca total atas $m+n$ dan indeks bawah konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $\sum_{k=0}^{3} \binom{3}{k}\binom{4}{1+k}$: ubah $\binom{4}{1+k} = \binom{4}{3-k}$, sehingga hasilnya $\binom{3+4}{3} = \binom{7}{3} = 35$. Cek langsung: $1(4)+3(6)+3(4)+1(1)=35$. Latihan: hitung $\sum_{k=0}^{4} \binom{4}{k}\binom{6}{2+k}$ (hasil: $\binom{10}{4} = 210$).</p>
  <h4>Batas Cakupan</h4><p>Hanya variasi dengan dua koefisien binomial; variasi berbobot $k\binom{m}{k}$ dikerjakan lewat identitas penyerapan di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan keterampilan manipulasi indeks sebelum masuk Bab 9 dan Bab 17 [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Vandermonde langsung tanpa membalik indeks kedua sehingga menjumlahkan indeks bawah $k+(r+k) = r+2k$ yang tidak konstan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Jumlah seluruh koefisien</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas identitas $\sum_{k=0}^{n}\binom{n}{k}=2^n$ serta perluasannya untuk jumlah koefisien $(ax+by)^n$, jumlah suku berindeks genap/ganjil, dan jumlah berbobot $k$.</p>
  <details>
  <summary><h3>A. Substitusi $x=1, y=1$ pada teorema binomial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jumlah baris secara instan melalui satu substitusi aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\sum_{k=0}^{n} \binom{n}{k} = 2^n$ dan menerapkannya pada ekspansi $(ax+by)^n$.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $(1+1)^n$; generalisasi jumlah koefisien polinomial $(ax+by)^n$ bernilai $(a+b)^n$; uji cepat konsistensi hasil ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $n \in \mathbb{Z}_{\ge 0}$: $\sum_{k=0}^{n} \binom{n}{k} = 2^n$, dan untuk konstanta $a,b$: $\sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k = (a+b)^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari jumlah semua koefisien suatu ekspansi dalam variabel $x, y$, ganti seluruh variabel dengan $1$ dan hitung nilai numeriknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah semua koefisien dari $(3x - 2y)^6$ adalah $(3(1) - 2(1))^6 = 1^6 = 1$. Untuk $(2x + y)^5$, jumlah koefisiennya adalah $(2+1)^5 = 243$. Latihan: tentukan jumlah semua koefisien dari $(5a - 2b)^4$ (hasil: $3^4 = 81$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi total jumlahan seluruh koefisien, bukan nilai tiap suku secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pengamatan visual baris pada Bab 2.D [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah koefisien $(2x+y)^5$ tetap $2^5 = 32$ dengan mengabaikan bobot $2$ pada $x$.</p>
  </details>
  <details>
  <summary><h3>B. Makna kombinatorial himpunan kuasa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesamaan $\sum_{k=0}^{n} \binom{n}{k} = 2^n$ lewat pencacahan seluruh subhimpunan dari himpunan $n$-elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan dua cara menghitung $|\mathcal{P}(S)|$ untuk membuktikan identitas jumlah baris tanpa substitusi aljabar.</p>
  <h4>Poin bahasan</h4><p>Cara 1: setiap elemen memiliki $2$ keputusan (masuk atau tidak masuk) sehingga total $2^n$; Cara 2: kelompokkan subhimpunan menurut ukurannya $k=0,1,\dots,n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan kuasa $\mathcal{P}(S) = \{T : T \subseteq S\}$, dengan $|S|=n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis partisi $\mathcal{P}(S) = \bigsqcup_{k=0}^n \mathcal{P}_k(S)$. Karena $|\mathcal{P}_k(S)| = \binom{n}{k}$, maka $\sum_{k=0}^n \binom{n}{k} = |\mathcal{P}(S)| = 2^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $S = \{1,2,3,4\}$ ($n=4$): ukuran 0 ada 1, ukuran 1 ada 4, ukuran 2 ada 6, ukuran 3 ada 4, ukuran 4 ada 1; total $1+4+6+4+1 = 16 = 2^4$. Latihan: berapa banyak subhimpunan tak-kosong dari himpunan $7$-elemen? ($2^7 - 1 = 127$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk himpunan berhingga $n \in \mathbb{Z}_{\ge 0}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung materi prinsip perkalian dan himpunan kuasa dari Buku 01 [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Melupakan subhimpunan kosong ($k=0$) sehingga memperoleh $2^n - 1$ padahal diminta seluruh subhimpunan.</p>
  </details>
  <details>
  <summary><h3>C. Jumlah koefisien berindeks genap dan berindeks ganjil</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan jumlah baris menjadi bagian genap dan bagian ganjil yang sama besar untuk $n \ge 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\sum_{k\text{ genap}} \binom{n}{k}$ dan $\sum_{k\text{ ganjil}} \binom{n}{k}$ serta menjelaskan pengecualian $n=0$.</p>
  <h4>Poin bahasan</h4><p>Kombinasi $(1+1)^n = 2^n$ dan $(1-1)^n = 0$ (untuk $n \ge 1$); penjumlahan dan pengurangan kedua persamaan lalu dibagi $2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_n = \sum_{k\text{ genap}} \binom{n}{k}$ dan $O_n = \sum_{k\text{ ganjil}} \binom{n}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n \ge 1$: $E_n + O_n = 2^n$ dan $E_n - O_n = 0 \implies E_n = O_n = 2^{n-1}$. Untuk $n=0$: $E_0 = 1, O_0 = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=6$: $E_6 = \binom{6}{0}+\binom{6}{2}+\binom{6}{4}+\binom{6}{6} = 1+15+15+1 = 32 = 2^5$, dan $O_6 = \binom{6}{1}+\binom{6}{3}+\binom{6}{5} = 6+20+6 = 32 = 2^5$. Latihan: hitung $E_9$ dan $O_9$ (keduanya $2^8 = 256$).</p>
  <h4>Batas Cakupan</h4><p>Kesamaan $E_n = O_n = 2^{n-1}$ gagal pada $n=0$; syarat $n \ge 1$ wajib dicantumkan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani langsung Bab 9 dan Bab 10 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $E_n = O_n = 2^n/2$ tetap berlaku saat $n=0$ (menghasilkan $1/2$, mustahil karena koefisien bulat).</p>
  </details>
  <details>
  <summary><h3>D. Jumlah koefisien sebagian dengan simetri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlahan setengah baris segitiga Pascal secara cepat memanfaatkan simetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah $\sum_{k=0}^{m} \binom{2m+1}{k}$ dan $\sum_{k=0}^{m-1} \binom{2m}{k}$ tanpa menghitung satu per satu.</p>
  <h4>Poin bahasan</h4><p>Pada baris ganjil $n=2m+1$, dua belahan sama besar masing-masing $2^{2m}$; pada baris genap $n=2m$, kurangi puncak tengah $\binom{2m}{m}$ terlebih dahulu lalu bagi $2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Separuh baris ganjil: $\sum_{k=0}^{m}\binom{2m+1}{k} = 2^{2m}$. Separuh kiri baris genap (tanpa tengah): $\sum_{k=0}^{m-1}\binom{2m}{k} = \frac{2^{2m} - \binom{2m}{m}}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek paritas $n$: bila ganjil, pasangkan $k$ dengan $n-k$; bila genap, keluarkan suku tengah $\binom{2m}{m}$, lalu bagi sisanya dengan $2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $\binom{7}{0}+\binom{7}{1}+\binom{7}{2}+\binom{7}{3} = 2^6 = 64$ (cek: $1+7+21+35=64$). Hitung $\binom{6}{0}+\binom{6}{1}+\binom{6}{2} = \frac{64-20}{2} = 22$ (cek: $1+6+15=22$). Latihan: hitung $\sum_{k=0}^{4}\binom{9}{k}$ (hasil: $2^8 = 256$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk potongan tepat setengah baris; potongan asimetris dihitung satu per satu atau dengan pendekatan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat simetri Bab 2.C dan Bab 3.D ke persoalan jumlahan [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Membagi $2^{2m}$ langsung oleh $2$ untuk $\sum_{k=0}^{m-1}\binom{2m}{k}$ tanpa mengeluarkan suku tengah $\binom{2m}{m}$.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah koefisien berbobot indeks $k$</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi $\sum_{k=0}^{n} k\binom{n}{k} = n 2^{n-1}$ secara kombinatorial dan dengan turunan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menghitung jumlah berbobot $\sum_{k=0}^{n} k\binom{n}{k}$ memakai identitas penyerapan maupun argumen panitia-ketua.</p>
  <h4>Poin bahasan</h4><p>Bukti kombinatorial: memilih subhimpunan dan satu ketuanya dalam dua urutan berbeda; bukti aljabar melalui $k\binom{n}{k} = n\binom{n-1}{k-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 1$: $\sum_{k=0}^{n} k\binom{n}{k} = n 2^{n-1}$ (untuk $n=0$, nilainya $0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aljabar: (1) buang suku $k=0$ karena bernilai $0$; (2) ganti $k\binom{n}{k} = n\binom{n-1}{k-1}$; (3) keluarkan faktor $n$; (4) jumlahkan sisa baris ke-$(n-1)$ menjadi $2^{n-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$: $0(1)+1(4)+2(6)+3(4)+4(1) = 4+12+12+4 = 32 = 4\cdot 2^3$. Latihan: hitung $\sum_{k=1}^{6} k\binom{6}{k}$ (hasil: $6\cdot 2^5 = 192$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk bobot linear $k$; bobot kuadratik $k^2$ dipecah menggunakan $k(k-1)+k$ di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh klasik teknik hitung ganda di Bab 11 dan [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menulis hasilnya sebagai $n 2^n$ karena lupa bahwa faktor indeks turun menjadi $n-1$ setelah penyerapan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Jumlah dengan tanda bergantian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas identitas $\sum_{k=0}^{n}(-1)^k\binom{n}{k}=0$ ($n \ge 1$), bukti bijektif pasangan subhimpunan, jumlah bergantian terpotong, dan kaitannya dengan prinsip inklusi-eksklusi.</p>
  <details>
  <summary><h3>A. Substitusi $x=1, y=-1$ dan pengecualian $n=0$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan identitas jumlah bergantian dari ekspansi $(1-1)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$ untuk $n \ge 1$ dan membedakannya dari kasus $n=0$.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $(1+(-1))^n = 0^n$; perbedaan nilai pada $n=0$ (bernilai $1$) vs $n \ge 1$ (bernilai $0$); interpretasi keseimbangan suku positif dan negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} = \begin{cases} 1, & n = 0, \\ 0, & n \ge 1. \end{cases}$</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $x=1$ dan $y=-1$ ke Teorema Binomial. Sebelum menyimpulkan $0$, selalu periksa apakah $n \ge 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=5$: $1 - 5 + 10 - 10 + 5 - 1 = 0$. Pada $n=4$: $1 - 4 + 6 - 4 + 1 = 0$. Pada $n=0$: hanya suku $k=0$, bernilai $1$. Latihan: cek nilai $\sum_{k=0}^{6} (-1)^k \binom{6}{k}$ secara eksplisit ($1-6+15-20+15-6+1=0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk tanda $(-1)^k$ murni; tanda bergantian pada $(1-2)^n$ menghasilkan $(-1)^n$, bukan $0$.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 4.D dan melengkapi pasangan identitas Bab 9 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$ untuk semua $n \ge 0$ tanpa mengecualikan $n=0$.</p>
  </details>
  <details>
  <summary><h3>B. Bukti bijektif dengan pembalik keanggotaan</h3></summary>
  <p><strong>Catatan:</strong> Memasangkan setiap subhimpunan berukuran genap dengan tepat satu subhimpunan berukuran ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun bijeksi toggle-elemen untuk membuktikan bahwa jumlah subhimpunan genap sama dengan jumlah subhimpunan ganjil saat $n \ge 1$.</p>
  <h4>Poin bahasan</h4><p>Pilih satu elemen tetap $a^* \in S$; definisi fungsi $f(T) = T \triangle \{a^*\}$ (beda simetris); verifikasi bahwa $f$ membalik paritas ukuran dan merupakan involusi ($f(f(T)) = T$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $T \subseteq S$, $f(T) = T \setminus \{a^*\}$ bila $a^* \in T$, dan $f(T) = T \cup \{a^*\}$ bila $a^* \notin T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan tiga hal: (1) $f$ mengubah paritas $|T|$ sebesar $\pm 1$; (2) $f$ memetakan koleksi subhimpunan genap ke ganjil; (3) karena $f(f(T)) = T$, maka $f$ bijeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $S = \{a,b,c\}$ dengan $a^*=a$: pasangan genap-ganjil adalah $\emptyset \leftrightarrow \{a\}$, $\{a,b\} \leftrightarrow \{b\}$, $\{a,c\} \leftrightarrow \{c\}$, $\{b,c\} \leftrightarrow \{a,b,c\}$. Total 4 pasang. Latihan: buat daftar pasangan untuk $S = \{1,2\}$ dengan $a^*=1$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan syarat $S \ne \emptyset$ ($n \ge 1$) agar elemen tetap $a^*$ ada.</p>
  <h4>Keterkaitan</h4><p>Menyajikan contoh bukti involusi paling ringkas untuk Bab 11 [S2] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan metode ini untuk $S = \emptyset$ tanpa menyadari tidak ada elemen $a^*$ yang bisa dibalik.</p>
  </details>
  <details>
  <summary><h3>C. Jumlah bergantian parsial (terpotong di indeks $m$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlahan bergantian yang berhenti di $k=m \lt n$ menggunakan sifat teleskopik Pascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi $\sum_{k=0}^{m} (-1)^k \binom{n}{k}$ secara tertutup tanpa menjumlahkan seluruh suku.</p>
  <h4>Poin bahasan</h4><p>Substitusi identitas Pascal $\binom{n}{k} = \binom{n-1}{k} + \binom{n-1}{k-1}$ ke dalam tanda bergantian; pembatalan suku tengah; sisa suku akhir $(-1)^m \binom{n-1}{m}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 1$ dan $0 \le m \le n-1$: $\sum_{k=0}^{m} (-1)^k \binom{n}{k} = (-1)^m \binom{n-1}{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $m \lt n$ (bila $m=n$, hasilnya $0$); (2) terapkan $(-1)^m \binom{n-1}{m}$; (3) verifikasi tanda dari paritas $m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi $\binom{6}{0}-\binom{6}{1}+\binom{6}{2}-\binom{6}{3}$ ($n=6, m=3$): $(-1)^3 \binom{5}{3} = -10$. Cek langsung: $1 - 6 + 15 - 20 = -10$. Latihan: hitung $\sum_{k=0}^{2} (-1)^k \binom{8}{k}$ (hasil: $(-1)^2 \binom{7}{2} = 21$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk jumlahan yang dimulai dari $k=0$; potongan tengah berupa selisih dua suku batas.</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik teleskopik Bab 7.E ke tanda bergantian [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\binom{n}{m}$ alih-alih $\binom{n-1}{m}$ atau lupa faktor tanda $(-1)^m$.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah bergantian berbobot indeks $k$</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi $\sum_{k=0}^{n} (-1)^k k \binom{n}{k}$ dan mengenali ambang $n=1$ vs $n \ge 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah bergantian berbobot linear dengan penyerapan $k\binom{n}{k} = n\binom{n-1}{k-1}$.</p>
  <h4>Poin bahasan</h4><p>Pergeseran indeks $j = k-1$ memunculkan faktor $(-1)^{j+1} = -(-1)^j$; evaluasi pada $n=0$, $n=1$, dan $n \ge 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 2$: $\sum_{k=0}^{n} (-1)^k k \binom{n}{k} = 0$; untuk $n=1$: $-1$; untuk $n=0$: $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang suku $k=0$, ganti $k\binom{n}{k} = n\binom{n-1}{k-1}$, substitusi $j=k-1$ sehingga menjadi $-n\sum_{j=0}^{n-1}(-1)^j\binom{n-1}{j}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$: $-1(4) + 2(6) - 3(4) + 4(1) = -4 + 12 - 12 + 4 = 0$. Pada $n=1$: $0(1) - 1(1) = -1$. Latihan: buktikan bahwa $\sum_{k=0}^{n} (-1)^k k \binom{n}{k} = 0$ untuk $n=5$ secara langsung ($-5+20-30+20-5=0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya bobot linear; bobot kuadratik $k^2$ bernilai $0$ baru mulai $n \ge 3$.</p>
  <h4>Keterkaitan</h4><p>Menjadi versi bertanda dari Bab 9.E dan dipakai dalam perhitungan derangement lanjut [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan hasil selalu $0$ untuk semua $n$, lupa bahwa pada $n=1$ nilainya $-1$.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan jumlah bergantian dengan prinsip inklusi-eksklusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa elemen yang tergolong dalam $m \ge 1$ himpunan terhitung tepat satu kali dalam inklusi-eksklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan identitas jumlah bergantian untuk memverifikasi bobot penghitungan satu elemen pada prinsip inklusi-eksklusi.</p>
  <h4>Poin bahasan</h4><p>Jika sebuah elemen $x$ berada di tepat $m$ himpunan ($m \ge 1$), kontribusinya dalam $\sum_{k=1}^m (-1)^{k-1}\binom{m}{k}$ adalah $1 - \sum_{k=0}^m (-1)^k\binom{m}{k} = 1 - 0 = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{k=1}^{m} (-1)^{k-1} \binom{m}{k} = 1$ untuk setiap bilangan bulat $m \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kontribusi elemen yang tergolong di $m$ himpunan: untuk setiap ukuran irisan $k$, elemen muncul sebanyak $\binom{m}{k}$ kali dengan tanda $(-1)^{k-1}$; jumlahkan lalu kaitkan dengan identitas $(1-1)^m = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $x$ ada di tepat $m=3$ himpunan ($A, B, C$): dihitung $\binom{3}{1}=3$ kali pada tunggal, dikurangi $\binom{3}{2}=3$ kali pada pasangan, ditambah $\binom{3}{3}=1$ kali pada tiga serangkai: $3 - 3 + 1 = 1$. Latihan: verifikasi kontribusi elemen yang ada di $m=4$ himpunan ($4-6+4-1=1$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan mekanisme bobot satu elemen; penerapan penuh inklusi-eksklusi dan derangement berada pada Buku 10 dan Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 07 langsung ke prinsip inklusi-eksklusi pada rumpun berikutnya [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Memulai penjumlahan dari $k=0$ tanpa memisahkan suku $1$, sehingga mencampurkan kontribusi elemen di luar gabungan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Bukti kombinatorial identitas binomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih seni bukti hitung ganda (double counting) dan cerita kombinatorial agar pembaca mampu membuktikan identitas tanpa bergantung semata pada manipulasi faktorial.</p>
  <details>
  <summary><h3>A. Prinsip hitung ganda (double counting)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan struktur tiga bagian dalam bukti kombinatorial: himpunan objek, cara hitung kiri, dan cara hitung kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kerangka bukti kombinatorial yang sahih dengan mendefinisikan satu himpunan sasaran $X$ yang dihitung lewat dua cara berbeda.</p>
  <h4>Poin bahasan</h4><p>Pemilihan himpunan $X$ yang jelas; verifikasi tidak ada objek ganda atau terlewat di kedua cara; kesimpulan $|X|$ kiri sama dengan $|X|$ kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu bukti hitung ganda menunjukkan ekspresi $L = |X|$ dan $R = |X|$ untuk himpunan berhingga $X$ yang sama sehingga $L = R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga langkah baku: (1) definisikan pertanyaan penghitungan spesifik; (2) jawab pertanyaan dengan metode yang menghasilkan ruas kiri; (3) jawab ulang pertanyaan sama dengan metode yang menghasilkan ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Identitas $\binom{n}{k} = \binom{n}{n-k}$: himpunan $X$ adalah seluruh cara memilih tim $k$ orang dari $n$ orang. Cara kiri: pilih $k$ yang masuk. Cara kanan: pilih $n-k$ yang tidak masuk. Pada $n=7, k=3$: keduanya bernilai $35$. Latihan: susun cerita hitung ganda untuk $\binom{n}{1} = n$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan metode hitung ganda dan bijeksi elementer; bukti kombinatorial tingkat lanjut (seperti involusi berpasangan kompleks) hanya disinggung ringan.</p>
  <h4>Keterkaitan</h4><p>Menyintesis argumen Bab 4.B, Bab 7.C, Bab 8.B, dan Bab 9.B [S2] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menceritakan dua himpunan yang berbeda untuk ruas kiri dan ruas kanan tanpa menunjukkan bijeksi di antara keduanya.</p>
  </details>
  <details>
  <summary><h3>B. Bukti kombinatorial identitas penyerapan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $k\binom{n}{k} = n\binom{n-1}{k-1}$ melalui skenario pemilihan tim dan satu kapten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan identitas penyerapan dengan membandingkan urutan pilih tim-lalu-kapten terhadap pilih kapten-lalu-anggota.</p>
  <h4>Poin bahasan</h4><p>Himpunan sasaran: pasangan $(T, c)$ dengan $T \subseteq S$, $|T|=k$, dan $c \in T$; penghitungan ruas kiri vs ruas kanan; kasus batas $k=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 1$ dan $1 \le k \le n$: $k\binom{n}{k} = n\binom{n-1}{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara kiri: pilih tim $k$ orang ($\binom{n}{k}$), lalu pilih 1 kapten dari dalam tim ($k$). Cara kanan: pilih 1 kapten dari seluruh $n$ orang ($n$), lalu pilih $k-1$ anggota sisanya dari $n-1$ orang ($\binom{n-1}{k-1}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=6, k=3$: kiri $3\binom{6}{3} = 3(20) = 60$; kanan $6\binom{5}{2} = 6(10) = 60$. Latihan: modifikasi cerita untuk membuktikan $k(k-1)\binom{n}{k} = n(n-1)\binom{n-2}{k-2}$ (memilih tim, kapten, dan wakil kapten berbeda).</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan $k \ge 1$ untuk cerita kapten; saat $k=0$ kedua ruas sama-sama $0$ di bawah konvensi nol.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan kombinatorial di balik perhitungan Bab 9.E [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan menjadi $k\binom{n-1}{k-1}$ atau membolehkan kapten merangkap dua peran berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Bukti kombinatorial identitas tongkat hoki</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan subhimpunan berukuran $r+1$ berdasarkan elemen terbesarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\sum_{i=r}^{n} \binom{i}{r} = \binom{n+1}{r+1}$ memakai partisi menurut elemen maksimum subhimpunan.</p>
  <h4>Poin bahasan</h4><p>Himpunan sasaran: subhimpunan berukuran $r+1$ dari $\{1, 2, \dots, n+1\}$; pemilahan menurut nilai elemen terbesar $M \in \{r+1, r+2, \dots, n+1\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika maksimum subhimpunan adalah $M = i+1$, sisa $r$ elemen wajib dipilih dari $\{1, 2, \dots, i\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ruas kiri menghitung subhimpunan $(r+1)$-elemen secara langsung: $\binom{n+1}{r+1}$; (2) pisahkan kasus menurut elemen maksimum $i+1$; (3) tiap kasus memuat $\binom{i}{r}$ pilihan; (4) jumlahkan untuk $i=r$ sampai $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $n=4, r=2$ (memilih 3 angka dari $\{1,2,3,4,5\}$): maks $=3$ ada $\binom{2}{2}=1$; maks $=4$ ada $\binom{3}{2}=3$; maks $=5$ ada $\binom{4}{2}=6$. Total $1+3+6=10 = \binom{5}{3}$. Latihan: terapkan metode yang sama pada $\{1,2,3,4,5,6\}$ dengan $r=3$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila elemen himpunan terurut ketat (misal bilangan asli $1$ sampai $n+1$).</p>
  <h4>Keterkaitan</h4><p>Menyediakan bukti ketiga bagi tongkat hoki setelah visual (Bab 2.E) dan teleskopik (Bab 7.E) [S2] [S1].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan elemen maksimum bernilai lebih kecil dari $r+1$, padahal subhimpunan tidak akan cukup menampung $r+1$ elemen berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Bukti kombinatorial subkomite berulang $\binom{n}{k}\binom{k}{j} = \binom{n}{j}\binom{n-j}{k-j}$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas pembentukan panitia bertingkat dari himpunan $n$-elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan identitas panitia-subpanitia dan menggunakannya untuk menyederhanakan penjumlahan $\sum_{k=j}^{n}\binom{n}{k}\binom{k}{j}$.</p>
  <h4>Poin bahasan</h4><p>Himpunan sasaran: pasangan $(B, A)$ dengan $A \subseteq B \subseteq S$, $|B|=k$, dan $|A|=j$; aplikasi langsung untuk menurunkan $\sum_{k=j}^{n}\binom{n}{k}\binom{k}{j} = \binom{n}{j} 2^{n-j}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $0 \le j \le k \le n$: $\binom{n}{k}\binom{k}{j} = \binom{n}{j}\binom{n-j}{k-j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara kiri: pilih panitia besar $B$ ($\binom{n}{k}$), lalu pilih panitia inti $A \subseteq B$ ($\binom{k}{j}$). Cara kanan: pilih panitia inti $A$ ($\binom{n}{j}$), lalu lengkapi sisa $k-j$ anggota $B \setminus A$ dari $n-j$ orang ($\binom{n-j}{k-j}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=5, k=3, j=1$: kiri $\binom{5}{3}\binom{3}{1} = 10 \cdot 3 = 30$; kanan $\binom{5}{1}\binom{4}{2} = 5 \cdot 6 = 30$. Latihan: evaluasi $\sum_{k=2}^{5}\binom{5}{k}\binom{k}{2} = \binom{5}{2} 2^3 = 80$.</p>
  <h4>Batas Cakupan</h4><p>Wajib memenuhi $0 \le j \le k \le n$; tidak berlaku untuk subhimpunan yang tidak saling termuat.</p>
  <h4>Keterkaitan</h4><p>Menjadi generalisasi alami identitas penyerapan (kasus $j=1$) pada subbab 11.B [S3] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengambil sisa anggota panitia besar dari seluruh $n$ orang alih-alih $n-j$ orang di luar $A$.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun bukti jalur kisi sederhana untuk identitas</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan $\binom{m+n}{m}$ sebagai banyak jalur terpendek dari $(0,0)$ ke $(m,n)$ untuk membuktikan identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan identitas Pascal dan Vandermonde ke penghitungan jalur kisi kanan-atas.</p>
  <h4>Poin bahasan</h4><p>Korespondensi jalur dengan string `K` (kanan) dan `A` (atas); langkah terakhir menuju $(m,n)$ pasti datang dari $(m-1,n)$ atau $(m,n-1)$ (identitas Pascal); memotong kisi di garis diagonal $x+y=r$ (identitas Vandermonde).</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur kisi dari $(0,0)$ ke $(m,n)$ terdiri atas tepat $m$ langkah kanan dan $n$ langkah atas, berjumlah $\binom{m+n}{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan suatu identitas: (1) tentukan titik akhir kisi; (2) partisi seluruh jalur menurut titik transit wajib pada suatu garis pemotong; (3) jumlahkan hasil kali jalur sebelum dan sesudah transit.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $(0,0)$ ke $(3,3)$ terdapat $\binom{6}{3}=20$ jalur. Diagonal $x+y=3$ memiliki titik transit $(0,3),(1,2),(2,1),(3,0)$; jumlah jalurnya $\binom{3}{0}^2 + \binom{3}{1}^2 + \binom{3}{2}^2 + \binom{3}{3}^2 = 1+9+9+1=20$. Latihan: ulangi untuk titik akhir $(4,2)$ dengan garis potong $x+y=2$ (hasil: $1(1)+2(4)+1(6)=15$).</p>
  <h4>Batas Cakupan</h4><p>Hanya jalur monoton tanpa langkah mundur; jalur yang dibatasi di bawah diagonal (bilangan Catalan) dibahas di rumpun/buku terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyajikan sudut pandang geometris bagi identitas Bab 7 dan Bab 8 [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Salah menentukan koordinat sisa jalur setelah transit sehingga jumlah panjang langkah tidak lagi tepat $(m-x)+(n-y)$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum binomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun jebakan paling sering dalam ekspansi binomial, ekstraksi suku, tanda negatif, serta penggunaan identitas, dilengkapi contoh tandingan (counterexample) konkret.</p>
  <details>
  <summary><h3>A. Kekeliruan $(x+y)^n = x^n + y^n$ (mimpi mahasiswa baru)</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kesalahan distribusi pangkat terhadap penjumlahan dengan contoh tandingan numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi dan membantah klaim keliru $(x+y)^n = x^n + y^n$ dengan contoh angka serta menghitung suku silang yang hilang.</p>
  <h4>Poin bahasan</h4><p>Selisih $(x+y)^n - (x^n+y^n) = \sum_{k=1}^{n-1}\binom{n}{k}x^{n-k}y^k$; kapan persamaan itu kebetulan benar (misal $x=0$, $y=0$, atau $n=1$); catatan konteks aritmetika modulo prima $p$ (di luar domain real).</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh tandingan (counterexample) adalah satu pasangan nilai $(x,y)$ dalam domain yang membuat ruas kiri $\ne$ ruas kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: substitusi $x=1, y=1$. Ruas kiri bernilai $2^n$, sedangkan ruas kanan bernilai $2$. Untuk $n \ge 2$, selalu $2^n \gt 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $x=2, y=3, n=2$: $(2+3)^2 = 25$, sedangkan $2^2 + 3^2 = 13$ (kehilangan suku silang $2(2)(3)=12$). Latihan: hitung besar suku silang yang hilang pada $(3+4)^3$ dibanding $3^3+4^3$ ($343 - 91 = 252$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk bilangan real/kompleks biasa; sifat $(x+y)^p \equiv x^p + y^p \pmod p$ masuk ranah teori bilangan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang peringatan di Bab 1.A dan Bab 4.A [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan benar karena pernah melihatnya berlaku untuk $n=1$ atau salah satu suku bernilai $0$.</p>
  </details>
  <details>
  <summary><h3>B. Lupa memangkatkan konstanta di dalam kurung</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan umum saat mengekspansi $(ax + by)^n$ ketika $a \ne 1$ atau $b \ne 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan konstanta pengali dari variabel menggunakan kurung eksplisit sebelum mengevaluasi pangkat.</p>
  <h4>Poin bahasan</h4><p>Perbedaan $ax^{n-k}$ dengan $(ax)^{n-k} = a^{n-k} x^{n-k}$; dampak kesalahan terhadap uji substitusi $x=1, y=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $(ax+by)^n$, faktor numerik penuh di indeks $k$ adalah $\binom{n}{k} a^{n-k} b^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji audit: jumlahkan seluruh koefisien hasil akhir dan bandingkan dengan $(a+b)^n$. Bila tidak sama, periksa ulang perpangkatan $a^{n-k}$ dan $b^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(2x+3)^3$, hasil salah $8x^3 + 18x^2 + 18x + 27$ berjumlah $71 \ne 5^3 = 125$. Perbaikan: $8x^3 + 3(4)(3)x^2 + 3(2)(9)x + 27 = 8x^3 + 36x^2 + 54x + 27$ (jumlah $125$). Latihan: perbaiki klaim salah $(3a-2b)^2 = 3a^2 - 6ab + 2b^2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk binomial dengan koefisien konstanta real.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan yang sering muncul pada Bab 4.E dan Bab 6 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Hanya memangkatkan konstanta pada suku pertama dan terakhir, tetapi melupakannya pada suku-suku tengah.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan tanda negatif pada pangkat genap dan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menertibkan perlakuan tanda minus pada $(x - y)^n$ dan $(-x - y)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari kesalahan tanda pada suku tengah $(x-y)^n$ maupun saat mengekstrak koefisien bernilai negatif.</p>
  <h4>Poin bahasan</h4><p>Aturan $(-1)^k = +1$ bila $k$ genap dan $-1$ bila $k$ ganjil; faktorkan $(-1)^n$ terlebih dahulu untuk $(-x-y)^n = (-1)^n(x+y)^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $u, v$: $(-u-v)^n = (-1)^n(u+v)^n$ dan $(u-v)^n = \sum_{k=0}^n \binom{n}{k}(-1)^k u^{n-k} v^k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menghadapi $(-ax - by)^n$, keluarkan $(-1)^n$ di awal sehingga seluruh suku di dalam kurung positif, lalu terapkan tanda $(-1)^n$ di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Ekspansi $(-x-2)^3 = (-1)^3(x+2)^3 = -(x^3+6x^2+12x+8) = -x^3-6x^2-12x-8$. Cek pada $x=1$: $(-3)^3 = -27$, cocok dengan $-1-6-12-8=-27$. Latihan: tentukan tanda koefisien $x^3$ pada $(2-x)^7$ (k=4 genap, positif: $+\binom{7}{4}2^3 = +280$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pangkat negatif seperti $(1-x)^{-n}$.</p>
  <h4>Keterkaitan</h4><p>Memperkuat disiplin tanda Bab 4.D dan Bab 5.A [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $(-x)^4 = -x^4$ karena tidak membungkus tanda negatif di dalam kurung pangkat.</p>
  </details>
  <details>
  <summary><h3>D. Geser indeks suku ke-$k$ vs suku ke-$(k+1)$</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan *off-by-one* pada nomor baris segitiga Pascal dan nomor suku ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara otomatis antara indeks eksponen $k$, nomor urut suku $k+1$, dan indeks baris berbasis nol $n$.</p>
  <h4>Poin bahasan</h4><p>Tiga sumber utama *off-by-one*: memulai baris segitiga dari $1$, memasukkan $k=r$ untuk suku ke-$r$, dan lupa bahwa $(x+y)^n$ punya $n+1$ suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel padanan: suku ke-1 $\leftrightarrow k=0$; suku ke-2 $\leftrightarrow k=1$; suku ke-$r \leftrightarrow k=r-1$; suku ke-$(n+1) \leftrightarrow k=n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menghitung, selalu tulis secara eksplisit baris: `diminta suku ke-r, maka k = r - 1` dan `pangkat x = n - k, pangkat y = k`.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x+y)^8$, suku ke-$5$ memiliki $k = 4$, bukan $k=5$. Hasil benar: $\binom{8}{4}x^4y^4 = 70x^4y^4$, bukan $\binom{8}{5}x^3y^5 = 56x^3y^5$. Latihan: identifikasi nilai $k$ untuk suku ke-$7$ dari $(a+b)^{10}$ ($k=6$, koefisien $210$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan suku diurutkan berdasarkan pangkat $x$ menurun.</p>
  <h4>Keterkaitan</h4><p>Melindungi pembaca dari jebakan indeks Bab 2.A dan Bab 5.A [S2] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku ke-$n$ adalah suku terakhir dari $(x+y)^n$, padahal suku terakhir adalah suku ke-$(n+1)$.</p>
  </details>
  <details>
  <summary><h3>E. Menerapkan identitas di luar domain validitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kasus gagal saat identitas digunakan pada indeks negatif, pecahan, atau $n=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa syarat indeks sebelum memakai rumus $\sum (-1)^k\binom{n}{k}=0$, $E_n=O_n=2^{n-1}$, dan tongkat hoki.</p>
  <h4>Poin bahasan</h4><p>Pengecualian $n=0$ pada jumlah bergantian dan separuh baris; syarat $n \ge 1$ pada $\sum k\binom{n}{k} = n2^{n-1}$; syarat awal $i=r$ pada tongkat hoki.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain baku identitas: setiap rumus disertai syarat batas indeks (misal $n \ge 1$, $0 \le r \le n$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menempelkan rumus identitas, cek 3 pertanyaan: (1) apakah $n$ memenuhi batas bawah? (2) apakah batas bawah sigma tepat? (3) apakah koefisien murni tanpa bobot tambahan?</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim keliru: $\sum_{i=2}^{5}\binom{i}{1} = \binom{6}{2} = 15$. Padahal nilai aslinya $2+3+4+5 = 14$, karena suku $\binom{1}{1}=1$ tidak ada di awal (harusnya $\binom{6}{2}-\binom{2}{2}=14$). Latihan: temukan kesalahan pada klaim $\sum_{k=0}^{0}(-1)^k\binom{0}{k} = 0$ (nilai asli $1$).</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada identitas inti yang dicakup pada Bab 7 sampai Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi daftar periksa audit mandiri sebelum masuk latihan Bab 13 dan Bab 14 [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menghafal sisi kanan identitas tanpa menyertakan syarat batas yang menempel pada teorema.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan ekspansi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rangkaian latihan bertahap untuk menjabarkan ekspansi binomial dari tingkat dasar hingga kombinasi pecahan, akar sederhana, dan evaluasi numerik.</p>
  <details>
  <summary><h3>A. Ekspansi dasar pangkat 3 sampai 6</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran membaca segitiga Pascal dan menuliskan urutan eksponen menurun-menaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan $(x+y)^n$ dan $(x-y)^n$ untuk $n \in \{3,4,5,6\}$ dengan akurasi 100% dan waktu singkat.</p>
  <h4>Poin bahasan</h4><p>Pola koefisien `1,3,3,1`, `1,4,6,4,1`, `1,5,10,10,5,1`, `1,6,15,20,15,6,1`; pemeriksaan jumlah koefisien dan simetri.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap latihan diperiksa memakai dua uji: uji jumlah koefisien ($2^n$ atau $0$) dan uji derajat homogen $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kerangka koefisien dulu, lalu pasangkan $x^n, x^{n-1}y, \dots, y^n$, terakhir selipkan tanda bila binomial berupa selisih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $(u-v)^5 = u^5 - 5u^4v + 10u^3v^2 - 10u^2v^3 + 5uv^4 - v^5$ (uji $u=1,v=1 \to 0$; uji $u=2,v=1 \to 1 = 32-80+80-40+10-1$). Latihan: ekspansi penuh $(m+n)^6$ dan $(p-q)^4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pangkat $n \le 6$ dan koefisien satuan $1$ atau $-1$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2 dan Bab 4 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan salah satu suku tengah pada $n=6$ sehingga hanya menulis 6 suku alih-alih 7.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi dengan koefisien numerik tak-satuan</h3></summary>
  <p><strong>Catatan:</strong> Melatih ekspansi berbentuk $(ax+by)^n$ dan $(ax-by)^n$ dengan disiplin pangkat konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjabarkan ekspansi dengan konstanta bulat kecil $2, 3, 4$ tanpa keliru mengalikan faktor numerik.</p>
  <h4>Poin bahasan</h4><p>Tabel tiga baris (koefisien binomial, pangkat $a^{n-k}$, pangkat $b^k$); perkalian kolom demi kolom; uji akhir dengan $(a+b)^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $c_k = \binom{n}{k} a^{n-k} b^k$ untuk $k=0,1,\dots,n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 4 baris: indeks $k$, $\binom{n}{k}$, $(ax)^{n-k}$, $(by)^k$. Kalikan vertikal untuk setiap suku.</p>
  <h4>Contoh &amp; latihan</h4><p>$(2x + 3y)^4 = 16x^4 + 96x^3y + 216x^2y^2 + 216xy^3 + 81y^4$. Uji $x=y=1$: $16+96+216+216+81 = 625 = 5^4$. Latihan: ekspansi $(3x-2)^4$ dan uji pada $x=1$ ($1 = 81-216+216-96+16$).</p>
  <h4>Batas Cakupan</h4><p>Koefisien dibatasi bilangan bulat kecil agar aritmetika dapat diperiksa tanpa kalkulator.</p>
  <h4>Keterkaitan</h4><p>Mengatasi jebakan Bab 12.B dengan latihan tabel terstruktur [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Keliru mengalikan $6 \cdot 4 \cdot 9$ pada suku tengah $(2x+3y)^4$ atau lupa menguji jumlah koefisien.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi yang memuat pecahan dan eksponen negatif</h3></summary>
  <p><strong>Catatan:</strong> Menangani bentuk $(x + 1/x)^n$ atau $(2x - 1/(2x))^n$ secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan suku-suku berpangkat negatif dan menata hasil dari pangkat tertinggi ke terendah.</p>
  <h4>Poin bahasan</h4><p>Aturan $(x^{-1})^k = x^{-k}$; penyederhanaan $x^{n-k}\cdot x^{-k} = x^{n-2k}$; munculnya suku konstan saat $n$ genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain mensyaratkan $x \ne 0$ karena terdapat pembagian oleh $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $1/x$ sebagai $x^{-1}$, terapkan rumus binomial, sederhanakan eksponen $n-2k$, lalu kembalikan eksponen negatif ke bentuk pecahan bila diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>$(x + \frac{1}{x})^4 = x^4 + 4x^2 + 6 + \frac{4}{x^2} + \frac{1}{x^4}$. Cek pada $x=2$: $(2{,}5)^4 = 39{,}0625$, sama dengan $16 + 16 + 6 + 1 + 0{,}0625$. Latihan: ekspansi $(x - \frac{2}{x})^3$ ($x^3 - 6x + \frac{12}{x} - \frac{8}{x^3}$).</p>
  <h4>Batas Cakupan</h4><p>Wajib mencantumkan syarat $x \ne 0$; ekspansi takhingga deret Laurent di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperluas contoh Bab 5.C ke penjabaran penuh [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $x^3 \cdot x^{-1} = x^4$ alih-alih $x^2$ atau tidak menyederhanakan konstanta pecahan.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi yang memuat bentuk akar sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan $(a + \sqrt{b})^n + (a - \sqrt{b})^n$ dan selisihnya dengan saling menghapus suku irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan penjumlahan atau pengurangan pasangan konjugat binomial untuk menghilangkan seluruh suku pangkat ganjil atau genap.</p>
  <h4>Poin bahasan</h4><p>Pembatalan suku ganjil pada $(a+\sqrt{b})^n + (a-\sqrt{b})^n = 2\sum_{j}\binom{n}{2j} a^{n-2j} b^j$; pembatalan suku genap pada selisihnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $b \ge 0$ (atau $b$ kuadrat tak-sempurna), pasangan konjugat adalah $(a+\sqrt{b})$ dan $(a-\sqrt{b})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kedua ekspansi sejajar, jumlahkan (sisa indeks $k$ genap dikali $2$) atau kurangkan (sisa indeks $k$ ganjil dikali $2$), lalu ganti $(\sqrt{b})^{2j} = b^j$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $(\sqrt{2}+1)^4 + (\sqrt{2}-1)^4 = 2\left[(\sqrt{2})^4 + \binom{4}{2}(\sqrt{2})^2(1)^2 + 1^4\right] = 2(4 + 12 + 1) = 34$. Latihan: hitung $(2+\sqrt{3})^3 - (2-\sqrt{3})^3$ (hasil: $2(3\cdot 4\sqrt{3} + 3\sqrt{3}) = 30\sqrt{3}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ekspresi konjugat akar kuadrat; sifat lapangan bilangan aljabar berada di cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemisahan suku genap/ganjil Bab 9.C ke bilangan real [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor pengali $2$ saat menggabungkan dua suku yang sama dari kedua ekspansi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi numerik dan aproksimasi perpangkatan bulat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan teorema binomial untuk menghitung bilangan seperti $99^4$, $101^5$, dan sisa pembagian sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah basis bilangan bulat ke dekat kelipatan $10$ atau $100$ untuk menghitung pangkat tepat maupun sisa modulo.</p>
  <h4>Poin bahasan</h4><p>Pemisahan $99 = 100 - 1$ dan $101 = 100 + 1$; aplikasi pada kongruensi modulo $m$ di mana suku yang memuat $m$ gugur.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemecahan $N^n = (B \pm d)^n$ dengan $B$ kelipatan basis dan $d$ kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $B$ sehingga $B^k$ mudah dihitung. Untuk mencari sisa bagi $N^n$ oleh $B$, buang semua suku dengan pangkat $B \ge 1$, sisakan $(\pm d)^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $99^3 = (100-1)^3 = 1{.}000{.}000 - 30{.}000 + 300 - 1 = 970{.}299$. Cari sisa $17^{20}$ dibagi $16$: $(16+1)^{20} \equiv 1^{20} = 1 \pmod{16}$. Latihan: hitung $103^3$ tepat ($1{.}092{.}727$) dan sisa $15^{10}$ dibagi $16$ ($1$).</p>
  <h4>Batas Cakupan</h4><p>Hanya komputasi aritmetika bulat; aproksimasi galat desimal di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.E pada aritmetika modular elementer [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa tanda negatif ketika menghitung sisa $(16-1)^{11} \equiv (-1)^{11} \equiv 15 \pmod{16}$ (bukan $-1$ sebagai sisa baku).</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan suku tertentu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah kecepatan dan ketepatan ekstraksi suku target, suku konstan, pasangan suku berurutan, dan penentuan parameter tak diketahui dari koefisien.</p>
  <details>
  <summary><h3>A. Ekstraksi suku tertentu satu variabel</h3></summary>
  <p><strong>Catatan:</strong> Latihan terfokus menemukan $[x^m]$ dan suku penuh pada $(ax^p + bx^q)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak koefisien target $x^m$ dengan tingkat akurasi tinggi dan membuktikan ketidakadaan suku bila $k$ tidak bulat.</p>
  <h4>Poin bahasan</h4><p>Model eksponen positif dan negatif; pemeriksaan rentang $0 \le k \le n$; pemeriksaan tanda dan pangkat konstanta.</p>
  <h4>Definisi &amp; notasi</h4><p>Target dicari melalui penyelesaian $p(n-k)+qk = m$ dengan syarat $k \in \{0,\dots,n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah standar: tulis $T_{k+1}$, isolasi eksponen $x$, pecahkan $k$, validasi domain $k$, lalu hitung nilai numerik koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari $[x^4](3x^2 - 1/x)^5$: $2(5-k)-k = 10-3k = 4 \implies k=2$. Koefisien: $\binom{5}{2}3^3(-1)^2 = 10 \cdot 27 \cdot 1 = 270$. Latihan: cari $[x^2](x^3 + 2/x)^6$ ($18-4k=2 \implies k=4$; hasil: $\binom{6}{4}2^4 = 240$).</p>
  <h4>Batas Cakupan</h4><p>Hanya satu variabel $x$; kasus dua variabel di subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Penguatan teknis atas Bab 5 dan Bab 6.A [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Salah menyelesaikan tanda saat memindahkan suku pada persamaan $10 - 3k = 4$.</p>
  </details>
  <details>
  <summary><h3>B. Mencari parameter $a$ atau $n$ dari koefisien yang diketahui</h3></summary>
  <p><strong>Catatan:</strong> Membalik masalah ekstraksi: diketahui nilai koefisien, tentukan konstanta $a$ atau pangkat $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecahkan persamaan koefisien seperti $[x^3](1+ax)^6 = 160$ atau perbandingan dua koefisien berurutan.</p>
  <h4>Poin bahasan</h4><p>Substitusi nilai $k$ target ke rumus koefisien untuk membentuk persamaan dalam $a$ atau $n$; verifikasi apakah semua akar memenuhi domain soal.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan parameter: $\binom{n}{k} a^{n-k} b^k = C$, dengan $C$ diberikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi indeks $k$ dari derajat variabel yang disebut; (2) samakan rumus koefisien dengan $C$; (3) selesaikan untuk parameter yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $[x^3](1+ax)^6 = 160$, maka $\binom{6}{3}a^3 = 160 \implies 20a^3 = 160 \implies a^3 = 8 \implies a = 2$. Latihan: jika koefisien $x^2$ pada $(1+x)^n$ adalah $36$, cari $n \ge 2$ ($\frac{n(n-1)}{2}=36 \implies n=9$).</p>
  <h4>Batas Cakupan</h4><p>Akar real tunggal atau kuadratik sederhana; akar kompleks nonreal tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teknik persamaan koefisien Bab 3.E dan Bab 6.A [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa kedua akar $\pm a$ ketika pangkat parameter genap (misal $a^2 = 9 \implies a = 3$ atau $a = -3$).</p>
  </details>
  <details>
  <summary><h3>C. Menentukan hubungan dua suku berurutan</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah tiga koefisien berurutan yang membentuk barisan aritmetika atau memiliki rasio tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sistem persamaan dari rasio dua pasang koefisien berurutan untuk menemukan $n$ dan $k$.</p>
  <h4>Poin bahasan</h4><p>Rasio $\frac{\binom{n}{k}}{\binom{n}{k-1}} = \frac{n-k+1}{k}$ dan $\frac{\binom{n}{k+1}}{\binom{n}{k}} = \frac{n-k}{k+1}$; penyederhanaan menjadi sistem linear dua variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga koefisien berurutan: $c_{k-1} = \binom{n}{k-1}, c_k = \binom{n}{k}, c_{k+1} = \binom{n}{k+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi persamaan yang berdekatan sehingga semua faktorial terhapus. Selesaikan sistem linear untuk $n$ dan $k$, lalu periksa kecocokan nilai asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui rasio $\binom{n}{k-1} : \binom{n}{k} : \binom{n}{k+1} = 1 : 3 : 5$. Dari $c_k/c_{k-1} = 3 \implies n-k+1=3k \implies n=4k-1$. Dari $c_{k+1}/c_k = 5/3 \implies 3(n-k)=5(k+1) \implies 3n=8k+5$. Substitusi: $12k-3=8k+5 \implies 4k=8 \implies k=2, n=7$. (Cek: $7, 21, 35 \to 1:3:5$). Latihan: cari $n$ jika tiga koefisien $\binom{n}{4}, \binom{n}{5}, \binom{n}{6}$ membentuk barisan aritmetika ($n=7$ atau $n=14$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk koefisien binomial murni $(1+x)^n$ berurutan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung rumus rasio berurutan Bab 3.D [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menulis pembilang rasio $\binom{n}{k}/\binom{n}{k-1}$ sebagai $n-k$ alih-alih $n-k+1$.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi pada produk dua binomial berpangkat berbeda</h3></summary>
  <p><strong>Catatan:</strong> Latihan konvolusi $[x^t](a+bx)^m(c+dx)^n$ termasuk kasus konstanta dan suku negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak koefisien dari perkalian dua ekspansi binomial dengan pencatatan pasangan terurut yang bebas keliru.</p>
  <h4>Poin bahasan</h4><p>Pasangan $(i,j)$ dengan $i+j=t$; penyaringan batas atas $i \le m, j \le n$; penggabungan tanda positif dan negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$[x^t]\bigl((a+bx)^m(c+dx)^n\bigr) = \sum_{i=\max(0,t-n)}^{\min(t,m)} \binom{m}{i}a^{m-i}b^i \binom{n}{t-i}c^{n-t+i}d^{t-i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tabel kecil 4 kolom: $i$, $j=t-i$, $[x^i]P$, $[x^j]Q$, dan kolom hasil kali. Jumlahkan kolom terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari $[x^3](1+x)^5(1-2x)^4$: untuk $(i,j)=(3,0): 10\cdot 1=10$; $(2,1): 10\cdot(-8)=-80$; $(1,2): 5\cdot 24=120$; $(0,3): 1\cdot(-32)=-32$. Total $10-80+120-32 = 18$. Latihan: hitung $[x^2](2+x)^4(1-x)^5$ (hasil: $24(10) + 32(-5) + 16(1) = 96$).</p>
  <h4>Batas Cakupan</h4><p>Maksimal dua faktor binomial berpangkat bulat taknegatif.</p>
  <h4>Keterkaitan</h4><p>Penguatan praktis atas Bab 6.B dan Bab 8.C [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa pangkat $a^{m-i}$ ketika $a \ne 1$ pada faktor pertama.</p>
  </details>
  <details>
  <summary><h3>E. Menemukan suku rasional atau suku bulat dalam ekspansi akar</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi indeks $k$ yang membuat semua pangkat akar menjadi bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan banyak suku rasional (bebas akar) dalam ekspansi $(\sqrt[p]{a} + \sqrt[q]{b})^n$.</p>
  <h4>Poin bahasan</h4><p>Syarat $p \mid (n-k)$ dan $q \mid k$ secara serentak (bila $a, b$ bebas kuadrat/pangkat); pencacahan nilai $k$ dalam $[0,n]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku ke-$(k+1)$ rasional bila eksponen $a^{(n-k)/p}$ dan $b^{k/q}$ keduanya bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh kelipatan $q$ dalam $[0,n]$, lalu saring yang memenuhi $(n-k) \equiv 0 \pmod p$. Hitung banyaknya atau jumlahkan nilainya bila diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(2^{1/2} + 3^{1/3})^{12}$: butuh $k$ kelipatan $3$ ($k \in \{0,3,6,9,12\}$) dan $12-k$ kelipatan $2$ ($k$ genap). Irisannya $k \in \{0,6,12\}$, jadi ada tepat $3$ suku rasional. Latihan: tentukan banyak suku rasional pada $(5^{1/2} + 2^{1/5})^{20}$ ($k \in \{0,10,20\}$, ada $3$ suku).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $a, b$ prima atau saling bebas sehingga hasil kali akar tidak kebetulan menjadi rasional.</p>
  <h4>Keterkaitan</h4><p>Memadukan syarat eksponen Bab 5.C dengan keterbagian dasar [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa keterbagian salah satu eksponen tanpa memastikan keduanya bulat sekaligus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita koefisien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah kontekstual diskret ke dalam bahasa koefisien binomial, segitiga Pascal, dan ekspansi $(1+x)^n$.</p>
  <details>
  <summary><h3>A. Pilihan biner dan string dengan jumlah bit tertentu</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pesan biner, sakelar lampu, dan kartu benar-salah dengan koefisien $\binom{n}{k}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan soal cerita keputusan ya/tidak sebanyak $n$ langkah menjadi pencarian koefisien $x^k$ pada $(1+x)^n$.</p>
  <h4>Poin bahasan</h4><p>Model satu posisi bernilai $1$ (tidak terpilih) atau $x$ (terpilih); koefisien $x^k$ menghitung tepat banyak konfigurasi dengan $k$ pilihan aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pencacah $(1+x)^n = \sum_{k=0}^n \binom{n}{k} x^k$, di mana eksponen $k$ merekam banyak bit `1`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan total posisi independen $n$; (2) tandai target jumlah bit/pilihan $k$; (3) ekstrak $[x^k](1+x)^n = \binom{n}{k}$ (atau jumlahkan untuk syarat "paling sedikit/paling banyak").</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah panel memiliki $8$ sakelar. Banyak konfigurasi dengan tepat $3$ sakelar menyala adalah $\binom{8}{3} = 56$. Banyak konfigurasi dengan minimal $6$ menyala adalah $\binom{8}{6}+\binom{8}{7}+\binom{8}{8} = 28+8+1 = 37$. Latihan: hitung banyak kode biner 10-bit yang memiliki tepat 4 angka `1` ($\binom{10}{4}=210$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk penghitungan banyak konfigurasi diskret (deterministik), bukan peluang sukses Bernoulli.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 07 dengan konsep dasar pencacahan string Buku 01 dan Buku 05 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dengan $2^n$ atau mencampuradukkan "tepat $k$" dengan "paling banyak $k$".</p>
  </details>
  <details>
  <summary><h3>B. Pembentukan tim dari dua kelompok dengan kuota total</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model Vandermonde pada seleksi panitia, beasiswa, dan delegasi lomba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan syarat kuota minimal/maksimal antar-kelompok menjadi jumlahan suku Vandermonde.</p>
  <h4>Poin bahasan</h4><p>Tanpa syarat komposisi berlaku $\binom{m+n}{r}$; dengan syarat minimal $a$ dari kelompok pertama, jumlahkan $\sum_{k=a}^{r}\binom{m}{k}\binom{n}{r-k}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua kelompok saling lepas berukuran $m$ dan $n$, total terpilih $r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi semua nilai $k$ valid dari kelompok pertama, hitung $\binom{m}{k}\binom{n}{r-k}$ per kasus, lalu jumlahkan. Untuk seluruh $k$ mungkin, langsung gunakan $\binom{m+n}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $6$ teknisi dan $5$ analis dipilih tim $4$ orang dengan minimal $2$ teknisi: $k=2: \binom{6}{2}\binom{5}{2}=150$; $k=3: \binom{6}{3}\binom{5}{1}=100$; $k=4: \binom{6}{4}\binom{5}{0}=15$. Total $265$. Latihan: verifikasi komplemennya ($\binom{11}{4} - (k=0) - (k=1) = 330 - 5 - 60 = 265$).</p>
  <h4>Batas Cakupan</h4><p>Setiap individu hanya berada di tepat satu kelompok (tidak ada keanggotaan ganda).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung model Vandermonde Bab 8.B ke kasus terapan [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan cara pilih minimal 2 lalu sisa bebas $\binom{6}{2}\binom{9}{2}$, yang menghasilkan hitung ganda masif.</p>
  </details>
  <details>
  <summary><h3>C. Rute kota pada kisi jalan satu arah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak rute terpendek dan rute yang wajib melewati atau menghindari satu persimpangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan peta jalan grid persegi panjang sebagai koefisien binomial dan menghitung rute lewat titik wajib.</p>
  <h4>Poin bahasan</h4><p>Total langkah $m+n$ dengan $m$ ke timur dan $n$ ke utara; rute lewat titik $P(a,b)$ bernilai $\binom{a+b}{a}\binom{(m-a)+(n-b)}{m-a}$; rute menghindari $P$ memakai komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak Manhattan dari $(0,0)$ ke $(m,n)$ adalah $m+n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisah perjalanan di titik transit $P(a,b)$, hitung banyak rute segmen 1 dan segmen 2, lalu kalikan. Untuk larangan titik $P$, kurangkan hasil tersebut dari total $\binom{m+n}{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kurir berjalan dari $(0,0)$ ke $(5,4)$: total $\binom{9}{4} = 126$ rute. Jika persimpangan $(2,2)$ tutup: rute lewat $(2,2)$ adalah $\binom{4}{2}\binom{5}{2} = 6 \cdot 10 = 60$. Rute aman $= 126 - 60 = 66$. Latihan: hitung rute dari $(0,0)$ ke $(6,3)$ yang wajib melewati $(3,1)$ ($\binom{4}{1}\binom{5}{2}=40$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rute tanpa memutar balik (hanya timur dan utara); dua titik halangan berturutan memerlukan inklusi-eksklusi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan tafsir jalur kisi Bab 11.E ke soal cerita navigasi [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan banyak rute segmen pertama dan kedua alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>D. Pola papan Galton (quincunx) sebagai penghitungan jalur</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan jatuhnya bola melalui baris pasak segitiga dengan entri Segitiga Pascal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah lintasan berbeda menuju tiap wadah dasar papan Galton menggunakan $\binom{n}{k}$.</p>
  <h4>Poin bahasan</h4><p>Setiap pasak membagi lintasan ke kiri (`K`) atau kanan (`R`); posisi wadah ke-$k$ (dari kiri, mulai $0$) dicapai melalui tepat $k$ belokan kanan dari $n$ baris pasak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada papan Galton $n$ tingkat terdapat $n+1$ wadah dasar berindeks $k=0,1,\dots,n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyak lintasan menuju wadah ke-$k$ adalah $\binom{n}{k}$; jumlah seluruh lintasan dari puncak adalah $2^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada papan $6$ tingkat terdapat $2^6 = 64$ lintasan total. Wadah tengah ($k=3$) dapat dicapai melalui $\binom{6}{3} = 20$ lintasan, sedangkan dua wadah ujung ($k=0$ dan $k=6$) masing-masing hanya $1$ lintasan. Latihan: tentukan wadah mana saja yang paling banyak jalur pada papan $7$ tingkat ($k=3$ dan $k=4$, masing-masing $35$ lintasan).</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung *banyak jalur kombinatorial*, tidak menghitung peluang maupun pendekatan kurva normal (milik cabang Probabilitas).</p>
  <h4>Keterkaitan</h4><p>Memberi gambaran fisik yang hidup bagi Segitiga Pascal Bab 2 [S2] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap papan $n$ tingkat memiliki $n$ wadah alih-alih $n+1$ wadah.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung konfigurasi sudut dan jabat tangan dalam graf lengkap</h3></summary>
  <p><strong>Catatan:</strong> Memakai kolom $k=2$ dan $k=3$ segitiga Pascal untuk menghitung sisi dan segitiga pada $n$ titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal cerita jabat tangan, diagonal poligon, dan segitiga dari $n$ titik tak-segaris dengan $\binom{n}{2}$ dan $\binom{n}{3}$.</p>
  <h4>Poin bahasan</h4><p>Jabat tangan berpasangan $\binom{n}{2}$; diagonal segi-$n$ cembung $\binom{n}{2} - n = \frac{n(n-3)}{2}$; banyak segitiga dari $n$ titik posisi umum $\binom{n}{3}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi umum berarti tidak ada tiga titik yang segaris (kolinear).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan objek tak-berurutan (jabat tangan A-B sama dengan B-A). Untuk diagonal poligon, kurangkan $n$ sisi tepi dari $\binom{n}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segi-$8$ cembung: banyak diagonal adalah $\binom{8}{2} - 8 = 28 - 8 = 20$. Dari $8$ titik posisi umum dapat dibuat $\binom{8}{3} = 56$ segitiga. Latihan: jika ada tepat $66$ jabat tangan antar-peserta rapat, berapa jumlah pesertanya? ($\binom{n}{2}=66 \implies n=12$).</p>
  <h4>Batas Cakupan</h4><p>Jika ada titik-titik segaris, kurangkan $\binom{m}{3}$ untuk setiap himpunan $m$ titik kolinear; pembahasan teori graf umum ada di cabang Graf.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bilangan segitiga dan tetrahedral Bab 2.B dengan geometri diskret [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak diagonal segi-$n$ sama dengan $\binom{n}{2}$ karena lupa mengurangkan $n$ sisi poligon.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Pascal dan kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan rekurensi segitiga Pascal dengan perhitungan kombinasi praktis, termasuk struktur Fibonacci pada diagonal dangkal dan komputasi tabel dinamis.</p>
  <details>
  <summary><h3>A. Tabel segitiga Pascal sebagai kalkulator kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Memakai konstruksi penjumlahan murni untuk menghitung $\binom{n}{k}$ tanpa overflow faktorial besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel baris $0$ sampai $n$ secara penjumlahan berulang guna menghindari perhitungan faktorial besar.</p>
  <h4>Poin bahasan</h4><p>Perbandingan beban hitung faktorial ($n!$) dengan penjumlahan lokal Pascal; pemotongan kolom pada $j \le k$ saja bila hanya butuh satu nilai $\binom{n}{k}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel segitiga terpotong memiliki dimensi baris $0..n$ dan kolom $0..\min(i,k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inisialisasi $T(i,0)=1$. Untuk tiap baris $i$ dari $1$ sampai $n$, isi $T(i,j)=T(i-1,j-1)+T(i-1,j)$ cukup hingga kolom $j=\min(i,k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung $\binom{8}{3}$ tanpa faktorial: cukup susun kolom $0,1,2,3$ sampai baris 8: baris 4 (`1,4,6,4`), baris 5 (`1,5,10,10`), baris 6 (`1,6,15,20`), baris 7 (`1,7,21,35`), baris 8 (`1,8,28,56`). Hasil $\binom{8}{3}=56$. Latihan: ulangi tabel terpotong untuk mencari $\binom{7}{4}$ (hasil: $35$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk nilai $n, k$ kecil-menengah yang layak dikerjakan tangan atau tabel ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.A dengan efisiensi komputasi kombinasi Buku 05 [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menghitung seluruh kolom hingga $j=n$ saat target $k$ kecil, membuang waktu dan rawan salah jumlah.</p>
  </details>
  <details>
  <summary><h3>B. Diagonal dangkal dan barisan Fibonacci</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan entri sepanjang diagonal miring kanan-atas segitiga Pascal untuk menemukan bilangan Fibonacci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hubungan $F_{n+1} = \sum_{k=0}^{\lfloor n/2 \rfloor} \binom{n-k}{k}$ dan menafsirkannya lewat masalah pengubinan $1 \times n$.</p>
  <h4>Poin bahasan</h4><p>Posisi diagonal dangkal (naik 1 baris, geser kanan 1 kolom); bukti via identitas Pascal bahwa jumlah diagonal ke-$n$ memenuhi $S_n = S_{n-1} + S_{n-2}$; kaitan dengan ubin $1\times 1$ dan $1\times 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $F_1=1, F_2=1, F_3=2, F_4=3, F_5=5$, berlaku $F_{n+1} = \sum_{k=0}^{\lfloor n/2 \rfloor} \binom{n-k}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk indeks $n$, mulai dari $\binom{n}{0}$, lalu setiap langkah kurangi indeks atas $1$ dan tambah indeks bawah $1$ selama indeks bawah $\le$ indeks atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=5$: $\binom{5}{0} + \binom{4}{1} + \binom{3}{2} = 1 + 4 + 3 = 8 = F_6$. Pada $n=6$: $\binom{6}{0}+\binom{5}{1}+\binom{4}{2}+\binom{3}{3} = 1+5+6+1 = 13 = F_7$. Latihan: hitung diagonal dangkal untuk $n=7$ (hasil: $1+6+10+4 = 21 = F_8$).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan relasi dengan segitiga Pascal; penyelesaian umum rekurensi Fibonacci dibahas pada rumpun Rekursi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju rumpun 03 (Rekursi dan Fungsi Pembangkit) [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Berhenti terlalu awal atau melangkah melewati syarat $n-k \ge k$ sehingga memasukkan suku bernilai $0$ atau salah geser.</p>
  </details>
  <details>
  <summary><h3>C. Menghubungkan aturan Pascal dengan pemrograman dinamis dasar</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan logika pengisian baris satu arah dari belakang ke depan untuk menghemat ruang memori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri pembaruan satu array 1D `row[k] = row[k] + row[k-1]` dari kanan ke kiri guna menghasilkan baris ke-$n$ segitiga Pascal.</p>
  <h4>Poin bahasan</h4><p>Mengapa pembaruan dari kiri ke kanan menimpa nilai `row[k-1]` yang masih dibutuhkan; keuntungan ruang memori $O(k)$ dibanding tabel 2D $O(nk)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Array `row[0..n]` dimulai dengan `[1, 0, ..., 0]`. Pada langkah baris $i$, pembaruan berjalan mundur $j = i, i-1, \dots, 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pseudokode ringkas: `row[0]=1`; ulangi `i=1..n`: ulangi `j=i` turun ke `1`: `row[j] = row[j] + row[j-1]`.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari baris 3 `[1,3,3,1,0]`, pembaruan mundur untuk $i=4$: `j=4: 0+1=1`; `j=3: 1+3=4`; `j=2: 3+3=6`; `j=1: 3+1=4`. Hasil `[1,4,6,4,1]`. Latihan: telusuri manual satu langkah berikutnya ke baris 5 (`[1,5,10,10,5,1]`).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi bahasa pemrograman spesifik atau aritmetika presisi takhingga (BigInt).</p>
  <h4>Keterkaitan</h4><p>Menyajikan aplikasi algoritmik langsung dari rekurensi Bab 7 [S4] [S3].</p>
  <h4>Kesalahan umum</h4><p>Memperbarui indeks $j$ dari kiri ke kanan sehingga menghasilkan `[1, 4, 10, 20, 35]` alih-alih baris Pascal.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi berulang (*stars and bars*) dalam kacamata koefisien binomial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa banyak solusi bulat taknegatif $x_1+\dots+x_r = n$ tertulis sebagai $\binom{n+r-1}{r-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan jumlah kombinasi berulang sebagai koefisien binomial dan mengaitkannya dengan posisi entri di segitiga Pascal.</p>
  <h4>Poin bahasan</h4><p>Representasi $n$ bintang dan $r-1$ sekat; total $n+r-1$ posisi dengan memilih $r-1$ tempat bagi sekat; kesetaraan $\binom{n+r-1}{r-1} = \binom{n+r-1}{n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 0$ dan $r \ge 1$, banyak solusi bulat taknegatif $\sum_{j=1}^r x_j = n$ adalah $\left(\!\binom{r}{n}\!\right) = \binom{n+r-1}{r-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi $n$ (objek identik) dan $r$ (wadah berbeda). Masukkan ke $\binom{n+r-1}{r-1}$, lalu evaluasi melalui tabel Pascal atau faktorial.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi $6$ permen identik ke $4$ anak berbeda: $n=6, r=4 \implies \binom{6+4-1}{4-1} = \binom{9}{3} = 84$ cara. Bila tiap anak wajib dapat minimal $1$, sisa $n'=6-4=2$, memberi $\binom{2+4-1}{3} = \binom{5}{3} = 10$ cara. Latihan: hitung solusi bulat taknegatif $a+b+c = 7$ ($\binom{9}{2}=36$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk objek identik dan wadah berbeda tanpa batas atas tiap variabel (batas atas masuk inklusi-eksklusi).</p>
  <h4>Keterkaitan</h4><p>Menyambung materi kombinasi dengan pengulangan pada Buku 05 ke identitas Pascal [S2] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $r$ alih-alih $r-1$ sekat sehingga menghasilkan $\binom{n+r}{r}$ yang terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Koefisien binomial dan sifat keterbagian baris prima</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan fakta klasik bahwa $p \mid \binom{p}{k}$ untuk bilangan prima $p$ dan $1 \le k \le p-1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan keterbagian entri interior baris prima segitiga Pascal oleh $p$ menggunakan sifat faktor prima.</p>
  <h4>Poin bahasan</h4><p>Persamaan $k!(p-k)!\binom{p}{k} = p!$; karena $p$ prima, $p$ tidak membagi $k!$ maupun $(p-k)!$ saat $1 \le k \le p-1$, sehingga $p$ wajib membagi $\binom{p}{k}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $p \mid m$ berarti $p$ membagi habis $m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis $\binom{p}{k} k!(p-k)! = p!$; (2) amati faktor $p$ di ruas kanan; (3) karena seluruh faktor $k!$ dan $(p-k)!$ lebih kecil dari $p$, maka $p \nmid k!(p-k)!$; (4) simpulkan $p \mid \binom{p}{k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $p=7$: baris 7 adalah `1, 7, 21, 35, 35, 21, 7, 1`; seluruh entri interior ($7, 21, 35$) habis dibagi $7$. Bandingkan dengan $n=6$ (bukan prima): $\binom{6}{2}=15$ tidak habis dibagi $6$. Latihan: cek baris $p=5$ dan $n=4$ terhadap klaim ini.</p>
  <h4>Batas Cakupan</h4><p>Hanya bukti keterbagian dasar; pembuktian penuh Teorema Kecil Fermat dan Teorema Lucas berada di cabang Teori Bilangan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan catatan kontekstual Bab 12.A mengenai $(x+y)^p \equiv x^p + y^p \pmod p$ [S3] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menganggap sifat ini berlaku bagi semua $n$ ganjil (counterexample: $n=9, \binom{9}{3}=84$ tidak habis dibagi $9$).</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Gabungan identitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca memadukan beberapa identitas sekaligus (penyerapan, simetri, Pascal, Vandermonde, jumlah baris, dan tanda bergantian) untuk menyederhanakan jumlahan majemuk.</p>
  <details>
  <summary><h3>A. Jumlah koefisien berbobot kuadrat $k^2 \binom{n}{k}$</h3></summary>
  <p><strong>Catatan:</strong> Memecah $k^2 = k(k-1) + k$ agar dapat ditangani lewat dua penyerapan berturut-turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi $\sum_{k=0}^{n} k^2 \binom{n}{k} = n(n+1)2^{n-2}$ dengan teknik dekomposisi faktorial jatuh.</p>
  <h4>Poin bahasan</h4><p>Penulisan $k^2 = k(k-1) + k$; penyerapan ganda $k(k-1)\binom{n}{k} = n(n-1)\binom{n-2}{k-2}$; penggabungan suku $n(n-1)2^{n-2} + n2^{n-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n \ge 2$: $\sum_{k=0}^{n} k^2 \binom{n}{k} = n(n+1)2^{n-2}$ (untuk $n=1$ bernilai $1$, untuk $n=0$ bernilai $0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan menjadi dua jumlahan: $\sum k(k-1)\binom{n}{k} + \sum k\binom{n}{k} = n(n-1)2^{n-2} + 2n\cdot 2^{n-2} = n(n+1)2^{n-2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$: rumus memberi $4(5)2^2 = 80$. Cek langsung: $0^2(1) + 1^2(4) + 2^2(6) + 3^2(4) + 4^2(1) = 4+24+36+16 = 80$. Latihan: hitung $\sum_{k=0}^{5} k^2 \binom{5}{k}$ (hasil: $5(6)2^3 = 240$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk bobot polinomial derajat dua; derajat lebih tinggi memakai bilangan Stirling jenis kedua.</p>
  <h4>Keterkaitan</h4><p>Memperluas langsung Bab 9.E dan identitas penyerapan Bab 11.B [S1] [S3].</p>
  <h4>Kesalahan umum</h4><p>Menulis $k^2\binom{n}{k} = n^2\binom{n-1}{k-1}$, yang keliru karena penyerapan kedua memakai faktor $(n-1)$, bukan $n$.</p>
  </details>
  <details>
  <summary><h3>B. Identitas harmonis $\frac{1}{k+1}\binom{n}{k} = \frac{1}{n+1}\binom{n+1}{k+1}$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlahan berbentuk $\sum_{k=0}^{n} \frac{1}{k+1}\binom{n}{k}$ memakai penyerapan terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik arah penyerapan untuk menyederhanakan koefisien binomial dibagi $(k+1)$.</p>
  <h4>Poin bahasan</h4><p>Bukti faktorial $\frac{1}{k+1}\frac{n!}{k!(n-k)!} = \frac{1}{n+1}\frac{(n+1)!}{(k+1)!(n-k)!}$; aplikasi pada jumlah $\sum_{k=0}^{n} \frac{1}{k+1}\binom{n}{k} = \frac{2^{n+1}-1}{n+1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n, k \in \mathbb{Z}_{\ge 0}$: $\frac{1}{k+1}\binom{n}{k} = \frac{1}{n+1}\binom{n+1}{k+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap suku, keluarkan konstanta $\frac{1}{n+1}$, lalu jumlahkan sisa baris ke-$(n+1)$ minus suku pertama $\binom{n+1}{0}=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=3$: $\frac{1}{1}(1) + \frac{1}{2}(3) + \frac{1}{3}(3) + \frac{1}{4}(1) = 1 + 1{,}5 + 1 + 0{,}25 = 3{,}75 = \frac{15}{4} = \frac{2^4 - 1}{4}$. Latihan: evaluasi $\sum_{k=0}^{4} \frac{1}{k+1}\binom{4}{k}$ (hasil: $\frac{31}{5}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pembagi $(k+1)$; bentuk $\sum \frac{1}{k}\binom{n}{k}$ tidak menghasilkan bentuk tertutup sederhana yang sama.</p>
  <h4>Keterkaitan</h4><p>Menyajikan versi integral/terbalik dari identitas penyerapan [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan suku awal $\binom{n+1}{0}=1$ sehingga menulis $\frac{2^{n+1}}{n+1}$ alih-alih $\frac{2^{n+1}-1}{n+1}$.</p>
  </details>
  <details>
  <summary><h3>C. Gabungan Vandermonde dan penyerapan</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan jumlahan berbobot $\sum_{k=0}^{r} k \binom{m}{k} \binom{n}{r-k}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan penyerapan $k\binom{m}{k} = m\binom{m-1}{k-1}$ dengan Vandermonde untuk menghitung jumlah berbobot dua kelompok.</p>
  <h4>Poin bahasan</h4><p>Buang $k=0$; tarik keluar $m$; geser indeks $j = k-1$ sehingga menjadi $m\sum_{j=0}^{r-1}\binom{m-1}{j}\binom{n}{r-1-j} = m\binom{m+n-1}{r-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m \ge 1, n \ge 0, r \ge 1$: $\sum_{k=0}^{r} k \binom{m}{k}\binom{n}{r-k} = m\binom{m+n-1}{r-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) serap $k$ ke $\binom{m}{k}$; (2) keluarkan $m$; (3) cek jumlah indeks bawah baru $(k-1)+(r-k) = r-1$ konstan; (4) terapkan Vandermonde.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $m=3, n=4, r=3$: rumus memberi $3\binom{6}{2} = 3(15) = 45$. Cek langsung: $1\cdot\binom{3}{1}\binom{4}{2} + 2\cdot\binom{3}{2}\binom{4}{1} + 3\cdot\binom{3}{3}\binom{4}{0} = 1(18)+2(12)+3(1) = 45$. Latihan: evaluasi $\sum_{k=0}^{4} k\binom{5}{k}\binom{3}{4-k}$ (hasil: $5\binom{7}{3}=175$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk bobot linear $k$; bobot $k\cdot (r-k)$ memerlukan penyerapan pada kedua faktor sekaligus.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 8 dan Bab 11.B secara aljabar maupun kombinatorial [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $1$ dari indeks atas $m$ tetapi lupa bahwa total indeks bawah ikut turun menjadi $r-1$.</p>
  </details>
  <details>
  <summary><h3>D. Jumlahan berselang-seling genap dengan Vandermonde</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi $\sum_{k=0}^{n} (-1)^k \binom{n}{k}^2$ dengan perbandingan koefisien $(1-x^2)^n = (1-x)^n(1+x)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai tertutup $\sum_{k=0}^{n} (-1)^k \binom{n}{k}^2$ yang bergantung pada paritas $n$.</p>
  <h4>Poin bahasan</h4><p>Ekstraksi $[x^n]$ dari $(1-x^2)^n$: saat $n$ ganjil tidak ada suku $x^n$ sehingga hasilnya $0$; saat $n=2m$ genap hasilnya $(-1)^m\binom{2m}{m}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{k=0}^{n} (-1)^k \binom{n}{k}^2 = \begin{cases} 0, & n \text{ ganjil}, \\ (-1)^m \binom{2m}{m}, & n = 2m. \end{cases}$</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $(1-x)^n(1+x)^n = (1-x^2)^n$, cari koefisien $x^n$ di ruas kiri (menghasilkan jumlahan kuadrat bertanda) dan di ruas kanan (baca langsung).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$ ($m=2$): $(-1)^2\binom{4}{2} = +6$. Cek langsung: $1^2 - 4^2 + 6^2 - 4^2 + 1^2 = 1-16+36-16+1 = 6$. Pada $n=3$: $1^2 - 3^2 + 3^2 - 1^2 = 0$. Latihan: hitung $\sum_{k=0}^{6}(-1)^k\binom{6}{k}^2$ (hasil: $(-1)^3\binom{6}{3} = -20$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk eksponen $2$ pada koefisien binomial dengan tanda $(-1)^k$ murni.</p>
  <h4>Keterkaitan</h4><p>Menyandingkan hasil Bab 8.D dan Bab 10.A dengan bukti aljabar Bab 8.C [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai pada $n=4m+2$ bertanda positif karena $n$ genap, padahal $m=2j+1$ ganjil sehingga $(-1)^m = -1$.</p>
  </details>
  <details>
  <summary><h3>E. Identitas gabungan jumlah bobot kuadrat bertanda dan audit numerik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan identitas majemuk bernilai nol dan mengaudit setiap hasil dengan uji nilai kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi identitas gabungan dengan strategi substitusi nilai kecil $n=0,1,2,3,4$ sebelum merangkai bukti formal.</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan $\sum_{k=0}^{n} (-1)^k k^2 \binom{n}{k}$; kapan hasil bernilai $0$ ($n \ge 3$), nilai khusus $n=0$ ($0$), $n=1$ ($-1$), $n=2$ ($2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji audit tabel $n$ kecil: susun kolom $n$, nilai ruas kiri $L(n)$, dan kandidat ruas kanan $R(n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah $k^2 = k(k-1)+k$, terapkan penyerapan dua kali untuk memperoleh $n(n-1)\sum_{j=0}^{n-2}(-1)^j\binom{n-2}{j} - n\sum_{j=0}^{n-1}(-1)^j\binom{n-1}{j}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=2$: $0 - 1(2) + 4(1) = 2$. Pada $n=3$: $0 - 1(3) + 4(3) - 9(1) = -3+12-9 = 0$. Pada $n=4$: $-4 + 24 - 36 + 16 = 0$. Latihan: susun tabel verifikasi untuk $n=0,1,2,3,4$ dari identitas $\sum_{k=0}^n \binom{n}{k} 2^k = 3^n$.</p>
  <h4>Batas Cakupan</h4><p>Uji nilai kecil hanya mendeteksi kesalahan dan bukan bukti umum untuk seluruh $n$.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pendekatan pembuktian Bab 10.D dan Bab 12.E [S3] [S1].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua identitas yang cocok untuk $n=0,1,2$ otomatis benar untuk semua $n \ge 3$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus pembagian hadiah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep Buku 07 dalam satu kajian kasus terpadu: skema pembagian paket hadiah identik dan berbeda dengan kuota, bonus, dan verifikasi lintas metode.</p>
  <details>
  <summary><h3>A. Pemetaan skenario pembagian hadiah identik vs berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan dengan tegas empat skenario hadiah berdasarkan sifat keterbedaaan barang dan penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih model penghitungan tepat (binomial, *stars and bars*, atau fungsi pencacah) berdasarkan apakah hadiah dan penerima dapat dibedakan.</p>
  <h4>Poin bahasan</h4><p>Penerima berbeda dengan hadiah berbeda (paling banyak satu per penerima atau bebas); penerima berbeda dengan hadiah identik; identifikasi kapan koefisien binomial dipakai langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi: $H$ himpunan hadiah ($|H|=n$) dan $P$ himpunan penerima ($|P|=r$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanya dua hal: (1) apakah tiap hadiah unik? (2) apakah penerima boleh menerima lebih dari satu? Hadiah unik dan maksimal satu per penerima $\to$ permutasi/kombinasi; hadiah identik dan penerima unik bebas $\to$ $\binom{n+r-1}{r-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi $10$ kupon identik ke $4$ pemenang berbeda tanpa syarat minimal: $\binom{10+4-1}{3} = \binom{13}{3} = 286$ cara. Jika dipilih tepat $4$ pemenang dari $10$ peserta untuk mendapat kupon yang sama: $\binom{10}{4} = 210$ cara. Latihan: bedakan kedua angka tersebut dan jelaskan mengapa modelnya berbeda.</p>
  <h4>Batas Cakupan</h4><p>Kasus hadiah berbeda yang dibagi bebas ke penerima berbeda (tanpa syarat kosong) masuk bilangan Stirling pada rumpun lain.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 15 dan Bab 16.D ke kasus operasional [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Memakai $\binom{10}{4}$ untuk membagi $10$ kupon identik ke $4$ pemenang tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Skema kuota minimal per kategori penerima</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kuota minimal lebih dulu lalu memodelkan sisa hadiah dengan kombinasi berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak distribusi hadiah identik ketika setiap penerima memiliki syarat minimal $c_i$ berbeda.</p>
  <h4>Poin bahasan</h4><p>Transformasi variabel $y_i = x_i - c_i \ge 0$; pengurangan sisa $n' = n - \sum_{i=1}^r c_i$; pemeriksaan kelayakan ($n' \ge 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem $x_1 + \dots + x_r = n$ dengan $x_i \ge c_i$ ekuivalen dengan $y_1 + \dots + y_r = n'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jumlahkan seluruh batas bawah $C = \sum c_i$; (2) bila $n \lt C$, jawab $0$; (3) bila $n \ge C$, hitung $\binom{n-C+r-1}{r-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebanyak $12$ paket sembako identik dibagi ke $4$ posko dengan syarat minimal posko A: $2$, B: $2$, C: $1$, D: $1$. Sisa $n' = 12 - 6 = 6$. Banyak cara: $\binom{6+4-1}{3} = \binom{9}{3} = 84$. Latihan: ulangi bila kuota dinaikkan menjadi minimal $3$ per posko ($n'=0$, tepat $1$ cara).</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat batas bawah $x_i \ge c_i$; syarat batas atas $x_i \le u_i$ dibahas pada subbab berikutnya untuk kasus sederhana.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung *stars and bars* Bab 16.D [S2] [S1].</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan hanya satu batas bawah atau lupa mengganti $n$ menjadi $n'$ di pembilang koefisien.</p>
  </details>
  <details>
  <summary><h3>C. Pembatasan kuota maksimal satu kategori memakai komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi dengan satu penerima dibatasi $x_1 \le u$ menggunakan pengurangan kasus pelanggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan kendala satu batas atas dengan mengurangkan solusi pelanggaran $x_1 \ge u+1$ dari total solusi.</p>
  <h4>Poin bahasan</h4><p>Prinsip komplemen: $|\text{sah}| = |\text{total}| - |\text{melanggar}|$; pelanggaran $x_1 \le u$ tepat adalah $x_1 \ge u+1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk satu kendala batas atas $x_1 \le u$: total $\binom{n+r-1}{r-1}$ dikurangi $\binom{n-(u+1)+r-1}{r-1}$ (bila $n \ge u+1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung total tanpa batas atas; (2) tetapkan syarat pelanggaran $x_1 \ge u+1$ dan transformasikan sisa; (3) kurangkan; (4) jika $n \le u$, pelanggaran bernilai $0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari kasus $12$ paket ke $4$ posko (minimal sudah dikurangi sehingga $y_1+y_2+y_3+y_4 = 6$), tambahkan batas $y_1 \le 3$ (posko A maks $5$ paket). Pelanggaran $y_1 \ge 4$ menyisakan $6-4=2$: $\binom{2+4-1}{3} = \binom{5}{3} = 10$. Cara sah $= 84 - 10 = 74$. Latihan: cek jika batasnya $y_1 \le 4$ ($84 - \binom{4}{3} = 80$).</p>
  <h4>Batas Cakupan</h4><p>Hanya satu batas atas (atau dua batas atas yang mustahil dilanggar bersamaan); banyak batas atas tumpang tindih masuk inklusi-eksklusi Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan teknik komplemen Buku 01 ke distribusi hadiah [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat pelanggaran $x_1 \ge u$ (seharusnya $x_1 \ge u+1$) sehingga membuang solusi batas yang sebenarnya sah.</p>
  </details>
  <details>
  <summary><h3>D. Pembagian paket gabungan dua jenis hadiah (model Vandermonde)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung skenario saat panitia memilih sebagian hadiah dari kategori A dan kategori B secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan pemilihan paket berisi $r$ item berbeda dari dua stok ($m$ buku dan $n$ alat tulis) dengan syarat komposisi.</p>
  <h4>Poin bahasan</h4><p>Koefisien total tanpa syarat komposisi $\binom{m+n}{r}$; dekomposisi komposisi menurut jumlah buku $k$ sebagai $\sum_k \binom{m}{k}\binom{n}{r-k}$; penghitungan nilai total biaya atau poin bonus.</p>
  <h4>Definisi &amp; notasi</h4><p>Total paket $r$-item dari stok $m$ kategori A dan $n$ kategori B adalah $\binom{m+n}{r}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh pasangan $(k, r-k)$ yang memenuhi syarat panitia, hitung $\binom{m}{k}\binom{n}{r-k}$ tiap baris tabel, lalu jumlahkan dan cek terhadap $\binom{m+n}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Panitia punya $5$ judul buku berbeda dan $4$ jenis alat tulis berbeda, memilih paket $4$ item dengan tepat $2$ buku dan $2$ alat tulis: $\binom{5}{2}\binom{4}{2} = 10 \cdot 6 = 60$. Jika komposisi bebas, total $\binom{9}{4} = 126$. Latihan: verifikasi jumlah seluruh komposisi $k=0$ sampai $4$: $1+20+60+40+5 = 126$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memilih satu paket dari dua kategori stok berbeda.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 8 dan Bab 15.B dalam satu kasus utuh [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kategori saling menukar urutan lalu mengalikan hasil dengan $2!$ padahal isi paket tidak berurutan.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi silang hasil pembagian hadiah</h3></summary>
  <p><strong>Catatan:</strong> Menguji hasil kajian kasus dengan dua metode berbeda (ekspansi polinomial vs pencacahan kasus) agar bebas hitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang uji verifikasi silang untuk memastikan jawaban kasus pembagian hadiah benar secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Validasi kasus $y_1+y_2+y_3+y_4=6$ ($y_1 \le 3$) dengan mengekstrak $[x^6](1+x+x^2+x^3)(1-x)^{-3}$ atau menjumlahkan per nilai $y_1=0,1,2,3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji silang (cross-check): dua metode independen wajib menghasilkan bilangan bulat yang sama persis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y_1 \in \{0,1,2,3\}$, jumlahkan $\binom{(6-y_1)+3-1}{3-1} = \binom{8-y_1}{2}$ atas $y_1=0,1,2,3$ dan bandingkan dengan hasil komplemen $74$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung per kasus $y_1$: $y_1=0: \binom{8}{2}=28$; $y_1=1: \binom{7}{2}=21$; $y_1=2: \binom{6}{2}=15$; $y_1=3: \binom{5}{2}=10$. Total $28+21+15+10 = 74$ (cocok persis dengan metode komplemen di 18.C). Latihan: lakukan uji silang yang sama untuk batas $y_1 \le 2$ ($28+21+15 = 64$, cocok dengan $84 - \binom{6}{3} = 64$).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk validasi manual kasus ukuran kecil-menengah.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kajian kasus dengan standar verifikasi ketat menuju sintesis Bab 19 [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada satu angka tanpa memeriksa apakah jumlah seluruh subkasus kembali sama dengan total tanpa syarat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 19: Sintesis identitas, audit hasil, dan jembatan ke multinomial</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum peta seluruh identitas utama Buku 07 dalam satu matriks rujukan, menyajikan rubrik audit mandiri, serta menyiapkan transisi konseptual menuju teorema multinomial di Buku 08.</p>
  <details>
  <summary><h3>A. Peta terpadu identitas binomial Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan tujuh identitas inti beserta syarat domain dan tipe bukti utamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi, domain validitas, dan bentuk tertutup dari tujuh identitas utama yang dipelajari pada Buku 07.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi: simetri, Pascal, Vandermonde, jumlah baris, jumlah bergantian, tongkat hoki, dan penyerapan; perbandingan kekuatan bukti aljabar vs kombinatorial.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar indeks batas: $n \in \mathbb{Z}_{\ge 0}$ umum, namun $n \ge 1$ untuk jumlah bergantian nol dan separuh baris $2^{n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon keputusan 4 langkah: (1) apakah satu baris tetap atau banyak baris? (2) apakah ada tanda $(-1)^k$? (3) apakah ada bobot $k$? (4) apakah ada hasil kali dua koefisien?</p>
  <h4>Contoh &amp; latihan</h4><p>Uji klasifikasi: $\sum_{k=0}^{8}\binom{k}{3}$ memakai tongkat hoki ($\binom{9}{4}=126$); $\sum_{k=0}^5 k\binom{5}{k}$ memakai penyerapan + jumlah baris ($5\cdot 2^4=80$). Latihan: petakan tiga identitas pilihan sendiri beserta satu contoh numerik terhitung masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan hanya memuat identitas Buku 07; tidak mencakup identitas hypergeometric umum pada [S3].</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1 sampai Bab 18 sebagai panduan ringkas satu halaman [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menghafal daftar rumus tanpa mencatat syarat batas $n \ge 1$ atau batas bawah sigma.</p>
  </details>
  <details>
  <summary><h3>B. Memilih strategi pembuktian: aljabar, induksi, atau kombinatorial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapan tiap pendekatan bukti paling ringkas, paling mudah diperiksa, dan paling tahan salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode bukti paling sesuai untuk identitas koefisien binomial baru berdasarkan bentuk strukturnya.</p>
  <h4>Poin bahasan</h4><p>Kelebihan bukti aljabar (cepat untuk perbandingan koefisien), induksi (alami untuk rekurensi $n \to n+1$), dan kombinatorial (paling jelas secara makna dan tahan salah tanda).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan mencakup jumlah suku, keberadaan tanda bergantian, dan hubungan indeks $n$ dengan $k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan: (1) dua sisi positif dengan hasil kali $\to$ coba hitung ganda/Vandermonde; (2) ada $(-1)^k$ $\to$ coba substitusi $(1-1)^n$ atau involusi; (3) bentuk polinomial $(1+x)^n$ $\to$ coba perbandingan koefisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\sum_{k=0}^n \binom{n}{k} 2^k = 3^n$, metode paling cepat adalah substitusi $x=1, y=2$ ke teorema binomial (1 baris); alternatif kombinatorial adalah mewarnai setiap elemen $S$ dengan 3 pilihan (di luar $A$, di $A$ merah, di $A$ biru). Latihan: pilih metode tercepat untuk membuktikan $\sum_{k=0}^n (-1)^k \binom{n}{k} 3^{n-k} = 2^n$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian otomatis algoritma Zeilberger yang dibahas di bab lanjut [S3].</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pembuktian Bab 4, 7, 8, 10, dan 11 [S2] [S3].</p>
  <h4>Kesalahan umum</h4><p>Memaksakan bukti faktorial panjang pada identitas yang selesai dalam dua baris lewat hitung ganda atau substitusi.</p>
  </details>
  <details>
  <summary><h3>C. Rubrik audit mandiri lima poin</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prosedur pemeriksaan akhir bagi setiap ekspansi, ekstraksi koefisien, dan bukti identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit 5 poin untuk menangkap kesalahan domain, tanda, indeks, konstanta, dan aritmetika sebelum mengunci jawaban.</p>
  <h4>Poin bahasan</h4><p>Lima poin audit: (1) domain $n,k$; (2) tanda $(-1)^k$; (3) pergeseran indeks $r$ vs $k=r-1$; (4) pangkat konstanta dalam kurung; (5) uji substitusi nilai kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor kesiapan: jawaban dinyatakan sahih bila lolos kelima poin tanpa pengecualian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan rubrik berurutan setelah menyelesaikan soal. Bila satu poin gagal, lacak langkah asal dan ulangi uji substitusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit klaim: $[x^3](2-3x)^5 = \binom{5}{3}2^2(3)^3 = 10\cdot 4\cdot 27 = 1080$. Poin 1 lolos ($k=3$), Poin 2 gagal (tanda $(-3)^3$ negatif, seharusnya $-1080$). Latihan: jalankan kelima poin audit pada jawaban sendiri untuk soal $(x^2 - 1/x)^6$ mencari suku konstan ($+15$).</p>
  <h4>Batas Cakupan</h4><p>Rubrik berfokus pada verifikasi manual tingkat pembaca buku.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh pencegahan kesalahan Bab 12 dalam satu alat kerja operasional [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Melewati poin uji substitusi nilai kecil dengan alasan angka sudah terasa masuk akal.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi kesiapan lintas rumpun sebelum meninggalkan Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kumpulan soal uji penguasaan singkat sebagai gerbang masuk menuju Buku 08.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur penguasaan seluruh topik Buku 07 melalui empat indikator kinerja terukur.</p>
  <h4>Poin bahasan</h4><p>Indikator 1: ekspansi dan ekstraksi suku; Indikator 2: manipulasi identitas Pascal dan Vandermonde; Indikator 3: pembuktian hitung ganda; Indikator 4: pemodelan soal cerita hadiah/rute.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang tuntas mandiri: benar pada minimal 4 dari 4 indikator tanpa melihat catatan rumus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan empat soal uji berwaktu wajar, lakukan audit 5 poin, lalu cocokkan hasil dengan perhitungan langsung angka kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat soal uji: (a) $[x^6](2x^2 - 1)^5 = \binom{5}{2}2^3(-1)^2 = 80$; (b) $\sum_{i=3}^7 \binom{i}{3} = \binom{8}{4} = 70$; (c) buktikan $\sum_{k=0}^4 k\binom{4}{k} = 32$; (d) rute $(0,0)\to(4,3)$ melewati $(2,1)$ = $\binom{3}{1}\binom{4}{2} = 18$. Latihan: ganti parameter $n$ dan selesaikan ulang secara mandiri.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi mandiri internal buku; bukan bank soal ujian terstandar eksternal.</p>
  <h4>Keterkaitan</h4><p>Mengukur ketuntasan sebelum pembaca beralih ke Buku 08 [S1] [S2].</p>
  <h4>Kesalahan umum</h4><p>Menghafal angka kunci jawaban alih-alih melatih proses penentuan indeks dan bukti.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan konseptual menuju teorema multinomial (Buku 08)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana $(x+y)^n$ meluas secara alami menjadi $(x_1 + x_2 + \dots + x_m)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali bahwa koefisien binomial $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ adalah kasus khusus koefisien multinomial dengan $m=2$.</p>
  <h4>Poin bahasan</h4><p>Kesamaan struktur pemilihan faktor pada $(x+y+z)^n$; notasi koefisien multinomial $\binom{n}{k_1, k_2, \dots, k_m} = \frac{n!}{k_1!k_2!\cdots k_m!}$ dengan syarat $\sum k_i = n$; jumlah seluruh koefisien bernilai $m^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m=2$, $k_1 = k$ dan $k_2 = n-k$ mengembalikan $\binom{n}{k, n-k} = \binom{n}{k}$ dan $2^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tiap suku pada $(x+y+z)^n$: pilih $k_1$ kurung untuk $x$, $k_2$ kurung sisa untuk $y$, dan sisanya $k_3=n-k_1-k_2$ untuk $z$, menghasilkan $\binom{n}{k_1}\binom{n-k_1}{k_2} = \frac{n!}{k_1!k_2!k_3!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $(x+y+z)^4$, koefisien $x^2 y z$ adalah $\frac{4!}{2!1!1!} = 12$; jumlah seluruh koefisien adalah $3^4 = 81$. Latihan: verifikasi bahwa pada $(x+y)^4$ ($m=2$), rumus multinomial memberi $\frac{4!}{2!2!} = 6$ untuk $x^2y^2$ dan total $2^4 = 16$.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan jembatan konsep; pembahasan penuh teorema multinomial, identitasnya, dan aplikasi kata berulang menjadi milik Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 07 dan menyerahkan tongkat estafet ke `Blueprint Buku 08.md` dalam rumpun 02. Identitas dan Penghitungan Lanjut [S1] [S4].</p>
  <h4>Kesalahan umum</h4><p>Menulis jumlah koefisien $(x+y+z)^n$ tetap $2^n$ alih-alih $3^n$, atau lupa syarat $k_1+k_2+k_3 = n$.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>[S1]</strong> Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8, §6.4 <em>Binomial Coefficients and Identities</em>). McGraw-Hill. URL: https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</li>
<li><strong>[S2]</strong> Levin, O. (2021). <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-3, §1.2 <em>Binomial Coefficients</em>). Open Math Books. URL: https://discrete.openmathbooks.org/dmoi3/sec_counting-binom.html</li>
<li><strong>[S3]</strong> Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (ed. ke-2, Bab 5 <em>Binomial Coefficients</em>). Addison-Wesley. URL: https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf</li>
<li><strong>[S4]</strong> Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015/2018). <em>Mathematics for Computer Science</em> (MIT 6.042J, bab penghitungan dan teorema binomial). MIT OpenCourseWare. URL: https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</li>
</ul>
