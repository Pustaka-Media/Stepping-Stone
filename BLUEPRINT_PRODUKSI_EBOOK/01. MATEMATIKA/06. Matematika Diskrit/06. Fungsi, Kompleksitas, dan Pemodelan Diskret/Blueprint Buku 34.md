<h1>Barisan dan Penjumlahan Terbatas</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> barisan dan penjumlahan terbatas — notasi sigma, deret hingga n, dan jumlah teleskop; barisan dengan limit serta deret tak hingga menjadi milik cabang Calculus Buku 29–30, rekursi menjadi milik rumpun 03, deret binomial menjadi milik Buku 07.</p>

<details>
<summary><h2>Bab 1: Gagasan barisan</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan barisan bilangan berhingga sebagai fungsi terindeks bilangan bulat beserta pola aritmetika awal.</p>
  <details>
  <summary><h3>A. Suku berurutan berpola</h3></summary>
  <p><strong>Catatan:</strong> Mengenal barisan $\{a_k\}$ sebagai daftar terurut bilangan yang mengikuti aturan atau pola tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali pola perubahan antarsuku berurutan dan memperkirakan dua suku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Notasi suku $a_1, a_2, \dots, a_n$; selisih tetap vs rasio tetap; pembedaan barisan vs himpunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan (*sequence*) adalah fungsi dari himpunan bilangan bulat (misal $\{1,2,\dots,n\}$) ke himpunan bilangan real; urutan dan pengulangan suku diperhitungkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat selisih $a_{k+1}-a_k$ atau rasio $a_{k+1}/a_k$. 2) Uji apakah polanya konstan untuk semua pasangan awal. 3) Gunakan pola itu untuk menentukan suku berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada barisan $3, 7, 11, 15, \dots$, selisih tetap $d=4$, sehingga dua suku berikutnya adalah $19$ dan $23$. <strong>Latihan:</strong> Tentukan dua suku berikutnya dari barisan $2, 6, 18, 54, \dots$ dan sebutkan polanya. <strong>Kunci:</strong> $162$ dan $486$ (pola perkalian tetap/rasio $r=3$).</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk barisan berpola hingga $n$ suku; konvergensi limit barisan dibahas di Calculus Buku 29. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh topik penjumlahan terbatas Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Menganggap barisan $(1, 2, 2, 3)$ sama dengan himpunan $\{1,2,3\}$ sehingga urutan atau pengulangan hilang.</p>
  </details>
  <details>
  <summary><h3>B. Menuliskan suku ke n</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan bentuk eksplisit $a_n$ dari suku awal dan pola selisih atau rasio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan rumus suku ke-$n$ untuk barisan aritmetika, geometri, dan pangkat sederhana.</p>
  <h4>Poin bahasan</h4><p>Indeks mulai $0$ vs mulai $1$; bentuk $a_n = a_1 + (n-1)d$ dan $a_n = a_1 r^{n-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika suku pertama adalah $a_1$, barisan aritmetika ber-beda $d$ memiliki $a_n = a_1 + (n-1)d$, sedangkan barisan geometri ber-rasio $r$ memiliki $a_n = a_1 r^{n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan indeks awal ($k=0$ atau $k=1$). 2) Tentukan beda $d$ atau rasio $r$. 3) Substitusikan ke rumus $a_n$ lalu uji ulang pada $n=1,2,3$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $5, 8, 11, 14, \dots$ ($a_1=5, d=3$) memiliki $a_n = 5 + 3(n-1) = 3n + 2$. Uji: $n=1\to 5$, $n=2\to 8$, $n=3\to 11$. <strong>Latihan:</strong> Tuliskan rumus eksplisit $a_n$ (mulai $n=1$) untuk barisan $4, 12, 36, 108, \dots$. <strong>Kunci:</strong> $a_n = 4 \cdot 3^{n-1}$. Uji: $n=1\to 4$, $n=2\to 12$, $n=3\to 36$.</p>
  <h4>Batas Cakupan</h4><p>Hanya rumus eksplisit langsung; penyelesaian relasi rekursi umum menjadi milik rumpun 03. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pola intuitif Bab 1A ke notasi sigma Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menulis $a_n = a_1 + nd$ untuk barisan mulai indeks $n=1$ (melenceng satu langkah).</p>
  </details>
  <details>
  <summary><h3>C. Contoh barisan aritmetika</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis beberapa contoh barisan aritmetika menaik, menurun, dan berindeks awal $0$ atau $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung suku ke-$n$ dan banyak suku pada barisan aritmetika dengan beda positif maupun negatif.</p>
  <h4>Poin bahasan</h4><p>Beda $d\gt 0$ (naik) vs $d\lt 0$ (turun); rumus banyak suku $n = \frac{a_n - a_1}{d} + 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada barisan aritmetika berhingga $a_1, a_2, \dots, a_n$ dengan beda $d\ne 0$, banyaknya suku adalah $n = \frac{a_n - a_1}{d} + 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Baca suku awal $a_1$, suku akhir $L$, dan beda $d$. 2) Hitung $n = \frac{L - a_1}{d} + 1$. 3) Pastikan $n$ bilangan bulat positif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $20, 17, 14, \dots, -1$ memiliki $a_1=20, L=-1, d=-3$. Banyak suku $n = \frac{-1-20}{-3} + 1 = 7 + 1 = 8$ suku. <strong>Latihan:</strong> Berapa banyak suku pada barisan bilangan ganjil $11, 13, 15, \dots, 49$? <strong>Kunci:</strong> $n = \frac{49-11}{2} + 1 = 19 + 1 = 20$ suku.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada barisan aritmetika diskrit berhingga. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar rumus jumlah aritmetika Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan $+1$ pada $\frac{L-a_1}{d}$ sehingga banyak suku kurang satu.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Menguji keakuratan rumus suku ke-$n$ dengan substitusi balik tiga titik uji ($n=1, 2, 5$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi pergeseran indeks atau salah tanda pada rumus $a_n$.</p>
  <h4>Poin bahasan</h4><p>Uji titik awal; uji titik tengah; pengecekan beda antarsuku hasil rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus $a_n$ yang sah wajib mencocokkan nilai suku awal, suku kedua, dan suku akhir dari barisan yang diberikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung nilai rumus di $n=1, 2,$ dan $n=3$. 2) Bandingkan satu per satu dengan barisan asal. 3) Cek pula nilai di suku akhir $n=N$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika untuk $2, 5, 8, 11$ diusulkan $a_n = 3n+2$, uji $n=1$ menghasilkan $5 \ne 2$; koreksi menjadi $a_n = 3n-1$. <strong>Latihan:</strong> Uji apakah $a_n = 10 - 2n$ cocok untuk barisan $8, 6, 4, 2$ ($n=1,2,3,4$). <strong>Kunci:</strong> $n=1\to 8$, $n=2\to 6$, $n=3\to 4$, $n=4\to 2$. Cocok seluruhnya.</p>
  <h4>Batas Cakupan</h4><p>Validasi substitusi balik dasar. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Membangun kebiasaan audit sebelum menjumlahkan suku di Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji $n=2$ atau salah satu suku saja tanpa memeriksa suku awal $n=1$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menjumlah suku</h3></summary>
  <p><strong>Catatan:</strong> Latihan awal menjumlahkan langsung suku-suku berhingga dari sebuah barisan pendek ($4$–$6$ suku).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung jumlah suku barisan secara manual sebagai pembanding rumus tertutup.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan langsung $a_1+\dots+a_n$; pengelompokan pasangan mudah dijumlah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah parsial ke-$n$ dari barisan $(a_k)$ adalah $S_n = a_1 + a_2 + \dots + a_n$, yang untuk $n$ kecil dapat dihitung langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis seluruh suku dari indeks awal sampai akhir. 2) Kelompokkan pasangan angka yang membentuk kelipatan $10$ bila ada. 3) Jumlahkan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $a_k = 2k+1$ ($k=1..5$): suku-sukunya $3,5,7,9,11$. Jumlah $=(3+7)+(5+9)+11 = 10+14+11 = 35$. <strong>Latihan:</strong> Hitung langsung jumlah $5$ suku pertama dari barisan $a_k = k^2$ ($k=1,2,3,4,5$). <strong>Kunci:</strong> $1 + 4 + 9 + 16 + 25 = 55$.</p>
  <h4>Batas Cakupan</h4><p>Pemanasan komputasi manual sebelum rumus ringkas Bab 3–6. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan barisan ke notasi sigma Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan salah satu suku tengah saat menjumlahkan secara manual.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batas awal dan akhir indeks penjumlahan sesuai tepat dengan jumlah suku yang diminta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung banyak suku yang dijumlahkan pada rentang $[m, n]$ inklusif.</p>
  <h4>Poin bahasan</h4><p>Rumus banyak suku $n - m + 1$; kasus $m=0$ ($n+1$ suku) vs $m=1$ ($n$ suku).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya bilangan bulat dari $m$ hingga $n$ inklusif ($m \le n$) adalah $n - m + 1$; bila $m \gt n$, penjumlahannya disebut kosong dan bernilai $0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat batas bawah $m$ dan batas atas $n$. 2) Hitung $n - m + 1$. 3) Cocokkan dengan hitungan jari/daftar untuk kasus kecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jumlah dari $k=3$ sampai $k=7$ memuat $7-3+1 = 5$ suku ($k=3,4,5,6,7$), bukan $7-3=4$ suku. <strong>Latihan:</strong> Berapa banyak suku yang dijumlahkan dari indeks $k=0$ sampai $k=12$? <strong>Kunci:</strong> $12 - 0 + 1 = 13$ suku.</p>
  <h4>Batas Cakupan</h4><p>Aturan pencacahan indeks diskrit. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mencegah kesalahan *off-by-one* di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $n - m$ tanpa menambahkan $1$ (kesalahan *off-by-one*).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Notasi sigma</h2></summary>
<p><strong>Catatan:</strong> Membiasakan penulisan, pembacaan, dan pemekaran notasi sigma $\sum_{k=m}^{n} a_k$ untuk penjumlahan berhingga.</p>
  <details>
  <summary><h3>A. Menuliskan penjumlahan ringkas</h3></summary>
  <p><strong>Catatan:</strong> Mengubah penjumlahan eksplisit panjang menjadi notasi sigma $\sum_{k=m}^{n} a_k$ yang padat dan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan pola penjumlahan berhingga dalam notasi sigma baku.</p>
  <h4>Poin bahasan</h4><p>Indeks boneka (*dummy index*) $k, i, j$; ekspresi suku umum $a_k$; batas bawah $m$ dan batas atas $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi $\sum_{k=m}^{n} a_k = a_m + a_{m+1} + \dots + a_n$ menyatakan penjumlahan suku $a_k$ saat indeks $k$ berjalan bulat dari $m$ hingga $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi pola suku ke-$k$. 2) Tetapkan batas awal $m$ dan akhir $n$. 3) Tulis $\sum_{k=m}^{n} a_k$ lalu uji suku pertama dan terakhirnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Penjumlahan $2+4+6+8+10$ dapat ditulis ringkas sebagai $\sum_{k=1}^{5} 2k$. <strong>Latihan:</strong> Tuliskan penjumlahan $1 + 4 + 9 + 16 + 25 + 36$ dalam notasi sigma mulai $k=1$. <strong>Kunci:</strong> $\sum_{k=1}^{6} k^2$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penulisan sigma berhingga; deret $\sum_{k=1}^{\infty}$ dibahas di Calculus Buku 30. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menyediakan bahasa simbolik bagi seluruh sisa Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Memakai huruf yang sama untuk indeks sigma $k$ sekaligus batas atas $k$ (benturan variabel).</p>
  </details>
  <details>
  <summary><h3>B. Batas bawah dan atas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran batas bawah $m$, batas atas $n$, serta sifat penjumlahan kosong ($m\gt n$) dan suku tunggal ($m=n$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengevaluasi $\sum_{k=m}^{n} a_k$ termasuk pada kasus batas khusus.</p>
  <h4>Poin bahasan</h4><p>Kasus $m=n$ ($\sum_{k=m}^{m} a_k = a_m$); kasus kosong $m\gt n$ (nilai $=0$); penulisan rentang $m\le k\le n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $m=n$, maka $\sum_{k=m}^{m} a_k = a_m$. Jika $m\gt n$, maka himpunan indeks kosong sehingga $\sum_{k=m}^{n} a_k = 0$ (identitas penjumlahan).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan $m$ dan $n$. 2) Bila $m\gt n$, langsung jawab $0$. 3) Bila $m=n$, evaluasi satu suku $a_m$. 4) Bila $m\lt n$, ada $n-m+1$ suku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=4}^{4} k^2 = 16$, sedangkan $\sum_{k=5}^{3} k^2 = 0$ karena batas bawah melebihi batas atas. <strong>Latihan:</strong> Hitung nilai dari $\sum_{k=2}^{2} (3k+1)$ dan $\sum_{k=6}^{4} (2k)$. <strong>Kunci:</strong> $\sum_{k=2}^{2} (3k+1) = 7$ dan $\sum_{k=6}^{4} (2k) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Aturan baku batas indeks penjumlahan terbatas (Graham–Knuth–Patashnik §2.1). <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pergeseran indeks di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira penjumlahan dengan $m\gt n$ berjalan mundur dari $m$ turun ke $n$.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengekspan dan mengevaluasi beberapa notasi sigma kecil dengan ekspresi linear, kuadrat, maupun tanda bergantian $(-1)^k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguraikan notasi sigma menjadi penjumlahan biasa dan menghitung hasilnya secara tepat.</p>
  <h4>Poin bahasan</h4><p>Penguraian $\sum (2k-1)$; faktor tanda $(-1)^k$; konstanta $\sum_{k=1}^n c = nc$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk konstanta $c$ yang tidak bergantung pada $k$, berlaku $\sum_{k=m}^{n} c = c(n - m + 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusikan $k=m, m+1, \dots, n$ satu per satu ke ekspresi suku. 2) Perhatikan tanda $(-1)^k$ ($+1$ untuk $k$ genap, $-1$ untuk $k$ ganjil). 3) Jumlahkan seluruh suku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{4} (-1)^k k = (-1) + 2 + (-3) + 4 = 2$. <strong>Latihan:</strong> Evaluasi $\sum_{k=0}^{3} 2^k$ dan $\sum_{k=2}^{5} 4$. <strong>Kunci:</strong> $\sum_{k=0}^{3} 2^k = 1+2+4+8 = 15$; $\sum_{k=2}^{5} 4 = 4(5-2+1) = 16$.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi langsung untuk $n$ kecil. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Latihan praktis membaca sigma sebelum rumus cepat Bab 3–6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\sum_{k=1}^{n} c = c$ alih-alih $cn$.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesetaraan antara ekspresi sigma dan bentuk uraian eksplisit melalui suku pertama, terakhir, dan banyak suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi salah konversi dari uraian ke sigma atau sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Cek suku awal $k=m$; cek suku akhir $k=n$; cek jumlah suku $=n-m+1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua penulisan sigma atau satu sigma dan uraiannya setara bila suku pertama, suku kedua, suku terakhir, dan pola selisih/rasionya identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusikan $k=m$ (harus sama suku pertama). 2) Substitusikan $k=n$ (harus sama suku terakhir). 3) Hitung $n-m+1$ (harus sama banyak suku).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $3+6+9+12$, usulan $\sum_{k=1}^{4} 3k$ cocok di $k=1$ ($3$), $k=4$ ($12$), dan banyak suku ($4$). <strong>Latihan:</strong> Apakah $\sum_{k=0}^{4} (2k+1)$ menghasilkan deret $1+3+5+7$? Jika tidak, perbaiki batas atasnya. <strong>Kunci:</strong> Tidak; $k=0..4$ menghasilkan $5$ suku ($1+3+5+7+9$). Perbaikannya adalah $\sum_{k=0}^{3} (2k+1)$.</p>
  <h4>Batas Cakupan</h4><p>Audit cepat notasi sigma. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah batas sebelum dipakai di Bab 3–18.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa indeks mulai $0$ memiliki batas atas $n-1$ untuk $n$ suku.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit rentang batas bawah-atas terhadap jumlah suku termasuk bila ekspresi menggunakan $k-1$ atau $k+1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjaga kesesuaian batas indeks ketika ekspresi di dalam sigma bergeser.</p>
  <h4>Poin bahasan</h4><p>Substitusi ujung $m$ dan $n$ ke argumen fungsi; pemeriksaan tidak adanya pembagian dengan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\sum_{k=m}^{n} \frac{1}{f(k)}$, harus dipastikan $f(k)\ne 0$ untuk seluruh bilangan bulat $k$ di rentang $m \le k \le n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa domain penyebut/ekspresi pada rentang $[m,n]$. 2) Hitung nilai terkecil dan terbesar argumen. 3) Verifikasi jumlah suku $=n-m+1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{5} \frac{1}{k(k+1)}$ sah karena penyebut $\ge 2$ untuk semua $k\in[1,5]$; namun mulai $k=0$ ilegal karena $0(1)=0$. <strong>Latihan:</strong> Mengapa penulisan $\sum_{k=1}^{4} \frac{1}{k-2}$ tidak terdefinisi sebagai penjumlahan bilangan real? <strong>Kunci:</strong> Karena pada $k=2$ (berada dalam rentang $[1,4]$), penyebut $k-2=0$ menyebabkan pembagian dengan nol.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan domain indeks sigma. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka penjumlahan aritmetika Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek penyebut di $k=m$ dan $k=n$ sehingga titik nol di tengah rentang terlewat.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Penjumlahan aritmetika</h2></summary>
<p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus jumlah deret aritmetika berhingga $S_n = \frac{n}{2}(a_1 + a_n)$ beserta kasus khusus $\sum_{k=1}^{n} k$.</p>
  <details>
  <summary><h3>A. Rumus rata-rata kali banyak suku</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jumlah aritmetika melalui metode pasangan Gauss: memasangkan suku awal dengan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan asal dan menggunakan rumus $S_n = \frac{n(a_1+a_n)}{2}$ serta $\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$.</p>
  <h4>Poin bahasan</h4><p>Pasangan $a_k + a_{n+1-k} = a_1 + a_n$; rata-rata suku $\frac{a_1+a_n}{2}$; bentuk ekivalen $\frac{n}{2}[2a_1+(n-1)d]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk deret aritmetika $a_1, a_2, \dots, a_n$ dengan beda $d$, jumlahnya adalah $S_n = \frac{n(a_1 + a_n)}{2} = \frac{n}{2}\bigl(2a_1 + (n-1)d\bigr)$. Khusus untuk $a_k=k$ ($k=1..n$): $\sum_{k=1}^{n} k = \frac{n(n+1)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan banyak suku $n$, suku awal $a_1$, dan suku akhir $a_n$ (atau beda $d$). 2) Hitung rata-rata $\frac{a_1+a_n}{2}$. 3) Kalikan dengan $n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menjumlah $1+2+\dots+100$: $n=100, a_1=1, a_n=100$, sehingga $S_{100} = \frac{100(1+100)}{2} = 50 \times 101 = 5.050$. <strong>Latihan:</strong> Hitung jumlah $10$ suku pertama barisan aritmetika $5, 9, 13, \dots$ menggunakan rumus rata-rata kali banyak suku. <strong>Kunci:</strong> $a_1=5, d=4, n=10 \Rightarrow a_{10} = 5 + 9(4) = 41$. Maka $S_{10} = \frac{10(5+41)}{2} = 5 \times 46 = 230$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh barisan aritmetika berhingga (beda positif, negatif, maupun nol). <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 1C dan Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $\frac{n(n+1)}{2}$ untuk deret aritmetika yang bukan dimulai dari $1$ atau memiliki beda $d\ne 1$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus jumlah aritmetika pada kasus deret bilangan ganjil, genap, dan rentang indeks mulai $m\gt 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung jumlah aritmetika yang tidak dimulai dari $k=1$ secara tepat.</p>
  <h4>Poin bahasan</h4><p>Deret ganjil $\sum_{k=1}^n (2k-1) = n^2$; deret genap $\sum_{k=1}^n 2k = n(n+1)$; rentang $[m,n]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menjumlahkan $k$ dari $m$ sampai $n$ ($m\le n$): $\sum_{k=m}^{n} k = \frac{(n-m+1)(m+n)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung banyak suku $N = n - m + 1$. 2) Hitung jumlah ujung $m + n$. 3) Kalikan lalu bagi $2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jumlah $15 + 16 + \dots + 30$: banyak suku $=30-15+1=16$. Nilai $=\frac{16(15+30)}{2} = 8 \times 45 = 360$. <strong>Latihan:</strong> Hitung jumlah bilangan ganjil pertama sebanyak $12$ suku ($1 + 3 + 5 + \dots + 23$). <strong>Kunci:</strong> $n=12, a_1=1, a_{12}=23 \Rightarrow S_{12} = \frac{12(1+23)}{2} = 12^2 = 144$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk deret aritmetika bilangan bulat/real berhingga. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 3A ke berbagai pola aritmetika klasik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\sum_{k=15}^{30} k$ sebagai $\frac{30(31)}{2} - \frac{15(16)}{2}$ (ikut membuang $k=15$ padahal seharusnya dikurangi $k=1..14$).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Uji kewajaran hasil jumlah aritmetika memakai metode selisih parsial dan taksiran rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi salah hitung $n$ atau salah tanda melalui pemeriksaan kisaran nilai.</p>
  <h4>Poin bahasan</h4><p>Uji pada $n=1,2,3$; uji $n\cdot a_{\min} \le S_n \le n\cdot a_{\max}$; uji dua cara berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hasil jumlah aritmetika $S_n$ dengan beda $d\gt 0$ wajib memenuhi $n a_1 \lt S_n \lt n a_n$ untuk $n\ge 2$ dan cocok bila dihitung ulang sebagai $S_n = \sum_{k=1}^n a_k - \sum_{k=1}^{m-1} a_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uji rumus pada $n=1$ dan $n=2$. 2) Periksa apakah $S_n$ berada tepat di antara $n\cdot a_1$ dan $n\cdot a_n$. 3) Cocokkan lewat penjumlahan langsung bila $n$ kecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $15+\dots+30$ ($16$ suku): batas bawah $16\times 15=240$, batas atas $16\times 30=480$. Hasil $360$ berada tepat di tengah keduanya. <strong>Latihan:</strong> Seorang siswa mendapat hasil $2+4+6+8+10+12 = 48$. Gunakan uji batas rata-rata untuk membuktikan hasilnya keliru. <strong>Kunci:</strong> Nilai rata-rata $=(2+12)/2 = 7$, banyak suku $=6$. Maka $S_6 = 6\times 7 = 42 \ne 48$ (kelebihan $6$).</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan numerik cepat tanpa bukti induksi formal. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Membangun kebiasaan audit sebelum simpulan Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil negatif untuk jumlah deret yang seluruh sukunya positif.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus utama jumlah aritmetika beserta kondisi pemakaian dan ekuivalensi bentuknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih bentuk $\frac{n(a_1+a_n)}{2}$ atau $\frac{n}{2}[2a_1+(n-1)d]$ sesuai data soal.</p>
  <h4>Poin bahasan</h4><p>Pilih $\frac{n(a_1+a_n)}{2}$ bila suku akhir diketahui; pilih $\frac{n}{2}[2a_1+(n-1)d]$ bila $d$ diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua bentuk jumlah aritmetika bernilai identik karena $a_n = a_1 + (n-1)d$ selalu berlaku pada deret aritmetika.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi variabel yang tersedia ($a_1, a_n, d, n$). 2) Cari variabel yang kurang bila perlu. 3) Gunakan bentuk terpendek yang paling sedikit langkah hitungnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Bila soal menyebut $a_1=3, a_{20}=60$, langsung pakai $\frac{20(3+60)}{2}=630$ tanpa perlu menghitung $d$. <strong>Latihan:</strong> Bila soal hanya memberi $a_1=4, d=5, n=8$, manakah bentuk rumus yang paling langsung dipakai dan berapa hasilnya? <strong>Kunci:</strong> $S_8 = \frac{8}{2}[2(4)+7(5)] = 4(8+35) = 4\times 43 = 172$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan pemilihan bentuk rumus aritmetika. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3A–C dengan pencatatan Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $(n)$ alih-alih $(n-1)$ di dalam $2a_1 + (n-1)d$.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengarsipkan hasil perhitungan jumlah aritmetika lengkap dengan parameter $(a_1, a_n, d, n)$ dan cek rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menulis dokumentasi ringkas perhitungan deret aritmetika yang mudah ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Format catatan: ekspresi sigma, nilai $a_1, a_n, n$, rumus dipakai, hasil akhir, dan uji batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan perhitungan jumlah aritmetika yang rapi mencantumkan batas indeks $[m,n]$, banyak suku $N$, nilai ujung, serta satu baris verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis sigma asal. 2) Catat $a_1, a_n,$ dan $n$. 3) Tulis langkah substitusi dan hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Arsip contoh: '$\sum_{k=1}^{100} k$: $a_1=1, a_{100}=100, n=100$. $S=100(101)/2=5.050$ (rata-rata $50{,}5 \times 100$).' <strong>Latihan:</strong> Susun catatan ringkas satu baris untuk jumlah $10 + 12 + 14 + \dots + 28$. <strong>Kunci:</strong> '$\sum_{k=5}^{14} 2k$: $a_1=10, a_{10}=28, n=10$. $S=10(38)/2=190$ (rata-rata $19 \times 10$).'</p>
  <h4>Batas Cakupan</h4><p>Standarisasi catatan hasil hitung. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka penjumlahan geometri terbatas Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya angka akhir tanpa mencantumkan banyak suku $n$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penjumlahan geometri terbatas</h2></summary>
<p><strong>Catatan:</strong> Menurunkan dan menerapkan rumus jumlah deret geometri berhingga untuk rasio $r\ne 1$ dan kasus khusus $r=1$.</p>
  <details>
  <summary><h3>A. Rumus dengan rasio</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $S = \sum_{k=0}^{n} ar^k = \frac{a(r^{n+1}-1)}{r-1}$ ($r\ne 1$) melalui teknik perkalian $rS - S$ (perturbasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan dan memakai rumus jumlah geometri terbatas untuk $r\ne 1$ maupun $r=1$.</p>
  <h4>Poin bahasan</h4><p>Teknik perturbasi $S - rS = a - ar^{n+1}$; syarat $r\ne 1$; kasus $r=1$ ($S=(n+1)a$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan real $a$ dan rasio $r\ne 0$: $\sum_{k=0}^{n} ar^k = \frac{a(r^{n+1}-1)}{r-1} = \frac{a(1-r^{n+1})}{1-r}$ jika $r\ne 1$, dan $(n+1)a$ jika $r=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah $r=1$ atau $r\ne 1$. 2) Tentukan suku awal $a$ (suku pada indeks bawah) dan **banyak suku** $N$. 3) Gunakan $S = a\frac{r^N - 1}{r - 1}$ (atau $a\frac{1-r^N}{1-r}$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $1 + 2 + 4 + 8 + 16$ ($a=1, r=2, N=5$): $S = 1\cdot\frac{2^5-1}{2-1} = 31$. <strong>Latihan:</strong> Hitung jumlah $6$ suku pertama deret geometri $3 + 6 + 12 + \dots$ ($a=3, r=2, N=6$). <strong>Kunci:</strong> $S = 3\cdot\frac{2^6-1}{2-1} = 3(64-1) = 3\times 63 = 189$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk deret geometri berhingga; syarat $|r|\lt 1$ untuk deret tak hingga menjadi milik Calculus Buku 30. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan metode perturbasi dari Concrete Mathematics §2.2.</p>
  <h4>Kesalahan umum</h4><p>Memakai pangkat $r^n$ alih-alih $r^{n+1}$ (banyak suku $N$) saat indeks berjalan $k=0..n$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus geometri terbatas pada rasio pecahan ($r=\frac{1}{2}$), rasio negatif ($r=-2$), dan batas awal $m\gt 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung jumlah geometri berhingga untuk berbagai jenis rasio dan indeks mulai.</p>
  <h4>Poin bahasan</h4><p>Rasio $0\lt r\lt 1$ (pakai $\frac{1-r^N}{1-r}$); rasio negatif $r\lt 0$; suku awal $a\cdot r^m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika indeks berjalan dari $m$ hingga $n$ ($N = n - m + 1$ suku), maka suku pertamanya adalah $a r^m$, sehingga $\sum_{k=m}^{n} a r^k = a r^m \frac{r^{N}-1}{r-1}$ untuk $r\ne 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung suku pertama aktual $A_1 = a r^m$. 2) Hitung banyak suku $N = n - m + 1$. 3) Substitusikan $A_1, r, N$ ke rumus (pilih bentuk $1-r^N$ bila $|r|\lt 1$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=0}^{4} \left(\frac{1}{2}\right)^k = \frac{1 - (1/2)^5}{1 - 1/2} = \frac{31/32}{1/2} = \frac{31}{16}$. <strong>Latihan:</strong> Hitung nilai $\sum_{k=1}^{4} (-2)^k$. <strong>Kunci:</strong> Suku awal $A_1 = -2$, $r=-2$, $N=4$. $S = (-2)\frac{(-2)^4 - 1}{-2 - 1} = (-2)\frac{15}{-3} = 10$. Cek: $-2+4-8+16=10$.</p>
  <h4>Batas Cakupan</h4><p>Deret geometri terbatas real dengan $r\ne 0$. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4A dengan rasio pecahan dan negatif.</p>
  <h4>Kesalahan umum</h4><p>Mengira $(-2)^4 = -16$ saat mensubstitusikan rasio negatif ke $r^N$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil rumus geometri lewat ekspansi langsung (untuk $N$ kecil) dan uji kasus batas $r=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi salah pangkat atau salah tanda pada perhitungan deret geometri.</p>
  <h4>Poin bahasan</h4><p>Uji langsung $S_N$ kecil; cek apakah tanda hasil masuk akal; cek kasus $r=1$ tidak dibagi nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $r\gt 0$ dan $a\gt 0$, setiap suku positif sehingga $S_N \gt a r^{N-1}$ untuk $N\ge 2$ dan $S_N \gt N a$ bila $r\gt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan $S$ dengan suku terbesar dalam deret. 2) Untuk $N\le 5$, jumlahkan langsung sebagai cek silang. 3) Cek aturan tanda jika $r\lt 0$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $\sum_{k=0}^{4} 2^k = 31$, suku terbesarnya $16$ dan jumlah tepat di bawah dua kali suku terbesar ($2\times 16 - 1 = 31$). <strong>Latihan:</strong> Siswa menghitung $\sum_{k=0}^{3} 3^k = 3^3 - 1 = 26$. Temukan dua kesalahannya. <strong>Kunci:</strong> (1) Lupa membagi dengan $r-1 = 2$, dan (2) memakai pangkat $n=3$ bukan $N=4$ suku. Nilai benar: $\frac{3^4-1}{3-1} = \frac{80}{2} = 40$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi numerik cepat deret geometri berhingga. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4B dengan simpulan Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $r-1$ karena terbiasa dengan contoh $r=2$ di mana $r-1=1$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus geometri terbatas termasuk catatan penting mengapa $r=1$ harus dipisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih kasus $r=1$ vs $r\ne 1$ dan menghindari pembagian dengan nol.</p>
  <h4>Poin bahasan</h4><p>Cabang $r=1$: $S=Na$; cabang $r\ne 1$: $S=A_1\frac{r^N-1}{r-1}$; analogi dengan $S = A_1\frac{1-r^N}{1-r}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus $\frac{r^N-1}{r-1}$ hanya berlaku untuk $r\ne 1$; pada $r=1$ penyebut menjadi $0$ sehingga wajib dipakai rumus konstan $S = N \cdot A_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Selalu cek nilai $r$ sebelum memakai rumus pecahan. 2) Untuk $r\gt 1$ gunakan $\frac{r^N-1}{r-1}$; untuk $r\lt 1$ gunakan $\frac{1-r^N}{1-r}$ agar pembilang dan penyebut positif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=0}^{5} 7\cdot 1^k$: karena $r=1$, hasilnya $6\times 7 = 42$ (bukan $0/0$). <strong>Latihan:</strong> Bentuk pecahan mana yang lebih nyaman dipakai tanpa bilangan negatif saat menghitung $\sum_{k=0}^{3} \left(\frac{1}{3}\right)^k$, dan berapa nilainya? <strong>Kunci:</strong> Gunakan $\frac{1-r^N}{1-r}$: $\frac{1 - 1/81}{1 - 1/3} = \frac{80/81}{2/3} = \frac{40}{27}$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan pemakaian rumus geometri terbatas. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3D (aritmetika) sebelum latihan Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $r=1$ ke rumus pecahan dan menulis hasil $0$ alih-alih $Na$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menjumlah suku</h3></summary>
  <p><strong>Catatan:</strong> Latihan terpadu membandingkan deret aritmetika dan geometri serta memilih rumus yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan barisan aritmetika dari geometri dan menghitung jumlah berhingganya.</p>
  <h4>Poin bahasan</h4><p>Identifikasi beda konstan vs rasio konstan; evaluasi $N$ suku; verifikasi suku awal dan akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebelum menerapkan rumus jumlah, pastikan terlebih dahulu apakah rasio $a_{k+1}/a_k$ konstan (geometri) atau selisih $a_{k+1}-a_k$ konstan (aritmetika).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $a_2-a_1$ vs $a_3-a_2$ dan $a_2/a_1$ vs $a_3/a_2$. 2) Pilih rumus jumlah yang cocok. 3) Hitung $S$ dan periksa dengan jumlah langsung bila $N\le 5$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Barisan $2, 6, 18, 54$ ($r=3$, geometri): $S_4 = 2\frac{3^4-1}{3-1} = 80$. Barisan $2, 6, 10, 14$ ($d=4$, aritmetika): $S_4 = \frac{4(2+14)}{2} = 32$. <strong>Latihan:</strong> Tentukan jenis barisan $5, 10, 20, 40, 80$ lalu hitung jumlahnya. <strong>Kunci:</strong> Geometri ($A_1=5, r=2, N=5$). $S_5 = 5\frac{2^5-1}{2-1} = 5\times 31 = 155$.</p>
  <h4>Batas Cakupan</h4><p>Latihan pembeda aritmetika vs geometri. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 3–4 sebelum audit batas Bab 4F.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus rata-rata $\frac{N(A_1+A_N)}{2}$ pada barisan geometri.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit nilai $N = n - m + 1$ pada penjumlahan geometri berindeks mulai $0$, $1$, atau $m\gt 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan eksponen $N$ di dalam $r^N$ selalu sama dengan banyak suku aktual.</p>
  <h4>Poin bahasan</h4><p>Indeks $0..n \Rightarrow N=n+1$; indeks $1..n \Rightarrow N=n$; indeks $m..n \Rightarrow N=n-m+1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus $S = A_1 \frac{r^N-1}{r-1}$ selalu memakai $N = n - m + 1$ sebagai pangkat dari $r$, terlepas dari nilai indeks awal $m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $N = n - m + 1$. 2) Hitung suku awal $A_1 = a r^m$. 3) Substitusikan $A_1$ dan $N$ secara akurat.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=2}^{5} 2^k$: $A_1=2^2=4$, $N=5-2+1=4$. Hasil $= 4\frac{2^4-1}{2-1}=4\times 15=60$. Cek: $4+8+16+32=60$. <strong>Latihan:</strong> Hitung $\sum_{k=3}^{6} 2^k$ dengan menuliskan $A_1$ dan $N$ terlebih dahulu. <strong>Kunci:</strong> $A_1=2^3=8$, $N=6-3+1=4$. $S = 8(2^4-1) = 8\times 15 = 120$. Cek: $8+16+32+64=120$.</p>
  <h4>Batas Cakupan</h4><p>Audit indeks khusus deret geometri terbatas. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka penjumlahan kuadrat Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $A_1=2$ alih-alih $2^3=8$ pada $\sum_{k=3}^{6} 2^k$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Penjumlahan kuadrat</h2></summary>
<p><strong>Catatan:</strong> Menyajikan dan menerapkan rumus tertutup jumlah kuadrat bilangan bulat pertama $\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$.</p>
  <details>
  <summary><h3>A. Rumus jumlah kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus tertutup $\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$ dan keterkaitannya dengan $\sum_{k=1}^n k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan dan menggunakan rumus jumlah kuadrat untuk sembarang $n\ge 1$.</p>
  <h4>Poin bahasan</h4><p>Identitas $(k+1)^3 - k^3 = 3k^2 + 3k + 1$; bentuk faktor $\frac{n(n+1)(2n+1)}{6}$; bentuk $\frac{2n+1}{3}\sum k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat $n\ge 0$: $\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$. (Untuk $n=0$, jumlah kosong $=0$ sesuai rumus.)</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan indeks berjalan dari $k=1$ (atau $k=0$ karena $0^2=0$) sampai $n$. 2) Substitusikan $n$ ke $\frac{n(n+1)(2n+1)}{6}$. 3) Sederhanakan faktor $2$ dan $3$ sebelum mengalikan agar hitungan ringan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=6$: $\frac{6\cdot 7\cdot 13}{6} = 7\cdot 13 = 91$. Cek langsung: $1+4+9+16+25+36 = 91$. <strong>Latihan:</strong> Hitung $\sum_{k=1}^{8} k^2$ menggunakan penyederhanaan faktor terlebih dahulu. <strong>Kunci:</strong> $\frac{8\cdot 9\cdot 17}{6} = \frac{72}{6}\cdot 17 = 12\cdot 17 = 204$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi rumus tertutup; pembuktian induksi matematis formal menjadi milik cabang Logika Matematika. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan $\sum k$ (Bab 3) menuju $\sum k^3$ (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penyebut rumus jumlah kuadrat adalah $6$ (tertukar dengan $2$ atau $4$).</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus jumlah kuadrat pada rentang $[m, n]$ ($m\gt 1$) serta kombinasi dengan bilangan genap $(2k)^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung jumlah kuadrat terpotong maupun kuadrat bilangan genap dengan teknik selisih dan faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Selisih $\sum_{k=1}^{n} k^2 - \sum_{k=1}^{m-1} k^2$; faktor $\sum (2k)^2 = 4\sum k^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m\ge 2$: $\sum_{k=m}^{n} k^2 = \sum_{k=1}^{n} k^2 - \sum_{k=1}^{m-1} k^2$. Selain itu $\sum_{k=1}^{n} (ck)^2 = c^2 \sum_{k=1}^{n} k^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pecah rentang $[m,n]$ menjadi $[1,n]$ dikurangi $[1,m-1]$. 2) Tarik faktor kuadrat $c^2$ keluar bila ada $(ck)^2$. 3) Evaluasi masing-masing bagian.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jumlah $5^2+6^2+7^2+8^2$: $\sum_{k=1}^8 k^2 - \sum_{k=1}^4 k^2 = 204 - \frac{4\cdot 5\cdot 9}{6} = 204 - 30 = 174$. <strong>Latihan:</strong> Hitung $\sum_{k=1}^{5} (2k)^2$ dengan menarik konstanta keluar terlebih dahulu. <strong>Kunci:</strong> $4\sum_{k=1}^5 k^2 = 4 \cdot \frac{5\cdot 6\cdot 11}{6} = 4 \cdot 55 = 220$. Cek: $4+16+36+64+100=220$.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi aljabar dasar pada rentang terpotong dan kelipatan skalar. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sifat linearitas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menarik konstanta $2$ (bukan $2^2=4$) keluar dari $\sum (2k)^2$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi nilai jumlah kuadrat memakai batas bawah/atas sederhana serta hubungan rasio $\frac{2n+1}{3}\sum k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan hasil $\sum k^2$ selalu bilangan bulat positif dan proporsional terhadap $\sum k$.</p>
  <h4>Poin bahasan</h4><p>Uji $\sum k^2 = \frac{2n+1}{3}\cdot\frac{n(n+1)}{2}$; uji keterbagian $6 \mid n(n+1)(2n+1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $n\ge 1$, hasil $\frac{n(n+1)(2n+1)}{6}$ wajib berupa bilangan bulat (karena salah satu dari $n, n+1, 2n+1$ habis dibagi $3$ dan salah satu dari $n, n+1$ genap).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan hasil pembagian dengan $6$ tanpa sisa. 2) Cek nilai untuk $n=1$ ($1$) dan $n=2$ ($5$). 3) Bandingkan dengan $\frac{2n+1}{3}\sum k$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=5$: $\sum k = 15$, maka $\sum k^2 = \frac{2(5)+1}{3}\cdot 15 = \frac{11}{3}\cdot 15 = 55$. <strong>Latihan:</strong> Mengapa hasil $\sum_{k=1}^{7} k^2 = 140{,}5$ pasti salah tanpa perlu menghitung ulang? <strong>Kunci:</strong> Karena jumlah kuadrat bilangan bulat wajib berupa bilangan bulat, tidak mungkin pecahan desimal.</p>
  <h4>Batas Cakupan</h4><p>Uji kewajaran cepat berbasis keterbagian dan bilangan bulat. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5B dengan simpulan Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor $2n+1$ bisa diganti menjadi $n+2$ sehingga meleset pada $n\ge 3$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri pertumbuhan kubik ($\approx \frac{1}{3}n^3$) dari jumlah kuadrat serta perbedaan dari jumlah linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membandingkan orde pertumbuhan $\sum_{k=1}^n k$ ($\sim \frac{1}{2}n^2$) dan $\sum_{k=1}^n k^2$ ($\sim \frac{1}{3}n^3$).</p>
  <h4>Poin bahasan</h4><p>Perluasan polinom $\frac{n(n+1)(2n+1)}{6} = \frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6}$; perbandingan dengan $n^3/3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk uraian $\sum_{k=1}^{n} k^2 = \frac{1}{3}n^3 + \frac{1}{2}n^2 + \frac{1}{6}n$ menunjukkan bahwa untuk $n$ besar, nilai jumlah kuadrat sedikit di atas $\frac{n^3}{3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan rumus eksak faktorisasi bila ingin hasil presisi. 2) Gunakan taksiran kasar $\frac{n^3}{3}$ untuk mengecek orde besarnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $n=10$: nilai eksak $=385$, taksiran $\frac{10^3}{3}\approx 333{,}3$ (sudah satu orde ratusan yang sama). <strong>Latihan:</strong> Bandingkan nilai eksak $\sum_{k=1}^{9} k^2$ terhadap taksiran cepat $\frac{9^3}{3}$. <strong>Kunci:</strong> Eksak: $\frac{9\cdot 10\cdot 19}{6} = 285$; taksiran: $\frac{729}{3} = 243$ (keduanya ratusan, eksak selalu lebih besar).</p>
  <h4>Batas Cakupan</h4><p>Taksiran orde dasar tanpa analisis asimtotik formal. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan laju jumlah pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah kuadrat tumbuh seperti $n^2$ alih-alih $n^3$.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit rentang batas bawah saat menerapkan selisih $\sum_{k=m}^{n} k^2 = \sum_{k=1}^{n} k^2 - \sum_{k=1}^{m-1} k^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan suku $m^2$ tidak ikut terbuang dalam pengurangan jumlah parsial.</p>
  <h4>Poin bahasan</h4><p>Batas pengurang $m-1$ (bukan $m$); cek khusus $m=1$ (pengurang $=0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam rumus $\sum_{k=m}^{n} k^2 = F(n) - F(m-1)$ dengan $F(t)=\frac{t(t+1)(2t+1)}{6}$, batas pengurang wajib bernilai $m-1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi $m$ dan $n$. 2) Hitung $m-1$. 3) Evaluasi $F(n) - F(m-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=4}^{6} k^2$: $F(6)-F(3) = 91 - 14 = 77$. Cek: $16+25+36=77$. <strong>Latihan:</strong> Jika seseorang menghitung $\sum_{k=4}^{6} k^2$ dengan $F(6)-F(4)=91-30=61$, suku mana yang hilang? <strong>Kunci:</strong> Suku $k=4$, yaitu $4^2 = 16$ ($77 - 61 = 16$).</p>
  <h4>Batas Cakupan</h4><p>Audit *off-by-one* khusus jumlah kuadrat terpotong. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka jumlah pangkat tiga Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $F(m)$ alih-alih $F(m-1)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penjumlahan pangkat tiga</h2></summary>
<p><strong>Catatan:</strong> Menyajikan rumus tertutup jumlah kubik (teorema Nicomachus) $\sum_{k=1}^{n} k^3 = \left(\frac{n(n+1)}{2}\right)^2$.</p>
  <details>
  <summary><h3>A. Rumus jumlah pangkat tiga</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan identitas klasik Nicomachus bahwa jumlah pangkat tiga sama dengan kuadrat dari jumlah linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan dan menggunakan rumus $\sum_{k=1}^{n} k^3 = \left(\frac{n(n+1)}{2}\right)^2$.</p>
  <h4>Poin bahasan</h4><p>Bentuk $\left(\sum_{k=1}^n k\right)^2 = \frac{n^2(n+1)^2}{4}$; perbandingan terhadap $1^3+2^3+\dots+n^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat $n\ge 0$: $\sum_{k=1}^{n} k^3 = \left(\sum_{k=1}^{n} k\right)^2 = \frac{n^2(n+1)^2}{4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung terlebih dahulu $T_n = \frac{n(n+1)}{2}$ (jumlah linear Bab 3). 2) Kuadratkan hasilnya: $T_n^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=4$: $T_4 = \frac{4\cdot 5}{2} = 10$, sehingga $\sum_{k=1}^4 k^3 = 10^2 = 100$. Cek: $1+8+27+64 = 100$. <strong>Latihan:</strong> Hitung $\sum_{k=1}^{6} k^3$ dengan langkah $T_6$ lalu dikuadratkan. <strong>Kunci:</strong> $T_6 = \frac{6\cdot 7}{2} = 21 \Rightarrow T_6^2 = 21^2 = 441$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi rumus tertutup; pembuktian visual/induksi berada di cabang Logika Matematika. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 3 ($\sum k$) dengan pangkat tiga.</p>
  <h4>Kesalahan umum</h4><p>Mengkuadratkan $n$ dan $(n+1)$ lalu lupa mengkuadratkan penyebut $2$ menjadi $4$.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus jumlah pangkat tiga pada rentang $[m, n]$ ($m\gt 1$) dan kelipatan $(ck)^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung jumlah kubik terpotong dan pangkat tiga bilangan genap.</p>
  <h4>Poin bahasan</h4><p>Selisih $T_n^2 - T_{m-1}^2$; faktor $\sum (2k)^3 = 8\sum k^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $m\ge 2$: $\sum_{k=m}^{n} k^3 = T_n^2 - T_{m-1}^2$. Selain itu $\sum_{k=1}^{n} (ck)^3 = c^3 \sum_{k=1}^{n} k^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $T_n$ dan $T_{m-1}$. 2) Kuadratkan masing-masing lalu kurangkan (atau pakai $(T_n-T_{m-1})(T_n+T_{m-1})$). 3) Tarik faktor $c^3$ bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=3}^{5} k^3 = T_5^2 - T_2^2 = 15^2 - 3^2 = 225 - 9 = 216$. Cek: $27+64+125=216$. <strong>Latihan:</strong> Hitung $\sum_{k=1}^{4} (2k)^3$ menggunakan sifat faktor pangkat tiga. <strong>Kunci:</strong> $2^3 \sum_{k=1}^4 k^3 = 8 \times 100 = 800$. Cek: $8+64+216+512=800$.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi aljabar dasar untuk rentang terpotong dan penskalaan. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung dari Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menarik $2^2=4$ (bukan $2^3=8$) keluar dari $\sum (2k)^3$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil jumlah kubik bahwa nilainya selalu kuadrat sempurna dari bilangan segitiga $T_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa kewajaran hasil $\sum_{k=1}^n k^3$ memakai akar kuadrat.</p>
  <h4>Poin bahasan</h4><p>Uji $\sqrt{\sum k^3} = T_n$; cek satuan digit akhir ($T_n^2$); cek batas untuk $n=1..3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hasil $\sum_{k=1}^n k^3$ (mulai $k=1$) wajib merupakan bilangan kuadrat sempurna dan memenuhi $\sqrt{S_n} = \frac{n(n+1)}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan $S_n$ adalah bilangan kuadrat sempurna. 2) Cek nilai akarnya sama dengan $\frac{n(n+1)}{2}$. 3) Bandingkan dengan hitungan langsung untuk $n$ kecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $n=5$: $S_5 = 225 = 15^2$, dan $T_5 = \frac{5\cdot 6}{2} = 15$. Cocok. <strong>Latihan:</strong> Seseorang menyatakan $\sum_{k=1}^{7} k^3 = 780$. Gunakan uji kuadrat sempurna untuk menolaknya dan beri nilai yang benar. <strong>Kunci:</strong> $780$ bukan kuadrat sempurna ($27^2=729, 28^2=784$). Karena $T_7 = \frac{7\cdot 8}{2} = 28$, nilai benar adalah $28^2 = 784$.</p>
  <h4>Batas Cakupan</h4><p>Uji verifikasi cepat khusus teorema Nicomachus. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketelitian sebelum simpulan Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah terpotong $\sum_{k=m}^{n} k^3$ ($m\ge 2$) juga selalu kuadrat sempurna.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga rumus jumlah pangkat awal: $\sum k$, $\sum k^2$, dan $\sum k^3$ dalam satu pandangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu melihat pola derajat polinom hasil: jumlah pangkat $p$ menghasilkan polinom berderajat $p+1$.</p>
  <h4>Poin bahasan</h4><p>$\sum k$ derajat $2$ ($\sim n^2/2$); $\sum k^2$ derajat $3$ ($\sim n^3/3$); $\sum k^3$ derajat $4$ ($\sim n^4/4$).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum, $\sum_{k=1}^{n} k^p$ adalah polinom dalam $n$ berderajat $p+1$ dengan suku utama $\frac{n^{p+1}}{p+1}$ (untuk $p=1,2,3$: $\frac{n^2}{2}, \frac{n^3}{3}, \frac{n^4}{4}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cocokkan nilai $p$ pada soal ($1,2,$ atau $3$). 2) Gunakan rumus eksak yang sesuai. 3) Gunakan suku utama $\frac{n^{p+1}}{p+1}$ sebagai pengecek orde besaran.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=10$: $\sum k=55$ ($\approx 50$), $\sum k^2=385$ ($\approx 333$), $\sum k^3=3.025$ ($\approx 2.500$). <strong>Latihan:</strong> Taksir orde besarnya $\sum_{k=1}^{10} k^3$ memakai $\frac{n^4}{4}$ lalu bandingkan dengan nilai eksaknya. <strong>Kunci:</strong> Taksiran: $\frac{10^4}{4} = 2.500$; eksak: $55^2 = 3.025$ (keduanya pada orde ribuan).</p>
  <h4>Batas Cakupan</h4><p>Pola derajat polinom untuk $p=1,2,3$; rumus Faulhaber/Bernoulli umum di luar cakupan buku. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3, Bab 5, dan Bab 6 ke tabel rumus Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara penyebut rumus eksak ($2, 6, 4$) dengan penyebut suku utama ($2, 3, 4$).</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mengarsipkan perhitungan $\sum k^3$ beserta nilai antara $T_n$ dan uji kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendokumentasikan penyelesaian jumlah pangkat tiga dengan ringkas dan dapat diaudit.</p>
  <h4>Poin bahasan</h4><p>Format catatan: sigma, nilai $T_n$, $T_n^2$, dan catatan rentang indeks.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan perhitungan jumlah kubik mencantumkan batas $[m,n]$, nilai $T_n$ (dan $T_{m-1}$ jika terpotong), serta hasil akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis ekspresi sigma. 2) Catat $T_n$ dan $T_n^2$. 3) Jika terpotong, cantumkan pengurang $T_{m-1}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Arsip contoh: '$\sum_{k=1}^{6} k^3$: $T_6=21 \Rightarrow S=21^2=441$ (cek kuadrat sempurna $\checkmark$).' <strong>Latihan:</strong> Susun catatan ringkas untuk $\sum_{k=4}^{6} k^3$. <strong>Kunci:</strong> '$\sum_{k=4}^{6} k^3$: $T_6=21, T_3=6 \Rightarrow S=21^2-6^2=441-36=405$.'</p>
  <h4>Batas Cakupan</h4><p>Standar pencatatan hasil hitung. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menutup blok rumus pangkat Bab 3–6 dan membuka jumlah teleskop Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mencatat nilai $T_n$ antara sehingga kesalahan kuadrat sulit dilacak.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Jumlah teleskop</h2></summary>
<p><strong>Catatan:</strong> Menghitung jumlah berhingga dengan bentuk selisih berurutan $\sum_{k=m}^{n}(b_k - b_{k+1}) = b_m - b_{n+1}$ yang saling menghapus suku tengah.</p>
  <details>
  <summary><h3>A. Suku saling menghapus</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan pola pembatalan suku tengah pada penjumlahan selisih berurutan $b_k - b_{k+1}$ maupun $b_{k+1} - b_k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali pola teleskop dan menyederhanakan penjumlahan panjang menjadi dua suku ujung saja.</p>
  <h4>Poin bahasan</h4><p>Pola $\sum_{k=m}^{n}(b_k - b_{k+1}) = b_m - b_{n+1}$; pola terbalik $\sum_{k=m}^{n}(b_{k+1} - b_k) = b_{n+1} - b_m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang barisan $(b_k)$ dan $m\le n$: $\sum_{k=m}^{n} (b_k - b_{k+1}) = b_m - b_{n+1}$ dan $\sum_{k=m}^{n} (b_{k+1} - b_k) = b_{n+1} - b_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $3$ suku pertama dan $2$ suku terakhir secara eksplisit. 2) Coret pasangan suku berlawanan tanda ($-b_{k+1}$ dengan $+b_{k+1}$). 3) Catat hanya suku pertama dan terakhir yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{5} (k^2 - (k+1)^2) = (1-4)+(4-9)+(9-16)+(16-25)+(25-36) = 1 - 36 = -35$. <strong>Latihan:</strong> Hitung nilai $\sum_{k=1}^{10} \bigl((k+1)^2 - k^2\bigr)$ tanpa menjumlahkan satu per satu. <strong>Kunci:</strong> $(10+1)^2 - 1^2 = 121 - 1 = 120$.</p>
  <h4>Batas Cakupan</h4><p>Khusus jumlah teleskop berhingga; kasus limit $n\to\infty$ dibahas di Calculus Buku 30. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar pemecahan pecahan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menulis hasil $\sum_{k=1}^n (b_k - b_{k+1}) = b_1 - b_n$ (tertinggal satu langkah; yang tersisa adalah $b_{n+1}$).</p>
  </details>
  <details>
  <summary><h3>B. Contoh pecahan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan prinsip teleskop pada deret pecahan klasik $\sum_{k=1}^{n} \frac{1}{k(k+1)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyederhanakan penjumlahan $\sum_{k=1}^{n} \frac{1}{k(k+1)}$ menjadi bentuk tertutup $\frac{n}{n+1}$.</p>
  <h4>Poin bahasan</h4><p>Identitas $\frac{1}{k(k+1)} = \frac{1}{k} - \frac{1}{k+1}$; pembatalan berurutan; hasil $1 - \frac{1}{n+1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n\ge 1$: $\sum_{k=1}^{n} \frac{1}{k(k+1)} = \sum_{k=1}^{n} \left(\frac{1}{k} - \frac{1}{k+1}\right) = 1 - \frac{1}{n+1} = \frac{n}{n+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ubah tiap suku $\frac{1}{k(k+1)}$ menjadi $\frac{1}{k} - \frac{1}{k+1}$. 2) Coret suku tengah $-\frac{1}{2}+\frac{1}{2}, \dots, -\frac{1}{n}+\frac{1}{n}$. 3) Kurangkan suku awal dan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=99$: $\sum_{k=1}^{99} \frac{1}{k(k+1)} = 1 - \frac{1}{100} = \frac{99}{100}$. <strong>Latihan:</strong> Hitung $\sum_{k=1}^{9} \frac{1}{k(k+1)}$ dan $\sum_{k=3}^{8} \frac{1}{k(k+1)}$. <strong>Kunci:</strong> $\sum_{k=1}^{9} \frac{1}{k(k+1)} = 1 - \frac{1}{10} = \frac{9}{10}$. $\sum_{k=3}^{8} \frac{1}{k(k+1)} = \frac{1}{3} - \frac{1}{9} = \frac{2}{9}$.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan pecahan berhingga dengan selisih faktor $1$. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Penerapan paling terkenal Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk rentang mulai $k=3$, suku awal yang tersisa adalah $\frac{1}{3}$ (bukan $1$).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil teleskop dengan menghitung langsung $n=1, 2, 3$ serta memastikan jumlah suku yang tersisa sama di awal dan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menangkap kesalahan sisa suku saat celah indeks $p\gt 1$.</p>
  <h4>Poin bahasan</h4><p>Uji $n=1,2,3$; cek simetri jumlah suku positif di awal = jumlah suku negatif di akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\sum_{k=m}^{n}(b_k - b_{k+p})$ dengan $n-m+1 \ge p$, tepat $p$ suku positif awal tersisa ($b_m,\dots,b_{m+p-1}$) dan tepat $p$ suku negatif akhir tersisa ($-b_{n+1},\dots,-b_{n+p}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung hasil rumus untuk $n=m$ dan $n=m+1$. 2) Pastikan jumlah suku awal tersisa sama dengan jumlah suku akhir tersisa. 3) Cocokkan dengan penjumlahan manual.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=1}^{n} \frac{1}{k(k+1)}$: uji $n=1\to \frac{1}{2}$ (cocok $\frac{1}{1\cdot 2}$); uji $n=2\to \frac{2}{3}$ (cocok $\frac{1}{2}+\frac{1}{6}=\frac{4}{6}$). <strong>Latihan:</strong> Uji rumus $\sum_{k=1}^{n}(2^{k+1}-2^k) = 2^{n+1}-2$ untuk $n=1, 2,$ dan $3$. <strong>Kunci:</strong> $n=1$: $4-2=2$; $n=2$: $8-2=6$ ($2+4$); $n=3$: $16-2=14$ ($2+4+8$). Cocok seluruhnya.</p>
  <h4>Batas Cakupan</h4><p>Audit cepat jumlah teleskop. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7B dengan simpulan Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengira selalu hanya $1$ suku awal dan $1$ suku akhir yang tersisa walau selisih indeksnya $2$ atau $3$.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri soal yang cocok diselesaikan dengan metode teleskop tanpa harus menghafal banyak rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali apakah sebuah penjumlahan mengandung selisih berurutan yang dapat saling menghapus.</p>
  <h4>Poin bahasan</h4><p>Suku berbentuk $b_k - b_{k+1}$, faktorial $k\cdot k! = (k+1)! - k!$, atau rasional faktor berdekatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip teleskop berlaku setiap kali suku $a_k$ dapat ditulis ulang sebagai selisih $b_k - b_{k+p}$ untuk suatu bilangan bulat tetap $p\ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari faktor berdekatan pada penyebut atau ekspresi (mis. $k$ dan $k+1$, atau $k$ dan $k!$). 2) Tulis ulang $a_k$ sebagai selisih dua suku serupa. 3) Lakukan pencoretan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{n} k\cdot k! = \sum_{k=1}^{n}\bigl((k+1)! - k!\bigr) = (n+1)! - 1$. <strong>Latihan:</strong> Gunakan metode teleskop untuk menghitung $\sum_{k=1}^{4} k\cdot k!$ lalu cocokkan dengan hitungan langsung. <strong>Kunci:</strong> Rumus: $(4+1)! - 1 = 120 - 1 = 119$. Langsung: $1(1)+2(2)+3(6)+4(24) = 1+4+18+96 = 119$.</p>
  <h4>Batas Cakupan</h4><p>Pola pengenalan umum teleskop berhingga. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung ke teknik pemecahan pecahan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa apakah $b_{k+1}$ muncul dengan tanda berlawanan dari $b_k$ setelah diuraikan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menjumlah suku</h3></summary>
  <p><strong>Catatan:</strong> Latihan menyelesaikan beberapa variasi jumlah teleskop berhingga (akar, logaritma sederhana, dan pecahan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerapkan pembatalan berurutan pada berbagai bentuk aljabar dasar.</p>
  <h4>Poin bahasan</h4><p>Teleskop $\sqrt{k+1}-\sqrt{k}$; teleskop $\frac{1}{k(k+1)}$ mulai $m\gt 1$; teleskop $(k+1)!-k!$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n\ge 1$: $\sum_{k=1}^{n} (\sqrt{k+1} - \sqrt{k}) = \sqrt{n+1} - 1$ (suku tengah $\sqrt{2},\dots,\sqrt{n}$ saling menghapus).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $2$ suku pertama dan $1$ suku terakhir. 2) Identifikasi suku yang tidak punya pasangan lawan tanda. 3) Sederhanakan hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{8} (\sqrt{k+1} - \sqrt{k}) = \sqrt{9} - \sqrt{1} = 3 - 1 = 2$. <strong>Latihan:</strong> Hitung $\sum_{k=3}^{15} (\sqrt{k+1} - \sqrt{k})$. <strong>Kunci:</strong> $\sqrt{16} - \sqrt{3} = 4 - \sqrt{3}$.</p>
  <h4>Batas Cakupan</h4><p>Latihan aljabar teleskop berhingga. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Penguatan Bab 7A–D sebelum audit batas Bab 7F.</p>
  <h4>Kesalahan umum</h4><p>Mencoret suku pertama dan terakhir secara salah sehingga menghasilkan $0$.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit indeks batas bawah $m$ dan batas atas $n$ pada rumus teleskop $b_m - b_{n+1}$ atau $b_{n+1} - b_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan tanda positif/negatif dan indeks ujung $+1$ tidak keliru.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tanda $b_k - b_{k+1}$ vs $b_{k+1} - b_k$; verifikasi suku pertama $b_m$ dan terakhir $b_{n+1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jumlah teleskop, bila suku negatif berada di indeks **lebih besar** ($b_k - b_{k+1}$), hasil akhirnya $b_m - b_{n+1}$; bila suku positif di indeks lebih besar ($b_{k+1}-b_k$), hasilnya $b_{n+1} - b_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Perhatikan indeks mana yang bertanda $+$ dan mana yang $-$. 2) Pastikan indeks $n$ sudah digeser menjadi $n+1$ untuk suku ujung kanan. 3) Cek pada kasus $m=n$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=5}^{5} (b_k - b_{k+1})$, rumus memberi $b_5 - b_6$, tepat sesuai bunyi satu suku pada $k=5$. <strong>Latihan:</strong> Hitung $\sum_{k=2}^{4} \left(\frac{1}{k+1} - \frac{1}{k}\right)$ dan perhatikan tandanya. <strong>Kunci:</strong> $\frac{1}{4+1} - \frac{1}{2} = \frac{1}{5} - \frac{1}{2} = -\frac{3}{10}$. (Negatif karena tiap suku negatif.)</p>
  <h4>Batas Cakupan</h4><p>Audit tanda dan indeks batas teleskop. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan membuka teknik pecahan parsial Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mendapat hasil positif untuk penjumlahan suku yang semuanya bernilai negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Memecah pecahan</h2></summary>
<p><strong>Catatan:</strong> Menguraikan pecahan rasional $\frac{1}{k(k+p)}$ menjadi selisih dua pecahan sederhana agar dapat dijumlahkan dengan metode teleskop.</p>
  <details>
  <summary><h3>A. Menuliskan sebagai selisih dua suku</h3></summary>
  <p><strong>Catatan:</strong> Teknik aljabar memecah $\frac{1}{k(k+p)}$ menjadi $\frac{1}{p}\left(\frac{1}{k} - \frac{1}{k+p}\right)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengubah pecahan produk dua faktor linear menjadi selisih dua pecahan satuan.</p>
  <h4>Poin bahasan</h4><p>Identitas $\frac{1}{k} - \frac{1}{k+p} = \frac{p}{k(k+p)}$; faktor pengali $\frac{1}{p}$; penyamaan penyebut untuk cek.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $p \ne 0$ dan $k \notin \{0, -p\}$: $\frac{1}{k(k+p)} = \frac{1}{p}\left(\frac{1}{k} - \frac{1}{k+p}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung selisih kedua faktor penyebut: $p = (k+p) - k$. 2) Tulis $\frac{1}{k} - \frac{1}{k+p}$. 3) Kalikan dengan $\frac{1}{p}$ untuk menyamakan pembilang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\frac{1}{k(k+2)} = \frac{1}{2}\left(\frac{1}{k} - \frac{1}{k+2}\right)$. Cek: $\frac{1}{2}\cdot\frac{(k+2)-k}{k(k+2)} = \frac{1}{k(k+2)}$. <strong>Latihan:</strong> Pecahkan $\frac{1}{(2k-1)(2k+1)}$ menjadi selisih dua pecahan dengan pengali yang tepat. <strong>Kunci:</strong> Selisih faktor $=(2k+1)-(2k-1)=2$. Jadi $\frac{1}{(2k-1)(2k+1)} = \frac{1}{2}\left(\frac{1}{2k-1} - \frac{1}{2k+1}\right)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pecahan produk dua faktor linear berbeda dengan selisih konstan. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Alat utama bagi deret teleskop Bab 7B dan gabungan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor $\frac{1}{2}$ ketika selisih penyebutnya $2$ (misal pada $\frac{1}{k(k+2)}$).</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pemecahan pecahan pada $\sum_{k=1}^{n} \frac{1}{k(k+2)}$ dan $\sum_{k=1}^{n} \frac{1}{(2k-1)(2k+1)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyelesaikan jumlah pecahan berhingga dengan celah $p=2$ maupun koefisien $2k$.</p>
  <h4>Poin bahasan</h4><p>Celah $p=2$ menyisakan $2$ suku awal dan $2$ suku akhir; koefisien $2k$ langsung menyisakan $1$ suku awal dan $1$ akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n\ge 2$: $\sum_{k=1}^{n} \frac{1}{k(k+2)} = \frac{1}{2}\left(1 + \frac{1}{2} - \frac{1}{n+1} - \frac{1}{n+2}\right) = \frac{3}{4} - \frac{1}{2}\left(\frac{1}{n+1} + \frac{1}{n+2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik konstanta $\frac{1}{p}$ keluar dari sigma. 2) Uraikan $3$ suku pertama dan $3$ suku terakhir. 3) Coret pasangan berlawanan lalu hitung sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{4} \frac{1}{(2k-1)(2k+1)} = \frac{1}{2}\sum_{k=1}^{4}\left(\frac{1}{2k-1}-\frac{1}{2k+1}\right) = \frac{1}{2}\left(1 - \frac{1}{9}\right) = \frac{4}{9}$. <strong>Latihan:</strong> Hitung nilai $\sum_{k=1}^{4} \frac{1}{k(k+2)}$ menggunakan rumus celah $p=2$. <strong>Kunci:</strong> $\frac{1}{2}\left(1 + \frac{1}{2} - \frac{1}{5} - \frac{1}{6}\right) = \frac{1}{2}\left(\frac{3}{2} - \frac{11}{30}\right) = \frac{1}{2}\left(\frac{34}{30}\right) = \frac{17}{30}$.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan pecahan rasional berhingga untuk $n$ tetap. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8A pada dua kasus celah berbeda.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\frac{1}{k(k+2)}$ hanya menyisakan $\frac{1}{2}\left(1 - \frac{1}{n+2}\right)$ (suku $\frac{1}{2}$ dan $-\frac{1}{n+1}$ hilang).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil pemecahan pecahan dengan menyamakan penyebut kembali dan menguji jumlah pada $n=1,2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan dekomposisi pecahan dan hasil jumlahnya tidak memiliki galat faktor.</p>
  <h4>Poin bahasan</h4><p>Uji balik penjumlahan pecahan; uji $n=1$ dan $n=2$ secara langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi $\frac{A}{k} - \frac{B}{k+p}$ benar jika dan hanya jika $A(k+p) - Bk$ sama persis dengan pembilang asal untuk semua $k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Samakan kembali penyebut dari hasil pecahan parsial. 2) Cocokkan pembilangnya dengan soal. 3) Uji nilai jumlah pada $n=1$ dan $n=2$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk Bab 8B ($\sum_{k=1}^4 \frac{1}{(2k-1)(2k+1)}$): $n=1\to \frac{1}{3}$ (rumus: $\frac{1}{2}(1-\frac{1}{3})=\frac{1}{3}$); $n=2\to \frac{1}{3}+\frac{1}{15}=\frac{2}{5}$ (rumus: $\frac{1}{2}(1-\frac{1}{5})=\frac{2}{5}$). <strong>Latihan:</strong> Cek apakah $\frac{1}{k(k+3)} = \frac{1}{2}\left(\frac{1}{k}-\frac{1}{k+3}\right)$ benar. Jika salah, perbaiki. <strong>Kunci:</strong> Salah; $\frac{1}{2}\cdot\frac{3}{k(k+3)} = \frac{3}{2k(k+3)}$. Perbaikannya: pengali $\frac{1}{3}$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi aljabar balik pecahan parsial. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menjamin keakuratan sebelum simpulan Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek nilai pembilang pada $k=1$ saat terburu-buru.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aturan umum kapan dekomposisi pecahan parsial menghasilkan pembatalan teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan pecahan yang teleskopik dari yang tidak saling menghapus.</p>
  <h4>Poin bahasan</h4><p>Syarat suku kedua berupa pergeseran indeks tetap dari suku pertama; perbedaan $k\to k+p$ vs $2k-1\to 2k+1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan parsial menghasilkan teleskop bila kedua suku memiliki bentuk $b_k$ dan $-b_{k+q}$ dengan pergeseran indeks konstan $q\ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Uraikan ke pecahan parsial. 2) Cek apakah suku kedua sama dengan substitusi $k\mapsto k+q$ pada suku pertama. 3) Jika ya, terapkan pembatalan teleskop.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\frac{1}{(2k-1)(2k+1)}$, misalkan $b_k=\frac{1}{2k-1}$, maka $b_{k+1}=\frac{1}{2(k+1)-1}=\frac{1}{2k+1}$ ($q=1$, langsung teleskop). <strong>Latihan:</strong> Apakah $\sum_{k=1}^n \left(\frac{1}{k} + \frac{1}{k+1}\right)$ bersifat teleskop? Jelaskan. <strong>Kunci:</strong> Tidak, karena kedua suku bertanda sama ($+$), sehingga suku tengah justru bertambah (bukan saling menghapus).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi cepat kelayakan teleskop. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7–8 ke gabungan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua pecahan yang bisa dipecah otomatis saling mencoret saat dijumlahkan.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit rentang indeks saat jumlah suku $N$ lebih kecil dari celah $p$ pada teleskop $\sum (b_k - b_{k+p})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghindari kesalahan pembatalan semu ketika tidak ada suku yang sempat berpasangan.</p>
  <h4>Poin bahasan</h4><p>Kasus $N \lt p$ (tidak ada pembatalan); kasus $N \ge p$ (pembatalan terjadi mulai suku ke-$p+1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\sum_{k=1}^{N} \left(\frac{1}{k} - \frac{1}{k+2}\right)$: jika $N=1$ hanya ada $1-\frac{1}{3}=\frac{2}{3}$ (belum ada yang tercoret); rumus $p=2$ baru berlaku penuh saat $N\ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan banyak suku $N$ dengan celah $p$. 2) Jika $N \lt p$, hitung langsung tiap suku. 3) Jika $N \ge p$, coret pasangan suku tengah lalu sisakan $p$ awal dan $p$ akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $N=2$ untuk $\frac{1}{2}\sum_{k=1}^{2}\left(\frac{1}{k}-\frac{1}{k+2}\right)$: $\frac{1}{2}(1-\frac{1}{3}+\frac{1}{2}-\frac{1}{4}) = \frac{1}{2}(\frac{3}{2}-\frac{7}{12}) = \frac{11}{24}$. <strong>Latihan:</strong> Berapa nilai $\sum_{k=1}^{1} \frac{1}{k(k+2)}$ jika dihitung langsung vs rumus $p=2$? <strong>Kunci:</strong> Langsung: $\frac{1}{1\cdot 3}=\frac{1}{3}$. Rumus $p=2$: $\frac{1}{2}(1+\frac{1}{2}-\frac{1}{2}-\frac{1}{3})=\frac{1}{2}\cdot\frac{2}{3}=\frac{1}{3}$ (kebetulan sama di sini karena $-\frac{1}{2}$ dan $+\frac{1}{2}$ saling meniadakan).</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan batas kecil $N$ vs celah $p$. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan membuka pergeseran indeks Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus teleskop tanpa memeriksa ada tidaknya penyebut nol pada rentang $[m,n]$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Mengubah indeks jumlah</h2></summary>
<p><strong>Catatan:</strong> Menggeser batas bawah dan batas atas notasi sigma tanpa mengubah nilai penjumlahan.</p>
  <details>
  <summary><h3>A. Menggeser batas penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Aturan substitusi indeks $j = k + c$ sehingga batas bergeser dan ekspresi suku menyesuaikan berlawanan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggeser batas penjumlahan $\sum_{k=m}^{n} a_k$ ke indeks awal $j=0$ atau $j=1$.</p>
  <h4>Poin bahasan</h4><p>Kaidah 'batas ditambah $c$, indeks di suku dikurangi $c$'; substitusi balik $k = j - c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat $c$: $\sum_{k=m}^{n} a_k = \sum_{j=m+c}^{n+c} a_{j-c}$ (dengan substitusi $j = k + c$, sehingga $k = j - c$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan indeks baru $j = k + c$ agar batas bawah menjadi target (misal $0$ atau $1$). 2) Ganti batas bawah $m\to m+c$ dan atas $n\to n+c$. 3) Ganti setiap $k$ di dalam suku menjadi $j - c$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Menggeser $\sum_{k=3}^{7} k^2$ agar mulai dari $j=1$ ($c=-2$, $j=k-2$, $k=j+2$): menjadi $\sum_{j=1}^{5} (j+2)^2$. <strong>Latihan:</strong> Ubah $\sum_{k=1}^{n} (2k+1)$ agar indeks barunya $j$ dimulai dari $j=0$. <strong>Kunci:</strong> Gunakan $j = k - 1$ ($k = j + 1$): $\sum_{j=0}^{n-1} (2(j+1)+1) = \sum_{j=0}^{n-1} (2j+3)$.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pergeseran indeks bilangan bulat linear. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan aturan manipulasi indeks dari Concrete Mathematics §2.1.</p>
  <h4>Kesalahan umum</h4><p>Menambah batas $+c$ sekaligus menambah $k+c$ di dalam suku (dua kali geser ke arah sama).</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pergeseran indeks pada penjumlahan geometri $\sum_{k=2}^{6} 3^k$ dan penggabungan dua sigma berbeda batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyeragamkan batas bawah dua sigma agar dapat dijumlahkan dalam satu tanda sigma.</p>
  <h4>Poin bahasan</h4><p>Penyeragaman batas bawah ke $0$ atau $1$; contoh pemfaktoran $3^2$ setelah pergeseran.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika dua penjumlahan memiliki banyak suku sama tetapi batas bawah berbeda, pergeseran indeks membuat batasnya identik sehingga keduanya dapat digabung.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Geser sigma kedua agar batas bawah dan atasnya sama dengan sigma pertama. 2) Gabungkan kedua ekspresi di dalam satu $\sum$. 3) Sederhanakan sukunya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=2}^{6} 3^k$ dengan $j=k-2$ ($k=j+2$) menjadi $\sum_{j=0}^{4} 3^{j+2} = 9\sum_{j=0}^{4} 3^j = 9\cdot\frac{3^5-1}{2} = 9\cdot 121 = 1.089$. <strong>Latihan:</strong> Geser $\sum_{k=0}^{n-1} (k+1)^2$ agar dimulai dari $j=1$ dan kenali rumus tertutupnya. <strong>Kunci:</strong> Misal $j=k+1$ ($k=j-1$): batas menjadi $1..n$, suku menjadi $j^2$. Jadi $\sum_{j=1}^{n} j^2 = \frac{n(n+1)(2n+1)}{6}$.</p>
  <h4>Batas Cakupan</h4><p>Menyeragamkan batas indeks untuk mempermudah pemakaian rumus Bab 3–6. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kombinasi linear Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa ikut menggeser batas atas $n$ ketika menggeser batas bawah $m$.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil pergeseran indeks dengan mengecek suku pertama, suku terakhir, dan banyak suku sebelum dan sesudah digeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan dua bentuk sigma dengan indeks berbeda menghasilkan deret yang persis sama.</p>
  <h4>Poin bahasan</h4><p>Cek suku awal ($k=m$ vs $j=m+c$); cek suku akhir ($k=n$ vs $j=n+c$); cek banyak suku tetap sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran indeks sah bila dan hanya jika suku pertama, suku kedua, suku terakhir, dan banyaknya suku sebelum dan sesudah geser bernilai identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi suku pertama sebelum dan sesudah geser. 2) Evaluasi suku terakhir sebelum dan sesudah geser. 3) Hitung $n-m+1$ keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=3}^{7} k^2$ vs $\sum_{j=1}^{5} (j+2)^2$: suku awal $3^2=9$ vs $(1+2)^2=9$; suku akhir $7^2=49$ vs $(5+2)^2=49$; banyak suku keduanya $5$. <strong>Latihan:</strong> Cek apakah $\sum_{k=2}^{5} 2^{k-1}$ sama dengan $\sum_{j=1}^{4} 2^j$. <strong>Kunci:</strong> Awal: $2^1=2$ vs $2^1=2$; akhir: $2^4=16$ vs $2^4=16$; banyak suku sama-sama $4$. Ya, identik.</p>
  <h4>Batas Cakupan</h4><p>Audit cepat kesetaraan pergeseran indeks. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan sebelum simpulan Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek suku pertama tanpa memeriksa suku terakhir sehingga salah geser batas atas terlewat.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum aturan pengingat ringkas untuk pergeseran indeks serta pengubahan urutan terbalik ($j=n+m-k$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih pergeseran indeks paling efisien agar soal berubah menjadi rumus baku di Bab 3–6.</p>
  <h4>Poin bahasan</h4><p>Prinsip berlawanan arah (batas $+c$, indeks $-c$); manfaat penyederhanaan ke $k=1..n$ atau $k=0..n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi utama pergeseran indeks adalah mengarahkan batas bawah ke $0$ (untuk deret geometri) atau $1$ (untuk $\sum k, \sum k^2, \sum k^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Lihat rumus tertutup target yang ingin dipakai. 2) Pilih $c$ agar batas bawah cocok dengan rumus target. 3) Terapkan substitusi $k=j-c$ dan uji suku ujung.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Membalik indeks $\sum_{k=1}^{n} a_k = \sum_{j=1}^{n} a_{n+1-j}$ dipakai untuk membuktikan rumus jumlah aritmetika Gauss. <strong>Latihan:</strong> Substitusi indeks mana yang mengubah $\sum_{k=5}^{n+4} (k-4)^3$ menjadi bentuk baku $\sum_{j=1}^{n} j^3$? <strong>Kunci:</strong> $j = k - 4$ (sehingga $k=5\to j=1$, $k=n+4\to j=n$, dan $(k-4)^3\to j^3$).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan strategi perubahan indeks berhingga. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dengan linearitas Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kembali huruf indeks lama di satu sisi dan huruf baru di sisi lain dalam satu ekspresi sigma.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan substitusi indeks eksplisit (`misal j = k + c`) di sebelah tanda sama dengan agar mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menulis langkah pergeseran indeks secara transparan dalam catatan kerja.</p>
  <h4>Poin bahasan</h4><p>Notasi `j = k + c`; batas lama vs batas baru; uji suku ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencatatan pergeseran indeks yang baik selalu menyatakan definisi substitusi ($j=\dots$) serta bukti kecocokan suku awal dan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis sigma asal. 2) Cantumkan `(j = k + c)`. 3) Tulis sigma baru dan verifikasi suku pertama.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Catatan: '$\sum_{k=3}^{7} k^2 \stackrel{j=k-2}{=} \sum_{j=1}^{5} (j+2)^2$ (uji: $3^2=9=(1+2)^2$).' <strong>Latihan:</strong> Tuliskan langkah terdokumentasi untuk menggeser $\sum_{k=0}^{5} (k+2)$ agar dimulai dari $j=2$. <strong>Kunci:</strong> '$\sum_{k=0}^{5} (k+2) \stackrel{j=k+2}{=} \sum_{j=2}^{7} j$ (uji: $0+2=2$ dan $5+2=7$).'</p>
  <h4>Batas Cakupan</h4><p>Standar kerapian dokumentasi substitusi indeks. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka sifat linearitas jumlah Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke sigma baru tanpa mencatat hubungan $j$ dengan $k$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sifat linearitas jumlah</h2></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat distributif $\sum ca_k = c\sum a_k$ dan aditif $\sum (a_k+b_k) = \sum a_k + \sum b_k$ untuk memecah penjumlahan kompleks.</p>
  <details>
  <summary><h3>A. Konstanta boleh keluar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum distributif untuk menarik konstanta pengali $c$ yang tidak bergantung pada indeks $k$ keluar dari sigma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan faktor konstan (boleh keluar) dari faktor yang mengandung indeks $k$ (tidak boleh keluar).</p>
  <h4>Poin bahasan</h4><p>$\sum_{k=m}^n c\cdot a_k = c\sum_{k=m}^n a_k$; peringatan $\sum k a_k \ne k\sum a_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap konstanta $c$ yang bebas dari indeks $k$: $\sum_{k=m}^{n} c\, a_k = c \sum_{k=m}^{n} a_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah faktor pengali memuat indeks $k$. 2) Bila tidak memuat $k$, tarik keluar ke depan $\sum$. 3) Evaluasi sisa sigma lalu kalikan kembali dengan $c$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{5} 3k^2 = 3\sum_{k=1}^{5} k^2 = 3 \cdot 55 = 165$. <strong>Latihan:</strong> Manakah yang boleh ditarik keluar dari $\sum_{k=1}^{n} (5n k^2)$? <strong>Kunci:</strong> $5n$ boleh ditarik keluar karena $n$ adalah batas atas (konstanta terhadap indeks $k$), menjadi $5n \sum_{k=1}^{n} k^2$; namun $k^2$ tidak boleh keluar.</p>
  <h4>Batas Cakupan</h4><p>Aturan distributif penjumlahan terbatas (Concrete Mathematics §2.2). <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5B dan Bab 6B secara formal.</p>
  <h4>Kesalahan umum</h4><p>Menarik indeks $k$ keluar dari tanda $\sum_{k=1}^{n}$ sehingga menjadi $k\sum 1$.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan dipecah</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum aditif/asosiatif untuk memecah penjumlahan atau pengurangan di dalam sigma menjadi sigma terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguraikan polinom $\sum (ak^2 + bk + c)$ menjadi kombinasi linear tiga rumus baku.</p>
  <h4>Poin bahasan</h4><p>$\sum (a_k \pm b_k) = \sum a_k \pm \sum b_k$; peringatan $\sum (a_k b_k) \ne (\sum a_k)(\sum b_k)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua barisan $(a_k)$ dan $(b_k)$ pada rentang sama: $\sum_{k=m}^{n} (a_k \pm b_k) = \sum_{k=m}^{n} a_k \pm \sum_{k=m}^{n} b_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan suku-suku yang dihubungkan tanda $+$ atau $-$. 2) Pertahankan batas bawah dan atas yang sama di tiap sigma baru. 3) Tarik konstanta keluar bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{n} (2k - 3) = 2\sum_{k=1}^{n} k - \sum_{k=1}^{n} 3 = n(n+1) - 3n = n^2 - 2n$. <strong>Latihan:</strong> Pecahkan $\sum_{k=1}^{4} (k^2 + 3k - 2)$ lalu hitung nilainya. <strong>Kunci:</strong> $\sum_{k=1}^4 k^2 + 3\sum_{k=1}^4 k - 2\sum_{k=1}^4 1 = 30 + 3(10) - 2(4) = 30 + 30 - 8 = 52$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk penjumlahan dan pengurangan; **tidak berlaku** untuk perkalian atau pembagian. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung dari Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Memecah $\sum (k\cdot k)$ menjadi $(\sum k)(\sum k)$ (kesalahan fatal perkalian sigma).</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan penjumlahan polinom derajat $2$ dan $3$ menggunakan kombinasi linear rumus Bab 3, Bab 5, dan Bab 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan bentuk tertutup maupun nilai eksak $\sum_{k=1}^{n} (3k^2 - 2k + 1)$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $(k+1)^2 = k^2+2k+1$ dulu sebelum dipecah; substitusi rumus baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk mengevaluasi $\sum_{k=1}^{n} P(k)$ dengan $P$ polinom berderajat $\le 3$, jabarkan dulu semua perkalian/pangkatnya, lalu pecah berdasarkan linearitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jabarkan ekspresi aljabar (misal $k(k+1) = k^2+k$). 2) Terapkan linearitas untuk memisah $\sum k^3, \sum k^2, \sum k, \sum 1$. 3) Substitusikan rumus tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=1}^{n} k(k+1) = \sum_{k=1}^{n} k^2 + \sum_{k=1}^{n} k = \frac{n(n+1)(2n+1)}{6} + \frac{n(n+1)}{2} = \frac{n(n+1)(n+2)}{3}$. <strong>Latihan:</strong> Hitung $\sum_{k=1}^{5} k(k+1)$ dengan dua cara: memakai hasil rumus di atas dan penjumlahan langsung. <strong>Kunci:</strong> Rumus: $\frac{5\cdot 6\cdot 7}{3} = 70$. Langsung: $2+6+12+20+30 = 70$.</p>
  <h4>Batas Cakupan</h4><p>Polinom berderajat $\le 3$ yang dapat ditutup dengan rumus Bab 3–6. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Puncak penggunaan Bab 3, 5, 6, dan 10 secara bersamaan.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan tanda minus ke seluruh suku saat menjabarkan pengurangan.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil ekspansi linearitas dengan uji nilai $n=1, 2, 3$ terhadap penjumlahan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mendeteksi salah distribusi konstanta atau lupa mengalikan $c$ pada $\sum c = cn$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $n=1$ dan $n=2$; pengecekan konstanta tidak lupa dikali $N$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hasil bentuk tertutup $S(n)$ yang diperoleh lewat linearitas wajib sama dengan penjumlahan suku aktual pada $n=1, 2,$ dan $3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $S(1)$ dan $S(2)$ dari rumus akhir. 2) Bandingkan dengan $a_1$ dan $a_1+a_2$ dari soal awal. 3) Bila berbeda, cek kembali bagian $\sum c$ dan koefisien pengali.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=1}^n (2k-3) = n^2-2n$: $n=1\to -1$ (cocok $2(1)-3=-1$); $n=2\to 0$ (cocok $-1+1=0$). <strong>Latihan:</strong> Uji apakah rumus $\sum_{k=1}^n (4k - 1) = 2n^2 + n$ benar pada $n=1, 2,$ dan $3$. <strong>Kunci:</strong> $n=1$: $3$ (cocok $3$); $n=2$: $10$ (cocok $3+7=10$); $n=3$: $21$ (cocok $3+7+11=21$). Benar.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi numerik cepat hasil linearitas. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10C dengan latihan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sum_{k=1}^n (2k-3) = n(n+1) - 3$ (lupa mengalikan $3$ dengan $n$).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menjumlah suku</h3></summary>
  <p><strong>Catatan:</strong> Latihan memecah penjumlahan gabungan aritmetika-geometri sederhana seperti $\sum_{k=0}^{n}(2^k + 3k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memisahkan suku eksponensial (geometri) dan suku linear (aritmetika) dengan batas yang benar.</p>
  <h4>Poin bahasan</h4><p>Batas $k=0..n$ ($n+1$ suku untuk konstanta dan geometri, suku $k=0$ bernilai $0$ untuk $3k$).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearitas mengizinkan kita menggabungkan rumus geometri ($\sum r^k$) dan rumus aritmetika/pangkat ($\sum k^p$) pada satu rentang yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pecah menjadi $\sum 2^k + 3\sum k$. 2) Evaluasi $\sum_{k=0}^n 2^k = 2^{n+1}-1$. 3) Evaluasi $3\sum_{k=0}^n k = \frac{3n(n+1)}{2}$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk $n=3$: $\sum_{k=0}^3 (2^k + 3k) = (2^4-1) + \frac{3\cdot 3\cdot 4}{2} = 15 + 18 = 33$. <strong>Latihan:</strong> Hitung $\sum_{k=0}^{4} (3^k + 2)$. <strong>Kunci:</strong> $\sum_{k=0}^4 3^k + \sum_{k=0}^4 2 = \frac{3^5-1}{2} + 2(5) = 121 + 10 = 131$.</p>
  <h4>Batas Cakupan</h4><p>Latihan campuran suku geometri dan suku polinom/konstan. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan gabungan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\sum_{k=0}^4 2 = 2\times 4 = 8$ alih-alih $2\times 5 = 10$ (lupa indeks $k=0$).</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Audit terakhir memastikan seluruh sigma pecahan hasil linearitas mewarisi batas bawah dan atas yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mencegah satu suku pecahan memakai batas $k=1..n$ sedangkan suku lain memakai $k=0..n$.</p>
  <h4>Poin bahasan</h4><p>Konsistensi batas bawah/atas; cek khusus kontribusi $k=0$ pada konstanta dan geometri.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat menerapkan $\sum_{k=m}^{n}(a_k + b_k) = \sum_{k=m}^{n} a_k + \sum_{k=m}^{n} b_k$, kedua sigma di ruas kanan wajib tetap memiliki batas $[m,n]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa batas bawah tiap sigma pecahan. 2) Periksa batas atas tiap sigma pecahan. 3) Bila rumus baku dimulai dari $k=1$ sedangkan soal mulai $k=0$, pisahkan suku $k=0$ lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=0}^4 (k^2 + 1)$: nilai $k=0$ adalah $0^2+1=1$. Jadi $\sum_{k=0}^4 k^2 + \sum_{k=0}^4 1 = 30 + 5 = 35$. <strong>Latihan:</strong> Mengapa $\sum_{k=0}^n (k^2 + 2) = \frac{n(n+1)(2n+1)}{6} + 2n$ salah? <strong>Kunci:</strong> Karena $\sum_{k=0}^n 2 = 2(n+1) = 2n + 2$, bukan $2n$ (suku $k=0$ bernilai $2$ hilang).</p>
  <h4>Batas Cakupan</h4><p>Audit konsistensi batas indeks pada linearitas. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka tabel referensi rumus Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai $k=0$ pada suku konstanta karena mengira $k=0$ selalu menyumbang $0$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel rumus jumlah</h2></summary>
<p><strong>Catatan:</strong> Menyusun tabel referensi ringkas rumus penjumlahan terbatas lengkap dengan batas indeks dan syarat domainnya.</p>
  <details>
  <summary><h3>A. Kolom bentuk suku</h3></summary>
  <p><strong>Catatan:</strong> Merancang kolom input tabel rumus yang memuat ekspresi sigma, batas bawah/atas, dan syarat berlakunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mencantumkan setiap bentuk penjumlahan baku beserta batas indeks tepatnya.</p>
  <h4>Poin bahasan</h4><p>Kolom `Ekspresi Sigma`, `Batas Indeks`, dan `Syarat`; pembeda $k=0..n$ vs $k=1..n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris tabel rumus yang lengkap wajib menuliskan indeks mulai dan batas akhir secara eksplisit (misal $\sum_{k=0}^n ar^k$ berbeda dari $\sum_{k=1}^n ar^k$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftarkan keluarga rumus: konstanta, aritmetika, kuadrat, kubik, geometri, dan teleskop. 2) Tulis batas bawah dan atas baku di setiap baris. 3) Cantumkan syarat seperti $r\ne 1$ atau $n\ge 1$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Baris geometri ditulis sebagai $\sum_{k=0}^{n} ar^k$ dengan syarat $r\ne 1$, terpisah dari baris kasus khusus $r=1$. <strong>Latihan:</strong> Mengapa menulis $\sum k^2$ tanpa batas bawah $k=1$ dan batas atas $n$ berbahaya dalam tabel referensi? <strong>Kunci:</strong> Karena pembaca tidak dapat membedakan apakah rumus berlaku untuk $n$ suku ($1..n$) atau $n+1$ suku ($0..n$) atau mulai $k=m$.</p>
  <h4>Batas Cakupan</h4><p>Standarisasi kolom input tabel referensi. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menghimpun seluruh rumus Bab 2–8 ke satu tempat.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat domain $r\ne 1$ pada baris deret geometri.</p>
  </details>
  <details>
  <summary><h3>B. Kolom hasil jumlah</h3></summary>
  <p><strong>Catatan:</strong> Mengisi kolom bentuk tertutup yang tepat, sederhana, dan seragam di samping setiap baris bentuk suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan hasil tertutup setiap rumus penjumlahan terbatas tanpa salah pangkat atau penyebut.</p>
  <h4>Poin bahasan</h4><p>Konstanta $cn$; $\frac{n(n+1)}{2}$; $\frac{n(n+1)(2n+1)}{6}$; $\frac{n^2(n+1)^2}{4}$; $\frac{a(r^{n+1}-1)}{r-1}$; $\frac{n}{n+1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap sel pada kolom hasil jumlah menyimpan satu bentuk tertutup yang dapat langsung dievaluasi untuk sembarang $n\ge 1$ (atau $n\ge 0$ bila berlaku).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pasangkan tiap baris bentuk suku dengan bentuk tertutupnya. 2) Tulis faktorisasi paling sederhana. 3) Tandai penyebut dengan jelas agar tidak tertukar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pasangan baku: $\sum_{k=1}^n 1 = n$, $\sum_{k=1}^n k = \frac{n(n+1)}{2}$, $\sum_{k=1}^n k^2 = \frac{n(n+1)(2n+1)}{6}$, $\sum_{k=1}^n k^3 = \frac{n^2(n+1)^2}{4}$. <strong>Latihan:</strong> Lengkapi kolom hasil jumlah untuk $\sum_{k=1}^{n} (2k-1)$ dan $\sum_{k=1}^{n} \frac{1}{k(k+1)}$. <strong>Kunci:</strong> $\sum_{k=1}^{n} (2k-1) = n^2$ dan $\sum_{k=1}^{n} \frac{1}{k(k+1)} = \frac{n}{n+1}$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan bentuk tertutup terverifikasi. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung dari Bab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menukar penyebut $\sum k^2$ ($6$) dan $\sum k^3$ ($4$) di dalam tabel referensi.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kolom contoh uji numerik (misal $n=4$) untuk setiap baris tabel agar kebenaran rumus terlihat sekilas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menguji setiap entri tabel menggunakan substitusi $n=4$ dan penjumlahan langsung.</p>
  <h4>Poin bahasan</h4><p>Kolom `Uji n=4`; perbandingan hasil rumus vs hitungan manual pada $n=4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom uji numerik di dalam tabel rumus berfungsi sebagai verifikasi instan untuk mencegah salah ketik rumus saat digunakan kembali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih satu nilai uji kecil (misal $n=4$). 2) Hitung nilai rumus tertutup pada $n=4$. 3) Cocokkan dengan penjumlahan manual $k=1..4$.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada baris $\sum_{k=1}^n k^2$: uji $n=4$ memberi $\frac{4\cdot 5\cdot 9}{6}=30$, cocok dengan $1+4+9+16=30$. <strong>Latihan:</strong> Isi kolom uji $n=4$ untuk baris $\sum_{k=1}^n (2k-1)$ dan $\sum_{k=0}^4 2^k$. <strong>Kunci:</strong> $\sum_{k=1}^4 (2k-1) = 4^2 = 16$ ($1+3+5+7=16$); $\sum_{k=0}^4 2^k = 2^5-1 = 31$ ($1+2+4+8+16=31$).</p>
  <h4>Batas Cakupan</h4><p>Pembuatan lembar referensi siap pakai. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11A–B pada tabel lengkap.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus ke catatan tanpa mengujinya pada satu angka konkret.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Audit baris-demi-baris tabel rumus memakai nilai $n=1$ dan $n=2$ untuk menangkap kesalahan koefisien maupun eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memastikan seluruh baris tabel bebas kesalahan salin.</p>
  <h4>Poin bahasan</h4><p>Uji $n=1$ (harus sama suku tunggal); uji $n=2$ (harus sama $a_1+a_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris tabel rumus jumlah terbatas wajib lolos uji pada dua nilai batas terkecilnya (biasanya $n=1$ dan $n=2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi kolom hasil di $n=1$ dan bandingkan dengan $a_1$. 2) Evaluasi di $n=2$ dan bandingkan dengan $a_1+a_2$. 3) Tandai bila lolos keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jika tabel salah menulis $\sum_{k=1}^n k^2 = \frac{n(n+1)(2n-1)}{6}$, uji $n=1$ memberi $\frac{1\cdot 2\cdot 1}{6} = \frac{1}{3} \ne 1$ (langsung tertangkap). <strong>Latihan:</strong> Uji entri tabel $\sum_{k=1}^n 2k = n(n+1)$ pada $n=1$ dan $n=2$. <strong>Kunci:</strong> $n=1$: $1(2)=2$ (cocok $2$); $n=2$: $2(3)=6$ (cocok $2+4=6$). Lolos.</p>
  <h4>Batas Cakupan</h4><p>Audit ketepatan tabel referensi. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11C dengan Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji $n=0$ (yang sering memberi $0=0$ walau koefisien rumus salah).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan catatan batas bawah ($m=0$ vs $m=1$) dan aturan penyesuaian ($m\gt 1$) tertulis jelas di bagian bawah tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggunakan tabel rumus untuk soal berbatas tidak standar tanpa salah indeks.</p>
  <h4>Poin bahasan</h4><p>Catatan kaki konversi $[m,n] = [1,n] - [1,m-1]$; pemisahan suku $k=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali soal memiliki batas bawah $m\ne m_{\text{tabel}}$, lakukan pergeseran indeks (Bab 9) atau pengurangan jumlah parsial $S(n) - S(m-1)$ sebelum membaca tabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan batas bawah soal dengan batas bawah tabel. 2) Bila berbeda, sesuaikan terlebih dahulu. 3) Cantumkan penyesuaiannya pada catatan kerja.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Soal $\sum_{k=3}^{10} k^2$ menggunakan baris $\sum_{k=1}^n k^2$ sebagai $S(10)-S(2) = 385 - 5 = 380$. <strong>Latihan:</strong> Bagaimana menggunakan baris $\sum_{k=0}^n ar^k$ pada tabel untuk menghitung $\sum_{k=2}^5 3^k$? <strong>Kunci:</strong> Tulis sebagai $S(5)-S(1) = \frac{3^6-1}{2} - \frac{3^2-1}{2} = 364 - 4 = 360$, atau geser indeks menjadi $9\sum_{j=0}^3 3^j = 9(40) = 360$.</p>
  <h4>Batas Cakupan</h4><p>Panduan penggunaan tabel referensi yang aman. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka katalog kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan batas atas $n$ ke tabel padahal batas bawah soal bukan $1$ atau $0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum penjumlahan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kesalahan klasik pada penjumlahan terbatas beserta cara mendeteksi dan memperbaikinya.</p>
  <details>
  <summary><h3>A. Salah menghitung banyak suku</h3></summary>
  <p><strong>Catatan:</strong> Mengupas kesalahan *off-by-one* saat menghitung banyak suku pada rentang $[m, n]$ inklusif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghindari kesalahan menulis $n-m$ alih-alih $n-m+1$ saat menghitung banyak suku.</p>
  <h4>Poin bahasan</h4><p>Perbedaan jarak ($n-m$) vs jumlah titik bulat inklusif ($n-m+1$); analogi tiang pagar.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya suku dari $k=m$ sampai $k=n$ (keduanya ikut dijumlahkan) selalu $n - m + 1$, bukan $n - m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung selisih $n - m$. 2) Tambahkan $1$. 3) Uji dengan contoh kecil (mis. $k=3..5$ ada $3$ suku: $3,4,5$).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> $\sum_{k=10}^{20} 5$ berisi $20-10+1 = 11$ suku, sehingga nilainya $11\times 5 = 55$ (bukan $10\times 5 = 50$). <strong>Latihan:</strong> Hitung nilai $\sum_{k=0}^{9} 4$ dan jelaskan mengapa hasilnya bukan $36$. <strong>Kunci:</strong> Rentang $0..9$ memiliki $9-0+1=10$ suku, sehingga nilainya $10\times 4 = 40$ (bukan $9\times 4=36$).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kesalahan *off-by-one* paling umum dalam Matematika Diskrit. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mengingat kembali aturan Bab 1F dan Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $k=0$ tidak menambah jumlah suku karena angkanya nol.</p>
  </details>
  <details>
  <summary><h3>B. Salah batas atas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kekeliruan menggunakan $n$ (bukan $n+1$ atau $n-1$) setelah pergeseran indeks atau pada deret geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memeriksa apakah batas atas yang dipakai cocok dengan suku terakhir deret.</p>
  <h4>Poin bahasan</h4><p>Cek suku terakhir aktual vs substitusi batas atas; kasus $\sum_{k=0}^n r^k$ punya $n+1$ suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan batas atas terjadi saat jumlah suku di dalam rumus (mis. $r^N$ atau $T_n$) tidak sesuai dengan nilai batas atas yang disubstitusikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusikan batas atas ke rumus suku $a_k$. 2) Cocokkan dengan suku terakhir soal. 3) Hitung $N=n-m+1$ sebelum masuk rumus geometri/aritmetika.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $\sum_{k=0}^4 2^k = 1+2+4+8+16$, batas atasnya $4$, tetapi banyak sukunya $N=5$, sehingga rumusnya $2^5-1=31$ (bukan $2^4-1=15$). <strong>Latihan:</strong> Temukan kesalahan pada perhitungan $\sum_{k=1}^{5} k^2$ yang ditulis $\frac{4\cdot 5\cdot 9}{6} = 30$. <strong>Kunci:</strong> Salah menggunakan $n=4$ alih-alih batas atas $n=5$. Hasil benar: $\frac{5\cdot 6\cdot 11}{6} = 55$.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan salah batas atas pada rumus tertutup. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menguatkan audit Bab 4F dan Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Bingung membedakan 'batas atas indeks $n$' dan 'banyak suku $N$' saat indeks mulai $0$.</p>
  </details>
  <details>
  <summary><h3>C. Salah tanda suku</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kesalahan tanda negatif pada deret bergantian $(-1)^k$, rasio negatif, atau pengurangan teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjaga konsistensi tanda positif/negatif pada setiap langkah penjumlahan.</p>
  <h4>Poin bahasan</h4><p>Pangkat genap vs ganjil dari $(-1)$; distribusi tanda minus $-(a-b) = -a+b$; arah teleskop.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan tanda muncul ketika tanda negatif tidak didistribusikan ke seluruh suku di dalam kurung atau salah mengevaluasi $(-r)^k$ untuk $k$ genap/ganjil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Beri tanda kurung saat mensubstitusikan bilangan negatif: $(-2)^4$, bukan $-2^4$. 2) Distribusikan minus ke semua suku pengurang. 3) Cek tanda suku pertama dan terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada $S = (1 - \frac{1}{2}) - (\frac{1}{3} - \frac{1}{4})$: penjabaran yang benar adalah $1 - \frac{1}{2} - \frac{1}{3} + \frac{1}{4}$ (tanda di depan $\frac{1}{4}$ menjadi $+$). <strong>Latihan:</strong> Evaluasi $\sum_{k=1}^{3} (-1)^k \cdot 2^k$ dengan menuliskan tanda tiap suku secara eksplisit. <strong>Kunci:</strong> $(-1)^1(2) + (-1)^2(4) + (-1)^3(8) = -2 + 4 - 8 = -6$.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kesalahan tanda aljabar dasar. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4B dan Bab 7F.</p>
  <h4>Kesalahan umum</h4><p>Menulis $-2^4 = 16$ atau $(-2)^4 = -16$ karena lupa perbedaan letak kurung.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Prosedur 4 langkah memperbaiki jawaban penjumlahan terbatas yang tidak cocok dengan hitungan uji kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu melacak sumber kesalahan dan memperbaikinya secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Cek banyak suku; cek suku awal/akhir; cek tanda; hitung ulang dengan metode pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kesalahan pada rumus penjumlahan terbatas dapat dilokalisasi dengan: (1) uji $n$ kecil, (2) cek banyak suku $N=n-m+1$, (3) cek tanda/konstanta pengali, (4) hitung ulang memakai metode alternatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan hasil rumus dengan jumlah langsung untuk $n=2$ atau $3$. 2) Bila selisih sebesar satu suku ujung, cek batas indeks. 3) Bila berbeda kelipatan konstan, cek faktor pengali ($1/p, 1/(r-1),$ dll.).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Selisih hasil $\sum_{k=1}^4 k^2$ yang bernilai $14$ terhadap $30$ adalah $16 = 4^2$: langsung terlihat bahwa batas atas $n=4$ terlewat. <strong>Latihan:</strong> Jika perhitungan $\sum_{k=1}^{5} 3k$ menghasilkan $40$ padahal seharusnya $45$, langkah perbaikan mana yang langsung mengungkap penyebabnya? <strong>Kunci:</strong> Cek apakah nilai tersebut kelipatan $3$: $40$ bukan kelipatan $3$, jadi pasti ada kesalahan penjumlahan atau salah rumus pada langkah akhir.</p>
  <h4>Batas Cakupan</h4><p>Strategi perbaikan mandiri sebelum masuk blok latihan Bab 13–14. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Sintesis pemeriksaan Bab 1–11.</p>
  <h4>Kesalahan umum</h4><p>Mengulangi seluruh perhitungan dari awal dengan cara sama tanpa memeriksa selisih terhadap kasus kecil.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan jenis kesalahan yang ditemukan beserta koreksi dan uji verifikasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun catatan audit koreksi yang jelas dan mencegah pengulangan galat.</p>
  <h4>Poin bahasan</h4><p>Format catatan: kesalahan (batas/tanda/rumus), nilai lama vs baru, uji cek ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan perbaikan memuat satu kalimat diagnosis penyebab galat dan bukti numerik bahwa jawaban revisi telah lolos uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Sebutkan jenis kesalahan (*off-by-one*/tanda/konstanta). 2) Tulis langkah perbaikan. 3) Cantumkan hasil uji ulang pada $n$ kecil.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Catatan: 'Koreksi $\sum_{k=0}^4 2$: semula $8$ (lupa $k=0$), diperbaiki menjadi $5\times 2 = 10$ (uji daftar: $2+2+2+2+2=10$).' <strong>Latihan:</strong> Buat satu kalimat catatan perbaikan untuk kesalahan $\sum_{k=1}^3 (-2)^k$: semula $-2-4-8=-14$. <strong>Kunci:</strong> 'Koreksi tanda suku genap $k=2$: $(-2)^2=+4$ bukan $-4$; hasil benar adalah $-2+4-8=-6$.'</p>
  <h4>Batas Cakupan</h4><p>Standar pencatatan koreksi. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka latihan intensif Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menghapus hasil lama tanpa mencatat alasan kesalahan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan jumlah aritmetika</h2></summary>
<p><strong>Catatan:</strong> Bab latihan terarah untuk memantapkan penghitungan deret aritmetika terbatas dengan rumus Gauss, pasangan suku ekstrem, dan verifikasi batas indeks.</p>
  <details>
  <summary><h3>A. Soal deret</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan deret aritmetika murni dengan variasi suku awal, beda positif atau negatif, dan jumlah suku genap maupun ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah deret aritmetika terbatas secara langsung menggunakan rumus jumlah dan mengenali parameter <em>a</em>, <em>d</em>, serta <em>n</em>.</p>
  <h4>Poin bahasan</h4><p>Identifikasi suku pertama <em>a</em>, beda tetap <em>d</em>, dan banyaknya suku <em>n</em>; kasus beda negatif dan bilangan bulat nol; perbandingan menghitung suku terakhir terlebih dahulu versus memakai bentuk panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk barisan aritmetika <em>a</em><sub><em>k</em></sub> = <em>a</em> + (<em>k</em> &minus; 1)<em>d</em> dengan <em>k</em> = 1, &hellip;, <em>n</em>, suku terakhir adalah <em>a</em><sub><em>n</em></sub> = <em>a</em> + (<em>n</em> &minus; 1)<em>d</em>. Jumlah terbatasnya dilambangkan <em>S</em><sub><em>n</em></sub> = &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>a</em><sub><em>k</em></sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p><em>S</em><sub><em>n</em></sub> = <em>n</em>(<em>a</em> + <em>a</em><sub><em>n</em></sub>)/2 = <em>n</em>[2<em>a</em> + (<em>n</em> &minus; 1)<em>d</em>]/2. Jika yang diketahui <em>a</em>, <em>d</em>, dan suku terakhir <em>L</em>, tentukan dahulu <em>n</em> = (<em>L</em> &minus; <em>a</em>)/<em>d</em> + 1 lalu substitusi ke rumus.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung <em>S</em> = 5 + 9 + 13 + &hellip; + 81. Diperoleh <em>a</em> = 5, <em>d</em> = 4, <em>L</em> = 81. Maka <em>n</em> = (81 &minus; 5)/4 + 1 = 76/4 + 1 = 20. Sehingga <em>S</em> = 20(5 + 81)/2 = 10 &times; 86 = 860. <strong>Latihan:</strong> Hitung jumlah 12 + 9 + 6 + &hellip; + (&minus;27). <strong>Kunci:</strong> Diperoleh <em>a</em> = 12, <em>d</em> = &minus;3, <em>L</em> = &minus;27, sehingga <em>n</em> = (&minus;27 &minus; 12)/(&minus;3) + 1 = 13 + 1 = 14. Jumlahnya 14(12 + (&minus;27))/2 = 7 &times; (&minus;15) = &minus;105.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada barisan aritmetika berindeks hingga <em>n</em>; tidak membahas deret tak hingga atau konvergensi. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti rumus jumlah aritmetika pada bab sebelumnya dan mempersiapkan soal campuran pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan +1 saat menghitung <em>n</em> = (<em>L</em> &minus; <em>a</em>)/<em>d</em> + 1, sehingga jumlah suku kurang satu.</p>
  </details>
  <details>
  <summary><h3>B. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Latihan yang memadukan notasi sigma, indeks awal bukan 1, dan pemisahan konstanta atau kelipatan pada bentuk linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan penjumlahan terbatas berbentuk campuran linear sebelum menerapkan rumus aritmetika dasar.</p>
  <h4>Poin bahasan</h4><p>Menggeser indeks penjumlahan dari <em>k</em> = <em>m</em> menjadi <em>j</em> = 1; memisahkan dua deret aritmetika; menyelesaikan penjumlahan kelipatan bilangan bulat dalam rentang tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat linearitas menyatakan &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> (<em>p</em><em>a</em><sub><em>k</em></sub> + <em>q</em><em>b</em><sub><em>k</em></sub>) = <em>p</em>&sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> <em>a</em><sub><em>k</em></sub> + <em>q</em>&sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> <em>b</em><sub><em>k</em></sub>. Banyak suku dari <em>k</em> = <em>m</em> hingga <em>n</em> adalah <em>n</em> &minus; <em>m</em> + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung jumlah suku <em>N</em> = <em>n</em> &minus; <em>m</em> + 1; (2) Evaluasi suku pertama pada <em>k</em> = <em>m</em> dan suku terakhir pada <em>k</em> = <em>n</em>; (3) Terapkan <em>S</em> = <em>N</em>(suku pertama + suku terakhir)/2; atau uraikan dengan linearitas lalu pakai rumus baku.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung &sum;<sub><em>k</em>=4</sub><sup>15</sup> (3<em>k</em> &minus; 2). Ada <em>N</em> = 15 &minus; 4 + 1 = 12 suku. Suku awal = 3(4) &minus; 2 = 10, suku akhir = 3(15) &minus; 2 = 43. Maka jumlah = 12(10 + 43)/2 = 6 &times; 53 = 318. <strong>Latihan:</strong> Hitung &sum;<sub><em>k</em>=0</sub><sup>10</sup> (2<em>k</em> + 5) &minus; &sum;<sub><em>k</em>=1</sub><sup>5</sup> 4. <strong>Kunci:</strong> Bagian pertama: 11 suku, awal 5, akhir 25, jumlah = 11(5 + 25)/2 = 165. Bagian kedua: 5 &times; 4 = 20. Selisih akhir = 165 &minus; 20 = 145.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk penjumlahan bentuk linear terbatas; belum memasukkan suku kuadrat atau teleskop. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan linearitas sigma dengan rumus aritmetika sebelum masuk ke pembahasan terstruktur di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah suku dari <em>k</em> = 0 hingga 10 adalah 10 alih-alih 11, atau lupa mengalikan konstanta dengan banyaknya suku.</p>
  </details>
  <details>
  <summary><h3>C. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan analisis langkah demi langkah untuk memastikan pemilihan strategi hitung yang paling efisien dan bebas salah tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan dua metode penyelesaian (pasangan ekstrem versus linearitas sigma) dan memeriksa hasil antaranya.</p>
  <h4>Poin bahasan</h4><p>Validasi konsistensi antara metode <em>S</em><sub><em>n</em></sub> langsung dan pemisahan &sum;<em>k</em> serta &sum;1; deteksi kesalahan tanda pada beda negatif; pemeriksaan paritas hasil bagi 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode ekuivalen harus menghasilkan nilai identik karena penjumlahan bilangan riil bersifat komutatif dan asosiatif pada indeks terbatas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> (<em>c</em><em>k</em> + <em>b</em>), cek silang dengan <em>c</em>[<em>n</em>(<em>n</em>+1)/2 &minus; (<em>m</em>&minus;1)<em>m</em>/2] + <em>b</em>(<em>n</em> &minus; <em>m</em> + 1).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Cek silang &sum;<sub><em>k</em>=4</sub><sup>15</sup> (3<em>k</em> &minus; 2): 3[15&times;16/2 &minus; 3&times;4/2] &minus; 2(12) = 3(120 &minus; 6) &minus; 24 = 3(114) &minus; 24 = 342 &minus; 24 = 318. Cocok dengan subbab B. <strong>Latihan:</strong> Buktikan bahwa hasil &sum;<sub><em>k</em>=1</sub><sup>9</sup> (5<em>k</em> + 1) sama jika dihitung dengan pasangan suku maupun linearitas. <strong>Kunci:</strong> Pasangan suku: 9(6 + 46)/2 = 9 &times; 26 = 234. Linearitas: 5(9&times;10/2) + 9 = 5(45) + 9 = 225 + 9 = 234. Keduanya sama.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada deret aritmetika hingga <em>n</em> tanpa memperluas ke bukti induksi formal. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menguatkan ketepatan prosedural dari subbab A dan B sebelum menyimpulkan pola pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Salah mengurangkan batas bawah: mengurangkan hingga <em>m</em> padahal seharusnya <em>m</em> &minus; 1.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pola umum, struktur suku rata-rata, dan kapan rumus deret aritmetika paling tepat digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menarik kesimpulan konseptual tentang rata-rata suku dan hubungan jumlah aritmetika dengan luas trapesium diskret.</p>
  <h4>Poin bahasan</h4><p>Interpretasi rata-rata = (<em>a</em> + <em>a</em><sub><em>n</em></sub>)/2; kasus <em>n</em> ganjil di mana suku tengah adalah rata-rata; ringkasan daftar cek sebelum menetapkan jawaban akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata aritmetika dari <em>n</em> suku berurutan barisan aritmetika sama dengan <em>S</em><sub><em>n</em></sub>/<em>n</em> = (<em>a</em> + <em>a</em><sub><em>n</em></sub>)/2. Bila <em>n</em> ganjil, nilai ini tepat sama dengan suku tengah <em>a</em><sub>(<em>n</em>+1)/2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika suku tengah <em>M</em> diketahui dan banyaknya suku <em>n</em> ganjil, langsung hitung <em>S</em><sub><em>n</em></sub> = <em>n</em> &times; <em>M</em> tanpa perlu mencari <em>d</em>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lima bilangan ganjil berurutan memiliki suku tengah 17. Maka jumlah kelimanya adalah 5 &times; 17 = 85 (cek: 13+15+17+19+21 = 85). <strong>Latihan:</strong> Sebuah deret aritmetika berisi 11 suku dengan suku ke-6 bernilai 24. Tentukan jumlah seluruh suku. <strong>Kunci:</strong> Karena <em>n</em> = 11 ganjil, suku ke-6 adalah suku tengah. Jumlah = 11 &times; 24 = 264.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berlaku khusus untuk barisan dengan beda konstan; tidak berlaku bagi barisan geometrik atau kuadratik. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari latihan mekanis menuju pemodelan soal cerita menabung bertahap di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku tengah juga berlaku untuk jumlah suku genap sebagai satu suku yang sudah tercantum, padahal nilainya terletak di antara dua suku tengah.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menjumlah suku</h3></summary>
  <p><strong>Catatan:</strong> Melatih kefasihan hitung langsung dan penulisan ulang suku untuk deret aritmetika berukuran kecil hingga sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah deskripsi verbal barisan menjadi ekspresi penjumlahan sigma yang tepat dan menghitung nilainya dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Terjemahan kalimat ke notasi sigma; deret kelipatan bilangan bulat (misalnya kelipatan 7); jumlah bilangan bulat di antara dua batas inklusif maupun eksklusif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kalimat "antara <em>A</em> dan <em>B</em> inklusif" berarti <em>A</em> &le; <em>k</em> &le; <em>B</em>, sedangkan "eksklusif" berarti <em>A</em> &lt; <em>k</em> &lt; <em>B</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kelipatan <em>d</em> pada [<em>A</em>, <em>B</em>]: cari kelipatan terkecil &ge; <em>A</em> sebagai <em>a</em><sub>awal</sub> dan terbesar &le; <em>B</em> sebagai <em>a</em><sub>akhir</sub>, lalu hitung <em>n</em> dan <em>S</em>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Jumlah semua kelipatan 6 antara 10 dan 50 (inklusif): <em>a</em><sub>awal</sub> = 12, <em>a</em><sub>akhir</sub> = 48, <em>n</em> = (48 &minus; 12)/6 + 1 = 7. Hasil = 7(12 + 48)/2 = 210. <strong>Latihan:</strong> Hitung jumlah semua kelipatan 5 dari 15 sampai 65 inklusif. <strong>Kunci:</strong> Diperoleh <em>a</em> = 15, <em>L</em> = 65, <em>d</em> = 5, <em>n</em> = (65 &minus; 15)/5 + 1 = 11. Jumlah = 11(15 + 65)/2 = 440.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kelipatan satu bilangan bulat; masalah irisan dua kelipatan hanya sebagai pengayaan konseptual sederhana. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan menerjemahkan masalah batas dari bahasa sehari-hari ke notasi formal.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan batas eksklusif ke dalam penjumlahan, sehingga jumlah berbeda sebesar nilai batas tersebut.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan kebiasaan menguji kewajaran jawaban menggunakan batas bawah, batas atas, dan kasus <em>n</em> kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil penjumlahan aritmetika dengan uji suku ekstrem, paritas, dan kasus <em>n</em> = 1 atau <em>n</em> = 2.</p>
  <h4>Poin bahasan</h4><p>Batas sepele <em>n</em> &middot; min(<em>a</em><sub><em>k</em></sub>) &le; <em>S</em><sub><em>n</em></sub> &le; <em>n</em> &middot; max(<em>a</em><sub><em>k</em></sub>); uji substitusi nilai <em>n</em> = 1 dan <em>n</em> = 2 pada rumus tertutup; pengecekan tanda akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk barisan aritmetika naik (<em>d</em> &gt; 0), pasti berlaku <em>n</em><em>a</em><sub>1</sub> &lt; <em>S</em><sub><em>n</em></sub> &lt; <em>n</em><em>a</em><sub><em>n</em></sub> (untuk <em>n</em> &ge; 2). Bila <em>d</em> &lt; 0, ketaksamaan berbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 3 langkah: (1) Periksa apakah hasil berada di antara <em>n</em>&middot;min dan <em>n</em>&middot;max; (2) Uji tanda (negatif bila seluruh suku negatif); (3) Cek sisa pembagian jika seluruh suku kelipatan bilangan tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk 12 + 9 + &hellip; + (&minus;27) dengan 14 suku: min = &minus;27, max = 12, rentang [14(&minus;27), 14(12)] = [&minus;378, 168]. Hasil &minus;105 berada dalam rentang dan habis dibagi 3 (karena semua suku kelipatan 3). <strong>Latihan:</strong> Seorang siswa mendapat hasil &sum;<sub><em>k</em>=1</sub><sup>10</sup> (4<em>k</em> + 1) = 190. Periksa dengan uji keterbagian dan rata-rata apakah masuk akal. <strong>Kunci:</strong> Semua suku berbentuk 4<em>k</em> + 1 dengan <em>a</em><sub>1</sub> = 5 dan <em>a</em><sub>10</sub> = 41, sehingga <em>S</em><sub>10</sub> = 10(5 + 41)/2 = 230. Jawaban 190 salah (kemungkinan lupa 1 suku atau salah hitung <em>a</em><sub>10</sub>); selain itu rata-ratanya 19 jauh di bawah titik tengah 23.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan ketaksamaan dasar aritmetika; penaksiran asimtotik dibahas di Bab 16. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan disiplin verifikasi yang akan dipakai kembali di Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan uji batas ketika memakai kalkulator atau hitung cepat sehingga salah ketik angka tidak terdeteksi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan jumlah kuadrat dan pangkat tiga</h2></summary>
<p><strong>Catatan:</strong> Bab latihan berjenjang untuk menguasai penerapan rumus jumlah kuadrat dan pangkat tiga terbatas pada berbagai ukuran dan kombinasi indeks.</p>
  <details>
  <summary><h3>A. Soal kecil</h3></summary>
  <p><strong>Catatan:</strong> Latihan dengan batas atas kecil (<em>n</em> &le; 6) agar pembaca dapat membandingkan rumus langsung dengan penjumlahan manual suku demi suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus &sum;<em>k</em><sup>2</sup> dan &sum;<em>k</em><sup>3</sup> dengan benar serta mencocokkan hasilnya melalui hitung langsung.</p>
  <h4>Poin bahasan</h4><p>Substitusi <em>n</em> = 3, 4, 5, 6 ke rumus kuadrat dan kubik; verifikasi manual tabel kumulatif; mengamati hubungan (&sum;<em>k</em>)<sup>2</sup> = &sum;<em>k</em><sup>3</sup>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus jumlah kuadrat: &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>k</em><sup>2</sup> = <em>n</em>(<em>n</em>+1)(2<em>n</em>+1)/6. Rumus jumlah pangkat tiga: &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>k</em><sup>3</sup> = [<em>n</em>(<em>n</em>+1)/2]<sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>n</em> kecil, hitung ruas kanan dengan menyederhanakan faktor genap dan kelipatan 3 terlebih dahulu agar perkalian tetap kecil, lalu bandingkan dengan penjumlahan eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk <em>n</em> = 4: rumus kuadrat memberi 4&times;5&times;9/6 = 180/6 = 30 (manual: 1 + 4 + 9 + 16 = 30). Rumus kubik memberi (4&times;5/2)<sup>2</sup> = 10<sup>2</sup> = 100 (manual: 1 + 8 + 27 + 64 = 100). <strong>Latihan:</strong> Hitung &sum;<sub><em>k</em>=1</sub><sup>5</sup> <em>k</em><sup>2</sup> dan &sum;<sub><em>k</em>=1</sub><sup>5</sup> <em>k</em><sup>3</sup> dengan rumus lalu cek secara manual. <strong>Kunci:</strong> Kuadrat: 5&times;6&times;11/6 = 55 (cek: 1+4+9+16+25 = 55). Kubik: (5&times;6/2)<sup>2</sup> = 15<sup>2</sup> = 225 (cek: 1+8+27+64+125 = 225).</p>
  <h4>Batas Cakupan</h4><p>Membatasi latihan pada <em>n</em> bilangan bulat positif kecil; tanpa derivasi ulang metode teleskop. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ingatan rumus dari bab pengenalan jumlah pangkat sebelum naik ke soal sedang di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan penyebut 6 menjadi 2 atau lupa mengkuadratkan seluruh <em>n</em>(<em>n</em>+1)/2 pada jumlah pangkat tiga.</p>
  </details>
  <details>
  <summary><h3>B. Soal sedang</h3></summary>
  <p><strong>Catatan:</strong> Latihan dengan batas atas menengah (<em>n</em> = 10 hingga 25) dan batas bawah <em>m</em> &gt; 1 yang tidak praktis dihitung manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah kuadrat dan pangkat tiga dengan batas bawah tergeser memakai pengurangan selisih prefiks.</p>
  <h4>Poin bahasan</h4><p>Strategi prefiks &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> = &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> &minus; &sum;<sub><em>k</em>=1</sub><sup><em>m</em>&minus;1</sup>; penyederhanaan pecahan sebelum mengalikan; deret kuadrat bilangan genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas prefiks: &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> <em>f</em>(<em>k</em>) = &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>f</em>(<em>k</em>) &minus; &sum;<sub><em>k</em>=1</sub><sup><em>m</em>&minus;1</sup> <em>f</em>(<em>k</em>) untuk 1 &le; <em>m</em> &le; <em>n</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jumlah kuadrat kelipatan <em>c</em>, keluarkan <em>c</em><sup>2</sup> dari tanda sigma: &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> (<em>c</em><em>k</em>)<sup>2</sup> = <em>c</em><sup>2</sup> &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>k</em><sup>2</sup>. Untuk kubik, keluarkan <em>c</em><sup>3</sup>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung &sum;<sub><em>k</em>=6</sub><sup>12</sup> <em>k</em><sup>2</sup> = &sum;<sub><em>k</em>=1</sub><sup>12</sup> <em>k</em><sup>2</sup> &minus; &sum;<sub><em>k</em>=1</sub><sup>5</sup> <em>k</em><sup>2</sup> = 12&times;13&times;25/6 &minus; 55 = 2&times;13&times;25 &minus; 55 = 650 &minus; 55 = 595. <strong>Latihan:</strong> Hitung &sum;<sub><em>k</em>=5</sub><sup>10</sup> <em>k</em><sup>3</sup> dan &sum;<sub><em>k</em>=1</sub><sup>8</sup> (2<em>k</em>)<sup>2</sup>. <strong>Kunci:</strong> Pertama: [10&times;11/2]<sup>2</sup> &minus; [4&times;5/2]<sup>2</sup> = 55<sup>2</sup> &minus; 10<sup>2</sup> = 3025 &minus; 100 = 2925. Kedua: 4 &times; (8&times;9&times;17/6) = 4 &times; 204 = 816.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada polinomial murni <em>k</em><sup>2</sup> dan <em>k</em><sup>3</sup>; tidak memuat deret tak hingga atau pangkat &ge; 4. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca menghadapi ekspresi polinomial gabungan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan konstanta <em>c</em> dari (<em>ck</em>)<sup>2</sup> tanpa mengkuadratkannya menjadi <em>c</em><sup>2</sup>, atau memakai batas atas <em>m</em> bukan <em>m</em> &minus; 1.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan suku kubik, kuadrat, linear, dan konstanta dalam satu ekspresi penjumlahan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan perkalian polinomial dalam tanda sigma lalu menghitung setiap komponen dengan rumus yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Ekspansi bentuk <em>k</em>(<em>k</em>+1), (<em>k</em>&minus;1)<sup>2</sup>, dan <em>k</em>(<em>k</em><sup>2</sup>+2); penggabungan linearitas sigma; evaluasi jumlah bilangan ganjil kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Sigma dari polinomial berderajat 3 selalu dapat dipecah: &sum;(<em>A</em><em>k</em><sup>3</sup> + <em>B</em><em>k</em><sup>2</sup> + <em>C</em><em>k</em> + <em>D</em>) = <em>A</em>&sum;<em>k</em><sup>3</sup> + <em>B</em>&sum;<em>k</em><sup>2</sup> + <em>C</em>&sum;<em>k</em> + <em>D</em>&sum;1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Jabarkan suku menjadi bentuk baku polinomial; (2) Terapkan linearitas; (3) Evaluasi tiap sigma dari 1 sampai <em>n</em> (atau pakai selisih prefiks); (4) Jumlahkan dengan hati-hati.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Hitung &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em>(<em>k</em> + 2) = &sum;<em>k</em><sup>2</sup> + 2&sum;<em>k</em> = (10&times;11&times;21/6) + 2(10&times;11/2) = 385 + 110 = 495. <strong>Latihan:</strong> Hitung &sum;<sub><em>k</em>=1</sub><sup>6</sup> (<em>k</em> &minus; 1)(<em>k</em><sup>2</sup> + <em>k</em> + 1). <strong>Kunci:</strong> Kenali identitas selisih pangkat tiga: (<em>k</em>&minus;1)(<em>k</em><sup>2</sup>+<em>k</em>+1) = <em>k</em><sup>3</sup> &minus; 1. Jumlahnya = &sum;<sub><em>k</em>=1</sub><sup>6</sup> <em>k</em><sup>3</sup> &minus; 6 = (6&times;7/2)<sup>2</sup> &minus; 6 = 441 &minus; 6 = 435.</p>
  <h4>Batas Cakupan</h4><p>Polinomial terbatas hingga derajat 3; identitas lanjut seperti angka Bernoulli di luar cakupan buku. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan aljabar dasar dan linearitas sigma secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mendistribusikan tanda sigma ke dalam perkalian, yaitu mengira &sum;(<em>k</em> &middot; (<em>k</em>+2)) = (&sum;<em>k</em>)(&sum;(<em>k</em>+2)).</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan penelusuran langkah rinci dan alternatif pemfaktoran agar solusi lebih ringkas serta minim salah hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kesalahan aljabar umum dan memilih penyederhanaan faktor sebelum substitusi angka.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ekspansi penuh versus pemfaktoran simbolik; pembuktian identitas &sum;<em>k</em>(<em>k</em>+1) = <em>n</em>(<em>n</em>+1)(<em>n</em>+2)/3 sebagai jalan pintas; verifikasi aritmetika akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyederhanakan secara simbolik sebelum substitusi angka mengurangi peluang galat perkalian bilangan besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh penyederhanaan: &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> (<em>k</em><sup>2</sup> + <em>k</em>) = <em>n</em>(<em>n</em>+1)(2<em>n</em>+1)/6 + <em>n</em>(<em>n</em>+1)/2 = <em>n</em>(<em>n</em>+1)(2<em>n</em>+4)/6 = <em>n</em>(<em>n</em>+1)(<em>n</em>+2)/3.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Evaluasi &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em>(<em>k</em> + 1): dengan rumus terfaktorisasi diperoleh 10&times;11&times;12/3 = 440. Cek terpisah: 385 + 55 = 440. <strong>Latihan:</strong> Sederhanakan rumus untuk &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> (2<em>k</em> &minus; 1)<sup>2</sup> lalu hitung untuk <em>n</em> = 5. <strong>Kunci:</strong> Ekspansi 4<em>k</em><sup>2</sup> &minus; 4<em>k</em> + 1 memberi 4[<em>n</em>(<em>n</em>+1)(2<em>n</em>+1)/6] &minus; 4[<em>n</em>(<em>n</em>+1)/2] + <em>n</em> = <em>n</em>(4<em>n</em><sup>2</sup> &minus; 1)/3. Untuk <em>n</em> = 5: 5(99)/3 = 165 (cek: 1+9+25+49+81 = 165).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembuktian dan pembahasan aljabar elementer pada jumlah terbatas. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke konsep deret teleskop yang menghasilkan pola jatuh faktorial <em>n</em>(<em>n</em>+1)(<em>n</em>+2)/3.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlahkan pecahan saat menyatukan penyebut 6 dan 2 ketika memfaktorkan ekspresi simbolik.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan cek cepat untuk memastikan hasil jumlah kuadrat dan kubik tidak melenceng jauh akibat salah faktor atau salah pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan batas bawah/atas sederhana dan uji kasus <em>n</em> kecil untuk memvalidasi hasil perhitungan pangkat.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan (<em>n</em> &minus; <em>m</em> + 1) &middot; <em>m</em><sup>2</sup> &le; &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> <em>k</em><sup>2</sup> &le; (<em>n</em> &minus; <em>m</em> + 1) &middot; <em>n</em><sup>2</sup>; uji orde besar sekitar <em>n</em><sup>3</sup>/3 untuk kuadrat dan <em>n</em><sup>4</sup>/4 untuk kubik; uji keterbagian dan digit satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk <em>n</em> &ge; 1, berlaku <em>n</em><sup>3</sup>/3 &lt; &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>k</em><sup>2</sup> &lt; (<em>n</em>+1)<sup>3</sup>/3, dan <em>n</em><sup>4</sup>/4 &lt; &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>k</em><sup>3</sup> &lt; (<em>n</em>+1)<sup>4</sup>/4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat 3 tahap: (1) Bandingkan hasil dengan taksiran kasar <em>n</em><sup>3</sup>/3 (kuadrat) atau <em>n</em><sup>4</sup>/4 (kubik); (2) Pastikan digit satuan cocok; (3) Pastikan hasil bilangan bulat positif bila semua suku positif.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em><sup>2</sup> = 385: taksiran 10<sup>3</sup>/3 &approx; 333 dan 11<sup>3</sup>/3 &approx; 444. Nilai 385 berada tepat di antara 333 dan 444. <strong>Latihan:</strong> Periksa klaim &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em><sup>3</sup> = 2500 menggunakan batas bawah <em>n</em><sup>4</sup>/4. <strong>Kunci:</strong> Batas bawah adalah 10<sup>4</sup>/4 = 2500. Karena jumlah harus strictly lebih besar dari <em>n</em><sup>4</sup>/4 untuk <em>n</em> &ge; 1, jawaban 2500 pasti terlalu kecil; nilai tepat adalah 55<sup>2</sup> = 3025.</p>
  <h4>Batas Cakupan</h4><p>Batas digunakan untuk verifikasi numerik sederhana, bukan analisis asimtotik formal notasi Big-O. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi penaksiran besar jumlah yang diperdalam di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan taksiran kasar sebagai nilai eksak, padahal hanya berfungsi sebagai pagar pengaman kesalahan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita menabung bertahap</h2></summary>
<p><strong>Catatan:</strong> Menerapkan barisan dan penjumlahan terbatas pada skenario tabungan berkala dengan setoran tetap bertambah maupun jadwal mingguan.</p>
  <details>
  <summary><h3>A. Membaca aturan setoran</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan aturan tabungan naratif menjadi suku pertama, beda kenaikan, dan banyaknya periode setoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi parameter barisan aritmetika dari soal cerita tabungan tanpa bunga maupun penarikan.</p>
  <h4>Poin bahasan</h4><p>Membedakan kalimat "bertambah tetap tiap minggu" (aritmetika) dari "berlipat dua" (geometrik); menentukan batas periode (hari, minggu, atau bulan); mengecek apakah setoran dimulai dari minggu ke-1 atau ke-0.</p>
  <h4>Definisi &amp; notasi</h4><p>Model tabungan bertahap linear dinyatakan oleh <em>a</em><sub><em>k</em></sub> = <em>a</em><sub>1</sub> + (<em>k</em> &minus; 1)<em>d</em> untuk <em>k</em> = 1, 2, &hellip;, <em>n</em>, dengan <em>a</em><sub><em>k</em></sub> adalah nominal setoran pada periode ke-<em>k</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa pembacaan soal: (1) Catat setoran pertama <em>a</em><sub>1</sub>; (2) Catat kenaikan per periode <em>d</em>; (3) Hitung banyaknya kali setor <em>n</em>; (4) Pastikan tidak ada bonus, bunga, atau hari libur yang dilewati.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rina menabung Rp20.000 pada minggu pertama dan menambah Rp5.000 setiap minggu berikutnya selama 12 minggu. Maka <em>a</em><sub>1</sub> = 20.000, <em>d</em> = 5.000, dan <em>n</em> = 12. <strong>Latihan:</strong> Budi menyisihkan Rp10.000 pada hari Senin dan menambah Rp2.000 setiap hari hingga hari Minggu pada minggu yang sama. Tentukan <em>a</em><sub>1</sub>, <em>d</em>, dan <em>n</em>. <strong>Kunci:</strong> Senin sampai Minggu adalah 7 hari berturut-turut, sehingga <em>a</em><sub>1</sub> = 10.000, <em>d</em> = 2.000, dan <em>n</em> = 7.</p>
  <h4>Batas Cakupan</h4><p>Model dibatasi pada tabungan bertahap tanpa bunga majemuk atau anuitas finansial; bunga majemuk berada di luar cakupan buku ini. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan latihan deret aritmetika pada Bab 13 dengan konteks keuangan harian sederhana.</p>
  <h4>Kesalahan umum</h4><p>Mengira frasa "selama 12 minggu berikutnya" berarti total 12 minggu padahal seharusnya 1 + 12 = 13 kali setor.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menulis total tabungan sebagai notasi sigma yang tepat beserta batas bawah dan batas atas periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memformulasikan total akumulasi setoran dalam notasi sigma dan mengidentifikasi bentuk linear yang setara.</p>
  <h4>Poin bahasan</h4><p>Penulisan <em>T</em><sub><em>n</em></sub> = &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> (<em>a</em><sub>1</sub> + (<em>k</em> &minus; 1)<em>d</em>); alternatif indeks mulai dari <em>j</em> = 0; pemeriksaan konsistensi satuan rupiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Total tabungan selama <em>n</em> periode adalah jumlah terbatas <em>T</em><sub><em>n</em></sub> = &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>a</em><sub><em>k</em></sub> = &sum;<sub><em>j</em>=0</sub><sup><em>n</em>&minus;1</sup> (<em>a</em><sub>1</sub> + <em>j</em><em>d</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satuan ribuan (misalnya dalam ribu rupiah) agar penulisan sigma lebih ringkas, lalu kalikan kembali dengan 1.000 pada kesimpulan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari aturan Rina (<em>a</em><sub>1</sub> = 20 ribu, <em>d</em> = 5 ribu, <em>n</em> = 12): <em>T</em><sub>12</sub> = &sum;<sub><em>k</em>=1</sub><sup>12</sup> (20 + 5(<em>k</em> &minus; 1)) = &sum;<sub><em>k</em>=1</sub><sup>12</sup> (5<em>k</em> + 15) (dalam ribu rupiah). <strong>Latihan:</strong> Susun notasi sigma untuk tabungan Budi (Rp10.000 di hari ke-1, naik Rp2.000 per hari selama 7 hari) dalam satuan ribu rupiah. <strong>Kunci:</strong> <em>T</em><sub>7</sub> = &sum;<sub><em>k</em>=1</sub><sup>7</sup> (10 + 2(<em>k</em> &minus; 1)) = &sum;<sub><em>k</em>=1</sub><sup>7</sup> (2<em>k</em> + 8) (dalam ribu rupiah).</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan terbatas hanya menjumlahkan setoran tunai tanpa skema penalti atau bunga. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan persamaan yang siap dihitung pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan suku umum sebagai <em>a</em><sub>1</sub> + <em>k</em><em>d</em> dengan indeks mulai dari <em>k</em> = 1, sehingga setoran pertama ikut ditambah <em>d</em>.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi total tabungan menggunakan rumus jumlah aritmetika maupun pemisahan linearitas sigma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total tabungan secara akurat dan memverifikasi nilai setoran pada periode terakhir.</p>
  <h4>Poin bahasan</h4><p>Menghitung suku terakhir <em>a</em><sub><em>n</em></sub>; menerapkan <em>T</em><sub><em>n</em></sub> = <em>n</em>(<em>a</em><sub>1</sub> + <em>a</em><sub><em>n</em></sub>)/2; pengecekan silang dengan rumus panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setoran bertahap aritmetika, <em>T</em><sub><em>n</em></sub> = <em>n</em>[2<em>a</em><sub>1</sub> + (<em>n</em> &minus; 1)<em>d</em>]/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung setoran minggu terakhir <em>a</em><sub><em>n</em></sub>; (2) Jumlahkan setoran pertama dan terakhir; (3) Kalikan dengan <em>n</em>/2; (4) Kembalikan ke satuan rupiah penuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Tabungan Rina (12 minggu): <em>a</em><sub>12</sub> = 20 + 11(5) = 75 (ribu). Maka <em>T</em><sub>12</sub> = 12(20 + 75)/2 = 6 &times; 95 = 570 ribu, yaitu Rp570.000. <strong>Latihan:</strong> Hitung total tabungan Budi selama 7 hari (<em>a</em><sub>1</sub> = 10 ribu, <em>d</em> = 2 ribu). <strong>Kunci:</strong> Hari ke-7: <em>a</em><sub>7</sub> = 10 + 6(2) = 22 (ribu). Maka <em>T</em><sub>7</sub> = 7(10 + 22)/2 = 7 &times; 16 = 112 ribu, yaitu Rp112.000.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan berlaku untuk <em>n</em> bilangan bulat positif tanpa pembulatan bunga. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan keterampilan hitung Bab 13 pada bilangan bertema mata uang.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung <em>a</em><sub>12</sub> = 20 + 12(5) = 80 alih-alih 20 + 11(5) = 75.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menginterpretasikan angka hasil perhitungan kembali ke konteks target tabungan dan membandingkan alternatif jadwal setor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan hasil akhir dalam kalimat lengkap serta menilai apakah target tabungan sudah tercapai atau masih kurang.</p>
  <h4>Poin bahasan</h4><p>Perbandingan <em>T</em><sub><em>n</em></sub> terhadap target nominal; menghitung selisih kekurangan/kelebihan; rata-rata setoran per periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika target tabungan adalah <em>M</em>, status pencapaian ditentukan oleh tanda selisih <em>T</em><sub><em>n</em></sub> &minus; <em>M</em>: tercapai bila &ge; 0 dan kurang bila &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan tiga unsur dalam kesimpulan: (1) total dana terkumpul dengan satuan jelas, (2) status terhadap target (jika ada), dan (3) rata-rata setoran per periode.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Setelah 12 minggu, Rina mengumpulkan Rp570.000 dengan rata-rata setoran Rp47.500/minggu. Jika targetnya Rp600.000, ia masih kurang Rp30.000. <strong>Latihan:</strong> Budi menargetkan Rp100.000 pada akhir minggu untuk membeli buku. Berdasarkan hasil subbab C, simpulkan pencapaiannya. <strong>Kunci:</strong> Budi mengumpulkan Rp112.000 (rata-rata Rp16.000/hari), sehingga target Rp100.000 tercapai dengan sisa lebih Rp12.000.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi tidak memperhitungkan inflasi, biaya admin, atau perubahan daya beli. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Membangun kebiasaan komunikasi hasil matematis sebelum masuk ke studi kasus belanja bulanan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan angka akhir tanpa satuan rupiah atau menjawab jumlah <em>n</em> padahal yang ditanyakan adalah total dana.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan parameter, rumus, hasil antara, dan verifikasi ke dalam tabel pencatatan ringkas yang mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun catatan terstruktur untuk jadwal tabungan bertahap agar siap diperiksa ulang atau dibandingkan.</p>
  <h4>Poin bahasan</h4><p>Kolom tabel minimal: periode <em>k</em>, setoran <em>a</em><sub><em>k</em></sub>, dan jumlah kumulatif <em>T</em><sub><em>k</em></sub>; pengecekan baris awal, tengah, dan akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kumulatif memenuhi relasi selisih <em>T</em><sub><em>k</em></sub> &minus; <em>T</em><sub><em>k</em>&minus;1</sub> = <em>a</em><sub><em>k</em></sub> dengan <em>T</em><sub>0</sub> = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat selalu: (1) parameter (<em>a</em><sub>1</sub>, <em>d</em>, <em>n</em>), (2) ekspresi sigma, (3) 3 baris sampel (<em>k</em>=1, <em>k</em>=2, <em>k</em>=<em>n</em>), dan (4) hasil cek batas bawah-atas.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Catatan Rina: <em>a</em><sub>1</sub> = 20 ribu, <em>d</em> = 5 ribu, <em>n</em> = 12; <em>T</em><sub>1</sub> = 20 ribu, <em>T</em><sub>2</sub> = 45 ribu, <em>T</em><sub>12</sub> = 570 ribu. Cek batas: 12(20) = 240 &lt; 570 &lt; 12(75) = 900. <strong>Latihan:</strong> Susun ringkasan catatan 3 baris (hari 1, hari 2, hari 7) dan cek batas untuk tabungan Budi. <strong>Kunci:</strong> <em>T</em><sub>1</sub> = Rp10.000, <em>T</em><sub>2</sub> = Rp22.000, <em>T</em><sub>7</sub> = Rp112.000. Cek batas: 7(Rp10.000) = Rp70.000 &lt; Rp112.000 &lt; 7(Rp22.000) = Rp154.000.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan bersifat manual terstruktur dalam tabel teks tanpa perangkat lunak akuntansi. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi templat dokumentasi bagi Bab 18 (kajian kasus total belanja bulanan).</p>
  <h4>Kesalahan umum</h4><p>Lupa mencantumkan parameter <em>d</em> atau satuan ribuan sehingga tabel sulit dibaca ulang di kemudian hari.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir besar jumlah</h2></summary>
<p><strong>Catatan:</strong> Melatih keterampilan mengestimasi rentang nilai penjumlahan terbatas sebelum atau sesudah menghitung nilai eksaknya menggunakan ketaksamaan sederhana.</p>
  <details>
  <summary><h3>A. Membandingkan rumus dan hitung langsung</h3></summary>
  <p><strong>Catatan:</strong> Melihat kapan rumus tertutup mengungguli penjumlahan langsung dalam kecepatan dan tingkat ketelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan jumlah operasi aritmetika antara penjumlahan manual dan evaluasi rumus tertutup.</p>
  <h4>Poin bahasan</h4><p>Kompleksitas hitungan manual (<em>n</em> &minus; 1 penjumlahan) versus rumus tertutup (jumlah operasi konstan); titik impas untuk <em>n</em> kecil vs besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan langsung membutuhkan &Theta;(<em>n</em>) operasi tambah, sedangkan rumus tertutup seperti <em>n</em>(<em>n</em>+1)/2 hanya memerlukan beberapa operasi kali dan bagi terlepas dari besar <em>n</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: untuk <em>n</em> = 100, hitung langsung perlu 99 penjumlahan, sedangkan rumus 100&times;101/2 hanya perlu 1 perkalian dan 1 pembagian.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk &sum;<sub><em>k</em>=1</sub><sup>50</sup> <em>k</em><sup>2</sup>: hitung langsung memerlukan 50 pengkuadratan dan 49 penjumlahan. Rumus 50&times;51&times;101/6 = 25&times;17&times;101 = 42.925 hanya 3 langkah perkalian. <strong>Latihan:</strong> Berapa perkalian dan penjumlahan kira-kira yang dihemat saat menghitung &sum;<sub><em>k</em>=1</sub><sup>20</sup> <em>k</em> dengan rumus Gauss dibanding manual? <strong>Kunci:</strong> Manual memerlukan 19 penjumlahan berturut-turut; rumus 20&times;21/2 = 210 cukup 1 pembagian (20/2 = 10) dan 1 perkalian (10&times;21 = 210).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bersifat intuitif dan hitungan operasi dasar; analisis kompleksitas formal menjadi topik buku berikutnya dalam rumpun 06. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan nilai praktis rumus tertutup pada Bab 13–14 dengan efisiensi komputasi.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus tertutup untuk <em>n</em> = 2 atau <em>n</em> = 3 padahal menjumlahkan langsung jauh lebih cepat dan kecil risiko salah ingat rumus.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah nilai hasil perhitungan berada di dalam pagar taksiran bawah dan taksiran atas yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengapit nilai penjumlahan menggunakan suku minimum, suku maksimum, dan pengelompokan rata-rata.</p>
  <h4>Poin bahasan</h4><p>Apitan kotak <em>n</em>&middot;min &le; <em>S</em> &le; <em>n</em>&middot;max; apitan integral sederhana untuk fungsi naik; uji pembulatan satuan puluhan/ratusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi naik positif <em>f</em>(<em>k</em>) pada <em>k</em> = 1, &hellip;, <em>n</em>, berlaku &int;<sub>0</sub><sup><em>n</em></sup> <em>f</em>(<em>x</em>) <em>dx</em> &le; &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> <em>f</em>(<em>k</em>) &le; &int;<sub>1</sub><sup><em>n</em>+1</sup> <em>f</em>(<em>x</em>) <em>dx</em> (atau secara elementer, rata-rata suku awal dan akhir).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk uji cepat tanpa integral: gunakan (1) apitan min-max, (2) bagi jumlah menjadi dua paruh lalu taksir rata-rata tiap paruh, dan (3) periksa orde digit (puluhan, ratusan, ribuan).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Taksir &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em><sup>2</sup>: apitan kasar 10(1) = 10 hingga 10(100) = 1.000. Apitan dua paruh: paruh bawah (1–5) &approx; 5&times;11 = 55; paruh atas (6–10) rata-rata &approx; 66 sehingga 5&times;66 = 330; total taksiran &approx; 385 (eksak: 385). <strong>Latihan:</strong> Periksa apakah hasil &sum;<sub><em>k</em>=1</sub><sup>20</sup> (2<em>k</em> + 3) = 960 masuk akal menggunakan apitan min-max. <strong>Kunci:</strong> Suku terkecil = 2(1)+3 = 5, terbesar = 2(20)+3 = 43. Rentang sah: 20(5) = 100 hingga 20(43) = 860. Karena 960 &gt; 860, jawaban 960 pasti salah (eksak: 20(5+43)/2 = 480).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan apitan integral hanya disebut sebagai penguat batas terbatas; pembahasan integral dan deret tak hingga berada di cabang Calculus. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan teknik pemeriksaan batas jumlah yang diperkenalkan pada Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif saat menentukan nilai minimum dan maksimum suku.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menarik keputusan mengenai kewajaran sebuah klaim angka berdasarkan perbandingan nilai eksak dan taksiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan apakah suatu hasil hitung dapat dipercaya, perlu dihitung ulang, atau pasti keliru beserta alasannya.</p>
  <h4>Poin bahasan</h4><p>Kriteria menerima hasil (berada di dalam batas dan lolos uji satuan); kriteria menolak langsung (melanggar batas ekstrem); menyajikan rentang galat relatif sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah nilai hitung <em>H</em> ditolak jika <em>H</em> &lt; <em>B</em><sub>bawah</sub> atau <em>H</em> &gt; <em>B</em><sub>atas</sub>. Selisih taksiran relatif adalah |<em>H</em> &minus; <em>T</em>|/<em>H</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keputusan: (1) Tentukan batas ketat yang mudah dihitung di kepala; (2) Bandingkan <em>H</em> dengan batas; (3) Jika meleset, lacak ulang jumlah suku <em>n</em> atau faktor pembagi.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em><sup>3</sup>, batas 10<sup>4</sup>/4 = 2.500 hingga 11<sup>4</sup>/4 = 3.660,25. Klaim 3.025 lolos uji batas dan digit satuan (5<sup>2</sup> berakhir 5). <strong>Latihan:</strong> Sebuah tabel melaporkan &sum;<sub><em>k</em>=1</sub><sup>15</sup> <em>k</em> = 105. Berikan kesimpulan uji kewajaran. <strong>Kunci:</strong> Rumus eksak memberi 15&times;16/2 = 120. Nilai 105 sebenarnya adalah jumlah sampai <em>n</em> = 14 (14&times;15/2 = 105), sehingga klaim tersebut kurang satu suku terakhir (15).</p>
  <h4>Batas Cakupan</h4><p>Keputusan berdasarkan aritmetika pasti dan batas ketaksamaan terbatas, tanpa inferensi statistik. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk mengaudit hasil perhitungan di Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Berpuas diri ketika angka berada di dalam batas yang terlalu lebar (misalnya antara 10 dan 1.000) tanpa memperketat uji dengan rata-rata paruh atau keterbagian.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan antara taksiran bawah, nilai eksak, taksiran atas, dan catatan galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencatat perbandingan estimasi dan nilai eksak secara rapi untuk keperluan tinjauan ulang.</p>
  <h4>Poin bahasan</h4><p>Format tabel 4 kolom (ekspresi, taksiran bawah, nilai eksak, taksiran atas); penulisan rasio <em>S</em>/taksiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Kualitas apitan dapat diukur dari lebar interval <em>B</em><sub>atas</sub> &minus; <em>B</em><sub>bawah</sub>; semakin sempit interval, semakin tajam taksirannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan juga metode pembatas yang dipakai (min-max, orde pangkat, atau dua paruh) agar pembaca lain dapat memverifikasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em><sup>2</sup>: batas min-max [10, 1.000] (lebar 990); batas orde pangkat [10<sup>3</sup>/3, 11<sup>3</sup>/3] &approx; [333,3; 443,7] (lebar 110,4); eksak = 385. <strong>Latihan:</strong> Catat perbandingan batas min-max dan batas orde pangkat untuk &sum;<sub><em>k</em>=1</sub><sup>8</sup> <em>k</em><sup>2</sup> (eksak 204). <strong>Kunci:</strong> Min-max: [8(1), 8(64)] = [8, 512] (lebar 504). Orde pangkat: [8<sup>3</sup>/3, 9<sup>3</sup>/3] &approx; [170,7; 243] (lebar 72,3). Nilai eksak 204 jauh lebih dekat ke tengah batas orde pangkat.</p>
  <h4>Batas Cakupan</h4><p>Pencatatan berfokus pada jumlah terbatas untuk <em>n</em> berhingga. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan format dokumentasi pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan taksiran tanpa menyebutkan apakah batasnya inklusif atau batas bawah/atas ketat.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menjumlah suku</h3></summary>
  <p><strong>Catatan:</strong> Melatih penaksiran mental cepat diikuti verifikasi perhitungan eksak pada beragam deret terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir besar jumlah dalam beberapa detik lalu membuktikan ketepatan estimasinya lewat rumus.</p>
  <h4>Poin bahasan</h4><p>Latihan menaksir jumlah 50 bilangan asli pertama, jumlah kuadrat 1–20, dan jumlah aritmetika dengan suku besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran cepat <em>n</em>(<em>n</em>+1)/2 untuk <em>n</em> besar mendekati <em>n</em><sup>2</sup>/2; untuk &sum;<em>k</em><sup>2</sup> mendekati <em>n</em><sup>3</sup>/3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tebak dahulu orde nilai dengan rumus taksiran utama, lalu hitung nilai eksak dan bandingkan seberapa dekat tebakan dengan hasil sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Taksir &sum;<sub><em>k</em>=1</sub><sup>20</sup> <em>k</em><sup>2</sup>: 20<sup>3</sup>/3 = 8.000/3 &approx; 2.667. Eksak: 20&times;21&times;41/6 = 2.870. Selisih sekitar 203 (hanya ~7% di bawah nilai eksak). <strong>Latihan:</strong> Taksir lalu hitung eksak nilai &sum;<sub><em>k</em>=1</sub><sup>40</sup> <em>k</em>. <strong>Kunci:</strong> Taksiran 40<sup>2</sup>/2 = 800. Eksak: 40&times;41/2 = 820. Taksiran hanya meleset 20 (setengah dari <em>n</em>).</p>
  <h4>Batas Cakupan</h4><p>Latihan difokuskan pada jumlah terbatas polinomial derajat 1–3. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Mengasah intuisi besaran angka sebelum masuk ke kombinasi teleskop di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus pendekatan <em>n</em><sup>2</sup>/2 selalu cukup untuk jawaban akhir padahal selisihnya sebesar <em>n</em>/2 selalu bertambah besar.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab penaksiran dengan latihan mendeteksi galat faktor 2, galat pergeseran indeks, dan galat orde pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis sumber kesalahan umum ketika hasil hitung berada di luar batas jumlah yang seharusnya.</p>
  <h4>Poin bahasan</h4><p>Pola kesalahan khas: hasil sekitar 2&times; terlalu besar (lupa bagi 2), hasil sekitar <em>n</em><sup>3</sup> bukannya <em>n</em><sup>3</sup>/3, dan hasil berkurang satu suku terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik rasio <em>R</em> = <em>H</em> / <em>S</em><sub>taksir</sub> membantu mengidentifikasi jenis kesalahan: <em>R</em> &approx; 2 menandakan faktor pembagi 2 hilang; <em>R</em> &approx; 1/2 menandakan pembagian ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hasil <em>H</em> meleset dari batas, hitung rasio terhadap taksiran orde utama dan periksa kemungkinan hilangnya penyebut (2 atau 6) atau kesalahan batas bawah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Siswa menghitung &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em> = 110. Taksiran &approx; 50; rasio 110/50 &approx; 2,2. Ini mengindikasikan siswa lupa membagi dengan 2 pada rumus <em>n</em>(<em>n</em>+1)/2 = 55. <strong>Latihan:</strong> Siswa menghitung &sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em><sup>2</sup> = 2.310. Diagnosis kesalahannya berdasarkan taksiran orde pangkat. <strong>Kunci:</strong> Taksiran 10<sup>3</sup>/3 &approx; 333. Rasio 2.310/333 &approx; 6,9 (tepatnya 6&times; dari nilai eksak 385). Siswa lupa membagi dengan penyebut 6 pada <em>n</em>(<em>n</em>+1)(2<em>n</em>+1)/6.</p>
  <h4>Batas Cakupan</h4><p>Hanya mendiagnosis galat aljabar dan aritmetika pada penjumlahan terbatas. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menjadi jaring pengaman akhir bagi seluruh teknik hitung di Bab 13–17.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengulang dari awal tanpa menganalisis rasio galat sehingga kesalahan rumus yang sama terulang lagi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Gabungan teleskop dan linearitas</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan sifat linearitas notasi sigma dengan dekomposisi teleskop untuk menyederhanakan penjumlahan pecahan rasional maupun selisih fungsi secara efisien.</p>
  <details>
  <summary><h3>A. Membaca soal</h3></summary>
  <p><strong>Catatan:</strong> Mengenali komponen teleskop dan komponen aritmetika/polinomial di dalam satu ekspresi penjumlahan campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan bagian yang bersifat teleskop dari bagian yang dapat dihitung dengan rumus tertutup standar.</p>
  <h4>Poin bahasan</h4><p>Mengamati penyebut terfaktorisasi seperti <em>k</em>(<em>k</em>+1) atau (<em>k</em>+1)(<em>k</em>+2); memisahkan suku linear atau konstanta; memeriksa rentang indeks <em>k</em> = <em>m</em> hingga <em>n</em> agar tidak terjadi pembagian dengan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspresi campuran berbentuk &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> [<em>c</em> &middot; (<em>f</em>(<em>k</em>) &minus; <em>f</em>(<em>k</em>+1)) + <em>p</em> &middot; <em>g</em>(<em>k</em>)] memadukan bagian teleskop dengan bagian linear/polinomial <em>g</em>(<em>k</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa: (1) Pastikan penyebut tidak nol pada seluruh rentang [<em>m</em>, <em>n</em>]; (2) Identifikasi mana suku pecahan/selisih teleskop dan mana suku linear/kuadrat; (3) Catat konstanta pengali tiap komponen.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada &sum;<sub><em>k</em>=1</sub><sup>10</sup> [3/(<em>k</em>(<em>k</em>+1)) + 2<em>k</em> &minus; 1], komponen pertama adalah kelipatan 3 dari jumlah teleskop 1/(<em>k</em>(<em>k</em>+1)), sedangkan komponen kedua adalah deret aritmetika 2<em>k</em> &minus; 1. Tidak ada penyebut nol untuk <em>k</em> &ge; 1. <strong>Latihan:</strong> Identifikasi dua komponen dan syarat indeks aman pada &sum;<sub><em>k</em>=2</sub><sup>9</sup> [5/(<em>k</em><sup>2</sup> &minus; 1) &minus; 4]. <strong>Kunci:</strong> Penyebut <em>k</em><sup>2</sup> &minus; 1 = (<em>k</em>&minus;1)(<em>k</em>+1) aman (tidak nol) untuk <em>k</em> &ge; 2. Komponen pertama adalah 5 kali teleskop pecahan parsial berjarak 2, komponen kedua adalah konstanta &minus;4.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas jumlah teleskop terbatas sampai <em>n</em>; deret teleskop tak hingga dan uji konvergensi dibahas di cabang Calculus. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep linearitas dan teleskop yang sebelumnya dipelajari secara terpisah.</p>
  <h4>Kesalahan umum</h4><p>Memulai indeks dari <em>k</em> = 1 pada penyebut <em>k</em><sup>2</sup> &minus; 1 sehingga terjadi pembagian dengan nol.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun</h3></summary>
  <p><strong>Catatan:</strong> Memecah sigma campuran dengan linearitas dan menyusun dekomposisi pecahan parsial pada bagian teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang penjumlahan campuran ke dalam beberapa tanda sigma yang lebih sederhana sebelum dihitung.</p>
  <h4>Poin bahasan</h4><p>Pemisahan linearitas &sum;(<em>A</em><em>u</em><sub><em>k</em></sub> + <em>B</em><em>v</em><sub><em>k</em></sub>) = <em>A</em>&sum;<em>u</em><sub><em>k</em></sub> + <em>B</em>&sum;<em>v</em><sub><em>k</em></sub>; dekomposisi 1/(<em>k</em>(<em>k</em>+1)) = 1/<em>k</em> &minus; 1/(<em>k</em>+1) dan 1/(<em>k</em>(<em>k</em>+2)) = (1/2)[1/<em>k</em> &minus; 1/(<em>k</em>+2)].</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas pecahan parsial dasar: 1/(<em>k</em>(<em>k</em>+<em>r</em>)) = (1/<em>r</em>)[1/<em>k</em> &minus; 1/(<em>k</em>+<em>r</em>)] untuk <em>r</em> &ne; 0 dan <em>k</em>, <em>k</em>+<em>r</em> &ne; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Pisahkan suku-suku dengan linearitas; (2) Keluarkan semua konstanta pengali; (3) Ubah pecahan rasional menjadi selisih dua pecahan dengan koefisien 1/<em>r</em>; (4) Biarkan bagian polinomial dalam sigma terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ubah &sum;<sub><em>k</em>=1</sub><sup>10</sup> [3/(<em>k</em>(<em>k</em>+1)) + 2<em>k</em> &minus; 1] menjadi 3&sum;<sub><em>k</em>=1</sub><sup>10</sup> [1/<em>k</em> &minus; 1/(<em>k</em>+1)] + 2&sum;<sub><em>k</em>=1</sub><sup>10</sup> <em>k</em> &minus; &sum;<sub><em>k</em>=1</sub><sup>10</sup> 1. <strong>Latihan:</strong> Susun bentuk terpisah untuk &sum;<sub><em>k</em>=1</sub><sup>8</sup> [4/(<em>k</em>(<em>k</em>+2)) + 3<em>k</em>]. <strong>Kunci:</strong> Dengan 1/(<em>k</em>(<em>k</em>+2)) = (1/2)[1/<em>k</em> &minus; 1/(<em>k</em>+2)], diperoleh 2&sum;<sub><em>k</em>=1</sub><sup>8</sup> [1/<em>k</em> &minus; 1/(<em>k</em>+2)] + 3&sum;<sub><em>k</em>=1</sub><sup>8</sup> <em>k</em>.</p>
  <h4>Batas Cakupan</h4><p>Dekomposisi pecahan parsial dibatasi pada faktor linear berbeda dengan selisih indeks kecil (<em>r</em> = 1 atau 2). <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aljabar pecahan parsial dasar dengan prosedur evaluasi di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan koefisien 1/<em>r</em> saat memisahkan 1/(<em>k</em>(<em>k</em>+2)), sehingga hasil bagian teleskop dua kali lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi tiap sigma yang telah dipisahkan—saling meniadakan pada bagian teleskop dan memakai rumus tertutup pada bagian lainnya—lalu menggabungkan hasilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai eksak dari penjumlahan gabungan teleskop dan linearitas secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Pembatalan suku tengah untuk jarak 1 (tersisa suku awal dan akhir) dan jarak 2 (tersisa dua suku awal dan dua suku akhir); evaluasi sigma aritmetika/konstanta; penjumlahan pecahan dan bilangan bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jarak 1: &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> [<em>f</em>(<em>k</em>) &minus; <em>f</em>(<em>k</em>+1)] = <em>f</em>(<em>m</em>) &minus; <em>f</em>(<em>n</em>+1). Untuk jarak 2: &sum;<sub><em>k</em>=<em>m</em></sub><sup><em>n</em></sup> [<em>f</em>(<em>k</em>) &minus; <em>f</em>(<em>k</em>+2)] = <em>f</em>(<em>m</em>) + <em>f</em>(<em>m</em>+1) &minus; <em>f</em>(<em>n</em>+1) &minus; <em>f</em>(<em>n</em>+2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap bagian secara terpisah di atas kertas, tuliskan hasil dalam pecahan paling sederhana bila perlu, lalu satukan dengan hati-hati.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Lanjutan subbab B: 3[1 &minus; 1/11] + 2(10&times;11/2) &minus; 10 = 3(10/11) + 110 &minus; 10 = 30/11 + 100 = 1130/11. <strong>Latihan:</strong> Hitung nilai eksak &sum;<sub><em>k</em>=1</sub><sup>8</sup> [4/(<em>k</em>(<em>k</em>+2)) + 3<em>k</em>] dari subbab B. <strong>Kunci:</strong> Bagian teleskop: 2[(1 + 1/2) &minus; (1/9 + 1/10)] = 2(3/2 &minus; 19/90) = 2(116/90) = 116/45. Bagian linear: 3(8&times;9/2) = 108. Total = 108 + 116/45 = 4976/45.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan terbatas pada bilangan rasional berhingga tanpa aproksimasi desimal wajib. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Memadukan seluruh perangkat hitung utama buku ini dalam satu prosedur terpadu.</p>
  <h4>Kesalahan umum</h4><p>Pada teleskop jarak 2, hanya menyisakan satu suku awal dan satu suku akhir alih-alih dua suku awal dan dua suku akhir.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil gabungan dengan uji <em>n</em> kecil (<em>n</em> = 1 atau <em>n</em> = 2) serta memastikan kontribusi masing-masing bagian bertanda tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi rumus umum hasil gabungan teleskop-linearitas menggunakan substitusi manual.</p>
  <h4>Poin bahasan</h4><p>Substitusi <em>n</em> = 1 dan <em>n</em> = 2 ke rumus akhir lalu bandingkan dengan suku ke-1 dan jumlah dua suku pertama; uji kewajaran komponen pecahan (biasanya bernilai kecil &lt; <em>c</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus tertutup untuk gabungan <em>S</em>(<em>n</em>) wajib memenuhi <em>S</em>(1) = suku<sub>1</sub> dan <em>S</em>(2) = suku<sub>1</sub> + suku<sub>2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) Periksa bahwa &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> 1/(<em>k</em>(<em>k</em>+1)) = <em>n</em>/(<em>n</em>+1) selalu berada di dalam (0, 1); (2) Periksa bagian linear secara terpisah; (3) Cocokkan nilai <em>S</em>(1) dan <em>S</em>(2).</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Rumus umum contoh subbab C adalah 3<em>n</em>/(<em>n</em>+1) + <em>n</em><sup>2</sup>. Uji <em>n</em> = 1: rumus memberi 3/2 + 1 = 5/2; langsung: 3/2 + (2&minus;1) = 5/2. Uji <em>n</em> = 2: rumus 6/3 + 4 = 6; langsung: 5/2 + (3/6 + 3) = 5/2 + 7/2 = 6. Cocok. <strong>Latihan:</strong> Uji apakah rumus <em>S</em>(<em>n</em>) = 2[1 &minus; 1/(<em>n</em>+1)] + <em>n</em>(<em>n</em>+1)/2 cocok untuk &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> [2/(<em>k</em>(<em>k</em>+1)) + <em>k</em>] pada <em>n</em> = 1 dan <em>n</em> = 2. <strong>Kunci:</strong> Pada <em>n</em> = 1: rumus memberi 2(1/2) + 1 = 2; suku langsung 2/2 + 1 = 2. Pada <em>n</em> = 2: rumus 2(2/3) + 3 = 13/3; suku langsung 2 + (2/6 + 2) = 13/3. Keduanya cocok.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan dilakukan secara numerik pada indeks kecil, tanpa membuktikan dengan induksi matematika formal. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Mengulangi disiplin verifikasi Bab 13, 14, dan 16 dalam konteks ekspresi gabungan.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan pemeriksaan pecahan teleskop dan polinomial sehingga kesalahan kecil tertutup oleh angka polinomial yang besar.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa batas jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan batas ketat bagian teleskop dan bagian linear secara terpisah untuk memagari total jumlah gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan batas bawah dan batas atas untuk penjumlahan campuran tanpa menghitung pecahan penuh.</p>
  <h4>Poin bahasan</h4><p>Batas teleskop positif 0 &lt; &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> 1/(<em>k</em>(<em>k</em>+1)) &lt; 1; sifat aditif ketaksamaan <em>L</em><sub>1</sub> + <em>L</em><sub>2</sub> &le; <em>S</em><sub>1</sub> + <em>S</em><sub>2</sub> &le; <em>U</em><sub>1</sub> + <em>U</em><sub>2</sub>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <em>L</em><sub>1</sub> &le; <em>S</em><sub>1</sub> &le; <em>U</em><sub>1</sub> dan <em>L</em><sub>2</sub> &le; <em>S</em><sub>2</sub> &le; <em>U</em><sub>2</sub>, maka <em>L</em><sub>1</sub> + <em>L</em><sub>2</sub> &le; <em>S</em><sub>1</sub> + <em>S</em><sub>2</sub> &le; <em>U</em><sub>1</sub> + <em>U</em><sub>2</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk &sum;<sub><em>k</em>=1</sub><sup><em>n</em></sup> [<em>c</em>/(<em>k</em>(<em>k</em>+1)) + <em>g</em>(<em>k</em>)] dengan <em>c</em> &gt; 0, bagian teleskop selalu terjepit di (0, <em>c</em>), sehingga totalnya terjepit di antara <em>S</em><sub><em>g</em></sub> dan <em>S</em><sub><em>g</em></sub> + <em>c</em>.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Pada contoh subbab C (&sum;<sub><em>k</em>=1</sub><sup>10</sup> [3/(<em>k</em>(<em>k</em>+1)) + 2<em>k</em> &minus; 1]): bagian linear = 100, bagian teleskop terjepit di (0, 3). Maka total berada di (100, 103). Hasil eksak 1130/11 &approx; 102,73 tepat berada di dalam (100, 103). <strong>Latihan:</strong> Berikan batas interval ketat untuk &sum;<sub><em>k</em>=1</sub><sup>12</sup> [4/(<em>k</em>(<em>k</em>+1)) + 5]. <strong>Kunci:</strong> Bagian konstanta = 12 &times; 5 = 60. Bagian teleskop berada di (0, 4). Maka total wajib berada di (60, 64). Nilai eksaknya 60 + 4(12/13) = 60 + 48/13 &approx; 63,69.</p>
  <h4>Batas Cakupan</h4><p>Batas hanya menggunakan ketaksamaan dasar penjumlahan terbatas tanpa notasi limit <em>n</em> &rarr; &infin;. <strong>Sumber:</strong> Algebrica.org (2026), <em>Telescoping Series</em> (jumlah parsial dan pembatalan indeks).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik batas Bab 16 dengan struktur teleskop di Bab 17 sebagai penutup keterampilan aljabar buku ini.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas atas <em>c</em> pada teleskop ikut tercapai pada <em>n</em> berhingga, padahal selalu strictly lebih kecil dari <em>c</em>.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus total belanja bulanan</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus penutup yang mengintegrasikan pembacaan data harian, penyusunan notasi sigma, perhitungan bertahap, penarikan kesimpulan, dan pencatatan hasil secara teraudit.</p>
  <details>
  <summary><h3>A. Membaca data harian</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan dan mengelompokkan data pengeluaran harian selama satu bulan (30 hari) menjadi beberapa komponen teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membersihkan data belanja harian, mengidentifikasi pola pengeluaran tetap dan bervariasi, serta mengelompokkannya berdasarkan kategori.</p>
  <h4>Poin bahasan</h4><p>Membedakan pengeluaran tetap harian (makan/transport), pengeluaran bertahap mingguan, dan pengeluaran satu kali; memeriksa kelengkapan tanggal 1 sampai 30; memastikan satuan rupiah seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Data harian dimodelkan sebagai barisan terbatas {<em>x</em><sub><em>k</em></sub>}<sub><em>k</em>=1</sub><sup>30</sup>, dengan <em>x</em><sub><em>k</em></sub> menyatakan total belanja pada hari ke-<em>k</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan: (1) Periksa tidak ada tanggal yang terlewat atau tercatat ganda; (2) Pisahkan komponen rutin tetap <em>c</em> dari komponen berpola/insidental <em>v</em><sub><em>k</em></sub>; (3) Tandai hari dengan pengeluaran nol atau lonjakan besar.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Contoh skenario 30 hari: pengeluaran makan rutin Rp35.000/hari, transport kerja Rp15.000 pada 20 hari kerja, dan belanja kebutuhan mingguan (4 kali) dimulai Rp80.000 lalu bertambah Rp10.000 setiap minggu. <strong>Latihan:</strong> Dari skenario tersebut, tuliskan banyaknya suku (<em>n</em>) dan komponen masing-masing kategori belanja. <strong>Kunci:</strong> Makan: <em>n</em> = 30 hari dengan <em>c</em> = Rp35.000. Transport: <em>n</em> = 20 hari dengan <em>c</em> = Rp15.000. Belanja mingguan: <em>n</em> = 4 kali dengan <em>a</em><sub>1</sub> = Rp80.000, <em>d</em> = Rp10.000.</p>
  <h4>Batas Cakupan</h4><p>Kajian kasus hanya memakai penjumlahan terbatas 30 hari tanpa diskon majemuk, pajak bertingkat, atau peramalan statistik. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian materi buku dengan aplikasi nyata pengelolaan anggaran rumah tangga sederhana.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan transport hari kerja dengan 30 hari alih-alih 20 hari kerja, sehingga anggaran menggelembung.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan seluruh kategori pengeluaran harian ke dalam gabungan notasi sigma yang rapi dan mudah diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan total belanja bulanan sebagai jumlah dari beberapa ekspresi sigma terbatas dengan indeks yang jelas.</p>
  <h4>Poin bahasan</h4><p>Penggunaan beberapa indeks berbeda (<em>k</em> untuk harian, <em>j</em> untuk hari kerja, <em>w</em> untuk mingguan); konversi ke satuan ribu rupiah; penerapan sifat linearitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Total belanja bulanan <em>B</em> = &sum;<sub><em>k</em>=1</sub><sup>30</sup> <em>m</em><sub><em>k</em></sub> + &sum;<sub><em>j</em>=1</sub><sup>20</sup> <em>t</em><sub><em>j</em></sub> + &sum;<sub><em>w</em>=1</sub><sup>4</sup> <em>g</em><sub><em>w</em></sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satuan ribu rupiah agar ekspresi tetap bersih, dan tuliskan keterangan satuan secara eksplisit di samping persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Untuk skenario subbab A (dalam ribu rupiah): <em>B</em> = &sum;<sub><em>k</em>=1</sub><sup>30</sup> 35 + &sum;<sub><em>j</em>=1</sub><sup>20</sup> 15 + &sum;<sub><em>w</em>=1</sub><sup>4</sup> [80 + 10(<em>w</em> &minus; 1)]. <strong>Latihan:</strong> Tambahkan satu kategori baru: beli pulsa dan data Rp25.000 tiap 10 hari (tanggal 1, 11, 21). Tuliskan sigma tambahannya dalam ribu rupiah. <strong>Kunci:</strong> Ada 3 kali pembelian, sehingga sigma tambahannya adalah &sum;<sub><em>p</em>=1</sub><sup>3</sup> 25 (dalam ribu rupiah).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemodelan penjumlahan diskret deterministik; tidak melibatkan variabel acak atau probabilitas. <strong>Sumber:</strong> Rosen (2019), <em>Discrete Mathematics and Its Applications</em> (ed. ke-8), Bab 2 §2.4.</p>
  <h4>Keterkaitan</h4><p>Menerapkan notasi sigma majemuk dan linearitas yang dikuasai di bab-bab awal serta Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan seluruh kategori ke dalam satu sigma <em>k</em> = 1 sampai 30 padahal masing-masing kategori memiliki frekuensi berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi setiap komponen sigma secara terpisah lalu menjumlahkannya untuk memperoleh total belanja bulanan eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total belanja bulanan secara akurat dan memeriksa kesesuaian hasil antara dengan batas wajar.</p>
  <h4>Poin bahasan</h4><p>Evaluasi sigma konstanta (<em>n</em> &times; <em>c</em>); evaluasi sigma aritmetika (<em>n</em>(<em>a</em><sub>1</sub> + <em>a</em><sub><em>n</em></sub>)/2); penjumlahan total dan uji batas harian rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat asosiatif penjumlahan terbatas memungkinkan evaluasi dilakukan per kategori lalu dijumlahkan: <em>B</em> = <em>B</em><sub>makan</sub> + <em>B</em><sub>transport</sub> + <em>B</em><sub>mingguan</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap komponen terlebih dahulu, verifikasi tiap subtotal, baru jumlahkan seluruh subtotal untuk memperoleh grand total dan kembalikan ke rupiah penuh.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dari subbab B (ribu rupiah): Makan = 30 &times; 35 = 1.050; Transport = 20 &times; 15 = 300; Mingguan = 4(80 + 110)/2 = 2 &times; 190 = 380. Total <em>B</em> = 1.050 + 300 + 380 = 1.730 ribu, yaitu Rp1.730.000. <strong>Latihan:</strong> Dengan tambahan kategori pulsa subbab B (&sum;<sub><em>p</em>=1</sub><sup>3</sup> 25 ribu), hitung total belanja bulanan baru dan rata-rata per hari (30 hari). <strong>Kunci:</strong> Pulsa = 3 &times; 25 = 75 ribu. Total baru = 1.730 + 75 = 1.805 ribu = Rp1.805.000. Rata-rata harian = Rp1.805.000 / 30 &approx; Rp60.167/hari.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan hanya dilakukan pada rata-rata harian untuk kemudahan baca; total eksak tetap tidak dibulatkan. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keterampilan hitung aritmetika dan konstanta dari Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung suku ke-4 belanja mingguan menjadi 80 + 4(10) = 120 alih-alih 80 + 3(10) = 110.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Menilai hasil total belanja terhadap anggaran bulanan, mengidentifikasi kategori terbesar, dan merumuskan rekomendasi penghematan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menarik kesimpulan finansial yang berbasis angka dari hasil penjumlahan terbatas dan menentukan persentase tiap kategori.</p>
  <h4>Poin bahasan</h4><p>Perbandingan total <em>B</em> terhadap plafon anggaran <em>P</em>; pangsa kategori (subtotal / <em>B</em> &times; 100%); identifikasi komponen penyumbang terbesar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa anggaran adalah <em>P</em> &minus; <em>B</em> (surplus bila &ge; 0, defisit bila &lt; 0). Pangsa kategori <em>i</em> adalah (<em>B</em><sub><em>i</em></sub> / <em>B</em>) &times; 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kesimpulan dalam 3 poin: (1) total belanja &amp; rata-rata harian, (2) selisih terhadap anggaran bulanan, dan (3) kategori terbesar beserta peluang penyesuaian.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Dengan anggaran <em>P</em> = Rp2.000.000 dan total <em>B</em> = Rp1.730.000, terdapat sisa Rp270.000. Kategori terbesar adalah makan (1.050/1.730 &approx; 60,7%), diikuti belanja mingguan (22,0%) dan transport (17,3%). <strong>Latihan:</strong> Jika anggaran bulanan hanya Rp1.750.000 untuk total baru subbab C (Rp1.805.000), berikan kesimpulan status anggaran. <strong>Kunci:</strong> Terjadi defisit sebesar Rp55.000 (Rp1.805.000 &minus; Rp1.750.000). Diperlukan penghematan sekitar Rp1.833/hari atau penyesuaian pada kategori makan/belanja mingguan.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan berfokus pada angka deskriptif anggaran satu bulan tanpa proyeksi investasi. <strong>Sumber:</strong> Levin (2024), <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4), Bab 4.</p>
  <h4>Keterkaitan</h4><p>Memberikan penutup bermakna bagi pembaca bahwa notasi sigma membantu memantau keputusan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase kategori yang sudah dibulatkan tanpa mengecek apakah jumlahnya mendekati 100%.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun laporan ringkas bulanan dalam format tabel teraudit yang siap dibandingkan dengan bulan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendokumentasikan parameter, rumus sigma, subtotal, total akhir, dan hasil uji kewajaran ke dalam satu catatan bersih.</p>
  <h4>Poin bahasan</h4><p>Tabel ringkasan per kategori (frekuensi, rumus sigma, subtotal, persentase); catatan cek batas bawah/atas; arsip tanggal pemeriksaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan akhir sah apabila jumlah seluruh subtotal sama dengan total akhir dan lulus pemeriksaan batas 30 &middot; min &le; <em>B</em> &le; 30 &middot; max (untuk pengeluaran harian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan templat tetap setiap bulan: (1) Periode &amp; satuan, (2) Tabel kategori, (3) Total &amp; sisa anggaran, dan (4) Uji batas kewajaran.</p>
  <h4>Contoh &amp; latihan</h4><p><strong>Contoh:</strong> Ringkasan akhir (ribu rupiah): Makan [30 &times; 35 = 1.050; 60,7%], Transport [20 &times; 15 = 300; 17,3%], Mingguan [4(80+110)/2 = 380; 22,0%]. Total = 1.730 (Rp1.730.000). Cek: 1.050 + 300 + 380 = 1.730, rata-rata harian Rp57.667 berada di antara Rp35.000 dan Rp160.000. <strong>Latihan:</strong> Lengkapi baris tambahan untuk pulsa (Rp75.000) dan verifikasi bahwa jumlah subtotal cocok dengan total baru Rp1.805.000. <strong>Kunci:</strong> Subtotal: 1.050 + 300 + 380 + 75 = 1.805 ribu (Rp1.805.000). Persentase: Makan 58,2%, Transport 16,6%, Mingguan 21,1%, Pulsa 4,2% (total pembulatan 100,1% karena pembulatan ke satu desimal).</p>
  <h4>Batas Cakupan</h4><p>Dokumentasi disajikan dalam tabel teks sederhana; integrasi spreadsheet dibahas di buku lain pada bidang literasi data. <strong>Sumber:</strong> Graham, Knuth, &amp; Patashnik (1994), <em>Concrete Mathematics</em> (ed. ke-2), Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 34 secara utuh dan menjadi rujukan praktis untuk evaluasi bulan-bulan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menyalin subtotal tanpa melakukan penjumlahan silang ulang sehingga kesalahan salin tidak tertangkap.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (ed. ke-2). Addison-Wesley. <a href="https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf">https://seriouscomputerist.atariverse.com/media/pdf/book/Concrete%20Mathematics.pdf</a> (Bab 2: <em>Sums</em>, §2.1–§2.5).</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill. <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a> (Bab 2 §2.4: <em>Sequences and Summations</em>).</li>
  <li>Levin, O. (2024). <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-4). <a href="https://discrete.openmathbooks.org/pdfs/dmoi4.pdf">https://discrete.openmathbooks.org/pdfs/dmoi4.pdf</a> (Bab 4: <em>Arithmetic and Geometric Sequences &amp; Sums</em>).</li>
  <li>Algebrica.org (2026). <em>Telescoping Series</em>. <a href="https://algebrica.org/telescoping-series/">https://algebrica.org/telescoping-series/</a>.</li>
</ul>
