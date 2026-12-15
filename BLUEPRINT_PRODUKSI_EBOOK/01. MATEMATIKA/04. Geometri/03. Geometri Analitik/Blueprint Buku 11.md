<h1>Persamaan Garis Lurus</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Batas Cakupan:</strong> Buku <em>Persamaan Garis Lurus</em> membahas secara sistematis persamaan aljabar garis lurus pada bidang Cartesius, meliputi bentuk eksplisit $y = mx + c$, penentuan gradien dari persamaan, penggambaran grafik garis, penyusunan persamaan dari satu atau dua titik, hubungan kesejajaran dan ketegaklurusan secara aljabar, titik potong dua garis, bentuk umum $Ax + By + C = 0$, konversi antarbentuk, jarak titik ke garis, sudut antara dua garis, pertidaksamaan linear dua variabel beserta daerah penyelesaiannya, pemodelan laju tetap, tafsir gradien kontekstual, sistem dua garis, serta kajian kasus tarif dan titik impas. Buku tetangga dalam rumpun <em>03. Geometri Analitik</em> — yaitu <strong>Buku 10</strong> (<em>Titik dan Garis pada Bidang Koordinat</em>, yang membahas dasar sumbu, kuadran, jarak dua titik, dan titik tengah), <strong>Buku 12</strong> (<em>Lingkaran pada Bidang Koordinat</em>), dan <strong>Buku 13</strong> (<em>Irisan Kerucut</em>) — dibahas pada berkas masing-masing dan tidak diulang di sini.</p>

<details>
<summary><h2>Bab 1: Bentuk Eksplisit y = mx + c</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan bahasan pada anatomi persamaan garis lurus bentuk eksplisit $y = mx + c$ sebagai jembatan antara aljabar dua peubah dan grafik garis pada bidang Cartesius, tanpa mengulang pengenalan sumbu koordinat yang telah tuntas di Buku 10.</p>
  <details>
  <summary><h3>A. Struktur persamaan eksplisit dan peubah bebas-terikat</h3></summary>
  <p><strong>Catatan:</strong> Membedah peran setiap simbol pada $y = mx + c$ serta syarat pangkat satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi peubah bebas $x$, peubah terikat $y$, koefisien kemiringan $m$, dan konstanta $c$ pada persamaan linear eksplisit.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku $y = mx + c$; ciri persamaan linear berderajat satu pada $x$ dan $y$; perbedaan bentuk eksplisit terhadap bentuk implisit dan fungsi non-linear ($y = x^2 + 1$, $xy = 4$).</p>
  <h4>Definisi &amp; notasi</h4><p>$x \in \mathbb{R}$ peubah bebas (absis); $y \in \mathbb{R}$ peubah terikat (ordinat); $m \in \mathbb{R}$ gradien; $c \in \mathbb{R}$ konstanta titik potong sumbu-$y$. Persamaan disebut linear jika derajat maksimum $x$ dan $y$ adalah $1$ dan tidak ada suku perkalian $xy$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) pastikan $y$ berdiri sendiri di ruas kiri berkoefisien $1$; (2) periksa pangkat $x$ tepat $1$ (atau $0$ bila $m=0$); (3) baca koefisien $x$ sebagai $m$ dan suku tetap sebagai $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y = -2x + 7$, peubah bebas adalah $x$, peubah terikat $y$, $m = -2$, dan $c = 7$. Untuk $x = 3$, diperoleh $y = -2(3) + 7 = 1$, sehingga titik $(3, 1)$ terletak pada garis. Latihan: Tentukan apakah $y = 4 - \frac{1}{2}x$ dan $y = \frac{3}{x} + 2$ termasuk bentuk eksplisit garis lurus, lalu sebutkan $(m, c)$ bagi yang linear. Kunci: $y = 4 - \frac{1}{2}x$ linear dengan $m = -\frac{1}{2}, c = 4$; $y = \frac{3}{x} + 2$ bukan garis lurus karena $x$ berpangkat $-1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup garis non-vertikal yang dapat dinyatakan sebagai fungsi $y$ terhadap $x$; garis vertikal $x = h$ dibahas di Bab 2.E.</p>
  <h4>Keterkaitan</h4><p>Prasyarat dari Buku 10 Bab 4 (pasangan berurutan $(x,y)$); dasar bagi Bab 1.B–1.E dan Bab 15 (model fungsi linear). Sumber: Abramson (2021), College Algebra 2e, Bab 2.2 & 4.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $y = 4 - 3x$ memiliki $m = 4$ dan $c = -3$ karena membaca urutan dari kiri ke kanan tanpa memperhatikan koefisien $x$.</p>
  </details>

  <details>
  <summary><h3>B. Peran m sebagai kemiringan pada persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nilai numerik koefisien $m$ terhadap arah naik, turun, datar, dan kecuraman garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan tanda dan besar mutlak $m$ pada $y = mx + c$ sebagai laju perubahan ordinat tiap kenaikan satu satuan absis.</p>
  <h4>Poin bahasan</h4><p>Arti $m > 0$ (naik ke kanan), $m < 0$ (turun ke kanan), dan $m = 0$ (mendatar); perbandingan kecuraman berdasarkan $|m|$; hubungan $\Delta y = m \cdot \Delta x$.</p>
  <h4>Definisi &amp; notasi</h4><p>$m = \frac{\Delta y}{\Delta x}$ menunjukkan perubahan $y$ saat $x$ bertambah $1$ satuan. Jika $|m_1| > |m_2|$, garis $1$ lebih curam daripada garis $2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tafsir: (1) ambil nilai $m$ dari $y = mx + c$; (2) tentukan arah dari tanda $m$; (3) hitung kenaikan/penurunan $y$ untuk $\Delta x = 1$ atau $\Delta x = k$; (4) bandingkan $|m|$ untuk mengurutkan kecuraman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan $y = 3x + 1$ ($m_1 = 3$) dan $y = -5x + 2$ ($m_2 = -5$). Garis pertama naik $3$ satuan tiap $\Delta x = 1$, garis kedua turun $5$ satuan tiap $\Delta x = 1$; karena $|-5| = 5 > |3|$, garis kedua lebih curam. Latihan: Pada garis $y = \frac{2}{3}x - 4$, berapa perubahan $y$ jika $x$ bertambah $6$ satuan? Kunci: $\Delta y = \frac{2}{3}(6) = 4$ (naik $4$ satuan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan rumus gradien dari dua titik sembarang (telah dibahas di Buku 10 Bab 10) maupun sudut $\tan\alpha$ (dibahas di Bab 12.A).</p>
  <h4>Keterkaitan</h4><p>Terhubung ke Bab 1.C untuk posisi vertikal garis dan Bab 2 untuk ekstraksi $m$ dari bentuk non-eksplisit. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan garis $y = -5x + 2$ lebih landai daripada $y = 3x + 1$ karena $-5 < 3$, padahal kecuraman ditentukan oleh $|m|$.</p>
  </details>

  <details>
  <summary><h3>C. Peran c sebagai titik potong sumbu-y</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstanta $c$ sebagai ordinat saat $x = 0$ dan pengaruhnya terhadap pergeseran vertikal garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan koordinat titik potong sumbu-$y$ yaitu $(0, c)$ serta menganalisis pergeseran grafik akibat perubahan nilai $c$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $x = 0$ menghasilkan $y = c$; koordinat titik potong sumbu-$y$ adalah $(0, c)$; efek perubahan $c$ dengan $m$ tetap berupa translasi vertikal sejajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik potong sumbu-$y$: substitusi $x = 0 \Rightarrow y = m(0) + c = c$, ditulis $(0, c)$. Jika $c = 0$, garis $y = mx$ melalui titik asal $(0, 0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan: (1) pastikan persamaan berwujud $y = mx + c$; (2) tetapkan $x = 0$; (3) baca nilai $y = c$ dan tuliskan dalam pasangan koordinat $(0, c)$, bukan sekadar skalar $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis $y = 2x - 5$ memotong sumbu-$y$ di $(0, -5)$. Jika $c$ diubah menjadi $+3$ menjadi $y = 2x + 3$, seluruh titik garis bergeser $3 - (-5) = 8$ satuan ke atas secara sejajar. Latihan: Tentukan titik potong sumbu-$y$ dari $y = -\frac{3}{4}x$ dan $y = 0,5x + 6$, lalu hitung jarak vertikal antara keduanya saat $x = 0$. Kunci: $(0, 0)$ dan $(0, 6)$; jarak vertikalnya $6$ satuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas titik potong sumbu-$x$ secara khusus (dibahas di Bab 3.B dan Bab 9.C).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1.B sehingga pasangan $(m, c)$ menentukan garis secara tunggal; mendasari Bab 3.C. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Menulis titik potong sumbu-$y$ sebagai $(c, 0)$ alih-alih $(0, c)$, atau lupa menyertakan tanda negatif pada $c$.</p>
  </details>

  <details>
  <summary><h3>D. Membaca parameter m dan c dari persamaan tak baku</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian membaca $m$ dan $c$ ketika suku $mx$ dan $c$ ditukar urutan, bernilai pecahan, atau tersamar koefisien $1$ dan $-1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak $m$ dan $c$ secara tepat dari persamaan seperti $y = c + mx$, $y = x$, $y = -x + 4$, dan $y = \frac{2x - 6}{3}$.</p>
  <h4>Poin bahasan</h4><p>Sifat komutatif penjumlahan $y = c + mx = mx + c$; koefisien implisit $1$ dan $-1$; pemecahan pecahan tunggal $\frac{px + q}{r} = \frac{p}{r}x + \frac{q}{r}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk $\frac{px + q}{r}$ diubah menjadi $y = \left(\frac{p}{r}\right)x + \left(\frac{q}{r}\right)$ dengan $r \neq 0$, sehingga $m = \frac{p}{r}$ dan $c = \frac{q}{r}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pisahkan pecahan tunggal menjadi dua suku; (2) susun ulang agar suku bervariabel $x$ di depan; (3) identifikasi koefisien eksplisit $1$ atau $-1$ bila angka tidak tertulis; (4) catat $m$ dan $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y = \frac{6 - 4x}{2}$, pisahkan suku menjadi $y = \frac{6}{2} - \frac{4}{2}x = -2x + 3$, sehingga $m = -2$ dan $c = 3$. Untuk $y = -x$, $m = -1$ dan $c = 0$. Latihan: Tentukan $m$ dan $c$ dari $y = 7 - x$ dan $y = \frac{5x + 10}{5}$. Kunci: berturut-turut $(m=-1, c=7)$ dan $(m=1, c=2)$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada persamaan yang ruas kirinya sudah berbentuk $y = \dots$; persamaan implisit $ax + by = d$ dibahas pada Bab 2.B dan Bab 10.A.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 1.A–1.C sebelum memasuki konversi aljabar pada Bab 2. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Membagi hanya satu suku pada pembilang saat memecah $\frac{6 - 4x}{2}$, misalnya keliru menulis $3 - 4x$.</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan persamaan y = mx + c dari informasi grafik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah representasi visual garis pada bidang koordinat menjadi persamaan aljabar $y = mx + c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca titik potong sumbu-$y$ dan satu titik kisi lain pada grafik garis untuk menuliskan persamaan $y = mx + c$ yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pembacaan koordinat titik kisi (*lattice points*) pada grafik; penentuan $c$ langsung dari perpotongan sumbu-$y$; penghitungan $m = \frac{y_2 - c}{x_2 - 0}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika grafik memotong sumbu-$y$ di $(0, c)$ dan melewati titik $(x_2, y_2)$ dengan $x_2 \neq 0$, maka $m = \frac{y_2 - c}{x_2}$ dan persamaan garisnya $y = mx + c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) baca koordinat potong sumbu-$y$, misal $(0, c)$; (2) pilih satu titik kisi lain $(x_2, y_2)$ yang tepat berada pada perpotongan grid; (3) hitung $m = \frac{y_2 - c}{x_2}$; (4) tulis $y = mx + c$ dan uji dengan titik ketiga pada grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah grafik memotong sumbu-$y$ di $(0, -2)$ dan melewati $(4, 6)$. Diperoleh $c = -2$ dan $m = \frac{6 - (-2)}{4} = \frac{8}{4} = 2$, sehingga persamaannya $y = 2x - 2$. Uji untuk $x = 1$: $y = 0$, cocok dengan titik $(1, 0)$ pada grafik. Latihan: Grafik memotong sumbu-$y$ di $(0, 5)$ dan melalui $(3, -1)$. Tentukan persamaannya. Kunci: $m = \frac{-1 - 5}{3} = -2$, persamaan $y = -2x + 5$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk grafik yang titik potong sumbu-$y$-nya terbaca bulat/jelas; kasus dua titik sembarang tanpa intersep sumbu-$y$ yang jelas dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembacaan grafik (Buku 10) dengan penulisan persamaan aljabar di Bab 3 dan Bab 4. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Salah membaca arah $\frac{\Delta x}{\Delta y}$ (terbalik antara perubahan mendatar dan tegak) saat menghitung gradien dari grafik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Menentukan Gradien dari Berbagai Bentuk Persamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan mengekstrak gradien langsung dari berbagai wujud persamaan aljabar garis lurus, termasuk kasus batas garis mendatar dan tegak.</p>
  <details>
  <summary><h3>A. Gradien dari bentuk y = mx + c dan variasi sukunya</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan pembacaan gradien pada bentuk eksplisit yang mengandung bilangan desimal, pecahan, atau konstanta akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan gradien $m$ secara instan dari persamaan eksplisit meskipun memuat koefisien pecahan, desimal, atau tanda kurung belum dijabarkan.</p>
  <h4>Poin bahasan</h4><p>Bentuk $y = mx + c$ dan $y = m(x - a) + b$; koefisien $m$ sebagai faktor pengali tunggal terhadap $x$ setelah penjabaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $y = m(x - a) + b = mx + (b - ma)$, gradien tetap $m$ tanpa harus menuliskan ulang seluruh suku konstanta jika hanya $m$ yang ditanyakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan koefisien $y$ di ruas kiri tepat $+1$; (2) identifikasi koefisien yang mengalikan $x$ (termasuk tanda dan penyebutnya); (3) nyatakan dalam pecahan paling sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis $y = -\frac{3}{4}(x - 8) + 2$ memiliki gradien $m = -\frac{3}{4}$ karena penjabaran suku $x$ adalah $-\frac{3}{4}x$. Latihan: Tentukan gradien garis $y = 0,25x - 9$ dan $y = \frac{2}{5}(5x + 15) - 1$. Kunci: $m_1 = \frac{1}{4}$ dan $m_2 = 2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas garis yang belum memisahkan variabel $y$ ke satu ruas (dibahas pada Bab 2.B).</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 1.D sebagai prasyarat bagi Bab 2.B dan Bab 4. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor di depan tanda kurung dengan koefisien $x$ di dalam kurung, seperti mengira $y = \frac{2}{5}(5x+15)$ bergradien $\frac{2}{5}$.</p>
  </details>

  <details>
  <summary><h3>B. Gradien dari bentuk ax + by = c dan Ax + By + C = 0</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus cepat gradien $m = -\frac{A}{B}$ dari bentuk implisit dengan syarat $B \neq 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan gradien persamaan implisit $ax + by = c$ maupun $Ax + By + C = 0$ secara tepat baik lewat isolasi $y$ maupun rumus $-\frac{A}{B}$.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku $Ax + By + C = 0$ dan $ax + by = c$; syarat mutlak $B \neq 0$; penurunan $By = -Ax - C \Rightarrow y = -\frac{A}{B}x - \frac{C}{B}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $Ax + By + C = 0$ dengan $B \neq 0$, berlaku $m = -\frac{A}{B}$. Untuk $ax + by = c$ ($b \neq 0$), berlaku $m = -\frac{a}{b}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $x$ dan $y$ berada pada **ruas yang sama**; (2) catat koefisien $x$ sebagai $A$ dan koefisien $y$ sebagai $B$ beserta tandanya; (3) periksa $B \neq 0$; (4) hitung $m = -\frac{A}{B}$ dan sederhanakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $6x - 3y + 12 = 0$, $x$ dan $y$ di ruas kiri dengan $A = 6, B = -3$, sehingga $m = -\frac{6}{-3} = 2$. Verifikasi lewat isolasi: $-3y = -6x - 12 \Rightarrow y = 2x + 4$ ($m = 2$). Latihan: Tentukan gradien $4x + 5y = 20$ dan $3y - 9x = 6$. Kunci: $m_1 = -\frac{4}{5}$ dan $m_2 = 3$ (perhatikan $A = -9, B = 3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi penuh beserta titik potong sumbu-$y$ (dibahas detail di Bab 10.A).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar uji kesejajaran dan ketegaklurusan bentuk umum pada Bab 6.B dan Bab 7.B. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai $-\frac{A}{B}$ ketika $x$ dan $y$ berada di ruas yang berseberangan (misal $3y = 6x + 5$ lalu keliru menulis $m = -\frac{6}{3} = -2$).</p>
  </details>

  <details>
  <summary><h3>C. Tafsir tanda gradien positif dan negatif pada persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan antara tanda koefisien $A$ dan $B$ pada bentuk umum terhadap arah naik atau turunnya garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi arah kemiringan garis dari tanda $A$ dan $B$ pada $Ax + By + C = 0$ tanpa perlu menggambar grafik.</p>
  <h4>Poin bahasan</h4><p>Aturan tanda pada $m = -\frac{A}{B}$: jika $A$ dan $B$ bertanda sama ($AB > 0$), maka $m < 0$ (garis turun); jika $A$ dan $B$ berlawanan tanda ($AB < 0$), maka $m > 0$ (garis naik).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A \cdot B > 0 \Rightarrow m = -\frac{A}{B} < 0$; jika $A \cdot B < 0 \Rightarrow m = -\frac{A}{B} > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: (1) bawa $x$ dan $y$ ke ruas yang sama; (2) kalikan tanda $A$ dan $B$; (3) simpulkan arah garis naik ($AB < 0$) atau turun ($AB > 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis $3x + 7y - 21 = 0$ memiliki $A = 3 > 0$ dan $B = 7 > 0$ (tanda sama), sehingga $m = -\frac{3}{7} < 0$ (garis turun ke kanan). Sebaliknya, $2x - 5y + 10 = 0$ memiliki $A = 2, B = -5$ (berlawanan tanda), sehingga $m = \frac{2}{5} > 0$ (garis naik). Latihan: Tanpa mengisolasi $y$, tentukan apakah $-4x - 9y = 18$ naik atau turun. Kunci: $A = -4, B = -9$ bertanda sama ($AB = 36 > 0$), maka $m = -\frac{4}{9} < 0$ (turun).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk garis miring ($A \neq 0$ dan $B \neq 0$); kasus $A=0$ atau $B=0$ di Bab 2.D–2.E.</p>
  <h4>Keterkaitan</h4><p>Membantu pemeriksaan kewajaran grafik pada Bab 3 dan penentuan arah daerah pertidaksamaan di Bab 14. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Mengira $3x + 7y = 21$ bergradien positif hanya karena kedua koefisiennya positif.</p>
  </details>

  <details>
  <summary><h3>D. Garis mendatar bergradien nol (y = k)</h3></summary>
  <p><strong>Catatan:</strong> Membahas persamaan garis mendatar $y = k$ sebagai kasus $A = 0$ pada bentuk umum dan $m = 0$ pada bentuk eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali persamaan garis horizontal $y = k$, membuktikan gradiennya nol, serta membedakannya dari sumbu-$x$.</p>
  <h4>Poin bahasan</h4><p>Bentuk $y = k$ (ekuivalen $0x + y - k = 0$); garis sejajar sumbu-$x$; $y = 0$ adalah persamaan sumbu-$x$; setiap titik pada garis memiliki ordinat konstan $k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap dua titik berbeda $(x_1, k)$ dan $(x_2, k)$ dengan $x_1 \neq x_2$, $m = \frac{k - k}{x_2 - x_1} = \frac{0}{x_2 - x_1} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi: (1) periksa apakah variabel $x$ hilang dari persamaan ($A = 0$); (2) isolasi $y$ menjadi $y = k$; (3) tetapkan $m = 0$ dan gambar sejajar sumbu-$x$ berjarak $|k|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan $3y + 12 = 0$ disederhanakan menjadi $y = -4$. Garis ini sejajar sumbu-$x$, memotong sumbu-$y$ di $(0, -4)$, dan memiliki gradien $m = 0$. Latihan: Tentukan gradien dan titik potong sumbu-$y$ dari $5y - 15 = 0$. Kunci: $y = 3$, $m = 0$, memotong sumbu-$y$ di $(0, 3)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas posisi tegak lurus terhadap garis vertikal $x = h$ secara mendalam (dibahas di Bab 7.D).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan Bab 2.E dan menjadi kasus tepi pada Bab 3.D, Bab 4.E, serta Bab 11.C. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar persamaan $y = k$ sebagai garis tegak karena mengaitkan huruf $y$ dengan sumbu-$y$ yang vertikal.</p>
  </details>

  <details>
  <summary><h3>E. Garis tegak bergradien tak terdefinisi (x = h)</h3></summary>
  <p><strong>Catatan:</strong> Membahas persamaan garis vertikal $x = h$ sebagai kasus $B = 0$ yang tidak dapat ditulis dalam bentuk $y = mx + c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa gradien garis vertikal $x = h$ tidak terdefinisi dan mengapa garis ini bukan fungsi $y(x)$.</p>
  <h4>Poin bahasan</h4><p>Bentuk $x = h$ (ekuivalen $x + 0y - h = 0$); garis sejajar sumbu-$y$; $x = 0$ adalah persamaan sumbu-$y$; pembagian dengan nol $\Delta x = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua titik $(h, y_1)$ dan $(h, y_2)$ dengan $y_1 \neq y_2$, $\Delta x = h - h = 0$, sehingga $m = \frac{y_2 - y_1}{0}$ **tak terdefinisi** (bukan $0$ dan bukan $\infty$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi: (1) periksa apakah variabel $y$ hilang ($B = 0$); (2) isolasi $x$ menjadi $x = h$; (3) nyatakan gradien tak terdefinisi dan garis tegak sejajar sumbu-$y$ memotong sumbu-$x$ di $(h, 0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan $2x - 10 = 0$ menjadi $x = 5$. Melalui $(5, 0)$ dan $(5, 3)$, $\Delta x = 0$, maka gradiennya tak terdefinisi. Garis tidak memotong sumbu-$y$ kecuali jika $h = 0$. Latihan: Apakah garis $4x + 12 = 0$ memiliki bentuk $y = mx + c$? Jelaskan. Kunci: Tidak, karena disederhanakan menjadi $x = -3$ yang bergradien tak terdefinisi.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup garis tegak pada bidang 2D; batas penggunaannya pada rumus sudut dua garis dibahas di Bab 12.D.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menjadi peringatan kasus tepi untuk Bab 4, 6, 7, dan 10. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan gradien tak terdefinisi dengan gradien nol ($m = 0$) atau tetap memaksakan rumus $m = -\frac{A}{B}$ saat $B = 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menggambar Grafik Garis dari Persamaannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan tiga teknik sistematis untuk menggambar grafik garis lurus dari persamaan aljabarnya beserta pemeriksaan titik uji.</p>
  <details>
  <summary><h3>A. Metode tabel pasangan nilai (x, y)</h3></summary>
  <p><strong>Catatan:</strong> Menggambar garis dengan menyusun tabel substitusi nilai $x$ pilihan dan memplot pasangan titiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih nilai $x$ yang strategis (terutama kelipatan penyebut gradien) untuk menghasilkan titik koordinat bulat dan menggambar garis lurusnya.</p>
  <h4>Poin bahasan</h4><p>Tabel nilai $(x, y)$; himpunan penyelesaian persamaan linear sebagai titik-titik segaris (*kolinear*); pemilihan domain diskret yang memudahkan plot.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y = \frac{p}{q}x + c$ dengan $\gcd(p, q) = 1$, pilih $x \in \{-q, 0, q, 2q\}$ agar nilai $y$ berupa bilangan bulat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ubah ke $y = mx + c$; (2) pilih minimal $3$ nilai $x$ kelipatan penyebut $m$ (gunakan titik ke-3 sebagai kontrol kesalahan hitung); (3) hitung $y$; (4) plot titik dan tarik garis lurus menembus tepi bidang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gambar $y = \frac{2}{3}x - 1$. Pilih $x = -3, 0, 3$: untuk $x = -3 \Rightarrow y = -3$; untuk $x = 0 \Rightarrow y = -1$; untuk $x = 3 \Rightarrow y = 1$. Ketiga titik $(-3, -3)$, $(0, -1)$, dan $(3, 1)$ segaris lurus. Latihan: Buat tabel $3$ titik berkoordinat bulat untuk $y = -\frac{3}{4}x + 2$. Kunci: $( -4, 5)$, $(0, 2)$, $(4, -1)$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengaitan titik koordinat ke persamaan; tidak mengulang cara menamai kuadran dari Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode dasar yang paling aman sebelum memakai cara cepat di Bab 3.B dan Bab 3.C. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil $2$ titik lalu langsung menarik garis sehingga kesalahan hitung satu titik tidak terdeteksi, atau berhenti menggambar hanya di antara kedua titik (membuat ruas garis alih-alih garis penuh).</p>
  </details>

  <details>
  <summary><h3>B. Metode dua titik potong sumbu (x-intercept dan y-intercept)</h3></summary>
  <p><strong>Catatan:</strong> Menggambar garis dengan cepat melalui perpotongan garis terhadap sumbu-$x$ dan sumbu-$y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari $(a, 0)$ dan $(0, b)$ dari persamaan garis lalu memplot garisnya, serta mengenali kapan metode ini gagal.</p>
  <h4>Poin bahasan</h4><p>Titik potong sumbu-$x$ ($y = 0 \Rightarrow x = a$); titik potong sumbu-$y$ ($x = 0 \Rightarrow y = b$); kasus degenerasi saat garis melalui $(0, 0)$ sehingga kedua titik berimpit.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $Ax + By = C$ dengan $A, B, C \neq 0$: titik potong sumbu-$x$ adalah $(\frac{C}{A}, 0)$ dan titik potong sumbu-$y$ adalah $(0, \frac{C}{B})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) substitusi $x = 0$ untuk mendapat $(0, b)$; (2) substitusi $y = 0$ untuk mendapat $(a, 0)$; (3) jika $(a, 0) = (0, b) = (0, 0)$, hentikan metode ini dan ambil titik kedua $x = 1$; (4) plot dan hubungkan kedua titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $3x + 4y = 12$: saat $x = 0 \Rightarrow 4y = 12 \Rightarrow y = 3$, titik $(0, 3)$; saat $y = 0 \Rightarrow 3x = 12 \Rightarrow x = 4$, titik $(4, 0)$. Hubungkan $(0, 3)$ dan $(4, 0)$. Latihan: Tentukan kedua titik potong sumbu dari $2x - 5y = 10$. Kunci: $(0, -2)$ dan $(5, 0)$.</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat jika $\frac{C}{A}$ atau $\frac{C}{B}$ berupa pecahan sangat kecil yang berdekatan dengan titik asal.</p>
  <h4>Keterkaitan</h4><p>Efektif untuk bentuk umum $Ax + By = C$; terhubung langsung ke Bab 9.C dan Bab 13.C (garis batas pertidaksamaan). Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kedua nilai intersep menjadi satu titik keliru $(4, 3)$ alih-alih dua titik terpisah $(4, 0)$ dan $(0, 3)$.</p>
  </details>

  <details>
  <summary><h3>C. Metode titik pangkal (0, c) dan tangga gradien m</h3></summary>
  <p><strong>Catatan:</strong> Menggambar garis $y = mx + c$ tanpa tabel menggunakan titik awal $(0, c)$ dan langkah perubahan $\Delta y / \Delta x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot $(0, c)$ lalu melangkah sesuai pembilang ($\Delta y$) dan penyebut ($\Delta x$) gradien untuk memperoleh titik-titik berikutnya.</p>
  <h4>Poin bahasan</h4><p>Titik pangkal $(0, c)$; representasi pecahan $m = \frac{\Delta y}{\Delta x}$ (untuk bilangan bulat $m$, ditulis $\frac{m}{1}$); tangga gradien (*rise over run*).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $(x_k, y_k)$ pada garis $y = \frac{p}{q}x + c$ ($q > 0$), titik berikutnya adalah $(x_k + q, y_k + p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) plot $(0, c)$ pada sumbu-$y$; (2) tulis $m = \frac{p}{q}$ dengan $q > 0$; (3) dari $(0, c)$ geser ke kanan $q$ satuan, lalu naik $p$ satuan (jika $p > 0$) atau turun $|p|$ satuan (jika $p < 0$) untuk mendapat $(q, c+p)$; (4) ulangi sekali lagi untuk kontrol dan tarik garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gambar $y = -\frac{2}{5}x + 4$. Mulai di $(0, 4)$. Karena $m = \frac{-2}{5}$, geser $5$ satuan ke kanan dan $2$ satuan ke bawah menuju $(5, 2)$; ulangi lagi menuju $(10, 0)$. Hubungkan ketiganya. Latihan: Gunakan metode tangga gradien dari $(0, -3)$ untuk menggambar $y = 4x - 3$. Kunci: dari $(0, -3)$ geser $1$ kanan, $4$ naik ke $(1, 1)$, lalu $(2, 5)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya langsung berlaku untuk bentuk $y = mx + c$; persamaan implisit harus diubah ke bentuk eksplisit atau digambar via Bab 3.B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan makna $m$ dan $c$ dari Bab 1.B–1.C secara grafis. Sumber: Abramson (2021), College Algebra 2e, Bab 4.1.</p>
  <h4>Kesalahan umum</h4><p>Memulai tangga gradien dari titik asal $(0, 0)$ alih-alih $(0, c)$, atau menggeser $\Delta x$ terlebih dahulu ke atas alih-alih ke kanan.</p>
  </details>

  <details>
  <summary><h3>D. Menggambar garis khusus x = h, y = k, dan y = mx</h3></summary>
  <p><strong>Catatan:</strong> Menangani grafik tiga jenis persamaan garis khusus yang sering menimbulkan kerancuan arah atau titik potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar garis vertikal $x = h$, garis horizontal $y = k$, serta garis proporsional $y = mx$ melalui $(0, 0)$ dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Garis vertikal $x = h$; garis horizontal $y = k$; garis melalui titik asal $y = mx$ (ketika $c = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$x = h$ memuat semua titik $(h, t), t \in \mathbb{R}$; $y = k$ memuat semua titik $(t, k), t \in \mathbb{R}$; $y = mx$ selalu memuat $(0, 0)$ dan $(1, m)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) untuk $x = h$, tandai $(h, 0)$ di sumbu-$x$ dan tarik garis tegak; (2) untuk $y = k$, tandai $(0, k)$ di sumbu-$y$ dan tarik garis mendatar; (3) untuk $y = mx$, plot $(0, 0)$ lalu gunakan $(1, m)$ atau $(q, p)$ jika $m = \frac{p}{q}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gambar $x = -2$, $y = 3$, dan $y = -\frac{1}{2}x$ pada satu bidang. Garis $x = -2$ tegak melalui $(-2, 0)$; $y = 3$ mendatar melalui $(0, 3)$; $y = -\frac{1}{2}x$ melalui $(0, 0)$ dan $(2, -1)$. Perpotongan $x = -2$ dan $y = 3$ adalah $(-2, 3)$. Latihan: Tentukan titik potong garis $y = 2x$ dengan garis $y = -6$. Kunci: substitusi $-6 = 2x \Rightarrow x = -3$, titik potong $(-3, -6)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi rotasi/refleksi grafik garis (masuk cabang Transformasi Geometri).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.D–2.E dan menjadi dasar menggambar garis batas pertidaksamaan khusus di Bab 14.C. Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Menggambar $y = 3x$ sebagai garis horizontal $y = 3$, atau menggambar $x = -2$ mendatar melalui $(0, -2)$.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa letak titik uji terhadap grafik garis</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kebenaran grafik yang digambar atau menguji apakah suatu titik $(x_0, y_0)$ berada pada garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji keanggotaan titik pada persamaan garis melalui substitusi aljabar dan mencocokkannya dengan posisi titik terhadap grafik.</p>
  <h4>Poin bahasan</h4><p>Titik $(x_0, y_0)$ terletak pada garis $Ax + By + C = 0$ jika dan hanya jika $Ax_0 + By_0 + C = 0$ (identitas benar); jika tidak nol, titik berada di luar garis.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai sisa $S(x_0, y_0) = y_0 - (mx_0 + c)$ atau $Ax_0 + By_0 + C$: bernilai $0$ tepat pada garis, $\neq 0$ di luar garis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) substitusikan $x = x_0$ dan $y = y_0$ ke persamaan; (2) hitung ruas kiri dan ruas kanan; (3) jika sama, titik tepat berada pada garis; jika berbeda, grafik atau klaim titik tersebut keliru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah $(4, 5)$ dan $(-2, -4)$ terletak pada garis $y = \frac{3}{2}x - 1$. Untuk $(4, 5)$: $\frac{3}{2}(4) - 1 = 6 - 1 = 5$ (benar, pada garis). Untuk $(-2, -4)$: $\frac{3}{2}(-2) - 1 = -3 - 1 = -4$ (benar, pada garis). Untuk $(2, 3)$: $\frac{3}{2}(2) - 1 = 2 \neq 3$ (di luar garis). Latihan: Tentukan nilai $k$ agar titik $(k, 7)$ terletak pada garis $2x - 3y + 11 = 0$. Kunci: $2k - 21 + 11 = 0 \Rightarrow 2k = 10 \Rightarrow k = 5$.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas penentuan sisi atas/bawah untuk daerah pertidaksamaan (dibahas di Bab 13.D dan Bab 14.A).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebagai alat kontrol mutu grafik dan membuka konsep sistem penyelesaian pada Bab 8 serta Bab 13. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $x_0$ dan $y_0$ saat menyubstitusikan titik $(x_0, y_0)$ ke dalam persamaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menyusun Persamaan Garis Melalui Satu Titik dan Bergradien m</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada pembentukan persamaan garis lurus ketika diketahui satu titik yang dilalui $(x_1, y_1)$ dan kemiringan $m$, dengan fokus pada rumus titik-gradien.</p>
  <details>
  <summary><h3>A. Penurunan rumus titik-gradien y - y1 = m(x - x1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus titik-gradien langsung dari definisi gradien dua titik sehingga pembaca memahami asal-usul rumusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $y - y_1 = m(x - x_1)$ dari definisi kemiringan antara titik tetap $(x_1, y_1)$ dan titik sembarang $(x, y)$ pada garis.</p>
  <h4>Poin bahasan</h4><p>Titik tetap $(x_1, y_1)$; titik gerak $(x, y)$ dengan $x \neq x_1$; syarat $m$ terdefinisi ($m \in \mathbb{R}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $m = \frac{y - y_1}{x - x_1}$ untuk $x \neq x_1$, kalikan kedua ruas dengan $(x - x_1)$ sehingga diperoleh $y - y_1 = m(x - x_1)$, yang juga dipenuhi oleh $(x_1, y_1)$ sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) tetapkan titik tetap $(x_1, y_1)$ dan titik sembarang $(x, y)$ pada garis; (2) tulis rasio gradien $m = \frac{y - y_1}{x - x_1}$; (3) hilangkan penyebut dengan mengalikan kedua ruas dengan $(x - x_1)$; (4) verifikasi bahwa $(x, y) = (x_1, y_1)$ menghasilkan $0 = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis bergradien $m = 3$ melalui $(2, 5)$ memenuhi $\frac{y - 5}{x - 2} = 3 \Rightarrow y - 5 = 3(x - 2)$. Uji di $(2, 5)$: $5 - 5 = 3(2 - 2) \Rightarrow 0 = 0$. Latihan: Turunkan persamaan dalam bentuk titik-gradien untuk garis bergradien $m = -4$ yang melalui $(-1, 6)$. Kunci: $y - 6 = -4(x + 1)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk garis dengan gradien terdefinisi; garis vertikal dibahas di Bab 4.E.</p>
  <h4>Keterkaitan</h4><p>Menggunakan definisi gradien dari Buku 10 Bab 10 sebagai dasar pembentukan persamaan garis; dipakai langsung di Bab 5, 6, dan 7. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis $y + y_1 = m(x + x_1)$ atau menukar $(x_1, y_1)$ menjadi $x - x_1 = m(y - y_1)$.</p>
  </details>

  <details>
  <summary><h3>B. Substitusi titik (x1, y1) dan gradien bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan rumus titik-gradien untuk gradien bulat positif, negatif, serta koordinat bertanda negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyubstitusikan koordinat bertanda negatif dan gradien bulat ke $y - y_1 = m(x - x_1)$ serta menyederhanakannya menjadi $y = mx + c$ tanpa galat tanda.</p>
  <h4>Poin bahasan</h4><p>Aturan tanda pengurangan bilangan negatif: $x - (-a) = x + a$ dan $y - (-b) = y + b$; sifat distributif $m(x - x_1) = mx - mx_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi: $y - y_1 = m(x - x_1) \Rightarrow y = mx - mx_1 + y_1$, dengan $c = y_1 - mx_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis templat $y - (\dots) = m(x - (\dots))$; (2) masukkan nilai $y_1, m, x_1$ dengan kurung; (3) ubah tanda ganda $-( -k )$ menjadi $+k$; (4) jabarkan kurung dan pindahkan konstanta ke ruas kanan; (5) uji ulang dengan memasukkan $(x_1, y_1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis bergradien $m = -3$ melalui $(-2, -4)$: $y - (-4) = -3(x - (-2)) \Rightarrow y + 4 = -3(x + 2) \Rightarrow y + 4 = -3x - 6 \Rightarrow y = -3x - 10$. Uji $(-2, -4)$: $-3(-2) - 10 = 6 - 10 = -4$ (cocok). Latihan: Tentukan persamaan $y = mx + c$ untuk garis bergradien $m = 5$ melalui $(-3, 2)$. Kunci: $y - 2 = 5(x + 3) \Rightarrow y = 5x + 17$.</p>
  <h4>Batas Cakupan</h4><p>Belum melibatkan gradien pecahan (dibahas di Bab 4.C).</p>
  <h4>Keterkaitan</h4><p>Memperkuat akurasi aljabar sebelum menangani gradien pecahan dan aplikasi kesejajaran. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan suku kedua di dalam kurung dengan $m$, misalnya menulis $-3(x + 2) = -3x + 2$ alih-alih $-3x - 6$.</p>
  </details>

  <details>
  <summary><h3>C. Substitusi titik dan gradien pecahan tanpa galat tanda</h3></summary>
  <p><strong>Catatan:</strong> Menangani gradien berbentuk pecahan $\frac{p}{q}$ dengan dua strategi: langsung pada $y = mx + c$ atau mengali silang $q$ ke ruas kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan garis bergradien pecahan $\frac{p}{q}$ melalui $(x_1, y_1)$ baik dalam bentuk eksplisit maupun bentuk bulat $px - qy + k = 0$.</p>
  <h4>Poin bahasan</h4><p>Strategi pengalian penyebut $q$: $q(y - y_1) = p(x - x_1)$; penyederhanaan pecahan konstanta.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $m = \frac{p}{q}$ ($q \neq 0$), persamaan $y - y_1 = \frac{p}{q}(x - x_1)$ ekuivalen dengan $q(y - y_1) = p(x - x_1)$ atau $px - qy + (qy_1 - px_1) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur (jalur bulat): (1) tulis $y - y_1 = \frac{p}{q}(x - x_1)$; (2) kalikan kedua ruas dengan $q$; (3) jabarkan kedua ruas; (4) kumpulkan dalam $Ax + By + C = 0$ atau bagi kembali dengan $q$ bila diminta $y = mx + c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis melalui $(6, -1)$ dengan $m = -\frac{2}{3}$: kalikan $3$ menjadi $3(y + 1) = -2(x - 6) \Rightarrow 3y + 3 = -2x + 12 \Rightarrow 2x + 3y - 9 = 0$, atau $y = -\frac{2}{3}x + 3$. Uji $(6, -1)$: $2(6) + 3(-1) - 9 = 12 - 3 - 9 = 0$ (benar). Latihan: Tentukan persamaan dalam bentuk $Ax + By + C = 0$ (bilangan bulat) untuk garis bergradien $\frac{3}{5}$ melalui $(-5, 4)$. Kunci: $5(y - 4) = 3(x + 5) \Rightarrow 3x - 5y + 35 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembulatan desimal dari pecahan tak berakhir seperti $\frac{1}{3}$ (pertahankan bentuk pecahan eksak).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bentuk bilangan bulat yang diperlukan di Bab 9 dan Bab 11. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan hanya $y - y_1$ dengan penyebut $q$ tanpa mengalikan $y_1$ jika kurung tidak ditulis, misalnya menulis $3y + 1 = -2(x - 6)$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan metode titik-gradien vs substitusi c = y1 - mx1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua teknik penyusunan persamaan garis dari $(x_1, y_1)$ dan $m$ agar pembaca dapat memilih cara paling ringkas sesuai soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai kedua metode ($y - y_1 = m(x - x_1)$ dan $c = y_1 - mx_1$) serta memverifikasi bahwa keduanya menghasilkan persamaan yang identik.</p>
  <h4>Poin bahasan</h4><p>Metode 1: rumus titik-gradien $y - y_1 = m(x - x_1)$; Metode 2: mencari $c$ terlebih dahulu melalui $y_1 = m x_1 + c \Rightarrow c = y_1 - mx_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua metode selalu ekuivalen: $y = m(x - x_1) + y_1 = mx + (y_1 - mx_1) = mx + c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pilihan: gunakan Metode 2 jika hanya diminta bentuk $y = mx + c$ dengan angka bulat sederhana; gunakan Metode 1 jika diminta bentuk umum bulat dengan gradien pecahan atau bila rumus akan diturunkan ke kalkulus/garis singgung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis melalui $(4, 11)$ bergradien $m = 2$. Metode 1: $y - 11 = 2(x - 4) \Rightarrow y = 2x + 3$. Metode 2: $11 = 2(4) + c \Rightarrow c = 3 \Rightarrow y = 2x + 3$. Latihan: Gunakan metode $c = y_1 - mx_1$ untuk garis melalui $(-4, 5)$ dengan $m = -\frac{3}{2}$. Kunci: $5 = -\frac{3}{2}(-4) + c = 6 + c \Rightarrow c = -1$, persamaan $y = -\frac{3}{2}x - 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus gradien tak terdefinisi (Bab 4.E).</p>
  <h4>Keterkaitan</h4><p>Memberi fleksibilitas penyelesaian untuk Bab 5, Bab 6, dan Bab 7. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $c = mx_1 - y_1$ (tanda terbalik) saat memakai Metode 2.</p>
  </details>

  <details>
  <summary><h3>E. Garis khusus melalui satu titik dengan m = 0 atau tegak</h3></summary>
  <p><strong>Catatan:</strong> Menentukan persamaan garis mendatar ($m = 0$) dan garis tegak ($m$ tak terdefinisi) yang melalui sebuah titik $(x_1, y_1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menuliskan persamaan $y = y_1$ untuk garis mendatar dan $x = x_1$ untuk garis tegak yang melalui $(x_1, y_1)$.</p>
  <h4>Poin bahasan</h4><p>Garis mendatar melalui $(x_1, y_1)$ memiliki ordinat konstan $y = y_1$; garis tegak melalui $(x_1, y_1)$ memiliki absis konstan $x = x_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m = 0$: $y - y_1 = 0(x - x_1) \Rightarrow y = y_1$. Untuk garis vertikal melalui $(x_1, y_1)$: rumus titik-gradien tidak berlaku, persamaannya langsung $x = x_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) baca perintah soal: "sejajar sumbu-$x$ / mendatar" berarti $y = y_1$, "sejajar sumbu-$y$ / tegak" berarti $x = x_1$; (2) ambil nilai koordinat yang sesuai dari $(x_1, y_1)$; (3) uji bahwa $(x_1, y_1)$ memenuhi persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis mendatar melalui $(-3, 7)$ adalah $y = 7$. Garis tegak melalui $(-3, 7)$ adalah $x = -3$. Latihan: Tentukan persamaan garis yang sejajar sumbu-$y$ dan melalui titik $(8, -5)$. Kunci: $x = 8$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada garis sejajar sumbu koordinat; garis tegak lurus terhadap garis miring dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sekaligus menjadi acuan kasus batas pada Bab 6 dan Bab 7.D. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis garis sejajar sumbu-$y$ melalui $(8, -5)$ sebagai $y = -5$ karena tertukar antara sejajar sumbu-$y$ dan memotong sumbu-$y$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menyusun Persamaan Garis Melalui Dua Titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi menyusun persamaan garis lurus ketika diketahui dua titik berbeda $(x_1, y_1)$ dan $(x_2, y_2)$ yang dilaluinya, termasuk bentuk intersep sumbu dan uji kolinearitas.</p>
  <details>
  <summary><h3>A. Strategi dua langkah: hitung gradien lalu rumus titik-gradien</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan garis lewat dua titik dengan memisahkan perhitungan gradien $m$ terlebih dahulu sebelum masuk ke rumus titik-gradien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan persamaan garis melalui $(x_1, y_1)$ dan $(x_2, y_2)$ secara andal dengan menghitung $m$ terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Dua titik berbeda $(x_1, y_1)$ dan $(x_2, y_2)$ dengan $x_1 \neq x_2$; konsistensi urutan pengurangan $(y_2 - y_1)/(x_2 - x_1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah 1: $m = \frac{y_2 - y_1}{x_2 - x_1}$ ($x_1 \neq x_2$). Langkah 2: $y - y_1 = m(x - x_1)$ (atau pilih $(x_2, y_2)$ yang angkanya lebih sederhana).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa $x_1 \neq x_2$; (2) hitung $m$ dan sederhanakan pecahannya; (3) pilih salah satu titik sebagai $(x_1, y_1)$ dan substitusikan ke $y - y_1 = m(x - x_1)$; (4) uji titik yang kedua pada persamaan akhir untuk memastikan tidak ada salah hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan persamaan garis melalui $A(2, -3)$ dan $B(6, 5)$. Gradien $m = \frac{5 - (-3)}{6 - 2} = \frac{8}{4} = 2$. Gunakan $A(2, -3)$: $y - (-3) = 2(x - 2) \Rightarrow y + 3 = 2x - 4 \Rightarrow y = 2x - 7$. Uji $B(6, 5)$: $2(6) - 7 = 5$ (cocok). Latihan: Tentukan persamaan garis melalui $(-1, 4)$ dan $(3, -8)$. Kunci: $m = \frac{-8 - 4}{3 - (-1)} = -3$; persamaan $y = -3x + 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian rumus gradien dua titik dari Buku 10; fokus pada penyusunan persamaan garisnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan variasi soal dua titik; mendasari Bab 5.B–5.E. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan titik antara pembilang dan penyebut, misalnya menghitung $\frac{y_2 - y_1}{x_1 - x_2}$, yang membalik tanda $m$.</p>
  </details>

  <details>
  <summary><h3>B. Rumus dua titik (y - y1)/(y2 - y1) = (x - x1)/(x2 - x1)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan rumus langsung dua titik sebagai alternatif aljabar beserta bentuk determinannya $x(y_1 - y_2) + y(x_2 - x_1) + \dots = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus $\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$ ketika $x_1 \neq x_2$ dan $y_1 \neq y_2$, serta memahami syarat penyebut tak nol.</p>
  <h4>Poin bahasan</h4><p>Bentuk proporsi $\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$; bentuk perkalian silang $(y - y_1)(x_2 - x_1) = (x - x_1)(y_2 - y_1)$ yang tetap berlaku walau $x_1 = x_2$ atau $y_1 = y_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $x_1 \neq x_2$ dan $y_1 \neq y_2$: $\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$. Bentuk bebas pembagian nol: $(y - y_1)(x_2 - x_1) = (y_2 - y_1)(x - x_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cek $x_1 \neq x_2$ dan $y_1 \neq y_2$; (2) masukkan nilai ke $\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$; (3) sederhanakan kedua penyebut jika memiliki faktor persekutuan; (4) kali silang dan rapikan menjadi $Ax + By + C = 0$ atau $y = mx + c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melalui $(1, 2)$ dan $(5, 10)$: $\frac{y - 2}{10 - 2} = \frac{x - 1}{5 - 1} \Rightarrow \frac{y - 2}{8} = \frac{x - 1}{4}$. Kalikan kedua ruas dengan $8$: $y - 2 = 2(x - 1) \Rightarrow y = 2x$. Uji $(5, 10)$: $10 = 2(5)$ (benar). Latihan: Susun persamaan garis melalui $(3, -2)$ dan $(-1, 6)$ memakai rumus dua titik. Kunci: $\frac{y + 2}{8} = \frac{x - 3}{-4} \Rightarrow y + 2 = -2(x - 3) \Rightarrow y = -2x + 4$.</p>
  <h4>Batas Cakupan</h4><p>Rumus bentuk pecahan tidak boleh dipakai jika garis sejajar sumbu koordinat ($x_1 = x_2$ atau $y_1 = y_2$); gunakan bentuk perkalian silang atau Bab 5.D.</p>
  <h4>Keterkaitan</h4><p>Memberikan jalan langsung menuju bentuk umum bulat untuk Bab 9. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan $\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$ saat $y_1 = y_2$ sehingga membagi dengan nol.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan garis dari dua titik potong sumbu (bentuk intersep x/a + y/b = 1)</h3></summary>
  <p><strong>Catatan:</strong> Membahas bentuk intersep $\frac{x}{a} + \frac{y}{b} = 1$ ketika diketahui garis memotong sumbu-$x$ di $(a, 0)$ dan sumbu-$y$ di $(0, b)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan garis secara instan dari dua intersep sumbu $(a, 0)$ dan $(0, b)$ dengan syarat $a \neq 0, b \neq 0$.</p>
  <h4>Poin bahasan</h4><p>Titik potong sumbu-$x$ $(a, 0)$ dengan $a \neq 0$; titik potong sumbu-$y$ $(0, b)$ dengan $b \neq 0$; bentuk intersep $\frac{x}{a} + \frac{y}{b} = 1$ dan bentuk kali silangnya $bx + ay = ab$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika garis memotong sumbu-$x$ di $(a, 0)$ dan sumbu-$y$ di $(0, b)$ ($a, b \neq 0$), maka $\frac{x}{a} + \frac{y}{b} = 1 \iff bx + ay = ab$, dengan gradien $m = -\frac{b}{a}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan $a \neq 0$ dan $b \neq 0$; (2) tulis $\frac{x}{a} + \frac{y}{b} = 1$ atau langsung $bx + ay = ab$; (3) uji $(a, 0)$ dan $(0, b)$; (4) bagi faktor persekutuan jika perlu penyederhanaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis memotong sumbu-$x$ di $(4, 0)$ dan sumbu-$y$ di $(0, -3)$. Maka $\frac{x}{4} + \frac{y}{-3} = 1 \iff -3x + 4y = -12 \iff 3x - 4y - 12 = 0$. Uji: untuk $x=4, y=0 \Rightarrow 12 - 0 - 12 = 0$; untuk $x=0, y=-3 \Rightarrow 0 + 12 - 12 = 0$. Latihan: Tentukan persamaan $Ax + By = C$ untuk garis yang memotong sumbu-$x$ di $(-6, 0)$ dan sumbu-$y$ di $(0, 2)$. Kunci: $2x - 6y = -12 \iff x - 3y = -6$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika garis melalui titik asal $(0, 0)$ karena $a = b = 0$.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebalikan dari Bab 3.B dan akan dipakai kembali pada konversi bentuk di Bab 10.C. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $a$ dan $b$ saat menulis $bx + ay = ab$, misalnya menulis $ax + by = ab$.</p>
  </details>

  <details>
  <summary><h3>D. Kasus khusus dua titik berabsis sama atau berordinat sama</h3></summary>
  <p><strong>Catatan:</strong> Menangani dua titik yang terletak pada garis vertikal ($x_1 = x_2$) atau garis horizontal ($y_1 = y_2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung mengenali pola koordinat kembar dan menuliskan persamaan $x = h$ atau $y = k$ tanpa terjebak pembagian nol.</p>
  <h4>Poin bahasan</h4><p>Dua titik $(h, y_1)$ dan $(h, y_2)$ berabsis sama; dua titik $(x_1, k)$ dan $(x_2, k)$ berordinat sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $x_1 = x_2 = h$ (dan $y_1 \neq y_2$), persamaannya adalah $x = h$. Jika $y_1 = y_2 = k$ (dan $x_1 \neq x_2$), persamaannya adalah $y = k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) selalu periksa kesamaan $x_1$ dengan $x_2$, serta $y_1$ dengan $y_2$ sebelum menghitung $m$; (2) jika $x_1 = x_2 = h$, langsung tulis $x = h$; (3) jika $y_1 = y_2 = k$, langsung tulis $y = k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis melalui $(7, -2)$ dan $(7, 9)$ memiliki $x_1 = x_2 = 7$, sehingga persamaannya $x = 7$. Garis melalui $(-4, 5)$ dan $(8, 5)$ memiliki $y_1 = y_2 = 5$, sehingga persamaannya $y = 5$. Latihan: Tentukan persamaan garis melalui $(-3, -6)$ dan $(-3, 10)$. Kunci: $x = -3$.</p>
  <h4>Batas Cakupan</h4><p>Dua titik yang identik tepat ($x_1 = x_2$ dan $y_1 = y_2$) tidak menentukan garis tunggal karena ada tak hingga garis melalui satu titik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.D–2.E dan Bab 4.E agar algoritma penyusunan garis bebas pembagian nol. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Tetap mencoba menghitung $m = \frac{9 - (-2)}{7 - 7} = \frac{11}{0}$ lalu bingung menyimpulkan persamaannya.</p>
  </details>

  <details>
  <summary><h3>E. Uji konsistensi kolinearitas titik ketiga pada persamaan garis</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah tiga titik $A, B, C$ segaris (kolinear) dengan menyusun persamaan garis $AB$ lalu menguji titik $C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kolinearitas tiga titik atau mencari parameter koordinat agar tiga titik terletak pada satu garis lurus.</p>
  <h4>Poin bahasan</h4><p>Kolinearitas tiga titik $A, B, C$: persamaan garis $L_{AB}$ harus dipenuhi oleh koordinat titik $C(x_3, y_3)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik $A(x_1, y_1)$, $B(x_2, y_2)$, dan $C(x_3, y_3)$ kolinear jika dan hanya jika $(y_3 - y_1)(x_2 - x_1) = (y_2 - y_1)(x_3 - x_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) susun persamaan garis melalui dua titik pertama $A$ dan $B$; (2) substitusikan koordinat titik $C$ ke dalam persamaan garis tersebut; (3) jika menghasilkan kesamaan benar, ketiganya segaris; jika ada parameter tak diketahui $k$, selesaikan persamaan linear untuk $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah $A(1, 2)$, $B(3, 6)$, dan $C(5, 10)$ kolinear. Garis $AB$: $m = \frac{6-2}{3-1} = 2 \Rightarrow y - 2 = 2(x - 1) \Rightarrow y = 2x$. Uji $C(5, 10)$: $10 = 2(5)$ (benar, ketiga titik kolinear). Latihan: Tentukan nilai $p$ agar titik $(0, 3)$, $(2, 7)$, dan $(5, p)$ terletak pada satu garis lurus. Kunci: garis melalui $(0, 3)$ dan $(2, 7)$ adalah $y = 2x + 3$, maka $p = 2(5) + 3 = 13$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan rumus luas segitiga determinan (pembahasan luas poligon koordinat berada di rumpun geometri datar/analitik dasar).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan pemeriksaan titik uji pada sistem garis di Bab 8. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya satu pasangan gradien tanpa memastikan titik bersama, atau salah menyubstitusi $(x_3, y_3)$ ke variabel yang tertukar.</p>
  </details>

</details>
<details>
<summary><h2>Bab 6: Persamaan Garis Sejajar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat aljabar kesejajaran dua garis lurus pada berbagai bentuk persamaan, penyusunan persamaan garis sejajar melalui titik luar, serta pemisahan tegas antara garis sejajar dan garis berimpit.</p>
  <details>
  <summary><h3>A. Kriteria aljabar dua garis sejajar (m1 = m2, c1 != c2)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat kesejajaran dalam bentuk eksplisit dan menjelaskan mengapa kedua konstanta intersep harus berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah dua persamaan eksplisit $y = m_1x + c_1$ dan $y = m_2x + c_2$ sejajar atau bukan.</p>
  <h4>Poin bahasan</h4><p>Syarat gradien sama $m_1 = m_2$; syarat $c_1 \neq c_2$ agar tidak berimpit; kesejajaran dua garis vertikal $x = h_1$ dan $x = h_2$ ($h_1 \neq h_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis $L_1: y = m_1x + c_1$ dan $L_2: y = m_2x + c_2$ sejajar ($L_1 \parallel L_2$) jika dan hanya jika $m_1 = m_2$ dan $c_1 \neq c_2$. Untuk garis vertikal, $x = h_1 \parallel x = h_2$ jika $h_1 \neq h_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: (1) pastikan kedua persamaan berwujud $y = mx + c$ (atau keduanya $x = h$); (2) bandingkan $m_1$ dengan $m_2$; (3) jika sama, periksa $c_1 \neq c_2$; (4) simpulkan sejajar bila $c_1 \neq c_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji $L_1: y = -\frac{3}{2}x + 4$ dan $L_2: 3x + 2y = 10$. Ubah $L_2$: $2y = -3x + 10 \Rightarrow y = -\frac{3}{2}x + 5$. Karena $m_1 = m_2 = -\frac{3}{2}$ dan $c_1 = 4 \neq 5 = c_2$, maka $L_1 \parallel L_2$. Latihan: Tentukan nilai $k$ agar $y = (2k - 1)x + 3$ sejajar dengan $y = 7x - 2$. Kunci: $2k - 1 = 7 \Rightarrow 2k = 8 \Rightarrow k = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang definisi kesejajaran Euclidean secara aksiomatik (telah dibahas di Buku 01–03); fokus pada kriteria aljabar koordinat.</p>
  <h4>Keterkaitan</h4><p>Menggunakan ekstraksi gradien dari Bab 2 dan menjadi dasar Bab 6.B–6.E serta sistem inkonsisten Bab 17.B. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa $m_1 = m_2$ tanpa mengecek $c_1 \neq c_2$, sehingga menganggap dua persamaan identik (berimpit) sebagai garis sejajar terpisah.</p>
  </details>

  <details>
  <summary><h3>B. Kriteria kesejajaran pada bentuk umum A1B2 - A2B1 = 0</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan uji kesejajaran langsung dari koefisien bentuk umum tanpa perlu mengonversi kedua garis ke bentuk eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai rasio $\frac{A_1}{A_2} = \frac{B_1}{B_2} \neq \frac{C_1}{C_2}$ dan determinan $A_1B_2 - A_2B_1 = 0$ untuk menguji kesejajaran, termasuk bila salah satu garis vertikal.</p>
  <h4>Poin bahasan</h4><p>Dua garis $A_1x + B_1y + C_1 = 0$ dan $A_2x + B_2y + C_2 = 0$; kesamaan gradien $-\frac{A_1}{B_1} = -\frac{A_2}{B_2} \iff A_1B_2 - A_2B_1 = 0$; syarat tak berimpit.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua garis sejajar (tidak berimpit) memenuhi $A_1B_2 - A_2B_1 = 0$ dan tidak ada faktor skalar $\lambda$ sehingga $(A_1, B_1, C_1) = \lambda(A_2, B_2, C_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) susun kedua persamaan ke $Ax + By + C = 0$; (2) hitung $D = A_1B_2 - A_2B_1$; (3) jika $D = 0$, periksa apakah rasio konstanta $C$ ikut sebanding; jika tidak sebanding, kedua garis sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji $L_1: 4x - 6y + 9 = 0$ dan $L_2: -2x + 3y + 5 = 0$. Hitung $D = (4)(3) - (-2)(-6) = 12 - 12 = 0$. Rasio koefisien $x, y$ adalah $\frac{4}{-2} = -2$ dan $\frac{-6}{3} = -2$, tetapi $\frac{9}{5} \neq -2$, sehingga keduanya sejajar. Latihan: Tentukan nilai $p$ agar $3x + py - 4 = 0$ sejajar dengan $6x - 8y + 1 = 0$. Kunci: $3(-8) - 6p = 0 \Rightarrow -24 = 6p \Rightarrow p = -4$; cek $\frac{-4}{1} \neq \frac{3}{6}$, jadi sejajar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas solusi sistem persamaan secara penuh (dibahas di Bab 17.B & 17.E).</p>
  <h4>Keterkaitan</h4><p>Mempercepat uji kesejajaran pada bentuk umum Bab 9 dan dipakai dalam Bab 11.D (jarak dua garis sejajar). Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $\frac{A_1}{A_2} = \frac{B_1}{B_2}$ padahal salah satu persamaan belum memindahkan $C$ ke ruas yang sama atau tanda koefisiennya tertukar.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun persamaan garis sejajar melalui titik luar (x1, y1)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan garis baru yang sejajar dengan garis acuan dan melewati titik tertentu di luar garis tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan garis sejajar melalui $(x_1, y_1)$ baik dengan metode gradien maupun metode penyesuaian konstanta $C'$ pada bentuk umum.</p>
  <h4>Poin bahasan</h4><p>Metode 1: ambil $m$ dari garis acuan lalu pakai $y - y_1 = m(x - x_1)$; Metode 2 (jalan cepat bentuk umum): pertahankan $Ax + By$ dan hitung $C' = -(Ax_1 + By_1)$ atau $Ax + By = Ax_1 + By_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis yang sejajar dengan $Ax + By + C = 0$ dan melalui $(x_1, y_1)$ berbentuk $Ax + By = Ax_1 + By_1$ (dengan syarat $Ax_1 + By_1 + C \neq 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: (1) jika garis acuan berbentuk $Ax + By = K$, salin ruas kiri $Ax + By$; (2) substitusikan $(x_1, y_1)$ ke $Ax + By$ untuk memperoleh konstanta baru $K' = Ax_1 + By_1$; (3) tulis $Ax + By = K'$ dan cek $K' \neq K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan persamaan garis yang sejajar dengan $5x - 2y = 8$ dan melalui $(3, -4)$. Salin ruas kiri: $5x - 2y = K'$. Substitusi $(3, -4)$: $K' = 5(3) - 2(-4) = 15 + 8 = 23$. Jadi persamaannya $5x - 2y = 23$ (atau $y = \frac{5}{2}x - \frac{23}{2}$). Latihan: Tentukan persamaan garis melalui $(-2, 6)$ yang sejajar dengan $y = -3x + 1$. Kunci: $y - 6 = -3(x + 2) \Rightarrow y = -3x$.</p>
  <h4>Batas Cakupan</h4><p>Jika titik $(x_1, y_1)$ ternyata terletak pada garis acuan ($K' = K$), garis yang terbentuk bukan sejajar terpisah melainkan berimpit dengan garis acuan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Bab 4 dan Bab 6.A–6.B; berpasangan simetris dengan Bab 7.C. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda $B$ saat menyalin $Ax + By$ atau keliru mengganti konstanta $K$ dengan $y_1$ langsung tanpa substitusi $x_1$ dan $y_1$.</p>
  </details>

  <details>
  <summary><h3>D. Membedakan dua garis sejajar dan dua garis berimpit</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi garis berimpit sebagai satu garis yang sama dengan representasi aljabar berbeda (kelipatan skalar), bukan dua garis sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pasangan garis sejajar ($m_1 = m_2, c_1 \neq c_2$) dari pasangan garis berimpit ($m_1 = m_2, c_1 = c_2$ atau kelipatan penuh $k$).</p>
  <h4>Poin bahasan</h4><p>Garis sejajar memiliki irisan himpunan kosong ($\emptyset$); garis berimpit memiliki irisan tak hingga titik karena kedua persamaan ekuivalen.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan $A_1x + B_1y + C_1 = 0$ dan $A_2x + B_2y + C_2 = 0$ berimpit jika dan hanya jika terdapat $k \neq 0$ sedemikian hingga $A_1 = kA_2$, $B_1 = kB_2$, dan $C_1 = kC_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: (1) periksa apakah kedua persamaan memiliki gradien sama; (2) bagi kedua koefisien yang bersesuaian untuk mencari pengali $k$; (3) jika konstanta $C$ juga memenuhi $C_1 = kC_2$ (atau $c_1 = c_2$), simpulkan berimpit; jika tidak, sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan $L_1: 2x - 4y = 6$, $L_2: -x + 2y = -3$, dan $L_3: 2x - 4y = 10$. Pada $L_1$ dan $L_2$: $L_1 = (-2) \cdot L_2$ untuk semua suku ($2 = -2(-1)$, $-4 = -2(2)$, $6 = -2(-3)$), sehingga $L_1$ dan $L_2$ berimpit. Pada $L_1$ dan $L_3$: koefisien $x, y$ sama tetapi $6 \neq 10$, sehingga sejajar. Latihan: Apakah $y = \frac{1}{2}x - 3$ dan $2x - 4y - 12 = 0$ sejajar atau berimpit? Kunci: Ubah yang kedua ke $y = \frac{1}{2}x - 3$, keduanya identik (berimpit).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan jumlah solusi sistem persamaan untuk kasus ini diperdalam pada Bab 17.C.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan klasifikasi pada Bab 6.A dan menjadi fondasi Bab 17.B–17.C. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $2x - 4y = 6$ dan $-x + 2y = -3$ berbeda hanya karena tandanya berlawanan, tanpa melihat faktor pengali $-2$.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi kesejajaran pada lintasan dan sisi sejajar koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persamaan garis sejajar pada masalah terapan seperti lintasan paralel, garis kontur tarif, dan verifikasi sisi sejajar bangun pada koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan persamaan garis sejajar untuk membuktikan sisi berhadapan trapesium atau jajargenjang sejajar dan memodelkan pergeseran tarif tetap.</p>
  <h4>Poin bahasan</h4><p>Verifikasi jajargenjang/trapesium melalui persamaan sisi; pergeseran sejajar fungsi biaya ketika biaya tetap berubah namun laju per unit sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada segiempat $ABCD$, sisi $AB \parallel CD$ jika persamaan $L_{AB}$ dan $L_{CD}$ memiliki gradien sama dan konstanta intersep berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aplikasi: (1) susun persamaan dua garis dari titik-titik sudut atau data laju; (2) uji kesamaan gradien dan perbedaan konstanta; (3) tafsirkan jarak atau selisih vertikal $\Delta c = |c_2 - c_1|$ sesuai konteks.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah ruas jalan lurus dimodelkan $3x - 4y + 12 = 0$. Jalur sepeda sejajar dibangun melalui titik $(4, 9)$. Persamaan jalur sepeda adalah $3x - 4y = 3(4) - 4(9) = -24$, yakni $3x - 4y + 24 = 0$. Latihan: Diketahui titik $P(1, 2), Q(5, 4), R(6, 7), S(2, 5)$. Buktikan secara persamaan garis bahwa $PQ \parallel SR$. Kunci: $m_{PQ} = \frac{4-2}{5-1} = \frac{1}{2}$ ($y = \frac{1}{2}x + \frac{3}{2}$) dan $m_{SR} = \frac{7-5}{6-2} = \frac{1}{2}$ ($y = \frac{1}{2}x + 4$); gradien sama $\frac{1}{2}$ dan $c_1 \neq c_2$, maka $PQ \parallel SR$.</p>
  <h4>Batas Cakupan</h4><p>Jarak tegak lurus antarlajur sejajar belum dihitung di sini (dibahas pada Bab 11.D).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dengan konteks nyata yang akan dilanjutkan pada jarak garis sejajar (Bab 11) dan pemodelan tarif (Bab 18). Sumber: Abramson (2021), Precalculus 2e, Bab 2.3.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya satu pasang sisi pada segiempat lalu langsung menyimpulkan jajargenjang tanpa mengecek pasangan sisi lainnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Persamaan Garis Tegak Lurus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan syarat aljabar ketegaklurusan dua garis lurus ($m_1 m_2 = -1$ dan $A_1 A_2 + B_1 B_2 = 0$), penyusunan garis tegak lurus melalui titik tertentu, kasus garis mendatar-tegak, serta persamaan garis sumbu.</p>
  <details>
  <summary><h3>A. Kriteria aljabar dua garis tegak lurus (m1 * m2 = -1)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan kebalikan berlawanan tanda (*negative reciprocal*) antara gradien dua garis yang berpotongan tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan gradien garis tegak lurus $m_2 = -\frac{1}{m_1}$ serta menguji apakah dua garis miring saling tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Syarat $m_1 \cdot m_2 = -1$ (untuk $m_1, m_2 \neq 0$); makna kebalikan berlawanan tanda: jika $m_1 = \frac{p}{q}$, maka $m_2 = -\frac{q}{p}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua garis non-vertikal dan non-horizontal saling tegak lurus ($L_1 \perp L_2$) jika dan hanya jika $m_1 \cdot m_2 = -1 \iff m_2 = -\frac{1}{m_1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji: (1) pastikan kedua garis tidak vertikal dan tidak horizontal; (2) tentukan $m_1$ dan $m_2$; (3) kalikan $m_1 \cdot m_2$; (4) jika hasilnya tepat $-1$, kedua garis tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji $L_1: y = \frac{4}{5}x - 3$ dan $L_2: 5x + 4y = 12$. Dari $L_1$, $m_1 = \frac{4}{5}$. Dari $L_2$, $m_2 = -\frac{5}{4}$. Hasil kali $m_1 \cdot m_2 = \frac{4}{5} \cdot \left(-\frac{5}{4}\right) = -1$, sehingga $L_1 \perp L_2$. Latihan: Tentukan gradien garis yang tegak lurus dengan $y = -\frac{2}{7}x + 9$. Kunci: $m_2 = -\frac{1}{-2/7} = \frac{7}{2}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $m_1 m_2 = -1$ tidak berlaku bila salah satu garis bergradien $0$ dan pasangannya vertikal (dibahas di Bab 7.D).</p>
  <h4>Keterkaitan</h4><p>Membangun di atas gradien Bab 2 dan menjadi dasar Bab 7.B–7.E serta proyeksi titik Bab 8.E. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Hanya membalik pecahan tanpa mengubah tanda ($m_2 = \frac{q}{p}$), atau hanya mengubah tanda tanpa membalik pecahan ($m_2 = -\frac{p}{q}$).</p>
  </details>

  <details>
  <summary><h3>B. Kriteria ortogonalitas pada bentuk umum (A1A2 + B1B2 = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat ketegaklurusan pada bentuk umum $A_1x + B_1y + C_1 = 0$ dan $A_2x + B_2y + C_2 = 0$ yang juga tetap berlaku untuk garis vertikal dan horizontal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketegaklurusan langsung memakai $A_1A_2 + B_1B_2 = 0$ tanpa harus mengisolasi variabel $y$.</p>
  <h4>Poin bahasan</h4><p>Hubungan vektor normal $(A_1, B_1) \cdot (A_2, B_2) = A_1A_2 + B_1B_2 = 0$; keunggulan rumus ini karena tetap sah ketika $B_1 = 0$ atau $B_2 = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $\left(-\frac{A_1}{B_1}\right)\left(-\frac{A_2}{B_2}\right) = -1$ ($B_1, B_2 \neq 0$) diperoleh $A_1A_2 = -B_1B_2 \iff A_1A_2 + B_1B_2 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis kedua persamaan dalam bentuk $Ax + By + C = 0$; (2) hitung $A_1A_2 + B_1B_2$; (3) jika nilainya $0$, kedua garis saling tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji $L_1: 3x - 7y + 4 = 0$ dan $L_2: 7x + 3y - 11 = 0$. Hitung $A_1A_2 + B_1B_2 = (3)(7) + (-7)(3) = 21 - 21 = 0$, maka $L_1 \perp L_2$. Uji juga $x = 5$ ($A_1=1, B_1=0$) dan $y = -2$ ($A_2=0, B_2=1$): $1(0) + 0(1) = 0$ (tegak lurus). Latihan: Tentukan nilai $k$ agar $2x + ky - 5 = 0$ tegak lurus dengan $6x - 4y + 1 = 0$. Kunci: $2(6) + k(-4) = 0 \Rightarrow 12 - 4k = 0 \Rightarrow k = 3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang vektor 3D secara umum; tetap pada koefisien persamaan garis 2D.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan kriteria sejajar Bab 6.B dan memudahkan teknik tukar koefisien di Bab 7.C. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menguji ketegaklurusan menggunakan $A_1B_2 + A_2B_1 = 0$ (salah memasangkan koefisien $A$ dan $B$).</p>
  </details>

  <details>
  <summary><h3>C. Menyusun persamaan garis tegak lurus melalui titik tertentu</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan garis yang tegak lurus terhadap garis acuan dan melewati titik $(x_1, y_1)$ memakai metode gradien maupun tukar-tanda koefisien $(A, B) \to (B, -A)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan garis tegak lurus melalui $(x_1, y_1)$ dalam bentuk eksplisit dan bentuk umum bulat secara efisien.</p>
  <h4>Poin bahasan</h4><p>Metode 1: $m_2 = -\frac{1}{m_1}$ lalu $y - y_1 = m_2(x - x_1)$; Metode 2 (bentuk umum): garis tegak lurus terhadap $Ax + By + C = 0$ berbentuk $Bx - Ay = Bx_1 - Ay_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika garis acuan $Ax + By + C = 0$, maka garis tegak lurus melalu $(x_1, y_1)$ adalah $Bx - Ay = Bx_1 - Ay_1$ karena $A(B) + B(-A) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: (1) dari $Ax + By + C = 0$, tukar koefisien $A$ dan $B$ lalu balik tanda salah satunya menjadi $Bx - Ay = K'$; (2) substitusikan $(x_1, y_1)$ untuk mendapat $K' = Bx_1 - Ay_1$; (3) rapikan tanda jika koefisien $x$ negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan persamaan garis yang tegak lurus dengan $2x + 5y - 7 = 0$ dan melalui $(4, -1)$. Tukar dan balik tanda menjadi $5x - 2y = K'$. Substitusi $(4, -1)$: $K' = 5(4) - 2(-1) = 20 + 2 = 22$. Persamaannya $5x - 2y - 22 = 0$ (atau $y = \frac{5}{2}x - 11$). Verifikasi: $m_1 = -\frac{2}{5}, m_2 = \frac{5}{2} \Rightarrow m_1 m_2 = -1$. Latihan: Tentukan persamaan garis melalui $(-3, 2)$ yang tegak lurus dengan $y = \frac{1}{4}x - 6$. Kunci: $m_2 = -4$, maka $y - 2 = -4(x + 3) \Rightarrow y = -4x - 10$.</p>
  <h4>Batas Cakupan</h4><p>Jika titik $(x_1, y_1)$ berada di garis acuan, garis tegak lurus tetap ada (berbeda dengan kasus sejajar).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 8.E (proyeksi titik ke garis) dan Bab 11.A (penurunan jarak titik ke garis). Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menukar $A$ dan $B$ tanpa membalik salah satu tandanya, misalnya menulis $5x + 2y = K'$ sehingga tidak tegak lurus.</p>
  </details>

  <details>
  <summary><h3>D. Kasus tegak lurus melibatkan garis mendatar dan tegak</h3></summary>
  <p><strong>Catatan:</strong> Menangani ketegaklurusan antara garis horizontal ($m = 0$) dan garis vertikal ($m$ tak terdefinisi) yang tidak bisa diselesaikan lewat $m_1 m_2 = -1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menentukan persamaan garis tegak lurus terhadap $y = k$ atau $x = h$ yang melewati titik $(x_1, y_1)$.</p>
  <h4>Poin bahasan</h4><p>Setiap garis vertikal $x = h$ tegak lurus terhadap setiap garis horizontal $y = k$; titik potongnya selalu $(h, k)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis tegak lurus $y = k$ melalui $(x_1, y_1)$ adalah $x = x_1$. Garis tegak lurus $x = h$ melalui $(x_1, y_1)$ adalah $y = y_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) kenali jika garis acuan hanya memuat satu variabel ($y = k$ atau $x = h$); (2) jangan mencari $-1/m_1$; (3) langsung pilih pasangan variabel lawannya dari titik $(x_1, y_1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan persamaan garis yang tegak lurus dengan $y = 5$ dan melalui $(-4, 9)$. Karena $y = 5$ adalah garis mendatar, garis yang tegak lurus harus vertikal melalui $(-4, 9)$, yaitu $x = -4$. Titik potong keduanya adalah $(-4, 5)$. Latihan: Tentukan persamaan garis melalui $(7, -3)$ yang tegak lurus dengan $2x + 6 = 0$. Kunci: $2x + 6 = 0 \iff x = -3$ (vertikal), maka garis tegak lurusnya horizontal $y = -3$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk garis yang tepat sejajar sumbu koordinat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.D–2.E dan Bab 7.A agar solusi tidak macet pada pembagian $-1/0$. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Menulis $-1/0 = 0$ lalu menyimpulkan garis tegak lurus terhadap $y = 5$ adalah $y = 9$ (padahal sejajar).</p>
  </details>

  <details>
  <summary><h3>E. Persamaan garis sumbu (perpendicular bisector) dari ruas garis</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan konsep titik tengah (Buku 10) dan garis tegak lurus (Bab 7.C) untuk menyusun persamaan garis sumbu suatu ruas garis $AB$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan persamaan garis sumbu yang membagi ruas garis $AB$ menjadi dua bagian sama panjang secara tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Titik tengah $M = \left(\frac{x_1+x_2}{2}, \frac{y_1+y_2}{2}\right)$; gradien ruas $AB$ ($m_{AB}$); gradien garis sumbu $m_\perp = -\frac{1}{m_{AB}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis sumbu ruas $A(x_1, y_1)$ dan $B(x_2, y_2)$ melalui $M\left(\frac{x_1+x_2}{2}, \frac{y_1+y_2}{2}\right)$ dengan arah tegak lurus vektor $(x_2 - x_1, y_2 - y_1)$, yakni $(x_2 - x_1)\left(x - \frac{x_1+x_2}{2}\right) + (y_2 - y_1)\left(y - \frac{y_1+y_2}{2}\right) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) hitung titik tengah $M$ dari $A$ dan $B$; (2) hitung $m_{AB}$; (3) tentukan $m_\perp$ (tangani kasus $m_{AB} = 0$ atau vertikal secara khusus); (4) susun persamaan garis melalui $M$ bergradien $m_\perp$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan garis sumbu ruas $A(1, 2)$ dan $B(5, 10)$. Titik tengah $M = \left(\frac{1+5}{2}, \frac{2+10}{2}\right) = (3, 6)$. Gradien $m_{AB} = \frac{10-2}{5-1} = 2$, sehingga $m_\perp = -\frac{1}{2}$. Persamaan melalui $(3, 6)$: $y - 6 = -\frac{1}{2}(x - 3) \Rightarrow 2y - 12 = -x + 3 \Rightarrow x + 2y - 15 = 0$. Uji di $M(3, 6)$: $3 + 12 - 15 = 0$ (cocok). Latihan: Tentukan persamaan garis sumbu dari $P(-2, 4)$ dan $Q(6, 4)$. Kunci: $M(2, 4)$, $PQ$ mendatar ($y=4$), maka garis sumbunya vertikal $x = 2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian lokus titik berjarak sama $PA = PB$ pada lingkaran luar segitiga (dibahas di Buku 12 Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan sintesis konsep Buku 10 dan Bab 7, sekaligus menjembatani ke Buku 12 (pusat lingkaran melalui dua/tiga titik). Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan titik $A$ atau $B$ sebagai titik yang dilalui garis sumbu alih-alih titik tengah $M$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Titik Potong Dua Garis Lurus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencarian koordinat titik perpotongan dua garis lurus sebagai solusi bersama kedua persamaan, termasuk uji tiga garis konkuren dan proyeksi tegak lurus titik ke garis.</p>
  <details>
  <summary><h3>A. Makna geometris titik potong sebagai penyelesaian bersama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan satu-satu antara titik $(x_0, y_0)$ tempat dua garis berpotongan dan pasangan bilangan yang memenuhi kedua persamaan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memaknai titik potong $(x_0, y_0)$ secara geometris maupun aljabar serta mengujinya dengan substitusi balik.</p>
  <h4>Poin bahasan</h4><p>Himpunan titik garis $L_1$ dan $L_2$; titik potong $L_1 \cap L_2 = \{(x_0, y_0)\}$; syarat berpotongan tunggal ($m_1 \neq m_2$ atau $A_1B_2 - A_2B_1 \neq 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik $(x_0, y_0)$ adalah titik potong $L_1$ dan $L_2$ jika dan hanya jika $A_1x_0 + B_1y_0 + C_1 = 0$ **dan** $A_2x_0 + B_2y_0 + C_2 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) periksa syarat $m_1 \neq m_2$ (atau $A_1B_2 - A_2B_1 \neq 0$) untuk menjamin ada tepat satu titik potong; (2) substitusikan kandidat $(x_0, y_0)$ ke kedua persamaan; (3) pastikan keduanya bernilai benar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah $(2, 5)$ adalah titik potong $y = 3x - 1$ dan $x + 2y = 12$. Ke garis 1: $3(2) - 1 = 5$ (benar). Ke garis 2: $2 + 2(5) = 12$ (benar). Jadi $(2, 5)$ adalah titik potongnya. Latihan: Mengapa garis $y = 2x + 1$ dan $y = 2x - 4$ tidak memiliki titik potong? Kunci: Karena $m_1 = m_2 = 2$ dan $c_1 \neq c_2$ (sejajar), sehingga $2x + 1 = 2x - 4 \Rightarrow 1 = -4$ (kontradiksi).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap sistem tanpa solusi dan tak hingga solusi dibahas khusus di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan uji keanggotaan titik (Bab 3.E) ke interaksi dua garis. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1.</p>
  <h4>Kesalahan umum</h4><p>Menguji kandidat titik potong hanya ke salah satu persamaan sehingga kesalahan pada persamaan kedua tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan titik potong dengan metode grafik dan substitusi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan koordinat titik potong dengan menyamakan $y_1 = y_2$ pada bentuk eksplisit atau menyubstitusikan satu variabel ke persamaan lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari titik potong dua garis secara akurat memakai metode substitusi dan mencocokkannya dengan sketsa grafik.</p>
  <h4>Poin bahasan</h4><p>Metode grafik (perkiraan visual perpotongan); metode substitusi aljabar ($m_1x + c_1 = m_2x + c_2$); keunggulan substitusi untuk koordinat pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $L_1: y = m_1x + c_1$ dan $L_2: y = m_2x + c_2$ ($m_1 \neq m_2$), maka $x_0 = \frac{c_2 - c_1}{m_1 - m_2}$ dan $y_0 = m_1 x_0 + c_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur substitusi: (1) isolasi $y$ (atau $x$) pada persamaan yang paling sederhana; (2) substitusikan ke persamaan kedua; (3) selesaikan persamaan satu peubah; (4) substitusikan kembali untuk memperoleh peubah kedua; (5) cek ke persamaan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cari titik potong $y = 2x - 3$ dan $3x + y = 12$. Substitusi $y = 2x - 3$ ke persamaan kedua: $3x + (2x - 3) = 12 \Rightarrow 5x = 15 \Rightarrow x = 3$. Lalu $y = 2(3) - 3 = 3$. Titik potong $(3, 3)$. Cek: $3(3) + 3 = 12$ (benar). Latihan: Tentukan titik potong $y = -x + 7$ dan $y = 4x - 8$. Kunci: $-x + 7 = 4x - 8 \Rightarrow 5x = 15 \Rightarrow x = 3$, $y = 4$, titik $(3, 4)$.</p>
  <h4>Batas Cakupan</h4><p>Metode grafik saja rentan galat baca jika titik potong bernilai pecahan; selalu konfirmasi secara aljabar.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik utama untuk mencari titik potong fungsi biaya-pendapatan di Bab 18.B. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan dua persamaan yang masih dalam bentuk $y = \dots$ dan $Ax + By = C$ secara langsung tanpa mengisolasi salah satu variabel terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan titik potong dengan metode eliminasi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan eliminasi penjumlahan/pengurangan untuk mencari titik potong dua garis yang keduanya berbentuk implisit $Ax + By = C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pengali terkecil (KPK koefisien) untuk mengeliminasi satu variabel dan memperoleh titik potong tanpa melibatkan pecahan di awal.</p>
  <h4>Poin bahasan</h4><p>Metode eliminasi (penjumlahan); penyamaan nilai mutlak koefisien melalui KPK; pemeriksaan hasil pada kedua persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a_1x + b_1y = c_1$ dan $a_2x + b_2y = c_2$, kalikan persamaan pertama dengan $b_2$ dan kedua dengan $b_1$ (atau KPK) lalu kurangkan/jumlahkan untuk mengeliminasi $y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) sejajarkan kedua persamaan dalam format $Ax + By = C$; (2) pilih variabel dengan KPK koefisien terkecil; (3) kalikan kedua persamaan dengan pengali yang sesuai; (4) jumlahkan bila tanda berlawanan, kurangkan bila tanda sama; (5) cari variabel kedua dan uji hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cari titik potong $2x + 3y = 13$ dan $5x - 2y = 4$. Eliminasi $y$ (KPK $3$ dan $2$ adalah $6$): kalikan pers. (1) dengan $2 \Rightarrow 4x + 6y = 26$; kalikan pers. (2) dengan $3 \Rightarrow 15x - 6y = 12$. Jumlahkan: $19x = 38 \Rightarrow x = 2$. Substitusi ke pers. (1): $2(2) + 3y = 13 \Rightarrow 3y = 9 \Rightarrow y = 3$. Titik potong $(2, 3)$. Latihan: Cari titik potong $3x + 4y = 10$ dan $2x + 5y = 9$. Kunci: eliminasi $x$ ($6x+8y=20$ dan $6x+15y=27$) $\Rightarrow 7y=7 \Rightarrow y=1, x=2$; titik $(2, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Metode determinan Cramer $2\times 2$ dibahas terpisah pada Bab 17.E.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8.B agar pembaca mahir menangani bentuk umum Bab 9 tanpa pecahan rumit. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan hanya ruas kiri persamaan dengan pengali KPK dan lupa mengalikan konstantanya di ruas kanan.</p>
  </details>

  <details>
  <summary><h3>D. Uji kedudukan tiga garis konkuren (berpotongan di satu titik)</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah tiga garis lurus bertemu di tepat satu titik persekutuan (*titik konkuren*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan tiga garis konkuren atau menentukan nilai parameter $k$ agar garis ketiga melewati titik potong dua garis lainnya.</p>
  <h4>Poin bahasan</h4><p>Tiga garis konkuren (*concurrent lines*); strategi dua tahap: cari titik potong $L_1$ dan $L_2$, lalu uji pada $L_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga garis $L_1, L_2, L_3$ konkuren jika $L_1 \cap L_2 = \{(x_0, y_0)\}$ dan koordinat $(x_0, y_0)$ memenuhi persamaan $L_3$: $A_3x_0 + B_3y_0 + C_3 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cari titik potong $(x_0, y_0)$ dari dua garis yang koefisiennya lengkap tanpa parameter; (2) substitusikan $(x_0, y_0)$ ke persamaan garis ketiga; (3) jika menghasilkan kesamaan benar, ketiga garis konkuren; jika mengandung parameter $k$, selesaikan untuk $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah $L_1: x + y = 5$, $L_2: 2x - y = 4$, dan $L_3: 3x - 2y = 5$ konkuren. Dari $L_1 + L_2$: $3x = 9 \Rightarrow x = 3$, lalu $y = 2$. Titik potong $L_1 \cap L_2 = (3, 2)$. Uji ke $L_3$: $3(3) - 2(2) = 9 - 4 = 5$ (benar!). Jadi ketiganya konkuren di $(3, 2)$. Latihan: Tentukan nilai $m$ agar garis $y = mx - 1$ konkuren dengan $x + 2y = 8$ dan $x - y = 2$. Kunci: titik potong dua garis terakhir $(4, 2)$, substitusi ke $y = mx - 1 \Rightarrow 2 = 4m - 1 \Rightarrow m = \frac{3}{4}$.</p>
  <h4>Batas Cakupan</h4><p>Jika $L_1$ dan $L_2$ sejajar, ketiganya tidak mungkin konkuren di satu titik.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 8.B–8.C dan menjadi pengantar konsep berkas garis di Bab 17.F. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menguji ketegaklurusan atau gradien tanpa mencari titik potong dua garis terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi titik potong pada proyeksi tegak lurus titik ke garis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan koordinat kaki garis tegak lurus (proyeksi ortogonal) dari titik $P(x_0, y_0)$ ke sebuah garis lurus $L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencari koordinat proyeksi $P'(x', y')$ pada garis $L$ dengan memotongkan garis $L$ dan garis tegak lurus dari $P$.</p>
  <h4>Poin bahasan</h4><p>Proyeksi tegak lurus titik $P$ ke garis $L$; garis bantu $L_\perp$ melalui $P$ tegak lurus $L$; titik potong $P' = L \cap L_\perp$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $P(x_0, y_0)$ dan $L: Ax + By + C = 0$, garis tegak lurus $L_\perp$ adalah $Bx - Ay = Bx_0 - Ay_0$. Proyeksi $P'$ adalah solusi sistem $L$ dan $L_\perp$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) susun persamaan garis $L_\perp$ yang melalui $P(x_0, y_0)$ dan tegak lurus $L$ (Bab 7.C); (2) selesaikan sistem persamaan $L$ dan $L_\perp$ untuk mendapatkan titik potong $P'(x', y')$; (3) verifikasi bahwa $P'$ memenuhi persamaan $L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan proyeksi titik $P(5, 1)$ ke garis $L: x + 2y = 2$. Garis $L_\perp$ melalui $(5, 1)$ tegak lurus $L$ adalah $2x - y = 2(5) - 1 = 9$. Eliminasi $y$: kalikan $L_\perp$ dengan $2 \Rightarrow 4x - 2y = 18$. Jumlahkan dengan $x + 2y = 2 \Rightarrow 5x = 20 \Rightarrow x = 4$. Substitusi ke $L$: $4 + 2y = 2 \Rightarrow y = -1$. Proyeksinya $P'(4, -1)$. Latihan: Tentukan proyeksi titik $Q(1, 7)$ ke garis $y = x + 2$. Kunci: $L_\perp: y - 7 = -1(x - 1) \Rightarrow x + y = 8$; potongkan dengan $y = x + 2$ menghasilkan $x = 3, y = 5$, jadi $Q'(3, 5)$.</p>
  <h4>Batas Cakupan</h4><p>Jarak skalar $PP'$ menggunakan rumus langsung dibahas pada Bab 11.A–11.B.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan menggabungkan Bab 7.C dan Bab 8.C; langsung dipakai untuk menurunkan rumus jarak titik ke garis di Bab 11.A. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya nilai jarak tanpa mencari koordinat kaki proyeksi $P'$, atau salah menyusun arah garis tegak lurus dari $P$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bentuk Umum Persamaan Garis Ax + By + C = 0</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji sifat-sifat struktural bentuk umum persamaan garis lurus $Ax + By + C = 0$, termasuk syarat koefisien, normalisasi bilangan bulat, intersep langsung, garis lewat titik asal, ekuivalensi rasio, serta bentuk normal Hesse.</p>
  <details>
  <summary><h3>A. Struktur bentuk umum dan syarat A, B tidak serentak nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan bentuk umum $Ax + By + C = 0$ yang mampu mewakili semua garis pada bidang Cartesius termasuk garis vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bentuk umum $Ax + By + C = 0$ dari bentuk baku $Ax + By = C$ serta menjelaskan mengapa syarat $A^2 + B^2 \neq 0$ mutlak diperlukan.</p>
  <h4>Poin bahasan</h4><p>Koefisien $A, B, C \in \mathbb{R}$; syarat $(A, B) \neq (0, 0)$ atau $A^2 + B^2 > 0$; kasus degenerasi jika $A = B = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan $Ax + By + C = 0$ menyatakan garis lurus jika dan hanya jika $A^2 + B^2 \neq 0$. Jika $A = 0, B \neq 0$ garis horizontal; jika $B = 0, A \neq 0$ garis vertikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cek validitas: (1) pindahkan semua suku ke ruas kiri sehingga ruas kanan $0$; (2) identifikasi $A, B, C$; (3) pastikan minimal salah satu dari $A$ atau $B$ tidak nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah $0x + 0y + 5 = 0$ dan $4x - 0y - 12 = 0$ merupakan garis lurus. Persamaan pertama memiliki $A = 0, B = 0, C = 5 \neq 0$ sehingga menghasilkan kontradiksi $5 = 0$ (himpunan kosong, bukan garis). Persamaan kedua memiliki $A = 4 \neq 0, B = 0$, sehingga sah sebagai garis vertikal $x = 3$. Latihan: Tentukan syarat nilai $p$ agar $(p - 2)x + (p^2 - 4)y + 6 = 0$ tetap merepresentasikan garis lurus. Kunci: $p - 2$ dan $p^2 - 4$ nol serentak saat $p = 2$, sehingga syaratnya $p \neq 2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bentuk umum persamaan bidang $Ax + By + Cz + D = 0$ di ruang 3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi konversi bentuk di Bab 10 dan rumus jarak di Bab 11. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $0x + 0y = 0$ sebagai sebuah garis lurus tunggal, padahal solusinya adalah seluruh bidang Cartesius.</p>
  </details>

  <details>
  <summary><h3>B. Normalisasi koefisien bulat tanpa pecahan</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan umum yang memuat koefisien pecahan atau desimal menjadi bentuk koefisien bilangan bulat yang relatif prima dengan $A \ge 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menormalisasi bentuk umum $Ax + By + C = 0$ dengan mengalikan KPK penyebut dan membagi FPB koefisien.</p>
  <h4>Poin bahasan</h4><p>Konvensi standar bentuk umum/baku: $A, B, C \in \mathbb{Z}$, $\gcd(|A|, |B|, |C|) = 1$, dan $A > 0$ (atau $B > 0$ jika $A = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\frac{p_1}{q_1}x + \frac{p_2}{q_2}y + \frac{p_3}{q_3} = 0$, kalikan seluruh suku dengan $K = \text{KPK}(q_1, q_2, q_3)$, lalu bagi dengan $d = \gcd(|A'|, |B'|, |C'|)$ dan kalikan $-1$ jika $A' < 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ubah desimal ke pecahan; (2) kalikan kedua ruas dengan KPK semua penyebut; (3) jika suku $x$ bertanda negatif, kalikan seluruh persamaan dengan $-1$; (4) bagi semua koefisien dengan FPB-nya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Normalisasi $-\frac{2}{3}x + \frac{1}{2}y - \frac{5}{6} = 0$. KPK penyebut $(3, 2, 6) = 6$: kalikan $6$ menjadi $-4x + 3y - 5 = 0$. Kalikan $-1$ agar $A > 0$: $4x - 3y + 5 = 0$ ($\gcd(4,3,5) = 1$). Latihan: Nyatakan $0,5x - 1,25y + 2 = 0$ dalam bentuk umum bulat paling sederhana dengan $A > 0$. Kunci: kalikan $4$ menjadi $2x - 5y + 8 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Penyeragaman ini adalah konvensi penyajian; persamaan sebelum dinormalisasi tetap mewakili garis yang sama.</p>
  <h4>Keterkaitan</h4><p>Membuat hasil Bab 4.C, Bab 5.B, dan Bab 10.B seragam dan mudah diperiksa. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan suku konstanta $C$ dengan KPK penyebut, atau membagi $A$ dan $B$ dengan FPB tetapi membiarkan $C$ tidak dibagi.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan titik potong sumbu-x dan sumbu-y langsung dari Ax + By + C = 0</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus cepat kedua titik potong sumbu langsung dari $Ax + By + C = 0$ beserta syarat masing-masing koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik potong sumbu-$x$ $(-\frac{C}{A}, 0)$ dan titik potong sumbu-$y$ $(0, -\frac{C}{B})$ langsung dari bentuk umum.</p>
  <h4>Poin bahasan</h4><p>Titik potong sumbu-$x$ ada jika $A \neq 0$; titik potong sumbu-$y$ ada jika $B \neq 0$; keterkaitan dengan tanda $C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $Ax + By + C = 0$: titik potong sumbu-$x$ adalah $\left(-\frac{C}{A}, 0\right)$ ($A \neq 0$); titik potong sumbu-$y$ adalah $\left(0, -\frac{C}{B}\right)$ ($B \neq 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan konstanta $C$ berada di ruas kiri ($Ax + By + C = 0$); (2) untuk sumbu-$x$, tutup suku $By$ dan selesaikan $Ax + C = 0$; (3) untuk sumbu-$y$, tutup suku $Ax$ dan selesaikan $By + C = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $4x - 5y + 20 = 0$: tutup $-5y \Rightarrow 4x + 20 = 0 \Rightarrow x = -5$, titik potong sumbu-$x$ adalah $(-5, 0)$. Tutup $4x \Rightarrow -5y + 20 = 0 \Rightarrow y = 4$, titik potong sumbu-$y$ adalah $(0, 4)$. Latihan: Tentukan titik potong kedua sumbu untuk $3x + 6y - 18 = 0$. Kunci: sumbu-$x$ di $(6, 0)$, sumbu-$y$ di $(0, 3)$.</p>
  <h4>Batas Cakupan</h4><p>Jika $A = 0$, garis tidak memotong sumbu-$x$ (kecuali $y = 0$); jika $B = 0$, garis tidak memotong sumbu-$y$ (kecuali $x = 0$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metode gambar Bab 3.B ke bentuk umum dan menjadi dasar bentuk intersep di Bab 10.C. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai $-\frac{C}{A}$ saat persamaan masih berwujud $Ax + By = C$, sehingga tanda titik potongnya terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan kondisi garis melalui titik asal (0, 0) (C = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk umum $Ax + By = 0$ ketika konstanta $C = 0$ sebagai himpunan semua garis yang melewati titik pusat $(0, 0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa garis $Ax + By + C = 0$ melalui $(0, 0)$ jika dan hanya jika $C = 0$, serta menentukan parameter agar garis melalui titik asal.</p>
  <h4>Poin bahasan</h4><p>Substitusi $(0, 0)$ ke $Ax + By + C = 0$ menghasilkan $C = 0$; sifat proporsionalitas $y = -\frac{A}{B}x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis $Ax + By + C = 0$ melalui titik asal $(0, 0) \iff A(0) + B(0) + C = 0 \iff C = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uji atau tetapkan kondisi melalui $(0, 0)$; (2) samakan seluruh suku konstanta yang tidak mengandung $x$ maupun $y$ dengan $0$; (3) selesaikan persamaan untuk parameter yang dicari dan pastikan $A, B$ tidak ikut nol bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan nilai $k$ agar garis $(k + 1)x - 3y + (k^2 - 9) = 0$ melalui titik asal $(0, 0)$. Syaratnya konstanta $C = k^2 - 9 = 0 \Rightarrow k = 3$ atau $k = -3$. Untuk $k = 3$: $4x - 3y = 0$; untuk $k = -3$: $-2x - 3y = 0$ (keduanya valid karena $B = -3 \neq 0$). Latihan: Tentukan persamaan garis yang sejajar dengan $2x - 5y + 7 = 0$ dan melalui titik asal $(0, 0)$. Kunci: $2x - 5y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup garis lurus pada bidang; kurva lain yang melalui $(0, 0)$ dibahas di Buku 12 dan Buku 13.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan garis khusus $y = mx$ (Bab 3.D) dan perbandingan proporsional (Bab 15). Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis dengan $C = 0$ hanya ada satu ($y = x$), padahal semua garis $Ax + By = 0$ berpusat di $(0, 0)$.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan rasio koefisien A : B : C untuk dua garis yang sama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu garis geometri memiliki tak hingga persamaan umum yang ekuivalen lewat perkalian skalar tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah dua persamaan umum dengan angka tampak berbeda sebenarnya merepresentasikan garis yang tepat sama.</p>
  <h4>Poin bahasan</h4><p>Invariansi garis di bawah perkalian skalar $\lambda \neq 0$; rasio ekuivalen $A_1 : B_1 : C_1 = A_2 : B_2 : C_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua persamaan $A_1x + B_1y + C_1 = 0$ dan $A_2x + B_2y + C_2 = 0$ menyatakan garis yang sama jika $\frac{A_1}{A_2} = \frac{B_1}{B_2} = \frac{C_1}{C_2}$ (untuk koefisien penyebut tak nol; bila ada nol, koefisien pasangannya harus ikut nol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) pastikan kedua persamaan sama-sama dalam format $Ax + By + C = 0$; (2) hitung pengali $k = \frac{A_1}{A_2}$; (3) periksa apakah $B_1 = k B_2$ dan $C_1 = k C_2$; (4) jika semua cocok, kedua persamaan identik secara geometris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah $6x - 9y + 15 = 0$ dan $-4x + 6y - 10 = 0$ garis yang sama. Rasio $A$: $\frac{6}{-4} = -\frac{3}{2}$. Cek $B$: $\frac{-9}{6} = -\frac{3}{2}$. Cek $C$: $\frac{15}{-10} = -\frac{3}{2}$. Karena ketiga rasio sama, keduanya mewakili satu garis yang sama ($2x - 3y + 5 = 0$). Latihan: Tentukan nilai $a$ dan $b$ agar $ax + 10y - 15 = 0$ identik dengan $4x + by + 6 = 0$. Kunci: rasio dari suku $y$ atau $C$ adalah $\frac{-15}{6} = -\frac{5}{2}$, sehingga $a = 4(-\frac{5}{2}) = -10$ dan $10 = b(-\frac{5}{2}) \Rightarrow b = -4$.</p>
  <h4>Batas Cakupan</h4><p>Jika $A_1/A_2 = B_1/B_2 \neq C_1/C_2$, kedua garis sejajar terpisah (Bab 6.D).</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 6.D dan mempersiapkan pemahaman sistem bergantung pada Bab 17.C. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menguji rasio hanya pada $A$ dan $B$ tanpa menyamakan tanda ruas konstanta $C$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>F. Bentuk normal garis x cos(alpha) + y sin(alpha) = p sebagai pengantar jarak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bentuk normal Hesse dari persamaan garis lurus sebagai jembatan langsung menuju rumus jarak titik ke garis pada Bab 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah $Ax + By + C = 0$ ke bentuk normal $\frac{Ax + By + C}{\pm\sqrt{A^2+B^2}} = 0$ dan menafsirkan $p \ge 0$ sebagai jarak garis ke titik asal $(0, 0)$.</p>
  <h4>Poin bahasan</h4><p>Jarak tegak lurus dari $(0, 0)$ ke garis $p \ge 0$; sudut normal $\alpha$ yang dibentuk garis normal terhadap sumbu-$x$ positif; faktor pembagi normalisasi $\pm\sqrt{A^2 + B^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk normal: $x \cos\alpha + y \sin\alpha - p = 0$ dengan $p \ge 0$. Dari $Ax + By + C = 0$, bagi dengan $\pm\sqrt{A^2 + B^2}$ dengan tanda berlawanan terhadap $C$ (jika $C > 0$, bagi $-\sqrt{A^2+B^2}$; jika $C < 0$, bagi $+\sqrt{A^2+B^2}$; jika $C = 0$, pilih tanda sesuai $B > 0$), sehingga $p = \frac{|C|}{\sqrt{A^2 + B^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\sqrt{A^2 + B^2}$; (2) tentukan tanda pembagi berlawanan dengan tanda $C$ agar suku konstanta ruas kanan $p \ge 0$; (3) bagi seluruh koefisien; (4) baca $\cos\alpha, \sin\alpha$, dan jarak $p$ ke titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubah $3x + 4y - 10 = 0$ ke bentuk normal. Hitung $\sqrt{3^2 + 4^2} = 5$. Karena $C = -10 < 0$, bagi dengan $+5$: $\frac{3}{5}x + \frac{4}{5}y - 2 = 0$, atau $\frac{3}{5}x + \frac{4}{5}y = 2$. Jadi jarak garis ke titik asal adalah $p = 2$, dengan $\cos\alpha = \frac{3}{5}, \sin\alpha = \frac{4}{5}$. Latihan: Berapakah jarak garis $5x - 12y + 26 = 0$ ke titik asal $(0, 0)$ menggunakan bentuk normal? Kunci: $\sqrt{5^2 + (-12)^2} = 13$, bagi dengan $-13$: $-\frac{5}{13}x + \frac{12}{13}y = 2$, maka jaraknya $p = 2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan bentuk normal Hesse pada bidang 3D.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan langsung menjadi fondasi penurunan jarak titik sembarang $(x_0, y_0)$ ke garis pada Bab 11.A. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memilih tanda pembagi $\sqrt{A^2 + B^2}$ yang salah sehingga menghasilkan jarak $p < 0$ (padahal jarak $p$ harus tak negatif).</p>
  </details>

</details>
<details>
<summary><h2>Bab 10: Konversi Antarbentuk Persamaan Garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih kelancaran berpindah secara bolak-balik antara empat bentuk utama persamaan garis lurus: bentuk eksplisit $y = mx + c$, bentuk titik-gradien $y - y_1 = m(x - x_1)$, bentuk umum $Ax + By + C = 0$, dan bentuk intersep $\frac{x}{a} + \frac{y}{b} = 1$.</p>
  <details>
  <summary><h3>A. Mengubah Ax + By + C = 0 ke bentuk gradien-intersep y = mx + c</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi variabel $y$ secara aljabar dari bentuk umum $Ax + By + C = 0$ ketika $B \neq 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah persamaan umum apa pun dengan $B \neq 0$ menjadi $y = mx + c$ serta langsung membaca gradien dan titik potong sumbu-$y$.</p>
  <h4>Poin bahasan</h4><p>Isolasi $By = -Ax - C$; pembagian seluruh suku di kedua ruas dengan $B$; penanganan tanda ketika $B < 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $B \neq 0$: $Ax + By + C = 0 \iff y = \left(-\frac{A}{B}\right)x + \left(-\frac{C}{B}\right)$, sehingga $m = -\frac{A}{B}$ dan $c = -\frac{C}{B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) periksa $B \neq 0$; (2) pertahankan suku $By$ di ruas kiri, pindahkan $Ax$ dan $C$ ke ruas kanan dengan membalik tandanya; (3) bagi kedua suku di ruas kanan dengan $B$; (4) sederhanakan pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubah $5x - 4y + 12 = 0$ ke $y = mx + c$. Pindahkan suku: $-4y = -5x - 12$. Bagi dengan $-4$: $y = \frac{-5}{-4}x + \frac{-12}{-4} = \frac{5}{4}x + 3$. Jadi $m = \frac{5}{4}$ dan $c = 3$. Uji titik $(0, 3)$ pada bentuk awal: $5(0) - 4(3) + 12 = 0$ (benar). Latihan: Ubah $3x + 6y - 9 = 0$ ke bentuk $y = mx + c$. Kunci: $6y = -3x + 9 \Rightarrow y = -\frac{1}{2}x + \frac{3}{2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika $B = 0$ (garis vertikal $x = -\frac{C}{A}$ tidak memiliki bentuk $y = mx + c$).</p>
  <h4>Keterkaitan</h4><p>Menjadi operasi paling sering dipakai sebelum menggambar grafik (Bab 3.C) atau mencari sudut (Bab 12). Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Membagi hanya suku $-Ax$ dengan $B$ dan lupa membagi konstanta $-C$ dengan $B$.</p>
  </details>

  <details>
  <summary><h3>B. Mengubah y = mx + c berkoefisien pecahan ke bentuk umum bulat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan eksplisit yang memuat koefisien pecahan atau desimal menjadi bentuk umum $Ax + By + C = 0$ berkoefisien bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi $y = mx + c$ menjadi $Ax + By + C = 0$ ($A, B, C \in \mathbb{Z}, A > 0$) untuk kebutuhan rumus jarak dan determinan.</p>
  <h4>Poin bahasan</h4><p>Penghilangan penyebut lewat KPK; pemindahan seluruh suku ke satu ruas; penyesuaian tanda agar $A > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $y = \frac{p}{q}x + \frac{r}{s}$, kalikan dengan $K = \text{KPK}(q, s)$, lalu susun menjadi $\left(K\frac{p}{q}\right)x - Ky + \left(K\frac{r}{s}\right) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan KPK dari seluruh penyebut pecahan di ruas kanan; (2) kalikan kedua ruas (termasuk $y$) dengan KPK; (3) pindahkan semua suku ke satu sisi sehingga koefisien $x$ positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubah $y = -\frac{3}{4}x + \frac{5}{6}$ ke bentuk umum bulat. KPK dari $4$ dan $6$ adalah $12$: kalikan $12$ menjadi $12y = -9x + 10$. Pindahkan ke ruas kiri: $9x + 12y - 10 = 0$. Uji untuk $x = 2$: $y = -\frac{3}{2} + \frac{5}{6} = -\frac{2}{3}$; pada bentuk umum: $9(2) + 12(-\frac{2}{3}) - 10 = 18 - 8 - 10 = 0$ (benar). Latihan: Ubah $y = \frac{2}{5}x - \frac{3}{2}$ ke bentuk $Ax + By + C = 0$ ($A > 0$). Kunci: kalikan $10 \Rightarrow 10y = 4x - 15 \Rightarrow 4x - 10y - 15 = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk garis yang tidak bisa ditulis sebagai $y = mx + c$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input standar untuk rumus jarak Bab 11 dan uji rasio Bab 9.E. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Memindahkan suku ke ruas lain tanpa membalik tanda, atau mengalikan ruas kanan dengan KPK tanpa mengalikan $y$ di ruas kiri.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah bentuk titik-gradien atau umum ke bentuk intersep x/a + y/b = 1</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi persamaan garis yang tidak melalui $(0, 0)$ dan tidak sejajar sumbu ke bentuk intersep ganda $\frac{x}{a} + \frac{y}{b} = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah $Ax + By = C$ ($A, B, C \neq 0$) menjadi $\frac{x}{a} + \frac{y}{b} = 1$ dan langsung membaca koordinat potong kedua sumbu.</p>
  <h4>Poin bahasan</h4><p>Syarat $A \neq 0, B \neq 0, C \neq 0$; pembagian kedua ruas dengan $C$; penulisan $\frac{A}{C}x$ sebagai $\frac{x}{C/A}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Ax + By = C \iff \frac{x}{C/A} + \frac{y}{C/B} = 1$, sehingga $a = \frac{C}{A}$ adalah intersep-$x$ dan $b = \frac{C}{B}$ adalah intersep-$y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pindahkan konstanta ke ruas kanan menjadi $Ax + By = C$; (2) pastikan $C \neq 0$ (jika $C = 0$, garis melewati $(0,0)$ dan tidak punya bentuk intersep ini); (3) bagi kedua ruas dengan $C$; (4) ubah koefisien pecahan di pembilang menjadi pembagi di penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubah $3x - 4y - 24 = 0$ ke bentuk intersep. Tulis $3x - 4y = 24$, bagi dengan $24$: $\frac{3x}{24} - \frac{4y}{24} = 1 \Rightarrow \frac{x}{8} + \frac{y}{-6} = 1$. Dari sini langsung terbaca titik potong sumbu-$x$ $(8, 0)$ dan sumbu-$y$ $(0, -6)$. Latihan: Nyatakan $2x + 5y = 20$ dalam bentuk intersep $\frac{x}{a} + \frac{y}{b} = 1$. Kunci: $\frac{x}{10} + \frac{y}{4} = 1$ ($a = 10, b = 4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat diterapkan pada garis yang melalui $(0, 0)$, garis horizontal ($A=0$), atau garis vertikal ($B=0$).</p>
  <h4>Keterkaitan</h4><p>Melengkapi bentuk intersep dari Bab 5.C dan memudahkan pembacaan cepat luas segitiga dengan sumbu koordinat. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil $a = \frac{A}{C}$ (terbalik) alih-alih $a = \frac{C}{A}$ saat memindahkan koefisien ke penyebut.</p>
  </details>

  <details>
  <summary><h3>D. Memilih bentuk persamaan paling efisien sesuai konteks soal</h3></summary>
  <p><strong>Catatan:</strong> Membimbing pengambilan keputusan strategis dalam memilih bentuk persamaan awal sebelum melakukan perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih bentuk persamaan garis yang paling cepat dan minim risiko salah hitung sesuai informasi yang tersedia pada soal.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan: (1) diketahui $m$ dan $(0, c)$ $\to y = mx + c$; (2) diketahui $m$ dan $(x_1, y_1)$ $\to y - y_1 = m(x - x_1)$; (3) diketahui $(a, 0)$ dan $(0, b)$ $\to \frac{x}{a} + \frac{y}{b} = 1$; (4) butuh jarak titik ke garis atau garis sejajar/tegak lurus $\to Ax + By + C = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bentuk menyimpan informasi geometris eksplisit berbeda: $(m, c)$ pada eksplisit, $(x_1, y_1, m)$ pada titik-gradien, $(a, b)$ pada intersep, dan vektor normal $(A, B)$ pada bentuk umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pilih: (1) inventarisasi data yang diketahui; (2) pilih bentuk yang parameternya langsung cocok dengan data tersebut; (3) susun persamaan; (4) konversi di akhir hanya jika soal meminta format tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencari persamaan garis sejajar $4x - 7y + 9 = 0$ melalui $(2, -1)$, memakai bentuk umum jauh lebih cepat ($4x - 7y = 4(2) - 7(-1) = 15$) daripada mengubah ke $y = \frac{4}{7}x + \frac{9}{7}$ yang memunculkan pecahan. Latihan: Bentuk manakah yang paling efisien untuk menentukan garis yang memotong sumbu-$x$ di $(5,0)$ dan sumbu-$y$ di $(0, -2)$? Kunci: Bentuk intersep $\frac{x}{5} + \frac{y}{-2} = 1 \iff 2x - 5y = 10$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai panduan efisiensi aljabar; secara matematis semua bentuk yang valid adalah ekuivalen.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh bentuk dari Bab 1, 4, 5, dan 9 sebelum masuk ke topik analitik lanjutan di Bab 11–12. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Selalu memaksakan konversi ke $y = mx + c$ untuk setiap soal meskipun data awal sudah cocok untuk bentuk umum atau intersep.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi ekuivalensi dua persamaan berbeda melalui titik uji</h3></summary>
  <p><strong>Catatan:</strong> Memastikan bahwa hasil konversi antarbentuk persamaan tidak mengubah himpunan titik yang dilalui garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ekuivalensi dua bentuk persamaan garis dengan menguji dua titik berbeda serta memeriksa kesamaan rasio/gradien.</p>
  <h4>Poin bahasan</h4><p>Prinsip penentuan tunggal garis oleh dua titik berbeda: jika dua persamaan linear sama-sama dipenuhi oleh dua titik berbeda $P$ dan $Q$, maka keduanya pasti mewakili garis yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis $L_1$ dan $L_2$ ekuivalen jika $\exists P \neq Q$ dengan $P, Q \in L_1$ dan $P, Q \in L_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) pilih dua nilai $x$ mudah dari persamaan awal (misal $x = 0$ dan $x = k$) untuk mendapat dua titik $P$ dan $Q$; (2) substitusikan $P$ dan $Q$ ke persamaan hasil konversi; (3) jika kedua substitusi bernilai benar, konversi dipastikan bebas galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah mengubah $y - 3 = \frac{2}{3}(x + 3)$ menjadi $2x - 3y + 15 = 0$, ambil dua titik dari persamaan awal: saat $x = -3 \Rightarrow y = 3$, titik $(-3, 3)$; saat $x = 0 \Rightarrow y = 5$, titik $(0, 5)$. Uji ke hasil konversi: $2(-3) - 3(3) + 15 = 0$ (benar) dan $2(0) - 3(5) + 15 = 0$ (benar). Latihan: Buktikan bahwa $y + 2 = -\frac{1}{2}(x - 4)$ ekuivalen dengan $x + 2y = 0$. Kunci: titik $(4, -2)$ dan $(0, 0)$ memenuhi kedua persamaan ($4 + 2(-2) = 0$ dan $0 + 0 = 0$).</p>
  <h4>Batas Cakupan</h4><p>Menguji hanya satu titik tidak cukup karena dua garis yang berpotongan juga berbagi satu titik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebagai kebiasaan kendali mutu aljabar di seluruh buku. Sumber: Kemendikbudristek (2022), Matematika SMP/MTs Kelas VIII.</p>
  <h4>Kesalahan umum</h4><p>Menguji ekuivalensi hanya dengan satu titik potong sumbu, padahal kesalahan gradien bisa lolos jika hanya satu titik yang diuji.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Jarak Titik ke Garis dan Jarak Dua Garis Sejajar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan jarak terpendek (tegak lurus) dari sebuah titik ke garis lurus secara aljabar, jarak antara dua garis sejajar, persamaan garis bagi sudut, serta penerapannya pada tinggi segitiga.</p>
  <details>
  <summary><h3>A. Penurunan rumus jarak titik (x0, y0) ke garis Ax + By + C = 0</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jarak tegak lurus $d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$ secara aljabar melalui proyeksi tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus jarak titik ke garis dengan menggabungkan garis tegak lurus dan jarak dua titik.</p>
  <h4>Poin bahasan</h4><p>Titik $P(x_0, y_0)$; garis $L: Ax + By + C = 0$; kaki proyeksi $P'(x', y')$ dengan $x' = x_0 + tA, y' = y_0 + tB$; penyelesaian parameter $t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\overrightarrow{PP'} \perp L$, maka $x' = x_0 + tA$ dan $y' = y_0 + tB$. Substitusi ke $Ax' + By' + C = 0$ memberi $A(x_0 + tA) + B(y_0 + tB) + C = 0 \Rightarrow t = -\frac{Ax_0 + By_0 + C}{A^2 + B^2}$. Jarak $d = |PP'| = \sqrt{(tA)^2 + (tB)^2} = |t|\sqrt{A^2 + B^2} = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) tulis persamaan parametrik garis tegak lurus dari $P(x_0, y_0)$ searah normal $(A, B)$; (2) potongkan dengan $L$ untuk mencari parameter $t$; (3) hitung panjang vektor $t(A, B)$ untuk memperoleh rumus final.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi rumus pada $P(5, 1)$ ke $x + 2y - 2 = 0$ (dari Bab 8.E, di mana $P'(4, -1)$). Jarak langsung via dua titik: $\sqrt{(5-4)^2 + (1-(-1))^2} = \sqrt{1 + 4} = \sqrt{5}$. Pakai rumus: $\frac{|1(5) + 2(1) - 2|}{\sqrt{1^2 + 2^2}} = \frac{5}{\sqrt{5}} = \sqrt{5}$ (identik!). Latihan: Jelaskan mengapa hasil jarak bernilai $0$ jika $(x_0, y_0)$ berada pada garis $L$. Kunci: Karena $Ax_0 + By_0 + C = 0$ sehingga pembilangnya $0$.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini khusus pada bidang 2D; jarak titik ke garis atau bidang 3D menggunakan hasil kali silang/normal 3D pada Geometri Ruang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8.E dan Bab 9.F menjadi rumus praktis di Bab 11.B–11.F, serta menjadi prasyarat uji kedudukan garis terhadap lingkaran di Buku 12. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan tanda nilai mutlak pada pembilang sehingga memperoleh jarak negatif.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung jarak titik ke garis dengan nilai mutlak</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan langsung rumus $d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$ termasuk merasionalkan penyebut akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak eksak titik $(x_0, y_0)$ ke garis yang diberikan dalam bentuk umum, bentuk eksplisit, maupun bentuk intersep.</p>
  <h4>Poin bahasan</h4><p>Konversi ke bentuk $Ax + By + C = 0$ sebelum substitusi; peran tanda nilai mutlak $|\cdot|$; perasionalan bentuk $\frac{k}{\sqrt{n}} = \frac{k\sqrt{n}}{n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$d = \frac{|Ax_0 + By_0 + C|}{\sqrt{A^2 + B^2}}$ dengan syarat persamaan telah berwujud $Ax + By + C = 0$ ($A^2 + B^2 > 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ubah persamaan garis ke bentuk $Ax + By + C = 0$ (pastikan $C$ di ruas kiri); (2) substitusikan $(x_0, y_0)$ ke dalam pembilang dan ambil nilai mutlaknya; (3) hitung $\sqrt{A^2 + B^2}$ sebagai penyebut; (4) rasionalkan penyebut bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung jarak titik $P(-2, 3)$ ke garis $y = \frac{3}{4}x - 2$. Ubah ke bentuk umum bulat: $4y = 3x - 8 \Rightarrow 3x - 4y - 8 = 0$ ($A=3, B=-4, C=-8$). Maka $d = \frac{|3(-2) + (-4)(3) - 8|}{\sqrt{3^2 + (-4)^2}} = \frac{|-6 - 12 - 8|}{\sqrt{25}} = \frac{|-26|}{5} = \frac{26}{5} = 5,2$. Latihan: Hitung jarak titik $(1, -4)$ ke garis $5x + 12y + 4 = 0$. Kunci: $d = \frac{|5(1) + 12(-4) + 4|}{\sqrt{25 + 144}} = \frac{|-39|}{13} = 3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membedakan jarak bertanda (*directed distance*); jarak selalu tak negatif ($d \ge 0$).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk jarak dua garis sejajar (Bab 11.D) dan garis singgung lingkaran di Buku 12. Sumber: Kindle (1950), Schaum's Outline of Analytic Geometry, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai nilai $C$ dari bentuk $Ax + By = C$ tanpa memindahkannya ke ruas kiri (tanda $C$ keliru saat dijumlahkan dengan $Ax_0 + By_0$).</p>
  </details>

  <details>
  <summary><h3>C. Jarak titik ke garis vertikal x = h dan horizontal y = k</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perhitungan jarak titik $(x_0, y_0)$ ke garis sejajar sumbu koordinat tanpa perlu akar kuadrat yang rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak titik $(x_0, y_0)$ ke $x = h$ sebagai $|x_0 - h|$ dan ke $y = k$ sebagai $|y_0 - k|$ serta memverifikasi kecocokannya dengan rumus umum.</p>
  <h4>Poin bahasan</h4><p>Garis vertikal $x - h = 0$ ($A=1, B=0, C=-h$); garis horizontal $y - k = 0$ ($A=0, B=1, C=-k$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak $(x_0, y_0)$ ke $x = h$ adalah $d = |x_0 - h|$; jarak ke $y = k$ adalah $d = |y_0 - k|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) jika garis berbentuk $x = h$, ambil selisih mutlak absis $|x_0 - h|$; (2) jika garis berbentuk $y = k$, ambil selisih mutlak ordinat $|y_0 - k|$; (3) tidak perlu menghitung komponen koordinat yang sejajar garis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jarak titik $(-3, 7)$ ke garis $x = 4$ adalah $|-3 - 4| = 7$. Jarak titik yang sama ke garis $y = -2$ adalah $|7 - (-2)| = 9$. Latihan: Tentukan jarak titik $(6, -5)$ ke garis $2y + 8 = 0$. Kunci: $y = -4$, maka $d = |-5 - (-4)| = 1$.</p>
  <h4>Batas Cakupan</h4><p>Khusus garis vertikal dan horizontal pada bidang koordinat 2D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.D–2.E dan Bab 11.B. Sumber: Abramson (2021), College Algebra 2e, Bab 2.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai ordinat $y_0$ saat menghitung jarak ke garis vertikal $x = h$, atau lupa mengambil nilai mutlak saat $x_0 < h$.</p>
  </details>

  <details>
  <summary><h3>D. Jarak antara dua garis sejajar |C2 - C1|/sqrt(A^2 + B^2)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus jarak tegak lurus antara dua garis sejajar dengan menyamakan koefisien $(A, B)$ terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak antara dua garis sejajar secara tepat, termasuk ketika kedua persamaan memiliki koefisien $(A, B)$ yang merupakan kelipatan satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak rumus: koefisien $A$ dan $B$ pada kedua persamaan harus **identik persis** ($Ax + By + C_1 = 0$ dan $Ax + By + C_2 = 0$); alternatif metode titik sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $L_1: Ax + By + C_1 = 0$ dan $L_2: Ax + By + C_2 = 0$, jaraknya adalah $d = \frac{|C_2 - C_1|}{\sqrt{A^2 + B^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan kedua garis sejajar; (2) samakan koefisien $x$ dan $y$ keduanya menjadi $A$ dan $B$ yang identik dengan mengalikan/membagi salah satu persamaan; (3) masukkan $C_1, C_2, A, B$ ke $d = \frac{|C_2 - C_1|}{\sqrt{A^2 + B^2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung jarak antara $L_1: 3x - 4y + 5 = 0$ dan $L_2: 6x - 8y - 10 = 0$. Bagi $L_2$ dengan $2$ agar koefisien $(A, B)$ sama: $3x - 4y - 5 = 0$ ($C_2 = -5$). Kini $A = 3, B = -4, C_1 = 5, C_2 = -5$. Maka $d = \frac{|-5 - 5|}{\sqrt{3^2 + (-4)^2}} = \frac{10}{5} = 2$. Latihan: Tentukan jarak antara garis $y = 2x + 3$ dan $y = 2x - 7$. Kunci: ubah menjadi $2x - y + 3 = 0$ dan $2x - y - 7 = 0$, sehingga $d = \frac{|-7 - 3|}{\sqrt{2^2 + (-1)^2}} = \frac{10}{\sqrt{5}} = 2\sqrt{5}$.</p>
  <h4>Batas Cakupan</h4><p>Jika dua garis tidak sejajar, jarak minimumnya adalah $0$ (karena berpotongan); rumus ini tidak berlaku.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan aplikasi kesejajaran dari Bab 6.E. Sumber: Kindle (1950), Schaum's Outline of Analytic Geometry, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan $C_1 = 5$ dan $C_2 = -10$ tanpa menyamakan koefisien $(3, -4)$ dan $(6, -8)$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan persamaan garis bagi sudut antara dua garis berpotongan</h3></summary>
  <p><strong>Catatan:</strong> Mencari tempat kedudukan titik-titik yang berjarak sama dari dua garis berpotongan menggunakan persamaan $d_1 = d_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kedua persamaan garis bagi sudut (*angle bisectors*) antara dua garis berpotongan dan membuktikan bahwa kedua garis bagi tersebut saling tegak lurus.</p>
  <h4>Poin bahasan</h4><p>Sifat garis bagi sudut: jarak setiap titik $(x, y)$ pada garis bagi ke $L_1$ sama dengan jaraknya ke $L_2$; kedua garis bagi (sudut lancip dan tumpul) saling tegak lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $L_1: A_1x + B_1y + C_1 = 0$ dan $L_2: A_2x + B_2y + C_2 = 0$, persamaan kedua garis baginya adalah $\frac{A_1x + B_1y + C_1}{\sqrt{A_1^2 + B_1^2}} = \pm \frac{A_2x + B_2y + C_2}{\sqrt{A_2^2 + B_2^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis $L_1$ dan $L_2$ dalam bentuk umum; (2) samakan jarak $\frac{|L_1|}{\sqrt{A_1^2+B_1^2}} = \frac{|L_2|}{\sqrt{A_2^2+B_2^2}}$; (3) pecah menjadi kasus tanda $+$ dan tanda $-$; (4) sederhanakan kedua persamaan dan cek ketegaklurusannya ($A'_1 A'_2 + B'_1 B'_2 = 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cari garis bagi sudut antara $L_1: 3x + 4y - 12 = 0$ dan $L_2: 5x - 12y + 6 = 0$. Penyebutnya $\sqrt{3^2+4^2} = 5$ dan $\sqrt{5^2+(-12)^2} = 13$. Persamaan: $\frac{3x+4y-12}{5} = \pm \frac{5x-12y+6}{13}$. Kasus ($+$): $13(3x+4y-12) = 5(5x-12y+6) \Rightarrow 39x+52y-156 = 25x-60y+30 \Rightarrow 14x + 112y - 186 = 0 \iff 7x + 56y - 93 = 0$. Kasus ($-$): $39x+52y-156 = -25x+60y-30 \Rightarrow 64x - 8y - 126 = 0 \iff 32x - 4y - 63 = 0$. Cek ortogonalitas: $7(32) + 56(-4) = 224 - 224 = 0$ (tegak lurus!). Latihan: Tentukan kedua garis bagi sudut antara $x - y = 0$ dan $x + y = 0$. Kunci: $\frac{x-y}{\sqrt{2}} = \pm\frac{x+y}{\sqrt{2}}$, menghasilkan $y = 0$ dan $x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penentuan mana yang membagi sudut lancip vs sudut tumpul secara terpisah kecuali melalui uji gradien/sudut (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung rumus jarak titik ke garis (Bab 11.B) yang memperkaya analisis geometri analitik lanjut. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hanya tanda positif saja sehingga kehilangan salah satu dari dua garis bagi sudut.</p>
  </details>

  <details>
  <summary><h3>F. Aplikasi jarak titik ke garis pada tinggi segitiga koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang garis tinggi (*altitude*) segitiga pada bidang koordinat memakai rumus jarak titik ke garis, lalu memverifikasi luasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan panjang garis tinggi dari suatu titik sudut segitiga ke sisi di hadapannya serta menghitung luas segitiga koordinat.</p>
  <h4>Poin bahasan</h4><p>Sisi alas $AB$ sebagai garis lurus; titik sudut $C$ sebagai titik luar; tinggi $h_C = d(C, L_{AB})$; luas segitiga $\frac{1}{2} \cdot |AB| \cdot h_C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas $\triangle ABC = \frac{1}{2} \cdot \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2} \cdot \frac{|Ax_C + By_C + C|}{\sqrt{A^2 + B^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) susun persamaan garis $L_{AB}$ dalam bentuk umum $Ax + By + C = 0$ (Bab 5); (2) hitung panjang alas $|AB|$; (3) hitung tinggi $h_C$ menggunakan jarak $C$ ke $L_{AB}$; (4) hitung luas $\frac{1}{2} |AB| h_C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan $A(1, 1)$, $B(5, 4)$, dan $C(2, 7)$. Panjang alas $|AB| = \sqrt{(5-1)^2 + (4-1)^2} = 5$. Persamaan $L_{AB}$: $m = \frac{3}{4} \Rightarrow 3x - 4y + 1 = 0$. Tinggi dari $C(2, 7)$: $h_C = \frac{|3(2) - 4(7) + 1|}{5} = \frac{|-21|}{5} = 4,2$. Luas $\triangle ABC = \frac{1}{2}(5)(4,2) = 10,5$ satuan luas. Latihan: Tentukan tinggi segitiga $P(0,0), Q(6,0), R(4,5)$ yang ditarik dari titik $R$ ke sisi $PQ$. Kunci: sisi $PQ$ adalah garis $y = 0$, sehingga $h_R = |5 - 0| = 5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan rumus luas *shoelace* sebagai bahasan utama agar tetap berfokus pada aplikasi jarak titik ke garis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan sintesis jarak dua titik (Buku 10) dan persamaan garis (Buku 11). Sumber: Kindle (1950), Schaum's Outline of Analytic Geometry, Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang sisi miring $AC$ atau $BC$ sebagai tinggi segitiga alih-alih jarak tegak lurus $d(C, L_{AB})$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Sudut Kemiringan dan Sudut Antara Dua Garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan trigonometri antara gradien dan sudut inklinasi garis terhadap sumbu-$x$ positif, serta rumus tangen sudut antara dua garis yang berpotongan.</p>
  <details>
  <summary><h3>A. Hubungan gradien dengan tangen sudut kemiringan (m = tan alpha)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kemiringan $m = \frac{\Delta y}{\Delta x}$ pada segitiga siku-siku dengan rasio tangen sudut inklinasi $\alpha$ terhadap arah positif sumbu-$x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan definisi sudut inklinasi $\alpha \in [0^\circ, 180^\circ)$ dan membuktikan bahwa $m = \tan \alpha$ untuk $\alpha \neq 90^\circ$.</p>
  <h4>Poin bahasan</h4><p>Sudut inklinasi $\alpha$: sudut berlawanan arah jarum jam dari sumbu-$x$ positif ke garis ($0^\circ \le \alpha < 180^\circ$); untuk $0^\circ < \alpha < 90^\circ$ berlaku $m > 0$; untuk $90^\circ < \alpha < 180^\circ$ berlaku $m < 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$m = \tan \alpha$ untuk $\alpha \in [0^\circ, 180^\circ) \setminus \{90^\circ\}$. Pada $\alpha = 90^\circ$, $\tan 90^\circ$ tak terdefinisi (sesuai garis vertikal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pahami rentang baku sudut inklinasi $0^\circ \le \alpha < 180^\circ$; (2) jika sudut inklinasi $\alpha$ diketahui, hitung $m = \tan \alpha$; (3) perhatikan sudut tumpul $\alpha = 180^\circ - \beta$ menghasilkan $m = -\tan \beta < 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis dengan sudut inklinasi $\alpha = 60^\circ$ memiliki $m = \tan 60^\circ = \sqrt{3}$. Garis dengan $\alpha = 135^\circ$ memiliki $m = \tan 135^\circ = -\tan 45^\circ = -1$. Latihan: Tentukan persamaan garis yang melalui $(2, 1)$ dengan sudut inklinasi $45^\circ$. Kunci: $m = \tan 45^\circ = 1$, maka $y - 1 = 1(x - 2) \Rightarrow y = x - 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas grafik fungsi trigonometri maupun persamaan trigonometri umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari gradien aljabar (Bab 2) menuju sudut antar-dua-garis (Bab 12.C). Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sudut dari sumbu-$y$ atau mengambil sudut searah jarum jam sehingga tanda $m$ menjadi terbalik.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan sudut kemiringan garis dari persamaannya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut inklinasi $\alpha \in [0^\circ, 180^\circ)$ dari sebuah persamaan garis lurus melalui $\arctan(m)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sudut inklinasi eksak (untuk sudut istimewa) maupun pendekatan derajat dari persamaan $y = mx + c$ atau $Ax + By + C = 0$.</p>
  <h4>Poin bahasan</h4><p>Fungsi balikan $\arctan(m)$; penyesuaian kuadran ketika $m < 0$: karena kalkulator memberi $\arctan(m) \in (-90^\circ, 0^\circ)$, sudut inklinasi sebenarnya adalah $180^\circ + \arctan(m)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $m \ge 0$, $\alpha = \arctan(m) \in [0^\circ, 90^\circ)$. Jika $m < 0$, $\alpha = 180^\circ + \arctan(m) \in (90^\circ, 180^\circ)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cari gradien $m$ dari persamaan garis; (2) jika $m$ tak terdefinisi, langsung tetapkan $\alpha = 90^\circ$; (3) jika $m \ge 0$, hitung $\alpha = \arctan(m)$; (4) jika $m < 0$, hitung $\alpha = 180^\circ - \arctan(|m|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan sudut inklinasi garis $x + \sqrt{3}y - 6 = 0$. Gradiennya $m = -\frac{1}{\sqrt{3}}$. Karena $\arctan(\frac{1}{\sqrt{3}}) = 30^\circ$ dan $m < 0$, maka $\alpha = 180^\circ - 30^\circ = 150^\circ$. Latihan: Tentukan sudut inklinasi garis $y = \sqrt{3}x + 5$. Kunci: $m = \sqrt{3} > 0 \Rightarrow \alpha = \arctan(\sqrt{3}) = 60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Untuk nilai $m$ non-istimewa cukup dinyatakan dalam bentuk eksak $\arctan(m)$ atau aproksimasi dua desimal.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis sudut selisih $\alpha_2 - \alpha_1$ pada Bab 12.C. Sumber: Kindle (1950), Schaum's Outline of Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan sudut inklinasi negatif seperti $-30^\circ$ untuk $m = -\frac{1}{\sqrt{3}}$ alih-alih $150^\circ$.</p>
  </details>

  <details>
  <summary><h3>C. Rumus sudut lancip antara dua garis tan(theta) = |(m2 - m1)/(1 + m1m2)|</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus tangen sudut antara dua garis berpotongan yang keduanya non-vertikal dan tidak saling tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar sudut lancip $\theta$ antara dua garis $L_1$ dan $L_2$ menggunakan gradien masing-masing.</p>
  <h4>Poin bahasan</h4><p>Sudut berarah $\theta = \alpha_2 - \alpha_1$ dan identitas $\tan(\alpha_2 - \alpha_1) = \frac{\tan\alpha_2 - \tan\alpha_1}{1 + \tan\alpha_1\tan\alpha_2}$; nilai mutlak untuk memperoleh sudut lancip ($0^\circ < \theta < 90^\circ$); syarat $1 + m_1 m_2 \neq 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tan\theta = \left|\frac{m_2 - m_1}{1 + m_1 m_2}\right|$ dengan $m_1 m_2 \neq -1$. Jika $m_1 m_2 = -1$, penyebut $0$ menandakan $\theta = 90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan $m_1$ dan $m_2$; (2) cek apakah $m_1 m_2 = -1$ (jika ya, langsung $\theta = 90^\circ$) atau $m_1 = m_2$ ($\theta = 0^\circ$); (3) hitung $\tan\theta = \left|\frac{m_2 - m_1}{1 + m_1 m_2}\right|$; (4) tentukan $\theta = \arctan(\dots)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung sudut lancip antara $L_1: y = \frac{1}{2}x + 1$ ($m_1 = \frac{1}{2}$) dan $L_2: y = 3x - 4$ ($m_2 = 3$). Hitung $\tan\theta = \left|\frac{3 - 1/2}{1 + (1/2)(3)}\right| = \left|\frac{5/2}{5/2}\right| = 1$. Maka $\theta = \arctan(1) = 45^\circ$. Latihan: Tentukan tangen sudut lancip antara $2x - y = 3$ ($m_1 = 2$) dan $x + 3y = 6$ ($m_2 = -\frac{1}{3}$). Kunci: $\tan\theta = \left|\frac{-1/3 - 2}{1 + 2(-1/3)}\right| = \left|\frac{-7/3}{1/3}\right| = 7$, sehingga $\theta = \arctan(7) \approx 81,87^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini tidak berlaku jika salah satu garis vertikal (dibahas di Bab 12.D).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi syarat sejajar ($\theta = 0^\circ$) dan tegak lurus ($\theta = 90^\circ$) dari Bab 6 dan Bab 7. Sumber: Fuller & Tarwater (1992), Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda mutlak sehingga memperoleh nilai $\tan\theta$ negatif (sudut tumpul $180^\circ - \theta$) padahal yang ditanyakan adalah sudut lancip.</p>
  </details>

  <details>
  <summary><h3>D. Menangani kasus salah satu garis vertikal (x = h) pada sudut dua garis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan sudut lancip antara garis vertikal $x = h$ dan garis miring $y = mx + c$ yang tidak bisa dihitung dengan rumus $m_1, m_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut lancip antara $x = h$ dan garis miring bergradien $m$ melalui $\tan\theta = \frac{1}{|m|}$ atau komplemen sudut inklinasi $|90^\circ - \alpha|$.</p>
  <h4>Poin bahasan</h4><p>Sudut antara sumbu vertikal ($\alpha_1 = 90^\circ$) dan garis miring ($\alpha_2$); identitas $\tan(90^\circ - \alpha_2) = \cot\alpha_2 = \frac{1}{m}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut lancip $\theta$ antara garis vertikal $x = h$ dan garis bergradien $m \neq 0$ memenuhi $\tan\theta = \frac{1}{|m|}$ (atau $\theta = |90^\circ - \alpha|$). Jika $m = 0$, $\theta = 90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) jika salah satu garis vertikal ($B = 0$), jangan masukkan ke $\frac{m_2-m_1}{1+m_1m_2}$; (2) cari gradien $m$ dari garis miringnya; (3) jika $m = 0$, $\theta = 90^\circ$; jika $m \neq 0$, hitung $\theta = \arctan\left(\frac{1}{|m|}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan sudut lancip antara $x = 3$ dan $y = \sqrt{3}x - 2$. Garis kedua memiliki $m = \sqrt{3}$ ($\alpha = 60^\circ$). Maka $\tan\theta = \frac{1}{\sqrt{3}} \Rightarrow \theta = 30^\circ$ (cocok dengan $|90^\circ - 60^\circ| = 30^\circ$). Latihan: Berapakah sudut lancip antara $x = -5$ dan $x + y = 4$? Kunci: garis kedua bergradien $m = -1$, maka $\tan\theta = \frac{1}{|-1|} = 1 \Rightarrow \theta = 45^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Dua garis vertikal memiliki sudut $0^\circ$ (sejajar atau berimpit).</p>
  <h4>Keterkaitan</h4><p>Menutup celah kasus tepi pada Bab 12.C. Sumber: Kindle (1950), Schaum's Outline of Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut antara garis vertikal dan garis miring tak terdefinisi hanya karena gradien garis vertikal tak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan persamaan garis yang membentuk sudut tertentu terhadap garis lain</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah kebalikan: menyusun persamaan dua kemungkinan garis melalui $(x_1, y_1)$ yang membentuk sudut $\theta$ terhadap garis acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan nilai mutlak $\left|\frac{m - m_1}{1 + m m_1}\right| = \tan\theta$ untuk menemukan dua gradien yang memenuhi dan menyusun persamaannya.</p>
  <h4>Poin bahasan</h4><p>Keberadaan dua garis solusi (simetris di kiri dan kanan garis acuan terhadap sudut $\theta$); pemecahan tanda $\pm \tan\theta$; pemeriksaan hasil $m$ tak terhingga jika $1 + m m_1$ menghasilkan penyebut nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $\frac{m - m_1}{1 + m m_1} = \pm \tan\theta$, diperoleh dua nilai $m$: $m_a = \frac{m_1 + \tan\theta}{1 - m_1 \tan\theta}$ dan $m_b = \frac{m_1 - \tan\theta}{1 + m_1 \tan\theta}$ (jika penyebut $0$, garis solusinya vertikal $x = x_1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ambil gradien garis acuan $m_1$ dan nilai $k = \tan\theta$; (2) selesaikan $\frac{m - m_1}{1 + m m_1} = k$ dan $\frac{m - m_1}{1 + m m_1} = -k$; (3) jika salah satu menghasilkan persamaan kontradiktif seperti $1 = 0$ (pembagi $m$ nol), solusinya adalah garis vertikal $x = x_1$; (4) susun persamaan garis melalui $(x_1, y_1)$ untuk masing-masing solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan persamaan garis melalui $(1, 2)$ yang membentuk sudut $45^\circ$ dengan garis $y = 2x + 3$ ($m_1 = 2, \tan 45^\circ = 1$). Kasus ($+$): $\frac{m - 2}{1 + 2m} = 1 \Rightarrow m - 2 = 1 + 2m \Rightarrow m = -3$, persamaannya $y - 2 = -3(x - 1) \Rightarrow y = -3x + 5$. Kasus ($-$): $\frac{m - 2}{1 + 2m} = -1 \Rightarrow m - 2 = -1 - 2m \Rightarrow 3m = 1 \Rightarrow m = \frac{1}{3}$, persamaannya $y - 2 = \frac{1}{3}(x - 1) \Rightarrow x - 3y + 5 = 0$. Latihan: Tentukan gradien garis-garis yang membentuk sudut $45^\circ$ terhadap garis $y = x$. Kunci: $m_1 = 1$, Kasus ($+$): $\frac{m-1}{1+m} = 1 \Rightarrow -1 = 1$ (garis vertikal!); Kasus ($-$): $\frac{m-1}{1+m} = -1 \Rightarrow m - 1 = -1 - m \Rightarrow m = 0$ (garis horizontal).</p>
  <h4>Batas Cakupan</h4><p>Jika $\theta = 0^\circ$ atau $90^\circ$, hanya ada satu arah solusi (gunakan Bab 6 atau Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan menggabungkan Bab 4 dan Bab 12.C. Sumber: Kindle (1950), Schaum's Outline of Analytic Geometry, Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil satu kasus tanda ($+\tan\theta$) sehingga kehilangan garis kedua yang juga membentuk sudut $\theta$ di sisi sebaliknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pertidaksamaan Linear Dua Variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pertidaksamaan linear dua variabel sebagai perluasan persamaan garis lurus menjadi pembagi bidang (setengah-bidang), mulai dari bentuk baku, garis batas penuh/putus-putus, hingga uji keanggotaan titik.</p>
  <details>
  <summary><h3>A. Pengertian dan bentuk baku pertidaksamaan linear dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pertidaksamaan linear dua variabel dan empat relasi ketaksamaannya ($<, >, \le, \ge$) serta garis batasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pertidaksamaan linear dua variabel dalam bentuk umum maupun eksplisit serta membedakannya dari persamaan garis.</p>
  <h4>Poin bahasan</h4><p>Bentuk $Ax + By + C < 0$, $\le 0$, $> 0$, $\ge 0$ dengan $(A, B) \neq (0, 0)$; konsep garis batas (*boundary line*) $Ax + By + C = 0$ yang membagi bidang Cartesius menjadi dua setengah-bidang (*half-planes*).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis $Ax + By + C = 0$ mempartisi $\mathbb{R}^2$ menjadi tiga himpunan saling lepas: garis itu sendiri, setengah-bidang $Ax + By + C > 0$, dan setengah-bidang $Ax + By + C < 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi: (1) pastikan derajat $x$ dan $y$ maksimum $1$ dan tidak ada suku $xy$; (2) kenali tanda ketaksamaan ($<, >, \le, \ge$); (3) tulis persamaan garis batasnya dengan mengganti tanda ketaksamaan menjadi $=$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $2x + 3y \le 12$, pertidaksamaan ini linear dua variabel dengan garis batas $2x + 3y = 12$. Sebaliknya, $x^2 + y > 4$ bukan pertidaksamaan linear karena memuat $x^2$. Latihan: Tentukan persamaan garis batas dari $y > -3x + 5$ dan $4x - y \ge 8$. Kunci: berturut-turut $y = -3x + 5$ dan $4x - y = 8$.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas cara mengarsir daerah penyelesaian pada grafik (dibahas pada Bab 14).</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep persamaan garis (Bab 9) menjadi himpunan daerah pada bidang; dasar Bab 14 dan Bab 18.D. Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pertidaksamaan $2x + 3y \le 12$ dengan garis $2x + 3y = 12$ saja, padahal solusinya adalah seluruh daerah setengah-bidang.</p>
  </details>

  <details>
  <summary><h3>B. Mengubah kalimat pembatas masalah menjadi pertidaksamaan linear</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kata kunci kendala sehari-hari (*paling banyak*, *minimal*, *kurang dari*, *tidak melebihi*) ke dalam simbol ketaksamaan yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan batasan anggaran, kapasitas, waktu, atau komposisi dua barang menjadi pertidaksamaan linear dua variabel beserta syarat tak-negatifnya.</p>
  <h4>Poin bahasan</h4><p>Kamus tanda: "maksimal / paling banyak / tidak lebih dari" $\to \le$; "minimal / paling sedikit / sekurang-kurangnya" $\to \ge$; "kurang dari / di bawah" $\to <$; "lebih dari / melampaui" $\to >$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika harga barang A adalah $p$ per unit ($x$ unit) dan barang B adalah $q$ per unit ($y$ unit) dengan anggaran maksimum $M$, modelnya $px + qy \le M$ dengan $x \ge 0, y \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) definisikan arti variabel $x$ dan $y$ beserta satuannya; (2) nyatakan nilai total sebagai kombinasi linear $px + qy$; (3) pilih tanda ketaksamaan sesuai frasa batas; (4) tambahkan syarat domain fisik $x \ge 0, y \ge 0$ bila kuantitas tak mungkin negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang penjahit memiliki kain $24\text{ m}$. Satu kemeja ($x$) butuh $1,5\text{ m}$ dan satu celana ($y$) butuh $2\text{ m}$. Kalimat "kain yang tersedia paling banyak $24\text{ m}$" dimodelkan sebagai $1,5x + 2y \le 24$ (atau $3x + 4y \le 48$) dengan $x \ge 0, y \ge 0$. Latihan: Sebuah truk berkapasitas maksimum $1.200\text{ kg}$ mengangkut $x$ karung beras ($50\text{ kg}$/karung) dan $y$ peti buah ($30\text{ kg}$/peti). Tuliskan pertidaksamaan kendalanya. Kunci: $50x + 30y \le 1200 \iff 5x + 3y \le 120$ ($x \ge 0, y \ge 0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi tujuan optimasi program linear (nilai maksimum/minimum fungsi objektif), hanya pemodelan batasnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasa soal cerita ke bentuk aljabar untuk digambar di Bab 14.E dan dianalisis di Bab 18.D. Sumber: Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda $\le$ dengan $<$ untuk frasa "paling banyak" atau lupa mencantumkan $x \ge 0, y \ge 0$ untuk jumlah barang.</p>
  </details>

  <details>
  <summary><h3>C. Garis batas penuh (<=, >=) versus garis batas putus-putus (<, >)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan konvensi gambar antara garis batas yang ikut menjadi bagian solusi dan yang tidak ikut menjadi solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jenis garis batas (penuh atau putus-putus) dari tanda ketaksamaan maupun membaca tanda ketaksamaan dari gambar garis batas.</p>
  <h4>Poin bahasan</h4><p>Pertidaksamaan tak-tegas ($\le, \ge$) $\to$ garis batas **penuh/solid** (titik pada garis memenuhi pertidaksamaan); pertidaksamaan tegas ($<, >$) $\to$ garis batas **putus-putus/dashed** (titik pada garis tidak memenuhi).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik $(x_0, y_0)$ pada $Ax + By = C$ memenuhi $Ax + By \le C$ dan $Ax + By \ge C$, tetapi tidak memenuhi $Ax + By < C$ maupun $Ax + By > C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) sebelum menarik garis batas di kertas/grafik, cek apakah ada tanda sama dengan ($=$) di bawah tanda ketaksamaan; (2) jika ada ($\le$ atau $\ge$), gambar garis penuh; (3) jika tidak ada ($<$ atau $>$), gambar garis putus-putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y < 2x + 1$, titik $(0, 1)$ berada pada garis batas $y = 2x + 1$, namun $1 < 1$ bernilai salah, sehingga garis batasnya digambar **putus-putus**. Untuk $3x - y \ge 6$, titik $(2, 0)$ memenuhi $6 - 0 \ge 6$ (benar), sehingga garis batasnya **penuh**. Latihan: Manakah dari titik $(1, 3)$ yang menjadi solusi bagi $y > 2x + 1$ dan $y \ge 2x + 1$? Kunci: Pada $y > 2x + 1$, $3 > 3$ salah (bukan solusi, garis putus-putus); pada $y \ge 2x + 1$, $3 \ge 3$ benar (solusi, garis penuh).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konvensi garis batas; pemilihan sisi arsiran dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik menggambar garis (Bab 3) sebelum masuk ke pengarsiran daerah (Bab 14). Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Menggambar semua garis batas sebagai garis penuh tanpa memperhatikan tanda $<$ atau $>$.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa keanggotaan titik pada pertidaksamaan linear</h3></summary>
  <p><strong>Catatan:</strong> Menguji secara aljabar apakah titik-titik koordinat tertentu termasuk himpunan penyelesaian suatu pertidaksamaan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi beberapa titik uji sekaligus terhadap pertidaksamaan linear dua variabel untuk menentukan letaknya (di daerah solusi, di garis batas, atau di luar).</p>
  <h4>Poin bahasan</h4><p>Substitusi titik $(x_0, y_0)$ ke ruas kiri dan kanan; klasifikasi hasil: memenuhi daerah dalam, tepat di batas, atau tidak memenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik $(x_0, y_0)$ adalah anggota daerah penyelesaian $Ax + By + C \le 0$ jika substitusi menghasilkan pernyataan numerik benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) masukkan $x = x_0$ dan $y = y_0$ ke pertidaksamaan; (2) hitung nilai numerik kedua ruas secara terpisah; (3) periksa kebenaran relasi ketaksamaannya; (4) jika berada pada nilai batas ($=$), cek apakah tanda pertidaksamaan memuat $=$ atau tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji titik $P(2, 1)$, $Q(0, 4)$, dan $R(3, 2)$ terhadap $2x + y > 5$. Untuk $P(2, 1)$: $2(2) + 1 = 5 > 5$ (salah, di garis batas). Untuk $Q(0, 4)$: $0 + 4 = 4 > 5$ (salah, di luar). Untuk $R(3, 2)$: $2(3) + 2 = 8 > 5$ (benar, anggota penyelesaian). Latihan: Tentukan batas nilai $k$ agar titik $(k, 3)$ memenuhi $3x - 2y \le 9$. Kunci: $3k - 2(3) \le 9 \Rightarrow 3k \le 15 \Rightarrow k \le 5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem banyak pertidaksamaan secara grafis (dibahas di Bab 14.E).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi metode titik uji pada Bab 14.A. Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil $5 > 5$ bernilai benar karena angkanya sama.</p>
  </details>

  <details>
  <summary><h3>E. Mengonversi bentuk pertidaksamaan umum ke bentuk y <=> mx + c</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pertidaksamaan $Ax + By + C \lesseqqgtr 0$ ke bentuk $y \lesseqqgtr mx + c$ dengan memperhatikan aturan pembalikan tanda saat membagi bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisolasi $y$ pada pertidaksamaan linear dua variabel secara benar, terutama saat koefisien $y$ bernilai negatif ($B < 0$).</p>
  <h4>Poin bahasan</h4><p>Sifat ketaksamaan terhadap perkalian/pembagian bilangan negatif ($B < 0$ membalik tanda $<$ menjadi $>$, dan $\le$ menjadi $\ge$); alasan aljabar pembalikan tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $Ax + By + C \le 0$: jika $B > 0$, maka $y \le -\frac{A}{B}x - \frac{C}{B}$; jika $B < 0$, tanda dibalik menjadi $y \ge -\frac{A}{B}x - \frac{C}{B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pindahkan $Ax$ dan $C$ ke ruas kanan; (2) lihat tanda koefisien $B$ di depan $y$; (3) jika $B > 0$, bagi kedua ruas dengan $B$ dengan tanda tetap; (4) jika $B < 0$, bagi kedua ruas dengan $B$ dan **balik arah tanda ketaksamaan**; (5) uji dengan satu titik sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ubah $3x - 2y > 8$ ke bentuk $y$. Pindahkan $3x$: $-2y > -3x + 8$. Bagi kedua ruas dengan $-2 < 0$ (balik tanda $>$ menjadi $<$): $y < \frac{3}{2}x - 4$. Uji titik $(0, 0)$ pada keduanya: $0 > 8$ (salah) dan $0 < -4$ (salah, konsisten!). Latihan: Ubah $4x - 5y \le 20$ ke bentuk eksplisit terhadap $y$. Kunci: $-5y \le -4x + 20 \Rightarrow y \ge \frac{4}{5}x - 4$.</p>
  <h4>Batas Cakupan</h4><p>Jika $B = 0$, isolasi terhadap $x$ ($x \lesseqqgtr h$).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan aturan cepat arsiran atas/bawah di Bab 14.B. Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Membagi pertidaksamaan dengan bilangan negatif $-2$ tanpa membalik tanda ketaksamaannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Daerah Penyelesaian Pertidaksamaan Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik menentukan dan menggambar daerah penyelesaian pertidaksamaan linear dua variabel maupun sistem pertidaksamaan linear, serta membaca pertidaksamaan dari grafik daerah arsirannya.</p>
  <details>
  <summary><h3>A. Metode titik uji (test point) di luar garis batas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan setengah-bidang daerah penyelesaian dengan menguji satu titik sampel yang jelas tidak terletak pada garis batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode titik uji (utamanya $(0, 0)$ bila tidak dilalui garis) untuk menentukan sisi mana yang diarsir.</p>
  <h4>Poin bahasan</h4><p>Syarat mutlak titik uji: tidak boleh berada di garis batas; pemilihan $(0, 0)$ saat $C \neq 0$, atau $(1, 0)$ / $(0, 1)$ saat garis melalui $(0, 0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika titik uji $T(x_t, y_t) \notin L$ memenuhi pertidaksamaan, arsir sisi yang memuat $T$; jika tidak memenuhi, arsir sisi seberang $L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gambar garis batas $L$ (penuh atau putus-putus); (2) cek apakah $(0, 0) \in L$; jika tidak, pilih $(0, 0)$ sebagai titik uji; jika ya, pilih $(1, 0)$ atau $(0, 1)$; (3) substitusikan titik uji ke pertidaksamaan; (4) arsir sisi yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gambar daerah penyelesaian $2x - 3y < 6$. Garis batas $2x - 3y = 6$ melalui $(3, 0)$ dan $(0, -2)$ digambar putus-putus. Karena tidak melalui $(0, 0)$, uji $(0, 0)$: $2(0) - 3(0) = 0 < 6$ (benar!). Maka arsir setengah-bidang sebelah kiri-atas yang memuat $(0, 0)$. Latihan: Titik uji manakah yang sah untuk $y \ge 3x$, dan di sisi mana daerah penyelesaiannya? Kunci: $(0, 0)$ ada di garis sehingga tidak sah; pilih $(1, 0)$: $0 \ge 3(1)$ salah, maka arsir sisi kiri-atas yang tidak memuat $(1, 0)$ (misal memuat $(0, 1)$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pertidaksamaan tunggal; gabungan beberapa pertidaksamaan di Bab 14.E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 13.C–13.D menjadi grafik lengkap daerah penyelesaian. Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai $(0, 0)$ sebagai titik uji meskipun garis batasnya melewati $(0, 0)$ (menghasilkan $0 \le 0$ yang tidak membedakan sisi mana pun).</p>
  </details>

  <details>
  <summary><h3>B. Aturan cepat tanda koefisien y untuk menentukan arsiran atas atau bawah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bentuk $y > mx + c$ (arsir atas) dan $y < mx + c$ (arsir bawah) sebagai metode cepat sekaligus verifikasi silang terhadap titik uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah arsiran (di atas atau di bawah garis) secara langsung setelah memastikan bentuk eksplisit terhadap $y$ atau koefisien $B > 0$.</p>
  <h4>Poin bahasan</h4><p>Pada bentuk $y > mx + c$ atau $y \ge mx + c$, daerah solusi selalu berada **di atas** garis; pada $y < mx + c$ atau $y \le mx + c$, selalu **di bawah** garis. Pada bentuk $Ax + By + C > 0$ dengan $B > 0$, arsir di atas; jika $B < 0$, balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $x_0$, titik $(x_0, y)$ dengan $y > mx_0 + c$ memiliki ordinat lebih besar daripada titik pada garis $(x_0, mx_0 + c)$, sehingga pasti terletak secara vertikal di atas garis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan garis tidak vertikal; (2) ubah pertidaksamaan menjadi $y \lesseqqgtr mx + c$ (Bab 13.E); (3) jika tandanya $>$ atau $\ge$, arsir sisi atas garis; jika $<$ atau $\le$, arsir sisi bawah garis; (4) konfirmasi dengan satu titik uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan sisi arsiran untuk $4x - 2y \ge 8$. Ubah ke bentuk $y$: $-2y \ge -4x + 8 \Rightarrow y \le 2x - 4$. Karena tandanya $\le$, daerah penyelesaian berada **di bawah** (dan pada) garis penuh $y = 2x - 4$. Cek $(0, 0)$ yang ada di atas garis: $0 - 0 \ge 8$ salah (cocok!). Latihan: Tanpa menggambar dulu, tentukan apakah daerah penyelesaian $x + 3y > 9$ berada di atas atau di bawah garis batasnya. Kunci: $y > -\frac{1}{3}x + 3$, sehingga berada di **atas** garis putus-putus.</p>
  <h4>Batas Cakupan</h4><p>Aturan "atas/bawah" tidak berlaku untuk garis vertikal $x \lesseqqgtr h$ (yang menggunakan kanan/kiri di Bab 14.C).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hasil konversi Bab 13.E untuk mempercepat sketsa Bab 14.E. Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda pertidaksamaan awal pada $Ax - By > C$ tanpa memperhatikan bahwa $B$ bertanda negatif.</p>
  </details>

  <details>
  <summary><h3>C. Mengarsir daerah penyelesaian garis batas khusus x <=> h dan y <=> k</h3></summary>
  <p><strong>Catatan:</strong> Menangani daerah penyelesaian pertidaksamaan satu variabel pada bidang 2D ($x \lesseqqgtr h$ dan $y \lesseqqgtr k$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan mengarsir daerah penyelesaian $x \le h, x > h, y \ge k, y < k$ serta irisan persegi panjangnya pada bidang koordinat.</p>
  <h4>Poin bahasan</h4><p>Untuk garis vertikal $x = h$: $x > h$ di sebelah **kanan**, $x < h$ di sebelah **kiri**. Untuk garis horizontal $y = k$: $y > k$ di **atas**, $y < k$ di **bawah**.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan $\{(x, y) \in \mathbb{R}^2 : a \le x \le b, c \le y \le d\}$ membentuk daerah persegi panjang tertutup di bidang Cartesius.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) gambar garis batas vertikal $x = h$ atau horizontal $y = k$ (penuh/putus-putus); (2) tentukan sisi kanan/kiri untuk $x$ atau atas/bawah untuk $y$; (3) arsir daerah sesuai tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daerah penyelesaian $1 \le x < 4$ dan $y \ge -2$ dibatasi di kiri oleh garis penuh $x = 1$, di kanan oleh garis putus-putus $x = 4$, dan di bawah oleh garis penuh $y = -2$, membentuk pita vertikal terbuka ke atas. Titik $(1, -2)$ termasuk solusi, tetapi $(4, 0)$ tidak. Latihan: Gambarkan secara verbal dan tentukan empat titik sudut daerah $0 \le x \le 5$ dan $2 \le y \le 6$. Kunci: Persegi panjang tertutup dengan sudut $(0, 2), (5, 2), (5, 6), (0, 6)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus batas konstan vertikal/horizontal.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat batas tak-negatif ($x \ge 0, y \ge 0$) pada hampir semua sistem di Bab 14.E dan Bab 18.D. Sumber: Marecek (2020), Intermediate Algebra 2e, Bab 3.4.</p>
  <h4>Kesalahan umum</h4><p>Mengarsir $x > 2$ di sebelah atas sumbu-$x$ atau bingung menggambar $x \ge 0$ sebagai sumbu-$x$ alih-alih sebelah kanan sumbu-$y$.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan pertidaksamaan dari grafik daerah yang diarsir</h3></summary>
  <p><strong>Catatan:</strong> Masalah kebalikan: membaca grafik arsiran untuk menyusun kembali pertidaksamaan linear dua variabel yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan persamaan garis batas dari dua titik pada grafik, memeriksa jenis garis (penuh/putus-putus), dan menentukan tanda ketaksamaannya lewat titik di dalam daerah arsiran.</p>
  <h4>Poin bahasan</h4><p>Langkah terbalik: (1) baca dua titik pada garis batas; (2) susun persamaan garis batas; (3) tentukan tanda pakai titik di dalam daerah arsiran dan jenis garis.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika titik di dalam arsiran $(x_t, y_t)$ menghasilkan $Ax_t + By_t > C$, maka pertidaksamaannya $Ax + By > C$ (atau $\ge$ bila garis penuh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) temukan dua titik kisi pada garis batas, misal $(a, 0)$ dan $(0, b)$, lalu susun persamaannya; (2) pilih satu titik yang jelas berada di dalam daerah arsiran; (3) substitusi titik itu ke ruas kiri untuk menentukan arah $<$ atau $>$; (4) tambahkan $=$ jika garis batas penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada grafik, sebuah garis batas penuh melalui $(0, 4)$ dan $(6, 0)$, dan daerah yang diarsir memuat titik $(0, 0)$. Persamaan garis batas: $\frac{x}{6} + \frac{y}{4} = 1 \iff 2x + 3y = 12$. Uji titik dalam arsiran $(0, 0)$: $2(0) + 3(0) = 0 < 12$. Karena garis penuh dan $(0, 0)$ termasuk arsiran, pertidaksamaannya $2x + 3y \le 12$. Latihan: Garis batas putus-putus melalui $(0, -2)$ dan $(2, 2)$, dan arsiran memuat $(0, 3)$. Tentukan pertidaksamaannya. Kunci: $m = 2$, garis $y = 2x - 2$; uji $(0, 3)$ memberi $3 > -2$, garis putus-putus, sehingga $y > 2x - 2$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan konvensi grafik di soal (apakah daerah yang diarsir adalah daerah penyelesaian atau daerah bersih yang bukan penyelesaian).</p>
  <h4>Keterkaitan</h4><p>Melatih pembacaan visual grafik pertidaksamaan sebelum membaca sistem pertidaksamaan Bab 14.E. Sumber: Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Salah membaca konvensi atau lupa mengganti tanda $>$ menjadi $\ge$ saat garis batasnya solid/penuh.</p>
  </details>

  <details>
  <summary><h3>E. Irisan daerah penyelesaian sistem pertidaksamaan linear (daerah layak)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan daerah penyelesaian bersama (*feasible region*) dari dua atau lebih pertidaksamaan linear sekaligus beserta titik-titik sudutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar irisan beberapa setengah-bidang dan menghitung koordinat titik pojok (titik sudut) daerah layak.</p>
  <h4>Poin bahasan</h4><p>Daerah layak (*feasible region*) sebagai irisan $\bigcap_i H_i$; teknik arsiran bersih (mengarsir daerah yang salah agar daerah solusi bersih) vs arsiran ganda; penentuan titik pojok lewat titik potong garis batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik pojok daerah layak ditemukan dengan memotongkan pasangan garis batas yang aktif membentuk sudut daerah irisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gambar setiap garis batas pada bidang yang sama; (2) tentukan daerah yang memenuhi masing-masing pertidaksamaan (disarankan mengarsir daerah yang *bukan* penyelesaian agar irisan akhir tampak bersih); (3) tandai daerah irisan; (4) hitung koordinat titik-titik sudutnya menggunakan metode Bab 8.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan daerah layak dan titik-titik pojok untuk sistem $x + y \le 6$, $2x + y \le 8$, $x \ge 0$, $y \ge 0$. Di kuadran I, garis $x + y = 6$ memotong $(0, 6)$ dan $(6, 0)$; garis $2x + y = 8$ memotong $(0, 8)$ dan $(4, 0)$. Perpotongan kedua garis miring: $(2x + y) - (x + y) = 8 - 6 \Rightarrow x = 2, y = 4$. Maka titik-titik pojok daerah layak adalah $(0, 0)$, $(4, 0)$, $(2, 4)$, dan $(0, 6)$. Latihan: Apakah sistem $y \ge x + 3$ dan $y \le x - 1$ memiliki daerah layak? Kunci: Tidak ada ($\emptyset$), karena kedua garis sejajar ($m = 1$) dan daerah berada di atas garis atas serta di bawah garis bawah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencarian nilai maksimum/minimum fungsi objektif (Program Linear lanjut).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan dipakai dalam analisis daerah untung-rugi di Bab 18.D. Sumber: Abramson (2021), College Algebra 2e, Bab 7.3 & Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mengambil titik potong sumbu $(6, 0)$ dan $(0, 8)$ sebagai titik pojok daerah layak padahal titik tersebut melanggar pertidaksamaan pasangannya.</p>
  </details>

</details>
<details>
<summary><h2>Bab 15: Garis Lurus sebagai Model Laju Tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan persamaan garis lurus $y = mx + c$ dengan pemodelan matematis fenomena berkecepatan atau berlaju perubahan konstan (<em>constant rate of change</em>), merujuk pada kerangka fungsi linear dalam Abramson (2021, <em>Precalculus 2e</em> Bab 2.3) dan Kurikulum Merdeka Matematika SMA/SMK Kelas X. Fokus utama bab adalah identifikasi variabel terikat dan bebas, verifikasi uji beda konstan pada tabel data, perumusan model beserta domain fisisnya, serta penggunaan model untuk interpolasi dan ekstrapolasi terkendali.</p>
  <details>
  <summary><h3>A. Identifikasi hubungan linear dari laju perubahan tetap</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep gradien aljabar $m$ dengan laju perubahan rata-rata yang bernilai konstan pada setiap selang variabel bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu fenomena atau himpunan data berpasangan memenuhi model linear berdasarkan kekonstanan laju perubahannya.</p>
  <h4>Poin bahasan</h4><p>Pengertian laju perubahan rata-rata $\frac{\Delta y}{\Delta x} = \frac{y_2 - y_1}{x_2 - x_1}$; syarat kecukupan fungsi linear bahwa $\frac{\Delta y}{\Delta x} = m$ konstan untuk sembarang pasangan titik berbeda; pembandingan dengan fenomena berlaju berubah (kuadratik atau eksponensial).</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel bebas $x$ (masukan/domain) dan variabel terikat $y$ (keluaran/kodomain); laju perubahan $m = \frac{\Delta y}{\Delta x}$ dengan satuan $[\text{satuan } y]/[\text{satuan } x]$; nilai awal $c = y(0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\frac{y_{i+1} - y_i}{x_{i+1} - x_i}$ untuk seluruh pasangan berurutan $(x_i, y_i)$. Jika seluruh rasio bernilai sama $m$, hubungan bersifat linear dan memenuhi $y - y_1 = m(x - x_1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangki air berisi $120\text{ liter}$ dikuras dengan debit tetap sehingga pada $t = 2\text{ menit}$ tersisa $106\text{ liter}$, dan pada $t = 5\text{ menit}$ tersisa $85\text{ liter}$. Laju pada selang $[0, 2]$ adalah $\frac{106 - 120}{2 - 0} = -7\text{ L/menit}$; pada $[2, 5]$ adalah $\frac{85 - 106}{5 - 2} = -7\text{ L/menit}$. Karena sama, modelnya linear: $V(t) = -7t + 120$. Latihan: Ujilah apakah himpunan data $(1, 5), (3, 11), (6, 20), (10, 32)$ bersifat linear, dan bandingkan dengan data $(1, 2), (2, 8), (3, 18)$. Kunci: Data pertama linear karena rasio $\frac{\Delta y}{\Delta x}$ konstan bernilai $3$ ($y = 3x + 2$); data kedua non-linear karena laju berubah dari $6$ menjadi $10$.</p>
  <h4>Batas Cakupan</h4><p>Membatasi pembahasan pada data deterministik eksak; regresi linear kuadrat terkecil untuk data bernois dibahas pada cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan makna gradien dari Bab 1 dan Bab 2 menuju penerjemahan masalah nyata di Bab 16. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan data linear hanya dengan menguji selisih $\Delta y$ tanpa membagi $\Delta x$ ketika jarak antar-nilai $x$ tidak seragam.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun model linear dari tabel data pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan garis dari pasangan data empiris berjarak seragam maupun tak seragam menggunakan uji beda dan bentuk titik-gradien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah tabel pengamatan $(x_i, y_i)$ menjadi persamaan garis baku dan memverifikasi kecocokannya terhadap seluruh baris tabel.</p>
  <h4>Poin bahasan</h4><p>Langkah sistematis membaca tabel $(x_i, y_i)$; penentuan $m$ dari dua titik paling akurat atau paling sederhana; substitusi ke $y - y_1 = m(x - x_1)$; verifikasi residu nol pada titik tabel tersisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel data berjarak seragam ($\Delta x = h$ konstan) dan tak seragam; persamaan model $y = f(x) = mx + c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $m = \frac{y_2 - y_1}{x_2 - x_1}$. 2) Susun $y = m(x - x_1) + y_1$. 3) Substitusikan seluruh $(x_k, y_k)$ lain ke persamaan; jika $y_k = mx_k + c$ untuk semua $k$, model valid secara eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tabel biaya cetak menunjukkan $(100, 350.000)$, $(250, 650.000)$, dan $(400, 950.000)$. Diperoleh $m = \frac{650.000 - 350.000}{250 - 100} = 2.000$. Model sementara: $C(x) = 2.000(x - 100) + 350.000 = 2.000x + 150.000$. Uji titik ketiga: $2.000(400) + 150.000 = 950.000$ (cocok). Latihan: Susun persamaan linear dari tabel jarak-waktu $(2, 130), (5, 310), (9, 550)$ dan verifikasi titik ketiga. Kunci: $m = 60$, model $s(t) = 60t + 10$, uji $t = 9$ menghasilkan $60(9) + 10 = 550$ (valid).</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani tabel data eksak dengan titik-titik kolinear sempurna; pencocokan kurva hampiran berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur Bab 5 (menyusun persamaan dari dua titik) dengan tambahan tahap validasi multi-titik. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengambil selisih $y$ pertama sebagai nilai $m$ meskipun $\Delta x \neq 1$, atau lupa menguji titik ketiga.</p>
  </details>

  <details>
  <summary><h3>C. Domain kontekstual dan batas keberlakuan model garis</h3></summary>
  <p><strong>Catatan:</strong> Menekankan perbedaan antara garis tak terbatas secara geometris ($x \in \mathbb{R}$) dan segmen/sinar garis pada model nyata yang dibatasi syarat fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan domain dan daerah hasil (<em>range</em>) yang masuk akal secara fisis untuk suatu model persamaan garis.</p>
  <h4>Poin bahasan</h4><p>Kendala non-negativitas ($x \ge 0$, $y \ge 0$); kendala kapasitas maksimum (misalnya volume tangki atau kapasitas produksi); perbedaan variabel diskret ($x \in \mathbb{Z}_{\ge 0}$) dan kontinu ($x \in \mathbb{R}_{\ge 0}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Domain matematis $\mathbb{R}$ vs domain kontekstual $D_f = [x_{\min}, x_{\max}]$; daerah hasil kontekstual $R_f = [y_{\min}, y_{\max}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model $y = mx + c$ dengan syarat $y \ge 0$ dan $x \ge 0$: jika $m < 0$ dan $c > 0$, selesaikan $mx + c \ge 0 \implies x \le -\frac{c}{m}$, sehingga $D_f = [0, -\frac{c}{m}]$ dan $R_f = [0, c]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model pengurasan tangki $V(t) = -7t + 120$, waktu tidak boleh negatif ($t \ge 0$) dan volume air tidak boleh negatif ($-7t + 120 \ge 0 \implies t \le \frac{120}{7} \approx 17{,}14\text{ menit}$). Maka domain fisisnya $0 \le t \le \frac{120}{7}$ dan daerah hasilnya $0 \le V \le 120$. Latihan: Tentukan domain dan daerah hasil fisis baterai ponsel dengan model daya $B(t) = 100 - 12{,}5t$ (persen, $t$ dalam jam). Kunci: Domain $D_B = [0, 8]$ jam dan daerah hasil $R_B = [0, 100]$ persen.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada batasan interval linear satu variabel; sistem pertidaksamaan dua variabel penuh sudah dibahas di Bab 13 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bentuk grafik segmen garis di Bab 3 dengan batasan fisis masalah terapan di Bab 18. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan nilai $x$ atau $y$ bernilai negatif pada konteks jumlah barang, waktu tempuh, atau massa yang secara fisis mustahil negatif.</p>
  </details>

  <details>
  <summary><h3>D. Interpolasi linear dan ekstrapolasi beserta risikonya</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan persamaan garis untuk menaksir nilai di dalam rentang data (interpolasi) maupun di luar rentang data (ekstrapolasi), serta memahami batas keandalannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran interpolasi dan ekstrapolasi menggunakan model garis serta menilai kelayakan hasil ekstrapolasi terhadap domain fisis.</p>
  <h4>Poin bahasan</h4><p>Definisi interpolasi ($x_{\text{min}} < x < x_{\text{maks}}$); definisi ekstrapolasi ($x < x_{\text{min}}$ atau $x > x_{\text{maks}}$); risiko ekstrapolasi berlebih (perubahan rezim fisis atau pelanggaran batas domain).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik data pengamatan terjauh $[x_{\text{awal}}, x_{\text{akhir}}]$; nilai taksiran $\hat{y} = mx_0 + c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $x_0$ ke $y = mx + c$ untuk memperoleh taksiran; untuk mencari $x_0$ dari target $y_0$, selesaikan $x_0 = \frac{y_0 - c}{m}$ (syarat $m \neq 0$), lalu periksa apakah $x_0 \in D_f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Diberikan data tinggi tanaman pada minggu ke-2 ($14\text{ cm}$) dan minggu ke-6 ($30\text{ cm}$), diperoleh $h(t) = 4t + 6$. Interpolasi pada minggu ke-4 memberi $h(4) = 4(4) + 6 = 22\text{ cm}$ (andal dalam rentang pertumbuhan vegetatif). Ekstrapolasi ke minggu ke-200 memberi $h(200) = 806\text{ cm}$, yang tidak realistis karena pertumbuhan tanaman mengalami kejenuhan biologis. Latihan: Panjang pegas saat beban $2\text{ kg}$ adalah $18\text{ cm}$ dan saat beban $6\text{ kg}$ adalah $26\text{ cm}$ (batas elastis $10\text{ kg}$). Taksir panjang pegas pada beban $5\text{ kg}$ (interpolasi) dan $15\text{ kg}$ (ekstrapolasi), lalu nilai kelayakannya. Kunci: Model $L(m) = 2m + 14$; $L(5) = 24\text{ cm}$ (valid, interpolasi); $L(15) = 44\text{ cm}$ (tidak andal karena melampaui batas elastis $10\text{ kg}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpolasi polinomial derajat tinggi atau kurva logistik; fokus tetap pada garis lurus.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan evaluasi fungsi linear yang telah disusun pada Subbab 15B dan pembatasan domain pada Subbab 15C. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi jauh di luar rentang pengamatan tanpa memeriksa perubahan kondisi fisis atau batas domain.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan dua model laju tetap pada satu bidang koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua fenomena linear secara serentak untuk menentukan kapan keduanya bernilai sama dan kapan salah satu lebih unggul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua model garis $y_1 = m_1 x + c_1$ dan $y_2 = m_2 x + c_2$ secara aljabar maupun grafis dalam satu sumbu koordinat.</p>
  <h4>Poin bahasan</h4><p>Interpretasi visual perpotongan dua sinar garis; kondisi $m_1 > m_2$ dengan $c_1 < c_2$ (fenomena kejar-mengejar); analisis selisih $y_1 - y_2 = (m_1 - m_2)x + (c_1 - c_2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik temu $(x^*, y^*)$ dengan $y_1(x^*) = y_2(x^*)$; interval dominasi di mana $y_1(x) > y_2(x)$ atau sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan $m_1 x + c_1 = m_2 x + c_2 \implies x^* = \frac{c_2 - c_1}{m_1 - m_2}$ (untuk $m_1 \neq m_2$), lalu periksa posisi $x^*$ terhadap domain fisis kedua model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelari A mulai dari posisi $0\text{ m}$ dengan kecepatan $6\text{ m/s}$ ($s_A(t) = 6t$), sedangkan pelari B mulai $20\text{ m}$ di depan dengan kecepatan $4\text{ m/s}$ ($s_B(t) = 4t + 20$). Keduanya bertemu saat $6t = 4t + 20 \implies t = 10\text{ s}$ pada posisi $s = 60\text{ m}$. Untuk $0 \le t < 10$, B di depan; untuk $t > 10$, A memimpin. Latihan: Tangki P mulai dari $20\text{ L}$ diisi $5\text{ L/menit}$ ($V_P(t) = 5t + 20$), sedangkan tangki Q mulai dari $50\text{ L}$ diisi $2\text{ L/menit}$ ($V_Q(t) = 2t + 50$). Kapan isi keduanya sama dan tangki mana yang lebih banyak setelah $12\text{ menit}$? Kunci: Sama pada $t = 10\text{ menit}$ ($70\text{ L}$); pada $t = 12\text{ menit}$, $V_P(12) = 80\text{ L} > V_Q(12) = 74\text{ L}$, sehingga P lebih banyak.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi lengkap determinan sistem persamaan disimpan untuk Bab 17, sedangkan aplikasi tarif dan titik impas diperdalam di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik titik potong Bab 8 dengan analisis keputusan pada Bab 17 dan Bab 18. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua fenomena pasti berpotongan pada domain fisis padahal nilai $x^*$ yang diperoleh bernilai negatif atau berada di luar kapasitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Tafsir Gradien dan Titik Potong pada Soal Cerita</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan literasi matematis untuk menerjemahkan parameter aljabar $m$, titik potong sumbu-$y$ $(0, c)$, serta titik potong sumbu-$x$ $(-c/m, 0)$ ke dalam kalimat kontekstual yang presisi beserta satuan fisiknya, sekaligus membongkar narasi soal cerita menjadi persamaan garis baku.</p>
  <details>
  <summary><h3>A. Makna satuan dan tafsir fisis gradien dalam konteks</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara membaca gradien bukan sekadar angka abstrak, melainkan laju perubahan per satu satuan variabel bebas lengkap dengan tanda dan satuannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kalimat tafsir gradien yang akurat secara fisis (termasuk arah naik/turun dan satuan rasio) dari sembarang persamaan garis terapan.</p>
  <h4>Poin bahasan</h4><p>Analisis dimensional satuan gradien ($\text{satuan } y / \text{satuan } x$); perbedaan makna gradien positif (pertambahan/kenaikan), negatif (penyusutan/penurunan), dan nol (konstan/stasioner).</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien kontekstual $m = \frac{\text{perubahan } y}{\text{perubahan } x}$; kalimat standar: 'Setiap kenaikan 1 [satuan $x$], [variabel $y$] bertambah/berkurang sebesar $|m|$ [satuan $y$].'</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah persamaan ke bentuk $y = mx + c$, identifikasi satuan $x$ dan $y$, lalu nyatakan nilai $m$ sebagai perubahan $y$ untuk $\Delta x = +1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu udara terhadap ketinggian dimodelkan dengan $T(h) = -0{,}0065h + 28$, dengan $h$ dalam meter dan $T$ dalam $^\circ\text{C}$. Gradien $m = -0{,}0065\ ^\circ\text{C/m}$ berarti setiap kenaikan ketinggian $1\text{ meter}$, suhu udara turun sebesar $0{,}0065^\circ\text{C}$ (atau turun $6{,}5^\circ\text{C}$ tiap naik $1\text{ km}$). Latihan: Nilai buku mesin pabrik (juta rupiah) setelah $t$ tahun dimodelkan oleh $N(t) = -12t + 180$. Tentukan gradien dan tafsir fisisnya beserta satuan. Kunci: $m = -12\text{ juta rupiah/tahun}$, artinya nilai buku mesin menyusut sebesar $\text{Rp}12\text{ juta}$ setiap tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas turunan sesaat untuk kurva non-linear; laju di sini berlaku tetap di seluruh domain.</p>
  <h4>Keterkaitan</h4><p>Mengonkritkan makna kemiringan garis dari Bab 1 dan Bab 2 ke dalam bahasa disiplin ilmu fisika dan ekonomi. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan gradien tanpa menyertakan satuan atau menukar arah hubungan (menyebut perubahan $x$ per 1 satuan $y$).</p>
  </details>

  <details>
  <summary><h3>B. Tafsir titik potong sumbu-y (nilai awal) dan titik potong sumbu-x (titik nol)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan makna fisis kedua intersep sumbu pada grafik model terapan serta mengenali kapan intersep tersebut tidak bermakna secara fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan koordinat dan makna kontekstual titik potong sumbu-$y$ $(0, c)$ dan titik potong sumbu-$x$ $(-c/m, 0)$.</p>
  <h4>Poin bahasan</h4><p>Titik $(0, c)$ sebagai kondisi awal/biaya tetap/nilai dasar saat $x = 0$; titik $(-c/m, 0)$ sebagai titik habis/kembali ke nol/impas saat $y = 0$; kasus di mana $x = 0$ berada di luar domain (misalnya kalibrasi suhu atau tahun kalender).</p>
  <h4>Definisi &amp; notasi</h4><p>Intersep vertikal $(0, c)$ diperoleh saat $x = 0$; intersep horizontal $(x_0, 0)$ dengan $x_0 = -\frac{c}{m}$ diperoleh saat $y = 0$ ($m \neq 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $x = 0 \implies y = c$; substitusi $y = 0 \implies mx + c = 0 \implies x = -\frac{c}{m}$. Periksa apakah $x = 0$ dan $x = -\frac{c}{m}$ berada dalam domain kontekstual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sisa utang pinjaman (dalam juta rupiah) setelah $t$ bulan cicilan dimodelkan oleh $U(t) = -2{,}5t + 45$. Intersep-$U$ $(0, 45)$ berarti pokok pinjaman awal adalah $\text{Rp}45\text{ juta}$. Intersep-$t$ $(18, 0)$ berarti utang lunas tepat pada bulan ke-$18$. Latihan: Tinggi lilin (cm) setelah menyala $t$ menit adalah $h(t) = -0{,}4t + 24$. Tentukan koordinat dan makna kedua intersep sumbu. Kunci: Intersep-$h$ $(0, 24)$ berarti tinggi awal lilin $24\text{ cm}$; intersep-$t$ $(60, 0)$ berarti lilin habis terbakar pada menit ke-$60$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi dua titik potong utama; penyusunan garis dari bentuk intersep $\frac{x}{a} + \frac{y}{b} = 1$ sudah dibahas di Bab 9 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan keterampilan menggambar grafik intersep dari Bab 3 ke dalam pembacaan grafik informasi. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif pada $-c/m$ atau memaksakan tafsir nilai awal $x=0$ pada data yang baru valid untuk $x \ge 10$.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun persamaan garis dari narasi soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Melatih proses pemodelan tiga langkah: mendefinisikan variabel beserta satuannya, mengekstrak informasi gradien/titik dari kalimat, dan merumuskan persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan teks narasi soal cerita menjadi persamaan garis $y = mx + c$ atau $Ax + By = C$ secara tepat.</p>
  <h4>Poin bahasan</h4><p>Kata kunci laju ('setiap', 'per jam', 'tiap unit', 'bertambah konstan') sebagai $m$; kata kunci nilai awal ('biaya tetap', 'mula-mula', 'saldo awal') sebagai $c$; pola dua kejadian $(x_1, y_1)$ dan $(x_2, y_2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel keputusan/bebas $x$, variabel respon/terikat $y$; bentuk baku model linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan $x$ dan $y$ beserta satuannya. 2) Identifikasi apakah soal memberi $(m, c)$, $(x_1, y_1)$ dan $m$, atau $(x_1, y_1)$ dan $(x_2, y_2)$. 3) Gunakan rumus Bab 4 atau Bab 5 untuk menyusun model. 4) Uji ulang dengan memasukkan kalimat soal ke dalam model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Sebuah jasa katering mematok biaya administrasi Rp200.000 ditambah Rp35.000 per porsi makanan.' Misalkan $x$ = banyak porsi ($x \in \mathbb{Z}_{\ge 0}$) dan $y$ = total biaya (rupiah). Laju per porsi memberi $m = 35.000$ dan biaya tetap memberi $c = 200.000$, sehingga $y = 35.000x + 200.000$. Untuk $40$ porsi, biaya adalah $35.000(40) + 200.000 = \text{Rp}1.600.000$. Latihan: Jasa antar paket mengenakan tarif dasar $\text{Rp}12.000$ ditambah $\text{Rp}2.500$ per km jarak tempuh. Susun persamaan total tarif $T(d)$ untuk jarak $d$ km dan hitung tarif untuk $14\text{ km}$. Kunci: $T(d) = 2.500d + 12.000$ ($d \ge 0$); untuk $d = 14\text{ km}$, $T(14) = \text{Rp}47.000$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan satu persamaan garis; pemodelan dua persamaan serentak dibahas di Bab 17 dan Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan seluruh teknik penyusunan garis (Bab 1, Bab 4, Bab 5) pada konteks bahasa sehari-hari. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara konstanta $c$ dan koefisien $m$, atau salah mengonversi satuan (misalnya menit ke jam) sebelum menyusun persamaan.</p>
  </details>

  <details>
  <summary><h3>D. Membaca grafik garis terapan untuk menjawab pertanyaan kontekstual</h3></summary>
  <p><strong>Catatan:</strong> Mengasah ketajaman membaca skala sumbu yang berbeda antara sumbu horizontal dan vertikal pada grafik aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak persamaan garis dan menjawab pertanyaan numerik dari grafik terapan yang memiliki skala sumbu berbeda atau terpotong.</p>
  <h4>Poin bahasan</h4><p>Membaca skala non-1:1 pada sumbu-$x$ dan sumbu-$y$; mengenali tanda jeda sumbu (<em>broken axis</em>); memilih dua titik kisi (<em>lattice points</em>) paling jelas pada grafik untuk menghitung gradien sebenarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala sumbu-$x$ ($\Delta x$ per kotak), skala sumbu-$y$ ($\Delta y$ per kotak); kemiringan visual vs gradien numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menilai gradien dari sudut visual gambar jika skala sumbu tidak $1:1$. Baca koordinat tepat $(x_1, y_1)$ dan $(x_2, y_2)$ sesuai label angka pada sumbu, lalu hitung $m = \frac{y_2 - y_1}{x_2 - x_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah grafik jarak-waktu memiliki sumbu-$t$ berskala $1\text{ kotak} = 2\text{ jam}$ dan sumbu-$s$ berskala $1\text{ kotak} = 50\text{ km}$. Garis melalui $(0, 20)$ dan $(6, 380)$. Meskipun tampak miring landai, gradien sebenarnya adalah $m = \frac{380 - 20}{6 - 0} = 60\text{ km/jam}$, sehingga modelnya $s(t) = 60t + 20$. Latihan: Pada grafik biaya produksi (sumbu-$x$ berskala $10\text{ unit/kotak}$, sumbu-$y$ berskala $\text{Rp}200.000$/kotak), garis melalui titik $(20, 800.000)$ dan $(50, 1.400.000)$. Tentukan persamaan biaya $C(x)$ dan biaya saat $x = 0$. Kunci: $m = \frac{1.400.000 - 800.000}{50 - 20} = 20.000$, sehingga $C(x) = 20.000x + 400.000$; biaya saat $x = 0$ adalah $\text{Rp}400.000$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan grafik garis tunggal; grafik daerah arsir pertidaksamaan sudah dituntaskan di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan menggambar grafik di Bab 3 dengan keterampilan terbalik yaitu membaca informasi dari grafik. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gradien dengan menghitung jumlah kotak pada kertas berpetak tanpa mengalikan dengan skala masing-masing sumbu.</p>
  </details>

  <details>
  <summary><h3>E. Analisis perubahan parameter m dan c terhadap grafik model nyata</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji dampak pergeseran vertikal (perubahan $c$) dan rotasi kemiringan (perubahan $m$) terhadap makna fisis model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi pergeseran grafik dan perubahan nilai intersep akibat modifikasi nilai $m$ atau $c$ pada skenario terapan.</p>
  <h4>Poin bahasan</h4><p>Dampak kenaikan/penurunan $c$ (garis bergeser sejajar ke atas/bawah, laju tetap, titik nol bergeser); dampak kenaikan/penurunan $|m|$ (garis makin curam/landai, laju berubah, titik potong sumbu-$y$ tetap).</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi parameter: $y_1 = mx + c$ menjadi $y_2 = mx + (c + \Delta c)$ atau $y_3 = (m + \Delta m)x + c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $c$ bertambah $\Delta c > 0$ (dengan $m < 0$), intersep-$x$ bertambah sebesar $-\frac{\Delta c}{m} > 0$. Jika $|m|$ diperbesar, waktu mencapai target atau nol menjadi lebih singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari model saldo tabungan $S(t) = 500.000t + 2.000.000$, jika setoran awal naik menjadi $\text{Rp}3.000.000$ ($\Delta c = +1.000.000$), grafik bergeser sejajar ke atas sejauh $1\text{ juta}$ tanpa mengubah laju pertumbuhan bulanan. Jika setoran bulanan naik menjadi $\text{Rp}750.000$, titik potong tetap di $(0, 2.000.000)$ tetapi garis berotasi lebih curam sehingga target $\text{Rp}11\text{ juta}$ tercapai lebih cepat ($12\text{ bulan}$ dibanding $18\text{ bulan}$). Latihan: Model sisa air kolam $V(t) = -10t + 500$ (liter, $t$ menit) diubah pompa pengurasnya menjadi berkecepatan $25\text{ L/menit}$ dari volume awal yang sama. Berapa menit lebih cepat kolam akan kosong? Kunci: Model baru $V_2(t) = -25t + 500$ kosong saat $t = 20\text{ menit}$ (sebelumnya $50\text{ menit}$), sehingga $30\text{ menit}$ lebih cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi geometri umum (refleksi/rotasi sudut sembarang); fokus pada sensitivitas parameter linear.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep garis sejajar (Bab 6) dan gradien (Bab 2) dalam kerangka analisis sensitivitas model. Sumber: Abramson (2021), Precalculus 2e, Bab 2.3; Kemendikbudristek (2022), Matematika SMA/SMK Kelas X.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan $c$ mengubah kemiringan garis, atau mengira perubahan $m$ menggeser titik potong sumbu-$y$.</p>
  </details>

</details>
<details>
<summary><h2>Bab 17: Sistem Dua Persamaan Garis dan Klasifikasi Penyelesaiannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mensintesiskan konsep garis berpotongan, sejajar, dan berimpit dalam kerangka sistem persamaan linear dua variabel (SPLDV) pada bidang koordinat, mengacu pada Abramson (2021, <em>College Algebra 2e</em> Bab 7.1) dan Fuller &amp; Tarwater (1992). Penekanan utama adalah klasifikasi jenis solusi melalui rasio koefisien dan determinan $2 \times 2$, teknik penyelesaian aljabar (substitusi, eliminasi, dan aturan Cramer), serta strategi memilih metode paling efisien.</p>
  <details>
  <summary><h3>A. Tiga konfigurasi geometris sistem dua garis lurus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan himpunan penyelesaian aljabar sistem dua persamaan dengan posisi relatif dua garis pada bidang Cartesius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan sistem dua garis ke dalam kategori konsisten-independen, inkonsisten, atau konsisten-dependen beserta arti geometrisnya.</p>
  <h4>Poin bahasan</h4><p>Tiga kemungkinan posisi dua garis pada bidang: berpotongan tepat di satu titik (solusi tunggal), sejajar dan berbeda (tidak ada solusi), serta berimpit (tak hingga banyak solusi); penulisan himpunan penyelesaian untuk garis berimpit dalam bentuk parametrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem $\begin{cases} A_1 x + B_1 y + C_1 = 0 \\ A_2 x + B_2 y + C_2 = 0 \end{cases}$; sistem konsisten ($\ge 1$ solusi) vs inkonsisten ($0$ solusi); himpunan solusi tak hingga $\{(x, y) \mid A_1 x + B_1 y + C_1 = 0\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bentuk eksplisit $y = m_1 x + c_1$ dan $y = m_2 x + c_2$: (1) $m_1 \neq m_2 \implies$ berpotongan (1 solusi); (2) $m_1 = m_2, c_1 \neq c_2 \implies$ sejajar (0 solusi); (3) $m_1 = m_2, c_1 = c_2 \implies$ berimpit ($\infty$ solusi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji sistem (a) $2x - y = 4$ dan $x + y = 5 \implies m_1 = 2, m_2 = -1$ (konsisten-independen, solusi tunggal $(3, 2)$); (b) $3x + 6y = 12$ dan $x + 2y = 5 \implies m_1 = m_2 = -\frac{1}{2}, c_1 = 2 \neq c_2 = \frac{5}{2}$ (inkonsisten, $\emptyset$); (c) $2x - 4y = 8$ dan $x - 2y = 4$ (berimpit, solusi $\{(2y+4, y) \mid y \in \mathbb{R}\}$). Latihan: Klasifikasikan sistem $4x - 2y = 10$ dan $y = 2x - 5$ serta sistem $6x + 3y = 9$ dan $2x + y = 7$ tanpa menggambar grafik. Kunci: Sistem pertama konsisten-dependen (berimpit, tak hingga banyak solusi); sistem kedua inkonsisten (sejajar berbeda, himpunan kosong $\emptyset$).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup sistem dua persamaan dengan dua variabel pada bidang $\mathbb{R}^2$; sistem tiga variabel dalam ruang $\mathbb{R}^3$ berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep garis sejajar (Bab 6), titik potong (Bab 8), dan bentuk umum (Bab 9) dalam klasifikasi terpadu. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Menyebut sistem berimpit 'tidak punya solusi unik sehingga tidak ada solusi', padahal himpunan penyelesaiannya memuat tak hingga banyak titik pada garis tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Uji rasio koefisien dan determinan untuk klasifikasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kriteria aljabar langsung dari koefisien bentuk umum tanpa perlu mengubah ke bentuk $y = mx + c$ (aman dari pembagian nol pada garis vertikal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan uji rasio koefisien dan determinan matriks koefisien $\Delta = A_1 B_2 - A_2 B_1$ untuk mengklasifikasikan sistem secara cepat dan bebas error garis vertikal.</p>
  <h4>Poin bahasan</h4><p>Penurunan $\Delta = A_1 B_2 - A_2 B_1$; rasio $\frac{A_1}{A_2}, \frac{B_1}{B_2}, \frac{C_1}{C_2}$ saat koefisien tak nol; penanganan kasus khusus ketika salah satu koefisien nol (garis horizontal/vertikal).</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan utama $\Delta = \begin{vmatrix} A_1 & B_1 \\ A_2 & B_2 \end{vmatrix} = A_1 B_2 - A_2 B_1$; determinan pembantu $\Delta_x, \Delta_y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\Delta \neq 0$, sistem punya solusi tunggal. Jika $\Delta = 0$, periksa proporsionalitas $(A_1, B_1, C_1)$ terhadap $(A_2, B_2, C_2)$: jika $\Delta_x = \Delta_y = 0$ (dengan syarat vektor normal tak nol), garis berimpit; jika salah satu $\Delta_x \neq 0$ atau $\Delta_y \neq 0$, garis sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan nilai $k$ agar sistem $kx + 3y = 6$ dan $4x + (k + 4)y = 12$ memiliki tak hingga banyak solusi. Hitung $\Delta = k(k+4) - 12 = k^2 + 4k - 12 = (k+6)(k-2) = 0 \implies k = 2$ atau $k = -6$. Untuk $k = 2$: persamaan menjadi $2x + 3y = 6$ dan $4x + 6y = 12$ (kelipatan $2$, berimpit, $\infty$ solusi). Untuk $k = -6$: $-6x + 3y = 6$ dan $4x - 2y = 12$; rasio $\frac{-6}{4} = \frac{3}{-2} = -\frac{3}{2} \neq \frac{6}{12}$, sehingga sejajar (0 solusi). Jadi $k = 2$. Latihan: Tentukan nilai $p$ agar sistem $px - 4y = 8$ dan $9x - py = 12$ tidak memiliki penyelesaian. Kunci: $\Delta = -p^2 + 36 = 0 \implies p = \pm 6$; untuk $p = 6$ dan $p = -6$, cek rasio $C$: saat $p = 6$, $\frac{6}{9} = \frac{-4}{-6} = \frac{8}{12}$ (berimpit); saat $p = -6$, $\frac{-6}{9} = \frac{-4}{6} = -\frac{2}{3} \neq \frac{8}{12}$ (sejajar). Jadi $p = -6$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan determinan dibatasi pada ordo $2 \times 2$ untuk analisis dua garis; teori determinan umum dan matriks berada pada Aljabar Linear.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bentuk umum Bab 9 dan kriteria kesejajaran koefisien dengan analisis parameter sistem. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembagian $\frac{A_1}{A_2}$ atau $\frac{B_1}{B_2}$ secara membabi buta ketika $A_2 = 0$ atau $B_2 = 0$ sehingga memicu pembagian nol.</p>
  </details>

  <details>
  <summary><h3>C. Metode substitusi terstruktur dan penyederhanaan koefisien</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan langkah metode substitusi secara sistematis, terutama ketika salah satu persamaan sudah atau mudah dinyatakan eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem dua garis dengan metode substitusi serta menafsirkan identitas ($0 = 0$) atau kontradiksi ($0 = k \neq 0$) yang muncul di tengah proses.</p>
  <h4>Poin bahasan</h4><p>Pemilihan variabel bersuku koefisien $\pm 1$ sebagai target isolasi; substitusi ke persamaan kedua; verifikasi balik $(x^*, y^*)$ ke kedua persamaan awal; makna aljabar identitas dan kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan substitusi $x = g(y)$ atau $y = h(x)$; pernyataan identitas vs kontradiksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih persamaan dengan koefisien $\pm 1$ (jika ada), isolasi satu variabel. 2) Substitusikan ke persamaan lain hingga diperoleh persamaan satu variabel. 3) Selesaikan, lalu substitusi balik. 4) Jika muncul $0 = 0$, sistem berimpit; jika $0 = k$ ($k \neq 0$), sistem sejajar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan $\begin{cases} 3x - y = 7 \\ 2x + 5y = 16 \end{cases}$. Dari persamaan pertama, $y = 3x - 7$. Substitusi ke persamaan kedua: $2x + 5(3x - 7) = 16 \implies 17x - 35 = 16 \implies 17x = 51 \implies x = 3$. Lalu $y = 3(3) - 7 = 2$. Uji: $3(3)-2 = 7$ dan $2(3)+5(2)=16$ (benar). Latihan: Selesaikan $\begin{cases} x + 4y = 11 \\ 3x - 2y = 5 \end{cases}$ menggunakan substitusi dan lakukan uji balik. Kunci: $(x, y) = (3, 2)$; uji: $3 + 4(2) = 11$ dan $3(3) - 2(2) = 5$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sistem linear dua variabel; substitusi pada sistem campuran garis-lingkaran dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan keterampilan substitusi dasar yang sudah dikenalkan singkat saat mencari titik potong di Bab 8. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Mensubstitusikan hasil isolasi kembali ke persamaan yang sama (bukan persamaan pasangannya), yang selalu menghasilkan identitas palsu $0 = 0$.</p>
  </details>

  <details>
  <summary><h3>D. Metode eliminasi dan penyetaraan koefisien bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan teknik eliminasi dengan mengalikan persamaan secara minimal menggunakan KPK koefisien untuk menghindari pecahan sampai langkah paling akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem dua garis berkoefisien bulat, pecahan, maupun desimal secara bersih melalui eliminasi KPK.</p>
  <h4>Poin bahasan</h4><p>Pembersihan penyebut pecahan/desimal terlebih dahulu; pemilihan variabel dengan KPK terkecil; penjumlahan atau pengurangan persamaan secara hati-hati; eliminasi ganda vs substitusi balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi baris dasar (perkalian skalar tak nol dan penjumlahan dua persamaan); KPK koefisien target.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah persamaan menjadi bentuk $A_1 x + B_1 y = C_1$ dan $A_2 x + B_2 y = C_2$ berkoefisien bulat. Pilih variabel dengan $\text{KPK}(|B_1|, |B_2|)$ terkecil, kalikan masing-masing persamaan agar koefisien sama besar, lalu jumlahkan (jika tanda berlawanan) atau kurangkan (jika tanda sama).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan $\begin{cases} \frac{1}{2}x + \frac{1}{3}y = 4 \\ 0{,}3x - 0{,}2y = 0{,}4 \end{cases}$. Kalikan persamaan pertama dengan $6 \implies 3x + 2y = 24$; kalikan persamaan kedua dengan $10 \implies 3x - 2y = 4$. Jumlahkan keduanya: $6x = 28 \implies x = \frac{14}{3}$. Kurangkan: $4y = 20 \implies y = 5$. Uji: $\frac{1}{2}(\frac{14}{3}) + \frac{1}{3}(5) = \frac{7+5}{3} = 4$ dan $0{,}3(\frac{14}{3}) - 0{,}2(5) = 1{,}4 - 1 = 0{,}4$ (valid). Latihan: Selesaikan $\begin{cases} \frac{2}{3}x - \frac{1}{4}y = 1 \\ 0{,}5x + 0{,}25y = 2{,}5 \end{cases}$ dengan membersihkan pecahan dan desimal terlebih dahulu. Kunci: $(x, y) = (3, 4)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eliminasi Gauss-Jordan untuk matriks berukuran besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode substitusi pada Subbab 17C dan memperhalus algoritma titik potong Bab 8. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mengurangkan suku negatif di ruas kiri atau lupa mengalikan konstanta di ruas kanan.</p>
  </details>

  <details>
  <summary><h3>E. Aturan Cramer 2x2 untuk sistem berkoefisien umum dan simbolik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus eksplisit Cramer untuk menyelesaikan sistem dua garis sekaligus sangat ampuh untuk soal berparameter huruf atau verifikasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan Cramer $2 \times 2$ untuk menemukan titik potong dua garis dan menganalisis kebergantungan solusi terhadap parameter.</p>
  <h4>Poin bahasan</h4><p>Rumus $x = \frac{\Delta_x}{\Delta}$ dan $y = \frac{\Delta_y}{\Delta}$ untuk sistem $A_1 x + B_1 y = C_1$ dan $A_2 x + B_2 y = C_2$; bukti singkat via eliminasi; keunggulan pada koefisien simbolik/parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta = A_1 B_2 - A_2 B_1$, $\Delta_x = C_1 B_2 - C_2 B_1$, $\Delta_y = A_1 C_2 - A_2 C_1$, berlaku jika $\Delta \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan dalam bentuk standar $Ax + By = C$ (konstanta di ruas kanan!). Hitung $\Delta, \Delta_x, \Delta_y$. Jika $\Delta \neq 0$, maka $x = \frac{\Delta_x}{\Delta}$ dan $y = \frac{\Delta_y}{\Delta}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tentukan titik potong $3x + 4y = 10$ dan $5x - 2y = 8$. Hitung $\Delta = 3(-2) - 4(5) = -26 \neq 0$; $\Delta_x = 10(-2) - 4(8) = -52$; $\Delta_y = 3(8) - 10(5) = -26$. Diperoleh $x = \frac{-52}{-26} = 2$ dan $y = \frac{-26}{-26} = 1$. Uji: $3(2)+4(1)=10$ dan $5(2)-2(1)=8$ (valid). Latihan: Gunakan aturan Cramer untuk menyelesaikan sistem $4x - 3y = 11$ dan $2x + 5y = -1$. Kunci: $\Delta = 26, \Delta_x = 52, \Delta_y = -26$, sehingga $(x, y) = (2, -1)$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada sistem $2 \times 2$ sebagai alat bantu geometri analitik garis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan uji determinan $\Delta$ di Subbab 17B langsung dengan koordinat solusi eksplisit. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $C$ dari bentuk $Ax + By + C = 0$ (ruas kiri) tanpa memindahkan tanda negatifnya ke ruas kanan sehingga tanda $x$ dan $y$ terbalik.</p>
  </details>

  <details>
  <summary><h3>F. Pemilihan strategi penyelesaian paling efisien dan validasi grafik</h3></summary>
  <p><strong>Catatan:</strong> Melatih kepekaan memilih antara metode grafik, substitusi, eliminasi, atau Cramer sesuai struktur angka soal serta memeriksa kewajaran solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode paling ringkas untuk suatu sistem persamaan garis dan melakukan validasi silang dengan sketsa grafik.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan pemilihan metode: grafik untuk estimasi visual/pertidaksamaan, substitusi untuk koefisien $\pm 1$ atau bentuk $y=mx+c$, eliminasi untuk koefisien bulat besar, Cramer untuk sistem simbolik/berparameter; uji substitusi ke kedua persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor efisiensi langkah; verifikasi residu nol $(r_1, r_2) = (0, 0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa struktur koefisien sebelum menghitung: jika bentuk $y = mx + c$, samakan $m_1 x + c_1 = m_2 x + c_2$; jika ada koefisien $\pm 1$, gunakan substitusi; jika koefisien besar/pecahan, gunakan eliminasi; jika memuat parameter huruf, gunakan Cramer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bandingkan penyelesaian sistem $y = 2x - 3$ dan $y = -x + 6$ (metode penyamaan langsung memberi $2x - 3 = -x + 6 \implies x = 3, y = 3$ dalam 2 baris) versus sistem $17x + 19y = 55$ dan $19x + 17y = 53$ (metode jumlah-selisih: jumlahkan kedua persamaan $\implies 36(x+y)=108 \implies x+y=3$, kurangkan $\implies -2(x-y)=2 \implies x-y=-1$, lalu $x=1, y=2$). Latihan: Pilih metode tercepat dan selesaikan sistem simetris $23x + 27y = 77$ dan $27x + 23y = 73$. Kunci: Metode jumlah-selisih memberi $50(x+y) = 150 \implies x+y = 3$ dan $-4(x-y) = 4 \implies x-y = -1$, sehingga $(x, y) = (1, 2)$.</p>
  <h4>Batas Cakupan</h4><p>Penutup bab teknis sistem persamaan; penerapannya pada kasus nyata menjadi fokus penuh Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju pemodelan dua garis pada masalah tarif, biaya, dan titik impas di Bab 18. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu metode (misalnya substitusi pecahan rumit) untuk semua soal padahal eliminasi atau jumlah-selisih jauh lebih singkat dan tahan salah hitung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terapan Tarif, Biaya, dan Titik Impas</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep persamaan garis lurus—penyusunan model, domain kontekstual, tafsir gradien-intersep, sistem dua persamaan, serta fungsi linear sepotong-sepotong (<em>piecewise linear</em>)—untuk menganalisis masalah pengambilan keputusan nyata di bidang ekonomi mikro, tarif layanan, dan optimasi sederhana.</p>
  <details>
  <summary><h3>A. Pemodelan fungsi biaya tetap, biaya variabel, dan pendapatan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan struktur akuntansi manajerial dasar (biaya tetap, biaya variabel, dan harga jual) ke dalam dua persamaan garis pada kuadran pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun fungsi biaya total $C(x)$ dan fungsi pendapatan $R(x)$ beserta makna setiap parameternya.</p>
  <h4>Poin bahasan</h4><p>Komponen biaya tetap ($F$, intersep-$y$); biaya variabel per unit ($v$, gradien biaya); fungsi biaya $C(x) = vx + F$; harga jual per unit ($p$, gradien pendapatan); fungsi pendapatan $R(x) = px$; domain produksi $0 \le x \le x_{\text{kapasitas}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total $C(x) = vx + F$ ($F \ge 0, v > 0$); pendapatan total $R(x) = px$ ($p > 0$); margin kontribusi per unit $p - v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi biaya yang tidak bergantung pada jumlah produksi sebagai $F$, biaya per unit sebagai $v$, dan harga jual per unit sebagai $p$. Pastikan satuan $x$ seragam antara $C(x)$ dan $R(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Usaha konveksi menanggung sewa tempat dan listrik tetap $\text{Rp}4.500.000$/bulan, biaya bahan dan jahit $\text{Rp}45.000$/kemeja, dan menjual kemeja seharga $\text{Rp}75.000$/buah dengan kapasitas maksimal $400$ kemeja/bulan. Modelnya: $C(x) = 45.000x + 4.500.000$ dan $R(x) = 75.000x$ untuk $0 \le x \le 400$, $x \in \mathbb{Z}$. Margin kontribusi per unit adalah $75.000 - 45.000 = \text{Rp}30.000$. Latihan: Usaha kue rumahan menanggung biaya sewa alat $\text{Rp}1.200.000$/bulan, biaya bahan $\text{Rp}18.000$/kotak, harga jual $\text{Rp}30.000$/kotak, dengan kapasitas maksimal $250$ kotak/bulan. Susun $C(x)$, $R(x)$, dan margin kontribusi per kotak. Kunci: $C(x) = 18.000x + 1.200.000$, $R(x) = 30.000x$ ($0 \le x \le 250, x \in \mathbb{Z}$), margin kontribusi $\text{Rp}12.000$/kotak.</p>
  <h4>Batas Cakupan</h4><p>Membatasi asumsi pada harga jual dan biaya variabel konstan (model linear); diskon volume non-linear tidak dibahas kecuali dalam bentuk tarif bertingkat pada Subbab 18D.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 16C dalam konteks ekonomi yang terstruktur untuk persiapan analisis titik impas di Subbab 18B. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan biaya tetap ke dalam $R(x)$ atau membalik posisi biaya variabel dengan harga jual.</p>
  </details>

  <details>
  <summary><h3>B. Analisis titik impas (break-even point) dan fungsi laba linear</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kuantitas dan nilai nominal impas secara aljabar maupun grafis serta merumuskan fungsi laba $P(x) = R(x) - C(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik impas $(x_{\text{BEP}}, y_{\text{BEP}})$, menganalisis daerah rugi vs daerah untung, dan menghitung target penjualan untuk laba tertentu.</p>
  <h4>Poin bahasan</h4><p>Definisi titik impas $R(x) = C(x)$ atau $P(x) = 0$; pembulatan ke atas untuk unit diskret agar tidak rugi; syarat kelayakan usaha ($p > v$); grafik $C(x)$ dan $R(x)$ beserta selisih vertikal sebagai laba/rugi.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi laba $P(x) = R(x) - C(x) = (p - v)x - F$; kuantitas impas $x_{\text{BEP}} = \frac{F}{p - v}$ (syarat $p > v$); pendapatan impas $y_{\text{BEP}} = p \cdot x_{\text{BEP}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $(p - v)x - F = 0 \implies x_{\text{BEP}} = \frac{F}{p - v}$. Jika $x$ wajib bilangan bulat dan $\frac{F}{p-v}$ bukan bilangan bulat, bulatkan ke atas ($\lceil x_{\text{BEP}} \rceil$) untuk unit impas minimum yang aman. Untuk target laba $L$, selesaikan $(p - v)x - F = L \implies x = \frac{F + L}{p - v}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan kasus konveksi Subbab 18A ($C(x) = 45.000x + 4.500.000$, $R(x) = 75.000x$), fungsi laba adalah $P(x) = 30.000x - 4.500.000$. Titik impas: $30.000x = 4.500.000 \implies x_{\text{BEP}} = 150\text{ kemeja}$ dengan omzet $y_{\text{BEP}} = 75.000(150) = \text{Rp}11.250.000$. Untuk meraih laba $\text{Rp}3.000.000$, perlu menjual $x = \frac{4.500.000 + 3.000.000}{30.000} = 250\text{ kemeja}$ (masih di bawah kapasitas $400$). Latihan: Menggunakan model usaha kue $C(x) = 18.000x + 1.200.000$ dan $R(x) = 30.000x$, tentukan titik impas serta jumlah kotak agar memperoleh laba $\text{Rp}900.000$. Kunci: $x_{\text{BEP}} = 100$ kotak ($y_{\text{BEP}} = \text{Rp}3.000.000$); untuk laba $\text{Rp}900.000$ perlu menjual $175$ kotak.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas titik impas produk tunggal dengan fungsi linear; analisis multiproduk dan kurva biaya kuadratik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem dua garis Bab 17 dengan keputusan bisnis konkret. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $x_{\text{BEP}}$ ke bawah pada produk diskret (yang masih menghasilkan rugi kecil), atau lupa memeriksa apakah $x_{\text{BEP}}$ melebihi kapasitas produksi.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan dua paket tarif dan penentuan ambang batas pilihan</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah pemilihan paket layanan (transportasi, internet, sewa alat, atau listrik) dengan membandingkan dua model garis berbeda biaya awal dan tarif per satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan paket tarif mana yang paling hemat pada setiap interval pemakaian berdasarkan titik potong kedua fungsi biaya.</p>
  <h4>Poin bahasan</h4><p>Struktur tarif dasar + tarif pemakaian; identifikasi paket 'biaya tetap rendah, tarif per unit tinggi' vs 'biaya tetap tinggi, tarif per unit rendah'; penentuan ambang batas pemakaian $x^*$ dan wilayah dominasi masing-masing paket.</p>
  <h4>Definisi &amp; notasi</h4><p>Paket A: $T_A(x) = m_A x + c_A$; Paket B: $T_B(x) = m_B x + c_B$; titik temu $x^* = \frac{c_B - c_A}{m_A - m_B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan $T_A(x) = T_B(x)$ untuk memperoleh ambang $x^*$. Uji satu titik di kiri ($x < x^*$) dan satu di kanan ($x > x^*$) untuk memastikan paket mana yang lebih murah di tiap interval.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penyewaan mobil menawarkan Paket Harian $\text{Rp}250.000 + \text{Rp}2.000/\text{km}$ ($T_A(x) = 2.000x + 250.000$) dan Paket Eksekutif $\text{Rp}400.000 + \text{Rp}1.200/\text{km}$ ($T_B(x) = 1.200x + 400.000$). Titik temu: $2.000x + 250.000 = 1.200x + 400.000 \implies 800x = 150.000 \implies x^* = 187{,}5\text{ km}$. Kesimpulan: jika perjalanan $< 187{,}5\text{ km}$, pilih Paket Harian; jika $= 187{,}5\text{ km}$, biaya sama ($\text{Rp}625.000$); jika $> 187{,}5\text{ km}$, Paket Eksekutif lebih hemat. Latihan: Layanan internet P mematok $\text{Rp}100.000/\text{bulan} + \text{Rp}5.000/\text{GB}$, sedangkan layanan Q mematok $\text{Rp}180.000/\text{bulan} + \text{Rp}3.000/\text{GB}$. Tentukan ambang batas pemakaian $x^*$ dan paket termurah untuk pemakaian $55\text{ GB}$. Kunci: Ambang $x^* = 40\text{ GB}$ (biaya sama $\text{Rp}300.000$); untuk $55\text{ GB} > 40\text{ GB}$, Q lebih hemat ($\text{Rp}345.000$ vs $\text{Rp}375.000$).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada dua paket tarif linear; tarif tiga tingkat dibahas pada Subbab 18D.</p>
  <h4>Keterkaitan</h4><p>Memperluas perbandingan dua model dari Subbab 15E menjadi kerangka rekomendasi keputusan terukur. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Menyarankan satu paket tanpa menyebut interval pemakaiannya, atau terbalik menentukan paket mana yang lebih murah di kanan $x^*$.</p>
  </details>

  <details>
  <summary><h3>D. Model tarif bertingkat menggunakan fungsi garis sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi linear sepotong-sepotong (<em>piecewise linear function</em>) untuk memodelkan tarif progresif/degresif listrik, air, pajak, dan ongkos kirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun, mengevaluasi, dan menggambar grafik fungsi garis sepotong-sepotong serta memeriksa kontinuitas pada titik sambungannya.</p>
  <h4>Poin bahasan</h4><p>Pengertian fungsi linear sepotong-sepotong; perbedaan tarif berlaku untuk 'selisih pemakaian di atas ambang' (kontinu, seperti tarif progresif listrik/PDAM) versus 'seluruh pemakaian' (diskontinu loncat); cara membaca grafik bersegmen garis.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi bersyarat $f(x) = \begin{cases} m_1 x + c_1, & 0 \le x \le a \\ f(a) + m_2(x - a), & x > a \end{cases}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tarif bertingkat kontinu (marginal), biaya pada lapisan kedua dihitung sebagai biaya maksimum lapisan pertama ditambah $m_2 (x - a)$, bukan langsung $m_2 x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tarif air mengenakan $\text{Rp}3.000/\text{m}^3$ untuk $10\text{ m}^3$ pertama, dan $\text{Rp}5.000/\text{m}^3$ untuk setiap $\text{m}^3$ berikutnya di atas $10\text{ m}^3$ (ditambah abonemen $\text{Rp}15.000$). Modelnya: untuk $0 \le x \le 10$, $B(x) = 3.000x + 15.000$ (nilai di $x=10$ adalah $\text{Rp}45.000$); untuk $x > 10$, $B(x) = 45.000 + 5.000(x - 10) = 5.000x - 5.000$. Untuk pemakaian $18\text{ m}^3$: $B(18) = 5.000(18) - 5.000 = \text{Rp}85.000$. Latihan: Tarif parkir membebankan $\text{Rp}5.000$ untuk $2\text{ jam}$ pertama (biaya tetap $\text{Rp}5.000$ saat $0 < t \le 2$), lalu $\text{Rp}2.000/\text{jam}$ untuk setiap jam berikutnya ($t > 2$). Susun model $P(t)$ dan hitung biaya parkir untuk $t = 6\text{ jam}$. Kunci: $P(t) = 5.000$ untuk $0 < t \le 2$, dan $P(t) = 5.000 + 2.000(t - 2) = 2.000t + 1.000$ untuk $t > 2$; $P(6) = \text{Rp}13.000$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada segmen-segmen garis lurus (linear sepotong-sepotong); fungsi nilai mutlak umum dipelajari pada cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan bentuk titik-gradien Bab 4 ($y - y_1 = m(x - x_1)$ dengan titik pangkal $(a, f(a))$) dan domain bersyarat Subbab 15C. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh $x$ dengan tarif lapisan kedua ($5.000x + 15.000$) tanpa mengurangi batas $a = 10\text{ m}^3$ pertama.</p>
  </details>

  <details>
  <summary><h3>E. Titik ekstrem fungsi tujuan linear pada daerah layak sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan daerah penyelesaian sistem pertidaksamaan linear (Bab 14) dengan evaluasi titik pojok untuk mencari biaya minimum atau laba maksimum pada kasus dua kendala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan titik pojok daerah layak segiempat/segitiga sederhana dan menentukan nilai optimum fungsi tujuan linear $Z = px + qy$.</p>
  <h4>Poin bahasan</h4><p>Pengertian fungsi tujuan (objektif) $Z = px + qy$ sebagai keluarga garis sejajar (garis selidik); teorema titik pojok (nilai maksimum/minimum tercapai di salah satu titik sudut daerah layak tertutup); evaluasi numerik seluruh titik pojok.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi tujuan $Z(x, y) = px + qy$; himpunan titik pojok $\{V_1, V_2, \dots, V_k\}$ dari daerah layak tertutup Bab 14.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gambar atau tentukan koordinat seluruh titik pojok daerah layak dengan mencari perpotongan garis batas yang aktif (Bab 17). 2) Substitusikan tiap titik pojok ke $Z(x, y)$. 3) Pilih nilai terbesar untuk maksimasi atau terkecil untuk minimasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengrajin membuat $x$ meja dan $y$ kursi dengan kendala kayu $2x + y \le 40$, waktu kerja $x + y \le 25$, serta $x \ge 0, y \ge 0$. Titik pojok daerah layak adalah $(0, 0)$, $(20, 0)$, $(0, 25)$, dan perpotongan $2x+y=40$ dengan $x+y=25$ yaitu $(15, 10)$. Jika laba per meja $\text{Rp}300.000$ dan per kursi $\text{Rp}200.000$, maka $Z(x, y) = 300.000x + 200.000y$. Uji titik pojok: $Z(0,0)=0$, $Z(20,0)=6.000.000$, $Z(0,25)=5.000.000$, $Z(15,10)=4.500.000 + 2.000.000 = 6.500.000$. Laba maksimum adalah $\text{Rp}6.500.000$ pada produksi $15$ meja dan $10$ kursi. Latihan: Tentukan nilai maksimum $Z = 50.000x + 40.000y$ dengan kendala $x + 2y \le 10$, $2x + y \le 14$, $x \ge 0$, $y \ge 0$. Kunci: Titik pojok daerah layak adalah $(0,0)$, $(7,0)$, $(0,5)$, dan $(6,2)$; nilai maksimum $Z(6, 2) = 50.000(6) + 40.000(2) = 380.000$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengenalkan optimasi linear dua variabel berdaerah tertutup sederhana (2–3 kendala utama) sebagai puncak aplikasi garis lurus; metode simpleks dibahas pada Riset Operasi.</p>
  <h4>Keterkaitan</h4><p>Mensintesiskan Bab 13–14 (daerah layak pertidaksamaan) dan Bab 17 (titik potong sistem garis) secara utuh. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik potong dua garis batas yang sebenarnya berada di luar daerah layak (melanggar kendala lain) ke dalam daftar kandidat titik pojok.</p>
  </details>

  <details>
  <summary><h3>F. Sintesis studi kasus terpadu dan daftar periksa validasi model garis</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan satu proyek kasus multi-tahap yang menuntut pembaca memadukan seluruh keterampilan dari Bab 1 hingga Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan studi kasus terapan multi-tahap secara mandiri dan memeriksa keabsahan matematis serta kewajaran fisis jawabannya.</p>
  <h4>Poin bahasan</h4><p>Alur lengkap pemecahan masalah garis lurus: ekstraksi data/narasi $\to$ penyusunan persamaan dan domain $\to$ penyelesaian sistem atau pertidaksamaan $\to$ tafsir hasil dan uji sensitivitas; daftar periksa validasi 5 butir (satuan, gradien, intersep, domain, substitusi balik).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa 5 langkah validasi model linear; ringkasan keterkaitan antarbentuk persamaan garis ($y = mx + c$, $y - y_1 = m(x - x_1)$, $Ax + By + C = 0$, $x \cos\alpha + y \sin\alpha = p$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan alur 5 langkah secara berurutan pada setiap kasus terapan, dan pastikan tidak ada langkah yang melanggar syarat domain ($B \neq 0$, $m_1 m_2 = -1$, $x \ge 0$, atau pembulatan unit diskret).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terpadu: Sebuah perusahaan logistik membandingkan dua skema pengiriman untuk rute sejauh $d$ km ($d \ge 0$). Armada internal memiliki biaya operasional linear yang tercatat sebesar $\text{Rp}550.000$ untuk $50\text{ km}$ dan $\text{Rp}850.000$ untuk $150\text{ km}$; sedangkan vendor eksternal mengenakan tarif $\text{Rp}4.500/\text{km}$ tanpa biaya tetap ($V(d) = 4.500d$). Langkah 1 (Penyusunan model Bab 5): $m = \frac{850.000 - 550.000}{150 - 50} = 3.000\text{ Rp/km}$, sehingga $I(d) = 3.000(d - 50) + 550.000 = 3.000d + 400.000$ (biaya tetap $\text{Rp}400.000$). Langkah 2 (Domain anggaran Bab 13): jika anggaran per perjalanan maksimal $\text{Rp}1.300.000$, armada internal memenuhi $3.000d + 400.000 \le 1.300.000 \implies d \le 300\text{ km}$. Langkah 3 (Titik impas Bab 17 & 18C): samakan $3.000d + 400.000 = 4.500d \implies 1.500d = 400.000 \implies d^* = \frac{800}{3} \approx 266{,}67\text{ km}$ dengan biaya sama $\text{Rp}1.200.000$. Keputusan: untuk rute $0 \le d < 266{,}67\text{ km}$ gunakan vendor eksternal; untuk $266{,}67 < d \le 300\text{ km}$ gunakan armada internal. Latihan akhir buku: Sebuah percetakan menyusun biaya buku $C(x)$ dari dua data: $(100\text{ eks}, \text{Rp}2.500.000)$ dan $(300\text{ eks}, \text{Rp}5.500.000)$, serta menjual buku seharga $\text{Rp}25.000/\text{eks}$. Tentukan fungsi $C(x)$, fungsi laba $P(x)$, titik impas $x_{\text{BEP}}$, dan jumlah cetak agar laba mencapai $\text{Rp}1.500.000$ dengan syarat anggaran biaya $C(x) \le \text{Rp}7.000.000$. Kunci: $C(x) = 15.000x + 1.000.000$; $P(x) = 10.000x - 1.000.000$; $x_{\text{BEP}} = 100\text{ eks}$; target laba $\text{Rp}1.500.000$ tercapai pada $x = 250\text{ eks}$ dengan biaya $C(250) = \text{Rp}4.750.000 \le \text{Rp}7.000.000$ (layak).</p>
  <h4>Batas Cakupan</h4><p>Menjadi penutup resmi Buku 11; jembatan menuju persamaan lingkaran (Buku 12) dan irisan kerucut (Buku 13) dalam rumpun 03. Geometri Analitik.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alur belajar Buku 11 dari Bab 1 sampai Bab 18 sekaligus menutup batas cakupan sebelum Buku 12. Sumber: Abramson (2021), College Algebra 2e, Bab 7.1; Fuller &amp; Tarwater (1992), Analytic Geometry.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil hitungan aljabar mentah tanpa mengaitkannya kembali dengan pertanyaan keputusan pada soal cerita atau tanpa mengecek satuan akhir.</p>
  </details>

</details>
