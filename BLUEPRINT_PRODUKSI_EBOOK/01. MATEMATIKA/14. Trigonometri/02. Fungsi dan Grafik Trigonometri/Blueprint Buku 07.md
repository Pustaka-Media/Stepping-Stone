<h1>Grafik Tangen dan Fungsi Trigonometri Lainnya</h1>

<p><strong>Identitas Berkas:</strong> Bidang 01. Matematika &mdash; Cabang 14. Trigonometri &mdash; Kelompok 02. Fungsi dan Grafik Trigonometri &mdash; Buku 07</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini secara khusus memetakan konstruksi, sifat analitik, perilaku asimtot tegak, transformasi, rekonstruksi persamaan dari grafik, serta aplikasi geometris-resiprokal dasar untuk empat fungsi trigonometri non-sinusoidal, yaitu tangen ($\tan x$), kotangen ($\cot x$), sekan ($\sec x$), dan kosekan ($\csc x$). Konstruksi dasar gelombang sinus dan kosinus beserta amplitudo dan fase berada pada Buku 06; pemodelan gelombang periodik terapan dan superposisi berada pada Buku 08; fungsi invers trigonometri berada pada Buku 09; sedangkan pembuktian identitas analitik dan penyelesaian persamaan trigonometri umum berada pada Rumpun 03 (Buku 10&ndash;15).</p>
<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Pembelajar matematika tingkat lanjut sekolah menengah atas, mahasiswa tahun pertama sains/teknik, serta pengajar kalkulus pengantar. Prasyarat meliputi pengukuran sudut dalam radian, lingkaran satuan, sifat dasar fungsi sinus dan kosinus (Buku 06), aljabar pecahan, dan konsep dasar limit sepihak secara intuitif.</p>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
  <li><strong>[S1]</strong> Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (ed. 7). Cengage Learning. ISBN <code>978-1-305-07175-9</code>.</li>
  <li><strong>[S2]</strong> Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021). <em>Trigonometry</em> (ed. 12). Pearson. ISBN <code>978-0-13-592418-1</code> (rujukan khusus Bagian 4.3&ndash;4.4).</li>
  <li><strong>[S3]</strong> Sullivan, M. (2019). <em>Algebra and Trigonometry</em> (ed. 11). Pearson. ISBN <code>978-0-13-516307-8</code> (rujukan khusus Bagian 7.7).</li>
  <li><strong>[S4]</strong> Abramson, J., Falduto, V., Gross, R., Lippman, D., Rasmussen, M., dkk. (2021). <em>Precalculus</em> (ed. 2). OpenStax, Rice University. ISBN <code>978-1-71149-400-5</code> (rujukan khusus Bab 6.2).</li>
  <li><strong>[S5]</strong> Gelfand, I. M., &amp; Saul, M. (2001). <em>Trigonometry</em> (Gelfand Mathematical Seminar). Birkh&auml;user Boston. ISBN <code>978-0-8176-3914-3</code>.</li>
  <li><strong>[S6]</strong> Axler, S. (2016). <em>Precalculus: A Prelude to Calculus</em> (ed. 3). John Wiley &amp; Sons. ISBN <code>978-1-119-32151-4</code>.</li>
</ul>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Definisi Rasio Tangen dan Ruang Lingkup Grafiknya</h2></summary>

<p><strong>Catatan:</strong> Bab ini meletakkan definisi analitik dan geometris fungsi tangen sebagai rasio sinus terhadap kosinus, menetapkan domain alami melalui pengecualian titik nol kosinus, serta mengidentifikasi kisaran dan nilai istimewa sebelum grafik dibentuk secara utuh [S1][S4].</p>

  <details>
  <summary><h3>A. Definisi tangen sebagai rasio sinus terhadap kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun jembatan langsung dari koordinat lingkaran satuan $(\cos x, \sin x)$ menuju fungsi $\tan x = \sin x / \cos x$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa fungsi tangen didefinisikan dari hasil bagi dua fungsi periodik utama dan menunjukkan kapan pecahan tersebut bermakna pada garis bilangan riil [S1][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tangen: $\tan x = \dfrac{\sin x}{\cos x}$ dengan syarat $\cos x \neq 0$. Argumen $x$ dinyatakan dalam radian untuk konsistensi skala sumbu mendatar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi nilai: (1) tentukan nilai $\cos x$; (2) jika $\cos x = 0$, nyatakan tak terdefinisi; (3) hitung $\sin x$; (4) bagi $\sin x$ oleh $\cos x$ dan sederhanakan bentuk akar atau pecahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/6$, $\sin(\pi/6) = 1/2$ dan $\cos(\pi/6) = \sqrt{3}/2$, sehingga $\tan(\pi/6) = (1/2)/(\sqrt{3}/2) = \sqrt{3}/3 \approx 0{,}577$. Latihan: hitung $\tan(5\pi/6)$ dan $\tan(4\pi/3)$ dengan menuliskan tanda pembilang serta penyebutnya secara eksplisit.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada definisi rasio untuk pembacaan grafik; pembuktian identitas tangen sudut rangkap atau penjumlahan sudut dialihkan ke Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mengandaikan pembaca telah menguasai nilai eksak sinus dan kosinus pada Buku 06 serta menjadi landasan langsung bagi subbab 1.B dan 1.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membagi dua angka pendekatan yang sudah dibulatkan terlalu dini sehingga menggeser nilai $\tan x$ secara mencolok ketika penyebut $\cos x$ mendekati nol.</p>
  </details>

  <details>
  <summary><h3>B. Interpretasi geometris garis singgung lingkaran satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan istilah tangen dengan segmen garis singgung vertikal $X = 1$ pada lingkaran satuan.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan segitiga sebangun antara segitiga koordinat $(0,0), (\cos x, 0), (\cos x, \sin x)$ dan segitiga $(0,0), (1,0), (1, \tan x)$, serta melacak perubahan panjang segmen ketika sudut mendekati $\pm \pi/2$ [S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung vertikal $L: X = 1$; titik potong sinar sudut $x$ dengan $L$ adalah $(1, \tan x)$ untuk $x \in (-\pi/2, \pi/2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur geometris: tarik sinar dari pusat $(0,0)$ dengan sudut $x$; perpanjang sinar hingga memotong garis $X = 1$; baca ordinat titik potong tersebut sebagai $\tan x$ (ke atas positif, ke bawah negatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinar bersudut $x = \pi/4$ memotong $X=1$ di $(1,1)$, sehingga $\tan(\pi/4)=1$. Sinar bersudut $x = -\pi/3$ memotong $X=1$ di $(1, -\sqrt{3})$. Latihan: sketsakan sinar untuk $x = 1{,}4$ rad dan bandingkan ordinat potongnya dengan $x = 1{,}0$ rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi segmen geometris untuk interval sudut $(-\pi/2, \pi/2)$ dan perpanjangannya ke kuadran II dan III melalui garis lurus; bukan geometri proyektif umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi definisi aljabar subbab 1.A dan memotivasi kemunculan asimtot tegak pada Bab 2 saat sinar menjadi sejajar garis $X=1$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira segmen tangen adalah panjang busur atau koordinat $y$ titik pada lingkaran satuan itu sendiri, bukan perpanjangan sinar ke garis $X = 1$.</p>
  </details>

  <details>
  <summary><h3>C. Domain alami dan pengecualian titik nol kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan himpunan seluruh bilangan riil yang boleh menjadi masukan fungsi tangen secara formal.</p>

  <h4>Poin bahasan</h4>
  <p>Mengidentifikasi seluruh akar $\cos x = 0$ pada $\mathbb{R}$, menuliskannya dalam notasi himpunan pembuat nol, dan memetakannya sebagai celah pada sumbu-$x$ [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain alami: $D_{\tan} = \{ x \in \mathbb{R} \mid x \neq \dfrac{\pi}{2} + k\pi,\; k \in \mathbb{Z} \}$. Bilangan bulat $k$ mengindeks posisi celah berulang tiap $\pi$ satuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan domain terapan $\tan(g(x))$: selesaikan ketaksamaan $g(x) \neq \pi/2 + k\pi$ terhadap $x$ untuk seluruh $k \in \mathbb{Z}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $f(x) = \tan(2x)$, syaratnya $2x \neq \pi/2 + k\pi$, sehingga $x \neq \pi/4 + k\pi/2$. Latihan: tuliskan domain dari $h(x) = \tan(x - \pi/6)$ dan daftarkan tiga nilai terlarang di sekitar nol.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas domain riil; perluasan ke bidang kompleks dengan kutub sederhana berada di luar cakupan buku trigonometri dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Berangkat dari sifat nol kosinus (Buku 06) dan menjadi syarat wajib bagi penentuan asimtot tegak di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecualikan $x = \pi/2$ dan $x = 3\pi/2$ tanpa menyertakan suku periodik $+ k\pi$ untuk seluruh $k \in \mathbb{Z}$, termasuk nilai $k$ negatif.</p>
  </details>

  <details>
  <summary><h3>D. Kisaran tak terbatas dan sifat simetri ganjil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara intuitif bahwa keluaran tangen mencakup seluruh garis bilangan riil dan grafiknya simetris terhadap titik asal.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa $\tan(-x) = -\tan x$ pada seluruh domain simetrisnya serta menganalisis mengapa tidak ada nilai maksimum maupun minimum global [S1][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisaran: $R_{\tan} = (-\infty, +\infty) = \mathbb{R}$. Simetri ganjil: $f(-x) = -f(x)$ untuk setiap $x \in D_{\tan}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji aljabar simetri: substitusi $-x$ ke dalam $\sin(-x)/\cos(-x) = (-\sin x)/(\cos x) = -\tan x$. Verifikasi kesimetrian domain: jika $x \neq \pi/2 + k\pi$, maka $-x \neq -\pi/2 - k\pi = \pi/2 - (k+1)\pi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\tan(-\pi/3) = -\tan(\pi/3) = -\sqrt{3}$. Untuk nilai besar, misal $x = 1{,}56$ rad, $\tan(1{,}56) \approx 92{,}62$ dan $\tan(-1{,}56) \approx -92{,}62$. Latihan: tentukan nilai $x \in (-\pi/2, \pi/2)$ sehingga $\tan x = -100$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal surjektivitas memakai teorema nilai antara dialihkan ke mata kuliah kalkulus/analisis; di sini cukup ditunjukkan kecenderungan tanpa batas dari rasio pembilang/penyebut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat genap kosinus dan ganjil sinus (Buku 06) ke karakteristik bentuk cabang kurva tangen pada Bab 2 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap grafik tangen memiliki amplitudo karena terbiasa dengan kurva sinus dan kosinus, padahal kisaran tangen tidak terbatas.</p>
  </details>

  <details>
  <summary><h3>E. Nilai istimewa dan pola tanda di empat kuadran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rujukan cepat nilai eksak tangen pada sudut istimewa kuadran I hingga IV beserta pola tandanya.</p>

  <h4>Poin bahasan</h4>
  <p>Mengelompokkan sudut istimewa berpenyebut 6, 4, dan 3, memeriksa nilai di sumbu ($0, \pi, 2\pi$), dan memvalidasi pola tanda positif pada kuadran I serta III [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola tanda: Kuadran I $(+)$, Kuadran II $(-)$, Kuadran III $(+)$, Kuadran IV $(-)$. Nilai acuan: $\tan(0)=0$, $\tan(\pi/6)=\sqrt{3}/3$, $\tan(\pi/4)=1$, $\tan(\pi/3)=\sqrt{3}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan cepat: tentukan sudut acuan $\theta_{\text{ref}} \in [0, \pi/2)$ dari jarak terdekat ke sumbu-$x$, ambil nilai eksak kuadran I, lalu sematkan tanda berdasarkan kuadran sudut awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $x = 5\pi/4$ berada di kuadran III dengan sudut acuan $\pi/4$, sehingga $\tan(5\pi/4) = +1$. Latihan: lengkapi nilai $\tan x$ untuk $x \in \{0, \pi/6, \pi/4, \pi/3, 2\pi/3, 3\pi/4, 5\pi/6, \pi, 7\pi/6, 5\pi/4, 4\pi/3, 5\pi/3, 7\pi/4, 11\pi/6\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel ini difokuskan sebagai pijakan titik plot untuk tangen pada satu putaran; tabel lintas empat fungsi lengkap disajikan secara terpadu pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi himpunan koordinat awal yang langsung digunakan untuk memplot cabang dasar tangen di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara nilai $\tan(\pi/6) = \sqrt{3}/3$ dan $\tan(\pi/3) = \sqrt{3}$ atau lupa memberi tanda negatif pada sudut kuadran II dan IV.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Asimtot Tegak, Titik Nol, dan Kemonotonan Tangen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah anatomi satu cabang penuh grafik tangen pada interval $(-\pi/2, \pi/2)$, meliputi definisi limit sepihak di dekat asimtot, pola perulangan asimtot tegak, titik potong sumbu mendatar, serta alasan mengapa setiap cabang selalu naik murni [S1][S4].</p>

  <details>
  <summary><h3>A. Definisi limit sepihak di dekat batas pi per dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan perilaku kurva tangen saat masukan mendekati $\pi/2$ dari kiri maupun dari kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Menganalisis perubahan tanda pembilang $\sin x$ dan kecilnya penyebut $\cos x$ di sekitar $\pi/2$ serta $-\pi/2$ untuk menjelaskan lompatan dari $+\infty$ ke $-\infty$ [S1][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Limit sepihak utama: $\lim_{x \to (\pi/2)^-} \tan x = +\infty$, $\lim_{x \to (\pi/2)^+} \tan x = -\infty$, $\lim_{x \to (-\pi/2)^+} \tan x = -\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji tanda sepihak: (1) periksa tanda $\sin x$ tepat di kiri atau kanan batas; (2) periksa tanda $\cos x$ (positif atau negatif sangat kecil); (3) tentukan tanda hasil bagi sebagai $+\infty$ atau $-\infty$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = 1{,}570$ (sedikit di kiri $\pi/2 \approx 1{,}5708$), $\sin(1{,}570) \approx +1$ dan $\cos(1{,}570) \approx +0{,}0008$, maka $\tan(1{,}570) \approx +1255{,}8$. Pada $x = 1{,}571$, $\cos(1{,}571) \approx -0{,}0002$, sehingga $\tan(1{,}571) \approx -4909{,}8$. Latihan: ulangi uji nilai serupa di sekitar $x = -\pi/2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan memakai pendekatan numerik dan definisi intuitif limit sepihak; bukti formal $\varepsilon$-$M$ berada di ranah buku Kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti domain terlarang dari subbab 1.C dan memberi landasan perilaku garis putus-putus vertikal pada subbab 2.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\tan(\pi/2) = \infty$ seolah-olah tak terhingga adalah bilangan riil yang dapat dipetakan sebagai titik pada grafik.</p>
  </details>

  <details>
  <summary><h3>B. Lokasi seluruh asimtot tegak fungsi tangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan persamaan garis vertikal yang tidak pernah dipotong oleh kurva tangen di seluruh garis bilangan riil.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan penulisan formula umum asimtot tegak, jarak konstan antar-asimtot yang sama dengan $\pi$, dan cara memilih indeks $k$ untuk menggambar rentang tertentu [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan asimtot tegak: $x = \dfrac{\pi}{2} + k\pi = \dfrac{(2k+1)\pi}{2}$, dengan $k \in \mathbb{Z}$. Jarak antara dua asimtot berurutan adalah $\Delta x = \pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan asimtot pada interval $[p, q]$: selesaikan ketaksamaan $p \le \pi/2 + k\pi \le q$ untuk $k \in \mathbb{Z}$, lalu gambar garis putus-putus vertikal pada setiap nilai $x$ yang diperoleh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada interval $[-2\pi, 2\pi]$, nilai $k \in \{-2, -1, 0, 1\}$ menghasilkan empat asimtot tegak: $x = -3\pi/2, -\pi/2, \pi/2, 3\pi/2$. Latihan: tentukan semua asimtot tegak $y = \tan x$ pada interval $[0, 4\pi]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk fungsi tangen dasar tanpa transformasi horizontal; pergeseran dan penskalaan asimtot dikupas penuh di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah celah domain dari 1.C menjadi elemen geometris permanen pada sistem koordinat Kartesius.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan $x = k\pi$ (letak asimtot kotangen/kosekan) sebagai asimtot tangen, atau lupa melabeli garis asimtot dengan persamaan lengkap '$x = \dots$'.</p>
  </details>

  <details>
  <summary><h3>C. Titik nol dan pasangan titik kuarter pada cabang dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik-titik jangkar presisi yang mengunci posisi dan kelengkungan satu cabang tangen.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan titik potong sumbu-$x$ di $x = k\pi$ serta titik kuarter pada jarak seperempat periode dari titik tengah, yakni $(-\pi/4, -1)$ dan $(\pi/4, 1)$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik nol: $(k\pi, 0)$ untuk $k \in \mathbb{Z}$. Titik kuarter cabang dasar $(-\pi/2, \pi/2)$: $(-\pi/4, -1)$ dan $(\pi/4, 1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur lima patokan satu cabang: (1) asimtot kiri $x_L$; (2) titik kuarter kiri $((x_L+x_0)/2, -1)$; (3) titik tengah/nol $(x_0, 0)$; (4) titik kuarter kanan $((x_0+x_R)/2, +1)$; (5) asimtot kanan $x_R$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cabang $(\pi/2, 3\pi/2)$, asimtot kiri $\pi/2$, titik kuarter kiri $(3\pi/4, -1)$, titik nol $(\pi, 0)$, titik kuarter kanan $(5\pi/4, +1)$, dan asimtot kanan $3\pi/2$. Latihan: susun lima patokan untuk cabang $(-3\pi/2, -\pi/2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode lima patokan ini menjadi standar untuk fungsi dasar di sini; adaptasi dengan faktor regangan $a$ dan pergeseran $d$ dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan nilai $\tan(\pm\pi/4) = \pm 1$ dari subbab 1.E untuk membangun kerangka plot yang tepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan titik $(-\pi/4, -1)$, $(0,0)$, dan $(\pi/4, 1)$ dengan garis lurus alih-alih kurva halus yang melengkung landai di pusat lalu curam mendekati asimtot.</p>
  </details>

  <details>
  <summary><h3>D. Bukti aljabar kemonotonan naik murni pada tiap cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara matematis mengapa kurva tangen selalu bergerak naik dari kiri ke kanan di dalam setiap interval antara dua asimtot.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa untuk $0 \le x_1 \lt x_2 \lt \pi/2$, $\sin x_1 \lt \sin x_2$ dan $\cos x_1 \gt \cos x_2 \gt 0$, sehingga rasio $\tan x_1 \lt \tan x_2$, lalu memperluasnya ke $(-\pi/2, 0)$ melalui simetri ganjil [S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat monoton naik murni: jika $-\pi/2 \lt x_1 \lt x_2 \lt \pi/2$, maka $\tan x_1 \lt \tan x_2$. Perhatikan bahwa sifat ini tidak berlaku lintas asimtot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti elementer: (1) pada $[0, \pi/2)$, pembilang positif naik dan penyebut positif turun, sehingga hasil bagi pasti naik; (2) pada $(-\pi/2, 0)$, ambil $x_1 \lt x_2 \lt 0$, maka $0 \lt -x_2 \lt -x_1 \lt \pi/2$, sehingga $\tan(-x_2) \lt \tan(-x_1)$, yang ekivalen dengan $\tan x_1 \lt \tan x_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan $x_1 = \pi/6$ ($\tan \approx 0{,}577$) dan $x_2 = \pi/3$ ($\tan \approx 1{,}732$); benar naik. Bandingkan lintas asimtot $x_1 = \pi/3$ ($\approx +1{,}732$) dan $x_2 = 2\pi/3$ ($\approx -1{,}732$); nilai justru turun! Latihan: susun argumen mengapa $\tan(0{,}9) \lt \tan(1{,}1)$ tanpa kalkulator.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai turunan $\sec^2 x \gt 0$ sebagai bukti utama agar selaras dengan prasyarat pra-kalkulus; hubungan turunan hanya disebut sebagai konteks opsional.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi bentuk cabang dasar dan menjadi alat pembanding langsung terhadap kotangen yang turun murni di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa fungsi tangen 'naik pada seluruh domainnya'; pernyataan yang tepat adalah naik murni pada setiap interval terbuka $(k\pi - \pi/2, k\pi + \pi/2)$.</p>
  </details>

  <details>
  <summary><h3>E. Sketsa lengkap satu periode dasar dan perpanjangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan prosedur menggambar grafik $y = \tan x$ yang rapi, proporsional, dan siap digunakan pada beberapa periode.</p>

  <h4>Poin bahasan</h4>
  <p>Menggabungkan asimtot tegak, lima titik/batas kunci, kecekungan berubah tanda di titik belok $(0,0)$, serta pengulangan cabang identik ke kiri dan kanan [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cabang utama: $(-\pi/2, \pi/2)$; cabang tetangga kiri: $(-3\pi/2, -\pi/2)$; cabang tetangga kanan: $(\pi/2, 3\pi/2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa: (1) buat skala sumbu-$x$ dalam kelipatan $\pi/4$ dan skala sumbu-$y$ berjarak seragam; (2) gambar asimtot putus-putus; (3) tandai titik nol dan titik kuarter; (4) tarik kurva halus cekung bawah di kiri nol dan cekung atas di kanan nol; (5) salin pola yang sama ke periode sebelahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada interval $[-3\pi/2, 3\pi/2]$, terdapat tiga cabang utuh dengan titik nol di $-\pi, 0, \pi$ dan empat asimtot di $\pm\pi/2, \pm 3\pi/2$. Latihan: sketsakan $y = \tan x$ pada $[-\pi, \pi]$ (dua setengah cabang tepi dan satu cabang penuh di tengah).</p>

  <h4>Batas Cakupan</h4>
  <p>Sketsa masih terbatas pada skala dasar $a=1, b=1, c=0, d=0$; transformasi parameter mulai masuk pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi cetakan dasar sebelum seluruh variasi transformasi tangen dikerjakan pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat lengkungan terlalu membulat seperti fungsi kubik $y=x^3$ yang terus melebar ke samping, alih-alih mendekati garis vertikal asimtot tanpa menyentuhnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Periode Fundamental dan Transformasi Horizontal Tangen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan keunikan periode fundamental tangen yang bernilai $\pi$ (setengah dari periode sinus/kosinus) serta membedah efek penskalaan, pergeseran fase, dan pencerminan pada argumen masukan $x$ [S1][S2].</p>

  <details>
  <summary><h3>A. Bukti periode fundamental tangen bernilai pi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa $\tan(x + \pi) = \tan x$ untuk seluruh $x \in D_{\tan}$ dan bahwa tidak ada bilangan positif lebih kecil dari $\pi$ yang memiliki sifat sama.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan $\sin(x+\pi)/\cos(x+\pi) = (-\sin x)/(-\cos x) = \tan x$ dan membuktikan minimalitas periode lewat titik nol di $x=0$ [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode fundamental: $T_{\tan} = \pi$, karena $\tan(x + \pi) = \tan x$ dan $\tan(0 + p) = 0$ hanya terpenuhi pertama kali di $p = \pi \gt 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian minimalitas: andaikan ada $0 \lt p \lt \pi$ sehingga $\tan(x+p)=\tan x$ untuk semua $x$. Substitusi $x=0$ memberi $\tan p = 0$, padahal pada interval $(0, \pi)$ nilai tangen hanya nol jika $p=\pi$ (tidak ada di interval terbuka tersebut). Kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\tan(\pi/4 + \pi) = \tan(5\pi/4) = 1 = \tan(\pi/4)$, sedangkan $\tan(\pi/4 + \pi/2) = \tan(3\pi/4) = -1 \neq 1$. Latihan: tunjukkan bahwa $2\pi$ memang periode tangen tetapi bukan periode fundamental.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bukti aljabar identitas jumlah sudut secara penuh; cukup memakai fakta rotasi setengah putaran $\pi$ pada lingkaran satuan yang membalik tanda kedua koordinat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan mutlak untuk rumus periode tertransformasi $T = \pi/|b|$ di subbab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal periode semua fungsi trigonometri sebagai $2\pi$ sehingga menggambar cabang tangen dua kali lebih lebar dari seharusnya.</p>
  </details>

  <details>
  <summary><h3>B. Penskalaan horizontal dan rumus periode pi per mutlak b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perubahan kerapatan cabang dan jarak antar-asimtot akibat koefisien pengali $b$ pada $y = \tan(bx)$.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan kompresi ($|b| \gt 1$) dan peregangan ($0 \lt |b| \lt 1$) horizontal, serta mengidentifikasi asimtot tegak baru melalui ketaksamaan interval dasar $(-\pi/2, \pi/2)$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y = \tan(bx)$ dengan $b \neq 0$: periode baru $T = \dfrac{\pi}{|b|}$. Interval satu cabang dasar adalah $-\dfrac{\pi}{2} \lt bx \lt \dfrac{\pi}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan batas satu cabang: selesaikan $-\pi/2 \lt bx \lt \pi/2$ (perhatikan pembalikan tanda jika $b \lt 0$), dapatkan asimtot kiri dan kanan, lalu bagi rentang tersebut menjadi 4 bagian sama besar sebesar $T/4$ untuk titik kuarter dan titik nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = \tan(2x)$, $T = \pi/2$. Interval dasar menjadi $(-\pi/4, \pi/4)$ dengan asimtot di $x = \pm\pi/4 + k\pi/2$, titik nol $(0,0)$, dan titik kuarter $(\pm\pi/8, \pm 1)$. Latihan: cari periode dan tiga asimtot terdekat nol untuk $y = \tan(x/3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada skala horizontal murni ($c=0, d=0, a=1$); efek pembalikan tanda saat $b\lt 0$ diperdalam di subbab 3.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan periode fundamental $\pi$ dari subbab 3.A dan mempersiapkan kombinasi pergeseran fase pada subbab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi $2\pi$ dengan $|b|$ alih-alih membagi $\pi$ dengan $|b|$, sehingga periode yang dihitung tepat dua kali terlalu besar.</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran fase horizontal dan asimtot tergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pergerakan kaku seluruh cabang dan asimtot ke kiri atau ke kanan pada fungsi $y = \tan(x - c)$.</p>

  <h4>Poin bahasan</h4>
  <p>Menghubungkan tanda di dalam kurung $(x - c)$ dengan arah pergeseran: $c \gt 0$ geser kanan, $c \lt 0$ geser kiri, sekaligus memantau apakah titik nol berpindah meninggalkan titik asal [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran fase: $c$ satuan ke kanan jika $c \gt 0$ dan $|c|$ satuan ke kiri jika $c \lt 0$. Asimtot baru: $x = c + \pi/2 + k\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konstruksi: (1) geser titik nol dari $x=0$ ke $x=c$; (2) geser kedua asimtot utama menjadi $c - \pi/2$ dan $c + \pi/2$; (3) geser titik kuarter menjadi $(c - \pi/4, -1)$ dan $(c + \pi/4, 1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $y = \tan(x + \pi/4) = \tan(x - (-\pi/4))$, grafik bergeser $\pi/4$ ke kiri. Asimtot utama menjadi $x = -3\pi/4$ dan $x = \pi/4$, sedangkan titik nol berada di $(-\pi/4, 0)$. Latihan: tentukan asimtot dan titik nol pada $[-\pi, 2\pi]$ untuk $y = \tan(x - \pi/3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk gabungan $bx - \varphi$ yang belum difaktorkan; pemfaktoran wajib dibahas khusus pada subbab 3.D.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi transformasi skala horizontal (3.B) dan memberi intuisi bagaimana pergeseran fase bisa menyamarkan identitas fungsi periodik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser $y = \tan(x + \pi/4)$ ke kanan karena keliru membaca tanda tambah sebagai arah sumbu positif.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk gabungan horizontal dan kewajiban pemfaktoran b</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan fatal pergeseran fase saat koefisien $b$ dan konstanta fase $\varphi$ hadir bersamaan dalam $y = \tan(bx - \varphi)$.</p>

  <h4>Poin bahasan</h4>
  <p>Memfaktorkan $bx - \varphi = b(x - \varphi/b)$ untuk mengisolasi pergeseran fase sejati $c = \varphi/b$, lalu memverifikasinya memakai metode substitusi batas asimtot [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk terfaktor: $y = \tan\!\left(b\left(x - \dfrac{\varphi}{b}\right)\right)$, dengan periode $T = \dfrac{\pi}{|b|}$ dan pergeseran fase $c = \dfrac{\varphi}{b}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua metode saling uji: (1) Pemfaktoran: ubah ke $b(x-c)$ lalu baca $c$; (2) Ketaksamaan langsung: selesaikan $-\pi/2 \lt bx - \varphi \lt \pi/2$ untuk memperoleh kedua asimtot dan pastikan titik tengahnya sama dengan $c = \varphi/b$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = \tan(2x - \pi/3)$, faktorkan menjadi $\tan(2(x - \pi/6))$. Periode $T = \pi/2$ dan pergeseran fase sebenarnya adalah $\pi/6$ ke kanan (bukan $\pi/3$). Uji batas: $-\pi/2 \lt 2x - \pi/3 \lt \pi/2 \Rightarrow -\pi/12 \lt x \lt 5\pi/12$; titik tengahnya $\pi/6$. Latihan: cari periode, pergeseran fase, dan interval cabang utama $y = \tan(\pi x + \pi/2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus penuh pada argumen dalam fungsi tangen; penambahan pengali luar $a$ dan pergeseran vertikal $d$ dipindahkan ke Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan keterampilan dari subbab 3.B dan 3.C menjadi satu prosedur tunggal yang tahan kesalahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membaca $\pi/3$ sebagai pergeseran fase pada $\tan(2x - \pi/3)$ tanpa membagi terlebih dahulu oleh koefisien $b = 2$.</p>
  </details>

  <details>
  <summary><h3>E. Pencerminan horizontal pada tangen bernilai b negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus koefisien $b \lt 0$ dengan memanfaatkan sifat fungsi ganjil tangen secara aljabar sebelum menggambar.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan ekuivalensi $\tan(-|b|x) = -\tan(|b|x)$ serta dampak terhadap perubahan arah cabang dari naik murni menjadi turun murni [S2][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas penyederhanaan: $\tan(-k(x - c)) = -\tan(k(x - c))$ untuk $k = |b| \gt 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyederhanaan: (1) faktorkan tanda negatif bersama $|b|$ keluar dari kurung; (2) gunakan sifat ganjil $\tan(-u) = -\tan(u)$ untuk memindahkan tanda minus ke depan fungsi; (3) lanjutkan pemetaan asimtot dengan $k \gt 0$ dan balik ordinat titik kuarter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $y = \tan(-2x + \pi/2) = \tan(-2(x - \pi/4)) = -\tan(2(x - \pi/4))$. Periode $T = \pi/2$, asimtot utama di $x = 0$ dan $x = \pi/2$, namun cabang turun melalui $(\pi/8, 1)$, $(\pi/4, 0)$, dan $(3\pi/8, -1)$. Latihan: sederhanakan dan sketsakan satu cabang $y = \tan(\pi/3 - x)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencerminan murni terhadap sumbu-$x$ oleh parameter $a \lt 0$ secara umum dibahas terpisah pada Bab 4.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian transformasi sumbu-$x$ dan menyiapkan penyambungan dengan transformasi sumbu-$y$ di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda minus di dalam $\tan(-2x)$ seolah-olah tangen adalah fungsi genap seperti kosinus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Transformasi Vertikal dan Kurva Umum Tangen</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan pengali vertikal $a$ dan pergeseran vertikal $d$ dengan transformasi horizontal sebelumnya sehingga pembaca menguasai kurva tangen paling umum $y = a\tan(b(x-c))+d$ [S1][S3].</p>

  <details>
  <summary><h3>A. Pengali vertikal a dan pergeseran titik kuarter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan makna geometris konstanta $a$ sebagai faktor regangan vertikal, bukan amplitudo.</p>

  <h4>Poin bahasan</h4>
  <p>Melacak perpindahan dua titik kuarter dari ketinggian $\pm 1$ menjadi $\pm |a|$ sekaligus mengamati bagaimana perubahan $|a|$ memengaruhi kecuraman cabang di sekitar titik tengah [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y = a\tan x$ dengan $a \gt 0$: titik nol tetap di $(0,0)$, asimtot tetap di $x = \pm\pi/2$, dan titik kuarter berpindah ke $(-\pi/4, -a)$ dan $(\pi/4, a)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penandaan: (1) pastikan asimtot dan titik nol tidak berubah oleh faktor $a$; (2) skalakan ordinat seluruh titik contoh dengan $a$; (3) perhatikan bahwa $|a| \gt 1$ membuat kurva tampak lebih curam di titik nol, sedangkan $0 \lt |a| \lt 1$ membuatnya lebih landai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = 3\tan x$, titik kuarter menjadi $(-\pi/4, -3)$ dan $(\pi/4, 3)$; sedangkan pada $y = \tfrac{1}{2}\tan x$, titik kuarter menjadi $(-\pi/4, -\tfrac{1}{2})$ dan $(\pi/4, \tfrac{1}{2})$. Latihan: tentukan koordinat tiga titik dengan $x \in \{-\pi/3, 0, \pi/4\}$ untuk $y = 2{,}5\tan x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai $a = 0$ dikecualikan karena mereduksi fungsi menjadi garis konstan $y = d$ yang kehilangan asimtot dan periode tangen.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 2.C tentang titik kuarter dan menjadi prasyarat bagi pembalikan arah cabang di subbab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut 'amplitudo tangen = 3' pada $y = 3\tan x$; istilah yang benar adalah faktor peregangan vertikal sebesar 3.</p>
  </details>

  <details>
  <summary><h3>B. Pantulan vertikal saat a bernilai negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perubahan arah kemonotonan setiap cabang tangen ketika faktor pengali $a \lt 0$.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana setiap cabang berubah dari naik murni menjadi turun murni sementara asimtot tegak dan titik nol tetap diam di tempat [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y = a\tan x$ dengan $a \lt 0$: $\lim_{x \to (\pi/2)^-} y = -\infty$, $\lim_{x \to (-\pi/2)^+} y = +\infty$, titik kuarter menjadi $(-\pi/4, |a|)$ dan $(\pi/4, -|a|)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa: (1) gambar ulang asimtot dan titik nol dasar; (2) letakkan titik kuarter kiri di atas garis tengah pada ordinat $+|a|$ dan titik kuarter kanan di bawah garis tengah pada ordinat $-|a|$; (3) tarik kurva halus yang selalu turun dari kiri ke kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = -2\tan x$, cabang $(-\pi/2, \pi/2)$ melewati $(-\pi/4, 2)$, $(0, 0)$, dan $(\pi/4, -2)$, lalu menuju $-\infty$ saat mendekati $\pi/2$ dari kiri. Latihan: bandingkan posisi titik $(x, y)$ untuk $y = -\tan x$ dan $y = \tan(-x)$ pada lima nilai $x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembandingan khusus dengan kurva kotangen positif (yang juga turun murni) dijabarkan secara rinci pada Bab 6.C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peran tanda $a$ sebelum kurva dinaikkan atau diturunkan oleh konstanta $d$ di subbab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $y = -2\tan x$ adalah grafik kotangen tergeser tanpa memeriksa bahwa asimtotnya tetap berada di $\pm\pi/2 + k\pi$.</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran vertikal d dan garis tengah kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi garis horizontal $y = d$ sebagai sumbu simetri putar bagi seluruh titik belok kurva tangen.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa penambahan konstanta $d$ tidak memengaruhi periode maupun asimtot tegak, tetapi memindahkan titik pusat tiap cabang dari $(x_0, 0)$ ke $(x_0, d)$ [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y = a\tan(b(x-c)) + d$: garis tengah horizontal adalah $y = d$. Titik kuarter bergeser menjadi $(x_0 - T/4, d - a)$ dan $(x_0 + T/4, d + a)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konstruksi: (1) gambar garis bantu tipis mendatar $y = d$; (2) tandai seluruh titik pusat cabang tepat di garis bantu tersebut; (3) ukur simpangan vertikal sebesar $\pm a$ dari garis $y = d$ untuk menempatkan titik kuarter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = \tan x + 2$, garis tengah adalah $y = 2$; titik potong sumbu-$y$ berpindah ke $(0, 2)$, sedangkan titik kuarter berada di $(-\pi/4, 1)$ dan $(\pi/4, 3)$. Titik potong sumbu-$x$ baru terjadi saat $\tan x = -2$ ($x \approx -1{,}107$ rad). Latihan: temukan tiga titik kunci satu cabang $y = 3\tan x - 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencari solusi umum semua titik potong sumbu-$x$ dengan fungsi invers; penyelesaian persamaan $\tan x = -d/a$ dibahas pada Buku 09 dan Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan semua elemen garis acuan vertikal dan horizontal menuju prosedur baku pada subbab 4.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap titik pusat cabang $(x_0, d)$ masih merupakan titik potong sumbu-$x$, padahal titik potong sumbu-$x$ telah bergeser.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur lima langkah menggambar kurva umum tangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh parameter $a, b, c, d$ menjadi satu algoritma sistematis untuk mensketsa $y = a\tan(b(x-c)) + d$.</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun langkah terurut mulai dari normalisasi $b \gt 0$, periode, garis tengah, asimtot, hingga lima patokan cabang dan replikasi periodik [S1][S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku: $y = a\tan(b(x-c)) + d$ dengan $a \neq 0, b \gt 0$. Periode $T = \pi/b$, garis tengah $y = d$, asimtot $x = c \pm T/2 + kT$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lima langkah baku: (1) jika $b\lt 0$, gunakan sifat ganjil $\tan(-u)=-\tan u$ agar $b\gt 0$; (2) hitung $T = \pi/b$ dan $c = \varphi/b$; (3) selesaikan $c - T/2 \lt x \lt c + T/2$ untuk dua asimtot utama; (4) plot garis tengah $y=d$, pusat $(c, d)$, dan titik kuarter $(c - T/4, d - a)$, $(c + T/4, d + a)$; (5) hubungkan kurva mulus dan salin ke periode sebelahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lengkap: $y = -2\tan(\pi x - \pi/2) + 1 = -2\tan(\pi(x - 1/2)) + 1$. Didapat $T = 1$, $c = 1/2$, garis tengah $y=1$, asimtot utama $x = 0$ dan $x = 1$. Titik kuarter kiri $(1/4, 3)$, pusat $(1/2, 1)$, kuarter kanan $(3/4, -1)$. Latihan: terapkan lima langkah untuk $y = 3\tan(2x + \pi/2) - 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma ini berlaku khusus untuk keluarga tangen; variasi kotangen diuraikan pada Bab 6 dan resiprokal di Bab 8 serta Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi puncak bagian tangen (Bab 1&ndash;4) dan patokan verifikasi saat menyusun persamaan balik di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pergeseran fase $c$ sebelum periode $T$ dihitung, atau gagal memperbarui tanda titik kuarter ketika $a \lt 0$.</p>
  </details>

  <details>
  <summary><h3>E. Analisis kisaran, periodisitas, dan simetri kurva umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa invariansi sifat global fungsi tangen terhadap transformasi afin $a, b, c, d$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa kisaran tetap $(-\infty, +\infty)$, asimtot tetap tak hingga banyaknya dengan jarak seragam $\pi/|b|$, dan titik pusat $(c+kT, d)$ berperan sebagai pusat simetri putar $180^\circ$ [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat global: domain $\mathbb{R} \setminus \{c + (k+1/2)T \mid k \in \mathbb{Z}\}$, kisaran $(-\infty, +\infty)$, simetri rotasi $f(c + h) + f(c - h) = 2d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat konsistensi grafik: ambil sebarang dua titik berjarak sama $h$ di kiri dan kanan pusat $x = c$ ($h \lt T/2$), lalu pastikan rata-rata ordinatnya tepat sama dengan $d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = -2\tan(\pi(x - 1/2)) + 1$, uji $h = 1/4$: $f(3/4) = -1$ dan $f(1/4) = 3$; rata-ratanya $(-1+3)/2 = 1 = d$. Benar. Latihan: uji simetri rotasi pada $y = 4\tan(x/2) - 3$ untuk $h = \pi/3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Simetri ganjil terhadap titik asal $(0,0)$ hanya bertahan jika $c = kT$ dan $d = 0$; di luar kondisi itu disebut simetri rotasi terhadap $(c, d)$.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan pemahaman konseptual tangen sebelum berpindah ke pasangan sekawannya, fungsi kotangen, pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa semua grafik tangen tertransformasi tetap merupakan fungsi ganjil terhadap titik asal $(0,0)$ meskipun $d \neq 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Fungsi Kotangen: Definisi, Domain, dan Asimtot</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi kotangen dari awal sebagai $\cot x = \cos x / \sin x$, menekankan perbedaannya dari $1/\tan x$ di titik nol kosinus, lalu menetapkan asimtot, titik nol, dan kemonotonan turun murni pada interval dasar $(0, \pi)$ [S1][S4].</p>

  <details>
  <summary><h3>A. Definisi kotangen dan perbedaannya dengan satu per tangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan definisi primer kotangen melalui sinus dan kosinus serta mengungkap lubang domain tersembunyi pada penulisan $1/\tan x$.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan titik $x = \pi/2$: $\cot(\pi/2) = 0/1 = 0$ terdefinisi dengan baik, sedangkan $1/\tan(\pi/2)$ tidak terdefinisi karena pembagian oleh hal yang tak terdefinisi [S1][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi baku: $\cot x = \dfrac{\cos x}{\sin x}$ untuk $\sin x \neq 0$. Identitas terbatas: $\cot x = \dfrac{1}{\tan x}$ hanya untuk $x \notin \{k\pi/2 \mid k \in \mathbb{Z}\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan domain: untuk $\cot x$, cari pembuat nol penyebut $\sin x = 0 \Rightarrow x = k\pi$. Untuk $1/\tan x$, kecualikan sekaligus pembuat nol $\sin x$ dan pembuat nol $\cos x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/2$, $\cot(\pi/2) = 0$, sementara ekspresi $1/\tan(\pi/2)$ gagal dihitung di kalkulator. Pada $x = \pi/4$, keduanya bernilai $1$. Latihan: daftarkan semua titik di $[0, 2\pi]$ tempat $\cot x$ terdefinisi namun $1/\tan x$ tidak terdefinisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Isu lubang komputasi perangkat lunak dibahas lebih mendalam pada Bab 11; di sini fokusnya adalah ketepatan definisi fungsi riil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar seluruh Bab 5&ndash;6 agar tidak terjadi salah definisi domain pada kotangen.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan $\cot x = 1/\tan x$ sebagai definisi utama sehingga secara keliru melubangi grafik kotangen di $x = \pi/2 + k\pi$.</p>
  </details>

  <details>
  <summary><h3>B. Asimtot tegak di kelipatan pi dan titik nol kotangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan seluruh posisi asimtot tegak dan titik potong sumbu mendatar kotangen secara tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan pergeseran peran antara nol pembilang ($\cos x = 0$) dan nol penyebut ($\sin x = 0$) dibanding tangen [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain: $D_{\cot} = \mathbb{R} \setminus \{k\pi \mid k \in \mathbb{Z}\}$. Asimtot tegak: $x = k\pi$. Titik nol: $(\pi/2 + k\pi, 0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan pada interval $[p, q]$: (1) cari semua kelipatan bulat $\pi$ dalam $[p, q]$ sebagai asimtot tegak; (2) letakkan titik nol tepat di tengah-tengah antara dua asimtot berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada interval $[0, 2\pi]$, asimtot tegak berada di $x = 0, \pi, 2\pi$, dan titik nol berada di $(\pi/2, 0)$ serta $(3\pi/2, 0)$. Latihan: tuliskan semua asimtot dan titik nol $\cot x$ pada $[-\pi, 3\pi]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk fungsi kotangen standar tanpa penskalaan dan pergeseran; transformasinya ditangani penuh pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebalikan letak asimtot/nol terhadap tangen (Bab 2.B dan 2.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Memplot sumbu-$y$ ($x = 0$) sebagai titik nol $(0,0)$ alih-alih sebagai garis asimtot tegak kotangen.</p>
  </details>

  <details>
  <summary><h3>C. Perilaku limit sepihak dan kemonotonan turun murni</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan arah datang dan pergi kurva kotangen di dekat $x = 0$ serta $x = \pi$, lalu membuktikan sifat turun murni pada setiap cabang.</p>

  <h4>Poin bahasan</h4>
  <p>Melakukan uji tanda sepihak $\cos x / \sin x$ di kanan $0$ ($+\infty$) dan di kiri $\pi$ ($-\infty$), lalu menunjukkan bahwa pada $(0, \pi)$ kotangen selalu turun dari $+\infty$ menuju $-\infty$ [S4][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Limit utama cabang $(0, \pi)$: $\lim_{x \to 0^+} \cot x = +\infty$ dan $\lim_{x \to \pi^-} \cot x = -\infty$. Turun murni: jika $0 \lt x_1 \lt x_2 \lt \pi$, maka $\cot x_1 \gt \cot x_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti elementer: pada $(0, \pi/2)$, $\cos x$ positif turun sedangkan $\sin x$ positif naik, sehingga rasio turun. Pada $(\pi/2, \pi)$, $\cos x$ negatif makin negatif sedangkan $\sin x$ positif turun menuju nol, sehingga rasio semakin negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan $x_1 = \pi/6$ ($\cot = \sqrt{3} \approx 1{,}732$), $x_2 = \pi/2$ ($\cot = 0$), dan $x_3 = 5\pi/6$ ($\cot = -\sqrt{3} \approx -1{,}732$). Nilai terus turun. Latihan: uji tanda $\cot(0{,}01)$ dan $\cot(3{,}13)$ untuk mengonfirmasi limit sepihak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi deret atau limit formal $\varepsilon$-$M$; fokus pada keterbacaan perilaku kurva.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa titik kuarter cabang $(0, \pi)$ terletak di $(\pi/4, +1)$ dan $(3\pi/4, -1)$ pada subbab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar cabang kotangen naik dari kiri ke kanan karena terbawa kebiasaan menggambar cabang tangen.</p>
  </details>

  <details>
  <summary><h3>D. Simetri ganjil dan periode fundamental pi kotangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kotangen memiliki periode fundamental yang sama dengan tangen ($\pi$) dan juga merupakan fungsi ganjil.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan $\cot(x + \pi) = (-\cos x)/(-\sin x) = \cot x$ serta $\cot(-x) = \cos(-x)/\sin(-x) = -\cot x$, sehingga titik $(k\pi + \pi/2, 0)$ dan $(0,0)$ menjadi pusat simetri rotasi [S2][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode: $T_{\cot} = \pi$. Simetri ganjil: $\cot(-x) = -\cot x$ untuk semua $x \neq k\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi aljabar: substitusi $x = \pi/4$ dan $-x = -\pi/4$; bandingkan $\cot(\pi/4)=1$ dan $\cot(-\pi/4)=-1$. Perhatikan pula bahwa $x = 0$ tetap merupakan pusat simetri meskipun bukan bagian dari domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\cot(-\pi/6) = -\sqrt{3} = -\cot(\pi/6)$ dan $\cot(7\pi/6) = \cot(\pi/6 + \pi) = \sqrt{3}$. Latihan: buktikan tidak ada periode positif $p \lt \pi$ menggunakan titik nol $x = \pi/2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memverifikasi sifat aljabar dasar untuk keperluan replikasi cabang grafik; bukan pembahasan grup simetri abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan landasan bagi penyederhanaan argumen negatif $b \lt 0$ pada transformasi kotangen di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangkal sifat ganjil $\cot x$ hanya karena grafiknya tidak melewati titik asal $(0,0)$.</p>
  </details>

  <details>
  <summary><h3>E. Sketsa lengkap cabang dasar (0, pi) dan replikasinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun langkah menggambar $y = \cot x$ memakai metode lima patokan pada cabang utama $(0, \pi)$ dan menyalinnya ke periode lain.</p>

  <h4>Poin bahasan</h4>
  <p>Menempatkan asimtot di $x=0$ dan $x=\pi$, titik kuarter kiri $(\pi/4, 1)$, titik nol $(\pi/2, 0)$, dan titik kuarter kanan $(3\pi/4, -1)$, lalu menyalin bentuk turun murni ke $(-\pi, 0)$ dan $(\pi, 2\pi)$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima patokan cabang utama: asimtot kiri $x=0$, titik $(\pi/4, 1)$, titik $(\pi/2, 0)$, titik $(3\pi/4, -1)$, asimtot kanan $x=\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur plot: (1) tandai sumbu-$y$ sebagai asimtot dengan garis putus-putus tegas; (2) gambar asimtot di $x = -\pi, \pi, 2\pi$; (3) plot titik kuarter dan titik nol; (4) tarik kurva halus turun murni yang mendekati $+\infty$ di tepi kiri dan $-\infty$ di tepi kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada interval $[-\pi, 2\pi]$, terdapat tiga cabang utuh di $(-\pi, 0)$, $(0, \pi)$, dan $(\pi, 2\pi)$ dengan titik nol di $-\pi/2, \pi/2, 3\pi/2$. Latihan: buat tabel 7 titik di $(0, \pi)$ meliputi $\pi/6, \pi/4, \pi/3, \pi/2, 2\pi/3, 3\pi/4, 5\pi/6$ lalu sketsakan grafiknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Sketsa di sini khusus untuk kotangen murni ($a=1, b=1, c=0, d=0$); variasi tertransformasi dimulai pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi cetakan dasar untuk Bab 6 (transformasi kotangen dan perbandingan dengan tangen).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan interval $(-\pi/2, \pi/2)$ sebagai satu cabang kotangen utuh, sehingga cabang terpotong di asimtot $x = 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Transformasi Kurva Kotangen dan Perbandingan dengan Tangen</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas prosedur transformasi ke fungsi $y = a\cot(b(x-c))+d$, merumuskan identitas pergeseran fase yang menghubungkan kotangen dengan tangen, serta melatih pembedaan visual keduanya secara presisi [S1][S2].</p>

  <details>
  <summary><h3>A. Transformasi penuh kotangen dengan parameter a, b, c, d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur interval dasar $0 \lt b(x - c) \lt \pi$ untuk memetakan asimtot, pusat, dan titik kuarter kurva kotangen umum.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan penyesuaian batas ketaksamaan dari $(-\pi/2, \pi/2)$ pada tangen menjadi $(0, \pi)$ pada kotangen beserta pembalikan arah bila $a \lt 0$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk baku: $y = a\cot(b(x - c)) + d$ ($a \neq 0, b \gt 0$). Periode $T = \pi/b$, interval cabang dasar $0 \lt b(x-c) \lt \pi$, garis tengah $y = d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: (1) jika $b\lt 0$, gunakan $\cot(-u) = -\cot u$; (2) faktorkan $b$ untuk menemukan $c$; (3) selesaikan $0 \lt b(x-c) \lt \pi$ untuk asimtot kiri $x_L = c$ dan asimtot kanan $x_R = c + T$; (4) plot $(c+T/4, d+a)$, $(c+T/2, d)$, dan $(c+3T/4, d-a)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = 2\cot(x/2) - 1$, $T = 2\pi$, asimtot $x = 0$ dan $x = 2\pi$, garis tengah $y=-1$. Titik kuarter kiri $(\pi/2, 1)$, pusat $(\pi, -1)$, kuarter kanan $(3\pi/2, -3)$. Latihan: petakan satu cabang penuh $y = -3\cot(2x - \pi) + 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan titik ekstrem atau invers dari grafik kotangen tidak dibahas di sini; fokus pada pemetaan maju dari persamaan ke grafik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung pola Bab 4.D pada interval dasar kotangen dari Bab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan argumen kotangen ke dalam ketaksamaan $-\pi/2 \lt bx - \varphi \lt \pi/2$ sehingga asimtot bergeser setengah periode.</p>
  </details>

  <details>
  <summary><h3>B. Pergeseran titik kuarter dan pengaruh tanda a negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak kapan sebuah kurva kotangen berbalik arah menjadi naik murni seperti tangen positif.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa untuk $a \lt 0$, titik kuarter kiri turun ke $d - |a|$ dan titik kuarter kanan naik ke $d + |a|$, sehingga cabang naik murni namun tetap berasimtot di $x = c + kT$ [S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $y = a\cot(x)$: jika $a \gt 0$, titik kuarter $(\pi/4, a)$ dan $(3\pi/4, -a)$ (turun). Jika $a \lt 0$, titik kuarter $(\pi/4, -|a|)$ dan $(3\pi/4, |a|)$ (naik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji cepat arah: hitung $f(x_L + T/4) - d$. Jika hasilnya positif maka cabang turun; jika negatif maka cabang naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = -2\cot x$, pada interval $(0, \pi)$, titik kuarter kiri $(\pi/4, -2)$, titik nol $(\pi/2, 0)$, dan titik kuarter kanan $(3\pi/4, 2)$. Latihan: identifikasi arah cabang (naik/turun) untuk $y = -\cot(-3x) + 4$ tanpa menggambar penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya membandingkan orientasi cabang kotangen; klasifikasi persamaan dari gambar tanpa rumus dikerjakan pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan logika sebelum relasi identitas fase tangen-kotangen di subbab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan bahwa setiap kurva periodik berasimtot yang bergerak naik pasti berasal dari fungsi tangen.</p>
  </details>

  <details>
  <summary><h3>C. Relasi fase antara kotangen dan tangen tergeser</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa grafik kotangen identik dengan grafik tangen yang dicerminkan vertikal lalu digeser $\pi/2$ ke kanan.</p>

  <h4>Poin bahasan</h4>
  <p>Memverifikasi secara aljabar dan visual bahwa $\cot x = -\tan(x - \pi/2) = -\tan(x + \pi/2)$ sehingga satu gambar grafik dapat memiliki dua penulisan ekuivalen [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas pergeseran fase: $\cot x = -\tan\!\left(x - \dfrac{\pi}{2}\right) = -\tan\!\left(x + \dfrac{\pi}{2}\right)$ untuk seluruh $x \neq k\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi titik ke titik: uji di $x = \pi/4$: $-\tan(\pi/4 - \pi/2) = -\tan(-\pi/4) = +1 = \cot(\pi/4)$. Uji asimtot: $x - \pi/2 = -\pi/2 + k\pi \Rightarrow x = k\pi$, cocok tepat dengan asimtot kotangen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi $y = \cot(2x)$ dapat ditulis ulang menjadi $y = -\tan(2x - \pi/2) = -\tan(2(x - \pi/4))$. Keduanya memiliki periode $\pi/2$, asimtot $x = k\pi/2$, dan arah turun. Latihan: tuliskan $y = 3\tan(x + \pi/3)$ dalam bentuk fungsi kotangen.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian umum rumus kofungsi untuk seluruh identitas sudut; hanya fokus pada ekuivalensi grafik $\tan$ dan $\cot$.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi Bab 13 saat menjelaskan ketidakunikan persamaan hasil rekonstruksi grafik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\cot x = \tan(x - \pi/2)$ tanpa tanda minus, yang justru menghasilkan cabang naik berlawanan arah.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria membedakan grafik tangen dan kotangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa praktis untuk menentukan apakah suatu grafik lebih alami dimodelkan dengan tangen atau kotangen.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan tiga petunjuk utama: keberadaan titik pusat di sumbu-$y$ (tangen), keberadaan asimtot di sumbu-$y$ (kotangen), serta arah kemonotonan cabang utama [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hemat fase: jika $x = 0$ adalah titik tengah cabang, pilih $a\tan(bx)+d$; jika $x = 0$ adalah asimtot tegak, pilih $a\cot(bx)+d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnostik: (1) periksa apa yang terjadi di $x = 0$ (nilai terdefinisi atau asimtot); (2) baca periode $T$ dari jarak antar-asimtot; (3) tentukan tanda $a$ sesuai arah cabang (naik: $a_{\tan}\gt 0$ atau $a_{\cot}\lt 0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah grafik memiliki asimtot di $x = -\pi, 0, \pi$, garis tengah $y=0$, cabang turun melalui $(\pi/4, 5)$. Pilihan paling sederhana tanpa fase adalah $y = 5\cot x$ dibanding $y = -5\tan(x - \pi/2)$. Latihan: tentukan model paling ringkas bagi grafik berasimtot di $x = \pm\pi/6$ dan titik $(0, 2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ini adalah konvensi pemilihan bentuk termudah ($c=0$), bukan hukum yang melarang penggunaan fungsi lainnya.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan alur berpikir rekonstruksi persamaan dari grafik di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan fungsi tangen dengan pergeseran fase rumit padahal asimtot sudah tepat berada di $x = 0$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan sketsa multi-periode dan perpotongan sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian menggambar tangen dan kotangen secara berdampingan pada satu bidang Kartesius.</p>

  <h4>Poin bahasan</h4>
  <p>Menentukan titik potong keduanya pada $x = \pi/4 + k\pi/2$ di mana $\tan x = \cot x = \pm 1$ dan memvisualisasikan perbedaan kerapatan jika periodenya berbeda [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong standar: $\tan x = \cot x$ terjadi di $x = \pi/4 + k\pi$ (ordinat $+1$) dan $x = 3\pi/4 + k\pi$ (ordinat $-1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur overlay: (1) gambar asimtot masing-masing fungsi dengan warna atau pola garis berbeda; (2) plot kedua kurva dalam interval yang sama; (3) tandai titik potong tempat nilai dan tanda keduanya identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada interval $(0, \pi)$, $y = \tan x$ dan $y = \cot x$ berpotongan di $(\pi/4, 1)$ dan $(3\pi/4, -1)$, sementara asimtot $\tan$ di $x=\pi/2$ tepat memotong titik nol $\cot$ di $(\pi/2, 0)$. Latihan: sketsakan $y = \tan x$ dan $y = \cot(2x)$ pada $[0, \pi]$ dan hitung berapa kali keduanya berpotongan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian aljabar persamaan campuran tangen-kotangen berparameter kompleks dialihkan ke Rumpun 03 (Buku 10&ndash;15).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan pasangan $\tan/\cot$ sebelum beralih ke pasangan resiprokal $\sec/\csc$ pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan bahwa perpotongan juga terjadi di ordinat $-1$, bukan hanya di ordinat $+1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Fungsi Sekan: Definisi Resiprokal dan Peta dari Kosinus</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi sekan sebagai kebalikan kosinus ($\sec x = 1/\cos x$), menegaskan ketiadaan nilai pada pita $(-1, 1)$, serta membangun kurva berbentuk cabang U terbuka dari puncak dan lembah grafik kosinus [S1][S2].</p>

  <details>
  <summary><h3>A. Definisi sekan sebagai kebalikan kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun nilai fungsi sekan langsung dari invers perkalian nilai kosinus beserta syarat penyebut tak nol.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa di mana pun $\cos x$ mengecil mendekati nol, $|\sec x|$ membesar tanpa batas, dan pada ekstrem $|\cos x| = 1$, nilai $\sec x$ sama persis dengan $\cos x$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi: $\sec x = \dfrac{1}{\cos x}$ dengan syarat $\cos x \neq 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi nilai: (1) hitung $\cos x$; (2) jika bernilai $0$, nyatakan tak terdefinisi; (3) balik pecahan tanpa mengubah tanda positif atau negatifnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\cos(\pi/3) = 1/2 \Rightarrow \sec(\pi/3) = 2$; $\cos(5\pi/6) = -\sqrt{3}/2 \Rightarrow \sec(5\pi/6) = -2\sqrt{3}/3 \approx -1{,}155$. Latihan: hitung nilai eksak $\sec(0), \sec(\pi/4), \sec(2\pi/3), \sec(\pi), \sec(7\pi/4)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bentuk turunan maupun integral sekan; fokus pada konstruksi dan pembacaan nilai grafik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu langsung pada fungsi kosinus dari Buku 06 dan menjadi landasan bagi seluruh Bab 7&ndash;8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca $\sec x$ sebagai 'sinus invers' atau $\cos^{-1} x$; notasi yang benar adalah $(\cos x)^{-1} = 1/\cos x$, bukan $\arccos x$.</p>
  </details>

  <details>
  <summary><h3>B. Domain, pita terlarang, dan kisaran terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara aljabar mengapa grafik sekan sama sekali tidak pernah memasuki pita horizontal $-1 \lt y \lt 1$.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan ketaksamaan $|\cos x| \le 1$ untuk menurunkan $|1/\cos x| \ge 1$, serta menetapkan domain yang sama persis dengan tangen [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain: $D_{\sec} = \mathbb{R} \setminus \{\pi/2 + k\pi \mid k \in \mathbb{Z}\}$. Kisaran: $R_{\sec} = (-\infty, -1] \cup [1, +\infty)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketaksamaan: karena $0 \lt |\cos x| \le 1$ pada $D_{\sec}$, maka mengambil kebalikannya membalik tanda ketaksamaan menjadi $|\sec x| = 1/|\cos x| \ge 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak ada bilangan riil $x$ yang memenuhi $\sec x = 1/2$ atau $\sec x = 0$. Sebaliknya, $\sec x = -2$ memiliki solusi karena $-2 \in (-\infty, -1]$. Latihan: periksa apakah nilai $-0{,}99$, $1$, dan $1{,}001$ termasuk dalam kisaran $\sec x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk sekan standar ($a=1, d=0$); perubahan posisi dan lebar pita kosong akibat transformasi dibahas pada Bab 8.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan langsung mengapa grafik sekan tidak memiliki titik potong sumbu-$x$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kisaran sekan sebagai $[-1, 1]$ (kisaran kosinus) atau sebagai $(-\infty, +\infty)$ (kisaran tangen).</p>
  </details>

  <details>
  <summary><h3>C. Asimtot tegak dan titik sentuh puncak-lembah kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan lokasi asimtot tegak sekan dan titik-titik singgungnya dengan kurva panduan $y = \cos x$.</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan nol kosinus di $x = \pi/2 + k\pi$ sebagai asimtot tegak dan titik puncak $(2k\pi, 1)$ serta lembah $((2k+1)\pi, -1)$ sebagai titik balik lokal cabang sekan [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimtot tegak: $x = \pi/2 + k\pi$. Titik minimum lokal cabang atas: $(2k\pi, 1)$. Titik maksimum lokal cabang bawah: $((2k+1)\pi, -1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konstruksi panduan: (1) sketsa ringan kurva putus-putus $y = \cos x$; (2) tarik asimtot vertikal di setiap titik potong kosinus dengan sumbu-$x$; (3) tandai semua puncak $(2k\pi, 1)$ dan lembah $((2k+1)\pi, -1)$ sebagai titik balik bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada interval $[0, 2\pi]$, kurva $y = \cos x$ memotong sumbu-$x$ di $\pi/2$ dan $3\pi/2$ (menjadi asimtot), memuncak di $(0,1)$ dan $(2\pi,1)$, serta melembah di $(\pi,-1)$. Latihan: daftarkan semua asimtot dan titik balik lokal $y = \sec x$ pada $[-2\pi, 2\pi]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti formal ekstrim lokal memakai turunan kedua dialihkan ke Kalkulus; di sini cukup ditunjukkan dari perbandingan nilai $|\cos x| \lt 1$ di sekitar titik sentuh.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan langsung sifat kurva kosinus Buku 06 tanpa mengulang penjelasan pembangunannya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan asimtot tegak pada puncak/lembah kosinus ($x = k\pi$) alih-alih pada titik nol kosinus ($x = \pi/2 + k\pi$).</p>
  </details>

  <details>
  <summary><h3>D. Simetri genap dan periode fundamental dua pi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sekan adalah fungsi genap dengan periode fundamental $2\pi$ (berbeda dari tangen dan kotangen yang berperiode $\pi$).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan $\sec(-x) = 1/\cos(-x) = 1/\cos x = \sec x$ serta menjelaskan mengapa dua cabang berlawanan arah (satu membuka ke atas, satu ke bawah) diperlukan untuk membentuk satu periode utuh [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri genap: $\sec(-x) = \sec x$ (cermin terhadap sumbu-$y$). Periode fundamental: $T_{\sec} = 2\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji periode: pada $x = 0$, $\sec(0) = 1$; pada $x = \pi$, $\sec(\pi) = -1 \neq 1$; baru kembali bernilai $+1$ di $x = 2\pi$. Maka periode minimal adalah $2\pi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sec(-\pi/3) = \sec(\pi/3) = 2$ dan $\sec(7\pi/3) = \sec(\pi/3 + 2\pi) = 2$. Latihan: buktikan bahwa $\sec(x + \pi) = -\sec x$, sehingga $\pi$ hanya membalik cabang atas ke bawah dan bukan periode.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menganalisis simetri sumbu-$y$ pada fungsi sekan murni; pergeseran pusat simetri dibahas di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan umum menyamakan periode sekan dengan periode tangen saat melakukan transformasi horizontal di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap periode sekan sama dengan jarak antara dua asimtot berurutan ($\pi$), padahal jarak dua asimtot hanyalah setengah periode.</p>
  </details>

  <details>
  <summary><h3>E. Konstruksi dua cabang penuh dalam satu periode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai cabang terbuka ke atas dan cabang terbuka ke bawah menjadi sketsa utuh $y = \sec x$ pada satu periode penuh.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa pada $[-\pi/2, 3\pi/2]$ terdapat tepat satu cabang atas di $(-\pi/2, \pi/2)$ dan satu cabang bawah di $(\pi/2, 3\pi/2)$, serta mengunci lebar cabang dengan titik bantu $\sec(\pm\pi/3) = 2$ [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Patokan satu periode $[-\pi/2, 3\pi/2]$: cabang atas lewat $(-\pi/3, 2), (0, 1), (\pi/3, 2)$; cabang bawah lewat $(2\pi/3, -2), (\pi, -1), (4\pi/3, -2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa: (1) plot kurva panduan kosinus tipis; (2) buat asimtot di $x = -\pi/2, \pi/2, 3\pi/2$; (3) tandai titik puncak/lembah dan titik bantu pada ketinggian $\pm 2$; (4) tarik kurva lengkung U terbuka menjauhi kurva panduan menuju $\pm\infty$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada interval $[-\pi/2, 3\pi/2]$, nilai sekan menuju $+\infty$ di kiri $\pi/2$ dan jatuh ke $-\infty$ di kanan $\pi/2$, membentuk dua cabang tak bersinggungan yang dipisahkan pita $(-1, 1)$. Latihan: sketsakan $y = \sec x$ pada $[-\pi, 2\pi]$ dengan penanda titik pada kelipatan $\pi/3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Cabang U pada sekan bukan parabola ($y = 1 + cx^2$) meskipun tampak serupa di dekat puncak; cabang sekan dibatasi asimtot tegak, sedangkan parabola melebar tanpa batas ke samping.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi cetakan standar bagi transformasi umum fungsi sekan pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar cabang U yang melebar menembus garis asimtot vertikal karena meniru bentuk parabola kuadrat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Transformasi Umum Fungsi Sekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan metode kurva panduan kosinus tertransformasi untuk menggambar $y = a\sec(b(x-c))+d$ dengan akurat, termasuk penentuan pita kosong baru, asimtot, dan efek tanda $a \lt 0$ [S1][S4].</p>

  <details>
  <summary><h3>A. Kurva panduan kosinus untuk fungsi sekan tertransformasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan seluruh parameter $a, b, c, d$ pada $y = a\sec(b(x-c))+d$ ke dalam kurva panduan $y_{\text{p}} = a\cos(b(x-c))+d$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa garis tengah $y = d$ menggantikan sumbu-$x$ dalam menentukan letak asimtot tegak sekan, yakni tepat saat $y_{\text{p}} = d$ [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva panduan: $y_{\text{p}}(x) = a\cos(b(x - c)) + d$. Periode: $T = \dfrac{2\pi}{|b|}$. Asimtot tegak terjadi saat $\cos(b(x - c)) = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah panduan: (1) tulis kurva panduan kosinus dengan parameter identik; (2) gambar lima titik kunci satu periode kosinus (puncak, turun tengah, lembah, naik tengah, puncak); (3) tarik garis putus-putus vertikal tepat pada kedua titik potong kurva panduan dengan garis tengah $y = d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $y = 2\sec(x - \pi/4) + 1$, kurva panduannya adalah $y_{\text{p}} = 2\cos(x - \pi/4) + 1$, garis tengah $y=1$, periode $T=2\pi$. Titik potong garis tengah terjadi di $x = 3\pi/4$ dan $x = 7\pi/4$, itulah asimtot tegaknya. Latihan: tentukan kurva panduan, garis tengah, dan periode $y = 3\sec(2x) - 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi detail pergeseran fase kosinus tidak diulang dari nol; mengasumsikan penguasaan materi Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung teknis untuk Bab 8.B hingga 8.E dan diadaptasi ulang untuk kosekan pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan asimtot dari titik potong kurva panduan $y_{\text{p}}$ dengan sumbu-$x$ ($y = 0$), padahal seharusnya dengan garis tengah $y = d$.</p>
  </details>

  <details>
  <summary><h3>B. Pergeseran vertikal dan pita terlarang baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rentang nilai $y$ yang tidak pernah disentuh grafik sekan setelah diberi faktor $|a|$ dan pergeseran $d$.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan pertidaksamaan $|y - d| \ge |a|$ sehingga muncul pita terbuka kosong $(d - |a|, d + |a|)$ yang menjadi rumah bagi kurva panduan kosinus [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisaran baru: $(-\infty, d - |a|] \cup [d + |a|, +\infty)$. Pita kosong: $(d - |a|, d + |a|)$ dengan lebar total $2|a|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) cari batas bawah pita $y_{\min} = d - |a|$; (2) cari batas atas pita $y_{\max} = d + |a|$; (3) nyatakan kisaran sebagai gabungan dua selang tertutup tak berhingga di luar pita tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = 2\sec x + 3$, pita kosong adalah $(3 - 2, 3 + 2) = (1, 5)$. Semua cabang atas berada di $y \ge 5$ dan cabang bawah di $y \le 1$. Pada kasus ini, grafik **memotong sumbu-$x$** karena $y = 0 \le 1$ berada di dalam kisaran cabang bawah (di luar pita kosong, tepatnya saat $\cos x = -2/3$). Latihan: cari kisaran dan cek apakah $y = 2\sec x - 1$ memotong sumbu-$x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan kondisi perpotongan atau persinggungan kurva dengan sumbu-$x$, yakni ketika $0 \notin (d - |a|, d + |a|)$ atau secara ekivalen memenuhi $|d| \ge |a|$.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoreksi anggapan keliru dari Bab 7.B bahwa grafik sekan tidak pernah bisa memotong sumbu-$x$ setelah digeser vertikal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lebar pita kosong hanya $|a|$ alih-alih $2|a|$ dari $d - |a|$ sampai $d + |a|$.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan asimtot tegak dari nol bagian kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan persamaan $\cos(b(x - c)) = 0$ secara aljabar menjadi formula umum seluruh asimtot tegak.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan cara aljabar langsung dengan cara visual dari periode $T = 2\pi/|b|$ sehingga jarak antar-asimtot selalu tepat $T/2$ [S2][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan asimtot umum: $b(x - c) = \dfrac{\pi}{2} + k\pi \iff x = c + \dfrac{(2k+1)\pi}{2b}$ untuk $k \in \mathbb{Z}$ (dengan $b \gt 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aljabar: (1) isolasi $x$ dari persamaan $b(x-c) = \pi/2 + k\pi$; (2) uji dua nilai $k$ berurutan ($k=0$ dan $k=1$); (3) pastikan selisih kedua asimtot tepat sama dengan $T/2 = \pi/|b|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = \sec(2x + \pi/3)$, tulis $2x + \pi/3 = \pi/2 + k\pi \Rightarrow 2x = \pi/6 + k\pi \Rightarrow x = \pi/12 + k\pi/2$. Selisih antar-asimtot $\pi/2 = T/2$ (karena $T = \pi$). Latihan: tuliskan rumus umum asimtot untuk $y = 4\sec(\pi x/2 - \pi/4) + 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kondisi $b \gt 0$; penanganan $b \lt 0$ memanfaatkan sifat genap kosinus pada subbab 8.D.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan presisi letak garis putus-putus asimtot sebelum cabang U ditarik menjauhi puncak/lembah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan $+ kT$ (sehingga melompati satu asimtot) alih-alih $+ k(T/2)$ saat menuliskan rumus umum seluruh asimtot tegak.</p>
  </details>

  <details>
  <summary><h3>D. Efek tanda a negatif dan b negatif pada bukaan cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara jernih efek pembalikan vertikal ($a \lt 0$) dan pembalikan horizontal ($b \lt 0$) pada fungsi sekan.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa $\sec(-u) = \sec(u)$ (genap) menghilangkan tanda minus pada $b$, sedangkan $a \lt 0$ menukar posisi cabang atas dan cabang bawah relatif terhadap kurva panduan positif [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyederhanaan argumen: $\sec(-k(x-c)) = \sec(k(x-c))$ untuk $k = |b| \gt 0$. Pembalikan vertikal: $y = -|a|\sec(u) + d$ memiliki titik maksimum lokal di $u = 2k\pi$ ($y = d - |a|$) dan minimum lokal di $u = (2k+1)\pi$ ($y = d + |a|$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cepat: (1) jika $b \lt 0$, keluarkan minus lalu hilangkan karena sekan fungsi genap; (2) perhatikan tanda $a$: di $x = c$, grafik memiliki cabang membuka ke atas jika $a \gt 0$, dan membuka ke bawah jika $a \lt 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = -3\sec(-2x) + 1$, sederhanakan menjadi $y = -3\sec(2x) + 1$. Di $x = 0$, kurva panduan memuncak bawah di $(0, -2)$ dan cabang sekan membuka ke bawah menuju $-\infty$. Latihan: sederhanakan dan tentukan arah bukaan cabang di $x = 0$ untuk $y = -\sec(\pi/3 - x) + 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mempertegas kontras dengan tangen/kotangen/kosekan di mana tanda minus pada $b$ tidak hilang begitu saja melainkan pindah ke depan.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan tanda sebelum menyelesaikan latihan lengkap pada subbab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan tanda minus dari $\sec(-2x)$ menjadi $-\sec(2x)$, padahal sekan adalah fungsi genap sehingga $\sec(-2x) = +\sec(2x)$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan terpadu sketsa sekan tertransformasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan seluruh algoritma gambar $y = a\sec(b(x-c))+d$ dari awal sampai selesai lengkap dengan verifikasi numerik.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan satu contoh berparameter penuh ($a, b, c, d$ tak nol), memeriksa titik sentuh, asimtot, pita kosong, dan titik bantu tambahan pada $\cos(b(x-c)) = \pm 1/2$ [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik bantu cepat pada cabang sekan: saat $b(x-c) = \pm\pi/3$, maka $y = d + 2a$; saat $b(x-c) = \pm 2\pi/3$, maka $y = d - 2a$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa akhir: (1) $b \gt 0$ via simetri genap; (2) periode $T=2\pi/b$; (3) garis tengah $y=d$ dan pita $(d-|a|, d+|a|)$; (4) kurva panduan kosinus; (5) asimtot di $y_{\text{p}} = d$; (6) tarik cabang U melewati titik sentuh dan titik bantu $d \pm 2a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpadu: $y = -2\sec(2x - \pi) + 1 = -2\sec(2(x - \pi/2)) + 1$. Didapat $T = \pi$, $c = \pi/2$, garis tengah $y = 1$, pita kosong $(-1, 3)$. Asimtot di $x = \pi/4, 3\pi/4, 5\pi/4$. Di $x = \pi/2$, cabang bawah memuncak di $(\pi/2, -1)$ dengan titik bantu di $(\pi/3, -3)$ dan $(2\pi/3, -3)$. Latihan: selesaikan enam langkah yang sama untuk $y = 3\sec(x/2 + \pi/4) - 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan langsung dengan bentuk kosekan tergeser; perbandingan itu disiapkan khusus pada Bab 10.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian pembahasan fungsi sekan dan menjadi acuan langsung untuk konstruksi paralel kosekan di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan konstanta $d$ pada titik bantu $d \pm 2a$ sehingga menggambar cabang dengan lebar yang tidak simetris terhadap garis tengah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Fungsi Kosekan: Definisi Resiprokal dan Peta dari Sinus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun fungsi kosekan sebagai kebalikan sinus ($\csc x = 1/\sin x$), memetakan asimtot tegak di seluruh kelipatan $\pi$, dan mengidentifikasi sifat ganjil beserta konstruksi dua cabangnya pada periode dasar $(0, 2\pi)$ [S1][S3].</p>

  <details>
  <summary><h3>A. Definisi kosekan sebagai kebalikan sinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan nilai fungsi kosekan dari hasil bagi satu terhadap nilai sinus beserta domain alaminya.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan kesamaan titik ekstrem pada sudut $\pi/2$ dan $3\pi/2$, serta pengecualian titik $x = k\pi$ tempat $\sin x = 0$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi: $\csc x = \dfrac{1}{\sin x}$ dengan syarat $\sin x \neq 0$. Domain: $D_{\csc} = \mathbb{R} \setminus \{k\pi \mid k \in \mathbb{Z}\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi nilai: (1) hitung $\sin x$; (2) jika $\sin x = 0$, nyatakan tak terdefinisi; (3) ambil kebalikan bilangan $\sin x$ tanpa mengubah tanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sin(\pi/6) = 1/2 \Rightarrow \csc(\pi/6) = 2$; $\sin(4\pi/3) = -\sqrt{3}/2 \Rightarrow \csc(4\pi/3) = -2\sqrt{3}/3 \approx -1{,}155$. Latihan: hitung nilai eksak $\csc(\pi/4), \csc(\pi/2), \csc(5\pi/6), \csc(7\pi/6), \csc(3\pi/2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi fungsi riil untuk keperluan grafik; identitas Pythagoras $\csc^2 x = 1 + \cot^2 x$ dibahas pada Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada fungsi sinus dari Buku 06 dan menjadi fondasi bagi seluruh Bab 9&ndash;10.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar pasangan resiprokal sehingga menganggap kosekan adalah $1/\cos x$ karena awalan 'ko-' yang sama dengan kosinus.</p>
  </details>

  <details>
  <summary><h3>B. Kisaran terpisah dan ketiadaan titik nol standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kesamaan struktur kisaran kosekan dengan sekan, yaitu $(-\infty, -1] \cup [1, +\infty)$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa karena $|\sin x| \le 1$, keluaran kosekan tak pernah berada di antara $-1$ dan $1$, sehingga kurva standar $y = \csc x$ tidak pernah memotong sumbu-$x$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisaran: $R_{\csc} = (-\infty, -1] \cup [1, +\infty)$, atau $|\csc x| \ge 1$ untuk seluruh $x \in D_{\csc}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi nilai mungkin: cek apakah $|y_0| \ge 1$. Jika iya, ada solusi $x$ dengan $\sin x = 1/y_0$; jika $|y_0| \lt 1$, maka tidak ada solusi riil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persamaan $\csc x = 3$ memiliki solusi di $(0, \pi)$ karena $\sin x = 1/3$ valid; persamaan $\csc x = 0{,}5$ tidak memiliki solusi riil. Latihan: klasifikasikan apakah nilai $-5, -1, 0, 0{,}8, \sqrt{2}$ masuk dalam kisaran kosekan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi kosekan tanpa pergeseran vertikal; kondisi potong sumbu-$x$ setelah digeser dibahas di Bab 10.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan struktur pita kosong yang paralel dengan Bab 7.B untuk fungsi sekan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka karena $\sin(0) = 0$ maka $\csc(0)$ juga sama dengan $0$; pada kenyataannya $x = 0$ adalah asimtot tegak.</p>
  </details>

  <details>
  <summary><h3>C. Asimtot tegak di kelipatan pi dan limit sepihak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan lokasi seluruh asimtot tegak kosekan yang berimpit dengan asimtot tegak kotangen.</p>

  <h4>Poin bahasan</h4>
  <p>Menganalisis limit sepihak $\lim_{x \to 0^+} \csc x = +\infty$, $\lim_{x \to 0^-} \csc x = -\infty$, $\lim_{x \to \pi^-} \csc x = +\infty$, dan $\lim_{x \to \pi^+} \csc x = -\infty$ [S4][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan asimtot tegak: $x = k\pi$, $k \in \mathbb{Z}$. Cabang $(0, \pi)$ terbuka ke atas menuju $+\infty$; cabang $(\pi, 2\pi)$ terbuka ke bawah menuju $-\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji limit sepihak: tentukan tanda $\sin x$ pada selang kecil di kiri/kanan $k\pi$, lalu simpulkan $+\infty$ jika sinus positif kecil atau $-\infty$ jika sinus negatif kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $x = 0{,}01$, $\sin(0{,}01) \approx +0{,}0100 \Rightarrow \csc(0{,}01) \approx +100{,}0$. Di $x = -0{,}01$, $\sin(-0{,}01) \approx -0{,}0100 \Rightarrow \csc(-0{,}01) \approx -100{,}0$. Latihan: lakukan uji serupa di sekitar $x = \pi$ menggunakan $x = 3{,}14$ dan $x = 3{,}15$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan memakai angka desimal lokal dan tanda sinus; bukti formal limit sepihak berada di mata kuliah Kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan kesamaan domain antara $\csc x$ dan $\cot x$ (Bab 5.B) yang sama-sama berpenyebut $\sin x$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar cabang di kanan $x = 0$ dan di kiri $x = 0$ sama-sama naik ke $+\infty$, melanggar sifat perubahan tanda sinus di $x = 0$.</p>
  </details>

  <details>
  <summary><h3>D. Simetri ganjil dan titik ekstrem lokal kosekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kosekan merupakan fungsi ganjil berperiode fundamental $2\pi$ dan memetakan semua titik minimum/maksimum lokalnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan $\csc(-x) = 1/\sin(-x) = -\csc x$ serta melacak titik minimum lokal di $(\pi/2 + 2k\pi, 1)$ dan titik maksimum lokal di $(3\pi/2 + 2k\pi, -1)$ [S2][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri ganjil: $\csc(-x) = -\csc x$. Periode fundamental: $T_{\csc} = 2\pi$. Titik ekstrem lokal: $(2k\pi + \pi/2, 1)$ dan $(2k\pi + 3\pi/2, -1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi titik ke titik: karena $\sin(x)$ maksimum bernilai $1$ di $x = \pi/2$, maka kebalikannya $1/\sin(x)$ mencapai minimum lokal bernilai $1$ di titik yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\csc(-\pi/2) = -1 = -\csc(\pi/2)$ dan $\csc(-\pi/6) = -2 = -\csc(\pi/6)$. Latihan: tentukan semua titik ekstrem lokal $y = \csc x$ pada interval $[-2\pi, 2\pi]$ dan klasifikasikan jenisnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga kejelasan istilah bahwa $(\pi/2, 1)$ adalah minimum lokal (bukan minimum global karena cabang bawah mencapai $-\infty$).</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan secara tajam simetri ganjil kosekan terhadap titik asal $(0,0)$ dengan simetri genap sekan terhadap sumbu-$y$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut nilai $y = 1$ sebagai 'nilai maksimum' fungsi kosekan karena terbawa fakta bahwa $1$ adalah nilai maksimum sinus.</p>
  </details>

  <details>
  <summary><h3>E. Konstruksi dua cabang penuh pada interval (0, 2 pi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan sketsa utuh $y = \csc x$ dari panduan gelombang sinus pada satu periode penuh $(0, 2\pi)$.</p>

  <h4>Poin bahasan</h4>
  <p>Menempatkan asimtot di $x = 0, \pi, 2\pi$, cabang atas melewati $(\pi/6, 2), (\pi/2, 1), (5\pi/6, 2)$, serta cabang bawah melewati $(7\pi/6, -2), (3\pi/2, -1), (11\pi/6, -2)$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval satu periode bersih: $(0, 2\pi)$, terdiri atas satu cabang terbuka atas pada $(0, \pi)$ dan satu cabang terbuka bawah pada $(\pi, 2\pi)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa: (1) gambar tipis satu gelombang penuh $y = \sin x$ pada $[0, 2\pi]$; (2) tarik asimtot di $0, \pi, 2\pi$; (3) tandai titik balik $(\pi/2, 1)$, $(3\pi/2, -1)$, dan empat titik bantu pada ordinat $\pm 2$; (4) gambar dua cabang U halus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berbeda dari sekan yang membelah cabang di sumbu-$y$ pada $[0, 2\pi]$, interval $[0, 2\pi]$ menampilkan tepat dua cabang kosekan utuh tanpa terpotong tepi. Latihan: salin pola cabang untuk interval $[-2\pi, 0]$ dan periksa kesimetrian putar terhadap titik asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Sketsa khusus kosekan murni; penambahan transformasi parameter $a, b, c, d$ dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perbandingan struktural antara kosekan dan sekan pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik sumbu-$y$ ($x=0$) seolah-olah grafik melewatinya di $(0,0)$, alih-alih memberi ruang garis asimtot tegak di sepanjang sumbu-$y$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Transformasi Umum Fungsi Kosekan dan Perbandingan dengan Sekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi keluarga empat fungsi dengan menguasai $y = a\csc(b(x-c))+d$, merumuskan pergeseran fase yang menghubungkan sekan dan kosekan, serta melatih pemilihan bentuk model paling sederhana [S1][S2].</p>

  <details>
  <summary><h3>A. Kurva panduan sinus untuk kosekan tertransformasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan $y_{\text{p}} = a\sin(b(x-c))+d$ sebagai cetakan cepat untuk memetakan asimtot, pita kosong, dan titik balik kosekan umum.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa seluruh titik potong kurva panduan sinus dengan garis tengah $y = d$ menjadi asimtot tegak kosekan, sedangkan semua puncak/lembah menjadi titik sentuh cabang U [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva panduan: $y_{\text{p}}(x) = a\sin(b(x - c)) + d$. Periode: $T = \dfrac{2\pi}{|b|}$. Asimtot tegak: $b(x - c) = k\pi \iff x = c + \dfrac{k\pi}{b}$ ($b \gt 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: (1) jika $b \lt 0$, keluarkan minus via sifat ganjil $\csc(-u) = -\csc u$; (2) plot lima titik kunci panduan sinus pada $[c, c+T]$; (3) tarik asimtot di $x = c, c+T/2, c+T$; (4) tarik cabang U dari puncak/lembah panduan menjauhi garis tengah $y = d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = 2\csc(x - \pi/3) - 1$, $T = 2\pi$, garis tengah $y = -1$, pita kosong $(-3, 1)$. Asimtot pada $x = \pi/3, 4\pi/3, 7\pi/3$. Cabang atas memuncak bawah di $(5\pi/6, 1)$ dan cabang bawah memuncak atas di $(11\pi/6, -3)$. Latihan: petakan satu periode penuh $y = -3\csc(2x) + 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyusunan grafik dari persamaan; rekonstruksi balik dari gambar ke persamaan dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Memaralelkan metode Bab 8.A pada basis sinus dari Buku 06.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memindahkan tanda negatif dari argumen $\csc(-2x)$ ke depan koefisien $a$, berbeda dari sekan yang membuang tanda negatif tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Perubahan pita kosong dan penanganan tanda negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis posisi pita kosong $(d - |a|, d + |a|)$ terhadap sumbu-$x$ dan efek pantulan saat $a \lt 0$ atau $b \lt 0$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa saat $|d| \ge |a|$ grafik menyentuh atau memotong sumbu-$x$, serta membedakan kasus $a\lt 0, b\gt 0$ dengan $a\gt 0, b\lt 0$ yang menghasilkan grafik identik karena $\csc$ ganjil [S3][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kisaran: $(-\infty, d - |a|] \cup [d + |a|, +\infty)$. Sifat tanda: $\csc(-u) = -\csc(u)$, sehingga $(-a)\csc(-u) = +a\csc(u)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda kombinasi: hitung produk $\text{sgn}(a)\cdot\text{sgn}(b)$. Bila positif, cabang pertama di kanan $x = c$ membuka ke atas; bila negatif, membuka ke bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = -2\csc(-x) + 4 = 2\csc(x) + 4$, pita kosong adalah $(2, 6)$, sehingga seluruh cabang atas berada di $y \ge 6$ dan cabang bawah di $y \le 2$. Cabang bawah memotong sumbu-$x$ dua kali setiap periode (di mana $\sin x = -1/2$, yakni $x = 7\pi/6$ dan $11\pi/6$). Latihan: uji arah cabang di $(0, \pi/2)$ untuk $y = -\csc(-2x) - 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung solusi umum titik potong sumbu-$x$ untuk sudut non-istimewa; fokus pada eksistensi potong dari posisi pita kosong terhadap garis $y = 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan analisis tanda parameter ganda yang membedakan kosekan (ganjil) dari sekan (genap).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $(-a)\csc(-u) = -a\csc(u)$ akibat mengabaikan sifat ganjil kosekan.</p>
  </details>

  <details>
  <summary><h3>C. Relasi fase antara sekan dan kosekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa grafik sekan identik dengan grafik kosekan yang digeser $\pi/2$ ke kiri.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan $\sec x = 1/\cos x = 1/\sin(x + \pi/2) = \csc(x + \pi/2)$ dan sebaliknya $\csc x = \sec(x - \pi/2)$ [S2][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas fase: $\sec x = \csc\!\left(x + \dfrac{\pi}{2}\right)$ dan $\csc x = \sec\!\left(x - \dfrac{\pi}{2}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keselarasan titik balik: titik balik bawah sekan berada di $(0, 1)$; substitusi $x = 0$ ke $\csc(x + \pi/2)$ memberi $\csc(\pi/2) = 1$, cocok tepat. Uji asimtot: $x + \pi/2 = k\pi \Rightarrow x = -\pi/2 + k\pi$, cocok tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $y = 3\sec(2x)$ dapat ditulis ulang menjadi $y = 3\csc(2x + \pi/2) = 3\csc(2(x + \pi/4))$. Keduanya memiliki periode $\pi$ dan asimtot $x = \pi/4 + k\pi/2$. Latihan: tuliskan $y = -2\csc(x - \pi/6)$ dalam bentuk fungsi sekan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan identitas kofungsi untuk pemetaan pergeseran grafik; bukan pembahasan identitas jumlah sudut umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi paralelisme identitas fase yang telah dibuktikan untuk tangen-kotangen pada Bab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar arah pergeseran: menulis $\sec x = \csc(x - \pi/2)$ yang justru membalik cabang atas dan cabang bawah.</p>
  </details>

  <details>
  <summary><h3>D. Memilih bentuk sekan atau kosekan yang paling ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun panduan keputusan untuk memilih model tanpa pergeseran fase ($c = 0$) ketika membaca sebuah grafik resiprokal.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa asimtot di sumbu-$y$ mengarah ke model kosekan, sedangkan titik puncak/lembah lokal tepat di sumbu-$y$ mengarah ke model sekan [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan ringkas: sumbu-$y$ = asimtot $\Rightarrow$ pilih $a\csc(bx) + d$; sumbu-$y$ = titik ekstrem lokal $\Rightarrow$ pilih $a\sec(bx) + d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan: (1) amati garis $x = 0$; (2) jika titik potongnya terdefinisi sebagai ekstrem lokal, pakai $\sec$ dengan tanda $a$ sesuai arah bukaan cabang; (3) jika $x = 0$ asimtot, pakai $\csc$ dengan tanda $a$ sesuai arah bukaan cabang di kuadran kanan pertama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik memiliki titik balik $(0, -3)$, asimtot di $x = \pm\pi/2$, dan pita kosong $(-3, 5)$ dengan $d = 1$. Model paling ringkas adalah $y = -4\sec x + 1$. Latihan: pilih model paling ringkas untuk grafik berasimtot di $x = -\pi, 0, \pi$, pita kosong $(-2, 4)$, dan cabang terbuka ke atas di $(0, \pi)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika baik asimtot maupun ekstrem tidak berada di $x = 0$, kedua fungsi memerlukan pergeseran fase dan sama sahihnya selama konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menyiapkan alur berpikir praktis bagi rekonstruksi persamaan dari grafik di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih bentuk sekan dengan fase tambahan padahal asimtot sudah duduk rapi tepat di $x = 0$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan perbandingan titik sentuh dan asimtot berpasangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan grafik $y = \sec x$ dan $y = \csc x$ pada satu sistem koordinat untuk melihat keterkaitan fase dan titik potongnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menemukan titik potong $\sec x = \csc x$ saat $\sin x = \cos x$ di $x = \pi/4 + k\pi$ dengan ordinat $\pm\sqrt{2}$ [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong standar: $(\pi/4 + 2k\pi, \sqrt{2})$ dan $(5\pi/4 + 2k\pi, -\sqrt{2})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur overlay: (1) plot asimtot sekan ($\pm\pi/2, 3\pi/2$) dan asimtot kosekan ($0, \pi, 2\pi$) dengan gaya berbeda; (2) perhatikan bahwa asimtot satu fungsi tepat memotong titik ekstrem fungsi pasangannya; (3) tandai titik potong pada ordinat $\pm\sqrt{2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(0, \pi)$, titik balik $(\pi/2, 1)$ milik kosekan tepat dilalui asimtot tegak $x = \pi/2$ milik sekan, sedangkan kedua cabang atas berpotongan di $(\pi/4, \sqrt{2})$. Latihan: sketsakan $y = \sec x$ dan $y = \csc x$ pada $[0, 2\pi]$ dan hitung seluruh titik potongnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan persamaan campuran sekan-kosekan berkoefisien berbeda secara analitik; cukup pembacaan overlay dan kasus dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok pembahasan konstruksi empat fungsi (Bab 1&ndash;10) dan membuka bab kehati-hatian komputasi dan diagnostik (Bab 11&ndash;12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sekan dan kosekan berpotongan di ordinat $+1$ atau $-1$, padahal saat salah satu bernilai $\pm 1$ yang lainnya justru tak terdefinisi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Titik Tak Terdefinisi, Singularitas, dan Grafik Palsu Kalkulator</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih kewaspadaan terhadap perbedaan antara lubang diskontinuitas yang dapat dihilangkan dan asimtot tegak, serta mengungkap jebakan visual perangkat lunak grafik saat menyambung titik di seberang asimtot [S1][S6].</p>

  <details>
  <summary><h3>A. Membedakan lubang domain dan asimtot tegak sejati</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kriteria aljabar dan numerik untuk membedakan titik hilang dari asimtot vertikal sejati pada fungsi trigonometri.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan $f(x) = \tan x$ di $x = \pi/2$ (penyebut nol sementara pembilang $\neq 0$, asimtot sejati) dengan $g(x) = \sin x \cdot \cot x$ di $x = 0$ (pembilang dan penyebut sama-sama nol, lubang di $(0, 1)$) [S1][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimtot tegak: penyebut $\to 0$ dan pembilang $\to L \neq 0$. Lubang domain: faktor pembuat nol sama di pembilang dan penyebut sehingga limit kedua sisi bernilai hingga sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi di $x = a$: (1) substitusi langsung ke pembilang dan penyebut; (2) jika bentuknya $c/0$ ($c \neq 0$), simpulkan asimtot tegak; (3) jika bentuknya $0/0$, sederhanakan atau uji tabel nilai kiri-kanan untuk mendeteksi lubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $h(x) = \cos x \cdot \tan x$, meskipun secara aljabar menyederhana menjadi $\sin x$, titik $x = \pi/2$ tetap menjadi lubang di $(\pi/2, 1)$ karena $\tan(\pi/2)$ tak terdefinisi. Latihan: klasifikasikan titik $x = \pi$ pada $y = \csc x$ dan pada $y = \sin x \cdot \csc x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian limit formal $\lim_{x \to 0} \sin x/x = 1$ dialihkan ke buku Kalkulus; di sini cukup dipakai sebagai contoh kontras konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengecualian domain Bab 1.C dan Bab 5.A dengan interpretasi visual yang benar pada grafik rasional-trigonometri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik garis lurus menyambung melintasi $x = \pi/2$ pada grafik $y = \cos x \cdot \tan x$ tanpa menandai lingkaran kosong di $(\pi/2, 1)$.</p>
  </details>

  <details>
  <summary><h3>B. Asal mula garis sambung semu pada perangkat plotting</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kalkulator grafik lawas atau skrip plotting naif sering menggambar garis vertikal palsu di lokasi asimtot.</p>

  <h4>Poin bahasan</h4>
  <p>Menguraikan mode sambung-titik (*connected mode*) yang menghubungkan piksel $(x_i, +120)$ tepat di kiri asimtot dengan $(x_{i+1}, -120)$ tepat di kanan asimtot dengan segmen garis lurus curam [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan semu terjadi bila $|y_{i+1} - y_i|$ sangat besar dan berubah tanda di antara dua sampel grid berurutan $x_i, x_{i+1}$ yang mengapit asimtot $x^*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan di skrip/perangkat: (1) aktifkan mode titik (*dot mode*) untuk inspeksi awal; (2) bila memakai Python/Matplotlib, sisipkan `np.nan` di titik tempat $|\Delta y| \gt M$ atau $|\cos x| \lt \varepsilon$; (3) gambar garis putus-putus vertikal secara eksplisit di $x^*$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan langkah grid $\Delta x = 0{,}02$, sampel di sekitar $\pi/2 \approx 1{,}5708$ adalah $1{,}56$ ($\tan \approx 92{,}6$) dan $1{,}58$ ($\tan \approx -108{,}6$). Mode sambung-titik menarik garis curam sepanjang $201$ satuan yang menipu mata seolah-olah grafik bernilai $0$ di $\pi/2$. Latihan: jelaskan efek serupa pada grafik $y = \sec x$ di sekitar $x = 3\pi/2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma *adaptive sampling* tingkat lanjut; hanya fokus pada kewaspadaan pembaca terhadap keluaran alat grafik standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi audit skrip grafik otomatis pada Bab 19.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap garis vertikal tebal buatan kalkulator di $x = \pi/2$ sebagai bagian kurva fungsi tangen yang kontinu.</p>
  </details>

  <details>
  <summary><h3>C. Uji tabel nilai kiri dan kanan mendekati singularitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun protokol tabel enam baris di kiri dan kanan titik curiga untuk memverifikasi keberadaan serta tanda asimtot secara independen.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan barisan selisih $h = 0{,}1;\; 0{,}01;\; 0{,}001$ di kedua sisi titik $x^*$ guna mengamati pertumbuhan $|y|$ dan memastikan tanda $+\infty$ atau $-\infty$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan uji: $x_{\text{kiri}} = x^* - 10^{-k}$ dan $x_{\text{kanan}} = x^* + 10^{-k}$ untuk $k = 1, 2, 3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) pastikan mode sudut perangkat adalah radian; (2) hitung nilai fungsi pada keenam titik uji; (3) jika $|y|$ membesar kira-kira sepuluh kali lipat setiap $h$ dibagi sepuluh, asimtot tegak orde satu terkonfirmasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $y = \sec x$ di sekitar $x^* = \pi/2 \approx 1{,}57080$: pada $x^* - 0{,}1$, $\sec \approx +10{,}02$; pada $x^* - 0{,}01$, $\sec \approx +100{,}0$; pada $x^* + 0{,}01$, $\sec \approx -100{,}0$. Polanya membesar $10\times$ lipat. Latihan: buat tabel enam baris yang sama untuk $y = \csc x$ di sekitar $x^* = \pi$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya digunakan sebagai pemeriksaan numerik pendukung; konfirmasi pasti tetap mengacu pada nol penyebut aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi penting ketika membaca grafik dari sumber pihak ketiga atau perangkat komputasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah mode kalkulator dari derajat ke radian sehingga seluruh tabel uji di sekitar $1{,}57$ menghasilkan angka konstan mendekati $0{,}027$.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan domain kotangen dan satu per tangen pada perangkat lunak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan implikasi praktis ketika pengguna kalkulator memasukkan `1/tan(x)` untuk memplot $y = \cot x$.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan tabel evaluasi di $x = \pi/2$ dan $x = 3\pi/2$: `cos(x)/sin(x)` mengembalikan `0`, sedangkan `1/tan(x)` memunculkan *domain error* atau lonjakan angka *floating-point* palsu akibat $\pi/2$ yang terpotong [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi aman komputasi: gunakan `cos(x)/sin(x)` untuk $\cot x$, `1/cos(x)` untuk $\sec x$, dan `1/sin(x)` untuk $\csc x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi plot: jika perangkat grafik tidak menyediakan tombol `cot`, ketik `cos(x)/sin(x)` alih-alih `1/tan(x)` agar seluruh titik nol $x = \pi/2 + k\pi$ tergambar utuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di banyak mesin numerik biner, $\tan(\pi/2)$ dihitung sebagai $1{,}633 \times 10^{16}$ alih-alih tak terdefinisi, sehingga `1/tan(x)` menghasilkan angka nol semu ($6{,}12 \times 10^{-17}$) secara kebetulan, tetapi gagal jika sudut dimasukkan tepat $90^\circ$ pada mode derajat. Latihan: uji di kalkulator atau spreadsheet nilai `cos(x)/sin(x)` dan `1/tan(x)` untuk $x = 90^\circ$ dan $x = 270^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kesalahan pembulatan IEEE 754 hanya disinggung secukupnya sebagai konteks praktis bagi pembaca.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pembedaan analitik dari Bab 5.A ke praktik nyata di alat hitung harian.</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai keluaran angka sangat besar seperti `1.63e16` dari kalkulator sebagai nilai nyata $\tan(\pi/2)$.</p>
  </details>

  <details>
  <summary><h3>E. Validasi skala jendela plot terhadap periode fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi efek aliasing visual ketika jendela pengamatan terlalu lebar dibanding periode $T = \pi/|b|$ atau $T = 2\pi/|b|$.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa menampilkan terlalu banyak periode sekaligus (misalnya 30 cabang dalam satu layar sempit) memadatkan asimtot dan menghasilkan pola interferensi moire yang menyesatkan [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan jendela bersih: atur lebar sumbu-$x$ sekitar $2T$ hingga $4T$ dan resolusi grid $\Delta x \le T / 100$. Rentang sumbu-$y$ idealnya $[d - 4|a|, d + 4|a|]$ untuk $\tan/\cot$ atau $[d - 5|a|, d + 5|a|]$ untuk $\sec/\csc$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kalibrasi jendela: (1) hitung periode $T$ secara aljabar terlebih dahulu; (2) tetapkan `xmin = c - T` dan `xmax = c + 2*T`; (3) sesuaikan `ymin` dan `ymax` terhadap garis tengah $d$ dan faktor $|a|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $y = \tan(10x)$, $T = \pi/10 \approx 0{,}314$. Pada jendela bawaan $[-10, 10]$, akan tampil sekitar 64 cabang yang saling menumpuk menjadi blok warna padat. Dengan jendela $[-0{,}5, 0{,}5]$ dan $y \in [-5, 5]$, tiga cabang bersih tampak jelas. Latihan: rancang jendela ideal untuk $y = 3\sec(4x) - 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan jendela statis untuk keterbacaan visual; pemrosesan sinyal sampling Nyquist dibahas pada cabang Teknik Elektro.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok analisis singularitas Bab 11 sebelum mengkaji laju kenaikan dan kemiringan dekat asimtot pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan jendela bawaan $[-10, 10] \times [-10, 10]$ untuk semua fungsi tanpa menyesuaikan skala dengan periode $T$ dan faktor vertikal $|a|$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Perilaku Lokal, Kemiringan, dan Keterbatasan Dekat Asimtot</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggali seberapa cepat fungsi tangen, kotangen, sekan, dan kosekan tumbuh di dekat asimtot tegaknya, membandingkannya dengan fungsi rasional sederhana $1/h$, serta menguraikan batas pembacaan skala pada jendela terbatas [S1][S5].</p>

  <details>
  <summary><h3>A. Tabel numerik mendekati pi per dua dalam radian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati secara kuantitatif bagaimana perubahan sudut seperseribu radian menghasilkan lonjakan ratusan satuan pada $\tan x$ dan $\sec x$.</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun tabel perbandingan $\tan x$ dan $\sec x$ untuk $x = \pi/2 - h$ dengan $h \in \{0{,}2;\; 0{,}1;\; 0{,}05;\; 0{,}01;\; 0{,}001\}$ sehingga terlihat kemiripan pertumbuhannya [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan sudut pelengkap: jika $h = \pi/2 - x$ kecil positif, maka $\tan(\pi/2 - h) = \cot h$ dan $\sec(\pi/2 - h) = \csc h$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengamatan: (1) hitung $x = \pi/2 - h$ dengan ketelitian lima desimal; (2) evaluasi $\tan x$ dan $\sec x$; (3) hitung selisih $\sec x - \tan x$ untuk mengamati bahwa kedua kurva hampir berimpit di ketinggian ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $h = 0{,}1$, $\tan(\pi/2-h) \approx 9{,}967$ dan $\sec(\pi/2-h) \approx 10{,}017$ (selisih $0{,}050$). Pada $h = 0{,}01$, $\tan \approx 99{,}997$ dan $\sec \approx 100{,}002$ (selisih hanya $0{,}005$). Latihan: hitung nilai $\tan, \sec$, dan selisihnya untuk $h = 0{,}005$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan deret Laurent atau ekspansi Taylor penuh; kesamaan pertumbuhan dijelaskan melalui data numerik dan hubungan $1/h$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perilaku limit sepihak Bab 2.A dan 7.C dengan laju perubahan curam pada grafik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kurva $\sec x$ dan $\tan x$ berjarak konstan $1$ satuan di dekat asimtot karena keduanya bertemu di selisih mendekati $1$ pada $x=0$.</p>
  </details>

  <details>
  <summary><h3>B. Laju kenaikan ekstrem tanpa batas atas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan laju kenaikan $\tan x$ di sekitar titik nol ($x=0$) dibanding di dekat asimtot ($x \to \pi/2^-$).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung kemiringan tali busur (laju perubahan rata-rata) $\Delta y / \Delta x$ pada dua interval selebar $0{,}1$ radian: $[0, 0{,}1]$ dan $[1{,}4, 1{,}5]$ [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan rata-rata pada $[x_1, x_2]$: $m = \dfrac{f(x_2) - f(x_1)}{x_2 - x_1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) hitung nilai fungsi di kedua ujung interval; (2) bagi selisih ordinat oleh lebar interval $0{,}1$; (3) bandingkan rasio kedua kemiringan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $[0, 0{,}1]$, $\tan(0)=0$ dan $\tan(0{,}1) \approx 0{,}1003$, sehingga $m_1 \approx 1{,}003$. Pada $[1{,}4, 1{,}5]$, $\tan(1{,}4) \approx 5{,}798$ dan $\tan(1{,}5) \approx 14{,}101$, sehingga $m_2 \approx 83{,}03$ (lebih dari $82\times$ lebih curam!). Latihan: hitung laju perubahan rata-rata $\csc x$ pada $[\pi/2, \pi/2 + 0{,}1]$ dan pada $[0{,}1, 0{,}2]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Laju perubahan sesaat (turunan) merupakan materi Kalkulus; di sini cukup menggunakan tali busur pada interval pendek.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan dasar intuitif bagi analisis sensitivitas sudut pengukuran pada Bab 18.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cabang tangen berbentuk garis lurus bergradien konstan $1$ di seluruh $(0, \pi/2)$.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan pertumbuhan satu per h dengan tangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa asimtot tangen, kotangen, sekan, dan kosekan semuanya memiliki orde pertumbuhan kebalikan linear ($\sim 1/h$).</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan $\tan(\pi/2 - h)$ dengan $1/h$ pada $h = 0{,}1;\; 0{,}05;\; 0{,}01$ sehingga tampak selisihnya mengecil mendekati nol [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi orde pertama dekat asimtot: untuk $h \gt 0$ kecil, $\tan(\pi/2 - h) \approx \dfrac{1}{h}$, $\cot(h) \approx \dfrac{1}{h}$, $\sec(\pi/2 - h) \approx \dfrac{1}{h}$, dan $\csc(h) \approx \dfrac{1}{h}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: kalikan nilai fungsi di dekat asimtot dengan jarak $h$ dari asimtot; hasil kali $h \cdot f(x^* - h)$ akan konvergen mendekati $+1$ atau $-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $h = 0{,}1$, $h \cdot \tan(\pi/2 - h) \approx 0{,}9967$; pada $h = 0{,}01$, nilainya $\approx 0{,}99997$. Artinya saat berjarak $0{,}001$ rad dari asimtot, keempat fungsi sudah mendekati $\pm 1000$. Latihan: hitung produk $h \cdot \csc(h)$ untuk $h = 0{,}2;\; 0{,}1;\; 0{,}05$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan batas $\lim_{h\to 0} (\sin h)/h = 1$ secara analitik; fakta tersebut hanya digunakan sebagai pola perbandingan numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara seragam mengapa jarak mendatar antara kurva dan garis asimtot tampak sama tajamnya pada keempat fungsi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka laju menuju tak terhingga pada tangen lebih cepat seperti $e^{1/h}$ atau $1/h^2$ padahal ordnya sebanding dengan $1/h$.</p>
  </details>

  <details>
  <summary><h3>D. Simetri pantulan terhadap titik pusat dan garis asimtot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan simetri geometris internal setiap kurva untuk memotong beban perhitungan tabel titik menjadi separuh.</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan dua jenis simetri: simetri putar $180^\circ$ di titik tengah cabang $\tan/\cot$, dan simetri cermin terhadap garis vertikal melalui titik ekstrem lokal $\sec/\csc$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\tan$: $f(c + h) - d = -(f(c - h) - d)$. Pada $\sec$: $f(c + h) = f(c - h)$ (simetri terhadap garis $x = c$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hemat plot: untuk tangen, hitung nilai di separuh kanan cabang $(c, c + T/2)$ lalu putar $180^\circ$ ke kiri. Untuk sekan, hitung di separuh kanan cabang $(c, c + T/4)$ lalu cerminkan terhadap garis vertikal $x = c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada $y = \sec x$ sudah diketahui $\sec(\pi/4) = \sqrt{2} \approx 1{,}414$, maka simetri cermin di $x=0$ langsung memberi $\sec(-\pi/4) = \sqrt{2}$, dan anti-simetri terhadap $x=\pi/2$ memberi $\sec(3\pi/4) = -\sqrt{2}$. Latihan: gunakan simetri untuk melengkapi delapan titik cabang $y = \csc x$ dari dua titik di $(0, \pi/2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Simetri garis asimtot untuk $\sec$ dan $\csc$ merupakan simetri putar $180^\circ$ terhadap titik potong $(x^*, d)$, bukan simetri cermin!</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat dan merapikan proses sketsa tangan pada seluruh latihan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencerminkan cabang $\sec x$ terhadap garis asimtot $x = \pi/2$ tanpa membalik tanda ke bawah, sehingga kedua cabang membuka ke atas.</p>
  </details>

  <details>
  <summary><h3>E. Batas jendela pengamatan dan kesalahan pembacaan skala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari bahwa tidak ada gambar grafik pada kertas atau layar yang dapat membuktikan asimtot secara mutlak tanpa persamaan.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan dua ilusi visual: kurva yang tampak menempel tegak lurus dengan sumbu-$y$ akibat rasio aspek tinggi, serta ujung cabang yang terlihat berhenti pada tinggi maksimum jendela $y_{\max}$ [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek rasio aspek: jika lebar sumbu-$x$ dibuat terlalu besar relatif terhadap sumbu-$y$, kemiringan $1$ tampak datar; sebaliknya bila sumbu-$y$ diperlebar, kurva tampak 'menyentuh' asimtot terlalu cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan skala: (1) selalu baca label angka pada kedua sumbu sebelum menilai kecuraman; (2) periksa tanda panah pada ujung kurva yang menandakan kelanjutan menuju $\pm\infty$; (3) konfirmasi apakah garis putus-putus benar asimtot dari rumus aljabarnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik $y = \tan x$ pada $[-1{,}5, 1{,}5] \times [-100, 100]$ tampak hampir datar di sepanjang $[-1, 1]$ lalu patah vertikal tajam di dekat ujung, menyerupai huruf S kaku. Pada $[-1{,}5, 1{,}5] \times [-5, 5]$, kelengkungan halus titik kuarter $(\pm\pi/4, \pm 1)$ terlihat proporsional. Latihan: evaluasilah keuntungan dan kerugian plot $y = 2\sec x$ pada $y \in [-20, 20]$ dibanding $y \in [-6, 6]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas keterbatasan visualisasi 2D fungsi satu peubah; bukan topik teori grafika komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis perilaku lokal sebelum memasuki keterampilan kebalikan: membaca grafik untuk menulis persamaan (Bab 13&ndash;14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dari layar yang terpotong di $y = 10$ bahwa nilai maksimum fungsi tangen adalah $10$ atau kurva berhenti pada suatu titik ujung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Menyusun Persamaan dari Grafik Tangen dan Kotangen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membalik arah kerja dari gambar menuju simbol aljabar: pembaca mengekstrak periode $T$, garis tengah $d$, faktor $|a|$, arah kemonotonan, serta fase $c$ untuk menyusun persamaan $y = a\tan(b(x-c))+d$ atau $a\cot(b(x-c))+d$ [S1][S2].</p>

  <details>
  <summary><h3>A. Menentukan periode T dari jarak antar-asimtot berurutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca nilai periode $T$ dan menghitung $b = \pi/T$ langsung dari posisi dua asimtot tegak yang berdekatan.</p>

  <h4>Poin bahasan</h4>
  <p>Menekankan bahwa pada tangen dan kotangen, satu periode penuh selalu tepat sama dengan jarak mendatar antara dua asimtot berurutan $x_2 - x_1$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus ekstraksi: $T = x_2 - x_1$, lalu $b = \dfrac{\pi}{T} \gt 0$. Bila diketahui $n$ selang cabang di antara asimtot $x_0$ dan $x_n$, maka $T = \dfrac{x_n - x_0}{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan: (1) identifikasi dua asimtot berurutan yang angkanya paling jelas terbaca (misal kelipatan $\pi$ atau bilangan bulat); (2) hitung selisih $T = x_2 - x_1$; (3) hitung $b = \pi/T$ dan sederhanakan pecahan $\pi$-nya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah grafik tangen memiliki asimtot berurutan di $x = -\pi/6$ dan $x = \pi/3$. Maka $T = \pi/3 - (-\pi/6) = \pi/2$, sehingga $b = \pi / (\pi/2) = 2$. Latihan: tentukan $T$ dan $b$ jika empat asimtot berurutan berada di $x = -3, -1, 1, 3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk keluarga tangen dan kotangen; pada sekan dan kosekan (Bab 14), jarak dua asimtot hanyalah setengah periode ($T/2$).</p>

  <h4>Keterkaitan</h4>
  <p>Langkah pertama wajib sebelum mencari $d$, $|a|$, dan $c$ pada subbab 13.B&ndash;13.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $b = 2\pi / T$ karena terbawa rumus periode sinus/kosinus sehingga frekuensi cabang menjadi dua kali lebih rapat.</p>
  </details>

  <details>
  <summary><h3>B. Mencari garis tengah d dari titik belok dan kuarter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan konstanta pergeseran vertikal $d$ dari ordinat titik tengah cabang atau rata-rata dua titik kuarter yang simetris.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa garis tengah selalu membagi setiap cabang secara simetris putar dan melewati titik tepat di tengah dua asimtot berurutan [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $x_0 = (x_1 + x_2)/2$ adalah absis tengah cabang, maka $d = y(x_0)$. Pemeriksaan silang memakai titik kuarter: $d = \dfrac{y(x_0 - T/4) + y(x_0 + T/4)}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) hitung absis tengah $x_0$ di antara dua asimtot; (2) baca ordinat grafik di $x_0$; (3) konfirmasi dengan merata-ratakan tinggi dua titik kuarter di kiri dan kanan $x_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada cabang di antara asimtot $x = 0$ dan $x = 4$, titik tengah $x_0 = 2$ memiliki ordinat $y = -3$; titik kuarter $(1, -1)$ dan $(3, -5)$ memberi rata-rata $(-1 + (-5))/2 = -3$. Maka $d = -3$. Latihan: tentukan $d$ bila titik tengah cabang berada di $(3\pi/4, 2{,}5)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak bergantung pada apakah kurva dimodelkan dengan tangen atau kotangen; nilai $d$ selalu identik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan garis rujukan vertikal untuk mengukur $|a|$ pada subbab 13.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca titik potong sumbu-$x$ sebagai nilai $d$ meskipun secara visual titik pusat lengkungan cabang jelas berada di atas atau di bawah sumbu-$x$.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung mutlak a dari simpangan titik kuarter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besar faktor regangan vertikal $|a|$ secara akurat melalui titik seperempat periode dari pusat cabang.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa jarak vertikal dari garis tengah $y = d$ ke titik kuarter pada $x_0 \pm T/4$ selalu tepat bernilai $|a|$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus besar faktor regangan: $|a| = |y(x_0 + T/4) - d| = |y(x_0 - T/4) - d|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengukuran: (1) hitung jarak seperempat periode $T/4$; (2) baca ordinat titik pada $x = x_0 + T/4$; (3) hitung selisih mutlaknya terhadap $d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari data subbab 13.B ($x_0 = 2, T = 4, d = -3$), titik kuarter kanan adalah $(3, -5)$. Maka $|a| = |-5 - (-3)| = |-2| = 2$. Latihan: jika $T = \pi$, $x_0 = \pi/2$, $d = 1$, dan grafik melalui $(\pi/4, 5)$, hitung nilai $|a|$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika titik kuarter tidak diberi label eksplisit, gunakan titik lain $(x_p, y_p)$ yang diketahui lalu pecahkan $|a| = |y_p - d| / |\tan(b(x_p - c))|$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi besaran angka sebelum menentukan tanda positif/negatif $a$ di subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur jarak vertikal pada sembarang titik acak lalu menganggapnya sebagai $|a|$ tanpa memastikan jarak mendatarnya tepat $T/4$ dari titik pusat.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan tanda a dari arah naik atau turun cabang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tanda koefisien $a$ sesuai orientasi cabang dan jenis fungsi yang dipilih (tangen atau kotangen).</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan tabel keputusan 2x2: cabang naik memberi $a \gt 0$ untuk tangen dan $a \lt 0$ untuk kotangen; cabang turun memberi $a \lt 0$ untuk tangen dan $a \gt 0$ untuk kotangen [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tanda ($b \gt 0$): Naik $\Rightarrow (\tan: a \gt 0,\; \cot: a \lt 0)$. Turun $\Rightarrow (\tan: a \lt 0,\; \cot: a \gt 0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penetapan tanda: (1) amati arah kurva dari kiri ke kanan di dalam satu cabang; (2) cocokkan dengan pilihan fungsi (tangen atau kotangen); (3) sematkan tanda $+$ atau $-$ pada nilai $|a|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melanjutkan subbab 13.B&ndash;C ($x_0 = 2$, titik $(1, -1)$ ke $(3, -5)$), cabang jelas turun. Jika memakai tangen, pilih $a = -2$; jika memakai kotangen, pilih $a = +2$. Latihan: tentukan tanda $a$ untuk cabang naik bila diminta menulis persamaan dalam bentuk kotangen.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu gunakan konvensi $b \gt 0$ agar tanda arah tidak bertabrakan dengan pencerminan horizontal.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan hasil subbab 13.A&ndash;C menuju penetapan fase akhir di subbab 13.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tanda $a \gt 0$ untuk cabang turun karena tertukar dengan aturan arah grafik tangen standar.</p>
  </details>

  <details>
  <summary><h3>E. Ketidakunikan pergeseran fase c akibat periodisitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa satu grafik yang sama dapat memiliki tak hingga banyaknya persamaan yang sama benarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa menggeser $c$ sejauh kelipatan bulat periode $kT$ menghasilkan himpunan titik identik, dan memberikan contoh penulisan model $\tan$ maupun $\cot$ yang ekuivalen [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tangen: $c$ adalah absis salah satu titik tengah cabang ($x_0 + kT$). Untuk kotangen: $c$ adalah absis salah satu asimtot tegak ($x_{\text{asimtot}} + kT$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji balik wajib: substitusi dua titik berbeda (satu titik tengah atau asimtot dan satu titik kuarter) ke persamaan final untuk memastikan nilai ordinatnya cocok tepat dengan grafik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk data subbab 13.A&ndash;D (asimtot $x = 0, 4$, pusat $(2, -3)$, turun, $|a|=2, b=\pi/4$): model kotangen paling ringkas ($c=0$) adalah $y = 2\cot(\frac{\pi}{4}x) - 3$. Model tangen ekuivalen ($c=2$) adalah $y = -2\tan(\frac{\pi}{4}(x - 2)) - 3$. Uji $x=1$: $2\cot(\pi/4)-3 = -1$ dan $-2\tan(-\pi/4)-3 = -1$. Keduanya sahih! Latihan: tulis dua persamaan ekuivalen (satu $\tan$, satu $\cot$) untuk grafik berasimtot $x = -\pi/2, \pi/2$, pusat $(0, 4)$, naik melalui $(\pi/4, 7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan fase terkecil $|c|$ sebagai bentuk kanonik yang paling rapi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup metode rekonstruksi pasangan $\tan/\cot$ sebelum menerapkan prinsip serupa pada pasangan $\sec/\csc$ di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jawaban siswa salah hanya karena memilih asimtot $x = 4$ ($c = 4$) sementara kunci jawaban memakai $x = 0$ ($c = 0$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Menyusun Persamaan dari Grafik Sekan dan Kosekan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu rekonstruksi persamaan $y = a\sec(b(x-c))+d$ atau $y = a\csc(b(x-c))+d$ dari grafik cabang U melalui pengukuran pita kosong, periode dua-cabang, dan rekonstruksi kurva panduan sinus/kosinus [S1][S3].</p>

  <details>
  <summary><h3>A. Membaca garis tengah d dan mutlak a dari pita kosong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak dua parameter vertikal sekaligus dari ordinat titik minimum cabang atas ($M$) dan titik maksimum cabang bawah ($m$).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan rumus titik tengah dan setengah lebar pita kosong dari pasangan $M = d + |a|$ dan $m = d - |a|$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Misal $M$ = ordinat ujung terendah cabang atas, $m$ = ordinat ujung tertinggi cabang bawah. Maka $d = \dfrac{M + m}{2}$ dan $|a| = \dfrac{M - m}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) pastikan tidak ada cabang yang tergeser tak simetris; (2) baca $M$ dan $m$ dengan teliti; (3) hitung rata-rata untuk $d$ dan setengah selisih untuk $|a|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah grafik resiprokal memiliki cabang atas dengan puncak bawah di $y = 5$ ($M = 5$) dan cabang bawah dengan puncak atas di $y = -1$ ($m = -1$). Maka $d = (5 + (-1))/2 = 2$ dan $|a| = (5 - (-1))/2 = 3$. Pita kosongnya adalah $(-1, 5)$. Latihan: cari $d$ dan $|a|$ bila $M = 1$ dan $m = -7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dari tangen/kotangen, parameter $|a|$ di sini benar-benar setara dengan amplitudo kurva panduan sinus/kosinusnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama bagi seluruh proses ekstraksi fungsi sekan/kosekan di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus sehingga menulis $|a| = (M + m)/2$ atau lupa membagi selisih $M - m$ oleh $2$.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan periode T dari jarak dua cabang searah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan periode fundamental $T$ dan frekuensi sudut $b = 2\pi/T$ tanpa terjebak pada jarak setengah periode.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan tiga cara membaca periode: jarak dua puncak cabang atas berurutan ($T$), jarak dua asimtot berurutan dikali dua ($2\Delta x_{\text{asimtot}}$), atau jarak tiga asimtot berturut-turut ($x_3 - x_1$) [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Periode: $T = x_{\text{atas},2} - x_{\text{atas},1} = 2(x_{\text{asimtot},2} - x_{\text{asimtot},1})$, lalu $b = \dfrac{2\pi}{T}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca silang: ukur $T$ memakai jarak antar-ekstrem sejenis dan pastikan tepat dua kali jarak antara dua asimtot yang bersebelahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika asimtot berurutan terletak di $x = \pi/4$ dan $x = 3\pi/4$, maka jarak antar-asimtot adalah $\pi/2$. Sehingga periode $T = 2(\pi/2) = \pi$ dan $b = 2\pi/\pi = 2$. Latihan: hitung $T$ dan $b$ jika cabang bawah memiliki puncak atas berurutan di $x = -2$ dan $x = 6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu pastikan asimtot yang diukur benar-benar berurutan, bukan melompati satu asimtot di antaranya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi parameter $b$ agar kurva panduan dapat digambar langsung pada subbab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai jarak antar-asimtot sebagai periode $T$, sehingga koefisien $b$ yang diperoleh tepat dua kali lebih besar.</p>
  </details>

  <details>
  <summary><h3>C. Merekonstruksi kurva panduan sinus atau kosinus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyambungkan titik-titik ekstrem cabang atas/bawah dengan titik potong asimtot pada garis tengah $y = d$ untuk mengungkap gelombang tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <p>Memvisualisasikan gelombang $y_{\text{p}}(x)$ yang menyinggung setiap cabang U di titik ekstremnya dan memotong garis tengah $y = d$ tepat di setiap asimtot [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima titik satu periode kurva panduan: titik $(x, d)$ pada asimtot, $(x, d + |a|)$ pada ujung cabang atas, dan $(x, d - |a|)$ pada ujung cabang bawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa balik: (1) gambar garis tengah putus-putus $y = d$; (2) tandai perpotongan setiap asimtot dengan garis $y = d$; (3) hubungkan titik-titik tersebut secara bergelombang mulus melewati semua titik ekstrem cabang atas dan bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari data $d = 2, |a| = 3, T = \pi$ dengan asimtot di $x = \pi/4, 3\pi/4, 5\pi/4$, puncak bawah cabang atas di $(\pi/2, 5)$ dan puncak atas cabang bawah di $(\pi, -1)$, kurva panduan melewati $(\pi/4, 2) \to (\pi/2, 5) \to (3\pi/4, 2) \to (\pi, -1) \to (5\pi/4, 2)$. Itu adalah satu gelombang sinus positif yang mulai di $c = \pi/4$. Latihan: rekonstruksi kurva panduan dari grafik dengan asimtot $x = -\pi, 0, \pi$ dan cabang bawah di $(-\pi/2, -2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik rekonstruksi ini hanya mengandalkan pola geometri gelombang sinus/kosinus dari Buku 06 tanpa perhitungan invers.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan visual paling andal untuk menentukan model sekan vs kosekan dan tanda $a$ di subbab 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan titik puncak ke lembah secara lurus zig-zag alih-alih mengenali pergeseran fase sinus/kosinus dari garis tengah.</p>
  </details>

  <details>
  <summary><h3>D. Memilih model sekan atau kosekan dan tanda a</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah kurva panduan hasil rekonstruksi menjadi persamaan akhir yang paling sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan empat pilihan dasar: mulai di puncak atas ($+a\sec$), mulai di lembah bawah ($-a\sec$), mulai naik dari garis tengah ($+a\csc$), atau mulai turun dari garis tengah ($-a\csc$) [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola fase standar ($b \gt 0$): $x = c$ adalah titik puncak atas $\Rightarrow +|a|\sec(b(x-c))+d$; titik lembah bawah $\Rightarrow -|a|\sec(b(x-c))+d$; asimtot naik panduan $\Rightarrow +|a|\csc(b(x-c))+d$; asimtot turun panduan $\Rightarrow -|a|\csc(b(x-c))+d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah keputusan: pilih titik acuan $x = c$ paling dekat dengan $x = 0$ (utamakan $c = 0$ bila tersedia), baca jenis titik kurva panduannya, lalu tetapkan jenis fungsi dan tanda $a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurva panduan subbab 14.C ($d=2, |a|=3, b=2$), titik paling dekat nol bisa dipilih asimtot $c = \pi/4$ (naik $\Rightarrow y = 3\csc(2(x - \pi/4)) + 2$) atau puncak atas $c = \pi/2$ ($y = 3\sec(2(x - \pi/2)) + 2$). Keduanya identik! Uji: $3\sec(2x-\pi)+2 = -3\sec(2x)+2$ bahkan tanpa fase ($c=0$)! Latihan: tuliskan versi $c = 0$ jika titik $(0, -1)$ adalah puncak atas cabang bawah pada contoh tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Mendorong kejelian memilih $c = 0$ dengan tanda $a$ negatif bila tersedia, karena lebih ringkas daripada pergeseran fase.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke langkah uji balik menyeluruh pada subbab 14.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif $a$ saat kurva dimulai dari lembah bawah ($c=0$) sehingga menulis $+|a|\sec(bx)+d$.</p>
  </details>

  <details>
  <summary><h3>E. Protokol uji balik titik sampel dan asimtot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan persamaan rekonstruksi bebas dari kesalahan hitung tanda, faktor 2 pada periode, maupun arah fase.</p>

  <h4>Poin bahasan</h4>
  <p>Melakukan tiga pengujian independen: substitusi satu titik ekstrem lokal, substitusi satu lokasi asimtot (memastikan penyebut nol), dan substitusi satu titik bantu antara asimtot dan ekstrem [S3][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga uji wajib: (1) $f(x_{\text{eks}}) = y_{\text{eks}}$; (2) argumen di $x_{\text{asimtot}}$ memberi $\cos=0$ (untuk $\sec$) atau $\sin=0$ (untuk $\csc$); (3) titik bantu $x_b$ memberi $f(x_b) = d \pm 2|a|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: tulis ketiga substitusi secara berurutan; bila satu saja meleset, periksa ulang faktor $b = 2\pi/T$, lalu tanda $a$, lalu pergeseran fase $c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $y = -3\sec(2x) + 2$ dari subbab 14.D. (1) $x=\pi/2$: $-3\sec(\pi)+2 = -3(-1)+2 = 5$ (cocok dengan puncak bawah cabang atas). (2) $x=\pi/4$: $\cos(\pi/2)=0$ (cocok asimtot). (3) $x=\pi/3$: $-3\sec(2\pi/3)+2 = -3(-2)+2 = 8 = 2 + 2(3)$ (cocok). Latihan: uji balik persamaan $y = 4\csc(x + \pi/2) - 1$ terhadap titik $(0, 3)$, asimtot $x = \pi/2$, dan titik $(\pi/3, 7)$. </p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan aritmetika eksak pada sudut istimewa sebelum memeriksa nilai desimal dari grafik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok rekonstruksi persamaan (Bab 13&ndash;14) dan menyiapkan konsolidasi tabel kunci di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu titik ekstrem saja (yang bisa tetap cocok walaupun periode $T$ meleset dua kali lipat atau tanda $b$ terbalik).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Tabel Nilai Kunci, Pemetaan Kuadran, dan Pola Tanda</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengonsolidasikan seluruh nilai eksak $\tan, \cot, \sec, \csc$ pada satu putaran penuh, memetakan pola tanda kuadran, pemetaan sudut negatif maupun koterminal, serta menyusun tabel lima kolom untuk fungsi tertransformasi [S2][S5].</p>

  <details>
  <summary><h3>A. Tabel nilai eksak empat fungsi dari 0 hingga dua pi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan referensi terpadu nilai eksak dan simbol tak terdefinisi untuk seluruh 17 sudut istimewa dalam $[0, 2\pi]$.</p>

  <h4>Poin bahasan</h4>
  <p>Mengelompokkan sudut sumbu ($0, \pi/2, \pi, 3\pi/2, 2\pi$) dan sudut acuan $\pi/6, \pi/4, \pi/3$ di keempat kuadran agar keterkaitan resiprokal langsung tampak [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai dasar kuadran I: $\pi/6 \mapsto (\frac{\sqrt{3}}{3}, \sqrt{3}, \frac{2\sqrt{3}}{3}, 2)$; $\pi/4 \mapsto (1, 1, \sqrt{2}, \sqrt{2})$; $\pi/3 \mapsto (\sqrt{3}, \frac{\sqrt{3}}{3}, 2, \frac{2\sqrt{3}}{3})$ untuk $(\tan, \cot, \sec, \csc)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggunaan tabel: (1) pastikan penyebut sudut telah disederhanakan; (2) baca kolom fungsi yang tepat; (3) perhatikan bahwa pada sudut sumbu, selalu ada tepat dua fungsi bernilai $\pm 1$ atau $0$ dan dua fungsi lainnya tak terdefinisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/2$, $\tan$ dan $\sec$ tak terdefinisi (berpenyebut $\cos = 0$), sedangkan $\cot(\pi/2) = 0$ dan $\csc(\pi/2) = 1$. Pada $x = \pi$, $\cot$ dan $\csc$ tak terdefinisi, $\tan(\pi) = 0$, dan $\sec(\pi) = -1$. Latihan: salin dan isi baris lengkap untuk $x = 2\pi/3, 5\pi/4, 11\pi/6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila digunakan pada plotting skala kartesius, ubah bentuk akar ke desimal dua angka: $\sqrt{3}/3 \approx 0{,}58$, $\sqrt{2} \approx 1{,}41$, $\sqrt{3} \approx 1{,}73$, $2\sqrt{3}/3 \approx 1{,}15$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan tabel terpisah dari Bab 1.E, 5, 7, dan 9 menjadi satu rujukan cepat untuk semua latihan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Merasionalkan penyebut secara keliru sehingga menulis $\sec(\pi/6) = 2/\sqrt{3}$ sebagai $2\sqrt{3}$ alih-alih $2\sqrt{3}/3$.</p>
  </details>

  <details>
  <summary><h3>B. Distribusi tanda empat fungsi di empat kuadran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat dan menurunkan pola tanda positif-negatif $\tan, \cot, \sec, \csc$ langsung dari pasangan sinus dan kosinusnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa fungsi resiprokal selalu berbagi tanda persis sama dengan fungsi dasarnya: $\sec$ mengikuti $\cos$, $\csc$ mengikuti $\sin$, dan $\tan$ serta $\cot$ selalu bertanda sama di setiap kuadran [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola tanda: Kuadran I semua $(+)$; Kuadran II hanya $\csc (+)$; Kuadran III $\tan, \cot (+)$; Kuadran IV hanya $\sec (+)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek cepat sebelum memplot: identifikasi kuadran sudut $\theta$ (berdasarkan batas $0, \pi/2, \pi, 3\pi/2, 2\pi$) dan kunci tanda keluaran sebelum menghitung besarnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut $x = 4$ radian berada di antara $\pi \approx 3{,}14$ dan $3\pi/2 \approx 4{,}71$ (kuadran III). Maka tanpa kalkulator dipastikan $\tan(4) \gt 0$, $\cot(4) \gt 0$, $\sec(4) \lt 0$, dan $\csc(4) \lt 0$. Latihan: tentukan tanda keempat fungsi pada $x = 2$, $x = 5$, dan $x = -1$ radian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sudut di tepat sumbu karena di sana terdapat nilai nol atau tak terdefinisi yang tidak bertanda.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan tanda saat menafsirkan grafik sudut dalam bentuk desimal (radian murni tanpa simbol $\pi$).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sudut $x = 2$ berada di kuadran I karena angkanya kecil, padahal $2 \text{ rad} \gt \pi/2 \approx 1{,}57$ sehingga sudah di kuadran II.</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan sudut negatif dan sudut lebih dari dua pi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi sebarang sudut masukan besar maupun negatif ke dalam interval utama $[0, 2\pi)$ atau $(-\pi/2, \pi/2)$.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan sifat koterminal ($\pm 2k\pi$) untuk keempat fungsi, sifat periodik $\pi$ untuk $\tan/\cot$, serta paritas genap/ganjil untuk sudut negatif [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi: $\tan(x + k\pi) = \tan x$, $\cot(x + k\pi) = \cot x$; $\sec(x + 2k\pi) = \sec x$, $\csc(x + 2k\pi) = \csc x$. Paritas: $\sec(-x) = \sec x$, lainnya negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah reduksi: (1) bagi sudut oleh $T$ ($\pi$ atau $2\pi$) dan ambil sisanya di dalam interval dasar; (2) jika sudut awal negatif, gunakan aturan paritas atau tambahkan kelipatan $T$ hingga positif; (3) baca nilai dari tabel subbab 15.A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $\csc(-11\pi/6)$: tambahkan $2\pi = 12\pi/6$ menghasilkan $\csc(\pi/6) = 2$. Hitung $\tan(17\pi/4)$: kurangi $4\pi = 16\pi/4$ menghasilkan $\tan(\pi/4) = 1$. Latihan: reduksi dan evaluasi $\sec(13\pi/3)$, $\cot(-7\pi/4)$, dan $\tan(-19\pi/6)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk sudut yang sangat besar ($|x| \gt 1000$ rad), kalkulator dapat kehilangan presisi reduksi modulo $2\pi$; selalu lakukan reduksi eksak dalam pecahan $\pi$ terlebih dahulu.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas jangkauan tabel 15.A ke seluruh garis bilangan riil.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi sudut pada fungsi $\sec$ atau $\csc$ dengan $\pi$ (bukan $2\pi$) sehingga menghasilkan tanda yang terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Penyusunan tabel lima kolom untuk fungsi tertransformasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menstandarkan lembar kerja tabulasi agar setiap transformasi kompleks dapat dihitung rapi tanpa salah urutan operasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan lima kolom berurutan: $u$ (sudut acuan baku), $x$ (hasil invers dari $b(x-c) = u$), nilai dasar $f(u)$, nilai hasil $a\cdot f(u) + d$, dan keterangan (asimtot/ekstrem/kuarter) [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi balik koordinat: dari $u = b(x - c)$ diperoleh $x = c + \dfrac{u}{b}$. Kolom keluaran adalah $y = a \cdot f(u) + d$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah tabulasi: (1) isi kolom $u$ dengan 5&ndash;7 sudut dasar ($\tan$: $-\pi/2, -\pi/4, 0, \pi/4, \pi/2$; $\csc$: $0, \pi/6, \pi/2, 5\pi/6, \pi, \dots$); (2) hitung kolom $x$; (3) kalikan nilai dasar oleh $a$ lalu tambah $d$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $y = -2\tan(2x - \pi/2) + 3$, tulis $u = 2(x - \pi/4) \Rightarrow x = \pi/4 + u/2$. Pada $u = -\pi/4$, $x = \pi/8$, $f(u)=-1$, $y = -2(-1)+3 = 5$ (kuarter kiri). Pada $u = 0$, $x = \pi/4$, $y = 3$ (pusat). Latihan: buat tabel lima kolom lengkap untuk $y = 3\sec(x/2 + \pi/4) - 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengganti proses pemahaman visual; tabel ini berfungsi sebagai instrumen presisi saat menggambar manual atau memvalidasi grafik komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep transformasi Bab 3, 4, 6, 8, dan 10 ke dalam satu format kerja seragam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan $d$ sebelum mengalikan oleh $a$ saat mengisi kolom keluaran $y$.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi cepat pasangan nilai resiprokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi salah hitung tabel atau plot menggunakan sifat perkalian resiprokal dan batas nilai.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa $\tan x \cdot \cot x = 1$ (di luar kelipatan $\pi/2$), $\cos x \cdot \sec x = 1$, dan $\sin x \cdot \csc x = 1$, sekaligus memeriksa bahwa $|\sec x| \ge 1$ dan $|\csc x| \ge 1$ [S2][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji konsistensi: untuk sebarang titik pada fungsi standar, $|y_{\sec}| \ge 1$, $|y_{\csc}| \ge 1$, dan jika $\tan x$ bernilai besar maka $\cot x$ wajib sangat kecil dengan tanda identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit tabel: (1) pastikan tanda pasangan resiprokal identik; (2) kalikan nilai dasar berpasangan dan pastikan hasilnya $1{,}00$ (toleransi pembulatan $\pm 0{,}02$); (3) periksa batas pita kosong untuk sekan/kosekan tertransformasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tabel mencatat $\tan(x) = 1{,}73$ dan $\cot(x) = 0{,}58$, maka hasil kalinya $1{,}0034 \approx 1$ (valid). Bila tercatat $\sec(x) = 0{,}866$, pasti salah karena $\lt 1$ (itu nilai $\cos(\pi/6)$). Latihan: temukan dan perbaiki tiga kesalahan angka dalam tabel simulasi sudut $\pi/3, 3\pi/4, 7\pi/6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya digunakan sebagai cek kewajaran tabel nilai fungsi standar maupun bagian inti tertransformasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju Bab 16 yang membedah seluruh kesalahan umum grafik secara sistematis.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui cek batas $|y| \ge 1$ menjadi $|y - d| \ge |a|$ ketika memeriksa tabel fungsi tertransformasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dan Uji Diagnostik Grafik Non-Sinusoidal</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum pola kesalahan konseptual yang paling sering muncul saat menggambar maupun membaca grafik tangen, kotangen, sekan, dan kosekan, sekaligus menyajikan rubrik diagnostik lima langkah untuk mengaudit sketsa sendiri [S1][S2][S4].</p>

  <details>
  <summary><h3>A. Salah menyamakan periode tangen dengan dua pi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi penyebab dan dampak kesalahan pemakaian rumus $T = 2\pi/|b|$ pada fungsi tangen atau kotangen.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa kesalahan ini menggandakan jarak antar-asimtot dan menggabungkan dua cabang menjadi satu periode semu [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus benar: $T_{\tan, \cot} = \dfrac{\pi}{|b|}$; $T_{\sec, \csc} = \dfrac{2\pi}{|b|}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji deteksi: hitung berapa kali pola cabang identik berulang di dalam rentang panjang $2\pi$. Pada $\tan x$ harus ada $2$ cabang; pada $\sec x$ hanya ada $1$ pasangan cabang atas-bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = \tan(2x)$, jawaban salah $T = 2\pi/2 = \pi$ menempatkan asimtot di $\pm\pi/2$ sehingga melewatkan asimtot di $\pm\pi/4$. Substitusi $x = \pi/4$ ke $\tan(2x)$ memberi $\tan(\pi/2)$ (tak terdefinisi), membuktikan asimtot $\pi/4$ benar-benar ada! Latihan: periksa apakah $T = \pi/3$ milik $y = \cot(3x)$ atau $y = \csc(3x)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus khusus pada kekeliruan rumus periode; bukan pengulangan penurunan bukti periode di Bab 3.A.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali aturan periode Bab 3, 5, 7, dan 9 dalam format diagnosis kesalahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan satu rumus $T = 2\pi/|b|$ untuk keenam fungsi trigonometri tanpa memisahkan pasangan $\tan/\cot$.</p>
  </details>

  <details>
  <summary><h3>B. Menyebut faktor a sebagai amplitudo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan penggunaan istilah 'amplitudo' yang tidak terdefinisi pada fungsi dengan kisaran tak terbatas.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan secara tegas makna $|a|$ sebagai amplitudo hanya untuk fungsi sinusoidal ($\sin/\cos$ termasuk kurva panduan), faktor regangan vertikal untuk $\tan/\cot$, dan setengah lebar pita kosong untuk $\sec/\csc$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Istilah baku: $\sin/\cos$ $\Rightarrow$ amplitudo $= |a|$; $\tan/\cot$ $\Rightarrow$ faktor peregangan vertikal $= |a|$ (tanpa amplitudo); $\sec/\csc$ $\Rightarrow$ setengah lebar pita kosong $= |a|$ (tanpa amplitudo).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan naskah/jawaban: cari kata 'amplitudo' pada penjelasan $\tan, \cot, \sec, \csc$; ganti dengan istilah tepat dan nyatakan batas ketinggian titik kuarter atau pita kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pernyataan 'grafik $y = 4\tan x$ memiliki amplitudo $4$' salah karena $\tan x$ mencapai nilai $1000$ dan $-1000$. Pernyataan tepat adalah 'grafik $y = 4\tan x$ memiliki faktor peregangan vertikal $4$, dengan titik kuarter $(\pm\pi/4, \pm 4)$'. Latihan: perbaiki tiga kalimat definisi keliru mengenai $y = 3\sec(2x) - 1$ dan $y = -5\cot x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dalam konteks kurva panduan $\sec/\csc$, sahih menyebut 'amplitudo kurva panduan $y_{\text{p}} = 3\cos(2x)-1$ adalah $3$', asalkan jelas merujuk ke kurva panduan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat ketepatan istilah ilmiah sebagaimana ditekankan pada Bab 1.D, 4.A, dan 8.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'jangkauan $y = 3\sec x$ adalah $[-3, 3]$' karena menyamakan arti $a = 3$ dengan amplitudo gelombang.</p>
  </details>

  <details>
  <summary><h3>C. Keliru menempatkan titik potong sumbu x pada sekan dan kosekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki sketsa yang menarik cabang sekan atau kosekan menembus sumbu-$x$ secara tidak sah pada kasus tanpa pergeseran vertikal.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan fungsi standar ($d = 0$, tak pernah memotong sumbu-$x$) dari fungsi tergeser ($|d| \ge |a|$, memotong atau menyinggung sumbu-$x$) [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat eksistensi potong sumbu-$x$ pada $a\sec(bx)+d$ atau $a\csc(bx)+d$: $|d| \ge |a|$ (tepatnya $0 \notin (d-|a|, d+|a|)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: substitusi $y = 0$ ke persamaan $\sec(u) = -d/a$. Bila $|-d/a| \lt 1$, mustahil ada titik potong sumbu-$x$. Bila $|-d/a| \ge 1$, titik potong wajib digambar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = 2\sec x + 1$, didapat $\sec x = -1/2$. Karena $|-1/2| \lt 1$, grafik tidak memotong sumbu-$x$ (pita kosong $(-1, 3)$ mencakup garis $y = 0$). Sebaliknya, pada $y = \sec x - 2$, $\sec x = 2$ valid di $x = \pm\pi/3 + 2k\pi$. Latihan: tentukan tanpa menggambar apakah $y = 3\csc x - 3$ dan $y = 4\sec x + 2$ memotong sumbu-$x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian sudut eksak untuk semua nilai $d/a$ non-istimewa diserahkan ke Buku 09 dan Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti teori pita kosong Bab 7.B, 8.B, 9.B, dan 10.B ke bentuk uji diagnostik cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan secara mutlak bahwa 'semua grafik sekan dan kosekan tidak pernah memotong sumbu-$x$', mengabaikan efek pergeseran $d$.</p>
  </details>

  <details>
  <summary><h3>D. Tertukar arah cabang tangen dan kotangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah pembalikan orientasi naik-turun saat fungsi tangen/kotangen memiliki koefisien $a$ atau $b$ negatif.</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan ulang aturan tanda ganda: untuk $\tan(bx)$ dan $\cot(bx)$, tanda produk $\text{sgn}(a) \cdot \text{sgn}(b)$ sepenuhnya menentukan apakah cabang bergerak naik atau turun [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan cepat: untuk $a\tan(bx) + d$: naik jika $ab \gt 0$, turun jika $ab \lt 0$. Untuk $a\cot(bx) + d$: turun jika $ab \gt 0$, naik jika $ab \lt 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji dua titik: pilih dua nilai $x_1 \lt x_2$ berdekatan di dalam satu cabang yang sama (tidak mengapit asimtot), hitung $y_1$ dan $y_2$, dan pastikan gambar sesuai apakah $y_2 \gt y_1$ (naik) atau $y_2 \lt y_1$ (turun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y = -2\cot(-3x)$, diperoleh $ab = (-2)(-3) = +6 \gt 0$. Karena ini fungsi kotangen dengan $ab \gt 0$, setiap cabang wajib bergerak **turun**! Penyederhanaan: $-2(-\cot(3x)) = +2\cot(3x)$. Latihan: tentukan arah cabang (naik/turun) dari empat fungsi: $2\tan(-x)$, $-\tan(-4x)$, $-3\cot(x/2)$, dan $5\cot(-2x)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji dua titik hanya valid bila $x_1$ dan $x_2$ benar-benar berada pada satu cabang terbuka tanpa melompati asimtot di tengahnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan analisis tanda dari Bab 3.E, 4.B, 6.B, dan 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat tanda minus di depan $a$ lalu melupakan tanda minus koefisien $b$ di dalam tanda kurung.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik diagnostik lima langkah memeriksa sketsa pembaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan daftar periksa mandiri standar untuk menilai ketepatan sebuah grafik hasil gambar tangan atau cetakan.</p>

  <h4>Poin bahasan</h4>
  <p>Mengurutkan pemeriksaan dari elemen paling struktural (asimtot & periode) hingga paling rinci (kelengkungan ujung dan label sumbu) [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima pilar audit: (1) Domain & Asimtot; (2) Periode $T$; (3) Garis Tengah $d$ & Pita Kosong/Kuarter; (4) Arah Cabang/Bukaan; (5) Uji Dua Titik Eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur skor diagnostik: beri centang pada setiap pilar jika terbukti lewat hitungan. Jika satu pilar gagal (misal titik sampel meleset), perbaiki dari pilar yang lebih awal terlebih dahulu sebelum menggambar ulang kurva.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah sketsa $y = 2\csc(x) + 1$ memiliki asimtot benar ($0, \pi, 2\pi$), periode benar ($2\pi$), namun titik puncak bawah digambar di $(\pi/2, 2)$ alih-alih $(\pi/2, 3)$. Pilar 3 dan 5 gagal: lupa menjumlahkan $a+d = 2+1=3$. Latihan: gunakan rubrik lima langkah untuk mengaudit sebuah sketsa buatan sendiri dari $y = -\tan(2x - \pi/2) + 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rubrik ini memeriksa kebenaran matematis; aspek estetika warna dan tata letak cetak berada di luar bahasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat kontrol mutu terakhir sebelum pembaca mengerjakan paket latihan terstruktur di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menilai keindahan lengkungan garis sebelum memeriksa apakah posisi asimtot dan periodenya benar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terstruktur dan Variasi Soal Analitik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memuat bank latihan berjenjang untuk menguji penguasaan penuh terhadap seluruh materi Bab 1&ndash;16, mulai dari sketsa dasar hingga manipulasi parameter simbolik [S1][S2][S3].</p>

  <details>
  <summary><h3>A. Paket latihan dasar sketsa tangen dan kotangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kelancaran menyusun lima patokan dan menggambar minimal dua periode bersih untuk $\tan$ dan $\cot$ bertransformasi ringan.</p>

  <h4>Poin bahasan</h4>
  <p>Memuat variasi skala horizontal sederhana, pergeseran fase pecahan $\pi$, dan pantulan vertikal agar pembaca mengenali bentuk dasar secara cepat [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus rumus: $T = \pi/|b|$, asimtot tangen $b(x-c) = \pi/2 + k\pi$, asimtot kotangen $b(x-c) = k\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petunjuk pengerjaan: untuk tiap soal, wajib tulis (1) periode $T$, (2) dua asimtot utama, (3) garis tengah $d$, (4) dua titik kuarter, dan (5) sketsa dua periode penuh dengan skala sumbu berlabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: sketsakan $y = 3\tan(x/2) - 1$ pada $[-\pi, 3\pi]$ (jawab ringkas: $T = 2\pi$, asimtot $-\pi, \pi, 3\pi$, pusat $(0,-1)$ dan $(2\pi,-1)$, kuarter $(\pi/2, 2)$ dan $(-\pi/2, -4)$). Latihan: kerjakan serupa untuk (a) $y = -\tan(2x) + 2$, (b) $y = 2\cot(x - \pi/4)$, (c) $y = \tfrac{1}{2}\cot(3x) - 1$, (d) $y = -2\tan(x + \pi/3)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua soal sengaja memakai sudut istimewa dan kelipatan sederhana $\pi$ agar dapat dikerjakan penuh tanpa kalkulator.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang materi Bab 2&ndash;6 secara praktis dan terukur.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar hanya satu cabang kecil di tengah lalu berhenti, tidak menunjukkan pola pengulangan periode kedua.</p>
  </details>

  <details>
  <summary><h3>B. Paket latihan transformasi sekan dan kosekan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan menggunakan kurva panduan sinus/kosinus untuk menggambar $\sec$ dan $\csc$ berparameter penuh.</p>

  <h4>Poin bahasan</h4>
  <p>Menekankan variasi pita kosong terhadap sumbu-$x$ dan efek kombinasi $a \lt 0, b \lt 0$ terhadap arah bukaan cabang U [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus rumus: $T = 2\pi/|b|$, pita kosong $(d - |a|, d + |a|)$, titik bantu pada $d \pm 2a$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petunjuk pengerjaan: gambar kurva panduan putus-putus terlebih dahulu, tandai semua asimtot tepat di perpotongan panduan dengan garis $y = d$, lalu tebalkan cabang U beserta minimal satu titik bantu di setiap cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: sketsakan $y = -2\sec(x/2) + 1$ pada $[0, 4\pi]$ (jawab ringkas: $T = 4\pi$, pita $(-1, 3)$, asimtot $x = \pi, 3\pi$, lembah $(0, -1)$, puncak $(2\pi, 3)$, lembah $(4\pi, -1)$). Latihan: selesaikan untuk (a) $y = 3\csc(2x) - 2$, (b) $y = -\csc(x - \pi/2) + 1$, (c) $y = 2\sec(-x + \pi/3) - 2$, (d) $y = \tfrac{3}{2}\csc(\pi x) + 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jarak sumbu-$x$ dapat dinyatakan dalam angka bulat jika $b$ memuat faktor $\pi$, seperti pada soal (d).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang penguasaan materi Bab 7&ndash;10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan pita kosong sebagai $[d - |a|, d + |a|]$ kurung siku, padahal titik ujung $d \pm |a|$ termasuk dalam kisaran fungsi.</p>
  </details>

  <details>
  <summary><h3>C. Soal rekonstruksi persamaan dari deskripsi asimtot dan titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kemampuan mengekstrak persamaan tanpa bantuan gambar cetak, murni dari daftar sifat asimtot, kisaran, dan titik sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Mendorong pembaca membangun sendiri sketsa mental, menentukan parameter $a, b, c, d$, dan memverifikasi ulang seluruh syarat soal [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kunci penerjemahan: 'jarak dua asimtot berurutan' = $T$ (untuk $\tan/\cot$) atau $T/2$ (untuk $\sec/\csc$). 'Tidak memiliki nilai pada $(p, q)$' mengonfirmasi fungsi $\sec/\csc$ dengan $d=(p+q)/2, |a|=(q-p)/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi jenis keluarga ($\tan/\cot$ atau $\sec/\csc$) dari informasi kisaran; (2) hitung $T$ dan $b$; (3) cari $d$ dan $|a|$; (4) tentukan tanda $a$ dan fase $c$; (5) uji seluruh informasi soal ke persamaan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: cari fungsi dengan asimtot berurutan $x = 1$ dan $x = 5$, cabang naik, titik pusat $(3, -2)$, dan titik $(4, 1)$. Solusi: $\tan$ dengan $T=4 \Rightarrow b=\pi/4$, $d=-2$, $c=3$, $|a|=|1-(-2)|=3$, naik $\Rightarrow a=+3$; hasil $y = 3\tan(\frac{\pi}{4}(x-3)) - 2$. Latihan: susun persamaan untuk (a) fungsi tak bernilai di $(-4, 2)$, asimtot di $x=0$ dan $x=\pi$, cabang atas di $(0, \pi)$; (b) fungsi berasimtot di $x=-\pi/4$ dan $x=\pi/4$, cabang turun melalui $(0, 5)$ dan $(\pi/8, 2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika ada lebih dari satu jawaban sahih (seperti bentuk $\tan$ vs $\cot$), cukup berikan satu bentuk paling ringkas beserta uji baliknya.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan kebalikan dari Bab 13&ndash;14 pada tingkat abstraksi yang lebih tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa apakah nilai titik $(x_p, y_p)$ yang diketahui benar-benar jatuh di jarak $T/4$ sebelum menyimpulkan $|a| = |y_p - d|$.</p>
  </details>

  <details>
  <summary><h3>D. Soal perbandingan domain dan perpotongan dua grafik dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan pemahaman dua fungsi berbeda pada satu interval untuk mencari irisan domain dan menghitung jumlah titik potong.</p>

  <h4>Poin bahasan</h4>
  <p>Mengajak pembaca menggunakan sketsa overlay agar menemukan semua solusi visual tanpa terjebak melewatkan satu cabang atau membuat solusi palsu tepat di asimtot [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan domain: $D_{f \cap g} = D_f \cap D_g$. Titik potong sahih wajib memenuhi $f(x) = g(x)$ dan $x \in D_f \cap D_g$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: (1) gabungkan seluruh titik terlarang kedua fungsi; (2) sketsakan kedua grafik dalam interval target; (3) hitung dan verifikasi koordinat perpotongan pada tiap sub-interval yang bersih dari asimtot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: berapa banyak titik potong $y = \tan x$ dan $y = \sec x$ pada $(0, 2\pi)$? Pemeriksaan aljabar singkat $\sin x / \cos x = 1 / \cos x \Rightarrow \sin x = 1$ dengan syarat $\cos x \neq 0$. Di $x = \pi/2$, $\cos(\pi/2) = 0$ (asimtot bersama, bukan titik potong!). Jadi ada **0** titik potong! Latihan: cari jumlah titik potong pada $(0, 2\pi)$ untuk (a) $y = \tan x$ dan $y = \csc x$ (sketsa), (b) $y = \cot x$ dan $y = 1$, (c) $y = \sec x$ dan $y = 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan trigonometri aljabar umum yang membutuhkan identitas lanjut dialihkan ke Rumpun 03; di sini utamakan intuisi visual grafik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat ketelitian pada Bab 6.E, 10.E, dan 11.A mengenai jebakan solusi palsu di asimtot.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan $\tan x = \sec x$ dengan mencoret $\cos x$ lalu menerima $x = \pi/2$ sebagai titik potong padahal keduanya tak terdefinisi di situ.</p>
  </details>

  <details>
  <summary><h3>E. Soal tantangan berparameter simbolik a, b, c, d</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kematangan berpikir abstrak dengan menyatakan asimtot, kisaran, titik kuarter, atau perubahan jarak secara simbolik dalam $a, b, c, d$.</p>

  <h4>Poin bahasan</h4>
  <p>Membiasakan pembaca menurunkan pernyataan umum tanpa mengandalkan angka konkret, seperti pengaruh penggandaan $b$ terhadap jarak dua asimtot atau letak pita kosong saat $a \lt 0$ [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh ekspresi simbolik: untuk $f(x) = a\sec(b(x-c)) + d$ ($a\lt 0, b\gt 0$), puncak bawah cabang atas berada di $(c + \pi/b,\; d - a)$ karena $-a = |a| \gt 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis simbolik: (1) catat tanda setiap parameter ($a\lt 0, b\gt 0$, dsb.); (2) tulis rumus umum dengan tanda mutlak terlebih dahulu; (3) buka tanda mutlak sesuai syarat tanda parameter; (4) uji hasil akhir dengan satu contoh angka yang memenuhi syarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: diberikan $g(x) = a\tan(bx) + d$ dengan $a \lt 0, b \lt 0$. Nyatakan interval cabang utama sekitar nol, arah kemonotonan, dan titik kuarter kanannya dalam $a, b, d$. Solusi: interval $(\pi/(2b), -\pi/(2b))$; karena $ab \gt 0$ maka cabang **naik**; titik kuarter kanan pada $(-\pi/(4b),\; d + |a|) = (-\pi/(4b),\; d - a)$. Uji angka $a=-2, b=-1, d=0$: $2\tan x$, titik kuarter $(\pi/4, 2)$, cocok! Latihan: selesaikan pertanyaan paralel untuk $h(x) = a\cot(b(x-c)) + d$ dengan $a \gt 0, b \lt 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan kalkulus atau ruang parameter kontinu; cukup manipulasi tanda mutlak dan aljabar dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup latihan murni matematika sebelum melangkah ke aplikasi kontekstual di Bab 18 dan kajian kasus di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $|a| = a$ tanpa memperhatikan bahwa soal secara eksplisit menetapkan $a \lt 0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Kemiringan, Sudut Elevasi, dan Jarak Resiprokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan wujud fisik nyata dari grafik $\tan, \cot, \sec, \csc$ melalui geometri segitiga siku-siku yang satu sisinya tetap sementara sudut pandang berubah, termasuk analisis sensitivitas pengukuran [S1][S2][S5].</p>

  <details>
  <summary><h3>A. Fungsi tangen sebagai kemiringan garis dan tinggi menara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan tinggi objek atau kemiringan tanjakan sebagai fungsi tangen terhadap sudut elevasi $\theta$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bagaimana pada jarak mendatar tetap $L$, tinggi pengamatan $h(\theta) = L\tan\theta$ memperlihatkan lonjakan tak terbatas grafik tangen saat sudut elevasi mendekati $90^\circ$ ($\pi/2$ rad) [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model: $h(\theta) = L\tan\theta$, dengan domain fisik $\theta \in [0, \pi/2)$ dan $L \gt 0$. Kemiringan garis: $m = \tan\theta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) tetapkan jarak mendatar konstan $L$; (2) baca sudut elevasi $\theta$ dalam radian atau derajat; (3) hitung $h(\theta) = L\tan\theta$ dan tafsirkan kurva pada domain fisik kuadran I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah kamera pengawas berada $L = 20\text{ m}$ dari dinding gedung. Saat sudut elevasi $\theta = \pi/6$ ($30^\circ$), tinggi pandang $h = 20\sqrt{3}/3 \approx 11{,}55\text{ m}$; di $\theta = \pi/4$ ($45^\circ$), $h = 20\text{ m}$; di $\theta = 80^\circ$, $h \approx 113{,}43\text{ m}$. Latihan: hitung tinggi pandang pada $\theta = 60^\circ, 75^\circ, 85^\circ$ dan gambarkan kurva $h(\theta)$ pada $[0^\circ, 85^\circ]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model gerak proyektil parabola atau pemodelan gelombang osilasi (Buku 08); fokus pada relasi sudut-tinggi statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghidupkan bentuk cabang naik murni Bab 2 ke dalam interpretasi geometris nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai sudut $\theta \gt 90^\circ$ ke dalam model jarak tunggal tanpa menyadari bahwa objek telah berpindah ke belakang pengamat.</p>
  </details>

  <details>
  <summary><h3>B. Kotangen pada proyeksi bayangan dan sudut depresi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan grafik kotangen yang turun murni untuk memodelkan panjang bayangan tiang saat tinggi matahari meningkat.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa untuk tinggi tiang konstan $H$, panjang bayangan $s(\theta) = H\cot\theta$ sangat panjang ketika matahari terbit ($\theta \to 0^+$) lalu menyusut ke nol saat matahari tepat di atas kepala ($\theta = \pi/2$) [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model: $s(\theta) = H\cot\theta$, domain fisik $\theta \in (0, \pi/2]$, dengan $H \gt 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: (1) tetapkan tinggi tiang $H$; (2) amati hubungan terbalik antara sudut elevasi matahari $\theta$ dan panjang bayangan; (3) tafsirkan asimtot di $\theta = 0$ sebagai bayangan memanjang tanpa batas saat cahaya mendatar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiang bendera setinggi $H = 12\text{ m}$ menghasilkan bayangan $s(15^\circ) \approx 44{,}78\text{ m}$, $s(30^\circ) = 12\sqrt{3} \approx 20{,}78\text{ m}$, $s(45^\circ) = 12\text{ m}$, dan $s(90^\circ) = 0\text{ m}$. Latihan: modelkan jarak mendatar kapal dari mercusuar setinggi $40\text{ m}$ terhadap sudut depresi $\alpha \in (0^\circ, 90^\circ]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan permukaan tanah datar sempurna dan berkas cahaya sejajar tanpa memperhitungkan kelengkungan bumi atau refraksi atmosfer.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat asimtot di $x = 0$ dan kemonotonan turun Bab 5 ke fenomena harian yang mudah dibayangkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi tangen untuk menghitung panjang bayangan dari sudut elevasi matahari, sehingga mendapat bayangan nol saat matahari terbit.</p>
  </details>

  <details>
  <summary><h3>C. Sekan sebagai panjang garis pandang dan jarak miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan cabang atas fungsi sekan sebagai jarak miring dari pengamat ke permukaan datar yang berjarak tegak lurus tetap $L$.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan mengapa jarak miring minimum tercapai saat pengamat menghadap tegak lurus ($\theta = 0$, $r = L$) dan membesar tanpa batas ke dua arah saat sudut menoleh $\theta \to \pm\pi/2$ [S3][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model: $r(\theta) = L\sec\theta$, domain fisik $\theta \in (-\pi/2, \pi/2)$, dengan nilai minimum $r(0) = L$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) ukur jarak tegak lurus terpendek $L$ ke garis target (misal tembok atau jalan raya); (2) nyatakan panjang berkas sinar atau kabel dari pengamat pada sudut simpangan $\theta$ sebagai $L\sec\theta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lampu sorot berjarak $L = 10\text{ m}$ tegak lurus dari dinding lurus. Saat sorotan mengarah lurus ($\theta = 0$), jarak berkas $10\text{ m}$. Saat diputar $60^\circ$, jarak menjadi $10\sec(60^\circ) = 20\text{ m}$. Saat diputar $-60^\circ$, jarak tetap $20\text{ m}$ (simetri genap!). Latihan: hitung panjang berkas untuk $\theta = \pm 30^\circ, \pm 45^\circ, \pm 75^\circ$ dan hubungkan dengan cabang atas kurva sekan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan cabang atas sekan ($\theta \in (-\pi/2, \pi/2)$) sesuai jarak fisik positif; cabang bawah negatif tidak bermakna sebagai panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan arti geometris nyata dari sifat simetri genap dan titik minimum lokal sekan pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jarak miring $r(\theta)$ berubah secara linear terhadap sudut putaran $\theta$.</p>
  </details>

  <details>
  <summary><h3>D. Kosekan sebagai panjang penopang atau jalur diagonal vertikal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan panjang tangga, kabel penahan, atau lintasan sinar yang mencapai ketinggian vertikal tetap $H$ pada sudut kemiringan $\theta$.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa panjang minimum kabel adalah $H$ saat dipasang vertikal ($\theta = \pi/2$) dan meningkat menuju tak hingga saat sudut kemiringan menjadi sangat landai ($\theta \to 0^+$) [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model: $d(\theta) = H\csc\theta$, domain fisik $\theta \in (0, \pi/2]$ (atau $(0, \pi)$ untuk lintasan lintas puncak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) tetapkan tinggi vertikal $H$ yang wajib dicapai; (2) ukur sudut kemiringan $\theta$ terhadap tanah mendatar; (3) hitung panjang miring $H\csc\theta$ dan pastikan syarat struktural di sekitar $\theta$ kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tangga harus mencapai balkon setinggi $H = 4\text{ m}$. Pada sudut aman $75^\circ$, panjang tangga minimum $4\csc(75^\circ) \approx 4{,}14\text{ m}$. Pada sudut $30^\circ$, panjang tangga membengkak menjadi $8{,}00\text{ m}$; pada sudut $15^\circ$ menjadi $15{,}45\text{ m}$. Latihan: sketsakan grafik $d(\theta)$ untuk $\theta \in (10^\circ, 90^\circ]$ dan tentukan sudut saat panjang penopang tepat dua kali tinggi $H$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan lendutan, berat sendiri kabel, atau faktor keamanan tekuk material (cakupan Teknik Sipil/Mesin).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan interpretasi fisik langsung pada cabang atas kosekan pada $(0, \pi)$ dari Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai $\sec\theta$ ketika sudut yang diukur adalah sudut terhadap sumbu horizontal dan sisi yang tetap justru tinggi vertikal $H$.</p>
  </details>

  <details>
  <summary><h3>E. Sensitivitas pengukuran sudut di dekat nol dan pi per dua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan laju kenaikan ekstrem dari Bab 12 untuk menilai berapa besar ralat jarak akibat kesalahan baca alat sudut sebesar $1^\circ$.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan galat hasil hitung $h(\theta) = L\tan\theta$ akibat ralat $\Delta\theta = 1^\circ$ ketika $\theta = 30^\circ$ dibanding ketika $\theta = 85^\circ$ [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat terhitung: $\Delta h = |h(\theta + \Delta\theta) - h(\theta)|$. Galat relatif: $\dfrac{\Delta h}{h(\theta)} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis sensitivitas: (1) hitung nilai nominal $h(\theta)$; (2) hitung nilai terganggu $h(\theta + 1^\circ)$; (3) hitung selisih mutlak dan persentase perubahannya; (4) bandingkan risiko di daerah landai versus daerah dekat asimtot.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $L = 100\text{ m}$ dan ralat $+1^\circ$: di $\theta = 30^\circ$, $h(30^\circ) \approx 57{,}74\text{ m}$ dan $h(31^\circ) \approx 60{,}09\text{ m}$ (galat $2{,}35\text{ m}$ atau $4{,}1\%$). Di $\theta = 85^\circ$, $h(85^\circ) \approx 1143{,}0\text{ m}$ dan $h(86^\circ) \approx 1430{,}1\text{ m}$ (galat melonjak **$287{,}1\text{ m}$ atau $25{,}1\%$!**). Latihan: lakukan uji ralat $+1^\circ$ serupa pada $s(\theta) = 100\cot\theta$ di $\theta = 45^\circ$ dan $\theta = 5^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis dilakukan dengan beda hingga sederhana; perambatan galat memakai diferensial $dh = L\sec^2\theta\,d\theta$ dibahas pada mata kuliah Kalkulus/Fisika Dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori matematis Bab 12.B dengan alasan praktis mengapa juru ukur tanah menghindari sudut elevasi terlalu dekat $90^\circ$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa ralat alat ukur sebesar $\pm 1^\circ$ selalu menghasilkan ketidakpastian ketinggian yang sama di semua sudut bidik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Terpadu: Pembacaan Sinyal, Optik, dan Audit Grafik Komputasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan enam kajian kasus menyeluruh yang memadukan grafik tangen, kotangen, sekan, dan kosekan pada konteks instrumen ukur, optik geometris, sapuan radar, representasi sudut, audit skrip Python, serta jembatan konseptual menuju Buku 08 dan Buku 09 [S1][S2][S4][S6].</p>

  <details>
  <summary><h3>A. Kajian kasus grafik kosekan pada model respons alat ukur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis grafik respons ideal sebuah sensor berbasis kebalikan amplitudo sinus $R(t) = A_0 \csc(\omega t - \varphi) + R_0$ termasuk zona jenuh alat.</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan bagaimana pita kosong $(R_0 - |A_0|, R_0 + |A_0|)$ menyatakan zona respons mustahil, sedangkan mendekati asimtot model matematika melampaui batas pengukuran fisik (*clipping*) alat ukur [S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model: $R(t) = A_0\csc(\omega t - \varphi) + R_0$; batas ukur alat: $|R(t)| \le R_{\text{maks}}$. Periode: $T = 2\pi/|\omega|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis kasus: (1) tentukan parameter dari spesifikasi pita kosong dan dua asimtot; (2) petakan interval waktu $t$ ketika respons ideal masih berada di dalam batas ukur $[-R_{\text{maks}}, R_{\text{maks}}]$; (3) tandai area asimtot sebagai zona peringatan *overflow* sensor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: misal $R(t) = 2\csc(\pi t) + 1$ dalam satuan mV dengan batas baca alat $R_{\text{maks}} = 5\text{ mV}$. Pita kosong adalah $(-1, 3)\text{ mV}$, periode $T = 2\text{ s}$, asimtot di $t = 0, 1, 2\text{ s}$. Pada cabang atas $(0, 1)$, respons melewati batas $5\text{ mV}$ ketika $\csc(\pi t) \gt 2$, yakni $t \in (0, 1/6) \cup (5/6, 1)\text{ s}$. Latihan: hitung rentang waktu aman di dalam cabang bawah $(1, 2)\text{ s}$ bila batas negatif sensor adalah $-5\text{ mV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian ini memakai model respon ideal untuk melatih pembacaan grafik kosekan dan asimtot; desain rangkaian elektronik dan filter analog merupakan cakupan Bidang 04 (Kelistrikan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab langsung tujuan historis kajian kasus pada judul buku sekaligus menerapkan penuh Bab 9&ndash;10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan sinyal datar akibat terpotong (*clipping*) di $R_{\text{maks}}$ seolah-olah fungsi kosekan memiliki asimtot horizontal.</p>
  </details>

  <details>
  <summary><h3>B. Pembelokan berkas optik dengan ketergantungan tangen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkaji pergeseran titik jatuh berkas laser pada layar datar ketika sudut putaran cermin pemantul berubah.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa pergeseran pada layar mengikuti $x(\theta) = D\tan(2\theta)$ (faktor 2 akibat hukum pemantulan: memutar cermin $\theta$ memutar berkas pantul $2\theta$), sehingga periode geometris berkurang menjadi $\pi/2$ [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model: $x(\theta) = D\tan(2\theta)$ untuk jarak layar $D$ dan sudut putar cermin $\theta \in (-\pi/4, \pi/4)$. Periode kurva matematika: $T = \pi/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) perhatikan faktor pengali $b = 2$ pada argumen tangen; (2) tentukan asimtot fisik di $\theta = \pm\pi/4$ ($\pm 45^\circ$) tempat berkas pantul sejajar layar; (3) bandingkan simpangan pada sudut kecil vs mendekati $45^\circ$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan layar berjarak $D = 2\text{ m}$ dan cermin diputar $\theta = 15^\circ$ ($\pi/12$ rad), berkas berpindah sejauh $2\tan(30^\circ) = 2\sqrt{3}/3 \approx 1{,}155\text{ m}$. Pada $\theta = 30^\circ$, simpangan melonjak ke $2\tan(60^\circ) = 2\sqrt{3} \approx 3{,}464\text{ m}$; pada $\theta = 45^\circ$ berkas tidak lagi mengenai layar. Latihan: tentukan sudut putar cermin jika simpangan berkas tepat sama dengan $D$ ($2\text{ m}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan lebar berkas laser dan efek aberasi lensa; pemodelan optik fisis dibahas pada Bidang 03 (Fisika).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan contoh nyata fungsi tangen dengan kompresi horizontal $b = 2$ dari Bab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan sudut putar cermin $\theta$ oleh $2$, sehingga salah mengira batas sejajar layar berada di $\theta = 90^\circ$ alih-alih $45^\circ$.</p>
  </details>

  <details>
  <summary><h3>C. Pembacaan kurva sekan pada batas sudut sapuan radar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis jarak miring garis sapuan pengamatan terhadap batas koridor lurus berjarak $L_0$ dan efek pergeseran sudut awal.</p>

  <h4>Poin bahasan</h4>
  <p>Memodelkan jarak sapuan sebagai $r(\alpha) = L_0 \sec(\alpha - \alpha_0)$ agar pembaca memahami arti pergeseran fase $c = \alpha_0$ pada konteks orientasi kompas [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Model: $r(\alpha) = L_0\sec(\alpha - \alpha_0)$ dengan domain efektif $\alpha \in (\alpha_0 - \pi/2, \alpha_0 + \pi/2)$. Titik terdekat: $(\alpha_0, L_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembacaan kasus: (1) identifikasi sudut minimum $\alpha_0$ tempat radar menghadap tegak lurus koridor; (2) baca jarak minimum $L_0$; (3) tetapkan batas sudut maksimum saat jarak miring melampaui jangkauan maksimum radar $R_{\text{radar}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koridor lurus terletak di arah $\alpha_0 = 20^\circ$ dengan jarak terdekat $L_0 = 5\text{ km}$ dan jangkauan maksimum radar $R_{\text{radar}} = 10\text{ km}$. Kondisi batas $\sec(\alpha - 20^\circ) = 2$ memberi $\alpha - 20^\circ = \pm 60^\circ$, sehingga sektor cakupan bersih berada di $\alpha \in [-40^\circ, 80^\circ]$. Latihan: hitung sektor cakupan jika jangkauan radar ditingkatkan menjadi $5\sqrt{2}\text{ km}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan garis koridor datar sempurna dan mengabaikan kelengkungan bumi maupun hambatan kontur permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung pergeseran fase sekan (Bab 8.A) dan batas nilai pada satu studi geometri sudut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari batas sudut dengan menyamakan $L_0\sec(\alpha - 20^\circ) = 0$ padahal jarak terpendek yang mungkin adalah $L_0 = 5\text{ km}$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan profil tangen dan kotangen pada kisi sudut seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi bagaimana dua sudut yang saling berpelengkap atau berpenyiku bertukar peran antara kurva tangen dan kotangen.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan tabel profil gabungan pada kisi sudut $15^\circ, 30^\circ, 45^\circ, 60^\circ, 75^\circ$ untuk menunjukkan simetri cermin terhadap sumbu sudut $45^\circ$ ($\pi/4$ rad) [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi kofungsi di kuadran I: $\cot(\theta) = \tan(\pi/2 - \theta)$. Titik keseimbangan: $\theta = \pi/4$, di mana $\tan(\pi/4) = \cot(\pi/4) = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah komparasi: (1) tabulasikan pasangan sudut $\theta$ dan $90^\circ - \theta$; (2) bandingkan $\tan\theta$ dengan $\cot(90^\circ - \theta)$; (3) amati persilangan tunggal kedua kurva di kuadran I tepat pada sudut $45^\circ$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\theta = 15^\circ$, $\tan(15^\circ) = 2 - \sqrt{3} \approx 0{,}268$ dan $\cot(75^\circ) \approx 0{,}268$. Pada $\theta = 75^\circ$, $\tan(75^\circ) = 2 + \sqrt{3} \approx 3{,}732$ dan $\cot(15^\circ) \approx 3{,}732$. Latihan: jelaskan makna geometris fakta bahwa $\tan(\theta)$ dan $\cot(\theta)$ selalu berpotongan di $(45^\circ, 1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian identitas $\tan(15^\circ) = 2 - \sqrt{3}$ memakai rumus setengah/selisih sudut dialihkan ke Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan sifat kofungsi dengan grafik overlay tangen-kotangen dari Bab 6.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap grafik tangen dan kotangen bersimetri terhadap sumbu-$y$ alih-alih terhadap garis vertikal $x = \pi/4$.</p>
  </details>

  <details>
  <summary><h3>E. Audit otomatis skrip grafik Python terhadap asimtot palsu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pola kode pemeriksaan sederhana yang memisahkan segmen cabang kurva secara bersih tanpa garis vertikal semu.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan teknik pemotongan array dengan nilai `np.nan` saat melintasi lompatan besar dan memasang garis asimtot putus-putus berdasarkan posisi analitik [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang deteksi lompatan: jika $|y_{i+1} - y_i| \gt Y_{\text{ambang}}$ (misal $Y_{\text{ambang}} = 20$), sisipkan `np.nan` di antara indeks $i$ dan $i+1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur audit skrip: (1) hitung array `x` beresolusi tinggi (minimal 1000 titik untuk 3 periode); (2) hitung `y` memakai `np.cos(x)/np.sin(x)` untuk kotangen atau `1/np.cos(x)` untuk sekan; (3) terapkan pemutusan `y[np.abs(np.diff(y, prepend=y[0])) > 20] = np.nan`; (4) batasi `ylim` ke rentang bersih dan gambar asimtot dengan `axvline(..., linestyle='--')`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi: untuk $y = 2\tan(2x - \pi/3) + 1$ pada $[-\pi/2, \pi]$, dengan `N = 1200` titik dan `ylim(-7, 9)`, pemutusan lompatan menghapus tiga garis vertikal palsu yang seharusnya kosong di $x = -\pi/12, 5\pi/12, 11\pi/12$. Latihan: modifikasi ambang deteksi untuk fungsi berregangan besar $y = 10\sec(x)$ dengan `ylim(-50, 50)` agar titik nyata di dekat puncak tidak ikut terhapus.</p>

  <h4>Batas Cakupan</h4>
  <p>Pola kode ini adalah panduan visualisasi edukasional satu berkas; pengembangan pustaka grafika komputer berada di Bidang 08 (Ilmu Komputer).</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan pencegahan grafik palsu Bab 11.B&ndash;E ke dalam protokol komputasi yang dapat langsung dijalankan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang `Y_ambang` terlalu kecil (misalnya $2$) pada fungsi dengan $|a|$ besar sehingga cabang kurva yang sahih terpotong-potong bolong.</p>
  </details>

  <details>
  <summary><h3>F. Sintesis lintas buku menuju gelombang terapan dan fungsi invers</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum peta utuh empat fungsi non-sinusoidal dan menetapkan batas transisi yang bersih menuju Buku 08, Buku 09, dan Buku 10.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan tabel sifat inti $(\tan, \cot, \sec, \csc)$ pada enam kriteria (domain, kisaran, periode, paritas, asimtot, keberadaan potong sumbu-$x$ standar) sekaligus menunjukkan mengapa pembatasan cabang satu-ke-satu dibutuhkan untuk mendefinisikan fungsi invers di Buku 09 [S1][S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cabang pembatasan invers (pengantar singkat menuju Buku 09): $\tan$ pada $(-\pi/2, \pi/2)$, $\cot$ pada $(0, \pi)$, $\sec$ pada $[0, \pi/2) \cup (\pi/2, \pi]$, dan $\csc$ pada $[-\pi/2, 0) \cup (0, \pi/2]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sintesis akhir: (1) pastikan pembaca mampu menggambar dan merekonstruksi keempat fungsi secara bolak-balik; (2) petakan mana fungsi yang hanya memakai satu cabang kontinu (tangen/kotangen) vs dua cabang terpisah (sekan/kosekan) untuk invers; (3) arahkan ke buku lanjutan sesuai kebutuhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sintesis: dari Buku 07 terlihat jelas mengapa fungsi tangen pada $(-\pi/2, \pi/2)$ langsung bersifat naik murni (satu-ke-satu) dan mencakup seluruh $\mathbb{R}$, sehingga inversnya $\arctan$ memiliki kisaran $(-\pi/2, \pi/2)$ dengan dua asimtot **horizontal** di $y = \pm\pi/2$. Latihan: jelaskan secara singkat dari grafik Bab 9 mengapa cabang $[-\pi/2, 0) \cup (0, \pi/2]$ dipilih untuk $\csc x$ dibanding $(0, \pi)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan grafik, sifat, atau rumus turunan fungsi invers secara rinci (hak penuh Buku 09), tidak membahas superposisi gelombang periodik (Buku 08), serta tidak membahas manipulasi identitas aljabar lanjut (Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur belajar Buku 07 secara utuh dan mengarahkan pembaca ke buku selanjutnya dalam cabang 14. Trigonometri.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh grafik periodik memiliki invers langsung tanpa membatasi domain ke satu cabang monoton.</p>
  </details>

</details>
