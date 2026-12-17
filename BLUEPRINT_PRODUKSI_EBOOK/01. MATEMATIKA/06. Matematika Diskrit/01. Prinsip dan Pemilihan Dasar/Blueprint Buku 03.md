<h1>Permutasi Linear: Dengan dan Tanpa Pengulangan</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 06. Matematika Diskrit | Rumpun 01. Prinsip dan Pemilihan Dasar | Berkas: Blueprint Buku 03.md | Sasaran Pembaca: Mahasiswa tahun pertama matematika, ilmu komputer, dan pembelajar mandiri setelah Buku 02 | Prasyarat: Aturan jumlah, aturan kali (Buku 01), serta klasifikasi objek bertanda/serupa dan prinsip pembagian (Buku 02).</p>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas permutasi linear dengan dan tanpa pengulangan, notasi faktorial dan sifat-sifatnya, permutasi sebagian ($P(n,r)$), permutasi multiset atau kata berhuruf sama, pembatasan posisi terlarang pada susunan linear, permutasi bersyarat awal, penerapan pada penyusunan angka dan kursi berderet, serta penaksiran besaran permutasi termasuk pengantar rumus Stirling. Aturan jumlah/kali dasar menjadi milik Buku 01; prinsip pembagian umum dan slot kosong menjadi milik Buku 02; permutasi lingkaran, gelang, dan bersyarat lanjutan menjadi milik Buku 04; kombinasi, koefisien binomial, serta pemilihan multiset menjadi milik Buku 05; dan prinsip sarang merpati menjadi milik Buku 06.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>[S1] Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (ed. ke-8). McGraw-Hill, Bab 6 (§6.3 Permutations and Combinations &amp; §6.5 Generalized Permutations). <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</a></li>
<li>[S2] Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em> (MIT 6.042J, Spring 2015), Bab 14 (§14.3–§14.8 Generalized Product, Division Rule, &amp; Permutations). <a href="https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf">https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</a></li>
<li>[S3] Levin, O. (2016). <em>Discrete Mathematics: An Open Introduction</em> (ed. ke-2), §1.3 Combinations and Permutations. <a href="https://discrete.openmathbooks.org/dmoi2/sec_counting-addmult.html">https://discrete.openmathbooks.org/dmoi2/sec_counting-addmult.html</a></li>
<li>[S4] Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2018). <em>Mathematics for Computer Science</em> (MIT 6.042J, Spring 2018). <a href="https://courses.csail.mit.edu/6.042/spring18/mcs.pdf">https://courses.csail.mit.edu/6.042/spring18/mcs.pdf</a></li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan permutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan permutasi sebagai susunan terurut dari objek-objek dalam barisan linear, membedakannya secara tegas dari pemilihan tak terurut.</p>

  <details>
  <summary><h3>A. Permutasi sebagai susunan terurut</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan makna urutan linear dalam penghitungan diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dua susunan yang memuat himpunan elemen sama tetapi berbeda urutan.</p>
  <h4>Poin bahasan</h4>
  <p>Susunan linear; pasangan berurutan dan tupel-$r$; sensitivitas urutan pada kata, antrean, dan peringkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permutasi-$r$ dari himpunan $S$ berukuran $n$ adalah susunan terurut sepanjang $r$ dari elemen-elemen $S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua konfigurasi $(a,b)$ dan $(b,a)$: berbeda jika $a \neq b$ karena posisi pertama dan kedua bermakna. [S1] [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari `{A, B, C}`, `(A,B)` dan `(B,A)` adalah dua permutasi-2 yang berbeda, sedangkan sebagai himpunan keduanya sama. Latihan: Daftarkan seluruh susunan 2 huruf berbeda dari `{P, Q, R}` (kunci: 6 susunan).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada intuisi urutan linear; rumus tertutup faktorial diperkenalkan pada Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Bertolak dari aturan kali pada Buku 01 dan menjadi fondasi seluruh bab berikutnya pada Buku 03.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan tidak berpengaruh sehingga menyingkirkan susunan hasil pertukaran posisi.</p>
  </details>

  <details>
  <summary><h3>B. Membedakan posisi dan objek</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran indeks posisi sebagai slot berlabel pada susunan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan setiap permutasi sebagai fungsi injektif dari himpunan posisi ke himpunan objek.</p>
  <h4>Poin bahasan</h4>
  <p>Domain indeks posisi $\{1,2,\dots,r\}$; kodomain objek $S$; sifat satu-satu pada permutasi tanpa pengulangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Permutasi tanpa pengulangan adalah pemetaan injektif $f: \{1,\dots,r\} \to S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa apakah suatu daftar sah sebagai permutasi tanpa ulang, cek bahwa setiap objek muncul paling banyak satu kali. [S2] [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengisi posisi Ketua, Sekretaris, dan Bendahara dari 5 calon memetakan `{1,2,3}` ke 5 nama tanpa pengulangan. Latihan: Identifikasi domain dan kodomain untuk urutan 4 pelari finis pertama dari 10 peserta (kunci: domain `{1,2,3,4}`, kodomain himpunan 10 pelari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas permutasi siklik atau gelang (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori fungsi dari dasar himpunan dengan slot berlabel Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara jumlah objek $n$ dan jumlah posisi $r$ saat mendefinisikan pemetaan.</p>
  </details>

  <details>
  <summary><h3>C. Permutasi versus pemilihan tak terurut</h3></summary>
  <p><strong>Catatan:</strong> Memberi garis pemisah awal antara permutasi dan kombinasi tanpa mengambil alih rumus kombinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan secara cepat apakah sebuah soal menuntut permutasi atau pemilihan tak terurut.</p>
  <h4>Poin bahasan</h4>
  <p>Uji tukar posisi; contoh panitia versus pengurus; penanda bahasa dalam soal cerita.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan uji: jika menukar dua objek menghasilkan keluaran baru yang bermakna, soal bersifat permutasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan uji tukar posisi sebelum menulis rumus apa pun; catat alasannya dalam satu kalimat singkat. [S3] [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 3 buku untuk dibaca akhir pekan (urutan tidak penting, bukan permutasi) vs menyusun 3 buku di rak kiri ke kanan (permutasi). Latihan: Klasifikasikan 4 situasi: kode PIN, anggota tim voli, susunan podium juara, isi keranjang buah (kunci: P, non-P, P, non-P).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus kombinasi $C(n,r)$ dan segitiga Pascal dibahas penuh pada Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin pemodelan sebelum masuk ke perhitungan $P(n,r)$.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai permutasi untuk memilih komite setara karena terbiasa mengisi slot berurutan.</p>
  </details>

  <details>
  <summary><h3>D. Visualisasi permutasi dengan pohon keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan diagram pohon terstruktur untuk memverifikasi semua permutasi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar pohon cabang permutasi untuk $n \le 4$ tanpa ada cabang yang terlewat.</p>
  <h4>Poin bahasan</h4>
  <p>Akar pohon, level ke-$k$ sebagai posisi ke-$k$, daun sebagai satu permutasi lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap lintasan dari akar ke daun sepanjang $r$ sisi merepresentasikan tepat satu permutasi-$r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun level 1 dengan $n$ cabang, level 2 dengan $n-1$ cabang tersisa, hingga level $r$. [S1] [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pohon permutasi `{1,2,3}` memiliki 3 cabang awal, masing-masing bercabang 2, lalu 1, menghasilkan $3\times 2\times 1=6$ daun. Latihan: Tentukan jumlah simpul daun untuk pohon susunan 2 huruf dari `{A,B,C,D}` tanpa ulang (kunci: $4\times 3=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram pohon dipakai untuk kasus kecil sebagai verifikasi, bukan alat hitung $n$ besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan metode visual aturan kali Buku 01 menuju notasi faktorial Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menggambar cabang untuk elemen yang sudah dipakai pada level sebelumnya.</p>
  </details>

  <details>
  <summary><h3>E. Transisi dari aturan kali ke bahasa permutasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa notasi permutasi meringkas perkalian menurun yang berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan pola pengisian slot menurun menjadi ekspresi permutasi standar.</p>
  <h4>Poin bahasan</h4>
  <p>Perkalian $n(n-1)\cdots(n-r+1)$; efisiensi notasi simbolik pada bukti kombinatorika.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktorial menurun $(n)_r = n(n-1)\cdots(n-r+1)$ meringkas aturan kali tanpa pengulangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi banyak objek awal $n$ dan banyak langkah $r$, lalu tulis perkalian menurun sebanyak $r$ faktor. [S2] [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengisi 4 posisi berurutan dari 7 kandidat adalah $7\times 6\times 5\times 4 = 840$. Latihan: Tulis bentuk perkalian menurun untuk memilih juara 1 sampai 3 dari 9 tim (kunci: $9\times 8\times 7 = 504$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperkenalkan penyederhanaan rasio faktorial penuh (Bab 2–4).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Bab 1 ke Bab 2 (Notasi faktorial).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan perkalian pada faktor $n-r$ alih-alih $n-r+1$, menghasilkan kelebihan satu faktor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Notasi faktorial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun penguasaan formal notasi faktorial $n!$, definisi $0! = 1$, sifat rekursif, serta teknik penyederhanaan rasio faktorial.</p>

  <details>
  <summary><h3>A. Definisi formal faktorial</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan $n!$ untuk bilangan bulat nonnegatif beserta makna kombinatorialnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menafsirkan $n!$ sebagai hasil kali bilangan bulat positif berurutan.</p>
  <h4>Poin bahasan</h4>
  <p>Simbol $n!$; domain $n \in \mathbb{Z}_{\ge 0}$; tabel nilai awal $1!$ sampai $10!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \ge 1$, $n! = \prod_{k=1}^{n} k = n(n-1)\cdots 2\cdot 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung secara bertahap dengan relasi $k! = k\cdot (k-1)!$ agar menghindari kesalahan aritmetika. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $5! = 5\cdot 4\cdot 3\cdot 2\cdot 1 = 120$, $6! = 6\cdot 120 = 720$. Latihan: Hitung $7!$ dan $8!$ dari nilai $6! = 720$ (kunci: $5040$ dan $40320$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstensi fungsi Gamma untuk bilangan real/kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar aljabar untuk Bab 3, Bab 4, dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $4!+3!$ sebagai $(4+3)! = 7!$ padahal $24+6=30 \neq 5040$.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi dan alasan $0! = 1$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konsistensi $0! = 1$ secara aljabar maupun kombinatorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan minimal dua alasan matematis mengapa $0!$ harus bernilai $1$.</p>
  <h4>Poin bahasan</h4>
  <p>Produk kosong (*empty product*); konsistensi relasi $n! = n(n-1)!$ pada $n=1$; jumlah permutasi himpunan kosong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $1! = 1\cdot 0!$, diperoleh $0! = 1!/1 = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi juga melalui $P(n,n) = n!/0!$: agar sama dengan $n!$, wajib $0!=1$. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hanya ada tepat 1 cara menyusun 0 objek di rak kosong, yaitu tidak meletakkan apa pun. Latihan: Tunjukkan bahwa $P(5,5)$ dan $P(5,0)$ keduanya konsisten hanya jika $0!=1$ (kunci: $5!/0!=120$ dan $5!/5!=1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perdebatan filosofis produk kosong di luar kombinatorika diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin rumus $P(n,r)$ valid untuk seluruh $0 \le r \le n$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $0! = 0$ lalu mengalami pembagian nol pada $n!/0!$.</p>
  </details>

  <details>
  <summary><h3>C. Sifat rekursif dan manipulasi aljabar</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan ekspresi yang memuat faktorial bervariabel $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi ekspresi seperti $(n+2)! / n!$ menjadi polinomial sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $(n+1)! = (n+1)n!$; faktor persekutuan faktorial; penjumlahan faktorial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a \ge b \ge 0$, $a!/b! = a(a-1)\cdots(b+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarkan faktorial yang lebih besar hingga mencapai faktorial penyebut, lalu coret faktor sama. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(n+2)!/n! = (n+2)(n+1)$ dan $7! - 6! = 6!(7-1) = 6\cdot 720 = 4320$. Latihan: Sederhanakan $\frac{(n+1)! - n!}{n!}$ (kunci: $n$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada manipulasi aljabar diskrit, belum membahas limit atau deret pangkat.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan saat membuktikan identitas permutasi pada Bab 4 dan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret angka di dalam tanda faktorial seolah $(2n)!/n! = 2!$.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan rasio faktorial numerik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari overflow kalkulator dengan pembatalan sebelum perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasio faktorial besar tanpa menghitung pembilang dan penyebut penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatalan berpasangan; faktorisasi prima sederhana; keterbatasan presisi integer tetap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \ge r$, $\frac{n!}{(n-r)!}$ dapat dihitung sebagai produk $r$ bilangan terbesar saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ekspansi pembilang sampai $(n-r)!$, batalkan, lalu kalikan sisa faktor dari yang mudah dikelompokkan ke kelipatan 10. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $12!/9! = 12\cdot 11\cdot 10 = 1320$ tanpa perlu menghitung $12! = 479{,}001{,}600$. Latihan: Hitung $20!/18!$ secara mental (kunci: $20\cdot 19 = 380$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis Stirling untuk aproksimasi faktorial raksasa dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Penting bagi soal permutasi sebagian (Bab 4) dan multiset (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menekan tombol faktorial pada $n=100$ di kalkulator hingga muncul error overflow.</p>
  </details>

  <details>
  <summary><h3>E. Persamaan dan pertaksamaan faktorial sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan diskrit yang melibatkan $P(n,r)$ atau rasio faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari nilai bilangan bulat nonnegatif $n$ yang memenuhi persamaan rasio faktorial.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat domain $n \ge r$; reduksi ke persamaan kuadrat/kubik; uji akar bulat nonnegatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(n+1)!/ (n-1)! = k$, maka $(n+1)n = k$ dengan $n \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan faktorial ke bentuk polinomial, cari akar real, lalu pilih hanya akar bilangan bulat yang memenuhi domain. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n!/(n-2)! = 72 \implies n(n-1)=72 \implies n=9$ (tolak $n=-8$). Latihan: Tentukan $n$ jika $(n+1)!/n! = 14$ (kunci: $n=13$).</p>
  <h4>Batas Cakupan</h4>
  <p>Membatasi derajat polinomial efektif maksimal kubik agar fokus tetap pada kombinatorika.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keluwesan aljabar sebelum penerapan soal cerita kompleks.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menolak akar negatif atau pecahan yang tidak valid untuk notasi faktorial.</p>
  </details>

  <details>
  <summary><h3>F. Pertumbuhan super-eksponensial faktorial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju tumbuh $n!$ terhadap $n^k$ dan $2^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara kuantitatif mengapa pencarian brute-force permutasi cepat menjadi tak layak.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $2^n$ vs $n!$ vs $n^n$; titik silang $n=4$ ($4!=24 \gt 2^4=16$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n \ge 4$, berlaku $n! \gt 2^n$; untuk $n \ge 1$, $n! \le n^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio suku berurutan: $(n+1)!/n! = n+1$ yang terus membesar, berbeda dari rasio konstan $2$ pada $2^n$. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $n=10$, $2^{10}=1024$ sedangkan $10!=3{,}628{,}800$ (lebih dari 3500 kali lipat). Latihan: Tentukan bilangan bulat terkecil $n$ sehingga $n! \gt 3^n$ (kunci: $n=7$, karena $7!=5040 \gt 2187$ dan $6!=720 \lt 729$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam rumus Stirling dan taksiran logaritmik ditaruh di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi matematika diskrit dengan kompleksitas algoritmik dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pertumbuhan $n!$ dengan pertumbuhan eksponensial biasa seperti $2^n$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Permutasi seluruh objek berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kasus penuh $r = n$, yaitu menyusun seluruh $n$ objek berbeda dalam satu baris lurus.</p>

  <details>
  <summary><h3>A. Penurunan rumus $P(n,n) = n!$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $P(n,n)=n!$ dengan aturan kali dan induksi matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan membuktikan rumus permutasi penuh dari prinsip dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Permutasi penuh; bijeksi pada himpunan hingga $S$ ($S_n$ secara intuitif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak permutasi seluruh $n$ elemen berbeda adalah $P(n,n) = n!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Basis $n=1$: $1=1!$. Langkah induksi: tempatkan elemen pertama dalam $n$ cara, sisanya dalam $(n-1)!$ cara. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 5 buku berbeda di satu baris rak menghasilkan $5! = 120$ cara. Latihan: Buktikan dengan induksi bahwa 6 lagu berbeda punya $720$ urutan putar (kunci: $6\cdot 5! = 720$).</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur grup simetri $S_n$ (komposisi, siklus, paritas) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Kasus dasar untuk Bab 4 (permutasi sebagian) dan Bab 7–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $n$ secara konstan ($n^n$) saat objek tidak boleh dipakai ulang.</p>
  </details>

  <details>
  <summary><h3>B. Interpretasi slot dan bijeksi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penyusunan baris dengan fungsi bijektif dari himpunan ke dirinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali soal penjadwalan 1-ke-1 sebagai permutasi penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Bijeksi $f: A \to A$; pencocokan sempurna pada graf bipartit kecil secara intuitif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|A|=|B|=n$, maka banyak bijeksi dari $A$ ke $B$ tepat sama dengan $n!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kesamaan kardinalitas $|A|=|B|$ dan syarat tanpa bentrok (injektif). [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasangkan 4 mentor dengan 4 mahasiswa secara 1-ke-1 memberikan $4! = 24$ skema. Latihan: Berapa banyak cara menetapkan 5 tugas unik kepada 5 anggota tim (1 tugas per orang)? (kunci: $5! = 120$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derangement ($D_n$) penuh; cukup kasus posisi terlarang dasar pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep pemetaan Buku 01–02 dengan perhitungan faktorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa syarat bahwa satu objek tidak boleh dipasangkan ke dua posisi sekaligus.</p>
  </details>

  <details>
  <summary><h3>C. Permutasi blok utuh (objek selalu berdampingan)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode pengikatan blok (*block method*) untuk objek yang wajib bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung susunan baris dengan satu atau lebih kelompok objek yang wajib berdampingan.</p>
  <h4>Poin bahasan</h4>
  <p>Super-objek / blok; susunan makro antarblok dan susunan mikro di dalam blok.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $k$ objek dari $n$ diikat menjadi 1 blok, total susunan adalah $(n-k+1)! \cdot k!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikat objek yang harus berdampingan menjadi 1 unit, susun semua unit, lalu kalikan permutasi internal setiap blok. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 orang berbaris dengan 2 sahabat wajib berdampingan: anggap 5 unit $\implies 5! \cdot 2! = 240$. Latihan: 7 buku (3 kalkulus wajib berdampingan, 4 lainnya bebas) disusun di rak (kunci: $5! \cdot 3! = 720$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan kompleks pemisahan blok dengan metode celah (*gap*) diperdalam pada Bab 10–11.</p>
  <h4>Keterkaitan</h4>
  <p>Sering digabung dengan aturan komplemen pada Bab 7 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $(n-k+1)!$ saja dan lupa mengalikan permutasi internal $k!$ di dalam blok.</p>
  </details>

  <details>
  <summary><h3>D. Permutasi penuh dengan metode komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menangani larangan 'tidak boleh berdampingan' untuk pasangan objek tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan komplemen total dikurangi kasus berdampingan untuk pasangan objek.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang semesta $n!$; kejadian terlarang berdampingan $(n-1)! \cdot 2!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tepat 2 objek yang dilarang berdampingan: $n! - 2(n-1)! = (n-2)(n-1)!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total tanpa syarat, kurangi jumlah susunan saat pasangan tersebut diikat sebagai blok. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 orang berfoto dengan A dan B tidak boleh bersebelahan: $5! - 4!\cdot 2! = 120 - 48 = 72$. Latihan: 6 orang berbaris, X dan Y tidak boleh berdampingan (kunci: $720 - 240 = 480$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk 3 objek atau lebih yang tidak boleh saling bersebelahan, komplemen langsung kurang tepat; gunakan metode celah (Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali prinsip komplemen Buku 01 dalam konteks faktorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap larangan untuk 3 objek cukup dikurangi $3!(n-2)!$ sehingga kehilangan kasus 2 objek bersebelahan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar sistematis dan urutan leksikografis</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan pemeringkatan permutasi menurut abjad atau angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan peringkat leksikografis satu permutasi dari himpunan kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan kamus (*lexicographic order*); blok awalan tetap berukuran $(n-1)!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah permutasi sebelum suatu awalan $x$ dihitung dengan menjumlahkan faktorial sisa posisi untuk setiap pilihan lebih kecil dari $x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Iterasi dari posisi kiri ke kanan: hitung banyak elemen tersedia yang lebih kecil dari karakter target, kalikan faktorial sisa slot. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peringkat kata `CAB` dari `{A,B,C}`: awalan `A` (2!), awalan `B` (2!), `CA` lalu `B` (urutan ke-5). Latihan: Tentukan peringkat leksikografis `2413` di antara permutasi `{1,2,3,4}` (kunci: ke-11).</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma `next_permutation` dalam kode komputer dibahas hanya secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih pemahaman struktur blok faktorial dan persiapan Bab 9 (penyusunan angka).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memulai indeks peringkat dari 0 versus 1 tanpa menyatakan konvensi secara eksplisit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Permutasi sebagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan kasus $r \lt n$ saat hanya sebagian dari $n$ objek berbeda yang disusun berderet.</p>

  <details>
  <summary><h3>A. Rumus $P(n,r)$ dan pembuktian dua cara</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $P(n,r) = n!/(n-r)!$ melalui aturan kali langsung dan pembagian permutasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rumus $P(n,r)$ baik lewat pengisian $r$ slot maupun pemotongan ekor $(n-r)!$.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi $P(n,r)$, $^nP_r$, dan $(n)_r$; domain $0 \le r \le n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(n,r) = n(n-1)\cdots(n-r+1) = \frac{n!}{(n-r)!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara 1: isi $r$ slot secara menurun. Cara 2: susun semua $n!$ lalu bagi $(n-r)!$ untuk mengabaikan urutan sisa. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P(8,3) = 8\cdot 7\cdot 6 = 336 = 8!/5!$. Latihan: Hitung $P(10,4)$ dan $P(6,0)$ (kunci: $5040$ dan $1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk objek berbeda tanpa pengulangan; pengulangan dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2 dan Bab 3 serta menjadi prasyarat langsung Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $n!/r!$ karena keliru dengan bentuk dasar kombinasi.</p>
  </details>

  <details>
  <summary><h3>B. Kasus batas $r=0$, $r=1$, dan $r=n$</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perilaku rumus $P(n,r)$ di titik-titik ujung domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan makna kombinatorial $P(n,0)=1$, $P(n,1)=n$, dan $P(n,n)=n!$.</p>
  <h4>Poin bahasan</h4>
  <p>Susunan kosong; pemilihan satu elemen; kasus $r \gt n$ bernilai $0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $r \gt n$ tanpa pengulangan, maka $P(n,r) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa domain sebelum menghitung faktorial agar tidak muncul faktorial bilangan negatif. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 5 pengurus berbeda dari 3 anggota tidak mungkin dilakukan ($0$ cara). Latihan: Evaluasi $P(7,0)$, $P(7,1)$, dan $P(7,8)$ (kunci: $1, 7, 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas notasi ke bilangan real.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah galat domain pada pemodelan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $P(5,6) = 5!/(-1)!$ tanpa menyadari hasilnya adalah $0$.</p>
  </details>

  <details>
  <summary><h3>C. Identitas rekursif $P(n,r)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antar-nilai $P(n,r)$ dengan pemecahan kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $P(n,r) = n\cdot P(n-1,r-1)$ dan $P(n,r) = P(n-1,r) + r\cdot P(n-1,r-1)$.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan posisi pertama; penyertaan atau pengecualian satu elemen istimewa $x^*$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(n,r) = P(n-1,r) + r\cdot P(n-1,r-1)$ untuk $1 \le r \le n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi semua susunan menjadi dua kasus saling lepas: tidak memuat $x^*$ ($P(n-1,r)$) dan memuat $x^*$ pada salah satu dari $r$ posisi. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=5, r=3$: $P(4,3) + 3\cdot P(4,2) = 24 + 3\cdot 12 = 60 = P(5,3)$. Latihan: Verifikasi identitas untuk $n=6, r=2$ (kunci: $20 + 2\cdot 5 = 30$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti aljabar polinomial tidak diperpanjang menjadi deret hypergeometric.</p>
  <h4>Keterkaitan</h4>
  <p>Mencontohkan penalaran argumen kombinatorial yang penting pada Buku 05.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $r$ pada suku kedua karena tidak menghitung pilihan posisi elemen istimewa.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari faktor ganda saat memodelkan slot</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi apakah dua langkah pengisian slot menuntut $P(n,r)$ atau perkalian terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah proses bertahap yang memiliki ukuran himpunan berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap berurutan dengan syarat eksklusif; pembaruan ukuran sisa himpunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tahap 1 memilih $r_1$ dari $n$ dan tahap 2 memilih $r_2$ dari sisa $n-r_1$, total adalah $P(n,r_1)\cdot P(n-r_1,r_2) = P(n,r_1+r_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap objek yang sudah terpilih lalu kurangi $n$ sebelum tahap selanjutnya. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 2 pembicara utama lalu 3 panelis dari 10 orang: $P(10,2)\cdot P(8,3) = 90\cdot 336 = 30{,}240 = P(10,5)$. Latihan: Hitung banyak cara memilih juara 1–2 lalu juara 3–4 dari 7 peserta (kunci: $P(7,2)\cdot P(5,2)=840$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk peran identik tanpa urutan internal (mis. 3 panelis setara), itu bukan permutasi melainkan kombinasi (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali keterkaitan $P(n,r)$ dengan aturan kali Buku 01.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mengurangi jumlah kandidat dari $n$ ke $n-r_1$ pada tahap kedua.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi permutasi sebagian pada seleksi berperingkat</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kasus nyata seperti podium, kode berpola unik, dan jadwal giliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan minimal 3 konteks seleksi berperingkat ke dalam $P(n,r)$.</p>
  <h4>Poin bahasan</h4>
  <p>Podium kejuaraan; jabatan kepengurusan berbeda; rute kunjungan tanpa ulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model langsung berlaku jika semua objek berbeda, tidak boleh berulang, dan tiap posisi memiliki label berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan 3 syarat verifikasi (berbeda, tanpa ulang, berurutan) sebelum menerapkan $P(n,r)$. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 12 pelari, susunan medali emas, perak, perunggu ada $P(12,3)=1320$ cara. Latihan: Dari 8 kota, berapa banyak rencana kunjungan 4 kota berbeda secara berurutan? (kunci: $P(8,4)=1680$).</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah *Traveling Salesperson* optimisasi jarak tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai permutasi sebagian untuk undian hadiah bernilai sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Permutasi dengan pengulangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas susunan linear sepanjang $r$ di mana setiap objek dari $n$ jenis dapat muncul berulang kali.</p>

  <details>
  <summary><h3>A. Aturan pangkat $n^r$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $n^r$ saat pemilihan dilakukan dengan pengembalian (*with replacement*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menerapkan rumus $n^r$ untuk urutan sepanjang $r$ dari alfabet berukuran $n$.</p>
  <h4>Poin bahasan</h4>
  <p>Alfabet $\Sigma$; string panjang $r$ atas $\Sigma$; $|\Sigma^r| = n^r$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak permutasi-$r$ dengan pengulangan dari $n$ objek berbeda adalah $n^r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap posisi dari $1$ sampai $r$ selalu memiliki tepat $n$ pilihan independen; kalikan $n$ sebanyak $r$ kali. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode PIN 4 digit dari `{0..9}` memiliki $10^4 = 10{,}000$ kemungkinan. Latihan: Berapa banyak string biner sepanjang 8 bit? (kunci: $2^8 = 256$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kombinasi dengan pengulangan (*stars and bars*, milik Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung dengan $P(n,r)$ pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar basis dan eksponen, menulis $r^n$ alih-alih $n^r$.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan $n^r$ versus $P(n,r)$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kesamaan, perbedaan, serta rasio besar kedua ruang konfigurasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang intuitif (sebagai rasio cacah) suatu kode bebas karakter berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio $P(n,r)/n^r$; efek pertumbuhan $r$ mendekati $n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $r \ge 2$ dan $n \ge 2$, selalu berlaku $P(n,r) \lt n^r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tiap faktor: $n(n-1)\cdots(n-r+1) \lt n\cdot n\cdots n$. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $10^4=10{,}000$ PIN 4 digit, hanya $P(10,4)=5{,}040$ (50,4%) yang semua digitnya berbeda. Latihan: Berapa persen string 3 huruf dari 26 huruf yang bebas huruf kembar? (kunci: $P(26,3)/26^3 = 15600/17576 \approx 88{,}76\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan analitik paradigma ulang tahun (*birthday paradox*) dibahas pada cabang probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam kepekaan terhadap dampak syarat 'tanpa pengulangan'.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira separuh dari semua PIN panjang berapa pun selalu unik tanpa mengecek rasio.</p>
  </details>

  <details>
  <summary><h3>C. Permutasi berulang dengan alfabet campuran</h3></summary>
  <p><strong>Catatan:</strong> Menangani susunan di mana slot berbeda memiliki ukuran alfabet yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan pangkat berbeda sesuai posisi (mis. pelat nomor, kode inventaris).</p>
  <h4>Poin bahasan</h4>
  <p>Produk ukuran alfabet $\prod_{i=1}^r |\Sigma_i|$; pola tetap huruf-angka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika posisi $1..a$ diambil dari $n_1$ pilihan dan posisi selanjutnya dari $n_2$ pilihan, total adalah $n_1^a \cdot n_2^b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan slot berdasarkan alfabet yang diizinkan, terapkan aturan pangkat tiap kelompok, lalu kalikan. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode berupa 2 huruf kapital lalu 3 digit angka: $26^2 \cdot 10^3 = 676{,}000$ kode. Latihan: Hitung banyak kode 3 huruf vokal lalu 2 digit genap (kunci: $5^3 \cdot 5^2 = 3125$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata bahasa formal atau ekspresi reguler umum.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan alami aturan kali Buku 01 dengan eksponensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan ukuran alfabet $n_1+n_2$ alih-alih mengalikan per posisi.</p>
  </details>

  <details>
  <summary><h3>D. Batas panjang variabel: 'paling banyak $k$ karakter'</h3></summary>
  <p><strong>Catatan:</strong> Menghitung string yang panjangnya berkisar dari $1$ sampai $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan deret geometri $\sum_{r=1}^{k} n^r$ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang tetap versus panjang variabel; kasus string kosong ($r=0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total string tak kosong panjang $\le k$: $\sum_{r=1}^{k} n^r = \frac{n(n^k - 1)}{n-1}$ untuk $n \gt 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kasus menurut panjang $r$ (saling lepas), hitung $n^r$ tiap kasus, lalu jumlahkan. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 1 hingga 3 digit biner tak kosong: $2^1+2^2+2^3 = 14$ kode. Latihan: Hitung kode 1 hingga 2 huruf kapital (kunci: $26 + 676 = 702$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus $n=1$ harus ditangani terpisah (hasilnya $k$) agar tak membagi nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan aturan jumlah Buku 01 dan aturan pangkat Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $n^k$ saja dan melupakan string yang panjangnya kurang dari $k$.</p>
  </details>

  <details>
  <summary><h3>E. Syarat 'minimal satu pengulangan' via komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konfigurasi yang mengandung setidaknya satu karakter duplikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai komplemen untuk masalah duplikasi tanpa jebakan hitung ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen: 'semua berbeda'; total $n^r - P(n,r)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak string panjang $r$ yang memiliki minimal satu elemen berulang adalah $n^r - P(n,r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total tanpa syarat ($n^r$), kurangi yang seluruhnya unik ($P(n,r)$). [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: String 3 digit yang punya setidaknya satu digit kembar: $10^3 - P(10,3) = 1000 - 720 = 280$. Latihan: Hitung kata 4 huruf dari `{A,B,C,D,E}` yang memuat minimal satu huruf ulang (kunci: $625 - 120 = 505$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode ini hanya untuk 'minimal satu pengulangan' tanpa membatasi frekuensi eksak tiap huruf.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 6 (frekuensi tetap per huruf) dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memilih 'posisi kembar' lalu mengisi sisa slot tanpa mengoreksi kasus tiga huruf kembar sekaligus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Permutasi kata berhuruf sama</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari permutasi multiset, yaitu menyusun objek yang sebagian jenisnya identik.</p>

  <details>
  <summary><h3>A. Rumus permutasi multiset dengan pembagian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $n! / (n_1! n_2! \cdots n_k!)$ dari penandaan berlebih lalu pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung banyak anagram kata yang memiliki huruf berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Multiset $\{n_1\cdot a_1, \dots, n_k\cdot a_k\}$ dengan $\sum_{i=1}^k n_i = n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak permutasi unik adalah $\frac{n!}{n_1! n_2! \cdots n_k!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua huruf identik agar sementara berbeda ($n!$), lalu bagi $n_i!$ untuk tiap jenis huruf yang dipertukarkan secara internal. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kata `MATEMATIKA` (10 huruf: M=2, A=3, T=2, E=1, I=1, K=1): $\frac{10!}{2!3!2!} = \frac{3{,}628{,}800}{24} = 151{,}200$. Latihan: Hitung anagram `STATISTIKA` (kunci: $\frac{10!}{2!3!2!2!} = 75{,}600$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat aljabar koefisien multinomial di luar interpretasi penyusunan kata.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung prinsip pembagian Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan jumlah jenis huruf berbeda alih-alih hasil kali faktorial frekuensi tiap huruf.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan alternatif via penempatan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan keterhubungan rumus multinomial dengan pengisian slot bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan penyebut faktorial dari sudut pandang pemilihan kelompok posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengisian posisi huruf satu jenis demi satu jenis; konsistensi independen dari urutan pemrosesan jenis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{n!}{n_1!(n-n_1)!} \cdot \frac{(n-n_1)!}{n_2!(n-n_1-n_2)!} \cdots = \frac{n!}{n_1!n_2!\cdots n_k!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan pembatalan teleskopik antar-penyebut dan pembilang sehingga urutan pengerjaan jenis huruf tidak mengubah hasil. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk `MISSISSIPPI` (11 huruf: M=1, I=4, S=4, P=2), hasilnya $\frac{11!}{1!4!4!2!} = 34{,}650$. Latihan: Hitung anagram `KAKAK` (kunci: $\frac{5!}{3!2!} = 10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan notasi rasio faktorial tanpa memajukan teori kombinasi penuh (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keterkaitan erat antara permutasi multiset dan koefisien multinomial.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan frekuensi $\sum n_i$ sehingga tidak sama dengan $n$.</p>
  </details>

  <details>
  <summary><h3>C. Anagram dengan huruf tertentu berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metode blok (Bab 3) dengan permutasi multiset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung anagram saat sekelompok huruf identik atau berbeda wajib bersebelahan.</p>
  <h4>Poin bahasan</h4>
  <p>Blok huruf identik (permutasi internal $=1$) vs blok huruf berbeda (permutasi internal multiset).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika blok berisi $m$ huruf identik, kalikan permutasi unit makro dengan $1$ (bukan $m!$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikat huruf yang harus berdampingan sebagai 1 karakter baru, hitung permutasi multiset unit makro, lalu kalikan permutasi internal blok. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anagram `BANANA` dengan ketiga `A` berdampingan: unit `{AAA, B, N, N}` ada $\frac{4!}{2!}=12$ cara (bukan $12\cdot 3!$). Latihan: Anagram `MAMA` dengan kedua `M` berdampingan (kunci: $\frac{3!}{2!}=3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kasus 'tidak berdampingan', beralih ke metode celah pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan umum akibat mengaplikasikan $m!$ secara mekanis pada blok identik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $m!$ untuk permutasi internal blok yang seluruh hurufnya sama.</p>
  </details>

  <details>
  <summary><h3>D. Anagram dengan posisi awal/akhir tetap</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan permutasi multiset yang beberapa posisinya dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi frekuensi huruf dan panjang $n$ setelah mengunci karakter tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi terkunci; pembaruan vektor frekuensi $(n_1, \dots, n_k)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah satu huruf jenis $j$ dikunci di posisi tertentu, sisa susunan dihitung dengan $n'=n-1$ dan $n_j'=n_j-1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kondisi awal dan akhir melibatkan huruf identik yang sama, hanya kurangi 2 dari $n_j$ sekali tanpa mengalikan 2!. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anagram `LEVEL` yang dimulai dan diakhiri `L`: sisa `EVE` ($\frac{3!}{2!}=3$ cara). Latihan: Anagram `RADAR` yang diawali `R` (kunci: sisa `ADAR` $\implies \frac{4!}{2!}=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika huruf awal dan akhir harus berbeda tetapi jenisnya memiliki beberapa kandidat, pecah kasus (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Latihan penting untuk Bab 7 dan Bab 9 (angka berdigit kembar).</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membiarkan frekuensi huruf yang sudah dikunci utuh pada penyebut.</p>
  </details>

  <details>
  <summary><h3>E. Jalur kisi persegi panjang sebagai anagram kata</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan langkah kanan (R) dan atas (U) menjadi permutasi kata dua huruf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak jalur terpendek pada kisi $(a \times b)$ sebagai anagram string `R...RU...U`.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah monoton $a$ ke kanan dan $b$ ke atas; panjang total $a+b$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak jalur terpendek dari $(0,0)$ ke $(a,b)$ adalah $\frac{(a+b)!}{a!b!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kodekan setiap jalur sebagai kata panjang $a+b$ yang memuat tepat $a$ huruf `R` dan $b$ huruf `U`. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur dari $(0,0)$ ke $(3,2)$ sama dengan anagram `RRRUU`: $\frac{5!}{3!2!}=10$. Latihan: Hitung jalur terpendek dari $(0,0)$ ke $(4,3)$ (kunci: $\frac{7!}{4!3!}=35$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jalur dengan halangan kompleks atau angka Catalan berada di luar cakupan Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh isomorfisme klasik yang memperkaya wawasan kombinatorika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah titik sudut (bukan jumlah langkah sisi) sebagai nilai $a$ dan $b$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Permutasi dengan posisi terlarang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembatasan yang melarang objek tertentu menempati satu atau beberapa posisi spesifik.</p>

  <details>
  <summary><h3>A. Satu objek dilarang pada satu posisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung permutasi penuh dengan tepat satu larangan posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kasus satu larangan baik secara langsung maupun melalui komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>Larangan tunggal $f(i) \neq x$; ruang bebas $n!$ vs ruang terlarang $(n-1)!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak permutasi $n$ objek dengan 1 objek dilarang di 1 posisi adalah $n! - (n-1)! = (n-1)(n-1)!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara langsung: isi posisi terlarang ($n-1$ pilihan) lalu sisa $(n-1)!$; cara komplemen: total dikurangi yang melanggar. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 orang berfoto dengan A tidak boleh di ujung kiri: $4\cdot 4! = 96$ cara. Latihan: 6 buku disusun dengan buku Matematika tidak boleh di posisi pertama (kunci: $5\cdot 5! = 600$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke papan larangan (*rook polynomial*) atau derangement umum penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi kasus terlarang bertingkat pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi $(n-1)!$ dua kali saat menerjemahkan frasa 'bukan di posisi pertama'.</p>
  </details>

  <details>
  <summary><h3>B. Satu objek dilarang pada beberapa posisi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas larangan tunggal menjadi larangan terhadap sekumpulan posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan objek paling terbatas terlebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip *most restricted first*; $k$ posisi terlarang dari $n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika 1 objek dilarang di $k$ posisi, tersedia $n-k$ posisi sah baginya, sehingga total adalah $(n-k)(n-1)!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih posisi untuk objek terlarang terlebih dahulu ($n-k$ cara), lalu susun $n-1$ objek lain bebas ($(n-1)!$). [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 orang berbaris, A tidak boleh di kedua ujung: A punya $4$ pilihan posisi, sisanya $5!$, total $4\cdot 120 = 480$. Latihan: 5 orang berbaris, B tidak boleh di posisi 1, 2, maupun 3 (kunci: $2\cdot 4! = 48$).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode berlaku langsung jika hanya satu objek yang terikat syarat posisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan strategi prioritas slot Buku 02 dengan faktorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dari ujung kiri ke kanan secara kaku sehingga terpaksa membagi banyak kasus.</p>
  </details>

  <details>
  <summary><h3>C. Dua larangan terpisah: prinsip inklusi-eksklusi awal</h3></summary>
  <p><strong>Catatan:</strong> Menangani dua larangan berbeda tanpa melakukan pengurangan ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $|A \cup B| = |A| + |B| - |A \cap B|$ pada dua larangan posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Dua kejadian larangan: mis. A bukan di posisi 1 dan B bukan di posisi $n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak susunan sah $= n! - 2(n-1)! + (n-2)!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi masing-masing pelanggaran tunggal, lalu tambahkan kembali kasus saat kedua pelanggaran terjadi serentak. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 orang berbaris, A bukan di posisi 1 dan B bukan di posisi 4: $4! - 2\cdot 3! + 2! = 24 - 12 + 2 = 14$. Latihan: 5 orang berbaris, A bukan di posisi 1 dan B bukan di posisi 5 (kunci: $120 - 48 + 6 = 78$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk lebih dari 3 larangan kompleks, PIE penuh dipelajari pada rumpun lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip inklusi-eksklusi dua himpunan dari Buku 01.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $n! - (n-1)! - (n-1)!$ dan lupa menambahkan kembali irisan $(n-2)!$.</p>
  </details>

  <details>
  <summary><h3>D. Larangan pada posisi yang sama (konflik slot)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kasus dua atau lebih objek sama-sama dilarang menempati satu slot tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan pengisian slot sehingga tidak terjadi irisan ganda.</p>
  <h4>Poin bahasan</h4>
  <p>Slot terlarang bersama; pilihan tersisa $n-m$ untuk slot tersebut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $m$ objek dilarang di posisi 1, isi posisi 1 dalam $n-m$ cara lalu sisa dalam $(n-1)!$ cara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi slot yang paling banyak larangannya terlebih dahulu; verifikasi tak ada syarat lain yang terpengaruh. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 orang berbaris, A dan B sama-sama dilarang di posisi 1: isi posisi 1 dari 4 orang lain, lalu $5!$, total $4\cdot 120 = 480$. Latihan: 5 pelari, X dan Y tidak boleh di lintasan 1 (kunci: $3\cdot 24 = 72$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tak ada pembatasan tambahan di slot lain.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kasus 7C sehingga pembaca tahu perbedaan konflik berbeda-slot vs sama-slot.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $(n-k)(n-1)!$ secara salah saat syarat mengikat satu posisi bukan satu objek.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar intuisi *derangement* untuk $n=3$ dan $n=4$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh klasik 'tidak satu pun objek berada di posisi asalnya' untuk kasus kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar dan menghitung $D_2$, $D_3$, dan $D_4$ secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Permutasi tanpa titik tetap (*fixed-point free permutation*); notasi $D_n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai awal: $D_1 = 0$, $D_2 = 1$, $D_3 = 2$, $D_4 = 9$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar lengkap untuk $n=3$ dan PIE atau hitung langsung per kasus untuk $n=4$. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 surat dimasukkan ke 3 amplop berlabel berbeda sehingga tak ada satu pun masuk amplop benar: hanya `(2,3,1)` dan `(3,1,2)` ($D_3=2$). Latihan: Verifikasi $D_4 = 4! - \binom{4}{1}3! + \binom{4}{2}2! - \binom{4}{3}1! + 0!$ (kunci: $24 - 24 + 12 - 4 + 1 = 9$).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus umum $D_n = n!\sum_{k=0}^n (-1)^k/k!$ dan hampiran $n!/e$ dipelajari penuh di cabang inklusi-eksklusi.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jembatan rasa ingin tahu menuju lanjutan kombinatorika.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $D_n$ sama dengan $n! - n$ (melupakan tumpang tindih titik tetap).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Permutasi bersyarat awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani syarat ketergantungan dua tahap sederhana sebelum memasuki permutasi bersyarat lanjutan pada Buku 04.</p>

  <details>
  <summary><h3>A. Syarat ketergantungan antar-slot (pemecahan kasus)</h3></summary>
  <p><strong>Catatan:</strong> Melatih strategi memecah kasus saling lepas saat pilihan slot 2 bergantung pada slot 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan pengisian langsung macet dan harus dipecah menjadi 2 kasus bersih.</p>
  <h4>Poin bahasan</h4>
  <p>Independensi jumlah pilihan antar-slot; kasus saling lepas dan lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika banyak pilihan slot $j$ berubah tergantung objek di slot $i$, partisi menurut nilai di slot $i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek setiap cabang: apakah jumlah pilihan langkah selanjutnya konstan? Jika tidak, pecah cabang menurut kategori pemicu. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 3 digit berbeda dengan syarat digit terakhir genap dan digit pertama $\neq 0$: pecah jadi (akhir $=0$) dan (akhir $\in \{2,4,6,8\}$). Latihan: Jelaskan mengapa kasus akhir $=0$ dan akhir $\neq 0$ menghasilkan banyak pilihan digit pertama yang berbeda (kunci: 9 pilihan vs 8 pilihan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan teori probabilitas bersyarat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan kunci sebelum Bab 9 (angka) dan Bab 10 (kursi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan langsung jumlah pilihan rata-rata tanpa memecah kasus.</p>
  </details>

  <details>
  <summary><h3>B. Syarat 'objek A di sebelah kiri objek B'</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan simetri urutan relatif untuk dua objek tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung permutasi dengan urutan relatif tetap di antara 2 atau $k$ objek.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan relatif (*relative order*); prinsip pembagian simetri $k!$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $n!$ permutasi, tepat $n!/2$ menempatkan A di sebelah kiri B (tidak harus berdampingan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan setiap permutasi dengan bayangan yang menukar A dan B; karena simetris, bagi $2!$ (atau $k!$ untuk $k$ objek). [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 orang berbaris dengan Budi selalu di depan Ani: $5!/2 = 60$ cara. Latihan: 6 orang berbaris dengan urutan tinggi badan `A < B < C` (tidak harus rapat) (kunci: $6!/3! = 120$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk urutan relatif tanpa jarak tetap; kasus 'A tepat di kiri B' adalah blok tunggal $(n-1)!$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali prinsip pembagian Buku 02 dengan permutasi linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'A di kiri B' sama dengan 'A tepat di sebelah kiri B'.</p>
  </details>

  <details>
  <summary><h3>C. Syarat 'minimal satu' dengan dua kelompok objek</h3></summary>
  <p><strong>Catatan:</strong> Menghitung susunan yang memuat sedikitnya satu objek dari kategori prioritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan syarat 'minimal satu' pada permutasi-$r$ melalui komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan total $P(n,r)$; komplemen 'tak satu pun dari kelompok A'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak susunan memuat minimal 1 objek A $= P(n,r) - P(n-|A|, r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan terlebih dahulu apakah $r \le n-|A|$; jika tidak, komplemen bernilai $0$. [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 4 pria dan 5 wanita, pilih Ketua, Sekretaris, Bendahara dengan minimal 1 wanita: $P(9,3) - P(4,3) = 504 - 24 = 480$. Latihan: Dari 3 huruf vokal dan 4 konsonan, susun 4 huruf berbeda memuat minimal 1 vokal (kunci: $P(7,4) - P(4,4) = 840 - 24 = 816$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk syarat 'tepat $k$' dari kelompok A, gunakan pemilihan lalu permutasi (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali efisiensi komplemen pada seleksi berperingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $3\cdot P(5,1)\cdot P(8,2)$ yang menghitung ganda susunan berisi 2 atau 3 wanita.</p>
  </details>

  <details>
  <summary><h3>D. Syarat 'keduanya hadir bersama atau tidak sama sekali'</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ketergantungan biner antar dua objek dalam permutasi sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah menjadi dua kasus saling lepas: sama-sama tidak dipilih atau sama-sama dipilih.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan terikat (A dan B); posisi pilihan pasangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= P(n-2, r) + P(r,2)\cdot P(n-2, r-2)$ untuk $r \ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kasus 1: pilih $r$ dari $n-2$ sisanya. Kasus 2: tempatkan A dan B di 2 dari $r$ slot ($P(r,2)$), isi $r-2$ slot tersisa. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 3 pengurus dari 6 orang dengan A dan B wajib bersama jika terpilih: $P(4,3) + P(3,2)\cdot P(4,1) = 24 + 6\cdot 4 = 48$. Latihan: Ulangi untuk 4 pengurus dari 6 orang (kunci: $P(4,4) + P(4,2)\cdot P(4,2) = 24 + 144 = 168$).</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat bersyarat bertingkat lebih dalam menjadi fokus Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun ketelitian dalam menjaga kohesi kasus saling lepas.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan $P(r,2)$ pilihan posisi untuk pasangan A dan B ketika keduanya ikut.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pohon strategi permutasi bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur keputusan tiga langkah untuk memilih metode penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara blok, komplemen, simetri, atau pemecahan kasus sebelum mulai menghitung.</p>
  <h4>Poin bahasan</h4>
  <p>Peta keputusan empat cabang: objek terlarang, blok berdampingan, urutan relatif, ketergantungan antar-slot.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur: identifikasi syarat ketat $\to$ uji apakah komplemen lebih pendek $\to$ uji independensi slot $\to$ hitung dan cek ulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nama strategi yang dipilih sebelum menuliskan angka faktorial pertama. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Minimal 1 vokal' mengarah ke komplemen; 'A sebelum B' ke simetri $n!/2$; 'akhir genap & awal $\neq 0$' ke pemecahan kasus. Latihan: Tentukan strategi tercepat untuk 4 deskripsi syarat singkat yang diberikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan rumus baru, melainkan sintesis heuristik Bab 7–8.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok bab teori inti sebelum masuk ke aplikasi spesifik Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis rumus tanpa memeriksa adanya konflik antar-syarat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Permutasi pada penyusunan angka</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip permutasi linear pada pembentukan bilangan bulat berbasis desimal.</p>

  <details>
  <summary><h3>A. Syarat digit terdepan tidak boleh nol</h3></summary>
  <p><strong>Catatan:</strong> Membedah kendala utama pembentukan bilangan $k$-digit valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bilangan $k$-digit dengan dan tanpa pengulangan digit.</p>
  <h4>Poin bahasan</h4>
  <p>Angka $k$-digit valid: $d_1 \in \{1,\dots,9\}$; sisa $d_2..d_k \in \{0,\dots,9\}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan ulang: $9\cdot 10^{k-1}$. Tanpa ulang: $9\cdot P(9,k-1)$ untuk $1 \le k \le 10$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu isi digit paling kiri ($d_1$) lebih dahulu karena nol di depan mengubah panjang bilangan. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banyak bilangan 3-digit berdigit berbeda adalah $9\cdot 9\cdot 8 = 648$. Latihan: Hitung bilangan 4-digit dari `{0,1,2,3,4}` tanpa pengulangan (kunci: $4\cdot 4\cdot 3\cdot 2 = 96$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan 1-digit '0' diperlakukan terpisah bila konteks mengikutsertakannya.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 4 dan Bab 5 dengan satu pembatasan posisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $P(10,3)=720$ dan mengikutsertakan bilangan seperti `045` sebagai 3-digit.</p>
  </details>

  <details>
  <summary><h3>B. Syarat paritas: bilangan genap dan ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan larangan $d_1 \neq 0$ dengan aturan digit satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah kasus secara tepat saat `0` tersedia dalam himpunan digit.</p>
  <h4>Poin bahasan</h4>
  <p>Digit satuan genap $\{0,2,4,6,8\}$ dan ganjil $\{1,3,5,7,9\}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk genap tanpa ulang dari `{0..9}`: kasus akhir `0` ($P(9,k-1)$) + kasus akhir `\{2,4,6,8\}` ($4\cdot 8\cdot P(8,k-2)$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ganjil, isi satuan dulu (5 pilihan), lalu $d_1$ (8 pilihan karena `0` dan satuan ganjil terpakai), lalu sisa. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 3-digit genap berdigit berbeda dari `{0..9}`: $9\cdot 8 + 4\cdot 8\cdot 8 = 72 + 256 = 328$. Latihan: Cek konsistensi dengan total 3-digit berbeda ($648$) dikurangi ganjil ($5\cdot 8\cdot 8=320$): $648-320=328$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji silang genap + ganjil = total adalah kebiasaan verifikasi wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung pemecahan kasus dari Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi satuan genap langsung 5 pilihan lalu mengasumsikan $d_1$ selalu 8 pilihan.</p>
  </details>

  <details>
  <summary><h3>C. Syarat besaran: lebih besar atau lebih kecil dari batas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bilangan yang melampaui ambang numerik tertentu (mis. $\gt 4000$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi berdasarkan digit awal yang menentukan ketaksamaan.</p>
  <h4>Poin bahasan</h4>
  <p>Ambang batas $M$; awalan ketat lebih besar ($\gt$) dan awalan sama dengan ($=$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecah menurut posisi digit paling kiri tempat bilangan mulai berbeda dari $M$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $M$ bukan batas rapi (mis. $>3450$), urai secara bertingkat: ribuan $\ge 4$, ribuan $=3$ & ratusan $\ge 5$, dst. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 4-digit berbeda dari `{1,2,3,4,5,6}` yang $\gt 4000$: digit pertama $\in \{4,5,6\}$ (3 cara), sisa $P(5,3)=60$, total $180$. Latihan: Hitung bilangan 3-digit berbeda dari `{0,1,2,3,4,5}` yang $\lt 300$ (kunci: $d_1 \in \{1,2\} \implies 2\cdot 5\cdot 4 = 40$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi bilangan prima atau faktorisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih berpikir leksikografis dari Bab 3 pada konteks numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah angka batas $M$ sendiri ikut terhitung ('lebih dari' vs 'sekurang-kurangnya').</p>
  </details>

  <details>
  <summary><h3>D. Syarat keterbagian sederhana (habis dibagi 5, 4, atau 3)</h3></summary>
  <p><strong>Catatan:</strong> Memadukan kriteria keterbagian aritmetika modular dengan permutasi digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan syarat habis dibagi 5, 4, dan 3 menggunakan aturan digit.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria: mod 5 (akhir 0/5); mod 4 (dua digit akhir mod 4); mod 3 (jumlah digit mod 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selesaikan syarat digit pengunci terlebih dahulu (satuan untuk mod 5, dua digit akhir untuk mod 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mod 5 tanpa ulang dengan `0` tersedia, pecah menjadi akhir `0` dan akhir `5`. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 3-digit berbeda dari `{0,1,2,3,4,5}` habis dibagi 5: akhir `0` ($5\cdot 4=20$) + akhir `5` ($4\cdot 4=16$) $= 36$. Latihan: Hitung bilangan 3-digit berbeda dari `{1,2,3,4,5}` habis dibagi 4 (akhir `12,24,32,44(tolak),52` $\implies 4\cdot 3 = 12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria keterbagian 7 dan 11 dibahas di teori bilangan, bukan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh kolaborasi apik antara teori bilangan dasar dan kombinatorika.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengikutsertakan pasangan akhir kembar seperti `44` saat disyaratkan digit berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Angka dengan digit kembar (multiset numerik)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan permutasi multiset (Bab 6) dengan larangan `0` di depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak bilangan berbeda yang dibentuk dari sekumpulan digit yang memuat pengulangan.</p>
  <h4>Poin bahasan</h4>
  <p>Permutasi multiset dikurangi susunan yang berawalan nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total valid $= \frac{n!}{n_0! n_1! \cdots n_9!} - \frac{(n-1)!}{(n_0-1)! n_1! \cdots n_9!}$ jika $n_0 \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan komplemen: hitung semua anagram digit, kurangi semua yang diawali `0`. [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 5-digit dari `{0,1,1,2,2}`: total $\frac{5!}{1!2!2!}=30$, awalan `0` ada $\frac{4!}{2!2!}=6$, valid $= 24$. Latihan: Hitung bilangan 4-digit dari `{0,0,3,4}` (kunci: $12 - 6 = 6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan seluruh digit dalam multiset digunakan untuk membentuk bilangan sepanjang $n$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 dan Bab 9A dalam satu rumus bersih.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi lagi dengan $n_0!$ pada kasus awalan nol alih-alih $(n_0-1)!$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Permutasi pada kursi berderet</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari pemodelan posisi duduk dalam satu baris lurus (kursi bernomor) beserta kendala sosial dan geometris.</p>

  <details>
  <summary><h3>A. Kursi penuh versus kursi bersisa ($k \lt m$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan banyak orang sama dengan kursi dan orang lebih sedikit dari kursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penempatan $k$ orang pada $m$ kursi berderet bernomor.</p>
  <h4>Poin bahasan</h4>
  <p>Kursi sebagai domain/kodomain; $k$ orang ke $m$ kursi ($k \le m$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $k \le m$, banyak cara duduk adalah $P(m,k) = \frac{m!}{(m-k)!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Anggap kursi sebagai objek berlabel dan pilih $k$ kursi berurutan untuk masing-masing orang. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 penonton duduk di 7 kursi bioskop berderet: $P(7,4) = 840$ cara. Latihan: 3 orang memilih kursi di deretan 5 kursi kosong (kunci: $P(5,3)=60$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika kursi tersisa dianggap tak dibedakan secara posisi, itu bukan deret bernomor.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4 pada ruang fisik 1D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $P(k,m)$ atau bingung mana yang menjadi $n$ dan $r$.</p>
  </details>

  <details>
  <summary><h3>B. Kursi kosong yang harus berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi metode blok untuk kursi tak terisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlakukan kursi kosong sebagai blok atau objek identik.</p>
  <h4>Poin bahasan</h4>
  <p>$m-k$ kursi kosong sebagai blok tunggal yang menempati satu celah di antara $k$ orang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika semua $m-k$ kursi kosong wajib rapat: $k! \cdot (k+1)$ cara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun $k$ orang dulu ($k!$), lalu tempatkan blok kursi kosong di salah satu dari $k+1$ posisi (termasuk ujung). [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 orang duduk di 6 kursi dengan 2 kursi kosong bersebelahan: $4! \cdot 5 = 120$. Latihan: 3 orang duduk di 6 kursi dengan 3 kursi kosong bersebelahan (kunci: $3! \cdot 4 = 24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika kursi kosong wajib terpisah, gunakan metode celah (Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Mengilustrasikan dualitas pandang antara menggeser orang dan menggeser ruang kosong.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $(m-k)!$ untuk kursi kosong seolah kursi kosong berbeda satu sama lain.</p>
  </details>

  <details>
  <summary><h3>C. Pasangan kursi ujung dan kursi tengah</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan syarat simetri posisi duduk khusus seperti di ujung baris atau tepat di tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi posisi ujung/tengah terlebih dahulu sebelum mengacak sisa kursi.</p>
  <h4>Poin bahasan</h4>
  <p>Kursi bernomor $1..m$; ujung $\{1,m\}$; tengah $m/2+1$ jika $m$ ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih penempatan orang khusus di posisi ujung/tengah, lalu kalikan $(n-j)!$ sisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua orang berbeda (A dan B) harus duduk di ujung: $2! \cdot (n-2)!$. [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 7 orang duduk berderet, 2 pemimpin harus menempati dua ujung: $2! \cdot 5! = 240$. Latihan: 5 orang duduk berderet, moderator wajib duduk di kursi tengah (kunci: $1 \cdot 4! = 24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Meja bundar (tidak punya ujung) dibahas pada Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan pentingnya sifat topologi garis lurus berujung.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $2!$ saat dua orang di ujung dapat saling bertukar kiri dan kanan.</p>
  </details>

  <details>
  <summary><h3>D. Blok pasangan berjajar lebih dari satu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penempatan beberapa pasangan terikat secara serentak di deretan kursi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan beberapa pasangan menjadi super-objek dan mengalikan permutasi internalnya.</p>
  <h4>Poin bahasan</h4>
  <p>$p$ pasangan terpisah dari $n$ orang $\implies n-p$ unit makro.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= (n-p)! \cdot (2!)^p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikat masing-masing pasangan terlebih dahulu, hitung unit makro tersisa, lalu kalikan $2!$ per pasangan. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 pasang suami-istri (6 orang) duduk berderet berdampingan dengan pasangannya: $3! \cdot (2!)^3 = 6\cdot 8 = 48$. Latihan: 4 pasang kembar (8 orang) duduk berdampingan tiap pasangan (kunci: $4! \cdot 2^4 = 384$).</p>
  <h4>Batas Cakupan</h4>
  <p>Memastikan pasangan tidak saling tumpang tindih keanggotaannya.</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung metode blok Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $2!$ sekali saja, bukan dipangkatkan sebanyak jumlah pasangan $p$.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung susunan dengan syarat jarak tetap</h3></summary>
  <p><strong>Catatan:</strong> Menangani kendala dua orang tertentu dipisahkan tepat $d$ orang di antara mereka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak pilihan pasangan kursi yang memenuhi jarak tetap $d$.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks kursi $(i, i+d+1)$ dengan $1 \le i \le n - d - 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= 2 \cdot (n - d - 1) \cdot (n - 2)!$ untuk 2 orang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berapa banyak posisi sah untuk orang di kiri ($n-d-1$), kalikan $2$ untuk pertukaran A/B, kalikan $(n-2)!$ sisa orang. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 orang duduk berderet, A dan B dipisahkan tepat 2 orang di antara mereka: posisi `(1,4), (2,5), (3,6)` (3 pasang) $\implies 2\cdot 3\cdot 4! = 144$. Latihan: 5 orang duduk berderet, A dan B terpisah tepat 1 orang (kunci: $2\cdot 3\cdot 3! = 36$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jarak minimum ('minimal $d$ orang di antara') dihitung dengan menjumlahkan semua $d$ valid.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan pemikiran celah untuk Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $n-d$ alih-alih $n-d-1$ untuk jumlah pasangan indeks valid.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Permutasi dengan dua kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari penyusunan linear yang melibatkan dua kategori berbeda (mis. pria/wanita, buku A/buku B) dengan aturan blok, selang-seling, dan celah.</p>

  <details>
  <summary><h3>A. Metode celah (*gap method*) untuk tak ada yang berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kelompok kedua di celah-celah kelompok pertama agar tak ada dua anggota kelompok kedua saling bersentuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung susunan dengan syarat $b$ objek tidak boleh saling bersebelahan.</p>
  <h4>Poin bahasan</h4>
  <p>$a$ objek penyekat menghasilkan $a+1$ celah (termasuk kiri dan kanan); syarat $b \le a+1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= a! \cdot P(a+1, b)$ jika semua objek berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kelompok penyekat dulu ($a!$), lalu tempatkan $b$ objek terbatas ke dalam $a+1$ celah secara injektif ($P(a+1,b)$). [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 pria dan 3 wanita berbaris tanpa ada dua wanita berdampingan: $5! \cdot P(6,3) = 120\cdot 120 = 14{,}400$. Latihan: 4 buku Matematika dan 3 buku Fisika disusun tanpa dua buku Fisika bersebelahan (kunci: $4!\cdot P(5,3) = 24\cdot 60 = 1440$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika $b \gt a+1$, jawabannya langsung $0$ (prinsip sarang merpati).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah kelemahan komplemen langsung dari Bab 3D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $a! \cdot (a+1)!$ padahal hanya $b$ celah yang diisi, bukan seluruh $a+1$ celah.</p>
  </details>

  <details>
  <summary><h3>B. Susunan selang-seling dengan ukuran sama ($a = b$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus jumlah anggota kedua kelompok tepat sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan asal faktor $2$ pada susunan selang-seling `ABAB...` dan `BABA...`.</p>
  <h4>Poin bahasan</h4>
  <p>Dua pola posisi awal: mulai dengan A atau mulai dengan B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|A|=|B|=n$, banyak susunan selang-seling tepat $2 \cdot n! \cdot n! = 2(n!)^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pola awal (2 cara), susun kelompok A pada slotnya ($n!$), lalu susun kelompok B ($n!$). [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 pria dan 4 wanita duduk berselang-seling: $2\cdot 4!\cdot 4! = 2\cdot 576 = 1152$. Latihan: 3 kartu merah dan 3 kartu hitam berbeda disusun selang-seling (kunci: $2\cdot 6\cdot 6 = 72$).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kasus meja bundar selang-seling (Buku 04), faktor awal $2$ akan terserap oleh rotasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kasus selang-seling dengan metode celah ketika $a = b$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $2$ sehingga hanya menghitung pola `ABAB...` saja.</p>
  </details>

  <details>
  <summary><h3>C. Susunan selang-seling dengan selisih satu ($|a-b|=1$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hanya ada satu pola valid saat satu kelompok lebih banyak tepat 1 anggota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rumus $a! \cdot b!$ saat $|a-b|=1$.</p>
  <h4>Poin bahasan</h4>
  <p>Kelompok mayoritas ($m+1$) wajib menempati ujung kiri dan ujung kanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $a = b + 1$, total susunan selang-seling $= a! \cdot b! = (b+1)!\, b!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan kelompok mayoritas di slot ganjil, kelompok minoritas di slot genap. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 pria dan 3 wanita duduk selang-seling: hanya pola `PWPWPWP` $\implies 4!\cdot 3! = 144$. Latihan: Jika ada 5 pria dan 3 wanita, jelaskan mengapa selang-seling ketat mustahil dilakukan (kunci: $5 \gt 3+1$, selisih $\ge 2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus 'tidak ada dua wanita berdampingan' berbeda dari 'selang-seling ketat' karena dua pria boleh bersebelahan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertajam pembacaan frasa soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mengalikan $2$ seperti pada kasus $a=b$.</p>
  </details>

  <details>
  <summary><h3>D. Blok terpisah dua kelompok utuh</h3></summary>
  <p><strong>Catatan:</strong> Menghitung susunan ketika masing-masing kelompok wajib berkumpul utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlakukan dua kelompok sebagai 2 super-objek makro.</p>
  <h4>Poin bahasan</h4>
  <p>Dua pola makro: `AA...ABB...B` atau `BB...BAA...A`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= 2! \cdot a! \cdot b!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun urutan kedua kelompok ($2!$), lalu susun anggota internal tiap kelompok ($a!$ dan $b!$). [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 buku aljabar dan 3 buku geometri dikelompokkan per jenis di rak: $2\cdot 4!\cdot 3! = 288$. Latihan: 3 kelompok buku (2, 3, dan 4 buku) masing-masing berkelompok (kunci: $3!\cdot 2!\cdot 3!\cdot 4! = 1728$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika dua kelompok berisi objek identik di dalamnya (perlu pembagian multiset).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju kajian kasus tiga kelompok di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $a! + b!$ alih-alih $2\cdot a!\cdot b!$.</p>
  </details>

  <details>
  <summary><h3>E. Kasus dua kelompok dengan sebagian objek identik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan metode celah dengan prinsip pembagian untuk huruf atau kelereng sejenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun $a$ objek identik A dan $b$ objek identik B tanpa dua B bersebelahan.</p>
  <h4>Poin bahasan</h4>
  <p>Multiset dua jenis; pemilihan celah identik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika A identik dan B identik, banyak susunan tanpa B bersebelahan adalah $\frac{(a+1)!}{b!(a+1-b)!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penempatan $b$ objek B berbeda di $a+1$ celah ($P(a+1,b)$), lalu bagi $b!$ karena B identik; A tak perlu dikali $a!$. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 4 huruf `A` dan 3 huruf `B` tanpa dua `B` bersebelahan: $\frac{5!}{3!2!} = 10$. Latihan: Susun 5 bola biru identik dan 2 bola merah identik tanpa bola merah bersebelahan (kunci: $\frac{6!}{2!4!} = 15$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan notasi kombinasi formal terlalu jauh agar tetap selaras batas Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan daya kerja gabungan Bab 6 dan Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mengalikan $a!$ untuk huruf penyekat yang sebenarnya identik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum permutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kekeliruan yang paling sering muncul dalam pemodelan dan penghitungan permutasi linear.</p>

  <details>
  <summary><h3>A. Tertukar permutasi dengan aturan pangkat</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis penggunaan $n^r$ saat soal melarang pengulangan, dan sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kalimat soal apakah mengizinkan pengembalian objek.</p>
  <h4>Poin bahasan</h4>
  <p>Kata kunci 'berbeda', 'unik', 'tanpa ulang' vs 'boleh berulang', 'bebas', 'acak dari daftar'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan tabel perbandingan cepat: tanpa ulang $\to P(n,r)$; dengan ulang $\to n^r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri garis bawah pada frasa pembatas pengulangan sebelum menulis rumus. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 3 huruf berbeda ($26\cdot 25\cdot 24 = 15{,}600$) vs 3 huruf bebas ($26^3 = 17{,}576$). Latihan: Koreksi jawaban $10^4$ untuk PIN 4 digit tanpa digit kembar (kunci: seharusnya $P(10,4)=5040$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan rumus baru, melainkan audit pemodelan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulas kembali inti Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua soal kode atau kata sandi otomatis memakai $n^r$.</p>
  </details>

  <details>
  <summary><h3>B. Hitung ganda akibat pengisian berurutan yang tidak terpartisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa memilih 'satu wajib lalu sisa bebas' selalu menghitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi *overcounting* melalui uji kasus kecil ($n=3$ atau $n=4$).</p>
  <h4>Poin bahasan</h4>
  <p>Contoh klasik: 'minimal 1 huruf vokal' atau 'minimal 1 wanita'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji dengan enumerasi kecil: jika rumus menghasilkan angka lebih besar dari total semesta, pasti terjadi hitung ganda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti pendekatan 'pilih wajib lalu bebas' dengan komplemen atau partisi tepat-$k$. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih 2 huruf dari `{A, B, C}` dengan minimal 1 vokal (`A`): rumus salah $1\cdot 2\cdot 2 = 4$ (menghitung `AB`? Tidak, jika 3 dari `{A,E,B,C}` salahnya terlihat jelas: $2\cdot 3\cdot 3\cdot 2$ melebihi $4!=24$). Latihan: Temukan kasus yang dihitung ganda pada $2\cdot P(3,1)$ untuk 2 kursi dari `{A,E,B}` minimal 1 vokal (kunci: `AE` dan `EA` masing-masing terhitung 2 kali).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kasus kecil, enumerasi adalah bukti kesalahan terkuat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip penghindaran hitung ganda Buku 02.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan batas atas $P(n,r)$ sebagai uji kewajaran.</p>
  </details>

  <details>
  <summary><h3>C. Melupakan permutasi internal blok atau mengalikannya pada blok identik</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi dua kesalahan berlawanan saat memakai metode blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan blok berisi objek berbeda ($k!$) vs blok berisi objek identik ($1$).</p>
  <h4>Poin bahasan</h4>
  <p>Faktor koreksi internal blok $\frac{k!}{m_1!\cdots m_t!}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa isi blok: apakah elemen di dalamnya dapat ditukar dan menghasilkan susunan berbeda?</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan secara eksplisit faktor 'internal blok = ...' di sebelah faktor 'susunan makro'. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anagram `BANANA` dengan 3 `A` rapat hanya punya faktor internal $1$, bukan $3!$. Latihan: 3 orang berbeda (A,B,C) rapat di barisan 5 orang punya faktor internal $3!=6$, total $3!\cdot 3! = 36$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila blok bercampur (mis. `AAB`), faktor internalnya adalah permutasi multiset $3!/2!=3$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan koreksi untuk Bab 3C dan Bab 6C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaplikasikan $k!$ secara refleks tanpa mengecek identitas isi blok.</p>
  </details>

  <details>
  <summary><h3>D. Salah menginterpretasikan komplemen pada beberapa syarat</h3></summary>
  <p><strong>Catatan:</strong> Membahas kesalahan hukum De Morgan saat membalik frasa 'dan' menjadi 'atau'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik syarat gabungan secara logis tanpa salah sasaran.</p>
  <h4>Poin bahasan</h4>
  <p>Negasi $(P \land Q) \equiv (\neg P \lor \neg Q)$; negasi $(P \lor Q) \equiv (\neg P \land \neg Q)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komplemen dari 'A tidak di ujung kiri DAN B tidak di ujung kanan' adalah 'A di ujung kiri ATAU B di ujung kanan'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan hukum De Morgan sebelum menghitung ukuran himpunan komplemen. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Negasi dari 'minimal 1 pria dan minimal 1 wanita' adalah 'semua wanita ATAU semua pria' (jumlah keduanya), bukan 'tidak keduanya'. Latihan: Tuliskan negasi logis dari 'digit awal bukan 0 dan digit akhir genap' (kunci: awal 0 ATAU akhir ganjil).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan aljabar Boolean penuh di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Keterkaitan langsung dengan logika matematika dan Bab 7C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi hanya irisan $(P \land Q)$ alih-alih gabungan $(P \lor Q)$.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit cepat solusi permutasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 5 pertanyaan verifikasi sebelum mengunci jawaban akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa mandiri pada setiap soal ujian atau pemodelan.</p>
  <h4>Poin bahasan</h4>
  <p>Lima cek: (1) urutan penting? (2) ulang diizinkan? (3) objek identik? (4) batas atas masuk akal? (5) kasus kecil cocok?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu cek gagal, revisi model sebelum memproses angka faktorial besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil dengan batas $1 \le \text{jawaban} \le n^r$ untuk permutasi panjang $r$. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jawaban $1500$ untuk permutasi 3 objek dari 5 objek langsung tertolak karena $5^3=125$. Latihan: Lakukan 5 cek terhadap jawaban `5! = 120` untuk soal 'menyusun kata `LEVEL`' (kunci: gagal di cek 3 karena ada `L` dan `E` kembar; benar $5!/(2!2!)=30$).</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar periksa ini tidak menggantikan bukti formal, tetapi menekan kesalahan mekanis secara drastis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi blok latihan Bab 13–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung berhenti setelah kalkulator mengeluarkan satu angka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan permutasi sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan berjenjang untuk menguatkan kelancaran permutasi penuh, sebagian, dan blok dasar.</p>

  <details>
  <summary><h3>A. Latihan mekanik faktorial dan $P(n,r)$</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan penyederhanaan rasio faktorial dan evaluasi $P(n,r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan 10 evaluasi faktorial dan $P(n,r)$ tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi numerik, persamaan $n$, dan perbandingan dua nilai $P(n,r)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan pembatalan rasio $\frac{n!}{(n-r)!} = n(n-1)\cdots(n-r+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan soal per tingkat kesulitan dari $n \le 8$ hingga variabel $n$. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Selesaikan $P(n,2) = 132 \implies n(n-1)=132 \implies n=12$. Latihan: Hitung $P(9,3)$, $8!/6!$, dan cari $n$ pada $P(n,3) = 12\cdot P(n-1,2)$ (kunci: $504$, $56$, dan $n=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat persoalan analitik Stirling (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Penguatan langsung Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekspansi seluruh faktorial hingga $1$ sebelum membagi.</p>
  </details>

  <details>
  <summary><h3>B. Latihan permutasi baris dan jadwal giliran</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan permutasi penuh pada konteks antrean, presentasi, dan urutan lagu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan jadwal linier sederhana tanpa pengulangan.</p>
  <h4>Poin bahasan</h4>
  <p>Jadwal presentasi, urutan pameran, urutan baca buku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Identifikasi $n$ (banyak item) dan $r$ (slot giliran).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat syarat apakah seluruh item tampil ($r=n$) atau hanya sebagian ($r \lt n$). [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 7 pembicara tampil bergiliran dengan 1 pembicara utama wajib tampil pertama: $6! = 720$. Latihan: Dari 10 film, berapa banyak daftar putar 3 film berbeda secara berurutan? (kunci: $P(10,3)=720$).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan larangan bersebelahan jamak (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Transisi mulus dari latihan simbolik ke soal kontekstual.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar total pilihan menjadi $n+1$ saat ada item pembuka yang dikunci.</p>
  </details>

  <details>
  <summary><h3>C. Latihan metode blok dan komplemen pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketepatan memilih antara blok langsung dan komplemen pasangan terlarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan minimal 6 soal berdampingan dan tak berdampingan pasangan.</p>
  <h4>Poin bahasan</h4>
  <p>Blok 2 objek, blok 3 objek, pasangan terlarang tunggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdampingan: $(n-k+1)!k!$. Tidak berdampingan (2 objek): $n! - 2(n-1)!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan cek verifikasi jumlah (berdampingan + tidak berdampingan $= n!$). [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 siswa berbaris, A dan B tidak berdampingan: $720 - 240 = 480$. Latihan: 5 buku (2 novel wajib rapat) disusun di rak (kunci: $4!\cdot 2! = 48$).</p>
  <h4>Batas Cakupan</h4>
  <p>Larangan 3 objek saling pisah memakai metode celah (Bab 11/15).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kelancaran Bab 3C dan 3D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung komplemen untuk 3 objek rapat seolah identik dengan tak ada pasangan rapat.</p>
  </details>

  <details>
  <summary><h3>D. Latihan peringkat leksikografis</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengurutan alfabetis dan numerik secara terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan peringkat kata/bilangan serta menentukan kata pada peringkat ke-$m$.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah maju (kata $\to$ peringkat) dan masalah mundur (peringkat $\to$ kata).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan pembagian sisa terhadap faktorial $(n-1)!, (n-2)!, \dots$ (sistem bilangan faktorial).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis sisa elemen terurut pada setiap langkah dan tandai yang sudah dipilih. [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan kata ke-4 dari `{A,B,C}`: `(2!)=2` kata awal `A`; kata ke-3 `BAC`, kata ke-4 `BCA`. Latihan: Tentukan kata ke-10 dari permutasi `{A,B,C,D}` (kunci: `BDAC`, karena 1..6 awal A, 7..8 awal BA, 9..10 awal BC? Cek: 7=BACD, 8=BADC, 9=BCAD, 10=BCDA; kunci: `BCDA`).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga panjang $n \le 5$ agar perhitungan manual ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman blok faktorial Bab 3E.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru menempatkan indeks batas blok (mis. menganggap kata ke-6 sudah mulai awalan B).</p>
  </details>

  <details>
  <summary><h3>E. Latihan refleksi dan perbaikan solusi salah</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 4 solusi keliru untuk didiagnosis dan diperbaiki pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan letak kesalahan konseptual dan menulis perbaikan benarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Galat slot, galat faktorial internal blok, galat posisi terdepan nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan format audit: Klaim Salah $\to$ Bukti Kegagalan (kasus kecil) $\to$ Solusi Benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan verifikasi numerik setelah perbaikan. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim '5 orang dengan A bukan di ujung = $4\cdot 4!$' (salah karena ujung ada 2, harusnya $3\cdot 4! = 72$). Latihan: Perbaiki klaim 'bilangan 2-digit berbeda dari `{0,1,2}` = $P(3,2)=6$' (kunci: `01` dan `02` tak valid, benar $2\cdot 2=4$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesalahan permutasi sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kebiasaan audit dari Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengganti angka akhir tanpa menjelaskan akar kesalahan pemodelan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan permutasi pengulangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih variasi aturan pangkat $n^r$, permutasi multiset, serta batasan panjang string dan digit.</p>

  <details>
  <summary><h3>A. Latihan string, PIN, dan kata sandi berulang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan pangkat dengan berbagai ukuran alfabet dan batasan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ruang kemungkinan kode alphanumeric sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Kode biner, oktal, heksadesimal, PIN desimal, pelat huruf-angka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecah kode per segmen posisi sesuai jenis karakter lalu kalikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung juga selisih antara kode bebas dan kode tanpa karakter kembar. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kode 3 huruf heksadesimal (`0-9, A-F`, 16 simbol): $16^3 = 4096$. Latihan: Pelat 1 huruf kapital diikuti 4 digit dengan digit pertama bukan 0 (kunci: $26\cdot 9\cdot 10^3 = 234{,}000$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar kriptografi entropi modern secara penuh (dijelaskan singkat di Bab 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 1 huruf + 4 digit sebagai $26\cdot 10^4$ tanpa memperhatikan syarat digit pertama.</p>
  </details>

  <details>
  <summary><h3>B. Latihan anagram kata berhuruf sama</h3></summary>
  <p><strong>Catatan:</strong> Menghitung permutasi multiset untuk kata bahasa Indonesia dan istilah teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel frekuensi huruf akurat dan menyederhanakan rasio faktorial.</p>
  <h4>Poin bahasan</h4>
  <p>Kata panjang 6–11 huruf dengan 2–4 huruf berulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $\frac{n!}{\prod n_i!}$ dan selalu cek $\sum n_i = n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang kata sambil mencoret huruf per jenis agar tak ada yang terlewat. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kata `INDONESIA` (9 huruf: I=2, N=2, D=1, O=1, E=1, S=1, A=1): $\frac{9!}{2!2!} = 90{,}720$. Latihan: Hitung anagram `KOMBINATORIKA` (13 huruf: K=2, O=2, M=1, B=1, I=2, N=1, A=2, T=1, R=1; kunci: $\frac{13!}{2!2!2!2!} = 389{,}188{,}800$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan pembatalan faktor sebelum mengalikan bilangan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 6A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung satu kemunculan huruf vokal atau salah menjumlahkan total panjang kata.</p>
  </details>

  <details>
  <summary><h3>C. Latihan anagram bersyarat (ujung terkunci & blok huruf)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan frekuensi multiset dengan syarat posisi awal/akhir dan blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan vektor frekuensi setelah mengunci huruf atau mengikat blok.</p>
  <h4>Poin bahasan</h4>
  <p>Huruf awal=akhir; blok vokal rapat; huruf kembar terpisah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagi kasus bila syarat mencakup lebih dari satu huruf identik yang bertumpuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah blok berisi huruf kembar (internal $1$) atau huruf berbeda (internal multiset). [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anagram `KATALIS` (7 huruf: A=2) dengan semua vokal (`A,A,I`) berdampingan: unit `{AAI, K, T, L, S}` ($5!$) dikali internal `AAI` ($3!/2!=3$) $= 360$. Latihan: Anagram `MANGGA` (6 huruf: A=2, G=2) yang dimulai dan diakhiri `G` (kunci: sisa `MANA` $\implies 4!/2!=12$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hindari membagi dengan faktorial huruf yang sudah seluruhnya terkunci di luar blok bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6C, 6D, dan Bab 12C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $3!$ untuk internal blok `AAI` sehingga hasil menjadi dua kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Latihan jalur kisi 2D dengan titik wajib lewat</h3></summary>
  <p><strong>Catatan:</strong> Memperluas isomorfisme jalur kisi menjadi dua segmen melalui titik tengah $(p,q)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jalur terpendek $(0,0) \to (p,q) \to (a,b)$ menggunakan aturan kali.</p>
  <h4>Poin bahasan</h4>
  <p>Titik antara wajib $(p,q)$; jalur terlarang (melalui komplemen satu titik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total melewati $(p,q)$ $= \frac{(p+q)!}{p!q!} \cdot \frac{(a-p+b-q)!}{(a-p)!(b-q)!}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghindari satu titik rusak $(p,q)$, kurangi total jalur dari $(0,0)$ ke $(a,b)$ dengan jalur yang melewati $(p,q)$. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $(0,0)$ ke $(4,4)$ melewati $(2,1)$: $\frac{3!}{2!1!}\cdot \frac{5!}{2!3!} = 3\cdot 10 = 30$. Latihan: Hitung jalur dari $(0,0)$ ke $(4,4)$ yang tidak melewati $(2,1)$ (kunci: $\frac{8!}{4!4!} - 30 = 70 - 30 = 40$).</p>
  <h4>Batas Cakupan</h4>
  <p>Halangan lebih dari 2 titik membutuhkan PIE (di luar batas buku).</p>
  <h4>Keterkaitan</h4>
  <p>Pendalaman Bab 6E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung segmen kedua dari $(0,0)$ alih-alih selisih koordinat $(a-p, b-q)$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan angka berulang vs angka multiset</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pembentukan bilangan dari 'bebas pakai ulang digit' vs 'paket digit tersedia terbatas'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan dua redaksi soal yang tampak mirip dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber tak terbatas ($9\cdot 10^{k-1}$) vs sumber multiset terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tentukan apakah setiap digit punya kuota penggunaan atau bebas dipakai berulang kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kuota terbatas dengan nol, kurangi kasus awalan nol seperti pada Bab 9E. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan 4-digit dari digit `{0,1,2}` boleh ulang ($2\cdot 3^3 = 54$) vs dari kartu `{0,1,1,2}` ($\frac{4!}{2!} - \frac{3!}{2!} = 12 - 3 = 9$). Latihan: Bandingkan banyak bilangan 3-digit dari `{0,2,5}` bebas ulang vs dari kartu `{0,2,2}` (kunci: $2\cdot 3^2=18$ vs $3-1=2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kejelasan sumber kuota wajib diverifikasi di awal pengerjaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok latihan pengulangan sebelum soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus multiset pada soal yang mengizinkan pengulangan bebas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita penyusunan objek</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pemodelan bahasa alami dari soal cerita ke rumus permutasi linear yang sudah dikuasai.</p>

  <details>
  <summary><h3>A. Menerjemahkan kata kunci ke syarat matematika</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kamus mini pemetaan frasa cerita ke kondisi matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan minimal 8 frasa kendala umum menjadi model slot, blok, celah, atau komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>Frasa: 'paling sedikit', 'berdampingan', 'terpisah', 'ujung', 'lebih dari', 'tidak lebih dari', 'selang-seling'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Buat tabel 2 kolom: Frasa Soal $\to$ Strategi Terpilih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji terjemahan pada contoh mini $n=3$ jika kalimat terasa ambigu. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak boleh ada dua wanita duduk bersebelahan' $\to$ metode celah pada pria; 'A dan B tidak boleh bersebelahan' $\to$ komplemen total minus blok AB. Latihan: Terjemahkan 4 kalimat cerita rak buku ke strategi tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kendala linear standar tanpa rekurensi.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan literasi matematis utama sebelum menulis rumus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'tidak semua berdampingan' dengan 'tidak ada dua yang berdampingan'.</p>
  </details>

  <details>
  <summary><h3>B. Soal cerita rak buku dan pajangan museum</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pengelompokan kategori buku, buku khusus di ujung, dan buku identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai dua lapis syarat pada satu soal pajangan.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori bertumpuk (per subjek), buku unik di ujung/tengah, salinan buku sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Susun prioritas: syarat paling membatasi (ujung/blok) $\to$ objek utama $\to$ koreksi identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan setiap faktor perkalian beserta keterangan maknanya di bawah angka. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 buku berbeda A dan 2 buku berbeda B berkelompok per jenis, tetapi 1 buku A tertentu wajib di paling kiri: kelompok A wajib di kiri ($1$ cara), sisa 2 buku A ($2!$), 2 buku B ($2!$), total $4$. Latihan: 4 lukisan berbeda dan 2 patung identik dipajang tanpa patung berdampingan (kunci: $4!\cdot \frac{5!}{2!3!} = 24\cdot 10 = 240$).</p>
  <h4>Batas Cakupan</h4>
  <p>Objek pajangan dianggap berada pada satu garis lurus bernomor.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 10, Bab 11, dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembagian $2!$ untuk objek identik setelah menerapkan metode celah.</p>
  </details>

  <details>
  <summary><h3>C. Soal cerita antrean, konvoi, dan giliran layanan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan posisi relatif, urutan prioritas, dan jarak minimum pada antrean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal antrean dengan kendala 'di depan', 'tepat di belakang', dan 'jarak tetap'.</p>
  <h4>Poin bahasan</h4>
  <p>Kendala urutan relatif ($n!/k!$), blok berarah (tidak dikali $2!$), dan jarak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perhatikan apakah blok bersifat berarah (`A` tepat di depan `B`: internal $=1$) atau tak berarah (`A` dan `B` berdampingan: internal $=2!$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar diagram kotak berlabel `depan -> belakang` untuk menghindari salah arah. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 mobil berkonvoi, mobil A tepat di depan mobil B (berarah): $5!\cdot 1 = 120$ (bukan $240$). Latihan: 5 pasien antre, pasien lansia selalu di depan pasien X (urutan relatif): (kunci: $5!/2 = 60$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan waktu layanan stokastik (teori antrean).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali perbedaan 'tepat di depan' vs 'di depan'.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $2!$ pada blok yang sudah dikunci urutannya.</p>
  </details>

  <details>
  <summary><h3>D. Soal cerita pembentukan kode dan jadwal bernomor</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan syarat alfabet campuran, larangan karakter sama, dan ambang nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah soal kode bersegmen yang memiliki ketergantungan lintas segmen.</p>
  <h4>Poin bahasan</h4>
  <p>Segmen kode; karakter terlarang; aturan paritas/checksum sederhana.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua segmen berbagi simbol tanpa ulang, hitung segmen paling ketat dulu lalu kurangi sisa simbol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi panjang total string dan keberadaan simbol nol/khusus. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sandi 4 karakter terdiri dari 2 huruf vokal berbeda lalu 2 digit ganjil berbeda: $P(5,2)\cdot P(5,2) = 20\cdot 20 = 400$. Latihan: Kode 3 karakter dari `{A,B,C,1,2,3}` tanpa ulang yang dimulai huruf dan diakhiri angka (kunci: $3\cdot 3\cdot 4 = 36$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas enkripsi atau fungsi hash kriptografis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5, Bab 9, dan pengantar Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak mengurangi pilihan posisi tengah pada kode campuran ketika ujung sudah mengambil satu karakter dari gabungan alfabet.</p>
  </details>

  <details>
  <summary><h3>E. Soal cerita verifikasi ganda (dua metode berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Melatih keyakinan jawaban dengan menyelesaikan soal cerita yang sama melalui dua jalur independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesetaraan jawaban melalui dua sudut pandang (mis. komplemen vs partisi langsung).</p>
  <h4>Poin bahasan</h4>
  <p>Dualisme metode; validasi silang independen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hitung dengan Metode 1 (mis. langsung per kasus), ulangi dengan Metode 2 (mis. komplemen), dan wajibkan hasil identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kedua hasil berbeda, selidiki selisihnya dengan mengecek kasus $n$ lebih kecil. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 orang duduk, A dan B tidak rapat. Cara komplemen: $5!-2\cdot 4!=72$. Cara celah: susun 3 lainnya ($3!$), taruh A dan B di 4 celah ($P(4,2)=12$), hasil $6\cdot 12=72$. Latihan: Selesaikan '3-digit berbeda genap dari `{1,2,3,4,5}`' dengan cara langsung dan cara komplemen (kunci: keduanya $24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak semua soal punya dua cara sama pendeknya; cukup pilih cara kedua yang ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok bab latihan terapan dengan kebiasaan verifikasi ilmuwan.</p>
  <h4>Kesalahan umum</h4>
  <p>Puas hanya karena satu rumus tampak rapi tanpa uji silang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir besar permutasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan kemampuan memperkirakan besaran $n!$ dan $P(n,r)$ ketika angka eksak terlalu besar untuk dihitung tangan.</p>

  <details>
  <summary><h3>A. Batas bawah dan batas atas sederhana $n!$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pertaksamaan dasar untuk memagari ukuran $n!$ dengan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengapit $n!$ di antara dua pangkat sederhana seperti $2^{n-1} \le n! \le n^n$.</p>
  <h4>Poin bahasan</h4>
  <p>Pertaksamaan kasar dan pertaksamaan lebih rapat ($(n/2)^{n/2} \le n!$); skala logaritmik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua $n \ge 1$, berlaku $2^{n-1} \le n! \le n^n$ dan $(n/2)^{n/2} \le n!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk batas bawah yang lebih rapat, abaikan separuh faktor terkecil dan ganti separuh faktor terbesar dengan $n/2$. [S2] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=10$, $(10/2)^5 = 3125 \le 10! = 3{,}628{,}800 \le 10^{10}$. Latihan: Tunjukkan bahwa $20! \ge 10^{10}$ (kunci: kalikan 10 faktor terbesar $11..20$, masing-masing $\gt 10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi asimtotik halus untuk fungsi Gamma.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam intuisi pertumbuhan super-eksponensial dari Bab 2F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas yang benar untuk $n$ besar tetapi gagal pada $n=1,2,3$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung banyak digit $n!$ dengan logaritma basis 10</h3></summary>
  <p><strong>Catatan:</strong> Menentukan panjang desimal $n!$ tanpa mengalikan angkanya secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak digit desimal $n!$ memakai sifat $\log_{10}(n!) = \sum_{k=1}^n \log_{10} k$.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi lantai $\lfloor \log_{10} N \rfloor + 1$; penjumlahan logaritma.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah digit desimal $n!$ adalah $\lfloor \sum_{k=1}^n \log_{10} k \rfloor + 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah perkalian besar menjadi penjumlahan logaritma untuk menghindari overflow floating-point. [S4] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=5$: $\log_{10}(120) \approx 2{,}079 \implies \lfloor 2{,}079 \rfloor + 1 = 3$ digit. Latihan: Tentukan banyak digit $6!$ jika $\log_{10} 2 \approx 0{,}301$ dan $\log_{10} 3 \approx 0{,}477$ (kunci: $\log_{10}720 \approx 2{,}857 \implies 3$ digit).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi pembulatan penting saat hasil penjumlahan sangat dekat dengan bilangan bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan komputasi numerik dengan kombinatorika.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $+1$ setelah mengambil fungsi lantai.</p>
  </details>

  <details>
  <summary><h3>C. Pengantar rumus Stirling</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aproksimasi paling terkenal untuk faktorial besar: $n! \sim \sqrt{2\pi n}(n/e)^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hampiran Stirling dan mengevaluasi galat relatifnya untuk $n$ kecil sampai sedang.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta $\pi \approx 3{,}1416$, $e \approx 2{,}7183$; arti simbol asimtotik $\sim$ (rasio menuju $1$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n! \approx \sqrt{2\pi n}\left(\frac{n}{e}\right)^n$; batas ketat: $\sqrt{2\pi n}(n/e)^n \lt n! \lt \sqrt{2\pi n}(n/e)^n e^{1/(12n)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung versi logaritmik $\frac{1}{2}\ln(2\pi n) + n(\ln n - 1)$ bila $n$ sangat besar (mis. $n=52$ kartu remi). [S2] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=5$, Stirling memberi $\sqrt{10\pi}(5/e)^5 \approx 5{,}605 \cdot 21{,}05 \approx 118{,}0$ dibanding nilai eksak $120$ (galat hanya $1{,}65\%$). Latihan: Hitung hampiran Stirling untuk $n=4$ dan bandingkan dengan $24$ (kunci: $\approx 23{,}51$, galat $\approx 2{,}06\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian integral Wallis dan deret asimtotik berada pada analisis real.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak analitik Buku 03 untuk estimasi skala permutasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat absolut Stirling mengecil saat $n \to \infty$ (yang menuju $0$ adalah galat *relatif*).</p>
  </details>

  <details>
  <summary><h3>D. Menaksir $P(n,r)$ saat $r$ kecil dibandingkan $n$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan $P(n,r)$ dengan $n^r$ saat $r \ll n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan $n^r$ cukup akurat sebagai taksiran cepat $P(n,r)$.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor koreksi $\prod_{k=0}^{r-1} (1 - k/n)$; pendekatan $e^{-r(r-1)/(2n)}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(n,r) = n^r \prod_{k=0}^{r-1}\left(1 - \frac{k}{n}\right) \approx n^r \cdot e^{-\frac{r(r-1)}{2n}}$ untuk $r \ll n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan eksponensial negatif untuk memperkirakan peluang bebas tabrakan pada hash atau nomor acak. [S4] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=100, r=5$: $P(100,5)/100^5 \approx e^{-20/200} = e^{-0{,}1} \approx 0{,}9048$ (nilai eksak $0{,}9034$). Latihan: Taksir $P(365,23)/365^{23}$ memakai $e^{-r(r-1)/(2n)}$ (kunci: $e^{-253/730} \approx 0{,}707$? Cek: sebenarnya pada $r=23, n=365$, $23\cdot 22/730 = 0{,}693 \implies e^{-0{,}693} \approx 0{,}500$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hampiran hanya akurat selama $r$ tidak mendekati $n$ secara proporsional.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5B dengan fenomena paradoks ulang tahun.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $P(n,r) \approx n^r$ tetap berlaku saat $r = n/2$.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung banyak angka nol di belakang $n!$ (rumus Legendre)</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan aplikasi klasik taksiran struktur faktor prima dalam faktorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah nol berurutan di ujung kanan $n!$ dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor pasangan $(2,5)$; pangkat prima $5$ sebagai pembatas; $v_5(n!) = \sum_{k\ge 1} \lfloor n/5^k \rfloor$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah nol di belakang $n!$ adalah $\lfloor n/5 \rfloor + \lfloor n/25 \rfloor + \lfloor n/125 \rfloor + \dots$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $n$ berulang kali dengan $5$ menggunakan pembagian bulat dan jumlahkan semua hasil baginya. [S1] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $100!$: $\lfloor 100/5 \rfloor + \lfloor 100/25 \rfloor = 20 + 4 = 24$ nol di belakang. Latihan: Berapa banyak nol di ujung kanan $50!$? (kunci: $10 + 2 = 12$ nol).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pangkat prima lain dalam faktorisasi $n!$, metode serupa berlaku secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keindahan hubungan aritmetika dengan pertumbuhan faktorial.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $n$ hanya dengan $5$ sekali sehingga melupakan kelipatan $25, 125, \dots$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan permutasi dan aturan kali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan permutasi linear dengan struktur keputusan bertahap untuk menangani persoalan multi-lapis.</p>

  <details>
  <summary><h3>A. Tahap pemilihan kategori lalu permutasi internal</h3></summary>
  <p><strong>Catatan:</strong> Memecah penjadwalan lintas kategori menjadi perkalian permutasi internal dan permutasi kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata 3+ kategori berbeda yang masing-masing wajib berkelompok.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan antarkategori ($k!$); urutan internal tiap kategori ($n_1!\,n_2!\cdots n_k!$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total $= k! \cdot \prod_{i=1}^k n_i!$ untuk $k$ kategori berbeda yang masing-masing rapat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung susunan blok kategori terlebih dahulu, lalu kalikan permutasi internal masing-masing blok. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 buku Matematika, 2 buku Fisika, 4 buku Kimia (semua berbeda) disusun berkelompok per mapel: $3!\cdot 3!\cdot 2!\cdot 4! = 1728$. Latihan: 2 novel, 3 komik, 2 kamus dikelompokkan per jenis (kunci: $3!\cdot 2!\cdot 3!\cdot 2! = 144$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika salah satu kategori diizinkan terpecah (butuh metode celah atau partisi).</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung dari Bab 11D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $(n_1+n_2+n_3)!$ atau lupa mengalikan $k!$ urutan kelompok.</p>
  </details>

  <details>
  <summary><h3>B. Permutasi dengan pilihan biner independen (orientasi/status)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan permutasi posisi dengan $2^n$ pilihan orientasi seperti hadap depan/belakang atau buka/tutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan $n!$ dengan pangkat faktor status internal per objek.</p>
  <h4>Poin bahasan</h4>
  <p>Dua komponen independen: urutan posisi ($n!$) dan konfigurasi status ($s^n$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap objek punya $s$ keadaan berbeda dan urutan penting, total adalah $n! \cdot s^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa status tiap objek benar-benar bebas dari posisinya di barisan. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyusun 4 buku berbeda di rak dengan setiap buku boleh berdiri tegak atau rebahan (2 orientasi): $4!\cdot 2^4 = 384$. Latihan: 5 kartu remi berbeda disusun berderet, tiap kartu boleh menghadap atas atau bawah (kunci: $5!\cdot 2^5 = 3840$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika status bergantung pada posisi (mis. kartu tengah wajib menghadap atas), kurangi pangkat menjadi $s^{n-1}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3 dan Bab 5A secara bersih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan $n! + 2^n$ alih-alih mengalikan $n! \cdot 2^n$.</p>
  </details>

  <details>
  <summary><h3>C. Pemodelan beberapa baris sejajar (baris depan & baris belakang)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung foto kelompok yang terdiri dari 2 baris dengan syarat tinggi atau kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi penempatan menjadi tahap penetapan baris lalu permutasi dalam baris.</p>
  <h4>Poin bahasan</h4>
  <p>Dua baris bernomor; kapasitas tetap $r_1 + r_2 = n$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika anggota baris depan dan belakang sudah ditentukan: $r_1! \cdot r_2!$. Jika bebas memilih siapa di depan: tetap $n!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan dulu apakah soal mengunci kelompok per baris atau bebas lintas baris. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 anak-anak di baris depan dan 5 orang dewasa di baris belakang untuk foto: $4!\cdot 5! = 2880$. Latihan: 3 dosen dan 4 mahasiswa berfoto 2 baris (dosen wajib baris depan, 2 mahasiswa khusus di ujung baris belakang): (kunci: $3!\cdot 2!\cdot 2! = 24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus bebas memilih $r_1$ dari $n$ untuk baris depan tetap bernilai $n!$ (bukti dua cara dengan kombinasi).</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan penting untuk kajian kasus panggung Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $2!$ secara keliru padahal baris depan dan baris belakang dapat dibedakan.</p>
  </details>

  <details>
  <summary><h3>D. Gabungan syarat blok, celah, dan aturan kali bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal tiga lapis kendala dengan urutan eksekusi paling ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan pohon tahapan terurut untuk soal multi-syarat tanpa celah logika.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram alir 3 langkah: ikat blok $\to$ susun penyekat $\to$ isi celah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan tidak ada tahap berikutnya yang merusak syarat tahap sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan urutan tahap 1, 2, 3 secara eksplisit dan periksa invariannya di setiap akhir tahap. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 pria, 3 wanita (2 wanita A,B wajib rapat, tapi pasangan AB tidak boleh rapat dengan wanita C): ikat `AB` sebagai 1 unit; susun 4 pria ($4!$), taruh unit `AB` dan `C` di 5 celah ($P(5,2)=20$), kalikan internal `AB` ($2!$), total $24\cdot 20\cdot 2 = 960$. Latihan: Ulangi jika hanya ada 3 pria (kunci: $3!\cdot P(4,2)\cdot 2! = 144$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jaga agar total langkah tetap singkat (maks. 4 tahap) supaya mudah diverifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan daya kerja seluruh perkakas Bab 1–11 secara terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung blok lalu mengisi celah dengan jumlah celah lama sebelum penyekat ditempatkan.</p>
  </details>

  <details>
  <summary><h3>E. Validasi hasil gabungan lewat pemeriksaan skala dan batas</h3></summary>
  <p><strong>Catatan:</strong> Mengecek hasil akhir soal bertingkat terhadap ruang semesta $n!$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap kesalahan skala faktor dengan membandingkan jawaban terhadap batas atas dan bawah logis.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecekan rasio $\text{jawaban} / n!$ (harus di antara $0$ dan $1$ jika ruang semesta adalah permutasi penuh).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika rasio melebihi $1$, pasti terdapat hitung ganda atau salah ruang semesta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan juga dengan intuisi proporsi: mis. syarat makin ketat harus menurunkan cacah susunan. [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 6 orang berbaris tanpa syarat ada $720$, maka setiap tambahan syarat hanya boleh menghasilkan angka $\lt 720$. Latihan: Periksa apakah hasil `960` pada contoh 17D ($n=7, 7!=5040$) berada pada rasio masuk akal (kunci: $960/5040 \approx 19\%$, wajar).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian kombinatorial, melainkan jaring pengaman akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin analisis sebelum kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tanpa membandingkan dengan total $n!$ ketika semua objek berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus susunan panggung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan satu studi kasus terpadu mengenai penataan pengisi acara di panggung linear dari awal hingga audit akhir.</p>

  <details>
  <summary><h3>A. Merumuskan masalah dan mendaftar seluruh kendala panggung</h3></summary>
  <p><strong>Catatan:</strong> Mengurai deskripsi kebutuhan penyelenggara menjadi daftar kendala formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedah dokumen skenario acara menjadi himpunan objek, slot, dan daftar larangan.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar pembicara, slot waktu berurutan, kendala teknis (perpindahan mikrofon, urutan keynote).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ubah setiap aturan bahasa alami menjadi notasi kondisi slot $f(i)$ atau urutan relatif $f^{-1}(A) \lt f^{-1}(B)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kendala keras (wajib) dari preferensi lunak (opsi perhitungan terpisah). [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 7 pengisi acara (3 pembicara teknis, 2 panelis, 2 penampil musik); pembicara utama wajib slot 1; dua penampil musik tidak boleh berurutan. Latihan: Tulis daftar 4 kendala formal dari skenario rapat umum yang memuat ketua, notulis, dan 4 pemateri.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menghitung angka pada subbab ini agar pemodelan matang terlebih dahulu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin pemetaan Bab 15A ke skala kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan faktorial sebelum menuntaskan daftar kendala.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan model dasar dengan blok dan posisi kunci</h3></summary>
  <p><strong>Catatan:</strong> Menghitung susunan awal sebelum seluruh kendala tambahan dimasukkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun *baseline* jumlah susunan sebagai pembanding dampak setiap aturan baru.</p>
  <h4>Poin bahasan</h4>
  <p>Baseline tanpa syarat ($7! = 5040$); baseline dengan keynote di slot 1 ($6! = 720$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catat penurunan ruang konfigurasi setiap kali satu kendala diaktifkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan dalam tabel bertahap: Tanpa syarat $\to$ +Keynote di slot 1 $\to$ +Musik tak berurutan. [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan slot 1 terkunci untuk keynote, sisa 6 slot: $6! = 720$. Dua penampil musik tak berurutan mengurangi menjadi $720 - 2\cdot 5! = 480$. Latihan: Hitung persentase penyusutan ruang susunan dari 5040 ke 480 (kunci: turun $\approx 90{,}48\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel dampak kendala membantu penyelenggara memahami kelonggaran jadwal.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai praktis kombinatorika bagi pengambilan keputusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efek dua kendala selalu saling bebas dan dapat dikalikan persentasenya.</p>
  </details>

  <details>
  <summary><h3>C. Menangani konflik antar-kendala jadwal</h3></summary>
  <p><strong>Catatan:</strong> Menguji situasi ketika dua pembicara menolak berurutan sekaligus meminta slot sebelum istirahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan suatu set kendala menjadi tak mungkin (*infeasible*, hasil $=0$) atau harus dipecah kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kelayakan (*feasibility check*); pemecahan kasus sesi pagi vs sesi siang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa ukuran slot tiap sesi terhadap jumlah objek yang diwajibkan pada sesi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika jumlah objek wajib melebihi kapasitas sesi, hentikan dan laporkan hasil $=0$. [S1] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sisa 6 slot dibagi sesi 1 (slot 2–4) dan sesi 2 (slot 5–7); jika 2 penampil musik harus berbeda sesi, ada $2\cdot 3\cdot 3\cdot 4! = 432$ cara. Latihan: Ubah contoh menjadi 1 penampil wajib sesi 1 dan 2 pembicara wajib sesi 2 (kunci: cek kapasitas lalu hitung bertahap).</p>
  <h4>Batas Cakupan</h4>
  <p>Optimisasi jadwal dengan bobot kepuasan berada di ranah riset operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Pendalaman realistis dari Bab 17C–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tanpa mengecek apakah kendala membuat salah satu sub-sesi kelebihan muatan.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi independen dengan metode alternatif</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi angka kajian kasus panggung menggunakan dua perhitungan berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi hasil 480 dan 432 dengan cara celah maupun partisi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen vs metode celah; partisi sesi pagi-siang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 6 slot sisa (4 non-musik, 2 musik tak rapat): metode celah memberi $4!\cdot P(5,2) = 24\cdot 20 = 480$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan langsung dengan hasil komplemen Subbab 18B ($720-240=480$). [S2] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek kasus beda sesi (432) + kasus sama-sama di sesi 1 ($2\cdot 2\cdot 4!\text{ (tak rapat)}=48$): tidak boleh melebihi $480$! Verifikasi tepat pada subbab ini untuk mendeteksi potensi selisih. Latihan: Hitung banyak susunan 2 penampil musik sama-sama di sesi 2 tanpa berurutan (kunci: hanya slot `(5,7)` atau `(7,5)` $\implies 2\cdot 4! = 48$).</p>
  <h4>Batas Cakupan</h4>
  <p>Setiap selisih angka wajib diselesaikan sebelum rekomendasi dirilis.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan standar audit ganda Bab 15E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan verifikasi batas atas ketika membagi kasus berdasarkan sesi.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun laporan solusi dan rekomendasi jadwal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil permutasi panggung dalam bahasa yang dapat dipakai panitia non-matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan jumlah kemungkinan valid, contoh susunan konkret, dan kendala yang paling membatasi.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel ringkasan skenario, 2 contoh jadwal sah, serta catatan fleksibilitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan mencakup: jumlah total valid, rasio terhadap baseline, dan sensitivitas jika satu aturan dilonggarkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan selalu minimal 1 contoh jadwal nyata yang memenuhi seluruh syarat untuk uji kelayakan akhir. [S3] [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghadirkan daftar `K - T1 - M1 - P1 - T2 - M2 - P2` sebagai bukti konstruktif bahwa himpunan solusi tak kosong. Latihan: Tuliskan 1 jadwal lain yang menempatkan dua musik pada sesi berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi durasi panggung atau logistik fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian kasus praktis sebelum masuk Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan angka akhir besar tanpa menyertakan satu pun contoh susunan sah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Pemodelan permutasi pada kode, kata sandi, dan penjadwalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori permutasi linear ke konteks digital dan operasional modern secara terukur.</p>

  <details>
  <summary><h3>A. Ruang pencarian kata sandi dan keamanan dasar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran ruang kunci untuk kebijakan kata sandi dengan dan tanpa karakter ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran ruang kata sandi dari kombinasi huruf kecil, kapital, digit, dan simbol.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran alfabet $N$; panjang $L$; ruang $N^L$ (boleh ulang) vs $P(N,L)$ (unik); bit entropi $\log_2(\text{ruang})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Entropi ideal (dalam bit) $= \log_2(N^L) = L\log_2 N$ untuk pemilihan seragam acak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat $\log_2(N^L) = L\log_2 N$ agar mudah membandingkan dampak menambah panjang vs menambah jenis karakter. [S4] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: PIN 6 digit ($10^6 \approx 2^{19,93}$, ~20 bit) vs 8 huruf kecil ($26^8 \approx 2{,}09\times 10^{11}$, ~37,6 bit). Latihan: Bandingkan ruang 4 karakter dari 62 simbol vs 8 karakter dari 10 digit (kunci: $62^4 \approx 14{,}78\times 10^6$ vs $10^8$, panjang 8 digit lebih besar hampir 7 kali lipat).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan keamanan siber lengkap; hanya aspek kombinatorial ruang kunci seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 5 dan Bab 16B pada aplikasi komputasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah 1 simbol spesial lebih efektif daripada menambah panjang kata sandi.</p>
  </details>

  <details>
  <summary><h3>B. Penghitungan kode berpola tetap dan deteksi kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung apakah suatu skema nomor registrasi cukup untuk populasi pengguna tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang panjang kode minimal agar kapasitas $M$ pengguna terpenuhi.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas minimal $N^L \ge M$; margin keamanan untuk pertumbuhan populasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kode panjang tetap dengan pengulangan, panjang minimal adalah $L = \lceil \log_N M \rceil$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan pengecekan apakah kode terlarang (seperti `0000` atau huruf mirip `O/0`, `I/1`) mengurangi ukuran alfabet. [S1] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghindari `O, I, 0, 1` mengurangi alfabet alfanumerik dari 36 menjadi 32 simbol; 5 karakter memberi $32^5 = 33{,}554{,}432$ kode. Latihan: Berapa panjang minimal kode biner untuk memberi ID unik kepada 500 perangkat? (kunci: $\lceil \log_2 500 \rceil = 9$ bit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma koreksi galat (Hamming/CRC).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung aturan pangkat Bab 5C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan ke bawah nilai $\log_N M$ sehingga kehabisan kode di ujung populasi.</p>
  </details>

  <details>
  <summary><h3>C. Urutan eksekusi tugas (penjadwalan 1 mesin)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan banyak urutan pengerjaan $n$ pekerjaan di satu mesin atau server tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ruang urutan eksekusi dengan kendala prasyarat (*precedence constraint*).</p>
  <h4>Poin bahasan</h4>
  <p>Urutan linier tugas; prasyarat $A$ sebelum $B$; metode pembagian simetri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 1 kendala prasyarat `A` sebelum `B` (urutan relatif): $n!/2$. Untuk rantai `A -> B -> C`: $n!/3!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simetri pembagian bila kendala berbentuk pohon/rantai saling terpisah. [S2] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 tugas dengan rantai `T1 -> T2 -> T3`: $6!/3! = 120$ jadwal valid. Latihan: 7 tugas dengan dua prasyarat saling lepas (`A` sebelum `B`, dan `C` sebelum `D`): (kunci: $\frac{7!}{2!2!} = 1260$).</p>
  <h4>Batas Cakupan</h4>
  <p>Optimisasi waktu penyelesaian total (*makespan*) dibahas dalam riset operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 8B pada ilmu komputer.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $k!$ untuk dua kendala prasyarat yang saling tumpang tindih (mis. `A<B` dan `A<C` tidak boleh dibagi $2!2!$, benar $n!/3$).</p>
  </details>

  <details>
  <summary><h3>D. Ledakan kombinatorial pada pengujian perangkat lunak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pengujian seluruh urutan input (*exhaustive permutation testing*) tidak layak untuk $n$ sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu eksekusi simulasi untuk memeriksa seluruh $n!$ urutan pada laju proses tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Laju uji $R$ urutan/detik; total waktu $n!/R$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversikan detik ke tahun dengan pembagi $31{,}536{,}000$ ($365 \times 86{,}400$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pertumbuhan waktu dari $n=10$ hingga $n=20$ untuk menunjukkan sifat *exponential wall*. [S4] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada laju $10^9$ urutan/detik, $n=12$ butuh $0{,}48$ detik, tetapi $n=20$ ($2{,}43\times 10^{18}$) butuh $\approx 77$ tahun. Latihan: Berapa lama memeriksa $15! \approx 1{,}31\times 10^{12}$ urutan pada laju $10^6$ urutan/detik? (kunci: $\approx 15{,}1$ hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode heuristik pengujian *pairwise* di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2F dan Bab 16C ke rekayasa perangkat lunak.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan selisih waktu antara $n=15$ dan $n=20$.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kritis model permutasi digital</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa asumsi seragam dan independensi pada pemodelan dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kapan rumus $n^L$ atau $P(n,L)$ melebih-lebihkan keamanan atau kapasitas nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Bias manusia pada kata sandi; karakter wajib yang tidak seragam; ketergantungan semantik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus kombinatorial menghitung *ruang sintaksis teoretis*, bukan perilaku pengguna sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan selalu asumsi 'pemilihan acak seragam' saat melaporkan hasil perhitungan keamanan. [S3] [S1] [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meskipun 8 huruf kecil berjumlah $2{,}09\times 10^{11}$, kata kamus umum menyusutkan ruang serangan efektif secara drastis. Latihan: Jelaskan satu asumsi model yang dilanggar jika pengguna memilih tanggal lahir sebagai PIN 6 digit (kunci: ruang terbatas ke tanggal kalender valid, bukan $10^6$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis probabilitas non-seragam dibahas di cabang statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aplikasi modern dengan sikap kritis ilmiah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang teoretis maksimum otomatis sama dengan kekuatan nyata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis permutasi linear dan jembatan ke permutasi lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kerangka permutasi linear dan menyiapkan transisi konseptual menuju permutasi lingkaran (Buku 04).</p>

  <details>
  <summary><h3>A. Peta konsep menyeluruh Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur terpadu seluruh rumus dan strategi permutasi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan hubungan antara $n!$, $P(n,r)$, $n^r$, multiset, blok, celah, dan komplemen.</p>
  <h4>Poin bahasan</h4>
  <p>Taksonomi 4 kuadran: (berbeda vs ada identik) $\times$ (tanpa ulang vs dengan ulang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tentukan posisi soal di tabel 4 kuadran, lalu terapkan modifikasi kendala (blok/celah/komplemen/kasus).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun diagram peta konsep satu halaman untuk rujukan cepat ujian. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal `MATEMATIKA` masuk kuadran 'ada identik, kuota tetap'; kode PIN masuk 'berbeda, boleh ulang'. Latihan: Tempatkan 4 soal pilihan dari Bab 13–15 ke kuadran tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan materi baru melainkan konsolidasi menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–19 dalam satu kerangka mental kohesif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal daftar panjang rumus tanpa memahami hubungan penurunannya.</p>
  </details>

  <details>
  <summary><h3>B. Rangkuman teknik kendala dan kapan memakainya</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efektivitas blok, komplemen, celah, simetri, dan pemecahan kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih teknik terpendek untuk setiap kombinasi kendala standar.</p>
  <h4>Poin bahasan</h4>
  <p>Blok (berdampingan); celah ($b$ tak rapat); simetri (urutan relatif); komplemen (minimal 1 / 2 tak rapat).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan aturan efisiensi: pilih metode dengan jumlah kasus paling sedikit dan tanpa irisan tumpang tindih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pilihan teknik pada 2 soal campuran sebelum menghitung angka penuh. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 objek tak saling bersebelahan lebih cepat dengan celah daripada PIE 3 himpunan. Latihan: Tentukan apakah lebih pendek memakai komplemen atau langsung untuk 'string 5 digit memuat minimal 1 angka 7' (kunci: komplemen, $10^5 - 9^5 = 40{,}951$).</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik PIE penuh untuk banyak kendala dipelajari pada cabang khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan intuisi strategis dari Bab 8E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode yang memecah 6 kasus padahal komplemen hanya 1 pengurangan.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali batas permutasi linear: munculnya simetri rotasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan mengapa baris lurus dan meja bundar menghasilkan cacah berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara visual mengapa $n$ permutasi linear dapat runtuh menjadi 1 permutasi lingkaran.</p>
  <h4>Poin bahasan</h4>
  <p>Invariansi rotasi; kelas ekivalensi berukuran $n$; penerapan awal prinsip pembagian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ objek berbeda pada meja bundar (rotasi dianggap sama), banyak susunan adalah $n!/n = (n-1)!$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Putar satu barisan linear sebanyak $n$ posisi: semuanya menjadi susunan lingkaran yang sama. [S1] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: `(A,B,C)`, `(B,C,A)`, `(C,A,B)` berbeda di baris lurus, tetapi sama di meja bundar; sehingga $3!/3 = 2! = 2$. Latihan: Hitung susunan 5 orang mengelilingi meja bundar bila rotasi tak dibedakan (kunci: $4! = 24$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam meja bundar, gelang (refleksi), dan syarat kursi khusus menjadi milik Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan eksplisit langsung dari Buku 03 menuju Buku 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kursi bernomor di sekeliling meja bundar tetap memakai $(n-1)!$ (seharusnya tetap $n!$ karena berlabel).</p>
  </details>

  <details>
  <summary><h3>D. Menyiapkan jembatan ke kombinasi (Buku 05)</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas kembali hubungan rasio $P(n,r) / r!$ sebagai gerbang menuju kombinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara singkat mengapa membagi $P(n,r)$ dengan $r!$ menghapus urutan internal.</p>
  <h4>Poin bahasan</h4>
  <p>Penandaan berlebih oleh urutan internal $r!$; definisi awal pemilihan himpunan bagian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat urutan dari $r$ objek terpilih diabaikan, setiap himpunan bagian muncul tepat $r!$ kali dalam daftar $P(n,r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip pembagian Buku 02 untuk menunjukkan $C(n,r) = P(n,r)/r!$. [S2] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari `{A,B,C,D}`, $P(4,2)=12$ pasangan berurutan; bagi $2!=2$ menghasilkan $6$ pasangan tak terurut. Latihan: Gunakan hubungan yang sama untuk menentukan banyak subhimpunan 3 elemen dari 5 elemen (kunci: $P(5,3)/3! = 60/6 = 10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat segitiga Pascal, teorema binomial, dan *stars and bars* dibahas lengkap di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 02, Buku 03, dan Buku 05 secara mulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $n!$ langsung dengan $r!$ tanpa menyertakan $(n-r)!$.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi akhir kompetensi dan cek kesiapan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Memberi rubrik uji mandiri untuk menilai penguasaan Buku 03 sebelum berpindah ke Buku 04.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kesiapan diri pada 5 dimensi utama permutasi linear.</p>
  <h4>Poin bahasan</h4>
  <p>Rubrik 5 kompetensi: (1) $n!$ & $P(n,r)$, (2) $n^r$, (3) multiset, (4) blok/celah/komplemen, (5) estimasi & verifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lulus siap lanjut ke Buku 04 jika dapat menyelesaikan minimal 4 dari 5 soal lintas kategori tanpa melihat kunci dan lolos cek silang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat satu kategori terlemah untuk diulas ulang sebelum masuk permutasi lingkaran. [S3] [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal terpadu meliputi `P(8,3)`, anagram `BANANA` bersyarat, bilangan 3-digit genap, 4 pria-3 wanita celah, dan estimasi `10!`. Latihan: Kerjakan 1 soal evaluasi per dimensi dengan batas waktu 5 menit/soal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperkenalkan rumus baru pada subbab penutup.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 03 dalam rangkaian Rumpun 01. Prinsip dan Pemilihan Dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke Buku 04 sebelum benar-benar menguasai pemisahan kasus dan metode celah.</p>
  </details>

</details>

