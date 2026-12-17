<h1>Prinsip Inklusi-Eksklusi: Dasar dan Rumusnya</h1>

<h2>Identitas Buku dan Batas Cakupan</h2>
<ul>
  <li><strong>Bidang:</strong> 01. MATEMATIKA</li>
  <li><strong>Cabang:</strong> Matematika Diskrit</li>
  <li><strong>Rumpun:</strong> 02. Identitas dan Penghitungan Lanjut</li>
  <li><strong>Berkas:</strong> Blueprint Buku 09.md</li>
  <li><strong>Struktur:</strong> 19 bab, 99 subbab (seluruh subbab memuat 7 label wajib dan 1 label opsional <em>Kesalahan umum</em> di posisi terakhir)</li>
</ul>
<p><strong>Batas Cakupan:</strong> prinsip inklusi-eksklusi — rumus dasar, bentuk komplemen, formula saringan tepat/minimal <em>r</em>, pembuktian formal, pembobotan elemen, aplikasi keterbagian, fungsi totien Euler, persamaan linear bulat terbatas, fungsi surjektif dan bilangan Stirling jenis kedua, barisan/kata sandi terlarang, ketidaksamaan Bonferroni, pengantar inversi binomial/Möbius, dan verifikasi komputasional. Identitas operasi himpunan sebagai struktur abstrak menjadi milik cabang Logika Matematika Buku 23; peluang kejadian majemuk dengan inklusi-eksklusi menjadi milik cabang Probabilitas Buku 03; teori derangemen lengkap, <em>problème des ménages</em>, dan polinomial benteng (<em>rook polynomials</em>) menjadi milik Buku 10 (<em>Derangemen dan Aplikasi Inklusi-Eksklusi</em>).</p>

<h2>Daftar Bab Buku 09</h2>
<ol>
  <li>Bab 1: Intuisi Penghitungan Berlebih dan Koreksi Awal (5 subbab)</li>
  <li>Bab 2: Rumus Inklusi-Eksklusi Dua Himpunan (6 subbab)</li>
  <li>Bab 3: Rumus Inklusi-Eksklusi Tiga Himpunan (5 subbab)</li>
  <li>Bab 4: Perumuman untuk n Himpunan Berhingga (5 subbab)</li>
  <li>Bab 5: Tiga Metode Pembuktian Formal (6 subbab)</li>
  <li>Bab 6: Bentuk Komplemen dan Pencacahan Tanpa Sifat (5 subbab)</li>
  <li>Bab 7: Sifat Tepat r dan Minimal r (Formula Saringan) (5 subbab)</li>
  <li>Bab 8: Pembobotan Elemen dan Fungsi Bobot Umum (6 subbab)</li>
  <li>Bab 9: Aplikasi pada Keterbagian Bilangan Bulat (5 subbab)</li>
  <li>Bab 10: Fungsi Totien Euler via Inklusi-Eksklusi (5 subbab)</li>
  <li>Bab 11: Penyelesaian Persamaan Linear Bulat Terbatas (5 subbab)</li>
  <li>Bab 12: Pencacahan Fungsi Surjektif dan Bilangan Stirling (6 subbab)</li>
  <li>Bab 13: Susunan dan Barisan dengan Pola Terlarang (5 subbab)</li>
  <li>Bab 14: Kendala Kata Sandi dan String Berkarakter (5 subbab)</li>
  <li>Bab 15: Ketidaksamaan Bonferroni dan Pemotongan Deret (5 subbab)</li>
  <li>Bab 16: Diagnostik Kesalahan dan Jebakan Penghitungan (5 subbab)</li>
  <li>Bab 17: Strategi Transformasi dan Reduksi Simetri (5 subbab)</li>
  <li>Bab 18: Pengantar Inversi Binomial dan Jembatan ke Möbius (5 subbab)</li>
  <li>Bab 19: Studi Kasus Sintesis dan Verifikasi Komputasional (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Intuisi Penghitungan Berlebih dan Koreksi Awal</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun kesadaran intuitif tentang mengapa aturan penjumlahan gagal ketika himpunan-himpunan saling bertumpuk, serta bagaimana koreksi satu langkah mengembalikan nilai cacah yang tepat.</p>

  <details>
  <summary><h3>A. Kegagalan aturan penjumlahan saat irisan tak kosong</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan batas berlakunya aturan penjumlahan dasar pada himpunan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi ketika penjumlahan kardinalitas $|A|+|B|$ menghasilkan angka lebih besar dari $|A \cup B|$ dan menghitung besarnya selisih kelebihan.</p>
  <h4>Poin bahasan</h4><p>Menelaah syarat saling lepas $A \cap B = \emptyset$; menganalisis anggota ganda pada gabungan dua kelas data; membandingkan hasil cacah manual terhadap penjumlahan naif (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>$A, B$ himpunan berhingga; $|A|$ menyatakan kardinalitas (banyak anggota berbeda); $A \cap B$ adalah irisan; $A \cup B$ adalah gabungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penjumlahan murni berlaku hanya bila $|A \cap B| = 0$. Saat $|A \cap B| > 0$, kelebihan cacah tepat sama dengan $|A| + |B| - |A \cup B| = |A \cap B|$ karena setiap elemen irisan dihitung dua kali (Brualdi, 2010, Bab 6.1).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 18 siswa mengikuti klub robotika dan 14 siswa mengikuti klub astronomi, sementara 5 siswa aktif di keduanya, penjumlahan naif memberi $18+14=32$, padahal cacah uniknya $32-5=27$. Latihan: dari 22 peserta lomba catur dan 19 peserta debat dengan total 34 siswa unik, tentukan banyak siswa yang mengikuti kedua lomba (jawab: 7).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya meninjau dua himpunan berhingga secara kualitatif dan selisih satu langkah; penurunan pembuktian formal ditangani di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik masuk buku sebelum perumusan formal dua himpunan di Subbab 1B dan Bab 2A; menggantungkan pada pemahaman kardinalitas dasar dari rumpun 01.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil $|A|+|B|$ selalu merepresentasikan banyak objek unik tanpa memeriksa keberadaan elemen bersama.</p>
  </details>

  <details>
  <summary><h3>B. Representasi tumpang tindih dengan diagram Venn</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan diagram Venn sebagai alat visual pencatatan cacah wilayah terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup memetakan data mentah dua kategori ke dalam wilayah-wilayah disjoin pada diagram Venn dan membaca gabungan maupun komplemennya.</p>
  <h4>Poin bahasan</h4><p>Menempatkan irisan terlebih dahulu dari dalam ke luar; membedakan label himpunan penuh dengan label wilayah eksklusif; memverifikasi jumlah total wilayah terhadap semesta (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah eksklusif $A \setminus B$ memuat anggota hanya di $A$; $B \setminus A$ hanya di $B$; $A \cap B$ di keduanya; $(A \cup B)^c$ di luar keduanya dalam semesta $U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konstruksi: (1) isi $|A \cap B|$; (2) hitung $|A \setminus B| = |A| - |A \cap B|$; (3) hitung $|B \setminus A| = |B| - |A \cap B|$; (4) isi luar lingkaran $|U| - (|A\setminus B|+|A\cap B|+|B\setminus A|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 50 mahasiswa, 28 memakai Linux, 20 memakai macOS, dan 9 memakai keduanya. Wilayah eksklusif Linux = 19, keduanya = 9, eksklusif macOS = 11, dan tidak keduanya = 11. Latihan: gambarlah wilayah untuk 60 responden dengan 35 pembaca koran cetak, 24 pembaca daring, dan 10 pembaca keduanya; hitung yang tidak membaca keduanya (jawab: 11).</p>
  <h4>Batas Cakupan</h4><p>Diagram Venn praktis dibahas hingga dua kategori di sini dan tiga kategori di Bab 3; tidak dipakai untuk $n \ge 4$ himpunan sebagai alat hitung utama.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan gagasan cacah ganda dari Subbab 1A menuju pemetaan wilayah yang menjadi bekal Subbab 1C dan Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan angka penuh $|A|$ langsung ke daerah eksklusif $A \setminus B$, sehingga irisan terhitung berlebih.</p>
  </details>

  <details>
  <summary><h3>C. Tabel kontingensi dua atribut sebagai alternatif numerik</h3></summary>

  <p><strong>Catatan:</strong> Menyusun data tumpang tindih dalam tabel baris-kolom $2\times 2$ untuk penghitungan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi narasi survei dua atribut ke tabel kontingensi $2\times 2$ dan melengkapi sel kosong menggunakan penjumlahan marginal.</p>
  <h4>Poin bahasan</h4><p>Struktur baris (atribut $A$ vs $\bar{A}$) dan kolom (atribut $B$ vs $\bar{B}$); konsistensi jumlah marginal baris, kolom, dan total grand $|U|$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$n_{11}=|A\cap B|$, $n_{10}=|A\cap B^c|$, $n_{01}=|A^c\cap B|$, $n_{00}=|A^c\cap B^c|$, dengan total $|U|=n_{11}+n_{10}+n_{01}+n_{00}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi baris dan kolom: $n_{10}=|A|-n_{11}$, $n_{01}=|B|-n_{11}$, dan $n_{00}=|U|-|A|-|B|+n_{11}$. Periksa apakah seluruh empat sel bernilai bulat non-negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 80 sampel produk, 45 lolos uji ketahanan, 52 lolos uji warna, dan 12 tidak lolos keduanya. Maka $n_{00}=12$, sehingga $|A\cup B|=68$ dan $n_{11}=45+52-68=29$. Latihan: lengkapi tabel untuk $|U|=100, |A|=63, |B|=48, n_{00}=15$ (jawab: $n_{11}=26, n_{10}=37, n_{01}=22$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas tabel deterministik dua dimensi tanpa uji independensi statistik atau chi-kuadrat.</p>
  <h4>Keterkaitan</h4><p>Memberikan sudut pandang aljabar-tabular bagi Subbab 1B dan menjadi fondasi studi kasus pendataan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan angka marginal (total baris/kolom) dengan isi sel interior sehingga jumlah total terduplikasi menjadi $2|U|$.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi batas atas naif dan rentang kemungkinan irisan</h3></summary>

  <p><strong>Catatan:</strong> Menentukan interval nilai yang mungkin bagi $|A \cup B|$ dan $|A \cap B|$ saat irisan tidak diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas bawah dan batas atas kardinalitas gabungan serta irisan menggunakan ketidaksamaan dasar himpunan.</p>
  <h4>Poin bahasan</h4><p>Batas Fréchet sederhana pada dua himpunan; skenario penyertaan maksimal (satu himpunan termuat di himpunan lain); skenario saling lepas semaksimal mungkin dalam semesta $U$ (Aigner, 2007, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>$\max(|A|,|B|) \le |A\cup B| \le \min(|U|, |A|+|B|)$; $\max(0, |A|+|B|-|U|) \le |A\cap B| \le \min(|A|,|B|)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan batas bawah irisan, maksimalkan gabungan hingga $|U|$ lalu hitung $|A|+|B|-|U|$; jika negatif, gunakan $0$. Untuk batas atas irisan, ambil nilai terkecil di antara $|A|$ dan $|B|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kelas berisi 40 orang, 26 lulus kuis aljabar dan 23 lulus kuis logika. Maka minimal $26+23-40=9$ orang lulus keduanya, dan maksimal $\min(26,23)=23$. Latihan: tentukan rentang $|A\cap B|$ bila $|U|=30, |A|=12, |B|=11$ (jawab: $[0, 11]$).</p>
  <h4>Batas Cakupan</h4><p>Pembatasan hanya untuk dua himpunan; perumuman batas deret untuk $n$ himpunan dibahas pada ketidaksamaan Bonferroni di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan intuisi koreksi di Subbab 1A–1C ke konsep ketidakpastian data parsial di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas bawah negatif untuk irisan alih-alih memangkasnya menjadi nol.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi manual pada daftar elemen eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Membangun kebiasaan menguji rumus pada himpunan kecil yang seluruh anggotanya tertulis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi dugaan koreksi penghitungan ganda lewat daftar elemen terurut dan penghapusan duplikat.</p>
  <h4>Poin bahasan</h4><p>Penyusunan himpunan eksplisit berukuran kecil; pencacahan langsung dengan tanda frekuensi kemunculan tiap elemen; pembandingan dengan $|A|+|B|-|A\cap B|$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Multiplicity (frekuensi kemunculan) $c(x)$ suatu elemen $x$ dalam daftar gabungan mentah sebelum deduplikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar $L$ dari gabungan mentah $A$ diikuti $B$; hitung $c(x) \in \{1,2\}$ untuk tiap $x$; buktikan bahwa $\sum_x c(x) - |\{x: c(x)=2\}| = |\{x: c(x)\ge 1\}|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $A=\{2,4,6,8,10\}$ dan $B=\{3,6,9\}$. Daftar mentah berukuran $5+3=8$ dengan elemen 6 muncul dua kali. Pengurangan 1 duplikat menghasilkan 7 elemen unik: $\{2,3,4,6,8,9,10\}$. Latihan: verifikasi $A=\{a,b,c,d\}$ dan $B=\{b,d,e,f,g\}$ secara manual (jawab: 7 elemen unik).</p>
  <h4>Batas Cakupan</h4><p>Berlaku sebagai alat uji skala kecil; tidak efisien untuk himpunan ratusan elemen ke atas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sekaligus menyiapkan metode verifikasi kontribusi elemen yang diformalkan pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung elemen yang tidak tercantum di salah satu himpunan ketika menghitung ulang semesta.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Rumus Inklusi-Eksklusi Dua Himpunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan identitas dasar dua himpunan beserta tiga sudut pembuktian dan variasi aljabar yang langsung muncul dalam perhitungan sehari-hari.</p>

  <details>
  <summary><h3>A. Pernyataan formal dan syarat berlakunya rumus dua himpunan</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan teorema dasar inklusi-eksklusi untuk tepat dua himpunan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan pernyataan formal teorema $|A \cup B|$ dan memeriksa prasyarat keberhinggaan himpunan sebelum menerapkannya.</p>
  <h4>Poin bahasan</h4><p>Bunyi teorema untuk $A, B$ berhingga; simetri terhadap penukaran $A$ dan $B$; kasus khusus $A \subseteq B$ serta $A \cap B = \emptyset$ (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>$|A \cup B| = |A| + |B| - |A \cap B|$ untuk setiap pasangan himpunan berhingga $A$ dan $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memakai rumus, pastikan: (1) kedua himpunan terdefinisi jelas dan berhingga; (2) definisi keanggotaan $A$ dan $B$ menggunakan objek yang sama; (3) jumlahkan $|A|+|B|$ lalu kurangi $|A\cap B|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan bulat positif $\le 100$ yang habis dibagi 4 sebanyak 25, habis dibagi 6 sebanyak 16, dan habis dibagi $\operatorname{kpk}(4,6)=12$ sebanyak 8. Maka gabungannya $25+16-8=33$. Latihan: hitung bilangan bulat dari 1 sampai 90 yang habis dibagi 3 atau 5 (jawab: $30+18-6=42$).</p>
  <h4>Batas Cakupan</h4><p>Identitas himpunan abstrak dan hukum distributif di luar kebutuhan kardinalitas diserahkan ke Logika Matematika Buku 23.</p>
  <h4>Keterkaitan</h4><p>Memperluas intuisi Bab 1 menjadi teorema formal yang menjadi pijakan kasus tiga himpunan di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus pada himpunan tak hingga seperti $\mathbb{N}$ sehingga menghasilkan ekspresi tak terdefinisi $\infty - \infty$.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian melalui partisi himpunan saling lepas</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan rumus dua himpunan dengan memecah gabungan menjadi tiga bagian yang tidak tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan bukti lengkap berbasis partisi disjoin tanpa melompati satu langkah aljabar pun.</p>
  <h4>Poin bahasan</h4><p>Penguraian $A = (A\setminus B) \sqcup (A\cap B)$ dan $B = (B\setminus A) \sqcup (A\cap B)$; penerapan aturan penjumlahan pada bagian saling lepas; substitusi dan penataan suku (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol $\sqcup$ menyatakan gabungan himpunan saling lepas (disjoin); $A \setminus B = \{x \in A : x \notin B\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) $|A\cup B| = |A\setminus B| + |A\cap B| + |B\setminus A|$; (2) substitusi $|A\setminus B| = |A|-|A\cap B|$ dan $|B\setminus A|=|B|-|A\cap B|$; (3) sederhanakan menjadi $|A|+|B|-|A\cap B|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=\{1,2,3,4\}$ dan $B=\{3,4,5\}$: $|A\setminus B|=2$, $|A\cap B|=2$, $|B\setminus A|=1$, total $2+2+1=5 = 4+3-2$. Latihan: tuliskan ketiga bagian partisi untuk $A=\{2k: 1\le k\le 6\}$ dan $B=\{3k: 1\le k\le 4\}$ serta buktikan kesamaannya (jawab: $4+2+2=8$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aksioma teori himpunan ZFC; mengandaikan sifat dasar kardinalitas partisi berhingga.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan visualisasi Subbab 1B untuk melahirkan bukti deduktif pertama dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi eksplisit bahwa ketiga potongan benar-benar saling lepas sebelum menjumlahkan ukurannya.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian melalui fungsi indikator</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan hubungan aljabar antara operasi himpunan dan aritmetika biner $\{0,1\}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan rumus dua himpunan dengan mengalikan dan menjumlahkan fungsi indikator pada setiap elemen semesta.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi indikator $\mathbf{1}_A(x)$; sifat $\mathbf{1}_{A\cap B} = \mathbf{1}_A \mathbf{1}_B$ dan $\mathbf{1}_{A^c} = 1 - \mathbf{1}_A$; penjumlahan atas seluruh $x \in U$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{1}_A(x) = 1$ jika $x \in A$, dan $0$ jika $x \notin A$; kardinalitas memenuhi $|A| = \sum_{x \in U} \mathbf{1}_A(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis identitas titik demi titik: $1 - \mathbf{1}_{A\cup B} = (1-\mathbf{1}_A)(1-\mathbf{1}_B) = 1 - \mathbf{1}_A - \mathbf{1}_B + \mathbf{1}_A\mathbf{1}_B$. Pindahkan suku lalu jumlahkan ke seluruh $x \in U$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji empat kombinasi $(\mathbf{1}_A(x), \mathbf{1}_B(x)) \in \{(0,0),(1,0),(0,1),(1,1)\}$; pada $(1,1)$ ruas kanan $1+1-1=1=\mathbf{1}_{A\cup B}(x)$. Latihan: buktikan $\mathbf{1}_{A\setminus B} = \mathbf{1}_A(1-\mathbf{1}_B)$ dan jumlahkan untuk mendapatkan $|A\setminus B|=|A|-|A\cap B|$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi indikator atas semesta berhingga; versi ekspektasi variabel acak diserahkan ke Probabilitas Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik aljabar yang akan menggeneralisasi langsung ke $n$ himpunan pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $\mathbf{1}_{A\cup B}$ menjadi $\mathbf{1}_A + \mathbf{1}_B$ tanpa menyertakan pengurangan hasil kali indikator.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung ukuran irisan dan melengkapi data yang hilang</h3></summary>

  <p><strong>Catatan:</strong> Membalik rumus dua himpunan untuk mencari $|A \cap B|$, $|A|$, atau $|B|$ saat nilai lain diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan linier satu variabel dari rumus dua himpunan untuk memperoleh besaran tak diketahui.</p>
  <h4>Poin bahasan</h4><p>Isolasi suku $|A\cap B| = |A|+|B|-|A\cup B|$; pencarian $|A|$ jika $|A\cup B|, |B|, |A\cap B|$ diketahui; pengecekan konsistensi hasil (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat kuantitas saling terikat: $|A|, |B|, |A\cap B|, |A\cup B|$; mengetahui tiga di antaranya menentukan satu sisanya secara unik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur ulang persamaan sesuai target: (1) irisan $= |A|+|B|-|A\cup B|$; (2) $|A| = |A\cup B| - |B| + |A\cap B|$. Wajib cek syarat $0 \le |A\cap B| \le \min(|A|,|B|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam survei 120 pengguna, 75 memakai fitur ekspor, 68 memakai fitur sinkronisasi, dan 15 tidak memakai keduanya. Maka $|A\cup B|=105$, sehingga $|A\cap B|=75+68-105=38$. Latihan: jika $|A\cup B|=90$, $|B|=54$, dan $|A\cap B|=19$, hitung $|A|$ (jawab: 55).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup regresi atau imputasi statistik saat lebih dari satu variabel tidak diketahui.</p>
  <h4>Keterkaitan</h4><p>Memperluas penggunaan rumus Subbab 2A dan menjadi latihan dasar bagi pemodelan soal cerita di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Salah memindahkan tanda negatif saat mengisolasi $|A\cap B|$, misalnya menulis $|A\cup B| - |A| - |B|$.</p>
  </details>

  <details>
  <summary><h3>E. Kardinalitas selisih simetris dua himpunan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung banyak elemen yang dimiliki tepat satu dari dua himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memakai rumus $|A \triangle B| = |A| + |B| - 2|A \cap B|$.</p>
  <h4>Poin bahasan</h4><p>Definisi selisih simetris $A \triangle B = (A\setminus B) \cup (B\setminus A)$; mengapa faktor pengurang bernilai 2, bukan 1; perbandingan terhadap gabungan (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>$A \triangle B$ adalah himpunan elemen yang berada di tepat satu di antara $A$ dan $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan: $|A\triangle B| = |A\cup B| - |A\cap B| = (|A|+|B|-|A\cap B|) - |A\cap B| = |A|+|B|-2|A\cap B|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 32 siswa suka fisika, 27 suka kimia, dan 11 suka keduanya, yang menyukai tepat satu mata pelajaran adalah $32+27-2(11)=37$. Latihan: buktikan $|A\triangle B|=|U|-|A\cap B|-|A^c\cap B^c|$ dan uji untuk $|U|=50, |A|=20, |B|=25, |A\cap B|=8$ (jawab: 29).</p>
  <h4>Batas Cakupan</h4><p>Selisih simetris untuk $n \ge 3$ himpunan sebagai kasus umum "tepat $r=1$ sifat" ditangani di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan intuitif menuju formula $E_1$ (tepat satu sifat) pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $|A\cap B|$ hanya sekali sehingga justru menghitung gabungan $|A\cup B|$.</p>
  </details>

  <details>
  <summary><h3>F. Contoh terintegrasi dua himpunan dan pemeriksaan konsistensi</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan penyaringan numerik, pembuktian batas, dan verifikasi terbalik pada satu studi kasus ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan masalah dua himpunan bertingkat dan memeriksa kelayakan logis jawaban akhirnya.</p>
  <h4>Poin bahasan</h4><p>Verifikasi empat nilai wilayah; pengecekan batas Fréchet; konversi balik dari wilayah eksklusif ke kardinalitas penuh (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor wilayah $(|A\setminus B|, |A\cap B|, |B\setminus A|, |(A\cup B)^c|)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit: (1) hitung setiap komponen wilayah; (2) pastikan semua komponen $\ge 0$; (3) jumlahkan keempatnya dan cocokkan dengan $|U|$; (4) jumlahkan ulang untuk memverifikasi $|A|$ dan $|B|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 150 berkas kode, 85 gagal uji linter, 60 gagal uji tipe, dan 25 gagal keduanya. Wilayah: hanya linter = 60, keduanya = 25, hanya tipe = 35, lolos keduanya = 30. Total: $60+25+35+30=150$. Latihan: periksa apakah data $|U|=80, |A|=50, |B|=45, |A\cap B|=10$ konsisten (jawab: tidak, karena $|A\cup B|=85>80$).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus dibatasi dua kriteria; data tiga kriteria atau lebih dipindahkan ke Bab 3 dan Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan protokol pemeriksaan yang akan diperluas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerima hasil perhitungan tanpa memeriksa apakah $|A\cup B| \le |U|$ terpenuhi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Rumus Inklusi-Eksklusi Tiga Himpunan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas penghitungan ganda ke tiga himpunan berhingga, menekankan munculnya koreksi positif untuk irisan tiga agar elemen di pusat diagram tidak terhapus.</p>

  <details>
  <summary><h3>A. Pernyataan formal rumus tiga himpunan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan tujuh suku pada ekspansi $|A \cup B \cup C|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan rumus lengkap tiga himpunan dengan tanda yang tepat dan menghitung nilainya dari tujuh kardinalitas yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Kelompok suku tunggal, berpasangan, dan bertiga; alasan konseptual mengapa $|A\cap B\cap C|$ ditambahkan kembali (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>$S_1 = |A|+|B|+|C|$, $S_2 = |A\cap B|+|A\cap C|+|B\cap C|$, $S_3 = |A\cap B\cap C|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $|A\cup B\cup C| = S_1 - S_2 + S_3$. Verifikasi bahwa elemen di pusat terhitung $+3$ pada $S_1$, $-3$ pada $S_2$, lalu $+1$ pada $S_3$, sehingga neto $+1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan $|A|=40, |B|=35, |C|=30, |A\cap B|=15, |A\cap C|=12, |B\cap C|=10, |A\cap B\cap C|=6$. Maka $S_1=105, S_2=37, S_3=6$, gabungan $=105-37+6=74$. Latihan: hitung gabungan jika $S_1=90, S_2=28, S_3=5$ (jawab: 67).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian umum untuk $n$ himpunan; induksi umum ditempatkan di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Bab 2A sekaligus memperkenalkan notasi $S_k$ yang akan dipakai hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada pengurangan tiga irisan berpasangan sehingga elemen di irisan tiga bernilai neto nol.</p>
  </details>

  <details>
  <summary><h3>B. Pelacakan cacah tujuh wilayah pada diagram Venn tiga himpunan</h3></summary>

  <p><strong>Catatan:</strong> Mengurai kontribusi tiap elemen pada tujuh wilayah atomik di dalam $A \cup B \cup C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi bahwa setiap dari tujuh wilayah terhitung tepat satu kali oleh kombinasi $S_1 - S_2 + S_3$.</p>
  <h4>Poin bahasan</h4><p>Tabel cacah kontribusi per wilayah (hanya 1 himpunan, tepat 2 himpunan, tepat 3 himpunan); pengecekan aljabar $1$, $2-1=1$, $3-3+1=1$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Tujuh wilayah disjoin: 3 wilayah satu-himpunan ($|A\setminus(B\cup C)|$, dst.), 3 wilayah dua-himpunan ($|(A\cap B)\setminus C|$, dst.), dan 1 wilayah pusat ($A\cap B\cap C$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel tiga baris (jenis wilayah) dan tiga kolom ($S_1, -S_2, +S_3$); jumlahkan setiap baris untuk memperoleh angka $1$ pada seluruh kolom total.</p>
  <h4>Contoh &amp; latihan</h4><p>Wilayah eksklusif $A$: kontribusi $+1-0+0=1$. Wilayah tepat $A$ dan $B$: $+2-1+0=1$. Wilayah $A\cap B\cap C$: $+3-3+1=1$. Latihan: hitung nilai neto bagi elemen pusat jika seseorang keliru memakai $S_1 - S_2 - S_3$ (jawab: $-1$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian visual tabel kontribusi terbatas pada $n=3$; argumen binomial umum dikaji di Bab 5B.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi tanda bergantian yang akan digeneralisasi ke $n$ himpunan di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $|A\cap B|$ hanya memuat wilayah dua-himpunan tanpa menyadari ia turut mencakup pusat $A\cap B\cap C$.</p>
  </details>

  <details>
  <summary><h3>C. Mengisi wilayah atomik dari dalam ke luar</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi data kardinalitas gabungan dan irisan menjadi isi masing-masing dari tujuh wilayah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara berurutan tujuh wilayah disjoin dari data survei tiga kategori.</p>
  <h4>Poin bahasan</h4><p>Urutan wajib pengisian: pusat ($S_3$) → irisan eksklusif dua himpunan → himpunan tunggal eksklusif → komplemen semesta (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan dua eksklusif $r_{AB} = |(A\cap B)\setminus C| = |A\cap B| - |A\cap B\cap C|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung: (1) $r_{ABC}=|A\cap B\cap C|$; (2) $r_{AB}=|A\cap B|-r_{ABC}$ (dan serupa untuk $AC, BC$); (3) $r_A=|A|-r_{AB}-r_{AC}-r_{ABC}$ (dan serupa untuk $B, C$); (4) $r_0 = |U| - \sum r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan data Subbab 3A ($|U|=100$): $r_{ABC}=6$, $r_{AB}=9, r_{AC}=6, r_{BC}=4$, $r_A=19, r_B=16, r_C=14$, dan $r_0=26$. Jumlah: $6+9+6+4+19+16+14+26=100$. Latihan: cari $r_A$ jika $|A|=50, |A\cap B|=18, |A\cap C|=15, |A\cap B\cap C|=7$ (jawab: 24).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh tujuh angka input konsisten; kasus data bertentangan dibahas di Subbab 3E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus gabungan Subbab 3A dengan keterampilan membaca data survei pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menulis $|A\cap B|$ langsung sebagai $r_{AB}$ sehingga mengurangi $r_{ABC}$ secara berlebih dan menghasilkan $r_A$ negatif.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung elemen yang memenuhi tepat satu atau tepat dua kategori</h3></summary>

  <p><strong>Catatan:</strong> Menjumlahkan kelompok wilayah yang relevan untuk menjawab pertanyaan kualitatif tiga kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung menghitung cacah elemen dengan tepat 1 sifat dan tepat 2 sifat dari $S_1, S_2, S_3$ tanpa menggambar ulang diagram.</p>
  <h4>Poin bahasan</h4><p>Rumus ringkas tepat dua: $S_2 - 3S_3$; rumus ringkas tepat satu: $S_1 - 2S_2 + 3S_3$; pengecekan jumlah $E_1 + E_2 + E_3 = |A\cup B\cup C|$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_1$ banyak elemen tepat di 1 himpunan; $E_2$ tepat di 2 himpunan; $E_3 = S_3$ tepat di ketiganya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan: $E_2 = (|A\cap B|-S_3)+(|A\cap C|-S_3)+(|B\cap C|-S_3) = S_2 - 3S_3$. Lalu $E_1 = S_1 - 2E_2 - 3E_3 = S_1 - 2S_2 + 3S_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data Subbab 3A ($S_1=105, S_2=37, S_3=6$): $E_2 = 37 - 18 = 19$ dan $E_1 = 105 - 74 + 18 = 49$. Cek: $49+19+6=74$. Latihan: hitung $E_1$ dan $E_2$ bila $S_1=120, S_2=45, S_3=8$ (jawab: $E_2=21, E_1=54$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus untuk $n=3$; formula umum untuk $n$ himpunan dengan koefisien binomial dikaji di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memberikan contoh konkret pertama dari formula saringan $E_r$ yang akan diperumum pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $S_3$ hanya satu kali alih-alih tiga kali saat menghitung $E_2 = S_2 - 3S_3$.</p>
  </details>

  <details>
  <summary><h3>E. Uji non-negativitas dan deteksi data tiga himpunan yang mustahil</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kelayakan matematis himpunan data survei sebelum menerbitkan kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa suatu laporan data tiga kategori mustahil secara matematis melalui kontradiksi wilayah negatif.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu non-negativitas pada 8 wilayah; batas bawah $S_3$ dan batas atas $|A\cup B\cup C| \le |U|$; identifikasi kontradiksi sederhana (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Data disebut layak (realizable) jika terdapat nilai bulat $r_W \ge 0$ untuk seluruh 8 wilayah $W$ yang mereproduksi semua angka input.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $r_{ABC}$, tiga nilai $r_{XY}$, tiga nilai $r_X$, dan $r_0$. Begitu satu saja bernilai $&lt;0$, nyatakan data tidak konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah laporan mengklaim $|U|=50, |A|=|B|=|C|=30, |A\cap B|=|A\cap C|=|B\cap C|=15, S_3=0$. Maka $|A\cup B\cup C| = 90 - 45 + 0 = 45 \le 50$, tetapi $r_A = 30-15-15+0=0$ dan semua valid. Namun jika $S_3=20$, maka $r_{AB}=15-20=-5&lt;0$ (mustahil). Latihan: uji kelayakan $|A|=20, |B|=20, |C|=20, |A\cap B|=12, |A\cap C|=12, S_3=2$ (jawab: $r_A = -2$, mustahil).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi linier untuk memperbaiki data survei yang mengandung galat sampling.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemeriksaan konsistensi dua himpunan (Subbab 2F) dan mendahului protokol diagnostik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek $0 \le |A\cup B\cup C| \le |U|$ tanpa memeriksa tanda ketujuh wilayah interior.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Perumuman untuk n Himpunan Berhingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformulasikan prinsip inklusi-eksklusi untuk sebarang $n$ himpunan berhingga dengan notasi sigma terindeks serta membahas ledakan eksponensial jumlah sukunya.</p>

  <details>
  <summary><h3>A. Notasi terindeks dan jumlah simetris S_k</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan penulisan rumus inklusi-eksklusi panjang menggunakan indeks subset $I \subseteq [n]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membaca dan menuliskan $S_k$ secara presisi menggunakan notasi himpunan indeks.</p>
  <h4>Poin bahasan</h4><p>Himpunan indeks $[n]=\{1,2,\dots,n\}$; definisi $S_k = \sum_{1\le i_1 \lt \dots \lt i_k \le n} |A_{i_1}\cap\dots\cap A_{i_k}|$; banyak suku $\binom{n}{k}$ dalam $S_k$ (Sumber: Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$[n]=\{1,\dots,n\}$; untuk $I \subseteq [n]$ tak kosong, $A_I = \bigcap_{i\in I} A_i$; $S_k = \sum_{|I|=k} |A_I|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus umum: $\left|\bigcup_{i=1}^n A_i\right| = \sum_{k=1}^n (-1)^{k-1} S_k = \sum_{\emptyset \neq I \subseteq [n]} (-1)^{|I|-1} |A_I|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=4$, $S_1$ memuat $\binom{4}{1}=4$ suku, $S_2$ memuat $\binom{4}{2}=6$ suku, $S_3$ memuat $\binom{4}{3}=4$ suku, dan $S_4$ memuat $\binom{4}{4}=1$ suku. Total: $15$ suku. Latihan: hitung banyak suku dalam $S_3$ dan total suku untuk $n=6$ (jawab: $20$ dan $63$).</p>
  <h4>Batas Cakupan</h4><p>Belum membahas pemotongan parsial deret $S_k$ (ketidaksamaan Bonferroni di Bab 15).</p>
  <h4>Keterkaitan</h4><p>Mentransformasikan notasi Bab 3 ke bentuk ringkas yang digunakan pada pembuktian Bab 5 dan algoritma Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan pasangan indeks berulang seperti $(1,2)$ dan $(2,1)$ alih-alih mewajibkan $i_1 &lt; i_2$.</p>
  </details>

  <details>
  <summary><h3>B. Pola tanda bergantian dan konvensi paritas</h3></summary>

  <p><strong>Catatan:</strong> Memahami peran faktor $(-1)^{k-1}$ pada gabungan dan $(-1)^k$ pada komplemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tanda setiap tingkat $k$ tanpa kebingungan antara bentuk gabungan dan bentuk komplemen.</p>
  <h4>Poin bahasan</h4><p>Kaitan paritas ganjil/genap dengan penambahan dan pengurangan; mengapa suku pertama gabungan bertanda positif sedangkan komplemen bertanda negatif setelah $|U|$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$(-1)^{k-1} = +1$ untuk $k$ ganjil, $-1$ untuk $k$ genap; sebaliknya $(-1)^k = -(-1)^{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda: untuk $|\bigcup A_i|$, gunakan $(-1)^{k-1}S_k$ ($+S_1 - S_2 + S_3 - \cdots$). Untuk $|U \setminus \bigcup A_i|$, kurangkan dari $|U|$ sehingga menjadi $|U| + \sum_{k=1}^n (-1)^k S_k$ ($|U| - S_1 + S_2 - S_3 + \cdots$).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=5$, suku terakhir pada gabungan adalah $+(-1)^4 S_5 = +S_5$, sedangkan pada komplemen adalah $(-1)^5 S_5 = -S_5$. Latihan: tuliskan urutan tanda lengkap untuk gabungan $n=7$ himpunan (jawab: $+,-,+,-,+,-,+$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi Möbius pada poset umum; keterkaitannya disimpan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengunci konsistensi tanda sebelum menurunkan bentuk komplemen pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai $(-1)^k$ pada rumus gabungan sehingga memperoleh nilai negatif dari kardinalitas.</p>
  </details>

  <details>
  <summary><h3>C. Ekspansi eksplisit empat himpunan</h3></summary>

  <p><strong>Catatan:</strong> Menjabarkan seluruh 15 suku untuk $n=4$ guna melatih ketelitian pengindeksan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan dan menghitung nilai $|A_1\cup A_2\cup A_3\cup A_4|$ pada soal numerik terstruktur.</p>
  <h4>Poin bahasan</h4><p>Daftar 4 himpunan tunggal, 6 pasangan, 4 irisan tiga, dan 1 irisan empat; penataan komputasi bertahap dalam empat baris (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan indeks: $(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)$; triplet: $(1,2,3),(1,2,4),(1,3,4),(2,3,4)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $S_1, S_2, S_3, S_4$ secara terpisah pada empat baris berbeda, lalu gabungkan $(S_1 + S_3) - (S_2 + S_4)$ agar meminimalkan salah tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal semua $|A_i|=10$, setiap irisan dua berukuran $4$, setiap irisan tiga berukuran $2$, dan irisan empat berukuran $1$. Maka $S_1=40, S_2=24, S_3=8, S_4=1$; gabungan $=(40+8)-(24+1)=23$. Latihan: ulangi bila irisan dua bernilai $5$, lainnya tetap (jawab: 17).</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai contoh transisi ke $n$ umum; untuk $n \ge 5$ dianjurkan tidak menuliskan seluruh $2^n-1$ suku secara manual kecuali simetris.</p>
  <h4>Keterkaitan</h4><p>Jembatan praktis dari Bab 3 ($n=3$) menuju kasus simetris Subbab 4D.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan salah satu dari enam pasangan atau empat triplet karena pengindeksan tidak diurutkan leksikografis.</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan kasus simetris (irisan bergantung hanya pada k)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan simetri ketika $|A_I| = a_k$ bernilai sama untuk seluruh subset $I$ berukuran $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereduksi $2^n - 1$ suku menjadi hanya $n$ suku memakai koefisien binomial $\binom{n}{k}$.</p>
  <h4>Poin bahasan</h4><p>Kondisi simetri $a_k = |A_I|$ untuk semua $|I|=k$; bentuk ringkas $\sum_{k=1}^n (-1)^{k-1} \binom{n}{k} a_k$; aplikasi awal pada penghitungan fungsi dan himpunan identik (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>$a_k$: ukuran bersama setiap irisan $k$ himpunan yang dipilih dari $\{A_1, \dots, A_n\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dulu bahwa nilai $|A_I|$ benar-benar tidak bergantung pada pilihan indeks $I$, hanya pada $|I|=k$. Kemudian substitusikan $S_k = \binom{n}{k} a_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Enam himpunan masing-masing berukuran $a_1=30$, setiap irisan $k$ memiliki $a_k = \lfloor 30 / 2^{k-1} \rfloor$ sehingga $a_2=15, a_3=7, a_4=3, a_5=1, a_6=0$. Gabungan $=6(30)-15(15)+20(7)-15(3)+6(1)-0 = 180-225+140-45+6=56$. Latihan: hitung gabungan 5 himpunan simetris dengan $a_1=20, a_2=8, a_3=3, a_4=1, a_5=0$ (jawab: $100-80+30-5=45$).</p>
  <h4>Batas Cakupan</h4><p>Kasus derangemen simetris ($a_k = (n-k)!$) hanya disebut sebagai ilustrasi; analisis lengkapnya milik Buku 10.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan untuk fungsi surjektif pada Bab 12 dan batas atas seragam pada Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan simetri pada data pembagi bilangan seperti $\{2,3,4\}$ padahal $\operatorname{kpk}(2,4)=4 \neq 8$.</p>
  </details>

  <details>
  <summary><h3>E. Pertumbuhan eksponensial jumlah suku dan batas praktis</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi biaya komputasi rumus penuh ketika $n$ membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa jumlah suku $2^n - 1$ membatasi evaluasi langsung dan tahu kapan harus mencari simetri atau metode alternatif.</p>
  <h4>Poin bahasan</h4><p>Tabel nilai $2^n-1$ untuk $n=2,5,10,15,20,30$; alasan praktis perlunya reduksi simetri, Bonferroni, atau rekurensi (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompleksitas jumlah suku $T(n) = \sum_{k=1}^n \binom{n}{k} = 2^n - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir jumlah operasi: untuk $n=10$ terdapat $1.023$ suku; untuk $n=20$ terdapat $1.048.575$ suku; untuk $n=30$ melampaui satu miliar suku. Evaluasi kelayakan sebelum mulai menghitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila soal memiliki 12 sifat berbeda tanpa simetri, enumerasi manual $4.095$ suku tidak realistis; perlu strategi komputer (bitmask, Bab 19) atau pengelompokan sifat (Bab 17). Latihan: hitung banyak suku jika 2 sifat dapat digabung sehingga $n$ turun dari 10 menjadi 8 (jawab: turun dari 1.023 menjadi 255).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kompleksitas algoritma Fast Zeta/Möbius Transform secara penuh (hanya pengantar).</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan logis di balik hadirnya Bab 15 (Bonferroni), Bab 17 (reduksi), dan Bab 19 (bitmask).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan ekspansi manual seluruh suku untuk $n \ge 6$ asimetris tanpa mencari penyederhanaan terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Tiga Metode Pembuktian Formal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pembuktian ketat untuk rumus umum $n$ himpunan lewat induksi, kontribusi elemen binomial, fungsi indikator, dan involusi kombinatorial.</p>

  <details>
  <summary><h3>A. Pembuktian dengan induksi matematika pada n</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan rumus umum dengan menurunkan kasus $n+1$ ke kasus $n$ melalui hukum distributif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi seluruh langkah induksi dari basis $n=1,2$ hingga langkah induktif $n \to n+1$.</p>
  <h4>Poin bahasan</h4><p>Basis $n=1$ dan $n=2$; penulisan $\bigcup_{i=1}^{n+1} A_i = (\bigcup_{i=1}^n A_i) \cup A_{n+1}$; penerapan kasus 2 himpunan dan distributivitas irisan atas gabungan (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Hipotesis induksi $P(n)$ menyatakan rumus berlaku untuk sembarang koleksi $n$ himpunan berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan $B = \bigcup_{i=1}^n A_i$. Maka $|B \cup A_{n+1}| = |B| + |A_{n+1}| - |B \cap A_{n+1}|$. Gunakan $B \cap A_{n+1} = \bigcup_{i=1}^n (A_i \cap A_{n+1})$, terapkan hipotesis induksi pada kedua gabungan berukuran $n$, lalu satukan suku berindeks sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transisi $n=2 \to 3$: $|(A_1\cup A_2)\cup A_3| = (|A_1|+|A_2|-|A_1\cap A_2|) + |A_3| - (|A_1\cap A_3|+|A_2\cap A_3|-|A_1\cap A_2\cap A_3|)$. Latihan: tuliskan ekspansi induksi transisi $n=3 \to 4$ dengan memisah suku yang memuat $A_4$ dan tidak memuat $A_4$.</p>
  <h4>Batas Cakupan</h4><p>Mengandaikan hukum distributif himpunan sudah dikenal dari Logika Matematika Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2A dan 4A secara deduktif serta memperlihatkan sifat rekursif dari gabungan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hipotesis induksi pada koleksi $n+1$ himpunan secara langsung (penalaran melingkar).</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian kontribusi elemen dengan teorema binomial</h3></summary>

  <p><strong>Catatan:</strong> Menghitung tepat berapa kali sebuah elemen $x$ yang berada di tepat $m$ himpunan disumbangkan ke ruas kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan identitas $\sum_{k=1}^m (-1)^{k-1}\binom{m}{k} = 1$ dan mengaitkannya dengan cacah elemen.</p>
  <h4>Poin bahasan</h4><p>Pemisahan kasus $x \notin \bigcup A_i$ ($m=0$) vs $x \in \bigcup A_i$ ($m \ge 1$); hitungan $\binom{m}{k}$ irisan berukuran $k$ yang memuat $x$; ekspansi binomial $(1-1)^m = 0$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$m = |\{i \in [n] : x \in A_i\}|$ menyatakan banyak himpunan yang mengandung elemen $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m \ge 1$, kontribusi $x$ pada $\sum_{k=1}^n (-1)^{k-1} S_k$ adalah $\sum_{k=1}^m (-1)^{k-1}\binom{m}{k}$. Dari $0=(1-1)^m = 1 + \sum_{k=1}^m (-1)^k \binom{m}{k}$, pindahkan jumlah ke ruas kiri untuk mendapatkan nilai $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika elemen $x$ berada tepat di $m=4$ dari 6 himpunan, kontribusinya adalah $\binom{4}{1}-\binom{4}{2}+\binom{4}{3}-\binom{4}{4} = 4-6+4-1 = 1$. Latihan: hitung kontribusi elemen dengan $m=5$ dan konfirmasi nilainya $1$.</p>
  <h4>Batas Cakupan</h4><p>Bukti ini mengasumsikan seluruh $A_i$ berhingga agar pertukaran urutan penjumlahan elemen-subset sah.</p>
  <h4>Keterkaitan</h4><p>Merupakan bukti paling sering dipakai untuk memperluas rumus ke kasus "tepat $r$ sifat" di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $k$ dari $1$ hingga $n$ bukannya membatasi pada $m$, padahal $\binom{m}{k}=0$ untuk $k>m$.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian aljabar lewat fungsi indikator</h3></summary>

  <p><strong>Catatan:</strong> Menggeneralisasi metode Bab 2C ke perkalian $n$ faktor $(1 - \mathbf{1}_{A_i})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk komplemen dan bentuk gabungan sekaligus hanya dalam empat baris manipulasi indikator.</p>
  <h4>Poin bahasan</h4><p>Identitas $\mathbf{1}_{\bigcap A_i^c} = \prod_{i=1}^n (1-\mathbf{1}_{A_i})$; ekspansi produk menggunakan jumlah semua subset $I \subseteq [n]$; penjumlahan terhadap $x \in U$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{1}_{A_I} = \prod_{i\in I} \mathbf{1}_{A_i}$ dengan konvensi produk kosong $\mathbf{1}_{A_\emptyset} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\prod_{i=1}^n (1-\mathbf{1}_{A_i}) = \sum_{I\subseteq [n]} (-1)^{|I|} \mathbf{1}_{A_I}$. Jumlahkan atas seluruh $x \in U$: ruas kiri menghasilkan $|\bigcap A_i^c|$, ruas kanan menghasilkan $\sum_{I\subseteq [n]} (-1)^{|I|} |A_I|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=3$, $(1-a)(1-b)(1-c) = 1 - (a+b+c) + (ab+ac+bc) - abc$. Saat $a=1, b=0, c=1$, ruas kiri $0$, ruas kanan $1-2+1-0=0$. Latihan: buktikan identitas gabungan dengan mengurangkan kedua ruas dari $1$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan semesta berhingga $U$ untuk menjumlahkan indikator; untuk ukuran umum dibahas sekilas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembuktian fungsi bobot umum di Bab 8 dan pembuktian analitis ketidaksamaan Bonferroni di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa mendefinisikan produk kosong $\mathbf{1}_{A_\emptyset}=1$ sehingga suku $|U|$ hilang saat $I=\emptyset$.</p>
  </details>

  <details>
  <summary><h3>D. Pembuktian kombinatorial dengan involusi pembalik tanda</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pasangan subset ganjil-genap yang saling meniadakan untuk setiap elemen dalam gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami argumen bijektif (involusi) yang membatalkan seluruh pasangan $(I, I\triangle\{j\})$.</p>
  <h4>Poin bahasan</h4><p>Definisi indeks terkecil $j(x) = \min\{i : x \in A_i\}$; peta involusi $\tau(I) = I \triangle \{j(x)\}$; pembalikan paritas $(-1)^{|\tau(I)|} = -(-1)^{|I|}$ (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Involusi: pemetaan $\tau$ dengan sifat $\tau(\tau(I))=I$ dan tidak memiliki titik tetap (di sini $\tau(I)\neq I$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fix $x \in \bigcup A_i$ dan ambil indeks terkecil $j = j(x)$. Pasangkan setiap subset $I$ yang mengandung $x$ (di mana $I \neq \emptyset$) dengan $I \triangle \{j\}$. Semua pasangan batal kecuali pasangan $\{\emptyset, \{j\}\}$, menyisakan kontribusi $+1$ dari $\{j\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal $x \in A_2, A_3, A_5$, maka $j(x)=2$. Subset yang memuat $x$ berpasangan: $\{3\}\leftrightarrow\{2,3\}$, $\{5\}\leftrightarrow\{2,5\}$, $\{3,5\}\leftrightarrow\{2,3,5\}$, menyisakan $\{2\}$ tunggal ($+1$). Latihan: buat daftar pasangan untuk $x \in A_1, A_4$ (jawab: $\{4\}\leftrightarrow\{1,4\}$, sisa $\{1\}$).</p>
  <h4>Batas Cakupan</h4><p>Merupakan bukti tingkat menengah-lanjut; pembaca dapat memakainya sebagai pengayaan setelah menguasai Subbab 5B.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan argumen bijektif yang kelak seirama dengan bukti ketidaksamaan Bonferroni di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks sembarang tanpa menetapkan aturan tetap (seperti indeks terkecil) sehingga peta $\tau$ tidak lagi involusi.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan keempat metode pembuktian</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kejelasan, ruang lingkup generalisasi, dan prasyarat masing-masing bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih metode pembuktian paling tepat sesuai jenis masalah yang sedang dikerjakan.</p>
  <h4>Poin bahasan</h4><p>Kelebihan induksi untuk algoritma rekursif; keunggulan binomial untuk variasi tepat $r$; keunggulan indikator untuk fungsi bobot; estetika involusi untuk kombinatorika poset (Aigner, 2007, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria evaluasi bukti: keterbacaan, ketergantungan prasyarat, daya generalisasi ke bobot/peluang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks keputusan: jika soal melibatkan bobot $w(x)$, pilih indikator; jika melibatkan tepat $r$ sifat, pilih binomial; jika melibatkan definisi rekursif, pilih induksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuktikan rumus $\sum_{k=0}^n (-1)^k S_k$ untuk $n$ himpunan berbobot non-negatif paling ringkas menggunakan indikator (3 baris) dibandingkan induksi. Latihan: pilih satu metode untuk membuktikan $\sum_{x \in U} \mathbf{1}_{A\cup B}(x) w(x)$ dan tulis alasannya.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bersifat pedagogis-matematis, bukan pemeringkatan nilai absolut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh isi Bab 5 ke pilihan teknik di Bab 6, 7, 8, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya satu bukti yang benar secara formal sehingga mengabaikan alat bantu lain saat soal berubah bentuk.</p>
  </details>

  <details>
  <summary><h3>F. Uji ketahanan bukti terhadap himpunan kosong dan duplikat</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus ekstrem seperti $A_i = \emptyset$ atau dua himpunan yang identik $A_1 = A_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan bahwa seluruh rumus dan bukti tetap sah ketika koleksi himpunan memuat himpunan kosong atau himpunan ganda.</p>
  <h4>Poin bahasan</h4><p>Perilaku multiset himpunan ($A_1 = A_2$ tetap diindeks berbeda); dampak $A_i = \emptyset$ pada $S_k$; verifikasi kontribusi elemen pada dua indeks identik (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi terindeks $(A_1, \dots, A_n)$ memperbolehkan $A_i = A_j$ untuk $i \neq j$ (bukan sekadar himpunan dari himpunan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $A_1 = A_2$, maka $A_1 \cap A_2 = A_1$, sehingga $|A_1|+|A_2|-|A_1\cap A_2| = |A_1|$. Pada bukti binomial, elemen di $A_1$ memiliki $m=2$ sehingga tetap menghasilkan $+1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A_1=\{1,2\}, A_2=\{1,2\}, A_3=\emptyset$: $S_1=2+2+0=4$, $S_2=2+0+0=2$, $S_3=0$; gabungan $=4-2+0=2$. Latihan: cek kasus $A_1=A_2=A_3=\{7\}$ menggunakan $S_1, S_2, S_3$ (jawab: $3-3+1=1$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koleksi tak berhingga atau himpunan kabur (fuzzy sets).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mencegah kesalahan saat memodelkan dua sifat ekuivalen di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghapus himpunan identik dari perhitungan $S_k$ padahal sudah tercantum dalam indeks $n$ yang dipakai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Bentuk Komplemen dan Pencacahan Tanpa Sifat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membalik orientasi dari menghitung gabungan menjadi menghitung elemen semesta yang bebas dari seluruh sifat terlarang.</p>

  <details>
  <summary><h3>A. Kerangka semesta U dan pendefinisian sifat terlarang</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan syarat soal ke dalam himpunan semesta $U$ dan daftar sifat $P_1, \dots, P_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih semesta $U$ yang mudah dihitung kardinalitasnya serta mendefinisikan sifat pelanggaran $P_i$ secara tegas.</p>
  <h4>Poin bahasan</h4><p>Pemilihan $U$ terukur; definisi $A_i = \{x \in U : x \text{ memiliki sifat } P_i\}$; konversi bahasa "tidak boleh" menjadi komplemen (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$N = |U|$; $N(P_{i_1}\cdots P_{i_k}) = |A_{i_1} \cap \dots \cap A_{i_k}|$; $N(\bar{P}_1 \cdots \bar{P}_n)$ adalah cacah elemen tanpa sifat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur translasi: (1) abaikan sementara semua batasan untuk membentuk $U$; (2) rumuskan tiap batasan yang dilanggar sebagai sifat $P_i$; (3) pastikan elemen sah tepat adalah yang tidak memenuhi satu pun $P_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung bilangan 1–100 yang tidak habis dibagi 2 maupun 5, pilih $U=\{1,\dots,100\}$ ($|U|=100$), $P_1$: habis dibagi 2, $P_2$: habis dibagi 5. Latihan: tentukan $U$ dan $P_i$ untuk kata 4 huruf dari $\{a,b,c\}$ yang memuat minimal satu 'a' dan satu 'b' (jawab: $U=\{a,b,c\}^4$, $P_1$: tanpa 'a', $P_2$: tanpa 'b').</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas definisi sifat deterministik; batas khusus kata sandi diperinci pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan notasi umum Bab 4 menuju aplikasi praktis di Bab 9–14.</p>
  <h4>Kesalahan umum</h4><p>Mendefinisikan $P_i$ sebagai syarat yang diinginkan (positif) padahal irisan syarat negatif justru jauh lebih mudah dihitung.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rumus komplemen N(P̄₁⋯P̄ₙ)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk paling banyak dipakai dalam kombinatorika enumeratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengoperasikan rumus $N(\bar{P}_1\cdots\bar{P}_n) = N - S_1 + S_2 - \cdots + (-1)^n S_n$.</p>
  <h4>Poin bahasan</h4><p>Penerapan hukum De Morgan $\bigcap A_i^c = U \setminus \bigcup A_i$; substitusi rumus gabungan; penulisan seragam dengan $S_0 = |U|$ (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi $S_0 = N = |U|$, sehingga $N(\bar{P}_1\cdots\bar{P}_n) = \sum_{k=0}^n (-1)^k S_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $N(\bar{P}_1\cdots\bar{P}_n) = |U| - |\bigcup_{i=1}^n A_i|$, ganti bagian gabungan dengan $\sum_{k=1}^n (-1)^{k-1} S_k$. Distribusi tanda negatif memberi $|U| + \sum_{k=1}^n (-1)^k S_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lanjutan contoh 1–100 tanpa faktor 2 maupun 5: $S_0=100, S_1=50+20=70, S_2=10$. Hasil $=100-70+10=40$. Latihan: selesaikan latihan kata 4 huruf dari Subbab 6A (jawab: $81 - (16+16) + 1 = 50$).</p>
  <h4>Batas Cakupan</h4><p>Penerapan hukum De Morgan sebagai tautologi logika ditangani di Logika Matematika Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama bagi Bab 9 (keterbagian), Bab 10 (Euler), Bab 11 (batas atas), dan Bab 12 (surjektif).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku $S_0 = |U|$ sehingga menghasilkan bilangan negatif.</p>
  </details>

  <details>
  <summary><h3>C. Konversi pernyataan "minimal satu" dan "tidak semua"</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tiga keluarga kuantifikasi utama dalam soal enumerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan frasa "minimal satu", "tidak satu pun", dan "tidak semua" ke rumus yang tepat tanpa tertukar.</p>
  <h4>Poin bahasan</h4><p>"Minimal satu": $\bigcup A_i$; "tidak satu pun": $U \setminus \bigcup A_i$; "tidak semua": $U \setminus \bigcap A_i$ (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi kuantifikator: minimal satu ($\exists i, x\in A_i$), tidak satu pun ($\forall i, x\notin A_i$), tidak semua ($\exists i, x\notin A_i$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dahulu apakah frasa sasaran merupakan gabungan, komplemen gabungan, atau komplemen irisan; untuk "tidak semua" biasanya cukup $|U| - |\bigcap A_i|$ tanpa inklusi-eksklusi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $U=\{1,\dots,60\}$: habis dibagi 2 atau 3 (minimal satu) = $30+20-10=40$; tidak keduanya = $20$; tidak habis dibagi 6 (tidak semua) = $60-10=50$. Latihan: bedakan cacah string biner panjang 5 yang (a) tanpa '00' vs (b) memuat '00' dan '11' (jawab: (a) 13 string; (b) 8 string, yaitu 00011, 00110, 00111, 01100, 10011, 11000, 11001, 11100).</p>
  <h4>Batas Cakupan</h4><p>Pernyataan "tepat $r$" dibahas terpisah pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mengurangi risiko salah model antara Bab 6B dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan inklusi-eksklusi panjang untuk "tidak semua" padahal cukup satu pengurangan $|U| - |\bigcap A_i|$.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria pemilihan semesta U yang sah dan efisien</h3></summary>

  <p><strong>Catatan:</strong> Memastikan semesta mencakup semua objek valid dan mudah dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup mengecek apakah suatu kandidat semesta $U$ bebas dari elemen duplikat maupun elemen hilang.</p>
  <h4>Poin bahasan</h4><p>Syarat ketertutupan $A_i \subseteq U$; keseragaman representasi objek dalam $U$; contoh semesta terlalu sempit vs terlalu lebar (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Semesta sah: setiap objek yang hendak dihitung muncul tepat satu kali di $U$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji semesta dengan dua pertanyaan: (1) apakah setiap solusi valid termuat di $U$ tepat satu kali? (2) apakah $|U|$ dapat dihitung dengan rumus dasar?</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memilih panitia 4 orang dari 6 pria dan 5 wanita dengan minimal 1 pria dan 1 wanita, $U = \binom{11}{4}=330$ sah. Memilih $U = 11\cdot 10\cdot 9\cdot 8$ salah karena membedakan urutan. Latihan: tentukan $U$ yang sah untuk distribusi 8 koin identik ke 3 kotak dengan batas tiap kotak $\le 4$ (jawab: solusi non-negatif $x_1+x_2+x_3=8$, $|U|=\binom{10}{2}=45$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan semesta pada masalah graf terlabel kompleks.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat mendasar sebelum masuk ke Bab 11 (persamaan linier bulat) dan Bab 12 (surjektif).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $A_i$ dengan aturan berurutan sementara $U$ dihitung tanpa urutan.</p>
  </details>

  <details>
  <summary><h3>E. Membalik sifat untuk memperpendek perhitungan</h3></summary>

  <p><strong>Catatan:</strong> Mengurangi tingkat kompleksitas dengan memilih definisi $P_i$ yang membuat irisan cepat menjadi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kapan sifat negasi menghasilkan lebih banyak irisan kosong sehingga memangkas deret $S_k$.</p>
  <h4>Poin bahasan</h4><p>Pengamatan kondisi batas mustahil ($|A_I|=0$ untuk $|I|\ge k_0$); contoh pada jumlah bulat terbatas dan string terbatas (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks pemotongan alami $k_0$: bilangan bulat terkecil sehingga $S_k = 0$ untuk seluruh $k \ge k_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menghitung seluruh $S_k$, periksa batas kapasitas: misalnya bila tiap sifat menuntut konsumsi minimal $c$, maka untuk $k c > M$ otomatis $S_k = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x_1+x_2+x_3+x_4=10$ dengan batas $x_i \le 4$, pelanggaran menuntut $x_i \ge 5$. Tiga pelanggaran sekaligus menuntut jumlah $\ge 15 > 10$, sehingga $S_3 = S_4 = 0$ seketika. Latihan: cari $k_0$ untuk $x_1+\dots+x_5=20$ dengan batas $x_i \le 6$ (jawab: pelanggaran $\ge 7$, jadi $k_0=3$ karena $3\times 7=21>20$).</p>
  <h4>Batas Cakupan</h4><p>Pemotongan alami bernilai eksak ($S_k=0$), berbeda dengan pemotongan aproksimasi Bonferroni di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan efisiensi komputasi pada Bab 11 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rumus negatif untuk $k \ge k_0$ karena lupa mengecek syarat kelayakan batas bawah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sifat Tepat r dan Minimal r (Formula Saringan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas bentuk komplemen ($r=0$) ke penghitungan elemen yang memenuhi tepat $r$ sifat maupun sekurang-kurangnya $r$ sifat dari $n$ sifat.</p>

  <details>
  <summary><h3>A. Definisi E_r (tepat r sifat) dan L_r (minimal r sifat)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kedua besaran saringan dan hubungan selisih dasar di antara keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan $E_r$ dan $L_r$ dalam bahasa himpunan dan mengaitkannya dengan jumlah elemen semesta.</p>
  <h4>Poin bahasan</h4><p>Partisi semesta $U = \bigsqcup_{r=0}^n E_r$; hubungan $L_r = \sum_{j=r}^n E_j$; pemulihan $E_r = L_r - L_{r+1}$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_r = |\{x \in U : \sum_{i=1}^n \mathbf{1}_{A_i}(x) = r\}|$; $L_r = |\{x \in U : \sum_{i=1}^n \mathbf{1}_{A_i}(x) \ge r\}|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa identitas dasar: $S_k = \sum_{r=k}^n \binom{r}{k} E_r$, sebab setiap elemen dengan $r$ sifat terhitung pada $\binom{r}{k}$ irisan berukuran $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sistem berisi 4 modul dan $(E_0,E_1,E_2,E_3,E_4)=(10,12,8,4,1)$, maka $L_2 = 8+4+1=13$ dan $S_1 = 1(12)+2(8)+3(4)+4(1)=44$. Latihan: hitung $S_2$ dari distribusi yang sama (jawab: $\binom{2}{2}8+\binom{3}{2}4+\binom{4}{2}1 = 26$).</p>
  <h4>Batas Cakupan</h4><p>Identitas yang mengaitkan $S_k$ ke $E_r$ berupa fungsi pembangkit $E(x)$ hanya disebut konseptual; pendalaman fungsi pembangkit di Rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Subbab 3D ($n=3$) ke $n$ sebarang dan menjadi fondasi Subbab 7B–7D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $S_r$ dengan $L_r$, padahal $S_r$ menghitung elemen dengan $m>r$ sifat berulang kali sebanyak $\binom{m}{r}$.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rumus eksak E_r dengan koefisien binomial</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan rumus saringan umum $E_r = \sum_{k=r}^n (-1)^{k-r} \binom{k}{r} S_k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan koefisien $(-1)^{k-r}\binom{k}{r}$ melalui metode kontribusi elemen.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan tiga kasus ($m &lt; r$, $m = r$, $m > r$); identitas $\binom{k}{r}\binom{m}{k} = \binom{m}{r}\binom{m-r}{k-r}$; penghapusan suku via $(1-1)^{m-r}=0$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_r = \sum_{k=r}^n (-1)^{k-r} \binom{k}{r} S_k$ untuk $0 \le r \le n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil elemen $x$ yang memiliki tepat $m$ sifat. Jika $m&lt;r$, kontribusinya $0$. Jika $m \ge r$, kontribusinya $\sum_{k=r}^m (-1)^{k-r} \binom{k}{r}\binom{m}{k} = \binom{m}{r} \sum_{j=0}^{m-r} (-1)^j \binom{m-r}{j}$, yang bernilai $1$ bila $m=r$ dan $0$ bila $m>r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=4, r=1$: $E_1 = S_1 - 2S_2 + 3S_3 - 4S_4$. Jika $S_1=44, S_2=26, S_3=8, S_4=1$ (dari Subbab 7A), maka $E_1 = 44 - 52 + 24 - 4 = 12$, tepat cocok. Latihan: tuliskan rumus $E_2$ untuk $n=5$ (jawab: $S_2 - 3S_3 + 6S_4 - 10S_5$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi inversi matriks umum; perspektif poset disajikan singkat di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknik kontribusi elemen Bab 5B secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Menukar $\binom{k}{r}$ menjadi $\binom{n}{r}$ sehingga mengabaikan pertumbuhan indeks $k$.</p>
  </details>

  <details>
  <summary><h3>C. Pemulihan kasus batas r = 0 dan r = n</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi bahwa formula $E_r$ menyatu dengan hasil komplemen dan irisan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek kebenaran rumus $E_r$ secara cepat melalui substitusi nilai batas $r=0$ dan $r=n$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $r=0$ memberi $\binom{k}{0}=1$ dan memulihkan $E_0 = \sum_{k=0}^n (-1)^k S_k$; substitusi $r=n$ menyisakan hanya suku $k=n$ yakni $S_n$ (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_0 = N(\bar{P}_1 \cdots \bar{P}_n)$; $E_n = S_n = |A_1 \cap \dots \cap A_n|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua cek batas cepat tiap kali menurunkan rumus saringan baru: (1) pastikan $E_0$ sama dengan Bab 6B; (2) pastikan $E_n = S_n$ tanpa suku ekstra.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $n=4$ dengan data Subbab 7A ($S_0=35, S_1=44, S_2=26, S_3=8, S_4=1$): $E_0 = 35-44+26-8+1 = 10$ dan $E_4 = S_4 = 1$. Latihan: verifikasi $E_3$ dari data tersebut (jawab: $S_3 - 4S_4 = 8-4=4$).</p>
  <h4>Batas Cakupan</h4><p>Cek batas bersifat verifikasi perlu, bukan pengganti pembuktian lengkap.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 6B dan Bab 7B menjadi satu kerangka konsisten.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konvensi $\binom{k}{0}=1$ dan $S_0=|U|$ saat menguji $r=0$.</p>
  </details>

  <details>
  <summary><h3>D. Rumus eksak L_r (minimal r sifat)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus langsung untuk elemen yang memenuhi sedikitnya $r$ sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung $L_r$ langsung dari $S_k$ tanpa perlu menghitung $E_r, E_{r+1}, \dots, E_n$ satu per satu.</p>
  <h4>Poin bahasan</h4><p>Formula $L_r = \sum_{k=r}^n (-1)^{k-r} \binom{k-1}{r-1} S_k$ untuk $r \ge 1$; verifikasi via $L_r - L_{r+1} = E_r$ menggunakan identitas Pascal (Comtet, 1974, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>$\binom{k-1}{r-1}$ koefisien saringan batas bawah untuk $1 \le r \le k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek konsistensi Pascal: untuk $k \ge r+1$, koefisien $S_k$ pada $L_r - L_{r+1}$ adalah $(-1)^{k-r}[\binom{k-1}{r-1} + \binom{k-1}{r}] = (-1)^{k-r}\binom{k}{r}$, persis sama dengan $E_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=4, r=2$: $L_2 = S_2 - \binom{2}{1}S_3 + \binom{3}{1}S_4 = S_2 - 2S_3 + 3S_4$. Menggunakan data Subbab 7A: $L_2 = 26 - 16 + 3 = 13$. Latihan: hitung $L_3$ untuk data yang sama (jawab: $S_3 - 3S_4 = 8-3=5$).</p>
  <h4>Batas Cakupan</h4><p>Untuk $r=0$, rumus $\binom{k-1}{-1}$ tidak terpakai; langsung gunakan $L_0 = |U|$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 7B sehingga seluruh keluarga pertanyaan kuantifikasi terjawab.</p>
  <h4>Kesalahan umum</h4><p>Memakai $L_1 = S_1 - S_2 + \dots$ dengan benar, tetapi keliru memperumum ke $L_2 = S_2 - S_3 + S_4$ tanpa koefisien $\binom{k-1}{1}$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pemodelan tepat r pada sistem 4 dan 5 sifat</h3></summary>

  <p><strong>Catatan:</strong> Melatih penerapan formula $E_r$ dan $L_r$ pada skenario berhingga simetris dan asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menyelesaikan persoalan "tepat $r$" dari informasi irisan dan memvalidasi total $\sum E_r = |U|$.</p>
  <h4>Poin bahasan</h4><p>Rekonstruksi tabel lengkap $E_0, \dots, E_n$; validasi silang dengan $S_k$ dan $|U|$; interpretasi praktis hasil (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi sifat $\mathbf{E} = (E_0, E_1, \dots, E_n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun nilai $S_0, \dots, S_n$, hitung masing-masing $E_r$, lalu periksa dua identitas cek: $\sum E_r = S_0$ dan $\sum r E_r = S_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima himpunan simetris dengan $S_0=120$ dan $a_k = (5-k)!$: $S_1=120, S_2=60, S_3=20, S_4=5, S_5=1$. Maka $E_0=44, E_1=45, E_2=20, E_3=10, E_4=0, E_5=1$. Cek: total $120$, $\sum r E_r = 45+40+30+0+5=120$. Latihan: hitung $L_2$ untuk distribusi tersebut (jawab: $31$).</p>
  <h4>Batas Cakupan</h4><p>Interpretasi khusus derangemen ($E_0$ pada permutasi) diteruskan ke Buku 10; di sini hanya fokus pada mekanisme formula $E_r$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menyiapkan intuisi distribusi sifat untuk Bab 15 (Bonferroni).</p>
  <h4>Kesalahan umum</h4><p>Menghentikan perhitungan pada $E_r$ tanpa memverifikasi identitas $\sum E_r = S_0$ dan $\sum r E_r = S_1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pembobotan Elemen dan Fungsi Bobot Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan bahwa prinsip inklusi-eksklusi berlaku bukan hanya untuk cacah (bobot $1$), tetapi untuk sembarang fungsi bobot aditif pada semesta berhingga.</p>

  <details>
  <summary><h3>A. Generalisasi dari kardinalitas ke fungsi bobot w(x)</h3></summary>

  <p><strong>Catatan:</strong> Mengganti cacah $1$ tiap elemen dengan bobot bilangan real $w(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan dan memakai bentuk berbobot dari prinsip inklusi-eksklusi pada semesta berhingga.</p>
  <h4>Poin bahasan</h4><p>Definisi $W(A) = \sum_{x\in A} w(x)$; pembuktian langsung dengan mengalikan fungsi indikator oleh $w(x)$; keberlakuan bagi bobot positif maupun bertanda (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$w: U \to \mathbb{R}$ fungsi bobot; $W(A) = \sum_{x\in A} w(x)$; $W_k = \sum_{|I|=k} W(A_I)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\mathbf{1}_{\bigcap A_i^c}(x) = \sum_{I\subseteq [n]} (-1)^{|I|} \mathbf{1}_{A_I}(x)$, kalikan kedua ruas dengan $w(x)$ lalu jumlahkan ke seluruh $x \in U$: diperoleh $W(\bigcap A_i^c) = \sum_{k=0}^n (-1)^k W_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga kategori tag pada 4 item bernilai bobot $10, 20, 30, 40$. Jika $A=\{1,2\}, B=\{2,3\}$, maka $W(A)=30, W(B)=50, W(A\cap B)=20$, sehingga $W(A\cup B)=30+50-20=60$. Latihan: hitung total bobot pada $U\setminus (A\cup B)$ (jawab: $40$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas semesta berhingga; perumuman ke ukuran sigma-aditif atau integral Lebesgue berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan bukti indikator Bab 5C secara langsung dan membuka pemodelan nilai di Subbab 8B–8D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa rumus berbobot gagal jika sebagian elemen memiliki bobot negatif, padahal identitas aljabar tetap sah.</p>
  </details>

  <details>
  <summary><h3>B. Penjumlahan fungsi aditif dan nilai agregasi bertumpuk</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan versi berbobot untuk menjumlahkan anggaran, beban, atau skor dari kelompok yang beririsan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung total nilai unik tanpa menghitung ganda elemen yang terdaftar di beberapa proyek atau kategori.</p>
  <h4>Poin bahasan</h4><p>Total biaya personel lintas tim; total luas daerah gabungan poligon berhingga; deteksi selisih antara penjumlahan anggaran naif dan anggaran bersih (Aigner, 2007, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai total bersih $W(\bigcup A_i)$; kelebihan pencatatan $\sum W(A_i) - W(\bigcup A_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung bobot masing-masing kelompok $W(A_i)$, lalu bobot irisan dua $W(A_i\cap A_j)$, dan seterusnya. Pastikan bobot elemen bernilai tetap lintas himpunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga hibah memakai server bersama: biaya per server konstan. $W(A)=50, W(B)=40, W(C)=35$ juta; irisan dua $15, 10, 12$ juta; irisan tiga $5$ juta. Total biaya bersih $=125-37+5=93$ juta. Latihan: tentukan besar biaya ganda jika dijumlahkan naif (jawab: $32$ juta).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup akuntansi alokasi proporsional (nilai Shapley atau pembagian biaya kooperatif).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Subbab 8A dalam konteks agregasi deterministik sebelum melangkah ke bobot polinomial.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $W(A\cap B)$ menggunakan rata-rata bobot alih-alih menjumlahkan bobot aktual elemen di irisan.</p>
  </details>

  <details>
  <summary><h3>C. Bobot variabel penanda dan polinomial pencacahan</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan bobot $w(x) = q^{f(x)}$ untuk melacak sekaligus ukuran dan satu parameter tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan inklusi-eksklusi pada polinomial formal untuk menyaring kombinasi berdasarkan bobot jumlah atau derajat.</p>
  <h4>Poin bahasan</h4><p>Bobot formal $w(x) = t^{|x|}$; koefisien $[t^d]$ sebagai cacah objek berukuran $d$; pemisahan koefisien sesudah inklusi-eksklusi (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$[t^d] P(t)$ menyatakan koefisien suku $t^d$ pada polinomial $P(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun $W(A_I) = \sum_{x\in A_I} t^{f(x)}$, terapkan $\sum (-1)^{|I|} W(A_I)$, lalu baca koefisien $t^d$ yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memilih subset dari $\{1,2,3\}$ dengan bobot $w(S)=t^{|S|}$: jumlah semua subset $(1+t)^3$. Jika $P_1$: memuat 1, maka $W(A_1)=t(1+t)^2$, sehingga tanpa 1 bernilai $(1+t)^3 - t(1+t)^2 = (1+t)^2$. Latihan: perluas untuk dua syarat "memuat 1" dan "memuat 2" (jawab: $1+t$).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan fungsi pembangkit penuh (deret pangkat tak hingga dan teorema inversi) diserahkan ke Rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa inklusi-eksklusi bekerja mulus pada gelanggang polinomial $\mathbb{R}[t]$, memperluas Subbab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat bahwa variabel $t$ berlaku seragam lintas himpunan saat melakukan substitusi.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan dengan rata-rata berbobot dan batas ukuran berhingga</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan versi berbobot dengan proporsi terukur $W(A)/W(U)$ tanpa memasuki ruang peluang aksiomatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menormalisasi bobot non-negatif menjadi proporsi dan melihat pelestarian pola tanda bergantian.</p>
  <h4>Poin bahasan</h4><p>Normalisasi $\rho(A) = W(A)/W(U)$ untuk $W(U) > 0$; kesamaan struktur $\rho(\bigcup A_i) = \sum (-1)^{k-1} \rho(A_I)$; batas nilai $[0,1]$ (Comtet, 1974, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho(A) = W(A) / W(U)$ untuk fungsi bobot non-negatif dengan $W(U) > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi setiap suku rumus berbobot dengan konstanta positif $W(U)$; ketidaksamaan non-negatif tetap terjaga sehingga $\rho(A\cup B) \le \rho(A)+\rho(B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika total bobot semesta $W(U)=200$, $W(A)=80$, $W(B)=60$, $W(A\cap B)=20$, maka $\rho(A)=0{,}4$, $\rho(B)=0{,}3$, $\rho(A\cap B)=0{,}1$, dan $\rho(A\cup B)=0{,}6$. Latihan: hitung proporsi elemen di luar $A\cup B$ (jawab: $0{,}4$).</p>
  <h4>Batas Cakupan</h4><p>Ruang peluang $(\Omega, \mathcal{F}, \mathbb{P})$ dan kejadian acak secara penuh adalah wilayah Cabang Probabilitas Buku 03.</p>
  <h4>Keterkaitan</h4><p>Memberikan batas bersih antara buku diskrit ini dan buku Probabilitas Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Melakukan normalisasi dengan membagi tiap suku oleh $W(A_i)$ berbeda alih-alih $W(U)$ yang seragam.</p>
  </details>

  <details>
  <summary><h3>E. Sifat multiplikatif pada bobot produk ruang kartesian</h3></summary>

  <p><strong>Catatan:</strong> Menyederhanakan $W(A_I)$ ketika semesta berupa hasil kali kartesian dan sifat bebas antar koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan bobot irisan menjadi hasil kali bobot koordinat untuk menghindari ekspansi besar.</p>
  <h4>Poin bahasan</h4><p>Ruang $U = U_1 \times \dots \times U_n$ dengan bobot produk $w(x_1,\dots,x_n) = \prod w_i(x_i)$; faktorisabilitas irisan (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$W(U_1 \times \dots \times U_n) = \prod_{i=1}^n W_i(U_i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $A_i$ hanya membatasi koordinat ke-$i$, maka $\bigcap_{i=1}^n A_i^c = \prod (U_i \setminus B_i)$ dapat langsung difaktorkan menjadi $\prod (W_i(U_i) - W_i(B_i))$ tanpa mengurai $2^n$ suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $U = \{1,2\} \times \{1,2,3\}$ dengan bobot nilai $x_1 x_2$: total bobot $(1+2)(1+2+3)=18$. Tanpa $x_1=2$ dan tanpa $x_2=3$: $(1)(1+2)=3$. Latihan: periksa hasil $3$ dengan inklusi-eksklusi 4 suku ($18 - 12 - 9 + 6 = 3$).</p>
  <h4>Batas Cakupan</h4><p>Faktorisasi hanya berlaku bila sifat antar koordinat terpisah (tidak saling terikat syarat).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 8A dengan strategi penyederhanaan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memfaktorkan bobot ketika sifat $P_i$ dan $P_j$ sebenarnya saling bergantung pada koordinat yang sama.</p>
  </details>

  <details>
  <summary><h3>F. Uji validitas bobot tak negatif pada distribusi sifat E_r</h3></summary>

  <p><strong>Catatan:</strong> Memastikan versi berbobot tetap berlaku untuk menghitung total bobot elemen dengan tepat $r$ sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $W(E_r)$ menggunakan rumus saringan berbobot dan memeriksa jumlah $\sum W(E_r) = W(U)$.</p>
  <h4>Poin bahasan</h4><p>Rumus $W(E_r) = \sum_{k=r}^n (-1)^{k-r} \binom{k}{r} W_k$; cek batas bobot non-negatif (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$W(E_r) = \sum_{x \in E_r} w(x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti setiap $S_k$ pada rumus Bab 7B dengan $W_k = \sum_{|I|=k} W(A_I)$. Verifikasi hasil dengan $\sum_{r=0}^n W(E_r) = W_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan bobot $w = (1,2,3,4)$ pada elemen $1,2,3,4$ dan sifat $A_1=\{1,2\}, A_2=\{2,3\}$: $W_0=10, W_1=3+5=8, W_2=2$. Maka $W(E_0)=10-8+2=4$, $W(E_1)=8-4=4$, $W(E_2)=2$. Cek: $4+4+2=10$. Latihan: hitung $W(L_1)$ (jawab: $6$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bobot kompleks atau ukuran bertanda tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan merampungkan landasan teoretis sebelum memasuki blok aplikasi inti Bab 9–14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan bobot $W(A_i)$ dengan mengabaikan bobot elemen irisan saat menyusun $W(E_1)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Aplikasi pada Keterbagian Bilangan Bulat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan teori inklusi-eksklusi ke persoalan pencacahan kelipatan dan bilangan yang bebas pembagi tertentu dalam selang bilangan bulat positif.</p>

  <details>
  <summary><h3>A. Mencacah kelipatan tunggal dan irisan dengan KPK</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan himpunan bilangan bulat dalam $[1, N]$ yang habis dibagi $d_1, \dots, d_k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran irisan $|A_{i_1} \cap \dots \cap A_{i_k}|$ secara eksak memakai kelipatan persekutuan terkecil.</p>
  <h4>Poin bahasan</h4><p>Rumus dasar $|\{x\in[1,N] : d \mid x\}| = \lfloor N/d \rfloor$; sifat $d_1\mid x \land d_2\mid x \iff \operatorname{kpk}(d_1,d_2)\mid x$ (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lfloor u \rfloor$ fungsi lantai (bilangan bulat terbesar $\le u$); $\operatorname{kpk}(a,b)$ kelipatan persekutuan terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap subset pembagi $D = \{d_{i_1}, \dots, d_{i_k}\}$, hitung dulu $L_D = \operatorname{kpk}(D)$, lalu substitusikan $|A_D| = \lfloor N / L_D \rfloor$. Jika $L_D > N$, maka $|A_D| = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Di $[1, 120]$, banyak kelipatan 4 dan 6 adalah $\lfloor 120 / \operatorname{kpk}(4,6) \rfloor = \lfloor 120 / 12 \rfloor = 10$ (bukan $\lfloor 120/24 \rfloor = 5$). Latihan: hitung banyak bilangan di $[1, 200]$ yang habis dibagi 6, 8, dan 12 sekaligus (jawab: $\operatorname{kpk}=24$, hasil $8$).</p>
  <h4>Batas Cakupan</h4><p>Selang selalu dimulai dari $1$ hingga $N$; penyesuaian selang sembarang $[a, b]$ dibahas di Subbab 9D.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar komputasi utama bagi Bab 9B–9E dan pembuktian fungsi Euler di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan pembagi secara langsung ($d_1 d_2$) tanpa memeriksa apakah $\operatorname{fpb}(d_1, d_2) = 1$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung bilangan habis dibagi minimal satu pembagi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan bentuk gabungan untuk dua, tiga, atau lebih pembagi bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun nilai $S_k$ lengkap dan menghitung banyak bilangan dalam $[1, N]$ yang habis dibagi sedikitnya satu pembagi.</p>
  <h4>Poin bahasan</h4><p>Penyusunan daftar KPK semua subset; eliminasi otomatis subset yang KPK-nya melebihi $N$; penggabungan tanda bergantian (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$D = \{d_1, \dots, d_n\}$ daftar pembagi positif berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan tidak ada pembagi $d_j$ yang merupakan kelipatan $d_i$ (hapus jika ada, karena himpunan kelipatannya sudah termuat di $A_i$); (2) hitung $S_k = \sum_{|I|=k} \lfloor N / \operatorname{kpk}(d_I) \rfloor$; (3) evaluasi $\sum (-1)^{k-1} S_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Di $[1, 100]$, pembagi $\{2, 3, 5\}$: $S_1 = 50+33+20=103$; $S_2 = \lfloor 100/6\rfloor + \lfloor 100/10\rfloor + \lfloor 100/15\rfloor = 16+10+6=32$; $S_3 = \lfloor 100/30\rfloor = 3$. Hasil $= 103-32+3 = 74$. Latihan: ulangi di $[1, 100]$ untuk $\{3, 4, 5\}$ (jawab: $33+25+20 - (8+6+5) + 1 = 60$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi jumlah pembagi $\sigma(n)$ atau saringan prima asimtotik (Teorema Bilangan Prima).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4A dan Subbab 9A secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghapus pembagi redundan (seperti menyimpan $4$ bersama $2$), sehingga memperpanjang hitungan secara tidak perlu.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung bilangan tidak habis dibagi daftar pembagi</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan bentuk komplemen untuk mencari cacah bilangan bebas pembagi dalam $[1, N]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara akurat bilangan yang tidak memiliki satu pun pembagi dalam daftar $D$.</p>
  <h4>Poin bahasan</h4><p>Penerapan $N - |\bigcup A_i|$; penyederhanaan bila semua $d_i$ saling prima dan membagi habis $N$ (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{N}(D) = N + \sum_{k=1}^n (-1)^k \sum_{|I|=k} \lfloor N / \operatorname{kpk}(d_I) \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gabungan sesuai Subbab 9B lalu kurangkan dari $N$. Jika seluruh $d_i$ saling prima dan hasil kalinya membagi $N$, faktorisasi produk $N \prod (1 - 1/d_i)$ menjadi berlaku eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh $[1, 100]$ dengan $\{2,3,5\}$, yang tidak habis dibagi ketiga bilangan itu ada $100 - 74 = 26$. Latihan: hitung bilangan di $[1, 120]$ yang tidak habis dibagi 2, 3, maupun 5 (jawab: $120(1/2)(2/3)(4/5) = 32$).</p>
  <h4>Batas Cakupan</h4><p>Keumuman formula produk untuk faktorisasi prima sembarang bilangan $n$ dikhususkan di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung dari Bab 6B menuju penurunan fungsi totien Euler di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pendekatan produk $N\prod(1-1/d_i)$ secara membabi buta saat $\operatorname{kpk}(D) \nmid N$.</p>
  </details>

  <details>
  <summary><h3>D. Penyesuaian untuk selang umum [a, b] dan pembatasan digit</h3></summary>

  <p><strong>Catatan:</strong> Memperluas pencacahan kelipatan dari $[1, N]$ ke interval arbitrer $[a, b]$ dengan $1 \le a \le b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung banyak kelipatan $d$ pada $[a, b]$ melalui selisih $\lfloor b/d \rfloor - \lfloor (a-1)/d \rfloor$.</p>
  <h4>Poin bahasan</h4><p>Rumus selisih interval; jebakan batas bawah inklusif ($a-1$, bukan $a$); pengecekan kasus bilangan 3-digit $[100, 999]$ (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak kelipatan $d$ di $[a, b]$ adalah $c_d(a,b) = \lfloor b/d \rfloor - \lfloor (a-1)/d \rfloor$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan soal terpisah pada $[1, b]$ dan $[1, a-1]$, atau substitusi langsung $c_d(a,b)$ ke dalam tiap suku $S_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak bilangan 3-digit $[100, 999]$ yang habis dibagi 5 atau 7: $c_5 = 199-19=180$, $c_7 = 142-14=128$, $c_{35} = 28-2=26$. Gabungan $=180+128-26=282$. Latihan: hitung bilangan di $[50, 150]$ yang habis dibagi 4 atau 6 (jawab: $c_4=25, c_6=17, c_{12}=8$, hasil $34$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas bilangan bulat positif; selang yang mencakup $0$ atau negatif perlu kehati-hatian karena $d \mid 0$.</p>
  <h4>Keterkaitan</h4><p>Memperluas akurasi terapan Subbab 9B–9C ke soal pembatasan rentang digit.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $\lfloor a/d \rfloor$ bukannya $\lfloor (a-1)/d \rfloor$ sehingga kehilangan bilangan $a$ saat $d \mid a$.</p>
  </details>

  <details>
  <summary><h3>E. Pencacahan bilangan dengan tepat r pembagi dari daftar</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan teknik KPK dengan formula saringan $E_r$ dari Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca sanggup menghitung banyak bilangan dalam $[1, N]$ yang habis dibagi tepat 1 atau tepat 2 bilangan dari daftar pembagi.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $S_k$ dengan KPK; substitusi ke $E_r$; pengecekan jumlah $\sum E_r = N$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_r(N; D)$ banyak bilangan di $[1, N]$ yang habis dibagi tepat $r$ elemen dari $D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $S_0=N, S_1, S_2, \dots, S_n$ menggunakan KPK lalu masukkan ke $E_r = \sum_{k=r}^n (-1)^{k-r} \binom{k}{r} S_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $[1, 100]$ dengan $D=\{2,3,5\}$ ($S_0=100, S_1=103, S_2=32, S_3=3$): tepat satu pembagi $E_1 = 103 - 2(32) + 3(3) = 48$; tepat dua $E_2 = 32 - 3(3) = 23$; tepat tiga $E_3 = 3$. Cek: $26+48+23+3=100$. Latihan: hitung yang habis dibagi tepat 1 dari $\{2,3\}$ di $[1,60]$ (jawab: $30$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi jumlah faktor prima berbeda $\omega(n)$ dalam konteks teori bilangan analitik.</p>
  <h4>Keterkaitan</h4><p>Mempertemukan Bab 7 dan Bab 9 untuk memperkaya ragam persoalan keterbagian.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan seperti $12$ habis dibagi tepat satu elemen $\{2,3,4\}$ hanya karena ia kelipatan $12$, padahal ia habis dibagi ketiga-tiganya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Fungsi Totien Euler via Inklusi-Eksklusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan satu hasil klasik terpenting dari aplikasi inklusi-eksklusi pada teori bilangan: penurunan eksak fungsi totien Euler $\varphi(n)$.</p>

  <details>
  <summary><h3>A. Definisi fungsi totien Euler dan syarat saling prima</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan $\varphi(n)$ sebagai masalah pencacahan komplemen terhadap pembagi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan $\varphi(n)$ sebagai banyaknya bilangan di $[1, n]$ yang tidak habis dibagi satu pun faktor prima dari $n$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\varphi(n) = |\{k \in [1,n] : \operatorname{fpb}(k,n) = 1\}|$; ekuivalensi dengan tidak adanya faktor prima persekutuan (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>$p_1, \dots, p_r$ faktor prima berbeda dari $n$; $A_i = \{k \in [1,n] : p_i \mid k\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan $n = p_1^{a_1} \cdots p_r^{a_r}$. Karena $\operatorname{fpb}(k,n) > 1 \iff \exists i, p_i \mid k$, maka $\varphi(n) = n - |\bigcup_{i=1}^r A_i|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=12 = 2^2 \cdot 3$, faktor prima berbedanya $p_1=2, p_2=3$. Himpunan saling prima adalah $\{1, 5, 7, 11\}$ sehingga $\varphi(12)=4$. Latihan: daftarkan semua bilangan di $[1, 18]$ yang relatif prima terhadap 18 (jawab: 6 bilangan).</p>
  <h4>Batas Cakupan</h4><p>Teorema Euler $a^{\varphi(n)} \equiv 1 \pmod n$ dan kriptografi RSA berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9C secara khusus ke daftar pembagi prima dari $n$.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan eksponen pangkat prima ($2^2$) sebagai sifat terpisah bersama $2$, padahal keduanya identik secara keterbagian.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rumus produk Euler via inklusi-eksklusi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan rumus $\varphi(n) = n \prod_{i=1}^r (1 - 1/p_i)$ tanpa bergantung pada teorema sisa Cina.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk produk Euler dari bentuk penjumlahan inklusi-eksklusi melalui pemfaktoran aljabar.</p>
  <h4>Poin bahasan</h4><p>Sifat divisibilitas eksak $\lfloor n / (p_{i_1}\cdots p_{i_k}) \rfloor = n / (p_{i_1}\cdots p_{i_k})$; hilangnya tanda lantai; pemfaktoran produk $\prod (1 - 1/p_i)$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$n = \prod_{i=1}^r p_i^{a_i}$ dengan $p_i$ prima berbeda dan $a_i \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena seluruh $p_i$ prima berbeda dan membagi $n$, hasil kali $p_{i_1}\cdots p_{i_k}$ selalu membagi $n$ secara eksak. Substitusi ke komplemen: $\varphi(n) = n - \sum n/p_i + \sum n/(p_ip_j) - \dots = n \prod_{i=1}^r (1 - 1/p_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=30=2\cdot 3\cdot 5$: $30 - (15+10+6) + (5+3+2) - 1 = 8$, sama dengan $30(1-1/2)(1-1/3)(1-1/5)=8$. Latihan: buktikan kesamaan kedua bentuk untuk $n=42=2\cdot 3\cdot 7$ (jawab: $12$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian sifat multiplikatif umum menggunakan Teorema Sisa Cina (diserahkan ke Teori Bilangan).</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil Bab 6B dan Bab 9C untuk membuktikan salah satu rumus produk terpenting matematika diskrit.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda lantai hilang untuk sebarang selang $[1, M]$ padahal hilangnya lantai mutlak membutuhkan $n$ habis dibagi seluruh prima terkait.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan bertahap untuk bilangan komposit bercabang</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan efisien $\varphi(n)$ dalam bentuk pecahan tereduksi untuk bilangan menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\varphi(n)$ dengan cepat tanpa melakukan ekspansi $2^r$ suku.</p>
  <h4>Poin bahasan</h4><p>Strategi pembatalan faktor prima langsung dengan $n$; contoh $n=60, 120, 210, 360$; pengecekan bilangan bulat di setiap langkah (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk ekuivalen: $\varphi(n) = \prod_{i=1}^r p_i^{a_i-1}(p_i-1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan $n$ dulu. Bagi $n$ dengan tiap faktor prima $p_i$ dan kalikan dengan $(p_i - 1)$ secara berurutan agar angka perantara tetap kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=210 = 2\cdot 3\cdot 5\cdot 7$: $\varphi(210) = 210 \cdot \frac{1}{2} \cdot \frac{2}{3} \cdot \frac{4}{5} \cdot \frac{6}{7} = 48$. Untuk $n=360=2^3\cdot 3^2\cdot 5$: $360 \cdot \frac{1}{2}\cdot\frac{2}{3}\cdot\frac{4}{5}=96$. Latihan: hitung $\varphi(420)$ dan $\varphi(1000)$ (jawab: $96$ dan $400$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma faktorisasi bilangan bulat besar seperti Pollard's rho.</p>
  <h4>Keterkaitan</h4><p>Mengubah rumus pembuktian Subbab 10B menjadi keterampilan hitung yang siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh pembilang dan penyebut sebelum penyederhanaan sehingga rawan galat aritmetika.</p>
  </details>

  <details>
  <summary><h3>D. Kasus batas: n = 1, bilangan prima, dan pangkat prima</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perilaku fungsi $\varphi(n)$ pada struktur bilangan paling sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan rumus Euler secara akurat untuk $n=1$, $n=p$, dan $n=p^a$.</p>
  <h4>Poin bahasan</h4><p>Konvensi produk kosong $\varphi(1)=1$; nilai $\varphi(p)=p-1$; nilai $\varphi(p^a)=p^a - p^{a-1} = p^{a-1}(p-1)$ (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi produk kosong: $\prod_{i \in \emptyset} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $n=p^a$, hanya ada satu faktor prima ($r=1$), sehingga inklusi-eksklusi hanya memiliki satu koreksi: $|U|-|A_1| = p^a - p^{a-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=27=3^3$: $\varphi(27)=27-9=18$. Untuk $n=16=2^4$: $\varphi(16)=16-8=8$. Untuk $n=13$ prima: $\varphi(13)=12$. Latihan: hitung $\varphi(125)$ dan $\varphi(32)$ (jawab: $100$ dan $16$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pertanyaan terbuka seperti konjektur totien Carmichael.</p>
  <h4>Keterkaitan</h4><p>Memastikan siswa tidak tersandung kasus $r=0$ dan $r=1$ sebelum masuk ke verifikasi inversi.</p>
  <h4>Kesalahan umum</h4><p>Menjawab $\varphi(1)=0$ karena mengira tidak ada bilangan yang relatif prima dengan $1$, padahal $\operatorname{fpb}(1,1)=1$.</p>
  </details>

  <details>
  <summary><h3>E. Sifat jumlah $\sum_{d \mid n} \varphi(d) = n$ sebagai cek silang</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan nilai $\varphi(d)$ atas seluruh pembagi $n$ sebagai alat verifikasi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketepatan perhitungan $\varphi$ pada semua pembagi bilangan kecil menggunakan identitas Gauss.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan bilangan $1 \le k \le n$ menurut nilai $g = \operatorname{fpb}(k,n)$; bijeksi dengan bilangan relatif prima terhadap $n/g$; verifikasi angka (Stanley, 2012, Bab 3.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan pembagi $\sum_{d \mid n} \varphi(d) = n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis daftar semua pembagi positif $d$ dari $n$, hitung $\varphi(d)$ untuk masing-masing, lalu jumlahkan; hasilnya wajib tepat sama dengan $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=12$, pembaginya $1,2,3,4,6,12$. Nilai $\varphi$: $1+1+2+2+2+4 = 12$. Latihan: lakukan verifikasi Gauss untuk $n=20$ (jawab: $\varphi(1)+\varphi(2)+\varphi(4)+\varphi(5)+\varphi(10)+\varphi(20) = 1+1+2+4+4+8 = 20$).</p>
  <h4>Batas Cakupan</h4><p>Penerapan inversi Möbius penuh pada identitas ini ditangani sebagai pengantar di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sekaligus menanamkan benih menuju inversi Möbius di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan atau melewatkan $d=1$ dan $d=n$ dalam penjumlahan atas seluruh pembagi positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Penyelesaian Persamaan Linear Bulat Terbatas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan teknik stars-and-bars dengan inklusi-eksklusi untuk menghitung solusi bilangan bulat pada persamaan penjumlahan yang memiliki batas atas per variabel.</p>

  <details>
  <summary><h3>A. Fondasi stars-and-bars untuk batas bawah non-negatif</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan jumlah solusi dasar sebelum menambahkan batas atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung solusi bulat non-negatif dari $x_1+\dots+x_m=C$ dan menggeser batas bawah $x_i \ge \ell_i$.</p>
  <h4>Poin bahasan</h4><p>Rumus kombinasi dengan pengulangan $\binom{C+m-1}{m-1}$; substitusi $y_i = x_i - \ell_i$ untuk batas bawah positif atau heterogen (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>$C$ total penjumlahan, $m$ banyak variabel, $\ell_i$ batas bawah variabel $x_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah dulu $x_i \ge \ell_i$ menjadi $y_i = x_i - \ell_i \ge 0$. Total baru $C' = C - \sum \ell_i$. Jika $C' &lt; 0$, banyak solusi adalah $0$; jika $C' \ge 0$, hasilnya $\binom{C'+m-1}{m-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari solusi bulat $x_1+x_2+x_3=12$ dengan $x_1 \ge 2, x_2 \ge 1, x_3 \ge 0$. Geser sehingga $y_1+y_2+y_3=9$; banyak solusi $\binom{9+3-1}{2}=\binom{11}{2}=55$. Latihan: hitung solusi $x_1+x_2+x_3+x_4=10$ dengan semua $x_i \ge 1$ (jawab: $\binom{9}{3}=84$).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup persamaan satu baris tanpa batas atas; kombinasi batas atas diperkenalkan pada Subbab 11B.</p>
  <h4>Keterkaitan</h4><p>Menjadi semesta $U$ dan alat hitung tiap irisan $S_k$ pada Bab 11B–11E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\binom{C+m}{m}$ alih-alih $\binom{C+m-1}{m-1}$ karena salah menghitung jumlah pembatas (bars).</p>
  </details>

  <details>
  <summary><h3>B. Memodelkan batas atas sebagai sifat pelanggaran</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi pertidaksamaan $x_i \le u_i$ menjadi negasi dari sifat $P_i: x_i \ge u_i + 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan satu atau lebih batas atas variabel menjadi masalah komplemen inklusi-eksklusi.</p>
  <h4>Poin bahasan</h4><p>Mengapa negasi $x_i \le u_i$ dalam domain bulat adalah $x_i \ge u_i + 1$; pengurangan total $C$ oleh $(u_i+1)$ untuk setiap sifat terlanggar (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_i$: kejadian $x_i \ge u_i + 1$; $c_i = u_i + 1$ adalah biaya penggeseran pelanggaran sifat ke-$i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk subset indeks pelanggaran $I \subseteq [m]$, kurangi $C$ dengan $\sum_{i \in I} (u_i + 1)$. Jika sisa $C_I = C - \sum_{i\in I} c_i &lt; 0$, maka $|A_I| = 0$; selain itu $|A_I| = \binom{C_I + m - 1}{m-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x_1+x_2+x_3=10$ dengan $0 \le x_1 \le 4, 0 \le x_2 \le 5, 0 \le x_3 \le 6$: $|U|=\binom{12}{2}=66$; $c_1=5, c_2=6, c_3=7$. $S_1 = \binom{7}{2}+\binom{6}{2}+\binom{5}{2} = 21+15+10=46$; Karena $c_1+c_2=11>10$, $c_1+c_3=12>10$, dan $c_2+c_3=13>10$, seluruh irisan berpasangan mustahil sehingga $S_2=0$ dan $S_3=0$. Hasil $=66-46=20$. Latihan: ulangi untuk $C=12$ dengan batas sama (jawab: $91 - (36+28+21) + (3+1+0) = 10$).</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup ketidaksamaan non-linear atau sistem dua persamaan linear simultan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6B dan Subbab 11A secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Menggeser dengan $u_i$ alih-alih $u_i + 1$, sehingga membuang solusi valid tepat di batas $x_i = u_i$.</p>
  </details>

  <details>
  <summary><h3>C. Batas atas heterogen dan eliminasi dini suku nol</h3></summary>

  <p><strong>Catatan:</strong> Mengelola variabel dengan nilai $u_i$ berbeda-beda secara rapi tanpa membuang waktu pada irisan kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengurutkan biaya $c_i$ menaik dan memangkas cabang subset segera setelah jumlah biaya melebihi $C$.</p>
  <h4>Poin bahasan</h4><p>Pengurutan $c_1 \le c_2 \le \dots \le c_m$; pemangkasan pohon kombinasi saat $\sum c_i > C$; tabel pencatatan $I$, sisa $C_I$, dan $\binom{C_I+m-1}{m-1}$ (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel evaluasi: kolom subset $I$, jumlah biaya $\sum_{i\in I} c_i$, sisa $C_I$, tanda $(-1)^{|I|}$, dan nilai kombinasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $c_i = u_i + 1$ dan urutkan dari terkecil; (2) periksa $c_1 + c_2 > C$ (bila ya, $S_2=0$); (3) evaluasi hanya subset yang memenuhi $\sum c_i \le C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Selesaikan $x_1+x_2+x_3+x_4=15$ dengan batas $x_1 \le 3, x_2 \le 4, x_3 \le 5, x_4 \le 8$. Maka $c=(4,5,6,9)$, $|U|=\binom{18}{3}=816$. $S_1 = \binom{14}{3}+\binom{13}{3}+\binom{12}{3}+\binom{9}{3} = 364+286+220+84=954$. Untuk $S_2$, pasangan valid $\le 15$: $(4,5),(4,6),(5,6),(4,9),(5,9),(6,9)$ memberi $C_I = 6,5,4,2,1,0$, total $S_2 = \binom{9}{3}+\binom{8}{3}+\binom{7}{3}+\binom{5}{3}+\binom{4}{3}+\binom{3}{3} = 84+56+35+10+4+1=190$. Untuk $S_3$, min $4+5+6=15$ ($C_I=0$), jadi $S_3=\binom{3}{3}=1$. Total $=816-954+190-1=51$. Latihan: cek kasus batas $C=15$ pada contoh tersebut dengan mengganti $y_i = u_i - x_i$ (jawab: $y_1+\dots+y_4 = 20-15=5$ dengan $y_i \le u_i$, solusi $= \binom{8}{3} - (\binom{4}{3}+\binom{3}{3}) = 56 - 5 = 51$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyelesaian dengan fungsi pembangkit $\prod (1-t^{u_i+1})/(1-t)^m$ secara mendalam (milik Rumpun 03).</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan trik komplementer $y_i = u_i - x_i$ yang sangat ampuh untuk mengurangi jumlah suku.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi $\binom{C_I+m-1}{m-1}$ ketika $C_I$ bernilai negatif (misalnya $-2$ memberi $\binom{1}{3}$ secara keliru alih-alih $0$).</p>
  </details>

  <details>
  <summary><h3>D. Penyederhanaan untuk batas atas seragam u_i = u</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus tertutup satu jumlah ketika seluruh $m$ variabel memiliki batas atas identik $0 \le x_i \le u$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan formula seragam $\sum_{k=0}^{\lfloor C/(u+1)\rfloor} (-1)^k \binom{m}{k} \binom{C - k(u+1) + m - 1}{m-1}$.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan simetri Bab 4D; batas atas indeks $k \le \min(m, \lfloor C/(u+1)\rfloor)$; contoh klasik jumlah mata dadu (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$u$ batas atas identik tiap variabel; $k_{\max} = \min(m, \lfloor C/(u+1)\rfloor)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser batas bawah jika ada, lalu substitusikan $m, C, u$ ke formula sigma. Pastikan hanya suku $k \le k_{\max}$ yang dijumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung banyak cara memperoleh jumlah 15 dari 4 dadu bersisi 6 ($1 \le x_i \le 6$). Geser $y_i = x_i - 1$ sehingga $y_1+\dots+y_4=11$ dengan $0 \le y_i \le 5$ ($u+1=6$, $k_{\max}=1$). Hasil: $\binom{14}{3} - \binom{4}{1}\binom{8}{3} = 364 - 224 = 140$. Latihan: hitung untuk jumlah 14 dari 4 dadu (jawab: $\binom{13}{3} - 4\binom{7}{3} = 286 - 140 = 146$).</p>
  <h4>Batas Cakupan</h4><p>Mengubah cacah cara menjadi peluang dadu merupakan wilayah Cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan simetri Bab 4D pada distribusi diskrit terbatas.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser $1 \le x_i \le 6$ menjadi $0 \le y_i \le 5$ sebelum memakai rumus $u+1$.</p>
  </details>

  <details>
  <summary><h3>E. Substitusi balik y_i = u_i - x_i untuk mempersingkat deret</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan transformasi refleksi terhadap batas atas guna memangkas banyak suku inklusi-eksklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara perhitungan langsung dan refleksi $y_i = u_i - x_i$ berdasarkan perbandingan $C$ terhadap $\frac{1}{2}\sum u_i$.</p>
  <h4>Poin bahasan</h4><p>Kapan $C$ dekat dengan total kapasitas $M = \sum u_i$; bukti bijeksi $x_i \leftrightarrow u_i - x_i$; kasus ekstrem $C > M$ memberi $0$ (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>$M = \sum_{i=1}^m u_i$; persamaan refleksi $\sum y_i = M - C$ dengan $0 \le y_i \le u_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $M = \sum u_i$. Jika $C > M$, jawaban langsung $0$. Jika $M - C &lt; C$, tukar ke variabel $y_i$ sehingga total sasaran menjadi $M - C$ yang lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari solusi $x_1+x_2+x_3+x_4=28$ dengan $0 \le x_i \le 8$. Di sini $M=32$, sehingga $M-C=4$. Dalam variabel $y_i = 8 - x_i$, kita cukup mencari solusi $y_1+y_2+y_3+y_4=4$ tanpa pelanggaran (karena $4 \le 8$)! Hasil: $\binom{7}{3}=35$. Latihan: hitung solusi $x_1+x_2+x_3=20$ dengan $0 \le x_i \le 7$ (jawab: $M-C=1$, hasil $\binom{3}{2}=3$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika setiap variabel memiliki batas atas berhingga $u_i &lt; \infty$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan memperlihatkan strategi reduksi yang dibahas lebih luas pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai transformasi $y_i = u_i - x_i$ tetapi lupa mengganti batas atas $y_i$ bila variabel semula memiliki batas bawah positif $\ell_i > 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pencacahan Fungsi Surjektif dan Bilangan Stirling</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksplisit banyaknya fungsi onto (surjektif) antara dua himpunan berhingga dan menghubungkannya dengan bilangan Stirling jenis kedua.</p>

  <details>
  <summary><h3>A. Semesta fungsi dan sifat kehilangan elemen kodomain</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan syarat fungsi surjektif sebagai masalah komplemen pada ruang $Y^X$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan syarat "setiap elemen kodomain memiliki prapeta" sebagai ketiadaan sifat $P_j$ (kodomain terlewat).</p>
  <h4>Poin bahasan</h4><p>Banyak seluruh fungsi $|Y^X| = n^m$; definisi $A_j = \{f : X \to Y \mid j \notin f(X)\}$; ukuran irisan $|A_I| = (n - |I|)^m$ (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>$|X|=m$, $|Y|=n$; $\operatorname{Sur}(m,n)$ banyak fungsi surjektif dari $X$ ke $Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tepat $k$ elemen tertentu pada $Y$ dilarang muncul sebagai peta, tiap elemen di $X$ bebas memetakan ke $n-k$ elemen sisanya, memberi $(n-k)^m$ fungsi. Ada $\binom{n}{k}$ pilihan subset terlarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $m=4, n=3$: total fungsi $3^4=81$. Jika $j=1$ terlewat, ada $2^4=16$ fungsi. Jika $j=1,2$ keduanya terlewat, ada $1^4=1$ fungsi. Latihan: hitung banyak fungsi dari $X$ beranggota 5 ke $Y=\{a,b,c\}$ yang melewatkan $a$ atau $b$ (jawab: $2^5 + 2^5 - 1^5 = 63$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas domain dan kodomain berhingga; kardinalitas tak hingga bukan bagian buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4D (simetri) dan Bab 6B (komplemen) langsung ke definisi pemetaan.</p>
  <h4>Kesalahan umum</h4><p>Menulis jumlah seluruh fungsi sebagai $m^n$ alih-alih $n^m$, sehingga menukar peran domain dan kodomain.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rumus eksplisit Sur(m, n)</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan suku simetris menjadi rumus tertutup untuk fungsi surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung $\operatorname{Sur}(m,n) = \sum_{k=0}^n (-1)^k \binom{n}{k} (n-k)^m$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $S_k = \binom{n}{k}(n-k)^m$ ke rumus komplemen; evaluasi numerik untuk $(m,n)$ kecil; konvensi $0^m = 0$ untuk $m \ge 1$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$\operatorname{Sur}(m,n) = \sum_{k=0}^n (-1)^k \binom{n}{k}(n-k)^m$ untuk $m \ge 1, n \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiap suku $(-1)^k \binom{n}{k} (n-k)^m$ untuk $k=0,1,\dots,n-1$. Suku $k=n$ bernilai $0$ karena $m \ge 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $m=4, n=3$: $\binom{3}{0}3^4 - \binom{3}{1}2^4 + \binom{3}{2}1^4 = 81 - 48 + 3 = 36$. Cek langsung: distribusi ukuran prapeta harus $(2,1,1)$, banyak cara memilih pasangan = $\binom{4}{2}=6$, permutasi ke 3 nilai = $3!=6$, total $36$. Latihan: hitung $\operatorname{Sur}(5,3)$ (jawab: $243 - 96 + 3 = 150$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian versi fungsi pembangkit eksponensial diserahkan ke Rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kunci untuk menghitung bilangan Stirling jenis kedua di Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konvensi $0^0=1$ saat memaksa memakai rumus pada kasus degenerat $m=0, n=0$.</p>
  </details>

  <details>
  <summary><h3>C. Identitas Sur(m, n) = n! S(m, n) dan bilangan Stirling</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan fungsi surjektif ke partisi himpunan tak berlabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus eksplisit bilangan Stirling jenis kedua $S(m,n)$ dari $\operatorname{Sur}(m,n)$.</p>
  <h4>Poin bahasan</h4><p>Bijeksi antara fungsi surjektif $X \to Y$ dan pasangan (partisi $X$ menjadi $n$ blok tak kosong, permutasi label blok ke $Y$); pembagian oleh $n!$ (Graham, Knuth, & Patashnik, 1994, Bab 6).</p>
  <h4>Definisi &amp; notasi</h4><p>$S(m,n)$ atau $\left\{m \atop n\right\}$: banyak cara mempartisi himpunan beranggota $m$ menjadi $n$ subset tak kosong tak berlabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi rumus surjektif dengan $n!$: $S(m,n) = \frac{1}{n!} \sum_{k=0}^n (-1)^k \binom{n}{k}(n-k)^m = \sum_{k=0}^n \frac{(-1)^k}{k!(n-k)!}(n-k)^m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Subbab 12B, $\operatorname{Sur}(4,3)=36$, maka $S(4,3)=36/6=6$. Untuk $m=5, n=3$, $S(5,3)=150/6=25$. Latihan: hitung $S(4,2)$ dengan rumus inklusi-eksklusi dan cocokkan dengan daftar partisi manual (jawab: $(16-2)/2 = 7$).</p>
  <h4>Batas Cakupan</h4><p>Bilangan Stirling jenis pertama (siklus permutasi) berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4><p>Mempertemukan prinsip inklusi-eksklusi dengan bilangan kombinatorika klasik di Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $n!$ ketika soal meminta kotak/blok yang identik (tak berlabel).</p>
  </details>

  <details>
  <summary><h3>D. Kasus khusus m &lt; n, m = n, dan m = n + 1</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis nilai rumus surjektif pada batas relasi ukuran domain dan kodomain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi bahwa rumus inklusi-eksklusi menghasilkan $0$ untuk $m &lt; n$, $n!$ untuk $m = n$, dan $n! \binom{n+1}{2}$ untuk $m = n+1$.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi prinsip sarang merpati untuk $m \lt n$; identifikasi bijeksi untuk $m = n$; satu pasangan berbagi prapeta untuk $m = n+1$ (Sumber: Stanley, 2012, Bab 1.9).</p>
  <h4>Definisi &amp; notasi</h4><p>Bijeksi terjadi hanya jika $m = n$ dan fungsi surjektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $m=n$, rumus inklusi-eksklusi menghasilkan identitas terkenal $\sum_{k=0}^n (-1)^k \binom{n}{k}(n-k)^n = n!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $m=2, n=3$: $\binom{3}{0}3^2 - \binom{3}{1}2^2 + \binom{3}{2}1^2 = 9 - 12 + 3 = 0$. Uji $m=3, n=3$: $27 - 24 + 3 = 6 = 3!$. Latihan: verifikasi identitas untuk $m=4, n=3$ menggunakan rumus $n!\binom{n+1}{2}$ (jawab: $6 \cdot 6 = 36$).</p>
  <h4>Batas Cakupan</h4><p>Identitas selisih berhingga tingkat $n$ dari $x^m$ dibahas singkat sebagai pengayaan Subbab 12F.</p>
  <h4>Keterkaitan</h4><p>Menyediakan uji kewajaran cepat (sanity check) saat menyelesaikan soal distribusi objek.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung partisi $S(3,4)$ dengan menukar posisi $m$ dan $n$.</p>
  </details>

  <details>
  <summary><h3>E. Distribusi objek berbeda ke kotak berbeda tanpa kotak kosong</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan persoalan kotak-dan-bola ke model fungsi surjektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan skenario bola berbeda/kotak berbeda (surjektif) dari bola berbeda/kotak identik (Stirling).</p>
  <h4>Poin bahasan</h4><p>Tabel klasifikasi empatfold sederhana untuk syarat minimal 1 bola per kotak; contoh penugasan tugas berbeda ke anggota tim berbeda (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Bola berbeda $\leftrightarrow$ domain $X$; kotak berbeda $\leftrightarrow$ kodomain $Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan dulu apakah bola dan kotak dibedakan. Jika keduanya berbeda dan tidak boleh ada kotak kosong, gunakan $\operatorname{Sur}(m,n)$. Jika kotak identik, bagi dengan $n!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tujuh tugas berbeda dibagikan ke 3 programmer berbeda sehingga tiap orang menerima minimal 1 tugas: $\operatorname{Sur}(7,3) = 3^7 - 3\cdot 2^7 + 3\cdot 1^7 = 2187 - 384 + 3 = 1806$. Latihan: jika ketiga programmer dianggap kelompok tanpa label, berapa banyak partisi tugasnya? (jawab: $1806/6 = 301$).</p>
  <h4>Batas Cakupan</h4><p>Skenario bola identik dan kotak berbeda sudah ditangani pada Bab 11A dengan stars-and-bars.</p>
  <h4>Keterkaitan</h4><p>Menutup celah miskonsepsi antara distribusi Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus stars-and-bars $\binom{m-1}{n-1}$ untuk objek berbeda, padahal objek berbeda memerlukan $\operatorname{Sur}(m,n)$.</p>
  </details>

  <details>
  <summary><h3>F. Uji silang dengan rekurensi Stirling jenis kedua</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi rumus inklusi-eksklusi terhadap definisi rekursif segitiga Stirling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $S(m,n)$ lewat dua jalur independen (rumus PIE dan rekurensi) serta memastikan keduanya sepakat.</p>
  <h4>Poin bahasan</h4><p>Rekurensi $S(m,n) = n\,S(m-1,n) + S(m-1,n-1)$; pembangunan baris segitiga Stirling untuk $m \le 6$; verifikasi nilai $S(5,3)$ dan $S(6,3)$ (van Lint & Wilson, 2001, Bab 13).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai basis $S(m,1)=1$ dan $S(m,m)=1$ untuk $m \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rekurensi sebagai verifikasi independen terhadap perhitungan $\frac{1}{n!}\sum (-1)^k \binom{n}{k}(n-k)^m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $S(6,3)$: via rekurensi $3\,S(5,3)+S(5,2) = 3(25)+15 = 90$. Via PIE: $(3^6 - 3\cdot 2^6 + 3)/6 = (729 - 192 + 3)/6 = 540/6 = 90$. Latihan: verifikasi $S(6,4) = 65$ lewat kedua metode.</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam sifat asimtotik rekurensi Stirling berada di Rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan kebiasaan verifikasi silang yang kembali ditekankan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien $n-1$ alih-alih $n$ pada suku pertama rekurensi $S(m,n)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Susunan dan Barisan dengan Pola Terlarang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan inklusi-eksklusi pada larangan pola bersebelahan dan tumpang tindih posisi dalam barisan simbol, sebagai pengantar sebelum topik derangemen di Buku 10.</p>

  <details>
  <summary><h3>A. Memodelkan blok berdampingan terlarang sebagai unit tunggal</h3></summary>

  <p><strong>Catatan:</strong> Menghitung susunan ketika pasangan objek tertentu dilarang duduk atau muncul berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran $|A_i|$ dengan menyatukan pasangan terlarang menjadi satu blok gabungan.</p>
  <h4>Poin bahasan</h4><p>Teknik pengikatan blok (super-symbol); perhitungan $(n-1)! \cdot 2$ untuk pasangan tak berurutan; kombinasi banyak pasangan saling lepas (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_i$: pasangan objek $i$ muncul berdampingan (tanpa memperhatikan urutan internal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu pasangan tak berurutan, gabungkan menjadi 1 blok sehingga sisa $n-1$ unit yang dapat diatur dalam $(n-1)!$ cara, dikali $2$ urutan internal. Untuk $k$ pasangan saling lepas, beri faktor $(n-k)! \cdot 2^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga pasangan suami-istri duduk berjajar dalam 6 kursi tanpa ada satu pun pasangan berdampingan. $|U|=6!=720$; $S_1 = 3(5!\cdot 2)=720$; $S_2 = 3(4!\cdot 4)=288$; $S_3 = 1(3!\cdot 8)=48$. Hasil $=720-720+288-48=240$. Latihan: hitung untuk 2 pasangan dan 2 lajang (6 orang) tanpa pasangan berdampingan (jawab: $720 - 2(240) + 96 = 336$).</p>
  <h4>Batas Cakupan</h4><p>Permutasi tanpa titik tetap (derangemen) dan *probleme des menages* lengkap diserahkan ke Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip komplemen Bab 6B ke larangan geometris-linear sederhana.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $2^k$ untuk urutan internal di dalam masing-masing pasangan terlarang.</p>
  </details>

  <details>
  <summary><h3>B. Menangani blok terlarang yang saling berbagi elemen</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kasus ketika dua sifat pelanggaran tidak disjoin secara elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi irisan mustahil (tiga objek mengelilingi satu elemen) dan irisan rantai (path) saat menghitung $S_k$.</p>
  <h4>Poin bahasan</h4><p>Kapan gabungan dua blok terlarang membentuk rantai panjang (mis. AB dan BC menjadi ABC/CBA); kapan membentuk derajat 3 yang menghasilkan irisan 0 (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai larangan: pasangan yang membentuk lintasan berurutan pada graf kendala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap subset $I$ larangan, periksa komponen terhubungnya: jika ada simpul berderajat $\ge 3$ atau siklus, maka $|A_I|=0$; selain itu hitung banyak komponen $c$ dan komponen rantai $r$ untuk memberi $c! \cdot 2^r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada huruf $\{A,B,C,D,E\}$, larang pasangan berdampingan $AB$ dan $BC$. $|U|=120$; $|A_1|=4!\cdot 2=48$; $|A_2|=4!\cdot 2=48$; irisan $A_1\cap A_2$ berarti $B$ di tengah ($ABC$ atau $CBA$), sebanyak $3!\cdot 2=12$. Hasil $=120-96+12=36$. Latihan: ulangi bila ditambahkan larangan $BD$ (jawab: derajat $B=3$ membuat $S_3=0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas larangan linier sederhana; polinomial benteng (rook polynomials) dibahas penuh di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Mengajarkan kehati-hatian saat objek larangan bertumpuk dibanding Subbab 13A yang saling lepas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap irisan $AB$ dan $BC$ bernilai $3! \cdot 2^2 = 24$, padahal urutan $B$ terkunci di tengah sehingga hanya ada 2 orientasi ($ABC$ atau $CBA$).</p>
  </details>

  <details>
  <summary><h3>C. Barisan dengan substring terlarang pendek</h3></summary>

  <p><strong>Catatan:</strong> Menghitung cacah string atas alfabet tetap yang menghindari substring tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan inklusi-eksklusi pada posisi munculnya substring terlarang dan menangani kasus tumpang tindih diri sendiri (self-overlap).</p>
  <h4>Poin bahasan</h4><p>Posisi mulai substring $i = 1, \dots, L - |w| + 1$; kasus substring tanpa tumpang tindih (seperti 'ab') vs dengan tumpang tindih (seperti 'aa'); perbandingan ukuran irisan (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi awal kemunculan substring $w$ sepanjang $p$ dalam string panjang $L$ berada di $[1, L-p+1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk substring non-overlapping '01' dalam string biner panjang $L$, tiap posisi memaksa 2 bit, dan dua kemunculan wajib terpisah minimal 2 posisi. Untuk '11', dua kemunculan bertumpuk di indeks $i$ dan $i+1$ hanya memaksa 3 bit ('111'), bukan 4 bit.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung string biner panjang 4 yang tidak memuat substring '11' memakai PIE atas 3 posisi $(1,2),(2,3),(3,4)$. $|U|=16$; $S_1 = 3\cdot 2^2 = 12$; $S_2$: pasangan $(1,2) dan (2,3)$ memaksa '111' ($2$ string), $(2,3) dan (3,4)$ ($2$ string), $(1,2) dan (3,4)$ memaksa '1111' ($1$ string), total $S_2=5$; $S_3=1$ ('1111'). Hasil $=16-12+5-1=8$ (cocok dengan Fibonacci $F_6=8$). Latihan: ulangi untuk panjang 5 (jawab: $F_7=13$).</p>
  <h4>Batas Cakupan</h4><p>Untuk string sangat panjang, metode rekurensi linier / otomata jauh lebih efisien (dibahas di Rumpun 03).</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan berharga untuk memahami koreksi tumpang tindih dalam satu string.</p>
  <h4>Kesalahan umum</h4><p>Menghitung irisan posisi berdekatan $i$ dan $i+1$ untuk substring '11' sebagai $2^{L-4}$ bukannya $2^{L-3}$.</p>
  </details>

  <details>
  <summary><h3>D. Susunan multiset dengan larangan pengelompokan identik</h3></summary>

  <p><strong>Catatan:</strong> Menghitung permutasi kata berulang (seperti AABBCC) agar tidak ada huruf kembar yang bersebelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan inklusi-eksklusi dengan koefisien multinomial untuk mencegah huruf identik saling bertemu.</p>
  <h4>Poin bahasan</h4><p>Semesta permutasi multiset $\frac{n!}{n_1!\cdots n_t!}$; pengikatan 2 huruf identik menjadi satu huruf gabungan; kasus 3 huruf kembar dengan batas ganda (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien multinomial $\binom{n}{n_1,n_2,\dots,n_t} = \frac{n!}{n_1!\cdots n_t!}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Anggap sifat $P_i$: semua salinan huruf ke-$i$ berkumpul dalam satu blok utuh (lebih mudah) atau minimal sepasang berdekatan (lebih hati-hati untuk $n_i \ge 3$). Hitung permutasi multiset dari sisa blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Susun huruf 'AABBCC' tanpa ada dua huruf sama bersebelahan. $|U| = \frac{6!}{2!2!2!} = 90$. $S_1 = 3 \cdot \frac{5!}{2!2!} = 90$. $S_2 = 3 \cdot \frac{4!}{2!} = 36$. $S_3 = 3! = 6$. Hasil $= 90 - 90 + 36 - 6 = 30$. Latihan: ulangi untuk 'AABBCD' (dua pasangan kembar dan dua tunggal) (jawab: $180 - 2(60) + 24 = 84$).</p>
  <h4>Batas Cakupan</h4><p>Kasus umum dengan banyak salinan ($n_i \ge 3$) lebih ringkas memakai polinomial Laguerre atau rekurensi; tidak dibahas penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kombinasi multiset dengan larangan posisi sebelum masuk ke Bab 14 (kata sandi).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan blok dua huruf identik dengan $2!$ padahal menukar dua huruf sama tidak menghasilkan susunan baru.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria memilih PIE vs rekurensi pada barisan terlarang</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan efisiensi antara inklusi-eksklusi dan relasi rekurensi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai kapan inklusi-eksklusi lebih cepat daripada menyusun rekurensi dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Ukuran jumlah larangan $k$ kecil vs panjang string $L$ besar; contoh 'AABBCC' (unggul PIE) vs string biner panjang 100 tanpa '11' (unggul rekurensi) (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter skala: $L$ panjang barisan, $k$ banyak jenis larangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $k$ tetap dan kecil ($k \le 4$) sementara $L$ besar, PIE sering memberi rumus tertutup. Jika jumlah posisi larangan tumbuh bersama $L$ dengan pola lokal teratur, rekurensi linier unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung string biner panjang 20 tanpa '11' butuh $2^{19}$ suku lewat PIE posisi tetapi hanya 20 langkah lewat $a_n = a_{n-1} + a_{n-2}$. Sebaliknya, 'AABBCC' berdimensi 3 sifat selesai dalam 4 suku PIE. Latihan: tentukan metode pilihan untuk string 10 digit yang memuat minimal satu '0', satu '1', dan satu '2' (jawab: PIE 3 sifat).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan teori rekurensi linier homogen merupakan cakupan Rumpun 03.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka perbandingan serupa pada kendala kata sandi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih PIE posisi-per-posisi untuk larangan lokal berulang pada $L$ besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Kendala Kata Sandi dan String Berkarakter</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan bentuk komplemen inklusi-eksklusi pada desain ruang kata sandi digital dengan syarat keragaman kelas karakter.</p>

  <details>
  <summary><h3>A. Ruang alfabet gabungan dan partisi kategori karakter</h3></summary>

  <p><strong>Catatan:</strong> Menentukan ukuran semesta $A^L$ saat kata sandi harus mengandung beberapa kategori karakter berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan syarat "wajib minimal satu karakter dari tiap kategori" menggunakan sifat komplemen "kategori tidak muncul".</p>
  <h4>Poin bahasan</h4><p>Kategori disjoin: huruf kecil ($26$), huruf besar ($26$), digit ($10$), simbol ($s$); total alfabet $M = 26+26+10+s$; ruang $U = M^L$ (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>$U = A^L$; kategori disjoin $C_1, \dots, C_k$ dengan ukuran $c_1, \dots, c_k$; $P_i$: kata sandi tidak memuat karakter dari $C_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena kategori saling lepas, irisan pelanggaran $I$ berarti kata sandi hanya memakai alfabet berukuran $M - \sum_{i\in I} c_i$. Maka $|A_I| = (M - \sum_{i\in I} c_i)^L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kata sandi 6 karakter dari huruf kecil (26) dan digit (10), wajib memuat minimal 1 huruf dan 1 digit: $36^6 - 26^6 - 10^6 = 2.176.782.336 - 308.915.776 - 1.000.000 = 1.866.866.560$. Latihan: hitung untuk panjang 4 dari alfabet huruf kecil (26) dan digit (10) (jawab: $36^4 - 26^4 - 10^4 = 1.679.616 - 456.976 - 10.000 = 1.212.640$).</p>
  <h4>Batas Cakupan</h4><p>Aspek keamanan siber, entropi Shannon, dan kebijakan NIST dibatasi hanya pada aspek cacah kombinasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6B secara langsung pada ruang string diskrit.</p>
  <h4>Kesalahan umum</h4><p>Menghitung "minimal 1 huruf dan 1 digit" sebagai $26 \cdot 10 \cdot 36^{L-2}$ yang menghitung ganda banyak kata sandi.</p>
  </details>

  <details>
  <summary><h3>B. Syarat panjang tetap vs rentang panjang [L_min, L_max]</h3></summary>

  <p><strong>Catatan:</strong> Memperluas rumus dari satu panjang $L$ ke gabungan beberapa panjang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan cacah kata sandi valid lintas panjang karena himpunan kata sandi berpanjang berbeda saling lepas.</p>
  <h4>Poin bahasan</h4><p>Sifat saling lepas $U = \bigsqcup_{L=L_{\min}}^{L_{\max}} A^L$; penjumlahan rumus PIE untuk tiap $L$; faktorisasi deret geometri per suku $(M - \sum c_i)^L$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$N(L_{\min}, L_{\max}) = \sum_{L=L_{\min}}^{L_{\max}} N(L)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiap suku $\sum_{L} b^L = \frac{b^{L_{\max}+1} - b^{L_{\min}}}{b - 1}$ untuk $b > 1$ terlebih dahulu sebelum menggabungkan tanda inklusi-eksklusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kata sandi 3 atau 4 karakter dari alfabet $\{a,b,0,1\}$ ($c_1=2, c_2=2$) yang wajib memuat huruf dan digit: $L=3$ memberi $4^3 - 2^3 - 2^3 = 48$; $L=4$ memberi $4^4 - 2^4 - 2^4 = 224$; total $=272$. Latihan: ulangi untuk panjang 2 sampai 4 (jawab: $8+48+224=280$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas deret geometri berhingga; tak hingga konvergen berada di luar ruang lingkup.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan aturan penjumlahan disjoin Bab 1A bersama PIE Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Mengira total untuk rentang panjang sama dengan $N(L_{\max}) - N(L_{\min})$.</p>
  </details>

  <details>
  <summary><h3>C. Tiga kategori karakter: huruf kecil, besar, dan digit</h3></summary>

  <p><strong>Catatan:</strong> Menjabarkan 8 suku inklusi-eksklusi untuk kasus standar tiga kelas karakter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan seluruh 8 suku untuk tiga kategori disjoin dan melakukan perhitungan numerik eksak.</p>
  <h4>Poin bahasan</h4><p>Daftar alfabet sisa untuk tiap subset $I$: $62^L$, $(36^L, 36^L, 52^L)$, $(10^L, 26^L, 26^L)$, dan $0^L$ (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>$M = 26+26+10 = 62$; $P_1$: tanpa kecil, $P_2$: tanpa besar, $P_3$: tanpa digit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $62^L - (36^L + 36^L + 52^L) + (10^L + 26^L + 26^L) - 0^L = 62^L - 2\cdot 36^L - 52^L + 2\cdot 26^L + 10^L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $L=3$: $62^3 - 2(36^3) - 52^3 + 2(26^3) + 10^3 = 238.328 - 93.312 - 140.608 + 35.152 + 1.000 = 40.560$. Cek langsung: $3! \cdot 26 \cdot 26 \cdot 10 = 40.560$! Latihan: verifikasi rumus ini untuk $L=2$ (jawab: $0$).</p>
  <h4>Batas Cakupan</h4><p>Pengembangan ke 4 kategori (menambah simbol) tinggal menuliskan 15 suku dengan prinsip yang identik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya uji silang $L=3$ (kasus permutasi 3 kategori) pada rumus umum.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku $10^L$ karena menganggap dua kategori terlarang selalu mengosongkan seluruh alfabet.</p>
  </details>

  <details>
  <summary><h3>D. Kata sandi dengan larangan karakter ganda berurutan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung variasi ketika kategori tetap bebas namun dua karakter bersebelahan wajib berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran $|A_I|$ ketika alfabet menyusut menjadi $b(b-1)^{L-1}$.</p>
  <h4>Poin bahasan</h4><p>Mengganti $b^L$ dengan $b(b-1)^{L-1}$ pada tiap irisan pelanggaran; syarat $b \ge 1$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$f(b, L) = b(b-1)^{L-1}$ banyak string panjang $L$ atas $b$ simbol tanpa dua simbol identik bersebelahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika larangan "tanpa karakter identik bersebelahan" berlaku global, ganti setiap suku kardinalitas alfabet $b^L$ di Bab 14A/14C dengan $b(b-1)^{L-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>String panjang 3 dari $\{a,b,0,1\}$ tanpa huruf/digit sama bersebelahan, wajib memuat huruf dan digit: $f(4,3) - f(2,3) - f(2,3) = 4\cdot 9 - 2\cdot 1 - 2\cdot 1 = 36 - 4 = 32$. Latihan: ulangi untuk panjang 4 (jawab: $4\cdot 27 - 2 - 2 = 104$).</p>
  <h4>Batas Cakupan</h4><p>Penggabungan syarat "tanpa kembar bersebelahan" dan substring spesifik panjang $>2$ diserahkan ke pemodelan graf/rekurensi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sifat modularitas PIE: cukup ubah fungsi hitung $|A_I|$ tanpa mengubah struktur tanda.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti bentuk $b^L$ di suku irisan menjadi $b(b-1)^{L-1}$ sehingga menyisakan string yang dilarang.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi batas syarat minimal lebih dari satu per kategori</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan bagaimana syarat "minimal 2 digit" memengaruhi definisi pelanggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan syarat "minimal 2" sebagai gabungan pelanggaran "0 digit atau tepat 1 digit".</p>
  <h4>Poin bahasan</h4><p>Pecahan sifat pelanggaran $\bar{Q} = \{0\text{ digit}\} \cup \{1\text{ digit}\}$; rumus $(M-c)^L + L \cdot c \cdot (M-c)^{L-1}$; interaksi dua kategori (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_j^{(1)}$: kategori $j$ muncul tepat 1 kali; $A_j^{(0)}$: kategori $j$ tidak muncul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu kategori dengan syarat minimal 2 karakter, ukuran pelanggarannya adalah $(M-c)^L + L c (M-c)^{L-1}$. Untuk dua kategori, perhatikan irisan yang memuat 1 karakter dari masing-masing kategori (memilih 2 posisi: $L(L-1)$).</p>
  <h4>Contoh &amp; latihan</h4><p>String panjang 4 dari huruf (26) dan digit (10) dengan minimal 2 huruf dan 2 digit: total $36^4 = 1.679.616$. Pelanggaran huruf ($&lt;2$): $10^4 + 4(26)(10^3) = 114.000$. Pelanggaran digit ($&lt;2$): $26^4 + 4(10)(26^3) = 456.976 + 703.040 = 1.160.016$. Irisan keduanya (tepat 1 huruf dan 1 digit tidak mungkin pada $L=4$) bernilai $0$. Hasil $= 1.679.616 - 114.000 - 1.160.016 = 405.600$, tepat cocok dengan $\binom{4}{2}26^2 10^2 = 405.600$. Latihan: ulangi untuk panjang 3 dengan $\{a,b\}$ dan $\{0,1\}$ minimal 1 huruf dan 2 digit (jawab: $\binom{3}{1}\cdot 2 \cdot 4 = 24$).</p>
  <h4>Batas Cakupan</h4><p>Untuk banyak kategori dengan ambang tinggi ($\ge 3$), metode fungsi pembangkit eksponensial jauh lebih bersih.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi inti Bab 9–14 sebelum masuk ke estimasi dan diagnostik di Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat "kurang dari 2" saling tumpang tindih antara 0 dan 1 kemunculan, padahal kedua kasus itu saling lepas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Ketidaksamaan Bonferroni dan Pemotongan Deret</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji apa yang terjadi ketika deret inklusi-eksklusi dipotong pada tingkat $r &lt; n$: bagaimana osilasi tanda selalu mengapit nilai eksak.</p>

  <details>
  <summary><h3>A. Jumlah parsial T_r dan fenomena osilasi tanda</h3></summary>

  <p><strong>Catatan:</strong> Mengamati perilaku aproksimasi ketika evaluasi $S_k$ dihentikan di tingkat $r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jumlah parsial $T_r = \sum_{k=1}^r (-1)^{k-1} S_k$ dan mengidentifikasi apakah nilainya berada di atas atau di bawah nilai eksak.</p>
  <h4>Poin bahasan</h4><p>Definisi jumlah parsial $T_r$ untuk gabungan dan $C_r = S_0 + \sum_{k=1}^r (-1)^k S_k$ untuk komplemen; pola mengapit atas-bawah secara bergantian (Aigner, 2007, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_r = \sum_{k=1}^r (-1)^{k-1} S_k$ (untuk $|\bigcup A_i|$); $C_r = \sum_{k=0}^r (-1)^k S_k$ (untuk $E_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada gabungan: $r$ ganjil memberi batas atas ($T_r \ge |\bigcup A_i|$), $r$ genap memberi batas bawah ($T_r \le |\bigcup A_i|$). Pada komplemen $E_0$, paritasnya terbalik: $r$ genap batas atas, $r$ ganjil batas bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data Bab 9B ($[1,100]$, pembagi $\{2,3,5\}$: $S_1=103, S_2=32, S_3=3$, eksak $74$): $T_1 = 103 \ge 74$; $T_2 = 71 \le 74$; $T_3 = 74$. Latihan: hitung barisan $C_0, C_1, C_2, C_3$ untuk komplemen (eksak $26$) dan periksa arah ketidaksamaannya (jawab: $100 \ge 26, -3 \le 26, 29 \ge 26, 26$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada himpunan berhingga dan kardinalitas; versi probabilitasnya dibahas di Cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Memberikan jawaban praktis terhadap kendala ledakan eksponensial Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan "genap selalu batas atas" tanpa membedakan apakah yang dihitung gabungan atau komplemen.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian ketidaksamaan Bonferroni</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara aljabar mengapa tanda sisa pemotongan selalu bergantian sesuai paritas $r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketidaksamaan Bonferroni menggunakan identitas pascal $\sum_{k=0}^r (-1)^k \binom{m}{k} = (-1)^r \binom{m-1}{r}$.</p>
  <h4>Poin bahasan</h4><p>Penerapan kontribusi elemen $x$ yang berada di $m$ himpunan; pembuktian identitas $\sum_{k=0}^r (-1)^k \binom{m}{k} = (-1)^r \binom{m-1}{r}$ dengan teleskop Pascal; kesimpulan tanda untuk setiap $m \ge 1$ (Comtet, 1974, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi $\binom{m-1}{r} = 0$ jika $0 &lt; m \le r$, dan $\binom{m-1}{r} \ge 1$ jika $m > r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap elemen dengan $m \ge 1$, kontribusinya pada $C_r - E_0$ adalah $\sum_{k=0}^r (-1)^k \binom{m}{k} = (-1)^r \binom{m-1}{r}$. Karena $\binom{m-1}{r} \ge 0$, tanda seluruh jumlah tepat $(-1)^r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $m=4, r=2$: $1 - 4 + 6 = 3 = (-1)^2 \binom{3}{2} \ge 0$. Uji $m=4, r=1$: $1 - 4 = -3 = (-1)^1 \binom{3}{1} \le 0$. Latihan: verifikasi identitas untuk $m=5, r=3$ (jawab: $1-5+10-10 = -4 = (-1)^3 \binom{4}{3}$).</p>
  <h4>Batas Cakupan</h4><p>Ketidaksamaan Bonferroni yang lebih tajam (seperti Dawson-Sankoff) tidak dibahas pada buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas teknik pembuktian binomial Bab 5B menjadi ketidaksamaan analitis.</p>
  <h4>Kesalahan umum</h4><p>Mengira identitas berlaku untuk $m=0$ juga, padahal elemen di luar gabungan ($m=0$) memberi kontribusi persis $1$ pada $C_r$ maupun $E_0$ sehingga selisihnya $0$.</p>
  </details>

  <details>
  <summary><h3>C. Batas galat pemotongan menggunakan S_{r+1}</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa kesalahan pemotongan tidak pernah melebihi besar suku pertama yang dihilangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung interval pasti $[T_r - S_{r+1}, T_r]$ (bila $r$ ganjil) atau $[T_r, T_r + S_{r+1}]$ (bila $r$ genap).</p>
  <h4>Poin bahasan</h4><p>Konsekuensi dari $|T_r - |\bigcup A_i|| \le |T_{r+1} - T_r| = S_{r+1}$; penentuan rentang nilai eksak (Aigner, 2007, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak $e_r = |T_r - |\bigcup_{i=1}^n A_i||$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena nilai eksak selalu terjepit di antara $T_r$ dan $T_{r+1}$, jarak dari $T_r$ ke nilai eksak pasti $\le |T_{r+1} - T_r| = S_{r+1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika diketahui $S_1=120, S_2=40, S_3=8$, maka $T_2 = 80 \le |\bigcup A_i| \le T_3 = 88$, sehingga galat memakai $T_2$ paling banyak $8$. Latihan: jika $S_1=200, S_2=50, S_3=10, S_4 \le 2$, tentukan rentang paling ketat bagi $|\bigcup A_i|$ (jawab: $[158, 160]$).</p>
  <h4>Batas Cakupan</h4><p>Syarat perlu: seluruh $S_k$ yang dihitung harus tepat (bukan aproksimasi) agar jepitan valid.</p>
  <h4>Keterkaitan</h4><p>Langsung membantu saat data tingkat tinggi hilang di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan galat pemotongan selalu menurun monoton saat $r$ bertambah; pada beberapa kasus $S_{r+1}$ bisa membesar sebelum mengecil.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi pemotongan tidak informatif (batas trivial)</h3></summary>

  <p><strong>Catatan:</strong> Mengetahui kapan batas bawah negatif atau batas atas melebihi $|U|$ harus dipangkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan pemangkasan $\max(0, \cdot)$ dan $\min(|U|, \cdot)$ agar batas Bonferroni tetap bermakna.</p>
  <h4>Poin bahasan</h4><p>Contoh ledakan $S_2$ saat banyak himpunan besar saling beririsan kuat; pemangkasan ke $[0, |U|]$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas efektif: $L_{\text{eff}} = \max(0, T_{2j})$ dan $U_{\text{eff}} = \min(|U|, T_{2j-1})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap batas Bonferroni terhadap $0$ dan $|U|$; pilih nilai terjepit paling ketat dari semua $r$ yang tersedia (bukan hanya $r$ terakhir!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 9B, $C_1 = -3$ adalah batas bawah tidak informatif untuk $E_0$; pangkas menjadi $C_1 \ge 0$. Jika $S_1=103 > |U|=100$, batas atas $T_1 = 103$ dipangkas menjadi $100$. Latihan: periksa apakah batas $C_2=29$ dan $C_0=100$ menghasilkan batas atas efektif $29$ (jawab: ya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbaikan batas menggunakan program linier (LP bounds).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Fréchet dasar Bab 1D ke tingkat lanjut.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan jawaban "minimal $-3$ elemen" sebagai hasil akhir tanpa pemangkasan.</p>
  </details>

  <details>
  <summary><h3>E. Ketidaksamaan Bonferroni tergeneralisasi untuk E_r</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa pemotongan deret $E_r$ juga mengapit nilai eksak secara bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis batas atas dan bawah sederhana bagi $E_r$ ketika hanya $S_k$ hingga tingkat $r+t$ yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Bentuk $E_r^{(t)} = \sum_{k=r}^{r+t} (-1)^{k-r} \binom{k}{r} S_k$; arah ketidaksamaan untuk $t$ genap (atas) vs $t$ ganjil (bawah) (Comtet, 1974, Bab 4).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_r^{(t)}$ pemotongan formula $E_r$ hingga suku $S_{r+t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda suku pertama yang dibuang ($k=r+t+1$): bila $t$ genap, suku yang dibuang dimulai negatif sehingga $E_r^{(t)} \ge E_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data Bab 7A ($E_1=12, S_1=44, S_2=26, S_3=8, S_4=1$): $E_1^{(0)} = 44 \ge 12$; $E_1^{(1)} = 44-52=-8 \le 12$; $E_1^{(2)} = 44-52+24 = 16 \ge 12$; $E_1^{(3)}=12$. Latihan: hitung batas bawah $E_2^{(1)}$ untuk data tersebut (jawab: $26-24=2 \le 8$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan ketidaksamaan kuat untuk semua kasus bobot negatif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan melengkapi alat estimasi seluruh saringan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa paritas mengacu pada $t = k_{\max} - r$, bukan pada nilai $k_{\max}$ saja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Diagnostik Kesalahan dan Jebakan Penghitungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengonsolidasikan seluruh kesalahan konseptual dan aritmetika yang paling sering muncul saat menerapkan prinsip inklusi-eksklusi beserta protokol audit 4-langkah.</p>

  <details>
  <summary><h3>A. Salah tanda dan kelalaian suku irisan berpasangan atau bertiga</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kesalahan klasik akibat hilangnya konsistensi tanda bergantian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan tanda pada ekspansi $S_k$ untuk $n=3,4,5$.</p>
  <h4>Poin bahasan</h4><p>Lupa mengembalikan $+S_3$; berhenti pada $S_1 - S_2$ di $n \ge 3$; mencampur tanda gabungan dan komplemen (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Paritas tanda gabungan: $k$ ganjil positif, $k$ genap negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan semua suku ganjil di satu baris dan suku genap di baris lain; hitung total masing-masing lalu kurangkan (Ganjil $-$ Genap).</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan tipikal pada 3 himpunan: $|A|=10, |B|=10, |C|=10$, irisan dua $=4$, irisan tiga $=2$. Jawaban keliru $30 - 12 - 2 = 16$ (tanda $S_3$ salah!). Jawaban benar $30 - 12 + 2 = 20$. Latihan: temukan galat pada klaim $E_0 = 50 - 30 - 10 + 2 = 12$ (jawab: tanda $S_2$ dan $S_3$ terbalik; seharusnya $50-30+10-2=28$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kesalahan pemodelan manual, bukan bug floating-point komputer.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan peringatan tanda dari Bab 3A, 4B, dan 6B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $S_1 - S_2 + S_3 - S_4$ dari kiri ke kanan secara tergesa-gesa tanpa menuliskan tanda kurung per kelompok.</p>
  </details>

  <details>
  <summary><h3>B. Asumsi simetri palsu pada himpunan heterogen</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi jebakan mengganti $S_k$ dengan $\binom{n}{k} a_k$ ketika ukuran irisan berbeda-beda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali asimetri sifat secara cepat melalui uji satu pasangan indeks berbeda.</p>
  <h4>Poin bahasan</h4><p>Contoh pembagi $\{2,3,4\}$ vs $\{2,3,5\}$; contoh batas atas heterogen $u_1 \neq u_2$; uji silang dua irisan (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Asimetri: terdapat $I, J$ dengan $|I|=|J|=k$ namun $|A_I| \neq |A_J|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memakai $\binom{n}{k} a_k$, selalu bandingkan minimal dua subset berbeda pada tingkat $k=1$ dan $k=2$. Bila satu pasang saja berbeda, wajib hitung suku satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $U=\{1,\dots,60\}$ dengan $D=\{2,3,4\}$, keliru jika menulis $S_2 = 3 \cdot \lfloor 60/6 \rfloor = 30$, sebab $|A_2\cap A_4|=15, |A_2\cap A_3|=10, |A_3\cap A_4|=5$, total $S_2=30$ kebetulan sama, tetapi pada $N=100$ tidak lagi sama ($25+16+8=49 \neq 48$). Latihan: tunjukkan asimetri pada $x_1+x_2+x_3=10$ dengan $x_1 \le 2, x_2 \le 3, x_3 \le 4$ (jawab: $S_1$ memuat $\binom{9}{2}, \binom{8}{2}, \binom{7}{2}$ yang berbeda).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simetri sebagian (pengelompokan sifat setara dibahas di Bab 17A).</p>
  <h4>Keterkaitan</h4><p>Mencegah penyalahgunaan rumus Bab 4D pada soal Bab 9 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tertipu oleh kebetulan numerik pada $N=60$ sehingga menyimpulkan rumus simetris selalu benar.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan hitung KPK dan batas inklusif-eksklusif</h3></summary>

  <p><strong>Catatan:</strong> Mengulas dua jebakan teknis paling lazim pada soal bilangan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pasangan saling prima dari tidak saling prima serta mengoreksi selisih batas interval $[a, b]$.</p>
  <h4>Poin bahasan</h4><p>Jebakan $\lfloor N/(d_1 d_2)\rfloor$ saat $\operatorname{fpb}(d_1,d_2) > 1$; jebakan batas bawah $\lfloor a/d \rfloor$ saat $d \mid a$; jebakan $u_i$ vs $u_i+1$ (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>$\operatorname{kpk}(a,b) = \frac{ab}{\operatorname{fpb}(a,b)}$ untuk $a,b \in \mathbb{Z}^+$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tulis faktorisasi prima singkat dari setiap pembagi sebelum menghitung KPK kelompok; untuk selang $[a,b]$, selalu tuliskan $a-1$ secara eksplisit di dalam tanda lantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung kelipatan 6 dan 10 di $[1, 100]$: memakai $6\times 10=60$ memberi $1$ (salah!), seharusnya $\operatorname{kpk}(6,10)=30$ memberi $3$. Untuk selang $[20, 60]$ kelipatan 5: $\lfloor 60/5\rfloor - \lfloor 20/5\rfloor = 8$ (salah!), seharusnya $12 - \lfloor 19/5\rfloor = 12 - 3 = 9$. Latihan: koreksi hitungan kelipatan 4 dan 6 di $[12, 48]$ (jawab: $c_4=10, c_6=7, c_{12}=4$, gabungan $=13$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aritmetika modular lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengunci ketelitian teknis dari Bab 9A, 9D, dan 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\operatorname{kpk}(a,b,c) = abc/\operatorname{fpb}(a,b,c)$ untuk 3 bilangan — rumus itu TIDAK berlaku umum!</p>
  </details>

  <details>
  <summary><h3>D. Mencampurkan arti tepat r, minimal r, dan irisan S_r</h3></summary>

  <p><strong>Catatan:</strong> Mencegah kekeliruan semantik ketika membaca bunyi soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kalimat alami menjadi simbol $E_r$, $L_r$, atau $S_r$ tanpa ambigu.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan kalimat kunci: "tepat dua" ($E_2$), "sedikitnya dua" ($L_2$), "jumlah berpasangan" ($S_2$); uji silang dengan satu elemen contoh (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_2 \le L_2 \le S_2$ selalu berlaku karena $S_2 = E_2 + 3E_3 + \dots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu objek uji yang memiliki semua sifat ($m=n$). Tanyakan: apakah soal ingin objek ini dihitung 0 kali ($E_2$), 1 kali ($L_2$), atau $\binom{n}{2}$ kali ($S_2$)?</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seorang siswa mengikuti 3 klub sekaligus, ia tidak dihitung pada "tepat 2 klub" ($E_2$), dihitung 1 kali pada "minimal 2 klub" ($L_2$), dan dihitung 3 kali pada jumlah irisan pasangan ($S_2$). Latihan: tentukan simbol yang tepat untuk pertanyaan "berapa banyak orang yang menguasai sedikitnya dua bahasa?" (jawab: $L_2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup terjemahan kueri bahasa alami berbantuan NLP.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara tajam seluruh materi Bab 3D dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil $S_2 = |A\cap B|+|A\cap C|+|B\cap C|$ sudah menjawab pertanyaan "minimal dua kategori".</p>
  </details>

  <details>
  <summary><h3>E. Protokol audit 4-langkah sebelum mengunci jawaban</h3></summary>

  <p><strong>Catatan:</strong> Membakukan kebiasaan pemeriksaan akhir untuk setiap penyelesaian inklusi-eksklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan empat cek cepat secara berurutan guna menangkap mayoritas kesalahan hitung.</p>
  <h4>Poin bahasan</h4><p>(1) Uji kasus kecil manual; (2) Cek paritas tanda tiap $k$; (3) Cek batas $0 \le \text{hasil} \le |U|$; (4) Cek identitas $\sum E_r = |U|$ atau metode alternatif (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa audit: Kasus Kecil, Paritas, Rentang $[0, |U|]$, dan Verifikasi Independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengakhiri perhitungan hanya karena angka terakhir terlihat rapi. Jalankan minimal cek rentang $[0, |U|]$ dan uji satu nilai parameter kecil (seperti $L=2$ atau $N=12$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rumus kata sandi Subbab 14C ($62^L - 2\cdot 36^L - 52^L + 2\cdot 26^L + 10^L$), uji $L=1$ memberi $62 - 72 - 52 + 52 + 10 = 0$ dan $L=2$ memberi $0$, membuktikan rumus sangat mungkin bebas salah tanda. Latihan: jalankan protokol 4-langkah pada rumus $\operatorname{Sur}(m,2) = 2^m - 2$ untuk $m=1,2,3$.</p>
  <h4>Batas Cakupan</h4><p>Protokol ini meningkatkan keyakinan praktis namun tidak menggantikan pembuktian formal untuk $n$ umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kendali mutu sebelum melangkah ke sintesis di Bab 17–19.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek $L=1$ atau $m=1$ saat sebenarnya salah satu salah tanda langsung terlihat bernilai negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi Transformasi dan Reduksi Simetri</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara menyederhanakan masalah inklusi-eksklusi yang tampak rumit menjadi lebih kecil melalui partisi, pengelompokan, dan pembalikan penjumlahan.</p>

  <details>
  <summary><h3>A. Pengelompokan sifat setara (simetri parsial)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan simetri lokal ketika tidak seluruh sifat identik, melainkan terbagi menjadi dua atau tiga kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $S_k$ menggunakan penjumlahan ganda atas banyak sifat terpilih dari tiap kelas.</p>
  <h4>Poin bahasan</h4><p>Pembagian himpunan sifat $P = G_1 \sqcup G_2$ dengan $|G_1|=a, |G_2|=b$; penjumlahan $\sum_{i,j} \binom{a}{i}\binom{b}{j} f(i,j)$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$i$ banyak sifat dipilih dari kelas $G_1$; $j$ banyak sifat dipilih dari kelas $G_2$; tanda $(-1)^{i+j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ukuran irisan sebagai fungsi $f(i,j)$ saja. Kelompokkan semua subset berpasangan $(i,j)$ untuk menghindari enumerasi $2^{a+b}$ suku secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga huruf kecil dan dua digit dengan kata sandi panjang 4 (kategori terpisah): misal kelas 1 memiliki 2 kategori berukuran $10$, kelas 2 memiliki 1 kategori berukuran $20$. Daripada 7 suku manual, evaluasi $\sum_{i=0}^2 \sum_{j=0}^1 (-1)^{i+j} \binom{2}{i}\binom{1}{j} (40-10i-20j)^4$. Latihan: jabarkan keenam suku pada penjumlahan tersebut (jawab: $40^4 - 2\cdot 30^4 - 20^4 + 20^4 + 2\cdot 10^4 - 0$).</p>
  <h4>Batas Cakupan</h4><p>Simetri parsial tingkat tinggi (aksi grup dan Lemma Burnside) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan gagasan Bab 4D dengan situasi nyata Bab 11C dan 14C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $\binom{a}{i}$ dengan tanda $(-1)^i$ saja tanpa menyertakan faktor $(-1)^j$ dari kelas kedua.</p>
  </details>

  <details>
  <summary><h3>B. Partisi kasus untuk membebaskan variabel pengganggu</h3></summary>

  <p><strong>Catatan:</strong> Memecah masalah berdasarkan satu kendala sulit agar sisa submasalah bersifat simetris atau bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih satu sifat dominan untuk dipisahkan lewat aturan kasus sebelum menerapkan PIE pada sisanya.</p>
  <h4>Poin bahasan</h4><p>Penerapan hukum $|U| = |A_1| + |A_1^c|$; pengurangan dimensi sifat dari $n$ menjadi $n-1$; kasus satu pembagi sangat besar pada bilangan bulat (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat dominan $P^*$: sifat yang bila dipecah kasusnya menghilangkan tumpang tindih terburuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $P^*$ (misal variabel dengan batas atas terketat atau huruf wajib berposisi khusus). Hitung jumlah solusi valid pada kasus $P^*$ dan pada kasus $\bar{P}^*$ secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Cari solusi $x_1+x_2+x_3+x_4=10$ dengan $0 \le x_1 \le 1$ dan $0 \le x_2,x_3,x_4 \le 4$. Pecah $x_1 \in \{0, 1\}$: untuk $x_1=0$, sisa $x_2+x_3+x_4=10$ ($M-C=2 \implies \binom{4}{2}=6$); untuk $x_1=1$, sisa $9$ ($M-C=3 \implies \binom{5}{2}=10$). Total $=16$. Latihan: verifikasi hasil $16$ dengan membandingkan ekspansi PIE langsung.</p>
  <h4>Batas Cakupan</h4><p>Partisi efektif bila sifat dominan hanya memiliki 2–4 nilai; jika terlalu banyak, justru memperpanjang kerja.</p>
  <h4>Keterkaitan</h4><p>Memadukan refleksi Bab 11E dengan strategi pemisahan kasus.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi bahwa kasus-kasus partisi benar-benar saling lepas dan mencakup semua kemungkinan.</p>
  </details>

  <details>
  <summary><h3>C. Pembalikan urutan penjumlahan (double counting)</h3></summary>

  <p><strong>Catatan:</strong> Menukar urutan sigma antara elemen dan himpunan untuk mendapatkan identitas kombinatorika yang ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menukar $\sum_{I} \sum_{x \in A_I}$ menjadi $\sum_{x} \sum_{I \subseteq S(x)}$ untuk menyederhanakan perhitungan.</p>
  <h4>Poin bahasan</h4><p>Prinsip penjumlahan ganda berhingga; aplikasi untuk menghitung jumlah total pasangan atau rata-rata cacah sifat (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>$S(x) = \{i \in [n] : x \in A_i\}$ himpunan sifat yang dimiliki $x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis masalah dalam jumlah ganda atas $(x, I)$. Tukar posisi sigma agar penjumlahan bagian dalam menjadi $\sum_{I \subseteq S(x)} (-1)^{|I|}$ atau identitas binomial standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menjumlahkan $|A_i|$ untuk semua $i$ sama dengan menjumlahkan $|S(x)|$ untuk semua $x$: inilah asal $S_1 = \sum r E_r$. Secara umum $S_k = \sum_x \binom{|S(x)|}{k} = \sum_r \binom{r}{k} E_r$. Latihan: hitung total $S_1$ dan $S_2$ dari 3 elemen dengan $|S(x)| = 2, 3, 1$ (jawab: $S_1=6, S_2=1+3+0=4$).</p>
  <h4>Batas Cakupan</h4><p>Pertukaran urutan hanya otomatis sah untuk penjumlahan berhingga (tanpa memerlukan teorema Fubini-Tonelli).</p>
  <h4>Keterkaitan</h4><p>Mendasari bukti Bab 5B dan jembatan ke inversi poset di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Salah memindahkan batas indeks dalam saat batas tersebut bergantung pada indeks luar.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari ekspansi PIE lewat substitusi ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Mengenali soal yang tampak seperti inklusi-eksklusi padahal memiliki solusi bijektif satu langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan soal yang benar-benar memerlukan PIE dari soal yang cukup diselesaikan dengan komplemen tunggal atau bijeksi.</p>
  <h4>Poin bahasan</h4><p>Pengecekan apakah syarat membentuk irisan kosong atau berstruktur pohon; contoh "tidak semua" ($|U|-|\bigcap A_i|$); refleksi kapasitas total (Rosen, 2019, Bab 8.6).</p>
  <h4>Definisi &amp; notasi</h4><p>Heuristik efisiensi: cek dulu apakah ada solusi $\le 3$ operasi sebelum membuka sigma $S_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menulis $S_k$, tanyakan: (1) apakah ini sekadar "tidak semua"? (2) apakah ini $M-C$ kecil pada *stars-and-bars*? (3) apakah himpunan saling lepas?</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung bilangan di $[1, 1000]$ yang tidak habis dibagi 10 sekaligus 15 — ini cukup $1000 - \lfloor 1000/30 \rfloor = 967$, bukan PIE panjang. Latihan: pilih cara tercepat menghitung solusi $x_1+x_2+x_3+x_4=20$ dengan $0 \le x_i \le 5$ (jawab: refleksi $M-C=0$, hasil $1$).</p>
  <h4>Batas Cakupan</h4><p>Bersifat panduan heuristik strategis; tidak menggantikan verifikasi ketepatan jawaban.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan metode Bab 13E dan protokol Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan PIE empat suku secara otomatis setiap kali melihat kata "tidak" tanpa membaca kuantifikatornya.</p>
  </details>

  <details>
  <summary><h3>E. Peta keputusan pemilihan metode penghitungan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh jalur penyelesaian dari identifikasi struktur soal hingga pemilihan alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan peta alur keputusan untuk mengarahkan setiap soal penghitungan ke metode yang paling hemat dan akurat.</p>
  <h4>Poin bahasan</h4><p>Cabang keputusan: saling lepas? → penjumlahan; batas atas seragam? → PIE simetris; objek berbeda ke kotak berbeda? → Surjektif; pola lokal berulang? → rekurensi; $S_k$ tinggi tak terhitung? → Bonferroni (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik 4 atribut soal: ukuran $n$, tingkat simetri, tipe batasan, target (eksak vs batas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti alur: (1) definisikan $U$; (2) cek apakah komplemen atau refleksi menyederhanakan; (3) cek simetri penuh/parsial; (4) pilih PIE eksak, Bonferroni, atau metode non-PIE.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada soal "cacah bilangan 1–500 tidak habis dibagi 2, 3, 7, 11", $n=4$ asimetris kecil $\implies$ PIE penuh 15 suku. Pada soal "taksiran dengan hanya data $S_1, S_2$" $\implies$ Bonferroni Bab 15. Latihan: petakan jalur untuk "6 dadu jumlah 25" (jawab: geser + PIE simetris Bab 11D).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi pemrograman dinamis penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup blok strategi Bab 17 sebelum memasuki landasan teoretis akhir Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung mulai menghitung sebelum menetapkan definisi semesta $U$ dan memetakan simetri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Pengantar Inversi Binomial dan Jembatan ke Möbius</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengangkat prinsip inklusi-eksklusi ke sudut pandang aljabar yang lebih tinggi: sebagai inversi pada himpunan kuasa dan bentuk khusus inversi Möbius.</p>

  <details>
  <summary><h3>A. Inklusi-eksklusi sebagai inversi pada himpunan kuasa</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan hubungan bolak-balik antara fungsi $f(A)$ (tepat $A$) dan $g(A)$ (memuat $A$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kedua arah transformasi $g(A) = \sum_{B \supseteq A} f(B) \iff f(A) = \sum_{B \supseteq A} (-1)^{|B|-|A|} g(B)$.</p>
  <h4>Poin bahasan</h4><p>Definisi $f(A)$ dan $g(A)$ pada $2^{[n]}$; pembuktian dengan pertukaran urutan sigma dan identitas $\sum (-1)^{|C|}=0$; pemulihan bentuk komplemen saat $A = \emptyset$ (Stanley, 2012, Bab 2.1).</p>
  <h4>Definisi &amp; notasi</h4><p>$2^{[n]}$ adalah himpunan kuasa dari $[n]$; $f, g : 2^{[n]} \to \mathbb{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $g(B) = \sum_{D \supseteq B} f(D)$ ke ruas kanan: diperoleh $\sum_{D \supseteq A} f(D) \sum_{A \subseteq B \subseteq D} (-1)^{|B|-|A|}$. Jumlah dalam bernilai $1$ bila $D=A$ dan $0$ bila $D \supsetneq A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $n=2$ dengan $f(\{1,2\})=3, f(\{1\})=4, f(\{2\})=5, f(\emptyset)=2$: diperoleh $g(\{1,2\})=3, g(\{1\})=7, g(\{2\})=8, g(\emptyset)=14$. Balikkan untuk $A=\emptyset$: $14 - 7 - 8 + 3 = 2 = f(\emptyset)$. Latihan: pulihkan $f(\{1\})$ dari tabel $g$ tersebut (jawab: $7-3=4$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada aljabar himpunan kuasa $(2^{[n]}, \subseteq)$; aljabar insidensi poset umum ada di Stanley Bab 3.7.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa seluruh rumus Bab 4, 6, dan 7 adalah manifestasi satu teorema inversi.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda eksponen dengan menulis $(-1)^{|B|}$ alih-alih $(-1)^{|B|-|A|}$ saat $A \neq \emptyset$.</p>
  </details>

  <details>
  <summary><h3>B. Bentuk khusus inversi binomial</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan teorema inversi binomial ketika $f(A)$ dan $g(A)$ hanya bergantung pada kardinalitas $|A|$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pasangan inversi $g(k) = \sum_{j=0}^k \binom{k}{j} f(j) \iff f(n) = \sum_{k=0}^n (-1)^{n-k} \binom{n}{k} g(k)$.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari Subbab 18A dengan asumsi simetri ukuran; kaitan langsung dengan rumus $S(m,n)$ dan $\operatorname{Sur}(m,n)$ (van Lint & Wilson, 2001, Bab 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Inversi binomial: transformasi linear segitiga bawah dengan matriks $\binom{n}{k}$ dan invers $(-1)^{n-k}\binom{n}{k}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan sebuah rumus eksplisit $f(n)$, cukup buktikan identitas maju yang jauh lebih mudah $g(k) = \sum_{j=0}^k \binom{k}{j} f(j)$, lalu terapkan inversi binomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui jumlah semua fungsi $n^m = \sum_{j=0}^n \binom{n}{j} \operatorname{Sur}(m,j)$ (dikelompokkan menurut ukuran citra $j$). Dengan inversi binomial langsung diperoleh $\operatorname{Sur}(m,n) = \sum_{k=0}^n (-1)^{n-k} \binom{n}{k} k^m$! Latihan: cocokkan rumus ini dengan Bab 12B via substitusi $k \to n-k$.</p>
  <h4>Batas Cakupan</h4><p>Inversi binomial dengan parameter $q$ ($q$-analog) tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara elegan rumus surjektif Bab 12B ke kerangka inversi Bab 18A.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan indeks sehingga memakai $\binom{k}{n}$ alih-alih $\binom{n}{k}$.</p>
  </details>

  <details>
  <summary><h3>C. Dualitas versi subset g(A) = sum_{B subseteq A} f(B)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan pasangan inversi arah sebaliknya (jumlah atas subset, bukan superset).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan inversi atas superset (PIE klasik) dari inversi atas subset.</p>
  <h4>Poin bahasan</h4><p>Rumus $f(A) = \sum_{B \subseteq A} (-1)^{|A|-|B|} g(B)$; kesetaraan melalui komplemen $A \mapsto [n]\setminus A$; ilustrasi matriks kecil $4\times 4$ untuk $n=2$ (Stanley, 2012, Bab 3.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks zeta $Z$ pada $2^{[n]}$ memiliki entri $1$ jika $B \subseteq A$ dan $0$ lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika diketahui jumlah akumulatif dari bawah $g(A) = \sum_{B \subseteq A} f(B)$, inversinya mengambil tanda $(-1)^{|A|-|B|}$. Untuk $n=2$, $f(\{1,2\}) = g(\{1,2\}) - g(\{1\}) - g(\{2\}) + g(\emptyset)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil $g(S) = |\{x \in U : \text{sifat } x \subseteq S\}|$ (semua sifat $x$ termuat di $S$). Maka $f(S)$ menghitung elemen yang himpunan sifatnya tepat $S$. Untuk $S=\{1,2\}$ dengan $g(\{1,2\})=20, g(\{1\})=9, g(\{2\})=11, g(\emptyset)=4$: $f(\{1,2\}) = 20-9-11+4=4$. Latihan: hitung $f(\{1\})$ (jawab: $5$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi contoh ilustratif $n=2, 3$; implementasi komputasi cepat (SOS DP) ada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 18A dan memperlihatkan struktur dualitas lengkap pada $2^{[n]}$.</p>
  <h4>Kesalahan umum</h4><p>Mencampur arah inklusi ($B \subseteq A$ pada definisi $g$, namun $B \supseteq A$ pada rumus inversi).</p>
  </details>

  <details>
  <summary><h3>D. Pengantar fungsi Möbius pada pembagi bilangan bulat</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa inklusi-eksklusi dan inversi bilangan bulat memakai prinsip yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengenal definisi dasar fungsi Möbius $\mu(d)$ dan kaitan langsungnya dengan $(-1)^k$ pada faktor prima berbeda.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mu(1)=1$, $\mu(p_1\cdots p_k)=(-1)^k$, dan $\mu(d)=0$ bila $d$ habis dibagi kuadrat prima; identitas $\sum_{d \mid n} \mu(d) = [n=1]$ (Stanley, 2012, Bab 3.7).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi Möbius $\mu(d)$ untuk bilangan bulat positif $d$; notasi kurung Iverson $[n=1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa jika $n = p_1\cdots p_k$ bebas kuadrat, pembaginya tepat berkorespondensi dengan subset dari $\{p_1,\dots,p_k\}$, dan $\mu(d) = (-1)^{|I|}$ persis sama dengan tanda inklusi-eksklusi!</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $\sum_{d \mid 12} \mu(d)$: pembagi $12$ adalah $1,2,3,4,6,12$ dengan nilai $\mu$: $1, -1, -1, 0, 1, 0$; jumlahnya $0$. Terapkan inversi Möbius pada $\sum_{d\mid n}\varphi(d)=n$: $\varphi(12) = \sum_{d\mid 12} \mu(d) \frac{12}{d} = 1(12) - 1(6) - 1(4) + 1(2) = 4$. Latihan: hitung $\varphi(10)$ lewat rumus Möbius (jawab: $10 - 5 - 2 + 1 = 4$).</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap teorema inversi Möbius pada poset lokal berhingga diserahkan ke mata kuliah Kombinatorika Lanjut / Teori Bilangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konseptual Bab 10E (identitas Gauss) dengan Bab 18A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menetapkan $\mu(d)=0$ untuk pembagi yang mengandung kuadrat prima seperti $4$ atau $9$.</p>
  </details>

  <details>
  <summary><h3>E. Batas serah terima ke aljabar insidensi dan teori poset</h3></summary>

  <p><strong>Catatan:</strong> Merangkum posisi prinsip inklusi-eksklusi dalam peta besar kombinatorika modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa prinsip inklusi-eksklusi adalah kasus istimewa pada kisi Boolean $B_n$ dan tahu sumber rujukan untuk pendalaman lanjutan.</p>
  <h4>Poin bahasan</h4><p>Peta evolusi: Diagram Venn $\to$ PIE $n$ himpunan $\to$ Formula Saringan $\to$ Inversi Himpunan Kuasa $\to$ Inversi Möbius pada Poset (van Lint & Wilson, 2001, Bab 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Kisi Boolean $B_n = (2^{[n]}, \subseteq)$ dengan fungsi Möbius $\mu(B, A) = (-1)^{|A|-|B|}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan dari kisi Boolean $B_n$ ke poset hingga $(P, \le)$: (1) definisikan fungsi batas $\mu(x,x)=1$ dan rekursi $\mu(x,y)=-\sum_{x \le z \lt y} \mu(x,z)$ untuk $x \lt y$; (2) jika $g(y)=\sum_{x \le y} f(x)$, maka inversi Möbius memulihkan $f(y)=\sum_{x \le y} \mu(x,y) g(x)$; (3) periksa bahwa $B_n$ adalah kasus khusus dengan $\mu(B,A)=(-1)^{|A|-|B|}$, sedangkan kisi pembagi $D_n$ memakai $\mu(n/d)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan ringkas: pada kisi Boolean $B_n$, pembatalan mengikuti $(-1)^{|A|-|B|}$; pada kisi pembagi $D_n$, pembatalan mengikuti $\mu(a/b)$; pada kisi partisi $\Pi_n$, ia melahirkan rumus partisi Bell dan Stirling. Latihan: verifikasi inversi Möbius pada kisi pembagi $D_6=\{1,2,3,6\}$ untuk $f(n)=n$ dengan $g(n)=\sum_{d \mid n} d$ (jawab: $g(1)=1, g(2)=3, g(3)=4, g(6)=12$; sehingga $f(6)=\mu(1)g(6)+\mu(2)g(3)+\mu(3)g(2)+\mu(6)g(1)=12-4-3+1=6$).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; tidak menuntut pembuktian sifat kisi distributif atau topologi order complex.</p>
  <h4>Keterkaitan</h4><p>Menutup pengembangan teoretis buku sebelum studi kasus sintesis di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi Möbius pada sembarang poset selalu hanya bernilai $\{-1, 0, 1\}$, padahal pada kisi partisi nilainya bisa membesar seperti $(-1)^{k-1}(k-1)!$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Studi Kasus Sintesis dan Verifikasi Komputasional</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan seluruh teknik dari Bab 1–18 melalui studi kasus pendataan multi-atribut nyata serta metode verifikasi komputasional sederhana.</p>

  <details>
  <summary><h3>A. Dekonstruksi studi kasus pendataan ganda multi-atribut</h3></summary>

  <p><strong>Catatan:</strong> Membedah laporan data bersilang dengan empat atribut yang memuat data ringkasan parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan narasi laporan operasional ke dalam himpunan indeks, nilai $S_k$, dan daftar target yang dicari.</p>
  <h4>Poin bahasan</h4><p>Identifikasi semesta $U$; pemetaan 4 atribut layanan/fitur ke $A_1, A_2, A_3, A_4$; verifikasi kelengkapan 15 suku atau batas Bonferroni bila ada data hilang (Rosen, 2019, Bab 8.5).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor laporan $S = (S_0, S_1, S_2, S_3, S_4)$ dan target $(E_0, E_1, E_2, E_3, E_4)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat $|U|=S_0$; (2) susun tabel seluruh irisan tunggal, pasangan, triplet, dan kuartet; (3) periksa konsistensi monoton $A_I \supseteq A_J$ bila $I \subseteq J$.</p>
  <h4>Contoh &amp; latihan</h4><p>Platform edukasi dengan $S_0=500$ peserta memantau 4 modul (A, B, C, D). Data agregat memberi $S_1=920, S_2=610, S_3=180, S_4=25$. Target: jumlah peserta yang belum membuka modul apa pun ($E_0$) dan yang hanya membuka tepat satu modul ($E_1$). Latihan: susun daftar seluruh 15 kombinasi indeks yang diperlukan untuk memverifikasi nilai $S_1$–$S_4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup data agregat deterministik; tidak mencakup deduplikasi probabilistik atau *record linkage* berbasis machine learning.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keterampilan pemodelan Bab 1–4 dan Bab 6 ke satu kasus utuh.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan laporan pengguna aktif mingguan dengan pengguna unik kumulatif sehingga definisi $U$ bergeser.</p>
  </details>

  <details>
  <summary><h3>B. Rekonstruksi distribusi E_r dan pemeriksaan konsistensi</h3></summary>

  <p><strong>Catatan:</strong> Menghitung distribusi lengkap dan membuktikan apakah laporan data bebas kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung seluruh $E_0, \dots, E_4$ dan memeriksa identitas $\sum E_r = S_0$ serta $\sum r E_r = S_1$.</p>
  <h4>Poin bahasan</h4><p>Substitusi berurutan ke rumus saringan Bab 7B; cek non-negativitas tiap $E_r$; cek $\sum E_r = 500$ dan $\sum r E_r = 920$ (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem cek silang: $E_r \ge 0$ untuk semua $r$, $\sum_{r=0}^n E_r = S_0$, $\sum_{r=0}^n r E_r = S_1$, $\sum_{r=0}^n \binom{r}{2} E_r = S_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dari atas ke bawah: $E_4=S_4$, $E_3=S_3-4S_4$, $E_2=S_2-3S_3+6S_4$, $E_1=S_1-2S_2+3S_3-4S_4$, $E_0=S_0-S_1+S_2-S_3+S_4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data Subbab 19A ($S_0=500, S_1=920, S_2=610, S_3=180, S_4=25$): $E_4=25$; $E_3=180-100=80$; $E_2=610-540+150=220$; $E_1=920-1220+540-100=140$; $E_0=500-920+610-180+25=35$. Cek: $35+140+220+80+25=500$; $\sum r E_r = 140+440+240+100=920$! Latihan: hitung berapa peserta yang aktif di minimal 3 modul ($L_3$) (jawab: $105$).</p>
  <h4>Batas Cakupan</h4><p>Distribusi $E_r$ yang valid merupakan syarat perlu; konsistensi penuh juga memerlukan cek non-negativitas setiap dari 16 wilayah atomik jika angka per-himpunan tersedia.</p>
  <h4>Keterkaitan</h4><p>Menerapkan formula Bab 7 dan protokol audit Bab 16 dalam skala penuh.</p>
  <h4>Kesalahan umum</h4><p>Tidak melakukan pengecekan $\sum \binom{r}{2} E_r = S_2$ padahal uji tersebut dapat segera mendeteksi galat aritmetika.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi batas Bonferroni bila data irisan tinggi hilang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara mengambil keputusan aman ketika data $S_3$ dan $S_4$ tidak tercatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rentang pasti bagi $|\bigcup A_i|$ dan $E_0$ hanya dari informasi parsial $S_0, S_1, S_2$.</p>
  <h4>Poin bahasan</h4><p>Penerapan batas bawah $T_2 = S_1 - S_2$ dan batas atas efektif; perhitungan lebar interval ketidakpastian; evaluasi apakah informasi cukup untuk keputusan bisnis (Aigner, 2007, Bab 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval valid: $[\max(0, T_2), \min(S_0, T_1)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika hanya $S_0, S_1, S_2$ diketahui, tulis $E_0 \le S_0 - S_1 + S_2$ (batas atas $C_2$). Bandingkan lebar interval terhadap ukuran semesta.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal pada kasus Subbab 19A, laporan $S_3, S_4$ hilang sehingga hanya ada $S_0=500, S_1=920, S_2=610$. Maka gabungan $\ge 920-610=310$ dan $\le 500$, sementara $E_0 \le 500-920+610=190$. Bandingkan dengan nilai eksak $E_0=35$: batas tetap benar meski lebar karena $S_3$ cukup besar ($180$). Latihan: tambahkan informasi $S_3=180$ untuk melihat penyempitan batas atas gabungan (jawab: $T_3=490$, sehingga $E_0 \ge 10$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai asumsi statistik independen untuk menebak $S_3$ karena bukan fakta deterministik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konkret Bab 15 ke situasi ketidaklengkapan data operasional.</p>
  <h4>Kesalahan umum</h4><p>Mengira estimasi $S_0 - S_1 + S_2$ mendekati nilai eksak saat irisan tiga ($S_3$) masih cukup besar.</p>
  </details>

  <details>
  <summary><h3>D. Pseudokode bitmask O(n·2ⁿ) untuk evaluasi otomatis</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan implementasi komputasional bersih untuk menghitung inklusi-eksklusi dengan bitmask.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menelusuri pseudokode berbasis bitmask guna mengevaluasi suku $S_k$ untuk $n \le 20$ secara otomatis.</p>
  <h4>Poin bahasan</h4><p>Representasi subset $I \subseteq [n]$ sebagai bilangan bulat `mask` dari $1$ hingga $2^n - 1$; penghitungan paritas `popcount(mask)`; evaluasi fungsi `hitung_irisan(mask)` (Graham, Knuth, & Patashnik, 1994, Bab 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi bit: `mask & (1 &lt;&lt; i)` menguji apakah sifat ke-$i$ aktif; `popcount(mask)` menghitung $|I|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Iterasi `mask = 1..(1&lt;&lt;n)-1`: kumpulkan sifat aktif, hitung ukuran irisan `c = hitung_irisan(mask)`. Jika `popcount(mask)` ganjil, tambahkan `c` ke `hasil`; jika genap, kurangkan `c` dari `hasil`.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pseudokode pada bilangan $[1, 150]$ dengan `pembagi = [2, 5, 7]`: `mask=1` ($\{2\}$, +75), `mask=2` ($\{5\}$, +30), `mask=3` ($\{2,5\}$, -15), `mask=4` ($\{7\}$, +21), `mask=5` ($\{2,7\}$, -10), `mask=6` ($\{5,7\}$, -4), `mask=7` ($\{2,5,7\}$, +2). Hasil $= 99$. Latihan: telusuri `mask = 1..3` untuk `pembagi = [4, 6]` pada $[1, 50]$ (jawab: $12+8-4=16$).</p>
  <h4>Batas Cakupan</h4><p>Untuk $n > 20$, biaya $O(n \cdot 2^n)$ menjadi lambat; optimasi algoritma tingkat lanjut diserahkan ke bidang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan praktis bagi pembaca yang ingin menguji hasil hitungan manual dari Bab 9–14.</p>
  <h4>Kesalahan umum</h4><p>Salah menginisialisasi `hasil` atau lupa mengonversi `popcount` genap menjadi pengurangan pada rumus gabungan.</p>
  </details>

  <details>
  <summary><h3>E. Rangkuman capaian buku dan jembatan menuju Buku 10 (Derangemen)</h3></summary>

  <p><strong>Catatan:</strong> Menutup buku dengan merangkum seluruh peta konsep dan menyerahkan aplikasi lanjutan ke buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas kompetensi buku ini dan mengidentifikasi prasyarat yang siap dibawa ke Buku 10.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa penguasaan: rumus 2–$n$ himpunan, 4 bukti formal, bentuk komplemen, $E_r$ dan $L_r$, pembobotan, keterbagian & Euler, *stars-and-bars*, surjektif & Stirling, Bonferroni, inversi binomial/Möbius; prasyarat langsung untuk derangemen di Buku 10 (Brualdi, 2010, Bab 6.1).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta serah terima: Logika Matematika Buku 23 (aksioma himpunan), Probabilitas Buku 03 (peluang kejadian gabungan), Buku 10 (derangemen, polinomial benteng, dan masalah *ménages*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tiga pertanyaan kesiapan sebelum beralih ke Buku 10: (1) dapatkah Anda menurunkan $E_0 = \sum (-1)^k S_k$? (2) dapatkah Anda menyederhanakan kasus simetris dengan $\binom{n}{k} a_k$? (3) dapatkah Anda memeriksa kasus batas $n=1,2,3$?</p>
  <h4>Contoh &amp; latihan</h4><p>Pratinjau satu baris (bukan pembahasan penuh) ke Buku 10: jika $A_i$ adalah permutasi dengan elemen $i$ tetap di posisinya, maka $a_k = (n-k)!$ dan formula Bab 4D langsung melahirkan rumus derangemen $D_n = n!\sum_{k=0}^n (-1)^k/k!$. Pembuktian sifat, rekurensi, dan perluasan *ménages* seluruhnya berada di Buku 10. Latihan: evaluasi rumus tersebut secara cepat hanya untuk $n=3$ dan cocokkan dengan daftar permutasi tanpa titik tetap (jawab: $D_3=2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengembangkan teori derangemen, polinomial benteng, ataupun aplikasi kombinatorial lanjut yang menjadi ruang resmi Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi simpul akhir Buku 09 sekaligus pintu masuk terstruktur menuju Buku 10 dalam rumpun 02. Identitas dan Penghitungan Lanjut.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penguasaan rumus $S_k$ sudah cukup tanpa berlatih menguji batas cakupan dan memverifikasi tiap asumsi sifat.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Aigner, M. (2007). <em>A Course in Enumeration</em> (Graduate Texts in Mathematics 238). Springer.</li>
  <li>Brualdi, R. A. (2010). <em>Introductory Combinatorics</em> (5th ed.). Pearson Education. ISBN 978-0-13-602040-0.</li>
  <li>Comtet, L. (1974). <em>Advanced Combinatorics: The Art of Finite and Infinite Expansions</em>. D. Reidel Publishing Company.</li>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics: A Foundation for Computer Science</em> (2nd ed.). Addison-Wesley. ISBN 0-201-55802-5.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>Stanley, R. P. (2012). <em>Enumerative Combinatorics, Volume 1</em> (2nd ed., Cambridge Studies in Advanced Mathematics 49). Cambridge University Press. ISBN 978-1-107-60262-5.</li>
  <li>van Lint, J. H., &amp; Wilson, R. M. (2001). <em>A Course in Combinatorics</em> (2nd ed.). Cambridge University Press. ISBN 978-0-521-00601-9. DOI: https://doi.org/10.1017/CBO9780511987045.</li>
</ol>
