<h1>Contoh Berlawanan, Analisis Kasus, dan Pembuktian Konstruktif</h1>
<h2>Daftar Bab Buku 17</h2>
<p><strong>Batas Cakupan:</strong> Buku <em>Contoh Berlawanan, Analisis Kasus, dan Pembuktian Konstruktif</em> membahas tiga metode kunci pembuktian matematis: penyangkalan klaim universal lewat contoh berlawanan, pembuktian per kasus yang lengkap dan saling lepas, serta pembuktian eksistensi melalui konstruksi eksplisit (rumus maupun algoritme berhingga). Pembuktian kontradiksi menjadi milik Buku 16, bahasa penulisan bukti menjadi milik Buku 14, sedangkan enumerasi setengah jalan ditegaskan keliru pada buku ini.</p>
<p><strong>Konvensi Notasi &amp; Sumber Utama:</strong> Variabel bilangan bulat menggunakan $n, k, m \in \mathbb{Z}$; bilangan real $x, y \in \mathbb{R}$; kuantor $\forall, \exists$; pembagian bersisa ditulis $n = qm + r$. Rujukan utama: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>, <a href="https://philomatica.org/wp-content/uploads/2013/01/Bloch20001.pdf">Bloch (2011)</a>, <a href="https://users.metu.edu.tr/serge/courses/111-2011/textbook-math111.pdf">Velleman (2019)</a>, dan <a href="https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf">Rosen (2019)</a>.</p>
<details>
<summary><h2>Bab 1: Prinsip contoh berlawanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menggugurkan klaim universal dengan satu kasus yang memenuhi hipotesis, tetapi tidak memenuhi kesimpulan. Pembahasan berfokus pada struktur logis, contoh bilangan, dan pemeriksaan substitusi, bukan pada pembuktian teorema umum. Rujukan utama: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Mengapa satu contoh penyangkal menggugurkan pernyataan universal</h3></summary>
<p><strong>Brief:</strong> Subbab ini menjelaskan kekuatan satu kasus gagal terhadap klaim yang menyatakan sesuatu berlaku untuk semua objek dalam suatu himpunan. Pembaca membedakan klaim universal dari klaim yang hanya berlaku pada sebagian objek, lalu menguji klaim melalui contoh konkret.</p>
<h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa satu objek yang memenuhi hipotesis tetapi gagal memenuhi kesimpulan cukup untuk menolak pernyataan universal.</p>
<h4>Poin bahasan</h4><ul><li>Makna “untuk setiap” dalam pernyataan matematika.</li><li>Perbedaan antara membuktikan klaim universal dan menggugurkannya.</li><li>Peran himpunan domain dalam menentukan objek yang boleh diuji.</li><li>Hubungan contoh penyangkal dengan bentuk logis implikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan universal berbentuk $\forall x\in S,\ P(x)$ menyatakan bahwa setiap anggota $S$ memenuhi $P$. Contoh penyangkal adalah suatu $a\in S$ yang membuat $P(a)$ salah; satu saja sudah cukup untuk menolak klaim tersebut (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji klaim $\forall x\in S,\ P(x)$, pilih calon $a$, pastikan $a\in S$, lalu hitung atau telaah $P(a)$. Jika $P(a)$ salah, klaim gugur; jika benar, hasil itu hanya menguji satu kasus dan belum membuktikan klaim.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “setiap bilangan bulat ganjil memiliki kuadrat ganjil” tidak gugur pada $a=3$, sebab $3^2=9$ ganjil. Sebaliknya, klaim “setiap bilangan bulat memiliki kuadrat lebih besar daripada bilangannya” gugur pada $a=0$, sebab $0^2=0$ dan $0>0$ salah. Latihan: uji klaim “untuk setiap bilangan bulat $n$, $n^2\ge n$” dengan mencoba $n=-1$; tuliskan nilai kedua ruas dan putuskan apakah klaim gugur.</p>
<h4>Batas Cakupan</h4><p>Subbab ini belum membahas cara menemukan calon penyangkal secara sistematis; pencarian contoh aljabar dibahas pada subbab E.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah memahami bilangan dan kuantor “setiap”; gagasan ini menjadi dasar analisis polinomial pada subbab B (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menganggap beberapa contoh yang berhasil membuktikan klaim universal, padahal semuanya hanya memeriksa kasus-kasus terbatas.</p>
</details>
<details>
<summary><h3>B. Contoh berlawanan klasik pada dugaan bilangan prima (mis. polinomial Euler n² + n + 41)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memakai polinomial $n^2+n+41$ untuk menunjukkan bahwa pola yang tampak meyakinkan pada banyak nilai awal tidak menjamin hasil berlaku selamanya. Contoh dihitung secara eksplisit agar batas dugaan dan domain variabel terlihat jelas.</p>
<h4>Tujuan</h4><p>Pembaca dapat menemukan dan memverifikasi nilai bilangan bulat yang membuat $n^2+n+41$ bukan bilangan prima.</p>
<h4>Poin bahasan</h4><ul><li>Pengamatan nilai polinomial pada beberapa masukan awal.</li><li>Perbedaan antara pola numerik dan bukti universal.</li><li>Penggunaan faktor untuk menunjukkan suatu bilangan komposit.</li><li>Pentingnya mencatat domain $n$ yang diuji.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan prima adalah bilangan bulat positif lebih dari $1$ yang hanya memiliki faktor positif $1$ dan dirinya sendiri. Polinomial $E(n)=n^2+n+41$ menghasilkan bilangan prima untuk $n=0,1,\ldots,39$, tetapi fakta terbatas itu tidak menyatakan bahwa hasilnya prima untuk semua bilangan bulat $n$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menolak dugaan “$E(n)$ prima untuk setiap bilangan bulat $n\ge0$”, pilih masukan yang membuat faktorisasi terlihat. Substitusikan $n=40$: $E(40)=40^2+40+41=1600+40+41=1681=41^2$, sehingga nilainya komposit.</p>
<h4>Contoh &amp; latihan</h4><p>Nilai $n=40$ memenuhi syarat $n\ge0$, tetapi $E(40)=1681$ memiliki faktor $41$ selain $1$ dan $1681$; jadi nilai ini menjadi contoh penyangkal. Latihan: hitung $E(41)$ dan faktorkan hasilnya; tunjukkan bahwa faktor yang diperoleh membuktikan hasil tersebut bukan prima.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membuktikan bahwa semua nilai pada rentang $0\le n\le39$ menghasilkan bilangan prima atau menyelidiki distribusi bilangan prima.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah operasi kuadrat dan faktorisasi bilangan; contoh ini menerapkan prinsip penyangkal pada klaim universal dari subbab A (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa polinomial selalu menghasilkan bilangan prima hanya karena banyak nilai awalnya prima, atau menyebut $1681$ prima tanpa menguji faktornya.</p>
</details>
<details>
<summary><h3>C. Syarat sah sebuah contoh berlawanan: memenuhi hipotesis, menyangkal kesimpulan</h3></summary>
<p><strong>Brief:</strong> Contoh penyangkal harus tepat mengenai objek yang dicakup oleh pernyataan dan membuat kesimpulannya gagal. Subbab ini menuntun pembaca memeriksa kedua syarat tersebut secara terpisah sebelum menerima suatu contoh sebagai sanggahan yang sah.</p>
<h4>Tujuan</h4><p>Pembaca dapat memeriksa calon contoh penyangkal dengan mencocokkan domain, hipotesis, dan kesimpulan suatu implikasi.</p>
<h4>Poin bahasan</h4><ul><li>Menentukan batas domain dan syarat awal yang dinyatakan.</li><li>Memastikan calon objek memenuhi semua hipotesis.</li><li>Memastikan kesimpulan benar-benar salah pada objek tersebut.</li><li>Membedakan contoh yang tidak relevan dari contoh penyangkal yang sah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk klaim “setiap $x$ yang memenuhi $P(x)$ juga memenuhi $Q(x)$”, calon $a$ sah sebagai contoh penyangkal hanya jika $P(a)$ benar dan $Q(a)$ salah. Jika $P(a)$ salah, kasus itu tidak menguji implikasi pada bagian yang dimaksud (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Catat klaim sebagai $\forall x\in S,\ P(x)\to Q(x)$. Periksa secara berurutan apakah $a\in S$, apakah $P(a)$ benar, dan apakah $Q(a)$ salah; hanya pola benar–benar–salah pada tiga pemeriksaan tersebut yang mengesahkan penyangkal.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “untuk setiap bilangan bulat $n$, jika $n$ ganjil maka $n^2$ genap” gugur pada $n=1$: $1$ bilangan bulat dan ganjil, sedangkan $1^2=1$ tidak genap. Sebaliknya, $n=2$ bukan penyangkal yang sah, sebab hipotesis “$n$ ganjil” tidak terpenuhi. Latihan: periksa klaim “untuk setiap bilangan bulat $n$, jika $n$ kelipatan $4$ maka $n^2$ kelipatan $8$”; uji calon $n=2$ dan $n=4$, lalu tentukan mana yang dapat menjadi penyangkal.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pemeriksaan pada klaim berbentuk hipotesis-kesimpulan dan tidak membahas strategi pembuktian langsung secara lengkap.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah memahami implikasi; pemeriksaan tiga syarat ini akan ditulis dalam bentuk kuantor pada subbab D (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Mengajukan objek yang tidak memenuhi hipotesis sebagai penyangkal, meskipun kesimpulannya tampak salah pada objek tersebut.</p>
</details>
<details>
<summary><h3>D. Struktur logis penyangkalan ∀x(P(x) → Q(x)) menjadi ∃x(P(x) ∧ ¬Q(x))</h3></summary>
<p><strong>Brief:</strong> Subbab ini menurunkan bentuk logis negasi klaim universal bersyarat. Bentuk tersebut menjelaskan secara ringkas mengapa satu objek yang memenuhi hipotesis dan menolak kesimpulan sudah cukup untuk membantah seluruh klaim.</p>
<h4>Tujuan</h4><p>Pembaca dapat menegasikan $\forall x\in S\,(P(x)\to Q(x))$ dan menjelaskan arti setiap komponennya.</p>
<h4>Poin bahasan</h4><ul><li>Negasi kuantor universal menjadi kuantor eksistensial.</li><li>Negasi implikasi menjadi konjungsi hipotesis dan negasi kesimpulan.</li><li>Makna domain $S$ dalam pernyataan dan negasinya.</li><li>Penerjemahan bentuk simbolik ke kalimat bahasa Indonesia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Negasi dari “untuk setiap $x$ dalam $S$, jika $P(x)$ maka $Q(x)$” ialah “ada $x$ dalam $S$ sehingga $P(x)$ benar dan $Q(x)$ salah”: $\neg\forall x\in S(P(x)\to Q(x))\equiv\exists x\in S(P(x)\land\neg Q(x))$. Kesetaraan ini mengikuti aturan $\neg(A\to B)\equiv A\land\neg B$ (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Negasikan klaim dengan membalik $\forall$ menjadi $\exists$, mempertahankan domain, lalu ubah $P(x)\to Q(x)$ menjadi $P(x)\land\neg Q(x)$. Setelah itu, cari satu saksi $a$ yang membuat kedua bagian konjungsi benar.</p>
<h4>Contoh &amp; latihan</h4><p>Negasi dari “untuk setiap bilangan bulat $n$, jika $n$ genap maka $n^2$ genap” ialah “ada bilangan bulat $n$ yang genap dan kuadratnya tidak genap”. Untuk klaim ini, pencarian penyangkal gagal karena jika $n=2k$, maka $n^2=4k^2=2(2k^2)$ genap. Latihan: tulis negasi klaim “untuk setiap bilangan bulat $x$, jika $x&gt;3$ maka $x^2&gt;9$” dalam bentuk simbolik dan kalimat; tentukan apakah $x=4$ menjadi saksi bagi negasinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas negasi satu bentuk kuantor universal bersyarat dan tidak menguraikan negasi pernyataan berkuantor bertingkat.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah mengenali kuantor dan implikasi; penerapan simbolik ini mendasari pemeriksaan hipotesis dan kesimpulan pada subbab C (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Menegasikan klaim menjadi $\exists x(\neg P(x)\land Q(x))$, padahal bentuk itu tidak menyatakan adanya kasus yang memenuhi hipotesis tetapi gagal pada kesimpulan.</p>
</details>
<details>
<summary><h3>E. Latihan mencari contoh penyangkal untuk klaim aljabar dasar</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pencarian penyangkal dengan memperhatikan domain dan bentuk aljabar klaim. Strategi yang digunakan meliputi mencoba nilai batas, bilangan negatif, nol, dan nilai kecil yang memudahkan pemeriksaan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menemukan atau menolak calon penyangkal bagi sedikitnya dua klaim aljabar dasar dengan menunjukkan substitusi yang relevan.</p>
<h4>Poin bahasan</h4><ul><li>Membaca dengan teliti domain variabel.</li><li>Menguji nilai nol, satu, bilangan negatif, dan nilai batas.</li><li>Menggunakan identitas atau pemfaktoran untuk memeriksa hasil.</li><li>Mencatat hasil pemeriksaan tanpa menganggap beberapa kasus sebagai bukti umum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klaim aljabar universal seperti $\forall x\in\mathbb{R},\ R(x)$ diuji dengan mencari $a\in\mathbb{R}$ sehingga $R(a)$ salah. Nilai yang dicoba harus berasal dari domain yang dinyatakan; hasil pada bilangan bulat, misalnya, tidak otomatis berlaku untuk semua bilangan real (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis ulang klaim dengan jelas, pilih nilai sederhana yang sesuai domain, lalu substitusikan ke kedua ruas atau ke predikatnya. Jika bentuk yang dituntut tidak terpenuhi, sajikan nilai, perhitungan, dan alasan bahwa nilai itu berada dalam domain.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “untuk setiap bilangan real $x$, $(x+1)^2=x^2+1$” gugur pada $x=1$: ruas kiri $=(1+1)^2=4$, sedangkan ruas kanan $=1^2+1=2$, sehingga keduanya tidak sama. Latihan 1: uji klaim “untuk semua bilangan bulat $n$, $n^2\ge0$” pada $n=-3$ dan nyatakan apakah nilai itu penyangkal. Latihan 2: cari satu bilangan bulat yang menggugurkan klaim “untuk setiap $n$, $n^2&gt;n$”; tunjukkan substitusi dan perbandingan kedua ruas.</p>
<h4>Batas Cakupan</h4><p>Latihan dibatasi pada ekspresi dan pertidaksamaan dasar, bukan persamaan fungsional, polinomial tingkat tinggi, atau klaim yang memerlukan pencarian sistematis lanjut.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah substitusi dan operasi aljabar; latihan menerapkan syarat sah penyangkal pada subbab C dan menggunakan bentuk logis subbab D (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Mengubah tanda atau urutan operasi saat substitusi sehingga nilai yang dilaporkan tidak sesuai dengan ekspresi semula.</p>
</details>
<details>
<summary><h3>F. Verifikasi ulang setiap langkah substitusi pada contoh berlawanan</h3></summary>
<p><strong>Brief:</strong> Penyangkal hanya meyakinkan jika perhitungan, domain, dan kesimpulan logisnya dapat diperiksa. Subbab ini menyajikan daftar pemeriksaan singkat untuk menghindari kekeliruan hitung, salah salin, dan klaim faktor yang belum dibuktikan.</p>
<h4>Tujuan</h4><p>Pembaca dapat mendokumentasikan pemeriksaan penyangkal dengan memverifikasi domain, substitusi, hasil hitung, dan alasan kesimpulan gagal.</p>
<h4>Poin bahasan</h4><ul><li>Mencocokkan kembali nilai yang dipilih dengan domain dan hipotesis.</li><li>Menyalin ekspresi tanpa mengubah tanda kurung atau pangkat.</li><li>Menghitung hasil secara bertahap dan memeriksa faktorisasi.</li><li>Menyatakan secara eksplisit bagian kesimpulan yang gagal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Verifikasi penyangkal adalah pemeriksaan bahwa saksi $a$ benar-benar memenuhi $P(a)$ dan membuat $\neg Q(a)$ benar. Untuk bilangan komposit, faktorisasi $N=rs$ dengan $1&lt;r&lt;N$ dan $1&lt;s&lt;N$ cukup menunjukkan bahwa $N$ bukan prima (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan empat langkah: tulis domain dan saksi; substitusikan saksi ke ekspresi asal; hitung dengan urutan operasi yang benar; lalu cocokkan hasil dengan definisi atau kesimpulan yang hendak disangkal. Jika menyatakan komposit, tunjukkan faktor nontrivialnya.</p>
<h4>Contoh &amp; latihan</h4><p>Verifikasi $E(40)$: domain dugaan mencakup $40$ karena $40\ge0$; substitusi memberi $40^2+40+41$; hitung bertahap $40^2=1600$, lalu $1600+40+41=1681$; akhirnya $1681=41\cdot41$ dengan $1&lt;41&lt;1681$, sehingga hasilnya bukan prima. Latihan: periksa klaim “setiap bilangan bulat ganjil memiliki kuadrat genap” menggunakan $n=3$; tulis domain, nilai substitusi, hasil kuadrat, dan satu kalimat yang menyatakan bagian klaim yang gagal.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa kebenaran satu penyangkal yang sudah ditemukan dan tidak menjamin bahwa strategi coba-coba akan selalu menemukannya.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah aritmetika bilangan dan struktur implikasi; daftar pemeriksaan ini merangkum penerapan subbab B, C, dan D (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Menuliskan faktorisasi yang salah atau menyatakan hasil komposit tanpa menunjukkan faktor yang memenuhi syarat nontrivial.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Strategi menyusun contoh berlawanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menguji dan menyangkal pernyataan universal dengan memilih nilai yang tepat, mencatat hasil secara teratur, lalu menyajikan satu kasus yang memenuhi syarat tetapi menggugurkan kesimpulan. Pembahasan berfokus pada pernyataan matematika elementer; untuk pengantar struktur pembuktian, lihat <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Memilih domain uji kecil dan nilai batas (0, 1, −1, 2)</h3></summary>
<p><strong>Brief:</strong> Nilai sederhana dapat menjadi alat penyaring awal ketika klaim berlaku untuk semua unsur suatu domain. Pemilihan nilai harus mengikuti domain dan syarat pernyataan, bukan sekadar kebiasaan mencoba angka kecil. Angka \(0\), \(1\), \(-1\), dan \(2\) berguna karena mudah dihitung dan sering membedakan perilaku operasi, tanda, paritas, maupun pangkat. Namun, pengujian nilai-nilai itu belum membuktikan klaim universal; satu hasil yang gagal saja sudah cukup untuk menyangkalnya.</p>
<h4>Tujuan</h4><p>Pada akhir subbab, pembaca dapat memilih sekurang-kurangnya tiga nilai uji yang sah dari suatu domain dan menjelaskan fungsi masing-masing dalam menguji klaim universal.</p>
<h4>Poin bahasan</h4><ul>
<li>Periksa dahulu kuantor dan domain: “untuk setiap bilangan bulat” berbeda dari “untuk setiap bilangan real positif”.</li>
<li>Gunakan \(0\) untuk menguji kasus nol, \(1\) untuk identitas perkalian, \(-1\) untuk perubahan tanda, dan \(2\) untuk contoh bilangan bulat positif yang bukan identitas.</li>
<li>Pastikan nilai uji memenuhi semua prasyarat; misalnya, \(0\) tidak sah untuk pernyataan yang mensyaratkan \(x\ne0\).</li>
<li>Bedakan fungsi eksplorasi dari fungsi pembuktian: nilai yang berhasil tidak menegakkan klaim umum, sedangkan nilai yang gagal dapat menolaknya.</li>
<li>Jika klaim melibatkan lebih dari satu variabel, uji pasangan nilai, bukan hanya satu nilai untuk setiap variabel secara terpisah.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan universal berbentuk \(\forall x\in D,\ P(x)\) menyatakan bahwa setiap \(x\) dalam domain \(D\) memenuhi \(P\). Contoh berlawanan adalah suatu \(a\in D\) yang memenuhi prasyarat klaim tetapi membuat \(P(a)\) salah (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji klaim \(\forall x\in D,\ P(x)\), pilih nilai sederhana \(a\in D\), hitung \(P(a)\), lalu periksa kebenarannya; bila salah, klaim gugur. Untuk klaim dua variabel, bentuk pasangan \((a,b)\) yang memenuhi syarat dan evaluasi kedua ruas secara langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “untuk setiap bilangan bulat \(n\), \(n^2&gt;n\)” gugur pada \(n=1\), sebab \(1^2=1\), sehingga \(1&gt;1\) salah; \(n=0\) juga menggugurkannya karena \(0&gt;0\) salah. Latihan: uji klaim “untuk setiap bilangan bulat \(n\), \(n^2+n\) genap” pada \(n=0,1,-1,2\), lalu tuliskan nilai yang mendukung atau menyangkal klaim dan alasan paritasnya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya memberikan cara memilih nilai uji awal, bukan prosedur menyeluruh untuk mencari contoh bagi setiap bentuk klaim; teknik kuantor dan negasi dapat diperdalam dalam pembahasan logika matematika.</p>
<h4>Keterkaitan</h4><p>Pemahaman domain dan kuantor menjadi prasyarat, sedangkan perbandingan nilai ekstrem dan asimetris pada Subbab B mengembangkan pemilihan uji ini (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah menganggap beberapa nilai yang mendukung klaim sebagai bukti bahwa klaim berlaku untuk seluruh domain.</p>
</details>
<details>
<summary><h3>B. Menguji pasangan kasus ekstrem dan kasus asimetris</h3></summary>
<p><strong>Brief:</strong> Klaim yang melibatkan dua variabel sering tampak benar ketika kedua variabel dipilih sama atau memiliki tanda yang serupa. Karena itu, pemeriksaan sebaiknya mencakup kasus ekstrem—misalnya nol, nilai besar, atau tanda berlawanan—serta kasus asimetris, yaitu pasangan dengan peran atau nilai yang berbeda. Pemilihan ini membantu mengungkap ketergantungan pada urutan, tanda, atau besar relatif. Strategi tersebut tetap merupakan pencarian contoh, bukan pengganti pemeriksaan logis atas seluruh syarat pernyataan.</p>
<h4>Tujuan</h4><p>Pada akhir subbab, pembaca dapat menyusun sedikitnya empat pasangan uji untuk klaim dua variabel, termasuk satu pasangan ekstrem dan satu pasangan asimetris yang memenuhi prasyarat.</p>
<h4>Poin bahasan</h4><ul>
<li>Untuk klaim tentang \(x\) dan \(y\), uji pasangan sama seperti \((1,1)\), lalu pasangan berbeda seperti \((1,2)\) atau \((2,1)\).</li>
<li>Periksa tanda campuran, misalnya \((1,-1)\), apabila domainnya mengizinkan bilangan negatif.</li>
<li>Untuk hubungan urutan, bandingkan pasangan dengan \(x&lt;y\), \(x=y\), dan \(x&gt;y\) apabila ketiganya termasuk dalam domain.</li>
<li>Uji kasus batas dengan tetap menjaga prasyarat; pasangan yang melanggar prasyarat tidak dapat menyangkal implikasi yang sedang diperiksa.</li>
<li>Gunakan pertukaran urutan \((x,y)\) menjadi \((y,x)\) untuk melihat apakah klaim peka terhadap posisi variabel.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Pasangan uji adalah unsur terurut \((a,b)\) dari domain yang relevan. Pada klaim \(\forall x,y\in D,\ P(x,y)\), satu pasangan sah \((a,b)\) dengan \(P(a,b)\) salah merupakan contoh berlawanan (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis prasyarat klaim, pilih pasangan yang menampilkan kesamaan, perbedaan, tanda, dan urutan, lalu hitung \(P(a,b)\) secara terpisah untuk setiap pasangan. Jika klaim berbentuk \(A(x,y)\Rightarrow B(x,y)\), pasangan penyangkal harus membuat \(A(a,b)\) benar dan \(B(a,b)\) salah.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “untuk semua bilangan bulat \(x,y\), jika \(x&lt;y\), maka \(x^2&lt;y^2\)” salah: pilih \((x,y)=(-2,1)\). Prasyarat benar karena \(-2&lt;1\), tetapi \(x^2=4\) dan \(y^2=1\), sehingga \(4&lt;1\) salah. Latihan: untuk klaim “jika \(x+y&gt;0\), maka \(x&gt;0\) dan \(y&gt;0\)” pada bilangan real, carilah satu pasangan asimetris yang memenuhi prasyarat dan menggugurkan kesimpulan; verifikasi ketiga pertidaksamaannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menekankan perancangan pasangan uji untuk klaim elementer dan tidak membahas teknik pencarian sistematis pada ruang berdimensi tinggi atau struktur aljabar khusus.</p>
<h4>Keterkaitan</h4><p>Strategi ini memakai pemilihan domain uji pada Subbab A dan hasilnya dapat dicatat dengan format tabel pada Subbab C (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya adalah menguji hanya pasangan simetris seperti \((a,a)\), lalu mengabaikan kemungkinan bahwa klaim gagal ketika kedua variabel berbeda.</p>
</details>
<details>
<summary><h3>C. Pencatatan sistematis tabel uji untuk menghindari pengulangan</h3></summary>
<p><strong>Brief:</strong> Pencarian contoh berlawanan dapat menghasilkan banyak percobaan yang serupa. Tabel uji membantu memisahkan pilihan nilai, syarat klaim, hasil perhitungan, dan kesimpulan sementara sehingga percobaan tidak diulang tanpa alasan. Catatan yang baik juga memperlihatkan bagian mana yang belum diuji, misalnya tanda negatif atau kasus batas. Tabel merupakan alat eksplorasi; argumen akhir tetap perlu menyatakan secara langsung mengapa satu baris tertentu menyangkal klaim.</p>
<h4>Tujuan</h4><p>Pada akhir subbab, pembaca dapat menyusun tabel dengan minimal empat pasangan uji dan kolom domain, prasyarat, hasil, serta status klaim.</p>
<h4>Poin bahasan</h4><ul>
<li>Catat bentuk klaim dan domain sebelum mengisi tabel agar batas nilai yang sah terlihat.</li>
<li>Gunakan kolom untuk nilai masukan, pemeriksaan prasyarat, perhitungan kesimpulan, dan hasil “lolos uji” atau “gagal”.</li>
<li>Kelompokkan percobaan menurut pola, seperti kasus nol, tanda sama, tanda berbeda, nilai sama, dan nilai berbeda.</li>
<li>Hindari mencatat pasangan yang hanya mengulang pola yang sama tanpa memberikan informasi baru.</li>
<li>Tandai dengan jelas baris yang menjadi calon contoh berlawanan dan periksa kembali semua syarat pada baris tersebut.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Tabel uji adalah catatan terstruktur yang menghubungkan masukan dengan pemeriksaan prasyarat dan hasil evaluasi klaim. Untuk implikasi \(A\Rightarrow B\), status gagal hanya diberikan pada baris dengan \(A\) benar dan \(B\) salah (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Buat kolom \((x,y)\), \(A(x,y)\), \(B(x,y)\), dan status; isi satu baris untuk setiap pasangan yang berbeda polanya. Tandai “penyangkal” tepat ketika \(A(x,y)=\mathrm{benar}\) dan \(B(x,y)=\mathrm{salah}\), lalu pilih satu baris itu untuk argumen tertulis.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk klaim “jika \(x&lt;y\), maka \(x^2&lt;y^2\)” pada bilangan bulat, tabel ringkas dapat memuat: \((1,2)\): prasyarat benar, \(1&lt;4\) benar; \((-1,2)\): benar, \(1&lt;4\) benar; \((-2,1)\): benar, \(4&lt;1\) salah; \((2,2)\): prasyarat salah, sehingga tidak menguji implikasi. Baris \((-2,1)\) adalah penyangkal, sedangkan baris \((2,2)\) tidak boleh dihitung sebagai kegagalan. Latihan: buat tabel empat baris untuk klaim “jika \(xy=0\), maka \(x=0\)” pada bilangan bulat; sertakan sedikitnya satu baris yang bukan penyangkal dan jelaskan status setiap baris.</p>
<h4>Batas Cakupan</h4><p>Tabel ini dirancang untuk pencatatan sejumlah kasus terpilih, bukan untuk menyatakan bahwa pemeriksaan terbatas dapat membuktikan klaim universal pada domain tak hingga.</p>
<h4>Keterkaitan</h4><p>Pencatatan ini merangkum uji nilai dan pasangan dari Subbab A–B, kemudian menjadi dasar untuk memilih argumen ringkas pada Subbab D (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah menandai implikasi sebagai salah hanya karena kesimpulannya salah, tanpa memastikan bahwa prasyaratnya benar.</p>
</details>
<details>
<summary><h3>D. Menyusun argumen penyangkalan yang ringkas dan tak terbantahkan</h3></summary>
<p><strong>Brief:</strong> Setelah satu kasus yang memenuhi syarat ditemukan, tugas berikutnya adalah menyajikannya sebagai argumen yang dapat diperiksa pembaca. Argumen yang kuat menyebutkan klaim, domain, nilai pilihan, pemeriksaan prasyarat, dan pertentangan yang muncul. Tidak diperlukan uraian tentang semua percobaan yang gagal menemukan contoh; cukup satu kasus yang sah dan perhitungan benar. Keringkasan tidak berarti menghilangkan alasan yang menunjukkan bahwa kasus tersebut benar-benar memenuhi syarat.</p>
<h4>Tujuan</h4><p>Pada akhir subbab, pembaca dapat menulis penyangkalan sepanjang tiga sampai lima kalimat yang memeriksa domain, prasyarat, dan kegagalan kesimpulan secara eksplisit.</p>
<h4>Poin bahasan</h4><ul>
<li>Nyatakan kembali pernyataan universal atau implikasi yang dibantah secara cukup spesifik.</li>
<li>Tetapkan nilai contoh dan pastikan nilai itu berada dalam domain yang dinyatakan.</li>
<li>Jika klaim memiliki prasyarat, tunjukkan bahwa prasyarat benar pada nilai pilihan.</li>
<li>Hitung bagian kesimpulan yang relevan dan tunjukkan pertentangan dengan klaim.</li>
<li>Hindari menyimpulkan lebih jauh daripada yang ditunjukkan contoh; satu contoh menyangkal klaim universal, bukan semua klaim sejenis.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Penyangkalan terhadap \(\forall x\in D,\ P(x)\) setara dengan menyatakan \(\exists x\in D\) sehingga \(\neg P(x)\). Untuk implikasi, bentuk yang gagal ialah \(A\land\neg B\), bukan sekadar \(\neg B\) (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan urutan: “Pilih \(a\in D\); syarat berlaku karena …; tetapi kesimpulan gagal karena …; jadi pernyataan universal tersebut salah.” Untuk implikasi, tulis pemeriksaan \(A(a)\) dan \(\neg B(a)\) secara terpisah sebelum menarik kesimpulan.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim: setiap bilangan bulat \(n\), jika \(n\) ganjil maka \(n^2\) genap. Ambil \(n=1\), yang merupakan bilangan bulat ganjil; tetapi \(n^2=1\), dan \(1\) tidak genap. Jadi prasyarat benar sementara kesimpulan salah, sehingga klaim tersebut terbantahkan. Latihan: bantah klaim “untuk setiap bilangan bulat \(n\), jika \(n\) genap maka \(n+1\) genap”; tulis argumen tiga sampai lima kalimat dan nyatakan nilai \(n\) yang digunakan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi penulisan pada penyangkalan klaim universal elementer; pembuktian bahwa suatu klaim benar untuk semua kasus memerlukan strategi lain.</p>
<h4>Keterkaitan</h4><p>Argumen tertulis dibangun dari baris terverifikasi dalam tabel uji Subbab C dan dapat diperiksa dengan aturan negasi serta implikasi (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang menggugurkan argumen ialah memberikan nilai dengan kesimpulan salah tetapi tidak menunjukkan bahwa nilai itu memenuhi prasyarat implikasi.</p>
</details>
<details>
<summary><h3>E. Membedakan tebakan gagal dari contoh penyangkal yang lengkap</h3></summary>
<p><strong>Brief:</strong> Percobaan yang tidak mendukung dugaan belum tentu menjadi contoh berlawanan. Sebuah dugaan dapat berupa pola sementara, sedangkan contoh penyangkal harus memenuhi domain dan semua prasyarat dari pernyataan yang benar-benar hendak dibantah. Perbedaan ini penting ketika rumusan klaim berubah selama penyelidikan: contoh untuk versi awal belum tentu menyangkal versi yang telah diperbaiki. Pemeriksaan akhir harus menautkan kembali kasus pilihan dengan pernyataan lengkap, bukan hanya dengan intuisi tentang pola.</p>
<h4>Tujuan</h4><p>Pada akhir subbab, pembaca dapat mengklasifikasikan lima kasus sebagai dukungan sementara, kasus tidak sah, atau contoh penyangkal lengkap dengan alasan yang merujuk pada syarat klaim.</p>
<h4>Poin bahasan</h4><ul>
<li>Tebakan atau dugaan merupakan kesimpulan sementara berdasarkan pengamatan; ia tidak otomatis menjadi pernyataan yang telah dibuktikan atau disangkal.</li>
<li>Kasus yang tidak memenuhi domain atau prasyarat tidak menilai kebenaran klaim bersyarat.</li>
<li>Kasus dengan kesimpulan benar hanya mendukung dugaan untuk satu nilai, bukan memastikan klaim universal.</li>
<li>Contoh penyangkal lengkap memuat nilai yang sah, prasyarat benar jika ada, dan kesimpulan salah.</li>
<li>Periksa lagi kuantor, batas domain, dan pengecualian setelah menemukan kasus yang tampak berhasil.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dukungan terbatas terjadi ketika \(P(a)\) benar untuk satu atau beberapa nilai, sedangkan penyangkalan universal memerlukan \(a\in D\) dengan \(\neg P(a)\). Pada klaim \(A\Rightarrow B\), penyangkal lengkap memenuhi \(A(a)\land\neg B(a)\) (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa: (1) tulis klaim persis, (2) cocokkan nilai dengan domain, (3) evaluasi prasyarat, (4) evaluasi kesimpulan, dan (5) putuskan status. Beri label “penyangkal” hanya jika domain sah, prasyarat benar, dan kesimpulan salah; selain itu, catat alasan kasus belum menentukan klaim.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk klaim “bagi setiap bilangan real \(x\), jika \(x&gt;1\), maka \(x^2&gt;x\)”, pilihan \(x=1\) bukan penyangkal karena prasyarat \(1&gt;1\) salah. Pilihan \(x=2\) hanya mendukung klaim karena \(4&gt;2\), sedangkan \(x=0\) juga tidak menguji implikasi karena \(0&gt;1\) salah. Klaim itu benar: jika \(x&gt;1\), maka \(x^2-x=x(x-1)&gt;0\); contoh-contoh tersebut menunjukkan mengapa status kasus harus ditentukan melalui seluruh syarat, bukan kesan awal. Latihan: untuk klaim “setiap bilangan bulat \(n\), jika \(n^2\) ganjil maka \(n\) ganjil”, klasifikasikan \(n=2\), \(n=3\), dan \(n=0\) sebagai dukungan, kasus yang tidak menguji prasyarat, atau penyangkal; jelaskan hasil paritas setiap bilangan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini mengajarkan klasifikasi hasil pengujian dan tidak menggantikan pembuktian umum ketika klaim perlu ditegakkan, bukan dibantah.</p>
<h4>Keterkaitan</h4><p>Daftar periksa menyatukan pemilihan kasus pada Subbab A–B, pencatatan Subbab C, dan penulisan argumen Subbab D (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah menyebut kasus dengan prasyarat salah sebagai penyangkal hanya karena kesimpulan pada kasus itu salah.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Contoh berlawanan pada pertidaksamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menguji klaim pertidaksamaan yang dinyatakan berlaku untuk semua bilangan dalam suatu domain. Fokusnya adalah menemukan satu nilai penyangkal, lalu menjelaskan domain tempat klaim tersebut benar atau salah; pembahasan tidak mencakup pembuktian lengkap teorema analisis.<br>Rujukan umum tentang logika dan pembuktian: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Mencari nilai penyangkal pada klaim x² &gt; x dan 1/x &lt; x</h3></summary>
<p><strong>Brief:</strong> Klaim pertidaksamaan yang memakai kata “selalu” dapat dibantah dengan satu nilai dalam domain yang membuat pertidaksamaan gagal. Untuk menguji $x^2&gt;x$, pindahkan semua suku ke satu ruas sehingga diperoleh $x(x-1)&gt;0$. Tanda hasil kali berubah pada $x=0$ dan $x=1$, sehingga bilangan di antara kedua titik itu menjadi calon nilai penyangkal. Pada klaim $1/x&lt;x$, domain harus dinyatakan lebih dahulu karena $x=0$ membuat ruas kiri tidak terdefinisi. Setelah domainnya ditetapkan sebagai bilangan real tak nol, perkalian dengan $x$ harus mempertimbangkan tanda $x$: arah pertidaksamaan tetap jika $x&gt;0$ dan berbalik jika $x&lt;0$. Cara ini mencegah kesimpulan keliru akibat mengalikan pertidaksamaan dengan bilangan yang tandanya belum diketahui. (Velleman, 2019.)</p>
<h4>Tujuan</h4><p>Peserta dapat menentukan satu nilai penyangkal untuk masing-masing klaim dan menyebutkan syarat domainnya.</p>
<h4>Poin bahasan</h4><ul><li>Arti klaim universal dan peran sebuah nilai penyangkal.</li><li>Faktorisasi $x^2-x=x(x-1)$ untuk mengenali interval tanda.</li><li>Pengecualian $x=0$ serta perubahan arah pertidaksamaan saat mengalikan dengan bilangan negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai penyangkal bagi klaim universal $P(x)$ adalah suatu $a$ dalam domain yang memenuhi $\neg P(a)$. Notasi $x\in\mathbb{R}\setminus\{0\}$ menyatakan bahwa $x$ real dan bukan nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk klaim $x^2&gt;x$, selesaikan tanda $x(x-1)$; untuk klaim $1/x&lt;x$, tinjau kasus $x&gt;0$ dan $x&lt;0$ secara terpisah. Cukup tunjukkan satu substitusi sah yang menghasilkan pernyataan salah untuk membantah klaim universal.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $x=\frac12$: $x^2=\frac14$, sehingga $\frac14&gt;\frac12$ salah; ini menyangkal klaim $x^2&gt;x$ untuk semua real. Untuk klaim $1/x&lt;x$, ambil $x=2$: $\frac12&lt;2$ benar, tetapi satu contoh benar tidak membuktikan klaim universal. Latihan: tentukan nilai penyangkal untuk masing-masing klaim dengan domain $x\in\mathbb{R}$ dan $x\in\mathbb{R}\setminus\{0\}$; jawaban dapat memakai $x=0$ untuk klaim pertama dan $x=-1$ untuk klaim kedua.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memperkenalkan penyangkalan dan analisis tanda, bukan teknik menyelesaikan semua pertidaksamaan polinomial atau rasional berderajat tinggi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah operasi aljabar dasar dan makna kuantor universal; pembahasan berlanjut ke pengaruh domain dan interval pada subbab B (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Mengalikan $1/x&lt;x$ dengan $x$ tanpa memeriksa tanda $x$ dapat mempertahankan arah pertidaksamaan secara keliru.</p>
</details>
<details>
<summary><h3>B. Peran bilangan negatif dan pecahan pada interval (0, 1)</h3></summary>
<p><strong>Brief:</strong> Memilih nilai uji bukan sekadar mencoba bilangan yang mudah dihitung; nilai itu harus berada dalam domain klaim. Bilangan negatif, nol, pecahan antara nol dan satu, serta bilangan lebih besar dari satu dapat memberikan perilaku yang berbeda pada pertidaksamaan berpangkat atau yang melibatkan kebalikan. Secara khusus, untuk $0&lt;x&lt;1$, perkalian $x$ dengan dirinya menghasilkan bilangan yang lebih kecil, yakni $x^2&lt;x$. Untuk $x&gt;1$, justru $x^2&gt;x$. Jika $x&lt;0$, membandingkan $x^2$ dengan $x$ juga memberi hasil berbeda karena kuadratnya tidak negatif sedangkan $x$ negatif. Contoh-contoh ini membantu menguji klaim yang terlalu luas dan membedakan nilai penyangkal dari contoh yang sekadar mendukung klaim. (Hammack, 2018.)</p>
<h4>Tujuan</h4><p>Peserta dapat mengelompokkan nilai uji menurut intervalnya dan menentukan tanda $x^2-x$ pada tiap kelompok tersebut.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan perilaku pada $x&lt;0$, $0&lt;x&lt;1$, dan $x&gt;1$.</li><li>Alasan pecahan antara nol dan satu sering efektif untuk menguji klaim tentang kuadrat.</li><li>Perbedaan antara menemukan satu penyangkal dan menguji banyak contoh terbatas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Interval $(0,1)$ berisi real $x$ yang memenuhi $0&lt;x&lt;1$, tanpa menyertakan kedua ujungnya. Nilai $x$ disebut nilai uji jika dipilih untuk memeriksa klaim, sedangkan ia menjadi penyangkal hanya jika membuat klaim tersebut salah.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan $x^2-x=x(x-1)$ dan periksa tanda kedua faktor pada setiap interval yang dipisahkan oleh $0$ dan $1$. Pilih satu nilai sederhana dari interval yang relevan, substitusikan ke klaim, lalu nyatakan secara eksplisit hasil benar atau salahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $x=-2$, diperoleh $x^2=4$ dan $4&gt;-2$; untuk $x=\frac13$, diperoleh $x^2=\frac19&lt;\frac13$; untuk $x=3$, diperoleh $9&gt;3$. Jadi klaim $x^2&gt;x$ tidak berlaku pada semua real, dengan $\frac13$ sebagai penyangkal. Latihan: uji klaim $x^2&lt;x$ pada $x=-1$, $x=\frac12$, dan $x=2$; hasilnya berturut-turut salah, benar, dan salah.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya memakai pengelompokan tanda sederhana dan tidak membahas pertidaksamaan dengan parameter atau fungsi nonpolinomial.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai faktorisasi dan penyangkalan dari subbab A, lalu menyiapkan pengujian klaim yang memuat nilai mutlak dan akar pada subbab C (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menguji klaim hanya dengan bilangan bulat positif dapat melewatkan penyangkal yang berada pada interval $(0,1)$ atau pada bilangan negatif.</p>
</details>
<details>
<summary><h3>C. Menguji klaim nilai mutlak dan akar kuadrat real</h3></summary>
<p><strong>Brief:</strong> Nilai mutlak dan akar kuadrat menambahkan syarat yang perlu diperiksa saat memilih penyangkal. Untuk bilangan real, $|x|$ tidak negatif dan nilainya bergantung pada tanda $x$, sedangkan $\sqrt{x}$ hanya terdefinisi jika $x\geq 0$ dan menyatakan akar utama yang tidak negatif. Karena itu, klaim seperti $\sqrt{x}\geq x$ untuk semua $x$ real tidak dapat langsung diuji pada bilangan negatif: ruas kiri tidak terdefinisi di sana. Setelah domain dibatasi menjadi $x\geq0$, klaim tersebut tetap perlu diuji pada nilai di bawah, sama dengan, dan di atas batas penting. Persamaan $\sqrt{x}=x$ berlaku tepat pada $x=0$ dan $x=1$, sedangkan tanda selisih berubah di antara dan di luar titik itu. Analisis domain lebih dahulu membuat contoh penyangkal sah secara matematis. (Bloch, 2011.)</p>
<h4>Tujuan</h4><p>Peserta dapat menyatakan domain klaim yang mengandung $\sqrt{x}$ dan menguji satu klaim nilai mutlak atau akar dengan substitusi yang sah.</p>
<h4>Poin bahasan</h4><ul><li>Domain real $\sqrt{x}$ adalah $x\geq0$.</li><li>Definisi bertingkat $|x|=x$ jika $x\geq0$ dan $|x|=-x$ jika $x&lt;0$.</li><li>Pemeriksaan klaim pada nilai batas, nilai antara, dan nilai di luar batas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Akar $\sqrt{x}$ adalah akar kuadrat utama real dan hanya terdefinisi untuk $x\geq0$. Nilai mutlak memenuhi $|x|\geq0$ untuk setiap $x\in\mathbb{R}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan domain ekspresi terlebih dahulu, lalu substitusikan kandidat penyangkal yang berada dalam domain. Untuk membandingkan $\sqrt{x}$ dengan $x$ pada $x\geq0$, titik pemisah diperoleh dari $\sqrt{x}=x$, yang setelah dikuadratkan secara sah memberi $x=x^2$.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim $|x|&gt;x$ untuk semua $x\in\mathbb{R}$ salah: pada $x=2$, $|2|=2$, sehingga $2&gt;2$ salah; pada $x=-2$, pernyataan itu benar karena $2&gt;-2$. Untuk klaim $\sqrt{x}\geq x$ dengan domain $x\geq0$, nilai $x=4$ menjadi penyangkal sebab $2\geq4$ salah. Latihan: tentukan apakah $\sqrt{x}\leq x$ berlaku untuk semua $x\geq0$; jawaban: tidak, sebab $x=\frac14$ memberi $\frac12\leq\frac14$ yang salah.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membatasi pembahasan pada nilai real dan tidak membahas akar kompleks, norma, atau fungsi nilai mutlak dalam ruang berdimensi lebih tinggi.</p>
<h4>Keterkaitan</h4><p>Analisis domain dan kuantor dari subbab A menjadi prasyarat; penentuan interval benar dan salah dikembangkan lebih lanjut pada subbab D (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Memasukkan bilangan negatif ke dalam $\sqrt{x}$ sebagai akar real atau menganggap tanda $\sqrt{x}$ dapat negatif mengabaikan definisi domain dan akar utama.</p>
</details>
<details>
<summary><h3>D. Menentukan daerah validitas setelah klaim umum disangkal</h3></summary>
<p><strong>Brief:</strong> Menyangkal klaim universal tidak berarti bahwa pertidaksamaannya selalu salah. Setelah menemukan penyangkal, langkah berikutnya dapat berupa pencarian himpunan semua nilai yang membuat pertidaksamaan benar. Untuk klaim $x^2&gt;x$, pemfaktoran menghasilkan $x(x-1)&gt;0$. Hasil kali positif ketika kedua faktor bertanda sama, yaitu saat $x&lt;0$ atau $x&gt;1$; pada $x=0$ dan $x=1$ hasilnya nol sehingga batas tidak termasuk. Dengan demikian, satu klaim yang tidak benar untuk semua real tetap mempunyai daerah validitas yang jelas. Membedakan “tidak berlaku universal” dari “tidak pernah berlaku” membuat kesimpulan penyangkalan lebih tepat dan informatif. (Rosen, 2019.)</p>
<h4>Tujuan</h4><p>Peserta dapat menentukan dan menuliskan dalam notasi interval himpunan penyelesaian dari pertidaksamaan $x^2&gt;x$.</p>
<h4>Poin bahasan</h4><ul><li>Mencari titik batas dari faktor yang membuat ekspresi nol.</li><li>Menguji tanda pada setiap interval yang dibentuk titik batas.</li><li>Memilih tanda kurung atau tanda siku sesuai ketat atau tidaknya pertidaksamaan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daerah validitas adalah himpunan semua nilai dalam domain yang membuat suatu pertidaksamaan benar. Notasi $(-\infty,0)\cup(1,\infty)$ menyatakan gabungan dua interval terbuka.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan ruas yang dibandingkan dengan nol, cari titik nol faktor, lalu periksa tanda pada setiap interval. Untuk pertidaksamaan ketat $f(x)&gt;0$, titik yang membuat $f(x)=0$ tidak dimasukkan ke himpunan solusi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $x^2&gt;x$, diperoleh $x(x-1)&gt;0$. Titik batasnya $0$ dan $1$; tanda hasil kali positif pada $(-\infty,0)$ dan $(1,\infty)$, sehingga solusi adalah $(-\infty,0)\cup(1,\infty)$. Nilai $x=\frac12$ menyangkal klaim universal, tetapi $x=2$ menunjukkan bahwa pertidaksamaan tetap benar di sebagian domain. Latihan: tentukan daerah validitas $x^2\leq x$; jawaban: $[0,1]$.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas pertidaksamaan yang dapat difaktorkan menjadi faktor linear dan tidak mencakup metode numerik untuk akar yang tidak diketahui secara eksak.</p>
<h4>Keterkaitan</h4><p>Faktorisasi dan pemilihan nilai uji dari subbab A dan B dipakai untuk menyusun interval tanda; hasil interval kemudian dapat divisualisasikan pada garis bilangan di subbab E (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Memasukkan titik $0$ atau $1$ ke solusi $x^2&gt;x$ keliru karena pada kedua titik pertidaksamaan ketat berubah menjadi kesamaan.</p>
</details>
<details>
<summary><h3>E. Menyajikan penyangkalan pertidaksamaan dengan garis bilangan</h3></summary>
<p><strong>Brief:</strong> Garis bilangan membantu menyajikan secara ringkas hubungan antara titik batas, interval yang memenuhi pertidaksamaan, dan letak nilai penyangkal. Untuk penyangkalan klaim universal, diagram perlu memperlihatkan setidaknya satu titik dalam domain yang berada pada daerah salah; untuk menjelaskan keseluruhan perilaku, diagram juga dapat menandai interval solusi. Titik batas digambar terbuka untuk pertidaksamaan ketat, seperti $x&gt;1$, dan tertutup untuk pertidaksamaan yang mengikutsertakan batas, seperti $x\geq1$. Diagram harus disertai notasi interval atau kalimat penjelas agar tidak mengandalkan gambar saja. Dengan demikian, pembaca dapat memeriksa apakah nilai uji berada pada daerah yang tepat dan apakah batas disertakan. (Hammack, 2018.)</p>
<h4>Tujuan</h4><p>Peserta dapat menggambar garis bilangan yang menunjukkan penyangkal dan interval solusi bagi $x^2&gt;x$ dengan titik batas yang benar.</p>
<h4>Poin bahasan</h4><ul><li>Makna titik terbuka dan titik tertutup.</li><li>Pengarsiran interval sebagai representasi himpunan solusi.</li><li>Pelabelan nilai penyangkal dan pencantuman notasi interval.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik terbuka menyatakan bahwa nilai batas tidak termasuk, sedangkan titik tertutup menyatakan bahwa nilai itu termasuk. Pada garis bilangan, arsiran ke kiri atau kanan menunjukkan semua nilai dalam interval terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Tandai titik kritis, tentukan apakah tiap titik termasuk, lalu arsir interval yang memenuhi pertidaksamaan. Untuk $x^2&gt;x$, tandai $0$ dan $1$ sebagai titik terbuka, kemudian arsir bagian di kiri $0$ dan di kanan $1$.</p>
<h4>Contoh &amp; latihan</h4><p>Garis bilangan untuk $x^2&gt;x$ menyatakan $(-\infty,0)\cup(1,\infty)$; titik $x=\frac12$ berada di antara $0$ dan $1$, sehingga tidak diarsir dan menjadi penyangkal karena $\frac14&gt;\frac12$ salah. Latihan: gambarkan solusi $x^2\leq x$ dan tandai batasnya; jawaban: ruas antara $0$ dan $1$ diarsir dengan kedua titik tertutup, yakni $[0,1]$.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memakai garis bilangan satu dimensi dan tidak membahas grafik fungsi pada bidang koordinat atau visualisasi pertidaksamaan dua variabel.</p>
<h4>Keterkaitan</h4><p>Penentuan daerah validitas pada subbab D merupakan prasyarat; representasi visual ini mendukung penyajian argumen penyangkalan yang jelas dan dapat diperiksa (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menggambar titik batas tertutup untuk pertidaksamaan ketat atau mengarsir interval tanpa mencantumkan nilai penyangkal dapat menyampaikan himpunan yang keliru atau argumen yang tidak lengkap.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Batas dan salah kaprah contoh berlawanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kapan contoh berlawanan dapat menggugurkan klaim dan kapan sebuah contoh tidak cukup. Fokusnya ialah klaim berkuantor, syarat hipotesis, dan pelaporan yang jujur; teknik pembuktian umum dibahas lebih luas dalam <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Mengapa sejuta contoh benar tidak pernah membuktikan klaim universal</h3></summary>
<p><strong>Brief:</strong> Contoh-contoh yang sesuai dapat mendukung dugaan, tetapi pengujian hingga sebanyak apa pun tidak mencakup seluruh domain tak berhingga. Untuk membuktikan klaim universal, diperlukan argumen yang berlaku bagi setiap objek dalam domainnya.</p>
<h4>Tujuan</h4><p>Peserta didik dapat membedakan pengujian berhingga dari pembuktian pernyataan universal dengan menjelaskan perbedaan cakupannya.</p>
<h4>Poin bahasan</h4><ul><li>Klaim universal berbentuk “untuk setiap” dan mencakup seluruh anggota domain yang ditetapkan.</li><li>Contoh-contoh terhitung hanya menguji anggota yang dipilih, bukan semua anggota domain.</li><li>Satu contoh penyangkal yang memenuhi hipotesis cukup untuk menggugurkan klaim universal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan universal ditulis $\forall x\in D,\ P(x)$, dengan $D$ sebagai domain dan $P(x)$ sebagai sifat yang diuji. Contoh benar untuk beberapa nilai $x$ tidak menyimpulkan bahwa $P(x)$ berlaku untuk seluruh $D$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji dugaan, hitung nilai pada kasus-kasus terpilih dan cari pola; untuk membuktikan, susun alasan umum yang mencakup sembarang $x\in D$. Untuk menyangkal $\forall x\in D,\ P(x)$, cukup temukan $a\in D$ sehingga $P(a)$ salah.</p>
<h4>Contoh &amp; latihan</h4><p>Nilai $n^2+n+41$ adalah prima untuk $n=0,1,\ldots,39$; tetapi pada $n=40$, nilainya $40^2+40+41=1681=41^2$, sehingga klaim “selalu prima untuk setiap bilangan bulat tak negatif” salah. Latihan: hitung nilai $n^2+n+41$ pada $n=0,1,2$ dan tuliskan mengapa hasil itu belum membuktikan klaim universal.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak mengajarkan cara menemukan rumus umum; pembahasan induksi matematika dapat digunakan sebagai lanjutan.</p>
<h4>Keterkaitan</h4><p>Pemahaman kuantor dan negasi menjadi prasyarat, sedangkan konstruksi bukti universal merupakan lanjutan yang dibahas, antara lain, oleh Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap banyaknya kasus yang telah diperiksa sebagai pengganti argumen yang mencakup semua anggota domain.</p>
</details>
<details>
<summary><h3>B. Kekeliruan contoh penyangkal yang melanggar syarat awal (hipotesis)</h3></summary>
<p><strong>Brief:</strong> Contoh penyangkal hanya sah jika objek yang dipilih memenuhi domain dan semua syarat awal klaim. Kasus di luar hipotesis tidak menguji kebenaran kesimpulan bersyarat.</p>
<h4>Tujuan</h4><p>Peserta didik dapat memeriksa hipotesis dan menentukan apakah suatu contoh benar-benar menyangkal klaim bersyarat.</p>
<h4>Poin bahasan</h4><ul><li>Kenali domain dan syarat awal sebelum menghitung.</li><li>Bedakan objek yang melanggar hipotesis dari objek yang memenuhi hipotesis tetapi membuat kesimpulan gagal.</li><li>Laporkan nilai dan pemeriksaan syarat secara eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klaim bersyarat $P(x)\to Q(x)$ hanya gagal apabila $P(x)$ benar dan $Q(x)$ salah. Jika $P(x)$ salah, implikasi tersebut benar secara logika, sehingga kasus itu bukan contoh penyangkal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji klaim “untuk setiap $n\in\mathbb Z$, jika $n$ genap, maka $n^2$ genap”, periksa dahulu bahwa $n$ bilangan bulat dan genap. Baru kemudian hitung $n^2$ dan tentukan apakah kesimpulan gagal.</p>
<h4>Contoh &amp; latihan</h4><p>Memilih $n=3$ tidak menyangkal klaim tersebut: $3$ memang bilangan bulat, tetapi tidak genap, sehingga hipotesis tidak terpenuhi. Latihan: uji $n=5$ dan $n=6$; tentukan mana yang memenuhi hipotesis dan hitung kuadratnya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membatasi pembahasan pada pemeriksaan syarat contoh, bukan pembuktian seluruh klaim tentang bilangan genap.</p>
<h4>Keterkaitan</h4><p>Pengenalan implikasi dan kuantor menjadi prasyarat; hubungan hipotesis, kesimpulan, serta strategi pembuktian dijelaskan pula oleh Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Menyebut nilai yang tidak memenuhi hipotesis sebagai penyangkal karena hanya memperhatikan bahwa nilai itu tampak menghasilkan kesimpulan yang salah.</p>
</details>
<details>
<summary><h3>C. Penyangkalan pernyataan kondisional vs bikondisional</h3></summary>
<p><strong>Brief:</strong> Syarat untuk menggugurkan implikasi berbeda dari syarat untuk menggugurkan bikondisional. Memeriksa bentuk logisnya mencegah pemilihan contoh yang tidak relevan.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menentukan nilai kebenaran yang diperlukan untuk menyangkal pernyataan kondisional dan bikondisional.</p>
<h4>Poin bahasan</h4><ul><li>Implikasi $P\to Q$ salah hanya ketika $P$ benar dan $Q$ salah.</li><li>Bikondisional $P\leftrightarrow Q$ benar ketika kedua sisi bernilai sama dan salah ketika nilainya berbeda.</li><li>Contoh harus memenuhi domain serta konteks pernyataan yang diuji.</li></ul>
<h4>Definisi &amp; notasi</h4><p>$P\to Q$ menyatakan “jika $P$, maka $Q$”, sedangkan $P\leftrightarrow Q$ menyatakan bahwa $P$ dan $Q$ memiliki nilai kebenaran yang sama. Negasi bikondisional dapat ditulis $(P\land\neg Q)\lor(\neg P\land Q)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nilai $P$ dan $Q$ untuk calon contoh. Tolak implikasi hanya pada pasangan benar-salah; tolak bikondisional pada salah satu dari dua pasangan yang nilainya berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk bilangan bulat $n=3$, ambil $P$: “$n$ genap” dan $Q$: “$n^2$ genap”; nilainya salah dan salah, sehingga $P\leftrightarrow Q$ tetap benar, bukan penyangkal. Latihan: untuk $n=2$, tentukan nilai kedua pernyataan itu dan apakah pasangan tersebut menyangkal $P\to Q$ atau $P\leftrightarrow Q$.</p>
<h4>Batas Cakupan</h4><p>Bagian ini berfokus pada tabel nilai kebenaran, bukan ekuivalensi logis yang melibatkan banyak variabel.</p>
<h4>Keterkaitan</h4><p>Aljabar proposisi menjadi prasyarat, sedangkan penulisan bukti yang memperhatikan bentuk logis dapat diperdalam melalui Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap kasus dengan $Q$ salah langsung menyangkal $P\to Q$, tanpa memeriksa apakah $P$ benar.</p>
</details>
<details>
<summary><h3>D. Kasus pernyataan eksistensial yang tidak dapat disangkal dengan satu contoh</h3></summary>
<p><strong>Brief:</strong> Satu contoh yang gagal tidak cukup untuk menggugurkan pernyataan eksistensial, sebab klaim tersebut hanya memerlukan satu objek yang memenuhi sifat. Penyangkalannya menuntut pembuktian bahwa tidak ada objek yang memenuhi sifat itu dalam domain.</p>
<h4>Tujuan</h4><p>Peserta didik dapat membedakan penyangkalan klaim universal dan eksistensial dengan menuliskan negasinya secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Pernyataan eksistensial menyatakan adanya setidaknya satu saksi.</li><li>Contoh yang tidak memenuhi sifat hanya menyingkirkan satu kandidat.</li><li>Negasi eksistensial mengubah kuantor “ada” menjadi “untuk setiap” dan menegasikan sifatnya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan $\exists x\in D,\ P(x)$ benar jika ada setidaknya satu $x$ dalam $D$ yang memenuhi $P$. Negasinya adalah $\forall x\in D,\ \neg P(x)$, bukan sekadar adanya satu $a$ dengan $\neg P(a)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menyangkal klaim eksistensial, mulai dengan menuliskan negasinya, lalu buktikan bahwa sifat gagal untuk setiap objek dalam domain. Sebaliknya, untuk membuktikan klaim eksistensial, berikan satu saksi dan verifikasi sifatnya.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “ada bilangan bulat yang kuadratnya 9” benar karena $x=3$ memenuhi $3^2=9$; menunjukkan bahwa $x=2$ tidak memenuhi sifat tersebut tidak menyangkal klaim. Latihan: tuliskan negasi dari “ada bilangan bulat $x$ sehingga $x^2=2$” dengan kuantor dan sifat yang tepat.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membahas teknik menyelesaikan semua persamaan Diophantine; fokusnya adalah cakupan kuantor.</p>
<h4>Keterkaitan</h4><p>Negasi dan kuantor menjadi prasyarat, sedangkan penyusunan bukti eksistensi serta keunikan dapat dilanjutkan dengan Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap satu kandidat yang gagal memenuhi sifat sudah membuktikan bahwa tidak ada kandidat lain yang berhasil.</p>
</details>
<details>
<summary><h3>E. Latihan membedakan bukti sah, penyangkalan sah, dan argumen cacat</h3></summary>
<p><strong>Brief:</strong> Sebuah argumen dinilai dari kesesuaian logika, domain, hipotesis, dan perhitungan, bukan dari kesan meyakinkan atau panjangnya uraian. Klasifikasi yang tepat membantu mengenali apakah argumen membuktikan klaim, menggugurkannya, atau belum melakukan keduanya.</p>
<h4>Tujuan</h4><p>Peserta didik dapat mengklasifikasikan sekurang-kurangnya tiga argumen sebagai bukti sah, penyangkalan sah, atau argumen cacat serta menyebutkan alasannya.</p>
<h4>Poin bahasan</h4><ul><li>Bukti universal harus mencakup semua objek dalam domain.</li><li>Penyangkalan universal harus memuat contoh yang memenuhi hipotesis dan menggagalkan kesimpulan.</li><li>Argumen cacat dapat mengandung kekeliruan hitung, perubahan domain, atau generalisasi dari kasus terbatas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti sah menunjukkan bahwa klaim mengikuti premis dengan penalaran yang berlaku pada cakupan klaim; penyangkalan sah menunjukkan bahwa klaim gagal pada kasus yang memenuhi syarat. Argumen cacat tidak memenuhi standar yang diperlukan untuk salah satu kesimpulan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: tulis klaim dan domain, identifikasi kuantor serta hipotesis, verifikasi setiap perhitungan, lalu tentukan apakah alasan mencakup semua kasus atau menghadirkan saksi penyangkal. Jika ada langkah yang tidak sah, tandai tepat pada langkah itu.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk klaim “setiap bilangan bulat genap memiliki kuadrat genap”, argumen $n=2k$ memberi $n^2=4k^2=2(2k^2)$ dan merupakan bukti sah karena $2k^2$ bilangan bulat. Latihan: klasifikasikan “$n=3$ menyangkal klaim itu” dan “klaim benar karena berlaku untuk $n=2,4,6$”; jelaskan cacat masing-masing.</p>
<h4>Batas Cakupan</h4><p>Latihan ini tidak mencakup penilaian formal sistem aksioma atau kelengkapan teori.</p>
<h4>Keterkaitan</h4><p>Pemahaman kuantor, hipotesis, dan contoh penyangkal menjadi prasyarat; bentuk argumen matematis dapat dibandingkan dengan pembahasan Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Menyamakan argumen yang belum lengkap dengan bukti sah hanya karena kesimpulan akhirnya kebetulan benar.</p>
</details>
<details>
<summary><h3>F. Prinsip kejujuran ilmiah dalam melaporkan contoh penyangkal</h3></summary>
<p><strong>Brief:</strong> Laporan contoh penyangkal harus memungkinkan pembaca memeriksa domain, syarat, dan perhitungan secara mandiri. Klaim tidak boleh dibuat lebih luas daripada yang ditunjukkan oleh contoh yang tersedia.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menulis laporan penyangkal yang mencantumkan objek, pemeriksaan hipotesis, perhitungan, dan kesimpulan terbatas.</p>
<h4>Poin bahasan</h4><ul><li>Tulis klaim yang sedang diuji dan domainnya secara jelas.</li><li>Nyatakan mengapa contoh memenuhi hipotesis serta tunjukkan perhitungan yang relevan.</li><li>Bedakan hasil hitung, kesimpulan logis, dan dugaan yang belum terbukti.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laporan penyangkal yang dapat diverifikasi menyajikan saksi $a$, menunjukkan bahwa $a\in D$ dan hipotesis berlaku, lalu memperlihatkan bahwa kesimpulan gagal pada $a$. Kesimpulannya dibatasi pada klaim yang memang dibantah, bukan klaim lain yang tidak diuji.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun laporan dalam empat langkah: kutip klaim, sebutkan saksi beserta domain, periksa hipotesis dan hitung nilai, lalu simpulkan bahwa klaim universal atau kondisional terkait salah. Jika langkah verifikasi belum tersedia, nyatakan keterbatasan itu dengan jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk klaim “setiap bilangan prima ganjil”, $2$ merupakan penyangkal: $2$ adalah bilangan prima karena pembagi positifnya hanya $1$ dan $2$, tetapi $2$ tidak ganjil. Latihan: buat laporan serupa untuk klaim “setiap bilangan bulat memiliki kuadrat lebih besar daripada bilangan itu” dengan memilih $n=0$ dan menghitung kedua ruas.</p>
<h4>Batas Cakupan</h4><p>Bagian ini menetapkan standar pelaporan contoh, bukan pedoman umum etika penelitian atau sitasi akademik.</p>
<h4>Keterkaitan</h4><p>Ketelitian membaca klaim menjadi prasyarat; pembahasan pembuktian dan pelaporan alasan matematis dapat dilanjutkan dengan Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Menghilangkan pemeriksaan hipotesis atau menyajikan hasil hitung tanpa menjelaskan klaim mana yang benar-benar digugurkan.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Gagasan pembuktian dengan analisis kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membuktikan suatu kesimpulan dengan membagi kemungkinan yang relevan menjadi subkasus, lalu menuntaskan setiap subkasus secara terpisah. Fokusnya adalah kelengkapan pembagian, ketepatan inferensi, dan penggunaan simetri secara hati-hati; teknik induksi dan pembuktian dengan kontradiksi dibahas di bagian lain. Rujukan pengantar: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Prinsip pemecahan ruang masalah menjadi subkasus terpisah</h3></summary>
<p><strong>Brief:</strong> Analisis kasus memecah pembuktian menjadi beberapa keadaan yang bersama-sama mencakup seluruh objek yang mungkin. Pembuktian berhasil jika setiap keadaan dapat ditangani dan tidak ada kemungkinan yang terlewat. Kasus-kasus tidak selalu harus saling lepas secara mutlak, tetapi pembagian yang saling lepas biasanya memudahkan pemeriksaan dan penyusunan argumen. Bloch (2011) membahas pentingnya mengatur asumsi dan kesimpulan secara tepat dalam pembuktian.</p>
<h4>Tujuan</h4><p>Peserta dapat menyusun pembagian kasus yang lengkap dan membuktikan kesimpulan untuk setiap kasus dengan menuliskan asumsi kasus serta hasil yang diperoleh.</p>
<h4>Poin bahasan</h4><ul>
<li><strong>Kelengkapan:</strong> gabungan subkasus harus mencakup setiap objek yang memenuhi asumsi awal, bukan hanya contoh yang mudah ditangani.</li>
<li><strong>Keterpisahan:</strong> bila memungkinkan, pilih kasus yang tidak tumpang tindih agar satu objek tidak perlu dianalisis berulang kali.</li>
<li><strong>Kecukupan:</strong> setiap cabang harus benar-benar berujung pada kesimpulan yang sama, bukan sekadar menghasilkan pengamatan berbeda.</li>
<li><strong>Pemilihan dasar pembagian:</strong> gunakan sifat yang relevan terhadap kesimpulan, misalnya paritas, urutan, tanda, atau keanggotaan dalam himpunan.</li>
<li><strong>Penutupan pembuktian:</strong> setelah seluruh kasus selesai, nyatakan bahwa kelengkapan pembagian membuat kesimpulan berlaku untuk semua objek yang dimaksud.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan \(D\) adalah domain dan \(C_1,\ldots,C_k\) adalah kondisi kasus. Pembagian lengkap berarti setiap \(x\in D\) memenuhi sedikitnya satu kondisi \(C_i\); pembagian saling lepas berarti tidak ada \(x\in D\) yang memenuhi dua kondisi berbeda sekaligus.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan \(\forall x\in D,\ Q(x)\), tetapkan \(x\in D\), tunjukkan bahwa \(C_1\lor\cdots\lor C_k\) berlaku, lalu buktikan \(C_i\Rightarrow Q(x)\) untuk setiap \(i\). Akhiri dengan menyatukan hasil cabang: karena setidaknya satu \(C_i\) berlaku bagi \(x\), maka \(Q(x)\) berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buktikan untuk setiap bilangan bulat \(n\), nilai \(n(n+1)\) genap. Jika \(n=2k\), maka \(n(n+1)=2k(2k+1)\), yang habis dibagi 2. Jika \(n=2k+1\), maka \(n(n+1)=(2k+1)(2k+2)=2(2k+1)(k+1)\), juga genap. Latihan: buktikan bahwa untuk setiap bilangan bulat \(n\), \(n^2+n+2\) genap dengan membagi kasus menurut paritas \(n\); tuliskan kedua bentuk \(n\) dan sederhanakan ekspresinya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini mengenalkan kerangka umum pembagian kasus, bukan teknik memilih kasus minimal untuk setiap jenis masalah; pembuktian aritmetika lebih lanjut dapat dirujuk pada Bloch (2011).</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah pemahaman kuantor dan implikasi; kerangka ini menjadi dasar aturan inferensi disjungsi pada subbab berikutnya (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik yang perlu dihindari ialah menganggap dua contoh numerik mewakili seluruh domain tanpa membuktikan bahwa kasus yang dipilih mencakup setiap objek.</p>
</details>
<details>
<summary><h3>B. Aturan inferensi disjungsi (elimination of disjunction) ((P₁ ∨ P₂) → Q)</h3></summary>
<p><strong>Brief:</strong> Aturan eliminasi disjungsi membolehkan kesimpulan \(Q\) ditarik apabila diketahui \(P_1\lor P_2\), lalu \(Q\) dibuktikan dari masing-masing kemungkinan. Rumus \((P_1\lor P_2)\to Q\) menyatakan bahwa disjungsi mengakibatkan \(Q\); dalam praktik pembuktian, dukungannya diberikan oleh dua implikasi cabang, \(P_1\to Q\) dan \(P_2\to Q\). Velleman (2019) menjelaskan penggunaan struktur implikasi dan disjungsi dalam argumen matematis.</p>
<h4>Tujuan</h4><p>Peserta dapat menerapkan eliminasi disjungsi dengan menyatakan premis disjungtif, membuktikan kesimpulan pada tiap cabang, dan menarik kesimpulan bersama.</p>
<h4>Poin bahasan</h4><ul>
<li>Bentuk inferensi: dari \(P_1\lor P_2\), \(P_1\to Q\), dan \(P_2\to Q\), simpulkan \(Q\).</li>
<li>Pada cabang pertama, anggap sementara \(P_1\) benar dan tunjukkan \(Q\); pada cabang kedua, anggap sementara \(P_2\) benar dan tunjukkan \(Q\).</li>
<li>Cabang tidak mengharuskan penulis menentukan terlebih dahulu disjungsi mana yang benar; cukup diketahui bahwa setidaknya satu benar.</li>
<li>Jika terdapat lebih dari dua kemungkinan, pola yang sama dapat diperluas selama setiap kemungkinan tercakup dan masing-masing mengarah ke kesimpulan yang sama.</li>
<li>Bedakan bentuk ini dari pembuktian \(P_1\lor P_2\), yang hanya memerlukan pembuktian salah satu disjungsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Dalam logika klasik, \(P_1\lor P_2\) berarti sedikitnya satu dari \(P_1\) atau \(P_2\) benar. Skema inferensinya ialah \(\bigl((P_1\lor P_2)\land(P_1\to Q)\land(P_2\to Q)\bigr)\to Q\).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis premis \(P_1\lor P_2\), lalu susun dua subpembuktian: \(P_1\vdash Q\) dan \(P_2\vdash Q\). Karena setiap kemungkinan dalam disjungsi membawa ke \(Q\), eliminasi disjungsi memberikan \(Q\); jika salah satu cabang gagal, inferensi belum lengkap.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: jika \(x\) bilangan real dan \(x=2\) atau \(x=-2\), maka \(x^2=4\). Pada kasus \(x=2\), diperoleh \(x^2=2^2=4\); pada kasus \(x=-2\), diperoleh \(x^2=(-2)^2=4\). Karena salah satu dari dua kasus berlaku, kesimpulannya \(x^2=4\). Latihan: dari \(P\lor R\), \(P\to S\), dan \(R\to S\), tuliskan urutan tiga langkah yang membenarkan kesimpulan \(S\), serta jelaskan mengapa kedua implikasi diperlukan.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas eliminasi disjungsi untuk argumen proposisional sederhana, bukan sistem pembuktian formal lengkap atau perbedaan logika klasik dan intuisionistik secara terperinci.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah memahami implikasi dan disjungsi; penerapannya pada pembagian paritas dan tanda bilangan dibahas pada subbab C (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik ialah membuktikan \(Q\) hanya pada kasus \(P_1\), lalu menyimpulkannya dari \(P_1\lor P_2\) tanpa menangani kemungkinan \(P_2\).</p>
</details>
<details>
<summary><h3>C. Contoh pemisahan berbasis paritas dan tanda bilangan</h3></summary>
<p><strong>Brief:</strong> Paritas dan tanda bilangan menyediakan pembagian kasus yang lazim karena keduanya mengubah bentuk atau perilaku aljabar objek yang diperiksa. Pembagian harus tetap disesuaikan dengan domain: bilangan bulat dapat dibagi menjadi genap dan ganjil, sedangkan bilangan real dapat dibagi menurut tanda dengan memperhatikan kasus nol. Rosen (2019) menggunakan paritas dan sifat bilangan sebagai perangkat dasar dalam penalaran diskret.</p>
<h4>Tujuan</h4><p>Peserta dapat memilih pembagian paritas atau tanda yang mencakup domain, lalu membuktikan pernyataan sederhana dengan perhitungan yang sah pada setiap kasus.</p>
<h4>Poin bahasan</h4><ul>
<li>Setiap bilangan bulat \(n\) tepat salah satu berbentuk \(2k\) atau \(2k+1\), dengan \(k\) bilangan bulat.</li>
<li>Untuk bilangan real, pembagian \(x\geq 0\) dan \(x&lt;0\) lengkap; pembagian \(x&gt;0\) dan \(x&lt;0\) tidak mencakup \(x=0\).</li>
<li>Gunakan bentuk definisional paritas dalam aljabar, bukan kesan dari beberapa nilai yang dicoba.</li>
<li>Pastikan setiap manipulasi mempertahankan asumsi cabang, khususnya saat mengalikan atau membagi dengan bilangan bertanda.</li>
<li>Contoh paritas dan tanda berfungsi sebagai model; kasus lain mungkin memerlukan pembagian menurut residu atau urutan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan bulat \(n\) genap jika \(n=2k\) untuk suatu \(k\in\mathbb Z\), dan ganjil jika \(n=2k+1\) untuk suatu \(k\in\mathbb Z\). Bilangan real \(x\) nonnegatif jika \(x\geq0\), dan negatif jika \(x&lt;0\).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pernyataan tentang bilangan bulat, tetapkan \(n=2k\) atau \(n=2k+1\), kemudian substitusikan ke ekspresi yang akan diperiksa. Untuk pernyataan tentang bilangan real, pisahkan \(x\geq0\) dan \(x&lt;0\), lalu gunakan sifat urutan yang sesuai pada setiap kasus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buktikan \(x^2\geq0\) untuk semua \(x\in\mathbb R\). Jika \(x\geq0\), perkalian \(x\cdot x\) menghasilkan \(x^2\geq0\). Jika \(x&lt;0\), maka \(-x&gt;0\), sehingga \(x^2=(-x)^2&gt;0\); kedua kasus memberi \(x^2\geq0\). Latihan: buktikan bahwa jumlah dua bilangan bulat ganjil adalah genap dengan menulis keduanya sebagai \(2a+1\) dan \(2b+1\), lalu nyatakan bilangan bulat yang menjadi faktor 2.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memakai sifat dasar paritas dan urutan real; pembahasan struktur bilangan dan kongruensi modular yang lebih luas dapat dirujuk pada Rosen (2019).</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah definisi bilangan genap, ganjil, serta aturan urutan bilangan real; contoh-contoh ini menerapkan eliminasi disjungsi yang dibahas oleh Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik ialah membagi bilangan real hanya menjadi positif dan negatif, lalu mengabaikan nol sehingga pembagian kasus tidak lengkap.</p>
</details>
<details>
<summary><h3>D. Kapan analisis kasus lebih jernih daripada bukti langsung tunggal</h3></summary>
<p><strong>Brief:</strong> Analisis kasus berguna ketika definisi, operasi, atau struktur masalah berubah menurut kondisi yang dapat dikenali, sehingga satu rantai argumen langsung menjadi rumit atau menyembunyikan alasan penting. Teknik ini bukan pilihan otomatis: jika satu argumen langsung singkat dan berlaku seragam, pemecahan kasus dapat menambah beban tanpa manfaat. Hammack (2018) menyajikan berbagai strategi pembuktian yang membantu memilih bentuk argumen sesuai struktur pernyataan.</p>
<h4>Tujuan</h4><p>Peserta dapat membandingkan bukti langsung tunggal dengan analisis kasus dan memberikan alasan matematis yang jelas untuk memilih salah satunya.</p>
<h4>Poin bahasan</h4><ul>
<li>Analisis kasus cocok ketika masalah memuat kondisi “jika ... maka ...” yang mengubah metode perhitungan atau bentuk objek.</li>
<li>Gunakan kasus untuk mengisolasi hambatan: tanda yang menentukan arah ketaksamaan, sisa pembagian, atau pilihan pada definisi nilai mutlak.</li>
<li>Bukti langsung tunggal lebih jernih jika manipulasi yang sama berlaku tanpa perubahan untuk seluruh objek.</li>
<li>Nilai kejernihan dari keterlacakan alasan, bukan dari banyaknya subjudul atau jumlah baris.</li>
<li>Hindari membagi berdasarkan ciri yang tidak berpengaruh pada pembuktian; setiap kasus seharusnya memiliki fungsi yang dapat dijelaskan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Bukti langsung menunjukkan kesimpulan dari asumsi melalui rangkaian implikasi yang sah. Analisis kasus menambahkan pembagian domain berdasarkan kondisi \(C_i\), kemudian membuktikan kesimpulan pada tiap cabang yang mencakup domain.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji calon pembagian dengan tiga pertanyaan: apakah kasusnya lengkap, apakah alasan dalam tiap cabang lebih sederhana, dan apakah kesimpulannya sama? Jika satu manipulasi seragam membuktikan \(P\to Q\), gunakan bukti langsung; jika langkah kunci bergantung pada \(C_i\), tulis pembuktian per kasus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk membuktikan \(|x|\geq0\) bagi \(x\in\mathbb R\), analisis kasus langsung mengikuti definisi: jika \(x\geq0\), \(|x|=x\geq0\); jika \(x&lt;0\), \(|x|=-x&gt;0\). Pemisahan ini jernih karena definisi nilai mutlak berubah pada tanda nol. Latihan: buktikan \(x\leq |x|\) untuk semua \(x\in\mathbb R\); gunakan kasus \(x\geq0\) dan \(x&lt;0\), lalu tuliskan satu alasan pada setiap kasus.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memberi kriteria praktis pemilihan strategi, bukan prosedur mekanis yang menjamin satu metode selalu paling singkat; strategi bukti lain dibahas dalam Hammack (2018).</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah kemampuan membaca definisi yang bersyarat; setelah menguasai pemilihan kasus, peserta dapat memeriksa kemungkinan memanfaatkan simetri melalui WLOG pada subbab E (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik ialah membuat banyak kasus berdasarkan nilai tertentu yang kebetulan muncul, padahal pembuktian yang sama berlaku seragam untuk seluruh domain.</p>
</details>
<details>
<summary><h3>E. Pengenalan teknik 'tanpa mengurangi keumuman' (WLOG) secara hati-hati</h3></summary>
<p><strong>Brief:</strong> Ungkapan “tanpa mengurangi keumuman” atau WLOG digunakan ketika simetri masalah memungkinkan satu susunan mewakili susunan lain yang setara. Penggunaannya sah hanya setelah penulis menjelaskan transformasi atau pertukaran yang mempertahankan asumsi dan kesimpulan; jika tidak, satu kasus yang diabaikan mungkin menghasilkan perilaku berbeda. Velleman (2019) menekankan perlunya mendukung setiap langkah pembuktian dengan alasan yang jelas.</p>
<h4>Tujuan</h4><p>Peserta dapat menentukan apakah pertukaran variabel membenarkan penggunaan WLOG dengan memeriksa simetri asumsi, kesimpulan, dan domain.</p>
<h4>Poin bahasan</h4><ul>
<li>WLOG dapat dipakai ketika kasus-kasus yang dipertukarkan setara oleh simetri yang mempertahankan kebenaran pernyataan.</li>
<li>Untuk variabel real \(a,b\), pembagian \(a\leq b\) atau \(b\leq a\) lengkap; kesamaan \(a=b\) memenuhi kedua kondisi.</li>
<li>Jika kesimpulan simetris terhadap pertukaran \(a\) dan \(b\), membuktikan kasus \(a\leq b\) dapat mencukupi setelah kesetaraan kasus dijelaskan.</li>
<li>Jika asumsi atau kesimpulan tidak simetris, pertukaran variabel belum tentu mempertahankan masalah dan kedua kasus mungkin harus dibuktikan.</li>
<li>WLOG tidak menghapus kewajiban membuktikan bahwa kasus yang dipilih benar-benar mewakili seluruh kemungkinan.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Suatu pernyataan bersimetri terhadap pertukaran \(a\) dan \(b\) jika mengganti \(a\) dengan \(b\) serta \(b\) dengan \(a\) tidak mengubah kebenaran pernyataan. WLOG berarti pembatasan pada satu susunan diperbolehkan karena susunan lain dapat dipetakan ke susunan itu tanpa mengubah sasaran pembuktian.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebelum menulis WLOG, nyatakan dua susunan yang mungkin, tunjukkan bahwa setidaknya satu selalu berlaku, lalu buktikan bahwa pertukaran yang mengubah susunan kedua menjadi susunan pertama mempertahankan hipotesis dan kesimpulan. Jika salah satu pemeriksaan gagal, tangani susunan yang tersisa sebagai kasus tersendiri.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buktikan \(\max(a,b)\geq(a+b)/2\) untuk \(a,b\in\mathbb R\). Karena pertukaran \(a,b\) tidak mengubah kedua ruas, tanpa mengurangi keumuman anggap \(a\leq b\); maka \(\max(a,b)=b\), dan \(b\geq(a+b)/2\) setara dengan \(2b\geq a+b\), yakni \(b\geq a\), yang benar. Latihan: untuk \(a,b\in\mathbb R\), buktikan \(\min(a,b)\leq(a+b)/2\); nyatakan mengapa pertukaran \(a,b\) membenarkan anggapan \(a\leq b\), kemudian selesaikan ketaksamaannya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memperkenalkan WLOG melalui pertukaran dua variabel, bukan simetri pada objek geometri, permutasi umum, atau pembuktian kesetaraan kelas objek secara formal.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah analisis kasus berdasarkan urutan dan pemahaman kesetaraan ekspresi; pengembangan argumen tentang simetri dan strategi pembuktian dapat dirujuk pada Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik ialah menulis “tanpa mengurangi keumuman, anggap \(a\leq b\)” ketika kesimpulan tidak simetris dan pertukaran \(a,b\) belum terbukti mempertahankan sasaran.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Analisis kasus dua kemungkinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membuktikan pernyataan dengan membagi domain menjadi dua kasus yang saling lepas dan mencakup semua kemungkinan. Fokusnya ialah menyatakan kasus secara tepat, membuktikan kesimpulan pada masing-masing kasus, lalu menyatukannya tanpa mengabaikan syarat atau batas domain. Rujukan utama untuk struktur pembuktian dan analisis kasus ialah <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Struktur bukti dua kasus saling lepas dan lengkap (P ∨ ¬P)</h3></summary>
<p><strong>Brief:</strong> Bagian ini memperkenalkan pola bukti langsung yang membagi persoalan menjadi kasus ketika suatu proposisi benar dan kasus ketika proposisi itu tidak benar. Pembagian tersebut sah jika kedua kasus tidak mungkin terjadi bersamaan dan salah satunya pasti terjadi dalam domain yang sedang dibahas.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyusun bukti dua kasus dengan menyatakan pemisah kasus, membuktikan kesimpulan pada tiap kasus, dan menuliskan kesimpulan umum yang mengikuti dari keduanya.</p>
<h4>Poin bahasan</h4><ul><li>Untuk proposisi $P$, hukum tengah terkecuali menyatakan bahwa $P \lor \neg P$ benar dalam logika klasik; bentuk ini memberi dua kemungkinan yang saling lepas.</li><li>Setiap kasus harus diperiksa menggunakan asumsi kasusnya sendiri. Jika kasus pertama mengasumsikan $P$ dan kasus kedua mengasumsikan $\neg P$, keduanya tidak boleh dicampur tanpa alasan.</li><li>Jika sasaran adalah $Q$, bukti harus menghasilkan $Q$ dari masing-masing kasus: dari $P$ diperoleh $Q$, dan dari $\neg P$ juga diperoleh $Q$; barulah disimpulkan $Q$ tanpa syarat tambahan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembagian kasus adalah pemisahan domain pernyataan menjadi beberapa kondisi yang bersama-sama mencakup seluruh domain. Untuk dua kasus komplementer, bentuknya $P \lor \neg P$; saling lepas berarti $P \land \neg P$ mustahil, sedangkan lengkap berarti tidak ada keadaan di luar kedua kasus itu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $Q$, tulis: “Ambil sembarang objek dalam domain; ada dua kasus, $P$ atau $\neg P$.” Buktikan $Q$ di bawah asumsi $P$, buktikan lagi $Q$ di bawah asumsi $\neg P$, kemudian simpulkan bahwa $Q$ berlaku bagi objek tersebut; pola penyusunan bukti kasus dibahas oleh Velleman (2019).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk setiap bilangan bulat $n$, buktikan $n^2 \ge 0$ dengan kasus $n \ge 0$ dan $n &lt; 0$. Jika $n \ge 0$, kuadratnya tidak negatif; jika $n &lt; 0$, maka $-n &gt; 0$ dan $n^2=(-n)^2 \ge 0$. Jadi, $n^2 \ge 0$ untuk semua bilangan bulat. Latihan: buktikan dengan dua kasus $a \ge b$ dan $a &lt; b$ bahwa untuk setiap bilangan bulat $a,b$, berlaku $a \ne b$ atau $a=b$; tuliskan alasan kelengkapan kasusnya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membatasi pembahasan pada dua kasus komplementer dalam logika klasik, bukan pada pembuktian dengan pembagian banyak kasus atau logika intuisionistik.</p>
<h4>Keterkaitan</h4><p>Pemahaman tentang implikasi, negasi, dan kuantor menjadi prasyarat; pola ini menjadi dasar untuk kasus genap-ganjil dan pembuktian nilai mutlak pada subbab berikutnya (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang harus dihindari ialah memeriksa dua kondisi yang tampak berbeda tetapi tidak mencakup seluruh domain, lalu menyimpulkan bahwa bukti telah berlaku untuk semua objek.</p>
</details>
<details>
<summary><h3>B. Kasus genap (n = 2k) dan kasus ganjil (n = 2k + 1) pada n² + n</h3></summary>
<p><strong>Brief:</strong> Bagian ini menerapkan analisis kasus pada bilangan bulat genap dan ganjil. Kedua bentuk aljabar tersebut memungkinkan ekspresi $n^2+n$ difaktorkan atau disederhanakan secara berbeda, tetapi keduanya menghasilkan kesimpulan yang sama: ekspresi itu genap.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa $n^2+n$ genap untuk setiap bilangan bulat $n$ dengan menuliskan dan memeriksa kasus genap serta ganjil secara terpisah.</p>
<h4>Poin bahasan</h4><ul><li>Setiap bilangan bulat $n$ dapat ditulis sebagai $2k$ atau $2k+1$ untuk suatu bilangan bulat $k$; representasi ini mencakup bilangan negatif, nol, dan positif.</li><li>Pada kasus genap, substitusi $n=2k$ membuat faktor $2$ terlihat langsung dalam hasil.</li><li>Pada kasus ganjil, substitusi $n=2k+1$ juga menghasilkan faktor $2$ setelah penyederhanaan; kesimpulan harus mencakup kedua kasus, bukan hanya salah satunya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan bulat $n$ disebut genap jika ada $k \in \mathbb{Z}$ sehingga $n=2k$, dan disebut ganjil jika ada $k \in \mathbb{Z}$ sehingga $n=2k+1$. Bentuk-bentuk ini merupakan pembagian lengkap dan saling lepas bagi bilangan bulat; pembuktian sifat paritas dengan representasi tersebut selaras dengan metode di Rosen (2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kasus genap, substitusikan $n=2k$: $n^2+n=(2k)^2+2k=4k^2+2k=2(2k^2+k)$. Untuk kasus ganjil, substitusikan $n=2k+1$: $n^2+n=(2k+1)^2+(2k+1)=4k^2+6k+2=2(2k^2+3k+1)$; pada kedua kasus, faktor di luar kurung adalah $2$ dan isi kurung bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $n=5$, sehingga $k=2$ dan $n=2k+1$. Diperoleh $n^2+n=25+5=30=2(15)$, sesuai dengan rumus kasus ganjil. Latihan: buktikan secara terpisah bahwa $n^2+n$ genap ketika $n=-4$ dan ketika $n=-3$, dengan menentukan nilai $k$ pada representasi yang sesuai.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya membuktikan kegenapan $n^2+n$ untuk $n$ bilangan bulat, bukan menggeneralisasi pernyataan ke bilangan real atau ke polinomial lain.</p>
<h4>Keterkaitan</h4><p>Definisi genap dan ganjil menjadi prasyarat langsung; hasil ini menyiapkan penggunaan representasi bilangan bulat pada pembuktian kuadrat modulo empat (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan khusus ialah mengubah $(2k+1)^2$ menjadi $4k^2+1$ dan melupakan suku tengah $4k$, meskipun kesimpulan akhir kebetulan masih dapat tampak benar.</p>
</details>
<details>
<summary><h3>C. Contoh pembuktian bahwa kuadrat bilangan bulat berbentuk 4k atau 4k + 1</h3></summary>
<p><strong>Brief:</strong> Bagian ini menunjukkan bagaimana pembagian bilangan bulat menjadi kasus genap dan ganjil membatasi bentuk kuadratnya. Kesimpulan yang dicari adalah bahwa setiap kuadrat bilangan bulat kongruen dengan $0$ atau $1$ modulo $4$, bukan dengan $2$ atau $3$.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa untuk setiap $n \in \mathbb{Z}$ terdapat $m \in \mathbb{Z}$ sehingga $n^2=4m$ atau $n^2=4m+1$.</p>
<h4>Poin bahasan</h4><ul><li>Jika $n$ genap, tulis $n=2k$; kuadratnya menjadi kelipatan empat.</li><li>Jika $n$ ganjil, tulis $n=2k+1$; pengembangan kuadrat menghasilkan satu ditambah kelipatan empat.</li><li>Simbol $k$ dan $m$ menyatakan bilangan bulat, tetapi tidak harus bernilai sama; penggantian nama variabel membantu membedakan hasil antara dan bentuk kesimpulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan “$n^2$ berbentuk $4m$ atau $4m+1$” berarti ada bilangan bulat $m$ yang memenuhi salah satu persamaan itu. Secara kongruensi, kesimpulan setara dengan $n^2 \equiv 0$ atau $1 \pmod 4$.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika $n=2k$, maka $n^2=4k^2=4m$ dengan $m=k^2$. Jika $n=2k+1$, maka $n^2=4k^2+4k+1=4(k^2+k)+1=4m+1$ dengan $m=k^2+k$; kedua pilihan $m$ bilangan bulat karena tertutup terhadap perkalian dan penjumlahan bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n=7$, ambil $k=3$ sehingga $n^2=49=4(12)+1$; di sini $m=k^2+k=9+3=12$. Latihan: gunakan dua kasus yang sama untuk menuliskan kuadrat $n=-6$ dalam bentuk $4m$ dan kuadrat $n=-5$ dalam bentuk $4m+1$, lalu tentukan $m$ masing-masing.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini membahas bentuk kuadrat modulo empat saja; klasifikasi residu kuadrat untuk modulus lain memerlukan analisis tambahan.</p>
<h4>Keterkaitan</h4><p>Subbab B menyediakan representasi genap-ganjil yang menjadi prasyarat, sedangkan pembuktian melalui kongruensi dapat dikembangkan lebih lanjut dalam pembahasan teori bilangan (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dicegah ialah menyatakan bahwa $k^2+k$ bukan bilangan bulat karena nilainya belum dihitung, padahal untuk $k \in \mathbb{Z}$ jumlah dan hasil kalinya tetap bilangan bulat.</p>
</details>
<details>
<summary><h3>D. Pembuktian sifat nilai mutlak |x| menggunakan kasus x ≥ 0 dan x &lt; 0</h3></summary>
<p><strong>Brief:</strong> Bagian ini menggunakan tanda bilangan real sebagai pemisah kasus untuk membuktikan sifat dasar nilai mutlak. Definisi berbentuk potongan memastikan bahwa nilai mutlak tidak negatif dan bahwa tanda $x$ menentukan rumus yang digunakan.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan dari definisi bahwa $|x| \ge 0$ untuk setiap $x \in \mathbb{R}$ dengan memeriksa kasus $x \ge 0$ dan $x &lt; 0$.</p>
<h4>Poin bahasan</h4><ul><li>Kasus pertama mencakup nol dan bilangan positif; pada bagian ini, nilai mutlak sama dengan bilangan itu sendiri.</li><li>Kasus kedua mencakup semua bilangan negatif; nilai mutlaknya adalah lawan bilangan tersebut, yang bernilai positif.</li><li>Kedua kondisi saling lepas dan lengkap di dalam bilangan real: setiap real tepat memenuhi salah satu kondisi, karena urutan bilangan real bersifat trikotomis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $x \in \mathbb{R}$, nilai mutlak didefinisikan dengan $|x|=x$ jika $x \ge 0$, dan $|x|=-x$ jika $x &lt; 0$. Tanda sama dengan dalam kondisi pertama memasukkan $x=0$, sehingga tidak ada celah antara kedua kasus.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika $x \ge 0$, definisi memberi $|x|=x \ge 0$. Jika $x &lt; 0$, maka $-x &gt; 0$, sehingga definisi memberi $|x|=-x &gt; 0$; dengan menggabungkan keduanya diperoleh $|x| \ge 0$ untuk semua $x \in \mathbb{R}$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $x=-3$, berlaku $x &lt; 0$, sehingga $|x|=-(-3)=3 \ge 0$; untuk $x=0$, kasus $x \ge 0$ memberi $|0|=0$. Latihan: gunakan definisi per kasus untuk menghitung $|-\frac{7}{2}|$ dan $|\frac{4}{3}|$, serta nyatakan kasus yang digunakan untuk masing-masing bilangan.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membuktikan nonnegativitas nilai mutlak dari definisinya, bukan seluruh sifat nilai mutlak seperti ketaksamaan segitiga atau sifat hasil kali.</p>
<h4>Keterkaitan</h4><p>Penguasaan urutan bilangan real dan definisi fungsi menjadi prasyarat; pemisahan domain menurut tanda ini menerapkan pola kasus yang dibahas dalam pembuktian dasar (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik ialah menulis $|x|=-x$ untuk semua $x$, sehingga pada kasus $x&gt;0$ hasilnya justru negatif dan bertentangan dengan definisi.</p>
</details>
<details>
<summary><h3>E. Menyusun kesimpulan terpadu yang berlaku untuk kedua kasus</h3></summary>
<p><strong>Brief:</strong> Bagian ini menekankan penutupan bukti: hasil dari tiap cabang harus dipadukan menjadi pernyataan yang benar bagi seluruh domain. Kesimpulan terpadu tidak sekadar mengulang dua perhitungan, tetapi menjelaskan mengapa kelengkapan kasus membuat sasaran berlaku tanpa syarat.</p>
<h4>Tujuan</h4><p>Pembaca dapat menulis penutup bukti dua kasus yang secara eksplisit menghubungkan hasil tiap kasus dengan kesimpulan universal.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi kembali domain dan sasaran sebelum merangkum hasil, agar kesimpulan tidak meluas ke objek yang tidak dibahas.</li><li>Nyatakan hasil pada kasus pertama dan kasus kedua dengan kondisi masing-masing; jika hasilnya sama, sebutkan bahwa keduanya menghasilkan kesimpulan yang sama.</li><li>Tutup dengan alasan bahwa kasus-kasus tersebut lengkap, misalnya “karena setiap bilangan bulat genap atau ganjil”; hindari menyimpulkan bahwa kedua kondisi harus berlaku sekaligus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika domain $D$ terbagi menjadi $C_1$ dan $C_2$, kelengkapan berarti setiap $x \in D$ memenuhi $C_1$ atau $C_2$, sedangkan sifat saling lepas berarti tidak ada $x \in D$ yang memenuhi keduanya. Bila $Q(x)$ telah dibuktikan pada masing-masing kondisi, maka $Q(x)$ berlaku untuk setiap $x \in D$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan pola penutup: “Pada kasus $C_1$, diperoleh $Q$; pada kasus $C_2$, juga diperoleh $Q$. Karena $C_1$ dan $C_2$ mencakup semua kemungkinan dalam $D$, maka $Q$ berlaku untuk setiap $x \in D$.” Dalam contoh kuadrat modulo empat, kedua hasilnya bukan persamaan yang sama, melainkan disatukan sebagai “$n^2$ berbentuk $4m$ atau $4m+1$”.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk bilangan bulat $n$, kasus genap memberi $n^2=4k^2$, sedangkan kasus ganjil memberi $n^2=4(k^2+k)+1$. Karena setiap bilangan bulat genap atau ganjil, disimpulkan bahwa kuadrat setiap bilangan bulat berbentuk $4m$ atau $4m+1$ untuk suatu $m \in \mathbb{Z}$. Latihan: tulis penutup dua kalimat untuk bukti bahwa $n^2+n$ genap pada subbab B, dengan menyebutkan hasil masing-masing kasus dan alasan cakupannya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas sintesis hasil dua kasus, bukan teknik pembuktian kontradiksi, induksi, atau analisis kasus dengan lebih dari dua cabang.</p>
<h4>Keterkaitan</h4><p>Semua subbab sebelumnya menyediakan contoh pemisahan dan perhitungan per kasus; kebiasaan merumuskan cakupan serta kesimpulan mendukung penyusunan bukti yang runtut (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang harus dihindari ialah menulis “maka berlaku pada kedua kasus” tanpa menunjukkan bahwa hasil pada tiap kasus memang telah dibuktikan dan bahwa pembagian kasus mencakup seluruh domain.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Analisis kasus tiga kemungkinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan cara membuktikan pernyataan dengan membagi seluruh kemungkinan menjadi tiga kasus yang saling lepas dan mencakup semua objek yang dibahas. Pembahasan berfokus pada bilangan bulat, bilangan real, dan pemeriksaan bahwa kesimpulan tiap cabang benar-benar sama. Landasan umum tentang strategi pembuktian dapat dibaca pada <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Partisi bilangan bulat berdasarkan sisa pembagian tiga (3k, 3k+1, 3k+2)</h3></summary>
<p><strong>Brief:</strong> Setiap bilangan bulat dapat ditempatkan tepat pada satu dari tiga kelas sisa modulo 3. Representasi ini menyediakan partisi yang lengkap dan saling lepas untuk pembuktian dengan analisis kasus.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyatakan dan membuktikan bahwa setiap $n\in\mathbb{Z}$ berbentuk $3k$, $3k+1$, atau $3k+2$ untuk suatu $k\in\mathbb{Z}$, serta menentukan kelas sisa dari bilangan bulat yang diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Teorema pembagian: untuk $n\in\mathbb{Z}$ dan bilangan bulat positif $3$, terdapat bilangan bulat tunggal $q,r$ dengan $n=3q+r$ dan $0\le r&lt;3$.</li><li>Nilai sisa yang mungkin hanya $0$, $1$, dan $2$, sehingga diperoleh tiga bentuk $3k$, $3k+1$, dan $3k+2$.</li><li>Kelas-kelas tersebut saling lepas: satu bilangan bulat tidak dapat memiliki dua sisa berbeda saat dibagi 3.</li><li>Nilai $k$ dapat negatif; misalnya $-1=3(-1)+2$, sehingga bentuk partisi tetap berlaku untuk seluruh bilangan bulat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi $a\equiv b\pmod 3$ berarti $3$ membagi $a-b$. Dengan teorema pembagian, setiap $n\in\mathbb{Z}$ kongruen dengan tepat satu anggota himpunan $\{0,1,2\}$ modulo 3 (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis $n=3q+r$ dengan $0\le r&lt;3$, lalu periksa nilai $r$: jika $r=0$, bentuknya $3q$; jika $r=1$, bentuknya $3q+1$; dan jika $r=2$, bentuknya $3q+2$. Untuk membuktikan cakupan, gunakan keberadaan hasil bagi dan sisa; untuk membuktikan keunikan kelas, gunakan keunikan sisa.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n=-7$, diperoleh $-7=3(-3)+2$, jadi $n$ berada pada kelas $3k+2$. Latihan: tuliskan $n=14$ dan $n=-11$ dalam salah satu bentuk tersebut, lalu sebutkan sisanya; jawaban yang diharapkan adalah $14=3(4)+2$ dan $-11=3(-4)+1$.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya membahas partisi menurut sisa pembagian 3, bukan klasifikasi umum dengan modulus sembarang atau sifat keterbagian lanjutan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pembagian bilangan bulat dan notasi kongruensi; hasil partisi ini digunakan pada pembuktian di Subbab B dan sejalan dengan pembahasan keterbagian oleh Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah membatasi $k$ pada bilangan tak negatif, padahal $k$ dapat berupa bilangan bulat negatif.</p>
</details>
<details>
<summary><h3>B. Bukti bahwa n³ − n selalu habis dibagi 3 untuk semua n ∈ ℤ</h3></summary>
<p><strong>Brief:</strong> Klaim dibuktikan dengan membahas tiga bentuk bilangan bulat dari partisi modulo 3. Setiap cabang harus menunjukkan secara eksplisit bahwa hasilnya merupakan kelipatan 3.</p>
<h4>Tujuan</h4><p>Peserta didik dapat membuktikan untuk setiap $n\in\mathbb{Z}$ bahwa $3\mid(n^3-n)$ dengan analisis tiga kasus dan menuliskan faktor kelipatan 3 pada tiap cabang.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan target keterbagian sebagai $n^3-n=3m$ untuk suatu $m\in\mathbb{Z}$.</li><li>Gunakan partisi $n=3k$, $n=3k+1$, atau $n=3k+2$, dengan $k\in\mathbb{Z}$.</li><li>Sederhanakan ekspresi pada masing-masing kasus tanpa mengubah domain $k$.</li><li>Tunjukkan bahwa semua hasil memiliki faktor 3 dan bahwa ketiga kasus mencakup seluruh bilangan bulat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan $3\mid t$ berarti terdapat $m\in\mathbb{Z}$ sehingga $t=3m$. Dalam pembuktian ini, $t=n^3-n$ dan nilai $m$ dapat bergantung pada kasus serta $k$ (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Kasus 1: jika $n=3k$, maka $n^3-n=27k^3-3k=3(9k^3-k)$. Kasus 2: jika $n=3k+1$, maka $n^3-n=27k^3 + 27k^2 + 6k = 3(9k^3 + 9k^2 + 2k)$. Kasus 3: jika $n=3k+2$, maka $n^3-n=27k^3+54k^2+33k+6=3(9k^3+18k^2+11k+2)$; setiap faktor dalam tanda kurung adalah bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n=5=3(1)+2$, diperoleh $5^3-5=120=3(40)$. Latihan: gunakan cabang yang tepat untuk menunjukkan bahwa $n^3-n$ habis dibagi 3 saat $n=-4$; pemeriksaan numerik memberi $-64+4=-60$, tetapi jawaban harus memuat bentuk umum untuk kelas sisa $-4$.</p>
<h4>Batas Cakupan</h4><p>Bukti ini hanya menetapkan keterbagian oleh 3 dan tidak membahas keterbagian oleh 2 atau 6 maupun generalisasi ke pangkat lain.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah partisi modulo 3 pada Subbab A; strategi pembuktian melalui kasus dan keterbagian merupakan materi pembuktian dasar yang juga dibahas oleh Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah menyimpulkan klaim dari beberapa nilai uji, bukan dari tiga bentuk umum yang mencakup semua $n\in\mathbb{Z}$.</p>
</details>
<details>
<summary><h3>C. Penerapan hukum trikotomi bilangan real (x &lt; 0, x = 0, x &gt; 0)</h3></summary>
<p><strong>Brief:</strong> Hukum trikotomi menjamin bahwa setiap bilangan real berada tepat pada satu dari tiga keadaan: negatif, nol, atau positif. Pemisahan ini berguna ketika pembuktian bergantung pada tanda suatu variabel.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menggunakan hukum trikotomi untuk menyusun bukti yang mencakup seluruh $x\in\mathbb{R}$ dan mempertahankan syarat tanda yang diperlukan pada tiap cabang.</p>
<h4>Poin bahasan</h4><ul><li>Untuk setiap bilangan real $x$, tepat satu dari $x&lt;0$, $x=0$, atau $x&gt;0$ berlaku.</li><li>Ketiga keadaan saling lepas, sehingga tidak ada nilai yang menjadi anggota dua kasus sekaligus.</li><li>Operasi pada pertidaksamaan harus memperhatikan tanda pengali; mengalikan dengan bilangan negatif membalik arah pertidaksamaan.</li><li>Kasus $x=0$ perlu diperiksa tersendiri apabila transformasi atau pembagian menggunakan $x$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Hukum trikotomi menyatakan bahwa untuk setiap $x\in\mathbb{R}$, tepat satu pernyataan $x&lt;0$, $x=0$, dan $x&gt;0$ benar. Dalam pembuktian kasus, ketiganya membentuk partisi domain bilangan real (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan tiga cabang berdasarkan tanda $x$, kemudian buktikan target secara terpisah dengan hanya memakai asumsi cabang yang sedang berlaku. Contohnya, untuk membuktikan $x^2\ge 0$, jika $x&lt;0$ maka $x^2=(-x)^2&gt;0$; jika $x=0$ maka $x^2=0$; dan jika $x&gt;0$ maka hasil kali dua bilangan positif memberi $x^2&gt;0$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $x=-3$, cabang negatif memberi $x^2=9&gt;0$; untuk $x=0$, diperoleh $x^2=0$; dan untuk $x=2$, diperoleh $x^2=4&gt;0$. Latihan: buktikan dengan tiga cabang bahwa $x^2+1&gt;0$ untuk setiap $x\in\mathbb{R}$, dengan menyatakan alasan pada masing-masing cabang.</p>
<h4>Batas Cakupan</h4><p>Bagian ini menggunakan trikotomi untuk satu variabel real dan tidak membahas pemisahan berdasarkan interval atau banyak variabel.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah urutan bilangan real dan sifat hasil kali; penerapan ini dapat dilanjutkan ke pembuktian pertidaksamaan yang lebih kompleks, sebagaimana pendekatan logis dalam Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah membagi dengan $x$ tanpa menangani kasus $x=0$ terlebih dahulu.</p>
</details>
<details>
<summary><h3>D. Menjaga kerapian penomoran dan struktur subbukti tiga kasus</h3></summary>
<p><strong>Brief:</strong> Struktur yang konsisten membantu pembaca melihat bahwa asumsi, argumen, dan kesimpulan setiap kasus tersusun dengan jelas. Penomoran yang rapi juga memudahkan pemeriksaan cakupan serta kecocokan simpulan antarcabang.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menulis bukti tiga kasus dengan pengantar partisi, label kasus yang konsisten, subbukti lengkap, dan simpulan yang kembali pada klaim awal.</p>
<h4>Poin bahasan</h4><ul><li>Mulai dengan menyatakan domain objek dan alasan mengapa tiga kasus mencakup domain tersebut.</li><li>Beri label tetap, misalnya Kasus 1, Kasus 2, dan Kasus 3, lalu tuliskan asumsi tiap kasus dengan eksplisit.</li><li>Di dalam setiap kasus, pisahkan substitusi, penyederhanaan, dan penarikan kesimpulan agar alur dapat diaudit.</li><li>Tutup dengan kalimat bahwa ketiga kasus telah mencakup seluruh kemungkinan, sehingga klaim berlaku secara umum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Subbukti kasus adalah argumen yang membuktikan target dengan tambahan asumsi bahwa objek berada pada satu bagian partisi. Label seperti “Kasus 1” merupakan penanda struktur, bukan asumsi matematika tambahan (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan pola: nyatakan partisi; untuk setiap kasus tulis “Andaikan …”; turunkan target; nyatakan hasil kasus; lalu simpulkan dengan kuantor domain yang tepat. Untuk partisi modulo 3, penomoran dapat diikuti tetap dari $n=3k$ hingga $n=3k+2$ dan setiap cabang menggunakan $k\in\mathbb{Z}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh kerangka: “Kasus 1, $n=3k$: …; Kasus 2, $n=3k+1$: …; Kasus 3, $n=3k+2$: …; karena salah satu bentuk berlaku untuk setiap bilangan bulat, klaim terbukti.” Latihan: susun ulang bukti $n^3-n$ pada Subbab B menjadi tiga subbukti berlabel dan tandai baris yang menunjukkan kelipatan 3.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas organisasi argumen tertulis dan tidak menetapkan satu gaya tata letak yang wajib untuk semua penerbit atau sistem notasi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah memahami partisi dan implikasi; keterampilan ini mendukung pembuktian keterbagian pada Subbab B serta penyusunan argumen sistematis menurut Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah melompat dari hasil satu cabang ke klaim universal tanpa menyatakan bahwa semua kemungkinan telah dicakup.</p>
</details>
<details>
<summary><h3>E. Latihan memilih modulus partisi yang tepat (mod 3 vs mod 4)</h3></summary>
<p><strong>Brief:</strong> Modulus dipilih berdasarkan pola yang memengaruhi klaim, bukan sekadar karena pembagian kasus tersedia. Pemilihan yang tepat membuat cabang cukup informatif tanpa menambah kasus yang tidak diperlukan.</p>
<h4>Tujuan</h4><p>Peserta didik dapat memilih partisi modulo 3 atau modulo 4 untuk klaim sederhana tentang sisa, menguraikan alasan pemilihan, dan memeriksa apakah partisi tersebut cukup untuk membuktikan target.</p>
<h4>Poin bahasan</h4><ul><li>Partisi modulo 3 menghasilkan sisa $0,1,2$, sedangkan partisi modulo 4 menghasilkan sisa $0,1,2,3$.</li><li>Jika klaim secara langsung menyebut sisa pembagian 3, gunakan partisi modulo 3; jika membahas sisa pembagian 4 atau bentuk yang bergantung pada genap-ganjil dan kelas tambahan, pertimbangkan modulo 4.</li><li>Jumlah kasus yang lebih sedikit tidak otomatis menjadikan bukti lebih baik jika kasus itu tidak cukup membedakan perilaku ekspresi.</li><li>Sesudah memilih modulus, periksa bahwa tiap substitusi mempertahankan informasi yang diperlukan untuk menyimpulkan target.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk bilangan bulat positif $m$, setiap $n\in\mathbb{Z}$ memiliki bentuk $n=mk+r$ dengan $0\le r&lt;m$. Kelas sisa modulo $m$ menentukan banyak cabang partisi yang tersedia (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi dahulu sifat yang hendak dibuktikan, lalu tentukan apakah sifat itu berubah menurut sisa modulo 3 atau modulo 4; setelah itu tulis seluruh residu dan uji bentuk umum $n=mk+r$. Sebagai contoh, untuk menunjukkan bilangan kuadrat bulat tidak kongruen dengan 2 modulo 4, gunakan empat residu: kuadrat dari residu $0,1,2,3$ berturut-turut kongruen dengan $0,1,0,1$ modulo 4.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n=3$, $n^2=9\equiv1\pmod4$, sesuai hasil pemeriksaan residu modulo 4. Latihan: pilih modulus yang langsung sesuai untuk membuktikan bahwa setiap bilangan bulat kongruen dengan salah satu $0,1,2$ modulo 3; tuliskan semua bentuk dan jelaskan mengapa pilihan itu lebih tepat daripada modulo 4.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membandingkan hanya modulus 3 dan 4 dalam latihan dasar, bukan menyusun prosedur optimal untuk semua klaim aritmetika.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah teorema pembagian dan kongruensi; penerapan lanjutan dapat melibatkan modulus lain ketika bukti membutuhkan lebih banyak informasi residu, sesuai pembahasan kombinatorika diskret oleh Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifiknya ialah memilih modulus 3 hanya karena bab ini membahas tiga kasus, meskipun klaim yang diuji bergantung pada residu modulo 4.</p>
</details>
<details>
<summary><h3>F. Verifikasi kesamaan klaim akhir di ketiga cabang kasus</h3></summary>
<p><strong>Brief:</strong> Setelah membuktikan tiap cabang, penulis perlu memastikan bahwa semua cabang benar-benar menghasilkan klaim akhir yang sama. Langkah ini mencegah bukti tampak lengkap padahal simpulan antarkasus berbeda atau tidak menjawab target.</p>
<h4>Tujuan</h4><p>Peserta didik dapat membandingkan keluaran tiga subbukti, memastikan tiap keluaran mengimplikasikan satu pernyataan target yang sama, dan menuliskan simpulan universal yang sesuai dengan domain.</p>
<h4>Poin bahasan</h4><ul><li>Tuliskan target utama sebelum memulai kasus, misalnya $P(n)$, agar simpulan tiap cabang memiliki acuan yang tetap.</li><li>Catat hasil tiap cabang dalam bentuk yang dapat dibandingkan, misalnya $n^3-n=3m$ dengan $m\in\mathbb{Z}$.</li><li>Nilai $m$ tidak harus sama pada semua kasus; yang harus sama adalah bentuk klaim keterbagian yang dibuktikan.</li><li>Pastikan setiap cabang menyatakan hasil untuk setiap nilai parameter pada cabang itu, bukan hanya untuk satu contoh numerik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika domain dipartisi menjadi $C_1,C_2,C_3$, pembuktian kasus atas $P(n)$ harus menunjukkan $n\in C_i\Rightarrow P(n)$ untuk setiap $i\in\{1,2,3\}$. Kesimpulan gabungannya ialah $P(n)$ untuk setiap objek dalam domain yang tercakup (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel pemeriksaan dengan kolom kasus, bentuk asumsi, hasil aljabar, dan hubungan ke target; tandai setiap baris hanya jika hasilnya mengimplikasikan target yang sama. Pada bukti Subbab B, nilai pengali 3 boleh berbeda, tetapi ketiga baris harus menghasilkan pernyataan “terdapat bilangan bulat $m$ sehingga $n^3-n=3m$.”</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n=3k+1$, pengalinya ialah $m=9k^3+9k^2+3k\in\mathbb{Z}$; untuk $n=3k+2$, pengalinya ialah $m=9k^3+18k^2+11k+2\in\mathbb{Z}$. Latihan: periksa ketiga ekspresi pada Subbab B dan tuliskan satu bentuk target bersama; jawaban harus menyatakan keterbagian oleh 3, bukan kesamaan nilai pengali pada semua kasus.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memeriksa kesatuan kesimpulan dan tidak menggantikan pemeriksaan aljabar rinci atau pembuktian bahwa partisi mencakup domain.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah bukti kasus yang tersusun pada Subbab D; pemeriksaan target bersama mendukung penulisan argumen valid dan keterlacakan implikasi sebagaimana ditekankan oleh Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menuntut ekspresi perantara identik pada semua cabang, padahal cukup setiap cabang membuktikan klaim akhir yang sama.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Analisis kasus pada pertidaksamaan dan nilai mutlak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membagi persoalan pertidaksamaan menjadi kasus-kasus yang saling mencakup, menyelesaikan tiap kasus dengan syarat yang sesuai, lalu menggabungkan hasil yang valid. Pembahasan dibatasi pada bilangan real, pertidaksamaan dasar, nilai mutlak, dan pembagian dengan perhatian khusus pada domain. Rujukan umum tentang strategi pembuktian: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Penyelesaian pertidaksamaan dengan titik kritis pembuat nol</h3></summary>
<p><strong>Brief:</strong> Titik kritis membantu menentukan tempat ekspresi berubah tanda. Dengan membagi garis bilangan pada titik-titik tersebut, setiap interval dapat diperiksa secara terpisah tanpa mengabaikan titik batas.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyelesaikan pertidaksamaan rasional sederhana dengan mengidentifikasi titik pembuat nol pembilang dan penyebut, lalu menyusun himpunan solusi yang tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik pembuat nol pembilang dapat menjadi anggota solusi, bergantung pada tanda pertidaksamaan.</li>
<li>Titik pembuat nol penyebut tidak termasuk domain dan tidak boleh dimasukkan ke himpunan solusi.</li>
<li>Urutkan seluruh titik kritis pada garis bilangan, lalu periksa tanda ekspresi di tiap interval.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik kritis untuk ekspresi rasional adalah titik yang membuat pembilang atau penyebut bernilai nol. Untuk \(f(x)=\frac{p(x)}{q(x)}\), domain mensyaratkan \(q(x)\ne 0\); tanda \(f(x)\) hanya diperiksa pada bagian domain tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan pembilang dan penyebut, catat akar pembilang serta penyebut, lalu bagi garis bilangan menurut urutan titik itu. Tentukan tanda pada setiap interval dan uji titik pembuat nol pembilang secara terpisah; titik pembuat nol penyebut selalu dikeluarkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selesaikan \(\frac{x-2}{x+1}\ge 0\). Titik kritisnya \(2\) dan \(-1\), dengan \(x\ne-1\). Pada interval \((-\infty,-1)\), hasil bagi positif; pada \((-1,2)\), negatif; dan pada \((2,\infty)\), positif. Karena tanda yang diminta tidak negatif, solusinya \((-\infty,-1)\cup[2,\infty)\). Latihan terukur: tentukan himpunan solusi \(\frac{x+3}{x-1}<0\) dan nyatakan titik yang dikeluarkan dari domain.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini hanya menggunakan faktorisasi dan uji tanda untuk pertidaksamaan rasional dasar; metode grafik dan analisis polinom tingkat tinggi dibahas pada materi aljabar lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah pemfaktoran dan operasi pada bilangan real, sedangkan gagasan pemeriksaan kasus mendukung pembuktian pertidaksamaan berikutnya (Hammack, 2018).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah memasukkan titik yang membuat penyebut nol atau menerima titik pembilang nol pada pertidaksamaan ketat.</p>
</details>
<details>
<summary><h3>B. Bukti ketaksamaan segitiga |x + y| ≤ |x| + |y| lewat empat/dua kasus</h3></summary>
<p><strong>Brief:</strong> Ketaksamaan segitiga dapat dibuktikan dengan memeriksa tanda \(x\) dan \(y\) secara terpisah, atau dengan memakai batas bawah dan batas atas yang berlaku bagi setiap bilangan real. Kedua pendekatan menunjukkan mengapa hasilnya berlaku tanpa mengasumsikan tanda variabel.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan \(|x+y|\le |x|+|y|\) untuk semua \(x,y\in\mathbb R\) melalui pembagian kasus yang lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat kasus tanda: \(x,y\) sama-sama tidak negatif, sama-sama tidak positif, atau bertanda berlawanan dalam dua urutan.</li>
<li>Versi dua kasus dapat dibuat dengan memisahkan \(x+y\ge0\) dan \(x+y&lt;0\).</li>
<li>Nilai mutlak mengukur jarak dari nol dan selalu memenuhi \(-|t|\le t\le|t|\).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk \(t\in\mathbb R\), nilai mutlak didefinisikan oleh \(|t|=t\) jika \(t\ge0\), dan \(|t|=-t\) jika \(t&lt;0\). Ketaksamaan segitiga menyatakan bahwa besar jumlah dua bilangan tidak melebihi jumlah besar masing-masing bilangan (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dalam bukti empat kasus, gunakan definisi nilai mutlak sesuai tanda \(x\) dan \(y\). Cara dua kasus lebih ringkas: jika \(x+y\ge0\), maka \(|x+y|=x+y\le|x|+|y|\); jika \(x+y&lt;0\), maka \(|x+y|=-(x+y)\le|x|+|y|\), karena \(x\le|x|\), \(y\le|y|\), \(-x\le|x|\), dan \(-y\le|y|\).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk \(x=-3\) dan \(y=5\), diperoleh \(|x+y|=|2|=2\), sedangkan \(|x|+|y|=3+5=8\), sehingga \(2\le8\). Latihan terukur: buktikan ketaksamaan untuk \(x\ge0\) dan \(y&lt;0\) dengan memakai definisi nilai mutlak, lalu uji pada \(x=4,y=-7\).</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini berlaku untuk bilangan real dan tidak membahas generalisasi norma pada ruang vektor atau kasus kesamaan secara lengkap.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah definisi nilai mutlak dan urutan bilangan real; pembagian kasus sebagai teknik pembuktian sejalan dengan pembahasan strategi bukti dasar (Bloch, 2011).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan spesifiknya ialah menyimpulkan \(|x+y|=|x|+|y|\) untuk semua tanda, padahal kesamaan hanya terjadi pada keadaan tertentu.</p>
</details>
<details>
<summary><h3>C. Kasus positif, negatif, dan nol pada perkalian serta pembagian</h3></summary>
<p><strong>Brief:</strong> Tanda faktor menentukan apakah perkalian atau pembagian mempertahankan atau membalik arah pertidaksamaan. Pemisahan kasus positif, negatif, dan nol mencegah penerapan aturan tanda secara keliru.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menentukan arah pertidaksamaan setelah mengalikan atau membagi kedua ruas dengan suatu bilangan, dengan memeriksa tanda bilangan tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mengalikan kedua ruas dengan bilangan positif mempertahankan arah pertidaksamaan.</li>
<li>Mengalikan kedua ruas dengan bilangan negatif membalik arah pertidaksamaan.</li>
<li>Bilangan nol tidak dapat menjadi pembagi, dan perkalian dengan nol dapat menghilangkan informasi pertidaksamaan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika \(a&lt;b\), maka \(ac&lt;bc\) untuk \(c&gt;0\), sedangkan \(ac&gt;bc\) untuk \(c&lt;0\). Untuk \(c=0\), kedua hasil kali sama, sehingga tidak diperoleh pertidaksamaan ketat yang setara (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sebelum mengalikan atau membagi kedua ruas dengan \(c\), tentukan apakah \(c&gt;0\), \(c&lt;0\), atau \(c=0\). Pertahankan tanda pertidaksamaan pada kasus positif, balik tanda pada kasus negatif, dan jangan membagi pada kasus nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari \(-2x&lt;6\), pembagian kedua ruas dengan \(-2\) membalik tanda, sehingga \(x&gt;-3\). Sebaliknya, jika \(2x&lt;6\), pembagian dengan \(2&gt;0\) mempertahankan tanda dan memberi \(x&lt;3\). Latihan terukur: selesaikan \(-5x\ge10\), lalu jelaskan perubahan arah tanda dan uji nilai \(x=-2\).</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas perkalian dan pembagian dengan faktor bilangan real yang tandanya diketahui, bukan manipulasi pertidaksamaan dengan faktor variabel yang tandanya belum ditentukan.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah sifat urutan pada bilangan real; aturan tanda ini diperlukan ketika menyelesaikan kasus nilai mutlak dan pertidaksamaan rasional (Velleman, 2019).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah membagi dengan bilangan negatif tetapi tetap mempertahankan arah tanda pertidaksamaan.</p>
</details>
<details>
<summary><h3>D. Memeriksa syarat domain x ≠ 0 sebelum membagi pertidaksamaan</h3></summary>
<p><strong>Brief:</strong> Pembagian dengan ekspresi yang memuat variabel memerlukan pemeriksaan domain dan tanda pembagi. Jika pembagi dapat bernilai nol atau berubah tanda, penyelesaian harus dipisah menjadi kasus yang sesuai sebelum operasi dilakukan.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan syarat \(x\ne0\) sebelum membagi dengan \(x\), serta membagi penyelesaian berdasarkan tanda \(x\) apabila arah pertidaksamaan bergantung padanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan atau pertidaksamaan yang memuat \(\frac{1}{x}\) hanya terdefinisi untuk \(x\ne0\).</li>
<li>Kasus \(x&gt;0\) dan \(x&lt;0\) memiliki aturan arah tanda yang berbeda saat membagi dengan \(x\).</li>
<li>Kasus nol harus dikeluarkan sebelum pembagian, bukan ditambahkan kembali sesudahnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Domain adalah himpunan nilai variabel yang membuat setiap ekspresi dalam pernyataan terdefinisi. Pada pembagian dengan \(x\), syarat domainnya \(x\ne0\); syarat ini tetap berlaku meskipun manipulasi berikutnya menghilangkan bentuk pecahan (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyelesaikan pertidaksamaan yang akan dibagi dengan \(x\), tuliskan dahulu \(x\ne0\), kemudian pecah menjadi \(x&gt;0\) dan \(x&lt;0\). Lakukan pembagian pada tiap kasus secara terpisah, pertahankan arah tanda pada kasus positif dan balik arah tanda pada kasus negatif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selesaikan \(x^2&gt;x\). Pindahkan ruas sehingga \(x^2-x&gt;0\), lalu faktorkan \(x(x-1)&gt;0\). Titik kritis \(0\) dan \(1\) membagi garis bilangan; hasil kali positif pada \(x&lt;0\) atau \(x&gt;1\), jadi solusinya \((-\infty,0)\cup(1,\infty)\). Titik \(0\) dikeluarkan karena menghasilkan nol, bukan nilai positif. Latihan terukur: tentukan solusi \(x^2\le2x\) dan jelaskan status \(x=0\) serta \(x=2\).</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini tidak membahas pertidaksamaan yang pembaginya polinom berderajat tinggi selain sebagai alasan untuk memeriksa domain dan tanda pada materi lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah aturan tanda perkalian dan pembagian; pemeriksaan domain melengkapi strategi penyelesaian dengan titik kritis (Rosen, 2019).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan spesifiknya ialah membagi dengan \(x\) seolah-olah \(x\) pasti positif, padahal \(x\) dapat negatif atau nol.</p>
</details>
<details>
<summary><h3>E. Menggabungkan himpunan solusi akhir dari seluruh kasus valid</h3></summary>
<p><strong>Brief:</strong> Setelah setiap kasus diselesaikan, hasilnya perlu digabungkan dengan operasi himpunan yang sesuai. Penggabungan hanya sah jika kasus-kasus itu mencakup seluruh kemungkinan yang relevan dan setiap nilai tetap memenuhi syarat awal.</p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatukan solusi dari kasus-kasus yang saling mencakup sambil mengecualikan nilai yang tidak memenuhi domain atau pertidaksamaan asal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kasus alternatif digabungkan dengan gabungan himpunan, ditulis \(\cup\).</li>
<li>Syarat yang harus berlaku serentak diterapkan dengan irisan, ditulis \(\cap\).</li>
<li>Uji kembali kandidat batas dan nilai yang dikeluarkan agar hasil akhir sesuai dengan pernyataan awal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gabungan \(A\cup B\) memuat unsur yang berada di \(A\) atau di \(B\), sedangkan irisan \(A\cap B\) memuat unsur yang berada di keduanya. Dalam analisis kasus, hasil tiap kasus alternatif digabungkan, lalu dibatasi oleh domain dan syarat lain yang berlaku (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis syarat domain, susun kasus yang mencakup semua kemungkinan, dan selesaikan tiap kasus. Bentuk solusi sementara sebagai gabungan hasil kasus, kemudian ambil irisan dengan domain dan verifikasi pada pertidaksamaan asal, terutama pada titik batas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Selesaikan \(|x-1|\le2\). Dari definisi nilai mutlak, \(-2\le x-1\le2\), sehingga \(-1\le x\le3\) dan solusi akhirnya \([-1,3]\). Sebagai pemeriksaan berbasis kasus, untuk \(x\ge1\) diperoleh \(x-1\le2\), yakni \(1\le x\le3\); untuk \(x&lt;1\) diperoleh \(1-x\le2\), yakni \(-1\le x&lt;1\). Gabungannya \([-1,3]\). Latihan terukur: selesaikan \(|2x+1|&gt;3\) dengan dua kasus dan tulis hasil akhirnya sebagai gabungan interval.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini berfokus pada penggabungan interval dan pemeriksaan kembali untuk pertidaksamaan real sederhana, bukan pada algoritme umum untuk sistem pertidaksamaan nonlinear.</p>
<h4>Keterkaitan</h4>
<p>Prasyaratnya adalah notasi interval, nilai mutlak, dan penyelesaian tiap kasus; pemeriksaan kelengkapan kasus merupakan bagian penting dari penalaran pembuktian (Hammack, 2018).</p>
<h4>Kesalahan umum</h4>
<p>Kesalahan yang sering terjadi ialah mengiriskan hasil dari dua kasus alternatif sehingga solusi yang sah justru hilang.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Memastikan partisi kasus lengkap dan saling lepas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memastikan bahwa pembagian kasus mencakup seluruh domain pembuktian dan, bila diperlukan, tidak memiliki irisan. Fokusnya adalah memvalidasi rancangan pembuktian sebelum kesimpulan ditulis. Rujukan utama: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Syarat gabungan seluruh kasus mencakup semesta domain (exhaustive)</h3></summary>
<p><strong>Brief:</strong> Kasus disebut lengkap apabila setiap objek dalam domain yang sedang dipertimbangkan termasuk sekurang-kurangnya dalam satu kasus. Untuk membuktikan pernyataan dengan pembagian kasus, penulis perlu menetapkan domain terlebih dahulu, lalu memastikan bahwa gabungan himpunan kasus sama dengan domain itu; prinsip penguraian kasus ini selaras dengan pembahasan pembuktian dan kuantor dalam Hammack (2018).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menguji kelengkapan suatu pembagian kasus dengan menyatakan domain dan membuktikan bahwa gabungan semua himpunan kasusnya sama dengan domain tersebut.</p>
<h4>Poin bahasan</h4><ul><li>Semesta domain menentukan objek yang wajib tercakup, misalnya bilangan bulat, bilangan real, atau pasangan terurut.</li><li>Untuk himpunan kasus $C_1,\ldots,C_n$ dalam domain $D$, syarat lengkap adalah $D=\bigcup_{i=1}^{n}C_i$.</li><li>Pemeriksaan dapat dilakukan dengan mengambil objek sembarang $x\in D$ dan menunjukkan bahwa setidaknya satu kondisi kasus berlaku.</li><li>Kelengkapan tidak sama dengan saling lepas: dua kasus boleh tumpang tindih dan tetap lengkap.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan $D$ adalah domain dan $C_1,\ldots,C_n\subseteq D$ adalah himpunan kasus. Pembagian kasus bersifat <em>exhaustive</em> pada $D$ jika $D=\bigcup_{i=1}^{n}C_i$, atau secara ekuivalen setiap $x\in D$ memenuhi sedikitnya satu kondisi kasus.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan domain secara eksplisit, lalu buktikan inklusi $D\subseteq\bigcup_i C_i$ dengan objek sembarang; inklusi sebaliknya otomatis berlaku jika setiap $C_i\subseteq D$. Untuk kasus yang ditentukan oleh predikat, periksa apakah setiap objek memenuhi disjungsi $P_1(x)\lor\cdots\lor P_n(x)$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $D=\mathbb Z$, ambil $C_1=\{n\in\mathbb Z:n\leq 0\}$ dan $C_2=\{n\in\mathbb Z:n\geq 1\}$. Setiap bilangan bulat memenuhi tepat salah satu kondisi karena bilangan bulat tidak berada di antara $0$ dan $1$, sehingga $C_1\cup C_2=\mathbb Z$. Latihan: untuk $D=\mathbb R$, uji apakah $C_1=\{x:x<0\}$ dan $C_2=\{x:x\geq 0\}$ lengkap; tuliskan satu argumen yang membuktikan keputusanmu.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa cakupan domain, bukan membuktikan bahwa kesimpulan yang diperoleh pada tiap kasus benar; pembuktian per kasus dibahas dalam materi pembuktian langsung.</p>
<h4>Keterkaitan</h4><p>Pemahaman himpunan dan kuantor menjadi prasyarat, sedangkan pemeriksaan irisan kasus pada Subbab B melengkapi uji cakupan ini (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menganggap daftar kasus lengkap hanya karena tampak berurutan, padahal domain atau objek yang tidak tercakup belum diperiksa secara formal.</p>
</details>
<details>
<summary><h3>B. Manfaat kasus saling lepas (mutually exclusive) untuk efisiensi bukti</h3></summary>
<p><strong>Brief:</strong> Kasus saling lepas tidak mempunyai anggota bersama, sehingga satu objek tidak perlu ditangani berulang kali dalam pembagian tersebut. Sifat ini dapat membuat pembuktian, penghitungan, dan penelusuran asumsi lebih teratur, tetapi bukan syarat mutlak bagi setiap pembuktian dengan kasus (Bloch, 2011).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menentukan apakah dua atau lebih kasus saling lepas dengan menghitung atau membuktikan bahwa setiap irisan berpasangan kosong.</p>
<h4>Poin bahasan</h4><ul><li>Kasus $C_i$ dan $C_j$ saling lepas jika $C_i\cap C_j=\varnothing$ untuk $i\ne j$.</li><li>Pembagian yang lengkap dan saling lepas memberi tepat satu label kasus kepada setiap objek dalam domain.</li><li>Kasus tumpang tindih tetap dapat dipakai dalam bukti jika setiap kasus ditangani dengan benar, tetapi bisa menimbulkan pekerjaan berulang.</li><li>Hindari menyimpulkan bahwa kasus saling lepas hanya berdasarkan nama atau urutan daftar; uji irisan kondisinya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Himpunan $C_1,\ldots,C_n$ saling lepas berpasangan jika $C_i\cap C_j=\varnothing$ untuk setiap pasangan indeks berbeda $i\ne j$. Jika syarat ini sekaligus memenuhi $\bigcup_i C_i=D$, himpunan-himpunan tersebut membentuk partisi dari $D$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji dua kasus, gabungkan syaratnya dan tanyakan apakah ada objek yang memenuhi keduanya; secara simbolis, uji apakah $C_i\cap C_j$ kosong. Jika domain hingga, buat daftar anggota tiap kasus dan bandingkan; jika domain tak hingga, gunakan argumen aljabar atau kontradiksi.</p>
<h4>Contoh &amp; latihan</h4><p>Di $D=\{1,2,3,4,5,6\}$, ambil $C_1=\{1,3,5\}$ dan $C_2=\{2,4,6\}$. Irisannya kosong dan gabungannya berisi enam anggota, sama dengan $D$, sehingga keduanya membentuk partisi. Sebaliknya, kasus “$n\leq 3$” dan “$n\geq 3$” pada $D=\{1,2,3,4,5\}$ beririsan di $\{3\}$. Latihan: untuk $D=\mathbb Z$, tentukan apakah kasus “genap” dan “ganjil” saling lepas dan lengkap, dengan menyatakan alasan untuk kedua sifat itu.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas struktur pembagian kasus, bukan teknik menghitung jumlah gabungan himpunan yang beririsan secara umum.</p>
<h4>Keterkaitan</h4><p>Setelah kelengkapan kasus pada Subbab A dipahami, uji irisan ini menentukan apakah pembagian tersebut merupakan partisi dan membantu menyusun bukti yang hemat (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Menganggap kasus yang saling lepas pasti lengkap, padahal sifat tanpa irisan tidak menjamin bahwa seluruh domain sudah tercakup.</p>
</details>
<details>
<summary><h3>C. Pemeriksaan himpunan partisi dengan diagram Venn dan tabel kasus</h3></summary>
<p><strong>Brief:</strong> Diagram Venn membantu melihat ruang yang belum tertutup dan daerah irisan, sedangkan tabel kasus membuat kondisi serta hasil tiap kasus dapat dibandingkan secara sistematis. Keduanya merupakan alat pemeriksaan; argumen formal tetap diperlukan apabila hasilnya digunakan dalam pembuktian umum (Velleman, 2019).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menyusun diagram atau tabel untuk memeriksa kelengkapan dan irisan pada sekurang-kurangnya dua kasus.</p>
<h4>Poin bahasan</h4><ul><li>Gambarkan domain sebagai persegi panjang dan setiap kasus sebagai daerah di dalamnya; daerah domain di luar semua lingkaran menandai kemungkinan celah cakupan.</li><li>Daerah yang ditutupi lebih dari satu kasus menunjukkan irisan dan perlu diperiksa jika pembagian harus saling lepas.</li><li>Tabel kasus dapat memuat nama kasus, syarat, anggota atau contoh, irisan, dan hasil kesimpulan untuk kasus tersebut.</li><li>Untuk domain tak hingga, gambar bersifat ilustratif; pembuktian bahwa gabungan dan irisan memenuhi syarat harus bertumpu pada definisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diagram Venn merepresentasikan himpunan sebagai daerah di dalam semesta $D$. Tabel kasus adalah susunan baris yang mencatat kondisi $P_i$, himpunan $C_i=\{x\in D:P_i(x)\}$, dan hasil yang harus dibuktikan untuk semua anggota kasus itu.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat kolom “syarat”, “cakupan”, dan “irisan”, lalu isikan tiap baris dan periksa apakah semua objek domain tercakup serta apakah ada pasangan kasus dengan irisan tidak kosong. Pada diagram, pastikan tidak ada daerah $D$ yang tertinggal; untuk pembuktian, nyatakan pemeriksaan tersebut dalam bentuk $\bigcup_i C_i=D$ dan, bila disyaratkan, $C_i\cap C_j=\varnothing$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $D=\{1,2,3,4\}$, gunakan $C_1=\{1,2\}$ dan $C_2=\{3,4\}$. Tabel dua baris menunjukkan bahwa setiap anggota tercatat sekali, sehingga gabungan berisi $2+2=4$ anggota dan irisan kosong; diagram Venn akan menutup persegi domain tanpa tumpang tindih. Latihan: buat tabel untuk $D=\{0,1,2,3,4\}$ dengan kasus $C_1=\{0,2,4\}$ dan $C_2=\{1,3\}$, lalu catat gabungan, irisan, dan status partisinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan alat pemeriksaan visual dan tabular, bukan teori diagram Venn atau teknik pembuktian untuk semua jenis himpunan.</p>
<h4>Keterkaitan</h4><p>Definisi gabungan dan irisan dari Subbab A–B menjadi dasar pengisian tabel, sedangkan tabel dapat dipakai kembali saat menjalankan daftar periksa pada Subbab E (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap gambar yang tampak menutup domain sebagai bukti bahwa semua anggota domain tercakup, tanpa memeriksa syarat kasus secara logis.</p>
</details>
<details>
<summary><h3>D. Kasus batas yang sering terlewat: 0, 1, himpunan kosong, dan garis vertikal</h3></summary>
<p><strong>Brief:</strong> Nilai khusus dan objek yang tidak memenuhi asumsi tersirat dapat menggagalkan pembagian kasus yang tampaknya lengkap. Pemeriksaan perlu mencocokkan kasus dengan domain dan definisi yang sedang digunakan, terutama saat pembagian bergantung pada tanda bilangan, operasi pembagian, atau bentuk grafik (Rosen, 2019).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menemukan dan menjelaskan sedikitnya satu celah atau tumpang tindih yang disebabkan oleh kasus batas.</p>
<h4>Poin bahasan</h4><ul><li>Jika domain dibagi menjadi bilangan positif dan negatif, nilai $0$ tidak tercakup; tambahkan kasus tersendiri atau gunakan pembagian nonpositif dan positif.</li><li>Kasus $1$ dapat menjadi batas penting pada argumen bilangan bulat, pangkat, atau pembagi; periksa apakah syarat yang digunakan berlaku untuk nilai tersebut.</li><li>Himpunan kosong $\varnothing$ adalah himpunan tanpa anggota, bukan bilangan nol; pernyataan “untuk setiap anggota” di dalamnya benar secara vakum, tetapi asumsi nonkosong tidak otomatis terpenuhi.</li><li>Dalam pengelompokan grafik, garis vertikal tidak dapat dinyatakan sebagai fungsi $y=f(x)$ pada seluruh garis karena satu nilai $x$ berpasangan dengan banyak nilai $y$.</li><li>Bedakan garis vertikal dari kasus kemiringan nol: garis $y=c$ horizontal, sedangkan garis $x=c$ vertikal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan positif memenuhi $x&gt;0$, bilangan negatif memenuhi $x&lt;0$, dan nol memenuhi $x=0$; ketiga kondisi ini membagi $\mathbb R$ tanpa celah. Himpunan kosong ditulis $\varnothing$, sedangkan garis vertikal dengan koordinat tetap $a$ ditulis $\{(x,y)\in\mathbb R^2:x=a\}$.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji setiap nilai batas dengan memasukkannya langsung ke kondisi kasus, lalu periksa apakah nilai itu tidak tercakup atau tercakup lebih dari sekali. Untuk garis vertikal, uji definisi fungsi: jika dua titik berbeda pada garis memiliki koordinat $x$ sama tetapi koordinat $y$ berbeda, relasi itu bukan grafik fungsi $y=f(x)$.</p>
<h4>Contoh &amp; latihan</h4><p>Pembagian $\mathbb R$ menjadi $\{x:x&lt;0\}$ dan $\{x:x&gt;0\}$ tidak lengkap karena $0$ tidak termasuk keduanya; menambahkan $\{0\}$ memperbaikinya. Pada garis $x=2$, titik $(2,0)$ dan $(2,1)$ memiliki koordinat pertama sama, sehingga garis tersebut bukan grafik fungsi $y=f(x)$. Latihan: tentukan apakah $\{n\in\mathbb Z:n\leq 1\}$ dan $\{n\in\mathbb Z:n\geq 1\}$ saling lepas; sebutkan irisan tepatnya dan nilai batas yang menyebabkan irisan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini hanya meninjau beberapa pola batas yang umum dalam pemeriksaan kasus; definisi fungsi dan kajian grafik yang lebih luas berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan batas menerapkan uji gabungan dan irisan dari Subbab A–C, serta mendukung penalaran pada materi logika dan himpunan (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan nol atau nilai batas karena mengira nilai tersebut otomatis termasuk kasus positif maupun negatif, atau menyamakan himpunan kosong dengan himpunan yang berisi nol.</p>
</details>
<details>
<summary><h3>E. Daftar periksa validasi kelengkapan kasus sebelum menulis kesimpulan</h3></summary>
<p><strong>Brief:</strong> Daftar periksa membantu memastikan pembagian kasus sudah sesuai dengan klaim yang akan dibuktikan, bukan sekadar terlihat rapi. Pemeriksaan mencakup domain, kelengkapan, irisan, batas, dan kecocokan asumsi sehingga kesimpulan akhir tidak melampaui apa yang telah dibuktikan (Hammack, 2018).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menggunakan daftar periksa untuk menilai rancangan pembuktian kasus dan mencatat bukti bagi setiap syarat yang relevan.</p>
<h4>Poin bahasan</h4><ul><li>Apakah domain dan asumsi awal dinyatakan dengan jelas, termasuk jenis objek dan pembatasannya?</li><li>Apakah setiap kasus dirumuskan sebagai kondisi yang dapat diperiksa, bukan hanya diberi label yang tidak terdefinisi?</li><li>Apakah gabungan kasus mencakup seluruh domain, termasuk nilai batas dan objek khusus?</li><li>Apakah irisan antarkasus diperiksa, dan apakah saling lepas memang diperlukan untuk tujuan bukti?</li><li>Apakah setiap kasus memiliki argumen yang membuktikan klaim dengan asumsi kasus tersebut?</li><li>Apakah kesimpulan menggabungkan hasil semua kasus dan mempertahankan kuantor serta domain pada pernyataan awal?</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk kasus $C_1,\ldots,C_n$ dalam domain $D$, validasi kelengkapan memerlukan $D=\bigcup_i C_i$; validasi partisi juga memerlukan $C_i\cap C_j=\varnothing$ untuk setiap $i\ne j$. Hasil per kasus dapat dinyatakan sebagai implikasi $x\in C_i\Rightarrow Q(x)$ untuk membuktikan klaim $Q(x)$ pada seluruh $D$.</p>
<h4>Rumus &amp; prosedur</h4><p>Isi daftar periksa secara berurutan: tetapkan $D$, tulis predikat tiap kasus, buktikan cakupan, uji irisan bila perlu, periksa kasus batas, lalu verifikasi argumen dan simpulkan. Jangan mencentang butir cakupan hanya berdasarkan contoh; sertakan alasan umum yang berlaku bagi setiap objek $x\in D$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membuktikan bahwa setiap bilangan bulat $n$ memiliki paritas genap atau ganjil, ambil $C_1=\{n:\exists k\in\mathbb Z,\ n=2k\}$ dan $C_2=\{n:\exists k\in\mathbb Z,\ n=2k+1\}$. Teorema pembagian dengan sisa menyatakan bahwa setiap $n\in\mathbb Z$ dapat ditulis tepat dalam salah satu bentuk tersebut, sehingga kasus lengkap dan saling lepas; bukti klaim lanjutan tetap harus diperiksa pada kedua bentuk. Latihan: validasi kasus $x\leq 0$ dan $x\geq 0$ pada domain $\mathbb R$ memakai enam butir periksa di atas; laporkan apakah lengkap, apakah saling lepas, dan irisan tepatnya.</p>
<h4>Batas Cakupan</h4><p>Daftar periksa ini merupakan alat kendali mutu untuk pembuktian berbasis kasus, bukan pengganti pembuktian atas setiap klaim dalam kasus.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum uji gabungan, irisan, representasi, dan kasus batas dari Subbab A–D sebagai langkah akhir sebelum menulis kesimpulan (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menyatakan “semua kemungkinan sudah dibahas” tanpa menyebut domain, membuktikan cakupan, atau memastikan bahwa hasil tiap kasus benar-benar mendukung kesimpulan universal.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Pembuktian konstruktif untuk klaim eksistensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membuktikan klaim eksistensi dengan menunjukkan objek tertentu dan memverifikasi bahwa objek tersebut memenuhi syarat. Pembahasan dibatasi pada contoh dasar di bilangan, fungsi, dan matriks; tautan rujukan umum: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Struktur bukti eksistensi ∃x P(x) dengan menampilkan objek saksi</h3></summary>
<p><strong>Brief:</strong> Klaim eksistensi menyatakan bahwa setidaknya satu objek dalam domain memenuhi predikat yang ditentukan. Bukti konstruktif memperlihatkan objek saksi secara eksplisit, lalu memeriksa sifatnya, bukan sekadar menyatakan bahwa objek itu ada.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyusun bukti bagi satu klaim berbentuk $\exists x\in D,\ P(x)$ dengan menyebutkan saksi dan memverifikasi predikatnya.</p>
<h4>Poin bahasan</h4><ul><li>Menentukan domain $D$ dan predikat $P$ sebelum memilih saksi.</li><li>Memilih objek konkret $a$ yang berada di dalam domain.</li><li>Membuktikan $P(a)$ agar kesimpulan $\exists x\in D,\ P(x)$ sah.</li><li>Membedakan penemuan saksi dari verifikasi saksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi $\exists x\in D,\ P(x)$ berarti ada sekurang-kurangnya satu $x$ di dalam $D$ sehingga $P(x)$ benar. Objek $a\in D$ yang memenuhi $P(a)$ disebut saksi bagi klaim tersebut (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan pola: nyatakan klaim, pilih $a\in D$, kemudian hitung atau jelaskan bahwa $P(a)$ benar. Dari $a\in D$ dan $P(a)$, simpulkan $\exists x\in D,\ P(x)$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: klaim “ada bilangan bulat genap yang lebih besar dari 10” dibuktikan dengan saksi $a=12$: $12\in\mathbb Z$, $12$ genap, dan $12&gt;10$. Latihan: tunjukkan saksi bilangan asli $n$ yang memenuhi $n^2=49$; tuliskan domain, saksi, dan verifikasinya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas klaim eksistensi sederhana dengan saksi eksplisit, bukan metode untuk menemukan saksi bagi semua masalah.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pemahaman kuantor dan predikat; pola ini menjadi dasar contoh bilangan pada bagian B (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menyebut angka yang tampak sesuai tanpa memastikan bahwa angka itu berada di domain yang dinyatakan.</p>
</details>
<details>
<summary><h3>B. Contoh bilangan nyata: pasangan prima kembar dan kelipatan persekutuan</h3></summary>
<p><strong>Brief:</strong> Contoh bilangan memperlihatkan bahwa saksi dapat diuji melalui perhitungan langsung. Dua klaim akan digunakan: keberadaan pasangan prima kembar dan keberadaan kelipatan persekutuan bagi dua bilangan bulat positif.</p>
<h4>Tujuan</h4><p>Pembaca dapat memverifikasi dua klaim eksistensi numerik dengan mencantumkan saksi dan pemeriksaan aritmetika yang relevan.</p>
<h4>Poin bahasan</h4><ul><li>Pasangan prima kembar adalah dua bilangan prima yang selisihnya 2.</li><li>Kelipatan persekutuan harus merupakan kelipatan dari setiap bilangan yang diberikan.</li><li>Satu contoh terverifikasi cukup untuk membuktikan klaim eksistensi, tetapi tidak membuktikan klaim universal.</li><li>Perhitungan saksi perlu sesuai dengan domain dan definisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan prima adalah bilangan bulat positif lebih besar dari 1 yang pembagi positifnya hanya 1 dan dirinya sendiri. Bilangan $m$ merupakan kelipatan persekutuan $a$ dan $b$ jika $a\mid m$ dan $b\mid m$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pasangan prima kembar, pilih $p,q$ lalu cek bahwa keduanya prima dan $|p-q|=2$. Untuk kelipatan persekutuan, pilih $m$ dan hitung $m/a$ serta $m/b$; kedua hasil harus bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $11$ dan $13$ prima karena tidak habis dibagi bilangan prima yang tidak melebihi akar masing-masing, yaitu $2$ dan $3$; selisihnya $13-11=2$. Jadi keduanya saksi pasangan prima kembar. Selain itu, $36$ adalah kelipatan persekutuan $12$ dan $18$, sebab $36=3\cdot12=2\cdot18$. Latihan: verifikasi bahwa $7$ dan $9$ merupakan kelipatan persekutuan $1$ dan $3$, atau jelaskan mengapa klaim tersebut gagal.</p>
<h4>Batas Cakupan</h4><p>Contoh ini membuktikan keberadaan untuk pasangan yang ditampilkan, bukan keberadaan tak berhingga banyak pasangan prima kembar.</p>
<h4>Keterkaitan</h4><p>Bagian A memberikan pola saksi; bagian ini menerapkannya pada aritmetika yang kelak digunakan dalam pembuktian keterbagian (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap satu pasangan prima kembar sebagai bukti bahwa semua pasangan bilangan yang selisihnya 2 adalah prima.</p>
</details>
<details>
<summary><h3>C. Kewajiban verifikasi dua arah: objek berada di domain dan memenuhi P(x)</h3></summary>
<p><strong>Brief:</strong> Saksi yang diusulkan harus lolos dua pemeriksaan yang berbeda. Pertama, saksi termasuk dalam domain kuantifikasi; kedua, saksi memenuhi predikat yang diminta.</p>
<h4>Tujuan</h4><p>Pembaca dapat memeriksa secara terpisah keanggotaan domain dan kebenaran predikat untuk satu saksi yang diajukan.</p>
<h4>Poin bahasan</h4><ul><li>Domain menentukan objek yang boleh dipilih sebagai saksi.</li><li>Predikat menentukan syarat tambahan yang harus dipenuhi saksi.</li><li>Kegagalan pada salah satu pemeriksaan menggugurkan bukti.</li><li>Penulisan eksplisit mencegah kekeliruan antara bilangan bulat, rasional, dan real.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk membuktikan $\exists x\in D,\ P(x)$ dengan saksi $a$, perlu ditunjukkan sekaligus $a\in D$ dan $P(a)$. Pernyataan $P(a)$ saja tidak cukup bila status $a$ terhadap $D$ belum dipastikan (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Buat dua baris verifikasi: “Domain: $a\in D$ karena …” dan “Predikat: $P(a)$ benar karena …”. Setelah keduanya terbukti, simpulkan klaim eksistensi dengan kuantor dan domain yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk klaim $\exists x\in\mathbb Z,\ x^2=9$, pilih $a=3$. Verifikasi domain: $3\in\mathbb Z$; verifikasi predikat: $3^2=9$. Latihan: uji apakah $a=\frac12$ dapat menjadi saksi bagi klaim $\exists x\in\mathbb Z,\ 2x=1$; nyatakan hasil kedua pemeriksaan secara terpisah.</p>
<h4>Batas Cakupan</h4><p>Bagian ini menguji satu saksi pada satu domain, bukan membahas kesetaraan dua himpunan atau pembuktian bahwa tidak ada saksi.</p>
<h4>Keterkaitan</h4><p>Pola ini merinci prosedur bagian A dan menjadi pemeriksaan penting ketika saksi berupa fungsi atau matriks pada bagian D (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Membuktikan persamaan yang diminta tetapi mengabaikan bahwa saksi yang dipilih tidak termasuk domain kuantifikasi.</p>
</details>
<details>
<summary><h3>D. Contoh konstruksi objek pada himpunan fungsi dan matriks kecil</h3></summary>
<p><strong>Brief:</strong> Objek saksi tidak harus berupa bilangan tunggal. Fungsi dan matriks juga dapat menjadi saksi, asalkan jenis objeknya sesuai dengan domain dan sifat yang diminta dapat diverifikasi.</p>
<h4>Tujuan</h4><p>Pembaca dapat memberikan saksi berupa fungsi dan matriks kecil serta menguji satu sifat yang dinyatakan untuk masing-masing objek.</p>
<h4>Poin bahasan</h4><ul><li>Fungsi harus memiliki domain dan kodomain yang sesuai dengan klaim.</li><li>Definisi fungsi dapat diberikan melalui aturan yang eksplisit.</li><li>Matriks harus memiliki ukuran yang diminta sebelum sifat entri atau hasil perkaliannya diperiksa.</li><li>Perhitungan langsung menghubungkan konstruksi dengan predikat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi $f:A\to B$ memasangkan setiap anggota $A$ dengan tepat satu anggota $B$. Matriks $M\in\mathbb R^{2\times2}$ memiliki dua baris dan dua kolom; sifat seperti simetri diperiksa dengan membandingkan $M$ dan transposenya $M^{T}$ (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk saksi fungsi, nyatakan aturan $f$ dan pastikan setiap keluaran berada di kodomain; lalu uji predikatnya. Untuk saksi matriks, tuliskan seluruh entri, cek ukurannya, lalu hitung atau bandingkan entri yang menentukan sifat tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh fungsi: untuk menunjukkan adanya fungsi $f:\{1,2\}\to\{0,1\}$ yang memenuhi $f(1)=0$, ambil $f(1)=0$ dan $f(2)=1$; setiap masukan memperoleh tepat satu keluaran dalam kodomain. Contoh matriks: $M=\begin{pmatrix}1&amp;2\\2&amp;3\end{pmatrix}$ memenuhi $M=M^T$, sehingga menjadi saksi adanya matriks simetris berukuran $2\times2$. Latihan: konstruksikan satu fungsi dari $\{a,b\}$ ke $\{0,1\}$ dengan nilai berbeda pada $a$ dan $b$, lalu verifikasi aturannya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memakai fungsi berhingga dan matriks berukuran kecil, tanpa membahas klasifikasi semua fungsi atau matriks yang memenuhi suatu sifat.</p>
<h4>Keterkaitan</h4><p>Verifikasi domain dan predikat pada bagian C berlaku pula bagi objek terstruktur; pembahasan fungsi lebih lanjut dapat dirujuk pada Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Menuliskan matriks dengan sifat yang diminta tetapi ukuran matriksnya tidak sesuai dengan klaim eksistensi.</p>
</details>
<details>
<summary><h3>E. Latihan mencari saksi pada domain bilangan bulat dan rasional</h3></summary>
<p><strong>Brief:</strong> Latihan ini mengarahkan pembaca untuk menerjemahkan syarat simbolik menjadi pilihan saksi yang dapat diuji. Perbedaan domain penting karena satu bilangan dapat menjadi saksi di $\mathbb Q$ tetapi tidak di $\mathbb Z$.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyelesaikan sekurang-kurangnya dua klaim eksistensi dengan menyatakan saksi, domain, dan verifikasi predikatnya.</p>
<h4>Poin bahasan</h4><ul><li>Uraikan predikat menjadi syarat numerik yang dapat dihitung.</li><li>Pilih bilangan bulat untuk klaim berdomain $\mathbb Z$ dan bilangan rasional untuk klaim berdomain $\mathbb Q$.</li><li>Substitusikan saksi ke setiap bagian predikat.</li><li>Jika pencarian gagal, periksa apakah kegagalan berasal dari pilihan saksi atau dari klaim itu sendiri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Himpunan $\mathbb Z$ memuat bilangan bulat, sedangkan $\mathbb Q$ memuat bilangan yang dapat ditulis sebagai $\frac{m}{n}$ dengan $m,n\in\mathbb Z$ dan $n\ne0$. Klaim $\exists x\in D,\ P(x)$ harus dibaca bersama domain $D$ yang disebutkan (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk predikat berbentuk $ax+b=c$, selesaikan persamaan lalu periksa apakah hasilnya berada di domain. Untuk syarat seperti “lebih besar dari” atau “positif”, substitusikan saksi dan evaluasi ketaksamaannya secara langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: $\exists x\in\mathbb Q,\ 2x=1$ memiliki saksi $x=\frac12$, sebab $\frac12\in\mathbb Q$ dan $2\cdot\frac12=1$. Latihan terukur: (1) cari saksi $n\in\mathbb Z$ dengan $3n-2=10$; (2) cari saksi $r\in\mathbb Q$ dengan $4r=3$. Untuk setiap soal, tulis satu baris pemeriksaan domain dan satu baris substitusi.</p>
<h4>Batas Cakupan</h4><p>Latihan membatasi pencarian pada persamaan linear dan syarat sederhana, bukan pada persamaan Diophantine umum.</p>
<h4>Keterkaitan</h4><p>Gunakan pola saksi dan dua verifikasi dari bagian A dan C; latihan ini menyiapkan pembaca untuk membedakan bukti dari sekadar tebakan (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Mendapatkan nilai yang memenuhi persamaan tetapi tidak memeriksa apakah nilai itu bilangan bulat atau rasional sesuai domain.</p>
</details>
<details>
<summary><h3>F. Pemisahan bukti konstruktif dan klaim keberadaan tanpa verifikasi</h3></summary>
<p><strong>Brief:</strong> Pernyataan bahwa suatu objek “pasti ada” belum menjadi bukti konstruktif jika saksi tidak ditampilkan dan sifatnya tidak diperiksa. Bagian ini membedakan klaim, tebakan, dan argumen eksistensi yang lengkap.</p>
<h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi dua unsur yang hilang dari argumen eksistensi yang tidak memverifikasi saksi.</p>
<h4>Poin bahasan</h4><ul><li>Klaim eksistensi menyatakan kesimpulan, sedangkan bukti harus memberi alasan yang menopangnya.</li><li>Bukti konstruktif menampilkan objek saksi yang dapat diperiksa.</li><li>Pernyataan “ambil suatu $x$” tidak cukup jika tidak dijelaskan keberadaan atau sifat $x$.</li><li>Bukti tanpa saksi eksplisit dapat memakai metode nonkonstruktif, tetapi tetap memerlukan argumen yang sah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti konstruktif bagi $\exists x\in D,\ P(x)$ membangun atau menyebutkan $a\in D$ dan menunjukkan $P(a)$. Kalimat “ada $x$ yang memenuhi” tanpa alasan tambahan hanyalah pengulangan klaim, bukan verifikasi (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Audit argumen dengan menanyakan: objek apa yang menjadi saksi, mengapa objek itu berada di domain, dan perhitungan atau alasan apa yang membuktikan predikatnya? Jika salah satu jawaban tidak tersedia, lengkapi bukti sebelum menarik kesimpulan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: “Ada bilangan bulat positif yang kuadratnya 25” belum lengkap sebagai konstruksi. Lengkapilah dengan memilih $n=5$; $5\in\mathbb Z$ positif dan $5^2=25$. Latihan terukur: nilai argumen “Ada bilangan rasional $r$ sehingga $3r=2$, sebab persamaan itu dapat diselesaikan”; tuliskan satu saksi dan dua verifikasi untuk melengkapinya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini menilai kelengkapan bukti dasar dan tidak membahas secara formal perbandingan semua sistem pembuktian konstruktif dan nonkonstruktif.</p>
<h4>Keterkaitan</h4><p>Bagian ini merangkum prosedur pada A–E; pembahasan lanjutan tentang struktur bukti dan kuantor tersedia dalam Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap penggunaan kata “jelas” atau “dapat dicari” sebagai pengganti saksi dan verifikasi yang seharusnya dituliskan.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Konstruksi dengan rumus eksplisit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membuktikan pernyataan berbentuk $\forall x\,\exists y\,P(x,y)$ dengan memberikan rumus yang menentukan saksi $y$ secara langsung. Fokusnya mencakup perancangan rumus, pemeriksaan syarat, dan manfaat perhitungan; tautan rujukan pengantar pembuktian: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Merancang rumus tertutup y = f(x) untuk membuktikan ∀x∃y P(x,y)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperkenalkan konstruksi saksi eksplisit sebagai strategi pembuktian keberadaan. Pembaca berlatih menerjemahkan kuantor, membaca syarat pada predikat, lalu memilih rumus yang dapat memenuhi syarat tersebut untuk setiap masukan dalam domain. Rumus yang berhasil bukan sekadar dugaan: substitusi ke dalam predikat harus membuktikan bahwa saksi memenuhi seluruh persyaratan.</p>
<h4>Tujuan</h4><p>Setelah mempelajari subbab ini, pembaca dapat menyusun dan memverifikasi satu rumus $f(x)$ sebagai saksi bagi pernyataan $\forall x\in D\,\exists y\in E\,P(x,y)$ pada sedikitnya dua contoh.</p>
<h4>Poin bahasan</h4><ul><li>Memisahkan domain masukan $D$, domain saksi $E$, dan kondisi yang dinyatakan oleh $P(x,y)$.</li><li>Mencari bentuk $f(x)$ dengan membalik atau menyusun ulang hubungan yang diminta, sambil memperhatikan pembatasan nilai.</li><li>Membuktikan dua hal secara terpisah: $f(x)$ terdefinisi dan berada di $E$, serta $P(x,f(x))$ benar untuk setiap $x\in D$.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan $\forall x\in D\,\exists y\in E\,P(x,y)$ menyatakan bahwa setiap masukan dari $D$ memiliki setidaknya satu saksi di $E$. Rumus tertutup $y=f(x)$ memberikan satu pilihan saksi untuk tiap $x$; menurut pola pembuktian langsung yang dibahas Velleman (2019), kebenarannya ditunjukkan dengan mengambil $x$ sembarang lalu memeriksa $P(x,f(x))$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan $y=f(x)$, kemudian periksa keanggotaan $f(x)\in E$ dan sederhanakan $P(x,f(x))$ menggunakan definisi serta asumsi $x\in D$. Jika ada pembatasan, misalnya $y>0$ atau $y\in\mathbb Z$, tuliskan pemeriksaan itu secara eksplisit; kesamaan aljabar saja belum membuktikan syarat domain.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk setiap $x\in\mathbb Z$, ada bilangan genap $y$ yang lebih besar daripada $x$: pilih $f(x)=2(|x|+1)$. Nilai ini genap, dan $2(|x|+1)>x$ baik saat $x\geq0$ maupun saat $x<0$; misalnya, untuk $x=-3$ diperoleh $y=8$. Latihan: untuk setiap $x\in\mathbb Z$, rumuskan saksi bilangan bulat $y$ yang memenuhi $y>x+5$, lalu verifikasi rumus itu pada $x=-2$ dan $x=4$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas saksi yang dapat ditulis sebagai fungsi sederhana dan tidak mengembangkan metode untuk membuktikan keberadaan ketika saksi tidak memiliki bentuk eksplisit yang praktis.</p>
<h4>Keterkaitan</h4><p>Pemahaman kuantor dan pembuktian langsung menjadi prasyarat, sedangkan contoh kelipatan serta konstruksi faktorial pada subbab berikutnya menerapkan pola ini (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menunjukkan bahwa suatu ekspresi memenuhi persamaan, tetapi tidak membuktikan bahwa nilainya berada dalam domain saksi yang disyaratkan.</p>
</details>
<details>
<summary><h3>B. Contoh konstruksi kelipatan, rata-rata di antara dua rasional (a+b)/2</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperlihatkan bagaimana rumus sederhana menghasilkan saksi untuk persoalan keterbagian dan urutan pada bilangan rasional. Contoh kelipatan menunjukkan penggunaan pengali tetap, sedangkan rata-rata aritmetika menghasilkan bilangan rasional yang terletak di antara dua rasional berbeda. Kedua pola mengharuskan pembaca memeriksa bukan hanya bentuk rumus, tetapi juga asumsi yang membuat kesimpulan berlaku.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyusun satu saksi berupa kelipatan dan membuktikan bahwa $(a+b)/2$ berada ketat di antara $a$ dan $b$ ketika $a,b\in\mathbb Q$ dan $a&lt;b$.</p>
<h4>Poin bahasan</h4><ul><li>Untuk membuktikan adanya kelipatan $m$ yang memenuhi batas bawah $N$, memilih $y=m(N+1)$ bekerja jika $m$ dan $N$ berupa bilangan bulat serta syarat tanda diperiksa.</li><li>Penutupan $\mathbb Q$ terhadap penjumlahan dan pembagian dengan bilangan rasional tak nol memastikan rata-rata dua rasional tetap rasional.</li><li>Ketaksamaan ketat diperoleh dari asumsi $a&lt;b$, bukan hanya dari fakta bahwa $a$ dan $b$ rasional.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan $y$ adalah kelipatan $m$ jika terdapat $k\in\mathbb Z$ sehingga $y=mk$. Untuk $a,b\in\mathbb Q$ dengan $a&lt;b$, rata-rata aritmetika $c=(a+b)/2$ adalah rasional dan memenuhi $a&lt;c&lt;b$; sifat penutupan ini sejalan dengan pembahasan bilangan dan pembuktian dalam Bloch (2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mencari kelipatan positif $m$ yang lebih besar daripada bilangan bulat $N\geq0$, gunakan $y=m(N+1)$ saat $m\geq1$; kemudian tunjukkan $y=mk$ dengan $k=N+1$ dan $y>N$. Untuk menyisipkan rasional, tetapkan $c=(a+b)/2$ dan hitung $c-a=(b-a)/2$ serta $b-c=(b-a)/2$; keduanya positif.</p>
<h4>Contoh &amp; latihan</h4><p>Jika $a=1/3$ dan $b=5/6$, maka $c=(1/3+5/6)/2=(7/6)/2=7/12$; memang $1/3=4/12&lt;7/12&lt;10/12=5/6$. Untuk kelipatan, jika $m=4$ dan $N=6$, rumus $y=4(6+1)=28$ memberi kelipatan 4 yang lebih besar daripada 6. Latihan: tentukan satu bilangan rasional di antara $-2/5$ dan $3/5$ dengan rumus rata-rata, lalu cari kelipatan positif 7 yang lebih besar daripada 9 memakai rumus di atas.</p>
<h4>Batas Cakupan</h4><p>Contoh ini tidak membahas sifat kepadatan bilangan rasional secara umum atau algoritme untuk memilih kelipatan dengan batasan tambahan seperti kelipatan terkecil.</p>
<h4>Keterkaitan</h4><p>Subbab ini memakai strategi saksi eksplisit dari subbab A dan menyiapkan pembaca untuk konstruksi berparameter pada subbab C (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menggunakan rata-rata tanpa memastikan $a&lt;b$, atau menganggap setiap bilangan yang lebih besar otomatis merupakan kelipatan dari $m$.</p>
</details>
<details>
<summary><h3>C. Konstruksi n bilangan komposit berurutan: (n+1)!+2 hingga (n+1)!+(n+1)</h3></summary>
<p><strong>Brief:</strong> Subbab ini membangun, untuk setiap bilangan bulat positif $n$, sebuah deret berisi tepat $n$ bilangan komposit yang berurutan. Rumus faktorial membuat setiap bilangan dalam deret memiliki pembagi nontrivial yang dapat ditentukan langsung. Pembuktian perlu memisahkan sifat komposit dari sifat berurutan, lalu memeriksa bahwa faktor pembagi yang dipilih tidak sama dengan 1 atau bilangan itu sendiri.</p>
<h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa untuk setiap $n\geq1$, semua bilangan dari $(n+1)!+2$ sampai $(n+1)!+(n+1)$ komposit dan membentuk $n$ bilangan bulat berurutan.</p>
<h4>Poin bahasan</h4><ul><li>Faktorial $(n+1)!$ habis dibagi setiap bilangan bulat $k$ dengan $2\leq k\leq n+1$.</li><li>Bilangan $N_k=(n+1)!+k$ dapat difaktorkan sebagai $k\big((n+1)!/k+1\big)$.</li><li>Untuk menyimpulkan $N_k$ komposit, kedua faktor harus berupa bilangan bulat positif dan lebih besar daripada 1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $r\geq1$, faktorial didefinisikan sebagai $r!=1\cdot2\cdots r$. Bilangan komposit adalah bilangan bulat lebih besar daripada 1 yang dapat ditulis sebagai hasil kali dua bilangan bulat positif, masing-masing lebih besar daripada 1; konstruksi faktorial seperti ini digunakan dalam pembahasan teori bilangan dasar (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil $n\geq1$ dan, untuk setiap $k\in\{2,3,\ldots,n+1\}$, definisikan $N_k=(n+1)!+k$. Karena $k\mid(n+1)!$, diperoleh $N_k=k\big((n+1)!/k+1\big)$; faktor kedua bilangan bulat dan sekurang-kurangnya $2$, sehingga $N_k$ komposit. Nilai-nilai itu berurutan karena $N_{k+1}-N_k=1$, dan jumlahnya $(n+1)-2+1=n$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n=3$, diperoleh $4!=24$ dan deret $26,27,28$. Pemfaktorannya adalah $26=2\cdot13$, $27=3\cdot9$, dan $28=4\cdot7$, sehingga ketiganya komposit dan berurutan. Latihan: gunakan rumus untuk $n=4$, tuliskan kelima bilangannya, dan berikan untuk tiap bilangan faktor pembagi nontrivial yang membuktikan kekompositannya.</p>
<h4>Batas Cakupan</h4><p>Konstruksi ini menjamin adanya rentang sepanjang $n$ yang seluruh anggotanya komposit, tetapi tidak menyatakan bahwa rentang tersebut merupakan rentang terkecil atau membahas jarak antarbilangan prima.</p>
<h4>Keterkaitan</h4><p>Faktorisasi sebagai bukti langsung menerapkan pola saksi dari subbab A, sedangkan pemeriksaan rentang nilai menghubungkan konstruksi ini dengan syarat domain pada subbab D (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan penting ialah menyebut $k$ sebagai pembagi tanpa menunjukkan bahwa hasil bagi $(n+1)!/k+1$ juga bilangan bulat dan lebih besar daripada 1.</p>
</details>
<details>
<summary><h3>D. Verifikasi syarat keanggotaan domain untuk hasil rumus eksplisit</h3></summary>
<p><strong>Brief:</strong> Sebuah rumus hanya dapat menjadi saksi jika hasilnya berada di himpunan yang ditentukan oleh pernyataan. Subbab ini mengembangkan kebiasaan memeriksa domain masukan, keberadaan nilai rumus, jenis bilangan hasil, dan pembatasan tambahan seperti tanda atau rentang. Pemeriksaan tersebut melengkapi substitusi aljabar dan mencegah kesimpulan yang hanya benar secara formal.</p>
<h4>Tujuan</h4><p>Pembaca dapat menuliskan verifikasi domain secara terpisah dari verifikasi predikat pada tiga rumus eksplisit dengan domain hasil yang berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan rumus terdefinisi untuk setiap masukan yang diizinkan, misalnya penyebutnya tidak nol dan akar kuadratnya memiliki radikan yang memenuhi syarat.</li><li>Gunakan sifat penutupan himpunan untuk menunjukkan jenis hasil, seperti bilangan bulat atau rasional, dengan menyebutkan asumsi yang relevan.</li><li>Periksa batas tambahan pada himpunan sasaran, termasuk tanda positif, ketaksamaan, dan keanggotaan dalam interval.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika $f:D\to E$, maka untuk setiap $x\in D$ rumus $f(x)$ harus terdefinisi dan bernilai dalam $E$. Pernyataan $P(x,f(x))$ baru memenuhi seluruh tujuan konstruksi setelah persyaratan fungsi dan predikat itu diperiksa; pembedaan asumsi dan kesimpulan ini merupakan bagian penting dari penataan bukti (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap konstruksi, tulis urutan pemeriksaan: tetapkan $x\in D$; pastikan operasi dalam $f(x)$ sah; simpulkan $f(x)\in E$; lalu buktikan $P(x,f(x))$. Jika rumus memuat penyebut $g(x)$, tunjukkan $g(x)\neq0$; jika memakai faktorial atau pembagian bilangan bulat, jelaskan alasan hasilnya tetap berada dalam himpunan yang dimaksud.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $x\in\mathbb Z$, rumus $f(x)=2x+1$ menghasilkan bilangan bulat ganjil karena $x\in\mathbb Z$ membuat $2x+1\in\mathbb Z$, dan bentuknya adalah $2x+1$; misalnya $x=-2$ memberi $f(x)=-3$. Sebaliknya, rumus $g(x)=1/(x-1)$ tidak terdefinisi pada $x=1$, sehingga tidak menetapkan fungsi pada seluruh $\mathbb Z$. Latihan: verifikasi bahwa $h(x)=x^2+1$ memetakan $\mathbb Z$ ke bilangan bulat positif, lalu sebutkan mengapa rumus $1/x$ tidak terdefinisi pada seluruh $\mathbb Z$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada fungsi dan operasi elementer, bukan pada analisis konvergensi, fungsi parsial tingkat lanjut, atau pembuktian sifat pemetaan yang memerlukan teori khusus.</p>
<h4>Keterkaitan</h4><p>Verifikasi domain melengkapi setiap contoh pada subbab B dan C serta mendasari penilaian apakah rumus layak digunakan dalam komputasi (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya adalah menyimpulkan $f:D\to E$ hanya dari fakta bahwa rumus dapat dihitung untuk sebagian masukan, tanpa memeriksa semua unsur $D$.</p>
</details>
<details>
<summary><h3>E. Keunggulan rumus eksplisit untuk komputasi dan verifikasi langsung</h3></summary>
<p><strong>Brief:</strong> Rumus eksplisit membuat saksi dapat dihitung tanpa pencarian bertahap, sehingga berguna untuk menguji contoh, menyusun tabel, dan memeriksa klaim dalam lingkup berhingga. Rumus juga memberi bentuk verifikasi yang transparan: pembaca dapat menelusuri substitusi dan alasan setiap sifat hasil. Namun, kemudahan menghitung beberapa nilai tidak menggantikan pembuktian untuk seluruh domain jika pernyataannya universal.</p>
<h4>Tujuan</h4><p>Pembaca dapat membandingkan konstruksi eksplisit dengan pencarian satu per satu dan menjelaskan satu manfaat serta satu batas penggunaannya dalam verifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Evaluasi langsung menghasilkan saksi untuk masukan tertentu tanpa perlu mencari di seluruh himpunan calon.</li><li>Bentuk rumus dapat memudahkan pemeriksaan simbolis, pengulangan komputasi, dan komunikasi prosedur secara konsisten.</li><li>Contoh numerik menguji pemahaman serta membantu menemukan kesalahan, tetapi hanya membuktikan kasus yang dihitung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konstruksi eksplisit menetapkan aturan yang dapat dievaluasi, misalnya $f(x)=2(|x|+1)$ atau $N_k=(n+1)!+k$. Dalam matematika diskret, perhitungan dan penalaran umum memiliki peran yang berbeda: contoh mendukung pemeriksaan konkret, sedangkan bukti harus mencakup setiap masukan yang diminta (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk penggunaan komputasional, masukkan nilai yang memenuhi domain ke rumus, catat hasil, lalu verifikasi sifatnya dengan kondisi yang relevan; untuk klaim universal, setelah itu berikan argumen umum berdasarkan variabel sembarang. Pada rumus faktorial, misalnya, pemeriksaan angka dapat memastikan nilai contoh, sedangkan identitas $N_k=k((n+1)!/k+1)$ menjelaskan mengapa seluruh rentang memenuhi sifat komposit.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk masukan $x=-3$, rumus $f(x)=2(|x|+1)$ langsung memberi $f(-3)=2(3+1)=8$, yang genap dan lebih besar daripada $-3$. Penghitungan ini memverifikasi satu kasus, sedangkan bukti untuk semua bilangan bulat tetap memerlukan analisis tanda seperti pada subbab A. Latihan: hitung $f(5)$ dan $f(-5)$, kemudian nyatakan sifat yang sama-sama diperlihatkan kedua hasil itu serta jelaskan mengapa dua perhitungan tersebut belum membuktikan klaim untuk semua bilangan bulat.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menilai efisiensi algoritme secara formal atau membahas kompleksitas komputasi untuk bilangan yang sangat besar.</p>
<h4>Keterkaitan</h4><p>Subbab ini merangkum penggunaan rumus dan pemeriksaan domain dari subbab A–D, dengan penekanan bahwa verifikasi simbolis memperluas pemeriksaan contoh (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang harus dihindari ialah menganggap banyak contoh hasil komputasi sebagai bukti universal tanpa alasan yang mencakup seluruh domain.</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Konstruksi dengan algoritme berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membuktikan eksistensi objek dengan memberikan prosedur yang berhenti, serta cara membuktikan bahwa hasilnya memenuhi sifat yang diminta. Pembahasan dibatasi pada algoritme elementer untuk bilangan bulat, invariansi sederhana, dan perbandingan jumlah langkah; tautan rujukan utama: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Membuktikan eksistensi melalui prosedur langkah demi langkah yang pasti berhenti</h3></summary>
<p><strong>Brief:</strong> Subbab ini membedakan pernyataan “objek ada” dari pembuktian eksistensi yang benar-benar menunjukkan cara memperoleh objek tersebut. Konstruksi menjadi bukti apabila setiap langkah terdefinisi, prosedur berhenti setelah sejumlah langkah berhingga, dan keluaran memenuhi syarat yang ditetapkan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menuliskan prosedur konstruktif untuk sebuah klaim eksistensi dan menyatakan alasan formal bahwa prosedur itu berhenti.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan masukan, keluaran yang dicari, serta syarat yang harus dipenuhi keluaran.</li><li>Nyatakan setiap operasi secara eksplisit, termasuk kondisi berhenti dan tindakan ketika kondisi itu tercapai.</li><li>Pisahkan dua kewajiban pembuktian: terminasi prosedur dan kebenaran hasil.</li><li>Gunakan ukuran kemajuan yang menurun, seperti bilangan bulat taknegatif, untuk membuktikan bahwa pengulangan tidak berlangsung tanpa akhir.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritme berhingga adalah prosedur dengan aturan langkah yang jelas dan berhenti setelah sejumlah langkah berhingga untuk masukan dalam domain yang dinyatakan. Konstruksi untuk klaim $\exists x\,P(x)$ menghasilkan suatu keluaran $x$ dan membuktikan bahwa $P(x)$ benar.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun prosedur sebagai: tetapkan masukan; lakukan langkah yang ditentukan; perbarui ukuran kemajuan $m\in\mathbb{N}$; berhenti saat kondisi keluaran terpenuhi. Jika setiap putaran menurunkan $m$ secara ketat dan $m$ tidak dapat negatif, prosedur tidak mungkin berputar selamanya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk menunjukkan bahwa ada bilangan genap di antara 20 dan 24, mulai dari 21 dan naikkan bilangan satu per satu sampai ditemukan bilangan genap: pemeriksaan menghasilkan 22, sehingga prosedur berhenti setelah satu kenaikan dan keluaran memenuhi $20&lt;22&lt;24$. Latihan: tulis prosedur yang menemukan kelipatan 7 pertama yang lebih besar dari 30, lalu nyatakan jumlah kenaikan dan verifikasi keluarannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kompleksitas formal atau algoritme yang tidak selalu berhenti; pembahasan terminasi lebih lanjut dapat dirujuk ke teori komputabilitas.</p>
<h4>Keterkaitan</h4><p>Pembaca memerlukan pemahaman tentang kuantor eksistensial dan bilangan asli; gagasan konstruksi bukti ini sejalan dengan pembahasan pembuktian dalam Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Menyebut beberapa contoh keluaran tanpa menetapkan prosedur umum atau tanpa membuktikan bahwa prosedur berhenti tidak cukup untuk membuktikan klaim eksistensi umum.</p>
</details>
<details>
<summary><h3>B. Contoh konstruksi hasil bagi dan sisa pada algoritma pembagian Euclid</h3></summary>
<p><strong>Brief:</strong> Subbab ini membangun hasil bagi dan sisa untuk pembagian bilangan bulat dengan pembagi positif. Konstruksi memakai pengurangan berulang dan menghubungkannya dengan bentuk $a=bq+r$ serta batas sisa yang diperlukan.</p>
<h4>Tujuan</h4><p>Pembaca dapat menjalankan algoritma pembagian untuk bilangan bulat taknegatif dan memeriksa bahwa hasilnya memenuhi $a=bq+r$ dengan $0\le r&lt;b$.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan domain masukan: $a\in\mathbb{Z}_{\ge0}$ dan $b\in\mathbb{Z}_{>0}$.</li><li>Kurangi $b$ dari nilai sementara selama nilai itu masih sekurang-kurangnya $b$.</li><li>Hitung banyak pengurangan sebagai hasil bagi $q$ dan nilai yang tersisa sebagai sisa $r$.</li><li>Gunakan batas $0\le r&lt;b$ untuk menunjukkan bahwa proses berhenti dan keluaran memenuhi identitas pembagian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $a\ge0$ dan $b&gt;0$, hasil bagi $q$ dan sisa $r$ memenuhi $a=bq+r$ serta $0\le r&lt;b$. Algoritma pembagian Euclid dalam subbab ini berarti pengurangan berulang untuk memperoleh pasangan tersebut, bukan algoritma FPB yang dibahas pada subbab C.</p>
<h4>Rumus &amp; prosedur</h4><p>Mulai dengan $r:=a$ dan $q:=0$; selama $r\ge b$, ganti $r:=r-b$ dan $q:=q+1$. Pada akhir proses, $a=bq+r$ tetap berlaku karena setiap pengurangan menambah satu pada $q$ dan mengurangi $r$ sebesar $b$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $a=47$ dan $b=6$, pengurangan berulang berlangsung tujuh kali: $47-6\cdot7=5$, sehingga $q=7$, $r=5$, dan $47=6\cdot7+5$ dengan $0\le5&lt;6$. Latihan: tentukan $q$ dan $r$ untuk $a=83$, $b=9$, lalu verifikasi identitas dan batas sisanya.</p>
<h4>Batas Cakupan</h4><p>Prosedur dijelaskan untuk pembilang taknegatif dan pembagi positif; pembagian dengan pembilang negatif memerlukan penetapan konvensi tanda yang konsisten.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah operasi bilangan bulat dan pembuktian ketaksamaan; bentuk pembagian ini menjadi dasar algoritme FPB yang dibahas Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Menerima sisa yang sama dengan pembagi atau menulis identitas $a=bq+r$ tanpa memeriksa batas $0\le r&lt;b$ membuat hasil tidak memenuhi definisi.</p>
</details>
<details>
<summary><h3>C. Algoritma pencarian koefisien kombinasi linear (FPB/Bézout)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperlihatkan bagaimana algoritme Euclid bukan hanya menghitung FPB, tetapi juga menghasilkan koefisien bilangan bulat yang menuliskan FPB sebagai kombinasi linear dua masukan. Perhitungan balik dilakukan dengan mengganti setiap sisa menggunakan persamaan pembagian sebelumnya.</p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung FPB dua bilangan positif dan memperoleh bilangan bulat $x,y$ yang memenuhi $ax+by=\operatorname{FPB}(a,b)$.</p>
<h4>Poin bahasan</h4><ul><li>Jalankan pembagian berulang hingga sisa nol; sisa taknol terakhir adalah FPB.</li><li>Simpan persamaan pembagian, bukan hanya nilai sisanya.</li><li>Lakukan substitusi balik untuk menyatakan sisa terakhir sebagai kombinasi linear masukan awal.</li><li>Bedakan koefisien Bézout, yang dapat negatif, dari hasil bagi dan sisa yang muncul pada pembagian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan $d=\operatorname{FPB}(a,b)$ disebut kombinasi linear bilangan bulat dari $a$ dan $b$ jika terdapat $x,y\in\mathbb{Z}$ sehingga $d=ax+by$. Identitas Bézout menyatakan bahwa koefisien semacam itu dapat diperoleh untuk dua bilangan bulat yang tidak keduanya nol (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung berturut-turut $a=bq_1+r_1$, $b=r_1q_2+r_2$, dan seterusnya hingga $r_{n-2}=r_{n-1}q_n+0$. Ambil $d=r_{n-1}$, lalu substitusikan persamaan sebelumnya secara mundur sampai diperoleh $d=ax+by$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 26 dan 10, diperoleh $26=2\cdot10+6$, $10=1\cdot6+4$, $6=1\cdot4+2$, dan $4=2\cdot2+0$. Maka $\operatorname{FPB}(26,10)=2$; substitusi balik memberi $2=6-4=6-(10-6)=2\cdot26-5\cdot10$. Latihan: temukan FPB serta satu pasangan koefisien Bézout untuk 35 dan 12, lalu periksa hasilnya dengan substitusi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengulas implementasi numerik berukuran sangat besar atau penggunaan koefisien Bézout dalam sistem kongruensi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah algoritma pembagian pada subbab B; substitusi balik memberi contoh konstruksi yang terkait dengan teori keterbagian dalam Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan tanda atau substitusi yang berhenti sebelum sisa terakhir dapat menghasilkan identitas yang bukan kombinasi linear dari masukan awal.</p>
</details>
<details>
<summary><h3>D. Bukti terminasi dan kebenaran keluaran algoritme (loop invariant sederhana)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memberi kerangka untuk membuktikan algoritme yang berulang dengan dua pertanyaan terpisah: apakah perulangan berhenti, dan apakah keluaran akhirnya benar? Invariant membantu menghubungkan keadaan awal dengan keadaan akhir, sedangkan ukuran kemajuan yang menurun membuktikan terminasi.</p>
<h4>Tujuan</h4><p>Pembaca dapat menyatakan satu invariant, membuktikan bahwa invariant dipertahankan, dan memakai ukuran menurun untuk membenarkan algoritme sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Invariant adalah pernyataan tentang keadaan algoritme yang benar sebelum dan sesudah setiap putaran.</li><li>Buktikan inisialisasi: invariant benar sebelum perulangan pertama.</li><li>Buktikan pemeliharaan: jika invariant benar sebelum putaran, pembaruan menjaga kebenarannya.</li><li>Buktikan terminasi terpisah dengan ukuran kemajuan bilangan bulat taknegatif yang turun ketat.</li><li>Gunakan invariant dan kondisi berhenti bersama-sama untuk menurunkan sifat keluaran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Invariant perulangan adalah proposisi $I(s)$ tentang keadaan $s$ yang benar pada setiap awal putaran. Dalam algoritma pengurangan untuk pembagian, invariant yang sesuai ialah $a=bq+r$; ukuran $r$ turun setiap kali $r\ge b$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk algoritma pada subbab B, mula-mula $a=b\cdot0+a$, jadi invariant berlaku. Setiap pembaruan $(q,r)\mapsto(q+1,r-b)$ mempertahankan $bq+r=a$; karena $r$ berkurang sebesar $b&gt;0$ dan tidak negatif selama putaran berlangsung, perulangan berhenti, lalu kondisi berhenti memberi $r&lt;b$.</p>
<h4>Contoh &amp; latihan</h4><p>Pada $a=47$, $b=6$, invariant $47=6q+r$ berlaku untuk keadaan awal $(q,r)=(0,47)$ dan tetap berlaku setelah setiap pengurangan; akhirnya $(q,r)=(7,5)$, sehingga identitas dan batas sisa keduanya terbukti. Latihan: tulis invariant serta ukuran yang menurun untuk prosedur pengurangan berulang pada $a=29$, $b=8$, lalu sebutkan keadaan akhirnya.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada satu invariant aritmetis sederhana; pembuktian program dengan keadaan bersarang dan struktur data tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah pembagian Euclid pada subbab B; kerangka langkah pembuktian ini berkaitan dengan pembahasan argumen dan pembuktian formal dalam Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Membuktikan bahwa invariant dipertahankan saja tidak membuktikan terminasi, dan membuktikan terminasi saja tidak membuktikan bahwa keluarannya benar.</p>
</details>
<details>
<summary><h3>E. Perbandingan biaya langkah algoritme konstruktif vs uji coba buta</h3></summary>
<p><strong>Brief:</strong> Subbab ini membandingkan pencarian terarah dengan memeriksa kandidat satu demi satu tanpa memanfaatkan struktur masalah. Ukuran yang dipakai adalah jumlah langkah dasar, sehingga perbandingan berfokus pada pekerjaan yang dapat dihitung dan bukan pada klaim waktu eksekusi universal.</p>
<h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah langkah pada dua prosedur sederhana dan menjelaskan bagaimana jumlah langkah berubah saat ukuran masukan bertambah.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan dengan jelas operasi apa yang dihitung sebagai satu langkah.</li><li>Bandingkan pengurangan berulang untuk mencari hasil bagi dengan uji coba kandidat satu per satu.</li><li>Nyatakan bahwa biaya bergantung pada bentuk masukan, bukan hanya pada contoh kecil.</li><li>Bedakan jumlah langkah dari waktu nyata, yang juga dipengaruhi perangkat dan biaya tiap operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Biaya langkah adalah banyaknya operasi dasar yang dilakukan menurut model penghitungan yang telah ditetapkan. Untuk pembagian berulang pada $a\ge0$ dan $b&gt;0$, jumlah pengurangan ialah $q=\lfloor a/b\rfloor$; jumlah ini dapat besar ketika $b$ kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika setiap pengurangan dihitung satu langkah, algoritma pada subbab B memakai tepat $q$ langkah pengurangan. Sebagai pembanding, pencarian linear yang memeriksa kandidat $1,2,\ldots,n$ sampai menemukan sasaran pada posisi $k$ memakai $k$ pemeriksaan; pada kasus terburuk, jumlahnya $n$.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membagi 100 dengan 10 melalui pengurangan berulang diperlukan 10 pengurangan, sedangkan membagi 100 dengan 1 memerlukan 100 pengurangan. Pada pencarian linear atas daftar 12 unsur, sasaran di posisi ke-9 memerlukan 9 pemeriksaan. Latihan: hitung jumlah pengurangan untuk membagi 84 dengan 7 dan 84 dengan 2, lalu jelaskan mengapa hasilnya berbeda meskipun pembilangnya sama.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini tidak menganalisis kelas kompleksitas formal, waktu bit, atau kinerja pada masukan acak; pembahasan tersebut memerlukan materi algoritme dan kompleksitas yang lebih lanjut.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah prosedur pembagian serta kemampuan menghitung banyak langkah; pembahasan algoritme dan analisisnya dapat dilanjutkan dengan Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa algoritme selalu lebih cepat hanya dari satu contoh mengabaikan ukuran masukan, model biaya, dan kemungkinan bahwa prosedur konstruktif itu sendiri memiliki banyak langkah.</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Membedakan bukti konstruktif dan tak konstruktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan bukti yang memberikan saksi secara eksplisit dari bukti yang hanya menjamin keberadaan, serta membahas kegunaan dan batas masing-masing pendekatan. Simbol dan teknik mengikuti pengantar pembuktian matematis (lihat <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>).</p>
<details>
<summary><h3>A. Contoh klasik tak konstruktif: eksistensi irasional x^y yang rasional (√2^√2)</h3></summary>
<p><strong>Brief:</strong> Contoh ini membuktikan adanya pasangan bilangan irasional yang pangkatnya rasional dengan membagi penalaran menjadi dua kemungkinan, tanpa perlu menentukan kemungkinan mana yang berlaku.</p>
<h4>Tujuan</h4><p>Peserta dapat menjelaskan dalam dua langkah mengapa terdapat irasional $x,y$ sehingga $x^y$ rasional.</p>
<h4>Poin bahasan</h4><ul><li>Ambil $a=(\sqrt{2})^{\sqrt{2}}$; nilai $a$ positif, tetapi status rasional atau irasionalnya tidak dipakai sebagai asumsi.</li><li>Jika $a$ rasional, pilih $x=\sqrt{2}$ dan $y=\sqrt{2}$.</li><li>Jika $a$ irasional, pilih $x=a$ dan $y=\sqrt{2}$; kedua pilihan memberi pangkat rasional.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan disebut rasional jika dapat ditulis sebagai hasil bagi dua bilangan bulat dengan penyebut tak nol; bilangan yang bukan rasional disebut irasional. Di sini $a=(\sqrt{2})^{\sqrt{2}}$ dan tujuan adalah menunjukkan adanya $x,y\notin\mathbb{Q}$ dengan $x^y\in\mathbb{Q}$ (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa kasus $a\in\mathbb{Q}$ atau $a\notin\mathbb{Q}$. Kasus pertama menghasilkan $(\sqrt{2})^{\sqrt{2}}=a\in\mathbb{Q}$; kasus kedua menghasilkan $a^{\sqrt{2}}=((\sqrt{2})^{\sqrt{2}})^{\sqrt{2}}=(\sqrt{2})^2=2\in\mathbb{Q}$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus kedua, $x=a$ irasional menurut asumsi kasus, $y=\sqrt{2}$ irasional, dan $x^y=2$. Latihan: tuliskan saksi $(x,y)$ untuk setiap kasus dan verifikasi nilai $x^y$; skor penuh memerlukan dua pasangan dan dua verifikasi.</p>
<h4>Batas Cakupan</h4><p>Bukti ini tidak menentukan apakah $a$ rasional, dan tidak mengulas pembuktian transendensi; pembahasan sifat bilangan real dapat dilanjutkan dengan Bloch (2011).</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi rasional dan irasional serta hukum trikotomi; lanjutkan ke pembandingan metode pada subbab B (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Jangan menyatakan bahwa contoh tersebut membuktikan $\sqrt{2}^{\sqrt{2}}$ irasional: bukti hanya memakai dua kasus dan tidak menetapkan kasus mana yang benar.</p>
</details>
<details>
<summary><h3>B. Bandingkan gaya bukti eksistensi konstruktif vs bukti lewat hukum tengah terkecuali</h3></summary>
<p><strong>Brief:</strong> Bukti eksistensi konstruktif menyajikan saksi yang dapat diperiksa, sedangkan bukti tak konstruktif dapat menyimpulkan keberadaan melalui pemisahan kasus atau penyangkalan tanpa mengidentifikasi saksi yang berlaku.</p>
<h4>Tujuan</h4><p>Peserta dapat mengklasifikasikan dua argumen eksistensi dan menyebutkan saksi eksplisit apabila tersedia.</p>
<h4>Poin bahasan</h4><ul><li>Bentuk eksistensi adalah $\exists x\,P(x)$; pendekatan konstruktif menunjukkan suatu $c$ dan memverifikasi $P(c)$.</li><li>Bukti tak langsung dapat menganggap tidak ada saksi, lalu memperoleh kontradiksi, tanpa menghasilkan objek yang memenuhi $P$.</li><li>Hukum tertium non datur menyatakan $P\lor\neg P$; pemisahan kasus dapat memberi kesimpulan eksistensi meski kasus aktual tidak dipilih secara eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti konstruktif eksistensi memberikan objek atau prosedur pembentukan saksi beserta verifikasi predikatnya. Sebutan tak konstruktif mengacu pada bentuk bukti yang tidak menyediakan saksi teridentifikasi dalam pengertian yang sedang digunakan; klasifikasi ini dapat bergantung pada standar konstruktivitas (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $\exists x\,P(x)$ secara konstruktif, nyatakan $c$, lalu buktikan $P(c)$. Untuk argumen tak langsung, andaikan $\forall x\,\neg P(x)$ dan turunkan kontradiksi; untuk pemisahan kasus, buktikan kesimpulan pada masing-masing cabang $Q$ dan $\neg Q$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh konstruktif: terdapat bilangan genap prima, karena saksi $2$ memenuhi definisi prima dan genap. Latihan: klasifikasikan kalimat “ada bilangan bulat $n$ dengan $n^2=9$” jika bukti menyebut $n=3$; jawab konstruktif atau tak konstruktif dan verifikasi dengan satu substitusi.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membandingkan seluruh sistem logika formal; pembahasan logika predikat dan kuantor dapat dirujuk pada Rosen (2019).</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah kuantor eksistensial dan negasinya; sesudahnya, subbab C menerapkan perbedaan tersebut pada komputasi dan rekayasa (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan setiap bukti dengan kontradiksi sebagai bukti tak konstruktif: kontradiksi dapat pula dipakai untuk membuktikan sifat objek yang sudah diberikan secara eksplisit.</p>
</details>
<details>
<summary><h3>C. Kegunaan praktis bukti konstruktif pada ilmu komputer dan rekayasa</h3></summary>
<p><strong>Brief:</strong> Konstruksi saksi dapat diterjemahkan menjadi algoritme, keluaran yang dapat diuji, atau rancangan yang memenuhi spesifikasi, dengan syarat prosedurnya efektif dan asumsi masukan dinyatakan.</p>
<h4>Tujuan</h4><p>Peserta dapat menghubungkan satu pernyataan eksistensi konstruktif dengan prosedur yang menghasilkan dan memeriksa saksi.</p>
<h4>Poin bahasan</h4><ul><li>Dalam ilmu komputer, konstruksi dapat memberi algoritme pembentuk objek, seperti pewarnaan simpul atau jadwal yang memenuhi batasan.</li><li>Dalam rekayasa, saksi dapat berupa parameter rancangan yang lolos pemeriksaan spesifikasi matematis.</li><li>Keberadaan algoritme tidak otomatis berarti efisien; jumlah langkah dan kebutuhan sumber daya tetap perlu dianalisis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritme konstruktif adalah prosedur yang, untuk masukan yang memenuhi prasyarat, menghasilkan objek keluaran dalam sejumlah langkah yang terdefinisi. Jika spesifikasi dinyatakan $P(x)$, kebenaran prosedur menuntut keluaran $x$ dengan $P(x)$, bukan sekadar argumen bahwa keluaran semacam itu ada (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Nyatakan masukan dan prasyarat, jalankan prosedur pembentukan $x$, kemudian verifikasi $P(x)$. Sebagai pola, jika $x=f(u)$ dan dapat dibuktikan bahwa $P(f(u))$ untuk setiap masukan sah $u$, maka $f$ merupakan konstruksi saksi bagi keluarga kasus tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk setiap bilangan bulat $n$, bilangan $n(n+1)$ genap karena salah satu dari dua bilangan bulat berurutan $n$ dan $n+1$ genap; prosedurnya menghitung hasil kali itu, dengan verifikasi keterbagian oleh $2$. Latihan: untuk masukan $n=7$, hitung saksi hasil kali dan tunjukkan pembaginya; satu keluaran dan satu pemeriksaan diminta.</p>
<h4>Batas Cakupan</h4><p>Contoh ini tidak menganalisis kompleksitas algoritme atau ketahanan sistem; analisis efisiensi dan validasi rekayasa memerlukan spesifikasi dan asumsi tambahan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah memahami kuantor dan fungsi; lanjutkan dengan membandingkan manfaat pendekatan lain pada subbab D (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Jangan menyimpulkan bahwa suatu rancangan praktis tersedia hanya dari bukti keberadaan yang tidak memberi cara memperoleh atau menguji parameternya.</p>
</details>
<details>
<summary><h3>D. Situasi ketika bukti tak konstruktif jauh lebih singkat atau masih dibutuhkan</h3></summary>
<p><strong>Brief:</strong> Bukti tak konstruktif dapat meringkas argumen ketika sasaran hanya menyangkut keberadaan, tetapi tidak menggantikan konstruksi jika aplikasi memerlukan saksi, prosedur, atau batas sumber daya.</p>
<h4>Tujuan</h4><p>Peserta dapat memberikan satu alasan sah untuk memakai bukti tak konstruktif dan satu keterbatasan yang harus dinyatakan.</p>
<h4>Poin bahasan</h4><ul><li>Argumen melalui kontradiksi kadang lebih pendek daripada membangun objek secara langsung.</li><li>Prinsip kekompakan atau teknik lain dapat menjamin keberadaan objek tanpa prosedur pembentukannya.</li><li>Dalam aplikasi, bukti demikian mungkin belum cukup untuk menemukan solusi atau menilai waktu pencarian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti eksistensi tak konstruktif menunjukkan $\exists x\,P(x)$ tanpa memberikan saksi eksplisit dalam metode yang digunakan. Keabsahan logisnya tidak berarti argumen itu keliru; yang berbeda ialah informasi yang diberikan tentang objek tersebut (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan keberadaan melalui kontradiksi, anggap $\neg\exists x\,P(x)$, yang setara dengan $\forall x\,\neg P(x)$ dalam logika klasik, lalu turunkan pernyataan yang mustahil. Setelah kontradiksi diperoleh, simpulkan $\exists x\,P(x)$, tetapi jangan mengklaim bahwa saksi telah dihitung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh singkat: tidak semua bilangan bulat positif merupakan kuadrat sempurna, sebab $2$ bukan kuadrat bilangan bulat; jadi terdapat bilangan bulat positif yang bukan kuadrat sempurna, dengan saksi $2$. Latihan: tulis satu kalimat yang menjelaskan mengapa contoh ini sebenarnya konstruktif, bukan sekadar menyatakan keberadaan; jawaban harus menyebutkan saksinya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menyatakan bahwa bukti tak konstruktif selalu diperlukan atau lebih ringkas; pilihan metode bergantung pada sasaran dan konteks.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah negasi kuantor dan kontradiksi; subbab E menggunakan gagasan itu untuk mengklasifikasikan cuplikan bukti (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap kesimpulan “ada” sebagai algoritme pencarian; bukti dapat menjamin saksi tanpa menerangkan cara menemukannya.</p>
</details>
<details>
<summary><h3>E. Latihan mengklasifikasikan lima cuplikan bukti eksistensi</h3></summary>
<p><strong>Brief:</strong> Latihan ini meminta pembaca mengidentifikasi apakah tiap argumen menyajikan saksi, memakai pemisahan kasus, atau menyimpulkan keberadaan tanpa konstruksi eksplisit.</p>
<h4>Tujuan</h4><p>Peserta dapat mengklasifikasikan kelima cuplikan sebagai konstruktif atau tak konstruktif dan mendukung setiap klasifikasi dengan satu alasan.</p>
<h4>Poin bahasan</h4><ul><li>Periksa apakah objek tertentu disebutkan dan sifatnya diverifikasi.</li><li>Perhatikan apakah argumen memakai dua kasus tanpa menentukan kasus yang berlaku.</li><li>Bedakan bukti yang hanya menjamin eksistensi dari bukti yang menyertakan prosedur atau saksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cuplikan diklasifikasikan konstruktif jika menyajikan saksi atau prosedur yang menghasilkan saksi dan mengaitkannya dengan sifat yang diminta. Untuk latihan ini, bukti yang hanya memakai kasus atau kontradiksi tanpa saksi teridentifikasi diklasifikasikan tak konstruktif (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap cuplikan, catat (1) klaim eksistensi, (2) saksi atau prosedur yang diberikan, dan (3) verifikasi sifatnya; putuskan klasifikasi hanya setelah tiga unsur itu diperiksa. Klasifikasi tidak menilai panjang atau keindahan bukti.</p>
<h4>Contoh &amp; latihan</h4><p>Lima cuplikan: (1) “$4$ adalah bilangan genap positif”, sebab $4=2\cdot2$; (2) “andaikan tidak ada bilangan prima, maka hasil kali semua bilangan prima ditambah satu memberi kontradiksi”; (3) “untuk bilangan bulat $n$, pilih $n+1$ sebagai bilangan yang lebih besar”; (4) “misalkan $r=\sqrt{2}$ atau $r\ne\sqrt{2}$, lalu gunakan cabang yang menjamin objek yang dicari”; (5) “pilih $x=3$ dan periksa $x^2=9$”. Latihan terukur: beri satu label untuk masing-masing cuplikan dan satu alasan singkat; pada (2), sebutkan pula apakah kesimpulannya memberi saksi prima atau justru membuktikan banyaknya bilangan prima.</p>
<h4>Batas Cakupan</h4><p>Cuplikan (2) merangkum argumen klasik bahwa bilangan prima tidak berhingga, bukan bukti lengkap tentang faktorisasi; gunakan buku teori bilangan untuk rincian.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi prima, genap, dan eksistensi; sesudah latihan, subbab F membahas cara memperbaiki klaim yang tidak cukup didukung (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Jangan memberi label hanya berdasarkan ada atau tidaknya simbol “pilih”; pastikan objek yang disebut benar-benar memenuhi predikat dan mencakup semua kasus yang diperlukan.</p>
</details>
<details>
<summary><h3>F. Menghindari klaim 'ada' tanpa landasan konstruksi maupun bukti kontradiksi</h3></summary>
<p><strong>Brief:</strong> Klaim eksistensi harus ditopang oleh saksi yang diverifikasi, konstruksi umum, pembuktian kasus yang lengkap, atau argumen logis sah; intuisi dan contoh terbatas tidak cukup untuk kesimpulan umum.</p>
<h4>Tujuan</h4><p>Peserta dapat merevisi satu klaim eksistensi yang tidak beralasan dengan menambahkan saksi dan verifikasi atau menyusun argumen sah.</p>
<h4>Poin bahasan</h4><ul><li>Contoh menunjukkan keberadaan hanya apabila objek yang dicontohkan memenuhi syarat klaim.</li><li>Pengujian sejumlah kasus tidak membuktikan klaim untuk seluruh bilangan atau seluruh objek.</li><li>Setiap bukti melalui kontradiksi wajib menyatakan asumsi negasi yang tepat dan menunjukkan kontradiksi yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan $\exists x\in S\,P(x)$ menyatakan bahwa setidaknya satu unsur $S$ memenuhi $P$. Untuk membenarkannya, sebutkan $c\in S$ dan buktikan $P(c)$, atau berikan argumen yang secara sah menurunkan eksistensi dari asumsi lain (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Audit klaim dengan urutan: tulis domain $S$, rumuskan predikat $P$, tentukan apakah bukti memberi saksi atau memakai strategi lain, lalu verifikasi setiap langkah. Jika memakai kontradiksi, mulai dari $\neg\exists x\in S\,P(x)$ dan pastikan hasil akhirnya bertentangan dengan fakta atau asumsi yang telah dibuktikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: klaim “ada bilangan bulat positif yang lebih besar dari $10$” didukung saksi $11$, karena $11\in\mathbb{Z}_{>0}$ dan $11&gt;10$. Latihan: perbaiki kalimat “ada bilangan genap yang juga prima” dengan satu saksi dan dua pemeriksaan definisi; jawaban terukur memuat bilangan, keterbagian oleh $2$, dan alasan keprimaan.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak mengajarkan seluruh teknik pembuktian atau fondasi konstruktivisme; untuk pengembangan sistematis, lanjutkan ke buku pembuktian matematis dan logika formal.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi domain, predikat, dan kuantor; materi ini merangkum pembedaan bukti dalam Bab 13 dan dapat dilanjutkan dengan latihan pembuktian pada Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Jangan menulis “jelas ada” atau menggeneralisasi dari beberapa contoh tanpa menunjukkan saksi, prosedur, atau inferensi yang membuktikan klaim.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Kesalahan umum dalam analisis kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menemukan dan memperbaiki kekeliruan dalam bukti yang dibagi menjadi beberapa kasus, bukan mengulang seluruh teori pembuktian. Sebagai pengantar pembuktian berbasis kasus, lihat <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Kasus tidak lengkap (missing cases) yang mematahkan kesahihan bukti</h3></summary>
<p><strong>Brief:</strong> Analisis kasus hanya mencakup semua kemungkinan jika gabungan kasusnya meliputi seluruh domain yang sedang dibuktikan. Kasus yang terlewat dapat membuat argumen tampak lengkap, padahal kesimpulan belum berlaku untuk setiap objek.</p>
<h4>Tujuan</h4><p>Peserta dapat memeriksa kelengkapan pembagian kasus dengan menguji apakah gabungan kasus mencakup seluruh domain.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan domain terlebih dahulu, misalnya semua bilangan bulat, bilangan real, atau objek yang memenuhi syarat tertentu.</li><li>Nyatakan kondisi setiap kasus secara eksplisit; jangan mengandalkan contoh sebagai pengganti daftar kemungkinan.</li><li>Bedakan “tidak ada tumpang tindih” dari “tidak ada kemungkinan yang terlewat”: keduanya merupakan pemeriksaan yang berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kasus-kasus $C_1,\ldots,C_k$ lengkap pada domain $D$ jika $D\subseteq C_1\cup\cdots\cup C_k$. Jika kasus juga saling lepas, maka setiap objek di $D$ berada tepat pada satu kasus.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan domain $D$, lalu uji apakah setiap $x\in D$ memenuhi sedikitnya satu kondisi kasus. Untuk bilangan bulat, pemisahan $n<0$ atau $n\geq 0$ lengkap karena tepat satu kondisi berlaku bagi setiap $n\in\mathbb Z$.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan seseorang hendak membuktikan bahwa $n^2\geq 0$ untuk setiap $n\in\mathbb Z$, lalu hanya membahas $n>0$ dan $n<0$. Pembagian itu melewatkan $n=0$; nilai yang terlewat menghasilkan $0^2=0$, sehingga klaim memang benar, tetapi bukti dengan dua kasus tersebut belum mencakup seluruh domain. Perbaikannya ialah memakai $n\geq 0$ dan $n<0$. Latihan: untuk domain $D=\mathbb Z$, tentukan apakah kasus $n<0$, $n=0$, dan $n>0$ lengkap; tuliskan gabungannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memeriksa kelengkapan, tetapi tidak membahas seluruh teknik membuktikan implikasi atau kesetaraan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah memahami kuantor universal dan himpunan; pembahasan pembuktian langsung dapat dilanjutkan dengan Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Menguji beberapa nilai yang mudah tanpa membuktikan bahwa kasus yang dicantumkan mencakup semua anggota domain.</p>
</details>
<details>
<summary><h3>B. Redundansi dan tumpang tindih kasus yang mengaburkan alur logika</h3></summary>
<p><strong>Brief:</strong> Kasus yang berulang atau saling beririsan tidak selalu membuat kesimpulan salah, tetapi dapat menyulitkan pembaca melihat bahwa setiap kemungkinan telah ditangani. Periksa apakah pembagian kasus dimaksudkan sebagai partisi atau hanya sebagai penutup domain.</p>
<h4>Tujuan</h4><p>Peserta dapat mengubah pembagian kasus yang tumpang tindih menjadi susunan yang lebih jelas tanpa menghilangkan kemungkinan dalam domain.</p>
<h4>Poin bahasan</h4><ul><li>Kasus saling lepas jika tidak ada objek yang memenuhi dua kondisi berbeda sekaligus.</li><li>Kasus yang tumpang tindih boleh digunakan jika argumen tetap menangani semua objek, tetapi batas irisan perlu diperiksa.</li><li>Pengulangan kasus menambah pekerjaan pembaca dan berisiko menimbulkan perbedaan langkah yang tidak diperlukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kasus $C_i$ dan $C_j$ tumpang tindih jika $C_i\cap C_j\neq\varnothing$. Pembagian merupakan partisi domain $D$ apabila kasus-kasusnya saling lepas dan gabungannya tepat $D$.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa setiap irisan $C_i\cap C_j$, lalu uji gabungan semua kasus terhadap $D$. Jika batasnya berulang, ubah, misalnya, “$x\leq 0$ atau $x\geq 0$” menjadi kasus saling lepas “$x<0$” dan “$x\geq 0$”.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk membuktikan $|x|=x$ jika $x\geq 0$ dan $|x|=-x$ jika $x<0$, pembagian $x\leq0$ dan $x\geq0$ membuat $x=0$ masuk kedua kasus. Tidak ada kontradiksi: kedua rumus memberi $0$ saat $x=0$. Namun, pembagian $x<0$ dan $x\geq0$ lebih jelas dan tetap mencakup semua bilangan real. Latihan: untuk $x\in\mathbb R$, tuliskan tiga interval saling lepas yang mencakup domain dan memiliki batas di $-1$ serta $1$.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas kejelasan struktur kasus, bukan syarat kebenaran khusus untuk pembuktian dengan induksi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah operasi irisan dan gabungan himpunan; gagasan pembagian domain juga digunakan dalam pembuktian, sebagaimana dibahas oleh Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Menganggap adanya irisan otomatis membatalkan bukti, atau sebaliknya mengabaikan batas irisan ketika alur bukti bergantung padanya.</p>
</details>
<details>
<summary><h3>C. Kesimpulan tak seragam antar-cabang kasus (membuktikan klaim berbeda)</h3></summary>
<p><strong>Brief:</strong> Setiap cabang kasus harus membuktikan klaim sasaran yang sama, meskipun alasan yang digunakan berbeda. Kesimpulan yang hanya benar pada satu cabang tidak dapat menggantikan kesimpulan universal yang sedang dibuktikan.</p>
<h4>Tujuan</h4><p>Peserta dapat menyatakan klaim sasaran yang sama pada setiap cabang dan menemukan cabang yang berhenti pada kesimpulan perantara.</p>
<h4>Poin bahasan</h4><ul><li>Tulis ulang klaim utama sebelum memulai setiap cabang, termasuk syarat yang harus dipenuhi.</li><li>Bedakan fakta antara yang membantu pembuktian dari kesimpulan akhir cabang.</li><li>Sesudah semua cabang selesai, gabungkan hasil hanya jika semuanya mendukung klaim yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk membuktikan $P(x)$ melalui kasus lengkap $C_1,\ldots,C_k$, diperlukan $\forall i,\ \forall x\in C_i,\ P(x)$. Kesimpulan cabang berupa $Q_i(x)$ belum cukup jika tidak menunjukkan $P(x)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Di awal tiap cabang, tulis “andaikan $x\in C_i$; akan dibuktikan $P(x)$”. Di akhir, cocokkan baris kesimpulan cabang dengan $P(x)$; jika berbeda, tambahkan penghubung logis yang sah atau perbaiki argumen.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim: $n^2+3n+1$ ganjil untuk setiap $n\in\mathbb Z$. Jika $n=2k$, maka $n^2+n=4k^2+2k=2(2k^2+k)$, jadi genap. Jika $n=2k+1$, maka $n^2+n=(2k+1)^2+(2k+1)=4k^2+6k+2=2(2k^2+3k+1)$, juga genap. Kesimpulan “$n$ ganjil” pada cabang kedua saja bukan kesimpulan sasaran; perhitungan perlu sampai pada kegenapan. Latihan: buktikan melalui kasus paritas bahwa $n^2$ dan $n$ memiliki paritas yang sama, dengan menuliskan kesimpulan pada kedua cabang.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak mengajarkan seluruh teknik manipulasi aljabar yang mungkin diperlukan untuk menurunkan klaim sasaran.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi bilangan genap dan ganjil; latihan pembuktian dengan kasus dapat dikembangkan melalui Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Menutup cabang dengan fakta yang benar, tetapi tidak menunjukkan bahwa fakta tersebut mengimplikasikan klaim utama.</p>
</details>
<details>
<summary><h3>D. Penyalahgunaan frasa 'tanpa mengurangi keumuman' pada situasi asimetris</h3></summary>
<p><strong>Brief:</strong> Frasa “tanpa mengurangi keumuman” hanya layak dipakai jika pertukaran atau pemilihan wakil yang dilakukan memang mempertahankan masalah. Jika peran variabel tidak simetris, mengubah urutan variabel dapat mengubah kebenaran klaim.</p>
<h4>Tujuan</h4><p>Peserta dapat memeriksa apakah simetri asumsi dan kesimpulan membenarkan pemilihan urutan variabel tanpa kehilangan kasus.</p>
<h4>Poin bahasan</h4><ul><li>Kenali apakah klaim tetap sama ketika dua variabel dipertukarkan.</li><li>Pastikan pertukaran variabel membawa setiap kemungkinan ke kemungkinan lain yang tercakup dalam argumen.</li><li>Jika sifat simetri tidak tersedia, tangani kedua urutan secara terpisah atau nyatakan asumsi tambahan yang sah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klaim $P(a,b)$ simetris terhadap pertukaran variabel jika $P(a,b)\leftrightarrow P(b,a)$. Tanpa simetri tersebut, pembatasan pada $a\leq b$ belum tentu mewakili kasus $a>b$.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebelum menulis “tanpa mengurangi keumuman, anggap $a\leq b$”, tunjukkan bahwa pertukaran $(a,b)\mapsto(b,a)$ mempertahankan hipotesis dan kesimpulan. Jika tidak, bagi menjadi $a\leq b$ dan $a>b$.</p>
<h4>Contoh &amp; latihan</h4><p>Pernyataan “jika $a$ membagi $b$, maka $a\leq b$” untuk bilangan bulat positif tidak mengizinkan asumsi tanpa bukti bahwa $a\leq b$ melalui pertukaran variabel: relasi “membagi” tidak simetris. Pasangan $(a,b)=(2,4)$ memenuhi $2\mid4$, sedangkan setelah ditukar, $4\mid2$ salah. Latihan: untuk bilangan real $a,b$, tentukan apakah “$a+b\geq0$” simetris terhadap pertukaran; berikan alasan dalam satu kalimat.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pembenaran simetri dan tidak mencakup semua penggunaan teknik normalisasi dalam matematika.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah memahami implikasi dan kuantor; pembahasan penalaran dan strategi pembuktian terkait dapat dilanjutkan dengan Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap bahwa dua variabel dapat selalu dipertukarkan hanya karena keduanya muncul dalam kalimat yang sama.</p>
</details>
<details>
<summary><h3>E. Daftar periksa perbaikan cepat untuk struktur bukti berbasis kasus</h3></summary>
<p><strong>Brief:</strong> Daftar periksa membantu meninjau bukti secara sistematis sebelum diserahkan atau diterbitkan. Pemeriksaan harus meliputi domain, cakupan kasus, batas antarkasus, dan kesimpulan setiap cabang.</p>
<h4>Tujuan</h4><p>Peserta dapat menggunakan daftar periksa untuk menemukan sedikitnya empat jenis masalah struktur dalam bukti berbasis kasus.</p>
<h4>Poin bahasan</h4><ul><li>Domain dan klaim sasaran dinyatakan sebelum pembagian kasus.</li><li>Setiap anggota domain masuk sedikitnya satu kasus, dan batas kasus diperiksa untuk tumpang tindih yang relevan.</li><li>Setiap cabang memakai asumsi kasusnya dengan benar dan berakhir pada klaim sasaran yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti berbasis kasus untuk klaim $P(x)$ pada domain $D$ tersusun dari pembagian kasus yang mencakup $D$ dan argumen yang menunjukkan $P(x)$ pada setiap bagian. Keberhasilan satu cabang saja tidak membuktikan klaim untuk seluruh domain.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: (1) apa domainnya, (2) apakah $\bigcup_i C_i$ mencakup $D$, (3) apakah irisan kasus menimbulkan pengulangan atau kekaburan, (4) apakah tiap cabang membuktikan $P$, dan (5) apakah pertukaran variabel memiliki alasan simetri.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk $n\in\mathbb Z$, buktikan $n^2\geq0$ dengan kasus $n<0$ dan $n\geq0$. Daftar periksa menunjukkan domainnya jelas, kedua kasus mencakup seluruh bilangan bulat tanpa irisan, dan pada kedua cabang kuadrat bernilai tidak negatif. Latihan: tinjau pembagian $n\leq0$ dan $n\geq0$ untuk domain $\mathbb Z$; sebutkan titik irisan dan satu perubahan yang membuat kasus saling lepas.</p>
<h4>Batas Cakupan</h4><p>Daftar ini merupakan pemeriksaan struktur, bukan pengganti pemeriksaan kebenaran setiap langkah aljabar atau fakta yang digunakan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah materi subbab A–D; penggunaan daftar periksa melengkapi pembelajaran teknik pembuktian yang dibahas oleh Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Mencentang bahwa semua kasus telah ditulis tanpa memastikan setiap cabang benar-benar mencapai kesimpulan yang diminta.</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Latihan terstruktur contoh berlawanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyangkalan pernyataan universal dengan satu objek yang memenuhi syarat awal tetapi menggagalkan kesimpulannya. Fokusnya adalah ketepatan memilih, menghitung, dan memeriksa contoh berlawanan, bukan membuktikan pernyataan universal yang benar. Rujukan pengantar pembuktian: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Soal pernyataan universal salah pada teori bilangan dasar</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyajikan latihan untuk menguji klaim universal sederhana tentang bilangan bulat, bilangan genap, bilangan ganjil, keterbagian, dan bilangan prima. Setiap jawaban harus menyatakan klaim yang diuji, memilih bilangan yang memenuhi syarat, lalu menunjukkan secara aritmetis bahwa kesimpulannya gagal; pendekatan ini sejalan dengan pembahasan kuantor dan bukti dalam Velleman (2019).</p>
<h4>Tujuan</h4><p>Peserta dapat menyanggah sekurang-kurangnya empat dari lima klaim universal teori bilangan dengan contoh yang memenuhi hipotesis dan perhitungan yang benar.</p>
<h4>Poin bahasan</h4><ul><li>Pernyataan “setiap” berarti semua objek dalam domain harus memenuhi sifat yang dinyatakan.</li><li>Untuk menyangkal klaim berbentuk “untuk setiap bilangan bulat n, P(n)”, cukup ditemukan satu bilangan bulat n dengan P(n) salah.</li><li>Contoh penyangkal harus tetap memenuhi syarat awal; objek di luar domain atau di luar hipotesis tidak relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan bulat genap berbentuk $2k$ dan bilangan bulat ganjil berbentuk $2k+1$, dengan $k\in\mathbb{Z}$. Notasi $a\mid b$ berarti terdapat bilangan bulat $q$ sehingga $b=aq$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk klaim $\forall n\in D,\ P(n)$, pilih $n_0\in D$, verifikasi bahwa syarat pada $n_0$ berlaku, kemudian hitung nilai atau sifat yang membuktikan $\neg P(n_0)$. Dalam soal keterbagian, tunjukkan bahwa persamaan $b=aq$ tidak mungkin dipenuhi untuk bilangan bulat $q$.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “setiap bilangan prima adalah ganjil” salah: $2$ adalah prima karena pembagi positifnya hanya $1$ dan $2$, tetapi $2$ genap sebab $2=2\cdot1$. Latihan terukur: sanggah klaim “untuk setiap bilangan bulat ganjil $n$, $n^2+1$ habis dibagi $4$” dengan satu nilai $n$ dan hitung sisa pembagiannya.</p>
<h4>Batas Cakupan</h4><p>Latihan dibatasi pada bilangan bulat dan sifat keterbagian elementer; pembuktian teorema tentang bilangan prima dan aritmetika modular dibahas pada materi teori bilangan tersendiri.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah operasi bilangan bulat dan kuantor universal, sedangkan latihan berikutnya mengalihkan pola penyangkalan ke pertidaksamaan dan fungsi aljabar (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah memberikan bilangan yang tidak memenuhi hipotesis, misalnya memakai bilangan genap untuk menyangkal klaim yang hanya berlaku bagi bilangan ganjil.</p>
</details>
<details>
<summary><h3>B. Soal penyangkalan pertidaksamaan dan fungsi aljabar</h3></summary>
<p><strong>Brief:</strong> Subbab ini melatih pemilihan nilai uji untuk klaim universal mengenai pertidaksamaan, nilai mutlak, dan fungsi. Contoh berlawanan perlu diuji pada domain yang disebutkan serta dihitung tanpa mengubah arah implikasi; penekanan pada struktur implikasi dan negasi ini berkaitan dengan metode pembuktian dalam Bloch (2011).</p>
<h4>Tujuan</h4><p>Peserta dapat menilai lima klaim aljabar dengan menentukan domain, memilih nilai uji yang sah, dan menunjukkan sekurang-kurangnya satu kegagalan secara eksplisit bila klaimnya salah.</p>
<h4>Poin bahasan</h4><ul><li>Klaim tentang semua bilangan real harus diuji dengan nilai real yang sah, termasuk nilai negatif, nol, atau pecahan jika tidak dikecualikan.</li><li>Untuk klaim implikasi $P(x)\Rightarrow Q(x)$, penyangkal harus memenuhi $P(x)$ dan membuat $Q(x)$ salah.</li><li>Nilai batas, akar fungsi, dan nilai yang membuat penyebut nol perlu diperiksa sesuai domain yang diberikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai mutlak memenuhi $|x|=x$ jika $x\geq0$ dan $|x|=-x$ jika $x&lt;0$. Fungsi $f:D\to\mathbb{R}$ hanya dievaluasi pada $x\in D$; karena itu, nilai di luar domain bukan contoh yang sah.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menyangkal $\forall x\in D,\ f(x)\geq g(x)$, cari $x_0\in D$ dan hitung kedua ruas sehingga diperoleh $f(x_0)&lt;g(x_0)$. Untuk implikasi, catat nilai predikat awal dan akhir secara terpisah agar syarat penyangkalan, yaitu benar lalu salah, terlihat jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “untuk setiap real $x$, $x^2&gt;x$” salah: ambil $x=\frac12$, maka $x^2=\frac14&lt;\frac12$. Latihan terukur: uji klaim “untuk setiap real $x$, $|x+1|\geq|x|$”; tuliskan satu nilai $x$ yang menyangkalnya dan hitung kedua nilai mutlak.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi perhitungan pada fungsi dan pertidaksamaan elementer; pembuktian identitas aljabar umum dan analisis fungsi tidak menjadi sasaran latihan.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah manipulasi aljabar dan nilai mutlak, sedangkan keterampilan memeriksa domain akan digunakan lagi pada contoh berlawanan untuk himpunan dan relasi (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah memilih nilai yang membuat penyebut nol, padahal nilai tersebut tidak termasuk domain fungsi yang sedang diuji.</p>
</details>
<details>
<summary><h3>C. Soal contoh berlawanan pada operasi himpunan dan relasi</h3></summary>
<p><strong>Brief:</strong> Subbab ini menggunakan himpunan berhingga agar klaim tentang gabungan, irisan, komplemen, dan sifat relasi dapat diperiksa dengan pencacahan langsung. Peserta diminta menolak klaim hanya setelah memastikan unsur atau pasangan yang dipilih benar-benar berada pada objek yang relevan; cara menyusun argumen ini berhubungan dengan pembahasan himpunan dan relasi dalam Rosen (2019).</p>
<h4>Tujuan</h4><p>Peserta dapat menyanggah empat klaim tentang operasi himpunan atau relasi dengan menuliskan objek berhingga dan verifikasi keanggotaan yang lengkap.</p>
<h4>Poin bahasan</h4><ul><li>Untuk kesetaraan dua himpunan, satu unsur yang berada di satu sisi tetapi tidak di sisi lain sudah cukup untuk menunjukkan keduanya tidak sama.</li><li>Untuk menyangkal sifat relasi, periksa definisi sifat tersebut pada unsur atau pasangan yang sesuai, bukan berdasarkan bentuk visualnya.</li><li>Semesta pembicaraan harus dinyatakan saat menggunakan komplemen; komplemen bergantung pada semesta itu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gabungan $A\cup B$ memuat unsur yang berada di $A$ atau $B$, sedangkan irisan $A\cap B$ memuat unsur yang berada di keduanya. Relasi $R$ pada $X$ simetris jika untuk setiap $a,b\in X$, $aRb$ mengakibatkan $bRa$.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menyangkal $A=B$, cari $x$ sehingga tepat satu dari $x\in A$ dan $x\in B$ benar. Untuk menyangkal simetri, cari $a,b$ dengan $aRb$ benar tetapi $bRa$ salah; untuk sifat lain, ulangi pola yang sesuai dengan definisinya.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil $A=\{1,2\}$ dan $B=\{2,3\}$; klaim $A\subseteq B$ salah karena $1\in A$ tetapi $1\notin B$. Latihan terukur: pada $X=\{1,2,3\}$, relasi $R=\{(1,2),(2,3)\}$ diklaim simetris; tentukan apakah klaim salah dan, jika salah, tunjukkan pasangan penyangkalnya.</p>
<h4>Batas Cakupan</h4><p>Contoh dibatasi pada himpunan berhingga dan relasi yang dinyatakan sebagai daftar pasangan; sifat relasi pada struktur tak berhingga tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah notasi keanggotaan dan pasangan berurutan, sedangkan pemeriksaan definisi secara terperinci menjadi dasar verifikasi pada subbab berikutnya (Rosen, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah menyatakan relasi tidak simetris tanpa menunjukkan pasangan balik yang hilang, atau tanpa memastikan pasangan awal memang termasuk relasi.</p>
</details>
<details>
<summary><h3>D. Pembahasan langkah verifikasi setiap contoh penyangkal</h3></summary>
<p><strong>Brief:</strong> Subbab ini memberikan prosedur pemeriksaan yang konsisten agar contoh berlawanan tidak hanya tampak meyakinkan, tetapi benar-benar menolak klaim yang ditulis. Urutan verifikasi memisahkan domain, hipotesis, perhitungan, dan kesimpulan; pembacaan cermat terhadap bentuk pernyataan ini merupakan bagian penting dari penalaran matematis menurut Hammack (2018).</p>
<h4>Tujuan</h4><p>Peserta dapat menulis verifikasi contoh berlawanan dalam empat tahap dan memperoleh empat dari lima butir pemeriksaan pada daftar cek.</p>
<h4>Poin bahasan</h4><ul><li>Salin klaim dalam bentuk yang jelas dan tentukan domain serta syarat awalnya.</li><li>Nyatakan objek yang dipilih, lalu tunjukkan bahwa objek itu memenuhi domain dan hipotesis.</li><li>Hitung atau periksa predikat kesimpulan, kemudian nyatakan secara eksplisit bahwa satu kegagalan membantah klaim universal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Contoh berlawanan bagi implikasi universal $\forall x\in D,\ P(x)\Rightarrow Q(x)$ adalah objek $x_0\in D$ dengan $P(x_0)$ benar dan $Q(x_0)$ salah. Bagi klaim universal tanpa hipotesis tambahan, syarat itu menyederhana menjadi $x_0\in D$ dan kesimpulan yang gagal pada $x_0$.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan urutan: (1) identifikasi domain, (2) periksa hipotesis, (3) evaluasi kesimpulan dengan hitungan atau definisi, dan (4) tulis “maka klaim universal salah”. Jika salah satu tahap tidak dapat dipenuhi, pilih objek lain atau periksa kembali penafsiran klaim.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk klaim “setiap bilangan bulat genap adalah kelipatan $4$”, pilih $n=6$: $6=2\cdot3$ sehingga genap, tetapi tidak ada bilangan bulat $q$ dengan $6=4q$; sebab $q=1$ memberi $4$ dan $q=2$ memberi $8$, sedangkan persamaan mengharuskan $q=1{,}5$. Latihan terukur: verifikasi klaim “setiap bilangan bulat $n$ memenuhi $n^2\geq n$” dengan menguji $n=0$ dan $n=1$, lalu tentukan apakah keduanya dapat menjadi penyangkal.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini memeriksa satu calon penyangkal pada satu waktu dan tidak menggantikan pembuktian yang diperlukan ketika tidak ditemukan contoh yang gagal.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah latihan A–C, sedangkan tahap pemeriksaan yang sama menjadi dasar pemberian skor mandiri pada subbab E (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah berhenti setelah menemukan nilai yang membuat kesimpulan salah tanpa menunjukkan bahwa nilai tersebut memenuhi domain dan hipotesis.</p>
</details>
<details>
<summary><h3>E. Rubrik penilaian mandiri ketepatan contoh berlawanan</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyediakan rubrik ringkas untuk menilai mutu jawaban secara terukur, bukan sekadar menilai apakah pilihan angkanya tampak cocok. Rubrik memisahkan keabsahan domain, pemenuhan hipotesis, ketepatan verifikasi, dan kejelasan simpulan agar peserta dapat mengetahui bagian yang perlu diperbaiki; penekanan pada argumen yang lengkap selaras dengan Velleman (2019).</p>
<h4>Tujuan</h4><p>Peserta dapat memberi skor pada sedikitnya tiga jawaban sendiri dengan rubrik empat aspek dan mencatat satu perbaikan konkret untuk setiap jawaban.</p>
<h4>Poin bahasan</h4><ul><li>Nilai objek berdasarkan kesesuaiannya dengan domain dan syarat klaim, bukan berdasarkan kesederhanaan angkanya saja.</li><li>Nilai verifikasi berdasarkan perhitungan yang benar dan bukti bahwa kesimpulan benar-benar gagal.</li><li>Nilai komunikasi berdasarkan adanya simpulan yang secara eksplisit menghubungkan contoh dengan penolakan klaim universal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gunakan skor empat aspek: domain (0–2), hipotesis (0–2), verifikasi (0–3), dan simpulan (0–1), sehingga skor maksimum ialah $2+2+3+1=8$. Skor 0 berarti aspek tidak tampak atau keliru, sedangkan skor maksimum berarti aspek dipenuhi lengkap dan tepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan keempat skor untuk memperoleh nilai dari 8, lalu ubah menjadi persentase dengan rumus $\frac{\text{skor}}{8}\times100\%$. Berikan 1 poin domain bila domain dinyatakan tetapi tidak diverifikasi dan 2 bila dinyatakan serta diverifikasi; gunakan prinsip serupa untuk hipotesis, sedangkan verifikasi mendapat 1–3 poin menurut kelengkapan hitungan dan ketepatannya.</p>
<h4>Contoh &amp; latihan</h4><p>Jawaban untuk klaim “setiap prima ganjil” memilih $2$, menyatakan $2$ prima dan genap, serta menyimpulkan klaim salah. Jika domain mendapat 2, hipotesis 2, verifikasi 3, dan simpulan 1, jumlahnya $8/8=100\%$. Latihan terukur: nilai jawaban atas klaim “setiap bilangan bulat ganjil memiliki kuadrat ganjil” yang memilih $n=3$ dan memperoleh $3^2=9$; tuliskan skor setiap aspek serta alasan apakah contoh itu menyangkal klaim.</p>
<h4>Batas Cakupan</h4><p>Rubrik ini menilai ketepatan contoh berlawanan pada latihan bab ini dan tidak dimaksudkan sebagai rubrik umum untuk menilai seluruh jenis pembuktian.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya adalah kemampuan memeriksa domain, hipotesis, dan kesimpulan pada subbab D, sedangkan rubrik dapat digunakan kembali untuk mengevaluasi latihan pembuktian lain (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang harus dihindari ialah memberi skor penuh hanya karena hitungan aritmetis benar, padahal objek yang dipilih tidak memenuhi hipotesis atau justru mendukung klaim.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Latihan terstruktur analisis kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pemilihan partisi kasus, pembuktian tiap kasus, dan penggabungan hasil menjadi kesimpulan yang mencakup seluruh domain. Pola pembuktian dan penalaran terpartisi dibahas dalam <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Soal pembuktian berbasis paritas (genap dan ganjil)</h3></summary>
<p><strong>Brief:</strong> Siswa menyusun pembuktian dengan membagi bilangan bulat menurut paritas, kemudian memastikan setiap subbukti memakai definisi yang tepat dan bersama-sama mencakup semua kemungkinan.</p>
<h4>Tujuan</h4><p>Dalam satu pembuktian, siswa mampu membedakan kasus genap dan ganjil, membuktikan klaim pada masing-masing kasus, lalu menggabungkan hasilnya secara benar.</p>
<h4>Poin bahasan</h4><ul><li>Setiap bilangan bulat berbentuk $2k$ atau $2k+1$ untuk suatu $k\in\mathbb Z$.</li><li>Untuk jumlah, periksa empat pasangan paritas; pasangan genap-genap dan ganjil-ganjil menghasilkan jumlah genap, sedangkan pasangan berbeda menghasilkan jumlah ganjil.</li><li>Untuk kuadrat, kedua paritas perlu dibuktikan langsung dari bentuk bilangan, bukan disimpulkan hanya dari beberapa contoh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bilangan bulat $n$ disebut genap jika $n=2k$ untuk suatu $k\in\mathbb Z$, dan ganjil jika $n=2k+1$ untuk suatu $k\in\mathbb Z$. Keduanya membentuk partisi bilangan bulat: tidak ada bilangan bulat yang sekaligus genap dan ganjil, serta tidak ada yang berada di luar kedua kategori tersebut (Bloch, 2011).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan pernyataan universal tentang $n\in\mathbb Z$, tetapkan sembarang $n$, pisahkan menjadi $n=2k$ atau $n=2k+1$, substitusikan ke klaim, dan tunjukkan hasil pada setiap kasus. Untuk klaim tentang dua bilangan, pertimbangkan empat pasangan paritas atau susun ulang pasangan berdasarkan hasil yang ingin dibuktikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buktikan kuadrat bilangan ganjil ganjil. Jika $n=2k+1$, maka $n^2=(2k+1)^2=4k^2+4k+1=2(2k^2+2k)+1$, sehingga $n^2$ ganjil. Latihan: buktikan bahwa jumlah dua bilangan bulat ganjil genap, dengan menuliskan bentuk umum kedua bilangan dan satu persamaan hasil.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membatasi latihan pada paritas bilangan bulat; pembuktian induksi dan sifat keterbagian yang lebih luas berada di luar cakupan dan dapat dipelajari melalui materi pembuktian dasar.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah manipulasi aljabar bilangan bulat; hasilnya menjadi dasar latihan sisa pembagian pada Subbab C dan teknik pembuktian langsung yang dibahas Hammack (2018).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang sering terjadi ialah menyatakan sebuah bilangan ganjil berbentuk $2k-1$ tanpa menetapkan bahwa $k$ bilangan bulat, atau membuktikan hanya satu dari dua kasus yang diperlukan.</p>
</details>
<details>
<summary><h3>B. Soal pembuktian berbasis tanda bilangan (positif, nol, negatif)</h3></summary>
<p><strong>Brief:</strong> Siswa menggunakan tanda bilangan sebagai partisi kasus untuk menguji ketaksamaan dan sifat hasil operasi, dengan batas yang jelas antara positif, nol, dan negatif.</p>
<h4>Tujuan</h4><p>Siswa mampu menyusun pembuktian tiga kasus berdasarkan tanda untuk sebuah bilangan real dan menyimpulkan klaim hanya setelah seluruh kasus selesai diperiksa.</p>
<h4>Poin bahasan</h4><ul><li>Partisi tanda terdiri atas $x&gt;0$, $x=0$, dan $x&lt;0$; ketiganya saling lepas dan mencakup semua bilangan real.</li><li>Perkalian dengan bilangan positif mempertahankan urutan, sedangkan perkalian dengan bilangan negatif membalik arah ketaksamaan.</li><li>Kasus nol perlu diuji secara terpisah apabila kesimpulan melibatkan pembagian, kebalikan, atau ketaksamaan ketat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk $x\in\mathbb R$, positif berarti $x&gt;0$, negatif berarti $x&lt;0$, dan nol berarti $x=0$. Pemisahan ini membentuk partisi karena trikotomi bilangan real menyatakan tepat satu dari ketiga kemungkinan tersebut berlaku (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan $x^2\geq 0$, periksa $x&gt;0$, $x=0$, dan $x&lt;0$. Pada kasus positif, hasil kali $x\cdot x$ positif; pada kasus nol hasilnya nol; pada kasus negatif, hasil kali dua bilangan negatif positif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk $x=-3$, berlaku $x^2=(-3)(-3)=9&gt;0$, sesuai kasus negatif. Latihan: buktikan untuk setiap $x\in\mathbb R$ bahwa $x^2+1&gt;0$ dengan membahas tiga kasus tanda; tuliskan satu kesimpulan eksplisit untuk setiap kasus.</p>
<h4>Batas Cakupan</h4><p>Subbab ini membahas tanda dan ketaksamaan elementer pada bilangan real, bukan pembuktian sifat urutan pada struktur aljabar umum.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah sifat dasar urutan dan perkalian bilangan real; latihan ini menyiapkan pembahasan kesimpulan terpadu pada Subbab D dan sejalan dengan penataan argumen Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik yang harus dihindari ialah mengalikan ketaksamaan dengan bilangan negatif tanpa membalik arah tanda, atau mengabaikan kasus $x=0$ ketika pembagian digunakan.</p>
</details>
<details>
<summary><h3>C. Soal pembuktian berbasis sisa pembagian modulo 3 dan 4</h3></summary>
<p><strong>Brief:</strong> Siswa mempartisi bilangan bulat berdasarkan sisa pembagian, lalu memakai representasi tersebut untuk membuktikan klaim keterbagian atau menolak klaim universal dengan contoh tandingan.</p>
<h4>Tujuan</h4><p>Siswa mampu menyatakan semua kelas sisa modulo 3 atau 4, menguji kelengkapan dan ketaktertindihan kelas tersebut, serta menggunakannya dalam pembuktian singkat.</p>
<h4>Poin bahasan</h4><ul><li>Menurut algoritma pembagian, setiap $n\in\mathbb Z$ dapat ditulis $n=qm+r$ dengan $0\leq r&lt;m$.</li><li>Modulo 3 menghasilkan sisa $0,1,2$; modulo 4 menghasilkan sisa $0,1,2,3$.</li><li>Representasi dengan sisa memudahkan analisis kuadrat dan keterbagian; untuk bilangan negatif, hasil bagi dapat negatif, sedangkan sisa tetap memenuhi batas yang ditentukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Notasi $a\equiv b\pmod m$ berarti $m$ membagi $a-b$. Untuk modulus positif $m$, setiap bilangan bulat memiliki tepat satu sisa $r$ dalam himpunan $\{0,1,\ldots,m-1\}$ (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan klaim modulo $m$, tulis $n=mq+r$ untuk setiap sisa yang mungkin, substitusikan ke ekspresi, kemudian tunjukkan keterbagian atau nilai sisanya. Periksa seluruh sisa; tidak perlu menguji banyak nilai $n$ secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: kuadrat bilangan bulat modulo 3 hanya bersisa 0 atau 1. Jika $n=3q$, maka $n^2=9q^2\equiv0\pmod3$; jika $n=3q+1$, kuadratnya bersisa 1; jika $n=3q+2$, maka $n^2=9q^2+12q+4\equiv1\pmod3$. Latihan: buktikan bahwa kuadrat bilangan bulat modulo 4 hanya bersisa 0 atau 1 dengan memeriksa empat kelas sisa.</p>
<h4>Batas Cakupan</h4><p>Subbab ini menggunakan algoritma pembagian untuk modulus 3 dan 4; kongruensi dengan modulus umum dan sistem kongruensi simultan tidak dibahas di sini.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pembagian bersisa dan manipulasi aljabar; hasilnya digunakan dalam pembahasan lengkap pada Subbab D dan merujuk pada konsep diskret Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu diaudit ialah memakai sisa $m$ sebagai wakil kelas modulo $m$, padahal wakil sisa baku harus memenuhi $0\leq r&lt;m$.</p>
</details>
<details>
<summary><h3>D. Pembahasan lengkap alur subbukti dan kesimpulan terpadu</h3></summary>
<p><strong>Brief:</strong> Subbab ini memperlihatkan bagaimana subbukti yang benar secara lokal dirangkai menjadi pembuktian lengkap, termasuk penyebutan domain, cakupan kasus, dan simpulan akhir.</p>
<h4>Tujuan</h4><p>Siswa mampu menyusun satu pembuktian kasus lengkap yang memuat klaim, partisi, subbukti untuk setiap bagian, dan kesimpulan universal yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Mulai dengan menetapkan variabel sembarang dari domain klaim dan menyatakan alasan partisi mencakup seluruh domain.</li><li>Dalam setiap kasus, tulis asumsi kasus, langkah inferensi yang relevan, dan kalimat yang secara eksplisit menyatakan hasil kasus itu.</li><li>Gabungkan hasil dengan bentuk logis yang tepat: jika semua kasus menghasilkan $P$, simpulkan $P$; jika klaim berbentuk disjungsi, tunjukkan setidaknya satu cabang yang berlaku.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk partisi domain $D$ menjadi $C_1,\ldots,C_k$, pembuktian kasus menunjukkan bahwa setiap $x\in D$ berada pada suatu $C_i$ dan bahwa klaim $P(x)$ berlaku pada setiap kasus tersebut. Dengan demikian, ketercakupan domain dan kebenaran tiap subbukti sama-sama diperlukan (Hammack, 2018).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan urutan: nyatakan $x\in D$ sembarang; tetapkan $C_1\lor\cdots\lor C_k$; buktikan $C_i\Rightarrow P(x)$ untuk setiap $i$; simpulkan $P(x)$; lalu tegaskan bahwa karena $x$ sembarang, klaim berlaku untuk semua $x\in D$.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: buktikan $n^2\equiv0$ atau $1\pmod3$ untuk setiap $n\in\mathbb Z$. Kasus $n=3q$, $3q+1$, dan $3q+2$ menghasilkan berturut-turut sisa $0$, $1$, dan $1$; algoritma pembagian menjamin ketiga kasus itu lengkap, sehingga simpulan berlaku untuk semua $n$. Latihan: tulis ulang bukti tersebut dalam paragraf terstruktur yang memuat alasan kelengkapan partisi dan satu simpulan akhir.</p>
<h4>Batas Cakupan</h4><p>Fokus subbab ini ialah struktur pembuktian kasus; pembuktian kontradiksi, induksi, dan konstruksi objek dipelajari pada bab atau buku lain.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi partisi dan representasi sisa dari Subbab A–C; selanjutnya struktur ini dipakai untuk merancang partisi minimal pada Subbab E menurut Bloch (2011).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifik ialah menuliskan hasil tiap kasus tanpa menyatakan bahwa kasus-kasus tersebut mencakup semua anggota domain, sehingga simpulan universal belum terjustifikasi.</p>
</details>
<details>
<summary><h3>E. Latihan merancang partisi kasus paling minimal tanpa celah</h3></summary>
<p><strong>Brief:</strong> Siswa memilih partisi yang cukup untuk membuktikan klaim, tetapi tidak memecah domain lebih jauh daripada yang diperlukan oleh bentuk pembuktian.</p>
<h4>Tujuan</h4><p>Siswa mampu mengusulkan partisi yang lengkap dan saling lepas dengan jumlah kasus minimum yang dibutuhkan untuk menyelesaikan satu klaim tertentu.</p>
<h4>Poin bahasan</h4><ul><li>Jumlah kasus ditentukan oleh perbedaan langkah pembuktian yang diperlukan, bukan oleh banyaknya contoh yang tersedia.</li><li>Partisi minimal tetap harus menutup domain dan kasusnya tidak boleh tumpang tindih jika disyaratkan sebagai partisi.</li><li>Kasus dapat digabung apabila argumen yang sama berlaku tanpa syarat tambahan; kasus perlu dipisah bila langkah atau hasilnya berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi $D$ adalah keluarga himpunan tak kosong yang saling lepas dan gabungannya sama dengan $D$. Disebut minimal untuk tujuan tertentu apabila tidak ada penggabungan dua kasus yang mempertahankan argumen pembuktian yang sah dan lengkap (Velleman, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan domain dan simpulan; identifikasi kondisi yang mengubah metode pembuktian; bentuk kelas berdasarkan kondisi itu; uji kelengkapan dan ketaktertindihan; lalu coba gabungkan kasus yang memakai argumen identik. Minimalitas bergantung pada tujuan pembuktian, bukan klaim bahwa hanya satu partisi mungkin.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: untuk membuktikan $n^2\geq0$ bagi $n\in\mathbb Z$, dua kasus $n\geq0$ dan $n&lt;0$ cukup dan saling lepas; pada kasus pertama kuadrat hasil kali dua faktor tak negatif, sedangkan pada kasus kedua kedua faktor negatif. Latihan: rancang partisi minimum berdasarkan paritas untuk membuktikan bahwa $n(n+1)(n+2)$ kelipatan 6; tulis kelas yang dipilih dan satu baris aljabar untuk tiap kelas.</p>
<h4>Batas Cakupan</h4><p>“Minimal” di sini mengacu pada banyaknya kasus yang mendukung argumen langsung tertentu, bukan optimasi formal atas semua strategi pembuktian yang mungkin.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah pembuktian paritas dan tanda pada Subbab A–B; rancangan yang dihasilkan menjadi bahan audit silang pada Subbab F, sejalan dengan penekanan Velleman (2019) pada struktur argumen.</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari ialah menyebut partisi minimal hanya karena memiliki sedikit kasus, padahal ada nilai domain yang tidak tercakup atau dua kasus saling tumpang tindih.</p>
</details>
<details>
<summary><h3>F. Audit silang kesalahan kelengkapan dan tumpang tindih kasus</h3></summary>
<p><strong>Brief:</strong> Siswa meninjau pembuktian kasus secara sistematis untuk menemukan domain yang terlewat, asumsi yang tidak konsisten, atau kasus yang bertumpang tindih dan mengganggu simpulan.</p>
<h4>Tujuan</h4><p>Siswa mampu mengaudit satu pembuktian kasus dengan daftar periksa dan mengidentifikasi minimal satu masalah kelengkapan atau tumpang tindih jika masalah tersebut memang ada.</p>
<h4>Poin bahasan</h4><ul><li>Periksa apakah semua kasus disebutkan dan apakah gabungannya sama dengan domain klaim.</li><li>Periksa pasangan kasus untuk memastikan syaratnya saling lepas bila argumen memerlukan partisi.</li><li>Periksa apakah setiap subbukti berangkat dari asumsi kasus yang dinyatakan, menjaga domain variabel, dan mencapai simpulan yang diperlukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partisi gagal lengkap jika $\bigcup_i C_i\ne D$ dan gagal saling lepas jika ada $i\ne j$ dengan $C_i\cap C_j\ne\varnothing$. Tumpang tindih kadang tidak merusak pembuktian disjungtif, tetapi harus dinyatakan dan tidak boleh disamakan dengan partisi (Rosen, 2019).</p>
<h4>Rumus &amp; prosedur</h4><p>Audit dengan tiga pertanyaan: “Apakah gabungan kasus sama dengan domain?”, “Apakah irisan setiap pasangan kosong?”, dan “Apakah setiap kasus membuktikan bagian simpulan yang diperlukan?”. Jika ada celah, tambahkan kasus; jika ada tumpang tindih, perjelas batas atau jelaskan mengapa pengulangan tetap sah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh audit: klaim tentang $n\in\mathbb Z$ dibagi menjadi $n&lt;0$ dan $n&gt;0$. Pembagian ini melewatkan $n=0$ karena $0$ tidak memenuhi kedua syarat; perbaikannya ialah memakai $n&lt;0$, $n=0$, dan $n&gt;0$. Latihan: audit partisi “$n$ genap” dan “$n$ positif” untuk domain $\mathbb Z$; berikan satu bilangan pada irisan dan satu bilangan yang tidak tercakup, lalu usulkan perbaikan sesuai klaim yang hendak dibuktikan.</p>
<h4>Batas Cakupan</h4><p>Audit ini membatasi perhatian pada kelengkapan, ketaktertindihan, dan alur subbukti, bukan pemeriksaan formal seluruh aturan inferensi.</p>
<h4>Keterkaitan</h4><p>Prasyaratnya ialah definisi partisi serta latihan Subbab D–E; keterampilan ini melengkapi pemeriksaan bukti diskret yang ditekankan Rosen (2019).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan spesifik ialah menganggap dua kondisi yang masing-masing masuk akal otomatis mencakup domain, tanpa menguji anggota batas seperti nol atau sisa terbesar.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Soal cerita pembuktian konstruktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengubah narasi menjadi klaim keberadaan, membangun objek yang memenuhi syarat, lalu memeriksanya atau menyangkal klaim yang keliru. Fokusnya ialah pembuktian elementer dengan bilangan, himpunan, dan jadwal; teknik lanjut seperti optimisasi dan pemrograman algoritmik berada di luar cakupan. Landasan umum pembuktian dapat dibaca pada <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Membaca klaim keberadaan objek dari soal narasi kontekstual</h3></summary>
<p><strong>Brief:</strong> Soal cerita sering menyatakan secara tersirat bahwa suatu objek dapat dibuat, misalnya pembagian paket, pemilihan bilangan, atau penyusunan jadwal. Sebelum membuktikan klaim itu, pembaca perlu memisahkan objek yang dicari dari syarat yang harus dipenuhinya. Kalimat “ada suatu” menyatakan keberadaan, sedangkan kata seperti “setiap” atau “selalu” dapat mengubah cakupan klaim dan beban pembuktiannya. Langkah ini sejalan dengan perhatian Velleman (2019) pada bentuk logis pernyataan sebelum memilih strategi bukti.</p>
<h4>Tujuan</h4><p>Peserta didik dapat menerjemahkan sedikitnya satu soal narasi menjadi pernyataan keberadaan dengan objek dan seluruh syaratnya dinyatakan secara eksplisit.</p>
<h4>Poin bahasan</h4><ul><li>Tandai kuantor tersurat maupun tersirat: “ada”, “setiap”, “tepat satu”, dan “setidaknya”.</li><li>Nyatakan domain objek, seperti bilangan bulat positif, anggota suatu kelompok, atau slot waktu.</li><li>Ubah batasan narasi menjadi kondisi yang dapat diperiksa, termasuk batas bawah, batas atas, dan hubungan antarkuantitas.</li><li>Bedakan klaim bahwa suatu objek ada dari klaim bahwa objek itu unik atau dapat ditemukan dengan prosedur tertentu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pernyataan keberadaan berbentuk $\exists x\in D\,P(x)$ berarti ada objek $x$ dalam domain $D$ yang memenuhi syarat $P$. Jika narasi memuat beberapa syarat, gunakan konjungsi, misalnya $\exists n\in\mathbb{Z}_{>0}\,(n\geq 8\land n\equiv 2\pmod 3)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis berurutan: domain objek, variabel yang mewakili objek, lalu setiap syarat sebagai predikat. Contoh, “ada bilangan bulat positif lebih dari 10 yang bersisa 1 ketika dibagi 4” menjadi $\exists n\in\mathbb{Z}_{>0}\,(n>10\land n\equiv1\pmod4)$; pernyataan ini meminta satu saksi, bukan pembuktian untuk semua bilangan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 12 buku yang hendak dibagi rata kepada 3 siswa, klaim keberadaannya dapat ditulis sebagai $\exists a,b,c\in\mathbb{Z}_{\geq0}\,(a=b=c\land a+b+c=12)$. Nilai $a=b=c=4$ memenuhi syarat. Latihan: tulis dengan kuantor klaim bahwa ada bilangan bulat positif kurang dari 30 yang habis dibagi 6, lalu sebutkan domain dan syaratnya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membatasi diri pada penerjemahan bahasa dan tidak membahas pembuktian keunikan; untuk bentuk logika yang lebih luas, rujuk pembahasan logika matematika pada Velleman (2019).</p>
<h4>Keterkaitan</h4><p>Pemahaman tentang implikasi dan kuantor menjadi prasyarat, sedangkan hasil penerjemahan ini dipakai untuk merancang saksi pada subbab B (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah mengabaikan domain atau mengubah “ada setidaknya satu” menjadi “semua objek” tanpa dasar dari narasi.</p>
</details>
<details>
<summary><h3>B. Merancang objek konstruktif atau jadwal yang memenuhi seluruh syarat</h3></summary>
<p><strong>Brief:</strong> Setelah klaim keberadaan diformalkan, bukti konstruktif perlu memberikan objek tertentu dan alasan mengapa objek itu memenuhi syarat. Saksi dapat berupa bilangan yang dipilih dengan rumus, pembagian anggota ke kelompok, atau jadwal yang disusun menurut aturan. Strategi yang baik memanfaatkan batasan soal sejak awal, bukan mengandalkan tebakan tanpa pemeriksaan. Cara menyusun bukti dengan objek yang dinyatakan secara jelas selaras dengan pembahasan bukti langsung oleh Hammack (2018) dan Bloch (2011).</p>
<h4>Tujuan</h4><p>Peserta didik dapat menyajikan satu saksi eksplisit atau aturan konstruksi yang menghasilkan objek yang memenuhi seluruh syarat pada soal.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan rumus sederhana untuk memilih objek, misalnya memilih bilangan dalam kelas sisa tertentu.</li><li>Susun jadwal dengan memeriksa konflik waktu dan kapasitas tiap slot.</li><li>Manfaatkan batasan sebagai panduan: penuhi syarat paling ketat terlebih dahulu, lalu lengkapi syarat lainnya.</li><li>Nyatakan aturan konstruksi dengan cukup rinci agar orang lain dapat menghasilkan objek yang sama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Saksi untuk $\exists x\in D\,P(x)$ adalah nilai $c\in D$ yang memenuhi $P(c)$. Untuk jadwal, dapat digunakan fungsi $f$ yang memetakan setiap kegiatan ke slot waktu; larangan benturan lalu ditulis sebagai syarat pada nilai-nilai $f$.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih saksi dari bentuk yang secara otomatis memenuhi sebagian syarat, lalu hitung atau atur komponennya agar memenuhi syarat tersisa. Misalnya, untuk mendapatkan bilangan yang bersisa 2 saat dibagi 5, gunakan bentuk $n=5k+2$ dan pilih bilangan bulat $k$ yang juga memenuhi batas ukuran soal.</p>
<h4>Contoh &amp; latihan</h4><p>Carilah bilangan bulat positif antara 20 dan 30 yang bersisa 2 ketika dibagi 5. Dari $n=5k+2$, pilih $k=5$, sehingga $n=27$; bilangan itu berada di antara 20 dan 30 dan $27=5(5)+2$. Latihan: susun jadwal untuk tiga kegiatan berdurasi satu jam pada pukul 09.00, 10.00, dan 11.00 tanpa benturan; tulis pemetaan setiap kegiatan ke slotnya.</p>
<h4>Batas Cakupan</h4><p>Contoh jadwal di sini berukuran kecil dan tidak membahas pencarian jadwal optimal atau persoalan kompleksitas komputasi; teknik bukti elementer dirujuk pada Bloch (2011).</p>
<h4>Keterkaitan</h4><p>Subbab A menyediakan domain dan predikat yang harus dipenuhi, sedangkan subbab C memeriksa saksi yang telah dibangun (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan spesifiknya ialah memberikan objek yang tampak masuk akal tetapi tidak mencantumkan aturan atau nilai yang memungkinkan syarat soal diperiksa.</p>
</details>
<details>
<summary><h3>C. Verifikasi satu per satu batasan soal terhadap objek hasil konstruksi</h3></summary>
<p><strong>Brief:</strong> Menemukan kandidat belum menyelesaikan pembuktian: setiap batasan dalam narasi harus diuji terhadap objek yang diberikan. Verifikasi yang tertata mencegah syarat kecil—misalnya rentang waktu, jumlah anggota, atau sifat bilangan bulat—terlewat. Untuk soal dengan beberapa syarat, pemeriksaan dapat disajikan sebagai daftar yang mengikuti urutan narasi. Pendekatan ini membuat bukti langsung transparan dan mudah ditinjau ulang, sebagaimana ditekankan dalam pengembangan argumen matematis oleh Bloch (2011) dan Hammack (2018).</p>
<h4>Tujuan</h4><p>Peserta didik dapat mencocokkan setiap syarat eksplisit dalam soal dengan perhitungan atau alasan yang menunjukkan bahwa objek konstruksi memenuhinya.</p>
<h4>Poin bahasan</h4><ul><li>Daftarkan seluruh batasan sebelum mulai memeriksa, lalu beri satu justifikasi untuk masing-masing batasan.</li><li>Bedakan verifikasi persamaan, ketaksamaan, keterbagian, dan larangan konflik.</li><li>Pastikan objek termasuk dalam domain yang diminta, bukan hanya memenuhi persamaan utama.</li><li>Gunakan substitusi nilai dan hitung ulang untuk memeriksa aritmetika secara terbuka.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jika syarat dinyatakan sebagai $P_1(x)\land P_2(x)\land\cdots\land P_m(x)$, saksi $c$ sah hanya jika setiap pernyataan $P_i(c)$ benar untuk $1\leq i\leq m$. Satu syarat yang gagal cukup untuk menggugurkan kandidat tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat daftar pasangan “syarat—pemeriksaan”: substitusikan objek pada setiap persamaan atau batas, kemudian simpulkan bahwa semua syarat berlaku. Untuk jadwal, periksa setiap kegiatan terjadwal, durasinya, slot yang tersedia, dan seluruh pasangan kegiatan yang dilarang bersamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga bilangan bulat positif berjumlah 18 dan berurutan dapat dipilih sebagai 5, 6, dan 7. Pemeriksaan: semuanya positif dan bulat; $5+6+7=18$; serta $6=5+1$ dan $7=6+1$, jadi ketiganya berurutan. Latihan: periksa apakah 4, 6, dan 8 memenuhi syarat “tiga bilangan genap berbeda berjumlah 18”; tulis pemeriksaan untuk setiap syarat.</p>
<h4>Batas Cakupan</h4><p>Bagian ini memeriksa objek tertentu, bukan membuktikan bahwa semua kandidat memiliki sifat yang sama; untuk bukti universal, rujuk teknik pembuktian pada Hammack (2018).</p>
<h4>Keterkaitan</h4><p>Konstruksi eksplisit dari subbab B menjadi masukan verifikasi, sedangkan hasil pemeriksaan dirangkum menjadi bukti akhir pada subbab D (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Kekeliruan yang perlu dihindari ialah memeriksa syarat utama saja dan menyimpulkan berhasil meskipun batas domain atau salah satu batasan tambahan belum diuji.</p>
</details>
<details>
<summary><h3>D. Menyusun penjelasan akhir yang ringkas dan dapat diperiksa ulang</h3></summary>
<p><strong>Brief:</strong> Bukti konstruktif yang baik menyampaikan klaim, saksi, dan verifikasi dalam urutan yang mudah diikuti. Ringkas bukan berarti menghilangkan alasan: setiap langkah penting perlu cukup jelas sehingga pembaca dapat mengulang pemeriksaan tanpa menebak maksud penulis. Dalam soal narasi, jawaban akhir juga perlu menghubungkan kembali simbol matematika dengan konteksnya. Prinsip penyajian argumen yang runtut ini berkaitan dengan pembahasan pembuktian matematis oleh Velleman (2019) dan Rosen (2019).</p>
<h4>Tujuan</h4><p>Peserta didik dapat menulis bukti keberadaan dalam tiga bagian—klaim, konstruksi saksi, dan verifikasi—dengan semua syarat terhubung pada kesimpulan.</p>
<h4>Poin bahasan</h4><ul><li>Mulai dengan menyebutkan objek yang akan dibangun serta domainnya.</li><li>Tampilkan nilai atau aturan konstruksi secara eksplisit dan berikan alasan pemilihannya.</li><li>Verifikasi syarat dalam urutan yang sama dengan soal agar pembaca dapat mencocokkannya langsung.</li><li>Akhiri dengan kalimat yang menyatakan bahwa saksi tersebut membuktikan klaim dalam konteks narasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti konstruktif klaim $\exists x\in D\,P(x)$ dapat disusun sebagai “ambil $c\in D$; tunjukkan $P(c)$; maka klaim keberadaan terbukti.” Frasa “maka” hanya sah setelah seluruh komponen predikat $P(c)$ telah dijustifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan kerangka: “Pilih $c=\ldots$. Nilai ini berada dalam $D$ karena $\ldots$. Selanjutnya, $P_1(c)$ berlaku karena $\ldots$ dan $P_2(c)$ berlaku karena $\ldots$. Jadi, $c$ memenuhi seluruh syarat.” Hapus pengulangan, tetapi pertahankan setiap perhitungan yang diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim: ada bilangan genap positif antara 10 dan 15. Ambil $n=12$. Bilangan ini positif, genap karena $12=2\cdot6$, dan memenuhi $10&lt;12&lt;15$; jadi 12 merupakan saksi. Latihan: tulis bukti ringkas bahwa ada bilangan bulat positif kurang dari 20 yang merupakan kelipatan 7; tampilkan saksi dan pemeriksaan domain serta keterbagian.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas bentuk akhir bukti keberadaan sederhana dan tidak membahas penyuntingan naskah ilmiah lengkap atau pembuktian teorema abstrak; lihat Rosen (2019) untuk konteks matematika diskret yang lebih luas.</p>
<h4>Keterkaitan</h4><p>Subbab A hingga C menyiapkan klaim, saksi, dan pemeriksaannya; keterampilan menyusun bukti ini dapat diterapkan pada latihan pembuktian langsung dalam Velleman (2019).</p>
<h4>Kesalahan umum</h4><p>Penutup yang hanya berbunyi “terbukti” tanpa menghubungkan saksi dengan semua syarat membuat pembaca tidak dapat memeriksa alasan kesimpulannya.</p>
</details>
<details>
<summary><h3>E. Mengidentifikasi klaim narasi yang justru salah melalui contoh penyangkal</h3></summary>
<p><strong>Brief:</strong> Tidak semua narasi menyatakan sesuatu yang benar. Jika klaim menyatakan bahwa setiap objek memiliki sifat tertentu, satu objek yang melanggar sifat itu cukup untuk menyangkalnya; jika klaim menyatakan keberadaan, menunjukkan satu kandidat gagal saja belum membuktikan bahwa tidak ada kandidat lain. Karena itu, bentuk kuantor perlu dikenali sebelum memilih contoh penyangkal. Pembedaan strategi ini merupakan bagian penting dari logika pembuktian yang dibahas oleh Hammack (2018), Velleman (2019), dan Rosen (2019).</p>
<h4>Tujuan</h4><p>Peserta didik dapat membedakan klaim universal dari klaim keberadaan dan memberikan contoh penyangkal yang sah untuk klaim universal yang salah.</p>
<h4>Poin bahasan</h4><ul><li>Untuk menyangkal $\forall x\in D\,P(x)$, cari satu $c\in D$ sehingga $P(c)$ salah.</li><li>Periksa bahwa contoh penyangkal benar-benar termasuk domain yang dinyatakan.</li><li>Jangan menyamakan gagalnya satu kandidat dengan penyangkalan terhadap $\exists x\,P(x)$.</li><li>Untuk membantah klaim keberadaan, diperlukan alasan bahwa setiap kandidat dalam domain gagal, bukan satu kegagalan terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Negasi klaim universal memenuhi $\neg(\forall x\in D\,P(x))\equiv\exists x\in D\,\neg P(x)$. Sebaliknya, negasi klaim keberadaan adalah $\neg(\exists x\in D\,P(x))\equiv\forall x\in D\,\neg P(x)$.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi dahulu kuantor dan domain, lalu uji kandidat yang diduga melanggar predikat. Untuk klaim universal, tunjukkan nilai kandidat dan hitung bagian yang gagal; untuk klaim keberadaan, susun argumen yang mencakup seluruh domain atau gunakan batasan yang membuat semua kandidat mustahil.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “setiap bilangan prima adalah ganjil” salah: 2 adalah bilangan prima dan genap, sehingga 2 menjadi contoh penyangkal yang memenuhi domain tetapi tidak memenuhi predikat “ganjil”. Latihan: nilai klaim “setiap bilangan bulat positif yang habis dibagi 4 juga habis dibagi 2”; jika benar, berikan alasan umum, dan jika salah, berikan contoh penyangkal yang dihitung.</p>
<h4>Batas Cakupan</h4><p>Bagian ini berfokus pada penyangkalan klaim sederhana dan tidak mengembangkan teknik pembuktian ketidakmungkinan yang lebih lanjut; pembahasan logika kuantor dapat diperluas melalui Rosen (2019).</p>
<h4>Keterkaitan</h4><p>Pemahaman bentuk klaim pada subbab A diperlukan untuk memilih metode yang tepat, sementara kebiasaan menguji batasan dari subbab C membantu menemukan calon penyangkal (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Kesalahan yang spesifik ialah memakai satu contoh gagal untuk menyimpulkan klaim keberadaan salah, padahal masih mungkin ada saksi lain dalam domain.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus klaim tentang nilai kelas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menguji klaim tentang nilai mahasiswa dengan aturan penilaian yang dinyatakan secara eksplisit, bukan dengan asumsi yang tidak tercantum. Contoh numerik bersifat ilustratif; laporan nyata harus memakai data yang sah, terlindungi, dan sesuai kebijakan institusi. Rujukan umum tentang penalaran dan pembuktian: <a href="https://richardhammack.github.io/BookOfProof/Main.pdf">Hammack (2018)</a>.</p>
<details>
<summary><h3>A. Membaca kumpulan klaim statistik dan aturan batas nilai mahasiswa</h3></summary>
<p><strong>Brief:</strong> Klaim statistik hanya dapat dinilai setelah objek, populasi, ukuran, dan aturan yang digunakan diperjelas. Pernyataan “sebagian besar mahasiswa lulus”, misalnya, berbeda dari “nilai rata-rata kelas melampaui ambang lulus”. Yang pertama membandingkan jumlah mahasiswa lulus dengan jumlah seluruh mahasiswa; yang kedua membandingkan nilai rata-rata dengan suatu batas. Aturan penilaian juga perlu dibaca secara tepat: apakah lulus berarti nilai minimal 60, lebih dari 60, atau nilai akhir yang sudah dibulatkan minimal 60? Perbedaan kata “minimal” dan “lebih dari” mengubah status mahasiswa yang memperoleh tepat 60. Praktik merumuskan pernyataan dan kuantor secara cermat sejalan dengan pembahasan logika dasar oleh Velleman (2019).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat mengidentifikasi populasi, ukuran statistik, dan aturan kelulusan dalam sedikitnya tiga klaim nilai tertulis.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan nilai individu, rata-rata, median, dan proporsi mahasiswa yang lulus.</li><li>Tentukan himpunan mahasiswa yang menjadi penyebut suatu persentase.</li><li>Ubah aturan batas menjadi kondisi yang dapat diperiksa, termasuk ketentuan pembulatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk kelas berisi \(n\) mahasiswa dengan nilai \(x_1,\ldots,x_n\), rata-rata aritmetika adalah \(\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i\). Jika ambang lulus \(t\) berlaku inklusif, mahasiswa ke-\(i\) lulus tepat ketika \(x_i\ge t\).</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan dahulu unit analisis dan aturan lulus, lalu hitung jumlah yang memenuhi aturan. Proporsi lulus ialah \(L/n\), dengan \(L=\#\{i:x_i\ge t\}\); jangan mengganti ukuran ini dengan \(\bar{x}\).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk nilai 58, 60, 72, 90 dan ambang \(t=60\), terdapat tiga mahasiswa lulus; proporsinya \(3/4=75\%\), sedangkan rata-ratanya \(280/4=70\). Latihan: dari nilai 49, 60, 60, 81, tentukan jumlah dan persentase yang lulus jika aturan menyebut “minimal 60”; tuliskan perhitungannya.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak membahas inferensi statistik dari sampel; untuk generalisasi populasi, gunakan sumber statistik yang sesuai.</p>
<h4>Keterkaitan</h4><p>Pemahaman himpunan dan kuantor menjadi prasyarat untuk memilih strategi pengujian klaim pada subbab B (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan bahwa mayoritas mahasiswa lulus hanya karena nilai rata-rata kelas berada di atas ambang kelulusan.</p>
</details>
<details>
<summary><h3>B. Memilih strategi yang tepat: contoh berlawanan, kasus, atau konstruksi</h3></summary>
<p><strong>Brief:</strong> Bentuk klaim menentukan strategi yang layak. Klaim universal, seperti “setiap mahasiswa dengan nilai minimal 60 lulus”, dapat disangkal oleh satu mahasiswa yang memenuhi prasyarat tetapi tidak memenuhi kesimpulan. Klaim yang memuat beberapa kondisi dapat diperiksa dengan membagi kemungkinan menjadi kasus-kasus yang saling meliputi. Klaim eksistensial, seperti “ada susunan nilai yang menghasilkan rata-rata 70”, memerlukan konstruksi berupa data yang memenuhi seluruh syarat. Strategi tersebut bukan pilihan gaya: masing-masing memiliki beban pembuktian berbeda. Hammack (2018) dan Bloch (2011) membahas peran contoh berlawanan, pemisahan kasus, serta pembuktian konstruktif dalam penalaran matematis.</p>
<h4>Tujuan</h4><p>Mahasiswa dapat memilih strategi yang sesuai untuk tiga klaim tentang nilai dan menjelaskan alasan pemilihannya.</p>
<h4>Poin bahasan</h4><ul><li>Uji klaim “semua” dengan mencari satu data yang memenuhi prasyarat tetapi melanggar kesimpulan.</li><li>Gunakan pembagian kasus bila kondisi aturan atau rentang nilai menghasilkan konsekuensi berbeda.</li><li>Buktikan klaim “ada” dengan memberikan data konkret dan memeriksa setiap syarat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Contoh berlawanan bagi implikasi \(P\Rightarrow Q\) ialah objek yang membuat \(P\) benar dan \(Q\) salah. Konstruksi untuk klaim eksistensial \(\exists x\,P(x)\) ialah pemberian suatu \(x\) yang dapat diverifikasi memenuhi \(P\).</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis klaim dalam bentuk logis, tandai kuantornya, lalu pilih strategi: cari \(\neg Q\) saat \(P\) benar untuk menyangkal implikasi; uraikan domain menjadi kasus lengkap; atau berikan saksi konkret untuk klaim eksistensial.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “semua nilai di atas rata-rata kelas pasti lulus” salah bila ambang lulus 60 dan data kelas 20, 50, 50 (rata-rata $40$, nilai $50 > 40$ namun $50 < 60$ sehingga tidak lulus)\approx46{,}67\), sehingga nilai 40 berada di bawah rata-rata dan bukan contoh berlawanan; nilai 80 lulus. Untuk klaim “ada dua nilai berbeda dengan rata-rata 70”, pasangan 60 dan 80 menjadi konstruksi karena \((60+80)/2=70\). Latihan: sangkal klaim “setiap nilai yang tidak lulus berada di bawah 50” pada aturan lulus minimal 60 dengan satu nilai yang sah.</p>
<h4>Batas Cakupan</h4><p>Strategi di sini ditujukan untuk klaim aritmetis sederhana, bukan untuk membangun model probabilistik atau menguji signifikansi.</p>
<h4>Keterkaitan</h4><p>Perumusan aturan dan kuantor pada subbab A menjadi prasyarat, sedangkan pelaksanaan strategi dibahas melalui data pada subbab C (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menganggap satu contoh yang mendukung klaim universal sebagai bukti bahwa klaim itu berlaku untuk semua data.</p>
</details>
<details>
<summary><h3>C. Menulis bukti formal atau penyangkalan dengan data nilai nyata</h3></summary>
<p><strong>Brief:</strong> Penulisan formal menghubungkan aturan, data, dan kesimpulan melalui alasan yang dapat diperiksa. Untuk menyangkal klaim universal, nyatakan klaim yang diuji, sebutkan data yang memenuhi prasyarat, lalu tunjukkan pelanggaran kesimpulannya. Untuk membuktikan klaim umum, jangan hanya menampilkan beberapa baris data: jelaskan mengapa argumen mencakup semua nilai dalam domain. Data yang disebut “nyata” dalam laporan harus berasal dari sumber yang berwenang dan digunakan sesuai izin; pada bahan ajar, data sintetis harus diberi label sebagai contoh. Pembuktian melalui implikasi dan penggunaan contoh berlawanan dibahas oleh Velleman (2019) serta Bloch (2011).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menulis satu penyangkalan universal atau satu bukti langsung tentang aturan nilai dengan premis dan kesimpulan yang jelas.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan domain nilai dan aturan pembulatan sebelum menarik kesimpulan.</li><li>Bedakan bukti berdasarkan definisi dari laporan hasil penghitungan data.</li><li>Jaga keterlacakan: setiap angka, operasi, dan simpulan harus dapat diperiksa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Misalkan domain nilai \(D=\{0,1,\ldots,100\}\) dan aturan lulus \(x\ge60\). Penyangkalan terhadap \(\forall x\in D\,(P(x)\Rightarrow Q(x))\) memerlukan satu \(x\in D\) dengan \(P(x)\land\neg Q(x)\).</p>
<h4>Rumus &amp; prosedur</h4><p>Susun bukti dalam urutan: tuliskan klaim; tetapkan data dan domain; terapkan definisi atau hitung besaran; nyatakan apakah hasil membuktikan atau menyangkal klaim. Untuk contoh berlawanan, verifikasi kedua bagian \(P\) benar dan \(Q\) salah.</p>
<h4>Contoh &amp; latihan</h4><p>Klaim “setiap mahasiswa dengan nilai akhir di atas 60 lulus” berlaku di bawah aturan \(x\ge60\), sebab \(x&gt;60\) mengakibatkan \(x\ge60\). Sebaliknya, klaim “setiap mahasiswa yang lulus memiliki nilai di atas 60” disangkal oleh \(x=60\): ia lulus karena \(60\ge60\), tetapi \(60\not&gt;60\). Latihan: tulis penyangkalan formal untuk klaim “setiap mahasiswa yang lulus memperoleh nilai lebih dari 70” jika ambang lulus minimal 60; gunakan satu nilai dan verifikasi kedua kondisi.</p>
<h4>Batas Cakupan</h4><p>Contoh hanya membuktikan klaim yang dinyatakan pada domain dan aturan yang dipakai, bukan kebijakan penilaian di institusi lain.</p>
<h4>Keterkaitan</h4><p>Subbab B menyediakan pilihan strategi; setelah penyangkalan atau bukti disusun, periksa nilai khusus dan batas pada subbab D (Bloch, 2011).</p>
<h4>Kesalahan umum</h4><p>Menarik simpulan universal dari beberapa nilai terpilih tanpa alasan bahwa seluruh domain telah tercakup.</p>
</details>
<details>
<summary><h3>D. Memeriksa batas kasus tepi (nilai 0, 100, tepat di ambang kelulusan)</h3></summary>
<p><strong>Brief:</strong> Pemeriksaan kasus tepi menguji apakah rumusan klaim tetap benar pada ujung domain atau pada titik tempat aturan berubah. Nilai 0 dan 100 merupakan batas pada skala nilai tersebut, sedangkan nilai tepat di ambang dapat membedakan aturan inklusif dari aturan ketat. Kasus tepi bukan pengganti bukti umum, tetapi sering mengungkap asumsi tersembunyi, kesalahan pertidaksamaan, atau pembulatan yang tidak dijelaskan. Jika aturan memakai nilai mentah sebelum pembulatan, 59,6 tidak otomatis sama dengan 60; jika memakai nilai bulat, kebijakan pembulatan harus dinyatakan. Analisis definisi dan implikasi logis seperti ini selaras dengan pendekatan pembuktian Velleman (2019).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menguji klaim pada sedikitnya tiga kasus tepi dan membedakan aturan batas inklusif dari aturan ketat.</p>
<h4>Poin bahasan</h4><ul><li>Uji nilai minimum 0 dan maksimum 100 sesuai domain yang ditetapkan.</li><li>Bandingkan \(x=t\), nilai tepat di bawah \(t\), dan nilai tepat di atas \(t\).</li><li>Periksa urutan penerapan pembulatan dan keputusan kelulusan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada skala \(D=[0,100]\), ambang inklusif \(t=60\) memberi himpunan lulus \([60,100]\); ambang ketat \(x&gt;60\) memberi \((60,100]\). Titik 60 termasuk himpunan pertama, tetapi tidak termasuk himpunan kedua.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap aturan, substitusikan \(0\), \(100\), \(t-1\), \(t\), dan \(t+1\) bila semuanya berada dalam domain; jika nilai desimal diizinkan, uji pula titik dekat ambang dan terapkan kebijakan pembulatan secara berurutan.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan ambang minimal 60 pada nilai bulat, 59 tidak lulus, 60 lulus, dan 61 lulus; 0 tidak lulus dan 100 lulus. Jika nilai mentah 59,6 dibulatkan ke bilangan bulat terdekat sebelum keputusan, hasilnya 60 dan lulus; tanpa pembulatan, 59,6 tidak mencapai 60. Latihan: untuk aturan “lulus jika nilai lebih dari 60”, tentukan status nilai 0, 60, 61, dan 100, lalu jelaskan satu perbedaan dari aturan “minimal 60”.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan kebijakan pembulatan universal; ikuti dokumen resmi mata kuliah atau institusi.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menyempurnakan bukti atau contoh berlawanan pada subbab C dan menyiapkan simpulan evaluasi pada subbab E (Velleman, 2019).</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai tepat pada ambang lulus tanpa memeriksa apakah aturan menggunakan \(\ge\) atau \(>\).</p>
</details>
<details>
<summary><h3>E. Menyusun kesimpulan laporan evaluasi nilai yang sah secara logis</h3></summary>
<p><strong>Brief:</strong> Kesimpulan evaluasi harus mengikuti bukti yang tersedia, batas data, dan definisi yang telah diumumkan. Jika seluruh data kelas tercatat dan aturan diterapkan konsisten, laporan dapat menyatakan hasil deskriptif untuk kelas tersebut; laporan tidak boleh mengubahnya menjadi klaim sebab-akibat atau generalisasi kepada kelas lain tanpa dasar tambahan. Sajikan klaim yang diuji, metode, hasil, dan batas interpretasi secara terpisah. Jika sebuah klaim universal memiliki contoh berlawanan, simpulkan klaim itu salah dalam domain terkait, bukan bahwa seluruh aturan penilaian salah. Penekanan pada struktur argumen yang valid dan kesimpulan yang mengikuti premis sejalan dengan Hammack (2018) dan Rosen (2019).</p>
<h4>Tujuan</h4><p>Mahasiswa dapat menulis kesimpulan evaluasi empat kalimat yang menyatakan klaim, bukti, hasil logis, dan batas cakupan.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan populasi data, aturan, dan ukuran yang benar-benar dihitung.</li><li>Bedakan temuan deskriptif, pembuktian aturan umum, dan penyangkalan klaim.</li><li>Laporkan keterbatasan, data hilang, pembulatan, serta syarat privasi yang relevan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Suatu simpulan sah secara logis bila premis dan aturan inferensinya mendukung simpulan tersebut. Untuk data lengkap \(x_1,\ldots,x_n\), proporsi lulus yang teramati adalah \(L/n\), bukan dengan sendirinya proporsi pada populasi yang lebih luas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis empat bagian: populasi dan aturan; hasil hitung beserta operasi; keputusan terhadap klaim; batas interpretasi. Audit setiap kalimat dengan menanyakan apakah ia didukung data atau merupakan konsekuensi logis yang sah.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk nilai 55, 60, 75, 90 dengan aturan lulus minimal 60, laporan yang sah ialah: “Empat nilai tercatat pada kelas ini dan ambang lulus adalah 60. Tiga dari empat nilai memenuhi ambang, sehingga proporsi lulus yang teramati ialah \(3/4=75\%\). Data ini mendukung pernyataan bahwa mayoritas mahasiswa dalam kumpulan tersebut lulus. Hasil ini tidak membuktikan bahwa mayoritas mahasiswa pada kelas lain atau semester lain akan lulus.” Latihan: buat kesimpulan empat kalimat dari nilai 48, 60, 68, 84, 100 dengan ambang minimal 60; sertakan jumlah lulus, persentase, dan satu batas interpretasi.</p>
<h4>Batas Cakupan</h4><p>Bab ini tidak mengajarkan inferensi kausal, pengujian hipotesis, atau tata kelola data institusi secara menyeluruh.</p>
<h4>Keterkaitan</h4><p>Subbab A–D menyediakan definisi, strategi, bukti, dan pemeriksaan batas yang diperlukan sebelum laporan disusun (Hammack, 2018).</p>
<h4>Kesalahan umum</h4><p>Menggeneralisasi hasil satu kelas kepada semua mahasiswa atau menyatakan penyebab perubahan nilai tanpa bukti yang mendukung.</p>
</details>
</details>