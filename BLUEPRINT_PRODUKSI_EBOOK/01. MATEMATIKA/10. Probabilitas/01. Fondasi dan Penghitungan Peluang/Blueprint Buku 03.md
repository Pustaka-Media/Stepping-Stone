<h1>Prinsip Inklusi-Eksklusi dan Peluang Kombinatorial</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas prinsip inklusi-eksklusi dan peluang kombinatorial untuk peristiwa yang saling beririsan: gabungan dua, tiga, dan n peristiwa, hukum De Morgan dan komplemen gabungan (fungsi surjektif, stars and bars dengan batas atas), peluang paling sedikit satu, peristiwa majemuk dengan syarat, derangement (penempatan tanpa titik tetap), pengambilan berurutan, tabel irisan dan tabel kontingensi, ketimpangan Bonferroni dan batas Frechet, latihan bertingkat, soal cerita survei minat siswa, serta kajian kasus peluang minimal satu kerusakan. Aksioma ruang sampel telah dituntaskan di Buku 01 dan teknik pencacahan dasar (permutasi/kombinasi) di Buku 02; teori peluang bersyarat penuh dan teorema Bayes diserahkan ke rumpun berikutnya.</p>

<h2>Daftar Bab Buku 03</h2>
<ol>
<li>Bab 1: Gagasan inklusi-eksklusi</li>
<li>Bab 2: Gabungan dua peristiwa</li>
<li>Bab 3: Gabungan tiga peristiwa</li>
<li>Bab 4: Gabungan banyak peristiwa</li>
<li>Bab 5: Peluang komplemen gabungan</li>
<li>Bab 6: Peluang "paling sedikit satu"</li>
<li>Bab 7: Peristiwa majemuk dengan syarat</li>
<li>Bab 8: Penempatan tanpa titik tetap</li>
<li>Bab 9: Peluang pada pengambilan berurutan</li>
<li>Bab 10: Membandingkan cara langsung dan komplemen</li>
<li>Bab 11: Tabel irisan peristiwa</li>
<li>Bab 12: Kesalahan umum inklusi-eksklusi</li>
<li>Bab 13: Latihan dua peristiwa</li>
<li>Bab 14: Latihan tiga peristiwa</li>
<li>Bab 15: Soal cerita survei minat siswa</li>
<li>Bab 16: Menaksir besar irisan</li>
<li>Bab 17: Inklusi-eksklusi dan tabel kontingensi</li>
<li>Bab 18: Kajian kasus peluang minimal satu kerusakan</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan inklusi-eksklusi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi mengapa penjumlahan langsung gagal pada peristiwa bertumpang tindih dan bagaimana koreksi berganti tanda memulihkan pencacahan eksak.</p>
  <details>
  <summary><h3>A. Mengapa aturan penjumlahan gagal saat peristiwa beririsan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara konkret terjadinya perhitungan ganda ketika dua kategori memiliki anggota bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi elemen yang terhitung berulang saat menjumlahkan himpunan tidak saling lepas [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan himpunan saling lepas vs beririsan; ilustrasi diagram Venn dua lingkaran; identifikasi zona irisan $A \cap B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpang tindih (overlap) terjadi apabila irisan $A \cap B \ne \emptyset$, sehingga menjumlahkan $|A| + |B|$ menghitung setiap anggota $A \cap B$ tepat dua kali [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sembarang himpunan hingga: $|A| + |B| = |A \cup B| + |A \cap B|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 52 kartu remi, ada 13 kartu sekop ($A$) dan 4 kartu As ($B$). Penjumlahan $13 + 4 = 17$ menghitung ganda As sekop; nilai benar $|A \cup B| = 17 - 1 = 16$. Latihan: hitung banyak bilangan 1 sampai 20 yang habis dibagi 2 atau 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas generalisasi ke ruang peluang kontinu atau integral Lebesgue.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung batas akhir Buku 02 (*Kombinatorika untuk Peluang*) mengenai aturan penjumlahan saling lepas.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $P(A) + P(B)$ secara otomatis tanpa memeriksa apakah $A$ dan $B$ saling lepas.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip penyeimbangan tambah-kurang (zigzag koreksi)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gagasan inti inklusi (menambahkan) dan eksklusi (mengurangkan) agar tiap elemen terhitung tepat satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan intuisi koreksi berganti tanda untuk menjaga bobot pencacahan setiap elemen sama dengan tepat 1 [S1].</p>
  <h4>Poin bahasan</h4><p>Hitung bobot elemen di 1 himpunan; bobot elemen di 2 himpunan ($1+1-1=1$); bobot elemen di 3 himpunan ($3-3+1=1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip inklusi-eksklusi (PIE) adalah teknik pencacahan gabungan himpunan beririsan dengan menambahkan ukuran himpunan tunggal, mengurangkan irisan ganda, menambahkan irisan tiga, dan seterusnya berganti tanda [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bobot elemen yang berada di tepat $r$ himpunan: $\sum_{k=1}^{r} (-1)^{k-1} \binom{r}{k} = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elemen yang menjadi anggota tepat 3 himpunan ($A, B, C$): terhitung $+3$ kali di suku tunggal, $-3$ kali di irisan pasangan, dan $+1$ kali di irisan bertiga; total $= 3 - 3 + 1 = 1$. Latihan: periksa total bobot untuk elemen yang berada di tepat 4 himpunan.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal via teorema binomial untuk $m$ sebarang dirampungkan pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual seluruh rumus gabungan di Bab 2 sampai Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira tanda selalu negatif setelah suku pertama, padahal irisan berorde ganjil wajib bertanda positif.</p>
  </details>
  <details>
  <summary><h3>C. Representasi visual dengan diagram Venn dan tabel biner</h3></summary>
  <p><strong>Catatan:</strong> Memetakan wilayah-wilayah saling lepas menggunakan kode keanggotaan biner untuk menghindari salah hitung wilayah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan $n$ himpunan ke dalam $2^n$ wilayah dasar (atom) yang saling lepas memakai diagram Venn atau kode biner [S2].</p>
  <h4>Poin bahasan</h4><p>Wilayah atom untuk $n=2$ (4 wilayah) dan $n=3$ (8 wilayah); kesulitan visual diagram Venn untuk $n \ge 4$; keunggulan kode keanggotaan biner $(b_1, b_2, ..., b_n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah atom (minterm) adalah irisan penuh berbentuk $\tilde{A}_1 \cap \tilde{A}_2 \cap ... \cap \tilde{A}_n$, dengan setiap $\tilde{A}_i$ bernilai $A_i$ atau $A_i^c$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyak wilayah atom yang dibentuk oleh $n$ peristiwa adalah $2^n$, yang seluruhnya saling lepas dan berjumlah $\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A$ (lulus Matematika) dan $B$ (lulus Fisika), terdapat 4 atom: $A \cap B$, $A \cap B^c$, $A^c \cap B$, dan $A^c \cap B^c$. Jika masing-masing berisi 20, 15, 10, dan 5 siswa, total $= 50$. Latihan: tuliskan 8 kode biner wilayah atom untuk 3 peristiwa.</p>
  <h4>Batas Cakupan</h4><p>Diagram lingkaran tidak mampu menggambar seluruh 16 atom secara simetris untuk $n=4$ tanpa bentuk elips.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis tabel irisan pada Bab 11 dan tabel kontingensi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengisi angka pada label lingkaran penuh ($|A|$) padahal kolom yang dimaksud adalah wilayah eksklusif ($|A \cap B^c|$).</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan inklusi-eksklusi dengan fungsi indikator</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alat aljabar sederhana berupa variabel bernilai 0 atau 1 untuk menyederhanakan pembuktian identitas himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis kejadian gabungan dan irisan memakai fungsi indikator $I_A(\omega)$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Definisi $I_A(\omega) \in \{0, 1\}$; aturan $I_{A \cap B} = I_A I_B$; aturan $I_{A^c} = 1 - I_A$; penurunan $I_{A \cup B} = I_A + I_B - I_A I_B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi indikator $I_A(\omega)$ bernilai $1$ jika $\omega \in A$ dan bernilai $0$ jika $\omega \notin A$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$1 - I_{\bigcup_{i=1}^n A_i} = I_{\bigcap_{i=1}^n A_i^c} = \prod_{i=1}^n (1 - I_{A_i})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 2 peristiwa: $I_{A \cup B} = 1 - (1 - I_A)(1 - I_B) = I_A + I_B - I_A I_B$. Evaluasi pada $\omega \in A \cap B$: $1 + 1 - 1 = 1$. Latihan: jabarkan $1 - (1 - I_A)(1 - I_B)(1 - I_C)$ menjadi bentuk penjumlahan dan pengurangan.</p>
  <h4>Batas Cakupan</h4><p>Nilai harapan fungsi indikator (linearitas ekspektasi) dibahas formal pada rumpun variabel acak.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jalur pembuktian elegan untuk rumus umum Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis $I_{A \cup B} = I_A + I_B$ saat kedua himpunan beririsan.</p>
  </details>
  <details>
  <summary><h3>E. Peran inklusi-eksklusi dalam peluang klasik dan aksioma Kolmogorov</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan versi pencacahan $|A_1 \cup ... \cup A_n|$ dengan versi peluang $P(A_1 \cup ... \cup A_n)$ yang sah untuk seluruh ruang peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa identitas inklusi-eksklusi berlaku bukan hanya pada pencacahan seragam melainkan juga pada sebarang ukuran peluang $P$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Peralihan dari kardinalitas $|\cdot|$ ke peluang $P(\cdot)$; penggunaan aksioma keaditifan hingga dari Buku 01; contoh peluang tidak seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Versi peluang dari PIE menyatakan bahwa ukuran peluang dari gabungan berhingga peristiwa dapat dihitung dari peluang masing-masing peristiwa dan seluruh irisannya tanpa syarat ruang seragam [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=2$: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ untuk sebarang ruang peluang $(\Omega, \mathcal{F}, P)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua mesin memiliki peluang rusak $P(A)=0{,}20$, $P(B)=0{,}15$, dan keduanya rusak $P(A \cap B)=0{,}05$, maka peluang minimal satu rusak adalah $0{,}20+0{,}15-0{,}05=0{,}30$. Latihan: buktikan $P(A \cup B) \le P(A) + P(B)$ langsung dari rumus di atas.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk gabungan berhingga $n$; gabungan tak terhingga memerlukan kekontinuan ukuran peluang.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aksioma Buku 01 dengan seluruh aplikasi praktis Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus PIE hanya sah jika setiap titik sampel memiliki peluang sama besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Gabungan dua peristiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas tuntas seluruh sifat, ketimpangan, derivasi, dan variasi soal untuk gabungan tepat dua peristiwa $A \cup B$.</p>
  <details>
  <summary><h3>A. Rumus dasar gabungan dua peristiwa dan pembuktiannya</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ dari dekomposisi dua himpunan saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menggunakan rumus gabungan dua peristiwa secara presisi pada soal angka maupun simbolik [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $A \cup B = A \cup (B \setminus A)$; hubungan $B = (B \cap A) \cup (B \setminus A)$; substitusi nilai peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih himpunan $B \setminus A = B \cap A^c$ adalah bagian dari $B$ yang tidak berada di $A$, sehingga pasti saling lepas dengan $A$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cup B) = P(A) + P(B) - P(A \cap B)$, ekuivalen dengan $P(A \cap B) = P(A) + P(B) - P(A \cup B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui $P(A) = 0{,}55$, $P(B) = 0{,}40$, dan $P(A \cup B) = 0{,}75$. Maka $P(A \cap B) = 0{,}55 + 0{,}40 - 0{,}75 = 0{,}20$. Latihan: hitung $P(A \setminus B)$ dan $P(B \setminus A)$ dari data tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus tiga peristiwa yang mulai dikupas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menerapkan gagasan Bab 1 secara langsung dalam format hitungan operasional.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(A \cap B) = P(A)P(B)$ tanpa informasi bahwa $A$ dan $B$ saling bebas.</p>
  </details>
  <details>
  <summary><h3>B. Kasus khusus: saling lepas, himpunan bagian, dan saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bentuk sederhana rumus $P(A \cup B)$ pada tiga hubungan penting antar-peristiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan rumus gabungan dua peristiwa dengan tepat berdasarkan hubungan $A$ dan $B$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Saling lepas ($P(A \cap B)=0$); himpunan bagian $A \subseteq B$ ($P(A \cup B)=P(B)$); saling bebas ($P(A \cap B)=P(A)P(B)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua peristiwa disebut saling bebas apabila $P(A \cap B) = P(A)P(B)$, berbeda tegas dengan saling lepas yang berarti $A \cap B = \emptyset$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saling lepas: $P(A)+P(B)$. Bagian $A \subseteq B$: $P(B)$. Saling bebas: $P(A)+P(B)-P(A)P(B) = 1 - (1-P(A))(1-P(B))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $P(A)=0{,}3$ dan $P(B)=0{,}4$: jika saling lepas maka $P(A \cup B)=0{,}70$; jika saling bebas maka $0{,}3+0{,}4-0{,}12=0{,}58$; jika $A \subseteq B$ maka $0{,}40$. Latihan: jelaskan mengapa dua peristiwa berpeluang positif tidak mungkin sekaligus saling lepas dan saling bebas.</p>
  <h4>Batas Cakupan</h4><p>Pengujian formal independensi statistik dari data sampel dibahas di rumpun statistika inferensial.</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan istilah yang sering tertukar sejak Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peristiwa saling bebas dengan saling lepas sehingga membuang suku $-P(A)P(B)$.</p>
  </details>
  <details>
  <summary><h3>C. Batas Fréchet untuk peluang irisan dan gabungan dua peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang sah $P(A \cap B)$ dan $P(A \cup B)$ ketika hanya $P(A)$ dan $P(B)$ yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas bawah dan atas bagi $P(A \cap B)$ serta $P(A \cup B)$ tanpa informasi irisan [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Batas bawah Bonferroni $P(A)+P(B)-1$; batas atas $\min(P(A),P(B))$; batas gabungan $\max(P(A),P(B))$ hingga $\min(1, P(A)+P(B))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Fréchet (Frechet bounds) adalah interval paling sempit yang pasti memuat $P(A \cap B)$ atau $P(A \cup B)$ hanya berdasarkan nilai marginal $P(A)$ dan $P(B)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\max(0, P(A)+P(B)-1) \le P(A \cap B) \le \min(P(A), P(B))$ dan $\max(P(A), P(B)) \le P(A \cup B) \le \min(1, P(A)+P(B))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 70% mahasiswa lulus Kalkulus dan 60% lulus Aljabar Linear, maka peluang lulus keduanya wajib berada di $[0{,}30, 0{,}60]$, sedangkan peluang lulus minimal satu berada di $[0{,}70, 1{,}00]$. Latihan: tentukan rentang sah jika $P(A)=0{,}45$ dan $P(B)=0{,}35$.</p>
  <h4>Batas Cakupan</h4><p>Perluasan ketimpangan Bonferroni untuk $n \ge 3$ diulas pada Bab 4 dan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kemampuan validasi kewajaran data survei di Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerima klaim survei '70% suka A, 60% suka B, dan hanya 10% suka keduanya' padahal $0{,}7+0{,}6-0{,}1=1{,}2 > 1$.</p>
  </details>
  <details>
  <summary><h3>D. Peluang tepat satu dari dua peristiwa (beda simetris)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang terjadinya $A$ saja atau $B$ saja tanpa keduanya ($A \triangle B$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang beda simetris $P(A \triangle B)$ menggunakan dua bentuk ekuivalen [S1].</p>
  <h4>Poin bahasan</h4><p>Notasi $A \triangle B = (A \setminus B) \cup (B \setminus A)$; hubungan dengan gabungan dan irisan; kesalahan lupa mengurangkan irisan dua kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda simetris $A \triangle B$ adalah himpunan semua keluaran yang berada tepat di satu dari kedua peristiwa $A$ dan $B$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \triangle B) = P(A \cup B) - P(A \cap B) = P(A) + P(B) - 2P(A \cap B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh $P(A)=0{,}55$, $P(B)=0{,}40$, $P(A \cap B)=0{,}20$: peluang tepat satu peristiwa terjadi adalah $0{,}55 + 0{,}40 - 2(0{,}20) = 0{,}55$. Latihan: buktikan $P(A \triangle B) = P(A^c \triangle B^c)$.</p>
  <h4>Batas Cakupan</h4><p>Kasus tepat $k$ dari $n$ peristiwa umum dibahas di Bab 4 dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat penting dalam membedakan 'minimal satu' vs 'tepat satu' pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $P(A \cap B)$ hanya satu kali dari $P(A)+P(B)$, yang menghasilkan 'minimal satu' bukan 'tepat satu'.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan dua peristiwa pada bilangan bulat dan pembagian</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan PIE dua himpunan untuk menghitung kelipatan dua pembagi dan peluang pemilihan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak bilangan bulat dalam rentang $[1, N]$ yang habis dibagi $a$ atau $b$ menggunakan fungsi lantai [S1].</p>
  <h4>Poin bahasan</h4><p>Banyak kelipatan $a$ adalah $\lfloor N/a \rfloor$; peran KPK $\operatorname{lcm}(a,b)$ pada irisan; kasus $a, b$ tidak koprima.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbagian gabungan menyatakan $x$ habis dibagi $a$ dan $b$ jika dan hanya jika $x$ habis dibagi kelipatan persekutuan terkecil $\operatorname{lcm}(a,b)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$|A_a \cup A_b| = \lfloor N/a \rfloor + \lfloor N/b \rfloor - \lfloor N / \operatorname{lcm}(a,b) \rfloor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Berapa bilangan bulat dari 1 sampai 120 yang habis dibagi 4 atau 6? $\operatorname{lcm}(4,6) = 12$ (bukan $4 \times 6 = 24$). Maka $|A_4 \cup A_6| = 30 + 20 - 10 = 40$; peluang acaknya $\frac{40}{120} = \frac{1}{3}$. Latihan: hitung untuk pembagi 6 dan 9 dalam rentang 1 sampai 100.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema sisa Cina atau fungsi totien Euler penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Melatih keterampilan aritmetika kombinatorial untuk latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Selalu mengalikan $a \cdot b$ sebagai pembagi irisan tanpa memeriksa apakah $\gcd(a,b) > 1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Gabungan tiga peristiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas inklusi-eksklusi ke tiga peristiwa $A, B, C$ beserta derivasi aljabar, pembagian 8 wilayah atom, dan kasus tepat $k$ peristiwa terjadi.</p>
  <details>
  <summary><h3>A. Penurunan rumus gabungan tiga peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus 7 suku PIE untuk tiga peristiwa dengan menerapkan rumus dua peristiwa secara berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghafal secara struktural rumus $P(A \cup B \cup C)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pengelompokan $(A \cup B) \cup C$; sifat distributif irisan terhadap gabungan; koreksi irisan berpasangan lalu penambahan kembali irisan bertiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus PIE tiga peristiwa menjumlahkan peluang ketiga peristiwa tunggal, mengurangkan ketiga irisan pasangan, lalu menambahkan kembali irisan ketiganya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cup B \cup C) = P(A)+P(B)+P(C) - P(A \cap B)-P(A \cap C)-P(B \cap C) + P(A \cap B \cap C)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $P(A)=0{,}5, P(B)=0{,}4, P(C)=0{,}3$, seluruh irisan pasangan $=0{,}15$, dan $P(A \cap B \cap C)=0{,}05$, maka $P(A \cup B \cup C) = 1{,}2 - 0{,}45 + 0{,}05 = 0{,}80$. Latihan: buktikan rumus tersebut dengan mengelompokkan $X = A \cup B$ dan $Y = C$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi empat peristiwa atau lebih yang dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung Bab 2 menuju rumus umum Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $P(A \cap B \cap C)$ di suku terakhir alih-alih menambahkannya kembali.</p>
  </details>
  <details>
  <summary><h3>B. Rekonstruksi 8 wilayah diagram Venn tiga lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Mengisi seluruh 8 wilayah saling lepas dari luar ke dalam (dimulai dari irisan tengah $A \cap B \cap C$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan data agregat tiga himpunan menjadi nilai eksak masing-masing dari 8 wilayah atom tanpa nilai negatif palsu [S2].</p>
  <h4>Poin bahasan</h4><p>Urutan isi: irisan bertiga $\to$ tepat dua peristiwa $\to$ tepat satu peristiwa $\to$ komplemen di luar ketiga lingkaran; pemeriksaan nonnegativitas semua sel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengisian dari dalam ke luar (inside-out fill) adalah prosedur menentukan ukuran tiap atom mulai dari $A \cap B \cap C$ agar nilai tumpang tindih tidak terhitung ulang [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tepat $A$ dan $B$ saja: $P(A \cap B \cap C^c) = P(A \cap B) - P(A \cap B \cap C)$. Hanya $A$: $P(A) - P(A \cap B) - P(A \cap C) + P(A \cap B \cap C)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 100 siswa: $|A|=50, |B|=40, |C|=30, |A \cap B|=18, |A \cap C|=15, |B \cap C|=12, |A \cap B \cap C|=5$. Maka tepat $A$ saja $= 50-18-15+5 = 22$; tepat $B$ saja $= 15$; tepat $C$ saja $= 8$; tepat dua $= 13+10+7=30$; minimal satu $= 80$; tidak satu pun $= 20$. Latihan: cek jumlah seluruh 8 wilayah $= 100$.</p>
  <h4>Batas Cakupan</h4><p>Jika satu atom bernilai negatif, berarti data masukan tidak konsisten secara matematis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penyelesaian soal cerita survei minat siswa di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengisi wilayah 'hanya $A$' dengan $|A| - |A \cap B| - |A \cap C|$ lalu lupa menambahkan kembali $|A \cap B \cap C|$.</p>
  </details>
  <details>
  <summary><h3>C. Peluang tepat satu, tepat dua, dan tepat tiga peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus ringkas berbasis jumlah simetris $S_1, S_2, S_3$ untuk ketiga kategori jumlah peristiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dan menghitung peluang terjadinya tepat $k$ dari 3 peristiwa ($k=0,1,2,3$) [S1].</p>
  <h4>Poin bahasan</h4><p>Notasi $S_1 = \sum P(A_i)$, $S_2 = \sum P(A_i \cap A_j)$, $S_3 = P(A_1 \cap A_2 \cap A_3)$; rumus tepat 0, 1, 2, dan 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah simetris $S_k$ adalah jumlah peluang seluruh irisan beranggotakan tepat $k$ peristiwa berbeda [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tepat 3: $S_3$. Tepat 2: $S_2 - 3S_3$. Tepat 1: $S_1 - 2S_2 + 3S_3$. Tepat 0: $1 - S_1 + S_2 - S_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan data sebelumnya ($S_1=1{,}20, S_2=0{,}45, S_3=0{,}05$): tepat 3 $= 0{,}05$; tepat 2 $= 0{,}45-0{,}15=0{,}30$; tepat 1 $= 1{,}20-0{,}90+0{,}15=0{,}45$; tepat 0 $= 1-1{,}20+0{,}45-0{,}05=0{,}20$. Total $= 1{,}00$. Latihan: hitung untuk kasus 3 peristiwa saling bebas dengan peluang masing-masing $0{,}2$.</p>
  <h4>Batas Cakupan</h4><p>Versi umum tepat $k$ dari $n$ peristiwa (rumus Ch. Jordan) diringkas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan perhitungan pada latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Tertukar koefisien $-2S_2 + 3S_3$ sehingga jumlah peluang $k=0,1,2,3$ tidak sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>D. Kasus tiga peristiwa saling bebas dan komplemennya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penggunaan PIE langsung dengan metode komplemen $1 - P(A^c)P(B^c)P(C^c)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan saling bebas bersama untuk mempersingkat perhitungan gabungan tiga peristiwa [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pembedaan saling bebas berpasangan (pairwise) vs saling bebas bersama (mutual); mengapa saling bebas berpasangan saja tidak cukup bagi $P(A \cap B \cap C)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga peristiwa saling bebas bersama (mutually independent) bila seluruh irisan pasangan dan irisan ketiganya sama dengan hasil kali peluang marginalnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cup B \cup C) = 1 - (1-P(A))(1-P(B))(1-P(C))$ hanya bila $A, B, C$ saling bebas bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga sensor independen masing-masing memiliki peluang mendeteksi asap $0{,}8$. Peluang minimal satu sensor aktif $= 1 - (0{,}2)^3 = 0{,}992$. Cek PIE: $3(0{,}8) - 3(0{,}64) + (0{,}512) = 2{,}4 - 1{,}92 + 0{,}512 = 0{,}992$. Latihan: hitung bila peluang ketiga sensor berbeda yaitu $0{,}7, 0{,}8, 0{,}9$.</p>
  <h4>Batas Cakupan</h4><p>Untuk peristiwa saling bergantung, metode perkalian komplemen tidak berlaku.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding efisiensi untuk Bab 10 (*Membandingkan cara langsung dan komplemen*).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $P(A)P(B)P(C)$ ketika hanya diketahui saling bebas berpasangan.</p>
  </details>
  <details>
  <summary><h3>E. Penerapan tiga peristiwa pada kelipatan dan karakter kode</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bilangan habis dibagi 2, 3, atau 5 serta kata sandi yang memenuhi syarat tiga jenis karakter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan PIE tiga peristiwa pada masalah bilangan bulat dan string karakter [S1].</p>
  <h4>Poin bahasan</h4><p>KPK berpasangan dan bertiga untuk $(2,3,5)$; penentuan jumlah bilangan yang tidak habis dibagi ketiganya (awal fungsi totien Euler $\phi(n)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Koprima terhadap $30$ berarti bilangan tidak habis dibagi faktor prima $2$, $3$, maupun $5$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam $[1, 300]$: $|A_2 \cup A_3 \cup A_5| = 150+100+60 - (50+30+20) + 10 = 220$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 1 sampai 300, peluang bilangan acak tidak habis dibagi 2, 3, atau 5 adalah $\frac{300 - 220}{300} = \frac{80}{300} = \frac{4}{15} \approx 0{,}2667$. Bandingkan dengan $\frac{\phi(30)}{30} = \frac{8}{30} = \frac{4}{15}$. Latihan: hitung untuk rentang 1 sampai 120 dengan pembagi 2, 3, dan 4 (hati-hati: $\operatorname{lcm}(2,4)=4$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian rumus produk $\phi(n) = n \prod (1 - 1/p)$ hanya disinggung sebagai catatan pengayaan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan jembatan langsung ke generalisasi $m$ peristiwa di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa satu pembagi bisa menjadi kelipatan pembagi lain (seperti 2 dan 4).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Gabungan banyak peristiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan bentuk umum prinsip inklusi-eksklusi untuk $n$ peristiwa sebarang, sifat simetri, ketimpangan Bonferroni, serta rumus tepat $k$ peristiwa.</p>
  <details>
  <summary><h3>A. Rumus umum inklusi-eksklusi untuk n peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menulis rumus baku PIE menggunakan notasi sigma ganda dan jumlah simetris $S_k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menggunakan bentuk umum PIE untuk $n$ peristiwa hingga [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Jumlah suku sebanyak $2^n - 1$; notasi ringkas $S_k$; pola tanda $(-1)^{k-1}$; kasus ketika semua peristiwa simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah simetris tingkat ke-$k$ didefinisikan sebagai $S_k = \sum_{1 \le i_1 < ... < i_k \le n} P(A_{i_1} \cap ... \cap A_{i_k})$, yang memuat tepat $\binom{n}{k}$ suku [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P\left(\bigcup_{i=1}^n A_i\right) = \sum_{k=1}^n (-1)^{k-1} S_k = S_1 - S_2 + S_3 - ... + (-1)^{n-1} S_n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$ peristiwa simetris dengan peluang tiap irisan $k$ peristiwa sebesar $p_k$, maka $P(\cup A_i) = 4p_1 - 6p_2 + 4p_3 - p_4$. Untuk 4 lemparan koin adil, peluang minimal 1 angka adalah $4(1/2) - 6(1/4) + 4(1/8) - 1(1/16) = 2 - 1{,}5 + 0{,}5 - 0{,}0625 = 15/16$. Latihan: tuliskan koefisien binomial untuk $n=5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi kontinu atau perluasan inversi Mobius pada poset umum.</p>
  <h4>Keterkaitan</h4><p>Puncak formulasi teoretis dari Bab 1 sampai Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa jumlah suku dalam $S_k$ adalah $\binom{n}{k}$ sehingga mengalikan dengan $n!$ atau $P(n,k)$ saat peristiwa simetris.</p>
  </details>
  <details>
  <summary><h3>B. Bukti lengkap PIE lewat induksi dan teorema binomial</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua bukti standar PIE: bukti koefisien binomial pada elemen anggota $r$ himpunan dan bukti induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kebenaran PIE untuk seluruh $n \ge 1$ melalui pembuktian kombinatorial [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kasus elemen $r=0$ (bernilai 0 di kedua ruas); kasus $r \ge 1$ memakai ekspansi $(1-1)^r = 0$; verifikasi konsistensi bobot akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti hitung ganda (double counting proof) membuktikan kesamaan dua ruas dengan memastikan setiap elemen $\omega \in \Omega$ memberikan kontribusi identik pada kedua ruas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $r \ge 1$: $\sum_{k=1}^r (-1)^{k-1}\binom{r}{k} = 1 - \sum_{k=0}^r (-1)^k \binom{r}{k} = 1 - (1-1)^r = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal sebuah elemen ada di tepat $r=5$ dari $n=8$ himpunan: di suku $S_1$ terhitung $\binom{5}{1}=5$, $S_2$: $-\binom{5}{2}=-10$, $S_3$: $+10$, $S_4$: $-5$, $S_5$: $+1$, dan $S_6,S_7,S_8$: $0$. Total $= 5-10+10-5+1 = 1$. Latihan: lengkapi langkah induksi dari $n-1$ ke $n$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian berbasis fungsi pembangkit eksponensial.</p>
  <h4>Keterkaitan</h4><p>Memenuhi standar ketelitian pembuktian Bidang 01 Matematika.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan elemen di $r$ himpunan berkontribusi pada $S_k$ untuk $k > r$, padahal irisan tersebut tidak memuat elemen itu.</p>
  </details>
  <details>
  <summary><h3>C. Ketimpangan Bonferroni dan Boole (pemotongan suku)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa memotong deret PIE pada suku ganjil memberi batas atas, sedangkan memotong pada suku genap memberi batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai pemotongan suku PIE untuk menaksir peluang gabungan secara aman saat suku tinggi sulit dihitung [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Ketimpangan Boole $P(\cup A_i) \le S_1$; batas bawah $P(\cup A_i) \ge S_1 - S_2$; pola berganti atas-bawah Bonferroni.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketimpangan Bonferroni menyatakan bahwa setiap jumlah parsial PIE dengan batas atas indeks ganjil melebihi nilai sejati, dan indeks genap berada di bawah nilai sejati [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_1 - S_2 \le P\left(\bigcup_{i=1}^n A_i\right) \le S_1$, dan secara umum $P(\cup A_i) \le \sum_{k=1}^{2m-1} (-1)^{k-1} S_k$ serta $\ge \sum_{k=1}^{2m} (-1)^{k-1} S_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 5 peristiwa dengan $S_1 = 0{,}50$ dan $S_2 = 0{,}08$: maka peluang gabungan pasti berada di rentang $[0{,}42, 0{,}50]$. Latihan: jelaskan mengapa batas Boole $S_1$ dapat melebihi $1$ sehingga perlu ditulis $\min(1, S_1)$.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi ketimpangan Bonferroni untuk koreksi uji hipotesis ganda diulas di rumpun statistika.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali untuk menaksir besar irisan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira $S_1 - S_2$ selalu positif; pada peristiwa bertumpuk berat, $S_1 - S_2$ dapat bernilai negatif sehingga batas bawah aman adalah $\max(0, S_1 - S_2)$.</p>
  </details>
  <details>
  <summary><h3>D. Rumus tepat m dari n peristiwa terjadi (rumus Jordan)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus tepat 0, 1, 2 dari Bab 3 menjadi peluang tepat $m$ peristiwa terjadi dari $n$ peristiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang tepat $m$ peristiwa terjadi dari $n$ peristiwa memakai jumlah simetris $S_k$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Kasus khusus $m=0$ (komplemen gabungan) dan $m=n$ ($S_n$); pola koefisien binomial $\binom{k}{m}$ dengan tanda $(-1)^{k-m}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Jordan (Waring theorem) menyatakan peluang peristiwa $E_m$ bahwa tepat $m$ di antara $A_1, ..., A_n$ terjadi sebagai kombinasi linear dari $S_m, S_{m+1}, ..., S_n$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(E_m) = \sum_{k=m}^n (-1)^{k-m} \binom{k}{m} S_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa $n=3, m=1$: $P(E_1) = \binom{1}{1}S_1 - \binom{2}{1}S_2 + \binom{3}{1}S_3 = S_1 - 2S_2 + 3S_3$, cocok persis dengan Bab 3 Subbab C. Latihan: tuliskan ekspansi $P(E_2)$ untuk $n=4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas momen faktorial dari jumlah peristiwa yang terjadi.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali pada distribusi jumlah titik tetap di Bab 8 (*derangement* parsial).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien $\binom{n}{k}$ alih-alih $\binom{k}{m}$ pada rumus Jordan.</p>
  </details>
  <details>
  <summary><h3>E. Biaya komputasi 2^n dan strategi menghindari PIE penuh</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan $n$ terlalu besar untuk PIE penuh serta bagaimana simetri menurunkan kompleksitas dari $O(2^n)$ menjadi $O(n)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan simetri atau komplemen agar perhitungan PIE tetap praktis saat $n$ besar [S1].</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan $2^n - 1$ suku ($n=10 \implies 1023$ suku); reduksi ke $n$ suku jika seluruh irisan berukuran $k$ berpeluang sama; kapan memotong dengan Bonferroni.</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri penuh (exchangeability) berarti $P(A_{i_1} \cap ... \cap A_{i_k})$ hanya bergantung pada jumlah indeks $k$, bukan pada indeks spesifiknya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika simetris: $P\left(\bigcup_{i=1}^n A_i\right) = \sum_{k=1}^n (-1)^{k-1} \binom{n}{k} p_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n = 20$ peristiwa asimetris, terdapat $2^{20}-1 = 1048575$ suku (tidak praktis manual). Namun bila simetris, cukup mengevaluasi 20 suku $\binom{20}{k} p_k$. Latihan: tentukan jumlah suku yang harus dievaluasi untuk $n=6$ tanpa simetri vs dengan simetri.</p>
  <h4>Batas Cakupan</h4><p>Metode Monte Carlo untuk mengestimasi gabungan dimensi tinggi dibahas di rumpun simulasi stokastik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan praktis sebelum mempelajari komplemen gabungan Bab 5 dan kasus besar Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menjabarkan semua suku PIE secara manual padahal masalah memiliki sifat saling bebas atau simetri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Peluang komplemen gabungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dualitas hukum De Morgan yang mengubah 'tidak satu pun terjadi' menjadi komplemen dari 'gabungan semua peristiwa'.</p>
  <details>
  <summary><h3>A. Hukum De Morgan untuk gabungan dan irisan banyak peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Mengubah komplemen dari gabungan menjadi irisan dari komplemen secara ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum De Morgan untuk menerjemahkan kalimat 'tidak ada satu pun' ke ekspresi PIE [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Bentuk dua peristiwa $(A \cup B)^c = A^c \cap B^c$; bentuk umum $(\bigcup A_i)^c = \bigcap A_i^c$; bentuk ganda $(\bigcap A_i)^c = \bigcup A_i^c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum De Morgan menyatakan bahwa negasi dari pernyataan 'setidaknya satu $A_i$ terjadi' ekuivalen dengan 'semua $A_i$ gagal terjadi' [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P\left(\bigcap_{i=1}^n A_i^c\right) = 1 - P\left(\bigcup_{i=1}^n A_i\right) = 1 - S_1 + S_2 - ... + (-1)^n S_n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam survei, $A_i$ adalah kejadian siswa menyukai mata pelajaran ke-$i$. Maka 'tidak menyukai satu pun dari ketiganya' adalah $A_1^c \cap A_2^c \cap A_3^c = (A_1 \cup A_2 \cup A_3)^c$. Latihan: terjemahkan 'tidak seluruh syarat terpenuhi' ke bentuk gabungan komplemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian aksioma aljabar Boolean abstrak.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan utama seluruh persoalan 'menghindari kondisi buruk' di Bab 6 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menulis $(A \cup B)^c = A^c \cup B^c$ yang mengubah 'dan' menjadi 'atau'.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung banyak fungsi surjektif (onto functions)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan komplemen gabungan untuk menghitung cara membagikan $k$ objek berbeda ke $n$ kotak berbeda tanpa kotak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus banyak fungsi surjektif dari himpunan berukuran $k$ ke $n$ menggunakan PIE [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Definisi peristiwa $A_i$ = 'kotak ke-$i$ kosong'; simetri irisan $j$ kotak kosong bernilai $(n-j)^k$; kaitannya dengan bilangan Stirling jenis kedua $S(k,n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi surjektif (onto) adalah pemetaan dari $k$ elemen ke $n$ elemen sehingga setiap elemen di kodomain terpilih setidaknya satu kali ($k \ge n$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N_{\text{surjektif}}(k, n) = \sum_{j=0}^{n} (-1)^j \binom{n}{j} (n - j)^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagikan 4 tugas berbeda ($k=4$) ke 3 pegawai berbeda ($n=3$) sehingga setiap pegawai minimal mendapat 1 tugas: $3^4 - \binom{3}{1}2^4 + \binom{3}{2}1^4 - 0 = 81 - 48 + 3 = 36$. Peluang acaknya $\frac{36}{81} = \frac{4}{9}$. Latihan: hitung untuk $k=5, n=3$.</p>
  <h4>Batas Cakupan</h4><p>Sifat rekurensi bilangan Stirling jenis kedua cukup disebut sebagai penghubung konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjawab celah distribusi 'minimal 1 per penerima' yang di Buku 02 hanya diselesaikan untuk objek identik.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa suku $j=n$ bernilai $0^k = 0$ (untuk $k \ge 1$) atau salah membalik pangkat menjadi $k^{n-j}$.</p>
  </details>
  <details>
  <summary><h3>C. Masalah solusi bulat dengan batas atas (perluasan stars and bars)</h3></summary>
  <p><strong>Catatan:</strong> Memakai komplemen gabungan untuk menyelesaikan persamaan $x_1 + ... + x_r = n$ dengan kendala $0 \le x_i \le b_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan PIE pada masalah distribusi objek identik ketika tiap penerima memiliki kapasitas maksimum [S1].</p>
  <h4>Poin bahasan</h4><p>Peristiwa pelanggaran $A_i$: $x_i \ge b_i + 1$; pengurangan jatah awal sebanyak $b_i + 1$; kombinasi dengan batas bawah positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa pelanggaran kapasitas $A_i$ adalah himpunan semua solusi bulat nonnegatif yang melampaui batas atas variabel ke-$i$, yaitu $x_i > b_i$ atau $x_i \ge b_i + 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas seragam $0 \le x_i \le b$: $N = \sum_{j=0}^r (-1)^j \binom{r}{j} \binom{n - j(b+1) + r - 1}{r - 1}$ dengan syarat suku atas $\ge r-1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak solusi $x_1 + x_2 + x_3 = 10$ dengan $0 \le x_i \le 4$: tanpa batas atas $\binom{12}{2} = 66$. Satu melanggar ($x_i \ge 5$): $\binom{3}{1}\binom{7}{2} = 63$. Dua melanggar ($x_i, x_j \ge 5$): $\binom{3}{2}\binom{2}{2} = 3$. Maka $N = 66 - 63 + 3 = 6$. Latihan: verifikasi jawaban 6 dengan mendaftar seluruh tupel $(x_1, x_2, x_3)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi pembangkit biasa (ordinary generating functions) penuh.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan stars and bars yang dimulai di Buku 02 Bab 8 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $b_i$ alih-alih $b_i + 1$ saat membentuk peristiwa pelanggaran.</p>
  </details>
  <details>
  <summary><h3>D. Peluang semua kotak terisi pada pelemparan dadu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang munculnya seluruh 6 mata dadu dalam $k$ kali lemparan dadu adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang seluruh kategori muncul lengkap pada sampel acak dengan pengembalian [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Aplikasi langsung rumus surjektif dibagi $n^k$; kasus batas $k < n$ (peluang 0); tren naik cepat saat $k$ meningkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah kelengkapan kategori (*coupon collector* versi peluang tetap) menanyakan peluang seluruh $n$ jenis kupon terkumpul setelah $k$ tarikan bebas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{semua } n \text{ muncul dalam } k \text{ uji}) = \frac{1}{n^k} \sum_{j=0}^n (-1)^j \binom{n}{j} (n - j)^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam 6 lemparan dadu adil, peluang muncul semua 6 mata berbeda adalah $\frac{6!}{6^6} = \frac{720}{46656} \approx 0{,}0154$. Untuk 7 lemparan: $\frac{1}{6^7}[6^7 - 6(5^7) + 15(4^7) - 20(3^7) + 15(2^7) - 6(1^7)] = \frac{15120}{279936} \approx 0{,}0540$. Latihan: hitung peluang muncul semua 4 jenis kartu pada 4 pengambilan dengan pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Nilai ekspektasi waktu tunggu $E[T] = n H_n$ (*coupon collector problem*) dibahas di rumpun variabel acak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komplemen gabungan dengan masalah dunia nyata koleksi kupon dan pengujian perangkat lunak.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\frac{6!}{6^6} \cdot 6$ untuk 7 lemparan yang tidak tepat karena dua kemunculan angka kembar memiliki simetri berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari tumpang tindih dengan Bab 6 ('paling sedikit satu')</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tajam kapan fokus terletak pada $P(\bigcap A_i^c)$ (tidak satu pun) vs $P(\bigcup A_i)$ (minimal satu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan soal ke arah langsung $P(\bigcup A_i)$ atau komplemen $P(\bigcap A_i^c)$ secara konsisten tanpa bolak-balik membingungkan [S1].</p>
  <h4>Poin bahasan</h4><p>Dualitas pernyataan negatif dan positif; daftar cek 1 baris 'apakah yang diminta minimal satu atau tidak satu pun'; konsistensi definisi $A_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi pendefinisian peristiwa menyatakan bahwa kita sebaiknya mendefinisikan $A_i$ sebagai peristiwa yang paling mudah dihitung irisannya (sering kali peristiwa kegagalan/kekosongan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $A_i$ = 'gagal', maka $P(\text{semua berhasil}) = 1 - P(\bigcup A_i)$, sedangkan $P(\text{minimal satu gagal}) = P(\bigcup A_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembagian bola ke kotak, irisan 'kotak $i$ DAN kotak $j$ kosong' sangat mudah dihitung dibanding 'kotak $i$ DAN kotak $j$ terisi'. Latihan: definisikan $A_i$ terbaik untuk soal 'peluang tidak ada nomor kartu yang muncul tepat pada urutannya'.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi pendefinisian ini pada masalah tanpa titik tetap diuraikan penuh di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan fokus 'paling sedikit satu' pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil $1 - P(\cup A_i)$ di langkah akhir ketika soal menanyakan kebalikan dari peristiwa $A_i$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peluang "paling sedikit satu"</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas berbagai variasi persoalan 'paling sedikit satu' menggunakan gabungan langsung, komplemen, serta koreksi irisan berurutan.</p>
  <details>
  <summary><h3>A. Struktur logika pernyataan paling sedikit satu</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kuantor eksistensial dengan gabungan peristiwa dan negasinya dengan irisan komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara tepat pernyataan 'paling sedikit satu', 'tepat satu', dan 'tidak satu pun' [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Relasi himpunan: $E_{\ge 1} = \bigcup A_i$; $E_0 = \bigcap A_i^c = E_{\ge 1}^c$; pemisahan $E_{\ge 1} = E_1 \cup E_{\ge 2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa 'paling sedikit satu terjadi' ($E_{\ge 1}$) terjadi apabila minimal satu dari peristiwa $A_1, ..., A_n$ bernilai benar pada keluaran $\omega$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(E_{\ge 1}) = 1 - P(E_0) = P(E_1) + P(E_2) + ... + P(E_n)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $P(\text{tidak ada cacat}) = 0{,}82$, $P(\text{tepat 1 cacat}) = 0{,}15$, maka $P(\text{minimal 1 cacat}) = 1 - 0{,}82 = 0{,}18$ dan $P(\text{minimal 2 cacat}) = 0{,}18 - 0{,}15 = 0{,}03$. Latihan: susun hubungan yang sama untuk 4 komponen lampu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah kegagalan berantai dependen (rantai Markov).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung pembedaan Bab 5 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengira 'minimal satu' sama dengan 'tepat satu' sehingga melupakan kasus dua atau lebih terjadi bersama.</p>
  </details>
  <details>
  <summary><h3>B. Peluang minimal satu kecocokan pada permainan kartu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang munculnya minimal satu kartu As, sekop, atau kartu bergambar dalam sampel 5 kartu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode komplemen maupun PIE pada tangan kartu 5 buah tanpa overcounting [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kasus minimal 1 As; kasus minimal 1 dari jenis tertentu (merah atau kartu bergambar); perbandingan dengan metode salah anchoring overcount.</p>
  <h4>Definisi &amp; notasi</h4><p>Anchoring overcount terjadi ketika satu kartu target dikunci terlebih dahulu lalu sisa kartu diambil bebas dari sisa dek sehingga tangan dengan banyak kartu target terhitung ganda [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{min 1 As dalam 5 kartu}) = 1 - \frac{\binom{48}{5}}{\binom{52}{5}} = 1 - \frac{1712304}{2598960} \approx 0{,}3412$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung peluang dalam 5 kartu terdapat minimal 1 As ATAU minimal 1 Raja: komplemen adalah tidak ada As dan tidak ada Raja (dari 44 kartu sisa), sehingga $P = 1 - \frac{\binom{44}{5}}{\binom{52}{5}} = 1 - \frac{1086008}{2598960} \approx 0{,}5821$. Latihan: verifikasi angka tersebut memakai PIE dua peristiwa $P(A \cup K) = P(A)+P(K)-P(A \cap K)$.</p>
  <h4>Batas Cakupan</h4><p>Analisis aturan penuh permainan bridge atau poker di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki kesalahan anchoring overcount yang pernah didiagnosis di Buku 02 Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P(\text{min 1 As}) = \frac{4 \binom{51}{4}}{\binom{52}{5}} \approx 0{,}3846$ (salah karena menghitung ganda 2, 3, dan 4 As).</p>
  </details>
  <details>
  <summary><h3>C. Masalah minimal satu dari setiap jenis (missing suit)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang satu tangan kartu memiliki minimal 1 kartu dari keempat jenis (sekop, hati, wajik, keriting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang tidak ada kategori yang hilang menggunakan PIE pada komplemen 'kategori ke-$i$ kosong' [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Peristiwa $A_i$ = 'tidak ada kartu jenis $i$'; simetri $\binom{4}{j}$; kasus 5 kartu dan 13 kartu (bridge).</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa 'lengkap semua jenis' terjadi bila komplemen dari gabungan $A_1 \cup A_2 \cup A_3 \cup A_4$ (dengan $A_i$ = jenis $i$ absen) terjadi [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k$ kartu dari 52 kartu: $P(\text{minimal 1 tiap jenis}) = 1 - \frac{1}{\binom{52}{k}}\sum_{j=1}^3 (-1)^{j-1}\binom{4}{j}\binom{52-13j}{k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 5 kartu: $\binom{52}{5} = 2598960$. $j=1$: $4\binom{39}{5} = 2303028$. $j=2$: $6\binom{26}{5} = 394680$. $j=3$: $4\binom{13}{5} = 5148$. Maka $P(\text{ada jenis hilang}) = \frac{2303028 - 394680 + 5148}{2598960} = \frac{1913496}{2598960} \approx 0{,}7363$; sehingga $P(\text{lengkap 4 jenis}) \approx 0{,}2637$. Latihan: verifikasi peluang lengkap 4 jenis secara langsung lewat pola $(2,1,1,1)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi multi-pemain pada permainan bridge penuh.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung kajian kasus bola 3 warna di Buku 02 Bab 18 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suku $j=4$ padahal tidak mungkin mengambil $k \ge 1$ kartu tanpa satu pun jenis muncul.</p>
  </details>
  <details>
  <summary><h3>D. Peluang minimal satu keberhasilan pada percobaan berulang</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan peluang $1 - (1-p)^n$ dengan aturan praktis batas $n \approx \ln(1/\alpha)/p$ dan aproksimasi Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah percobaan minimum agar peluang minimal satu keberhasilan melampaui ambang target $\gamma$ [S1].</p>
  <h4>Poin bahasan</h4><p>Penyelesaian $1 - (1-p)^n \ge \gamma$ lewat logaritma; aproksimasi $1 - (1-p)^n \approx 1 - e^{-np}$; aturan $1/p$ percobaan memberi $1 - 1/e \approx 63{,}2\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah percobaan ambang $n^*$ adalah bilangan bulat terkecil sehingga peluang minimal satu sukses dalam $n^*$ uji independen mencapai minimal $\gamma$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$n \ge \frac{\ln(1 - \gamma)}{\ln(1 - p)}$ (pembulatan ke atas / ceiling).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika peluang menang undian tiap kali mencoba adalah $p = 0{,}05$, berapa percobaan minimal agar peluang menang minimal 1 kali mencapai $90\%$? $n \ge \frac{\ln(0{,}10)}{\ln(0{,}95)} = \frac{-2{,}3026}{-0{,}05129} \approx 44{,}89 \implies n^* = 45$. Latihan: hitung $n^*$ untuk $p=0{,}01$ dan $\gamma = 0{,}50$.</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Geometrik dan Poisson formal dibahas di rumpun variabel acak.</p>
  <h4>Keterkaitan</h4><p>Menjembatani PIE kasus independen dengan aplikasi reliabilitas sistem.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $44{,}89$ ke bawah menjadi $44$, padahal pada $n=44$ peluangnya masih di bawah $90\%$.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan penjumlahan langsung pada risiko bertumpuk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menjumlahkan peluang gagal komponen $np$ selalu terlalu besar dan dapat melebihi 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan estimasi kasar $S_1 = np$ dengan nilai eksak $1 - (1-p)^n$ dan mengukur selisih overestimasi [S1].</p>
  <h4>Poin bahasan</h4><p>Contoh lemparan koin 3 kali: $3(0{,}5) = 1{,}5$ vs eksak $0{,}875$; kapan $np$ akurat ($np \ll 1$); batas galat Bonferroni $S_2 = \binom{n}{2}p^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi risiko aditif mengasumsikan irisan berpasangan sangat kecil ($S_2 \approx 0$) sehingga $P(\cup A_i) \approx \sum P(A_i)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Galat overestimasi berada di $[0, S_2]$: $S_1 - S_2 \le 1 - (1-p)^n \le S_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 10 uji dengan peluang kesalahan masing-masing $p=0{,}05$: estimasi kasar $np = 0{,}50$; eksak $1 - 0{,}95^{10} \approx 0{,}4013$ (galat $+0{,}0987$, masih di bawah $S_2 = 45(0{,}0025) = 0{,}1125$). Latihan: hitung galat untuk $n=10, p=0{,}002$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regresi logistik atau model bahaya proporsional.</p>
  <h4>Keterkaitan</h4><p>Mempertegas bahaya mengabaikan irisan sebagaimana diperingatkan sejak Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan peluang kejadian $p=0{,}25$ terjadi minimal sekali dalam 4 uji adalah $4 \times 0{,}25 = 100\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peristiwa majemuk dengan syarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan inklusi-eksklusi dengan kendala tambahan seperti urutan, posisi terlarang, serta pengelompokan bersyarat dalam ruang sampel terbatas.</p>
  <details>
  <summary><h3>A. Menghitung gabungan peristiwa pada ruang sampel bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan ukuran ruang semesta dan pembilang irisan ketika suatu kondisi awal telah ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan PIE setelah mempersempit ruang sampel ke peristiwa pengondisi $C$ [S2].</p>
  <h4>Poin bahasan</h4><p>Identitas $P(A \cup B \mid C) = P(A \mid C) + P(B \mid C) - P(A \cap B \mid C)$; perubahan penyebut menjadi $|C|$; pemeriksaan konsistensi.</p>
  <h4>Definisi &amp; notasi</h4><p>PIE bersyarat adalah penerapan prinsip inklusi-eksklusi pada ukuran peluang bersyarat $P(\cdot \mid C)$ selama $P(C) > 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cup B \mid C) = \frac{|(A \cap C) \cup (B \cap C)|}{|C|} = P(A \mid C) + P(B \mid C) - P(A \cap B \mid C)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah dadu adil dilempar. Diketahui hasilnya genap ($C = \{2,4,6\}$). Peluang hasilnya $> 3$ ($A$) atau kelipatan 3 ($B$) adalah $P(A \mid C) = 2/3$, $P(B \mid C) = 1/3$, $P(A \cap B \mid C) = P(\{6\} \mid C) = 1/3$, sehingga hasilnya $2/3$. Latihan: hitung untuk kondisi $C$ = bilangan ganjil.</p>
  <h4>Batas Cakupan</h4><p>Teorema Bayes dan analisis pohon bersyarat mendalam diulas pada rumpun peluang bersyarat.</p>
  <h4>Keterkaitan</h4><p>Menjembatani PIE murni (Bab 1 sampai Bab 6) dengan soal kombinasi bersyarat.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $P(A \cap B)$ tanpa syarat alih-alih $P(A \cap B \mid C)$.</p>
  </details>
  <details>
  <summary><h3>B. Susunan barisan dengan larangan beberapa pasangan berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Memakai PIE untuk menghitung permutasi ketika dua, tiga, atau lebih pasangan spesifik dilarang duduk bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan PIE atas peristiwa pelanggaran $A_i$ ('pasangan ke-$i$ berdampingan') pada barisan linear [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa metode selipan gagal untuk banyak pasangan saling lepas; perhitungan irisan $A_1 \cap A_2$; pemisahan pasangan terpisah vs pasangan berbagi elemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan larangan disebut terpisah (disjoint pairs) bila tidak berbagi orang yang sama; jika berbagi orang, tiga orang dapat membentuk blok linear berurutan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m$ pasangan terpisah dari $n$ orang: $|A_{i_1} \cap ... \cap A_{i_j}| = (n-j)! \cdot 2^j$.</p>
  <h4>Contoh &amp; latihan</h4><p>6 orang (3 pasang suami-istri) duduk berjajar tanpa ada pasangan yang duduk berdampingan: $6! - \binom{3}{1}5!\cdot 2 + \binom{3}{2}4!\cdot 4 - \binom{3}{3}3!\cdot 8 = 720 - 720 + 288 - 48 = 240$. Peluang $= 240/720 = 1/3$. Latihan: ulangi untuk 2 pasang suami-istri ($n=4$).</p>
  <h4>Batas Cakupan</h4><p>Masalah *ménage* (meja bundar dengan pasangan terlarang) hanya disebut sebagai pengayaan.</p>
  <h4>Keterkaitan</h4><p>Mengatasi keterbatasan metode selipan yang dibahas pada Buku 02 Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua pasangan yang berbagi satu orang (seperti AB dan BC) tetap memiliki $2^2 = 4$ orientasi, padahal hanya ada 2 orientasi yaitu ABC dan CBA.</p>
  </details>
  <details>
  <summary><h3>C. Susunan kata dengan larangan substring tertentu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kata atau kode yang menghindari satu atau beberapa pola berurutan terlarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak string yang bebas dari sekumpulan pola terlarang menggunakan PIE [S1].</p>
  <h4>Poin bahasan</h4><p>Pola terlarang tidak tumpang tindih; pola tumpang tindih diri (misal 'AA' di dalam 'AAA'); pembagian kasus panjang irisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Substring terlarang adalah barisan karakter berurutan yang tidak boleh muncul di posisi mana pun dalam string yang dibentuk [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dua blok terlarang terpisah tidak bertumpuk, perlakukan keduanya sebagai unit terikat dalam $(n - \text{total reduksi})!$ susunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak permutasi huruf A, B, C, D, E, F yang tidak memuat pola AB maupun CD: total $6!=720$; memuat AB: $5!=120$; memuat CD: $5!=120$; memuat AB dan CD: $4!=24$. Hasil $= 720 - 120 - 120 + 24 = 504$. Latihan: hitung jika pola terlarangnya adalah AB dan BC (perhatikan irisan ABC).</p>
  <h4>Batas Cakupan</h4><p>Otomata hingga atau teori bahasa formal untuk pola berulang panjang di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung prinsip irisan Bab 3 ke permutasi karakter.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa AB dan BC dapat bergabung menjadi satu blok ABC berpanjang 3, bukan dua blok terpisah berpanjang 4.</p>
  </details>
  <details>
  <summary><h3>D. Peluang kejadian majemuk dengan kendala kelompok ganda</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan PIE ketika sampel harus memenuhi dua atau lebih syarat representasi kategori secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan metode komplemen dan PIE untuk memastikan minimal 1 anggota dari setiap kelompok hadir [S2].</p>
  <h4>Poin bahasan</h4><p>Pemilihan panitia dari 3 departemen; peristiwa pelanggaran $A_i$ = 'departemen ke-$i$ tidak terwakili'; verifikasi dengan penjumlahan kasus langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Kendala representasi penuh mensyaratkan setiap subpopulasi berbeda muncul minimal satu kali dalam sampel berukuran $k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = \binom{N_{\text{tot}}}{k} - \sum |A_i| + \sum |A_i \cap A_j| - ...$</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 4 dosen, 3 asisten, dan 3 mahasiswa (total 10), dibentuk tim 4 orang yang memuat minimal 1 dari tiap unsur: $\binom{10}{4} = 210$. Tidak ada dosen: $\binom{6}{4}=15$; tidak ada asisten: $\binom{7}{4}=35$; tidak ada mahasiswa: $\binom{7}{4}=35$. Irisan 2 kosong: hanya dosen $\binom{4}{4}=1$; lainnya 0. Hasil $= 210 - (15+35+35) + 1 = 126$. Peluang $= 126/210 = 3/5$. Latihan: verifikasi angka 126 dengan pola $(2,1,1)$, $(1,2,1)$, dan $(1,1,2)$.</p>
  <h4>Batas Cakupan</h4><p>Masalah alokasi kuota optimal memakai pemrograman linear integer tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi contoh panitia Buku 02 Bab 14 ke multi-kendala.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kembali kasus 'hanya dosen' ($\binom{4}{4}=1$) saat mengurangkan dua kategori kosong.</p>
  </details>
  <details>
  <summary><h3>E. Validasi irisan majemuk melalui uji batas nonnegatif</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah syarat gabungan dan irisan yang diberikan soal masuk akal secara aljabar sebelum menghitung peluang akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menolak konfigurasi syarat yang saling berkontradiksi dengan uji ketimpangan atom [S1].</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan $P(A \cap B \cap C^c) \ge 0$; pemeriksaan jumlah seluruh irisan; koreksi jika ukuran populasi lebih kecil dari jumlah syarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi syarat adalah terpenuhinya syarat $P(E) \ge 0$ untuk seluruh $2^n$ atom ruang sampel yang dihasilkan oleh sistem kendala [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib dipenuhi: $P(A \cap B) \le \min(P(A), P(B))$ dan $P(A \cap B \cap C) \ge P(A \cap B) + P(A \cap C) - P(A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dikatakan $P(A)=0{,}4$, $P(A \cap B)=0{,}3$, $P(A \cap C)=0{,}25$, maka batas bawah $P(A \cap B \cap C) \ge 0{,}3 + 0{,}25 - 0{,}4 = 0{,}15$. Klaim $P(A \cap B \cap C) = 0{,}05$ mustahil. Latihan: cari batas bawah $P(A \cap B \cap C)$ jika $P(A)=0{,}5, P(A \cap B)=0{,}3, P(A \cap C)=0{,}35$.</p>
  <h4>Batas Cakupan</h4><p>Uji kelayakan umum dengan linear programming di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca membedah konsistensi data survei di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan angka kontradiktif ke rumus PIE dan menerima hasil akhir meskipun salah satu wilayah atom negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penempatan tanpa titik tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas masalah klasik *derangement* (permutasi tanpa satu pun elemen di posisi aslinya), rumus PIE-nya, rekurensi, limit $1/e$, dan variasi $k$ titik tetap.</p>
  <details>
  <summary><h3>A. Definisi titik tetap dan masalah topi/surat tertukar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan masalah klasik Montmort (surat dimasukkan ke amplop acak) dengan pencacahan manual untuk $n=1,2,3,4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan derangement $D_n$ dan mendaftar seluruh derangement untuk $n \le 4$ secara akurat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Arti titik tetap $\pi(i) = i$; daftar $D_1=0, D_2=1, D_3=2, D_4=9$; interpretasi peluang semua salah alamat.</p>
  <h4>Definisi &amp; notasi</h4><p>Derangement (subfaktorial $D_n$ atau $!n$) adalah permutasi dari $\{1, 2, ..., n\}$ sedemikian rupa sehingga tidak ada elemen $i$ yang menempati posisinya semula ($\pi(i) \ne i$ untuk semua $i$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai awal: $D_0 = 1, D_1 = 0, D_2 = 1, D_3 = 2, D_4 = 9$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 3 surat berlabel 1, 2, 3, terdapat $3! = 6$ cara penempatan: hanya $(2,3,1)$ dan $(3,1,2)$ yang tidak memiliki titik tetap, sehingga $D_3 = 2$ dan $P = 2/6 = 1/3$. Latihan: daftar seluruh 9 derangement untuk $n = 4$ dan pastikan tidak ada yang memuat angka 1 di posisi 1.</p>
  <h4>Batas Cakupan</h4><p>Permutasi dengan siklus panjang khusus hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Merupakan aplikasi paling terkenal dari komplemen gabungan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira $D_n = n! - n$ atau $D_n = (n-1)!$, yang keduanya salah mulai $n = 4$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan rumus derangement memakai inklusi-eksklusi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $D_n = n! \sum_{k=0}^n \frac{(-1)^k}{k!}$ melalui peristiwa $A_i$: 'elemen ke-$i$ berada di tempatnya sendiri'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus eksak dan peluang derangement $P(D_n)$ menggunakan PIE [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Irisan $k$ elemen tetap memiliki $(n-k)!$ permutasi sisa; pembatalan $(n-k)!$ pada $\binom{n}{k}(n-k)! = n!/k!$; bentuk peluang $P(D_n)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa titik tetap $A_i = \{\pi : \pi(i) = i\}$ menyatakan bahwa surat ke-$i$ masuk ke amplop ke-$i$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$D_n = n! \sum_{k=0}^n \frac{(-1)^k}{k!}$ dan $P(\text{tidak ada titik tetap}) = \frac{D_n}{n!} = \sum_{k=0}^n \frac{(-1)^k}{k!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 5$: $D_5 = 120\left(1 - 1 + \frac{1}{2} - \frac{1}{6} + \frac{1}{24} - \frac{1}{120}\right) = 60 - 20 + 5 - 1 = 44$. Peluang $= \frac{44}{120} = \frac{11}{30} \approx 0{,}3667$. Latihan: hitung $D_6$ dan peluangnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian berbasis teori graf atau polinomial benteng (rook polynomial).</p>
  <h4>Keterkaitan</h4><p>Penerapan sempurna dari bentuk simetris PIE Bab 4 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memulai indeks dari $k=1$ alih-alih $k=0$ sehingga tanda keseluruhan terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Konvergensi cepat menuju 1/e dan aturan bilangan bulat terdekat</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan betapa cepatnya $P(D_n)$ mendekati $e^{-1} \approx 0{,}367879$ bahkan untuk $n$ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan ketidakbergantungan peluang derangement terhadap $n$ untuk $n \ge 5$ dan menghitung $D_n$ cepat lewat $n!/e$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan deret Taylor $e^{-1}$ dengan $P(D_n)$; galat deret bolak-balik $\le \frac{1}{(n+1)!}$; rumus $D_n = \operatorname{round}(n!/e)$ untuk $n \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta $e^{-1} \approx 0{,}36787944$ adalah limit peluang tidak ada satu pun kecocokan ketika jumlah surat $n \to \infty$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\lim_{n \to \infty} \frac{D_n}{n!} = \frac{1}{e}$, dan untuk $n \ge 1$, $D_n = \left\lfloor \frac{n!}{e} + \frac{1}{2} \right\rfloor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$: $4!/e = 24/2{,}71828 \approx 8{,}83 \implies 9 = D_4$. Pada $n=5$: $120/e \approx 44{,}15 \implies 44 = D_5$. Artinya peluang tidak ada topi yang kembali ke pemiliknya hampir sama baik untuk 10 orang maupun 10 juta orang ($\approx 36{,}8\%$). Latihan: periksa apakah $D_7 = 1854$ dari $\operatorname{round}(5040/e)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas bukti formal teorema konvergensi deret Taylor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kombinatorika diskrit dengan konstanta analisis $e$.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika $n$ bertambah menjadi 1000 orang, peluang semua surat salah alamat akan mendekati nol.</p>
  </details>
  <details>
  <summary><h3>D. Peluang tepat k titik tetap (partial derangement)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang tepat $k$ dari $n$ orang menerima topinya sendiri (bilangan *rencontres*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang tepat $k$ kecocokan menggunakan pemilihan $k$ titik tetap diikuti derangement pada $n-k$ elemen sisa [S1].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $\binom{n}{k} D_{n-k}$; pendekatan Poisson $\frac{e^{-1}}{k!}$ untuk $n$ besar; sifat peluang rata-rata tetap $1$ kecocokan.</p>
  <h4>Definisi &amp; notasi</h4><p>Partial derangement dengan tepat $k$ titik tetap adalah permutasi yang menjaga tepat $k$ elemen tetap di posisi semula dan mengacak habis $n-k$ elemen lainnya tanpa titik tetap [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(X = k) = \frac{\binom{n}{k} D_{n-k}}{n!} = \frac{1}{k!} \sum_{j=0}^{n-k} \frac{(-1)^j}{j!} \approx \frac{e^{-1}}{k!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n = 4$, peluang tepat 1 orang mendapat suratnya sendiri: $\frac{\binom{4}{1} D_3}{24} = \frac{4 \cdot 2}{24} = \frac{8}{24} = \frac{1}{3}$. Tepat 2: $\frac{\binom{4}{2} D_2}{24} = \frac{6}{24} = \frac{1}{4}$. Tepat 3: $0$ (mustahil). Tepat 4: $\frac{1}{24}$. Total $= \frac{9+8+6+0+1}{24} = 1$. Latihan: hitung peluang tepat 2 kecocokan untuk $n=5$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal konvergensi ke distribusi Poisson($\lambda=1$) dibahas pada rumpun variabel acak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan derangement langsung dengan rumus tepat $m$ peristiwa di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang tepat $n-1$ titik tetap bernilai positif; nyatanya selalu 0 karena elemen terakhir tidak punya pilihan lain selain posisinya sendiri.</p>
  </details>
  <details>
  <summary><h3>E. Relasi rekurensi derangement dan variasi larangan umum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $D_n = (n-1)(D_{n-1} + D_{n-2})$ secara kombinatorial untuk perhitungan bertahap cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rekurensi derangement untuk menghitung $D_n$ tanpa menjabarkan deret pecahan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pemisahan kasus elemen 1 ke posisi $k$: apakah elemen $k$ kembali ke posisi 1 (sisa $D_{n-2}$) atau tidak (sisa $D_{n-1}$); bentuk alternatif $D_n = nD_{n-1} + (-1)^n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi rekurensi menyatakan nilai $D_n$ secara langsung dari satu atau dua suku sebelumnya ($D_{n-1}, D_{n-2}$) tanpa penjumlahan panjang [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$D_n = (n - 1)(D_{n-1} + D_{n-2})$ untuk $n \ge 2$, atau $D_n = n D_{n-1} + (-1)^n$ untuk $n \ge 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $D_3=2$ dan $D_4=9$: $D_5 = 4(9 + 2) = 44$; cek alternatif $D_5 = 5(9) + (-1)^5 = 45 - 1 = 44$. $D_6 = 5(44 + 9) = 265$. Latihan: hitung $D_7$ memakai kedua rumus rekurensi.</p>
  <h4>Batas Cakupan</h4><p>Variasi *derangement* dengan beberapa objek identik atau posisi terlarang acak (polinomial benteng) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis PIE pada derangement sebelum beralih ke pengambilan berurutan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa tanda $(-1)^n$ pada rumus $nD_{n-1} + (-1)^n$ bernilai positif untuk $n$ genap dan negatif untuk $n$ ganjil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Peluang pada pengambilan berurutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan inklusi-eksklusi pada skenario pengambilan berurutan (dengan dan tanpa pengembalian) seperti kemunculan pola, pengumpulan item, dan kartu berurutan.</p>
  <details>
  <summary><h3>A. Pengambilan berurutan dengan pengembalian dan larangan pola</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang barisan percobaan menghindari satu atau beberapa kategori secara berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan kejadian 'kategori tertentu tidak pernah muncul' pada $k$ penarikan berurutan dengan pengembalian [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ruang sampel berurutan $n^k$; peluang tidak ada merah atau tidak ada biru; koreksi irisan tidak ada keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengambilan berurutan dengan pengembalian, himpunan hasil tanpa kategori $i$ memiliki ukuran $(n - n_i)^k$ sehingga peluang irisannya sangat sederhana [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A_1 \cup A_2) = \frac{(n-n_1)^k}{n^k} + \frac{(n-n_2)^k}{n^k} - \frac{(n-n_1-n_2)^k}{n^k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kotak berisi 2 merah, 3 biru, 5 putih (total 10). Diambil 4 bola berurutan dengan pengembalian. Peluang tidak ada merah ATAU tidak ada biru: $P(\text{tanpa M}) = (8/10)^4 = 0{,}4096$; $P(\text{tanpa B}) = (7/10)^4 = 0{,}2401$; $P(\text{tanpa M dan B}) = (5/10)^4 = 0{,}0625$. Maka $P = 0{,}4096 + 0{,}2401 - 0{,}0625 = 0{,}5872$. Latihan: hitung peluang muncul minimal 1 merah DAN minimal 1 biru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rantai Markov penyerap untuk pola urutan berturut-turut panjang.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 Subbab D ke konteks kotak multikategori.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kejadian 'tidak ada merah' dan 'tidak ada biru' saling bebas padahal hasil irisannya $(0{,}5)^4 = 0{,}0625 \ne 0{,}4096 \times 0{,}2401$.</p>
  </details>
  <details>
  <summary><h3>B. Pengambilan berurutan tanpa pengembalian dengan batas kategori</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan PIE pada penarikan bertahap tanpa pengembalian saat tiap kategori memiliki jumlah terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perhitungan irisan pada pengambilan tanpa pengembalian dari kasus dengan pengembalian [S2].</p>
  <h4>Poin bahasan</h4><p>Penggantian pangkat $(n-n_i)^k$ menjadi permutasi $P(n-n_i, k)$; syarat domain $n-n_i \ge k$ (jika tidak, peluang 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku irisan nol muncul otomatis apabila sisa bola yang diizinkan lebih sedikit daripada jumlah tarikan $k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{tanpa kategori } i) = \frac{P(N - N_i, k)}{P(N, k)} = \frac{\binom{N - N_i}{k}}{\binom{N}{k}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari kotak 2 merah, 3 biru, 5 putih (total 10), diambil 4 tanpa pengembalian. Peluang tidak ada merah: $\binom{8}{4}/\binom{10}{4} = 70/210 = 1/3$; tanpa biru: $\binom{7}{4}/210 = 35/210 = 1/6$; tanpa keduanya: $\binom{5}{4}/210 = 5/210 = 1/42$. Maka $P(\text{minimal 1M dan 1B}) = 1 - (1/3 + 1/6 - 1/42) = 1 - 20/42 = 22/42 = 11/21 \approx 0{,}5238$. Latihan: ulangi bila yang diambil 6 bola.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembaruan distribusi kondisional langkah demi langkah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perbedaan numerik tegas terhadap Subbab A ($0{,}4128$ vs $0{,}5238$).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk $k=6$, suku $\binom{5}{6}$ bernilai $0$, bukan bilangan negatif atau eror.</p>
  </details>
  <details>
  <summary><h3>C. Peluang urutan posisi terlarang pada pembagian kartu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang tidak ada kartu tertentu muncul tepat pada nomor urut tertentu dalam penarikan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode derangement parsial saat hanya sebagian posisi yang dilarang cocok [S1].</p>
  <h4>Poin bahasan</h4><p>Variasi derangement pada $m < n$ kartu khusus; irisan $j$ kecocokan bernilai $(n-j)!$; tabel perbandingan untuk $m=1,2,3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sub-derangement terjadi apabila hanya $m$ elemen tertentu dari $n$ elemen yang dilarang menempati posisi aslinya, sementara $n-m$ elemen lain bebas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{tidak ada dari } m \text{ cocok}) = \sum_{j=0}^m (-1)^j \binom{m}{j} \frac{(n-j)!}{n!}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 5 kartu bernomor 1 sampai 5 yang diacak, peluang kartu 1 bukan di posisi 1 DAN kartu 2 bukan di posisi 2: $1 - \binom{2}{1}\frac{4!}{5!} + \binom{2}{2}\frac{3!}{5!} = 1 - \frac{2}{5} + \frac{1}{20} = \frac{13}{20} = 0{,}65$. Latihan: hitung untuk $m = 3$ kartu terlarang cocok dari 5 kartu.</p>
  <h4>Batas Cakupan</h4><p>Masalah umum larangan pada posisi acak (papan catur) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan derangement Bab 8 dengan skenario penarikan berurutan.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\binom{n}{j}$ alih-alih $\binom{m}{j}$ ketika hanya $m$ elemen yang dikenai larangan.</p>
  </details>
  <details>
  <summary><h3>D. Peluang kemunculan pasangan berurutan (kartu kembar bersebelahan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang terjadinya minimal satu pasangan berurutan sama nilai dalam urutan kartu atau lemparan dadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan PIE pada peristiwa $A_i$ = 'posisi $i$ dan $i+1$ bernilai sama' [S1].</p>
  <h4>Poin bahasan</h4><p>Efek rantai saat $A_1$ dan $A_2$ beririsan (tiga berurutan sama); perbandingan dengan $A_1$ dan $A_3$ (dua pasangan terpisah).</p>
  <h4>Definisi &amp; notasi</h4><p>Peristiwa lokal berurutan $A_i$ bergantung pada jendela berindeks $(i, i+1)$ sehingga dua peristiwa tetangga $A_i, A_{i+1}$ berbagi satu posisi bersama [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k$ lemparan dadu adil: $P(A_i) = 1/6$, $P(A_1 \cap A_2) = 1/36$, $P(A_1 \cap A_3) = 1/36$ (kebetulan sama pada lemparan independen!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 lemparan dadu adil, hitung peluang ada dua lemparan berurutan bernilai sama: $P(A_1 \cup A_2 \cup A_3) = 3(1/6) - 3(1/36) + 1(1/216) = \frac{108 - 18 + 1}{216} = \frac{91}{216} \approx 0{,}4213$. Verifikasi komplemen: $1 - \frac{6 \cdot 5^3}{6^4} = 1 - \frac{125}{216} = \frac{91}{216}$. Latihan: mengapa rumus komplemen di atas hanya bekerja untuk 'tidak ada dua berurutan sama'?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas run lengths panjang memakai fungsi pembangkit.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju perbandingan cara langsung vs komplemen di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil komplemen selalu sulit padahal untuk lemparan berurutan independen perkalian $6 \cdot 5^{k-1}$ jauh lebih cepat.</p>
  </details>
  <details>
  <summary><h3>E. Kajian batas jumlah warna pada pengambilan berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan seluruh warna hadir sebelum bola habis ditarik menggunakan perbandingan peluang berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah peluang 'seluruh warna muncul' meningkat monoton seiring bertambahnya jumlah tarikan $k$ [S2].</p>
  <h4>Poin bahasan</h4><p>Perhitungan $k=3, 4, 5$ pada kotak 3 warna; cek batas saat $k > N - \min(N_i)$ (peluang wajib menjadi 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas deterministik kelengkapan $k_{\text{pasti}}$ adalah $N - \min(N_i) + 1$, yakni jumlah penarikan tanpa pengembalian yang menurut prinsip sarang merpati menjamin semua kategori pasti muncul [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $k \ge N - \min(N_i) + 1$, berlaku $P(\text{semua kategori muncul}) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kotak berisi 2 merah, 3 biru, 5 putih ($N=10$, $\min=2$). Maka pada $k = 10 - 2 + 1 = 9$ bola tanpa pengembalian, peluang seluruh 3 warna muncul adalah tepat $1$. Pada $k=8$, satu-satunya cara gagal adalah kedua bola merah tertinggal, jadi $P(\text{gagal}) = \frac{\binom{8}{8}}{\binom{10}{8}} = \frac{1}{45}$ dan $P(\text{lengkap}) = \frac{44}{45}$. Latihan: hitung $k_{\text{pasti}}$ jika kotak berisi 4 merah, 5 biru, 6 hijau.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah *stopping time* acak seperti waktu rata-rata munculnya warna terakhir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip sarang merpati dengan PIE tanpa pengembalian.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang warna lengkap pada $k=9$ memakai rumus dengan pengembalian sehingga memperoleh nilai $< 1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Membandingkan cara langsung dan komplemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis kapan masalah peluang kombinatorial lebih efisien diselesaikan langsung lewat penjumlahan kasus, lewat komplemen tunggal, atau lewat PIE penuh.</p>
  <details>
  <summary><h3>A. Kriteria pemilihan jalur: hitung jumlah suku terlebih dahulu</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan banyaknya kasus atau suku yang harus dievaluasi pada tiga jalur penyelesaian berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jalur paling ringkas dan paling tahan galat sebelum mulai berhitung [S1].</p>
  <h4>Poin bahasan</h4><p>Aturan praktis: pilih jalur dengan jumlah kasus terkecil dan simetri tertinggi; hindari jalur langsung jika melibatkan $> 4$ partisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya hitung manual adalah jumlah sub-kasus atau suku PIE berbeda yang wajib dievaluasi dan dijumlahkan untuk mendapatkan hasil eksak [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus baru; bandingkan jumlah suku $M_{\text{langsung}}$, $M_{\text{komplemen}}$, dan $M_{\text{PIE}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada soal 'minimal 1 angka dalam 10 lemparan koin': jalur langsung membutuhkan 10 suku $\sum_{k=1}^{10} \binom{10}{k}$, sedangkan komplemen hanya 1 suku $1 - (1/2)^{10} = 1023/1024$. Latihan: bandingkan jumlah suku untuk soal 'minimal 2 angka dalam 10 lemparan koin'.</p>
  <h4>Batas Cakupan</h4><p>Dalam komputasi komputer modern, kecepatan berbeda tidak terlalu signifikan untuk $n < 20$, namun risiko galat manusia sangat berbeda.</p>
  <h4>Keterkaitan</h4><p>Merangkum pengalaman pemecahan soal dari Bab 2 sampai Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengerjakan jalur pertama yang terpikirkan tanpa berhenti 10 detik untuk mengecek komplemennya.</p>
  </details>
  <details>
  <summary><h3>B. Komparasi tiga jalur pada kasus bola tiga warna</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan satu soal sama dengan tiga cara (langsung partisi, komplemen manual, dan PIE simetris) lalu merekonsiliasi angkanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kesamaan hasil numerik antara cara langsung, komplemen, dan PIE pada masalah multikategori [S2].</p>
  <h4>Poin bahasan</h4><p>Jalur 1 (jumlah partisi lengkap); jalur 2 (komplemen satu/dua warna hilang); jalur 3 (PIE penuh); pemeriksaan selisih.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekonsiliasi tiga jalur adalah teknik verifikasi puncak ketika satu pembilang diuji lewat tiga dekomposisi logika yang berbeda [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N_{\text{langsung}} = N_{\text{komplemen}} = N_{\text{PIE}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil 4 bola dari 3M, 3B, 3H ($\binom{9}{4}=126$), peluang semua 3 warna muncul: Jalur langsung pola $(2,1,1)$ ada 3 jenis $= 3 \cdot \binom{3}{2}\binom{3}{1}\binom{3}{1} = 3 \cdot 27 = 81$. Jalur PIE: $126 - 3\binom{6}{4} + 3\binom{3}{4} = 126 - 45 + 0 = 81$. Peluang $= 81/126 = 9/14$. Latihan: ulangi rekonsiliasi tersebut untuk 5 bola.</p>
  <h4>Batas Cakupan</h4><p>Untuk $k=5$ atau lebih, jumlah partisi langsung meningkat pesat sehingga PIE menjadi unggul.</p>
  <h4>Keterkaitan</h4><p>Memperkuat tradisi verifikasi ganda dari Buku 02 Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 3 permutasi warna untuk pola $(2,1,1)$ pada jalur langsung sehingga hanya mendapat 27.</p>
  </details>
  <details>
  <summary><h3>C. Kapan cara langsung mengalahkan inklusi-eksklusi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kasus di mana irisan justru rumit dihitung sedangkan daftar kasus saling lepas sangat singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali skenario asimetris kecil di mana dekomposisi langsung lebih aman daripada PIE [S1].</p>
  <h4>Poin bahasan</h4><p>Kasus 'tepat $m$ kategori terisi' untuk $m$ kecil; kasus kendala kondisional berlapis; kasus pohon dua tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan dekomposisi langsung muncul apabila ruang peristiwa $A$ hanya terdiri atas sedikit partisi sederhana dibandingkan banyaknya irisan pada $A^c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih langsung jika $|\mathcal{P}(A)| < 2^n - 1$ dan setiap partisi mudah dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 bola (2 merah, 3 biru, 5 hijau), peluang mengambil 3 bola dengan tepat 1 merah dan minimal 1 biru: hanya ada 2 kasus saling lepas yaitu $(1M, 2B, 0H)$ dan $(1M, 1B, 1H)$, total $2\cdot 3 + 2\cdot 3\cdot 5 = 6 + 30 = 36$, peluang $36/120 = 3/10$. Lebih singkat dibanding PIE. Latihan: selesaikan dengan komplemen lalu bandingkan panjang langkahnya.</p>
  <h4>Batas Cakupan</h4><p>Keunggulan ini berlaku untuk soal berskala kecil hingga sedang.</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan kecenderungan berlebihan menggunakan PIE pada setiap soal.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus PIE pada kasus yang hanya terdiri dari 2 sub-kasus saling lepas.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari jebakan 'ganda komplemen'</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan tanda ketika soal sudah mengandung kata negatif ('tidak', 'bukan', 'tanpa') lalu diselesaikan dengan komplemen lagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kalimat negatif ganda ke simbol himpunan dengan benar sebelum menerapkan PIE [S2].</p>
  <h4>Poin bahasan</h4><p>Penerjemahan 'tidak ada yang gagal' $\to (\cup F_i)^c$; 'tidak semua berhasil' $\to \cup F_i$; tabel kebenaran dua kalimat mirip.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan ganda komplemen adalah kekeliruan mengurangkan hasil dari $1$ sebanyak dua kali (atau satu kali kurang) karena bingung dengan negasi dalam kalimat soal [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ekuivalensi: 'tidak semua $S_i$' $\equiv$ 'minimal satu $S_i^c$'; 'tidak satu pun $S_i$' $\equiv$ 'semua $S_i^c$'.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $A_i$ adalah 'sistem $i$ berfungsi', maka 'peluang sistem gagal karena tidak semua komponen berfungsi' adalah $P(\bigcup A_i^c) = 1 - P(\bigcap A_i)$, bukan $P(\bigcap A_i^c)$. Latihan: terjemahkan 'tidak benar bahwa tidak ada siswa yang lulus' ke simbol paling sederhana.</p>
  <h4>Batas Cakupan</h4><p>Logika predikat lanjut tidak dibahas di luar keperluan peluang dasar.</p>
  <h4>Keterkaitan</h4><p>Menyambung hukum De Morgan Bab 5 dengan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampur definisi $A_i$ antara 'berhasil' dan 'gagal' di tengah proses pengerjaan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar cek 4 pertanyaan sebelum memilih metode</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kerangka keputusan cepat untuk memilih langsung, komplemen, saling bebas, atau PIE penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengeksekusi kerangka keputusan 4 pertanyaan secara disiplin pada soal kombinatorial baru [S1].</p>
  <h4>Poin bahasan</h4><p>1) Apakah peristiwa saling lepas? 2) Apakah saling bebas? 3) Apakah komplemen berupa irisan sederhana? 4) Apakah irisan simetris?</p>
  <h4>Definisi &amp; notasi</h4><p>Kerangka 4 pertanyaan adalah urutan penyaringan untuk menyederhanakan soal ke alat paling ringan sebelum beralih ke PIE penuh [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan prioritas: Saling lepas $\to$ Saling bebas komplemen $\to$ PIE simetris $\to$ PIE umum / partisi langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan pada 'minimal 1 dari 5 alarm berbunyi jika masing-masing independen dengan $p=0{,}3$': Pertanyaan 1 (Tidak), Pertanyaan 2 (Ya) $\implies$ langsung pakai $1 - (0{,}7)^5 = 0{,}83193$ tanpa perlu menjabarkan 31 suku PIE. Latihan: jalankan 4 pertanyaan untuk soal derangement 6 surat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode simulasi komputer atau fungsi pembangkit.</p>
  <h4>Keterkaitan</h4><p>Menutup separuh pertama Buku 03 dan menyiapkan alat tabel di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melompati pertanyaan 1 dan 2 sehingga memakai perhitungan berpanjang-panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel irisan peristiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan penyusunan tabel irisan terstruktur untuk mengelola data banyak peristiwa, mendeteksi inkonsistensi angka, dan menghitung suku simetris $S_k$ secara rapi.</p>
  <details>
  <summary><h3>A. Merancang tabel atom dan marginal untuk dua hingga tiga peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Mengubah daftar angka naratif menjadi tabel baris-kolom yang memudahkan penjumlahan dan audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi narasi soal multi-peristiwa ke dalam tabel irisan lengkap beserta jumlah marginal [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kolom kode biner $(I_1, I_2, I_3)$; kolom jumlah/peluang atom; kolom pengecekan jumlah marginal $P(A_i)$ dan total semesta $= 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel irisan peristiwa adalah daftar tabular dari seluruh atom saling lepas ruang sampel beserta status keanggotaan tiap peristiwa dan peluang masing-masing [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A_i) = \sum_{\omega \in A_i} P(\omega)$ dan $\sum_{\text{semua atom}} P(\omega) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3 peristiwa $A, B, C$, buat 8 baris dari $(0,0,0)$ sampai $(1,1,1)$. Jumlahkan semua baris dengan bit pertama $1$ untuk memverifikasi $P(A)$, bit kedua $1$ untuk $P(B)$, bit ketiga $1$ untuk $P(C)$, dan total 8 baris harus tepat $1{,}00$. Latihan: susun tabel 8 baris untuk data $P(A)=0{,}5, P(B)=0{,}4, P(C)=0{,}3$ dari Bab 3.</p>
  <h4>Batas Cakupan</h4><p>Untuk $n \ge 5$ peristiwa tanpa simetri, tabel atom ($2^n \ge 32$ baris) menjadi terlalu panjang untuk ditulis manual.</p>
  <h4>Keterkaitan</h4><p>Menyambung representasi kode biner dari Bab 1 Subbab C ke tabel kerja operasional.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan irisan pasangan $P(A \cap B)$ di dalam kolom atom tanpa mengurangkan $P(A \cap B \cap C)$.</p>
  </details>
  <details>
  <summary><h3>B. Tabel ringkasan suku simetris S_1, S_2, ..., S_n</h3></summary>
  <p><strong>Catatan:</strong> Merekap setiap kombinasi irisan berorde sama ke dalam satu tabel agar tidak ada pasangan atau tripel yang terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel rekap $S_k$ lengkap dengan kontrol jumlah suku $\binom{n}{k}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Penulisan indeks leksikografis agar tidak ada irisan ganda; pemeriksaan tepat $\binom{n}{k}$ entri di baris ke-$k$; kolom tanda $(-1)^{k-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol jumlah suku adalah pemeriksaan bahwa baris orde $k$ dalam tabel rekap PIE memuat persis $\binom{n}{k}$ kombinasi indeks berbeda [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=4$: $S_1$ (4 suku), $S_2$ (6 suku), $S_3$ (4 suku), $S_4$ (1 suku). Total $= 4+6+4+1 = 15 = 2^4 - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar 6 pasangan indeks untuk $S_2$ pada $n=4$: $(1,2), (1,3), (1,4), (2,3), (2,4), (3,4)$. Mengurutkan indeks menaik mencegah penulisan ganda seperti $(2,1)$ atau terlewatnya $(2,4)$. Latihan: susun daftar lengkap $\binom{5}{3} = 10$ tripel untuk $S_3$ pada $n=5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi array/bitwise dalam bahasa pemrograman.</p>
  <h4>Keterkaitan</h4><p>Mendukung ketelitian penggunaan rumus umum Bab 4 dan rumus Jordan.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pasangan $(1,2)$ dan $(2,1)$ sekaligus sehingga $S_2$ bernilai dua kali lipat dari yang seharusnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengisi sel irisan yang hilang dengan aljabar tabel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan satu atau dua sel irisan yang tidak diketahui menggunakan syarat jumlah marginal dan peluang gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecahkan sistem persamaan linear sederhana dari tabel irisan yang sebagian selnya kosong [S2].</p>
  <h4>Poin bahasan</h4><p>Derajat kebebasan (untuk 3 peristiwa ada 8 atom dan 7 parameter independen); pemecahan berurutan dari persamaan dengan 1 variabel tak diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kendala marginal adalah relasi linear yang menghubungkan atom-atom dengan jumlah diketahui (seperti $P(A)$, $P(A \cap B)$, atau $P(A \cup B \cup C)$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cap B \cap C) = P(A \cup B \cup C) - S_1 + S_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui $S_1 = 1{,}30$, $S_2 = 0{,}55$, dan $P(A \cup B \cup C) = 0{,}85$. Maka irisan ketiganya pasti $P(A \cap B \cap C) = 0{,}85 - 1{,}30 + 0{,}55 = 0{,}10$. Latihan: jika diketahui $P(A^c \cap B^c \cap C^c) = 0{,}12$ dengan $S_1=1{,}25$ dan $S_2=0{,}48$, cari $S_3$.</p>
  <h4>Batas Cakupan</h4><p>Jika jumlah persamaan lebih sedikit dari jumlah variabel, yang diperoleh adalah interval batas, bukan nilai tunggal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat penaksiran irisan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan irisan yang hilang bernilai $0$ tanpa dasar informasi saling lepas.</p>
  </details>
  <details>
  <summary><h3>D. Peta perbedaan antara tabel irisan dan tabel kontingensi</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas perbedaan struktur antara tabel 8 atom (3 peristiwa biner) dengan tabel kontingensi $r \times c$ (2 peubah kategorik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih format tabel yang tepat sesuai jenis variabel soal: 3+ peristiwa biner vs 2 variabel banyak kategori [S2].</p>
  <h4>Poin bahasan</h4><p>Tabel kontingensi $r \times c$ untuk 2 variabel saling lepas internal; tabel biner $2^n$ untuk $n$ peristiwa boleh terjadi bersamaan; konversi tabel $2 \times 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tabel kontingensi $r \times c$, setiap baris bersifat saling lepas dengan baris lain dan setiap kolom saling lepas dengan kolom lain [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tabel $2 \times 2$: $P(A \cup B) = \frac{n_{11} + n_{10} + n_{01}}{N} = \frac{N - n_{00}}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah survei menguji pilihan 'Jurusan' (3 pilihan, saling lepas) dan 'Transportasi' (2 pilihan, saling lepas): gunakan tabel kontingensi $3 \times 2$. Namun untuk minat 'Matematika, Fisika, Kimia' (bisa pilih lebih dari 1): gunakan tabel irisan 8 baris. Latihan: klasifikasikan 3 contoh survei ke format tabel yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Uji independensi chi-kuadrat pada tabel kontingensi dibahas di rumpun statistika inferensial.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 17 (*Inklusi-eksklusi dan tabel kontingensi*).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan peserta yang menyukai dua mata pelajaran ke dua baris berbeda dalam satu tabel kontingensi sehingga total melebihi $100\%$.</p>
  </details>
  <details>
  <summary><h3>E. Uji konsistensi tabel irisan sebelum perhitungan akhir</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan checklist tiga lapis: nonnegativitas semua atom, batas marginal, dan jumlah total $= 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan kesalahan input angka atau salah hitung pada tabel irisan dalam kurang dari satu menit [S1].</p>
  <h4>Poin bahasan</h4><p>Cek 1: tiap sel atom $\ge 0$; Cek 2: jumlah sel di dalam $A_i$ tepat sama dengan $P(A_i)$; Cek 3: total semua sel tepat $1$ (atau $N$).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi integritas tabel adalah pengujian wajib bahwa tabel yang dibangun memenuhi seluruh aksioma Kolmogorov untuk ruang peluang hingga [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\forall \omega \in \Omega: P(\omega) \ge 0$ dan $\sum_{\omega \in \Omega} P(\omega) = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah tabel 8 atom menghasilkan atom $(1,0,0) = -0{,}04$ sementara jumlah totalnya kebetulan $1{,}00$, tabel tersebut tetap GAGAL verifikasi karena melanggar aksioma nonnegativitas. Latihan: identifikasi penyebab angka $-0{,}04$ pada kasus $P(A)=0{,}4, P(A \cap B)=0{,}25, P(A \cap C)=0{,}25, P(A \cap B \cap C)=0{,}06$.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini memvalidasi konsistensi internal, bukan kebenaran pengumpulan data lapangan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum mengkatalogkan kesalahan umum PIE di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa total tabel sama dengan $1$ tanpa mengecek apakah ada sel atom yang bernilai negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum inklusi-eksklusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima kesalahan paling sering dalam penerapan prinsip inklusi-eksklusi beserta gejala, contoh salah-benar, dan cara pencegahannya.</p>
  <details>
  <summary><h3>A. Salah tanda berganti (+ dan -) pada irisan berorde tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kekeliruan mengurangkan seluruh suku irisan tanpa mengembalikan irisan berorde ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan pola tanda $(-1)^{k-1}$ benar untuk setiap suku $S_k$ pada gabungan maupun $(-1)^k$ pada komplemen [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pola tanda gabungan: $+S_1 - S_2 + S_3 - S_4 + ...$; pola tanda komplemen: $1 - S_1 + S_2 - S_3 + S_4 - ...$; uji elemen anggota 3 himpunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan paritas tanda terjadi ketika suku irisan bertiga (atau lebih tinggi) diberi tanda salah sehingga elemen di irisan pusat terhitung $-1$ atau $+2$ kali [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungan: koefisien $S_k$ adalah $(-1)^{k-1}$. Komplemen: koefisien $S_k$ adalah $(-1)^k$ (dengan $S_0 = 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $P(A \cup B \cup C)$ dengan $S_1=1{,}2, S_2=0{,}5, S_3=0{,}1$: salah tanda memberi $1{,}2 - 0{,}5 - 0{,}1 = 0{,}6$ (salah!); benar memberi $1{,}2 - 0{,}5 + 0{,}1 = 0{,}8$. Latihan: cek bobot elemen di $A \cap B \cap C$ pada rumus yang salah tersebut ($3 - 3 - 1 = -1$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian deret berganti tanda pada analisis real.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali bukti bobot elemen dari Bab 1 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengingat 'tambahkan yang tunggal, kurangkan semua irisan' sebagai aturan umum.</p>
  </details>
  <details>
  <summary><h3>B. Menjumlahkan P(A) + P(B) tanpa memeriksa saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak numerik fatal ketika aturan penjumlahan sederhana dipakai pada kejadian yang sebenarnya beririsan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi pelanggaran asumsi saling lepas saat menjumlahkan peluang atau frekuensi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Gejala paling jelas: hasil peluang $> 1$ atau total persentase survei $> 100\%$; gejala halus: hasil $< 1$ tetapi meleset jauh dari nilai sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan berlebih (additive fallacy) adalah penggunaan $P(\cup A_i) = \sum P(A_i)$ padahal terdapat pasangan $i \ne j$ dengan $P(A_i \cap A_j) > 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Besar kesalahan tepat sama dengan $\sum P(A_i) - P(\cup A_i) = S_2 - S_3 + ... \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu dek 52 kartu, peluang mendapat kartu Merah (26/52) atau kartu As (4/52) bukan $30/52$, melainkan $(26+4-2)/52 = 28/52 = 7/13$, karena ada 2 kartu As merah (hati dan wajik). Latihan: hitung besar kesalahan bila $P(A)=0{,}3, P(B)=0{,}4$ saling bebas tetapi dihitung sebagai saling lepas.</p>
  <h4>Batas Cakupan</h4><p>Untuk peristiwa sangat langka ($S_2 \ll S_1$), galatnya kecil sehingga sering dipakai sebagai taksiran awal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peringatan Bab 1 dengan kasus nyata Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Merasa aman karena hasil $P(A)+P(B) = 0{,}70$ masih di bawah $1$, padahal nilai sejatinya $0{,}58$.</p>
  </details>
  <details>
  <summary><h3>C. Mengasumsikan P(A irisan B) = P(A)P(B) tanpa dasar independensi</h3></summary>
  <p><strong>Catatan:</strong> Membedah kebiasaan mengganti irisan tak diketahui dengan hasil kali peluang marginal pada kejadian bergantung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kasus yang memperbolehkan $P(A \cap B) = P(A)P(B)$ dari kasus pengambilan tanpa pengembalian atau data survei [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Irisan pada data survei nyata hampir selalu berkorelasi; pengambilan tanpa pengembalian merusak independensi; uji apakah $P(A \cap B) - P(A)P(B) \ne 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias asumsi independensi terjadi apabila analis memperlakukan peristiwa yang saling berkaitan (positif atau negatif) seolah-olah saling bebas demi mengisi sel irisan yang kosong [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kovarians dua indikator: $\operatorname{Cov}(I_A, I_B) = P(A \cap B) - P(A)P(B) = 0$ hanya jika $A$ dan $B$ saling bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam survei, 50% siswa suka Fisika ($A$) dan 50% suka Kimia ($B$). Jika dipakai asumsi independen, $P(A \cap B)=0{,}25$ dan $P(A \cup B)=0{,}75$. Padahal bila kedua minat berkorelasi kuat positif ($P(A \cap B)=0{,}40$), maka $P(A \cup B)=0{,}60$. Latihan: hitung $P(A \cup B)$ jika keduanya tidak mungkin disukai bersamaan ($P(A \cap B)=0$).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran kekuatan asosiasi (koefisien korelasi phi, odds ratio) dibahas di rumpun statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan utama sebelum mengerjakan Bab 16 (*Menaksir besar irisan*).</p>
  <h4>Kesalahan umum</h4><p>Mengisi sel irisan kosong pada soal survei dengan $P(A)P(B)$ seolah itu adalah fakta yang tersirat.</p>
  </details>
  <details>
  <summary><h3>D. Melupakan suku irisan tidak simetris atau irisan nol</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan mengalikan satu nilai irisan dengan $\binom{n}{k}$ ketika tidak semua irisan berpeluang sama, atau memaksa irisan mustahil menjadi positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa syarat simetri sebelum meringkas $S_k$ menjadi $\binom{n}{k} p_k$ dan menangani irisan yang mustahil secara benar [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan $(A_2, A_3, A_5)$ di mana KPK berpasangan berbeda; kasus koefisien binomial atas $<$ bawah bernilai 0; kesalahan menyalin angka antar-irisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Asimetri irisan muncul ketika ukuran $|A_i \cap A_j|$ bergantung pada pasangan indeks $(i, j)$ yang dipilih sehingga seluruh $\binom{n}{2}$ suku harus dihitung satu per satu [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\binom{n}{k} p_k$ HANYA jika seluruh $\binom{n}{k}$ irisan berukuran $k$ memiliki nilai $p_k$ identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bilangan 1 sampai 60 dengan $A_2$ (kelipatan 2), $A_3$ (kelipatan 3), dan $A_4$ (kelipatan 4): $|A_2 \cap A_3| = 10$, $|A_3 \cap A_4| = 5$, dan $|A_2 \cap A_4| = |A_4| = 15$ (tidak sama!). Maka $S_2 = 10 + 5 + 15 = 30$, bukan $3 \times 10$. Latihan: lanjutkan hitung $|A_2 \cup A_3 \cup A_4|$ untuk 1 sampai 60.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan graf keterbagian umum.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung catatan kewaspadaan dari Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis $3 \times |A_2 \cap A_3|$ tanpa memeriksa $\operatorname{lcm}(2,4) = 4$.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan mencampur kalimat 'minimal', 'tepat', dan 'paling banyak'</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga kuantor jumlah agar tidak salah memilih antara rumus gabungan PIE dan rumus Jordan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan frasa batas jumlah ke himpunan nilai $k$ yang tepat [S1].</p>
  <h4>Poin bahasan</h4><p>'Minimal 1' ($k \ge 1$); 'tepat 1' ($k = 1$); 'paling banyak 1' ($k \in \{0, 1\}$); 'tidak semua' ($k \le n-1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan kuantor terjadi ketika soal menanyakan satu himpunan nilai jumlah kejadian (misal $k = 1$) tetapi rumus yang digunakan menghitung himpunan lain (misal $k \ge 1$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=3$: $P(k \ge 1) = S_1 - S_2 + S_3$; $P(k = 1) = S_1 - 2S_2 + 3S_3$; $P(k \le 1) = 1 - S_2 + 2S_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $S_1 = 1{,}0, S_2 = 0{,}3, S_3 = 0{,}05$: 'minimal 1' $= 0{,}75$; 'tepat 1' $= 0{,}55$; 'paling banyak 1' $= 1 - 0{,}3 + 0{,}10 = 0{,}80$. Latihan: periksa apakah $P(k \le 1) = P(k = 0) + P(k = 1)$ bernilai tepat $0{,}80$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketimpangan ekor distribusi umum (Markov/Chebyshev).</p>
  <h4>Keterkaitan</h4><p>Menutup katalog kesalahan Bab 12 sebelum memasuki rangkaian latihan Bab 13 sampai Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'paling banyak satu' adalah komplemen dari 'paling sedikit satu', padahal komplemennya adalah 'paling sedikit dua'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan dua peristiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan bertingkat untuk gabungan, irisan, komplemen, dan beda simetris dua peristiwa dari berbagai konteks disiplin.</p>
  <details>
  <summary><h3>A. Latihan aljabar peluang dua peristiwa (tanpa konteks cerita)</h3></summary>
  <p><strong>Catatan:</strong> Melatih manipulasi rumus $P(A \cup B)$, $P(A \cap B)$, $P(A \setminus B)$, dan $P(A^c \cap B^c)$ secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seluruh besaran dua peristiwa dari sembarang tiga besaran yang diketahui [S1].</p>
  <h4>Poin bahasan</h4><p>Variasi masukan: diketahui $(P(A), P(B), P(A \cup B))$; diketahui $(P(A), P(B), P(A^c \cap B^c))$; diketahui $(P(A \setminus B), P(B \setminus A), P(A \cap B))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat atom dua peristiwa ditentukan secara unik oleh tepat tiga informasi independen (karena jumlah keempatnya selalu 1) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A^c \cap B^c) = 1 - P(A \cup B) = 1 - P(A) - P(B) + P(A \cap B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui $P(A)=0{,}62$, $P(B)=0{,}48$, dan $P(A^c \cap B^c)=0{,}15$. Maka $P(A \cup B)=0{,}85$ dan $P(A \cap B)=0{,}62+0{,}48-0{,}85=0{,}25$. Latihan: hitung $P(A \triangle B)$ dan $P(A^c \cup B^c)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua peristiwa; versi tiga peristiwa berada di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melatih kelancaran rumus Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara $P(A^c \cap B^c)$ dan $P(A^c \cup B^c) = 1 - P(A \cap B)$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan kartu remi dan dadu untuk dua peristiwa</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan PIE dua peristiwa pada ruang sampel klasik kartu 52 lembar dan 2 dadu adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal gabungan dua sifat pada kartu dan dadu tanpa menghitung ganda [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kartu 'Hati atau Raja'; kartu 'Merah atau kartu bergambar (J,Q,K)'; dua dadu 'jumlah 7 atau ada angka 6'.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang sampel diskrit seragam, setiap suku PIE dihitung sebagai rasio kardinalitas himpunan terhadap $|\Omega|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cup B) = \frac{|A| + |B| - |A \cap B|}{|\Omega|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua dadu adil dilempar ($|\Omega|=36$). Peluang jumlah mata 7 ($A$, 6 hasil) atau muncul minimal satu mata 6 ($B$, 11 hasil): irisannya $\{(1,6),(6,1)\}$ (2 hasil). Maka $P(A \cup B) = \frac{6+11-2}{36} = \frac{15}{36} = \frac{5}{12}$. Latihan: hitung peluang mengambil 1 kartu acak berupa kartu Hitam atau kartu berangka genap (2,4,6,8,10).</p>
  <h4>Batas Cakupan</h4><p>Pengambilan banyak kartu bertumpuk berada di Bab 6 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 pada permainan klasik peluang.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $|B|$ (minimal satu dadu 6) sebagai $6+6=12$ tanpa mengurangkan pasangan $(6,6)$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan keterbagian dua pembagi dalam rentang tertentu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak kelipatan $a$ atau $b$ pada rentang $[L, R]$ yang tidak dimulai dari $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak kelipatan pada interval sembarang $[L, R]$ memakai selisih fungsi lantai [S1].</p>
  <h4>Poin bahasan</h4><p>Rumus $\lfloor R/d \rfloor - \lfloor (L-1)/d \rfloor$; kasus $a$ dan $b$ tidak koprima; verifikasi pada rentang pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak kelipatan $d$ dalam rentang inklusif $[L, R]$ sama dengan banyak kelipatan di $[1, R]$ dikurangi yang berada di $[1, L-1]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N_d(L, R) = \left\lfloor \frac{R}{d} \right\rfloor - \left\lfloor \frac{L-1}{d} \right\rfloor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari bilangan bulat 50 sampai 150 (total $150 - 50 + 1 = 101$ bilangan), berapa yang habis dibagi 4 atau 6? $N_4 = \lfloor 150/4 \rfloor - \lfloor 49/4 \rfloor = 37 - 12 = 25$. $N_6 = 25 - 8 = 17$. $N_{12} = 12 - 4 = 8$. Total $= 25 + 17 - 8 = 34$. Peluang $= 34/101$. Latihan: hitung untuk rentang 100 sampai 200 dengan pembagi 3 atau 5.</p>
  <h4>Batas Cakupan</h4><p>Tiga pembagi dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 2 Subbab E ke interval bawah $L > 1$.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R - L = 100$ sebagai ukuran ruang sampel alih-alih $R - L + 1 = 101$, atau mengurangkan $\lfloor L/d \rfloor$ yang membuang batas $L$ jika $L$ kelipatan $d$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan batas Fréchet dan validasi klaim laporan</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah angka persentase dua kategori dalam artikel atau laporan berita konsisten secara matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas sah irisan dan menolak laporan statistik yang mustahil [S3].</p>
  <h4>Poin bahasan</h4><p>Pengecekan $P(A)+P(B)-1 \le P(A \cap B) \le \min(P(A),P(B))$; identifikasi pelanggaran; menghitung rentang ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kelayakan marginal memeriksa apakah pasangan angka $(P(A), P(B), P(A \cap B))$ memenuhi seluruh batas Fréchet dua peristiwa [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\max(0, P(A)+P(B)-1) \le P(A \cap B) \le \min(P(A), P(B))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah artikel melaporkan 82% responden memakai aplikasi A, 65% memakai aplikasi B, dan 40% memakai keduanya. Cek batas bawah: $0{,}82 + 0{,}65 - 1 = 0{,}47$. Karena $0{,}40 < 0{,}47$, klaim tersebut mustahil (implikasi $P(A \cup B) = 1{,}07 > 1$). Latihan: tentukan rentang nilai $P(A \cap B)$ yang sah untuk angka 82% dan 65% tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan margin of error akibat sampel kecil jika persentase diambil dari survei terpisah.</p>
  <h4>Keterkaitan</h4><p>Melatih kewaspadaan literasi data dari Bab 2 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menerima persentase gabungan di atas 100% tanpa mengecek apakah responden berasal dari populasi yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan kontekstual: dua peristiwa pada kendali mutu dan TI</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang kegagalan minimal satu server atau lolos tidaknya produk dengan dua jenis pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan masalah teknis sederhana menjadi gabungan dan beda simetris dua peristiwa [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kegagalan ganda vs tunggal pada dua sistem cadangan; irisan dua uji cacat (visual dan dimensi); penafsiran risiko operasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam kendali mutu, penolakan lot (reject) sering didefinisikan sebagai gabungan cacat tipe A atau tipe B ($R = A \cup B$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(\text{lolos}) = 1 - [P(A) + P(B) - P(A \cap B)]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu produk gagal uji visual dengan peluang $0{,}04$, gagal uji listrik dengan peluang $0{,}03$, dan gagal keduanya $0{,}01$. Peluang produk ditolak $= 0{,}04+0{,}03-0{,}01 = 0{,}06$; peluang lolos sempurna $= 0{,}94$; peluang gagal tepat satu uji $= 0{,}04+0{,}03-0{,}02 = 0{,}05$. Latihan: hitung peluang gagal uji listrik jika diketahui hanya 1 dari 2 uji yang gagal.</p>
  <h4>Batas Cakupan</h4><p>Model keandalan jaringan seri-paralel penuh dengan puluhan komponen dibahas di mata kuliah keandalan teknik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks teknis bagi kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang gagal tepat satu uji sama dengan peluang ditolak ($0{,}06$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan tiga peristiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan tiga peristiwa mencakup diagram Venn 8 wilayah, bilangan bulat tiga pembagi, serta rumus tepat $k$ dari 3 peristiwa.</p>
  <details>
  <summary><h3>A. Latihan pengisian diagram Venn tiga lingkaran dari data agregat</h3></summary>
  <p><strong>Catatan:</strong> Melatih prosedur inside-out fill pada berbagai variasi data tiga himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi seluruh 8 wilayah atom secara akurat dan menjawab pertanyaan gabungan/eksklusif [S2].</p>
  <h4>Poin bahasan</h4><p>Pertanyaan 'hanya A', 'A dan B saja', 'tepat 2 kategori', 'minimal 2 kategori', dan 'tidak satu pun'.</p>
  <h4>Definisi &amp; notasi</h4><p>Data agregat tiga peristiwa umumnya menyediakan $|A|, |B|, |C|$, ketiga irisan pasangan, dan irisan pusat $|A \cap B \cap C|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tepat 2 kategori: $S_2 - 3S_3$. Minimal 2 kategori: $S_2 - 2S_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 80 peserta lomba: $|A|=42, |B|=35, |C|=30, |A \cap B|=15, |A \cap C|=12, |B \cap C|=10, |A \cap B \cap C|=4$. Maka tepat 2 kategori $= (15+12+10) - 3(4) = 25$; minimal 2 kategori $= 25 + 4 = 29$; minimal 1 $= 107 - 37 + 4 = 74$; tidak satu pun $= 6$. Latihan: hitung banyak peserta yang ikut tepat 1 cabang lomba dan verifikasi $45 + 25 + 4 + 6 = 80$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup visualisasi 4 lingkaran.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara penuh Bab 3 Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira 'minimal 2 kategori' sama dengan $S_2 = 37$, yang menghitung irisan pusat sebanyak 3 kali.</p>
  </details>
  <details>
  <summary><h3>B. Latihan tiga pembagi pada bilangan bulat dan totien</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bilangan yang habis dibagi minimal satu dari tiga bilangan serta bilangan yang bebas ketiganya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai KPK berpasangan dan bertiga secara teliti saat pembagi tidak saling koprima [S1].</p>
  <h4>Poin bahasan</h4><p>KPK kasus koprima $(2,3,5)$ vs kasus tidak koprima $(4,6,10)$; peluang bilangan bebas dari tiga faktor prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiga pembagi $a, b, c$, irisan bertiga memuat semua kelipatan $\operatorname{lcm}(a, b, c)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$|A_a \cup A_b \cup A_c| = \lfloor N/a \rfloor + \lfloor N/b \rfloor + \lfloor N/c \rfloor - \lfloor N/\operatorname{lcm}(a,b) \rfloor - \lfloor N/\operatorname{lcm}(a,c) \rfloor - \lfloor N/\operatorname{lcm}(b,c) \rfloor + \lfloor N/\operatorname{lcm}(a,b,c) \rfloor$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 1 sampai 120, hitung banyak bilangan yang habis dibagi 4, 6, atau 10: $\operatorname{lcm}(4,6)=12, \operatorname{lcm}(4,10)=20, \operatorname{lcm}(6,10)=30, \operatorname{lcm}(4,6,10)=60$. Maka $(30+20+12) - (10+6+4) + 2 = 62 - 20 + 2 = 44$. Latihan: hitung peluang bilangan acak dari 1 sampai 105 tidak habis dibagi 3, 5, maupun 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema bilangan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 3 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $4 \times 6 \times 10 = 240$ sebagai KPK bertiga padahal KPK sebenarnya adalah $60$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan tiga peristiwa pada kata sandi dan kode</h3></summary>
  <p><strong>Catatan:</strong> Menghitung banyak sandi panjang $k$ yang mengandung minimal satu huruf kapital, satu huruf kecil, dan satu angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan PIE tiga pelanggaran pada pencacahan kode alfanumerik [S1].</p>
  <h4>Poin bahasan</h4><p>Definisi pelanggaran $A_1$ (tanpa kapital), $A_2$ (tanpa kecil), $A_3$ (tanpa angka); total abjad $26+26+10=62$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode kuat tiga kelas adalah string sepanjang $k$ dari himpunan karakter gabungan yang memuat minimal satu anggota dari setiap kelas karakter wajib [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$N = 62^k - (36^k + 36^k + 52^k) + (10^k + 26^k + 26^k) - 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kode 3 karakter ($k=3$): $62^3 - 2(36^3) - 52^3 + 10^3 + 2(26^3) = 238328 - 93312 - 140608 + 1000 + 35152 = 40560$. Cek langsung: $3! \cdot 26 \cdot 26 \cdot 10 = 6 \cdot 6760 = 40560$! Latihan: hitung peluang sandi 4 karakter acak dari 62 karakter memenuhi ketiga kelas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan keamanan siber atau entropi Shannon password modern.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kecocokan persis antara PIE dan perhitungan permutasi langsung untuk $k=3$.</p>
  <h4>Kesalahan umum</h4><p>Menghitung irisan 'tanpa huruf kapital dan tanpa huruf kecil' sebagai $0$ alih-alih $10^k$ (masih boleh angka).</p>
  </details>
  <details>
  <summary><h3>D. Latihan tepat satu, tepat dua, dan tepat tiga dari S_1, S_2, S_3</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan rumus ringkas Jordan untuk $n=3$ tanpa harus menggambar diagram Venn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah triplet $(S_1, S_2, S_3)$ langsung menjadi distribusi lengkap $P(E_0), P(E_1), P(E_2), P(E_3)$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Evaluasi cepat keempat peluang; pemeriksaan jumlah $= 1$; interpretasi makna distribusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi jumlah peristiwa terjadi $(P(E_0), P(E_1), P(E_2), P(E_3))$ membentuk distribusi peluang diskrit sah yang seluruh nilainya nonnegatif dan berjumlah 1 [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(E_0)=1-S_1+S_2-S_3$, $P(E_1)=S_1-2S_2+3S_3$, $P(E_2)=S_2-3S_3$, $P(E_3)=S_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui $S_1=1{,}50, S_2=0{,}72, S_3=0{,}10$. Maka $P(E_3)=0{,}10$, $P(E_2)=0{,}72-0{,}30=0{,}42$, $P(E_1)=1{,}50-1{,}44+0{,}30=0{,}36$, $P(E_0)=1-1{,}50+0{,}72-0{,}10=0{,}12$. Cek jumlah: $0{,}10+0{,}42+0{,}36+0{,}12=1{,}00$. Latihan: ulangi untuk $S_1=0{,}90, S_2=0{,}27, S_3=0{,}027$ (kasus independen $p=0{,}3$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mean dan varians variabel $X$ = jumlah peristiwa terjadi diulas di rumpun variabel acak.</p>
  <h4>Keterkaitan</h4><p>Melatih kelancaran rumus Jordan dari Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa setiap $P(E_m)$ wajib $\ge 0$; bila satu bernilai negatif maka kombinasi $(S_1,S_2,S_3)$ tidak valid.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pemeriksaan batas untuk tiga peristiwa simetris</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai minimum dan maksimum $S_3$ apabila $S_1$ dan $S_2$ tetap pada tiga peristiwa simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rentang nilai sah $P(A \cap B \cap C)$ agar semua wilayah atom tetap nonnegatif [S1].</p>
  <h4>Poin bahasan</h4><p>Empat syarat nonnegativitas pada sistem simetris ($E_0, E_1, E_2, E_3 \ge 0$); grafik garis bilangan $p_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah fisibel $p_3$ adalah interval nilai $S_3$ yang membuat keempat peluang $P(E_0), P(E_1), P(E_2), P(E_3)$ secara serentak $\ge 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $E_0,E_1,E_2,E_3 \ge 0$: $\max(0, \frac{2S_2 - S_1}{3}) \le S_3 \le \min(\frac{S_2}{3}, 1 - S_1 + S_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $S_1 = 1{,}50$ dan $S_2 = 0{,}60$: batas bawah $\max(0, \frac{1{,}20-1{,}50}{3}) = 0$; batas atas $\min(0{,}20, 0{,}10) = 0{,}10$. Jadi $S_3 \in [0, 0{,}10]$. Latihan: hitung rentang sah $S_3$ untuk $S_1=1{,}80, S_2=1{,}05$.</p>
  <h4>Batas Cakupan</h4><p>Optimizasi linear umum untuk $n$ besar di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi penaksiran irisan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengambil batas atas $S_2/3$ saja tanpa memeriksa syarat $P(E_0) = 1 - S_1 + S_2 - S_3 \ge 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita survei minat siswa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kasus nyata pengolahan survei pilihan ganda (responden boleh memilih lebih dari satu minat) dengan PIE, diagram Venn, dan audit konsistensi.</p>
  <details>
  <summary><h3>A. Struktur survei multi-pilihan dan penentuan semesta responden</h3></summary>
  <p><strong>Catatan:</strong> Membedakan total jawaban terpilih (jumlah centang) dari total responden unik ($N$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan jumlah suara pilihan ($\sum |A_i|$) dari jumlah responden unik ($|\bigcup A_i|$) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penyebab jumlah persentase pilihan melebihi $100\%$; kategori 'tidak memilih satu pun'; definisi penyebut peluang responden acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Survei multi-pilihan (multiple-response survey) mengizinkan setiap responden memilih 0, 1, atau lebih dari $m$ opsi yang tersedia sehingga kategori tidak saling lepas [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\sum_{i=1}^m |A_i| = |E_1| + 2|E_2| + ... + m|E_m| \ge \left|\bigcup_{i=1}^m A_i\right|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sekolah menyurvei 200 siswa tentang minat klub (Musik, Olahraga, Sains). Total centang adalah $110+95+80 = 285$ (rata-rata $1{,}425$ klub per siswa), namun responden unik tetap $N = 200$. Latihan: jelaskan mengapa rata-rata klub per siswa sama dengan $S_1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembobotan survei kompleks (*survey weighting* atau *stratified sampling*).</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh pemahaman diagram Venn dan tabel Bab 3 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan total centang (285) padahal pertanyaan menanyakan peluang memilih siswa secara acak dari 200 siswa.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung siswa yang meminati tepat satu dan minimal dua klub</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan hasil survei 3 klub menjadi profil minat eksklusif, ganda, dan tanpa minat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun profil distribusi jumlah klub pilihan tiap siswa memakai PIE dan rumus Jordan [S1].</p>
  <h4>Poin bahasan</h4><p>Pengisian dari irisan ketiga klub; penghitungan siswa di tepat 2 klub; siswa tidak ikut klub mana pun; verifikasi jumlah 200 siswa.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil intensitas minat adalah pembagian populasi ke dalam kelas $E_0, E_1, E_2, E_3$ berdasarkan berapa banyak klub yang diikuti seorang siswa [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$|E_0| = N - S_1 + S_2 - S_3$, $|E_1| = S_1 - 2S_2 + 3S_3$, $|E_2| = S_2 - 3S_3$, $|E_3| = S_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 200 siswa: $|M|=110, |O|=95, |S|=80$, $|M \cap O|=45, |M \cap S|=35, |O \cap S|=30$, $|M \cap O \cap S|=15$. Maka $S_1=285, S_2=110, S_3=15$. Hasil: $|E_3|=15$, $|E_2|=110-45=65$, $|E_1|=285-220+45=110$, $|E_0|=200-285+110-15=10$. Total $= 15+65+110+10 = 200$. Latihan: hitung peluang siswa terpilih acak mengikuti minimal 2 klub.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prediksi minat berbasis machine learning.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung latihan Bab 14 Subbab A dan D.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $15$ dari masing-masing irisan pasangan tetapi lupa menambahkannya kembali saat menghitung $|E_1|$.</p>
  </details>
  <details>
  <summary><h3>C. Menemukan nilai irisan hilang dari laporan survei parsial</h3></summary>
  <p><strong>Catatan:</strong> Menentukan $|M \cap O \cap S|$ saat laporan hanya mencantumkan jumlah siswa yang tidak memilih satu pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung irisan pusat yang tidak dilaporkan secara langsung memakai persamaan PIE [S2].</p>
  <h4>Poin bahasan</h4><p>Penyusunan persamaan $N - |E_0| = S_1 - S_2 + S_3$; penyelesaian untuk $S_3$; verifikasi semua 8 atom nonnegatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekonstruksi irisan hilang adalah pemecahan nilai $S_3$ ketika $|E_0|$ atau $|\cup A_i|$ diketahui bersama $S_1$ dan $S_2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$S_3 = |\cup A_i| - S_1 + S_2 = (N - |E_0|) - S_1 + S_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila laporan menyebut 10 dari 200 siswa tidak memilih klub ($|E_0|=10$), $S_1=285$, dan $S_2=110$, maka $|M \cap O \cap S| = (200-10) - 285 + 110 = 15$. Latihan: tentukan $S_3$ jika $|E_0| = 25$ dengan $S_1=285$ dan $S_2=110$, lalu periksa apakah ada wilayah atom menjadi negatif.</p>
  <h4>Batas Cakupan</h4><p>Jika dua irisan berbeda sama-sama hilang, hanya rentang nilai (bukan angka tunggal) yang dapat ditentukan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik aljabar tabel Bab 11 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Langsung menganggap $|M \cap O \cap S| = 0$ tanpa mengecek apakah $N - |E_0| = S_1 - S_2$.</p>
  </details>
  <details>
  <summary><h3>D. Menangani responden tidak menjawab dan bias sampel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas kategori 'tidak berminat satu pun' dari 'tidak mengembalikan kuesioner (non-response)'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan non-responden dari atom $E_0$ sebelum menghitung peluang [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan total populasi target ($N_{\text{pop}}$) vs responden valid ($N_{\text{valid}}$); dampak salah memasukkan non-response ke $E_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-response adalah responden yang tidak memberikan jawaban sama sekali sehingga status keanggotaannya pada $A_1, A_2, A_3$ tidak teramati [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(E_0 \mid \text{merespons}) = \frac{|E_0|}{N_{\text{valid}}}$, bukan $\frac{|E_0| + N_{\text{non-resp}}}{N_{\text{pop}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dari 250 siswa kelas, 50 tidak mengisi formulir dan 10 dari 200 yang mengisi tidak memilih klub, maka proporsi siswa tanpa minat pada data valid adalah $10/200 = 5\%$, bukan $60/250 = 24\%$. Latihan: hitung ulang proporsi siswa menyukai Musik terhadap $N_{\text{valid}}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik imputasi statistika untuk *missing data* di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketelitian definisi ruang sampel sejak Buku 01.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan formulir kosong sebagai jawaban 'tidak suka semua opsi'.</p>
  </details>
  <details>
  <summary><h3>E. Komunikasi hasil survei agar bebas salah tafsir</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil survei multi-pilihan dengan label jelas antara 'persentase dari responden' dan 'persentase dari total pilihan'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan tabel dan kalimat interpretasi survei yang akurat secara matematis [S1].</p>
  <h4>Poin bahasan</h4><p>Aturan penulisan keterangan 'total $> 100\%$ karena pilihan ganda'; pemisahan persentase atom eksklusif (total tepat $100\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan transparan mewajibkan pencantuman penyebut ($N$ responden atau total suara) pada setiap persentase agar pembaca tidak salah menjumlahkan kategori bertumpang tindih [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek pelaporan: jumlah persen atom $(E_0, E_1, E_2, E_3)$ wajib tepat $100\%$; jumlah persen marginal $(M, O, S)$ sama dengan $100 \cdot S_1\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 200 siswa: laporkan '55% ikut tepat 1 klub, 32,5% ikut tepat 2 klub, 7,5% ikut ketiga klub, dan 5% tidak ikut klub (total = 100%)', terpisah dari '55% berminat Musik, 47,5% Olahraga, 40% Sains (dapat memilih lebih dari satu)'. Latihan: revisi satu paragraf laporan berita yang menjumlahkan 55%+47,5%+40%=142,5% lalu menyebutnya 'jumlah yang tidak mungkin'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain visual infografis atau UI dasbor.</p>
  <h4>Keterkaitan</h4><p>Menutup studi survei sebelum masuk ke penaksiran irisan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan marginal multi-pilihan dalam diagram lingkaran (pie chart) seolah-olah irisan saling lepas.</p>
  </details>
  <details>
  <summary><h3>F. Perluasan survei ke empat pilihan minat dengan koreksi ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan strategi menangani 4 klub menggunakan tabel $S_1, S_2, S_3, S_4$ tanpa menggambar 4 lingkaran rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang minimal satu minat pada 4 opsi survei tanpa bergantung pada diagram Venn [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa diagram 4 lingkaran rawan salah visual; penggunaan tabel 15 suku $S_1$ sampai $S_4$; pemeriksaan batas Bonferroni.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi PIE empat kategori menggunakan 4 suku tunggal, 6 irisan ganda, 4 irisan tiga, dan 1 irisan empat ($4-6+4-1$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$|A_1 \cup A_2 \cup A_3 \cup A_4| = S_1 - S_2 + S_3 - S_4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 siswa dengan 4 opsi klub, jika $S_1 = 180, S_2 = 120, S_3 = 40, S_4 = 10$, maka siswa yang ikut minimal 1 klub adalah $180 - 120 + 40 - 10 = 90$ (10 siswa tidak ikut satu pun). Latihan: uji batas Bonferroni setelah $S_1 - S_2$ ($60 \le 90$) dan setelah $S_1 - S_2 + S_3$ ($100 \ge 90$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode *hierarchical clustering* atau *association rules* untuk data survei besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh konkret transisi dari visualisasi 3 lingkaran ke rumus umum Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Tetap mencoba memaksa menggambar 4 lingkaran saling berpotongan sehingga beberapa wilayah dari 16 atom terhapus secara visual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir besar irisan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menentukan batas bawah, batas atas, serta taksiran masuk akal untuk irisan yang tidak terukur secara langsung menggunakan Fréchet dan Bonferroni.</p>
  <details>
  <summary><h3>A. Kapan irisan tidak diketahui secara pasti dan mengapa berbahaya menebaknya</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan situasi nyata di mana hanya marginal yang tersedia sehingga nilai irisan berupa rentang ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahaya menebak satu nilai tunggal bagi irisan ketika hanya peluang marginal yang diketahui [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Risiko ganda (two risks) yang mungkin saling berkorelasi positif; contoh kegagalan simultan pada keuangan dan server; batas ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian ketergantungan (dependence uncertainty) terjadi ketika marginal $P(A_1), ..., P(A_n)$ diketahui penuh tetapi struktur irisan bersama tidak ditentukan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 2 risiko: $P(A \cup B) \in [\max(P(A),P(B)), \min(1, P(A)+P(B))]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua mesin masing-masing punya peluang macet 10%, peluang minimal satu macet dapat serendah $10\%$ (bila selalu macet bersamaan) hingga setinggi $20\%$ (bila saling lepas), bukan pasti $19\%$ (asumsi independen). Latihan: hitung rentang $P(A \cap B)$ untuk kedua mesin tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan struktur ketergantungan kontinu menggunakan *copula* dibahas di rumpun statistika lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Fréchet Bab 2 dengan pemodelan risiko praktis.</p>
  <h4>Kesalahan umum</h4><p>Selalu mengisi celah ketidakpastian dengan asumsi independensi $P(A)P(B)$ tanpa memperingatkan batas terburuk.</p>
  </details>
  <details>
  <summary><h3>B. Batas Bonferroni tingkat pertama dan kedua untuk gabungan dan irisan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rentang ketat bagi peluang irisan penuh $\bigcap A_i$ memakai hukum De Morgan dan ketimpangan Boole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan batas bawah Bonferroni $P(\bigcap A_i) \ge 1 - \sum P(A_i^c)$ untuk $n$ peristiwa [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Transformasi $P(\bigcap A_i) = 1 - P(\bigcup A_i^c)$; penerapan Boole $P(\bigcup A_i^c) \le \sum P(A_i^c)$; penulisan ringkas $\sum P(A_i) - (n-1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah irisan Bonferroni (Bonferroni intersection bound) menjamin nilai minimum peluang semua peristiwa terjadi bersamaan tanpa informasi independensi [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\max\left(0, \sum_{i=1}^n P(A_i) - (n - 1)\right) \le P\left(\bigcap_{i=1}^n A_i\right) \le \min_{1 \le i \le n} P(A_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Empat syarat mutu produk masing-masing terpenuhi dengan peluang $95\%$. Maka tanpa asumsi apa pun, peluang produk memenuhi keempat syarat sekaligus minimal $4(0{,}95) - 3 = 0{,}80$ (80%) dan maksimal $95\%$. Bandingkan dengan kasus independen $(0{,}95)^4 \approx 81{,}45\%$. Latihan: hitung batas bawah irisan untuk 5 peristiwa berpeluang masing-masing $0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Jika $\sum P(A_i) \le n-1$, batas bawah Bonferroni menjadi 0 (tidak informatif).</p>
  <h4>Keterkaitan</h4><p>Menerapkan ketimpangan Boole Bab 4 Subbab C pada versi irisan.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(\cap A_i) \ge \prod P(A_i)$ sebagai batas umum, padahal jika peristiwa berkorelasi negatif irisan bisa bernilai 0.</p>
  </details>
  <details>
  <summary><h3>C. Pembandingan batas bawah, nilai independen, dan batas atas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel skenario tiga titik (pesimis, independen, optimis) untuk mendukung pengambilan keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan korelasi positif versus negatif terhadap posisi $P(A \cap B)$ relatif terhadap $P(A)P(B)$ [S1].</p>
  <h4>Poin bahasan</h4><p>Posisi nilai independen di tengah interval Fréchet; kasus korelasi positif (irisan mendekati $\min$); kasus korelasi negatif (irisan mendekati batas bawah).</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario tiga titik melaporkan batas bawah Fréchet (ketergantungan negatif maksimum), nilai acuan independen, dan batas atas Fréchet (ketergantungan positif maksimum) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek hubungan: $P(A \cap B) > P(A)P(B)$ menandakan ketergantungan positif; $< P(A)P(B)$ menandakan ketergantungan negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $P(A)=0{,}60$ dan $P(B)=0{,}50$: batas bawah $=0{,}10$ (negatif ekstrem), acuan independen $=0{,}30$, batas atas $=0{,}50$ (positif ekstrem). Latihan: tentukan posisi $P(A \cap B) = 0{,}25$ dan tafsirkan arah hubungannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung signifikansi statistik dari perbedaan $P(A \cap B)$ terhadap $P(A)P(B)$.</p>
  <h4>Keterkaitan</h4><p>Memperdalam kewaspadaan Bab 12 Subbab C dengan alat tabel keputusan.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas bawah dan atas pasti simetris di kiri-kanan nilai independen.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir irisan dengan pemotongan deret PIE pada peristiwa langka</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan aproksimasi $S_1 - S_2$ untuk mengapit peluang gabungan ketika $P(A_i)$ kecil dan irisan bertiga sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai seberapa ketat apitan $[S_1 - S_2, S_1]$ berdasarkan ukuran $S_2$ dan $S_3$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Lebar interval apitan sama dengan $S_2$; aturan praktis bila $S_2 < 0{,}01$; penambahan suku $S_3$ untuk mempersempit lebar menjadi $S_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar ketidakpastian pemotongan tingkat ke-$m$ pada deret PIE tidak melebihi besar suku simetris berikutnya $S_{m+1}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $S_1, S_2$ diketahui: $S_1 - S_2 \le P(\cup A_i) \le S_1$ dengan lebar interval $S_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga cacat langka pada jalur produksi memiliki $S_1 = 0{,}060$ dan $S_2 = 0{,}0012$. Maka $P(\text{minimal 1 cacat})$ terjepit ketat di $[0{,}0588, 0{,}0600]$ tanpa perlu mengetahui $S_3$. Latihan: hitung lebar interval untuk $n=4$ kejadian independen masing-masing berpeluang $0{,}01$.</p>
  <h4>Batas Cakupan</h4><p>Untuk kejadian yang sering terjadi ($p > 0{,}3$), pemotongan tingkat dua menjadi terlalu lebar.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali ketimpangan Bonferroni Bab 4 dengan pengambilan keputusan praktis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aproksimasi $S_1 - S_2$ tetap akurat untuk peristiwa berpeluang besar $p=0{,}5$.</p>
  </details>
  <details>
  <summary><h3>E. Uji kelayakan batas pada tiga peristiwa dengan marginal tetap</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah sebuah dugaan nilai $P(A \cap B \cap C)$ berada di dalam batas yang diperbolehkan oleh $S_1$ dan $S_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit kewajaran terhadap estimasi irisan tiga peristiwa memakai tiga batas atom [S1].</p>
  <h4>Poin bahasan</h4><p>Batas bawah dari nonnegativitas atom $A \cap B^c \cap C^c$; batas atas dari $\min(P(A\cap B), P(A\cap C), P(B\cap C))$; penolakan estimasi mustahil.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi irisan valid apabila seluruh wilayah atom dalam diagram Venn tetap bernilai $\ge 0$ ketika nilai estimasi disubstitusikan [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cap B \cap C) \le \min(P(A\cap B), P(A\cap C), P(B\cap C))$ dan $\ge \max(0, P(A\cap B)+P(A\cap C)-P(A), ...)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $P(A)=0{,}5, P(B)=0{,}5, P(C)=0{,}5$ dan semua irisan pasangan $=0{,}3$: batas bawah dari $A \cap B^c \cap C^c$ adalah $0{,}3+0{,}3-0{,}5 = 0{,}1$; batas atas adalah $\min(0{,}3,0{,}3,0{,}3)=0{,}3$. Jadi $S_3 \in [0{,}1, 0{,}3]$. Latihan: periksa apakah $S_3 = 0{,}05$ lolos uji batas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman linear simplex untuk $n \ge 4$ peristiwa.</p>
  <h4>Keterkaitan</h4><p>Menyambung latihan Bab 14 Subbab E ke konteks penaksiran umum.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji $S_3 \le \min(P(A \cap B), ...)$ tanpa memeriksa batas bawah dari atom tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Inklusi-eksklusi dan tabel kontingensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan rumus inklusi-eksklusi dengan pembacaan tabel kontingensi dua arah ($2 \times 2$ dan $r \times c$) untuk analisis data kategorik.</p>
  <details>
  <summary><h3>A. Membaca irisan dan gabungan langsung dari tabel kontingensi 2x2</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi tabel frekuensi silang menjadi peluang bersama, peluang marginal, dan peluang gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P(A \cup B)$ dari tabel $2 \times 2$ lewat dua cara: PIE dan penjumlahan sel [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi sel $n_{11}$ (irisan), marginal baris $R_1$, marginal kolom $C_1$, dan total $N$; verifikasi $R_1+C_1-n_{11} = n_{11}+n_{10}+n_{01}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel kontingensi $2 \times 2$ adalah matriks frekuensi silang antara dua peristiwa biner ($A$ vs $A^c$ dan $B$ vs $B^c$) yang menampilkan seluruh 4 atom secara eksplisit [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cup B) = \frac{R_1 + C_1 - n_{11}}{N} = \frac{n_{11} + n_{10} + n_{01}}{N} = 1 - \frac{n_{00}}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 100 sampel: $n_{11}=25$ ($A \cap B$), $n_{10}=15$ ($A \cap B^c$), $n_{01}=20$ ($A^c \cap B$), $n_{00}=40$ ($A^c \cap B^c$). Maka $R_1=40$, $C_1=45$. Cek PIE: $(40+45-25)/100 = 60/100 = 0{,}60$; cek komplemen: $1 - 40/100 = 0{,}60$. Latihan: hitung $P(A \triangle B)$ dan $P(A \mid B)$ dari tabel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji signifikansi Fisher exact atau chi-kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan format tabel dari Bab 11 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membagi $n_{11}$ dengan marginal baris $R_1$ ketika yang ditanya adalah peluang bersama $P(A \cap B)$ bukan peluang bersyarat.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung gabungan kategori pada tabel r x c</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan PIE untuk kejadian berbentuk gabungan satu baris dan satu kolom pada tabel berukuran lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $P(R_i \cup C_j)$ pada tabel kontingensi $r \times c$ tanpa menjumlahkan sel perpotongan dua kali [S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi total baris $R_i$, total kolom $C_j$, dan sel perpotongan $n_{ij}$; perluasan ke gabungan dua baris dan dua kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada tabel $r \times c$, gabungan baris ke-$i$ dan kolom ke-$j$ mencakup seluruh sel di baris $i$ dan kolom $j$ dengan sel $(i, j)$ sebagai irisan tunggalnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(R_i \cup C_j) = \frac{R_i + C_j - n_{ij}}{N}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam tabel $3 \times 4$ berisi 200 pegawai (baris: Divisi; kolom: Pendidikan), jika Divisi A berisi 60 orang, S2 berisi 50 orang, dan pegawai Divisi A berpendidikan S2 ada 18 orang, maka $P(\text{Divisi A atau S2}) = \frac{60+50-18}{200} = \frac{92}{200} = 0{,}46$. Latihan: hitung $P(\text{Divisi A atau Divisi B atau S2})$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan log-linear untuk tabel multi-dimensi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung rumus PIE dua peristiwa pada tabel data nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gabungan dua baris $R_1 \cup R_2$ dan mengurangkan irisan padahal baris berbeda saling lepas ($R_1 \cap R_2 = \emptyset$).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa independensi dan arah deviasi dari tabel 2x2</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan frekuensi observasi $n_{11}$ dengan frekuensi harapan independensi $\frac{R_1 C_1}{N}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi apakah dua faktor dalam tabel kontingensi saling bebas, berkorelasi positif, atau berkorelasi negatif [S1].</p>
  <h4>Poin bahasan</h4><p>Hitung $E_{11} = R_1 C_1 / N$; bandingkan $n_{11} - E_{11}$; kaitannya dengan selisih $P(A \cup B)$ aktual vs independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi independensi pada tabel $2 \times 2$ adalah selisih $\Delta = n_{11} - \frac{R_1 C_1}{N}$ yang bernilai sama (dengan tanda berganti) pada keempat sel dalam [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(A \cap B) - P(A)P(B) = \frac{n_{11}n_{00} - n_{10}n_{01}}{N^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh sebelumnya ($n_{11}=25, R_1=40, C_1=45, N=100$): nilai harapan independen $E_{11} = \frac{40 \times 45}{100} = 18$. Karena $25 > 18$, terjadi asosiasi positif sebesar $+7$ kasus, sehingga $P(A \cup B) = 0{,}60$ lebih kecil dari nilai independen $0{,}67$. Latihan: periksa apakah tabel $(20, 20; 30, 30)$ tepat independen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas nilai-p atau derajat kebebasan uji chi-kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan deviasi independensi Bab 12 dan Bab 16 ke bukti numerik tabel.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan hubungan kausal (sebab-akibat) hanya dari fakta $n_{11} > E_{11}$.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi tabel 2x2 lengkap dari data parsial</h3></summary>
  <p><strong>Catatan:</strong> Mengisi seluruh 4 sel dalam tabel $2 \times 2$ hanya dari nilai marginal baris, marginal kolom, dan satu nilai gabungan atau irisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi seluruh sel tabel $2 \times 2$ dari minimal 4 informasi independen [S2].</p>
  <h4>Poin bahasan</h4><p>Pengisian $n_{11}$, lalu $n_{10} = R_1 - n_{11}$, $n_{01} = C_1 - n_{11}$, dan $n_{00} = N - (n_{11}+n_{10}+n_{01})$; cek nonnegativitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel $2 \times 2$ memiliki 4 sel dalam yang ditentukan unik oleh $N$, $R_1$, $C_1$, dan satu parameter gabungan/irisan (seperti $n_{11}$ atau $n_{00}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$n_{10} = R_1 - n_{11}$, $n_{01} = C_1 - n_{11}$, $n_{00} = N - R_1 - C_1 + n_{11}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $N=150$, $R_1=90$, $C_1=80$, dan $n_{00}=30$: maka $n_{11} = 30 - (150 - 90 - 80) = 50$, $n_{10} = 40$, $n_{01} = 30$. Cek jumlah: $50+40+30+30=150$. Latihan: ulangi bila diketahui $n_{10} = 25$ dengan $N, R_1, C_1$ tetap sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi tabel $3 \times 3$ yang memiliki derajat kebebasan lebih besar.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aljabar PIE dengan literasi tabel laporan penelitian.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa seluruh empat sel hasil pengurangan wajib bernilai $\ge 0$.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari paradoks agregasi saat menggabungkan dua tabel kontingensi</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peringatan singkat bahwa peluang gabungan pada dua subpopulasi tidak boleh dirata-ratakan tanpa bobot ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan frekuensi mentah terlebih dahulu (bukan merata-ratakan persen) saat menggabungkan dua tabel [S1].</p>
  <h4>Poin bahasan</h4><p>Menggabungkan sel-sel $(n_{11}^{(1)} + n_{11}^{(2)})$; bahaya rata-rata sederhana persentase ketika $N_1 \ne N_2$; penyinggungan paradoks Simpson.</p>
  <h4>Definisi &amp; notasi</h4><p>Agregasi tabel yang sah dilakukan pada level hitungan frekuensi mentah sebelum menghitung ulang rasio peluang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{\text{gabungan}}(A \cup B) = \frac{N_1 P_1(A \cup B) + N_2 P_2(A \cup B)}{N_1 + N_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelompok 1 ($N=20$) memiliki $P(A \cup B) = 0{,}80$ (16 orang); Kelompok 2 ($N=80$) memiliki $P(A \cup B) = 0{,}30$ (24 orang). Peluang gabungan sebenarnya adalah $\frac{16+24}{100} = 0{,}40$, bukan rata-rata sederhana $0{,}55$. Latihan: jelaskan mengapa perbedaan bobot menyebabkan selisih $0{,}15$.</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam paradoks Simpson dibahas pada rumpun peluang bersyarat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum memasuki kajian kasus akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata aritmetika dari persentase dua cabang atau dua kelas berbeda ukuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus peluang minimal satu kerusakan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyajikan satu kajian kasus teknis terpadu mengenai peluang minimal satu kerusakan pada sistem multi-komponen, membandingkan asumsi independen, PIE bertumpuk, Bonferroni, serta audit hasil akhir.</p>
  <details>
  <summary><h3>A. Deskripsi sistem tiga mode kerusakan dan data observasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga jenis cacat/kerusakan ($D_1, D_2, D_3$) pada satu batch produk atau sistem mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan ruang sampel, ketiga peristiwa kerusakan, dan peristiwa gagal sistem ($D_1 \cup D_2 \cup D_3$) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Mode kerusakan: cacat mekanis ($D_1$), cacat kelistrikan ($D_2$), cacat perangkat lunak ($D_3$); data 500 unit observasi; definisi unit layak pakai ($D_1^c \cap D_2^c \cap D_3^c$).</p>
  <h4>Definisi &amp; notasi</h4><p>Unit gagal sistem didefinisikan sebagai unit yang mengalami paling sedikit satu mode kerusakan ($F = D_1 \cup D_2 \cup D_3$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(F) = P(D_1 \cup D_2 \cup D_3) = S_1 - S_2 + S_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 500 unit diperiksa: $|D_1|=40$, $|D_2|=30$, $|D_3|=25$, $|D_1 \cap D_2|=12$, $|D_1 \cap D_3|=10$, $|D_2 \cap D_3|=8$, dan $|D_1 \cap D_2 \cap D_3|=5$. Maka $S_1 = 95/500 = 0{,}190$; $S_2 = 30/500 = 0{,}060$; $S_3 = 5/500 = 0{,}010$. Latihan: susun daftar 8 atom jumlah unit dari data 500 unit tersebut.</p>
  <h4>Batas Cakupan</h4><p>Data 500 unit ini merupakan model ilustratif untuk melatih analisis PIE, bukan data pabrikan tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh konsep dari Bab 1, Bab 3, Bab 6, dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $40 + 30 + 25 = 95$ unit rusak (19%) tanpa mengoreksi unit yang mengalami cacat ganda.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan eksak peluang gagal sistem dan profil cacat ganda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang tepat 0, 1, 2, dan 3 kerusakan secara lengkap menggunakan rumus PIE dan Jordan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan jumlah unit rusak total dari distribusi jumlah kerusakan per unit [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Unit rusak total $|F| = 95 - 30 + 5 = 70$ (14%); unit tepat 1 cacat $= 95 - 60 + 15 = 50$; tepat 2 cacat $= 30 - 15 = 15$; tepat 3 cacat $= 5$; lolos $= 430$.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil kerusakan menggambarkan beban cacat per unit agar tim teknik tahu apakah kerusakan bersifat terisolasi atau sistemik (terkumpul pada unit yang sama) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(F) = \frac{70}{500} = 0{,}140$; $P(E_0) = \frac{430}{500} = 0{,}860$.</p>
  <h4>Contoh &amp; latihan</h4><p>Distribusi lengkap: $P(E_0)=0{,}860$ (430 unit), $P(E_1)=0{,}100$ (50 unit), $P(E_2)=0{,}030$ (15 unit), $P(E_3)=0{,}010$ (5 unit). Cek total: $0{,}860+0{,}100+0{,}030+0{,}010 = 1{,}000$. Latihan: hitung peluang unit yang mengalami cacat mekanis ($D_1$) ternyata juga mengalami cacat listrik ($D_2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas analisis akar masalah fisik (root cause engineering) atau biaya garansi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Jordan Bab 4 Subbab D dalam konteks kendali mutu nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 5 unit yang memiliki ketiga cacat sekaligus tidak termasuk dalam 70 unit gagal.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan dengan asumsi saling bebas dan estimasi Boole</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besar bias jika insinyur mengabaikan korelasi antar-kerusakan atau memakai estimasi kasar $S_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tiga estimasi $P(F)$: nilai eksak PIE, model saling bebas, dan batas atas Boole [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Marginal: $p_1=0{,}08, p_2=0{,}06, p_3=0{,}05$. Model independen: $1 - (0{,}92)(0{,}94)(0{,}95) \approx 0{,}1784$. Boole: $0{,}1900$. Eksak PIE: $0{,}1400$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias model independen adalah selisih antara peluang gagal yang diprediksi model bebas dengan peluang gagal aktual akibat pengelompokan kerusakan pada unit tertentu [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih bias: $P_{\text{indep}}(F) - P_{\text{aktual}}(F) = 0{,}1784 - 0{,}1400 = +0{,}0384$ (lebih tinggi 3,84 poin persen).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ketiga kerusakan berkorelasi positif (unit yang rusak mekanis cenderung rusak listrik pula), jumlah unit gagal sebenarnya ($14\%$) jauh lebih rendah daripada prediksi model independen ($17{,}84\%$) maupun Boole ($19\%$). Latihan: bandingkan pula $P(D_1 \cap D_2)$ aktual ($0{,}024$) vs independen ($0{,}0048$, lima kali lebih kecil!).</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan 'lebih rendah dari independen' hanya berlaku untuk korelasi positif antar-cacat.</p>
  <h4>Keterkaitan</h4><p>Menyambung perbandingan Bab 16 Subbab C ke angka observasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $1 - (1-p_1)(1-p_2)(1-p_3)$ sebagai kebenaran mutlak ketika data irisan sudah tersedia.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sensitivitas perbaikan satu mode kerusakan</h3></summary>
  <p><strong>Catatan:</strong> Menilai berapa besar penurunan $P(F)$ bila tim berhasil menghapus satu mode kerusakan secara sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dampak bersih penghapusan $D_i$ (yakni pengurangan sebesar unit eksklusif $D_i$ saja) [S2].</p>
  <h4>Poin bahasan</h4><p>Menghapus $D_1$ tidak menurunkan 40 unit gagal, melainkan hanya unit $D_1$ eksklusif ($40-12-10+5 = 23$ unit!); perhitungan serupa untuk $D_2$ dan $D_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dampak bersih penghapusan mode kerusakan $D_i$ adalah jumlah unit gagal yang hanya rusak karena $D_i$ saja ($|D_i \setminus (D_j \cup D_k)|$), bukan $|D_i|$ total [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta |F|_{-D_1} = |D_1 \cap D_2^c \cap D_3^c| = |D_1| - |D_1 \cap D_2| - |D_1 \cap D_3| + |D_1 \cap D_2 \cap D_3|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Hapus $D_1$: $|F|$ turun $23$ unit (dari $70$ ke $47$, peluang $9{,}4\%$). Hapus $D_2$: turun $30-12-8+5 = 15$ unit (ke $55$, $11{,}0\%$). Hapus $D_3$: turun $25-10-8+5 = 12$ unit (ke $58$, $11{,}6\%$). Latihan: urutkan prioritas perbaikan berdasarkan dampak bersih dan bandingkan dengan urutan marginal awal.</p>
  <h4>Batas Cakupan</h4><p>Prioritas biaya nyata tetap harus mempertimbangkan biaya perbaikan per mode.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai praktis rekonstruksi atom Bab 3 dan Bab 11 bagi keputusan rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Mengira menghapus cacat $D_1$ yang berjumlah 40 unit akan mengurangi total unit gagal dari 70 menjadi 30.</p>
  </details>
  <details>
  <summary><h3>E. Audit akhir Buku 03 dan jembatan ke rumpun berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum audit validasi 5 langkah atas kajian kasus dan menyambungkan seluruh seri Rumpun 01 menuju Rumpun 02 (Peluang Bersyarat dan Teorema Bayes).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil kajian kasus secara menyeluruh serta memetakan prasyarat menuju rumpun peluang bersyarat [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Checklist audit 5 langkah (tanda berganti, atom nonnegatif, total $=1$, sanity check Bonferroni, keterlacakan rujukan [S1] sampai [S3]); transisi dari Buku 01, 02, 03.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan transisi menandakan pembaca telah menguasai fondasi ruang sampel (Buku 01), pencacahan kombinatorial (Buku 02), dan prinsip inklusi-eksklusi (Buku 03) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit final: $S_1 - S_2 \le P(F) \le S_1$ ($0{,}130 \le 0{,}140 \le 0{,}190$) dan $\sum_{m=0}^3 P(E_m) = 1{,}000$.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh angka kajian kasus lolos: batas bawah $0{,}130 \le 0{,}140 \le 0{,}190$; kedelapan atom nonnegatif ($430, 23, 15, 12, 7, 5, 3, 5$ berjumlah $500$). Dengan modal ini, pembaca siap mempelajari pembaruan peluang bersyarat $P(A \mid B)$ dan Teorema Bayes pada buku berikutnya. Latihan: cek bahwa jumlah kedelapan atom tepat $500$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci peluang bersyarat, independensi kondisional, dan teorema Bayes berada di luar cakupan Rumpun 01.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh 18 bab Buku 03 dan merampungkan seri *01. Fondasi dan Penghitungan Peluang*.</p>
  <h4>Kesalahan umum</h4><p>Melewati langkah audit nonnegativitas delapan atom sebelum memublikasikan laporan analisis kerusakan.</p>
  </details>
  <details>
  <summary><h3>F. Rangkuman daftar pustaka dan pemetaan topik ke rujukan primer</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh tema besar Buku 03 (PIE, derangement, Bonferroni, fungsi indikator, tabel kontingensi) ke ketiga rujukan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri bukti formal dan latihan tambahan Buku 03 pada tiga buku teks standar teori peluang [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Pemetaan ke Blitzstein &amp; Hwang (2019) [S1], Ross (2018) [S2], dan Grimmett &amp; Stirzaker (2020) [S3]; keselarasan notasi dan batas bukti.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan rujukan adalah panduan navigasi antar-buku teks yang memudahkan pembaca mencari pendalaman bukti tanpa kebingungan notasi [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus baru; pastikan seluruh notasi $P(A \cup B)$, $S_k$, $D_n$, dan $I_A$ konsisten di seluruh bab.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan [S1] untuk intuisi *story proof*, derangement, dan fungsi indikator; gunakan [S2] untuk pembuktian induksi PIE, contoh kartu/survei, serta peluang klasik; gunakan [S3] untuk aksioma ruang peluang, ketimpangan Bonferroni/Fréchet, dan keterkaitan lanjutan ke teori ukuran. Latihan: pilih satu teorema di Buku 03 dan telusuri notasi padanannya di salah satu buku rujukan.</p>
  <h4>Batas Cakupan</h4><p>Hanya merujuk pada tiga buku teks terverifikasi pada Daftar Pustaka.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterlacakan akademik Buku 03 secara setara dengan Buku 01 dan Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Mengutip nomor bab atau edisi buku yang tidak sesuai dengan Daftar Pustaka resmi.</p>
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
