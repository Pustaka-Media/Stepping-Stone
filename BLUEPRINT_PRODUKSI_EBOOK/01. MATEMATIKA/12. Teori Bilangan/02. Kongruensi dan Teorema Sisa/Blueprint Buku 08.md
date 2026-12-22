<h1>Teorema Sisa Cina dan Sistem Kongruensi Simultan</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> Teorema Sisa Cina, sistem kongruensi simultan, serta konstruksi solusi unik modulo hasil kali; kongruensi tunggalnya menjadi milik Buku 06-07, penerapan kalender serta penjadwalannya menjadi milik Buku 34-35, aplikasi kriptografinya menjadi milik cabang Aljabar Buku 35.</p>

<details>
<summary><h2>Bab 1: Gagasan sistem kongruensi simultan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gagasan sistem kongruensi simultan secara berurutan melalui: Beberapa syarat sisa sekaligus, Contoh kasus klasik Sunzi Suanjing, Ruang solusi sebagai irisan deret aritmetik, Memeriksa hasil terhadap semua syarat, Menyimpulkan himpunan solusi umum. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Beberapa syarat sisa sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan beberapa syarat pembagian pada satu bilangan bulat yang sama dalam kerangka Gagasan sistem kongruensi simultan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menerjemahkan syarat sisa berbilang menjadi notasi sistem kongruensi simultan dan menemukan solusi terkecil melalui irisan barisan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menafsirkan beberapa syarat pembagian pada satu bilangan bulat yang sama.</li><li>Prasyarat: Definisi dasar kongruensi modulo dan sisa pembagian Euclid.</li><li>Batas penerapan: Pengenalan ide sistem simultan; pembuktian formal Teorema Sisa Cina dibahas mulai Bab 2.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem kongruensi simultan menuntut satu bilangan bulat $x$ memenuhi serentak beberapa relasi $x \equiv a_i \pmod{m_i}$ untuk $i=1,2,\dots,k$. Berbeda dari kongruensi tunggal, setiap syarat menyaring himpunan kandidat solusi secara bersamaan sehingga irisan kelas sisa menjadi objek utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Sistem kongruensi simultan menuntut satu bilangan bulat $x$ memenuhi serentak beberapa relasi $x \equiv a_i \pmod{m_i}$ untuk $i=1,2,\dots,k$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencari bilangan $x$ yang bersisa $2$ dibagi $3$ sekaligus bersisa $3$ dibagi $5$ menghasilkan irisan barisan $\{2,5,8,11,\dots\}$ dan $\{3,8,13,\dots\}$, yaitu $x \equiv 8 \pmod{15}$. Latihan: daftarkan tiga solusi positif pertama untuk $x \equiv 1 \pmod{4}$ dan $x \equiv 2 \pmod{5}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan ide sistem simultan; pembuktian formal Teorema Sisa Cina dibahas mulai Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini membuka fondasi seluruh buku dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa solusi sistem cukup memenuhi salah satu syarat sisa, padahal semua relasi wajib berlaku bersamaan.</p>

  </details>

  <details>
  <summary><h3>B. Contoh kasus klasik Sunzi Suanjing</h3></summary>

  <p><strong>Catatan:</strong> Menelusuri persoalan bersejarah tiga modulus 3, 5, dan 7 dalam kerangka Gagasan sistem kongruensi simultan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu merekonstruksi dan memverifikasi solusi sistem klasik $(2,3),(3,5),(2,7)$ serta menuliskan keluarga solusinya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menelusuri persoalan bersejarah tiga modulus 3, 5, dan 7.</li><li>Prasyarat: Konsep irisan barisan aritmetik dan notasi modulo.</li><li>Batas penerapan: Konteks sejarah sebagai motivasi; rincian kalender Tiongkok kuno dirujuk ke buku aplikasi kalender.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Naskah klasik abad ke-3 hingga ke-5 Masehi <em>Sunzi Suanjing</em> memuat soal mencari bilangan benda yang bersisa $2$ dibagi $3$, bersisa $3$ dibagi $5$, dan bersisa $2$ dibagi $7$. Jawaban kanonik terkecilnya $23$ dan berulang setiap kelipatan $105 = 3 \times 5 \times 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Naskah klasik abad ke-3 hingga ke-5 Masehi <em>Sunzi Suanjing</em> memuat soal mencari bilangan benda yang bersisa $2$ dibagi $3$, bersisa $3$ dibagi $5$, dan bersisa $2$ dibagi $7$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa $23 = 7(3)+2$, $23 = 4(5)+3$, dan $23 = 3(7)+2$, sehingga $x \equiv 23 \pmod{105}$. Latihan: ubah sisa pada modulus $5$ menjadi $1$ lalu temukan solusi terkecilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Konteks sejarah sebagai motivasi; rincian kalender Tiongkok kuno dirujuk ke buku aplikasi kalender.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira angka $23$ adalah satu-satunya solusi, padahal seluruh $23 + 105k$ memenuhi sistem.</p>

  </details>

  <details>
  <summary><h3>C. Ruang solusi sebagai irisan deret aritmetik</h3></summary>

  <p><strong>Catatan:</strong> Memvisualisasikan setiap kongruensi sebagai deret aritmetik pada bilangan bulat dalam kerangka Gagasan sistem kongruensi simultan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyatakan sistem sebagai irisan deret aritmetik dan menentukan periodenya melalui $\operatorname{kpk}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memvisualisasikan setiap kongruensi sebagai deret aritmetik pada bilangan bulat.</li><li>Prasyarat: Suku umum deret aritmetik dan kelipatan persekutuan terkecil.</li><li>Batas penerapan: Representasi deret satu variabel; generalisasi vektor beberapa variabel dirujuk ke artikel multivariabel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kongruensi $x \equiv a_i \pmod{m_i}$ ekuivalen dengan $x = a_i + m_i t_i$. Irisan dua deret aritmetik, jika tidak kosong, selalu membentuk satu deret aritmetik baru dengan beda sebesar $\operatorname{kpk}(m_1, m_2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Setiap kongruensi $x \equiv a_i \pmod{m_i}$ ekuivalen dengan $x = a_i + m_i t_i$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x = 3 + 4t_1$ dan $x = 2 + 9t_2$ beririsan di $x = 11$ lalu berulang dengan beda $\operatorname{kpk}(4,9)=36$, yaitu $x \equiv 11 \pmod{36}$. Latihan: tentukan beda deret irisan untuk modulus $6$ dan $10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi deret satu variabel; generalisasi vektor beberapa variabel dirujuk ke artikel multivariabel.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil hasil kali $m_1 m_2$ sebagai beda irisan padahal modulus tidak koprima.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa hasil terhadap semua syarat</h3></summary>

  <p><strong>Catatan:</strong> Prosedur verifikasi menyeluruh tanpa melewatkan satu pun modulus dalam kerangka Gagasan sistem kongruensi simultan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memverifikasi setiap kandidat solusi pada seluruh persamaan dan menolak kandidat yang melanggar satu syarat saja.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Prosedur verifikasi menyeluruh tanpa melewatkan satu pun modulus.</li><li>Prasyarat: Operasi pembagian Euclid dan reduksi sisa positif.</li><li>Batas penerapan: Verifikasi manual dan tabular; teknik verifikasi algoritma komputer dirinci pada Bab 11.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji balik wajib menghitung $x \bmod m_i$ untuk setiap $i$ dan mencocokkannya dengan $a_i \bmod m_i$. Kesalahan satu langkah aljabar sering muncul saat menggabungkan dua suku besar sehingga pengecekan akhir menjadi jaring pengaman paling efektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Uji balik wajib menghitung $x \bmod m_i$ untuk setiap $i$ dan mencocokkannya dengan $a_i \bmod m_i$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kandidat $x = 49$ untuk sistem $(1,8)$ dan $(5,11)$ lolos uji karena $49 = 6(8)+1$ dan $49 = 4(11)+5$. Latihan: periksa apakah $x = 127$ memenuhi sistem $(1,3),(2,5),(2,7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi manual dan tabular; teknik verifikasi algoritma komputer dirinci pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa solusi hanya dengan menjumlahkan sisa tanpa menghitung ulang sisa masing-masing modulus.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan himpunan solusi umum</h3></summary>

  <p><strong>Catatan:</strong> Menulis kesimpulan solusi secara kanonik dalam interval $[0, M-1]$ dalam kerangka Gagasan sistem kongruensi simultan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu merangkum seluruh solusi bulat dalam bentuk $x \equiv r \pmod{M}$ dengan $0 \le r < M$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menulis kesimpulan solusi secara kanonik dalam interval $[0, M-1]$.</li><li>Prasyarat: Kelas residu modulo $M$ dan syarat ketunggalan.</li><li>Batas penerapan: Notasi solusi akhir sistem; penentuan solusi terbesar di bawah batas atas dibahas di Bab 10.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila satu solusi khusus $x_0$ telah ditemukan dan periode gabungan adalah $M$, himpunan seluruh solusi bulatnya adalah $\{x_0 + kM : k \in \mathbb{Z}\}$. Bentuk standar penyajian menuliskan residu terkecil non-negatif $r = x_0 \bmod M$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Bila satu solusi khusus $x_0$ telah ditemukan dan periode gabungan adalah $M$, himpunan seluruh solusi bulatnya adalah $\{x_0 + kM : k \in \mathbb{Z}\}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari $x \equiv 192 \pmod{385}$, solusi terkecil positifnya $192$ dan solusi berikutnya $577$. Latihan: tuliskan bentuk kanonik untuk $x_0 = -13$ modulo $35$.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi solusi akhir sistem; penentuan solusi terbesar di bawah batas atas dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 2. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan jawaban akhir berupa bilangan negatif atau lebih besar dari $M-1$ saat soal meminta residu kanonik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teorema sisa cina</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Teorema sisa cina secara berurutan melalui: Pernyataan formal untuk dua modulus, Bukti eksistensi dengan identitas Bezout, Bukti ketunggalan modulo hasil kali, Perluasan ke k modulus koprima berpasangan, Tafsir isomorfisma gelanggang, Akibat pada fungsi Euler dan sistem unit. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Pernyataan formal untuk dua modulus</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan eksistensi dan ketunggalan untuk pasangan modulus koprima dalam kerangka Teorema sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyatakan hipotesis dan kesimpulan teorema dua modulus secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merumuskan eksistensi dan ketunggalan untuk pasangan modulus koprima.</li><li>Prasyarat: Definisi faktor persekutuan terbesar dan sifat koprima.</li><li>Batas penerapan: Kasus dua modulus koprima; kasus tidak koprima ditangani pada Bab 6.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\operatorname{fpb}(m_1, m_2) = 1$, maka untuk setiap bilangan bulat $a_1, a_2$ terdapat tepat satu kelas sisa $x \pmod{m_1 m_2}$ yang memenuhi $x \equiv a_1 \pmod{m_1}$ dan $x \equiv a_2 \pmod{m_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika $\operatorname{fpb}(m_1, m_2) = 1$, maka untuk setiap bilangan bulat $a_1, a_2$ terdapat tepat satu kelas sisa $x \pmod{m_1 m_2}$ yang memenuhi $x \equiv a_1 \pmod{m_1}$ dan $x \equiv a_2 \pmod{m_2}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $\operatorname{fpb}(5,7)=1$, sistem $x \equiv 2 \pmod{5}$ dan $x \equiv 4 \pmod{7}$ memiliki tepat satu solusi modulo $35$, yakni $x \equiv 32 \pmod{35}$. Latihan: buktikan eksistensi solusi untuk $(a_1, a_2) = (3, 1)$ dengan modulus $4$ dan $9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus dua modulus koprima; kasus tidak koprima ditangani pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 1 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema dua modulus tanpa memeriksa syarat $\operatorname{fpb}(m_1, m_2) = 1$ terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Bukti eksistensi dengan identitas Bezout</h3></summary>

  <p><strong>Catatan:</strong> Membangun solusi eksplisit dari kombinasi linear $u m_1 + v m_2 = 1$ dalam kerangka Teorema sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menurunkan rumus solusi dua modulus dari identitas Bezout tanpa menghafal buta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membangun solusi eksplisit dari kombinasi linear $u m_1 + v m_2 = 1$.</li><li>Prasyarat: Algoritma Euclid diperluas dan identitas Bezout.</li><li>Batas penerapan: Bukti konstruktif untuk dua modulus; perluasan induktif dibahas pada Subbab D.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\operatorname{fpb}(m_1, m_2)=1$, terdapat $u, v \in \mathbb{Z}$ sehingga $u m_1 + v m_2 = 1$. Pilih $x = a_1 v m_2 + a_2 u m_1$; reduksi modulo $m_1$ memberi $a_1(1 - u m_1) \equiv a_1$ dan modulo $m_2$ memberi $a_2(1 - v m_2) \equiv a_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Karena $\operatorname{fpb}(m_1, m_2)=1$, terdapat $u, v \in \mathbb{Z}$ sehingga $u m_1 + v m_2 = 1$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m_1=5, m_2=7$, didapat $3(5) + (-2)(7) = 1$; bagi $(a_1,a_2)=(2,4)$, hitung $x = 2(-14) + 4(15) = 32 \pmod{35}$. Latihan: gunakan Bezout untuk $(3,8)$ dan $(2,11)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti konstruktif untuk dua modulus; perluasan induktif dibahas pada Subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar koefisien $u m_1$ dan $v m_2$ ketika mengalikan dengan $a_1$ dan $a_2$.</p>

  </details>

  <details>
  <summary><h3>C. Bukti ketunggalan modulo hasil kali</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan selisih dua solusi habis dibagi oleh $m_1 m_2$ dalam kerangka Teorema sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan ketunggalan solusi menggunakan sifat keterbagian bilangan koprima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menunjukkan selisih dua solusi habis dibagi oleh $m_1 m_2$.</li><li>Prasyarat: Lema Euclid tentang keterbagian hasil kali dua bilangan koprima.</li><li>Batas penerapan: Ketunggalan kelas residu; tidak menuntut hanya satu bilangan bulat dalam $\mathbb{Z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Andaikan $x$ dan $y$ keduanya memenuhi sistem. Maka $m_1 \mid (x-y)$ dan $m_2 \mid (x-y)$. Karena $\operatorname{fpb}(m_1,m_2)=1$, lema Euclid menjamin $m_1 m_2 \mid (x-y)$, sehingga $x \equiv y \pmod{m_1 m_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Andaikan $x$ dan $y$ keduanya memenuhi sistem. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua solusi $x=32$ dan $y=67$ untuk modulus $5$ dan $7$ memiliki selisih $35$, habis dibagi oleh $5 \times 7 = 35$. Latihan: jelaskan mengapa argumen ini gagal jika $m_1=6, m_2=9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketunggalan kelas residu; tidak menuntut hanya satu bilangan bulat dalam $\mathbb{Z}$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut dua solusi berbeda sebagai kontradiksi ketunggalan padahal keduanya kongruen modulo $m_1 m_2$.</p>

  </details>

  <details>
  <summary><h3>D. Perluasan ke k modulus koprima berpasangan</h3></summary>

  <p><strong>Catatan:</strong> Membedakan koprima berpasangan dari koprima bersama-sama dalam kerangka Teorema sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membedakan koprima berpasangan dan bersama serta membuktikan induksi untuk $k$ modulus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membedakan koprima berpasangan dari koprima bersama-sama.</li><li>Prasyarat: Induksi matematika dan sifat $\operatorname{fpb}(a, bc) = 1$.</li><li>Batas penerapan: Hipotesis koprima berpasangan untuk teorema klasik; syarat relaksasi oleh Ore dibahas pada Bab 6.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k$ modulus $m_1,\dots,m_k$ yang koprima berpasangan ($\operatorname{fpb}(m_i, m_j)=1$ untuk $i \neq j$), terdapat tepat satu solusi modulo $M = \prod_{i=1}^k m_i$. Bukti induksi menggabungkan $k-1$ modulus pertama menjadi $M' = m_1\cdots m_{k-1}$ yang tetap koprima dengan $m_k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk $k$ modulus $m_1,\dots,m_k$ yang koprima berpasangan ($\operatorname{fpb}(m_i, m_j)=1$ untuk $i \neq j$), terdapat tepat satu solusi modulo $M = \prod_{i=1}^k m_i$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(6, 10, 15)$ koprima bersama ($\operatorname{fpb}=1$), tetapi tidak koprima berpasangan sehingga teorema klasik tidak berlaku langsung; berbeda dengan $(3, 5, 7)$ yang koprima berpasangan. Latihan: uji pasangan dari $\{4, 9, 25\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hipotesis koprima berpasangan untuk teorema klasik; syarat relaksasi oleh Ore dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\operatorname{fpb}(m_1, m_2, \dots, m_k) = 1$ sudah cukup untuk menjamin solusi tunggal modulo $M$.</p>

  </details>

  <details>
  <summary><h3>E. Tafsir isomorfisma gelanggang</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan sistem sisa dengan pemetaan $\mathbb{Z}/M\mathbb{Z} \cong \prod \mathbb{Z}/m_i\mathbb{Z}$ dalam kerangka Teorema sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memetakan operasi aritmetik antara $\mathbb{Z}/M\mathbb{Z}$ dan ruang tupel residu komponen demi komponen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghubungkan sistem sisa dengan pemetaan $\mathbb{Z}/M\mathbb{Z} \cong \prod \mathbb{Z}/m_i\mathbb{Z}$.</li><li>Prasyarat: Konsep dasar homomorfisma dan bijeksi antarhimpunan hingga.</li><li>Batas penerapan: Perspektif aljabar tingkat pengantar; perluasan ke Daerah Ideal Utama dirujuk ke buku Aljabar Abstrak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $\Phi(x \bmod M) = (x \bmod m_1, \dots, x \bmod m_k)$ mempertahankan penjumlahan dan perkalian. Karena kedua sisi berkardinalitas $M$ dan inti pemetaan trivial akibat ketunggalan CRT, $\Phi$ merupakan isomorfisma gelanggang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Pemetaan $\Phi(x \bmod M) = (x \bmod m_1, \dots, x \bmod m_k)$ mempertahankan penjumlahan dan perkalian. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $\mathbb{Z}/15\mathbb{Z} \cong \mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z}$, elemen $8 \mapsto (2,3)$ dan $7 \mapsto (1,2)$, maka $8+7=15\equiv 0 \mapsto (0,0)$ dan $8\cdot 7 = 56 \equiv 11 \mapsto (2,1)$. Latihan: hitung citra $4 \cdot 9$ di $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perspektif aljabar tingkat pengantar; perluasan ke Daerah Ideal Utama dirujuk ke buku Aljabar Abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa kedua gelanggang harus memiliki jumlah elemen sama agar injektivitas otomatis menjamin surjektivitas.</p>

  </details>

  <details>
  <summary><h3>F. Akibat pada fungsi Euler dan sistem unit</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sifat multiplikatif $\varphi(mn) = \varphi(m)\varphi(n)$ dari CRT dalam kerangka Teorema sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan struktural mengapa unit modulo $M$ terpecah menjadi produk unit modulo faktor koprimanya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menurunkan sifat multiplikatif $\varphi(mn) = \varphi(m)\varphi(n)$ dari CRT.</li><li>Prasyarat: Definisi fungsi totien Euler dan elemen terbalikkan modulo $M$.</li><li>Batas penerapan: Konsekuensi struktural langsung CRT; kajian fungsi aritmetik mendalam menjadi fokus rumpun 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elemen $x \bmod M$ koprima dengan $M$ tepat bila $x \bmod m_i$ koprima dengan setiap $m_i$. Dengan isomorfisma CRT, grup unit $(\mathbb{Z}/M\mathbb{Z})^\times \cong \prod (\mathbb{Z}/m_i\mathbb{Z})^\times$, sehingga $\varphi(M) = \prod \varphi(m_i)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Elemen $x \bmod M$ koprima dengan $M$ tepat bila $x \bmod m_i$ koprima dengan setiap $m_i$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\varphi(35) = \varphi(5)\varphi(7) = 4 \times 6 = 24$. Nilai unit di $\mathbb{Z}/35\mathbb{Z}$ berpasangan satu-satu dengan $24$ tupel koprima di $\mathbb{Z}/5\mathbb{Z} \times \mathbb{Z}/7\mathbb{Z}$. Latihan: hitung $\varphi(105)$ melalui pemetaan unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsekuensi struktural langsung CRT; kajian fungsi aritmetik mendalam menjadi fokus rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 3. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus perkalian $\varphi(mn)=\varphi(m)\varphi(n)$ ketika $\operatorname{fpb}(m,n) > 1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Konstruksi solusi langsung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Konstruksi solusi langsung secara berurutan melalui: Mendefinisikan modulus parsial M_i, Mencari invers modular y_i, Kombinasi linear Lagrange-CRT, Metode substitusi bertahap, Algoritma Garner (representasi radiks campuran). Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Mendefinisikan modulus parsial M_i</h3></summary>

  <p><strong>Catatan:</strong> Menghitung hasil kali seluruh modulus selain $m_i$ dalam kerangka Konstruksi solusi langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung $M$ dan seluruh $M_i$ serta memeriksa $\operatorname{fpb}(M_i, m_i)=1$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung hasil kali seluruh modulus selain $m_i$.</li><li>Prasyarat: Koprima berpasangan dan perkalian modulus.</li><li>Batas penerapan: Definisi dan sifat keterbagian $M_i$; perhitungan invers dibahas pada Subbab B.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Didefinisikan $M = \prod_{i=1}^k m_i$ dan $M_i = M / m_i$. Karena semua modulus koprima berpasangan, $M_i$ habis dibagi setiap $m_j$ untuk $j \neq i$, sekaligus memenuhi $\operatorname{fpb}(M_i, m_i) = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Didefinisikan $M = \prod_{i=1}^k m_i$ dan $M_i = M / m_i$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(m_1, m_2, m_3) = (3, 5, 7)$, $M = 105$, sehingga $M_1 = 35$, $M_2 = 21$, dan $M_3 = 15$. Latihan: tentukan $M_1, M_2, M_3$ untuk modulus $(4, 9, 11)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi dan sifat keterbagian $M_i$; perhitungan invers dibahas pada Subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 2 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membagi $M$ dengan $a_i$ (sisa) alih-alih $m_i$ (modulus).</p>

  </details>

  <details>
  <summary><h3>B. Mencari invers modular y_i</h3></summary>

  <p><strong>Catatan:</strong> Menemukan $y_i$ sedemikian sehingga $M_i y_i \equiv 1 \pmod{m_i}$ dalam kerangka Konstruksi solusi langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mereduksi $M_i \bmod m_i$ dan memperoleh invers $y_i$ yang terverifikasi memenuhi $M_i y_i \equiv 1 \pmod{m_i}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menemukan $y_i$ sedemikian sehingga $M_i y_i \equiv 1 \pmod{m_i}$.</li><li>Prasyarat: Algoritma Euclid diperluas dan aritmetik invers modulo.</li><li>Batas penerapan: Pencarian invers dalam konteks CRT; teori umum invers modular dibahas pada buku pendahulunya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi dahulu $M_i \bmod m_i$ agar angkanya kecil, lalu cari invers $y_i$ dengan algoritma Euclid diperluas atau inspeksi pada modulus kecil. Setiap suku basis $e_i = M_i y_i$ bernilai $1 \pmod{m_i}$ dan $0 \pmod{m_j}$ untuk $j \neq i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $M_i = M/m_i$, reduksi $r_i = M_i \bmod m_i$, lalu selesaikan $r_i y_i \equiv 1 \pmod{m_i}$ dengan algoritma Euclid diperluas sehingga $e_i = M_i y_i$ memenuhi $e_i \equiv 1 \pmod{m_i}$ dan $e_i \equiv 0 \pmod{m_j}$ ($j \neq i$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(3,5,7)$, $M_1=35\equiv 2\pmod{3} \implies y_1=2$; $M_2=21\equiv 1\pmod{5} \implies y_2=1$; $M_3=15\equiv 1\pmod{7} \implies y_3=1$. Latihan: hitung $y_i$ untuk modulus $(5,7,11)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencarian invers dalam konteks CRT; teori umum invers modular dibahas pada buku pendahulunya.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil invers $M_i$ modulo $M$ alih-alih modulo $m_i$ (invers modulo $M$ bahkan tidak ada!).</p>

  </details>

  <details>
  <summary><h3>C. Kombinasi linear Lagrange-CRT</h3></summary>

  <p><strong>Catatan:</strong> Menyusun solusi eksplisit $x \equiv \sum a_i M_i y_i \pmod{M}$ dalam kerangka Konstruksi solusi langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun basis ortogonal $e_i$ dan menggunakannya ulang untuk berbagai vektor sisa pada modulus tetap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun solusi eksplisit $x \equiv \sum a_i M_i y_i \pmod{M}$.</li><li>Prasyarat: Modulus parsial $M_i$ dan invers $y_i$ dari Subbab A-B.</li><li>Batas penerapan: Formula langsung untuk modulus koprima; pembaruan berulang disajikan pada Subbab D.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seperti interpolasi Lagrange, elemen ortogonal $e_i = M_i y_i$ bekerja sebagai saklar biner: bernilai $1$ pada modulus ke-$i$ dan $0$ pada modulus lainnya. Karena itu $x = \sum_{i=1}^k a_i e_i$ otomatis tepat memenuhi setiap $a_i \pmod{m_i}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun $M_i = M/m_i$ dan invers $y_i = M_i^{-1} \bmod m_i$, lalu hitung $x = \left(\sum_{i=1}^k a_i M_i y_i\right) \bmod M$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(2,3),(3,5),(2,7)$: $e_1=70, e_2=21, e_3=15$, sehingga $x = 2(70) + 3(21) + 2(15) = 233 \equiv 23 \pmod{105}$. Latihan: gunakan basis $e_i$ yang sama untuk sisa $(1, 4, 5)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Formula langsung untuk modulus koprima; pembaruan berulang disajikan pada Subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi jumlah akhir modulo $M$ sehingga menyajikan $233$ sebagai sisa terkecil.</p>

  </details>

  <details>
  <summary><h3>D. Metode substitusi bertahap</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan persamaan satu per satu tanpa menghitung semua $M_i$ dalam kerangka Konstruksi solusi langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyelesaikan sistem 2 hingga 3 modulus dengan substitusi berantai secara rapi dan bebas salah tanda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan persamaan satu per satu tanpa menghitung semua $M_i$.</li><li>Prasyarat: Penyelesaian kongruensi linear satu variabel.</li><li>Batas penerapan: Prosedur iteratif untuk perhitungan tangan cepat dan sistem tidak koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tulis $x = a_1 + m_1 t$, substitusikan ke $x \equiv a_2 \pmod{m_2}$, selesaikan $m_1 t \equiv a_2 - a_1 \pmod{m_2}$ untuk mendapatkan $t = t_0 + m_2 s$, lalu peroleh $x \equiv a_1 + m_1 t_0 \pmod{m_1 m_2}$. Ulangi hingga persamaan terakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Tulis $x = a_1 + m_1 t$, substitusikan ke $x \equiv a_2 \pmod{m_2}$, selesaikan $m_1 t \equiv a_2 - a_1 \pmod{m_2}$ untuk mendapatkan $t = t_0 + m_2 s$, lalu peroleh $x \equiv a_1 + m_1 t_0 \pmod{m_1 m_2}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari $x = 2 + 5t$ ke $x \equiv 4 \pmod{7}$: $5t \equiv 2 \pmod{7} \implies t \equiv 2 \cdot 3 = 6 \pmod{7}$, maka $x \equiv 2 + 30 = 32 \pmod{35}$. Latihan: lanjutkan ke syarat $x \equiv 1 \pmod{11}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur iteratif untuk perhitungan tangan cepat dan sistem tidak koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $t_0$ dengan $m_1$ atau salah memperbarui modulus baru menjadi penjumlahan, bukan hasil kali.</p>

  </details>

  <details>
  <summary><h3>E. Algoritma Garner (representasi radiks campuran)</h3></summary>

  <p><strong>Catatan:</strong> Menghindari bilangan besar antara dengan bentuk $x = c_0 + c_1 m_1 + c_2 m_1 m_2 + \dots$ dalam kerangka Konstruksi solusi langsung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi tupel residu ke representasi radiks campuran Garner dan merekonstruksi nilainya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghindari bilangan besar antara dengan bentuk $x = c_0 + c_1 m_1 + c_2 m_1 m_2 + \dots$.</li><li>Prasyarat: Invers antarmodulus $r_{ij} = m_i^{-1} \bmod m_j$.</li><li>Batas penerapan: Teknik numerik dasar CRT; implementasi bignum skala industri dirujuk ke pustaka kriptografi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma Garner menuliskan solusi dalam basis radiks campuran sehingga setiap koefisien $0 \le c_i < m_{i+1}$ dihitung hanya menggunakan aritmetik kecil modulo $m_{i+1}$, jauh lebih aman terhadap limpahan bit (overflow) pada komputasi nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $c_0 = a_1 \bmod m_1$. Untuk $i=2,\dots,k$, hitung residu sementara $x_{i-1} \bmod m_i$ dan invers kumulatif $(\prod_{j<i} m_j)^{-1} \bmod m_i$, lalu peroleh $c_{i-1} = (a_i - x_{i-1})(\prod_{j<i} m_j)^{-1} \bmod m_i$ dan $x = \sum_{t=0}^{k-1} c_t \prod_{j \le t} m_j$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(2,3),(3,5),(2,7)$: $c_0 = 2$; $c_1 = (3-2)\cdot 3^{-1} \bmod 5 = 1\cdot 2 = 2$; $c_2 = (2 - (2+6))\cdot (3\cdot 5)^{-1} \bmod 7 = (-6)\cdot 1 = 1 \bmod 7$. Maka $x = 2 + 2(3) + 1(15) = 23$. Latihan: ulangi Garner untuk $(1,3),(2,5),(4,7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik numerik dasar CRT; implementasi bignum skala industri dirujuk ke pustaka kriptografi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 4. <em>Sumber:</em> <em>Resonance</em> (2015), Multivariable Chinese Remainder Theorem, 20(3), 206&ndash;216 (<a href="https://www.ias.ac.in/article/fulltext/reso/020/03/0206-0216">ias.ac.in</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung pengurangan negatif sebelum mengalikan invers modulo $m_{i+1}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Solusi tunggal modulo hasil kali</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Solusi tunggal modulo hasil kali secara berurutan melalui: Menentukan periode gabungan M, Menggeser solusi ke rentang non-negatif, Menemukan solusi positif terkecil, Mengambil residu simetris bertanda, Menyelesaikan sistem dengan koefisien a_i x ≡ b_i, Representasi jumlah solusi dalam rentang [A, B]. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Menentukan periode gabungan M</h3></summary>

  <p><strong>Catatan:</strong> Memastikan kapan periode gabungan tepat sama dengan hasil kali modulus dalam kerangka Solusi tunggal modulo hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memastikan periode gabungan sistem dan memilih sistem residu representatif yang sesuai konteks.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memastikan kapan periode gabungan tepat sama dengan hasil kali modulus.</li><li>Prasyarat: Sifat faktor persekutuan terkecil dan koprima berpasangan.</li><li>Batas penerapan: Fokus pada hasil kali modulus koprima; perubahan ke $\operatorname{kpk}$ umum dibahas pada Bab 6.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modulus koprima berpasangan, $\operatorname{kpk}(m_1,\dots,m_k) = \prod m_i = M$. Setiap solusi unik berada dalam satu sistem residu lengkap modulo $M$, misalnya $[0, M-1]$ atau $(-M/2, M/2]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk modulus koprima berpasangan, $\operatorname{kpk}(m_1,\dots,m_k) = \prod m_i = M$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: modulus $(5, 7, 11)$ memiliki periode $M = 385$. Karena setiap angka $0 \dots 384$ memiliki tanda tangan sisa unik, tidak ada dua bilangan berbeda di rentang itu yang berbagi tiga sisa sama. Latihan: tentukan periode untuk $(2, 5, 9, 11)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada hasil kali modulus koprima; perubahan ke $\operatorname{kpk}$ umum dibahas pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 3 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung hasil kali modulus yang memiliki faktor persekutuan lalu mengklaim solusi berulang tiap $M$.</p>

  </details>

  <details>
  <summary><h3>B. Menggeser solusi ke rentang non-negatif</h3></summary>

  <p><strong>Catatan:</strong> Mereduksi bilangan negatif atau terlalu besar menjadi $r \in [0, M-1]$ dalam kerangka Solusi tunggal modulo hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi setiap solusi mentah $x \in \mathbb{Z}$ ke residu kanonik unik di $[0, M-1]$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mereduksi bilangan negatif atau terlalu besar menjadi $r \in [0, M-1]$.</li><li>Prasyarat: Aritmetik modulo bilangan negatif.</li><li>Batas penerapan: Normalisasi hasil CRT pada domain bilangan bulat non-negatif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus langsung sering menghasilkan bilangan negatif atau jauh di atas $M$. Gunakan operasi pembagian Euclid $x = qM + r$ dengan syarat tegas $0 \le r < M$ agar sisa selalu non-negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Rumus langsung sering menghasilkan bilangan negatif atau jauh di atas $M$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil $x = -47$ modulo $88$ digeser menjadi $-47 + 88 = 41$, dan $-190$ modulo $88$ menjadi $-190 + 3(88) = 74$. Latihan: geser $-512$ ke rentang $[0, 104]$ untuk $M=105$.</p>

  <h4>Batas Cakupan</h4>
  <p>Normalisasi hasil CRT pada domain bilangan bulat non-negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan $-47 \bmod 88 = -47$ atau menggunakan tanda sisa pemrograman C yang dapat bernilai negatif.</p>

  </details>

  <details>
  <summary><h3>C. Menemukan solusi positif terkecil</h3></summary>

  <p><strong>Catatan:</strong> Menangani kasus khusus saat $x \equiv 0 \pmod{M}$ dalam kerangka Solusi tunggal modulo hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membedakan jawaban non-negatif terkecil dan positif terkecil untuk setiap keluaran CRT.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menangani kasus khusus saat $x \equiv 0 \pmod{M}$.</li><li>Prasyarat: Konsep residu terkecil non-negatif versus bilangan asli positif.</li><li>Batas penerapan: Interpretasi batas positif; rentang di bawah batas atas besar dibahas di Bab 10.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika soal menanyakan bilangan cacah terkecil, $r = 0$ sah. Namun bila soal menanyakan bilangan bulat positif terkecil (seperti jumlah benda fisik), nilai $r = 0$ harus digeser satu periode penuh menjadi $M$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika soal menanyakan bilangan cacah terkecil, $r = 0$ sah. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem $x \equiv 0 \pmod{4}, x \equiv 0 \pmod{5}, x \equiv 0 \pmod{7}$ memberi $r=0$, sehingga bilangan positif terkecilnya $140$. Latihan: cari bilangan positif terkecil untuk $(3,4),(3,5),(3,7)$ dan bandingkan dengan $(0,4),(0,5),(0,7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi batas positif; rentang di bawah batas atas besar dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Otomatis menjawab $0$ ketika soal secara tegas meminta bilangan bulat positif.</p>

  </details>

  <details>
  <summary><h3>D. Mengambil residu simetris bertanda</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan solusi di selang $(-M/2, M/2]$ untuk analisis selisih kecil dalam kerangka Solusi tunggal modulo hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi solusi CRT antara interval $[0, M-1]$ dan interval simetris $(-M/2, M/2]$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyatakan solusi di selang $(-M/2, M/2]$ untuk analisis selisih kecil.</li><li>Prasyarat: Sistem residu mutlak terkecil.</li><li>Batas penerapan: Alternatif representasi unik modulo $M$; tidak mengubah himpunan solusi kongruensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam beberapa masalah komputasi dan rekonstruksi bilangan bertanda, solusi kanonik di $[0, M-1]$ perlu direpresentasikan secara simetris: jika $r > M/2$, ganti dengan $r - M$ agar $|x|$ minimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Dalam beberapa masalah komputasi dan rekonstruksi bilangan bertanda, solusi kanonik di $[0, M-1]$ perlu direpresentasikan secara simetris: jika $r > M/2$, ganti dengan $r - M$ agar $|x|$ minimum. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $M = 105$, solusi $r = 101$ lebih dekat ke nol sebagai $-4 \pmod{105}$. Untuk $r = 23$, bentuk simetrisnya tetap $23$. Latihan: tentukan residu mutlak terkecil dari $x \equiv 29 \pmod{30}$ dan $x \equiv 192 \pmod{385}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Alternatif representasi unik modulo $M$; tidak mengubah himpunan solusi kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan ambang batas tanpa memperhatikan kasus genap $r = M/2$ (yang biasanya dipilih positif).</p>

  </details>

  <details>
  <summary><h3>E. Menyelesaikan sistem dengan koefisien a_i x ≡ b_i</h3></summary>

  <p><strong>Catatan:</strong> Menormalisasi setiap persamaan ke bentuk standar $x \equiv c_i \pmod{m_i}$ dalam kerangka Solusi tunggal modulo hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mereduksi sistem kongruensi berkoefisien ke bentuk baku CRT dan mendeteksi ketakonsistenan sejak awal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menormalisasi setiap persamaan ke bentuk standar $x \equiv c_i \pmod{m_i}$.</li><li>Prasyarat: Syarat keterpecahan kongruensi linear dan invers modular.</li><li>Batas penerapan: Prapemrosesan kongruensi linear satu variabel; sistem linear multivariabel dirujuk ke artikel Resonance.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum memakai CRT, sederhanakan setiap $a_i x \equiv b_i \pmod{m_i}$: hitung $g_i = \operatorname{fpb}(a_i, m_i)$; jika $g_i \nmid b_i$, sistem langsung gagal. Jika habis membagi, bagi semua suku dengan $g_i$ lalu kalikan dengan invers $(a_i/g_i)^{-1} \bmod (m_i/g_i)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Sebelum memakai CRT, sederhanakan setiap $a_i x \equiv b_i \pmod{m_i}$: hitung $g_i = \operatorname{fpb}(a_i, m_i)$; jika $g_i \nmid b_i$, sistem langsung gagal. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2x \equiv 3 \pmod{5}$ menjadi $x \equiv 4 \pmod{5}$, dan $3x \equiv 4 \pmod{7}$ menjadi $x \equiv 6 \pmod{7}$; CRT memberi $x \equiv 34 \pmod{35}$. Latihan: normalisasi $4x \equiv 2 \pmod{6}$ dan $5x \equiv 3 \pmod{8}$ lalu selesaikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Prapemrosesan kongruensi linear satu variabel; sistem linear multivariabel dirujuk ke artikel Resonance.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> <em>Resonance</em> (2015), Multivariable Chinese Remainder Theorem, 20(3), 206&ndash;216 (<a href="https://www.ias.ac.in/article/fulltext/reso/020/03/0206-0216">ias.ac.in</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi modulus $m_i$ dengan $g_i = \operatorname{fpb}(a_i, m_i)$ saat menyederhanakan persamaan.</p>

  </details>

  <details>
  <summary><h3>F. Representasi jumlah solusi dalam rentang [A, B]</h3></summary>

  <p><strong>Catatan:</strong> Menghitung cacah solusi dalam selang tertutup tanpa mendaftar satu per satu dalam kerangka Solusi tunggal modulo hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menentukan batas indeks $k_{\min}, k_{\max}$ dan cacah solusi yang tepat pada interval sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung cacah solusi dalam selang tertutup tanpa mendaftar satu per satu.</li><li>Prasyarat: Pembulatan lantai (floor) dan langit-langit (ceiling).</li><li>Batas penerapan: Pencacahan tepat pada interval berbatas; tafsir konteks soal cerita diulas di Bab 10.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi $x = r + kM$ terletak di $[A, B]$ tepat bila $\lceil (A-r)/M \rceil \le k \le \lfloor (B-r)/M \rfloor$. Cacah solusi adalah $k_{\max} - k_{\min} + 1$ (atau $0$ bila $k_{\max} < k_{\min}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Solusi $x = r + kM$ terletak di $[A, B]$ tepat bila $\lceil (A-r)/M \rceil \le k \le \lfloor (B-r)/M \rfloor$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x \equiv 23 \pmod{105}$ di $[100, 1000]$, $k_{\min} = \lceil 77/105 \rceil = 1$ dan $k_{\max} = \lfloor 977/105 \rfloor = 9$, sehingga ada $9$ solusi ($128$ hingga $968$). Latihan: hitung cacah solusi $x \equiv 32 \pmod{35}$ di $[50, 400]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencacahan tepat pada interval berbatas; tafsir konteks soal cerita diulas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 5. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai rumus $\lfloor (B-A)/M \rfloor$ tanpa memeriksa posisi titik ujung terhadap residu $r$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sistem tiga kongruensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem tiga kongruensi secara berurutan melalui: Menyiapkan tabel data modulus dan sisa, Menghitung tiga basis ortogonal e_1, e_2, e_3, Menjumlahkan dan mereduksi hasil tiga suku, Perbandingan kecepatan metode substitusi vs Lagrange, Verifikasi silang pada tiga persamaan asli. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Menyiapkan tabel data modulus dan sisa</h3></summary>

  <p><strong>Catatan:</strong> Merapikan tiga pasangan $(a_i, m_i)$ dan mengecek semua $\operatorname{fpb}$ berpasangan dalam kerangka Sistem tiga kongruensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membangun tabel persiapan lengkap dengan pemeriksaan ketiga pasangan $\operatorname{fpb}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merapikan tiga pasangan $(a_i, m_i)$ dan mengecek semua $\operatorname{fpb}$ berpasangan.</li><li>Prasyarat: Faktorisasi prima kecil dan sifat koprima.</li><li>Batas penerapan: Organisasi data untuk $k=3$ modulus koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga persamaan, selalu ada tiga pasangan modulus yang wajib diuji: $(m_1, m_2)$, $(m_1, m_3)$, dan $(m_2, m_3)$. Dokumentasi tabel awal mencegah kesalahan menuliskan nilai sisa yang tertukar saat menghitung $M_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk tiga persamaan, selalu ada tiga pasangan modulus yang wajib diuji: $(m_1, m_2)$, $(m_1, m_3)$, dan $(m_2, m_3)$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sistem $(2,5),(3,7),(5,11)$, semua pasangan $\operatorname{fpb}(5,7)=\operatorname{fpb}(5,11)=\operatorname{fpb}(7,11)=1$, sehingga $M = 385$. Latihan: susun tabel serupa dan uji pasangan modulus $(6, 11, 25)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Organisasi data untuk $k=3$ modulus koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 4 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $\operatorname{fpb}(m_1,m_2)$ dan $\operatorname{fpb}(m_2,m_3)$ lalu lupa mengecek pasangan $(m_1,m_3)$.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung tiga basis ortogonal e_1, e_2, e_3</h3></summary>

  <p><strong>Catatan:</strong> Membangun saklar sisa untuk sistem tiga modulus dalam kerangka Sistem tiga kongruensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung ketiga $e_i$ dan memvalidasi jumlahnya kongruen $1 \pmod{M}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membangun saklar sisa untuk sistem tiga modulus.</li><li>Prasyarat: Konsep $M_i$ dan invers $y_i$ dari Bab 3.</li><li>Batas penerapan: Basis ortogonal khusus $k=3$ beserta identitas cek-jumlah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung $M_1 = m_2 m_3$, $M_2 = m_1 m_3$, $M_3 = m_1 m_2$. Setelah memperoleh $y_i = M_i^{-1} \bmod m_i$, pastikan identitas pemeriksaan cepat $e_1 + e_2 + e_3 \equiv 1 \pmod{M}$ selalu terpenuhi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Hitung $M_1 = m_2 m_3$, $M_2 = m_1 m_3$, $M_3 = m_1 m_2$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(5,7,11)$: $M_1=77\equiv 2\pmod{5}\implies y_1=3, e_1=231$; $M_2=55\equiv 6\pmod{7}\implies y_2=6, e_2=330$; $M_3=35\equiv 2\pmod{11}\implies y_3=6, e_3=210$. Cek: $231+330+210 = 771 \equiv 1 \pmod{385}$! Latihan: cek identitas $e_1+e_2+e_3$ untuk $(3,5,7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Basis ortogonal khusus $k=3$ beserta identitas cek-jumlah.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan uji $e_1+e_2+e_3 \equiv 1 \pmod{M}$ padahal ini uji tercepat untuk mendeteksi salah invers.</p>

  </details>

  <details>
  <summary><h3>C. Menjumlahkan dan mereduksi hasil tiga suku</h3></summary>

  <p><strong>Catatan:</strong> Menghitung $x = a_1 e_1 + a_2 e_2 + a_3 e_3 \pmod{M}$ secara efisien dalam kerangka Sistem tiga kongruensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung solusi akhir tanpa limpahan angka besar dengan mereduksi suku parsial modulo $M$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung $x = a_1 e_1 + a_2 e_2 + a_3 e_3 \pmod{M}$ secara efisien.</li><li>Prasyarat: Reduksi modulo antara selama penjumlahan.</li><li>Batas penerapan: Aritmetik reduksi untuk tiga suku pada modulus tetap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan sifat kongruensi agar angka tidak membengkak: hitung masing-masing suku $a_i e_i$ (atau reduksi tiap produk modulo $M$ dahulu) baru dijumlahkan dan dikurangi kelipatan $M$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Gunakan sifat kongruensi agar angka tidak membengkak: hitung masing-masing suku $a_i e_i$ (atau reduksi tiap produk modulo $M$ dahulu) baru dijumlahkan dan dikurangi kelipatan $M$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(2,5),(3,7),(5,11)$ dengan $e=(231,330,210)$: $2(231)=462\equiv 77$, $3(330)=990\equiv 220$, $5(210)=1050\equiv 280 \pmod{385}$. Jumlahnya $77+220+280 = 577 \equiv 192 \pmod{385}$. Latihan: selesaikan $(4,5),(1,7),(9,11)$ dengan basis yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Aritmetik reduksi untuk tiga suku pada modulus tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan hasil $M$ saat melakukan pengurangan berulang di langkah terakhir.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan kecepatan metode substitusi vs Lagrange</h3></summary>

  <p><strong>Catatan:</strong> Memilih strategi hitung terbaik berdasarkan struktur soal dalam kerangka Sistem tiga kongruensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memilih strategi tercepat (pola sisa seragam, substitusi, atau Lagrange) sesuai struktur sistem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memilih strategi hitung terbaik berdasarkan struktur soal.</li><li>Prasyarat: Metode substitusi (Bab 3D) dan Lagrange-CRT (Bab 3C).</li><li>Batas penerapan: Strategi pemilihan algoritma berdasarkan kasus penggunaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk satu soal tunggal dengan modulus kecil (seperti $2,3,5$), substitusi berantai sering lebih cepat dan minim perkalian. Untuk banyak soal dengan modulus tetap (misalnya serangkaian kueri), basis Lagrange $e_i$ lebih hemat karena dihitung satu kali saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk satu soal tunggal dengan modulus kecil (seperti $2,3,5$), substitusi berantai sering lebih cepat dan minim perkalian. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(1,2),(2,3),(4,5)$: $x \equiv -1$ pada ketiga modulus langsung terlihat memberi $x \equiv 29 \pmod{30}$! Bila kita menghitung $e_i$ pun hasilnya sama ($29$). Latihan: selesaikan $(4,7),(6,9),(2,11)$ dengan substitusi lalu bandingkan jumlah langkahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi pemilihan algoritma berdasarkan kasus penggunaan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai tabel $e_i$ panjang untuk soal yang langsung terlihat memiliki sisa seragam $a_i = -1$.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi silang pada tiga persamaan asli</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi kesalahan tanda atau invers dengan substitusi mundur dalam kerangka Sistem tiga kongruensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menuliskan bukti verifikasi lengkap $r = q_i m_i + a_i$ untuk setiap modulus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mendeteksi kesalahan tanda atau invers dengan substitusi mundur.</li><li>Prasyarat: Pembagian bersisa Euclid.</li><li>Batas penerapan: Uji validasi akhir tiga kongruensi (dan pengantar ke empat kongruensi).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi solusi $r$ dengan masing-masing $m_1, m_2, m_3$ dan catat hasil bagi sekaligus sisanya. Pastikan seluruh tiga sisa tepat sama dengan $a_1, a_2, a_3$ pada soal asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Bagi solusi $r$ dengan masing-masing $m_1, m_2, m_3$ dan catat hasil bagi sekaligus sisanya. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek $r=192$ untuk $(5,7,11)$: $192=38(5)+2$, $192=27(7)+3$, $192=17(11)+5$. Ketiganya cocok. Cek juga $r=123$ untuk $(4,7),(6,9),(2,11)$: $123=17(7)+4$, $123=13(9)+6$, $123=11(11)+2$. Latihan: verifikasi solusi $x=367$ untuk $(1,3),(2,5),(3,7),(4,11)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji validasi akhir tiga kongruensi (dan pengantar ke empat kongruensi).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 6. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memverifikasi dua persamaan pertama dan menganggap persamaan ketiga otomatis benar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sistem dengan modulus tidak saling prima</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem dengan modulus tidak saling prima secara berurutan melalui: Syarat perlu dan cukup kompatibilitas berpasangan, Menggabungkan dua modulus tidak koprima, Dekomposisi modulus ke faktor pangkat prima, Mendeteksi kontradiksi tersembunyi pada tiga modulus, Ketunggalan modulo kpk seluruh modulus, Ringkasan algoritma CRT umum. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Syarat perlu dan cukup kompatibilitas berpasangan</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan kriteria $\operatorname{fpb}(m_i, m_j) \mid (a_i - a_j)$ dalam kerangka Sistem dengan modulus tidak saling prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memutuskan eksistensi solusi sistem non-koprima secara pasti melalui uji seluruh pasangan modulus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerapkan kriteria $\operatorname{fpb}(m_i, m_j) \mid (a_i - a_j)$.</li><li>Prasyarat: Keterbagian dasar dan teorema umum Ore (1952).</li><li>Batas penerapan: Kriteria eksistensi untuk sistem modulus umum; versi multivariabel dirujuk ke artikel Resonance.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Teorema Sisa Cina Umum (Ore, 1952), sistem $x \equiv a_i \pmod{m_i}$ memiliki solusi tepat bila dan hanya bila untuk setiap pasangan indeks $(i, j)$ berlaku $\operatorname{fpb}(m_i, m_j) \mid (a_i - a_j)$. Jika satu pasangan melanggar syarat ini, sistem tidak memiliki solusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa seluruh $\binom{k}{2}$ pasangan indeks $(i, j)$: hitung $g_{ij} = \gcd(m_i, m_j)$ dan uji apakah $g_{ij} \mid (a_i - a_j)$. Sistem memiliki solusi tepat bila seluruh pasangan lulus uji ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem $(3,6)$ dan $(7,10)$ kompatibel karena $\operatorname{fpb}(6,10)=2$ membagi $7-3=4$. Sebaliknya, $(1,6)$ dan $(4,10)$ gagal karena $2 \nmid (4-1)=3$. Latihan: uji kompatibilitas $(5,8),(9,12),(1,6)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria eksistensi untuk sistem modulus umum; versi multivariabel dirujuk ke artikel Resonance.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 5 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggabungkan persamaan tanpa memeriksa $\operatorname{fpb}(m_i, m_j) \mid (a_i - a_j)$ terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Menggabungkan dua modulus tidak koprima</h3></summary>

  <p><strong>Catatan:</strong> Menghitung solusi unik modulo $\operatorname{kpk}(m_1, m_2)$ dalam kerangka Sistem dengan modulus tidak saling prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mereduksi dua kongruensi non-koprima yang kompatibel menjadi satu kongruensi tunggal modulo $\operatorname{kpk}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung solusi unik modulo $\operatorname{kpk}(m_1, m_2)$.</li><li>Prasyarat: Persamaan Diophantine linear dan pembagian dengan $\operatorname{fpb}$.</li><li>Batas penerapan: Prosedur konstruktif penggabungan pasangan non-koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $g = \operatorname{fpb}(m_1,m_2)$ membagi $a_2-a_1$, tulis $x = a_1 + m_1 t$ lalu substitusikan ke $x \equiv a_2 \pmod{m_2}$. Bagi kongruensi $m_1 t \equiv a_2 - a_1 \pmod{m_2}$ dengan $g$ menjadi $(m_1/g)t \equiv (a_2-a_1)/g \pmod{m_2/g}$ untuk memperoleh $t_0$ unik modulo $m_2/g$, sehingga $x \equiv a_1 + m_1 t_0 \pmod{\operatorname{kpk}(m_1,m_2)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $g = \gcd(m_1, m_2)$ dan pastikan $g \mid (a_2 - a_1)$. Dari $x = a_1 + m_1 t \equiv a_2 \pmod{m_2}$, bagi semua suku dengan $g$ menjadi $(m_1/g)t \equiv (a_2-a_1)/g \pmod{m_2/g}$, selesaikan $t_0 \bmod (m_2/g)$, dan tetapkan $x \equiv a_1 + m_1 t_0 \pmod{\operatorname{kpk}(m_1, m_2)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(3,6)$ dan $(7,10)$ memiliki $g=2, \operatorname{kpk}=30$. Dari $6t \equiv 4 \pmod{10}$ bagi $2$: $3t \equiv 2 \pmod{5} \implies t \equiv 4 \pmod{5}$. Maka $x \equiv 3 + 24 = 27 \pmod{30}$. Latihan: gabungkan $(2,6)$ dan $(5,9)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur konstruktif penggabungan pasangan non-koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan modulus akhir $m_1 m_2$ alih-alih $\operatorname{kpk}(m_1, m_2)$, sehingga kelipatan solusi menjadi berlubang.</p>

  </details>

  <details>
  <summary><h3>C. Dekomposisi modulus ke faktor pangkat prima</h3></summary>

  <p><strong>Catatan:</strong> Memecah setiap modulus $m_i = \prod p^{e_{ip}}$ menjadi kongruensi pangkat prima dalam kerangka Sistem dengan modulus tidak saling prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memfaktorkan seluruh modulus ke pangkat prima, mengeliminasi syarat redundan, dan menyatukan syarat terkuat via CRT klasik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memecah setiap modulus $m_i = \prod p^{e_{ip}}$ menjadi kongruensi pangkat prima.</li><li>Prasyarat: Teorema Dasar Aritmetika (faktorisasi prima unik).</li><li>Batas penerapan: Pendekatan faktorisasi prima untuk sistem modulus umum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kongruensi $x \equiv a \pmod{m}$ ekuivalen dengan kumpulan $x \equiv a \pmod{p^e}$ untuk semua pangkat prima penyusun $m$. Teknik ini mereduksi masalah non-koprima menjadi uji kompatibilitas per bilangan prima secara terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Setiap kongruensi $x \equiv a \pmod{m}$ ekuivalen dengan kumpulan $x \equiv a \pmod{p^e}$ untuk semua pangkat prima penyusun $m$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem $(2,6),(5,9),(8,12)$ dipecah menurut prima $2$ dan $3$: untuk prima $2$, $x\equiv 0\pmod{2}$ dan $x\equiv 0\pmod{4}$ (selaras, ambil $x\equiv 0\pmod{4}$); untuk prima $3$, $x\equiv 2\pmod{3}$, $x\equiv 5\pmod{9}$, $x\equiv 2\pmod{3}$ (selaras, ambil $x\equiv 5\pmod{9}$). Hasil CRT: $x \equiv 32 \pmod{36}$. Latihan: dekomposisi $(5,8),(9,12),(1,6)$ per prima.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan faktorisasi prima untuk sistem modulus umum.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontradiksi antar pangkat prima yang sama (misalnya $x\equiv 1\pmod{4}$ vs $x\equiv 2\pmod{2}$).</p>

  </details>

  <details>
  <summary><h3>D. Mendeteksi kontradiksi tersembunyi pada tiga modulus</h3></summary>

  <p><strong>Catatan:</strong> Menguji seluruh $\binom{k}{2}$ pasangan karena kompatibilitas tidak bersifat transitif dalam kerangka Sistem dengan modulus tidak saling prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengisolasi bilangan prima dan pasangan persamaan yang menyebabkan sistem menjadi inkonsisten.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menguji seluruh $\binom{k}{2}$ pasangan karena kompatibilitas tidak bersifat transitif.</li><li>Prasyarat: Kriteria kompatibilitas Ore dan tabel sisa per prima.</li><li>Batas penerapan: Analisis kontradiksi pada sistem tiga atau lebih modulus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $k \ge 3$ modulus, dua pasang yang saling konsisten tidak menjamin pasangan ketiga konsisten. Uji dekomposisi pangkat prima biasanya memaparkan konflik lebih cepat dibanding memeriksa seluruh $\binom{k}{2}$ pasangan secara manual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Pada $k \ge 3$ modulus, dua pasang yang saling konsisten tidak menjamin pasangan ketiga konsisten. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(5,8),(9,12),(1,6)$: prima $2$ menuntut $x \equiv 1 \pmod{4}$ dari $(9,12)$ dan $x \equiv 1 \pmod{8}$ dari $(5,8)$ (selaras); namun prima $3$ menuntut $x \equiv 0 \pmod{3}$ dari $(9,12)$ dan $x \equiv 1 \pmod{3}$ dari $(1,6)$ (kontradiksi!). Latihan: cari pasangan penyebab konflik pada $(2,4),(3,6),(5,9)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kontradiksi pada sistem tiga atau lebih modulus.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti mengecek setelah dua persamaan pertama berhasil digabung tanpa menyamakan hasilnya dengan persamaan ketiga.</p>

  </details>

  <details>
  <summary><h3>E. Ketunggalan modulo kpk seluruh modulus</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan periode gabungan sistem umum adalah $L = \operatorname{kpk}(m_1,\dots,m_k)$ dalam kerangka Sistem dengan modulus tidak saling prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan dan menggunakan fakta bahwa solusi sistem kompatibel selalu unik modulo $\operatorname{kpk}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membuktikan periode gabungan sistem umum adalah $L = \operatorname{kpk}(m_1,\dots,m_k)$.</li><li>Prasyarat: Sifat definisi $\operatorname{kpk}$ sebagai pembagi bersama terkecil dari kelipatan.</li><li>Batas penerapan: Teorema ketunggalan umum untuk modulus tidak koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $x$ dan $y$ keduanya merupakan solusi, maka $m_i \mid (x-y)$ untuk setiap $i$. Menurut definisi $\operatorname{kpk}$, kondisi itu ekuivalen dengan $L = \operatorname{kpk}(m_1,\dots,m_k) \mid (x-y)$. Maka solusi yang ada selalu tunggal modulo $L$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika $x$ dan $y$ keduanya merupakan solusi, maka $m_i \mid (x-y)$ untuk setiap $i$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(2,6),(5,9),(8,12)$, $\operatorname{kpk}(6,9,12) = 36$, bukan $6 \times 9 \times 12 = 648$. Dalam $[0,647]$ terdapat $18$ solusi yang semuanya kongruen $32 \pmod{36}$. Latihan: hitung banyaknya solusi di $[0, 119]$ untuk sistem $(3,6),(7,10)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema ketunggalan umum untuk modulus tidak koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira solusi tidak mungkin tunggal bila modulus memiliki faktor persekutuan.</p>

  </details>

  <details>
  <summary><h3>F. Ringkasan algoritma CRT umum</h3></summary>

  <p><strong>Catatan:</strong> Menyusun alur kerja terpadu untuk sembarang sistem satu variabel dalam kerangka Sistem dengan modulus tidak saling prima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyelesaikan sembarang sistem kongruensi satu variabel (koprima maupun non-koprima) dengan algoritma terpadu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun alur kerja terpadu untuk sembarang sistem satu variabel.</li><li>Prasyarat: Subbab A hingga E dalam Bab 6.</li><li>Batas penerapan: Prosedur umum untuk satu variabel; sistem linear banyak variabel berada di luar cakupan inti buku.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur lengkap: (1) normalisasi koefisien $a_i x \equiv b_i \pmod{m_i}$; (2) faktorkan setiap $m_i$ menjadi pangkat prima atau gabungkan secara iteratif dengan pasangan $\operatorname{kpk}$; (3) periksa konsistensi tiap prima; (4) terapkan CRT klasik pada pangkat prima tertinggi yang tersisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Alur lengkap: (1) normalisasi koefisien $a_i x \equiv b_i \pmod{m_i}$; (2) faktorkan setiap $m_i$ menjadi pangkat prima atau gabungkan secara iteratif dengan pasangan $\operatorname{kpk}$; (3) periksa konsistensi tiap prima; (4) terapkan CRT klasik pada pangkat prima tertinggi yang tersisa. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalankan alur pada $(3,6),(7,10),(12,15)$: gabungkan $(3,6),(7,10)$ menjadi $(27,30)$; cek terhadap $(12,15)$: $\operatorname{fpb}(30,15)=15$ membagi $27-12=15$, sehingga solusi tetap $x \equiv 27 \pmod{30}$. Latihan: terapkan alur 4 langkah pada $(1,4),(5,6),(7,10)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur umum untuk satu variabel; sistem linear banyak variabel berada di luar cakupan inti buku.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 7. <em>Sumber:</em> <em>Resonance</em> (2015), Multivariable Chinese Remainder Theorem, 20(3), 206&ndash;216 (<a href="https://www.ias.ac.in/article/fulltext/reso/020/03/0206-0216">ias.ac.in</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati langkah pengecekan sisa terakhir setelah reduksi iteratif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Memeriksa keselarasan sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Memeriksa keselarasan sistem secara berurutan melalui: Checklist kompatibilitas sebelum menghitung, Menguji syarat modulo prima p^a vs p^b, Menangani persamaan yang saling bertentangan, Mengidentifikasi syarat berlebih (redundan), Analisis dampak perubahan satu sisa a_i. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Checklist kompatibilitas sebelum menghitung</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan tiga pertanyaan penyaring cepat sebelum memulai aljabar panjang dalam kerangka Memeriksa keselarasan sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menggagalkan sistem yang mustahil dalam hitungan detik melalui cek paritas dan keterbagian kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan tiga pertanyaan penyaring cepat sebelum memulai aljabar panjang.</li><li>Prasyarat: Definisi $\operatorname{fpb}$ dan paritas bilangan.</li><li>Batas penerapan: Heuristik cepat mendeteksi inkonsistensi nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum menghitung invers atau basis $e_i$, lakukan tiga cek kilat: (1) cek paritas pada semua modulus genap; (2) cek sisa modulo $3$ pada semua modulus kelipatan $3$; (3) cek digit terakhir pada modulus kelipatan $5$ atau $10$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Sebelum menghitung invers atau basis $e_i$, lakukan tiga cek kilat: (1) cek paritas pada semua modulus genap; (2) cek sisa modulo $3$ pada semua modulus kelipatan $3$; (3) cek digit terakhir pada modulus kelipatan $5$ atau $10$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem jadwal $(2,4),(5,6),(11,15)$ langsung gugur di cek kilat nomor 1 karena $x \equiv 2 \pmod{4}$ menuntut $x$ genap sementara $x \equiv 5 \pmod{6}$ menuntut $x$ ganjil. Latihan: saring $(4,8),(1,5),(7,10)$ dengan cek digit akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik cepat mendeteksi inkonsistensi nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 6 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu mencari invers modular besar untuk sistem yang paritasnya saja sudah bertentangan.</p>

  </details>

  <details>
  <summary><h3>B. Menguji syarat modulo prima p^a vs p^b</h3></summary>

  <p><strong>Catatan:</strong> Memastikan syarat pangkat rendah selaras dengan syarat pangkat tinggi dalam kerangka Memeriksa keselarasan sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengeliminasi kongruensi redundan di dalam rantai pangkat prima dengan aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memastikan syarat pangkat rendah selaras dengan syarat pangkat tinggi.</li><li>Prasyarat: Keterbagian pangkat prima.</li><li>Batas penerapan: Reduksi syarat pada satu bilangan prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat $x \equiv a \pmod{p^\alpha}$ dan $x \equiv b \pmod{p^\beta}$ dengan $\alpha \le \beta$, keduanya selaras tepat bila $b \equiv a \pmod{p^\alpha}$. Jika selaras, syarat pangkat rendah $p^\alpha$ redundan dan boleh dibuang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika terdapat $x \equiv a \pmod{p^\alpha}$ dan $x \equiv b \pmod{p^\beta}$ dengan $\alpha \le \beta$, keduanya selaras tepat bila $b \equiv a \pmod{p^\alpha}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x \equiv 5 \pmod{8}$ dan $x \equiv 1 \pmod{4}$ selaras karena $5 \equiv 1 \pmod{4}$; cukup simpan $x \equiv 5 \pmod{8}$. Latihan: periksa apakah $x \equiv 11 \pmod{16}$ dan $x \equiv 3 \pmod{4}$ selaras atau bertentangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi syarat pada satu bilangan prima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang syarat pangkat tinggi alih-alih pangkat rendah, sehingga menghilangkan informasi yang lebih ketat.</p>

  </details>

  <details>
  <summary><h3>C. Menangani persamaan yang saling bertentangan</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan pembuktian formal ketiadaan solusi (no solution) dalam kerangka Memeriksa keselarasan sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun bukti ketiadaan solusi ringkas, logis, dan tidak terbantahkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merumuskan pembuktian formal ketiadaan solusi (no solution).</li><li>Prasyarat: Bukti kontradiksi berbasis pembagian.</li><li>Batas penerapan: Standar penulisan bukti ketiadaan solusi dalam akademik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sistem tidak memiliki solusi, jawaban yang sah bukan sekadar kata tidak ada, melainkan bukti singkat yang menunjuk dua persamaan $(i,j)$, nilai $g = \operatorname{fpb}(m_i, m_j)$, dan selisih $a_i - a_j$ yang tidak habis dibagi $g$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Ketika sistem tidak memiliki solusi, jawaban yang sah bukan sekadar kata tidak ada, melainkan bukti singkat yang menunjuk dua persamaan $(i,j)$, nilai $g = \operatorname{fpb}(m_i, m_j)$, dan selisih $a_i - a_j$ yang tidak habis dibagi $g$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(2,6)$ dan $(3,9)$, tulis: $\operatorname{fpb}(6,9)=3$, sementara $3-2=1$ dan $3 \nmid 1$, maka sistem mustahil memiliki solusi bulat. Latihan: tulis bukti formal ketiadaan solusi untuk $(1,10)$ dan $(4,15)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penulisan bukti ketiadaan solusi dalam akademik.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bukti hanya dengan mencoba beberapa bilangan kecil lalu menyimpulkan solusi tidak ada.</p>

  </details>

  <details>
  <summary><h3>D. Mengidentifikasi syarat berlebih (redundan)</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan sistem besar sebelum menerapkan CRT dalam kerangka Memeriksa keselarasan sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mereduksi sistem kongruensi berkelebihan menjadi bentuk minimal ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyederhanakan sistem besar sebelum menerapkan CRT.</li><li>Prasyarat: Sifat kongruensi gabungan pada hasil kali faktor.</li><li>Batas penerapan: Optimasi struktur sistem sebelum kalkulasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu kongruensi $x \equiv a \pmod{m}$ otomatis tersirat oleh gabungan syarat lain, ia bersifat redundan. Mengenalinya memangkas ukuran tabel dan mempercepat seluruh perhitungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika suatu kongruensi $x \equiv a \pmod{m}$ otomatis tersirat oleh gabungan syarat lain, ia bersifat redundan. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam sistem $(1,2),(1,3),(1,4),(1,6),(2,5)$, syarat $(1,2)$ tercakup oleh $(1,4)$ dan $(1,6)$ tercakup oleh $(1,4)$ serta $(1,3)$; sistem ringkas menjadi $(1,4),(1,3),(2,5)$ yang memberi $x \equiv 37 \pmod{60}$. Latihan: identifikasi syarat redundan pada $(2,3),(3,5),(8,15),(2,7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi struktur sistem sebelum kalkulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus syarat yang tampak mirip tanpa membuktikan bahwa ia benar-benar tersirat dari syarat sisanya.</p>

  </details>

  <details>
  <summary><h3>E. Analisis dampak perubahan satu sisa a_i</h3></summary>

  <p><strong>Catatan:</strong> Melihat bagaimana menggeser satu residu mengubah konsistensi atau nilai $x$ dalam kerangka Memeriksa keselarasan sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memperbarui solusi CRT secara instan saat satu sisa berubah dengan memanfaatkan basis $e_i$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Melihat bagaimana menggeser satu residu mengubah konsistensi atau nilai $x$.</li><li>Prasyarat: Linieritas rumus CRT terhadap vektor sisa.</li><li>Batas penerapan: Sensitivitas linier solusi CRT terhadap parameter sisa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem koprima, mengganti $a_i$ menjadi $a_i + \Delta$ selalu mempertahankan eksistensi dan hanya menggeser solusi sebesar $\Delta \cdot e_i \pmod{M}$. Sebaliknya, pada sistem non-koprima, perubahan kecil $\Delta$ dapat merusak kompatibilitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Pada sistem koprima, mengganti $a_i$ menjadi $a_i + \Delta$ selalu mempertahankan eksistensi dan hanya menggeser solusi sebesar $\Delta \cdot e_i \pmod{M}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(2,3),(3,5),(2,7)$ dengan $e_2=21$, mengubah $a_2$ dari $3$ ke $4$ ($\Delta=+1$) menggeser solusi dari $23$ menjadi $23+21=44 \pmod{105}$ tanpa menghitung ulang! Latihan: hitung solusi baru saat $a_3$ naik $2$ pada modulus $(3,5,7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas linier solusi CRT terhadap parameter sisa.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 8. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pergeseran $\Delta$ pada $a_i$ hanya menambah $\Delta$ ke solusi akhir $x$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penerapan pada sisa berantai</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Penerapan pada sisa berantai secara berurutan melalui: Menyatukan sisa berturut-turut dengan beda tetap, Pola sisa $m_i - c$ (kekurangan seragam), Menangani pembagian berantai bertingkat, Eksistensi blok bilangan komposit berurutan, Sisa pangkat atau pembagian bersusun. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Menyatukan sisa berturut-turut dengan beda tetap</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan pola $x \equiv a \pmod{m_i}$ secara kolektif dalam kerangka Penerapan pada sisa berantai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyatukan semua modulus bersisa sama menjadi satu kongruensi $\operatorname{kpk}$ sebelum memanggil CRT.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memanfaatkan pola $x \equiv a \pmod{m_i}$ secara kolektif.</li><li>Prasyarat: Sifat $\operatorname{kpk}$ untuk beberapa modulus sekaligus.</li><li>Batas penerapan: Penyederhanaan cepat untuk kasus sisa seragam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika semua kongruensi memiliki sisa yang sama $a$, yaitu $x \equiv a \pmod{m_i}$ untuk setiap $i$, maka $m_i \mid (x-a)$ untuk semua $i$, yang langsung berarti $x \equiv a \pmod{\operatorname{kpk}(m_1,\dots,m_k)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika semua kongruensi memiliki sisa yang sama $a$, yaitu $x \equiv a \pmod{m_i}$ untuk setiap $i$, maka $m_i \mid (x-a)$ untuk semua $i$, yang langsung berarti $x \equiv a \pmod{\operatorname{kpk}(m_1,\dots,m_k)}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bilangan yang bersisa $1$ saat dibagi $2, 3, 4, 5$ langsung memenuhi $x \equiv 1 \pmod{\operatorname{kpk}(2,3,4,5)} = 1 \pmod{60}$. Bila ditambah syarat habis dibagi $7$, CRT memberi $x \equiv 301 \pmod{420}$. Latihan: selesaikan $x \equiv 2 \pmod{3,4,5}$ dan $x \equiv 0 \pmod{11}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan cepat untuk kasus sisa seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 7 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan syarat tambahan yang memiliki sisa berbeda dari kelompok sisa seragam.</p>

  </details>

  <details>
  <summary><h3>B. Pola sisa $m_i - c$ (kekurangan seragam)</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi sisa besar positif menjadi sisa negatif kecil yang sama dalam kerangka Penerapan pada sisa berantai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengenali pola kekurangan konstan $m_i - a_i = c$ dan menyelesaikannya satu baris.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengonversi sisa besar positif menjadi sisa negatif kecil yang sama.</li><li>Prasyarat: Aritmetik residu negatif $-c \equiv m_i - c \pmod{m_i}$.</li><li>Batas penerapan: Transformasi sisa negatif seragam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sebuah bilangan selalu kurang $c$ untuk menjadi kelipatan setiap $m_i$, semua persamaan berubah menjadi $x \equiv -c \pmod{m_i}$, sehingga $x \equiv -c \pmod{\operatorname{kpk}(m_1,\dots,m_k)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Ketika sebuah bilangan selalu kurang $c$ untuk menjadi kelipatan setiap $m_i$, semua persamaan berubah menjadi $x \equiv -c \pmod{m_i}$, sehingga $x \equiv -c \pmod{\operatorname{kpk}(m_1,\dots,m_k)}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bilangan bersisa $3$ dibagi $4$, $4$ dibagi $5$, dan $5$ dibagi $6$ semuanya bernilai $-1$ modulo masing-masing pembagi. Maka $x \equiv -1 \equiv 59 \pmod{60}$. Latihan: cari bilangan positif terkecil yang bersisa $4$ dibagi $6$, $6$ dibagi $8$, dan $8$ dibagi $10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi sisa negatif seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyadari selisih tetap $m_i - a_i = c$ sehingga mengerjakan substitusi berantai yang panjang.</p>

  </details>

  <details>
  <summary><h3>C. Menangani pembagian berantai bertingkat</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan syarat habis dibagi dan sisa pada $x$, $x+1$, atau $x+2$ dalam kerangka Penerapan pada sisa berantai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menerjemahkan syarat keterbagian bertetangga $m_i \mid (x+k_i)$ menjadi sistem CRT yang benar tandanya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memodelkan syarat habis dibagi dan sisa pada $x$, $x+1$, atau $x+2$.</li><li>Prasyarat: Translasi aljabar pada sistem kongruensi.</li><li>Batas penerapan: Pemodelan keterbagian bilangan berurutan dengan CRT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sisa berantai sering muncul dalam bentuk $m_1 \mid x$, $m_2 \mid (x+1)$, $m_3 \mid (x+2)$. Tulis ulang menjadi $x \equiv 0 \pmod{m_1}$, $x \equiv -1 \pmod{m_2}$, dan $x \equiv -2 \pmod{m_3}$ agar masuk ke format baku CRT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Sisa berantai sering muncul dalam bentuk $m_1 \mid x$, $m_2 \mid (x+1)$, $m_3 \mid (x+2)$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cari $x$ terkecil dengan $6 \mid x$, $5 \mid (x-1)$, dan $7 \mid (x-2)$. Sistem $(0,2),(0,3),(1,5),(2,7)$ menghasilkan $x \equiv 156 \pmod{210}$. Cek: $156=6(26)$, $155=5(31)$, $154=7(22)$. Latihan: cari tiga bilangan berurutan terkecil yang masing-masing habis dibagi $3, 5, 7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan keterbagian bilangan berurutan dengan CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat memindahkan konstanta $k$ dari $m \mid (x+k)$ menjadi $x \equiv +k \pmod{m}$ alih-alih $-k$.</p>

  </details>

  <details>
  <summary><h3>D. Eksistensi blok bilangan komposit berurutan</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan CRT untuk membangun $k$ bilangan bulat berurutan yang semuanya komposit dalam kerangka Penerapan pada sisa berantai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonstruksi barisan bilangan komposit berurutan menggunakan sistem CRT pada prima-prima berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan CRT untuk membangun $k$ bilangan bulat berurutan yang semuanya komposit.</li><li>Prasyarat: Penerapan teorema keterbagian berantai dengan $k$ prima berbeda.</li><li>Batas penerapan: Aplikasi teoretis terkenal CRT terhadap celah antarbilangan prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil $k$ bilangan prima berbeda $p_1,\dots,p_k$. Sistem $x \equiv -i \pmod{p_i}$ untuk $i=1,\dots,k$ pasti punya solusi positif $x > p_k$ menurut CRT. Maka $x+1, x+2, \dots, x+k$ masing-masing habis dibagi oleh $p_i$ dan lebih besar dari $p_i$, sehingga semuanya komposit!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Ambil $k$ bilangan prima berbeda $p_1,\dots,p_k$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $k=3$ dengan prima $(2,3,5)$, sistem $x\equiv -1\pmod{2}, x\equiv -2\pmod{3}, x\equiv -3\pmod{5}$ memberi $x \equiv 7 \pmod{30}$ (ambil $x=7$: $8,9,10$ semuanya komposit!). Latihan: bangun 3 bilangan berurutan yang habis dibagi $3, 5, 7$ memakai CRT.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi teoretis terkenal CRT terhadap celah antarbilangan prima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mensyaratkan $x+i > p_i$ agar $p_i \mid (x+i)$ benar-benar membuktikan $x+i$ komposit (bukan prima $p_i$ sendiri).</p>

  </details>

  <details>
  <summary><h3>E. Sisa pangkat atau pembagian bersusun</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan CRT dengan teorema Fermat atau Euler untuk menghitung $a^n \bmod M$ dalam kerangka Penerapan pada sisa berantai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memecah masalah eksponensiasi modular besar menjadi komponen koprima kecil dan menggabungkannya kembali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan CRT dengan teorema Fermat atau Euler untuk menghitung $a^n \bmod M$.</li><li>Prasyarat: Faktorisasi modulus $M$ menjadi faktor koprima.</li><li>Batas penerapan: Akselerasi eksponensiasi modular via dekomposisi CRT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghitung $a^n \bmod M$ dengan $M$ komposit besar, faktorkan $M = m_1 m_2 \cdots m_k$ koprima berpasangan, hitung sisa $r_i = a^n \bmod m_i$ masing-masing secara kecil, lalu satukan kembali dengan CRT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk menghitung $a^n \bmod M$ dengan $M$ komposit besar, faktorkan $M = m_1 m_2 \cdots m_k$ koprima berpasangan, hitung sisa $r_i = a^n \bmod m_i$ masing-masing secara kecil, lalu satukan kembali dengan CRT. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $2^{100} \bmod 35$. Karena $2^4\equiv 1\pmod{5} \implies 2^{100}\equiv 1\pmod{5}$, dan $2^6\equiv 1\pmod{7} \implies 2^{100}\equiv 2^4\equiv 2\pmod{7}$. CRT pada $(1,5)$ dan $(2,7)$ memberi $2^{100} \equiv 16 \pmod{35}$. Latihan: hitung $3^{50} \bmod 77$ memakai CRT.</p>

  <h4>Batas Cakupan</h4>
  <p>Akselerasi eksponensiasi modular via dekomposisi CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 9. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mereduksi eksponen $n$ langsung modulo $\varphi(M)$ padahal $\operatorname{fpb}(a, M) > 1$; pendekatan per faktor prima lebih aman.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Menyusun soal sisa menjadi sistem</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menyusun soal sisa menjadi sistem secara berurutan melalui: Menangkap kata kunci modulus dan sisa dari narasi, Memeriksa satuan dan kelipatan tersembunyi, Menangani sisa bertahap yang bergantung pada hasil bagi, Mengonversi syarat batas cerita menjadi pertidaksamaan, Menyusun soal terbalik dari solusi target, Menguji kewajaran jawaban dalam konteks nyata. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Menangkap kata kunci modulus dan sisa dari narasi</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan kalimat sehari-hari menjadi pasangan $(a_i, m_i)$ dalam kerangka Menyusun soal sisa menjadi sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengekstrak seluruh relasi modulus dan sisa dari narasi soal secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerjemahkan kalimat sehari-hari menjadi pasangan $(a_i, m_i)$.</li><li>Prasyarat: Kosakata pembagian, kelompok, dan sisa dalam soal cerita.</li><li>Batas penerapan: Langkah penerjemahan kalimat bahasa alami ke model matematis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kata kunci seperti dikelompokkan per $m$, dibagi $m$, atau tersisa $a$ (kurang $c$) memetakan langsung ke $x \equiv a \pmod{m}$ (atau $x \equiv -c \pmod{m}$). Identifikasi variabel $x$ tunggal yang selalu tetap sepanjang narasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Kata kunci seperti dikelompokkan per $m$, dibagi $m$, atau tersisa $a$ (kurang $c$) memetakan langsung ke $x \equiv a \pmod{m}$ (atau $x \equiv -c \pmod{m}$). Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kelereng dibagi ke kantong isi $6$ sisa $2$, isi $9$ sisa $5$, dan isi $12$ sisa $8$ diterjemahkan sebagai $(2,6),(5,9),(8,12)$ dengan solusi $x \equiv 32 \pmod{36}$. Latihan: ubah narasi pembagian buku per tumpukan $4$ kurang $1$ dan per tumpukan $7$ sisa $3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah penerjemahan kalimat bahasa alami ke model matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 8 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi pembagi $m$ dan sisa $a$ saat membaca soal bertempo cepat.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa satuan dan kelipatan tersembunyi</h3></summary>

  <p><strong>Catatan:</strong> Menangani kasus benda yang dihitung dalam lusin, kodi, atau baris dalam kerangka Menyusun soal sisa menjadi sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menstandarkan semua pernyataan soal ke satu variabel kuantitas dasar yang seragam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menangani kasus benda yang dihitung dalam lusin, kodi, atau baris.</li><li>Prasyarat: Konversi satuan baku dan hubungan perkalian.</li><li>Batas penerapan: Penyeragaman satuan pada pemodelan sistem kongruensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika soal menyebut satuan berkelompok (misalnya $2$ baris tersisa $3$ buah atau selalu kurang satu lusin), pastikan semua persamaan dinyatakan dalam satuan dasar tunggal $x$ yang sama sebelum digabungkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika soal menyebut satuan berkelompok (misalnya $2$ baris tersisa $3$ buah atau selalu kurang satu lusin), pastikan semua persamaan dinyatakan dalam satuan dasar tunggal $x$ yang sama sebelum digabungkan. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika jumlah kursi saat disusun berpasangan sisa $1$, dalam baris lima kurang $2$, dan dalam lusinan sisa $5$, modelnya $x \equiv 1 \pmod{2}, x \equiv 3 \pmod{5}, x \equiv 5 \pmod{12}$ (bukan mod $1$). Latihan: selesaikan model satuan dasar tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyeragaman satuan pada pemodelan sistem kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan satuan lusin dengan satuan buah dalam satu sistem persamaan.</p>

  </details>

  <details>
  <summary><h3>C. Menangani sisa bertahap yang bergantung pada hasil bagi</h3></summary>

  <p><strong>Catatan:</strong> Mengubah cerita ambil setengah lalu sisa satu ke kongruensi biasa dalam kerangka Menyusun soal sisa menjadi sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membedakan kalimat sisa paralel dari sisa bersarang dan memodelkan keduanya secara benar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengubah cerita ambil setengah lalu sisa satu ke kongruensi biasa.</li><li>Prasyarat: Substitusi bertahap aljabar linear.</li><li>Batas penerapan: Perbedaan sisa paralel (CRT) vs sisa bersarang pada hasil bagi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soal seperti dibagi $3$ sisa $1$, lalu hasilnya dibagi $5$ sisa $2$ berarti $x = 3q + 1$ dan $q = 5r + 2$, sehingga $x = 15r + 7$, yaitu $x \equiv 7 \pmod{15}$. Jangan menuliskannya langsung sebagai dua kongruensi bebas terhadap $x$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Soal seperti dibagi $3$ sisa $1$, lalu hasilnya dibagi $5$ sisa $2$ berarti $x = 3q + 1$ dan $q = 5r + 2$, sehingga $x = 15r + 7$, yaitu $x \equiv 7 \pmod{15}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koin dibagi $3$ sisa $1$ ($x=3q+1$), hasil baginya $q$ dibagi $4$ sisa $3$ ($q=4r+3$), maka $x=12r+10 \equiv 10 \pmod{12}$. Latihan: terjemahkan tiga tahap beruntun dengan pembagi $2, 3, 5$ dan sisa $1, 2, 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbedaan sisa paralel (CRT) vs sisa bersarang pada hasil bagi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sisa pada hasil bagi sama dengan sisa pada bilangan asli $x$.</p>

  </details>

  <details>
  <summary><h3>D. Mengonversi syarat batas cerita menjadi pertidaksamaan</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan kondisi seperti antara 200 dan 300 ke solusi umum CRT dalam kerangka Menyusun soal sisa menjadi sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menerjemahkan seluruh syarat batas narasi menjadi pemilihan indeks $k$ yang akurat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menambahkan kondisi seperti antara 200 dan 300 ke solusi umum CRT.</li><li>Prasyarat: Pertidaksamaan linear satu variabel dan solusi $x = r + kM$.</li><li>Batas penerapan: Integrasi syarat rentang fisik dengan keluaran CRT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah sistem kongruensi menghasilkan $x = r + kM$, masukkan syarat cerita seperti $200 \le x \le 300$ untuk menemukan nilai bulat $k$ yang sah. Bila tidak ada $k$ bulat di rentang tersebut, soal tidak memiliki jawaban yang memenuhi batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Setelah sistem kongruensi menghasilkan $x = r + kM$, masukkan syarat cerita seperti $200 \le x \le 300$ untuk menemukan nilai bulat $k$ yang sah. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x \equiv 23 \pmod{105}$ dengan syarat jumlah siswa antara $200$ dan $300$: $200 \le 23 + 105k \le 300 \implies 177 \le 105k \le 277 \implies k = 2$, sehingga $x = 233$. Latihan: cari jawaban untuk rentang $[350, 450]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi syarat rentang fisik dengan keluaran CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil $r = 23$ sebagai jawaban akhir padahal narasi meminta nilai di atas $200$.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun soal terbalik dari solusi target</h3></summary>

  <p><strong>Catatan:</strong> Merancang soal cerita sisa unik dengan menentukan modulus lalu menghitung $a_i$ dalam kerangka Menyusun soal sisa menjadi sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun soal cerita CRT baru beserta kunci jawaban dan jaminan ketunggalannya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merancang soal cerita sisa unik dengan menentukan modulus lalu menghitung $a_i$.</li><li>Prasyarat: Aritmetik modulo dan pembuktian koprima.</li><li>Batas penerapan: Konstruksi soal uji dan validasi keunikan jawaban.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuat soal latihan mandiri yang valid, pilih dahulu jawaban rahasia $x_0$ dan beberapa modulus koprima dengan hasil kali $M > x_0$. Hitung $a_i = x_0 \bmod m_i$, lalu tulis ulang menjadi cerita yang konsisten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk membuat soal latihan mandiri yang valid, pilih dahulu jawaban rahasia $x_0$ dan beberapa modulus koprima dengan hasil kali $M > x_0$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pilih $x_0 = 83$ dan modulus $(4, 5, 7)$ dengan $M = 140 > 83$. Sisa: $83\equiv 3\pmod{4}, 83\equiv 3\pmod{5}, 83\equiv 6\pmod{7}$. Solusi unik di $[0,139]$ dijamin tepat $83$. Latihan: rancang satu soal dengan $x_0 = 117$ dan modulus $(5, 7, 9)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi soal uji dan validasi keunikan jawaban.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $M \le x_0$ sehingga soal tidak memiliki jawaban tunggal di rentang yang diharapkan.</p>

  </details>

  <details>
  <summary><h3>F. Menguji kewajaran jawaban dalam konteks nyata</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi satuan, tanda, dan makna fisik angka akhir dalam kerangka Menyusun soal sisa menjadi sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyajikan kesimpulan jawaban lengkap dengan satuan dan verifikasi kalimat cerita.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memverifikasi satuan, tanda, dan makna fisik angka akhir.</li><li>Prasyarat: Pengecekan balik narasi kalimat demi kalimat.</li><li>Batas penerapan: Validasi kontekstual hasil matematis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baca kembali soal asli dan substitusi jawaban akhir ke setiap kalimat narasi. Pastikan jumlah benda bulat non-negatif, tidak melebihi kapasitas wadah, dan selaras dengan semua kendala implisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Baca kembali soal asli dan substitusi jawaban akhir ke setiap kalimat narasi. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika jawaban $x = 233$ siswa, cek: $233 = 77(3)+2$ (sisa $2$ baris), $233 = 46(5)+3$ (sisa $3$ orang), $233 = 33(7)+2$ (sisa $2$ kelompok). Masuk akal untuk satu tingkat sekolah. Latihan: tinjau kembali soal buku jika hasil hitungnya $x = 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi kontekstual hasil matematis.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 10. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di angka matematis $r$ tanpa menafsirkannya kembali ke objek yang ditanyakan soal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tafsiran solusi terbesar di bawah batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tafsiran solusi terbesar di bawah batas secara berurutan melalui: Menentukan nilai k maksimum untuk x < B, Batas tak ketat x ≤ B dan kasus tepat di kelipatan, Mencari bilangan terbesar dengan banyak digit tertentu, Jarak solusi terbesar ke batas atas B, Tafsiran sisa ruang atau kapasitas tak terpakai. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Menentukan nilai k maksimum untuk x < B</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan fungsi lantai pada batas tegas $r + kM \le B - 1$ dalam kerangka Tafsiran solusi terbesar di bawah batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung solusi terbesar dengan tepat baik untuk batas ketat ($< B$) maupun batas tak ketat ($\le B$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan fungsi lantai pada batas tegas $r + kM \le B - 1$.</li><li>Prasyarat: Fungsi lantai $\lfloor \cdot \rfloor$ dan pemisahan $< $ vs $\le$.</li><li>Batas penerapan: Optimasi batas atas ketat untuk keluarga solusi CRT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mencari solusi terbesar yang strictly kurang dari $B$ ($x < B$), ubah menjadi $r + kM \le B - 1$, sehingga $k_{\max} = \lfloor (B - 1 - r) / M \rfloor$ dan $x_{\max} = r + k_{\max} M$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk mencari solusi terbesar yang strictly kurang dari $B$ ($x < B$), ubah menjadi $r + kM \le B - 1$, sehingga $k_{\max} = \lfloor (B - 1 - r) / M \rfloor$ dan $x_{\max} = r + k_{\max} M$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi terbesar di bawah $1000$ ($x < 1000$) untuk $x \equiv 23 \pmod{105}$ adalah $k_{\max} = \lfloor (999-23)/105 \rfloor = \lfloor 9.295 \rfloor = 9$, memberi $x_{\max} = 23 + 9(105) = 968$. Latihan: cari solusi terbesar di bawah $500$ untuk $(1,3),(2,5),(4,7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi batas atas ketat untuk keluarga solusi CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 9 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi $1$ pada $B$ saat soal menggunakan kata kurang dari (di bawah $B$).</p>

  </details>

  <details>
  <summary><h3>B. Batas tak ketat x ≤ B dan kasus tepat di kelipatan</h3></summary>

  <p><strong>Catatan:</strong> Membedakan perilaku rumus saat $B \equiv r \pmod{M}$ dalam kerangka Tafsiran solusi terbesar di bawah batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membedakan hasil tepat pada batas kritis $B \equiv r \pmod{M}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membedakan perilaku rumus saat $B \equiv r \pmod{M}$.</li><li>Prasyarat: Pembagian Euclid dan fungsi lantai.</li><li>Batas penerapan: Analisis titik batas tepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $B$ sendiri memenuhi sistem kongruensi ($B \equiv r \pmod{M}$), syarat $x \le B$ menerima $x = B$ sedangkan $x < B$ harus mundur satu periode penuh ke $B - M$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Saat $B$ sendiri memenuhi sistem kongruensi ($B \equiv r \pmod{M}$), syarat $x \le B$ menerima $x = B$ sedangkan $x < B$ harus mundur satu periode penuh ke $B - M$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x \equiv 23 \pmod{105}$ dan $B = 233$: syarat $x \le 233$ memberi $233$, sedangkan $x < 233$ memberi $128$. Latihan: uji batas $B = 105$ untuk $x \equiv 0 \pmod{105}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis titik batas tepat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kata di bawah selalu identik dengan paling banyak.</p>

  </details>

  <details>
  <summary><h3>C. Mencari bilangan terbesar dengan banyak digit tertentu</h3></summary>

  <p><strong>Catatan:</strong> Menghitung solusi CRT n-digit terbesar dan terkecil dalam kerangka Tafsiran solusi terbesar di bawah batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menemukan solusi CRT $n$-digit terkecil dan terbesar secara cepat dan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung solusi CRT n-digit terbesar dan terkecil.</li><li>Prasyarat: Batas bilangan $n$-digit $[10^{n-1}, 10^n - 1]$.</li><li>Batas penerapan: Penerapan batas atas pada domain jumlah digit tetap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan $3$-digit terletak di $[100, 999]$ dan bilangan $4$-digit di $[1000, 9999]$. Gunakan $k_{\max}$ pada $B = 10^n - 1$ untuk terbesar dan $k_{\min}$ pada $A = 10^{n-1}$ untuk terkecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Bilangan $3$-digit terletak di $[100, 999]$ dan bilangan $4$-digit di $[1000, 9999]$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x \equiv 32 \pmod{35}$, bilangan 3-digit terbesar adalah $32 + 35\lfloor (999-32)/35 \rfloor = 32 + 35(27) = 977$, sedangkan 3-digit terkecilnya $32 + 35\lceil 68/35 \rceil = 102$. Latihan: cari bilangan 4-digit terbesar yang bersisa $2, 3, 2$ saat dibagi $3, 5, 7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan batas atas pada domain jumlah digit tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas $1000$ untuk 3-digit alih-alih $999$.</p>

  </details>

  <details>
  <summary><h3>D. Jarak solusi terbesar ke batas atas B</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisa selisih $B - x_{\max}$ menggunakan aritmetik modulo dalam kerangka Tafsiran solusi terbesar di bawah batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung $x_{\max} = B - ((B - r) \bmod M)$ secara ringkas tanpa langkah pembagian ganda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung sisa selisih $B - x_{\max}$ menggunakan aritmetik modulo.</li><li>Prasyarat: Operasi sisa pembagian terhadap $M$.</li><li>Batas penerapan: Trik reduksi cepat batas atas dengan satu operasi modulo.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa harus menghitung $k_{\max}$, selisih $d = (B - r) \bmod M$ langsung menyatakan jarak dari $B$ mundur ke solusi terbesar $\le B$, yaitu $x_{\max} = B - d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Tanpa harus menghitung $k_{\max}$, selisih $d = (B - r) \bmod M$ langsung menyatakan jarak dari $B$ mundur ke solusi terbesar $\le B$, yaitu $x_{\max} = B - d$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x \equiv 23 \pmod{105}$ dan $B = 999$, hitung $(999 - 23) \bmod 105 = 976 \bmod 105 = 31$. Maka $x_{\max} = 999 - 31 = 968$! Latihan: cari solusi terbesar $\le 10000$ untuk $x \equiv 192 \pmod{385}$ menggunakan rumus selisih.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik reduksi cepat batas atas dengan satu operasi modulo.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai $d$ negatif saat $B < r$ tanpa menormalisasinya ke $[0, M-1]$.</p>

  </details>

  <details>
  <summary><h3>E. Tafsiran sisa ruang atau kapasitas tak terpakai</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan $B - x_{\max}$ dengan jumlah barang sisa atau waktu tunggu dalam kerangka Tafsiran solusi terbesar di bawah batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menafsirkan pasangan $(x_{\max}, B - x_{\max})$ secara akurat dalam konteks terapan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghubungkan $B - x_{\max}$ dengan jumlah barang sisa atau waktu tunggu.</li><li>Prasyarat: Pemodelan konteks batas anggaran dan kapasitas.</li><li>Batas penerapan: Penafsiran praktis atas solusi batas maksimum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam persoalan pengemasan atau anggaran, $x_{\max}$ menyatakan jumlah maksimum yang dapat dibeli atau dimuat sesuai syarat sisa, sementara $B - x_{\max}$ menyatakan sisa kapasitas atau dana yang tidak terpakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Dalam persoalan pengemasan atau anggaran, $x_{\max}$ menyatakan jumlah maksimum yang dapat dibeli atau dimuat sesuai syarat sisa, sementara $B - x_{\max}$ menyatakan sisa kapasitas atau dana yang tidak terpakai. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan anggaran Rp 999 ribu dan harga paket sesuai sistem $(2,3),(3,5),(2,7)$ (ribuan), pembelian maksimum tepat $968$ unit dan tersisa $31$ ribu. Latihan: tafsirkan selisih $500 - x_{\max}$ untuk sistem modulus $(4, 9, 11)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penafsiran praktis atas solusi batas maksimum.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 11. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan selisih kapasitas sebagai bagian dari solusi kongruensi alih-alih sisa batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel langkah sisa cina</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tabel langkah sisa cina secara berurutan melalui: Format tabel kolom standar CRT, Baris audit otomatis pada tabel, Tabel algoritma Euclid diperluas sampingan, Format tabel untuk algoritma Garner, Format tabel dekomposisi pangkat prima. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Format tabel kolom standar CRT</h3></summary>

  <p><strong>Catatan:</strong> Merancang lembar kerja 6 kolom: $i, m_i, a_i, M_i, y_i, a_i M_i y_i$ dalam kerangka Tabel langkah sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun tabel 6–7 kolom yang bersih, terbaca, dan dapat diaudit baris demi baris.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merancang lembar kerja 6 kolom: $i, m_i, a_i, M_i, y_i, a_i M_i y_i$.</li><li>Prasyarat: Komponen rumus konstruksi langsung Bab 3.</li><li>Batas penerapan: Standardisasi penyajian tabel untuk pekerjaan manual dan lembar ujian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel kerja terstruktur mencegah salah salin indeks. Kolom wajib memuat indeks $i$, modulus $m_i$, sisa $a_i$, modulus parsial $M_i = M/m_i$, invers $y_i = M_i^{-1} \bmod m_i$, dan kontribusi $t_i = a_i M_i y_i$ (opsional ditambah kolom $t_i \bmod M$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan kolom $i, m_i, a_i, M_i, y_i, a_i M_i y_i$ (ditambah $t_i \bmod M$). Isikan $M_i = M/m_i$, hitung $y_i = M_i^{-1} \bmod m_i$, kalikan $a_i M_i y_i$, lalu jumlahkan dan reduksi modulo $M$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris pertama $(3, 2)$ pada $(3,5,7)$ diisi $i=1, m_1=3, a_1=2, M_1=35, y_1=2, t_1=140, t_1\bmod 105 = 35$. Latihan: lengkapi baris ke-2 dan ke-3 pada lembar kerja tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Standardisasi penyajian tabel untuk pekerjaan manual dan lembar ujian.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 10 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk perhitungan invers di margin acak tanpa menyajikannya sejajar dengan baris modulus terkait.</p>

  </details>

  <details>
  <summary><h3>B. Baris audit otomatis pada tabel</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan baris cek $M_i y_i \bmod m_i$ dan jumlah $\sum e_i \bmod M$ dalam kerangka Tabel langkah sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mendeteksi kesalahan invers seketika melalui kolom audit $M_i y_i \bmod m_i$ dan cek jumlah basis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menambahkan baris cek $M_i y_i \bmod m_i$ dan jumlah $\sum e_i \bmod M$.</li><li>Prasyarat: Sifat ortogonal $e_i$ dari Bab 5B.</li><li>Batas penerapan: Mekanisme kendali mutu internal pada perhitungan CRT manual.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertakan dua pemeriksaan di dalam tabel: setiap baris wajib memenuhi $M_i y_i \equiv 1 \pmod{m_i}$, dan jumlah semua kolom $e_i = M_i y_i$ wajib memenuhi $\sum e_i \equiv 1 \pmod{M}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom cek $M_i y_i \bmod m_i$ (wajib bernilai $1$ pada tiap baris) serta baris total $\sum_{i=1}^k e_i \bmod M$ (wajib bernilai $1$ modulo $M$) sebelum menjumlahkan $a_i e_i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(5,7,11)$, baris cek mencatat $e_1+e_2+e_3 = 231+330+210 = 771 = 2(385)+1 \equiv 1 \pmod{385}$ sehingga seluruh invers $y_i$ terjamin akurat. Latihan: jalankan baris audit untuk modulus $(4, 9, 11)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme kendali mutu internal pada perhitungan CRT manual.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Baru menemukan salah invers setelah selesai menjumlahkan seluruh kontribusi $a_i e_i$.</p>

  </details>

  <details>
  <summary><h3>C. Tabel algoritma Euclid diperluas sampingan</h3></summary>

  <p><strong>Catatan:</strong> Menata perhitungan $y_i$ dalam mini-tabel tanpa merusak tabel utama dalam kerangka Tabel langkah sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung invers modulo dua digit menggunakan tabel Euclid dan memvalidasi perkalian akhirnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menata perhitungan $y_i$ dalam mini-tabel tanpa merusak tabel utama.</li><li>Prasyarat: Langkah rekursif Euclid diperluas.</li><li>Batas penerapan: Dokumentasi transparan pencarian invers modulus besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk modulus $m_i$ besar (di atas $20$), letakkan mini-tabel Euclid diperluas di bawah tabel utama agar proses reduksi $(M_i \bmod m_i) \cdot y_i \equiv 1 \pmod{m_i}$ terdokumentasi transparan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk modulus $m_i$ besar (di atas $20$), letakkan mini-tabel Euclid diperluas di bawah tabel utama agar proses reduksi $(M_i \bmod m_i) \cdot y_i \equiv 1 \pmod{m_i}$ terdokumentasi transparan. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencari $23^{-1} \bmod 41$: $41 = 1(23)+18$, $23 = 1(18)+5$, $18 = 3(5)+3$, $5 = 1(3)+2$, $3 = 1(2)+1$; substitusi mundur memberi $16(23) - 9(41) = -1$, sehingga $25(23) - 14(41) = 1$ dan $y_i = 25 \pmod{41}$. Cek: $23\cdot 25 = 575 = 14(41)+1$. Latihan: ulangi mini-tabel untuk $17^{-1} \bmod 31$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi transparan pencarian invers modulus besar.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan tanda $+1$ vs $-1$ di akhir substitusi mundur Euclid.</p>

  </details>

  <details>
  <summary><h3>D. Format tabel untuk algoritma Garner</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tabel koefisien radiks campuran $c_i$ secara bertingkat dalam kerangka Tabel langkah sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengisi tabel Garner untuk $4$ modulus secara runtut dan merekonstruksi solusi tunggalnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun tabel koefisien radiks campuran $c_i$ secara bertingkat.</li><li>Prasyarat: Algoritma Garner (Bab 3E).</li><li>Batas penerapan: Lembar kerja untuk metode Garner multi-modulus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel Garner mencatat kolom $i$, modulus $m_i$, sisa $a_i$, nilai evaluasi sementara modulo $m_i$, invers kumulatif $(\prod_{j<i} m_j)^{-1} \bmod m_i$, dan digit radiks campuran $c_{i-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Tabel Garner mencatat kolom $i$, modulus $m_i$, sisa $a_i$, nilai evaluasi sementara modulo $m_i$, invers kumulatif $(\prod_{j<i} m_j)^{-1} \bmod m_i$, dan digit radiks campuran $c_{i-1}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(2,3),(3,5),(2,7),(4,11)$: baris 1 memberi $c_0=2$; baris 2 memberi $c_1=2$ ($x_2=8$); baris 3 memberi $c_2=1$ ($x_3=23$); baris 4 memberi $x_4 \equiv 23 + 105 c_3 \equiv 4 \pmod{11} \implies 1+6c_3\equiv 4 \implies 105\equiv 6\pmod{11}$ dan $6^{-1}\equiv 2\pmod{11}$, sehingga $c_3 = (4-1)\cdot 2 = 6$ dan $x = 23 + 6(105) = 653$. Cek: $653\bmod 3=2, 653\bmod 5=3, 653\bmod 7=2, 653\bmod 11=4$. Latihan: tambah baris modulus $13$ dengan sisa $5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Lembar kerja untuk metode Garner multi-modulus.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> <em>Resonance</em> (2015), Multivariable Chinese Remainder Theorem, 20(3), 206&ndash;216 (<a href="https://www.ias.ac.in/article/fulltext/reso/020/03/0206-0216">ias.ac.in</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan suku $c_0 + c_1 m_1 + \dots$ sebelumnya saat menghitung residu target $a_i - x_{i-1} \pmod{m_i}$.</p>

  </details>

  <details>
  <summary><h3>E. Format tabel dekomposisi pangkat prima</h3></summary>

  <p><strong>Catatan:</strong> Menyusun matriks baris-persamaan terhadap kolom-bilangan-prima dalam kerangka Tabel langkah sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membangun matriks pangkat prima dan langsung menarik kesimpulan konsistensi serta pangkat tertinggi per kolom.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun matriks baris-persamaan terhadap kolom-bilangan-prima.</li><li>Prasyarat: Dekomposisi pangkat prima (Bab 6C).</li><li>Batas penerapan: Matriks pemeriksaan visual sistem modulus umum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sistem non-koprima besar, buat matriks dengan baris mewakili tiap persamaan asli dan kolom mewakili tiap faktor prima $p$. Isi setiap sel dengan residu $a_i \bmod p^{e}$ untuk melihat keselarasan secara visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk sistem non-koprima besar, buat matriks dengan baris mewakili tiap persamaan asli dan kolom mewakili tiap faktor prima $p$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(2,6),(5,9),(8,12)$, kolom $p=2$ memuat $0\pmod{2}$ dan $0\pmod{4}$; kolom $p=3$ memuat $2\pmod{3}, 5\pmod{9}, 2\pmod{3}$. Konflik langsung tampak bila satu kolom memuat dua sisa tak kompatibel. Latihan: buat matriks prima untuk $(1,6),(7,10),(13,15)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Matriks pemeriksaan visual sistem modulus umum.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 12. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan kolom prima berbeda dalam satu uji keselarasan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum sisa cina</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum sisa cina secara berurutan melalui: Mengabaikan syarat koprima berpasangan, Mengambil invers modulo M alih-alih modulo m_i, Lupa mereduksi atau salah tanda pada residu negatif, Tidak mengecek kompatibilitas setelah reduksi koefisien, Menyajikan jawaban mentah tanpa uji balik. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Mengabaikan syarat koprima berpasangan</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa rumus klasik gagal total pada $(6, 10, 15)$ dalam kerangka Kesalahan umum sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengenali sejak dini mengapa ketiadaan invers $M_i$ adalah gejala pelanggaran syarat koprima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menganalisis mengapa rumus klasik gagal total pada $(6, 10, 15)$.</li><li>Prasyarat: Definisi koprima berpasangan vs bersama (Bab 2D).</li><li>Batas penerapan: Diagnosis kesalahan struktural paling sering dijumpai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling klasik ialah menghitung $M_i = M/m_i$ padahal $\operatorname{fpb}(m_i, m_j) > 1$. Saat itu $\operatorname{fpb}(M_i, m_i) > 1$ sehingga invers $y_i = M_i^{-1} \bmod m_i$ secara matematis tidak ada.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Kesalahan paling klasik ialah menghitung $M_i = M/m_i$ padahal $\operatorname{fpb}(m_i, m_j) > 1$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(6, 10, 15)$, $M = 900$ dan $M_1 = 150$. Karena $\operatorname{fpb}(150, 6) = 6 \neq 1$, tidak ada bilangan bulat $y_1$ yang memenuhi $150 y_1 \equiv 1 \pmod{6}$. Latihan: identifikasi penyebab gagalnya invers pada modulus $(4, 6, 9)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis kesalahan struktural paling sering dijumpai.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 11 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa menjalankan rumus Lagrange ketika ada faktor persekutuan antarmodulus.</p>

  </details>

  <details>
  <summary><h3>B. Mengambil invers modulo M alih-alih modulo m_i</h3></summary>

  <p><strong>Catatan:</strong> Memperbaiki salah ruang modulus saat menghitung $y_i$ dalam kerangka Kesalahan umum sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan matematis mengapa $y_i$ wajib dihitung modulo $m_i$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memperbaiki salah ruang modulus saat menghitung $y_i$.</li><li>Prasyarat: Definisi invers modular $M_i y_i \equiv 1 \pmod{m_i}$.</li><li>Batas penerapan: Koreksi konseptual atas definisi $y_i$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak pemula mengira $y_i$ adalah invers dari $M_i$ modulo $M$. Padahal $M_i$ selalu berbagi faktor besar dengan $M$ (yaitu $M_i$ sendiri!), sehingga inversnya hanya terdefinisi modulo $m_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti perhitungan yang keliru $M_i y_i \equiv 1 \pmod{M}$ dengan kongruensi tereduksi $(M_i \bmod m_i) y_i \equiv 1 \pmod{m_i}$; verifikasi $\gcd(M_i, m_i) = 1$ sebelum memanggil Euclid diperluas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(3,5,7)$, $M=105$ dan $M_1=35$. $\operatorname{fpb}(35,105)=35>1$ (invers mod $105$ tidak ada), sedangkan $\operatorname{fpb}(35,3)=1$ memberi invers $y_1=2 \pmod{3}$. Latihan: koreksi kesalahan siswa yang mencoba mencari $21^{-1} \bmod 105$.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi konseptual atas definisi $y_i$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan persamaan $M_i y_i \equiv 1 \pmod{M}$ pada kalkulator modular.</p>

  </details>

  <details>
  <summary><h3>C. Lupa mereduksi atau salah tanda pada residu negatif</h3></summary>

  <p><strong>Catatan:</strong> Menghindari jebakan $a - b$ negatif dan pembulatan bahasa pemrograman dalam kerangka Kesalahan umum sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengolah selisih negatif secara akurat dalam substitusi, Garner, dan hasil akhir CRT.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghindari jebakan $a - b$ negatif dan pembulatan bahasa pemrograman.</li><li>Prasyarat: Aritmetik modulo bilangan negatif.</li><li>Batas penerapan: Pencegahan kesalahan tanda pada aritmetik modular.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam substitusi maupun Garner, pengurangan $a_2 - a_1$ sering bernilai negatif. Selalu tambahkan kelipatan positif modulus $m$ hingga berada di $[0, m-1]$ sebelum mengalikan invers agar tidak kehilangan tanda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Dalam substitusi maupun Garner, pengurangan $a_2 - a_1$ sering bernilai negatif. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam $3t \equiv 1 - 4 \equiv -3 \pmod{5}$, reduksi $-3$ menjadi $2 \pmod{5}$, lalu kalikan invers $3^{-1}\equiv 2\pmod{5}$ untuk memperoleh $t \equiv 4 \pmod{5}$. Latihan: perbaiki perhitungan $5t \equiv 2 - 6 \pmod{7}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan kesalahan tanda pada aritmetik modular.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai mutlak $|a_2 - a_1|$ alih-alih menambahkan kelipatan modulus.</p>

  </details>

  <details>
  <summary><h3>D. Tidak mengecek kompatibilitas setelah reduksi koefisien</h3></summary>

  <p><strong>Catatan:</strong> Mendeteksi kegagalan sistem linear $a_i x \equiv b_i \pmod{m_i}$ dalam kerangka Kesalahan umum sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu melakukan uji kompatibilitas pada modulus hasil penyederhanaan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mendeteksi kegagalan sistem linear $a_i x \equiv b_i \pmod{m_i}$.</li><li>Prasyarat: Reduksi kongruensi linear (Bab 4E).</li><li>Batas penerapan: Kasus tepi pada sistem berkoefisien.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua kongruensi awal bisa tampak memakai modulus koprima sebelum disederhanakan, tetapi sesudah dibagi $g_i = \operatorname{fpb}(a_i, m_i)$ modulus tereduksinya justru bisa memiliki faktor persekutuan yang berbenturan!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Dua kongruensi awal bisa tampak memakai modulus koprima sebelum disederhanakan, tetapi sesudah dibagi $g_i = \operatorname{fpb}(a_i, m_i)$ modulus tereduksinya justru bisa memiliki faktor persekutuan yang berbenturan!. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $2x \equiv 4 \pmod{6}$ menjadi $x \equiv 2 \pmod{3}$, sementara $3x \equiv 3 \pmod{9}$ menjadi $x \equiv 1 \pmod{3}$. Awalnya $\operatorname{fpb}(6,9)=3$, namun kedua persamaan yang telah disederhanakan justru menuntut sisa berbeda modulo $3$! Latihan: cek konsistensi $4x \equiv 2 \pmod{10}$ dan $3x \equiv 1 \pmod{15}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus tepi pada sistem berkoefisien.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan persamaan linear lalu lupa menguji ulang kompatibilitas modulus tereduksi.</p>

  </details>

  <details>
  <summary><h3>E. Menyajikan jawaban mentah tanpa uji balik</h3></summary>

  <p><strong>Catatan:</strong> Menjadikan verifikasi modulo setiap $m_i$ sebagai kewajiban mutlak dalam kerangka Kesalahan umum sisa cina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menemukan letak kesalahan pada solusi CRT yang salah hanya dengan melakukan uji balik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menjadikan verifikasi modulo setiap $m_i$ sebagai kewajiban mutlak.</li><li>Prasyarat: Prosedur verifikasi (Bab 1D dan Bab 5E).</li><li>Batas penerapan: Budaya verifikasi akhir sebelum menyerahkan jawaban.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir semua kesalahan hitung CRT (salah salin digit, salah kali, lupa kurangi $M$) langsung tertangkap oleh uji balik 10 detik: hitung $r \bmod m_i$ untuk semua $i$ dari awal soal asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Hampir semua kesalahan hitung CRT (salah salin digit, salah kali, lupa kurangi $M$) langsung tertangkap oleh uji balik 10 detik: hitung $r \bmod m_i$ untuk semua $i$ dari awal soal asli. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang siswa memperoleh $x = 213$ untuk $(2,3),(3,5),(2,7)$: cek $213 \bmod 3 = 0 \neq 2$, langsung ketahuan salah! Koreksi reduksi $233 \bmod 105 = 23$ lolos ketiga uji. Latihan: audit tiga jawaban siswa $(15, 29, 59)$ pada sistem $(3,4),(4,5),(5,6)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Budaya verifikasi akhir sebelum menyerahkan jawaban.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 13. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil yang terlihat kecil di bawah $M$ otomatis sudah benar tanpa diuji ke soal asli.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan dua modulus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan dua modulus secara berurutan melalui: Pasangan koprima kecil (di bawah 10), Pasangan koprima menengah (10 hingga 50), Pasangan modulus pangkat prima dan koprima, Pasangan tidak koprima yang selaras, Pasangan tidak koprima yang bertentangan, Sistem dua persamaan berkoefisien linear. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Pasangan koprima kecil (di bawah 10)</h3></summary>

  <p><strong>Catatan:</strong> Melatih kecepatan hitung mental untuk modulus $3,4,5,7,8,9$ dalam kerangka Latihan dua modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyelesaikan sistem dua modulus kecil secara akurat dalam waktu singkat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Melatih kecepatan hitung mental untuk modulus $3,4,5,7,8,9$.</li><li>Prasyarat: Identitas Bezout dan substitusi cepat.</li><li>Batas penerapan: Latihan dasar kecepatan untuk dua modulus kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada modulus kecil di bawah $10$, substitusi berantai maupun tabel kelipatan modulus terbesar bekerja sangat cepat. Selalu mulai substitusi dari modulus yang lebih besar agar iterasi percobaan minimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Pada modulus kecil di bawah $10$, substitusi berantai maupun tabel kelipatan modulus terbesar bekerja sangat cepat. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x \equiv 3 \pmod{4}$ dan $x \equiv 2 \pmod{9}$: uji $x = 2, 11, \dots$ modulo $4$: $2 \equiv 2$, $11 \equiv 3$ — selesai dalam dua langkah, $x \equiv 11 \pmod{36}$! Latihan: selesaikan $(2,5),(4,7)$ dan $(1,4),(3,7)$ secara mental.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar kecepatan untuk dua modulus kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 12 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai uji daftar kelipatan dari modulus terkecil sehingga memerlukan langkah dua kali lebih banyak.</p>

  </details>

  <details>
  <summary><h3>B. Pasangan koprima menengah (10 hingga 50)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan Euclid diperluas secara sistematis dalam kerangka Latihan dua modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung invers dan solusi unik modulo $m_1 m_2$ secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerapkan Euclid diperluas secara sistematis.</li><li>Prasyarat: Algoritma Euclid diperluas.</li><li>Batas penerapan: Latihan formal dua modulus menengah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat kedua modulus berada di rentang $11$ hingga $49$, penebakan kelipatan menjadi rawan salah. Gunakan metode substitusi terstruktur dengan invers dari Euclid diperluas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Saat kedua modulus berada di rentang $11$ hingga $49$, penebakan kelipatan menjadi rawan salah. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan $x \equiv 7 \pmod{13}$ dan $x \equiv 11 \pmod{17}$. Dari $13t \equiv 4 \pmod{17}$, karena $13\cdot 4 = 52 \equiv 1 \pmod{17}$, didapat $t \equiv 16 \pmod{17}$. Maka $x \equiv 7 + 13(16) = 215 \pmod{221}$. Cek: $215=16(13)+7$ dan $215=12(17)+11$. Latihan: selesaikan $(5,11),(9,19)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan formal dua modulus menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan invers $4$ dengan $4$ lalu lupa mereduksi ke $[0, 16]$.</p>

  </details>

  <details>
  <summary><h3>C. Pasangan modulus pangkat prima dan koprima</h3></summary>

  <p><strong>Catatan:</strong> Latihan pada modulus seperti $(8, 25)$ atau $(9, 16)$ dalam kerangka Latihan dua modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memanfaatkan sifat $25 \equiv 1 \pmod{8}$ dan sejenisnya untuk mempercepat solusi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan pada modulus seperti $(8, 25)$ atau $(9, 16)$.</li><li>Prasyarat: Identitas invers pangkat prima.</li><li>Batas penerapan: Pasangan pangkat prima yang relevan untuk analisis basis sepuluh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $2^a$ dan $5^b$ sangat sering dipakai dalam analisis digit akhir bilangan bulat. Hasil kalinya $10^k$ langsung memperlihatkan $k$ digit terakhir solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Pasangan $2^a$ dan $5^b$ sangat sering dipakai dalam analisis digit akhir bilangan bulat. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan $x \equiv 3 \pmod{8}$ dan $x \equiv 17 \pmod{25}$. Tulis $x=17+25t \equiv 3 \pmod{8} \implies t \equiv 2 \pmod{8}$. Maka $x \equiv 17 + 50 = 67 \pmod{200}$. Latihan: selesaikan $(5,16)$ dan $(19,25)$ untuk mencari $2$ digit akhir modulo $400$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pasangan pangkat prima yang relevan untuk analisis basis sepuluh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mereduksi $25 \bmod 8$ menjadi $3$ alih-alih $1$.</p>

  </details>

  <details>
  <summary><h3>D. Pasangan tidak koprima yang selaras</h3></summary>

  <p><strong>Catatan:</strong> Latihan penggabungan dua modulus berfaktor persekutuan dalam kerangka Latihan dua modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menurunkan solusi unik modulo $\operatorname{kpk}$ untuk pasangan non-koprima secara benar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan penggabungan dua modulus berfaktor persekutuan.</li><li>Prasyarat: Teorema Ore dan penggabungan modulo $\operatorname{kpk}$ (Bab 6B).</li><li>Batas penerapan: Latihan pasangan non-koprima kompatibel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latih disiplin memeriksa $g = \operatorname{fpb}(m_1, m_2) \mid (a_2 - a_1)$, membagi semua suku kongruensi substitusi dengan $g$, lalu menyatakan hasil dalam modulo $\operatorname{kpk}(m_1, m_2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Latih disiplin memeriksa $g = \operatorname{fpb}(m_1, m_2) \mid (a_2 - a_1)$, membagi semua suku kongruensi substitusi dengan $g$, lalu menyatakan hasil dalam modulo $\operatorname{kpk}(m_1, m_2)$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan $(5,12)$ dan $(13,20)$. $g=4$, cek $4 \mid (13-5)=8$ (sah!), $\operatorname{kpk}=60$. Dari $12t \equiv 8 \pmod{20}$ bagi $4$: $3t \equiv 2 \pmod{5} \implies t \equiv 4 \pmod{5}$. Hasil: $x \equiv 5 + 48 = 53 \pmod{60}$. Latihan: selesaikan $(7,18)$ dan $(13,24)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pasangan non-koprima kompatibel.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi modulus baru dengan $g$ sehingga memberi solusi modulo $240$ alih-alih $60$.</p>

  </details>

  <details>
  <summary><h3>E. Pasangan tidak koprima yang bertentangan</h3></summary>

  <p><strong>Catatan:</strong> Latihan mengenali dan membuktikan tidak adanya solusi dalam kerangka Latihan dua modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membedakan pasangan kompatibel dan inkonsisten disertai bukti keterbagian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan mengenali dan membuktikan tidak adanya solusi.</li><li>Prasyarat: Kriteria kompatibilitas Ore (Bab 7C).</li><li>Batas penerapan: Latihan diskriminasi eksistensi solusi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Campurkan soal kompatibel dan tidak kompatibel agar refleks pengujian $\operatorname{fpb}(m_1, m_2) \mid (a_2 - a_1)$ selalu hidup sebelum mulai menghitung invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Campurkan soal kompatibel dan tidak kompatibel agar refleks pengujian $\operatorname{fpb}(m_1, m_2) \mid (a_2 - a_1)$ selalu hidup sebelum mulai menghitung invers. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $(4,14)$ dan $(9,21)$. $g = \operatorname{fpb}(14,21) = 7$. Selisih $9 - 4 = 5$, dan $7 \nmid 5$, sehingga tidak ada solusi bulat. Latihan: klasifikasikan mana yang punya solusi: (i) $(3,15),(11,25)$; (ii) $(4,12),(10,18)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan diskriminasi eksistensi solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghafal prosedur hitung tanpa melatih penolakan kasus inkonsisten.</p>

  </details>

  <details>
  <summary><h3>F. Sistem dua persamaan berkoefisien linear</h3></summary>

  <p><strong>Catatan:</strong> Menormalisasi $a_1 x \equiv b_1 \pmod{m_1}$ dan $a_2 x \equiv b_2 \pmod{m_2}$ lalu menyelesaikannya dalam kerangka Latihan dua modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mereduksi dan menyelesaikan pasangan kongruensi berkoefisien hingga tahap uji balik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menormalisasi $a_1 x \equiv b_1 \pmod{m_1}$ dan $a_2 x \equiv b_2 \pmod{m_2}$ lalu menyelesaikannya.</li><li>Prasyarat: Penyederhanaan kongruensi linear (Bab 4E).</li><li>Batas penerapan: Integrasi kongruensi linear dengan CRT dua modulus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sederhanakan tiap persamaan ke bentuk $x \equiv c_i \pmod{m'_i}$ terlebih dahulu, uji kompatibilitas $(m'_1, m'_2)$, lalu gabungkan dengan CRT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Sederhanakan tiap persamaan ke bentuk $x \equiv c_i \pmod{m'_i}$ terlebih dahulu, uji kompatibilitas $(m'_1, m'_2)$, lalu gabungkan dengan CRT. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $3x \equiv 5 \pmod{8}$ menjadi $x \equiv 7 \pmod{8}$ (karena $3^2\equiv 1\pmod{8}$), dan $4x \equiv 6 \pmod{14}$ dibagi $2$ menjadi $2x \equiv 3 \pmod{7} \implies x \equiv 5 \pmod{7}$. CRT memberi $x \equiv 47 \pmod{56}$. Cek: $3(47)=141\equiv 5\pmod{8}$, $4(47)=188\equiv 6\pmod{14}$. Latihan: selesaikan $5x \equiv 3 \pmod{11}$ dan $2x \equiv 8 \pmod{12}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi kongruensi linear dengan CRT dua modulus.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 14. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis modulus kedua tetap $14$ padahal faktor $2$ sudah dicoret.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan tiga modulus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan tiga modulus secara berurutan melalui: Tiga modulus koprima klasik kecil, Tiga modulus dengan satu modulus komposit, Tiga modulus dengan faktor persekutuan bersama, Tiga modulus berbatas interval [A, B], Latihan empat modulus dengan metode Garner. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Tiga modulus koprima klasik kecil</h3></summary>

  <p><strong>Catatan:</strong> Latihan penuh memakai tabel Lagrange dan substitusi pada modulus di bawah $12$ dalam kerangka Latihan tiga modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyelesaikan sistem tiga modulus kecil tanpa error tanda maupun reduksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan penuh memakai tabel Lagrange dan substitusi pada modulus di bawah $12$.</li><li>Prasyarat: Tabel CRT (Bab 11A) dan verifikasi tiga persamaan.</li><li>Batas penerapan: Latihan inti tiga modulus kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan efisiensi tabel basis $e_i$ terhadap substitusi berantai untuk mengokohkan intuisi numerik sebelum melangkah ke modulus dua digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Bandingkan efisiensi tabel basis $e_i$ terhadap substitusi berantai untuk mengokohkan intuisi numerik sebelum melangkah ke modulus dua digit. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan $(1,3),(4,5),(6,7)$. Basis $(70,21,15)$ memberi $x = 1(70)+4(21)+6(15) = 244 \equiv 34 \pmod{105}$. Cek: $34\equiv 1(3), 4(5), 6(7)$. Latihan: selesaikan $(2,4),(1,5),(3,9)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan inti tiga modulus kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 13 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyalin salah satu angka dari kolom $e_i$ saat mengalikan $a_i$.</p>

  </details>

  <details>
  <summary><h3>B. Tiga modulus dengan satu modulus komposit</h3></summary>

  <p><strong>Catatan:</strong> Latihan mengenali pasangan koprima yang melibatkan $6, 8, 9, 10,$ atau $12$ dalam kerangka Latihan tiga modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memproses tiga modulus komposit yang koprima berpasangan secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan mengenali pasangan koprima yang melibatkan $6, 8, 9, 10,$ atau $12$.</li><li>Prasyarat: Uji $\operatorname{fpb}$ berpasangan.</li><li>Batas penerapan: Penerapan CRT klasik pada modulus komposit yang saling koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulus komposit tidak melarang pemakaian CRT klasik selama ketiga pasangan tetap saling koprima, misalnya $(8, 9, 25)$ atau $(7, 11, 12)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Modulus komposit tidak melarang pemakaian CRT klasik selama ketiga pasangan tetap saling koprima, misalnya $(8, 9, 25)$ atau $(7, 11, 12)$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(3,8),(5,9),(7,11)$, semua koprima berpasangan dengan $M=792$. Substitusi: $x=5+9t\equiv 3\pmod{8} \implies t\equiv 6\pmod{8} \implies x\equiv 59\pmod{72}$; lanjut $59+72s\equiv 7\pmod{11} \implies 4+6s\equiv 7 \implies 6s\equiv 3 \implies 2s\equiv 1 \implies s\equiv 6\pmod{11}$. Maka $x\equiv 59+432=491\pmod{792}$. Cek: $491=61(8)+3$, $491=54(9)+5$, $491=44(11)+7$. Latihan: selesaikan $(1,8),(2,9),(3,25)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan CRT klasik pada modulus komposit yang saling koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengira CRT hanya berlaku untuk bilangan prima saja.</p>

  </details>

  <details>
  <summary><h3>C. Tiga modulus dengan faktor persekutuan bersama</h3></summary>

  <p><strong>Catatan:</strong> Latihan dekomposisi pangkat prima untuk tiga persamaan non-koprima dalam kerangka Latihan tiga modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mendeteksi konflik tersembunyi atau menemukan solusi modulo $\operatorname{kpk}$ dengan matriks prima.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Latihan dekomposisi pangkat prima untuk tiga persamaan non-koprima.</li><li>Prasyarat: Matriks pangkat prima (Bab 11E).</li><li>Batas penerapan: Latihan tiga modulus non-koprima via matriks prima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan matriks pangkat prima untuk menyederhanakan tiga modulus yang berbagi faktor $2, 3,$ atau $5$, pastikan setiap kolom konsisten, lalu gabungkan pangkat tertinggi dengan CRT klasik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Gunakan matriks pangkat prima untuk menyederhanakan tiga modulus yang berbagi faktor $2, 3,$ atau $5$, pastikan setiap kolom konsisten, lalu gabungkan pangkat tertinggi dengan CRT klasik. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan $(2,6),(8,10),(14,15)$. Kolom $2$: $0(2), 0(2)$ (selaras); kolom $3$: $2(3), 2(3)$ (selaras); kolom $5$: $3(5), 4(5)$ (KONFLIK!). Maka sistem tidak punya solusi. Latihan: selesaikan $(1,6),(5,10),(11,15)$ dengan matriks yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan tiga modulus non-koprima via matriks prima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memecah modulus $15$ menjadi $(3,5)$ sehingga melewatkan konflik di kolom prima $5$.</p>

  </details>

  <details>
  <summary><h3>D. Tiga modulus berbatas interval [A, B]</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan CRT tiga modulus dengan pencarian cacah solusi dalam selang dalam kerangka Latihan tiga modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung seluruh solusi valid di dalam interval yang ditetapkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan CRT tiga modulus dengan pencarian cacah solusi dalam selang.</li><li>Prasyarat: Rumus $k_{\min}$ dan $k_{\max}$ (Bab 4F).</li><li>Batas penerapan: Integrasi tiga modulus dengan pembatasan interval.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memperoleh $x \equiv r \pmod{M}$, terapkan batas $[A, B]$ untuk mencacah dan menyebutkan solusi terkecil maupun terbesar dalam selang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Setelah memperoleh $x \equiv r \pmod{M}$, terapkan batas $[A, B]$ untuk mencacah dan menyebutkan solusi terkecil maupun terbesar dalam selang. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(2,3),(3,5),(2,7)$ ($x \equiv 23 \pmod{105}$), berapa banyak solusi di $[200, 700]$? $k_{\min}=\lceil 177/105\rceil = 2$ ($233$), $k_{\max}=\lfloor 677/105\rfloor = 6$ ($653$); ada $5$ solusi. Latihan: daftar semua solusi $(1,2),(2,3),(3,5)$ di $[100, 200]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi tiga modulus dengan pembatasan interval.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira solusi di bawah $M$ saja yang dihitung padahal batas selang dimulai di atas $M$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan empat modulus dengan metode Garner</h3></summary>

  <p><strong>Catatan:</strong> Memperluas keterampilan dari tiga ke empat modulus secara terukur dalam kerangka Latihan tiga modulus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memperluas solusi tiga modulus ke empat atau lima modulus secara bertahap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memperluas keterampilan dari tiga ke empat modulus secara terukur.</li><li>Prasyarat: Tabel Garner (Bab 11D).</li><li>Batas penerapan: Transisi dari tiga ke empat modulus memakai metode Garner.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagai jembatan ke sistem besar, latih satu soal empat modulus memakai Garner sehingga angka antara tetap kecil dan dapat dikerjakan tanpa kalkulator berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Sebagai jembatan ke sistem besar, latih satu soal empat modulus memakai Garner sehingga angka antara tetap kecil dan dapat dikerjakan tanpa kalkulator berat. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selesaikan $(1,2),(2,3),(3,5),(4,7)$. Tiga persamaan pertama menghasilkan $x \equiv 23 \pmod{30}$ ($23\bmod 2=1, 23\bmod 3=2, 23\bmod 5=3$). Lanjut ke $(4,7)$: $23+30c_3 \equiv 4\pmod{7} \implies 2+2c_3\equiv 4\pmod{7} \implies c_3=1$. Maka $x \equiv 23+30=53 \pmod{210}$. Cek: $53\bmod 7=4$. Latihan: tambahkan syarat kelima $x\equiv 6\pmod{11}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi dari tiga ke empat modulus memakai metode Garner.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 15. <em>Sumber:</em> <em>Resonance</em> (2015), Multivariable Chinese Remainder Theorem, 20(3), 206&ndash;216 (<a href="https://www.ias.ac.in/article/fulltext/reso/020/03/0206-0216">ias.ac.in</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pengecekan modulus antara $m_1 m_2 m_3 = 30$ sebelum masuk ke modulus keempat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita jumlah barang bersisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Soal cerita jumlah barang bersisa secara berurutan melalui: Masalah pengemasan kotak dan peti, Masalah formasi barisan dan parade, Masalah pembagian koin dan hadiah, Soal jebakan dengan syarat mustahil, Soal inventori dengan batas ganda (berat dan cacah). Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Masalah pengemasan kotak dan peti</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan barang yang selalu menyisakan stok saat dikemas dalam ukuran berbeda dalam kerangka Soal cerita jumlah barang bersisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyelesaikan soal pengemasan dengan modulus non-koprima dan memilih jawaban sesuai kapasitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memodelkan barang yang selalu menyisakan stok saat dikemas dalam ukuran berbeda.</li><li>Prasyarat: Pemodelan narasi (Bab 9A).</li><li>Batas penerapan: Penerapan CRT pada logistik pengemasan barang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barang yang dikemas isi $m_1, m_2, m_3$ dan masing-masing bersisa $a_1, a_2, a_3$ langsung diterjemahkan ke sistem CRT dengan kendala batas gudang atau pembelian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Barang yang dikemas isi $m_1, m_2, m_3$ dan masing-masing bersisa $a_1, a_2, a_3$ langsung diterjemahkan ke sistem CRT dengan kendala batas gudang atau pembelian. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang petani mengemas telur dalam rak isi $6$ sisa $4$, isi $8$ sisa $6$, dan isi $10$ sisa $8$. Semua kurang $2$, sehingga $x \equiv -2 \pmod{\operatorname{kpk}(6,8,10)=120}$. Jumlah terkecil positif adalah $118$ telur. Latihan: cari jumlah telur terbesar yang muat dalam keranjang berkapasitas $500$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan CRT pada logistik pengemasan barang.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 14 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $6 \times 8 \times 10 = 480$ sebagai periode padahal $\operatorname{kpk}(6,8,10)=120$.</p>

  </details>

  <details>
  <summary><h3>B. Masalah formasi barisan dan parade</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan jumlah peserta berdasarkan sisa baris dari berbagai formasi dalam kerangka Soal cerita jumlah barang bersisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memodelkan dan memeriksa setiap syarat formasi tanpa berasumsi pola seragam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memodelkan jumlah peserta berdasarkan sisa baris dari berbagai formasi.</li><li>Prasyarat: Sistem CRT dengan batas rentang jumlah peserta.</li><li>Batas penerapan: Latihan ketelitian pola sisa pada soal formasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Soal parade klasik memberi jumlah sisa saat peserta berbaris $3$-an, $5$-an, dan $7$-an (sering ditambah batas total peserta antara $A$ dan $B$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Soal parade klasik memberi jumlah sisa saat peserta berbaris $3$-an, $5$-an, dan $7$-an (sering ditambah batas total peserta antara $A$ dan $B$). Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasukan berbaris $4$-an sisa $1$, $5$-an sisa $2$, dan $7$-an sisa $3$ dengan jumlah antara $150$ dan $300$. Perhatikan selisih $a_i - m_i$: $1-4=-3$, $2-5=-3$, sedangkan $3-7=-4$; hanya modulus $4$ dan $5$ yang sama-sama kurang $3$ ($x\equiv 17\pmod{20}$). Gabung $(17,20)$ dan $(3,7)$: $17+20t\equiv 3\pmod{7} \implies 3+6t\equiv 3 \implies t=0$, maka $x\equiv 17\pmod{140}$. Di $[150,300]$: $17+140=157$ dan $17+280=297$. Latihan: pilih jika ada syarat tambahan genap.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan ketelitian pola sisa pada soal formasi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Terjebak mengira pola $a_i - m_i$ sama semua padahal persamaan ketiga berbeda ($-4$, bukan $-3$).</p>

  </details>

  <details>
  <summary><h3>C. Masalah pembagian koin dan hadiah</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan sisa pembagian harta kepada beberapa kelompok penerima berbeda dalam kerangka Soal cerita jumlah barang bersisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menemukan seluruh opsi jumlah koin yang memenuhi syarat pembagian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memodelkan sisa pembagian harta kepada beberapa kelompok penerima berbeda.</li><li>Prasyarat: CRT dengan syarat tambahan bilangan terbesar di bawah batas.</li><li>Batas penerapan: Pemodelan pembagian diskrit tanpa pecahan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variasi klasik membagi koin kepada $m_1$ anak sisa $a_1$, kepada $m_2$ anak sisa $a_2$, dan habis dibagi jika ada satu syarat lagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Variasi klasik membagi koin kepada $m_1$ anak sisa $a_1$, kepada $m_2$ anak sisa $a_2$, dan habis dibagi jika ada satu syarat lagi. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sejumlah koin dibagi rata kepada $3$ anak sisa $2$, kepada $4$ anak sisa $3$, dan kepada $5$ anak sisa $1$. Sistem $(2,3),(3,4)$ memberi $x\equiv 11\pmod{12}$; gabung $(1,5)$: $11+12t\equiv 1\pmod{5} \implies 1+2t\equiv 1 \implies t=0$, maka $x\equiv 11\pmod{60}$. Cek: $11=3(3)+2, 11=2(4)+3, 11=2(5)+1$. Latihan: cari jumlah koin terkecil di atas $200$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan pembagian diskrit tanpa pecahan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi apakah $x$ terkecil positif memenuhi batas minimum cerita.</p>

  </details>

  <details>
  <summary><h3>D. Soal jebakan dengan syarat mustahil</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi soal inventori yang datanya saling bertentangan dalam kerangka Soal cerita jumlah barang bersisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan laporan mana yang tidak konsisten dan memberi rekomendasi perbaikan minimal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengidentifikasi soal inventori yang datanya saling bertentangan.</li><li>Prasyarat: Pemeriksaan konsistensi (Bab 7A dan 7C).</li><li>Batas penerapan: Penerapan deteksi anomali berbasis CRT pada inventori.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam audit inventori nyata, kesalahan pencatatan gudang sering menghasilkan data sisa yang kontradiktif. Gunakan uji $\operatorname{fpb}$ untuk mendeteksi anomali laporan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Dalam audit inventori nyata, kesalahan pencatatan gudang sering menghasilkan data sisa yang kontradiktif. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan gudang menyebut barang dikemas isi $6$ sisa $1$, isi $9$ sisa $3$, dan isi $12$ sisa $7$. Karena $\operatorname{fpb}(6,9)=3$ tidak membagi $3-1=2$, laporan pencatatan pasti keliru! Latihan: cari satu nilai sisa yang perlu diperbaiki agar laporan konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan deteksi anomali berbasis CRT pada inventori.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap soal cerita pasti memiliki jawaban lalu membuang waktu tanpa menguji konsistensi.</p>

  </details>

  <details>
  <summary><h3>E. Soal inventori dengan batas ganda (berat dan cacah)</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan solusi CRT dengan kendala berat maksimum kemasan dalam kerangka Soal cerita jumlah barang bersisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung cacah maksimum barang CRT yang tetap berada di bawah batas berat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan solusi CRT dengan kendala berat maksimum kemasan.</li><li>Prasyarat: Pertidaksamaan batas kapasitas (Bab 10A).</li><li>Batas penerapan: Integrasi batas fisik kontinu (berat) ke batas diskrit CRT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tiap barang memiliki berat $w$ gram dan wadah maksimum $W$ gram, batas atas cacah barang adalah $B = \lfloor W / w \rfloor$, lalu gunakan CRT untuk menemukan $x_{\max} \le B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika tiap barang memiliki berat $w$ gram dan wadah maksimum $W$ gram, batas atas cacah barang adalah $B = \lfloor W / w \rfloor$, lalu gunakan CRT untuk menemukan $x_{\max} \le B$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap komponen seberat $15$ gram, beban maksimum $10$ kg ($10000$ gram), sehingga $B = \lfloor 10000/15 \rfloor = 666$. Jika cacah komponen memenuhi $x \equiv 23 \pmod{105}$, solusi maksimumnya $23 + 105\lfloor 643/105\rfloor = 23 + 630 = 653$ komponen ($9.795$ kg). Latihan: hitung jika berat tiap komponen $18$ gram.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi batas fisik kontinu (berat) ke batas diskrit CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 16. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan batas $W/w$ ke atas sehingga melampaui kapasitas berat aman.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir solusi terkecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menaksir solusi terkecil secara berurutan melalui: Menaksir orde besar hasil lewat periode M, Memakai CRT dua langkah sebagai penyaring cepat, Menaksir batas bawah dari sisa terbesar, Menguji pola khusus $x = a_i$ (solusi langsung), Strategi penghentian awal pada sistem berbatas. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Menaksir orde besar hasil lewat periode M</h3></summary>

  <p><strong>Catatan:</strong> Memahami bahwa solusi rata-rata berada di sekitar $M/2$ untuk modulus koprima dalam kerangka Menaksir solusi terkecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menaksir batas atas $M-1$ dan nilai wajar solusi sistem sebelum menghitung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memahami bahwa solusi rata-rata berada di sekitar $M/2$ untuk modulus koprima.</li><li>Prasyarat: Distribusi seragam residu di $[0, M-1]$.</li><li>Batas penerapan: Instuisi besaran numerik untuk deteksi salah reduksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pilihan sisa acak pada modulus koprima, solusi unik $r$ tersebar merata di $[0, M-1]$ dengan nilai rata-rata $\approx (M-1)/2$. Taksiran ini membantu menilai kewajaran jawaban sebelum perhitungan selesai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk pilihan sisa acak pada modulus koprima, solusi unik $r$ tersebar merata di $[0, M-1]$ dengan nilai rata-rata $\approx (M-1)/2$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk modulus $(5,7,11)$ ($M=385$), solusi terkecil wajar berkisar di ratusan kecil; bila hasil tertulis $450$, pasti lupa mereduksi modulo $385$. Latihan: tentukan rentang wajar dan nilai harapan untuk modulus $(4,9,11,13)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Instuisi besaran numerik untuk deteksi salah reduksi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 15 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira solusi terkecil selalu lebih kecil dari modulus terbesar $m_k$.</p>

  </details>

  <details>
  <summary><h3>B. Memakai CRT dua langkah sebagai penyaring cepat</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan dua modulus terbesar terlebih dahulu untuk menyempitkan kandidat dalam kerangka Menaksir solusi terkecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memprioritaskan dua modulus terbesar untuk menemukan solusi kecil dengan jumlah uji minimal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyelesaikan dua modulus terbesar terlebih dahulu untuk menyempitkan kandidat.</li><li>Prasyarat: Substitusi berantai (Bab 3D).</li><li>Batas penerapan: Heuristik pencari solusi manual tercepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan dua modulus terbesar lebih dulu membuat langkah kelipatan $m_a m_b$ langsung sangat besar sehingga hanya tersisa beberapa kandidat di bawah $M$ untuk diuji terhadap modulus ketiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Menggabungkan dua modulus terbesar lebih dulu membuat langkah kelipatan $m_a m_b$ langsung sangat besar sehingga hanya tersisa beberapa kandidat di bawah $M$ untuk diuji terhadap modulus ketiga. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(3,5,11)$ dengan sisa $(2,4,9)$, gabungkan $(5,11)$ dahulu: $9, 20, 31, 42, 53 \dots$; $9\equiv 4\pmod{5}$ langsung cocok! Maka $x \equiv 9 \pmod{55}$. Uji $9, 64, 119$ modulo $3$: $9\equiv 0, 64\equiv 1, 119\equiv 2$. Ketemu $119$ dalam tiga cek! Latihan: cari solusi $(1,3),(2,7),(5,13)$ dengan teknik dua modulus terbesar dahulu.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik pencari solusi manual tercepat.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan modulus terkecil dulu sehingga harus memeriksa puluhan kelipatan di langkah terakhir.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir batas bawah dari sisa terbesar</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan fakta $x \ge \max(a_i)$ untuk solusi non-negatif dalam kerangka Menaksir solusi terkecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menurunkan titik awal pencarian yang ketat dari sisa kanonik terbesar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan fakta $x \ge \max(a_i)$ untuk solusi non-negatif.</li><li>Prasyarat: Definisi residu kanonik $0 \le a_i < m_i$.</li><li>Batas penerapan: Penyempitan batas bawah awal pencarian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap sisa tertulis dalam bentuk standar $0 \le a_i < m_i$, maka solusi terkecil non-negatif pasti memenuhi $x \ge \max_i a_i$. Bahkan jika sisa tersebut tidak sama dengan sisa pada modulus terbesar, kita langsung menghemat titik awal pencarian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika setiap sisa tertulis dalam bentuk standar $0 \le a_i < m_i$, maka solusi terkecil non-negatif pasti memenuhi $x \ge \max_i a_i$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(4,7),(6,9),(2,11)$, nilai sisa terbesar adalah $6$ (mod $9$), sehingga kandidat terkecil pasti berbentuk $6 + 9k$ dimulai dari $k=0$. Latihan: tentukan batas bawah langsung untuk $(5,8),(11,13),(3,5)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyempitan batas bawah awal pencarian.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sisa belum tereduksi (mis. $x \equiv 20 \pmod{7}$) sebagai batas bawah tanpa mereduksinya ke $6$.</p>

  </details>

  <details>
  <summary><h3>D. Menguji pola khusus $x = a_i$ (solusi langsung)</h3></summary>

  <p><strong>Catatan:</strong> Mengecek apakah salah satu sisa $a_i$ sudah memenuhi seluruh persamaan dalam kerangka Menaksir solusi terkecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menguji kandidat instan sebelum menginvestasikan waktu pada rumus umum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengecek apakah salah satu sisa $a_i$ sudah memenuhi seluruh persamaan.</li><li>Prasyarat: Uji balik cepat.</li><li>Batas penerapan: Pemeriksaan pintas sebelum komputasi formal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terkadang solusi terkecil kebetulan sudah sama dengan salah satu $a_i$ (khususnya saat $a_k$ cukup besar dan cocok dengan modulus lain). Satu uji 5 detik sering menghemat satu halaman hitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Terkadang solusi terkecil kebetulan sudah sama dengan salah satu $a_i$ (khususnya saat $a_k$ cukup besar dan cocok dengan modulus lain). Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(2,3),(2,5),(17,20)$, langsung uji $x=17$: $17\bmod 3 = 2$, $17\bmod 5 = 2$, $17\bmod 20 = 17$ — langsung selesai tanpa Euclid! Latihan: periksa apakah ada solusi instan pada $(3,4),(1,5),(11,12)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan pintas sebelum komputasi formal.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis tabel panjang $M_i$ tanpa mengecek kandidat termudah $x = \max(a_i)$.</p>

  </details>

  <details>
  <summary><h3>E. Strategi penghentian awal pada sistem berbatas</h3></summary>

  <p><strong>Catatan:</strong> Menghentikan pencarian saat nilai minimum sudah melampaui kapasitas $B$ dalam kerangka Menaksir solusi terkecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memangkas komputasi lebih awal saat batas atas $B$ telah dilampaui oleh solusi parsial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghentikan pencarian saat nilai minimum sudah melampaui kapasitas $B$.</li><li>Prasyarat: Kombinasi $\operatorname{kpk}$ dan batas atas (Bab 10).</li><li>Batas penerapan: Pemangkasan awal ruang pencarian pada masalah optimasi terbatas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hasil gabungan parsial dua modulus saja sudah menghasilkan residu terkecil $r_{12} > B$, seluruh sistem pasti tidak memiliki solusi dalam $[0, B]$ sehingga perhitungan dapat dihentikan lebih dini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika hasil gabungan parsial dua modulus saja sudah menghasilkan residu terkecil $r_{12} > B$, seluruh sistem pasti tidak memiliki solusi dalam $[0, B]$ sehingga perhitungan dapat dihentikan lebih dini. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kita mencari solusi $\le 50$ untuk $(11,13),(6,7),(2,3)$. Gabungan $(11,13)$ dan $(6,7)$: $11, 24, 37, 50, 63$; $11\equiv 4, 24\equiv 3, 37\equiv 2, 50\equiv 1, 63\equiv 0, 76\equiv 6 \pmod{7}$. Karena $76 > 50$, langsung simpulkan TIDAK ADA solusi di $[0, 50]$! Latihan: uji batas $B=40$ untuk $(9,11),(4,5),(1,3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemangkasan awal ruang pencarian pada masalah optimasi terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 17. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung modulus ketiga padahal residu dua modulus pertama sudah melampaui batas atas $B$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel sistem dan solusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tabel sistem dan solusi secara berurutan melalui: Katalog sistem dua modulus rujukan cepat, Katalog sistem tiga modulus klasik, Tabel transformasi non-koprima ke koprima, Menyusun tabel residu siklis untuk dua parameter, Menyimpan basis radiks campuran untuk komputasi berulang. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Katalog sistem dua modulus rujukan cepat</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tabel solusi kanonik untuk pasangan modulus populer $(3,5), (4,5), (5,7)$ dalam kerangka Tabel sistem dan solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membangun dan menggunakan katalog basis $e_1, e_2$ untuk menjawab berbagai kueri instan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun tabel solusi kanonik untuk pasangan modulus populer $(3,5), (4,5), (5,7)$.</li><li>Prasyarat: Basis ortogonal dua modulus.</li><li>Batas penerapan: Pustaka basis rujukan cepat dua modulus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghafal atau menyimpan basis $e_1, e_2$ untuk pasangan modulus yang sering dipakai memungkinkan penyelesaian kueri CRT baru hanya dengan satu penjumlahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Menghafal atau menyimpan basis $e_1, e_2$ untuk pasangan modulus yang sering dipakai memungkinkan penyelesaian kueri CRT baru hanya dengan satu penjumlahan. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $(3,5)$ ($M=15$), $e_1=10, e_2=6$ ($10+6=16\equiv 1$). Maka setiap $(a_1, a_2)$ langsung dijawab $x \equiv 10 a_1 + 6 a_2 \pmod{15}$. Untuk $(5,7)$ ($M=35$), $e_1=21, e_2=15$. Latihan: hitung $e_1, e_2$ untuk $(4,7)$ dan $(5,8)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pustaka basis rujukan cepat dua modulus.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 16 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis basis tanpa mengecek $e_1 + e_2 \equiv 1 \pmod{M}$.</p>

  </details>

  <details>
  <summary><h3>B. Katalog sistem tiga modulus klasik</h3></summary>

  <p><strong>Catatan:</strong> Menyimpan basis $(3,5,7)$, $(3,5,8)$, dan $(5,7,11)$ dalam kerangka Tabel sistem dan solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memverifikasi dan mengaplikasikan ketiga basis klasik dengan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyimpan basis $(3,5,7)$, $(3,5,8)$, dan $(5,7,11)$.</li><li>Prasyarat: Identitas jumlah basis $\sum e_i \equiv 1 \pmod{M}$.</li><li>Batas penerapan: Katalog basis tiga modulus koprima yang sering muncul.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga triplet klasik ini mencakup sebagian besar soal dasar teori bilangan dan kalender mini. Basisnya: $(3,5,7) \to (70, 21, 15)$ mod $105$; $(3,5,8) \to (40, 96, 105)$ mod $120$; $(5,7,11) \to (231, 330, 210)$ mod $385$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Tiga triplet klasik ini mencakup sebagian besar soal dasar teori bilangan dan kalender mini. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek $(3,5,8)$: $40\equiv 1(3), 0(5), 0(8)$; $96\equiv 0(3), 1(5), 0(8)$; $105\equiv 0(3), 0(5), 1(8)$; jumlah $241 \equiv 1 \pmod{120}$. Latihan: gunakan katalog $(3,5,8)$ untuk $(2,3,5)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog basis tiga modulus koprima yang sering muncul.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan basis $e_i$ dari satu triplet untuk triplet lain yang berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Tabel transformasi non-koprima ke koprima</h3></summary>

  <p><strong>Catatan:</strong> Menyusun peta reduksi standar untuk $(6,10), (6,9), (12,18)$ dalam kerangka Tabel sistem dan solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun peta reduksi pasangan non-koprima lengkap dengan syarat kompatibilitasnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun peta reduksi standar untuk $(6,10), (6,9), (12,18)$.</li><li>Prasyarat: Dekomposisi faktor prima (Bab 6C).</li><li>Batas penerapan: Ringkasan syarat kompatibilitas pasangan non-koprima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan non-koprima yang sering muncul, dokumentasikan syarat kompatibilitas dan $\operatorname{kpk}$-nya agar pembaca langsung tahu hubungan sisanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Untuk pasangan non-koprima yang sering muncul, dokumentasikan syarat kompatibilitas dan $\operatorname{kpk}$-nya agar pembaca langsung tahu hubungan sisanya. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(6,10)$ kompatibel tepat bila $a_1 \equiv a_2 \pmod{2}$ dengan periode $30$; $(6,9)$ kompatibel bila $a_1 \equiv a_2 \pmod{3}$ dengan periode $18$; $(12,18)$ kompatibel bila $a_1 \equiv a_2 \pmod{6}$ dengan periode $36$. Latihan: tambahkan baris untuk $(10,15)$ dan $(8,12)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan syarat kompatibilitas pasangan non-koprima.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat pembagi $\operatorname{fpb}$ ketika merujuk tabel periode $\operatorname{kpk}$.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun tabel residu siklis untuk dua parameter</h3></summary>

  <p><strong>Catatan:</strong> Memvisualisasikan pemetaan $\mathbb{Z}/15\mathbb{Z} \to \mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z}$ sebagai kisi $3 \times 5$ dalam kerangka Tabel sistem dan solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membangun kisi $\mathbb{Z}/m_1\mathbb{Z} \times \mathbb{Z}/m_2\mathbb{Z}$ dan membaca langsung solusi sistem dari posisi sel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memvisualisasikan pemetaan $\mathbb{Z}/15\mathbb{Z} \to \mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z}$ sebagai kisi $3 \times 5$.</li><li>Prasyarat: Isomorfisma gelanggang (Bab 2E).</li><li>Batas penerapan: Visualisasi tabular isomorfisma CRT pada modulus kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menuliskan bilangan $0$ hingga $14$ pada baris ($x \bmod 3$) dan kolom ($x \bmod 5$) memperlihatkan bahwa setiap sel diisi tepat satu bilangan dan jalur diagonal $x+1$ melompat tepat satu langkah ke kanan-bawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Menuliskan bilangan $0$ hingga $14$ pada baris ($x \bmod 3$) dan kolom ($x \bmod 5$) memperlihatkan bahwa setiap sel diisi tepat satu bilangan dan jalur diagonal $x+1$ melompat tepat satu langkah ke kanan-bawah. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kisi $3\times 5$, baris $0$ berisi $(0, 6, 12, 3, 9)$, baris $1$ berisi $(10, 1, 7, 13, 4)$, baris $2$ berisi $(5, 11, 2, 8, 14)$. Latihan: lengkapi kisi $2 \times 7$ untuk $\mathbb{Z}/14\mathbb{Z}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi tabular isomorfisma CRT pada modulus kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan pasangan $(a_1, a_2)$ akibat menukar indeks baris dan kolom.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpan basis radiks campuran untuk komputasi berulang</h3></summary>

  <p><strong>Catatan:</strong> Mendokumentasikan konstanta invers $r_{ij} = m_i^{-1} \bmod m_j$ algoritma Garner dalam kerangka Tabel sistem dan solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun matriks segitiga atas $r_{ij}$ yang terverifikasi untuk empat hingga lima modulus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mendokumentasikan konstanta invers $r_{ij} = m_i^{-1} \bmod m_j$ algoritma Garner.</li><li>Prasyarat: Algoritma Garner (Bab 3E dan Bab 11D).</li><li>Batas penerapan: Pra-komputasi konstanta Garner untuk pemrosesan massal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada implementasi perangkat lunak, penyimpanan matriks segitiga atas $r_{ij} = m_i^{-1} \bmod m_j$ memungkinkan ratusan kueri Garner dijalankan tanpa pernah memanggil algoritma Euclid lagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Pada implementasi perangkat lunak, penyimpanan matriks segitiga atas $r_{ij} = m_i^{-1} \bmod m_j$ memungkinkan ratusan kueri Garner dijalankan tanpa pernah memanggil algoritma Euclid lagi. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk modulus $(3,5,7,11)$: $r_{12}=2, r_{13}=5, r_{14}=4, r_{23}=3, r_{24}=9, r_{34}=8$. Cek: $3\cdot 4=12\equiv 1(11)$, $5\cdot 9=45\equiv 1(11)$, $7\cdot 8=56\equiv 1(11)$. Latihan: hitung $r_{i5}$ untuk modulus kelima $m_5 = 13$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pra-komputasi konstanta Garner untuk pemrosesan massal.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 18. <em>Sumber:</em> <em>Resonance</em> (2015), Multivariable Chinese Remainder Theorem, 20(3), 206&ndash;216 (<a href="https://www.ias.ac.in/article/fulltext/reso/020/03/0206-0216">ias.ac.in</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar indeks $r_{ij}$ dengan $r_{ji}$ padahal $m_i^{-1} \bmod m_j$ berbeda dari $m_j^{-1} \bmod m_i$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus penentuan tanggal berulang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus penentuan tanggal berulang secara berurutan melalui: Menyelaraskan dua siklus harian atau mingguan, Menggabungkan siklus pekan (7 hari) dengan siklus pasaran atau shift, Mendeteksi jadwal bertabrakan yang tidak pernah bertemu, Menentukan tanggal berulang untuk tiga siklus pemeliharaan, Mengonversi hari ke-x menjadi tanggal kalender dengan koreksi batas, Audit akhir dan penulisan laporan kajian kasus. Seluruh notasi kapital ($M$, $M_i$, $\mathbb{Z}$) dijaga konsisten dan setiap contoh numerik telah diverifikasi secara komputasi.</p>

  <details>
  <summary><h3>A. Menyelaraskan dua siklus harian atau mingguan</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan pertemuan dua jadwal berperiode tetap dengan titik awal berbeda dalam kerangka Kajian kasus penentuan tanggal berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memodelkan sinkronisasi dua siklus periodik dan menentukan hari temu pertama serta berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memodelkan pertemuan dua jadwal berperiode tetap dengan titik awal berbeda.</li><li>Prasyarat: CRT dua modulus koprima dan non-koprima.</li><li>Batas penerapan: Pengantar penentuan tanggal berulang; rekayasa kalender historis panjang dirujuk ke Buku 34-35.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika acara A muncul pada hari ke-$a_1$ dan berulang tiap $m_1$ hari, sementara acara B muncul pada hari ke-$a_2$ dan berulang tiap $m_2$ hari, keduanya bertepatan pada hari $x$ yang memenuhi $x \equiv a_1 \pmod{m_1}$ dan $x \equiv a_2 \pmod{m_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Jika acara A muncul pada hari ke-$a_1$ dan berulang tiap $m_1$ hari, sementara acara B muncul pada hari ke-$a_2$ dan berulang tiap $m_2$ hari, keduanya bertepatan pada hari $x$ yang memenuhi $x \equiv a_1 \pmod{m_1}$ dan $x \equiv a_2 \pmod{m_2}$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jadwal perawatan mesin A setiap $7$ hari mulai hari ke-$3$, dan mesin B setiap $15$ hari mulai hari ke-$11$. CRT $(3,7),(11,15)$ menghasilkan $x \equiv 101 \pmod{105}$! Latihan: cari hari pertemuan berikutnya jika keduanya berlanjut satu siklus lagi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar penentuan tanggal berulang; rekayasa kalender historis panjang dirujuk ke Buku 34-35.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 17 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengurangkan kedua periode $|m_2 - m_1|$ tanpa memperhatikan fase awal $a_1$ dan $a_2$.</p>

  </details>

  <details>
  <summary><h3>B. Menggabungkan siklus pekan (7 hari) dengan siklus pasaran atau shift</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan CRT pada periode $7$ hari dan periode lokal $5$ hari (atau $4$/$6$ hari) dalam kerangka Kajian kasus penentuan tanggal berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu mengonversi nama hari dan indeks shift ke sistem kongruensi berpatokan waktu yang seragam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerapkan CRT pada periode $7$ hari dan periode lokal $5$ hari (atau $4$/$6$ hari).</li><li>Prasyarat: Pasangan koprima $(5, 7)$ dan $(7, 10)$.</li><li>Batas penerapan: Sinkronisasi siklus pekan dengan periode kerja pendek.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus pekan ($7$ hari) bersifat koprima dengan hampir semua siklus kerja pendek ($2, 3, 4, 5, 6, 8, 9, 10$). Karena itu kombinasi hari dan shift tertentu selalu berulang setiap $7m$ hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Siklus pekan ($7$ hari) bersifat koprima dengan hampir semua siklus kerja pendek ($2, 3, 4, 5, 6, 8, 9, 10$). Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: shift keamanan $5$-harian jatuh pada Senin (hari ke-$1$ mod $7$) saat kode shift $2$ (mod $5$): sistem $(1,7),(2,5)$ memberi $x \equiv 22 \pmod{35}$, berulang setiap $35$ hari. Latihan: gabungkan hari Rabu ($3$ mod $7$) dengan siklus perawatan $6$-harian (hari ke-$4$ mod $6$).</p>

  <h4>Batas Cakupan</h4>
  <p>Sinkronisasi siklus pekan dengan periode kerja pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memodelkan indeks hari pertama sebagai $0$ pada satu persamaan dan $1$ pada persamaan lain.</p>

  </details>

  <details>
  <summary><h3>C. Mendeteksi jadwal bertabrakan yang tidak pernah bertemu</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan kriteria kompatibilitas Ore pada siklus berfaktor persekutuan dalam kerangka Kajian kasus penentuan tanggal berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu membuktikan apakah dua jadwal periodik akan selalu bertabrakan atau selamanya aman dari benturan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memanfaatkan kriteria kompatibilitas Ore pada siklus berfaktor persekutuan.</li><li>Prasyarat: Kriteria kompatibilitas (Bab 6A).</li><li>Batas penerapan: Desain jadwal bebas benturan menggunakan ketidakcocokan CRT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua jadwal dengan periode sama-sama genap (misalnya setiap $4$ hari dan setiap $6$ hari) yang dimulai pada paritas berbeda tidak akan pernah jatuh pada hari yang sama selamanya!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Dua jadwal dengan periode sama-sama genap (misalnya setiap $4$ hari dan setiap $6$ hari) yang dimulai pada paritas berbeda tidak akan pernah jatuh pada hari yang sama selamanya!. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jadwal pencucian tangki tiap $6$ hari (mulai hari ke-$2$) dan inspeksi tiap $10$ hari (mulai hari ke-$5$). Karena $\operatorname{fpb}(6,10)=2$ tidak membagi $5-2=3$, kedua kegiatan tidak pernah bertabrakan! Latihan: periksa apakah jadwal tiap $8$ hari (mulai ke-$1$) dan tiap $12$ hari (mulai ke-$5$) pernah bertemu.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain jadwal bebas benturan menggunakan ketidakcocokan CRT.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ore, &Oslash;. (1952), <em>The General Chinese Remainder Theorem</em>, Amer. Math. Monthly 59(6), 365&ndash;370.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap dua jadwal berperiode berbeda pasti suatu saat akan bertabrakan.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan tanggal berulang untuk tiga siklus pemeliharaan</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan tiga periode koprima atau non-koprima dalam satu kalender kerja dalam kerangka Kajian kasus penentuan tanggal berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menghitung pertemuan serentak pertama dan siklus ulang tiga jadwal pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan tiga periode koprima atau non-koprima dalam satu kalender kerja.</li><li>Prasyarat: Algoritma CRT umum (Bab 6F).</li><li>Batas penerapan: Sinkronisasi jadwal tiga komponen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika tiga kegiatan pemeliharaan berperiode $m_1, m_2, m_3$ dijadwalkan dengan offset $a_1, a_2, a_3$, periksa kompatibilitas seluruh pasangan terlebih dahulu lalu temukan hari temu serentak pertama $r$ dan periode ulangnya $\operatorname{kpk}(m_1, m_2, m_3)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Ketika tiga kegiatan pemeliharaan berperiode $m_1, m_2, m_3$ dijadwalkan dengan offset $a_1, a_2, a_3$, periksa kompatibilitas seluruh pasangan terlebih dahulu lalu temukan hari temu serentak pertama $r$ dan periode ulangnya $\operatorname{kpk}(m_1, m_2, m_3)$. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemeliharaan A setiap $4$ hari (mulai hari ke-$1$), B setiap $6$ hari (mulai ke-$5$), dan C setiap $9$ hari (mulai ke-$5$). Matriks prima: $p=2$: $1(4)$ dan $1(2)$ (selaras, ambil $1\pmod{4}$); $p=3$: $2(3)$ dan $5(9)$ (selaras, ambil $5\pmod{9}$). CRT memberi $x \equiv 5 \pmod{36}$! Cek: $5\equiv 1(4), 5\equiv 5(6), 5\equiv 5(9)$. Latihan: hitung ulang jika C dimulai hari ke-$2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sinkronisasi jadwal tiga komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Conrad, K. (University of Connecticut), <em>Chinese remainder theorem</em> (<a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperpanjang rentang kalender manual sampai ratusan hari padahal CRT langsung memberi hasil $x \equiv 5 \pmod{36}$.</p>

  </details>

  <details>
  <summary><h3>E. Mengonversi hari ke-x menjadi tanggal kalender dengan koreksi batas</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan perhitungan hari sejak tanggal acuan $t_0$ dengan rentang tahun dalam kerangka Kajian kasus penentuan tanggal berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu memetakan daftar indeks $x$ kembali menjadi tanggal kalender dan menghitung frekuensi tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerapkan perhitungan hari sejak tanggal acuan $t_0$ dengan rentang tahun.</li><li>Prasyarat: Batas jumlah hari dalam satu tahun ($365$ atau $366$).</li><li>Batas penerapan: Jembatan antara keluaran indeks CRT dan kalender satu tahun; kalender astronomis panjang dirujuk ke buku lain.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah memperoleh $x = r + kM$ sejak tanggal acuan $t_0 = 0$, ubah menjadi jumlah pertemuan dalam satu tahun kalender ($0 \le x < 365$) menggunakan pencacahan interval Bab 4F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Setelah memperoleh $x = r + kM$ sejak tanggal acuan $t_0 = 0$, ubah menjadi jumlah pertemuan dalam satu tahun kalender ($0 \le x < 365$) menggunakan pencacahan interval Bab 4F. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $t_0 = 1$ Januari (hari ke-$0$) dan siklus temu $x \equiv 101 \pmod{105}$, hari temu dalam setahun adalah hari ke-$101, 206,$ dan $311$ (tiga kali dalam setahun non-kabisat). Latihan: hitung banyaknya hari temu dalam $365$ hari untuk siklus $x \equiv 5 \pmod{36}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan antara keluaran indeks CRT dan kalender satu tahun; kalender astronomis panjang dirujuk ke buku lain.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Ireland, K., &amp; Rosen, M. (1990), <em>A Classical Introduction to Modern Number Theory</em>, ed. ke-2, &sect;3.4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung off-by-one antara hari ke-$1$ sebagai indeks $0$ atau indeks $1$ saat memetakan ke tanggal.</p>

  </details>

  <details>
  <summary><h3>F. Audit akhir dan penulisan laporan kajian kasus</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ringkasan teknis rekomendasi jadwal berdasarkan hasil CRT dalam kerangka Kajian kasus penentuan tanggal berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menyusun laporan kajian kasus penjadwalan berbasis Teorema Sisa Cina yang lengkap dan dapat diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun ringkasan teknis rekomendasi jadwal berdasarkan hasil CRT.</li><li>Prasyarat: Seluruh rangkaian verifikasi Bab 1–18.</li><li>Batas penerapan: Sintesis penutup buku; tidak membahas sistem kriptografi RSA (ranah Aljabar).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kajian kasus jadwal wajib memuat: (1) tabel input $(m_i, a_i)$; (2) uji kompatibilitas $\operatorname{fpb}$; (3) metode solusi dan langkah utama; (4) verifikasi balik pada semua siklus; serta (5) tafsir hari temu dalam satu tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan relasi inti: Laporan kajian kasus jadwal wajib memuat: (1) tabel input $(m_i, a_i)$; (2) uji kompatibilitas $\operatorname{fpb}$; (3) metode solusi dan langkah utama; (4) verifikasi balik pada semua siklus; serta (5) tafsir hari temu dalam satu tahun. Setelah memperoleh nilai kandidat $x$, lakukan substitusi balik $x \bmod m_i \equiv a_i \pmod{m_i}$ untuk setiap persamaan dalam sistem dan nyatakan solusi unik modulo periode gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kajian $(3,7),(11,15)$, laporan menyimpulkan bahwa benturan pertama terjadi tepat di hari ke-$101$ setelah titik acuan dan berulang tiap $105$ hari ($3$ kali per tahun); rekomendasi praktisnya menggeser fase awal mesin A sebesar $1$ hari tidak menghilangkan benturan karena $\operatorname{fpb}(7,15)=1$, sehingga harus mengubah salah satu periode agar berbagi faktor dengan periode lain. Latihan: susun laporan serupa untuk sistem $(1,4),(5,6),(5,9)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup buku; tidak membahas sistem kriptografi RSA (ranah Aljabar).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menutup seluruh sintesis kajian kasus. <em>Sumber:</em> Weisstein, E. W., <em>Chinese Remainder Theorem</em>, Wolfram MathWorld (<a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka akhir tanpa uji balik maupun rekomendasi tindakan bagi pengambil keputusan.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Conrad, K. <em>Chinese remainder theorem</em>. Expository Notes, University of Connecticut. <a href="https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf">kconrad.math.uconn.edu</a>.</li>
  <li>Ireland, K., &amp; Rosen, M. (1990). <em>A Classical Introduction to Modern Number Theory</em> (2nd ed., &sect;3.4, pp. 34&ndash;38). Springer-Verlag.</li>
  <li>Ore, &Oslash;. (1952). The General Chinese Remainder Theorem. <em>The American Mathematical Monthly</em>, 59(6), 365&ndash;370.</li>
  <li>Weisstein, E. W. <em>Chinese Remainder Theorem</em>. Wolfram MathWorld. <a href="https://mathworld.wolfram.com/ChineseRemainderTheorem.html">mathworld.wolfram.com</a>.</li>
  <li><em>Resonance</em> (2015). Multivariable Chinese Remainder Theorem. Indian Academy of Sciences, 20(3), 206&ndash;216. <a href="https://www.ias.ac.in/article/fulltext/reso/020/03/0206-0216">ias.ac.in</a>.</li>
</ul>
