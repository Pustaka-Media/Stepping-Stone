<h1>Penjadwalan Round-Robin dan Periode melalui Kongruensi</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> penjadwalan round-robin melalui kongruensi, siklus periode, serta konstruksi jadwal berpasangan; graf turnamen serta teori grafnya menjadi milik cabang Matematika Diskrit Buku 17-23, kongruensi dasarnya menjadi milik Buku 06-08, soal olimpiade terkaitnya menjadi milik Buku 37.</p>

<details>
<summary><h2>Bab 1: Gagasan jadwal round-robin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gagasan jadwal round-robin secara terstruktur melalui: Setiap peserta bertemu semua lawan tepat sekali, Membedakan putaran, pertandingan, dan jadwal, Konsep istirahat (bye) pada jumlah peserta ganjil, Kriteria keabsahan jadwal melalui uji balik, Mengapa aritmetik modulo menyelesaikan masalah secara otomatis. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Setiap peserta bertemu semua lawan tepat sekali</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan syarat kelengkapan dan tanpa ulangan pada turnamen sistem setengah kompetisi (SRR) dalam kerangka Gagasan jadwal round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat kelengkapan dan tanpa ulangan pada turnamen sistem setengah kompetisi (SRR) sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merumuskan syarat kelengkapan dan tanpa ulangan pada turnamen sistem setengah kompetisi (SRR).</li><li>Rumusan kunci: Pada turnamen Single Round-Robin (SRR) dengan $n$ peserta, setiap pasangan tak terurut $\{i, j\}$ ($i \neq j$) dijadwalkan....</li><li>Batas penerapan: Pengantar konsep SRR; perluasan ke dua putaran (DRR) dibahas pada Bab 8.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada turnamen <em>Single Round-Robin</em> (SRR) dengan $n$ peserta, setiap pasangan tak terurut $\{i, j\}$ ($i \neq j$) dijadwalkan bertanding tepat satu kali, dan tidak ada peserta bertanding dua kali dalam satu putaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan himpunan peserta $P = \{1, 2, \dots, n\}$, daftar seluruh pasangan unik $\{i, j\}$ dengan $i < j$, lalu partisi pasangan tersebut ke dalam putaran saling lepas $R_1, \dots, R_T$ sedemikian sehingga tiap $p \in P$ muncul maksimal sekali per putaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=4$ peserta ($1,2,3,4$), terdapat $6$ pasangan unik yang terbagi rapi dalam $3$ putaran: $R_1=\{1\text{-}4, 2\text{-}3\}$, $R_2=\{1\text{-}2, 3\text{-}4\}$, dan $R_3=\{1\text{-}3, 2\text{-}4\}$. Latihan: susun satu partisi serupa untuk $n=4$ dengan urutan putaran berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konsep SRR; perluasan ke dua putaran (DRR) dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini membuka fondasi seluruh buku dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap peserta boleh tampil dua kali dalam putaran yang sama selama tidak bertemu lawan yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan putaran, pertandingan, dan jadwal</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kerancuan istilah antara laga tunggal, satu hari pertandingan, dan keseluruhan turnamen dalam kerangka Gagasan jadwal round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kerancuan istilah antara laga tunggal, satu hari pertandingan, dan keseluruhan turnamen dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghindari kerancuan istilah antara laga tunggal, satu hari pertandingan, dan keseluruhan turnamen.</li><li>Rumusan kunci: Satu pertandingan adalah pasangan $\{i, j\}$; satu putaran adalah kumpulan pertandingan simultan tanpa irisan peserta;....</li><li>Batas penerapan: Terminologi standar penjadwalan; optimasi penempatan lapangan dibahas di Bab 9.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu <em>pertandingan</em> adalah pasangan $\{i, j\}$; satu <em>putaran</em> adalah kumpulan pertandingan simultan tanpa irisan peserta; sedangkan <em>jadwal</em> adalah barisan terurut seluruh putaran $(R_1, R_2, \dots, R_T)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan tiga besaran: jumlah pertandingan per putaran ($\lfloor n/2 \rfloor$), jumlah putaran minimum ($n-1$ untuk $n$ genap atau $n$ untuk $n$ ganjil), dan total pertandingan turnamen ($n(n-1)/2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada liga $6$ tim terdapat $3$ pertandingan per putaran, $5$ putaran, dan $15$ total pertandingan. Latihan: identifikasi ketiga besaran tersebut untuk liga $9$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Terminologi standar penjadwalan; optimasi penempatan lapangan dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah putaran dengan jumlah pertandingan per peserta pada turnamen $n$ ganjil.</p>

  </details>

  <details>
  <summary><h3>C. Konsep istirahat (bye) pada jumlah peserta ganjil</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa tepat satu peserta beristirahat tiap putaran saat $n$ ganjil dalam kerangka Gagasan jadwal round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa tepat satu peserta beristirahat tiap putaran saat $n$ ganjil serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menjelaskan mengapa tepat satu peserta beristirahat tiap putaran saat $n$ ganjil.</li><li>Rumusan kunci: Ketika $n$ ganjil, pasangan maksimal dalam satu putaran hanya $(n-1)/2$ laga sehingga tepat satu peserta tidak memperoleh....</li><li>Batas penerapan: Konsep <em>bye</em> satu putaran; keseimbangan jeda istirahat dibahas di Bab 7.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $n$ ganjil, pasangan maksimal dalam satu putaran hanya $(n-1)/2$ laga sehingga tepat satu peserta tidak memperoleh lawan; giliran istirahat ini disebut <em>bye</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu peserta bayangan (<em>dummy</em>) bernomor $n+1$ sehingga jumlah peserta menjadi genap, susun jadwal SRR untuk $n+1$ tim, lalu ubah setiap laga melawan tim bayangan menjadi <em>bye</em> bagi lawannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=5$, tambahkan tim bayangan $6$ dan pakai jadwal $n=6$: pada $R_1=\{1\text{-}6, 2\text{-}5, 3\text{-}4\}$, tim $1$ mendapat <em>bye</em> sementara $2\text{-}5$ dan $3\text{-}4$ bertanding. Latihan: tentukan siapa yang mendapat <em>bye</em> di setiap putaran untuk $n=5$ memakai jadwal Bab 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep <em>bye</em> satu putaran; keseimbangan jeda istirahat dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memberikan <em>bye</em> dua kali kepada satu peserta sementara peserta lain tidak pernah mendapat <em>bye</em>.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria keabsahan jadwal melalui uji balik</h3></summary>

  <p><strong>Catatan:</strong> Merancang audit dua syarat: tidak ada duplikasi lawan dan tidak ada bentrok dalam satu putaran dalam kerangka Gagasan jadwal round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang audit dua syarat: tidak ada duplikasi lawan dan tidak ada bentrok dalam satu putaran untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merancang audit dua syarat: tidak ada duplikasi lawan dan tidak ada bentrok dalam satu putaran.</li><li>Rumusan kunci: Jadwal dinyatakan sah (feasible) jika (1) tidak ada peserta muncul lebih dari sekali pada satu $R_t$, (2) tidak ada pasangan....</li><li>Batas penerapan: Audit kelengkapan dasar; metrik keadilan kandang-tandang ditambahkan di Bab 7.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal dinyatakan sah (<em>feasible</em>) jika (1) tidak ada peserta muncul lebih dari sekali pada satu $R_t$, (2) tidak ada pasangan $\{i,j\}$ muncul di lebih dari satu putaran, dan (3) total pasangan unik tepat $\binom{n}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan tabular: hitung frekuensi tiap peserta per baris putaran (wajib $\le 1$) dan tandai setiap pasangan di matriks segitiga atas $n \times n$ (wajib terisi tepat $1$ kali).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jadwal $n=4$, matriks segitiga atas memuat $6$ sel: $(1,2)$ di $R_2$, $(1,3)$ di $R_3$, $(1,4)$ di $R_1$, $(2,3)$ di $R_1$, $(2,4)$ di $R_3$, $(3,4)$ di $R_2$ — semua terisi tepat sekali. Latihan: uji keabsahan daftar $R_1=\{1\text{-}2,3\text{-}4\}, R_2=\{1\text{-}3,2\text{-}4\}, R_3=\{1\text{-}4,2\text{-}3\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit kelengkapan dasar; metrik keadilan kandang-tandang ditambahkan di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek total pertandingan sama dengan $\binom{n}{2}$ tanpa memeriksa bentrok dalam satu putaran.</p>

  </details>

  <details>
  <summary><h3>E. Mengapa aritmetik modulo menyelesaikan masalah secara otomatis</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan rotasi simetris metode lingkaran dengan kongruensi penjumlahan tetap dalam kerangka Gagasan jadwal round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan rotasi simetris metode lingkaran dengan kongruensi penjumlahan tetap lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghubungkan rotasi simetris metode lingkaran dengan kongruensi penjumlahan tetap.</li><li>Rumusan kunci: Dalam metode lingkaran (Circle Method, Lucas 1883 / Walecki), rotasi geometri pada poligon beraturan $m$ titik tepat ekuivalen....</li><li>Batas penerapan: Jembatan intuisi geometri ke aljabar kongruensi; bukti formalnya disajikan di Bab 5.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam metode lingkaran (<em>Circle Method</em>, Lucas 1883 / Walecki), rotasi geometri pada poligon beraturan $m$ titik tepat ekuivalen dengan penambahan konstanta $1 \pmod{m}$ pada setiap indeks peserta non-pusat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label $0, 1, \dots, m-1$ pada titik keliling poligon (dengan $m = n$ untuk $n$ ganjil atau $m = n-1$ untuk $n$ genap), lalu pasangkan pasangan simetris menggunakan $i + j \equiv r \pmod{m}$ untuk putaran $r = 0, \dots, m-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=5$ ($m=5$), putaran $r=0$ memasangkan $i+j \equiv 0 \pmod{5}$ yaitu $\{1,4\}$ dan $\{2,3\}$ dengan tim $0$ mendapat <em>bye</em>. Menambah semua indeks dengan $+1 \pmod{5}$ langsung menghasilkan putaran $r=2$. Latihan: geser pasangan putaran pertama sebesar $+1 \pmod{5}$ dua kali berturut-turut.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan intuisi geometri ke aljabar kongruensi; bukti formalnya disajikan di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 2. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira aturan $i+j \equiv r \pmod{n}$ juga langsung berlaku tanpa tim tetap saat $n$ genap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Banyaknya pertandingan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Banyaknya pertandingan secara terstruktur melalui: Rumus kombinasi $\binom{n}{2} = n(n-1)/2$, Total pertandingan Double Round-Robin (DRR), Jumlah laga per putaran dan batas bawah jumlah putaran, Menghitung jumlah laga dari selisih waktu dan kapasitas harian, Analisis pertumbuhan kuadratik $O(n^2)$ saat peserta bertambah, Variasi pembagian grup untuk menekan total laga. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Rumus kombinasi $\binom{n}{2} = n(n-1)/2$</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan total pertandingan SRR dari prinsip berhitung jabat tangan dalam kerangka Banyaknya pertandingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan total pertandingan SRR dari prinsip berhitung jabat tangan sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menurunkan total pertandingan SRR dari prinsip berhitung jabat tangan.</li><li>Rumusan kunci: Setiap dari $n$ peserta harus bertemu $n-1$ lawan berbeda.</li><li>Batas penerapan: Perhitungan SRR; sistem kandang-tandang ganda (DRR) dibahas pada Subbab B.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap dari $n$ peserta harus bertemu $n-1$ lawan berbeda. Karena pertandingan $A$ melawan $B$ sama dengan $B$ melawan $A$, hasil kali $n(n-1)$ wajib dibagi $2$, menghasilkan $T_{\text{laga}} = \frac{n(n-1)}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai $n$ ke $\frac{n(n-1)}{2}$; perhatikan salah satu dari $n$ atau $n-1$ selalu genap sehingga hasilnya dijamin bilangan bulat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=8$, $T_{\text{laga}} = 8 \times 7 / 2 = 28$; untuk $n=10$, $45$; untuk $n=12$, $66$. Latihan: hitung total pertandingan SRR untuk liga $16$ tim dan $20$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan SRR; sistem kandang-tandang ganda (DRR) dibahas pada Subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 1 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi $2$ sehingga menghitung setiap pertandingan dua kali pada sistem SRR.</p>

  </details>

  <details>
  <summary><h3>B. Total pertandingan Double Round-Robin (DRR)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung laga saat setiap pasangan bertemu dua kali (kandang dan tandang) dalam kerangka Banyaknya pertandingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung laga saat setiap pasangan bertemu dua kali (kandang dan tandang) sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung laga saat setiap pasangan bertemu dua kali (kandang dan tandang).</li><li>Rumusan kunci: Pada turnamen Double Round-Robin (DRR), setiap pasangan terurut $(i, j)$ ($i \neq j$) muncul tepat sekali: $i$ sebagai tuan....</li><li>Batas penerapan: Rumus DRR dasar; penjadwalan bercermin antar-paruh musim dirinci di Bab 8.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada turnamen <em>Double Round-Robin</em> (DRR), setiap pasangan terurut $(i, j)$ ($i \neq j$) muncul tepat sekali: $i$ sebagai tuan rumah dan $j$ sebagai tamu, sehingga $T_{\text{DRR}} = n(n-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah laga SRR lalu kalikan $2$, atau langsung hitung $n(n-1)$. Susun putaran kedua dengan membalik peran kandang-tandang dari setiap pasangan pada putaran pertama (jadwal bercermin / <em>mirrored</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: liga $8$ tim berformat DRR memuat $8 \times 7 = 56$ pertandingan dalam $14$ putaran; liga $20$ tim memuat $20 \times 19 = 380$ pertandingan dalam $38$ putaran. Latihan: tentukan total laga dan putaran DRR untuk $11$ peserta.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus DRR dasar; penjadwalan bercermin antar-paruh musim dirinci di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan jumlah putaran DRR untuk $n$ ganjil adalah $2n-2$ alih-alih $2n$.</p>

  </details>

  <details>
  <summary><h3>C. Jumlah laga per putaran dan batas bawah jumlah putaran</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa SRR selalu membutuhkan minimal $n-1$ (genap) atau $n$ (ganjil) putaran dalam kerangka Banyaknya pertandingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa SRR selalu membutuhkan minimal $n-1$ (genap) atau $n$ (ganjil) putaran dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membuktikan mengapa SRR selalu membutuhkan minimal $n-1$ (genap) atau $n$ (ganjil) putaran.</li><li>Rumusan kunci: Setiap putaran paling banyak menampung $\lfloor n/2 \rfloor$ pertandingan simultan.</li><li>Batas penerapan: Batas bawah teoretis untuk kapasitas lapangan tak terbatas; batasan lapangan dibahas di Bab 9.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap putaran paling banyak menampung $\lfloor n/2 \rfloor$ pertandingan simultan. Maka batas bawah jumlah putaran adalah $\lceil \binom{n}{2} / \lfloor n/2 \rfloor \rceil$, yang tepat sama dengan $n-1$ ($n$ genap) dan $n$ ($n$ ganjil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi total laga $\frac{n(n-1)}{2}$ dengan $\lfloor n/2 \rfloor$: saat $n=2k$, hasilnya $\frac{k(2k-1)}{k} = 2k-1 = n-1$; saat $n=2k+1$, hasilnya $\frac{k(2k+1)}{k} = 2k+1 = n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=9$, tiap putaran maksimal $4$ laga dan total $36$ laga, sehingga dibutuhkan minimal $36/4 = 9$ putaran. Latihan: buktikan tidak mungkin menyelesaikan liga $8$ tim dalam $6$ putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah teoretis untuk kapasitas lapangan tak terbatas; batasan lapangan dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jumlah putaran $n=9$ sama dengan $n-1=8$ karena mengabaikan pembulatan lantai $\lfloor 9/2 \rfloor = 4$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung jumlah laga dari selisih waktu dan kapasitas harian</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi total pertandingan SRR menjadi durasi turnamen dalam hari atau pekan dalam kerangka Banyaknya pertandingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi total pertandingan SRR menjadi durasi turnamen dalam hari atau pekan serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengonversi total pertandingan SRR menjadi durasi turnamen dalam hari atau pekan.</li><li>Rumusan kunci: Jika panitia hanya menyediakan $L$ pertandingan per hari ($L \le \lfloor n/2 \rfloor$), maka hari minimum yang diperlukan....</li><li>Batas penerapan: Estimasi durasi makro; pengisian slot harian terperinci dikerjakan di Bab 9.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika panitia hanya menyediakan $L$ pertandingan per hari ($L \le \lfloor n/2 \rfloor$), maka hari minimum yang diperlukan adalah $\lceil n(n-1)/(2L) \rceil$ bila peserta boleh bermain bebas atau minimal $\max(T, \lceil \binom{n}{2}/L \rceil)$ hari dengan $T = 2\lceil n/2 \rceil - 1$ bila tiap tim dibatasi maksimal $1$ laga per hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T = n(n-1)/2$, hitung slot harian efektif $S = \min(L, \lfloor n/2 \rfloor)$, lalu bagi $\lceil T / S \rceil$ untuk memperoleh batas bawah hari turnamen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=8$ ($T=28$) dengan hanya $2$ lapangan ($L=2$ laga/hari), waktu minimumnya $28/2 = 14$ hari (setiap putaran $4$ laga dipecah menjadi $2$ hari). Latihan: hitung durasi minimum untuk $n=10$ dengan $3$ lapangan aktif per hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi durasi makro; pengisian slot harian terperinci dikerjakan di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $3$ lapangan cukup untuk menyelesaikan $1$ putaran berisi $4$ laga dalam satu slot waktu.</p>

  </details>

  <details>
  <summary><h3>E. Analisis pertumbuhan kuadratik $O(n^2)$ saat peserta bertambah</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi tambahan laga saat $n$ bertambah $1$ atau digandakan dalam kerangka Banyaknya pertandingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tambahan laga saat $n$ bertambah $1$ atau digandakan untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengevaluasi tambahan laga saat $n$ bertambah $1$ atau digandakan.</li><li>Rumusan kunci: Menambah $1$ peserta baru pada turnamen $n$ peserta menambahkan tepat $n$ pertandingan baru (karena $\binom{n+1}{2} -....</li><li>Batas penerapan: Analisis skalabilitas format SRR dibanding sistem gugur.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambah $1$ peserta baru pada turnamen $n$ peserta menambahkan tepat $n$ pertandingan baru (karena $\binom{n+1}{2} - \binom{n}{2} = n$), sehingga pertumbuhan total pertandingan bersifat kuadratik terhadap $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selisih $\Delta T = (n+1)n/2 - n(n-1)/2 = n$. Bila $n$ digandakan dari $n$ menjadi $2n$, rasio laga menjadi $\frac{2n(2n-1)}{n(n-1)} \approx 4$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah peserta dari $8$ menjadi $9$ menambah tepat $8$ laga ($28 \to 36$); menggandakan dari $8$ menjadi $16$ melesatkan laga dari $28$ menjadi $120$ (lebih dari $4$ kali lipat!). Latihan: hitung lonjakan laga dari $12$ ke $14$ peserta.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis skalabilitas format SRR dibanding sistem gugur.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan jumlah tim hanya menggandakan jumlah total pertandingan.</p>

  </details>

  <details>
  <summary><h3>F. Variasi pembagian grup untuk menekan total laga</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan 1 grup besar SRR dengan $g$ grup kecil masing-masing berukuran $n/g$ dalam kerangka Banyaknya pertandingan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan 1 grup besar SRR dengan $g$ grup kecil masing-masing berukuran $n/g$ lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membandingkan 1 grup besar SRR dengan $g$ grup kecil masing-masing berukuran $n/g$.</li><li>Rumusan kunci: Jika $n$ peserta dibagi rata ke dalam $g$ grup berukuran $s = n/g$, total laga penyisihan grup turun menjadi $g \cdot....</li><li>Batas penerapan: Aplikasi hitung praktis sebelum merancang jadwal per grup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n$ peserta dibagi rata ke dalam $g$ grup berukuran $s = n/g$, total laga penyisihan grup turun menjadi $g \cdot \binom{s}{2} = \frac{n(n/g - 1)}{2}$, menghemat hampir faktor $g$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_{\text{grup}} = g \cdot \frac{s(s-1)}{2}$ dan bandingkan dengan $T_{\text{tunggal}} = \frac{n(n-1)}{2}$ untuk melihat persentase penghematan jadwal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $12$ tim dalam $1$ grup memerlukan $66$ laga ($11$ putaran). Jika dibagi ke $2$ grup isi $6$ tim, babak grup hanya memerlukan $2 \times 15 = 30$ laga ($5$ putaran) — hemat $54{,}5\%$. Latihan: hitung total laga bila $12$ tim dibagi ke $3$ grup isi $4$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi hitung praktis sebelum merancang jadwal per grup.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 3. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan jumlah laga satu grup dengan banyaknya grup $g$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Menyusun jadwal peserta genap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menyusun jadwal peserta genap secara terstruktur melalui: Menetapkan satu peserta jangkar (pivot) tetap, Memasangkan sisa peserta dengan $i + j \equiv r \pmod{n-1}$, Metode lingkaran (geser searah jarum jam), Jadwal lengkap $n=4$ dan $n=6$ sebagai templat dasar, Penetapan peran tuan rumah dan tamu secara bergantian. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menetapkan satu peserta jangkar (pivot) tetap</h3></summary>

  <p><strong>Catatan:</strong> Membangun struktur $n-1$ putaran dengan mengunci satu posisi $\infty$ dalam kerangka Menyusun jadwal peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun struktur $n-1$ putaran dengan mengunci satu posisi $\infty$ sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membangun struktur $n-1$ putaran dengan mengunci satu posisi $\infty$.</li><li>Rumusan kunci: Untuk $n = 2k$ genap, pilih satu peserta (misalnya tim $n$, sering diberi simbol $\infty$) sebagai jangkar tetap, sedangkan $m....</li><li>Batas penerapan: Setup jangkar tetap untuk seluruh $n$ genap; tidak mencakup modifikasi non-siklis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n = 2k$ genap, pilih satu peserta (misalnya tim $n$, sering diberi simbol $\infty$) sebagai jangkar tetap, sedangkan $m = n-1$ peserta lainnya $\{0, 1, \dots, m-1\}$ bergerak mengelilingi lingkaran modulo $m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan himpunan dinamis $Z_m = \{0, 1, \dots, n-2\}$ ($m$ selalu ganjil!). Pada setiap putaran $r \in Z_m$, pasangkan jangkar $n$ dengan satu-satunya peserta $i$ yang memenuhi $2i \equiv r \pmod{m}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=6$ ($m=5$), jangkar adalah tim $6$. Putaran $r=0$: $2i \equiv 0 \pmod{5} \implies i=0$ (tim $1$ melawan $6$). Putaran $r=1$: $2i \equiv 1 \pmod{5} \implies i=3$ (tim $4$ melawan $6$). Latihan: cari lawan tim $8$ pada $R_1, R_2, R_3$ untuk $n=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Setup jangkar tetap untuk seluruh $n$ genap; tidak mencakup modifikasi non-siklis.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 2 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Ikut memutar tim jangkar bersama peserta lain sehingga menghasilkan pasangan berulang.</p>

  </details>

  <details>
  <summary><h3>B. Memasangkan sisa peserta dengan $i + j \equiv r \pmod{n-1}$</h3></summary>

  <p><strong>Catatan:</strong> Mengisi $(n-2)/2$ pertandingan lainnya pada setiap putaran dalam kerangka Menyusun jadwal peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisi $(n-2)/2$ pertandingan lainnya pada setiap putaran sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengisi $(n-2)/2$ pertandingan lainnya pada setiap putaran.</li><li>Rumusan kunci: Setelah satu peserta bertemu jangkar, sisa $m-1 = n-2$ peserta terbagi menjadi $(n-2)/2$ pasangan unik $\{i, j\}$ yang....</li><li>Batas penerapan: Konstruksi inti putaran genap dengan aturan penjumlahan modulo $m$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah satu peserta bertemu jangkar, sisa $m-1 = n-2$ peserta terbagi menjadi $(n-2)/2$ pasangan unik $\{i, j\}$ yang memenuhi $i + j \equiv r \pmod{m}$ dengan $i \neq j$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap $i \in \{0, \dots, m-1\}$, hitung $j = (r - i) \bmod m$. Bila $j = i$, pasangkan dengan jangkar $n$; bila $i < j$, catat pertandingan $(i+1, j+1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=6$ ($m=5$) putaran $r=0$: pasangan $1+4=5\equiv 0$ (tim $2\text{-}5$) dan $2+3=5\equiv 0$ (tim $3\text{-}4$), ditambah $1\text{-}6$. Total: $1\text{-}6, 2\text{-}5, 3\text{-}4$. Latihan: susun putaran $r=2$ untuk $n=6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi inti putaran genap dengan aturan penjumlahan modulo $m$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $j = (r + i) \bmod m$ alih-alih $(r - i) \bmod m$, sehingga gagal menghasilkan pasangan simetris.</p>

  </details>

  <details>
  <summary><h3>C. Metode lingkaran (geser searah jarum jam)</h3></summary>

  <p><strong>Catatan:</strong> Memvisualisasikan pemetaan aljabar sebagai rotasi meja persegi panjang dua baris dalam kerangka Menyusun jadwal peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan pemetaan aljabar sebagai rotasi meja persegi panjang dua baris dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memvisualisasikan pemetaan aljabar sebagai rotasi meja persegi panjang dua baris.</li><li>Rumusan kunci: Susun $n$ tim dalam dua baris sejajar berisi $n/2$ kolom.</li><li>Batas penerapan: Representasi visual yang setara dengan aturan kongruensi Subbab B.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Susun $n$ tim dalam dua baris sejajar berisi $n/2$ kolom. Kunci posisi kiri atas (tim $n$ atau $1$), lalu geser seluruh $n-1$ tim sisanya satu langkah searah jarum jam pada setiap putaran berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan setiap tim di baris atas dengan tim tepat di bawahnya pada kolom yang sama untuk membentuk satu putaran, lalu lakukan rotasi satu langkah pada $n-1$ posisi dinamis hingga $n-1$ putaran selesai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=4$, baris awal $[4, 2]$ di atas $[1, 3]$ memberi $4\text{-}1, 2\text{-}3$. Geser searah jarum jam (kunci $4$): $[4, 1]$ di atas $[3, 2]$ memberi $4\text{-}3, 1\text{-}2$. Geser lagi: $[4, 3]$ di atas $[2, 1]$ memberi $4\text{-}2, 3\text{-}1$. Latihan: terapkan metode dua baris ini untuk $n=6$.</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi visual yang setara dengan aturan kongruensi Subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser arah putaran baris atas dan bawah secara berlawanan sehingga posisi bertumpuk.</p>

  </details>

  <details>
  <summary><h3>D. Jadwal lengkap $n=4$ dan $n=6$ sebagai templat dasar</h3></summary>

  <p><strong>Catatan:</strong> Mendokumentasikan dua jadwal kecil terverifikasi untuk latihan cepat dalam kerangka Menyusun jadwal peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan dua jadwal kecil terverifikasi untuk latihan cepat serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mendokumentasikan dua jadwal kecil terverifikasi untuk latihan cepat.</li><li>Rumusan kunci: Jadwal kanonik $n=4$ memuat $3$ putaran ($6$ laga) dan jadwal $n=6$ memuat $5$ putaran ($15$ laga).</li><li>Batas penerapan: Templat kecil terverifikasi; kajian $n=8$ lengkap dibahas di Bab 18.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal kanonik $n=4$ memuat $3$ putaran ($6$ laga) dan jadwal $n=6$ memuat $5$ putaran ($15$ laga). Keduanya merupakan 1-faktorisasi kanonik dari graf lengkap $K_4$ dan $K_6$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan fungsi modulo $m = n-1$ untuk $r = 0, 1, \dots, m-1$ dan tampilkan dalam bentuk baris per putaran agar mudah diaudit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=6$, $R_1$: 1&ndash;6, 2&ndash;5, 3&ndash;4; $R_2$: 1&ndash;2, 3&ndash;5, 4&ndash;6; $R_5$: 1&ndash;5, 2&ndash;4, 3&ndash;6. Latihan: tuliskan lengkap $R_3$ dan $R_4$ untuk $n=6$ lalu cek semua $15$ pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Templat kecil terverifikasi; kajian $n=8$ lengkap dibahas di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin satu baris putaran dengan urutan terbalik tanpa memeriksa apakah pasangan berulang.</p>

  </details>

  <details>
  <summary><h3>E. Penetapan peran tuan rumah dan tamu secara bergantian</h3></summary>

  <p><strong>Catatan:</strong> Mengubah pasangan tak terurut $\{i,j\}$ menjadi laga terarah $(i \to j)$ dalam kerangka Menyusun jadwal peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah pasangan tak terurut $\{i,j\}$ menjadi laga terarah $(i \to j)$ untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengubah pasangan tak terurut $\{i,j\}$ menjadi laga terarah $(i \to j)$.</li><li>Rumusan kunci: Pada setiap putaran $r$, pasangan yang melibatkan jangkar $n$ bergantian menjadi kandang dan tandang sesuai paritas $r$.</li><li>Batas penerapan: Aturan orientasi kandang-tandang kanonik; analisis <em>break</em> dibahas di Bab 7.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap putaran $r$, pasangan yang melibatkan jangkar $n$ bergantian menjadi kandang dan tandang sesuai paritas $r$. Untuk pasangan non-jangkar $\{i, j\}$, atur agar selisih posisi $(j-i) \bmod m$ menentukan siapa tuan rumah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan klasik de Werra: untuk $i, j \in Z_m$ berbeda, jika $i + j$ genap beri kandang ke yang lebih kecil, dan jika $i + j$ ganjil beri kandang ke yang lebih besar; untuk jangkar $n$, beri kandang di putaran genap dan tandang di putaran ganjil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=6$, tim $6$ (jangkar) bermain kandang di $R_1, R_3, R_5$ dan tandang di $R_2, R_4$, sehingga total $3$ kandang dan $2$ tandang (selisih maksimum hanya $1$!). Latihan: terapkan aturan kandang-tandang ini pada $n=4$ dan hitung jumlah kandang tiap tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan orientasi kandang-tandang kanonik; analisis <em>break</em> dibahas di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 4. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan semua pasangan dengan tim berlabel kecil selalu sebagai tuan rumah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Menyusun jadwal peserta ganjil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menyusun jadwal peserta ganjil secara terstruktur melalui: Menambah peserta bayangan (dummy) menjadi n+1 genap, Konstruksi langsung $i + j \equiv r \pmod{n}$ tanpa dummy, Membuktikan setiap peserta mendapat bye tepat sekali, Jadwal lengkap $n=5$ dan $n=7$ sebagai rujukan, Menjadikan jadwal $n$ ganjil berpola kandang-tandang seimbang sempurna. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menambah peserta bayangan (dummy) menjadi n+1 genap</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi masalah ganjil $n$ ke masalah genap $n+1$ yang sudah dikuasai dalam kerangka Menyusun jadwal peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi masalah ganjil $n$ ke masalah genap $n+1$ yang sudah dikuasai lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengonversi masalah ganjil $n$ ke masalah genap $n+1$ yang sudah dikuasai.</li><li>Rumusan kunci: Jika $n$ ganjil, definisikan $n' = n + 1$ yang genap.</li><li>Batas penerapan: Reduksi standar ganjil ke genap; konstruksi langsung modulo $n$ di Subbab B.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $n$ ganjil, definisikan $n' = n + 1$ yang genap. Jadwal SRR untuk $n'$ peserta otomatis menghasilkan $n' - 1 = n$ putaran, dengan setiap peserta asli bertemu peserta bayangan tepat satu kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan konstruksi genap Bab 3 pada $n' = n+1$ dengan menjadikan peserta bayangan sebagai jangkar $\infty$. Pada akhir proses, hapus seluruh laga melawan $\infty$ dan tandai lawannya sebagai penerima <em>bye</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=5$, pakai jadwal $n=6$ dan anggap tim $6$ sebagai <em>bye</em>: di $R_1$ ($1\text{-}6, 2\text{-}5, 3\text{-}4$) maka tim $1$ istirahat; di $R_2$ ($1\text{-}2, 3\text{-}5, 4\text{-}6$) maka tim $4$ istirahat. Latihan: turunkan jadwal $n=7$ dari jadwal $n=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi standar ganjil ke genap; konstruksi langsung modulo $n$ di Subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 3 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan tim bayangan di posisi dinamis tanpa melacak siapa yang beristirahat tiap putaran.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi langsung $i + j \equiv r \pmod{n}$ tanpa dummy</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan fakta bahwa $n$ ganjil sehingga invers $2^{-1} \bmod n$ selalu ada dalam kerangka Menyusun jadwal peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan fakta bahwa $n$ ganjil sehingga invers $2^{-1} \bmod n$ selalu ada sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memanfaatkan fakta bahwa $n$ ganjil sehingga invers $2^{-1} \bmod n$ selalu ada.</li><li>Rumusan kunci: Karena $n$ ganjil, $\gcd(2, n) = 1$.</li><li>Batas penerapan: Metode langsung tanpa tim bayangan berbasis sifat invers $2$ modulo bilangan ganjil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $n$ ganjil, $\gcd(2, n) = 1$. Untuk setiap putaran $r \in \{0, 1, \dots, n-1\}$, kongruensi $2i \equiv r \pmod{n}$ memiliki tepat satu solusi $i$, yang langsung menjadi peserta penerima <em>bye</em>!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap $r = 0, \dots, n-1$: (1) tentukan penerima <em>bye</em> $b = (r \cdot (n+1)/2) \bmod n$; (2) pasangkan sisa peserta dengan $j = (r - i) \bmod n$ untuk $i \neq b$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=7$ ($(n+1)/2 = 4$), di putaran $r=1$ (label $R_2$): $b = 1 \cdot 4 \bmod 7 = 4$ (tim $5$ <em>bye</em>), dan sisa pasangan adalah $1\text{-}2, 3\text{-}7, 4\text{-}6$. Latihan: tentukan penerima <em>bye</em> di semua $7$ putaran untuk $n=7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode langsung tanpa tim bayangan berbasis sifat invers $2$ modulo bilangan ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $2^{-1} \equiv (n+1)/2 \pmod{n}$ saat $n$ genap (tidak terdefinisi!).</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan setiap peserta mendapat bye tepat sekali</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan fungsi $r \mapsto 2^{-1} r \bmod n$ merupakan bijeksi pada $Z_n$ dalam kerangka Menyusun jadwal peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan fungsi $r \mapsto 2^{-1} r \bmod n$ merupakan bijeksi pada $Z_n$ sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menunjukkan fungsi $r \mapsto 2^{-1} r \bmod n$ merupakan bijeksi pada $Z_n$.</li><li>Rumusan kunci: Jika dua putaran berbeda $r_1, r_2$ memberi bye kepada peserta $b$ yang sama, maka $2b \equiv r_1 \equiv r_2 \pmod{n}$,....</li><li>Batas penerapan: Bukti formal keadilan distribusi <em>bye</em> pada metode kongruensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua putaran berbeda $r_1, r_2$ memberi <em>bye</em> kepada peserta $b$ yang sama, maka $2b \equiv r_1 \equiv r_2 \pmod{n}$, kontradiksi. Oleh karena itu setiap peserta pasti beristirahat tepat satu kali selama turnamen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pemetaan $b(r) = 2^{-1} r \bmod n$ dan tunjukkan bahwa untuk setiap peserta $b \in Z_n$, ia tepat beristirahat pada putaran $r = 2b \bmod n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=5$, urutan penerima <em>bye</em> (label tim $1..5$) pada $R_1..R_5$ adalah $(1, 4, 2, 5, 3)$ — permutasi sempurna dari $\{1,2,3,4,5\}$! Latihan: tulis urutan penerima <em>bye</em> untuk $n=9$ dan pastikan tidak ada pengulangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti formal keadilan distribusi <em>bye</em> pada metode kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira urutan penerima <em>bye</em> selalu berurutan $1, 2, 3, 4, 5$ padahal melompat kelipatan $2^{-1}$.</p>

  </details>

  <details>
  <summary><h3>D. Jadwal lengkap $n=5$ dan $n=7$ sebagai rujukan</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan contoh utuh turnamen kecil ganjil yang telah diverifikasi Python dalam kerangka Menyusun jadwal peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan contoh utuh turnamen kecil ganjil yang telah diverifikasi Python dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyediakan contoh utuh turnamen kecil ganjil yang telah diverifikasi Python.</li><li>Rumusan kunci: Jadwal $n=5$ memuat $5$ putaran ($10$ laga, $5$ bye), dan jadwal $n=7$ memuat $7$ putaran ($21$ laga, $7$ bye).</li><li>Batas penerapan: Rujukan terverifikasi turnamen ganjil skala kecil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal $n=5$ memuat $5$ putaran ($10$ laga, $5$ <em>bye</em>), dan jadwal $n=7$ memuat $7$ putaran ($21$ laga, $7$ <em>bye</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan kolom Putaran, Pasangan Bertanding, dan Tim <em>Bye</em> secara terpisah agar mudah dibaca panitia lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=5$ lengkap: $R_1$: 2&ndash;5, 3&ndash;4 (<em>bye</em> 1); $R_2$: 1&ndash;2, 3&ndash;5 (<em>bye</em> 4); $R_3$: 1&ndash;3, 4&ndash;5 (<em>bye</em> 2); $R_4$: 1&ndash;4, 2&ndash;3 (<em>bye</em> 5); $R_5$: 1&ndash;5, 2&ndash;4 (<em>bye</em> 3). Latihan: lengkapi $R_3$ sampai $R_6$ untuk $n=7$ dari contoh Bab 4B.</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan terverifikasi turnamen ganjil skala kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan tim <em>bye</em> sehingga peserta bingung apakah ia libur atau salah jadwal.</p>

  </details>

  <details>
  <summary><h3>E. Menjadikan jadwal $n$ ganjil berpola kandang-tandang seimbang sempurna</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa untuk $n$ ganjil, setiap tim tepat bermain $(n-1)/2$ kandang dan $(n-1)/2$ tandang dalam kerangka Menyusun jadwal peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa untuk $n$ ganjil, setiap tim tepat bermain $(n-1)/2$ kandang dan $(n-1)/2$ tandang serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menunjukkan bahwa untuk $n$ ganjil, setiap tim tepat bermain $(n-1)/2$ kandang dan $(n-1)/2$ tandang.</li><li>Rumusan kunci: Karena setiap tim memainkan $n-1$ laga (bilangan genap!), jumlah laga kandang dan tandang bisa dibuat tepat sama untuk seluruh....</li><li>Batas penerapan: Keseimbangan kandang-tandang sempurna untuk $n$ ganjil (de Werra, 1981).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap tim memainkan $n-1$ laga (bilangan genap!), jumlah laga kandang dan tandang bisa dibuat <em>tepat sama</em> untuk seluruh peserta tanpa satu pun selisih!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap pasangan $\{i, j\}$ pada putaran $r$ ($i, j \in Z_n$), hitung selisih siklis $d = (j - i) \bmod n$. Jika $1 \le d \le (n-1)/2$, tetapkan $i$ sebagai tuan rumah; selain itu $j$ sebagai tuan rumah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=5$ ($(n-1)/2 = 2$), tim $0$ menjadi tuan rumah saat melawan $d \in \{1, 2\}$ (tim $1$ dan $2$) dan bertandang saat melawan tim $3$ dan $4$ — tepat $2$ kandang dan $2$ tandang bagi setiap tim! Latihan: verifikasi keseimbangan kandang-tandang untuk $n=7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Keseimbangan kandang-tandang sempurna untuk $n$ ganjil (de Werra, 1981).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 5. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keseimbangan sempurna $50:50$ bisa tercapai pada SRR dengan jumlah tim genap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Peran kongruensi pada putaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peran kongruensi pada putaran secara terstruktur melalui: Fungsi pasangan $g(r, i) \equiv r - i \pmod{m}$ sebagai involusi, Mengapa setiap tim bertemu lawan berbeda di tiap putaran, Menggeser indeks putaran dengan urutan permutasi $\sigma$, Peran syarat $\gcd(2, m) = 1$ dan kegagalan bila $m$ genap, Representasi modular alternatif melalui selisih $(j - i) \equiv d \pmod{n}$, Mengonversi indeks $0$-based ke label tim $1$-based. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Fungsi pasangan $g(r, i) \equiv r - i \pmod{m}$ sebagai involusi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan sifat simetris $g(r, g(r, i)) = i$ untuk setiap putaran $r$ dalam kerangka Peran kongruensi pada putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat simetris $g(r, g(r, i)) = i$ untuk setiap putaran $r$ untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membuktikan sifat simetris $g(r, g(r, i)) = i$ untuk setiap putaran $r$.</li><li>Rumusan kunci: Untuk setiap putaran tetap $r \in Z_m$, fungsi lawan $g_r(i) = (r - i) \bmod m$ bersifat involusi: bila $i$ melawan $j$, maka....</li><li>Batas penerapan: Fondasi aljabar fungsi lawan satu putaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap putaran tetap $r \in Z_m$, fungsi lawan $g_r(i) = (r - i) \bmod m$ bersifat involusi: bila $i$ melawan $j$, maka $j = r - i \implies g_r(j) = r - (r - i) = i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $g_r(i)$ kembali ke dalam $g_r$: $g_r(g_r(i)) \equiv r - (r - i) \equiv i \pmod{m}$. Sifat ini menjamin tidak pernah ada pasangan searah yang bertentangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $m=7, r=3$: $g_3(1) = 2$ dan $g_3(2) = 1$; $g_3(5) = 5$ (titik tetap, <em>bye</em> atau jangkar). Latihan: uji sifat involusi pada $m=9, r=4$ untuk seluruh $i \in Z_9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fondasi aljabar fungsi lawan satu putaran.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 4 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi geser $g_r(i) = (i + r) \bmod m$ yang bukan involusi (tidak simetris!).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa setiap tim bertemu lawan berbeda di tiap putaran</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan $g_{r_1}(i) = g_{r_2}(i) \implies r_1 = r_2$ dalam kerangka Peran kongruensi pada putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan $g_{r_1}(i) = g_{r_2}(i) \implies r_1 = r_2$ lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membuktikan $g_{r_1}(i) = g_{r_2}(i) \implies r_1 = r_2$.</li><li>Rumusan kunci: Untuk tim tetap $i$, bila $i$ bertemu lawan yang sama pada putaran $r_1$ dan $r_2$, maka $r_1 - i \equiv r_2 - i \pmod{m}$,....</li><li>Batas penerapan: Bukti tidak adanya duplikasi lawan antarputaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tim tetap $i$, bila $i$ bertemu lawan yang sama pada putaran $r_1$ dan $r_2$, maka $r_1 - i \equiv r_2 - i \pmod{m}$, yang langsung menghasilkan $r_1 \equiv r_2 \pmod{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pencoretan $-i$ di kedua sisi kongruensi untuk menunjukkan $r \mapsto g_r(i)$ adalah bijeksi antara putaran dan lawan (termasuk jangkar/<em>bye</em> saat $r \equiv 2i$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=5$ dan tim $i=2$, nilai $g_r(2)$ saat $r=0,1,2,3,4$ berturut-turut adalah $(3, 4, 0, 1, 2)$ — semua $5$ nilai berbeda tepat satu kali! Latihan: tulis barisan $g_r(3)$ untuk $m=7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti tidak adanya duplikasi lawan antarputaran.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencocokan titik tetap $g_r(i)=i$ sebagai pertemuan dengan jangkar/<em>bye</em>.</p>

  </details>

  <details>
  <summary><h3>C. Menggeser indeks putaran dengan urutan permutasi $\sigma$</h3></summary>

  <p><strong>Catatan:</strong> Mengubah urutan hari pertandingan tanpa merusak keabsahan SRR dalam kerangka Peran kongruensi pada putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah urutan hari pertandingan tanpa merusak keabsahan SRR sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengubah urutan hari pertandingan tanpa merusak keabsahan SRR.</li><li>Rumusan kunci: Karena setiap putaran $R_r$ independen terhadap urutan waktu dalam hal kelengkapan pasangan, sembarang permutasi $\sigma$ atas....</li><li>Batas penerapan: Manipulasi urutan putaran untuk optimasi istirahat dan siaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap putaran $R_r$ independen terhadap urutan waktu dalam hal kelengkapan pasangan, sembarang permutasi $\sigma$ atas $\{0, 1, \dots, m-1\}$ menghasilkan jadwal SRR sah baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan jadwal baru $R'_t = R_{\sigma(t)}$ misalnya dengan menggeser putaran berjarak $s$ koprima terhadap $m$: $\sigma(t) = (s \cdot t) \bmod m$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $m=7$ dan langkah $s=2$ ($\gcd(2,7)=1$), urutan putaran menjadi $(0, 2, 4, 6, 1, 3, 5)$ yang sering dipakai untuk memperbaiki pola kandang-tandang. Latihan: buat permutasi putaran $m=5$ dengan langkah $s=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Manipulasi urutan putaran untuk optimasi istirahat dan siaran.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih langkah $s$ yang tidak koprima dengan $m$ (mis. $s=3$ pada $m=6$) sehingga ada putaran hilang dan berulang.</p>

  </details>

  <details>
  <summary><h3>D. Peran syarat $\gcd(2, m) = 1$ dan kegagalan bila $m$ genap</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis mengapa aturan $i+j \equiv r \pmod{m}$ rusak saat $m$ genap dalam kerangka Peran kongruensi pada putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa aturan $i+j \equiv r \pmod{m}$ rusak saat $m$ genap sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menganalisis mengapa aturan $i+j \equiv r \pmod{m}$ rusak saat $m$ genap.</li><li>Rumusan kunci: Jika $m$ genap, persamaan $2i \equiv r \pmod{m}$ tidak memiliki solusi saat $r$ ganjil, dan memiliki dua solusi ($i$ dan $i +....</li><li>Batas penerapan: Batas struktural aturan kongruensi penjumlahan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $m$ genap, persamaan $2i \equiv r \pmod{m}$ tidak memiliki solusi saat $r$ ganjil, dan memiliki <em>dua</em> solusi ($i$ dan $i + m/2$) saat $r$ genap. Akibatnya jadwal kehilangan sifat tunggal <em>bye</em>/jangkar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan pada $m=6$: untuk $r=0$, baik $i=0$ maupun $i=3$ memenuhi $2i \equiv 0 \pmod{6}$ sehingga ada dua titik tetap; untuk $r=1$, tidak ada titik tetap sama sekali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $m=6$ gagal menghasilkan 1-faktorisasi sempurna lewat $i+j \equiv r \pmod{6}$ karena $\gcd(2,6)=2$. Itu sebabnya untuk $n=6$ tim kita wajib memakai $m=n-1=5$ (ganjil!). Latihan: periksa solusi $2i \equiv r \pmod{8}$ untuk $r=0,1,2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas struktural aturan kongruensi penjumlahan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memasang $i+j \equiv r \pmod{n}$ langsung pada $n$ genap.</p>

  </details>

  <details>
  <summary><h3>E. Representasi modular alternatif melalui selisih $(j - i) \equiv d \pmod{n}$</h3></summary>

  <p><strong>Catatan:</strong> Memahami metode putaran berbasis jarak melingkar tetap (<em>difference method</em>) dalam kerangka Peran kongruensi pada putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami metode putaran berbasis jarak melingkar tetap (<em>difference method</em>) dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memahami metode putaran berbasis jarak melingkar tetap (<em>difference method</em>).</li><li>Rumusan kunci: Untuk putaran berbasis jarak tetap $d$, setiap selisih $d$ dipasangkan jika $2d \not\equiv 0 \pmod{m}$.</li><li>Batas penerapan: Kaitan geometri poligon dengan kelas selisih kongruensi (1-faktorisasi graf).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk putaran berbasis jarak tetap $d$, setiap selisih $d$ dipasangkan jika $2d \not\equiv 0 \pmod{m}$. Pada $n$ genap, konstruksi ini memetakan langsung ke dekomposisi tepi poligon beraturan $K_n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pasangan dengan jarak melingkar $d$ sebagai sisi-sisi sejajar dalam poligon beraturan bersisi $m = n-1$; setiap arah kemiringan sisi mewakili satu putaran berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada heptagon beraturan ($m=7$ untuk $n=8$), terdapat $7$ arah kemiringan sisi sejajar; tiap arah memuat $3$ pasang sejajar ditambah $1$ garis dari titik pusat ke simpul tunggal yang tersisa. Latihan: sebutkan jumlah garis sejajar per arah untuk $n=10$ ($m=9$).</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan geometri poligon dengan kelas selisih kongruensi (1-faktorisasi graf).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh $m$ jarak $d=0,\dots,m-1$ masing-masing menghasilkan satu putaran lengkap.</p>

  </details>

  <details>
  <summary><h3>F. Mengonversi indeks $0$-based ke label tim $1$-based</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kesalahan <em>off-by-one</em> saat menerapkan rumus modulo ke daftar tim nyata dalam kerangka Peran kongruensi pada putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan <em>off-by-one</em> saat menerapkan rumus modulo ke daftar tim nyata serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghindari kesalahan <em>off-by-one</em> saat menerapkan rumus modulo ke daftar tim nyata.</li><li>Rumusan kunci: Aritmetik modulo bekerja paling bersih pada $Z_m = \{0, 1, \dots, m-1\}$, sementara daftar tim nyata bernomor $\{1, 2, \dots, m\}$.</li><li>Batas penerapan: Disiplin pengindeksan untuk mencegah bug implementasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aritmetik modulo bekerja paling bersih pada $Z_m = \{0, 1, \dots, m-1\}$, sementara daftar tim nyata bernomor $\{1, 2, \dots, m\}$. Konversi bolak-balik menggunakan $i_0 = i_1 - 1$ dan $i_1 = i_0 + 1$ (dengan jangkar $n$ tetap $n$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan tiga tahap tegas: (1) geser ke $0$-based; (2) hitung $j_0 = (r_0 - i_0) \bmod m$; (3) geser kembali $+1$ ke label tim nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=8$ ($m=7$), tim $3$ ($i_0=2$) di Putaran ke-$5$ ($r_0=4$): $j_0 = (4 - 2) \bmod 7 = 2 = i_0$, sehingga tim $3$ melawan jangkar tim $8$! Latihan: cari lawan tim $6$ di Putaran ke-$3$ untuk $n=8$ memakai konversi $0$-based.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin pengindeksan untuk mencegah bug implementasi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 6. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur nomor putaran $1$-based dengan indeks tim $0$-based di dalam satu kongruensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Menentukan lawan pada putaran tertentu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menentukan lawan pada putaran tertentu secara terstruktur melalui: Rumus cepat O(1) lawan tim $a$ di putaran $r$ ($n$ genap), Rumus cepat O(1) lawan tim $a$ di putaran $r$ ($n$ ganjil), Pertanyaan balik: di putaran mana tim $a$ bertemu tim $b$?, Menentukan jadwal lengkap satu tim saja, Verifikasi silang tiga arah (tim-putaran-lawan). Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Rumus cepat O(1) lawan tim $a$ di putaran $r$ ($n$ genap)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung langsung lawan tanpa harus menyusun seluruh tabel jadwal dalam kerangka Menentukan lawan pada putaran tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung langsung lawan tanpa harus menyusun seluruh tabel jadwal untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung langsung lawan tanpa harus menyusun seluruh tabel jadwal.</li><li>Rumusan kunci: Untuk $n$ genap ($m=n-1$), jangkar $n$ selalu melawan $((r_0 \cdot (n/2)) \bmod m) + 1$ (karena $2^{-1} \equiv n/2 \pmod{n-1}$).</li><li>Batas penerapan: Kueri langsung $O(1)$ pada jadwal kanonik genap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ genap ($m=n-1$), jangkar $n$ selalu melawan $((r_0 \cdot (n/2)) \bmod m) + 1$ (karena $2^{-1} \equiv n/2 \pmod{n-1}$). Tim non-jangkar $a_0$ melawan $b_0 = (r_0 - a_0) \bmod m$, atau melawan jangkar $n$ bila $b_0 = a_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi $r_0 = r - 1$. Jika $a = n$, hitung $b_0 = (r_0 \cdot (n/2)) \bmod (n-1)$ lalu kembalikan $b_0 + 1$. Jika $a < n$, hitung $b_0 = (r_0 - (a-1)) \bmod (n-1)$; bila $b_0 = a-1$ kembalikan $n$, selain itu $b_0 + 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=10$ ($m=9, n/2=5$), siapa lawan tim $10$ di Putaran $7$ ($r_0=6$)? Hitung $b_0 = 6 \cdot 5 \bmod 9 = 3$, jadi tim $10$ melawan tim $4$! Cek: $a_0=3, 2(3)=6=r_0$. Latihan: cari lawan tim $5$ di Putaran $4$ untuk $n=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kueri langsung $O(1)$ pada jadwal kanonik genap.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 5 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek cabang $b_0 = a_0$ sehingga menyimpulkan suatu tim melawan dirinya sendiri.</p>

  </details>

  <details>
  <summary><h3>B. Rumus cepat O(1) lawan tim $a$ di putaran $r$ ($n$ ganjil)</h3></summary>

  <p><strong>Catatan:</strong> Menemukan lawan langsung atau status <em>bye</em> tanpa membangun matriks dalam kerangka Menentukan lawan pada putaran tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan lawan langsung atau status <em>bye</em> tanpa membangun matriks lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menemukan lawan langsung atau status <em>bye</em> tanpa membangun matriks.</li><li>Rumusan kunci: Untuk $n$ ganjil, hitung $b_0 = (r_0 - a_0) \bmod n$.</li><li>Batas penerapan: Kueri langsung $O(1)$ untuk turnamen ganjil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ ganjil, hitung $b_0 = (r_0 - a_0) \bmod n$. Jika $b_0 = a_0$, tim $a$ sedang <em>bye</em> pada putaran $r$; selain itu tim $a$ bertanding melawan $b_0 + 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $a_0 = a - 1$, $r_0 = r - 1$, lalu hitung $b_0 = (r_0 - a_0) \bmod n$. Tafsirkan $b_0 = a_0$ sebagai istirahat (<em>bye</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=11$, tim $4$ ($a_0=3$) di Putaran $7$ ($r_0=6$): $b_0 = (6 - 3) \bmod 11 = 3 = a_0$, jadi tim $4$ sedang <em>bye</em>! Di Putaran $8$ ($r_0=7$): $b_0 = 4$, jadi melawan tim $5$. Latihan: cari lawan tim $9$ di Putaran $5$ untuk $n=11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kueri langsung $O(1)$ untuk turnamen ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pembulatan negatif yang salah saat $r_0 < a_0$ (mis. $2 - 8 \bmod 11$ harus $5$, bukan $-6$).</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan balik: di putaran mana tim $a$ bertemu tim $b$?</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan kongruensi balik $r_0 \equiv a_0 + b_0 \pmod{m}$ dalam kerangka Menentukan lawan pada putaran tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kongruensi balik $r_0 \equiv a_0 + b_0 \pmod{m}$ sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyelesaikan kongruensi balik $r_0 \equiv a_0 + b_0 \pmod{m}$.</li><li>Rumusan kunci: Mengingat aturan pasangan adalah $a_0 + b_0 \equiv r_0 \pmod{m}$, mengetahui dua tim $a$ dan $b$ langsung menentukan secara....</li><li>Batas penerapan: Kueri invers pasangan-ke-putaran dalam $O(1)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengingat aturan pasangan adalah $a_0 + b_0 \equiv r_0 \pmod{m}$, mengetahui dua tim $a$ dan $b$ langsung menentukan secara unik nomor putaran tempat mereka bertemu!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika salah satu adalah jangkar $n$ (katakan $b=n$), hitung $r_0 = 2(a-1) \bmod (n-1)$ dan kembalikan $r_0 + 1$. Jika keduanya non-jangkar, hitung $r_0 = ((a-1)+(b-1)) \bmod m$ dan kembalikan $r_0 + 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=8$ ($m=7$), kapan tim $3$ ($a_0=2$) bertemu tim $6$ ($b_0=5$)? Hitung $r_0 = (2+5) \bmod 7 = 0$, sehingga mereka bertemu di **Putaran $1$**! Cek <code>r8[0]</code>: $(3,6)$ ada di $R_1$! Latihan: cari putaran pertemuan tim $4$ dan tim $8$ pada $n=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kueri invers pasangan-ke-putaran dalam $O(1)$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggunakan $2a_0 \bmod m$ saat salah satu tim merupakan jangkar $n$.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan jadwal lengkap satu tim saja</h3></summary>

  <p><strong>Catatan:</strong> Menyusun urutan seluruh lawan tim $a$ dari Putaran $1$ sampai selesai dalam kerangka Menentukan lawan pada putaran tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan seluruh lawan tim $a$ dari Putaran $1$ sampai selesai sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun urutan seluruh lawan tim $a$ dari Putaran $1$ sampai selesai.</li><li>Rumusan kunci: Untuk satu tim tetap $a$, barisan lawannya mengikuti deret aritmetik mundur dengan beda $-1 \pmod{m}$ (diselingi jangkar $n$....</li><li>Batas penerapan: Ekstraksi kalender pribadi satu peserta secara efisien.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk satu tim tetap $a$, barisan lawannya mengikuti deret aritmetik mundur dengan beda $-1 \pmod{m}$ (diselingi jangkar $n$ atau <em>bye</em> tepat di saat $r_0 = 2a_0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Loop $r_0 = 0, \dots, m-1$ dan catat $b_0 = (r_0 - a_0) \bmod m$; konversi ke label $1$-based dan ganti $a$ dengan $n$ (genap) atau <em>bye</em> (ganjil).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=8$ ($m=7$), urutan lawan tim $2$ ($a_0=1$) untuk $R_1..R_7$ adalah: $(7, 1, 8, 3, 4, 5, 6)$ — perhatikan tim $2$ bertemu $8$ di $R_3$ ($r_0=2=2(1)$). Latihan: tuliskan urutan lawan tim $5$ untuk $n=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Ekstraksi kalender pribadi satu peserta secara efisien.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pergeseran modulo saat melompat dari $0$ mundur ke $m-1$.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi silang tiga arah (tim-putaran-lawan)</h3></summary>

  <p><strong>Catatan:</strong> Menjaga konsistensi dua arah dengan menguji $g_r(g_r(a)) = a$ dalam kerangka Menentukan lawan pada putaran tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga konsistensi dua arah dengan menguji $g_r(g_r(a)) = a$ dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menjaga konsistensi dua arah dengan menguji $g_r(g_r(a)) = a$.</li><li>Rumusan kunci: Tiga relasi wajib selalu sinkron: (1) $a$ lawan $b$ di $r$; (2) $b$ lawan $a$ di $r$; dan (3) waktu temu $(a, b)$ tepat sama....</li><li>Batas penerapan: Prosedur pengecekan mandiri dalam hitungan detik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga relasi wajib selalu sinkron: (1) $a$ lawan $b$ di $r$; (2) $b$ lawan $a$ di $r$; dan (3) waktu temu $(a, b)$ tepat sama dengan $r$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menjawab kueri $b = g_r(a)$, verifikasi cepat bahwa $a_0 + b_0 \equiv r_0 \pmod{m}$ (atau $2a_0 \equiv r_0$ jika $b=n$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=12$ ($m=11$), klaim tim $5$ ($a_0=4$) lawan tim $9$ ($b_0=8$) di Putaran $2$ ($r_0=1$): cek $4+8 = 12 \equiv 1 \pmod{11}$ — terverifikasi tepat! Latihan: audit klaim tim $3$ lawan tim $7$ di Putaran $6$ untuk $n=10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pengecekan mandiri dalam hitungan detik.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 7. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung satu arah tanpa mengecek kembali penjumlahan $a_0 + b_0 \bmod m$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Memeriksa keadilan jadwal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Memeriksa keadilan jadwal secara terstruktur melalui: Menghitung jumlah laga kandang dan tandang tiap tim, Mengidentifikasi break (dua kandang atau dua tandang beruntun), Teorema batas bawah break de Werra: minimal $n - 2$ ($n$ genap), Memeriksa keadilan waktu istirahat dan jarak antar-bye, Mengukur keadilan slot waktu atau lapangan unggulan. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menghitung jumlah laga kandang dan tandang tiap tim</h3></summary>

  <p><strong>Catatan:</strong> Mengaudit keseimbangan total bermain di kandang (<em>home</em>) vs tandang (<em>away</em>) dalam kerangka Memeriksa keadilan jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit keseimbangan total bermain di kandang (<em>home</em>) vs tandang (<em>away</em>) serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengaudit keseimbangan total bermain di kandang (<em>home</em>) vs tandang (<em>away</em>).</li><li>Rumusan kunci: Untuk $n$ ganjil, jadwal adil sempurna menuntut setiap tim tepat memiliki $(n-1)/2$ laga kandang dan $(n-1)/2$ laga tandang.</li><li>Batas penerapan: Keadilan global kandang-tandang (de Werra, 1981).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ ganjil, jadwal adil sempurna menuntut setiap tim tepat memiliki $(n-1)/2$ laga kandang dan $(n-1)/2$ laga tandang. Untuk $n$ genap (ganjil laga per tim), batas terbaiknya separuh tim punya $n/2$ kandang dan separuhnya punya $n/2 - 1$ kandang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel $n$ baris berisi dua penghitung <code>Kandang</code> dan <code>Tandang</code> dari seluruh putaran; pastikan $|K_i - T_i| \le 1$ untuk setiap tim $i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=8$ ($7$ laga per tim), keseimbangan terbaik membagi $4$ tim menjadi $(4K, 3T)$ dan $4$ tim menjadi $(3K, 4T)$. Latihan: hitung distribusi $(K, T)$ pada jadwal $n=4$ yang Anda rancang.</p>

  <h4>Batas Cakupan</h4>
  <p>Keadilan global kandang-tandang (de Werra, 1981).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 6 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih $2$ laga kandang (mis. $5K, 2T$) masih wajar pada turnamen SRR.</p>

  </details>

  <details>
  <summary><h3>B. Mengidentifikasi break (dua kandang atau dua tandang beruntun)</h3></summary>

  <p><strong>Catatan:</strong> Memahami definisi <em>break</em> sebagai gangguan pola selang-seling H-A-H-A dalam kerangka Memeriksa keadilan jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi <em>break</em> sebagai gangguan pola selang-seling H-A-H-A untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memahami definisi <em>break</em> sebagai gangguan pola selang-seling H-A-H-A.</li><li>Rumusan kunci: Suatu tim mengalami break pada putaran $r \ge 2$ bila status kandang/tandangnya sama persis dengan putaran $r-1$ (yaitu $HH$....</li><li>Batas penerapan: Metrik kualitas jadwal olahraga klasik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu tim mengalami <em>break</em> pada putaran $r \ge 2$ bila status kandang/tandangnya sama persis dengan putaran $r-1$ (yaitu $HH$ atau $AA$). Total <em>break</em> jadwal adalah jumlah seluruh kejadian tersebut pada semua tim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah jadwal tiap tim menjadi untaian huruf <code>H</code> dan <code>A</code> sepanjang $T$ putaran, lalu hitung berapa kali dua huruf bersebelahan identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untaian <code>H A H H A A H</code> memiliki tepat $2$ <em>break</em> (posisi $3\text{-}4$ <code>HH</code> dan $5\text{-}6$ <code>AA</code>). Latihan: hitung jumlah <em>break</em> pada untaian <code>A A H A H H A</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Metrik kualitas jadwal olahraga klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $HHH$ sebagai $1$ <em>break</em> alih-alih $2$ <em>break</em> berturut-turut.</p>

  </details>

  <details>
  <summary><h3>C. Teorema batas bawah break de Werra: minimal $n - 2$ ($n$ genap)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan mengapa jadwal $n$ genap tidak pernah bisa bebas <em>break</em> ($0$ <em>break</em>) dalam kerangka Memeriksa keadilan jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa jadwal $n$ genap tidak pernah bisa bebas <em>break</em> ($0$ <em>break</em>) lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membuktikan mengapa jadwal $n$ genap tidak pernah bisa bebas <em>break</em> ($0$ <em>break</em>).</li><li>Rumusan kunci: Menurut de Werra (1981), untuk setiap jadwal SRR dengan $n$ genap ($n \ge 4$), paling banyak dua tim yang dapat bebas break....</li><li>Batas penerapan: Teorema batas bawah fundamental penjadwalan liga (de Werra, 1981).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut de Werra (1981), untuk setiap jadwal SRR dengan $n$ genap ($n \ge 4$), paling banyak dua tim yang dapat bebas <em>break</em> (satu berpola <code>HAHA...</code> dan satu <code>AHAH...</code>). Karena $n-2$ tim sisanya minimal mengalami $1$ <em>break</em>, total <em>break</em> minimum selalu $\ge n - 2$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip sarang merpati: dalam satu putaran hanya boleh ada dua pola tanpa <em>break</em> yang saling bertentangan di setiap pasangan. Dengan $n$ tim, minimal $n-2$ tim harus melanggar pola bergantian setidaknya satu kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=6$, minimal $4$ <em>break</em>; untuk $n=8$, minimal $6$ <em>break</em>; untuk $n=10$, minimal $8$ <em>break</em>. Pola kanonik de Werra mencapai batas minimum ini tepat sama! Latihan: berapa <em>break</em> minimum yang mungkin dicapai untuk liga $14$ tim?</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema batas bawah fundamental penjadwalan liga (de Werra, 1981).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang waktu mencoba merancang jadwal $n=8$ dengan $0$ <em>break</em>.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa keadilan waktu istirahat dan jarak antar-bye</h3></summary>

  <p><strong>Catatan:</strong> Mengaudit apakah ada tim yang dirugikan oleh rangkaian laga berat beruntun dalam kerangka Memeriksa keadilan jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit apakah ada tim yang dirugikan oleh rangkaian laga berat beruntun sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengaudit apakah ada tim yang dirugikan oleh rangkaian laga berat beruntun.</li><li>Rumusan kunci: Pada turnamen dengan bye ($n$ ganjil), tim yang mendapat bye tepat sebelum menghadapi lawan yang tidak istirahat memiliki....</li><li>Batas penerapan: Keadilan sekunder berbasis efek <em>carry-over</em> (Lambers, 2022).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada turnamen dengan <em>bye</em> ($n$ ganjil), tim yang mendapat <em>bye</em> tepat sebelum menghadapi lawan yang tidak istirahat memiliki keunggulan kebugaran. Penjadwalan adil berusaha meratakan jumlah keunggulan istirahat (<em>carry-over</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar perbandingan <code>Istirahat_i - Istirahat_j</code> untuk setiap laga $(i, j)$ dan hitung selisih maksimum bagi tiap tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tim $A$ menghadapi $3$ lawan yang baru saja <em>bye</em> sedangkan tim $B$ tidak pernah, terjadi ketimpangan kebugaran. Dengan permutasi putaran (Bab 5C), distribusi <em>bye</em> dapat digeser agar merata. Latihan: cek siapa yang menghadapi tim pasca-<em>bye</em> pada $n=5$ ($R_2$ sampai $R_5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Keadilan sekunder berbasis efek <em>carry-over</em> (Lambers, 2022).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau total jumlah <em>bye</em> tanpa melihat urutan lawan yang baru istirahat.</p>

  </details>

  <details>
  <summary><h3>E. Mengukur keadilan slot waktu atau lapangan unggulan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan setiap tim mendapat jatah jam utama dan lapangan terbaik secara seimbang dalam kerangka Memeriksa keadilan jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap tim mendapat jatah jam utama dan lapangan terbaik secara seimbang sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memastikan setiap tim mendapat jatah jam utama dan lapangan terbaik secara seimbang.</li><li>Rumusan kunci: Bila ada $L$ lapangan berbeda kualitasnya (misalnya Lapangan Utama vs Lapangan Luar), jadwal adil mendistribusikan setiap tim....</li><li>Batas penerapan: Pemanfaatan kongruensi untuk rotasi alokasi fasilitas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila ada $L$ lapangan berbeda kualitasnya (misalnya Lapangan Utama vs Lapangan Luar), jadwal adil mendistribusikan setiap tim ke Lapangan Utama kira-kira $\lfloor T_{\text{laga}} / (n \cdot L) \rfloor$ kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Geser urutan pasangan di dalam tiap putaran sebesar $+1 \pmod{L}$ secara siklis antarputaran (<em>cyclic shift</em>) sehingga setiap tim berputar mengunjungi semua lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=6$ ($3$ lapangan per putaran), dengan pergeseran siklis lapangan antarputaran, setiap tim bermain hampir merata ($1$ atau $2$ kali) di Lapangan $1, 2,$ dan $3$. Latihan: susun rotasi lapangan untuk $n=4$ dengan $2$ lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan kongruensi untuk rotasi alokasi fasilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 8. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menaruh laga yang memuat tim $1$ di Lapangan Utama pada semua putaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Siklus periode kegiatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Siklus periode kegiatan secara terstruktur melalui: Menggabungkan SRR dengan periode mingguan (modulo 7), Memodelkan liga DRR bercermin (mirrored schedule), Pola DRR Prancis (French scheme) untuk menghindari break sambungan, Menyelaraskan dua siklus kegiatan independen memakai KPK, Menangani jeda libur atau slot cadangan secara periodik. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menggabungkan SRR dengan periode mingguan (modulo 7)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan putaran $R_t$ ke hari nyata dalam siklus pekanan dalam kerangka Siklus periode kegiatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan putaran $R_t$ ke hari nyata dalam siklus pekanan dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memetakan putaran $R_t$ ke hari nyata dalam siklus pekanan.</li><li>Rumusan kunci: Jika putaran berlangsung setiap $d$ hari mulai dari hari indeks $h_0 \in Z_7$, maka putaran $R_t$ jatuh pada hari $h_t = (h_0....</li><li>Batas penerapan: Sinkronisasi jadwal turnamen dengan kalender mingguan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika putaran berlangsung setiap $d$ hari mulai dari hari indeks $h_0 \in Z_7$, maka putaran $R_t$ jatuh pada hari $h_t = (h_0 + d \cdot t) \bmod 7$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $h_t = (h_0 + d \cdot t) \bmod 7$ untuk $t = 0, \dots, T-1$. Apabila $\gcd(d, 7) = 1$, tujuh putaran pertama tersebar tepat merata satu kali di setiap hari Senin hingga Minggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turnamen dimulai Sabtu ($h_0=6$) tiap $d=3$ hari: putaran $1..7$ jatuh di Sabtu ($6$), Selasa ($2$), Jumat ($5$), Senin ($1$), Kamis ($4$), Minggu ($0$), Rabu ($3$) — merata sempurna! Latihan: petakan $8$ putaran bila dimulai Senin ($1$) setiap $d=2$ hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Sinkronisasi jadwal turnamen dengan kalender mingguan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 7 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mereduksi hasil $(h_0 + dt)$ modulo $7$ setelah melewati hari Minggu.</p>

  </details>

  <details>
  <summary><h3>B. Memodelkan liga DRR bercermin (mirrored schedule)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun paruh kedua musim dengan membalik tuan rumah dari paruh pertama dalam kerangka Siklus periode kegiatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun paruh kedua musim dengan membalik tuan rumah dari paruh pertama serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun paruh kedua musim dengan membalik tuan rumah dari paruh pertama.</li><li>Rumusan kunci: Pada DRR bercermin, jika paruh pertama berisi $(R_1, \dots, R_T)$, maka paruh kedua adalah $(R_1^{\text{rev}}, \dots,....</li><li>Batas penerapan: Konstruksi standar liga sepak bola/olahraga profesional (Rasmussen &amp; Trick, 2008).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada DRR bercermin, jika paruh pertama berisi $(R_1, \dots, R_T)$, maka paruh kedua adalah $(R_1^{\text{rev}}, \dots, R_T^{\text{rev}})$ di mana setiap laga kandang-tandang dibalik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap laga $(a \to b) \in R_t$, letakkan $(b \to a)$ pada $R_{t + T}$. Dengan cara ini jarak antar-pertemuan dua tim yang sama selalu konstan tepat $T$ putaran!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada liga $6$ tim ($T=5$), bila tim $1$ menjamu $6$ di Putaran $1$, maka tim $6$ menjamu $1$ di Putaran $6$. Latihan: buktikan bahwa jadwal bercermin menjaga jumlah <em>break</em> total hampir tepat dua kali lipat jadwal SRR.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi standar liga sepak bola/olahraga profesional (Rasmussen &amp; Trick, 2008).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pembalikan kandang-tandang di paruh kedua sehingga tim yang sama menjadi tuan rumah dua kali.</p>

  </details>

  <details>
  <summary><h3>C. Pola DRR Prancis (French scheme) untuk menghindari break sambungan</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi lonjakan <em>break</em> di sambungan putaran $T$ ke $T+1$ dalam kerangka Siklus periode kegiatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatasi lonjakan <em>break</em> di sambungan putaran $T$ ke $T+1$ untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengatasi lonjakan <em>break</em> di sambungan putaran $T$ ke $T+1$.</li><li>Rumusan kunci: Skema Prancis menaruh $R_T^{\text{rev}}$ tepat di posisi $R_{T+1}$ (lalu melanjutkan $R_1^{\text{rev}}, \dots,....</li><li>Batas penerapan: Optimasi sambungan paruh musim tanpa mengubah struktur SRR dasar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema Prancis menaruh $R_T^{\text{rev}}$ tepat di posisi $R_{T+1}$ (lalu melanjutkan $R_1^{\text{rev}}, \dots, R_{T-1}^{\text{rev}}$), sehingga tidak ada tim yang langsung memiliki jadwal berulang sama pada transisi paruh musim.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk barisan $2T$ putaran sebagai: $(R_1, \dots, R_{T-1}, R_T, R_T^{\text{rev}}, R_1^{\text{rev}}, \dots, R_{T-1}^{\text{rev}})$ dan cek ulang status H/A di perbatasan $R_T$ dan $R_T^{\text{rev}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=4$, urutan paruh kedua dimulai dari kebalikan $R_3$ alih-alih $R_1$, sehingga tim yang menutup paruh pertama di kandang langsung membuka paruh kedua sebagai tamu! Latihan: hitung total <em>break</em> DRR bercermin biasa vs skema Prancis untuk $n=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi sambungan paruh musim tanpa mengubah struktur SRR dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak minimal antar-dua laga pasangan sama selalu tetap $T$ pada skema Prancis.</p>

  </details>

  <details>
  <summary><h3>D. Menyelaraskan dua siklus kegiatan independen memakai KPK</h3></summary>

  <p><strong>Catatan:</strong> Menghitung kapan dua jadwal rutin dengan periode berbeda bertemu kembali dalam kerangka Siklus periode kegiatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapan dua jadwal rutin dengan periode berbeda bertemu kembali lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung kapan dua jadwal rutin dengan periode berbeda bertemu kembali.</li><li>Rumusan kunci: Jika turnamen berperiode $P_1$ hari dan ketersediaan gedung berperiode $P_2$ hari, konfigurasi awal yang sama persis hanya....</li><li>Batas penerapan: Transisi dari penjadwalan turnamen ke sinkronisasi periode umum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika turnamen berperiode $P_1$ hari dan ketersediaan gedung berperiode $P_2$ hari, konfigurasi awal yang sama persis hanya berulang kembali setiap $\operatorname{kpk}(P_1, P_2)$ hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $g = \gcd(P_1, P_2)$ lalu $L = P_1 P_2 / g$. Bagi $L$ dengan $P_1$ untuk mengetahui berapa banyak siklus turnamen hingga jadwal kembali identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turnamen berputar tiap $5$ putaran dan rotasi lapangan berputar tiap $3$ lapangan; pola lengkap <code>(putaran, lapangan)</code> berulang setiap $\operatorname{kpk}(5,3)=15$ slot! Latihan: hitung siklus ulang bila $P_1=6$ dan $P_2=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi dari penjadwalan turnamen ke sinkronisasi periode umum.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $P_1 \cdot P_2$ padahal $\gcd(P_1, P_2) > 1$.</p>

  </details>

  <details>
  <summary><h3>E. Menangani jeda libur atau slot cadangan secara periodik</h3></summary>

  <p><strong>Catatan:</strong> Menyisipkan pekan jeda tanpa menggeser keseimbangan putaran dalam kerangka Siklus periode kegiatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyisipkan pekan jeda tanpa menggeser keseimbangan putaran sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyisipkan pekan jeda tanpa menggeser keseimbangan putaran.</li><li>Rumusan kunci: Bila setiap $k$ putaran wajib diikuti $1$ pekan libur, putaran ke-$t$ ($t \ge 0$) berada pada pekan nyata $w(t) = t + \lfloor....</li><li>Batas penerapan: Penyesuaian kalender kerja nyata atas jadwal ideal SRR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila setiap $k$ putaran wajib diikuti $1$ pekan libur, putaran ke-$t$ ($t \ge 0$) berada pada pekan nyata $w(t) = t + \lfloor t / k \rfloor$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pembagian Euclid $t = qk + r$ ($0 \le r < k$): maka $w(t) = q(k+1) + r$. Total pekan termasuk seluruh jeda internal adalah $T + \lfloor (T-1)/k \rfloor$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: turnamen $7$ putaran ($n=8$) dengan libur $1$ pekan setiap selesai $3$ putaran: putaran $1..3$ di pekan $1..3$, libur pekan $4$, putaran $4..6$ di pekan $5..7$, libur pekan $8$, putaran $7$ di pekan $9$. Latihan: hitung total pekan untuk $11$ putaran dengan libur tiap $4$ putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyesuaian kalender kerja nyata atas jadwal ideal SRR.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 9. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan libur ekstra di akhir turnamen karena menulis $\lfloor T/k \rfloor$ alih-alih $\lfloor (T-1)/k \rfloor$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Menyusun jadwal dengan batas lapangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menyusun jadwal dengan batas lapangan secara terstruktur melalui: Menentukan jumlah slot waktu minimum saat $L < \lfloor n/2 \rfloor$, Memecah satu putaran logis menjadi dua gelombang waktu, Menjaga keadilan alokasi jam pagi vs jam malam, Mengemas laga sisa untuk menghindari lapangan kosong, Menangani larangan lapangan tertentu (blackout constraint). Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menentukan jumlah slot waktu minimum saat $L < \lfloor n/2 \rfloor$</h3></summary>

  <p><strong>Catatan:</strong> Menghitung pembengkakan slot waktu akibat keterbatasan lapangan fisik dalam kerangka Menyusun jadwal dengan batas lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pembengkakan slot waktu akibat keterbatasan lapangan fisik sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung pembengkakan slot waktu akibat keterbatasan lapangan fisik.</li><li>Rumusan kunci: Setiap putaran logis berisi $P = \lfloor n/2 \rfloor$ pertandingan, tetapi jika hanya tersedia $L$ lapangan, satu putaran....</li><li>Batas penerapan: Model penjadwalan kapasitas terbatas (tanpa melanggar aturan maksimal 1 laga/sesi per tim).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap putaran logis berisi $P = \lfloor n/2 \rfloor$ pertandingan, tetapi jika hanya tersedia $L$ lapangan, satu putaran logis tidak bisa dimainkan serentak dan membutuhkan $\lceil P / L \rceil$ sesi (atau total $\lceil \binom{n}{2} / L \rceil$ sesi keseluruhan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua mode: (1) mode ketat per putaran: $S_{\text{ketat}} = T \cdot \lceil P / L \rceil$; (2) mode padat (<em>packed</em>): $S_{\text{padat}} = \lceil \binom{n}{2} / L \rceil$ dengan meminjam laga dari putaran berikutnya ke lapangan kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=8$ ($P=4, T=7, \text{laga}=28$) dengan $L=3$ lapangan: mode ketat butuh $7 \cdot \lceil 4/3 \rceil = 14$ sesi, sedangkan mode padat hanya butuh $\lceil 28/3 \rceil = 10$ sesi! Latihan: hitung mode ketat vs mode padat untuk $n=10$ dengan $L=3$ lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Model penjadwalan kapasitas terbatas (tanpa melanggar aturan maksimal 1 laga/sesi per tim).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 8 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mode padat otomatis bebas bentrok peserta tanpa mengecek sesi pergeseran.</p>

  </details>

  <details>
  <summary><h3>B. Memecah satu putaran logis menjadi dua gelombang waktu</h3></summary>

  <p><strong>Catatan:</strong> Membuat jadwal pagi dan sore ketika $L = P/2$ atau setengah lapangan dalam kerangka Menyusun jadwal dengan batas lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat jadwal pagi dan sore ketika $L = P/2$ atau setengah lapangan dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membuat jadwal pagi dan sore ketika $L = P/2$ atau setengah lapangan.</li><li>Rumusan kunci: Saat $L$ tepat membagi $P$ (misalnya $n=8, P=4, L=2$), setiap putaran logis cukup dipecah menjadi dua gelombang (Gelombang A:....</li><li>Batas penerapan: Dekomposisi sesi sederhana saat kapasitas lapangan membagi rata $P$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $L$ tepat membagi $P$ (misalnya $n=8, P=4, L=2$), setiap putaran logis cukup dipecah menjadi dua gelombang (Gelombang A: $2$ laga pertama, Gelombang B: $2$ laga sisa) tanpa pernah bentrok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil daftar terurut $R_r = [m_1, m_2, \dots, m_P]$ dan kelompokkan tiap $L$ laga berurutan menjadi satu sesi waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=8$ dengan $2$ lapangan, $R_1$ dipecah menjadi Sesi 1A ($1\text{-}8, 2\text{-}7$) dan Sesi 1B ($3\text{-}6, 4\text{-}5$). Seluruh $8$ tim tetap hanya bermain $1$ kali pada hari itu. Latihan: pecah $R_2$ untuk $n=8$ menjadi Sesi 2A dan 2B.</p>

  <h4>Batas Cakupan</h4>
  <p>Dekomposisi sesi sederhana saat kapasitas lapangan membagi rata $P$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Memindahkan tim yang sama dari Sesi 1A ke Sesi 2A tanpa memastikan jeda istirahat minimal.</p>

  </details>

  <details>
  <summary><h3>C. Menjaga keadilan alokasi jam pagi vs jam malam</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan pergeseran siklis indeks pasangan agar tim tidak selalu main malam dalam kerangka Menyusun jadwal dengan batas lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pergeseran siklis indeks pasangan agar tim tidak selalu main malam serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan pergeseran siklis indeks pasangan agar tim tidak selalu main malam.</li><li>Rumusan kunci: Ketika satu putaran terpecah ke dalam $G$ gelombang waktu (mis.</li><li>Batas penerapan: Keadilan jam tanding pada penjadwalan bergelombang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika satu putaran terpecah ke dalam $G$ gelombang waktu (mis. Pagi dan Sore), rotasi siklis urutan laga antarputaran mencegah tim $1$ selalu terjebak di sesi Pagi atau tim terakhir selalu di sesi Malam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada putaran $r$, tempatkan laga indeks $k$ ($0 \le k < P$) ke gelombang $((k + r) \bmod G)$. Dengan rotasi ini tiap tim terbagi rata antara sesi awal dan sesi akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=6$ ($P=3$) dengan $2$ gelombang, bila di $R_1$ laga jangkar $1\text{-}6$ di gelombang $0$, di $R_2$ laga jangkar digeser ke gelombang $1$, lalu kembali ke $0$ di $R_3$. Latihan: susun tabel rotasi jam untuk $n=8$ dengan $2$ gelombang.</p>

  <h4>Batas Cakupan</h4>
  <p>Keadilan jam tanding pada penjadwalan bergelombang.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu meletakkan laga jangkar di slot pertama sehingga jangkar tak pernah merasakan slot akhir.</p>

  </details>

  <details>
  <summary><h3>D. Mengemas laga sisa untuk menghindari lapangan kosong</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan pewarnaan tepi/antrean bebas bentrok pada mode padat dalam kerangka Menyusun jadwal dengan batas lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pewarnaan tepi/antrean bebas bentrok pada mode padat untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan pewarnaan tepi/antrean bebas bentrok pada mode padat.</li><li>Rumusan kunci: Dalam mode padat ($L=3, P=4$), tiap putaran meninggalkan $1$ laga sisa.</li><li>Batas penerapan: Penghematan sesi sewa lapangan tanpa melanggar aturan bebas bentrok.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam mode padat ($L=3, P=4$), tiap putaran meninggalkan $1$ laga sisa. Tujuh laga sisa dari $7$ putaran dikumpulkan ke dalam slot tambahan dengan tetap menjaga tidak ada tim muncul dua kali di satu sesi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan seluruh laga berlebih $E_1, \dots, E_T$, lalu kelompokkan menjadi sesi baru ukuran maksimal $L$ dengan pemeriksaan himpunan peserta saling lepas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=8, L=3$, jika dari $R_1..R_7$ disisihkan laga terakhir masing-masing (<code>4-5, 1-2, 2-4, ...</code>), dua pasang yang saling lepas dapat disatukan menjadi Sesi 8, 9, dan 10. Latihan: gabungkan $4$ laga sisa saling lepas ke dalam sesi ukuran $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghematan sesi sewa lapangan tanpa melanggar aturan bebas bentrok.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua laga sisa yang ternyata berbagi satu tim yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Menangani larangan lapangan tertentu (blackout constraint)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan kondisi satu lapangan sedang dalam perbaikan pada putaran tertentu dalam kerangka Menyusun jadwal dengan batas lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan kondisi satu lapangan sedang dalam perbaikan pada putaran tertentu lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memodelkan kondisi satu lapangan sedang dalam perbaikan pada putaran tertentu.</li><li>Rumusan kunci: Jika lapangan $c$ tutup pada putaran $r$, kapasitas putaran tersebut turun sementara menjadi $L - 1$, yang diselesaikan dengan....</li><li>Batas penerapan: Penanganan gangguan operasional minimal tanpa merombak konstruksi kongruensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika lapangan $c$ tutup pada putaran $r$, kapasitas putaran tersebut turun sementara menjadi $L - 1$, yang diselesaikan dengan memindahkan $1$ laga ke sesi cadangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai slot $(r, c)$ sebagai terlarang; pertahankan semua pasangan lain tetap di tempatnya agar tidak memicu efek domino ke seluruh turnamen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila Lapangan $2$ tutup pada Putaran $3$ liga $8$ tim ($L=4$), cukup pindahkan $1$ laga dari $R_3$ ke sesi cadangan di akhir pekan. Latihan: tentukan slot cadangan minimum bila $1$ lapangan tutup selama $2$ putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan gangguan operasional minimal tanpa merombak konstruksi kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 10. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang seluruh jadwal SRR dari nol hanya karena satu penutupan lapangan tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tafsiran hasil jadwal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tafsiran hasil jadwal secara terstruktur melalui: Membaca baris putaran dan kolom tim secara akurat, Memetakan hasil skor kembali ke matriks silang (cross-table), Mendeteksi jadwal gagal yang terlihat benar sekilas, Menafsirkan implikasi jadwal terhadap peluang juara (home advantage), Menyajikan ringkasan eksekutif untuk panitia turnamen. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Membaca baris putaran dan kolom tim secara akurat</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi tabel matematis SRR ke papan pengumuman pertandingan dalam kerangka Tafsiran hasil jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi tabel matematis SRR ke papan pengumuman pertandingan sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengonversi tabel matematis SRR ke papan pengumuman pertandingan.</li><li>Rumusan kunci: Jadwal dapat disajikan dalam dua bentuk ekuivalen: matriks putaran (baris = putaran, isi = daftar pasangan) dan matriks tim....</li><li>Batas penerapan: Format komunikasi jadwal bagi peserta dan panitia.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal dapat disajikan dalam dua bentuk ekuivalen: <em>matriks putaran</em> (baris = putaran, isi = daftar pasangan) dan <em>matriks tim</em> (baris = tim, kolom = putaran, isi = lawan dan status H/A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan konsistensi silang kedua tampilan: jika sel <code>(tim A, putaran r)</code> berisi <code>B (H)</code>, maka sel <code>(tim B, putaran r)</code> wajib berisi <code>A (A)</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=4$, baris <code>Tim 1</code> berisi <code>[4(H), 2(A), 3(H)]</code> maka pada $R_1$ baris <code>Tim 4</code> wajib berisi <code>1(A)</code>. Latihan: ubah jadwal $n=5$ dari Bab 4D ke bentuk matriks tim $5 \times 5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Format komunikasi jadwal bagi peserta dan panitia.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 9 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menukar tanda <code>H</code> (tuan rumah) dan <code>A</code> (tamu) pada salah satu sisi pasangan.</p>

  </details>

  <details>
  <summary><h3>B. Memetakan hasil skor kembali ke matriks silang (cross-table)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun klasemen akhir dengan matriks $n \times n$ yang simetris dalam kerangka Tafsiran hasil jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun klasemen akhir dengan matriks $n \times n$ yang simetris sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun klasemen akhir dengan matriks $n \times n$ yang simetris.</li><li>Rumusan kunci: Tabel silang (cross-table) menempatkan skor pertemuan tim $i$ melawan tim $j$ pada sel $(i, j)$ dan kebalikannya pada sel $(j,....</li><li>Batas penerapan: Tafsiran pencatatan hasil kompetisi SRR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel silang (<em>cross-table</em>) menempatkan skor pertemuan tim $i$ melawan tim $j$ pada sel $(i, j)$ dan kebalikannya pada sel $(j, i)$, dengan diagonal utama dikosongkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap selesai satu laga di putaran $r$, isi tepat dua sel simetris $(i, j)$ dan $(j, i)$. Di akhir turnamen, seluruh $n(n-1)$ sel di luar diagonal wajib terisi lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila <code>1</code> mengalahkan <code>4</code> dengan skor <code>3-1</code> pada $R_1$, tulis <code>3-1</code> di sel $(1,4)$ dan <code>1-3</code> di sel $(4,1)$. Latihan: hitung total sel luar diagonal yang harus terisi pada tabel silang liga $8$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Tafsiran pencatatan hasil kompetisi SRR.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat hasil hanya di satu sisi matriks segitiga sehingga total poin salah satu tim kurang.</p>

  </details>

  <details>
  <summary><h3>C. Mendeteksi jadwal gagal yang terlihat benar sekilas</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan jejak frekuensi untuk membongkar jadwal dengan laga duplikat dalam kerangka Tafsiran hasil jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan jejak frekuensi untuk membongkar jadwal dengan laga duplikat dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan jejak frekuensi untuk membongkar jadwal dengan laga duplikat.</li><li>Rumusan kunci: Jadwal yang tampak rapi dengan jumlah baris dan kolom tepat masih bisa cacat apabila satu pasangan terulang dua kali sementara....</li><li>Batas penerapan: Deteksi cacat tersembunyi pada jadwal akhir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal yang tampak rapi dengan jumlah baris dan kolom tepat masih bisa cacat apabila satu pasangan terulang dua kali sementara pasangan lain terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit <code>sum_per_tim == n - 1</code> dan <code>len(set_pasangan_unik) == n*(n-1)//2</code>. Jika jumlah total pasangan sama dengan $\binom{n}{2}$ tetapi ukuran himpunan unik kurang, pasti ada duplikat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jadwal palsu $n=4$ yang menuliskan $R_1=\{1\text{-}2,3\text{-}4\}, R_2=\{1\text{-}2,3\text{-}4\}, R_3=\{1\text{-}3,2\text{-}4\}$ punya total $6$ laga namun hanya $4$ pasangan unik ($1\text{-}4$ dan $2\text{-}3$ hilang!). Latihan: audit tabel contoh buatan Anda sendiri.</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi cacat tersembunyi pada jadwal akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memverifikasi bahwa setiap tim bermain $n-1$ kali tanpa mengecek keunikan lawan.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan implikasi jadwal terhadap peluang juara (home advantage)</h3></summary>

  <p><strong>Catatan:</strong> Memahami dampak urutan lawan kuat dan jatah kandang pada akhir turnamen dalam kerangka Tafsiran hasil jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dampak urutan lawan kuat dan jatah kandang pada akhir turnamen serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memahami dampak urutan lawan kuat dan jatah kandang pada akhir turnamen.</li><li>Rumusan kunci: Pada olahraga kompetitif, bermain kandang di putaran penutup ($R_T$) atau mendapat jadwal berturut-turut melawan tim kuat....</li><li>Batas penerapan: Penerapan pelabelan ulang untuk nilai kompetitif tanpa merusak konstruksi modulo.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada olahraga kompetitif, bermain kandang di putaran penutup ($R_T$) atau mendapat jadwal berturut-turut melawan tim kuat memengaruhi strategi rotasi pemain meski secara matematis jadwal sudah sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau urutan peringkat tim pada jadwal tiap peserta; lakukan penukaran label tim (isomorfisma pelabelan) bila ingin memisahkan laga <em>big match</em> dari putaran awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=8$, tim unggulan $1$ dan $2$ dapat diberi label yang tidak bertemu di $R_1$ ($1\text{-}8$) melainkan di $R_7$ agar putaran akhir tetap menarik secara komersial. Latihan: gunakan rumus Bab 6C untuk memilih pasangan label $(a, b)$ yang baru bertemu tepat di $R_7$ pada $n=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan pelabelan ulang untuk nilai kompetitif tanpa merusak konstruksi modulo.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Merusak pasangan yang sudah benar dengan menukar satu laga saja secara manual.</p>

  </details>

  <details>
  <summary><h3>E. Menyajikan ringkasan eksekutif untuk panitia turnamen</h3></summary>

  <p><strong>Catatan:</strong> Merangkum 5 angka kunci: $n$, total laga, putaran, lapangan, dan <em>break</em> dalam kerangka Tafsiran hasil jadwal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum 5 angka kunci: $n$, total laga, putaran, lapangan, dan <em>break</em> untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Merangkum 5 angka kunci: $n$, total laga, putaran, lapangan, dan <em>break</em>.</li><li>Rumusan kunci: Ringkasan akhir jadwal wajib menyajikan parameter kunci secara padat agar panitia dapat segera memverifikasi kebutuhan wasit,....</li><li>Batas penerapan: Standar penyerahan hasil jadwal ke pengguna akhir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan akhir jadwal wajib menyajikan parameter kunci secara padat agar panitia dapat segera memverifikasi kebutuhan wasit, sewa tempat, dan durasi hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan blok ringkasan: jumlah peserta $n$, format (SRR/DRR), total laga, jumlah putaran, <em>bye</em> per tim ($0$ atau $1$), kapasitas lapangan $L$, dan total <em>break</em> terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk liga $8$ tim SRR: $n=8$, $28$ laga, $7$ putaran, $0$ <em>bye</em>, $4$ lapangan simultan, $6$ <em>break</em> total (optimal de Werra). Latihan: tulis ringkasan eksekutif serupa untuk liga $9$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar penyerahan hasil jadwal ke pengguna akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 11. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan daftar pasangan mentah tanpa mencantumkan ringkasan parameter maupun bukti audit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel putaran dan pasangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tabel putaran dan pasangan secara terstruktur melalui: Format tabel putaran standar (Putaran | Laga 1..P | Bye), Format matriks lawan (baris tim vs kolom putaran), Matriks segitiga penanda putaran pertemuan, Tabel verifikasi H/A dan penghitung break per tim, Format daftar kronologis terintegrasi lapangan dan jam. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Format tabel putaran standar (Putaran | Laga 1..P | Bye)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tata letak tabel yang kompak dan siap cetak dalam kerangka Tabel putaran dan pasangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tata letak tabel yang kompak dan siap cetak lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyusun tata letak tabel yang kompak dan siap cetak.</li><li>Rumusan kunci: Setiap baris mewakili satu putaran $R_r$, kolom berikutnya berisi pasangan a - b, dan kolom paling kanan memuat Bye bila $n$....</li><li>Batas penerapan: Standardisasi tabel jadwal berbasis putaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris mewakili satu putaran $R_r$, kolom berikutnya berisi pasangan <code>a - b</code>, dan kolom paling kanan memuat <code>Bye</code> bila $n$ ganjil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tepat $m$ baris data ($n-1$ genap atau $n$ ganjil), dengan $P = \lfloor n/2 \rfloor$ kolom pasangan yang diurutkan menaik berdasarkan nomor tim tuan rumah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris pertama $n=6$ ditulis <code>R1 | 1-6 | 2-5 | 3-4 | -</code>; baris pertama $n=5$ ditulis <code>R1 | 2-5 | 3-4 | 1</code>. Latihan: tata ulang seluruh $5$ baris jadwal $n=5$ dalam format siap cetak tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Standardisasi tabel jadwal berbasis putaran.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 10 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan laga berbeda putaran dalam satu baris tanpa pemisah sesi yang jelas.</p>

  </details>

  <details>
  <summary><h3>B. Format matriks lawan (baris tim vs kolom putaran)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan tampilan yang paling mudah dibaca masing-masing peserta dalam kerangka Tabel putaran dan pasangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan tampilan yang paling mudah dibaca masing-masing peserta sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyediakan tampilan yang paling mudah dibaca masing-masing peserta.</li><li>Rumusan kunci: Matriks $n \times T$ menampilkan nomor lawan dan indikator (H)/(A) atau BYE bagi setiap tim pada setiap putaran.</li><li>Batas penerapan: Format matriks peserta untuk distribusi ke kapten tim.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks $n \times T$ menampilkan nomor lawan dan indikator <code>(H)</code>/<code>(A)</code> atau <code>BYE</code> bagi setiap tim pada setiap putaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi sel <code>(a, r)</code> langsung menggunakan fungsi $g_r(a)$ dari Bab 6 sehingga tidak perlu menyalin manual secara rawan salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=4$, baris <code>Tim 2</code>: <code>[3(H), 1(H), 4(A)]</code>; baris <code>Tim 3</code>: <code>[2(A), 4(H), 1(A)]</code>. Latihan: lengkapi baris <code>Tim 1</code> dan <code>Tim 4</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Format matriks peserta untuk distribusi ke kapten tim.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi matriks secara tidak simetris sehingga <code>Tim 2</code> tertulis melawan <code>3</code> namun <code>Tim 3</code> tertulis melawan <code>4</code>.</p>

  </details>

  <details>
  <summary><h3>C. Matriks segitiga penanda putaran pertemuan</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan matriks $n \times n$ untuk verifikasi visual instan seluruh pasangan dalam kerangka Tabel putaran dan pasangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan matriks $n \times n$ untuk verifikasi visual instan seluruh pasangan sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan matriks $n \times n$ untuk verifikasi visual instan seluruh pasangan.</li><li>Rumusan kunci: Untuk tiap pasangan $a < b$, tuliskan nomor putaran $r$ tepat saat mereka bertemu di sel $(a, b)$.</li><li>Batas penerapan: Alat audit visual paling kuat untuk mendeteksi duplikasi maupun pasangan hilang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiap pasangan $a < b$, tuliskan nomor putaran $r$ tepat saat mereka bertemu di sel $(a, b)$. Satu matriks terisi lengkap tanpa sel kosong membuktikan kelengkapan SRR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $r$ menggunakan rumus Bab 6C dan isikan ke segitiga atas matriks $n \times n$. Periksa bahwa setiap baris digabung kolomnya memuat seluruh angka $1, \dots, T$ tepat sekali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=4$, baris $1$: <code>(1,2)=R2, (1,3)=R3, (1,4)=R1</code>; baris $2$: <code>(2,3)=R1, (2,4)=R3</code>; baris $3$: <code>(3,4)=R2</code>. Latihan: susun matriks segitiga penanda putaran untuk $n=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat audit visual paling kuat untuk mendeteksi duplikasi maupun pasangan hilang.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek setiap angka putaran muncul tepat $\lfloor n/2 \rfloor$ kali di seluruh matriks.</p>

  </details>

  <details>
  <summary><h3>D. Tabel verifikasi H/A dan penghitung break per tim</h3></summary>

  <p><strong>Catatan:</strong> Menambahkan kolom audit <code>Kandang</code>, <code>Tandang</code>, dan <code>Break</code> di ujung kanan matriks tim dalam kerangka Tabel putaran dan pasangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan kolom audit <code>Kandang</code>, <code>Tandang</code>, dan <code>Break</code> di ujung kanan matriks tim dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menambahkan kolom audit <code>Kandang</code>, <code>Tandang</code>, dan <code>Break</code> di ujung kanan matriks tim.</li><li>Rumusan kunci: Menambahkan tiga kolom ringkasan langsung di sisi kanan matriks lawan mengubah jadwal biasa menjadi jadwal yang dapat diaudit....</li><li>Batas penerapan: Kontrol mutu keadilan kandang-tandang dalam satu lembar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan tiga kolom ringkasan langsung di sisi kanan matriks lawan mengubah jadwal biasa menjadi jadwal yang dapat diaudit secara instan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <code>Kandang = count('H')</code>, <code>Tandang = count('A')</code>, dan <code>Break = count('HH') + count('AA')</code> pada setiap baris tim, lalu jumlahkan kolom <code>Break</code> di baris total paling bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jadwal optimal $n=6$, baris total wajib menunjukkan <code>Kandang = 15</code>, <code>Tandang = 15</code>, dan <code>Total Break = 4</code> (batas minimum de Werra!). Latihan: tambahkan ketiga kolom audit ini pada matriks tim $n=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kontrol mutu keadilan kandang-tandang dalam satu lembar.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memvalidasi syarat <code>sum(Kandang) == sum(Tandang) == n(n-1)/2</code>.</p>

  </details>

  <details>
  <summary><h3>E. Format daftar kronologis terintegrasi lapangan dan jam</h3></summary>

  <p><strong>Catatan:</strong> Menghasilkan tabel operasional final <code>Hari | Jam | Lapangan | Tim Home | Tim Away</code> dalam kerangka Tabel putaran dan pasangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan tabel operasional final <code>Hari | Jam | Lapangan | Tim Home | Tim Away</code> serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghasilkan tabel operasional final <code>Hari | Jam | Lapangan | Tim Home | Tim Away</code>.</li><li>Rumusan kunci: Format CSV/spreadsheet linear memudahkan impor langsung ke aplikasi papan skor maupun publikasi situs web.</li><li>Batas penerapan: Output produksi akhir untuk kebutuhan operasional.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format CSV/spreadsheet linear memudahkan impor langsung ke aplikasi papan skor maupun publikasi situs web.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan iterasi <code>for r in range(T): for k, (h, a) in enumerate(R[r]):</code> lalu cetak <code>(tanggal(r), jam(k), lapangan(k), h, a)</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baris pertama $n=8$ di lapangan penuh: <code>Sabtu | 08.00 | Lap 1 | Tim 1 | Tim 8</code>. Latihan: tuliskan $4$ baris pertama daftar kronologis untuk $n=6$ dengan $2$ lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Output produksi akhir untuk kebutuhan operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 12. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan nomor putaran logis dari tabel operasional sehingga sulit melacak <em>bye</em> atau jadwal ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum round-robin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum round-robin secara terstruktur melalui: Menggunakan $i + j \equiv r \pmod{n}$ pada $n$ genap, Mengira peserta jangkar ikut berotasi, Salah konversi antara label 0-based dan 1-based, Lupa membalik peran H/A pada putaran kedua DRR, Mengabaikan verifikasi matriks segitiga sebelum publikasi. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menggunakan $i + j \equiv r \pmod{n}$ pada $n$ genap</h3></summary>

  <p><strong>Catatan:</strong> Mendiagnosis kegagalan fatal ketika modulus tidak bernilai ganjil dalam kerangka Kesalahan umum round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kegagalan fatal ketika modulus tidak bernilai ganjil untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mendiagnosis kegagalan fatal ketika modulus tidak bernilai ganjil.</li><li>Rumusan kunci: Ketika $n$ genap, $2i \equiv r \pmod{n}$ tidak punya tepat satu akar: untuk $r$ genap ada $2$ akar, untuk $r$ ganjil tidak ada....</li><li>Batas penerapan: Kesalahan matematis paling umum dalam penjadwalan berbasis kongruensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $n$ genap, $2i \equiv r \pmod{n}$ tidak punya tepat satu akar: untuk $r$ genap ada $2$ akar, untuk $r$ ganjil tidak ada akar sama sekali, merusak keseimbangan putaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa paritas $n$ terlebih dahulu: bila $n$ genap, kurangi modulus menjadi $m = n - 1$ (ganjil!) dan kunci satu tim sebagai jangkar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=6$, memakai mod $6$ untuk $r=0$ memaksa baik tim $0$ maupun tim $3$ tanpa lawan — langsung gagal! Pakai mod $5$ dengan tim $6$ sebagai jangkar. Latihan: perbaiki potongan algoritma yang menulis <code>j = (r - i) % n</code> untuk $n=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan matematis paling umum dalam penjadwalan berbasis kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 11 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai modulus $n$ genap lalu tambal sulam manual.</p>

  </details>

  <details>
  <summary><h3>B. Mengira peserta jangkar ikut berotasi</h3></summary>

  <p><strong>Catatan:</strong> Mencegah duplikasi laga dan kekosongan pasangan akibat jangkar bergerak dalam kerangka Kesalahan umum round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah duplikasi laga dan kekosongan pasangan akibat jangkar bergerak lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mencegah duplikasi laga dan kekosongan pasangan akibat jangkar bergerak.</li><li>Rumusan kunci: Pada metode lingkaran maupun rumus modulo $m=n-1$, peserta jangkar $n$ wajib diam di luar himpunan $Z_m$.</li><li>Batas penerapan: Kesalahan mekanisme rotasi metode lingkaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada metode lingkaran maupun rumus modulo $m=n-1$, peserta jangkar $n$ wajib diam di luar himpunan $Z_m$. Jika ikut digeser, dua peserta lain akan bertemu ulang sementara pasangan lain hilang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan himpunan jangkar $\{n\}$ dari himpunan dinamis $Z_{n-1}$ dalam seluruh loop konstruksi jadwal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pada $n=4$ seluruh $4$ tim diputar dalam baris melingkar, $R_2$ dapat mengulang pasangan $1\text{-}3$ yang sudah muncul di $R_1$. Latihan: identifikasi pasangan duplikat ketika jangkar tidak dikunci.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan mekanisme rotasi metode lingkaran.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menandai secara visual tim mana yang sedang dikunci di atas tabel putaran.</p>

  </details>

  <details>
  <summary><h3>C. Salah konversi antara label 0-based dan 1-based</h3></summary>

  <p><strong>Catatan:</strong> Menghindari bug <code>Tim 0</code> yang tidak ada atau <code>Tim n</code> yang tertukar dengan <code>bye</code> dalam kerangka Kesalahan umum round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari bug <code>Tim 0</code> yang tidak ada atau <code>Tim n</code> yang tertukar dengan <code>bye</code> sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghindari bug <code>Tim 0</code> yang tidak ada atau <code>Tim n</code> yang tertukar dengan <code>bye</code>.</li><li>Rumusan kunci: Banyak kesalahan penulisan jadwal manual terjadi karena mencampurkan rumus $(r-i) \bmod m$ pada $i=1..m$ sehingga $0$ berubah....</li><li>Batas penerapan: Kesalahan pengindeksan paling sering saat berpindah dari teori ke tabel nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak kesalahan penulisan jadwal manual terjadi karena mencampurkan rumus $(r-i) \bmod m$ pada $i=1..m$ sehingga $0$ berubah menjadi angka salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan baku: saat menghitung modulo, ubah semua ke $\{0, \dots, m-1\}$, lalu gunakan <code>((r - 1) - (a - 1)) % m + 1</code> untuk mengembalikan ke $1$-based.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $m=5$, menghitung <code>(1 - 1) % 5 = 0</code> tanpa menambah $+1$ memunculkan label tim <code>0</code> yang tidak ada di formulir pendaftaran! Latihan: perbaiki rumus $(r - a) \bmod 7$ untuk label tim $1..7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan pengindeksan paling sering saat berpindah dari teori ke tabel nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti sisa <code>0</code> menjadi <code>m</code> pada sebagian baris tetapi membiarkannya <code>0</code> pada baris lain.</p>

  </details>

  <details>
  <summary><h3>D. Lupa membalik peran H/A pada putaran kedua DRR</h3></summary>

  <p><strong>Catatan:</strong> Menjamin tidak ada tim yang bermain kandang dua kali melawan lawan sama dalam kerangka Kesalahan umum round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin tidak ada tim yang bermain kandang dua kali melawan lawan sama sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menjamin tidak ada tim yang bermain kandang dua kali melawan lawan sama.</li><li>Rumusan kunci: Menyalin jadwal SRR mentah-mentah ke paruh kedua tanpa menukar posisi (home, away) menghasilkan ketidakadilan mutlak (ada tim....</li><li>Batas penerapan: Kesalahan implementasi paling mahal pada liga DRR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyalin jadwal SRR mentah-mentah ke paruh kedua tanpa menukar posisi <code>(home, away)</code> menghasilkan ketidakadilan mutlak (ada tim yang seluruh laganya melawan $B$ selalu di kandang $B$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun paruh kedua secara terprogram: <code>[(away, home) for (home, away) in round_r]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila di $R_1$ tercatat <code>Tim 1 (H) vs Tim 6 (A)</code>, maka di $R_6$ wajib tertulis <code>Tim 6 (H) vs Tim 1 (A)</code>. Latihan: audit cuplikan $4$ laga paruh kedua DRR untuk mendeteksi laga yang lupa dibalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan implementasi paling mahal pada liga DRR.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menukar urutan kolom tanggal sudah cukup tanpa menukar urutan tim tuan rumah dan tamu.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan verifikasi matriks segitiga sebelum publikasi</h3></summary>

  <p><strong>Catatan:</strong> Menjadikan audit keunikan pasangan sebagai gerbang wajib sebelum jadwal dikirim dalam kerangka Kesalahan umum round-robin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjadikan audit keunikan pasangan sebagai gerbang wajib sebelum jadwal dikirim dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menjadikan audit keunikan pasangan sebagai gerbang wajib sebelum jadwal dikirim.</li><li>Rumusan kunci: Sebuah kesalahan satu digit pada satu putaran dapat merusak integritas satu musim turnamen.</li><li>Batas penerapan: Disiplin QA sebelum jadwal diserahkan ke panitia.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah kesalahan satu digit pada satu putaran dapat merusak integritas satu musim turnamen. Audit matriks segitiga memakan kurang dari $1$ menit dan menjamin $100\%$ bebas cacat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan dua cek otomatis atau manual: <code>count_per_team_per_round <= 1</code> dan <code>unique_pairs == n*(n-1)/2</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jadwal $n=8$ ($28$ laga), temukan satu salah tulis <code>4-5</code> menjadi <code>4-6</code>: frekuensi <code>tim 5</code> turun menjadi $6$ dan <code>tim 6</code> naik menjadi $8$, langsung tertangkap! Latihan: audit satu jadwal $n=6$ yang sengaja disisipi satu salah tulis.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin QA sebelum jadwal diserahkan ke panitia.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 13. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mencetak dan membagikan jadwal tanpa sekali pun menghitung frekuensi pasangan unik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan peserta genap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan peserta genap secara terstruktur melalui: Menyusun jadwal lengkap $n=4$ dengan dua cara, Menyusun jadwal lengkap $n=6$ dan audit 15 laga, Menambahkan aturan kandang-tandang optimal pada $n=6$, Latihan kueri cepat pada liga $n=10$ dan $n=12$, Latihan jadwal DRR untuk $n=6$ (10 putaran, 30 laga), Latihan merancang jadwal $n=8$ dengan $2$ lapangan. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menyusun jadwal lengkap $n=4$ dengan dua cara</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan metode lingkaran visual dan rumus $i+j \equiv r \pmod{3}$ dalam kerangka Latihan peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan metode lingkaran visual dan rumus $i+j \equiv r \pmod{3}$ serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membandingkan metode lingkaran visual dan rumus $i+j \equiv r \pmod{3}$.</li><li>Rumusan kunci: Mengerjakan $n=4$ melalui dua sudut pandang berbeda memastikan pembaca melihat ekuivalensi penuh antara rotasi geometri dan....</li><li>Batas penerapan: Latihan dasar ganda untuk $n=4$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengerjakan $n=4$ melalui dua sudut pandang berbeda memastikan pembaca melihat ekuivalensi penuh antara rotasi geometri dan aritmetik modulo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun putaran $1..3$ menggunakan metode dua baris terkunci lalu cocokkan tiap pasangan dengan hasil $j = (r - i) \bmod 3$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $R_1$: <code>1-4, 2-3</code>; $R_2$: <code>1-2, 3-4</code>; $R_3$: <code>1-3, 2-4</code> (total $6$ laga, semua unik). Latihan: geser tim $1$ sebagai jangkar dan verifikasi jadwal yang dihasilkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar ganda untuk $n=4$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 12 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memutar $3$ tim sisanya sehingga menghasilkan pasangan sama di $R_2$ dan $R_3$.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun jadwal lengkap $n=6$ dan audit 15 laga</h3></summary>

  <p><strong>Catatan:</strong> Melatih konstruksi $m=5$ dengan jangkar tim $6$ secara lengkap dalam kerangka Latihan peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih konstruksi $m=5$ dengan jangkar tim $6$ secara lengkap untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Melatih konstruksi $m=5$ dengan jangkar tim $6$ secara lengkap.</li><li>Rumusan kunci: Dengan $n=6$, terdapat $5$ putaran dan $3$ laga per putaran ($15$ laga total).</li><li>Batas penerapan: Latihan inti skala kecil genap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $n=6$, terdapat $5$ putaran dan $3$ laga per putaran ($15$ laga total).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi putaran $r=0..4$ menggunakan $i+j \equiv r \pmod{5}$ lalu lengkapi matriks segitiga $6 \times 6$ sebagai bukti verifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (menggunakan jangkar berbeda, yaitu tim $1$ tetap dan himpunan dinamis $\{2,3,4,5,6\}$): $R_1$: 1&ndash;2, 3&ndash;6, 4&ndash;5; $R_2$: 2&ndash;3, 4&ndash;6, 1&ndash;5; $R_3$: 2&ndash;4, 1&ndash;3, 5&ndash;6; $R_4$: 2&ndash;5, 3&ndash;4, 1&ndash;6; $R_5$: 2&ndash;6, 3&ndash;5, 1&ndash;4. Latihan: isikan seluruh $15$ nomor putaran tersebut ke dalam matriks segitiga atas $6 \times 6$ dan verifikasi tidak ada satu pun sel kosong maupun duplikat.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan inti skala kecil genap.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar ketika menghitung <code>1 + 4 = 5 ≡ 0 mod 5</code> dengan label $1$-based.</p>

  </details>

  <details>
  <summary><h3>C. Menambahkan aturan kandang-tandang optimal pada $n=6$</h3></summary>

  <p><strong>Catatan:</strong> Mencapai batas minimum $n-2 = 4$ <em>break</em> de Werra dalam kerangka Latihan peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencapai batas minimum $n-2 = 4$ <em>break</em> de Werra lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mencapai batas minimum $n-2 = 4$ <em>break</em> de Werra.</li><li>Rumusan kunci: Pada $n=6$, batas minimum teoritis break adalah $4$.</li><li>Batas penerapan: Latihan optimasi keadilan kandang-tandang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n=6$, batas minimum teoritis <em>break</em> adalah $4$. Dengan orientasi selisih siklis dan pergantian jangkar, batas ini langsung tercapai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda H/A pada jangkar $6$ bergantian <code>H, A, H, A, H</code>, lalu atur pasangan non-jangkar menurut aturan de Werra dan hitung total <em>break</em> seluruh $6$ tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim jangkar $6$ memiliki <code>0 break</code> (<code>H-A-H-A-H</code>), satu tim pasangan memiliki <code>0 break</code>, dan $4$ tim sisanya masing-masing <code>1 break</code> (total tepat $4$!). Latihan: verifikasi untaian H/A setiap tim $1..5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan optimasi keadilan kandang-tandang.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi label H/A secara acak sehingga total <em>break</em> membengkak di atas $8$.</p>

  </details>

  <details>
  <summary><h3>D. Latihan kueri cepat pada liga $n=10$ dan $n=12$</h3></summary>

  <p><strong>Catatan:</strong> Menghindari penulisan tabel raksasa saat soal hanya menanyakan satu laga dalam kerangka Latihan peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari penulisan tabel raksasa saat soal hanya menanyakan satu laga sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghindari penulisan tabel raksasa saat soal hanya menanyakan satu laga.</li><li>Rumusan kunci: Pada $n=10$ ($45$ laga) dan $n=12$ ($66$ laga), kueri $O(1)$ dari Bab 6 jauh lebih efisien dan minim kesalahan salin.</li><li>Batas penerapan: Latihan kueri skala menengah tanpa membangun tabel penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n=10$ ($45$ laga) dan $n=12$ ($66$ laga), kueri $O(1)$ dari Bab 6 jauh lebih efisien dan minim kesalahan salin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <code>b0 = (r0 - a0) % m</code> untuk mencari lawan, dan <code>r0 = (a0 + b0) % m</code> untuk mencari nomor putaran pertemuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=10$ ($m=9$), Putaran $1$ memuat: 1&ndash;10, 2&ndash;9, 3&ndash;8, 4&ndash;7, 5&ndash;6. Pada $n=12$ ($m=11$), Putaran $1$ memuat: 1&ndash;12, 2&ndash;11, 3&ndash;10, 4&ndash;9, 5&ndash;8, 6&ndash;7. Latihan: cari kapan tim $4$ dan tim $9$ bertemu pada $n=12$, lalu cek lawan tim $12$ di Putaran $8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan kueri skala menengah tanpa membangun tabel penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan $m=9$ (untuk $n=10$) dari $m=11$ (untuk $n=12$).</p>

  </details>

  <details>
  <summary><h3>E. Latihan jadwal DRR untuk $n=6$ (10 putaran, 30 laga)</h3></summary>

  <p><strong>Catatan:</strong> Membangun musim penuh kandang-tandang dengan membalik paruh pertama dalam kerangka Latihan peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun musim penuh kandang-tandang dengan membalik paruh pertama sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membangun musim penuh kandang-tandang dengan membalik paruh pertama.</li><li>Rumusan kunci: DRR untuk $n=6$ terdiri atas $10$ putaran, $3$ laga per putaran, dan setiap tim tepat memainkan $5$ laga kandang serta $5$....</li><li>Batas penerapan: Latihan konstruksi liga DRR penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DRR untuk $n=6$ terdiri atas $10$ putaran, $3$ laga per putaran, dan setiap tim tepat memainkan $5$ laga kandang serta $5$ laga tandang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil jadwal SRR $n=6$ teraudit dari Subbab B–C, lalu bentuk $R_6..R_{10}$ dengan membalik seluruh pasangan <code>(H, A)</code> pada $R_1..R_5$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $R_1$ memuat <code>1(H)-6(A), 2(H)-5(A), 3(A)-4(H)</code>, maka $R_6$ memuat <code>6(H)-1(A), 5(H)-2(A), 4(H)-3(A)</code>. Latihan: audit total <code>Kandang == Tandang == 5</code> untuk seluruh $6$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan konstruksi liga DRR penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat urutan paruh kedua acak sehingga jarak dua laga antar-tim yang sama tidak lagi seragam.</p>

  </details>

  <details>
  <summary><h3>F. Latihan merancang jadwal $n=8$ dengan $2$ lapangan</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan konstruksi SRR genap dengan pemecahan gelombang Bab 9 dalam kerangka Latihan peserta genap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan konstruksi SRR genap dengan pemecahan gelombang Bab 9 dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan konstruksi SRR genap dengan pemecahan gelombang Bab 9.</li><li>Rumusan kunci: Liga $n=8$ ($28$ laga, $7$ putaran) dengan $2$ lapangan membutuhkan $14$ sesi waktu terbagi rapi menjadi $2$ gelombang per putaran.</li><li>Batas penerapan: Integrasi jadwal genap dengan batasan lapangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Liga $n=8$ ($28$ laga, $7$ putaran) dengan $2$ lapangan membutuhkan $14$ sesi waktu terbagi rapi menjadi $2$ gelombang per putaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah setiap putaran $R_r$ ($4$ laga) menjadi Sesi $r$A ($2$ laga) dan Sesi $r$B ($2$ laga), lalu terapkan rotasi gelombang agar tiap tim merata di sesi awal dan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $R_1$, Sesi 1A: <code>1-8, 2-7</code> dan Sesi 1B: <code>3-6, 4-5</code>. Pada $R_2$, geser urutan laga: Sesi 2A: <code>3-7, 4-6</code> dan Sesi 2B: <code>1-2, 5-8</code>. Latihan: susun pembagian gelombang untuk $R_3$ dan $R_4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi jadwal genap dengan batasan lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 14. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh tim yang sama di Sesi 1A dan Sesi 1B pada putaran yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan peserta ganjil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan peserta ganjil secara terstruktur melalui: Menyusun jadwal lengkap $n=5$ dengan rumus langsung mod $5$, Menyusun jadwal lengkap $n=7$ dan audit 21 laga, Membuktikan keseimbangan sempurna $3$ kandang / $3$ tandang di $n=7$, Latihan kueri cepat pada turnamen $n=9$ dan $n=11$, Latihan mengubah jadwal $n=8$ menjadi $n=7$ (drop-out satu tim). Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Menyusun jadwal lengkap $n=5$ dengan rumus langsung mod $5$</h3></summary>

  <p><strong>Catatan:</strong> Melatih konstruksi tanpa tim bayangan menggunakan invers $2^{-1} \equiv 3 \pmod{5}$ dalam kerangka Latihan peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih konstruksi tanpa tim bayangan menggunakan invers $2^{-1} \equiv 3 \pmod{5}$ serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Melatih konstruksi tanpa tim bayangan menggunakan invers $2^{-1} \equiv 3 \pmod{5}$.</li><li>Rumusan kunci: Untuk $n=5$, setiap putaran memiliki $2$ pertandingan dan tepat $1$ bye dengan total $10$ laga.</li><li>Batas penerapan: Latihan dasar ganjil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=5$, setiap putaran memiliki $2$ pertandingan dan tepat $1$ <em>bye</em> dengan total $10$ laga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $b_0 = 3 r_0 \bmod 5$ untuk penerima <em>bye</em> dan pasangkan sisanya dengan $i_0 + j_0 \equiv r_0 \pmod{5}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: urutan <em>bye</em> $R_1..R_5$ adalah <code>1, 4, 2, 5, 3</code>, dan seluruh $10$ laga sesuai daftar Bab 4D. Latihan: gambar $5$ segitiga/ruas pada segilima beraturan untuk memvisualisasikan setiap putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 13 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung $2^{-1} \bmod 5$ sebagai $2$ alih-alih $3$ ($2 \cdot 3 = 6 \equiv 1$).</p>

  </details>

  <details>
  <summary><h3>B. Menyusun jadwal lengkap $n=7$ dan audit 21 laga</h3></summary>

  <p><strong>Catatan:</strong> Melatih konstruksi $7$ putaran dengan $3$ laga dan $1$ <em>bye</em> per putaran dalam kerangka Latihan peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih konstruksi $7$ putaran dengan $3$ laga dan $1$ <em>bye</em> per putaran untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Melatih konstruksi $7$ putaran dengan $3$ laga dan $1$ <em>bye</em> per putaran.</li><li>Rumusan kunci: Untuk $n=7$, gunakan $2^{-1} \equiv 4 \pmod{7}$.</li><li>Batas penerapan: Latihan skala kecil-menengah ganjil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=7$, gunakan $2^{-1} \equiv 4 \pmod{7}$. Total pertandingan adalah $21$ dan setiap tim tepat istirahat $1$ kali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan penerima <em>bye</em> tiap putaran lewat $b_0 = 4 r_0 \bmod 7$, lalu isi $3$ pasangan non-<em>bye</em> yang memenuhi $i_0 + j_0 \equiv r_0 \pmod{7}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $R_1$: 2&ndash;7, 3&ndash;6, 4&ndash;5 (<em>bye</em> 1); $R_2$: 1&ndash;2, 3&ndash;7, 4&ndash;6 (<em>bye</em> 5); $R_7$: 1&ndash;7, 2&ndash;6, 3&ndash;5 (<em>bye</em> 4). Latihan: lengkapi $R_3, R_4, R_5, R_6$ dan cek matriks segitiga $7 \times 7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan skala kecil-menengah ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu pasangan atau mengulangi satu <em>bye</em> di putaran berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan keseimbangan sempurna $3$ kandang / $3$ tandang di $n=7$</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan aturan selisih siklis $1 \le (j-i) \bmod 7 \le 3$ dalam kerangka Latihan peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan selisih siklis $1 \le (j-i) \bmod 7 \le 3$ lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerapkan aturan selisih siklis $1 \le (j-i) \bmod 7 \le 3$.</li><li>Rumusan kunci: Pada $n=7$, setiap tim bertanding $6$ kali.</li><li>Batas penerapan: Latihan orientasi kandang-tandang sempurna untuk $n$ ganjil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n=7$, setiap tim bertanding $6$ kali. Aturan selisih siklis menjamin setiap tim tepat memperoleh $3$ laga kandang dan $3$ laga tandang tanpa pengecualian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap pasangan $\{i_0, j_0\}$, hitung $d = (j_0 - i_0) \bmod 7$. Tetapkan <code>i</code> sebagai tuan rumah bila $d \in \{1, 2, 3\}$, dan <code>j</code> bila $d \in \{4, 5, 6\}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim <code>1</code> ($i_0=0$) menjadi tuan rumah melawan tim <code>2, 3, 4</code> ($d=1,2,3$) dan bertandang melawan tim <code>5, 6, 7</code> ($d=4,5,6$). Latihan: verifikasi jumlah <code>Kandang</code> dan <code>Tandang</code> tim <code>4</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan orientasi kandang-tandang sempurna untuk $n$ ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan <code>tim kecil selalu kandang</code> yang justru merusak keadilan menjadi $(6K, 0T)$ untuk tim $1$.</p>

  </details>

  <details>
  <summary><h3>D. Latihan kueri cepat pada turnamen $n=9$ dan $n=11$</h3></summary>

  <p><strong>Catatan:</strong> Menentukan penerima <em>bye</em> dan pasangan laga tertentu dalam $O(1)$ dalam kerangka Latihan peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan penerima <em>bye</em> dan pasangan laga tertentu dalam $O(1)$ sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menentukan penerima <em>bye</em> dan pasangan laga tertentu dalam $O(1)$.</li><li>Rumusan kunci: Untuk $n=9$, $2^{-1} \equiv 5 \pmod{9}$ dan total $36$ laga.</li><li>Batas penerapan: Kueri cepat turnamen ganjil menengah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=9$, $2^{-1} \equiv 5 \pmod{9}$ dan total $36$ laga. Untuk $n=11$, $2^{-1} \equiv 6 \pmod{11}$ dan total $55$ laga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <code>bye = (r0 * ((n+1)//2)) % n + 1</code> dan <code>lawan = (r0 - (a-1)) % n + 1</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=9$, Putaran $4$ ($r_0=3$): tim <em>bye</em> adalah <code>(3 * 5) % 9 + 1 = 7</code>! Cek <code>r9[3]</code>: benar, tim <code>7</code> <em>bye</em>! Latihan: cari tim <em>bye</em> di Putaran $6$ dan lawan tim $3$ di Putaran $8$ untuk $n=11$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kueri cepat turnamen ganjil menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambah <code>+1</code> setelah mengambil sisa modulo saat melapor ke panitia.</p>

  </details>

  <details>
  <summary><h3>E. Latihan mengubah jadwal $n=8$ menjadi $n=7$ (drop-out satu tim)</h3></summary>

  <p><strong>Catatan:</strong> Menangani kasus darurat ketika satu peserta mengundurkan diri sebelum liga dimulai dalam kerangka Latihan peserta ganjil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani kasus darurat ketika satu peserta mengundurkan diri sebelum liga dimulai sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menangani kasus darurat ketika satu peserta mengundurkan diri sebelum liga dimulai.</li><li>Rumusan kunci: Karena jadwal $n=7$ isomorfis dengan jadwal $n=8$ dikurangi satu tim, panitia tidak perlu membangun ulang jadwal dari nol bila....</li><li>Batas penerapan: Fleksibilitas operasional menghadapi pembatalan mendadak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena jadwal $n=7$ isomorfis dengan jadwal $n=8$ dikurangi satu tim, panitia tidak perlu membangun ulang jadwal dari nol bila satu peserta mundur: cukup ganti tim yang mundur menjadi <em>bye</em>!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tim yang mengundurkan diri sebagai <code>BYE</code>, lalu tukar labelnya dengan tim jangkar $n$ jika ingin struktur putaran tetap kanonik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam liga $8$ tim yang sudah siap cetak, bila tim $8$ mundur, cukup ubah seluruh baris <code>vs 8</code> menjadi <code>BYE</code>; seluruh sisa $21$ laga langsung sah untuk $n=7$! Latihan: jelaskan dampaknya jika dua tim ($7$ dan $8$) sekaligus mundur.</p>

  <h4>Batas Cakupan</h4>
  <p>Fleksibilitas operasional menghadapi pembatalan mendadak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 15. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengunduran diri $1$ tim mewajibkan panitia merancang ulang jadwal dari awal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita jadwal liga kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Soal cerita jadwal liga kecil secara terstruktur melalui: Turnamen catur antar-kelas ($n=6$, 1 meja per sesi vs 3 meja), Liga futsal akhir pekan ($n=8$, 2 lapangan, 2 hari), Pertukaran jadwal rapat tim kerja ($n=5$ divisi), Turnamen sekolah dengan $n=10$ peserta dan batas $1$ laga/hari, Analisis kasus jumlah peserta ganjil yang ditambah tim undangan. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Turnamen catur antar-kelas ($n=6$, 1 meja per sesi vs 3 meja)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung total waktu dan menyusun daftar laga sesuai jumlah papan catur dalam kerangka Soal cerita jadwal liga kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total waktu dan menyusun daftar laga sesuai jumlah papan catur dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghitung total waktu dan menyusun daftar laga sesuai jumlah papan catur.</li><li>Rumusan kunci: Enam tim kelas memainkan $15$ laga SRR; jumlah sesi sangat bergantung pada banyaknya papan catur $L$ yang tersedia serentak.</li><li>Batas penerapan: Penerapan praktis pada turnamen papan/meja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam tim kelas memainkan $15$ laga SRR; jumlah sesi sangat bergantung pada banyaknya papan catur $L$ yang tersedia serentak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T_{\text{laga}} = 15$, tentukan sesi per putaran $\lceil 3 / L \rceil$, dan tetapkan jadwal dari templat $n=6$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $3$ papan catur, turnamen tuntas dalam $5$ sesi ($5 \times 30$ menit = $2{,}5$ jam). Bila hanya $2$ papan, mode padat menuntaskannya dalam $\lceil 15/2 \rceil = 8$ sesi ($4$ jam). Latihan: hitung durasi jika tiap laga $20$ menit dengan $3$ papan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis pada turnamen papan/meja.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 14 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan waktu istirahat jeda antar-babak saat memperkirakan total durasi riil.</p>

  </details>

  <details>
  <summary><h3>B. Liga futsal akhir pekan ($n=8$, 2 lapangan, 2 hari)</h3></summary>

  <p><strong>Catatan:</strong> Mengalokasikan $28$ pertandingan dalam $4$ slot pagi-sore per hari dalam kerangka Soal cerita jadwal liga kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalokasikan $28$ pertandingan dalam $4$ slot pagi-sore per hari serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengalokasikan $28$ pertandingan dalam $4$ slot pagi-sore per hari.</li><li>Rumusan kunci: Dua lapangan selama dua hari memberi kapasitas maksimal $L \times \text{sesi/hari} \times 2$ laga.</li><li>Batas penerapan: Perencanaan kapasitas waktu turnamen olahraga amatir.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua lapangan selama dua hari memberi kapasitas maksimal $L \times \text{sesi/hari} \times 2$ laga. Pastikan kapasitas $\ge 28$ dan tiap tim punya jeda antar-laga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung slot minimal $\lceil 28/2 \rceil = 14$ sesi ($7$ sesi per hari). Susun $R_1..R_7$ masing-masing menjadi $2$ gelombang berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila setiap laga berdurasi $30$ menit, $7$ sesi per lapangan membutuhkan $3{,}5$ jam bersih per hari (cukup dalam satu pagi hingga siang!). Latihan: sesuaikan jadwal bila hari pertama hanya tersedia $2$ jam ($4$ sesi).</p>

  <h4>Batas Cakupan</h4>
  <p>Perencanaan kapasitas waktu turnamen olahraga amatir.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjadwalkan satu tim tampil di dua lapangan berbeda pada slot jam yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertukaran jadwal rapat tim kerja ($n=5$ divisi)</h3></summary>

  <p><strong>Catatan:</strong> Mengadaptasi model <em>bye</em> menjadi slot tugas pencatat atau moderator dalam kerangka Soal cerita jadwal liga kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengadaptasi model <em>bye</em> menjadi slot tugas pencatat atau moderator untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengadaptasi model <em>bye</em> menjadi slot tugas pencatat atau moderator.</li><li>Rumusan kunci: Dalam pertemuan bilateral $5$ divisi, bye pada tiap putaran dapat diberi peran produktif sebagai divisi moderator/evaluator....</li><li>Batas penerapan: Penerapan non-olahraga SRR pada manajemen organisasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pertemuan bilateral $5$ divisi, <code>bye</code> pada tiap putaran dapat diberi peran produktif sebagai divisi moderator/evaluator atau istirahat bergilir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai jadwal $n=5$ ($5$ putaran, $2$ pasang rapat per putaran) dan alokasikan divisi penerima <em>bye</em> sebagai penyusun notulen putaran tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $R_1$, Divisi <code>2-5</code> dan <code>3-4</code> berdiskusi sementara Divisi <code>1</code> menjadi moderator. Dalam $5$ hari kerja (Senin–Jumat), setiap divisi tepat berdiskusi $4$ kali dan memoderatori $1$ kali! Latihan: susun agenda serupa untuk $7$ divisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan non-olahraga SRR pada manajemen organisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan peserta penerima <em>bye</em> tanpa kejelasan peran saat waktu kerjanya tetap dihitung aktif.</p>

  </details>

  <details>
  <summary><h3>D. Turnamen sekolah dengan $n=10$ peserta dan batas $1$ laga/hari</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan batasan minimal $9$ hari tanding dengan rotasi akhir pekan dalam kerangka Soal cerita jadwal liga kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan batasan minimal $9$ hari tanding dengan rotasi akhir pekan lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggunakan batasan minimal $9$ hari tanding dengan rotasi akhir pekan.</li><li>Rumusan kunci: Jika tiap tim hanya diizinkan bermain maksimal $1$ kali sehari, jumlah hari minimum otomatis sama dengan jumlah putaran logis....</li><li>Batas penerapan: Pemetaan jadwal SRR ke hari kerja sekolah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tiap tim hanya diizinkan bermain maksimal $1$ kali sehari, jumlah hari minimum otomatis sama dengan jumlah putaran logis ($n-1 = 9$ hari untuk $n=10$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan $R_1..R_9$ ke tanggal kalender menggunakan aturan hari aktif (mis. Senin–Jumat, lewati Sabtu–Minggu) sehingga total rentang kalender terukur jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mulai Senin pekan $1$, $R_1..R_5$ selesai Jumat pekan $1$, dan $R_6..R_9$ selesai Kamis pekan $2$ (total $11$ hari kalender, $9$ hari tanding, $45$ laga). Latihan: hitung tanggal selesai bila hanya digelar Sabtu dan Minggu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemetaan jadwal SRR ke hari kerja sekolah.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk $2$ putaran logis ke satu hari sehingga melanggar batas kelelahan maksimal $1$ laga/hari.</p>

  </details>

  <details>
  <summary><h3>E. Analisis kasus jumlah peserta ganjil yang ditambah tim undangan</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan dampak biaya dan waktu menambah $1$ tim dari $n=7$ ke $n=8$ dalam kerangka Soal cerita jadwal liga kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dampak biaya dan waktu menambah $1$ tim dari $n=7$ ke $n=8$ sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membandingkan dampak biaya dan waktu menambah $1$ tim dari $n=7$ ke $n=8$.</li><li>Rumusan kunci: Menambah $1$ tim undangan pada turnamen ganjil $n=7$ mengubahnya menjadi genap $n=8$: jumlah putaran sama sekali tidak....</li><li>Batas penerapan: Wawasan strategis unik dari perbandingan $n$ ganjil vs $n+1$ genap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambah $1$ tim undangan pada turnamen ganjil $n=7$ mengubahnya menjadi genap $n=8$: <strong>jumlah putaran sama sekali tidak bertambah</strong> (tetap $7$ putaran!), dan seluruh <em>bye</em> hilang!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $(n=7, T=7, \text{laga}=21, \text{bye}=7)$ dengan $(n=8, T=7, \text{laga}=28, \text{bye}=0)$: tambahan tepat $7$ laga untuk mengisi slot yang sebelumnya kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panitia turnamen $7$ tim sering mengundang tim ke-$8$ agar tidak ada tim yang menganggur di pinggir lapangan setiap putaran dan pendapatan tiket meningkat $33\%$ tanpa memperpanjang jumlah hari! Latihan: bandingkan $n=9$ vs $n=10$ dengan analisis yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan strategis unik dari perbandingan $n$ ganjil vs $n+1$ genap.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 16. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah $1$ tim selalu menambah $1$ putaran tambahan pada jadwal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir jumlah putaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menaksir jumlah putaran secara terstruktur melalui: Aturan praktis kilat: $n-1$ (genap) vs $n$ (ganjil), Menaksir putaran efektif dengan batasan $k$ laga per tim per hari, Menaksir total waktu sewa lapangan dari rumus $n(n-1) \cdot d / (2L)$, Perbandingan SRR vs sistem gugur (knockout) dalam jumlah laga, Menaksir kebutuhan jumlah wasit simultan per putaran. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Aturan praktis kilat: $n-1$ (genap) vs $n$ (ganjil)</h3></summary>

  <p><strong>Catatan:</strong> Menjawab pertanyaan jumlah putaran minimum dalam 1 detik untuk sembarang $n$ dalam kerangka Menaksir jumlah putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjawab pertanyaan jumlah putaran minimum dalam 1 detik untuk sembarang $n$ sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menjawab pertanyaan jumlah putaran minimum dalam 1 detik untuk sembarang $n$.</li><li>Rumusan kunci: Untuk kapasitas lapangan tak terbatas ($\ge \lfloor n/2 \rfloor$), jumlah putaran minimum adalah $T = n - 1$ jika $n$ genap,....</li><li>Batas penerapan: Taksiran cepat tanpa menghitung kombinasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kapasitas lapangan tak terbatas ($\ge \lfloor n/2 \rfloor$), jumlah putaran minimum adalah $T = n - 1$ jika $n$ genap, dan $T = n$ jika $n$ ganjil — dapat ditulis tunggal sebagai $T = 2\lceil n/2 \rceil - 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa digit satuan $n$: jika genap (<code>0,2,4,6,8</code>) kurangi $1$; jika ganjil (<code>1,3,5,7,9</code>) biarkan tetap $n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=14 \to 13$ putaran; $n=15 \to 15$ putaran; $n=20 \to 19$ putaran; $n=21 \to 21$ putaran. Latihan: tentukan jumlah putaran SRR dan DRR untuk $n = 11, 12, 18, 19$.</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran cepat tanpa menghitung kombinasi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 15 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $n-1$ untuk $n$ ganjil karena lupa memperhitungkan giliran <em>bye</em>.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir putaran efektif dengan batasan $k$ laga per tim per hari</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan beberapa putaran logis dalam satu hari jika fisik mengizinkan dalam kerangka Menaksir jumlah putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan beberapa putaran logis dalam satu hari jika fisik mengizinkan dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan beberapa putaran logis dalam satu hari jika fisik mengizinkan.</li><li>Rumusan kunci: Jika setiap tim boleh bertanding maksimal $k$ kali per hari dan lapangan mencukupi, jumlah hari minimum turun menjadi $\lceil....</li><li>Batas penerapan: Optimasi kompresi hari pada turnamen singkat akhir pekan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap tim boleh bertanding maksimal $k$ kali per hari dan lapangan mencukupi, jumlah hari minimum turun menjadi $\lceil T / k \rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $T$ dari Subbab A, lalu bagi dengan $k$ dan bulatkan ke atas: $H = \lceil T / k \rceil$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: liga $8$ tim ($T=7$) dengan aturan maksimal $2$ laga per tim per hari cukup berlangsung $\lceil 7/2 \rceil = 4$ hari (bila $4$ lapangan tersedia). Latihan: hitung hari minimum untuk $n=12$ dengan $k=3$ laga/hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi kompresi hari pada turnamen singkat akhir pekan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas kapasitas lapangan $L$ saat memampatkan beberapa putaran dalam satu hari.</p>

  </details>

  <details>
  <summary><h3>C. Menaksir total waktu sewa lapangan dari rumus $n(n-1) \cdot d / (2L)$</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi parameter $n$, durasi laga $d$, dan jumlah lapangan $L$ ke jam sewa dalam kerangka Menaksir jumlah putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi parameter $n$, durasi laga $d$, dan jumlah lapangan $L$ ke jam sewa serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengonversi parameter $n$, durasi laga $d$, dan jumlah lapangan $L$ ke jam sewa.</li><li>Rumusan kunci: Estimasi kasar total jam sewa per lapangan adalah $\frac{n(n-1) \cdot d}{2L}$ (dibulatkan ke kelipatan $d$ terdekat di atasnya).</li><li>Batas penerapan: Perkiraan anggaran dan logistik sebelum jadwal rinci disusun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi kasar total jam sewa per lapangan adalah $\frac{n(n-1) \cdot d}{2L}$ (dibulatkan ke kelipatan $d$ terdekat di atasnya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan $n$, durasi satu laga termasuk jeda pergantian tim ($d$ jam), dan jumlah lapangan $L$ ke rumus, lalu tambahkan margin $10\%$ untuk risiko cuaca atau perpanjangan waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=10$ ($45$ laga), $d=1$ jam/laga, $L=3$ lapangan $\implies 45 / 3 = 15$ jam operasional per lapangan. Latihan: taksir jam sewa untuk $n=12, d=45$ menit, $L=4$ lapangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perkiraan anggaran dan logistik sebelum jadwal rinci disusun.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan durasi pertandingan bersih tanpa menambahkan waktu pemanasan atau pergantian tim.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan SRR vs sistem gugur (knockout) dalam jumlah laga</h3></summary>

  <p><strong>Catatan:</strong> Memilih format kompetisi yang paling realistis untuk tenggat waktu terbatas dalam kerangka Menaksir jumlah putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih format kompetisi yang paling realistis untuk tenggat waktu terbatas untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memilih format kompetisi yang paling realistis untuk tenggat waktu terbatas.</li><li>Rumusan kunci: SRR membutuhkan $n(n-1)/2$ laga (kuadratik), sementara sistem gugur tunggal hanya membutuhkan $n - 1$ laga (linier).</li><li>Batas penerapan: Analisis pemilihan format berdasarkan batas waktu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SRR membutuhkan $n(n-1)/2$ laga (kuadratik), sementara sistem gugur tunggal hanya membutuhkan $n - 1$ laga (linier). Rasio bebannya tepat $n/2$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $\frac{n(n-1)/2}{n-1} = \frac{n}{2}$ untuk melihat berapa kali lipat lebih berat format SRR dibanding sistem gugur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=16$ tim, sistem gugur hanya $15$ laga ($4$ putaran), sedangkan SRR menuntut $120$ laga ($15$ putaran) — tepat $8$ kali lipat! Latihan: hitung rasio SRR vs gugur untuk $n=32$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pemilihan format berdasarkan batas waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih SRR penuh untuk turnamen $32$ tim dalam satu hari tanpa menghitung lonjakan $496$ laga.</p>

  </details>

  <details>
  <summary><h3>E. Menaksir kebutuhan jumlah wasit simultan per putaran</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan batas $\lfloor n/2 \rfloor$ dengan anggaran tenaga pelaksana dalam kerangka Menaksir jumlah putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan batas $\lfloor n/2 \rfloor$ dengan anggaran tenaga pelaksana lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghubungkan batas $\lfloor n/2 \rfloor$ dengan anggaran tenaga pelaksana.</li><li>Rumusan kunci: Jumlah wasit aktif maksimum yang dibutuhkan secara bersamaan adalah $W = \min(L, \lfloor n/2 \rfloor) \times w_0$, di mana....</li><li>Batas penerapan: Aplikasi penaksiran sumber daya operasional.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah wasit aktif maksimum yang dibutuhkan secara bersamaan adalah $W = \min(L, \lfloor n/2 \rfloor) \times w_0$, di mana $w_0$ adalah jumlah wasit per laga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung laga simultan efektif $S = \min(L, \lfloor n/2 \rfloor)$ dan kalikan dengan kebutuhan wasit per lapangan ($w_0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada liga $9$ tim ($\lfloor 9/2 \rfloor = 4$) dengan $4$ lapangan dan $2$ wasit per laga, dibutuhkan minimal $8$ wasit bertugas serentak (atau $10$ dengan rotasi istirahat). Latihan: hitung kebutuhan wasit untuk $n=12$ dengan $5$ lapangan dan $w_0=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi penaksiran sumber daya operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 17. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah wasit dari $n/2$ tanpa membatasi dengan jumlah lapangan $L$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Round-robin dan kongruensi sisa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Round-robin dan kongruensi sisa secara terstruktur melalui: Dekomposisi 1-faktorisasi graf lengkap $K_{2k}$, Pewarnaan tepi $K_{2k+1}$ dengan $2k+1$ warna, Kelas kongruensi selisih dan invarian jarak melingkar, Struktur siklus sempurna (perfect 1-factorization) untuk $p+1$, Generalisasi penjadwalan ke lapangan hingga dan tabel berpasangan. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Dekomposisi 1-faktorisasi graf lengkap $K_{2k}$</h3></summary>

  <p><strong>Catatan:</strong> Memahami jadwal SRR sebagai partisi sisi $K_{2k}$ menjadi $2k-1$ pencocokan sempurna dalam kerangka Round-robin dan kongruensi sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami jadwal SRR sebagai partisi sisi $K_{2k}$ menjadi $2k-1$ pencocokan sempurna sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Memahami jadwal SRR sebagai partisi sisi $K_{2k}$ menjadi $2k-1$ pencocokan sempurna.</li><li>Rumusan kunci: Dalam teori graf, tiap putaran SRR genap adalah satu 1-faktor (pencocokan sempurna), dan keseluruhan jadwal $n-1$ putaran....</li><li>Batas penerapan: Kaitan konseptual singkat ke teori graf; bukti lanjutannya berada di cabang Matematika Diskrit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam teori graf, tiap putaran SRR genap adalah satu <em>1-faktor</em> (pencocokan sempurna), dan keseluruhan jadwal $n-1$ putaran adalah sebuah <em>1-faktorisasi</em> dari graf lengkap $K_{2k}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan tiap tim sebagai simpul $K_{2k}$, tiap pertandingan sebagai sisi, dan tiap putaran kongruensi $i+j \equiv r \pmod{2k-1}$ sebagai satu kelas warna sisi ($2k-1$ warna).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $K_6$ memiliki $15$ sisi yang diwarnai $5$ warna (masing-masing $3$ sisi lepas) sesuai jadwal $n=6$ Bab 3D. Untuk $K_8$, terdapat tepat $6.240$ 1-faktorisasi non-isomorfik (OEIS A000438)! Latihan: sebutkan jumlah simpul, sisi, dan warna sisi untuk $K_{10}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan konseptual singkat ke teori graf; bukti lanjutannya berada di cabang Matematika Diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 16 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hanya ada satu jadwal SRR unik untuk $n=8$ (padahal ada ribuan kelas non-isomorfik).</p>

  </details>

  <details>
  <summary><h3>B. Pewarnaan tepi $K_{2k+1}$ dengan $2k+1$ warna</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan jadwal ganjil sebagai pewarnaan sisi optimal indeks kromatik $2k+1$ dalam kerangka Round-robin dan kongruensi sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan jadwal ganjil sebagai pewarnaan sisi optimal indeks kromatik $2k+1$ sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menafsirkan jadwal ganjil sebagai pewarnaan sisi optimal indeks kromatik $2k+1$.</li><li>Rumusan kunci: Karena setiap warna pada $K_{2k+1}$ paling banyak menutupi $k$ sisi saling lepas, seluruh $\binom{2k+1}{2} = k(2k+1)$ sisi....</li><li>Batas penerapan: Perspektif pewarnaan tepi pada jumlah peserta ganjil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap warna pada $K_{2k+1}$ paling banyak menutupi $k$ sisi saling lepas, seluruh $\binom{2k+1}{2} = k(2k+1)$ sisi wajib membutuhkan tepat $2k+1$ warna (satu simpul tak terliput per warna = <em>bye</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus satu simpul jangkar $\infty$ dari 1-faktorisasi $K_{2k+2}$; seluruh $2k+1$ kelas warna yang tersisa otomatis membentuk pewarnaan sisi optimal dari $K_{2k+1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghapus tim <code>6</code> dari jadwal $K_6$ langsung menghasilkan pewarnaan sisi optimal $5$ warna pada $K_5$, dengan $2$ sisi per warna dan $1$ simpul istirahat. Latihan: turunkan pewarnaan $K_7$ dari $K_8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perspektif pewarnaan tepi pada jumlah peserta ganjil.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira indeks kromatik graf lengkap $K_n$ selalu sama dengan $n-1$ untuk semua $n$.</p>

  </details>

  <details>
  <summary><h3>C. Kelas kongruensi selisih dan invarian jarak melingkar</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kelas residu $\pm d \pmod{m}$ sebagai pasangan tepi kongruen dalam kerangka Round-robin dan kongruensi sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kelas residu $\pm d \pmod{m}$ sebagai pasangan tepi kongruen dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menganalisis kelas residu $\pm d \pmod{m}$ sebagai pasangan tepi kongruen.</li><li>Rumusan kunci: Dua tim $i, j \in Z_m$ terhubung dengan jarak siklis $\min((j-i)\bmod m, (i-j)\bmod m) \in \{1, 2, \dots, (m-1)/2\}$.</li><li>Batas penerapan: Struktur simetri siklis yang mendasari konstruksi kongruensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua tim $i, j \in Z_m$ terhubung dengan jarak siklis $\min((j-i)\bmod m, (i-j)\bmod m) \in \{1, 2, \dots, (m-1)/2\}$. Rotasi putaran mempertahankan jarak ini tanpa berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan semua $\binom{m}{2}$ sisi $K_m$ ke dalam $(m-1)/2$ orbit jarak $d$; setiap orbit berisi tepat $m$ sisi (satu per putaran!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $m=7$, terdapat $3$ orbit jarak ($d=1, 2, 3$), masing-masing berisi $7$ sisi ($3 \times 7 = 21$ sisi $K_7$). Setiap putaran memilih tepat $1$ sisi dari tiap orbit! Latihan: hitung ukuran dan banyaknya orbit jarak untuk $m=9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur simetri siklis yang mendasari konstruksi kongruensi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur jarak berarah $(j-i)$ dengan jarak tak berarah $\pm d$ saat menghitung banyaknya orbit.</p>

  </details>

  <details>
  <summary><h3>D. Struktur siklus sempurna (perfect 1-factorization) untuk $p+1$</h3></summary>

  <p><strong>Catatan:</strong> Mengenal sifat istimewa ketika gabungan dua putaran membentuk satu siklus Hamiltonian dalam kerangka Round-robin dan kongruensi sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal sifat istimewa ketika gabungan dua putaran membentuk satu siklus Hamiltonian serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mengenal sifat istimewa ketika gabungan dua putaran membentuk satu siklus Hamiltonian.</li><li>Rumusan kunci: Suatu 1-faktorisasi disebut sempurna (Kotzig) bila gabungan sembarang dua putaran $R_a \cup R_b$ membentuk tepat satu siklus....</li><li>Batas penerapan: Wawasan lanjutan struktur graf lengkap pada prima ganjil; kajian penuh di Matematika Diskrit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu 1-faktorisasi disebut <em>sempurna</em> (Kotzig) bila gabungan sembarang dua putaran $R_a \cup R_b$ membentuk tepat satu siklus panjang $n$. Ini diketahui selalu ada saat $n = p+1$ untuk $p$ prima ganjil!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji gabungan dua putaran berurutan $R_1 \cup R_2$: telusuri rantai <code>a -> lawan di R1 -> lawan di R2 -> ...</code> dan hitung apakah seluruh $n$ tim terkunjungi dalam satu lingkaran tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=6 = 5+1$, gabungkan $R_1$ (<code>1-6, 2-5, 3-4</code>) dan $R_2$ (<code>1-2, 3-5, 4-6</code>): rantai <code>1-6-4-3-5-2-1</code> mengunjungi seluruh $6$ tim dalam satu siklus tunggal! Latihan: uji $R_1 \cup R_2$ pada $n=8 = 7+1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan lanjutan struktur graf lengkap pada prima ganjil; kajian penuh di Matematika Diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap jadwal SRR untuk $n$ genap otomatis menghasilkan siklus tunggal saat dua putaran digabung.</p>

  </details>

  <details>
  <summary><h3>E. Generalisasi penjadwalan ke lapangan hingga dan tabel berpasangan</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan sistem putaran dengan Latin Square simetris idempoten dalam kerangka Round-robin dan kongruensi sisa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan sistem putaran dengan Latin Square simetris idempoten untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menghubungkan sistem putaran dengan Latin Square simetris idempoten.</li><li>Rumusan kunci: Jadwal SRR ganjil ekuivalen dengan Latin Square simetris berorde $n$ di mana entri $(i, j)$ menyatakan nomor putaran pertemuan....</li><li>Batas penerapan: Koneksi ke struktur aljabar tabel kuasigrup / Latin Square.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal SRR ganjil ekuivalen dengan <em>Latin Square</em> simetris berorde $n$ di mana entri $(i, j)$ menyatakan nomor putaran pertemuan dan diagonal $(i, i)$ menyatakan putaran <em>bye</em> tim $i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis entri $L(i, j) = (i + j) \bmod n$ untuk seluruh $i, j \in Z_n$. Karena $L$ simetris dan tiap baris/kolom memuat seluruh $\{0, \dots, n-1\}$, tabel ini secara otomatis valid!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $n=5$, tabel penjumlahan modulo $5$ langsung menjadi tabel jadwal penuh (baris $i$, kolom $j$, isi = putaran $0..4$; diagonal = <em>bye</em>). Latihan: tulis tabel penjumlahan modulo $3$ dan tafsirkan sebagai jadwal $3$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Koneksi ke struktur aljabar tabel kuasigrup / Latin Square.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menghubungkan pembahasan ke Bab 18. <em>Sumber:</em> Wikipedia, <em>Graph factorization</em> (1-factorization of complete graphs, <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $L(i, j) = (i - j) \bmod n$ yang tidak simetris ($L(i, j) \neq L(j, i)$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus jadwal delapan peserta</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus jadwal delapan peserta secara terstruktur melalui: Profil parameter turnamen $n=8$, Konstruksi lengkap seluruh 7 putaran menggunakan modulo 7, Audit matriks segitiga 28 pasangan unik, Penetapan kandang-tandang optimal (6 break de Werra), Adaptasi $n=8$ ke format 2 lapangan (14 sesi) dan kalender 2 pekan, Laporan audit final dan perluasan ke skala lebih besar. Seluruh jadwal dan angka numerik diverifikasi dengan konstruksi modular Python.</p>

  <details>
  <summary><h3>A. Profil parameter turnamen $n=8$</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan seluruh angka target untuk kajian kasus liga $8$ tim dalam kerangka Kajian kasus jadwal delapan peserta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan seluruh angka target untuk kajian kasus liga $8$ tim lengkap dengan langkah audit silang sebelum jadwal diterbitkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menetapkan seluruh angka target untuk kajian kasus liga $8$ tim.</li><li>Rumusan kunci: Liga $n=8$ adalah ukuran standar perempat final/grup besar: $m = 7$ (prima ganjil!), $7$ putaran, $4$ laga per putaran, $28$....</li><li>Batas penerapan: Spesifikasi lengkap kajian kasus penutup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Liga $n=8$ adalah ukuran standar perempat final/grup besar: $m = 7$ (prima ganjil!), $7$ putaran, $4$ laga per putaran, $28$ total pertandingan SRR, dan $0$ <em>bye</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat spesifikasi target: <code>n=8</code>, <code>m=7</code>, <code>jangkar=8</code>, <code>total laga=28</code>, <code>putaran=7</code>, <code>batas break de Werra=6</code>, serta distribusi kandang-tandang <code>(4K, 3T)</code> untuk $4$ tim dan <code>(3K, 4T)</code> untuk $4$ tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh parameter diverifikasi sebelum tabel dibuat: $8 \times 7 / 2 = 28$ laga dan $28 / 4 = 7$ putaran tepat. Latihan: bandingkan profil ini dengan turnamen $n=8$ format DRR.</p>

  <h4>Batas Cakupan</h4>
  <p>Spesifikasi lengkap kajian kasus penutup.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan Bab 17 dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan modulus $m=8$ alih-alih $m=7$ pada tahap awal kajian.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi lengkap seluruh 7 putaran menggunakan modulo 7</h3></summary>

  <p><strong>Catatan:</strong> Menampilkan tabel $R_1$ hingga $R_7$ yang seluruhnya diverifikasi Python dalam kerangka Kajian kasus jadwal delapan peserta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menampilkan tabel $R_1$ hingga $R_7$ yang seluruhnya diverifikasi Python sebagai dasar ekstensi menuju skala turnamen yang lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menampilkan tabel $R_1$ hingga $R_7$ yang seluruhnya diverifikasi Python.</li><li>Rumusan kunci: Dengan jangkar 8 dan $Z_7 = \{0, 1, 2, 3, 4, 5, 6\}$, setiap putaran $r_0$ memasangkan jangkar 8 dengan tim $((4 r_0) \bmod 7)....</li><li>Batas penerapan: Tabel inti kajian kasus $n=8$ terverifikasi penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan jangkar <code>8</code> dan $Z_7 = \{0, 1, 2, 3, 4, 5, 6\}$, setiap putaran $r_0$ memasangkan jangkar <code>8</code> dengan tim $((4 r_0) \bmod 7) + 1$ dan tiga pasang lain dengan $i_0 + j_0 \equiv r_0 \pmod{7}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung seluruh $7$ baris $R_1..R_7$ secara berurutan dan cetak dalam format 4 kolom pertandingan per baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jadwal lengkap terverifikasi Python: $R_1$: 1&ndash;8, 2&ndash;7, 3&ndash;6, 4&ndash;5; $R_2$: 1&ndash;2, 3&ndash;7, 4&ndash;6, 5&ndash;8; $R_3$: 1&ndash;3, 2&ndash;8, 4&ndash;7, 5&ndash;6; $R_4$: 1&ndash;4, 2&ndash;3, 5&ndash;7, 6&ndash;8; $R_5$: 1&ndash;5, 2&ndash;4, 3&ndash;8, 6&ndash;7; $R_6$: 1&ndash;6, 2&ndash;5, 3&ndash;4, 7&ndash;8; $R_7$: 1&ndash;7, 2&ndash;6, 3&ndash;5, 4&ndash;8. Latihan: pilih $2$ putaran acak dan cek tidak ada tim berulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel inti kajian kasus $n=8$ terverifikasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Lambers, R. (2022), <em>Fairness and Flexibility in Sport Scheduling</em>, TU Eindhoven (<a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menghitung lawan jangkar <code>8</code> di $R_4$ ($r_0=3$): $4 \cdot 3 = 12 \equiv 5 \pmod{7} \implies$ tim <code>6</code>, bukan tim <code>5</code>.</p>

  </details>

  <details>
  <summary><h3>C. Audit matriks segitiga 28 pasangan unik</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara menyeluruh bahwa setiap pasangan $\{a, b\}$ muncul tepat sekali dalam kerangka Kajian kasus jadwal delapan peserta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara menyeluruh bahwa setiap pasangan $\{a, b\}$ muncul tepat sekali sehingga bebas dari bentrok pasangan pada turnamen nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Membuktikan secara menyeluruh bahwa setiap pasangan $\{a, b\}$ muncul tepat sekali.</li><li>Rumusan kunci: Matriks segitiga atas $8 \times 8$ memiliki $\binom{8}{2} = 28$ sel yang wajib terisi tepat satu nomor putaran dari $\{1,....</li><li>Batas penerapan: Bukti kelengkapan tanpa cacat atas kajian kasus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks segitiga atas $8 \times 8$ memiliki $\binom{8}{2} = 28$ sel yang wajib terisi tepat satu nomor putaran dari $\{1, \dots, 7\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan tiap laga dari $R_1..R_7$ ke dalam sel <code>(min, max)</code> matriks dan hitung <code>len(sel_terisi)</code> serta <code>len(set_sel)</code>. Keduanya wajib tepat $28$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cek sampel baris <code>Tim 1</code>: lawan <code>8</code> di $R_1$, <code>2</code> di $R_2$, <code>3</code> di $R_3$, <code>4</code> di $R_4$, <code>5</code> di $R_5$, <code>6</code> di $R_6$, <code>7</code> di $R_7$ — sempurna! Latihan: tulis seluruh $7$ nomor putaran untuk baris <code>Tim 3</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti kelengkapan tanpa cacat atas kajian kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memverifikasi baris <code>Tim 1</code> dan menganggap seluruh baris lainnya otomatis valid.</p>

  </details>

  <details>
  <summary><h3>D. Penetapan kandang-tandang optimal (6 break de Werra)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan aturan orientasi de Werra pada seluruh $7$ putaran $n=8$ dalam kerangka Kajian kasus jadwal delapan peserta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan orientasi de Werra pada seluruh $7$ putaran $n=8$ dengan perhitungan waktu, putaran, dan laga yang teruji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerapkan aturan orientasi de Werra pada seluruh $7$ putaran $n=8$.</li><li>Rumusan kunci: Pada $n=8$, jadwal optimal mencapai batas bawah 6 break total (2 tim tanpa break dan 6 tim masing-masing tepat 1 break).</li><li>Batas penerapan: Optimasi kandang-tandang penuh untuk $n=8$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n=8$, jadwal optimal mencapai batas bawah <code>6 break</code> total (2 tim tanpa <em>break</em> dan 6 tim masing-masing tepat <code>1 break</code>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan jangkar <code>8</code> bergantian <code>H-A-H-A-H-A-H</code> ($4K, 3T$, $0$ <em>break</em>), lalu terapkan aturan selisih siklis modulo $7$ pada $6$ pasang non-jangkar tiap putaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $R_1$ (<code>1-8, 2-7, 3-6, 4-5</code>), <code>Tim 8</code> bermain kandang (<code>8H-1A</code>), sehingga <code>Tim 1</code> memulai sebagai tamu dan di seluruh liga $28$ laga berlaku <code>sum(Kandang) = 28</code> dan <code>sum(Tandang) = 28</code>. Latihan: cek distribusi <code>H/A</code> untuk <code>Tim 8</code> sepanjang $7$ putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi kandang-tandang penuh untuk $n=8$.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> de Werra, D. (1981), <em>Scheduling in Sports</em>, North-Holland Mathematics Studies 59, 381&ndash;395 (DOI: 10.1016/S0304-0208(08)73478-9).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis jumlah total kandang liga sebagai $14$ (setengah dari $28$) padahal tiap laga punya tepat $1$ tuan rumah sehingga totalnya $28$.</p>

  </details>

  <details>
  <summary><h3>E. Adaptasi $n=8$ ke format 2 lapangan (14 sesi) dan kalender 2 pekan</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan jadwal ideal ke skenario nyata akhir pekan terbatas dalam kerangka Kajian kasus jadwal delapan peserta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan jadwal ideal ke skenario nyata akhir pekan terbatas serta menerapkannya pada tabel jadwal siap cetak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menerjemahkan jadwal ideal ke skenario nyata akhir pekan terbatas.</li><li>Rumusan kunci: Jika hanya tersedia $2$ lapangan, setiap putaran $4$ laga dipecah menjadi $2$ gelombang ($14$ sesi total).</li><li>Batas penerapan: Jembatan antara teori kongruensi dan logistik lapangan nyata.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya tersedia $2$ lapangan, setiap putaran $4$ laga dipecah menjadi $2$ gelombang ($14$ sesi total). Bila akhir pekan menyediakan $4$ sesi per hari ($2$ pagi, $2$ sore), $2$ akhir pekan ($4$ hari = $16$ sesi) cukup memuat seluruh turnamen dengan $2$ sesi cadangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasikan Sesi 1A–4B ke Akhir Pekan $1$ dan Sesi 5A–7B ke Akhir Pekan $2$, dengan menyisakan $2$ sesi terakhir sebagai cadangan cuaca atau babak final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Akhir Pekan $1$ Hari $1$ memuat $R_1$ (Pagi: <code>1-8, 2-7</code>; Siang: <code>3-6, 4-5</code>) dan $R_2$ (Sore: gelombang A dan B) — tiap tim maksimal $2$ laga per hari. Latihan: sesuaikan jadwal jika satu lapangan hanya boleh dipakai sampai pukul $15.00$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan antara teori kongruensi dan logistik lapangan nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menyiapkan transisi ke subbab berikutnya. <em>Sumber:</em> Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010), <em>Scheduling in sports: An annotated bibliography</em>, Computers &amp; Operations Research (DOI: 10.1016/j.cor.2009.05.013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan seluruh slot tanpa menyisakan satu pun sesi cadangan untuk kendala cuaca atau teknis.</p>

  </details>

  <details>
  <summary><h3>F. Laporan audit final dan perluasan ke skala lebih besar</h3></summary>

  <p><strong>Catatan:</strong> Menyimpulkan templat kajian kasus $n=8$ agar langsung dapat direplikasi untuk $n=10, 12, 16$ dalam kerangka Kajian kasus jadwal delapan peserta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan templat kajian kasus $n=8$ agar langsung dapat direplikasi untuk $n=10, 12, 16$ untuk memastikan keadilan dan efisiensi bagi seluruh peserta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyimpulkan templat kajian kasus $n=8$ agar langsung dapat direplikasi untuk $n=10, 12, 16$.</li><li>Rumusan kunci: Seluruh rangkaian langkah di Buku 35 — dari penentuan $m$, konstruksi modulo, kueri $O(1)$, audit matriks segitiga, optimasi....</li><li>Batas penerapan: Penutup buku sekaligus penghubung ke Buku 36–37 (aplikasi kongruensi dan soal olimpiade).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh rangkaian langkah di Buku 35 — dari penentuan $m$, konstruksi modulo, kueri $O(1)$, audit matriks segitiga, optimasi <em>break</em> de Werra, hingga adaptasi lapangan — bersifat umum dan berlaku untuk setiap $n \ge 3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sembarang liga baru berukuran $n$, jalankan protokol 5 langkah: (1) hitung $T_{\text{laga}}, T, m$; (2) bangun jadwal modulo $m$; (3) audit $n(n-1)/2$ pasangan unik; (4) terapkan orientasi kandang-tandang; (5) petakan ke lapangan dan kalender.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mereplikasi protokol $n=8$ langsung ke $n=16$ ($m=15$) menghasilkan $15$ putaran, $8$ laga per putaran, $120$ laga total, dan batas minimal $14$ <em>break</em> de Werra! Latihan: tulis ringkasan protokol 5 langkah untuk turnamen $14$ tim.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku sekaligus penghubung ke Buku 36–37 (aplikasi kongruensi dan soal olimpiade).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab ini melanjutkan subbab sebelumnya dan menutup seluruh sintesis buku. <em>Sumber:</em> Rasmussen, R. V., &amp; Trick, M. A. (2008), <em>Round robin scheduling &ndash; a survey</em>, European Journal of Operational Research 188(3), 617&ndash;636.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira metode hanya berfungsi pada bilangan prima $m=7$ padahal bekerja untuk seluruh bilangan ganjil $m$.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>de Werra, D. (1981). Scheduling in Sports. <em>North-Holland Mathematics Studies</em>, 59, 381&ndash;395. DOI: <a href="https://doi.org/10.1016/S0304-0208(08)73478-9">10.1016/S0304-0208(08)73478-9</a>.</li>
  <li>Rasmussen, R. V., &amp; Trick, M. A. (2008). Round robin scheduling &ndash; a survey. <em>European Journal of Operational Research</em>, 188(3), 617&ndash;636. DOI: <a href="https://doi.org/10.1016/j.ejor.2007.05.046">10.1016/j.ejor.2007.05.046</a>.</li>
  <li>Lambers, R. (2022). <em>Fairness and Flexibility in Sport Scheduling</em>. TU Eindhoven. <a href="https://pure.tue.nl/ws/files/222621908/20221111_Lambers_hf.pdf">pure.tue.nl</a>.</li>
  <li>Kendall, G., Knust, S., Ribeiro, C. C., &amp; Urrutia, S. (2010). Scheduling in sports: An annotated bibliography. <em>Computers &amp; Operations Research</em>. DOI: <a href="https://doi.org/10.1016/j.cor.2009.05.013">10.1016/j.cor.2009.05.013</a>.</li>
  <li>Wikipedia. <em>Graph factorization</em> (1-factorization of complete graphs). <a href="https://en.wikipedia.org/wiki/Graph_factorization">en.wikipedia.org</a>.</li>
</ul>
