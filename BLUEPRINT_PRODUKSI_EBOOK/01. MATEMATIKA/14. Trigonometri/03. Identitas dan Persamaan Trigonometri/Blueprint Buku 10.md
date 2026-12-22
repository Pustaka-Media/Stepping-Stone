<h1>Identitas Fundamental dan Teknik Verifikasi</h1>

<p><strong>Identitas Berkas:</strong> Bidang 01. Matematika &mdash; Cabang 14. Trigonometri &mdash; Kelompok 03. Identitas dan Persamaan Trigonometri &mdash; Buku 10</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini membahas identitas trigonometri dasar (kebalikan, hasil bagi, Pythagoras, sudut negatif/paritas, dan kofungsi/sudut komplementer), syarat domain sahih setiap identitas, teknik penyederhanaan ekspresi, serta strategi verifikasi identitas satu ruas dan dua ruas secara logis. Identitas jumlah dan selisih sudut dibahas pada Buku 11; sudut ganda, setengah sudut, dan turun pangkat pada Buku 12; rumus perkalian-penjumlahan pada Buku 13; persamaan trigonometri umum pada Buku 14&ndash;15; serta manipulasi aljabar umum (pemfaktoran polinomial dan pecahan dasar) berada pada cabang Aljabar.</p>
<p><strong>Pembaca Sasaran &amp; Prasyarat:</strong> Pembelajar matematika sekolah menengah atas tingkat lanjut, mahasiswa tahun pertama sains dan teknik, serta pengajar pra-kalkulus. Prasyarat meliputi definisi enam fungsi trigonometri pada lingkaran satuan (Rumpun 01), sifat dasar grafik dan domain empat fungsi non-sinusoidal (Buku 06&ndash;07), serta keterampilan pecahan aljabar dan pemfaktoran dasar.</p>

<h2>Daftar Pustaka Terverifikasi</h2>
<ul>
  <li><strong>[S1]</strong> Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (ed. 7). Cengage Learning. ISBN <code>978-1-305-07175-9</code>.</li>
  <li><strong>[S2]</strong> Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021). <em>Trigonometry</em> (ed. 12). Pearson. ISBN <code>978-0-13-592418-1</code> (rujukan khusus Bab 5).</li>
  <li><strong>[S3]</strong> Sullivan, M. (2019). <em>Algebra and Trigonometry</em> (ed. 11). Pearson. ISBN <code>978-0-13-516307-8</code> (rujukan khusus Bagian 8.4).</li>
  <li><strong>[S4]</strong> Abramson, J., Falduto, V., Gross, R., Lippman, D., Rasmussen, M., dkk. (2021). <em>Precalculus</em> (ed. 2). OpenStax, Rice University. ISBN <code>978-1-71149-400-5</code> (rujukan khusus Bab 7.1).</li>
  <li><strong>[S5]</strong> Gelfand, I. M., &amp; Saul, M. (2001). <em>Trigonometry</em> (Gelfand Mathematical Seminar). Birkh&auml;user Boston. ISBN <code>978-0-8176-3914-3</code>.</li>
  <li><strong>[S6]</strong> Axler, S. (2016). <em>Precalculus: A Prelude to Calculus</em> (ed. 3). John Wiley &amp; Sons. ISBN <code>978-1-119-32151-4</code>.</li>
</ul>

<h2>Daftar Bab Buku 10</h2>

<details>
<summary><h2>Bab 1: Gagasan Identitas Trigonometri dan Syarat Domain</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas identitas dari persamaan bersyarat, menegaskan peran domain bersama tempat kedua ruas terdefinisi, serta memperkenalkan metode contoh tandingan untuk menolak klaim identitas palsu [S1][S4].</p>

  <details>
  <summary><h3>A. Membedakan identitas dari persamaan bersyarat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa identitas benar untuk seluruh nilai variabel dalam domainnya, sedangkan persamaan bersyarat hanya benar untuk nilai tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa identitas benar untuk seluruh nilai variabel dalam domainnya, sedangkan persamaan bersyarat hanya benar untuk nilai tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan $\sin^2 x + \cos^2 x = 1$ (selalu benar) dengan $\sin x = 1/2$ (hanya benar di $x = \pi/6 + 2k\pi$ atau $5\pi/6 + 2k\pi$) serta memperjelas notasi tanda sama dengan ekuivalen $\equiv$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: $f(x) = g(x)$ untuk setiap $x \in D_f \cap D_g$. Persamaan bersyarat: $f(x) = g(x)$ hanya pada himpunan bagian sejati dari $D_f \cap D_g$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi: (1) uji dua sudut istimewa berbeda; (2) bila satu saja menghasilkan ruas kiri $\neq$ ruas kanan, langsung nyatakan bukan identitas; (3) bila keduanya cocok, lanjutkan pembuktian aljabar umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/4$, $\sin x = \cos x = \sqrt{2}/2$, tetapi pada $x = 0$, $\sin 0 = 0 \neq 1 = \cos 0$; jadi $\sin x = \cos x$ adalah persamaan bersyarat. Sebaliknya, $\sin^2 x = 1 - \cos^2 x$ benar di semua $x \in \mathbb{R}$. Latihan: klasifikasikan tiga pernyataan: (a) $\tan x = \sin x / \cos x$, (b) $\cos x = 1$, (c) $\sec x = 1/\cos x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan metode penyelesaian persamaan bersyarat secara menyeluruh dialihkan ke Buku 14&ndash;15; di sini fokusnya hanya pembedaan konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka seluruh kerangka logika Buku 10 dan mencegah pembaca 'menyelesaikan $x$' ketika diminta membuktikan identitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap menguji tiga nilai sudut yang kebetulan cocok sudah cukup untuk membuktikan sebuah pernyataan adalah identitas.</p>
  </details>

  <details>
  <summary><h3>B. Domain kesahihan sebuah identitas trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan himpunan nilai variabel yang diizinkan agar tidak terjadi pembagian nol tersembunyi di salah satu ruas identitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan himpunan nilai variabel yang diizinkan agar tidak terjadi pembagian nol tersembunyi di salah satu ruas identitas.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan irisan domain $D_f \cap D_g$ dan menunjukkan contoh identitas yang benar secara simbolik tetapi mengecualikan titik tertentu seperti $x = \pi/2 + k\pi$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain identitas $f(x) = g(x)$: $D_{\text{id}} = D_f \cap D_g = \{x \in \mathbb{R} \mid f(x) \text{ dan } g(x) \text{ sama-sama terdefinisi}\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menentukan domain: (1) cari semua pembuat nol penyebut di ruas kiri; (2) cari semua pembuat nol penyebut di ruas kanan; (3) gabungkan seluruh titik pengecualian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: identitas $\tan x \cdot \cot x = 1$ tidak berlaku di $x = k\pi/2$ karena $\tan$ tak terdefinisi di $(2k+1)\pi/2$ dan $\cot$ tak terdefinisi di $k\pi$. Latihan: tuliskan domain sahih dari identitas $\sec^2 x - \tan^2 x = 1$ dan $\cos x \cdot \tan x = \sin x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan lubang domain pada grafik fungsi dikupas di Buku 07 Bab 11; di sini fokus pada pernyataan syarat aljabar identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prinsip ketelitian yang wajib diterapkan setiap kali mencoret faktor pada Bab 6&ndash;11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret $\cos x$ pada $\cos x \cdot \tan x = \sin x$ lalu menyimpulkan identitas berlaku untuk seluruh $x \in \mathbb{R}$, termasuk $x = \pi/2$.</p>
  </details>

  <details>
  <summary><h3>C. Uji penyangkalan dengan contoh tandingan numerik</h3></summary>

  <p><strong>Catatan:</strong> Melatih penggunaan satu nilai sudut istimewa untuk membongkar klaim identitas yang keliru secara cepat dan sahih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penggunaan satu nilai sudut istimewa untuk membongkar klaim identitas yang keliru secara cepat dan sahih.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa untuk menyangkal klaim 'untuk semua $x$, $P(x)$ benar', secara logika cukup menemukan satu $x_0 \in D_{\text{id}}$ sehingga $P(x_0)$ bernilai salah [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria penyangkalan: terdapat $x_0 \in D_f \cap D_g$ dengan $f(x_0) \neq g(x_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cepat: pilih sudut mudah yang berada dalam domain bersama (seperti $0, \pi/6, \pi/4, \pi/3$, hindari $0$ bila menguji bentuk linearitas karena $0$ sering menyamarkan galat), evaluasi kedua ruas terpisah, lalu bandingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji klaim palsu $\sin(2x) = 2\sin x$. Pilih $x = \pi/2$: ruas kiri $\sin(\pi) = 0$, ruas kanan $2\sin(\pi/2) = 2$; karena $0 \neq 2$, klaim gugur. (Perhatikan $x=0$ gagal membongkar klaim ini karena keduanya $0$.) Latihan: cari satu contoh tandingan untuk menyangkal $\sqrt{\sin^2 x + \cos^2 x} = \sin x + \cos x$ dan $\tan(2x) = 2\tan x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tandingan hanya dapat **menolak** identitas palsu, tidak pernah dapat **membuktikan** identitas benar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi saringan awal praktis sebelum menghabiskan waktu mencoba membuktikan soal salah di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $x = 0$ sebagai satu-satunya titik uji untuk $\sin(2x) = 2\sin x$ sehingga tertipu menyangka klaim tersebut benar.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan manipulasi satu ruas dan penyamaan dua ruas</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan etika pembuktian logika agar tidak terjadi argumen melingkar (*begging the question*).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan etika pembuktian logika agar tidak terjadi argumen melingkar (*begging the question*).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa memperlakukan persamaan yang ingin dibuktikan sebagai sudah benar (mengalikan silang atau mengkuadratkan kedua ruas) rentan menyisipkan solusi atau langkah tak reversibel [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema sahih satu ruas: $L = E_1 = E_2 = \dots = R$, di mana setiap tanda '$=$' adalah ekuivalensi yang tidak bergantung pada kebenaran klaim awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas verifikasi: ubah satu ruas secara berurutan menggunakan identitas yang sudah terbukti sebelumnya sampai tepat sama dengan ruas lain; jangan memindahkan suku menyeberangi tanda '$=$' yang belum terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kontras: untuk membuktikan $\sin^2 x = (1 - \cos x)(1 + \cos x)$, mulai dari ruas kanan $(1 - \cos x)(1 + \cos x) = 1 - \cos^2 x = \sin^2 x = \text{ruas kiri}$. Latihan: susun kritik logika mengapa mengkuadratkan klaim palsu $\sin x = -\sin x$ memberi hasil benar palsu $\sin^2 x = \sin^2 x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail teknis pembuktian satu ruas dan dua ruas terpisah diuraikan penuh di Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan standar pembuktian ketat yang berlaku di seluruh sisa buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap mengkuadratkan kedua ruas klaim $\sqrt{1 - \cos^2 x} = \sin x$ sudah membuktikan kebenarannya di kuadran III dan IV (padahal di sana $\sin x \lt 0$ sedangkan akar utama selalu $\ge 0$).</p>
  </details>

  <details>
  <summary><h3>E. Peta keluarga identitas fundamental Buku 10</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan ikhtisar hubungan antarkelima kelompok identitas dasar yang menjadi perangkat kerja utama di seluruh cabang Trigonometri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan ikhtisar hubungan antarkelima kelompok identitas dasar yang menjadi perangkat kerja utama di seluruh cabang Trigonometri.</p>

  <h4>Poin bahasan</h4>
  <p>Mengelompokkan identitas kebalikan, hasil bagi, Pythagoras, sudut negatif (paritas), dan kofungsi (sudut komplementer) ke dalam satu peta alur penalaran [S1][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima pilar: (1) Kebalikan ($\csc, \sec, \cot$); (2) Hasil bagi ($\tan, \cot$); (3) Pythagoras (3 bentuk); (4) Paritas ($-x$); (5) Kofungsi ($\pi/2 - x$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggunaan peta: setiap kali menghadapi ekspresi trigonometri baru, periksa berurutan: apakah ada fungsi kebalikan/hasil bagi yang bisa diubah ke $\sin/\cos$? Apakah ada bentuk kuadrat? Apakah ada sudut negatif $-x$?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ekspresi $\sec(-x)\cot(x)\sin(x)$ diselesaikan memakai tiga pilar sekaligus: paritas ($\sec(-x)=\sec x$), kebalikan ($\sec x = 1/\cos x$), dan hasil bagi ($\cot x = \cos x/\sin x$), menghasilkan $1$. Latihan: sebutkan pilar identitas yang menghubungkan $\sin(\pi/2 - x)$ dengan $1/\sec x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta ini membatasi diri pada lima pilar dasar Buku 10; identitas penjumlahan sudut mulai masuk di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi daftar isi konseptual bagi Bab 2&ndash;5 yang akan mengulas tiap pilar secara mendalam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafalkan semua turunan bentuk identitas secara terpisah alih-alih memahami bahwa puluhan variasi diturunkan dari lima pilar inti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Identitas Pythagoras dan Variasi Bentuknya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan tiga identitas Pythagoras utama dari persamaan lingkaran satuan $X^2 + Y^2 = 1$, membongkar setiap bentuk penataan ulang serta syarat tanda akar kuadratnya [S1][S5].</p>

  <details>
  <summary><h3>A. Penurunan identitas sinus kuadrat tambah kosinus kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara geometris dan aljabar bahwa $\sin^2 x + \cos^2 x = 1$ berlaku untuk setiap bilangan riil $x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara geometris dan aljabar bahwa $\sin^2 x + \cos^2 x = 1$ berlaku untuk setiap bilangan riil $x$.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan koordinat titik $(\cos x, \sin x)$ pada lingkaran satuan $X^2 + Y^2 = 1$ serta menegaskan konvensi notasi $\sin^2 x = (\sin x)^2$ [S1][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Pythagoras utama: $\sin^2 x + \cos^2 x = 1$ untuk seluruh $x \in \mathbb{R}$. Penataan ulang: $\sin^2 x = 1 - \cos^2 x$ dan $\cos^2 x = 1 - \sin^2 x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian: (1) kenali pola $1 - \sin^2 u$ atau $1 - \cos^2 u$; (2) ganti dengan bentuk kuadrat pasangannya; (3) periksa apakah tanda minus di depan memerlukan pemfaktoran $(-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji di $x = \pi/6$: $(1/2)^2 + (\sqrt{3}/2)^2 = 1/4 + 3/4 = 1$. Pada penyederhanaan $\cos^2 x - 1 = -(1 - \cos^2 x) = -\sin^2 x$. Latihan: sederhanakan $(1 - \sin x)(1 + \sin x)$ dan $\cos^2(3\theta) + \sin^2(3\theta)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Memakai definisi lingkaran satuan sehingga berlaku untuk seluruh sudut riil (bukan hanya segitiga lancip).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi induk bagi penurunan dua identitas Pythagoras lainnya di subbab 2.B dan 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\sin(x^2)$ sebagai arti dari $\sin^2 x$, atau menulis $\sin x + \cos x = 1$ akibat mencabut akar tiap suku secara ilegal.</p>
  </details>

  <details>
  <summary><h3>B. Identitas satu tambah tangen kuadrat sama dengan sekan kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan dan memverifikasi domain identitas $1 + \tan^2 x = \sec^2 x$ dari identitas Pythagoras utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan memverifikasi domain identitas $1 + \tan^2 x = \sec^2 x$ dari identitas Pythagoras utama.</p>

  <h4>Poin bahasan</h4>
  <p>Membagi kedua ruas $\sin^2 x + \cos^2 x = 1$ oleh $\cos^2 x$ dengan syarat eksplisit $\cos x \neq 0$, lalu menuliskan bentuk selisihnya $\sec^2 x - \tan^2 x = 1$ [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: $1 + \tan^2 x = \sec^2 x$, domain $x \neq \pi/2 + k\pi$. Penataan ulang: $\tan^2 x = \sec^2 x - 1$ dan $\sec^2 x - \tan^2 x = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan: (1) mulai dari $\sin^2 x + \cos^2 x = 1$; (2) bagi setiap suku oleh $\cos^2 x$ ($\cos x \neq 0$); (3) terapkan $\sin x/\cos x = \tan x$ dan $1/\cos x = \sec x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/3$, $1 + (\sqrt{3})^2 = 1 + 3 = 4 = 2^2 = \sec^2(\pi/3)$. Pemfaktoran: $\sec^2 x - \tan^2 x = (\sec x - \tan x)(\sec x + \tan x) = 1$. Latihan: sederhanakan $\dfrac{\sec^2 x - 1}{\tan x}$ untuk $\tan x \neq 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu cantumkan pengecualian $\cos x \neq 0$ karena baik $\tan$ maupun $\sec$ tak terdefinisi di sana.</p>

  <h4>Keterkaitan</h4>
  <p>Banyak dipakai langsung pada penyederhanaan ekspresi sekan di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda sehingga menulis $\tan^2 x - \sec^2 x = 1$ atau $\tan^2 x = 1 - \sec^2 x$.</p>
  </details>

  <details>
  <summary><h3>C. Identitas satu tambah kotangen kuadrat sama dengan kosekan kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan dan menerapkan identitas $1 + \cot^2 x = \csc^2 x$ beserta syarat domain $\sin x \neq 0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan identitas $1 + \cot^2 x = \csc^2 x$ beserta syarat domain $\sin x \neq 0$.</p>

  <h4>Poin bahasan</h4>
  <p>Membagi kedua ruas $\sin^2 x + \cos^2 x = 1$ oleh $\sin^2 x$ dan menampilkan variasi $\csc^2 x - \cot^2 x = 1$ serta $\cot^2 x = \csc^2 x - 1$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: $1 + \cot^2 x = \csc^2 x$, domain $x \neq k\pi$. Penataan ulang: $\cot^2 x = \csc^2 x - 1$ dan $\csc^2 x - \cot^2 x = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghafal berbasis turunan: ingat hanya $\sin^2 + \cos^2 = 1$; bila perlu pasangan 'ko-' ($\cot, \csc$), bagi dengan $\sin^2 x$; bila perlu pasangan non-'ko-' ($\tan, \sec$), bagi dengan $\cos^2 x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/6$, $1 + (\sqrt{3})^2 = 4 = 2^2 = \csc^2(\pi/6)$. Latihan: buktikan bahwa $\csc^4 x - \cot^4 x = \csc^2 x + \cot^2 x$ dengan pemfaktoran selisih kuadrat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas substitusi trigonometri integral ($x = a\csc u$); itu merupakan materi Kalkulus lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga identitas Pythagoras fundamental untuk enam fungsi trigonometri.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $\sin x$ (bukan $\sin^2 x$) atau melupakan tanda $+$ dan tertukar menjadi $\cot^2 x - 1 = \csc^2 x$.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan nilai fungsi lain dengan menjaga tanda kuadran</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan ketiga identitas Pythagoras untuk menghitung nilai eksak lima fungsi lainnya dari satu nilai fungsi dan informasi kuadran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketiga identitas Pythagoras untuk menghitung nilai eksak lima fungsi lainnya dari satu nilai fungsi dan informasi kuadran.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa pengambilan akar kuadrat selalu memunculkan $\pm$, dan hanya informasi kuadran yang menentukan apakah tanda positif atau negatif yang dipilih [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan tanda: $\sin x = \pm\sqrt{1 - \cos^2 x}$, dengan tanda $+$ di kuadran I/II dan $-$ di kuadran III/IV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur empat langkah: (1) identifikasi kuadran dan kunci tanda semua fungsi target; (2) pakai identitas Pythagoras yang relevan untuk mencari besar kuadrat; (3) cabut akar kuadrat dan sematkan tanda sesuai kuadran; (4) hitung fungsi sisa dari rasio/resiprokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diketahui $\cos x = -3/5$ dengan $x$ di kuadran III. Maka $\sin x = -\sqrt{1 - 9/25} = -4/5$ (tanda minus wajib karena kuadran III!). Sehingga $\tan x = (-4/5)/(-3/5) = +4/3$, $\sec x = -5/3$, $\csc x = -5/4$, dan $\cot x = 3/4$. Latihan: cari nilai kelima fungsi lainnya jika $\tan x = -5/12$ dan $\sin x \gt 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya digunakan untuk nilai tunggal pada kuadran yang ditentukan; tidak membahas solusi umum sudut $\theta$ (Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kegunaan praktis identitas Pythagoras tanpa menggambar segitiga siku-siku manual.</p>

  <h4>Kesalahan umum</h4>
  <p>Otomatis mengambil akar positif $\sqrt{1 - \cos^2 x}$ walaupun soal secara tegas menyebut sudut berada di kuadran III atau IV.</p>
  </details>

  <details>
  <summary><h3>E. Pemfaktoran selisih kuadrat dari bentuk Pythagoras</h3></summary>

  <p><strong>Catatan:</strong> Mengubah ekspresi kuadrat maupun pangkat empat menjadi hasil kali faktor-faktor sederhana yang mudah dicoret.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah ekspresi kuadrat maupun pangkat empat menjadi hasil kali faktor-faktor sederhana yang mudah dicoret.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan pola aljabar $A^2 - B^2 = (A - B)(A + B)$ pada $1 - \sin^2 x$, $1 - \cos^2 x$, $\sec^2 x - 1$, serta $\sin^4 x - \cos^4 x$ [S3][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pola: $\sin^4 x - \cos^4 x = (\sin^2 x - \cos^2 x)(\sin^2 x + \cos^2 x) = \sin^2 x - \cos^2 x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) kenali bentuk pangkat genap ($2$ atau $4$) yang dipisahkan tanda kurang; (2) faktorkan sebagai selisih kuadrat; (3) ganti faktor $\sin^2 + \cos^2$, $\sec^2 - \tan^2$, atau $\csc^2 - \cot^2$ dengan angka $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{1 - \cos^2 x}{1 + \cos x} = \dfrac{(1 - \cos x)(1 + \cos x)}{1 + \cos x} = 1 - \cos x$ (syarat $\cos x \neq -1$). Latihan: sederhanakan $\dfrac{\sec^4 x - \tan^4 x}{\sec^2 x + \tan^2 x}$ dan nyatakan domainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemfaktoran polinomial berderajat tinggi umum berada di cabang Aljabar; di sini difokuskan pada interaksi langsung dengan identitas Pythagoras.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik penyederhanaan inti yang terus dipakai di Bab 6, 7, 9, dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah $1 - \cos x$ menjadi $\sin x$ karena lupa bahwa identitas Pythagoras hanya berlaku pada bentuk **kuadrat** $1 - \cos^2 x$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Identitas Kebalikan dan Syarat Penyebut</h2></summary>

<p><strong>Catatan:</strong> Bab ini meresmikan enam hubungan kebalikan antarfungsi trigonometri, memantau kehilangan titik domain saat perkalian resiprokal dilakukan, serta menyederhanakan pecahan bersusun [S1][S2].</p>

  <details>
  <summary><h3>A. Enam pasangan identitas kebalikan dasar</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan keenam bentuk identitas resiprokal secara berpasangan beserta domain pengecualian masing-masing.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan keenam bentuk identitas resiprokal secara berpasangan beserta domain pengecualian masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan pasangan $\sin \leftrightarrow \csc$, $\cos \leftrightarrow \sec$, dan $\tan \leftrightarrow \cot$ ditulis lengkap dengan syarat tak nol pada penyebut [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan: $\csc x = \frac{1}{\sin x}$ ($\sin x \neq 0$), $\sec x = \frac{1}{\cos x}$ ($\cos x \neq 0$), $\cot x = \frac{1}{\tan x}$ ($\sin x, \cos x \neq 0$), serta bentuk kebalikannya $\sin x = \frac{1}{\csc x}$, $\cos x = \frac{1}{\sec x}$, $\tan x = \frac{1}{\cot x}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: sebelum mengganti suatu fungsi dengan bentuk kebalikannya, pastikan penyebut baru tidak bernilai nol pada nilai $x$ yang sedang ditinjau.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sec(\pi/3) = 2 \iff \cos(\pi/3) = 1/2$. Pada $x = \pi/2$, $\cot(\pi/2) = 0$ sahih, tetapi $1/\tan(\pi/2)$ tidak terdefinisi. Latihan: tuliskan domain sahih dari identitas $\sin x = 1/\csc x$ dan $\tan x = 1/\cot x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penekanan pada perbedaan domain $\cot x = \cos x / \sin x$ dan $1/\tan x$ dirujuk singkat ke Buku 07 Bab 5.A tanpa mengulang plot grafiknya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat dasar mengubah semua fungsi ke basis sinus-kosinus pada Bab 6&ndash;7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan $\sin$ dengan $\sec$ dan $\cos$ dengan $\csc$ karena mengira awalan yang sama berarti pasangan resiprokal.</p>
  </details>

  <details>
  <summary><h3>B. Perkalian pasangan resiprokal sama dengan satu</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan hasil kali pasangan kebalikan untuk mereduksi ekspresi perkalian panjang secara instan dengan tetap mencatat domainnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hasil kali pasangan kebalikan untuk mereduksi ekspresi perkalian panjang secara instan dengan tetap mencatat domainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menganalisis bentuk $\sin x \cdot \csc x = 1$, $\cos x \cdot \sec x = 1$, dan $\tan x \cdot \cot x = 1$ beserta lubang domain yang ditimbulkannya [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas perkalian: $\sin x \csc x = 1$ ($x \neq k\pi$); $\cos x \sec x = 1$ ($x \neq \pi/2 + k\pi$); $\tan x \cot x = 1$ ($x \neq k\pi/2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyederhanaan: kelompokkan faktor-faktor yang saling berkebalikan terlebih dahulu menggunakan sifat komutatif dan asosiatif perkalian, lalu ganti tiap pasangan dengan $1$ sambil mencatat syarat pengecualian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\tan(2x)\cdot\sin(x)\cdot\cot(2x)\cdot\csc(x) = (\tan 2x \cot 2x)(\sin x \csc x) = 1 \cdot 1 = 1$, dengan syarat $2x \neq k\pi/2$ (yakni $x \neq k\pi/4$, yang otomatis mencakup $x \neq k\pi$). Latihan: sederhanakan $\cos^2 x \cdot \sec x \cdot \csc x$ beserta syarat domainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi limit bentuk $0 \cdot \infty$ (seperti $\lim_{x \to 0} \sin x \csc x$ secara formal); cukup nilai fungsi pada domain sahih.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat verifikasi berantai pada Bab 11 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan $\sin x \cdot \csc x$ menjadi $1$ dan melupakan bahwa pada $x = 0$ hasil kali tersebut berbentuk $0 \cdot \text{tak terdefinisi}$.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah ekspresi fungsi ke basis sinus dan kosinus</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan identitas kebalikan untuk menstandarkan ekspresi campuran $\sec, \csc, \tan, \cot$ ke dalam dua fungsi utama $\sin$ dan $\cos$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas kebalikan untuk menstandarkan ekspresi campuran $\sec, \csc, \tan, \cot$ ke dalam dua fungsi utama $\sin$ dan $\cos$.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa konversi ke $\sin$ dan $\cos$ mengurangi jumlah simbol berbeda dari enam menjadi hanya dua, sehingga struktur pembilang dan penyebut mudah disederhanakan [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta konversi: $\sec \to 1/\cos$, $\csc \to 1/\sin$, $\tan \to \sin/\cos$, $\cot \to \cos/\sin$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah standar: (1) ganti seluruh $\sec, \csc, \tan, \cot$ dengan pecahan $\sin/\cos$; (2) samakan penyebut bila ada penjumlahan/pengurangan; (3) kalikan pembilang dan penyebut oleh penyebut sekutu terkecil (KPK).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\dfrac{\sec x}{\csc x} = \dfrac{1/\cos x}{1/\sin x} = \dfrac{\sin x}{\cos x} = \tan x$ (syarat $\sin x \neq 0$ dan $\cos x \neq 0$). Latihan: ubah $\sec x \cdot \cot x$ dan $\dfrac{\csc x}{\tan x + \cot x}$ ke bentuk $\sin/\cos$ lalu sederhanakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ini sangat andal sebagai strategi cadangan, meski pada beberapa soal kuadrat justru lebih cepat memakai identitas Pythagoras $\sec^2/\csc^2$ langsung (Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi strategi nomor satu pada verifikasi satu ruas di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $\sec x + \csc x$ menjadi $\frac{1}{\cos x + \sin x}$ (kesalahan fatal menjumlahkan penyebut pecahan).</p>
  </details>

  <details>
  <summary><h3>D. Menyederhanakan pecahan bersusun dengan resiprokal</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kekeliruan urutan pembagian pada pecahan kompleks yang memuat kombinasi $\sec, \csc, \tan, \cot$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kekeliruan urutan pembagian pada pecahan kompleks yang memuat kombinasi $\sec, \csc, \tan, \cot$.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan aturan $\dfrac{a/b}{c/d} = \dfrac{ad}{bc}$ serta teknik mengalikan pembilang dan penyebut oleh $\sin x \cos x$ secara seragam [S3][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pembersih umum: kalikan pembilang dan penyebut pecahan bersusun oleh KPK seluruh penyebut kecil (sering kali $\sin x$, $\cos x$, atau $\sin x \cos x$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur cepat: (1) kenali semua penyebut internal; (2) kalikan seluruh pembilang utama dan seluruh penyebut utama dengan faktor pembersih yang sama; (3) periksa apakah hasilnya dapat difaktorkan atau memakai Pythagoras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{\sec x + \csc x}{\tan x + \cot x}$. Kalikan pembilang dan penyebut oleh $\sin x \cos x$: pembilang menjadi $\sin x + \cos x$, penyebut menjadi $\sin^2 x + \cos^2 x = 1$. Hasil akhir: $\sin x + \cos x$ (dengan $\sin x \cos x \neq 0$). Latihan: gunakan metode faktor pembersih untuk $\dfrac{1 - \sec x}{1 - \cos x}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila faktor pengali tidak bernilai nol pada domain yang diuji.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan efisiensi aljabar untuk Bab 6 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya salah satu suku di pembilang oleh faktor pembersih ketika pembilang terdiri atas dua suku yang dijumlahkan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan singkat membedakan resiprokal dan invers fungsi</h3></summary>

  <p><strong>Catatan:</strong> Mempertegas perbedaan notasi agar pembaca tidak pernah tertukar antara $1/\sin x$ ($\csc x$) dan $\arcsin x$ ($\sin^{-1} x$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertegas perbedaan notasi agar pembaca tidak pernah tertukar antara $1/\sin x$ ($\csc x$) dan $\arcsin x$ ($\sin^{-1} x$).</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan nilai numerik pada $x = \pi/6$: $(\sin(\pi/6))^{-1} = 1/(1/2) = 2$, sedangkan $\sin^{-1}(1/2) = \pi/6 \approx 0{,}524$ [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku: resiprokal $= (\sin x)^{-1} = \dfrac{1}{\sin x} = \csc x$; fungsi invers $= \arcsin x$ atau $\sin^{-1} x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran cepat: masukkan sebuah bilangan $y = 1/2$ ke dalam dua ekspresi berbeda dan bandingkan apakah keluarannya berupa rasio bilangan ($\ge 1$ atau $\le -1$) atau berupa sudut dalam radian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(\cos(\pi/3))^{-1} = (1/2)^{-1} = 2 = \sec(\pi/3)$, sedangkan $\cos^{-1}(1/2) = \pi/3 \approx 1{,}047$ rad. Latihan: evaluasi dan bandingkan $(\tan(\pi/4))^{-1}$ dengan $\tan^{-1}(\pi/4)$ (cukup jelaskan jenis keluarannya).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sifat dan grafik fungsi invers merupakan hak penuh Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keakuratan simbol yang ditekankan sejak Bab 1 dan berlanjut ke Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\sec x = \cos^{-1} x$ sebagai identitas kebalikan padahal kedua fungsi tersebut memiliki domain dan kisaran yang sama sekali berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Identitas Hasil Bagi dan Keterkaitannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan identitas hasil bagi $\tan x = \sin x/\cos x$ dan $\cot x = \cos x/\sin x$ beserta variasi perkalian, pembagian silang, dan kombinasi langsung dengan identitas Pythagoras [S1][S4].</p>

  <details>
  <summary><h3>A. Identitas hasil bagi tangen dan kotangen</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan dua identitas hasil bagi beserta domain masing-masing sebagai alat pengubah utama antara fungsi linear dan rasio.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan dua identitas hasil bagi beserta domain masing-masing sebagai alat pengubah utama antara fungsi linear dan rasio.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan $\tan x = \dfrac{\sin x}{\cos x}$ ($\cos x \neq 0$) dan $\cot x = \dfrac{\cos x}{\sin x}$ ($\sin x \neq 0$) serta menurunkan identitas hasil bagi resiprokal $\tan x = \dfrac{\sec x}{\csc x}$ [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas hasil bagi utama: $\tan x = \dfrac{\sin x}{\cos x}$; $\cot x = \dfrac{\cos x}{\sin x}$. Bentuk turunan resiprokal: $\tan x = \dfrac{\sec x}{\csc x}$, $\cot x = \dfrac{\csc x}{\sec x}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi bentuk turunan: ganti $\sec x / \csc x = (1/\cos x)/(1/\sin x) = \sin x / \cos x = \tan x$ (syarat tambahan $\sin x \neq 0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/3$, $\sec(\pi/3)/\csc(\pi/3) = 2 / (2\sqrt{3}/3) = 3/\sqrt{3} = \sqrt{3} = \tan(\pi/3)$. Latihan: buktikan $\sin x \cdot \cot x = \cos x$ beserta syarat domainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derivasi identitas hasil bagi sudut ganda $\tan(2x)$ (cakupan Buku 12).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi identitas kebalikan dari Bab 3 menjadi perangkat konversi penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\tan x = \cos x / \sin x$ (rumus kotangen) atau menganggap domain $\sec x/\csc x$ identik dengan domain $\tan x$ tanpa mengecualikan $x = k\pi$.</p>
  </details>

  <details>
  <summary><h3>B. Penataan ulang perkalian untuk mengeliminasi penyebut</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan bentuk $\sin x = \tan x \cos x$ dan $\cos x = \cot x \sin x$ untuk menghapus pecahan dalam penyederhanaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan bentuk $\sin x = \tan x \cos x$ dan $\cos x = \cot x \sin x$ untuk menghapus pecahan dalam penyederhanaan.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan kapan mengganti $\sin x$ menjadi $\tan x \cos x$ membantu memfaktorkan ekspresi yang bercampur antara $\tan$ dan $\sin$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk bebas pecahan: $\sin x = \tan x \cos x$ ($\cos x \neq 0$); $\cos x = \cot x \sin x$ ($\sin x \neq 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pakai: bila sebuah suku memuat $\tan x$ dan suku lain memuat $\sin x$, ubah $\tan x$ ke $\sin x/\cos x$ atau tulis $\sin x = \tan x \cos x$ lalu keluarkan faktor sekutu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: faktorkan $\sin x + \tan x = \tan x \cos x + \tan x = \tan x (\cos x + 1)$ (syarat $\cos x \neq 0$). Latihan: faktorkan $\cos x - \cot x$ dengan cara serupa dan tuliskan syarat domainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan penting: bentuk akhir tetap wajib memuat pengecualian $\cos x \neq 0$ walaupun tidak tampak penyebutnya secara kasat mata.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju teknik pemfaktoran pada Bab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dua suku berbeda dengan $\cos x$ tanpa mengalikannya kembali atau tanpa menyeimbangkan penyebut.</p>
  </details>

  <details>
  <summary><h3>C. Penjumlahan tangen dan kotangen menjadi hasil kali sekan-kosekan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan salah satu identitas hasil bagi gabungan paling sering muncul: $\tan x + \cot x = \sec x \csc x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan salah satu identitas hasil bagi gabungan paling sering muncul: $\tan x + \cot x = \sec x \csc x$.</p>

  <h4>Poin bahasan</h4>
  <p>Menyamakan penyebut $\dfrac{\sin x}{\cos x} + \dfrac{\cos x}{\sin x} = \dfrac{\sin^2 x + \cos^2 x}{\sin x \cos x} = \dfrac{1}{\sin x \cos x} = \sec x \csc x$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas klasik: $\tan x + \cot x = \sec x \csc x$ untuk seluruh $x \neq k\pi/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) ubah $\tan$ dan $\cot$ ke rasio $\sin/\cos$; (2) samakan penyebut menjadi $\sin x \cos x$; (3) pakai identitas Pythagoras $\sin^2 x + \cos^2 x = 1$; (4) pecah $1/(\sin x \cos x) = (1/\cos x)(1/\sin x) = \sec x \csc x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji pada $x = \pi/6$: $\tan(\pi/6) + \cot(\pi/6) = \frac{\sqrt{3}}{3} + \sqrt{3} = \frac{4\sqrt{3}}{3}$. Sementara $\sec(\pi/6)\csc(\pi/6) = \frac{2\sqrt{3}}{3} \cdot 2 = \frac{4\sqrt{3}}{3}$. Cocok! Latihan: sederhanakan bentuk selisihnya $\tan x - \cot x$ menjadi satu pecahan tunggal dalam $\sin x$ dan $\cos x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan rumus sudut rangkap $\sin(2x) = 2\sin x\cos x$ karena materi tersebut milik Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kolaborasi langsung identitas hasil bagi (Bab 4), Pythagoras (Bab 2), dan kebalikan (Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan $\tan x + \cot x$ menjadi $1$ karena tertukar dengan identitas perkalian $\tan x \cdot \cot x = 1$.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk kuadrat hasil bagi dan hubungannya dengan sekan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan manipulasi cepat $\tan^2 x = \dfrac{\sin^2 x}{\cos^2 x} = \dfrac{1 - \cos^2 x}{\cos^2 x} = \sec^2 x - 1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan manipulasi cepat $\tan^2 x = \dfrac{\sin^2 x}{\cos^2 x} = \dfrac{1 - \cos^2 x}{\cos^2 x} = \sec^2 x - 1$.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan keterkaitan melingkar yang konsisten antara identitas hasil bagi dan dua identitas Pythagoras sekunder [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas kuadrat hasil bagi: $\tan^2 x = \dfrac{\sin^2 x}{\cos^2 x}$ dan $\cot^2 x = \dfrac{\cos^2 x}{\sin^2 x}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: pecah pecahan $\dfrac{1 - \cos^2 x}{\cos^2 x}$ menjadi $\dfrac{1}{\cos^2 x} - \dfrac{\cos^2 x}{\cos^2 x} = \sec^2 x - 1$ untuk memperlihatkan asal mula identitas Pythagoras Bab 2.B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\tan^2 x \cdot \cos^2 x = \frac{\sin^2 x}{\cos^2 x}\cdot\cos^2 x = \sin^2 x$ (syarat $\cos x \neq 0$). Latihan: sederhanakan $(\tan^2 x + 1)\cos^2 x$ dengan dua cara berbeda (langsung ke Pythagoras dan lewat hasil bagi).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada manipulasi aljabar pangkat dua; bentuk turun pangkat (mengubah $\sin^2 x$ ke $\cos(2x)$) milik Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kohesi antara Bab 2, 3, dan 4 sebelum masuk ke paritas sudut negatif Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\dfrac{1 - \cos^2 x}{\cos^2 x}$ dapat dicoret $\cos^2 x$-nya sehingga salah menghasilkan $1 - 1 = 0$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat konversi hasil bagi pada ekspresi bersarang</h3></summary>

  <p><strong>Catatan:</strong> Melatih kecepatan mengubah kombinasi $\tan, \cot, \sin, \cos$ bertingkat menjadi satu fungsi tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan mengubah kombinasi $\tan, \cot, \sin, \cos$ bertingkat menjadi satu fungsi tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan variasi ekspresi bertipe soal ujian pra-kalkulus yang menguji ketelitian pembagian pecahan dan syarat penyebut [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola uji: $\dfrac{\tan x}{1 + \tan^2 x} = \sin x \cos x$ (dengan $\cos x \neq 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: ganti penyebut $1 + \tan^2 x$ dengan $\sec^2 x = 1/\cos^2 x$, ganti $\tan x$ dengan $\sin x / \cos x$, lalu kalikan pembilang dengan kebalikan penyebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\dfrac{\tan x}{1 + \tan^2 x} = \dfrac{\sin x / \cos x}{1 / \cos^2 x} = \dfrac{\sin x}{\cos x} \cdot \cos^2 x = \sin x \cos x$. Uji $x = \pi/4$: $\frac{1}{1+1} = \frac{1}{2}$ dan $\frac{\sqrt{2}}{2}\cdot\frac{\sqrt{2}}{2} = \frac{1}{2}$. Latihan: sederhanakan $\dfrac{\cot x}{1 + \cot^2 x}$ dan $\dfrac{\tan x - \sin x}{\tan x}$ menjadi ekspresi paling sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Setiap soal latihan mensyaratkan penulisan domain yang hilang akibat pencoretan faktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pilar hasil bagi dan menyiapkan transisi menuju identitas sudut negatif di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai bentuk sudut rangkap $\frac{1}{2}\sin(2x)$ padahal batas buku ini masih pada fungsi sudut tunggal $x$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Identitas Sudut Negatif dan Paritas Fungsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan keenam identitas genap-ganjil untuk argumen $-x$ dan menunjukkannya secara konsisten pada lingkaran satuan, lengkap dengan cara menormalkan bentuk $b - a$ atau $-x$ dalam pembuktian identitas [S1][S2].</p>

  <details>
  <summary><h3>A. Pembuktian identitas genap-ganjil pada lingkaran satuan</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan tanda keluaran seluruh enam fungsi trigonometri ketika sudut $x$ diganti dengan $-x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan tanda keluaran seluruh enam fungsi trigonometri ketika sudut $x$ diganti dengan $-x$.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan titik $(\cos x, \sin x)$ dengan titik pantulnya terhadap sumbu-$x$, yaitu $(\cos(-x), \sin(-x)) = (\cos x, -\sin x)$, lalu menurunkan keempat fungsi lainnya [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi genap: $\cos(-x) = \cos x$, $\sec(-x) = \sec x$. Fungsi ganjil: $\sin(-x) = -\sin x$, $\csc(-x) = -\csc x$, $\tan(-x) = -\tan x$, $\cot(-x) = -\cot x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan: (1) pastikan $\cos(-x) = \cos x$ dan $\sin(-x) = -\sin x$ dari simetri sumbu-$x$; (2) hitung $\tan(-x) = \sin(-x)/\cos(-x) = -\tan x$; (3) terapkan kebalikan untuk $\sec, \csc, \cot$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\cos(-\pi/3) = 1/2 = \cos(\pi/3)$, sedangkan $\sin(-\pi/3) = -\sqrt{3}/2 = -\sin(\pi/3)$. Pada fungsi tangen, $\tan(-\pi/4) = -1 = -\tan(\pi/4)$. Latihan: buktikan secara aljabar bahwa $\cot(-x) = -\cot x$ dan $\sec(-x) = \sec x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan sifat simetri kurva secara visual sudah dibahas pada Buku 06&ndash;07; di sini fokusnya adalah manipulasi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat wajib sebelum memulai penyederhanaan ekspresi campuran pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik tanda minus keluar dari $\cos(-x)$ menjadi $-\cos x$ karena menganggap semua fungsi trigonometri bersifat ganjil.</p>
  </details>

  <details>
  <summary><h3>B. Menangani argumen negatif dalam bentuk pangkat genap</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kuadrat atau pangkat genap menghapus tanda negatif hasil identitas ganjil secara otomatis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana kuadrat atau pangkat genap menghapus tanda negatif hasil identitas ganjil secara otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan $\sin^2(-x) = (-\sin x)^2 = \sin^2 x$ dengan $\sin^3(-x) = (-\sin x)^3 = -\sin^3 x$ agar pembaca berhati-hati pada eksponen [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pangkat: untuk bilangan bulat $n$, $\sin^{2n}(-x) = \sin^{2n} x$ dan $\sin^{2n+1}(-x) = -\sin^{2n+1} x$. Demikian pula untuk $\tan, \cot, \csc$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: selalu tulis $\sin^k(-x) = (\sin(-x))^k = (-\sin x)^k$, lalu terapkan aturan tanda $(-1)^k$ sebelum menyederhanakan suku lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\sin^2(-x) + \cos^2(-x) = (-\sin x)^2 + (\cos x)^2 = \sin^2 x + \cos^2 x = 1$. Pada pangkat ganjil, $\tan^3(-x) + \tan^3(x) = -\tan^3 x + \tan^3 x = 0$. Latihan: sederhanakan $\tan^2(-x) - \sec^2(-x)$ dan $\sin(-x)\cos(-x) + \sin x \cos x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk pangkat bilangan bulat positif; pangkat pecahan dibatasi oleh domain akar riil.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan tanda saat membuktikan identitas berderajat genap dan ganjil di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\tan^2(-x) = -\tan^2 x$ akibat mengeluarkan tanda minus melewati tanda pangkat kuadrat.</p>
  </details>

  <details>
  <summary><h3>C. Pembalikan selisih sudut di dalam argumen</h3></summary>

  <p><strong>Catatan:</strong> Mengubah argumen seperti $(-\theta)$ atau $(a - b)$ menjadi bentuk standar $(b - a)$ memakai paritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah argumen seperti $(-\theta)$ atau $(a - b)$ menjadi bentuk standar $(b - a)$ memakai paritas.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa $\cos(a - b) = \cos(b - a)$ sementara $\sin(a - b) = -\sin(b - a)$ dan $\tan(a - b) = -\tan(b - a)$ [S3][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pembalikan: karena $a - b = -(b - a)$, maka $\cos(a - b) = \cos(b - a)$ dan $\sin(a - b) = -\sin(b - a)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah normalisasi: (1) faktorkan $-1$ dari dalam argumen menjadi $-(b - a)$; (2) terapkan identitas genap-ganjil untuk mengurus tanda minus tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan bahwa $\dfrac{\sin(\theta - \pi/2)}{\cos(\theta - \pi/2)} = -\dfrac{\sin(\pi/2 - \theta)}{\cos(\pi/2 - \theta)} = -\tan(\pi/2 - \theta) = -\cot\theta$. Latihan: sederhanakan $\sec(b - a)\cos(a - b)$ dan $\sin(u - v) + \sin(v - u)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan rumus selisih sudut $\sin(a-b) = \sin a\cos b - \cos a\sin b$ karena ekspansi tersebut milik Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat membantu pada verifikasi identitas sudut komplementer di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\sin(a - b) = \sin(b - a)$ atau menuliskan $\sin(\pi/2 - x) = -\sin(x - \pi/2)$ lalu lupa membuang minus di kosinus.</p>
  </details>

  <details>
  <summary><h3>D. Menormalkan ekspresi campuran sudut positif dan negatif</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan aturan praktis: sebelum melakukan pemfaktoran atau Pythagoras, ubah seluruh argumen $-x$ menjadi $+x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan praktis: sebelum melakukan pemfaktoran atau Pythagoras, ubah seluruh argumen $-x$ menjadi $+x$.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa langkah normalisasi paritas di baris pertama pembuktian sering kali langsung membuat suku-suku saling meniadakan [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan baku: (1) Normalkan semua $-x \to x$ via paritas; (2) Terapkan kebalikan/hasil bagi; (3) Terapkan Pythagoras dan aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: pindai ekspresi dari kiri ke kanan, tandai setiap kemunculan $-x$, ganti satu per satu dengan fungsi dari $+x$, lalu periksa penyederhanaan yang muncul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{\sin(-x)\cos(-x)}{\tan(-x)} = \dfrac{(-\sin x)(\cos x)}{-\tan x} = \dfrac{\sin x \cos x}{\sin x / \cos x} = \cos^2 x$ (syarat $\sin x \neq 0, \cos x \neq 0$). Latihan: sederhanakan $\dfrac{1 + \cot(-x)}{1 + \tan(-x)}$ dan $\csc(-x) + \sec(-x)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bila semua suku dalam ekspresi sudah memakai sudut $-x$ yang seragam, terkadang tidak perlu diubah sampai akhir; normalisasi paling wajib saat $+x$ dan $-x$ tercampur.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur pembuka standar pada Bab 6&ndash;8.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencoba menggabungkan $\sin(-x)$ dan $\sin x$ tanpa mengubah $\sin(-x)$ menjadi $-\sin x$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Uji paritas fungsi komposit dan kombinasi trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan identitas sudut negatif untuk mengklasifikasikan apakah ekspresi gabungan bersifat genap, ganjil, atau bukan keduanya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas sudut negatif untuk mengklasifikasikan apakah ekspresi gabungan bersifat genap, ganjil, atau bukan keduanya.</p>

  <h4>Poin bahasan</h4>
  <p>Menguji $f(-x)$ terhadap $f(x)$ dan $-f(x)$ pada ekspresi seperti $x\sin x$, $\tan x / x$, dan $\sin x + \cos x$ [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji paritas: genap bila $f(-x) = f(x)$; ganjil bila $f(-x) = -f(x)$; bukan keduanya bila tidak memenuhi keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: (1) substitusi seluruh $x$ dengan $-x$; (2) sederhanakan dengan identitas genap-ganjil; (3) bandingkan hasil akhir secara utuh terhadap $f(x)$ dan $-f(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $f(x) = \sec x \cdot \tan x$: $f(-x) = \sec(-x)\tan(-x) = (\sec x)(-\tan x) = -f(x)$ (ganjil). Uji $g(x) = \sin x + \cos x$: $g(-x) = -\sin x + \cos x$ (bukan genap maupun ganjil). Latihan: tentukan paritas dari (a) $\cos x + \sec x$, (b) $\sin x \cdot \cot x$, (c) $\sin^3 x \cdot \csc x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan paritas ini hanya secara aljabar; visualisasi sumbu simetri telah dibahas pada Buku 06&ndash;07.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup lima pilar dasar identitas sebelum masuk ke teknik manipulasi ekspresi di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa jumlah dua fungsi ganjil-genap ($\sin x + \cos x$) selalu bersifat ganjil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Menyederhanakan Bentuk Trigonometri</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih empat teknik aljabar utama khusus konteks trigonometri: menyamakan penyebut, pemfaktoran, konversi ke sinus-kosinus, dan pengalian dengan bentuk sekawan [S1][S3][S4].</p>

  <details>
  <summary><h3>A. Menyamakan penyebut pecahan trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan dua pecahan atau lebih yang memiliki penyebut fungsi trigonometri berbeda menjadi satu pecahan tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan dua pecahan atau lebih yang memiliki penyebut fungsi trigonometri berbeda menjadi satu pecahan tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan pola $\dfrac{A}{B} \pm \dfrac{C}{D} = \dfrac{AD \pm BC}{BD}$ dan langsung memantau munculnya identitas Pythagoras pada pembilang [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pola: $\dfrac{1}{1 - \sin x} + \dfrac{1}{1 + \sin x} = \dfrac{(1 + \sin x) + (1 - \sin x)}{(1 - \sin x)(1 + \sin x)} = \dfrac{2}{1 - \sin^2 x} = \dfrac{2}{\cos^2 x} = 2\sec^2 x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) pastikan tidak ada faktor persekutuan yang terlewat; (2) kalikan pembilang secara silang dengan tetap menjaga tanda kurung di sekitar suku negatif; (3) sederhanakan pembilang dan penyebut memakai Pythagoras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{\cos x}{1 + \sin x} + \dfrac{1 + \sin x}{\cos x}$. KPK adalah $\cos x(1+\sin x)$. Pembilang menjadi $\cos^2 x + (1 + 2\sin x + \sin^2 x) = 2 + 2\sin x = 2(1 + \sin x)$. Coret $(1+\sin x)$ memberi $2/\cos x = 2\sec x$ (syarat $\cos x \neq 0$, otomatis $1+\sin x \neq 0$). Latihan: sederhanakan $\dfrac{1}{\sec x - 1} - \dfrac{1}{\sec x + 1}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan pecahan aljabar berpenyebut fungsi dasar; dekomposisi pecahan parsial berada di cabang Aljabar/Kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi keterampilan taktis yang langsung dipakai dalam pembuktian satu ruas Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mendistribusikan tanda kurang pada seluruh pembilang pecahan kedua saat menyamakan penyebut.</p>
  </details>

  <details>
  <summary><h3>B. Mengalikan dengan bentuk sekawan (konjugat)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan bentuk sekawan $1 \pm \sin x$, $1 \pm \cos x$, atau $\sec x \pm \tan x$ untuk menciptakan selisih kuadrat Pythagoras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan bentuk sekawan $1 \pm \sin x$, $1 \pm \cos x$, atau $\sec x \pm \tan x$ untuk menciptakan selisih kuadrat Pythagoras.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa perkalian pembilang dan penyebut dengan sekawan $1 + \cos x$ mengubah penyebut menjadi $1 - \cos^2 x = \sin^2 x$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan sekawan populer: $(1 - \sin x)(1 + \sin x) = \cos^2 x$; $(1 - \cos x)(1 + \cos x) = \sin^2 x$; $(\sec x - \tan x)(\sec x + \tan x) = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aplikasi: (1) identifikasi suku binomial $1 \pm \sin x$ atau $1 \pm \cos x$ di penyebut atau pembilang; (2) kalikan pembilang dan penyebut oleh sekawannya; (3) **jangan langsung kembangkan** faktor yang bukan pasangan sekawan agar faktor dapat dicoret.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ubah $\dfrac{\sin x}{1 - \cos x}$ dengan mengalikan $\dfrac{1 + \cos x}{1 + \cos x}$: hasil $= \dfrac{\sin x (1 + \cos x)}{1 - \cos^2 x} = \dfrac{\sin x(1 + \cos x)}{\sin^2 x} = \dfrac{1 + \cos x}{\sin x} = \csc x + \cot x$ (syarat $\sin x \neq 0$). Latihan: terapkan teknik sekawan pada $\dfrac{\cos x}{1 + \sin x}$ dan $\dfrac{1}{\csc x - \cot x}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan domain: sekawan yang dikalikan tidak boleh bernilai nol pada nilai $x$ yang ditinjau.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu trik paling kuat untuk mengubah penyebut binomial menjadi monomial tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengembangkan pembilang $\sin x(1 + \cos x)$ terlalu dini sehingga tidak melihat bahwa $\sin x$ dapat langsung dicoret terhadap $\sin^2 x$.</p>
  </details>

  <details>
  <summary><h3>C. Pemfaktoran faktor sekutu dan bentuk kuadratik</h3></summary>

  <p><strong>Catatan:</strong> Menangani ekspresi trigonometri sebagai polinomial dalam variabel substitusi $u = \sin x$, $u = \cos x$, atau $u = \tan x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani ekspresi trigonometri sebagai polinomial dalam variabel substitusi $u = \sin x$, $u = \cos x$, atau $u = \tan x$.</p>

  <h4>Poin bahasan</h4>
  <p>Melatih pengenalan pola $u^2 + bu + c$, selisih kuadrat, dan penarikan faktor sekutu (FPB) tanpa terintimidasi simbol fungsi trigonometri [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi mental: $\cos^2 x - 5\cos x + 6 = (\cos x - 2)(\cos x - 3)$ dengan $u = \cos x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemfaktoran: (1) pastikan ekspresi dinyatakan dalam satu jenis fungsi yang sama (ubah memakai Pythagoras bila perlu); (2) lakukan substitusi $u$ di kertas buram; (3) faktorkan aljabar seperti biasa; (4) kembalikan $u$ ke fungsi aslinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{\sin^2 x - 2\sin x + 1}{\sin x - 1} = \dfrac{(\sin x - 1)^2}{\sin x - 1} = \sin x - 1$ (syarat $\sin x \neq 1$). Pada kasus campuran, ubah $2\sin^2 x + \cos x - 1 = 2(1 - \cos^2 x) + \cos x - 1 = -2\cos^2 x + \cos x + 1 = (1 - \cos x)(2\cos x + 1)$. Latihan: faktorkan $\tan^2 x + 3\tan x + 2$ dan $\sec^2 x - \sec x - 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencari akar atau penyelesaian $= 0$; pencarian solusi sudutnya menjadi tugas Buku 14.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keterkaitan erat keterampilan pemfaktoran cabang Aljabar dengan efisiensi identitas trigonometri.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret suku pada $\dfrac{\sin^2 x - 1}{\sin x - 1}$ secara serampangan menjadi $\sin x - 1$ alih-alih hasil yang benar $\sin x + 1$.</p>
  </details>

  <details>
  <summary><h3>D. Strategi memilih substitusi antara Pythagoras dan sinus-kosinus</h3></summary>

  <p><strong>Catatan:</strong> Membangun intuisi cepat untuk memilih jalur penyederhanaan terpendek dari beberapa opsi yang sama benarnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun intuisi cepat untuk memilih jalur penyederhanaan terpendek dari beberapa opsi yang sama benarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan dua jalur untuk $\sec^2 x \cot^2 x - \cot^2 x$: jalur pemfaktoran+Pythagoras (2 langkah) vs jalur ubah semua ke $\sin/\cos$ (4 langkah) [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Heuristik pilihan: bila muncul pangkat genap bersama ($\sin^2/\cos^2$ atau $\sec^2/\tan^2$), prioritaskan faktor+Pythagoras; bila muncul campuran lebih dari dua fungsi berpangkat satu, prioritaskan ubah ke $\sin/\cos$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi jalur: sebelum menulis baris pertama, amati apakah ada faktor bersama atau identitas Pythagoras langsung; pilih jalur yang paling cepat menurunkan jumlah jenis fungsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\sec^2 x \cot^2 x - \cot^2 x$: tarik $\cot^2 x(\sec^2 x - 1) = \cot^2 x \cdot \tan^2 x = 1$ (domain $\sin x \cos x \neq 0$). Hanya dua langkah! Latihan: selesaikan $\csc^2 x \tan^2 x - \tan^2 x$ dengan jalur terpendek lalu konfirmasi dengan konversi $\sin/\cos$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua jalur tetap sahih secara matematis; heuristik hanya membantu efisiensi waktu pengerjaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih pengambilan keputusan yang sangat berguna pada soal kompleks Bab 11 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah setiap soal ke $\sin/\cos$ secara mekanis sehingga terjebak dalam pecahan bersusun panjang yang mudah salah hitung.</p>
  </details>

  <details>
  <summary><h3>E. Latihan integrasi menyederhanakan hingga bentuk paling ringkas</h3></summary>

  <p><strong>Catatan:</strong> Mengukur penguasaan pembaca dengan kriteria bahwa hasil akhir tidak memuat penyebut bila dapat dihilangkan dan memakai sesedikit mungkin jenis fungsi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur penguasaan pembaca dengan kriteria bahwa hasil akhir tidak memuat penyebut bila dapat dihilangkan dan memakai sesedikit mungkin jenis fungsi.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan paket soal berjenjang dengan kunci pemeriksaan domain dan uji numerik pada $x = \pi/6$ atau $\pi/4$ [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria 'bentuk paling sederhana': sedikit suku, sedikit fungsi berbeda, tanpa pecahan bersusun, serta bebas akar tak perlu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) sederhanakan ekspresi; (2) catat seluruh syarat domain dari setiap langkah yang mengandung pembagian; (3) uji ekspresi awal dan ekspresi akhir pada satu sudut aman seperti $x = \pi/3$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{1 - \cos^2 x}{\sin x} + \cos x \tan x = \dfrac{\sin^2 x}{\sin x} + \sin x = 2\sin x$ (syarat $\sin x \neq 0, \cos x \neq 0$). Uji $x = \pi/6$: $1 - \cos^2(\pi/6) = 1 - 3/4 = 1/4$, sehingga ruas awal bernilai $\frac{1/4}{1/2} + \frac{\sqrt{3}}{2}\cdot\frac{\sqrt{3}}{3} = \frac{1}{2} + \frac{1}{2} = 1$, sama persis dengan $2\sin(\pi/6) = 1$. Latihan: sederhanakan (a) $(\sec x - \cos x)\cot x$, (b) $\dfrac{\tan^2 x}{\sec x - 1} - 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan verifikasi mandiri seperti di contoh menegaskan pentingnya uji numerik sebagai jaring pengaman terhadap salah hitung aritmetika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab teknik penyederhanaan sebelum beralih ke teknik pembuktian identitas penuh di Bab 7&ndash;8.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti di bentuk pecahan bersusun yang sebenarnya masih bisa dipangkas menjadi satu fungsi tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Teknik Verifikasi Identitas dari Satu Ruas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan strategi pembuktian paling bersih dan standar dalam buku teks akademik: memulai dari ruas yang lebih rumit dan menurunkannya langkah demi langkah sampai identik persis dengan ruas yang lebih sederhana [S1][S2][S4].</p>

  <details>
  <summary><h3>A. Memilih ruas yang lebih rumit sebagai titik awal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan alasan logis mengapa jauh lebih mudah menyederhanakan ekspresi kompleks menjadi ekspresi ringkas daripada memperumit ekspresi ringkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan logis mengapa jauh lebih mudah menyederhanakan ekspresi kompleks menjadi ekspresi ringkas daripada memperumit ekspresi ringkas.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan dua arah pembuktian untuk identitas $\sec x - \cos x = \sin x \tan x$: mulai dari kiri (mengurangi dua suku menjadi pecahan) vs mulai dari kanan [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pemilihan: pilih ruas yang memiliki lebih banyak suku, pecahan, fungsi campuran ($\sec, \csc, \tan, \cot$), atau tanda kurung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah persiapan: tulis `Ruas Kiri = ...` (atau `Ruas Kanan = ...`), lalu identifikasi elemen target pada ruas tujuan (misal targetnya hanya memuat $\sin x$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\dfrac{\cos x}{1 - \sin x} - \tan x = \sec x$, ruas kiri jauh lebih rumit. Ubah $\tan x$ menjadi $\sin x/\cos x$, samakan penyebut $\cos x(1-\sin x)$: pembilang $\cos^2 x - \sin x + \sin^2 x = 1 - \sin x$, coret $(1-\sin x)$ memberi $1/\cos x = \sec x = \text{Ruas Kanan}$. Latihan: tentukan ruas awal terbaik untuk tiga identitas berbeda tanpa menyelesaikannya terlebih dahulu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak ada larangan memulai dari ruas kanan jika memang ruas kanan yang lebih kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan pembuka wajib bagi seluruh bukti Bab 7 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai dari ruas sederhana seperti `1` atau `\sec x` lalu kebingungan menebak faktor manipulasi apa yang harus dimunculkan.</p>
  </details>

  <details>
  <summary><h3>B. Menulis rantai kesamaan dengan alasan tiap langkah</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan disiplin dokumentasi pembuktian dua kolom atau beranotasi agar setiap transisi dapat diverifikasi pembaca lain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan disiplin dokumentasi pembuktian dua kolom atau beranotasi agar setiap transisi dapat diverifikasi pembaca lain.</p>

  <h4>Poin bahasan</h4>
  <p>Menampilkan format standar di mana setiap baris hanya menerapkan satu aturan identitas atau aljabar yang jelas (misal 'kebalikan', 'Pythagoras', 'samakan penyebut') [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format rantai: $\text{LHS} = E_1 \quad [\text{alasan 1}] = E_2 \quad [\text{alasan 2}] = \text{RHS}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dokumentasi: (1) tulis satu langkah per baris; (2) beri label singkat nama identitas di kanan baris; (3) akhiri dengan penegasan `= Ruas Kanan` dan syarat domain yang relevan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh bukti rapi untuk $\cot x + \tan x = \sec x \csc x$: baris 1 `= cos x/sin x + sin x/cos x` [hasil bagi]; baris 2 `= (cos^2 x + sin^2 x)/(sin x cos x)` [samakan penyebut]; baris 3 `= 1/(sin x cos x)` [Pythagoras]; baris 4 `= sec x csc x` [kebalikan]. Domain $x \neq k\pi/2$. Latihan: tulis bukti beranotasi lengkap untuk $(1 - \cos^2 x)(1 + \cot^2 x) = 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penulisan bukti formal beraksioma bukan target di sini; anotasi alasan ringkas sudah mencukupi standar matematika universitas tingkat awal.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah langkah melompat yang menyembunyikan kekeliruan tanda pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan tiga identitas sekaligus dalam satu baris tanpa penjelasan sehingga pembaca atau korektor tidak bisa melacak galat.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah semua fungsi ke sinus dan kosinus dalam pembuktian</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan konversi penuh $\sin/\cos$ sebagai metode pamungkas ketika strategi langsung tidak tampak jelas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan konversi penuh $\sin/\cos$ sebagai metode pamungkas ketika strategi langsung tidak tampak jelas.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa hampir seluruh identitas fundamental tereduksi menjadi manipulasi polinomial/pecahan dua variabel $(s, c)$ dengan kendala tunggal $s^2 + c^2 = 1$ [S1][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi mental: misalkan $s = \sin x$ dan $c = \cos x$ sehingga identitas menjadi pernyataan aljabar pada $(s, c)$ di atas lingkaran $s^2 + c^2 = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) ganti seluruh $\tan, \cot, \sec, \csc$ ke $s, c$; (2) sederhanakan pecahan bersusun; (3) gunakan $s^2 + c^2 = 1$ bila perlu; (4) ubah kembali ke bentuk ruas target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\dfrac{\csc x - \cot x}{\sec x - 1} = \cot x$. Ubah ke $s, c$: $\dfrac{(1/s) - (c/s)}{(1/c) - 1} = \dfrac{(1 - c)/s}{(1 - c)/c} = \dfrac{c}{s} = \cot x$ (syarat $s \neq 0, c \neq 0, c \neq 1$). Latihan: gunakan metode $s, c$ untuk membuktikan $\dfrac{\tan x + \sec x}{\cot x + \cos x} = \tan x \sec x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berhati-hati untuk selalu mencatat syarat bahwa faktor yang dicoret (seperti $1 - c$) tidak bernilai nol.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan jaring pengaman yang sangat konsisten bagi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret $(1 - \cos x)$ di pembilang dan penyebut tanpa menyadari bahwa $\cos x = 1$ ($x = 2k\pi$) membuat ekspresi awal tak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>D. Memisahkan satu pecahan menjadi beberapa suku</h3></summary>

  <p><strong>Catatan:</strong> Memecah pecahan berpenyebut tunggal (monomial) menjadi jumlah/selisih suku yang langsung cocok dengan ruas tujuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memecah pecahan berpenyebut tunggal (monomial) menjadi jumlah/selisih suku yang langsung cocok dengan ruas tujuan.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan sifat distributif $\dfrac{A \pm B}{C} = \dfrac{A}{C} \pm \dfrac{B}{C}$ yang sering menghasilkan bentuk $\sec x \pm \tan x$ atau $\csc x \pm \cot x$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pecah pecahan: $\dfrac{A + B}{C} = \dfrac{A}{C} + \dfrac{B}{C}$, namun $\dfrac{C}{A + B} \neq \dfrac{C}{A} + \dfrac{C}{B}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pakai: bila ruas kiri berbentuk pecahan berpenyebut satu suku dan ruas kanan berbentuk jumlah/selisih dua suku, segera pecah pembilangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\dfrac{1 + \sin x}{\cos x} = \sec x + \tan x$. Pecah ruas kiri menjadi $\dfrac{1}{\cos x} + \dfrac{\sin x}{\cos x} = \sec x + \tan x$ (syarat $\cos x \neq 0$). Latihan: buktikan $\dfrac{\cos x - 1}{\sin x} = \cot x - \csc x$ dan $\dfrac{\sin^2 x + \cos x}{\sin x} = \sin x + \cot x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan pernah mencoba memecah penyebut yang terdiri atas dua suku yang dijumlahkan atau dikurangkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teknik pelengkap bagi metode penyamaan penyebut (Bab 6.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Memecah penyebut secara ilegal seperti menulis $\dfrac{\cos x}{1 + \sin x} = \dfrac{\cos x}{1} + \dfrac{\cos x}{\sin x}$.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi identitas yang memuat bentuk akar kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Menangani pembuktian yang melibatkan $\sqrt{\dots}$ dengan sangat berhati-hati agar nilai mutlak $|u|$ tidak hilang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani pembuktian yang melibatkan $\sqrt{\dots}$ dengan sangat berhati-hati agar nilai mutlak $|u|$ tidak hilang.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa $\sqrt{u^2} = |u|$ dan bukan $u$, sehingga identitas seperti $\sqrt{\dfrac{1 - \sin x}{1 + \sin x}} = \dfrac{|1 - \sin x|}{|\cos x|} = \dfrac{1 - \sin x}{|\cos x|}$ memerlukan pemeriksaan tanda kuadran [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas akar sejati: $\sqrt{\cos^2 x} = |\cos x|$. Karena $-1 \le \sin x \le 1$, maka $1 - \sin x \ge 0$ selalu berlaku sehingga $|1 - \sin x| = 1 - \sin x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) kalikan isi akar dengan bentuk sekawan penyebut; (2) cabut akar sebagai nilai mutlak $|\dots|$; (3) buang tanda mutlak hanya bila faktornya dijamin tak negatif pada domain yang ditetapkan soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\sqrt{\dfrac{1 - \cos x}{1 + \cos x}} = \dfrac{1 - \cos x}{|\sin x|} = |\csc x - \cot x|$ (syarat $\sin x \neq 0$). Uji di kuadran III ($x = 7\pi/6$): $\sin x = -1/2$, $\cos x = -\sqrt{3}/2$. Karena $\sin x \lt 0$, $|\sin x| = -\sin x = 1/2$, cocok dengan tanda positif akar utama! Latihan: buktikan $\sqrt{\dfrac{1 + \cos x}{1 - \cos x}} = \csc x + \cot x$ dengan syarat domain $\sin x \gt 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas akar tanpa nilai mutlak hanya berlaku pada kuadran terbatas yang wajib disebutkan eksplisit oleh soal.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah cacat logika paling halus yang sering luput pada bukti pra-kalkulus (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\sqrt{\cos^2 x} = \cos x$ untuk semua $x$, yang jelas salah saat $x = \pi$ karena $\sqrt{(-1)^2} = +1 \neq -1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Teknik Verifikasi Identitas dari Dua Ruas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan strategi 'bekerja terpisah pada kedua ruas menuju bentuk perantara yang sama' (metode Jembatan), sekaligus menjelaskan syarat logika reversibilitas agar bukti tetap 100% sahih [S2][S4].</p>

  <details>
  <summary><h3>A. Prinsip bekerja terpisah menuju bentuk perantara yang sama</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan metode dua jalur independen ketika baik ruas kiri maupun ruas kanan sama-sama rumit dan tidak jelas mana yang harus diutamakan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan metode dua jalur independen ketika baik ruas kiri maupun ruas kanan sama-sama rumit dan tidak jelas mana yang harus diutamakan.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan diagram `LHS -> M` dan `RHS -> M`, lalu menyimpulkan `LHS = RHS` melalui sifat transitif kesamaan [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat transitif: jika $\text{LHS} = M$ (valid) dan $\text{RHS} = M$ (valid), maka $\text{LHS} = \text{RHS}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dua kolom: buat garis vertikal pemisah; kerjakan **hanya** ruas kiri di sisi kiri sampai sederhana ($M$); lalu kerjakan **hanya** ruas kanan di sisi kanan sampai persis sama dengan $M$. Tidak boleh ada suku menyeberangi garis pemisah!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\dfrac{\sec x - 1}{\tan x} = \dfrac{\tan x}{\sec x + 1}$. Jalur alternatif dua ruas menuju bentuk sinus-kosinus: Ruas kiri $= \dfrac{(1 - \cos x)/\cos x}{\sin x/\cos x} = \dfrac{1 - \cos x}{\sin x}$. Ruas kanan $= \dfrac{\sin x/\cos x}{(1 + \cos x)/\cos x} = \dfrac{\sin x}{1 + \cos x} = \dfrac{\sin x(1-\cos x)}{1-\cos^2 x} = \dfrac{1 - \cos x}{\sin x}$. Keduanya bertemu di $M = \dfrac{1 - \cos x}{\sin x}$! Latihan: gunakan dua jalur terpisah untuk membuktikan $\dfrac{1 - \tan^2 x}{1 + \tan^2 x} = \cos^2 x - \sin^2 x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Setiap langkah di kedua sisi tetap tidak boleh memindahkan suku melintasi tanda sama dengan utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi opsi pelengkap dari metode satu ruas Bab 7 saat kedua sisi terlihat sama kompleksnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan metode dua ruas dengan perkalian silang antar-ruas seolah-olah klaim awal sudah terbukti.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun ulang bukti dua ruas menjadi satu rantai lurus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara merangkai bukti dua ruas `LHS -> M <- RHS` menjadi satu rantai satu arah `LHS -> ... -> M -> ... -> RHS` agar diterima di semua rubrik penilaian ketat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara merangkai bukti dua ruas `LHS -> M <- RHS` menjadi satu rantai satu arah `LHS -> ... -> M -> ... -> RHS` agar diterima di semua rubrik penilaian ketat.</p>

  <h4>Poin bahasan</h4>
  <p>Membalik urutan langkah pada jalur kedua (dari $M$ naik kembali ke $\text{RHS}$) dan memeriksa bahwa setiap langkah dapat dibalik secara sah [S3][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konversi: bila $\text{LHS} = E_1 = M$ dan $\text{RHS} = F_1 = M$, maka $\text{LHS} = E_1 = M = F_1 = \text{RHS}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: (1) temukan bentuk perantara $M$ memakai draf dua jalur; (2) tulis jalur kiri turun ke $M$; (3) sambung dengan jalur kanan yang dibaca dari bawah ke atas; (4) pastikan tiap langkah reversibel tanpa pembagian nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pembuktian $\dfrac{\sin x}{1 - \cos x} = \csc x + \cot x$, jika draf kiri berakhir di $M = \frac{1 + \cos x}{\sin x}$ dan draf kanan berakhir di $M = \frac{1 + \cos x}{\sin x}$, maka rantai lurusnya adalah $\frac{\sin x}{1-\cos x} = \frac{1+\cos x}{\sin x} = \frac{1}{\sin x} + \frac{\cos x}{\sin x} = \csc x + \cot x$. Latihan: susun ulang draf dua ruas dari soal $\frac{1}{1-\sin x} - \frac{1}{1+\sin x} = 2\tan x\sec x$ menjadi satu rantai lurus.</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat direkomendasikan ketika dosen atau instruktur mewajibkan bukti murni satu arah.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan kemudahan eksplorasi Bab 8.A dengan kerapian logika Bab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan langkah mengkuadratkan di salah satu sisi sehingga jalur tidak dapat dibalik secara sah.</p>
  </details>

  <details>
  <summary><h3>C. Kapan metode dua ruas paling tepat digunakan</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi ciri-ciri soal yang paling cocok ditangani lewat metode dua ruas daripada memaksa satu ruas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi ciri-ciri soal yang paling cocok ditangani lewat metode dua ruas daripada memaksa satu ruas.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan ciri visual: kedua ruas memuat pecahan berbeda, kedua ruas memuat pasangan fungsi komplementer yang berbeda ($\sec/\tan$ di kiri vs $\csc/\cot$ di kanan), atau keduanya memiliki struktur simetris [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda cocok dua ruas: LHS dan RHS memiliki kompleksitas seimbang (selisih jumlah suku $\le 1$) dan himpunan fungsi yang berbeda total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemilihan: beri waktu 15 detik mengamati kedua sisi; jika menyederhanakan satu sisi ke basis $\sin/\cos$ belum terlihat jelas bagaimana membentuk sisi lain, segera beralih ke metode dua ruas menuju $\sin/\cos$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\dfrac{\sec x + 1}{\tan x} = \dfrac{\tan x}{\sec x - 1}$ atau $\tan^2 x - \sin^2 x = \tan^2 x \sin^2 x$, kedua ruas cukup terpisah sehingga menyederhanakan masing-masing ke $M = \dfrac{\sin^4 x}{\cos^2 x}$ sangat cepat dan transparan. Latihan: klasifikasikan lima soal identitas campuran apakah lebih efisien memakai satu ruas atau dua ruas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berarti metode satu ruas gagal pada soal tersebut; ini murni panduan strategi efisiensi.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu manajemen waktu pengerjaan pada paket latihan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu lama memaksakan satu ruas padahal mengubah keduanya ke basis $\sin/\cos$ langsung bertemu di tengah.</p>
  </details>

  <details>
  <summary><h3>D. Menghindari jebakan asumsi awal dan langkah tak reversibel</h3></summary>

  <p><strong>Catatan:</strong> Membedah bahaya spesifik mengalikan silang `LHS = RHS` atau mencoret faktor yang bisa bernilai nol di kedua ruas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedah bahaya spesifik mengalikan silang `LHS = RHS` atau mencoret faktor yang bisa bernilai nol di kedua ruas.</p>

  <h4>Poin bahasan</h4>
  <p>Menganalisis bukti cacat yang menghasilkan kesimpulan palsu seperti $1 = -1$ akibat pembagian nol atau mengkuadratkan pernyataan salah [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar larangan saat membuktikan `LHS = RHS`: (1) dilarang mengali silang; (2) dilarang menjumlahkan suku yang sama ke kedua ruas; (3) dilarang mengkuadratkan kedua ruas; (4) dilarang membagi kedua ruas oleh fungsi variabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji deteksi cacat bukti: jika sebuah baris bukti menulis dua ruas berdampingan dipisahkan `$=$` lalu mengubah keduanya secara serentak (seperti 'kali silang' atau 'pindah ruas'), tandai sebagai bukti tidak sahih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh klasik: klaim palsu $\cos x = -\cos x$. Bila seseorang mengkuadratkannya secara ilegal, diperoleh $\cos^2 x = \cos^2 x$ (benar!). Ini menunjukkan bahwa menurunkan kebenaran dari klaim awal sama sekali **tidak membuktikan** klaim awal. Latihan: perbaiki bukti perkalian silang pada $\dfrac{1 - \cos x}{\sin x} = \dfrac{\sin x}{1 + \cos x}$ menjadi bukti satu ruas yang sahih.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan: untuk menyelesaikan *persamaan* (mencari nilai $x$), mengali kedua ruas diperbolehkan asal memeriksa solusi asing; untuk *membuktikan identitas*, hal itu dilarang tanpa pembuktian ekuivalensi dua arah.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan disiplin Bab 1.D sebelum melangkah ke kasus lanjutan Bab 9&ndash;11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima bukti yang diakhiri dengan pernyataan `0 = 0` atau `1 = 1` sebagai bukti sahih padahal dicapai lewat manipulasi ilegal kedua ruas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan terbimbing verifikasi dua ruas menuju bentuk tengah</h3></summary>

  <p><strong>Catatan:</strong> Memberikan paket latihan terstruktur untuk mengasah penglihatan mengenali bentuk perantara $M$ pada kedua ruas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan paket latihan terstruktur untuk mengasah penglihatan mengenali bentuk perantara $M$ pada kedua ruas.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan tiga soal identitas simetris dengan petunjuk awal pemilihan $M$, lalu dua soal mandiri tanpa petunjuk [S1][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk perantara ideal $M$: ekspresi murni dalam $\sin x$ dan $\cos x$ (tanpa $\sec, \csc, \tan, \cot$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) turunkan ruas kiri sampai murni dalam $\sin, \cos$ ($M_1$); (2) turunkan ruas kanan sampai murni dalam $\sin, \cos$ ($M_2$); (3) periksa kesamaan aljabar $M_1 = M_2$; (4) tulis rangkuman kesimpulan beserta domainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\dfrac{\sec x}{\tan x + \cot x} = \sin x$. Ruas kiri: $\dfrac{1/\cos x}{(\sin^2 x + \cos^2 x)/(\sin x\cos x)} = \dfrac{1/\cos x}{1/(\sin x\cos x)} = \sin x = \text{Ruas Kanan}$. Latihan: buktikan secara dua ruas: (a) $\sec x(1 - \sin^2 x) = \cos x$, (b) $\dfrac{\cot x - 1}{\cot x + 1} = \dfrac{1 - \tan x}{1 + \tan x}$, (c) $\tan^2 x \cos^2 x + \cot^2 x \sin^2 x = 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu cantumkan domain irisan kedua ruas pada penutup pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok teknik umum Bab 7&ndash;8 sebelum masuk ke studi kasus khusus identitas sekan (Bab 9) dan kofungsi (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan jalur kanan pada bentuk yang hampir sama dengan jalur kiri (misal $1 - \sin^2 x$ vs $\cos^2 x$) tanpa menulis langkah akhir yang menyamakannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Identitas yang Melibatkan Sekan dan Tangen</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan latihan khusus pada pasangan sekawan $\sec x$ dan $\tan x$ yang sangat sering muncul bersama dalam soal identitas maupun pengantar Kalkulus (substitusi dan integral) [S1][S2].</p>

  <details>
  <summary><h3>A. Pasangan sekawan sekan-tangen dan hasil kali sama dengan satu</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan identitas $(\sec x - \tan x)(\sec x + \tan x) = 1$ untuk menukar posisi pembilang dan penyebut dengan cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas $(\sec x - \tan x)(\sec x + \tan x) = 1$ untuk menukar posisi pembilang dan penyebut dengan cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan dari $\sec^2 x - \tan^2 x = 1$ bahwa $\sec x - \tan x = \dfrac{1}{\sec x + \tan x}$ untuk seluruh $x \neq \pi/2 + k\pi$ [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas resiprokal sekawan: $\sec x + \tan x = \dfrac{1}{\sec x - \tan x}$ (perhatikan $\sec x \pm \tan x \neq 0$ selalu berlaku karena keduanya tak mungkin bernilai sama atau berlawanan pada $x$ riil!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembuktian singkat bahwa $\sec x \pm \tan x \neq 0$: andaikan $\sec x = \pm \tan x$, maka $1/\cos x = \pm\sin x/\cos x \Rightarrow \sin x = \pm 1$, padahal saat itu $\cos x = 0$ (di luar domain!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{1}{\sec x - \tan x} - \tan x = (\sec x + \tan x) - \tan x = \sec x$. Uji pada $x = \pi/3$: $\frac{1}{2 - \sqrt{3}} - \sqrt{3} = (2 + \sqrt{3}) - \sqrt{3} = 2 = \sec(\pi/3)$! Latihan: buktikan bahwa $\dfrac{\sec x + \tan x}{\sec x - \tan x} = (\sec x + \tan x)^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh domain alami $x \neq \pi/2 + k\pi$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam identitas Pythagoras Bab 2.B ke dalam pola sekawan aljabar Bab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka $\sec x - \tan x$ bernilai nol pada suatu sudut sehingga ragu atau salah saat membagi oleh bentuk tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Substitusi cepat sekan kuadrat dan tangen kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Melatih perubahan timbal balik $\sec^2 x = 1 + \tan^2 x$ dan $\tan^2 x = \sec^2 x - 1$ tanpa perlu turun ke sinus-kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perubahan timbal balik $\sec^2 x = 1 + \tan^2 x$ dan $\tan^2 x = \sec^2 x - 1$ tanpa perlu turun ke sinus-kosinus.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan efisiensi tinggi saat ekspresi hanya memuat pangkat genap dari sekan dan tangen [S1][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus tukar langsung: $\sec^2 x - 1 = \tan^2 x$, $1 + \tan^2 x = \sec^2 x$, $\sec^2 x - \tan^2 x = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: periksa apakah semua fungsi dalam soal berjenis $\sec$ dan $\tan$ dengan pangkat genap; jika iya, ubah salah satu agar seluruh ekspresi hanya memuat satu fungsi tunggal (misal hanya $\tan x$ atau hanya $\sec x$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\sec^4 x - \sec^2 x = \tan^4 x + \tan^2 x$. Mulai dari kiri: $\sec^2 x(\sec^2 x - 1) = (1 + \tan^2 x)(\tan^2 x) = \tan^2 x + \tan^4 x$. Hanya dua langkah! Latihan: buktikan $\sec^4 x - \tan^4 x = 2\tan^2 x + 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral $\int \sec^3 x\,dx$ atau $\int \tan^n x\,dx$ yang merupakan ranah Kalkulus Integral.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan heuristik efisiensi Bab 6.D secara nyata pada keluarga $\sec/\tan$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengubah $\sec^4 x - \sec^2 x$ langsung ke pecahan sinus-kosinus yang memunculkan penyebut $\cos^4 x$.</p>
  </details>

  <details>
  <summary><h3>C. Mengubah kombinasi sekan-tangen ke satu pecahan sinus-kosinus</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa $\sec x + \tan x = \dfrac{1 + \sin x}{\cos x} = \dfrac{\cos x}{1 - \sin x}$ beserta variasi tandanya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa $\sec x + \tan x = \dfrac{1 + \sin x}{\cos x} = \dfrac{\cos x}{1 - \sin x}$ beserta variasi tandanya.</p>

  <h4>Poin bahasan</h4>
  <p>Menampilkan jembatan langsung yang menghubungkan keluarga $(\sec, \tan)$ ke keluarga $(1 \pm \sin x, \cos x)$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas jembatan: $\sec x + \tan x = \dfrac{1 + \sin x}{\cos x} = \dfrac{\cos x}{1 - \sin x}$; $\sec x - \tan x = \dfrac{1 - \sin x}{\cos x} = \dfrac{\cos x}{1 + \sin x}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi jembatan: gabungkan $\frac{1}{\cos x} + \frac{\sin x}{\cos x} = \frac{1 + \sin x}{\cos x}$, lalu kalikan pembilang dan penyebut oleh sekawan $1 - \sin x$ untuk memperoleh $\frac{\cos^2 x}{\cos x(1 - \sin x)} = \frac{\cos x}{1 - \sin x}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\dfrac{\cos x}{1 - \sin x} - \sec x = \tan x$: langsung ganti $\frac{\cos x}{1 - \sin x} = \sec x + \tan x$, kurangi $\sec x$, tersisa $\tan x$! Latihan: buktikan $\dfrac{\sec x - \tan x}{\cos x} = \dfrac{1}{1 + \sin x}$ untuk $\cos x \neq 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain tetap mengecualikan $\cos x = 0$ (yakni $x = \pi/2 + k\pi$).</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah soal-soal campuran $\sec/\tan$ dengan $\sin/\cos$ pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda sehingga menulis $\sec x + \tan x = \dfrac{1 - \sin x}{\cos x}$.</p>
  </details>

  <details>
  <summary><h3>D. Menangani ekspresi sekan bersama kosekan dan kotangen</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan pola paralel yang sama untuk pasangan $(\csc x, \cot x)$ beserta interaksi silangnya dengan $(\sec x, \tan x)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pola paralel yang sama untuk pasangan $(\csc x, \cot x)$ beserta interaksi silangnya dengan $(\sec x, \tan x)$.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan $\csc x - \cot x = \dfrac{1}{\csc x + \cot x}$ serta identitas campuran $\dfrac{\sec x - \tan x}{\csc x - \cot x} = \dots$ melalui konversi terstruktur [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan paralel: $(\csc x - \cot x)(\csc x + \cot x) = 1$ (domain $x \neq k\pi$), $\csc x + \cot x = \dfrac{1 + \cos x}{\sin x} = \dfrac{\sin x}{1 - \cos x}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah silang: ketika $(\sec, \tan)$ bertemu $(\csc, \cot)$, periksa terlebih dahulu apakah bentuk $(\sec^2 - \tan^2)$ atau $(\csc^2 - \cot^2)$ muncul; jika tidak, turunkan keduanya ke basis $\sin/\cos$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{1}{\csc x + \cot x} + \cot x = (\csc x - \cot x) + \cot x = \csc x$ (syarat $x \neq k\pi$). Latihan: buktikan $\csc^4 x - \csc^2 x = \cot^4 x + \cot^2 x$ dan $\dfrac{\sec x + \tan x}{\csc x + \cot x}$ dalam bentuk $\sin x$ dan $\cos x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identitas rasional sudut tunggal; rumus penjumlahan sudut tidak digunakan.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan pasangan 'ko-' mendapat perlakuan setara dengan pasangan $(\sec, \tan)$.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\csc x \pm \cot x$ memiliki penyebut $\cos x$ karena menyalin mentah rumus $\sec x \pm \tan x$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan terfokus verifikasi keluarga sekan-tangen</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketajaman pengenalan pola sekawan, substitusi kuadrat, dan jembatan sinus-kosinus pada empat soal variatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketajaman pengenalan pola sekawan, substitusi kuadrat, dan jembatan sinus-kosinus pada empat soal variatif.</p>

  <h4>Poin bahasan</h4>
  <p>Menggabungkan semua trik Bab 9.A&ndash;D agar pembaca mampu menyelesaikan soal bertingkat tanpa ragu [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target waktu konseptual: mengenali pola kunci (sekawan / kuadrat / jembatan) dalam satu menit pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: tandai pola kunci di samping soal sebelum menulis baris bukti pertama; tulis minimal 1 alasan tiap baris dan verifikasi syarat domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: buktikan $\dfrac{\tan x}{\sec x - 1} + \dfrac{\tan x}{\sec x + 1} = 2\csc x$. Bukti: samakan penyebut $\sec^2 x - 1 = \tan^2 x$; pembilang $\tan x((\sec x + 1) + (\sec x - 1)) = 2\tan x \sec x$; hasil $= \dfrac{2\tan x \sec x}{\tan^2 x} = \dfrac{2\sec x}{\tan x} = \dfrac{2(1/\cos x)}{\sin x/\cos x} = 2\csc x$ (syarat $\sin x \cos x \neq 0$). Latihan: buktikan (a) $\dfrac{\sec x - 1}{\sec x + 1} = \left(\dfrac{1 - \cos x}{\sin x}\right)^2$, (b) $\tan^2 x - \sin^2 x = \tan^2 x \sin^2 x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan faktor $\sec x - 1$ dan $\sec x + 1$ tak nol ($\cos x 
eq \pm 1$) tercantum pada domain soal contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pendalaman keluarga sekan sebelum membahas kofungsi dan sudut sekutu di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda kurung pada pembilang saat menjumlahkan dua pecahan berpenyebut $\sec x - 1$ dan $\sec x + 1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Identitas Sekutu Sudut dan Kofungsi Komplementer</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hubungan antarfungsi dari dua sudut yang saling berpenyiku ($\pi/2 - x$) serta kaitannya dengan pergeseran sudut $\pi$ dan $2\pi$ (sudut koterminal/pelurus) tanpa memasuki rumus jumlah/selisih sudut umum milik Buku 11 [S1][S5].</p>

  <details>
  <summary><h3>A. Enam identitas kofungsi untuk sudut berpenyiku</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan enam identitas kofungsi dari geometri segitiga siku-siku dan memperluasnya ke lingkaran satuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan enam identitas kofungsi dari geometri segitiga siku-siku dan memperluasnya ke lingkaran satuan.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan pasangan kofungsi $\sin \leftrightarrow \cos$, $\tan \leftrightarrow \cot$, dan $\sec \leftrightarrow \csc$ pada sudut $x$ dan $\pi/2 - x$ [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas kofungsi: $\sin(\frac{\pi}{2} - x) = \cos x$, $\cos(\frac{\pi}{2} - x) = \sin x$, $\tan(\frac{\pi}{2} - x) = \cot x$, $\cot(\frac{\pi}{2} - x) = \tan x$, $\sec(\frac{\pi}{2} - x) = \csc x$, $\csc(\frac{\pi}{2} - x) = \sec x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian: setiap kali muncul ungkapan $(\pi/2 - x)$ atau $(90^\circ - \theta)$, langsung tukar fungsi ke pasangan kofungsinya dan ganti argumennya menjadi $x$ atau $\theta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\cos(20^\circ) = \sin(70^\circ)$ dan $\tan(\pi/6) = \cot(\pi/3) = \sqrt{3}/3$. Dalam ekspresi aljabar, $\sin^2(\pi/2 - x) + \sin^2 x = \cos^2 x + \sin^2 x = 1$. Latihan: sederhanakan $\sec(\pi/2 - x)\sin(\pi/2 - x) - \cot x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kofungsi untuk seluruh $x \in \mathbb{R}$ di sini merujuk pada pencerminan terhadap garis $y = x$ pada lingkaran satuan; bukti analitik lewat $\cos(a-b)$ berada di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi empat pilar identitas sebelumnya (Bab 2&ndash;5) menjadi lima pilar lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar pasangan kofungsi dengan pasangan resiprokal sehingga menulis $\sin(\pi/2 - x) = \csc x$ alih-alih $\cos x$.</p>
  </details>

  <details>
  <summary><h3>B. Kombinasi kofungsi dengan paritas sudut negatif</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan nilai fungsi pada argumen $(x - \pi/2)$ tanpa perlu menghafal rumus tambahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai fungsi pada argumen $(x - \pi/2)$ tanpa perlu menghafal rumus tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>Menggabungkan identitas paritas Bab 5.C dengan kofungsi Bab 10.A: misalnya $\sin(x - \pi/2) = -\sin(\pi/2 - x) = -\cos x$, sedangkan $\cos(x - \pi/2) = \cos(\pi/2 - x) = \sin x$ [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus turunan: $\cos(x - \frac{\pi}{2}) = \sin x$; $\sin(x - \frac{\pi}{2}) = -\cos x$; $\tan(x - \frac{\pi}{2}) = -\cot x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dua tahap: (1) balik urutan menjadi $-(\pi/2 - x)$ dan terapkan aturan genap/ganjil; (2) ubah fungsi pada $(\pi/2 - x)$ menjadi kofungsinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji pada $x = \pi$: $\sin(\pi - \pi/2) = \sin(\pi/2) = 1$, sementara $-\cos(\pi) = -(-1) = 1$. Cocok! Latihan: turunkan dengan dua tahap yang sama hasil dari $\sec(x - \pi/2)$, $\csc(x - \pi/2)$, dan $\cot(x - \pi/2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pola pergeseran $\pi/2$; pergeseran sebarang sudut $\alpha$ adalah ranah Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan alasan di balik relasi fase grafik Buku 07 Bab 6.C dan Bab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti $\sin(x - \pi/2)$ dengan $+\cos x$ karena lupa bahwa sinus adalah fungsi ganjil.</p>
  </details>

  <details>
  <summary><h3>C. Identitas sudut sekutu setengah putaran dan pelurus</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan efek penambahan atau pengurangan sudut $\pi$ ($180^\circ$) dari simetri titik pusat lingkaran satuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan efek penambahan atau pengurangan sudut $\pi$ ($180^\circ$) dari simetri titik pusat lingkaran satuan.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan rotasi setengah putaran $(\cos(x+\pi), \sin(x+\pi)) = (-\cos x, -\sin x)$ serta pencerminan sumbu-$y$ untuk sudut pelurus $\pi - x$ [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelurus: $\sin(\pi - x) = \sin x$, $\cos(\pi - x) = -\cos x$, $\tan(\pi - x) = -\tan x$. Setengah putaran: $\sin(x + \pi) = -\sin x$, $\cos(x + \pi) = -\cos x$, $\tan(x + \pi) = \tan x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek cepat: ingat tanda kuadran sudut uji $x$ kecil positif di kuadran I: $\pi - x$ ada di kuadran II (hanya $\sin, \csc$ positif); $\pi + x$ ada di kuadran III (hanya $\tan, \cot$ positif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sederhanakan $\dfrac{\sin(\pi - x)\cos(\pi + x)}{\tan(\pi + x)} = \dfrac{(\sin x)(-\cos x)}{\tan x} = -\cos^2 x$. Latihan: sederhanakan $\sin(\pi + x) + \sin(\pi - x)$ dan $\cos(2\pi - x)\sec(-x)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memakai rumus ekspansi $\sin(\pi \pm x)$ dari Buku 11; semua diperoleh murni dari simetri lingkaran satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas daftar identitas sudut sekutu agar soal verifikasi Bab 11 lebih variatif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\cos(\pi - x) = +\cos x$ akibat menyamakan aturan pelurus kosinus dengan sinus.</p>
  </details>

  <details>
  <summary><h3>D. Menyederhanakan penjumlahan berpasangan sudut berpenyiku</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan identitas kofungsi untuk mereduksi deret jumlah kuadrat sudut seperti $\sin^2(1^\circ) + \sin^2(2^\circ) + \dots + \sin^2(89^\circ)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan identitas kofungsi untuk mereduksi deret jumlah kuadrat sudut seperti $\sin^2(1^\circ) + \sin^2(2^\circ) + \dots + \sin^2(89^\circ)$.</p>

  <h4>Poin bahasan</h4>
  <p>Memasangkan suku pertama dengan suku terakhir ($\sin^2(89^\circ) = \cos^2(1^\circ)$) sehingga tiap pasang berjumlah tepat $1$ [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola pasangan: $\sin^2(\theta) + \sin^2(90^\circ - \theta) = \sin^2(\theta) + \cos^2(\theta) = 1$, dan $\tan(\theta)\tan(90^\circ - \theta) = \tan(\theta)\cot(\theta) = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penjumlahan: (1) hitung total suku $n$; (2) pasangkan $(k)$ dengan $(n+1-k)$; (3) identifikasi apakah ada satu suku tengah yang tidak memiliki pasangan (seperti $45^\circ$); (4) jumlahkan semua angka $1$ plus nilai suku tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung $S = \sin^2(10^\circ) + \sin^2(20^\circ) + \dots + \sin^2(80^\circ)$ (8 suku). Terbentuk 4 pasang: $(10,80), (20,70), (30,60), (40,50)$, masing-masing bernilai $1$. Jadi $S = 4$. Bila termasuk $\sin^2(45^\circ) = 1/2$, total untuk kelipatan $5^\circ$ dari $5^\circ$ sampai $85^\circ$ (17 suku = 8 pasang + tengah $45^\circ$) adalah $8{,}5$. Latihan: hitung hasil kali $\tan(10^\circ)\tan(20^\circ)\tan(45^\circ)\tan(70^\circ)\tan(80^\circ)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus jumlah deret trigonometri umum (teleskopik / Dirichlet); hanya pasangan sudut berpenyiku.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keindahan aplikasi identitas kofungsi dan Pythagoras dalam satu perhitungan eksak.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung suku tengah $45^\circ$ sebagai bagian dari pasangan utuh bernilai $1$, padahal $\sin^2(45^\circ) = 1/2$.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi identitas yang memuat kofungsi dan pelurus</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan penyederhanaan sudut $(\pi/2 - x)$, $(\pi - x)$, dan $(-x)$ ke dalam bukti identitas lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan penyederhanaan sudut $(\pi/2 - x)$, $(\pi - x)$, dan $(-x)$ ke dalam bukti identitas lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan contoh pembuktian berantai yang menguji ketelitian mengubah semua sudut ke argumen tunggal $x$ di baris pertama [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan normalisasi sudut: ubah semua argumen sekutu menjadi $x$ terlebih dahulu sebelum menerapkan kebalikan, hasil bagi, atau Pythagoras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) tandai semua fungsi dengan argumen bukan $x$; (2) konversi memakai kofungsi, pelurus, dan paritas; (3) sederhanakan seperti soal sudut tunggal biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\dfrac{\cos(\pi/2 - x)}{\csc x} + \dfrac{\cos(\pi - x)}{-\sec x} = 1$. Bukti: $\frac{\sin x}{1/\sin x} + \frac{-\cos x}{-1/\cos x} = \sin^2 x + \cos^2 x = 1$ (syarat $\sin x \cos x \neq 0$). Latihan: buktikan $\tan(\pi/2 - x)\sin(\pi - x) - \cos(-x) = 0$ beserta domainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya melibatkan sudut kelipatan $\pi/2$ dan $\pi$; sudut seperti $\pi/3 - x$ dibahas pada Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh materi lima pilar identitas dasar sebelum memasuki strategi bukti bertahap di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah fungsi ke kofungsinya ketika mencoret faktor $(\pi/2 - x)$, sehingga salah mempertahankan fungsi semula.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Menyusun Bukti Bertahap untuk Identitas Kompleks</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih penguraian identitas panjang menjadi rangkaian subtujuan kecil yang terkelola, termasuk ekspansi binomial, manipulasi faktor berantai, dan verifikasi syarat domain penuh di setiap langkah [S1][S2][S4].</p>

  <details>
  <summary><h3>A. Memecah ekspresi kompleks menjadi blok subtujuan</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan strategi dekomposisi agar identitas lima langkah ke atas tetap terbaca jernih dan bebas salah salin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan strategi dekomposisi agar identitas lima langkah ke atas tetap terbaca jernih dan bebas salah salin.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan cara memberi nama sementara pada blok pembilang dan penyebut sebelum menggabungkannya kembali ke hasil akhir [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekomposisi modular: misalkan $N$ = pembilang yang disederhanakan dan $D$ = penyebut yang disederhanakan; selesaikan $N$ dan $D$ terpisah lalu gabungkan $N/D$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi batas blok (pembilang/penyebut atau suku 1/suku 2); (2) sederhanakan tiap blok secara mandiri; (3) gabungkan kembali seluruh blok; (4) lakukan pencoretan akhir dan catat domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\dfrac{\tan x + \cot x}{\sec x \csc x}$, tulis blok $N = \frac{\sin x}{\cos x} + \frac{\cos x}{\sin x} = \frac{1}{\sin x \cos x}$ dan blok $D = \frac{1}{\cos x}\cdot\frac{1}{\sin x} = \frac{1}{\sin x \cos x}$. Maka $N/D = 1$ (syarat $x \neq k\pi/2$). Latihan: pecah dan buktikan $\dfrac{(\sec x - \tan x)(\sec x + \tan x)}{1 + \cot^2 x} = \sin^2 x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membutuhkan notasi lema formal; pemisahan blok sementara sudah memadai untuk pra-kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan organisasi bagi seluruh bukti bertingkat di Bab 15 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin ulang ekspresi raksasa berkali-kali dalam satu baris sehingga rentan kehilangan tanda negatif atau pangkat.</p>
  </details>

  <details>
  <summary><h3>B. Ekspansi binomial dan pangkat tiga pada fungsi trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan rumus aljabar $(a \pm b)^2$, $(a \pm b)^3$, dan $a^3 \pm b^3$ yang digabungkan dengan Pythagoras untuk meringkas identitas berderajat tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rumus aljabar $(a \pm b)^2$, $(a \pm b)^3$, dan $a^3 \pm b^3$ yang digabungkan dengan Pythagoras untuk meringkas identitas berderajat tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan penyederhanaan instan $(\sin x + \cos x)^2 = 1 + 2\sin x \cos x$ serta pemfaktoran jumlah/selisih kubik $\sin^3 x + \cos^3 x$ [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola utama: $(\sin x \pm \cos x)^2 = 1 \pm 2\sin x \cos x$; $\sin^3 x + \cos^3 x = (\sin x + \cos x)(1 - \sin x \cos x)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) kembangkan kuadrat binomial dengan tidak melupakan suku silang $2ab$; (2) segera pasangkan $\sin^2 x + \cos^2 x = 1$; (3) pada pangkat tiga, gunakan $a^3 \pm b^3 = (a \pm b)(a^2 \mp ab + b^2)$ lalu ganti $a^2 + b^2 = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\dfrac{\sin^3 x + \cos^3 x}{\sin x + \cos x} = 1 - \sin x \cos x$ (syarat $\sin x + \cos x \neq 0$). Pembilang difaktorkan menjadi $(\sin x + \cos x)(\sin^2 x - \sin x\cos x + \cos^2 x) = (\sin x + \cos x)(1 - \sin x\cos x)$. Coret faktor $(\sin x + \cos x)$. Latihan: buktikan $(\sin x + \cos x)^2 + (\sin x - \cos x)^2 = 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan rumus sudut rangkap $\sin(2x)$ untuk mengganti $2\sin x \cos x$ (materi Buku 12).</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas keterampilan pemfaktoran Bab 2.E dan Bab 6.C ke pangkat tiga dan ekspansi binomial.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $(\sin x + \cos x)^2 = \sin^2 x + \cos^2 x = 1$ dengan menghilangkan suku silang $2\sin x \cos x$.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali identitas tersembunyi melalui penambahan nol kreatif</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan teknik menambahkan dan mengurangkan suku yang sama ($+1 - 1$ atau $+\sin^2 x - \sin^2 x$) untuk memicu pemfaktoran Pythagoras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan teknik menambahkan dan mengurangkan suku yang sama ($+1 - 1$ atau $+\sin^2 x - \sin^2 x$) untuk memicu pemfaktoran Pythagoras.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan trik aljabar melengkapi kuadrat atau menata ulang pembilang agar memuat faktor penyebut secara persis [S3][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh pola: $\sin^4 x + \cos^4 x = (\sin^2 x + \cos^2 x)^2 - 2\sin^2 x \cos^2 x = 1 - 2\sin^2 x \cos^2 x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) identifikasi suku kuadrat ganda tanpa suku silang; (2) tambahkan dan kurangkan $2\sin^2 x \cos^2 x$; (3) bentuk kuadrat sempurna $(\sin^2 x + \cos^2 x)^2 = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: buktikan $\sin^6 x + \cos^6 x = 1 - 3\sin^2 x \cos^2 x$. Gunakan $a^3 + b^3 = (a+b)(a^2 - ab + b^2)$ dengan $a=\sin^2 x, b=\cos^2 x$: diperoleh $1 \cdot (\sin^4 x - \sin^2 x \cos^2 x + \cos^4 x) = 1 \cdot (1 - 2\sin^2 x\cos^2 x - \sin^2 x\cos^2 x) = 1 - 3\sin^2 x\cos^2 x$! Uji $x=\pi/4$: $(1/2)^3 + (1/2)^3 = 1/4$ dan $1 - 3(1/4) = 1/4$. Latihan: buktikan $\sec^4 x - 2\sec^2 x \tan^2 x + \tan^4 x = 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik ini khusus untuk pangkat simetris tinggi; bukan alat wajib bagi identitas dasar satu langkah.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kedalaman manipulasi identitas Pythagoras murni sebelum masuk ke tabel rangkuman Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan salah satu suku saja dengan $-1$ tanpa mengimbanginya sehingga mengubah nilai ekspresi.</p>
  </details>

  <details>
  <summary><h3>D. Melacak syarat domain yang berubah di setiap baris bukti</h3></summary>

  <p><strong>Catatan:</strong> Menanamkan kebiasaan mencatat setiap titik terlarang baru yang muncul akibat konversi fungsi atau pencoretan faktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menanamkan kebiasaan mencatat setiap titik terlarang baru yang muncul akibat konversi fungsi atau pencoretan faktor.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana mengganti $\sin x / \cos x$ menjadi $\tan x$ tidak mengubah domain, tetapi mencoret $(\cos x - 1)$ di pembilang dan penyebut menyembunyikan syarat $\cos x \neq 1$ [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan pengecualian kumulatif: $E = E_{\text{awal}} \cup E_{\text{tengah}} \cup E_{\text{akhir}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit domain: periksa tiap baris bukti satu per satu dan tanyakan: 'Apakah baris ini membagi dengan ekspresi variabel atau memperkenalkan penyebut baru?' Bila ya, catat pembuat nolnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam bukti $\dfrac{\sin^2 x}{1 - \cos x} = 1 + \cos x$, penyebut awal mengharuskan $1 - \cos x \neq 0 \iff x \neq 2k\pi$. Meskipun ruas kanan terdefinisi di $x = 0$, identitasnya hanya sahih untuk $x \neq 2k\pi$. Latihan: lacak seluruh syarat pengecualian pada setiap baris bukti $\dfrac{\tan x - \sin x}{\sin^3 x} = \dfrac{\sec x}{1 + \cos x}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengecek domain riil; nilai kompleks tidak dibahas di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung prinsip domain Bab 1.B ke dalam bukti bertingkat panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus syarat penyebut dari laporan akhir hanya karena penyebut tersebut sudah berhasil dicoret di tengah jalan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi akhir sebelum menyimpulkan terbukti</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan protokol empat langkah penutup yang selalu dijalankan setelah rantai bukti selesai ditulis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan protokol empat langkah penutup yang selalu dijalankan setelah rantai bukti selesai ditulis.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan tidak ada langkah melompat, tidak ada manipulasi dua ruas terlarang, syarat domain tercatat, dan lolos satu uji numerik sudut acak [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat cek akhir: (1) satu arah / dua jalur sahih; (2) alasan identitas di tiap baris; (3) domain pengecualian lengkap; (4) uji nilai di $x = \pi/6$ atau $\pi/3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: baca ulang bukti dari bawah ke atas secara singkat untuk menguji apakah setiap persamaan benar-benar reversibel tanpa lompatan tersembunyi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bukti $(\sec x - \cos x)\cot x = \sin x$, baris 1 $= (\frac{1}{\cos x} - \cos x)\frac{\cos x}{\sin x}$, baris 2 $= \frac{1 - \cos^2 x}{\sin x}$, baris 3 $= \frac{\sin^2 x}{\sin x} = \sin x$. Cek domain: $\sin x \cos x \neq 0$. Uji $x = \pi/3$: $(2 - 1/2)\frac{\sqrt{3}}{3} = \frac{3}{2}\cdot\frac{\sqrt{3}}{3} = \frac{\sqrt{3}}{2} = \sin(\pi/3)$. Valid! Latihan: audit sebuah bukti buatan sendiri untuk $\dfrac{1 + \tan^2 x}{1 + \cot^2 x} = \tan^2 x$ memakai keempat cek akhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji numerik tetap hanya sebagai detektor galat hitung akhir, bukan pengganti bukti simbolik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar kerja baku untuk seluruh latihan Bab 14&ndash;15 dan kajian kasus Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis kata 'terbukti' segera setelah kedua ruas tampak mirip tanpa memeriksa ulang tanda minus di baris pertengahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Tabel Identitas Dasar dan Lembar Rujukan Terpadu</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh identitas fundamental Buku 10 dalam satu katalog sistematis lengkap dengan domain, versi alternatif, dan penanda hubungan antaridentitas sebagai rujukan cepat [S1][S2][S3].</p>

  <details>
  <summary><h3>A. Matriks identitas kebalikan, hasil bagi, dan Pythagoras</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan sebelas identitas inti ke dalam satu tabel rujukan ringkas bebas duplikasi beserta syarat domainnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan sebelas identitas inti ke dalam satu tabel rujukan ringkas bebas duplikasi beserta syarat domainnya.</p>

  <h4>Poin bahasan</h4>
  <p>Mengelompokkan 6 identitas kebalikan, 2 hasil bagi, dan 3 Pythagoras bersama bentuk penataan ulang yang paling sering dipakai [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Domain ringkas: $\sin^2+\cos^2=1$ ($\mathbb{R}$); $1+\tan^2=\sec^2$ ($x\neq \pi/2+k\pi$); $1+\cot^2=\csc^2$ ($x\neq k\pi$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggunaan lembar rujukan: gunakan sebagai kamus verifikasi ketika menulis label alasan di kanan setiap baris bukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pemetaan cepat: bila menemui $1 - \sin^2 x$ (ruas kiri) segera rujuk baris Pythagoras ke-1 $\to \cos^2 x$. Bila menemui $\sec^2 x - 1$ segera rujuk baris Pythagoras ke-2 $\to \tan^2 x$. Latihan: lengkapi tabel dua kolom berisi 'Bentuk Ditemui' dan 'Pengganti Pythagoras Setara' untuk 6 penataan ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan rumus sudut ganda, setengah sudut, atau penjumlahan sudut agar batas rujukan Buku 10 tetap murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pusat referensi cepat bagi seluruh soal Bab 14&ndash;16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus Pythagoras dari lembar rujukan sambil membuang kolom syarat domainnya.</p>
  </details>

  <details>
  <summary><h3>B. Matriks identitas paritas, kofungsi, dan sudut sekutu</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tabel ringkas perilaku keenam fungsi terhadap $-x$, $\pi/2 - x$, $\pi - x$, dan $\pi + x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel ringkas perilaku keenam fungsi terhadap $-x$, $\pi/2 - x$, $\pi - x$, dan $\pi + x$.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan pola keteraturan tanda positif/negatif dan perubahan nama fungsi secara berdampingan sehingga mudah dibandingkan [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan tanda: $\cos, \sec$ genap pada $-x$; $\sin, \csc$ tetap positif pada $\pi - x$; $\tan, \cot$ tetap positif pada $\pi + x$; seluruhnya berubah menjadi kofungsi pada $\pi/2 - x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pakai: tentukan terlebih dahulu jenis pergeseran argumen, lalu baca apakah fungsi berganti ke kofungsinya dan apakah tanda minus muncul di depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada satu baris fungsi $\tan$: $\tan(-x) = -\tan x$, $\tan(\pi/2 - x) = \cot x$, $\tan(\pi - x) = -\tan x$, $\tan(\pi + x) = \tan x$. Latihan: susun baris lengkap serupa untuk fungsi $\sec x$ dan $\csc x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada kelipatan bulat $\pi/2$ dan $\pi$ sesuai cakupan Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memadatkan hasil Bab 5 dan Bab 10 dalam format tabel komparatif satu pandang.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar baris $\tan(\pi + x)$ (tetap positif) dengan baris $\sin(\pi + x)$ (berubah negatif).</p>
  </details>

  <details>
  <summary><h3>C. Mengenali identitas turunan populer tanpa menghafal</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara menurunkan ulang lima identitas turunan terkenal dari tabel dasar dalam kurang dari 20 detik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara menurunkan ulang lima identitas turunan terkenal dari tabel dasar dalam kurang dari 20 detik.</p>

  <h4>Poin bahasan</h4>
  <p>Membahas $\tan x + \cot x = \sec x \csc x$, $\sec x + \tan x = \frac{\cos x}{1 - \sin x}$, $\sec^4 x - \tan^4 x = \sec^2 x + \tan^2 x$, $\sin^4 x - \cos^4 x = \sin^2 x - \cos^2 x$, dan $\frac{1}{1-\sin x} + \frac{1}{1+\sin x} = 2\sec^2 x$ [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip hafalan minimal: hafal hanya lima pilar inti; identitas turunan cukup dipahami jalur pembentukannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan kilat: identifikasi operasi utama di ruas kiri (samakan penyebut / pemfaktoran / sekawan), lalu terapkan satu identitas inti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\frac{1}{1-\cos x} + \frac{1}{1+\cos x}$, samakan penyebut memberi $\frac{2}{1-\cos^2 x} = \frac{2}{\sin^2 x} = 2\csc^2 x$. Latihan: turunkan ulang tanpa melihat catatan kelima identitas turunan di atas dalam waktu 5 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar ini bersifat pilihan representatif, bukan ensiklopedia seluruh identitas trigonometri.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi beban hafalan dan mendorong pemahaman struktural menuju Buku 11&ndash;13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafalkan identitas turunan sebagai rumus terpisah lalu salah menulis satu tanda ketika lupa di ujian.</p>
  </details>

  <details>
  <summary><h3>D. Tabel konversi ekspresi antar enam fungsi dalam satu putaran</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan secara ilustratif bagaimana setiap fungsi dapat ditulis dalam bentuk fungsi lain (dengan catatan tanda $\pm$ kuadran).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara ilustratif bagaimana setiap fungsi dapat ditulis dalam bentuk fungsi lain (dengan catatan tanda $\pm$ kuadran).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa seluruh enam fungsi saling terhubung: misalnya menyatakan $\sin x, \cos x, \cot x, \sec x, \csc x$ dalam bentuk $\tan x$ pada kuadran I [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh konversi kuadran I ($\tan x = t \gt 0$): $\sec x = \sqrt{1 + t^2}$, $\cos x = \frac{1}{\sqrt{1 + t^2}}$, $\sin x = \frac{t}{\sqrt{1 + t^2}}$, $\csc x = \frac{\sqrt{1+t^2}}{t}$, $\cot x = \frac{1}{t}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembentukan: (1) tetapkan segitiga siku-siku bantu dengan sisi depan $t$, samping $1$, miring $\sqrt{1+t^2}$; (2) baca seluruh lima fungsi lainnya dari segitiga; (3) tambahkan tanda $\pm$ bila diperluas keluar kuadran I.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\tan x = 3/4$ di kuadran I, segitiga $3$-$4$-$5$ memberi $\sin x = 3/5$, $\cos x = 4/5$, $\sec x = 5/4$, $\csc x = 5/3$, $\cot x = 4/3$. Latihan: nyatakan seluruh lima fungsi lainnya dalam $s = \sin x$ pada kuadran II ($s \gt 0$, $\cos x \lt 0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi memakai akar kuadrat hanya tunggal tanda di kuadran yang dinyatakan eksplisit; secara umum wajib disertai $\pm$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keterkaitan menyeluruh antarfungsi yang mendasari substitusi trigonometri di Kalkulus.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada $\cos x = -\sqrt{1 - s^2}$ saat mengekspresikan fungsi di kuadran II atau III.</p>
  </details>

  <details>
  <summary><h3>E. Panduan memilih identitas tepat berdasarkan bentuk soal</h3></summary>

  <p><strong>Catatan:</strong> Menyusun pohon keputusan singkat untuk mengarahkan pembaca dari 'bentuk visual soal' ke 'baris tabel yang relevan'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pohon keputusan singkat untuk mengarahkan pembaca dari 'bentuk visual soal' ke 'baris tabel yang relevan'.</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan enam pemicu visual: ada $1 \pm \sin/\cos$ $\to$ sekawan; ada pangkat 2 $\to$ Pythagoras; ada $-x$ $\to$ paritas; ada $\pi/2 - x$ $\to$ kofungsi; ada pecahan campuran $\to$ konversi $\sin/\cos$; ada dua suku terfaktor $\to$ FPB [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam pemicu keputusan cepat (alur 10 detik sebelum memulai bukti).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemakaian: pindai soal dengan daftar enam pemicu dari urutan paling khas (paritas/kofungsi $\to$ Pythagoras/sekawan $\to$ FPB $\to$ konversi penuh $\sin/\cos$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\dfrac{\cos(-x)}{1 + \sin(\pi/2 - x)}$: pemicu 1 ($-x$) memberi $\cos x$; pemicu 2 ($\pi/2 - x$) memberi $\cos x$ di penyebut; hasil $\dfrac{\cos x}{1 + \cos x}$. Latihan: cocokkan empat soal baru dengan pemicu pertama yang paling efisien tanpa menyelesaikan penuh.</p>

  <h4>Batas Cakupan</h4>
  <p>Pohon keputusan ini merupakan panduan heuristik umum yang dapat beririsan pada soal kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian rujukan terpadu sebelum membedah katalog kesalahan umum verifikasi di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memulai manipulasi sebelum memindai apakah ada penyederhanaan paritas atau kofungsi yang langsung menghilangkan separuh pekerjaan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dalam Verifikasi Identitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara khusus lima jenis kesalahan logika dan aljabar yang paling sering merusak pembuktian identitas trigonometri, lengkap dengan contoh tandingan dan cara perbaikannya [S2][S4][S6].</p>

  <details>
  <summary><h3>A. Pembuktian melingkar dengan mengasumsikan klaim awal</h3></summary>

  <p><strong>Catatan:</strong> Menyadarkan bahwa menulis klaim awal lalu mengutak-atik kedua ruas hingga didapat `1 = 1` adalah kesalahan logika paling fatal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadarkan bahwa menulis klaim awal lalu mengutak-atik kedua ruas hingga didapat `1 = 1` adalah kesalahan logika paling fatal.</p>

  <h4>Poin bahasan</h4>
  <p>Membedah bagaimana klaim salah pun dapat direduksi menjadi `0 = 0` jika langkah tak reversibel seperti mengkuadratkan atau mengalikan $0$ dipakai [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ciri pembuktian melingkar: baris pertama sudah menulis `LHS = RHS` yang belum terbukti, diikuti tanda `$\implies$` menuju pernyataan benar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi: hapus seluruh baris yang memindahkan suku antar-ruas; mulai ulang dari satu ruas saja (`LHS = ...`) dan berhenti tepat saat tiba di `RHS`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cacat: 'Buktikan $\sin x + \cos x = 1$. Kuadratkan: $\sin^2 x + 2\sin x\cos x + \cos^2 x = 1$, coba $x=0$: $1=1$, terbukti!' Ini jelas salah karena di $x = \pi/4$, $\sqrt{2} \neq 1$. Perbaikan: uji contoh tandingan di awal bila ragu, dan gunakan manipulasi satu ruas bila benar. Latihan: perbaiki sebuah bukti dua ruas ilegal untuk $\sec x - \tan x \sin x = \cos x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesalahan logika verifikasi; bukan kesalahan penyelesaian persamaan bersyarat.</p>

  <h4>Keterkaitan</h4>
  <p>Menegakkan aturan emas Bab 1.D dan Bab 8.D melalui kasus nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Membenarkan langkah mengalikan silang kedua ruas dengan alasan 'sama seperti menyelesaikan persamaan aljabar'.</p>
  </details>

  <details>
  <summary><h3>B. Mencoret suku penjumlahan secara ilegal</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan kebiasaan aljabar keliru yang mencoret bagian dari suatu penjumlahan atau pengurangan pada pecahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan kebiasaan aljabar keliru yang mencoret bagian dari suatu penjumlahan atau pengurangan pada pecahan.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan $\dfrac{\sin x + \cos x}{\sin x} = 1 + \cot x$ (benar) dengan pencoretan salah $\sin x$ menjadi $\cos x$ [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pencoretan sahih: hanya **faktor pengali bersama** seluruh pembilang dan seluruh penyebut yang boleh dicoret ($\dfrac{AB}{AC} = \dfrac{B}{C}$, $A \neq 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek cepat: sebelum mencoret simbol apa pun, pastikan simbol tersebut terhubung dengan tanda kali di luar kurung pada seluruh pembilang dan penyebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: $\dfrac{1 - \cos^2 x}{1 - \cos x} \stackrel{\text{salah}}{=} 1 - \cos x$ atau $\dfrac{\tan x + 1}{\tan x} \stackrel{\text{salah}}{=} 1$. Perbaikan benar: $\dfrac{1 - \cos^2 x}{1 - \cos x} = \dfrac{(1 - \cos x)(1 + \cos x)}{1 - \cos x} = 1 + \cos x$ ($\cos x \neq 1$). Latihan: temukan dan perbaiki tiga pencoretan ilegal pada lembar kerja simulasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencoretan faktor juga wajib menyertakan syarat bahwa faktor yang dicoret tidak bernilai nol.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan manipulasi dasar yang dapat menggugurkan seluruh rantai bukti di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret $\sin x$ dari $\dfrac{\sin x + 1}{\sin x}$ dan menganggap sisanya adalah $1$ karena lupa sisa suku $\frac{\sin x}{\sin x} = 1$.</p>
  </details>

  <details>
  <summary><h3>C. Mengira fungsi trigonometri bersifat linear atau distributif</h3></summary>

  <p><strong>Catatan:</strong> Membongkar kesalahan klasik menganggap $\sin(a + b) = \sin a + \sin b$, $\cos(2x) = 2\cos x$, atau $\tan(x + y) = \tan x + \tan y$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membongkar kesalahan klasik menganggap $\sin(a + b) = \sin a + \sin b$, $\cos(2x) = 2\cos x$, atau $\tan(x + y) = \tan x + \tan y$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa simbol $\sin(u)$ adalah nama fungsi (bukan pengali variabel '$\sin$' dikali '$u$'), lalu memvalidasi kegagalannya memakai contoh tandingan [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh tandingan ringkas: $\sin(\pi/2 + \pi/2) = \sin(\pi) = 0 \neq 1 + 1 = \sin(\pi/2) + \sin(\pi/2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji: bila ragu apakah sebuah konstanta atau penjumlahan boleh ditarik keluar dari argumen fungsi trigonometri, segera substitusi $x = \pi/2$ atau $x = \pi/4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lain: klaim palsu $\cos(x/2) = \frac{1}{2}\cos x$. Pada $x = \pi$, ruas kiri $\cos(\pi/2) = 0$ sementara ruas kanan $\frac{1}{2}(-1) = -1/2$. Gugur! Latihan: cari masing-masing satu contoh tandingan untuk menolak $\sec(2x) = 2\sec x$ dan $\sin(x^2) = \sin^2 x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rumus asli $\sin(a+b)$ dan $\cos(2x)$ ada di Buku 11 dan Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali metode contoh tandingan Bab 1.C terhadap kesalahan notasi paling populer.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan tanda kurung pada $\cos(x + \pi/4)$ sebagai perkalian distributif seperti $a(b + c)$.</p>
  </details>

  <details>
  <summary><h3>D. Menghilangkan tanda nilai mutlak saat menarik akar</h3></summary>

  <p><strong>Catatan:</strong> Memperbaiki klaim keliru seperti $\sqrt{1 - \sin^2 x} = \cos x$ tanpa pembatasan kuadran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbaiki klaim keliru seperti $\sqrt{1 - \sin^2 x} = \cos x$ tanpa pembatasan kuadran.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa $\sqrt{\cos^2 x} = |\cos x|$, yang bernilai $-\cos x$ di kuadran II dan III [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kaidah baku: $\sqrt{u^2} = |u| = \begin{cases} u & u \ge 0 \\ -u & u \lt 0 \end{cases}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: setiap kali mencabut akar kuadrat di dalam identitas, periksa dulu apakah domain soal membatasi fungsi hasil akar agar selalu tak negatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi$, $\sqrt{1 - \sin^2 \pi} = \sqrt{1} = +1$, sedangkan $\cos(\pi) = -1$. Maka klaim tanpa mutlak gugur! Penulisan benar: $\sqrt{1 - \sin^2 x} = |\cos x|$. Latihan: tentukan bentuk sederhana tanpa tanda mutlak dari $\sqrt{\sec^2 x - 1}$ untuk $x$ di kuadran II ($\pi/2 \lt x \lt \pi$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada soal yang tidak menyebut kuadran, mempertahankan tanda nilai mutlak adalah satu-satunya jawaban sahih.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti disiplin Bab 7.E ke dalam daftar audit kesalahan umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\sqrt{\tan^2 x} = \tan x$ di kuadran IV padahal di sana $\tan x \lt 0$.</p>
  </details>

  <details>
  <summary><h3>E. Mengabaikan tanda minus dan salah menulis notasi pangkat</h3></summary>

  <p><strong>Catatan:</strong> Menertibkan dua jebakan tipografi yang sering mengubah arti identitas: perbedaan $\sin^2 x$ vs $\sin(x^2)$ vs $\sin^{-1} x$, serta hilangnya argumen $x$ saat menulis cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menertibkan dua jebakan tipografi yang sering mengubah arti identitas: perbedaan $\sin^2 x$ vs $\sin(x^2)$ vs $\sin^{-1} x$, serta hilangnya argumen $x$ saat menulis cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa menulis `$\sin^2 + \cos^2 = 1$` tanpa variabel $x$ atau mencampuradukkan `$\sin$` dengan `$\cos$` menghilangkan makna matematis ekspresi [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku: $(\sin x)^2 = \sin^2 x \neq \sin(x^2)$; $\frac{1}{\sin x} = (\sin x)^{-1} = \csc x \neq \sin^{-1} x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan simbol: pastikan setiap fungsi trigonometri selalu diikuti argumen yang konsisten ($x$ atau $\theta$), dan pangkat negatif $-1$ di luar fungsi ditulis sebagai pecahan atau nama resiprokal agar tak rancu dengan invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis $\cos^2 x - 1$ berbeda dari $1 - \cos^2 x$ (tanda berlawanan!). Menulis $\sin + \tan = \sin(1 + \sec)$ salah karena fungsi tanpa argumen tidak bermakna aljabar. Latihan: perbaiki lima baris bukti yang kehilangan variabel atau salah penempatan pangkat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan ketelitian simbol lanjutan diperluas secara khusus pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jaring pengaman sebelum pembaca mengerjakan latihan intensif di Bab 14 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `$\sin^2 x$` untuk maksud `$\sin(x^2)$` atau sebaliknya saat menyalin soal berantai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terstruktur Menyederhanakan Bentuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan tiga tingkat kesulitan latihan penyederhanaan ekspresi trigonometri yang mencakup seluruh identitas dasar Bab 2&ndash;5 tanpa memasuki identitas jumlah sudut [S1][S2][S4].</p>

  <details>
  <summary><h3>A. Latihan tingkat dasar: kebalikan dan hasil bagi</h3></summary>

  <p><strong>Catatan:</strong> Melatih kecepatan mengubah ekspresi pendek satu atau dua langkah ke satu fungsi tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan mengubah ekspresi pendek satu atau dua langkah ke satu fungsi tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan 6 soal fokus pada pembatalan faktor pasangan resiprokal dan pengubahan rasio $\sin/\cos$ beserta penulisan domain [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target keluaran: bentuk monomial tunggal tanpa pecahan bila memungkinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: ubah $\sec, \csc, \tan, \cot$ ke basis $\sin/\cos$, coret faktor sama sambil mencatat syarat tak nol, lalu tulis hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: sederhanakan $\tan x \cdot \cos x \cdot \csc x$. Jawab: $\frac{\sin x}{\cos x}\cdot\cos x\cdot\frac{1}{\sin x} = 1$ (syarat $\sin x \cos x \neq 0$). Latihan: sederhanakan (a) $\cot x \sin x$, (b) $\sec x \cot x$, (c) $\cos x \tan x \csc x$, (d) $\dfrac{\csc x}{\cot x}$, (e) $\dfrac{\tan x}{\sec x}$, (f) $\sin x \cos x \sec x \csc x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh soal tetap pada satu argumen sudut $x$ tanpa sudut rangkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali penguasaan Bab 3 dan Bab 4 secara terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menuliskan syarat domain awal setelah seluruh simbol berhasil dicoret menjadi angka $1$.</p>
  </details>

  <details>
  <summary><h3>B. Latihan tingkat menengah: kombinasi Pythagoras dan paritas</h3></summary>

  <p><strong>Catatan:</strong> Menguji pengenalan tiga bentuk identitas Pythagoras yang tercampur dengan argumen $-x$ dan kofungsi $\pi/2 - x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji pengenalan tiga bentuk identitas Pythagoras yang tercampur dengan argumen $-x$ dan kofungsi $\pi/2 - x$.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan paket soal yang memadukan normalisasi argumen dengan pemfaktoran atau penggantian kuadrat [S2][S3].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan kerja: paritas/kofungsi $\to$ Pythagoras $\to$ penyederhanaan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petunjuk pengerjaan: normalkan semua sudut $-x$ dan $\pi/2 - x$ terlebih dahulu pada baris 1 sebelum menggunakan identitas Pythagoras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: sederhanakan $\sec^2(-x) - \tan^2(\pi - x)$. Jawab: $\sec^2 x - (-\tan x)^2 = \sec^2 x - \tan^2 x = 1$ (syarat $\cos x \neq 0$). Latihan: sederhanakan (a) $1 - \sin^2(-x)$, (b) $\cos(\pi/2 - x)\csc x$, (c) $(\sin x + \cos x)^2 - 2\sin x \cos x$, (d) $\dfrac{\csc^2 x - 1}{\cot^2 x}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk soal (d), catat syarat tambahan $\cot x \neq 0$ selain $\sin x \neq 0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji sinergi Bab 2, Bab 5, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang tanda minus pada $\tan^2(\pi - x)$ secara keliru sebelum mengkuadratkannya.</p>
  </details>

  <details>
  <summary><h3>C. Latihan tingkat lanjut: pecahan bersusun dan sekawan</h3></summary>

  <p><strong>Catatan:</strong> Melatih penyederhanaan pecahan kompleks yang memuat penjumlahan binomial $1 \pm \sin x$, $1 \pm \cos x$, atau $\sec x \pm \tan x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyederhanaan pecahan kompleks yang memuat penjumlahan binomial $1 \pm \sin x$, $1 \pm \cos x$, atau $\sec x \pm \tan x$.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan variasi soal yang membutuhkan penyamaan penyebut atau perkalian bentuk sekawan untuk menghasilkan bentuk bebas pecahan [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target keluaran: ekspresi bebas pecahan kompleks, disarankan menyertakan satu uji angka di $x = \pi/6$ atau $\pi/3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: pilih KPK penyebut internal atau bentuk sekawan yang langsung memunculkan $1 - \sin^2 x$ atau $\sec^2 x - 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: sederhanakan $\dfrac{1}{\sec x - \tan x} - \dfrac{1}{\sec x + \tan x}$. Jawab: $(\sec x + \tan x) - (\sec x - \tan x) = 2\tan x$ ($\cos x \neq 0$). Latihan: sederhanakan (a) $\dfrac{\sin x}{1 + \cos x} + \dfrac{1 + \cos x}{\sin x}$, (b) $\dfrac{\sec x - 1}{1 - \cos x}$, (c) $\dfrac{\csc x + \cot x}{\sin x + \tan x}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan pembilang dan penyebut dikalikan faktor pembersih yang sama persis.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan taktis Bab 6 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuka tanda kurung negatif pada $-(\sec x - \tan x)$ sehingga menghasilkan $0$ alih-alih $2\tan x$.</p>
  </details>

  <details>
  <summary><h3>D. Latihan menyatakan ekspresi dalam satu fungsi target saja</h3></summary>

  <p><strong>Catatan:</strong> Mengubah ekspresi campuran menjadi pernyataan murni hanya dalam $\sin x$, hanya dalam $\cos x$, atau hanya dalam $\tan x$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah ekspresi campuran menjadi pernyataan murni hanya dalam $\sin x$, hanya dalam $\cos x$, atau hanya dalam $\tan x$.</p>

  <h4>Poin bahasan</h4>
  <p>Melatih fleksibilitas manipulasi yang sangat penting untuk substitusi aljabar dan penyelesaian persamaan di Buku 14 [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh target: ubah $2\sin^2 x - 3\cos x + 1$ murni ke dalam $\cos x$: $2(1 - \cos^2 x) - 3\cos x + 1 = -2\cos^2 x - 3\cos x + 3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: identifikasi fungsi target; ganti setiap fungsi non-target memakai hasil bagi/kebalikan/Pythagoras (tambahkan $\pm$ bila mencabut akar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lain: nyatakan $\dfrac{\sec^2 x - 2\tan x}{1 + \tan^2 x}$ dalam $\tan x$. Penyebut $1 + \tan^2 x = \sec^2 x$, pembilang $1 + \tan^2 x - 2\tan x = (1 - \tan x)^2$, hasil $= \dfrac{(1 - \tan x)^2}{1 + \tan^2 x}$. Latihan: nyatakan (a) $\sin^2 x + \cos^4 x$ hanya dalam $\cos x$, (b) $\tan x + \sec^2 x$ hanya dalam $\tan x$, (c) $\cot x \cdot \csc^2 x$ hanya dalam $\cot x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika diminta dalam $\sin x$ untuk $\cos x$ tanpa kuadran, wajib tulis $\pm\sqrt{1 - \sin^2 x}$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan alur berpikir manipulasi satu variabel yang dibutuhkan langsung pada Buku 14 (Persamaan Trigonometri).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti $\cos x$ dengan $1 - \sin x$ alih-alih $\pm\sqrt{1 - \sin^2 x}$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnostik menilai penyederhanaan teman</h3></summary>

  <p><strong>Catatan:</strong> Meningkatkan ketelitian membaca langkah aljabar dengan mencari kesalahan tersembunyi di dalam solusi yang tampak rapi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meningkatkan ketelitian membaca langkah aljabar dengan mencari kesalahan tersembunyi di dalam solusi yang tampak rapi.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan tiga contoh solusi beranotasi cacat (satu galat domain, satu galat tanda, satu galat pencoretan) untuk dikoreksi [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rubrik evaluasi: (1) validitas tiap baris; (2) kelengkapan domain; (3) apakah bentuk akhir benar-benar paling sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: periksa tiap transisi `$=$` secara terpisah dan uji ekspresi awal vs ekspresi akhir pada satu sudut kuadran II ($x = 2\pi/3$ atau $3\pi/4$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit: seorang siswa menyederhanakan $\dfrac{\cos^2 x - 1}{1 - \cos x} = \dfrac{(1 - \cos x)(1 + \cos x)}{1 - \cos x} = 1 + \cos x$. Koreksi: **salah tanda!** $\cos^2 x - 1 = -(1 - \cos^2 x) = -(1 - \cos x)(1 + \cos x)$, sehingga hasil benar adalah $-(1 + \cos x) = -1 - \cos x$ (syarat $\cos x \neq 1$). Uji $x = \pi/2$: awal $= -1/1 = -1$, akhir $= -1 - 0 = -1$. Latihan: audit tiga contoh solusi serupa yang disiapkan dengan satu kesalahan spesifik masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyederhanaan ekspresi; pembuktian klaim salah dibahas khusus pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan penyederhanaan sebelum beralih ke paket lengkap verifikasi identitas di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat apakah langkah terlihat lancar secara visual tanpa menguji satu titik angka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Terstruktur Verifikasi Identitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memuat bank latihan pembuktian identitas penuh — termasuk latihan memilah mana pernyataan yang benar-benar identitas dan mana pernyataan palsu yang wajib ditolak dengan contoh tandingan [S1][S2][S4].</p>

  <details>
  <summary><h3>A. Paket verifikasi satu ruas dasar dan menengah</h3></summary>

  <p><strong>Catatan:</strong> Melatih disiplin pembuktian lurus beranotasi mulai dari ruas yang lebih kompleks.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih disiplin pembuktian lurus beranotasi mulai dari ruas yang lebih kompleks.</p>

  <h4>Poin bahasan</h4>
  <p>Menyediakan 5 soal satu ruas yang menguji kebalikan, hasil bagi, Pythagoras, dan pecah pecahan [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format wajib: satu baris satu langkah, anotasi aturan di sisi kanan, dan domain irisan di akhir bukti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: pilih ruas paling rumit, arahkan manipulasi ke himpunan fungsi ruas tujuan, dan tutup dengan `= Ruas Kanan`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: buktikan $\dfrac{1 - \sin^2 x}{\cos x} = \cos x$ (domain $\cos x \neq 0$). Bukti: $\frac{\cos^2 x}{\cos x}$ [Pythagoras] $= \cos x$ [pencoretan]. Latihan: buktikan (a) $\sec x \cos x - \cos^2 x = \sin^2 x$, (b) $\tan x (\csc x - \sin x) = \cos x$, (c) $\dfrac{\sec x}{\tan x} = \csc x$, (d) $\dfrac{1 + \cot^2 x}{\csc x} = \csc x$, (e) $\sin x \tan x + \cos x = \sec x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh latihan tidak memerlukan rumus jumlah sudut atau sudut ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 7 dalam format soal bertahap.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan langkah memindahkan suku melintasi tanda '$=$' yang belum terbukti.</p>
  </details>

  <details>
  <summary><h3>B. Paket verifikasi dua ruas dan bentuk sekawan</h3></summary>

  <p><strong>Catatan:</strong> Melatih kemampuan menangani identitas simetris yang melibatkan pasangan sekawan $1 \pm \sin x$, $1 \pm \cos x$, dan $\sec x \pm 1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kemampuan menangani identitas simetris yang melibatkan pasangan sekawan $1 \pm \sin x$, $1 \pm \cos x$, dan $\sec x \pm 1$.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan 4 soal verifikasi yang sangat cocok menggunakan metode dua ruas menuju bentuk perantara $M$ maupun pengalian sekawan [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target: temukan bentuk tengah $M$ murni dalam $\sin x$ dan $\cos x$, lalu susun ulang menjadi satu rantai lurus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: buat draf dua kolom terpisah untuk LHS dan RHS; pastikan keduanya berakhir pada bentuk aljabar identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: buktikan $\dfrac{\csc x - 1}{\cot x} = \dfrac{\cot x}{\csc x + 1}$. Draf kiri: $\frac{(1 - \sin x)/\sin x}{\cos x/\sin x} = \frac{1 - \sin x}{\cos x}$. Draf kanan: $\frac{\cos x}{1 + \sin x} = \frac{\cos x(1 - \sin x)}{1 - \sin^2 x} = \frac{1 - \sin x}{\cos x}$. Sama di $M = \frac{1 - \sin x}{\cos x}$! Latihan: buktikan (a) $\dfrac{1}{1 - \cos x} + \dfrac{1}{1 + \cos x} = 2\csc^2 x$, (b) $\dfrac{\tan x + \sin x}{\tan x - \sin x} = \dfrac{\sec x + 1}{\sec x - 1}$, (c) $\dfrac{\sec x - \cos x}{\tan x} = \sin x$, (d) $\dfrac{\cot x - \tan x}{\cot x + \tan x} = \cos^2 x - \sin^2 x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sertakan pengecualian $\sin x = 0, \cos x = 0$, dan $\sin x = \pm 1$ pada contoh.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji integrasi Bab 6.B, Bab 8, dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selesai padahal ruas kiri berakhir di $\frac{1 - \sin x}{\cos x}$ dan ruas kanan berakhir di $\frac{\cos x}{1 + \sin x}$ tanpa langkah penyamaan.</p>
  </details>

  <details>
  <summary><h3>C. Paket verifikasi identitas kofungsi dan paritas</h3></summary>

  <p><strong>Catatan:</strong> Menguji penggabungan transformasi sudut $(\pi/2 - x)$, $(-x)$, dan $(\pi - x)$ ke dalam bukti lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji penggabungan transformasi sudut $(\pi/2 - x)$, $(-x)$, dan $(\pi - x)$ ke dalam bukti lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan 4 soal yang menuntut ketelitian normalisasi sudut sebelum langkah aljabar utama [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah pertama wajib: ubah semua argumen menjadi $x$ menggunakan tabel Bab 12.B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: tandai sudut bukan-$x$, konversi fungsi dan tanda secara akurat, lalu lanjutkan pembuktian satu ruas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: buktikan $\sin(\pi/2 - x)\tan(-x) = -\sin x$. Bukti: $(\cos x)(-\tan x) = -\cos x \cdot \frac{\sin x}{\cos x} = -\sin x$ ($\cos x \neq 0$). Latihan: buktikan (a) $\cos(-x)\csc(\pi/2 - x) = 1$, (b) $\dfrac{\tan(\pi - x)}{\cot(\pi/2 - x)} = -1$, (c) $\sin^2(\pi/2 - x) + \cos^2(\pi - x) = 2\cos^2 x$, (d) $\sec(\pi/2 - x)\sin(-x) = -1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua sudut berada pada kelipatan $\pi/2$ dan $\pi$; sudut campuran seperti $\pi/3 + x$ berada di Buku 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah $\sin(\pi/2 - x)$ ke $\cos x$ namun lupa membalik tanda pada fungsi ganjil $\tan(-x)$.</p>
  </details>

  <details>
  <summary><h3>D. Soal memilah: identitas benar atau klaim palsu?</h3></summary>

  <p><strong>Catatan:</strong> Melatih kewaspadaan kritis agar tidak menghabiskan waktu mencoba membuktikan pernyataan yang sebenarnya salah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kewaspadaan kritis agar tidak menghabiskan waktu mencoba membuktikan pernyataan yang sebenarnya salah.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan campuran 6 pernyataan: 3 identitas sahih (wajib dibuktikan) dan 3 klaim palsu (wajib ditolak dengan satu contoh tandingan) [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan keputusan: uji $x = \pi/6$ atau $\pi/3$ terlebih dahulu bila klaim terlihat mencurigakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) uji satu sudut istimewa bukan nol; (2) bila tidak sama, langsung tulis 'Bukan identitas' dan sajikan hitung kedua ruasnya; (3) bila sama, lanjutkan bukti aljabar umum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $\tan^2 x + \cot^2 x = 2$. Pilih $x = \pi/6$: $(\frac{\sqrt{3}}{3})^2 + (\sqrt{3})^2 = \frac{1}{3} + 3 = \frac{10}{3} \neq 2$. Jadi **bukan identitas** (meski cocok di $x = \pi/4$!). Latihan: pilah dan tindak lanjuti: (a) $\sin x \sec x = \tan x$, (b) $\cos^2 x - \sin^2 x = 1$, (c) $\sec x + \csc x = \frac{1}{\cos x + \sin x}$, (d) $\csc^2 x - \cot^2 x = 1$, (e) $\tan(-x) = \tan x$, (f) $\frac{1 - \cos^2 x}{\sin x} = \sin x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan (b) adalah persamaan bersyarat yang benar hanya di $x = k\pi$; untuk menolaknya sebagai identitas cukup satu titik seperti $x = \pi/2$.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan logika kritis Bab 1.A dan Bab 1.C dalam skenario nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $x = \pi/4$ sebagai satu-satunya uji untuk $\tan^2 x + \cot^2 x = 2$ lalu menyimpulkan secara keliru bahwa itu identitas.</p>
  </details>

  <details>
  <summary><h3>E. Latihan verifikasi berderajat empat dan enam</h3></summary>

  <p><strong>Catatan:</strong> Menguji daya tahan aljabar dan kreativitas pemfaktoran pada identitas pangkat genap tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji daya tahan aljabar dan kreativitas pemfaktoran pada identitas pangkat genap tinggi.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan 3 soal penutup yang memadukan pemfaktoran selisih kuadrat, binomial, dan penambahan nol kreatif [S3][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola kunci: $\sec^4 x - \tan^4 x$, $\sin^4 x + \cos^4 x$, dan $\sin^6 x + \cos^6 x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: substitusi sementara $u = \sin^2 x, v = \cos^2 x$ (dengan $u + v = 1$) agar struktur aljabar mudah terlihat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: buktikan $\sin^4 x + 2\sin^2 x \cos^2 x + \cos^4 x = 1$. Bukti: faktorkan sebagai $(\sin^2 x + \cos^2 x)^2 = 1^2 = 1$. Latihan: buktikan (a) $\csc^4 x - \cot^4 x = 2\cot^2 x + 1$, (b) $\cos^4 x - \sin^4 x = 1 - 2\sin^2 x$, (c) $\tan^4 x + \tan^2 x = \sec^4 x - \sec^2 x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah hasil ke bentuk sudut rangkap $\cos(2x)$ karena itu milik Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan murni pembuktian sebelum melangkah ke soal cerita dan aplikasi di Bab 16&ndash;17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah seluruh pangkat empat ke dalam $\sin x$ dan $\cos x$ tanpa mengenali faktor selisih kuadrat terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Soal Cerita Pembuktian Klaim Geometris dan Fisika Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana identitas fundamental digunakan untuk membuktikan klaim hubungan rumus dalam geometri bidang, kemiringan, dan fisika dasar tanpa bergantung pada angka tertentu [S1][S2][S5].</p>

  <details>
  <summary><h3>A. Membuktikan konsistensi rumus proyeksi dan kemiringan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dua rumus perhitungan tinggi atau kemiringan yang ditulis dengan fungsi berbeda sebenarnya identik secara matematis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa dua rumus perhitungan tinggi atau kemiringan yang ditulis dengan fungsi berbeda sebenarnya identik secara matematis.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan rumus tinggi menara $h_1 = r\sin\theta$ dan $h_2 = d\tan\theta$ dengan hubungan jarak mendatar $d = r\cos\theta$ melalui identitas hasil bagi [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan geometris: $d = r\cos\theta$, $h = r\sin\theta$, sehingga $h/d = \tan\theta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian klaim: (1) definisikan besaran fisik konstan dan sudut $\theta \in (0, \pi/2)$; (2) substitusi satu rumus ke rumus lain; (3) terapkan identitas dasar sampai keduanya bertemu persis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang surveyor memakai $h = \dfrac{d}{\cot\theta}$ sementara surveyor kedua memakai $h = d\tan\theta$. Keduanya menghasilkan nilai identik untuk $\theta \in (0, \pi/2)$ karena $1/\cot\theta = \tan\theta$ (identitas kebalikan). Latihan: buktikan bahwa rumus panjang tali miring $L_1 = H\csc\theta$ dan $L_2 = \sqrt{H^2 + (H\cot\theta)^2}$ identik untuk $\theta \in (0, \pi/2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi sudut pada kuadran I sesuai konteks panjang fisik positif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri terapan Buku 07 Bab 18 dengan pembuktian identitas Buku 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji dua atau tiga angka sudut lalu langsung mengklaim kedua rumus surveyor pasti selalu identik.</p>
  </details>

  <details>
  <summary><h3>B. Membuktikan kesetaraan dua rumus luas dan keliling segitiga</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan identitas hasil bagi dan Pythagoras untuk membuktikan bahwa beberapa variasi rumus luas segitiga siku-siku ekuivalen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan identitas hasil bagi dan Pythagoras untuk membuktikan bahwa beberapa variasi rumus luas segitiga siku-siku ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan kesetaraan $L = \frac{1}{2}a^2\tan\theta = \frac{1}{2}b^2\cot\theta = \frac{1}{2}c^2\sin\theta\cos\theta$ dari sisi alas $a = c\cos\theta$ dan tinggi $b = c\sin\theta$ [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga rumus luas ekuivalen pada segitiga siku-siku (hipotenusa $c$, sudut lancip $\theta$): $\frac{1}{2}a^2\tan\theta$, $\frac{1}{2}b^2\cot\theta$, dan $\frac{1}{2}c^2\sin\theta\cos\theta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: substitusi $a = c\cos\theta$ dan $b = c\sin\theta$ ke masing-masing rumus lalu sederhanakan memakai $\tan\theta = \sin\theta/\cos\theta$ dan $\cot\theta = \cos\theta/\sin\theta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\frac{1}{2}a^2\tan\theta = \frac{1}{2}(c^2\cos^2\theta)\frac{\sin\theta}{\cos\theta} = \frac{1}{2}c^2\sin\theta\cos\theta$. Uji segitiga $3$-$4$-$5$ ($a=4, b=3, c=5, \sin\theta=3/5, \cos\theta=4/5$): ketiga rumus memberi tepat $L = 6$. Latihan: buktikan kesetaraan rumus keliling $K = c(1 + \sin\theta + \cos\theta) = a(\sec\theta + \tan\theta + 1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk segitiga siku-siku; aturan sinus dan kosinus untuk segitiga sembarang berada di Rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan identitas untuk mengonfirmasi konsistensi rumus rekayasa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\frac{1}{2}c^2\sin\theta\cos\theta$ memerlukan sudut ganda padahal cukup dibiarkan dalam bentuk hasil kali.</p>
  </details>

  <details>
  <summary><h3>C. Klaim energi dan komponen vektor pada bidang miring</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah kuadrat komponen normal dan komponen sejajar gaya berat pada bidang miring selalu sama dengan kuadrat gaya berat total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jumlah kuadrat komponen normal dan komponen sejajar gaya berat pada bidang miring selalu sama dengan kuadrat gaya berat total.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan $\sin^2\theta + \cos^2\theta = 1$ untuk menunjukkan $(mg\sin\theta)^2 + (mg\cos\theta)^2 = (mg)^2$ tanpa bergantung pada sudut kemiringan $\theta$ [S1][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen gaya: $W_{\parallel} = W\sin\theta$, $W_{\perp} = W\cos\theta$. Invarian: $W_{\parallel}^2 + W_{\perp}^2 = W^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian: (1) kuadratkan kedua komponen; (2) tarik faktor sekutu $W^2$; (3) terapkan $\sin^2\theta + \cos^2\theta = 1$; (4) tarik kesimpulan independensi terhadap sudut $\theta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk balok $W = 50\text{ N}$ pada bidang miring $\theta = 30^\circ$, $W_{\parallel} = 25\text{ N}$ dan $W_{\perp} = 25\sqrt{3}\text{ N}$. Jumlah kuadrat: $625 + 1875 = 2500 = 50^2$. Pada $\theta = 60^\circ$, hasilnya tetap $2500$. Latihan: buktikan bahwa rasio gaya sejajar terhadap gaya normal hanya bergantung pada $\tan\theta$ dan bebas dari massa $m$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan aljabar vektor komponen ortogonal; dinamika gesekan lanjutan dibahas pada Bidang 03 (Fisika).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan contoh fisik paling konkret mengapa identitas Pythagoras melambangkan kekekalan magnitudo.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung $W\sin\theta + W\cos\theta$ dan menyamakannya dengan $W$.</p>
  </details>

  <details>
  <summary><h3>D. Membantah klaim penyederhanaan keliru dalam laporan teknis</h3></summary>

  <p><strong>Catatan:</strong> Melatih posisi sebagai pemeriksa yang menguji dan menyanggah rumus pintas yang keliru memakai contoh tandingan numerik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih posisi sebagai pemeriksa yang menguji dan menyanggah rumus pintas yang keliru memakai contoh tandingan numerik.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan kasus klaim palsu seperti mengira faktor daya total $\sqrt{\cos^2\phi + \sin^2\phi} = \cos\phi + \sin\phi$ yang melebihi $100\%$ [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecekan batas fisik: untuk setiap $\phi \in (0, \pi/2)$, $\cos\phi + \sin\phi \gt 1$ (misal di $\phi = \pi/4$ bernilai $\sqrt{2} \approx 1{,}414$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bantahan: (1) pilih satu sudut operasi wajar seperti $\phi = 45^\circ$ atau $30^\circ$; (2) hitung rumus asli vs rumus klaim; (3) tunjukkan kontradiksi angkanya beserta alasan matematisnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang analis mengganti faktor koreksi $\sqrt{1 - \cos^2\phi}$ dengan $1 - \cos\phi$ pada $\phi = 60^\circ$: nilai benar $\sin(60^\circ) = \sqrt{3}/2 \approx 0{,}866$, sedangkan rumus pintas memberi $1 - 0{,}5 = 0{,}500$ (galat $-42{,}3\%$!). Latihan: bantah klaim bahwa $\sec\theta - \tan\theta = 1 - \sin\theta$ dengan memilih satu sudut uji yang jelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke teori rangkaian listrik arus bolak-balik; fokus pada pembuktian/bantahan rumus trigonometri.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah teknik contoh tandingan Bab 1.C menjadi keterampilan audit dokumen teknis.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sudut ekstrem $0^\circ$ yang membuat kedua rumus kebetulan sama ($0 = 0$) sehingga galat lolos.</p>
  </details>

  <details>
  <summary><h3>E. Menyederhanakan rumus jarak tempuh berparameter sudut</h3></summary>

  <p><strong>Catatan:</strong> Merampingkan formula teknis yang memuat banyak rasio resiprokal menjadi satu fungsi tunggal sebelum evaluasi angka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merampingkan formula teknis yang memuat banyak rasio resiprokal menjadi satu fungsi tunggal sebelum evaluasi angka.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan bagaimana penyederhanaan analitik mengurangi operasi pembagian dan memperkecil kesalahan pembulatan numerik [S3][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh rumus: $d(\theta) = L\left(\dfrac{1 + \tan^2\theta}{\sec\theta}\right)$ direduksi menjadi $L\sec\theta$ untuk $\theta \in (0, \pi/2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) sederhanakan faktor trigonometri menggunakan identitas dasar; (2) nyatakan syarat sudut; (3) bandingkan jumlah operasi aritmetika sebelum dan sesudah penyederhanaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus awal $L\frac{1+\tan^2\theta}{\sec\theta}$ membutuhkan 5 operasi ($\tan$, kuadrat, tambah 1, $\sec$, bagi). Dengan identitas $1 + \tan^2\theta = \sec^2\theta$, rumus turun menjadi $L\sec\theta$ (hanya 2 operasi). Pada $\theta = 60^\circ, L = 10$, keduanya memberi tepat $20$. Latihan: sederhanakan rumus waktu tempuh $t(\theta) = \dfrac{H}{v}\left(\csc\theta - \cot\theta\cos\theta\right)$ menjadi satu suku tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan turunan untuk mencari sudut minimum berada di mata kuliah Kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat komputasi langsung dari keterampilan Bab 6 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan angka desimal ke rumus mentah yang belum disederhanakan sehingga terjadi penumpukan pembulatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Menaksir Kesetaraan Bentuk Secara Numerik dan Grafik</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih cara memanfaatkan tabel nilai numerik serta tumpang-tindih grafik sebagai uji kewajaran awal (*sanity check*) sebelum dan sesudah pembuktian simbolik dilakukan [S1][S4][S6].</p>

  <details>
  <summary><h3>A. Uji tabel tiga sudut acak di kuadran berbeda</h3></summary>

  <p><strong>Catatan:</strong> Menyusun protokol pengujian numerik cepat pada tiga sudut tidak istimewa dan lintas kuadran guna menghindari kebetulan titik tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun protokol pengujian numerik cepat pada tiga sudut tidak istimewa dan lintas kuadran guna menghindari kebetulan titik tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Memilih sudut uji seperti $x = 0{,}5;\; 2{,}1;\; 4{,}0$ rad (kuadran I, II, III) untuk membandingkan nilai ruas kiri dan ruas kanan hingga empat desimal [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria konsistensi numerik: $|f(x_i) - g(x_i)| \lt 10^{-4}$ pada seluruh titik uji di dalam domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) pastikan kalkulator/skrip dalam mode radian; (2) hindari sudut $0, \pi/4, \pi/2, \pi$; (3) evaluasi $f(x_i)$ dan $g(x_i)$ secara terpisah lalu catat selisih mutlaknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji apakah $\sqrt{1 - \cos^2 x}$ setara dengan $\sin x$. Pada $x = 0{,}5$ rad (kuadran I): keduanya $+0{,}4794$. Pada $x = 4{,}0$ rad (kuadran III): $\sqrt{1 - \cos^2(4)} \approx +0{,}7568$, sedangkan $\sin(4) \approx -0{,}7568$ (selisih $1{,}5136$!). Kuadran III langsung membongkar kesalahan hilangnya tanda mutlak! Latihan: jalankan uji tiga sudut untuk memeriksa klaim $\dfrac{1}{\sec x - \tan x} = \sec x + \tan x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji tiga sudut tetap bukan bukti matematis formal; ia berfungsi sebagai alat deteksi awal yang sangat kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan uji contoh tandingan tunggal (Bab 1.C) menjadi protokol kuadran lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memilih sudut kuadran I sehingga gagal mendeteksi kesalahan tanda di kuadran II, III, atau IV.</p>
  </details>

  <details>
  <summary><h3>B. Overlay grafik dua ruas untuk mendeteksi ketidaksetaraan</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan perangkat grafik (Desmos/GeoGebra/Python) untuk memplot ruas kiri dan ruas kanan secara bersamaan dan memeriksa apakah keduanya berimpit sempurna.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perangkat grafik (Desmos/GeoGebra/Python) untuk memplot ruas kiri dan ruas kanan secara bersamaan dan memeriksa apakah keduanya berimpit sempurna.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa bila ada selisih kecil yang terlihat sebagai dua kurva terpisah, klaim pasti bukan identitas; namun bila berimpit sempurna tetap wajib dibuktikan aljabar [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode selisih: plot $h(x) = f(x) - g(x)$. Untuk identitas sahih, grafik $h(x)$ berupa garis mendatar $y = 0$ (berlubang di titik pengecualian domain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah overlay: (1) plot $y_1 = \text{LHS}$ dengan garis tebal dan $y_2 = \text{RHS}$ dengan garis putus-putus warna kontras; (2) atau plot $y_3 = \text{LHS} - \text{RHS}$ dan perbesar skala $y$ ke $[-0{,}1, 0{,}1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memplot $y = \tan x \cot x - 1$ menghasilkan garis datar tepat di $y = 0$ dengan lubang tak terdefinisi di setiap kelipatan $\pi/2$. Sebaliknya, memplot $y = \sin(2x) - 2\sin x$ langsung menampilkan gelombang berosilasi hingga $\pm 3{,}5$, membuktikan bukan identitas. Latihan: prediksi tampilan grafik selisih $h(x) = \sec^2 x - \tan^2 x - 1$ beserta lubang domainnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan pembulatan perangkat lunak dapat menampilkan derau mikro ($\sim 10^{-15}$) di sekitar $y = 0$; itu bukan kegagalan identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keterampilan membaca grafik Buku 06&ndash;07 dengan verifikasi identitas Buku 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai plot beresolusi rendah pada jendela besar sebagai bukti sahih padahal ada selisih $0{,}01$ yang tak tampak.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali identitas hampir sama yang menipu secara visual</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis pasangan ekspresi yang nilainya berdekatan untuk sudut kecil ($x \approx 0$), namun sebenarnya bukan identitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pasangan ekspresi yang nilainya berdekatan untuk sudut kecil ($x \approx 0$), namun sebenarnya bukan identitas.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan $\tan x$ vs $\sin x$ (sama-sama $\approx x$ di dekat $0$) dan $1 - \cos x$ vs $\frac{1}{2}x^2$ agar pembaca tidak tertipu kesamaan lokal [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh selisih sudut kecil: pada $x = 0{,}1$ rad, $\sin(0{,}1) \approx 0{,}0998$ dan $\tan(0{,}1) \approx 0{,}1003$ (selisih hanya $0{,}0005$!). Pada $x = 1{,}0$ rad, $\sin(1) \approx 0{,}8415$ sedangkan $\tan(1) \approx 1{,}5574$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah antisipasi: selalu masukkan minimal satu sudut besar (misal $x \in [1{,}0, 2{,}5]$ rad) saat melakukan uji numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membandingkan $\sin x$ dan $\tan x$ hanya pada jendela $[-0{,}2, 0{,}2]$ membuatnya tampak identik. Memperlebar jendela ke $[-1{,}4, 1{,}4]$ langsung menampakkan perbedaan mencolok. Latihan: uji numerik $\cos x$ vs $1 - x^2/2$ pada $x = 0{,}1$ dan $x = 1{,}2$ rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi Taylor/Maclaurin berada di ranah Kalkulus; di sini cukup ditunjukkan sebagai peringatan terhadap kesamaan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari kesimpulan prematur saat menggunakan kalkulator pada sudut kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan dua fungsi identik hanya karena plot di $[-0{,}5, 0{,}5]$ tampak berimpit.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir galat pembulatan kalkulator dalam verifikasi numerik</h3></summary>

  <p><strong>Catatan:</strong> Membedakan selisih nyata akibat identitas salah dari derau *floating-point* bernilai sangat kecil ($10^{-16}$ hingga $10^{-14}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan selisih nyata akibat identitas salah dari derau *floating-point* bernilai sangat kecil ($10^{-16}$ hingga $10^{-14}$).</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan mengapa evaluasi $\sin^2(1{,}2) + \cos^2(1{,}2) - 1$ di komputer bisa bernilai `1.11e-16` namun tetap merupakan identitas sejati [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang toleransi praktis: selisih $|f(x) - g(x)| \le 10^{-12}$ biasanya berasal dari presisi biner; selisih $\ge 10^{-6}$ wajib dicurigai sebagai galat identitas atau salah ketik tanda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: jika selisih berada di kisaran $10^{-15}$, ulangi dengan bentuk eksak pecahan/akar sudut istimewa (misal $x = \pi/6$) untuk konfirmasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di IEEE 754 presisi ganda, $\tan(\pi/4) - 1 = -1{,}11 \times 10^{-16}$ karena nilai $\pi/4$ biner terpotong di bit ke-53. Sebaliknya, pada klaim salah $\sec(1) - 1/\sin(1) \approx 0{,}6624$, selisihnya ratusan triliun kali lebih besar dari derau mesin! Latihan: tafsirkan dua keluaran selisih numerik: `2.22e-16` vs `0.0045`.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada literasi numerik pengguna kalkulator/Python; tidak membahas struktur internal IEEE 754 secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan peringatan presisi komputasi Buku 07 Bab 11.D ke dalam pengujian identitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak identitas sahih hanya karena komputer menampilkan `1.11e-16` alih-alih angka `0` murni.</p>
  </details>

  <details>
  <summary><h3>E. Alur kerja terpadu: taksir, buktikan, lalu uji balik</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan uji numerik/grafik dengan pembuktian aljabar dalam satu siklus verifikasi yang cepat dan tahan kesalahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan uji numerik/grafik dengan pembuktian aljabar dalam satu siklus verifikasi yang cepat dan tahan kesalahan.</p>

  <h4>Poin bahasan</h4>
  <p>Menetapkan alur 3 tahap: (1) Taksir numerik di 2&ndash;3 sudut kuadran berbeda; (2) Buktikan secara aljabar ketat bila lolos taksiran; (3) Uji satu titik akhir serta domain pengecualian [S1][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus 3 tahap: Taksir $\to$ Buktikan (atau Sanggah) $\to$ Verifikasi Domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: jangan langsung membuktikan klaim asing tanpa taksiran; jangan berhenti di taksiran tanpa pembuktian aljabar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dihadapi klaim $\dfrac{1 - \tan^2 x}{1 + \tan^2 x} = 1 - 2\sin^2 x$. Tahap 1 (taksir di $x = \pi/6$): LHS $= (1 - 1/3)/(1 + 1/3) = (2/3)/(4/3) = 1/2$; RHS $= 1 - 2(1/4) = 1/2$ (lolos!). Tahap 2 (bukti): ubah $\tan^2 x$ ke $\sin^2 x/\cos^2 x$, kalikan $\cos^2 x$ atas-bawah memberi $\cos^2 x - \sin^2 x = (1 - \sin^2 x) - \sin^2 x = 1 - 2\sin^2 x$. Tahap 3 (domain): $x \neq \pi/2 + k\pi$. Latihan: terapkan siklus 3 tahap pada klaim $\dfrac{\cot^2 x - 1}{\cot^2 x + 1} = 2\cos^2 x - 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tetap menjaga batas buku: tidak mengubah $1 - 2\sin^2 x$ menjadi $\cos(2x)$ (ranah Buku 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju pembahasan disiplin simbol pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengerjakan pembuktian 10 baris pada soal salah ketik yang sebenarnya bisa gugur dalam 5 detik uji numerik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Identitas dan Ketelitian Simbol Matematis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada kualitas penulisan bukti: kejelasan notasi, penghematan kurung yang tepat, keterbacaan domain pada setiap transisi, serta pemeliharaan presisi eksak tanpa pembulatan dini [S1][S2][S6].</p>

  <details>
  <summary><h3>A. Disiplin tanda kurung dan prioritas operasi trigonometri</h3></summary>

  <p><strong>Catatan:</strong> Mencegah ambiguitas penulisan antara $\sin(x) + 1$ dan $\sin(x + 1)$, atau $-\cos^2 x$ dan $(-\cos x)^2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah ambiguitas penulisan antara $\sin(x) + 1$ dan $\sin(x + 1)$, atau $-\cos^2 x$ dan $(-\cos x)^2$.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa $-\cos^2 x = -(\cos x)^2$ (selalu $\le 0$), sedangkan $(-\cos x)^2 = \cos^2 x$ (selalu $\ge 0$) [S1][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prioritas standar: (1) Argumen dalam kurung; (2) Pangkat fungsi $\sin^2 x$; (3) Perkalian/pembagian; (4) Tanda minus depan dan penjumlahan/pengurangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: gunakan tanda kurung eksplisit setiap kali argumen memiliki dua suku atau setiap kali suku negatif dipangkatkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = 0$, $-\cos^2(0) = -(1)^2 = -1$, sedangkan $(-\cos 0)^2 = (-1)^2 = +1$. Pada $\sin x + 1$, tanpa kurung berarti $(\sin x) + 1$, bukan $\sin(x + 1)$. Latihan: sisipkan tanda kurung yang memperjelas urutan operasi pada lima ekspresi campuran tanpa mengubah nilainya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada notasi cetak dan tulisan tangan matematika standar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pencegahan salah notasi Bab 13.E dengan kaidah positif penulisan rapi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `-sin^2 x` ketika yang dimaksud adalah `(-sin x)^2`, sehingga salah mengganti tanda negatif.</p>
  </details>

  <details>
  <summary><h3>B. Menjaga variabel argumen yang seragam sepanjang bukti</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kesalahan menghilangkan variabel (`sin`, `cos`) atau mencampur dua nama variabel berbeda (`x` dan `$\theta$`) dalam satu rantai bukti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan menghilangkan variabel (`sin`, `cos`) atau mencampur dua nama variabel berbeda (`x` dan `$\theta$`) dalam satu rantai bukti.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan mengapa setiap baris yang mengganti $\sin x$ menjadi sekadar `s` hanya boleh dilakukan di kertas buram atau setelah mendeklarasikan substitusi eksplisit `Misalkan s = sin x` [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penulisan bersih: deklarasikan simbol singkatan secara eksplisit di awal bukti jika ingin menggunakannya, lalu kembalikan ke simbol asli di baris kesimpulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit tulisan: baca seluruh baris bukti dan pastikan tidak ada kata `sin`, `cos`, `tan` yang berdiri tanpa argumen sudut di belakangnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis `Misalkan s = sin x dan c = cos x. Maka (1 - c^2)/s = s^2/s = s = sin x (syarat sin x != 0)` jauh lebih sahih dan rapi daripada menulis `(1 - cos^2)/sin = sin`. Latihan: rapikan sebuah bukti singkat yang kehilangan argumen variabel di tiga baris pertengahan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan variabel sudut Yunani ($\alpha, \beta, \theta$) sepenuhnya setara selama konsisten dalam satu bukti.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kualitas komunikasi matematis yang memenuhi standar buku teks dan jurnal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur `x` di ruas kiri dan `$\theta$` di ruas kanan dalam satu pernyataan identitas.</p>
  </details>

  <details>
  <summary><h3>C. Ketelitian penulisan notasi kuadrat, invers, dan kebalikan</h3></summary>

  <p><strong>Catatan:</strong> Membedakan secara tegas tiga arti penulisan eksponen pada nama fungsi trigonometri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara tegas tiga arti penulisan eksponen pada nama fungsi trigonometri.</p>

  <h4>Poin bahasan</h4>
  <p>Menampilkan perbandingan langsung $\cos^2 x = (\cos x)^2$, $\cos(x^2)$, $\cos^{-1} x = \arccos x$, dan $(\cos x)^{-1} = \frac{1}{\cos x} = \sec x$ [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengecualian konvensi historis: untuk $n \ge 2$, $\sin^n x = (\sin x)^n$; khusus untuk $n = -1$, $\sin^{-1} x$ umumnya dibaca sebagai **fungsi invers** $\arcsin x$, bukan $1/\sin x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman penulis: bila bermaksud kebalikan, selalu tulis `1/sin x` atau `csc x`; hindari menulis `sin^{-1} x` untuk resiprokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/2$, $\sin^{-1}(\sin(\pi/2)) = \sin^{-1}(1) = \pi/2$, sementara $(\sin(\pi/2))^{-1} = 1^{-1} = 1$. Dua hasil yang sama sekali berbeda! Latihan: tulis ulang empat ekspresi berpangkat negatif agar bebas ambiguitas antara invers dan resiprokal.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada tata tulis notasi; grafik dan sifat fungsi invers tetap milik Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pembedaan Bab 3.E dan Bab 13.E sebagai standar editorial.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `tan^{-1} x = cot x` dalam bukti identitas yang justru membingungkan pembaca yang mengenal `tan^{-1}` sebagai `arctan`.</p>
  </details>

  <details>
  <summary><h3>D. Menulis pernyataan domain dan kesimpulan bukti yang lengkap</h3></summary>

  <p><strong>Catatan:</strong> Membakukan kalimat penutup pembuktian sehingga mencakup batas keabsahan domain secara eksplisit dan sopan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan kalimat penutup pembuktian sehingga mencakup batas keabsahan domain secara eksplisit dan sopan.</p>

  <h4>Poin bahasan</h4>
  <p>Menampilkan tiga pola penutup standar: `untuk semua x in R`, `untuk x != pi/2 + k*pi, k in Z`, dan `untuk x in (0, pi/2)` [S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Template penutup: `Dengan demikian, [LHS] = [RHS] terbukti untuk semua x in R dengan [syarat pengecualian].`</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah akhir: kumpulkan seluruh syarat pengecualian dari baris pertama sampai baris terakhir, sederhanakan gabungannya (misal `cos x != 0` dan `sin x != 0` dapat digabung menjadi `x != k*pi/2, k in Z`), lalu tulis di kalimat kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bukti $\tan x + \cot x = \sec x \csc x$, syarat $\cos x \neq 0$ dan $\sin x \neq 0$ digabung rapi menjadi `$x \neq \frac{k\pi}{2},\; k \in \mathbb{Z}$`. Latihan: gabungkan syarat pengecualian untuk tiga identitas campuran menjadi satu ekspresi indeks $k \in \mathbb{Z}$ paling ringkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi interval topologis rumit; himpunan bilangan bulat $k \in \mathbb{Z}$ sudah mencukupi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan ketelitian akademis di seluruh contoh Buku 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `x != pi/2` saja tanpa menyertakan perulangan periodik `+ k*pi` untuk seluruh bilangan bulat $k$.</p>
  </details>

  <details>
  <summary><h3>E. Presisi eksak dalam verifikasi dibanding pembulatan desimal</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan mengapa bukti dan uji utama selalu mengutamakan bentuk akar/pecahan eksak daripada angka desimal terpotong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan mengapa bukti dan uji utama selalu mengutamakan bentuk akar/pecahan eksak daripada angka desimal terpotong.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan pengujian $\sec^2(\pi/6) - \tan^2(\pi/6)$ memakai bentuk eksak ($4/3 - 1/3 = 1$) vs pembulatan terlalu dini ($1{,}15^2 - 0{,}58^2 = 1{,}3225 - 0{,}3364 = 0{,}9861$) [S5][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan presisi: tahan seluruh pecahan dan tanda akar hingga langkah paling akhir; bila desimal diperlukan, gunakan minimal 4&ndash;5 angka bermakna.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: evaluasi sudut istimewa memakai nilai tabel eksak ($\sqrt{3}/3, \sqrt{2}/2, 2\sqrt{3}/3$) dan rasionalkan penyebut sebelum menjumlahkan pecahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $x = \pi/3$, uji eksak $\tan(\pi/3)\cot(\pi/3) = (\sqrt{3})(\sqrt{3}/3) = 3/3 = 1$ (tepat!). Bila dibulatkan dua desimal menjadi $1{,}73 \times 0{,}58 = 1{,}0034$ (melenceng!). Latihan: buktikan kesesuaian eksak $\sin(\pi/3)\sec(\pi/3) = \tan(\pi/3)$ dan bandingkan dengan galat bila memakai pembulatan 2 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis perambatan galat numerik tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus menuju kajian kasus verifikasi berantai di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan $\sqrt{3} \approx 1{,}7$ di baris pertama lalu terkejut ketika hasil akhirnya tidak tepat sama dengan $1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Verifikasi Berantai dan Jembatan Buku Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan enam kajian kasus komprehensif yang menggabungkan seluruh pilar identitas dasar, strategi dekomposisi, audit bukti bermasalah, pemeriksaan numerik Python, dan peta transisi menuju Buku 11&ndash;15 [S1][S2][S4][S6].</p>

  <details>
  <summary><h3>A. Kajian kasus 1: pembuktian berantai keluarga sekan-tangen</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan satu rantai kesamaan tiga ruas bertingkat yang seluruhnya bertumpu pada pasangan sekawan dan Pythagoras.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan satu rantai kesamaan tiga ruas bertingkat yang seluruhnya bertumpu pada pasangan sekawan dan Pythagoras.</p>

  <h4>Poin bahasan</h4>
  <p>Menguraikan langkah pembuktian $\dfrac{1}{\sec x - \tan x} - \dfrac{1}{\cos x} = \dfrac{\sin x}{\cos x} = \tan x$ lalu memperluasnya ke bentuk kuadrat [S1][S2].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai target: $\dfrac{\cos x}{1 - \sin x} - \dfrac{1}{\cos x} = \dfrac{1}{\sec x - \tan x} - \sec x = \tan x$, domain $x \neq \pi/2 + k\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: (1) buktikan tautan pertama lewat pembagian atas-bawah oleh $\cos x$; (2) buktikan tautan kedua lewat identitas sekawan $(\sec x - \tan x)(\sec x + \tan x) = 1$; (3) gabungkan seluruh syarat domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tautan kedua, $\frac{1}{\sec x - \tan x} - \sec x = (\sec x + \tan x) - \sec x = \tan x$. Uji $x = \pi/6$: $\frac{\sqrt{3}/2}{1 - 1/2} - \frac{2\sqrt{3}}{3} = \sqrt{3} - \frac{2\sqrt{3}}{3} = \frac{\sqrt{3}}{3} = \tan(\pi/6)$! Latihan: susun rantai kesamaan tiga ruas paralel untuk keluarga $\csc x$ dan $\cot x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identitas rasional sudut tunggal; rumus penjumlahan sudut tidak dilibatkan.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum penerapan penuh Bab 2.B, Bab 6.B, dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa $\sec x - \tan x \neq 0$ pada seluruh domain $\cos x \neq 0$ sebelum menggunakannya sebagai penyebut.</p>
  </details>

  <details>
  <summary><h3>B. Kajian kasus 2: identitas berantai berbasis kofungsi dan pelurus</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi satu ekspresi panjang yang memadukan sudut $(-x)$, $(\pi/2 - x)$, $(\pi - x)$, dan $(\pi + x)$ sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi satu ekspresi panjang yang memadukan sudut $(-x)$, $(\pi/2 - x)$, $(\pi - x)$, dan $(\pi + x)$ sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana seluruh ekspresi panjang mereduksi menjadi angka konstanta sederhana berkat normalisasi teratur di baris pertama [S2][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Target kasus: buktikan $\dfrac{\sin(\pi - x)\cos(\pi/2 - x)}{\tan(\pi + x)} + \dfrac{\cos(-x)\sin(\pi/2 - x)}{\cot(\pi/2 - x)\tan(\pi/2 - x)} = \sin x \cos x + \cos^2 x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah normalisasi: konversi setiap sudut bukan-$x$ satu per satu dalam tabel mini sebelum menuliskannya ke pecahan utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: $\sin(\pi - x) = \sin x$, $\cos(\pi/2 - x) = \sin x$, $\tan(\pi + x) = \tan x$. Suku pertama $= \frac{\sin^2 x}{\sin x / \cos x} = \sin x \cos x$. Suku kedua: $\cos(-x) = \cos x$, $\sin(\pi/2 - x) = \cos x$, penyebut $\tan x \cot x = 1$, sehingga suku kedua $= \cos^2 x$. Total $= \sin x \cos x + \cos^2 x$ (syarat $x \neq k\pi/2$). Uji $x = \pi/6$: $\frac{\sqrt{3}}{4} + \frac{3}{4}$. Latihan: ubah hasil akhir menjadi bentuk terfaktor $\cos x(\sin x + \cos x)$ dan verifikasi pada $x = 2\pi/3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tetap terbatas pada kelipatan sudut $\pi/2$ dan $\pi$.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5, Bab 10, dan Bab 11.D dalam satu studi kasus utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengubah tanda pada salah satu dari enam sudut sekutu sehingga seluruh penjumlahan akhir gagal.</p>
  </details>

  <details>
  <summary><h3>C. Kajian kasus 3: audit dan perbaikan bukti identitas bermasalah</h3></summary>

  <p><strong>Catatan:</strong> Melakukan bedah menyeluruh terhadap sebuah lembar bukti 8 baris yang sengaja disisipi tiga cacat logika dan aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan bedah menyeluruh terhadap sebuah lembar bukti 8 baris yang sengaja disisipi tiga cacat logika dan aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>Menemukan galat (1) perkalian silang ilegal, (2) pencoretan faktor nol tanpa catatan domain, dan (3) penghilangan tanda nilai mutlak akar, lalu menulis ulang versi bersihnya [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria audit: setiap baris diberi label `SAHIH` atau `CACAT` beserta jenis kesalahannya (logika / aljabar / domain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbaikan: pertahankan ide matematis yang benar, buang langkah ilegal dua ruas, perbaiki tanda mutlak, dan susun ulang menjadi satu rantai lurus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh audit pada klaim $\sqrt{\frac{1 - \cos x}{1 + \cos x}} = \csc x - \cot x$: cacat paling kritis adalah melupakan nilai mutlak pada $|\sin x|$ sehingga identitas hanya sahih saat $\sin x \gt 0$ (kuadran I dan II). Perbaikan resmi: tambahkan syarat eksplisit `$\sin x \gt 0$` (atau tulis `$|\csc x - \cot x|$` untuk seluruh `$x \neq k\pi$`). Latihan: audit lengkap empat baris bukti yang menggunakan pembagian oleh $(1 - \cos x)$ tanpa syarat $x \neq 2k\pi$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembuktian identitas mahasiswa/buku ajar; bukan koreksi bahasa umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua keterampilan Bab 13 dan Bab 18 ke dalam tugas penelaahan kritis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima kesimpulan yang kebetulan benar di kuadran I sebagai bukti sahih bagi seluruh garis bilangan riil.</p>
  </details>

  <details>
  <summary><h3>D. Kajian kasus 4: mereduksi identitas berderajat tinggi dengan substitusi</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan substitusi aljabar $s = \sin x, c = \cos x$ dengan kendala $s^2 + c^2 = 1$ untuk membuktikan identitas pangkat enam yang menantang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan substitusi aljabar $s = \sin x, c = \cos x$ dengan kendala $s^2 + c^2 = 1$ untuk membuktikan identitas pangkat enam yang menantang.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa $\sin^6 x + \cos^6 x + 3\sin^2 x \cos^2 x = 1$ dapat dibuktikan bersih dalam empat baris dengan pola kubik $(s^2 + c^2)^3$ [S3][S5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas kubik: $(s^2 + c^2)^3 = s^6 + 3s^4 c^2 + 3s^2 c^4 + c^6 = s^6 + c^6 + 3s^2 c^2(s^2 + c^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kerja: substitusi $s^2 + c^2 = 1$ pada ruas kiri dan di dalam tanda kurung kanan sekaligus, sehingga diperoleh $1 = s^6 + c^6 + 3s^2 c^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh uji numerik: pada $x = \pi/6$, $s^2 = 1/4, c^2 = 3/4$. Maka $s^6 + c^6 + 3s^2 c^2 = \frac{1}{64} + \frac{27}{64} + 3\cdot\frac{3}{16} = \frac{28}{64} + \frac{36}{64} = \frac{64}{64} = 1$! Latihan: gunakan ekspansi serupa $(s^2 + c^2)^2$ untuk membuktikan $\sin^4 x + \cos^4 x + 2\sin^2 x \cos^2 x = 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode substitusi ini berlaku untuk seluruh identitas polinomial simetris dalam $\sin^2 x$ dan $\cos^2 x$.</p>

  <h4>Keterkaitan</h4>
  <p>Mengangkat teknik Bab 11.B&ndash;C ke bentuk ekspansi elegan tanpa perhitungan panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien binomial $3$ pada suku tengah $(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3$.</p>
  </details>

  <details>
  <summary><h3>E. Kajian kasus 5: skrip verifikasi numerik Python lintas kuadran</h3></summary>

  <p><strong>Catatan:</strong> Menyusun kerangka skrip pemeriksaan sederhana menggunakan NumPy untuk menguji sebuah klaim identitas pada ratusan titik acak di dalam domain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kerangka skrip pemeriksaan sederhana menggunakan NumPy untuk menguji sebuah klaim identitas pada ratusan titik acak di dalam domain.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan cara mengecualikan titik dekat asimtot (`|cos x| > 1e-6`, `|sin x| > 1e-6`) dan menghitung selisih maksimum `np.max(np.abs(lhs - rhs))` [S4][S6].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang lulus skrip numerik: `max_err < 1e-11` pada minimal 1000 titik sampel valid di $[-2\pi, 2\pi]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit komputasi: (1) bangkitkan `x = np.linspace(-2*np.pi, 2*np.pi, 2000)`; (2) saring `mask` domain agar penyebut tidak terlalu dekat nol; (3) hitung `lhs` dan `rhs`; (4) cetak `max_err` beserta lokasi `x` terjadinya selisih terbesar jika gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil: untuk $\frac{\sec x - 1}{\tan x} - \frac{\tan x}{\sec x + 1}$, pada titik valid didapat `max_err ~ 1e-14` (konsisten!). Untuk klaim palsu $\sqrt{1 - \cos^2 x} - \sin x$, skrip langsung mencetak `max_err = 2.000` di dekat $x = -\pi/2$! Latihan: tuliskan syarat `mask` filter domain yang tepat untuk menguji $\tan x + \cot x = \sec x \csc x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Skrip berfungsi sebagai alat bantu uji cepat, **bukan** bukti matematis formal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengotomatiskan protokol uji tiga sudut dan derau *floating-point* dari Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memasang filter `mask` sehingga pembagian nol di dekat asimtot menghasilkan `nan` atau `inf` yang merusak laporan `max_err`.</p>
  </details>

  <details>
  <summary><h3>F. Sintesis lintas buku menuju Buku 11 sampai Buku 15</h3></summary>

  <p><strong>Catatan:</strong> Memetakan bagaimana lima pilar identitas fundamental Buku 10 menjadi pondasi mutlak bagi seluruh sisa Rumpun 03.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan bagaimana lima pilar identitas fundamental Buku 10 menjadi pondasi mutlak bagi seluruh sisa Rumpun 03.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan urutan ketergantungan: identitas jumlah/selisih sudut (Buku 11) memakai Pythagoras dan paritas; sudut ganda/turun pangkat (Buku 12) menurunkan rumus dari Buku 11 dan Pythagoras; perkalian-penjumlahan (Buku 13) memadukan Buku 11; sedangkan penyelesaian persamaan trigonometri (Buku 14&ndash;15) mengandalkan penyederhanaan satu fungsi target Buku 10 [S1][S2][S4].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta Rumpun 03: Buku 10 (Fundamental &amp; Verifikasi) $\to$ Buku 11 (Jumlah/Selisih) $\to$ Buku 12 (Sudut Ganda/Setengah) $\to$ Buku 13 (Perkalian-Penjumlahan) $\to$ Buku 14&ndash;15 (Persamaan Trigonometri).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi: pastikan lima pilar inti (tabel Bab 12.A&ndash;B), pemfaktoran Pythagoras, dan pemeriksaan domain sudah otomatis sebelum melangkah ke pembuktian rumus baru di Buku 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh prasyarat lintas buku: pada Buku 12, rumus $\cos(2x) = \cos^2 x - \sin^2 x$ langsung dipecah menjadi $1 - 2\sin^2 x$ atau $2\cos^2 x - 1$ memakai identitas Pythagoras Bab 2.A. Pada Buku 14, persamaan $2\sin^2 x + \cos x - 1 = 0$ langsung diubah ke fungsi tunggal $\cos x$ memakai Bab 14.D. Latihan: pilih dua identitas dari Buku 10 yang menurut Anda paling sering menjadi langkah kunci di bab lanjutan dan tuliskan alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus jumlah/selisih sudut, sudut ganda, maupun solusi persamaan umum di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh isi Buku 10 secara utuh dan mengarahkan estafet ke Buku 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat langsung menghafal rumus Buku 11&ndash;14 tanpa menguasai alasan domain dan teknik manipulasi dasar Buku 10.</p>
  </details>

</details>
