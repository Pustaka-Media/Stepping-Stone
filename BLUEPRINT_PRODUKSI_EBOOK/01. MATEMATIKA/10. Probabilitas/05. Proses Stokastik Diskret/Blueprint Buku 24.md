<h1>Rantai Markov: Klasifikasi Keadaan dan Sebaran Stasioner</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> klasifikasi keadaan rantai Markov — terminal dan transient, probabilitas penyerapan, sebaran stasioner, serta kebalikan waktu. Pengantar dasar menjadi milik Buku 23, random walk menjadi milik Buku 25, proses stasioner umum menjadi milik Buku 33.</p>

<p><strong>Prasyarat pembaca:</strong> pembaca telah memahami dasar ruang probabilitas, probabilitas bersyarat, aljabar matriks dasar, serta pengantar matriks transisi dan persamaan Chapman-Kolmogorov dari Buku 23. Seluruh materi dalam buku ini disusun untuk pemelajar sarjana awal hingga menengah dalam Bahasa Indonesia baku tanpa mengandalkan perangkat lunak khusus.</p>

<p><strong>Tujuan akhir buku:</strong> setelah menuntaskan 18 bab (96 subbab), pembaca mampu mengklasifikasikan setiap keadaan dan kelas komunikasi dalam rantai Markov waktu diskret, menghitung matriks fundamental serta probabilitas dan waktu penyerapan, menentukan keberadaan dan ketunggalan sebaran stasioner, menganalisis rekurensi positif dan perilaku limit, serta menguji dan menerapkan sifat pembalik waktu beserta kriteria siklus Kolmogorov.</p>

<details>
<summary><h2>Bab 1: Aksesibilitas dan Komunikasi Antar-Keadaan</h2></summary>

<p><strong>Catatan:</strong> Membangun fondasi keterjangkauan satu arah, komunikasi dua arah, sifat ekuivalensi, matriks Boolean, dan invariansi pola nol-positif.</p>

  <details>
  <summary><h3>A. Definisi keterjangkauan satu arah ($i \to j$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah keadaan $j$ dapat dijangkau dari keadaan $i$ dalam sejumlah berhingga langkah berpeluang positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan transisi satu langkah ($P_{ij}&gt;0$) dan transisi $n$ langkah ($P_{ij}^{(n)}&gt;0$).</li>
    <li>Konvensi refleksif bahwa setiap keadaan menjangkau dirinya sendiri pada langkah $n=0$ ($P_{ii}^{(0)}=1$).</li>
    <li>Hubungan keterjangkauan dengan keberadaan lintasan berarah berbobot positif pada diagram transisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan $j$ disebut <strong>terjangkau</strong> (<em>accessible</em>) dari keadaan $i$, ditulis $i\to j$, jika terdapat bilangan bulat $n\ge 0$ sehingga $P_{ij}^{(n)}&gt;0$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah $i=j$; jika ya, langsung simpulkan $i\to i$ karena $P_{ii}^{(0)}=1$.</li>
    <li>Jika $i\neq j$, telusuri lintasan berarah $i=i_0\to i_1\to\dots\to i_n=j$ dengan $P_{i_{k-1}i_k}&gt;0$ untuk setiap $k$.</li>
    <li>Gunakan sifat $P_{ij}^{(n)}\ge\prod_{k=1}^{n} P_{i_{k-1}i_k}&gt;0$ untuk memastikan keterjangkauan tanpa harus menghitung seluruh entri $P^n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai 3 keadaan dengan $P_{12}=0{,}4$, $P_{23}=0{,}7$, $P_{13}=0$, berlaku $P_{13}^{(2)}\ge 0{,}4\times 0{,}7=0{,}28&gt;0$, sehingga $1\to 3$.</li>
    <li>Latihan: diberikan $P=\begin{pmatrix}0{,}5 &amp; 0{,}5 &amp; 0\\ 0 &amp; 0{,}3 &amp; 0{,}7\\ 0 &amp; 0 &amp; 1\end{pmatrix}$, tentukan apakah $3\to 1$ berlaku (jawaban: tidak, karena dari keadaan $3$ hanya ada panah ke $3$ sehingga $P_{31}^{(n)}=0$ untuk semua $n\ge 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komputasi persamaan Chapman-Kolmogorov umum yang menjadi milik Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk mendefinisikan relasi komunikasi pada Subbab 1B (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $P_{ij}=0$ otomatis berarti $j$ tidak dapat dijangkau dari $i$, padahal lintasan multi-langkah bisa berpeluang positif.</li>
    <li>Melupakan konvensi $n=0$ sehingga salah menyimpulkan $i\not\to i$ ketika $P_{ii}=0$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Relasi komunikasi dua arah ($i \leftrightarrow j$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa dan membedakan keterjangkauan satu arah dengan relasi komunikasi dua arah antar-keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat simultan $i\to j$ dan $j\to i$ untuk mendefinisikan komunikasi.</li>
    <li>Makna fisis komunikasi: keadaan dapat saling dikunjungi berulang kali dalam lintasan rantai.</li>
    <li>Asimetri graf berarah: $i\to j$ tidak mengimplikasikan $j\to i$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua keadaan $i$ dan $j$ disebut <strong>saling berkomunikasi</strong> (<em>communicate</em>), ditulis $i\leftrightarrow j$, jika berlaku sekaligus $i\to j$ dan $j\to i$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji keberadaan lintasan berarah dari $i$ ke $j$ dengan peluang positif.</li>
    <li>Uji keberadaan lintasan berarah dari $j$ ke $i$ dengan peluang positif.</li>
    <li>Simpulkan $i\leftrightarrow j$ hanya jika kedua pengujian bernilai benar.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai 3 keadaan dengan transisi $1\to 2\to 3\to 1$, setiap pasang keadaan memenuhi $i\leftrightarrow j$ melalui lintasan siklus sepanjang $1$ atau $2$.</li>
    <li>Latihan: pada rantai dengan $P_{12}=1$, $P_{21}=0{,}5$, $P_{23}=0{,}5$, $P_{33}=1$, periksa apakah $2\leftrightarrow 3$ (jawaban: tidak, karena $2\to 3$ benar tetapi $3\not\to 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas sifat kualitatif nol-taknol dari matriks $P$; nilai numerik probabilitas kembali dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembuktian bahwa $\leftrightarrow$ adalah relasi ekuivalensi pada Subbab 1C (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $i\leftrightarrow j$ hanya karena ada panah dari $i$ ke $j$ tanpa memeriksa arah sebaliknya.</li>
    <li>Menganggap $P_{ij}&gt;0$ dan $P_{ji}&gt;0$ sebagai syarat perlu komunikasi, padahal jalur balik dapat melewati keadaan perantara.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Bukti sifat refleksif, simetris, dan transitif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara ketat bahwa relasi komunikasi $\leftrightarrow$ merupakan relasi ekuivalensi pada ruang keadaan $S$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat refleksif $i\leftrightarrow i$ dari $P_{ii}^{(0)}=1$.</li>
    <li>Sifat simetris dari definisi konjungsi logis $i\to j \wedge j\to i$.</li>
    <li>Sifat transitif melalui pertidaksamaan Chapman-Kolmogorov $P_{ik}^{(m+n)}\ge P_{ij}^{(m)}P_{jk}^{(n)}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi $\leftrightarrow$ pada ruang keadaan $S$ adalah <strong>relasi ekuivalensi</strong> karena memenuhi sifat refleksif, simetris, dan transitif untuk semua $i,j,k\in S$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tunjukkan refleksivitas: $P_{ii}^{(0)}=1&gt;0\implies i\to i\implies i\leftrightarrow i$.</li>
    <li>Tunjukkan simetri: jika $i\leftrightarrow j$, maka $i\to j$ dan $j\to i$, sehingga $j\leftrightarrow i$.</li>
    <li>Tunjukkan transitivitas: jika $i\leftrightarrow j$ dan $j\leftrightarrow k$, ada $m,n\ge 0$ dengan $P_{ij}^{(m)}&gt;0$ dan $P_{jk}^{(n)}&gt;0$, lalu $P_{ik}^{(m+n)}\ge P_{ij}^{(m)}P_{jk}^{(n)}&gt;0$; lakukan hal serupa dari $k$ ke $i$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $P_{12}^{(2)}=0{,}3$ dan $P_{24}^{(3)}=0{,}5$, maka batas bawah $P_{14}^{(5)}\ge 0{,}15&gt;0$ menjamin $1\to 4$ tanpa mengetahui transisi lain.</li>
    <li>Latihan: buktikan bahwa jika $i\to j$ dan $j\to k$, maka $i\to k$ (jawaban: pilih $m,n\ge 0$ dengan $P_{ij}^{(m)}&gt;0, P_{jk}^{(n)}&gt;0$, gunakan $P_{ik}^{(m+n)}\ge P_{ij}^{(m)}P_{jk}^{(n)}&gt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada ruang keadaan diskrit (terhingga maupun terhitung).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemartisian ruang keadaan menjadi kelas komunikasi pada Bab 2 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan tanda sama dengan pada $P_{ik}^{(m+n)}=P_{ij}^{(m)}P_{jk}^{(n)}$, padahal rumus yang benar adalah pertidaksamaan $\ge$.</li>
    <li>Lupa bahwa penjumlahan seluruh lintasan bersifat non-negatif sehingga satu suku positif sudah cukup untuk menjamin hasil positif.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Representasi matriks Boolean dan keterjangkauan $n$-langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan matriks ketetanggaan Boolean $B$ untuk mendeteksi keterjangkauan pada rantai berdimensi sedang secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi matriks biner $B_{ij}=\mathbf{1}(P_{ij}&gt;0)$ yang mengabaikan besarnya peluang.</li>
    <li>Perkalian Boolean $(B^n)_{ij}$ atau penjumlahan $\sum_{k=0}^{m-1} P^k$ untuk mencari penutup transitif.</li>
    <li>Batas langkah maksimum $m-1$ pada rantai berkeadaan $m$ terhingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Matriks ketetanggaan</strong> $B\in\{0,1\}^{m\times m}$ didefinisikan oleh $B_{ij}=1$ jika $P_{ij}&gt;0$ dan $0$ lainnya; <strong>matriks keterjangkauan</strong> $R$ memiliki $R_{ij}=1\iff i\to j$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ubah setiap entri positif matriks $P$ menjadi $1$ untuk memperoleh $B$.</li>
    <li>Hitung matriks penutup transitif $R=\mathbf{1}\!\left(\sum_{k=0}^{m-1} B^k &gt; 0\right)$ menggunakan aritmatika Boolean atau biasa.</li>
    <li>Bentuk matriks komunikasi $C = R \odot R^{\mathsf{T}}$ (perkalian elemen per elemen); $C_{ij}=1\iff i\leftrightarrow j$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $P=\begin{pmatrix}0 &amp; 1 &amp; 0\\ 0 &amp; 0 &amp; 1\\ 0{,}5 &amp; 0 &amp; 0{,}5\end{pmatrix}$, $m=3$. Diperoleh $B+B^2+I$ seluruh entrinya positif, sehingga $C$ berisi angka $1$ semua (seluruh keadaan saling berkomunikasi).</li>
    <li>Latihan: jelaskan mengapa pangkat $k\ge m$ tidak menambah entri positif baru pada matriks $R$ (jawaban: setiap lintasan sederhana terpendek antara dua simpul berbeda pada graf $m$ simpul memiliki panjang paling banyak $m-1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur graf teoretis; optimasi algoritma graf skala besar tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat penentuan kelas komunikasi secara aljabar pada Subbab 2A (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan matriks identitas $I=B^0$ sehingga keadaan transien tanpa <em>self-loop</em> tampak tidak menjangkau dirinya sendiri.</li>
    <li>Mengalami <em>overflow</em> aritmatika saat menghitung pangkat matriks besar bila tidak memakai operasi Boolean.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Lintasan terpendek dan eksistensi jalur pada graf transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak berarah minimum $d(i,j)$ dan memakainya untuk memahami hambatan transisi dalam rantai Markov.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi jarak berarah $d(i,j)=\min\{n\ge 0: P_{ij}^{(n)}&gt;0\}$.</li>
    <li>Ketaksamaan segitiga untuk jarak berarah: $d(i,k)\le d(i,j)+d(j,k)$.</li>
    <li>Diameter rantai sebagai jarak maksimum antar-semua pasangan keadaan yang saling terjangkau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Jarak berarah</strong> dari $i$ ke $j$ adalah $d(i,j)=\min\{n\ge 0:P_{ij}^{(n)}&gt;0\}$ dengan konvensi $d(i,j)=\infty$ jika $i\not\to j$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan $d(i,i)=0$.</li>
    <li>Lakukan penelusuran melebar (BFS) dari simpul $i$ sepanjang panah dengan $P_{uv}&gt;0$.</li>
    <li>Catat kedalaman pertama kali simpul $j$ ditemukan sebagai $d(i,j)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada siklus terarah $1\to 2\to 3\to 4\to 1$, berlaku $d(1,4)=3$ namun $d(4,1)=1$, menunjukkan bahwa $d$ tidak simetris.</li>
    <li>Latihan: pada rantai dengan panah $1\to 2, 2\to 3, 1\to 3$, tentukan $d(1,3)$ dan $d(3,1)$ (jawaban: $d(1,3)=1$ dan $d(3,1)=\infty$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas waktu pencampuran (<em>mixing time</em>) atau jarak variasi total secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi awal sebelum membahas periode sebagai FPB panjang siklus pada Bab 7 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengasumsikan jarak berarah bersifat simetris seperti jarak Euclidean ($d(i,j)=d(j,i)$).</li>
    <li>Mencampuradukkan panjang lintasan terpendek $d(i,j)$ dengan waktu tunggu rata-rata untuk mencapai $j$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Invariansi struktur komunikasi terhadap nilai peluang positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa klasifikasi aksesibilitas dan komunikasi hanya bergantung pada pola nol dan positif matriks $P$, bukan besarnya angka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua matriks $P$ dan $Q$ disebut ekuivalen secara pola bila $P_{ij}&gt;0\iff Q_{ij}&gt;0$.</li>
    <li>Kekekalan relasi $i\to j$, $i\leftrightarrow j$, dan jarak $d(i,j)$ di bawah perubahan bobot positif.</li>
    <li>Implikasi praktis: ketidakpastian estimasi kecil pada probabilitas tidak mengubah kelas komunikasi selama tidak berubah menjadi nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua matriks stokastik $P$ dan $Q$ pada ruang keadaan $S$ memenuhi $P_{ij}&gt;0\iff Q_{ij}&gt;0$ untuk semua $i,j\in S$, maka keduanya memiliki <strong>struktur keterjangkauan dan komunikasi identik</strong> (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bandingkan lokasi entri nol pada $P$ dan $Q$.</li>
    <li>Pastikan setiap entri positif $P_{ij}&gt;0$ tetap bernilai positif di $Q_{ij}&gt;0$.</li>
    <li>Tarik kesimpulan bahwa seluruh kelas komunikasi dan sifat tertutup/terbuka tidak berubah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mengganti $P_{12}=0{,}9, P_{13}=0{,}1$ menjadi $Q_{12}=0{,}01, Q_{13}=0{,}99$ tidak mengubah kelas komunikasi sama sekali.</li>
    <li>Latihan: apa yang terjadi pada struktur komunikasi jika $Q_{13}$ diubah dari $0{,}1$ menjadi $0$? (jawaban: panah $1\to 3$ hilang, sehingga keterjangkauan dan kelas komunikasi dapat terpecah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi sifat analitik seperti nilai sebaran stasioner atau waktu penyerapan yang bergantung kuat pada angka peluang.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa teori kelas komunikasi selalu bekerja pada graf berarah (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira sebaran stasioner $\pi$ juga tidak berubah saat bobot positif diubah.</li>
    <li>Mengabaikan bahwa perubahan dari angka kecil positif ($10^{-6}$) ke tepat $0$ bersifat mengubah topologi graf secara drastis.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kelas Komunikasi, Dekomposisi Graf, dan Rantai Tak Tereduksi</h2></summary>

<p><strong>Catatan:</strong> Mempartisi ruang keadaan menjadi kelas komunikasi, membentuk graf kondensasi DAG, dan membedakan rantai tak tereduksi dari rantai tereduksi.</p>

  <details>
  <summary><h3>A. Definisi kelas komunikasi dan partisi ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi ruang keadaan $S$ ke dalam kelas-kelas komunikasi yang saling lepas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kelas $C(i)=\{j\in S: i\leftrightarrow j\}$ merupakan kelas ekuivalensi.</li>
    <li>Sifat saling lepas: jika $C(i)\cap C(j)\neq\emptyset$, maka $C(i)=C(j)$.</li>
    <li>Gabungan seluruh kelas komunikasi sama persis dengan $S$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Kelas komunikasi</strong> dari keadaan $i$ adalah himpunan $C(i)=\{j\in S: i\leftrightarrow j\}$; koleksi semua kelas berbeda membentuk <strong>partisi</strong> dari $S$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih keadaan $i$ yang belum terkelaskan.</li>
    <li>Kumpulkan semua keadaan $j$ sehingga terdapat jalur $i\to j$ sekaligus $j\to i$.</li>
    <li>Ulangi hingga seluruh elemen ruang keadaan $S$ masuk ke tepat satu kelas.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $P=\begin{pmatrix}0{,}5 &amp; 0{,}5 &amp; 0\\ 0{,}5 &amp; 0{,}5 &amp; 0\\ 0{,}2 &amp; 0 &amp; 0{,}8\end{pmatrix}$, kelas komunikasinya adalah $C_1=\{1,2\}$ dan $C_2=\{3\}$ karena $3\to 1$ tetapi $1\not\to 3$.</li>
    <li>Latihan: dapatkah dua kelas komunikasi berbeda berbagi satu keadaan perantara? (jawaban: tidak, karena transitivitas relasi $\leftrightarrow$ akan memaksa kedua kelas menjadi identik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas dekomposisi himpunan; sifat rekuren atau transien tiap kelas dianalisis di Bab 5–6.</p>

  <h4>Keterkaitan</h4>
  <p>Padanan langsung dari konsep komponen terhubung kuat (<em>strongly connected components</em>) pada Subbab 2B (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan keadaan yang hanya terhubung satu arah ke dalam kelas yang sama.</li>
    <li>Menyisakan keadaan terisolasi tanpa kelas padahal keadaan tunggal $\{i\}$ selalu membentuk kelas sendiri.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Komponen terhubung kuat dan graf tereduksi (DAG)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusutkan graf transisi menjadi <em>directed acyclic graph</em> (DAG) antarkelas komunikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan satu arah antarkelas: $C_a\to C_b$ bila ada $i\in C_a, j\in C_b$ dengan $i\to j$.</li>
    <li>Bukti tidak adanya siklus antara dua kelas komunikasi berbeda.</li>
    <li>Interpretasi aliran searah dari kelas atas ke kelas bawah (<em>sink</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Graf kondensasi</strong> (atau graf tereduksi) memiliki simpul berupa kelas-kelas komunikasi $C_1,C_2,\dots$ dan panah $C_a\to C_b$ ($a\neq b$) jika terdapat $i\in C_a$ dan $j\in C_b$ dengan $i\to j$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi seluruh komponen terhubung kuat sebagai simpul super $C_a$.</li>
    <li>Gambar panah berarah $C_a\to C_b$ bila ada setidaknya satu transisi positif dari anggota $C_a$ ke anggota $C_b$.</li>
    <li>Urutkan kelas secara topologis sehingga seluruh panah mengalir dari kiri ke kanan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $C_1=\{1,2\}$, $C_2=\{3\}$, $C_3=\{4\}$ dengan panah $1\to 3$ dan $3\to 4$, graf kondensasinya adalah rantai lurus $C_1\to C_2\to C_3$ tanpa siklus.</li>
    <li>Latihan: buktikan bahwa pada graf kondensasi tidak mungkin ada siklus $C_1\to C_2\to C_1$ dengan $C_1\neq C_2$ (jawaban: jika ada, maka semua anggota $C_1$ dan $C_2$ saling berkomunikasi sehingga harus tergabung dalam satu kelas).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada struktur topologis rantai terhingga maupun terhitung lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan urutan blok segitiga atas pada bentuk kanonik matriks di Bab 3 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggambar panah dua arah antara dua kelas komunikasi berbeda pada graf kondensasi.</li>
    <li>Mengira keadaan di dalam satu kelas harus terhubung langsung dengan semua anggota lain tanpa perantara.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Rantai Markov tak tereduksi (<em>irreducible</em>)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan membuktikan ketaktereduksian suatu rantai Markov.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rantai tak tereduksi: hanya memiliki tepat satu kelas komunikasi ($C(i)=S$).</li>
    <li>Kesetaraan: untuk setiap pasangan $(i,j)\in S\times S$, ada $n\ge 0$ dengan $P_{ij}^{(n)}&gt;0$.</li>
    <li>Peran penting ketaktereduksian sebagai syarat ketunggalan sebaran stasioner di Bab 12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai Markov disebut <strong>tak tereduksi</strong> (<em>irreducible</em>) jika seluruh keadaan saling berkomunikasi, yakni untuk setiap $i,j\in S$ terdapat $n\ge 0$ sehingga $P_{ij}^{(n)}&gt;0$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih satu keadaan acuan $i_0\in S$.</li>
    <li>Buktikan $i_0\to j$ untuk seluruh $j\in S$.</li>
    <li>Buktikan $j\to i_0$ untuk seluruh $j\in S$; menurut transitivitas, semua pasangan $(j,k)$ saling berkomunikasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai 2 keadaan dengan $P=\begin{pmatrix}1-\alpha &amp; \alpha\\ \beta &amp; 1-\beta\end{pmatrix}$ bersifat tak tereduksi jika dan hanya jika $\alpha&gt;0$ dan $\beta&gt;0$.</li>
    <li>Latihan: periksa apakah rantai siklus $P_{12}=P_{23}=P_{31}=1$ tak tereduksi (jawaban: ya, karena $1\to 2\to 3\to 1$ membentuk satu siklus yang memuat seluruh keadaan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyamakan tak tereduksi dengan aperiodik atau konvergen; keduanya syarat berbeda (lihat Bab 7 dan 15).</p>

  <h4>Keterkaitan</h4>
  <p>Syarat utama hampir seluruh teorema stasioner dan ergodik di Bab 12–16 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan matriks siklus $P_{12}=P_{23}=P_{31}=1$ bersifat tereduksi hanya karena banyak entri nol.</li>
    <li>Mengira setiap rantai tak tereduksi otomatis memiliki $P^n$ dengan semua entri positif untuk $n$ besar.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Rantai Markov tereduksi dan pemisahan subsistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis rantai yang memiliki dua atau lebih kelas komunikasi dengan memisahkannya menjadi subsistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimal ada dua kelas komunikasi pada rantai tereduksi.</li>
    <li>Adanya penghalang satu arah yang mencegah kembalinya proses ke kelas asal.</li>
    <li>Strategi analisis per kelas: tinjau matriks sub-blok tiap kelas secara terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai Markov disebut <strong>tereduksi</strong> (<em>reducible</em>) apabila memiliki lebih dari satu kelas komunikasi, sehingga terdapat sekurangnya satu pasang $(i,j)\in S^2$ dengan $i\not\to j$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan seluruh kelas komunikasi $C_1,\dots,C_r$ ($r\ge 2$).</li>
    <li>Identifikasi kelas mana yang tidak memiliki panah keluar (tertutup).</li>
    <li>Susun ulang baris dan kolom matriks $P$ berdasarkan kelompok kelas tersebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai identitas $P=I_3$ tereduksi menjadi 3 kelas komunikasi terpisah $\{1\},\{2\},\{3\}$, masing-masing tak terhubung satu sama lain.</li>
    <li>Latihan: pada rantai dengan $P=\begin{pmatrix}1 &amp; 0\\ 0{,}5 &amp; 0{,}5\end{pmatrix}$, apakah rantai ini tereduksi? (jawaban: ya, karena $1\not\to 2$ sehingga kelasnya $\{1\}$ dan $\{2\}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada klasifikasi awal; rumus penyerapan untuk rantai tereduksi dibahas pada Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk menuju konsep himpunan tertutup dan keadaan penyerap pada Bab 3 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan suatu rantai tereduksi pasti memiliki keadaan penyerap tunggal, padahal dapat memiliki beberapa kelas tertutup berukuran lebih dari satu.</li>
    <li>Memakai teorema ketunggalan sebaran stasioner tanpa memeriksa ketaktereduksian terlebih dahulu.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Contoh model terapan klasifikasi kelas komunikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan deskripsi sistem nyata (antrean, keandalan, model populasi) menjadi kelas-kelas komunikasi rantai Markov.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model mesin dengan status sehat, rusak ringan, rusak total yang dapat diperbaiki vs dibuang.</li>
    <li>Model rantai posisi pemain dengan aturan <em>restart</em> atau kondisi berhenti.</li>
    <li>Dampak penambahan satu jalur perbaikan terhadap penyatuan kelas komunikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan stokastik, <strong>penggabungan kelas komunikasi</strong> terjadi bila ditambahkan transisi berpeluang positif dari kelas hilir kembali ke kelas hulu (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan definisi ruang keadaan $S$ sesuai sistem nyata.</li>
    <li>Daftar seluruh transisi fisik yang mungkin terjadi ($P_{ij}&gt;0$).</li>
    <li>Kelompokkan keadaan ke dalam kelas komunikasi lalu tafsirkan artinya dalam konteks sistem.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sistem server dengan status `{Aktif, Siaga, Perawatan, Pensiun}`. Jika `Pensiun` tak dapat kembali ke `Aktif`, maka `{Aktif, Siaga, Perawatan}` adalah satu kelas yang terbuka dan `{Pensiun}` adalah kelas terpisah.</li>
    <li>Latihan: pada sistem server tersebut, bila server pensiun dapat didaur ulang kembali ke `Aktif` dengan peluang $0{,}05$, bagaimana kelas komunikasinya? (jawaban: seluruh empat status menyatu menjadi satu kelas tunggal sehingga rantai menjadi tak tereduksi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan random walk tak terbatas yang menjadi cakupan Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori graf abstrak Bab 1–2 dengan konsep himpunan tertutup pada Bab 3 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan opsi perawatan atau daur ulang dalam deskripsi masalah sehingga salah menganggap suatu keadaan sebagai terminal.</li>
    <li>Memasukkan keadaan yang tak pernah terdefinisi dalam matriks transisi.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 3: Himpunan Tertutup, Keadaan Penyerap, dan Dekomposisi Kanonik</h2></summary>

<p><strong>Catatan:</strong> Mengidentifikasi himpunan tertutup, keadaan penyerap, kelas tertutup tak tereduksi, dan bentuk blok matriks transisi.</p>

  <details>
  <summary><h3>A. Definisi himpunan tertutup (<em>closed class</em>) dan sifat pelestariannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi himpunan keadaan tertutup dan membuktikan bahwa rantai yang memasuki himpunan tersebut tidak pernah meninggalkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $P_{ij}=0$ untuk semua $i\in C$ dan $j\notin C$.</li>
    <li>Konsekuensi bahwa $\sum_{j\in C} P_{ij}=1$ untuk setiap $i\in C$, sehingga sub-matriks $P_C$ stokastik.</li>
    <li>Bukti induksi bahwa $P_{ij}^{(n)}=0$ untuk semua $n\ge 1$ bila $i\in C, j\notin C$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan tak kosong $C\subseteq S$ disebut <strong>tertutup</strong> (<em>closed</em>) jika tidak ada keadaan di luar $C$ yang dapat dijangkau dari $C$, yakni $P_{ij}=0$ untuk setiap $i\in C$ dan $j\notin C$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk setiap $i\in C$, jumlahkan entri baris $P_{ij}$ atas $j\in C$.</li>
    <li>Jika jumlahnya tepat $1$ untuk semua $i\in C$, maka $C$ tertutup.</li>
    <li>Jika ada satu saja $i\in C$ dengan $\sum_{j\in C} P_{ij}&lt;1$, maka $C$ terbuka (memiliki pintu keluar).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $P=\begin{pmatrix}0{,}3 &amp; 0{,}7 &amp; 0 &amp; 0\\ 0{,}4 &amp; 0{,}6 &amp; 0 &amp; 0\\ 0{,}1 &amp; 0 &amp; 0{,}5 &amp; 0{,}4\\ 0 &amp; 0{,}2 &amp; 0{,}3 &amp; 0{,}5\end{pmatrix}$, kelas $C_1=\{1,2\}$ tertutup karena jumlah baris blok $\{1,2\}$ sama dengan $1$, sedangkan $C_2=\{3,4\}$ terbuka.</li>
    <li>Latihan: periksa apakah gabungan dua himpunan tertutup selalu tertutup (jawaban: ya, karena tidak ada transisi keluar dari masing-masing himpunan ke komplemen gabungannya).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat waktu tinggal rata-rata di luar himpunan tertutup (dibahas di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar definisi kelas komunikasi tertutup dan keadaan penyerap pada Subbab 3B–3C (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira himpunan tertutup harus berupa satu keadaan saja; padahal bisa memuat banyak keadaan.</li>
    <li>Mengira tidak boleh ada panah masuk ke himpunan tertutup; himpunan tertutup hanya melarang panah keluar.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Keadaan penyerap (<em>absorbing state</em>)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan penyerap sebagai kasus khusus kelas tertutup berukuran satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keadaan penyerap: $P_{ii}=1$ (sehingga $P_{ij}=0$ untuk semua $j\neq i$).</li>
    <li>Interpretasi fisis: begitu rantai memasuki $i$, rantai tinggal selamanya di $i$.</li>
    <li>Perbedaan keadaan penyerap dengan keadaan yang memiliki $P_{ii}&gt;0$ tetapi kurang dari $1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan $i\in S$ disebut <strong>keadaan penyerap</strong> (<em>absorbing state</em>) jika $P_{ii}=1$, ekuivalen dengan $\{i\}$ adalah himpunan tertutup berukuran $1$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa diagonal utama matriks transisi $P$.</li>
    <li>Tandai setiap indeks $i$ dengan $P_{ii}=1$.</li>
    <li>Pastikan semua entri non-diagonal pada baris $i$ bernilai $0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada permainan lempar koin hingga bangkrut atau mencapai target modal $N$, keadaan $0$ dan $N$ keduanya adalah keadaan penyerap dengan $P_{00}=P_{NN}=1$.</li>
    <li>Latihan: apakah keadaan dengan $P_{ii}=0{,}99$ termasuk keadaan penyerap? (jawaban: tidak, karena masih ada peluang $0{,}01$ meninggalkan keadaan tersebut).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis peluang dan waktu mencapai keadaan penyerap dibahas tuntas di Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Kasus paling sederhana dari kelas tertutup tak tereduksi pada Subbab 3C (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan keadaan terminal/penyerap dengan keadaan yang tidak memiliki panah masuk (<em>source state</em>).</li>
    <li>Lupa bahwa suatu rantai terhingga bisa tidak memiliki keadaan penyerap sama sekali.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Kelas tertutup tak tereduksi (<em>irreducible closed class</em>)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kelas tertutup minimal sebagai sub-rantai mandiri yang tak tereduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: himpunan tertutup $C$ yang tidak memuat himpunan bagian tertutup sejati.</li>
    <li>Ekuivalensi: $C$ adalah kelas komunikasi yang tidak memiliki panah keluar pada graf kondensasi.</li>
    <li>Pembatasan matriks $P_C$ membentuk rantai Markov independen yang tak tereduksi pada $C$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu kelas komunikasi $C$ disebut <strong>tertutup tak tereduksi</strong> (atau <em>essential class</em>) jika $C$ tertutup dan semua pasangan keadaan di dalam $C$ saling berkomunikasi (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bangun graf kondensasi antarkelas komunikasi.</li>
    <li>Tandai seluruh simpul kelas tanpa panah keluar (<em>out-degree</em> $0$).</li>
    <li>Ambil sub-matriks $P_C$ untuk analisis jangka panjang mandiri.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jika graf kondensasi memiliki kelas $C_1\to C_2$ dan $C_1\to C_3$ tanpa panah keluar dari $C_2$ maupun $C_3$, maka $C_2$ dan $C_3$ masing-masing adalah kelas tertutup tak tereduksi.</li>
    <li>Latihan: buktikan bahwa pada setiap rantai Markov dengan ruang keadaan terhingga, sekurang-kurangnya ada satu kelas tertutup tak tereduksi (jawaban: graf kondensasi adalah DAG terhingga tak kosong, sehingga pasti memiliki minimal satu simpul tanpa panah keluar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pada ruang keadaan tak terhingga, eksistensi kelas tertutup tidak selalu dijamin.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan seluruh blok rekuren pada rantai Markov terhingga di Bab 6 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap rantai Markov hanya memiliki tepat satu kelas tertutup.</li>
    <li>Menyatukan dua kelas tertutup berbeda menjadi satu sub-rantai tak tereduksi.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Penyusunan ulang matriks ke bentuk blok segitiga atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ulang indeks ruang keadaan untuk menampilkan struktur kelas tertutup dan kelas terbuka secara visual pada matriks $P$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks permutasi $U$ mengubah $P$ menjadi $U^{\mathsf{T}} P U$ tanpa mengubah sifat rantai.</li>
    <li>Blok diagonal atas mewakili kelas-kelas tertutup $P_1, P_2, \dots, P_k$.</li>
    <li>Blok bawah memuat transisi dari keadaan terbuka ke tertutup ($R$) dan antar-terbuka ($Q$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui pelabelan ulang keadaan, matriks transisi rantai terhingga dapat ditulis dalam <strong>bentuk blok segitiga</strong> $P=\begin{pmatrix}P_C &amp; 0\\ R &amp; Q\end{pmatrix}$ di mana $P_C$ adalah diagonal blok kelas-kelas tertutup (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan keadaan di seluruh kelas tertutup terlebih dahulu.</li>
    <li>Kelompokkan keadaan yang bukan anggota kelas tertutup sesudahnya.</li>
    <li>Tulis ulang baris dan kolom sesuai urutan baru sehingga blok kanan atas bernilai matriks nol $0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $S=\{1,2,3\}$ dengan $2$ penyerap dan $1,3$ saling berkomunikasi serta $3\to 2$, urutan baru $(2, 1, 3)$ memberi $P=\begin{pmatrix}1 &amp; 0 &amp; 0\\ * &amp; * &amp; *\\ * &amp; * &amp; *\end{pmatrix}$.</li>
    <li>Latihan: mengapa blok kanan atas harus seluruhnya nol? (jawaban: karena tidak mungkin berpindah dari keadaan di kelas tertutup menuju keadaan di luarnya).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan invers $(I-Q)^{-1}$ dipelajari khusus pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi aljabar untuk rantai penyerap di Bab 8 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memutar indeks baris tanpa memutar indeks kolom yang sama.</li>
    <li>Menempatkan blok $R$ di kanan atas alih-alih di kiri bawah tanpa menyesuaikan notasi rumus.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Perbandingan kelas tertutup pada ruang terhingga vs terhitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku kelas tertutup pada rantai terhingga dan rantai tak terhingga terhitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $S$ terhingga, setiap kelas tertutup tak tereduksi otomatis dikunjungi tak hingga kali.</li>
    <li>Pada $S$ terhitung, rantai dapat saja tidak pernah masuk ke kelas tertutup (atau bahkan tidak punya kelas tertutup).</li>
    <li>Contoh sederhana: proses lahir-murni $P_{i,i+1}=1$ pada $\mathbb{N}$ tidak memiliki kelas tertutup tak tereduksi minimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang keadaan tak terhingga, sebuah kelas komunikasi bisa bersifat tertutup namun tidak menjamin kepastian kembali ke keadaan awal; sifat tersebut membutuhkan analisis rekurensi Bab 4–5 (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa terlebih dahulu apakah $|S|&lt;\infty$ atau $|S|=\infty$.</li>
    <li>Jika $|S|&lt;\infty$, gunakan fakta bahwa graf kondensasi memiliki minimal satu kelas tertutup.</li>
    <li>Jika $|S|=\infty$, uji kemungkinan rantai hanyut ke tak berhingga tanpa kembali.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai naik murni $P_{n,n+1}=1$ pada $n\ge 0$ hanya memiliki kelas tunggal $\{n\}$ untuk setiap $n$, dan tidak ada satu pun yang tertutup.</li>
    <li>Latihan: apakah rantai naik murni pada $\{0,1,2,3\}$ dengan $P_{33}=1$ memiliki kelas tertutup? (jawaban: ya, karena ruang terhingga; kelas $\{3\}$ adalah keadaan penyerap).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi detail random walk pada $\mathbb{Z}^d$ merupakan materi Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi peringatan penting sebelum mendefinisikan waktu kembali pertama di Bab 4 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan teorema ruang terhingga langsung ke rantai berkeadaan tak terhingga.</li>
    <li>Mengira ketaktereduksian pada $\mathbb{N}$ otomatis menjamin rantai akan kembali ke asal dengan peluang $1$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 4: Waktu Kembali Pertama dan Peluang Kembali</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan waktu kembali pertama, peluang kunjungan pertama rekursif, persamaan konvolusi, dan sifat Markov kuat untuk cacah kunjungan.</p>

  <details>
  <summary><h3>A. Definisi waktu kunjungan pertama ($T_j$) dan waktu kembali ($T_i^+$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan waktu kunjungan pertama $T_j$ (termasuk $n=0$) dari waktu kembali pertama $T_i^+$ (wajib $n\ge 1$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $T_j=\inf\{n\ge 0: X_n=j\}$ dan $T_i^+=\inf\{n\ge 1: X_n=i\}$.</li>
    <li>Konvensi $\inf\emptyset=\infty$ bila rantai tidak pernah mengunjungi keadaan target.</li>
    <li>Jika $X_0=i$, maka $T_i=0$ sedangkan $T_i^+\ge 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Waktu kembali pertama</strong> ke keadaan $i$ didefinisikan sebagai $T_i^+=\inf\{n\ge 1: X_n=i\}$ dengan konvensi $\inf\emptyset=\infty$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Mulai pengamatan dari $X_0=i$.</li>
    <li>Periksa nilai $X_1, X_2, \dots$ secara berurutan.</li>
    <li>Catat indeks terkecil $n\ge 1$ di mana $X_n=i$; jika tidak pernah terjadi, tetapkan $T_i^+=\infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk lintasan $X_0=1, X_1=2, X_2=3, X_3=1, X_4=1$, nilai $T_1=0$, $T_1^+=3$, dan $T_2=1$.</li>
    <li>Latihan: untuk lintasan $X_0=1, X_1=1, X_2=2$, berapa nilai $T_1^+$? (jawaban: $T_1^+=1$, karena $n=1$ adalah langkah pertama $\ge 1$ yang kembali ke keadaan $1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi peubah acak waktu kembali; ekspektasi $E_i[T_i^+]$ dihitung di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk mendefinisikan $f_{ij}^{(n)}$ dan $f_{ii}$ pada Subbab 4B–4C (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan $n\ge 0$ saat menghitung waktu kembali sehingga selalu mendapat $T_i^+=0$.</li>
    <li>Lupa memasukkan nilai $\infty$ dalam ruang sampel $T_i^+$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Peluang kunjungan pertama dalam tepat $n$ langkah ($f_{ij}^{(n)}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang $f_{ij}^{(n)}=P_i(T_j^+=n)$ secara rekursif dari matriks transisi $P$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $f_{ij}^{(1)}=P_{ij}$.</li>
    <li>Syarat kejadian $\{T_j^+=n\}=\{X_1\neq j,\dots,X_{n-1}\neq j, X_n=j\}$.</li>
    <li>Hubungan rekursif $f_{ij}^{(n)}=\sum_{k\neq j} P_{ik} f_{kj}^{(n-1)}$ untuk $n\ge 2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Peluang kunjungan pertama</strong> dalam tepat $n$ langkah ($n\ge 1$) didefinisikan sebagai $f_{ij}^{(n)}=P_i(T_j^+=n)=P(X_1\neq j,\dots,X_{n-1}\neq j,X_n=j\mid X_0=i)$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan basis $f_{ij}^{(1)}=P_{ij}$ untuk semua $i,j$.</li>
    <li>Untuk $n=2$, hitung $f_{ij}^{(2)}=\sum_{k\neq j} P_{ik}P_{kj}$.</li>
    <li>Lanjutkan secara rekursif hingga $n$ yang diminta.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $P=\begin{pmatrix}0{,}2 &amp; 0{,}8\\ 0{,}5 &amp; 0{,}5\end{pmatrix}$, $f_{11}^{(1)}=0{,}2$, $f_{11}^{(2)}=P_{12}P_{21}=0{,}8\times 0{,}5=0{,}4$, dan $f_{11}^{(3)}=P_{12}P_{22}P_{21}=0{,}8\times 0{,}5\times 0{,}5=0{,}2$.</li>
    <li>Latihan: hitung $f_{11}^{(4)}$ pada matriks yang sama (jawaban: $0{,}8\times 0{,}5^2\times 0{,}5=0{,}1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemakaian fungsi pembangkit untuk membalikkan barisan $f_{ij}^{(n)}$ secara analitik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Dijumlahkan atas semua $n\ge 1$ untuk memperoleh $f_{ij}$ pada Subbab 4C (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan $f_{ij}^{(n)}$ dengan $P_{ij}^{(n)}$ (pada $n=2$, $P_{11}^{(2)}=0{,}2^2+0{,}8\cdot 0{,}5=0{,}44\neq 0{,}4=f_{11}^{(2)}$).</li>
    <li>Ikut menjumlahkan $k=j$ dalam rekursi sehingga mengizinkan kunjungan antara.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Peluang total kembali ($f_{ii}$) dan probabilitas kunjungan total ($f_{ij}$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang total kembali $f_{ii}=\sum_{n=1}^{\infty} f_{ii}^{(n)}$ dan menafsirkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peristiwa $\{T_j^+&lt;\infty\}$ sebagai gabungan saling lepas $\bigcup_{n=1}^{\infty}\{T_j^+=n\}$.</li>
    <li>Batas nilai $0\le f_{ij}\le 1$ untuk setiap pasang keadaan.</li>
    <li>Sifat bahwa $1-f_{ii}=P_i(T_i^+=\infty)$ adalah peluang tidak pernah kembali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Peluang kunjungan total</strong> dari $i$ ke $j$ adalah $f_{ij}=P_i(T_j^+&lt;\infty)=\sum_{n=1}^{\infty} f_{ij}^{(n)}$; khususnya $f_{ii}$ adalah peluang rantai akan kembali ke $i$ setidaknya sekali (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan pola umum barisan $f_{ii}^{(n)}$ dari Subbab 4B.</li>
    <li>Jumlahkan deret $\sum_{n=1}^{\infty} f_{ii}^{(n)}$ (biasanya deret geometri pada contoh dasar).</li>
    <li>Cek apakah hasilnya tepat $1$ atau kurang dari $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dari contoh Subbab 4B, $f_{11}=0{,}2+\sum_{n=2}^{\infty} 0{,}8(0{,}5)^{n-1}=0{,}2+0{,}8\cdot\frac{0{,}5}{1-0{,}5}=0{,}2+0{,}8=1$.</li>
    <li>Latihan: pada rantai dengan $P_{11}=0{,}3, P_{12}=0{,}7, P_{22}=1$, hitung $f_{11}$ (jawaban: $f_{11}=f_{11}^{(1)}=0{,}3$, karena begitu masuk ke $2$ tak pernah kembali).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi resmi rekuren vs transien berdasarkan nilai $f_{ii}$ dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung antara $f_{ii}^{(n)}$ dan sifat Markov kuat pada Subbab 4D (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $\sum_{n=1}^{\infty} P_{ii}^{(n)}$ boleh bernilai $\infty$ sedangkan $f_{ii}=\sum_{n=1}^{\infty} f_{ii}^{(n)}$ selalu $\le 1$.</li>
    <li>Mengabaikan suku $f_{ii}^{(1)}=P_{ii}$ dalam penjumlahan.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Persamaan konvolusi penghubung $P_{ij}^{(n)}$ dan $f_{ij}^{(k)}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan relasi dekomposisi kunjungan pertama antara $P_{ij}^{(n)}$ dan $f_{ij}^{(k)}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mempartisi kejadian $\{X_n=j\}$ menurut nilai waktu kunjungan pertama $T_j^+=k\in\{1,\dots,n\}$.</li>
    <li>Bentuk konvolusi diskrit $P_{ij}^{(n)}=\sum_{k=1}^{n} f_{ij}^{(k)} P_{jj}^{(n-k)}$ untuk $n\ge 1$.</li>
    <li>Peran penting konvolusi ini dalam pembuktian kriteria rekurensi $\sum P_{ii}^{(n)}=\infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $i,j\in S$ dan $n\ge 1$, berlaku <strong>persamaan dekomposisi kunjungan pertama</strong> $P_{ij}^{(n)}=\sum_{k=1}^{n} f_{ij}^{(k)} P_{jj}^{(n-k)}$ dengan $P_{jj}^{(0)}=1$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pecah kejadian $\{X_n=j\}$ menjadi himpunan saling lepas berdasarkan kapan pertama kali rantai mencapai $j$ di $k\in\{1,\dots,n\}$.</li>
    <li>Terapkan sifat Markov pada langkah $k$ untuk memperoleh peluang bersyarat $P_{jj}^{(n-k)}$.</li>
    <li>Jumlahkan seluruh suku $k=1$ sampai $n$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada matriks $P=\begin{pmatrix}0{,}2 &amp; 0{,}8\\ 0{,}5 &amp; 0{,}5\end{pmatrix}$, verifikasi $P_{11}^{(2)}=f_{11}^{(1)}P_{11}^{(1)}+f_{11}^{(2)}P_{11}^{(0)}=0{,}2(0{,}2)+0{,}4(1)=0{,}44$.</li>
    <li>Latihan: hitung $P_{11}^{(3)}$ memakai persamaan konvolusi di atas (jawaban: $0{,}2(0{,}44)+0{,}4(0{,}2)+0{,}2(1)=0{,}088+0{,}08+0{,}2=0{,}368$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi-Z secara umum di luar pembuktian kriteria rekurensi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada pembuktian teorema $\sum_{n=0}^{\infty} P_{ii}^{(n)}=\frac{1}{1-f_{ii}}$ di Bab 5 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis indeks akhir $P_{jj}^{(n-k)}$ sebagai $P_{ij}^{(n-k)}$.</li>
    <li>Menghilangkan suku $k=n$ di mana $P_{jj}^{(0)}=1$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Sifat Markov kuat pada waktu kembali berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan sifat Markov kuat untuk menunjukkan bahwa jumlah kunjungan total ke keadaan $i$ berdistribusi geometrik saat $f_{ii}&lt;1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi barisan waktu kembali berurutan $T_i^{(1)}, T_i^{(2)}, \dots$.</li>
    <li>Kemandirian dan identiknya peluang setiap perjalanan kembali setelah mengunjungi $i$.</li>
    <li>Distribusi cacah kunjungan $N_i=\sum_{n=0}^{\infty}\mathbf{1}(X_n=i)$: $P_i(N_i=k)=f_{ii}^{k-1}(1-f_{ii})$ untuk $k\ge 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut <strong>sifat Markov kuat</strong>, diberikan $X_0=i$ dan $f_{ii}&lt;1$, banyaknya kunjungan $N_i=\sum_{n=0}^{\infty}\mathbf{1}(X_n=i)$ (termasuk $n=0$) memenuhi $P_i(N_i\ge k)=f_{ii}^{k-1}$ untuk semua $k\ge 1$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $P_i(N_i\ge 1)=1$ (kunjungan awal di $n=0$).</li>
    <li>Gunakan sifat Markov kuat pada waktu henti $T_i^{(1)}$ untuk mendapat $P_i(N_i\ge 2)=f_{ii}$.</li>
    <li>Ulangi dengan induksi untuk mendapat $P_i(N_i\ge k)=f_{ii}^{k-1}$, lalu $E_i[N_i]=\sum_{k=1}^{\infty} f_{ii}^{k-1}=\frac{1}{1-f_{ii}}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $f_{ii}=0{,}6$, maka peluang rantai kembali tepat $2$ kali ($N_i=3$) adalah $0{,}6^2(1-0{,}6)=0{,}144$, dan rata-rata total kunjungan adalah $E_i[N_i]=\frac{1}{1-0{,}6}=2{,}5$.</li>
    <li>Latihan: jika $f_{ii}=1$, berapakah $P_i(N_i=\infty)$? (jawaban: $P_i(N_i=\infty)=\lim_{k\to\infty} 1^{k-1}=1$, rantai mengunjungi $i$ tak hingga kali hampir pasti).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teori waktu henti umum dibahas pada konteks analisis langkah pertama di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti pembuktian karakterisasi rekuren dan transien pada Bab 5 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa definisi $N_i$ menghitung kunjungan awal di $n=0$ sehingga rata-ratanya $\frac{1}{1-f_{ii}}$ bukan $\frac{f_{ii}}{1-f_{ii}}$.</li>
    <li>Menggunakan rumus geometrik untuk kasus $f_{ii}=1$ dengan membagi nol.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 5: Keadaan Rekuren dan Transien</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan rekurensi dan transiensi, membuktikan kriteria deret dan fungsi pembangkit, serta membangun diagnostik klasifikasi cepat.</p>

  <details>
  <summary><h3>A. Definisi keadaan rekuren dan transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan dan membedakan keadaan rekuren dari keadaan transien berdasarkan nilai peluang kembali $f_{ii}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekuren: $f_{ii}=1$ (pasti kembali setidaknya sekali, sehingga kembali tak hingga kali).</li>
    <li>Transien: $f_{ii}&lt;1$ (ada peluang positif $1-f_{ii}&gt;0$ tidak pernah kembali lagi).</li>
    <li>Dikotomi penuh: setiap keadaan dalam rantai Markov bersifat tepat satu di antara rekuren atau transien.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan $i$ disebut <strong>rekuren</strong> (<em>recurrent</em>) jika $f_{ii}=P_i(T_i^+&lt;\infty)=1$, dan disebut <strong>transien</strong> (<em>transient</em>) jika $f_{ii}&lt;1$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung atau batas-bawah nilai peluang kembali $f_{ii}$.</li>
    <li>Jika $f_{ii}=1$, klasifikasikan sebagai rekuren.</li>
    <li>Jika $f_{ii}&lt;1$ (cukup temukan satu lintasan ke keadaan lain yang tak dapat kembali), klasifikasikan sebagai transien.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $P=\begin{pmatrix}0{,}5 &amp; 0{,}5\\ 0 &amp; 1\end{pmatrix}$, keadaan $1$ transien karena $f_{11}=0{,}5&lt;1$, sedangkan keadaan $2$ rekuren karena $f_{22}=P_{22}=1$.</li>
    <li>Latihan: dapatkah sebuah keadaan bersifat setengah rekuren? (jawaban: tidak, karena dikotomi $f_{ii}=1$ vs $f_{ii}&lt;1$ bersifat eksklusif dan menyeluruh).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan rekuren positif vs rekuren nol baru dibahas pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan peluang kembali Bab 4 dengan kriteria deret pada Subbab 5B (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis bahwa keadaan transien tidak pernah dikunjungi kembali sama sekali (padahal hanya punya peluang positif untuk akhirnya pergi selamanya).</li>
    <li>Mengira setiap keadaan penyerap bukan rekuren.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Kriteria deret $\sum P_{ii}^{(n)}$ dan ekspektasi jumlah kunjungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan divergensi atau konvergensi deret $\sum_{n=0}^{\infty} P_{ii}^{(n)}$ untuk mengklasifikasikan keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan $E_i[N_i]=E_i\!\left[\sum_{n=0}^{\infty}\mathbf{1}(X_n=i)\right]=\sum_{n=0}^{\infty} P_{ii}^{(n)}$.</li>
    <li>Bukti identitas $E_i[N_i]=\frac{1}{1-f_{ii}}$ saat $f_{ii}&lt;1$ dan $\infty$ saat $f_{ii}=1$.</li>
    <li>Kesetaraan: $i$ rekuren $\iff\sum_{n=0}^{\infty} P_{ii}^{(n)}=\infty$; $i$ transien $\iff\sum_{n=0}^{\infty} P_{ii}^{(n)}&lt;\infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan linieritas ekspektasi dan identitas konvolusi, keadaan $i$ bersifat <strong>rekuren</strong> jika dan hanya jika $\sum_{n=0}^{\infty} P_{ii}^{(n)}=\infty$, dan <strong>transien</strong> jika dan hanya jika $\sum_{n=0}^{\infty} P_{ii}^{(n)}&lt;\infty$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis ekspresi eksplisit atau asimtotik untuk $P_{ii}^{(n)}$.</li>
    <li>Uji konvergensi deret $\sum_{n=0}^{\infty} P_{ii}^{(n)}$.</li>
    <li>Jika konvergen ke jumlah $G_{ii}$, maka $i$ transien dan $f_{ii}=1-1/G_{ii}$; jika divergen, maka $i$ rekuren.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $P_{11}^{(n)}=(0{,}6)^n$ untuk semua $n\ge 0$, maka $\sum_{n=0}^{\infty}(0{,}6)^n=\frac{1}{1-0{,}6}=2{,}5&lt;\infty$, sehingga keadaan $1$ transien dengan $f_{11}=1-1/2{,}5=0{,}6$.</li>
    <li>Latihan: pada rantai dengan $P_{ii}^{(n)}=0{,}5$ untuk semua $n\ge 1$, apakah $i$ rekuren? (jawaban: ya, karena $\sum_{n=1}^{\infty} 0{,}5=\infty$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Stirling untuk random walk simetris (dipelajari di Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama pembuktian sifat kelas pada Bab 6 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $P_{ii}^{(n)}\to 0$ otomatis membuat keadaan $i$ transien (deret harmonik $\sum 1/n$ divergen meski sukunya menuju $0$).</li>
    <li>Menghitung $f_{ii}=1/G_{ii}$ alih-alih $f_{ii}=1-1/G_{ii}$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Bukti aljabar identitas $G_{ii}=1/(1-f_{ii})$ melalui fungsi pembangkit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan antara fungsi pembangkit $P_{ii}(s)$ dan $F_{ii}(s)$ untuk membuktikan kriteria deret secara elegan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $P_{ii}(s)=\sum_{n=0}^{\infty} P_{ii}^{(n)} s^n$ dan $F_{ii}(s)=\sum_{n=1}^{\infty} f_{ii}^{(n)} s^n$ untuk $0\le s&lt;1$.</li>
    <li>Penerapan teorema konvolusi: $P_{ii}(s)=1+F_{ii}(s)P_{ii}(s)\implies P_{ii}(s)=\frac{1}{1-F_{ii}(s)}$.</li>
    <li>Pengambilan limit $s\uparrow 1$ menggunakan teorema konvergensi monoton.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $s\in[0,1)$, <strong>identitas fungsi pembangkit</strong> menyatakan $P_{ii}(s)=\frac{1}{1-F_{ii}(s)}$; saat $s\uparrow 1$, diperoleh $\sum_{n=0}^{\infty} P_{ii}^{(n)}=\frac{1}{1-f_{ii}}$ dalam $[1,\infty]$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kalikan $P_{ii}^{(n)}=\sum_{k=1}^{n} f_{ii}^{(k)} P_{ii}^{(n-k)}$ dengan $s^n$ dan jumlahkan untuk $n\ge 1$.</li>
    <li>Tambahkan suku $n=0$ ($P_{ii}^{(0)}=1$) di kedua ruas.</li>
    <li>Selesaikan untuk $P_{ii}(s)$, lalu ambil limit $s\uparrow 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $F_{ii}(s)=0{,}5s+0{,}25s^2$, maka $f_{ii}=F_{ii}(1)=0{,}75$ dan $P_{ii}(1)=\frac{1}{1-0{,}75}=4$.</li>
    <li>Latihan: mengapa diperlukan $s&lt;1$ sebelum mengambil limit $s\uparrow 1$? (jawaban: agar kedua deret konvergen mutlak sehingga manipulasi aljabar dan pembagian $1-F_{ii}(s)&gt;0$ sah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi fungsi pembangkit untuk kriteria rekurensi saja.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembuktian probabilistik sifat Markov kuat pada Subbab 4E (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung membagi $1-f_{ii}$ saat $s=1$ tanpa proses limit $s\uparrow 1$.</li>
    <li>Menyertakan suku $k=0$ dalam $F_{ii}(s)$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Perilaku limit $P_{ij}^{(n)}\to 0$ bila $j$ transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa peluang berada di sembarang keadaan transien $j$ selalu menuju nol seiring $n\to\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterhubungan $\sum_{n=1}^{\infty} P_{ij}^{(n)}=f_{ij}\sum_{m=0}^{\infty} P_{jj}^{(m)}&lt;\infty$ saat $j$ transien.</li>
    <li>Syarat perlu konvergensi deret tak hingga: suku ke-$n$ wajib menuju $0$.</li>
    <li>Kesimpulan bahwa rantai berkeadaan terhingga tidak dapat seluruhnya transien.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika keadaan $j$ bersifat <strong>transien</strong>, maka untuk setiap keadaan awal $i\in S$ berlaku $\sum_{n=0}^{\infty} P_{ij}^{(n)}&lt;\infty$, yang mengimplikasikan $\lim_{n\to\infty} P_{ij}^{(n)}=0$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $E_i[N_j]=\sum_{n=0}^{\infty} P_{ij}^{(n)}$ dan hubungkan dengan $f_{ij}E_j[N_j]$.</li>
    <li>Gunakan fakta $E_j[N_j]&lt;\infty$ (karena $j$ transien) dan $f_{ij}\le 1$.</li>
    <li>Simpulkan $P_{ij}^{(n)}\to 0$ sebagai akibat langsung konvergensi deret.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila semua $m$ keadaan pada rantai terhingga bersifat transien, maka $1=\lim_{n\to\infty}\sum_{j=1}^{m} P_{ij}^{(n)}=\sum_{j=1}^{m}\lim_{n\to\infty} P_{ij}^{(n)}=0$, suatu kontradiksi.</li>
    <li>Latihan: apakah pernyataan $P_{ij}^{(n)}\to 0$ mengimplikasikan $j$ transien? (jawaban: tidak, pada keadaan rekuren nol seperti random walk 1D simetris juga berlaku $P_{ij}^{(n)}\to 0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus rekuren nol diulas singkat sebagai pembanding; detailnya di Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan eksistensi keadaan rekuren pada setiap rantai terhingga di Bab 6 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menukar posisi limit dan penjumlahan tak hingga pada ruang keadaan tak terhingga.</li>
    <li>Menganggap $P_{jj}^{(n)}\to 0$ sebagai syarat cukup transiensi.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Himpunan transien dan peluang kabur langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi keadaan transien secara cepat tanpa menjumlahkan deret, cukup dengan mencari satu jalur satu arah menuju keadaan lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip praktis: jika ada $j$ dengan $i\to j$ namun $j\not\to i$, maka $i$ pasti transien.</li>
    <li>Bukti: ada $m\ge 1$ dengan $P_{ij}^{(m)}&gt;0$, sehingga $1-f_{ii}=P_i(T_i^+=\infty)\ge P_{ij}^{(m)}&gt;0$.</li>
    <li>Aplikasi cepat pada diagram graf transisi terhingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat keadaan $j$ sedemikian sehingga $i\to j$ tetapi $j\not\to i$, maka keadaan $i$ pasti <strong>transien</strong> karena $1-f_{ii}\ge P_{ij}^{(m)}&gt;0$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari keadaan $j$ yang dapat dicapai dari $i$ dalam $m$ langkah positif.</li>
    <li>Pastikan tidak ada lintasan balik dari $j$ ke $i$.</li>
    <li>Tarik kesimpulan seketika bahwa $i$ transien.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $P=\begin{pmatrix}0{,}4 &amp; 0{,}4 &amp; 0{,}2\\ 0{,}3 &amp; 0{,}7 &amp; 0\\ 0 &amp; 0 &amp; 1\end{pmatrix}$, karena $1\to 3$ ($P_{13}=0{,}2$) tetapi $3\not\to 1$, maka $1$ transien.</li>
    <li>Latihan: dengan informasi yang sama, apakah keadaan $2$ juga transien? (jawaban: ya, karena $2\to 1\to 3$ tetapi $3\not\to 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode ini merupakan syarat cukup untuk transiensi; pada ruang tak terhingga, keadaan tanpa jalan kabur satu arah tetap bisa transien.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat klasifikasi awal sebelum dekomposisi ruang keadaan pada Bab 6 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira bahwa ketiadaan jalur satu arah pada rantai tak terhingga otomatis menjamin keadaan rekuren.</li>
    <li>Lupa mengecek jalur tidak langsung $2\to 1\to 3$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Ringkasan diagnostik awal rekuren vs transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi tercepat di antara uji jalur kabur, kriteria deret, dan sifat ruang terhingga untuk mengklasifikasikan suatu keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur keputusan tiga tahap: cek jalur keluar satu arah, cek penutupan kelas pada $|S|&lt;\infty$, dan uji deret $\sum P_{ii}^{(n)}$.</li>
    <li>Daftar periksa ketepatan batas bawah $f_{ii}$ dan nilai $E_i[N_i]$.</li>
    <li>Kombinasi kriteria aljabar dan graf untuk meminimalkan kesalahan klasifikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu <strong>diagnostik klasifikasi keadaan</strong> memadukan uji topologi graf ($i\to j, j\not\to i$) dengan uji analitik ($\sum_{n=0}^{\infty} P_{ii}^{(n)}=\infty$ atau $f_{ii}=1$) (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah $|S|&lt;\infty$; jika ya, identifikasi semua kelas komunikasi.</li>
    <li>Tandai semua kelas yang memiliki panah keluar sebagai transien.</li>
    <li>Tandai semua kelas tertutup pada rantai terhingga sebagai rekuren; untuk $|S|=\infty$, terapkan uji deret.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai 4 keadaan dengan $C_1=\{1,2\}$ terbuka menuju $C_2=\{3,4\}$ tertutup langsung selesai dalam 2 detik: $\{1,2\}$ transien, $\{3,4\}$ rekuren.</li>
    <li>Latihan: mengapa pendekatan diagnostik ini gagal mengklasifikasikan random walk 3D? (jawaban: karena ruang keadaannya tak terhingga dan tak tereduksi sehingga tak ada kelas terbuka; diperlukan uji deret $\sum P_{00}^{(n)}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komputasi matriks fundamental untuk keadaan transien (Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup fondasi individu Bab 5 dan menyiapkan pembuktian teorema sifat kelas di Bab 6 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencari deret eksplisit $P_{ii}^{(n)}$ padahal uji graf satu arah sudah langsung menjawab.</li>
    <li>Menggunakan aturan 'tertutup $\implies$ rekuren' tanpa memeriksa syarat $|S|&lt;\infty$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 6: Sifat Kelas dan Dekomposisi Ruang Keadaan</h2></summary>

<p><strong>Catatan:</strong> Membuktikan rekurensi sebagai sifat kelas, ketertutupan kelas rekuren, dekomposisi global S = T U R1 U R2..., dan kepastian kunjungan pada kelas rekuren.</p>

  <details>
  <summary><h3>A. Bukti rekurensi dan transiensi sebagai sifat kelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jika $i\leftrightarrow j$ dan $i$ rekuren, maka $j$ juga rekuren (dan serupa untuk transien).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksistensi $m,r\ge 0$ dengan $P_{ij}^{(m)}&gt;0$ dan $P_{ji}^{(r)}&gt;0$.</li>
    <li>Pertidaksamaan Chapman-Kolmogorov bertingkat: $P_{jj}^{(r+n+m)}\ge P_{ji}^{(r)} P_{ii}^{(n)} P_{ij}^{(m)}$.</li>
    <li>Penjumlahan atas $n\ge 0$ memindahkan divergensi deret dari $i$ ke $j$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi dan transiensi adalah <strong>sifat kelas</strong> (<em>class properties</em>): apabila $i\leftrightarrow j$, maka $i$ rekuren jika dan hanya jika $j$ rekuren (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Asumsikan $i$ rekuren dan $i\leftrightarrow j$, lalu pilih $m,r\ge 0$ dengan $P_{ij}^{(m)}&gt;0, P_{ji}^{(r)}&gt;0$.</li>
    <li>Gunakan $P_{jj}^{(r+n+m)}\ge P_{ji}^{(r)} P_{ii}^{(n)} P_{ij}^{(m)}$ untuk setiap $n\ge 0$.</li>
    <li>Jumlahkan kedua ruas atas $n\ge 0$; karena ruas kanan bernilai $P_{ji}^{(r)}P_{ij}^{(m)}\cdot\infty=\infty$, maka $j$ rekuren.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dalam kelas komunikasi $\{1,2,3\}$, begitu terbukti $1$ rekuren, otomatis $2$ dan $3$ rekuren tanpa menghitung $P_{22}^{(n)}$ maupun $P_{33}^{(n)}$.</li>
    <li>Latihan: buktikan pernyataan kontrapositif bahwa jika $i$ transien dan $i\leftrightarrow j$, maka $j$ transien (jawaban: jika $j$ rekuren, menurut sifat kelas $i$ harus rekuren, kontradiksi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika hanya ada keterjangkauan satu arah $i\to j$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan setiap kelas komunikasi memiliki label tunggal rekuren atau transien pada Subbab 6B (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $i\to j$ dengan $i$ rekuren membuat $j$ sekadar ikut rekuren padahal sebenarnya memaksa $j\to i$ juga (Subbab 6B).</li>
    <li>Mengalikan dua ketaksamaan tanpa memeriksa faktor $P_{ji}^{(r)}P_{ij}^{(m)}$ konstan terhadap $n$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Bukti setiap kelas rekuren pasti tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa keadaan rekuren tidak mungkin memiliki lintasan berpeluang positif menuju keadaan yang tak dapat kembali ke dirinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $i$ rekuren dan $i\to j$, maka wajib berlaku $j\to i$ (dan akibatnya $j$ juga rekuren).</li>
    <li>Kontrapositif dari uji kabur Subbab 5E.</li>
    <li>Konsekuensi: seluruh anggota kelas rekuren membentuk himpunan tertutup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika keadaan $i$ <strong>rekuren</strong> dan $i\to j$, maka $j\to i$ dan $j$ juga rekuren; dengan demikian setiap <strong>kelas komunikasi rekuren bersifat tertutup</strong> (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Misalkan $i$ rekuren dan $i\to j$, tetapi Andaikan $j\not\to i$.</li>
    <li>Pilih $m\ge 1$ dengan $P_{ij}^{(m)}&gt;0$; maka peluang tidak pernah kembali ke $i$ paling sedikit $P_{ij}^{(m)}&gt;0$.</li>
    <li>Kontradiksi dengan $f_{ii}=1$, sehingga harus berlaku $j\to i$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dalam rantai komunikasi, kelas $\{1,2\}$ yang memiliki panah keluar ke $3$ tidak mungkin rekuren meskipun $P_{12}=P_{21}=0{,}499$.</li>
    <li>Latihan: jika $C$ kelas rekuren, dapatkah ada panah keluar dari $C$ menuju kelas rekuren lain? (jawaban: tidak, karena kelas rekuren tertutup).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Konversnya (tertutup $\implies$ rekuren) hanya dijamin untuk ruang keadaan terhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Membentuk struktur dekomposisi ruang keadaan pada Subbab 6C (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan sembarang kelas tertutup tak terhingga otomatis rekuren.</li>
    <li>Mengira keadaan rekuren tidak dapat dimasuki dari keadaan transien.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Dekomposisi ruang keadaan $S = T \cup R_1 \cup R_2 \cup \dots$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memartisi ruang keadaan rantai Markov mana pun ke dalam gabungan kelas-kelas rekuren tertutup dan satu himpunan keadaan transien.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengumpulan seluruh keadaan transien dalam $T$.</li>
    <li>Pemisahan seluruh keadaan rekuren menjadi kelas-kelas komunikasi tertutup saling lepas $R_1, R_2, \dots$.</li>
    <li>Sifat jangka panjang: rantai dari $R_k$ tinggal di $R_k$ selamanya; rantai dari $T$ dapat menuju salah satu $R_k$ lalu tinggal di sana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang keadaan rantai Markov memiliki <strong>dekomposisi unik</strong> $S = T \cup R_1 \cup R_2 \cup \dots$ di mana $T$ adalah himpunan seluruh keadaan transien dan setiap $R_k$ adalah kelas komunikasi rekuren tertutup (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan keadaan ke dalam kelas-kelas komunikasi.</li>
    <li>Pisahkan kelas tertutup yang rekuren sebagai $R_1, R_2, \dots$.</li>
    <li>Gabungkan seluruh sisa keadaan transien ke dalam himpunan $T$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai 5 keadaan dengan $1\leftrightarrow 2$, $3\to 1$, $4\leftrightarrow 5$ tanpa panah lain terdekomposisi menjadi $T=\{3\}$, $R_1=\{1,2\}$, dan $R_2=\{4,5\}$.</li>
    <li>Latihan: pada contoh tersebut, apakah dari $X_0=4$ rantai pernah memasuki $R_1$? (jawaban: tidak, karena $R_2$ tertutup dan saling lepas dari $R_1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menitikberatkan pada partisi struktural; peluang jatuh ke $R_k$ dari $T$ dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–5 menjadi peta struktur global rantai Markov (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa $T$ boleh berupa gabungan beberapa kelas transien yang saling terhubung satu arah.</li>
    <li>Mengira setiap rantai Markov memiliki himpunan $T$ yang tak kosong.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Bukti setiap kelas tertutup terhingga bersifat rekuren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara formal bahwa pada ruang keadaan terhingga, tidak semua keadaan dapat bersifat transien dan setiap kelas tertutup terhingga pasti rekuren.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti melalui batas $P_{ij}^{(n)}\to 0$ saat $j$ transien.</li>
    <li>Kontradiksi $\sum_{j\in C} P_{ij}^{(n)}=1$ terhadap jumlah terhingga batas nol.</li>
    <li>Penggabungan dengan sifat kelas untuk menyimpulkan seluruh anggota $C$ rekuren.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $C$ adalah <strong>himpunan tertutup terhingga</strong> yang tak tereduksi, maka seluruh keadaan dalam $C$ bersifat <strong>rekuren</strong> (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pandang sub-rantai pada $C$ dengan $|C|&lt;\infty$.</li>
    <li>Andaikan ada satu keadaan $i\in C$ yang transien; karena sifat kelas, seluruh $j\in C$ transien.</li>
    <li>Maka $\lim_{n\to\infty} P_{ij}^{(n)}=0$ untuk setiap $j\in C$, bertentangan dengan $\sum_{j\in C} P_{ij}^{(n)}=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai Markov tak tereduksi dengan $100$ keadaan pasti rekuren sepenuhnya tanpa perlu menghitung satu pun nilai $f_{ii}$.</li>
    <li>Latihan: mengapa argumen pertukaran limit dan jumlah gagal ketika $|C|=\infty$? (jawaban: untuk penjumlahan tak terhingga, jumlah suku yang masing-masing menuju $0$ tetap dapat bernilai $1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk $|C|&lt;\infty$; pada $|C|=\infty$ dapat terjadi transiensi menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan utama mengapa analisis rantai terhingga jauh lebih sederhana (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyatakan bahwa 'semua keadaan pada rantai terhingga pasti rekuren' (salah jika ada kelas terbuka/transien).</li>
    <li>Melupakan syarat tak tereduksi saat menerapkan 'ada satu rekuren maka semua di $C$ rekuren'.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Kepastian kunjungan antar-keadaan dalam satu kelas rekuren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jika $i$ dan $j$ berada dalam kelas rekuren yang sama, maka $f_{ij}=1$ dan rantai mengunjungi $j$ tak hingga kali hampir pasti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Implikasi $i\leftrightarrow j$ dan $i$ rekuren $\implies f_{ij}=1$.</li>
    <li>Keterpaduan dengan sifat Markov kuat: seluruh keadaan di $R_k$ dikunjungi tak hingga kali.</li>
    <li>Contoh terapan: sistem antrean terbatas atau rantai dua keadaan terhubung penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $i$ dan $j$ berada pada <strong>kelas rekuren yang sama</strong>, maka $f_{ij}=P_i(T_j^+&lt;\infty)=1$ dan $P_i(N_j=\infty)=1$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Andaikan $f_{ij}&lt;1$ sehingga $P_i(T_j^+=\infty)&gt;0$.</li>
    <li>Pilih $m\ge 1$ dengan $P_{ji}^{(m)}&gt;0$; maka peluang tidak kembali ke $j$ dari $j$ sendiri sekurang-kurangnya $P_{ji}^{(m)}P_i(T_j^+=\infty)&gt;0$.</li>
    <li>Kontradiksi dengan rekurensi $j$ ($f_{jj}=1$), sehingga wajib $f_{ij}=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai 2 keadaan dengan $P_{12}=0{,}001$ dan $P_{21}=0{,}999$, tetap berlaku $f_{12}=1$ dan $f_{21}=1$ meskipun perlu banyak langkah untuk berpindah.</li>
    <li>Latihan: jika $i\in T$ dan $j\in R_k$, apakah $f_{ij}$ harus sama dengan $1$? (jawaban: tidak, jika masih ada kelas rekuren lain $R_l$ yang juga terjangkau dari $i$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung rata-rata jumlah langkah untuk berpindah (dibahas di Bab 10 dan 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan sifat kelas berikutnya yaitu periodisitas di Bab 7 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $f_{ij}=1$ bermakna transisi terjadi dalam sedikit langkah.</li>
    <li>Menyamakan $f_{ij}=1$ dengan $P_{ij}&gt;0$ satu langkah.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 7: Periodisitas, FPB, dan Aperiodisitas</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan periode melalui FPB waktu kembali, membuktikan sifat kelas, menganalisis aperiodisitas dan subkelas siklik, serta menghubungkannya dengan matriks reguler.</p>

  <details>
  <summary><h3>A. Definisi periode keadaan dan himpunan waktu kembali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung periode suatu keadaan menggunakan faktor persekutuan terbesar dari himpunan waktu kembali berpeluang positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan waktu kembali $I(i)=\{n\ge 1: P_{ii}^{(n)}&gt;0\}$.</li>
    <li>Penggunaan FPB ($\gcd$) untuk mendefinisikan periode $d(i)$.</li>
    <li>Konvensi $d(i)=0$ atau tak terdefinisi bila $I(i)=\emptyset$ (keadaan yang tak pernah bisa kembali ke dirinya sendiri).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode keadaan $i$ didefinisikan sebagai $d(i)=\gcd\{n\ge 1: P_{ii}^{(n)}&gt;0\}$, yaitu faktor persekutuan terbesar dari semua waktu kembali berpeluang positif (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun semua lintasan tertutup dari $i$ kembali ke $i$ dan catat panjangnya.</li>
    <li>Kumpulkan panjang lintasan tersebut ke dalam himpunan $I(i)$.</li>
    <li>Hitung $d(i)=\gcd(I(i))$; jika $P_{ii}&gt;0$ (ada gelung diri), maka $1\in I(i)$ sehingga langsung $d(i)=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada siklus $1\to 2\to 3\to 1$ deterministik, $I(1)=\{3,6,9,\dots\}$ sehingga $d(1)=\gcd\{3,6,9,\dots\}=3$.</li>
    <li>Latihan: jika dari keadaan $1$ terdapat dua siklus primitif berpanjang $4$ dan $6$ yang kembali ke $1$, berapakah $d(1)$? (jawaban: $d(1)=\gcd(4,6)=2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis spektral nilai eigen pada lingkaran satuan yang melampaui ruang lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung untuk membuktikan bahwa periodisitas merupakan sifat kelas di Subbab 7B (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira periode adalah waktu kembali terpendek $\min I(i)$, padahal periode adalah $\gcd I(i)$.</li>
    <li>Melupakan bahwa kombinasi linear siklus berpanjang $4$ dan $6$ menghasilkan waktu kembali $10,12,14,\dots$ yang semuanya kelipatan $2$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Bukti periodisitas sebagai sifat kelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa dua keadaan yang saling berkomunikasi selalu memiliki periode yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan lintasan pulang-pergi $i\to j$ (panjang $m$) dan $j\to i$ (panjang $n$).</li>
    <li>Pembuktian keterbagian $d(i)\mid d(j)$ dan simetrisnya $d(j)\mid d(i)$.</li>
    <li>Penyederhanaan klasifikasi dengan menetapkan satu nilai periode bagi setiap kelas komunikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $i\leftrightarrow j$, maka $d(i)=d(j)$; oleh karena itu <strong>periodisitas adalah sifat kelas</strong> (<em>class property</em>) (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih $m,n\ge 0$ sedemikian sehingga $P_{ij}^{(m)}&gt;0$ dan $P_{ji}^{(n)}&gt;0$.</li>
    <li>Amati bahwa $P_{ii}^{(m+n)}\ge P_{ij}^{(m)}P_{ji}^{(n)}&gt;0$, sehingga $d(i)\mid (m+n)$.</li>
    <li>Untuk sembarang $k\ge 1$ dengan $P_{jj}^{(k)}&gt;0$, berlaku $P_{ii}^{(m+k+n)}\ge P_{ij}^{(m)}P_{jj}^{(k)}P_{ji}^{(n)}&gt;0$, maka $d(i)\mid (m+k+n)$ sehingga $d(i)\mid k$; jadi $d(i)\mid d(j)$, dan secara simetris $d(j)\mid d(i)$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada graf bipartit lengkap $K_{2,3}$ dengan transisi seragam, semua keadaan saling berkomunikasi dan setiap lintasan tertutup berpanjang genap, sehingga seluruh kelas berperiode $2$.</li>
    <li>Latihan: pada rantai tak tereduksi dengan $P_{11}&gt;0$ tetapi $P_{22}=0$, berapakah $d(2)$? (jawaban: $d(2)=1$, karena $1\leftrightarrow 2$ dan $d(1)=1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemisahan subkelas siklik untuk rantai kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat kelas setelah rekurensi dan transiensi pada Bab 6 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung periode secara terpisah untuk tiap keadaan pada kelas besar tanpa memanfaatkan sifat kelas.</li>
    <li>Mengira $P_{22}=0$ berarti keadaan $2$ otomatis periodik dengan $d(2)\ge 2$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Aperiodisitas dan kriteria praktis gelung diri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali rantai aperiodik dan memanfaatkan kondisi cukup berupa gelung diri serta kombinasi koprima.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi keadaan dan kelas <strong>aperiodik</strong> ($d=1$).</li>
    <li>Kondisi cukup $P_{ii}&gt;0$ bagi satu keadaan $i$ dalam kelas tak tereduksi.</li>
    <li>Kriteria dua siklus primitif berpanjang koprima ($\gcd(a,b)=1$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu keadaan atau kelas disebut <strong>aperiodik</strong> apabila periodenya $d=1$; rantai tak tereduksi disebut aperiodik jika kelas tunggalnya memiliki $d=1$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari satu keadaan $i$ dengan $P_{ii}&gt;0$; bila ada, langsung simpulkan kelasnya aperiodik.</li>
    <li>Jika tidak ada gelung diri, cari dua lintasan kembali dari suatu keadaan yang panjangnya koprima (misalnya $2$ dan $3$).</li>
    <li>Simpulkan $d=1$ karena $\gcd(2,3)=1$ dan sifat kelas menjamin seluruh keadaan memiliki periode $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai 3 keadaan tanpa gelung diri yang memuat siklus $1\to 2\to 1$ (panjang $2$) dan $1\to 2\to 3\to 1$ (panjang $3$) bersifat aperiodik karena $\gcd(2,3)=1$.</li>
    <li>Latihan: apakah rantai penyerap dengan satu keadaan penyerap $a$ ($P_{aa}=1$) bersifat aperiodik pada kelas $\{a\}$? (jawaban: ya, karena $P_{aa}^{(1)}=1&gt;0$ sehingga $1\in I(a)$ dan $d(a)=1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas laju pencampuran rantai aperiodik yang disinggung singkat pada konteks lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama teorema konvergensi menuju sebaran stasioner di Bab 15 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap rantai aperiodik wajib memiliki gelung diri pada semua keadaan.</li>
    <li>Mengira rantai tanpa gelung diri pasti periodik.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Kelas siklik dan dekomposisi periodik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mempartisi kelas tak tereduksi berperiode $d\ge 2$ ke dalam $d$ subkelas siklik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi subkelas $C_r=\{j\in C: P_{i_0 j}^{(n)}&gt;0\text{ untuk } n\equiv r\pmod{d}\}$.</li>
    <li>Transisi satu langkah wajib berpindah siklik $C_0\to C_1\to\dots\to C_{d-1}\to C_0$.</li>
    <li>Rantai $d$-langkah $P^d$ terdekomposisi menjadi $d$ rantai tak tereduksi aperiodik pada tiap $C_r$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kelas komunikasi berperiode $d\ge 2$ dapat dipartisi secara tunggal (hingga pergeseran siklik) menjadi $d$ <strong>subkelas siklik</strong> $C_0,C_1,\dots,C_{d-1}$ sedemikian sehingga $P_{ij}&gt;0$ hanya jika $i\in C_r$ dan $j\in C_{(r+1)\bmod d}$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih keadaan acuan $i_0$ dan masukkan ke $C_0$.</li>
    <li>Tentukan $C_r$ sebagai himpunan keadaan yang dijangkau dari $i_0$ dalam jumlah langkah kongruen $r$ modulo $d$.</li>
    <li>Periksa bahwa setiap panah keluar dari $C_r$ selalu mendarat tepat di $C_{(r+1)\bmod d}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai 4 keadaan $1\leftrightarrow 2\leftrightarrow 3\leftrightarrow 4$ (lintasan tanpa gelung) memiliki $d=2$ dengan subkelas $C_0=\{1,3\}$ dan $C_1=\{2,4\}$.</li>
    <li>Latihan: pada rantai berperiode $d=3$ dengan $C_0,C_1,C_2$, berapakah $P_{ij}^{(5)}$ jika $i\in C_0$ dan $j\in C_1$? (jawaban: $0$, karena $5\equiv 2\pmod{3}$ sehingga dari $C_0$ setelah $5$ langkah hanya dapat berada di $C_2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumuman periodisitas pada ruang keadaan kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa limit biasa $P^n$ gagal ada pada rantai periodik di Bab 15 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencampurkan keadaan dari dua subkelas berbeda ke dalam satu blok matriks $P^d$.</li>
    <li>Lupa mereduksi eksponen modulo $d$ saat mengecek posisi setelah $n$ langkah.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Lema Frobenius tentang waktu kembali dan matriks positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan lema kombinatorik bilangan bulat untuk menyimpulkan bahwa rantai tak tereduksi aperiodik memiliki $P^n&gt;0$ untuk semua $n$ cukup besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan $I(i)$ tertutup terhadap penjumlahan (semigrup aditif bilangan asli).</li>
    <li>Jika $\gcd(I(i))=1$, terdapat $N_0$ sehingga semua $n\ge N_0$ termasuk dalam $I(i)$.</li>
    <li>Implikasi pada matriks reguler: terdapat $M$ sehingga $P_{ij}^{(n)}&gt;0$ untuk semua $i,j$ dan $n\ge M$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rantai tak tereduksi aperiodik berkeadaan terhingga, matriks $P$ bersifat <strong>reguler</strong> (<em>primitive</em>), yaitu terdapat $M\ge 1$ sedemikian sehingga $P_{ij}^{(n)}&gt;0$ untuk seluruh pasangan $(i,j)$ dan semua $n\ge M$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gunakan penutupan aditif $I(i)$ dan fakta $\gcd(I(i))=1$ untuk menjamin keberadaan $N(i)$ dengan $P_{ii}^{(n)}&gt;0$ bagi semua $n\ge N(i)$.</li>
    <li>Untuk tiap pasangan $(i,j)$, pilih $m_{ij}$ dengan $P_{ij}^{(m_{ij})}&gt;0$; maka untuk $n\ge N(i)+m_{ij}$ berlaku $P_{ij}^{(n)}\ge P_{ii}^{(n-m_{ij})}P_{ij}^{(m_{ij})}&gt;0$.</li>
    <li>Ambil $M=\max_{i,j}(N(i)+m_{ij})$ karena ruang keadaan terhingga.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: himpunan semigrup yang dibangkitkan oleh $\{2,3\}$ adalah $\{2,3,4,5,6,\dots\}$, sehingga $N_0=2$ dan semua bilangan bulat $n\ge 2$ dapat dibentuk.</li>
    <li>Latihan: pada rantai dengan siklus $1\to 2\to 1$ dan $1\to 2\to 3\to 1$ ($S=\{1,2,3\}$), apakah $P^2$ sudah seluruhnya positif? (jawaban: tidak, karena satu-satunya lintasan berpanjang $2$ dari keadaan $3$ adalah $3\to 1\to 2$, sehingga $P_{31}^{(2)}=0$ dan $P_{33}^{(2)}=0$; seluruh entri $P^n$ baru menjadi positif pada pangkat $n$ yang lebih besar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas atas kuantitatif indeks primitivitas Wielandt secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi teorema konvergensi eksponensial pada Bab 15 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira aperiodik saja cukup tanpa tak tereduksi agar $P^n&gt;0$ untuk $n$ besar.</li>
    <li>Mengabaikan syarat ruang keadaan terhingga saat mengambil maksimum $M=\max_{i,j}(N(i)+m_{ij})$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bentuk Kanonik Rantai Penyerap dan Matriks Fundamental</h2></summary>

<p><strong>Catatan:</strong> Mengonstruksi bentuk kanonik matriks blok untuk rantai penyerap, membuktikan peluruhan Q^n -> 0, serta menurunkan dan menafsirkan matriks fundamental N = (I - Q)^(-1).</p>

  <details>
  <summary><h3>A. Pengertian rantai Markov penyerap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi keadaan penyerap dan memastikan apakah sebuah rantai Markov termasuk rantai penyerap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keadaan penyerap (<em>absorbing state</em>): $P_{aa}=1$ dan $P_{aj}=0$ untuk $j\neq a$.</li>
    <li>Dua syarat rantai Markov penyerap: memiliki minimal satu keadaan penyerap dan dari setiap keadaan transien terdapat lintasan ke minimal satu keadaan penyerap.</li>
    <li>Perbedaan rantai penyerap dengan rantai yang memiliki kelas rekuren tertutup berukuran $\ge 2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu rantai Markov disebut <strong>rantai penyerap</strong> (<em>absorbing Markov chain</em>) apabila sekurang-kurangnya terdapat satu keadaan penyerap dan dari setiap keadaan lain dimungkinkan menjangkau suatu keadaan penyerap dalam berhingga langkah (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi seluruh himpunan keadaan penyerap $A=\{i\in S: P_{ii}=1\}$.</li>
    <li>Pastikan $A\neq\emptyset$.</li>
    <li>Untuk setiap $i\in S\setminus A$, telusuri lintasan berpeluang positif dari $i$ menuju suatu anggota $A$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: permainan pelemparan koin hingga modal mencapai $0$ atau $N$ merupakan rantai penyerap dengan $A=\{0,N\}$.</li>
    <li>Latihan: diberikan $S=\{1,2,3\}$ dengan $P_{11}=1$, $P_{23}=1$, dan $P_{32}=1$, apakah ini rantai penyerap? (jawaban: bukan, karena dari keadaan $2$ dan $3$ tidak ada lintasan menuju keadaan penyerap $1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan random walk penyerap dengan drift yang dibahas di Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka konstruksi bentuk kanonik matriks blok di Subbab 8B (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap keberadaan satu keadaan penyerap otomatis menjadikan seluruh rantai bersifat penyerap.</li>
    <li>Menyamakan keadaan transien yang belum pernah keluar dalam simulasi pendek dengan keadaan penyerap.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Penyusunan bentuk kanonik matriks transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan ulang keadaan menjadi blok transien dan blok penyerap untuk memperoleh bentuk blok kanonik $P$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurutan baris dan kolom: semua keadaan transien $T$ (ukuran $t$) diikuti semua keadaan penyerap $A$ (ukuran $r$).</li>
    <li>Bentuk blok $P=\begin{pmatrix}Q &amp; R\\ 0 &amp; I_r\end{pmatrix}$.</li>
    <li>Dimensi dan arti fisis submatriks $Q$ ($t\times t$), $R$ ($t\times r$), nol ($r\times t$), dan identitas $I_r$ ($r\times r$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam <strong>bentuk kanonik</strong>, matriks transisi rantai penyerap dengan $t$ keadaan transien dan $r$ keadaan penyerap ditulis sebagai $P=\begin{pmatrix}Q &amp; R\\ 0 &amp; I_r\end{pmatrix}$, di mana $Q$ mengatur transisi transien-ke-transien dan $R$ mengatur transisi transien-ke-penyerap (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Kelompokkan indeks ke dalam urutan $(T,A)$ tanpa mengubah nilai peluang transisi.</li>
    <li>Salin entri antar-keadaan transien ke blok kiri atas $Q$ dan entri dari $T$ ke $A$ ke blok kanan atas $R$.</li>
    <li>Pastikan jumlah setiap baris pada $[Q\;\;R]$ tepat sama dengan $1$ dan blok bawah adalah $[0\;\;I_r]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $A=\{1\}$ dan $T=\{2,3\}$, urutkan ulang indeks menjadi $(2,3,1)$ sehingga baris terakhir menjadi $(0,0,1)$.</li>
    <li>Latihan: sebuah rantai penyerap memiliki $7$ keadaan dengan $2$ keadaan penyerap; berapakah ukuran submatriks $Q$ dan $R$? (jawaban: $Q$ berukuran $5\times 5$ dan $R$ berukuran $5\times 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk kanonik untuk kelas rekuren non-singleton (telah dibahas di Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Bentuk kanonik memungkinkan pemangkatan blok $P^n$ yang menghasilkan matriks fundamental di Subbab 8D (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menukar baris tanpa ikut menukar kolom yang bersesuaian sehingga mengacaukan indeks.</li>
    <li>Menempatkan matriks $I_r$ di blok kiri atas alih-alih kanan bawah tanpa menyesuaikan rumus lanjutan.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Perpangkatan blok $P^n$ dan peluruhan $Q^n \to 0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bentuk blok $P^n$ serta membuktikan bahwa peluang tetap berada di himpunan transien meluruh menuju nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus induksi $P^n=\begin{pmatrix}Q^n &amp; (I+Q+\dots+Q^{n-1})R\\ 0 &amp; I_r\end{pmatrix}$.</li>
    <li>Interpretasi $(Q^n)_{ij}$ sebagai peluang berada di $j\in T$ setelah $n$ langkah dari $i\in T$.</li>
    <li>Bukti bahwa $Q^n\to 0$ saat $n\to\infty$ secara geometris pada rantai penyerap terhingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai penyerap terhingga, berlaku $\lim_{n\to\infty} Q^n = 0$, sehingga peluang penyerapan akhirnya dari setiap keadaan transien tepat sama dengan $1$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk setiap $i\in T$, ada $m_i\ge 1$ dengan peluang mencapai $A$ dalam $m_i$ langkah bernilai $p_i&gt;0$.</li>
    <li>Ambil $m=\max_{i\in T} m_i$ dan $p=\min_{i\in T} p_i&gt;0$; maka jumlah baris $Q^m$ paling besar $1-p&lt;1$.</li>
    <li>Induksi memberikan jumlah setiap baris $Q^{km}$ paling besar $(1-p)^k\to 0$ saat $k\to\infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila setiap keadaan transien mempunyai peluang minimal $0{,}2$ untuk terserap dalam $1$ langkah, jumlah baris $Q^n$ tidak melebihi $0{,}8^n\to 0$.</li>
    <li>Latihan: untuk $Q=(0{,}5)$ (satu keadaan transien), hitung jumlah deret $\sum_{n=0}^{\infty} Q^n$! (jawaban: $\frac{1}{1-0{,}5}=2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi laju peluruhan spektral melalui jari-jari spektral Perron-Frobenius secara teoretis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kekonvergenan deret Neumann untuk matriks fundamental di Subbab 8D (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $Q^n$ langsung nol pada suatu $n$ berhingga (kecuali bila graf $T$ asiklik).</li>
    <li>Menghitung blok kanan atas $P^n$ sebagai $R^n$ alih-alih $(\sum_{k=0}^{n-1}Q^k)R$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Matriks fundamental $N=(I-Q)^{-1}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghitung matriks fundamental $N=(I-Q)^{-1}$ beserta pembuktian keterbalikannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa $I-Q$ nonsingular (memiliki invers) karena $Q^n\to 0$.</li>
    <li>Identitas deret Neumann $N = I + Q + Q^2 + \dots = (I-Q)^{-1}$.</li>
    <li>Metode praktis menghitung $(I-Q)^{-1}$ dengan eliminasi Gauss-Jordan atau rumus $2\times 2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Matriks fundamental</strong> rantai Markov penyerap adalah $N=(I-Q)^{-1}=\sum_{n=0}^{\infty} Q^n$, dengan setiap entri $N_{ij}\ge 0$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk matriks $I-Q$ dari blok transien $Q$.</li>
    <li>Periksa determinan $\det(I-Q)\neq 0$ untuk memastikan tidak ada kesalahan penyusunan blok.</li>
    <li>Hitung $N=(I-Q)^{-1}$ dan verifikasi kembali dengan mengalikan $(I-Q)N=I$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $Q=\begin{pmatrix}0 &amp; 0{,}5\\ 0{,}5 &amp; 0\end{pmatrix}$, maka $I-Q=\begin{pmatrix}1 &amp; -0{,}5\\ -0{,}5 &amp; 1\end{pmatrix}$ dengan $\det=0{,}75$, sehingga $N=\frac{4}{3}\begin{pmatrix}1 &amp; 0{,}5\\ 0{,}5 &amp; 1\end{pmatrix}=\begin{pmatrix}4/3 &amp; 2/3\\ 2/3 &amp; 4/3\end{pmatrix}$.</li>
    <li>Latihan: untuk $Q=\begin{pmatrix}0{,}5 &amp; 0{,}2\\ 0 &amp; 0{,}5\end{pmatrix}$, tentukan matriks fundamental $N$! (jawaban: $I-Q=\begin{pmatrix}0{,}5 &amp; -0{,}2\\ 0 &amp; 0{,}5\end{pmatrix}$ sehingga $N=\begin{pmatrix}2 &amp; 0{,}8\\ 0 &amp; 2\end{pmatrix}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumuman matriks fundamental untuk rantai ergodik (matriks Kemeny-Snell $Z=(I-P+W)^{-1}$).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung utama bagi ekspektasi kunjungan (8E), waktu penyerapan (9B), dan peluang penyerapan (9A) (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $(Q-I)^{-1}$ sehingga seluruh entri menjadi negatif (padahal $N_{ij}\ge 0$).</li>
    <li>Lupa memasukkan suku $I$ ($n=0$) dalam interpretasi deret $N=\sum_{n=0}^{\infty} Q^n$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Interpretasi probabilistik entri $N_{ij}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan setiap entri $N_{ij}$ sebagai rata-rata banyaknya kunjungan ke keadaan transien $j$ dari keadaan awal $i$ sebelum terserap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi peubah acak indikator $N_j=\sum_{n=0}^{\infty}\mathbf{1}\{X_n=j\}$.</li>
    <li>Pertukaran ekspektasi dan deret tak hingga (teorema konvergensi monoton): $\mathbb{E}_i[N_j]=\sum_{n=0}^{\infty} P_{ij}^{(n)}=(N)_{ij}$.</li>
    <li>Sifat diagonal $N_{ii}\ge 1$ karena keadaan awal $i$ sudah terhitung satu kunjungan pada waktu $n=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $i,j\in T$, entri $N_{ij}$ sama dengan <strong>ekspektasi banyaknya kunjungan</strong> ke keadaan transien $j$ (termasuk waktu awal $n=0$ bila $i=j$) sebelum rantai terserap, jika dimulai dari keadaan $i$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $N_j=\sum_{n=0}^{\infty}\mathbf{1}\{X_n=j\}$.</li>
    <li>Ambil nilai harapan bersyarat pada $X_0=i$ sehingga diperoleh $\sum_{n=0}^{\infty} Q_{ij}^{(n)}$.</li>
    <li>Identifikasi jumlah tersebut dengan entri $(i,j)$ dari $N=(I-Q)^{-1}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada contoh Subbab 8D dengan $N_{11}=4/3$ dan $N_{12}=2/3$, jika rantai mulai di keadaan $1$, rata-rata ia mengunjungi keadaan $1$ sebanyak $4/3$ kali dan keadaan $2$ sebanyak $2/3$ kali sebelum terserap.</li>
    <li>Latihan: berapakah rata-rata total kunjungan ke seluruh keadaan transien jika mulai dari keadaan $1$ pada contoh tersebut? (jawaban: $4/3+2/3=2$ langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variansi banyaknya kunjungan ke keadaan transien $j$ secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung entri matriks $N$ dengan waktu penyerapan $\mathbf{t}=N\mathbf{1}$ di Bab 9 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $N_{ii}$ tidak menghitung waktu awal $n=0$, sehingga mengurangi hasil sebesar $1$ secara keliru.</li>
    <li>Menjumlahkan kolom $N$ alih-alih baris $N$ ketika menghitung total kunjungan dari keadaan awal $i$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Verifikasi numerik dan studi kasus kanonik kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu alur lengkap mulai dari matriks $P$, bentuk kanonik, hingga matriks $N$ dan pengecekan konsistensi identitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi kelas transien dan penyerap dari graf berarah.</li>
    <li>Perhitungan eksak menggunakan pecahan rasional agar bebas galat pembulatan.</li>
    <li>Uji kewajaran hasil: $(I-Q)N=I$, semua $N_{ij}\ge 0$, dan $N_{ii}\ge 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi konsistensi rantai penyerap dilakukan melalui dua identitas pokok: $(I-Q)N=I$ dan $N\mathbf{r}=\mathbf{1}$ untuk jumlah baris peluang penyerapan (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Susun ulang $P$ menjadi blok $(Q,R)$ dan pastikan setiap baris berjumlah tepat $1$.</li>
    <li>Hitung $N=(I-Q)^{-1}$ dalam bentuk pecahan tepat.</li>
    <li>Periksa bahwa $(I-Q)N=I$ dan jumlah setiap baris matriks $NR$ sama dengan $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk rantai $S=\{A,1,2,B\}$ dengan $A,B$ penyerap, $P_{1A}=0{,}5$, $P_{12}=0{,}5$, $P_{21}=0{,}5$, $P_{2B}=0{,}5$, diperoleh $Q=\begin{pmatrix}0&amp;1/2\\1/2&amp;0\end{pmatrix}$, $R=\begin{pmatrix}1/2&amp;0\\0&amp;1/2\end{pmatrix}$, $N=\begin{pmatrix}4/3&amp;2/3\\2/3&amp;4/3\end{pmatrix}$, dan $NR=\begin{pmatrix}2/3&amp;1/3\\1/3&amp;2/3\end{pmatrix}$ yang tiap barisnya berjumlah $1$.</li>
    <li>Latihan: pada contoh tersebut, periksa hasil perkalian $(I-Q)N$ pada entri $(1,2)$! (jawaban: $1\cdot(2/3)+(-1/2)\cdot(4/3)=2/3-2/3=0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemecahan sistem linear berskala besar dengan metode iteratif komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi perhitungan matriks $B=NR$ dan vektor waktu penyerapan $\mathbf{t}=N\mathbf{1}$ pada Bab 9 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membulatkan entri pecahan terlalu awal sehingga gagal lolos uji jumlah baris sama dengan $1$.</li>
    <li>Melewatkan pengecekan tanda entri diagonal $N_{ii}\ge 1$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 9: Probabilitas dan Waktu Penyerapan Diharapkan</h2></summary>

<p><strong>Catatan:</strong> Menurunkan matriks probabilitas penyerapan B = NR, ekspektasi waktu penyerapan t = N1, variansi waktu penyerapan, serta perluasan ke kelas rekuren tertutup dan studi kasus.</p>

  <details>
  <summary><h3>A. Matriks probabilitas penyerapan $B=NR$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang berakhir di setiap keadaan penyerap dari setiap keadaan transien menggunakan rumus $B=NR$ dan analisis langkah pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $B=\sum_{n=0}^{\infty} Q^n R = NR$ dari limit blok kanan atas $P^n$.</li>
    <li>Persamaan linear ekuivalen $(I-Q)B=R$ (analisis langkah pertama).</li>
    <li>Sifat stokastik baris: $\sum_{a\in A} B_{ia}=1$ untuk setiap keadaan transien $i\in T$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Matriks probabilitas penyerapan</strong> $B=NR$ (berukuran $t\times r$) memuat entri $B_{ia}$ berupa peluang bahwa rantai yang dimulai di $i\in T$ pada akhirnya terserap oleh keadaan penyerap $a\in A$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis bentuk kanonik $P$ dan ekstrak blok $Q$ dan $R$.</li>
    <li>Gunakan $B=NR$ bila $N$ sudah tersedia, atau selesaikan $(I-Q)B=R$ secara langsung.</li>
    <li>Periksa bahwa setiap baris $B$ berjumlah tepat $1$ dan semua entri berada di $[0,1]$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada contoh Subbab 8F, $B=NR=\begin{pmatrix}2/3 &amp; 1/3\\ 1/3 &amp; 2/3\end{pmatrix}$, sehingga dari keadaan $1$ peluang terserap di $A$ adalah $2/3$ dan di $B$ adalah $1/3$.</li>
    <li>Latihan: pada rantai dengan $Q=(0{,}6)$ dan $R=(0{,}2\;\;0{,}2)$, hitung vektor peluang penyerapan $B$! (jawaban: $N=1/0{,}4=2{,}5$, sehingga $B=(0{,}5\;\;0{,}5)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas probabilitas penyerapan untuk ruang keadaan tak terhingga (dirinci sebagian di Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi karakterisasi matriks fundamental Bab 8 dengan hasil akhir penyerapan (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan $RN$ alih-alih $NR$ (bahkan dimensinya biasanya tidak cocok).</li>
    <li>Lupa bahwa keadaan penyerap $a\in A$ memiliki $B_{aa}=1$ dan $B_{ab}=0$ untuk $b\neq a$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Waktu penyerapan yang diharapkan $\mathbf{t}=N\mathbf{1}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata jumlah langkah hingga rantai terserap dari setiap keadaan transien menggunakan vektor $\mathbf{t}=N\mathbf{1}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi waktu penyerapan $T_A=\min\{n\ge 0: X_n\in A\}$.</li>
    <li>Hubungan $T_A=\sum_{j\in T} N_j$, yaitu total kunjungan ke seluruh keadaan transien.</li>
    <li>Rumus vektor $\mathbf{t}=N\mathbf{1}$ dan sistem linear ekuivalen $(I-Q)\mathbf{t}=\mathbf{1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor <strong>waktu penyerapan yang diharapkan</strong> $\mathbf{t}=(t_i)_{i\in T}$ dengan $t_i=\mathbb{E}_i[T_A]$ memenuhi $\mathbf{t}=N\mathbf{1}$, atau secara ekuivalen $(I-Q)\mathbf{t}=\mathbf{1}$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Jika $N$ sudah diketahui, jumlahkan seluruh entri pada baris ke-$i$ untuk memperoleh $t_i$.</li>
    <li>Alternatifnya, susun sistem $t_i=1+\sum_{j\in T} Q_{ij}t_j$ untuk tiap $i\in T$ dan selesaikan.</li>
    <li>Periksa kewajaran: $t_i\ge 1$ untuk semua keadaan transien $i\in T$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada contoh Subbab 8F dengan $N=\begin{pmatrix}4/3 &amp; 2/3\\ 2/3 &amp; 4/3\end{pmatrix}$, jumlah tiap baris adalah $t_1=2$ dan $t_2=2$.</li>
    <li>Latihan: pada rantai dengan satu keadaan transien dan $Q=(0{,}75)$, berapakah rata-rata waktu penyerapan? (jawaban: $t_1=\frac{1}{1-0{,}75}=4$ langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi lengkap (pmf) dari waktu penyerapan $T_A$ secara mendalam (sebaran tipe fase).</p>

  <h4>Keterkaitan</h4>
  <p>Mengeneralisasi waktu penyerapan menjadi waktu henti umum untuk himpunan target sembarang di Bab 10 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menjumlahkan kolom matriks $N$ alih-alih barisnya.</li>
    <li>Lupa menambahkan suku $1$ pada persamaan langkah pertama $t_i=1+\sum_{j\in T} Q_{ij}t_j$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Variansi waktu penyerapan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen kedua dan variansi waktu penyerapan menggunakan matriks fundamental $N$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan persamaan langkah pertama untuk $u_i=\mathbb{E}_i[T_A^2]$.</li>
    <li>Rumus matriks ringkas $\mathrm{Var}(\mathbf{t})=(2N-I)\mathbf{t}-\mathbf{t}_{\mathrm{sq}}$.</li>
    <li>Evaluasi seberapa jauh sebaran waktu penyerapan menyimpang dari rata-ratanya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor variansi waktu penyerapan $\mathbf{v}=(\mathrm{Var}_i(T_A))_{i\in T}$ pada rantai penyerap terhingga diberikan oleh rumus $\mathbf{v}=(2N-I)\mathbf{t}-\mathbf{t}_{\mathrm{sq}}$, dengan $(\mathbf{t}_{\mathrm{sq}})_i=t_i^2$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung $N$ dan $\mathbf{t}=N\mathbf{1}$.</li>
    <li>Bentuk matriks $(2N-I)$ lalu kalikan dengan vektor $\mathbf{t}$.</li>
    <li>Kurangkan kuadrat komponen demi komponen $t_i^2$ dari setiap entri hasil perkalian.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk satu keadaan transien dengan $Q=(p)$ ($p=0{,}5$), $N=(2)$ dan $\mathbf{t}=(2)$; maka $\mathrm{Var}(T_A)=(2\cdot 2-1)\cdot 2-2^2=6-4=2$, tepat sesuai variansi sebaran geometrik $\frac{p}{(1-p)^2}=\frac{0{,}5}{0{,}25}=2$.</li>
    <li>Latihan: untuk $Q=(0{,}5)$ dengan $1$ keadaan transien, berapakah simpangan baku waktu penyerapannya? (jawaban: $\sqrt{2}\approx 1{,}414$ langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pembangkit momen penuh untuk $T_A$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ukuran pemusatan Bab 9B dengan ukuran penyebaran pada rantai penyerap (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengkuadratkan vektor $\mathbf{t}$ sebagai perkalian dalam $\mathbf{t}^T\mathbf{t}$, padahal yang dimaksud adalah kuadrat per komponen.</li>
    <li>Melupakan suku $-I$ sehingga menghasilkan variansi lebih besar daripada nilai sebenarnya.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Penyerapan menuju kelas rekuren tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kelas rekuren tertutup berukuran $\ge 2$ menjadi satu keadaan penyerap tunggal untuk menghitung peluang penyerapan ke kelas tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan (<em>lumping</em>) setiap kelas rekuren $R_k$ menjadi satu simpul penyerap $a_k$.</li>
    <li>Peluang transisi dari $i\in T$ ke $a_k$ adalah $\sum_{j\in R_k} P_{ij}$.</li>
    <li>Ketepatan waktu penyerapan $\mathbb{E}_i[T_{R}]$ tidak berubah oleh proses penggabungan tersebut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghitung peluang memasuki suatu <strong>kelas rekuren tertutup</strong> $R_k$ dan rata-rata waktu mencapai gabungan seluruh kelas rekuren, setiap kelas $R_k$ dapat diciutkan menjadi satu keadaan penyerap tunggal $a_k$ dengan $R_{i,a_k}=\sum_{j\in R_k} P_{ij}$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan dekomposisi $S=T\cup R_1\cup\dots\cup R_m$.</li>
    <li>Ganti setiap $R_k$ dengan satu keadaan penyerap $a_k$ dan jumlahkan peluang masuk dari tiap $i\in T$.</li>
    <li>Terapkan $B=NR$ dan $\mathbf{t}=N\mathbf{1}$ pada rantai tereduksi tersebut.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $R_1=\{3,4\}$ bersifat tertutup dan $P_{13}=0{,}2$, $P_{14}=0{,}3$, maka dalam rantai penyerap tereduksi $R_{1,a_1}=0{,}5$.</li>
    <li>Latihan: apakah peluang berakhir di $R_1$ berubah jika struktur internal transisi di dalam $R_1$ diubah tetapi tetap tertutup? (jawaban: tidak, karena begitu masuk ke $R_1$, rantai tidak pernah keluar lagi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggabungan umum (<em>lumpability</em> Kemeny-Snell) di luar kelas rekuren tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani dekomposisi umum Bab 6 dengan alat hitung rantai penyerap Bab 8–9 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyatukan dua kelas rekuren berbeda ke dalam satu simpul ketika pertanyaannya menanyakan peluang masuk ke masing-masing kelas.</li>
    <li>Lupa bahwa penggabungan ini tidak mempertahankan distribusi stasioner internal di dalam $R_k$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Studi kasus terapan: rantai penyerap pada antrean dan keandalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan soal cerita nyata menjadi model rantai penyerap, menyusun $Q$ dan $R$, lalu menafsirkan $B$ dan $\mathbf{t}$ dalam konteks masalah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan sistem komponen dengan dua keadaan gagal (<em>korsleting</em> vs. <em>aus</em>).</li>
    <li>Pemodelan masa hidup hingga gagal total (MTTF: <em>mean time to failure</em>).</li>
    <li>Penerjemahan hasil pecahan $B$ dan $\mathbf{t}$ kembali ke bahasa keputusan praktis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada aplikasi keandalan sistem, <strong>rata-rata waktu hingga kegagalan</strong> (MTTF) bertepatan dengan komponen vektor $\mathbf{t}=N\mathbf{1}$ untuk keadaan operasional awal (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Definisikan keadaan operasional sebagai $T$ dan ragam kegagalan permanen sebagai $A$.</li>
    <li>Susun matriks transisi berdasarkan laju kerusakan atau peluang perbaikan per siklus.</li>
    <li>Hitung $N$, $B=NR$, dan $\mathbf{t}=N\mathbf{1}$, lalu jawab pertanyaan probabilitas jenis kegagalan dan usia rata-rata.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: komponen mulai di keadaan Baik ($1$), bisa turun ke Menurun ($2$) dengan peluang $0{,}4$, atau langsung Gagal ($G$) dengan peluang $0{,}1$; dari Menurun, bisa kembali Baik ($0{,}2$) atau Gagal ($0{,}3$).</li>
    <li>Latihan: pada contoh tersebut, susunlah matriks $Q$ untuk urutan $(1,2)$! (jawaban: $Q=\begin{pmatrix}0{,}5 &amp; 0{,}4\\ 0{,}2 &amp; 0{,}5\end{pmatrix}$ karena $P_{11}=1-0{,}4-0{,}1=0{,}5$ dan $P_{22}=1-0{,}2-0{,}3=0{,}5$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan keandalan waktu kontinu berbasis laju kegagalan eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan praktis matriks fundamental sebelum beralih ke waktu henti umum Bab 10 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan peluang perbaikan kembali dari keadaan Menurun ke Baik sehingga salah mengisi $Q_{21}$.</li>
    <li>Lupa mengecek bahwa jumlah setiap baris pada matriks lengkap $[Q\;\;R]$ tepat $1$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 10: Waktu Henti dan Analisis Langkah Pertama Umum</h2></summary>

<p><strong>Catatan:</strong> Mengeneralisasi peluang dan waktu penyerapan ke himpunan target sembarang melalui analisis langkah pertama, solusi non-negatif minimal, waktu kembali pertama, dan pola koin.</p>

  <details>
  <summary><h3>A. Definisi waktu henti terhadap himpunan target $A$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan waktu pencapaian $H^A$ dan peluang mengenai $h_i^A$ untuk sembarang himpunan keadaan target $A\subseteq S$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi waktu pencapaian $H^A=\inf\{n\ge 0: X_n\in A\}$ (berbeda dengan $T_A^+=\inf\{n\ge 1: X_n\in A\}$).</li>
    <li>Definisi peluang mengenai (<em>hitting probability</em>) $h_i^A=P_i(H^A&lt;\infty)$.</li>
    <li>Nilai batas otomatis: $h_i^A=1$ untuk setiap $i\in A$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan $A\subseteq S$, <strong>waktu pencapaian</strong> (<em>hitting time</em>) didefinisikan sebagai $H^A=\inf\{n\ge 0: X_n\in A\}$ dengan $\inf\emptyset=\infty$, dan <strong>peluang mengenai</strong> $h_i^A=P_i(H^A&lt;\infty)$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa apakah keadaan awal $i$ sudah berada di $A$; jika ya, maka $H^A=0$ dan $h_i^A=1$.</li>
    <li>Jika $i\notin A$, kondisikan pada langkah pertama $X_1=j$ untuk menulis $h_i^A=\sum_{j\in S} P_{ij}h_j^A$.</li>
    <li>Selesaikan sistem persamaan tersebut dengan syarat batas $h_i^A=1$ untuk $i\in A$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai 3 keadaan $1\leftrightarrow 2\leftrightarrow 3$ dengan target $A=\{3\}$, syarat batasnya adalah $h_3^A=1$.</li>
    <li>Latihan: jika $i\in A$, berapakah perbedaan nilai $H^A$ dan $T_A^+$? (jawaban: $H^A=0$ secara pasti, sedangkan $T_A^+\ge 1$ mengukur waktu kembali pertama).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori martingala maupun teorema penghentian opsional Doob secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan metode analisis langkah pertama dari Bab 9 ke himpunan target umum (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan $H^A$ (mulai $n=0$) dengan $T_A^+$ (mulai $n=1$) sehingga salah menetapkan syarat batas di $i\in A$.</li>
    <li>Mengira $h_i^A=0$ bila $i$ tidak bertetangga langsung dengan $A$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Teorema solusi non-negatif minimal untuk $h_i^A$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teorema bahwa vektor peluang mengenai merupakan solusi non-negatif terkecil dari sistem persamaan harmonik dengan batas $1$ di $A$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem harmonik: $h_i^A=1$ untuk $i\in A$, dan $h_i^A=\sum_j P_{ij}h_j^A$ untuk $i\notin A$.</li>
    <li>Alasan solusi bisa tak tunggal pada rantai tak terhingga atau rantai dengan kelas tertutup di luar $A$.</li>
    <li>Cara memilih solusi minimal non-negatif ketika parameter bebas muncul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor peluang mengenai $h^A=(h_i^A)_{i\in S}$ merupakan <strong>solusi non-negatif minimal</strong> dari sistem $x_i=1$ ($i\in A$) dan $x_i=\sum_{j\in S} P_{ij}x_j$ ($i\notin A$) (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis seluruh persamaan linear untuk $i\notin A$ dan tetapkan $x_i=1$ untuk $i\in A$.</li>
    <li>Selesaikan sistem untuk memperoleh keluarga solusi non-negatif $x\ge 0$.</li>
    <li>Pilih anggota keluarga yang nilainya terkecil di setiap komponen (misalnya menetapkan $x_i=0$ pada keadaan yang tidak dapat menjangkau $A$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai dengan keadaan terisolasi $3$ ($P_{33}=1$) dan target $A=\{1\}$, persamaan $x_3=x_3$ dipenuhi oleh semua $c\ge 0$; solusi non-negatif minimal memilih $x_3=0$.</li>
    <li>Latihan: mengapa solusi konstan $x_i\equiv 1$ selalu memenuhi sistem harmonik? (jawaban: karena $\sum_j P_{ij}\cdot 1=1$ untuk setiap baris matriks stokastik, meskipun belum tentu solusi minimal).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas Martin untuk ruang keadaan tak terhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi landasan teoretis mengapa penyelesaian $h_i^A$ pada rantai transien tak terhingga harus selalu diuji minimalitasnya (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menerima solusi $x_i\equiv 1$ ketika ada keadaan yang terperangkap di luar $A$.</li>
    <li>Mengizinkan solusi bernilai negatif saat meminimalkan parameter bebas.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Ekspektasi waktu pencapaian $k_i^A$ via analisis langkah pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menyelesaikan sistem persamaan linear untuk ekspektasi waktu pencapaian $k_i^A=\mathbb{E}_i[H^A]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem persamaan: $k_i^A=0$ ($i\in A$) dan $k_i^A=1+\sum_{j\notin A} P_{ij}k_j^A$ ($i\notin A$).</li>
    <li>Kondisi $k_i^A=\infty$ apabila peluang tidak pernah mencapai $A$ positif ($h_i^A&lt;1$).</li>
    <li>Prinsip solusi non-negatif minimal untuk $k^A$ pada rantai tak terhingga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor <strong>ekspektasi waktu pencapaian</strong> $k^A=(k_i^A)_{i\in S}$ dengan $k_i^A=\mathbb{E}_i[H^A]$ adalah solusi non-negatif minimal dari $k_i^A=0$ untuk $i\in A$ dan $k_i^A=1+\sum_{j\notin A} P_{ij}k_j^A$ untuk $i\notin A$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan terlebih dahulu $h_i^A=1$ pada keadaan yang dihitung agar $k_i^A$ berhingga.</li>
    <li>Susun persamaan langkah pertama $k_i=1+\sum_j P_{ij}k_j$ dengan menyisipkan $k_a=0$ untuk $a\in A$.</li>
    <li>Selesaikan sistem linear dan pastikan seluruh $k_i\ge 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai $1\leftrightarrow 2\leftrightarrow 3$ dengan $P_{12}=1$, $P_{21}=P_{23}=0{,}5$, dan target $A=\{3\}$, diperoleh $k_3=0$, $k_1=1+k_2$, dan $k_2=1+0{,}5k_1+0{,}5\cdot 0$, sehingga $k_2=3$ dan $k_1=4$.</li>
    <li>Latihan: pada contoh tersebut, berapa rata-rata langkah mencapai keadaan $3$ bila mulai dari keadaan $2$? (jawaban: $3$ langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas waktu pencapaian untuk proses lompatan waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan waktu kembali rata-rata $m_i=\mathbb{E}_i[T_i^+]$ pada Bab 13 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $k_i^A=1$ pada $i\in A$, padahal dengan konvensi $H^A$ nilainya adalah $0$.</li>
    <li>Menggunakan sistem linear ini untuk mencari angka berhingga tanpa menyadari $h_i^A&lt;1$ membuat jawaban sejatinya $\infty$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Perbedaan waktu pencapaian ($H_i$) dan waktu kembali pertama ($T_i^+$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu kembali rata-rata $m_i=\mathbb{E}_i[T_i^+]$ dengan mengondisikan langkah pertama terhadap $k_j^{\{i\}}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $X_0=i$, maka $T_i^+=1+H^{\{i\}}(X_1,X_2,\dots)$.</li>
    <li>Rumus penghubung: $m_i = 1 + \sum_{j\neq i} P_{ij}k_j^{\{i\}}$.</li>
    <li>Perbandingan dengan $k_i^{\{i\}}=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Waktu kembali rata-rata</strong> ke keadaan $i$ dinyatakan dalam ekspektasi waktu pencapaian oleh rumus $m_i=\mathbb{E}_i[T_i^+]=1+\sum_{j\neq i} P_{ij}k_j^{\{i\}}$, dengan konvensi $k_j^{\{i\}}=0$ bila $j=i$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tetapkan himpunan target $A=\{i\}$ sehingga $k_i^{\{i\}}=0$.</li>
    <li>Selesaikan sistem linear $k_j^{\{i\}}=1+\sum_{l\neq i} P_{jl}k_l^{\{i\}}$ untuk semua $j\neq i$.</li>
    <li>Substitusikan ke $m_i=1+\sum_{j\neq i} P_{ij}k_j^{\{i\}}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai dua keadaan $P_{12}=\alpha$ dan $P_{21}=\beta$, target $A=\{1\}$ memberi $k_2^{\{1\}}=1/\beta$, sehingga $m_1=1+\alpha(1/\beta)=1+\alpha/\beta=(\alpha+\beta)/\beta$.</li>
    <li>Latihan: pada contoh tersebut dengan $\alpha=0{,}4$ dan $\beta=0{,}6$, hitung $m_1$ dan periksa kebalikannya $1/m_1$! (jawaban: $m_1=1+0{,}4/0{,}6=5/3$, dan $1/m_1=0{,}6$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat waktu kembali pada rantai tak terhingga nol rekuren (dirinci di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung sistem Bab 10 dengan identitas fundamental $\pi_i=1/m_i$ di Bab 13 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menulis $m_i=0$ karena $k_i^{\{i\}}=0$.</li>
    <li>Lupa mengalikan $k_j^{\{i\}}$ dengan $P_{ij}$ saat menghitung langkah pertama keluar dari $i$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Contoh aplikasi: analisis langkah pertama pada pola koin dan permainan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan rantai Markov untuk kemunculan pola berurutan dan menghitung rata-rata jumlah lemparan menggunakan waktu henti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi keadaan sebagai awalan terpanjang pola target yang baru saja cocok.</li>
    <li>Penghindaran perhitungan deret tak hingga dengan analisis langkah pertama.</li>
    <li>Perbandingan intuitif mengapa pola HTH dan HHH memiliki waktu tunggu rata-rata berbeda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu tunggu rata-rata kemunculan pola biner tertentu dapat dihitung secara eksak sebagai <strong>waktu pencapaian</strong> pada rantai Markov berkeadaan awalan pola (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Definisikan keadaan awal $\emptyset$ serta seluruh awalan tepat dari pola target sebagai keadaan transien, dan pola lengkap sebagai target $A$.</li>
    <li>Tentukan transisi ketika hasil lemparan berikut berupa $H$ atau $T$ dengan mempertahankan awalan terpanjang yang masih cocok.</li>
    <li>Selesaikan sistem $k_s=1+0{,}5k_{sH}+0{,}5k_{sT}$ dengan syarat $k_A=0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk pola $HH$ pada koin adil, keadaan adalah $\emptyset, H, HH$ dengan $k_{HH}=0$, $k_H=1+0{,}5k_\emptyset+0{,}5(0)$, dan $k_\emptyset=1+0{,}5k_H+0{,}5k_\emptyset$, menghasilkan $k_\emptyset=6$.</li>
    <li>Latihan: dengan pola $HT$ pada koin adil ($\emptyset, H, HT$), hitung rata-rata waktu tunggu $k_\emptyset$! (jawaban: $k_H=1+0{,}5k_H+0\Rightarrow k_H=2$, dan $k_\emptyset=1+0{,}5(2)+0{,}5k_\emptyset\Rightarrow k_\emptyset=4$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumuman menggunakan teorema martingala Conway (metode permainan kasino).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok analisis transien Bab 8–10 sebelum memasuki analisis perilaku jangka panjang dan sebaran stasioner di Bab 11 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira semua pola berpanjang $2$ pada koin adil memiliki rata-rata waktu tunggu sama ($HH$ adalah $6$, sedangkan $HT$ adalah $4$).</li>
    <li>Salah kembali ke $\emptyset$ ketika seharusnya tetap berada di awalan $H$ pada lemparan $H$ kedua untuk pola $HT$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 11: Sebaran Stasioner dan Keseimbangan Global</h2></summary>

<p><strong>Catatan:</strong> Mendefinisikan sebaran stasioner, sifat invarian lintas waktu, persamaan keseimbangan global, metode aljabar linear, bobot nol pada transien, dan kombinasi konveks kelas tertutup.</p>

  <details>
  <summary><h3>A. Definisi sebaran stasioner dan ukuran invarian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ukuran invarian umum dengan sebaran stasioner serta memeriksa syarat normalisasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan invarian baris $\lambda=\lambda P$ (yaitu $\lambda_j=\sum_{i\in S}\lambda_i P_{ij}$ untuk semua $j\in S$).</li>
    <li>Syarat tambahan sebaran probabilitas: $\pi_i\ge 0$ untuk semua $i$ dan $\sum_{i\in S}\pi_i=1$.</li>
    <li>Perbedaan terminologi: vektor distribusi baris $\pi$ vs. vektor kolom kanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu vektor baris $\pi=(\pi_i)_{i\in S}$ disebut <strong>sebaran stasioner</strong> (<em>stationary distribution</em>) jika memenuhi tiga syarat: $\pi_i\ge 0$ untuk semua $i$, $\sum_{i\in S}\pi_i=1$, dan $\pi=\pi P$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa non-negativitas setiap komponen $\pi_i\ge 0$.</li>
    <li>Periksa normalisasi $\sum_i \pi_i=1$.</li>
    <li>Kalikan vektor baris $\pi$ di kiri matriks $P$ dan pastikan $\pi P=\pi$ untuk setiap kolom.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $P=\begin{pmatrix}0{,}6 &amp; 0{,}4\\ 0{,}2 &amp; 0{,}8\end{pmatrix}$, periksa $\pi=(1/3,\;2/3)$: komponen $1$ memberi $(1/3)(0{,}6)+(2/3)(0{,}2)=0{,}2+0{,}4/3=1/3$.</li>
    <li>Latihan: apakah vektor $\lambda=(1,\;2)$ merupakan sebaran stasioner bagi matriks di atas? (jawaban: bukan, ia hanya ukuran invarian karena jumlah komponennya $3\neq 1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses stasioner waktu kontinu atau stasioneritas lemah (milik Buku 33).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi inti untuk seluruh Bab 11 hingga Bab 18 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan $P\pi$ di kanan alih-alih $\pi P$ di kiri.</li>
    <li>Lupa menormalisasi ukuran invarian sehingga jumlahnya bukan $1$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Makna stasioneritas lintas waktu ($\pi P^n = \pi$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menafsirkan mengapa memulai rantai dari sebaran stasioner menghasilkan distribusi marginal yang identik di setiap waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Induksi sederhana: $\pi P^2=(\pi P)P=\pi P=\pi$, dan umumnya $\pi P^n=\pi$ untuk semua $n\ge 0$.</li>
    <li>Proses stasioner: bila $X_0\sim\pi$, maka $X_n\sim\pi$ untuk setiap $n\ge 0$.</li>
    <li>Peringatan penting: stasioneritas distribusi tidak berarti lintasan individu $X_n$ diam tidak bergerak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika distribusi awal rantai adalah $X_0\sim\pi$ dengan $\pi$ stasioner, maka distribusi marginal pada setiap waktu $n\ge 0$ tetap sama, yaitu $\pi^{(n)}=\pi P^n=\pi$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Basis induksi $n=0$: $\pi P^0=\pi I=\pi$.</li>
    <li>Langkah induksi: andaikan $\pi P^n=\pi$, maka $\pi P^{n+1}=(\pi P^n)P=\pi P=\pi$.</li>
    <li>Simpulkan bahwa $P_\pi(X_n=j)=\pi_j$ untuk seluruh $n\ge 0$ dan $j\in S$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila kota A dan B memiliki komposisi penduduk tepat $\pi=(1/3,2/3)$ pada contoh Subbab 11A, proporsi penduduk di A dan B tetap $1/3$ dan $2/3$ setiap tahun walaupun individu terus berpindah.</li>
    <li>Latihan: jika $X_0\sim\pi$ stasioner, apakah $P(X_{10}=j\mid X_0=i)$ harus sama dengan $\pi_j$? (jawaban: tidak, peluang bersyaratnya adalah $P_{ij}^{(10)}$ yang bergantung pada $i$, sedangkan peluang tak bersyaratnya adalah $\pi_j$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat pergeseran waktu dari distribusi bersama (stasioneritas ketat deret waktu, milik Buku 33).</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan sifat invarian aljabar (Bab 11) dari sifat konvergensi limit $\lim P_{ij}^{(n)}=\pi_j$ (Bab 15) (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira distribusi awal $\pi$ berarti rantai langsung berhenti berpindah keadaan.</li>
    <li>Menyamakan stasioneritas dengan ergodisitas (stasioneritas tidak menuntut aperiodisitas).</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Persamaan keseimbangan global (arus masuk = arus keluar)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan sistem $\pi=\pi P$ ke dalam bentuk keseimbangan arus probabilitas global pada setiap keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Manipulasi $\pi_j=\sum_i \pi_i P_{ij}$ dan $\sum_k P_{jk}=1$ menghasilkan $\sum_{i\neq j}\pi_i P_{ij}=\pi_j\sum_{k\neq j} P_{jk}$.</li>
    <li>Makna fisik: total arus probabilitas masuk ke $j$ sama dengan total arus probabilitas keluar dari $j$.</li>
    <li>Redundansi alami: penjumlahan seluruh persamaan keseimbangan global menghasilkan identitas $0=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Persamaan keseimbangan global</strong> (<em>global balance equations</em>) menyatakan bahwa untuk setiap keadaan $j\in S$, laju aliran masuk sama dengan laju aliran keluar: $\sum_{i\neq j}\pi_i P_{ij}=\pi_j\sum_{k\neq j} P_{jk}$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Gambar graf berarah rantai beserta bobot $P_{ij}$ pada tiap panah.</li>
    <li>Untuk tiap simpul $j$, tulis jumlah $\pi_i P_{ij}$ dari panah masuk di ruas kiri dan $\pi_j P_{jk}$ dari panah keluar di ruas kanan.</li>
    <li>Buang satu persamaan yang redundan (karena jumlah semua persamaan sama dengan $0=0$) dan ganti dengan syarat normalisasi $\sum_i \pi_i=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai 2 keadaan dengan $P_{12}=\alpha$ dan $P_{21}=\beta$, keseimbangan global di simpul $1$ langsung memberi $\pi_2\beta=\pi_1\alpha$, ditambah $\pi_1+\pi_2=1$, menghasilkan $\pi=\left(\frac{\beta}{\alpha+\beta},\;\frac{\alpha}{\alpha+\beta}\right)$.</li>
    <li>Latihan: pada rantai 2 keadaan dengan $\alpha=0{,}3$ dan $\beta=0{,}7$, hitung $\pi$! (jawaban: $\pi=(0{,}7,\;0{,}3)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan keseimbangan lokal/terperinci yang menjadi fokus Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode standar menyusun sistem linear untuk mencari $\pi$ pada rantai berukuran kecil–menengah (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyertakan gelung diri $P_{jj}$ di satu sisi saja (gelung diri saling meniadakan di kedua sisi).</li>
    <li>Mencoba menyelesaikan semua $|S|$ persamaan keseimbangan tanpa mengganti satu persamaan dengan syarat normalisasi.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Metode aljabar linear: $\pi(P-I)=0$ dan normalisasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sistem linear homogen $(P^T-I)\pi^T=0$ dan menyelesaikannya secara sistematis dengan eliminasi Gauss.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transposisi persamaan baris menjadi bentuk standar kolom $(P^T-I)\pi^T=\mathbf{0}$.</li>
    <li>Penggantian satu baris matriks koefisien dengan baris semua satu $[1\;1\;\dots\;1]$ dan ruas kanan $1$.</li>
    <li>Penyelesaian eksak pada sistem $3\times 3$ dan $4\times 4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyelesaian aljabar dari sebaran stasioner dilakukan dengan mengganti satu baris redundan pada sistem $(P^T-I)\pi^T=\mathbf{0}$ menggunakan persamaan normalisasi $\mathbf{1}^T\pi^T=1$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk matriks $P-I$ lalu transpos menjadi $P^T-I$.</li>
    <li>Ganti baris terakhir dengan vektor $(1,1,\dots,1)$ dan tetapkan ruas kanan menjadi $(0,\dots,0,1)^T$.</li>
    <li>Lakukan eliminasi Gauss dan periksa kembali hasil dengan menghitung $\pi P$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $P=\begin{pmatrix}0{,}5 &amp; 0{,}5 &amp; 0\\ 0{,}25 &amp; 0{,}5 &amp; 0{,}25\\ 0 &amp; 0{,}5 &amp; 0{,}5\end{pmatrix}$, keseimbangan global memberi $\pi_1=0{,}5\pi_2$ dan $\pi_3=0{,}5\pi_2$; normalisasi $2\pi_2=1$ menghasilkan $\pi=(0{,}25,\;0{,}5,\;0{,}25)$.</li>
    <li>Latihan: periksa apakah $\pi=(1/4,\;1/2,\;1/4)$ memenuhi keseimbangan global di simpul $2$ pada matriks tersebut! (jawaban: arus masuk $0{,}5(1/4)+0{,}5(1/4)=1/4$, arus keluar $(0{,}25+0{,}25)(1/2)=1/4$, cocok).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode iterasi daya atau dekomposisi LU berskala besar untuk graf web.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik hitung untuk memeriksa ketunggalan solusi di Bab 12 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mentranspos $P-I$ sebelum menuliskannya sebagai sistem linear kolom $Ax=b$.</li>
    <li>Salah mengganti baris yang ternyata tidak bergantung linear pada rantai yang tereduksi (memiliki beberapa kelas tertutup).</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Sebaran stasioner pada keadaan transien selalu bernilai nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap keadaan transien wajib memiliki bobot $\pi_i=0$ pada sebaran stasioner mana pun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan persamaan $\pi_j=\sum_i \pi_i P_{ij}^{(n)}$ untuk sembarang $n\ge 1$.</li>
    <li>Fakta bahwa $\sum_{n=0}^{\infty} P_{ij}^{(n)}&lt;\infty$ untuk keadaan transien $j$ memaksa $\lim_{n\to\infty} P_{ij}^{(n)}=0$.</li>
    <li>Penerapan teorema konvergensi terdominasi untuk menyimpulkan $\pi_j=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap sebaran stasioner $\pi$ pada rantai Markov (terhingga maupun tak terhingga terhitung), berlaku $\pi_j=0$ bagi seluruh <strong>keadaan transien</strong> $j\in T$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis $\pi_j=\sum_{i\in S} \pi_i P_{ij}^{(n)}$ untuk sebarang $n\ge 1$.</li>
    <li>Karena $j$ transien, $P_{ij}^{(n)}\to 0$ saat $n\to\infty$ untuk setiap $i\in S$, dan $0\le \pi_i P_{ij}^{(n)}\le \pi_i$ dengan $\sum_i \pi_i=1$.</li>
    <li>Ambil limit $n\to\infty$ sehingga diperoleh $\pi_j=0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai penyerap dengan $1$ keadaan transien dan $1$ keadaan penyerap, seluruh massa stasioner berada di keadaan penyerap: $\pi=(0,1)$.</li>
    <li>Latihan: pada rantai berkeadaan terhingga dengan $T=\{1,2\}$ dan satu kelas rekuren $R=\{3,4\}$, berapakah $\pi_1$ dan $\pi_2$? (jawaban: $\pi_1=0$ dan $\pi_2=0$ untuk semua sebaran stasioner).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksistensi ukuran invarian tak berhingga pada keadaan transien rantai tak terhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyederhanakan pencarian sebaran stasioner di Bab 12 hanya pada kelas-kelas rekuren (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $\pi_j&gt;0$ dapat muncul di keadaan transien hanya karena $P_{ij}&gt;0$ dari keadaan transien lain.</li>
    <li>Menghitung ulang keadaan transien dalam sistem stasioner padahal langsung bisa dibuang.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Kombinasi konveks sebaran stasioner pada banyak kelas tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun himpunan lengkap semua sebaran stasioner ketika rantai memiliki dua atau lebih kelas rekuren tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kelas rekuren positif $R_k$ memiliki sebaran stasioner tunggal $\pi^{(k)}$ yang didukung tepat di $R_k$.</li>
    <li>Setiap kombinasi konveks $\pi=\sum_{k=1}^{m} c_k \pi^{(k)}$ dengan $c_k\ge 0$ dan $\sum c_k=1$ adalah sebaran stasioner.</li>
    <li>Kebalikannya: setiap sebaran stasioner pada rantai berkeadaan terhingga adalah kombinasi konveks tersebut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika rantai berkeadaan terhingga memiliki $m$ kelas rekuren tertutup $R_1,\dots,R_m$ dengan sebaran stasioner unik $\pi^{(k)}$ pada masing-masing kelas, maka himpunan seluruh sebaran stasioner adalah <strong>himpunan kombinasi konveks</strong> $\pi=\sum_{k=1}^{m} c_k \pi^{(k)}$ dengan $c_k\ge 0$ dan $\sum_{k=1}^{m} c_k=1$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pisahkan setiap kelas rekuren tertutup $R_k$ dan cari sebaran stasioner uniknya $\pi^{(k)}$ (isi $0$ di luar $R_k$).</li>
    <li>Berikan bobot bebas $c_k\ge 0$ yang berjumlah $1$ pada tiap $\pi^{(k)}$.</li>
    <li>Gabungkan menjadi $\pi=\sum_{k=1}^m c_k \pi^{(k)}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai identitas $I_2$ memiliki dua kelas tertutup $\{1\}$ dan $\{2\}$ dengan $\pi^{(1)}=(1,0)$ dan $\pi^{(2)}=(0,1)$; setiap vektor $(c,1-c)$ untuk $c\in[0,1]$ adalah sebaran stasioner.</li>
    <li>Latihan: pada rantai dengan $R_1=\{1,2\}$ (sebaran internal $(0{,}5,0{,}5)$) dan $R_2=\{3\}$ (sebaran $(1)$), apakah $(0{,}2,\;0{,}2,\;0{,}6)$ merupakan sebaran stasioner? (jawaban: ya, merupakan kombinasi konveks dengan $c_1=0{,}4$ dan $c_2=0{,}6$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan geometri simpleks sebaran invarian dalam analisis fungsional.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara konkret mengapa ketunggalan sebaran stasioner pada Bab 12 membutuhkan tepat satu kelas tertutup (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira sistem $\pi=\pi P$ hanya boleh punya satu solusi; bila ada $m\ge 2$ kelas tertutup, ruang solusinya berdimensi $m$.</li>
    <li>Menjumlahkan $\pi^{(1)}+\pi^{(2)}$ tanpa bobot konveks sehingga total probabilitas menjadi $2$.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 12: Keberadaan dan Ketunggalan Sebaran Stasioner Terhingga</h2></summary>

<p><strong>Catatan:</strong> Membuktikan keberadaan sebaran stasioner via rata-rata Cesaro, ketunggalan pada rantai tak tereduksi dan unichain, kontra-contoh tak terhingga, serta tabel kriteria lengkap.</p>

  <details>
  <summary><h3>A. Bukti keberadaan sebaran stasioner pada ruang keadaan terhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap rantai Markov berkeadaan terhingga selalu memiliki minimal satu sebaran stasioner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan rata-rata Cesàro: $\mu^{(n)}=\frac{1}{n}\sum_{k=0}^{n-1}\mu^{(0)}P^k$.</li>
    <li>Kekompakan simpleks probabilitas di $\mathbb{R}^{|S|}$ menjamin keberadaan subbarisan konvergen $\mu^{(n_j)}\to\pi$.</li>
    <li>Bukti limit $\pi P=\pi$ karena selisih $\mu^{(n)}P-\mu^{(n)}=\frac{1}{n}(\mu^{(0)}P^n-\mu^{(0)})\to 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rantai Markov dengan <strong>ruang keadaan terhingga</strong> selalu memiliki sekurang-kurangnya satu sebaran stasioner, tanpa memerlukan asumsi tak tereduksi ataupun aperiodik (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pilih sembarang distribusi awal $\mu^{(0)}$ dan bentuk barisan rata-rata Cesàro $\mu^{(n)}$.</li>
    <li>Gunakan teorema Bolzano-Weierstrass pada himpunan kompak simpleks probabilitas untuk mengekstrak subbarisan konvergen $\mu^{(n_j)}\to\pi$.</li>
    <li>Tunjukkan $\|\mu^{(n_j)}P-\mu^{(n_j)}\|_\infty\le 1/n_j\to 0$, sehingga saat $j\to\infty$ diperoleh $\pi P=\pi$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai periodik 2 keadaan $P=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$ tetap memiliki sebaran stasioner $\pi=(0{,}5,\;0{,}5)$ meskipun $P^n$ tidak konvergen.</li>
    <li>Latihan: mengapa bukti keberadaan ini tidak langsung berlaku untuk random walk tak terbatas di $\mathbb{Z}$? (jawaban: karena himpunan distribusi probabilitas pada ruang keadaan tak terhingga tidak kompak dalam $\mathbb{R}^\infty$, sehingga massa bisa kabur ke tak hingga).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti alternatif via teorema titik tetap Brouwer atau Perron-Frobenius secara panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keberhasilan pencarian $\pi$ pada semua sistem berhingga sebelum membuktikan ketunggalan di Subbab 12B (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira aperiodisitas diperlukan agar sebaran stasioner ada (aperiodisitas hanya diperlukan untuk konvergensi $P^n\to\mathbf{1}\pi$).</li>
    <li>Mengira rantai tereduksi tidak memiliki sebaran stasioner.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Bukti ketunggalan pada rantai tak tereduksi terhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa rantai tak tereduksi berkeadaan terhingga memiliki tepat satu sebaran stasioner dengan semua komponen positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti vektor eigen kanan: jika $Ph=h$ pada rantai tak tereduksi, maka $h$ harus konstan (prinsip maksimum).</li>
    <li>Dimensi ruang eigen $\ker(P-I)=1$ mengakibatkan dimensi $\ker(P^T-I)=1$.</li>
    <li>Kepositifan ketat: $\pi_j&gt;0$ untuk semua $j\in S$ karena $i\to j$ dengan $P_{ij}^{(n)}&gt;0$ dan ada $\pi_i&gt;0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu rantai Markov berkeadaan terhingga bersifat <strong>tak tereduksi</strong>, maka terdapat <strong>tepat satu</strong> sebaran stasioner $\pi$, dan berlaku $\pi_i&gt;0$ untuk seluruh keadaan $i\in S$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Misalkan $Ph=h$ dan pilih keadaan $i_0$ di mana $h$ mencapai nilai maksimum $M$.</li>
    <li>Dari $M=h_{i_0}=\sum_j P_{i_0 j}h_j$ dan $h_j\le M$, paksa $h_j=M$ bagi semua $j$ yang terjangkau dari $i_0$; karena tak tereduksi, $h_j=M$ untuk semua $j$.</li>
    <li>Gunakan fakta aljabar linear $\mathrm{rank}(P^T-I)=\mathrm{rank}(P-I)=|S|-1$ sehingga ruang nol kiri berdimensi tepat $1$, lalu normalisasi.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai siklus 3 keadaan $1\to 2\to 3\to 1$ tak tereduksi (meskipun periodik $d=3$) memiliki tepat satu sebaran stasioner $\pi=(1/3,1/3,1/3)$.</li>
    <li>Latihan: pada rantai tak tereduksi berkeadaan terhingga, dapatkah salah satu komponen $\pi_j$ bernilai $0$? (jawaban: tidak, karena setidaknya satu $\pi_i&gt;0$ dan karena $i\to j$ maka $\pi_j\ge\pi_i P_{ij}^{(n)}&gt;0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria ketunggalan untuk rantai tak terhingga (dibahas di Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kecukupan sifat tak tereduksi + terhingga bagi ketunggalan $\pi$ sebelum meninjau kasus unichain (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap periodisitas menghancurkan ketunggalan sebaran stasioner.</li>
    <li>Salah menyimpulkan $\pi_j=0$ hanya karena satu baris transisi $P_{ij}=0$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Struktur unichain: satu kelas tertutup plus keadaan transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa ketunggalan sebaran stasioner tetap berlaku pada rantai tereduksi asalkan hanya terdapat tepat satu kelas rekuren tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rantai <em>unichain</em>: $S=T\cup R$ dengan tepat satu kelas rekuren tertutup $R$.</li>
    <li>Seluruh bobot pada $T$ wajib nol ($\pi_j=0$, Subbab 11E).</li>
    <li>Ketunggalan dijamin oleh ketunggalan sebaran stasioner internal pada $R$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu rantai Markov terhingga bersifat <strong>unichain</strong> jika hanya memiliki tepat satu kelas rekuren tertutup $R$ (dan boleh disertai himpunan transien $T$); rantai unichain tetap memiliki <strong>sebaran stasioner tunggal</strong> (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Identifikasi semua kelas komunikasi dan pastikan hanya ada satu kelas tertutup $R$.</li>
    <li>Tetapkan $\pi_i=0$ untuk seluruh $i\in T$.</li>
    <li>Selesaikan sistem keseimbangan global hanya pada submatriks terbatas $P|_R$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai penyerap dengan tepat satu keadaan penyerap ($|A|=1$) adalah kasus khusus unichain dengan $\pi_a=1$ dan $\pi_i=0$ untuk $i\neq a$.</li>
    <li>Latihan: pada rantai $S=\{1,2,3\}$ dengan $1\to 2$ ($P_{12}=1$) dan $2\leftrightarrow 3$ saling terhubung, berapakah banyak sebaran stasioner? (jawaban: tepat satu, dengan $\pi_1=0$ dan $(\pi_2,\pi_3)$ ditentukan oleh blok $\{2,3\}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan keputusan Markov (MDP) unichain.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kondisi perlu dan cukup ketunggalan $\pi$ untuk rantai Markov terhingga (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap rantai yang punya keadaan transien pasti tidak memiliki sebaran stasioner tunggal.</li>
    <li>Menyelesaikan sistem penuh dengan mengira semua $\pi_i$ harus positif ketat.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Kontra-contoh: ketiadaan sebaran stasioner pada ruang tak terhingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa rantai Markov tak tereduksi dengan ruang keadaan tak terhingga dapat gagal memiliki sebaran stasioner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh pergeseran kanan deterministik $P_{n,n+1}=1$ (transien, $\pi_n=0$ untuk semua $n$).</li>
    <li>Contoh rantai kelahiran-kematian dengan peluang naik $p&gt;1/2$ dan turun $q=1-p$ pada $\mathbb{Z}_{\ge 0}$.</li>
    <li>Kegagalan normalisasi deret $\sum \lambda_n=\infty$ pada rantai nol rekuren (misalnya $p=q=1/2$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang keadaan tak terhingga, rantai tak tereduksi dapat memiliki <strong>ukuran invarian</strong> $\lambda$ yang semuanya positif tetapi gagal menjadi sebaran stasioner karena $\sum_{i\in S}\lambda_i=\infty$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis persamaan keseimbangan global dan nyatakan $\lambda_n$ dalam $\lambda_0$ secara rekursif.</li>
    <li>Periksa kekonvergenan deret $\sum_{n=0}^{\infty}\lambda_n$.</li>
    <li>Jika deret divergen, simpulkan tidak ada sebaran stasioner.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai di $\mathbb{Z}_{\ge 0}$ dengan $P_{n,n+1}=p$, $P_{n,n-1}=q$ ($n\ge 1$), dan $P_{0,1}=1$, keseimbangan memberi $\lambda_n=(p/q)^{n-1}(1/q)\lambda_0$ untuk setiap $n\ge 1$; deret konvergen hanya bila $p&lt;q$ (yakni $p&lt;1/2$).</li>
    <li>Latihan: pada contoh tersebut dengan $p=0{,}6$ dan $q=0{,}4$, apakah sebaran stasioner ada? (jawaban: tidak, karena rasio $p/q=1{,}5&gt;1$ sehingga deret $\sum \lambda_n$ divergen).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian random walk tak berbatas di $\mathbb{Z}$ yang menjadi milik Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka klasifikasi rekurensi positif versus rekurensi nol pada Bab 13 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap solusi positif $\lambda=\lambda P$ bisa dinormalisasi menjadi sebaran stasioner.</li>
    <li>Salah menerapkan teorema ketunggalan terhingga pada rantai berkeadaan tak terhingga.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Tabel ringkas kriteria keberadaan dan ketunggalan $\pi$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi analisis yang tepat secara cepat berdasarkan ukuran ruang keadaan dan struktur kelas rantai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks keputusan: terhingga vs. tak terhingga, tak tereduksi vs. tereduksi.</li>
    <li>Ringkasan jumlah sebaran stasioner: $0$, tepat $1$, atau tak hingga (kombinasi konveks).</li>
    <li>Peringatan terhadap syarat aperiodisitas: tidak diperlukan untuk keberadaan maupun ketunggalan $\pi$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai Markov berkeadaan terhingga, sebaran stasioner <strong>selalu ada</strong>, dan bersifat <strong>tunggal</strong> jika dan hanya jika rantai tersebut memiliki tepat satu kelas rekuren tertutup (unichain) (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cek apakah $|S|&lt;\infty$ atau $|S|=\infty$.</li>
    <li>Hitung banyaknya kelas rekuren tertutup $m$ (jika $|S|&lt;\infty$: $m=1$ berarti tunggal, $m\ge 2$ berarti tak hingga kombinasi konveks).</li>
    <li>Jika $|S|=\infty$ dan tak tereduksi, uji kekonvergenan ukuran invarian $\sum\lambda_i&lt;\infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai terhingga dengan $m=3$ kelas rekuren tertutup selalu memiliki tak hingga banyak sebaran stasioner yang membentuk simpleks berdimensi $2$.</li>
    <li>Latihan: sebuah rantai memiliki $|S|=5$, tak tereduksi, dan berperiode $d=5$; berapa banyak sebaran stasioner yang dimilikinya? (jawaban: tepat satu, karena terhingga dan hanya ada $1$ kelas tertutup).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksistensi ukuran invarian tak berhingga secara umum pada rantai transien.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 11–12 sekaligus menjembatani ke kriteria rekurensi positif di Bab 13 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyaratkan aperiodisitas untuk keberadaan atau ketunggalan sebaran stasioner.</li>
    <li>Melupakan kasus unichain ketika menjawab kriteria ketunggalan terhingga.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 13: Rekurensi Positif, Rekurensi Nol, dan Waktu Kembali Rata-Rata</h2></summary>

<p><strong>Catatan:</strong> Membedakan rekurensi positif dan nol, membuktikan identitas fundamental pi_i = 1/m_i, ketunggalan ukuran invarian, serta menyajikan perbandingan menyeluruh tiga kategori keadaan.</p>

  <details>
  <summary><h3>A. Waktu kembali rata-rata dan pembedaan positif vs. nol rekuren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keadaan rekuren positif dan rekuren nol berdasarkan nilai harapan waktu kembali pertama $m_i$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $m_i=\mathbb{E}_i[T_i^+]=\sum_{n=1}^{\infty} n f_{ii}^{(n)}$ untuk keadaan rekuren ($f_{ii}=1$).</li>
    <li><strong>Rekuren positif</strong> (<em>positive recurrent</em>): $m_i&lt;\infty$.</li>
    <li><strong>Rekuren nol</strong> (<em>null recurrent</em>): $m_i=\infty$ meskipun $P_i(T_i^+&lt;\infty)=1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu keadaan rekuren $i$ disebut <strong>rekuren positif</strong> apabila waktu kembali rata-ratanya berhingga ($m_i=\mathbb{E}_i[T_i^+]&lt;\infty$), dan disebut <strong>rekuren nol</strong> apabila $m_i=\infty$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan terlebih dahulu bahwa keadaan $i$ bersifat rekuren ($f_{ii}=1$).</li>
    <li>Hitung atau taksir nilai harapan $m_i=\mathbb{E}_i[T_i^+]$.</li>
    <li>Jika $m_i&lt;\infty$, klasifikasikan sebagai rekuren positif; jika $m_i=\infty$, klasifikasikan sebagai rekuren nol.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai dua keadaan terhubung penuh memiliki $m_1=(\alpha+\beta)/\beta&lt;\infty$ sehingga kedua keadaannya rekuren positif.</li>
    <li>Latihan: dapatkah sebuah keadaan rekuren memiliki $P_i(T_i^+&lt;\infty)=1$ namun $\mathbb{E}_i[T_i^+]=\infty$? (jawaban: ya, itulah tepat definisi keadaan rekuren nol, seperti random walk simetris 1 dimensi pada $\mathbb{Z}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian pembuktian Stirling untuk random walk simetris 1D dan 2D yang menjadi milik Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembagian perilaku jangka panjang pada ruang keadaan tak terhingga di Bab 15–16 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $P_i(T_i^+&lt;\infty)=1$ otomatis menjamin $\mathbb{E}_i[T_i^+]&lt;\infty$.</li>
    <li>Menyamakan rekuren nol dengan transien (pada transien $f_{ii}&lt;1$, sedangkan pada rekuren nol $f_{ii}=1$).</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Identitas fundamental $\pi_i = 1 / m_i$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan dan menafsirkan hubungan terbalik antara probabilitas stasioner $\pi_i$ dan waktu kembali rata-rata $m_i$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi ukuran invarian siklus $\gamma_j^{(i)}=\mathbb{E}_i\left[\sum_{n=0}^{T_i^+-1}\mathbf{1}\{X_n=j\}\right]$.</li>
    <li>Total massa ukuran siklus adalah $\sum_{j\in S}\gamma_j^{(i)}=\mathbb{E}_i[T_i^+]=m_i$.</li>
    <li>Normalisasi ketika $m_i&lt;\infty$ menghasilkan sebaran stasioner unik $\pi_j=\gamma_j^{(i)}/m_i$, sehingga $\pi_i=1/m_i$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai Markov tak tereduksi rekuren positif dengan sebaran stasioner unik $\pi$, setiap keadaan $i$ memenuhi <strong>identitas fundamental</strong> $\pi_i = \frac{1}{m_i}$, di mana $m_i=\mathbb{E}_i[T_i^+]$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Jika $\pi$ sudah ditemukan dari keseimbangan global, langsung hitung $m_i=1/\pi_i$.</li>
    <li>Sebaliknya, jika $m_i$ lebih mudah dihitung (misalnya via analisis langkah pertama), peroleh $\pi_i=1/m_i$.</li>
    <li>Gunakan untuk menguji silang jawaban kedua metode pada soal yang sama.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai dua keadaan $P_{12}=0{,}4$ dan $P_{21}=0{,}6$, sebaran stasionernya $\pi=(0{,}6,\;0{,}4)$, sehingga waktu kembali rata-rata $m_1=1/0{,}6=5/3$ dan $m_2=1/0{,}4=5/2$.</li>
    <li>Latihan: pada suatu rantai tak tereduksi, ditemukan $\pi_3=0{,}125$; berapakah rata-rata jumlah langkah hingga kembali ke keadaan $3$? (jawaban: $m_3=1/0{,}125=8$ langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumuman identitas ini untuk proses semi-Markov.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung perhitungan waktu kembali Bab 10D dengan sebaran stasioner Bab 11–12 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $m_i=1/\pi_i$ berlaku ketika rantai tereduksi memiliki banyak kelas tertutup.</li>
    <li>Lupa bahwa bila $i$ transien atau rekuren nol, maka $m_i=\infty$ dan $1/m_i=0$ konsisten dengan $\pi_i=0$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Rekurensi positif sebagai sifat kelas dan karakterisasi via $\pi$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi antara sifat rekuren positif pada rantai tak tereduksi dan keberadaan sebaran stasioner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keadaan rekuren positif adalah sifat kelas: jika $i\leftrightarrow j$ dan $i$ rekuren positif, maka $j$ juga rekuren positif.</li>
    <li>Teorema karakterisasi: rantai tak tereduksi rekuren positif jika dan hanya jika memiliki sebaran stasioner (yang otomatis tunggal).</li>
    <li>Implikasi terhingga: setiap kelas rekuren berkeadaan terhingga pasti rekuren positif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai Markov tak tereduksi, sifat <strong>rekuren positif</strong> adalah sifat kelas yang ekuivalen dengan keberadaan tepat satu sebaran stasioner $\pi$ dengan $\pi_i=1/m_i&gt;0$ untuk semua $i\in S$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk membuktikan rantai tak tereduksi bersifat rekuren positif, cukup konstruksikan satu sebaran stasioner $\pi$ yang valid.</li>
    <li>Untuk membuktikan tidak ada sebaran stasioner, cukup tunjukkan satu keadaan bersifat transien atau rekuren nol.</li>
    <li>Untuk kelas rekuren terhingga, simpulkan langsung rekuren positif dari keberadaan $\pi$ (Bab 12A).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai antrean $M/M/1$ terdiskretisasi (kelahiran-kematian dengan $p&lt;q$) memiliki sebaran stasioner geometrik sehingga semua keadaannya rekuren positif.</li>
    <li>Latihan: mungkinkah sebuah rantai Markov berkeadaan terhingga memiliki keadaan rekuren nol? (jawaban: tidak mungkin, karena setiap kelas rekuren terhingga memiliki sebaran stasioner positif sehingga seluruh keadaannya rekuren positif).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria Foster-Lyapunov untuk rekurensi positif secara mendalam (hanya disinggung sebagai konteks lanjutan).</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan klasifikasi penuh keadaan rantai Markov setelah Bab 5–7 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencari contoh rantai rekuren nol pada matriks $3\times 3$ atau $4\times 4$ (mustahil karena $|S|&lt;\infty$).</li>
    <li>Mengira ukuran invarian $\lambda$ saja sudah membuktikan rekurensi positif tanpa mengecek $\sum \lambda_i&lt;\infty$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Ketunggalan ukuran invarian pada kelas rekuren</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahwa ukuran invarian pada setiap rantai tak tereduksi rekuren (baik positif maupun nol) adalah tunggal hingga perkalian konstanta positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan ukuran siklus $\gamma^{(i)}$ untuk membangun ukuran invarian positif pada sembarang kelas rekuren.</li>
    <li>Teorema ketunggalan hingga skala: jika $\lambda=\lambda P$ dan $\lambda\ge 0$, maka $\lambda=c\gamma^{(i)}$ untuk suatu $c\ge 0$.</li>
    <li>Perbedaan kunci: jika $\sum \gamma_j^{(i)}&lt;\infty$ (rekuren positif), ada sebaran stasioner unik; jika $=\infty$ (rekuren nol), tidak ada.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rantai Markov tak tereduksi yang bersifat <strong>rekuren</strong> memiliki ukuran invarian positif yang <strong>tunggal hingga perkalian konstanta skalar</strong> (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari satu solusi positif $\lambda\ge 0$ ($\lambda\neq 0$) dari $\lambda=\lambda P$.</li>
    <li>Karena rantai rekuren tak tereduksi, tidak perlu mencari keluarga solusi lain: semua ukuran invarian berbentuk $c\lambda$.</li>
    <li>Periksa apakah $\sum_i \lambda_i&lt;\infty$ untuk memisahkan rekuren positif dari rekuren nol.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: random walk simetris 1D pada $\mathbb{Z}$ bersifat rekuren nol dan memiliki ukuran invarian $\lambda_n\equiv 1$ yang tunggal hingga konstanta skalar, tetapi $\sum_{n\in\mathbb{Z}}1=\infty$.</li>
    <li>Latihan: pada rantai tak tereduksi rekuren, bila $\lambda_1=2$ dan $\lambda_2=6$ adalah nilai dari satu ukuran invarian, berapakah rasio $\lambda_2/\lambda_1$ untuk semua ukuran invarian positif lain? (jawaban: tetap $3$, karena ukuran invarian tunggal hingga perkalian konstanta).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas non-ketunggalan ukuran invarian pada rantai transien tak terhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa metode penormalan solusi keseimbangan global selalu aman dipakai pada rantai rekuren positif (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira rantai rekuren nol tidak memiliki ukuran invarian sama sekali (ia punya, hanya saja total massanya tak hingga).</li>
    <li>Mengira dua solusi positif $\lambda$ dan $5\lambda$ merupakan dua sebaran stasioner berbeda.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Perbandingan sifat: transien, rekuren nol, dan rekuren positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum perbedaan tiga kategori utama keadaan pada satu tabel pembanding utuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan berdasarkan $f_{ii}$, $m_i=\mathbb{E}_i[T_i^+]$, deret $\sum_n P_{ii}^{(n)}$, dan limit $P_{ii}^{(n)}$.</li>
    <li>Kondisi ruang keadaan tempat tiap kategori dapat muncul ($|S|&lt;\infty$ vs. $|S|=\infty$).</li>
    <li>Keterkaitan dengan keberadaan sebaran stasioner $\pi$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kategori rekurensi rantai Markov dipisahkan secara tegas oleh nilai $f_{ii}$ dan $m_i$: <strong>transien</strong> ($f_{ii}&lt;1, m_i=\infty$), <strong>rekuren nol</strong> ($f_{ii}=1, m_i=\infty$), dan <strong>rekuren positif</strong> ($f_{ii}=1, m_i&lt;\infty$) (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji $f_{ii}$ atau kekonvergenan $\sum_{n=0}^{\infty} P_{ii}^{(n)}$ terlebih dahulu untuk memisahkan transien dari rekuren.</li>
    <li>Untuk yang rekuren, uji keberadaan sebaran stasioner $\pi$ atau nilai $m_i&lt;\infty$ untuk memisahkan positif dari nol.</li>
    <li>Verifikasi batas jangka panjang: $P_{ii}^{(n)}\to 0$ pada transien dan rekuren nol, sedangkan $\pi_i=1/m_i&gt;0$ pada rekuren positif.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai tak tereduksi aperiodik rekuren positif, $\lim_{n\to\infty} P_{ii}^{(n)}=1/m_i&gt;0$.</li>
    <li>Latihan: jika diketahui $f_{ii}=1$ dan $\lim_{n\to\infty} P_{ii}^{(n)}=0$, bagaimanakah klasifikasi keadaan $i$? (jawaban: rekuren nol).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat ergodic lanjutan untuk proses semi-Markov.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan klasifikasi rekurensi sebelum mempelajari matriks stokastik ganda di Bab 14 (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan keadaan pasti transien hanya karena melihat $\lim_{n\to\infty} P_{ii}^{(n)}=0$ (bisa saja rekuren nol).</li>
    <li>Mengira rekuren positif harus selalu aperiodik.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 14: Matriks Stokastik Ganda dan Kestabilan</h2></summary>

<p><strong>Catatan:</strong> Membahas matriks stokastik ganda, teorema sebaran stasioner seragam, relasinya dengan matriks simetris, ketertutupan perkalian, dan gerak acak pada graf reguler.</p>

  <details>
  <summary><h3>A. Definisi matriks stokastik ganda (doubly stochastic)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali matriks stokastik ganda dengan memeriksa jumlah baris dan jumlah kolom secara bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat matriks stokastik baris: $P_{ij}\ge 0$ dan $\sum_j P_{ij}=1$ untuk semua $i$.</li>
    <li>Syarat tambahan stokastik kolom: $\sum_i P_{ij}=1$ untuk semua $j$.</li>
    <li>Contoh klasik: matriks permutasi, graf reguler simetris, dan transisi melingkar simetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah matriks transisi $P$ disebut <strong>stokastik ganda</strong> (<em>doubly stochastic</em>) apabila setiap entri non-negatif, setiap baris berjumlah $1$, dan setiap kolom juga berjumlah $1$: $\sum_{j} P_{ij}=1$ dan $\sum_{i} P_{ij}=1$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa seluruh entri memenuhi $P_{ij}\ge 0$.</li>
    <li>Jumlahkan tiap baris dan pastikan hasilnya tepat $1$.</li>
    <li>Jumlahkan tiap kolom dan pastikan hasilnya juga tepat $1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: matriks $P=\begin{pmatrix}0{,}2 &amp; 0{,}5 &amp; 0{,}3\\ 0{,}3 &amp; 0{,}2 &amp; 0{,}5\\ 0{,}5 &amp; 0{,}3 &amp; 0{,}2\end{pmatrix}$ adalah stokastik ganda karena setiap baris dan kolom berjumlah $1$.</li>
    <li>Latihan: apakah matriks $P=\begin{pmatrix}0{,}7 &amp; 0{,}3\\ 0{,}2 &amp; 0{,}8\end{pmatrix}$ stokastik ganda? (jawaban: bukan, karena jumlah kolom pertama $0{,}9\neq 1$ dan kolom kedua $1{,}1\neq 1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas politop Birkhoff untuk dimensi tinggi secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk menuju sebaran stasioner seragam di Subbab 14B (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap matriks simetris otomatis stokastik ganda (benar jika sudah stokastik baris, tetapi matriks stokastik ganda tidak harus simetris).</li>
    <li>Hanya mengecek jumlah baris tanpa menjumlahkan kolom.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Teorema sebaran stasioner seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap rantai Markov terhingga dengan matriks stokastik ganda memiliki sebaran stasioner seragam $\pi_i=1/N$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi langsung $\pi_i=1/N$ ke $\sum_{i=1}^N \pi_i P_{ij}$.</li>
    <li>Penggunaan sifat jumlah kolom $\sum_i P_{ij}=1$.</li>
    <li>Syarat ketunggalan: jika rantai tak tereduksi (atau unichain), sebaran seragam menjadi satu-satunya sebaran stasioner.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika matriks transisi $P$ berukuran $N\times N$ bersifat <strong>stokastik ganda</strong>, maka sebaran seragam $\pi=\left(\frac{1}{N},\frac{1}{N},\dots,\frac{1}{N}\right)$ adalah sebaran stasioner dari rantai tersebut; apabila rantai juga tak tereduksi, maka sebaran seragam itu bersifat tunggal (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Verifikasi jumlah tiap baris dan tiap kolom sama dengan $1$.</li>
    <li>Hitung $(\pi P)_j = \sum_{i=1}^N \frac{1}{N} P_{ij} = \frac{1}{N}\sum_{i=1}^N P_{ij} = \frac{1}{N} = \pi_j$.</li>
    <li>Cek apakah rantai tak tereduksi untuk memastikan tidak ada sebaran stasioner lain.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pengocokan kartu (permutasi acak) pada $n$ kartu memiliki ruang keadaan $N=n!$ dengan matriks stokastik ganda, sehingga sebaran stasionernya seragam $1/n!$.</li>
    <li>Latihan: pada rantai 4 keadaan dengan $P$ stokastik ganda dan tak tereduksi, berapakah waktu kembali rata-rata $m_3$? (jawaban: $m_3=1/\pi_3=4$ langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas laju pencampuran pengocokan kartu Riffle-Shuffle secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan jalan pintas aljabar yang sangat menghemat perhitungan keseimbangan global (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengecek apakah rantai tereduksi saat mengklaim sebaran seragam adalah satu-satunya solusi (misalnya matriks identitas $I_N$ stokastik ganda tetapi semua distribusi adalah stasioner).</li>
    <li>Mengira sebaran stasioner seragam berlaku untuk semua rantai simetris bobot tak seragam.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Keterkaitan stokastik ganda dengan matriks transisi simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap matriks stokastik baris yang simetris ($P=P^T$) otomatis stokastik ganda, beserta kasus matriks transisi tak simetris yang tetap stokastik ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $P=P^T$, maka $\sum_i P_{ij}=\sum_i P_{ji}=1$.</li>
    <li>Contoh matriks sirkulan sebagai matriks stokastik ganda yang umumnya tidak simetris.</li>
    <li>Dekomposisi Birkhoff-von Neumann sebagai intuisi: kombinasi konveks matriks permutasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap matriks stokastik baris yang <strong>simetris</strong> ($P=P^T$) pasti stokastik ganda, namun kebalikannya tidak selalu berlaku, seperti ditunjukkan oleh matriks sirkulan dan matriks permutasi berorder $\ge 3$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Uji simetri $P_{ij}=P_{ji}$; jika benar dan jumlah baris $1$, langsung simpulkan stokastik ganda.</li>
    <li>Jika tidak simetris, tetap jumlahkan kolom secara manual untuk menguji apakah stokastik ganda.</li>
    <li>Jika benar stokastik ganda, langsung gunakan $\pi_i=1/N$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: siklus deterministik $1\to 2\to 3\to 1$ memiliki matriks $P=\begin{pmatrix}0&amp;1&amp;0\\0&amp;0&amp;1\\1&amp;0&amp;0\end{pmatrix}$ yang tidak simetris namun tetap stokastik ganda dengan $\pi=(1/3,1/3,1/3)$.</li>
    <li>Latihan: apakah setiap matriks stokastik ganda yang tidak simetris bersifat tidak dapat dibalik waktunya terhadap $\pi$ seragam? (jawaban: ya, karena keseimbangan terperinci $(1/N)P_{ij}=(1/N)P_{ji}$ menuntut $P_{ij}=P_{ji}$, yang dibahas di Bab 17).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti penuh teorema Birkhoff-von Neumann menggunakan teori graf bipartit.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan langsung dengan rantai pembalik waktu pada Bab 17 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap matriks stokastik ganda dapat dibalik waktunya.</li>
    <li>Mengira matriks permutasi selalu simetris.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Ketertutupan stokastik ganda terhadap perpangkatan dan stabilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa hasil kali dua matriks stokastik ganda tetap stokastik ganda dan menafsirkan kestabilannya secara dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $P$ dan $Q$ stokastik ganda, maka $\sum_i (PQ)_{ij}=\sum_k (\sum_i P_{ik})Q_{kj}=\sum_k Q_{kj}=1$.</li>
    <li>Konsekuensi: $P^n$ tetap stokastik ganda untuk seluruh $n\ge 1$.</li>
    <li>Interpretasi entropi: distribusi yang berevolusi di bawah $P$ stokastik ganda selalu mengalami perataan (majorisasi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan matriks stokastik ganda berukuran $N\times N$ bersifat <strong>tertutup terhadap perkalian matriks</strong>; akibatnya, jika $P$ stokastik ganda maka $P^n$ juga stokastik ganda untuk setiap $n\ge 1$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bahwa jumlah baris dan kolom masing-masing matriks faktor sama dengan $1$.</li>
    <li>Terapkan sifat penjumlahan berurutan pada $(PQ)_{ij}=\sum_k P_{ik}Q_{kj}$.</li>
    <li>Induksikan untuk $P^n$ guna melihat bahwa distribusi seragam tetap terpelihara pada tiap langkah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $P$ adalah matriks sirkulan $3\times 3$ stokastik ganda, maka $P^2$ dan $P^{10}$ juga memiliki jumlah tiap baris dan tiap kolom tepat $1$.</li>
    <li>Latihan: jika $P$ stokastik ganda dan tak tereduksi aperiodik, menuju matriks apakah $P^n$ saat $n\to\infty$? (jawaban: menuju matriks berukuran $N\times N$ dengan seluruh entri bernilai $1/N$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidaksamaan majorisasi Hardy-Littlewood-Pólya secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat aljabar Bab 14 dengan teorema konvergensi matriks di Bab 15 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira hasil kali dua matriks stokastik ganda hanya dijamin stokastik baris.</li>
    <li>Mengira stokastik ganda otomatis menjamin konvergensi $P^n$ (padahal tetap memerlukan aperiodisitas).</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Studi kasus: gerak acak pada graf reguler berderajat tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa gerak acak sederhana pada graf tak berarah $k$-reguler selalu stokastik ganda dan memiliki sebaran stasioner seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi graf $k$-reguler: setiap simpul memiliki derajat tepat $d(v)=k$.</li>
    <li>Peluang transisi seragam $P_{uv}=1/k$ bila $(u,v)\in E$.</li>
    <li>Perbandingan dengan graf tak reguler di mana $\pi_v=d(v)/(2|E|)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerak acak sederhana di suatu graf tak berarah terhubung dengan derajat simpul $d(v)$, sebaran stasioner adalah $\pi_v=\frac{d(v)}{2|E|}$; apabila graf bersifat <strong>$k$-reguler</strong>, matriksnya stokastik ganda sehingga $\pi_v=\frac{1}{|V|}$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung derajat $d(v)$ setiap simpul dan pastikan semuanya bernilai sama $k$.</li>
    <li>Tulis $P_{uv}=1/k$ jika bertetangga dan $0$ selainnya.</li>
    <li>Verifikasi jumlah kolom $\sum_{u\sim v} (1/k) = k/k = 1$, sehingga $\pi_v=1/|V|$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: gerak acak pada kubus 3D ($8$ titik sudut, tiap sudut berderajat $3$) bersifat stokastik ganda dengan $\pi_v=1/8$.</li>
    <li>Latihan: apakah gerak acak pada graf lintasan $1-2-3$ bersifat stokastik ganda? (jawaban: bukan, karena derajat titik $2$ adalah $2$ sedangkan ujung berderajat $1$; sebaran stasionernya $(1/4,1/2,1/4)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian gerak acak bebas di $\mathbb{Z}^d$ (milik Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan contoh graf reguler dan umum menuju pembalik waktu di Bab 17 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap setiap gerak acak pada graf terhubung selalu bersebaran stasioner seragam.</li>
    <li>Lupa bahwa graf bipartit $k$-reguler bersifat periodik ($d=2$) meskipun tetap memiliki $\pi$ seragam.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 15: Teorema Konvergensi dan Perilaku Limit</h2></summary>

<p><strong>Catatan:</strong> Membuktikan teorema konvergensi menuju sebaran stasioner dengan metode kopling, menangani rantai periodik, jarak variasi total, celah spektral, dan rantai umum.</p>

  <details>
  <summary><h3>A. Pernyataan teorema konvergensi menuju sebaran stasioner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dengan tepat tiga syarat cukup agar $P_{ij}^{(n)}\to \pi_j$ untuk seluruh pasangan keadaan $(i,j)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat klasik: <strong>tak tereduksi</strong>, <strong>aperiodik</strong>, dan <strong>rekuren positif</strong>.</li>
    <li>Makna konvergensi: ketidaktergantungan distribusi jangka panjang terhadap keadaan awal $i$.</li>
    <li>Bentuk limit matriks $P^n\to \mathbf{1}\pi$ (setiap baris konvergen ke $\pi$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Konvergensi Rantai Markov</strong> menyatakan bahwa jika rantai tak tereduksi, aperiodik, dan memiliki sebaran stasioner $\pi$ (yaitu rekuren positif), maka untuk seluruh $i,j\in S$ berlaku $\lim_{n\to\infty} P_{ij}^{(n)} = \pi_j$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa bahwa seluruh keadaan saling berkomunikasi (tak tereduksi).</li>
    <li>Periksa bahwa periode kelas sama dengan $1$ (aperiodik).</li>
    <li>Temukan sebaran stasioner tunggal $\pi$ (rekuren positif), lalu simpulkan $\lim_{n\to\infty} P_{ij}^{(n)}=\pi_j$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai dua keadaan dengan $P_{12}=0{,}4$ dan $P_{21}=0{,}6$ bersifat tak tereduksi, aperiodik (karena $P_{11}=0{,}6&gt;0$), dan terhingga, sehingga $P^n\to\begin{pmatrix}0{,}6&amp;0{,}4\\0{,}6&amp;0{,}4\end{pmatrix}$.</li>
    <li>Latihan: syarat mana yang gagal jika $P=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$ sehingga $P^n$ tidak konvergen? (jawaban: syarat aperiodik gagal karena periodenya $d=2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi untuk proses waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh tiga sifat yang telah dibangun: keterhubungan (Bab 1–6), aperiodisitas (Bab 7), dan sebaran stasioner (Bab 11–13) (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira tak tereduksi + terhingga saja sudah cukup untuk konvergensi $P^n$ tanpa mengecek aperiodisitas.</li>
    <li>Menulis limit sebagai matriks kolom alih-alih setiap baris berisi $\pi$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Bukti dengan metode kopling (coupling)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti alur pembuktian elegan teorema konvergensi menggunakan dua salinan independen rantai Markov yang bertemu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi rantai pasangan $(X_n,Y_n)$ dengan $X_0=i$ dan $Y_0\sim\pi$.</li>
    <li>Definisi waktu temu (<em>coupling time</em>) $T=\inf\{n\ge 0: X_n=Y_n\}$ dan sifat menyatu setelah $T$.</li>
    <li>Ketidaksamaan kopling: $|P_{ij}^{(n)}-\pi_j|\le P(T&gt;n)\to 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam <strong>metode kopling</strong>, dua rantai independen $X_n$ (mulai dari $i$) dan $Y_n$ (mulai dari $\pi$) disatukan pada waktu temu $T=\inf\{n\ge 0: X_n=Y_n\}$, menghasilkan batas $|P_{ij}^{(n)}-\pi_j|\le P(T&gt;n)$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk rantai produk $Z_n=(X_n,Y_n)$ pada $S\times S$ dengan matriks transisi $\tilde{P}_{(x,y),(x',y')}=P_{xx'}P_{yy'}$.</li>
    <li>Gunakan sifat aperiodik dan tak tereduksi untuk menunjukkan rantai produk $Z_n$ juga tak tereduksi dan memiliki sebaran stasioner $\pi\times\pi$, sehingga rekuren.</li>
    <li>Karena $Z_n$ rekuren, $P(T&lt;\infty)=1$, sehingga $P(T&gt;n)\to 0$ dan jarak variasi total $\|P_i^n-\pi\|_{\mathrm{TV}}\to 0$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk rantai independen $2$ keadaan dengan $P_{12}=P_{21}=0{,}5$, peluang belum bertemu setelah $n$ langkah adalah $(0{,}5)^n\to 0$.</li>
    <li>Latihan: mengapa sifat aperiodik diperlukan agar rantai produk $(X_n,Y_n)$ bersifat tak tereduksi? (jawaban: jika $d=2$, maka pasangan yang berbeda paritas subkelas sikliknya tidak akan pernah bisa bertemu).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kopling canggih seperti <em>coupling from the past</em> (Propp-Wilson).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi landasan bagi pengukuran jarak variasi total dan waktu pencampuran di Subbab 15D–E (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membiarkan $X_n$ dan $Y_n$ tetap berjalan sendiri-sendiri setelah bertemu (sebenarnya harus dikopel bersama setelah $T$ untuk bukti langsung, atau ditukar lintasannya).</li>
    <li>Lupa membuktikan bahwa $P(T&lt;\infty)=1$ terlebih dahulu sebelum mengambil limit.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Perilaku limit pada rantai periodik (konvergensi Cesàro dan subbarisan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perilaku $P_{ij}^{(n)}$ ketika rantai tak tereduksi rekuren positif memiliki periode $d\ge 2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Limit biasa $\lim_{n\to\infty} P_{ij}^{(n)}$ tidak ada, melainkan berosilasi antar subkelas siklik.</li>
    <li>Konvergensi subbarisan: jika $i\in C_a$ dan $j\in C_b$ dengan $b\equiv a+r\pmod{d}$, maka $\lim_{m\to\infty} P_{ij}^{(md+r)} = d\cdot\pi_j$.</li>
    <li>Konvergensi rata-rata Cesàro: $\lim_{n\to\infty}\frac{1}{n}\sum_{k=0}^{n-1} P_{ij}^{(k)} = \pi_j$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai tak tereduksi rekuren positif berperiode $d\ge 2$, limit biasa $P_{ij}^{(n)}$ tidak ada, tetapi <strong>rata-rata Cesàro</strong> tetap konvergen ke $\pi_j$ dan subbarisan sefase konvergen ke $d\pi_j$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan periode $d$ dan subkelas siklik $C_0,\dots,C_{d-1}$ (Bab 7D).</li>
    <li>Untuk $i\in C_a$ dan $j\in C_b$, tentukan residu $r=(b-a)\bmod d$.</li>
    <li>Terapkan teorema konvergensi pada rantai $d$-langkah $P^d$ untuk memperoleh limit $d\pi_j$ saat $n=md+r\to\infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai $P=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$ ($d=2$, $\pi=(0{,}5,0{,}5)$), $P_{11}^{(2m)}=1=2(0{,}5)$ dan $P_{11}^{(2m+1)}=0$, sedangkan rata-rata Cesàronya konvergen ke $0{,}5$.</li>
    <li>Latihan: pada rantai berperiode $d=3$ dengan $\pi_j=1/3$, berapakah $\lim_{m\to\infty} P_{ij}^{(3m+r)}$ bila $i$ dan $j$ terpisah $r$ langkah siklik? (jawaban: $3\cdot(1/3)=1$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perincian spektrum akar satuan ke-$d$.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa sebaran stasioner $\pi$ tetap bermakna proporsi waktu jangka panjang (Bab 16) meskipun $P^n$ berosilasi (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyatakan $\lim_{n\to\infty} P_{ij}^{(n)}=\pi_j$ pada rantai periodik.</li>
    <li>Lupa mengalikan $\pi_j$ dengan faktor $d$ pada limit subbarisan $P_{ij}^{(md+r)}$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Jarak variasi total dan laju konvergensi eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kedekatan distribusi $P_i^n$ terhadap $\pi$ dengan jarak variasi total dan memahami peluruhan eksponensial pada rantai terhingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <strong>jarak variasi total</strong>: $\|\mu-\nu\|_{\mathrm{TV}}=\frac{1}{2}\sum_{j\in S}|\mu_j-\nu_j|$.</li>
    <li>Sifat monoton turun $d(n)=\max_i \|P_i^n-\pi\|_{\mathrm{TV}}$ terhadap $n$.</li>
    <li>Teorema peluruhan eksponensial (Doeblin): pada rantai reguler terhingga, terdapat $C&gt;0$ dan $\alpha\in(0,1)$ sehingga $d(n)\le C\alpha^n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Jarak variasi total</strong> antara dua sebaran probabilitas $\mu$ dan $\nu$ adalah $\|\mu-\nu\|_{\mathrm{TV}}=\frac{1}{2}\sum_{j\in S}|\mu_j-\nu_j|$; pada rantai tak tereduksi aperiodik terhingga, jarak ini meluruh secara <strong>eksponensial</strong> menuju nol (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Hitung selisih absolut $|P_{ij}^{(n)}-\pi_j|$ untuk setiap keadaan $j$.</li>
    <li>Jumlahkan seluruh selisih absolut lalu bagi dengan $2$.</li>
    <li>Bandingkan nilai $\|\mu P^n-\pi\|_{\mathrm{TV}}$ lintas waktu $n$ untuk melihat kecepatan pendekatan.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jika $\mu=(0{,}8,\;0{,}2)$ dan $\pi=(0{,}5,\;0{,}5)$, maka $\|\mu-\pi\|_{\mathrm{TV}}=\frac{1}{2}(|0{,}3|+|-0{,}3|)=0{,}3$.</li>
    <li>Latihan: berapakah rentang nilai jarak variasi total antara dua distribusi probabilitas sembarang? (jawaban: antara $0$ bila identik hingga $1$ bila didukung himpunan saling lepas).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena <em>cutoff</em> pada rantai berdimensi sangat tinggi secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi teorema kualitatif Subbab 15A dengan laju konvergensi terukur (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa faktor $\frac{1}{2}$ pada rumus jarak variasi total.</li>
    <li>Mengira jarak variasi total dapat membesar pada langkah berikutnya setelah sempat mendekati $\pi$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Kaitan intuitif dengan celah spektral dan nilai eigen kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami secara kualitatif bahwa laju peluruhan eksponensial dikendalikan oleh nilai eigen terbesar kedua $|\lambda_2|$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai eigen terbesar matriks stokastik selalu $\lambda_1=1$.</li>
    <li>Pada rantai reguler, seluruh nilai eigen lain memenuhi $|\lambda_k|&lt;1$ (teorema Perron-Frobenius).</li>
    <li>Definisi celah spektral (<em>spectral gap</em>) $\gamma = 1 - \max_{k\ge 2}|\lambda_k|$ sebagai penentu kecepatan konvergensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks transisi reguler berukuran $N\times N$, nilai eigen dominan adalah $\lambda_1=1$ dan seluruh nilai eigen lainnya memenuhi $|\lambda_k|&lt;1$; semakin besar <strong>celah spektral</strong> $\gamma=1-\max_{k\ge 2}|\lambda_k|$, semakin cepat $P^n$ konvergen menuju $\mathbf{1}\pi$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Untuk matriks $2\times 2$ dengan $P_{12}=\alpha$ dan $P_{21}=\beta$, nilai eigen kedua adalah $\lambda_2=1-\alpha-\beta$.</li>
    <li>Amati bahwa suku transien pada $P^n$ berbanding lurus dengan $\lambda_2^n=(1-\alpha-\beta)^n$.</li>
    <li>Simpulkan konvergensi tercepat terjadi saat $\alpha+\beta=1$ (sehingga $\lambda_2=0$ dan $P^1=\mathbf{1}\pi$).</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $P=\begin{pmatrix}0{,}9 &amp; 0{,}1\\ 0{,}1 &amp; 0{,}9\end{pmatrix}$, $\lambda_2=0{,}8$ sehingga konvergensi lambat ($0{,}8^n$); sedangkan untuk $P=\begin{pmatrix}0{,}6 &amp; 0{,}4\\ 0{,}4 &amp; 0{,}6\end{pmatrix}$, $\lambda_2=0{,}2$ sehingga jauh lebih cepat.</li>
    <li>Latihan: pada matriks $2\times 2$ dengan $P_{12}=0{,}3$ dan $P_{21}=0{,}5$, berapakah nilai eigen keduanya? (jawaban: $\lambda_2=1-0{,}3-0{,}5=0{,}2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi Jordan untuk matriks tak dapat didiagonalkan secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi intuisi aljabar di balik waktu pencampuran yang dibahas dalam aplikasi Bab 18 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $|\lambda_2|$ kecil berarti konvergensi lambat (sebaliknya, $|\lambda_2|$ mendekati $1$ yang lambat).</li>
    <li>Melupakan nilai eigen negatif dekat $-1$ yang menandakan hampir periodik.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Limit $P^n$ pada rantai umum dengan banyak kelas tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung matriks limit $\lim_{n\to\infty} P^n$ pada rantai tereduksi yang memuat keadaan transien sekaligus beberapa kelas rekuren aperiodik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok transien ke transien: $Q^n\to 0$.</li>
    <li>Blok antar-kelas rekuren berbeda: selalu $0$.</li>
    <li>Blok transien $i\in T$ ke keadaan $j\in R_k$: $B_{i,R_k}\cdot \pi_j^{(k)}$ (peluang terserap ke $R_k$ dikali bobot stasioner internal $j$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rantai terhingga dengan dekomposisi $S=T\cup R_1\cup\dots\cup R_m$ di mana setiap kelas rekuren $R_k$ bersifat aperiodik, limit entri $P_{ij}^{(n)}$ adalah $B_{i,R_k}\pi_j^{(k)}$ untuk $i\in T, j\in R_k$, dan $\pi_j^{(k)}$ untuk $i,j\in R_k$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Cari matriks peluang penyerapan $B_{i,R_k}$ menuju setiap kelas rekuren tertutup $R_k$ (Bab 9D).</li>
    <li>Cari sebaran stasioner internal tunggal $\pi^{(k)}$ di masing-masing kelas $R_k$ (Bab 12B).</li>
    <li>Kalikan peluang memasuki kelas $R_k$ dengan probabilitas stasioner lokal $\pi_j^{(k)}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila dari keadaan transien $1$ peluang masuk $R_1$ adalah $0{,}4$ dan di dalam $R_1=\{2,3\}$ sebaran stasionernya $(0{,}5,0{,}5)$, maka $\lim_{n\to\infty} P_{12}^{(n)}=0{,}4\times 0{,}5=0{,}2$.</li>
    <li>Latihan: berapakah $\lim_{n\to\infty} P_{ij}^{(n)}$ jika $i\in R_1$ dan $j\in T$? (jawaban: $0$, karena kelas rekuren bersifat tertutup dan tidak pernah kembali ke keadaan transien).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus campuran di mana salah satu kelas rekuren berperiode $d\ge 2$ (untuk itu gunakan rata-rata Cesàro).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil penyerapan (Bab 8–9) dan konvergensi stasioner (Bab 11–15) dalam satu rumus utuh (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira limit baris untuk $i\in T$ sama dengan kombinasi rata-rata tanpa pembobotan peluang penyerapan $B_{i,R_k}$.</li>
    <li>Lupa bahwa untuk $i\in R_1$, limitnya bergantung pada $R_1$ (sebaran stasioner global tidak tunggal).</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 16: Teorema Ergodik Tak Tereduksi</h2></summary>

<p><strong>Catatan:</strong> Membahas hukum bilangan besar bagi proporsi waktu kunjungan, sketsa bukti pembaruan, rata-rata imbalan/fungsional, perbedaan istilah ergodik, serta kasus transien dan nol rekuren.</p>

  <details>
  <summary><h3>A. Pernyataan teorema ergodik rantai Markov</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan hukum bilangan besar (teorema ergodik) untuk rata-rata proporsi waktu kunjungan pada rantai tak tereduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi banyaknya kunjungan hingga waktu $n$: $V_j(n)=\sum_{k=0}^{n-1}\mathbf{1}\{X_k=j\}$.</li>
    <li>Konvergensi hampir pasti: $\lim_{n\to\infty}\frac{V_j(n)}{n}=\frac{1}{m_j}$ (hampir pasti, tanpa syarat aperiodik).</li>
    <li>Pada rantai rekuren positif, batas tersebut tepat sama dengan probabilitas stasioner $\pi_j$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Teorema Ergodik Rantai Markov</strong> menyatakan bahwa untuk rantai tak tereduksi dan sebarang keadaan awal, proporsi waktu kunjungan ke keadaan $j$ memenuhi $\lim_{n\to\infty}\frac{V_j(n)}{n} = \frac{1}{m_j}$ hampir pasti (dan sama dengan $\pi_j$ bila rekuren positif) (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan rantai bersifat tak tereduksi (aperiodisitas tidak disyaratkan).</li>
    <li>Cari sebaran stasioner tunggal $\pi$ (atau simpulkan $1/m_j=0$ bila transien/rekuren nol).</li>
    <li>Tafsirkan $\pi_j$ sebagai fraksi jangka panjang langkah di mana rantai menempati keadaan $j$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai periodik $P=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$, meskipun $P^n$ tidak konvergen, proporsi kunjungan jangka panjang ke keadaan $1$ tetap tepat $0{,}5$ hampir pasti.</li>
    <li>Latihan: pada rantai cuaca 2 keadaan dengan $\pi_{\text{cerah}}=0{,}7$, berapa hari kira-kira cuaca cerah dalam jangka panjang $1000$ hari? (jawaban: sekitar $700$ hari).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema ergodik Birkhoff umum untuk sistem dinamik kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan tafsir lintasan tunggal (<em>time average = space average</em>) bagi sebaran stasioner Bab 11–15 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira teorema ergodik gagal pada rantai periodik (teorema ergodik tetap berlaku untuk semua periode $d\ge 1$).</li>
    <li>Menyamakan konvergensi hampir pasti dari rata-rata waktu $V_j(n)/n$ dengan konvergensi distribusi $P_{ij}^{(n)}$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Sketsa bukti melalui teori pembaruan dan hukum bilangan besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami hubungan antara interval waktu antar-kunjungan yang i.i.d. dengan rasio $V_j(n)/n \to 1/m_j$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat Markov kuat menjamin panjang ekskursi antar-kunjungan ke $j$, yaitu $S_1,S_2,\dots$, bersifat i.i.d. dengan rata-rata $m_j$.</li>
    <li>Penerapan hukum bilangan besar kuat (SLLN): $\frac{T_j^{(k)}}{k}=\frac{S_1+\dots+S_k}{k}\to m_j$.</li>
    <li>Dengan menggeser indeks kunjungan bila $X_0=j$ ($T_j^{(0)}=0$), pengapitan $T_j^{(V_j(n)-1)} &lt; n \le T_j^{(V_j(n))}$ konsisten dengan $V_j(n)=\sum_{k=0}^{n-1}\mathbf{1}\{X_k=j\}$ dan menghasilkan $\frac{V_j(n)}{n}\to \frac{1}{m_j}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui sifat Markov kuat, selang waktu antar-kunjungan berurutan ke keadaan rekuren $j$ membentuk barisan peubah acak i.i.d. berata-rata $m_j$, sehingga <strong>hukum bilangan besar kuat</strong> menghasilkan $\frac{V_j(n)}{n}\to\frac{1}{m_j}$ hampir pasti (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Definisikan $T_j^{(k)}$ sebagai waktu kunjungan ke-$k$ ke keadaan $j$.</li>
    <li>Gunakan SLLN pada selisih $S_r=T_j^{(r)}-T_j^{(r-1)}$ untuk menyimpulkan $T_j^{(k)}/k\to m_j$ hampir pasti.</li>
    <li>Bagi ketidaksamaan $T_j^{(V_j(n)-1)} &lt; n \le T_j^{(V_j(n))}$ (untuk $X_0=j$ dan $T_j^{(0)}=0$, sesuai $V_j(n)=\sum_{k=0}^{n-1}\mathbf{1}\{X_k=j\}$) dengan $V_j(n)$, lalu ambil kebalikannya saat $n\to\infty$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila rantai mengunjungi $j$ setiap rata-rata $4$ langkah ($m_j=4$), dalam $4000$ langkah ia diperkirakan mengunjungi $j$ sekitar $1000$ kali ($V_j(n)/n\approx 1/4$).</li>
    <li>Latihan: mengapa sifat Markov kuat diperlukan dalam memisahkan selang ekskursi $S_r$? (jawaban: karena waktu kembali $T_j^{(r)}$ adalah waktu henti acak, bukan waktu deterministik tetap).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema pembaruan umum untuk waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara konseptual identitas $\pi_j=1/m_j$ (Bab 13) dengan hukum bilangan besar (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap selang waktu ekskursi $S_r$ berlaku i.i.d. sejak waktu $0$ padahal $X_0$ belum tentu sama dengan $j$ (perlu mengabaikan waktu awal $T_j^{(1)}$ yang berhingga).</li>
    <li>Mengira teorema ini berlaku pula untuk keadaan transien dengan $m_j$ berhingga (untuk transien $V_j(\infty)&lt;\infty$ sehingga $V_j(n)/n\to 0$).</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Teorema ergodik untuk fungsi fungsional dan rata-rata imbalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata jangka panjang biaya, imbalan, atau fungsi bounded $f(X_k)$ menggunakan sebaran stasioner $\pi$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata empiris: $\bar{f}_n=\frac{1}{n}\sum_{k=0}^{n-1} f(X_k)$.</li>
    <li>Konvergensi hampir pasti ke ekspektasi stasioner: $\bar{f}_n \to \mathbb{E}_\pi[f] = \sum_{j\in S} f(j)\pi_j$.</li>
    <li>Syarat keterintegralan mutlak: $\sum_{j\in S}|f(j)|\pi_j &lt; \infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap fungsi $f:S\to\mathbb{R}$ yang memenuhi $\sum_{j\in S}|f(j)|\pi_j&lt;\infty$ pada rantai tak tereduksi rekuren positif, berlaku <strong>rata-rata waktu sama dengan rata-rata ruang</strong>: $\lim_{n\to\infty}\frac{1}{n}\sum_{k=0}^{n-1} f(X_k)=\sum_{j\in S} f(j)\pi_j$ hampir pasti (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tentukan sebaran stasioner $\pi$ dari rantai Markov.</li>
    <li>Periksa bahwa $\sum_j |f(j)|\pi_j&lt;\infty$ (otomatis terpenuhi jika ruang keadaan terhingga).</li>
    <li>Hitung $\sum_j f(j)\pi_j$ sebagai rata-rata jangka panjang per langkah.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila biaya perawatan mesin adalah Rp100 di keadaan Baik ($\pi_1=0{,}7$) dan Rp500 di keadaan Rusak ($\pi_2=0{,}3$), maka rata-rata biaya jangka panjang per siklus adalah $100(0{,}7)+500(0{,}3)=220$ (dalam satuan yang sama).</li>
    <li>Latihan: pada rantai dengan $\pi=(0{,}2,\;0{,}5,\;0{,}3)$ dan imbalan $f=(10,4,0)$, berapakah rata-rata imbalan jangka panjang per langkah? (jawaban: $10(0{,}2)+4(0{,}5)+0(0{,}3)=4$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema batas pusat (CLT) bagi fungsional rantai Markov.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan dasar teoretis dari metode simulasi Markov Chain Monte Carlo (MCMC) yang disinggung di Bab 18 (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan rata-rata distribusi awal $\mu^{(0)}$ alih-alih sebaran stasioner $\pi$.</li>
    <li>Lupa mengecek $\sum |f(j)|\pi_j&lt;\infty$ pada rantai dengan ruang keadaan tak terhingga.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Perbedaan rantai ergodik dan rantai rekuren positif tak tereduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nuansa terminologi rantai 'ergodik' di berbagai buku teks (terutama syarat aperiodisitas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi Ross/Durrett: <em>ergodik</em> = tak tereduksi + rekuren positif + aperiodik (sehingga $P_{ij}^{(n)}\to\pi_j$).</li>
    <li>Konvensi teori ergodik murni: cukup tak tereduksi + rekuren positif untuk menjamin rata-rata Cesàro/waktu konvergen.</li>
    <li>Strategi aman: selalu tuliskan secara eksplisit apakah syarat aperiodik diasumsikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam buku teks probabilitas terapan seperti Ross, suatu keadaan disebut <strong>ergodik</strong> jika bersifat rekuren positif dan aperiodik, dan rantai disebut ergodik jika seluruh keadaannya saling berkomunikasi, rekuren positif, dan aperiodik (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Saat membaca literatur baru, periksa definisi penulis terhadap istilah 'ergodik'.</li>
    <li>Bila menuntut $\lim P_{ij}^{(n)}=\pi_j$, pastikan ketiga syarat (tak tereduksi, rekuren positif, aperiodik) terpenuhi.</li>
    <li>Bila hanya menuntut $\lim V_j(n)/n=\pi_j$, cukup pastikan tak tereduksi dan rekuren positif.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai $P=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$ memenuhi teorema ergodik rata-rata waktu ($\pi=(0{,}5,0{,}5)$), tetapi bukan rantai ergodik menurut konvensi Ross karena berperiode $2$.</li>
    <li>Latihan: apakah setiap rantai tak tereduksi terhingga selalu ergodik menurut definisi Ross? (jawaban: tidak, ia bisa periodik dengan $d\ge 2$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ergodisitas geometris seragam untuk ruang keadaan kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kerancuan terminologi antara Bab 15 (konvergensi titik) dan Bab 16 (konvergensi rata-rata waktu) (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengasumsikan definisi 'ergodik' seragam di semua sumber tanpa mengecek syarat aperiodisitas.</li>
    <li>Menyimpulkan $P_{ij}^{(n)}\to\pi_j$ hanya dari kalimat 'rantai memenuhi hukum bilangan besar'.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Perilaku jangka panjang pada kasus transien dan rekuren nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pada rantai tak tereduksi yang transien maupun rekuren nol, proporsi kunjungan ke setiap keadaan selalu menuju nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus transien: total kunjungan $V_j(\infty)&lt;\infty$ hampir pasti, sehingga $V_j(n)/n\to 0$.</li>
    <li>Kasus rekuren nol: $V_j(\infty)=\infty$ tetapi $m_j=\infty$, sehingga $V_j(n)/n\to 1/\infty=0$.</li>
    <li>Implikasi praktis: tidak ada sebaran stasioner yang memodelkan proporsi waktu menetap di suatu keadaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila suatu rantai Markov tak tereduksi bersifat <strong>transien</strong> atau <strong>rekuren nol</strong>, maka untuk setiap keadaan $j\in S$ berlaku $\lim_{n\to\infty}\frac{V_j(n)}{n}=0$ hampir pasti dan $\lim_{n\to\infty} P_{ij}^{(n)}=0$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Jika $j$ transien, gunakan $P_i(V_j(\infty)&lt;\infty)=1$ sehingga membagi bilangan berhingga oleh $n\to\infty$ langsung menghasilkan $0$.</li>
    <li>Jika $j$ rekuren nol, gunakan $m_j=\infty$ pada teorema ergodik sehingga $V_j(n)/n\to 1/\infty=0$.</li>
    <li>Simpulkan bahwa massa probabilitas jangka panjang tersebar ke tak hingga.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada random walk simetris 1D di $\mathbb{Z}$, walaupun titik $0$ dikunjungi tak hingga kali, rasio $V_0(n)/n$ meluruh menuju $0$ seorde $1/\sqrt{n}$.</li>
    <li>Latihan: pada rantai tak tereduksi di $\mathbb{Z}_{\ge 0}$ dengan $p=0{,}5$ dan $q=0{,}5$ (rekuren nol), berapakah fraksi waktu jangka panjang rantai berada di keadaan $0$? (jawaban: $0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum arcsinus atau laju pertumbuhan lokal waktu kunjungan random walk (milik Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran penuh teorema ergodik untuk ketiga jenis kelas komunikasi sebelum masuk ke pembalik waktu di Bab 17 (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $V_j(n)\to\infty$ otomatis berarti $\lim V_j(n)/n &gt; 0$.</li>
    <li>Mencoba mencari sebaran stasioner numerik pada simulasi rantai rekuren nol yang hanya tampak stabil sementara.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 17: Rantai Pembalik Waktu dan Keseimbangan Terperinci</h2></summary>

<p><strong>Catatan:</strong> Mengonstruksi rantai terbalik waktu P*, menurunkan persamaan keseimbangan terperinci, bukti menuju stasioneritas, rantai kelahiran-kematian, graf berbobot, dan nilai eigen real.</p>

  <details>
  <summary><h3>A. Definisi rantai Markov terbalik waktu (time-reversed chain)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi matriks transisi $P^*$ dari rantai yang diputar mundur dalam waktu saat berada pada sebaran stasioner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi melalui teorema Bayes: $P_{ji}^* = P_\pi(X_{n-1}=i\mid X_n=j) = \frac{\pi_i P_{ij}}{\pi_j}$.</li>
    <li>Verifikasi bahwa $P^*$ adalah matriks stokastik baris yang sah dengan $\sum_i P_{ji}^*=1$.</li>
    <li>Pelestarian sifat Markov saat waktu dibalik dan kepemilikan sebaran stasioner yang sama $\pi P^*=\pi$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk rantai Markov stasioner $(X_n)$ dengan matriks transisi $P$ dan sebaran stasioner positif $\pi$, proses yang diputar mundur juga merupakan rantai Markov dengan matriks transisi <strong>terbalik waktu</strong> $P_{ji}^* = \frac{\pi_i P_{ij}}{\pi_j}$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan sebaran stasioner $\pi$ memiliki $\pi_j&gt;0$ untuk semua $j$.</li>
    <li>Untuk setiap pasangan $(j,i)$, hitung $P_{ji}^* = \pi_i P_{ij}/\pi_j$.</li>
    <li>Verifikasi $\sum_i P_{ji}^* = \frac{1}{\pi_j}\sum_i \pi_i P_{ij} = \frac{\pi_j}{\pi_j} = 1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada siklus deterministik $1\to 2\to 3\to 1$ dengan $\pi=(1/3,1/3,1/3)$, matriks terbalik waktunya adalah siklus arah sebaliknya $1\to 3\to 2\to 1$.</li>
    <li>Latihan: apakah rantai siklus $1\to 2\to 3\to 1$ memiliki $P^*=P$? (jawaban: tidak, karena $P_{12}=1$ sedangkan $P_{12}^*=P_{21}=0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembalikan waktu pada proses difusi atau gerak Brown waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar definisi reversibilitas ($P^*=P$) dan keseimbangan terperinci pada Subbab 17B–C (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menukar indeks menjadi $\pi_j P_{ij}/\pi_i$ (rumus yang benar selalu membagi dengan $\pi_j$, bukan $\pi_i$).</li>
    <li>Menganggap $P^*$ hanya terdefinisi bila rantai bersifat reversibel.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Persamaan keseimbangan terperinci (detailed balance)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan, menafsirkan, dan memeriksa syarat keseimbangan terperinci pada setiap pasang keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk persamaan: $\pi_i P_{ij} = \pi_j P_{ji}$ untuk seluruh pasangan $(i,j)\in S\times S$.</li>
    <li>Ekuivalensi langsung dengan $P^* = P$ (rantai tak terbedakan jika filmnya diputar mundur).</li>
    <li>Makna fisik: arus probabilitas langsung dari $i$ ke $j$ sama persis dengan arus balik dari $j$ ke $i$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah distribusi probabilitas $\pi$ dan matriks transisi $P$ memenuhi <strong>persamaan keseimbangan terperinci</strong> (<em>detailed balance equations</em>) apabila $\pi_i P_{ij} = \pi_j P_{ji}$ untuk setiap pasangan keadaan $i,j\in S$ (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis persamaan $\pi_i P_{ij}=\pi_j P_{ji}$ hanya untuk pasangan $i&lt;j$ (karena untuk $i=j$ selalu identitas).</li>
    <li>Selesaikan rasio antar komponen $\pi_j/\pi_i = P_{ij}/P_{ji}$ sepanjang pohon rentang graf.</li>
    <li>Periksa apakah seluruh pasangan di luar pohon rentang juga konsisten; jika ya, normalisasi $\sum \pi_i=1$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai dua keadaan mana pun dengan $P_{12}=\alpha&gt;0$ dan $P_{21}=\beta&gt;0$, selalu berlaku $\pi_1\alpha=\pi_2\beta$, sehingga setiap rantai 2 keadaan bersifat reversibel.</li>
    <li>Latihan: pada rantai 3 keadaan dengan $P_{12}=0{,}5$ dan $P_{21}=0$, dapatkah ia bersifat reversibel terhadap suatu $\pi$ positif? (jawaban: tidak, karena $\pi_1(0{,}5)=\pi_2(0)$ memaksa $\pi_1=0$, melanggar kepositifan).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan mekanika statistik model Ising secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi metode tercepat untuk mencari sebaran stasioner rantai reversibel dibandingkan keseimbangan global (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya mengecek keseimbangan di sebagian pasangan keadaan dan melupakan siklus tertutup.</li>
    <li>Mengira setiap rantai yang punya sebaran stasioner pasti memenuhi keseimbangan terperinci.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Bukti keseimbangan terperinci mengimplikasikan stasioneritas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dalam dua baris bahwa setiap distribusi $\pi$ yang memenuhi keseimbangan terperinci otomatis merupakan sebaran stasioner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan $\pi_i P_{ij}=\pi_j P_{ji}$ terhadap seluruh indeks $i\in S$.</li>
    <li>Penggunaan sifat jumlah baris $\sum_i P_{ji}=1$.</li>
    <li>Perbedaan arah implikasi: terperinci $\Rightarrow$ global, tetapi global $\not\Rightarrow$ terperinci.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu sebaran probabilitas $\pi$ memenuhi <strong>keseimbangan terperinci</strong> $\pi_i P_{ij}=\pi_j P_{ji}$ untuk seluruh $i,j$, maka $\pi$ pasti merupakan <strong>sebaran stasioner</strong> ($\pi P=\pi$) (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Mulai dari komponen ke-$j$ hasil kali $\pi P$: $(\pi P)_j = \sum_{i\in S} \pi_i P_{ij}$.</li>
    <li>Ganti setiap suku dengan keseimbangan terperinci: $\sum_{i\in S} \pi_j P_{ji} = \pi_j \sum_{i\in S} P_{ji}$.</li>
    <li>Gunakan fakta stokastik baris $\sum_i P_{ji}=1$ untuk menyimpulkan $(\pi P)_j = \pi_j$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila sudah ditemukan $\pi$ yang memenuhi $\pi_i P_{ij}=\pi_j P_{ji}$ dan $\sum\pi_i=1$, tidak perlu lagi memeriksa keseimbangan global secara terpisah.</li>
    <li>Latihan: mengapa implikasi sebaliknya (global $\Rightarrow$ terperinci) tidak berlaku? (jawaban: contohnya siklus $1\to 2\to 3\to 1$ dengan $\pi=(1/3,1/3,1/3)$ memenuhi keseimbangan global tetapi melanggar keseimbangan terperinci).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus keseimbangan terperinci parsial pada sistem antrean khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sahihnya algoritma tebak-dan-verifikasi pada rantai kelahiran-kematian serta MCMC (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan keseimbangan terperinci sebagai syarat perlu stasioneritas pada rantai tak reversibel.</li>
    <li>Lupa menormalisasi $\sum \pi_i=1$ setelah menyelesaikan persamaan rasio $\pi_i P_{ij}=\pi_j P_{ji}$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Rantai kelahiran-kematian selalu bersifat reversibel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus tertutup sebaran stasioner bagi rantai kelahiran-kematian diskret menggunakan keseimbangan terperinci.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tridiagonal: transisi hanya ke tetangga langsung $i-1$, $i$, atau $i+1$.</li>
    <li>Peluang lahir $p_i=P_{i,i+1}$ dan peluang mati $q_i=P_{i,i-1}$.</li>
    <li>Rumus produk rekursif: $\pi_n = \pi_0 \prod_{k=0}^{n-1} \frac{p_k}{q_{k+1}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rantai <strong>kelahiran-kematian</strong> (<em>birth-death chain</em>) tak tereduksi yang bersifat rekuren positif selalu <strong>reversibel</strong>, dengan sebaran stasioner produk $\pi_n = \pi_0 \prod_{k=0}^{n-1} \frac{p_k}{q_{k+1}}$ (Durrett, 2016) [S3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Pastikan transisi hanya terjadi antara keadaan yang berdekatan ($|i-j|\le 1$).</li>
    <li>Tulis keseimbangan terperinci di antara tiap pasang $(k,k+1)$: $\pi_k p_k = \pi_{k+1} q_{k+1}$.</li>
    <li>Nyatakan seluruh $\pi_n$ dalam $\pi_0$, lalu tentukan $\pi_0 = \left(1+\sum_{n\ge 1}\prod_{k=0}^{n-1}\frac{p_k}{q_{k+1}}\right)^{-1}$ jika deret konvergen.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai dengan $S=\{0,1,2\}$, $p_0=0{,}5$, $q_1=0{,}5$, $p_1=0{,}2$, $q_2=0{,}4$, diperoleh $\pi_1=\pi_0(0{,}5/0{,}5)=\pi_0$ dan $\pi_2=\pi_1(0{,}2/0{,}4)=0{,}5\pi_0$, sehingga normalisasi $2{,}5\pi_0=1$ memberi $\pi=(0{,}4,\;0{,}4,\;0{,}2)$.</li>
    <li>Latihan: pada contoh tersebut, periksa keseimbangan terperinci di antara keadaan $1$ dan $2$! (jawaban: $\pi_1 p_1 = 0{,}4\times 0{,}2 = 0{,}08$ dan $\pi_2 q_2 = 0{,}2\times 0{,}4 = 0{,}08$, tepat sama).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rantai kelahiran-kematian waktu kontinu (antrean $M/M/s$ lengkap).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa struktur graf pohon (tanpa siklus) selalu menghasilkan rantai reversibel (Durrett, 2016) [S3].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah membalik indeks menjadi $p_{k+1}/q_k$ alih-alih $p_k/q_{k+1}$.</li>
    <li>Lupa menyertakan syarat kekonvergenan deret saat ruang keadaan tak terhingga.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Gerak acak berbobot pada graf tak berarah sebagai rantai reversibel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan sebaran stasioner gerak acak pada jaringan berbobot simetris $w_{ij}=w_{ji}$ secara langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bobot sisi $w_{ij}=w_{ji}\ge 0$ dan kapasitas simpul $W_i=\sum_j w_{ij}$.</li>
    <li>Peluang transisi $P_{ij}=w_{ij}/W_i$.</li>
    <li>Sebaran stasioner eksplisit $\pi_i = \frac{W_i}{\sum_{k\in S} W_k}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk gerak acak pada graf terhubung dengan bobot sisi simetris $w_{ij}=w_{ji}\ge 0$, rantai selalu bersifat <strong>reversibel</strong> dengan sebaran stasioner $\pi_i = \frac{W_i}{W}$, di mana $W_i=\sum_j w_{ij}$ dan $W=\sum_k W_k$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Jumlahkan bobot seluruh sisi yang terhubung ke tiap simpul $i$ untuk memperoleh $W_i$.</li>
    <li>Jumlahkan semua $W_i$ untuk memperoleh total kapasitas $W$.</li>
    <li>Tetapkan $\pi_i=W_i/W$ dan periksa $\pi_i P_{ij} = \frac{W_i}{W}\frac{w_{ij}}{W_i} = \frac{w_{ij}}{W} = \frac{w_{ji}}{W} = \pi_j P_{ji}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada graf tak berbobot ($w_{ij}\in\{0,1\}$), $W_i=d(i)$ (derajat simpul) dan $W=2|E|$, sehingga $\pi_i=\frac{d(i)}{2|E|}$.</li>
    <li>Latihan: pada graf bintang $K_{1,4}$ ($1$ pusat berderajat $4$ dan $4$ daun berderajat $1$), berapakah peluang stasioner berada di titik pusat? (jawaban: $W=4+1+1+1+1=8$, sehingga $\pi_{\text{pusat}}=4/8=0{,}5$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analogi jaringan resistor listrik (hukum Ohm dan Kirchhoff) secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengeneralisasi gerak acak graf reguler Bab 14E ke jaringan berbobot umum (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa sisi tak berarah menyumbang pada $W_i$ dan $W_j$ sekaligus sehingga totalnya dua kali jumlah bobot sisi.</li>
    <li>Mengira titik daun pada graf tak berbobot memiliki peluang stasioner sama dengan titik pusat.</li>
  </ul>
  </details>

  <details>
  <summary><h3>F. Sifat spektral matriks transisi reversibel (nilai eigen real)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap rantai Markov reversibel terhingga hanya memiliki nilai eigen bernilai real.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetrisasi matriks: $S = D^{1/2} P D^{-1/2}$ dengan $D=\mathrm{diag}(\pi_1,\dots,\pi_N)$.</li>
    <li>Bukti $S^T = S$ menggunakan $\pi_i P_{ij}=\pi_j P_{ji}$.</li>
    <li>Konsekuensi: $P$ serupa dengan matriks simetris real $S$, sehingga seluruh nilai eigen $P$ real dan terletak di $[-1,1]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika rantai Markov berkeadaan terhingga bersifat <strong>reversibel</strong> terhadap $\pi$ positif, maka matriks $S=D^{1/2}PD^{-1/2}$ bersifat simetris real; akibatnya seluruh <strong>nilai eigen</strong> dari $P$ adalah bilangan real pada selang $[-1,1]$ (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Bentuk matriks diagonal $D^{1/2}=\mathrm{diag}(\sqrt{\pi_1},\dots,\sqrt{\pi_N})$.</li>
    <li>Hitung entri $S_{ij}=\sqrt{\pi_i} P_{ij} / \sqrt{\pi_j}$.</li>
    <li>Substitusi $\pi_i P_{ij}=\pi_j P_{ji}$ untuk membuktikan $S_{ij}=S_{ji}$, lalu terapkan teorema spektral matriks simetris real.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: rantai siklus 3 keadaan $1\to 2\to 3\to 1$ memiliki nilai eigen kompleks $e^{\pm 2\pi i/3}$, yang langsung membuktikan rantai tersebut tidak mungkin reversibel.</li>
    <li>Latihan: jika suatu matriks transisi $P$ memiliki nilai eigen kompleks tak real, apakah $P$ dapat bersifat reversibel? (jawaban: tidak mungkin, karena seluruh nilai eigen matriks reversibel wajib real).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas Cheeger bagi celah spektral rantai reversibel secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan nilai eigen kedua pada Bab 15E dan membuka kriteria siklus Kolmogorov di Bab 18 (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira setiap matriks dengan seluruh nilai eigen real otomatis reversibel (simetrisasi spektral adalah syarat perlu, bukan syarat cukup umum).</li>
    <li>Salah menulis urutan perkalian $D^{-1/2}PD^{1/2}$ tanpa menyesuaikan sisi kiri/kanan.</li>
  </ul>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kriteria Kolmogorov, Aplikasi, dan Peta Jalan</h2></summary>

<p><strong>Catatan:</strong> Menguji reversibilitas dengan kriteria siklus Kolmogorov, memperkenalkan Metropolis-Hastings, model Ehrenfest, intuisi PageRank, dan sintesis alur kerja klasifikasi rantai Markov.</p>

  <details>
  <summary><h3>A. Kriteria siklus Kolmogorov untuk reversibilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu rantai Markov bersifat reversibel tanpa harus mencari sebaran stasioner $\pi$ terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat hasil kali sepanjang siklus tertutup: $P_{i_1 i_2}P_{i_2 i_3}\cdots P_{i_k i_1} = P_{i_1 i_k}\cdots P_{i_3 i_2}P_{i_2 i_1}$.</li>
    <li>Pengujian struktur nol simetris: $P_{ij}&gt;0 \iff P_{ji}&gt;0$.</li>
    <li>Keunggulan praktis: hanya perlu menguji siklus dasar pada graf keadaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Kriteria Kolmogorov</strong> menyatakan bahwa rantai Markov tak tereduksi rekuren positif bersifat <strong>reversibel</strong> jika dan hanya jika untuk setiap siklus tertutup $(i_1,i_2,\dots,i_k,i_1)$, hasil kali peluang transisi searah sama dengan hasil kali arah sebaliknya (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Periksa terlebih dahulu apakah dukungan transisi simetris: setiap kali $P_{ij}&gt;0$ harus pula $P_{ji}&gt;0$.</li>
    <li>Identifikasi seluruh siklus dasar berpanjang $\ge 3$ pada graf tak berarah rantai.</li>
    <li>Bandingkan hasil kali searah jarum jam dan berlawanan arah jarum jam pada tiap siklus dasar; jika semuanya sama, rantai reversibel.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada segitiga $1-2-3$ dengan $P_{12}=0{,}5$, $P_{23}=0{,}5$, $P_{31}=0{,}5$ dan arah sebaliknya $P_{13}=0{,}2$, $P_{32}=0{,}2$, $P_{21}=0{,}2$, hasil kali searah $0{,}125\neq 0{,}008$, sehingga tidak reversibel.</li>
    <li>Latihan: mengapa siklus berpanjang $2$ ($i\to j\to i$) tidak perlu diuji dalam kriteria Kolmogorov? (jawaban: karena hasil kali kedua arah sama-sama $P_{ij}P_{ji}$, sehingga selalu otomatis terpenuhi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumuman kriteria Kolmogorov untuk proses lompatan waktu kontinu secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis reversibilitas Bab 17 dengan uji geometris bebas-$\pi$ (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengecek siklus berpanjang $4$ atau lebih setelah segitiga lolos uji.</li>
    <li>Mengira hasil kali nol di kedua arah otomatis membuktikan reversibilitas padahal salah satu sisi memiliki $P_{ij}&gt;0$ dan $P_{ji}=0$.</li>
  </ul>
  </details>

  <details>
  <summary><h3>B. Aplikasi reversibilitas: gagasan algoritma Metropolis-Hastings</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana keseimbangan terperinci digunakan untuk merancang rantai Markov yang memiliki sebaran stasioner sasaran $\pi$ tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah terbalik (<em>inverse problem</em>): diberikan $\pi$, bangun $P$ sehingga $\pi$ menjadi sebaran stasioner.</li>
    <li>Penggunaan matriks usulan $Q$ dan peluang terima $\alpha(i,j)=\min\left(1,\frac{\pi_j Q_{ji}}{\pi_i Q_{ij}}\right)$.</li>
    <li>Bukti langsung bahwa $P_{ij}=Q_{ij}\alpha(i,j)$ ($i\neq j$) memenuhi keseimbangan terperinci $\pi_i P_{ij}=\pi_j P_{ji}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada algoritma <strong>Metropolis-Hastings</strong>, untuk menarget sebaran probabilitas $\pi$ tertentu menggunakan matriks usulan $Q$, peluang menerima perpindahan dari $i$ ke $j$ ditetapkan $\alpha(i,j)=\min\left(1,\frac{\pi_j Q_{ji}}{\pi_i Q_{ij}}\right)$ sehingga <strong>keseimbangan terperinci</strong> otomatis terpenuhi (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ajukan kandidat keadaan baru $j$ dari keadaan kini $i$ dengan peluang $Q_{ij}$.</li>
    <li>Hitung rasio $r = \frac{\pi_j Q_{ji}}{\pi_i Q_{ij}}$ (perhatikan konstanta normalisasi $\pi$ saling meniadakan).</li>
    <li>Pindah ke $j$ dengan peluang $\min(1,r)$, atau tetap di $i$ dengan peluang sisanya.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila usulan $Q$ simetris ($Q_{ij}=Q_{ji}$), maka peluang terima menyederhana menjadi aturan Metropolis $\alpha(i,j)=\min(1,\pi_j/\pi_i)$.</li>
    <li>Latihan: mengapa algoritma Metropolis-Hastings tidak memerlukan nilai konstanta normalisasi $Z$ dari $\pi(i)=\tilde{\pi}(i)/Z$? (jawaban: karena dalam rasio $\pi_j/\pi_i$, faktor $Z$ saling membagi habis).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian diagnostik konvergensi MCMC atau pemrograman simulasi komputasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan modern terbesar dari keseimbangan terperinci (Bab 17) dan teorema ergodik (Bab 16) (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira langkah penolakan ('tetap di $i$') boleh dibuang dari sampel rantai (membuangnya merusak distribusi stasioner $\pi$).</li>
    <li>Lupa faktor $Q_{ji}/Q_{ij}$ ketika distribusi usulan tidak simetris.</li>
  </ul>
  </details>

  <details>
  <summary><h3>C. Aplikasi terapan: model Ehrenfest dan difusi reversibel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kriteria keseimbangan terperinci dan distribusi binomial stasioner pada model klasik difusi gas Ehrenfest.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deskripsi model: $N$ partikel terbagi dalam dua kotak; tiap langkah pilih 1 partikel secara seragam lalu pindahkan ke kotak lain.</li>
    <li>Peluang transisi: $P_{k,k+1}=\frac{N-k}{N}$ dan $P_{k,k-1}=\frac{k}{N}$.</li>
    <li>Penurunan sebaran stasioner binomial $\pi_k=\binom{N}{k}2^{-N}$ menggunakan keseimbangan terperinci.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><strong>Model Ehrenfest</strong> dengan $N$ partikel merupakan rantai kelahiran-kematian reversibel yang memiliki sebaran stasioner binomial simetris $\pi_k=\binom{N}{k}\left(\frac{1}{2}\right)^N$ dan berperiode $d=2$ (Ross, 2023) [S2].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Tulis persamaan keseimbangan terperinci $\pi_k \frac{N-k}{N} = \pi_{k+1} \frac{k+1}{N}$.</li>
    <li>Induksikan $\pi_k = \frac{N(N-1)\cdots(N-k+1)}{k!}\pi_0 = \binom{N}{k}\pi_0$.</li>
    <li>Gunakan identitas binomial $\sum_{k=0}^N \binom{N}{k}=2^N$ sehingga $\pi_0=2^{-N}$.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $N=4$ partikel, sebaran stasionernya adalah $\pi=\left(\frac{1}{16},\frac{4}{16},\frac{6}{16},\frac{4}{16},\frac{1}{16}\right)$.</li>
    <li>Latihan: berapakah waktu kembali rata-rata ke keadaan semua partikel berada di kotak pertama ($k=N$) untuk $N=4$? (jawaban: $m_4=1/\pi_4=16$ langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas versi waktu kontinu atau batas difusi Ornstein-Uhlenbeck.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan analisis periodisitas (Bab 7), identitas $m_i=1/\pi_i$ (Bab 13), dan reversibilitas kelahiran-kematian (Bab 17D) (Ross, 2023) [S2].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira $P^n$ konvergen biasa pada model Ehrenfest murni (sebenarnya berperiode $d=2$ karena paritas $k$ selalu berganti tiap langkah).</li>
    <li>Lupa bahwa keadaan ekstrem $k=0$ dan $k=N$ sangat jarang dikunjungi saat $N$ besar ($m_0=2^N$).</li>
  </ul>
  </details>

  <details>
  <summary><h3>D. Aplikasi jaringan dan pemeringkatan: intuisi PageRank</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan mekanisme peredaman (teleportasi) dalam PageRank sebagai cara memaksa rantai menjadi tak tereduksi dan aperiodik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah graf web mentah: simpul buntu (<em>dangling nodes</em>) dan kelas tertutup terisolasi (<em>spider traps</em>).</li>
    <li>Modifikasi matriks Google: $G = \alpha \tilde{P} + (1-\alpha)\frac{1}{N}\mathbf{1}\mathbf{1}^T$ dengan $\alpha\in(0,1)$.</li>
    <li>Jaminan seluruh entri $G_{ij}&gt;0$: otomatis tak tereduksi, aperiodik, dan memiliki sebaran stasioner tunggal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modifikasi teleportasi PageRank $G=\alpha\tilde{P}+(1-\alpha)\frac{1}{N}\mathbf{1}\mathbf{1}^T$ ($\alpha\in(0,1)$) menjamin seluruh entri <strong>positif ketat</strong> ($G_{ij}&gt;0$), sehingga rantai pasti tak tereduksi, aperiodik, dan konvergen secara eksponensial ke sebaran stasioner tunggal (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Ganti baris nol pada simpul buntu dengan distribusi seragam $1/N$ untuk membentuk matriks stokastik baris $\tilde{P}$.</li>
    <li>Campurkan dengan matriks seragam menggunakan faktor peredam $\alpha$ (lazimnya $\alpha\approx 0{,}85$).</li>
    <li>Terapkan teorema konvergensi Bab 15 untuk memastikan iterasi $\mu^{(n)}=\mu^{(0)}G^n$ konvergen ke vektor PageRank unik.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $\alpha=0{,}85$ dan $N=10$, maka setiap entri $G_{ij}$ sekurang-kurangnya $0{,}15/10=0{,}015&gt;0$.</li>
    <li>Latihan: syarat rantai Markov apa saja yang langsung dipenuhi begitu semua entri $G_{ij}&gt;0$? (jawaban: tak tereduksi, aperiodik karena $G_{ii}&gt;0$, serta rekuren positif karena terhingga).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi komputasi sparse matrix pada skala miliaran halaman web.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan sintesis praktis seluruh konsep buku: klasifikasi, penyerapan, aperiodisitas, dan konvergensi stasioner (Levin &amp; Peres, 2017) [S4].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira vektor PageRank bersifat reversibel (umumnya tidak reversibel karena graf web berarah).</li>
    <li>Menetapkan $\alpha=1$ tanpa menyadari perangkap kelas tertutup menghancurkan ketunggalan sebaran stasioner.</li>
  </ul>
  </details>

  <details>
  <summary><h3>E. Sintesis klasifikasi menyeluruh dan peta jalan lanjutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur keputusan lengkap dari matriks transisi mentah hingga penentuan perilaku jangka panjang serta menghubungkannya dengan buku seri berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur audit 5 langkah: identifikasi kelas &rarr; uji ketertutupan &rarr; uji rekurensi &rarr; uji periode &rarr; pilih alat hitung (fundamental $N$ vs. stasioner $\pi$).</li>
    <li>Ringkasan batas cakupan: dasar rantai Markov (Buku 23), random walk (Buku 25), proses stasioner umum (Buku 33).</li>
    <li>Topik lanjutan yang siap dipelajari: rantai Markov waktu kontinu, teori antrean, dan MCMC lanjutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis menyeluruh suatu rantai Markov diskret memadukan dekomposisi kelas ($S=T\cup R_1\cup\dots$), alat transien ($N,B,\mathbf{t}$), serta alat asimtotik ($\pi, m_i, P^n, P^*$) ke dalam satu alur kerja sistematis (Norris, 1998) [S1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol>
    <li>Langkah 1: Gambar graf berarah dan partisi ruang keadaan menjadi kelas komunikasi.</li>
    <li>Langkah 2: Pisahkan keadaan transien $T$ dari kelas-kelas rekuren tertutup $R_k$, lalu tentukan periode tiap kelas.</li>
    <li>Langkah 3: Gunakan matriks fundamental $N$ untuk menjawab pertanyaan transien/penyerapan, dan gunakan keseimbangan global/terperinci untuk menjawab pertanyaan stasioner dan limit.</li>
  </ol>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada rantai dengan $1$ keadaan transien yang dapat masuk ke kelas rekuren $\{2,3\}$ (aperiodik), gunakan $t_1$ untuk lama menetap di $\{1\}$ dan $\pi$ pada $\{2,3\}$ untuk proporsi jangka panjang.</li>
    <li>Latihan: buku manakah dalam seri Probabilitas yang membahas random walk tak terbatas dan proses stasioner umum? (jawaban: random walk dibahas di Buku 25, sedangkan proses stasioner umum dibahas di Buku 33).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas materi pengantar Buku 23, random walk Buku 25, maupun proses stasioner umum Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 18 bab Buku 24 dan menautkan kembali ke peta seri Probabilitas (Norris, 1998) [S1].</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menyelesaikan $\pi=\pi P$ tanpa terlebih dahulu memisahkan kelas komunikasi dan keadaan transien.</li>
    <li>Menerapkan teorema konvergensi titik tanpa memeriksa syarat aperiodisitas dan rekurensi positif.</li>
  </ul>
  </details>

</details>
<h2>Referensi</h2>
<ol>
  <li>[S1] Norris, J. R. (1998). <em>Markov Chains</em> (Cambridge Series in Statistical and Probabilistic Mathematics, No. 2). Cambridge University Press. Paperback ISBN-13: 978-0-521-63396-3 (eBook 2013: 978-1-107-29920-7). URL: <a href="https://www.cambridge.org/gb/universitypress/subjects/statistics-probability/applied-probability-and-stochastic-networks/markov-chains">https://www.cambridge.org/gb/universitypress/subjects/statistics-probability/applied-probability-and-stochastic-networks/markov-chains</a> (diakses 2026-12-21).</li>
  <li>[S2] Ross, S. M. (2023). <em>Introduction to Probability Models</em> (13th ed.). Academic Press / Elsevier. Paperback ISBN-13: 978-0-443-18761-2 (eBook: 978-0-443-18760-5). URL: <a href="https://shop.elsevier.com/books/introduction-to-probability-models/ross/978-0-443-18761-2">https://shop.elsevier.com/books/introduction-to-probability-models/ross/978-0-443-18761-2</a> (diakses 2026-12-21).</li>
  <li>[S3] Durrett, R. (2016). <em>Essentials of Stochastic Processes</em> (3rd ed.). Springer. Print ISBN-13: 978-3-319-45613-3 (eText: 978-3-319-45614-0). URL: <a href="https://www.vitalsource.com/products/essentials-of-stochastic-processes-richard-durrett-v9783319456140">https://www.vitalsource.com/products/essentials-of-stochastic-processes-richard-durrett-v9783319456140</a> (diakses 2026-12-21).</li>
  <li>[S4] Levin, D. A., &amp; Peres, Y. (2017). <em>Markov Chains and Mixing Times</em> (2nd ed., with contributions by E. L. Wilmer). American Mathematical Society. ISBN-13: 978-1-4704-2962-1. URL: <a href="https://pages.uoregon.edu/dlevin/MARKOV/">https://pages.uoregon.edu/dlevin/MARKOV/</a> (diakses 2026-12-21).</li>
</ol>
