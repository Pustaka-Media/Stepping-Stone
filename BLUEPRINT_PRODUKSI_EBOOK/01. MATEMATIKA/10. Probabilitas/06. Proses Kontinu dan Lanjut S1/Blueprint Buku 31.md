<h1>Laju Kelahiran-Mati dan Keadaan Seimbang Proses</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> buku ini membahas proses kelahiran-mati waktu kontinu berkeadaan diskret, laju kelahiran dan kematian, diagram laju, persamaan keseimbangan terperinci dan global, sebaran keadaan seimbang, proses kelahiran murni (Yule), proses kematian murni, model berkapasitas terbatas, harapan jumlah mantap, serta kajian kasus aplikasi sederhana. Persamaan maju dan mundur Kolmogorov umum untuk rantai Markov waktu kontinu sembarang menjadi milik Buku 30, proses Poisson sebagai kasus khusus kelahiran konstan menjadi milik Buku 26, sedangkan teori antrean lanjutan (jaringan antrean, kebijakan prioritas, dan antrean non-Markov) menjadi milik cabang Matematika Terapan.</p>

<p><strong>Prasyarat pembaca:</strong> pemahaman distribusi eksponensial, sifat tanpa memori, dasar rantai Markov waktu kontinu, serta deret geometri dan deret pangkat dasar.</p>

<details>
<summary><h2>Bab 1: Gagasan proses kelahiran-mati</h2></summary>
<p><em>Konteks bab:</em> Bab pembuka ini membangun intuisi tentang proses waktu kontinu yang hanya berubah sebesar $+1$ atau $-1$ pada setiap lonjakan, sehingga seluruh dinamika populasi atau jumlah unit dapat diringkas melalui laju kelahiran $\lambda_n$ dan laju kematian $\mu_n$.</p>
  <details>
  <summary><h3>A. Perubahan keadaan satu langkah naik atau turun</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memahami ciri khas proses kelahiran-mati yang melarang lonjakan lebih dari satu satuan dalam selang waktu sangat pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi intuitif transisi tetangga terdekat.</li>
    <li>ruang keadaan $S = \{0, 1, 2, \dots\}$ atau terbatas $\{0, 1, \dots.</li>
    <li>K\}$.</li>
    <li>serta perbandingan dengan proses lompat umum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Proses kelahiran-mati adalah rantai Markov waktu kontinu $\{X(t), t \ge 0\}$ pada ruang keadaan bilangan bulat non-negatif dengan probabilitas transisi infintesimal hanya ke keadaan $n+1$ dan $n-1$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk selang kecil $h \to 0^+$: $P(X(t+h) = n+1 \mid X(t) = n) = \lambda_n h + o(h)$, $P(X(t+h) = n-1 \mid X(t) = n) = \mu_n h + o(h)$, dan $P(|X(t+h)-n| \ge 2 \mid X(t) = n) = o(h)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah loket pelayanan mencatat jumlah pengunjung; dua pengunjung dianggap mustahil tiba atau selesai pada detik yang persis sama sehingga lonjakan selalu $+1$ atau $-1$. Latihan: identifikasi apakah jumlah penumpang bus kota yang turun sekaligus 5 orang di halte memenuhi syarat kelahiran-mati.</p>

  <h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada proses waktu kontinu tanpa lonjakan majemuk; proses batch arrival berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi diagram laju di Bab 3 dan persamaan keseimbangan di Bab 4.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira proses kelahiran-mati tidak dapat memodelkan dua kedatangan dalam satu jam; sebenarnya boleh, asalkan tidak terjadi serentak pada satu titik waktu.</p>

  <p><strong>Catatan:</strong> Istilah kelahiran dan kematian bersifat abstrak dan dapat melambangkan kedatangan dan keberangkatan.</p>
  </details>

  <details>
  <summary><h3>B. Waktu tunggu eksponensial di setiap keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menjelaskan peran distribusi eksponensial sebagai waktu tinggal sebelum perpindahan berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat tanpa memori.</li>
    <li>kompetisi dua jam eksponensial (kelahiran dan kematian).</li>
    <li>serta laju keluar total $\nu_n = \lambda_n + \mu_n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Ketika proses berada di keadaan $n$, waktu tinggal $T_n$ berdistribusi eksponensial dengan laju total $\nu_n = \lambda_n + \mu_n$ (dengan $\mu_0 = 0$) sesuai sifat kompetisi minimum variabel eksponensial bebas (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\min(E_\lambda, E_\mu) \sim \mathrm{Eks}(\lambda + \mu)$, dan peluang lonjakan berikutnya naik adalah $p_n = \lambda_n / (\lambda_n + \mu_n)$ sementara peluang turun adalah $q_n = \mu_n / (\lambda_n + \mu_n)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada keadaan $n=2$ dengan $\lambda_2 = 2$/jam dan $\mu_2 = 3$/jam, rata-rata waktu tinggal adalah $1/5$ jam ($12$ menit), peluang naik $2/5 = 0{,}4$, dan peluang turun $3/5 = 0{,}6$. Latihan: hitung rata-rata waktu tinggal saat $\lambda_n = 4$/jam dan $\mu_n = 4$/jam.</p>

  <h4>Batas Cakupan</h4>
<p>Asumsi waktu antar-kejadian eksponensial tetap dipertahankan di seluruh buku; distribusi umum tidak dibahas.</p>

  <h4>Keterkaitan</h4>
<p>Terhubung langsung dengan konstruksi rantai Markov tersemat dan simulasi kejadian diskret.</p>

  <h4>Kesalahan umum</h4>
<p>Menjumlahkan rata-rata waktu tunggu $1/\lambda_n + 1/\mu_n$ alih-alih menjumlahkan lajunya $\lambda_n + \mu_n$.</p>

  <p><strong>Catatan:</strong> Konsep dua jam berlomba sangat membantu memahami peluang lompatan naik versus turun.</p>
  </details>

  <details>
  <summary><h3>C. Keadaan nol sebagai batas bawah alami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menunjukkan mengapa $\mu_0 = 0$ wajib dipenuhi dan membedakan keadaan nol memantul dengan menyerap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah $n=0$.</li>
    <li>perbedaan $\lambda_0 \gt 0$ (sistem hidup kembali) dan $\lambda_0 = 0$ (keadaan menyerap atau punah).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada $n=0$, tidak ada individu yang dapat berkurang sehingga $\mu_0 = 0$; jika $\lambda_0 = 0$, maka keadaan $0$ bersifat menyerap (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Jika $\lambda_0 \gt 0$, rata-rata waktu tunggu sebelum naik dari $0$ ke $1$ adalah $1/\lambda_0$. Jika $\lambda_0 = 0$, maka $P(X(t) = 0 \mid X(0) = 0) = 1$ untuk semua $t \ge 0$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: di ruang tunggu kosong ($\lambda_0 = 6$/jam, $\mu_0 = 0$), pasien berikutnya tiba rata-rata dalam $10$ menit. Pada koloni bakteri tanpa imigrasi ($\lambda_0 = 0$), populasi nol bertahan selamanya. Latihan: klasifikasikan keadaan $0$ pada model mesin rusak dengan laju kerusakan $\lambda_0 = 3$/jam.</p>

  <h4>Batas Cakupan</h4>
<p>Keadaan bernilai negatif tidak termasuk dalam ruang keadaan proses kelahiran-mati klasik.</p>

  <h4>Keterkaitan</h4>
<p>Menentukan apakah sebaran keadaan seimbang non-degenerat dapat terbentuk pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
<p>Menetapkan $\mu_0 \gt 0$ dalam tabel laju sehingga menghasilkan perpindahan ke keadaan $-1$.</p>

  <p><strong>Catatan:</strong> Selalu periksa baris $n=0$ lebih dulu sebelum menyusun persamaan keseimbangan.</p>
  </details>

  <details>
  <summary><h3>D. Contoh fenomena sehari-hari yang cocok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengenali beragam sistem nyata yang mengikuti pola kelahiran-mati satu satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Antrean loket.</li>
    <li>server komputer.</li>
    <li>jumlah pasien ruang tunggu.</li>
    <li>kendaraan di area parkir.</li>
    <li>serta populasi koloni kecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pemetaan variabel keadaan $X(t)$ dan pasangan $(\lambda_n, \mu_n)$ ke konteks dunia nyata mengikuti prinsip pemodelan stokastik standar (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Langkah identifikasi: (1) definisikan $X(t)$ sebagai cacah unit di sistem; (2) verifikasi perubahan terjadi satu per satu; (3) tentukan apakah laju bergantung pada $n$ atau konstan; (4) periksa batas bawah $0$ dan batas atas $K$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: sistem $M/M/1$ memiliki $\lambda_n = \lambda$ dan $\mu_n = \mu$ untuk $n \ge 1$; sistem $M/M/\infty$ memiliki $\lambda_n = \lambda$ dan $\mu_n = n\mu$. Latihan: tuliskan bentuk $(\lambda_n, \mu_n)$ untuk warung fotokopi dengan 2 mesin dan ruang tunggu maksimal 5 orang.</p>

  <h4>Batas Cakupan</h4>
<p>Model hanya mengkaji laju homogen waktu (tidak bergantung pada $t$).</p>

  <h4>Keterkaitan</h4>
<p>Menjadi landasan kasus ruang tunggu (Bab 15) dan area parkir (Bab 18).</p>

  <h4>Kesalahan umum</h4>
<p>Menganggap semua sistem antrean otomatis memiliki laju kematian konstan $\mu$ tanpa menghitung jumlah pelayan aktif.</p>

  <p><strong>Catatan:</strong> Jika terdapat $c$ pelayan identik yang bekerja paralel, laju penyelesaian pada keadaan $n$ adalah $\min(n,c)\mu$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun laju kelahiran dan kematian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih pembaca merumuskan pasangan laju $(\lambda_n, \mu_n)$ dari deskripsi verbal singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Terjemahan kalimat soal menjadi fungsi sepotong-sepotong dari keadaan $n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Fungsi laju $\lambda: S \to [0,\infty)$ dan $\mu: S \to [0,\infty)$ sepenuhnya menentukan perilaku Markov proses kelahiran-mati (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Gunakan tabel sementara tiga kolom: keadaan $n$, laju kelahiran $\lambda_n$, laju kematian $\mu_n$, lalu pastikan $\mu_0 = 0$ dan $\lambda_K = 0$ bila kapasitas $K$ terbatas.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah bengkel dengan 1 teknisi dan 3 mesin memiliki $X(t)$ = banyak mesin rusak, $\lambda_n = (3-n)\lambda$ untuk $n=0,1,2$, $\lambda_3 = 0$, dan $\mu_n = \mu$ untuk $n=1,2,3$. Latihan: susun $(\lambda_n, \mu_n)$ jika ada 2 teknisi.</p>

  <h4>Batas Cakupan</h4>
<p>Fokus pada perumusan model; penyelesaian analitis keseimbangan dibahas mulai Bab 4.</p>

  <h4>Keterkaitan</h4>
<p>Terhubung erat dengan penyusunan tabel laju keadaan di Bab 11.</p>

  <h4>Kesalahan umum</h4>
<p>Lupa mengalikan laju kerusakan per mesin dengan jumlah mesin yang masih bekerja $(N-n)$.</p>

  <p><strong>Catatan:</strong> Menulis secara eksplisit satuan laju (misalnya per jam atau per menit) mencegah kekeliruan pencampuran skala.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kelayakan dan konsistensi model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memberikan daftar periksa cepat untuk memastikan model kelahiran-mati terdefinisi baik sebelum dihitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Non-negativitas laju.</li>
    <li>batas atas/bawah.</li>
    <li>tidak adanya ledakan waktu terbatas.</li>
    <li>serta kelayakan interpretasi fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model kelahiran-mati dikatakan non-eksplosif jika proses hanya mengalami sejumlah hingga lonjakan pada setiap selang waktu berhingga $[0,t]$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Daftar periksa: (1) $\lambda_n \ge 0$ dan $\mu_n \ge 0$; (2) $\mu_0 = 0$; (3) jika kapasitas $K$ terbatas, $\lambda_K = 0$; (4) jika $\lambda_n$ tumbuh super-linear seperti $n^2$, waspadai potensi ledakan.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $\lambda_n = 2$/jam dan $\mu_n = 3$/jam pada ruang keadaan $0 \dots 4$, syarat $\lambda_4 = 0$ wajib dipasang agar tidak ada kendaraan masuk saat penuh. Latihan: audit model dengan $\lambda_0 = 0, \lambda_1 = 2, \mu_0 = 1, \mu_1 = 3$ dan temukan kesalahannya.</p>

  <h4>Batas Cakupan</h4>
<p>Bukti umum kriteria non-eksplosi Feller berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
<p>Menghindari kesalahan fatal batas keadaan yang dirangkum kembali di Bab 12.</p>

  <h4>Kesalahan umum</h4>
<p>Langsung memasukkan angka ke rumus tanpa memeriksa apakah semua laju berada dalam satuan waktu yang sama.</p>

  <p><strong>Catatan:</strong> Uji kewajaran di dua titik ekstrem ($n=0$ dan $n=K$) menangkap sebagian besar kesalahan perumusan.</p>
  </details>

<p><strong>Catatan:</strong> Seluruh bab berikutnya bergantung pada ketepatan menuliskan ruang keadaan $S$ dan pasangan laju $(\lambda_n, \mu_n)$ di awal pemodelan.</p>
</details>

<details>
<summary><h2>Bab 2: Laju kelahiran dan kematian</h2></summary>
<p><em>Konteks bab:</em> Bab ini memperdalam makna kuantitatif laju transisi $\lambda_n$ dan $\mu_n$, membedakannya dari peluang, serta menunjukkan bagaimana laju bergantung pada ukuran populasi atau jumlah pelayan aktif.</p>
  <details>
  <summary><h3>A. Perbedaan laju transisi dan peluang transisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membedakan besaran laju (tidak terbatas ke atas, bersatuan per waktu) dari peluang (tak bersatuan, dalam $[0,1]$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi laju ke peluang dalam selang kecil $h$ dan ke peluang lompatan rantai tersemat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Laju transisi $q_{n,n+1} = \lambda_n \ge 0$ dapat bernilai lebih dari $1$, sedangkan peluang lompatan $p_{n,n+1} = \lambda_n/(\lambda_n+\mu_n)$ selalu berada dalam $[0,1]$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk selang pendek $h$, $P(X(h)=n+1 \mid X(0)=n) \approx \lambda_n h$; untuk selang tetap $t$, peluang tidak terjadi kejadian adalah $e^{-(\lambda_n+\mu_n)t}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: kedatangan pasien sebanyak $\lambda = 6$/jam bernilai $6 \gt 1$, dan itu sah karena bersatuan pasien per jam. Dalam $1$ menit ($h = 1/60$ jam), peluang satu pasien tiba kira-kira $6/60 = 0{,}1$. Latihan: ubah laju $12$/jam menjadi laju per menit dan per detik.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas estimasi statistik laju dari data mentah yang menjadi domain Statistika.</p>

  <h4>Keterkaitan</h4>
<p>Melanjutkan pembahasan waktu tunggu eksponensial di Bab 1.B.</p>

  <h4>Kesalahan umum</h4>
<p>Menolak hasil $\lambda = 6$ atau menulis $\lambda = 6$ sebagai peluang sebesar $600\%$.</p>

  <p><strong>Catatan:</strong> Jika satuan waktu diubah dari jam ke menit, seluruh laju $\lambda_n$ dan $\mu_n$ harus dibagi $60$ secara seragam.</p>
  </details>

  <details>
  <summary><h3>B. Laju konstan versus laju proporsional keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membandingkan model dengan laju tetap terhadap model yang lajunya bertambah sebanding dengan $n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelahiran konstan ($\lambda_n = \lambda$).</li>
    <li>kelahiran linear ($\lambda_n = n\lambda$).</li>
    <li>kematian konstan ($\mu_n = \mu$).</li>
    <li>dan kematian linear ($\mu_n = n\mu$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Bentuk fungsional $\lambda_n$ dan $\mu_n$ menentukan kelas proses: konstan melahirkan antrean tunggal, sedangkan linear melahirkan proses Yule dan kematian populasi bebas (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Bandingkan: $M/M/1$ memiliki $(\lambda, \mu)$; $M/M/\infty$ memiliki $(\lambda, n\mu)$; Yule memiliki $(n\lambda, 0)$; kematian murni memiliki $(0, n\mu)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada area parkir berkapasitas besar, setiap mobil yang terparkir meninggalkan lokasi secara mandiri dengan laju $\mu = 2$/jam, sehingga jika ada $n=4$ mobil, laju keluar total adalah $\mu_4 = 4 \times 2 = 8$/jam. Latihan: hitung $\mu_6$ jika rata-rata lama parkir adalah $30$ menit.</p>

  <h4>Batas Cakupan</h4>
<p>Model pertumbuhan logistik kontinu non-stokastik di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
<p>Menyiapkan klasifikasi model kelahiran murni (Bab 6), kematian murni (Bab 7), dan ruang parkir (Bab 18).</p>

  <h4>Kesalahan umum</h4>
<p>Menggunakan $\mu_n = \mu$ ketika banyak unit melayani atau meninggalkan sistem secara paralel.</p>

  <p><strong>Catatan:</strong> Selalu tanyakan: apakah kejadian dipicu oleh satu sumber bersama atau oleh masing-masing unit yang sedang ada di sistem?</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh banyak pelayan paralel pada laju kematian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menurunkan rumus $\mu_n = \min(n,c)\mu$ ketika terdapat $c$ pelayan identik yang bekerja bersamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi dari rezim kekurangan unit ($n \lt c$) ke rezim penuh kapasitas pelayan ($n \ge c$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Jika $c$ pelayan bebas bekerja pada kecepatan masing-masing $\mu$, maka laju penyelesaian kolektif saat terdapat $n$ unit dalam sistem adalah $\mu_n = \min(n,c)\mu$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\mu_n = n\mu$ untuk $1 \le n \le c$, dan $\mu_n = c\mu$ untuk $n \gt c$; sedangkan $\mu_0 = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: klinik dengan $c=2$ dokter ($\mu = 4$/jam per dokter) memiliki $\mu_1 = 4$/jam, $\mu_2 = 8$/jam, $\mu_3 = 8$/jam, $\mu_4 = 8$/jam, dan $\mu_5 = 8$/jam. Latihan: tentukan vektor $(\mu_1, \dots, \mu_5)$ untuk $c=3$ dokter dengan $\mu=4$/jam.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup pelayan heterogen dengan kecepatan berbeda-beda.</p>

  <h4>Keterkaitan</h4>
<p>Digunakan langsung pada contoh klinik di Bab 8 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
<p>Tetap mengalikan $n\mu$ ketika $n \gt c$ sehingga seolah-olah pasien yang menunggu ikut terlayani sendiri.</p>

  <p><strong>Catatan:</strong> Pada saat $n \gt c$, pelayan yang bekerja tetap hanya $c$ orang.</p>
  </details>

  <details>
  <summary><h3>D. Laju masuk efektif dan pengaruh kapasitas penuh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membedakan laju kedatangan mentah $\lambda$ dari laju masuk efektif $\lambda_{\mathrm{eff}}$ ketika sistem memiliki batas $K$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unit yang ditolak/diblokir saat keadaan $n=K$.</li>
    <li>serta hubungan dengan hukum Little.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada sistem berkapasitas terbatas $K$, kedatangan saat $X(t)=K$ ditolak sehingga $\lambda_{\mathrm{eff}} = \lambda (1 - \pi_K)$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\lambda_{\mathrm{eff}} = \sum_{n=0}^{K-1} \lambda_n \pi_n = \sum_{n=1}^{K} \mu_n \pi_n$. Dalam keadaan seimbang, rata-rata waktu di sistem memenuhi $W = L / \lambda_{\mathrm{eff}}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/4$ dengan $\lambda = 2$/jam dan $\mu = 3$/jam, peluang penuh adalah $\pi_4 = 0{,}0758$, sehingga $\lambda_{\mathrm{eff}} = 2(1-0{,}0758) = 1{,}8483$/jam. Latihan: hitung $\lambda_{\mathrm{eff}}$ bila $\lambda = 4$/jam, $\mu = 3$/jam, dan $\pi_4 = 0{,}3278$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas biaya penalti penolakan pelanggan secara optimisasi.</p>

  <h4>Keterkaitan</h4>
<p>Terhubung dengan analisis ruang tunggu (Bab 15) dan estimasi jumlah mantap (Bab 16).</p>

  <h4>Kesalahan umum</h4>
<p>Membagi $L$ dengan laju mentah $\lambda$ alih-alih $\lambda_{\mathrm{eff}}$, sehingga waktu tinggal dihitung terlalu kecil.</p>

  <p><strong>Catatan:</strong> Kesamaan laju masuk efektif dan laju keluar efektif adalah cek cepat yang sangat ampuh.</p>
  </details>

  <details>
  <summary><h3>E. Konversi satuan waktu dan skala laju</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menjamin konsistensi dimensional ketika menggabungkan rata-rata waktu pelayanan dan tingkat kedatangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kebalikan antara rata-rata waktu $E[T]$ dan laju $\mu = 1/E[T]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Jika waktu antar-kedatangan atau waktu layanan mengikuti distribusi eksponensial berparameter $\theta$, maka nilai harapannya adalah $1/\theta$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\lambda_{\text{jam}} = 60 \lambda_{\text{menit}}$, dan bila waktu layanan rata-rata adalah $m$ menit, maka $\mu_{\text{jam}} = 60 / m$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: rata-rata lama parkir $0{,}5$ jam ($30$ menit) berarti $\mu = 1/0{,}5 = 2$/jam per slot. Jika kedatangan adalah $1$ mobil setiap $5$ menit, maka $\lambda = 60/5 = 12$/jam. Latihan: ubah rata-rata layanan $15$ menit menjadi laju per jam.</p>

  <h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk konversi linier satuan waktu konstan.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi langkah awal wajib sebelum menyusun diagram laju di Bab 3.</p>

  <h4>Kesalahan umum</h4>
<p>Mencampur $\lambda$ dalam satuan per jam dengan rata-rata layanan dalam satuan menit.</p>

  <p><strong>Catatan:</strong> Rasio trafik $\rho = \lambda/\mu$ selalu tak bersatuan sehingga tidak berubah jika satuan waktu dikonversi dengan benar.</p>
  </details>

<p><strong>Catatan:</strong> Ketelitian pada satuan dan ketergantungan laju terhadap $n$ mencegah hampir seluruh galat numerik di bab-bab keseimbangan.</p>
</details>

<details>
<summary><h2>Bab 3: Diagram laju keadaan</h2></summary>
<p><em>Konteks bab:</em> Diagram laju menerjemahkan definisi formal proses kelahiran-mati menjadi grafik berarah satu dimensi yang memudahkan pembaca melihat seluruh aliran masuk dan keluar di setiap keadaan.</p>
  <details>
  <summary><h3>A. Konvensi node dan panah berarah satu dimensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menggambar diagram laju keadaan yang rapi dan sesuai standar literatur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Node bulat untuk keadaan $n \in S$.</li>
    <li>panah ke kanan berlabel $\lambda_n$.</li>
    <li>panah ke kiri berlabel $\mu_n$.</li>
    <li>tanpa panah lompat dua langkah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Diagram laju (rate transition diagram) menampilkan himpunan simpul $S$ dan busur berarah $(n, n+1)$ berbobot $\lambda_n$ serta $(n, n-1)$ berbobot $\mu_n$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Tidak perlu menggambar panah kembali ke diri sendiri ($n \to n$); hanya aliran perpindahan keadaan berbeda yang dicantumkan.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk 4 keadaan linear $\{0, 1, 2, 3\}$ dengan $\lambda = [3, 2, 1]$ dan $\mu = [2, 2, 2]$, gambar empat simpul sejajar dari $0$ ke $3$ dengan panah atas $3, 2, 1$ dan panah bawah $2, 2, 2$. Latihan: gambar diagram laju untuk model perbaikan mesin ($N=3, c=1$).</p>

  <h4>Batas Cakupan</h4>
<p>Grafik multikodimensi atau jaringan Jackson tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi jembatan visual menuju persamaan keseimbangan di Bab 4.</p>

  <h4>Kesalahan umum</h4>
<p>Menambahkan panah dari $0$ ke $-1$ atau dari $K$ ke $K+1$ yang melanggar batas ruang keadaan.</p>

  <p><strong>Catatan:</strong> Diagram yang konsisten selalu memiliki tepat satu pasangan panah berlawanan di antara dua keadaan bertetangga.</p>
  </details>

  <details>
  <summary><h3>B. Membaca potongan aliran antar-keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengidentifikasi aliran total melintasi garis pemotong (cut) antara $\{0, \dots, n\}$ dan $\{n+1, \dots\}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode cut-set.</li>
    <li>aliran menyeberang ke kanan $\lambda_n \pi_n$.</li>
    <li>aliran menyeberang ke kiri $\mu_{n+1} \pi_{n+1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Karena seluruh transisi hanya terjadi antar-tetangga, satu-satunya busur yang menyeberangi potongan antara $n$ dan $n+1$ adalah $(n, n+1)$ dan $(n+1, n)$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pada keadaan tunak, aliran bersih melalui setiap potongan harus nol: $\lambda_n \pi_n = \mu_{n+1} \pi_{n+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada potongan antara keadaan $1$ dan $2$ pada klinik ($c=2, \lambda=6, \mu_2=8$), aliran ke kanan $6\pi_1$ tepat menyeimbangi aliran ke kiri $8\pi_2$, sehingga $\pi_2 = \frac{6}{8}\pi_1 = 0{,}75\pi_1$. Latihan: tulis persamaan potongan antara keadaan $2$ dan $3$.</p>

  <h4>Batas Cakupan</h4>
<p>Sifat potongan satu pasang busur ini khusus untuk topologi rantai linier kelahiran-mati.</p>

  <h4>Keterkaitan</h4>
<p>Memperjelas asal-usul persamaan keseimbangan terperinci di Bab 4.</p>

  <h4>Kesalahan umum</h4>
<p>Menjumlahkan panah yang tidak menyeberangi garis potong ke dalam persamaan potongan.</p>

  <p><strong>Catatan:</strong> Garis potong vertikal di antara dua simpul selalu menghasilkan rumus paling sederhana.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung derajat masuk dan keluar setiap simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mencatat seluruh laju masuk ke keadaan $n$ dan laju keluar dari keadaan $n$ sebagai pemeriksaan global.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju keluar total $(\lambda_n + \mu_n)\pi_n$ dan laju masuk total $\lambda_{n-1}\pi_{n-1} + \mu_{n+1}\pi_{n+1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Keseimbangan global di simpul $n$ menyamakan total aliran peluang masuk ke $n$ dengan total aliran peluang keluar dari $n$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk $n \ge 1$: $(\lambda_n + \mu_n)\pi_n = \lambda_{n-1}\pi_{n-1} + \mu_{n+1}\pi_{n+1}$. Untuk $n=0$: $\lambda_0 \pi_0 = \mu_1 \pi_1$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada keadaan $n=1$ di model dua dokter ($\lambda=6, \mu_1=4, \mu_2=8$), persamaan global berbunyi $(6+4)\pi_1 = 6\pi_0 + 8\pi_2$. Karena $6\pi_0 = 4\pi_1$, maka tersisa $6\pi_1 = 8\pi_2$. Latihan: verifikasi bahwa persamaan global di $n=2$ tereduksi menjadi $6\pi_2 = 8\pi_3$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas pemecahan sistem linier umum berdimensi besar dengan matriks $Q$.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi dasar verifikasi konsistensi keseimbangan pada Bab 4 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
<p>Mengabaikan suku $\lambda_n$ atau $\mu_n$ di sisi kiri sehingga keseimbangan menjadi timpang.</p>

  <p><strong>Catatan:</strong> Persamaan global selalu dapat diturunkan ulang secara induktif dari persamaan potongan.</p>
  </details>

  <details>
  <summary><h3>D. Membedakan diagram terbatas, tak terbatas, dan menyerap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengenali ciri topologi diagram untuk memprediksi sifat jangka panjang proses.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai terbuka ke kanan ($S = \{0,1,\dots\}$).</li>
    <li>rantai berujung tertutup ($K$).</li>
    <li>dan rantai dengan simpul tanpa panah keluar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Rantai disebut tereduksi (irreducible) bila setiap keadaan dapat dicapai dari keadaan lain; adanya simpul tanpa panah keluar memecah sifat tersebut (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pada kapasitas terbatas $K$, diagram selalu memiliki jumlah simpul $K+1$ dan simpul $K$ hanya memiliki panah ke kiri $\mu_K$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: proses kematian murni dari $N=10$ hanya memiliki panah ke kiri hingga simpul $0$ yang menjadi simpul menyerap; tidak ada panah ke kanan sama sekali. Latihan: tentukan apakah proses Yule dengan $\lambda_n = n\lambda$ dan $\mu_n = 0$ tereduksi.</p>

  <h4>Batas Cakupan</h4>
<p>Uji transience dan null recurrence lanjutan dibahas pada Buku 30.</p>

  <h4>Keterkaitan</h4>
<p>Mendasari pembatasan kasus di Bab 6, Bab 7, dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira setiap diagram terbatas pasti memiliki sebaran stasioner unik meskipun terdapat dua simpul menyerap.</p>

  <p><strong>Catatan:</strong> Selama $\lambda_n \gt 0$ ($n \lt K$) dan $\mu_n \gt 0$ ($n \ge 1$), diagram selalu tereduksi dan memiliki sebaran stasioner unik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membaca diagram laju ke dalam tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih konversi dua arah antara diagram grafis dan tabel laju numerik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi $\lambda_n$ dan $\mu_n$ dari diagram yang sudah diberi bobot.</li>
    <li>lalu verifikasi nilai rasio $\lambda_{n-1}/\mu_n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Tabel laju memuat representasi aljabar yang setara dengan diagram laju untuk perhitungan sebaran stasioner (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap baris $n$, salin bobot panah yang keluar dari $n$ ke kanan sebagai $\lambda_n$, dan yang keluar dari $n$ ke kiri sebagai $\mu_n$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dari diagram parkir $M/M/8/8$ ($\lambda=12, \mu=2$), terbaca $\lambda_n = 12$ ($n=0\dots 7$), $\lambda_8 = 0$, dan $\mu_n = 2n$ ($n=1\dots 8$). Latihan: susun tabel rasio $r_n = \lambda_{n-1}/\mu_n$ untuk $n=1\dots 4$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak memerlukan perangkat lunak penggambar khusus.</p>

  <h4>Keterkaitan</h4>
<p>Terhubung langsung ke desain Tabel Laju Keadaan pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
<p>Menukar label panah masuk ke $n$ sebagai laju keluar dari $n$.</p>

  <p><strong>Catatan:</strong> Biasakan membaca bobot panah dari pangkalnya (simpul asal), bukan dari ujung panahnya.</p>
  </details>

<p><strong>Catatan:</strong> Diagram laju yang bersih selalu memangkas waktu pengerjaan persamaan keseimbangan hingga setengahnya.</p>
</details>

<details>
<summary><h2>Bab 4: Persamaan keseimbangan</h2></summary>
<p><em>Konteks bab:</em> Bab inti ini menurunkan persamaan keseimbangan global dan terperinci (detailed balance) lalu merangkum rumus rekursif dan bentuk produk umum untuk seluruh probabilitas keadaan stasioner $\pi_n$.</p>
  <details>
  <summary><h3>A. Dari keseimbangan global ke keseimbangan terperinci</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membuktikan secara induktif mengapa keseimbangan global di setiap simpul pada proses kelahiran-mati setara dengan keseimbangan terperinci.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah basis $n=0$.</li>
    <li>langkah induksi $n \to n+1$.</li>
    <li>dan kesetaraan $\lambda_n \pi_n = \mu_{n+1} \pi_{n+1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Persamaan keseimbangan terperinci menyatakan bahwa laju aliran dari $n$ ke $n+1$ tepat sama dengan aliran balik dari $n+1$ ke $n$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Basis ($n=0$): $\lambda_0 \pi_0 = \mu_1 \pi_1$. Induksi: dari $(\lambda_n+\mu_n)\pi_n = \lambda_{n-1}\pi_{n-1} + \mu_{n+1}\pi_{n+1}$ dan hipotesis $\mu_n\pi_n = \lambda_{n-1}\pi_{n-1}$, kedua suku saling menghapus sehingga $\lambda_n\pi_n = \mu_{n+1}\pi_{n+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1$ ($\lambda=2, \mu=3$), keseimbangan terperinci langsung memberi $\pi_1 = \frac{2}{3}\pi_0$, $\pi_2 = \frac{2}{3}\pi_1 = \frac{4}{9}\pi_0$. Latihan: ulangi induksi hingga $n=3$ secara tertulis.</p>

  <h4>Batas Cakupan</h4>
<p>Keseimbangan terperinci tidak selalu berlaku untuk rantai Markov kontinu umum di luar kelahiran-mati.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi dasar penurunan seluruh rumus di Bab 5, 8, dan 9.</p>

  <h4>Kesalahan umum</h4>
<p>Melakukan induksi tanpa terlebih dahulu membuktikan langkah basis di simpul $n=0$.</p>

  <p><strong>Catatan:</strong> Batas bawah $n=0$ yang tertutup adalah kunci mengapa rantai kelahiran-mati selalu bersifat reversible.</p>
  </details>

  <details>
  <summary><h3>B. Rumus rekursif dan koefisien produk $c_n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menuliskan setiap $\pi_n$ sebagai kelipatan $c_n \pi_0$ dari probabilitas keadaan kosong.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi faktor $c_0 = 1$ dan produk kumulatif $c_n = \prod_{k=0}^{n-1} \lambda_k / \mu_{k+1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Koefisien produk $c_n$ merangkum seluruh perbandingan laju naik terhadap laju turun dari keadaan $0$ hingga $n$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$c_0 = 1$, $c_n = \frac{\lambda_0 \lambda_1 \cdots \lambda_{n-1}}{\mu_1 \mu_2 \cdots \mu_n}$ untuk $n \ge 1$, dan $\pi_n = c_n \pi_0$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada 4 keadaan linear ($\lambda=[3,2,1], \mu=[2,2,2]$), diperoleh $c_0 = 1$, $c_1 = 3/2 = 1{,}5$, $c_2 = 1{,}5 \times 2/2 = 1{,}5$, dan $c_3 = 1{,}5 \times 1/2 = 0{,}75$. Latihan: hitung $c_0 \dots c_3$ untuk model perbaikan mesin ($N=3, c=1, \lambda=1, \mu=3$).</p>

  <h4>Batas Cakupan</h4>
<p>Memerlukan $\mu_k \gt 0$ untuk seluruh $k \ge 1$ dalam rentang keadaan yang ditinjau.</p>

  <h4>Keterkaitan</h4>
<p>Langsung dinormalisasi menjadi sebaran peluang di Subbab C.</p>

  <h4>Kesalahan umum</h4>
<p>Tertukar indeks antara $\lambda_n$ dan $\lambda_{n-1}$ dalam pembilang $c_n$.</p>

  <p><strong>Catatan:</strong> Menghitung $c_n = c_{n-1} \cdot (\lambda_{n-1}/\mu_n)$ secara berurutan jauh lebih aman dari galat.</p>
  </details>

  <details>
  <summary><h3>C. Syarat normalisasi dan konstanta $S$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menentukan nilai eksak $\pi_0$ menggunakan syarat total peluang sama dengan satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan $S = \sum_{n \in S} c_n$.</li>
    <li>penentuan $\pi_0 = 1/S$.</li>
    <li>dan pemulihan seluruh $\pi_n = c_n/S$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Sebaran stasioner yang sah ada jika dan hanya jika deret normalisasi $S = 1 + \sum_{n \ge 1} c_n$ konvergen bernilai hingga (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_0 = \left(1 + \sum_{n=1}^{\infty} c_n\right)^{-1}$ untuk ruang tak terbatas, atau $\pi_0 = \left(\sum_{n=0}^{K} c_n\right)^{-1}$ untuk kapasitas terbatas $K$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: melanjutkan 4 keadaan linear di atas, $S = 1 + 1{,}5 + 1{,}5 + 0{,}75 = 4{,}75$, sehingga $\pi_0 = 1/4{,}75 \approx 0{,}2105$, $\pi_1 = \pi_2 \approx 0{,}3158$, dan $\pi_3 \approx 0{,}1579$. Latihan: verifikasi jumlah keempat peluang tersebut sama dengan $1$.</p>

  <h4>Batas Cakupan</h4>
<p>Pada ruang keadaan terbatas, $S$ selalu berhingga selama seluruh $\mu_k \gt 0$.</p>

  <h4>Keterkaitan</h4>
<p>Kesalahan normalisasi diulas kembali dalam Bab 12.C.</p>

  <h4>Kesalahan umum</h4>
<p>Lupa menyertakan suku $c_0 = 1$ ketika menjumlahkan $S$.</p>

  <p><strong>Catatan:</strong> Kesalahan ini sangat sering terjadi; biasakan menulis $S = 1 + c_1 + c_2 + \cdots$ secara eksplisit.</p>
  </details>

  <details>
  <summary><h3>D. Kasus sistem dua keadaan sebagai contoh paling sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menyelesaikan proses kelahiran-mati dua keadaan secara utuh untuk melihat mekanisme keseimbangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang keadaan $\{0, 1\}$.</li>
    <li>makna laju hidup/mati atau aktif/gagal.</li>
    <li>dan interpretasi jangka panjang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model dua keadaan adalah kelahiran-mati terkecil dengan $K=1$, $\lambda_0 = \lambda$, $\lambda_1 = 0$, $\mu_0 = 0$, dan $\mu_1 = \mu$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_0 = \frac{\mu}{\lambda + \mu}$ dan $\pi_1 = \frac{\lambda}{\lambda + \mu}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: mesin dengan laju rusak $\lambda = 0{,}2$/jam dan laju perbaikan $\mu = 0{,}8$/jam berada dalam keadaan baik sebesar $\pi_0 = 0{,}8000$ ($80\%$) dan rusak sebesar $\pi_1 = 0{,}2000$ ($20\%$). Latihan: hitung ketersediaan mesin bila laju perbaikan ditingkatkan menjadi $\mu = 1{,}8$/jam.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup korelasi waktu gagal antar-mesin.</p>

  <h4>Keterkaitan</h4>
<p>Diperluas menjadi model perbaikan multi-mesin pada Bab 8 dan latihan di Bab 14.A.</p>

  <h4>Kesalahan umum</h4>
<p>Menukar rumus $\pi_0$ dan $\pi_1$ sehingga laju perbaikan yang tinggi malah membuat peluang rusak membesar.</p>

  <p><strong>Catatan:</strong> Cek intuisi: makin besar $\mu$, makin lama sistem bertahan di keadaan $0$.</p>
  </details>

  <details>
  <summary><h3>E. Uji kekonvergenan pada ruang keadaan tak terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memeriksa apakah sebuah model ruang tak terbatas benar-benar mencapai keadaan seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio $\rho = \lambda/\mu \lt 1$ pada $M/M/1$.</li>
    <li>konvergensi deret $\sum c_n \lt \infty$.</li>
    <li>dan perbedaan dengan sistem tak stabil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada proses kelahiran-mati tak terbatas, sebaran stasioner hanya eksis ketika deret $\sum_{n=0}^{\infty} c_n$ konvergen (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk $M/M/1$, $c_n = \rho^n$ sehingga $\sum_{n=0}^{\infty} \rho^n = \frac{1}{1-\rho} \lt \infty \iff \rho = \lambda/\mu \lt 1$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $\lambda = 3$/jam dan $\mu = 4$/jam, $\rho = 0{,}75 \lt 1$, sehingga $\pi_0 = 0{,}2500$. Sebaliknya, jika $\lambda = 4$/jam dan $\mu = 3$/jam, $\rho = 4/3 \gt 1$ sehingga antrean tumbuh tak terbatas tanpa sebaran seimbang. Latihan: uji kekonvergenan $M/M/\infty$ di mana $c_n = (\lambda/\mu)^n / n!$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas laju konvergensi waktu menuju stasioner (mixing time).</p>

  <h4>Keterkaitan</h4>
<p>Menyiapkan pembahasan sebaran geometrik dan Poisson di Bab 5.</p>

  <h4>Kesalahan umum</h4>
<p>Memakai rumus $\pi_0 = 1 - \rho$ untuk kasus $\rho \ge 1$ dan mendapat peluang negatif.</p>

  <p><strong>Catatan:</strong> Selalu uji $\rho \lt 1$ terlebih dahulu sebelum menulis rumus keadaan tak terbatas.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi silang keseimbangan terperinci dan global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menerapkan pemeriksaan ganda untuk menangkap galat hitung sebelum lanjut ke ekspektasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi balik $\pi_n$ ke persamaan global di setiap simpul $n$ dan cek jumlah $\sum \pi_n = 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Solusi unik vektor probabilitas stasioner harus memenuhi $\pi Q = 0$ sekaligus $\sum_n \pi_n = 1$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa $\lambda_n \pi_n - \mu_{n+1} \pi_{n+1} = 0$ dalam batas toleransi pembulatan (misal $\lt 10^{-4}$).</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/4$ ($\lambda=2, \mu=3$), $\pi_0 = 0{,}3839$ dan $\pi_1 = 0{,}2559$; cek $2(0{,}3839) = 0{,}7678 \approx 3(0{,}2559) = 0{,}7677$. Latihan: lakukan verifikasi untuk pasangan $(\pi_3, \pi_4)$.</p>

  <h4>Batas Cakupan</h4>
<p>Pembulatan empat desimal dapat menyisakan selisih $0{,}0001$ yang bukan kesalahan aljabar.</p>

  <h4>Keterkaitan</h4>
<p>Menutup alur penyelesaian yang diringkas dalam tabel kerja Bab 11.</p>

  <h4>Kesalahan umum</h4>
<p>Hanya mengecek $\sum \pi_n = 1$ tanpa mengecek apakah rasio antar-tetangga benar.</p>

  <p><strong>Catatan:</strong> Menjaga presisi minimal 6 desimal di antara langkah hitung mencegah akumulasi galat pembulatan.</p>
  </details>

<p><strong>Catatan:</strong> Rumus produk $c_n$ dan normalisasi $\pi_0 = 1/S$ adalah tulang punggung analitis seluruh buku ini.</p>
</details>

<details>
<summary><h2>Bab 5: Sebaran keadaan seimbang</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengidentifikasi keluarga distribusi klasik yang muncul sebagai sebaran keadaan seimbang pada beberapa model kelahiran-mati penting: geometrik, Poisson, dan seragam diskret.</p>
  <details>
  <summary><h3>A. Sebaran geometrik pada model $M/M/1$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menunjukkan bahwa jumlah unit dalam sistem $M/M/1$ stabil mengikuti sebaran geometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\pi_n = (1-\rho)\rho^n$.</li>
    <li>peluang sistem sibuk.</li>
    <li>dan peluang ekor $P(X \ge m)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Untuk $\lambda_n = \lambda$, $\mu_n = \mu$ dengan $\rho = \lambda/\mu \lt 1$, keadaan stasioner mengikuti distribusi geometrik mulai dari $0$ dengan parameter sukses $1-\rho$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_n = (1-\rho)\rho^n$ untuk $n = 0, 1, 2, \dots$; peluang ekor $P(X \ge m) = \rho^m$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $\lambda = 2$/jam dan $\mu = 3$/jam ($\rho = 2/3 \approx 0{,}6667$), $\pi_0 = 0{,}3333$, $\pi_1 = 0{,}2222$, $\pi_2 = 0{,}1481$, dan $P(X \ge 3) = (2/3)^3 \approx 0{,}2963$. Latihan: hitung $P(X \ge 4)$ ketika $\lambda = 3$/jam dan $\mu = 4$/jam.</p>

  <h4>Batas Cakupan</h4>
<p>Berlaku hanya pada kapasitas tak terbatas dan $\rho \lt 1$.</p>

  <h4>Keterkaitan</h4>
<p>Digunakan langsung untuk menghitung rata-rata $L$ dan variansi di Bab 9.</p>

  <h4>Kesalahan umum</h4>
<p>Salah menulis $\pi_n = (1-\rho)\rho^{n-1}$ karena tertukar dengan versi geometrik yang dimulai dari $n=1$.</p>

  <p><strong>Catatan:</strong> Selalu uji $\pi_0 = 1-\rho$ sebagai jangkar agar pangkat $\rho^n$ tidak bergeser.</p>
  </details>

  <details>
  <summary><h3>B. Sebaran Poisson pada model $M/M/\infty$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menurunkan sebaran Poisson dengan parameter $a = \lambda/\mu$ ketika setiap unit langsung dilayani tanpa menunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju kelahiran $\lambda$.</li>
    <li>laju kematian $n\mu$.</li>
    <li>koefisien $c_n = a^n/n!$.</li>
    <li>dan deret eksponensial $e^a$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model $M/M/\infty$ memiliki pelayan tak terbatas sehingga tidak ada antrean, dan sebaran stasionernya selalu eksis untuk semua $a = \lambda/\mu \gt 0$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_n = e^{-a} \frac{a^n}{n!}$ untuk $n = 0, 1, 2, \dots$, dengan $E[X] = \mathrm{Var}(X) = a$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $a = 5$ ($\lambda = 10$/jam, $\mu = 2$/jam), $\pi_0 = e^{-5} \approx 0{,}0067$ dan $P(X \ge 8) \approx 0{,}1334$. Latihan: hitung $\pi_0$ dan $\pi_1$ saat $a = 3$.</p>

  <h4>Batas Cakupan</h4>
<p>Kapasitas tak terbatas hanyalah aproksimasi ketika kapasitas nyata sangat besar.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi pembanding penting bagi model Erlang-B ($M/M/K/K$) di Bab 8 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira $M/M/\infty$ membutuhkan syarat $\lambda \lt \mu$ untuk stabil.</p>

  <p><strong>Catatan:</strong> Karena laju kematian $n\mu$ tumbuh tanpa batas mengikuti $n$, sistem selalu mampu mengejar laju kedatangan berhingga berapa pun.</p>
  </details>

  <details>
  <summary><h3>C. Sebaran seragam diskret pada $M/M/1/K$ dengan $\rho = 1$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menghindari pembagian dengan nol saat menggunakan rumus deret geometri pada kasus $\lambda = \mu$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penanganan khusus $\rho = 1$, $c_n = 1$ untuk seluruh $n=0,\dots,K$.</li>
    <li>dan $\pi_n = 1/(K+1)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Ketika $\lambda = \mu$ pada kapasitas terbatas $K$, seluruh keadaan memiliki peluang seimbang yang sama besar (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk $\rho \ne 1$: $\pi_n = \frac{1-\rho}{1-\rho^{K+1}}\rho^n$. Untuk $\rho = 1$: $\pi_n = \frac{1}{K+1}$ dan $L = K/2$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/4$ dengan $\lambda = \mu = 3$/jam, setiap keadaan $0,1,2,3,4$ memiliki peluang $\pi_n = 1/5 = 0{,}2000$, $L = 2{,}0000$, dan $\mathrm{Var}(X) = 2{,}0000$. Latihan: hitung $\pi_n$ dan $L$ untuk $K=6$ saat $\rho=1$.</p>

  <h4>Batas Cakupan</h4>
<p>Untuk ruang tak terbatas, $\rho = 1$ bersifat null recurrent dan tidak memiliki sebaran stasioner.</p>

  <h4>Keterkaitan</h4>
<p>Terhubung dengan pengecekan kasus batas di Bab 8 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
<p>Memaksakan rumus $\frac{1-\rho}{1-\rho^{K+1}}$ saat $\rho = 1$ dan mendapat bentuk tak tentu $0/0$.</p>

  <p><strong>Catatan:</strong> Secara matematis limit $\rho \to 1$ dari rumus geometri terbatas tepat menghasilkan $1/(K+1)$.</p>
  </details>

  <details>
  <summary><h3>D. Sebaran Poisson terpotong pada model Erlang-B</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menurunkan distribusi jumlah slot terisi pada sistem $M/M/K/K$ tanpa ruang tunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang keadaan $\{0, \dots.</li>
    <li>K\}$.</li>
    <li>penolakan unit saat $n=K$.</li>
    <li>dan rumus peluang pemblokiran Erlang-B.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model Erlang-B adalah pemotongan distribusi Poisson pada $K$ keadaan dengan konstanta normalisasi jumlah parsial deret $e^a$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_n = \frac{a^n / n!}{\sum_{j=0}^{K} a^j / j!}$ untuk $n=0,\dots,K$, dengan peluang pemblokiran $B(K,a) = \pi_K$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: area parkir dengan $K=8$ slot, $\lambda = 12$/jam, $\mu = 2$/jam ($a = 6$) memiliki $\pi_8 \approx 0{,}1219$ dan $E[X] \approx 5{,}2687$. Latihan: bandingkan penurunan peluang pemblokiran saat slot ditambah menjadi $K=10$ ($\pi_{10} \approx 0{,}0431$).</p>

  <h4>Batas Cakupan</h4>
<p>Hanya berlaku bila pelanggan yang mendapati sistem penuh langsung pergi tanpa menunggu.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi model utama kajian kasus area parkir di Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Menggunakan rumus $\pi_8$ dari Poisson tak terpotong tanpa membagi dengan jumlah parsial hingga $K=8$.</p>

  <p><strong>Catatan:</strong> Peluang pemblokiran sangat sensitif terhadap penambahan beberapa slot ketika $a$ mendekati $K$.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan bentuk ekor dan keruntuhan peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menilai secara kualitatif seberapa cepat peluang keadaan tinggi mengecil pada model berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan ekor geometrik ($\rho^n$) versus ekor Poisson ($a^n/n!$).</li>
    <li>serta implikasi kapasitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pertumbuhan faktorial $n!$ pada penyebut membuat ekor Poisson meluruh jauh lebih cepat daripada ekor geometrik (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk dua sistem dengan rata-rata sama $L = a = 5$: pada $M/M/1$ ($\rho = 5/6$), $\pi_0 = 0{,}1667$ dan ekor sangat tebal; pada $M/M/\infty$, $\pi_0 = 0{,}0067$ dan ekor cepat mendekati nol.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan rata-rata $5$ unit di sistem, peluang ada minimal $8$ unit adalah $0{,}1334$ pada $M/M/\infty$, sedangkan pada $M/M/1$ ($\rho=5/6$) mencapai $(5/6)^8 \approx 0{,}2326$. Latihan: bandingkan variansi kedua model tersebut ($5$ versus $30$).</p>

  <h4>Batas Cakupan</h4>
<p>Analisis asimtotik deviasi besar (large deviations) berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
<p>Membantu pemilihan model saat merancang kapasitas pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
<p>Menganggap dua sistem dengan nilai harapan sama memiliki risiko kepenuhan yang sama.</p>

  <p><strong>Catatan:</strong> Variansi dan ekor sebaran menentukan kebutuhan ruang penyangga (buffer) secara nyata.</p>
  </details>

<p><strong>Catatan:</strong> Mengenali pola geometrik, Poisson, dan seragam menghemat waktu hitung dan mencegah kesalahan normalisasi.</p>
</details>

<details>
<summary><h2>Bab 6: Proses kelahiran murni</h2></summary>
<p><em>Konteks bab:</em> Bab ini mengkaji kasus khusus $\mu_n = 0$ untuk seluruh $n$, sehingga ukuran populasi hanya dapat bertambah dan tidak pernah menyusut. Fokus utamanya adalah proses Yule (kelahiran linear).</p>
  <details>
  <summary><h3>A. Ciri proses dengan laju kematian nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memahami dinamika populasi monoton tak turun dan ketiadaan sebaran stasioner non-degenerat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $\mu_n = 0$.</li>
    <li>perbandingan kelahiran konstan (Poisson) dengan kelahiran proporsional (Yule).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Proses kelahiran murni adalah proses kelahiran-mati dengan $\mu_n = 0$ untuk setiap $n \ge 0$ sehingga lintasan sampel $X(t)$ selalu tak turun (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Peluang tidak ada kelahiran selama selang $t$ dari keadaan awal $i$ adalah $P(X(t)=i \mid X(0)=i) = e^{-\lambda_i t}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $\lambda_n = \lambda$ konstan dan $X(0)=0$, diperoleh proses Poisson $X(t) \sim \mathrm{Poisson}(\lambda t)$. Jika $\lambda_n = n\lambda$, setiap individu membelah diri mandiri dengan laju $\lambda$. Latihan: tentukan peluang tidak ada kelahiran dalam $t=2$ jika $i=3$ dan $\lambda=0{,}2$.</p>

  <h4>Batas Cakupan</h4>
<p>Proses Poisson umum dengan sifat penggabungan/pemecahan dibahas mendalam di Buku 26.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi pasangan simetris dari proses kematian murni di Bab 7.</p>

  <h4>Kesalahan umum</h4>
<p>Mencari sebaran keadaan seimbang untuk proses kelahiran murni padahal $X(t) \to \infty$ seiring $t \to \infty$.</p>

  <p><strong>Catatan:</strong> Karena semua aliran bergerak satu arah ke kanan, keseimbangan tak mungkin terbentuk.</p>
  </details>

  <details>
  <summary><h3>B. Proses Yule dan distribusi binomial negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menurunkan rata-rata, variansi, dan sebaran tepat proses kelahiran linear Yule.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju $\lambda_n = n\lambda$.</li>
    <li>keadaan awal $X(0)=i$.</li>
    <li>rumus $E[X(t)]$ dan $\mathrm{Var}(X(t))$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada proses Yule dengan $X(0)=i$ dan laju per individu $\lambda$, jumlah populasi pada waktu $t$ mengikuti distribusi binomial negatif dengan parameter $(i, e^{-\lambda t})$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$P(X(t)=n \mid X(0)=i) = \binom{n-1}{i-1} e^{-i\lambda t} (1 - e^{-\lambda t})^{n-i}$ untuk $n \ge i$. Nilai harapan: $E[X(t)] = i e^{\lambda t}$, variansi: $\mathrm{Var}(X(t)) = i e^{\lambda t}(e^{\lambda t} - 1)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $i=2, \lambda=0{,}3, t=5$, diperoleh $E[X(5)] = 2e^{1{,}5} \approx 8{,}9634$, $\mathrm{Var}(X(5)) \approx 31{,}2077$, dan $P(X(5)=2) = e^{-3} \approx 0{,}0498$. Latihan: hitung $E[X(2)]$ dan $\mathrm{Var}(X(2))$ untuk $i=1, \lambda=0{,}5$.</p>

  <h4>Batas Cakupan</h4>
<p>Mengasumsikan sumber daya tak terbatas tanpa kematian atau batas kapasitas.</p>

  <h4>Keterkaitan</h4>
<p>Digunakan dalam latihan kelahiran murni di Bab 13.</p>

  <h4>Kesalahan umum</h4>
<p>Salah mengira variansi tumbuh sama cepat dengan rata-rata; sebenarnya variansi tumbuh eksponensial dua kali lebih cepat ($e^{2\lambda t}$).</p>

  <p><strong>Catatan:</strong> Simpangan baku relatif makin membesar seiring waktu pada koloni kecil.</p>
  </details>

  <details>
  <summary><h3>C. Waktu antar-kelahiran yang makin rapat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menjelaskan secara intuitif percepatan pertumbuhan eksponensial melalui penyusutan waktu tunggu $1/(n\lambda)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan waktu tunggu eksponensial bebas $T_i.</li>
    <li>T_{i+1}, \dots$ dan waktu mencapai ukuran $N$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Waktu untuk bertambah dari $n$ menjadi $n+1$ individu berdistribusi $\mathrm{Eks}(n\lambda)$ yang makin singkat saat $n$ membesar (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Rata-rata waktu untuk tumbuh dari $i$ ke $N$ individu adalah $E[T_{i \to N}] = \sum_{n=i}^{N-1} \frac{1}{n\lambda}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $i=1$ dan $\lambda = 0{,}5$/jam, waktu menuju $2$ adalah $2$ jam, dari $2$ ke $3$ adalah $1$ jam, dan dari $3$ ke $4$ hanya $2/3$ jam; total rata-rata menuju $4$ individu adalah $2 + 1 + 0{,}6667 = 3{,}6667$ jam. Latihan: hitung rata-rata waktu tumbuh dari $1$ ke $5$ individu.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup proses kelahiran eksplosif dengan $\lambda_n = n^2 \lambda$.</p>

  <h4>Keterkaitan</h4>
<p>Terhubung dengan waktu kepunahan kematian murni yang memakai penjumlahan harmonik serupa di Bab 7.</p>

  <h4>Kesalahan umum</h4>
<p>Menghitung rata-rata waktu dari $1$ ke $N$ dengan rumus $(N-1)/\lambda$ yang hanya berlaku untuk proses Poisson.</p>

  <p><strong>Catatan:</strong> Deret harmonik $\sum 1/n$ tumbuh logaritmik sehingga populasi berlipat ganda dalam interval waktu rata-rata yang hampir tetap.</p>
  </details>

  <details>
  <summary><h3>D. Kelahiran murni dengan imigrasi konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menambahkan suku imigrasi $\alpha$ sehingga populasi tetap dapat bangkit dari keadaan nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk laju $\lambda_n = n\lambda + \alpha$ dengan $\alpha \gt 0$.</li>
    <li>pengaruh terhadap keadaan $n=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Penambahan imigrasi membuat $\lambda_0 = \alpha \gt 0$, sehingga keadaan $0$ tidak lagi menyerap (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Nilai harapan memenuhi persamaan diferensial $m'(t) = \lambda m(t) + \alpha$ dengan solusi $m(t) = i e^{\lambda t} + \frac{\alpha}{\lambda}(e^{\lambda t}-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jika $i=0, \lambda=0{,}5, \alpha=1$, pada $t=2$ diperoleh $m(2) = 0 + 2(e^1 - 1) \approx 3{,}4366$. Latihan: cek bahwa saat $\alpha \to 0$, rumus tereduksi ke proses Yule murni.</p>

  <h4>Batas Cakupan</h4>
<p>Fokus pada ekspektasi; penurunan fungsi pembangkit probabilitas lengkap tidak dimasukkan.</p>

  <h4>Keterkaitan</h4>
<p>Memperluas cakupan pemodelan populasi sederhana tanpa keluar dari batas buku.</p>

  <h4>Kesalahan umum</h4>
<p>Lupa membagi suku $\alpha$ dengan $\lambda$ dalam solusi $m(t)$.</p>

  <p><strong>Catatan:</strong> Uji dimensional: $\alpha$ bersatuan individu/waktu dan $\lambda$ bersatuan $1$/waktu, sehingga $\alpha/\lambda$ bersatuan individu.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membedakan pertumbuhan Poisson dan Yule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih pembaca mengenali apakah data pertumbuhan berasal dari sumber eksternal konstan atau reproduksi internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan pola $\lambda_n = \lambda$ versus $\lambda_n = n\lambda$ melalui rata-rata dan rasio variansi terhadap rata-rata.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Indeks dispersi $D(t) = \mathrm{Var}(X(t)) / E[X(t)]$ membedakan Poisson ($D=1$) dari Yule ($D = e^{\lambda t} \gt 1$) (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pada Poisson: $D(t) = 1$. Pada Yule: $D(t) = e^{\lambda t}$ (selalu overdispersed untuk $t \gt 0$).</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada Yule dengan $i=3, \lambda=0{,}2, t=4$, $E = 6{,}6766$ dan $\mathrm{Var} = 8{,}1825$, sehingga $D = 8{,}1825/6{,}6766 \approx 1{,}2255 \gt 1$. Latihan: identifikasi jenis proses bila setelah $t=4$ tercatat $E=5{,}0$ dan $\mathrm{Var}=5{,}0$.</p>

  <h4>Batas Cakupan</h4>
<p>Hanya bersifat diagnostik konseptual; uji hipotesis formal dibahas di Statistika.</p>

  <h4>Keterkaitan</h4>
<p>Menyiapkan latihan terpadu pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
<p>Menggunakan rata-rata saja untuk membedakan model tanpa memeriksa variansi.</p>

  <p><strong>Catatan:</strong> Overdispersi adalah sidik jari statistik paling jelas dari efek penggandaan diri.</p>
  </details>

<p><strong>Catatan:</strong> Proses kelahiran murni menjadi batu loncatan penting sebelum menggabungkan kelahiran dan kematian secara bersamaan.</p>
</details>

<details>
<summary><h2>Bab 7: Proses kematian murni</h2></summary>
<p><em>Konteks bab:</em> Bab ini membahas proses kelahiran-mati dengan $\lambda_n = 0$ untuk seluruh $n$. Jumlah individu hanya berkurang satu per satu hingga akhirnya mencapai keadaan menyerap nol (kepunahan).</p>
  <details>
  <summary><h3>A. Ciri proses dengan laju kelahiran nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memahami dinamika penyusutan populasi hingga punah pasti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $\lambda_n = 0$.</li>
    <li>keadaan awal $X(0)=N$.</li>
    <li>dan sifat menyerap pada simpul $n=0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Proses kematian murni memiliki $\lambda_n = 0$ untuk semua $n$, sehingga $X(t)$ merupakan lintasan tangga turun dari $N$ menuju $0$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap $n \ge 1$, waktu tinggal sebelum berkurang satu adalah $\mathrm{Eks}(\mu_n)$, dan sebaran stasioner jangka panjangnya degenerat: $\pi_0 = 1$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: $N=10$ lampu masing-masing berumur eksponensial dengan laju rusak $\mu = 0{,}2$/tahun; tidak ada penggantian lampu yang mati. Latihan: tuliskan laju $\mu_{10}, \mu_9, \dots, \mu_1$ untuk model tersebut.</p>

  <h4>Batas Cakupan</h4>
<p>Penggantian atau perbaikan komponen dibahas dalam model kelahiran-mati berbatas di Bab 8.</p>

  <h4>Keterkaitan</h4>
<p>Merupakan kebalikan arah dari proses kelahiran murni di Bab 6.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira populasi berkeadaan $\mu_n = \mu$ konstan dan $\mu_n = n\mu$ linear memiliki waktu kepunahan yang sama.</p>

  <p><strong>Catatan:</strong> Pada kematian linear, laju total menyusut seiring berkurangnya anggota yang tersisa.</p>
  </details>

  <details>
  <summary><h3>B. Kematian linear dan distribusi binomial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menurunkan distribusi pasti jumlah individu bertahan hidup pada waktu $t$ ketika $\mu_n = n\mu$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Probabilitas bertahan $p(t) = e^{-\mu t}$.</li>
    <li>rata-rata.</li>
    <li>variansi.</li>
    <li>dan peluang kepunahan pada waktu $t$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Jika $N$ individu independen masing-masing mati dengan laju $\mu$, maka jumlah yang bertahan hidup $X(t)$ berdistribusi $\mathrm{Bin}(N, e^{-\mu t})$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$P(X(t)=k) = \binom{N}{k} p^k (1-p)^{N-k}$ dengan $p = e^{-\mu t}$. Maka $E[X(t)] = N e^{-\mu t}$, $\mathrm{Var}(X(t)) = N p(1-p)$, dan $P(\text{punah pada } t) = (1-p)^N$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $N=10, \mu=0{,}2, t=3$, diperoleh $p = e^{-0{,}6} \approx 0{,}5488$, $E[X(3)] \approx 5{,}4881$, $\mathrm{Var}(X(3)) \approx 2{,}4762$, dan $P(X(3)=0) \approx 0{,}0003$. Latihan: hitung hasil yang sama untuk $N=8, \mu=0{,}5, t=2$.</p>

  <h4>Batas Cakupan</h4>
<p>Mengasumsikan laju kematian identik dan saling bebas antar-individu.</p>

  <h4>Keterkaitan</h4>
<p>Melengkapi distribusi binomial negatif proses Yule di Bab 6.B.</p>

  <h4>Kesalahan umum</h4>
<p>Memasukkan $p = 1 - e^{-\mu t}$ (peluang mati) sebagai parameter bertahan di rumus $E[X(t)] = Np$.</p>

  <p><strong>Catatan:</strong> Cek cepat: saat $t=0$, $p = e^0 = 1$ sehingga seluruh $N$ individu masih hidup.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung rata-rata waktu menuju kepunahan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menjumlahkan rata-rata waktu antar-kematian untuk memperoleh ekspektasi waktu habis total $E[T_0]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi $T_0 = T_N + T_{N-1} + \cdots + T_1$ dan penjumlahan harmonik $\sum 1/(k\mu)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Waktu kepunahan total $T_0$ adalah jumlah $N$ peubah acak eksponensial independen dengan laju berturut-turut $N\mu, (N-1)\mu, \dots, \mu$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$E[T_0] = \sum_{k=1}^{N} \frac{1}{k\mu} = \frac{H_N}{\mu}$ dan $\mathrm{Var}(T_0) = \sum_{k=1}^{N} \frac{1}{(k\mu)^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $N=10, \mu=0{,}2$, diperoleh $E[T_0] \approx 14{,}6448$. Untuk $N=8, \mu=0{,}5$, $E[T_0] \approx 5{,}4357$. Untuk $N=12, \mu=0{,}25$, $E[T_0] \approx 12{,}4128$. Latihan: hitung $E[T_0]$ jika $N=4$ dan $\mu=1$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak berlaku jika individu saling menularkan kerusakan (kematian berkorelasi).</p>

  <h4>Keterkaitan</h4>
<p>Berhubungan dengan sifat deret harmonik pada Bab 6.C.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira waktu rata-rata kepunahan adalah $1/\mu$ atau $N/\mu$.</p>

  <p><strong>Catatan:</strong> Individu terakhir ($k=1$) sendirian menyumbang waktu rata-rata $1/\mu$, terbesar di antara seluruh tahap.</p>
  </details>

  <details>
  <summary><h3>D. Kematian konstan versus kematian linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membandingkan penurunan jumlah layanan pada satu loket penutup ($\mu_n = \mu$) versus pengurangan bebas ($\mu_n = n\mu$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih waktu tunggu total $N/\mu$ dibanding $H_N/\mu$ dan sebaran sisa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada kematian konstan, waktu kepunahan mengikuti distribusi Erlang$(N, \mu)$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk $\mu_n = \mu$: $E[T_0] = N/\mu$ dan $\mathrm{Var}(T_0) = N/\mu^2$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $N=10$ dan $\mu=0{,}2$, kematian konstan memerlukan rata-rata $50$ satuan waktu, sedangkan kematian linear hanya $14{,}6448$ satuan waktu. Latihan: bandingkan $N/\mu$ dan $H_N/\mu$ saat $N=3$.</p>

  <h4>Batas Cakupan</h4>
<p>Hanya membandingkan dua profil laju dasar.</p>

  <h4>Keterkaitan</h4>
<p>Membantu mengenali perbedaan antara pemrosesan seri dan paralel.</p>

  <h4>Kesalahan umum</h4>
<p>Menukar rumus Erlang dengan rumus binomial ketika laju kematian tetap.</p>

  <p><strong>Catatan:</strong> Makin besar $N$, makin lebar jurang perbedaan antara $N/\mu$ dan $H_N/\mu$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan merumuskan model penyusutan bertahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih analisis model kerusakan komponen tanpa penggantian maupun pengurasan antrean setelah jam tutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi laju $k\mu$ atau $\mu$ dari skenario praktis dan penentuan $P(X(t)=0)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Setiap skenario penyusutan dapat dianalisis dengan menetapkan pasangan $(\lambda_n=0, \mu_n)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Langkah: (1) tentukan $N$ awal; (2) cek apakah unit keluar sendiri-sendiri ($n\mu$) atau lewat 1 pintu ($\mu$); (3) hitung $p=e^{-\mu t}$ atau $E[T_0]$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: apotek menutup pintu dengan $5$ pasien masih mengantre di depan $1$ loket ($\mu = 12$/jam); rata-rata waktu sampai apotek benar-benar kosong adalah $5/12$ jam ($25$ menit). Latihan: bagaimana jika ada $2$ loket terbuka?</p>

  <h4>Batas Cakupan</h4>
<p>Belum menyertakan kedatangan tambahan setelah pintu ditutup.</p>

  <h4>Keterkaitan</h4>
<p>Terhubung dengan manajemen operasional penutupan layanan pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
<p>Lupa bahwa ketika $2$ loket melayani $1$ pasien terakhir, laju turun menjadi $1\mu$ bukan $2\mu$.</p>

  <p><strong>Catatan:</strong> Periksa transisi terakhir $n=1 \to 0$ secara cermat.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran peluang punah dan waktu sisa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengecek konsistensi antara peluang punah $P(X(t)=0)$ dan rata-rata waktu punah $E[T_0]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji monotonisitas terhadap $N$, $\mu$.</li>
    <li>dan $t$.</li>
    <li>hubungan $P(T_0 \le t) = P(X(t)=0)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Peristiwa kepunahan sebelum waktu $t$ ekuivalen dengan $X(t)=0$ karena keadaan $0$ menyerap (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk kematian linear: $P(T_0 \le t) = (1 - e^{-\mu t})^N$. Selalu berlaku $0 \le P(T_0 \le t) \le 1$ dan meningkat menuju $1$ saat $t \to \infty$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $N=12, \mu=0{,}25, t=4$, $E[T_0] \approx 12{,}4128$ dan $P(T_0 \le 4) \approx 0{,}0041$, sangat wajar karena $t=4$ jauh di bawah rata-rata $12{,}41$. Latihan: cek kewajaran jika $t=20$ pada kasus yang sama.</p>

  <h4>Batas Cakupan</h4>
<p>Evaluasi median waktu kepunahan dilakukan dengan menyelesaikan $(1-e^{-\mu t})^N = 0{,}5$.</p>

  <h4>Keterkaitan</h4>
<p>Melengkapi audit kewajaran yang dibahas ulang di Bab 16.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira $P(T_0 \le E[T_0])$ selalu tepat sama dengan $0{,}5$; sebaran waktu kepunahan miring ke kanan.</p>

  <p><strong>Catatan:</strong> Kemiringan kanan membuat median selalu lebih kecil daripada nilai harapan $E[T_0]$.</p>
  </details>

<p><strong>Catatan:</strong> Proses kematian murni mengasah pemahaman kita tentang sifat menyerap dan waktu tunggu seri eksponensial.</p>
</details>

<details>
<summary><h2>Bab 8: Kelahiran-mati dengan batas keadaan</h2></summary>
<p><em>Konteks bab:</em> Hampir seluruh sistem nyata memiliki kapasitas terbatas $K$. Bab ini mengkaji proses kelahiran-mati pada ruang $\{0, 1, \dots, K\}$ termasuk $M/M/1/K$, $M/M/c/K$, dan model perbaikan mesin terbatas.</p>
  <details>
  <summary><h3>A. Dampak kapasitas maksimum $K$ pada laju kelahiran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memahami mengapa $\lambda_K = 0$ menjamin keberadaan sebaran keadaan seimbang bahkan ketika $\lambda \ge \mu$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemotongan ruang keadaan pada $K$.</li>
    <li>stabilitas otomatis untuk setiap rasio $\rho \gt 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada kapasitas terbatas $K$, proses selalu memiliki sebaran stasioner unik selama $\lambda_n \gt 0$ ($n \lt K$) dan $\mu_n \gt 0$ ($n \ge 1$) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_n = c_n / \sum_{j=0}^{K} c_j$ untuk $n = 0, \dots, K$, dengan $\lambda_K = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/4$ dengan $\lambda = 4$/jam dan $\mu = 3$/jam ($\rho = 4/3 \gt 1$), proses tetap stabil dengan $\pi = [0{,}1037, 0{,}1383, 0{,}1844, 0{,}2458, 0{,}3278]$ dan $L \approx 2{,}5557$. Latihan: bandingkan dengan $\lambda = 2, \mu = 3, K=4$ ($\pi_4 = 0{,}0758$).</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas biaya kehilangan pelanggan akibat ruang penuh.</p>

  <h4>Keterkaitan</h4>
<p>Memperluas rumus geometrik Bab 5 ke kasus berbatas.</p>

  <h4>Kesalahan umum</h4>
<p>Menolak menghitung $M/M/1/K$ ketika $\rho \ge 1$ dengan alasan sistem tidak stabil.</p>

  <p><strong>Catatan:</strong> Kapasitas terbatas selalu memaksa massa peluang menumpuk di dekat $K$ alih-alih melarikan diri ke tak hingga.</p>
  </details>

  <details>
  <summary><h3>B. Model satu pelayan berbatas $M/M/1/K$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menghitung seluruh probabilitas keadaan, peluang penolakan, dan laju masuk efektif pada $M/M/1/K$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus tertutup untuk $\rho \ne 1$ dan $\rho = 1$.</li>
    <li>perhitungan $L$ dan $W$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada $M/M/1/K$, unit yang datang saat sistem berisi $K$ unit ditolak (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Jika $\rho \ne 1$, $\pi_0 = \frac{1-\rho}{1-\rho^{K+1}}$ dan $\pi_n = \pi_0 \rho^n$. Laju masuk efektif $\lambda_{\mathrm{eff}} = \lambda(1-\pi_K)$ dan $W = L / \lambda_{\mathrm{eff}}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $\lambda=5, \mu=4, K=6$ ($\rho=1{,}25$), $\pi_0 \approx 0{,}0663$, $\pi_6 \approx 0{,}2531$, $L \approx 3{,}8576$, $\lambda_{\mathrm{eff}} \approx 3{,}7346$, dan $W \approx 1{,}0329$. Latihan: ulangi perhitungan untuk $\lambda=2, \mu=3, K=4$ ($L \approx 1{,}2417, W \approx 0{,}6718$).</p>

  <h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk satu pelayan tunggal.</p>

  <h4>Keterkaitan</h4>
<p>Digunakan sebagai pembanding bagi model banyak pelayan di Subbab C.</p>

  <h4>Kesalahan umum</h4>
<p>Menghitung $W$ memakai $\lambda$ mentah sehingga melanggar hukum Little.</p>

  <p><strong>Catatan:</strong> Periksa bahwa $\lambda_{\mathrm{eff}}$ juga tepat sama dengan $\mu(1-\pi_0)$.</p>
  </details>

  <details>
  <summary><h3>C. Model banyak pelayan berbatas $M/M/c/K$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menerapkan rumus produk $c_n$ pada sistem dengan $c$ pelayan paralel dan kapasitas total $K \ge c$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi laju kematian $\mu_n = n\mu$ ($n \le c$) ke $\mu_n = c\mu$ ($c \lt n \le K$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model $M/M/c/K$ memodelkan fasilitas seperti klinik dengan $c$ dokter dan ruang tunggu berkapasitas $K-c$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$c_n = \frac{a^n}{n!}$ untuk $n \le c$, dan $c_n = \frac{a^c}{c!} \left(\frac{a}{c}\right)^{n-c}$ untuk $c \lt n \le K$, dengan $a = \lambda/\mu$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: klinik dengan $\lambda=6$/jam, $\mu=4$/jam, $c=2$ dokter, dan $K=5$ pasien memiliki $\pi \approx [0{,}1793, 0{,}2690, 0{,}2018, 0{,}1513, 0{,}1135, 0{,}0851]$, $E[X] \approx 2{,}0060$, $\lambda_{\mathrm{eff}} \approx 5{,}4893$, dan $W \approx 0{,}3654$ jam. Latihan: cek rasio $\pi_3/\pi_2 = 6/8 = 0{,}75$.</p>

  <h4>Batas Cakupan</h4>
<p>Seluruh dokter diasumsikan memiliki laju pelayanan identik.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi tulang punggung soal cerita ruang tunggu pasien di Bab 15.</p>

  <h4>Kesalahan umum</h4>
<p>Tetap memakai rumus $a^n/n!$ pada $n \gt c$.</p>

  <p><strong>Catatan:</strong> Begitu $n$ melampaui $c$, penyebut berhenti bertambah faktorial dan berubah menjadi faktor konstan $c$.</p>
  </details>

  <details>
  <summary><h3>D. Model perbaikan mesin terbatas ($N$ mesin, $c$ teknisi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memodelkan populasi sumber terbatas di mana laju kelahiran menurun saat makin banyak mesin rusak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $X(t)$ = banyak mesin rusak, $\lambda_n = (N-n)\lambda$.</li>
    <li>dan $\mu_n = \min(n,c)\mu$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model perbaikan mesin adalah proses kelahiran-mati terbatas dengan laju kelahiran menurun linier menuju nol di $n=N$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Rata-rata mesin beroperasi adalah $E[N - X] = N - E[X]$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: dengan $N=3$ mesin, $c=1$ teknisi, $\lambda=1$/jam per mesin, dan $\mu=3$/jam, diperoleh $\pi \approx [0{,}3462, 0{,}3462, 0{,}2308, 0{,}0769]$, rata-rata mesin rusak $E[X] \approx 1{,}0385$, dan rata-rata mesin aktif $1{,}9615$. Latihan: verifikasi bahwa $\pi_1/\pi_0 = 3/3 = 1$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup kerusakan total yang memerlukan penggantian unit permanen.</p>

  <h4>Keterkaitan</h4>
<p>Menunjukkan bahwa proses kelahiran-mati tidak selalu berupa kedatangan pelanggan dari luar.</p>

  <h4>Kesalahan umum</h4>
<p>Menetapkan $\lambda_n = N\lambda$ konstan padahal mesin yang sudah rusak tidak bisa rusak lagi.</p>

  <p><strong>Catatan:</strong> Definisi yang bersih atas apa yang dihitung oleh $X(t)$ (rusak vs beroperasi) mencegah kebingungan arah laju.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sensitivitas terhadap batas kapasitas $K$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menilai pengaruh penambahan satu atau dua kapasitas terhadap peluang penuh $\pi_K$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $\pi_K$ ketika $K$ diperbesar pada laju yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada sistem dengan beban sedang hingga berat, memperbesar $K$ secara bertahap menurunkan peluang pemblokiran $\pi_K$ sekaligus sedikit menaikkan $E[X]$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk model parkir $a=6$: menaikkan $K$ dari $8$ ke $10$ menurunkan $\pi_K$ dari $0{,}1219$ menjadi $0{,}0431$, sementara $E[X]$ naik dari $5{,}2687$ menjadi $5{,}7411$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/K$ ($\lambda=2, \mu=3$), $\pi_4 = 0{,}0758$; pada batas $K \to \infty$, $\pi_K \to 0$ dan $L \to 2{,}0000$. Latihan: simulasikan secara kualitatif apa yang terjadi pada $P_{\text{penuh}}$ jika $K$ ditambah saat $\rho = 1{,}25$.</p>

  <h4>Batas Cakupan</h4>
<p>Analisis biaya-manfaat finansial berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
<p>Berlanjut ke perencanaan kapasitas di Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira menaikkan kapasitas $K$ pada sistem kelebihan beban ($\rho \gt 1$) akan melenyapkan antrean; yang terjadi antrean justru makin panjang.</p>

  <p><strong>Catatan:</strong> Saat $\rho \gt 1$, memperbesar ruang tunggu hanya menampung lebih banyak antrean tanpa mempercepat pelayanan.</p>
  </details>

<p><strong>Catatan:</strong> Kapasitas terbatas $K$ membuat model jauh lebih realistis untuk hampir seluruh sistem layanan fisik.</p>
</details>

<details>
<summary><h2>Bab 9: Harapan jumlah pada keadaan seimbang</h2></summary>
<p><em>Konteks bab:</em> Setelah sebaran stasioner $\pi_n$ ditemukan, langkah praktis berikutnya adalah meringkasnya ke dalam nilai harapan $L = E[X]$, variansi $\mathrm{Var}(X)$, serta rata-rata waktu di sistem $W$ melalui hukum Little.</p>
  <details>
  <summary><h3>A. Menghitung nilai harapan $L = E[X]$ dari tabel $\pi_n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menghitung rata-rata jumlah unit dalam sistem secara tepat baik dari definisi jumlah maupun rumus tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $L = \sum n \pi_n$.</li>
    <li>bentuk tertutup $M/M/1$ $L = \rho/(1-\rho)$.</li>
    <li>serta rata-rata pada model terbatas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Nilai harapan keadaan seimbang $L = E[X] = \sum_{n \in S} n \pi_n$ menyatakan rata-rata jangka panjang cacah unit di dalam sistem (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pada $M/M/1$: $L = \frac{\rho}{1-\rho}$. Pada kapasitas terbatas $K$: hitung langsung $L = \sum_{n=0}^{K} n \pi_n$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1$ dengan $\lambda=3, \mu=4$ ($\rho=0{,}75$), $L = 0{,}75/0{,}25 = 3{,}0000$. Pada 4 keadaan linear ($\pi \approx [0{,}2105, 0{,}3158, 0{,}3158, 0{,}1579]$), $L \approx 1{,}4211$. Latihan: hitung $L$ untuk $M/M/1$ dengan $\lambda=4, \mu=5$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak menguraikan pemisahan antrean $L_q$ secara rinci untuk jaringan kompleks.</p>

  <h4>Keterkaitan</h4>
<p>Melanjutkan hasil $\pi_n$ dari Bab 4, 5, dan 8.</p>

  <h4>Kesalahan umum</h4>
<p>Membagi rata-rata hanya dengan $K$ (seolah-olah semua keadaan berpeluang sama) padahal $\pi_n$ tidak seragam.</p>

  <p><strong>Catatan:</strong> Periksa bahwa nilai $L$ selalu berada di antara $0$ dan $K$ pada model berbatas.</p>
  </details>

  <details>
  <summary><h3>B. Variansi dan sebaran sekitar rata-rata mantap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengukur seberapa besar fluktuasi jumlah unit di sekitar rata-rata $L$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $E[X^2] = \sum n^2 \pi_n$, $\mathrm{Var}(X) = E[X^2] - L^2$.</li>
    <li>dan rumus tertutup $M/M/1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Variansi keadaan seimbang menunjukkan besarnya gejolak beban sistem dari waktu ke waktu (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pada $M/M/1$: $\mathrm{Var}(X) = \frac{\rho}{(1-\rho)^2}$. Pada $M/M/\infty$: $\mathrm{Var}(X) = a = E[X]$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1$ dengan $\rho=0{,}8$, $L = 4{,}0000$ dan $\mathrm{Var}(X) = 0{,}8/0{,}04 = 20{,}0000$ (simpangan baku $\approx 4{,}47$). Pada klinik ($c=2, K=5$), $L \approx 2{,}0060$ dan $\mathrm{Var}(X) \approx 2{,}3576$. Latihan: hitung simpangan baku untuk $M/M/1$ dengan $\rho = 2/3$ ($\mathrm{Var} = 6$).</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas momen tingkat tinggi seperti kemencengan dan kurtosis.</p>

  <h4>Keterkaitan</h4>
<p>Menghubungkan ukuran ekor Bab 5.E dengan desain kapasitas Bab 17.</p>

  <h4>Kesalahan umum</h4>
<p>Menghitung $\mathrm{Var}(X) = \sum (n-L)^2$ tanpa mengalikan masing-masing kuadrat selisih dengan $\pi_n$.</p>

  <p><strong>Catatan:</strong> Selalu pastikan $\mathrm{Var}(X) \ge 0$ sebagai uji aritmatika paling dasar.</p>
  </details>

  <details>
  <summary><h3>C. Menghubungkan $L$, $\lambda_{\mathrm{eff}}$, dan $W$ lewat hukum Little</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengubah ukuran jumlah unit $L$ menjadi rata-rata waktu tunggu total $W$ di sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Little $L = \lambda_{\mathrm{eff}} W$.</li>
    <li>penyesuaian untuk sistem berkapasitas terbatas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Hukum Little menyatakan hubungan universal $L = \lambda_{\mathrm{eff}} W$ untuk sistem stabil dalam jangka panjang (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$W = L / \lambda_{\mathrm{eff}}$, dengan $\lambda_{\mathrm{eff}} = \lambda(1-\pi_K)$ pada kapasitas terbatas dan $\lambda_{\mathrm{eff}} = \lambda$ pada kapasitas tak terbatas.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1$ dengan $\lambda=3, \mu=4$, $L=3$ sehingga $W = 3/3 = 1$ jam. Pada klinik ($\lambda=6, \pi_5=0{,}0851$), $\lambda_{\mathrm{eff}} = 5{,}4893$ dan $W = 2{,}0060/5{,}4893 \approx 0{,}3654$ jam ($21{,}9$ menit). Latihan: hitung $W$ untuk $M/M/1$ dengan $\lambda=0{,}8, \mu=1{,}0$ ($W = 5$).</p>

  <h4>Batas Cakupan</h4>
<p>Buku ini tidak membuktikan hukum Little secara teori ukuran.</p>

  <h4>Keterkaitan</h4>
<p>Diterapkan secara luas di Bab 15, Bab 16, dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Lupa menyamakan satuan waktu antara $\lambda_{\mathrm{eff}}$ (per jam) dan $W$ (jam).</p>

  <p><strong>Catatan:</strong> Hasil $W$ dalam jam mudah dikonversi menjadi menit dengan mengalikan $60$.</p>
  </details>

  <details>
  <summary><h3>D. Perilaku lonjakan $L$ saat rasio trafik mendekati satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memahami ledakan non-linear jumlah unit dan waktu tunggu ketika sistem hampir penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis sensitivitas $\rho = 0{,}5 \to 0{,}75 \to 0{,}8 \to 0{,}9$ pada $M/M/1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Penyebut $(1-\rho)$ menyebabkan $L$ dan $W$ tumbuh tak terbatas secara hiperbolik saat $\rho \to 1^-$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Ketika $\rho$ naik dari $0{,}6667$ ke $0{,}8000$, $L = \rho/(1-\rho)$ melonjak dua kali lipat dari $2{,}0000$ menjadi $4{,}0000$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $\mu=5$/jam, menaikkan kedatangan dari $\lambda=4$/jam ($\rho=0{,}8$, $L=4$, $W=1$ jam) menjadi $\lambda=4{,}5$/jam ($\rho=0{,}9$) melonjakkan $L$ ke $9$ dan $W$ ke $2$ jam. Latihan: hitung $L$ jika $\rho = 0{,}95$.</p>

  <h4>Batas Cakupan</h4>
<p>Fokus pada perilaku kualitatif mendekati batas stabilitas.</p>

  <h4>Keterkaitan</h4>
<p>Sangat relevan bagi pengambilan keputusan kapasitas pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira kenaikan kedatangan sebesar $10\%$ hanya akan menaikkan rata-rata antrean sebesar $10\%$.</p>

  <p><strong>Catatan:</strong> Sisakan ruang penyangga kapasitas agar rasio trafik harian tidak terus berada di atas $0{,}8$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung metrik ringkas sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih rantai penuh dari $\pi_n$ ke $L$, $\mathrm{Var}(X)$, $\lambda_{\mathrm{eff}}$, dan $W$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan terpadu $M/M/1/K$ dan perbandingan dua rancangan layanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Empat metrik utama ($\pi_K, L, \lambda_{\mathrm{eff}}, W$) membentuk ringkasan kinerja standar model kelahiran-mati (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Urutan kerja: (1) hitung $c_n$ dan $S$; (2) tulis $\pi_n$; (3) hitung $L$ dan $\mathrm{Var}(X)$; (4) hitung $\lambda_{\mathrm{eff}}$ dan $W$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/4$ dengan $\lambda=4, \mu=3$, ringkasan empat metriknya adalah $\pi_4 = 0{,}3278$, $L = 2{,}5557$, $\lambda_{\mathrm{eff}} = 2{,}6889$, dan $W = 0{,}9505$. Latihan: buat ringkasan serupa untuk $\lambda=3, \mu=3, K=4$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup analisis antrean berbasis simulasi komputer.</p>

  <h4>Keterkaitan</h4>
<p>Menutup paruh pertama teori inti sebelum masuk ke aplikasi dan studi kasus.</p>

  <h4>Kesalahan umum</h4>
<p>Mengabaikan $\pi_K$ saat melaporkan kinerja sistem yang sering penuh.</p>

  <p><strong>Catatan:</strong> Nilai $W$ tampak pendek bisa menyesatkan bila sepertiga pengunjung sebenarnya ditolak di pintu.</p>
  </details>

<p><strong>Catatan:</strong> Dengan $L$, $\mathrm{Var}(X)$, $\lambda_{\mathrm{eff}}$, dan $W$, pembaca dapat menerjemahkan sebaran abstrak ke angka operasional.</p>
</details>

<details>
<summary><h2>Bab 10: Tafsiran laju pada model nyata</h2></summary>
<p><em>Konteks bab:</em> Bab ini menjembatani simbol abstrak $\lambda_n$ dan $\mu_n$ dengan realitas lapangan: bagaimana memperkirakan maknanya dari jam sibuk, perubahan shift, dan karakteristik fisik fasilitas.</p>
  <details>
  <summary><h3>A. Memaknai $\lambda_n$ pada layanan fisik dan digital</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menafsirkan laju kedatangan per jam dari frekuensi pengunjung atau permintaan server.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan kedatangan independen (orang di loket) dan kedatangan terbatas (mesin yang dapat rusak).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada layanan fisik, $\lambda_n$ menyatakan intensitas rata-rata permintaan baru per satuan waktu ketika sistem memuat $n$ unit (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Jika rata-rata jarak antar-kedatangan adalah $a$ menit, maka $\lambda = 60/a$ kedatangan per jam.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: kedatangan pasien klinik setiap $10$ menit berarti $\lambda = 6$/jam; kedatangan mobil ke area parkir setiap $5$ menit berarti $\lambda = 12$/jam. Latihan: tafsirkan $\lambda = 0{,}25$/jam dalam model perbaikan mesin.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas peramalan musiman non-homogen.</p>

  <h4>Keterkaitan</h4>
<p>Menguatkan konversi satuan di Bab 2.E.</p>

  <h4>Kesalahan umum</h4>
<p>Menyamakan laju kedatangan pada jam sibuk dengan rata-rata 24 jam tanpa penyesuaian.</p>

  <p><strong>Catatan:</strong> Gunakan laju homogen hanya untuk jendela waktu pengamatan yang kondisinya relatif stabil.</p>
  </details>

  <details>
  <summary><h3>B. Memaknai $\mu_n$ sebagai kecepatan pengosongan sistem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menghubungkan $\mu_n$ dengan kapasitas pelayan dan lama tinggal pengguna di fasilitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Durasi layanan rata-rata $1/\mu$.</li>
    <li>perbedaan satu loket ($M/M/1$) dan multi-slot ($M/M/K/K$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Laju kematian $\mu_n$ mengukur berapa cepat jumlah unit berkurang sebesar satu per satuan waktu ketika ada $n$ unit aktif (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk satu pelayan rata-rata $15$ menit, $\mu = 4$/jam. Untuk $n$ mobil yang masing-masing parkir rata-rata $30$ menit, $\mu_n = 2n$/jam.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah klinik dengan $2$ dokter berkecepatan masing-masing $4$ pasien/jam memiliki laju pengosongan puncak $\mu_n = 8$ pasien/jam begitu $n \ge 2$. Latihan: berapa laju pengosongan saat hanya ada $1$ pasien?</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup waktu jeda istirahat dokter yang terjadwal.</p>

  <h4>Keterkaitan</h4>
<p>Langsung dipakai di Bab 15 (ruang tunggu) dan Bab 18 (parkir).</p>

  <h4>Kesalahan umum</h4>
<p>Mengira waktu tinggal $30$ menit berarti $\mu = 30$/jam alih-alih $2$/jam.</p>

  <p><strong>Catatan:</strong> Selalu periksa dimensi: $\mu = 1 / E[\text{durasi}]$, bersatuan unit per waktu.</p>
  </details>

  <details>
  <summary><h3>C. Membaca makna rasio trafik $\rho$ dan beban penawaran $a$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membedakan $\rho = \lambda/(c\mu)$ (utilisasi per pelayan) dari $a = \lambda/\mu$ (intensitas trafik dalam erlang).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi $\rho \lt 1$ vs $\rho \ge 1$ pada sistem terbuka dan sistem berkapasitas terbatas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Beban penawaran $a = \lambda/\mu$ (erlang) menyatakan rata-rata pelayan yang akan sibuk jika kapasitas tak terbatas, sedangkan $\rho = a/c$ mengukur tingkat kesibukan relatif (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$a = \lambda / \mu$ dan $\rho = \lambda / (c\mu)$. Pada kapasitas terbatas $K$, utilisasi aktual sedikit lebih kecil yaitu $\rho_{\mathrm{eff}} = \lambda_{\mathrm{eff}}/(c\mu)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: area parkir dengan $\lambda = 12$/jam dan $\mu = 2$/jam memiliki beban $a = 6$ erlang; artinya rata-rata $6$ slot akan terisi bila lahan tak terbatas. Pada $K=8$ slot, rata-rata terisi adalah $5{,}2687$ slot karena $12{,}19\%$ kedatangan ditolak. Latihan: hitung beban $a$ dan $\rho$ untuk klinik ($\lambda=6, \mu=4, c=2$).</p>

  <h4>Batas Cakupan</h4>
<p>Istilah erlang di sini merujuk pada beban trafik tak bersatuan, bukan distribusi waktu Erlang.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi ukuran pembanding utama di Bab 16 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
<p>Mencampur nilai $a = 6$ sebagai peluang sebesar $600\%$ atau menolak $a \gt 1$ pada sistem multi-pelayan.</p>

  <p><strong>Catatan:</strong> Pada sistem $c$ pelayan, syarat stabilitas terbuka adalah $a \lt c$, bukan $a \lt 1$.</p>
  </details>

  <details>
  <summary><h3>D. Dampak laju yang bergantung pada kepadatan (balking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menunjukkan bagaimana calon pengunjung yang enggan masuk saat antrean panjang dapat dimodelkan lewat $\lambda_n$ yang mengecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju kedatangan menurun $\lambda_n = \lambda / (n+1)$ atau fungsi tangga sederhana.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Dalam proses kelahiran-mati, fenomena keengganan bergabung (balking) direpresentasikan secara alami dengan menurunkan $\lambda_n$ ketika $n$ membesar (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Jika peluang bergabung saat ada $n$ orang adalah $g_n \in [0,1]$, maka laju efektif pada keadaan $n$ adalah $\lambda_n = g_n \lambda$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jika pelanggan masuk penuh saat $n=0$, hanya $50\%$ yang bersedia masuk saat $n=1$, dan $0\%$ saat $n=2$, maka $\lambda_0 = \lambda, \lambda_1 = 0{,}5\lambda, \lambda_2 = 0$. Latihan: hitung $\pi_0, \pi_1, \pi_2$ bila $\lambda = \mu = 4$/jam.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas reneging (keluar di tengah antrean) secara detail, meskipun dapat dimodelkan dengan menambah suku pada $\mu_n$.</p>

  <h4>Keterkaitan</h4>
<p>Memperkaya aplikasi model 4 keadaan linear pada Bab 4 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
<p>Tetap menghitung laju masuk efektif sebagai $\lambda$ ketika terdapat balking di keadaan menengah.</p>

  <p><strong>Catatan:</strong> Gunakan rumus umum $\lambda_{\mathrm{eff}} = \sum \lambda_n \pi_n$ agar efek balking otomatis terhitung.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengonversi skenario nyata menjadi parameter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih ekstraksi $S, \lambda_n, \mu_n, a$, dan $\rho$ dari narasi lapangan tanpa petunjuk rumus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi pelayan.</li>
    <li>batas ruang.</li>
    <li>rata-rata waktu layanan.</li>
    <li>dan periode sibuk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Kualitas analisis stokastik sangat ditentukan oleh ketepatan menerjemahkan kondisi lapangan ke parameter $(\lambda_n, \mu_n)$ (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Format jawaban: tuliskan (1) arti $X(t)$; (2) ruang keadaan $S$; (3) satuan waktu; (4) tabel $\lambda_n, \mu_n$; (5) beban $a$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: sebuah loket tiket museum menerima rata-rata $1$ pengunjung tiap $3$ menit ($\lambda = 20$/jam) dengan layanan rata-rata $2$ menit ($\mu = 30$/jam) dan ruang antre maksimal $5$ orang termasuk yang dilayani ($K=5$). Maka $a = 2/3$ dan $\lambda_5 = 0$. Latihan: tuliskan parameter bila dibuka $2$ loket.</p>

  <h4>Batas Cakupan</h4>
<p>Data lapangan diasumsikan telah diverifikasi mendekati distribusi eksponensial.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi latihan pemanasan sebelum soal cerita lengkap di Bab 15.</p>

  <h4>Kesalahan umum</h4>
<p>Lupa memasukkan pengunjung yang sedang dilayani ke dalam kapasitas total $K$.</p>

  <p><strong>Catatan:</strong> Pastikan selalu jelas apakah angka di soal menyebut kapasitas ruang tunggu ($K-c$) atau kapasitas total ($K$).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kesesuaian asumsi Markov terhadap konteks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menyadari kapan asumsi laju konstan terhadap waktu dan eksponensial tidak lagi memadai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda-tanda pelanggaran: jadwal kedatangan serentak.</li>
    <li>layanan berdurasi tetap.</li>
    <li>atau lonjakan musiman tajam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Proses kelahiran-mati klasik menuntut sifat tanpa memori dan laju homogen waktu di seluruh selang kajian (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Bila layanan berdurasi deterministik (misal tepat $5$ menit untuk setiap mobil di pintu tol otomatis), variansi waktu layanan bernilai nol sehingga rumus $M/M/1$ cenderung melebih-lebihkan antrean.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada pendaftaran pasien dengan janji temu terjadwal tepat setiap $15$ menit, pola kedatangan bukan Poisson sehingga model $M/M/c/K$ hanya boleh dipakai sebagai batas atas kasar. Latihan: sebutkan satu contoh layanan nyata yang cocok dan satu yang kurang cocok untuk model kelahiran-mati.</p>

  <h4>Batas Cakupan</h4>
<p>Model non-Markov ($M/G/1$, $G/G/1$) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
<p>Menjaga kejujuran pemodelan sebelum menyusun laporan akhir di Bab 18.D.</p>

  <h4>Kesalahan umum</h4>
<p>Memperlakukan hasil model kelahiran-mati sebagai ramalan eksak tanpa menyatakan asumsi.</p>

  <p><strong>Catatan:</strong> Menulis asumsi utama di awal setiap analisis membuat kesimpulan Anda jauh lebih kredibel.</p>
  </details>

<p><strong>Catatan:</strong> Pemahaman fisik atas $\lambda_n$ dan $\mu_n$ mengubah rumus matematis menjadi alat bantu keputusan yang tajam.</p>
</details>

<details>
<summary><h2>Bab 11: Tabel laju keadaan</h2></summary>
<p><em>Konteks bab:</em> Bab ini membangun prosedur kerja terstruktur menggunakan Tabel Laju Keadaan sehingga pembaca dapat menghitung $c_n$, $S$, $\pi_n$, $n\pi_n$, dan cek keseimbangan tanpa terlewat satu pun suku.</p>
  <details>
  <summary><h3>A. Struktur kolom keadaan dan batas ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Merancang kolom pertama tabel agar mencakup seluruh keadaan dari $n=0$ sampai $n=K$ tanpa lompatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom $n$.</li>
    <li>label status khusus ($n=0$ kosong, $n=K$ penuh).</li>
    <li>dan jumlah baris $K+1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Tabel laju keadaan adalah lembar kerja terstruktur yang memuat pemetaan baris demi baris dari ruang keadaan $S$ ke probabilitas tunak $\pi_n$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Kolom standar minimum: $n$, $\lambda_n$, $\mu_n$, $r_n = \lambda_{n-1}/\mu_n$, $c_n = c_{n-1} r_n$, $\pi_n = c_n / S$, dan $n\pi_n$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk model klinik ($K=5$), tabel memiliki tepat $6$ baris ($n = 0,1,2,3,4,5$) dengan baris $n=0$ ditandai $\mu_0 = 0$ dan baris $n=5$ ditandai $\lambda_5 = 0$. Latihan: siapkan kerangka kolom kosong untuk model parkir $K=8$.</p>

  <h4>Batas Cakupan</h4>
<p>Untuk ruang tak terbatas, tabel hanya diisi sampai suku $c_n$ cukup kecil atau pola tertutupnya terlihat.</p>

  <h4>Keterkaitan</h4>
<p>Mengintegrasikan diagram laju (Bab 3) dan rumus produk (Bab 4).</p>

  <h4>Kesalahan umum</h4>
<p>Memulai tabel dari $n=1$ sehingga keadaan kosong $n=0$ terlewat dari normalisasi.</p>

  <p><strong>Catatan:</strong> Selalu sisakan baris jumlah $\sum$ di bagian bawah untuk kolom $c_n$, $\pi_n$, dan $n\pi_n$.</p>
  </details>

  <details>
  <summary><h3>B. Mengisi kolom laju naik $\lambda_n$ dan turun $\mu_n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memasukkan nilai laju dengan benar di setiap baris dan memeriksa sel batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengisian $\lambda_n$ ke arah kanan dan $\mu_n$ ke arah kiri pada baris keadaan asal $n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada baris $n$, $\lambda_n$ selalu menyatakan laju pindah $n \to n+1$ dan $\mu_n$ menyatakan laju pindah $n \to n-1$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Uji wajib: pastikan sel $\mu_0 = 0$ dan (bila berbatas $K$) sel $\lambda_K = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada model perbaikan mesin ($N=3, c=1, \lambda=1, \mu=3$): baris $0$ berisi $(3, 0)$; baris $1$ berisi $(2, 3)$; baris $2$ berisi $(1, 3)$; baris $3$ berisi $(0, 3)$. Latihan: isi kolom $\lambda_n, \mu_n$ untuk model 4 keadaan linear ($\lambda=[3,2,1], \mu=2$).</p>

  <h4>Batas Cakupan</h4>
<p>Seluruh angka dalam tabel harus memakai satu satuan waktu seragam.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi input langsung bagi kolom rasio $r_n$ di Subbab C.</p>

  <h4>Kesalahan umum</h4>
<p>Menggeser indeks kolom $\mu_n$ satu baris ke atas sehingga rasio $r_n$ menjadi keliru.</p>

  <p><strong>Catatan:</strong> Baca pasangan silang diagonal: pembilang $r_n$ berasal dari baris $n-1$ kolom $\lambda$, penyebut dari baris $n$ kolom $\mu$.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian penuh kolom $c_n$, $\pi_n$, dan $n\pi_n$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memperagakan perhitungan baris demi baris pada satu model lengkap hingga diperoleh $S$ dan $L$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan kumulatif $c_n$.</li>
    <li>penjumlahan $S = \sum c_n$.</li>
    <li>normalisasi $\pi_n$.</li>
    <li>dan akumulasi $n\pi_n$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Perkalian berurutan $c_n = c_{n-1} \cdot (\lambda_{n-1}/\mu_n)$ menjaga kesederhanaan aritmatika tanpa perlu menghitung faktorial berulang (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk model perbaikan mesin ($N=3, c=1, \lambda=1, \mu=3$): $c_0=1$, $c_1=1\cdot(3/3)=1$, $c_2=1\cdot(2/3)=2/3$, $c_3=(2/3)\cdot(1/3)=2/9$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jumlah $S = 1 + 1 + 2/3 + 2/9 = 26/9 \approx 2{,}8889$, sehingga $\pi = [9/26, 9/26, 6/26, 2/26] \approx [0{,}3462, 0{,}3462, 0{,}2308, 0{,}0769]$. Kolom $n\pi_n$ menjumlahkan $0 + 9/26 + 12/26 + 6/26 = 27/26 \approx 1{,}0385$. Latihan: tambahkan kolom $n^2\pi_n$ untuk menghitung $\mathrm{Var}(X)$.</p>

  <h4>Batas Cakupan</h4>
<p>Pecahan eksak sangat dianjurkan selama ukuran $K$ kecil ($K \le 5$).</p>

  <h4>Keterkaitan</h4>
<p>Digunakan ulang sebagai format baku pada Bab 14, 15, dan 18.</p>

  <h4>Kesalahan umum</h4>
<p>Membulatkan $c_n$ menjadi 2 desimal di tengah jalan sehingga jumlah $\pi_n$ melenceng jauh dari $1$.</p>

  <p><strong>Catatan:</strong> Gunakan pecahan biasa atau minimal 4–6 angka desimal sebelum pembulatan akhir.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil dengan kolom aliran silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menambahkan dua kolom verifikasi ($\lambda_n \pi_n$ dan $\mu_{n+1}\pi_{n+1}$) untuk menangkap salah hitung secara instan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan baris demi baris antara arus naik dan arus turun antar-tetangga.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Kesamaan $\lambda_n \pi_n = \mu_{n+1}\pi_{n+1}$ untuk seluruh $n=0,\dots,K-1$ adalah syarat perlu dan cukup keseimbangan terperinci (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Jumlahkan kolom $\lambda_n \pi_n$ (dari $0$ hingga $K-1$) dan pastikan sama dengan $\lambda_{\mathrm{eff}}$ sekaligus sama dengan jumlah kolom $\mu_n \pi_n$ (dari $1$ hingga $K$).</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada perbaikan mesin di atas, $\lambda_0\pi_0 = 3(9/26) = 27/26$ tepat sama dengan $\mu_1\pi_1 = 3(9/26) = 27/26$; $\lambda_1\pi_1 = 18/26 = \mu_2\pi_2$; $\lambda_2\pi_2 = 6/26 = \mu_3\pi_3$. Latihan: hitung total $\lambda_{\mathrm{eff}} = (27+18+6)/26 = 51/26 \approx 1{,}9615$ dan cek kesamaannya dengan $\lambda \cdot E[\text{mesin aktif}]$.</p>

  <h4>Batas Cakupan</h4>
<p>Pengecekan tabel ini sangat praktis untuk $K \le 12$.</p>

  <h4>Keterkaitan</h4>
<p>Memperkuat prosedur audit Bab 4.F.</p>

  <h4>Kesalahan umum</h4>
<p>Mengabaikan verifikasi arus pada transisi terakhir $K-1 \leftrightarrow K$.</p>

  <p><strong>Catatan:</strong> Jika terdapat satu sel saja yang timpang, hampir pasti ada kesalahan salin pada baris tersebut.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keseimbangan global dan interpretasi tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membaca cerita operasional dari tabel yang sudah terverifikasi tanpa berhenti pada deretan angka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi keadaan paling mungkin (modus).</li>
    <li>peluang kosong.</li>
    <li>peluang penuh.</li>
    <li>dan peluang antrean.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Tabel laju keadaan yang terisi penuh memungkinkan pembaca membaca seluruh profil risiko kepadatan sekaligus (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Modus adalah $\arg\max_n \pi_n$; peluang seluruh pelayan sibuk adalah $\sum_{n=c}^{K} \pi_n$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada tabel klinik ($c=2, K=5$), modus berada di $n=1$ ($\pi_1 = 0{,}2690$), peluang sistem kosong $17{,}93\%$, peluang pasien harus menunggu (karena $n \ge 2$) sebesar $55{,}17\%$, dan peluang ditolak penuh $8{,}51\%$. Latihan: tentukan modus dan peluang kedua dokter menganggur pada tabel yang sama.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak menyertakan visualisasi grafik batang, meski data tabel dapat langsung diplot.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi format pelaporan pada kajian kasus Bab 18.D.</p>

  <h4>Kesalahan umum</h4>
<p>Hanya melaporkan $L$ sementara melupakan modus dan peluang penuh.</p>

  <p><strong>Catatan:</strong> Kombinasi $\pi_0$, $\pi_K$, modus, $L$, dan $W$ sudah sangat lengkap untuk pembaca non-teknis.</p>
  </details>

<p><strong>Catatan:</strong> Satu tabel kerja yang rapi jauh lebih tahan terhadap galat daripada deretan substitusi aljabar tanpa struktur.</p>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kelahiran-mati</h2></summary>
<p><em>Konteks bab:</em> Bab diagnostik ini mengumpulkan kekeliruan paling sering muncul saat menyusun dan menyelesaikan proses kelahiran-mati beserta cara cepat mendeteksi dan memperbaikinya.</p>
  <details>
  <summary><h3>A. Salah menyusun persamaan keseimbangan antar-keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mendeteksi kesalahan indeks dan kekeliruan menukar $\lambda_n$ dengan $\mu_n$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tukar posisi pembilang/penyebut.</li>
    <li>menulis $\lambda_n \pi_n = \mu_n \pi_{n+1}$.</li>
    <li>dan mencampur persamaan global dengan terperinci.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Keseimbangan terperinci selalu menghubungkan laju keluar dari $n$ menuju $n+1$ ($\lambda_n$) dengan laju keluar dari $n+1$ menuju $n$ ($\mu_{n+1}$) (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Benar: $\lambda_n \pi_n = \mu_{n+1} \pi_{n+1}$. Salah: $\lambda_n \pi_n = \mu_n \pi_{n+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada klinik ($c=2, \lambda=6, \mu_1=4, \mu_2=8$), menggunakan $\mu_1=4$ untuk hubungan $\pi_1$ dan $\pi_2$ menghasilkan $\pi_2 = 1{,}5\pi_1$ yang keliru; yang benar adalah $\pi_2 = (6/\mu_2)\pi_1 = (6/8)\pi_1 = 0{,}75\pi_1$. Latihan: koreksi persamaan salah $\lambda_2 \pi_2 = \mu_2 \pi_3$ pada model yang sama.</p>

  <h4>Batas Cakupan</h4>
<p>Fokus pada kesalahan aljabar yang umum terjadi pada mahasiswa S1.</p>

  <h4>Keterkaitan</h4>
<p>Berlawanan langsung dengan prosedur benar di Bab 4.A dan Bab 11.B.</p>

  <h4>Kesalahan umum</h4>
<p>Mengandalkan hafalan tanpa menggambar diagram laju terlebih dahulu.</p>

  <p><strong>Catatan:</strong> Satu sketsa kecil 3 simpul sudah cukup untuk menghilangkan kesalahan indeks.</p>
  </details>

  <details>
  <summary><h3>B. Lupa memasang batas keadaan $n=0$ dan $n=K$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menghindari transisi ilegal ke keadaan negatif atau melebihi kapasitas maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus $\mu_0 \ne 0$.</li>
    <li>lupa menghentikan panah kelahiran di $n=K$.</li>
    <li>dan memakai rumus $M/M/1$ tak terbatas pada sistem terbatas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pelanggaran batas ruang keadaan mengubah himpunan normalisasi $S$ dan merusak seluruh probabilitas $\pi_n$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Wajib periksa: $\mu_0 = 0$ selalu berlaku; pada ruang $\{0,\dots,K\}$, $\lambda_K = 0$ dan tidak ada suku $\pi_{K+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: seorang mahasiswa menghitung peluang ruang tunggu penuh ($K=4, \lambda=2, \mu=3$) dengan rumus tak terbatas $P(X \ge 4) = (2/3)^4 \approx 0{,}1975$, padahal nilai yang benar pada $M/M/1/4$ adalah $\pi_4 \approx 0{,}0758$. Latihan: jelaskan mengapa nilai tak terbatas selalu melebih-lebihkan peluang di $n=K$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup batas reflektif non-standar.</p>

  <h4>Keterkaitan</h4>
<p>Menegaskan aturan Bab 1.C dan Bab 8.A.</p>

  <h4>Kesalahan umum</h4>
<p>Menggunakan rumus $\pi_0 = 1 - \rho$ padahal ruang keadaan hanya sampai $K=4$.</p>

  <p><strong>Catatan:</strong> Pada kapasitas terbatas, $\pi_0 = (1-\rho)/(1-\rho^{K+1})$ selalu sedikit lebih besar daripada $1-\rho$.</p>
  </details>

  <details>
  <summary><h3>C. Salah menormalkan sebaran peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengatasi galat melupakan $c_0 = 1$, memotong deret terlalu dini, atau salah menghitung $S$ saat $\rho = 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan $\sum_{n=0}^{K} c_n$ versus $\sum_{n=1}^{K} c_n$.</li>
    <li>serta bentuk tak tentu $0/0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Normalisasi menuntut setiap elemen $\pi_n$ dibagi oleh jumlah seluruh koefisien termasuk $c_0 = 1$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Jika $\pi_0 = 1 / (c_1 + \dots + c_K)$ tanpa $c_0 = 1$, maka $\sum_{n=0}^{K} \pi_n = 1 + \pi_0 \gt 1$, jelas mustahil.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada 4 keadaan linear ($c_0=1, c_1=1{,}5, c_2=1{,}5, c_3=0{,}75$), lupa menyertakan $c_0=1$ membuat $S = 3{,}75$ dan total peluang menjadi $1{,}2667$. Latihan: periksa apakah daftar $\pi = [0{,}2, 0{,}2, 0{,}2, 0{,}2, 0{,}2]$ sudah ternormalisasi.</p>

  <h4>Batas Cakupan</h4>
<p>Hanya membahas normalisasi sebaran diskret.</p>

  <h4>Keterkaitan</h4>
<p>Mencegah galat pada kolom $S$ di Bab 11.C.</p>

  <h4>Kesalahan umum</h4>
<p>Menghitung $S$ dengan rumus $\frac{1-\rho^K}{1-\rho}$ (lupa $+1$ pada eksponen $K+1$).</p>

  <p><strong>Catatan:</strong> Jumlah keadaan dari $0$ sampai $K$ adalah $K+1$ buah, bukan $K$ buah.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki dan melakukan audit diri cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memberikan urutan perbaikan sistematis ketika hasil hitung terasa janggal atau tidak berjumlah $1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga uji kilat: (1) uji rentang $0 \le \pi_n \le 1$, (2) uji total $\sum \pi_n = 1$, (3) uji arus silang $\lambda_n\pi_n = \mu_{n+1}\pi_{n+1}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Audit numerik tiga langkah mampu menangkap galat aljabar, indeks, dan satuan sebelum laporan diserahkan (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Tambahkan uji intuisi: jika $\lambda$ diperbesar sementara $\mu$ tetap, maka $\pi_0$ harus turun dan $L$ harus naik.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jika setelah menaikkan $\lambda$ dari $2$ ke $4$ pada $M/M/1/4$ hasil Anda menunjukkan $\pi_0$ naik dari $0{,}3839$ ke $0{,}50$, pasti ada rumus yang terbalik (nilai benar turun ke $0{,}1037$). Latihan: terapkan ketiga uji kilat pada contoh klinik di Bab 8.C.</p>

  <h4>Batas Cakupan</h4>
<p>Uji kilat tidak menggantikan pembuktian simbolis, tetapi sangat efektif untuk verifikasi hitungan.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi daftar periksa akhir sebelum menulis pembahasan di Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
<p>Langsung menyerahkan hasil akhir tanpa memeriksa satu pun batas fisik ($L \le K$, $W \gt 0$).</p>

  <p><strong>Catatan:</strong> Uji ekstrem ($\lambda \to 0$ memberi $\pi_0 \to 1$) adalah alat deteksi kesalahan paling cepat.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat dan mendokumentasikan pola kesalahan pribadi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membangun kebiasaan mencatat jenis kesalahan yang paling sering terjadi untuk mengurangi galat berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Log galat singkat berisi tipe masalah.</li>
    <li>penyebab.</li>
    <li>dan aturan pengingat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Dokumentasi sistematis membantu pembelajar membedakan galat konsep (misal salah memilih model) dari galat aritmatika (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Kategorikan setiap galat ke dalam salah satu dari 4 label: Satuan, Batas, Indeks, atau Normalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada latihan $M/M/c/K$, jika lupa berhenti mengalikan $n\mu$ setelah $n=c$, catat label 'Batas' beserta pengingat 'gunakan $\min(n,c)\mu$'. Latihan: evaluasi 3 pengerjaan terakhir Anda dan tandai kategori galatnya.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak memerlukan perangkat lunak pencatat khusus.</p>

  <h4>Keterkaitan</h4>
<p>Menyiapkan disiplin kerja rapi untuk blok latihan di Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
<p>Hanya menyalin kunci jawaban tanpa mengidentifikasi di langkah mana kesalahan terjadi.</p>

  <p><strong>Catatan:</strong> Mengenali satu pola kesalahan berulang jauh lebih berharga daripada mengerjakan sepuluh soal serupa secara terburu-buru.</p>
  </details>

<p><strong>Catatan:</strong> Hampir seluruh kesalahan pada proses kelahiran-mati dapat dicegah oleh empat pemeriksaan: satuan, batas, indeks, dan normalisasi.</p>
</details>

<details>
<summary><h2>Bab 13: Latihan kelahiran murni</h2></summary>
<p><em>Konteks bab:</em> Bab latihan ini menguji penguasaan proses kelahiran murni (Poisson dan Yule) melalui soal kedatangan, pertumbuhan populasi, campuran, serta pembahasan langkah demi langkah.</p>
  <details>
  <summary><h3>A. Soal kedatangan berkecepatan konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih perhitungan peluang dan rata-rata waktu pada proses kelahiran konstan $\lambda_n = \lambda$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang nol kedatangan $e^{-\lambda t}$.</li>
    <li>waktu hingga kedatangan ke-$k$.</li>
    <li>dan perbandingan interval.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada kelahiran konstan ($\lambda_n = \lambda, \mu_n = 0$), $X(t) \sim \mathrm{Poisson}(\lambda t)$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$P(X(t)=0) = e^{-\lambda t}$ dan $E[T_k] = k/\lambda$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Soal: panggilan darurat masuk dengan laju konstan $\lambda = 3$/jam. Hitung peluang tidak ada panggilan dalam $20$ menit pertama ($t = 1/3$ jam) dan rata-rata waktu hingga panggilan ke-$4$ tiba. Jawaban: $e^{-1} \approx 0{,}3679$ dan $4/3 \approx 1{,}3333$ jam.</p>

  <h4>Batas Cakupan</h4>
<p>Proses Poisson majemuk dan non-homogen berada di Buku 26.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan Bab 6.A.</p>

  <h4>Kesalahan umum</h4>
<p>Memasukkan $t=20$ menit bersama $\lambda=3$/jam tanpa konversi satuan.</p>

  <p><strong>Catatan:</strong> Konversi $20$ menit $= 1/3$ jam selalu dilakukan di baris pertama penyelesaian.</p>
  </details>

  <details>
  <summary><h3>B. Soal pertambahan populasi Yule</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih perhitungan $E[X(t)]$, $\mathrm{Var}(X(t))$, dan $P(X(t)=i)$ pada proses Yule $\lambda_n = n\lambda$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan koloni.</li>
    <li>pembelahan sel.</li>
    <li>serta waktu tumbuh dari $i$ ke $N$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Proses Yule berawal dari $X(0)=i$ memiliki $E[X(t)] = i e^{\lambda t}$ dan $\mathrm{Var}(X(t)) = i e^{\lambda t}(e^{\lambda t}-1)$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$P(X(t)=i) = e^{-i\lambda t}$ dan $E[T_{i \to N}] = \sum_{n=i}^{N-1} \frac{1}{n\lambda}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Soal: koloni dimulai dengan $i=1$ sel dan laju belah $\lambda = 0{,}5$/jam. Pada $t=2$ jam, hitung $E[X(2)]$, $\mathrm{Var}(X(2))$, dan peluang masih $1$ sel. Jawaban: $e^1 \approx 2{,}7183$, $e(e-1) \approx 4{,}6708$, dan $e^{-1} \approx 0{,}3679$.</p>

  <h4>Batas Cakupan</h4>
<p>Belum menyertakan kematian sel atau batas nutrien.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan Bab 6.B dan Bab 6.C.</p>

  <h4>Kesalahan umum</h4>
<p>Menghitung $\mathrm{Var}(X(2))$ sebagai $e^1$ (mengira sama dengan rata-rata seperti Poisson).</p>

  <p><strong>Catatan:</strong> Cek indeks dispersi: $4{,}6708 / 2{,}7183 = 1{,}7183 = e^1 - 1$.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran dengan imigrasi sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih analisis model kelahiran linear plus imigrasi konstan $\lambda_n = n\lambda + \alpha$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi laju awal $\lambda_0 = \alpha$ dan perhitungan rata-rata populasi $m(t)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Suku imigrasi menjaga sistem tetap bergerak meskipun dimulai dari keadaan nol (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$m(t) = i e^{\lambda t} + \frac{\alpha}{\lambda}(e^{\lambda t}-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Soal: sebuah situs komunitas dimulai dari $i=0$ anggota dengan imigrasi $\alpha=2$/hari dan laju ajakan per anggota $\lambda=0{,}5$/hari. Hitung perkiraan jumlah anggota rata-rata pada hari ke-$2$ ($t=2$). Jawaban: $0 + 4(e^1 - 1) \approx 6{,}8731$ anggota.</p>

  <h4>Batas Cakupan</h4>
<p>Hanya menghitung ekspektasi, belum distribusi penuh.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira $m(2) = 0$ karena $i=0$ pada awal pengamatan.</p>

  <p><strong>Catatan:</strong> Kehadiran $\alpha \gt 0$ segera memicu pertumbuhan begitu anggota pertama tiba.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek konsistensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Memverifikasi kembali jawaban Soal A–C melalui uji batas $t \to 0$ dan perbandingan orde besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $t=0$.</li>
    <li>uji monotonisitas terhadap waktu.</li>
    <li>serta pengecekan dispersi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Setiap rumus solusi kelahiran murni harus memenuhi kondisi awal $E[X(0)]=i$ dan $\mathrm{Var}(X(0))=0$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Uji di $t=0$: $e^0 = 1$, sehingga pada Yule $E=i, \mathrm{Var}=0$, dan $P(X(0)=i)=1$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada Soal B ($i=1, \lambda=0{,}5, t=2$), nilai $E[X(2)] \approx 2{,}72 \gt 1$ konsisten dengan pertumbuhan. Pada Soal C, bila $t=0$, $m(0) = 0 + 4(1-1) = 0$, tepat sesuai kondisi awal. Latihan: uji batas $\alpha \to 0$ pada jawaban Soal C.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak memerlukan pembuktian ukuran penuh.</p>

  <h4>Keterkaitan</h4>
<p>Mengikuti disiplin verifikasi Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
<p>Melewatkan pengecekan satuan pada eksponen $\lambda t$ (harus tak bersatuan).</p>

  <p><strong>Catatan:</strong> Hasil perkalian $\lambda t$ tidak pernah boleh bersatuan jam atau menit.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun laju kelahiran dari cerita</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengubah dua deskripsi lapangan menjadi fungsi $\lambda_n$ yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembedaan laju eksternal konstan versus reproduksi internal linear.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Kelahiran murni sepenuhnya ditentukan oleh fungsi $\lambda_n$ (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Uji: jika populasi digandakan dari $n$ ke $2n$, apakah laju kejadian juga menjadi dua kali lipat?</p>

  <h4>Contoh &amp; latihan</h4>
<p>Soal 1: bakteri membelah tiap $2$ jam secara bebas ($\lambda_n = 0{,}5n$). Soal 2: pesawat mendarat rata-rata tiap $6$ menit ($\lambda_n = 10$/jam). Latihan: tentukan bentuk $\lambda_n$ untuk penyebaran rumor tanpa kesembuhan di komunitas kecil.</p>

  <h4>Batas Cakupan</h4>
<p>Belum menyertakan batas saturasi populasi.</p>

  <h4>Keterkaitan</h4>
<p>Menghubungkan Bab 1.E dengan Bab 6.</p>

  <h4>Kesalahan umum</h4>
<p>Menulis $\lambda_n = 0{,}5$ tanpa faktor $n$ untuk pembelahan bakteri mandiri.</p>

  <p><strong>Catatan:</strong> Pertanyaan uji penggandaan populasi langsung memisahkan Poisson dari Yule.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketiadaan keadaan seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menegaskan mengapa proses kelahiran murni tidak pernah menuju sebaran stasioner non-degenerat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran satu arah ke kanan, $\mu_n = 0$.</li>
    <li>dan limit $P(X(t)=k) \to 0$ saat $t \to \infty$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Tanpa laju kematian positif ($\mu_n \gt 0$), massa probabilitas terus bergeser ke tak hingga sehingga tidak ada solusi keseimbangan non-nol (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap $k$ tetap: $\lim_{t \to \infty} P(X(t) = k) = 0$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada Yule dengan $i=2, \lambda=0{,}3$, peluang tetap $2$ individu adalah $e^{-0{,}6t}$ yang meluruh dari $0{,}0498$ pada $t=5$ menjadi $0{,}0025$ pada $t=10$. Latihan: hitung $P(X(10)=1)$ pada Soal B.</p>

  <h4>Batas Cakupan</h4>
<p>Kecuali kasus trivial $\lambda_n = 0$ (proses diam).</p>

  <h4>Keterkaitan</h4>
<p>Menjadi kontras tajam terhadap Bab 14 (latihan keseimbangan).</p>

  <h4>Kesalahan umum</h4>
<p>Mencoba membagi dengan $\mu_n = 0$ di rumus koefisien produk $c_n$.</p>

  <p><strong>Catatan:</strong> Rumus keseimbangan $c_n = \prod \lambda_k/\mu_{k+1}$ hanya boleh dijalankan bila penyebut seluruhnya positif.</p>
  </details>

<p><strong>Catatan:</strong> Latihan kelahiran murni memastikan pemahaman atas proses satu arah sebelum beralih ke keseimbangan dua arah.</p>
</details>

<details>
<summary><h2>Bab 14: Latihan keseimbangan</h2></summary>
<p><em>Konteks bab:</em> Bab latihan ini memfokuskan keterampilan menghitung sebaran stasioner $\pi_n$, $L$, $\mathrm{Var}(X)$, dan $W$ pada model dua keadaan, empat keadaan, serta campuran.</p>
  <details>
  <summary><h3>A. Soal sistem dua keadaan (aktif dan rusak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih penyelesaian cepat model dua keadaan tanpa rumus panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketersediaan mesin (availability).</li>
    <li>peluang rusak.</li>
    <li>dan dampak percepatan perbaikan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model dua keadaan memenuhi $\lambda \pi_0 = \mu \pi_1$ dengan $\pi_0 + \pi_1 = 1$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_0 = \frac{\mu}{\lambda+\mu}$ dan $\pi_1 = \frac{\lambda}{\lambda+\mu}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Soal: pompa air gagal dengan laju $\lambda = 0{,}2$/jam dan diperbaiki dengan laju $\mu = 0{,}8$/jam. Berapa persen waktu pompa siap beroperasi? Jawaban: $\pi_0 = 0{,}8/(0{,}2+0{,}8) = 0{,}8000$ ($80\%$). Jika $\mu$ dinaikkan menjadi $1{,}8$/jam, $\pi_0 = 1{,}8/2{,}0 = 0{,}9000$ ($90\%$).</p>

  <h4>Batas Cakupan</h4>
<p>Tidak mencakup pemeliharaan preventif terjadwal.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan Bab 4.D.</p>

  <h4>Kesalahan umum</h4>
<p>Menjawab $20\%$ karena menukar posisi $\lambda$ dan $\mu$.</p>

  <p><strong>Catatan:</strong> Selalu cek intuisi: jika perbaikan jauh lebih cepat daripada kerusakan ($\mu \gt \lambda$), maka $\pi_0 \gt 0{,}5$.</p>
  </details>

  <details>
  <summary><h3>B. Soal empat keadaan berkapasitas terbatas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih pengisian penuh koefisien $c_0 \dots c_3$ dan normalisasi pada 4 keadaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model 4 keadaan $\{0, 1, 2, 3\}$.</li>
    <li>perhitungan $S$, $\pi_n$, $L$.</li>
    <li>dan $\mathrm{Var}(X)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Ruang empat keadaan merupakan contoh ideal untuk melatih keakuratan pecahan eksak pada rumus produk (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$S = 1 + c_1 + c_2 + c_3$, $\pi_n = c_n/S$, $L = \sum_{n=0}^{3} n\pi_n$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Soal: sistem $\{0,1,2,3\}$ memiliki $\lambda = [3,2,1]$ dan $\mu_1=\mu_2=\mu_3=2$. Hitung $\pi_n$, $L$, dan $\mathrm{Var}(X)$. Jawaban: $c=[1, 1{,}5, 1{,}5, 0{,}75]$, $S=4{,}75$, $\pi \approx [0{,}2105, 0{,}3158, 0{,}3158, 0{,}1579]$, $L \approx 1{,}4211$, dan $\mathrm{Var}(X) \approx 0{,}9806$.</p>

  <h4>Batas Cakupan</h4>
<p>Dikerjakan untuk laju homogen waktu.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan Bab 4.B, 4.C, dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
<p>Salah menjumlah $c_1+c_2+c_3 = 3{,}75$ karena melupakan $c_0=1$.</p>

  <p><strong>Catatan:</strong> Cek bahwa $1 - (\pi_0 + \pi_1 + \pi_2) = \pi_3$ tanpa sisa pembulatan mencolok.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran $M/M/1/4$ pada beban tinggi dan rendah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membandingkan dampak perubahan $\lambda$ dari $2$ ke $4$ (dengan $\mu=3$) pada kapasitas $K=4$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $\rho \lt 1$ ($2/3$), $\rho = 1$ ($1$).</li>
    <li>dan $\rho \gt 1$ ($4/3$) pada $K=4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Tiga rezim beban pada $M/M/1/4$ menunjukkan pergeseran massa peluang dari kiri ke kanan (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\pi_n = \rho^n / \sum_{j=0}^{4} \rho^j$ untuk seluruh $\rho \gt 0$ (tanpa risiko $0/0$).</p>

  <h4>Contoh &amp; latihan</h4>
<p>Soal: dengan $\mu=3, K=4$, bandingkan $\pi_4$ dan $L$ untuk $\lambda=2$, $\lambda=3$, dan $\lambda=4$. Jawaban: $\lambda=2 \Rightarrow \pi_4=0{,}0758, L=1{,}2417$; $\lambda=3 \Rightarrow \pi_4=0{,}2000, L=2{,}0000$; $\lambda=4 \Rightarrow \pi_4=0{,}3278, L=2{,}5557$.</p>

  <h4>Batas Cakupan</h4>
<p>Menghindari penggunaan rumus fraksi geometri saat $\rho=1$.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan Bab 5.C dan Bab 8.B.</p>

  <h4>Kesalahan umum</h4>
<p>Menjawab 'sistem tidak stabil' untuk $\lambda=4, \mu=3$ padahal kapasitas terbatas $K=4$.</p>

  <p><strong>Catatan:</strong> Perhatikan kemulusan perubahan $L$: $1{,}2417 \to 2{,}0000 \to 2{,}5557$.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan menyeluruh dan cek hukum Little</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menunjukkan langkah verifikasi $W = L / \lambda_{\mathrm{eff}}$ pada seluruh soal di atas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $\lambda_{\mathrm{eff}} = \lambda(1-\pi_K)$ dan kesamaan dengan $\mu(1-\pi_0)$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Kesesuaian $\lambda_{\mathrm{eff}} = \sum \lambda_n \pi_n = \sum \mu_n \pi_n$ memastikan jawaban bebas dari salah salin (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk $M/M/1/4$ dengan $\lambda=4, \mu=3$: $\lambda(1-\pi_4) = 4(1-0{,}3278) = 2{,}6888$ dan $\mu(1-\pi_0) = 3(1-0{,}1037) = 2{,}6889$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: maka rata-rata waktu di sistem adalah $W = 2{,}5557 / 2{,}6889 \approx 0{,}9505$ jam ($57{,}0$ menit). Latihan: lakukan verifikasi serupa untuk kasus $\lambda=3, \mu=3, K=4$ ($\lambda_{\mathrm{eff}} = 2{,}4000, W = 0{,}8333$).</p>

  <h4>Batas Cakupan</h4>
<p>Toleransi $0{,}0001$ semata-mata berasal dari pembulatan 4 desimal.</p>

  <h4>Keterkaitan</h4>
<p>Memperkuat Bab 9.C dan Bab 11.D.</p>

  <h4>Kesalahan umum</h4>
<p>Menggunakan $\lambda = 4$ langsung untuk membagi $L = 2{,}5557$ sehingga menghasilkan $W = 0{,}6389$ yang salah.</p>

  <p><strong>Catatan:</strong> Hukum Little selalu memakai laju unit yang benar-benar berhasil masuk ke sistem.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keseimbangan pada setiap titik sambung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melakukan audit cepat terhadap seluruh rasio $\pi_{n+1}/\pi_n$ pada hasil latihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi $\pi_{n+1}/\pi_n = \lambda_n / \mu_{n+1}$ untuk $n=0,\dots,K-1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Rasio antar-tetangga bersifat lokal sehingga salah satu angka saja yang meleset akan langsung terlihat (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Bandingkan nilai numerik $\pi_{n+1}/\pi_n$ dengan nilai teoretis $\lambda_n/\mu_{n+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada perbaikan mesin ($N=3, c=1, \lambda=1, \mu=3$), cek $\pi_1/\pi_0 = 0{,}3462/0{,}3462 = 1 = 3/3$, $\pi_2/\pi_1 = 0{,}2308/0{,}3462 = 0{,}6667 = 2/3$, dan $\pi_3/\pi_2 = 0{,}0769/0{,}2308 = 0{,}3332 \approx 1/3$. Latihan: cek seluruh rasio pada soal empat keadaan (Subbab B).</p>

  <h4>Batas Cakupan</h4>
<p>Berlaku pada setiap proses kelahiran-mati dengan semua $\mu_n \gt 0$.</p>

  <h4>Keterkaitan</h4>
<p>Menyiapkan ketelitian penuh untuk soal cerita Bab 15 dan kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Hanya mengecek $\pi_1/\pi_0$ tanpa mengecek rasio di dekat batas atas $K$.</p>

  <p><strong>Catatan:</strong> Pengecekan di dekat $K$ sering kali menangkap kekeliruan batas pelayan $c$.</p>
  </details>

<p><strong>Catatan:</strong> Latihan keseimbangan berurutan membangun intuisi numerik yang tajam untuk seluruh model terapan.</p>
</details>

<details>
<summary><h2>Bab 15: Soal cerita jumlah pasien di ruang tunggu</h2></summary>
<p><em>Konteks bab:</em> Bab studi cerita ini menerapkan model kelahiran-mati multi-pelayan berkapasitas terbatas $M/M/c/K$ secara utuh pada klinik rawat jalan dengan dua dokter dan ruang tunggu terbatas.</p>
  <details>
  <summary><h3>A. Membaca data operasional klinik dan menetapkan batas $K$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mengekstrak laju kedatangan pasien, kecepatan periksa dokter, jumlah dokter, dan kapasitas total ruangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jumlah kursi tunggu ($K-c$) dan ruang periksa ($c$).</li>
    <li>definisi $X(t)$.</li>
    <li>dan satuan jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada studi kasus klinik, $X(t)$ menyatakan total pasien yang sedang diperiksa maupun menunggu di dalam klinik pada waktu $t$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Data: rata-rata $1$ pasien tiap $10$ menit ($\lambda = 6$/jam), $c = 2$ dokter masing-masing rata-rata $15$ menit/pasien ($\mu = 4$/jam), serta $3$ kursi tunggu sehingga kapasitas total $K = 2 + 3 = 5$ pasien.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: ketika $X(t) = 0$ atau $1$, kedua dokter belum penuh; ketika $X(t) = 2$, kedua dokter sibuk tanpa antrean; ketika $X(t) = 5$, ketiga kursi tunggu penuh sehingga pasien baru dirujuk keluar. Latihan: tentukan nilai $K$ jika pengelola menambah $2$ kursi tunggu baru.</p>

  <h4>Batas Cakupan</h4>
<p>Kedatangan pasien gawat darurat prioritas tidak termasuk dalam model ini.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan prinsip ekstraksi parameter Bab 10.E pada model Bab 8.C.</p>

  <h4>Kesalahan umum</h4>
<p>Menetapkan $K = 3$ karena lupa menghitung $2$ pasien yang sedang berada di dalam ruang periksa.</p>

  <p><strong>Catatan:</strong> Selalu cek apakah angka kapasitas berarti ruang tunggu saja atau total di seluruh fasilitas.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun pasangan laju $(\lambda_n, \mu_n)$ untuk $n=0,\dots,5$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menuliskan vektor laju kelahiran dan kematian secara lengkap beserta batas $n=0$ dan $n=5$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi $\mu_1 = 4 \to \mu_2 = 8 \to \mu_3 = \mu_4 = \mu_5 = 8$ serta pemutusan $\lambda_5 = 0$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Laju keluar kolektif klinik mengikuti aturan banyak pelayan paralel $\mu_n = \min(n,2)\cdot 4$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\lambda = [6, 6, 6, 6, 6, 0]$ dan $\mu = [0, 4, 8, 8, 8, 8]$ dalam satuan pasien per jam.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: beban penawaran adalah $a = \lambda/\mu = 6/4 = 1{,}5$ erlang, dan utilisasi relatif dua dokter adalah $\rho = a/2 = 0{,}75$. Latihan: tulis rasio $r_n = \lambda_{n-1}/\mu_n$ untuk $n=1,\dots,5$.</p>

  <h4>Batas Cakupan</h4>
<p>Mengasumsikan kedua dokter bekerja tanpa jeda sepanjang jam layanan.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi input langsung bagi Tabel Laju Keadaan Bab 11.</p>

  <h4>Kesalahan umum</h4>
<p>Menulis $\mu_3 = 12$ atau $\mu_4 = 16$ karena lupa jumlah dokter hanya dua orang.</p>

  <p><strong>Catatan:</strong> Setelah $n=c$, laju kematian wajib mendatar di angka $c\mu = 8$/jam.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung sebaran tunak, $L$, $\mathrm{Var}(X)$, dan $W$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menjalankan rumus produk $c_n$, normalisasi $S$, dan hukum Little secara eksak hingga 4 desimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai $c_0 \dots c_5$.</li>
    <li>total $S$.</li>
    <li>probabilitas $\pi_0 \dots \pi_5$, $L$, $\lambda_{\mathrm{eff}}$.</li>
    <li>dan $W$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Seluruh perhitungan memanfaatkan keseimbangan terperinci $\pi_n = c_n \pi_0$ dan hukum Little $W = L / \lambda_{\mathrm{eff}}$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$c_0=1$, $c_1=6/4=1{,}5$, $c_2=1{,}5(6/8)=1{,}125$, $c_3=0{,}84375$, $c_4=0{,}6328125$, $c_5=0{,}474609375$. Jumlah $S \approx 5{,}57617$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Hasil: $\pi \approx [0{,}1793, 0{,}2690, 0{,}2018, 0{,}1513, 0{,}1135, 0{,}0851]$. Diperoleh $L \approx 2{,}0060$ pasien, $\mathrm{Var}(X) \approx 2{,}3576$, $\lambda_{\mathrm{eff}} = 6(1-0{,}0851) \approx 5{,}4893$/jam, dan $W = 2{,}0060/5{,}4893 \approx 0{,}3654$ jam ($21{,}9$ menit). Latihan: verifikasi bahwa $\mu_{\mathrm{eff}} = 4\pi_1 + 8(\pi_2+\pi_3+\pi_4+\pi_5) \approx 5{,}4893$.</p>

  <h4>Batas Cakupan</h4>
<p>Waktu $W \approx 21{,}9$ menit sudah mencakup waktu tunggu di kursi sekaligus $15$ menit pemeriksaan dokter.</p>

  <h4>Keterkaitan</h4>
<p>Menggabungkan Bab 8.C, 9.A–C, dan 11.C.</p>

  <h4>Kesalahan umum</h4>
<p>Menghitung rata-rata waktu di ruang tunggu $W_q$ tanpa mengurangi rata-rata waktu periksa $1/\mu = 15$ menit.</p>

  <p><strong>Catatan:</strong> Maka rata-rata waktu tunggu murni di kursi adalah $W_q = W - 1/\mu \approx 21{,}9 - 15 = 6{,}9$ menit.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan tingkat layanan dan risiko penolakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menerjemahkan angka $\pi_0$, $\pi_5$, $L$, dan $W$ ke dalam kesimpulan operasional yang jernih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang klinik kosong.</li>
    <li>peluang ditolak penuh.</li>
    <li>rata-rata pasien terlayani per jam.</li>
    <li>dan rata-rata waktu tunggu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Interpretasi operasional yang baik memadukan perspektif kenyamanan pasien ($W_q$) dan kapasitas fasilitas ($\pi_K, \rho_{\mathrm{eff}}$) (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Persentase pasien yang berhasil dilayani adalah $1 - \pi_5 = 91{,}49\%$, sedangkan $8{,}51\%$ menemui ruang penuh.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: rata-rata ada $2$ pasien di dalam klinik dengan waktu tunggu kursi sekitar $6{,}9$ menit; namun sekitar $0{,}51$ pasien per jam ($6 - 5{,}4893$) berisiko tidak kebagian kursi pada jam sibuk. Latihan: rumuskan rekomendasi singkat apakah klinik perlu menambah kursi tunggu atau dokter.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak menyertakan perhitungan biaya sewa ruang atau gaji dokter.</p>

  <h4>Keterkaitan</h4>
<p>Mengarah langsung ke pengambilan keputusan kapasitas di Bab 17.</p>

  <h4>Kesalahan umum</h4>
<p>Hanya menyebutkan $W_q = 6{,}9$ menit sebagai tanda klinik sudah sempurna tanpa menyebut $8{,}51\%$ penolakan.</p>

  <p><strong>Catatan:</strong> Menambah kursi tunggu menurunkan $\pi_5$ secara langsung, namun sedikit menaikkan $W_q$.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dan daftar pemeriksaan ulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Mendokumentasikan ringkasan angka beserta audit arus silang dalam format singkat siap pakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Blok ringkasan 5 baris: parameter, $\pi_0/\pi_K$, $L/\mathrm{Var}(X)$, $\lambda_{\mathrm{eff}}/W$.</li>
    <li>dan status cek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Dokumentasi terstandar memudahkan perbandingan cepat ketika parameter berubah di skenario alternatif (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Cek arus silang puncak: $\lambda_4 \pi_4 = 6(0{,}1135) = 0{,}6810$ dan $\mu_5 \pi_5 = 8(0{,}0851) = 0{,}6808$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh catatan: 'Klinik $M/M/2/5$ ($\lambda=6, \mu=4$): $a=1{,}5$, $\rho=0{,}75$, $\pi_0=0{,}1793$, $\pi_5=0{,}0851$, $L=2{,}0060$, $W=0{,}3654$ jam ($W_q=6{,}9$ menit). Arus silang valid.' Latihan: tulis catatan serupa jika hanya $1$ dokter yang bertugas ($c=1, K=5$).</p>

  <h4>Batas Cakupan</h4>
<p>Format dapat disalin ke lembar kerja manajerial mana pun.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi template pencatatan akhir pada kajian kasus parkir Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Meninggalkan catatan tanpa menuliskan satuan waktu sehingga pembaca keliru membaca $0{,}3654$ sebagai menit.</p>

  <p><strong>Catatan:</strong> Menulis kedua satuan ($0{,}3654$ jam $\approx 21{,}9$ menit) menghilangkan segala ambiguitas.</p>
  </details>

<p><strong>Catatan:</strong> Studi kasus klinik menunjukkan bagaimana model $M/M/c/K$ langsung menghasilkan metrik layanan yang dapat ditindaklanjuti.</p>
</details>

<details>
<summary><h2>Bab 16: Menaksir jumlah mantap</h2></summary>
<p><em>Konteks bab:</em> Sebelum atau sesudah melakukan perhitungan penuh, seorang analis perlu mampu menaksir orde besar jumlah mantap $L$ dan peluang penuh $\pi_K$ secara cepat menggunakan pembanding sederhana.</p>
  <details>
  <summary><h3>A. Menggunakan model $M/M/\infty$ sebagai pembanding bawah antrean</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menaksir rata-rata unit sibuk dengan beban penawaran $a = \lambda/\mu$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi $a = \lambda/\mu$ sebagai estimasi dasar bila tidak ada penolakan atau antrean.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada kapasitas dan pelayan tak terbatas, rata-rata unit berada di sistem tepat sama dengan $a = \lambda/\mu$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk model parkir $M/M/K/K$: $L = a(1 - \pi_K) \le a$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada area parkir ($\lambda=12, \mu=2$), $a = 6$ langsung memberi tahu bahwa jumlah mobil terisi pasti sedikit di bawah $6$ (hasil eksak $K=8$ adalah $5{,}2687$, dan $K=10$ adalah $5{,}7411$). Latihan: taksir batas atas rata-rata mobil terisi jika $K=6$.</p>

  <h4>Batas Cakupan</h4>
<p>Untuk model dengan antrean ($c \lt K$), $L$ dapat melebihi $a$ karena memperhitungkan waktu tunggu.</p>

  <h4>Keterkaitan</h4>
<p>Menghubungkan Bab 5.B dan Bab 10.C dengan kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Memakai $a$ sebagai taksiran batas atas pada $M/M/1/K$ ketika sebenarnya banyak unit menunggu di antrean.</p>

  <p><strong>Catatan:</strong> Pada $M/M/c/K$, nilai $a$ lebih tepat dipakai sebagai taksiran jumlah pelayan sibuk, bukan total unit.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran batas $0 \le L \le K$ dan arah pergeseran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menerapkan saringan kewajaran aritmatika sebelum menerima angka hasil hitungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah $0$.</li>
    <li>batas atas $K$.</li>
    <li>dan posisi $L$ relatif terhadap $K/2$ untuk $\rho \lt 1$ vs $\rho \gt 1$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Karena distribusi seragam pada $\{0,\dots,K\}$ ($\rho=1$) memiliki $L = K/2$, pada $M/M/1/K$ berlaku $L \lt K/2$ saat $\rho \lt 1$ dan $L \gt K/2$ saat $\rho \gt 1$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Uji kilat $M/M/1/K$: $\rho \lt 1 \Rightarrow L \lt K/2$; $\rho = 1 \Rightarrow L = K/2$; $\rho \gt 1 \Rightarrow L \gt K/2$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/4$ ($K/2 = 2$): $\lambda=2, \mu=3$ memberi $L = 1{,}2417 \lt 2$; $\lambda=3, \mu=3$ memberi $L = 2{,}0000$; $\lambda=4, \mu=3$ memberi $L = 2{,}5557 \gt 2$. Latihan: cek kewajaran $L = 3{,}8576$ pada $M/M/1/6$ dengan $\lambda=5, \mu=4$ ($K/2=3$).</p>

  <h4>Batas Cakupan</h4>
<p>Aturan simetri $K/2$ ini khusus untuk $M/M/1/K$ dengan laju konstan.</p>

  <h4>Keterkaitan</h4>
<p>Memperkuat daftar periksa audit diri di Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
<p>Melaporkan $L = 4{,}5$ untuk sistem berkapasitas $K=4$.</p>

  <p><strong>Catatan:</strong> Hanya butuh 2 detik untuk mengecek apakah $L$ melampaui $K$ atau melanggar tanda $\rho - 1$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan batas atas peluang penuh dengan model terbuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menggunakan ekor $M/M/1$ atau $M/M/\infty$ sebagai indikator cepat apakah kapasitas $K$ terlalu sempit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan $\rho^K$ terhadap $\pi_K$ sebenarnya pada $M/M/1/K$ dan $P_{\mathrm{Pois}}(X \ge K)$ terhadap Erlang-B.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pemotongan ruang keadaan pada $K$ umumnya membuat peluang tepat di $K$ lebih kecil daripada peluang ekor tak terbatas $P(X \ge K)$ pada beban sama (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Contoh pembanding: pada $M/M/1/4$ ($\rho=2/3$), ekor terbuka $(2/3)^4 \approx 0{,}1975$, jauh di atas $\pi_4 \approx 0{,}0758$. Pada $M/M/\infty$ ($a=5$), $P(X \ge 8) \approx 0{,}1334$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: jika seorang perancang melihat bahwa dengan $a=6$ peluang $X \ge 8$ pada Poisson terbuka sudah di atas $25\%$, ia langsung tahu bahwa $K=8$ slot parkir pasti mengalami penolakan cukup tinggi (nilai eksak Erlang-B adalah $12{,}19\%$). Latihan: tafsirkan mengapa $K=10$ jauh lebih longgar ($4{,}31\%$).</p>

  <h4>Batas Cakupan</h4>
<p>Saringan ini bersifat aproksimatif untuk keputusan awal.</p>

  <h4>Keterkaitan</h4>
<p>Mengaitkan analisis ekor Bab 5.E ke praktik estimasi cepat.</p>

  <h4>Kesalahan umum</h4>
<p>Menggunakan nilai ekor terbuka sebagai angka final peluang penolakan di laporan resmi.</p>

  <p><strong>Catatan:</strong> Angka ekor terbuka bagus untuk pemeriksaan kilat, namun laporan resmi tetap wajib memakai normalisasi terpotong.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat selisih antara taksiran cepat dan nilai eksak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melatih kepekaan intuisi dengan membandingkan estimasi kasar terhadap hasil hitung penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan dua kolom: taksiran cepat vs hasil eksak dan penjelasan sebab selisihnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Kalibrasi intuisi terjadi ketika analis secara konsisten mencatat arah dan besar penyimpangan taksiran (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Selisih relatif = $|L_{\text{eksak}} - L_{\text{taksir}}| / L_{\text{eksak}}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada parkir $K=8, a=6$, taksiran $a=6$ meleset $+0{,}7313$ dari nilai eksak $5{,}2687$ (sekitar $13{,}9\%$), tepatnya karena $12{,}19\%$ mobil ditolak saat penuh. Latihan: hitung selisih relatif pada $K=10$ ($a=6$ vs $5{,}7411$).</p>

  <h4>Batas Cakupan</h4>
<p>Tidak memerlukan metode regresi koreksi.</p>

  <h4>Keterkaitan</h4>
<p>Mempersiapkan penulisan bagian pembahasan pada Bab 18.D.</p>

  <h4>Kesalahan umum</h4>
<p>Menganggap taksiran cepat selalu buruk karena tidak sama persis hingga empat desimal.</p>

  <p><strong>Catatan:</strong> Dalam perencanaan awal, akurasi dalam kisaran $10\%–15\%$ sudah cukup untuk memilih rentang kapasitas uji.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun laju pembanding untuk model berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menghitung secara cepat batas beban saat dua model memiliki $\lambda$ dan $\mu$ sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan versi sederhana $M/M/1$, $M/M/\infty$.</li>
    <li>dan $M/M/K/K$ dari satu set parameter.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Membandingkan ketiga model pada parameter sama memperjelas efek pembatasan pelayan dan kapasitas ruang (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Gunakan urutan: $M/M/\infty$ (tanpa antrean, tanpa batas) $\to$ $M/M/K/K$ (tanpa antrean, ada batas) $\to$ $M/M/c/K$ (ada antrean, ada batas).</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: untuk $\lambda=6, \mu=4$ ($a=1{,}5$), $M/M/\infty$ memiliki $L=1{,}5000$; $M/M/2/5$ memiliki $L=2{,}0060$ karena adanya antrean pasien di $3$ kursi tunggu. Latihan: hitung $L$ untuk $M/M/2/2$ pada parameter sama.</p>

  <h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi struktural antar-model.</p>

  <h4>Keterkaitan</h4>
<p>Menyatukan seluruh keluarga model dari Bab 5 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
<p>Membandingkan $M/M/1$ ($\rho=1{,}5$, tak stabil) langsung dengan $M/M/2/5$ tanpa menyebut bahwa $c$ berubah dari $1$ ke $2$.</p>

  <p><strong>Catatan:</strong> Pastikan jumlah pelayan $c$ dan batas $K$ selalu dicantumkan berdampingan saat membandingkan model.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keseimbangan menggunakan rasio efektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menerapkan cek $\rho_{\mathrm{eff}} = \lambda_{\mathrm{eff}} / (c\mu)$ sebagai pengukur kewajaran beban aktual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $\rho_{\mathrm{eff}} \le 1$.</li>
    <li>kesamaan $\lambda_{\mathrm{eff}} = \mu_{\mathrm{eff}}$.</li>
    <li>dan tafsiran kapasitas menganggur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Rasio utilisasi efektif $\rho_{\mathrm{eff}} = \lambda_{\mathrm{eff}}/(c\mu)$ selalu berada ketat di dalam $[0, 1]$ bahkan ketika $\rho = \lambda/(c\mu) \gt 1$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>$\rho_{\mathrm{eff}} = \frac{1}{c} \sum_{n=0}^{K} \min(n,c)\pi_n = \frac{\lambda(1-\pi_K)}{c\mu}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada $M/M/1/4$ dengan $\lambda=4, \mu=3$ ($\rho=1{,}3333 \gt 1$), utilisasi efektif adalah $\rho_{\mathrm{eff}} = 2{,}6889/3 \approx 0{,}8963$ (tepat sama dengan $1 - \pi_0 = 1 - 0{,}1037$). Latihan: hitung $\rho_{\mathrm{eff}}$ untuk klinik $M/M/2/5$ ($\lambda_{\mathrm{eff}}=5{,}4893, c\mu=8$).</p>

  <h4>Batas Cakupan</h4>
<p>Berlaku pada setiap sistem layanan stasioner dengan $c$ pelayan identik.</p>

  <h4>Keterkaitan</h4>
<p>Menguatkan Bab 2.D dan Bab 9.C.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira utilisasi pelayan dapat mencapai $133\%$ pada sistem berkapasitas terbatas.</p>

  <p><strong>Catatan:</strong> Tidak ada pelayan yang dapat bekerja melebihi $100\%$ waktunya; kelebihan beban berubah menjadi penolakan pelanggan.</p>
  </details>

<p><strong>Catatan:</strong> Taksiran cepat yang terkalibrasi berfungsi sebagai jaring pengaman yang ampuh terhadap kesalahan hitung.</p>
</details>

<details>
<summary><h2>Bab 17: Kelahiran-mati dan perencanaan</h2></summary>
<p><em>Konteks bab:</em> Bab ini menunjukkan bagaimana keluaran proses kelahiran-mati dipakai dalam pengambilan keputusan praktis: menambah pelayan, memperbesar ruang tunggu, atau mempercepat laju layanan.</p>
  <details>
  <summary><h3>A. Memilih antara menambah pelayan $c$ atau mempercepat $\mu$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Membandingkan dampak strategis dua tuas utama pengurangan waktu tunggu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak perubahan $c$ versus $\mu$ terhadap $\pi_0$, $L$, $W$.</li>
    <li>dan utilisasi efektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Menaikkan kecepatan pelayan $\mu$ memperpendek waktu layanan setiap unit sekaligus menurunkan beban $a$, sedangkan menambah pelayan $c$ hanya menjaga agar antrean tidak menumpuk saat $n \ge c$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pada kapasitas yang sama $c\mu$ (misal $1$ pelayan cepat $2\mu$ dibanding $2$ pelayan masing-masing $\mu$), sistem $1$ pelayan cepat biasanya menghasilkan waktu tunggu total $W$ lebih pendek karena tidak pernah terjadi satu pelayan menganggur saat masih ada antrean.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: bila klinik memiliki beban $\lambda=6$, dua dokter masing-masing $\mu=4$ memberi $W \approx 21{,}9$ menit (karena waktu layanan sendiri $15$ menit), sedangkan satu dokter super-cepat $\mu=8$ memberi waktu layanan rata-rata hanya $7{,}5$ menit sehingga total $W$ jauh lebih rendah. Latihan: bandingkan sisi praktis mengapa kecepatan satu dokter tetap terbatas oleh faktor manusia.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak membahas model biaya gaji atau ergonomi kerja secara mendalam.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan hasil Bab 8.C dan Bab 9.D.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira dua pelayan berkecepatan $\mu$ selalu identik kinerjanya dengan satu pelayan berkecepatan $2\mu$.</p>

  <p><strong>Catatan:</strong> Perbedaannya tampak paling jelas pada keadaan $n=1$: hanya satu pelayan aktif sehingga laju turun menjadi $\mu$, bukan $2\mu$.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa batas kapasitas agar penolakan di bawah target</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menentukan ukuran ruang minimum $K$ supaya peluang penuh $\pi_K$ berada di bawah ambang layanan (misal $5\%$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencarian bertahap $K = c.</li>
    <li>c+1.</li>
    <li>c+2, \dots$ hingga $\pi_K \le \alpha_{\text{target}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Target tingkat layanan (service level) untuk sistem penolakan dirumuskan sebagai syarat $\pi_K \le \alpha$ (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk model Erlang-B ($M/M/K/K$): cari bilangan bulat terkecil $K$ sehingga $B(K, a) \le \alpha$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada area parkir dengan beban $a = 6$ erlang, $K=8$ menghasilkan $B(8,6) \approx 0{,}1219$ (di atas target $5\%$), sedangkan $K=10$ menghasilkan $B(10,6) \approx 0{,}0431 \le 0{,}05$. Jadi minimal dibutuhkan $10$ slot parkir. Latihan: cek secara kualitatif apakah $K=9$ sudah cukup atau belum.</p>

  <h4>Batas Cakupan</h4>
<p>Optimisasi stokastik kontinu dan pemrograman dinamis berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung ke rekomendasi kebijakan pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Berhenti pada kapasitas pertama yang memenuhi $K \ge a$ ($K=6$) tanpa mengecek peluang pemblokiran.</p>

  <p><strong>Catatan:</strong> Ketika $K = a$, peluang pemblokiran masih sangat tinggi akibat fluktuasi acak kedatangan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan efek penambahan satu unit penyangga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menilai hukum hasil yang menurun (diminishing returns) saat memperbesar kapasitas $K$ atau jumlah teknisi $c$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih marginal $\Delta \pi_K$ dan $\Delta W$ dari penambahan setiap satu unit sumber daya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Pada sistem berbatas, manfaat marginal dari setiap tambahan ruang atau pelayan umumnya mengecil ketika kapasitas sudah jauh melampaui beban $a$ (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Bandingkan rasio penurunan risiko: $\Delta \pi_K = \pi_{K} - \pi_{K+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada perbaikan $N=3$ mesin ($\lambda=1, \mu=3$), dengan $c=1$ teknisi rata-rata mesin aktif sudah $1{,}9615$ dari $3$ mesin ($65{,}4\%$); menambah teknisi ke-$2$ membantu saat ada $2$–$3$ mesin rusak, tetapi akan sering menganggur saat $n \le 1$. Latihan: diskusikan kapan penambahan teknisi ke-$2$ menjadi layak.</p>

  <h4>Batas Cakupan</h4>
<p>Evaluasi kelayakan finansial memerlukan informasi pendapatan per jam mesin aktif.</p>

  <h4>Keterkaitan</h4>
<p>Menguatkan sensitivitas $\rho \to 1^-$ di Bab 9.D.</p>

  <h4>Kesalahan umum</h4>
<p>Terus menambah kapasitas hingga $\pi_K$ mendekati nol absolut tanpa menimbang pemanfaatan sumber daya.</p>

  <p><strong>Catatan:</strong> Dalam praktik, keseimbangan antara utilisasi wajar ($70\%–85\%$) dan peluang penolakan rendah adalah titik temu paling sehat.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat skenario perbandingan secara terstruktur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menyajikan alternatif keputusan dalam tabel ringkas satu baris per skenario.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib: Skenario, $c$, $K$, $\pi_K$, $L$, $\lambda_{\mathrm{eff}}$, $W$.</li>
    <li>dan $\rho_{\mathrm{eff}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Penyajian berdampingan memudahkan pemangku kepentingan membandingkan kompromi kinerja secara objektif (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pastikan seluruh skenario dievaluasi dengan nilai $\lambda$ dan $\mu$ yang sama persis kecuali parameter yang memang sedang diuji.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: pada area parkir $a=6$: baris $K=8$ memuat ($\pi_K=0{,}1219, L=5{,}2687$); baris $K=10$ memuat ($\pi_K=0{,}0431, L=5{,}7411$). Latihan: tambahkan baris perbandingan untuk $M/M/\infty$ ($\pi_K=0, L=6{,}0000$).</p>

  <h4>Batas Cakupan</h4>
<p>Format tabel berlaku baik untuk laporan kuliah maupun presentasi teknis singkat.</p>

  <h4>Keterkaitan</h4>
<p>Diterapkan pada penyusunan laporan akhir Bab 18.D.</p>

  <h4>Kesalahan umum</h4>
<p>Mengubah dua asumsi sekaligus antar-skenario sehingga sebab perubahan kinerja menjadi kabur.</p>

  <p><strong>Catatan:</strong> Ubah satu parameter per langkah agar efek setiap kebijakan dapat diukur secara bersih.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keseimbangan antara layanan dan pemanfaatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menjaga kesadaran bahwa menurunkan waktu tunggu selalu dibayar dengan penurunan utilisasi pelayan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Trade-off mendasar: $\rho_{\mathrm{eff}}$ tinggi menaikkan $W$.</li>
    <li>sementara $W$ sangat pendek menurunkan $\rho_{\mathrm{eff}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Teori antrean dan proses kelahiran-mati memformalkan ketegangan alami antara efisiensi biaya (utilisasi tinggi) dan mutu layanan (waktu tunggu rendah) (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk $M/M/1$: jika ingin $\rho_{\mathrm{eff}}$ naik dari $0{,}75$ ke $0{,}80$, maka rata-rata jumlah unit $L$ otomatis naik dari $3$ menjadi $4$ ($+33\%$).</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: seorang manajer menargetkan utilisasi $95\%$ sekaligus antrean sangat pendek; model $M/M/1$ langsung menunjukkan bahwa $\rho=0{,}95$ memicu $L = 19$ unit di sistem, mustahil pendek. Latihan: hitung nilai $L$ bila target utilisasi diturunkan ke $0{,}67$.</p>

  <h4>Batas Cakupan</h4>
<p>Tidak menggantikan pertimbangan kualitatif seperti kepuasan kerja staf.</p>

  <h4>Keterkaitan</h4>
<p>Menyiapkan narasi penutup rekomendasi yang realistis di Bab 18.</p>

  <h4>Kesalahan umum</h4>
<p>Menjanjikan utilisasi $100\%$ tanpa antrean dalam rencana operasional.</p>

  <p><strong>Catatan:</strong> Keterbatasan ini adalah hukum matematis stokastik, bukan sekadar kelemahan manajemen.</p>
  </details>

<p><strong>Catatan:</strong> Nilai terbesar proses kelahiran-mati terletak pada kemampuannya mengukur trade-off kapasitas secara transparan.</p>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus jumlah kendaraan di area parkir</h2></summary>
<p><em>Konteks bab:</em> Bab penutup ini menyajikan kajian kasus lengkap dari awal sampai laporan akhir untuk area parkir berkapasitas terbatas (model Erlang-B $M/M/K/K$), lengkap dengan evaluasi skenario perluasan $K=8$ ke $K=10$.</p>
  <details>
  <summary><h3>A. Membaca data kedatangan dan lama parkir kendaraan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menetapkan variabel keadaan $X(t)$, satuan jam, laju kedatangan $\lambda$, laju keluar per kendaraan $\mu$, serta kapasitas awal $K=8$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi lama parkir rata-rata $30$ menit menjadi $\mu = 2$/jam.</li>
    <li>penetapan beban $a=6$ erlang.</li>
    <li>dan aturan mobil penuh langsung pergi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Model area parkir tanpa jalur tunggu dalam ruangan merupakan penerapan klasik proses kelahiran-mati Erlang-B $M/M/K/K$ (Ross, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Parameter: $\lambda_n = 12$/jam untuk $n=0,\dots,7$, $\lambda_8 = 0$; $\mu_n = 2n$/jam untuk $n=1,\dots,8$, $\mu_0 = 0$; beban $a = \lambda/\mu = 12/2 = 6$ erlang.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: bila ada $n=4$ mobil terparkir, rata-rata laju keluar kolektif adalah $\mu_4 = 8$ mobil/jam (satu mobil keluar rata-rata tiap $7{,}5$ menit). Latihan: tentukan laju keluar kolektif saat seluruh $8$ slot terisi penuh.</p>

  <h4>Batas Cakupan</h4>
<p>Diasumsikan pengemudi yang mendapati area penuh langsung meninggalkan lokasi tanpa memutar mencari slot.</p>

  <h4>Keterkaitan</h4>
<p>Menggunakan kembali konsep laju proporsional Bab 2.B dan model Erlang-B Bab 5.D.</p>

  <h4>Kesalahan umum</h4>
<p>Menulis $\mu_n = 2$/jam konstan seolah-olah hanya ada satu pintu keluar yang menghambat seluruh mobil.</p>

  <p><strong>Catatan:</strong> Selama pintu keluar tidak macet, masing-masing mobil pergi sesuai lama urusannya sendiri sehingga laju total bersifat linear $n\mu$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung sebaran tunak $K=8$ dan pembanding $K=10$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Melakukan perhitungan lengkap $c_n = 6^n/n!$, jumlah parsial $S$, probabilitas $\pi_n$, $E[X]$, dan peluang penolakan $B(K,6)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel koefisien $c_0 \dots c_8$.</li>
    <li>perbandingan langsung terhadap kapasitas perluasan $K=10$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Normalisasi parsial deret eksponensial hingga suku ke-$K$ menghasilkan distribusi jumlah slot terisi dan peluang pemblokiran (Blitzstein &amp; Hwang, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Untuk $K=8$: $\pi_n = \frac{6^n/n!}{\sum_{j=0}^{8} 6^j/j!}$, dan $E[X] = a(1 - \pi_8)$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Hasil $K=8$: $\pi \approx [0{,}0029, 0{,}0176, 0{,}0527, 0{,}1053, 0{,}1580, 0{,}1896, 0{,}1896, 0{,}1625, 0{,}1219]$, dengan modus ganda di $n=5$ dan $n=6$, $E[X] \approx 5{,}2687$ slot, dan peluang penuh $\pi_8 \approx 0{,}1219$. Untuk $K=10$: $E[X] \approx 5{,}7411$ slot dan $\pi_{10} \approx 0{,}0431$. Latihan: verifikasi identitas $E[X] = 6(1-0{,}1219) \approx 5{,}2686$.</p>

  <h4>Batas Cakupan</h4>
<p>Evaluasi diasumsikan pada jam sibuk homogen.</p>

  <h4>Keterkaitan</h4>
<p>Menerapkan seluruh alat Tabel Laju Keadaan Bab 11 dan rumus Bab 5.D.</p>

  <h4>Kesalahan umum</h4>
<p>Menggunakan peluang $P(X=8)$ dari Poisson penuh ($e^{-6}6^8/8! \approx 0{,}1033$) alih-alih nilai terpotong $0{,}1219$.</p>

  <p><strong>Catatan:</strong> Peluang pemblokiran terpotong selalu sedikit lebih besar daripada nilai titik Poisson tak terpotong karena penyebutnya lebih kecil dari $e^a$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan dampak perluasan slot terhadap layanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menilai apakah penambahan $2$ slot (dari $8$ menjadi $10$) sudah memenuhi target layanan dan berapa kendaraan terselamatkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan penolakan dari $12{,}19\%$ menjadi $4{,}31\%$.</li>
    <li>kenaikan laju masuk efektif $\lambda_{\mathrm{eff}}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Kenaikan jumlah kendaraan terlayani per jam dihitung dari selisih laju masuk efektif kedua skenario (Karlin &amp; Taylor, 1975).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Pada $K=8$: $\lambda_{\mathrm{eff}} = 12(1-0{,}1219) \approx 10{,}5372$/jam. Pada $K=10$: $\lambda_{\mathrm{eff}} = 12(1-0{,}0431) \approx 11{,}4828$/jam.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh: penambahan $2$ slot menyelamatkan rata-rata sekitar $0{,}95$ kendaraan per jam ($11{,}48 - 10{,}54$), memangkas tingkat penolakan hampir dua pertiga (dari $12{,}19\%$ ke $4{,}31\%$), dan menempatkannya di bawah ambang $5\%$. Latihan: berapa persentase penurunan penolakan relatifnya?</p>

  <h4>Batas Cakupan</h4>
<p>Belum menghitung kelayakan biaya konstruksi lahan baru.</p>

  <h4>Keterkaitan</h4>
<p>Mengintegrasikan kerangka keputusan Bab 17.B dan 17.D.</p>

  <h4>Kesalahan umum</h4>
<p>Mengira kenaikan rata-rata terisi dari $5{,}27$ ke $5{,}74$ adalah pemborosan, padahal justru menunjukkan lebih banyak kendaraan tertampung.</p>

  <p><strong>Catatan:</strong> Selalu sajikan metrik $\pi_K$ dan $\lambda_{\mathrm{eff}}$ berdampingan dengan $E[X]$.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan kajian kasus yang siap dibaca</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Merangkai latar masalah, asumsi, tabel perbandingan, kesimpulan, dan batasan ke dalam satu laporan ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur laporan 4 bagian: Konteks &amp.</li>
    <li>Asumsi.</li>
    <li>Hasil Model $K=8$.</li>
    <li>Evaluasi $K=10$.</li>
    <li>Rekomendasi &amp.</li>
    <li>Batasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Laporan pemodelan stokastik yang kredibel memisahkan dengan tegas fakta data, asumsi distribusi, hasil numerik, serta keterbatasan model (Grimmett &amp; Stirzaker, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Sertakan catatan asumsi: kedatangan Poisson homogen $\lambda=12$/jam, lama parkir eksponensial rata-rata $30$ menit, dan tidak ada antrean menunggu di bahu jalan.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh ringkasan eksekutif: 'Dengan beban $6$ erlang, kapasitas $8$ slot menolak $12{,}19\%$ mobil ($1{,}46$ mobil/jam). Menambah kapasitas menjadi $10$ slot menurunkan penolakan ke $4{,}31\%$ ($0{,}52$ mobil/jam) dan meningkatkan rata-rata kendaraan terlayani menjadi $11{,}48$ mobil/jam.' Latihan: tambahkan satu paragraf batasan bila terjadi lonjakan akhir pekan.</p>

  <h4>Batas Cakupan</h4>
<p>Laporan ini sengaja ringkas agar mudah diadaptasi ke makalah atau presentasi.</p>

  <h4>Keterkaitan</h4>
<p>Menutup alur menyeluruh yang dimulai sejak perumusan model Bab 1.</p>

  <h4>Kesalahan umum</h4>
<p>Menyajikan angka $\pi_8$ tanpa menjelaskan asumsi eksponensial maupun jam pengamatan.</p>

  <p><strong>Catatan:</strong> Rekomendasi kebijakan yang baik selalu mencantumkan kondisi kapan hasil tersebut berlaku.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil akhir dan verifikasi arus silang kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
<p>Menutup kajian kasus dengan audit aritmatika akhir pada kedua skenario ($K=8$ dan $K=10$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek $\sum \pi_n = 1$.</li>
    <li>cek $E[X] = a(1-\pi_K)$.</li>
    <li>dan cek arus silang $\lambda_7\pi_7 = \mu_8\pi_8$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
<p>Verifikasi ganda memastikan seluruh angka yang diterbitkan dalam laporan bebas dari galat pembulatan maupun salin (Durrett, 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
<p>Uji arus silang di tepi batas $K=8$: $\lambda_7 \pi_7 = 12(0{,}1625) = 1{,}9500$ dan $\mu_8 \pi_8 = 16(0{,}1219) = 1{,}9504$.</p>

  <h4>Contoh &amp; latihan</h4>
<p>Contoh catatan audit: 'Skenario $K=8$: $\sum \pi_n = 1{,}0001$ (pembulatan 4 desimal), arus tepi $1{,}9500 \approx 1{,}9504$, $a(1-\pi_8)=5{,}2686 \approx E[X]=5{,}2687$. Valid.' Latihan: jalankan pemeriksaan serupa pada $n=5 \leftrightarrow 6$ ($\lambda_5\pi_5 = 12(0{,}1896) = 2{,}2752$, $\mu_6\pi_6 = 12(0{,}1896) = 2{,}2752$).</p>

  <h4>Batas Cakupan</h4>
<p>Selesai pada tingkat pemodelan kelahiran-mati dasar; untuk jaringan parkir multi-lantai rujuk cabang Matematika Terapan.</p>

  <h4>Keterkaitan</h4>
<p>Mengakhiri Buku 31 dengan disiplin audit penuh yang konsisten sejak Bab 4.F.</p>

  <h4>Kesalahan umum</h4>
<p>Melewatkan pencatatan cek akhir karena merasa proyek sudah selesai saat tabel terisi.</p>

  <p><strong>Catatan:</strong> Satu menit verifikasi akhir melindungi reputasi seluruh dokumen analisis.</p>
  </details>

<p><strong>Catatan:</strong> Kajian kasus area parkir merangkum seluruh perjalanan buku ini: dari mengamati laju perubahan satu per satu hingga merumuskan keputusan kapasitas berbasis bukti.</p>
</details>

<h2>Daftar Rujukan</h2>

<ul>
<li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman and Hall/CRC.</li>
<li>Durrett, R. (2019). <em>Probability: Theory and Examples</em> (5th ed.). Cambridge University Press.</li>
<li>Grimmett, G., &amp; Stirzaker, D. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press.</li>
<li>Karlin, S., &amp; Taylor, H. M. (1975). <em>A First Course in Stochastic Processes</em> (2nd ed.). Academic Press.</li>
<li>Ross, S. M. (2019). <em>Introduction to Probability Models</em> (12th ed.). Academic Press.</li>
</ul>
