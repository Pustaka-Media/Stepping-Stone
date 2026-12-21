<h1>Martingale Diskret: Pengantar</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> martingale diskret — definisi formal, filtrasi dan informasi, ekspektasi bersyarat, submartingale dan supermartingale, transformasi strategi taruhan, waktu berhenti, Teorema Pemberhentian Opsional, serta contoh klasik termasuk jalan acak dan guci Polya. Martingale kontinu-waktu menjadi milik jenjang lanjut S2, rantai Markov dan jalan acak umum menjadi milik rumpun 05, sedangkan hukum bilangan besar dan teorema batas pusat menjadi milik Buku 18–21.</p>


<details>
<summary><h2>Bab 1: Gagasan martingale</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperkenalkan intuisi permainan adil dalam waktu diskret: kekayaan yang diharapkan di masa depan sama persis dengan kekayaan saat ini berdasarkan seluruh informasi masa lalu.</p>

  <details>
  <summary><h3>A. Intuisi permainan adil dan harapan kekayaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep dasar proses stokastik waktu diskret yang mencerminkan permainan adil tanpa keuntungan tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna kekayaan saat ini sebagai prediksi terbaik untuk periode berikutnya.</li>
    <li>Perbandingan proses beruntung, adil, dan merugikan.</li>
    <li>Peran riwayat pengamatan masa lalu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara intuitif, barisan peubah acak $(M_n)_{n \ge 0}$ adalah martingale jika harapan nilai berikutnya $M_{n+1}$ dengan mengetahui seluruh riwayat hingga waktu $n$ sama persis dengan $M_n$ (Williams, 1991; Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis selisih langkah $\Delta M_{n+1} = M_{n+1} - M_n$. Sifat adil menuntut $E[\Delta M_{n+1} \mid \text{riwayat } n] = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang pemain melempar koin adil dan menang Rp10.000 jika angka, kalah Rp10.000 jika gambar. Saat saldo $M_3 = \text{Rp50.000}$, harapan saldo $M_4$ adalah $0{,}5(60.000) + 0{,}5(40.000) = \text{Rp50.000}$. Latihan: hitung harapan saldo berikutnya bila peluang menang hanya $0{,}45$ (Rp49.000, bukan martingale).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif waktu diskret; definisi formal berbasis filtrasi dibahas pada Bab 2–4.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan jalan acak sederhana dari rumpun 05 ke kerangka martingale.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap proses dengan rata-rata tak bersyarat konstan $E[M_n]=c$ otomatis merupakan martingale.</p>

  <p><strong>Catatan:</strong> Harapan tak bersyarat konstan adalah syarat perlu, tetapi bukan syarat cukup.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan proses diskret dan prediksi satu langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antara harapan satu langkah ke depan dengan jalur realisasi acak yang tetap berfluktuasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks waktu diskret $n=0,1,2,\dots$ sebagai nomor putaran.</li>
    <li>Perbedaan nilai ekspektasi terhadap jalur sampel tunggal.</li>
    <li>Sifat ketidakpastian jangka panjang meski rata-rata tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun $E[M_{n+1} \mid \mathcal{F}_n] = M_n$, varian $M_n$ tetap dapat tumbuh seiring waktu $n$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu langkah: periksa apakah $M_n$ hanya bergerak naik-turun di sekitar posisi terkini tanpa kecenderungan (drift) sistematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada koin adil dengan taruhan $1$ per putaran dan $M_0=0$, nilai harapan $E[M_{100}]=0$, namun simpangan baku saldo adalah $\sqrt{100}=10$ sehingga saldo lazim berada di antara $-20$ dan $+20$. Latihan: hitung simpangan baku saldo setelah $n=400$ putaran ($20$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas parameter waktu diskret berindeks bilangan bulat tak negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi fluktuasi sebelum masuk ke teorema pemberhentian opsional Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa saldo martingale pasti selalu tetap dekat dengan saldo awal.</p>

  <p><strong>Catatan:</strong> Martingale menjaga titik tengah harapan, bukan mencegah ayunan besar.</p>
  </details>

  <details>
  <summary><h3>C. Contoh awal saldo pemain dan harga aset ideal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi contoh fenomena nyata yang dimodelkan secara ideal sebagai martingale diskret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saldo pemain pada taruhan koin adil.</li>
    <li>Model harga aset ideal tanpa premi risiko dan biaya transaksi.</li>
    <li>Rasio bola berwarna pada guci Polya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam teori probabilitas terapan, model harga diskret $S_n$ dengan imbal hasil diharapkan nol memenuhi $E[S_{n+1}\mid\mathcal{F}_n]=S_n$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi: (1) tetapkan besaran yang dipantau; (2) periksa apakah informasi masa lalu tidak memberi keuntungan arah; (3) uji apakah rata-rata perubahan bersyarat nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saham berharga $100$ yang esok hari berpeluang $0{,}5$ naik menjadi $120$ dan $0{,}5$ turun menjadi $80$ memiliki $E[S_1\mid S_0]=100$ sehingga adil. Latihan: periksa apakah saham dengan hasil $\{110, 95\}$ berpeluang $\{0{,}5; 0{,}5\}$ merupakan martingale (bukan, $E=102{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya ilustrasi probabilistik diskret; tidak membahas penetapan harga opsi Black-Scholes kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas secara aljabar pada Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pasar keuangan nyata bebas dari biaya transaksi dan premi risiko.</p>

  <p><strong>Catatan:</strong> Model martingale adalah tolok ukur teoritis hipotesis pasar efisien.</p>
  </details>

  <details>
  <summary><h3>D. Tiga syarat konseptual agar proses adil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum ketiga syarat utama martingale dalam bahasa sehari-hari sebelum memformalkannya di Bab 4.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterukuran: nilai saat ini diketahui dari riwayat saat ini.</li>
    <li>Keterintegralan: rata-rata nilai mutlak berhingga.</li>
    <li>Keadilan: harapan bersyarat nilai esok sama dengan nilai hari ini.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap definisi martingale diskret selalu menuntut tiga pilar: adaptasi terhadap informasi, integrabilitas $E[|M_n|]\lt\infty$, dan sifat harapan bersyarat $E[M_{n+1}\mid\mathcal{F}_n]=M_n$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tiga pertanyaan uji: (1) Apakah $M_n$ diketahui di waktu $n$? (2) Apakah $E[|M_n|]\lt\infty$? (3) Apakah $E[M_{n+1}\mid\mathcal{F}_n]=M_n$?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proses $M_n = X_{n+1}$ (nilai lemparan besok) melanggar syarat (1) karena belum diketahui di waktu $n$. Proses dengan distribusi Cauchy melanggar syarat (2) karena tidak memiliki nilai harapan berhingga. Latihan: tentukan syarat mana yang dilanggar oleh $M_n = n + S_n$ (syarat 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi konseptual; notasi teknis $\sigma$-aljabar disampaikan pada Bab 2–4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka utama tabel pemeriksaan sifat pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa syarat integrabilitas $E[|M_n|]\lt\infty$ sebelum menulis harapan bersyarat.</p>

  <p><strong>Catatan:</strong> Tanpa integrabilitas, ungkapan $E[M_{n+1}\mid\mathcal{F}_n]$ bahkan tidak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>E. Peran sejarah pengamatan dibandingkan independensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa martingale tetap sah meskipun kenaikan antar waktu saling bergantung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh taruhan yang nilainya bergantung pada saldo saat ini.</li>
    <li>Syarat ortogonalitas kenaikan martingale.</li>
    <li>Mengapa martingale lebih luas daripada jumlah peubah bebas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap martingale, besarnya taruhan di putaran $n+1$ boleh bergantung pada riwayat $\mathcal{F}_n$, asalkan perubahan bersyarat tetap berharapan nol (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketergantungan: bila ukuran taruhan $c_n$ diketahui di waktu $n$, maka $E[c_n \xi_{n+1}\mid\mathcal{F}_n] = c_n E[\xi_{n+1}\mid\mathcal{F}_n] = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemain bertaruh setengah dari saldonya pada koin adil ($M_{n+1}=M_n + 0{,}5 M_n \xi_{n+1}$ dengan $\xi_{n+1}=\pm 1$). Perubahan jelas bergantung pada $M_n$, namun $E[M_{n+1}\mid M_n] = M_n$ tetap terpenuhi. Latihan: cek sifat martingale untuk taruhan tetap $1$ pada koin adil.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh sederhana diskret tanpa kalkulus stokastik Itô.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar analisis strategi penggandaan taruhan pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap martingale wajib memiliki kenaikan yang saling bebas (i.i.d.).</p>

  <p><strong>Catatan:</strong> Sifat adil jauh lebih umum daripada kebebasan statistik.</p>
  </details>

  <details>
  <summary><h3>F. Audit awal intuisi permainan adil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sejumlah skenario sederhana untuk membedakan mana yang martingale, mana yang bukan, dan alasannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji perubahan saldo satu langkah pada tiga skenario.</li>
    <li>Penentuan apakah ada bias naik atau bias turun.</li>
    <li>Pencatatan alasan teknis singkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan awal satu langkah menggunakan tabel kemungkinan hasil bersih membantu menyaring kesalahan intuisi sebelum perhitungan panjang (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\sum p_i \Delta m_i$ bersyarat pada keadaan $n$: nol berarti adil, positif berarti menguntungkan, negatif berarti merugikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dadu adil dengan aturan menang $+3$ jika keluar $\{5,6\}$ dan kalah $-1{,}5$ jika keluar $\{1,2,3,4\}$ memiliki $E[\Delta] = (2/6)(3) + (4/6)(-1{,}5) = 1 - 1 = 0$ (adil). Latihan: uji aturan menang $+4$ untuk $\{6\}$ dan kalah $-1$ untuk $\{1,2,3,4,5\}$ ($E[\Delta]=-1/6$, merugikan).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus diskret berhingga pada satu putaran.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun kebiasaan verifikasi yang dipakai hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dari $\{+3, -1{,}5\}$ tanpa membobot dengan peluang masing-masing ($2/6$ dan $4/6$).</p>

  <p><strong>Catatan:</strong> Keadilan permainan selalu ditentukan oleh bobot peluang, bukan oleh simetri besaran hadiah.</p>
  </details>

<p><strong>Catatan:</strong> Martingale tidak menuntut perubahan nilai saling bebas, melainkan hanya menuntut rata-rata perubahan bersyarat bernilai nol.</p>
</details>

<details>
<summary><h2>Bab 2: Filtrasi dan informasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini menjelaskan cara memodelkan akumulasi informasi dari waktu ke waktu secara terstruktur menggunakan konsep filtrasi $\mathcal{F}_n$ dan proses teradaptasi.</p>

  <details>
  <summary><h3>A. Gagasan riwayat informasi yang terus bertambah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep filtrasi sebagai barisan bersarang himpunan informasi yang tersedia pada tiap waktu diskret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan inklusi $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \dots \subseteq \mathcal{F}_n$.</li>
    <li>Arti sifat tidak pernah melupakan informasi masa lalu.</li>
    <li>Ilustrasi pohon lemparan koin bertingkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu filtrasi adalah barisan $\sigma$-aljabar menaik $(\mathcal{F}_n)_{n \ge 0}$ yang memenuhi $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \dots \subseteq \mathcal{F}$ (Williams, 1991; Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada eksperimen diskret berhingga, $\mathcal{F}_n$ direpresentasikan sebagai partisi ruang sampel $\Omega$ menjadi blok-blok hasil yang identik hingga putaran ke-$n$ dan makin halus saat $n$ naik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dua lemparan koin, $\mathcal{F}_0$ hanya berisi $\{\emptyset, \Omega\}$ (1 blok); $\mathcal{F}_1$ mempartisi berdasarkan lemparan pertama $\{HH,HT\}$ dan $\{TH,TT\}$ (2 blok); $\mathcal{F}_2$ mempartisi penuh ke 4 titik hasil. Latihan: berapa banyak blok partisi $\mathcal{F}_3$ untuk tiga lemparan koin ($8$ blok)?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada partisi ruang diskret yang mudah divisualisasikan tanpa teori ukuran abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi notasi syarat pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap informasi dapat hilang sehingga $\mathcal{F}_{n+1}$ lebih kecil dari $\mathcal{F}_n$.</p>

  <p><strong>Catatan:</strong> Dalam definisi filtrasi baku, informasi hanya boleh bertambah atau tetap.</p>
  </details>

  <details>
  <summary><h3>B. Filtrasi alami yang dibangkitkan oleh data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara membangun filtrasi alami langsung dari barisan peubah acak pengamatan yang diamati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\mathcal{F}_n^X = \sigma(X_0, X_1, \dots, X_n)$.</li>
    <li>Mengapa mengetahui nilai $X_n$ berbeda dari mengetahui seluruh riwayatnya.</li>
    <li>Penerapan pada deret waktu saldo dan harga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filtrasi alami dari proses $(X_n)$ didefinisikan sebagai $\mathcal{F}_n^X = \sigma(X_0, \dots, X_n)$, yaitu seluruh informasi yang dapat ditentukan dari pengamatan hingga waktu $n$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keanggotaan informasi: sebuah kejadian termasuk $\mathcal{F}_n^X$ bila kebenarannya dapat diputuskan hanya dengan melihat daftar angka $(X_0, X_1, \dots, X_n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kejadian 'saldo pernah mencapai Rp100.000 pada lima putaran pertama' termasuk $\mathcal{F}_5^X$, sedangkan 'saldo akan naik di putaran keenam' tidak termasuk $\mathcal{F}_5^X$. Latihan: klasifikasikan kejadian 'rata-rata tiga pengamatan pertama positif' terhadap $\mathcal{F}_3^X$ (termasuk).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan operasional berbasis daftar riwayat angka.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan penerapan langsung pada model jalan acak Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\mathcal{F}_n$ hanya berisi $X_n$ saja tanpa mengikutsertakan $X_0, \dots, X_{n-1}$.</p>

  <p><strong>Catatan:</strong> Untuk proses non-Markov, riwayat penuh wajib disertakan di dalam $\mathcal{F}_n$.</p>
  </details>

  <details>
  <summary><h3>C. Proses teradaptasi dan proses dapat diprediksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antara proses yang nilainya diketahui pada waktu $n$ (teradaptasi) dan yang sudah diketahui satu langkah lebih awal (dapat diprediksi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi proses teradaptasi: $M_n$ terukur terhadap $\mathcal{F}_n$.</li>
    <li>Definisi proses dapat diprediksi: $H_n$ terukur terhadap $\mathcal{F}_{n-1}$.</li>
    <li>Makna taruhan $H_n$ wajib ditentukan sebelum koin dilempar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan $(M_n)$ disebut teradaptasi jika $M_n$ dapat ditentukan dari $\mathcal{F}_n$ untuk semua $n \ge 0$; barisan $(H_n)_{n\ge 1}$ disebut dapat diprediksi (*predictable*) jika $H_n$ dapat ditentukan dari $\mathcal{F}_{n-1}$ (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kronologis: taruhan $H_n$ yang dipasang pada putaran $n$ tidak boleh mengintip hasil lemparan ke-$n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aturan 'gandakan taruhan jika lemparan sebelumnya kalah' menghasilkan $H_n$ yang dapat diprediksi. Sebaliknya, aturan 'pasang besar tepat saat lemparan ke-$n$ pasti keluar angka' melanggar keterprediksian (tidak sah). Latihan: tentukan apakah $M_n = \max(X_1, \dots, X_n)$ teradaptasi terhadap $\mathcal{F}_n^X$ (ya).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan pada strategi taruhan waktu diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembuktian transformasi martingale pada Bab 8 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan strategi berbasis riwayat lalu dengan kecurangan mengintip masa depan.</p>

  <p><strong>Catatan:</strong> Tidak ada strategi dapat diprediksi yang mampu mengubah permainan adil menjadi menguntungkan tanpa risiko.</p>
  </details>

  <details>
  <summary><h3>D. Representasi informasi sebagai pohon keputusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar dan membaca partisi filtrasi sebagai simpul-simpul pada pohon skenario diskret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaitan tiap cabang pohon dengan kejadian di $\mathcal{F}_n$.</li>
    <li>Perhitungan peluang bersyarat pada satu simpul cabang.</li>
    <li>Verifikasi jumlah peluang seluruh cabang anak sama dengan satu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap simpul pada kedalaman $n$ dalam pohon peluang berhingga mewakili satu atom (blok partisi) dari $\mathcal{F}_n$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) buat cabang dari tiap simpul waktu $n$ ke waktu $n+1$; (2) beri bobot peluang transisi; (3) periksa total bobot keluar tiap simpul tepat $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lemparan koin $n=2$, simpul $HT$ merupakan blok partisi di $\mathcal{F}_2$. Dua cabang anaknya $HTH$ dan $HTT$ masing-masing memiliki bobot $0{,}5$, sehingga totalnya $1{,}0$. Latihan: tentukan jumlah simpul pada kedalaman $n=4$ untuk pohon biner ($16$ simpul).</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi pohon berhingga untuk langkah awal ($n \le 4$).</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan verifikasi langsung sifat martingale pada Bab 4 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang bersyarat dari seluruh daun akhir alih-alih hanya daun di bawah simpul aktif.</p>

  <p><strong>Catatan:</strong> Setiap simpul pada pohon filtrasi berfungsi sebagai ruang sampel mini yang baru.</p>
  </details>

  <details>
  <summary><h3>E. Audit kronologi waktu agar bebas kebocoran masa depan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa definisi peubah dan waktu berhenti guna memastikan tidak ada informasi masa depan (look-ahead bias) yang bocor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi penggunaan indeks $n+1$ pada keputusan waktu $n$.</li>
    <li>Pembedaan antara waktu berhenti sah dan waktu terakhir.</li>
    <li>Contoh dampak fatal kebocoran informasi terhadap keadilan permainan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kebocoran informasi masa depan (*look-ahead bias*) merusak sifat teradaptasi sehingga mengubah permainan adil menjadi tampak selalu untung secara semu (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar audit: untuk setiap peubah keputusan di waktu $n$, pastikan semua indeks peubah acak di rumusnya kurang dari atau sama dengan $n$ (atau $n-1$ untuk taruhan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'berhenti tepat sebelum kekalahan pertama terjadi' membutuhkan informasi putaran berikutnya sehingga tidak sah sebagai waktu berhenti teradaptasi. Sebaliknya, 'berhenti tepat setelah kekalahan pertama terjadi' sah. Latihan: audit aturan 'keluar di puncak tertinggi sepanjang minggu ini' (tidak sah).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan logis waktu diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib diterapkan saat merancang waktu berhenti Bab 9 dan studi kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira aturan 'jual tepat sebelum harga turun' dapat dirumuskan sebagai waktu berhenti martingale.</p>

  <p><strong>Catatan:</strong> Menghindari bias masa depan adalah syarat mutlak keabsahan pemodelan stokastik.</p>
  </details>

<p><strong>Catatan:</strong> Filtrasi dapat dibayangkan sebagai tumpukan buku catatan yang bertambah tebal setiap putaran tanpa pernah menghapus halaman lama.</p>
</details>

<details>
<summary><h2>Bab 3: Harapan bersyarat sebagai dasar</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengulas sifat-sifat operasional harapan bersyarat terhadap filtrasi yang menjadi mesin aljabar utama di seluruh teori martingale.</p>

  <details>
  <summary><h3>A. Definisi harapan bersyarat terhadap informasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $E[Y \mid \mathcal{F}_n]$ sebagai taksiran terbaik $Y$ berupa peubah acak yang hanya bergantung pada riwayat waktu $n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna $E[Y \mid \mathcal{F}_n]$ sebagai peubah acak, bukan satu angka tetap.</li>
    <li>Evaluasi pada setiap blok partisi diskret.</li>
    <li>Kesesuaian nilai rata-rata penuh lewat hukum harapan total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peubah acak terintegral $Y$, harapan bersyarat $E[Y \mid \mathcal{F}_n]$ adalah peubah acak terukur terhadap $\mathcal{F}_n$ yang pada setiap atom $B \in \mathcal{F}_n$ bernilai $E[Y \mid B]$ (Williams, 1991; Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ruang diskret: bagi $\Omega$ ke blok-blok $\mathcal{F}_n$, lalu hitung rata-rata biasa $Y$ di dalam masing-masing blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua lemparan koin adil dengan $Y$ jumlah angka total. Diketahui lemparan pertama ($\mathcal{F}_1$): pada blok $\{HH,HT\}$, $E[Y\mid\mathcal{F}_1] = 1{,}5$; pada blok $\{TH,TT\}$, $E[Y\mid\mathcal{F}_1] = 0{,}5$. Rata-ratanya $0{,}5(1{,}5)+0{,}5(0{,}5)=1{,}0 = E[Y]$. Latihan: hitung $E[Y\mid\mathcal{F}_0]$ ($1{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Penekanan pada kasus diskret terhitung dan contoh partisi.</p>

  <h4>Keterkaitan</h4>
  <p>Meneruskan konsep harapan bersyarat dasar Buku 04 ke bentuk filtrasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan $E[Y\mid\mathcal{F}_n]$ sebagai satu konstanta tunggal saat nilainya berbeda antar cabang pohon.</p>

  <p><strong>Catatan:</strong> Harapan bersyarat menjadi angka konstan hanya bila $Y$ bebas dari $\mathcal{F}_n$.</p>
  </details>

  <details>
  <summary><h3>B. Sifat menara (tower property)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat menara untuk menurunkan harapan bersyarat dari informasi lebih halus menuju informasi lebih kasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $E[E[Y\mid\mathcal{F}_m]\mid\mathcal{F}_n] = E[Y\mid\mathcal{F}_n]$ untuk $n \le m$.</li>
    <li>Kasus khusus $E[E[Y\mid\mathcal{F}_n]] = E[Y]$.</li>
    <li>Bukti cepat kekekalan rata-rata martingale $E[M_n]=E[M_0]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $\mathcal{F}_n \subseteq \mathcal{F}_m$, maka berlaku sifat menara (*tower property*): $E\!\left[E[Y\mid\mathcal{F}_m]\mid\mathcal{F}_n\right] = E[Y\mid\mathcal{F}_n]$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: selalu informasi yang *lebih kecil* (lebih kasar) yang menang ketika dua harapan bersyarat bersarang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk martingale, $E[M_{n+2}\mid\mathcal{F}_n] = E[E[M_{n+2}\mid\mathcal{F}_{n+1}]\mid\mathcal{F}_n] = E[M_{n+1}\mid\mathcal{F}_n] = M_n$. Secara induksi, $E[M_n] = E[M_0]$ untuk semua $n \ge 0$. Latihan: buktikan $E[M_5 \mid \mathcal{F}_2] = M_2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan aljabar sifat menara untuk waktu diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung semua pembuktian multi-langkah di Bab 4–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira informasi yang lebih besar ($\mathcal{F}_m$) yang tersisa saat mengambil harapan bersarang.</p>

  <p><strong>Catatan:</strong> Ingat: merata-ratakan dengan informasi lebih sedikit menghapus detail tambahan.</p>
  </details>

  <details>
  <summary><h3>C. Mengeluarkan faktor yang sudah diketahui</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aturan *taking out what is known* untuk memfaktorkan peubah yang sudah terukur terhadap $\mathcal{F}_n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $E[XY \mid \mathcal{F}_n] = X\,E[Y\mid\mathcal{F}_n]$ bila $X$ terukur $\mathcal{F}_n$.</li>
    <li>Syarat keterintegralan $E[|XY|]\lt\infty$.</li>
    <li>Aplikasi pada martingale perkalian dan transformasi taruhan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ dapat ditentukan dari $\mathcal{F}_n$ serta $Y$ dan $XY$ terintegral, maka $E[XY \mid \mathcal{F}_n] = X\,E[Y \mid \mathcal{F}_n]$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pisahkan faktor yang indeks waktunya $\le n$; (2) keluarkan faktor itu ke depan tanda $E$; (3) evaluasi sisa harapan bersyarat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada proses $M_{n+1} = M_n R_{n+1}$ dengan $R_{n+1}$ bebas dari $\mathcal{F}_n$ dan $E[R_{n+1}]=1$, diperoleh $E[M_{n+1}\mid\mathcal{F}_n] = M_n E[R_{n+1}] = M_n$. Latihan: sederhanakan $E[M_n^2 + 2M_n\xi_{n+1} \mid \mathcal{F}_n]$ jika $E[\xi_{n+1}\mid\mathcal{F}_n]=0$ (menjadi $M_n^2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus perkalian dua peubah acak dengan syarat eksistensi harapan.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam membuktikan martingale kuadrat dan eksponensial Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor $X$ dari tanda harapan bersyarat padahal $X$ masih bergantung pada informasi waktu $n+1$.</p>

  <p><strong>Catatan:</strong> Periksa selalu indeks waktu faktor yang hendak dikeluarkan.</p>
  </details>

  <details>
  <summary><h3>D. Kelinearan, monotonik, dan sifat bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memadukan sifat kelinearan dan ketaksamaan monotonik harapan bersyarat dalam perhitungan sehari-hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat $E[aX+bY\mid\mathcal{F}_n] = aE[X\mid\mathcal{F}_n] + bE[Y\mid\mathcal{F}_n]$.</li>
    <li>Jika $X \le Y$, maka $E[X\mid\mathcal{F}_n] \le E[Y\mid\mathcal{F}_n]$.</li>
    <li>Jika $Y$ bebas dari $\mathcal{F}_n$, maka $E[Y\mid\mathcal{F}_n] = E[Y]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Harapan bersyarat mempertahankan seluruh sifat aljabar dasar harapan biasa: kelinearan, kemonotonan, dan independensi (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan untuk memecah bentuk penjumlahan rumit menjadi suku-suku sederhana sebelum mengevaluasi tiap suku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk jalan acak $S_{n+1}=S_n+\xi_{n+1}$ dengan $\xi_{n+1}$ bebas dan $E[\xi_{n+1}]=0$, $E[S_{n+1}\mid\mathcal{F}_n] = E[S_n\mid\mathcal{F}_n] + E[\xi_{n+1}\mid\mathcal{F}_n] = S_n + 0 = S_n$. Latihan: evaluasi $E[S_n + c \mid \mathcal{F}_n]$ untuk konstanta $c$ ($S_n + c$).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan sifat dasar aljabar harapan bersyarat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi rutin di Bab 4, Bab 7, dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda syarat pada peubah yang sebenarnya masih berkorelasi dengan $\mathcal{F}_n$.</p>

  <p><strong>Catatan:</strong> Hanya peubah yang benar-benar bebas dari riwayat yang boleh diubah menjadi harapan biasa.</p>
  </details>

  <details>
  <summary><h3>E. Uji konsistensi perhitungan harapan bersyarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil perhitungan $E[Y\mid\mathcal{F}_n]$ dengan mengecek apakah rata-rata penuhnya kembali sama dengan $E[Y]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek cepat memakai $E[E[Y\mid\mathcal{F}_n]] = E[Y]$.</li>
    <li>Pengecekan batas bawah dan batas atas pada tiap blok partisi.</li>
    <li>Identifikasi kesalahan bobot peluang bersyarat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila hasil perhitungan $Z = E[Y\mid\mathcal{F}_n]$ memberikan $E[Z] \ne E[Y]$, maka dipastikan terdapat kesalahan aljabar atau bobot peluang (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek: (1) kalikan nilai $Z$ di tiap blok dengan peluang bloknya; (2) jumlahkan; (3) cocokkan dengan $E[Y]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pada dua lemparan koin diperoleh $Z=1{,}5$ dan $Z=0{,}5$ masing-masing berpeluang $0{,}5$, cek ulang memberi $0{,}75+0{,}25=1{,}00$, cocok dengan $E[Y]=1{,}00$. Latihan: temukan kesalahan jika seseorang memperoleh $Z=1{,}8$ dan $Z=0{,}6$ (rata-rata $1{,}2 \ne 1{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur verifikasi numerik cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada semua pemeriksaan tabel Bab 11 dan latihan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek rata-rata total setelah memecah banyak cabang pohon.</p>

  <p><strong>Catatan:</strong> Cek rata-rata total menangkap sebagian besar salah bobot dalam hitungan detik.</p>
  </details>

<p><strong>Catatan:</strong> Hampir setiap pembuktian dalam teori martingale hanyalah kombinasi sifat kelinearan, menara, dan mengeluarkan faktor yang diketahui.</p>
</details>

<details>
<summary><h2>Bab 4: Definisi martingale diskret</h2></summary>

<p><em>Konteks bab:</em> Bab ini merumuskan definisi formal martingale diskret, membuktikan sifat kekekalan nilai harapan, serta memperkenalkan prosedur standar pengujian martingale.</p>

  <details>
  <summary><h3>A. Definisi formal martingale terhadap filtrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi baku martingale diskret beserta ketiga syarat matematisnya secara lengkap dan tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: teradaptasi terhadap $(\mathcal{F}_n)$.</li>
    <li>Syarat 2: integrabilitas $E[|M_n|] \lt \infty$ untuk semua $n$.</li>
    <li>Syarat 3: $E[M_{n+1} \mid \mathcal{F}_n] = M_n$ hampir pasti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barisan $(M_n)_{n \ge 0}$ adalah martingale terhadap filtrasi $(\mathcal{F}_n)_{n \ge 0}$ jika: (1) $M_n$ terukur $\mathcal{F}_n$; (2) $E[|M_n|] \lt \infty$; dan (3) $E[M_{n+1}\mid\mathcal{F}_n] = M_n$ a.s. untuk setiap $n \ge 0$ (Williams, 1991; Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi wajib selalu dikerjakan secara berurutan (1) $\to$ (2) $\to$ (3) agar setiap ungkapan terdefinisi sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $M_n = c$ (konstanta tetap) memenuhi (1) jelas terukur, (2) $E[|c|]=|c|\lt\infty$, (3) $E[c\mid\mathcal{F}_n]=c$, sehingga merupakan martingale trivial. Latihan: periksa apakah $M_n = S_n$ dengan langkah $\mathrm{Normal}(0,1)$ bebas memenuhi ketiganya (ya).</p>

  <h4>Batas Cakupan</h4>
  <p>Waktu diskret $n \in \{0,1,2,\dots\}$; tidak mencakup martingale waktu kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi acuan utama bagi seluruh sisa buku ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji syarat (3) tanpa memeriksa syarat (1) dan (2).</p>

  <p><strong>Catatan:</strong> Ada banyak proses yang tampak memenuhi syarat (3) secara formal namun gagal karena tidak terintegral.</p>
  </details>

  <details>
  <summary><h3>B. Kekekalan nilai harapan dan perluasan multi-langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa nilai harapan martingale selalu tetap konstan untuk semua waktu $n$ dan untuk sembarang selisih waktu $k$ langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti $E[M_{n+k}\mid\mathcal{F}_n] = M_n$ melalui induksi sifat menara.</li>
    <li>Kesimpulan $E[M_n] = E[M_0]$ untuk seluruh $n \ge 0$.</li>
    <li>Penerapan praktis untuk menghitung harapan tanpa distribusi penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap martingale $(M_n)$ dan bilangan bulat $0 \le n \le m$, berlaku $E[M_m \mid \mathcal{F}_n] = M_n$ sehingga $E[M_n] = E[M_0]$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah induksi: dasar $k=1$ adalah definisi; asumsikan benar untuk $k$, lalu pakai sifat menara untuk $k+1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika saldo awal $M_0=50$ pada permainan martingale, maka pada putaran ke-1000 pun $E[M_{1000}] = 50$ tanpa perlu menghitung distribusi $M_{1000}$. Latihan: hitung $E[M_{12} \mid \mathcal{F}_4]$ bila diketahui $M_4 = 75$ ($75$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk indeks waktu deterministik $n$; waktu acak membutuhkan Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras tajam terhadap waktu berhenti acak di mana $E[M_T]$ bisa berbeda dari $E[M_0]$!</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kekekalan $E[M_n]=E[M_0]$ otomatis menjamin $E[M_T]=E[M_0]$ untuk semua waktu berhenti $T$.</p>

  <p><strong>Catatan:</strong> Perbedaan antara waktu tetap dan waktu acak adalah inti Teorema Pemberhentian Opsional.</p>
  </details>

  <details>
  <summary><h3>C. Kenaikan martingale dan sifat tak berkorelasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kenaikan martingale pada dua selang waktu yang tidak tumpang tindih selalu memiliki rata-rata nol dan tak berkorelasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kenaikan $D_k = M_k - M_{k-1}$.</li>
    <li>Bukti $E[D_k] = 0$ dan $\mathrm{Cov}(D_j, D_k) = 0$ untuk $j \lt k$.</li>
    <li>Rumus aditivitas varian $\mathrm{Var}(M_n) = \mathrm{Var}(M_0) + \sum_{k=1}^n E[D_k^2]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $E[M_n^2]\lt\infty$, maka kenaikan $D_k = M_k - M_{k-1}$ bersifat saling ortogonal: $E[D_j D_k] = 0$ untuk $j \lt k$, sehingga $\mathrm{Var}(M_n - M_0) = \sum_{k=1}^n \mathrm{Var}(D_k)$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat menara dan keluarkan $D_j$ (yang terukur $\mathcal{F}_{k-1}$): $E[D_j D_k] = E[D_j E[D_k\mid\mathcal{F}_{k-1}]] = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jalan acak simetris dengan langkah $\pm 1$, $E[D_k^2]=1$, sehingga $\mathrm{Var}(M_n) = n$. Latihan: hitung $\mathrm{Var}(M_{20})$ bila langkah $D_k$ bernilai $\pm 2$ ($20 \times 4 = 80$).</p>

  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan momen kedua berhingga $E[M_n^2]\lt\infty$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa varian martingale tumbuh seperti jumlah varian langkah meski tidak saling bebas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tak berkorelasi ($\mathrm{Cov}=0$) sama dengan saling bebas.</p>

  <p><strong>Catatan:</strong> Kenaikan martingale bisa saja sangat bergantung satu sama lain dalam besarannya walau tak berkorelasi.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk ekuivalen dalam selisih bersyarat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan bentuk uji $E[M_{n+1} - M_n \mid \mathcal{F}_n] = 0$ untuk menyederhanakan pembuktian aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan antara $E[M_{n+1}\mid\mathcal{F}_n]=M_n$ dan $E[M_{n+1}-M_n\mid\mathcal{F}_n]=0$.</li>
    <li>Kelebihan bentuk selisih saat $M_n$ berbentuk penjumlahan.</li>
    <li>Penerapan pada deret skor maupun saldo.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $M_n$ terukur terhadap $\mathcal{F}_n$, kelinearan memberi $E[M_{n+1}-M_n\mid\mathcal{F}_n] = E[M_{n+1}\mid\mathcal{F}_n] - M_n$, sehingga sama dengan nol jika dan hanya jika $(M_n)$ martingale (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $\Delta_{n+1} = M_{n+1}-M_n$ terlebih dahulu, lalu ambil harapan bersyarat terhadap $\mathcal{F}_n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $M_n = S_n^2 - n$ dengan $S_{n+1}=S_n+\xi_{n+1}$ ($\xi=\pm 1$), selisihnya $M_{n+1}-M_n = 2S_n\xi_{n+1} + (\xi_{n+1}^2 - 1) = 2S_n\xi_{n+1}$, yang harapan bersyaratnya langsung $0$. Latihan: ulangi untuk $M_n = S_n^2 - n\sigma^2$ dengan $E[\xi]=0, \mathrm{Var}(\xi)=\sigma^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik aljabar praktis untuk martingale penjumlahan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat pembuktian seluruh contoh Bab 5 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan suku deterministik (seperti $-n$) saat menghitung $M_{n+1}-M_n$.</p>

  <p><strong>Catatan:</strong> Bentuk selisih sangat efektif untuk mengkompensasi tren (drift).</p>
  </details>

  <details>
  <summary><h3>E. Martingale Doob dari harapan bersyarat satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konstruksi martingale Doob dengan memproyeksikan satu peubah acak $Y$ ke filtrasi yang makin halus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $M_n = E[Y \mid \mathcal{F}_n]$.</li>
    <li>Bukti otomatis ketiga syarat martingale menggunakan sifat menara.</li>
    <li>Interpretasi pembaruan taksiran terbaik seiring bertambahnya data.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang peubah acak $Y$ dengan $E[|Y|]\lt\infty$ dan filtrasi $(\mathcal{F}_n)$, proses $M_n = E[Y\mid\mathcal{F}_n]$ selalu membentuk martingale (disebut martingale Doob) (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: (1) terukur $\mathcal{F}_n$ berdasarkan definisi; (2) $E[|M_n|] \le E[E[|Y|\mid\mathcal{F}_n]] = E[|Y|] \lt \infty$; (3) $E[M_{n+1}\mid\mathcal{F}_n] = E[E[Y\mid\mathcal{F}_{n+1}]\mid\mathcal{F}_n] = E[Y\mid\mathcal{F}_n] = M_n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $Y$ adalah total angka dalam $5$ lemparan koin adil dan $M_n = E[Y\mid\mathcal{F}_n]$ adalah prediksi terbaik pada lemparan ke-$n$. Saat $n=0$, $M_0=2{,}5$; jika lemparan pertama angka, prediksi naik menjadi $M_1=3{,}0$. Latihan: tentukan $M_2$ bila dua lemparan pertama adalah gambar ($1{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konseptual dasar tanpa teorema konvergensi $L^1$ Doob penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa hampir semua pembaruan prediksi rasional adalah martingale.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $M_n = E[Y\mid\mathcal{F}_n]$ berubah secara deterministik.</p>

  <p><strong>Catatan:</strong> Setiap informasi baru menggeser prediksi secara acak namun tanpa bias.</p>
  </details>

  <details>
  <summary><h3>F. Checklist tiga syarat pengujian martingale</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merakit prosedur standar tiga langkah untuk memeriksa apakah suatu barisan peubah acak merupakan martingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan adaptasi, integrabilitas, dan harapan bersyarat.</li>
    <li>Format jawaban ringkas dan terstruktur.</li>
    <li>Pencegahan kasus batas seperti $n=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian martingale yang lengkap selalu memverifikasi ketiga syarat untuk seluruh $n \ge 0$ tanpa mengecualikan kasus awal $n=0$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tiga poin: (1) Adaptasi: [...]; (2) Integrabilitas: [...]; (3) Keadilan: [...]. Tutup dengan kesimpulan tegas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $M_n = 2^n \mathbf{1}(X_1=\dots=X_n=1)$ untuk koin adil memenuhi $E[|M_n|] = 2^n \cdot 2^{-n} = 1 \lt \infty$ dan $E[M_{n+1}\mid\mathcal{F}_n] = 2^{n+1}\cdot\frac{1}{2}\mathbf{1}(X_1=\dots=X_n=1) = M_n$, sehingga lolos ketiganya meski nilainya menuju $0$ hampir pasti! Latihan: periksa apakah $M_n = n^2$ martingale (gagal syarat 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur verifikasi umum.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan ulang di Bab 11 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek untuk $n=1$ dan mengasumsikan otomatis benar untuk semua $n$.</p>

  <p><strong>Catatan:</strong> Contoh $2^n \mathbf{1}(\text{semua angka})$ menunjukkan bahwa $E[M_n]=1$ tetap dapat berlaku walau $M_n \to 0$ hampir pasti.</p>
  </details>

<p><strong>Catatan:</strong> Sebuah proses harus lolos ketiga syarat—teradaptasi, terintegral, dan adil—sebelum berhak disebut martingale.</p>
</details>

<details>
<summary><h2>Bab 5: Jalan acak simetris sebagai martingale</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengkaji secara mendalam jalan acak simetris satu dimensi beserta tiga martingale klasik yang lahir darinya: $S_n$, $S_n^2 - n$, dan martingale eksponensial.</p>

  <details>
  <summary><h3>A. Pembuktian jalan acak simetris $S_n$ adalah martingale</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ketiga syarat martingale untuk jumlah kumulatif langkah acak $\pm 1$ yang adil dan saling bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $S_n = S_0 + \sum_{k=1}^n \xi_k$ dengan $P(\xi_k=\pm 1)=1/2$.</li>
    <li>Batas integrabilitas $E[|S_n|] \le |S_0| + n \lt \infty$.</li>
    <li>Verifikasi $E[S_{n+1}\mid\mathcal{F}_n] = S_n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalan acak simetris $(S_n)_{n\ge 0}$ dengan $\xi_k \stackrel{\text{i.i.d.}}{\sim} \pm 1$ ($p=1/2$) adalah martingale terhadap filtrasi alaminya $\mathcal{F}_n = \sigma(\xi_1,\dots,\xi_n)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) $S_n$ fungsi dari $\xi_1,\dots,\xi_n$; (2) $|S_n| \le |S_0|+n$; (3) $E[S_n+\xi_{n+1}\mid\mathcal{F}_n] = S_n + E[\xi_{n+1}] = S_n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mulai dari $S_0=0$, pada $n=4$ peluang $S_4$ bernilai $\{-4,-2,0,2,4\}$ adalah $\{1,4,6,4,1\}/16$, dengan $E[S_4]=0$. Latihan: ulangi bukti bila langkah $\xi_k$ bernilai $\{-2, +1\}$ dengan peluang $\{1/3, 2/3\}$ ($E[\xi_k]=0$, tetap martingale).</p>

  <h4>Batas Cakupan</h4>
  <p>Jalan acak satu dimensi diskret dengan langkah terbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi perhitungan kebangkrutan penjudi pada Bab 10 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa $S_n$ bebas dari $\mathcal{F}_n$ saat mengevaluasi $E[S_n+\xi_{n+1}\mid\mathcal{F}_n]$.</p>

  <p><strong>Catatan:</strong> Hanya langkah baru $\xi_{n+1}$ yang bebas dari $\mathcal{F}_n$, sedangkan $S_n$ justru diketahui penuh.</p>
  </details>

  <details>
  <summary><h3>B. Martingale kuadratik terkompensasi $S_n^2 - n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa mengurangi drift kuadratik $n$ dari $S_n^2$ menghasilkan martingale kedua yang berguna menghitung waktu berhenti rata-rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi $S_{n+1}^2 = S_n^2 + 2S_n\xi_{n+1} + \xi_{n+1}^2$.</li>
    <li>Pemanfaatan $\xi_{n+1}^2 = 1$ dan $E[\xi_{n+1}]=0$.</li>
    <li>Integrabilitas $E[|S_n^2-n|] \le n^2+n\lt\infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jalan acak simetris dengan $S_0=0$ dan langkah $\pm 1$, proses $M_n = S_n^2 - n$ adalah martingale terhadap $\mathcal{F}_n$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E[S_{n+1}^2 - (n+1) \mid \mathcal{F}_n] = S_n^2 + 2S_n(0) + 1 - n - 1 = S_n^2 - n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=4$ dengan $S_0=0$, $E[S_4^2] = (16+16+0+16+16)/16 = 4$, sehingga $E[S_4^2 - 4] = 0$. Latihan: sesuaikan kompensator bila langkah bernilai $\pm 2$ ($M_n = S_n^2 - 4n$).</p>

  <h4>Batas Cakupan</h4>
  <p>Jalan acak satu dimensi dengan momen kedua $\sigma^2$ berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menurunkan $E[T]=a(N-a)$ pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $S_n^2$ sendiri bukan martingale melainkan submartingale karena naik rata-rata $+1$ tiap langkah.</p>

  <p><strong>Catatan:</strong> Suku $-n$ berperan tepat sebagai kompensator agar harapan kembali seimbang.</p>
  </details>

  <details>
  <summary><h3>C. Kompensasi jalan acak bias $S_n - n\mu$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah jalan acak tak adil ($p \ne 1/2$) menjadi martingale dengan mengurangkan rata-rata kumulatif $n\mu$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung drift satu langkah $\mu = E[\xi_k] = p - q$.</li>
    <li>Pengurangan $n\mu$ dari $S_n$.</li>
    <li>Cek ulang syarat harapan bersyarat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S_n = S_0 + \sum_{k=1}^n \xi_k$ dengan $E[\xi_k]=\mu$ dan $E[|\xi_k|]\lt\infty$, maka $M_n = S_n - n\mu$ selalu martingale (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi: $E[S_{n+1}-(n+1)\mu\mid\mathcal{F}_n] = S_n + \mu - n\mu - \mu = S_n - n\mu$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rolet Eropa ($p=18/37$, $q=19/37$), drift tiap taruhan 1 adalah $\mu = -1/37 \approx -0{,}0270$. Proses $M_n = S_n + n/37$ menjadi martingale. Latihan: tentukan kompensator untuk koin bias $p=0{,}6$ ($M_n = S_n - 0{,}2n$).</p>

  <h4>Batas Cakupan</h4>
  <p>Peubah acak i.i.d. berhingga rata-ratanya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan waktu berhenti rata-rata pada permainan kasino Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat mengurangkan drift negatif (menulis $S_n - n/37$ alih-alih $S_n + n/37$).</p>

  <p><strong>Catatan:</strong> Selalu uji satu langkah $n=1$: $E[M_1]$ harus sama persis dengan $M_0$.</p>
  </details>

  <details>
  <summary><h3>D. Martingale eksponensial De Moivre $(q/p)^{S_n}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan martingale eksponensial untuk jalan acak bias sebagai alat hitung eksak peluang kebangkrutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi $E[(q/p)^{\xi_{n+1}}] = p(q/p) + q(p/q) = 1$.</li>
    <li>Pembuktian sifat martingale lewat pemfaktoran.</li>
    <li>Makna pentingnya saat $p \ne q$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jalan acak bias $P(\xi_k=+1)=p$, $P(\xi_k=-1)=q=1-p$ dengan $p,q \gt 0$, proses $M_n = (q/p)^{S_n}$ merupakan martingale (disebut martingale De Moivre) (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan: $E[(q/p)^{S_{n+1}}\mid\mathcal{F}_n] = (q/p)^{S_n}\left[p\cdot\frac{q}{p} + q\cdot\frac{p}{q}\right] = (q/p)^{S_n}(q+p) = (q/p)^{S_n}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rolet Eropa ($p=18/37, q=19/37$), rasio $r = q/p = 19/18 \approx 1{,}0556$. Cek satu langkah: $\frac{18}{37}\cdot\frac{19}{18} + \frac{19}{37}\cdot\frac{18}{19} = 1$. Latihan: cek kasus khusus $p=q=1/2$ (menjadi konstanta $1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Jalan acak biner $\pm 1$ dengan $p,q \in (0,1)$.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menghitung peluang menang rolet Bab 15 dan latihan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai $(q/p)^{S_n}$ pada $p=1/2$ untuk menghitung peluang menang (gagal karena $(q/p)^x \equiv 1$).</p>

  <p><strong>Catatan:</strong> Saat $p=q$, gunakan $S_n$; saat $p \ne q$, gunakan $(q/p)^{S_n}$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan empat martingale turunan jalan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan fungsi, syarat, dan kegunaan keempat martingale utama yang dibangun dari jalan acak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabulasi $S_n$, $S_n^2-n$, $S_n-n\mu$, dan $(q/p)^{S_n}$.</li>
    <li>Pemetaan tiap martingale ke masalah berhenti yang diselesaikannya.</li>
    <li>Pemeriksaan bahwa semua memenuhi $E[M_n]=E[M_0]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat martingale klasik dari jalan acak menjadi perangkat hitung utama dalam analisis permainan diskret (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih: (1) $S_n$ untuk peluang adil; (2) $S_n^2-n$ untuk waktu berhenti adil; (3) $S_n-n\mu$ untuk waktu berhenti bias; (4) $(q/p)^{S_n}$ untuk peluang bias.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada permainan adil mulai $a=30$ target $N=100$, gunakan $S_n$ untuk $P(\text{menang})=0{,}30$ dan $S_n^2-n$ untuk $E[T]=30\times 70=2100$. Latihan: pilih martingale yang tepat untuk menghitung $E[T]$ saat $p=0{,}4$ ($S_n - n\mu$ bersama $(q/p)^{S_n}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis ringkas sebelum masuk ke contoh martingale lain Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 4–5 dengan aplikasi Bab 10, Bab 13, dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memasangkan martingale peluang untuk menghitung waktu tunggu rata-rata.</p>

  <p><strong>Catatan:</strong> Satu proses jalan acak yang sama dapat melahirkan banyak martingale berbeda sekaligus.</p>
  </details>

<p><strong>Catatan:</strong> Jalan acak simetris adalah laboratorium utama untuk berlatih semua teorema martingale diskret.</p>
</details>

<details>
<summary><h2>Bab 6: Contoh martingale lain</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperluas wawasan martingale di luar jalan acak penjumlahan: martingale perkalian, guci Polya, rasio kemungkinan, dan martingale eksponensial umum.</p>

  <details>
  <summary><h3>A. Martingale perkalian dari peubah bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa hasil kali peubah acak tak negatif saling bebas berharapan satu selalu membentuk martingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $M_n = \prod_{k=1}^n X_k$ dengan $E[X_k]=1, X_k \ge 0$.</li>
    <li>Bukti integrabilitas $E[|M_n|] = \prod E[X_k] = 1$.</li>
    <li>Verifikasi pemfaktoran harapan bersyarat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X_1, X_2, \dots$ saling bebas, tak negatif, dan $E[X_k]=1$, maka $M_n = \prod_{k=1}^n X_k$ (dengan $M_0=1$) adalah martingale (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E[M_{n+1}\mid\mathcal{F}_n] = M_n E[X_{n+1}\mid\mathcal{F}_n] = M_n \cdot 1 = M_n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: investasi bernilai awal $1$ yang tiap tahun naik $\times 1{,}2$ atau turun $\times 0{,}8$ masing-masing berpeluang $0{,}5$ memiliki $E[X_k] = 0{,}5(1{,}2)+0{,}5(0{,}8) = 1{,}0$. Setelah 3 tahun, peluang semua naik adalah $0{,}1250$ (nilai $1{,}7280$), namun $E[M_3]$ tetap $1{,}0000$. Latihan: cek kasus $\{0{,}5; 1{,}5\}$ ($E[X_k]=1$, martingale).</p>

  <h4>Batas Cakupan</h4>
  <p>Peubah acak tak negatif saling bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model dasar pertumbuhan portofolio diskret.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena $M_n \to 0$ hampir pasti untuk $\{0{,}8; 1{,}2\}$ (karena $\sqrt{0{,}96} \lt 1$), maka $E[M_n]$ juga menuju $0$.</p>

  <p><strong>Catatan:</strong> Nilai harapan $E[M_n]$ tetap tepat $1$ karena ditopang jalur naik yang jarang namun bernilai besar.</p>
  </details>

  <details>
  <summary><h3>B. Martingale proporsi bola pada guci Polya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa fraksi bola merah di dalam guci Polya adalah martingale meskipun komposisi terus berubah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan guci Polya: ambil satu bola lalu kembalikan bersama satu bola sewarna.</li>
    <li>Perhitungan $E[R_{n+1} \mid \mathcal{F}_n]$.</li>
    <li>Bukti proporsi $M_n = R_n / T_n$ tetap konstan secara harapan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Guci Polya dimulai dengan $r_0$ bola merah dan $b_0$ bola hitam ($T_0 = r_0+b_0$). Tiap putaran, satu bola diambil acak lalu dikembalikan bersama satu bola sewarna. Proporsi bola merah $M_n = R_n/(T_0+n)$ adalah martingale (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E[R_{n+1}\mid\mathcal{F}_n] = R_n + \frac{R_n}{T_n}(1) + \frac{T_n-R_n}{T_n}(0) = R_n\frac{T_n+1}{T_n}$. Bagi dengan $T_{n+1}=T_n+1$ menghasilkan $R_n/T_n = M_n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mulai dengan $1$ merah dan $1$ hitam ($M_0=0{,}5$). Setelah satu tarikan, $M_1$ bernilai $2/3$ atau $1/3$ masing-masing berpeluang $0{,}5$, sehingga $E[M_1] = 0{,}5(2/3)+0{,}5(1/3) = 0{,}5 = M_0$. Latihan: cek $E[M_2\mid M_1=2/3]$ ($2/3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Proses penguatan linear sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh utama martingale yang kenaikan-kenaikannya jelas tidak saling bebas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira guci yang cenderung memperkuat warna mayoritas memiliki harapan proporsi bergerak menuju 1.</p>

  <p><strong>Catatan:</strong> Peluang menguat di sisi merah dan hitam saling menyeimbangkan tepat di proporsi saat ini.</p>
  </details>

  <details>
  <summary><h3>C. Martingale eksponensial umum via fungsi pembangkit momen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkonstruksi martingale $M_n = e^{\theta S_n} / [M_X(\theta)]^n$ menggunakan fungsi pembangkit momen (MGF).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi MGF $M_X(\theta) = E[e^{\theta X}]$.</li>
    <li>Pembagian dengan $[M_X(\theta)]^n$ untuk menormalisasi harapan ke satu.</li>
    <li>Pengaitan langsung ke martingale De Moivre saat $M_X(\theta)=1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X_k$ i.i.d. dengan $M_X(\theta) = E[e^{\theta X_1}] \lt \infty$ dan $S_n = \sum_{k=1}^n X_k$, maka $M_n = \frac{e^{\theta S_n}}{[M_X(\theta)]^n}$ adalah martingale (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan $e^{\theta S_{n+1}} = e^{\theta S_n} e^{\theta X_{n+1}}$, lalu bagi dengan $[M_X(\theta)]^{n+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $X_k \sim \mathrm{Normal}(0,1)$, $M_X(\theta) = e^{\theta^2/2}$, sehingga $M_n = \exp(\theta S_n - \frac{1}{2}n\theta^2)$ adalah martingale. Latihan: cek bahwa saat $X_k = \pm 1$ dan $\theta = \ln(q/p)$, $M_X(\theta)=1$ sehingga pulih martingale De Moivre.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk $\theta$ di dalam domain konvergensi MGF.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 16 (MGF) dengan teori martingale.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat bahwa $M_X(\theta)$ wajib berhingga sebelum membagi dengannya.</p>

  <p><strong>Catatan:</strong> Bentuk $\exp(\theta S_n - \frac{1}{2}n\theta^2)$ kelak menjadi prototipe martingale gerak Brown.</p>
  </details>

  <details>
  <summary><h3>D. Martingale rasio kemungkinan (likelihood ratio)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan rasio kepadatan dua hipotesis bersaing sebagai martingale di bawah hipotesis nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $L_n = \prod_{k=1}^n \frac{g(X_k)}{f(X_k)}$.</li>
    <li>Evaluasi harapan di bawah kepadatan nol $f$.</li>
    <li>Peran dalam pengujian hipotesis berurutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika data $X_k$ i.i.d. berasal dari distribusi diskret $f(x) \gt 0$ dan $g(x)$ adalah distribusi alternatif, maka rasio kemungkinan $L_n = \prod_{k=1}^n \frac{g(X_k)}{f(X_k)}$ adalah martingale di bawah $f$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta $E_f\!\left[\frac{g(X)}{f(X)}\right] = \sum_x \frac{g(x)}{f(x)} f(x) = \sum_x g(x) = 1$, lalu terapkan pola martingale perkalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koin diuji antara hipotesis nol $p=0{,}5$ ($f$) dan alternatif $p=0{,}7$ ($g$). Satu hasil angka memberi faktor $0{,}7/0{,}5=1{,}4$; gambar memberi $0{,}3/0{,}5=0{,}6$. Harapan di bawah $f$ adalah $0{,}5(1{,}4)+0{,}5(0{,}6)=1{,}0$. Latihan: hitung $L_2$ jika dua lemparan pertama adalah (angka, gambar) ($0{,}84$).</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada distribusi diskret dengan dukungan positif yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani martingale ke statistika inferensial (uji rasio berurutan Wald).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung harapan $g(X)/f(X)$ di bawah distribusi alternatif $g$ alih-alih distribusi nol $f$.</p>

  <p><strong>Catatan:</strong> Di bawah hipotesis nol, nilai harapan rasio kemungkinan selalu sama dengan satu.</p>
  </details>

  <details>
  <summary><h3>E. Audit syarat integrabilitas pada martingale tak standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa jebakan gagal integrabilitas pada martingale perkalian dan eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan $E[|M_n|] \lt \infty$ secara eksplisit.</li>
    <li>Identifikasi potensi pembagian nol pada rasio $g/f$.</li>
    <li>Pencocokan hasil satu langkah terhadap nilai awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh perkalian dan rasio, syarat $f(x)\gt 0$ pada seluruh dukungan wajib dipenuhi agar tidak muncul nilai tak hingga (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: (1) pastikan penyebut selalu positif; (2) hitung $E[|X_k|]$; (3) uji $E[M_1]=M_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $f(x)=0$ di suatu titik sementara $g(x)\gt 0$, maka rasio $g/f$ tidak terdefinisi. Pada $X_k$ Cauchy, $M_n$ tak terintegral. Latihan: periksa apakah $L_n$ tetap martingale bila $g(x)=0$ di satu titik (ya, asalkan $f(x)\gt 0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit teknis pra-pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kerangka checklist Bab 4 sebelum masuk ke submartingale Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kemungkinan penyebut bernilai nol pada kasus rasio distribusi.</p>

  <p><strong>Catatan:</strong> Selalu pastikan dukungan hipotesis alternatif termuat di dalam dukungan hipotesis nol.</p>
  </details>

<p><strong>Catatan:</strong> Sifat martingale tidak terbatas pada penjumlahan; banyak proses perkalian dan proporsi juga bersifat martingale.</p>
</details>

<details>
<summary><h2>Bab 7: Submartingale dan supermartingale</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperluas kesamaan permainan adil menjadi ketaksamaan: proses yang cenderung naik (submartingale) dan proses yang cenderung turun (supermartingale).</p>

  <details>
  <summary><h3>A. Definisi formal submartingale dan supermartingale</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi matematis kedua jenis proses beserta arah ketaksamaan nilai harapan bersyaratnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Submartingale: $E[X_{n+1}\mid\mathcal{F}_n] \ge X_n$.</li>
    <li>Supermartingale: $E[X_{n+1}\mid\mathcal{F}_n] \le X_n$.</li>
    <li>Sifat bahwa $-X_n$ membalik status keduanya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses teradaptasi dan terintegral $(X_n)$ disebut **submartingale** jika $E[X_{n+1}\mid\mathcal{F}_n] \ge X_n$, dan **supermartingale** jika $E[X_{n+1}\mid\mathcal{F}_n] \le X_n$ a.s. untuk semua $n\ge 0$ (Williams, 1991; Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola monotonik: submartingale memenuhi $E[X_n] \le E[X_{n+1}]$, sedangkan supermartingale memenuhi $E[X_n] \ge E[X_{n+1}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saldo pemain di meja rolet Eropa ($\mu=-1/37$) adalah supermartingale; tabungan dengan bunga positif tetap adalah submartingale; setiap martingale sekaligus merupakan submartingale dan supermartingale. Latihan: klasifikasikan $X_n = S_n + 0{,}2n$ (submartingale).</p>

  <h4>Batas Cakupan</h4>
  <p>Waktu diskret terintegral penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar ketaksamaan maksimal Doob dan strategi taruhan kasino Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar arah tanda karena mengira kata 'sub' berarti nilainya cenderung turun.</p>

  <p><strong>Catatan:</strong> Ingat: 'sub' merujuk pada posisi nilai *saat ini* yang berada di bawah rata-rata masa depannya.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi cembung dari martingale menghasilkan submartingale</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan ketaksamaan Jensen bersyarat untuk menunjukkan bahwa transformasi cembung mengubah martingale menjadi submartingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan Jensen: $\phi(E[M_{n+1}\mid\mathcal{F}_n]) \le E[\phi(M_{n+1})\mid\mathcal{F}_n]$.</li>
    <li>Contoh klasik: $|M_n|$, $M_n^2$, dan $\max(M_n, c)$.</li>
    <li>Syarat integrabilitas $E[|\phi(M_n)|] \lt \infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(M_n)$ adalah martingale dan $\phi$ adalah fungsi cembung dengan $E[|\phi(M_n)|]\lt\infty$, maka $(\phi(M_n))$ adalah submartingale (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: $E[\phi(M_{n+1})\mid\mathcal{F}_n] \ge \phi(E[M_{n+1}\mid\mathcal{F}_n]) = \phi(M_n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk jalan acak simetris $S_n$, baik $|S_n|$, $S_n^2$, maupun $\max(S_n, 0)$ adalah submartingale karena fungsi nilai mutlak, kuadrat, dan maksimum keduanya cembung. Latihan: klasifikasikan $-\max(S_n, 0)$ (supermartingale, karena fungsi cekung).</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi fungsi cembung satu peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa $S_n^2$ naik rata-rata $+1$ per langkah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi cembung dari supermartingale pasti tetap supermartingale (salah, harus tak turun juga).</p>

  <p><strong>Catatan:</strong> Jika $X_n$ submartingale dan $\phi$ cembung *tak turun*, maka $\phi(X_n)$ tetap submartingale.</p>
  </details>

  <details>
  <summary><h3>C. Ketaksamaan maksimal Doob untuk submartingale tak negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketaksamaan maksimal Doob untuk membatasi peluang nilai maksimum sebuah proses melampaui ambang tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $P(\max_{0\le k\le n} X_k \ge c) \le E[X_n]/c$.</li>
    <li>Perbandingan terhadap ketaksamaan Markov biasa pada waktu akhir $n$.</li>
    <li>Penerapan pada $X_n = S_n^2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap submartingale tak negatif $(X_k)_{k=0}^n$ dan $c \gt 0$, berlaku ketaksamaan maksimal Doob: $P\!\left(\max_{0 \le k \le n} X_k \ge c\right) \le \frac{E[X_n]}{c}$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan $X_k \ge 0$ dan submartingale; (2) hitung $E[X_n]$ pada waktu akhir; (3) bagi dengan $c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk jalan acak simetris $n=100$, terapkan pada submartingale $X_k = S_k^2$ ($E[S_{100}^2]=100$). Peluang $\max_{k\le 100} |S_k| \ge 20$ sama dengan $P(\max S_k^2 \ge 400) \le 100/400 = 0{,}2500$. Latihan: hitung batas atas untuk ambang $|S_k| \ge 25$ ($100/625 = 0{,}1600$).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi probabilitas ekor pertama Doob tanpa batas $L^p$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat ketaksamaan Markov dan Chebyshev dari Buku 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas Doob langsung pada martingale $S_n$ yang dapat bernilai negatif.</p>

  <p><strong>Catatan:</strong> Untuk menggunakan Doob, ubah $S_n$ menjadi $|S_n|$ atau $S_n^2$ terlebih dulu agar tak negatif.</p>
  </details>

  <details>
  <summary><h3>D. Dekomposisi Doob menjadi martingale dan proses dapat diprediksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan dekomposisi Doob yang memecah sembarang submartingale menjadi bagian adil dan bagian tren menaik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $X_n = M_n + A_n$ dengan $A_0=0$.</li>
    <li>Definisi $A_n = \sum_{k=1}^n E[X_k - X_{k-1}\mid\mathcal{F}_{k-1}]$.</li>
    <li>Sifat bahwa $A_n$ tak turun dan dapat diprediksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap submartingale diskret $(X_n)$ dapat ditulis secara tunggal sebagai $X_n = M_n + A_n$, di mana $(M_n)$ martingale dan $(A_n)$ proses tak turun yang dapat diprediksi dengan $A_0=0$ (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kenaikan $A_k - A_{k-1} = E[X_k - X_{k-1}\mid\mathcal{F}_{k-1}] \ge 0$, lalu tetapkan $M_n = X_n - A_n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada submartingale $X_n = S_n^2$, kenaikan bersyarat adalah $E[S_k^2 - S_{k-1}^2\mid\mathcal{F}_{k-1}] = 1$, sehingga $A_n = n$ dan $M_n = S_n^2 - n$. Latihan: tentukan dekomposisi Doob dari $X_n = S_n + 0{,}3n$ ($M_n=S_n, A_n=0{,}3n$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus waktu diskret di mana dekomposisi Doob sangat elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal-usul suku kompensator $-n$ pada Bab 5 secara umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $A_n$ boleh bergantung pada hasil putaran $n$ sendiri.</p>

  <p><strong>Catatan:</strong> Kompensator $A_n$ selalu ditentukan satu langkah lebih awal ($\mathcal{F}_{n-1}$).</p>
  </details>

  <details>
  <summary><h3>E. Ketaksamaan Azuma-Hoeffding untuk batas selisih terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas atas peluruhan eksponensial bagi ekor martingale yang besarnya kenaikan tiap langkah terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $|M_k - M_{k-1}| \le c_k$.</li>
    <li>Rumus $P(M_n - M_0 \ge t) \le \exp\!\left(-\frac{t^2}{2\sum_{k=1}^n c_k^2}\right)$.</li>
    <li>Penerapan praktis untuk deviasi besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(M_n)$ martingale dengan kenaikan terbatas $|M_k - M_{k-1}| \le c_k$, maka untuk setiap $t \gt 0$ berlaku ketaksamaan Azuma-Hoeffding: $P(M_n - M_0 \ge t) \le \exp\!\left(-\frac{t^2}{2\sum c_k^2}\right)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari batas atas $c_k$; (2) jumlahkan $c_k^2$; (3) substitusi $t$ ke rumus eksponensial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk jalan acak simetris ($c_k=1$) selama $n=100$, peluang $S_{100} \ge 20$ dibatasi $\exp(-400/200) = e^{-2} \approx 0{,}1353$; peluang $S_{100} \ge 30$ dibatasi $\exp(-900/200) = e^{-4{,}5} \approx 0{,}0111$. Latihan: hitung batas untuk $n=400, t=40$ ($e^{-2} \approx 0{,}1353$).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi satu sisi; batas dua sisi $|M_n-M_0|\ge t$ cukup dikalikan $2$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas batas Hoeffding (Buku 17) ke proses berkorelasi martingale.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor pengali $2$ pada penyebut eksponen $2\sum c_k^2$.</p>

  <p><strong>Catatan:</strong> Batas Azuma-Hoeffding jauh lebih tajam daripada batas Chebyshev maupun Doob untuk deviasi besar.</p>
  </details>

  <details>
  <summary><h3>F. Audit arah ketaksamaan sub dan supermartingale</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kembali tanda ketaksamaan agar tidak tertukar antara submartingale, supermartingale, dan martingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian langsung dengan $E[X_1] - E[X_0]$.</li>
    <li>Uji perubahan tanda bila proses dikalikan $-1$.</li>
    <li>Cek penerapan pada kasus batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $E[X_n]$ selalu monotonik tak turun untuk submartingale dan tak naik untuk supermartingale, uji satu langkah langsung menyingkap salah label (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta = E[X_{n+1}\mid\mathcal{F}_n] - X_n$: jika $\Delta \ge 0$ maka sub; jika $\Delta \le 0$ maka super.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $X_n = S_n^2$, $\Delta = +1 \ge 0$ (submartingale). Untuk $Y_n = -S_n^2$, $\Delta = -1 \le 0$ (supermartingale). Latihan: uji $Z_n = e^{-S_n}$ pada jalan acak simetris ($E[e^{-\xi}] = \cosh(1) \gt 1$, submartingale).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur verifikasi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga ketepatan label pada tabel sifat Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut proses eksponensial $e^{S_n}$ martingale padahal $E[e^\xi] \gt 1$ (sebenarnya submartingale).</p>

  <p><strong>Catatan:</strong> Selalu periksa dengan ketaksamaan Jensen bila memakai fungsi tak linear.</p>
  </details>

<p><strong>Catatan:</strong> Cara mengingat: 'super' berarti nilai saat ini lebih tinggi (unggul) dari harapan masa depan sehingga cenderung turun; 'sub' berarti sebaliknya.</p>
</details>

<details>
<summary><h2>Bab 8: Martingale dan permainan adil</h2></summary>

<p><em>Konteks bab:</em> Bab ini menghubungkan teori martingale dengan transformasi strategi taruhan: membuktikan secara umum bahwa tidak ada sistem taruhan yang bisa mengalahkan permainan adil.</p>

  <details>
  <summary><h3>A. Transformasi martingale oleh strategi taruhan $H_n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan saldo akumulasi $(H \cdot M)_n$ akibat pemasangan taruhan yang bergantung pada riwayat masa lalu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $(H \cdot M)_n = \sum_{k=1}^n H_k(M_k - M_{k-1})$.</li>
    <li>Syarat strategi $H_k$ dapat diprediksi (terukur $\mathcal{F}_{k-1}$).</li>
    <li>Syarat keterbatasan taruhan $|H_k| \le C$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(M_n)$ adalah martingale dan $(H_n)$ proses dapat diprediksi yang terbatas, maka transformasi martingale $Y_n = Y_0 + \sum_{k=1}^n H_k(M_k - M_{k-1})$ juga merupakan martingale (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: $E[Y_{n+1}-Y_n\mid\mathcal{F}_n] = H_{n+1} E[M_{n+1}-M_n\mid\mathcal{F}_n] = H_{n+1}\cdot 0 = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemain mengubah ukuran taruhannya tiap putaran menjadi $1$ jika sebelumnya menang dan $3$ jika sebelumnya kalah pada koin adil. Karena $H_k \in \{1,3\}$ ditentukan sebelum lemparan ke-$k$ dan terbatas, $E[Y_n] = Y_0$ tetap berlaku di setiap putaran $n$. Latihan: ulangi bukti bila $M_n$ adalah supermartingale dan $H_k \ge 0$ (tetap supermartingale).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk strategi taruhan yang sah (tanpa mengintip masa depan) dan berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa sistem taruhan kasino Bab 17 gagal menghasilkan keuntungan positif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memasang taruhan besar setelah kalah beruntun mampu menciptakan nilai harapan positif.</p>

  <p><strong>Catatan:</strong> Tidak ada rumus manajemen taruhan terhingga yang mampu mengubah permainan adil menjadi menguntungkan.</p>
  </details>

  <details>
  <summary><h3>B. Dampak permainan tak adil di bawah strategi taruhan positif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa strategi taruhan tak negatif $H_k \ge 0$ selalu mempertahankan sifat supermartingale pada permainan kasino.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $M_n$ supermartingale dan $H_k \ge 0$, maka $(H\cdot M)_n$ tetap supermartingale.</li>
    <li>Akibat langsung $E[Y_n] \le Y_0$.</li>
    <li>Mengapa tidak mungkin menyulap permainan merugikan menjadi adil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(M_n)$ supermartingale dan $(H_n)$ dapat diprediksi dengan $0 \le H_n \le C$, maka proses keuntungan $Y_n = (H\cdot M)_n$ memenuhi $E[Y_{n+1}\mid\mathcal{F}_n] \le Y_n$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena $H_{n+1} \ge 0$, perkalian ketaksamaan $E[M_{n+1}-M_n\mid\mathcal{F}_n] \le 0$ tidak membalik arah tanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rolet Eropa, berapa pun variasi taruhan non-negatif yang dipakai dalam $100$ putaran, rata-rata saldo akhir tetap kurang dari atau sama dengan saldo awal. Latihan: jelaskan mengapa strategi 'pasang $0$ selamanya' membuat $Y_n \equiv 0$ (satu-satunya cara menjaga $E[Y_n]=0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada strategi dengan batas modal dan batas putaran terhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar analisis kekalahan jangka panjang pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan taruhan pada rolet mampu menutup kerugian rata-rata rumah kasino.</p>

  <p><strong>Catatan:</strong> Taruhan yang makin besar justru memperbesar eksposur terhadap keuntungan rumah kasino.</p>
  </details>

  <details>
  <summary><h3>C. Contoh numerik saldo di bawah strategi taruhan adaptif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi eksak saldo dua putaran untuk strategi taruhan yang bergantung pada hasil putaran pertama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon kemungkinan 4 jalur hasil.</li>
    <li>Perhitungan saldo akhir masing-masing jalur.</li>
    <li>Verifikasi rata-rata akhir tepat sama dengan saldo awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan langsung pada pohon kecil memverifikasi teorema transformasi martingale secara konkret (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun: Putaran 1 ($H_1=10$), lalu jika menang pasang $H_2=20$, jika kalah pasang $H_2=5$. Hitung $Y_2$ di keempat jalur dan rata-ratakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mulai $Y_0=100$ pada koin adil. Jalur $MM$: $100+10+20=130$; jalur $MK$: $100+10-20=90$; jalur $KM$: $100-10+5=95$; jalur $KK$: $100-10-5=85$. Rata-rata $(130+90+95+85)/4 = 400/4 = 100$. Latihan: ulangi bila saat kalah pasang $H_2=20$ (jalur $KM=110, KK=70$, rata-rata tetap $100$).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi manual dua atau tiga putaran.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca melihat secara nyata bahwa variasi bentuk distribusi tidak mengubah titik tengah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira strategi yang menghasilkan 3 jalur untung dan 1 jalur rugi besar memiliki harapan positif.</p>

  <p><strong>Catatan:</strong> Besarnya kerugian pada jalur terburuk selalu mengimbangi kemenangan pada jalur-jalur kecil.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan median dan nilai harapan pada taruhan asimetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa permainan adil dengan strategi berlipat dapat terlihat sering menang menurut median namun tetap berharapan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi miring kiri akibat banyak kemenangan kecil dan sedikit kerugian besar.</li>
    <li>Peluang untung lebih dari $50\%$ tetapi rata-rata tetap nol.</li>
    <li>Pelajaran penting bagi evaluasi risiko.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi martingale dapat mengubah kemiringan distribusi keuntungan secara drastis (membuat $P(Y_n \gt Y_0) \gt 1/2$) tanpa pernah menggeser rata-rata $E[Y_n] = Y_0$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua metrik sekaligus: peluang berakhir untung $P(Y_n \gt Y_0)$ dan nilai harapan $E[Y_n]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam strategi lipat 5 putaran (modal $31$), pemain menang $+1$ dengan peluang $31/32 = 0{,}9688$ namun kalah $-31$ dengan peluang $1/32 = 0{,}0312$. Median positif ($+1$), tetapi harapan $(31 - 31)/32 = 0$. Latihan: cek untuk 7 putaran (modal $127$, $P(\text{menang})=0{,}9922$, $E=0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi distribusi biner ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar psikologi risiko pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai sebuah strategi menguntungkan hanya karena '9 dari 10 kali berhasil'.</p>

  <p><strong>Catatan:</strong> Tingkat kemenangan tinggi tidak ada artinya bila satu kegagalan menyapu habis seluruh keuntungan sebelumnya.</p>
  </details>

  <details>
  <summary><h3>E. Audit syarat keterbatasan strategi taruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah strategi taruhan memenuhi batas $|H_n| \le C$ dan tidak melanggar aturan keterprediksian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan batas atas modal nyata.</li>
    <li>Verifikasi indeks $H_n$ berada di $\mathcal{F}_{n-1}$.</li>
    <li>Peringatan terhadap asumsi modal tak terbatas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema transformasi martingale selalu menjamin $E[Y_n]=Y_0$ untuk modal dan jumlah putaran terhingga; anomali hanya muncul saat mengandaikan taruhan dan modal tak terbatas (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: (1) apakah $H_n$ ditentukan sebelum putaran $n$? (2) apakah ada batas modal maksimum? (3) apakah $n$ berhingga?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: strategi gandakan taruhan tanpa batas ($H_n = 2^{n-1}$) tetap adil di setiap $n$ berhingga, namun gagal di limit $n\to\infty$ karena melanggar keterintegralan seragam. Latihan: identifikasi syarat mana yang dilanggar oleh kasino dengan batas meja maksimum Rp10 juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit teknis pra-penerapan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan menuju waktu berhenti Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan teori modal tak terbatas dengan kondisi permainan dunia nyata.</p>

  <p><strong>Catatan:</strong> Di dunia nyata, setiap meja selalu memiliki batas maksimum taruhan dan setiap pemain memiliki modal terbatas.</p>
  </details>

<p><strong>Catatan:</strong> Prinsip utama: transformasi martingale dari proses yang dapat diprediksi tetap menghasilkan martingale.</p>
</details>

<details>
<summary><h2>Bab 9: Waktu berhenti sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperkenalkan konsep waktu berhenti (*stopping time*) sebagai aturan berhenti yang hanya bergantung pada informasi masa lalu dan saat ini.</p>

  <details>
  <summary><h3>A. Definisi formal waktu berhenti terhadap filtrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi baku waktu berhenti diskret dan membedakan contoh sah dari yang tidak sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kejadian $\{T = n\} \in \mathcal{F}_n$ untuk semua $n$.</li>
    <li>Kesetaraan dengan $\{T \le n\} \in \mathcal{F}_n$.</li>
    <li>Nilai $T$ boleh berupa $\infty$ bila tidak pernah berhenti.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak $T : \Omega \to \{0,1,2,\dots,\infty\}$ disebut waktu berhenti (*stopping time*) terhadap filtrasi $(\mathcal{F}_n)$ jika $\{T = n\} \in \mathcal{F}_n$ untuk setiap $n \ge 0$ (Williams, 1991; Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji praktis: tanyakan apakah keputusan 'berhenti di putaran $n$' dapat diambil hanya dari buku catatan hingga putaran $n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh sah: 'berhenti pertama kali saldo menyentuh $+10$ atau $-10$'. Contoh tidak sah: 'berhenti satu putaran sebelum saldo turun'. Latihan: tentukan apakah $T = \min\{n \ge 1 : X_n = 6 \text{ dan } X_{n-1}=6\}$ waktu berhenti sah (ya).</p>

  <h4>Batas Cakupan</h4>
  <p>Waktu diskret; tidak membahas waktu berhenti kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung bagi Teorema Pemberhentian Opsional Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap waktu pencapaian nilai maksimum sepanjang seluruh eksperimen $T_{\max}$ adalah waktu berhenti.</p>

  <p><strong>Catatan:</strong> Waktu puncak baru diketahui setelah seluruh eksperimen selesai, bukan saat puncak itu terjadi.</p>
  </details>

  <details>
  <summary><h3>B. Operasi aljabar dua waktu berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa minimum, maksimum, dan jumlah dua waktu berhenti sah tetap merupakan waktu berhenti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $\{\min(S,T) \le n\} = \{S \le n\} \cup \{T \le n\}$.</li>
    <li>Identitas $\{\max(S,T) \le n\} = \{S \le n\} \cap \{T \le n\}$.</li>
    <li>Penerapan pada proses yang dihentikan $M_{n \wedge T}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $S$ dan $T$ adalah waktu berhenti terhadap $(\mathcal{F}_n)$, maka $\min(S,T)$ (ditulis $S \wedge T$), $\max(S,T)$ (ditulis $S \vee T$), dan $S+T$ semuanya juga merupakan waktu berhenti (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ketertutupan $\sigma$-aljabar terhadap gabungan dan irisan hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $T_a$ adalah waktu pertama menyentuh $+a$ dan $T_{-b}$ waktu pertama menyentuh $-b$, maka waktu keluar dari selang $(-b,a)$ adalah $T = T_a \wedge T_{-b}$ yang dijamin sah. Latihan: buktikan bahwa $T \wedge 100$ selalu waktu berhenti terbatas.</p>

  <h4>Batas Cakupan</h4>
  <p>Kombinasi hingga dua waktu berhenti.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung konstruksi proses berhenti $M_{n \wedge T}$ di subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa selisih $T - S$ belum tentu waktu berhenti.</p>

  <p><strong>Catatan:</strong> Memotong $T$ dengan konstanta $n$ ($T \wedge n$) selalu menghasilkan waktu berhenti terbatas.</p>
  </details>

  <details>
  <summary><h3>C. Proses yang dihentikan $M_{n \wedge T}$ tetap martingale</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika sebuah martingale dihentikan pada waktu berhenti $T$, proses hasilnya tetap merupakan martingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan $M_{n \wedge T} = M_0 + \sum_{k=1}^n \mathbf{1}(T \ge k)(M_k - M_{k-1})$.</li>
    <li>Pembuktian bahwa indikator $\mathbf{1}(T \ge k)$ dapat diprediksi.</li>
    <li>Akibat $E[M_{n \wedge T}] = E[M_0]$ selalu berlaku tanpa syarat tambahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap martingale $(M_n)$ dan setiap waktu berhenti $T$, proses yang dihentikan $(M_{n \wedge T})_{n\ge 0}$ selalu merupakan martingale sehingga $E[M_{n\wedge T}] = E[M_0]$ untuk setiap $n$ berhingga (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat bahwa $\{T \ge k\} = \{T \le k-1\}^c \in \mathcal{F}_{k-1}$, lalu gunakan teorema transformasi martingale Bab 8 dengan $H_k = \mathbf{1}(T \ge k)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pemain berhenti saat untung $+1$ atau maksimal setelah $n=10$ putaran, maka $E[M_{10 \wedge T}] = M_0$ selalu berlaku pasti tanpa pengecualian. Latihan: periksa apakah proses yang dihentikan dari supermartingale tetap supermartingale (ya).</p>

  <h4>Batas Cakupan</h4>
  <p>Terbukti untuk setiap waktu berhenti pada batas $n$ berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah jembatan terpenting menuju batas limit $n \to \infty$ di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $E[M_{n\wedge T}]=E[M_0]$ otomatis membolehkan kita menukar limit $E[\lim M_{n\wedge T}] = \lim E[M_{n\wedge T}]$.</p>

  <p><strong>Catatan:</strong> Pertukaran limit dan nilai harapan selalu memerlukan syarat tambahan agar aman.</p>
  </details>

  <details>
  <summary><h3>D. Contoh waktu berhenti klasik pada jalan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keabsahan dan keterhinggaan beberapa contoh waktu berhenti pada jalan acak simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu keluar selang $(-b, a)$.</li>
    <li>Waktu pertama menyentuh level target $a$.</li>
    <li>Waktu berhenti terbatas $T \wedge N$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jalan acak simetris, waktu pertama mencapai level $a \gt 0$ memenuhi $P(T_a \lt \infty) = 1$ namun memiliki harapan tak hingga $E[T_a] = \infty$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan dengan tegas antara berhenti *hampir pasti* ($P(T\lt\infty)=1$) dan memiliki *rata-rata waktu berhenti berhingga* ($E[T]\lt\infty$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu keluar dari selang $(-10, 10)$ memiliki $E[T]=100\lt\infty$, sedangkan waktu pertama mencapai $+10$ tanpa batas bawah memiliki $P(T\lt\infty)=1$ tetapi $E[T]=\infty$. Latihan: jelaskan konsekuensi $M_{T_{10}} = 10 \ne 0 = M_0$ pada contoh ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan sifat rekurensi jalan acak satu dimensi tanpa pembuktian panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas alasan dibutuhkannya syarat Teorema Pemberhentian Opsional Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap aturan berhenti yang pasti berakhir ($P(T\lt\infty)=1$) aman dipakai untuk $E[M_T]=E[M_0]$.</p>

  <p><strong>Catatan:</strong> Berhenti pasti dengan waktu rata-rata tak hingga justru menjadi sumber jebakan strategi martingale.</p>
  </details>

  <details>
  <summary><h3>E. Audit keabsahan aturan berhenti pada soal cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa deskripsi aturan berhenti dalam bahasa sehari-hari untuk memastikan memenuhi $\{T=n\}\in\mathcal{F}_n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Terjemahan bahasa alami ke dalam kejadian formal.</li>
    <li>Deteksi aturan yang merujuk ke nilai masa depan.</li>
    <li>Klasifikasi batas atas $T$ (terbatas vs tak terbatas).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi formal $\{T=n\} \in \mathcal{F}_n$ mencegah kekeliruan pemodelan dalam semua soal aplikasi (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan dua hal: (1) apakah $\{T=n\}$ bisa diputuskan di akhir putaran $n$? (2) apakah ada batas waktu maksimum $K$?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'berhenti setelah tiga kali menang berturut-turut' sah (tak terbatas). 'Berhenti tepat pada kemenangan terakhir dalam sesi 20 putaran' tidak sah karena baru diketahui di putaran ke-20. Latihan: klasifikasikan 'berhenti saat saldo melampaui 2 kali saldo awal atau pada putaran ke-50' (sah dan terbatas).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan logis sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum masuk ke puncak teori di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan yang mengacu pada 'seluruh sesi' tetap bisa dievaluasi di tengah sesi.</p>

  <p><strong>Catatan:</strong> Selalu pisahkan antara aturan daring (online) yang sah dan aturan surut (retrospective) yang tidak sah.</p>
  </details>

<p><strong>Catatan:</strong> Aturan berhenti sah tidak boleh menuntut kemampuan meramal satu langkah ke depan.</p>
</details>

<details>
<summary><h2>Bab 10: Teorema pemberhentian opsional</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan Teorema Pemberhentian Opsional (Optional Stopping Theorem / OST) beserta tiga syarat kecukupannya dan penerapannya pada masalah kebangkrutan penjudi.</p>

  <details>
  <summary><h3>A. Pernyataan OST dan tiga syarat kecukupan utama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk praktis Teorema Pemberhentian Opsional beserta tiga kondisi standar agar $E[M_T] = E[M_0]$ berlaku sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi (a): $T$ terbatas ($T \le K$ pasti).</li>
    <li>Kondisi (b): $T \lt \infty$ a.s. dan $|M_{n\wedge T}| \le K$ terbatas seragam.</li>
    <li>Kondisi (c): $E[T] \lt \infty$ dan kenaikan $|M_{k}-M_{k-1}| \le K$ terbatas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(M_n)$ martingale dan $T$ waktu berhenti, maka $E[M_T] = E[M_0]$ berlaku apabila salah satu syarat berikut terpenuhi: (a) $T \le K$; (b) $P(T\lt\infty)=1$ dan $|M_{n\wedge T}|\le K$; atau (c) $E[T]\lt\infty$ dan kenaikan $|M_{n+1}-M_n|\le K$ (Williams, 1991; Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib sebelum menulis $E[M_T]=E[M_0]$: pilih dan buktikan minimal satu dari kondisi (a), (b), atau (c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jalan acak simetris yang berhenti di $0$ atau $N$, proses berhenti $S_{n\wedge T}$ selalu berada di dalam $[0,N]$ sehingga kondisi (b) terpenuhi. Latihan: tentukan kondisi OST mana yang cocok untuk permainan yang dibatasi paling banyak $50$ putaran (kondisi a).</p>

  <h4>Batas Cakupan</h4>
  <p>Tiga kondisi praktis S1; integrabilitas seragam abstrak dibahas singkat sebagai catatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh perhitungan kebangkrutan Bab 10, Bab 13, dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan $E[M_T] = E[M_0]$ begitu saja tanpa memeriksa satu pun dari ketiga syarat OST.</p>

  <p><strong>Catatan:</strong> Pada kondisi $E[T]=\infty$ dan $M_{n\wedge T}$ tak terbatas, OST hampir pasti gagal.</p>
  </details>

  <details>
  <summary><h3>B. Aplikasi OST pada peluang kebangkrutan pemain adil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus eksak peluang menang $a/N$ pada masalah kebangkrutan penjudi (*gambler's ruin*) adil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setup modal awal $a$, target $N$, bangkrut di $0$.</li>
    <li>Penerapan OST pada martingale $S_n$ dengan syarat (b).</li>
    <li>Penyelesaian $a = N \cdot P(S_T=N)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jalan acak simetris mulai dari $S_0=a \in \{0,\dots,N\}$ dengan $T=\min\{n: S_n \in \{0,N\}\}$, berlaku $P(S_T=N) = a/N$ dan $P(S_T=0) = (N-a)/N$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $E[S_T] = E[S_0] \Rightarrow N\cdot p_{\text{win}} + 0\cdot(1-p_{\text{win}}) = a \Rightarrow p_{\text{win}} = a/N$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mulai dengan modal $a=30$ dan target $N=100$, peluang menang adalah $30/100 = 0{,}3000$ dan peluang bangkrut $0{,}7000$. Mulai $a=20$ target $N=50$ memberi $0{,}4000$. Latihan: hitung peluang menang bila modal $a=15$ dan target $N=60$ ($0{,}2500$).</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah $\pm 1$ dengan peluang adil $p=1/2$.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu bukti paling singkat dan elegan di seluruh matematika peluang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $p_{\text{win}} = a/(N-a)$ alih-alih $a/N$.</p>

  <p><strong>Catatan:</strong> Ingat: saat $a=N$, peluang menang wajib tepat $1$.</p>
  </details>

  <details>
  <summary><h3>C. Waktu berhenti rata-rata adil via $S_n^2 - n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan OST pada martingale kuadratik terkompensasi untuk menurunkan rumus waktu permainan rata-rata $E[T] = a(N-a)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $E[S_T^2 - T] = E[S_0^2 - 0] = a^2$.</li>
    <li>Substitusi $E[S_T^2] = N^2 \cdot (a/N) = aN$.</li>
    <li>Penyelesaian $E[T] = aN - a^2 = a(N-a)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kebangkrutan penjudi adil dengan modal awal $a$ dan batas $0$ serta $N$, ekspektasi jumlah putaran adalah $E[T] = a(N-a)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan OST pada $M_n = S_n^2 - n$ menggunakan batas $T \wedge k$, lalu ambil limit $k \to \infty$ (konvergensi monotonik untuk $T \wedge k$ dan dominasi untuk $S_{T\wedge k}^2 \le N^2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $a=30, N=100$, diperoleh $E[T] = 30 \times 70 = 2100$ putaran. Untuk $a=20, N=50$, diperoleh $E[T] = 20 \times 30 = 600$ putaran. Latihan: hitung $E[T]$ untuk $a=50, N=100$ ($2500$ putaran).</p>

  <h4>Batas Cakupan</h4>
  <p>Jalan acak simetris pada batas serap $[0,N]$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis peluang menang Bab 10.B dengan durasi permainan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $E[T] = a^2$ karena lupa mengurangi dari $E[S_T^2] = aN$.</p>

  <p><strong>Catatan:</strong> Waktu permainan terlama terjadi tepat saat modal awal berada di tengah ($a = N/2$).</p>
  </details>

  <details>
  <summary><h3>D. Aplikasi OST pada jalan acak bias via martingale De Moivre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menang dan waktu rata-rata pada permainan tak adil ($p \ne q$) menggunakan $(q/p)^{S_n}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan OST pada $M_n = (q/p)^{S_n}$ dengan batas $[0,N]$.</li>
    <li>Isolasi peluang menang $P(S_T=N) = \frac{1 - (q/p)^a}{1 - (q/p)^N}$.</li>
    <li>Penerapan $S_n - n\mu$ untuk memperoleh $E[T]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $r = q/p \ne 1$, peluang mencapai $N$ sebelum $0$ adalah $p_w = \frac{1 - r^a}{1 - r^N}$, dan waktu rata-rata memenuhi $E[T] = \frac{N p_w - a}{p - q}$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $r=q/p$; (2) cari $p_w$; (3) substitusi $p_w$ ke rumus $E[T] = (a - N p_w)/(q - p)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p=0{,}4, q=0{,}6$ ($r=1{,}5$), modal $a=3$, target $N=10$: $p_w = (1 - 1{,}5^3)/(1 - 1{,}5^{10}) \approx 0{,}0419$ dan $E[T] = (3 - 10(0{,}0419))/0{,}2 \approx 12{,}90$ putaran. Latihan: cek rumus untuk $p=18/37, a=10, N=20$ ($p_w \approx 0{,}3680, E[T] \approx 97{,}66$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $p \ne q$ dan $p,q \in (0,1)$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus utama kajian permainan kasino pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda penyebut sehingga memperoleh waktu rata-rata $E[T]$ bernilai negatif.</p>

  <p><strong>Catatan:</strong> Nilai $E[T]$ selalu positif; bila negatif, periksa kembali urutan pengurangan $p-q$ vs $q-p$.</p>
  </details>

  <details>
  <summary><h3>E. Identitas Wald untuk jumlah langkah acak berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan OST pada martingale kompensasi $S_n - n\mu$ untuk memperoleh identitas Abraham Wald.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $E[S_T] = E[T] \cdot E[X_1]$.</li>
    <li>Syarat $E[T] \lt \infty$ dan $E[|X_1|] \lt \infty$.</li>
    <li>Contoh aplikasi pada lemparan dadu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X_1, X_2, \dots$ i.i.d. dengan $E[|X_1|]\lt\infty$ dan $T$ waktu berhenti dengan $E[T]\lt\infty$, maka berlaku identitas Wald: $E\!\left[\sum_{k=1}^T X_k\right] = E[T]\,E[X_1]$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan OST pada $M_n = S_n - nE[X_1]$ sehingga $E[S_T - TE[X_1]] = E[M_0] = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dadu adil ($E[X_1]=3{,}5$) dilempar berulang hingga berhenti dengan rata-rata $E[T]=10$ lemparan (misal berdasarkan aturan berhenti terpisah). Nilai harapan jumlah mata dadu adalah $10 \times 3{,}5 = 35{,}0$. Latihan: hitung $E[S_T]$ bila koin adil ($E[X_1]=0{,}5$) berhenti dengan $E[T]=8$ ($4{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Wajib memenuhi syarat $E[T] \lt \infty$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara terpadu asal-usul rumus $E[T]$ pada kebangkrutan penjudi bias.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan identitas Wald pada waktu berhenti pertama mencapai $+1$ ($E[S_T]=1$ namun $E[T]E[X_1]=0$) karena lupa $E[T]=\infty$.</p>

  <p><strong>Catatan:</strong> Pertentangan $1 = 0$ langsung membuktikan bahwa $E[T]$ pasti tak hingga.</p>
  </details>

  <details>
  <summary><h3>F. Mengapa OST gagal pada strategi gandakan taruhan tak terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara presisi syarat OST mana yang dilanggar oleh strategi *martingale doubling* klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan berhenti di kemenangan pertama $T = \inf\{n: S_n = 1\}$.</li>
    <li>Fakta $P(T\lt\infty)=1$ namun $E[|M_{n\wedge T}|]$ tak terbatas.</li>
    <li>Dampak munculnya batas modal terhadap kegagalan strategi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada strategi gandakan taruhan ($1,2,4,\dots$) dengan modal tak terbatas, $M_T = 1$ hampir pasti padahal $M_0 = 0$; OST gagal karena proses berhenti $M_{n\wedge T}$ tidak terbatas seragam dan memiliki $E[|M_{n\wedge T}|] \to \infty$ (atau pada kerugian penuh memiliki $E[|M_T|]$ tak terintegrasi seragam) (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa: untuk $n$ tetap, $M_{n\wedge T} = 1$ dengan peluang $1 - 2^{-n}$ dan $-(2^n - 1)$ dengan peluang $2^{-n}$, sehingga $E[M_{n\wedge T}] = 0$ selalu bertahan!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=10$, peluang kalah $10$ kali berturut-turut memang kecil ($1/1024 \approx 0{,}0010$), namun kerugiannya mencapai $-1023$, sehingga $E[M_{10\wedge T}] = 1(1023/1024) - 1023(1/1024) = 0$. Latihan: ulangi pemeriksaan pada $n=5$ (rugi $-31$, peluang $1/32$, $E=0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup kritis teori OST.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis lengkap strategi taruhan pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Meyakini $P(M_T = 1)=1$ membuktikan keuntungan pasti dalam permainan adil.</p>

  <p><strong>Catatan:</strong> Satu-satunya alasan strategi penggandaan tampak berhasil adalah pengabaian risiko kebangkrutan besar yang jarang.</p>
  </details>

<p><strong>Catatan:</strong> OST adalah alat paling ampuh dalam buku ini, tetapi menggunakannya tanpa memeriksa syarat kecukupan adalah kesalahan paling berbahaya.</p>
</details>

<details>
<summary><h2>Bab 11: Tabel pemeriksaan sifat</h2></summary>

<p><em>Konteks bab:</em> Bab ini merangkum seluruh proses utama beserta status adaptasi, integrabilitas, jenis martingale, dan kompensatornya ke dalam tabel referensi siap pakai.</p>

  <details>
  <summary><h3>A. Kolom identitas proses dan filtrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kolom dasar untuk mengidentifikasi setiap proses stokastik dan informasi yang mendasarinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nama dan rumus proses.</li>
    <li>Filtrasi acuan $\mathcal{F}_n$.</li>
    <li>Syarat parameter atau distribusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kejelasan identitas proses dan filtrasi mencegah penerapan sifat martingale pada ruang informasi yang salah (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom: Proses | Rumus | Filtrasi | Syarat Parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris jalan acak simetris memuat rumus $S_n = \sum \xi_k$, filtrasi alami $\sigma(\xi_1,\dots,\xi_n)$, syarat $p=1/2$. Latihan: tulis kolom identitas untuk martingale De Moivre.</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur kepala tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan tabel referensi pada Buku 14 dan Buku 22.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan rumus proses tanpa menuliskan syarat nilai parameter.</p>

  <p><strong>Catatan:</strong> Perubahan kecil parameter seperti $p=0{,}5$ ke $p=0{,}4$ langsung mengubah jenis martingale.</p>
  </details>

  <details>
  <summary><h3>B. Kolom status tiga syarat dan klasifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kolom penilaian teradaptasi, terintegral, arah ketaksamaan, dan label akhir proses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Label biner Ya/Tidak untuk adaptasi dan integrabilitas.</li>
    <li>Arah tanda $E[X_{n+1}\mid\mathcal{F}_n] - X_n$.</li>
    <li>Klasifikasi akhir: Martingale / Sub / Super / Bukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memisahkan ketiga syarat dalam kolom tersendiri memastikan tidak ada satu pun syarat yang terlewat saat mengaudit proses baru (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom: Adaptasi | Integrabel | Selisih Bersyarat | Klasifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S_n^2$ diberi label Ya | Ya | $+1$ | Submartingale. Proses $S_n^2 - n$ diberi label Ya | Ya | $0$ | Martingale. Latihan: tentukan isi keempat kolom untuk $X_n = S_n + 2n$.</p>

  <h4>Batas Cakupan</h4>
  <p>Format klasifikasi standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar checklist evaluasi Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi kolom klasifikasi langsung tanpa menghitung selisih bersyarat.</p>

  <p><strong>Catatan:</strong> Tanda selisih bersyarat selalu menjadi bukti penentu klasifikasi.</p>
  </details>

  <details>
  <summary><h3>C. Pengisian penuh tabel sepuluh proses acuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi secara lengkap tabel referensi untuk sepuluh proses diskret klasik beserta nilai harapan $E[M_n]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakup jalan acak, kuadrat, bias, De Moivre, perkalian, Polya, Doob, dan transformasi.</li>
    <li>Pencatatan kompensator untuk proses yang bukan martingale.</li>
    <li>Verifikasi setiap baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel referensi sepuluh proses menyatukan seluruh materi Bab 1–10 ke dalam satu lembar panduan (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan: $S_n$, $S_n^2$, $S_n^2-n$, $S_n-n\mu$, $(q/p)^{S_n}$, $\prod X_k$, guci Polya $R_n/T_n$, $E[Y\mid\mathcal{F}_n]$, $|S_n|$, dan $M_{n\wedge T}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pengecekan: $\prod X_k$ ($X_k\ge 0, E[X_k]=1$) bertipe Martingale dengan $E=1$; $|S_n|$ bertipe Submartingale dengan $E[|S_n|]$ naik; $(q/p)^{S_n}$ bertipe Martingale dengan $E=(q/p)^{S_0}$. Latihan: tambahkan baris rasio kemungkinan $L_n$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman analitik sepuluh proses baku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat saat mengerjakan Bab 13–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan $S_n^2$ (submartingale) dengan $S_n^2-n$ (martingale).</p>

  <p><strong>Catatan:</strong> Simpan pasangan proses dan kompensatornya berdekatan agar mudah dibandingkan.</p>
  </details>

  <details>
  <summary><h3>D. Uji konsistensi antar baris tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa keterkaitan logis antar baris yang saling berhubungan seperti $S_n$, $-S_n$, dan $S_n^2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membalik tanda submartingale selalu menghasilkan supermartingale.</li>
    <li>Penjumlahan dua martingale selalu menghasilkan martingale.</li>
    <li>Konsistensi nilai $E[M_n]=E[M_0]$ pada seluruh baris martingale.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat ruang vektor martingale menjamin bahwa setiap kombinasi linear $aM_n + bN_n$ dari dua martingale juga merupakan martingale (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit: cek setiap pasangan $(X, -X)$ dan cek apakah kompensator $A_n$ selalu tak turun untuk submartingale.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $S_n$ dan $S_n^2-n$ keduanya martingale, maka $3S_n + 2(S_n^2-n)$ juga wajib martingale. Latihan: periksa apakah $S_n^2 - S_n$ merupakan submartingale (ya, selisih bersyarat $+1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji silang aljabar antar baris.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman struktur aljabar proses.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil kali dua martingale bebas ($M_n N_n$) selalu gagal (padahal jika bebas, tetap martingale).</p>

  <p><strong>Catatan:</strong> Bila tidak bebas, hasil kali dua martingale belum tentu martingale.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi tabel pada kasus $n=0$ dan $n=1$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji seluruh entri tabel menggunakan substitusi eksplisit di langkah awal $n=0$ dan $n=1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi $E[M_1]$ dibandingkan $E[M_0]$.</li>
    <li>Deteksi cepat kesalahan tanda kompensator.</li>
    <li>Validasi domain parameter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji numerik pada $n=0 \to 1$ adalah saringan termudah untuk memastikan tidak ada salah tanda dalam tabel (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $n=0$ dan $n=1$ ke setiap rumus pada tabel dan cek kesesuaiannya dengan label klasifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $S_n^2 - n$ dengan $S_0=0$, saat $n=0$ nilainya $0$; saat $n=1$, $S_1^2 - 1 = 1 - 1 = 0$, sehingga $E[M_1]=0=M_0$. Latihan: lakukan uji serupa pada $M_n = S_n - n\mu$ untuk $p=0{,}4$ ($M_0=0, E[M_1]=-0{,}2 - (-0{,}2) = 0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan aritmetika langkah awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 sebelum masuk ke daftar kesalahan umum Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti mengecek hanya di $n=0$ tanpa menghitung $E[M_1]$.</p>

  <p><strong>Catatan:</strong> Kasus $n=0$ selalu cocok secara trivial; uji sesungguhnya selalu dimulai dari $n=1$.</p>
  </details>

<p><strong>Catatan:</strong> Tabel terstruktur memungkinkan pengecekan cepat ketika memilih proses untuk menyelesaikan soal latihan.</p>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum martingale</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengatalogkan lima pola kesalahan tersering dalam penggunaan martingale beserta protokol perbaikan tiga langkah sebelum menetapkan jawaban.</p>

  <details>
  <summary><h3>A. Melupakan syarat integrabilitas $E[|M_n|]\lt\infty$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa kegagalan memeriksa integrabilitas membuat ungkapan harapan bersyarat menjadi tidak bermakna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya peubah acak berekor berat tanpa rata-rata.</li>
    <li>Pengecekan sederhana lewat batas atas mutlak.</li>
    <li>Langkah perbaikan bila integrabilitas gagal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi harapan bersyarat $E[M_{n+1}\mid\mathcal{F}_n]$ tidak berlaku tanpa syarat $E[|M_{n+1}|]\lt\infty$ (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung harapan bersyarat, selalu sertakan satu kalimat bukti $E[|M_n|] \lt \infty$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk langkah berdistribusi Cauchy atau Pareto dengan $\alpha \le 1$, rata-rata tidak ada sehingga tidak mungkin membentuk martingale penjumlahan. Latihan: berikan bukti cepat integrabilitas untuk $M_n = S_n^2 - n$ dengan langkah $\pm 1$ ($|M_n| \le n^2 + n$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada syarat teknis kedua definisi martingale.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan checklist Bab 4 dan audit Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat kelinearan pada peubah acak yang rata-ratanya tidak terdefinisi.</p>

  <p><strong>Catatan:</strong> Untuk langkah terbatas $|X_k| \le C$, syarat integrabilitas selalu otomatis terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Menggunakan OST tanpa memeriksa syarat berhenti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedah jebakan klasik menyimpulkan $E[M_T] = E[M_0]$ pada waktu berhenti tak terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan berhenti hampir pasti vs berhenti dengan $E[T]\lt\infty$.</li>
    <li>Contoh klasik $T_1 = \inf\{n : S_n = 1\}$ pada jalan acak simetris.</li>
    <li>Cara memilih kondisi (a), (b), atau (c) OST.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan Teorema Pemberhentian Opsional tanpa memverifikasi kondisi keterbatasan menghasilkan kontradiksi seperti $1 = 0$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan tegas: jangan pernah menulis $E[M_T]=E[M_0]$ sebelum menunjuk secara eksplisit kondisi (a), (b), atau (c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T_1 = \inf\{n: S_n=1\}$, menulis $E[S_{T_1}] = 1$ dan $E[S_0]=0$ melanggar OST karena $T_1$ tak terbatas, $S_{n\wedge T_1}$ tak terbatas di bawah, dan $E[T_1]=\infty$. Latihan: perbaiki dengan menambahkan batas bawah $-10$ ($P(T_1\lt T_{-10})=10/11$, $E[S_T]=0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan kekeliruan paling populer dalam martingale diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan ulang pelajaran Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena simulasi selalu berakhir dalam waktu singkat, maka $E[T]$ pasti kecil dan berhingga.</p>

  <p><strong>Catatan:</strong> Satu jalur ekstrem yang sangat panjang cukup untuk membuat nilai harapan $E[T]$ meledak ke tak hingga.</p>
  </details>

  <details>
  <summary><h3>C. Menganggap martingale wajib memiliki kenaikan bebas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meluruskan salah tafsir bahwa ketergantungan antar putaran otomatis menggugurkan sifat martingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara syarat bebas dan syarat harapan bersyarat nol.</li>
    <li>Contoh guci Polya dan strategi taruhan adaptif.</li>
    <li>Implikasi terhadap perhitungan varian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketergantungan besaran langkah tidak merusak sifat martingale selama rata-rata bersyarat langkah berikutnya tetap nol (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menguji proses bergantung riwayat, fokuslah pada evaluasi $E[\Delta M_{n+1}\mid\mathcal{F}_n]$, bukan uji independensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada guci Polya, warna tarikan ke-2 sangat bergantung pada tarikan ke-1, namun $R_n/T_n$ tetap martingale. Pada taruhan adaptif $H_k$ bergantung saldo, $E[\Delta Y_k\mid\mathcal{F}_{k-1}]=0$ tetap berlaku. Latihan: berikan satu contoh martingale perkalian yang langkahnya bebas dan satu martingale non-bebas.</p>

  <h4>Batas Cakupan</h4>
  <p>Klarifikasi konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1, Bab 6, dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak sebuah proses sebagai martingale semata-mata karena langkahnya saling berkorelasi dalam besaran (seperti volatilitas).</p>

  <p><strong>Catatan:</strong> Kenaikan martingale tak berkorelasi secara linear, tetapi boleh saling bergantung dalam variannya.</p>
  </details>

  <details>
  <summary><h3>D. Protokol perbaikan tiga langkah sebelum menetapkan jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan alur verifikasi tiga langkah agar jawaban soal martingale selalu sah dan terbebas dari bias.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: cek adaptasi dan integrabilitas.</li>
    <li>Tahap 2: cek tanda selisih bersyarat.</li>
    <li>Tahap 3: cek syarat OST bila memakai waktu berhenti acak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol pemeriksaan tiga langkah membantu menyaring kekeliruan pemodelan dan penggunaan teorema pada soal martingale diskret sebelum kesimpulan akhir diambil (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan berurutan: (1) indeks waktu $\le n$ dan $E[|M_n|]\lt\infty$; (2) tanda $E[\Delta M_{n+1}\mid\mathcal{F}_n]$; (3) syarat (a)/(b)/(c) OST.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika muncul hasil aneh $P(\text{menang})=1$ pada koin adil, tahap (3) langsung mendeteksi bahwa $E[T]=\infty$ atau tidak ada batas bawah modal. Latihan: jalankan tiga langkah pada perhitungan $E[T]$ rolet Eropa Bab 15.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur verifikasi praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori sebelum masuk ke latihan Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menuliskan rumus akhir kebangkrutan tanpa memastikan apakah $p=1/2$ atau $p \ne 1/2$.</p>

  <p><strong>Catatan:</strong> Tiga langkah ini mencegah hampir seluruh kesalahan konseptual yang lazim muncul.</p>
  </details>

  <details>
  <summary><h3>E. Katalog kesalahan pribadi dan aturan koreksinya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun catatan singkat pribadi untuk melacak pola salah dan aturan perbaikan cepat saat mengerjakan latihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan salah syarat, salah OST, dan salah tanda drift.</li>
    <li>Pencatatan pemicu kalimat soal.</li>
    <li>Pemanfaatan ulang saat tinjauan akhir.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendokumentasian pola kekeliruan membantu mempercepat ketepatan pemilihan martingale pada masalah baru (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 4 kolom: Pola Salah | Pemicu | Dampak | Koreksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemicu 'berhenti kapan pun untung' memicu pelanggaran OST; koreksinya wajib tetapkan batas rugi $-b$ dan batas waktu $K$. Latihan: tambahkan dua baris baru berdasarkan kesalahan tanda drift $S_n - n\mu$.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan belajar mandiri.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan menghadapi latihan Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus tanpa menulis kapan rumus tersebut dilarang dipakai.</p>

  <p><strong>Catatan:</strong> Mengetahui syarat larangan sama pentingnya dengan menghafal rumus itu sendiri.</p>
  </details>

<p><strong>Catatan:</strong> Sebagian besar kesalahan martingale terjadi bukan pada aljabar, melainkan pada pelanggaran syarat tersembunyi.</p>
</details>

<details>
<summary><h2>Bab 13: Latihan jalan acak</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyajikan kumpulan latihan terapan mengenai peluang menang, peluang bangkrut, dan waktu bermain rata-rata pada jalan acak simetris maupun bias.</p>

  <details>
  <summary><h3>A. Latihan kebangkrutan penjudi adil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang mencapai target dan waktu berhenti rata-rata pada jalan acak simetris dengan batas berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi modal awal $a$ dan target total $N$.</li>
    <li>Evaluasi $P(\text{menang})=a/N$.</li>
    <li>Evaluasi $E[T]=a(N-a)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jalan acak simetris pada $[0,N]$ mulai di $a$, berlaku $p_w=a/N$ dan $E[T]=a(N-a)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran: pastikan $p_w + p_l = 1$ dan cek bahwa saat $a=N/2$, $p_w=0{,}5$ dan $E[T]=N^2/4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: pemain bermodal $a=20$ bermain koin adil hingga bangkrut ($0$) atau mencapai target $N=50$. Peluang menangnya $20/50=0{,}4000$, peluang bangkrut $0{,}6000$, dan waktu rata-rata $20\times 30 = 600$ putaran. Latihan: hitung untuk $a=40$ dan $N=100$ ($0{,}4000$ dan $2400$ putaran).</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah $\pm 1$ adil.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 10.B–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan target keuntungan bersih $N-a=30$ sebagai penyebut $20/30$ alih-alih target total $50$.</p>

  <p><strong>Catatan:</strong> Penyebut peluang menang selalu modal total target $N$, bukan besarnya tambahan keuntungan.</p>
  </details>

  <details>
  <summary><h3>B. Latihan jalan acak simetris langkah lebih besar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan rumus waktu rata-rata saat tiap putaran bernilai taruhan $\pm c$ dengan $c \gt 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penskalaan ulang modal awal dan target dalam satuan taruhan $c$.</li>
    <li>Dampak penggandaan taruhan terhadap pemendekan $E[T]$ sebanyak $c^2$ kali.</li>
    <li>Cek silang dengan kompensator $S_n^2 - c^2 n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika langkah bernilai $\pm c$ dan $a,N$ merupakan kelipatan $c$, peluang menang tetap $a/N$ sedangkan waktu rata-rata turun menjadi $E[T] = \frac{a(N-a)}{c^2}$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah soal ke satuan unit $a' = a/c$ dan $N' = N/c$, lalu hitung $E[T] = a'(N'-a')$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: modal $a=20$, target $N=50$, tetapi bertaruh $c=5$ per putaran ($a'=4, N'=10$). Peluang menang tetap $4/10=0{,}4000$, namun waktu rata-rata jatuh drastis menjadi $4\times 6 = 24$ putaran (seperdua puluh lima dari $600$). Latihan: hitung untuk $c=10$ ($6$ putaran).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku tepat bila $a$ dan $N$ habis dibagi $c$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan dampak ukuran taruhan terhadap kecepatan permainan.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi $E[T]$ hanya dengan $c$ alih-alih $c^2$.</p>

  <p><strong>Catatan:</strong> Bertaruh dua kali lebih besar mempercepat akhir permainan hingga empat kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Latihan jalan acak bias menggunakan De Moivre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang menang dan durasi bermain rata-rata untuk permainan dengan peluang menang $p \ne 1/2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung rasio $r = q/p$.</li>
    <li>Evaluasi $(1-r^a)/(1-r^N)$ secara teliti.</li>
    <li>Substitusi ke rumus waktu rata-rata Wald.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jalan acak bias ($r=q/p\ne 1$), berlaku $p_w = \frac{1-r^a}{1-r^N}$ dan $E[T] = \frac{a - Np_w}{q-p}$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan minimal 6 desimal untuk $r^a$ dan $r^N$ selama perhitungan antara agar hasil akhir akurat 4 desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: $p=0{,}4, q=0{,}6$ ($r=1{,}5$), $a=3, N=10$. Diperoleh $p_w \approx 0{,}0419$ dan $E[T] \approx 12{,}90$ putaran. Bandingkan dengan permainan adil ($p=0{,}5$): $p_w=0{,}3000$ dan $E[T]=21$ putaran. Latihan: hitung untuk $p=0{,}55, a=3, N=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah biner $\pm 1$ dengan $p \in (0,1), p \ne 0{,}5$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan teknis sebelum kajian kasino Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan $r$ terlalu dini menjadi dua desimal sehingga pangkat $r^{10}$ meleset jauh.</p>

  <p><strong>Catatan:</strong> Selalu jaga ketelitian penuh pada perhitungan pangkat eksponensial.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan verifikasi dua jalur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pembahasan terstruktur yang memverifikasi hasil martingale dengan pendekatan rekursi beda hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan identifikasi martingale, syarat OST, dan evaluasi angka.</li>
    <li>Cek persamaan beda $p_a = p\cdot p_{a+1} + q\cdot p_{a-1}$.</li>
    <li>Pemeriksaan batas ujung $p_0=0$ dan $p_N=1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap solusi martingale untuk kebangkrutan penjudi wajib memenuhi persamaan rekursi satu langkah di seluruh titik interior $1 \le a \le N-1$ (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $p_{a-1}, p_a, p_{a+1}$ dari rumus tertutup ke $p\cdot p_{a+1} + q\cdot p_{a-1}$ dan pastikan sama dengan $p_a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $a=2, N=5$ adil, $p_2=0{,}4, p_1=0{,}2, p_3=0{,}6$; cek memberi $0{,}5(0{,}6)+0{,}5(0{,}2)=0{,}4$ (tepat). Latihan: lakukan cek serupa untuk $E[T_a] = 1 + 0{,}5 E[T_{a+1}] + 0{,}5 E[T_{a-1}]$ pada $a=2, N=5$ ($6 = 1 + 0{,}5(6)+0{,}5(4)$).</p>

  <h4>Batas Cakupan</h4>
  <p>Validasi analitik silang antara metode martingale dan rantai Markov.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rumpun 06 dengan rumpun 05 (Proses Stokastik Diskret).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan kasus batas $a=0$ dan $a=N$.</p>

  <p><strong>Catatan:</strong> Uji satu langkah pada satu titik interior hampir selalu cukup membongkar kesalahan rumus.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari batas modal awal untuk target peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik rumus kebangkrutan untuk menentukan modal awal $a$ minimum agar peluang menang mencapai target tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian $a = \lceil p \cdot N \rceil$ pada permainan adil.</li>
    <li>Penyelesaian logaritmik pada permainan bias.</li>
    <li>Perbandingan efisiensi modal pada dua tingkat bias.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada permainan adil, untuk mencapai $p_w \ge \alpha$ sebelum target $N$, modal awal wajib memenuhi $a \ge \alpha N$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan pertidaksamaan $p_w(a) \ge \alpha$ untuk bilangan bulat $a$ terkecil yang memenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada permainan adil dengan target $N=100$, agar peluang menang minimal $0{,}75$, modal awal minimal $a=75$. Pada permainan bias $p=18/37$ dengan target $N=60$, modal $a=50$ hanya memberi peluang menang $0{,}5654$! Latihan: berapa modal awal minimal agar $p_w \ge 0{,}80$ pada permainan adil $N=50$ ($a=40$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Inversi aljabar untuk $a \in \{1,\dots,N-1\}$.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan perancangan skenario realistis pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira modal $50$ dari target $60$ pada rolet Eropa memberi peluang menang $50/60 = 0{,}8333$.</p>

  <p><strong>Catatan:</strong> Keunggulan kecil kasino ($2{,}7\%$) mengikis peluang menang pemain secara drastis pada sesi panjang.</p>
  </details>

  <details>
  <summary><h3>F. Audit kumulatif seluruh hasil latihan jalan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meninjau ulang konsistensi seluruh angka pada latihan Bab 13 dari sifat monotonik dan batas durasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan $p_w(a)$ naik terhadap $a$.</li>
    <li>Pengecekan $p_w(a, p)$ selalu turun saat $p$ mengecil.</li>
    <li>Konfirmasi $E[T] \ge \min(a, N-a)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena tiap langkah hanya bergerak $\pm 1$, pemain tidak mungkin keluar dari $[0,N]$ lebih cepat daripada jarak terdekat ke tepi (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas bawah fisik: pastikan setiap $E[T] \ge \min(a, N-a)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $a=3, N=10$, jarak terdekat adalah $3$; hasil $E[T]=12{,}90 \ge 3$ (sah). Latihan: uji batas bawah fisik untuk $a=50, N=60$ ($E[T]=594{,}80 \ge 10$, sah).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit sanity check penutup Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan jalan acak sebelum beralih ke latihan uji sifat Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil $E[T]=4$ untuk $a=10, N=30$ tanpa memeriksa batas bawah fisik $10$.</p>

  <p><strong>Catatan:</strong> Batas bawah $\min(a, N-a)$ langsung menangkap salah faktor pembagi.</p>
  </details>

<p><strong>Catatan:</strong> Selalu tentukan apakah $p=1/2$ atau $p \ne 1/2$ di baris pertama sebelum memilih martingale.</p>
</details>

<details>
<summary><h2>Bab 14: Latihan uji sifat</h2></summary>

<p><em>Konteks bab:</em> Bab ini melatih keterampilan menguji, mengklasifikasi, dan mengkompensasi berbagai proses diskret menjadi martingale, submartingale, atau supermartingale.</p>

  <details>
  <summary><h3>A. Latihan klasifikasi proses penjumlahan dan polinomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji lima variasi proses penjumlahan dan kuadrat untuk menentukan status martingale, sub, atau super.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji proses $S_n - c n$ untuk beberapa nilai $c$.</li>
    <li>Uji $S_n^2 - c n$ dengan variasi $\sigma^2$.</li>
    <li>Identifikasi kompensator tepat bila bukan martingale.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jalan acak i.i.d. dengan $E[\xi]=0$ dan $E[\xi^2]=\sigma^2$, $S_n - cn$ martingale bila $c=0$, sub bila $c\lt 0$, super bila $c\gt 0$; sedangkan $S_n^2 - cn$ martingale bila $c=\sigma^2$ (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta = E[X_{n+1}-X_n\mid\mathcal{F}_n]$ dan lihat tandanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: untuk langkah $\xi_k \in \{-1, 0, +1\}$ sama rata ($\sigma^2=2/3$), tentukan sifat $X_n = S_n^2 - n$. Diperoleh $\Delta = 2/3 - 1 = -1/3 \lt 0$, sehingga merupakan **supermartingale**. Kompensator tepat adalah $S_n^2 - \frac{2}{3}n$. Latihan: klasifikasikan $S_n^2 - 0{,}5n$ pada langkah yang sama (submartingale).</p>

  <h4>Batas Cakupan</h4>
  <p>Peubah acak i.i.d. bermomen kedua berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung materi Bab 4, Bab 5, dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap langkah $\pm 1$ dan $0$ tetap memiliki varian $\sigma^2=1$.</p>

  <p><strong>Catatan:</strong> Kehadiran nilai $0$ menurunkan varian menjadi $2/3$, sehingga mengurangi $n$ menjadi berlebih.</p>
  </details>

  <details>
  <summary><h3>B. Latihan uji martingale kubik jalan acak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah $M_n = S_n^3 - 3nS_n$ merupakan martingale pada jalan acak simetris $\pm 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi binomial $(S_n + \xi_{n+1})^3$.</li>
    <li>Pemanfaatan $E[\xi]=0$, $\xi^2=1$, dan $E[\xi^3]=0$.</li>
    <li>Pencocokan suku silang terhadap kompensator $-3(n+1)S_{n+1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jalan acak simetris $\pm 1$, proses kubik terkompensasi $M_n = S_n^3 - 3nS_n$ memenuhi ketiga syarat martingale (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E[(S_n+\xi)^3 - 3(n+1)(S_n+\xi)\mid\mathcal{F}_n] = S_n^3 + 3S_n - 3nS_n - 3S_n = S_n^3 - 3nS_n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: cek di $n=1$ ($S_0=0$): $M_1 = S_1^3 - 3S_1 = \pm(1-3) = \mp 2$, sehingga $E[M_1] = 0 = M_0$. Cek di $n=2$: nilai $S_2 \in \{-2,0,2\}$ memberi $M_2 \in \{4, 0, -4\}$ dengan peluang $\{1/4, 1/2, 1/4\}$, sehingga $E[M_2] = 0$. Latihan: cek apakah $S_n^3$ sendiri martingale (bukan, ada suku $+3S_n$).</p>

  <h4>Batas Cakupan</h4>
  <p>Jalan acak simetris murni $\pm 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan pola martingale polinomial berderajat lebih tinggi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa suku $3n\xi_{n+1}$ memiliki harapan nol tetapi suku $3S_n\xi_{n+1}^2 = 3S_n$ tidak nol.</p>

  <p><strong>Catatan:</strong> Kompensator $-3nS_n$ sangat penting untuk membatalkan suku $3S_n$ tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Latihan uji proses perkalian dan fungsi eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan proses berbentuk $c^n \prod X_k$ dan menentukan nilai konstanta $c$ agar menjadi martingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemfaktoran $M_{n+1}/M_n = c X_{n+1}$.</li>
    <li>Pemilihan $c = 1/E[X_1]$ sebagai penormalisasi.</li>
    <li>Uji syarat tak negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $X_k \ge 0$ i.i.d. dengan $0 \lt E[X_1] \lt \infty$, proses $M_n = c^n \prod_{k=1}^n X_k$ adalah martingale jika dan hanya jika $c = 1/E[X_1]$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\mu = E[X_1]$, lalu tetapkan $c = 1/\mu$; jika $c \lt 1/\mu$ maka super, jika $c \gt 1/\mu$ maka sub.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh soal: $X_k$ bernilai $1$ atau $3$ sama rata ($E[X_1]=2$). Proses $M_n = (0{,}5)^n \prod X_k$ adalah martingale; $0{,}4^n \prod X_k$ adalah supermartingale; $0{,}6^n \prod X_k$ adalah submartingale. Latihan: tentukan $c$ agar $c^n \prod X_k$ martingale bila $X_k \sim \mathrm{Uniform}(0,4)$ ($c=0{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Peubah acak tak negatif saling bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas martingale perkalian Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $c = E[X_1]$ alih-alih kebalikannya $1/E[X_1]$.</p>

  <p><strong>Catatan:</strong> Selalu uji $n=1$: $E[c X_1]$ harus sama dengan $1$.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan koreksi bukti salah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi letak kecacatan logika pada bukti martingale buatan yang sengaja disisipkan kesalahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari baris yang melanggar keterukuran, integrabilitas, atau tanda.</li>
    <li>Menulis ulang langkah perbaikan yang benar.</li>
    <li>Menyertakan uji numerik kecil $n=1,2$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latihan mengaudit bukti orang lain mempertajam kepekaan terhadap syarat tersembunyi teori martingale (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa baris demi baris: (1) definisi $\mathcal{F}_n$; (2) alasan mengeluarkan faktor; (3) arah ketaksamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cacat: seorang mahasiswa menulis $E[S_n \xi_{n+1}\mid\mathcal{F}_n] = E[S_n]E[\xi_{n+1}]$. Ini salah karena $S_n$ bukan bebas dari $\mathcal{F}_n$ melainkan *terukur* terhadap $\mathcal{F}_n$; bentuk benarnya adalah $S_n E[\xi_{n+1}] = 0$. Latihan: audit kesalahan pada klaim 'karena $E[M_n]=0$ maka $M_n$ martingale'.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan literasi pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok latihan klasifikasi sebelum masuk ke soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui jawaban akhir yang kebetulan bernilai $0$ meski alasan aljabar di tengahnya keliru.</p>

  <p><strong>Catatan:</strong> Dalam pembuktian formal, keabsahan setiap transisi sama pentingnya dengan kebenaran angka akhir.</p>
  </details>

  <details>
  <summary><h3>E. Audit kumulatif terhadap tabel klasifikasi Bab 11</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan seluruh hasil latihan Bab 14 dengan pola tabel Bab 11 untuk memastikan konsistensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kembali setiap pasangan proses dan kompensator.</li>
    <li>Konfirmasi syarat parameter dan Domain.</li>
    <li>Ringkasan tiga pelajaran utama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyelarasan hasil latihan terhadap tabel referensi memperkuat penguasaan konseptual secara utuh (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai proses mana yang sudah dikuasai dan ulangi satu perhitungan pada proses yang sempat keliru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabel membedakan dengan tegas $S_n^2 - n$ (langkah $\pm 1$) terhadap $S_n^2 - \frac{2}{3}n$ (langkah $\{-1,0,1\}$). Latihan: rangkum perbedaan syarat $S_n - n\mu$ dan $(q/p)^{S_n}$ dalam satu kalimat.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi mandiri penutup Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani latihan murni menuju aplikasi soal cerita Bab 15–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan syarat varian $\sigma^2$ saat meminjam rumus jalan acak.</p>

  <p><strong>Catatan:</strong> Selalu sesuaikan kompensator dengan distribusi langkah spesifik yang sedang diuji.</p>
  </details>

<p><strong>Catatan:</strong> Uji sifat dilakukan secara tertib: adaptasi, integrabilitas, lalu tanda harapan bersyarat selisih.</p>
</details>

<details>
<summary><h2>Bab 15: Soal cerita permainan kasino</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerapkan teori martingale dan OST secara langsung pada studi soal cerita permainan kasino nyata, khususnya rolet Eropa ($p=18/37$).</p>

  <details>
  <summary><h3>A. Membaca aturan rolet Eropa dan peluang dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak parameter peluang menang, kalah, dan nilai harapan per putaran dari aturan meja rolet Eropa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah total slot $37$ (18 merah, 18 hitam, 1 hijau/nol).</li>
    <li>Peluang menang taruhan warna $p=18/37 \approx 0{,}4865$.</li>
    <li>Drift negatif per unit taruhan $\mu = -1/37 \approx -0{,}0270$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada taruhan warna di rolet Eropa, pemain menang $+1$ dengan peluang $p=18/37$ dan kalah $-1$ dengan peluang $q=19/37$, sehingga $E[\xi_1] = -1/37 \approx -0{,}0270$ (keunggulan kasino $2{,}70\%$) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat: $r = q/p = 19/18 \approx 1{,}0556$ sebagai basis martingale De Moivre.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang pemain masuk membawa modal $a=10$ chip, bertaruh $1$ chip per putaran pada warna merah, dan akan berhenti bila bangkrut ($0$) atau mencapai target $N=20$ chip. Latihan: hitung keunggulan kasino pada rolet Amerika yang memiliki 2 slot hijau ($p=18/38$, drift $-2/38 \approx -5{,}26\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Taruhan genap (even-money) tanpa aturan *la partage*.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 5.C–D dan Bab 10.D ke konteks nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap taruhan warna merah/hitam memiliki peluang tepat $50\%$ karena melupakan slot nol berwarna hijau.</p>

  <p><strong>Catatan:</strong> Satu slot hijau saja sudah cukup mengubah martingale adil menjadi supermartingale yang terus menggerus modal.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun model supermartingale dan De Moivre</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan dua martingale pendamping untuk menganalisis peluang menang dan lama bermain pada rolet Eropa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Martingale De Moivre $M_n = (19/18)^{S_n}$.</li>
    <li>Martingale kompensasi drift $K_n = S_n + n/37$.</li>
    <li>Verifikasi syarat (b) OST pada batas $[0,N]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah batas serap $0$ dan $N$, proses berhenti $M_{n\wedge T} = (19/18)^{S_{n\wedge T}}$ terbatas di dalam $[1, (19/18)^N]$ sehingga memenuhi syarat (b) OST (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun: $E[M_T] = M_0 \Rightarrow p_w (19/18)^N + (1-p_w)(1) = (19/18)^a$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $a=10, N=20$, batas atas proses adalah $(19/18)^{20} \approx 2{,}9463 \lt \infty$. Setelah $p_w$ diperoleh, pakai $E[S_T + T/37] = a$ untuk mencari $E[T]$. Latihan: cek batas atas proses untuk $a=50, N=60$ ($(19/18)^{60} \approx 25{,}63$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada taruhan tetap $1$ chip per putaran.</p>

  <h4>Keterkaitan</h4>
  <p>Contoh pemakaian sekaligus dua martingale berbeda pada satu masalah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan nilai $p=18/37$ dengan pembulatan $0{,}49$ di awal perhitungan pangkat besar.</p>

  <p><strong>Catatan:</strong> Gunakan pecahan eksak $19/18$ saat memangkatkan hingga $N=20$ atau $N=60$.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung peluang menang dan waktu bermain rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi angka eksak peluang menggandakan modal dan target kecil di meja rolet Eropa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario ganda: $a=10, N=20$.</li>
    <li>Skenario target kecil: $a=50, N=60$.</li>
    <li>Perbandingan langsung terhadap permainan adil ($p=0{,}5$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rolet Eropa, $p_w = \frac{1-(19/18)^a}{1-(19/18)^N}$ dan $E[T] = 37(a - Np_w)$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua skenario lalu bandingkan terhadap $a/N$ dan $a(N-a)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh hasil eksak: pada skenario $a=10, N=20$, $p_w \approx 0{,}3680$ (turun jauh dari $0{,}5000$!) dan $E[T] \approx 97{,}66$ putaran. Pada skenario $a=50, N=60$, $p_w \approx 0{,}5654$ (turun drastis dari $0{,}8333$!) dan $E[T] \approx 594{,}80$ putaran. Latihan: cek jumlah chip rata-rata yang hilang pada skenario $a=10, N=20$: $E[T]/37 \approx 2{,}64$ chip.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi numerik presisi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan secara telak mengapa target kecil ($+10$ dengan modal $50$) tetap dirugikan di sesi panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena target $+10$ tampak kecil dibanding modal $50$, maka peluang menangnya pasti di atas $80\%$.</p>

  <p><strong>Catatan:</strong> Pada sesi panjang ($595$ putaran), keunggulan rumah $2{,}70\%$ berakumulasi menjadi kerugian rata-rata sekitar $16{,}08$ chip!</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan rekomendasi dari sudut pandang risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan hasil perhitungan rolet ke dalam simpulan matematis tentang strategi sesi pendek vs sesi panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin panjang sesi bermain, semakin besar akumulasi drift negatif.</li>
    <li>Peran ukuran taruhan besar (bold play) dalam meminimalkan waktu eksposur.</li>
    <li>Kesimpulan objektif tentang ketidakmungkinan keuntungan positif jangka panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $E[\text{rugi}] = \frac{1}{37} E[T]$, memperpanjang waktu bermain di meja merugikan selalu meningkatkan kerugian yang diharapkan secara linear (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan skenario taruhan $1$ chip ($E[T]=97{,}66$) dengan taruhan sekaligus $10$ chip ($E[T]=1, p_w=18/37\approx 0{,}4865$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tujuan satu-satunya adalah menggandakan $10$ menjadi $20$ chip, bertaruh $10$ chip sekaligus dalam satu putaran memberi peluang $0{,}4865$, jauh lebih baik daripada bertaruh $1$ chip per putaran ($0{,}3680$) karena memangkas waktu eksposur dari $97{,}66$ menjadi $1$ putaran! Latihan: hitung kerugian rata-rata satu putaran $10$ chip ($10/37 \approx 0{,}27$ chip).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis teoritis peluang tanpa menganjurkan perjudian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan konsep klasik *bold play* (Dubins-Savage) dalam satu contoh sederhana.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memecah modal menjadi taruhan kecil-kecil memperbaiki peluang menggandakan modal di kasino.</p>

  <p><strong>Catatan:</strong> Taruhan kecil justru memberi keuntungan rumah waktu lebih lama untuk bekerja.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat ringkasan angka dan asumsi model kasino</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh metrik hasil analisis rolet dalam satu tabel ringkasan yang dapat diaudit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabulasi skenario, $p_w$, $p_w$ adil, $E[T]$, dan kerugian rata-rata.</li>
    <li>Pencatatan asumsi independensi antar putaran.</li>
    <li>Penegasan batas model tanpa bonus atau komisi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi lengkap menjaga akurasi perbandingan antara hasil teoretis adil dan hasil bias (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek identitas di tiap baris: $E[\text{rugi}] = a - Np_w = E[T]/37$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $a=10, N=20$, $10 - 20(0{,}3680) = 2{,}6400$ cocok dengan $97{,}66/37 = 2{,}6395$. Untuk $a=50, N=60$, $50 - 60(0{,}5654) = 16{,}076$ cocok dengan $594{,}80/37 = 16{,}0757$. Latihan: tambahkan baris perbandingan untuk satu taruhan sekaligus $10$ chip.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekapitulasi akhir studi kasus Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi dasar estimasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan kesamaan $a - Np_w$ terhadap $E[T]/37$.</p>

  <p><strong>Catatan:</strong> Identitas ganda ini memastikan kedua angka $p_w$ dan $E[T]$ bebas dari kesalahan hitung.</p>
  </details>

<p><strong>Catatan:</strong> Angka $18/37$ cukup dekat dengan $1/2$ sehingga sering mengecoh intuisi, namun cukup jauh untuk memastikan keunggulan kasino.</p>
</details>

<details>
<summary><h2>Bab 16: Menaksir harapan akhir permainan</h2></summary>

<p><em>Konteks bab:</em> Bab ini melatih keterampilan membuat taksiran cepat bagi harapan saldo akhir, durasi permainan, dan batas risiko tanpa menghitung seluruh pangkat eksponensial.</p>

  <details>
  <summary><h3>A. Taksiran cepat berbasis jumlah putaran terencana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir harapan saldo akhir ketika pemain menetapkan batas waktu pasti $K$ putaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan $E[S_K] = S_0 + K\mu$.</li>
    <li>Taksiran simpangan baku $\mathrm{SD}(S_K) = c\sqrt{4pqK}$.</li>
    <li>Rentang fluktuasi normal $\pm 2\,\mathrm{SD}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk permainan berbatas waktu tetap $K$ putaran dengan taruhan $c$, berlaku $E[S_K] = S_0 + K c (p-q)$ dan $\mathrm{SD}(S_K) = 2c\sqrt{pqK}$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pendekatan $2\sqrt{pq} \approx 1$ ketika $p$ dekat $0{,}5$, sehingga $\mathrm{SD}(S_K) \approx c\sqrt{K}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bermain rolet $K=100$ putaran dengan taruhan $c=1$ dan modal awal $100$: harapan kerugian $100/37 \approx 2{,}70$, simpangan baku $\approx 10$, sehingga saldo akhir lazim berada di antara $77$ dan $117$. Latihan: taksir untuk $K=400$ putaran (harapan rugi $10{,}81$, $\mathrm{SD}\approx 20$).</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran cepat dua momen pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan analisis martingale dengan aproksimasi Normal Buku 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap karena kerugian rata-rata hanya $2{,}70$, pemain tidak mungkin turun $20$ chip dalam $100$ putaran.</p>

  <p><strong>Catatan:</strong> Pada sesi pendek, fluktuasi acak ($\mathrm{SD}\propto\sqrt{K}$) mendominasi drift ($\propto K$).</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan waktu saat drift mengalahkan fluktuasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah putaran kritis $K^*$ di mana besarnya drift rata-rata mulai menyamai simpangan baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $K |\mu| = \sqrt{K}\sigma \Rightarrow K^* = (\sigma/\mu)^2$.</li>
    <li>Makna fisik: di bawah $K^*$ keberuntungan dominan; di atas $K^*$ bias dominan.</li>
    <li>Evaluasi untuk rolet Eropa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Drift kumulatif ($K|\mu|$) melampaui satu simpangan baku fluktuasi ($\sigma\sqrt{K}$) ketika jumlah putaran mencapai $K^* = (\sigma/\mu)^2$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\sigma \approx 1$, bagi dengan $|\mu|$, lalu kuadratkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rolet Eropa ($|\mu| = 1/37$), diperoleh $K^* \approx 37^2 = 1369$ putaran. Artinya, baru setelah sekitar $1369$ putaran kerugian rata-rata ($37$ chip) menyamai satu simpangan baku ($\approx 37$ chip). Latihan: hitung $K^*$ untuk rolet Amerika ($|\mu|=2/38 \Rightarrow K^* \approx 361$ putaran).</p>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi orde pertama dengan $\sigma \approx 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa bias kecil tetap sulit dikenali dari satu sesi singkat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $100$ putaran sudah cukup untuk memastikan sebuah permainan adil atau bias.</p>

  <p><strong>Catatan:</strong> Membuktikan keadilan permainan secara empiris membutuhkan sampel jauh lebih besar dari $K^*$.</p>
  </details>

  <details>
  <summary><h3>C. Taksiran batas bawah dan atas dengan OST terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan batas selisih antara permainan adil dan bias sebagai pagar kewajaran untuk taksiran $p_w$ dan $E[T]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk $p \lt 0{,}5$, selalu $p_w \lt a/N$.</li>
    <li>Bandingkan nilai $E[T]$ bias terhadap $a(N-a)$.</li>
    <li>Deteksi kesalahan tanda atau desimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $p \lt 0{,}5$, keunggulan kasino menjamin $p_w(a,N,p) \lt a/N$ untuk setiap $0 \lt a \lt N$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tolok ukur adil $a/N$ terlebih dahulu sebelum menghitung kasus bias.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $a=20, N=50$, tolok ukur adil adalah $0{,}4000$. Jika hitungan untuk $p=0{,}48$ menghasilkan $p_w = 0{,}4500$, pasti ada kesalahan hitung karena melebihi $0{,}4000$. Latihan: tentukan pagar atas untuk $a=30, N=100$ ($0{,}3000$).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kewajaran monotonik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi audit numerik Bab 13 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti mengecek saat hasil tampak masuk akal tanpa membandingkannya dengan kasus adil.</p>

  <p><strong>Catatan:</strong> Kasus adil selalu menjadi jangkar gratis untuk setiap soal bias.</p>
  </details>

  <details>
  <summary><h3>D. Pencatatan panduan cepat dampak ukuran taruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum pengaruh melipatgandakan ukuran taruhan terhadap risiko, durasi, dan nilai harapan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Drift per putaran naik sebanding $c$.</li>
    <li>Durasi permainan turun sebanding $1/c^2$.</li>
    <li>Dampak gabungan terhadap kerugian total.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada permainan merugikan ($p \lt q$), meningkatkan ukuran taruhan $c$ memangkas $E[T]$ sebesar faktor $1/c^2$ dan menurunkan total kerugian diharapkan menuju target tetap (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan untuk $c=1, 2, 5, 10$ pada modal dan target yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $a=10, N=20$ (permainan adil), $E[T]$ berturut-turut $100$ ($c=1$), $25$ ($c=2$), $4$ ($c=5$), dan $1$ ($c=10$), sedangkan $p_w$ tetap $0{,}5000$. Pada rolet Eropa, menaikkan $c$ justru menaikkan $p_w$ dari $0{,}3680$ ($c=1$) ke $0{,}4865$ ($c=10$). Latihan: hitung $E[T]$ adil untuk $a=20, N=40, c=4$ ($25$).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan kuantitatif dengan modal awal dan target tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat temuan Bab 15.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bertaruh lebih besar aman; risiko kehilangan seluruh modal dalam satu putaran jauh lebih cepat.</p>

  <p><strong>Catatan:</strong> Nilai harapan kerugian lebih kecil selalu berpasangan dengan varians dan kecepatan selesai yang tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan taksiran durasi pada dua tingkat bias</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan harapan akhir untuk dua tingkat peluang menang berbeda pada modal awal identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $p=0{,}4865$ vs $p=0{,}4737$ (rolet Eropa vs Amerika).</li>
    <li>Perbedaan akumulasi kerugian pada $K=500$ putaran.</li>
    <li>Interpretasi selisih $2{,}56$ poin persentase.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan kecil peluang menang dari $18/37$ menjadi $18/38$ menggandakan laju kerugian rata-rata per putaran dari $2{,}70\%$ menjadi $5{,}26\%$ (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $K(q_2-p_2) - K(q_1-p_1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $K=500$ putaran taruhan $1$ chip, rolet Eropa memberi rata-rata rugi $500(1/37) \approx 13{,}51$ chip, sedangkan rolet Amerika memberi $500(2/38) \approx 26{,}32$ chip (hampir dua kali lipat). Latihan: hitung selisih kerugian pada $K=200$ putaran ($5{,}12$ chip).</p>

  <h4>Batas Cakupan</h4>
  <p>Aritmetika linear langsung dari drift.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke topik pengujian keadilan undian Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih $1{,}3\%$ pada peluang menang tiap putaran tidak berdampak besar.</p>

  <p><strong>Catatan:</strong> Laju kerugian ditentukan oleh selisih $(q-p)$, bukan oleh nilai $p$ saja.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi kumulatif angka taksiran Bab 16</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kembali seluruh perbandingan dan identitas momen pada taksiran harapan akhir permainan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek bahwa $K^*$ naik kuadratik saat $|\mu|$ turun.</li>
    <li>Cek konsistensi $\mathrm{SD}$ sebanding dengan $\sqrt{K}$.</li>
    <li>Cek kesesuaian semua angka desimal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit akhir memastikan seluruh taksiran orde pertama konsisten dengan hukum penskalaan $\sqrt{K}$ dan $K$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa: bila $K$ dikali $4$, maka harapan kerugian dikali $4$ sedangkan simpangan baku dikali $2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari $K=100$ ke $K=400$ pada rolet Eropa, harapan rugi naik dari $2{,}70$ ke $10{,}81$ ($4\times$), sedangkan simpangan baku naik dari $10$ ke $20$ ($2\times$). Latihan: cek kenaikan dari $K=100$ ke $K=900$ ($9\times$ dan $3\times$).</p>

  <h4>Batas Cakupan</h4>
  <p>Audit skala aritmetika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum membedah strategi taruhan di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan simpangan baku juga ikut naik empat kali lipat saat $K$ naik empat kali lipat.</p>

  <p><strong>Catatan:</strong> Perbedaan laju tumbuh $K$ vs $\sqrt{K}$ adalah prinsip paling fundamental dalam proses acak.</p>
  </details>

<p><strong>Catatan:</strong> Rumus $E[S_T] = E[S_0] + \mu E[T]$ memungkinkan taksiran cepat kerugian hanya dari lama bermain yang direncanakan.</p>
</details>

<details>
<summary><h2>Bab 17: Martingale dan strategi taruhan</h2></summary>

<p><em>Konteks bab:</em> Bab ini mengkaji secara tuntas strategi penggandaan taruhan (*martingale doubling strategy*) pada modal terbatas dan batas meja, serta membandingkannya dengan teori martingale formal.</p>

  <details>
  <summary><h3>A. Mekanisme strategi penggandaan taruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan aturan pemasangan taruhan $1, 2, 4, 8, \dots$ hingga kemenangan pertama serta menghitung modal minimum yang dibutuhkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deret taruhan $2^{k-1}$ pada kekalahan ke-$(k-1)$.</li>
    <li>Total modal terikat setelah $K$ kalah berturut-turut: $2^K - 1$.</li>
    <li>Keuntungan bersih bila menang pada putaran mana pun: tepat $+1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada strategi penggandaan dengan batas maksimum $K$ putaran kalah berturut-turut, modal yang diperlukan adalah $B = \sum_{k=0}^{K-1} 2^k = 2^K - 1$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika menang di putaran $m \le K$, total laba bersih adalah $2^{m-1} - (2^{m-1}-1) = +1$; jika kalah semua $K$ putaran, laba bersih adalah $-(2^K-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bertahan hingga $K=5$ kekalahan butuh modal $31$; untuk $K=7$ butuh $127$; untuk $K=10$ butuh $1023$. Latihan: berapa modal untuk bertahan $K=8$ kekalahan berturut-turut ($255$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi taruhan klasik satu siklus hingga menang atau bangkrut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ilustrasi nyata transformasi martingale Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira untuk bertahan $10$ putaran kalah cukup membawa modal $2^{10}=1024$? (Benar hampir sama, tepatnya $1023$, namun sering salah dikira $10\times 2 = 20$.)</p>

  <p><strong>Catatan:</strong> Pertumbuhan eksponensial $2^K$ membuat modal yang diperlukan meledak dengan sangat cepat.</p>
  </details>

  <details>
  <summary><h3>B. Bukti eksak nilai harapan nol pada koin adil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai harapan satu siklus strategi penggandaan untuk membuktikan bahwa $E[\text{laba}] = 0$ tepat untuk semua $K$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang menang satu siklus $1 - 2^{-K}$.</li>
    <li>Peluang bangkrut satu siklus $2^{-K}$.</li>
    <li>Verifikasi $1(1-2^{-K}) - (2^K-1)2^{-K} = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada permainan adil ($p=1/2$) dengan batas $K$ putaran, strategi penggandaan menghasilkan $E[\text{laba}] = (1 - 2^{-K})(1) - 2^{-K}(2^K - 1) = 0$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung dengan dua angka desimal peluang menang dan rugi pada nilai $K$ tertentu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $K=5$ ($B=31$): $P(\text{menang})=0{,}9688$, $P(\text{bangkrut})=0{,}0312$, $E=0{,}0000$. Untuk $K=7$ ($B=127$): $P(\text{menang})=0{,}9922$, $P(\text{bangkrut})=0{,}0078$, $E=0{,}0000$. Untuk $K=10$ ($B=1023$): $P(\text{menang})=0{,}9990$, $P(\text{bangkrut})=0{,}0010$, $E=0{,}0000$. Latihan: verifikasi untuk $K=4$ ($B=15$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada satu siklus lengkap dengan modal $2^K-1$.</p>

  <h4>Keterkaitan</h4>
  <p>Konfirmasi langsung teorema transformasi martingale Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena peluang bangkrut $0{,}1\%$ pada $K=10$, maka strategi tersebut menghasilkan laba bersih positif.</p>

  <p><strong>Catatan:</strong> Peluang sangat kecil dikalikan kerugian raksasa selalu mengembalikan harapan tepat ke nol.</p>
  </details>

  <details>
  <summary><h3>C. Evaluasi strategi penggandaan pada rolet Eropa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang bangkrut dan nilai harapan negatif strategi penggandaan saat dimainkan di meja rolet Eropa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $q = 19/37 \approx 0{,}5135$.</li>
    <li>Kenaikan peluang bangkrut $q^K$ dibanding $(0{,}5)^K$.</li>
    <li>Perhitungan nilai harapan negatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rolet Eropa dengan batas $K$ putaran, peluang bangkrut adalah $q^K = (19/37)^K$ dan nilai harapan laba adalah $1 - q^K \cdot 2^K = 1 - (38/37)^K \lt 0$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $q^K$ dan $E[\text{laba}] = 1 - (38/37)^K$ terhadap kasus adil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $K=7$ ($B=127$) pada rolet Eropa, peluang bangkrut naik dari $0{,}0078$ menjadi $(19/37)^7 \approx 0{,}0094$, dan harapan laba menjadi $1 - (38/37)^7 \approx -0{,}2052$ chip per siklus! Latihan: hitung harapan laba untuk $K=10$ ($1 - (38/37)^{10} \approx -0{,}3058$ chip).</p>

  <h4>Batas Cakupan</h4>
  <p>Satu siklus penggandaan hingga menang atau bangkrut di putaran ke-$K$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa batas meja kasino bukan satu-satunya penyebab kerugian pemain.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira strategi penggandaan akan bekerja di rolet bila batas meja dihilangkan.</p>

  <p><strong>Catatan:</strong> Bahkan dengan $K$ lebih besar, nilai harapan negatif $1 - (38/37)^K$ justru semakin dalam.</p>
  </details>

  <details>
  <summary><h3>D. Efek psikologis kemenangan kecil berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa strategi penggandaan terasa sangat meyakinkan dalam jangka pendek meski tetap merugikan secara ekspektasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang bertahan $100$ siklus berturut-turut tanpa bangkrut.</li>
    <li>Ilusi keamanan akibat distribusi miring kiri.</li>
    <li>Runtuhnya seluruh laba ketika satu siklus gagal terjadi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $K=7$ koin adil, peluang selamat melewati $m$ siklus berturut-turut adalah $(1 - 1/128)^m$ yang meluruh secara eksponensial (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $(1-p_{\text{bust}})^m$ untuk melihat seberapa cepat kegagalan besar menjadi hampir pasti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $K=7$ rolet Eropa ($p_{\text{bust}} \approx 0{,}0094$), pemain memang bisa menang $+1$ selama $50$ siklus berturut-turut (peluang $(1-0{,}0094)^{50} \approx 0{,}6236$). Namun saat bangkrut satu kali, kerugian $-127$ menyapu habis laba $+50$ dan menyisakan defisit $-77$. Latihan: hitung peluang bangkrut minimal sekali dalam $100$ siklus ($1 - (1-0{,}0094)^{100} \approx 0{,}6111$).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis risiko jangka menengah lintas siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8.D dengan konteks nyata perilaku pengambilan risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji strategi dengan simulasi 20 siklus lalu menyimpulkan strategi tersebut bebas risiko.</p>

  <p><strong>Catatan:</strong> Uji simulasi kecil pada strategi berekor tebal hampir selalu menyesatkan.</p>
  </details>

  <details>
  <summary><h3>E. Audit batasan strategi penggandaan lain (anti-martingale dan d'Alembert)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa seluruh variasi strategi taruhan berbasis riwayat tetap tunduk pada teorema transformasi martingale.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip umum $E[Y_n] = Y_0$ pada permainan adil.</li>
    <li>Prinsip $E[Y_n] \le Y_0$ pada permainan kasino.</li>
    <li>Perbandingan bentuk profil risiko.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap strategi taruhan terbatas yang dapat diprediksi—baik penggandaan, anti-martingale, Fibonacci, maupun d'Alembert—memiliki nilai harapan laba nol pada permainan adil dan negatif pada permainan kasino (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah suatu strategi baru melanggar syarat adaptasi atau keterbatasan; jika tidak, harapan labanya tetap ditentukan oleh permainan dasar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anti-martingale (gandakan saat menang) mengubah distribusi menjadi banyak rugi kecil dan sesekali untung besar, namun tetap $E[\text{laba}]=0$ pada koin adil. Latihan: klasifikasikan apakah strategi Fibonacci terbatas memiliki harapan positif di rolet Eropa (tidak, tetap negatif).</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan umum lintas sistem taruhan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus penutup Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu mencari kombinasi urutan taruhan ajaib untuk mengalahkan nilai harapan negatif.</p>

  <p><strong>Catatan:</strong> Strategi taruhan hanya memindahkan bentuk risiko, tidak pernah menciptakan keunggulan matematis baru.</p>
  </details>

<p><strong>Catatan:</strong> Istilah 'martingale' dalam teori probabilitas justru lahir dari analisis kegagalan strategi penggandaan taruhan abad ke-18.</p>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pemeriksaan keadilan undian</h2></summary>

<p><em>Konteks bab:</em> Bab penutup ini menyajikan kajian kasus lengkap cara mengaudit apakah sebuah seri hasil undian biner benar-benar adil menggunakan sifat martingale dan batas Azuma-Hoeffding.</p>

  <details>
  <summary><h3>A. Membaca data seri hasil undian dan merumuskan hipotesis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan data rangkaian $n$ putaran undian biner menjadi barisan jalan acak kumulatif $S_n$ beserta hipotesis keadilannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengodean hasil menang/kalah menjadi $\xi_k \in \{+1, -1\}$.</li>
    <li>Perumusan hipotesis adil $H_0$: $(S_n)$ adalah martingale.</li>
    <li>Pencatatan metrik deviasi akhir dan deviasi maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah hipotesis keadilan undian ($H_0: p=1/2$, saling bebas), proses kumulatif $S_n = \sum_{k=1}^n \xi_k$ membentuk martingale dengan $E[S_n]=0$ dan $\mathrm{Var}(S_n)=n$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ubah tiap hasil menjadi $+1$ atau $-1$; (2) hitung $S_k$ kumulatif; (3) catat $S_n$ akhir dan $\max |S_k|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kasus: dalam $n=100$ undian berturut-turut, tercatat $62$ kali hasil $+1$ dan $38$ kali hasil $-1$, sehingga $S_{100} = 62 - 38 = +24$. Puncak deviasi sepanjang sesi tercatat $\max_{k\le 100} |S_k| = 26$. Latihan: hitung $S_{400}$ jika tercatat $225$ hasil $+1$ dan $175$ hasil $-1$ ($+50$).</p>

  <h4>Batas Cakupan</h4>
  <p>Data undian biner dengan asumsi independensi di bawah $H_0$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori Bab 1, Bab 4, dan Bab 7 pada masalah audit data.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat selisih terhadap $50$ ($62-50=+12$) sebagai $S_{100}$ padahal langkah $\pm 1$ memberi $S_{100}=+24$.</p>

  <p><strong>Catatan:</strong> Pastikan selalu selaras antara kode langkah $\{0,1\}$ (selisih $+12$) dan kode $\{-1,+1\}$ (selisih $+24$).</p>
  </details>

  <details>
  <summary><h3>B. Menerapkan batas Doob dan Azuma-Hoeffding pada data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas atas peluang munculnya deviasi sebesar data yang diamati bila undian benar-benar adil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji deviasi maksimum lewat ketaksamaan Doob pada $S_k^2$.</li>
    <li>Uji deviasi akhir dua sisi lewat batas Azuma-Hoeffding.</li>
    <li>Perbandingan ketajaman kedua batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=100$ dengan langkah terbatas $c_k=1$: batas Doob memberi $P(\max |S_k| \ge 26) \le 100/26^2 \approx 0{,}1479$, sedangkan batas Azuma-Hoeffding dua sisi memberi $P(|S_{100}| \ge 24) \le 2\exp(-24^2/200) = 2e^{-2{,}88} \approx 0{,}1122$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dua batas sekaligus sebagai verifikasi berjenjang terhadap anomali data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nilai batas Azuma $0{,}1122$ berarti pada undian adil, deviasi sebesar $\pm 24$ masih memiliki peluang sekitar $11\%$ (bahkan nilai tepat eksak dua sisi Binomial sekitar $0{,}021$). Latihan: hitung batas Azuma satu sisi untuk kasus $n=400, S_{400}=+50$ ($\exp(-2500/800) = e^{-3{,}125} \approx 0{,}0439$).</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi batas atas non-parametrik berbasis martingale.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan ketaksamaan Bab 7 dengan pengambilan keputusan berbasis bukti.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan batas atas Azuma adalah peluang tepat (padahal hanya batas atas konservatif).</p>

  <p><strong>Catatan:</strong> Batas martingale bersifat aman karena berlaku tanpa harus mengetahui bentuk persis distribusi langkah.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa tren dan korelasi antar putaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi indikasi ketidakadilan berpola seperti kecenderungan hasil berganti-ganti atau berulang dengan mengecek kenaikan bersyarat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan rata-rata $\xi_{k+1}$ setelah $\xi_k=+1$ dan setelah $\xi_k=-1$.</li>
    <li>Uji apakah ada pelanggaran sifat $E[\Delta S_{k+1}\mid\mathcal{F}_k]=0$.</li>
    <li>Identifikasi potensi manipulasi mekanisme.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah undian dapat memiliki total akhir $S_{100}=0$ namun tetap melanggar sifat martingale bila $\xi_{k+1}$ berkorelasi kuat dengan $\xi_k$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung proporsi hasil $+1$ bersyarat pada hasil putaran sebelumnya ($+1$ vs $-1$) dan bandingkan dengan $0{,}50$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dari $50$ kali setelah hasil $+1$, putaran berikutnya menghasilkan $+1$ sebanyak $40$ kali ($0{,}80$), maka rata-rata bersyarat langkah berikutnya adalah $+0{,}60 \ne 0$, menandakan pelanggaran jelas sifat adil. Latihan: cek kasus ketika setelah $+1$ selalu muncul $-1$ (bukan martingale, rata-rata bersyarat $-1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan diagnostik sederhana satu lag.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pelajaran Bab 1 dan Bab 4 bahwa $E[S_n]=0$ saja tidak cukup.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti mengaudit begitu melihat total menang dan kalah berimbang $50$-$50$.</p>

  <p><strong>Catatan:</strong> Pengujian bersyarat satu langkah langsung menangkap pola kecurangan periodik.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan audit keadilan undian berbasis angka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis ringkasan hasil pemeriksaan keadilan undian yang memadukan statistik deskriptif, batas martingale, dan rekomendasi tindak lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyajian $S_n$, $\max |S_k|$, batas Doob, dan batas Azuma.</li>
    <li>Interpretasi apakah bukti sudah cukup menolak $H_0$.</li>
    <li>Rekomendasi penambahan sampel bila berada di zona abu-abu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan audit probabilistik yang baik membedakan antara 'tidak cukup bukti menolak keadilan' dan 'terbukti adil secara mutlak' (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan: (1) temuan $S_{100}=+24$ ($z = 2{,}4$); (2) batas Doob &amp; Azuma; (3) uji korelasi lag-1; (4) rekomendasi sampel tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh simpulan: karena $S_{100}=+24$ berada tepat di tepi zona mencurigakan (batas Azuma $0{,}1122$, $z=2{,}40$), direkomendasikan memperpanjang observasi hingga $n=400$ putaran sebelum mengambil keputusan tegas. Latihan: susun simpulan bila uji lag-1 menunjukkan proporsi berulang $0{,}80$ (tolak keadilan segera).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup studi kasus terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 29 menuju inferensi statistik pada bidang Statistika.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan bahasa mutlak seperti 'terbukti curang 100%' hanya dari satu sesi berjumlah $100$ putaran.</p>

  <p><strong>Catatan:</strong> Bukti statistik selalu dinyatakan bersama tingkat keyakinan dan batasan sampel.</p>
  </details>

  <details>
  <summary><h3>E. Audit akhir seluruh seri martingale diskret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum benang merah ke-18 bab dari intuisi permainan adil, filtrasi, OST, hingga audit data nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar penguasaan konsep inti martingale diskret.</li>
    <li>Keterkaitan menuju proses waktu kontinu dan cabang Statistika.</li>
    <li>Aturan emas pemeriksaan syarat dalam setiap penerapan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan martingale diskret bertumpu pada kedisiplinan memeriksa tiga pilar: informasi ($\mathcal{F}_n$), keterintegralan ($E[|M_n|]\lt\infty$), dan syarat penghentian (OST) (Williams, 1991).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi tiga pertanyaan kunci sebelum memulai setiap proyek stokastik baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh perangkat pada buku ini—mulai dari $S_n$, $S_n^2-n$, De Moivre, Doob, hingga Azuma—kini siap menjadi bekal menuju Buku 30 dan studi proses stokastik lanjut. Latihan: pilih satu konsep dari buku ini untuk diuji pada data simulasi pribadi.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup komprehensif Buku 29.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan seluruh Rumpun 06 menuju penutup cabang Probabilitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap martingale berhenti sebagai teori permainan semata padahal menjadi inti matematika keuangan dan statistika modern.</p>

  <p><strong>Catatan:</strong> Memahami proses adil dan syarat berhentinya adalah salah satu keterampilan paling tahan waktu dalam ilmu probabilitas.</p>
  </details>

<p><strong>Catatan:</strong> Kajian kasus ini merangkum seluruh alur: pemodelan data, uji nilai harapan, uji batas deviasi, dan penyusunan kesimpulan terukur.</p>
</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC.</li>
  <li>Durrett, R. (2019). <em>Probability: Theory and Examples</em> (5th ed.). Cambridge University Press.</li>
  <li>Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (10th ed.). Pearson.</li>
  <li>Williams, D. (1991). <em>Probability with Martingales</em>. Cambridge University Press.</li>
</ul>
