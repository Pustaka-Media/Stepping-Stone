<h1>Statistik Urutan: Min, Maks, dan Sebarannya</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> statistik urutan — sebaran minimum, maksimum, urutan ke-$k$, median contoh, rentang contoh, dan sebaran bersama dua urutan — dari sampel acak kontinu i.i.d. Teori sebaran umum satu dan dua peubah menjadi milik Buku 12–13, transformasi peubah umum dan Jacobian menjadi milik Buku 15, sedangkan kuantil pada data empiris serta inferensi nonparametrik menjadi milik cabang Statistika.</p>

<details>
<summary><h2>Bab 1: Gagasan statistik urutan</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperkenalkan pemetaan sampel acak kontinu i.i.d. menjadi barisan terurut X_(1) sampai X_(n), ketergantungan intrinsiknya, serta cara memeriksa kewajaran CDF.</p>

  <details>
  <summary><h3>A. Data terurut dari contoh acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Data terurut dari contoh acak</em> pada Bab 1: prosedur pengurutan: (1) catat nilai asli $(X_1,\dots,X_n)$; (2) urutkan secara tak turun untuk memperoleh. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: sampel empat waktu uji $X = (4{,}2;\, 1{,}8;\, 3{,}5;\, 2{,}1)$ jam terurut menjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Data terurut dari contoh acak</em>: Diberikan sampel acak saling bebas dan berdistribusi identik (i.i.d.) $X_1, X_2, \dots, X_n$ dengan CDF kontinu</li>
    <li>Prosedur kerja Bab 1 (A): Prosedur pengurutan: (1) catat nilai asli $(X_1,\dots,X_n)$; (2) urutkan secara tak turun untuk memperoleh</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menyamakan $X_{(1)}$ dengan $X_1$; pengamatan pertama belum tentu menjadi nilai terkecil); perhatikan batas (Membahas peubah acak kontinu sehingga peluang kemunculan nilai kembar $P(X_i=X_j)=0$ untuk $i)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan sampel acak saling bebas dan berdistribusi identik (i.i.d.) $X_1, X_2, \dots, X_n$ dengan CDF kontinu $F(x)$ dan PDF $f(x)$. Statistik urutan didefinisikan dengan mengurutkan realisasi dari terkecil ke terbesar: $X_{(1)} \le X_{(2)} \le \dots \le X_{(n)}$, dengan $X_{(1)} = \min_i X_i$ dan $X_{(n)} = \max_i X_i$. Indeks dalam tanda kurung menandai peringkat, bukan urutan pengamatan (Ross, 2019; Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengurutan: (1) catat nilai asli $(X_1,\dots,X_n)$; (2) urutkan secara tak turun untuk memperoleh $(X_{(1)},\dots,X_{(n)})$; (3) pastikan tidak ada elemen yang hilang sehingga $\sum_{i=1}^n X_{(i)} = \sum_{i=1}^n X_i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel empat waktu uji $X = (4{,}2;\, 1{,}8;\, 3{,}5;\, 2{,}1)$ jam terurut menjadi $X_{(1)}=1{,}8$, $X_{(2)}=2{,}1$, $X_{(3)}=3{,}5$, $X_{(4)}=4{,}2$ (jumlah tetap $11{,}6$ jam). Latihan: urutkan lima skor $(72, 65, 88, 79, 65)$ dan tandai nilai seri.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas peubah acak kontinu sehingga peluang kemunculan nilai kembar $P(X_i=X_j)=0$ untuk $i \ne j$. Kasus diskrit dengan ikatan (<em>ties</em>) hanya dibahas sepintas.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan gagasan variabel acak kontinu dan CDF dari Buku 12 serta peubah bersama dari Buku 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan $X_{(1)}$ dengan $X_1$; pengamatan pertama belum tentu menjadi nilai terkecil.</p>

  <p><strong>Catatan:</strong> Meskipun $X_1,\dots,X_n$ saling bebas, statistik urutan $X_{(1)},\dots,X_{(n)}$ saling bergantung karena batasan ketaksamaan $X_{(1)} \le \dots \le X_{(n)}$.</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi peringkat pada data rekayasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Interpretasi peringkat pada data rekayasa</em> pada Bab 1: untuk $n$ komponen i.i.d. berumur $X_i$: sistem seri bertahan lebih dari $t$ bila $X_{(1)} \gt t$; sistem paralel. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=5$ lampu uji dengan umur $(120, 95, 140, 110, 130)$ jam, kegagalan pertama terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Interpretasi peringkat pada data rekayasa</em>: Dalam sistem $n$ komponen paralel atau seri, waktu gagal pertama adalah $X_{(1)}$ (sistem seri), waktu gagal</li>
    <li>Prosedur kerja Bab 1 (B): Untuk $n$ komponen i.i.d. berumur $X_i$: sistem seri bertahan lebih dari $t$ bila $X_{(1)} \gt t$; sistem paralel</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira sistem seri berhenti saat rata-rata umur tercapai, bukan saat komponen pertama $X_{(1)}$ gagal); perhatikan batas (Fokus pada pemetaan fisik ke peringkat urutan, belum menurunkan rumus CDF penuh (dibahas di)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam sistem $n$ komponen paralel atau seri, waktu gagal pertama adalah $X_{(1)}$ (sistem seri), waktu gagal ke-$k$ adalah $X_{(k)}$ (sistem $k$-dari-$n$), dan waktu gagal terakhir adalah $X_{(n)}$ (sistem paralel penuh) (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n$ komponen i.i.d. berumur $X_i$: sistem seri bertahan lebih dari $t$ bila $X_{(1)} \gt t$; sistem paralel bertahan lebih dari $t$ bila $X_{(n)} \gt t$; sistem $k$-dari-$n$ gagal paling lambat $t$ bila $X_{(k)} \le t$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=5$ lampu uji dengan umur $(120, 95, 140, 110, 130)$ jam, kegagalan pertama terjadi pada $X_{(1)}=95$ jam, kegagalan median pada $X_{(3)}=120$ jam, dan seluruh lampu padam pada $X_{(5)}=140$ jam. Latihan: tentukan $X_{(4)}$ jika sistem berhenti saat $2$ lampu tersisa.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemetaan fisik ke peringkat urutan, belum menurunkan rumus CDF penuh (dibahas di Bab 2–4).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi studi kasus umur terpendek (Bab 15) dan waktu tunggu terakhir (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sistem seri berhenti saat rata-rata umur tercapai, bukan saat komponen pertama $X_{(1)}$ gagal.</p>

  <p><strong>Catatan:</strong> Menyatakan pertanyaan dalam bentuk 'kegagalan ke-$k$' jauh lebih aman daripada langsung menghafal rumus pangkat.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan antar statistik urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Ketergantungan antar statistik urutan</em> pada Bab 1: uji cepat ketidakbebasan: periksa $P(X_{(1)} \gt a, X_{(n)} \lt b)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $U_1,\dots,U_5 \sim \mathrm{Uniform}(0,1)$, $P(U_{(1)} \gt 0{,}6) = (0{,}4)^5 =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Ketergantungan antar statistik urutan</em>: Vektor urutan $(X_{(1)},\dots,X_{(n)})$ hidup pada daerah segitiga-tinggi (simpleks berurutan) $\{x_1 \le x_2 \le</li>
    <li>Prosedur kerja Bab 1 (C): Uji cepat ketidakbebasan: periksa $P(X_{(1)} \gt a, X_{(n)} \lt b)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengalikan $F_{X_{(1)}}(x)$ dengan $F_{X_{(n)}}(y)$ seolah keduanya bebas seperti sampel asli); perhatikan batas (Tidak menurunkan matriks kovariansi lengkap; korelasi dua statistik urutan dibahas pada Bab 11)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor urutan $(X_{(1)},\dots,X_{(n)})$ hidup pada daerah segitiga-tinggi (simpleks berurutan) $\{x_1 \le x_2 \le \dots \le x_n\}$. Karena daerah dukung bukan produk kartesius, pasangan $X_{(i)}$ dan $X_{(j)}$ ($i \ne j$) tidak pernah saling bebas untuk sebaran kontinu tak degenerat (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat ketidakbebasan: periksa $P(X_{(1)} \gt a, X_{(n)} \lt b)$. Bila $a \ge b$, peluang bersama pasti $0$, padahal $P(X_{(1)} \gt a)P(X_{(n)} \lt b)$ dapat bernilai positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U_1,\dots,U_5 \sim \mathrm{Uniform}(0,1)$, $P(U_{(1)} \gt 0{,}6) = (0{,}4)^5 = 0{,}01024$ dan $P(U_{(5)} \lt 0{,}4) = (0{,}4)^5 = 0{,}01024$. Hasil kalinya $0{,}000105 \gt 0$, sedangkan $P(U_{(1)} \gt 0{,}6, U_{(5)} \lt 0{,}4) = 0$. Latihan: ulangi uji dengan batas $a=b=0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan matriks kovariansi lengkap; korelasi dua statistik urutan dibahas pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan uji kebebasan hasil kali densitas dari Buku 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $F_{X_{(1)}}(x)$ dengan $F_{X_{(n)}}(y)$ seolah keduanya bebas seperti sampel asli.</p>

  <p><strong>Catatan:</strong> Korelasi antara dua statistik urutan kontinu bernilai positif karena posisi satu peringkat menggeser batas peringkat lain.</p>

  </details>

  <details>
  <summary><h3>D. Notasi CDF dan peluang titik nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Notasi CDF dan peluang titik nol</em> pada Bab 1: pastikan selalu memenuhi tiga aksioma CDF: $\lim_{x\to-\infty} F_{X_{(k)}}(x)=0$, $\lim_{x\to\infty}. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: jika $X_i \sim \mathrm{Uniform}(0,1)$ dan $n=4$, periksa $F_{X_{(4)}}(x) = x^4$ untuk $0 \le x.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Notasi CDF dan peluang titik nol</em>: CDF statistik urutan ke-$k$ ditulis $F_{X_{(k)}}(x) = P(X_{(k)} \le x)$ dengan fungsi tahanan (survival)</li>
    <li>Prosedur kerja Bab 1 (D): Pastikan selalu memenuhi tiga aksioma CDF: $\lim_{x\to-\infty} F_{X_{(k)}}(x)=0$, $\lim_{x\to\infty}</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menulis $f_{X_{(k)}}(x)$ sebagai peluang titik, bukan densitas); perhatikan batas (Berlaku pada sampel kontinu; untuk peubah diskrit perbedaan $P(\lt x)$ dan $P(\le x)$ harus)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CDF statistik urutan ke-$k$ ditulis $F_{X_{(k)}}(x) = P(X_{(k)} \le x)$ dengan fungsi tahanan (<em>survival</em>) $S_{X_{(k)}}(x) = P(X_{(k)} \gt x) = 1 - F_{X_{(k)}}(x)$. Untuk peubah kontinu, $P(X_{(k)} = x) = 0$ sehingga tanda $\lt$ dan $\le$ menghasilkan peluang sama (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan selalu memenuhi tiga aksioma CDF: $\lim_{x\to-\infty} F_{X_{(k)}}(x)=0$, $\lim_{x\to\infty} F_{X_{(k)}}(x)=1$, dan $F_{X_{(k)}}$ tak turun terhadap $x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $X_i \sim \mathrm{Uniform}(0,1)$ dan $n=4$, periksa $F_{X_{(4)}}(x) = x^4$ untuk $0 \le x \le 1$: bernilai $0$ di $x=0$, $1$ di $x=1$, dan turunannya $4x^3 \ge 0$. Latihan: periksa syarat serupa untuk $F_{X_{(1)}}(x) = 1 - (1-x)^4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sampel kontinu; untuk peubah diskrit perbedaan $P(\lt x)$ dan $P(\le x)$ harus dicatat terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan notasi CDF satu peubah (Buku 12) ke keluarga statistik urutan (Bab 2–5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $f_{X_{(k)}}(x)$ sebagai peluang titik, bukan densitas.</p>

  <p><strong>Catatan:</strong> Biasakan menulis tanda kurung pada indeks bawah $X_{(k)}$ di setiap persamaan agar tidak tertukar dengan $X_k$.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun tabel perbandingan sampel asli dan terurut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menyusun tabel perbandingan sampel asli dan terurut</em> pada Bab 1: isi empat kolom untuk setiap konteks soal: (1) peubah target; (2) peringkat $k$ dari $n$; (3) makna kejadian dalam. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5$ pengamatan dengan $F(x)=0{,}4$, kejadian $\{X_{(3)} \le x\}$ berarti minimal $3$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menyusun tabel perbandingan sampel asli dan terurut</em>: Tabel pemetaan membantu membedakan sifat sampel asli $(X_1,\dots,X_n)$ yang i.i.d. dengan sifat sampel terurut</li>
    <li>Prosedur kerja Bab 1 (E): Isi empat kolom untuk setiap konteks soal: (1) peubah target; (2) peringkat $k$ dari $n$; (3) makna kejadian dalam</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menulis 'tepat $k$ pengamatan $\le x$' alih-alih 'paling sedikit $k$ pengamatan $\le x$'); perhatikan batas (Pendekatan jumlah kejadian Binomial hanya sah bila $X_1,\dots,X_n$ i.i.d. (bebas dan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pemetaan membantu membedakan sifat sampel asli $(X_1,\dots,X_n)$ yang i.i.d. dengan sifat sampel terurut $(X_{(1)},\dots,X_{(n)})$ yang memiliki sebaran berbeda menurut peringkat $k$ dan tidak saling bebas (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi empat kolom untuk setiap konteks soal: (1) peubah target; (2) peringkat $k$ dari $n$; (3) makna kejadian dalam bentuk 'paling sedikit $k$ pengamatan $\le x$'; (4) bentuk peluang Binomial padanannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5$ pengamatan dengan $F(x)=0{,}4$, kejadian $\{X_{(3)} \le x\}$ berarti minimal $3$ dari $5$ nilai berada di bawah $x$, dengan peluang $\sum_{j=3}^5 \binom{5}{j}(0{,}4)^j(0{,}6)^{5-j} = 0{,}3174$. Latihan: hitung untuk $\{X_{(3)} \le x\}$ saat $F(x)=0{,}6$ (hasil $0{,}6826$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan jumlah kejadian Binomial hanya sah bila $X_1,\dots,X_n$ i.i.d. (bebas dan bersebaran sama).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke rumus umum urutan ke-$k$ pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'tepat $k$ pengamatan $\le x$' alih-alih 'paling sedikit $k$ pengamatan $\le x$'.</p>

  <p><strong>Catatan:</strong> Kejadian $\{X_{(k)} \le x\}$ selalu bersifat kumulatif ke atas pada jumlah sukses Binomial $B \sim \mathrm{Bin}(n, F(x))$.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan kewajaran batas CDF statistik urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Pemeriksaan kewajaran batas CDF statistik urutan</em> pada Bab 1: checklist cepat sebelum lanjut: evaluasi semua $F_{X_{(k)}}(x_0)$ pada satu titik uji $x_0$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ dengan $n=5$ di $x_0 = 0{,}5$: $F_{U_{(1)}}(0{,}5) = 1 - 0{,}5^5 = 0{,}9688$,.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Pemeriksaan kewajaran batas CDF statistik urutan</em>: Karena $X_{(1)} \le X_{(2)} \le \dots \le X_{(n)}$ berlaku untuk setiap titik ruang sampel, kejadian $\{X_{(n)}</li>
    <li>Prosedur kerja Bab 1 (F): Checklist cepat sebelum lanjut: evaluasi semua $F_{X_{(k)}}(x_0)$ pada satu titik uji $x_0$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira $F_{X_{(1)}}(x) \le F_{X_{(n)}}(x)$ karena $X_{(1)} \le X_{(n)}$; justru sebaliknya untuk CDF!); perhatikan batas (Uji titik uji hanya mendeteksi pelanggaran nyata; bukti analitik tetap memerlukan turunan tak)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $X_{(1)} \le X_{(2)} \le \dots \le X_{(n)}$ berlaku untuk setiap titik ruang sampel, kejadian $\{X_{(n)} \le x\} \subseteq \dots \subseteq \{X_{(2)} \le x\} \subseteq \{X_{(1)} \le x\}$. Oleh sebab itu berlaku urutan CDF terbalik: $F_{X_{(1)}}(x) \ge F_{X_{(2)}}(x) \ge \dots \ge F_{X_{(n)}}(x)$ untuk semua $x$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist cepat sebelum lanjut: evaluasi semua $F_{X_{(k)}}(x_0)$ pada satu titik uji $x_0$. Nilainya harus menurun secara monoton dari $k=1$ ke $k=n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ dengan $n=5$ di $x_0 = 0{,}5$: $F_{U_{(1)}}(0{,}5) = 1 - 0{,}5^5 = 0{,}9688$, $F_{U_{(3)}}(0{,}5) = 0{,}5000$, dan $F_{U_{(5)}}(0{,}5) = 0{,}5^5 = 0{,}0313$. Urutan $0{,}9688 \gt 0{,}5000 \gt 0{,}0313$ konsisten. Latihan: uji pada $x_0=0{,}2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji titik uji hanya mendeteksi pelanggaran nyata; bukti analitik tetap memerlukan turunan tak negatif dan limit batas.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan ulang sebagai alat audit hasil di seluruh Bab 2–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $F_{X_{(1)}}(x) \le F_{X_{(n)}}(x)$ karena $X_{(1)} \le X_{(n)}$; justru sebaliknya untuk CDF!</p>

  <p><strong>Catatan:</strong> Ingat intuisi sederhana: jauh lebih mudah nilai terkecil berada di bawah $0{,}5$ daripada seluruh $n$ nilai berada di bawah $0{,}5$.</p>

  </details>

<p><strong>Catatan:</strong> Setiap bab berikutnya bertumpu pada pemisahan tegas antara indeks pengamatan asli dan indeks peringkat dalam tanda kurung.</p>

</details>

<details>
<summary><h2>Bab 2: Sebaran nilai minimum</h2></summary>

<p><em>Konteks bab:</em> Bab ini menurunkan CDF dan densitas nilai terkecil X_(1) lewat komplemen fungsi tahanan, termasuk kasus sistem seri eksponensial.</p>

  <details>
  <summary><h3>A. Pendekatan lewat komplemen fungsi tahanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Pendekatan lewat komplemen fungsi tahanan</em> pada Bab 2: langkah: (1) tulis komplemen $P(X_{(1)} \gt x)$; (2) faktorkan karena i.i.d.; (3) substitusi $1-F(x)$; (4). Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: jika $n=4$ dan $F(x)=0{,}3$, maka $P(X_{(1)} \gt x) = (0{,}7)^4 = 0{,}2401$ dan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Pendekatan lewat komplemen fungsi tahanan</em>: Kejadian $\{X_{(1)} \gt x\}$ setara dengan seluruh pengamatan melebihi $x$: $\{X_1 \gt x, \dots, X_n \gt x\}$</li>
    <li>Prosedur kerja Bab 2 (A): Langkah: (1) tulis komplemen $P(X_{(1)} \gt x)$; (2) faktorkan karena i.i.d.; (3) substitusi $1-F(x)$; (4)</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menulis $F_{X_{(1)}}(x) = [F(x)]^n$ (itu adalah rumus maksimum, bukan minimum!)); perhatikan batas (Tidak berlaku bila komponen saling bergantung (misal beban bersama); kasus tak bebas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kejadian $\{X_{(1)} \gt x\}$ setara dengan seluruh pengamatan melebihi $x$: $\{X_1 \gt x, \dots, X_n \gt x\}$. Dengan kebebasan i.i.d., $P(X_{(1)} \gt x) = [1 - F(x)]^n$, sehingga CDF minimum adalah $F_{X_{(1)}}(x) = 1 - [1 - F(x)]^n$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis komplemen $P(X_{(1)} \gt x)$; (2) faktorkan karena i.i.d.; (3) substitusi $1-F(x)$; (4) kurangkan dari $1$ untuk memperoleh $F_{X_{(1)}}(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $n=4$ dan $F(x)=0{,}3$, maka $P(X_{(1)} \gt x) = (0{,}7)^4 = 0{,}2401$ dan $F_{X_{(1)}}(x) = 1 - 0{,}2401 = 0{,}7599$. Latihan: hitung $F_{X_{(1)}}(x)$ jika $n=5$ dan $F(x)=0{,}2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila komponen saling bergantung (misal beban bersama); kasus tak bebas membutuhkan kopula atau densitas bersama.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar analisis reliabilitas seri pada Bab 15 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $F_{X_{(1)}}(x) = [F(x)]^n$ (itu adalah rumus maksimum, bukan minimum!).</p>

  <p><strong>Catatan:</strong> Rumus minimum selalu memakai komplemen ganda $1 - [1 - F(x)]^n$.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan densitas minimum melalui turunan CDF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Penurunan densitas minimum melalui turunan CDF</em> pada Bab 2: gunakan aturan rantai: $\frac{d}{dx}\bigl(1 - [1 - F(x)]^n\bigr) = -n[1 - F(x)]^{n-1}(-f(x)) = n[1 -. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ dengan $n=5$: $f_{U_{(1)}}(x) = 5(1-x)^4$ untuk $0 \lt x \lt 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Penurunan densitas minimum melalui turunan CDF</em>: Untuk $F(x)$ terdiferensialkan dengan PDF $f(x) = F'(x)$, menurunkan $F_{X_{(1)}}(x)$ memberi $f_{X_{(1)}}(x) = n</li>
    <li>Prosedur kerja Bab 2 (B): Gunakan aturan rantai: $\frac{d}{dx}\bigl(1 - [1 - F(x)]^n\bigr) = -n[1 - F(x)]^{n-1}(-f(x)) = n[1 -</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa mengalikan faktor $n$ atau melupakan tanda minus ganda sehingga densitas tertulis negatif); perhatikan batas (Pada titik diskontinuitas $F(x)$ (misal ujung selang), turunan hanya berlaku di bagian dalam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $F(x)$ terdiferensialkan dengan PDF $f(x) = F'(x)$, menurunkan $F_{X_{(1)}}(x)$ memberi $f_{X_{(1)}}(x) = n [1 - F(x)]^{n-1} f(x)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan rantai: $\frac{d}{dx}\bigl(1 - [1 - F(x)]^n\bigr) = -n[1 - F(x)]^{n-1}(-f(x)) = n[1 - F(x)]^{n-1}f(x)$. Verifikasi integral $\int f_{X_{(1)}}(x)\,dx = 1$ dengan substitusi $u = 1-F(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ dengan $n=5$: $f_{U_{(1)}}(x) = 5(1-x)^4$ untuk $0 \lt x \lt 1$. Luas total: $\int_0^1 5(1-x)^4\,dx = [-(1-x)^5]_0^1 = 1$. Latihan: hitung $P(U_{(1)} \le 0{,}2) = 1 - (0{,}8)^5 = 0{,}6723$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada titik diskontinuitas $F(x)$ (misal ujung selang), turunan hanya berlaku di bagian dalam daerah dukung.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan turunan CDF–PDF (Buku 12) ke rumus umum densitas urutan (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor $n$ atau melupakan tanda minus ganda sehingga densitas tertulis negatif.</p>

  <p><strong>Catatan:</strong> Faktor $n$ mencerminkan ada $n$ pilihan pengamatan mana yang menjadi nilai terkecil.</p>

  </details>

  <details>
  <summary><h3>C. Kasus khusus minimum eksponensial dan sistem seri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Kasus khusus minimum eksponensial dan sistem seri</em> pada Bab 2: laju kegagalan sistem seri adalah jumlah laju individu: $\lambda_{\min} = n\lambda$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: lima sensor i.i.d. berumur $\mathrm{Exp}(\lambda = 0{,}02\text{/jam})$ (rata-rata $50$ jam).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Kasus khusus minimum eksponensial dan sistem seri</em>: Jika $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$, maka $[1-F(x)]^n = (e^{-\lambda x})^n =</li>
    <li>Prosedur kerja Bab 2 (C): Laju kegagalan sistem seri adalah jumlah laju individu: $\lambda_{\min} = n\lambda$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Membagi rata-rata $50$ jam hanya dengan $\sqrt{5}$ alih-alih $5$ untuk sistem seri eksponensial); perhatikan batas (Untuk laju berbeda $\lambda_i$, rumusnya tetap eksponensial dengan laju $\sum_{i=1}^n)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$, maka $[1-F(x)]^n = (e^{-\lambda x})^n = e^{-n\lambda x}$. Artinya $X_{(1)} \sim \mathrm{Exp}(n\lambda)$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laju kegagalan sistem seri adalah jumlah laju individu: $\lambda_{\min} = n\lambda$. Maka $E[X_{(1)}] = \frac{1}{n\lambda}$ dan $\mathrm{Var}(X_{(1)}) = \frac{1}{(n\lambda)^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima sensor i.i.d. berumur $\mathrm{Exp}(\lambda = 0{,}02\text{/jam})$ (rata-rata $50$ jam) dalam susunan seri memiliki $X_{(1)} \sim \mathrm{Exp}(0{,}10\text{/jam})$, sehingga $E[X_{(1)}] = 10$ jam, $P(X_{(1)} \le 5) = 1 - e^{-0{,}5} = 0{,}3935$, dan $P(X_{(1)} \gt 10) = e^{-1} = 0{,}3679$. Latihan: hitung untuk $n=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk laju berbeda $\lambda_i$, rumusnya tetap eksponensial dengan laju $\sum_{i=1}^n \lambda_i$, tetapi di luar asumsi i.i.d. buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi Bab 8 (statistik urutan eksponensial) dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi rata-rata $50$ jam hanya dengan $\sqrt{5}$ alih-alih $5$ untuk sistem seri eksponensial.</p>

  <p><strong>Catatan:</strong> Penambahan komponen seri secara langsung mengalikan laju kegagalan total dan memangkas MTBF sebesar faktor $1/n$.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan peluang selang bagi nilai minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menentukan peluang selang bagi nilai minimum</em> pada Bab 2: hitung $S(a) = 1-F(a)$ dan $S(b) = 1-F(b)$ terlebih dahulu, pangkatkan masing-masing dengan $n$, lalu kurangkan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada contoh $5$ sensor $\mathrm{Exp}(0{,}02\text{/jam})$, $P(5 \lt X_{(1)} \le 10) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menentukan peluang selang bagi nilai minimum</em>: Peluang nilai minimum berada dalam selang $(a,b]$ adalah $P(a \lt X_{(1)} \le b) = F_{X_{(1)}}(b) - F_{X_{(1)}}(a)</li>
    <li>Prosedur kerja Bab 2 (D): Hitung $S(a) = 1-F(a)$ dan $S(b) = 1-F(b)$ terlebih dahulu, pangkatkan masing-masing dengan $n$, lalu kurangkan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menulis $[F(b)-F(a)]^n$ yang sebenarnya adalah peluang seluruh $n$ pengamatan masuk selang $(a,b]$,); perhatikan batas (Pastikan $a \lt b$ dan keduanya berada di dalam daerah dukung; bila $a$ di bawah batas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang nilai minimum berada dalam selang $(a,b]$ adalah $P(a \lt X_{(1)} \le b) = F_{X_{(1)}}(b) - F_{X_{(1)}}(a) = [1 - F(a)]^n - [1 - F(b)]^n$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $S(a) = 1-F(a)$ dan $S(b) = 1-F(b)$ terlebih dahulu, pangkatkan masing-masing dengan $n$, lalu kurangkan $[S(a)]^n - [S(b)]^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh $5$ sensor $\mathrm{Exp}(0{,}02\text{/jam})$, $P(5 \lt X_{(1)} \le 10) = e^{-0{,}5} - e^{-1} = 0{,}6065 - 0{,}3679 = 0{,}2386$. Latihan: hitung $P(2 \lt X_{(1)} \le 8)$ pada sistem sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan $a \lt b$ dan keduanya berada di dalam daerah dukung; bila $a$ di bawah batas minimum, $S(a)=1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik evaluasi CDF di Bab 1.D untuk aplikasi kualitas dan garansi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $[F(b)-F(a)]^n$ yang sebenarnya adalah peluang seluruh $n$ pengamatan masuk selang $(a,b]$, bukan hanya nilai minimum.</p>

  <p><strong>Catatan:</strong> Bentuk $[S(a)]^n - [S(b)]^n$ menghindarkan galat pembulatan akibat pengurangan dua kali dari angka $1$.</p>

  </details>

  <details>
  <summary><h3>E. Audit numerik batas dan integral minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Audit numerik batas dan integral minimum</em> pada Bab 2: gunakan satu titik uji $x^*$ dengan $F(x^*)=0{,}5$: untuk setiap $n \ge 2$, harus terpenuhi $F_{X_{(1)}}(x^*) = 1. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3$, $F_{X_{(1)}}(x^*) = 0{,}8750$; untuk $n=5$, $0{,}9688$; untuk $n=10$, $0{,}9990$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Audit numerik batas dan integral minimum</em>: Verifikasi wajib sebaran minimum mencakup: (1) $F_{X_{(1)}}(x) \ge F(x)$ untuk semua $x$; (2) $f_{X_{(1)}}(x) \ge</li>
    <li>Prosedur kerja Bab 2 (E): Gunakan satu titik uji $x^*$ dengan $F(x^*)=0{,}5$: untuk setiap $n \ge 2$, harus terpenuhi $F_{X_{(1)}}(x^*) = 1</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengabaikan uji titik saat rumus salah ketik sehingga kekeliruan pangkat lolos ke perhitungan harapan); perhatikan batas (Tidak membahas teori nilai ekstrem asimtotik (Gumbel/Weibull/Fréchet) yang menjadi ranah lanjut)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi wajib sebaran minimum mencakup: (1) $F_{X_{(1)}}(x) \ge F(x)$ untuk semua $x$; (2) $f_{X_{(1)}}(x) \ge 0$ di seluruh domain; (3) $\int f_{X_{(1)}}(x)\,dx = 1$; (4) saat $n \to \infty$, massa peluang bergerak ke ujung kiri daerah dukung (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu titik uji $x^*$ dengan $F(x^*)=0{,}5$: untuk setiap $n \ge 2$, harus terpenuhi $F_{X_{(1)}}(x^*) = 1 - 0{,}5^n \gt 0{,}5$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3$, $F_{X_{(1)}}(x^*) = 0{,}8750$; untuk $n=5$, $0{,}9688$; untuk $n=10$, $0{,}9990$. Seluruhnya lebih besar dari $0{,}5$ dan naik mendekati $1$. Latihan: verifikasi $F_{X_{(1)}}(0{,}25)$ pada $U(0,1)$ untuk $n=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori nilai ekstrem asimtotik (Gumbel/Weibull/Fréchet) yang menjadi ranah lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan protokol pemeriksaan batas CDF di Bab 1.F.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji titik saat rumus salah ketik sehingga kekeliruan pangkat lolos ke perhitungan harapan.</p>

  <p><strong>Catatan:</strong> Semakin besar $n$, semakin kecil peluang nilai minimum berada di atas median populasi.</p>

  </details>

<p><strong>Catatan:</strong> Kejadian minimum lebih besar dari x selalu setara dengan seluruh pengamatan melebihi x.</p>

</details>

<details>
<summary><h2>Bab 3: Sebaran nilai maksimum</h2></summary>

<p><em>Konteks bab:</em> Bab ini menurunkan CDF dan densitas nilai terbesar X_(n) secara langsung serta membandingkan reliabilitas sistem seri dan paralel.</p>

  <details>
  <summary><h3>A. Pendekatan langsung lewat CDF maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Pendekatan langsung lewat CDF maksimum</em> pada Bab 3: prosedur: (1) pastikan sampel i.i.d.; (2) substitusi CDF tunggal $F(x)$; (3) pangkatkan $n$ langsung tanpa. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: tiga komponen paralel i.i.d. dengan $F(10)=0{,}6321$ ($\mathrm{Exp}(0{,}1\text{/jam})$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Pendekatan langsung lewat CDF maksimum</em>: Kejadian $\{X_{(n)} \le x\}$ berarti seluruh pengamatan berada paling banyak di $x$, yaitu $\{X_1 \le x, \dots,</li>
    <li>Prosedur kerja Bab 3 (A): Prosedur: (1) pastikan sampel i.i.d.; (2) substitusi CDF tunggal $F(x)$; (3) pangkatkan $n$ langsung tanpa</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan $1 - [1-F(x)]^n$ untuk maksimum karena tertukar dengan minimum); perhatikan batas (Rumus $[F(x)]^n$ gagal jika komponen saling bergantung atau memiliki distribusi berbeda (harus)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kejadian $\{X_{(n)} \le x\}$ berarti seluruh pengamatan berada paling banyak di $x$, yaitu $\{X_1 \le x, \dots, X_n \le x\}$. Karena i.i.d., $F_{X_{(n)}}(x) = \prod_{i=1}^n P(X_i \le x) = [F(x)]^n$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan sampel i.i.d.; (2) substitusi CDF tunggal $F(x)$; (3) pangkatkan $n$ langsung tanpa komplemen. Untuk sistem paralel, reliabilitas pada waktu $t$ adalah $1 - [F(t)]^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga komponen paralel i.i.d. dengan $F(10)=0{,}6321$ ($\mathrm{Exp}(0{,}1\text{/jam})$) memiliki $P(X_{(3)} \le 10) = (0{,}6321)^3 = 0{,}2526$, sehingga peluang sistem masih hidup di $t=10$ jam adalah $0{,}7474$. Latihan: hitung untuk $t=20$ jam ($F(20)=0{,}8647$).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus $[F(x)]^n$ gagal jika komponen saling bergantung atau memiliki distribusi berbeda (harus menjadi $\prod F_i(x)$).</p>

  <h4>Keterkaitan</h4>
  <p>Pasangan langsung bagi rumus minimum di Bab 2.A dan analisis sistem paralel Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $1 - [1-F(x)]^n$ untuk maksimum karena tertukar dengan minimum.</p>

  <p><strong>Catatan:</strong> Pahami maknanya: maksimum $\le x$ berarti <em>semua</em> pengamatan $\le x$, jadi cukup kalikan $F(x)$ sebanyak $n$ kali.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan densitas maksimum $f_{X_{(n)}}(x)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Penurunan densitas maksimum $f_{X_{(n)}}(x)$</em> pada Bab 3: gunakan aturan rantai $\frac{d}{dx}[F(x)]^n = n[F(x)]^{n-1}f(x)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $U_1,\dots,U_5 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$, $f_{U_{(5)}}(x) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Penurunan densitas maksimum $f_{X_{(n)}}(x)$</em>: Menurunkan $F_{X_{(n)}}(x) = [F(x)]^n$ terhadap $x$ menghasilkan densitas maksimum $f_{X_{(n)}}(x) = n</li>
    <li>Prosedur kerja Bab 3 (B): Gunakan aturan rantai $\frac{d}{dx}[F(x)]^n = n[F(x)]^{n-1}f(x)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa faktor pengali $n$ sehingga luas di bawah kurva densitas hanya bernilai $1/n$); perhatikan batas (Berlaku pada interior daerah dukung tempat $F$ terdiferensialkan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan $F_{X_{(n)}}(x) = [F(x)]^n$ terhadap $x$ menghasilkan densitas maksimum $f_{X_{(n)}}(x) = n [F(x)]^{n-1} f(x)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan rantai $\frac{d}{dx}[F(x)]^n = n[F(x)]^{n-1}f(x)$. Cek normalisasi dengan substitusi $u=F(x)$: $\int_0^1 n u^{n-1}\,du = [u^n]_0^1 = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U_1,\dots,U_5 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$, $f_{U_{(5)}}(x) = 5x^4$ pada $(0,1)$. Nilai harapan: $E[U_{(5)}] = \int_0^1 5x^5\,dx = 5/6 \approx 0{,}8333$. Latihan: hitung $\mathrm{Var}(U_{(5)}) = 5/252 \approx 0{,}0198$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada interior daerah dukung tempat $F$ terdiferensialkan.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan kasus khusus $k=n$ dari rumus densitas urutan ke-$k$ pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor pengali $n$ sehingga luas di bawah kurva densitas hanya bernilai $1/n$.</p>

  <p><strong>Catatan:</strong> Perhatikan kemiripan simetris dengan Bab 2.B: $1-F(x)$ pada minimum berganti menjadi $F(x)$ pada maksimum.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan sistem seri dan paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Perbandingan sistem seri dan paralel</em> pada Bab 3: pada waktu $t$ dengan peluang gagal tunggal $p=F(t)$: gagal seri $= 1-(1-p)^n$, gagal paralel $= p^n$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3$ dan $p=0{,}2$: sistem seri gagal dengan peluang $1 - 0{,}8^3 = 0{,}4880$ (tahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Perbandingan sistem seri dan paralel</em>: Menambahkan unit identik pada sistem seri menurunkan reliabilitas (memperbesar $F_{X_{(1)}}(t)$), sedangkan</li>
    <li>Prosedur kerja Bab 3 (C): Pada waktu $t$ dengan peluang gagal tunggal $p=F(t)$: gagal seri $= 1-(1-p)^n$, gagal paralel $= p^n$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menganggap menggandakan komponen paralel membuat laju gagal menjadi setengahnya untuk $n=2$ eksponensial); perhatikan batas (Mengasumsikan biaya dan ruang tak dibatasi; optimasi biaya redundansi dibahas pada rekayasa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan unit identik pada sistem seri menurunkan reliabilitas (memperbesar $F_{X_{(1)}}(t)$), sedangkan menambahkannya pada sistem paralel menaikkan reliabilitas (memperkecil $F_{X_{(n)}}(t)$) (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada waktu $t$ dengan peluang gagal tunggal $p=F(t)$: gagal seri $= 1-(1-p)^n$, gagal paralel $= p^n$. Bandingkan rasio keandalan $S_{\text{paralel}}(t) / S_{\text{seri}}(t) = (1-p^n)/(1-p)^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3$ dan $p=0{,}2$: sistem seri gagal dengan peluang $1 - 0{,}8^3 = 0{,}4880$ (tahan $0{,}5120$), sedangkan sistem paralel gagal dengan peluang $0{,}2^3 = 0{,}0080$ (tahan $0{,}9920$). Latihan: bandingkan pada $n=4$ dan $p=0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan biaya dan ruang tak dibatasi; optimasi biaya redundansi dibahas pada rekayasa keandalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 dan Bab 3 ke pengambilan keputusan teknis di Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap menggandakan komponen paralel membuat laju gagal menjadi setengahnya untuk $n=2$ eksponensial identik, $E[X_{(2)}]=1{,}5/\lambda$, bukan $2/\lambda$.</p>

  <p><strong>Catatan:</strong> Untuk $n=2$ eksponensial identik, redundansi paralel memperpanjang umur rata-rata sebesar $50\%$, bukan $100\%$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung peluang ekor kanan dan waktu tunggu terakhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menghitung peluang ekor kanan dan waktu tunggu terakhir</em> pada Bab 3: tentukan kuantil ke-$q$ (misal persentil ke-95) dari $X_{(n)}$ dengan memecahkan $[F(t_q)]^n = q \implies F(t_q) =. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3$ loket dengan layanan $\mathrm{Exp}(0{,}1\text{/menit})$, $P(X_{(3)} \gt 20) = 1 -.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menghitung peluang ekor kanan dan waktu tunggu terakhir</em>: Dalam antrean atau pemrosesan paralel $n$ tugas bebas, seluruh tugas baru tuntas bila tugas terlama selesai, yaitu</li>
    <li>Prosedur kerja Bab 3 (D): Tentukan kuantil ke-$q$ (misal persentil ke-95) dari $X_{(n)}$ dengan memecahkan $[F(t_q)]^n = q \implies F(t_q) =</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengalikan $q$ dengan $n$ atau membagi $t$ alih-alih menarik akar pangkat $n$ terhadap $q$); perhatikan batas (Model ini mengasumsikan seluruh $n$ tugas mulai serentak dan tidak saling berebut sumber daya)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam antrean atau pemrosesan paralel $n$ tugas bebas, seluruh tugas baru tuntas bila tugas terlama selesai, yaitu pada waktu $X_{(n)}$. Peluang masih ada tugas berjalan sesudah waktu $t$ adalah $P(X_{(n)} \gt t) = 1 - [F(t)]^n$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kuantil ke-$q$ (misal persentil ke-95) dari $X_{(n)}$ dengan memecahkan $[F(t_q)]^n = q \implies F(t_q) = q^{1/n} \implies t_q = F^{-1}(q^{1/n})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3$ loket dengan layanan $\mathrm{Exp}(0{,}1\text{/menit})$, $P(X_{(3)} \gt 20) = 1 - (1 - e^{-2})^3 = 1 - (0{,}8647)^3 = 0{,}3535$. Persentil ke-95 memenuhi $1-e^{-0{,}1 t} = 0{,}95^{1/3} = 0{,}9830 \implies t_{0{,}95} \approx 40{,}77$ menit. Latihan: hitung $t_{0{,}90}$ untuk $n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model ini mengasumsikan seluruh $n$ tugas mulai serentak dan tidak saling berebut sumber daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode analisis untuk kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $q$ dengan $n$ atau membagi $t$ alih-alih menarik akar pangkat $n$ terhadap $q$.</p>

  <p><strong>Catatan:</strong> Semakin banyak tugas paralel, semakin ketat batas waktu individu $q^{1/n}$ yang diperlukan agar seluruh batch selesai tepat waktu.</p>

  </details>

  <details>
  <summary><h3>E. Merakit daftar periksa normalisasi maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Merakit daftar periksa normalisasi maksimum</em> pada Bab 3: uji wajib: (1) periksa $F_{X_{(n)}}(x) \le F(x)$; (2) periksa $F_{X_{(n)}}(\text{batas atas}) = 1$; (3). Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ dengan $n=5$: di $x=0{,}5$, $F_{U_{(5)}}(0{,}5) = 0{,}5^5 = 0{,}0313 \le 0{,}5$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Merakit daftar periksa normalisasi maksimum</em>: Sebaran maksimum selalu memenuhi $F_{X_{(n)}}(x) \le F(x)$ di setiap titik $x$ karena $0 \le F(x) \le 1$ dan</li>
    <li>Prosedur kerja Bab 3 (E): Uji wajib: (1) periksa $F_{X_{(n)}}(x) \le F(x)$; (2) periksa $F_{X_{(n)}}(\text{batas atas}) = 1$; (3)</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira pangkat $n$ membuat nilai CDF menjadi lebih besar dari $F(x)$); perhatikan batas (Tidak berlaku bagi peubah bernilai kompleks atau sampel tak terurut)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran maksimum selalu memenuhi $F_{X_{(n)}}(x) \le F(x)$ di setiap titik $x$ karena $0 \le F(x) \le 1$ dan pangkat $n \ge 1$ memperkecil bilangan di selang $(0,1)$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji wajib: (1) periksa $F_{X_{(n)}}(x) \le F(x)$; (2) periksa $F_{X_{(n)}}(\text{batas atas}) = 1$; (3) integralkan $f_{X_{(n)}}$ untuk memastikan luas $=1$; (4) periksa $E[X_{(n)}] \ge E[X]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ dengan $n=5$: di $x=0{,}5$, $F_{U_{(5)}}(0{,}5) = 0{,}5^5 = 0{,}0313 \le 0{,}5$. Rata-ratanya $5/6 = 0{,}8333 \ge 0{,}5$. Latihan: ulangi pemeriksaan untuk $n=4$ pada $x=0{,}75$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi peubah bernilai kompleks atau sampel tak terurut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit visual-numerik yang telah dibangun pada Bab 1.F dan Bab 2.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pangkat $n$ membuat nilai CDF menjadi lebih besar dari $F(x)$.</p>

  <p><strong>Catatan:</strong> Menaikkan pangkat pada pecahan $0 \lt F(x) \lt 1$ selalu menggeser nilainya mendekati $0$, sehingga kurva CDF bergeser ke kanan.</p>

  </details>

<p><strong>Catatan:</strong> Kejadian maksimum kurang dari atau sama dengan x selalu setara dengan seluruh pengamatan berada paling banyak di x.</p>

</details>

<details>
<summary><h2>Bab 4: Sebaran urutan ke-k</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyatukan kasus minimum dan maksimum melalui pendekatan ekor Binomial dan bentuk fungsi Beta tak lengkap teratur.</p>

  <details>
  <summary><h3>A. Reduksi ke peluang ekor Binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Reduksi ke peluang ekor Binomial</em> pada Bab 4: langkah: (1) definisikan sukses sebagai $X_i \le x$ dengan $p = F(x)$; (2) identifikasi $n$ dan peringkat $k$; (3). Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5$, $k=3$ (median), dan $F(x)=0{,}4$: $F_{X_{(3)}}(x) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Reduksi ke peluang ekor Binomial</em>: Kejadian $\{X_{(k)} \le x\}$ terjadi tepat ketika paling sedikit $k$ dari $n$ pengamatan bernilai $\le x$</li>
    <li>Prosedur kerja Bab 4 (A): Langkah: (1) definisikan sukses sebagai $X_i \le x$ dengan $p = F(x)$; (2) identifikasi $n$ dan peringkat $k$; (3)</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menghitung hanya suku $j=k$ alih-alih menjumlahkan seluruh $j = k, k+1, \dots, n$); perhatikan batas (Hanya sah untuk sampel i.i.d.; tidak mencakup kasus dengan bobot berbeda (Poisson binomial))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kejadian $\{X_{(k)} \le x\}$ terjadi tepat ketika paling sedikit $k$ dari $n$ pengamatan bernilai $\le x$. Jika $B_x = \#\{i : X_i \le x\}$, maka $B_x \sim \mathrm{Bin}(n, F(x))$ sehingga $F_{X_{(k)}}(x) = \sum_{j=k}^n \binom{n}{j} [F(x)]^j [1 - F(x)]^{n-j}$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) definisikan sukses sebagai $X_i \le x$ dengan $p = F(x)$; (2) identifikasi $n$ dan peringkat $k$; (3) jumlahkan peluang Binomial dari $j=k$ sampai $n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5$, $k=3$ (median), dan $F(x)=0{,}4$: $F_{X_{(3)}}(x) = \binom{5}{3}(0{,}4)^3(0{,}6)^2 + \binom{5}{4}(0{,}4)^4(0{,}6) + (0{,}4)^5 = 0{,}2304 + 0{,}0768 + 0{,}01024 = 0{,}3174$. Latihan: hitung untuk $n=4, k=2, F(x)=0{,}3$ (hasil $0{,}3483$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk sampel i.i.d.; tidak mencakup kasus dengan bobot berbeda (Poisson binomial).</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali rumus Binomial dari Buku 07–08 untuk peubah kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya suku $j=k$ alih-alih menjumlahkan seluruh $j = k, k+1, \dots, n$.</p>

  <p><strong>Catatan:</strong> Suku $j=k$ hanya mewakili 'tepat $k$ nilai di bawah $x$'; kejadian $X_{(k)} \le x$ juga mencakup $k+1,\dots,n$ nilai di bawah $x$.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kasus tepi $k=1$ dan $k=n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Memeriksa kasus tepi $k=1$ dan $k=n$</em> pada Bab 4: untuk $k=1$: $\sum_{j=1}^n \binom{n}{j}p^j(1-p)^{n-j} = 1 - \binom{n}{0}(1-p)^n = 1 - (1-F(x))^n$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=4, p=0{,}3$: $k=1 \implies 1 - 0{,}7^4 = 0{,}7599$; $k=4 \implies 0{,}3^4 = 0{,}0081$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Memeriksa kasus tepi $k=1$ dan $k=n$</em>: Rumus umum urutan ke-$k$ harus kembali tepat menjadi rumus minimum saat $k=1$ dan rumus maksimum saat $k=n$</li>
    <li>Prosedur kerja Bab 4 (B): Untuk $k=1$: $\sum_{j=1}^n \binom{n}{j}p^j(1-p)^{n-j} = 1 - \binom{n}{0}(1-p)^n = 1 - (1-F(x))^n$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menulis batas bawah jumlah sebagai $j=k-1$ sehingga kasus $k=n$ memuat dua suku dan salah hitung); perhatikan batas (Berlaku untuk seluruh $n \ge 1$ dan semua $F(x) \in [0,1]$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus umum urutan ke-$k$ harus kembali tepat menjadi rumus minimum saat $k=1$ dan rumus maksimum saat $k=n$. Uji reduksi ini adalah cara tercepat mendeteksi kesalahan batas indeks (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $k=1$: $\sum_{j=1}^n \binom{n}{j}p^j(1-p)^{n-j} = 1 - \binom{n}{0}(1-p)^n = 1 - (1-F(x))^n$. Untuk $k=n$: $\sum_{j=n}^n \binom{n}{j}p^j(1-p)^{n-j} = [F(x)]^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=4, p=0{,}3$: $k=1 \implies 1 - 0{,}7^4 = 0{,}7599$; $k=4 \implies 0{,}3^4 = 0{,}0081$. Cocok persis dengan rumus langsung Bab 2 dan Bab 3. Latihan: verifikasi pula bahwa jumlah peluang seluruh $j=0,\dots,4$ tepat $1{,}0000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh $n \ge 1$ dan semua $F(x) \in [0,1]$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2, Bab 3, dan Bab 4 dalam satu kerangka tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis batas bawah jumlah sebagai $j=k-1$ sehingga kasus $k=n$ memuat dua suku dan salah hitung.</p>

  <p><strong>Catatan:</strong> Selalu uji rumus baru pada $k=1$ dan $k=n$ sebelum dipakai pada peringkat tengah.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan komplemen saat $k$ kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menggunakan komplemen saat $k$ kecil</em> pada Bab 4: pilih jumlah suku terkecil: pakai penjumlahan atas ($j=k,\dots,n$) bila $n-k \le k-1$, dan pakai komplemen bawah. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=10, k=2, F(x)=0{,}2$: bentuk komplemen hanya butuh $2$ suku ($j=0,1$), yakni $1 -.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menggunakan komplemen saat $k$ kecil</em>: Ketika $k$ jauh lebih kecil daripada $n/2$, menghitung ekor bawah lewat komplemen lebih cepat dan minim galat</li>
    <li>Prosedur kerja Bab 4 (C): Pilih jumlah suku terkecil: pakai penjumlahan atas ($j=k,\dots,n$) bila $n-k \le k-1$, dan pakai komplemen bawah</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Memasukkan suku $j=k$ ke dalam jumlah komplemen sehingga peluangnya hilang satu suku); perhatikan batas (Hati-hati pada presisi desimal saat mengurangkan angka yang sangat dekat ke $1$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $k$ jauh lebih kecil daripada $n/2$, menghitung ekor bawah lewat komplemen lebih cepat dan minim galat pembulatan: $F_{X_{(k)}}(x) = 1 - \sum_{j=0}^{k-1} \binom{n}{j} [F(x)]^j [1 - F(x)]^{n-j}$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jumlah suku terkecil: pakai penjumlahan atas ($j=k,\dots,n$) bila $n-k \le k-1$, dan pakai komplemen bawah ($j=0,\dots,k-1$) bila $k-1 \lt n-k$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=10, k=2, F(x)=0{,}2$: bentuk komplemen hanya butuh $2$ suku ($j=0,1$), yakni $1 - [0{,}8^{10} + 10(0{,}2)(0{,}8)^9] = 1 - [0{,}1074 + 0{,}2684] = 0{,}6242$ dibanding $9$ suku langsung. Latihan: hitung untuk $n=8, k=2, F(x)=0{,}1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hati-hati pada presisi desimal saat mengurangkan angka yang sangat dekat ke $1$.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat pengerjaan soal latihan urutan ke-$k$ pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku $j=k$ ke dalam jumlah komplemen sehingga peluangnya hilang satu suku.</p>

  <p><strong>Catatan:</strong> Pada bentuk komplemen, batas atas jumlah selalu berhenti di $k-1$.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan dengan fungsi Beta teratur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Hubungan dengan fungsi Beta teratur</em> pada Bab 4: kenali dua parameter Beta: $a = k$ (banyak pengamatan $\le x$) dan $b = n-k+1$ (banyak pengamatan sisanya). Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=3, k=2$, $I_p(2,2) = \frac{3!}{1!1!}\int_0^p t(1-t)\,dt =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Hubungan dengan fungsi Beta teratur</em>: Melalui integrasi parsial berulang, jumlah ekor Binomial tepat sama dengan fungsi Beta tak lengkap teratur:</li>
    <li>Prosedur kerja Bab 4 (D): Kenali dua parameter Beta: $a = k$ (banyak pengamatan $\le x$) dan $b = n-k+1$ (banyak pengamatan sisanya)</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menukar parameter $a=k$ dan $b=n-k+1$ menjadi $(k, n-k)$ sehingga total parameter tidak bernilai $n+1$); perhatikan batas (Tidak membahas komputasi numerik fungsi Beta tak lengkap tingkat lanjut)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui integrasi parsial berulang, jumlah ekor Binomial tepat sama dengan fungsi Beta tak lengkap teratur: $F_{X_{(k)}}(x) = I_{F(x)}(k, n-k+1) = \frac{n!}{(k-1)!(n-k)!}\int_0^{F(x)} t^{k-1}(1-t)^{n-k}\,dt$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali dua parameter Beta: $a = k$ (banyak pengamatan $\le x$) dan $b = n-k+1$ (banyak pengamatan sisanya). Bentuk ini mempermudah pemodelan dengan perangkat lunak statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=3, k=2$, $I_p(2,2) = \frac{3!}{1!1!}\int_0^p t(1-t)\,dt = 6(\frac{p^2}{2}-\frac{p^3}{3}) = 3p^2 - 2p^3$. Di $p=0{,}3$ hasilnya $0{,}27-0{,}054 = 0{,}2160$. Latihan: cocokkan dengan rumus Binomial $\binom{3}{2}(0{,}3)^2(0{,}7) + (0{,}3)^3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komputasi numerik fungsi Beta tak lengkap tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar penurunan densitas umum pada Bab 5 dan sebaran seragam pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar parameter $a=k$ dan $b=n-k+1$ menjadi $(k, n-k)$ sehingga total parameter tidak bernilai $n+1$.</p>

  <p><strong>Catatan:</strong> Jumlah kedua parameter Beta untuk statistik urutan ke-$k$ selalu $k + (n-k+1) = n+1$.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan peringkat yang memenuhi target peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menentukan peringkat yang memenuhi target peluang</em> pada Bab 4: diberikan $p=F(t)$ dan batas risiko gagal $\alpha$, uji berurutan nilai $k$ dari $1$ hingga $n$ memakai. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: dengan $n=5$ server dan peluang gagal tunggal $p=0{,}2$ dalam sebulan: gagal ke-1 ($k=1$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menentukan peringkat yang memenuhi target peluang</em>: Pada desain sistem $k$-dari-$n$ (berfungsi jika minimal $n-k+1$ unit masih hidup), kegagalan sistem terjadi pada</li>
    <li>Prosedur kerja Bab 4 (E): Diberikan $p=F(t)$ dan batas risiko gagal $\alpha$, uji berurutan nilai $k$ dari $1$ hingga $n$ memakai</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Tertukar antara '$k$ komponen harus hidup' dan 'kegagalan ke-$k$ menghentikan sistem'); perhatikan batas (Mengasumsikan kegagalan server independen tanpa pemulihan (non-repairable))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada desain sistem $k$-dari-$n$ (berfungsi jika minimal $n-k+1$ unit masih hidup), kegagalan sistem terjadi pada waktu $X_{(k)}$. Memilih $k$ dan $n$ memastikan peluang $F_{X_{(k)}}(t)$ di bawah ambang risiko yang diizinkan (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan $p=F(t)$ dan batas risiko gagal $\alpha$, uji berurutan nilai $k$ dari $1$ hingga $n$ memakai $F_{X_{(k)}}(t)$ untuk menentukan toleransi kegagalan maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $n=5$ server dan peluang gagal tunggal $p=0{,}2$ dalam sebulan: gagal ke-1 ($k=1$) berpeluang $0{,}6723$, gagal ke-2 ($k=2$) berpeluang $0{,}2627$, dan gagal ke-3 ($k=3$) berpeluang $0{,}0579$. Agar risiko sistem di bawah $10\%$, sistem harus tahan minimal $2$ kegagalan (berhenti di $k=3$). Latihan: uji bila $p=0{,}1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kegagalan server independen tanpa pemulihan (<em>non-repairable</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori urutan ke-$k$ dengan rekayasa keandalan dasar.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara '$k$ komponen harus hidup' dan 'kegagalan ke-$k$ menghentikan sistem'.</p>

  <p><strong>Catatan:</strong> Selalu tuliskan definisi peristiwa gagal sistem dengan kalimat eksplisit sebelum memetakan ke $X_{(k)}$.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi simetri komplemen CDF pada distribusi simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Verifikasi simetri komplemen CDF pada distribusi simetris</em> pada Bab 4: substitusikan $p = F(m+d)$ dan $1-p = F(m-d)$ ke dalam rumus Binomial untuk memeriksa kesamaan tepat. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ ($m=0{,}5$) dengan $n=5, k=2$ ($n-k+1=4$) dan $d=0{,}1$: $F_{U_{(2)}}(0{,}6)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Verifikasi simetri komplemen CDF pada distribusi simetris</em>: Jika distribusi induk simetris di sekitar titik $m$ (sehingga $F(m+d) = 1 - F(m-d)$), maka CDF urutan ke-$k$ dan</li>
    <li>Prosedur kerja Bab 4 (F): Substitusikan $p = F(m+d)$ dan $1-p = F(m-d)$ ke dalam rumus Binomial untuk memeriksa kesamaan tepat</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Memakai pasangan indeks $(k, n-k)$ alih-alih $(k, n-k+1)$); perhatikan batas (Hanya berlaku jika sebaran asal simetris; tidak berlaku untuk sebaran miring seperti)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika distribusi induk simetris di sekitar titik $m$ (sehingga $F(m+d) = 1 - F(m-d)$), maka CDF urutan ke-$k$ dan ke-$(n-k+1)$ memenuhi hubungan cermin $F_{X_{(k)}}(m+d) = 1 - F_{X_{(n-k+1)}}(m-d)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $p = F(m+d)$ dan $1-p = F(m-d)$ ke dalam rumus Binomial untuk memeriksa kesamaan tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ ($m=0{,}5$) dengan $n=5, k=2$ ($n-k+1=4$) dan $d=0{,}1$: $F_{U_{(2)}}(0{,}6)$ harus sama dengan $1 - F_{U_{(4)}}(0{,}4)$. Keduanya bernilai $P(\mathrm{Bin}(5;0{,}6) \ge 2) = P(\mathrm{Bin}(5;0{,}4) \le 3) = 0{,}9130$. Latihan: cek pasangan $(k=1, k=5)$ di $d=0{,}3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika sebaran asal simetris; tidak berlaku untuk sebaran miring seperti Eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Alat pemeriksaan mandiri untuk Bab 7 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pasangan indeks $(k, n-k)$ alih-alih $(k, n-k+1)$.</p>

  <p><strong>Catatan:</strong> Pasangan cermin indeks pada sampel berukuran $n$ selalu berjumlah $n+1$.</p>

  </details>

<p><strong>Catatan:</strong> Uji tepi k=1 dan k=n merupakan pagar pengaman wajib setiap kali menulis rumus urutan ke-k.</p>

</details>

<details>
<summary><h2>Bab 5: Densitas statistik urutan</h2></summary>

<p><em>Konteks bab:</em> Bab ini menurunkan rumus umum densitas urutan ke-k melalui argumen diferensial multinomial maupun turunan CDF, termasuk pencarian modus.</p>

  <details>
  <summary><h3>A. Penurunan densitas urutan ke-$k$ lewat argumen diferensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Penurunan densitas urutan ke-$k$ lewat argumen diferensial</em> pada Bab 5: hasil akhir densitas: $f_{X_{(k)}}(x) = \frac{n!}{(k-1)!(n-k)!} [F(x)]^{k-1} [1 - F(x)]^{n-k} f(x)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5, k=3$: koefisiennya $\frac{5!}{2!2!} = 30$, sehingga $f_{X_{(3)}}(x) = 30 [F(x)]^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Penurunan densitas urutan ke-$k$ lewat argumen diferensial</em>: Agar $X_{(k)}$ jatuh di selang sempit $[x, x+dx]$: tepat $k-1$ pengamatan harus $\lt x$ (peluang $F(x)^{k-1}$),</li>
    <li>Prosedur kerja Bab 5 (A): Hasil akhir densitas: $f_{X_{(k)}}(x) = \frac{n!}{(k-1)!(n-k)!} [F(x)]^{k-1} [1 - F(x)]^{n-k} f(x)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa mengalikan koefisien $\frac{n!}{(k-1)!(n-k)!}$ atau salah menuliskan pangkat $k$ alih-alih $k-1$); perhatikan batas (Argumen diferensial berlaku pada sebaran kontinu yang memiliki PDF; suku $O((dx)^2)$ untuk)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar $X_{(k)}$ jatuh di selang sempit $[x, x+dx]$: tepat $k-1$ pengamatan harus $\lt x$ (peluang $F(x)^{k-1}$), tepat $1$ pengamatan berada di $[x, x+dx]$ (peluang $f(x)\,dx$), dan tepat $n-k$ pengamatan harus $\gt x+dx$ (peluang $[1-F(x)]^{n-k}$). Banyak cara memilih pembagian itu adalah koefisien multinomial $\frac{n!}{(k-1)!1!(n-k)!}$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil akhir densitas: $f_{X_{(k)}}(x) = \frac{n!}{(k-1)!(n-k)!} [F(x)]^{k-1} [1 - F(x)]^{n-k} f(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5, k=3$: koefisiennya $\frac{5!}{2!2!} = 30$, sehingga $f_{X_{(3)}}(x) = 30 [F(x)]^2 [1-F(x)]^2 f(x)$. Pada $U(0,1)$ ini adalah $30 x^2 (1-x)^2$. Cek luas: $30(\frac{1}{3}-\frac{2}{4}+\frac{1}{5}) = 30(\frac{1}{30}) = 1$. Latihan: tulis densitas untuk $n=4, k=2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Argumen diferensial berlaku pada sebaran kontinu yang memiliki PDF; suku $O((dx)^2)$ untuk $\ge 2$ pengamatan di selang diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan rumus yang sama dengan turunan bentuk Beta pada Bab 4.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien $\frac{n!}{(k-1)!(n-k)!}$ atau salah menuliskan pangkat $k$ alih-alih $k-1$.</p>

  <p><strong>Catatan:</strong> Jumlah eksponen pada $[F(x)]$ dan $[1-F(x)]$ selalu $(k-1)+(n-k) = n-1$, ditambah satu faktor $f(x)$.</p>

  </details>

  <details>
  <summary><h3>B. Konfirmasi turunan CDF dan uji khusus $k=1, k=n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Konfirmasi turunan CDF dan uji khusus $k=1, k=n$</em> pada Bab 5: $\frac{d}{dx}\left[\frac{n!}{(k-1)!(n-k)!}\int_0^{F(x)} t^{k-1}(1-t)^{n-k}\,dt\right] =. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: uji $k=1$: $\frac{n!}{0!(n-1)!}[F]^0[1-F]^{n-1}f = n[1-F]^{n-1}f$ (identik Bab 2.B).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Konfirmasi turunan CDF dan uji khusus $k=1, k=n$</em>: Selain argumen heuristik, $f_{X_{(k)}}(x)$ dapat diturunkan secara rigor dengan mendiferensialkan fungsi Beta</li>
    <li>Prosedur kerja Bab 5 (B): $\frac{d}{dx}\left[\frac{n!}{(k-1)!(n-k)!}\int_0^{F(x)} t^{k-1}(1-t)^{n-k}\,dt\right] =</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengabaikan faktor $f(x)$ dari aturan rantai saat mendiferensialkan batas atas integral $F(x)$); perhatikan batas (Memerlukan $F$ kontinu terdiferensialkan hampir di mana-mana)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selain argumen heuristik, $f_{X_{(k)}}(x)$ dapat diturunkan secara rigor dengan mendiferensialkan fungsi Beta teratur $I_{F(x)}(k, n-k+1)$ memakai Teorema Dasar Kalkulus dan aturan rantai (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{d}{dx}\left[\frac{n!}{(k-1)!(n-k)!}\int_0^{F(x)} t^{k-1}(1-t)^{n-k}\,dt\right] = \frac{n!}{(k-1)!(n-k)!}[F(x)]^{k-1}[1-F(x)]^{n-k}f(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji $k=1$: $\frac{n!}{0!(n-1)!}[F]^0[1-F]^{n-1}f = n[1-F]^{n-1}f$ (identik Bab 2.B). Uji $k=n$: $\frac{n!}{(n-1)!0!}[F]^{n-1}[1-F]^0f = n[F]^{n-1}f$ (identik Bab 3.B). Latihan: lakukan substitusi $k=2, n=3$ dan integralkan pada $(0,1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan $F$ kontinu terdiferensialkan hampir di mana-mana.</p>

  <h4>Keterkaitan</h4>
  <p>Mengokohkan hubungan kalkulus densitas dan kumulatif dari Buku 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor $f(x)$ dari aturan rantai saat mendiferensialkan batas atas integral $F(x)$.</p>

  <p><strong>Catatan:</strong> Jika $f(x)$ hilang, satuan densitas menjadi salah (tak berdimensi, bukan $1/\text{satuan } x$).</p>

  </details>

  <details>
  <summary><h3>C. Mengenali pola pangkat pada distribusi tak standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Mengenali pola pangkat pada distribusi tak standar</em> pada Bab 5: langkah: (1) hitung $F(x) = \int_{-\infty}^x f(t)\,dt$; (2) hitung $1-F(x)$; (3) masukkan ke rumus densitas. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: diberikan $f(x)=2x$ pada $(0,1)$, maka $F(x)=x^2$ dan $1-F(x)=1-x^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Mengenali pola pangkat pada distribusi tak standar</em>: Rumus $f_{X_{(k)}}(x)$ bekerja untuk sebarang PDF kontinu asal $F(x)$ dan $f(x)$ dihitung terlebih dahulu pada</li>
    <li>Prosedur kerja Bab 5 (C): Langkah: (1) hitung $F(x) = \int_{-\infty}^x f(t)\,dt$; (2) hitung $1-F(x)$; (3) masukkan ke rumus densitas</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan $F(x)=x$ karena terbawa kebiasaan contoh $\mathrm{Uniform}(0,1)$); perhatikan batas (Tidak mencakup PDF sepotong-sepotong dengan lebih dari dua cabang yang memerlukan pemecahan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus $f_{X_{(k)}}(x)$ bekerja untuk sebarang PDF kontinu asal $F(x)$ dan $f(x)$ dihitung terlebih dahulu pada domain yang sama (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $F(x) = \int_{-\infty}^x f(t)\,dt$; (2) hitung $1-F(x)$; (3) masukkan ke rumus densitas urutan; (4) tuliskan domain dukung secara eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan $f(x)=2x$ pada $(0,1)$, maka $F(x)=x^2$ dan $1-F(x)=1-x^2$. Untuk $n=3, k=2$: $f_{X_{(2)}}(x) = 6(x^2)(1-x^2)(2x) = 12x^3 - 12x^5$. Cek luas: $[3x^4 - 2x^6]_0^1 = 1$. Latihan: susun $f_{X_{(1)}}(x)$ dan $f_{X_{(3)}}(x)$ untuk PDF sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup PDF sepotong-sepotong dengan lebih dari dua cabang yang memerlukan pemecahan kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan dari Seragam (Bab 7) dan Eksponensial (Bab 8) ke bentuk polinomial umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $F(x)=x$ karena terbawa kebiasaan contoh $\mathrm{Uniform}(0,1)$.</p>

  <p><strong>Catatan:</strong> Selalu tulis definisi $F(x)$ dan $1-F(x)$ secara terpisah di baris pertama pengerjaan.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan modus densitas statistik urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menentukan modus densitas statistik urutan</em> pada Bab 5: persamaan stasioner umum: $(k-1)\frac{f(x)}{F(x)} - (n-k)\frac{f(x)}{1-F(x)} + \frac{f'(x)}{f(x)} = 0$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ ($f(x)=1, f'(x)=0$) untuk $1 \lt k \lt n$: $\frac{k-1}{x} = \frac{n-k}{1-x}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menentukan modus densitas statistik urutan</em>: Titik puncak (modus) dari $f_{X_{(k)}}(x)$ dicari dengan menyelesaikan $\frac{d}{dx}\ln f_{X_{(k)}}(x) = 0$ di</li>
    <li>Prosedur kerja Bab 5 (D): Persamaan stasioner umum: $(k-1)\frac{f(x)}{F(x)} - (n-k)\frac{f(x)}{1-F(x)} + \frac{f'(x)}{f(x)} = 0$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menyamakan modus $\frac{k-1}{n-1}$ dengan nilai harapan $\frac{k}{n+1}$ pada sebaran seragam); perhatikan batas (Modus interior tidak ada jika $k=1$ atau $k=n$ pada sebaran seragam (puncak berada di ujung)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik puncak (modus) dari $f_{X_{(k)}}(x)$ dicari dengan menyelesaikan $\frac{d}{dx}\ln f_{X_{(k)}}(x) = 0$ di interior domain, yang memudahkan pemisahan pangkat $F(x)$, $1-F(x)$, dan $f(x)$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan stasioner umum: $(k-1)\frac{f(x)}{F(x)} - (n-k)\frac{f(x)}{1-F(x)} + \frac{f'(x)}{f(x)} = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ ($f(x)=1, f'(x)=0$) untuk $1 \lt k \lt n$: $\frac{k-1}{x} = \frac{n-k}{1-x} \implies x_{\text{mod}} = \frac{k-1}{n-1}$. Untuk $n=5, k=3$, modus $= 2/4 = 0{,}5000$; untuk $k=2$, modus $= 1/4 = 0{,}2500$. Latihan: tentukan modus $X_{(k)}$ untuk $n=5, k=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Modus interior tidak ada jika $k=1$ atau $k=n$ pada sebaran seragam (puncak berada di ujung domain).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ringkasan pusat sebaran sebelum nilai harapan dibahas pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan modus $\frac{k-1}{n-1}$ dengan nilai harapan $\frac{k}{n+1}$ pada sebaran seragam.</p>

  <p><strong>Catatan:</strong> Pada $U(0,1)$, modus hanya berimpit dengan rata-rata saat $k=(n+1)/2$ (median sampel ganjil).</p>

  </details>

  <details>
  <summary><h3>E. Audit normalisasi dan pemeriksaan koefisien faktorial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Audit normalisasi dan pemeriksaan koefisien faktorial</em> pada Bab 5: substitusikan $u = F(x), du = f(x)\,dx$, lalu cek apakah hasilnya berupa $\frac{n!}{(k-1)!(n-k)!}\int_0^1. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5, k=2$: koefisien $= \frac{120}{1!3!} = 20$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Audit normalisasi dan pemeriksaan koefisien faktorial</em>: Koefisien $\frac{n!}{(k-1)!(n-k)!}$ tepat sama dengan $1/B(k, n-k+1)$, sehingga integral terhadap variabel bantu</li>
    <li>Prosedur kerja Bab 5 (E): Substitusikan $u = F(x), du = f(x)\,dx$, lalu cek apakah hasilnya berupa $\frac{n!}{(k-1)!(n-k)!}\int_0^1</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Salah menghitung $(n-k)!$ ketika menuliskan faktorial, misalnya menulis $n-k-1$!); perhatikan batas (Pastikan batas $u$ benar-benar $0$ sampai $1$ dengan mengecek limit $F(-\infty)=0$ dan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien $\frac{n!}{(k-1)!(n-k)!}$ tepat sama dengan $1/B(k, n-k+1)$, sehingga integral terhadap variabel bantu $u=F(x)$ selalu menghasilkan tepat $1$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $u = F(x), du = f(x)\,dx$, lalu cek apakah hasilnya berupa $\frac{n!}{(k-1)!(n-k)!}\int_0^1 u^{k-1}(1-u)^{n-k}\,du = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5, k=2$: koefisien $= \frac{120}{1!3!} = 20$. Cek integral: $20 \int_0^1 (u - 3u^2 + 3u^3 - u^4)\,du = 20(\frac{1}{2} - 1 + \frac{3}{4} - \frac{1}{5}) = 20(\frac{1}{20}) = 1$. Latihan: audit koefisien untuk $n=6, k=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pastikan batas $u$ benar-benar $0$ sampai $1$ dengan mengecek limit $F(-\infty)=0$ dan $F(+\infty)=1$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin seluruh densitas pada Bab 7–14 bebas kesalahan konstanta.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung $(n-k)!$ ketika menuliskan faktorial, misalnya menulis $n-k-1$!</p>

  <p><strong>Catatan:</strong> Cek cepat: jumlah argumen kedua faktorial penyebut selalu $(k-1)+(n-k) = n-1$.</p>

  </details>

<p><strong>Catatan:</strong> Pastikan selalu menuliskan faktor koefisien multinomial dan densitas induk f(x) agar luas total tepat satu.</p>

</details>

<details>
<summary><h2>Bab 6: Harapan statistik urutan</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas perhitungan momen melalui integral, metode ekor untuk peubah tak negatif, serta identitas konservasi jumlah harapan.</p>

  <details>
  <summary><h3>A. Definisi nilai harapan urutan ke-$k$ lewat integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Definisi nilai harapan urutan ke-$k$ lewat integral</em> pada Bab 6: substitusikan $f_{X_{(k)}}(x)$ ke integral momen, hitung $E[X_{(k)}]$ dan $E[X_{(k)}^2]$, lalu peroleh varian. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $U(0,1)$ dengan $n=3, k=2$: $f_{U_{(2)}}(x) = 6x(1-x)$. $E[U_{(2)}] = \int_0^1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Definisi nilai harapan urutan ke-$k$ lewat integral</em>: Dengan densitas $f_{X_{(k)}}(x)$, momen ke-$r$ dihitung sebagai $E[X_{(k)}^r] = \int_{-\infty}^{\infty} x^r</li>
    <li>Prosedur kerja Bab 6 (A): Substitusikan $f_{X_{(k)}}(x)$ ke integral momen, hitung $E[X_{(k)}]$ dan $E[X_{(k)}^2]$, lalu peroleh varian</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira $E[X_{(k)}] = F^{-1}\!\left(\frac{k}{n+1}\right)$ secara eksak untuk semua sebaran; itu umumnya); perhatikan batas (Beberapa sebaran berekor berat (misal Cauchy) tidak memiliki harapan hingga untuk $n$ kecil)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan densitas $f_{X_{(k)}}(x)$, momen ke-$r$ dihitung sebagai $E[X_{(k)}^r] = \int_{-\infty}^{\infty} x^r f_{X_{(k)}}(x)\,dx$ asalkan integral mutlaknya konvergen (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $f_{X_{(k)}}(x)$ ke integral momen, hitung $E[X_{(k)}]$ dan $E[X_{(k)}^2]$, lalu peroleh varian $\mathrm{Var}(X_{(k)}) = E[X_{(k)}^2] - (E[X_{(k)}])^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U(0,1)$ dengan $n=3, k=2$: $f_{U_{(2)}}(x) = 6x(1-x)$. $E[U_{(2)}] = \int_0^1 6x^2(1-x)\,dx = 6(\frac{1}{3}-\frac{1}{4}) = 0{,}5000$; $E[U_{(2)}^2] = 6(\frac{1}{4}-\frac{1}{5}) = 0{,}3000$; $\mathrm{Var}(U_{(2)}) = 0{,}30 - 0{,}25 = 0{,}0500$. Latihan: hitung untuk $k=1$ dan $k=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Beberapa sebaran berekor berat (misal Cauchy) tidak memiliki harapan hingga untuk $n$ kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan definisi harapan dan varian kontinu dari Buku 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $E[X_{(k)}] = F^{-1}\!\left(\frac{k}{n+1}\right)$ secara eksak untuk semua sebaran; itu umumnya hanya pendekatan!</p>

  <p><strong>Catatan:</strong> Kesamaan eksak $E[X_{(k)}] = F^{-1}(k/(n+1))$ berlaku untuk sebaran seragam, tidak untuk eksponensial atau normal.</p>

  </details>

  <details>
  <summary><h3>B. Identitas penjumlahan harapan semua urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Identitas penjumlahan harapan semua urutan</em> pada Bab 6: setelah menghitung seluruh $E[X_{(1)}],\dots,E[X_{(n)}]$, jumlahkan semuanya dan cocokkan dengan $n \cdot E[X]$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ dengan $n=5$: $E[U_{(k)}] = k/6$, jumlahnya $(1+2+3+4+5)/6 = 15/6 = 2{,}5000 = 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Identitas penjumlahan harapan semua urutan</em>: Karena himpunan $\{X_{(1)},\dots,X_{(n)}\}$ merupakan permutasi dari $\{X_1,\dots,X_n\}$, jumlahnya identik:</li>
    <li>Prosedur kerja Bab 6 (B): Setelah menghitung seluruh $E[X_{(1)}],\dots,E[X_{(n)}]$, jumlahkan semuanya dan cocokkan dengan $n \cdot E[X]$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mencoba menjumlahkan $\sum \mathrm{Var}(X_{(k)}) = n\mathrm{Var}(X)$; pernyataan ini salah karena); perhatikan batas (Identitas serupa tidak berlaku untuk jumlah varian karena statistik urutan saling berkorelasi!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena himpunan $\{X_{(1)},\dots,X_{(n)}\}$ merupakan permutasi dari $\{X_1,\dots,X_n\}$, jumlahnya identik: $\sum_{k=1}^n X_{(k)} = \sum_{i=1}^n X_i$. Dengan linearitas harapan (yang tidak memerlukan kebebasan), berlaku $\sum_{k=1}^n E[X_{(k)}] = n E[X]$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menghitung seluruh $E[X_{(1)}],\dots,E[X_{(n)}]$, jumlahkan semuanya dan cocokkan dengan $n \cdot E[X]$. Selisih selain pembulatan menandakan ada kesalahan hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ dengan $n=5$: $E[U_{(k)}] = k/6$, jumlahnya $(1+2+3+4+5)/6 = 15/6 = 2{,}5000 = 5 \cdot (0{,}5)$. Pada $\mathrm{Exp}(0{,}5)$ ($E[X]=2$) dengan $n=4$: $0{,}5 + 1{,}1667 + 2{,}1667 + 4{,}1667 = 8{,}0001 \approx 4 \cdot 2 = 8$. Latihan: cek identitas pada $U(0,10), n=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas serupa tidak berlaku untuk jumlah varian karena statistik urutan saling berkorelasi!</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi utama pada tabel momen Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menjumlahkan $\sum \mathrm{Var}(X_{(k)}) = n\mathrm{Var}(X)$; pernyataan ini salah karena kovariansi antar peringkat positif.</p>

  <p><strong>Catatan:</strong> Linearitas berlaku mutlak untuk harapan walau peubah bergantung, tetapi varian selalu memuat suku $2\sum_{i\lt j}\mathrm{Cov}(X_{(i)}, X_{(j)})$.</p>

  </details>

  <details>
  <summary><h3>C. Metode ekor (tail integral / layer-cake) untuk peubah tak negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Metode ekor (tail integral / layer-cake) untuk peubah tak negatif</em> pada Bab 6: untuk minimum: $E[X_{(1)}] = \int_0^{\infty} [1-F(x)]^n\,dx$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $\mathrm{Exp}(\lambda)$ ($1-F(x)=e^{-\lambda x}$): $E[X_{(1)}] = \int_0^{\infty}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Metode ekor (tail integral / layer-cake) untuk peubah tak negatif</em>: Untuk peubah acak tak negatif ($X_i \ge 0$), berlaku $E[X_{(k)}] = \int_0^{\infty} P(X_{(k)} \gt x)\,dx$</li>
    <li>Prosedur kerja Bab 6 (C): Untuk minimum: $E[X_{(1)}] = \int_0^{\infty} [1-F(x)]^n\,dx$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Memakai rumus ekor langsung pada peubah bernilai negatif tanpa memisahkan integral $(-\infty, 0)$); perhatikan batas (Hanya sah jika $X_i \ge 0$ hampir pasti; untuk peubah bertanda negatif–positif harus menambah)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peubah acak tak negatif ($X_i \ge 0$), berlaku $E[X_{(k)}] = \int_0^{\infty} P(X_{(k)} \gt x)\,dx$. Pendekatan ini sangat menghemat aljabar bagi nilai minimum dan maksimum (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk minimum: $E[X_{(1)}] = \int_0^{\infty} [1-F(x)]^n\,dx$. Untuk maksimum: $E[X_{(n)}] = \int_0^{\infty} (1-[F(x)]^n)\,dx$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Exp}(\lambda)$ ($1-F(x)=e^{-\lambda x}$): $E[X_{(1)}] = \int_0^{\infty} e^{-n\lambda x}\,dx = \frac{1}{n\lambda}$. Untuk $n=4, \lambda=0{,}5$: $E[X_{(1)}] = \frac{1}{2} = 0{,}5000$ jam. Latihan: hitung $E[X_{(2)}]$ untuk $n=2$ dengan menuliskan $P(X_{(2)} \gt x) = 2e^{-\lambda x} - e^{-2\lambda x}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah jika $X_i \ge 0$ hampir pasti; untuk peubah bertanda negatif–positif harus menambah suku ekor negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat ampuh untuk Bab 8 (eksponensial) dan Bab 15–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus ekor langsung pada peubah bernilai negatif tanpa memisahkan integral $(-\infty, 0)$.</p>

  <p><strong>Catatan:</strong> Jika domainnya $[0, M]$, cukup ganti batas atas integral dari $\infty$ menjadi $M$.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir bias dan ketaksamaan $E[X_{(1)}] \le E[X] \le E[X_{(n)}]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menaksir bias dan ketaksamaan $E[X_{(1)}] \le E[X] \le E[X_{(n)}]$</em> pada Bab 6: cek cepat setelah menghitung: urutan nilai harapan harus monoton naik dari $k=1$ ke $k=n$, dan rata-rata populasi. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $\mathrm{Exp}(0{,}5)$ ($E[X]=2$) dengan $n=4$: $0{,}5000 \lt 1{,}1667 \lt 2{,}1667 \lt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menaksir bias dan ketaksamaan $E[X_{(1)}] \le E[X] \le E[X_{(n)}]$</em>: Urutan stokastik $X_{(1)} \le X_{(2)} \le \dots \le X_{(n)}$ menjamin $E[X_{(1)}] \le E[X_{(2)}] \le \dots \le</li>
    <li>Prosedur kerja Bab 6 (D): Cek cepat setelah menghitung: urutan nilai harapan harus monoton naik dari $k=1$ ke $k=n$, dan rata-rata populasi</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira harapan median sampel selalu sama dengan rata-rata populasi pada sebaran miring); perhatikan batas (Tidak membahas sifat asimtotik bias estimator kuantil secara mendalam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan stokastik $X_{(1)} \le X_{(2)} \le \dots \le X_{(n)}$ menjamin $E[X_{(1)}] \le E[X_{(2)}] \le \dots \le E[X_{(n)}]$ dan secara khusus $E[X_{(1)}] \le E[X] \le E[X_{(n)}]$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat setelah menghitung: urutan nilai harapan harus monoton naik dari $k=1$ ke $k=n$, dan rata-rata populasi harus berada di antara $E[X_{(1)}]$ dan $E[X_{(n)}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Exp}(0{,}5)$ ($E[X]=2$) dengan $n=4$: $0{,}5000 \lt 1{,}1667 \lt 2{,}1667 \lt 4{,}1667$, dan $2$ berada di antara $1{,}1667$ dan $2{,}1667$ (menunjukkan kemencengan kanan). Latihan: bandingkan posisi median $E[X_{(3)}]$ pada $U(0,1), n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat asimtotik bias estimator kuantil secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis urutan dengan konsep kemencengan sebaran.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira harapan median sampel selalu sama dengan rata-rata populasi pada sebaran miring.</p>

  <p><strong>Catatan:</strong> Perhatikan betapa nilai harapan maksimum tumbuh jauh lebih cepat menjauhi $E[X]$ daripada turunnya minimum pada sebaran Eksponensial.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun perbandingan harapan terhadap fungsi kuantil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menyusun perbandingan harapan terhadap fungsi kuantil</em> pada Bab 6: hitung selisih $\Delta_k = E[X_{(k)}] - F^{-1}(k/(n+1))$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $\mathrm{Exp}(0{,}5)$ ($F^{-1}(u) = -2\ln(1-u)$), $n=4$: untuk $k=4$, $F^{-1}(4/5) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menyusun perbandingan harapan terhadap fungsi kuantil</em>: Untuk sebarang $F$, nilai $F^{-1}(k/(n+1))$ sering digunakan sebagai taksiran awal $E[X_{(k)}]$, namun selisihnya</li>
    <li>Prosedur kerja Bab 6 (E): Hitung selisih $\Delta_k = E[X_{(k)}] - F^{-1}(k/(n+1))$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menganggap $F^{-1}(k/(n+1))$ selalu akurat untuk ekor kanan pada sebaran miring); perhatikan batas (Pembahasan formal deret Taylor kuantil berada di luar lingkup buku ini)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang $F$, nilai $F^{-1}(k/(n+1))$ sering digunakan sebagai taksiran awal $E[X_{(k)}]$, namun selisihnya bergantung pada kelengkungan (konveksitas/konkavitas) fungsi kuantil $F^{-1}$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $\Delta_k = E[X_{(k)}] - F^{-1}(k/(n+1))$. Bila $F^{-1}$ cembung (seperti Eksponensial), ketaksamaan Jensen memberi $\Delta_k \ge 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Exp}(0{,}5)$ ($F^{-1}(u) = -2\ln(1-u)$), $n=4$: untuk $k=4$, $F^{-1}(4/5) = -2\ln(0{,}2) = 3{,}2189$, sedangkan nilai eksak $E[X_{(4)}] = 4{,}1667$ (selisih $+0{,}9478$). Latihan: bandingkan untuk $k=1$ ($F^{-1}(1/5) = 0{,}4463$ vs $0{,}5000$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan formal deret Taylor kuantil berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar praktis sebelum kajian kasus layanan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $F^{-1}(k/(n+1))$ selalu akurat untuk ekor kanan pada sebaran miring.</p>

  <p><strong>Catatan:</strong> Di dekat ekor kanan sebaran miring, kelengkungan $F^{-1}$ sangat curam sehingga pendekatan kuantil cenderung meremehkan $E[X_{(n)}]$ secara signifikan.</p>

  </details>

<p><strong>Catatan:</strong> Jumlah harapan seluruh statistik urutan selalu sama dengan n dikali harapan populasi, terlepas dari ketergantungan.</p>

</details>

<details>
<summary><h2>Bab 7: Statistik urutan pada sebaran seragam</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas kasus acuan Uniform(0,1) yang melahirkan distribusi Beta serta penskalaannya ke selang umum (a,b).</p>

  <details>
  <summary><h3>A. Identifikasi sebaran Beta pada $\mathrm{Uniform}(0,1)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Identifikasi sebaran Beta pada $\mathrm{Uniform}(0,1)$</em> pada Bab 7: tulis parameter $\alpha = k$ dan $\beta = n-k+1$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5$: $U_{(1)} \sim \mathrm{Beta}(1,5)$ dengan $E=1/6 \approx 0{,}1667$,.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Identifikasi sebaran Beta pada $\mathrm{Uniform}(0,1)$</em>: Jika $U_1,\dots,U_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$, maka $F(u)=u$ dan $f(u)=1$ pada $(0,1)$</li>
    <li>Prosedur kerja Bab 7 (A): Tulis parameter $\alpha = k$ dan $\beta = n-k+1$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Membagi oleh $n$ alih-alih $n+1$ saat menghitung $E[U_{(k)}]$); perhatikan batas (Berlaku untuk $\mathrm{Uniform}(0,1)$; untuk selang umum $(a,b)$ wajib dilakukan penskalaan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $U_1,\dots,U_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$, maka $F(u)=u$ dan $f(u)=1$ pada $(0,1)$. Substitusi ke rumus Bab 5 menghasilkan $f_{U_{(k)}}(u) = \frac{n!}{(k-1)!(n-k)!} u^{k-1}(1-u)^{n-k}$, yakni tepat densitas $\mathrm{Beta}(k, n-k+1)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis parameter $\alpha = k$ dan $\beta = n-k+1$. Gunakan rumus momen Beta standar: $E[U_{(k)}] = \frac{\alpha}{\alpha+\beta} = \frac{k}{n+1}$ dan $\mathrm{Var}(U_{(k)}) = \frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)} = \frac{k(n-k+1)}{(n+1)^2(n+2)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5$: $U_{(1)} \sim \mathrm{Beta}(1,5)$ dengan $E=1/6 \approx 0{,}1667$, $\mathrm{Var}=5/252 \approx 0{,}0198$; $U_{(3)} \sim \mathrm{Beta}(3,3)$ dengan $E=1/2=0{,}5000$, $\mathrm{Var}=1/28 \approx 0{,}0357$. Latihan: tulis parameter, harapan, dan varian untuk $U_{(2)}$ dan $U_{(4)}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $\mathrm{Uniform}(0,1)$; untuk selang umum $(a,b)$ wajib dilakukan penskalaan linear (Subbab B).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 langsung ke kasus acuan paling penting dalam statistik urutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi oleh $n$ alih-alih $n+1$ saat menghitung $E[U_{(k)}]$.</p>

  <p><strong>Catatan:</strong> Penyebut $n+1$ membuat $n$ nilai harapan $1/(n+1), \dots, n/(n+1)$ membagi selang $(0,1)$ menjadi $n+1$ celah sama panjang.</p>

  </details>

  <details>
  <summary><h3>B. Penskalaan linear ke $\mathrm{Uniform}(a,b)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Penskalaan linear ke $\mathrm{Uniform}(a,b)$</em> pada Bab 7: harapan: $E[X_{(k)}] = a + (b-a)\frac{k}{n+1}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $X_1,\dots,X_4 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,10)$: $E[X_{(1)}] =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Penskalaan linear ke $\mathrm{Uniform}(a,b)$</em>: Karena transformasi $g(u) = a + (b-a)u$ dengan $b \gt a$ bersifat monoton naik tegas, peringkat urutan tidak</li>
    <li>Prosedur kerja Bab 7 (B): Harapan: $E[X_{(k)}] = a + (b-a)\frac{k}{n+1}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa mengkuadratkan lebar selang $(b-a)$ saat menghitung varian); perhatikan batas (Jika $b \lt a$ (dikalikan negatif), urutan berbalik sehingga maksimum menjadi minimum)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena transformasi $g(u) = a + (b-a)u$ dengan $b \gt a$ bersifat monoton naik tegas, peringkat urutan tidak berubah: $X_{(k)} = a + (b-a)U_{(k)}$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Harapan: $E[X_{(k)}] = a + (b-a)\frac{k}{n+1}$. Varian: $\mathrm{Var}(X_{(k)}) = (b-a)^2 \frac{k(n-k+1)}{(n+1)^2(n+2)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $X_1,\dots,X_4 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,10)$: $E[X_{(1)}] = 10(1/5) = 2$, $E[X_{(4)}] = 10(4/5) = 8$, dan $\mathrm{Var}(X_{(1)}) = 100 \cdot \frac{4}{25 \cdot 6} = \frac{8}{3} \approx 2{,}6667$. Latihan: hitung $E[X_{(k)}]$ untuk $\mathrm{Uniform}(20, 50)$ dengan $n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika $b \lt a$ (dikalikan negatif), urutan berbalik sehingga maksimum menjadi minimum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar transformasi monoton sederhana tanpa menggantikan topik umum Buku 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan lebar selang $(b-a)$ saat menghitung varian.</p>

  <p><strong>Catatan:</strong> Menggeser titik awal $a$ mengubah nilai harapan tetapi tidak mengubah varian maupun rentang.</p>

  </details>

  <details>
  <summary><h3>C. Simetri varian dan penyebaran di tengah sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Simetri varian dan penyebaran di tengah sampel</em> pada Bab 7: bandingkan rasio varian $\mathrm{Var}(U_{(k)}) / \mathrm{Var}(U_{(1)}) = \frac{k(n-k+1)}{n}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=5$: $\mathrm{Var}(U_{(1)}) = \mathrm{Var}(U_{(5)}) = 5/252 \approx 0{,}0198$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Simetri varian dan penyebaran di tengah sampel</em>: Pada $\mathrm{Uniform}(0,1)$, rumus $\mathrm{Var}(U_{(k)}) = \frac{k(n-k+1)}{(n+1)^2(n+2)}$ simetris terhadap $k</li>
    <li>Prosedur kerja Bab 7 (C): Bandingkan rasio varian $\mathrm{Var}(U_{(k)}) / \mathrm{Var}(U_{(1)}) = \frac{k(n-k+1)}{n}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengasumsikan median selalu memiliki varian lebih kecil daripada nilai ekstrem untuk semua distribusi); perhatikan batas (Sifat 'varian terkecil di tepi' khas untuk distribusi berdukungan terbatas seperti seragam,)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathrm{Uniform}(0,1)$, rumus $\mathrm{Var}(U_{(k)}) = \frac{k(n-k+1)}{(n+1)^2(n+2)}$ simetris terhadap $k \leftrightarrow n-k+1$ dan mencapai nilai maksimum tepat di tengah (median) (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio varian $\mathrm{Var}(U_{(k)}) / \mathrm{Var}(U_{(1)}) = \frac{k(n-k+1)}{n}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=5$: $\mathrm{Var}(U_{(1)}) = \mathrm{Var}(U_{(5)}) = 5/252 \approx 0{,}0198$ ($\mathrm{SD} \approx 0{,}1409$), $\mathrm{Var}(U_{(2)}) = \mathrm{Var}(U_{(4)}) = 2/63 \approx 0{,}0317$, dan $\mathrm{Var}(U_{(3)}) = 1/28 \approx 0{,}0357$ ($\mathrm{SD} \approx 0{,}1890$). Rasio tengah ke tepi adalah $9/5 = 1{,}8$. Latihan: hitung rasio untuk $n=9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat 'varian terkecil di tepi' khas untuk distribusi berdukungan terbatas seperti seragam, bukan untuk Normal atau Eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan sifat seragam dengan eksponensial pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan median selalu memiliki varian lebih kecil daripada nilai ekstrem untuk semua distribusi.</p>

  <p><strong>Catatan:</strong> Pada $\mathrm{Uniform}(0,1)$, ujung $0$ dan $1$ bertindak sebagai 'dinding' keras yang menekan sebaran $U_{(1)}$ dan $U_{(5)}$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung peluang selang dengan polinomial Beta</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menghitung peluang selang dengan polinomial Beta</em> pada Bab 7: ekspansikan $(1-u)^{n-k}$ dengan teorema binomial, integralkan suku demi suku, lalu evaluasi selisih di batas $d$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3, k=2$: $f_{U_{(2)}}(u) = 6u(1-u) = 6u - 6u^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menghitung peluang selang dengan polinomial Beta</em>: Peluang $P(c \le U_{(k)} \le d)$ dihitung langsung dengan mengintegralkan polinomial $f_{U_{(k)}}(u)$ pada $[c,d]$</li>
    <li>Prosedur kerja Bab 7 (D): Ekspansikan $(1-u)^{n-k}$ dengan teorema binomial, integralkan suku demi suku, lalu evaluasi selisih di batas $d$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa mengevaluasi batas bawah $c$ ketika selang tidak dimulai dari $0$); perhatikan batas (Untuk $n$ besar, evaluasi langsung lewat fungsi Beta teratur atau tabel Binomial lebih efisien)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang $P(c \le U_{(k)} \le d)$ dihitung langsung dengan mengintegralkan polinomial $f_{U_{(k)}}(u)$ pada $[c,d]$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekspansikan $(1-u)^{n-k}$ dengan teorema binomial, integralkan suku demi suku, lalu evaluasi selisih di batas $d$ dan $c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3, k=2$: $f_{U_{(2)}}(u) = 6u(1-u) = 6u - 6u^2$. Integralnya $F_{U_{(2)}}(u) = 3u^2 - 2u^3$. Maka $P(0{,}2 \le U_{(2)} \le 0{,}8) = [3(0{,}64)-2(0{,}512)] - [3(0{,}04)-2(0{,}008)] = 0{,}8960 - 0{,}1040 = 0{,}7920$. Latihan: hitung $P(0{,}3 \le U_{(2)} \le 0{,}7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk $n$ besar, evaluasi langsung lewat fungsi Beta teratur atau tabel Binomial lebih efisien.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam latihan campuran Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengevaluasi batas bawah $c$ ketika selang tidak dimulai dari $0$.</p>

  <p><strong>Catatan:</strong> Cek cepat: karena $U_{(2)}$ untuk $n=3$ simetris di $0{,}5$, $P(U_{(2)} \le 0{,}2)$ harus sama dengan $P(U_{(2)} \ge 0{,}8) = 0{,}1040$.</p>

  </details>

  <details>
  <summary><h3>E. Mencocokkan celah antar statistik urutan seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Mencocokkan celah antar statistik urutan seragam</em> pada Bab 7: gunakan $E[U_{(k)} - U_{(j)}] = \frac{k-j}{n+1}$ untuk $0 \le j \le k \le n+1$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $U(0,10)$ dengan $n=4$: setiap celah rata-rata selebar $10/5 = 2$ satuan, sehingga $E[R].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Mencocokkan celah antar statistik urutan seragam</em>: Jika $U_{(0)}=0$ dan $U_{(n+1)}=1$, maka $n$ nilai seragam membagi selang $[0,1]$ menjadi $n+1$ celah acak $D_k =</li>
    <li>Prosedur kerja Bab 7 (E): Gunakan $E[U_{(k)} - U_{(j)}] = \frac{k-j}{n+1}$ untuk $0 \le j \le k \le n+1$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menganggap celah $D_k$ berdistribusi eksponensial bebas; itu hanya terjadi dalam limit penskalaan besar); perhatikan batas (Celah-celah $D_k$ identik dalam sebaran tetapi tidak bebas karena jumlahnya terkunci)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $U_{(0)}=0$ dan $U_{(n+1)}=1$, maka $n$ nilai seragam membagi selang $[0,1]$ menjadi $n+1$ celah acak $D_k = U_{(k)} - U_{(k-1)}$ yang berdistribusi identik (dapat ditukar / <em>exchangeable</em>) dengan $E[D_k] = \frac{1}{n+1}$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $E[U_{(k)} - U_{(j)}] = \frac{k-j}{n+1}$ untuk $0 \le j \le k \le n+1$. Secara khusus, rentang seragam memiliki $E[R] = E[U_{(n)} - U_{(1)}] = \frac{n-1}{n+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U(0,10)$ dengan $n=4$: setiap celah rata-rata selebar $10/5 = 2$ satuan, sehingga $E[R] = 3 \times 2 = 6$ satuan (cocok dengan $8 - 2 = 6$). Latihan: hitung $E[U_{(4)} - U_{(2)}]$ untuk $U(0,12)$ dengan $n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Celah-celah $D_k$ identik dalam sebaran tetapi tidak bebas karena jumlahnya terkunci $\sum_{k=1}^{n+1} D_k = 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi dasar intuitif bagi rentang sampel di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap celah $D_k$ berdistribusi eksponensial bebas; itu hanya terjadi dalam limit penskalaan besar.</p>

  <p><strong>Catatan:</strong> Fakta kesetaraan sebaran celah mempermudah perhitungan harapan selisih dua peringkat secara instan.</p>

  </details>

  <details>
  <summary><h3>F. Pemeriksaan lengkap nilai harapan dan varian tabel seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Pemeriksaan lengkap nilai harapan dan varian tabel seragam</em> pada Bab 7: verifikasi $\sum_{k=1}^n \frac{k}{n+1} = \frac{n(n+1)/2}{n+1} = \frac{n}{2}$ serta $\mathrm{Var}(U_{(k)}) =. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5$: jumlah harapan $= (1+2+3+4+5)/6 = 2{,}5 = 5/2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Pemeriksaan lengkap nilai harapan dan varian tabel seragam</em>: Tabel momen lengkap untuk $\mathrm{Uniform}(0,1)$ harus lulus dua uji sekaligus: simetri pasangan $(k, n-k+1)$</li>
    <li>Prosedur kerja Bab 7 (F): Verifikasi $\sum_{k=1}^n \frac{k}{n+1} = \frac{n(n+1)/2}{n+1} = \frac{n}{2}$ serta $\mathrm{Var}(U_{(k)}) =</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Salah menjumlahkan indeks hingga $n-1$ saja sehingga jumlah harapan kurang dari $n/2$); perhatikan batas (Berlaku pada $\mathrm{Uniform}(0,1)$ murni; untuk $\mathrm{Uniform}(a,b)$, jumlah harapan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel momen lengkap untuk $\mathrm{Uniform}(0,1)$ harus lulus dua uji sekaligus: simetri pasangan $(k, n-k+1)$ untuk varian dan konservasi jumlah harapan $\sum_{k=1}^n E[U_{(k)}] = n/2$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi $\sum_{k=1}^n \frac{k}{n+1} = \frac{n(n+1)/2}{n+1} = \frac{n}{2}$ serta $\mathrm{Var}(U_{(k)}) = \mathrm{Var}(U_{(n-k+1)})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5$: jumlah harapan $= (1+2+3+4+5)/6 = 2{,}5 = 5/2$. Pasangan varian: $(1,5) = 0{,}0198$, $(2,4) = 0{,}0317$, tengah $(3) = 0{,}0357$. Latihan: susun tabel serupa untuk $n=6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada $\mathrm{Uniform}(0,1)$ murni; untuk $\mathrm{Uniform}(a,b)$, jumlah harapan menjadi $n(a+b)/2$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan baris acuan seragam pada tabel rangkuman Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan indeks hingga $n-1$ saja sehingga jumlah harapan kurang dari $n/2$.</p>

  <p><strong>Catatan:</strong> Tabel yang sudah terverifikasi ini dapat langsung diskalakan ke sebarang selang $(a,b)$ tanpa mengulang integral.</p>

  </details>

<p><strong>Catatan:</strong> Pada sebaran seragam, variabilitas paling kecil berada di dua tepi dan paling besar tepat di median.</p>

</details>

<details>
<summary><h2>Bab 8: Statistik urutan pada sebaran eksponensial</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengeksploitasi sifat tanpa ingatan untuk menguraikan X_(k) menjadi jumlah celah eksponensial yang saling bebas (representasi Rényi).</p>

  <details>
  <summary><h3>A. Representasi celah eksponensial (Rényi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Representasi celah eksponensial (Rényi)</em> pada Bab 8: tuliskan $X_{(k)} = \sum_{j=1}^k W_j$ dengan $W_j \stackrel{\text{bebas}}{\sim} \mathrm{Exp}((n-j+1)\lambda)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=4$ dan $\lambda = 0{,}5\text{/jam}$: $W_1 \sim \mathrm{Exp}(2{,}0)$, $W_2 \sim.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Representasi celah eksponensial (Rényi)</em>: Misalkan $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$ dan definisikan celah antar</li>
    <li>Prosedur kerja Bab 8 (A): Tuliskan $X_{(k)} = \sum_{j=1}^k W_j$ dengan $W_j \stackrel{\text{bebas}}{\sim} \mathrm{Exp}((n-j+1)\lambda)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira semua celah berdistribusi sama $\mathrm{Exp}(\lambda)$ tanpa mengalikan jumlah unit tersisa); perhatikan batas (Representasi celah saling bebas ini eksklusif bagi keluarga Eksponensial (tidak berlaku untuk)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$ dan definisikan celah antar kegagalan $W_1 = X_{(1)}$ serta $W_j = X_{(j)} - X_{(j-1)}$ untuk $j=2,\dots,n$. Berkat sifat tanpa ingatan, saat kegagalan ke-$(j-1)$ terjadi, tersisa $n-j+1$ komponen yang kembali berumur $\mathrm{Exp}(\lambda)$ bebas, sehingga $W_j \sim \mathrm{Exp}((n-j+1)\lambda)$ saling bebas (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan $X_{(k)} = \sum_{j=1}^k W_j$ dengan $W_j \stackrel{\text{bebas}}{\sim} \mathrm{Exp}((n-j+1)\lambda)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=4$ dan $\lambda = 0{,}5\text{/jam}$: $W_1 \sim \mathrm{Exp}(2{,}0)$, $W_2 \sim \mathrm{Exp}(1{,}5)$, $W_3 \sim \mathrm{Exp}(1{,}0)$, $W_4 \sim \mathrm{Exp}(0{,}5)$. Harapan masing-masing: $0{,}5000;\, 0{,}6667;\, 1{,}0000;\, 2{,}0000$ jam. Latihan: tuliskan laju keempat celah bila $n=5$ dan $\lambda=0{,}2\text{/jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi celah saling bebas ini eksklusif bagi keluarga Eksponensial (tidak berlaku untuk Normal atau Seragam).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat tanpa ingatan (Buku 12) ke struktur penuh statistik urutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua celah berdistribusi sama $\mathrm{Exp}(\lambda)$ tanpa mengalikan jumlah unit tersisa $(n-j+1)$.</p>

  <p><strong>Catatan:</strong> Semakin sedikit komponen yang tersisa hidup, semakin lambat laju terjadinya kegagalan berikutnya, sehingga celah makin panjang.</p>

  </details>

  <details>
  <summary><h3>B. Rumus tertutup harapan dan varian $X_{(k)}$ eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Rumus tertutup harapan dan varian $X_{(k)}$ eksponensial</em> pada Bab 8: untuk nilai maksimum ($k=n$): $E[X_{(n)}] = \frac{H_n}{\lambda}$ dengan bilangan harmonik $H_n = \sum_{m=1}^n. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=4, \lambda=0{,}5\text{/jam}$: $E[X_{(1)}] = 0{,}5000$ ($\mathrm{Var}=0{,}2500$),.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Rumus tertutup harapan dan varian $X_{(k)}$ eksponensial</em>: Karena $W_1,\dots,W_n$ saling bebas, baik harapan maupun varian dapat dijumlahkan langsung: $E[X_{(k)}] =</li>
    <li>Prosedur kerja Bab 8 (B): Untuk nilai maksimum ($k=n$): $E[X_{(n)}] = \frac{H_n}{\lambda}$ dengan bilangan harmonik $H_n = \sum_{m=1}^n</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Salah mengganti $n-j+1$ dengan $j$ sehingga nilai minimum justru terbesar); perhatikan batas (Jangan memakai penjumlahan varian ini bila sebaran asal bukan eksponensial)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $W_1,\dots,W_n$ saling bebas, baik harapan maupun varian dapat dijumlahkan langsung: $E[X_{(k)}] = \frac{1}{\lambda}\sum_{j=1}^k \frac{1}{n-j+1}$ dan $\mathrm{Var}(X_{(k)}) = \frac{1}{\lambda^2}\sum_{j=1}^k \frac{1}{(n-j+1)^2}$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk nilai maksimum ($k=n$): $E[X_{(n)}] = \frac{H_n}{\lambda}$ dengan bilangan harmonik $H_n = \sum_{m=1}^n \frac{1}{m}$, dan $\mathrm{Var}(X_{(n)}) = \frac{1}{\lambda^2}\sum_{m=1}^n \frac{1}{m^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=4, \lambda=0{,}5\text{/jam}$: $E[X_{(1)}] = 0{,}5000$ ($\mathrm{Var}=0{,}2500$), $E[X_{(2)}] = 1{,}1667$ ($\mathrm{Var}=0{,}6944$), $E[X_{(3)}] = 2{,}1667$ ($\mathrm{Var}=1{,}6944$), $E[X_{(4)}] = 4{,}1667$ ($\mathrm{Var}=5{,}6944$). Cek jumlah harapan: $8{,}0001 \approx 4 \cdot 2 = 8$. Latihan: hitung $E[X_{(3)}]$ untuk $n=3, \lambda=0{,}1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai penjumlahan varian ini bila sebaran asal bukan eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada studi kasus waktu tunggu layanan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengganti $n-j+1$ dengan $j$ sehingga nilai minimum justru terbesar.</p>

  <p><strong>Catatan:</strong> Perhatikan betapa varian maksimum ($5{,}6944$) hampir $23$ kali lipat varian minimum ($0{,}2500$) pada $n=4$!</p>

  </details>

  <details>
  <summary><h3>C. Menguji peluang urutan pada dua nilai eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menguji peluang urutan pada dua nilai eksponensial</em> pada Bab 8: gunakan representasi rentang eksponensial: $R = X_{(n)} - X_{(1)} = \sum_{j=2}^n W_j \stackrel{d}{=}. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=4, \lambda=0{,}5$: $E[R] = E[X_{(4)}] - E[X_{(1)}] = 4{,}1667 - 0{,}5000 = 3{,}6667 =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menguji peluang urutan pada dua nilai eksponensial</em>: Sifat tanpa ingatan juga memberikan hasil ringkas bahwa jika $X_{(1)}$ sudah gagal, sisa umur $X_{(n)} - X_{(1)}$</li>
    <li>Prosedur kerja Bab 8 (C): Gunakan representasi rentang eksponensial: $R = X_{(n)} - X_{(1)} = \sum_{j=2}^n W_j \stackrel{d}{=}</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengurangkan varian: menulis $\mathrm{Var}(R) = \mathrm{Var}(X_{(n)}) - \mathrm{Var}(X_{(1)})$ boleh di); perhatikan batas (Hanya berlaku bila seluruh komponen memiliki laju $\lambda$ sama (identik))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat tanpa ingatan juga memberikan hasil ringkas bahwa jika $X_{(1)}$ sudah gagal, sisa umur $X_{(n)} - X_{(1)}$ saling bebas dari $X_{(1)}$ dan berdistribusi seperti maksimum dari $n-1$ komponen eksponensial baru (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan representasi rentang eksponensial: $R = X_{(n)} - X_{(1)} = \sum_{j=2}^n W_j \stackrel{d}{=} \max(Y_1,\dots,Y_{n-1})$ dengan $Y_i \stackrel{\text{i.i.d.}}{\sim} \mathrm{Exp}(\lambda)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=4, \lambda=0{,}5$: $E[R] = E[X_{(4)}] - E[X_{(1)}] = 4{,}1667 - 0{,}5000 = 3{,}6667 = \frac{1}{0{,}5}(1 + \frac{1}{2} + \frac{1}{3}) = 2(11/6)$. Latihan: hitung $\mathrm{Var}(R)$ untuk $n=4, \lambda=0{,}5$ (hasil $5{,}4444$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila seluruh komponen memiliki laju $\lambda$ sama (identik).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan jalan pintas luar biasa untuk Bab 9 (rentang eksponensial).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan varian: menulis $\mathrm{Var}(R) = \mathrm{Var}(X_{(n)}) - \mathrm{Var}(X_{(1)})$ boleh di sini <em>hanya</em> karena $X_{(1)}$ dan $R$ bebas pada eksponensial!</p>

  <p><strong>Catatan:</strong> Kebebasan antara $X_{(1)}$ dan $X_{(n)}-X_{(1)}$ adalah keajaiban unik keluarga Eksponensial.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung CDF dan densitas langsung $X_{(k)}$ eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menghitung CDF dan densitas langsung $X_{(k)}$ eksponensial</em> pada Bab 8: cek khusus $k=1$: $f_{X_{(1)}}(x) = n\lambda e^{-n\lambda x}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3, \lambda=0{,}1$: $F_{X_{(3)}}(10) = (1-e^{-1})^3 = 0{,}2526$, dan $E[X_{(3)}] =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menghitung CDF dan densitas langsung $X_{(k)}$ eksponensial</em>: Dengan $F(x) = 1 - e^{-\lambda x}$ dan $f(x) = \lambda e^{-\lambda x}$, rumus Bab 5 memberi $f_{X_{(k)}}(x) =</li>
    <li>Prosedur kerja Bab 8 (D): Cek khusus $k=1$: $f_{X_{(1)}}(x) = n\lambda e^{-n\lambda x}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Salah menggabungkan pangkat eksponensial sehingga tertulis $e^{-n\lambda x}$ tanpa mengurangkan $k-1$); perhatikan batas (Domain selalu $x \gt 0$ (atau $x \ge 0$); untuk $x \lt 0$ densitas tepat $0$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $F(x) = 1 - e^{-\lambda x}$ dan $f(x) = \lambda e^{-\lambda x}$, rumus Bab 5 memberi $f_{X_{(k)}}(x) = \frac{n!}{(k-1)!(n-k)!}(1 - e^{-\lambda x})^{k-1} \lambda e^{-(n-k+1)\lambda x}$ untuk $x \gt 0$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek khusus $k=1$: $f_{X_{(1)}}(x) = n\lambda e^{-n\lambda x}$. Cek khusus $k=n$: $F_{X_{(n)}}(x) = (1 - e^{-\lambda x})^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3, \lambda=0{,}1$: $F_{X_{(3)}}(10) = (1-e^{-1})^3 = 0{,}2526$, dan $E[X_{(3)}] = 10(1 + \frac{1}{2} + \frac{1}{3}) = 18{,}3333$ jam. Latihan: tuliskan $f_{X_{(2)}}(x)$ untuk $n=3, \lambda=0{,}1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Domain selalu $x \gt 0$ (atau $x \ge 0$); untuk $x \lt 0$ densitas tepat $0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan metode celah Rényi dan rumus umum Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menggabungkan pangkat eksponensial sehingga tertulis $e^{-n\lambda x}$ tanpa mengurangkan $k-1$.</p>

  <p><strong>Catatan:</strong> Faktor eksponensial $(n-k+1)\lambda x$ muncul karena terdapat $n-k+1$ komponen yang masih hidup pada titik $x$.</p>

  </details>

  <details>
  <summary><h3>E. Audit pertumbuhan logaritmik waktu maksimum eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Audit pertumbuhan logaritmik waktu maksimum eksponensial</em> pada Bab 8: hitung kenaikan tambahan $\Delta E_n = E[X_{(n)}] - E[X_{(n-1)}] = \frac{1}{n\lambda}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $\lambda = 1$ (rata-rata $1$ satuan): $E[X_{(1)}] = 1{,}00$, $E[X_{(2)}] = 1{,}50$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Audit pertumbuhan logaritmik waktu maksimum eksponensial</em>: Pada sistem paralel eksponensial, harapan maksimum $E[X_{(n)}] = H_n / \lambda$ tumbuh sangat lambat (secara</li>
    <li>Prosedur kerja Bab 8 (E): Hitung kenaikan tambahan $\Delta E_n = E[X_{(n)}] - E[X_{(n-1)}] = \frac{1}{n\lambda}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menduga menambah 5 komponen paralel akan melipatlimakan umur rata-rata sistem); perhatikan batas (Tidak mencakup optimasi biaya per komponen; hanya menyatakan sifat matematis pertumbuhan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem paralel eksponensial, harapan maksimum $E[X_{(n)}] = H_n / \lambda$ tumbuh sangat lambat (secara logaritmik) saat jumlah komponen $n$ diperbanyak, sehingga penambahan unit cadangan menunjukkan hasil yang kian menurun (<em>diminishing returns</em>) (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kenaikan tambahan $\Delta E_n = E[X_{(n)}] - E[X_{(n-1)}] = \frac{1}{n\lambda}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\lambda = 1$ (rata-rata $1$ satuan): $E[X_{(1)}] = 1{,}00$, $E[X_{(2)}] = 1{,}50$ ($+0{,}50$), $E[X_{(3)}] = 1{,}83$ ($+0{,}33$), $E[X_{(4)}] = 2{,}08$ ($+0{,}25$), $E[X_{(5)}] = 2{,}28$ ($+0{,}20$). Latihan: berapa tambahan umur rata-rata saat menambah komponen ke-10?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi biaya per komponen; hanya menyatakan sifat matematis pertumbuhan harapan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi perspektif desain penting untuk studi kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menduga menambah 5 komponen paralel akan melipatlimakan umur rata-rata sistem.</p>

  <p><strong>Catatan:</strong> Untuk menggandakan umur rata-rata sistem paralel eksponensial dari $n=1$ ke $E \approx 2$, dibutuhkan $n=4$ komponen identik!</p>

  </details>

<p><strong>Catatan:</strong> Representasi celah saling bebas hanya berlaku bagi keluarga eksponensial dan memangkas beban integrasi secara drastis.</p>

</details>

<details>
<summary><h2>Bab 9: Rentang contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini memfokuskan analisis pada selisih ekstrem R = X_(n) - X_(1) untuk sebaran seragam dan eksponensial beserta evaluasi batasnya.</p>

  <details>
  <summary><h3>A. Definisi rentang contoh $R = X_{(n)} - X_{(1)}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Definisi rentang contoh $R = X_{(n)} - X_{(1)}$</em> pada Bab 9: dengan densitas bersama $(X_{(1)}, X_{(n)})$ (dijabarkan lebih lanjut di Bab 11), CDF rentang adalah $F_R(r) =. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada sampel empat skor waktu $(4{,}2;\, 1{,}8;\, 3{,}5;\, 2{,}1)$ jam, $R = 4{,}2 - 1{,}8 =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Definisi rentang contoh $R = X_{(n)} - X_{(1)}$</em>: Rentang contoh (sample range) didefinisikan sebagai $R = X_{(n)} - X_{(1)} \ge 0$</li>
    <li>Prosedur kerja Bab 9 (A): Dengan densitas bersama $(X_{(1)}, X_{(n)})$ (dijabarkan lebih lanjut di Bab 11), CDF rentang adalah $F_R(r) =</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan $R = |X_n - X_1|$ (selisih titik terakhir dan pertama) alih-alih nilai terurut ekstrem); perhatikan batas (Fokus pada sebaran teoretis $R$ dari sampel kontinu; penggunaan peta kendali $R$-chart berada)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang contoh (<em>sample range</em>) didefinisikan sebagai $R = X_{(n)} - X_{(1)} \ge 0$. Nilainya mengukur lebar penuh daerah yang ditempati sampel dari pengamatan terkecil sampai terbesar (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan densitas bersama $(X_{(1)}, X_{(n)})$ (dijabarkan lebih lanjut di Bab 11), CDF rentang adalah $F_R(r) = n\int_{-\infty}^{\infty} [F(x+r) - F(x)]^{n-1} f(x)\,dx$ untuk $r \ge 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel empat skor waktu $(4{,}2;\, 1{,}8;\, 3{,}5;\, 2{,}1)$ jam, $R = 4{,}2 - 1{,}8 = 2{,}4$ jam. Latihan: tentukan apakah menambah satu nilai baru $3{,}0$ mengubah $R$ (tidak) atau nilai $5{,}0$ mengubah $R$ (ya, menjadi $3{,}2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sebaran teoretis $R$ dari sampel kontinu; penggunaan peta kendali $R$-chart berada di cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan nilai minimum (Bab 2) dan maksimum (Bab 3) menjadi satu statistik sebaran.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $R = |X_n - X_1|$ (selisih titik terakhir dan pertama) alih-alih nilai terurut ekstrem.</p>

  <p><strong>Catatan:</strong> Rentang contoh sangat peka terhadap satu nilai pencilan di salah satu ujung sampel.</p>

  </details>

  <details>
  <summary><h3>B. Rumus tertutup rentang pada $\mathrm{Uniform}(0,1)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Rumus tertutup rentang pada $\mathrm{Uniform}(0,1)$</em> pada Bab 9: perhatikan bahwa $R \sim \mathrm{Beta}(n-1, 2)$! Oleh sebab itu $E[R] = \frac{n-1}{n+1}$ dan $\mathrm{Var}(R) =. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3$: $P(R \le 0{,}5) = 3(0{,}25) - 2(0{,}125) = 0{,}5000$, $\mathrm{Var}(R) = 4/80 =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Rumus tertutup rentang pada $\mathrm{Uniform}(0,1)$</em>: Untuk $U_1,\dots,U_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$, rentang $R = U_{(n)} - U_{(1)}$</li>
    <li>Prosedur kerja Bab 9 (B): Perhatikan bahwa $R \sim \mathrm{Beta}(n-1, 2)$! Oleh sebab itu $E[R] = \frac{n-1}{n+1}$ dan $\mathrm{Var}(R) =</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menghitung $\mathrm{Var}(R) = \mathrm{Var}(U_{(n)}) + \mathrm{Var}(U_{(1)})$ dan melupakan suku); perhatikan batas (Untuk $\mathrm{Uniform}(a,b)$, kalikan $R$ dengan $(b-a)$ dan varian dengan $(b-a)^2$; nilai)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $U_1,\dots,U_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$, rentang $R = U_{(n)} - U_{(1)}$ memiliki densitas $f_R(r) = n(n-1) r^{n-2}(1-r)$ dan CDF $F_R(r) = n r^{n-1} - (n-1)r^n$ untuk $0 \le r \le 1$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa $R \sim \mathrm{Beta}(n-1, 2)$! Oleh sebab itu $E[R] = \frac{n-1}{n+1}$ dan $\mathrm{Var}(R) = \frac{2(n-1)}{(n+1)^2(n+2)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3$: $P(R \le 0{,}5) = 3(0{,}25) - 2(0{,}125) = 0{,}5000$, $\mathrm{Var}(R) = 4/80 = 0{,}0500$. Untuk $n=4$: $P(R \le 0{,}5) = 4(0{,}125) - 3(0{,}0625) = 0{,}3125$, $P(R \le 0{,}8) = 0{,}8192$, $\mathrm{Var}(R) = 6/150 = 0{,}0400$. Latihan: hitung $P(R \gt 0{,}6)$ untuk $n=5$ (hasil $0{,}6630$).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk $\mathrm{Uniform}(a,b)$, kalikan $R$ dengan $(b-a)$ dan varian dengan $(b-a)^2$; nilai $a$ tidak memengaruhi rentang.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi hasil celah $E[R]$ yang ditemukan pada Bab 7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $\mathrm{Var}(R) = \mathrm{Var}(U_{(n)}) + \mathrm{Var}(U_{(1)})$ dan melupakan suku $-2\mathrm{Cov}(U_{(1)}, U_{(n)})$.</p>

  <p><strong>Catatan:</strong> Untuk $U(0,1)$ dengan $n=5$, $\mathrm{Var}(R) = 2/63 \approx 0{,}0317$, lebih kecil daripada $\mathrm{Var}(U_{(1)}) + \mathrm{Var}(U_{(5)}) = 5/126 \approx 0{,}0397$ karena kovariansinya positif ($+1/252$).</p>

  </details>

  <details>
  <summary><h3>C. Rentang pada sebaran eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Rentang pada sebaran eksponensial</em> pada Bab 9: harapan: $E[R] = \frac{H_{n-1}}{\lambda}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=4, \lambda=0{,}5\text{/jam}$: $F_R(r) = (1 - e^{-0{,}5r})^3$, sehingga $P(R \le 2) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Rentang pada sebaran eksponensial</em>: Pada $\mathrm{Exp}(\lambda)$, karena $R = X_{(n)} - X_{(1)}$ berdistribusi identik dengan maksimum dari $n-1$</li>
    <li>Prosedur kerja Bab 9 (C): Harapan: $E[R] = \frac{H_{n-1}}{\lambda}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Memakai pangkat $n$ alih-alih $n-1$ pada $(1 - e^{-\lambda r})^{n-1}$); perhatikan batas (Sifat 'pindah ke $n-1$' ini khusus bagi sebaran eksponensial)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathrm{Exp}(\lambda)$, karena $R = X_{(n)} - X_{(1)}$ berdistribusi identik dengan maksimum dari $n-1$ peubah eksponensial bebas, diperoleh $F_R(r) = (1 - e^{-\lambda r})^{n-1}$ untuk $r \ge 0$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Harapan: $E[R] = \frac{H_{n-1}}{\lambda}$. Varian: $\mathrm{Var}(R) = \frac{1}{\lambda^2}\sum_{m=1}^{n-1}\frac{1}{m^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=4, \lambda=0{,}5\text{/jam}$: $F_R(r) = (1 - e^{-0{,}5r})^3$, sehingga $P(R \le 2) = (1 - e^{-1})^3 = 0{,}2526$, $E[R] = 2(1+\frac{1}{2}+\frac{1}{3}) = 3{,}6667$ jam, dan $\mathrm{Var}(R) = 4(1 + \frac{1}{4} + \frac{1}{9}) = 5{,}4444$. Latihan: hitung $P(R \gt 4)$ untuk $n=3, \lambda=0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat 'pindah ke $n-1$' ini khusus bagi sebaran eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas hasil Bab 8.C ke CDF dan peluang rentang penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pangkat $n$ alih-alih $n-1$ pada $(1 - e^{-\lambda r})^{n-1}$.</p>

  <p><strong>Catatan:</strong> Cek khusus $n=2$: $F_R(r) = 1 - e^{-\lambda r}$, berarti $|X_1 - X_2| \sim \mathrm{Exp}(\lambda)$!</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi integral dan batas ekstrem rentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Verifikasi integral dan batas ekstrem rentang</em> pada Bab 9: periksa turunan $f_R(r) = F_R'(r) \ge 0$ serta hitung $\int f_R(r)\,dr = 1$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $U(0,1)$ dengan $n=5$: $F_R(0)=0$, $F_R(1)=5-4=1$, $f_R(r)=20r^3(1-r) \ge 0$, dan $E[R].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Verifikasi integral dan batas ekstrem rentang</em>: Setiap CDF rentang kontinu wajib memenuhi $F_R(0)=0$, $F_R(\text{lebar maksimum})=1$, dan tidak turun</li>
    <li>Prosedur kerja Bab 9 (D): Periksa turunan $f_R(r) = F_R'(r) \ge 0$ serta hitung $\int f_R(r)\,dr = 1$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengabaikan kondisi $r \ge 0$ saat menuliskan daerah dukung densitas rentang); perhatikan batas (Pada sebaran tak terbatas seperti Eksponensial atau Normal, $E[R]$ tumbuh tak terbatas saat $n)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap CDF rentang kontinu wajib memenuhi $F_R(0)=0$, $F_R(\text{lebar maksimum})=1$, dan tidak turun. Pada sebaran berdukungan terbatas $[a,b]$, $R$ memusat mendekati $b-a$ saat $n \to \infty$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa turunan $f_R(r) = F_R'(r) \ge 0$ serta hitung $\int f_R(r)\,dr = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U(0,1)$ dengan $n=5$: $F_R(0)=0$, $F_R(1)=5-4=1$, $f_R(r)=20r^3(1-r) \ge 0$, dan $E[R] = 4/6 = 0{,}6667$ ($\mathrm{SD} = 0{,}1782$). Latihan: bandingkan $E[R]$ dan $\mathrm{SD}(R)$ untuk $n=2, 3, 4, 5$ dan amati penurunan $\mathrm{SD}(R)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada sebaran tak terbatas seperti Eksponensial atau Normal, $E[R]$ tumbuh tak terbatas saat $n \to \infty$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan metrik perbandingan variabilitas untuk tabel Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi $r \ge 0$ saat menuliskan daerah dukung densitas rentang.</p>

  <p><strong>Catatan:</strong> Nilai rentang tidak pernah negatif; bila perhitungan memberi $P(R \lt 0) \gt 0$, pasti ada galat urutan pengurangan.</p>

  </details>

  <details>
  <summary><h3>E. Memilih parameter $n$ agar rentang sampel cukup lebar atau sempit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Memilih parameter $n$ agar rentang sampel cukup lebar atau sempit</em> pada Bab 9: selesaikan ketaksamaan $1 - F_R(r_0) \ge 1 - \alpha$ secara coba-uji nilai bilangan bulat $n = 2, 3, 4, \dots$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk cakupan $r_0 = 0{,}6$ pada $\mathrm{Uniform}(0,1)$: $n=3 \implies P(R \gt 0{,}6) = 1 -.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Memilih parameter $n$ agar rentang sampel cukup lebar atau sempit</em>: Pada pengendalian cakupan selang (misal sensor ditempatkan acak di sepanjang koridor), kita sering perlu</li>
    <li>Prosedur kerja Bab 9 (E): Selesaikan ketaksamaan $1 - F_R(r_0) \ge 1 - \alpha$ secara coba-uji nilai bilangan bulat $n = 2, 3, 4, \dots$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menaksir $n$ hanya dari rata-rata $E[R] \ge r_0$; untuk $n=4$, $E[R]=0{,}6$ tetapi peluang $R \gt 0{,}6$); perhatikan batas (Model mengandaikan penempatan titik seragam dan saling bebas tanpa aturan jarak minimum)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengendalian cakupan selang (misal sensor ditempatkan acak di sepanjang koridor), kita sering perlu menentukan $n$ agar peluang $R$ melampaui ambang cakupan minimal $r_0$ cukup tinggi (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan ketaksamaan $1 - F_R(r_0) \ge 1 - \alpha$ secara coba-uji nilai bilangan bulat $n = 2, 3, 4, \dots$ karena persamaan tidak dapat diselesaikan secara aljabar eksplisit untuk $n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk cakupan $r_0 = 0{,}6$ pada $\mathrm{Uniform}(0,1)$: $n=3 \implies P(R \gt 0{,}6) = 1 - [3(0{,}36)-2(0{,}216)] = 0{,}3520$; $n=4 \implies 1 - [4(0{,}216)-3(0{,}1296)] = 0{,}5248$; $n=5 \implies 0{,}6630$. Butuh minimal $n=5$ agar peluang cakupan di atas $60\%$. Latihan: cari $n$ terkecil untuk $P(R \gt 0{,}8) \ge 0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model mengandaikan penempatan titik seragam dan saling bebas tanpa aturan jarak minimum.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh aplikasi praktis rentang pada masalah cakupan geometris satu dimensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaksir $n$ hanya dari rata-rata $E[R] \ge r_0$; untuk $n=4$, $E[R]=0{,}6$ tetapi peluang $R \gt 0{,}6$ hanya $52{,}5\%$.</p>

  <p><strong>Catatan:</strong> Karena sebaran $R$ untuk $n$ kecil sedikit miring kiri, ambang median berbeda dari rata-ratanya.</p>

  </details>

<p><strong>Catatan:</strong> Perhatikan perbedaan tajam antara pengurangan dua varian dan varian selisih dua peubah yang berkorelasi.</p>

</details>

<details>
<summary><h2>Bab 10: Median contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas sebaran teoretis median contoh M_n untuk ukuran sampel ganjil dan prinsip rata-rata tengah untuk ukuran genap, termasuk bias pada sebaran miring.</p>

  <details>
  <summary><h3>A. Definisi median contoh untuk $n$ ganjil dan genap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Definisi median contoh untuk $n$ ganjil dan genap</em> pada Bab 10: identifikasi paritas $n$: bila ganjil, pakai langsung rumus Bab 4–5 dengan $k=m+1$; bila genap, diperlukan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5$, median adalah $X_{(3)}$ dengan $f_{X_{(3)}}(x) = 30[F(x)]^2[1-F(x)]^2 f(x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Definisi median contoh untuk $n$ ganjil dan genap</em>: Untuk sampel terurut berukuran ganjil $n=2m+1$, median contoh adalah nilai tunggal tengah $M_n = X_{(m+1)}$</li>
    <li>Prosedur kerja Bab 10 (A): Identifikasi paritas $n$: bila ganjil, pakai langsung rumus Bab 4–5 dengan $k=m+1$; bila genap, diperlukan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Memilih $X_{(n/2)}$ saja sebagai median contoh pada $n$ genap); perhatikan batas (Fokus utama adalah sebaran teoretis $M_n$ pada $n$ ganjil dan prinsip rata-rata tengah pada)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel terurut berukuran ganjil $n=2m+1$, median contoh adalah nilai tunggal tengah $M_n = X_{(m+1)}$. Untuk ukuran genap $n=2m$, median contoh didefinisikan sebagai rata-rata dua nilai tengah $M_n = \frac{1}{2}(X_{(m)} + X_{(m+1)})$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi paritas $n$: bila ganjil, pakai langsung rumus Bab 4–5 dengan $k=m+1$; bila genap, diperlukan densitas bersama $(X_{(m)}, X_{(m+1)})$ dari Bab 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5$, median adalah $X_{(3)}$ dengan $f_{X_{(3)}}(x) = 30[F(x)]^2[1-F(x)]^2 f(x)$. Pada sampel $(12, 15, 18, 22, 30)$, $M_5 = 18$. Untuk sampel genap $(12, 15, 18, 22)$, $M_4 = (15+18)/2 = 16{,}5$. Latihan: identifikasi peringkat pembentuk median untuk $n=7$ dan $n=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus utama adalah sebaran teoretis $M_n$ pada $n$ ganjil dan prinsip rata-rata tengah pada $n$ genap.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai hasil Bab 4–5 untuk $n$ ganjil dan menjembatani ke densitas bersama Bab 11 untuk $n$ genap.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $X_{(n/2)}$ saja sebagai median contoh pada $n$ genap.</p>

  <p><strong>Catatan:</strong> Pada $n=2m+1$, jumlah pengamatan di kiri $M_n$ tepat sama dengan di kanan, yaitu $m$ pengamatan.</p>

  </details>

  <details>
  <summary><h3>B. Median sampel pada $\mathrm{Uniform}(0,1)$ ukuran $n=3$ dan $n=5$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Median sampel pada $\mathrm{Uniform}(0,1)$ ukuran $n=3$ dan $n=5$</em> pada Bab 10: harapan: $E[M_n] = 0{,}5$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3$ ($m=1$): $\mathrm{Var}(M_3) = 1/20 = 0{,}0500$, $P(M_3 \le 0{,}3) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Median sampel pada $\mathrm{Uniform}(0,1)$ ukuran $n=3$ dan $n=5$</em>: Untuk $n=2m+1$ pengamatan $\mathrm{Uniform}(0,1)$, median $M_n = U_{(m+1)}$ berdistribusi $\mathrm{Beta}(m+1,</li>
    <li>Prosedur kerja Bab 10 (B): Harapan: $E[M_n] = 0{,}5$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira median selalu memiliki varian lebih kecil dari rata-rata sampel pada sebaran seragam); perhatikan batas (Rumus $\frac{1}{4(n+2)}$ hanya berlaku untuk $\mathrm{Uniform}(0,1)$ dan $n$ ganjil)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=2m+1$ pengamatan $\mathrm{Uniform}(0,1)$, median $M_n = U_{(m+1)}$ berdistribusi $\mathrm{Beta}(m+1, m+1)$ yang simetris terhadap $0{,}5$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Harapan: $E[M_n] = 0{,}5$. Varian: $\mathrm{Var}(M_n) = \frac{(m+1)^2}{(2m+2)^2(2m+3)} = \frac{1}{4(n+2)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3$ ($m=1$): $\mathrm{Var}(M_3) = 1/20 = 0{,}0500$, $P(M_3 \le 0{,}3) = 3(0{,}09)-2(0{,}027) = 0{,}2160$, $P(0{,}2 \le M_3 \le 0{,}8) = 0{,}7920$. Untuk $n=5$ ($m=2$): $\mathrm{Var}(M_5) = 1/28 \approx 0{,}0357$. Latihan: bandingkan $\mathrm{Var}(M_3)$ dengan $\mathrm{Var}(\bar{U}_3) = 1/36 \approx 0{,}0278$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus $\frac{1}{4(n+2)}$ hanya berlaku untuk $\mathrm{Uniform}(0,1)$ dan $n$ ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 7 langsung dengan efisiensi relatif median terhadap rata-rata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira median selalu memiliki varian lebih kecil dari rata-rata sampel pada sebaran seragam.</p>

  <p><strong>Catatan:</strong> Pada sebaran seragam (berekor tipis), rata-rata sampel jauh lebih efisien daripada median.</p>

  </details>

  <details>
  <summary><h3>C. Median sampel pada sebaran eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Median sampel pada sebaran eksponensial</em> pada Bab 10: untuk $n=2m+1$ dan $\mathrm{Exp}(\lambda)$: $E[M_n] = \frac{1}{\lambda}\sum_{j=1}^{m+1}\frac{1}{n-j+1}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $\mathrm{Exp}(1)$ ($\tilde{\mu} = \ln 2 \approx 0{,}6931$): untuk $n=3$, $E[M_3] =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Median sampel pada sebaran eksponensial</em>: Median populasi $\mathrm{Exp}(\lambda)$ adalah $\tilde{\mu} = \frac{\ln 2}{\lambda}$, sedangkan harapan median</li>
    <li>Prosedur kerja Bab 10 (C): Untuk $n=2m+1$ dan $\mathrm{Exp}(\lambda)$: $E[M_n] = \frac{1}{\lambda}\sum_{j=1}^{m+1}\frac{1}{n-j+1}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menyamakan $E[M_n]$ dengan $\tilde{\mu} = \ln 2/\lambda$ untuk sampel kecil); perhatikan batas (Tidak membahas uji hipotesis median nonparametrik (ranah Statistika))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Median populasi $\mathrm{Exp}(\lambda)$ adalah $\tilde{\mu} = \frac{\ln 2}{\lambda}$, sedangkan harapan median sampel $E[M_n]$ dihitung dari jumlah celah Rényi Bab 8 (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n=2m+1$ dan $\mathrm{Exp}(\lambda)$: $E[M_n] = \frac{1}{\lambda}\sum_{j=1}^{m+1}\frac{1}{n-j+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Exp}(1)$ ($\tilde{\mu} = \ln 2 \approx 0{,}6931$): untuk $n=3$, $E[M_3] = \frac{1}{3} + \frac{1}{2} = 0{,}8333$ (bias $+0{,}1402$). Untuk $n=5$, $E[M_5] = \frac{1}{5} + \frac{1}{4} + \frac{1}{3} = 0{,}7833$ (bias mengecil ke $+0{,}0902$). Latihan: hitung $E[M_7]$ untuk $\mathrm{Exp}(1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis median nonparametrik (ranah Statistika).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung rumus celah Bab 8.B pada peringkat tengah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan $E[M_n]$ dengan $\tilde{\mu} = \ln 2/\lambda$ untuk sampel kecil.</p>

  <p><strong>Catatan:</strong> Bias positif $E[M_n] - \tilde{\mu}$ mengecil menuju $0$ ketika ukuran sampel $n$ membesar.</p>

  </details>

  <details>
  <summary><h3>D. Ketahanan median terhadap satu pengamatan ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Ketahanan median terhadap satu pengamatan ekstrem</em> pada Bab 10: tulis batas perubahan maksimum: mengganti satu nilai pada $n=2m+1 \ge 3$ hanya dapat menggeser $M_n$ paling jauh. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada sampel $n=5$: $(10, 12, 14, 15, 16)$ memiliki $\bar{X}=13{,}4$ dan $M_5=14$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Ketahanan median terhadap satu pengamatan ekstrem</em>: Jika satu pengamatan digeser menuju tak hingga, rata-rata sampel $\bar{X}_n$ ikut menuju tak hingga, sedangkan</li>
    <li>Prosedur kerja Bab 10 (D): Tulis batas perubahan maksimum: mengganti satu nilai pada $n=2m+1 \ge 3$ hanya dapat menggeser $M_n$ paling jauh</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira median sama sekali tidak pernah berubah saat satu nilai pencilan ditambahkan; nilai $M_n$ tetap); perhatikan batas (Hanya membandingkan sifat aljabar sensitivitas titik (breakdown point intuitif), bukan teori)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu pengamatan digeser menuju tak hingga, rata-rata sampel $\bar{X}_n$ ikut menuju tak hingga, sedangkan median $M_n$ ($n \ge 3$) tetap terkunci di antara peringkat tetangganya (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis batas perubahan maksimum: mengganti satu nilai pada $n=2m+1 \ge 3$ hanya dapat menggeser $M_n$ paling jauh ke $X_{(m)}$ atau $X_{(m+2)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel $n=5$: $(10, 12, 14, 15, 16)$ memiliki $\bar{X}=13{,}4$ dan $M_5=14$. Jika $16$ rusak menjadi $1000$, $\bar{X}$ melonjak ke $210{,}2$, sementara $M_5$ tetap $14$. Latihan: periksa perubahan $M_5$ jika $10$ diganti $1000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan sifat aljabar sensitivitas titik (<em>breakdown point</em> intuitif), bukan teori estimasi robust lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembahasan nilai ekstrem Bab 2–3 dan rentang Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira median sama sekali tidak pernah berubah saat satu nilai pencilan ditambahkan; nilai $M_n$ tetap dapat bergeser satu peringkat.</p>

  <p><strong>Catatan:</strong> Keunggulan ketahanan membuat median menjadi pilihan utama pada data berisiko galat pencatatan.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa peluang median berada di sekitar titik pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Memeriksa peluang median berada di sekitar titik pusat</em> pada Bab 10: hitung $p = F(\mu + \delta)$, lalu evaluasi $F_{M_n}(\mu + \delta) = P(\mathrm{Bin}(n, p) \ge m+1)$ dan kalikan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ dengan $n=5$ dan $\delta = 0{,}1$ ($p=0{,}6$): $F_{M_5}(0{,}6) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Memeriksa peluang median berada di sekitar titik pusat</em>: Untuk sebaran kontinu simetris terhadap $\mu$, peluang $P(\mu - \delta \le M_n \le \mu + \delta) = F_{M_n}(\mu +</li>
    <li>Prosedur kerja Bab 10 (E): Hitung $p = F(\mu + \delta)$, lalu evaluasi $F_{M_n}(\mu + \delta) = P(\mathrm{Bin}(n, p) \ge m+1)$ dan kalikan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa mengurangkan $1$ sesudah mengalikan $F_{M_n}(\mu+\delta)$ dengan $2$); perhatikan batas (Rumus $2F_{M_n}(\mu+\delta)-1$ hanya sah bila sebaran asal simetris di sekitar $\mu$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebaran kontinu simetris terhadap $\mu$, peluang $P(\mu - \delta \le M_n \le \mu + \delta) = F_{M_n}(\mu + \delta) - F_{M_n}(\mu - \delta) = 2F_{M_n}(\mu + \delta) - 1$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $p = F(\mu + \delta)$, lalu evaluasi $F_{M_n}(\mu + \delta) = P(\mathrm{Bin}(n, p) \ge m+1)$ dan kalikan dengan $2$ lalu kurangi $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ dengan $n=5$ dan $\delta = 0{,}1$ ($p=0{,}6$): $F_{M_5}(0{,}6) = P(\mathrm{Bin}(5;0{,}6) \ge 3) = 0{,}6826$, sehingga $P(0{,}4 \le M_5 \le 0{,}6) = 2(0{,}6826) - 1 = 0{,}3651$. Latihan: ulangi untuk $\delta=0{,}2$ ($p=0{,}7$).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus $2F_{M_n}(\mu+\delta)-1$ hanya sah bila sebaran asal simetris di sekitar $\mu$.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai reduksi Binomial dari Bab 4.A untuk menghitung presisi median.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $1$ sesudah mengalikan $F_{M_n}(\mu+\delta)$ dengan $2$.</p>

  <p><strong>Catatan:</strong> Uji kewajaran: saat $\delta = 0$ ($p=0{,}5$), $F_{M_n}(\mu)=0{,}5$, sehingga $2(0{,}5)-1 = 0$.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi simetri dan normalisasi densitas median</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Verifikasi simetri dan normalisasi densitas median</em> pada Bab 10: evaluasi $F_{M_n}(\tilde{\mu})$ pada setiap model sebagai uji bebas-kesalahan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $\mathrm{Exp}(\lambda)$ di $x=\ln 2/\lambda$ ($F(x)=0{,}5$) dengan $n=3$:.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Verifikasi simetri dan normalisasi densitas median</em>: Untuk sebaran kontinu dengan median populasi $\tilde{\mu}$ ($F(\tilde{\mu}) = 0{,}5$) dan sampel ganjil $n=2m+1$,</li>
    <li>Prosedur kerja Bab 10 (F): Evaluasi $F_{M_n}(\tilde{\mu})$ pada setiap model sebagai uji bebas-kesalahan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira $E[M_n] = \tilde{\mu}$ hanya karena $F_{M_n}(\tilde{\mu}) = 0{,}5$; median dan harapan tetap); perhatikan batas (Identitas tepat $0{,}5$ berlaku untuk $n$ ganjil; pada $n$ genap, $M_n$ dapat meleset sedikit)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebaran kontinu dengan median populasi $\tilde{\mu}$ ($F(\tilde{\mu}) = 0{,}5$) dan sampel ganjil $n=2m+1$, selalu berlaku $F_{M_n}(\tilde{\mu}) = P(\mathrm{Bin}(2m+1; 0{,}5) \ge m+1) = 0{,}5$ tanpa memandang kemencengan distribusi induk (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $F_{M_n}(\tilde{\mu})$ pada setiap model sebagai uji bebas-kesalahan. Hasilnya harus tepat $0{,}5000$ bahkan untuk sebaran miring seperti Eksponensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\mathrm{Exp}(\lambda)$ di $x=\ln 2/\lambda$ ($F(x)=0{,}5$) dengan $n=3$: $P(\mathrm{Bin}(3;0{,}5) \ge 2) = \frac{3+1}{8} = 0{,}5000$. Latihan: buktikan pula bahwa untuk $n=5$, $P(\mathrm{Bin}(5;0{,}5) \ge 3) = \frac{10+5+1}{32} = 0{,}5000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas tepat $0{,}5$ berlaku untuk $n$ ganjil; pada $n$ genap, $M_n$ dapat meleset sedikit akibat rata-rata dua nilai tengah pada sebaran miring.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan satu statistik urutan sebelum masuk ke pasangan dua urutan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $E[M_n] = \tilde{\mu}$ hanya karena $F_{M_n}(\tilde{\mu}) = 0{,}5$; median dan harapan tetap berbeda pada sebaran miring.</p>

  <p><strong>Catatan:</strong> Median sampel selalu tak bias dalam arti <em>median-unbiased</em> untuk setiap ukuran sampel ganjil.</p>

  </details>

<p><strong>Catatan:</strong> Median sampel ganjil selalu memiliki F_{M_n} di median populasi tepat sama dengan 0,5 tanpa memandang bentuk distribusi.</p>

</details>

<details>
<summary><h2>Bab 11: Urutan bersama dua statistik</h2></summary>

<p><em>Konteks bab:</em> Bab ini menurunkan densitas bersama pasangan (X_(i), X_(j)), kovariansi dan korelasi positif pada Uniform(0,1), serta sifat Markov bersyarat.</p>

  <details>
  <summary><h3>A. Densitas bersama dua statistik urutan $(X_{(i)}, X_{(j)})$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Densitas bersama dua statistik urutan $(X_{(i)}, X_{(j)})$</em> pada Bab 11: pastikan menuliskan batas daerah dukung $x \lt y$ secara eksplisit; di luar itu densitas bersama bernilai $0$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $(X_{(1)}, X_{(n)})$ ($i=1, j=n$): $f_{X_{(1)}, X_{(n)}}(x,y) = n(n-1)[F(y)-F(x)]^{n-2}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Densitas bersama dua statistik urutan $(X_{(i)}, X_{(j)})$</em>: Untuk $1 \le i \lt j \le n$ dan $x \lt y$, membagi $n$ pengamatan ke lima wilayah ($i-1$ di bawah $x$, $1$ di</li>
    <li>Prosedur kerja Bab 11 (A): Pastikan menuliskan batas daerah dukung $x \lt y$ secara eksplisit; di luar itu densitas bersama bernilai $0$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa syarat $x \lt y$ dan mengintegralkan pada persegi $[0,1]^2$ sehingga luas melebihi $1$); perhatikan batas (Tidak menurunkan densitas bersama tiga atau lebih statistik urutan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $1 \le i \lt j \le n$ dan $x \lt y$, membagi $n$ pengamatan ke lima wilayah ($i-1$ di bawah $x$, $1$ di $[x,x+dx]$, $j-i-1$ di $(x,y)$, $1$ di $[y,y+dy]$, dan $n-j$ di atas $y$) memberi $f_{X_{(i)}, X_{(j)}}(x,y) = \frac{n!}{(i-1)!(j-i-1)!(n-j)!} [F(x)]^{i-1}[F(y)-F(x)]^{j-i-1}[1-F(y)]^{n-j} f(x) f(y)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan menuliskan batas daerah dukung $x \lt y$ secara eksplisit; di luar itu densitas bersama bernilai $0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(X_{(1)}, X_{(n)})$ ($i=1, j=n$): $f_{X_{(1)}, X_{(n)}}(x,y) = n(n-1)[F(y)-F(x)]^{n-2} f(x) f(y)$ untuk $x \lt y$. Pada $U(0,1), n=3$: $f(x,y) = 6(y-x)$ pada $0 \lt x \lt y \lt 1$. Cek luas: $\int_0^1 \int_0^y 6(y-x)\,dx\,dy = \int_0^1 3y^2\,dy = 1$. Latihan: tulis densitas bersama $(U_{(1)}, U_{(2)})$ untuk $n=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan densitas bersama tiga atau lebih statistik urutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep densitas bersama daerah segitiga dari Buku 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat $x \lt y$ dan mengintegralkan pada persegi $[0,1]^2$ sehingga luas melebihi $1$.</p>

  <p><strong>Catatan:</strong> Jumlah tiga faktorial di penyebut adalah $(i-1)+(j-i-1)+(n-j) = n-2$, ditambah dua faktor $f(x)f(y)$.</p>

  </details>

  <details>
  <summary><h3>B. Momen silang dan kovariansi pada $\mathrm{Uniform}(0,1)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Momen silang dan kovariansi pada $\mathrm{Uniform}(0,1)$</em> pada Bab 11: korelasi: $\rho(U_{(i)}, U_{(j)}) = \sqrt{\frac{i(n-j+1)}{j(n-i+1)}}$ untuk $i \le j$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5, i=1, j=5$: $E[U_{(1)}U_{(5)}] = \frac{1 \cdot 6}{6 \cdot 7} = 1/7$, $\mathrm{Cov}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Momen silang dan kovariansi pada $\mathrm{Uniform}(0,1)$</em>: Pada $\mathrm{Uniform}(0,1)$ dengan $1 \le i \le j \le n$, hasil integrasi bersama (atau celah Dirichlet) memberi</li>
    <li>Prosedur kerja Bab 11 (B): Korelasi: $\rho(U_{(i)}, U_{(j)}) = \sqrt{\frac{i(n-j+1)}{j(n-i+1)}}$ untuk $i \le j$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Tertukar indeks $i$ dan $j$ pada pembilang $\mathrm{Cov}$: yang lebih kecil ($i$) berada di depan, dan); perhatikan batas (Rumus tertutup ini spesifik untuk $\mathrm{Uniform}(0,1)$; untuk $\mathrm{Uniform}(a,b)$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathrm{Uniform}(0,1)$ dengan $1 \le i \le j \le n$, hasil integrasi bersama (atau celah Dirichlet) memberi $E[U_{(i)} U_{(j)}] = \frac{i(j+1)}{(n+1)(n+2)}$ sehingga $\mathrm{Cov}(U_{(i)}, U_{(j)}) = \frac{i(n-j+1)}{(n+1)^2(n+2)} \gt 0$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Korelasi: $\rho(U_{(i)}, U_{(j)}) = \sqrt{\frac{i(n-j+1)}{j(n-i+1)}}$ untuk $i \le j$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5, i=1, j=5$: $E[U_{(1)}U_{(5)}] = \frac{1 \cdot 6}{6 \cdot 7} = 1/7$, $\mathrm{Cov} = \frac{1 \cdot 1}{36 \cdot 7} = 1/252 \approx 0{,}0040$, $\rho = \sqrt{1/25} = 0{,}2000$. Untuk $(2,4)$: $\mathrm{Cov} = 1/63 \approx 0{,}0159$, $\rho = \sqrt{4/16} = 0{,}5000$. Latihan: hitung $\mathrm{Cov}$ dan $\rho$ untuk $n=4, (1,4)$ (hasil $1/150$, $0{,}2500$).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup ini spesifik untuk $\mathrm{Uniform}(0,1)$; untuk $\mathrm{Uniform}(a,b)$ kalikan $\mathrm{Cov}$ dengan $(b-a)^2$ (korelasi $\rho$ tetap).</p>

  <h4>Keterkaitan</h4>
  <p>Memakai definisi kovariansi dan korelasi teori dari Buku 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar indeks $i$ dan $j$ pada pembilang $\mathrm{Cov}$: yang lebih kecil ($i$) berada di depan, dan $(n-j+1)$ memakai indeks lebih besar ($j$).</p>

  <p><strong>Catatan:</strong> Saat $i=j$, rumus kovariansi otomatis tereduksi tepat menjadi $\mathrm{Var}(U_{(i)}) = \frac{i(n-i+1)}{(n+1)^2(n+2)}$.</p>

  </details>

  <details>
  <summary><h3>C. Sebaran bersyarat $X_{(j)}$ jika $X_{(i)}=x$ diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Sebaran bersyarat $X_{(j)}$ jika $X_{(i)}=x$ diketahui</em> pada Bab 11: tulis $f_{X_{(j)} \mid X_{(i)}}(y \mid x) = \frac{f_{X_{(i)}, X_{(j)}}(x,y)}{f_{X_{(i)}}(x)}$ pada $y \gt x$ dan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ dengan $n=4$, diketahui $U_{(1)} = 0{,}2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Sebaran bersyarat $X_{(j)}$ jika $X_{(i)}=x$ diketahui</em>: Untuk sampel i.i.d. kontinu, jika nilai $X_{(i)}=x$ diketahui, maka $n-i$ statistik urutan di atasnya</li>
    <li>Prosedur kerja Bab 11 (C): Tulis $f_{X_{(j)} \mid X_{(i)}}(y \mid x) = \frac{f_{X_{(i)}, X_{(j)}}(x,y)}{f_{X_{(i)}}(x)}$ pada $y \gt x$ dan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Tetap mengintegralkan $y$ dari $0$ hingga $1$ alih-alih memulai dari batas bawah $x$); perhatikan batas (Berlaku pada sampel i.i.d. kontinu; nilai $X_{(i+1)}$ hanya bergantung pada $X_{(i)}$, bukan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel i.i.d. kontinu, jika nilai $X_{(i)}=x$ diketahui, maka $n-i$ statistik urutan di atasnya $(X_{(i+1)},\dots,X_{(n)})$ berperilaku tepat seperti statistik urutan dari $n-i$ sampel baru yang diambil dari sebaran asal yang terpotong pada $(x, \infty)$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $f_{X_{(j)} \mid X_{(i)}}(y \mid x) = \frac{f_{X_{(i)}, X_{(j)}}(x,y)}{f_{X_{(i)}}(x)}$ pada $y \gt x$ dan sederhanakan faktorialnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ dengan $n=4$, diketahui $U_{(1)} = 0{,}2$. Maka $(U_{(2)}, U_{(3)}, U_{(4)})$ adalah statistik urutan dari $3$ titik $\mathrm{Uniform}(0{,}2; 1{,}0)$. Sehingga $E[U_{(4)} \mid U_{(1)}=0{,}2] = 0{,}2 + 0{,}8(3/4) = 0{,}8000$. Latihan: hitung $E[U_{(2)} \mid U_{(1)}=0{,}2]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sampel i.i.d. kontinu; nilai $X_{(i+1)}$ hanya bergantung pada $X_{(i)}$, bukan peringkat lebih rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan densitas dan harapan bersyarat dari Buku 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mengintegralkan $y$ dari $0$ hingga $1$ alih-alih memulai dari batas bawah $x$.</p>

  <p><strong>Catatan:</strong> Sifat terpotong ini menjadikan $X_{(1)},\dots,X_{(n)}$ sebuah rantai Markov kontinu terhadap indeks peringkat $k$.</p>

  </details>

  <details>
  <summary><h3>D. Penurunan ulang varian rentang dari kovariansi bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Penurunan ulang varian rentang dari kovariansi bersama</em> pada Bab 11: substitusikan $\mathrm{Var}(U_{(1)}) = \mathrm{Var}(U_{(n)}) = \frac{n}{(n+1)^2(n+2)}$ dan $\mathrm{Cov}(U_{(1)},. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=3$: $\mathrm{Var}(U_{(1)}) = 3/80$, $\mathrm{Cov}(U_{(1)}, U_{(3)}) = 1/80 \implies.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Penurunan ulang varian rentang dari kovariansi bersama</em>: Rumus $\mathrm{Var}(R) = \mathrm{Var}(X_{(n)}) + \mathrm{Var}(X_{(1)}) - 2\mathrm{Cov}(X_{(1)}, X_{(n)})$</li>
    <li>Prosedur kerja Bab 11 (D): Substitusikan $\mathrm{Var}(U_{(1)}) = \mathrm{Var}(U_{(n)}) = \frac{n}{(n+1)^2(n+2)}$ dan $\mathrm{Cov}(U_{(1)},</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Salah memberi tanda $+2\mathrm{Cov}$ alih-alih $-2\mathrm{Cov}$ untuk varian selisih); perhatikan batas (Jangan memakai rumus $R \sim \mathrm{Beta}(n-1, 2)$ pada distribusi non-seragam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus $\mathrm{Var}(R) = \mathrm{Var}(X_{(n)}) + \mathrm{Var}(X_{(1)}) - 2\mathrm{Cov}(X_{(1)}, X_{(n)})$ memungkinkan verifikasi silang langsung antara Bab 9 dan Bab 11 (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $\mathrm{Var}(U_{(1)}) = \mathrm{Var}(U_{(n)}) = \frac{n}{(n+1)^2(n+2)}$ dan $\mathrm{Cov}(U_{(1)}, U_{(n)}) = \frac{1}{(n+1)^2(n+2)}$ sehingga $\mathrm{Var}(R) = \frac{2n - 2}{(n+1)^2(n+2)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=3$: $\mathrm{Var}(U_{(1)}) = 3/80$, $\mathrm{Cov}(U_{(1)}, U_{(3)}) = 1/80 \implies \mathrm{Var}(R) = (3+3-2)/80 = 4/80 = 0{,}0500$. Cocok persis dengan Bab 9.B! Latihan: verifikasi untuk $n=4$ ($\mathrm{Var}(R) = 1/25 = 0{,}0400$).</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai rumus $R \sim \mathrm{Beta}(n-1, 2)$ pada distribusi non-seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 7, Bab 9, dan Bab 11 dalam satu jaring verifikasi tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memberi tanda $+2\mathrm{Cov}$ alih-alih $-2\mathrm{Cov}$ untuk varian selisih.</p>

  <p><strong>Catatan:</strong> Tanda minus pada selisih memastikan $\mathrm{Var}(R)$ lebih kecil dari jumlah dua varian tepi.</p>

  </details>

  <details>
  <summary><h3>E. Uji marjinal dan normalisasi densitas bersama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Uji marjinal dan normalisasi densitas bersama</em> pada Bab 11: gunakan urutan batas tepat: $\int_x^{\infty} f_{X_{(i)}, X_{(j)}}(x,y)\,dy = f_{X_{(i)}}(x)$ dan $\int_{-\infty}^y. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $U(0,1), n=3, (1,3)$: $f(x,y)=6(y-x)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Uji marjinal dan normalisasi densitas bersama</em>: Integrasi densitas bersama $f_{X_{(i)}, X_{(j)}}(x,y)$ terhadap $y \in (x, \infty)$ wajib mengembalikan densitas</li>
    <li>Prosedur kerja Bab 11 (E): Gunakan urutan batas tepat: $\int_x^{\infty} f_{X_{(i)}, X_{(j)}}(x,y)\,dy = f_{X_{(i)}}(x)$ dan $\int_{-\infty}^y</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan batas $0$ sampai $1$ bagi kedua peubah sehingga menghasilkan fungsi yang gagal sesuai Bab 5); perhatikan batas (Kesalahan batas integrasi pada daerah segitiga adalah penyebab utama kegagalan uji marjinal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi densitas bersama $f_{X_{(i)}, X_{(j)}}(x,y)$ terhadap $y \in (x, \infty)$ wajib mengembalikan densitas marjinal $f_{X_{(i)}}(x)$ dari Bab 5 (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan batas tepat: $\int_x^{\infty} f_{X_{(i)}, X_{(j)}}(x,y)\,dy = f_{X_{(i)}}(x)$ dan $\int_{-\infty}^y f_{X_{(i)}, X_{(j)}}(x,y)\,dx = f_{X_{(j)}}(y)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $U(0,1), n=3, (1,3)$: $f(x,y)=6(y-x)$. Marjinal $x$: $\int_x^1 6(y-x)\,dy = [3(y-x)^2]_x^1 = 3(1-x)^2 = f_{U_{(1)}}(x)$. Marjinal $y$: $\int_0^y 6(y-x)\,dx = 3y^2 = f_{U_{(3)}}(y)$. Latihan: cek kedua marjinal untuk $(U_{(1)}, U_{(2)})$ pada $n=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan batas integrasi pada daerah segitiga adalah penyebab utama kegagalan uji marjinal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori untuk identifikasi kesalahan umum pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas $0$ sampai $1$ bagi kedua peubah sehingga menghasilkan fungsi yang gagal sesuai Bab 5.</p>

  <p><strong>Catatan:</strong> Selalu gambar sketsa segitiga $x \lt y$ sebelum menulis batas integral marjinal.</p>

  </details>

<p><strong>Catatan:</strong> Daerah dukung pasangan dua statistik urutan selalu terbatas pada segitiga x < y.</p>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum statistik urutan</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengatalogkan kekeliruan klasik—tertukar min/maks, menganggap saling bebas, lupa koefisien multinomial—beserta protokol perbaikan tiga langkah.</p>

  <details>
  <summary><h3>A. Tertukar rumus minimum dan maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Tertukar rumus minimum dan maksimum</em> pada Bab 12: tulis kalimat uji cepat di satu titik $p = F(x_0) = 0{,}5$: untuk $n=3$, $F_{\min}(x_0)$ wajib $0{,}8750 \gt. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada soal $n=4$ sensor dengan $F(10)=0{,}2$, mahasiswa yang tertukar melaporkan $P(X_{(1)} \le.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Tertukar rumus minimum dan maksimum</em>: Kesalahan paling sering terjadi adalah menuliskan $F_{X_{(1)}}(x) = [F(x)]^n$ atau $F_{X_{(n)}}(x) = 1 -</li>
    <li>Prosedur kerja Bab 12 (A): Tulis kalimat uji cepat di satu titik $p = F(x_0) = 0{,}5$: untuk $n=3$, $F_{\min}(x_0)$ wajib $0{,}8750 \gt</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menghafal rumus secara visual tanpa mengaitkannya dengan kalimat 'semua di atas $x$' atau 'semua di); perhatikan batas (Hanya membahas kekeliruan konseptual minimum vs maksimum pada sampel i.i.d)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering terjadi adalah menuliskan $F_{X_{(1)}}(x) = [F(x)]^n$ atau $F_{X_{(n)}}(x) = 1 - [1-F(x)]^n$. Keduanya membalik posisi CDF dan melanggar aturan $F_{X_{(1)}}(x) \ge F(x) \ge F_{X_{(n)}}(x)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kalimat uji cepat di satu titik $p = F(x_0) = 0{,}5$: untuk $n=3$, $F_{\min}(x_0)$ wajib $0{,}8750 \gt 0{,}5$ dan $F_{\max}(x_0)$ wajib $0{,}1250 \lt 0{,}5$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal $n=4$ sensor dengan $F(10)=0{,}2$, mahasiswa yang tertukar melaporkan $P(X_{(1)} \le 10) = 0{,}2^4 = 0{,}0016$ (terlalu kecil, tidak masuk akal!). Jawaban benar: $1 - 0{,}8^4 = 0{,}5904$. Latihan: koreksi jawaban bila ditanyakan $P(X_{(4)} \le 10)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas kekeliruan konseptual minimum vs maksimum pada sampel i.i.d.</p>

  <h4>Keterkaitan</h4>
  <p>Merujuk langsung ke uji titik pada Bab 1.F, Bab 2.E, dan Bab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus secara visual tanpa mengaitkannya dengan kalimat 'semua di atas $x$' atau 'semua di bawah $x$'.</p>

  <p><strong>Catatan:</strong> Selalu mulai dari kata 'semua': $X_{(1)} \gt x \iff$ semua $\gt x$; $X_{(n)} \le x \iff$ semua $\le x$.</p>

  </details>

  <details>
  <summary><h3>B. Salah pangkat kumulatif dan menganggap urutan saling bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Salah pangkat kumulatif dan menganggap urutan saling bebas</em> pada Bab 12: periksa apakah $x \le y$: untuk $x \le y$, $P(X_{(1)} \gt x, X_{(n)} \le y) = [F(y) - F(x)]^n$, bukan $[1-F(x)]^n. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $U(0,1)$ dengan $n=3$, $x=0{,}3, y=0{,}7$: hasil benar adalah $(0{,}7-0{,}3)^3 = 0{,}0640$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Salah pangkat kumulatif dan menganggap urutan saling bebas</em>: Mengalikan $P(X_{(1)} \le x, X_{(n)} \le y) = F_{X_{(1)}}(x) F_{X_{(n)}}(y)$ mengabaikan fakta bahwa statistik</li>
    <li>Prosedur kerja Bab 12 (B): Periksa apakah $x \le y$: untuk $x \le y$, $P(X_{(1)} \gt x, X_{(n)} \le y) = [F(y) - F(x)]^n$, bukan $[1-F(x)]^n</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menerapkan aturan perkalian $P(A \cap B) = P(A)P(B)$ pada dua peringkat urutan berbeda); perhatikan batas (Kesalahan serupa muncul ketika menghitung $\mathrm{Var}(R)$ dengan menjumlahkan varian tanpa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan $P(X_{(1)} \le x, X_{(n)} \le y) = F_{X_{(1)}}(x) F_{X_{(n)}}(y)$ mengabaikan fakta bahwa statistik urutan saling bergantung dan wilayah $x \gt y$ tidak mungkin terjadi (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $x \le y$: untuk $x \le y$, $P(X_{(1)} \gt x, X_{(n)} \le y) = [F(y) - F(x)]^n$, bukan $[1-F(x)]^n [F(y)]^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U(0,1)$ dengan $n=3$, $x=0{,}3, y=0{,}7$: hasil benar adalah $(0{,}7-0{,}3)^3 = 0{,}0640$. Perkalian keliru memberi $(1-0{,}3)^3 (0{,}7)^3 = 0{,}1176$ (galat $+84\%$!). Latihan: cek kasus $x=0{,}5, y=0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan serupa muncul ketika menghitung $\mathrm{Var}(R)$ dengan menjumlahkan varian tanpa suku kovariansi.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah pengulangan kesalahan ketidakbebasan Bab 1.C dan Bab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan perkalian $P(A \cap B) = P(A)P(B)$ pada dua peringkat urutan berbeda.</p>

  <p><strong>Catatan:</strong> Setiap kejadian bersama dua statistik urutan wajib diuji di daerah segitiga $x \le y$.</p>

  </details>

  <details>
  <summary><h3>C. Lupa mengalikan koefisien banyak susunan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Lupa mengalikan koefisien banyak susunan</em> pada Bab 12: hitung selalu jumlah pangkat + koefisien lewat uji substitusi $u = F(x)$ pada $(0,1)$ untuk memastikan luas total. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5, k=3$: menulis $[F(x)]^2[1-F(x)]^2 f(x)$ tanpa koefisien $\frac{5!}{2!2!} = 30$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Lupa mengalikan koefisien banyak susunan</em>: Pada perhitungan $f_{X_{(k)}}(x)$ maupun $f_{X_{(i)}, X_{(j)}}(x,y)$, melupakan koefisien multinomial menghasilkan</li>
    <li>Prosedur kerja Bab 12 (C): Hitung selalu jumlah pangkat + koefisien lewat uji substitusi $u = F(x)$ pada $(0,1)$ untuk memastikan luas total</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira koefisien hanya bernilai $n$ untuk semua $k$ seperti pada kasus minimum dan maksimum); perhatikan batas (Tidak mencakup kasus khusus berurutan diskrit dengan peluang ikatan positif)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada perhitungan $f_{X_{(k)}}(x)$ maupun $f_{X_{(i)}, X_{(j)}}(x,y)$, melupakan koefisien multinomial menghasilkan fungsi tak ternormalisasi yang luas totalnya jauh di bawah $1$ (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selalu jumlah pangkat + koefisien lewat uji substitusi $u = F(x)$ pada $(0,1)$ untuk memastikan luas total sama dengan $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5, k=3$: menulis $[F(x)]^2[1-F(x)]^2 f(x)$ tanpa koefisien $\frac{5!}{2!2!} = 30$ memberi luas total $1/30 \approx 0{,}0333$ alih-alih $1$. Latihan: temukan koefisien yang hilang untuk $(X_{(2)}, X_{(4)})$ pada $n=5$ (hasil $5!/(1!1!1!) = 120$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus khusus berurutan diskrit dengan peluang ikatan positif.</p>

  <h4>Keterkaitan</h4>
  <p>Penguatan langsung atas Bab 5.E dan Bab 11.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien hanya bernilai $n$ untuk semua $k$ seperti pada kasus minimum dan maksimum.</p>

  <p><strong>Catatan:</strong> Koefisien hanya bernilai $n$ pada ujung $k=1$ dan $k=n$; untuk $1 \lt k \lt n$, nilainya $\frac{n!}{(k-1)!(n-k)!}$.</p>

  </details>

  <details>
  <summary><h3>D. Protokol perbaikan tiga langkah sebelum mengumpulkan jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Protokol perbaikan tiga langkah sebelum mengumpulkan jawaban</em> pada Bab 12: jalankan berurutan: (1) uji domain dan urutan CDF $F_{X_{(1)}} \ge F_{X_{(k)}} \ge F_{X_{(n)}}$; (2) uji. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: jika pada $U(0,1), n=5$ seseorang memperoleh $E[U_{(1)}]=0{,}2, E[U_{(5)}]=0{,}9$, uji simetri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Protokol perbaikan tiga langkah sebelum mengumpulkan jawaban</em>: Protokol perbaikan sistematis menangkap $95\%$ kesalahan umum pada statistik urutan sebelum jawaban akhir</li>
    <li>Prosedur kerja Bab 12 (D): Jalankan berurutan: (1) uji domain dan urutan CDF $F_{X_{(1)}} \ge F_{X_{(k)}} \ge F_{X_{(n)}}$; (2) uji</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Melompati pemeriksaan kewajaran saat waktu ujian sempit sehingga kesalahan tanda lolos); perhatikan batas (Merupakan daftar periksa verifikasi cepat, bukan pengganti pembuktian formal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol perbaikan sistematis menangkap $95\%$ kesalahan umum pada statistik urutan sebelum jawaban akhir digunakan pada keputusan teknis atau ujian (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan berurutan: (1) uji domain dan urutan CDF $F_{X_{(1)}} \ge F_{X_{(k)}} \ge F_{X_{(n)}}$; (2) uji normalisasi luas $= 1$ dan tanda densitas $\ge 0$; (3) uji konservasi harapan $\sum E[X_{(k)}] = n E[X]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada $U(0,1), n=5$ seseorang memperoleh $E[U_{(1)}]=0{,}2, E[U_{(5)}]=0{,}9$, uji simetri langsung mendeteksi cacat karena $E[U_{(1)}]+E[U_{(5)}]$ harus $1{,}0000$, bukan $1{,}1000$. Latihan: terapkan ketiga langkah pada satu soal Bab 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan daftar periksa verifikasi cepat, bukan pengganti pembuktian formal.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan di seluruh pembahasan latihan Bab 13–14 dan kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati pemeriksaan kewajaran saat waktu ujian sempit sehingga kesalahan tanda lolos.</p>

  <p><strong>Catatan:</strong> Meluangkan 30 detik untuk satu titik uji jauh lebih hemat daripada mengulang integrasi.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat katalog kesalahan pribadi dan pola pemicunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Mencatat katalog kesalahan pribadi dan pola pemicunya</em> pada Bab 12: gunakan tabel log 4 kolom: Subbab/Soal, Jenis Galat (Konsep/Aljabar/Aritmetika), Gejala yang Terlihat, Aturan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: contoh entri log: Soal Rentang Seragam (Bab 9.B / Bab 11.D) — Jenis: Konsep — Gejala:.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Mencatat katalog kesalahan pribadi dan pola pemicunya</em>: Mencatat kesalahan yang pernah terjadi beserta koreksinya membantu memisahkan galat konsep (misal tertukar rumus)</li>
    <li>Prosedur kerja Bab 12 (E): Gunakan tabel log 4 kolom: Subbab/Soal, Jenis Galat (Konsep/Aljabar/Aritmetika), Gejala yang Terlihat, Aturan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Hanya menulis ulang jawaban benar tanpa mencatat mengapa jawaban awal salah); perhatikan batas (Format pencatatan bersifat fleksibel sesuai kebutuhan belajar pembaca)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mencatat kesalahan yang pernah terjadi beserta koreksinya membantu memisahkan galat konsep (misal tertukar rumus) dari galat aritmetika (misal salah hitung faktorial) (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel log 4 kolom: Subbab/Soal, Jenis Galat (Konsep/Aljabar/Aritmetika), Gejala yang Terlihat, Aturan Pencegah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh entri log: Soal Rentang Seragam (Bab 9.B / Bab 11.D) — Jenis: Konsep — Gejala: $\mathrm{Var}(R) \gt \mathrm{Var}(U_{(1)}) + \mathrm{Var}(U_{(n)})$ — Pencegah: cek tanda $-2\mathrm{Cov}$. Latihan: isi dua entri log dari latihan Bab 2–11 Anda sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Format pencatatan bersifat fleksibel sesuai kebutuhan belajar pembaca.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memasuki blok latihan terpadu pada Bab 13 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menulis ulang jawaban benar tanpa mencatat <em>mengapa</em> jawaban awal salah.</p>

  <p><strong>Catatan:</strong> Menuliskan satu kalimat penyebab kesalahan adalah langkah belajar paling efektif.</p>

  </details>

<p><strong>Catatan:</strong> Uji cepat pada satu titik F(x)=0,5 mencegah hampir seluruh kesalahan rumus sebelum digunakan lebih lanjut.</p>

</details>

<details>
<summary><h2>Bab 13: Latihan minimum dan maksimum</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan paket latihan terhitung pada sebaran seragam, eksponensial, polinomial, dan sistem blok gabungan seri-paralel.</p>

  <details>
  <summary><h3>A. Soal terukur pada sebaran seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Soal terukur pada sebaran seragam</em> pada Bab 13: gunakan $F_{X_{(1)}}(x)=1-(1-u)^n$, $F_{X_{(n)}}(x)=u^n$ dengan $u=(x-a)/(b-a)$, serta $E[X_{(k)}]=a+(b-a)k/(n+1)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: soal: $X_1,\dots,X_4 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,10)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Soal terukur pada sebaran seragam</em>: Paket latihan ini menguji perhitungan CDF, peluang selang, dan momen ekstrem pada sampel seragam berukuran kecil</li>
    <li>Prosedur kerja Bab 13 (A): Gunakan $F_{X_{(1)}}(x)=1-(1-u)^n$, $F_{X_{(n)}}(x)=u^n$ dengan $u=(x-a)/(b-a)$, serta $E[X_{(k)}]=a+(b-a)k/(n+1)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa menormalkan $x$ ke $u=(x-a)/(b-a)$ sebelum memangkatkan $n$); perhatikan batas (Tidak mencakup kasus batas acak atau tak diketahui (ranah inferensi statistika))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket latihan ini menguji perhitungan CDF, peluang selang, dan momen ekstrem pada sampel seragam berukuran kecil hingga sedang (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $F_{X_{(1)}}(x)=1-(1-u)^n$, $F_{X_{(n)}}(x)=u^n$ dengan $u=(x-a)/(b-a)$, serta $E[X_{(k)}]=a+(b-a)k/(n+1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: $X_1,\dots,X_4 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,10)$. Hitung (a) $P(X_{(1)} \le 2)$; (b) $P(X_{(4)} \ge 8)$; (c) $E[X_{(4)} - X_{(1)}]$. Jawaban ringkas: (a) $1-0{,}8^4 = 0{,}5904$; (b) $1-0{,}8^4 = 0{,}5904$; (c) $8-2 = 6$. Latihan: ulangi untuk $n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus batas acak atau tak diketahui (ranah inferensi statistika).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2, Bab 3, dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menormalkan $x$ ke $u=(x-a)/(b-a)$ sebelum memangkatkan $n$.</p>

  <p><strong>Catatan:</strong> Perhatikan simetri cantik bahwa pada soal di atas, $P(X_{(1)} \le 2) = P(X_{(4)} \ge 8)$.</p>

  </details>

  <details>
  <summary><h3>B. Soal terukur pada sebaran eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Soal terukur pada sebaran eksponensial</em> pada Bab 13: seri: $X_{(1)} \sim \mathrm{Exp}(n\lambda)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: soal: $3$ baterai i.i.d. berumur $\mathrm{Exp}(\lambda=0{,}1\text{/jam})$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Soal terukur pada sebaran eksponensial</em>: Latihan ini memantapkan konversi waktu ke laju $\lambda$ dan pemilihan rumus seri vs paralel</li>
    <li>Prosedur kerja Bab 13 (B): Seri: $X_{(1)} \sim \mathrm{Exp}(n\lambda)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan rumus paralel untuk sistem seri atau memakai $n/\lambda$ untuk $E[X_{(n)}]$); perhatikan batas (Semua baterai dianggap bekerja aktif sejak $t=0$ (active redundancy, bukan cold standby))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini memantapkan konversi waktu ke laju $\lambda$ dan pemilihan rumus seri vs paralel (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seri: $X_{(1)} \sim \mathrm{Exp}(n\lambda)$. Paralel: $F_{X_{(n)}}(t) = (1-e^{-\lambda t})^n$ dan $E[X_{(n)}] = H_n / \lambda$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: $3$ baterai i.i.d. berumur $\mathrm{Exp}(\lambda=0{,}1\text{/jam})$. Hitung (a) MTBF seri; (b) $P(X_{(3)} \le 10)$; (c) $E[X_{(3)}]$. Jawaban: (a) $1/0{,}3 = 3{,}3333$ jam; (b) $(1-e^{-1})^3 = 0{,}2526$; (c) $10(1+\frac{1}{2}+\frac{1}{3}) = 18{,}3333$ jam. Latihan: hitung $P(X_{(1)} \gt 5)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua baterai dianggap bekerja aktif sejak $t=0$ (<em>active redundancy</em>, bukan <em>cold standby</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.C, Bab 3.A, dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus paralel untuk sistem seri atau memakai $n/\lambda$ untuk $E[X_{(n)}]$.</p>

  <p><strong>Catatan:</strong> Pada <em>cold standby</em>, jumlah umur akan berdistribusi Gamma/Erlang, bukan maksimum eksponensial.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran dengan PDF polinomial dan kuantil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Soal campuran dengan PDF polinomial dan kuantil</em> pada Bab 13: langkah wajib: (1) turunkan $F(x)$; (2) tulis $F_{X_{(1)}}(x)$ dan $F_{X_{(n)}}(x)$; (3) hitung peluang dan cek. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: soal: $f(x)=2x$ pada $(0,1)$, maka $F(x)=x^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Soal campuran dengan PDF polinomial dan kuantil</em>: Menguji kemampuan pembaca memakai rumus umum $F_{X_{(1)}}$ dan $F_{X_{(n)}}$ pada fungsi densitas baru seperti</li>
    <li>Prosedur kerja Bab 13 (C): Langkah wajib: (1) turunkan $F(x)$; (2) tulis $F_{X_{(1)}}(x)$ dan $F_{X_{(n)}}(x)$; (3) hitung peluang dan cek</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengintegralkan $f(x)=2x$ dengan salah menjadi $x^2/2$ dan lupa faktor $2$); perhatikan batas (PDF selalu dinyatakan eksplisit dengan domain terbatas agar integrasi tetap ringkas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji kemampuan pembaca memakai rumus umum $F_{X_{(1)}}$ dan $F_{X_{(n)}}$ pada fungsi densitas baru seperti $f(x)=2x$ pada $(0,1)$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib: (1) turunkan $F(x)$; (2) tulis $F_{X_{(1)}}(x)$ dan $F_{X_{(n)}}(x)$; (3) hitung peluang dan cek terhadap uji titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: $f(x)=2x$ pada $(0,1)$, maka $F(x)=x^2$. Untuk $n=3$: $F_{X_{(3)}}(x) = x^6 \implies f_{X_{(3)}}(x) = 6x^5 \implies E[X_{(3)}] = 6/7 \approx 0{,}8571$. Sementara $F_{X_{(1)}}(x) = 1-(1-x^2)^3$. Latihan: hitung $P(X_{(1)} \gt 0{,}5) = (0{,}75)^3 = 0{,}4219$.</p>

  <h4>Batas Cakupan</h4>
  <p>PDF selalu dinyatakan eksplisit dengan domain terbatas agar integrasi tetap ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan rumus umum Bab 2–3 dan Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintegralkan $f(x)=2x$ dengan salah menjadi $x^2/2$ dan lupa faktor $2$.</p>

  <p><strong>Catatan:</strong> Selalu cek $F(1)=1$ sebelum memasukkan $F(x)$ ke rumus pangkat $n$.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek silang jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Pembahasan terstruktur dan cek silang jawaban</em> pada Bab 13: format 4 baris per soal: (1) Model dan parameter; (2) Peristiwa dan rumus CDF; (3) Substitusi numerik 4 desimal;. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: verifikasi Subbab A: $0 \lt 0{,}5904 \lt 1$ dan $E[R]=6$ sesuai $(3/5)\times 10$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Pembahasan terstruktur dan cek silang jawaban</em>: Menunjukkan format penyelesaian standar agar pembaca dapat menilai pekerjaannya sendiri secara objektif dari</li>
    <li>Prosedur kerja Bab 13 (D): Format 4 baris per soal: (1) Model dan parameter; (2) Peristiwa dan rumus CDF; (3) Substitusi numerik 4 desimal;</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menulis hanya angka akhir tanpa menampilkan persamaan CDF dan substitusi awal); perhatikan batas (Menekankan ketepatan penalaran dan angka, bukan variasi gaya penulisan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menunjukkan format penyelesaian standar agar pembaca dapat menilai pekerjaannya sendiri secara objektif dari definisi hingga uji kewajaran (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format 4 baris per soal: (1) Model dan parameter; (2) Peristiwa dan rumus CDF; (3) Substitusi numerik 4 desimal; (4) Satu kalimat uji kewajaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi Subbab A: $0 \lt 0{,}5904 \lt 1$ dan $E[R]=6$ sesuai $(3/5)\times 10$. Verifikasi Subbab B: $18{,}3333 \gt 10 \gt 3{,}3333$. Latihan: lengkapi baris uji kewajaran untuk soal Subbab C.</p>

  <h4>Batas Cakupan</h4>
  <p>Menekankan ketepatan penalaran dan angka, bukan variasi gaya penulisan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan protokol audit Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hanya angka akhir tanpa menampilkan persamaan CDF dan substitusi awal.</p>

  <p><strong>Catatan:</strong> Langkah verifikasi tertulis menjaga hasil bebas dari salah pencet kalkulator.</p>

  </details>

  <details>
  <summary><h3>E. Merancang soal variasi untuk sistem paralel-seri sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Merancang soal variasi untuk sistem paralel-seri sederhana</em> pada Bab 13: hitung dulu reliabilitas satu jalur seri $R_{\text{jalur}}(t) = [1-F(t)]^2$, lalu terapkan rumus paralel pada dua. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: jika tiap komponen memiliki $F(t)=0{,}2$ ($S=0{,}8$): reliabilitas tiap jalur seri $= 0{,}8^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Merancang soal variasi untuk sistem paralel-seri sederhana</em>: Sistem gabungan dua jalur paralel yang masing-masing terdiri dari dua komponen seri menguji pemakaian rumus</li>
    <li>Prosedur kerja Bab 13 (E): Hitung dulu reliabilitas satu jalur seri $R_{\text{jalur}}(t) = [1-F(t)]^2$, lalu terapkan rumus paralel pada dua</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menukar urutan evaluasi seri-paralel tanpa mengikuti struktur topologi blok); perhatikan batas (Tidak membahas jaringan graf umum atau teknik cut-set lanjutan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem gabungan dua jalur paralel yang masing-masing terdiri dari dua komponen seri menguji pemakaian rumus minimum dan maksimum secara bertingkat (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu reliabilitas satu jalur seri $R_{\text{jalur}}(t) = [1-F(t)]^2$, lalu terapkan rumus paralel pada dua jalur: $R_{\text{sistem}}(t) = 1 - [1 - R_{\text{jalur}}(t)]^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tiap komponen memiliki $F(t)=0{,}2$ ($S=0{,}8$): reliabilitas tiap jalur seri $= 0{,}8^2 = 0{,}6400$; peluang kedua jalur gagal $= (0{,}36)^2 = 0{,}1296$; reliabilitas sistem $= 1 - 0{,}1296 = 0{,}8704$. Latihan: bandingkan jika dibalik menjadi seri dari dua blok paralel ($0{,}9216$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jaringan graf umum atau teknik cut-set lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Pengayaan terapan langsung dari Bab 2 dan Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan evaluasi seri-paralel tanpa mengikuti struktur topologi blok.</p>

  <p><strong>Catatan:</strong> Memparalelkan komponen pada tingkat paling dalam umumnya memberi reliabilitas lebih tinggi ($0{,}9216 \gt 0{,}8704$).</p>

  </details>

  <details>
  <summary><h3>F. Audit kumulatif seluruh jawaban Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Audit kumulatif seluruh jawaban Bab 13</em> pada Bab 13: bandingkan nilai $F_{X_{(1)}}(t)$, $F(t)$, dan $F_{X_{(n)}}(t)$ pada satu titik $t$ yang sama dari masing-masing. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada soal Subbab B di $t=10$ ($F(10)=0{,}6321$): $F_{X_{(1)}}(10) = 1-e^{-3} = 0{,}9502 \gt.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Audit kumulatif seluruh jawaban Bab 13</em>: Memastikan seluruh jawaban numerik pada latihan minimum dan maksimum lulus uji batas $0 \le F \le 1$ dan urutan</li>
    <li>Prosedur kerja Bab 13 (F): Bandingkan nilai $F_{X_{(1)}}(t)$, $F(t)$, dan $F_{X_{(n)}}(t)$ pada satu titik $t$ yang sama dari masing-masing</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mencampurkan nilai $t$ yang berbeda saat membandingkan $F_{\min}$ dan $F_{\max}$); perhatikan batas (Uji berlaku bagi semua distribusi kontinu i.i.d)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memastikan seluruh jawaban numerik pada latihan minimum dan maksimum lulus uji batas $0 \le F \le 1$ dan urutan $F_{\min} \ge F \ge F_{\max}$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $F_{X_{(1)}}(t)$, $F(t)$, dan $F_{X_{(n)}}(t)$ pada satu titik $t$ yang sama dari masing-masing soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal Subbab B di $t=10$ ($F(10)=0{,}6321$): $F_{X_{(1)}}(10) = 1-e^{-3} = 0{,}9502 \gt 0{,}6321 \gt 0{,}2526 = F_{X_{(3)}}(10)$. Seluruh ketaksamaan terpenuhi. Latihan: jalankan audit sama untuk soal Subbab C di $x=0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji berlaku bagi semua distribusi kontinu i.i.d.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup audit sebelum masuk ke latihan urutan ke-$k$ pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan nilai $t$ yang berbeda saat membandingkan $F_{\min}$ dan $F_{\max}$.</p>

  <p><strong>Catatan:</strong> Satu baris ketaksamaan tiga angka sudah cukup menangkap hampir semua kekeliruan pangkat.</p>

  </details>

<p><strong>Catatan:</strong> Seluruh jawaban wajib diverifikasi dengan urutan F_min >= F >= F_max pada titik waktu yang sama.</p>

</details>

<details>
<summary><h2>Bab 14: Latihan urutan ke-k</h2></summary>

<p><em>Konteks bab:</em> Bab ini melatih perhitungan peringkat interior untuk n=3, n=5, dan sistem keandalan k-dari-n beserta pemeriksaan simetri komplemen.</p>

  <details>
  <summary><h3>A. Soal urutan kedua dari tiga pengamatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Soal urutan kedua dari tiga pengamatan</em> pada Bab 14: gunakan $F_{X_{(2)}}(x) = 3[F(x)]^2 - 2[F(x)]^3$ dan $f_{X_{(2)}}(x) = 6F(x)[1-F(x)]f(x)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: soal: $X_1, X_2, X_3 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Soal urutan kedua dari tiga pengamatan</em>: Sampel $n=3$ dengan target $X_{(2)}$ merupakan kasus paling ringkas dari urutan interior (sekaligus median contoh)</li>
    <li>Prosedur kerja Bab 14 (A): Gunakan $F_{X_{(2)}}(x) = 3[F(x)]^2 - 2[F(x)]^3$ dan $f_{X_{(2)}}(x) = 6F(x)[1-F(x)]f(x)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa bahwa $3p^2 - 2p^3$ berasal dari $\binom{3}{2}p^2(1-p) + p^3 = 3p^2 - 3p^3 + p^3$); perhatikan batas (Tidak membahas sampel tak bebas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sampel $n=3$ dengan target $X_{(2)}$ merupakan kasus paling ringkas dari urutan interior (sekaligus median contoh) (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $F_{X_{(2)}}(x) = 3[F(x)]^2 - 2[F(x)]^3$ dan $f_{X_{(2)}}(x) = 6F(x)[1-F(x)]f(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: $X_1, X_2, X_3 \stackrel{\text{i.i.d.}}{\sim} \mathrm{Uniform}(0,1)$. Hitung $P(X_{(2)} \le 0{,}3)$, $P(0{,}2 \le X_{(2)} \le 0{,}8)$, dan $\mathrm{Var}(X_{(2)})$. Jawaban: $0{,}2160$; $0{,}7920$; dan $1/20 = 0{,}0500$. Latihan: hitung $E[X_{(2)}]$ untuk $X_i \sim \mathrm{Exp}(1)$ (hasil $5/6 \approx 0{,}8333$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sampel tak bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Latihan langsung untuk Bab 4, Bab 5, Bab 7, dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $3p^2 - 2p^3$ berasal dari $\binom{3}{2}p^2(1-p) + p^3 = 3p^2 - 3p^3 + p^3$.</p>

  <p><strong>Catatan:</strong> Tulis penjabaran aljabar satu baris untuk menghindari kesalahan tanda pada suku kubik.</p>

  </details>

  <details>
  <summary><h3>B. Soal urutan ketiga dari lima pengamatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Soal urutan ketiga dari lima pengamatan</em> pada Bab 14: $F_{X_{(3)}}(x) = \sum_{j=3}^5 \binom{5}{j} [F(x)]^j [1-F(x)]^{5-j}$ dan $f_{X_{(3)}}(x) = 30 [F(x)]^2 [1-F(x)]^2. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: soal: pada $n=5$, hitung $F_{X_{(3)}}(x)$ bila $F(x)=0{,}4$ ($0{,}3174$) dan bila $F(x)=0{,}6$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Soal urutan ketiga dari lima pengamatan</em>: Menguji kelancaran menjumlahkan ekor Binomial tiga suku serta mengenali parameter $\mathrm{Beta}(3,3)$ pada seragam</li>
    <li>Prosedur kerja Bab 14 (B): $F_{X_{(3)}}(x) = \sum_{j=3}^5 \binom{5}{j} [F(x)]^j [1-F(x)]^{5-j}$ dan $f_{X_{(3)}}(x) = 30 [F(x)]^2 [1-F(x)]^2</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menghitung $\binom{5}{3}$ sebagai $6$ alih-alih $10$); perhatikan batas (Jika $n$ lebih besar dari $10$, disarankan memakai pendekatan Normal atau perangkat lunak (di)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji kelancaran menjumlahkan ekor Binomial tiga suku serta mengenali parameter $\mathrm{Beta}(3,3)$ pada seragam (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{X_{(3)}}(x) = \sum_{j=3}^5 \binom{5}{j} [F(x)]^j [1-F(x)]^{5-j}$ dan $f_{X_{(3)}}(x) = 30 [F(x)]^2 [1-F(x)]^2 f(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: pada $n=5$, hitung $F_{X_{(3)}}(x)$ bila $F(x)=0{,}4$ ($0{,}3174$) dan bila $F(x)=0{,}6$ ($0{,}6826$). Periksa jumlah keduanya: $0{,}3174 + 0{,}6826 = 1{,}0000$ (simetris!). Latihan: hitung $E[X_{(3)}]$ untuk $\mathrm{Exp}(0{,}2)$ (hasil $5 \times (1/5+1/4+1/3) = 3{,}9167$).</p>

  <h4>Batas Cakupan</h4>
  <p>Jika $n$ lebih besar dari $10$, disarankan memakai pendekatan Normal atau perangkat lunak (di luar buku ini).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4.A, Bab 5.A, dan Bab 8.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $\binom{5}{3}$ sebagai $6$ alih-alih $10$.</p>

  <p><strong>Catatan:</strong> Pastikan jumlah koefisien $\binom{5}{3}+\binom{5}{4}+\binom{5}{5} = 10+5+1 = 16 = 2^5 / 2$.</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran urutan ke-$k$ pada sistem $k$-dari-$n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Soal campuran urutan ke-$k$ pada sistem $k$-dari-$n$</em> pada Bab 14: terjemahkan dulu ke jumlah kegagalan yang menghentikan sistem: $k = n - m + 1$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: soal: sistem $2$-dari-$4$ (butuh minimal $2$ dari $4$ unit hidup) gagal saat unit ke-$3$ gagal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Soal campuran urutan ke-$k$ pada sistem $k$-dari-$n$</em>: Menguji kemampuan menerjemahkan kalimat 'sistem tetap beroperasi selama minimal $m$ dari $n$ unit hidup' ke peubah</li>
    <li>Prosedur kerja Bab 14 (C): Terjemahkan dulu ke jumlah kegagalan yang menghentikan sistem: $k = n - m + 1$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Langsung memakai $k=m$ (misal $k=2$) pada sistem $2$-dari-$4$ tanpa mengonversi ke jumlah kegagalan); perhatikan batas (Mengasumsikan tidak ada pemeliharaan ulang selama misi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguji kemampuan menerjemahkan kalimat 'sistem tetap beroperasi selama minimal $m$ dari $n$ unit hidup' ke peubah acak kegagalan $X_{(n-m+1)}$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan dulu ke jumlah kegagalan yang menghentikan sistem: $k = n - m + 1$. Lalu hitung $P(\text{sistem gagal sebelum } t) = F_{X_{(k)}}(t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal: sistem $2$-dari-$4$ (butuh minimal $2$ dari $4$ unit hidup) gagal saat unit ke-$3$ gagal ($k = 4-2+1 = 3$). Jika $F(t)=0{,}3$, peluang gagal sistem adalah $P(\mathrm{Bin}(4;0{,}3) \ge 3) = 4(0{,}027)(0{,}7) + 0{,}0081 = 0{,}0837$. Latihan: ulangi untuk sistem $3$-dari-$4$ ($k=2$, hasil $0{,}3483$).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tidak ada pemeliharaan ulang selama misi.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan keterampilan terapan Bab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai $k=m$ (misal $k=2$) pada sistem $2$-dari-$4$ tanpa mengonversi ke jumlah kegagalan.</p>

  <p><strong>Catatan:</strong> Cek intuisi: pada $3$-dari-$4$, sistem jauh lebih mudah gagal daripada $2$-dari-$4$, sehingga peluang gagalnya ($0{,}3483$) harus lebih besar dari $0{,}0837$.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan pengecekan simetri komplemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Pembahasan lengkap dan pengecekan simetri komplemen</em> pada Bab 14: cek identitas: $P(\mathrm{Bin}(n, p) \ge k) + P(\mathrm{Bin}(n, 1-p) \ge n-k+1) = 1$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: dari Subbab B: $P(\mathrm{Bin}(5;0{,}4)\ge 3) + P(\mathrm{Bin}(5;0{,}6)\ge 3) = 0{,}3174 +.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Pembahasan lengkap dan pengecekan simetri komplemen</em>: Pembahasan menyoroti bagaimana dua pendekatan (Binomial vs Beta) harus memberi hasil identik sampai empat desimal</li>
    <li>Prosedur kerja Bab 14 (D): Cek identitas: $P(\mathrm{Bin}(n, p) \ge k) + P(\mathrm{Bin}(n, 1-p) \ge n-k+1) = 1$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengabaikan perbedaan pembulatan 1 digit terakhir saat menjumlahkan peluang); perhatikan batas (Penyimpangan lebih dari $0{,}0002$ mengindikasikan kesalahan aritmetika, bukan pembulatan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan menyoroti bagaimana dua pendekatan (Binomial vs Beta) harus memberi hasil identik sampai empat desimal (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek identitas: $P(\mathrm{Bin}(n, p) \ge k) + P(\mathrm{Bin}(n, 1-p) \ge n-k+1) = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Subbab B: $P(\mathrm{Bin}(5;0{,}4)\ge 3) + P(\mathrm{Bin}(5;0{,}6)\ge 3) = 0{,}3174 + 0{,}6826 = 1{,}0000$. Dari Subbab C: $0{,}3483$ untuk $k=2, p=0{,}3$ dan $0{,}6517$ untuk $k=3, p=0{,}7$. Latihan: verifikasi identitas untuk $n=4, k=2, p=0{,}3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyimpangan lebih dari $0{,}0002$ mengindikasikan kesalahan aritmetika, bukan pembulatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan uji simetri Bab 4.F sebagai pemeriksa akhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan pembulatan 1 digit terakhir saat menjumlahkan peluang.</p>

  <p><strong>Catatan:</strong> Pertahankan minimal 5 desimal di langkah antara sebelum membulatkan ke 4 desimal.</p>

  </details>

  <details>
  <summary><h3>E. Audit kumulatif peringkat tengah terhadap minimum dan maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Audit kumulatif peringkat tengah terhadap minimum dan maksimum</em> pada Bab 14: tulis dan periksa ketaksamaan: $F_{X_{(n)}}(x) \le F_{X_{(k)}}(x) \le F_{X_{(1)}}(x)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=4, p=0{,}3$: $F_{X_{(4)}}=0{,}0081 \lt F_{X_{(3)}}=0{,}0837 \lt F_{X_{(2)}}=0{,}3483.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Audit kumulatif peringkat tengah terhadap minimum dan maksimum</em>: Untuk setiap soal urutan ke-$k$ ($1 \lt k \lt n$), nilai CDF-nya wajib terjepit ketat di antara CDF minimum dan</li>
    <li>Prosedur kerja Bab 14 (E): Tulis dan periksa ketaksamaan: $F_{X_{(n)}}(x) \le F_{X_{(k)}}(x) \le F_{X_{(1)}}(x)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Salah menuliskan urutan dari terkecil ke terbesar sehingga memicu kebingungan tanda); perhatikan batas (Selalu terpenuhi tanpa syarat bentuk distribusi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap soal urutan ke-$k$ ($1 \lt k \lt n$), nilai CDF-nya wajib terjepit ketat di antara CDF minimum dan maksimum pada titik $x$ yang sama (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dan periksa ketaksamaan: $F_{X_{(n)}}(x) \le F_{X_{(k)}}(x) \le F_{X_{(1)}}(x)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=4, p=0{,}3$: $F_{X_{(4)}}=0{,}0081 \lt F_{X_{(3)}}=0{,}0837 \lt F_{X_{(2)}}=0{,}3483 \lt F_{X_{(1)}}=0{,}7599$. Seluruhnya naik teratur saat $k$ mengecil. Latihan: cek pula pada $n=5, p=0{,}4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu terpenuhi tanpa syarat bentuk distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian latihan inti sebelum masuk ke soal cerita Bab 15–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan urutan dari terkecil ke terbesar sehingga memicu kebingungan tanda.</p>

  <p><strong>Catatan:</strong> Barisan empat angka dari satu titik $p$ adalah cara tercepat mengonfirmasi tidak ada suku yang hilang.</p>

  </details>

<p><strong>Catatan:</strong> Terjemahkan selalu syarat operasi sistem ke jumlah kegagalan k yang menghentikan sistem.</p>

</details>

<details>
<summary><h2>Bab 15: Soal cerita umur komponen terpendek</h2></summary>

<p><em>Konteks bab:</em> Bab ini memandu satu studi cerita utuh lima sensor seri eksponensial dari ekstraksi data hingga rekomendasi jadwal perawatan.</p>

  <details>
  <summary><h3>A. Membaca data lima sensor dalam rangkaian seri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Membaca data lima sensor dalam rangkaian seri</em> pada Bab 15: ekstrak parameter: $n=5$, $\mu = 50$ jam $\implies \lambda = 1/50 = 0{,}02\text{/jam}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: jika satuan berubah ke menit, $\mu=3000$ menit dan $\lambda = 1/3000\text{/menit}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Membaca data lima sensor dalam rangkaian seri</em>: Sebuah alat ukur lapangan menggunakan $n=5$ sensor identik yang dipasang seri (alat berhenti begitu satu sensor</li>
    <li>Prosedur kerja Bab 15 (A): Ekstrak parameter: $n=5$, $\mu = 50$ jam $\implies \lambda = 1/50 = 0{,}02\text{/jam}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan $\lambda = 50$ alih-alih $\lambda = 1/50 = 0{,}02$); perhatikan batas (Mengabaikan mode gagal akibat lonjakan listrik bersama (common-cause failure))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah alat ukur lapangan menggunakan $n=5$ sensor identik yang dipasang seri (alat berhenti begitu satu sensor rusak). Data pabrikan menyebut umur tiap sensor mengikuti $\mathrm{Exp}$ dengan rata-rata $50$ jam (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrak parameter: $n=5$, $\mu = 50$ jam $\implies \lambda = 1/50 = 0{,}02\text{/jam}$. Catat asumsi bahwa sensor saling bebas dan tidak saling memanaskan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satuan berubah ke menit, $\mu=3000$ menit dan $\lambda = 1/3000\text{/menit}$. Pastikan semua batas waktu $t$ nantinya memakai satuan yang sama (jam). Latihan: ubah spesifikasi ke rata-rata $200$ jam dan tuliskan $\lambda$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan mode gagal akibat lonjakan listrik bersama (<em>common-cause failure</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari Bab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\lambda = 50$ alih-alih $\lambda = 1/50 = 0{,}02$.</p>

  <p><strong>Catatan:</strong> Selalu tuliskan satuan di samping parameter $\lambda$ (misal $\text{jam}^{-1}$) agar tak tertukar dengan rata-rata.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun model sebaran umur terpendek $X_{(1)}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menyusun model sebaran umur terpendek $X_{(1)}$</em> pada Bab 15: cDF: $F_{X_{(1)}}(t) = 1 - e^{-0{,}10t}$ untuk $t \ge 0$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: rata-rata umur sistem turun drastis dari $50$ jam menjadi $1/0{,}10 = 10$ jam dengan simpangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menyusun model sebaran umur terpendek $X_{(1)}$</em>: Karena alat gagal pada kegagalan pertama $X_{(1)} = \min(X_1,\dots,X_5)$, model yang sah adalah $X_{(1)} \sim</li>
    <li>Prosedur kerja Bab 15 (B): CDF: $F_{X_{(1)}}(t) = 1 - e^{-0{,}10t}$ untuk $t \ge 0$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira sistem seri berumur rata-rata sama dengan rata-rata satu komponen ($50$ jam)); perhatikan batas (Jika satu sensor bertipe berbeda dengan laju $\lambda_b$, laju total menjadi $4\lambda +)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena alat gagal pada kegagalan pertama $X_{(1)} = \min(X_1,\dots,X_5)$, model yang sah adalah $X_{(1)} \sim \mathrm{Exp}(5\lambda) = \mathrm{Exp}(0{,}10\text{/jam})$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>CDF: $F_{X_{(1)}}(t) = 1 - e^{-0{,}10t}$ untuk $t \ge 0$. PDF: $f_{X_{(1)}}(t) = 0{,}10 e^{-0{,}10t}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata umur sistem turun drastis dari $50$ jam menjadi $1/0{,}10 = 10$ jam dengan simpangan baku $\mathrm{SD} = 10$ jam. Latihan: tuliskan model jika $n$ ditambah menjadi $8$ sensor seri.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika satu sensor bertipe berbeda dengan laju $\lambda_b$, laju total menjadi $4\lambda + \lambda_b$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data cerita Subbab A dengan rumus umum Bab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sistem seri berumur rata-rata sama dengan rata-rata satu komponen ($50$ jam).</p>

  <p><strong>Catatan:</strong> Setiap tambahan sensor identik di rangkaian seri memperbesar laju gagal sistem sebesar $+\lambda$.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung peluang gagal dini dan masa garansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menghitung peluang gagal dini dan masa garansi</em> pada Bab 15: hitung peluang di $t=5$ jam, $t=10$ jam, dan tentukan batas waktu maksimum agar peluang gagal $\le 10\%$: $1 -. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: hasil: $P(X_{(1)} \le 5) = 1 - e^{-0{,}5} = 0{,}3935$ ($39{,}35\%$); $P(X_{(1)} \gt 10) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menghitung peluang gagal dini dan masa garansi</em>: Peluang klaim garansi adalah $P(X_{(1)} \le t_{\text{garansi}}) = 1 - e^{-0{,}10 t_{\text{garansi}}}$, sedangkan</li>
    <li>Prosedur kerja Bab 15 (C): Hitung peluang di $t=5$ jam, $t=10$ jam, dan tentukan batas waktu maksimum agar peluang gagal $\le 10\%$: $1 -</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menganggap peluang gagal pada rata-rata ($t=10$ jam) adalah $50\%$; sebenarnya $1-e^{-1} = 63{,}21\%$!); perhatikan batas (Analisis biaya penggantian berada di luar cakupan buku ini)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang klaim garansi adalah $P(X_{(1)} \le t_{\text{garansi}}) = 1 - e^{-0{,}10 t_{\text{garansi}}}$, sedangkan masa tahan median adalah $t_{0{,}5} = \frac{\ln 2}{0{,}10}$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peluang di $t=5$ jam, $t=10$ jam, dan tentukan batas waktu maksimum agar peluang gagal $\le 10\%$: $1 - e^{-0{,}10 t} = 0{,}10 \implies t = -\ln(0{,}9)/0{,}10$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil: $P(X_{(1)} \le 5) = 1 - e^{-0{,}5} = 0{,}3935$ ($39{,}35\%$); $P(X_{(1)} \gt 10) = e^{-1} = 0{,}3679$ ($36{,}79\%$); median $t_{0{,}5} = 6{,}93$ jam; batas gagal $10\%$: $t_{0{,}10} = 1{,}05$ jam. Latihan: hitung $t_{0{,}05}$ (batas gagal $5\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis biaya penggantian berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi angka konkret untuk evaluasi perbandingan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peluang gagal pada rata-rata ($t=10$ jam) adalah $50\%$; sebenarnya $1-e^{-1} = 63{,}21\%$!</p>

  <p><strong>Catatan:</strong> Pada sebaran eksponensial, lebih dari enam dari sepuluh alat gagal sebelum mencapai umur rata-ratanya.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan rekomendasi teknis dari hasil hitung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menyimpulkan rekomendasi teknis dari hasil hitung</em> pada Bab 15: bandingkan target keandalan dengan dua opsi desain: (1) perpendek jadwal ganti; (2) perbaiki mutu sensor. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: jika ingin $P(X_{(1)} \gt 10) \ge 0{,}90$, maka $e^{-5\lambda \cdot 10} \ge 0{,}90 \implies.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menyimpulkan rekomendasi teknis dari hasil hitung</em>: Angka $t_{0{,}10} = 1{,}05$ jam dan $P(X_{(1)} \le 5) = 39{,}35\%$ menunjukkan bahwa jadwal perawatan atau garansi</li>
    <li>Prosedur kerja Bab 15 (D): Bandingkan target keandalan dengan dua opsi desain: (1) perpendek jadwal ganti; (2) perbaiki mutu sensor</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menyatakan sistem aman 10 jam hanya karena $E[X_{(1)}] = 10$ jam); perhatikan batas (Hanya mengevaluasi sisi probabilistik; keputusan akhir mempertimbangkan harga komponen)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Angka $t_{0{,}10} = 1{,}05$ jam dan $P(X_{(1)} \le 5) = 39{,}35\%$ menunjukkan bahwa jadwal perawatan atau garansi tidak dapat menggunakan angka rata-rata $50$ jam milik komponen tunggal (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan target keandalan dengan dua opsi desain: (1) perpendek jadwal ganti; (2) perbaiki mutu sensor ($\lambda$ lebih kecil); atau (3) ubah blok kritis menjadi paralel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ingin $P(X_{(1)} \gt 10) \ge 0{,}90$, maka $e^{-5\lambda \cdot 10} \ge 0{,}90 \implies \lambda \le -\ln(0{,}90)/50 = 0{,}00211\text{/jam}$ (MTBF komponen minimal $474$ jam!). Latihan: hitung kebutuhan MTBF komponen untuk $n=3$ sensor seri.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengevaluasi sisi probabilistik; keputusan akhir mempertimbangkan harga komponen.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan narasi perbandingan untuk Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan sistem aman 10 jam hanya karena $E[X_{(1)}] = 10$ jam.</p>

  <p><strong>Catatan:</strong> Rekomendasi teknis harus selalu menyebut ambang peluang gagal (misal $10\%$), bukan hanya nilai rata-rata.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat ringkasan angka dan asumsi model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Mencatat ringkasan angka dan asumsi model</em> pada Bab 15: catat satu baris ringkas: $n$, distribusi komponen, $\lambda_{\min}$, $E[X_{(1)}]$, median, $t_{0{,}10}$, serta. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: ringkasan: $n=5$ seri, $\mathrm{Exp}(0{,}02\text{/jam})$, $\lambda_{\min}=0{,}10\text{/jam}$,.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Mencatat ringkasan angka dan asumsi model</em>: Catatan akhir menyimpan seluruh parameter, hasil eksak, dan peringatan asumsi agar tim dapat mereproduksi atau</li>
    <li>Prosedur kerja Bab 15 (E): Catat satu baris ringkas: $n$, distribusi komponen, $\lambda_{\min}$, $E[X_{(1)}]$, median, $t_{0{,}10}$, serta</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Lupa mencatat asumsi kebebasan komponen sehingga pengguna laporan mengira rumus tahan terhadap lonjakan); perhatikan batas (Format pencatatan tidak menggantikan laporan lengkap seperti pada Bab 18)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan akhir menyimpan seluruh parameter, hasil eksak, dan peringatan asumsi agar tim dapat mereproduksi atau memodifikasi hitungan bila $n$ atau $\lambda$ berubah (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat satu baris ringkas: $n$, distribusi komponen, $\lambda_{\min}$, $E[X_{(1)}]$, median, $t_{0{,}10}$, serta kondisi gagal sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan: $n=5$ seri, $\mathrm{Exp}(0{,}02\text{/jam})$, $\lambda_{\min}=0{,}10\text{/jam}$, $E=10$ jam, median $=6{,}93$ jam, $t_{0{,}10}=1{,}05$ jam. Latihan: buat catatan ringkas serupa untuk kasus $n=3$ sensor.</p>

  <h4>Batas Cakupan</h4>
  <p>Format pencatatan tidak menggantikan laporan lengkap seperti pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup alur satu soal cerita terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencatat asumsi kebebasan komponen sehingga pengguna laporan mengira rumus tahan terhadap lonjakan tegangan bersama.</p>

  <p><strong>Catatan:</strong> Mencantumkan batas asumsi melindungi keputusan rekayasa dari salah pakai model.</p>

  </details>

<p><strong>Catatan:</strong> Jangan pernah menggunakan rata-rata komponen tunggal untuk menentukan garansi sistem seri.</p>

</details>

<details>
<summary><h2>Bab 16: Menaksir umur terpendek</h2></summary>

<p><em>Konteks bab:</em> Bab ini membangun intuisi estimasi cepat lewat perbandingan lintas n, aproksimasi linear n*lambda*t, serta pelaporan rentang kuantil 10%–90%.</p>

  <details>
  <summary><h3>A. Pembanding cepat antara sistem $n=2, 5, 10$ seri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Pembanding cepat antara sistem $n=2, 5, 10$ seri</em> pada Bab 16: untuk $\mathrm{Exp}(\lambda)$: $E[X_{(1)}] = \frac{1}{n\lambda}$ dan $t_{0{,}10} = \frac{-\ln 0{,}9}{n\lambda}. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: dengan $\mu=50$ jam ($\lambda=0{,}02$): $n=2 \implies E=25$ jam, $t_{0{,}10}=2{,}63$ jam; $n=5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Pembanding cepat antara sistem $n=2, 5, 10$ seri</em>: Membandingkan beberapa ukuran rangkaian $n$ membantu membangun intuisi seberapa tajam penurunan umur terpendek</li>
    <li>Prosedur kerja Bab 16 (A): Untuk $\mathrm{Exp}(\lambda)$: $E[X_{(1)}] = \frac{1}{n\lambda}$ dan $t_{0{,}10} = \frac{-\ln 0{,}9}{n\lambda}</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengira umur turun hanya sebanding dengan $1/\sqrt{n}$); perhatikan batas (Berlaku pada keluarga eksponensial; pada distribusi Weibull dengan parameter bentuk $\beta \gt)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan beberapa ukuran rangkaian $n$ membantu membangun intuisi seberapa tajam penurunan umur terpendek ketika jumlah komponen seri dilipatgandakan (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\mathrm{Exp}(\lambda)$: $E[X_{(1)}] = \frac{1}{n\lambda}$ dan $t_{0{,}10} = \frac{-\ln 0{,}9}{n\lambda} \approx \frac{0{,}1054}{n\lambda}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\mu=50$ jam ($\lambda=0{,}02$): $n=2 \implies E=25$ jam, $t_{0{,}10}=2{,}63$ jam; $n=5 \implies E=10$ jam, $t_{0{,}10}=1{,}05$ jam; $n=10 \implies E=5$ jam, $t_{0{,}10}=0{,}53$ jam. Latihan: tambahkan baris $n=20$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada keluarga eksponensial; pada distribusi Weibull dengan parameter bentuk $\beta \gt 1$ laju penurunannya berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas studi kasus Bab 15 ke perbandingan lintas $n$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira umur turun hanya sebanding dengan $1/\sqrt{n}$.</p>

  <p><strong>Catatan:</strong> Hubungan kebalikan penuh $1/n$ membuat penggandaan jumlah unit seri tepat memotong separuh seluruh kuantil umur eksponensial.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran taksiran lewat batas atas $E[X_{(1)}] \le E[X]$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Memeriksa kewajaran taksiran lewat batas atas $E[X_{(1)}] \le E[X]$</em> pada Bab 16: periksa tiga pagar pengaman: (1) $0 \le E[X_{(1)}] \le E[X]$; (2) $E[X_{(1)}]$ menurun saat $n$ naik; (3) rasio. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=5, \lambda=0{,}02$: $10/6{,}93 = 1{,}4430 \approx 1{,}4427$ (lulus!).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Memeriksa kewajaran taksiran lewat batas atas $E[X_{(1)}] \le E[X]$</em>: Untuk distribusi apa pun, taksiran umur terpendek tidak boleh melebihi rata-rata satu komponen, dan untuk $n$</li>
    <li>Prosedur kerja Bab 16 (B): Periksa tiga pagar pengaman: (1) $0 \le E[X_{(1)}] \le E[X]$; (2) $E[X_{(1)}]$ menurun saat $n$ naik; (3) rasio</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menerima keluaran simulasi atau kalkulator tanpa mengecek rasio rata-rata terhadap median); perhatikan batas (Rasio $1{,}4427$ hanya berlaku untuk eksponensial, tidak untuk seragam atau normal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk distribusi apa pun, taksiran umur terpendek tidak boleh melebihi rata-rata satu komponen, dan untuk $n$ besar cenderung mendekati batas kiri daerah dukung (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga pagar pengaman: (1) $0 \le E[X_{(1)}] \le E[X]$; (2) $E[X_{(1)}]$ menurun saat $n$ naik; (3) rasio $E[X_{(1)}]/\text{median} = 1/\ln 2 \approx 1{,}4427$ pada eksponensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=5, \lambda=0{,}02$: $10/6{,}93 = 1{,}4430 \approx 1{,}4427$ (lulus!). Pada $n=10$: $5/3{,}47 = 1{,}4409$ (lulus!). Latihan: periksa apakah taksiran $E[X_{(1)}]=12$ jam, median $=11$ jam masuk akal untuk model eksponensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Rasio $1{,}4427$ hanya berlaku untuk eksponensial, tidak untuk seragam atau normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat dasar dari Bab 6.D sebagai alat validasi lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima keluaran simulasi atau kalkulator tanpa mengecek rasio rata-rata terhadap median.</p>

  <p><strong>Catatan:</strong> Rasio rata-rata terhadap median mendekati $1{,}44$ adalah ciri sidik jari sebaran eksponensial.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir $P(X_{(1)} \le t)$ dengan aproksimasi linear saat $t$ kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menaksir $P(X_{(1)} \le t)$ dengan aproksimasi linear saat $t$ kecil</em> pada Bab 16: gunakan batas galat: aproksimasi $n\lambda t$ selalu sedikit lebih besar (conservative / overestimate) daripada. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=5, \lambda=0{,}02, t=0{,}5$ jam: $n\lambda t = 0{,}0500$, nilai eksak $1 - e^{-0{,}05}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menaksir $P(X_{(1)} \le t)$ dengan aproksimasi linear saat $t$ kecil</em>: Ketika produk $n\lambda t \ll 1$ (misal $\le 0{,}1$), deret Taylor orde pertama memberi taksiran sangat rapat:</li>
    <li>Prosedur kerja Bab 16 (C): Gunakan batas galat: aproksimasi $n\lambda t$ selalu sedikit lebih besar (conservative / overestimate) daripada</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan aproksimasi $n\lambda t$ hingga menghasilkan peluang lebih dari $1$ saat $t$ besar); perhatikan batas (Jangan pernah memakai aproksimasi linear saat $n\lambda t \gt 0{,}15$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika produk $n\lambda t \ll 1$ (misal $\le 0{,}1$), deret Taylor orde pertama memberi taksiran sangat rapat: $P(X_{(1)} \le t) = 1 - e^{-n\lambda t} \approx n\lambda t$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas galat: aproksimasi $n\lambda t$ selalu sedikit lebih besar (<em>conservative / overestimate</em>) daripada nilai eksak $1 - e^{-n\lambda t}$ dengan galat sekitar $\frac{1}{2}(n\lambda t)^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=5, \lambda=0{,}02, t=0{,}5$ jam: $n\lambda t = 0{,}0500$, nilai eksak $1 - e^{-0{,}05} = 0{,}0488$ (galat $+0{,}0012$ atau $2{,}5\%$ relatif). Pada $t=5$ jam ($n\lambda t = 0{,}5$): nilai eksak $0{,}3935$ sedangkan linear memberi $0{,}5000$ (sudah terlalu meleset!). Latihan: hitung batas galat di $t=1$ jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan pernah memakai aproksimasi linear saat $n\lambda t \gt 0{,}15$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan deret eksponensial kalkulus dengan penaksiran cepat risiko gagal dini.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi $n\lambda t$ hingga menghasilkan peluang lebih dari $1$ saat $t$ besar.</p>

  <p><strong>Catatan:</strong> Sifat 'selalu sedikit melebih-lebihkan risiko' membuat rumus cepat ini aman untuk penapisan awal selama $n\lambda t \le 0{,}1$.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan taksiran umur terpendek Seragam vs Eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Membandingkan taksiran umur terpendek Seragam vs Eksponensial</em> pada Bab 16: samakan rata-rata komponen $\mu=1$: bandingkan $\mathrm{Exp}(1)$ dengan $\mathrm{Uniform}(0,2)$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=1$: keduanya $1{,}00$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Membandingkan taksiran umur terpendek Seragam vs Eksponensial</em>: Meskipun memiliki rata-rata tunggal sama, distribusi dengan massa di dekat nol (Eksponensial) dan distribusi rata</li>
    <li>Prosedur kerja Bab 16 (D): Samakan rata-rata komponen $\mu=1$: bandingkan $\mathrm{Exp}(1)$ dengan $\mathrm{Uniform}(0,2)$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menganggap hanya rata-rata tunggal yang menentukan umur sistem seri); perhatikan batas (Untuk $\mathrm{Uniform}(a, b)$ dengan $a \gt 0$, umur minimum bahkan tidak pernah turun di)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun memiliki rata-rata tunggal sama, distribusi dengan massa di dekat nol (Eksponensial) dan distribusi rata (Seragam) menghasilkan penurunan $E[X_{(1)}]$ yang berbeda seiring bertambahnya $n$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan rata-rata komponen $\mu=1$: bandingkan $\mathrm{Exp}(1)$ dengan $\mathrm{Uniform}(0,2)$. Maka $E[X_{(1)}^{\text{Exp}}] = 1/n$ sedangkan $E[X_{(1)}^{\text{Unif}}] = 2/(n+1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=1$: keduanya $1{,}00$. Untuk $n=3$: Exp $= 0{,}3333$, Unif $= 0{,}5000$. Untuk $n=5$: Exp $= 0{,}2000$, Unif $= 0{,}3333$. Untuk $n=9$: Exp $= 0{,}1000$, Unif $= 0{,}2000$. Latihan: hitung rasio Unif/Exp saat $n \to \infty$ (menuju $2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk $\mathrm{Uniform}(a, b)$ dengan $a \gt 0$, umur minimum bahkan tidak pernah turun di bawah $a$!</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan wawasan Bab 7 dan Bab 8 dalam satu tabel perbandingan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hanya rata-rata tunggal yang menentukan umur sistem seri.</p>

  <p><strong>Catatan:</strong> Bentuk ekor kiri menentukan risiko gagal dini jauh lebih kuat daripada rata-rata populasi.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun rentang aman taksiran berbasis kuantil 10% dan 90%</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menyusun rentang aman taksiran berbasis kuantil 10% dan 90%</em> pada Bab 16: pada $\mathrm{Exp}(n\lambda)$: $t_{0{,}10} = \frac{-\ln 0{,}90}{n\lambda}$ dan $t_{0{,}90} = \frac{-\ln. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $n=5, \lambda=0{,}02$ ($\lambda_{\min}=0{,}10$): $t_{0{,}10} = 1{,}05$ jam dan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menyusun rentang aman taksiran berbasis kuantil 10% dan 90%</em>: Alih-alih memberikan satu angka titik $E[X_{(1)}]$, pelaporan rentang $[t_{0{,}10}, t_{0{,}90}]$ memberi gambaran</li>
    <li>Prosedur kerja Bab 16 (E): Pada $\mathrm{Exp}(n\lambda)$: $t_{0{,}10} = \frac{-\ln 0{,}90}{n\lambda}$ dan $t_{0{,}90} = \frac{-\ln</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Melaporkan $E[X_{(1)}] \pm \mathrm{SD}$ pada eksponensial sehingga batas bawah menjadi $10 - 10 = 0$); perhatikan batas (Rentang prediksi ini mengasumsikan parameter $\lambda$ diketahui pasti tanpa galat estimasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alih-alih memberikan satu angka titik $E[X_{(1)}]$, pelaporan rentang $[t_{0{,}10}, t_{0{,}90}]$ memberi gambaran jelas mengenai ketidakpastian waktu gagal pertama (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $\mathrm{Exp}(n\lambda)$: $t_{0{,}10} = \frac{-\ln 0{,}90}{n\lambda}$ dan $t_{0{,}90} = \frac{-\ln 0{,}10}{n\lambda}$. Perhatikan rasio $t_{0{,}90} / t_{0{,}10} = \frac{\ln 10}{-\ln 0{,}90} \approx 21{,}85$!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $n=5, \lambda=0{,}02$ ($\lambda_{\min}=0{,}10$): $t_{0{,}10} = 1{,}05$ jam dan $t_{0{,}90} = 23{,}03$ jam. Artinya $80\%$ sistem seri mengalami kegagalan pertama di rentang lebar $1{,}05$ sampai $23{,}03$ jam! Latihan: hitung rentang $80\%$ untuk $n=2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rentang prediksi ini mengasumsikan parameter $\lambda$ diketahui pasti tanpa galat estimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya penyajian hasil Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan $E[X_{(1)}] \pm \mathrm{SD}$ pada eksponensial sehingga batas bawah menjadi $10 - 10 = 0$ (atau bahkan negatif untuk interval $95\%$!).</p>

  <p><strong>Catatan:</strong> Pada sebaran miring kanan, selalu gunakan kuantil $[t_{\alpha/2}, t_{1-\alpha/2}]$ daripada $\mu \pm c\sigma$.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi kumulatif peluang pada seluruh angka pembanding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Verifikasi kumulatif peluang pada seluruh angka pembanding</em> pada Bab 16: cek: (1) $t_{0{,}10} \lt t_{0{,}50} \lt E[X_{(1)}] \lt t_{0{,}90}$; (2) aproksimasi linear $\ge$ nilai eksak; (3). Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada $n=5, \lambda=0{,}02$: $1{,}05 \lt 6{,}93 \lt 10{,}00 \lt 23{,}03$ (lulus!).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Verifikasi kumulatif peluang pada seluruh angka pembanding</em>: Memastikan setiap baris perbandingan (nilai eksak, aproksimasi linear, kuantil) konsisten dan tidak melanggar</li>
    <li>Prosedur kerja Bab 16 (F): Cek: (1) $t_{0{,}10} \lt t_{0{,}50} \lt E[X_{(1)}] \lt t_{0{,}90}$; (2) aproksimasi linear $\ge$ nilai eksak; (3)</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Melewatkan perbandingan $t_{0{,}50}$ dan $E[X_{(1)}]$ sehingga tak sadar salah memakai $\ln 2$); perhatikan batas (Audit ini fokus pada konsistensi internal sebelum merangkum semuanya dalam tabel Bab 17)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memastikan setiap baris perbandingan (nilai eksak, aproksimasi linear, kuantil) konsisten dan tidak melanggar monotonisitas terhadap $n$ maupun $t$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: (1) $t_{0{,}10} \lt t_{0{,}50} \lt E[X_{(1)}] \lt t_{0{,}90}$; (2) aproksimasi linear $\ge$ nilai eksak; (3) semua nilai turun ketika $n$ naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=5, \lambda=0{,}02$: $1{,}05 \lt 6{,}93 \lt 10{,}00 \lt 23{,}03$ (lulus!). Latihan: terapkan urutan pengecekan yang sama untuk baris $n=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit ini fokus pada konsistensi internal sebelum merangkum semuanya dalam tabel Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 16 ke sintesis tabel Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan perbandingan $t_{0{,}50}$ dan $E[X_{(1)}]$ sehingga tak sadar salah memakai $\ln 2$.</p>

  <p><strong>Catatan:</strong> Satu baris ketaksamaan empat kuantil adalah pagar verifikasi lengkap untuk setiap model eksponensial.</p>

  </details>

<p><strong>Catatan:</strong> Aproksimasi linear aman digunakan selama n*lambda*t tidak melampaui 0,1.</p>

</details>

<details>
<summary><h2>Bab 17: Tabel sebaran urutan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merangkum seluruh rumus utama dan satu tabel numerik acuan lengkap n=4 untuk Uniform(0,1) dan Eksponensial(0,5).</p>

  <details>
  <summary><h3>A. Kolom identitas peringkat dan syarat distribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Kolom identitas peringkat dan syarat distribusi</em> pada Bab 17: definisikan 3 kolom kunci pertama: (1) Statistik/Urutan ($X_{(1)}, X_{(n)}, X_{(k)}, M_n, R, (X_{(i)}, X_{(j)})$);. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: contoh baris pertama: $X_{(1)}$ (Minimum) | i.i.d. kontinu, $n \ge 1$ | $1 - [1-F(x)]^n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Kolom identitas peringkat dan syarat distribusi</em>: Tabel rangkuman statistik urutan menyatukan seluruh rumus inti dari Bab 2–11 agar mudah dirujuk tanpa</li>
    <li>Prosedur kerja Bab 17 (A): Definisikan 3 kolom kunci pertama: (1) Statistik/Urutan ($X_{(1)}, X_{(n)}, X_{(k)}, M_n, R, (X_{(i)}, X_{(j)})$);</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Tidak mencantumkan syarat domain ($x \lt y$ atau $r \ge 0$) pada tabel rumus); perhatikan batas (Hanya memuat rumus eksak tertutup untuk sampel i.i.d. kontinu)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel rangkuman statistik urutan menyatukan seluruh rumus inti dari Bab 2–11 agar mudah dirujuk tanpa membolak-balik halaman (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan 3 kolom kunci pertama: (1) Statistik/Urutan ($X_{(1)}, X_{(n)}, X_{(k)}, M_n, R, (X_{(i)}, X_{(j)})$); (2) Asumsi/Domain; (3) CDF $F(\cdot)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris pertama: $X_{(1)}$ (Minimum) | i.i.d. kontinu, $n \ge 1$ | $1 - [1-F(x)]^n$. Baris kedua: $X_{(n)}$ (Maksimum) | i.i.d. kontinu | $[F(x)]^n$. Latihan: lengkapi baris untuk $X_{(k)}$ dan $R$ seragam.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memuat rumus eksak tertutup untuk sampel i.i.d. kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengonsolidasi seluruh hasil Bab 1–11 dalam satu referensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak mencantumkan syarat domain ($x \lt y$ atau $r \ge 0$) pada tabel rumus.</p>

  <p><strong>Catatan:</strong> Tabel tanpa syarat domain rawan disalahgunakan di luar batas berlakunya.</p>

  </details>

  <details>
  <summary><h3>B. Kolom densitas, harapan, dan varian utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Kolom densitas, harapan, dan varian utama</em> pada Bab 17: tambahkan 3 kolom berikut: (4) Densitas $f(\cdot)$; (5) Harapan khusus $\mathrm{Uniform}(0,1)$ dan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: baris $U_{(k)}$: $f = \mathrm{Beta}(k, n-k+1)$, $E = \frac{k}{n+1}$, $\mathrm{Var} =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Kolom densitas, harapan, dan varian utama</em>: Menyandingkan rumus umum dengan dua kasus acuan (Uniform dan Eksponensial) memperlihatkan dengan jelas kapan rumus</li>
    <li>Prosedur kerja Bab 17 (B): Tambahkan 3 kolom berikut: (4) Densitas $f(\cdot)$; (5) Harapan khusus $\mathrm{Uniform}(0,1)$ dan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mencampuradukkan rumus $\mathrm{Uniform}(0,1)$ dengan $\mathrm{Uniform}(a,b)$ tanpa tanda skala $(b-a)$); perhatikan batas (Momen umum sebaran Normal atau lainnya tidak memiliki bentuk aljabar sederhana untuk $n$ umum)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyandingkan rumus umum dengan dua kasus acuan (Uniform dan Eksponensial) memperlihatkan dengan jelas kapan rumus tertutup tersedia (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan 3 kolom berikut: (4) Densitas $f(\cdot)$; (5) Harapan khusus $\mathrm{Uniform}(0,1)$ dan $\mathrm{Exp}(\lambda)$; (6) Varian khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris $U_{(k)}$: $f = \mathrm{Beta}(k, n-k+1)$, $E = \frac{k}{n+1}$, $\mathrm{Var} = \frac{k(n-k+1)}{(n+1)^2(n+2)}$. Baris $\mathrm{Exp}(\lambda)$: $E[X_{(k)}] = \frac{1}{\lambda}\sum_{j=1}^k \frac{1}{n-j+1}$, $\mathrm{Var} = \frac{1}{\lambda^2}\sum_{j=1}^k \frac{1}{(n-j+1)^2}$. Latihan: isi kolom harapan dan varian untuk rentang $R$.</p>

  <h4>Batas Cakupan</h4>
  <p>Momen umum sebaran Normal atau lainnya tidak memiliki bentuk aljabar sederhana untuk $n$ umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi utama pengerjaan ulang Bab 13–14 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus $\mathrm{Uniform}(0,1)$ dengan $\mathrm{Uniform}(a,b)$ tanpa tanda skala $(b-a)$.</p>

  <p><strong>Catatan:</strong> Beri catatan kaki tebal untuk penskalaan linear $X = a + (b-a)U$.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian penuh tabel numerik $n=4$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Contoh pengisian penuh tabel numerik $n=4$</em> pada Bab 17: isi empat baris $k=1,2,3,4$ dan baris total $\sum E[X_{(k)}]$ serta baris rentang $R=X_{(4)}-X_{(1)}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: untuk $\mathrm{Uniform}(0,1), n=4$: $E = (0{,}20;\, 0{,}40;\, 0{,}60;\, 0{,}80)$ (jumlah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Contoh pengisian penuh tabel numerik $n=4$</em>: Mengisi tabel untuk satu ukuran sampel acuan ($n=4$) memungkinkan pembaca melihat langsung pola kenaikan harapan</li>
    <li>Prosedur kerja Bab 17 (C): Isi empat baris $k=1,2,3,4$ dan baris total $\sum E[X_{(k)}]$ serta baris rentang $R=X_{(4)}-X_{(1)}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menyalin nilai $\mathrm{Var}(U_{(k)})$ ke kolom $\mathrm{Exp}(0{,}5)$ atau lupa mengalikan faktor); perhatikan batas (Angka dibulatkan 4 desimal; selisih $0{,}0001$ pada jumlah adalah pembulatan semata)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengisi tabel untuk satu ukuran sampel acuan ($n=4$) memungkinkan pembaca melihat langsung pola kenaikan harapan dan perbandingan varian antar peringkat (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi empat baris $k=1,2,3,4$ dan baris total $\sum E[X_{(k)}]$ serta baris rentang $R=X_{(4)}-X_{(1)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\mathrm{Uniform}(0,1), n=4$: $E = (0{,}20;\, 0{,}40;\, 0{,}60;\, 0{,}80)$ (jumlah $2{,}00$), $E[R]=0{,}60$, $\mathrm{Var}(R)=0{,}0400$. Untuk $\mathrm{Exp}(0{,}5), n=4$: $E = (0{,}5000;\, 1{,}1667;\, 2{,}1667;\, 4{,}1667)$ (jumlah $8{,}0001$), $\mathrm{Var} = (0{,}2500;\, 0{,}6944;\, 1{,}6944;\, 5{,}6944)$, $E[R]=3{,}6667$, $\mathrm{Var}(R)=5{,}4444$. Latihan: buat tabel serupa untuk $n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Angka dibulatkan 4 desimal; selisih $0{,}0001$ pada jumlah adalah pembulatan semata.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh angka diambil langsung dari hasil terverifikasi Bab 7, Bab 8, dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai $\mathrm{Var}(U_{(k)})$ ke kolom $\mathrm{Exp}(0{,}5)$ atau lupa mengalikan faktor $1/\lambda^2 = 4$.</p>

  <p><strong>Catatan:</strong> Menyimpan satu tabel acuan $n=4$ yang sudah 100% terverifikasi menjadi standar cek visual cepat.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi baris dan kolom tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Memeriksa konsistensi baris dan kolom tabel</em> pada Bab 17: verifikasi: (1) $\sum_{k=1}^n E[X_{(k)}] = n E[X]$; (2) $E[X_{(1)}] \lt \dots \lt E[X_{(n)}]$; (3) $E[R] =. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: pada tabel $\mathrm{Exp}(0{,}5), n=4$: jumlah $8{,}0001 \approx 4 \times 2 = 8{,}0000$; urutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Memeriksa konsistensi baris dan kolom tabel</em>: Setiap tabel momen statistik urutan yang selesai diisi harus lulus tiga uji: konservasi jumlah harapan,</li>
    <li>Prosedur kerja Bab 17 (D): Verifikasi: (1) $\sum_{k=1}^n E[X_{(k)}] = n E[X]$; (2) $E[X_{(1)}] \lt \dots \lt E[X_{(n)}]$; (3) $E[R] =</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengabaikan uji jumlah baris karena merasa rumus tiap sel sudah benar); perhatikan batas (Uji pengurangan varian hanya sah untuk Eksponensial, bukan untuk Seragam)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tabel momen statistik urutan yang selesai diisi harus lulus tiga uji: konservasi jumlah harapan, monotonisitas $E$, dan batas $\mathrm{Var}(R)$ (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: (1) $\sum_{k=1}^n E[X_{(k)}] = n E[X]$; (2) $E[X_{(1)}] \lt \dots \lt E[X_{(n)}]$; (3) $E[R] = E[X_{(n)}] - E[X_{(1)}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel $\mathrm{Exp}(0{,}5), n=4$: jumlah $8{,}0001 \approx 4 \times 2 = 8{,}0000$; urutan naik tegas; $E[R] = 4{,}1667 - 0{,}5000 = 3{,}6667$. Latihan: cek pula bahwa $\mathrm{Var}(R) = 5{,}4444 = \mathrm{Var}(X_{(4)}) - \mathrm{Var}(X_{(1)}) = 5{,}6944 - 0{,}2500$ (khas Eksponensial!).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji pengurangan varian hanya sah untuk Eksponensial, bukan untuk Seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan disiplin audit dari Bab 6.B dan Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji jumlah baris karena merasa rumus tiap sel sudah benar.</p>

  <p><strong>Catatan:</strong> Satu angka yang salah salin pada satu sel akan langsung memicu gagal uji jumlah baris.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi rumus CDF seluruh baris tabel pada titik uji</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Verifikasi rumus CDF seluruh baris tabel pada titik uji</em> pada Bab 17: substitusi $F(x_0)=0{,}5$ dan $n=4$: $F_{(1)}=0{,}9375$, $F_{(2)}=0{,}6875$, $F_{(3)}=0{,}3125$, $F_{(4)}=0{,}0625$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: cek simetri: $0{,}9375+0{,}0625=1{,}0000$ dan $0{,}6875+0{,}3125=1{,}0000$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Verifikasi rumus CDF seluruh baris tabel pada titik uji</em>: Uji numerik seluruh rumus CDF di tabel referensi pada satu titik $F(x_0)=0{,}5$ menjamin tidak ada kesalahan</li>
    <li>Prosedur kerja Bab 17 (E): Substitusi $F(x_0)=0{,}5$ dan $n=4$: $F_{(1)}=0{,}9375$, $F_{(2)}=0{,}6875$, $F_{(3)}=0{,}3125$, $F_{(4)}=0{,}0625$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menutup buku dengan tabel ringkasan yang belum pernah diuji numerik); perhatikan batas (Berlaku untuk semua $F$ kontinu pada median populasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji numerik seluruh rumus CDF di tabel referensi pada satu titik $F(x_0)=0{,}5$ menjamin tidak ada kesalahan pangkat atau indeks pada ringkasan akhir buku (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $F(x_0)=0{,}5$ dan $n=4$: $F_{(1)}=0{,}9375$, $F_{(2)}=0{,}6875$, $F_{(3)}=0{,}3125$, $F_{(4)}=0{,}0625$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek simetri: $0{,}9375+0{,}0625=1{,}0000$ dan $0{,}6875+0{,}3125=1{,}0000$. Seluruh baris lulus sempurna. Latihan: jalankan uji sama pada $F(x_0)=0{,}5, n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk semua $F$ kontinu pada median populasi.</p>

  <h4>Keterkaitan</h4>
  <p>Gerbang akhir sebelum kajian kasus layanan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup buku dengan tabel ringkasan yang belum pernah diuji numerik.</p>

  <p><strong>Catatan:</strong> Tabel yang sudah lulus uji titik siap langsung dipakai dalam penyusunan naskah final maupun laporan teknis.</p>

  </details>

<p><strong>Catatan:</strong> Tabel referensi wajib lulus uji konservasi jumlah harapan dan uji titik F(x)=0,5.</p>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus waktu tunggu terakhir layanan</h2></summary>

<p><em>Konteks bab:</em> Bab ini menutup buku dengan kajian kasus penuh lima loket pemrosesan paralel, perhitungan SLA 15 menit, analisis rentang, dan laporan keputusan.</p>

  <details>
  <summary><h3>A. Membaca data lima loket pemrosesan paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Membaca data lima loket pemrosesan paralel</em> pada Bab 18: identifikasi: peubah pertama selesai $X_{(1)}$ (meja pertama kosong) dan peubah terakhir selesai $X_{(5)}$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: catat target layanan (SLA): berapa peluang seluruh kelompok selesai dalam $15$ menit, berapa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Membaca data lima loket pemrosesan paralel</em>: Sebuah pusat layanan memproses satu kelompok berisi $n=5$ berkas secara paralel pada $5$ meja terpisah mulai pukul</li>
    <li>Prosedur kerja Bab 18 (A): Identifikasi: peubah pertama selesai $X_{(1)}$ (meja pertama kosong) dan peubah terakhir selesai $X_{(5)}$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menggunakan rata-rata tunggal ($5$ menit) sebagai perkiraan selesainya seluruh kelompok $5$ berkas); perhatikan batas (Tidak memodelkan antrean berurutan (teori antrean M/M/c berada di luar cakupan))</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah pusat layanan memproses satu kelompok berisi $n=5$ berkas secara paralel pada $5$ meja terpisah mulai pukul $09{,}00$. Waktu layanan tiap meja dimodelkan i.i.d. $\mathrm{Exp}(\lambda = 0{,}2\text{/menit})$ (rata-rata $5$ menit per berkas). Pelanggan kelompok baru dapat meninggalkan gedung setelah <em>semua</em> berkas selesai, yaitu pada waktu $X_{(5)}$ (Bertsekas &amp; Tsitsiklis, 2008).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi: peubah pertama selesai $X_{(1)}$ (meja pertama kosong) dan peubah terakhir selesai $X_{(5)}$ (seluruh kelompok tuntas), dengan $n=5$ dan $\lambda=0{,}2\text{/menit}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Catat target layanan (SLA): berapa peluang seluruh kelompok selesai dalam $15$ menit, berapa rata-rata waktu tunggu total, dan kapan meja pertama biasanya sudah kosong. Latihan: ubah konteks ke $n=5$ unduhan paralel dengan rata-rata $5$ detik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan antrean berurutan (teori antrean M/M/c berada di luar cakupan).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh alat Buku 14 (Bab 2, 3, 8, 9, 17) pada satu masalah utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata tunggal ($5$ menit) sebagai perkiraan selesainya seluruh kelompok $5$ berkas.</p>

  <p><strong>Catatan:</strong> Perbedaan antara waktu selesai satu berkas dan waktu selesai berkas terakhir bisa lebih dari dua kali lipat!</p>

  </details>

  <details>
  <summary><h3>B. Menghitung $X_{(1)}$, $X_{(5)}$, dan peluang memenuhi SLA 15 menit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menghitung $X_{(1)}$, $X_{(5)}$, dan peluang memenuhi SLA 15 menit</em> pada Bab 18: $E[X_{(1)}] = \frac{1}{5(0{,}2)}$, $E[X_{(5)}] = \frac{H_5}{0{,}2}$, $P(X_{(5)} \le t) = (1-e^{-0{,}2t})^5$, dan. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: hasil terhitung: meja pertama kosong rata-rata di $E[X_{(1)}] = 1{,}00$ menit; seluruh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menghitung $X_{(1)}$, $X_{(5)}$, dan peluang memenuhi SLA 15 menit</em>: Dengan model $\mathrm{Exp}(0{,}2\text{/menit})$ dan $n=5$, seluruh metrik kunci dapat dihitung secara eksak tanpa</li>
    <li>Prosedur kerja Bab 18 (B): $E[X_{(1)}] = \frac{1}{5(0{,}2)}$, $E[X_{(5)}] = \frac{H_5}{0{,}2}$, $P(X_{(5)} \le t) = (1-e^{-0{,}2t})^5$, dan</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menghitung $(1 - e^{-15})^5$ karena lupa mengalikan $\lambda = 0{,}2$ ke dalam eksponen); perhatikan batas (Perhitungan mengasumsikan seluruh $5$ meja mulai tepat serentak tanpa jeda administrasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan model $\mathrm{Exp}(0{,}2\text{/menit})$ dan $n=5$, seluruh metrik kunci dapat dihitung secara eksak tanpa simulasi (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>$E[X_{(1)}] = \frac{1}{5(0{,}2)}$, $E[X_{(5)}] = \frac{H_5}{0{,}2}$, $P(X_{(5)} \le t) = (1-e^{-0{,}2t})^5$, dan $\mathrm{Var}(X_{(5)}) = \frac{1}{0{,}04}\sum_{m=1}^5 \frac{1}{m^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terhitung: meja pertama kosong rata-rata di $E[X_{(1)}] = 1{,}00$ menit; seluruh kelompok selesai rata-rata di $E[X_{(5)}] = 5(1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5}) = 5(2{,}2833) = 11{,}4167$ menit; peluang memenuhi SLA $15$ menit adalah $P(X_{(5)} \le 15) = (1 - e^{-3})^5 = (0{,}9502)^5 = 0{,}7746$ ($77{,}46\%$); peluang melewati $15$ menit sebesar $22{,}54\%$. Latihan: hitung $P(X_{(5)} \le 20)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan seluruh $5$ meja mulai tepat serentak tanpa jeda administrasi.</p>

  <h4>Keterkaitan</h4>
  <p>Puncak terapan dari rumus Bab 8.B dan Bab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $(1 - e^{-15})^5$ karena lupa mengalikan $\lambda = 0{,}2$ ke dalam eksponen.</p>

  <p><strong>Catatan:</strong> Cek satuan: $\lambda t = 0{,}2\,\text{menit}^{-1} \times 15\,\text{menit} = 3$ (tak berdimensi, benar).</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan beban ketimpangan dan rentang penyelesaian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menyimpulkan beban ketimpangan dan rentang penyelesaian</em> pada Bab 18: hitung $E[R] = E[X_{(5)}] - E[X_{(1)}] = \frac{H_4}{\lambda}$ dan bandingkan dengan $E[X_{(5)}]$. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: rata-rata waktu tunggu sejak meja pertama kosong hingga terakhir selesai adalah $E[R] =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menyimpulkan beban ketimpangan dan rentang penyelesaian</em>: Rentang $R = X_{(5)} - X_{(1)}$ mengukur berapa lama meja yang pertama selesai harus menganggur (atau menunggu)</li>
    <li>Prosedur kerja Bab 18 (C): Hitung $E[R] = E[X_{(5)}] - E[X_{(1)}] = \frac{H_4}{\lambda}$ dan bandingkan dengan $E[X_{(5)}]$</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menyalahkan kinerja rata-rata meja ($5$ menit) padahal keterlambatan kelompok muncul murni dari variasi); perhatikan batas (Jika staf dari meja kosong dapat langsung membantu meja lambat, asumsi kebebasan tidak lagi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang $R = X_{(5)} - X_{(1)}$ mengukur berapa lama meja yang pertama selesai harus menganggur (atau menunggu) sebelum berkas terakhir rampung (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E[R] = E[X_{(5)}] - E[X_{(1)}] = \frac{H_4}{\lambda}$ dan bandingkan dengan $E[X_{(5)}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata waktu tunggu sejak meja pertama kosong hingga terakhir selesai adalah $E[R] = 11{,}4167 - 1{,}0000 = 10{,}4167$ menit ($91\%$ dari total waktu kelompok!). Ini menunjukkan adanya 'efek ekor satu berkas lambat' yang kuat. Latihan: hitung rasio $E[R]/E[X_{(5)}]$ untuk $n=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika staf dari meja kosong dapat langsung membantu meja lambat, asumsi kebebasan tidak lagi berlaku.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis rentang Bab 9.C ke wawasan manajemen operasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kinerja rata-rata meja ($5$ menit) padahal keterlambatan kelompok muncul murni dari variasi statistik urutan maksimum.</p>

  <p><strong>Catatan:</strong> Mengenali efek ekor membantu manajer fokus memangkas waktu berkas terpanjang alih-alih sekadar mempercepat rata-rata.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas berbasis angka dan opsi perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Menyusun laporan ringkas berbasis angka dan opsi perbaikan</em> pada Bab 18: susun laporan 4 bagian: (1) Ringkasan masalah &amp; asumsi; (2) Tabel metrik utama ($X_{(1)}, X_{(5)}, R$, SLA);. Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: opsi perbaikan kuantitatif: agar SLA $15$ menit tercapai $\ge 90\%$, diperlukan $(1 -.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Menyusun laporan ringkas berbasis angka dan opsi perbaikan</em>: Laporan singkat memadukan angka eksak, uji batas, dan rekomendasi yang dapat langsung dievaluasi secara operasional</li>
    <li>Prosedur kerja Bab 18 (D): Susun laporan 4 bagian: (1) Ringkasan masalah &amp; asumsi; (2) Tabel metrik utama ($X_{(1)}, X_{(5)}, R$, SLA);</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Menyajikan rekomendasi 'percepat layanan' tanpa angka target menit rata-rata yang terukur); perhatikan batas (Tidak membahas pemodelan biaya staf tambahan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan singkat memadukan angka eksak, uji batas, dan rekomendasi yang dapat langsung dievaluasi secara operasional (Grinstead &amp; Snell, 2012).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun laporan 4 bagian: (1) Ringkasan masalah &amp; asumsi; (2) Tabel metrik utama ($X_{(1)}, X_{(5)}, R$, SLA); (3) Risiko ekor &amp; ketimpangan; (4) Dua opsi perbaikan terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Opsi perbaikan kuantitatif: agar SLA $15$ menit tercapai $\ge 90\%$, diperlukan $(1 - e^{-\lambda \cdot 15})^5 \ge 0{,}90 \implies 1 - e^{-15\lambda} \ge 0{,}9791 \implies \lambda \ge 0{,}258\text{/menit}$ (rata-rata layanan diturunkan dari $5{,}00$ menit ke $\le 3{,}88$ menit). Latihan: hitung target rata-rata bila SLA dilonggarkan ke $20$ menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan biaya staf tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh penulisan analisis terapan untuk pembaca buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan rekomendasi 'percepat layanan' tanpa angka target menit rata-rata yang terukur.</p>

  <p><strong>Catatan:</strong> Menyelesaikan balik persamaan SLA mengubah analisis probabilitas menjadi target operasional yang konkret.</p>

  </details>

  <details>
  <summary><h3>E. Audit akhir seluruh studi kasus dan catatan penutup seri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai <em>Audit akhir seluruh studi kasus dan catatan penutup seri</em> pada Bab 18: periksa: (1) $E[X_{(1)}] \lt E[X] \lt E[X_{(5)}]$; (2) $E[R] = E[X_{(5)}] - E[X_{(1)}]$; (3) $0 \le P(\text{SLA}). Keberhasilan diukur dari ketepatan penerapan pada kasus seperti: cek: $1{,}00 \lt 5{,}00 \lt 11{,}4167$; $10{,}4167 = 11{,}4167 - 1{,}00$; $P(\text{SLA}) =.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inti konsep <em>Audit akhir seluruh studi kasus dan catatan penutup seri</em>: Verifikasi akhir memastikan seluruh angka pada kajian kasus lulus identitas konservasi, batas peluang, dan siap</li>
    <li>Prosedur kerja Bab 18 (E): Periksa: (1) $E[X_{(1)}] \lt E[X] \lt E[X_{(5)}]$; (2) $E[R] = E[X_{(5)}] - E[X_{(1)}]$; (3) $0 \le P(\text{SLA})</li>
    <li>Waspada &amp; batas cakupan: hindari kekeliruan (Mengabaikan pemeriksaan batas satuan saat memindahkan angka ke ringkasan eksekutif); perhatikan batas (Menutup seluruh rangkaian Buku 14 tanpa mengulang materi transformasi Jacobian Buku 15)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi akhir memastikan seluruh angka pada kajian kasus lulus identitas konservasi, batas peluang, dan siap disambungkan ke buku berikutnya (Buku 15: Transformasi Variabel Acak) (Feller, 1968).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa: (1) $E[X_{(1)}] \lt E[X] \lt E[X_{(5)}]$; (2) $E[R] = E[X_{(5)}] - E[X_{(1)}]$; (3) $0 \le P(\text{SLA}) \le 1$; (4) satuan konsisten di seluruh laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: $1{,}00 \lt 5{,}00 \lt 11{,}4167$; $10{,}4167 = 11{,}4167 - 1{,}00$; $P(\text{SLA}) = 0{,}7746 \in [0,1]$. Seluruh cek lulus! Latihan: tulis satu paragraf transisi yang mengantar pembaca dari statistik urutan menuju transformasi umum pada Buku 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 14 tanpa mengulang materi transformasi Jacobian Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke Buku 15 (Transformasi Variabel Acak).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan batas satuan saat memindahkan angka ke ringkasan eksekutif.</p>

  <p><strong>Catatan:</strong> Buku 14 siap digunakan sebagai rujukan produksi penuh untuk statistik urutan tingkat dasar hingga terapan.</p>

  </details>

<p><strong>Catatan:</strong> Peningkatan SLA kelompok paralel menuntut perbaikan waktu berkas terpanjang, bukan sekadar rata-rata.</p>

</details>

<h2>Daftar Rujukan</h2>
<ol>
  <li>Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific.</li>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC.</li>
  <li>Feller, W. (1968). <em>An Introduction to Probability Theory and Its Applications</em> (Vol. 1, 3rd ed.). Wiley.</li>
  <li>Grinstead, C. M., &amp; Snell, J. L. (2012). <em>Introduction to Probability</em> (2nd rev. ed.). American Mathematical Society.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (10th ed.). Pearson.</li>
</ol>
