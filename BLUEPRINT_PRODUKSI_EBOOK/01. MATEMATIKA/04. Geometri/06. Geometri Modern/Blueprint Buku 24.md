<h1>Geometri Fraktal dan Topologi Awal</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Buku "Geometri Fraktal dan Topologi Awal" menguraikan rangkaian 18 bab berikut: pola berulang dan keserupaan diri; kurva Koch dan panjangnya; segitiga Sierpinski; karpet dan spons Menger; dimensi fraktal; iterasi fungsi sederhana; himpunan Mandelbrot pengenalan; fraktal pada alam; cabang sungai dan pantai; pengertian ruang topologi; himpunan terbuka dan tertutup; kekontinuan secara topologi; homeomorfisme sederhana; permukaan dan genus; pita Mobius dan orientasi; teorema empat warna pengenalan; kajian kasus pola batik fraktal; serta proyek mini pohon fraktal — seluruhnya dibatasi pada judul bab tersebut. Buku-buku lain dalam kelompok 06. Geometri Modern yang sama — Buku 22 ("Geometri Non-Euclid Pengenalan") dan Buku 23 ("Geometri Projektif") — membahas pokoknya masing-masing dan tidak diulang di sini. Bahasan di luar daftar bab itu bukan bagian dari buku ini.</p>

<details>
<summary><h2>Bab 1: Pola berulang dan keserupaan diri</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memperkenalkan gagasan dasar geometri fraktal melalui pengamatan pola yang berulang pada berbagai skala pembesaran.</p>

  <details>
  <summary><h3>A. Bagian mirip dengan keseluruhan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagian mirip dengan keseluruhan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konsep keserupaan diri (self-similarity) pada bangun fraktal sederhana dan membedakannya dari bangun geometri Euclid biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keserupaan diri eksak dan statistik</li>
    <li>Perbedaan bangun Euclid halus dengan bangun fraktal berfragmen</li>
    <li>Identifikasi salinan mini di dalam keseluruhan bangun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu himpunan $F \subset \mathbb{R}^2$ disebut serupa-diri eksak bila $F = \bigcup_{i=1}^{N} w_i(F)$ dengan $w_i$ pemetaan kesebangunan kontraktif berfaktor skala $r_i \in (0,1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Amati bangun utuh pada iterasi $k=0$.</li>
    <li>2. Tandai $N$ bagian penyusun yang sebangun dengan bangun utuh.</li>
    <li>3. Hitung faktor skala $r_i$ sebagai nisbah panjang sisi bagian terhadap panjang sisi utuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang utama suatu himpunan Cantor $[0,1]$ terpecah menjadi $N=2$ ruas $[0, 1/3]$ dan $[2/3, 1]$, masing-masing berskala $r = 1/3$.</p>
  <p>Latihan: Tentukan nilai $N$ dan faktor skala $r$ pada salinan kisi $3 \times 3$ yang sudut-sudutnya dipertahankan.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada keserupaan diri geometris dasar tanpa analisis ukuran Hausdorff.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi konstruksi kurva Koch (Bab 2) dan segitiga Sierpinski (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap pola berulang periodik (seperti lantai keramik) adalah fraktal, padahal pola periodik tidak memiliki detail baru saat diperbesar terus-menerus.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Contoh pohon dan pakis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh pohon dan pakis dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis struktur bercabang pada tumbuhan seperti pohon dan daun pakis sebagai model keserupaan diri berhierarki.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur cabang utama dan ranting anak</li>
    <li>Pakis Barnsley sebagai contoh keserupaan diri afine</li>
    <li>Perbedaan jumlah iterasi alami (berhingga) dengan fraktal matematis (tak berhingga)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pohon biner simetris dengan rasio pemendekan $r \in (0, 1/\sqrt{2})$ dan sudut percabangan $\pm\theta$, panjang total cabang dari tingkat $0$ hingga $n$ adalah $L_n = L_0 \sum_{k=0}^{n} (2r)^k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tetapkan panjang batang awal $L_0$ dan rasio $r$.</li>
    <li>2. Pada setiap ujung cabang, buat dua cabang baru berpanjang $r L_k$ dengan sudut $+\theta$ dan $-\theta$.</li>
    <li>3. Hitung jumlah ujung cabang pada tingkat $k$ sebesar $2^k$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $L_0 = 10\text{ cm}$ dan $r = 0{,}5$, maka panjang cabang tingkat $1$ masing-masing $5\text{ cm}$, tingkat $2$ masing-masing $2{,}5\text{ cm}$, dan total panjang hingga tingkat $2$ adalah $10 + 10 + 10 = 30\text{ cm}$.</p>
  <p>Latihan: Hitung jumlah ranting pada tingkat ke-$4$ untuk pohon dengan $3$ cabang per simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas model geometris deterministik tanpa variasi stokastik pertumbuhan biologis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pengamatan alam di Bab 8 dan proyek akhir pohon fraktal di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan batas pertumbuhan biologis (yang berhenti pada tingkat sel) dengan limit iterasi tak hingga secara matematis.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Skala pembesaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan skala pembesaran dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh perubahan faktor pembesaran terhadap ukuran bagian dan kerapatan detail pada objek serupa-diri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan faktor skala $r$ dan faktor pembesaran $M = 1/r$</li>
    <li>Invariansi bentuk di bawah transformasi homothety</li>
    <li>Perhitungan jumlah salinan $N$ saat panjang diperbesar $M$ kali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu bangun serupa-diri diperbesar dengan faktor $M = 1/r$, maka jumlah salinan identik yang tampak pada ukuran semula memenuhi $N = M^D$ untuk dimensi keserupaan $D$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Ukur panjang rusuk bangun besar $L_{\text{besar}}$ dan salinan kecilnya $L_{\text{kecil}}$.</li>
    <li>2. Hitung faktor pembesaran $M = L_{\text{besar}} / L_{\text{kecil}}$.</li>
    <li>3. Cacah banyaknya salinan identik $N$ yang membentuk bangun utuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada persegi satuan yang dibagi menjadi $9$ persegi kecil bersisi $1/3$, faktor pembesaran adalah $M = 3$ dan banyaknya salinan adalah $N = 9 = 3^2$.</p>
  <p>Latihan: Bila suatu ruas dibagi menjadi $4$ salinan dengan faktor skala $r = 1/4$, berapa faktor pembesaran yang mengembalikan satu salinan ke ukuran awal?</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada faktor skala seragam (homotetik) sebelum membahas penskalaan afine.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan rumus logaritma dimensi fraktal pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara faktor skala kontraksi $r < 1$ dengan faktor pembesaran $M = 1/r > 1$.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa pola</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa pola dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah suatu gambar atau barisan bangun memenuhi syarat keserupaan diri dan aturan substitusi yang konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji konsistensi generator dan inisiator</li>
    <li>Verifikasi simetri pencerminan dan rotasi dalam pola</li>
    <li>Deteksi cacat substitusi pada gambar berulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan substitusi $S$ dikatakan konsisten pada tingkat $k$ apabila setiap segmen atau poligon aktif digantikan oleh citra serupa-diri dari generator $G$ dengan orientasi yang tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Identifikasi inisiator (bentuk tingkat $0$) dan generator (pola pengganti tingkat $1$).</li>
    <li>2. Periksa orientasi panah atau sudut setiap segmen pengganti.</li>
    <li>3. Pastikan tidak ada tumpang-tindih tak terduga atau segmen yang terlewat pada tingkat $k=2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kurva naga Heighway, segmen berganti arah kanan lalu kiri secara bergantian; membalik orientasi satu segmen merusak pola lipatan.</p>
  <p>Latihan: Periksa gambar tiga langkah suatu pola tangga dan tentukan apakah langkah ketiga mengikuti generator yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan dilakukan secara visual dan kombinatorial sederhana tanpa bukti konvergensi metrik Hausdorff.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi konstruksi pada Subbab 2.E dan 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah (orientasi) segmen saat menerapkan generator yang tidak simetris.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan menggambar dua tahap iterasi pertama dari bangun serupa-diri secara manual dengan penggaris dan busur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah menggambar tingkat $0$ (inisiator)</li>
    <li>Penerapan generator pada tingkat $1$ dan tingkat $2$</li>
    <li>Pengukuran panjang segmen hasil iterasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tingkat iterasi $k=2$, setiap segmen awal berpanjang $L_0$ terpecah menjadi $N^2$ segmen anak yang masing-masing berpanjang $r^2 L_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar inisiator dengan ukuran mudah dibagi (misalnya $9\text{ cm}$ atau $16\text{ cm}$).</li>
    <li>2. Bagi sesuai rasio $r$ untuk menggambar tingkat $1$.</li>
    <li>3. Ulangi prosedur yang sama pada setiap bagian tingkat $1$ untuk memperoleh tingkat $2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gambar ruas $L_0 = 9\text{ cm}$, hapus sepertiga tengah $[3,6]$ pada tingkat $1$ (sisa dua ruas $3\text{ cm}$), lalu hapus sepertiga tengah masing-masing pada tingkat $2$ sehingga tersisa $4$ ruas masing-masing $1\text{ cm}$.</p>
  <p>Latihan: Gambar dua tingkat percabangan huruf Y dengan panjang awal $8\text{ cm}$, rasio $r = 1/2$, dan sudut cabang $60^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi hingga $k=2$ agar mudah digambar tangan dengan ketelitian milimeter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan dasar sebelum menggambar kurva Koch tiga langkah pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih panjang awal $L_0$ yang tidak habis dibagi penyebut rasio $r$, sehingga gambar tingkat $2$ menjadi tidak presisi.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kurva Koch dan panjangnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji konstruksi kurva Koch klasik dan paradoks panjangnya yang tumbuh tanpa batas meski berada di daerah berhingga.</p>

  <details>
  <summary><h3>A. Membangun kurva bersegmen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan membangun kurva bersegmen dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi kurva Koch tahap demi tahap dari satu ruas garis lurus melalui penggantian sepertiga tengah dengan dua sisi segitiga sama sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisiator ruas garis berpanjang $L_0$</li>
    <li>Generator empat segmen berskala $r = 1/3$</li>
    <li>Sudut belok $+60^\circ$, $-120^\circ$, $+60^\circ$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap langkah $n \to n+1$, $1$ segmen berpanjang $s_n$ diganti oleh $4$ segmen berpanjang $s_{n+1} = \frac{1}{3} s_n$, sehingga banyak segmen adalah $N_n = 4^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Mulai dengan ruas lurus $AB$ berpanjang $L_0$.</li>
    <li>2. Bagi $AB$ menjadi tiga bagian sama panjang di titik $P$ dan $Q$.</li>
    <li>3. Bangun titik puncak $R$ ke luar membentuk segitiga sama sisi $PQR$, lalu hapus ruas $PQ$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L_0 = 9\text{ cm}$, langkah $1$ menghasilkan $4$ segmen masing-masing $3\text{ cm}$; langkah $2$ menghasilkan $16$ segmen masing-masing $1\text{ cm}$.</p>
  <p>Latihan: Tentukan banyaknya segmen dan panjang tiap segmen pada langkah ke-$3$ bila $L_0 = 27\text{ cm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kurva Koch standar bersudut $60^\circ$ di bidang Euclid.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep generator dari Bab 1 dan menjadi dasar perhitungan panjang pada Subbab 2.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan puncak segitiga sama sisi ke arah yang salah (masuk ke dalam pada sebagian segmen dan keluar pada sebagian lain).</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Panjang makin besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan panjang makin besar dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung deret panjang total kurva Koch pada iterasi ke-$n$ dan mengamati pertumbuhannya yang eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang total pada iterasi ke-$n$</li>
    <li>Faktor pengali panjang $4/3$ per iterasi</li>
    <li>Perbandingan rasio geometri $4/3 > 1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang total kurva Koch pada tahap $n$ memenuhi rumus $L_n = L_0 \left(\frac{4}{3}\right)^n$, karena $N_n = 4^n$ dan $s_n = L_0 \cdot 3^{-n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan panjang awal $L_0$ dan indeks iterasi $n$.</li>
    <li>2. Hitung $(4/3)^n$ secara bertahap.</li>
    <li>3. Kalikan dengan $L_0$ untuk mendapatkan panjang total $L_n$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $L_0 = 1\text{ m}$, $L_1 = \frac{4}{3}\text{ m} \approx 1{,}33\text{ m}$, $L_2 = \frac{16}{9}\text{ m} \approx 1{,}78\text{ m}$, dan $L_5 = \frac{1024}{243}\text{ m} \approx 4{,}21\text{ m}$.</p>
  <p>Latihan: Hitung nilai $n$ terkecil agar $L_n$ melebihi $3 L_0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung panjang kurva berhingga tahap $n$ sebelum mengambil limit.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung melandasi konsep keliling tak berhingga pada Subbab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira panjang berkurang karena tiap segmen menyusut sepertiganya, padahal jumlah segmen berlipat empat.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Keliling tak berhingga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan keliling tak berhingga dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa serpihan salju Koch (Koch snowflake) memiliki keliling tak berhingga namun membatasi luas daerah yang berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit panjang $\lim_{n\to\infty} L_n = \infty$</li>
    <li>Deret geometri luas tambahan serpihan salju Koch</li>
    <li>Paradoks keliling tak hingga dalam luas berhingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk serpihan salju Koch berawal segitiga sama sisi bersisi $a$ (luas awal $A_0 = \frac{\sqrt{3}}{4}a^2$), kelilingnya $\lim_{n\to\infty} 3a(4/3)^n = \infty$, sedangkan luas totalnya konvergen ke $A = A_0 \left(1 + \frac{3}{5}\right) = \frac{8}{5} A_0 = \frac{2\sqrt{3}}{5} a^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Hitung luas awal segitiga sama sisi $A_0$.</li>
    <li>2. Pada langkah $n \ge 1$, ada $3 \cdot 4^{n-1}$ segitiga baru masing-masing seluas $A_0 \cdot 9^{-n}$.</li>
    <li>3. Jumlahkan deret geometri tak hingga $A_0 + \sum_{n=1}^{\infty} 3 \cdot 4^{n-1} \cdot 9^{-n} A_0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $a = 1\text{ cm}$, maka $A_0 = \frac{\sqrt{3}}{4}\text{ cm}^2$ dan luas akhir tepat $\frac{8}{5} A_0 = \frac{2\sqrt{3}}{5} \approx 0{,}6928\text{ cm}^2$, seluruhnya termuat di dalam lingkaran berjari-jari $a/\sqrt{3}$.</p>
  <p>Latihan: Buktikan bahwa serpihan salju Koch tidak pernah keluar dari segi enam beraturan yang mengelilingi segitiga awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat keterdiferensialan kurva (nowhere differentiable) secara analisis riil penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh kunci untuk mendefinisikan dimensi fraktal di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa luas ikut menjadi tak berhingga hanya karena kelilingnya tak berhingga.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh gambar tiga langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh gambar tiga langkah dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan visual dan koordinat untuk menggambar tiga langkah iterasi kurva Koch secara rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan koordinat titik sudut pada langkah $1$, $2$, dan $3$</li>
    <li>Penggunaan kisi segitiga isometrik</li>
    <li>Pemeriksaan simetri kiri-kanan pada kurva</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ruas awal terletak dari $(0,0)$ ke $(27,0)$, maka empat segmen langkah $1$ menghubungkan titik $(0,0), (9,0), (13{,}5,\; 4{,}5\sqrt{3}), (18,0), (27,0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gunakan panjang awal $L_0 = 27$ satuan agar langkah ke-$3$ memiliki panjang segmen tepat $1$ satuan.</li>
    <li>2. Gambar langkah $1$ ($4$ segmen berpanjang $9$).</li>
    <li>3. Gambar langkah $2$ ($16$ segmen berpanjang $3$) dan langkah $3$ ($64$ segmen berpanjang $1$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada segmen $[0,9]$, puncak segitiga kecil berada di $(4{,}5,\; 1{,}5\sqrt{3}) \approx (4{,}5,\; 2{,}60)$. Pada langkah $3$, segmen terkecil berpanjang $1$ satuan dengan tinggi tonjolan $\frac{\sqrt{3}}{2} \approx 0{,}87$ satuan.</p>
  <p>Latihan: Hitung tinggi maksimum kurva Koch dari garis alas $(0,0)-(27,0)$ pada langkah ke-$2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada tiga langkah awal untuk menggambar manual atau plot koordinat dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi visual sebelum beralih ke fraktal bidang pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan angka $\sqrt{3}$ terlalu dini di langkah $1$ sehingga akumulasi galat merusak posisi titik langkah $3$.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pola dengan kertas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa pola dengan kertas dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji panjang dan simetri kurva Koch menggunakan lipatan dan kisi kertas berpetak atau kertas isometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran panjang segmen dengan benang atau mistar</li>
    <li>Uji kesebangunan sepertiga bagian dengan melipat kertas</li>
    <li>Verifikasi sudut $60^\circ$ menggunakan segitiga siku-siku $30^\circ$-$60^\circ$-$90^\circ$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sub-kurva pada sepertiga kiri atau kanan berpanjang $\frac{1}{4}$ dari total panjang kurva penuh pada tingkat yang sama, yaitu $\frac{1}{4} L_n = \frac{L_0}{3} \left(\frac{4}{3}\right)^{n-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Lipat kertas isometrik tepat di sumbu simetri tengah kurva.</li>
    <li>2. Pastikan belahan kiri dan kanan berimpit sempurna.</li>
    <li>3. Tutup dua pertiga bagian gambar dan periksa apakah sepertiga sisanya tampak identik dengan gambar tingkat sebelumnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan menutup $3/4$ panjang kurva tingkat $3$ ($48$ segmen), tersisa $16$ segmen yang bentuknya tepat sama dengan gambar tingkat $2$ yang diperkecil $3$ kali.</p>
  <p>Latihan: Ukur keliling tingkat $2$ dari segitiga awal bersisi $9\text{ cm}$ menggunakan kertas milimeter.</p>

  <h4>Batas Cakupan</h4>
  <p>Kegiatan eksperimental kertas tanpa perangkat lunak komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan penskalaan sebelum menghitung rasio logaritma di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melipat di titik puncak saja tanpa memeriksa sudut $120^\circ$ di bagian lembah kurva.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Segitiga Sierpinski</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konstruksi segitiga Sierpinski melalui pengurangan segitiga tengah berulang dan penyusutan luasnya menuju nol.</p>

  <details>
  <summary><h3>A. Membuang segitiga tengah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan membuang segitiga tengah dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan aturan konstruksi deterministik segitiga Sierpinski dengan menghubungkan titik tengah ketiga sisi dan membuang segitiga terbalik di tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisiator segitiga sama sisi penuh</li>
    <li>Penghubungan titik tengah ketiga sisi</li>
    <li>Penyisakan $3$ segitiga sudut berskala $r = 1/2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari $1$ segitiga penuh berpanjang sisi $s_0$, langkah pertama menghasilkan $3$ segitiga tersisa dengan sisi $s_1 = \frac{1}{2} s_0$ dan $1$ lubang segitiga tengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar segitiga sama sisi dengan sisi $s_0$.</li>
    <li>2. Tandai titik tengah ketiga sisinya dan hubungkan ketiganya.</li>
    <li>3. Arsir tiga segitiga sudut dan biarkan segitiga tengah kosong sebagai lubang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $s_0 = 8\text{ cm}$, pada iterasi $1$ terdapat $3$ segitiga arsir bersisi $4\text{ cm}$; pada iterasi $2$ terdapat $9$ segitiga arsir bersisi $2\text{ cm}$.</p>
  <p>Latihan: Tentukan panjang sisi segitiga arsir terkecil pada iterasi ke-$4$ bila $s_0 = 16\text{ cm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi pengurangan (trema) segitiga sama sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi padanan 2D bagi kurva Koch di Bab 2 dan pengantar bagi karpet Sierpinski di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang segitiga tengah yang orientasinya sama dengan segitiga induk, padahal segitiga yang dibuang berorientasi terbalik.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Jumlah lubang bertambah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan jumlah lubang bertambah dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pertumbuhan banyaknya segitiga kosong (lubang) dan batas segmen pada setiap iterasi segitiga Sierpinski.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan banyaknya lubang baru pada iterasi ke-$k$</li>
    <li>Jumlah kumulatif seluruh lubang hingga iterasi ke-$n$</li>
    <li>Perbandingan lubang berbagai ukuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyaknya lubang baru yang terbentuk pada langkah ke-$k$ ($k \ge 1$) adalah $3^{k-1}$, sehingga jumlah total lubang hingga langkah ke-$n$ adalah $H_n = \sum_{k=1}^{n} 3^{k-1} = \frac{3^n - 1}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pada $n=1$, catat $1$ lubang tengah.</li>
    <li>2. Pada $n=2$, muncul $3$ lubang baru sehingga total $1 + 3 = 4$ lubang.</li>
    <li>3. Gunakan rumus $\frac{3^n - 1}{2}$ untuk nilai $n$ sembarang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=3$, total lubang adalah $\frac{3^3 - 1}{2} = \frac{26}{2} = 13$ lubang (terdiri atas $1$ lubang besar, $3$ lubang sedang, dan $9$ lubang kecil). Untuk $n=4$, totalnya $\frac{81-1}{2} = 40$ lubang.</p>
  <p>Latihan: Berapa banyak lubang pada iterasi ke-$5$ dan berapa banyak di antaranya yang berukuran paling kecil?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi alternatif melalui permainan dadu (Chaos Game) secara mendalam di subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan luas sisa pada Subbab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $3^n$ sebagai jumlah lubang, padahal $3^n$ adalah jumlah segitiga yang masih diarsir.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Luas menyusut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan luas menyusut dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa luas daerah tersisa pada segitiga Sierpinski menyusut secara eksponensial menuju nol sementara keliling batas lubangnya menuju tak berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor penyusutan luas $3/4$ tiap iterasi</li>
    <li>Limit luas $\lim_{n\to\infty} A_n = 0$</li>
    <li>Keliling total seluruh batas segitiga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika luas awal $A_0$, maka luas daerah arsir pada iterasi ke-$n$ adalah $A_n = A_0 \left(\frac{3}{4}\right)^n$, dan $\lim_{n\to\infty} A_n = 0$. Sementara itu, keliling total batas seluruh segitiga arsir adalah $P_n = 3 s_0 \left(\frac{3}{2}\right)^n \to \infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Hitung luas awal $A_0 = \frac{\sqrt{3}}{4} s_0^2$.</li>
    <li>2. Setiap langkah membuang $1/4$ dari luas sisa, menyisakan $3/4$.</li>
    <li>3. Kalikan $A_0$ dengan $(3/4)^n$ untuk mendapatkan luas sisa $A_n$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $A_0 = 64\text{ cm}^2$, maka $A_1 = 48\text{ cm}^2$, $A_2 = 36\text{ cm}^2$, dan $A_3 = 27\text{ cm}^2$. Setelah $10$ langkah, luas sisa tinggal $64 \cdot (0{,}75)^{10} \approx 3{,}60\text{ cm}^2$.</p>
  <p>Latihan: Hitung persentase luas yang telah terbuang setelah $4$ kali iterasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sifat ukuran Lebesgue 2D yang bernilai nol pada limit.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kontras langsung terhadap kurva Koch di Bab 2 dan mengantar ke spons Menger di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan yang luasnya nol pasti kosong (tidak berunsur), padahal segitiga Sierpinski tetap memuat tak hingga banyaknya titik.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh gambar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh gambar dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat gambar segitiga Sierpinski hingga tiga iterasi serta mengenali hubungannya dengan pola paritas segitiga Pascal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi manual 3 iterasi pada kertas segitiga</li>
    <li>Kaitan bilangan ganjil pada segitiga Pascal dengan Sierpinski</li>
    <li>Pembuatan kisi $8$ dan $16$ baris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika entri segitiga Pascal $\binom{n}{k}$ diwarnai hitam saat bernilai ganjil ($\binom{n}{k} \equiv 1 \pmod 2$) dan putih saat genap, maka untuk $2^m$ baris pertama diperoleh pola segitiga Sierpinski diskret tingkat $m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Susun $8$ baris pertama segitiga Pascal (baris $0$ hingga $7$).</li>
    <li>2. Ganti setiap bilangan ganjil dengan titik hitam dan genap dengan putih.</li>
    <li>3. Amati lubang segitiga terbalik di tengah baris $4$–$7$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris $0$–$3$ ($1$; $1,1$; $1,2,1$; $1,3,3,1$) menghasilkan paritas $(G)$; $(G,G)$; $(G,g,G)$; $(G,G,G,G)$, membentuk $3$ segitiga ganjil di sudut dan $1$ lubang genap di baris $2$!</p>
  <p>Latihan: Lanjutkan pewarnaan paritas segitiga Pascal hingga baris ke-$15$ dan temukan letak lubang terbesarnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada paritas modulo $2$ tanpa membahas modulo prima lainnya.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya representasi visual sebelum masuk ke persegi dan kubus pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung indeks baris segitiga Pascal saat mencocokkan ukuran $2^m$.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan ciri bentuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menuliskan ciri bentuk dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan deskripsi matematis dan verbal ciri khas segitiga Sierpinski berdasarkan keserupaan diri, keterhubungan, dan rasio ukuran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah salinan $N=3$ dan faktor skala $r=1/2$</li>
    <li>Sifat keterhubungan (connectedness) tanpa ruang dalam</li>
    <li>Perbandingan ciri dengan segitiga pejal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga Sierpinski memiliki $N = 3$ salinan kongruen berfaktor skala $r = 1/2$, bersifat kompak dan terhubung (connected), namun memiliki bagian dalam (interior) kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Verifikasi bahwa setiap titik di dalam himpunan dekat dengan lubang (tidak ada cakram terbuka yang seluruhnya termuat).</li>
    <li>2. Catat jumlah komponen salinan $N$ dan faktor skala $r$.</li>
    <li>3. Ringkas sifat batas, luas limit, dan keserupaan dirinya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berbeda dengan debu Cantor yang terputus-putus, dua titik mana pun pada segitiga Sierpinski masih dapat dihubungkan oleh lintasan kontinu di dalam himpunan tersebut.</p>
  <p>Latihan: Bandingkan dalam tabel ringkas: jumlah salinan $N$, rasio $r$, dan kondisi luas limit antara kurva Koch dan segitiga Sierpinski.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep keterhubungan dan interior dijelaskan secara intuitif sebelum definisi topologi formal di Bab 10–11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan antara geometri fraktal awal (Bab 1–5) dan topologi himpunan terbuka/tertutup (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua himpunan berluas nol pasti terpecah menjadi titik-titik terpisah seperti debu Cantor.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Karpet dan spons Menger</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas prinsip pengurangan berulang dari segitiga ke persegi (karpet Sierpinski) dan bangun ruang kubus (spons Menger).</p>

  <details>
  <summary><h3>A. Pengulangan pada persegi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pengulangan pada persegi dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi karpet Sierpinski dengan membagi persegi menjadi $3 \times 3$ sub-persegi dan membuang bagian tengahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inisiator persegi satuan $1 \times 1$</li>
    <li>Pembagian kisi $3 \times 3$ menjadi $9$ sub-persegi</li>
    <li>Penyisakan $N = 8$ sub-persegi berskala $r = 1/3$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada karpet Sierpinski, setiap persegi tersisa berpanjang sisi $s_n = 3^{-n} s_0$ berjumlah $8^n$, dengan luas total $A_n = A_0 \left(\frac{8}{9}\right)^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Bagi persegi awal menjadi $9$ bagian sama besar ($3$ baris $\times$ $3$ kolom).</li>
    <li>2. Buang sub-persegi pusat $(2,2)$.</li>
    <li>3. Ulangi langkah 1–2 pada masing-masing dari $8$ sub-persegi tersisa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk persegi $s_0 = 9\text{ cm}$ ($A_0 = 81\text{ cm}^2$), iterasi $1$ menyisakan $8$ persegi bersisi $3\text{ cm}$ dengan luas $72\text{ cm}^2$; iterasi $2$ menyisakan $64$ persegi bersisi $1\text{ cm}$ dengan luas $64\text{ cm}^2$.</p>
  <p>Latihan: Hitung banyaknya persegi tersisa dan luasnya pada iterasi ke-$3$ untuk $A_0 = 729\text{ cm}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kisi standar $3 \times 3$ sebelum menggeneralisasi ke dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas ide pengurangan lubang dari Bab 3 ke dimensi bujur sangkar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan faktor penyusutan luas karpet ($8/9$) dengan segitiga Sierpinski ($3/4$).</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Lubang berulang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan lubang berulang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung banyaknya lubang persegi pada karpet Sierpinski dan memahami munculnya terowongan tembus pada spons Menger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan lubang persegi baru tiap iterasi pada karpet</li>
    <li>Transisi dari lubang 2D ke terowongan ortogonal 3D pada spons Menger</li>
    <li>Jumlah sub-kubus tersisa $N = 20$ pada kubus $3 \times 3 \times 3$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada karpet Sierpinski, banyak lubang hingga iterasi $n$ adalah $H_n = \sum_{k=1}^{n} 8^{k-1} = \frac{8^n - 1}{7}$. Pada spons Menger, kubus $3 \times 3 \times 3$ ($27$ sub-kubus) membuang $1$ kubus pusat dan $6$ kubus tengah muka, menyisakan $N = 20$ sub-kubus berskala $r = 1/3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Untuk karpet, hitung $1 + 8 + 64 + \dots + 8^{n-1}$.</li>
    <li>2. Untuk spons Menger, identifikasi $7$ sub-kubus yang dibuang di tiap iterasi ($6$ tengah sisi + $1$ inti pusat).</li>
    <li>3. Pastikan $27 - 7 = 20$ sub-kubus sudut dan rusuk tetap utuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada iterasi $n=2$ karpet Sierpinski, total lubang adalah $\frac{8^2 - 1}{7} = 9$ lubang ($1$ lubang $3\times 3$ dan $8$ lubang $1\times 1$). Pada iterasi $1$ spons Menger, tersisa $20$ kubus kecil bersisi $1/3$.</p>
  <p>Latihan: Berapa banyak sub-kubus tersisa pada spons Menger setelah $2$ dan $3$ kali iterasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pencacahan kombinatorial lubang dan sub-kubus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri bidang ke geometri ruang 3D sebelum menghitung volume di Subbab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuang kubus inti di pusat saat mengonstruksi spons Menger sehingga tersisa $21$ sub-kubus alih-alih $20$.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Volume menyusut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan volume menyusut dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penyusutan volume spons Menger menuju nol sekaligus pertumbuhan luas permukaannya menuju tak berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus volume sisa $V_n = V_0 (20/27)^n$</li>
    <li>Pertumbuhan luas permukaan internal terowongan</li>
    <li>Limit volume nol dengan luas permukaan tak hingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk spons Menger bervolume awal $V_0 = s_0^3$, volume pada iterasi ke-$n$ adalah $V_n = V_0 \left(\frac{20}{27}\right)^n$ sehingga $\lim_{n\to\infty} V_n = 0$, sementara luas permukaannya $S_n = 2 s_0^2 \left[ 2\left(\frac{20}{9}\right)^n + \left(\frac{8}{9}\right)^n \right] \to \infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Hitung rasio volume tersisa tiap iterasi: $20 / 27 \approx 0{,}7407$.</li>
    <li>2. Hitung $V_n = s_0^3 (20/27)^n$.</li>
    <li>3. Amati bahwa tiap terowongan baru menambah $4$ dinding internal pada sub-kubus yang dilubangi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $s_0 = 3\text{ cm}$ ($V_0 = 27\text{ cm}^3$), maka $V_1 = 20\text{ cm}^3$, $V_2 = \frac{400}{27} \approx 14{,}81\text{ cm}^3$, dan luas permukaan $S_1$ meningkat dari $54\text{ cm}^2$ menjadi $72\text{ cm}^2$.</p>
  <p>Latihan: Berapa langkah iterasi minimal agar volume spons Menger kurang dari sepersepuluh volume awal?</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan luas permukaan dibatasi pada verifikasi langkah $n=1$ dan pemahaman tren menuju tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh 3D paling terkenal untuk dimensi fraktal di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira luas permukaan spons Menger menyusut karena bagian muka luarnya dilubangi.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh model kertas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh model kertas dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang model kertas fisik karpet Sierpinski tingkat 2 dan jaring-jaring kubus spons Menger tingkat 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola potong karpet $9\text{ cm} \times 9\text{ cm}$</li>
    <li>Jaring-jaring kubus berlubang tengah untuk tingkat 1</li>
    <li>Penggunaan prinsip origami atau kartu bisnis untuk spons Menger</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kubus spons Menger tingkat 1 membutuhkan $6$ muka karpet Sierpinski tingkat $1$ di bagian luar dan $6$ dinding terowongan internal berukuran $1 \times 4$ sub-persegi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Siapkan kertas tebal berukuran $9\text{ cm} \times 9\text{ cm}$ dengan garis kisi $3\text{ cm}$ dan $1\text{ cm}$.</li>
    <li>2. Potong $1$ lubang tengah $3\text{ cm} \times 3\text{ cm}$ dan $8$ lubang $1\text{ cm} \times 1\text{ cm}$.</li>
    <li>3. Untuk versi 3D, lipat $6$ lembar karpet tingkat 1 menjadi kubus luar berlubang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan kartu nama ukuran standar, $20$ kubus kecil tingkat 1 dapat disusun dari modul tanpa lem (metode Jeannine Mosely) untuk membentuk spons Menger tingkat 1 yang kokoh.</p>
  <p>Latihan: Hitung total panjang garis potong (perimeter lubang) pada model karpet kertas $9\text{ cm} \times 9\text{ cm}$ tingkat 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada model tingkat 1 dan 2 yang realistis dibuat dengan tangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman ruang 3D sebelum beralih ke teori dimensi di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong terlalu dekat ke sudut sambungan tanpa menyisakan struktur pengikat sehingga model kertas robek.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar proyeksi isometrik spons Menger tingkat 1 serta karpet Sierpinski tingkat 2 pada kertas berpetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggambar karpet tingkat 2 pada kisi $9 \times 9$</li>
    <li>Proyeksi isometrik kubus $3 \times 3 \times 3$ berlubang tembus</li>
    <li>Penandaan arsiran kedalaman pada lubang terowongan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada proyeksi isometrik kisi $3 \times 3 \times 3$, tampak tepat $3$ muka terlihat yang masing-masing kehilangan $1$ persegi tengah, serta $3$ lorong tembus yang menampakkan sisi dalam sub-kubus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar kisi persegi $9 \times 9$ untuk karpet tingkat 2 dan arsir seluruh bagian kecuali $1$ kotak $3\times 3$ dan $8$ kotak $1\times 1$.</li>
    <li>2. Untuk spons Menger tingkat 1, gambar kubus isometrik dengan $3 \times 3$ petak per muka.</li>
    <li>3. Hapus petak pusat tiap muka dan gambar garis kedalaman sepanjang $1/3$ rusuk.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kubus rusuk $6\text{ cm}$, tiap petak muka berukuran $2\text{ cm} \times 2\text{ cm}$; garis kedalaman di lubang tengah ditarik sejajar rusuk utama sepanjang $2\text{ cm}$ hingga bertemu batas belakang.</p>
  <p>Latihan: Gambarlah tampak depan, tampak atas, dan isometrik dari spons Menger tingkat 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada tingkat 1 (spons Menger) dan tingkat 2 (karpet) agar gambar tangan tetap terbaca jelas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian bangun fraktal deterministik klasik sebelum masuk ke perhitungan dimensi di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis kedalaman lubang tidak sejajar dengan sumbu rusuk isometrik sehingga perspektif kubus tampak bengkok.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Dimensi fraktal</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan konsep dimensi keserupaan diri dan box-counting yang memungkinkan nilai dimensi berupa bilangan pecahan.</p>

  <details>
  <summary><h3>A. Dimensi bukan bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan dimensi bukan bilangan bulat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan makna dimensi pecahan (fraksional) sebagai ukuran kekasaran atau efisiensi pengisian ruang antara garis (1D), bidang (2D), dan ruang (3D).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan dimensi topologi bilangan bulat ($0, 1, 2, 3$)</li>
    <li>Hubungan penskalaan massa/salinan dengan dimensi</li>
    <li>Interpretasi geometris dimensi di antara $1$ dan $2$ atau $2$ dan $3$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bangun Euclid berdimensi $d \in \mathbb{Z}^+$, membagi setiap panjang sisi dengan faktor $1/r$ menghasilkan $N = (1/r)^d$ salinan identik; pada fraktal, nilai $D$ yang memenuhi $N = (1/r)^D$ umumnya bukan bilangan bulat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Bandingkan garis ($N=2, r=1/2 \implies D=1$), persegi ($N=4, r=1/2 \implies D=2$), dan kubus ($N=8, r=1/2 \implies D=3$).</li>
    <li>2. Amati bahwa kurva Koch mengisi bidang lebih rapat daripada garis lurus tetapi tidak memenuhi luas bidang, sehingga $1 \lt D \lt 2$.</li>
    <li>3. Amati spons Menger yang bervolume nol namun lebih padat daripada bidang datar, sehingga $2 \lt D \lt 3$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Debu Cantor memiliki dimensi $D = \frac{\ln 2}{\ln 3} \approx 0{,}6309$, berada di antara titik ($0$) dan garis ($1$).</p>
  <p>Latihan: Urutkan dari dimensi terkecil ke terbesar: titik, debu Cantor, ruas garis, kurva Koch, bidang persegi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada intuisi dimensi penskalaan sebelum masuk ke rumus logaritma.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi seluruh contoh pada Bab 1–4 menjadi satu besaran numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi fraktal harus selalu berupa pecahan; beberapa fraktal (seperti batas himpunan Mandelbrot atau kurva Peano pengisi ruang) memiliki dimensi bulat $D = 2$.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Rumus dimensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan rumus dimensi dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan rumus dimensi keserupaan diri serta dimensi box-counting untuk objek yang tidak tepat serupa-diri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dimensi keserupaan $D = \frac{\ln N}{\ln(1/r)}$</li>
    <li>Persamaan Moran untuk faktor skala tak seragam $\sum_{i=1}^N r_i^D = 1$</li>
    <li>Definisi dimensi box-counting $D_B = \lim_{\varepsilon\to 0} \frac{\ln N(\varepsilon)}{\ln(1/\varepsilon)}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bangun serupa-diri dengan $N$ salinan tak tumpang-tindih berskala seragam $r \in (0,1)$, dimensi keserupaan adalah $D = \frac{\ln N}{\ln(1/r)} = -\frac{\ln N}{\ln r}$. Jika diukur dengan kotak kisi berukuran $\varepsilon$, $D_B = \lim_{\varepsilon \to 0} \frac{\ln N(\varepsilon)}{\ln(1/\varepsilon)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Identifikasi jumlah salinan serupa-diri $N$ dan faktor skala $r$ (atau ukur cacah kotak $N(\varepsilon)$ pada dua ukuran kisi $\varepsilon_1, \varepsilon_2$).</li>
    <li>2. Hitung $\ln N$ dan $\ln(1/r)$ menggunakan basis logaritma yang sama ($\ln$ atau $\log_{10}$).</li>
    <li>3. Bagi kedua hasil tersebut untuk memperoleh nilai $D$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk karpet Sierpinski ($N = 8, r = 1/3$), $D = \frac{\ln 8}{\ln 3} \approx \frac{2{,}0794}{1{,}0986} \approx 1{,}8928$. Untuk spons Menger ($N = 20, r = 1/3$), $D = \frac{\ln 20}{\ln 3} \approx 2{,}7268$.</p>
  <p>Latihan: Hitung dimensi keserupaan sebuah fraktal yang dibentuk oleh $5$ salinan berskala $r = 1/3$ (karpet Vicsek).</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan syarat keterpisahan (open set condition) secara implisit tanpa pembuktian teori ukuran Hausdorff.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada Subbab 5.C, 5.D, serta kajian batik dan pantai pada Bab 9 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi pembilang dan penyebut menjadi $\frac{\ln(1/r)}{\ln N}$, atau mencampur $\ln$ dengan $\log_{10}$ dalam satu pecahan.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Contoh kurva Koch</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh kurva koch dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara rinci dimensi keserupaan kurva Koch klasik dan beberapa variannya dengan sudut maupun jumlah segmen berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $D = \ln 4 / \ln 3 \approx 1{,}2619$</li>
    <li>Kurva Koch kuadratik (Minkowski sausage)</li>
    <li>Interpretasi nilai $1{,}2619$ sebagai tingkat kerumitan kurva</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva Koch standar terdiri atas $N = 4$ salinan kongruen berfaktor skala $r = 1/3$, sehingga dimensinya $D = \frac{\ln 4}{\ln 3} \approx 1{,}2619$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pecah kurva Koch utuh menjadi $4$ ruas utama.</li>
    <li>2. Verifikasi bahwa tiap ruas adalah salinan utuh yang diperkecil $3$ kali ($r = 1/3$).</li>
    <li>3. Hitung $D = \frac{\ln 4}{\ln 3} = \frac{1{,}38629}{1{,}09861} \approx 1{,}2619$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada variasi kurva Koch siku-siku (satu ruas diganti $5$ ruas berpanjang $1/3$, membentuk tonjolan persegi), $N = 5$ dan $r = 1/3$, sehingga dimensinya $D = \frac{\ln 5}{\ln 3} \approx 1{,}4650$, lebih kasar daripada kurva Koch standar.</p>
  <p>Latihan: Hitung dimensi kurva Koch dengan sudut puncak $90^\circ$ yang membuat panjang dua sisi miringnya menjadi $r = 1/\sqrt{2}$ dari sepertiga tengah? Tepatnya: jika alas $1$ dibagi $(1/3, 1/3, 1/3)$ dan tengah diganti dua sisi tegak lurus, tiap sisi miring panjangnya $\frac{1}{3\sqrt{2}}$ — gunakan persamaan Moran untuk mengecek $2(1/3)^D + 2(1/(3\sqrt{2}))^D = 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kurva Koch poligonal sederhana tanpa tumpang-tindih diri.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis kurva Koch dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dimensi serpihan salju Koch (3 kurva digabung) menjadi $3$ kali lipat dimensi satu kurva; gabungan berhingga tetap berdimensi $\ln 4 / \ln 3 \approx 1{,}2619$.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh segitiga Sierpinski</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh segitiga sierpinski dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dimensi segitiga Sierpinski, membandingkannya dengan karpet Sierpinski, dan menguji nilai tersebut dengan metode box-counting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $D = \ln 3 / \ln 2 \approx 1{,}5850$</li>
    <li>Verifikasi nilai dimensi melalui pencacahan kotak pada kisi $2^{-k}$</li>
    <li>Perbandingan kerapatan antara kurva Koch ($1{,}26$) dan segitiga Sierpinski ($1{,}58$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga Sierpinski tersusun dari $N = 3$ salinan berskala $r = 1/2$, sehingga dimensinya $D = \frac{\ln 3}{\ln 2} \approx 1{,}5850$. Pada kisi ukuran $\varepsilon_k = 2^{-k}$, jumlah kotak yang memuat bagian fraktal berorde $N(\varepsilon_k) \sim 3^k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan $N=3$ segitiga sudut dan faktor skala $r = 1/2$.</li>
    <li>2. Hitung $D = \frac{\ln 3}{\ln 2} = \frac{1{,}09861}{0{,}69315} \approx 1{,}5850$.</li>
    <li>3. Bandingkan gradien grafik $\ln N(\varepsilon_k)$ terhadap $\ln(1/\varepsilon_k)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tetrahedron Sierpinski (piramida 3D dengan $4$ salinan berskala $r = 1/2$), dimensinya $D = \frac{\ln 4}{\ln 2} = 2{,}000$, suatu objek 3D yang memiliki dimensi tepat $2$ namun bervolume nol!</p>
  <p>Latihan: Hitung gradien $\frac{\ln 27 - \ln 9}{\ln 8 - \ln 4}$ dari pencacahan segitiga pada langkah $k=2$ dan $k=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan faktor batas pinggir kotak pada gambar berhingga dalam praktik box-counting kasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis Bab 3 dan menjadi contoh pengenalan metode box-counting di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan jumlah lubang ($4, 13, 40$) alih-alih jumlah segitiga arsir ($3, 9, 27$) sebagai nilai $N$.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pola dengan kertas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa pola dengan kertas dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan estimasi dimensi fraktal dengan metode pencacahan kotak (box-counting) di atas kertas milimeter transparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan kisi bertingkat $\varepsilon = 4\text{ cm}, 2\text{ cm}, 1\text{ cm}$</li>
    <li>Aturan pencacahan kotak yang tersentuh kurva</li>
    <li>Plot titik $(\ln(1/\varepsilon), \ln N(\varepsilon))$ dan estimasi kemiringan garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi dimensi box-counting dari dua ukuran kisi $\varepsilon_1 > \varepsilon_2$ adalah $\hat{D}_B = \frac{\ln N(\varepsilon_2) - \ln N(\varepsilon_1)}{\ln(1/\varepsilon_2) - \ln(1/\varepsilon_1)} = \frac{\ln(N(\varepsilon_2)/N(\varepsilon_1))}{\ln(\varepsilon_1/\varepsilon_2)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Letakkan kertas transparan berkisi kasar $\varepsilon_1$ di atas gambar fraktal dan hitung kotak terisi $N(\varepsilon_1)$.</li>
    <li>2. Ulangi dengan kisi lebih halus $\varepsilon_2 = \varepsilon_1 / 2$ untuk memperoleh $N(\varepsilon_2)$.</li>
    <li>3. Hitung kemiringan garis regresi atau nisbah logaritma.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pada garis pantai di peta, kisi $\varepsilon_1 = 4\text{ cm}$ menyentuh $12$ kotak dan kisi $\varepsilon_2 = 1\text{ cm}$ menyentuh $68$ kotak, maka $\hat{D}_B = \frac{\ln(68/12)}{\ln(4/1)} = \frac{\ln 5{,}667}{\ln 4} \approx 1{,}25$.</p>
  <p>Latihan: Lakukan pencacahan kotak pada gambar kurva Koch tingkat 3 menggunakan kisi $2\text{ cm}$ dan $1\text{ cm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode grafis dua-tiga skala tanpa analisis regresi statistik lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan kembali untuk mengukur garis pantai pada Bab 9 dan motif batik pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya kotak yang terisi penuh di dalamnya, padahal semua kotak yang bersinggungan dengan garis atau titik fraktal harus dicacah.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>F. Hubungan dimensi dan pengisian ruang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hubungan dimensi dan pengisian ruang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kurva pengisi ruang (seperti kurva Peano dan Hilbert) dengan kurva fraktal berdimensi pecahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva Hilbert dan Peano sebagai batas kurva berdimensi $D = 2$</li>
    <li>Mengapa kurva 1D secara topologi dapat berdimensi fraktal 2</li>
    <li>Batasan ketakterhinggaan panjang terhadap luas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva Hilbert tahap $n$, bujur sangkar satuan dibagi menjadi $4^n$ sel dan panjang lintasan tumbuh sebagai $L_n = 2^n - 2^{-n}$; faktor skala $r = 1/2$ dan $N = 4$ salinan memberi $D = \frac{\ln 4}{\ln 2} = 2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Amati inisiator U-shape tingkat $1$ yang menghubungkan $4$ kuadran.</li>
    <li>2. Periksa pembagian menjadi $16$ kuadran pada tingkat $2$.</li>
    <li>3. Hitung dimensi keserupaan dari $N=4, r=1/2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berbeda dengan kurva Koch ($D \approx 1{,}26$) yang menyisakan ruang kosong di sekitarnya, limit kurva Hilbert melewati setiap titik di dalam persegi $[0,1]^2$, sehingga dimensi fraktalnya tepat $2$.</p>
  <p>Latihan: Hitung panjang total lintasan kurva Hilbert pada tingkat $n=3$ di dalam persegi bersisi $1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Memperkenalkan kurva pengisi ruang secara konseptual tanpa pembuktian kekontinuan seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembedaan antara dimensi fraktal dan dimensi topologi pada Bab 10–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap kurva kontinu tidak mungkin mengisi seluruh luas persegi.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Iterasi fungsi sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengalihkan sudut pandang dari pengulangan gambar ke pengulangan fungsi aljabar (sistem dinamik diskret 1D).</p>

  <details>
  <summary><h3>A. Menerapkan fungsi berulang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menerapkan fungsi berulang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami notasi orbit iterasi fungsi $x_{n+1} = f(x_n)$ dan menghitung beberapa suku pertama dari suatu nilai awal $x_0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi iterasi ke-$n$: $f^{(n)}(x_0)$</li>
    <li>Orbit atau lintasan titik awal $x_0$</li>
    <li>Perbedaan $f^{(n)}(x)$ (komposisi) dengan $[f(x)]^n$ (perpangkatan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan fungsi $f: X \to X$ dan nilai awal $x_0 \in X$, barisan iterasinya didefinisikan secara rekursif oleh $x_{n+1} = f(x_n)$ dengan $x_n = f^{(n)}(x_0) = (\underbrace{f \circ f \circ \dots \circ f}_{n\text{ kali}})(x_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Substitusikan nilai awal $x_0$ ke dalam $f$ untuk memperoleh $x_1 = f(x_0)$.</li>
    <li>2. Jadikan $x_1$ sebagai masukan baru untuk memperoleh $x_2 = f(x_1)$.</li>
    <li>3. Ulangi hingga pola konvergensi, periodisitas, atau divergensi terlihat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f(x) = \frac{1}{2}x + 3$ dan $x_0 = 2$: $x_1 = 4$, $x_2 = 5$, $x_3 = 5{,}5$, $x_4 = 5{,}75$, tampak mendekati $6$.</p>
  <p>Latihan: Hitung $x_1, x_2, x_3, x_4$ untuk $f(x) = x^2 - 1$ dengan nilai awal $x_0 = 0$ dan $x_0 = 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi bernilai riil satu peubah sebelum bilangan kompleks di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman titik tetap (Subbab 6.B) dan iterasi kompleks (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $f^{(2)}(x)$ sebagai $(f(x))^2$ alih-alih $f(f(x))$.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan titik tetap dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik tetap suatu fungsi dengan menyelesaikan persamaan $f(x^*) = x^*$ secara aljabar maupun grafis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik tetap (fixed point) $f(x^*) = x^*$</li>
    <li>Interpretasi grafis perpotongan kurva $y = f(x)$ dengan garis $y = x$</li>
    <li>Kestabilan lokal berdasarkan $|f'(x^*)|$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan $x^*$ adalah titik tetap fungsi $f$ jika dan hanya jika $f(x^*) = x^*$. Jika $f$ terdiferensialkan di $x^*$, maka $x^*$ bersifat menarik (stabil) bila $|f'(x^*)| \lt 1$ dan menolak (tak stabil) bila $|f'(x^*)| \gt 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Susun persamaan $f(x) = x$ dan selesaikan untuk $x$.</li>
    <li>2. Hitung turunan $f'(x)$ pada setiap solusi $x^*$.</li>
    <li>3. Uji apakah $|f'(x^*)| \lt 1$ untuk menentukan apakah orbit di sekitar $x^*$ akan tertarik ke $x^*$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f(x) = \frac{1}{2}x + 3$, penyelesaian $\frac{1}{2}x + 3 = x$ memberi $x^* = 6$. Karena $f'(6) = \frac{1}{2}$ dan $|\frac{1}{2}| \lt 1$, titik tetap $x^*=6$ bersifat stabil.</p>
  <p>Latihan: Cari seluruh titik tetap fungsi $f(x) = x^2 - 2$ dan tentukan masing-masing apakah stabil atau tak stabil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus netral $|f'(x^*)| = 1$ yang memerlukan uji suku tingkat tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep kekonvergenan pada Subbab 6.C dan teorema titik tetap Banach secara intuitif.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap solusi $f(x^*) = x^*$ pasti menjadi tujuan akhir semua iterasi tanpa memeriksa kestabilannya.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Pola konvergen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pola konvergen dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perilaku orbit menggunakan diagram jaring laba-laba (cobweb diagram) dan membedakan pola konvergen, periodik, dan divergen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi diagram cobweb antara $y = f(x)$ dan $y = x$</li>
    <li>Konvergensi monoton vs berosilasi</li>
    <li>Siklus periodik-2 dan kemunculan kekacauan pada peta logistik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pemetaan kontraktif $f$ dengan faktor Lipschitz $c \in (0,1)$, yakni $|f(x) - f(y)| \le c|x - y|$, jarak ke titik tetap menyusut secara geometris: $|x_n - x^*| \le c^n |x_0 - x^*| \to 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar grafik $y = f(x)$ dan garis identitas $y = x$ pada satu bidang.</li>
    <li>2. Mulai di $(x_0, 0)$, tarik garis vertikal ke kurva $(x_0, f(x_0))$, lalu horizontal ke garis $y=x$ di $(x_1, x_1)$.</li>
    <li>3. Ulangi vertikal-horizontal untuk melihat tangga (monoton) atau spiral (berosilasi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk peta logistik $f(x) = r x(1-x)$ dengan $r = 2{,}5$, titik tetap tak nolnya $x^* = 1 - 1/2{,}5 = 0{,}6$ dengan $f'(0{,}6) = 2 - 2{,}5 = -0{,}5$; karena negatif dan $|{-0{,}5}| \lt 1$, orbit berspiral masuk menuju $0{,}6$.</p>
  <p>Latihan: Gambarlah 4 langkah diagram cobweb untuk $f(x) = 1 - 0{,}5x$ dari $x_0 = 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan peta logistik dibatasi pada rezim konvergen dan siklus periode-2.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi konvergensi sebelum membahas peta lipat (Subbab 6.D) dan himpunan Julia/Mandelbrot (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik garis horizontal langsung dari sumbu $y$ ke kurva alih-alih memantulkannya pada garis $y=x$.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh peta lipat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh peta lipat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempelajari peta tenda (tent map) dan transformasi lipat-regang (stretching and folding) sebagai pembangkit dinamika fraktal dan kekacauan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus peta tenda $T(x) = 2\min(x, 1-x)$ pada $[0,1]$</li>
    <li>Sensitivitas terhadap kondisi awal (efek kupu-kupu)</li>
    <li>Kaitan peta lipat dengan penggeseran biner (binary shift)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta tenda pada $[0,1]$ didefinisikan oleh $T(x) = 2x$ untuk $0 \le x \le 1/2$ dan $T(x) = 2(1-x)$ untuk $1/2 \lt x \le 1$. Dua titik berjarak $\delta$ mengalami pemisahan $2^n \delta$ selama tetap di sisi yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Nyatakan interval $[0,1]$ dilipat di $x=1/2$ setelah diregangkan dua kali.</li>
    <li>2. Hitung $T^{(n)}(x_0)$ untuk pecahan sederhana seperti $x_0 = 1/5$ dan $x_0 = 1/7$.</li>
    <li>3. Bandingkan dua orbit dengan $x_0$ berbeda $0{,}01$ setelah $5$ iterasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $x_0 = 1/5 = 0{,}2$: $T(0{,}2) = 0{,}4$, $T(0{,}4) = 0{,}8$, $T(0{,}8) = 2(0{,}2) = 0{,}4$, sehingga orbitnya periodik $\{0{,}4; 0{,}8\}$! Sedangkan $x_0 = 0{,}201$ segera menyimpang jauh.</p>
  <p>Latihan: Hitung orbit peta tenda untuk $x_0 = 2/7$ hingga kembali ke nilai yang pernah muncul.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian teori ergodik atau entropi topologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mekanisme peregangan dan pelipatan yang mirip dengan Iterated Function Systems di buku Falconer/Barnsley.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa sifat deterministik fungsi menjamin hasil jangka panjang mudah diprediksi meski nilai awal dibulatkan.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan ciri bentuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menuliskan ciri bentuk dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan perilaku aljabar iterasi fungsi dengan ciri geometris himpunan penarik (attractor) yang dihasilkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi orbit: menuju titik tetap, siklus periodik, tak terbatas, atau kacau</li>
    <li>Himpunan titik yang tetap terbatas vs yang lari ke tak hingga</li>
    <li>Jembatan konseptual menuju batas fraktal di bidang kompleks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan Julia terisi $K(f)$ dari suatu fungsi $f$ adalah kumpulan semua titik awal $z_0$ yang orbitnya tetap terbatas ($|f^{(n)}(z_0)| \not\to \infty$); pada interval riil untuk $f(x) = x^2 - 2$, himpunan itu tepat $[-2, 2]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Uji beberapa nilai awal $x_0$ di dalam dan di luar interval $[-2, 2]$ untuk $f(x) = x^2 - 2$.</li>
    <li>2. Amati bahwa $x_0 = 2{,}1$ meledak ($2{,}1 \to 2{,}41 \to 3{,}808 \to 12{,}50$).</li>
    <li>3. Catat ciri batas antara daerah terbatas dan daerah yang kabur ke tak hingga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f(x) = x^2 - 3$, titik awal di $[-\frac{1+\sqrt{13}}{2}, \frac{1+\sqrt{13}}{2}]$ sebagian masih kabur lewat celah tengah; titik-titik yang bertahan membentuk himpunan mirip debu Cantor!</p>
  <p>Latihan: Tentukan apakah $x_0 = 1{,}5$ pada $f(x) = x^2 - 3$ bertahan terbatas atau lari ke tak hingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Masih bekerja di garis bilangan riil $\mathbb{R}$ sebagai pengantar ke bidang kompleks $\mathbb{C}$.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan langsung ke himpunan Mandelbrot pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu orbit terbatas hanya dari $3$ iterasi pertama tanpa memeriksa apakah nilainya sudah melewati jari-jari pelarian (escape radius).</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Himpunan Mandelbrot pengenalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa iterasi fungsi ke bidang bilangan kompleks untuk memahami pembentukan dan struktur batas himpunan Mandelbrot.</p>

  <details>
  <summary><h3>A. Bilangan kompleks sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bilangan kompleks sederhana dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat kembali aritmetika bilangan kompleks $z = a + bi$ serta representasi geometrisnya sebagai titik $(a,b)$ pada bidang kompleks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan imajiner $i^2 = -1$ dan bagian riil-imajiner</li>
    <li>Penjumlahan dan perkalian $(a+bi)^2 = (a^2 - b^2) + 2abi$</li>
    <li>Modulus (jarak ke asal) $|z| = \sqrt{a^2 + b^2}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $z = x + yi$ ($x, y \in \mathbb{R}$), kuadratnya adalah $z^2 = (x^2 - y^2) + (2xy)i$ dan modulusnya memenuhi $|z|^2 = x^2 + y^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pisahkan bagian riil $\operatorname{Re}(z) = x$ dan bagian imajiner $\operatorname{Im}(z) = y$.</li>
    <li>2. Hitung $x_{\text{baru}} = x^2 - y^2 + c_x$ dan $y_{\text{baru}} = 2xy + c_y$.</li>
    <li>3. Periksa jarak dari asal dengan $x_{\text{baru}}^2 + y_{\text{baru}}^2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $z = 1 + 2i$, maka $z^2 = (1 - 4) + 2(1)(2)i = -3 + 4i$, dengan modulus $|z| = \sqrt{1^2+2^2} = \sqrt{5}$ dan $|z^2| = \sqrt{(-3)^2+4^2} = 5 = |z|^2$.</p>
  <p>Latihan: Hitung $( -0{,}5 + 0{,}5i )^2 + (0{,}2 - 0{,}1i)$ beserta modulus hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada bentuk Kartesius $a+bi$ tanpa memerlukan bentuk polar atau rumus Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak untuk menghitung iterasi Mandelbrot di Subbab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $i^2 = -1$ saat mengkuadratkan $(x+yi)^2$, sehingga menulis $x^2 + y^2$ alih-alih $x^2 - y^2$.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Pengulangan rumus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pengulangan rumus dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan himpunan Mandelbrot $M$ melalui iterasi $z_{n+1} = z_n^2 + c$ yang dimulai dari $z_0 = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi formal himpunan Mandelbrot $M$</li>
    <li>Kriteria pelarian (escape criterion) $|z_n| > 2$</li>
    <li>Uji beberapa parameter kompleks $c$ sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan Mandelbrot adalah $M = \{ c \in \mathbb{C} : \text{barisan } z_0 = 0,\; z_{n+1} = z_n^2 + c \text{ tetap terbatas untuk semua } n \ge 0 \}$. Teorema pelarian menjamin: jika $|z_n| \gt 2$ untuk suatu $n$, maka $|z_k| \to \infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pilih satu parameter $c \in \mathbb{C}$ dan selalu mulai dari $z_0 = 0$.</li>
    <li>2. Hitung $z_1 = c$, $z_2 = c^2 + c$, $z_3 = z_2^2 + c$, dan seterusnya.</li>
    <li>3. Jika $|z_n| \gt 2$ (atau $x_n^2 + y_n^2 \gt 4$), nyatakan $c \notin M$ dan catat waktu pelariannya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $c = -1$: $z_0=0, z_1=-1, z_2=0, z_3=-1, \dots$ berosilasi periodik (terbatas!), jadi $-1 \in M$. Untuk $c = i$: $z_1 = i, z_2 = -1+i, z_3 = -i, z_4 = -1+i$, terbatas (periodik-2 mulai $z_2$), jadi $i \in M$. Untuk $c = 1$: $z_1=1, z_2=2, z_3=5$ ($|z_3| > 2$), jadi $1 \notin M$.</p>
  <p>Latihan: Uji apakah $c = 0{,}5$ dan $c = -0{,}5 + 0{,}5i$ termasuk dalam himpunan Mandelbrot atau lolos keluar radius $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada himpunan Mandelbrot ($z_0 = 0$, $c$ bervariasi), bukan himpunan Julia ($c$ tetap, $z_0$ bervariasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan iterasi 1D dari Bab 6 ke bidang kompleks.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji $z_0 = c$ bukan masalah (karena $z_1 = c$), namun keliru menyimpulkan $c \notin M$ padahal $|z_n|$ masih $\le 2$ (misal $|z_2| = \sqrt{2} \approx 1{,}414$ pada $c = i$).</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Batas berpola</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan batas berpola dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali anatomi utama himpunan Mandelbrot: kardioid utama, umbi periodik (period bulbs), antena, dan salinan mini (minibrot).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kardioid utama ($c$ dengan titik tetap menarik)</li>
    <li>Umbi periode-2 (lingkaran $|c + 1| \lt 1/4$)</li>
    <li>Kompleksitas batas $\partial M$ yang berdimensi fraktal $2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter $c$ berada di kardioid utama bila $c = \frac{\mu}{2} - \frac{\mu^2}{4}$ untuk $|\mu| \lt 1$, dan berada di umbi periode-2 (lingkaran sejati berpusat di $-1$ berjari-jari $1/4$) bila $|c + 1| \lt \frac{1}{4}$. Irisan sumbu riil dengan $M$ adalah tepat interval $[-2, \frac{1}{4}]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Identifikasi kardioid utama sebagai tempat orbit menuju satu titik tetap.</li>
    <li>2. Identifikasi umbi lingkaran di sebelah kiri ($[-1{,}25; -0{,}75]$) sebagai tempat siklus periode-2.</li>
    <li>3. Amati tunas-tunas lebih kecil di sekeliling kardioid yang berkorespondensi dengan periode $3, 4, 5, \dots$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik $c = -1$ tepat menjadi pusat umbi periode-2, sehingga $z_n$ berosilasi antara $0$ dan $-1$. Sementara ujung paling kiri adalah titik Misiurewicz $c = -2$ ($z_1 = -2, z_2 = 2, z_3 = 2, \dots$).</p>
  <p>Latihan: Periksa dari rumus interval riil $[-2, 1/4]$ mengapa $c = 0{,}25$ masih berada di $M$ sementara $c = 0{,}26$ melarikan diri ke tak hingga.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan anatomi menggunakan geometri kardioid dan lingkaran tanpa teori dinamik holomorfik tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kekayaan detail batas berpola sebelum latihan menggambar kasar di Subbab 7.D–7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan Mandelbrot berbentuk sama persis di setiap titik batasnya (keserupaan diri eksak); sebenarnya $M$ hanya kuasi-serupa-diri dengan variasi bentuk antar bagian.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh gambar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh gambar dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami teknik pewarnaan waktu pelarian (escape-time algorithm) dan menggambar peta kasar himpunan Mandelbrot pada kisi koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Algoritma waktu pelarian pada kisi $c = x + yi$</li>
    <li>Arti warna gelap (termasuk $M$) dan gradien warna (kecepatan lolos)</li>
    <li>Contoh perhitungan manual pada kisi $5 \times 5$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam algoritma waktu pelarian dengan batas iterasi $N_{\max}$, warna piksel di $c$ ditentukan oleh bilangan bulat terkecil $n \le N_{\max}$ saat $|z_n| \gt 2$; jika hingga $N_{\max}$ selalu $|z_n| \le 2$, titik diwarnai hitam sebagai anggota $M$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan jendela koordinat, misalnya $x \in [-2, 1]$ dan $y \in [-1{,}5; 1{,}5]$.</li>
    <li>2. Hitung $|z_n|^2$ hingga maksimal $N_{\max} = 5$ langkah untuk tiap titik kisi.</li>
    <li>3. Tandai titik yang bertahan dengan simbol '#' dan titik yang cepat lolos dengan angka langkah pelariannya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi langkah $1$: $c = 0$ bertahan ($\#$), $c = -1$ bertahan ($\#$), $c = -2$ bertahan ($\#$), $c = i$ bertahan ($\#$), sedangkan $c = 1$ lolos di langkah $3$ ($|z_3|=5 > 2$) dan $c = 1+i$ lolos di langkah $2$ ($z_2 = 1+3i, |z_2|=\sqrt{10} > 2$).</p>
  <p>Latihan: Lengkapi tabel status pelarian ($\le 4$ langkah) untuk $c = -1+i$, $c = -1-i$, dan $c = -0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada kisi resolusi sangat rendah agar dapat dikerjakan dengan kalkulator atau tangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori himpunan Mandelbrot dengan visualisasi piksel dan pemetaan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan jumlah iterasi terlalu kecil ($N_{\max} = 3$) lalu mengira semua titik yang belum lolos adalah anggota sejati $M$.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar sketsa dua tingkat himpunan Mandelbrot: tingkat 1 (kardioid utama dan umbi periode-2) serta tingkat 2 (penambahan umbi periode-3 dan antena).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sketsa sumbu riil $[-2, 0{,}25]$ dan sumbu imajiner $[-1{,}2i, 1{,}2i]$</li>
    <li>Proporsi kardioid utama dan lingkaran pusat $(-1,0)$ jari-jari $1/4$</li>
    <li>Penambahan umbi atas-bawah di sekitar $(-0{,}12; \pm 0{,}74)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Umbi periode-3 utama melekat pada kardioid di sekitar titik akar $c = -0{,}125 \pm 0{,}6495i$, dengan pusat umbi berada kira-kira di $c \approx -0{,}12 \pm 0{,}74i$ berjari-jari sekitar $0{,}09$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar bidang kompleks dengan skala $4\text{ cm} = 1$ satuan.</li>
    <li>2. Tingkat 1: plot kardioid utama dari ujung lancip $(0{,}25; 0)$ hingga leher $(-0{,}75; 0)$ serta lingkaran pusat $(-1,0)$ berjari-jari $0{,}25$.</li>
    <li>3. Tingkat 2: tambahkan dua umbi periode-3 di atas-bawah, satu umbi periode-4 di kiri $(-1{,}31; 0)$, serta garis antena hingga $(-2,0)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan skala $4\text{ cm} = 1$ satuan, diameter umbi periode-2 adalah tepat $2\text{ cm}$ (dari $x = -5\text{ cm}$ ke $x = -3\text{ cm}$) dan jarak ujung lancip kanan ke ujung antena kiri adalah $9\text{ cm}$.</p>
  <p>Latihan: Gambarlah sketsa dua tingkat tersebut beserta sumbu koordinat dan label 4 titik uji ($0, -1, i, -2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Sketsa geometris proporsional dua tingkat tanpa detail filamen mikroskopik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian fraktal aljabar sebelum beralih ke fraktal alam di Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar umbi periode-2 terlalu besar atau terpisah dari leher kardioid di $c = -0{,}75$.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Fraktal pada alam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan konsep matematis keserupaan diri statistik dengan bentuk-bentuk kompleks di alam seperti awan, pegunungan, dedaunan, garis pantai, dan sungai.</p>

  <details>
  <summary><h3>A. Bentuk awan dan gunung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bentuk awan dan gunung dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana keserupaan diri statistik (statistical self-similarity) menjelaskan tekstur awan dan profil pegunungan yang tak tertangkap oleh bola atau kerucut Euclid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kutipan terkenal Mandelbrot tentang awan, gunung, dan petir</li>
    <li>Keserupaan diri statistik vs keserupaan diri eksak</li>
    <li>Model permukaan Brown fraksional (fBm) secara konseptual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan bentuk deterministik, fraktal alam memenuhi keserupaan diri statistik: distribusi peluang tinggi-rendah $\Delta h(\Delta x)$ berskala sebagai $\Delta h \propto (\Delta x)^H$ dengan eksponen Hurst $H \in (0,1)$, yang menghasilkan dimensi permukaan $D = 3 - H$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Amati foto atau siluet punggung gunung pada dua tingkat pembesaran.</li>
    <li>2. Perhatikan bahwa siluet kecil bukit memiliki kekasaran statistik mirip dengan siluet pegunungan besar.</li>
    <li>3. Hubungkan nilai $H$ kecil (kasar) dengan dimensi $D$ mendekati $3$ (untuk permukaan) atau $2$ (untuk profil kurva).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Punggung gunung dengan eksponen $H = 0{,}7$ memiliki profil 2D berdimensi $D_{\text{profil}} = 2 - 0{,}7 = 1{,}3$, sedangkan permukaan pegunungannya berdimensi $D_{\text{permukaan}} = 3 - 0{,}7 = 2{,}3$.</p>
  <p>Latihan: Jika sebuah awan kumulus yang sangat bergerigi memiliki eksponen $H = 0{,}35$, taksirlah dimensi permukaan fraktalnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep eksponen Hurst diperkenalkan sebagai hukum penskalaan empiris tanpa kalkulus stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengawali pembahasan fraktal alam sebelum membahas daun pakis (Subbab 8.B) dan garis pantai (Subbab 8.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan sebuah awan atau gunung memiliki salinan yang persis sama bentuknya secara identik saat diperbesar.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Pola daun dan pakis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pola daun dan pakis dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis struktur tulang daun dan pelepah pakis sebagai sistem percabangan iteratif yang efisien dalam penangkapan cahaya dan distribusi nutrisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keserupaan afine (skala berbeda antar sumbu dan rotasi)</li>
    <li>Empat transformasi pembentuk pakis Barnsley (batang, anak daun utama, anak kiri, anak kanan)</li>
    <li>Efisiensi ruang pengisian daun tanpa tumpang-tindih berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Pakis Barnsley dibangun oleh $4$ transformasi afine $w_i(x,y) = A_i \begin{pmatrix}x\\y\end{pmatrix} + b_i$: $w_1$ membentuk batang (probabilitas $0{,}01$), $w_2$ membentuk pelepah mengecil berputar sedikit ($0{,}85$), dan $w_3, w_4$ membentuk anak daun kiri dan kanan ($0{,}07$ masing-masing).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Identifikasi sumbu tulang daun utama dan anak-anak daunnya.</li>
    <li>2. Amati bahwa setiap anak daun memiliki susunan anak-anak daun lebih kecil yang hampir serupa dengan keseluruhan pelepah.</li>
    <li>3. Bandingkan sudut kemiringan daun kiri-kanan dengan sumbu utama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $w_2(x,y) = (0{,}85x + 0{,}04y,\; -0{,}04x + 0{,}85y + 1{,}6)$, faktor skala sekitar $0{,}85$ mengecilkan dan menggeser pelepah ke atas sebesar $1{,}6$ satuan sambil sedikit memiringkannya.</p>
  <p>Latihan: Amati sehelai daun pakis atau daun pepaya/kelor asli, lalu hitung berapa tingkat percabangan yang masih terlihat jelas dengan mata telanjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus matriks probabilistik permainan kekacauan secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan proyek mini Bab 18 (pohon fraktal) dan contoh di Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap daun nyata harus bercabang hingga tingkat tak hingga; pertumbuhan sel tumbuhan berhenti pada skala mikrometer.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Garis pantai dan sungai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan garis pantai dan sungai dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan paradoks garis pantai Richardson-Mandelbrot: panjang terukur garis pantai bergantung pada panjang penggaris (resolusi ukur).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksperimen Lewis Fry Richardson pada garis pantai Britania dan Afrika Selatan</li>
    <li>Hukum pangkat $L(\varepsilon) = C \cdot \varepsilon^{1-D}$</li>
    <li>Perbedaan pantai berbatu kasar ($D \approx 1{,}25$) dan pantai berpasir landai ($D \approx 1{,}02$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika garis pantai diukur menggunakan jangka atau penggaris berpanjang $\varepsilon$, maka banyaknya langkah $N(\varepsilon)$ dan panjang total terukur $L(\varepsilon) = N(\varepsilon) \cdot \varepsilon$ memenuhi $L(\varepsilon) \approx C \cdot \varepsilon^{1-D}$ dengan $D \ge 1$ adalah dimensi fraktal pantai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Ukur panjang garis pantai di peta menggunakan langkah jangka $\varepsilon_1$ dan hitung $L(\varepsilon_1) = N_1 \varepsilon_1$.</li>
    <li>2. Ulangi dengan langkah lebih kecil $\varepsilon_2 = \varepsilon_1 / 2$ dan hitung $L(\varepsilon_2) = N_2 \varepsilon_2$.</li>
    <li>3. Hitung dimensi fraktal $D = 1 - \frac{\ln(L(\varepsilon_2)/L(\varepsilon_1))}{\ln(\varepsilon_2/\varepsilon_1)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pantai barat Britania ($D \approx 1{,}25$), memperkecil ukuran jangka menjadi sepersepuluh ($\varepsilon_2 = 0{,}1\varepsilon_1$) melipatgandakan panjang terukur sebesar $10^{0{,}25} \approx 1{,}78$ kali lipat!</p>
  <p>Latihan: Jika $L(10\text{ km}) = 200\text{ km}$ dan $L(2{,}5\text{ km}) = 282{,}8\text{ km}$, berapakah taksiran dimensi fraktal garis pantai tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengukuran 2D dari peta tanpa membahas efek pasang surut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan analisis detail cabang sungai dan pantai pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan 'panjang pasti' suatu garis pantai tanpa menyebutkan resolusi atau skala penggaris $\varepsilon$ yang digunakan.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Sungai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan sungai dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pola percabangan jaringan sungai (dendritik) dan sifat pengisian daerah aliran sungai (DAS).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola aliran dendritik menyerupai pohon</li>
    <li>Hukum Hack tentang hubungan panjang sungai dan luas DAS</li>
    <li>Perbedaan cabang sungai dan kelokan (meander)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut hukum empiris Hack, panjang sungai utama $L$ berskala dengan luas daerah aliran sungai $A$ mengikuti $L \propto A^h$ dengan $h \approx 0{,}56 - 0{,}60$ (lebih besar dari $0{,}5$ karena kelokan sungai bersifat fraktal berdimensi $D = 2h \approx 1{,}12 - 1{,}20$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Telusuri peta daerah aliran sungai dari muara menuju hulu.</li>
    <li>2. Catat pertemuan anak-anak sungai menjadi sungai lebih besar.</li>
    <li>3. Amati kemiripan sudut pertemuan dan kerapatan percabangan di tiap sub-DAS.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika luas DAS meningkat $100$ kali lipat dan $h = 0{,}58$, maka panjang sungai utamanya meningkat bukan $10$ kali lipat, melainkan $100^{0{,}58} \approx 14{,}45$ kali lipat.</p>
  <p>Latihan: Hitung perbandingan panjang dua sungai apabila luas DAS sungai kedua $16$ kali luas DAS sungai pertama dengan $h = 0{,}6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis hidrologi disederhanakan pada aspek geometri jaringan aliran.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diperdalam dengan klasifikasi urutan cabang (Horton-Strahler) pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rasio panjang terhadap akar luas DAS selalu konstan ($h=0{,}5$) seperti bangun Euclid sebangun.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa contoh dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan berbagai objek alam (awan, kembang kol, brokoli Romanesco, paru-paru, pembuluh darah) untuk membedakan mana yang benar-benar berskala fraktal dan mana yang hanya bertekstur acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria objek alam disebut fraktal terbatas (natural fractal)</li>
    <li>Rentang skala berlakunya hukum pangkat (cut-off bawah dan atas)</li>
    <li>Contoh biologis: bronkus paru-paru dan brokoli Romanesco</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu objek alam disebut fraktal alami apabila sifat penskalaan $N(\varepsilon) \propto \varepsilon^{-D}$ berlaku konsisten melintasi sedikitnya satu hingga dua orde magnitudo antara batas bawah $\varepsilon_{\min}$ dan batas atas $\varepsilon_{\max}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan ukuran terkecil $\varepsilon_{\min}$ dan terbesar $\varepsilon_{\max}$ objek.</li>
    <li>2. Periksa apakah pola bentuknya berulang melintasi paling tidak 2 tingkat skala.</li>
    <li>3. Nyatakan rentang skala tempat dimensi fraktal $D$ berlaku.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Brokoli Romanesco menunjukkan spiral tunas yang berulang hingga 3–4 tingkat skala; sebaliknya, batu bata yang ditumpuk seragam tidak memiliki variasi detail pada skala lebih kecil dan bukan fraktal.</p>
  <p>Latihan: Evaluasi dua foto benda alam (misal petir vs lingkaran pelangi) dan jelaskan mana yang menunjukkan keserupaan diri statistik.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi berbasis ciri geometris dan rentang skala tanpa instrumen laboratorium.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih ketajaman klasifikasi sebelum pengukuran kuantitatif di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melabeli semua gambar yang tampak rumit atau acak sebagai fraktal tanpa memeriksa ada tidaknya pola pengulangan lintas skala.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa pola dengan kertas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa pola dengan kertas dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan pengukuran garis pantai atau daun pada peta/cetakan di atas kertas menggunakan metode jangka (divider) dan kotak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik jangka (divider method) pada garis peta</li>
    <li>Perbandingan hasil metode jangka vs metode kotak</li>
    <li>Pembuatan tabel $( \varepsilon, N(\varepsilon), L(\varepsilon) )$ di kertas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada metode jangka, busur berjari-jari $\varepsilon$ diputar berurutan menyusuri kurva; bila sisa akhir diabaikan atau diestimasi pecahan $p \in [0,1)$, panjang terukur adalah $L(\varepsilon) = (N + p)\varepsilon$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Siapkan peta pulau atau gambar daun besar di atas kertas.</li>
    <li>2. Atur bukaan jangka pada $\varepsilon = 4\text{ cm}$, langkahkan menyusuri tepi kurva dari ujung awal ke ujung akhir.</li>
    <li>3. Ulangi dengan $\varepsilon = 2\text{ cm}$ dan $\varepsilon = 1\text{ cm}$, lalu catat kenaikan total panjangnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cetak garis pantai pulau sederhana, $\varepsilon = 4\text{ cm}$ memerlukan $6$ langkah ($24\text{ cm}$); $\varepsilon = 2\text{ cm}$ memerlukan $14$ langkah ($28\text{ cm}$); $\varepsilon = 1\text{ cm}$ memerlukan $33$ langkah ($33\text{ cm}$), menunjukkan tren $D \approx 1{,}23$.</p>
  <p>Latihan: Hitung estimasi dimensi $D$ dari dua pengukuran terakhir ($28\text{ cm}$ pada $2\text{ cm}$ dan $33\text{ cm}$ pada $1\text{ cm}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Eksperimen meja sederhana menggunakan jangka dan penggaris.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis pantai dan sungai yang lebih spesifik di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melangkahkan jangka dengan melompati teluk atau semenanjung besar akibat tarikan garis lurus yang tidak mengikuti alur kelokan.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Cabang sungai dan pantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperdalam analisis kuantitatif pada dua kasus fraktal alam terpenting: hierarki percabangan sungai dan struktur garis pantai serta delta.</p>

  <details>
  <summary><h3>A. Pola bercabang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pola bercabang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal sistem penomoran tingkat cabang sungai (orde Strahler) dan hukum percabangan Horton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penentuan orde aliran Strahler (1, 2, 3, ...)</li>
    <li>Rasio percabangan $R_b = N_\omega / N_{\omega+1}$</li>
    <li>Mengapa rasio percabangan $R_b$ hampir konstan di suatu DAS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem Strahler: sungai hulu tanpa cabang berorde $1$; pertemuan dua sungai berorde sama $\omega$ membentuk orde $\omega + 1$; pertemuan dua orde berbeda mempertahankan orde yang lebih besar. Rasio percabangan Horton didefinisikan sebagai $R_b = \frac{N_\omega}{N_{\omega+1}}$ dengan $N_\omega$ jumlah segmen berorde $\omega$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Beri label angka $1$ pada seluruh ujung sungai terkecil (hulu).</li>
    <li>2. Ikuti ke hilir: bila $1$ bertemu $1$, tulis $2$; bila $1$ bertemu $2$, tetap $2$.</li>
    <li>3. Hitung $N_1, N_2, N_3, \dots$ dan tentukan nisbah $N_1/N_2$ serta $N_2/N_3$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suatu sub-DAS memiliki $N_1 = 27$ sungai orde-1, $N_2 = 9$ sungai orde-2, $N_3 = 3$ sungai orde-3, dan $N_4 = 1$ sungai utama orde-4, maka rasio percabangannya tepat konstan $R_b = 3$.</p>
  <p>Latihan: Gambar jaringan pohon sungai dengan $8$ ujung orde-1 yang bertemu berpasangan simetris, lalu tentukan orde sungai utamanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada topologi jaringan sungai terarah tanpa menghitung debit air.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep jaringan sungai dari Bab 8 dan menyiapkan rasio panjang cabang di Subbab 9.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan orde sungai saat anak sungai orde-1 bermuara ke sungai utama orde-3 (seharusnya tetap orde-3).</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan panjang cabang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perbandingan panjang cabang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio panjang rata-rata cabang antar orde (Hukum Panjang Horton) dan mengaitkannya dengan dimensi fraktal jaringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio panjang cabang $R_L = \bar{L}_{\omega+1} / \bar{L}_\omega$</li>
    <li>Hubungan dimensi fraktal jaringan sungai $D = \frac{\ln R_b}{\ln R_L}$</li>
    <li>Interpretasi jaringan yang mengisi wilayah secara merata ($D \approx 2$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila panjang rata-rata segmen orde $\omega$ adalah $\bar{L}_\omega$ dengan rasio panjang $R_L = \bar{L}_{\omega+1}/\bar{L}_\omega$, maka dimensi fraktal jaringan percabangan adalah $D = \frac{\ln R_b}{\ln R_L}$ (untuk aliran yang merata mengisi bidang, umumnya $R_b \approx 4$ dan $R_L \approx 2$, sehingga $D \approx 2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Hitung panjang rata-rata $\bar{L}_1, \bar{L}_2, \bar{L}_3$ pada setiap orde.</li>
    <li>2. Hitung $R_L = \bar{L}_2 / \bar{L}_1$ (atau rata-rata rasio antar tingkat).</li>
    <li>3. Hitung dimensi jaringan menggunakan $D = \frac{\ln R_b}{\ln R_L}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam suatu DAS dengan $R_b = 3{,}8$ dan $R_L = 2{,}0$, diperoleh $D = \frac{\ln 3{,}8}{\ln 2{,}0} \approx \frac{1{,}335}{0{,}693} \approx 1{,}93$, menandakan cabang sungai menjangkau hampir seluruh bidang tangkapan air.</p>
  <p>Latihan: Jika $R_b = 4{,}5$ dan $R_L = 2{,}2$, hitunglah dimensi jaringan sungainya.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan perbedaan kemiringan medan atau lapisan batuan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus logaritma Bab 5 langsung pada data geografi hidrologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan total panjang seluruh cabang orde $\omega$ alih-alih panjang rata-rata per cabang $\bar{L}_\omega$.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Contoh delta sungai</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh delta sungai dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bentuk delta sungai dan estuari yang menyebar di muara sebagai proses percabangan terbalik (distributary network) dan pertumbuhan beragregasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan cabang hulu (tributary) dan cabang delta (distributary)</li>
    <li>Kemiripan bentuk delta dengan pola DLA (Diffusion-Limited Aggregation)</li>
    <li>Pengukuran kerumitan tepi pulau-pulau sedimen di delta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jaringan delta yang bercabang menuju laut, hukum daya tahan hidraulik membuat luas penampang total cabang anak mendekati luas penampang sungai induk (hukum Da Vinci untuk percabangan): $d_0^\alpha \approx d_1^\alpha + d_2^\alpha$ dengan $\alpha \approx 2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Amati peta delta (misal Delta Mahakam atau Sungai Nil).</li>
    <li>2. Hitung banyaknya cabang alur keluar di tiga jarak radial dari titik pecah pertama.</li>
    <li>3. Periksa kelestarian lebar kuadrat $\sum w_i^2$ sebelum dan sesudah percabangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sungai berlebar $200\text{ m}$ terpecah menjadi dua cabang yang seimbang menurut hukum $\alpha=2$, masing-masing cabang berlebar $200/\sqrt{2} \approx 141{,}4\text{ m}$ (jumlah lebar membesar dari $200$ ke $282{,}8\text{ m}$, namun luas penampang kuadratnya tetap $40.000$).</p>
  <p>Latihan: Jika satu alur berlebar $100\text{ m}$ terpecah menjadi satu cabang utama $80\text{ m}$ dan satu cabang kecil, berapakah perkiraan lebar cabang kecilnya menurut aturan $\alpha=2$?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan konseptual tanpa pemodelan hidrodinamika sedimen.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan simetri terbalik antara pengumpulan air di hulu dan penyebaran sedimen di muara.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penjumlahan lebar cabang harus tepat sama dengan lebar sungai induk ($100 = 80 + 20$); kenyataannya hubungan yang mendekati konstan adalah jumlah kuadrat lebar ($d^2$) atau pangkat $\sim 2$–$2{,}5$.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Menilai kemiripan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menilai kemiripan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tingkat kemiripan fraktal dua garis pantai atau dua pola sungai menggunakan nilai dimensi $D$ dan bentuk distribusinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan dua kurva pantai berdasar $D$ yang berbeda</li>
    <li>Keterbatasan dimensi tunggal (dua bentuk berbeda bisa punya $D$ sama)</li>
    <li>Penggunaan faktor pra-skala (lacunarity / kekosongan) secara sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua bangun fraktal dapat memiliki dimensi fraktal $D$ yang sama namun tekstur berbeda; ukuran komplementer yang disebut *lacunarity* mengukur seberapa besar celah atau lubang di dalam pola tersebut pada skala $\varepsilon$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Hitung atau bandingkan nilai $D$ dari dua gambar garis pantai.</li>
    <li>2. Periksa apakah ukuran celah teluknya seragam (lacunarity rendah) atau sangat bervariasi antara teluk raksasa dan teluk kecil (lacunarity tinggi).</li>
    <li>3. Simpulkan kemiripan struktur keduanya berdasarkan $D$ dan sebaran celahnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu pantai fjord yang penuh celah sempit dalam dan suatu pulau karang dengan beberapa teluk besar bisa sama-sama mencatat $D \approx 1{,}30$, namun distribusi ukuran celah (lacunarity) keduanya tampak jelas berbeda.</p>
  <p>Latihan: Jelaskan mengapa mengetahui $D = 1{,}5$ saja belum cukup untuk merekonstruksi bentuk asli sebuah sungai.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep lacunarity dijelaskan secara kualitatif tanpa rumus varians momen kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian fraktal alam sebelum transisi besar menuju Topologi Awal di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua bentuk pasti identik hanya karena nilai dimensi fraktalnya sama.</p>

  <p><strong>Sumber:</strong> Sumber: Mandelbrot, B. B. (1982). *The Fractal Geometry of Nature*, hlm. 1–20 (https://lab.semi.ac.cn/library/upload/files/2019/1/412557940.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan ciri bentuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menuliskan ciri bentuk dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan laporan ringkas karakteristik fraktal dari suatu sistem pantai atau sungai nyata (rentang skala, dimensi $D$, rasio $R_b$, dan batas berlakunya).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format deskripsi kuantitatif fraktal alam</li>
    <li>Penentuan batas validitas skala (cut-off)</li>
    <li>Rangkuman perbedaan fraktal alam vs fraktal matematis murni</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan ciri bentuk fraktal alam wajib memuat: (1) kisaran skala $\varepsilon \in [\varepsilon_{\min}, \varepsilon_{\max}]$, (2) nilai estimasi dimensi $D$ beserta metode ukur (jangka atau box-counting), dan (3) rasio percabangan jika berbentuk pohon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Kumpulkan data ukuran skala dan hasil cacahan.</li>
    <li>2. Hitung $D$ dan periksa konsistensinya pada minimal tiga skala berbeda.</li>
    <li>3. Tuliskan kalimat ringkas yang menyatakan nilai $D$, rentang skala, dan ciri fisik utamanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Garis pantai pulau X pada peta skala 1:500.000 menunjukkan keserupaan diri statistik pada rentang $\varepsilon \in [1\text{ km}, 16\text{ km}]$ dengan estimasi dimensi box-counting $D \approx 1{,}24$, mencerminkan pesisir berbatu dengan teluk berjenjang.'</p>
  <p>Latihan: Susun deskripsi tiga baris untuk jaringan sungai dengan $R_b = 3{,}6$, $R_L = 1{,}9$, pada skala peta $1:100.000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis ringkas hasil pengamatan peta dan model kertas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup bagian pertama buku (Fraktal, Bab 1–9) sebelum masuk ke bagian kedua (Topologi Awal, Bab 10–18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan nilai $D$ seolah berlaku untuk segala skala hingga ukuran atom tanpa mencantumkan rentang skala pengamatan.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengertian ruang topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memulai bagian kedua buku dengan memperkenalkan ruang topologi secara intuitif dan aksiomatik tanpa bergantung pada jarak.</p>

  <details>
  <summary><h3>A. Himpunan dengan kedekatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan himpunan dengan kedekatan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami gagasan kedekatan (nearness) dan ketetanggaan tanpa menggunakan ukuran jarak atau panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi dari geometri kaku (metrik) ke geometri lentur (topologi)</li>
    <li>Gagasan lingkungan (neighborhood) suatu titik</li>
    <li>Mengapa kelenturan mempertahankan sifat kedekatan tanpa panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu topologi $\tau$ pada himpunan $X$ adalah keluarga himpunan bagian $X$ (disebut himpunan terbuka) yang memenuhi tiga aksioma: (1) $\emptyset, X \in \tau$; (2) gabungan sembarang himpunan dalam $\tau$ berada di $\tau$; dan (3) irisan berhingga himpunan dalam $\tau$ berada di $\tau$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan himpunan semesta $X$ yang menjadi ruang dasar.</li>
    <li>2. Daftar koleksi $\tau \subseteq \mathcal{P}(X)$ yang ditetapkan sebagai himpunan terbuka.</li>
    <li>3. Verifikasi ketiga aksioma topologi: memuat $\emptyset$ dan $X$, tertutup terhadap gabungan sembarang, dan tertutup terhadap irisan berhingga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $X = \{a, b\}$, koleksi $\tau = \{\emptyset, \{a\}, \{a,b\}\}$ (ruang Sierpinski) adalah topologi yang sah karena $\emptyset \cup \{a\} = \{a\}$ dan $\{a\} \cap \{a,b\} = \{a\}$. Sebaliknya $\{\emptyset, \{a\}, \{b\}\}$ bukan topologi karena $\{a\} \cup \{b\} = \{a,b\}$ tidak ada di dalamnya.</p>
  <p>Latihan: Periksa apakah $\tau = \{\emptyset, \{1\}, \{1,2\}, \{1,2,3\}\}$ merupakan topologi pada $X = \{1,2,3\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ruang hingga kecil dan himpunan bagian garis riil sebagai pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan formal bagi seluruh Bab 11–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap irisan tak hingga himpunan terbuka pasti tetap terbuka; padahal pada $\mathbb{R}$, $\bigcap_{n=1}^{\infty} (-1/n, 1/n) = \{0\}$ tidak terbuka.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Contoh ruang sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh ruang sederhana dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal beragam contoh topologi pada himpunan hingga maupun tak hingga, termasuk topologi trivial, diskret, dan kofinit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Topologi trivial $\tau_{\text{ind}} = \{\emptyset, X\}$ dan topologi diskret $\tau_{\text{disk}} = \mathcal{P}(X)$</li>
    <li>Topologi biasa pada $\mathbb{R}$ yang dibangkitkan interval terbuka $(a,b)$</li>
    <li>Topologi kofinit pada himpunan tak hingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan $X$, topologi paling kasar adalah $\tau_{\text{ind}} = \{\emptyset, X\}$ dan paling halus adalah $\tau_{\text{disk}} = \mathcal{P}(X)$. Basis $\mathcal{B}$ membangkitkan topologi $\tau$ bila setiap $U \in \tau$ adalah gabungan anggota $\mathcal{B}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Untuk topologi hingga dengan 2 atau 3 unsur, daftarkan semua koleksi yang memenuhi 3 aksioma.</li>
    <li>2. Untuk $\mathbb{R}$, gunakan interval $(a, b)$ sebagai basis himpunan terbuka.</li>
    <li>3. Bandingkan mana topologi yang lebih halus (memuat lebih banyak himpunan terbuka).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $X = \{1,2\}$, terdapat tepat $4$ topologi berbeda: $\{\emptyset, X\}$, $\{\emptyset, \{1\}, X\}$, $\{\emptyset, \{2\}, X\}$, dan $\mathcal{P}(X)$. Pada $X = \{1,2,3\}$, terdapat $29$ topologi berbeda.</p>
  <p>Latihan: Tuliskan seluruh topologi pada $X = \{1,2,3\}$ yang tepat memuat $3$ himpunan anggota.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi topologi hasil kali (product topology) tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembedaan ruang metrik dan ruang non-metrik di Subbab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pada satu himpunan $X$ hanya ada satu cara mendefinisikan topologi.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan dengan jarak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perbandingan dengan jarak dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ruang metrik $(X, d)$ dengan ruang topologi $(X, \tau)$ serta memahami mengapa dua jarak berbeda dapat menghasilkan topologi yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bola terbuka $B_d(x, r) = \{y \in X : d(x,y) \lt r\}$</li>
    <li>Metrik Euclid vs metrik taksi (Manhattan) pada $\mathbb{R}^2$</li>
    <li>Eksistensi ruang topologi yang tidak dapat dimetrikkan (non-metrizable)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap metrik $d$ menginduksi topologi $\tau_d$ dengan basis bola terbuka $B_d(x, r)$. Dua metrik $d_1, d_2$ menghasilkan topologi yang sama bila terdapat konstanta $c_1, c_2 \gt 0$ sehingga $c_1 d_1(x,y) \le d_2(x,y) \le c_2 d_1(x,y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambarkan bola terbuka $B_d((0,0), 1)$ untuk metrik Euclid (cakram bulat) dan metrik taksi (belah ketupat).</li>
    <li>2. Tunjukkan bahwa di dalam setiap cakram bulat terdapat belah ketupat kecil dan sebaliknya.</li>
    <li>3. Simpulkan bahwa kedua metrik membangkitkan himpunan terbuka yang persis sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}^2$, metrik Euclid $d_2$ dan metrik taksi $d_1((x_1,y_1),(x_2,y_2)) = |x_1-x_2|+|y_1-y_2|$ memenuhi $d_2 \le d_1 \le \sqrt{2}\,d_2$, sehingga topologinya identik meskipun bentuk bola satuannya berbeda! Sebaliknya, ruang Sierpinski $\{\emptyset, \{a\}, \{a,b\}\}$ bukan ruang metrik karena $a$ dan $b$ tidak dapat dipisahkan oleh dua lingkungan terbuka yang saling lepas (gagal aksioma Hausdorff).</p>
  <p>Latihan: Gambar bola terbuka berpusat di $(0,0)$ berjari-jari $1$ untuk metrik maksimum $d_\infty(x,y) = \max(|x_1-y_1|, |x_2-y_2|)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan metrik standar di $\mathbb{R}^2$ tanpa membuktikan teorema metrisasi Urysohn.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa topologi lebih umum dan mendasar daripada geometri metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jika bentuk bola terbuka berbeda (lingkaran vs persegi), maka topologinya pasti berbeda.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Memperkenalkan istilah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memperkenalkan istilah dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai kosakata dasar topologi: titik interior, titik batas (boundary), penutup (closure), dan lingkungan titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interior $\operatorname{int}(A)$, penutup $\overline{A}$, dan batas $\partial A = \overline{A} \setminus \operatorname{int}(A)$</li>
    <li>Titik limit (accumulation point) vs titik terisolasi</li>
    <li>Hubungan pelengkap antara terbuka dan tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $A \subseteq X$: $\operatorname{int}(A)$ adalah gabungan semua himpunan terbuka di dalam $A$; $\overline{A}$ adalah irisan semua himpunan tertutup yang memuat $A$; dan $\partial A = \overline{A} \cap \overline{X \setminus A}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan bagian dalam terbesar yang termuat di $A$ untuk memperoleh $\operatorname{int}(A)$.</li>
    <li>2. Tambahkan semua titik batas yang menempel pada $A$ untuk memperoleh $\overline{A}$.</li>
    <li>3. Hitung selisih $\overline{A} \setminus \operatorname{int}(A)$ untuk memperoleh batas $\partial A$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\mathbb{R}$ dengan topologi biasa, untuk interval setengah terbuka $A = [0, 1)$, diperoleh $\operatorname{int}(A) = (0, 1)$, $\overline{A} = [0, 1]$, dan $\partial A = \{0, 1\}$. Sedangkan untuk himpunan bilangan rasional $\mathbb{Q} \subset \mathbb{R}$, $\operatorname{int}(\mathbb{Q}) = \emptyset$ dan $\overline{\mathbb{Q}} = \mathbb{R}$, sehingga $\partial \mathbb{Q} = \mathbb{R}$!</p>
  <p>Latihan: Tentukan $\operatorname{int}(A)$, $\overline{A}$, dan $\partial A$ untuk cakram $A = \{(x,y) \in \mathbb{R}^2 : 1 \lt x^2+y^2 \le 4\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi operasional dan contoh pada $\mathbb{R}$ serta $\mathbb{R}^2$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembahasan khusus himpunan terbuka dan tertutup pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik batas $\partial A$ harus selalu merupakan anggota himpunan $A$.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan lingkungan terbuka, batas, dan penyusutan metrik pada diagram bidang dua tingkat (skala kasar dan diperbesar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggambar bola terbuka bersarang di sekitar titik batas vs titik interior</li>
    <li>Memperbesar lingkungan di sekitar pojok dan tepi himpunan</li>
    <li>Membedakan titik dalam (bola muat penuh) dan titik batas (bola memotong dalam dan luar)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu titik $p$ merupakan titik interior $A$ jika dan hanya jika pada skala pembesaran tertentu terdapat $\varepsilon \gt 0$ sehingga seluruh bola $B(p, \varepsilon) \subseteq A$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar bangun setengah terbuka (misal persegi dengan dua sisi garis putus-putus dan dua sisi garis penuh).</li>
    <li>2. Pada tingkat 1, tandai tiga titik uji: di tengah, di garis penuh, dan di garis putus-putus.</li>
    <li>3. Pada tingkat 2 (zoom in), gambar lingkaran $\varepsilon$ di tiap titik untuk melihat apakah seluruh lingkaran masuk ke dalam persegi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada persegi $[0, 2) \times [0, 2)$, titik $(1,1)$ memiliki lingkaran berjari-jari $0{,}5$ yang seluruhnya di dalam; titik $(0,1)$ dan $(2,1)$ selalu memiliki lingkaran yang terbelah masuk-keluar, menandakan keduanya berada di $\partial A$.</p>
  <p>Latihan: Gambar dua tingkat zoom di sekitar titik $(0,0)$ untuk himpunan $S = \{(x,y) : x^2+y^2 \lt 1\} \cup \{(2,0)\}$ dan klasifikasikan $(2,0)$ sebagai titik terisolasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi dilakukan pada bidang $\mathbb{R}^2$ dengan topologi Euclid standar.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi geometri himpunan terbuka sebelum masuk ke sifat formal di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis batas putus-putus dan garis batas penuh tanpa menjelaskan artinya terhadap keanggotaan titik.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Himpunan terbuka dan tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi, sifat aljabar, serta kesalahpahaman umum mengenai himpunan terbuka, tertutup, dan clopen.</p>

  <details>
  <summary><h3>A. Definisi himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan definisi himpunan terbuka dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami karakterisasi himpunan terbuka melalui lingkungan titik dan sifatnya terhadap operasi gabungan serta irisan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan terbuka di ruang metrik dan ruang topologi</li>
    <li>Mengapa interval $(a, b)$ terbuka sedangkan $[a, b]$ tidak</li>
    <li>Sifat tertutup terhadap gabungan tak berhingga dan irisan berhingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang metrik $(X, d)$, himpunan $U \subseteq X$ terbuka jika untuk setiap $x \in U$ terdapat $r \gt 0$ sedemikian sehingga $B_d(x, r) \subseteq U$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Ambil sembarang titik $x \in U$.</li>
    <li>2. Cari jarak minimum ke batas luar $U$ untuk menentukan jari-jari $r \gt 0$.</li>
    <li>3. Tunjukkan bahwa setiap titik berjarak $\lt r$ dari $x$ masih tetap berada di dalam $U$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interval $(0, 1) \subset \mathbb{R}$ terbuka karena untuk setiap $x \in (0,1)$, kita dapat memilih $r = \min(x, 1-x) \gt 0$ sehingga $(x-r, x+r) \subseteq (0,1)$. Sebaliknya, $(0, 1]$ tidak terbuka karena di $x=1$ tidak ada $r \gt 0$ yang membuat $(1-r, 1+r) \subseteq (0,1]$.</p>
  <p>Latihan: Buktikan bahwa himpunan $\{(x,y) \in \mathbb{R}^2 : y \gt x\}$ adalah himpunan terbuka di $\mathbb{R}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada himpunan di $\mathbb{R}$ dan $\mathbb{R}^2$ dengan topologi standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan dual bagi definisi himpunan tertutup pada Subbab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 'terbuka' dan 'tertutup' saling berlawanan seperti pintu; himpunan dapat tidak terbuka sekaligus tidak tertutup (misal $[0, 1)$).</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Definisi himpunan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan definisi himpunan tertutup dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami himpunan tertutup sebagai komplemen himpunan terbuka dan melalui sifat memuat semua titik limitnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $F$ tertutup $\iff X \setminus F$ terbuka</li>
    <li>Karakterisasi barisan konvergen / titik limit</li>
    <li>Himpunan clopen (sekaligus terbuka dan tertutup)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $F \subseteq X$ disebut tertutup jika komplemennya $X \setminus F$ terbuka, atau secara ekuivalen dalam ruang metrik: setiap barisan $(x_n) \subset F$ yang konvergen ke $x \in X$ memenuhi $x \in F$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Untuk menguji apakah $F$ tertutup, periksa apakah komplemen $X \setminus F$ terbuka.</li>
    <li>2. Alternatif metrik: uji apakah ada barisan di $F$ yang limitnya keluar dari $F$.</li>
    <li>3. Jika tidak ada limit yang lolos keluar, maka $F$ tertutup.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan $[0, 1]$ tertutup karena komplemennya $(-\infty, 0) \cup (1, \infty)$ adalah gabungan dua interval terbuka. Sebaliknya, $(0, 1]$ tidak tertutup karena barisan $x_n = 1/n \in (0, 1]$ konvergen ke $0 \notin (0, 1]$. Di $\mathbb{R}$ terhubung, hanya $\emptyset$ dan $\mathbb{R}$ yang bersifat *clopen*.</p>
  <p>Latihan: Tentukan apakah himpunan $\{1/n : n \in \mathbb{Z}^+\}$ tertutup di $\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Heine-Borel tentang kekompakan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada contoh garis bilangan di Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan himpunan pasti tertutup hanya karena tampak 'tidak terbuka', misalnya $[0, 1)$.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Contoh pada garis bilangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh pada garis bilangan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan berbagai himpunan bagian garis bilangan riil $\mathbb{R}$ (interval, himpunan hingga, $\mathbb{Z}$, $\mathbb{Q}$, debu Cantor) ke dalam terbuka, tertutup, keduanya, atau bukan keduanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi 4 kategori himpunan di $\mathbb{R}$</li>
    <li>Sifat tertutup dari debu Cantor sebagai irisan tak hingga himpunan tertutup</li>
    <li>Sifat $\mathbb{Q}$ dan $\mathbb{R} \setminus \mathbb{Q}$ yang bukan terbuka maupun tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Debu Cantor $C = \bigcap_{n=0}^{\infty} C_n$ adalah irisan tak berhingga dari gabungan berhingga interval tertutup $C_n$; karena irisan sembarang himpunan tertutup selalu tertutup, $C$ adalah himpunan tertutup (berinterior kosong).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Periksa $\operatorname{int}(A) = A$ untuk menguji keterbukaan.</li>
    <li>2. Periksa $\overline{A} = A$ untuk menguji ketertutupan.</li>
    <li>3. Klasifikasikan: hanya terbuka, hanya tertutup, clopen, atau bukan keduanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di $\mathbb{R}$: $(2, 5)$ terbuka saja; $\{1, 3, 7\}$ dan $\mathbb{Z}$ tertutup saja (komplemen $\mathbb{Z}$ adalah $\bigcup_{n\in\mathbb{Z}}(n, n+1)$ yang terbuka); $\emptyset$ dan $\mathbb{R}$ clopen; $[2, 5)$ dan $\mathbb{Q}$ bukan terbuka dan bukan tertutup.</p>
  <p>Latihan: Klasifikasikan himpunan $\{0\} \cup [1, 2)$ dan himpunan $\bigcup_{n=1}^{\infty} (2n, 2n+1)$ di $\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua contoh berada pada $\mathbb{R}$ dengan topologi standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali debu Cantor dari Bab 1 dengan sifat topologi himpunan tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan hingga titik seperti $\{1, 2, 3\}$ terbuka karena terpisah satu sama lain; di $\mathbb{R}$ standar, titik tunggal selalu tertutup dan tidak terbuka.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa sifat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa sifat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketertutupan koleksi himpunan terbuka dan tertutup terhadap operasi gabungan dan irisan (berhingga vs tak berhingga).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungan sembarang terbuka = terbuka; irisan berhingga terbuka = terbuka</li>
    <li>Irisan sembarang tertutup = tertutup; gabungan berhingga tertutup = tertutup</li>
    <li>Contoh tandingan untuk irisan tak berhingga terbuka dan gabungan tak berhingga tertutup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan Hukum De Morgan, $X \setminus \bigcap_{\alpha} F_\alpha = \bigcup_{\alpha} (X \setminus F_\alpha)$ menunjukkan irisan sembarang himpunan tertutup adalah tertutup, sedangkan $\bigcup_{n=1}^{\infty} [1/n, 1] = (0, 1]$ menunjukkan gabungan tak berhingga himpunan tertutup tidak harus tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Identifikasi jenis operasi (gabungan atau irisan) dan jumlah suku (berhingga atau tak berhingga).</li>
    <li>2. Gunakan aksioma topologi untuk himpunan terbuka atau dualitas De Morgan untuk himpunan tertutup.</li>
    <li>3. Untuk kasus yang tidak dijamin aksioma, uji dengan contoh suku menyusut atau membesar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Irisan $\bigcap_{n=1}^{\infty} (-1/n, 1/n) = \{0\}$ mengubah tak berhingga himpunan terbuka menjadi himpunan tertutup $\{0\}$. Sebaliknya, gabungan $\bigcup_{n=2}^{\infty} [1/n, 1 - 1/n] = (0, 1)$ mengubah tak berhingga himpunan tertutup menjadi himpunan terbuka!</p>
  <p>Latihan: Tentukan hasil dari $\bigcap_{n=1}^{\infty} [0, 1 + 1/n)$ dan periksa apakah hasilnya terbuka atau tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi aljabar himpunan di $\mathbb{R}$ dan $\mathbb{R}^2$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan definisi topologi kekontinuan melalui pra-bayangan himpunan terbuka di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan 'irisan himpunan terbuka selalu terbuka' pada irisan tak hingga banyaknya himpunan.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pola dengan kertas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa pola dengan kertas dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat model visual himpunan terbuka, tertutup, dan batasnya menggunakan lapisan kertas gambar dan penanda garis penuh/putus-putus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi arsiran tepi putus-putus (terbuka) vs tepi penuh (tertutup)</li>
    <li>Eksperimen tumpang-tindih irisan berhingga dua daerah terbuka</li>
    <li>Verifikasi bahwa setiap titik di daerah terbuka muat cakram kertas mini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua daerah $U_1, U_2$ masing-masing memiliki jarak aman $r_1, r_2 \gt 0$ dari titik $p \in U_1 \cap U_2$ ke tepinya, maka cakram berjari-jari $r = \min(r_1, r_2) \gt 0$ selalu termuat di dalam $U_1 \cap U_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar dua daerah terbuka saling berpotongan dengan tepi putus-putus pada dua kertas transparan.</li>
    <li>2. Tumpukkan keduanya dan tandai daerah irisan.</li>
    <li>3. Letakkan keping lingkaran kecil di dalam irisan untuk memverifikasi adanya ruang bebas di sekitar setiap titik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Irisan cakram terbuka $x^2+y^2 \lt 4$ dan setengah bidang terbuka $x \gt 0$ membentuk setengah cakram terbuka dengan seluruh batas (lengkung maupun garis lurus $x=0$) bertanda putus-putus.</p>
  <p>Latihan: Gambar irisan daerah tertutup $x^2+y^2 \le 4$ dengan daerah terbuka $y \gt 1$, lalu tunjukkan mana tepi yang penuh dan mana yang putus-putus.</p>

  <h4>Batas Cakupan</h4>
  <p>Aktivitas visual manual pada bidang 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan pemahaman himpunan terbuka sebelum masuk ke pemetaan kontinu di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar titik sudut pertemuan garis penuh dan garis putus-putus sebagai titik penuh, padahal bila salah satu batasnya tidak masuk, sudut pertemuannya ikut tidak masuk.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>F. Titik terisolasi dan himpunan padat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan titik terisolasi dan himpunan padat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan himpunan diskret, himpunan padat (dense), dan himpunan sempurna (perfect set) seperti debu Cantor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan padat $\overline{A} = X$ (misal $\mathbb{Q}$ di $\mathbb{R}$)</li>
    <li>Himpunan tak padat di mana-mana (nowhere dense)</li>
    <li>Ciri himpunan sempurna: tertutup tanpa titik terisolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $A \subseteq X$ disebut padat di $X$ jika $\overline{A} = X$, dan disebut tidak padat di mana-mana jika $\operatorname{int}(\overline{A}) = \emptyset$. Himpunan sempurna adalah himpunan tertutup yang setiap titiknya merupakan titik limit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Hitung penutup $\overline{A}$ terlebih dahulu.</li>
    <li>2. Cek apakah $\overline{A} = X$ (padat) atau apakah $\operatorname{int}(\overline{A}) = \emptyset$ (tak padat di mana-mana).</li>
    <li>3. Cek apakah ada titik yang memiliki lingkungan tanpa titik lain dari $A$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Debu Cantor $C$ adalah himpunan tertutup tanpa titik terisolasi (himpunan sempurna) sekaligus tidak padat di mana-mana di $[0,1]$ karena $\operatorname{int}(\overline{C}) = \operatorname{int}(C) = \emptyset$!</p>
  <p>Latihan: Jelaskan mengapa $\mathbb{Z}$ tidak memiliki titik limit di $\mathbb{R}$, sedangkan setiap titik di $[0,1]$ adalah titik limit.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan kualitatif sifat himpunan sempurna dan padat tanpa teori kategori Baire.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan sifat fraktal Cantor dengan klasifikasi topologi himpunan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan yang 'tidak padat di mana-mana' pasti hanya terdiri atas sedikit titik (berhingga atau terhitung); debu Cantor tak terhitung banyaknya.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kekontinuan secara topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan ulang konsep fungsi kontinu dari kalkulus ($\varepsilon$-$\delta$) menjadi definisi umum berbasis pra-bayangan himpunan terbuka.</p>

  <details>
  <summary><h3>A. Peta yang menjaga kedekatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan peta yang menjaga kedekatan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi kekontinuan topologi: fungsi $f: X \to Y$ kontinu jika dan hanya jika pra-bayangan setiap himpunan terbuka di $Y$ terbuka di $X$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pra-bayangan $f^{-1}(V) = \{x \in X : f(x) \in V\}$</li>
    <li>Kesetaraan definisi $\varepsilon$-$\delta$ di $\mathbb{R}$ dengan pra-bayangan himpunan terbuka</li>
    <li>Mengapa definisi topologi tidak memerlukan rumus jarak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $f: (X, \tau_X) \to (Y, \tau_Y)$ disebut kontinu jika untuk setiap $V \in \tau_Y$, pra-bayangannya $f^{-1}(V) \in \tau_X$. Secara ekuivalen, untuk setiap $F$ tertutup di $Y$, $f^{-1}(F)$ tertutup di $X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Ambil sembarang himpunan terbuka $V$ di kodomain $Y$ (cukup periksa himpunan basis $V$).</li>
    <li>2. Hitung pra-bayangan $f^{-1}(V) = \{x \in X : f(x) \in V\}$.</li>
    <li>3. Periksa apakah $f^{-1}(V)$ merupakan anggota topologi $\tau_X$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f(x) = 2x + 1$ pada $\mathbb{R}$, pra-bayangan interval terbuka $(a, b)$ adalah $\left(\frac{a-1}{2}, \frac{b-1}{2}\right)$ yang selalu terbuka di $\mathbb{R}$, sehingga $f$ kontinu. Sebaliknya, pada dua ruang hingga dengan $\tau_X = \{\emptyset, X\}$ dan $\tau_Y = \mathcal{P}(Y)$, hanya fungsi konstan yang kontinu!</p>
  <p>Latihan: Buktikan bahwa fungsi identitas $\operatorname{id}: (X, \tau_{\text{disk}}) \to (X, \tau_{\text{ind}})$ kontinu, namun kebalikannya tidak kontinu bila $|X| \ge 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi global dan perbandingan dengan kasus ruang hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi konsep homeomorfisme pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi kontinu harus memetakan himpunan terbuka menjadi himpunan terbuka ($f(U)$ terbuka); contoh penyangkal: fungsi konstan $f(x) = 5$ memetakan $(0,1)$ ke $\{5\}$ yang tertutup!</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Contoh fungsi kontinu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh fungsi kontinu dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kekontinuan berbagai fungsi aljabar, fungsi nilai mutlak, proyeksi, dan fungsi sepotong-sepotong yang tersambung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekontinuan fungsi polinomial dan fungsi nilai mutlak $|x|$</li>
    <li>Sifat komposisi dua fungsi kontinu adalah kontinu</li>
    <li>Verifikasi pra-bayangan pada fungsi kontinu bernilai vektor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f: X \to Y$ dan $g: Y \to Z$ kontinu, maka komposisinya $g \circ f: X \to Z$ juga kontinu karena $(g \circ f)^{-1}(W) = f^{-1}(g^{-1}(W))$ tetap terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Uji pra-bayangan interval terbuka $(a, b)$ oleh fungsi $f$.</li>
    <li>2. Untuk fungsi sepotong-sepotong, periksa titik sambungan dengan menguji interval terbuka yang memuat nilai sambungan.</li>
    <li>3. Pastikan tidak ada loncatan atau lubang pada pra-bayangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f(x) = x^2$ dari $\mathbb{R}$ ke $\mathbb{R}$, pra-bayangan $(-1, 4)$ adalah $(-2, 2)$ (terbuka!), dan pra-bayangan $(1, 4)$ adalah $(-2, -1) \cup (1, 2)$ (gabungan dua interval terbuka, jadi terbuka!). Ini membuktikan $f(x) = x^2$ kontinu meskipun memetakan $(-1,1)$ ke $[0,1)$ (tidak terbuka).</p>
  <p>Latihan: Hitung pra-bayangan $f^{-1}((-1, 1))$ dan $f^{-1}((0, 2))$ untuk $f(x) = |x - 1|$ dan pastikan keduanya terbuka.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada fungsi elementer satu dan dua peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkontraskan fungsi kontinu dengan fungsi terputus pada Subbab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung ketika $f^{-1}((a,b))$ menghasilkan gabungan dua interval terbuka yang terpisah dan mengira itu melanggar kekontinuan.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Contoh fungsi terputus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh fungsi terputus dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi ketidak-kontinuan (loncatan, fungsi tangga, fungsi Dirichlet) melalui kegagalan pra-bayangan himpunan terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi tanda $\operatorname{sgn}(x)$ dan fungsi lantai $\lfloor x \rfloor$</li>
    <li>Deteksi titik putus dengan memilih interval terbuka $V$ di sekitar nilai lompatan</li>
    <li>Fungsi indikator rasional (Dirichlet) yang terputus di setiap titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu fungsi $f$ gagal kontinu apabila terdapat paling sedikit satu himpunan terbuka $V \subseteq Y$ sedemikian sehingga $f^{-1}(V)$ bukan himpunan terbuka di $X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Cari titik $x_0$ tempat grafik $f$ melompat atau berlubang.</li>
    <li>2. Pilih interval terbuka kecil $V = (f(x_0) - \varepsilon, f(x_0) + \varepsilon)$ yang tidak memuat nilai lompatan sisi lain.</li>
    <li>3. Tunjukkan bahwa $f^{-1}(V)$ memuat titik batasnya sendiri (misalnya berbentuk $[x_0, b)$) sehingga tidak terbuka.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi tangga $f(x) = 0$ jika $x \lt 0$ dan $f(x) = 1$ jika $x \ge 0$, pilih interval terbuka $V = (0{,}5;\; 1{,}5)$ di kodomain. Pra-bayangannya adalah $f^{-1}(V) = [0, \infty)$, yang bukan himpunan terbuka di $\mathbb{R}$ karena titik $0$ tidak punya lingkungan di dalam $[0,\infty)$!</p>
  <p>Latihan: Gunakan definisi pra-bayangan terbuka untuk membuktikan bahwa fungsi pembulatan ke bawah $f(x) = \lfloor x \rfloor$ tidak kontinu di $\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi real dengan ketidaksinambungan loncat dan fungsi indikator.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara topologis mengapa pengguntingan atau penyobekan kertas bukan transformasi kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji hanya satu interval besar $V = (-10, 10)$ yang pra-bayangannya kebetulan seluruh $\mathbb{R}$ lalu menyimpulkan fungsi tersebut kontinu.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa gambar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa gambar dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan secara visual dari grafik atau sketsa deformasi apakah suatu pemetaan menjaga kedekatan tanpa merobek ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 'tanpa robek' pada deformasi karet gelang</li>
    <li>Perbedaan melipat/menempelkan (masih kontinu!) vs merobek (tidak kontinu)</li>
    <li>Mengenali peta yang kontinu namun tidak satu-satu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan yang menekuk atau menempelkan dua ujung ruas garis menjadi satu lingkaran, seperti $f: [0, 1] \to S^1$ dengan $f(t) = (\cos 2\pi t, \sin 2\pi t)$, tetap bersifat kontinu karena dua titik yang berdekatan di $[0,1]$ tetap berdekatan di $S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Periksa apakah ada dua titik sangat dekat di domain yang terlempar jauh terpisah di kodomain (tanda robekan).</li>
    <li>2. Jika hanya dua titik jauh yang disatukan (ditempel), periksa apakah pra-bayangan busur terbuka di lingkaran tetap terbuka di $[0,1]$.</li>
    <li>3. Simpulkan apakah gambar menunjukkan peta kontinu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membungkus interval $[0, 2\pi)$ ke lingkaran satuan via $t \mapsto (\cos t, \sin t)$ adalah kontinu dan bijektif, tetapi pemetaan baliknya membelah lingkaran di $(1,0)$ sehingga inversnya tidak kontinu!</p>
  <p>Latihan: Jelaskan secara visual mengapa memproyeksikan lingkaran ke bayangan garis lurusnya merupakan fungsi kontinu, meskipun tidak satu-satu.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi visual deformasi geometris di bidang.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mempersiapkan syarat bijeksi bikontinu (homeomorfisme) di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penempelan dua titik (seperti menyambung ujung tali) melanggar kekontinuan; penempelan tidak melanggar kekontinuan, yang melanggar adalah perobekan.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan ciri bentuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menuliskan ciri bentuk dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ciri-ciri fungsi kontinu topologis dan invariant topologi dasar yang dipertahankan oleh pemetaan kontinu (seperti keterhubungan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelestarian sifat keterhubungan (connectedness) oleh peta kontinu</li>
    <li>Teorema Nilai Antara sebagai akibat langsung kekontinuan topologi</li>
    <li>Ringkasan syarat kontinu vs kontinu dua arah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ terhubung dan $f: X \to Y$ kontinu, maka citranya $f(X)$ juga terhubung; untuk $f: [a,b] \to \mathbb{R}$, hal ini langsung menghasilkan Teorema Nilai Antara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Periksa apakah domain $X$ terhubung (tidak dapat dipecah menjadi dua terbuka tak kosong saling lepas).</li>
    <li>2. Jika $f$ kontinu, pastikan $f(X)$ tetap satu komponen utuh.</li>
    <li>3. Tuliskan ringkasan perilaku pra-bayangan himpunan terbuka dan pelestarian keterhubungan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena $[0, 1]$ terhubung sedangkan $\{0, 1\}$ terputus, tidak ada fungsi kontinu dari $[0, 1]$ yang memetakan seluruh interval itu tepat ke atas himpunan dua titik $\{0, 1\}$.</p>
  <p>Latihan: Jelaskan mengapa fungsi tangga tidak mungkin kontinu dengan menggunakan sifat pelestarian keterhubungan pada interval $[-1, 1]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pelestarian keterhubungan dan kekompakan secara ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup Bab 12 dan jembatan menuju kesetaraan topologi (homeomorfisme) di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi kontinu harus mempertahankan bentuk terputus atau lubang; kenyataannya peta kontinu bisa menutup lubang (misal memetakan lingkaran ke satu titik).</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Homeomorfisme sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan kesetaraan dua bangun secara topologi melalui konsep homeomorfisme dan meninjau contoh klasik cangkir, donat, lingkaran, dan persegi.</p>

  <details>
  <summary><h3>A. Dua bentuk setara secara topologi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan dua bentuk setara secara topologi dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan homeomorfisme sebagai fungsi bijektif yang kontinu dan memiliki fungsi invers yang juga kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat homeomorfisme: bijektif, $f$ kontinu, dan $f^{-1}$ kontinu</li>
    <li>Simbol kesetaraan topologi $X \cong Y$</li>
    <li>Mengapa dua ruang homeomorfik memiliki sifat topologi yang identik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $f: X \to Y$ adalah homeomorfisme jika $f$ bijektif, kontinu, dan inversnya $f^{-1}: Y \to X$ juga kontinu. Jika ada homeomorfisme antara $X$ dan $Y$, keduanya disebut homeomorfik ($X \cong Y$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Konstruksi pemetaan $f: X \to Y$ dan buktikan bersifat satu-satu dan pada (bijektif).</li>
    <li>2. Buktikan $f$ kontinu.</li>
    <li>3. Cari rumus eksplisit $f^{-1}$ dan buktikan $f^{-1}$ juga kontinu (atau gunakan kekompakan–Hausdorff).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interval terbuka $(-1, 1)$ homeomorfik dengan seluruh garis riil $\mathbb{R}$ melalui fungsi $f(x) = \tan\left(\frac{\pi x}{2}\right)$ yang bijektif, kontinu, dan berinvers kontinu $f^{-1}(y) = \frac{2}{\pi}\arctan(y)$! Ini membuktikan panjang tak hingga bukanlah sifat topologi.</p>
  <p>Latihan: Tunjukkan bahwa sembarang dua interval terbuka terbatas $(a, b)$ dan $(c, d)$ selalu homeomorfik melalui fungsi linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada homeomorfisme eksplisit pada kurva dan bangun sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari seluruh klasifikasi bentuk pada Bab 13–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi bijektif yang kontinu sudah cukup disebut homeomorfisme tanpa memeriksa kekontinuan $f^{-1}$ (contoh penyangkal: $[0, 2\pi) \to S^1$).</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Cangkir dan donat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan cangkir dan donat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kesetaraan topologi antara permukaan cangkir kopi bertangkai satu dan donat (torus) melalui deformasi kontinu tanpa merobek atau menempel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deformasi plastisin (homotopi/isotopi) cangkir menjadi donat</li>
    <li>Peran satu lubang pegangan cangkir yang menjadi lubang tengah donat</li>
    <li>Mengapa mangkuk tanpa pegangan homeomorfik dengan bola, bukan donat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara topologi, permukaan cangkir bertangkai satu dan permukaan torus $T^2 = S^1 \times S^1$ adalah homeomorfik ($\text{Cangkir} \cong T^2$) karena keduanya merupakan permukaan kompak terorientasikan ber-genus $g = 1$ (satu lubang tembus).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Bayangkan cangkir terbuat dari tanah liat lunak.</li>
    <li>2. Tekan cekungan wadah minum cangkir perlahan hingga rata dan menyatu dengan dinding luarnya.</li>
    <li>3. Ratakan bagian badan cangkir ke sekeliling lubang pegangan hingga berbentuk cincin donat simetris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Teko teh dengan dua pegangan atau corong tembus tidak homeomorfik dengan donat berlubang satu, melainkan homeomorfik dengan donat berlubang dua (genus $2$); cangkir tanpa pegangan (mangkuk) ber-genus $0$ sehingga homeomorfik dengan bola.</p>
  <p>Latihan: Tentukan pasangan yang homeomorfik di antara: sendok, cincin kawin, sedotan minum, dan bola basket.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan visual isotopi permukaan tanpa menurunkan persamaan parametrik torus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung dengan konsep genus permukaan pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan cekungan cangkir (lekukan buntu) dengan lubang tembus; lekukan buntu dapat diratakan secara kontinu sedangkan lubang tembus tidak bisa.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Contoh lingkaran dan persegi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh lingkaran dan persegi dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar bahwa keliling persegi dan lingkaran adalah homeomorfik melalui proyeksi radial dari titik pusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi radial dari titik asal $(0,0)$</li>
    <li>Mengapa sudut tajam persegi tidak menghalangi homeomorfisme</li>
    <li>Perluasan ke semua poligon konveks sederhana (segitiga, segi enam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika lingkaran satuan $S^1 = \{(x,y) : \|(x,y)\|_2 = 1\}$ dan persegi satuan $Q = \{(x,y) : \|(x,y)\|_\infty = 1\}$, pemetaan $f: S^1 \to Q$ dengan $f(\mathbf{v}) = \frac{\mathbf{v}}{\|\mathbf{v}\|_\infty}$ dan inversnya $f^{-1}(\mathbf{w}) = \frac{\mathbf{w}}{\|\mathbf{w}\|_2}$ keduanya kontinu dan saling invers.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tempatkan pusat persegi dan pusat lingkaran berimpit di $(0,0)$.</li>
    <li>2. Untuk setiap titik $\mathbf{v}$ di lingkaran, tarik sinar dari $(0,0)$ melewati $\mathbf{v}$ hingga memotong keliling persegi di $f(\mathbf{v})$.</li>
    <li>3. Pastikan rumus $\mathbf{v}/\max(|x|,|y|)$ tidak pernah membagi dengan nol karena $(0,0) \notin S^1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik $( \frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2} )$ pada lingkaran dipetakan ke $(1, 1)$ pada sudut persegi, sedangkan $(1, 0)$ dipetakan ke $(1, 0)$. Karena $\|\mathbf{v}\|_\infty$ dan $\|\mathbf{w}\|_2$ adalah fungsi kontinu tak nol pada kurva, $f$ adalah homeomorfisme sejati!</p>
  <p>Latihan: Gunakan proyeksi radial yang sama untuk memetakan segitiga sama sisi ke lingkaran satuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kurva tertutup sederhana di $\mathbb{R}^2$.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan fundamental antara geometri diferensial (sudut tajam) dan topologi (homeomorfisme).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sudut lancip $90^\circ$ pada persegi merusak kekontinuan topologi; sudut memengaruhi keterdiferensialan, bukan kekontinuan.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa sifat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa sifat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan invarian topologi (jumlah komponen terhubung, jumlah lubang, titik potong saat satu titik dihapus) untuk membuktikan dua bentuk TIDAK homeomorfik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi pembuktian non-homeomorfisme dengan menghapus satu titik (cut-point test)</li>
    <li>Mengapa ruas garis $[0,1]$ tidak homeomorfik dengan lingkaran $S^1$</li>
    <li>Mengapa huruf X, Y, T, dan O saling berbeda secara topologi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f: X \to Y$ adalah homeomorfisme, maka penghapusan satu titik $p \in X$ memberikan homeomorfisme $X \setminus \{p\} \cong Y \setminus \{f(p)\}$; akibatnya banyaknya komponen terhubung setelah menghapus satu titik harus sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pilih titik strategis $p \in X$ (misalnya titik percabangan atau titik tengah).</li>
    <li>2. Hitung banyaknya komponen terhubung pada $X \setminus \{p\}$.</li>
    <li>3. Periksa apakah $Y$ memiliki titik $q$ yang jika dihapus menghasilkan jumlah komponen yang sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lingkaran $S^1$ tidak homeomorfik dengan ruas $[0,1]$: jika titik mana pun dihapus dari $S^1$, hasilnya tetap $1$ komponen terhubung (seperti interval terbuka), sedangkan menghapus titik tengah $1/2$ dari $[0,1]$ memecahnya menjadi $2$ komponen terpisah! Dengan cara sama, huruf T (punya titik derajat 3 yang memutus jadi 3 bagian) tidak homeomorfik dengan ruas garis (maksimal 2 bagian).</p>
  <p>Latihan: Kelompokkan huruf kapital berikut berdasarkan kelas homeomorfismenya (anggap garis tipis): C, I, L, O, P, T, X.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan uji titik potong sederhana tanpa aljabar grup fundamental.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan alat uji praktis yang mendahului pengelompokan permukaan di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan dua bentuk tidak homeomorfik hanya karena salah satu lebih besar atau berujung siku.</p>

  <p><strong>Sumber:</strong> Sumber: Munkres, J. R. (2000). *Topology* (2nd ed.), Bab 2–3 (https://eclass.uoa.gr/modules/document/file.php/MATH707/James%20R.%20Munkres%20Topology%20%20Prentice%20Hall%2C%20Incorporated%2C%202000%20by%20James%20R.%20Munkres%20%28z-lib.org%29.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar langkah bertahap deformasi kontinu (tingkat 1 dan tingkat 2) antara dua bangun homeomorfik dan menandai titik-titik korespondensinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahapan deformasi segitiga $\to$ segi enam $\to$ lingkaran</li>
    <li>Tahapan deformasi huruf M $\to$ garis lurus $\to$ kurva U</li>
    <li>Penandaan 4 titik berkorespondensi agar urutan lintasan tetap terjaga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah homeomorfisme antara kurva tertutup sederhana $C_1$ dan $C_2$, urutan siklik 4 titik $A, B, C, D$ sepanjang lintasan selalu dipertahankan (tidak boleh saling bertukar posisi tanpa memotong).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar bangun awal (tingkat 0) dengan 4 titik berwarna $A, B, C, D$.</li>
    <li>2. Gambar bentuk transisi tengah (tingkat 1) dengan melengkungkan sisi atau membulatkan sudut.</li>
    <li>3. Gambar bangun target (tingkat 2) dan verifikasi posisi relatif keempat titik tetap berurutan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam mengubah huruf B? Bukan—mengubah persegi menjadi lingkaran, titik-titik tengah sisi dan sudut persegi berpindah mulus ke $8$ titik berjarak sudut $45^\circ$ pada lingkaran tanpa saling melewati.</p>
  <p>Latihan: Gambarlah dua tingkat deformasi kontinu dari kawat berbentuk angka $8$? Hati-hati: angka $8$ tidak bisa diubah menjadi lingkaran tanpa memotong! Gambarlah deformasi dari bentuk bintang 5 sudut menjadi lingkaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sketsa tangan dua tingkat transformasi isotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup konsep homeomorfisme 1D/2D sebelum masuk ke klasifikasi permukaan 2D di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat garis saling bersilangan sementara di tahap transisi saat menggambar deformasi kurva sederhana (itu bukan homeomorfisme pada tiap tahap ruang bagian $\mathbb{R}^2$).</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Permukaan dan genus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan permukaan tertutup terorientasikan berdasarkan jumlah lubangnya (genus) dan memperkenalkan rumus karakteristik Euler yang diperumum.</p>

  <details>
  <summary><h3>A. Jumlah lubang pada permukaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan jumlah lubang pada permukaan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan genus $g$ sebagai banyaknya pegangan (handles) atau lubang tembus bebas pada permukaan tertutup terorientasikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep permukaan tertutup (tanpa tepi batas) dan terhubung</li>
    <li>Definisi genus $g$ sebagai jumlah pegangan/terowongan</li>
    <li>Rumus karakteristik Euler umum $\chi = V - E + F = 2 - 2g$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permukaan tertutup terorientasikan ber-genus $g \ge 0$ yang dipartisi menjadi polihedron/peta dengan $V$ titik sudut, $E$ rusuk, dan $F$ muka, berlaku karakteristik Euler $\chi = V - E + F = 2 - 2g$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pastikan permukaan tertutup rapat (tidak memiliki lubang terbuka bertepi seperti mangkuk).</li>
    <li>2. Hitung banyaknya pegangan atau terowongan tembus bebas $g$.</li>
    <li>3. Gunakan $\chi = 2 - 2g$ untuk mengonfirmasi invarian Euler.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Permukaan donat (torus) memiliki $g = 1$, sehingga $\chi = 2 - 2(1) = 0$. Sebuah bola dengan $2$ pegangan (double torus / pretzel) memiliki $g = 2$, sehingga $\chi = 2 - 2(2) = -2$.</p>
  <p>Latihan: Jika suatu permukaan tertutup terorientasikan memiliki karakteristik Euler $\chi = -6$, berapakah genus (jumlah lubangnya)?</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada permukaan terorientasikan sebelum membahas permukaan tak terorientasikan di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengeneralisasi rumus polihedron Euler dan menghubungkan Bab 13 dengan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung cekungan biasa atau lekukan tidak tembus sebagai nilai genus $g$.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Genus bola nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan genus bola nol dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan karakteristik Euler bola ($V - E + F = 2$) dan mengonfirmasi bahwa setiap polihedron konveks memiliki genus $g = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakteristik Euler untuk kubus, tetrahedron, oktahedron, dan bola sepak</li>
    <li>Mengapa membelah muka atau menambah simpul tidak mengubah $V - E + F$</li>
    <li>Kaitan $g = 0$ dengan fakta bahwa setiap simpul tali di bola dapat ditarik mengempis ke satu titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap polihedron konveks (yang homeomorfik dengan bola $S^2$), berlaku $V - E + F = 2$, bersesuaian dengan $g = \frac{2 - \chi}{2} = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Hitung $V$, $E$, dan $F$ pada sebuah bangun polihedron konveks.</li>
    <li>2. Evaluasi $V - E + F$.</li>
    <li>3. Uji apa yang terjadi bila satu muka dibelah dua oleh satu diagonal baru ($F$ naik $1$, $E$ naik $1$, $V$ tetap $\implies V - E + F$ konstan).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kubus: $V = 8, E = 12, F = 6 \implies 8 - 12 + 6 = 2$. Pada dodekahedron beraturan: $V = 20, E = 30, F = 12 \implies 20 - 30 + 12 = 2$. Pada bola sepak klasik (ikosahedron terpotong): $V = 60, E = 90, F = 32 \implies 60 - 90 + 32 = 2$.</p>
  <p>Latihan: Hitung $V, E, F$ dan nilai $V - E + F$ untuk prisma segilima dan limas segiempat.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas polihedron sederhana tanpa rongga internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus dasar ($g=0$) yang dibandingkan langsung dengan torus ($g=1$) di Subbab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung muka alas pada limas atau prisma saat mencacah $F$.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Genus donat satu</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan genus donat satu dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis torus sebagai permukaan ber-genus $g = 1$, memverifikasi $\chi = 0$ lewat kisi persegi, serta memotong torus menjadi persegi dengan tepi berpasangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi torus dari persegi dengan menempelkan sisi berhadapan searah</li>
    <li>Verifikasi $V - E + F = 0$ pada kisi kotak di torus</li>
    <li>Perbedaan kurva yang memotong torus menjadi dua vs yang membiarkannya tetap satu komponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika torus dibentuk dari jaring $m \times n$ persegi, setelah tepi kiri-kanan dan atas-bawah direkatkan diperoleh $V = mn$, $E = 2mn$, dan $F = mn$, sehingga $\chi = mn - 2mn + mn = 0$, dan dari $\chi = 2 - 2g$ didapat $g = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambarkan persegi $2 \times 2$ petak dengan panah pengidentifikasi pada tepi atas-bawah dan kiri-kanan.</li>
    <li>2. Hitung titik sudut unik setelah sisi yang bertanda panah sama ditempelkan.</li>
    <li>3. Hitung rusuk unik dan muka, lalu cek $V - E + F = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada persegi tunggal ($1 \times 1$ petak) yang tepi kiri-kanannya ditempel lalu atas-bawahnya ditempel, keempat sudut persegi bertemu di $1$ titik ($V = 1$), empat sisi berpasangan menjadi $2$ rusuk lingkaran ($E = 2$), dan ada $1$ muka ($F = 1$): $1 - 2 + 1 = 0$!</p>
  <p>Latihan: Hitung $V, E, F$ pada torus yang dibagi menjadi kisi $3 \times 4$ petak.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada representasi poligonal torus tanpa aljabar grup fundamental $\mathbb{Z} \times \mathbb{Z}$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan teknik penempelan sisi poligon yang juga dipakai untuk pita Möbius di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung keempat sudut persegi sebagai $4$ titik berbeda pada torus, padahal setelah penempelan keempatnya menjadi $1$ titik yang sama.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh benda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh benda dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi genus berbagai benda sehari-hari (gelang, kancing baju berlubang empat, teko, saringan, pipa bercabang T).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan genus benda nyata yang ditebalkan menjadi permukaan batasnya</li>
    <li>Kancing baju berlubang $k$: bagaimana $k$ lubang membentuk genus $k$ (atau $k-1$? Cek!)</li>
    <li>Analisis sambungan pipa huruf T dan kerangka kacamata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah benda padat pejal di $\mathbb{R}^3$ yang memiliki $k$ terowongan tembus bebas (seperti cakram tipis dengan $k$ lubang bor) memiliki batas permukaan tertutup ber-genus $g = k$; misalnya kancing berlubang $2$ memiliki $g = 2$ dan kancing berlubang $4$ memiliki $g = 4$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Perhatikan bahwa permukaan batas keping tipis berlubang $k$ ekuivalen dengan bola yang diberi $k$ terowongan tembus.</li>
    <li>2. Hitung setiap lubang bor yang menembus penuh dari depan ke belakang.</li>
    <li>3. Hati-hati dengan benda berbentuk pipa/jaringan: jumlah genusnya sama dengan jumlah siklus bebas dalam graf rangkanya ($E_{\text{graf}} - V_{\text{graf}} + 1$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kaus oblong berlengan pendek memiliki $4$ bukaan (leher, pinggang, lengan kiri, lengan kanan) bila diperlakukan sebagai permukaan tipis bertepi; jika ketebalan kainnya dilihat sebagai permukaan tertutup pejal tanpa tepi, merentangkan 4 bukaan menunjukkan ia setara dengan bola berlubang $3$ ($g = 3$). Sedangkan kacamata berbingkai penuh memiliki $2$ lubang lensa ($g = 2$).</p>
  <p>Latihan: Tentukan genus permukaan batas dari sebuah dadu pejal yang dibor tembus dari tengah muka atas ke tengah muka bawah, dan juga dari kiri ke kanan hingga bertemu di tengah! (Petunjuk: buat graf rangkanya).</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas benda padat yang permukaannya tertutup (2-manifold tanpa batas).</p>

  <h4>Keterkaitan</h4>
  <p>Melatih aplikasi klasifikasi permukaan di dunia nyata sebelum beralih ke permukaan bertutup-satu (non-orientable) di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara jumlah bukaan pada permukaan bertepi (seperti tabung terbuka berlubang 2 ujung) dengan genus permukaan tertutupnya (tebal tabung = donat, $g=1$).</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar sketsa transformasi poligon dasar (tingkat 1) ke permukaan 3D (tingkat 2) untuk torus ($g=1$) dan permukaan berlubang dua ($g=2$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram penempelan sisi pada persegi (torus) dan segi delapan (double torus)</li>
    <li>Panah arah orientasi pada sisi berpasangan</li>
    <li>Sketsa 3D permukaan hasil penempelan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Permukaan tertutup ber-genus $g = 2$ dapat dibentuk dari segi delapan dengan identifikasi tepi berpasangan $a b a^{-1} b^{-1} c d c^{-1} d^{-1}$, yang membuat ke-8 sudutnya bertemu di $1$ titik ($V=1, E=4, F=1 \implies \chi = 1 - 4 + 1 = -2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tingkat 1: gambar persegi dengan dua pasang panah sehadap ($a, b$) dan segi delapan dengan empat pasang panah.</li>
    <li>2. Tingkat 2: gambar langkah menggulung sisi $a$ menjadi silinder, lalu menekuk silinder untuk menempelkan sisi $b$ menjadi torus.</li>
    <li>3. Tandai letak rusuk $a$ dan $b$ pada gambar 3D torus sebagai dua lingkaran yang saling berpotongan di satu titik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gambar 3D torus, kurva $a$ melingkari badan donat (meridian) dan kurva $b$ mengelilingi lubang tengah (longitudinal), keduanya berpotongan tepat di $1$ titik simpul.</p>
  <p>Latihan: Gambar dua tingkat pembentukan torus serta tandai titik pertemuan kurva $a$ dan $b$.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram penempelan terbatas hingga $g=1$ dan $g=2$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan teknik pemotongan dan penempelan berputar pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik arah salah satu panah pada persegi torus secara tidak sengaja, yang justru menghasilkan botol Klein (permukaan tak terorientasikan), bukan torus.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>F. Hubungan graf pada permukaan dan bilangan kromatik awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hubungan graf pada permukaan dan bilangan kromatik awal dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan fakta bahwa pada permukaan ber-genus lebih tinggi ($g \ge 1$), lebih banyak daerah yang dapat saling bersentuhan dibanding di bidang datar atau bola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf lengkap $K_5$ tidak planar di bola ($g=0$)</li>
    <li>Graf $K_5$, $K_6$, dan $K_7$ dapat digambar tanpa bersilangan di atas torus ($g=1$)</li>
    <li>Rumus batas Heawood untuk permukaan ber-genus $g \ge 1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada permukaan ber-genus $g \ge 1$, jumlah maksimum warna yang diperlukan untuk mewarnai peta adalah bilangan Heawood $H(g) = \left\lfloor \frac{7 + \sqrt{1 + 48g}}{2} \right\rfloor$; untuk torus ($g=1$), $H(1) = 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Substitusikan $g = 1$ ke dalam rumus Heawood.</li>
    <li>2. Verifikasi bahwa $7$ daerah berbentuk heksagon di atas torus dapat dibuat saling bersentuhan satu sama lain.</li>
    <li>3. Bandingkan dengan bola ($g=0$) yang hanya membutuhkan $4$ warna.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di bidang datar atau bola, paling banyak $4$ negara dapat saling bersentuhan berpasangan ($K_4$). Di atas permukaan donat ($g=1$), tepat $7$ negara dapat dibuat saling bertetangga satu sama lain ($K_7$ tertanam di torus), sehingga peta di donat membutuhkan hingga $7$ warna!</p>
  <p>Latihan: Hitung bilangan Heawood $H(2)$ untuk permukaan ber-genus $2$ (double torus).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar ringkas tanpa pembuktian penuh Teorema Ringel-Youngs.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting menuju Teorema Empat Warna pada bidang/bola di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus Heawood untuk $g=0$ sebagai bukti Teorema Empat Warna; meskipun $H(0) = 4$, bukti untuk $g=0$ jauh lebih sulit dan tidak termasuk dalam bukti Ringel-Youngs.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pita Mobius dan orientasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi permukaan tak terorientasikan melalui eksperimen pita Möbius yang hanya memiliki satu sisi dan satu tepi.</p>

  <details>
  <summary><h3>A. Memutar setengah lalu menyambung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memutar setengah lalu menyambung dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi pita Möbius dengan memutar satu ujung pita persegi panjang sebesar $180^\circ$ sebelum menyambungkannya dengan ujung lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan silinder (tanpa putaran / putaran $360^\circ$) vs pita Möbius (putaran $180^\circ$)</li>
    <li>Diagram penempelan dengan panah berlawanan arah</li>
    <li>Hilangnya konsep 'atas-bawah' atau 'kiri-kanan' global (non-orientabilitas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita Möbius diperoleh dari persegi panjang $[0, L] \times [-w, w]$ dengan mengidentifikasi $(0, y) \sim (L, -y)$ (putaran setengah $180^\circ$). Akibatnya, vektor normal permukaan yang digeser satu putaran penuh berbalik menjadi $-\mathbf{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Siapkan pita kertas panjang berukuran sekitar $30\text{ cm} \times 3\text{ cm}$.</li>
    <li>2. Pegang kedua ujungnya, putar salah satu ujung tepat setengah putaran ($180^\circ$).</li>
    <li>3. Rekatkan kedua ujung secara rata dan periksa bahwa tidak ada lipatan tajam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seekor semut membawa gambar huruf 'R' (tangan kanan) berjalan mengelilingi pita Möbius satu kali penuh, ia kembali ke titik awal sebagai bayangan cermin (tangan kiri)! Hal ini mustahil terjadi pada silinder atau bola.</p>
  <p>Latihan: Jelaskan perbedaan topologi antara pita yang diputar $180^\circ$ (1 setengah putaran) dengan pita yang diputar $360^\circ$ (2 setengah putaran).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi fisik dan konsep orientabilitas lokal vs global.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis sifat satu sisi (Subbab 15.B) dan satu tepi (Subbab 15.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Memutar pita $360^\circ$ lalu mengiranya tetap menghasilkan pita Möbius (putaran genap kali $180^\circ$ tetap menghasilkan permukaan dua sisi yang terorientasikan!).</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Hanya satu sisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hanya satu sisi dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan melalui penelusuran garis pensil bahwa pita Möbius hanya memiliki satu muka permukaan, tidak punya sisi depan dan belakang yang terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji garis pensil kontinu di sepanjang tengah pita</li>
    <li>Karakteristik permukaan tak terorientasikan</li>
    <li>Penerapan teknik industri (sabuk konveyor awet dua kali lipat)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk melintasi seluruh bagian tengah permukaan pita Möbius hingga kembali ke titik awal dengan sisi pensil yang sama, panjang lintasan yang ditempuh adalah $2L$ (dua kali panjang pita semula).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Letakkan ujung pensil di titik tengah pita dan beri tanda 'A'.</li>
    <li>2. Tarik garis lurus memanjang mengikuti bagian tengah pita tanpa mengangkat pensil.</li>
    <li>3. Amati bahwa setelah satu putaran $L$, garis berada tepat di 'belakang' titik A, dan setelah putaran kedua (total $2L$) garis bertemu kembali tepat di titik A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika Anda mencoba mengecat hanya 'satu sisi' pita Möbius dengan kuas tanpa melewati tepi, seluruh permukaan pita akhirnya tercat penuh! Pada sabuk mesin berpola Möbius, kedua permukaan sabuk mengalami keausan merata.</p>
  <p>Latihan: Hitung jarak tempuh pensil untuk kembali ke titik awal pada pita sepanjang $40\text{ cm}$ dengan putaran $180^\circ$ dan bandingkan dengan pita tanpa putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan eksperimental tanpa membangun bundel orientasi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman satu tepi pada Subbab 15.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik di 'seberang kertas' adalah sisi kedua yang terpisah; secara topologi ketebalan kertas diabaikan sehingga seluruhnya terhubung mulus.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Hanya satu tepi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hanya satu tepi dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa pita Möbius hanya memiliki satu kurva batas tertutup tunggal, dan menghitung efek pemotongan pita di tengah atau sepertiga lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penelusuran tepi pita Möbius yang kembali setelah $2L$</li>
    <li>Hasil pemotongan pita sepanjang garis tengah: $1$ gelang utuh panjang $2L$ dengan $2$ putaran penuh</li>
    <li>Hasil pemotongan sepertiga lebar: $2$ gelang saling terkait (linked)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas topologis pita Möbius adalah satu lingkaran tunggal ($\partial M \cong S^1$) berpanjang $2L$ (berbeda dengan silinder yang batasnya dua lingkaran terpisah $S^1 \sqcup S^1$). Karakteristik Euler pita Möbius adalah $\chi = 0$ (jika dipotong menjadi $1$ muka, $1$ sisi penempelan, namun batasnya tunggal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Warnai tepi atas pita di satu titik dengan spidol merah.</li>
    <li>2. Geser spidol menyusuri tepi tanpa menyeberangi permukaan.</li>
    <li>3. Amati bahwa seluruh tepi 'atas' dan 'bawah' terwarnai oleh satu tarikan kontinu tunggal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memotong pita Möbius tepat di garis tengah tidak membelahnya menjadi dua gelang! Hasilnya adalah **satu** gelang tunggal sepanjang $2L$ yang terpuntir $360^\circ$ (bersisi dua). Sementara memotong sepertiga dari tepi menghasilkan **dua** gelang saling terkait: satu pita Möbius lebih sempit di tengah dan satu gelang bersisi dua sepanjang $2L$!</p>
  <p>Latihan: Prediksi terlebih dahulu, lalu buktikan dengan kertas, apa yang terjadi bila gelang hasil potongan pertama (panjang $2L$, terpuntir $360^\circ$) dipotong lagi di tengahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas eksperimen pemotongan $1/2$ dan $1/3$ lebar pita.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke percobaan laboratorium kertas pada Subbab 15.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memotong pita Möbius tepat di tengah pasti menghasilkan dua gelang terpisah seperti memotong silinder.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Contoh percobaan kertas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh percobaan kertas dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun protokol percobaan kelas/mandiri dengan 3 pita kertas (silinder, Möbius $180^\circ$, dan pita $360^\circ$) beserta prediksi dan pencatatan hasil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Protokol uji garis tengah, uji tepi, dan uji gunting</li>
    <li>Tabel perbandingan silinder vs Möbius $180^\circ$ vs pita $360^\circ$</li>
    <li>Mengenal sekilas botol Klein sebagai dua pita Möbius yang tepinya direkatkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua pita Möbius direkatkan sepanjang tepi tunggalnya masing-masing, terbentuklah permukaan tertutup tak terorientasikan tanpa tepi yang disebut Botol Klein ($\chi = 0 + 0 = 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Buat 3 pita kertas identik: A (tanpa putaran), B (putar $180^\circ$), C (putar $360^\circ$).</li>
    <li>2. Catat prediksi jumlah sisi, jumlah tepi, dan hasil pemotongan garis tengah untuk A, B, dan C.</li>
    <li>3. Gunting ketiganya sepanjang garis tengah dan cocokkan dengan tabel hasil aktual.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pita A terbelah menjadi $2$ silinder terpisah; pita B menjadi $1$ gelang besar bersisi dua (terkait $0$ kali); pita C terbelah menjadi $2$ gelang bersisi dua yang **saling bertaut (linked)** satu sama lain!</p>
  <p>Latihan: Lakukan percobaan memotong sepertiga tepi pada pita B dan catat jumlah putaran masing-masing gelang hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Percobaan fisik aman dengan kertas dan gunting; Botol Klein hanya dibahas secara konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori orientasi dengan pengamatan empiris.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung ujung pita dengan membalik lipatan melintang sehingga tidak membentuk lengkungan kontinu.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan ciri bentuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menuliskan ciri bentuk dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ciri-ciri topologi pita Möbius dan membandingkannya dengan permukaan lain (bola, torus, silinder) dalam daftar sifat baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar invarian pita Möbius: jumlah sisi = 1, jumlah komponen tepi = 1, orientabilitas = tidak</li>
    <li>Perbandingan ciri dengan silinder ($2$ sisi, $2$ tepi, terorientasikan)</li>
    <li>Ringkasan peran orientabilitas dalam klasifikasi permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap permukaan kompak terhubung ditentukan secara lengkap oleh tiga invarian: apakah memiliki tepi batas (dan berapa jumlah komponennya), apakah terorientasikan, dan karakteristik Eulernya $\chi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Periksa jumlah komponen tepi $\partial S$.</li>
    <li>2. Uji orientabilitas (apakah terdapat sub-daerah berbentuk pita Möbius di dalamnya).</li>
    <li>3. Catat nilai $\chi = V - E + F$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Silinder memiliki $2$ tepi, terorientasikan, dan $\chi = 0$; pita Möbius memiliki $1$ tepi, tak terorientasikan, dan $\chi = 0$; bola memiliki $0$ tepi, terorientasikan, dan $\chi = 2$.</p>
  <p>Latihan: Lengkapi tabel perbandingan ciri (tepi, sisi, orientabilitas, $\chi$) untuk bola, torus, silinder, dan pita Möbius.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis klasifikasi permukaan dasar untuk tingkat pengenalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab permukaan tak terorientasikan sebelum beralih ke pewarnaan peta di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\chi = 0$ saja cukup untuk membedakan silinder dari pita Möbius; jumlah tepi dan orientabilitas wajib diperiksa.</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Teorema empat warna pengenalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas masalah klasik pewarnaan peta planar dan bagaimana topologi permukaan datar serta rumus Euler menjamin cukupnya empat warna.</p>

  <details>
  <summary><h3>A. Mewarnai peta</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan mewarnai peta dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan aturan baku pewarnaan peta planar (dua wilayah bertetangga sepanjang ruas batas tidak boleh berwarna sama) serta mengubah peta menjadi graf dual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan wilayah bertetangga (sisi bersama vs hanya bertemu di satu titik sudut)</li>
    <li>Konstruksi graf dual: wilayah $\to$ simpul, perbatasan $\to$ sisi</li>
    <li>Syarat setiap wilayah harus terhubung (satu potongan utuh)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu peta planar normal direpresentasikan oleh graf planar dual $G = (V, E)$ di mana dua simpul dihubungkan sisi jika dan hanya jika kedua wilayahnya berbagi segmen perbatasan berpanjang positif (pertemuan di satu titik sudut saja tidak mewajibkan warna berbeda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Letakkan satu titik (simpul) di tengah setiap negara/wilayah.</li>
    <li>2. Untuk setiap garis batas antar dua wilayah, tarik satu garis penghubung memotong batas tersebut.</li>
    <li>3. Warnai simpul graf sehingga tidak ada dua simpul terhubung sisi yang berwarna sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada peta papan catur $4 \times 4$, petak-petak diagonal bertemu hanya di satu titik sudut sehingga papan catur cukup diwarnai dengan **2 warna** (hitam-putih), bukan 4 warna. Sebaliknya, bila satu negara punya wilayah eksklave terpisah yang harus sewarna, grafnya bisa tak planar dan memerlukan lebih dari 4 warna!</p>
  <p>Latihan: Ubah peta 4 provinsi yang bertemu melingkari satu provinsi tengah menjadi graf dual, lalu cari jumlah warna minimumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada peta planar dengan wilayah terhubung tunggal (tanpa negara terpisah).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep graf dan peta dengan karakteristik Euler dari Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mewajibkan warna berbeda untuk dua wilayah yang hanya bersentuhan di satu titik pojok.</p>

  <p><strong>Sumber:</strong> Sumber: Appel, K., & Haken, W. (1977). *Every Planar Map Is Four Colorable. Part I: Discharging*, Illinois J. Math. 21(3) (https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-21/issue-3/Every-planar-map-is-four-colorable-Part-I-Discharging/10.1215/ijm/1256049011.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Empat warna cukup</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan empat warna cukup dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pernyataan Teorema Empat Warna, garis besar bukti Kempe untuk 5 warna, serta gagasan discharging dan reducibility pada bukti Appel-Haken.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Teorema Empat Warna (Guthrie 1852, Appel & Haken 1976)</li>
    <li>Akibat rumus Euler: setiap peta planar normal punya wilayah dengan $\le 5$ tetangga</li>
    <li>Gagasan rantai Kempe dan himpunan konfigurasi tak terhindarkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari rumus Euler untuk peta planar normal berlaku $\sum_{k \ge 2} (6 - k) p_k = 12$, dengan $p_k$ jumlah poligon ber-tetangga $k$. Karena sisi kanan positif ($12 \gt 0$), harus ada paling sedikit satu poligon dengan $k \le 5$ tetangga (yang melandasi bukti 5 warna oleh Kempe dan kerangka discharging Appel-Haken).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Verifikasi bahwa peta beraturan rata-rata hampir berderajat $6$, namun kelengkungan bola/bidang memaksa adanya poligon berderajat $\le 5$.</li>
    <li>2. Pahami cara mereduksi peta dengan menghapus sisi/wilayah berderajat kecil dan mewarnai sisanya secara induktif.</li>
    <li>3. Pahami mengapa kasus derajat $5$ memerlukan analisis komputer atas konfigurasi bertetangga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk peta bola beraturan bersegi lima saja (dodekahedron, $p_5 = 12$), persamaan memberi $(6-5)\cdot 12 = 12$ tepat terpenuhi! Tidak mungkin membuat peta bola di mana setiap negara memiliki minimal $6$ tetangga.</p>
  <p>Latihan: Hitung nilai $\sum (6-k)p_k$ untuk kubus ($6$ persegi, tiap persegi bertetangga dengan $4$ persegi lain) dan periksa apakah hasilnya tepat $12$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail teknis program komputer reduksi 1.936 konfigurasi Appel-Haken.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung rumus Euler Bab 14 ke masalah kombinatorial peta.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua peta di bidang datar wajib memakai 4 warna; banyak peta cukup 2 atau 3 warna, teorema hanya menjamin 4 warna *selalu cukup* sebagai batas atas.</p>

  <p><strong>Sumber:</strong> Sumber: Appel, K., & Haken, W. (1977). *Every Planar Map Is Four Colorable. Part I: Discharging*, Illinois J. Math. 21(3) (https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-21/issue-3/Every-planar-map-is-four-colorable-Part-I-Discharging/10.1215/ijm/1256049011.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Contoh peta sederhana</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan contoh peta sederhana dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan pewarnaan 2, 3, dan 4 warna pada peta sederhana dan mengenali pola minimal yang benar-benar memaksa 4 warna (roda ganjil dan $K_4$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta 2-warna (garis dan lingkaran tanpa simpul derajat ganjil di graf dual)</li>
    <li>Peta 3-warna (lingkaran dengan jumlah sektor genap di sekeliling pusat)</li>
    <li>Konfigurasi paksa 4-warna ($K_4$: 1 pusat dikelilingi 3 wilayah saling bersentuhan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah roda wilayah (1 wilayah pusat dikelilingi $m$ wilayah cincin yang berurutan saling bersentuhan) membutuhkan tepat $3$ warna jika $m$ genap, dan tepat $4$ warna jika $m$ ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Periksa wilayah pusat dan beri warna 1.</li>
    <li>2. Warnai cincin wilayah di sekelilingnya secara bergantian warna 2 dan 3.</li>
    <li>3. Jika $m$ ganjil, wilayah terakhir di cincin berbatasan dengan wilayah pertama (warna 2) dan wilayah sebelumnya (warna 3) serta pusat (warna 1), sehingga memaksa warna ke-4.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta 4 pulau yang membentuk 1 pulau tengah dikelilingi 3 pulau cincin ($m=3$ ganjil) tidak mungkin diwarnai dengan 3 warna; ia tepat membutuhkan 4 warna ($K_4$). Sementara jika 1 pulau tengah dikelilingi 4 pulau cincin ($m=4$ genap), hanya perlu 3 warna!</p>
  <p>Latihan: Buatlah peta dengan 6 wilayah yang membutuhkan tepat 4 warna, dan tunjukkan sub-graf $K_4$ di dalamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada peta berjumlah wilayah kecil ($4$–$10$ wilayah).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik pemeriksaan pewarnaan sistematis pada Subbab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi warna secara acak dari pinggir ke tengah tanpa memperhatikan paritas siklus ganjil sehingga keliru mengira suatu peta butuh 4 warna padahal cukup 3.</p>

  <p><strong>Sumber:</strong> Sumber: Appel, K., & Haken, W. (1977). *Every Planar Map Is Four Colorable. Part I: Discharging*, Illinois J. Math. 21(3) (https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-21/issue-3/Every-planar-map-is-four-colorable-Part-I-Discharging/10.1215/ijm/1256049011.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa pewarnaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa pewarnaan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit apakah suatu pewarnaan peta sudah sah (valid) dan menentukan apakah jumlah warnanya masih bisa diperkecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji validitas sisi-per-sisi di sepanjang perbatasan</li>
    <li>Teknik tukar warna rantai Kempe untuk menghemat warna</li>
    <li>Mengenali bukti bahwa suatu peta mustahil diwarnai dengan 3 warna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu pewarnaan $c: V \to \{1, 2, 3, 4\}$ dikatakan sah jika untuk setiap sisi $(u, v) \in E$ berlaku $c(u) \neq c(v)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Periksa satu per satu semua segmen garis perbatasan antara dua wilayah berbeda.</li>
    <li>2. Pastikan dua sisi garis tersebut memiliki warna berbeda.</li>
    <li>3. Jika ada warna ke-5 muncul, gunakan rantai warna bolak-balik (Kempe chain) untuk menukar warna suatu komponen dan membebaskan satu warna.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika dalam pewarnaan sebuah peta ditemukan satu wilayah ber-5 tetangga dikelilingi oleh 4 warna, dan dua tetangga tak bersebelahan memakai warna Merah dan Biru yang tidak terhubung oleh rantai Merah-Biru, menukar Merah$\leftrightarrow$Biru pada komponen salah satunya membebaskan warna untuk wilayah tengah!</p>
  <p>Latihan: Periksa pewarnaan peta 5 wilayah yang diberikan dan temukan apakah ada sepasang wilayah bertetangga yang salah diberi warna sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma pengecekan manual pada peta kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan latihan menggambar dan mewarnai dua tingkat di Subbab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar warna di satu wilayah tanpa menelusuri seluruh rantai Kempe yang terhubung dengannya, sehingga memicu konflik warna di tempat lain.</p>

  <p><strong>Sumber:</strong> Sumber: Appel, K., & Haken, W. (1977). *Every Planar Map Is Four Colorable. Part I: Discharging*, Illinois J. Math. 21(3) (https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-21/issue-3/Every-planar-map-is-four-colorable-Part-I-Discharging/10.1215/ijm/1256049011.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan latihan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar dan mewarnai peta dua tingkat: tingkat 1 (peta kasar 5 wilayah) dan tingkat 2 (sub-pembagian wilayah menjadi 10 wilayah tetap dengan maksimal 4 warna).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Merancang peta tingkat 1 dan pewarnaan 3–4 warna</li>
    <li>Memecah tiap wilayah menjadi sub-wilayah pada tingkat 2</li>
    <li>Menjaga jumlah warna tetap $\le 4$ setelah pembagian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika suatu wilayah ber-warna $k$ dibagi menjadi dua sub-wilayah baru, kita tidak selalu cukup memakai warna lama di sekitarnya; namun Teorema Empat Warna menjamin peta hasil pembagian selalu dapat diwarnai ulang dengan maksimal $4$ warna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tingkat 1: gambar peta dengan 5 wilayah saling berbatasan dan warnai menggunakan 4 warna.</li>
    <li>2. Tingkat 2: bagi dua dari wilayah tersebut dengan garis batas baru menjadi total 7–10 wilayah.</li>
    <li>3. Uji ulang pewarnaan seluruh batas dengan pensil warna maksimal 4 warna.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peta tingkat 1 berupa roda 1 tengah + 4 cincin cukup memakai 3 warna; saat satu wilayah cincin dibelah dua sehingga jumlah cincin menjadi 5 (ganjil), peta tingkat 2 tersebut langsung membutuhkan 4 warna!</p>
  <p>Latihan: Gambar peta tingkat 1 dengan 4 wilayah, belah menjadi 8 wilayah pada tingkat 2, lalu warnai dengan seminimal mungkin warna ($\le 4$).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan desain peta planar manual dengan maksimal 10 wilayah.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian topik topologi murni sebelum dua bab aplikasi dan proyek penutup (Bab 17 dan Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik garis batas baru tanpa mewarnai ulang tetangga yang terpengaruh, sehingga dua sub-wilayah baru terlanjur berwarna sama.</p>

  <p><strong>Sumber:</strong> Sumber: Appel, K., & Haken, W. (1977). *Every Planar Map Is Four Colorable. Part I: Discharging*, Illinois J. Math. 21(3) (https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-21/issue-3/Every-planar-map-is-four-colorable-Part-I-Discharging/10.1215/ijm/1256049011.pdf).</p>
  </details>

  <details>
  <summary><h3>F. Mengapa peta di donat butuh tujuh warna</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan mengapa peta di donat butuh tujuh warna dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara ringkas mengapa teorema 4 warna gagal pada permukaan torus ($g=1$) dan membutuhkan 7 warna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Visualisasi 7 persegi panjang miring di atas persegi torus</li>
    <li>Bukti setiap wilayah dari ke-7 wilayah menyentuh 6 wilayah lainnya</li>
    <li>Kaitan langsung dengan $\chi = 0$ pada Bab 14</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada torus, $\sum (6-k) p_k = 6\chi = 0$ memungkinkan semua wilayah memiliki tepat $6$ tetangga ($p_6 = 7$), sehingga $7$ wilayah saling bertetangga penuh ($K_7$) terwujud dengan $7$ warna wajib.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambarkan persegi torus $1 \times 7$ kolom miring dengan pergeseran periodik.</li>
    <li>2. Beri nomor $1$ hingga $7$ dan periksa tetangga masing-masing di atas, bawah, kiri, dan kanan.</li>
    <li>3. Pastikan setiap angka $i$ bersentuhan dengan ke-6 angka lainnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Susunan kolom berulang dengan pergeseran 2 atau 3 langkah di persegi torus membuat wilayah nomor $1$ bersentuhan dengan $2, 3, 4, 5, 6, 7$ di sepanjang tepi atau batas bawah-atas yang ditempel!</p>
  <p>Latihan: Verifikasi pada diagram peta torus 7-wilayah bahwa tidak ada dua wilayah bernomor sama yang terpisah jika salah satu warna dihapus.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan ringkas sebagai pengayaan komparatif atas Subbab 14.F.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 14 (genus) dan Bab 16 (pewarnaan peta).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peta 7 warna di torus melanggar Teorema Empat Warna; Teorema Empat Warna hanya berlaku untuk bidang datar dan bola ($g=0$).</p>

  <p><strong>Sumber:</strong> Sumber: Richeson, D. S. (2008). *Euler's Gem: The Polyhedron Formula and the Birth of Topology*, Bab 10–16 (https://scispace.com/pdf/euler-s-gem-the-polyhedron-formula-and-the-birth-of-topology-5b9gp0fqvn.pdf).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian kasus pola batik fraktal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep keserupaan diri dan dimensi fraktal dari bagian pertama buku ke kekayaan pola tradisional batik Nusantara.</p>

  <details>
  <summary><h3>A. Menemukan pola berulang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menemukan pola berulang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi elemen keserupaan diri, pengulangan motif (isen-isen), dan simetri translasi-rotasi pada motif batik klasik seperti Kawung, Parang, dan Ceplok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Motif utama (ornamen pokok) vs motif pengisi (isen-isen)</li>
    <li>Pengulangan skala besar ke skala kecil pada batik pesisir dan pedalaman</li>
    <li>Studi Hokky Situngkir tentang dimensi fraktal pada batik tradisional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam analisis geometri fraktal batik, sebuah kain batik memuat motif hierarkis pada beberapa tingkat skala $\varepsilon_1 \gt \varepsilon_2 \gt \varepsilon_3$, sehingga kompleksitas garisnya memiliki dimensi box-counting di antara $1$ dan $2$ (umumnya $D \approx 1{,}3 - 1{,}7$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pilih satu sampel motif batik (misal Kawung atau Megamendung).</li>
    <li>2. Pisahkan antara kisi pengulangan utama (simetri periodik) dan detail isen-isen di dalamnya.</li>
    <li>3. Tandai bagian motif yang mengulang bentuk induk dalam ukuran lebih kecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batik Megamendung Cirebon, lengkungan awan berlapis-lapis dari garis tebal luar mengecil ke lengkungan inti di dalam dengan ritme skala menyerupai kurva bertingkat; sementara pada motif Sawat atau Parang Rusak, isen-isen sisik dan titik mengisi ruang antar-ornamen utama sehingga meningkatkan dimensi fraktal kain!</p>
  <p>Latihan: Amati gambar motif batik Kawung dan tandai tiga tingkat ukuran elemen yang membentuk simetri dan pengisinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aspek geometris dan penskalaan motif tanpa membahas teknik pewarnaan lilin malam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep Bab 1 dan Bab 5 dengan konteks budaya Indonesia.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan pengulangan kisi periodik biasa (seperti papan catur) dengan struktur fraktal; sifat fraktal pada batik muncul dari kekayaan detail bertingkat lintas skala.</p>

  <p><strong>Sumber:</strong> Sumber: Situngkir, H. / InfoBudaya (2023). *Geometri Fraktal pada Batik: Tinjauan Kompleksitas dalam Seni Tradisional* (https://www.infobudaya.net/2023/07/geometri-fraktal-pada-batik-tinjauan-kompleksitas-dalam-seni-tradisional/).</p>
  </details>

  <details>
  <summary><h3>B. Menentukan langkah pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menentukan langkah pengulangan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan aturan generator geometris sederhana untuk menghasilkan variasi motif batik fraktal secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan bentuk dasar (elips Kawung, spiral awan, atau belah ketupat)</li>
    <li>Aturan pengecilan rasio skala $r$ dan sudut rotasi tiap langkah</li>
    <li>Penentuan kedalaman iterasi agar motif tetap rapi dicetak atau digambar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan iterasi motif batik berpusat pada himpunan transformasi kesebangunan $w_i(\mathbf{x}) = r_i R(\theta_i) \mathbf{x} + \mathbf{t}_i$ yang menempatkan salinan motif berukuran $r_i$ pada posisi sudut atau sumbu simetri motif induk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan inisiator (misal satu kelopak bunga Kawung atau belah ketupat).</li>
    <li>2. Tetapkan rasio pengecilan (misal $r = 1/2$ atau $r = 1/3$) dan jumlah salinan anak $N$.</li>
    <li>3. Terapkan 2 hingga 3 tingkat pengulangan agar detail isen-isen tidak bertumpuk.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk variasi 'Kawung Fraktal', mulai dari 4 elips saling bersinggungan di satu pusat (tingkat 0), lalu di dalam tiap elips atau di sela keempat ujungnya tempatkan 4 elips mini berskala $r = 1/3$ (tingkat 1), menghasilkan 16 elips kecil pada tingkat 2 dengan dimensi $D = \frac{\ln 4}{\ln 3} \approx 1{,}26$.</p>
  <p>Latihan: Rancang aturan pengulangan 2 tingkat untuk motif belah ketupat yang di setiap sisinya muncul belah ketupat kecil berskala $r = 1/3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aturan substitusi geometris 2D yang mudah digambar tangan atau diprogram dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan praktik menggambar dua tingkat pada Subbab 17.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rasio $r \gt 0{,}5$ pada $4$ salinan yang saling berdekatan sehingga motif tingkat 2 saling bertabrakan dan tampak kusut.</p>

  <p><strong>Sumber:</strong> Sumber: Situngkir, H. / InfoBudaya (2023). *Geometri Fraktal pada Batik: Tinjauan Kompleksitas dalam Seni Tradisional* (https://www.infobudaya.net/2023/07/geometri-fraktal-pada-batik-tinjauan-kompleksitas-dalam-seni-tradisional/).</p>
  </details>

  <details>
  <summary><h3>C. Menggambar dua tingkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menggambar dua tingkat dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar motif batik fraktal dua tingkat di atas kertas berpetak dengan menjaga proporsi, simetri, dan ketebalan garis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan kertas kisi persegi $12\text{ cm} \times 12\text{ cm}$</li>
    <li>Menggambar tingkat 1 (motif induk dan cabang primer)</li>
    <li>Mengisi tingkat 2 (sub-motif dan isen-isen beraturan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kisi $12\text{ cm} \times 12\text{ cm}$, pembagian sumbu menjadi $3$ atau $4$ bagian menghasilkan satuan kisi $4\text{ cm}$ atau $3\text{ cm}$ untuk tingkat 1, dan $1\text{ cm}$ untuk tingkat 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Buat bingkai persegi $12\text{ cm} \times 12\text{ cm}$ beserta sumbu simetri vertikal, horizontal, dan diagonal.</li>
    <li>2. Gambar motif tingkat 1 dengan garis utama tegas.</li>
    <li>3. Tambahkan motif tingkat 2 berskala $1/3$ pada posisi yang telah ditetapkan dengan garis lebih tipis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada motif Ceplok Fraktal di kotak $12\text{ cm} \times 12\text{ cm}$, bintang segi empat pusat berdiameter $6\text{ cm}$ dikelilingi $4$ bintang berskala $r = 1/3$ (diameter $2\text{ cm}$) di kuadran sudut; pada tingkat 2 setiap bintang sudut mendapat $4$ titik kelopak berdiameter $\approx 0{,}67\text{ cm}$.</p>
  <p>Latihan: Gambarlah rancangan motif batik fraktal dua tingkat bertema daun/parang di dalam petak $9\text{ cm} \times 9\text{ cm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan gambar tangan dua tingkat pada satu modul ubin motif.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan menggambar berulang dari Bab 1–4 pada desain seni.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar tingkat 2 dengan ukuran terlalu kecil ($\lt 2\text{ mm}$) sehingga tidak terbaca dan menyulitkan pengukuran di Subbab 17.D–E.</p>

  <p><strong>Sumber:</strong> Sumber: Situngkir, H. / InfoBudaya (2023). *Geometri Fraktal pada Batik: Tinjauan Kompleksitas dalam Seni Tradisional* (https://www.infobudaya.net/2023/07/geometri-fraktal-pada-batik-tinjauan-kompleksitas-dalam-seni-tradisional/).</p>
  </details>

  <details>
  <summary><h3>D. Menilai hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menilai hasil dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kualitas geometris dan estetika desain batik fraktal berdasarkan konsistensi skala, keseimbangan ruang kosong, dan keterhubungan pola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria penilaian: konsistensi rasio $r$, simetri, dan kepadatan</li>
    <li>Pengecekan kesesuaian antara desain visual dan aturan generator</li>
    <li>Perbaikan ruang terlalu padat atau terlalu kosong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan kerapatan motif dapat dinilai dari fraksi luas terisi pada tingkat $k$ dan keteraturan celah antar-ornamen (tidak menyisakan lubang acak di luar simetri generator).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Periksa apakah semua salinan tingkat 2 memiliki perbandingan ukuran yang seragam terhadap induknya.</li>
    <li>2. Uji simetri lipat/putar desain menggunakan cermin datar atau kertas lipat.</li>
    <li>3. Catat area yang garisnya bertabrakan dan revisi rasio skalanya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pada gambar motif Ceplok tingkat 2 ujung bintang kecil menyentuh garis tengah bintang besar, rasio $r$ perlu diturunkan dari $0{,}4$ menjadi $0{,}3$ agar ruang batas tetap bersih.</p>
  <p>Latihan: Tukar hasil gambar dari Subbab 17.C dengan tolok ukur daftar periksa 4 butir: simetri, rasio skala, kejelasan garis, dan bebas tumpang-tindih.</p>

  <h4>Batas Cakupan</h4>
  <p>Rubrik evaluasi geometris sederhana tanpa perangkat lunak pemrosesan citra.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pengukuran dimensi box-counting motif batik pada Subbab 17.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai hasil hanya dari keindahan subjektif tanpa memeriksa apakah aturan keserupaan diri dua tingkatnya konsisten.</p>

  <p><strong>Sumber:</strong> Sumber: Situngkir, H. / InfoBudaya (2023). *Geometri Fraktal pada Batik: Tinjauan Kompleksitas dalam Seni Tradisional* (https://www.infobudaya.net/2023/07/geometri-fraktal-pada-batik-tinjauan-kompleksitas-dalam-seni-tradisional/).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pola dengan kertas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa pola dengan kertas dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur estimasi dimensi fraktal dari gambar motif batik buatan sendiri menggunakan kisi kotak transparan di atas kertas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran box-counting pada gambar $12\text{ cm} \times 12\text{ cm}$</li>
    <li>Penggunaan tiga ukuran kotak $\varepsilon = 4\text{ cm}, 2\text{ cm}, 1\text{ cm}$</li>
    <li>Membandingkan nilai $D$ motif batik buatan dengan rentang dimensi batik Nusantara ($1{,}3 - 1{,}7$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menghitung cacah kotak terisi $N(4), N(2), N(1)$ pada gambar motif batik, kemiringan garis pada grafik $(\ln(1/\varepsilon), \ln N(\varepsilon))$ memberikan taksiran dimensi box-counting $\hat{D}_B$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tempelkan kisi $\varepsilon = 4\text{ cm}$ ($3 \times 3$ kotak) di atas gambar $12\text{ cm}$ dan hitung $N(4)$.</li>
    <li>2. Ulangi dengan kisi $\varepsilon = 2\text{ cm}$ ($6 \times 6$ kotak) dan $\varepsilon = 1\text{ cm}$ ($12 \times 12$ kotak).</li>
    <li>3. Hitung $\hat{D}_B = \frac{\ln(N(1)/N(4))}{\ln 4}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada motif Kawung ber-isen dua tingkat: $N(4) = 9$ kotak, $N(2) = 26$ kotak, dan $N(1) = 75$ kotak, sehingga $\hat{D}_B = \frac{\ln(75/9)}{\ln 4} = \frac{\ln 8{,}333}{\ln 4} \approx 1{,}53$, tepat berada dalam rentang kompleksitas batik tradisional ($1{,}3$–$1{,}7$).</p>
  <p>Latihan: Hitung estimasi dimensi box-counting gambar motif batik Anda sendiri dari Subbab 17.C dan interpretasikan nilainya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran kasar tiga skala pada gambar manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali metode Bab 5 dan Bab 8 dalam satu studi kasus utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kisi yang tidak membagi habis panjang sisi bingkai gambar ($12\text{ cm}$), sehingga kotak tepi terpotong sebagian dan mengacaukan cacahan.</p>

  <p><strong>Sumber:</strong> Sumber: Situngkir, H. / InfoBudaya (2023). *Geometri Fraktal pada Batik: Tinjauan Kompleksitas dalam Seni Tradisional* (https://www.infobudaya.net/2023/07/geometri-fraktal-pada-batik-tinjauan-kompleksitas-dalam-seni-tradisional/).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek mini pohon fraktal</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu pembaca merancang, menggambar, dan mengaudit proyek mini pohon fraktal lengkap dari penentuan parameter hingga laporan ciri bentuk.</p>

  <details>
  <summary><h3>A. Memilih sudut cabang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memilih sudut cabang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sudut percabangan $\theta$ dan nisbah penyusutan $r$ untuk merancang pohon fraktal simetris atau asimetris yang tidak saling bertabrakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh sudut $\theta$ ($30^\circ, 45^\circ, 60^\circ, 90^\circ$) terhadap bentuk kanopi pohon</li>
    <li>Batas rasio penyusutan kritis $r_{\text{maks}}(\theta)$ agar cabang tidak menabrak batang/cabang lain</li>
    <li>Perbandingan pohon simetris vs pohon condong asimetris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pohon biner simetris dengan sudut cabang $\pm\theta$ dan rasio $r$, kondisi kanopi tidak saling tumpang-tindih untuk sudut tegak lurus ($\theta = 90^\circ$) terjadi bila $r \le \frac{1}{\sqrt{2}} \approx 0{,}707$ (atau secara umum ranting tidak menyentuh garis tengah jika $\sum_{k=1}^{\infty} r^k \sin(k\theta)$ terjaga).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Pilih jenis pohon: simetris ($+\theta$ dan $-\theta$) atau asimetris ($+\theta_1$ dan $-\theta_2$).</li>
    <li>2. Tetapkan sudut $\theta$ yang mudah diukur busur (misal $30^\circ$ atau $45^\circ$).</li>
    <li>3. Pilih rasio panjang $r \in [0{,}5;\; 0{,}7]$ sehingga kanopi tampak penuh namun rapi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sudut $\theta = 45^\circ$ dan rasio $r = 0{,}65$, panjang batang awal $L_0 = 8\text{ cm}$ menghasilkan cabang tingkat $1$ sepanjang $5{,}2\text{ cm}$ dan kanopi yang melebar seimbang seperti pohon rindang; sedangkan pada $\theta = 90^\circ$ dan $r = 1/\sqrt{2}$, ujung-ujung daun tepat bersentuhan membentuk kanopi persegi rapat!</p>
  <p>Latihan: Hitung panjang cabang tingkat 1, 2, dan 3 untuk batang awal $L_0 = 10\text{ cm}$ dengan $r = 0{,}6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pohon biner 2D dengan sudut dan rasio konstan per tingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep keserupaan diri bercabang dari Bab 1 dan Bab 8 ke desain proyek akhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $r \ge 0{,}8$ dengan sudut lebar yang menyebabkan cabang tingkat 3 dan 4 memotong kembali batang utama di bawahnya.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>B. Menentukan kedalaman</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menentukan kedalaman dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan jumlah tingkat iterasi (kedalaman $n$) yang optimal berdasarkan ketebalan garis, ukuran kertas, dan rumus jumlah cabang $2^n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan eksponensial jumlah cabang $2^n$ dan total segmen $2^{n+1}-1$</li>
    <li>Batas resolusi gambar tangan ($n = 4$ atau $n = 5$) vs komputer ($n = 10+$)</li>
    <li>Perhitungan panjang minimum ranting terakhir $r^n L_0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pohon biner dengan kedalaman $n$, banyaknya ranting baru pada tingkat ke-$n$ adalah $2^n$, jumlah seluruh segmen garis dari batang hingga daun adalah $S_n = 2^{n+1} - 1$, dan panjang tiap ranting terkecil adalah $L_n = r^n L_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tentukan ukuran kertas (misal A4 dengan tinggi batang $L_0 = 8\text{ cm}$).</li>
    <li>2. Hitung $L_n = r^n L_0$ untuk $n = 3, 4, 5, 6$ dan hentikan pada $n$ saat $L_n \approx 0{,}5\text{ cm}$ (masih dapat digambar rapi dengan pena).</li>
    <li>3. Hitung total segmen $2^{n+1}-1$ untuk memperkirakan waktu pengerjaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L_0 = 8\text{ cm}$ dan $r = 0{,}6$: pada $n=4$, ranting terkecil $8 \cdot (0{,}6)^4 \approx 1{,}04\text{ cm}$ dengan $2^5 - 1 = 31$ segmen; pada $n=5$, ranting terkecil $\approx 0{,}62\text{ cm}$ dengan $63$ segmen (sangat ideal untuk proyek gambar tangan A4!).</p>
  <p>Latihan: Jika $L_0 = 12\text{ cm}$ dan $r = 0{,}5$, tentukan kedalaman maksimal $n$ agar panjang ranting terakhir tidak kurang dari $0{,}3\text{ cm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan kedalaman disesuaikan untuk eksekusi manual maupun skrip sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin proyek mini di Subbab 18.C dapat diselesaikan dengan rapi dan terukur.</p>

  <h4>Kesalahan umum</h4>
  <p>Menargetkan kedalaman $n = 8$ secara manual di kertas A4 tanpa menghitung bahwa $2^9 - 1 = 511$ segmen akan berujung saling menumpuk.</p>

  <p><strong>Sumber:</strong> Sumber: Barnsley, M. F. (1993). *Fractals Everywhere* (2nd ed.), Bab 2–5 (https://mate.dm.uba.ar/~umolter/materias/referencias/B.pdf).</p>
  </details>

  <details>
  <summary><h3>C. Menggambar cabang berulang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menggambar cabang berulang dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengeksekusi gambar pohon fraktal hingga kedalaman yang telah ditetapkan dengan ketelitian sudut dan panjang bertingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik menggambar bertahap per tingkat (breadth-first) agar simetri terjaga</li>
    <li>Penggunaan busur derajat dan penggaris skala milimeter</li>
    <li>Pemberian variasi ketebalan garis dari batang ke ranting</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada metode gambar bertingkat (*level-by-level*), seluruh $2^k$ cabang pada tingkat $k$ diselesaikan dan diperiksa panjangnya sebelum beranjak ke tingkat $k+1$, sehingga selisih sudut absolut di tiap tingkat tetap di bawah $2^\circ$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Gambar batang utama vertikal berpanjang $L_0$ dari pusat bawah kertas.</li>
    <li>2. Di ujung atas batang, ukur sudut $+\theta$ dan $-\theta$ lalu tarik dua cabang berpanjang $r L_0$.</li>
    <li>3. Ulangi di setiap ujung tingkat $1$, $2$, hingga $n$, dengan selalu mengukur sudut relatif terhadap arah cabang induknya (bukan terhadap garis vertikal kertas!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\theta = 30^\circ$, cabang kanan tingkat 1 bersudut $+30^\circ$ dari vertikal; pada tingkat 2, kedua anaknya masing-masing bersudut $30^\circ + 30^\circ = 60^\circ$ dan $30^\circ - 30^\circ = 0^\circ$ (kembali vertikal!) terhadap sumbu kertas.</p>
  <p>Latihan: Gambarlah proyek pohon fraktal penuh hingga kedalaman $n = 4$ ($31$ segmen) pada kertas A4.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksekusi gambar manual 2D dengan alat tulis standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan konstruksi Bab 1, 2, dan 17 ke dalam satu karya proyek utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur sudut cabang tingkat 2 dan 3 terhadap sumbu vertikal kertas, padahal sudut $\pm\theta$ harus diukur relatif terhadap arah cabang induknya.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kemiripan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan memeriksa kemiripan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keserupaan diri proyek pohon fraktal yang telah dibuat dengan membandingkan sub-pohon kiri/kanan terhadap pohon utuh serta menghitung dimensi ujung daunnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keserupaan diri sub-pohon tingkat 1 terhadap pohon penuh</li>
    <li>Perhitungan dimensi fraktal himpunan ujung daun (canopy tips) $D = \frac{\ln 2}{\ln(1/r)}$</li>
    <li>Evaluasi simetri dan akurasi panjang cabang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika cabang tidak saling tumpang-tindih, himpunan titik-titik ujung daun dari pohon biner simetris ber-rasio $r$ memiliki $N = 2$ salinan serupa-diri berskala $r$, sehingga dimensi fraktal himpunan ujung daunnya adalah $D_{\text{ujung}} = \frac{\ln 2}{\ln(1/r)}$ (untuk $r \gt 1/2$, nilai ini melampaui $1$; atau dibatasi oleh dimensi kerangka $D$ dari $2r^D = 1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tutupi batang utama dengan kertas putih sehingga hanya terlihat satu sub-pohon cabang kiri.</li>
    <li>2. Bandingkan bentuk sub-pohon kiri dengan bentuk pohon utuh (seharusnya tampak sama namun diperkecil faktor $r$).</li>
    <li>3. Hitung dimensi teoretis $D = \frac{\ln 2}{\ln(1/r)}$ dan periksa apakah nilainya masuk akal ($\le 2$ bila tidak tumpang-tindih).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pohon proyek dengan $r = 0{,}6$, dimensi ujung daunnya adalah $D = \frac{\ln 2}{\ln(1/0{,}6)} = \frac{0{,}6931}{0{,}5108} \approx 1{,}357$. Jika Anda memilih $r = 0{,}5$, diperoleh $D = \frac{\ln 2}{\ln 2} = 1{,}000$ tepat!</p>
  <p>Latihan: Hitung dimensi himpunan ujung daun untuk pohon tiga cabang ($N=3$) dengan rasio $r = 1/3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis keserupaan diri berlaku untuk cabang tak bertabrakan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan rumus dimensi Bab 5 langsung ke evaluasi proyek pribadi pembaca.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung dimensi hanya dari batang utama ($D=1$) tanpa menyertakan penskalaan seluruh sub-pohon pada himpunan ujungnya.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>E. Menuliskan ciri bentuk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menuliskan ciri bentuk dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun laporan akhir proyek mini pohon fraktal yang merangkum parameter desain, ciri keserupaan diri, dimensi fraktal, serta sifat topologi pohon (pohon sebagai graf terhubung tanpa siklus).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintesis seluruh parameter proyek ($L_0, \theta, r, n, S_n, D$)</li>
    <li>Ciri topologi graf pohon: terhubung, tanpa siklus, memenuhi $V - E = 1$</li>
    <li>Refleksi penghubung antara geometri fraktal dan topologi awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara topologi, setiap pohon fraktal berhingga kedalaman $n$ merupakan sebuah graf pohon dengan $V = 2^{n+1}$ titik (termasuk akar dan ujung) dan $E = 2^{n+1} - 1$ ruas cabang, sehingga selalu memenuhi invarian topologi $V - E = 1$ (tidak memiliki siklus atau lubang tertutup).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Catat seluruh parameter desain pohon ($L_0, \theta, r, n$).</li>
    <li>2. Hitung total panjang seluruh cabang, dimensi fraktal ujung daun $D$, serta jumlah titik dan ruas ($V, E$).</li>
    <li>3. Tuliskan paragraf kesimpulan yang memadukan ciri fraktal (keserupaan diri, $D$) dan ciri topologi (keterhubungan tanpa siklus, $V - E = 1$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Pohon fraktal proyek dengan $L_0 = 8\text{ cm}, \theta = 45^\circ, r = 0{,}6, n = 5$ memiliki $63$ ruas cabang ($V = 64$ simpul, $V - E = 1$ tanpa siklus) dengan total panjang $\approx 25{,}1\text{ cm}$ dan dimensi fraktal ujung daun $D \approx 1{,}36$.'</p>
  <p>Latihan: Buatlah kartu ringkasan ciri bentuk untuk proyek pohon fraktal Anda sendiri menggunakan 5 metrik di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Laporan penutup proyek mini satu halaman yang menyatukan seluruh konsep buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 24 dengan memadukan bagian Fraktal (Bab 1–9, 17) dan bagian Topologi (Bab 10–16).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung simpul akar (pangkal batang di tanah) saat memverifikasi $V - E = 1$, sehingga tertulis $V = E$.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

  <details>
  <summary><h3>F. Menguji variasi asimetris dan koneksi ke lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan menguji variasi asimetris dan koneksi ke lanjutan dengan definisi operasional, prosedur terstruktur, contoh numerik terverifikasi, serta rujukan akademik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan pohon simetris dengan pohon asimetris ($r_1 \neq r_2$, $\theta_1 \neq \theta_2$) serta merangkum peta jalan menuju geometri transformasi lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Moran untuk pohon asimetris $r_1^D + r_2^D = 1$</li>
    <li>Efek ketimpangan rasio terhadap arah tumbuh kanopi</li>
    <li>Kaitan proyek pohon dengan IFS dan transformasi afine di buku berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pohon biner asimetris dengan dua rasio penyusutan berbeda $r_1, r_2 \in (0,1)$, dimensi fraktal ujung daunnya memenuhi persamaan Moran $r_1^D + r_2^D = 1$ (bila cabang-cabangnya tidak saling tumpang-tindih).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>1. Tetapkan dua rasio berbeda, misalnya $r_1 = 0{,}7$ (kanan) dan $r_2 = 0{,}5$ (kiri).</li>
    <li>2. Uji nilai $D$ pada $0{,}7^D + 0{,}5^D = 1$ dengan tebakan numerik sederhana.</li>
    <li>3. Amati bagaimana kanopi condong ke sisi rasio yang lebih besar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $r_1 = 0{,}7$ dan $r_2 = 0{,}5$, uji $D = 1$: $0{,}7 + 0{,}5 = 1{,}2 \gt 1$; uji $D = 1{,}2$: $0{,}7^{1{,}2} + 0{,}5^{1{,}2} \approx 0{,}652 + 0{,}435 = 1{,}087$; uji $D = 1{,}34$: $0{,}7^{1{,}34} + 0{,}5^{1{,}34} \approx 0{,}620 + 0{,}395 = 1{,}015$, sehingga $D \approx 1{,}37$!</p>
  <p>Latihan: Taksirlah dimensi $D$ untuk pohon asimetris dengan $r_1 = 0{,}6$ dan $r_2 = 0{,}4$ hingga dua angka di belakang koma.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian persamaan Moran dilakukan secara coba-coba numerik tanpa metode Newton.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi konseptual menuju Buku 25 (Geometri Transformasi Lanjut).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata aritmetika $(r_1 + r_2)/2$ lalu memasukkannya ke rumus seragam $\ln 2 / \ln(1/\bar{r})$, padahal hasil yang tepat harus melalui $r_1^D + r_2^D = 1$.</p>

  <p><strong>Sumber:</strong> Sumber: Falconer, K. (2003). *Fractal Geometry: Mathematical Foundations and Applications* (2nd ed.), Bab 1–3 (https://www.muslimuniversity.edu.af/uploads/library/Fractal.Geometry.Mathematical.Foundations.and.Applications.Second.Edition.eBook-EEn_957.pdf).</p>
  </details>

</details>
