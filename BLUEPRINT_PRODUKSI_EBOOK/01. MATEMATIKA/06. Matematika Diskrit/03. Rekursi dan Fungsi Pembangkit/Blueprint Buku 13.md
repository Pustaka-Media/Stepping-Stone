<h1>Penyelesaian Rekursi: Substitusi dan Metode Penjumlahan</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas penyelesaian relasi rekurensi melalui <strong>metode substitusi berulang</strong> (<em>iteration / back-substitution</em>), <strong>metode penjumlahan</strong> dan <strong>teleskopik</strong>, rekursi pembagian dua (<em>divide-and-conquer</em>), penebakan lalu pemeriksaan dengan nilai awal dan induksi, taksiran laju pertumbuhan, serta kajian kasus pembelahan bakteri. Akar karakteristik untuk kasus homogen menjadi milik <em>Buku 14</em>; penanganan non-homogen lanjut beserta kondisi awal menjadi milik <em>Buku 15</em>; fungsi pembangkit menjadi milik <em>Buku 16</em>.</p>

<p><strong>Konvensi Notasi:</strong> Barisan ditulis $\{a_n\}$ dengan suku awal $a_0$ atau $a_1$; indeks langkah substitusi ditulis $k$; fungsi tambahan ditulis $f(n)$. Penaksiran laju pertumbuhan ditulis memakai notasi deskriptif dan ketaksamaan sederhana.</p>

<p><strong>Daftar Sumber Utama:</strong></p>
<ul>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.), Ch. 8.1–8.3. McGraw-Hill. (<a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">PDF</a>)</li>
  <li>Levin, O. (2021). <em>Discrete Mathematics: An Open Introduction</em> (3rd ed.), §2.4: Solving Recurrence Relations. (<a href="https://discrete.openmathbooks.org/dmoi3/sec_recurrence.html">Web</a>)</li>
  <li>Mathematics LibreTexts (Levin). <em>2.4: Solving Recurrence Relations</em>. (<a href="https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/Discrete_Mathematics_(Levin)/2%3A_Sequences/2.4%3A_Solving_Recurrence_Relations">Web</a>)</li>
  <li>Western Michigan University, CS6310. <em>Solving Recurrence Relations</em>. (<a href="https://cs.wmich.edu/gupta/teaching/cs6310/lectureNotes_cs6310/Solving%20Recurrence%20Relations%20-%20induction,%20expansion,%20characteristic%20roots.pdf">PDF</a>)</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan menyelesaikan rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menjelaskan perbedaan relasi rekurensi dan rumus tertutup (<em>closed-form</em>), peran kondisi awal, serta cara menguji kandidat solusi.</p>
  <details>
  <summary><h3>A. Mencari bentuk tertutup dari relasi rekurensi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan definisi rekursif (bergantung pada suku sebelumnya) dari bentuk tertutup (bergantung langsung pada $n$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tujuan menyelesaikan relasi rekurensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi rekurensi menyatakan $a_n$ memakai $a_{n-1}, a_{n-2}, \dots$.</li>
    <li>Bentuk tertutup memungkinkan menghitung $a_{100}$ tanpa menghitung $a_1 \dots a_{99}$.</li>
    <li>Syarat tunggal: kondisi awal harus diberikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><strong>Bentuk tertutup</strong> (<em>closed formula</em>) adalah rumus eksplisit $a_n = g(n)$ yang memenuhi relasi rekurensi dan kondisi awal untuk seluruh $n \ge n_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi aturan rekurensi, catat kondisi awal $a_0$ atau $a_1$, lalu cari rumus langsung dalam $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 2, a_n = a_{n-1} + 3$ memiliki bentuk tertutup $a_n = 2 + 3n$; nilai $a_{100} = 302$ langsung diperoleh. Latihan: Hitung $a_{50}$ bila $b_0 = 1$ dan $b_n = 2b_{n-1}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan diferensial kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi seluruh Buku 13. (Sumber: Levin 2021, §2.4; Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira relasi rekurensi tanpa kondisi awal sudah memiliki satu solusi unik.</p>
  </details>
  <details>
  <summary><h3>B. Contoh sederhana barisan aritmetika dan geometri</h3></summary>
  <p><strong>Catatan:</strong> Meninjau dua pola paling dasar yang langsung dapat dilihat bentuk tertutupnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis relasi rekurensi dan solusi tertutup untuk barisan aritmetika dan geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aritmetika: $a_n = a_{n-1} + d, a_0 = a \implies a_n = a + nd$.</li>
    <li>Geometri: $a_n = r a_{n-1}, a_0 = a \implies a_n = a r^n$.</li>
    <li>Pergeseran bila mulai dari $a_1$: $a + (n-1)d$ dan $a r^{n-1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan aritmetika memiliki selisih tetap $d$; barisan geometri memiliki rasio tetap $r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $a_n - a_{n-1}$ (cek aritmetika) atau $a_n / a_{n-1}$ (cek geometri).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 5, a_n = a_{n-1} + 4 \implies a_n = 5 + 4(n-1) = 4n + 1$. Latihan: Tuliskan bentuk tertutup untuk $c_0 = 3, c_n = 5c_{n-1}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan awal orde 1.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 2 (substitusi berulang). (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus mulai $a_0$ ($a r^n$) dengan mulai $a_1$ ($a r^{n-1}$).</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil solusi ke dalam relasi dan kondisi awal</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah kandidat rumus $g(n)$ benar-benar memenuhi kedua syarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi tanpa harus tahu cara menemukannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: substitusi $n = n_0$ cocok dengan kondisi awal.</li>
    <li>Cek 2: substitusi $g(n)$ dan $g(n-1)$ ke relasi rekurensi menghasilkan identitas.</li>
    <li>Kegagalan di salah satu cek menggugurkan kandidat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan $a_n = g(n)$ adalah solusi jika dan hanya jika $g(n_0) = a_{n_0}$ dan $g(n)$ memenuhi persamaan rekurensi untuk semua $n > n_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap $a_n$ dengan $g(n)$ dan $a_{n-1}$ dengan $g(n-1)$, lalu sederhanakan ruas kanan hingga sama dengan ruas kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $a_n = 2^n - 1$ pada $a_1 = 1, a_n = 2a_{n-1} + 1$. Cek $n=1$: $2^1-1=1$ (B). Cek relasi: $2(2^{n-1}-1)+1 = 2^n - 2 + 1 = 2^n - 1 = a_n$ (B). Latihan: Uji apakah $a_n = 3n + 1$ memenuhi $a_0 = 1, a_n = a_{n-1} + 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Uji lebih rinci diulas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 dengan Bab 9–10. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $a_0$ dan $a_1$ tanpa menyubstitusikan ke persamaan umum $a_n$.</p>
  </details>
  <details>
  <summary><h3>D. Kapan substitusi atau penjumlahan cocok dipakai</h3></summary>
  <p><strong>Catatan:</strong> Memilih alat sesuai struktur rekurensi (1 suku lalu vs. 2 suku lalu).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan soal ke metode substitusi, penjumlahan, atau buku lanjutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $a_n = a_{n-1} + f(n)$: cocok memakai metode penjumlahan / teleskop.</li>
    <li>Bentuk $a_n = r a_{n-1} + f(n)$ atau $T(n) = a T(n/b) + f(n)$: cocok memakai substitusi berulang.</li>
    <li>Bentuk linear orde 2+ ($a_n = c_1 a_{n-1} + c_2 a_{n-2}$): arahkan ke Buku 14 (akar karakteristik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode di Buku 13 ditentukan oleh koefisien $a_{n-1}$ dan jumlah suku sebelumnya yang muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika koefisien $a_{n-1}$ adalah $1$, langsung pakai penjumlahan/teleskop; bila bukan $1$ atau ada pembagian $n/b$, pakai substitusi berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_n = a_{n-1} + 2n \implies$ penjumlahan. $a_n = 3a_{n-1} + 4 \implies$ substitusi berulang. $F_n = F_{n-1} + F_{n-2} \implies$ Buku 14 (akar karakteristik). Latihan: Klasifikasikan metode terbaik untuk $T(n) = 2T(n/2) + n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Akar karakteristik berada di Buku 14; fungsi pembangkit di Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Peta navigasi seluruh Buku 13–16. (Sumber: LibreTexts Levin §2.4; WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengurai $F_n = F_{n-1} + F_{n-2}$ dengan substitusi panjang (meledak eksponensial!).</p>
  </details>
  <details>
  <summary><h3>E. Menyimpulkan solusi dengan domain yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan solusi akhir beserta syarat rentang $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan solusi lengkap beserta domain keberlakuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sertakan batas $n \ge 0$ atau $n \ge 1$.</li>
    <li>Untuk $T(n/2)$, catat asumsi $n = 2^k$ bila belum dibulatkan.</li>
    <li>Periksa kewajaran nilai pada $n = 0, 1, 2, 3$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan solusi akhir yang lengkap memuat rumus eksplisit dan domain bilangan bulat $n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis: 'Jadi $a_n = \dots$ untuk seluruh bilangan bulat $n \ge n_0$.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solusi $T(1) = 1, T(n) = 2T(n/2) + n$ ditulis $T(n) = n(1 + \log_2 n)$ untuk $n = 2^k$ ($k \ge 0$). Latihan: Cek nilai rumus tersebut untuk $n = 1, 2, 4$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan Bab 7 (*Rekursi pembagian dua*).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 1. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat $n = 2^k$ pada rekursi pembagian dua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Metode substitusi berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik <em>iteration / back-substitution</em>: mengurai $a_n$ ke $a_{n-1}$, lalu $a_{n-2}$, $a_{n-3}$, sampai terlihat pola umum di langkah ke-$k$, lalu menghentikan ekspansi di kondisi awal.</p>
  <details>
  <summary><h3>A. Prinsip substitusi mundur satu demi satu</h3></summary>
  <p><strong>Catatan:</strong> Mengganti suku rekursif terdalam memakai definisi rekurensi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan 3 langkah ekspansi substitusi tanpa salah kurung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis ulang $a_n$ dalam $a_{n-1}$.</li>
    <li>Ganti $a_{n-1}$ dalam kurung dengan ekspresi $a_{n-2}$.</li>
    <li>Sederhanakan secukupnya tanpa menghilangkan struktur pola ($3^2, 3^3$, bukan $9, 27$!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada substitusi mundur (<em>back-substitution</em>), jangan langsung mengalikan semua konstanta agar struktur pangkat $r^k$ tetap terbaca jelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: ekspansi 3 kali $\to$ catat bentuk setelah $k$ langkah $\to$ pilih $k$ agar indeks mencapai kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 2, a_n = 3a_{n-1} + 1$. Langkah 1: $3a_{n-1}+1$. Langkah 2: $3(3a_{n-2}+1)+1 = 3^2 a_{n-2} + 3 + 1$. Langkah 3: $3^3 a_{n-3} + 3^2 + 3 + 1$. Pola $k$ langkah: $3^k a_{n-k} + (3^{k-1}+\dots+1)$. Latihan: Lakukan 3 langkah ekspansi untuk $b_0 = 4, b_n = 2b_{n-1} + 5$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ekspansi satu suku sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.B. (Sumber: Rosen 2019, Ch. 8.1; Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $3 \cdot 3 = 9$ dan $9 \cdot 3 = 27$ terlalu dini sehingga pola $3^k$ menjadi kabur.</p>
  </details>
  <details>
  <summary><h3>B. Menemukan pola umum pada langkah ke-$k$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nomor langkah $k$ dengan pangkat koefisien, indeks tersisa, dan jumlah suku tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ekspresi umum langkah ke-$k$ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pangkat koefisien: $r^k$.</li>
    <li>Indeks tersisa: $a_{n-k}$.</li>
    <li>Deret tambahan: $k$ suku dari $r^0$ hingga $r^{k-1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola substitusi $k$ langkah untuk $a_n = r a_{n-1} + c$ adalah $a_n = r^k a_{n-k} + c \sum_{j=0}^{k-1} r^j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tiga posisi saat $k = 1, 2, 3$: pangkat $r$, indeks $a$, dan suku tertinggi deret tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek $a_n = 4a_{n-1} + 2$ ($a_0 = 1$): di $k$ langkah diperoleh $4^k a_{n-k} + 2(4^{k-1} + \dots + 1)$. Pilih $k = n$ sehingga $a_{n-n} = a_0 = 1$: $a_n = 4^n(1) + 2\frac{4^n - 1}{3} = \frac{5\cdot 4^n - 2}{3}$. Latihan: Cek nilai $a_0, a_1, a_2$ dari rumus itu!</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penghitungan $k$ diulas penuh di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Inti Bab 2 dan Bab 5. (Sumber: LibreTexts Levin §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis batas akhir deret tambahan sebagai $r^k$ alih-alih $r^{k-1}$.</p>
  </details>
  <details>
  <summary><h3>C. Substitusi pada $a_n = r a_{n-1} + f(n)$ dengan $f(n)$ tidak konstan</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus $f(n) = n$ atau $f(n) = 2^n$ dengan tetap membiarkan pola penjumlahan terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspansi $a_n = 2a_{n-1} + n$ hingga menemukan deret dalam $n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ganti $a_{n-1} = 2a_{n-2} + (n-1)$ (hati-hati menggeser $n$ menjadi $n-1$!).</li>
    <li>Ekspansi 3 langkah untuk melihat koefisien masing-masing suku.</li>
    <li>Tulis pola ke-$k$ memakai notasi sigma $\sum$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $f(n)$ bergantung pada $n$, setiap kali $a_{n-j}$ diganti, argumen $f$ juga bergeser menjadi $f(n-j)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tanda kurung tegas di sekitar $(n-1), (n-2), (n-3)$ agar tidak tertukar dengan $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_n = 2a_{n-1} + n$ ($a_0 = 0$): $a_n = 2(2a_{n-2} + n - 1) + n = 2^2 a_{n-2} + 2(n-1) + n = 2^k a_{n-k} + \sum_{j=0}^{k-1} 2^j (n-j)$. Latihan: Ekspansi 3 langkah untuk $c_n = 3c_{n-1} + 2^n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus non-homogen lanjut via solusi homogen + partikular berada di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 5 (*Metode penjumlahan*). (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti $n$ menjadi $n-1$ di suku $f(n)$ saat menyubstitusikan $a_{n-1}$.</p>
  </details>
  <details>
  <summary><h3>D. Substitusi maju (<em>forward substitution</em>) sebagai pembanding</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $a_1, a_2, a_3, a_4$ dari $a_0$ ke depan untuk mengamati pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan substitusi maju dari mundur dan memilih yang lebih jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Maju: $a_0 \to a_1 \to a_2 \to a_3 \to$ tebak $a_n$.</li>
    <li>Mundur: $a_n \to a_{n-1} \to a_{n-2} \to \dots \to a_0$.</li>
    <li>Substitusi maju cocok saat pola angka langsung tampak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi maju menghasilkan urutan nilai dari indeks kecil ke besar; substitusi mundur menurunkan $a_n$ langsung menuju kondisi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila substitusi mundur terasa padat, hitung dulu $a_1, a_2, a_3$ maju untuk mengecek rumus Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = n \cdot a_{n-1}$: maju memberi $a_1 = 1, a_2 = 2, a_3 = 6, a_4 = 24 \implies a_n = n!$. Latihan: Gunakan substitusi maju untuk menebak bentuk tertutup $b_0 = 1, b_n = b_{n-1} + (2n - 1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Digabungkan dengan tabel di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap Bab 2.A–C. (Sumber: WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung yakin pola tebakan maju benar tanpa uji induksi atau substitusi balik.</p>
  </details>
  <details>
  <summary><h3>E. Substitusi koefisien bergantung pada $n$ ($a_n = n \cdot a_{n-1}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola perkalian menurun $n(n-1)(n-2)\cdots 1$ dalam bentuk faktorial atau hasil kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan rekurensi perkalian berpola seperti $a_n = \frac{n}{n-1} a_{n-1}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola faktorial: $a_n = n \cdot a_{n-1} \implies n(n-1)\cdots(n-k+1) a_{n-k}$.</li>
    <li>Pola pecahan mencoret: $a_n = \frac{n+1}{n} a_{n-1} = \frac{n+1}{n}\cdot\frac{n}{n-1} a_{n-2}$.</li>
    <li>Pengamatan penyederhanaan langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi perkalian $a_n = g(n) a_{n-1}$ menghasilkan hasil kali berantai $a_n = a_0 \prod_{j=1}^n g(j)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan 3 faktor pertama berdampingan sebelum menyederhanakan untuk melihat faktor pembilang–penyebut yang saling mencoret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 2, a_n = \frac{n+1}{n} a_{n-1}$ ($n \ge 2$). Ekspansi: $\frac{n+1}{n}\cdot\frac{n}{n-1}\cdots\frac{3}{2} a_1 = \frac{n+1}{2} \cdot 2 = n + 1$. Cek $n=1$: $1+1=2$ (B). Latihan: Selesaikan $b_1 = 3, b_n = \frac{n-1}{n} b_{n-1}$ ($n \ge 2$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan analogi perkalian terhadap Bab 6 (teleskopik).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 2. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis jumlah faktor pada hasil kali menurun dari $n$ sampai $n-k+1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Substitusi pada rekursi berganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara kerja substitusi pada rekursi yang memanggil lebih dari satu submasalah berukuran sama (seperti $T(n) = 2T(n/2) + n$) dan alasan substitusi langsung menjadi rumit pada rekursi dua indeks berbeda ($F_n = F_{n-1} + F_{n-2}$).</p>
  <details>
  <summary><h3>A. Rekursi dua panggilan berukuran sama ($T(n) = 2T(n/2) + c$)</h3></summary>
  <p><strong>Catatan:</strong> Mengurai dua cabang identik menjadi $4T(n/4)$, lalu $8T(n/8)$, hingga $2^k T(n/2^k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan substitusi berulang pada rekursi bercabang seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis $T(n/2) = 2T(n/4) + c$.</li>
    <li>Masukkan ke $T(n) = 2[2T(n/4) + c] + c = 2^2 T(n/4) + 2c + c$.</li>
    <li>Pola $k$ langkah: $2^k T(n/2^k) + c(2^k - 1)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rekursi bercabang seragam $T(n) = a T(n/b) + c$, setiap langkah substitusi mengalikan banyak suku sebelumnya dengan $a$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan tanda kurung $[a T(n/b^2) + c]$ agar faktor $a$ mengalikan seluruh suku di dalam kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(1) = 1, T(n) = 2T(n/2) + 1$ ($n = 2^k$). Pola $k$ langkah: $2^k T(n/2^k) + (2^k - 1)$. Pilih $k = \log_2 n$ ($2^k = n$): $T(n) = n \cdot T(1) + n - 1 = 2n - 1$. Latihan: Selesaikan $T(1) = 3, T(n) = 2T(n/2) + 2$ untuk $n = 2^k$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman khusus pembagian dua diulas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.A dengan analisis algoritma. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan konstanta $+c$ di dalam kurung dengan $2$.</p>
  </details>
  <details>
  <summary><h3>B. Rekursi dua panggilan dengan biaya linier ($T(n) = 2T(n/2) + n$)</h3></summary>
  <p><strong>Catatan:</strong> Rekursi klasik <em>merge sort</em> di mana total biaya setiap level pohon selalu tetap sama ($n$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa setiap level substitusi menambah tepat $+n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Level 0: $n$. Level 1: $2 \cdot (n/2) = n$. Level 2: $4 \cdot (n/4) = n$.</li>
    <li>Setelah $k$ langkah: $2^k T(n/2^k) + k \cdot n$.</li>
    <li>Berhenti di $n/2^k = 1 \implies k = \log_2 n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $T(1) = c_0$ dan $T(n) = 2T(n/2) + n$ ($n = 2^k$), solusi eksaknya adalah $T(n) = c_0 n + n \log_2 n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah biaya tambahan per level sebelum menjumlahkan seluruh $k$ level.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $T(1) = 0, T(n) = 2T(n/2) + n$: pada $n = 8$ ($k=3$), diperoleh $T(8) = 8(0) + 8(3) = 24$. Cek manual: $T(2)=2, T(4)=8, T(8)=2(8)+8=24$ (B). Latihan: Hitung solusi eksak bila $T(1) = 1$ dan $T(n) = 2T(n/2) + 3n$ ($n = 2^k$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Master umum berada di cabang Ilmu Komputer / Rosen Ch. 8.3.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh utama Bab 7 dan Bab 16. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan biaya $n/2$ dengan jumlah panggilan $2$ sehingga salah menulis $+ n/2$ alih-alih $+ n$.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk pohon rekursi sebagai alat bantu visual substitusi</h3></summary>
  <p><strong>Catatan:</strong> Menggambar 3 level pohon panggilan untuk mencegah kesalahan koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi rekursi berganda menjadi tabel jumlah node dan biaya per level.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Level $j$ memiliki $a^j$ node berukuran $n/b^j$.</li>
    <li>Total biaya level $j = a^j \cdot f(n/b^j)$.</li>
    <li>Total biaya = jumlah biaya seluruh level + biaya daun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon rekursi adalah representasi grafis dari substitusi berulang yang memisahkan banyak cabang dari ukuran submasalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 3 kolom: Level ($j$), Banyak Cabang ($a^j$), dan Biaya Level.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $T(n) = 3T(n/2) + n$: level 0 biaya $n$, level 1 biaya $\frac{3}{2}n$, level 2 biaya $\frac{9}{4}n$, sehingga muncul deret geometri naik rasio $\frac{3}{2}$. Latihan: Susun tabel 3 level untuk $T(n) = T(n/2) + n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh pohon biner berada di rumpun Pohon & Graf.</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan Bab 3.A–B. (Sumber: WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung banyak node di level ke-$j$ sebagai $a \cdot j$ alih-alih $a^j$.</p>
  </details>
  <details>
  <summary><h3>D. Kapan substitusi langsung meledak ($F_n = F_{n-1} + F_{n-2}$)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa substitusi pada dua indeks berbeda sulit disederhanakan tanpa metode lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas praktis metode substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$F_n = F_{n-1} + F_{n-2} = 2F_{n-2} + F_{n-3} = 3F_{n-3} + 2F_{n-4} = \dots$.</li>
    <li>Koefisien justru membentuk kembali bilangan Fibonacci sendiri!</li>
    <li>Mengarahkan pembaca ke Buku 14 (akar karakteristik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi langsung efektif pada rekursi orde 1 atau rekursi bercabang seragam; ia tidak efisien untuk rekursi linear homogen orde $\ge 2$ berkoefisien tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika setelah 2–3 kali substitusi muncul lebih dari 2 suku $a_{n-j}$ berbeda sekaligus, berhenti dan pindah ke metode Buku 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $a_n = 5a_{n-1} - 6a_{n-2}$, substitusi menghasilkan $19a_{n-2} - 30a_{n-3}$ yang tidak mudah ditebak polanya. Sebaliknya di Buku 14, persamaan karakteristik $r^2 - 5r + 6 = 0$ langsung memberi $r = 2, 3$. Latihan: Lakukan 2 langkah substitusi pada $F_n = F_{n-1} + F_{n-2}$ dan amati koefisiennya!</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian penuh akar karakteristik berada di <em>Buku 14</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Batas cakupan tegas Buku 13 vs. Buku 14. (Sumber: Levin 2021, §2.4; WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan 10 langkah substitusi manual pada $a_n = a_{n-1} + 6a_{n-2}$.</p>
  </details>
  <details>
  <summary><h3>E. Rekursi dua panggilan dengan langkah $-1$ ($T(n) = 2T(n-1) + 1$)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju pertumbuhan $T(n) = 2T(n-1) + 1$ (eksponensial $2^n$) vs. $T(n) = 2T(n/2) + n$ ($n \log n$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan drastis antara mengurangi $1$ dan membagi $2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$T(n) = 2T(n-1) + 1 \implies 2^n - 1$ (Menara Hanoi!).</li>
    <li>$T(n) = 2T(n/2) + n \implies n \log_2 n$.</li>
    <li>Bandingkan nilai di $n = 16$: $65.535$ vs. $64$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak langkah substitusi untuk ukuran $n - 1$ adalah $n$ (menghasilkan $2^n$), sedangkan untuk $n / 2$ hanya $\log_2 n$ (menghasilkan $n$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah argumen rekursi berkurang ($n - 1$) atau terbagi ($n / 2$) sebelum memperkirakan hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $n = 16$, $2^{16} - 1 = 65.535$ sedangkan $16 \log_2 16 = 64$ — berbeda lebih dari 1.000 kali lipat! Latihan: Hitung perbandingan keduanya pada $n = 32$!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kompleksitas asimtotik lengkap berada di Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 4 dan Bab 16. (Sumber: Rosen 2019, Ch. 8.1; Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $2T(n-1)$ dan $2T(n/2)$ memiliki pertumbuhan serupa karena sama-sama punya pengali $2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menghitung banyak langkah substitusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih ketelitian menentukan tepat nilai $k$ sehingga ekspansi substitusi mendarat di kondisi awal $a_0$, $a_1$, atau $a_{n_0}$.</p>
  <details>
  <summary><h3>A. Menetapkan persamaan pemberhentian dari indeks tersisa</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan $n - k = n_0$ atau $n / b^k = n_0$ untuk mencari $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai $k$ pemberhentian dengan tepat untuk berbagai kondisi awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk $a_{n-k}$ berhenti di $a_0$: $n - k = 0 \implies k = n$.</li>
    <li>Untuk $a_{n-k}$ berhenti di $a_1$: $n - k = 1 \implies k = n - 1$.</li>
    <li>Untuk $a_{n-dk}$ berhenti di $a_0$: $k = n / d$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai langkah pemberhentian $k^*$ adalah solusi dari persamaan $\text{indeks tersisa}(n, k) = n_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menebak $k = n$; selalu tulis persamaan indeks tersisa $= n_0$ lalu selesaikan untuk $k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rekursi $a_3 = 5, a_n = 2a_{n-1} + 1$. Indeks tersisa adalah $n - k$. Tetapkan $n - k = 3 \implies k = n - 3$. Maka $a_n = 2^{n-3}(5) + (2^{n-3}-1) = 6 \cdot 2^{n-3} - 1$. Latihan: Tentukan $k^*$ untuk $a_2 = 4, a_n = a_{n-2} + 3$ (dengan $n$ genap)!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kasus indeks bulat tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.B. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $k = n$ padahal kondisi awalnya adalah $a_1$ atau $a_3$.</p>
  </details>
  <details>
  <summary><h3>B. Mengevaluasi langkah pada rekursi pembagian ($n / b^k = 1$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan logaritma basis $b$ untuk menentukan kedalaman substitusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $k = \log_b n$ dan menyubstitusikan kembali $b^k = n$ dengan bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$n / b^k = 1 \implies b^k = n \implies k = \log_b n$.</li>
    <li>Jika berhenti di $T(c)$ ($c \ge 1$): $n/b^k = c \implies k = \log_b(n/c)$.</li>
    <li>Identitas berguna: $a^{\log_b n} = n^{\log_b a}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada rekursi pembagian $b$, kedalaman substitusi tumbuh logaritmik: $k = \log_b n$ untuk $n = b^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menemukan $k = \log_b n$, ganti setiap $b^k$ kembali menjadi $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $T(1) = 2, T(n) = 4T(n/2) + c$, $k = \log_2 n$. Suku daun $4^k T(1) = 4^{\log_2 n} \cdot 2 = n^{\log_2 4} \cdot 2 = 2n^2$. Latihan: Hitung $3^{\log_3 n}$ dan $9^{\log_3 n}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pendalaman penuh di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 7 dan Bab 16. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $a^{\log_b n} = n^{\log_b a}$, bukan $a \cdot n$.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung banyak suku pada deret sisa ($k$ vs. $k+1$)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan <em>off-by-one</em> saat menghitung jumlah suku tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tepat banyak suku pada penjumlahan dari $j = 0$ sampai $j = k - 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\sum_{j=0}^{k-1} 1 = k$ suku (bukan $k - 1$!).</li>
    <li>$\sum_{j=0}^{k} 1 = k + 1$ suku.</li>
    <li>Uji cepat dengan $k = 1$ dan $k = 2$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak bilangan bulat dari $p$ sampai $q$ inklusif selalu $q - p + 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek ujung batas: saat $k = 1$ (1 kali substitusi), deret tambahan harus memuat tepat $1$ suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $a_n = a_{n-k} + \sum_{j=0}^{k-1} d$, saat $k = 1$ batas atas adalah $0$ sehingga ada $0 - 0 + 1 = 1$ suku ($d$). Untuk $a_1$ ($k = n - 1$), banyak suku adalah $n - 1$. Latihan: Berapa banyak suku pada $\sum_{j=2}^{n-1} j$?</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pencegahan galat indeks.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada Bab 5. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\sum_{j=0}^{k-1} c = (k-1)c$ alih-alih $k c$.</p>
  </details>
  <details>
  <summary><h3>D. Kasus langkah loncatan $d > 1$ ($a_n = a_{n-2} + f(n)$)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan indeks genap ($a_0$ sebagai dasar) dan indeks ganjil ($a_1$ sebagai dasar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah langkah $k$ untuk barisan genap dan barisan ganjil secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk $n = 2k$ genap: $a_{2k}$ berhenti di $a_0$ setelah $k = n/2$ langkah.</li>
    <li>Untuk $n = 2k+1$ ganjil: $a_{2k+1}$ berhenti di $a_1$ setelah $k = (n-1)/2$ langkah.</li>
    <li>Solusi akhir ditulis dalam dua cabang ($n$ genap dan $n$ ganjil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi loncatan $d = 2$ memerlukan dua kondisi awal ($a_0$ dan $a_1$) agar seluruh bilangan bulat tak negatif terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan kasus $n = 2k$ dahulu, lalu ulangi untuk $n = 2k + 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_1 = 3, a_n = a_{n-2} + 2$. Genap ($n=2k$): $a_{2k} = 1 + 2k = n + 1$. Ganjil ($n=2k+1$): $a_{2k+1} = 3 + 2k = n + 2$. Latihan: Selesaikan $b_0 = 0, b_1 = 1, b_n = b_{n-2} + 4$!</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus orde 2 campur ($a_{n-1}$ dan $a_{n-2}$) ada di Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.A. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghentikan $a_n = a_{n-2} + 2$ di $a_0$ saat $n = 5$ (indeks melompati $0$ ke $-1$!).</p>
  </details>
  <details>
  <summary><h3>E. Uji konsistensi nilai $k$ pada dua kasus uji kecil</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi rumus langkah ke-$k$ pada $k = 1$ dan $k = 2$ sebelum menyubstitusikan $k^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap kesalahan <em>off-by-one</em> lebih awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukkan $k = 1$ ke rumus umum: wajib kembali ke definisi rekurensi asli.</li>
    <li>Masukkan $k = 2$: wajib identik dengan hasil substitusi ke-2.</li>
    <li>Baru masukkan $k = k^*$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus pola langkah ke-$k$ valid hanya jika akurat pada $k = 0$ (identitas $a_n = a_n$), $k = 1$, dan $k = 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $k = 0$ sebagai uji cepat: seluruh koefisien depan harus $1$ dan deret tambahan harus bernilai $0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rumus $3^k a_{n-k} + \frac{3^k - 1}{2}$, cek $k=0$: $1\cdot a_n + 0 = a_n$ (B); cek $k=1$: $3a_{n-1} + 1$ (B). Baru aman memasukkan $k = n$! Latihan: Uji $k = 0, 1, 2$ pada $2^k a_{n-k} + 5(2^k - 1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik kontrol mutu perhitungan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dan Bab 10. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyubstitusikan $k^*$ langsung tanpa mengecek rumus ke-$k$ di $k = 0$ atau $k = 1$.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan peta pemberhentian substitusi</h3></summary>
  <p><strong>Catatan:</strong> Tabel cepat nilai $k^*$ untuk 4 pola rekurensi utama di Buku 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk pola $k^*$ dengan cepat saat mengerjakan latihan Bab 12–13.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$a_{n-k}$ di $a_0 \implies k^* = n$.</li>
    <li>$a_{n-k}$ di $a_1 \implies k^* = n-1$.</li>
    <li>$a_{n-dk}$ di $a_0 \implies k^* = n/d$. $T(n/b^k)$ di $T(1) \implies k^* = \log_b n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketepatan menentukan $k^*$ menentukan akurasi seluruh hasil akhir substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai pola rekurensi lebih dahulu lalu ambil $k^*$ yang bersesuaian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 7, a_n = 3a_{n-1} - 4 \implies k^* = n - 1$, hasil $3^{n-1}(7) - 4\frac{3^{n-1}-1}{2} = 5\cdot 3^{n-1} + 2$. Latihan: Tentukan $k^*$ untuk $T(2) = 1, T(n) = 2T(n/2) + n$ ($n = 2^m$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat Bab 5–7 dan Bab 12. (Sumber: Rosen 2019, Ch. 8.1; Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan indeks $a_1$ dengan rumus pemberhentian $a_0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metode penjumlahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyelesaian rekurensi $a_n = a_{n-1} + f(n)$ melalui rumus penjumlahan baku ($\sum 1, \sum j, \sum j^2, \sum r^j$).</p>
  <details>
  <summary><h3>A. Bentuk baku $a_n = a_{n-1} + f(n)$ menjadi $a_0 + \sum_{j=1}^n f(j)$</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekurensi selisih satu langkah langsung menjadi jumlah deret hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi rekurensi aditif menjadi notasi sigma yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis $a_n = a_0 + \sum_{j=1}^n f(j)$ (bila awal $a_0$).</li>
    <li>Tulis $a_n = a_1 + \sum_{j=2}^n f(j)$ (bila awal $a_1$).</li>
    <li>Gunakan indeks dummy $j$ agar berbeda dari $n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap rekurensi $a_n = a_{n-1} + f(n)$, nilai $a_n$ sama dengan nilai awal ditambah seluruh selisih $f(j)$ hingga $n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi kondisi awal ($a_0$ atau $a_1$), lalu mulai batas bawah sigma satu angka di atas indeks awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 4, a_n = a_{n-1} + n \implies a_n = 4 + \sum_{j=1}^n j = 4 + \frac{n(n+1)}{2}$. Cek $n=0 \to 4, n=1 \to 5, n=2 \to 7$ (B). Latihan: Tuliskan sigma untuk $b_1 = 3, b_n = b_{n-1} + 2n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya jumlah hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.D dan Bab 4.C. (Sumber: Levin 2021, §2.4; LibreTexts Levin §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai batas bawah sigma di $j = 0$ padahal kondisi awal sudah di $a_0$.</p>
  </details>
  <details>
  <summary><h3>B. Rekurensi dengan tambahan linear ($f(n) = c n + d$)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sigma menggunakan $\sum_{j=1}^n j = \frac{n(n+1)}{2}$ dan $\sum_{j=1}^n 1 = n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus kuadrat tertutup dari rekurensi selisih linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecah $\sum_{j=1}^n (cj + d) = c\sum_{j=1}^n j + d\sum_{j=1}^n 1$.</li>
    <li>Substitusikan $\frac{n(n+1)}{2}$ dan $n$.</li>
    <li>Sederhanakan dan uji $n = 0, 1, 2$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi dengan penambahan linear $a_n - a_{n-1} = cn + d$ selalu menghasilkan solusi tertutup polinomial kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik konstanta $c$ dan $d$ keluar dari tanda sigma sebelum mengganti rumus baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = a_{n-1} + (2n + 3)$. Maka $a_n = 1 + 2\frac{n(n+1)}{2} + 3n = n^2 + 4n + 1$. Cek: $a_0=1, a_1=6, a_2=13$ (cocok: $1+5=6, 6+7=13$). Latihan: Selesaikan $b_0 = 2, b_n = b_{n-1} + (4n - 1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai metode akar karakteristik.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan rumus jumlah dari Buku 18 Logika Matematika. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis $\sum_{j=1}^n d = d$ alih-alih $d \cdot n$.</p>
  </details>
  <details>
  <summary><h3>C. Rekurensi dengan tambahan kuadrat ($f(n) = n^2$)</h3></summary>
  <p><strong>Catatan:</strong> Memakai rumus $\sum_{j=1}^n j^2 = \frac{n(n+1)(2n+1)}{6}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi kubik dari rekurensi selisih kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$a_n = a_0 + \frac{n(n+1)(2n+1)}{6}$.</li>
    <li>Kombinasi $f(n) = n^2 + n$.</li>
    <li>Verifikasi nilai awal $n = 0, 1, 2, 3$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kuadrat ($n^2$) menaikkan derajat solusi tertutup satu tingkat menjadi polinomial berderajat tiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan suku kuadrat, linear, dan konstanta ke dalam tiga sigma terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 0, a_n = a_{n-1} + n^2 \implies a_n = \frac{n(n+1)(2n+1)}{6}$. Cek $n=3$: $0+1+4+9 = 14$ dan $\frac{3\cdot 4\cdot 7}{6} = 14$ (B). Latihan: Selesaikan $b_1 = 1, b_n = b_{n-1} + (n^2 - 1)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya hingga pangkat 2–3.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.B. (Sumber: Rosen 2019, Ch. 2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk $a_1$, suku $j=1$ sudah masuk di $a_1$ sehingga sigma dimulai dari $j=2$.</p>
  </details>
  <details>
  <summary><h3>D. Rekurensi dengan tambahan eksponensial ($f(n) = r^n$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus deret geometri hingga $\sum_{j=1}^n r^j = \frac{r(r^n - 1)}{r - 1}$ ($r \neq 1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung solusi tertutup ketika $a_n - a_{n-1} = r^n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hati-hati batas bawah: $\sum_{j=1}^n r^j = \frac{r^{n+1} - r}{r - 1}$ (beda dengan $\sum_{j=0}^n$!).</li>
    <li>Kombinasi $a_0 + \frac{r^{n+1}-r}{r-1}$.</li>
    <li>Uji cepat $n = 0, 1, 2$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus deret geometri: $\sum_{j=p}^q r^j = \frac{r^p - r^{q+1}}{1 - r}$ untuk $r \neq 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah batas bawah sigma adalah $j = 0$ atau $j = 1$ sebelum menyalin rumus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = a_{n-1} + 2^n \implies a_n = 1 + \sum_{j=1}^n 2^j = 1 + (2^{n+1} - 2) = 2^{n+1} - 1$. Cek: $a_0=1, a_1=3, a_2=7$ (B). Latihan: Selesaikan $b_0 = 2, b_n = b_{n-1} + 3^n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus $r$ muncul juga sebagai koefisien $a_{n-1}$ diulas di Bab 2 dan Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret geometri ke rekurensi. (Sumber: Rosen 2019, Ch. 2.4; Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $\sum_{j=0}^n 2^j = 2^{n+1}-1$ saat sigma sebenarnya mulai dari $j = 1$.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah rekurensi $a_n = r a_{n-1} + f(n)$ agar dapat dijumlahkan</h3></summary>
  <p><strong>Catatan:</strong> Trik membagi kedua sisi dengan $r^n$ (faktor pengali/pembagi) sehingga berubah menjadi selisih murni!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah rekurensi berkoefisien $r$ menjadi bentuk penjumlahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi $a_n = r a_{n-1} + f(n)$ oleh $r^n$: $\frac{a_n}{r^n} = \frac{a_{n-1}}{r^{n-1}} + \frac{f(n)}{r^n}$.</li>
    <li>Definisikan barisan baru $b_n = \frac{a_n}{r^n}$.</li>
    <li>Jumlahkan $b_n = b_0 + \sum_{j=1}^n \frac{f(j)}{r^j}$, lalu kalikan kembali dengan $r^n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi $b_n = a_n / r^n$ ($r \neq 0$) mengubah setiap rekurensi linear orde 1 menjadi rekurensi penjumlahan murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi seluruh persamaan dengan $r^n$, selesaikan untuk $b_n$, lalu kembalikan $a_n = r^n b_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = 2a_{n-1} + 2^n$. Bagi $2^n$: $\frac{a_n}{2^n} = \frac{a_{n-1}}{2^{n-1}} + 1$. Jadi $b_n = b_0 + n = 1 + n$, sehingga $a_n = (n + 1)2^n$! Cek: $a_0=1, a_1=4, a_2=12$ (B). Latihan: Gunakan trik pembagian $3^n$ untuk $c_0 = 2, c_n = 3c_{n-1} + 3^n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Jembatan elegan menuju Bab 6 (*Penjumlahan teleskop*).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5. (Sumber: Rosen 2019, Ch. 8.1; WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kembali $b_n$ dengan $r^n$ pada langkah terakhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Penjumlahan teleskop</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik <strong>teleskopik</strong>: menulis ulang rekurensi sebagai $a_n - a_{n-1} = f(n)$, menjajarkan baris $j = 1 \dots n$, lalu mencoret seluruh suku tengah yang saling meniadakan.</p>
  <details>
  <summary><h3>A. Mekanisme saling mencoret pada penjumlahan teleskop</h3></summary>
  <p><strong>Catatan:</strong> Menjajarkan $a_1 - a_0, a_2 - a_1, \dots, a_n - a_{n-1}$ sehingga hanya tersisa $a_n - a_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penjumlahan teleskop secara visual dan akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis ulang menjadi $a_j - a_{j-1} = f(j)$.</li>
    <li>Jumlahkan dari $j = 1$ sampai $j = n$.</li>
    <li>Ruas kiri selalu mencoret menjadi $a_n - a_0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat teleskopik: $\sum_{j=1}^n (a_j - a_{j-1}) = a_n - a_0$ karena setiap $+a_j$ ($1 \le j \le n-1$) dicoret oleh $-a_j$ di baris berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 3 baris pertama dan 2 baris terakhir secara vertikal agar pencoretan diagonal terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 4, a_n - a_{n-1} = n$. Baris: $(a_1-a_0)=1, (a_2-a_1)=2, \dots, (a_n-a_{n-1})=n$. Dijumlahkan: $a_n - a_0 = \sum_{j=1}^n j = \frac{n(n+1)}{2} \implies a_n = 4 + \frac{n(n+1)}{2}$. Latihan: Selesaikan $b_0 = 10, b_n = b_{n-1} + 2n$ dengan menumpuk baris teleskop!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila koefisien $a_{n-1}$ adalah $1$.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung merujuk contoh Levin §2.4. (Sumber: Levin 2021, §2.4; LibreTexts Levin §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai teleskop langsung pada $a_n = 3a_{n-1} + 2$ tanpa membaginya dengan $3^n$ dulu.</p>
  </details>
  <details>
  <summary><h3>B. Teleskop dengan pecahan parsial ($f(n) = \frac{1}{n(n+1)}$)</h3></summary>
  <p><strong>Catatan:</strong> Memecah $\frac{1}{j(j+1)} = \frac{1}{j} - \frac{1}{j+1}$ agar ruas kanan juga ikut berteleskop!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan rekurensi pecahan dengan teleskop ganda di kedua ruas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas: $\frac{1}{j(j+1)} = \frac{1}{j} - \frac{1}{j+1}$.</li>
    <li>Ruas kiri menjadi $a_n - a_0$; ruas kanan menjadi $1 - \frac{1}{n+1} = \frac{n}{n+1}$.</li>
    <li>Contoh serupa: $\frac{1}{j(j+2)} = \frac{1}{2}(\frac{1}{j} - \frac{1}{j+2})$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teleskop ganda terjadi ketika baik ruas kiri ($a_j - a_{j-1}$) maupun ruas kanan ($g(j) - g(j+1)$) saling mencoret suku tengah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan penyebut $f(j)$ lalu pecah menjadi selisih dua pecahan sederhana sebelum menjumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = a_{n-1} + \frac{1}{n(n+1)}$. Jumlahkan $j=1..n$: $a_n - 1 = (1-\frac{1}{2}) + (\frac{1}{2}-\frac{1}{3}) + \dots + (\frac{1}{n}-\frac{1}{n+1}) = 1 - \frac{1}{n+1} \implies a_n = 2 - \frac{1}{n+1}$. Latihan: Selesaikan $b_0 = 0, b_n = b_{n-1} + \frac{1}{(2n-1)(2n+1)}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pecahan parsial umum berada di cabang Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.A. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor pengali $\frac{1}{2}$ ketika memecah $\frac{1}{j(j+2)}$.</p>
  </details>
  <details>
  <summary><h3>C. Kapan teleskop gagal tanpa faktor penyesuai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tegas mengapa $a_n - 3a_{n-1} = 2$ tidak langsung berteleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketidakcocokan koefisien dan memperbaikinya memakai trik pembagian $r^n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $(a_2 - 3a_1) + (a_1 - 3a_0)$ tersisa $-2a_1 \neq 0$.</li>
    <li>Syarat teleskop langsung: koefisien $a_j$ dan $-a_{j-1}$ wajib bernilai sama ($1$ dan $-1$).</li>
    <li>Perbaikan: bagi dengan $3^j$ agar menjadi $\frac{a_j}{3^j} - \frac{a_{j-1}}{3^{j-1}} = \frac{2}{3^j}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teleskop langsung gagal bila koefisien $a_{n-1} \neq 1$; ia baru bekerja sesudah dinormalkan dengan membagi oleh $r^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek koefisien $a_{n-1}$ sebelum menjumlahkan: jika $\neq 1$, bagi seluruh persamaan oleh $r^n$ lebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = 3a_{n-1} + 2$. Bagi $3^j$: $\frac{a_j}{3^j} - \frac{a_{j-1}}{3^{j-1}} = \frac{2}{3^j}$. Jumlahkan $j=1..n$: $\frac{a_n}{3^n} - 1 = 2\sum_{j=1}^n \frac{1}{3^j} = 1 - \frac{1}{3^n} \implies a_n = 2\cdot 3^n - 1$! Latihan: Cek nilai $a_0, a_1, a_2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan kembali Bab 5.E dengan Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Peringatan langsung Levin §2.4. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mencoret $a_1$ dan $-3a_1$ seolah keduanya sama dengan nol.</p>
  </details>
  <details>
  <summary><h3>D. Teleskop perkalian (hasil kali saling mencoret)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas ide teleskop ke produk $\prod_{j=1}^n \frac{a_j}{a_{j-1}} = \frac{a_n}{a_0}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan rekurensi rasio berpola dengan pencoretan diagonal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis ulang menjadi $\frac{a_j}{a_{j-1}} = g(j)$.</li>
    <li>Kalikan seluruh baris $j = 1 \dots n$.</li>
    <li>Ruas kiri selalu mencoret menjadi $\frac{a_n}{a_0}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain tak nol ($a_j \neq 0$), berlaku $\prod_{j=1}^n \frac{a_j}{a_{j-1}} = \frac{a_n}{a_0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun pecahan sejajar vertikal agar pembilang dan penyebut diagonal jelas saling mencoret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 1, a_n = \frac{n}{n-1} a_{n-1}$ ($n \ge 2$). Kalikan $j=2..n$: $\frac{a_n}{a_1} = \frac{2}{1}\cdot\frac{3}{2}\cdots\frac{n}{n-1} = n \implies a_n = n$. Latihan: Selesaikan $b_1 = 4, b_n = \frac{n+1}{n-1} b_{n-1}$ ($n \ge 2$, hati-hati tersisa 2 suku ujung!)!</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat $a_j \neq 0$ wajib terjaga.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan Bab 2.E dan Bab 6.A. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret suku dengan selisih indeks $2$ seolah hanya tersisa 1 suku ujung.</p>
  </details>
  <details>
  <summary><h3>E. Teleskop selisih loncatan dua ($a_j - a_{j-2}$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa teleskop lompat dua menyisakan dua suku awal ($a_0$ atau $a_1$) sesuai paritas $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan indeks genap dan ganjil pada penjumlahan teleskop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlahkan hanya $j = 2, 4, \dots, 2k$ untuk $a_{2k} - a_0$.</li>
    <li>Jumlahkan hanya $j = 3, 5, \dots, 2k+1$ untuk $a_{2k+1} - a_1$.</li>
    <li>Tulis solusi dalam dua cabang paritas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan teleskop lompat dua hanya mencoret suku-suku berjarak $2$ (genap dengan genap, ganjil dengan ganjil).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan deret menjadi dua tabel paritas sebelum menjumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 0, a_1 = 1, a_n - a_{n-2} = 2n$. Genap ($n=2k$): $a_{2k} = \sum_{i=1}^k 4i = 2k(k+1) = \frac{n(n+2)}{2}$. Latihan: Turunkan rumus cabang ganjil $a_{2k+1}$ dari $a_1 = 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 6 sebelum masuk rekursi pembagian dua.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.D. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh $j = 1..n$ lalu mengira semua suku tengah saling mencoret.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Rekursi pembagian dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas rekursi pembagian dua $T(n) = a T(n/2) + f(n)$ untuk $n = 2^k$: pencarian biner ($T(n/2)+c$), pengurutan gabung ($2T(n/2)+n$), serta penggantian variabel $m = \log_2 n$.</p>
  <details>
  <summary><h3>A. Pencarian biner ($T(n) = T(n/2) + c$)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan rekursi berkoefisien $a = 1$ dan biaya konstan menjadi solusi logaritmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi $T(n) = T(1) + c \log_2 n$ untuk $n = 2^k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi: $T(n/2) + c = T(n/4) + 2c = \dots = T(n/2^k) + kc$.</li>
    <li>Berhenti di $n/2^k = 1 \implies k = \log_2 n$.</li>
    <li>Solusi: $T(n) = T(1) + c \log_2 n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $T(n) = T(n/2) + c$ ($n = 2^k$), setiap langkah memangkas ukuran menjadi separuh dengan biaya tetap $c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat koefisien $1$ di depan $T(n/2)$, hitung banyak langkah $k = \log_2 n$, lalu kalikan dengan $c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $T(1) = 1$ dan $T(n) = T(n/2) + 2$, maka untuk $n = 16$ ($k = 4$), $T(16) = 1 + 2(4) = 9$. Latihan: Hitung $T(32)$ dan tulis rumus tertutupnya untuk $n = 2^k$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus $n$ bukan pangkat dua (lantai/atap).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.A dan Bab 4.B. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis jumlah langkah sebagai $n/2$ alih-alih $\log_2 n$.</p>
  </details>
  <details>
  <summary><h3>B. Rekursi satu panggilan dengan biaya linear ($T(n) = T(n/2) + n$)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan deret geometri menurun $n + n/2 + n/4 + \dots + 2$ yang jumlahnya tetap $\approx 2n$!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan biaya menurun dengan rasio $\frac{1}{2}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi: $n + \frac{n}{2} + \frac{n}{4} + \dots + \frac{n}{2^{k-1}} + T(1)$.</li>
    <li>Deret geometri: $n(2 - \frac{2}{n}) = 2n - 2$.</li>
    <li>Pelajaran utama: suku terbesar ($n$) mendominasi total biaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah deret $\sum_{j=0}^{k-1} \frac{n}{2^j} = n \cdot \frac{1 - (1/2)^k}{1 - 1/2} = 2n\left(1 - \frac{1}{n}\right) = 2n - 2$ untuk $n = 2^k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik keluar $n$ dari deret geometri menurun lalu terapkan rumus rasio $r = \frac{1}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(1) = 1, T(n) = T(n/2) + n$. Untuk $n = 8$: $8 + 4 + 2 + 1 = 15 = 2(8) - 1$. Latihan: Turunkan rumus eksak untuk $T(1) = 0, T(n) = T(n/2) + n$ ($n = 2^k$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Master penuh berada di cabang Ilmu Komputer / Rosen Ch. 8.3.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan kontras Bab 7.A. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira biaya total menjadi $n \log_2 n$ karena ada $\log_2 n$ langkah.</p>
  </details>
  <details>
  <summary><h3>C. Rekursi dua panggilan dengan biaya konstan ($T(n) = 2T(n/2) + c$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa deret geometri naik $c(1 + 2 + \dots + 2^{k-1}) = c(n - 1)$ menghasilkan pertumbuhan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi linear $T(n) = (T(1) + c)n - c$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya level $j$: $2^j c$.</li>
    <li>Jumlah level $0..k-1$: $c(2^k - 1) = c(n - 1)$.</li>
    <li>Tambahkan biaya daun $2^k T(1) = n T(1)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $T(n) = 2T(n/2) + c$ ($n = 2^k$), biaya daun dan jumlah seluruh biaya dalam sama-sama sebanding dengan $n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $k = \log_2 n$ sehingga $2^k = n$ tepat di langkah akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(1) = 1, T(n) = 2T(n/2) + 1 \implies T(n) = 2n - 1$. Cek $n=4$: $T(2)=3, T(4)=2(3)+1=7 = 2(4)-1$ (B). Latihan: Selesaikan $T(1) = 2, T(n) = 2T(n/2) + 3$ ($n = 2^k$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Melengkapi Bab 3.A dan Bab 7.A–B.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber: Rosen 2019, Ch. 8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti $2^k$ menjadi $n$ pada hasil akhir.</p>
  </details>
  <details>
  <summary><h3>D. Substitusi ganti variabel $n = 2^k$ ($S(k) = T(2^k)$)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekursi pembagian dua menjadi rekursi langkah $-1$ biasa $S(k) = a S(k-1) + f(2^k)$!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan transformasi $n = 2^k$ untuk menyederhanakan rekursi pembagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan $n = 2^k$ dan $S(k) = T(2^k)$.</li>
    <li>Ubah $T(n/2)$ menjadi $T(2^{k-1}) = S(k-1)$.</li>
    <li>Selesaikan $S(k)$ dengan metode Bab 2/5/6, lalu substitusi balik $k = \log_2 n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan variabel $S(k) = T(2^k)$ mengubah setiap rekursi pembagian dua $T(n) = a T(n/2) + f(n)$ menjadi rekurensi linier orde 1 dalam $k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $n = 2^k$, selesaikan untuk $S(k)$ dengan $S(0) = T(1)$, lalu kembalikan $k = \log_2 n$ dan $2^k = n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(1) = 1, T(n) = 2T(n/2) + n$. Ganti $n = 2^k$: $S(k) = 2S(k-1) + 2^k, S(0) = 1$. Pakai Bab 5.E: $S(k) = (k + 1)2^k \implies T(n) = (1 + \log_2 n)n$! Latihan: Gunakan ganti variabel $n = 2^k$ untuk $T(1) = 0, T(n) = 4T(n/2) + n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik sangat kuat untuk rekursi pembagian sempurna.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.E dengan Bab 7. (Sumber: Rosen 2019, Ch. 8.3; WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti kembali $S(k)$ menjadi fungsi dalam $n$ pada baris kesimpulan.</p>
  </details>
  <details>
  <summary><h3>E. Membaca perilaku saat $n$ bukan pangkat dua (gambaran singkat)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa pembulatan $n = 2^k$ memberi batas bawah/atas yang aman bagi fungsi monoton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengapit nilai $T(n)$ di antara $T(2^k)$ dan $T(2^{k+1})$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari $k$ sehingga $2^k \le n < 2^{k+1}$.</li>
    <li>Jika $T$ tak turun, maka $T(2^k) \le T(n) \le T(2^{k+1})$.</li>
    <li>Kesimpulan: laju pertumbuhan tetap sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rekursi fungsi monoton tak turun, solusi eksak pada $n = 2^k$ otomatis menentukan orde laju pertumbuhan bagi seluruh $n \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Apit $n$ oleh dua pangkat dua terdekat untuk menaksir nilai $T(10)$ atau $T(100)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pencarian biner $T(n) = T(\lfloor n/2 \rfloor) + 1$ ($T(1) = 1$), $T(8) = 4$ dan $T(16) = 5$, sehingga untuk $n = 10$ berlaku $4 \le T(10) \le 5$ (tepatnya $T(10) = 4$). Latihan: Apit nilai $T(20)$ untuk $T(n) = T(\lfloor n/2 \rfloor) + 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis ketat pembulatan lantai/atap berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 7. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus $\log_2 10$ bulat tanpa pembulatan atau pengapitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Substitusi dengan tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih mengorganisasi substitusi berulang ke dalam tabel terstruktur (kolom langkah $k$, ekspresi tersisa, suku tambahan, dan bentuk terfaktor) agar kesalahan aljabar langsung terlihat.</p>
  <details>
  <summary><h3>A. Merancang tabel 4 kolom untuk substitusi berulang</h3></summary>
  <p><strong>Catatan:</strong> Mencegah ekspresi aljabar melebar ke kanan tanpa terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel substitusi untuk $k = 0, 1, 2, 3$ lalu menuliskan baris umum $k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom 1: langkah $k$.</li>
    <li>Kolom 2: koefisien dan suku rekursif ($r^k a_{n-k}$).</li>
    <li>Kolom 3: akumulasi suku tambahan.</li>
    <li>Kolom 4: bentuk sigma ringkas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel substitusi memisahkan komponen homogen ($r^k a_{n-k}$) dari komponen tambahan ($\sum$) sehingga keduanya mudah diperiksa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi baris $k = 0$ dulu ($1 \cdot a_n$, tambahan $0$), lalu isi $k = 1, 2, 3$, baru rumuskan baris $k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_n = 2a_{n-1} + 3$. $k=0$: $2^0 a_n | 0$. $k=1$: $2^1 a_{n-1} | 3$. $k=2$: $2^2 a_{n-2} | 3(2+1)$. $k=3$: $2^3 a_{n-3} | 3(2^2+2+1)$. Baris $k$: $2^k a_{n-k} | 3(2^k-1)$. Latihan: Buat tabel 4 kolom untuk $b_n = 5b_{n-1} - 4$!</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis untuk rekurensi orde 1.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2.A–B. (Sumber: WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuliskan baris $k$ tanpa mengisi baris $k = 0, 1, 2$.</p>
  </details>
  <details>
  <summary><h3>B. Tabel untuk melacak pergeseran $f(n - j)$</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah tanda atau salah indeks saat $f(n)$ bukan konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel substitusi rapi untuk $a_n = 3a_{n-1} + n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris $k=1$: $3 a_{n-1} + n$.</li>
    <li>Baris $k=2$: $3^2 a_{n-2} + 3(n-1) + n$.</li>
    <li>Baris $k=3$: $3^3 a_{n-3} + 3^2(n-2) + 3(n-1) + n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di setiap baris baru, seluruh koefisien tambahan lama dikali $r$, lalu ditambah satu suku baru $f(n - k + 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jumlah indeks pengurang + pangkat $r$ pada tiap suku tambahan (selalu konstan!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $a_n = 3a_{n-1} + n$, tiap suku tambahan berbentuk $3^j(n - j)$ dengan $j = 0, 1, \dots, k-1$. Latihan: Lengkapi baris $k = 4$ untuk $a_n = 3a_{n-1} + n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari salah indeks di Bab 2.C.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 17 (*Gabungan substitusi dan tabel*). (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan suku tambahan lama dengan $r$ saat turun satu baris.</p>
  </details>
  <details>
  <summary><h3>C. Tabel nilai numerik maju ($n, a_n, \Delta a_n, \Delta^2 a_n$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tabel selisih berurutan untuk mendeteksi derajat polinomial solusi tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali solusi linear ($\Delta$ konstan), kuadrat ($\Delta^2$ konstan), atau eksponensial (rasio konstan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih pertama $\Delta a_n = a_n - a_{n-1}$ konstan $\implies$ rumus linear.</li>
    <li>Selisih kedua $\Delta^2 a_n = \Delta a_n - \Delta a_{n-1}$ konstan $\implies$ rumus kuadrat.</li>
    <li>Rasio $a_n / a_{n-1}$ konstan $\implies$ rumus eksponensial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan dengan selisih tingkat ke-$d$ yang konstan selalu memiliki rumus tertutup berupa polinomial berderajat $d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris $n = 0..5$, hitung $\Delta a_n$, lalu bila belum konstan hitung $\Delta^2 a_n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_n = 2, 5, 10, 17, 26$. $\Delta a_n = 3, 5, 7, 9$. $\Delta^2 a_n = 2, 2, 2$ (konstan $\implies$ kuadrat, yaitu $a_n = n^2 + 2n + 2$!). Latihan: Gunakan tabel selisih untuk mengenali derajat rumus $1, 4, 10, 20, 35$!</p>
  <h4>Batas Cakupan</h4>
  <p>Metode beda hingga umum di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Alat bantu Bab 9 (*Menebak lalu memeriksa*). (Sumber: Levin 2021, §2.1 & §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari selisih konstan pada barisan eksponensial (seharusnya cari rasio!).</p>
  </details>
  <details>
  <summary><h3>D. Tabel perbandingan nilai rekursi vs. rumus kandidat</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil substitusi pada $n = 0, 1, 2, 3, 4$ secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap salah konstanta atau tanda minus lewat satu tabel uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom 1: $n$.</li>
    <li>Kolom 2: $a_n$ dari rekurensi asli.</li>
    <li>Kolom 3: $g(n)$ dari rumus tertutup.</li>
    <li>Kolom 4: selisih ($g(n) - a_n$, wajib semua $0$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji tabel 5 nilai awal ($n = 0..4$) menangkap sebagian besar kesalahan aljabar sebelum menulis bukti induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kolom rekurensi dan kolom rumus secara terpisah tanpa menyalin satu ke lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $a_0=1, a_n=2a_{n-1}+3$ menghasilkan kandidat $g(n) = 2^{n+2} - 3$: $n=0: 1|1$, $n=1: 5|5$, $n=2: 13|13$, $n=3: 29|29$ (semua selisih $0$!). Latihan: Lakukan uji tabel $n=0..3$ untuk $b_0=2, b_n=3b_{n-1}-2$ dengan kandidat $3^n + 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan ulang di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.C dan Bab 10. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $n = 0$ saja sehingga rumus yang meleset di $n = 1$ lolos.</p>
  </details>
  <details>
  <summary><h3>E. Tabel level pohon rekursi untuk $T(n) = a T(n/b) + f(n)$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tabel substitusi dengan baris total biaya seluruh level.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total biaya pohon rekursi dari tabel 4 kolom.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom: Level $j$, Jumlah submasalah $a^j$, Ukuran $n/b^j$, Biaya level $a^j f(n/b^j)$.</li>
    <li>Jumlahkan kolom biaya dari $j=0$ sampai $k-1$.</li>
    <li>Tambahkan baris daun ($j = k$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel level adalah versi ringkas pohon rekursi yang tetap akurat meski $a$ dan $b$ besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung biaya level $j=0, 1, 2$ untuk mengenali apakah deretnya konstan, naik, atau turun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(n) = 4T(n/2) + n^2$: $j=0 \to n^2$; $j=1 \to 4(n/2)^2 = n^2$; $j=2 \to 16(n/4)^2 = n^2$. Tiap level sama ($n^2$), sehingga total $= n^2 \log_2 n + n^2 T(1)$. Latihan: Buat tabel level untuk $T(n) = 2T(n/2) + n^2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.C, Bab 7, dan Bab 17. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan baris biaya daun ($j = k$) pada jumlah akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menebak lalu memeriksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pendekatan <em>guess-and-verify</em>: merumuskan dugaan bentuk tertutup dari pola/substitusi lalu membuktikannya sah untuk seluruh $n$ memakai induksi matematis.</p>
  <details>
  <summary><h3>A. Strategi merumuskan tebakan yang masuk akal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pola pangkat, tabel selisih, atau 3 langkah substitusi untuk membentuk dugaan $a_n = g(n)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bentuk tebakan yang sesuai (polinomial, eksponensial, atau $n \log n$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan tetap $\to cn + d$.</li>
    <li>Pertumbuhan linear $\to c_2 n^2 + c_1 n + c_0$.</li>
    <li>Pertumbuhan berlipat $r \to A r^n + B$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dugaan (<em>conjecture</em>) adalah kandidat rumus tertutup yang masih harus diverifikasi deduktif untuk seluruh $n \ge n_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari struktur paling sederhana; tambahkan konstanta penyesuai bila hasil masih bergeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan $a_0 = 0, a_1 = 1, a_2 = 3, a_3 = 7, a_4 = 15$ tampak tepat $1$ di bawah $2^n$ ($1, 2, 4, 8, 16$): tebakan $a_n = 2^n - 1$? Cek $n=0: 0$, $n=1: 1$, $n=2: 3$, $n=3: 7$, $n=4: 15$ (cocok!). Latihan: Rumuskan tebakan untuk $2, 6, 14, 30, 62$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8.C dengan induksi Buku 18 Logika Matematika. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah menebak rumus tanpa membuktikannya.</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan tebakan sah dengan induksi matematis</h3></summary>
  <p><strong>Catatan:</strong> Menyambungkan hasil tebakan dengan langkah dasar dan langkah induksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tebakan solusi rekurensi sah untuk seluruh $n \ge n_0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dasar: cek $g(n_0) = a_{n_0}$.</li>
    <li>HI: asumsikan $a_k = g(k)$ untuk sembarang $k \ge n_0$.</li>
    <li>Induksi: substitusikan ke rekurensi untuk memperoleh $a_{k+1} = g(k+1)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian induksi atas tebakan $g(n)$ menghilangkan seluruh risiko kebetulan pada angka kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tegas: 'Misal HI: $a_k = g(k)$. Maka $a_{k+1} = \dots = g(k+1)$.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan $a_n = 2^n - 1$ untuk $a_0 = 0, a_n = 2a_{n-1} + 1$. Dasar $n=0$: $2^0-1=0$ (B). Induksi: $a_{k+1} = 2a_k + 1 = 2(2^k - 1) + 1 = 2^{k+1} - 1$ (B). Latihan: Buktikan tebakan $b_n = 2^{n+1} - 2$ untuk $b_0 = 0, b_n = 2b_{n-1} + 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh induksi ada di Logika Matematika Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Inti verifikasi metode tebak-dan-periksa. (Sumber: Rosen 2019, Ch. 5.1; Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus target $g(k+1)$ di dalam pembuktian $a_{k+1}$.</p>
  </details>
  <details>
  <summary><h3>C. Menebak konstanta bebas ($a_n = c_1 \cdot 2^n + c_2$) dari nilai awal</h3></summary>
  <p><strong>Catatan:</strong> Membiarkan konstanta $c_1, c_2$ tak diketahui saat menyubstitusikan ke relasi rekurensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai konstanta $c_1, c_2$ dari kondisi awal $a_0, a_1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukkan bentuk umum $A \cdot r^n + B$ ke rekurensi untuk mengunci $B$.</li>
    <li>Masukkan kondisi awal $a_0$ untuk mengunci $A$.</li>
    <li>Uji ke $a_1$ dan $a_2$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk tebakan berparameter $g(n) = A r^n + B$ mengubah pencarian rumus menjadi sistem persamaan aljabar sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan nilai $B$ dari rekurensi lebih dahulu, baru hitung $A$ dari kondisi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 5, a_n = 3a_{n-1} - 4$. Tebak $A \cdot 3^n + B$. Dari rekurensi: $A\cdot 3^n + B = 3(A\cdot 3^{n-1} + B) - 4 \implies 2B = 4 \implies B = 2$. Dari $a_0 = 5$: $A + 2 = 5 \implies A = 3$. Solusi: $a_n = 3\cdot 3^n + 2 = 3^{n+1} + 2$! Latihan: Cari $A, B$ untuk $b_0 = 1, b_n = 2b_{n-1} + 5$!</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar ringan menuju penanganan non-homogen di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Buku 15. (Sumber: WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $B = 0$ selalu benar bila ada suku konstanta di rekurensi.</p>
  </details>
  <details>
  <summary><h3>D. Memperbaiki tebakan yang meleset satu konstanta atau suku rendah</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus saat bukti induksi menghasilkan 'kelebihan $+1$' atau '$+c$'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan tebakan batas atas (misal $T(n) \le c n - d$) agar langkah induksi tertutup bersih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila tebakan $T(n) \le cn$ menghasilkan $cn + 1$ (gagal!), kurangi konstanta rendah menjadi $T(n) \le cn - d$.</li>
    <li>Uji ulang: $2(c(n/2) - d) + 1 = cn - 2d + 1 \le cn - d$ bila $d \ge 1$!</li>
    <li>Prinsip penting CLRS pada metode substitusi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperkuat hipotesis induksi dengan mengurangi suku orde rendah ($-d$) sering justru membuat langkah induksi berhasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sisa $+c$ merusak bukti, ubah tebakan dari $cn$ menjadi $cn - d$ lalu cari syarat $d$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $T(n) = 2T(n/2) + 1$: tebakan $T(n) \le cn$ gagal ($cn + 1 \not\le cn$). Perbaiki menjadi $T(n) \le cn - 1$: maka $2(c(n/2)-1)+1 = cn - 2 + 1 = cn - 1$ (pas!). Latihan: Coba perkuat tebakan untuk $T(n) = 2T(n/2) + 3$ menjadi $cn - d$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan penguatan hipotesis sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9.B dengan Bab 16 (*Taksiran laju pertumbuhan*). (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Melemahkan tebakan dengan menambah $+d$ sehingga galatnya justru makin membesar.</p>
  </details>
  <details>
  <summary><h3>E. Kapan sebuah tebakan gagal dan harus dibuang</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sinyal kegagalan struktural (bukan sekadar salah konstanta) seperti derajat polinomial kurang tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dan menolak kandidat salah secara tegas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan $a_n = An + B$ untuk $a_n = a_{n-1} + n$ menyisakan suku $n$ yang tak terhapus.</li>
    <li>Sinyal: naikkan derajat polinomial satu tingkat menjadi $An^2 + Bn + C$.</li>
    <li>Buang tebakan setelah gagal pada 1 uji counterexample.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan menghilangkan suku variabel $n$ pada substitusi menandakan bentuk fungsi tebakan kurang kaya (perlu derajat lebih tinggi atau faktor $n$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati suku 'sisa' yang tidak bisa diserap oleh parameter: itu petunjuk langsung bentuk tebakan baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $a_n = 2a_{n-1} + 2^n$, tebakan $A\cdot 2^n$ menyisakan $+2^n$ yang tak terhapus $\implies$ kalikan $n$ menjadi $A n 2^n$! Latihan: Mengapa tebakan $An + B$ gagal untuk $a_n = a_{n-1} + 2^n$?</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 9 sebelum Bab 10 (*Memeriksa solusi*).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 10 dan Buku 15. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan parameter $A, B$ pada bentuk tebakan yang salah derajatnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Memeriksa solusi dengan nilai awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas disiplin verifikasi menyeluruh: cek kondisi awal ($n=0, 1$), cek beberapa suku berikutnya ($n=2, 3, 4$), cek konsistensi umum di persamaan rekurensi, serta deteksi solusi 'nyaris benar'.</p>
  <details>
  <summary><h3>A. Mengapa cek $a_0$ saja tidak cukup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua rumus berbeda yang sama-sama cocok pada $a_0$ tetapi langsung berpisah di $a_1$ atau $a_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kebutuhan uji ganda (minimal $n_0, n_0+1, n_0+2$, ditambah substitusi simbolik).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh: $a_n = 2^n$ dan $b_n = n + 1$ sama-sama bernilai $1$ di $n=0$ dan $2$ di $n=1$!</li>
    <li>Keduanya baru terpisah di $n = 2$ ($4$ vs. $3$).</li>
    <li>Substitusi simbolik tetap menjadi uji mutlak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan pada segelintir nilai awal bersifat perlu tetapi tidak cukup untuk membuktikan kebenaran suatu solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lanjutkan uji numerik minimal sampai $n = n_0 + 3$, lalu ditutup substitusi simbolik ke relasi rekurensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = 2a_{n-1}$ memberi $1, 2, 4, 8$. Kandidat salah $g(n) = n + 1$ lolos $n=0, 1$ tetapi gagal di $n = 2$ ($3 \neq 4$). Latihan: Cari satu rumus lain yang lolos $n = 0, 1, 2$ untuk $a_n = 2^n$ tetapi gagal di $n = 3$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kontrol mutu solusi.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.C dan Bab 8.D. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Puas mengecek $n = 0$ saja tanpa memeriksa $n = 1, 2$.</p>
  </details>
  <details>
  <summary><h3>B. Menguji substitusi balik ke persamaan rekurensi umum</h3></summary>
  <p><strong>Catatan:</strong> Langkah pasti: masukkan $g(n)$ ke ruas kiri dan $g(n-1)$ ke ruas kanan, lalu sederhanakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan uji simbolik lengkap pada rumus eksponensial maupun polinomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung RK $= g(n)$.</li>
    <li>Hitung RKn $= r g(n-1) + f(n)$ secara terpisah.</li>
    <li>Bandingkan hingga kedua ekspresi identik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(g(n), n_0)$ sah jika dan hanya jika $g(n_0) = a_{n_0}$ dan $g(n) = r g(n-1) + f(n)$ identik untuk seluruh $n > n_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menyalin nilai dari RK ke RKn; sederhanakan RKn mandiri sampai sama persis dengan RK.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $g(n) = \frac{n(n+1)}{2} + 4$ pada $a_0 = 4, a_n = a_{n-1} + n$. Cek $n=0$: $4=4$ (B). Cek relasi: RKn $= \frac{(n-1)n}{2} + 4 + n = \frac{n^2-n+2n}{2} + 4 = \frac{n(n+1)}{2} + 4 =$ RK (B). Latihan: Lakukan uji simbolik untuk $g(n) = 2\cdot 3^n - 1$ pada $a_0 = 1, a_n = 3a_{n-1} + 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Standar uji bagi seluruh latihan Bab 12–13.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber: Rosen 2019, Ch. 8.1; Levin 2021, §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $g(n-1)$ dengan mengurangi $1$ di luar rumus ($g(n) - 1$) alih-alih mengganti $n \leftarrow (n-1)$.</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi solusi yang benar di rekurensi tetapi meleset kondisi awal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran kondisi awal sebagai penentu unik konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki solusi yang sudah lolos uji simbolik namun gagal di $a_0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $g(n)$ lolos uji relasi $a_n = a_{n-1} + f(n)$ tetapi $g(0) = a_0 + c$, cukup kurangi $c$.</li>
    <li>Untuk $a_n = r a_{n-1} + f(n)$, sesuaikan koefisien di depan $r^n$.</li>
    <li>Uji ulang $a_0$ dan $a_1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu relasi rekurensi memiliki tak hingga banyak solusi umum; kondisi awal memilih tepat satu solusi khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $a_0 - g(0)$: untuk penjumlahan murni, tambahkan selisih itu ke rumus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $a_0 = 5, a_n = a_{n-1} + 2n$, kandidat $g(n) = n(n+1)$ lolos uji relasi tetapi memberi $g(0) = 0 \neq 5$. Tambah $5$: $a_n = n(n+1) + 5$ (lulus keduanya!). Latihan: Perbaiki $g(n) = 2^n$ agar memenuhi $a_0 = 3, a_n = 2a_{n-1}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penanganan kondisi awal sistem orde 2 berada di Buku 14–15.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.C. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap salah $a_0$ sebagai kesalahan kecil dan tidak memperbaikinya.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa kasus indeks awal $a_1$ vs. $a_0$</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pergeseran 1 langkah yang sering terjadi saat beralih antar-soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi apakah solusi mengasumsikan $a_0$ atau $a_1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek nilai yang ditulis pada soal: apakah $a_0$ atau $a_1$?</li>
    <li>Pastikan rumus memberi tepat angka tersebut saat $n$ diganti indeks awalnya.</li>
    <li>Cek rumus untuk $n = 2$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kesalahan memilih indeks awal ($a_0$ vs. $a_1$) biasanya menggeser pangkat $r^n$ menjadi $r^{n-1}$ atau menambah konstanta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari indeks kondisi awal di soal sebelum mulai substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_1 = 3, a_n = 2a_{n-1}$ memberi $a_n = 3 \cdot 2^{n-1}$ (bukan $3\cdot 2^n$, karena saat $n=1$, $3\cdot 2^1 = 6 \neq 3$!). Latihan: Tentukan apakah $b_n = 4n - 1$ berasal dari $b_1 = 3$ atau $b_0 = 3$ pada $b_n = b_{n-1} + 4$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pencegahan pergeseran indeks.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.A dan Bab 11. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus baku $a_0 r^n$ ketika soal memberi $a_1$.</p>
  </details>
  <details>
  <summary><h3>E. Uji kewajaran tanda dan besar nilai ($T(n) > 0$)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan tanda negatif yang menghasilkan nilai mustahil pada soal cacah/biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring hasil tidak masuk akal (misal jumlah langkah bernilai negatif atau pecahan tak bulat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk soal banyak langkah / bakteri / biaya, nilai wajib $\ge 0$ dan bulat (untuk cacah diskret).</li>
    <li>Pecahan seperti $\frac{3^n - 1}{2}$ wajib selalu bulat untuk semua $n \ge 0$.</li>
    <li>Uji tanda untuk $n = 1, 2, 5$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika solusi tertutup suatu masalah cacah bulat menghasilkan nilai pecahan atau negatif pada $n$ valid, pasti terdapat kesalahan aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rumus pada $n = 3$ dan pastikan nilainya bulat serta positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus $\frac{5\cdot 4^n - 2}{3}$ pada $n=2$ memberi $\frac{5(16)-2}{3} = \frac{78}{3} = 26$ (bulat positif $\implies$ wajar!). Bila salah tanda menjadi $\frac{5\cdot 4^n + 2}{3}$, di $n=2$ memberi $\frac{82}{3} \notin \mathbb{Z}$ (pasti salah!). Latihan: Uji kewajaran $g(n) = \frac{2^n + 1}{3}$ untuk $n = 0, 1, 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Sinyal verifikasi praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 ke soal cerita Bab 14 dan Bab 18. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan rumus pecahan tanpa pernah mengecek apakah hasilnya selalu bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa verifikasi 4 langkah sebelum finalisasi jawaban</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar verifikasi wajib di Buku 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa solusi rekurensi apa pun dalam empat cek singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Cek kondisi awal ($n = n_0$).</li>
    <li>2. Cek 2–3 nilai berikutnya ($n_0+1, n_0+2, n_0+3$).</li>
    <li>3. Cek substitusi simbolik ke persamaan rekurensi.</li>
    <li>4. Cek kewajaran tanda, keutuhan bilangan bulat, dan domain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat cek ini bersama-sama menangkap kesalahan indeks, konstanta, tanda, maupun salah ekspansi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda centang pada keempat cek setiap selesai mengerjakan satu soal rekurensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terapkan pada $a_0 = 2, a_n = 3a_{n-1} - 4 \implies a_n = 2$. Cek 1: $a_0 = 2$ (B). Cek 2: $a_1 = 3(2)-4=2, a_2=2$ (B). Cek 3: $3(2)-4 = 2$ (B). Cek 4: bulat positif (B). Ternyata barisan konstan! Latihan: Jalankan 4 cek untuk $b_1 = 2, b_n = 2b_{n-1} + 2$ dengan kandidat $2^{n+1} - 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 10 sebelum audit kesalahan Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cek pada Bab 12–13 dan Bab 18. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan cek simbolik hanya karena 3 nilai awal kebetulan cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan umum substitusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit lima kesalahan paling sering terjadi saat menyelesaikan rekurensi dengan substitusi dan penjumlahan.</p>
  <details>
  <summary><h3>A. Salah tanda kurung saat menyubstitusikan $a_{n-1}$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efek lupa tanda kurung pada $r(r a_{n-2} + c) + c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan dan memperbaiki kesalahan distribusi koefisien $r$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah: $2 \cdot 2 a_{n-2} + 1 + 1 = 4a_{n-2} + 2$.</li>
    <li>Benar: $2(2a_{n-2} + 1) + 1 = 4a_{n-2} + 2 + 1 = 4a_{n-2} + 3$.</li>
    <li>Tanda kurung melindungi suku konstanta.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali mengganti $a_{n-1}$, seluruh definisinya wajib dibungkus tanda kurung sebelum dikalikan koefisien luar $r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dulu kurung kosong $r(\ \ \ ) + f(n)$ lalu isi dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $a_n = 3a_{n-1} - 2$: salah menulis $3\cdot 3a_{n-2} - 2 - 2$; benar adalah $3(3a_{n-2} - 2) - 2 = 9a_{n-2} - 6 - 2 = 9a_{n-2} - 8$. Latihan: Perbaiki ekspansi 2 langkah yang salah '$2 \cdot 2T(n/4) + n/2 + n$' pada $T(n) = 2T(n/2) + n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Audit ketelitian aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.A dan Bab 3.A. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan suku $a_{n-2}$ dengan $r$ tetapi lupa mengalikan suku $+c$.</p>
  </details>
  <details>
  <summary><h3>B. Lupa menggeser indeks di dalam $f(n)$</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan mengganti $a_{n-1} = a_{n-2} + n$ alih-alih $a_{n-2} + (n-1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser semua kemunculan $n$ di ruas kanan secara serentak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dalam definisi $a_n = a_{n-1} + n$, untuk $a_{n-1}$ wajib menjadi $a_{n-2} + (n-1)$.</li>
    <li>Untuk $a_{n-2}$ wajib menjadi $a_{n-3} + (n-2)$.</li>
    <li>Sama pentingnya pada $T(n/2) = 2T(n/4) + (n/2)$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi indeks $n \leftarrow m$ wajib diterapkan ke seluruh kemunculan variabel $n$ di kedua ruas rekurensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu baris bantu terpisah di pinggir untuk $a_{n-1} = \dots$ sebelum memasukkannya ke persamaan utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $a_n = a_{n-1} + n^2$, menulis $a_{n-1} = a_{n-2} + (n-1)^2$ memberi deret $\sum j^2$ yang benar (bukan $n \cdot n^2 = n^3$!). Latihan: Tuliskan persamaan bantu yang tepat untuk $T(n/2)$ dan $T(n/4)$ dari $T(n) = 3T(n/2) + n^2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pergeseran argumen.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.C dan Bab 3.B. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan $f(n)$ tetap tertulis $n$ saat sudah turun ke $a_{n-1}$ atau $T(n/2)$.</p>
  </details>
  <details>
  <summary><h3>C. Salah batas jumlah deret (<em>off-by-one</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $k - 1$ suku atau $k + 1$ suku padahal tepat $k$ suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi galat $\pm 1$ pada batas atas/bawah deret geometri maupun aritmetika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$1 + r + \dots + r^{k-1} = \frac{r^k - 1}{r - 1}$ (bukan $\frac{r^{k-1} - 1}{r - 1}$!).</li>
    <li>$1 + 2 + \dots + (n-1) = \frac{(n-1)n}{2}$ (bukan $\frac{n(n+1)}{2}$).</li>
    <li>Uji dengan $k = 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat tertinggi pada pembilang rumus deret geometri $\frac{r^{p} - 1}{r - 1}$ selalu sama dengan <em>banyak suku</em> $p$ bila mulai dari $r^0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan $k = 1$ ke rumus jumlah: nilainya harus tepat sama dengan suku pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek $\frac{3^k - 1}{2}$ di $k=1$: $\frac{3-1}{2} = 1 = 3^0$ (B). Cek di $k=2$: $\frac{9-1}{2} = 4 = 1+3$ (B). Latihan: Temukan galat pada klaim '$2^0 + 2^1 + \dots + 2^{n-1} = 2^{n-1} - 1$'!</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan Bab 4.C dan Bab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber: Rosen 2019, Ch. 2.4; Ch. 8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis pangkat tertinggi di deret geometri sebagai $r^{k-1}$ alih-alih $r^k$.</p>
  </details>
  <details>
  <summary><h3>D. Menghilangkan suku kondisi awal ($a_0$ atau $T(1)$) saat bernilai bukan nol</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan mengasumsikan $a_0 = 0$ sehingga suku $r^n a_0$ terhapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak kontribusi kondisi awal hingga ke rumus akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $a_n = 2a_{n-1} + 1$ dengan $a_0 = 3$: $2^n(3) + (2^n - 1) = 4\cdot 2^n - 1$.</li>
    <li>Jika $a_0$ diabaikan, hasil menjadi $2^n - 1$ (salah di semua $n$!).</li>
    <li>Pada $T(n) = 2T(n/2) + n$ dengan $T(1) = 5$: ada suku $5n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku kondisi awal $r^{k^*} a_{n_0}$ hanya menghilang bila $a_{n_0} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mengganti $a_{n_0}$ sebelum tiba di langkah akhir substitusi $k = k^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(1) = 3, T(n) = 2T(n/2) + n$: hasil $3n + n\log_2 n$ (bukan $n\log_2 n$ saja!). Cek $n=1$: $3(1) + 0 = 3$ (B). Latihan: Hitung kontribusi suku awal untuk $a_1 = 4, a_n = 3a_{n-1} + 2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan Bab 10.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber: Rosen 2019, Ch. 8.1; Ch. 8.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus $2^k T(1)$ begitu saja tanpa memeriksa apakah $T(1) = 0$.</p>
  </details>
  <details>
  <summary><h3>E. Mencampur substitusi maju dengan kesimpulan umum</h3></summary>
  <p><strong>Catatan:</strong> Melihat 3 angka cocok lalu langsung menyimpulkan tanpa verifikasi simbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah lompatan kesimpulan dari tabel kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola 1, 2, 4, 8 bisa saja bukan $2^n$ (contoh $n^2$ atau $\binom{n}{0}+\dots$ pada batas tertentu).</li>
    <li>Selalu verifikasi ke relasi rekurensi umum.</li>
    <li>Gunakan daftar periksa Bab 10.F.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengamatan pola maju hanya menghasilkan dugaan; keabsahan diperoleh dari substitusi mundur lengkap atau bukti induksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menebak dari tabel, selalu lakukan uji substitusi simbolik $g(n) = r g(n-1) + f(n)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada barisan $1, 2, 4, 8, 16, 31$ (daerah maksimum lingkaran oleh $n$ titik!), 5 nilai pertama persis $2^{n-1}$ tetapi suku ke-6 adalah $31 \neq 32$! Latihan: Tunjukkan bahwa $a_n = \frac{n^3 - 3n^2 + 8n}{6}$ juga bernilai $1, 2, 4$ pada $n = 1, 2, 3$ tetapi berbeda di $n = 4$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan sebelum latihan Bab 12–13. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah 3 angka pertama cocok tanpa membuktikan langkah umum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan substitusi</h2></summary>
<p><strong>Catatan:</strong> Bab latihan bertahap untuk memantapkan metode substitusi berulang: rekurensi linear orde 1, tambahan $f(n)$, rekurensi pembagian dua, dan rekurensi perkalian.</p>
  <details>
  <summary><h3>A. Latihan dasar: $a_n = r a_{n-1} + c$</h3></summary>
  <p><strong>Catatan:</strong> Melatih 3 soal substitusi berkoefisien tetap dengan kondisi awal $a_0$ maupun $a_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dan memverifikasi ketiga soal memakai daftar periksa Bab 10.F.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_0 = 1, a_n = 2a_{n-1} + 3$.</li>
    <li>Soal 2: $b_1 = 2, b_n = 3b_{n-1} - 1$.</li>
    <li>Soal 3: $c_0 = 5, c_n = 4c_{n-1} + 6$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus tertutup untuk $a_n = r a_{n-1} + c$ ($r \neq 1$) berbentuk $A r^n + B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan 3 langkah ekspansi, tulis pola ke-$k$, uji $k=0,1$, lalu masukkan $k^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 1: $2^k a_{n-k} + 3(2^k-1)$; $k=n \implies a_n = 2^n(1) + 3(2^n-1) = 4\cdot 2^n - 3$. Cek: $a_0=1, a_1=5, a_2=13$ (B). Latihan: Selesaikan Soal 2 ($k^* = n-1$) dan Soal 3 ($k^* = n$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya orde 1 konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 2.A–B. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $k = n$ untuk Soal 2 padahal kondisi awalnya $b_1$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menengah: $a_n = r a_{n-1} + n$ dan $a_n = r a_{n-1} + r^n$</h3></summary>
  <p><strong>Catatan:</strong> Melatih substitusi dengan suku tambahan bergantung pada $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi tertutup yang memuat faktor $n r^n$ atau deret $\sum j r^j$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_0 = 1, a_n = 2a_{n-1} + 2^n$.</li>
    <li>Soal 2: $b_1 = 3, b_n = 3b_{n-1} + 3^n$.</li>
    <li>Soal 3: $c_0 = 0, c_n = 2c_{n-1} + n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika basis suku tambahan sama dengan koefisien $r$, solusi memuat suku perkalian $n \cdot r^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ekspansi tabel Bab 8.B atau trik pembagian $r^n$ Bab 5.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 1: $2^k a_{n-k} + k \cdot 2^n$; $k=n \implies a_n = 2^n(1) + n 2^n = (n+1)2^n$. Cek: $a_0=1, a_1=4, a_2=12$ (B). Latihan: Selesaikan Soal 2 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus umum non-homogen lanjut ada di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2.C dan Bab 5.E. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $\sum_{j=0}^{n-1} 2^j \cdot 2^{n-j} = n \cdot 2^n$ (bukan $2^n$!).</p>
  </details>
  <details>
  <summary><h3>C. Latihan rekursi pembagian dua ($n = 2^k$)</h3></summary>
  <p><strong>Catatan:</strong> Menguji substitusi pada tiga pola biaya: konstan, linear, dan kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan $T(n)$ secara eksak pada $n = 2^k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $T(1) = 2, T(n) = T(n/2) + 4$.</li>
    <li>Soal 2: $T(1) = 1, T(n) = 2T(n/2) + 5n$.</li>
    <li>Soal 3: $T(1) = 1, T(n) = 4T(n/2) + n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua rekursi di sini memakai kedalaman pemberhentian $k = \log_2 n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan substitusi langsung atau ganti variabel $S(k) = T(2^k)$ (Bab 7.D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 2: $2^k T(1) + 5kn = n + 5n\log_2 n$. Cek $n=4$ ($k=2$): $4 + 5(4)(2) = 44$; manual $T(2)=12, T(4)=2(12)+20=44$ (B). Latihan: Selesaikan Soal 1 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk $n = 2^k$.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 3 dan Bab 7. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $5$ dengan $n$ di setiap level pada Soal 2.</p>
  </details>
  <details>
  <summary><h3>D. Latihan rekursi perkalian dan pecahan</h3></summary>
  <p><strong>Catatan:</strong> Melatih substitusi pada $a_n = g(n) a_{n-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan hasil kali berantai menjadi faktorial atau pecahan ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_0 = 2, a_n = 2n \cdot a_{n-1}$.</li>
    <li>Soal 2: $b_1 = 1, b_n = \frac{n+2}{n} b_{n-1}$ ($n \ge 2$).</li>
    <li>Soal 3: $c_0 = 1, c_n = (n+1)c_{n-1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi $a_n = c n \cdot a_{n-1}$ menghasilkan faktor $c^n n!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 3–4 faktor pertama lalu kelompokkan konstanta $c$ terpisah dari faktor $n, n-1, \dots$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 1: $a_n = 2(2n)(2(n-1))\cdots(2\cdot 1) = 2 \cdot 2^n n! = 2^{n+1} n!$. Cek $n=0: 2, n=1: 4, n=2: 16$ (B). Latihan: Selesaikan Soal 2 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi gamma.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2.E dan Bab 6.D. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan $2^n$ dengan $n!$ menjadi $(2n)!$ (salah fatal!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit: menemukan kesalahan di dalam solusi substitusi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kepekaan membaca langkah substitusi orang lain dan memperbaikinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjuk tepat 1 kesalahan pada 2 contoh jawaban cacat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Draf 1: salah batas atas deret geometri ($r^{k-1}$ alih-alih $r^k$).</li>
    <li>Draf 2: lupa kurung pada $2(2a_{n-2} + 3) + 3$.</li>
    <li>Tulis versi perbaikannya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menemukan kesalahan di solusi orang lain menguji pemahaman struktural lebih dalam daripada sekadar menghitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji $k = 1$ dan $k = 2$ pada setiap baris untuk langsung menemukan baris tempat galat muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh Draf 2: '$a_n = 2a_{n-1}+3 = 4a_{n-2}+6$' (salah, seharusnya $4a_{n-2}+9$). Perbaikan: pakai tanda kurung $2(2a_{n-2}+3)+3 = 4a_{n-2}+9$. Latihan: Audit dan perbaiki 'solusi' $a_0=1, a_n=3a_{n-1}+2 \implies a_n = 3^n + 2\frac{3^{n-1}-1}{2}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 11. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek hasil akhir tanpa melacak baris tempat kesalahan terjadi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan penjumlahan</h2></summary>
<p><strong>Catatan:</strong> Bab latihan bertahap untuk memantapkan metode penjumlahan dan teleskop pada selisih linear, kuadrat, eksponensial, pecahan parsial, serta faktor pembagi $r^n$.</p>
  <details>
  <summary><h3>A. Latihan penjumlahan selisih linear dan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menguji rumus $\sum j$ dan $\sum j^2$ dengan batas awal $a_0$ maupun $a_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi polinomial tertutup dari rekurensi selisih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_0 = 3, a_n = a_{n-1} + 2n$.</li>
    <li>Soal 2: $b_1 = 2, b_n = b_{n-1} + (3n - 2)$.</li>
    <li>Soal 3: $c_0 = 1, c_n = c_{n-1} + n^2 + n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih polinomial derajat $d$ selalu menghasilkan solusi tertutup polinomial derajat $d+1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah ke $a_{n_0} + \sum_{j=n_0+1}^n f(j)$ lalu pakai rumus baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 1: $a_n = 3 + 2\frac{n(n+1)}{2} = n^2 + n + 3$. Cek $n=0:3, n=1:5, n=2:9$ (B). Latihan: Selesaikan Soal 2 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai akar karakteristik.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 5.A–C. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai sigma di $j = 1$ pada Soal 2 padahal kondisi awal sudah di $b_1$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan penjumlahan selisih eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menguji deret geometri $\sum r^j$ pada rekurensi $a_n = a_{n-1} + c r^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas bawah dan atas deret geometri dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_0 = 0, a_n = a_{n-1} + 3^n$.</li>
    <li>Soal 2: $b_0 = 2, b_n = b_{n-1} + 5 \cdot 2^n$.</li>
    <li>Soal 3: $c_1 = 1, c_n = c_{n-1} + 2^{n-1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $r \neq 1$: $\sum_{j=p}^q r^j = \frac{r^p - r^{q+1}}{1 - r}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis eksplisit suku pertama ($j=p$) dan suku terakhir ($j=q$) sebelum memakai rumus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 1: $\sum_{j=1}^n 3^j = \frac{3^{n+1}-3}{2}$. Cek $n=0:0, n=1:3, n=2:12$ (B). Latihan: Selesaikan Soal 2 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Deret geometri hingga saja.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung Bab 5.D. (Sumber: Rosen 2019, Ch. 2.4; Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis suku pertama $\sum_{j=1}^n 3^j$ sebagai $3^0 = 1$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan teleskop pecahan parsial</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemecahan pecahan menjadi selisih yang saling mencoret di kedua sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan rekurensi pecahan dengan teleskop ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_0 = 0, a_n = a_{n-1} + \frac{1}{n(n+1)}$.</li>
    <li>Soal 2: $b_0 = 1, b_n = b_{n-1} + \frac{2}{n(n+2)}$.</li>
    <li>Soal 3: $c_1 = 0, c_n = c_{n-1} + \frac{1}{(3n-2)(3n+1)}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: $\frac{d}{j(j+d)} = \frac{1}{j} - \frac{1}{j+d}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 2 suku awal dan 2 suku akhir untuk memastikan berapa suku ujung yang tersisa!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 2: $\sum_{j=1}^n (\frac{1}{j} - \frac{1}{j+2}) = 1 + \frac{1}{2} - \frac{1}{n+1} - \frac{1}{n+2}$, sehingga $b_n = \frac{5}{2} - \frac{1}{n+1} - \frac{1}{n+2}$. Cek $n=1$: $b_1 = 1 + \frac{2}{3} = \frac{5}{3}$ vs. $\frac{5}{2}-\frac{1}{2}-\frac{1}{3}=\frac{5}{3}$ (B). Latihan: Selesaikan Soal 1 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Pecahan parsial linear sederhana saja.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6.B. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Pada selisih jarak $2$, lupa menyisakan <em>dua</em> suku di awal dan <em>dua</em> suku di akhir.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menormalkan $a_n = r a_{n-1} + f(n)$ dengan pembagian $r^n$</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekurensi tak berteleskop menjadi selisih murni melalui $b_n = a_n / r^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan faktor pembagi $r^n$ pada berbagai $f(n)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_0 = 1, a_n = 2a_{n-1} + 2^n$.</li>
    <li>Soal 2: $b_0 = 3, b_n = 4b_{n-1} + 4^{n+1}$.</li>
    <li>Soal 3: $c_0 = 1, c_n = 5c_{n-1} + 4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membagi seluruh persamaan oleh $r^n$ menormalkan koefisien $a_{n-1}/r^{n-1}$ menjadi $1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan $u_n = a_n / r^n$, jumlahkan $u_n = u_0 + \sum_{j=1}^n f(j)/r^j$, lalu kalikan $r^n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 2: bagi $4^n$ memberi $u_n - u_{n-1} = 4 \implies u_n = 3 + 4n \implies b_n = (4n+3)4^n$. Cek $n=0:3, n=1:28$ (B). Latihan: Selesaikan Soal 1 dan Soal 3!</p>
  <h4>Batas Cakupan</h4>
  <p>Alternatif bagi metode substitusi Bab 2.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 5.E dan Bab 6.C. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $a_{n-1}$ oleh $r^n$ menjadi $a_{n-1}/r^n$ alih-alih menulis $r \cdot a_{n-1}/r^n = a_{n-1}/r^{n-1}$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan teleskop perkalian dan loncatan dua</h3></summary>
  <p><strong>Catatan:</strong> Menguji variasi hasil kali berantai serta deret genap/ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dua variasi non-standar metode teleskop.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: $a_1 = 2, a_n = \frac{n}{n+1} a_{n-1}$ ($n \ge 2$).</li>
    <li>Soal 2: $b_0 = 1, b_1 = 2, b_n = b_{n-2} + 3$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teleskop perkalian memakai pembagian; teleskop loncatan dua memakai dua cabang paritas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan syarat $a_j \neq 0$ pada perkalian dan pisahkan $n=2k$ vs. $n=2k+1$ pada loncatan dua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci Soal 1: $\frac{a_n}{a_1} = \frac{2}{3}\cdot\frac{3}{4}\cdots\frac{n}{n+1} = \frac{2}{n+1} \implies a_n = \frac{4}{n+1}$. Cek $n=1:2, n=2:\frac{4}{3}$ (B). Latihan: Selesaikan Soal 2!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6.D–E. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur kondisi awal $b_0$ dan $b_1$ dalam satu rumus tanpa cek paritas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal cerita biaya bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan penyelesaian rekursi ke masalah nyata berbiaya bertingkat: langganan bertahap, produksi berdiskon volume, pohon panggilan sistem, dan pemeliharaan tahunan.</p>
  <details>
  <summary><h3>A. Biaya langganan/sewa dengan kenaikan tetap tahunan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tarif $B_n = B_{n-1} + d$ dan total kumulatif $T_n = T_{n-1} + B_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dua rekurensi berpasangan dan menyelesaikan total biayanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tarif tahun ke-$n$: $B_n = B_1 + (n-1)d$.</li>
    <li>Total biaya $n$ tahun: $T_n = T_{n-1} + B_n$.</li>
    <li>Solusi tertutup kuadratik dalam $n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Akumulasi biaya yang naik linear per periode menghasilkan pertumbuhan total kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan dulu $B_n$, masukkan ke $T_n - T_{n-1} = B_n$, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sewa tahun 1 Rp10 juta, naik Rp2 juta/tahun: $B_n = 10 + 2(n-1) = 2n + 8$. Total $n$ tahun: $T_n = \sum_{j=1}^n (2j+8) = n(n+9)$ juta. Cek $n=5$: $5(14) = 70$ juta ($10+12+14+16+18=70$). Latihan: Hitung total biaya bila tarif awal Rp5 juta naik Rp1 juta/tahun selama 10 tahun!</p>
  <h4>Batas Cakupan</h4>
  <p>Tanpa perhitungan nilai waktu uang (inflasi/diskonto).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 5.B. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira total biaya $n$ tahun adalah $n \cdot B_n$ (terlalu besar!).</p>
  </details>
  <details>
  <summary><h3>B. Biaya pemeliharaan dengan kenaikan persentase majemuk</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan $C_n = (1 + r)C_{n-1} + K$ menggunakan substitusi deret geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya akhir ketika ada inflasi persentase sekaligus biaya tetap tahunan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekurensi: $C_n = (1+r)C_{n-1} + K$.</li>
    <li>Solusi: $C_n = (1+r)^n C_0 + K\frac{(1+r)^n - 1}{r}$.</li>
    <li>Uji dengan $n = 0, 1, 2$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan kenaikan persentase $r > 0$ dan tambahan tetap $K$ adalah rekurensi linear orde 1 klasik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pola Bab 2.B dengan mengganti koefisien pengali menjadi $(1+r)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo/biaya $C_0 = 100$, naik $10\%$ ($r=0{,}1$) + tambahan $K = 20$/tahun. $C_1 = 130, C_2 = 163$. Rumus: $(1{,}1)^2(100) + 20\frac{1{,}21-1}{0{,}1} = 121 + 42 = 163$ (B). Latihan: Hitung $C_3$ memakai rekurensi maupun rumus!</p>
  <h4>Batas Cakupan</h4>
  <p>Model edukasi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 2.B dan Bab 5.D. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa biaya tetap $K$ di tahun awal ikut mengalami kenaikan persentase di tahun-tahun berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Biaya pengerjaan proyek berjenjang (<em>divide-and-conquer</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pembagian tugas besar $n$ unit menjadi 2 sub-tugas ukuran $n/2$ ditambah biaya koordinasi $c n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total jam kerja dari rekurensi pembagian tugas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$W(n) = 2W(n/2) + cn$ ($n = 2^k$).</li>
    <li>Solusi: $W(n) = n W(1) + c n \log_2 n$.</li>
    <li>Bandingkan dengan biaya tanpa pembagian ($O(n^2)$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian tugas simetris mengurangi kompleksitas kerja dari kuadratik menuju linear-logaritmik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai rumus Bab 3.B dan Bab 7.D untuk langsung menghitung jam kerja di $n = 2^k$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n = 16$ modul, $W(1) = 1$ jam, koordinasi $c = 0{,}5$ jam/modul: $W(16) = 16(1) + 0{,}5(16)(4) = 48$ jam. Latihan: Hitung $W(32)$ dan amati mengapa ia lebih dari dua kali $W(16)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis algoritma formal berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 7. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira waktu pengerjaan untuk $2n$ modul tepat $2$ kali waktu untuk $n$ modul.</p>
  </details>
  <details>
  <summary><h3>D. Tarif bertingkat dengan batas kuota</h3></summary>
  <p><strong>Catatan:</strong> Menghitung akumulasi biaya ketika tiap blok $n$ menambah komponen biaya yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan selisih $\Delta B_n$ lalu menjumlahkannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok 1..10: biaya tetap per unit $p_1$.</li>
    <li>Blok $> 10$: biaya $p_2$ per unit.</li>
    <li>Rekurensi per cabang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi per blok dipecah menjadi dua tahap penjumlahan: jumlah penuh blok pertama lalu sisa blok kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci nilai ujung blok pertama ($B_{10}$) sebagai kondisi awal bagi rekurensi blok kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Unit 1..10 biaya Rp10.000/unit ($B_{10} = 100.000$). Unit ke-$n$ ($n > 10$) biaya Rp8.000/unit: $B_n = B_{n-1} + 8.000 \implies B_n = 100.000 + 8.000(n-10) = 20.000 + 8.000n$. Cek $n=15$: $140.000$. Latihan: Hitung $B_{25}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya model biaya diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung ke pemodelan *piecewise*. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh $n$ dengan tarif diskon $p_2$ tanpa mempertahankan tarif blok pertama.</p>
  </details>
  <details>
  <summary><h3>E. Merancang model biaya rekursif sederhana dari data lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah cerita operasional menjadi relasi rekurensi, kondisi awal, dan bentuk tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan satu masalah biaya bertingkat dari nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisikan arti $C_n$ beserta satuannya.</li>
    <li>Tulis kondisi awal $C_0$ atau $C_1$.</li>
    <li>Tulis aturan perubahan $C_n$ dan selesaikan dengan substitusi/penjumlahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model rekursif yang lengkap menyebutkan definisi variabel, satuan, domain $n$, kondisi awal, dan relasi rekurensinya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji model terhadap 2 angka contoh cerita sebelum menyelesaikannya secara simbolik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paket pelatihan: pendaftaran awal Rp500.000 ($C_0$), tiap sesi menambah Rp150.000 ($C_n = C_{n-1} + 150.000$). Solusi: $C_n = 500.000 + 150.000n$. Latihan: Buat model rekursif untuk biaya sewa gudang dengan kenaikan Rp300.000 lebih tinggi daripada kenaikan bulan sebelumnya!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju Bab 15 dan Bab 18. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan satuan (rupiah, jam, unit) dan indeks awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Membandingkan dua metode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan metode substitusi berulang vs. metode penjumlahan/teleskop pada soal yang sama untuk melatih memilih metode tercepat dan paling minim risiko galat.</p>
  <details>
  <summary><h3>A. Soal sama, dua cara: $a_n = a_{n-1} + n$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ekspansi substitusi mundur dengan penjumlahan teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu soal dengan kedua metode dan memperoleh hasil identik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi: $a_0 + 1 + 2 + \dots + n$.</li>
    <li>Teleskop: $\sum_{j=1}^n (a_j - a_{j-1}) = \sum_{j=1}^n j$.</li>
    <li>Keduanya tiba di $a_0 + \frac{n(n+1)}{2}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rekurensi selisih murni ($a_n = a_{n-1} + f(n)$), metode penjumlahan/teleskop biasanya lebih ringkas dan rapi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua jalur berdampingan lalu hitung banyak baris masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 4, a_n = a_{n-1} + n$: teleskop selesai dalam 3 baris ($a_n - a_0 = \sum j = \frac{n(n+1)}{2} \implies a_n = 4 + \frac{n(n+1)}{2}$). Substitusi butuh beberapa baris ekspansi kurung tetapi memberi hasil persis sama. Latihan: Kerjakan $b_0 = 2, b_n = b_{n-1} + 3n$ dengan kedua metode!</p>
  <h4>Batas Cakupan</h4>
  <p>Pembandingan pedagogis.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung membandingkan Bab 2 dan Bab 5–6. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua metode dapat menghasilkan rumus tertutup berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Soal sama, dua cara: $a_n = 3a_{n-1} + 2$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan substitusi berulang vs. normalisasi bagi $3^n$ + teleskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jalur yang paling nyaman untuk rekurensi linear berkoefisien $r \neq 1$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi: $3^k a_{n-k} + 2(3^{k-1}+\dots+1) \implies 3^n a_0 + (3^n - 1)$.</li>
    <li>Normalisasi + teleskop: $\frac{a_j}{3^j} - \frac{a_{j-1}}{3^{j-1}} = \frac{2}{3^j}$.</li>
    <li>Hasil identik: $(a_0 + 1)3^n - 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a_n = r a_{n-1} + c$, substitusi langsung lebih intuitif; untuk $a_n = r a_{n-1} + r^n$, normalisasi bagi $r^n$ lebih cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $f(n)$ berupa konstanta, pilih substitusi; bila $f(n)$ memuat $r^n$, pilih bagi $r^n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = 3a_{n-1} + 2$: keduanya memberi $2\cdot 3^n - 1$. Latihan: Selesaikan $b_0 = 0, b_n = 2b_{n-1} + 2^n$ memakai substitusi maupun bagi $2^n$ — mana yang lebih cepat?</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkuat Bab 5.E dan Bab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber: Rosen 2019, Ch. 8.1; Levin 2021, §2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai teleskop langsung pada $a_n = 3a_{n-1} + 2$ tanpa pembagian $3^n$.</p>
  </details>
  <details>
  <summary><h3>C. Batas praktis terhadap metode Buku 14 dan Buku 15</h3></summary>
  <p><strong>Catatan:</strong> Tabel panduan memilih metode dari Buku 13, 14, 15, atau 16 berdasarkan bentuk rekurensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan berhenti memakai Buku 13 dan beralih ke akar karakteristik atau fungsi pembangkit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde 1 ($a_n = r a_{n-1} + f(n)$): <strong>Buku 13</strong> (substitusi/penjumlahan).</li>
    <li>Pembagian ($T(n) = a T(n/b) + f(n)$): <strong>Buku 13</strong> (substitusi/ganti variabel).</li>
    <li>Orde 2+ homogen: <strong>Buku 14</strong>. Non-homogen orde 2+: <strong>Buku 15</strong>. Kombinasi kompleks: <strong>Buku 16</strong>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap metode memiliki zona kekuatan optimal; memilih metode sesuai struktur soal menghemat waktu dan mencegah kesalahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi: (1) orde rekurensi, (2) homogen/non-homogen, (3) pengurangan $n-1$ atau pembagian $n/b$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_n = 2a_{n-1} + 3a_{n-2}$ (orde 2 homogen) $\to$ Buku 14. $T(n) = 2T(n/2) + n$ $\to$ Buku 13 Bab 7. Latihan: Tentukan buku/metode terbaik untuk $a_n = a_{n-1} + 6a_{n-2} + 2^n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan rumpun 03.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Buku 14–16. (Sumber: Rosen 2019, Ch. 8.2; WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan metode substitusi pada rekurensi orde 2.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan risiko salah hitung antara kedua metode</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik rawan tiap metode agar pembaca selalu mengecek titik tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai satu metode sebagai pemeriksa silang bagi metode lainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik rawan substitusi: lupa tanda kurung dan salah hitung pangkat $r^k$.</li>
    <li>Titik rawan penjumlahan: salah batas bawah sigma ($j=0$ vs. $j=1$).</li>
    <li>Cek silang: selesaikan $a_1, a_2, a_3$ dari hasil kedua metode.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi silang dengan dua metode berbeda memberikan keyakinan jauh lebih tinggi daripada mengulang satu metode yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari titik rawan sesuai metode yang sedang Anda pakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila substitusi menghasilkan $a_n = 4\cdot 2^n - 3$ dan penjumlahan menghasilkan $a_n = 2^{n+2} - 3$, keduanya identik karena $4\cdot 2^n = 2^{n+2}$. Latihan: Tunjukkan bahwa $1 + \frac{2^{n+1}-2}{1}$ dan $2^{n+1} - 1$ identik!</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kebiasaan verifikasi diri.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua bentuk aljabar berbeda padahal ekuivalen.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan pohon keputusan pemilihan metode</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh strategi pemilihan metode ke dalam 4 langkah tanya-jawab singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode penyelesaian dalam waktu kurang dari 15 detik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah ada $T(n/b)$? Ya $\to$ substitusi / ganti variabel $n = b^k$.</li>
    <li>Apakah orde $\ge 2$? Ya $\to$ Buku 14–15 (kecuali loncatan $a_{n-2}$ murni).</li>
    <li>Apakah koefisien $a_{n-1} = 1$? Ya $\to$ penjumlahan/teleskop. Tidak $\to$ substitusi atau bagi $r^n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan berurutan memastikan pemilihan metode konsisten tanpa tebak-tebakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti pertanyaan 1 sampai 3 secara berurutan pada setiap soal baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_n = a_{n-1} + n^3$: bukan $T(n/b)$, orde 1, koefisien $1$ $\implies$ metode penjumlahan! Latihan: Jalankan pohon keputusan pada $T(n) = 3T(n/3) + n$ dan $a_n = 4a_{n-1} - 4a_{n-2}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan sebelum Bab 16–18. (Sumber: Rosen 2019, Ch. 8.1–8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan orde rekurensi sebelum memilih metode penjumlahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir laju pertumbuhan solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara cepat membaca laju pertumbuhan dominan (konstan, logaritmik, linear, $n \log n$, kuadrat, eksponensial) langsung dari hasil substitusi atau penjumlahan.</p>
  <details>
  <summary><h3>A. Memilih suku dominan pada rumus tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan konstanta pengali dan suku berderajat lebih rendah untuk melihat perilaku saat $n$ besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali suku dominan dari solusi eksak hasil Bab 2–7.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$3n^2 + 100n + 50 \implies$ didominasi $n^2$.</li>
    <li>$2n + 5n\log_2 n \implies$ didominasi $n \log_2 n$.</li>
    <li>$4\cdot 2^n + n^3 \implies$ didominasi $2^n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku dominan adalah komponen rumus yang nilainya mengalahkan seluruh komponen lain saat $n$ menuju tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pangkat dan fungsi: $1 \prec \log n \prec n \prec n \log n \prec n^2 \prec n^3 \prec 2^n \prec n!$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solusi $a_n = 5\cdot 3^n - 2n^2 + 7$ didominasi $3^n$. Cek di $n = 10$: $5\cdot 59.049 = 295.245$ vs. $200$. Latihan: Tentukan suku dominan dari $b_n = 100n + 2n\log_2 n + 10$!</p>
  <h4>Batas Cakupan</h4>
  <p>Notasi asimtotik formal $O, \Omega, \Theta$ diulas penuh di Rumpun 06.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan dari Buku 13 ke analisis algoritma. (Sumber: Rosen 2019, Ch. 3.2; Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih suku berkoefisien paling besar ($100n$) padahal pangkatnya lebih kecil daripada $n \log_2 n$.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan pertumbuhan empat pola rekursi klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan nilai numerik pada $n = 8, 16, 64$ untuk $\log_2 n$, $n$, $n\log_2 n$, dan $2^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan perbedaan drastis laju pertumbuhan solusi rekursi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$T(n/2)+1 \implies \log_2 n$.</li>
    <li>$T(n/2)+n \implies \approx 2n$ (linear).</li>
    <li>$2T(n/2)+n \implies n \log_2 n$.</li>
    <li>$2T(n-1)+1 \implies 2^n - 1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengubah ukuran pemanggilan submasalah dari $n-1$ menjadi $n/2$ memangkas pertumbuhan dari eksponensial ke polinomial/logaritmik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel kecil untuk $n = 8, 16, 64$ guna membandingkan dua solusi rekursi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $n = 16$: $\log_2 16 = 4$; $2(16) = 32$; $16\log_2 16 = 64$; $2^{16}-1 = 65.535$. Latihan: Hitung keempat nilai tersebut untuk $n = 8$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai grafik log-log.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.E dan Bab 7. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $2n$ dan $n\log_2 n$ tumbuh secepat $2^n$.</p>
  </details>
  <details>
  <summary><h3>C. Membaca efek rasio deret geometri pada total biaya pohon rekursi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga kasus: biaya per level turun ($<1$), tetap ($=1$), atau naik ($>1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir suku dominan dari tabel level Bab 8.E tanpa menjumlahkan eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio $< 1$ (contoh $T(n/2)+n$): didominasi akar ($f(n)$).</li>
    <li>Rasio $= 1$ (contoh $2T(n/2)+n$): didominasi $f(n) \log_b n$.</li>
    <li>Rasio $> 1$ (contoh $2T(n/2)+1$): didominasi daun ($n^{\log_b a}$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku dominan biaya pohon rekursi ditentukan oleh level yang menyumbang proporsi terbesar: akar, seluruh level merata, atau daun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio biaya level 1 dibagi level 0: bila $<1$ akar menang; $=1$ kali $\log n$; $>1$ daun menang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(n) = 3T(n/2) + n$: rasio $= \frac{3n/2}{n} = \frac{3}{2} > 1 \implies$ daun menang ($n^{\log_2 3} \approx n^{1{,}585}$). Latihan: Tentukan pemenang (akar/merata/daun) untuk $T(n) = 4T(n/2) + n^2$!</p>
  <h4>Batas Cakupan</h4>
  <p>Intuisi di balik Teorema Master (teorema penuh di Ilmu Komputer / Rosen Ch. 8.3).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 7 dan Bab 8.E. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu menganggap daun pasti menang bila ada lebih dari satu panggilan rekursif.</p>
  </details>
  <details>
  <summary><h3>D. Membuktikan batas atas sederhana dengan substitusi ($T(n) \le c n \log_2 n$)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tebak-dan-periksa ketaksamaan untuk menaksir laju pertumbuhan tanpa solusi eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi batas atas $T(n) \le c g(n)$ memakai induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan tebakan $T(n) \le c g(n)$ untuk $c > 0$.</li>
    <li>Substitusi ke rekurensi dan cari syarat nilai $c$.</li>
    <li>Pastikan kasus dasar $T(n_0) \le c g(n_0)$ terpenuhi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas substitusi sah bila terdapat konstanta $c > 0$ sehingga baik langkah dasar maupun langkah induksi terpenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan memilih nilai $c$ terlalu awal; biarkan $c$ sebagai huruf hingga syarat akhirnya terlihat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji $T(n) \le c n \log_2 n$ pada $T(n) = 2T(n/2) + n$ ($n \ge 2$). Induksi: $2c(n/2)\log_2(n/2) + n = cn(\log_2 n - 1) + n = cn\log_2 n - (c - 1)n \le cn\log_2 n$ bila $c \ge 1$! Latihan: Cari syarat $c$ agar $T(n) = T(n/2) + 1$ memenuhi $T(n) \le c \log_2 n$ ($n \ge 2$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan batas atas dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9.B dan Bab 9.D. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti $c$ dengan angka acak sebelum menurunkan syaratnya.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi taksiran: memprediksi waktu saat $n$ digandakan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor pelipatgandaan waktu ketika ukuran masukan naik dari $n$ menjadi $2n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir dampak $n \mapsto 2n$ pada biaya linear, kuadrat, dan eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Linear ($cn$): naik $2\times$.</li>
    <li>Kuadrat ($cn^2$): naik $4\times$.</li>
    <li>Eksponensial ($2^n$): naik menjadi kuadrat nilainya ($2^{2n} = (2^n)^2$)!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan $g(2n)/g(n)$ memperlihatkan sensitivitas solusi rekursi terhadap penggandaan ukuran masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $g(2n) / g(n)$ langsung dari suku dominannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika biaya suatu proses rekursif kuadratik adalah 5 detik pada $n = 1.000$, pada $n = 2.000$ biayanya sekitar $4 \times 5 = 20$ detik. Latihan: Jika biaya berbentuk $n \log_2 n$, kira-kira berapa kali lipat biaya saat $n$ naik dari $1.024$ ke $2.048$?</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan praktis menuju Bab 18. (Sumber: Rosen 2019, Ch. 3.2; Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira waktu proses selalu naik tepat $2\times$ ketika masukan digandakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan substitusi dan tabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan metode substitusi, penjumlahan, dan pencatatan tabel dalam satu alur kerja sistematis untuk menyelesaikan rekursi campuran yang panjang.</p>
  <details>
  <summary><h3>A. Alur kerja 5 langkah untuk soal rekursi baru</h3></summary>
  <p><strong>Catatan:</strong> Prosedur lengkap dari identifikasi soal sampai verifikasi silang akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur baku 5 langkah tanpa melompati verifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Catat relasi, kondisi awal $n_0$, dan domain.</li>
    <li>2. Pilih metode lewat pohon keputusan Bab 15.E.</li>
    <li>3. Susun tabel substitusi 4 kolom ($k = 0, 1, 2, 3$).</li>
    <li>4. Tentukan $k^*$ dan jumlahkan deret sisa.</li>
    <li>5. Jalankan 4 cek verifikasi Bab 10.F.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggabungan tabel dan substitusi memangkas galat aljabar dengan memisahkan pengenalan pola dari penyederhanaan deret.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti nomor 1 sampai 5 berurutan pada satu lembar kerja rapi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terapkan pada $a_1 = 3, a_n = 2a_{n-1} + 2n$ ($n \ge 2$). Tabel $k=0..2$: $2^0 a_n | 0$; $2^1 a_{n-1} | 2n$; $2^2 a_{n-2} | 2\cdot 2(n-1) + 2n$. Nilai awal $n=1$: $a_1=3$, $a_2=10$, $a_3=26$, $a_4=60$. Latihan: Lengkapi langkah 4–5 memakai substitusi $k^* = n - 1$!</p>
  <h4>Batas Cakupan</h4>
  <p>Terfokus pada rekursi orde 1 dan pembagian.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4, 5, 8, 10, dan 15. (Sumber: Rosen 2019, Ch. 8.1; WMU CS6310).</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati pembuatan tabel lalu salah menulis tanda pada $k$ besar.</p>
  </details>
  <details>
  <summary><h3>B. Tabel untuk rekursi $a_n = a_{n-1} + f(n)$ dengan $f(n)$ campuran</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan $f(n) = 2n + 3^n$ menjadi dua kolom penjumlahan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan rekurensi yang memuat gabungan suku polinomial dan eksponensial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pecah sigma menjadi $\sum 2j + \sum 3^j$.</li>
    <li>Hitung masing-masing memakai rumus baku.</li>
    <li>Jumlahkan kedua hasil bersama $a_0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena penjumlahan bersifat linear, $\sum (f_1(j) + f_2(j)) = \sum f_1(j) + \sum f_2(j)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan gabungkan rumus aritmetika dan geometri dalam satu baris; beri kolom terpisah lalu satukan di akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $a_0 = 1, a_n = a_{n-1} + 2n + 3^n$. Solusi: $1 + n(n+1) + \frac{3^{n+1}-3}{2}$. Cek $n=0$: $1+0+0=1$ (B); $n=1$: $1+2+3=6$ (B); $n=2$: $1+6+12=19$ (cocok: $6+4+9=19$). Latihan: Selesaikan $b_0 = 0, b_n = b_{n-1} + n^2 + 2^n$!</p>
  <h4>Batas Cakupan</h4>
  <p>Orde 1 selisih murni.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5.B–D dan Bab 8. (Sumber: Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis $\sum_{j=1}^n (2j + 3^j)$ mulai dari $j = 0$.</p>
  </details>
  <details>
  <summary><h3>C. Tabel pembantu untuk rekursi pembagian tiga ($T(n) = 3T(n/3) + n$)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas tabel level Bab 8.E dari pembagian $2$ ke pembagian $b = 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode yang sama untuk basis pembagian selain $2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedalaman: $n / 3^k = 1 \implies k = \log_3 n$.</li>
    <li>Biaya level $j$: $3^j \cdot (n/3^j) = n$.</li>
    <li>Total: $n T(1) + n \log_3 n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang basis bulat $b \ge 2$, solusi $T(n) = b T(n/b) + n$ ($n = b^k$) adalah $n T(1) + n \log_b n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti angka $2$ di kolom tabel dengan $b$, lalu jalankan langkah persis sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T(1) = 1, T(n) = 3T(n/3) + n$. Di $n = 9$ ($k = 2$): $9(1) + 9(2) = 27$. Cek manual: $T(3) = 3(1)+3 = 6$, $T(9) = 3(6)+9 = 27$ (B). Latihan: Selesaikan $T(1) = 2, T(n) = 4T(n/4) + 2n$ ($n = 4^k$)!</p>
  <h4>Batas Cakupan</h4>
  <p>Pengayaan alami Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7 dan Bab 8.E. (Sumber: Rosen 2019, Ch. 8.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti basis logaritma dari $\log_2 n$ menjadi $\log_3 n$.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan teka-teki selisih tidak tetap dengan tabel terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data tabel numerik ke rekurensi $a_n = r a_{n-1} + c$ dan memverifikasi rumusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca 4 angka berurutan, mengenali parameter $r$ dan $c$, lalu membuktikan rumus tertutupnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari $a_1 = r a_0 + c$ dan $a_2 = r a_1 + c$, selesaikan sistem 2 persamaan untuk $r$ dan $c$.</li>
    <li>Gunakan substitusi untuk memperoleh bentuk tertutup.</li>
    <li>Verifikasi pada $a_3$ dan $a_4$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga nilai berurutan $a_0, a_1, a_2$ cukup untuk mengidentifikasi unik parameter $r$ dan $c$ pada rekurensi $a_n = r a_{n-1} + c$ (bila $a_1 \neq a_0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan persamaan kedua dan pertama: $a_2 - a_1 = r(a_1 - a_0) \implies r = \frac{a_2 - a_1}{a_1 - a_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Barisan $2, 7, 22, 67, \dots$. Rasio selisih: $\frac{22-7}{7-2} = \frac{15}{5} = 3 = r$. Maka $c = 7 - 3(2) = 1$. Rekursi: $a_n = 3a_{n-1} + 1$. Cek $a_3 = 3(22)+1 = 67$ (B). Latihan: Temukan rekurensi dan bentuk tertutup dari $1, 5, 13, 29, 61, \dots$!</p>
  <h4>Batas Cakupan</h4>
  <p>Aljabar dasar dua variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung ke pemodelan data Bab 18. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio $a_2 / a_1$ langsung sama dengan $r$ meski ada suku konstanta $c \neq 0$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa gabungan sebelum masuk kajian kasus</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kesiapan menyeluruh terhadap substitusi, tabel, penjumlahan, teleskop, dan taksiran pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu soal campuran utuh dari awal hingga akhir tanpa bantuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dapat menulis tabel $k = 0..3$ bersih.</li>
    <li>Dapat menemukan $k^*$ dan menghitung jumlah deret sisa tanpa <em>off-by-one</em>.</li>
    <li>Dapat menaksir suku dominan dan memverifikasi ke $a_0..a_3$ serta relasi umum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan Bab 18 tercapai bila ketiga lapis (model, solusi eksak, dan verifikasi) dapat diselesaikan mandiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan simulasi satu soal: $a_0 = 5, a_n = 2a_{n-1} - 3$ hingga cek akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: $a_n = 2^n(5) - 3(2^n-1) = 2^{n+1} + 3$. Cek $n=0:5, n=1:7, n=2:11$ (B). Latihan: Selesaikan $b_1 = 4, b_n = 3b_{n-1} + 2$ lengkap dengan tabel substitusi dan uji 4 langkah!</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung menuju Bab 18 (*Kajian kasus pembelahan bakteri*). (Sumber: Rosen 2019, Ch. 8.1; Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak hasil akhir tanpa menyelesaikan satu langkah verifikasi pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembelahan bakteri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh perangkat Buku 13 — model rekurensi, substitusi berulang, tabel nilai, penjumlahan/teleskop, verifikasi nilai awal, dan taksiran laju pertumbuhan — ke dalam satu kajian kasus utuh: pertumbuhan koloni bakteri.</p>
  <details>
  <summary><h3>A. Model 1: pembelahan ideal dua kali lipat ($B_n = 2 B_{n-1}$)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan koloni awal $B_0$ yang membelah diri setiap interval $1$ jam tanpa kematian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun relasi rekurensi, menyelesaikan via substitusi, dan menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi awal ($n = 0$): $B_0$ bakteri.</li>
    <li>Aturan: $B_n = 2 B_{n-1}$ ($n \ge 1$).</li>
    <li>Solusi substitusi: $B_n = B_0 \cdot 2^n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model pertumbuhan eksponensial ideal mengasumsikan nutrisi tak terbatas, waktu generasi tetap, dan nol kematian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansi $B_n = 2 B_{n-1} = 2^2 B_{n-2} = \dots = 2^n B_0$, lalu uji di $n = 0, 1, 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koloni awal $B_0 = 100$ bakteri membelah tiap jam. Setelah $n = 6$ jam: $B_6 = 100 \cdot 2^6 = 6.400$ bakteri. Setelah $n = 10$ jam: $102.400$ bakteri! Latihan: Jika $B_0 = 50$ dan koloni menjadi 3 kali lipat tiap jam ($B_n = 3B_{n-1}$), hitung $B_4$ dan tulis rumus umumnya!</p>
  <h4>Batas Cakupan</h4>
  <p>Model matematika ideal; bukan simulasi biologis penuh dengan fase stasioner/kematian.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 1.B dan Bab 2.A–B. (Sumber: Rosen 2019, Ch. 8.1, Example 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar indeks awal $B_0$ (saat $t=0$) dengan $B_1$ (setelah 1 jam pertama).</p>
  </details>
  <details>
  <summary><h3>B. Model 2: pembelahan ditambah suntikan/inokulasi tetap ($B_n = 2B_{n-1} + S$)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan koloni yang membelah dua sekaligus menerima tambahan tetap $S$ bakteri setiap jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan rekurensi linear non-homogen orde 1 memakai substitusi dan deret geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekurensi: $B_n = 2B_{n-1} + S$, awal $B_0$.</li>
    <li>Substitusi $k = n$: $2^n B_0 + S(2^n - 1) = (B_0 + S)2^n - S$.</li>
    <li>Tafsir: tambahan $S$ tiap jam berperilaku seolah menaikkan koloni awal menjadi $B_0 + S$!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $B_n = 2B_{n-1} + S$, setiap bakteri tambahan $S$ ikut membelah dua pada jam-jam berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel substitusi 4 kolom Bab 8.A untuk menurunkan $(B_0 + S)2^n - S$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $B_0 = 100$, tambahan $S = 50$/jam. $B_1 = 250, B_2 = 550, B_3 = 1.150$. Rumus: $(100 + 50)2^3 - 50 = 150(8) - 50 = 1.150$ (B). Latihan: Bandingkan $B_5$ dengan dan tanpa suntikan $S = 50$/jam!</p>
  <h4>Batas Cakupan</h4>
  <p>Model diskret edukatif.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 2.B, Bab 5.D, dan Bab 8.A. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tambahan $S$ selama $n$ jam hanya menambah $n \cdot S$ (lupa bakteri tambahan ikut membelah!).</p>
  </details>
  <details>
  <summary><h3>C. Model 3: pembelahan disertai persentase kematian tetap</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kasus di mana koloni membelah $2\times$ lalu $p\%$ mati setiap jam ($r = 2(1 - p)$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio efektif $r$ dan membedakan 3 rezim pertumbuhan ($r > 1$, $r = 1$, $r < 1$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio efektif: $r = 2(1 - p)$.</li>
    <li>$r > 1$ ($p < 50\%$): tumbuh eksponensial.</li>
    <li>$r = 1$ ($p = 50\%$): koloni konstan. $r < 1$ ($p > 50\%$): koloni punah menuju $0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang kritis kelangsungan koloni berada tepat pada rasio efektif $r = 1$ ($p = 0{,}5 = 50\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $B_n = r B_{n-1}$ dengan $r = 2(1-p)$, selesaikan $B_n = B_0 r^n$, lalu periksa apakah $r > 1$, $=1$, atau $<1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $B_0 = 1.000$ dan tingkat kematian $p = 25\%$, maka $r = 2(0{,}75) = 1{,}5 > 1$ (tumbuh): $B_2 = 1.000(1{,}5)^2 = 2.250$. Bila $p = 60\%$, $r = 0{,}8 < 1$ (menyusut): $B_2 = 640$. Latihan: Hitung nilai $B_3$ bila $p = 50\%$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva logistik kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 16 (laju pertumbuhan). (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $r = 2 - p$ alih-alih $r = 2(1 - p)$.</p>
  </details>
  <details>
  <summary><h3>D. Model 4: perbandingan dengan pertumbuhan linear ($+D$ tiap jam)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan pertumbuhan linear $L_n = B_0 + nD$ vs. eksponensial $B_n = B_0 \cdot 2^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapan koloni eksponensial melampaui pertumbuhan linear besar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koloni linear: $L_n = L_{n-1} + D \implies L_n = B_0 + nD$.</li>
    <li>Bandingkan nilai di $n = 0, 1, 2, 4, 8, 10$.</li>
    <li>Tunjukkan titik salip dan dominasi eksponensial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $B_0 > 0$ dan $D > 0$, pertumbuhan $B_0 \cdot 2^n$ pasti melampaui $B_0 + nD$ sesudah sejumlah langkah berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 4 kolom $(n, L_n, B_n, B_n - L_n)$ hingga tanda selisih berbalik menjadi positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $B_0 = 100$, linear tambah $D = 500$/jam vs. eksponensial $2\times$/jam. $n=1$: $600$ vs. $200$; $n=3$: $1.600$ vs. $800$; $n=4$: $2.100$ vs. $1.600$; $n=5$: $2.600$ vs. $3.200$ (eksponensial menang tepat di jam ke-5!). Latihan: Hitung selisih $B_{10} - L_{10}$!</p>
  <h4>Batas Cakupan</h4>
  <p>Memperkuat intuisi Bab 16.B.</p>
  <h4>Keterkaitan</h4>
  <p>Sumber: Rosen 2019, Ch. 8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penambahan tetap $D = 500$ lebih besar daripada $2\times$ pada jangka panjang.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi tabel data pengamatan dan batas model</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan rumus $B_n$ terhadap 5 baris data sampel dan menyebutkan 2 keterbatasan biologis model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit solusi lengkap (Bab 10.F) sekaligus menyatakan batas validitas model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kondisi awal $B_0$ dan $B_1..B_4$ memakai rumus tertutup.</li>
    <li>Cek substitusi simbolik ke relasi rekurensi.</li>
    <li>Batas biologis: ruang dan nutrisi terbatas menyebabkan laju nyata melambat (kurva logistik).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model matematika rekursif berlaku akurat selama asumsi dasar (rasio tetap, tak ada batas sumber daya) masih terpenuhi di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan 4 cek Bab 10.F, lalu tuliskan 1 paragraf singkat batas penerapan model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Model 1 ($B_0 = 100$), dalam $n = 48$ jam hasil teoritis $100 \cdot 2^{48} \approx 2{,}8 \times 10^{16}$ bakteri — tak mungkin tertampung di cawan petri kecil! Ini menegaskan bahwa model hanya sah pada fase pertumbuhan awal. Latihan: Sebutkan satu variabel biologis nyata yang belum dimuat pada Model 1–3!</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup sisi pemodelan kritis Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 10.F dan Bab 8.D. (Sumber: Rosen 2019, Ch. 8.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi rumus eksponensial ke $n = 100$ jam tanpa mempertimbangkan batas kapasitas lingkungan.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penutup Buku 13 dan jembatan ke Buku 14–16</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh penguasaan substitusi, penjumlahan, teleskop, dan rekursi pembagian dua serta memetakan kelanjutan rumpun 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kesiapan diri atas 18 bab Buku 13 sebelum masuk akar karakteristik di Buku 14.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: Menguasai substitusi berulang, penjumlahan, dan teleskop pada rekurensi orde 1.</li>
    <li>Cek 2: Mampu menyelesaikan $T(n) = a T(n/b) + f(n)$ untuk $n = b^k$ dan menaksir suku dominannya.</li>
    <li>Cek 3: Siap melangkah ke <em>Buku 14 (Akar Karakteristik Homogen)</em>, <em>Buku 15 (Non-homogen)</em>, dan <em>Buku 16 (Fungsi Pembangkit)</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 13 tuntas bila pembaca mampu memilih metode, menurunkan rumus tertutup, dan memverifikasi hasil untuk rekurensi orde 1 maupun pembagian dua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diagnostik 3 nomor: (1) $a_0 = 2, a_n = 3a_{n-1} + 2$; (2) $b_0 = 1, b_n = b_{n-1} + 2n$; (3) $T(1)=1, T(n) = 2T(n/2) + n$ ($n=2^k$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kunci diagnostik: (1) $a_n = 3^{n+1} - 1$; (2) $b_n = n^2 + n + 1$; (3) $T(n) = n(1 + \log_2 n)$. Latihan: Jelaskan dalam 2 kalimat mengapa $F_n = F_{n-1} + F_{n-2}$ diserahkan ke Buku 14!</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 13; akar karakteristik homogen di <em>Buku 14</em>, non-homogen lanjut di <em>Buku 15</em>, dan fungsi pembangkit di <em>Buku 16</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 13. (Sumber: Rosen 2019, Ch. 8.1–8.3; Levin 2021, §2.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Lanjut ke Buku 14 saat masih sering melakukan galat <em>off-by-one</em> pada batas deret geometri atau kondisi awal $a_1$ vs. $a_0$.</p>
  </details>
</details>

