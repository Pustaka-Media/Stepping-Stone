<h1>Paradoks dan Salah-Tafsir Peluang</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> paradoks dan salah-tafsir peluang (Monty Hall, dua anak, Linda, hari ulang tahun, Bertrand, kesalahan penjudi, laju dasar, kejadian langka, paradoks Simpson, dan salah tafsir nilai harapan) sebagai kajian konsep. Teori peluang formal aksiomatik menjadi milik Buku 01–05, distribusi variabel acak diskrit menjadi milik Cabang 02 (Buku 07 ke atas), dan inferensi frekuensial-empiris pada data menjadi milik cabang Statistika.</p>

<details>
<summary><h2>Bab 1: Gagasan paradoks peluang</h2></summary>

<p><strong>Catatan:</strong> Memetakan mengapa intuisi manusia sering keliru pada masalah peluang dan memisahkan paradoks veridikal dari kontradiksi logika.</p>

  <details>
  <summary><h3>A. Hasil berlawanan intuisi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan paradoks veridikal (benar secara matematis tetapi mengejutkan) dari falasi logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan pernyataan peluang mengejutkan sebagai hasil sah atau kekeliruan hitung.</p>
  <h4>Poin bahasan</h4><p>Paradoks veridikal vs kontradiksi sejati; peran ruang sampel dan bobot informasi; mengapa otak memakai heuristik cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Paradoks peluang veridikal ialah pernyataan yang terbukti benar menurut aksioma Kolmogorov tetapi bertentangan dengan taksiran intuitif awal (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan ruang sampel $\Omega$, definisikan kejadian $A$, hitung $P(A)$ secara formal, lalu bandingkan dengan tebakan awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pelemparan koin adil memuat urutan AG dan GA yang berbeda, sehingga $P(\text{tepat satu A})=2/4=1/2$ dan bukan $1/3$. Latihan: jelaskan mengapa tiga kejadian (AA, satu A, GG) tidak sama peluang.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji konsep dan contoh elementer; pembuktian aksiomatik formal berada di Buku 01.</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh kajian paradoks pada Bab 2–20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua hasil berbeda memiliki peluang sama tanpa memeriksa ukuran kejadian.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus pelemparan koin dan dadu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jebakan simetri palsu pada ruang sampel majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ruang sampel terurut agar perhitungan rasio frekuensi tepat.</p>
  <h4>Poin bahasan</h4><p>Pasangan terurut $(d_1,d_2)$ pada dua dadu; perbedaan kombinasi vs permutasi kejadian; bias mengabaikan multiplisitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Multiplisitas hasil ialah jumlah titik sampel terurut yang membentuk satu kejadian makroskopis $E\subseteq\Omega$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $|\Omega|=6^2=36$, daftar seluruh pasangan yang memenuhi jumlah sasaran, lalu bagi $|E|/|\Omega|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jumlah mata dadu $7$ memiliki $6$ pasangan ($(1,6)$ hingga $(6,1)$) sehingga $P(7)=6/36=1/6$, sedangkan jumlah $12$ hanya $1/36$. Latihan: bandingkan $P(\text{jumlah } 5)$ dan $P(\text{jumlah } 10)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi massa peluang dan distribusi diskrit umum (milik Cabang 02).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan ruang sampel Bab 4 (dua anak).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap nilai jumlah dadu ($2$ hingga $12$) berpeluang $1/11$.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan simulasi mental dan tabel</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi jawaban peluang lewat enumerasi kecil sebelum menyimpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji rumus peluang menggunakan tabel lengkap pada ukuran sampel mini.</p>
  <h4>Poin bahasan</h4><p>Strategi pengecilan masalah; cek jumlah seluruh peluang sama dengan $1$; uji kasus batas $P=0$ dan $P=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi partisi mensyaratkan $\sum_{i=1}^k P(B_i)=1$ untuk setiap partisi saling lepas $\{B_i\}$ dari $\Omega$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel baris-kolom semua hasil yang mungkin, tandai kejadian target, dan pastikan total peluang bernilai tepat $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $2$ kartu dari set $\{1,2,3\}$ tanpa pengembalian, terdapat $6$ pasangan terurut; peluang angka kedua lebih besar dari pertama adalah $3/6=1/2$. Latihan: buat tabel serupa untuk $3$ kartu $\{1,2,3\}$ dengan pengembalian.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi manual tanpa kode simulasi komputer (statistika komputasi berada di cabang lain).</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang untuk mengecek solusi Monty Hall di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai satu rumus singkat tanpa mengecek apakah total peluang seluruh cabang berjumlah $1$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan tanpa melompat dari frekuensi ke kepastian</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa peluang tinggi bukan kepastian dan peluang kecil bukan kemustahilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kesimpulan probabilistik yang akurat dari angka rasio.</p>
  <h4>Poin bahasan</h4><p>Perbedaan klaim deterministik dan probabilistik; bahasa yang tepat ("berpeluang 70%" vs "pasti terjadi").</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan probabilistik $P(A)=p$ dengan $0\lt p\lt 1$ menyatakan ukuran ketidakpastian, bukan jaminan hasil tunggal (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan ruang sampel, asumsi pengamatan, dan nilai $p$ lengkap pada setiap kalimat kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang $P(\text{hujan})=0{,}8$ berarti pada kondisi serupa sekitar $8$ dari $10$ hari mengalami hujan, bukan jaminan hari ini pasti hujan. Latihan: perbaiki kalimat "peluang gagal $2\%$, berarti produk mustahil rusak".</p>
  <h4>Batas Cakupan</h4><p>Membahas interpretasi konsep; uji hipotesis dan selang kepercayaan berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 dengan Bab 11 (peluang vs kebenaran) dan Bab 20 (nilai harapan).</p>
  <h4>Kesalahan umum</h4><p>Menulis "tidak mungkin" untuk kejadian berpeluang $1\%$ atau "pasti" untuk $99\%$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran berlawanan intuisi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca membongkar argumen keliru langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan langkah pertama tempat penalaran intuitif menyimpang dari definisi peluang.</p>
  <h4>Poin bahasan</h4><p>Teknik audit argumen 3 langkah: identifikasi klaim, cek ruang sampel, cek informasi bersyarat.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah cacat (<em>faulty step</em>) ialah titik pertama dalam rantai deduksi tempat asumsi tak teruji atau salah definisi dimasukkan (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah argumen menjadi premis bernomor, beri label sah/keliru pada tiap premis, lalu hitung ulang dari premis pertama yang salah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: klaim "karena ada 2 pintu tersisa, peluang masing-masing pasti $1/2$" gagal karena mengabaikan bahwa pembawa acara sengaja menghindari hadiah. Latihan: audit klaim "karena muncul angka 4 kali, peluang gambar naik menjadi $80\%$".</p>
  <h4>Batas Cakupan</h4><p>Fokus pada argumen verbal dan aljabar sederhana.</p>
  <h4>Keterkaitan</h4><p>Melatih pola pikir yang dipakai di Bab 12 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyebutkan jawaban benar tanpa menunjukkan premis mana yang keliru.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap syarat implisit seperti kemandirian, keacakan seragam, dan protokol pemilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendaftar minimal dua asumsi tersembunyi pada sebuah teka-teki peluang.</p>
  <h4>Poin bahasan</h4><p>Asumsi keadilan (<em>fairness</em>); protokol pembawa acara atau pelapor informasi; independensi antarpercobaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi tersembunyi (<em>hidden assumption</em>) ialah syarat yang tidak ditulis eksplisit di soal tetapi mengubah nilai $P(A)$ bila diganti (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: bagaimana data dihasilkan, apakah ada penyaringan hasil, dan apakah semua pilihan awal simetris?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teka-teki "keluarga memiliki dua anak, salah satunya laki-laki" berubah dari $1/3$ menjadi $1/2$ bila pembicara hanya memilih satu anak secara acak untuk diperkenalkan. Latihan: sebutkan dua asumsi tersembunyi pada soal koin beruntun.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teori keputusan dan utilitas formal.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 2 (Monty Hall) dan Bab 4 (dua anak).</p>
  <h4>Kesalahan umum</h4><p>Menerima angka peluang tanpa menanyakan mekanisme pengumpulan informasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Paradoks Monty Hall</h2></summary>

<p><strong>Catatan:</strong> Membedah masalah tiga pintu klasik lewat tabel seluruh kemungkinan dan membedakan strategi bertahan dari bertukar.</p>

  <details>
  <summary><h3>A. Tiga pintu dan pembawa acara</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan aturan baku Monty Hall agar tidak terjadi ambiguitas strategi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan 4 aturan wajib yang membuat strategi bertukar unggul $2/3$ atas bertahan $1/3$.</p>
  <h4>Poin bahasan</h4><p>Pilihan awal acak; pembawa acara mengetahui letak mobil; selalu membuka 1 pintu kambing yang tidak dipilih; selalu menawarkan tukar.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan protokol Monty Hall standar menetapkan $P(\text{buka pintu kambing} \mid \text{mobil di pintu awal})=1/2$ untuk tiap pintu tersisa (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan tiga posisi awal mobil (P1, P2, P3) dan asumsikan pemain selalu memilih P1 pada awalnya karena simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $3$ posisi mobil (P1, P2, P3) dengan pilihan awal P1, strategi bertahan menang hanya bila mobil di P1 ($1/3$), sedangkan bertukar menang bila mobil di P2 atau P3 ($2/3$). Latihan: gambarkan skenario serupa jika pemain memilih P2.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal via Teorema Bayes ditempatkan di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemeriksaan asumsi tersembunyi dari Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa pembawa acara tahu letak mobil dan tidak pernah membuka pintu hadiah.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus tabel seluruh skenario</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keunggulan bertukar dengan enumerasi lengkap tiga kasus utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel skenario (lokasi mobil, pintu dibuka, hasil bertahan, hasil bertukar).</p>
  <h4>Poin bahasan</h4><p>Tiga kasus sama peluang ($1/3$ masing-masing); jumlah kemenangan bertukar $=2/3$; rasio $2:1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Enumerasi ruang sampel memetakan setiap hasil awal $\omega\in\Omega$ ke luaran strategi $S(\omega)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi tabel menjadi $4$ kolom: lokasi mobil, pintu yang dibuka pembawa acara, hasil bertahan, dan hasil bertukar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pemain memilih P1, tabel menunjukkan: (P1, buka P2/P3, menang/kalah), (P2, buka P3, kalah/menang), (P3, buka P2, kalah/menang) sehingga bertukar menang $2$ dari $3$ kasus ($66{,}67\%$). Latihan: hitung ulang pada $300$ simulasi ideal.</p>
  <h4>Batas Cakupan</h4><p>Tanpa varian 4 pintu atau lebih (dibahas pada Bab 13).</p>
  <h4>Keterkaitan</h4><p>Memberi bukti langsung sebelum penurunan Bayes di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung dua pintu tersisa secara terpisah dari sejarah pembukaan pintu.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan analogi 100 pintu</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat intuisi dengan memperbesar jumlah pintu menjadi $100$ pintu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa peluang $99/100$ terkonsentrasi ke satu pintu yang tidak dibuka.</p>
  <h4>Poin bahasan</h4><p>Efek pembesaran $N=100$; pilihan awal $1/100$; pembawa acara membuka $98$ pintu kambing; sisa $1$ pintu menampung $99/100$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada versi $N$ pintu dengan pembawa acara membuka $N-2$ pintu kambing, strategi bertukar menang dengan peluang $(N-1)/N$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hukum pelengkap: $P(\text{bertukar menang})=1-P(\text{pilihan awal benar})=1-1/N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $N=100$ pintu dengan $98$ pintu kambing dibuka, bertahan hanya menang $1/100$ ($1\%$), sedangkan bertukar menang $99/100$ ($99\%$). Latihan: hitung untuk $N=10$ pintu dengan $8$ kambing dibuka ($1/10$ vs $9/10$).</p>
  <h4>Batas Cakupan</h4><p>Versi pembawa acara membuka kurang dari $N-2$ pintu dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Memperdalam intuisi dari tabel Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Tetap menjawab $50\%$ pada versi $100$ pintu karena hanya menghitung dua pintu terakhir.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan mengapa pintu yang dibuka membawa informasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa penyaringan oleh pembawa acara bersifat asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kalimat penjelasan 2–3 baris yang jelas bagi orang awam.</p>
  <h4>Poin bahasan</h4><p>Peluang awal pintu terpilih tidak berubah ($1/3$); sisa peluang ($2/3$) tidak menguap melainkan berpindah ke pintu tertutup lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip konservasi peluang bersyarat menyatakan bahwa menyingkirkan opsi yang pasti gagal mengalihkan massa peluang ke opsi yang tetap layak dalam kelompok yang sama (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan sistem menjadi dua blok: Blok A (1 pintu pemain, $P=1/3$) dan Blok B (2 pintu lain, $P=2/3$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuka 1 pintu kambing dari Blok B tidak mengubah $P(\text{Blok A})=1/3$, melainkan memindahkan seluruh $P(\text{Blok B})=2/3$ ke satu pintu tersisa di Blok B. Latihan: tulis ulang penjelasan ini tanpa simbol matematika.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian teori informasi (entropi).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju pembaruan Bayes di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa pembukaan pintu acak dan pembukaan pintu terarah menghasilkan peluang sama.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa asumsi tersembunyi (varian Monty Fall)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan Monty Hall baku dari varian pembawa acara yang membuka pintu secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bertukar ketika pembawa acara tersandung dan kebetulan membuka kambing.</p>
  <h4>Poin bahasan</h4><p>Pembawa acara tidak tahu isi pintu; kemungkinan ia membuka mobil ikut masuk ke ruang sampel; peluang bertukar turun menjadi $1/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Varian <em>Monty Fall</em> mengasumsikan pemilihan pintu yang dibuka seragam atas pintu selain pilihan pemain tanpa memandang lokasi mobil (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh cabang termasuk cabang terlarang (membuka mobil), buang cabang mobil, lalu normalisasi ulang peluang cabang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pemain memilih P1 dan pembawa acara acak membuka P3 lalu kebetulan berisi kambing, hanya 2 kasus sama besar tersisa (mobil di P1 dengan $P=1/6$ dan mobil di P2 dengan $P=1/6$), sehingga peluang bertukar tepat $1/2$. Latihan: bandingkan dengan aturan baku.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model permainan strategis atau bias preferensi kiri/kanan (dibahas di Bab 3.E).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan kesadaran penuh atas protokol pembawa acara.</p>
  <h4>Kesalahan umum</h4><p>Menjawab $2/3$ pada soal yang jelas menyatakan pembawa acara tidak mengetahui letak hadiah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Penjelasan Monty Hall dengan Bayes</h2></summary>

<p><strong>Catatan:</strong> Menurunkan hasil Monty Hall secara aljabar menggunakan Teorema Bayes untuk melatih pembaruan peluang bersyarat.</p>

  <details>
  <summary><h3>A. Contoh kasus perhitungan Bayes lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $P(M_2\mid B_3)$ langkah demi langkah dengan notasi yang rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan nilai $2/3$ melalui rumus Bayes lengkap.</p>
  <h4>Poin bahasan</h4><p>Prior $P(M_1)=P(M_2)=P(M_3)=1/3$; likelihood $P(B_3\mid M_1)=1/2$, $P(B_3\mid M_2)=1$, $P(B_3\mid M_3)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Bayes untuk hipotesis $M_i$ dan bukti $B_3$ berbunyi $P(M_i\mid B_3)=\frac{P(B_3\mid M_i)P(M_i)}{\sum_j P(B_3\mid M_j)P(M_j)}$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi prior dan ketiga likelihood ke pembilang serta penyebut, lalu sederhanakan pecahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P(B_3)=(1/2)(1/3)+(1)(1/3)+(0)(1/3)=1/2$, sehingga $P(M_1\mid B_3)=(1/6)/(1/2)=1/3$ dan $P(M_2\mid B_3)=(1/3)/(1/2)=2/3$. Latihan: hitung $P(M_1\mid B_2)$ dan $P(M_3\mid B_2)$ dengan cara serupa.</p>
  <h4>Batas Cakupan</h4><p>Teorema Bayes umum dibahas formal pada Buku 04–05; bab ini khusus menerapkannya pada Monty Hall.</p>
  <h4>Keterkaitan</h4><p>Menguatkan bukti enumerasi Bab 2.B dengan aljabar formal.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan likelihood $P(B_3\mid M_1)=1$ alih-alih $1/2$ saat pembawa acara memiliki dua pilihan kambing.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil dengan diagram pohon</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan bobot cabang sebelum dan sesudah bukti $B_3$ diterima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bersyarat dari rasio cabang pohon yang memenuhi bukti $B_3$.</p>
  <h4>Poin bahasan</h4><p>Tingkat 1: letak mobil (3 cabang); tingkat 2: pintu dibuka; penyaringan hanya cabang berujung $B_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram pohon peluang mengalikan peluang sepanjang lintasan akar ke daun untuk memperoleh peluang gabungan $P(M_i\cap B_3)$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar 2 tingkat cabang, tandai daun dengan $B_3$, jumlahkan bobot daun bertanda sebagai penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cabang $M_1\to B_3$ berbobot $(1/3)(1/2)=1/6$, cabang $M_2\to B_3$ berbobot $(1/3)(1)=1/3$, jumlah $=1/2$; rasio cabang $M_2$ adalah $(1/3)/(1/2)=2/3$. Latihan: hitung ulang bila pemain selalu memilih P3.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua tingkat cabang diskrit.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan visual dari aljabar Bayes Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan bobot cabang tanpa mengalikannya dengan prior $1/3$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan peran rasio likelihood</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa perbandingan peluang posterior ditentukan oleh rasio likelihood.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan bentuk <em>odds</em> Teorema Bayes untuk membandingkan bertahan dan bertukar.</p>
  <h4>Poin bahasan</h4><p><em>Prior odds</em> $1:1$; <em>likelihood ratio</em> $P(B_3\mid M_2):P(B_3\mid M_1)=2:1$; <em>posterior odds</em> $2:1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk rasio peluang (<em>odds form</em>) Bayes menyatakan $\frac{P(M_2\mid B_3)}{P(M_1\mid B_3)}=\frac{P(M_2)}{P(M_1)}\cdot\frac{P(B_3\mid M_2)}{P(B_3\mid M_1)}$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan <em>prior odds</em> dengan <em>likelihood ratio</em>, lalu konversi <em>odds</em> $a:b$ ke peluang $a/(a+b)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>odds</em> awal $1:1$, rasio likelihood $1/(1/2)=2$, sehingga <em>odds</em> akhir $2:1$, setara peluang bertukar $2/(2+1)=2/3$. Latihan: cari peluang akhir jika rasio likelihood adalah $4:1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teori estimasi Bayesian lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghemat hitungan penyebut pada varian bias pembawa acara di Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menukar pembilang dan penyebut pada rasio likelihood sehingga mendapat $1/3$.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam matriks prior–likelihood–posterior</h3></summary>
  <p><strong>Catatan:</strong> Merapikan seluruh perhitungan Bayes ke dalam tabel kerja baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel 5 kolom yang mudah diaudit ulang.</p>
  <h4>Poin bahasan</h4><p>Kolom: hipotesis, prior, likelihood, produk tak ternormalisasi, posterior; baris jumlah $=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi posterior membagi tiap produk $P(M_i)P(B\mid M_i)$ dengan jumlah kolom produk $P(B)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi semua baris hipotesis, jumlahkan kolom produk, lalu bagi tiap sel kolom produk dengan jumlah tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baris $M_1$: $1/3, 1/2, 1/6, 1/3$; baris $M_2$: $1/3, 1, 1/3, 2/3$; baris $M_3$: $1/3, 0, 0, 0$; total posterior $=1$. Latihan: buat tabel untuk varian <em>Monty Fall</em> dengan $P(B_3\mid M_i)=1/2$ pada $M_1, M_2$.</p>
  <h4>Batas Cakupan</h4><p>Skala kecil 3 hipotesis.</p>
  <h4>Keterkaitan</h4><p>Template tabel yang dipakai ulang di Bab 9 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kolom produk dengan totalnya sehingga jumlah posterior $\ne 1$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran pembawa acara bias</h3></summary>
  <p><strong>Catatan:</strong> Menguji sensitivitas jawaban terhadap kebiasaan pembawa acara memilih pintu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bertukar ketika pembawa acara memilih P3 dengan peluang $q$ bila keduanya kambing.</p>
  <h4>Poin bahasan</h4><p>Parameter bias $q\in[0,1]$; kasus $q=1$ (selalu buka P3) memberi bertukar $1/2$; kasus $q=0$ (selalu buka P2) memberi bertukar $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada aturan bias dengan $P(B_3\mid M_1)=q$, Bayes menghasilkan $P(M_2\mid B_3)=\frac{1}{1+q}$ dan $P(M_1\mid B_3)=\frac{q}{1+q}$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti $1/2$ pada likelihood $M_1$ menjadi $q$, lalu sederhanakan $\frac{1/3}{q/3+1/3}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pembawa acara sangat suka membuka P3 ($q=1$), maka membuka P3 tidak membedakan $M_1$ dan $M_2$, sehingga peluang bertukar turun ke $1/(1+1)=1/2$; jika $q=1/4$, peluang bertukar naik menjadi $1/1{,}25=4/5$. Latihan: hitung untuk $q=0{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengasumsikan pembawa acara tetap menghindari mobil.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke latihan umum Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira jawaban tetap $2/3$ meskipun pembawa acara memiliki preferensi ekstrem terhadap satu pintu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Paradoks dua anak</h2></summary>

<p><strong>Catatan:</strong> Menunjukkan bagaimana kalimat soal yang tampak serupa menghasilkan ruang sampel dan peluang yang berbeda tajam.</p>

  <details>
  <summary><h3>A. Informasi yang berbeda menghasilkan jawaban berbeda</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kalimat "setidaknya satu anak laki-laki" dari "anak pertama laki-laki".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara tepat perbedaan ruang sampel antara $1/3$ dan $1/2$.</p>
  <h4>Poin bahasan</h4><p>Empat urutan sama peluang: LL, LP, PL, PP; penyaringan "anak tertua L" menyisakan 2 hasil; penyaringan "setidaknya satu L" menyisakan 3 hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang bersyarat $P(LL\mid A)$ bergantung langsung pada himpunan kejadian pengkondisi $A\subseteq\Omega$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis seluruh 4 urutan berjenis kelamin, coret yang bertentangan dengan informasi soal, lalu hitung proporsi LL.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila diketahui anak tertua L, tersisa $\{LL, LP\}$ sehingga $P(LL)=1/2$; bila hanya diketahui setidaknya satu anak L, tersisa $\{LL, LP, PL\}$ sehingga $P(LL)=1/3$. Latihan: hitung $P(\text{keduanya P}\mid\text{setidaknya satu P})$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan peluang L dan P masing-masing tepat $1/2$ dan saling bebas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep asumsi tersembunyi dari Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Menjawab $1/2$ untuk semua soal dua anak tanpa membedakan siapa yang diidentifikasi.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus anak laki-laki lahir hari Selasa</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi efek informasi tambahan yang tampak tidak relevan pada paradoks dua anak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang kedua anak laki-laki bila diketahui setidaknya satu anak laki-laki lahir hari Selasa.</p>
  <h4>Poin bahasan</h4><p>Ruang sampel $14\times 14=196$ pasangan (jenis kelamin, hari); jumlah pasangan memenuhi syarat $=27$; jumlah kedua L $=13$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua sifat independen (jenis kelamin dan hari lahir dari $7$ hari), $P(LL\mid\text{minimal satu } L_{\text{Sel}})=\frac{7+7-1}{14+14-1}=\frac{13}{27}$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ukuran himpunan $A_1\cup A_2$ memakai prinsip inklusi–eksklusi $|A_1|+|A_2|-|A_1\cap A_2|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $|A_1|=|A_2|=14$ dan $|A_1\cap A_2|=1$, sehingga penyebut $27$; pembilang LL ialah $7+7-1=13$; hasilnya $13/27\approx 48{,}15\%$, mendekati $1/2$ dibanding $1/3$. Latihan: hitung rumus umum bila informasi spesifik memiliki peluang $p$ (seperti lahir bulan Januari, $p=1/12$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelahiran kembar identik.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa informasi tambahan menggeser peluang dari $1/3$ menuju $1/2$.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $7+7=14$ dan $14+14=28$ tanpa mengurangkan irisan ganda.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan prinsip inklusi–eksklusi</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada pasangan yang dihitung dua kali saat memperluas ruang sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa nilai pembilang dan penyebut lewat rumus umum $(2-p)/(4-p)$.</p>
  <h4>Poin bahasan</h4><p>Rumus umum dengan peluang atribut langka $p$: bila $p=1$ (tanpa info hari) hasil $1/3$; bila $p\to 0$ hasil $\to 1/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk atribut acak dengan peluang $p\in(0,1]$, peluang bersyarat dua anak laki-laki ialah $\frac{2p-p^2}{4p-p^2}=\frac{2-p}{4-p}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $p=1$ untuk uji tanpa info tambahan, $p=1/7$ untuk hari Selasa, dan $p=1/365$ untuk tanggal lahir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $p=1/365$ (lahir tepat 1 Januari), $(2-1/365)/(4-1/365)=729/1459\approx 49{,}97\%$, sangat dekat ke $1/2$. Latihan: substitusi $p=1/12$ untuk bulan lahir dan bulatkan hingga 2 desimal.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan distribusi musiman kelahiran.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi hasil spesifik Bab 4.B secara umum.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan informasi hari Selasa tidak mungkin memengaruhi peluang jenis kelamin.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan peran mekanisme pengambilan sampel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa hasil $1/3$ hanya muncul jika keluarga yang disurvei dipilih dari syarat "minimal satu L".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan protokol "tanya semua keluarga" vs "bertemu satu anak secara acak di jalan".</p>
  <h4>Poin bahasan</h4><p>Protokol bertemu satu anak acak memberi bobot $2$ pada keluarga LL dan bobot $1$ pada LP/PL; hasilnya $2/(2+1+1)=1/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bias pengamatan (<em>sampling protocol</em>) menentukan bobot likelihood tiap konfigurasi keluarga sebelum normalisasi Bayes (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung peluang terlihat seorang anak L untuk tiap keluarga: $P(\text{lihat } L\mid LL)=1$, $P(\text{lihat } L\mid LP)=1/2$, $P(\text{lihat } L\mid PL)=1/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bobot tak ternormalisasi LL adalah $(1/4)(1)=1/4$, sedangkan LP dan PL masing-masing $(1/4)(1/2)=1/8$, total $=1/2$; sehingga $P(LL\mid\text{lihat } L)=(1/4)/(1/2)=1/2$. Latihan: hitung bila pembicara cenderung menyapa anak laki-laki dengan peluang $1$ saat memiliki keduanya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model 2 anak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan paradoks dua anak kembali ke logika Monty Hall Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kalimat berbahasa Indonesia sehari-hari pasti memiliki protokol pengamatan yang identik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran soal keluarga tiga anak</h3></summary>
  <p><strong>Catatan:</strong> Memperluas ketelitian ruang sampel ke tiga anak ($2^3=8$ urutan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bersyarat pada ruang sampel 8 urutan.</p>
  <h4>Poin bahasan</h4><p>Himpunan $\{LLL, LLP, LPL, PLL, LPP, PLP, PPL, PPP\}$; saring sesuai syarat kalimat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada keluarga tiga anak yang saling bebas dan setara, tiap urutan berpeluang $1/8$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar 8 urutan, coret yang gugur, lalu bagi jumlah urutan sasaran dengan jumlah urutan tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika diketahui setidaknya satu anak laki-laki, tersisa $7$ urutan sehingga $P(LLL)=1/7$; jika diketahui tepat dua anak laki-laki, tersisa $3$ urutan dan $P(\text{sulung } L)=2/3$. Latihan: hitung $P(\text{semua L}\mid\text{minimal dua L})$.</p>
  <h4>Batas Cakupan</h4><p>Hanya 3 anak; kasus $n$ anak umum milik distribusi binomial (Cabang 02).</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan ruang sampel terurut dari Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah anak laki-laki ($0,1,2,3$) sama peluang ($1/4$ masing-masing).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Menyebutkan asumsi biologis dan pengamatan di balik angka $1/3$ dan $1/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi apakah kalimat berita atau teka-teki cukup spesifik untuk menghasilkan satu angka tunggal.</p>
  <h4>Poin bahasan</h4><p>Rasio jenis kelamin lahir mendekati $1:1$; tidak ada kembar identik; proses pelaporan informasi tanpa bias seleksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah peluang yang tidak menentukan mekanisme pembangkitan data bersifat <em>underspecified</em> dan dapat memiliki lebih dari satu jawaban sah (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pertanyaan klarifikasi: bagaimana keluarga dipilih, dan siapa yang memilih informasi yang diungkapkan?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal "teman Anda mengatakan ia punya dua anak dan salah satunya laki-laki" ambigu tanpa kejelasan apakah teman memilih topik jenis kelamin secara acak atau memang menjawab pertanyaan ya/tidak "apakah Anda punya anak laki-laki?". Latihan: rancang dua versi kalimat soal yang tidak ambigu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas demografi rasio jenis kelamin riil dunia.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan kesiapan masuk ke bias psikologis Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan satu jawaban mutlak tanpa mencatat protokol pemilihan informan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Paradoks Linda</h2></summary>

<p><strong>Catatan:</strong> Membahas falasi konjungsi (Tversky &amp; Kahneman) ketika gabungan dua kejadian dinilai lebih mungkin daripada satu kejadian penyusunnya.</p>

  <details>
  <summary><h3>A. Penalaran gabungan lawan dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan aturan monotonisitas peluang sebagai pagar terhadap bias representativitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara singkat mengapa $P(A\cap B)\le P(A)$ selalu berlaku.</p>
  <h4>Poin bahasan</h4><p>Himpunan $A\cap B\subseteq A$; dekomposisi $A=(A\cap B)\cup(A\cap B^c)$; sifat nonnegatif peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum konjungsi (monotonisitas) menyatakan bahwa untuk setiap dua kejadian $A,B$, berlaku $P(A\cap B)\le \min\{P(A),P(B)\}$ (Tversky &amp; Kahneman, 1983).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $P(A)=P(A\cap B)+P(A\cap B^c)$; karena $P(A\cap B^c)\ge 0$, maka $P(A\cap B)\le P(A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $A$=kasir bank dan $B$=aktif gerakan feminis, maka $P(A\cap B)=P(A)-P(A\cap B^c)\le P(A)$; tidak mungkin lebih besar meski profil terasa "cocok". Latihan: buktikan $P(A\cap B)\le P(B)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur logis dan peluang; psikologi saraf di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memulai kelompok bias kognitif setelah paradoks kombinatorika Bab 2–4.</p>
  <h4>Kesalahan umum</h4><p>Menilai peluang dari kemiripan cerita (<em>representativeness</em>) alih-alih inklusi himpunan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus deskripsi Linda dan angka ilustratif</h3></summary>
  <p><strong>Catatan:</strong> Memakai diagram Venn berangka untuk memperlihatkan ukuran relatif himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan jumlah orang fiktif ke dalam empat sel diagram Venn agar ketidaksamaan tampak jelas.</p>
  <h4>Poin bahasan</h4><p>Populasi 100 orang; $A$ (kasir bank) mencakup baik kasir feminis maupun kasir nonfeminis.</p>
  <h4>Definisi &amp; notasi</h4><p>Falasi konjungsi terjadi ketika seseorang menilai $P(A\cap B)\gt P(A)$ akibat menambahkan detail yang tampak konsisten dengan stereotip (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi tabel $2\times 2$ frekuensi dari total 100, lalu bandingkan $n(A\cap B)$ dengan $n(A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $100$ orang mirip deskripsi Linda, misalkan $4$ kasir bank sekaligus feminis ($A\cap B$), $6$ kasir bank nonfeminis ($A\cap B^c$), $55$ feminis nonkasir ($A^c\cap B$), dan $35$ lainnya; maka $P(A)=10/100\gt 4/100=P(A\cap B)$. Latihan: isi ulang tabel jika terdapat $15$ kasir bank secara keseluruhan.</p>
  <h4>Batas Cakupan</h4><p>Angka merupakan ilustrasi konseptual, bukan survei empiris nyata.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip tabel frekuensi yang mudah dicerna.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan "terdengar masuk akal" (<em>plausible</em>) dengan "lebih berpeluang terjadi".</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan format frekuensi alami</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa mengubah pertanyaan dari peluang ke "berapa dari 100 orang" memangkas kesalahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis ulang pernyataan peluang gabungan ke bentuk hitungan frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>Format persentase abstrak rawan bias; format frekuensi ("berapa dari 100") menonjolkan relasi himpunan bagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi frekuensi alami memetakan langsung inklusi himpunan $A\cap B\subseteq A$ ke ketidaksamaan jumlah objek $n(A\cap B)\le n(A)$ (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah kalimat "mana yang lebih mungkin" menjadi "kelompok mana yang pasti lebih banyak anggotanya".</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di antara 1.000 pekerja kantor, jumlah orang yang "memakai kacamata dan membawa payung" tidak pernah melebihi jumlah orang yang "memakai kacamata". Latihan: ubah contoh kasus olahraga atau hobi menjadi perbandingan frekuensi alami.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji eksperimental psikologi kognitif formal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik frekuensi alami yang kembali krusial di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $P(A\cap B)$ dengan $P(A\cap B^c)$ alih-alih $P(A)$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan batas narasi dalam penalaran peluang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks kejelasan cerita: semakin rinci sebuah skenario, semakin rendah peluangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan beberapa skenario bertingkat dari paling umum (paling mungkin) hingga paling spesifik.</p>
  <h4>Poin bahasan</h4><p>Setiap penambahan kata sifat memperkecil ruang kejadian; perkalian faktor $\le 1$ menurunkan peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan rantai peluang menunjukkan $P(A_1\cap\cdots\cap A_k)=P(A_1)\prod_{j=2}^k P(A_j\mid A_1\cap\cdots\cap A_{j-1})\le P(A_1)$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tiap klausa tambahan pada cerita dan periksa apakah peluang bersyaratnya berada di bawah $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $P(\text{terlambat})=0{,}30$ dan $P(\text{macet}\mid\text{terlambat})=0{,}60$, maka $P(\text{terlambat dan macet})=0{,}18\lt 0{,}30$. Latihan: susun urutan peluang untuk tiga skenario cuaca yang makin spesifik.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas perkalian peluang berurutan elementer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 ke salah tafsir berita di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambahkan alasan yang masuk akal akan menaikkan peluang kejadian.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa asumsi tersembunyi (tafsiran pragmatis bahasa)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa responden sering keliru membaca "A" sebagai "A dan bukan B".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kejadian $A$ inklusif dari $A\cap B^c$ eksklusif pada soal berbahasa alami.</p>
  <h4>Poin bahasan</h4><p>Pembacaan pragmatis Gricean; ambiguitas antara "kasir bank" (mungkin feminis) vs "hanya kasir bank" (bukan feminis).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam teks sehari-hari, kontras opsi sering disalahartikan sebagai dua himpunan saling lepas $A\cap B^c$ lawan $A\cap B$ (Tversky &amp; Kahneman, 1983).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah pilihan "A" menyatakan secara eksplisit "tanpa sifat B" atau membiarkan sifat B terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika ditulis "kasir bank (tidak peduli apakah feminis atau tidak)", falasi konjungsi langsung tampak; jika dibandingkan $P(A\cap B^c)=0{,}06$ vs $P(A\cap B)=0{,}04$, barulah perbandingan membutuhkan data empiris. Latihan: perbaiki kalimat pilihan ganda ambigu agar jelas inklusif.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan semantik terbatas pada kejelasan perumusan soal peluang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sebelum masuk ke paradoks pertumbuhan pasangan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghakimi semua jawaban salah tanpa memeriksa apakah kalimat soal menyiratkan eksklusivitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Paradoks hari ulang tahun</h2></summary>

<p><strong>Catatan:</strong> Membongkar mengapa peluang dua orang berbagi tanggal lahir melampaui 50% hanya dengan 23 orang.</p>

  <details>
  <summary><h3>A. Peluang kesamaan tanggal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan "berbagi dengan saya" dari "dua orang mana saja berbagi tanggal".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah pasangan berbeda dari $n$ orang dan membandingkannya dengan pertumbuhan linear.</p>
  <h4>Poin bahasan</h4><p>Jumlah pasangan $\binom{n}{2}=n(n-1)/2$; pertumbuhan kuadratik lawan linear; asumsi 365 hari merata.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ orang dengan tanggal lahir seragam independen pada $365$ hari, jumlah pasangan berbeda adalah $\binom{n}{2}=\frac{n(n-1)}{2}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan komplemen: hitung $P(\text{semua berbeda})$ lalu kurangkan dari $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $23$ orang hanya ada $22$ perbandingan jika diuji terhadap diri sendiri, tetapi ada $\binom{23}{2}=253$ pasangan jika diuji antar-sesama peserta. Latihan: hitung jumlah pasangan untuk $15$ orang ($105$) dan $40$ orang ($780$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan tahun kabisat (29 Februari) dan variasi musiman kelahiran.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kesalahan intuisi skala dari Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira butuh sekitar $183$ orang ($365/2$) agar peluang kesamaan dua orang mana saja mencapai $50\%$.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus perhitungan eksak untuk $n=23$ dan $n=50$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan angka baku paradoks hari ulang tahun dengan metode pelengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $P(\text{minimal satu sama})=1-\frac{365!}{(365-n)!\,365^n}$.</p>
  <h4>Poin bahasan</h4><p>Perkalian menurun $(365/365)(364/365)\cdots((365-n+1)/365)$; ambang $50\%$ pada $n=23$; ambang $97\%$ pada $n=50$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang kesamaan minimal sepasang pada $n$ orang ialah $P_n = 1 - \prod_{k=0}^{n-1}\left(1-\frac{k}{365}\right)$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung hasil kali probabilitas tidak bentrok satu per satu atau memakai aproksimasi eksponensial $1-e^{-n(n-1)/730}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $n=22$, $P_{22}\approx 47{,}57\%$; pada $n=23$, $P_{23}\approx 50{,}73\%$ (melampaui separuh); pada $n=50$, $P_{50}\approx 97{,}04\%$; pada $n=57$, $P_{57}\approx 99{,}01\%$. Latihan: buktikan $P_4$ untuk bulan lahir ($12$ bulan) adalah sekitar $42{,}71\%$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi latihan lebih lengkap berada di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan angka utama bagi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan peluang tiap pasangan $253/365$ tanpa memperhitungkan tumpang tindih (menghasilkan $69{,}3\%$ yang keliru).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan aproksimasi eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Memberi rumus cepat tanpa kalkulator faktorial besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan $1-x\approx e^{-x}$ untuk menaksir peluang bentrokan.</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan $1-x\le e^{-x}$; aproksimasi $P_n\approx 1-e^{-\binom{n}{2}/365}$; batas akurat untuk $n$ kecil–sedang.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi eksponensial memberikan $P_n \approx 1 - \exp\!\left(-\frac{n(n-1)}{730}\right)$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $n(n-1)/2$ ke pangkat $-\binom{n}{2}/365$, lalu evaluasi eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $n=23$, $\binom{23}{2}/365=253/365\approx 0{,}6932$, sehingga $1-e^{-0{,}6932}\approx 49{,}99\%$ (mendekati nilai eksak $50{,}73\%$ dengan selisih di bawah $0{,}8$ poin persen). Latihan: taksir $P_{15}$ menggunakan rumus eksponensial dan bandingkan dengan nilai eksak $25{,}29\%$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi Poisson formal dibahas di Cabang 02.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pemeriksaan kewajaran di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai $e^{-n/365}$ (lupa mengganti $n$ menjadi jumlah pasangan $n(n-1)/2$).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan kontras dengan pertanyaan "sama dengan saya"</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tajam perbedaan antara $23$ orang dan $253$ orang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa orang yang dibutuhkan agar peluang ada yang berulang tahun sama dengan tanggal spesifik Anda mencapai $50\%$.</p>
  <h4>Poin bahasan</h4><p>Tanggal tetap: $P=1-(364/365)^{n-1}$; butuh $n=254$ orang ($253$ orang lain) untuk menembus $50\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tanggal lahir acuan yang dikunci sebelumnya, peluang minimal satu dari $m$ orang lain cocok ialah $1-(364/365)^m$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $(364/365)^m \le 0{,}5$ menggunakan logaritma: $m \ge \frac{\ln 0{,}5}{\ln(364/365)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $m \ge \frac{-0{,}69315}{-0{,}0027435}\approx 252{,}65$, sehingga diperlukan $253$ orang lain (total $254$ orang termasuk Anda) untuk mencapai $50\%$. Latihan: hitung peluang ada yang cocok dengan tanggal lahir Anda dalam kelas berisi $30$ orang lain ($1-(364/365)^{30}\approx 7{,}90\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi tiga orang berbagi tanggal sama.</p>
  <h4>Keterkaitan</h4><p>Meluruskan salah tafsir paling populer mengenai paradoks ulang tahun.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang seseorang berbagi tanggal dengan Anda dalam kelompok $23$ orang adalah $50\%$.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dalam tabel pertumbuhan pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel rujukan cepat dari $n=10$ hingga $n=70$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca langsung hubungan antara $n$, jumlah pasangan, dan peluang bentrokan.</p>
  <h4>Poin bahasan</h4><p>Lompatan cepat antara $n=15$ ($25{,}29\%$) dan $n=30$ ($70{,}63\%$); kejenuhan di atas $n=70$ ($99{,}92\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pertumbuhan peluang bentrokan mengikuti kurva S (<em>sigmoid</em>) terhadap $n$ akibat eksponen kuadratik (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pertambahan peluang setiap kenaikan $10$ orang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $n=10$ ($11{,}69\%$) ke $n=20$ ($41{,}14\%$) naik $+29{,}45$ poin persen, ke $n=30$ ($70{,}63\%$) naik $+29{,}49$ poin persen, ke $n=40$ ($89{,}12\%$) naik $+18{,}49$ poin persen, dan $n=70$ mencapai $99{,}92\%$. Latihan: tentukan $n$ terkecil agar peluang melebihi $70\%$.</p>
  <h4>Batas Cakupan</h4><p>Menutup teori dasar Bab 6; soal latihan terpisah di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dengan aplikasi tabrakan <em>hash</em> (sebagai catatan singkat).</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linear kasar antar titik $n$ di tengah kurva curam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Paradoks titik acak pada lingkaran</h2></summary>

<p><strong>Catatan:</strong> Mengenalkan paradoks Bertrand untuk menunjukkan bahwa kalimat "dipilih secara acak" di ruang kontinu tidak bermakna tunggal.</p>

  <details>
  <summary><h3>A. Contoh Bertrand dan tiga mekanisme pemilihan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan tali busur acak pada lingkaran satuan dengan tiga cara berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyebutkan tiga metode konstruksi tali busur acak dan masing-masing nilai peluangnya ($1/3$, $1/2$, $1/4$).</p>
  <h4>Poin bahasan</h4><p>Tali busur lebih panjang dari sisi segitiga sama sisi dalam ($\sqrt{3}$); metode titik ujung acak, jari-jari acak, dan titik tengah acak.</p>
  <h4>Definisi &amp; notasi</h4><p>Paradoks Bertrand menunjukkan bahwa kata "acak" pada ruang sampel tak terhingga kontinu membutuhkan spesifikasi ukuran peluang atau mekanisme pembangkitan (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan lingkaran berjari-jari $R=1$; sisi segitiga sama sisi dalam bernilai $\sqrt{3}$ dan jarak pusat ke sisinya bernilai $1/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: syarat tali busur $L\gt\sqrt{3}$ memberikan peluang $1/3$ (titik ujung acak), $1/2$ (jarak ke pusat acak seragam di $[0,1]$), dan $1/4$ (titik tengah acak seragam di cakram berluas $\pi$). Latihan: verifikasi bahwa jarak pusat ke tali busur sepanjang $\sqrt{3}$ tepat $1/2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori ukuran Borel dan invariansi grup Lie formal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan tema ambiguitas informasi dari Bab 4 ke geometri kontinu.</p>
  <h4>Kesalahan umum</h4><p>Mengira soal geometri peluang hanya memiliki satu jawaban tunggal meski cara memilih titik tidak dijelaskan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil metode 1 (sudut ujung) dan metode 2 (jarak radial)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan angka $1/3$ dan $1/2$ secara geometris elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang busur dan panjang segmen yang memenuhi syarat $L\gt\sqrt{3}$.</p>
  <h4>Poin bahasan</h4><p>Metode 1: busur sepertiga keliling ($120^\circ/360^\circ$); metode 2: segmen dalam $[0, 1/2]$ pada jari-jari $[0,1]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang geometris seragam pada domain $D$ ialah rasio ukuran bagian sasaran terhadap ukuran penuh domain (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Metode 1, kunci satu titik ujung dan ukur rentang sudut titik kedua; pada Metode 2, kunci arah jari-jari dan ukur jarak titik potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Metode 1 memberi rentang sudut $(120^\circ, 240^\circ)$ sehingga $P=120/360=1/3$; Metode 2 memberi jarak $d\in[0,1/2)$ sehingga $P=(1/2)/1=1/2$. Latihan: hitung peluang tali busur lebih panjang dari diameter? ($0$, kecuali tepat diameter).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji lingkaran satuan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan dengan Metode 3 di Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur koordinat sudut dan koordinat jarak radial pada satu ruang sampel.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan metode 3 (titik tengah acak di cakram)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan angka $1/4$ lewat perbandingan luas lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa tali busur lebih panjang dari $\sqrt{3}$ tepat ketika titik tengahnya berada di cakram dalam berjari-jari $1/2$.</p>
  <h4>Poin bahasan</h4><p>Cakram dalam $r\lt 1/2$; luas $\pi(1/2)^2=\pi/4$; rasio luas $=1/4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang titik acak seragam 2D pada cakram $R=1$ jatuh di subcakram $r\lt 1/2$ ialah $\frac{\pi(1/2)^2}{\pi(1)^2}=\frac{1}{4}$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Pythagoras $L=2\sqrt{1-d^2}$, selesaikan $L\gt\sqrt{3}\iff d\lt 1/2$, lalu bandingkan luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik tengah yang berjarak $d=0{,}4$ menghasilkan $L=2\sqrt{1-0{,}16}\approx 1{,}833\gt 1{,}732$, sedangkan $d=0{,}6$ menghasilkan $L=1{,}6\lt 1{,}732$; rasio luas daerah $d\lt 0{,}5$ adalah tepat $1/4$. Latihan: hitung peluang $L\gt\sqrt{2}$ untuk ketiga metode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi kontinu umum (milik Cabang 03).</p>
  <h4>Keterkaitan</h4><p>Melengkapi ketiga nilai klasik Bertrand ($1/3, 1/2, 1/4$).</p>
  <h4>Kesalahan umum</h4><p>Mengira memilih titik tengah seragam di dalam cakram sama dengan memilih jarak $d$ seragam di $[0,1]$.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam tabel perbandingan tiga metode</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa tiap metode tidak saling bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan ruang sampel, syarat sukses, dan nilai peluang.</p>
  <h4>Poin bahasan</h4><p>Variabel acak berbeda $\implies$ distribusi berbeda; ketiga jawaban sah sesuai eksperimen fisiknya masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Paradoks Bertrand bukanlah kontradiksi matematika, melainkan demonstrasi bahwa distribusi peluang kontinu memerlukan definisi eksplisit (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat secara berdampingan: objek yang disampling, batas domain, dan rumus rasio ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tabel 3 baris: Ujung acak ($1/3$, seragam di busur), Jari-jari acak ($1/2$, seragam di segmen $d$), Titik tengah acak ($1/4$, seragam di luas cakram). Latihan: tambahkan baris untuk ambang panjang $L\gt 1$ (sisi heksagon dalam).</p>
  <h4>Batas Cakupan</h4><p>Rangkuman konseptual tanpa kalkulus integral ganda.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan Bab 12 (salah membayangkan ruang sampel).</p>
  <h4>Kesalahan umum</h4><p>Memilih salah satu metode sebagai "satu-satunya yang benar" tanpa menyebut protokol acak.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran jarak dari pusat ke luas</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman perbedaan sebaran linear $d$ lawan sebaran luas $r^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang jatuh di cincin luar $0{,}5\le r\le 1$ untuk titik acak 2D.</p>
  <h4>Poin bahasan</h4><p>Luas cincin luar $3/4$ luas cakram; kepadatan titik makin besar mendekati tepi dalam koordinat polar.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran seragam di cakram satuan menghasilkan $P(a\le r\le b)=b^2-a^2$ untuk $0\le a\le b\le 1$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih kuadrat jari-jari $b^2-a^2$ dengan selisih linear $b-a$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada papan sasaran $R=1$, peluang anak panah acak jatuh di setengah luar ($0{,}5\le r\le 1$) ialah $1^2-0{,}5^2=0{,}75$ ($75\%$), bukan $50\%$. Latihan: cari jari-jari lingkaran yang membagi luas papan sasaran tepat $50:50$ ($r=1/\sqrt{2}\approx 0{,}7071$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai geometri luas lingkaran elementer.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi ruang sampel 2D Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menjawab $50\%$ untuk setengah luar lingkaran karena menyamakan jari-jari dengan luas.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi tersembunyi (keacakan "fisik")</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan ketiga metode dengan cara eksperimen nyata dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan deskripsi eksperimen fisik (lempar jarum, putar panah, jatuhkan titik) dengan metode yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Melempar jerami panjang acak ke lingkaran (uji invariansi translasi &amp; rotasi $\to$ $1/2$); tidak ada satu protokol untuk semua percobaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip ketidakpedulian (<em>principle of indifference</em>) gagal diterapkan secara naif pada domain kontinu tanpa menentukan besaran yang diasumsikan seragam (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Deskripsikan alat fisik yang membangkitkan titik, lalu periksa variabel mana yang seragam oleh desain alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika dua titik paku dipilih acak pada bingkai melingkar lalu dihubungkan tali, mekanismenya ialah Metode 1 ($1/3$). Latihan: eksperimen fisik mana yang menghasilkan Metode 2 ($1/2$)?</p>
  <h4>Batas Cakupan</h4><p>Hanya analogi fisik sederhana; bukti prinsip invariansi Jaynes di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum beralih ke bias rangkaian waktu di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah "benar-benar acak" tanpa mendefinisikan peubah yang seragam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kesalahan penjudi</h2></summary>

<p><strong>Catatan:</strong> Membedah <em>gambler's fallacy</em> — keyakinan keliru bahwa hasil independen masa lalu mengompensasi hasil berikutnya.</p>

  <details>
  <summary><h3>A. Anggapan hasil menyeimbangkan diri</h3></summary>
  <p><strong>Catatan:</strong> Membedakan independensi percobaan dari mekanisme koreksi diri jangka pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa koin dan dadu adil tidak memiliki "ingatan" atas riwayat lemparan.</p>
  <h4>Poin bahasan</h4><p>Kemandirian percobaan Bernoulli; arti "rata-rata jangka panjang" lewat pengenceran, bukan pembalikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penjudi (<em>gambler's fallacy</em>) ialah keyakinan bahwa setelah serangkaian kejadian independen tertentu, kejadian lawannya menjadi lebih mungkin untuk menyeimbangkan rata-rata (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji independensi: $P(X_{n+1}=x\mid X_1,\dots,X_n)=P(X_{n+1}=x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah 6 kali berturut-turut muncul angka pada koin adil, peluang angka pada lemparan ke-7 tetap $1/2$ (bukan turun menjadi $1/128$). Latihan: bedakan $P(\text{7 angka beruntun sebelum mulai})$ dengan $P(\text{angka ke-7}\mid\text{6 angka sudah terjadi})$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian Hukum Bilangan Besar formal (milik Cabang 04).</p>
  <h4>Keterkaitan</h4><p>Menandai kelompok salah tafsir rangkaian percobaan independen.</p>
  <h4>Kesalahan umum</h4><p>Menganggap "sekarang sudah waktunya muncul gambar" karena sebelumnya terlalu banyak angka.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus meja rolet dan deret lemparan koin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung angka riil bagaimana pengenceran (<em>dilution</em>) bekerja tanpa koreksi balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa proporsi angka mendekati $0{,}5$ meski selisih mutlaknya tidak mengecil.</p>
  <h4>Poin bahasan</h4><p>Selisih awal $10$ angka dalam $10$ lemparan ($100\%$); tambah $100$ lemparan adil (50A, 50G) menjadi $60/110=54{,}55\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengenceran rasio terjadi karena penyebut $n$ membesar sementara penyimpangan awal $D$ tetap konstan, sehingga $\frac{n/2+D}{n}=0{,}5+\frac{D}{n}\to 0{,}5$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung proporsi sebelum dan sesudah penambahan $m$ percobaan baru yang rata-rata seimbang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rolet tanpa angka nol, jika merah muncul $10$ kali beruntun ($10/10=100\%$), lalu $990$ putaran berikutnya menghasilkan $495$ merah dan $495$ hitam, maka proporsi merah turun ke $505/1000=50{,}5\%$ meski merah tetap unggul $10$ kali. Latihan: hitung proporsi setelah $90$ putaran seimbang tambahan.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan alat permainan benar-benar adil dan independen.</p>
  <h4>Keterkaitan</h4><p>Meluruskan salah tafsir populer terhadap hukum rata-rata.</p>
  <h4>Kesalahan umum</h4><p>Mengira hukum rata-rata menuntut selisih $(M-H)$ kembali tepat nol.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan tabel peluang bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi independensi lewat definisi $P(A\cap B)/P(B)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang lemparan ke-4 adalah gambar given 3 lemparan pertama angka.</p>
  <h4>Poin bahasan</h4><p>Dari $16$ urutan 4 koin, hanya 2 urutan berawalan AAA (AAAA dan AAAG).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua kejadian saling bebas memenuhi $P(A\mid B)=\frac{P(A\cap B)}{P(B)}=P(A)$ selama $P(B)\gt 0$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung peluang irisan $P(AAA\cap G)=1/16$ dibagi peluang syarat $P(AAA)=1/8$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P(\text{ke-4 gambar}\mid AAA)=(1/16)/(1/8)=1/2$; sama persis dengan $P(\text{ke-4 angka}\mid AAA)=1/2$. Latihan: ulangi perhitungan untuk 5 lemparan dadu adil dengan syarat 4 lemparan pertama bukan mata 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rantai Markov dengan ketergantungan langkah.</p>
  <h4>Keterkaitan</h4><p>Memakai definisi bersyarat yang sama dengan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membagi $1/16$ dengan $1$ alih-alih $P(AAA)=1/8$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan perbedaan pengambilan dengan vs tanpa pengembalian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan riwayat memang mengubah peluang berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan situasi tempat <em>gambler's fallacy</em> terjadi dari situasi tanpa pengembalian (kartu).</p>
  <h4>Poin bahasan</h4><p>Dengan pengembalian (independen, peluang tetap) lawan tanpa pengembalian (dependen, peluang berubah).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengambilan tanpa pengembalian dari populasi terbatas, peluang sifat yang sudah terambil berkurang — inilah mekanisme sah yang berbeda dari kesalahan penjudi (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kejadian sebelumnya membuang elemen dari ruang sampel atau tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika 4 kartu As sudah keluar dari setumpuk $52$ kartu tanpa pengembalian, peluang As berikutnya turun menjadi $0/48=0$; berbeda dari koin yang tidak pernah "kehabisan" sisi angka. Latihan: klasifikasikan 3 skenario nyata (undian dengan/tanpa pengembalian, dadu).</p>
  <h4>Batas Cakupan</h4><p>Distribusi hipergeometrik formal dibahas di Cabang 02.</p>
  <h4>Keterkaitan</h4><p>Menghindari penerapan aturan independen secara membabi buta.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua alat peluang bersifat independen, termasuk penarikan kartu tanpa dikembalikan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa asumsi tersembunyi (koin/alat mungkin bias)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan <em>hot-hand</em> / inferensi Bayesian ketika alat tidak dijamin adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koin yang diketahui adil dari koin misterius yang sedang diuji keadilannya.</p>
  <h4>Poin bahasan</h4><p>Jika koin mungkin bias, 10 angka beruntun justru <em>menaikkan</em> peluang angka berikutnya (bukan menurunkan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kondisi ketidakpastian parameter, bukti beruntun memperbarui keyakinan ke arah hasil yang sama (efek kebalikan dari kesalahan penjudi) (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah keadilan alat sudah dijamin di soal atau justru harus diduga dari data?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika ada dua koin (satu adil, satu dua sisi angka) dan koin terpilih acak memberi 5 angka beruntun, peluang koin itu adalah koin bias naik dari $50\%$ menjadi $32/(1+32)=32/33\approx 96{,}97\%$. Latihan: hitung peluang angka pada lemparan ke-6 dengan kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan konsep tanpa estimasi parameter kontinu.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum masuk ke <em>base-rate fallacy</em> Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan koin dua sisi pasti segera memunculkan gambar tanpa memeriksa kemungkinan bias alat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Kesalahan penyebut peluang dasar</h2></summary>

<p><strong>Catatan:</strong> Membedah <em>base-rate fallacy</em> pada uji diagnostik dengan prevalensi rendah.</p>

  <details>
  <summary><h3>A. Contoh uji penyakit prevalensi sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai duga positif (PPV) pada penyakit langka meskipun tes tampak "99% akurat".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang benar-benar sakit bila hasil tes positif pada prevalensi $0{,}1\%$.</p>
  <h4>Poin bahasan</h4><p>Prevalensi $0{,}1\%$; sensitivitas $99\%$; spesifisitas $95\%$; positif palsu mendominasi positif sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai duga positif (<em>positive predictive value</em>) menurut Bayes adalah $P(S\mid +)=\frac{P(S)P(+\mid S)}{P(S)P(+\mid S)+P(S^c)P(+\mid S^c)}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan populasi bantu 100.000 orang agar semua frekuensi menjadi bilangan bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $100.000$ orang ($100$ sakit, $99.900$ sehat), tes menangkap $99$ positif sejati dan menghasilkan $0{,}05\times 99.900=4.995$ positif palsu; maka $P(S\mid +)=99/(99+4.995)\approx 1{,}94\%$. Latihan: ulangi untuk prevalensi $0{,}01\%$ dengan sensitivitas/spesifisitas sama.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan khusus konsep peluang; keputusan medis klinis di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode frekuensi alami Bab 5.C dan tabel Bayes Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menjawab $95\%$ atau $99\%$ sebagai peluang sakit setelah tes positif (<em>confusion of the inverse</em>).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil dengan prevalensi sedang ($1\%$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sensitivitas nilai PPV terhadap perubahan laju dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil ketika prevalensi naik sepuluh kali lipat dan spesifisitas membaik.</p>
  <h4>Poin bahasan</h4><p>Prevalensi $1\%$, sensitivitas $95\%$, spesifisitas $98\%$; rasio positif sejati terhadap palsu melonjak.</p>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan prevalensi $P(S)$ menaikkan bobot suku positif sejati di pembilang maupun penyebut Bayes secara monoton (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk tabel $2\times 2$ untuk $10.000$ orang dan hitung ulang rasio $\text{TP}/(\text{TP}+\text{FP})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $10.000$ orang ($100$ sakit, $9.900$ sehat), terdapat $\text{TP}=95$ dan $\text{FP}=0{,}02\times 9.900=198$, sehingga $P(S\mid +)=95/(95+198)\approx 32{,}42\%$. Latihan: hitung ulang jika tes memiliki spesifisitas $99\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya satu tahap tes tunggal.</p>
  <h4>Keterkaitan</h4><p>Membandingkan dampak prevalensi dengan hasil Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan antara $P(+\mid S)$ dan $P(S\mid +)$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan mengapa spesifisitas sering lebih menentukan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa pada penyakit langka, penurunan kecil laju positif palsu jauh lebih kuat daripada kenaikan kecil sensitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua tes dengan mengubah spesifisitas vs sensitivitas.</p>
  <h4>Poin bahasan</h4><p>Populasi sehat jauh lebih besar daripada populasi sakit; pengali pada $(1-\text{spec})$ hampir sebesar $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $P(S)\ll 1$, penyebut Bayes didominasi oleh suku $(1-P(S))\cdot\text{FPR}$, di mana $\text{FPR}=1-\text{spesifisitas}$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio $\text{FPR}/\text{sensitivitas}$ untuk menilai daya saring tes.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memangkas positif palsu dari $5\%$ ke $1\%$ menurunkan jumlah alarm palsu hingga lima kali lipat, jauh lebih berdampak dibanding menaikkan sensitivitas dari $95\%$ ke $99\%$. Latihan: pada prevalensi $1\%$, hitung mana yang memberi PPV lebih tinggi: (sens $99\%$, spec $95\%$) atau (sens $90\%$, spec $99\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva ROC/AUC (milik cabang Statistika/ML).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi yang dipakai ulang pada studi kasus Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Berfokus hanya pada angka sensitivitas saat mengevaluasi uji skrining populasi.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam format pohon dan tabel $2\times 2$</h3></summary>
  <p><strong>Catatan:</strong> Merapikan dua cara penyajian yang saling melengkapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi data persentase uji ke tabel kontingensi $2\times 2$ tanpa kehilangan presisi.</p>
  <h4>Poin bahasan</h4><p>Baris: status sejati (sakit/sehat); kolom: hasil tes ($+/-$); sel: TP, FN, FP, TN.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel kontingensi $2\times 2$ menjaga agar jumlah marginal populasi selalu terverifikasi: $\text{TP}+\text{FN}+\text{FP}+\text{TN}=N$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi total populasi $N$, hitung marginal sakit/sehat, kalikan dengan sensitivitas/spesifisitas, lalu jumlahkan kolom positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $N=10.000$ kasus Bab 9.B: TP$=95$, FN$=5$, FP$=198$, TN$=9.702$; total positif $=293$. Latihan: tambahkan baris perhitungan nilai duga negatif (NPV) $=\text{TN}/(\text{TN}+\text{FN})$.</p>
  <h4>Batas Cakupan</h4><p>Format deskriptif dasar.</p>
  <h4>Keterkaitan</h4><p>Template baku untuk seluruh latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan persentase sensitivitas langsung di sel jumlah tanpa mengalikannya dengan jumlah orang sakit.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran kekeliruan terbalik (<em>prosecutor's fallacy</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pasangan hukum dari <em>base-rate fallacy</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peluang kecocokan acak bukti dari peluang seseorang tidak bersalah given bukti cocok.</p>
  <h4>Poin bahasan</h4><p>$P(\text{bukti}\mid\text{tidak bersalah})$ vs $P(\text{tidak bersalah}\mid\text{bukti})$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Prosecutor's fallacy</em> ialah penyamaan keliru antara $P(E\mid H_0)$ dan $P(H_0\mid E)$ dengan mengabaikan peluang dasar $P(H_0)$ (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan peluang kecocokan acak dengan ukuran populasi yang relevan untuk melihat jumlah kandidat lain yang mungkin cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika kecocokan DNA acak $1$ dari $1.000.000$ dalam kota berpenduduk $5.000.000$, maka diperkirakan ada $5$ orang tak bersalah yang juga cocok; tanpa bukti tambahan, peluang tersangka tunggal bersalah hanya sekitar $1/6\approx 16{,}67\%$. Latihan: hitung untuk kota berpenduduk $100.000$ orang.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan konsep probabilistik, bukan nasihat hukum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 ke kajian berita Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan "peluang terdakwa tidak bersalah adalah 1 banding 1 juta" semata dari angka kecocokan laboratorium.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Salah tafsir peluang kecil</h2></summary>

<p><strong>Catatan:</strong> Menunjukkan bagaimana peluang kecil pada satu percobaan berubah menjadi cukup besar ketika percobaan diulang banyak kali.</p>

  <details>
  <summary><h3>A. Contoh kejadian langka yang diulang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang terjadinya minimal sekali pada $n$ percobaan independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $1-(1-p)^n$ dan membandingkannya dengan tebakan keliru $n\cdot p$.</p>
  <h4>Poin bahasan</h4><p>Aturan komplemen $1-(1-p)^n$; batas saat $n=1/p$ mendekati $1-1/e\approx 63{,}2\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $n$ percobaan independen masing-masing berpeluang sukses $p$, peluang sukses minimal satu kali adalah $P(\ge 1)=1-(1-p)^n$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung peluang gagal terus-menerus $(1-p)^n$, lalu kurangkan dari $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kejadian langka $p=1/1.000$ yang dicoba $1.000$ kali tidak berpeluang $100\%$ maupun $0{,}1\%$, melainkan $1-(0{,}999)^{1000}\approx 63{,}23\%$. Latihan: hitung untuk $p=1/365$ dalam $365$ hari ($63{,}26\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai model Bernoulli independen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi intuisi pertumbuhan peluang dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan peluang secara linear menjadi $n\cdot p$ (bisa menembus $100\%$ secara keliru).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil dengan aproksimasi Poisson cepat</h3></summary>
  <p><strong>Catatan:</strong> Menaksir $1-(1-p)^n$ dengan $1-e^{-np}$ untuk $p$ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keakuratan taksiran $1-e^{-\lambda}$ dengan $\lambda=np$.</p>
  <h4>Poin bahasan</h4><p>Parameter $\lambda=np$; contoh $p=1/100, n=50$ ($\lambda=0{,}5$); perbandingan nilai eksak vs taksiran.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $p$ kecil dan $n$ besar, $(1-p)^n \approx e^{-np}$, sehingga $P(\ge 1)\approx 1-e^{-np}$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\lambda=np$ lalu evaluasi $1-e^{-\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $p=1/100$ dan $n=50$ ($\lambda=0{,}5$), nilai eksak $1-(0{,}99)^{50}\approx 39{,}50\%$, sedangkan taksiran $1-e^{-0{,}5}\approx 39{,}35\%$ (selisih hanya $0{,}15$ poin persen). Latihan: taksir untuk $p=1/500, n=200$ dan bandingkan dengan nilai eksak $32{,}99\%$.</p>
  <h4>Batas Cakupan</h4><p>Distribusi Poisson penuh dipelajari di Cabang 02.</p>
  <h4>Keterkaitan</h4><p>Mempermudah cek cepat tanpa pangkat besar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi $1-e^{-np}$ saat $p$ cukup besar (misalnya $p=0{,}4$).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan paradoks "hukum bilangan sangat besar"</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa keajaiban "1 banding sejuta" terjadi setiap hari pada populasi besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir frekuensi kejadian aneh ketika peluang dicoba oleh jutaan orang.</p>
  <h4>Poin bahasan</h4><p>Skala populasi menciptakan peluang munculnya kebetulan; <em>selection bias</em> karena kita hanya melaporkan kejadian yang aneh.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan jumlah kesempatan pengamatan $N$ yang sangat besar, hampir semua kejadian dengan $p\gt 0$ tertentu diharapkan terjadi setidaknya sekali (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan peluang harian $p$ dengan jumlah penduduk $N$ untuk memperoleh ekspektasi kejadian per hari.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah mimpi kebetulan terasa cocok keesokan harinya dengan peluang $1$ dari $10.000$, di kota berpenduduk $10.000.000$ orang akan ada sekitar $1.000$ orang mengalami kebetulan itu setiap hari. Latihan: taksir ekspektasi harian untuk $p=1/1.000.000$ di negara berpenduduk $270$ juta jiwa.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan konseptual tanpa analisis media sosial empiris.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke Bab 18 (salah tafsir berita).</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang satu kejadian aneh sesudah kejadian itu terpilih dan dipublikasikan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil efek skala waktu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan risiko tahunan vs risiko kumulatif 10–30 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah peluang risiko per tahun menjadi peluang mengalami minimal sekali selama $T$ tahun.</p>
  <h4>Poin bahasan</h4><p>Risiko kecil per tahun ($1\%$/tahun) menumpuk menjadi cukup berarti dalam beberapa dekade.</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulasi risiko independen selama $T$ periode diberikan oleh $P_T = 1 - (1-p_1)^T$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi periode satuan $p_1$, pastikan independensi antarperiode, lalu hitung $1-(1-p_1)^T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: risiko kebocoran kecil $2\%$ per tahun menjadi $1-(0{,}98)^{10}\approx 18{,}29\%$ dalam $10$ tahun dan $1-(0{,}98)^{30}\approx 45{,}45\%$ dalam $30$ tahun. Latihan: hitung risiko akumulasi $1\%$ per tahun selama $25$ tahun.</p>
  <h4>Batas Cakupan</h4><p>Tanpa pemodelan suku bunga atau aktuaria lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan peluang kecil dengan perencanaan keputusan sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $2\%\times 30 = 60\%$ secara linear untuk menaksir risiko 30 tahun.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran "kejadian sekali seumur hidup"</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menghitung jumlah percobaan agar peluang mencapai $50\%$ atau $90\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $(1-p)^n \le 1-q$ untuk mencari $n$.</p>
  <h4>Poin bahasan</h4><p>Rumus $n\ge \ln(1-q)/\ln(1-p)$; perkiraan cepat $n\approx 0{,}693/p$ untuk $q=50\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah percobaan minimum agar peluang minimal satu sukses mencapai $q$ adalah $n = \lceil \ln(1-q)/\ln(1-p) \rceil$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil logaritma kedua ruas, ingat $\ln(1-p)\lt 0$ sehingga arah pertidaksamaan berbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $p=0{,}005$ ($1$ dari $200$), dibutuhkan $\lceil \ln 0{,}5 / \ln 0{,}995 \rceil = 139$ percobaan agar peluang mencapai $50\%$, dan $460$ percobaan untuk $90\%$. Latihan: cari $n$ agar $p=0{,}01$ mencapai $95\%$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan perhitungan logaritma dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup hitungan risiko berulang Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda ketidaksamaan saat membagi dengan bilangan negatif $\ln(1-p)$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi tersembunyi (koreksi <em>Texas sharpshooter</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap jebakan menetapkan target sesudah melihat hasil acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa hipotesis yang dibentuk pasca-pengamatan menghasilkan peluang palsu yang terlalu kecil.</p>
  <h4>Poin bahasan</h4><p>Menembak dulu lalu menggambar lingkaran sasaran; perbedaan <em>a priori</em> lawan <em>a posteriori</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Falasi penembak jitu Texas (<em>Texas sharpshooter fallacy</em>) mengabaikan banyak titik/pola lain yang mungkin terbentuk dan hanya menghitung peluang pola yang sudah muncul (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kejadian sasaran sudah dikunci <em>sebelum</em> data diamati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mendapat urutan huruf acak tertentu yang kebetulan membentuk nama depan setelah melempar dadu huruf tidak memiliki signifikansi $1/26^4$ jika semula tidak ditetapkan nama tersebut. Latihan: sebutkan contoh <em>Texas sharpshooter</em> dalam pembacaan grafik tren.</p>
  <h4>Batas Cakupan</h4><p>Hanya konsep; koreksi uji berganda Bonferroni berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum masuk ke pembedaan peluang dan kebenaran di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung nilai peluang satu pola spesifik yang baru dipilih setelah melihat data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Perbedaan peluang dan kebenaran</h2></summary>

<p><strong>Catatan:</strong> Memisahkan derajat kepastian suatu klaim probabilistik dari nilai benar/salah suatu fakta yang sudah terjadi.</p>

  <details>
  <summary><h3>A. Contoh kasus amplop tertutup dan lemparan sudah terjadi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa peluang dapat menggambarkan ketidaktahuan pengamat, bukan hanya keacakan masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketidakpastian <em>epistemik</em> dari keacakan <em>aleatorik</em> pada sebuah amplop tertutup.</p>
  <h4>Poin bahasan</h4><p>Koin dilempar lalu ditutup; fakta sudah pasti (A atau G), namun bagi pengamat peluangnya tetap $1/2$ sampai dibuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang epistemik mengukur tingkat keyakinan rasional berdasarkan informasi yang tersedia sebelum pengamatan langsung (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan dua pertanyaan: (1) apakah hasil sudah ditetapkan secara fisik, dan (2) informasi apa yang dimiliki pengamat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang teman melempar dadu di dalam cangkir tertutup dan melihat hasilnya; baginya peluang mata $6$ adalah $0$ atau $1$, sedangkan bagi Anda peluangnya tetap $1/6$ hingga ia memberi petunjuk. Latihan: beri satu contoh lain tentang perbedaan informasi pengamat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filsafat interpretasi Bayesian vs frekuentis lanjut.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep informasi dari Bab 2–4 ke makna kebenaran.</p>
  <h4>Kesalahan umum</h4><p>Mengira begitu kejadian selesai, pernyataan peluang tentangnya tidak lagi sah.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil dengan aturan pengungkapan informasi baru</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu fakta baru menggeser peluang tanpa mengubah realitas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbarui peluang epistemik saat sebagian ruang sampel disingkirkan oleh pengamatan.</p>
  <h4>Poin bahasan</h4><p>Informasi parsial ("genap") pada dadu tertutup menggeser $P(6)$ dari $1/6$ menjadi $1/3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembaruan peluang epistemik mengikuti aturan bersyarat $P(A\mid I)=P(A\cap I)/P(I)$ ketika informasi $I$ terungkap benar (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi fakta baru $I$, pangkas $\Omega$ menjadi $I$, lalu hitung ulang proporsi $A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dadu tertutup di cangkir, jika teman berkata "angkanya lebih besar dari $3$", maka $I=\{4,5,6\}$ sehingga $P(6\mid I)=1/3$; kebenaran isi cangkir tidak berubah, hanya pengetahuan Anda yang berubah. Latihan: hitung $P(\text{prima}\mid\text{lebih besar dari } 3)$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada fakta yang dijamin jujur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 dengan Bayes di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang baru berarti benda fisik di dalam cangkir berubah.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan mengapa prediksi berpeluang $80\%$ tetap bisa salah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara jernih bahwa terjadinya hasil berpeluang $20\%$ tidak membuktikan ramalan awal keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi mutu ramalan cuaca berdasarkan sekumpulan prediksi, bukan satu hari tunggal.</p>
  <h4>Poin bahasan</h4><p>Kalibrasi ramalan: dari $10$ hari yang diprediksi $80\%$ hujan, wajar sekitar $2$ hari tetap cerah.</p>
  <h4>Definisi &amp; notasi</h4><p>Ramalan probabilistik dinilai terkalibrasi bila frekuensi kejadian aktual mendekati nilai peluang yang dinyatakan di sepanjang banyak kasus (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan kelompok prediksi bernilai $p$ serupa, lalu bandingkan proporsi aktual dengan $p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah model menyebut peluang menang $75\%$ dalam $20$ pertandingan dan tim kalah $5$ kali ($25\%$), model tersebut justru tepat sasaran; kekalahan satu kali bukan bukti kesalahan rumus. Latihan: nilai kalibrasi ramalan "hujan $30\%$" yang benar-benar hujan $6$ dari $20$ hari.</p>
  <h4>Batas Cakupan</h4><p>Skor Brier dan kalibrasi statistik formal berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi pernyataan peluang di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyebut ramalan $75\%$ "gagal total" hanya karena satu kali tidak terjadi.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil pemisahan antara fakta, peluang, dan opini</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format ringkas untuk menguji kalimat klaim di laporan atau berita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan kalimat ke dalam kategori fakta pasti, klaim peluang terkalibrasi, atau opini tak berdasar.</p>
  <h4>Poin bahasan</h4><p>Uji tiga kolom: pernyataan, jenis (fakta/peluang/opini), dan data pendukung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan faktual bernilai biner (benar/salah), sedangkan pernyataan peluang membutuhkan ruang acuan agar dapat diuji (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kalimat menyertakan ukuran sampel, periode waktu, dan definisi kejadian yang jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kalimat "kemungkinan besar berhasil" tidak teruji, sedangkan "tingkat keberhasilan proyek serupa $72\%$ pada $50$ uji coba" adalah klaim peluang yang jelas. Latihan: tulis ulang 2 kalimat opini harian menjadi klaim peluang yang terukur.</p>
  <h4>Batas Cakupan</h4><p>Hanya kerangka literasi data dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat analisis berita Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan klaim peluang tanpa penyebut sebagai fakta pasti.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa asumsi tersembunyi (pihak yang memberi informasi)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari perbedaan antara informasi lengkap acak dan informasi yang dipilih secara strategis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah pernyataan saksi/pelapor bebas dari bias seleksi.</p>
  <h4>Poin bahasan</h4><p>Jika pelapor hanya memilih fakta tertentu, peluang bersyarat bisa menyesatkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Keabsahan pembaruan $P(A\mid I)$ mensyaratkan pemahaman tentang <em>mengapa</em> informasi $I$ dilaporkan dan bukan informasi alternatif $I'$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: seandainya kejadian $A^c$ yang terjadi, apakah pelapor akan mengatakan hal yang sama?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika seorang pemain hanya membagikan tangkapan layar saat menang undian, peluang menang yang tampak di layar menjadi $100\%$ padahal kenyataannya jauh di bawah $1\%$. Latihan: identifikasi bias seleksi pada ulasan daring.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada logika seleksi informasi kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum merangkum kesalahan umum di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap bukti yang terlihat benar otomatis mewakili keseluruhan sampel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum penalaran peluang</h2></summary>

<p><strong>Catatan:</strong> Merangkum tiga kelas kekeliruan terbesar dalam membaca soal peluang beserta prosedur perbaikannya.</p>

  <details>
  <summary><h3>A. Mengabaikan informasi yang diperoleh</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kegagalan memperbarui ruang sampel sesudah syarat baru diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki soal yang keliru menggunakan peluang awal (unconditional) padahal tersedia syarat baru.</p>
  <h4>Poin bahasan</h4><p>Kegagalan memangkas $\Omega$ ke himpunan syarat $B$; salah menyamakan $P(A)$ dengan $P(A\mid B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan pengkondisian terjadi bila pembaca tetap memakai $P(A)$ alih-alih $P(A\mid B)=P(A\cap B)/P(B)$ setelah kejadian $B$ diketahui benar (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Garis bawahi kata "diketahui", "jika", "diberikan bahwa", atau "ternyata" sebelum menulis rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang dua dadu berjumlah $8$ ialah $5/36$, tetapi <em>jika diketahui</em> dadu pertama bernilai $3$, ruang sampel menyusut menjadi $6$ pasangan sehingga peluangnya naik menjadi $1/6$. Latihan: hitung $P(\text{jumlah } 9\mid\text{dadu pertama ganjil})$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pengkondisian kejadian diskrit.</p>
  <h4>Keterkaitan</h4><p>Menyintesis pola kesalahan dari Bab 2, 3, 4, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penyebut awal $|\Omega|=36$ setelah ada syarat yang membatasi dadu pertama.</p>
  </details>

  <details>
  <summary><h3>B. Menyamakan peluang nol dengan kemustahilan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kejadian mustahil ($\emptyset$) dari kejadian berpeluang nol pada ruang sampel kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi contoh nyata kejadian yang mungkin terjadi tetapi memiliki peluang tepat $0$.</p>
  <h4>Poin bahasan</h4><p>Himpunan kosong $P(\emptyset)=0$ lawan titik tunggal $x=0{,}5$ pada sebaran kontinu seragam $[0,1]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang sampel kontinu, terdapat kejadian tidak kosong $E\ne\emptyset$ yang tetap memenuhi $P(E)=0$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $\Omega$ bersifat terhitung (<em>countable</em>) atau kontinu; pada kontinu, bandingkan luas/panjang interval alih-alih titik tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat memilih bilangan real acak seragam di $[0,1]$, memilih tepat $x=0{,}5$ mungkin saja terjadi secara logis namun peluangnya $0$ karena panjang titik adalah $0$; sebaliknya peluang di $[0{,}49;0{,}51]$ adalah $0{,}02$. Latihan: hitung peluang memilih bilangan bulat acak dari interval kontinu $[0,10]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas himpunan nol Lebesgue secara formal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 (geometri kontinu) dengan presisi terminologi.</p>
  <h4>Kesalahan umum</h4><p>Menulis "$P(E)=0$ maka $E$ pasti himpunan kosong" untuk semua jenis ruang sampel.</p>
  </details>

  <details>
  <summary><h3>C. Salah membayangkan ruang sampel</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kebiasaan menganggap semua luaran terlihat setara padahal tidak sama besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan kesalahan definisi ruang sampel pada soal gabungan dan menggantinya dengan titik sampel elementer setara.</p>
  <h4>Poin bahasan</h4><p>Kejadian majemuk tidak selalu simetris; urutan vs tanpa urutan; pemilihan objek vs pemilihan label.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi klasik $P(A)=|A|/|\Omega|$ hanya sah bila seluruh titik sampel $\omega\in\Omega$ bersifat <em>equally likely</em> (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang percobaan menjadi tahapan berurutan yang jelas sama peluang di setiap cabangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam kantong berisi $2$ bola merah dan $1$ bola biru, ruang sampel $\{M, B\}$ tidak sama peluang ($P(M)=2/3, P(B)=1/3$); beri label $\{M_1, M_2, B\}$ agar tiap titik bernilai $1/3$. Latihan: beri label yang tepat untuk kantong berisi $3$ putih dan $2$ hitam saat mengambil $2$ bola.</p>
  <h4>Batas Cakupan</h4><p>Hanya ruang sampel elementer tanpa kombinatorika lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengulang pelajaran fondasi Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis $P(\text{merah})=1/2$ karena "hanya ada dua warna: merah atau biru".</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki dengan daftar periksa empat langkah</h3></summary>
  <p><strong>Catatan:</strong> Memberikan prosedur baku anti-jebakan sebelum menghitung jawaban akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan 4 langkah verifikasi pada soal paradoks baru.</p>
  <h4>Poin bahasan</h4><p>1. Tulis $\Omega$ setara. 2. Identifikasi syarat/pengamatan. 3. Cek independensi. 4. Uji kewajaran ($0\le P\le 1$ dan kasus ekstrem).</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur verifikasi terstruktur menurunkan ketergantungan pada heuristik intuitif yang rentan bias (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan cek berurutan dari langkah 1 hingga 4 tanpa melewati langkah penentuan protokol pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada soal "2 koin, minimal 1 gambar", langkah 1 menulis $\{AA, AG, GA, GG\}$, langkah 2 mencoret $AA$, langkah 3 menjaga bobot sama $1/3$, langkah 4 memverifikasi $P(GG)=1/3\in[0,1]$. Latihan: jalankan 4 langkah pada soal "ambil 2 kartu, keduanya merah".</p>
  <h4>Batas Cakupan</h4><p>Panduan prosedural umum.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang dalam seluruh latihan Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Langsung membagi dua angka yang pertama kali terbaca pada soal cerita.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil audit kesalahan pribadi</h3></summary>
  <p><strong>Catatan:</strong> Mendorong pembaca menyimpan log tipe kesalahan yang paling sering terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat tabel catatan singkat berisi pola salah, penyebab, dan pencegah.</p>
  <h4>Poin bahasan</h4><p>Kategori: salah ruang sampel, salah pengkondisian, abaikan <em>base rate</em>, salah tafsir independensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi kesalahan sistematis mempermudah koreksi jangka panjang dalam pemecahan masalah peluang (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali menjawab salah, beri label 1 dari 4 kategori dan tulis 1 kalimat perbaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus salah menjawab $99\%$ pada tes medis dicatat di kategori "abaikan <em>base rate</em>" dengan pengingat "selalu gambar populasi 10.000 orang". Latihan: klasifikasikan kesalahan Bab 6 dan Bab 8 ke tabel log.</p>
  <h4>Batas Cakupan</h4><p>Catatan refleksi belajar.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh teori (Bab 1–12) sebelum masuk ke blok latihan intensif (Bab 13–16).</p>
  <h4>Kesalahan umum</h4><p>Hanya menyalin kunci jawaban tanpa menandai jenis kekeliruan yang dibuat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Monty Hall</h2></summary>

<p><strong>Catatan:</strong> Melatih penerapan aturan Monty Hall pada variasi tiga pintu, empat pintu, dan aturan campuran pembawa acara.</p>

  <details>
  <summary><h3>A. Soal tiga pintu dengan aturan bertukar tertunda</h3></summary>
  <p><strong>Catatan:</strong> Menguji keteguhan logika $1/3$ lawan $2/3$ pada versi cerita yang diubah latar belakangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan dua soal analogi Monty Hall (hadiah kotak, kartu As–K–Q).</p>
  <h4>Poin bahasan</h4><p>Tiga kotak (1 emas, 2 kosong); 3 kartu tertutup; isomorfisme struktur dengan Bab 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap permainan isomorfis dengan 3 opsi setara dan pembukaan 1 opsi kalah terarah tetap memiliki $P(\text{bertukar menang})=2/3$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan benda pada soal cerita ke P1 (pilihan awal), P2–P3 (opsi lain), lalu terapkan tabel tiga baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari 3 cangkir (1 berisi koin), Anda menunjuk Cangkir A; pemilik mengangkat Cangkir C yang kosong lalu menawarkan pindah ke B. Strategi pindah ke B menang $2/3$ ($66{,}67\%$). Latihan: rancang analogi menggunakan 3 amplop kupon.</p>
  <h4>Batas Cakupan</h4><p>Tetap 3 opsi dengan pembawa acara mengetahui isi.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung dari Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan benda (amplop/cangkir) atau hadiah kecil mengubah peluang.</p>
  </details>

  <details>
  <summary><h3>B. Soal empat pintu (buka 1 vs buka 2 pintu kambing)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan besar antara membuka satu pintu dan membuka dua pintu kambing pada $N=4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bertukar untuk $(N=4, k=1)$ dan $(N=4, k=2)$.</p>
  <h4>Poin bahasan</h4><p>Formula umum $\frac{N-1}{N(N-1-k)}$; membandingkan $3/8=37{,}5\%$ (buka 1) dan $3/4=75\%$ (buka 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $N$ pintu dengan pembawa acara membuka $k$ pintu kambing secara terarah ($0\le k\le N-2$), peluang menang setiap pintu bertukar adalah $\frac{N-1}{N(N-1-k)}$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sisa peluang kelompok bukan-pilihan $(N-1)/N$, lalu bagi rata ke $(N-1-k)$ pintu tertutup tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $N=4$ pintu, pilihan awal tetap $1/4$ ($25\%$). Jika pembawa acara membuka $k=1$ pintu kambing, peluang $3/4$ dibagi ke $2$ pintu sisa sehingga tiap pintu bernilai $3/8=37{,}5\%$; jika membuka $k=2$ pintu kambing, satu pintu sisa bernilai penuh $3/4=75\%$. Latihan: hitung untuk $N=5, k=2$ ($40\%$) dan $N=5, k=3$ ($80\%$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi pembawa acara memilih secara seragam di antara pintu kambing yang tersisa.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus $100$ pintu Bab 2.C ke parameter umum $(N,k)$.</p>
  <h4>Kesalahan umum</h4><p>Menjawab bertukar selalu $2/3$ untuk berapapun jumlah pintu.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran (pembawa acara hanya menawarkan tukar saat Anda benar)</h3></summary>
  <p><strong>Catatan:</strong> Melatih kewaspadaan terhadap pembawa acara jahat (<em>evil Monty</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bertukar jika pembawa acara hanya membuka pintu dan menawarkan tukar saat pilihan awal pemain benar.</p>
  <h4>Poin bahasan</h4><p>Bias protokol penawaran; jika tawaran tukar hanya muncul saat Anda benar, maka bertukar pasti kalah ($0\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan bertukar bergantung pada peluang bersyarat $P(\text{tawaran muncul}\mid M_i)$, bukan sekadar pintu yang dibuka (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis syarat "apakah pembawa acara <em>selalu</em> menawarkan tukar?" dan hitung probabilitas penawaran pada tiap hipotesis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pembawa acara berpeluang $100\%$ menawarkan tukar saat Anda memilih mobil dan $0\%$ saat Anda memilih kambing, maka menerima tawaran tukar berarti peluang menang $0\%$; bertahan menang $100\%$. Latihan: hitung peluang bertukar jika ia menawarkan tukar dengan peluang $1$ saat Anda benar dan $1/2$ saat Anda salah ($P(\text{bertukar})=1/2$).</p>
  <h4>Batas Cakupan</h4><p>Bukan model teori permainan minimax formal.</p>
  <h4>Keterkaitan</h4><p>Menekankan aturan wajib ke-4 dari Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyarankan bertukar $2/3$ tanpa memeriksa apakah pembawa acara wajib membuka pintu di setiap ronde.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dengan perbandingan tabel strategi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh solusi Bab 13.A–13.C ke satu tabel banding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan $P(\text{bertahan})$, $P(\text{bertukar})$, dan selisih keuntungan pada tiap skenario.</p>
  <h4>Poin bahasan</h4><p>Kolom: aturan ($N=3, k=1$; $N=4, k=1$; $N=4, k=2$; <em>Monty Fall</em>; <em>evil Monty</em>), bertahan, bertukar, rekomendasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel keputusan memperlihatkan bahwa strategi optimal berubah seiring perubahan aturan pengamatan (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan untuk setiap baris, jumlah peluang seluruh pintu tertutup yang masih ada tepat sama dengan $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $N=4, k=1$, jumlah peluang 3 pintu tertutup ialah $1/4 + 3/8 + 3/8 = 1$; pada <em>evil Monty</em>, peluang pintu awal $=1$ dan pintu lain $=0$. Latihan: tambahkan baris untuk $N=5, k=2$ ($1/5 + 2/5 + 2/5 = 1$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketelitian aritmetika pecahan.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis numerik Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengecekan jumlah peluang seluruh pintu yang tersisa sama dengan $1$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran soal dua langkah (tukar pada $N=4$)</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengambilan keputusan berurutan bila pembawa acara membuka pintu bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan keputusan bertukar kedua memberikan keuntungan terbesar pada permainan dua tahap.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: pilih P1, buka 1 kambing (tahan/tukar); Tahap 2: buka 1 kambing lagi, lalu pilih akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada permainan bertukar berurutan, peluang akhir ditentukan oleh apakah pemain bertahan di pintu awal atau pindah pada tahap terakhir (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan strategi "selalu bertahan", "bertukar di akhir saja", dan "bertukar dua kali".</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pemain memilih P1 pada $N=4$, pembawa acara membuka P4, pemain tetap bertahan di P1, lalu pembawa acara membuka P3, maka bertukar di tahap akhir ke P2 menang $3/4=75\%$. Latihan: cek peluang menang jika pemain sudah pindah dari P1 ke P2 pada tahap 1 lalu pindah lagi ke P3 pada tahap 2.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada $N=4$ dua tahap.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi ke pohon keputusan.</p>
  <h4>Kesalahan umum</h4><p>Mengira bertukar dua kali selalu lebih baik daripada bertahan dulu lalu bertukar sekali.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi tersembunyi (preferensi arah pembawa acara)</h3></summary>
  <p><strong>Catatan:</strong> Mengulang uji sensitivitas pada aturan pembawa acara pada $N=3$ dengan bias angka spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang bertukar untuk soal dengan pembawa acara menyukai pintu nomor kecil.</p>
  <h4>Poin bahasan</h4><p>Misalnya pembawa acara membuka pintu kambing bernomor terkecil; akibat berbeda saat membuka P2 vs P3.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika pembawa acara selalu membuka pintu kambing bernomor terkecil dan pemain memilih P1, maka membuka P2 memberi $P(M_3\mid B_2)=1/2$, sedangkan membuka P3 memberi $P(M_2\mid B_3)=1$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $q=P(B_2\mid M_1)=1$ dan $P(B_3\mid M_1)=0$ ke rumus Bayes Bab 3.E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan pemain memilih P1 dan aturan "buka kambing nomor terkecil", bila P3 yang dibuka maka mobil <em>pasti</em> di P2 ($100\%$); bila P2 yang dibuka, bertahan dan bertukar sama-sama $1/2$. Latihan: cek rata-rata tertimbang kedua kasus ($1/3\cdot 1 + 2/3\cdot 1/2 = 2/3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan strategi lawan rasional.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan pembuktian bahwa rata-rata tertimbang tetap $2/3$.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang bertukar saat P3 dibuka tetap $2/3$ padahal pembawa acara selalu memilih P2 bila keduanya kambing.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan hari ulang tahun</h2></summary>

<p><strong>Catatan:</strong> Menerapkan rumus paradoks ulang tahun ke berbagai ukuran kelas, kalender buatan, dan kombinasi pasangan.</p>

  <details>
  <summary><h3>A. Soal dua puluh orang di satu kelas</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan eksak dan aproksimasi untuk kelompok kecil $n=20$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang minimal dua siswa berbagi tanggal lahir dari $20$ siswa.</p>
  <h4>Poin bahasan</h4><p>Jumlah pasangan $\binom{20}{2}=190$; nilai eksak $41{,}14\%$; aproksimasi $1-e^{-190/365}\approx 40{,}58\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan $n=20$, komplemen $P(\text{semua berbeda})=\frac{365!}{345!\,365^{20}}\approx 0{,}58856$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah pasangan $20\times 19/2=190$, lalu bandingkan rumus eksak dan eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P_{20}=1-0{,}58856\approx 41{,}14\%$, jauh lebih besar dari taksiran naif $20/365\approx 5{,}48\%$. Latihan: hitung $P_{10}$ (dengan $45$ pasangan) menggunakan aproksimasi eksponensial ($11{,}60\%$ vs eksak $11{,}69\%$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 365 hari seragam.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi $20/365$ alih-alih memperhitungkan $190$ pasangan siswa.</p>
  </details>

  <details>
  <summary><h3>B. Soal tiga puluh orang di ruang rapat</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan ketika jumlah pasangan menembus $400$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang minimal sepasang peserta rapat ($n=30$) berbagi tanggal lahir.</p>
  <h4>Poin bahasan</h4><p>Jumlah pasangan $\binom{30}{2}=435$; nilai eksak $70{,}63\%$; rasio terhadap $365$ sudah $1{,}19$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n=30$, rasio $\binom{30}{2}/365=435/365\approx 1{,}1918$ menghasilkan peluang melampaui $70\%$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aproksimasi $1-e^{-435/365}$ lalu bandingkan dengan hasil eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $1-e^{-1{,}1918}\approx 69{,}63\%$, sedangkan perhitungan eksak memberi $70{,}63\%$ (hampir $3$ dari $4$ rapat serupa pasti punya tanggal lahir kembar). Latihan: hitung taksiran untuk $n=25$ ($300$ pasangan, eksak $56{,}87\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya kesamaan tepat tanggal &amp; bulan, bukan tahun lahir.</p>
  <h4>Keterkaitan</h4><p>Membandingkan lompatan tajam dari $n=20$ ($41{,}14\%$) ke $n=30$ ($70{,}63\%$).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan peluang $n=30$ hanya $1{,}5\times$ peluang $n=20$.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran (bulan lahir, minggu, dan PIN 4 digit)</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi paradoks ulang tahun ke ruang ukuran $D$ sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ambang $50\%$ untuk $D=12$ bulan, $D=52$ minggu, dan $D=10.000$ PIN.</p>
  <h4>Poin bahasan</h4><p>Aturan jempol $n_{50\%}\approx 1{,}18\sqrt{D}$ (akar kuadrat ukuran ruang $D$).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang $50\%$ pada ruang berkapasitas $D$ terjadi sekitar $n \approx \sqrt{2D\ln 2}\approx 1{,}177\sqrt{D}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $D$ ke rumus $1{,}177\sqrt{D}$ lalu cek nilai $n$ bulat di sekitarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $D=12$ bulan, $n=5$ sudah memberi $P_5\approx 61{,}81\%$ ($n=4$ baru $42{,}71\%$); untuk $D=10.000$ PIN 4 digit, hanya dibutuhkan sekitar $1{,}177\times 100\approx 118$ pengguna agar peluang dua orang memakai PIN sama menembus $50\%$. Latihan: taksir $n_{50\%}$ untuk $D=52$ minggu ($\approx 9$ orang).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pilihan seragam (pada kenyataan PIN manusia tidak seragam sehingga bentrokan lebih cepat terjadi).</p>
  <h4>Keterkaitan</h4><p>Memperluas cakupan Bab 6 ke ruang abstrak ukuran $D$.</p>
  <h4>Kesalahan umum</h4><p>Mengira ambang $50\%$ PIN 4 digit adalah $5.000$ pengguna.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan galat aproksimasi terhadap eksak</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kapan aproksimasi eksponensial mulai melenceng terlalu jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan selisih eksak dan eksponensial untuk $n=10, 20, 30, 50$.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi eksponensial selalu sedikit <em>meremehkan</em> nilai eksak karena $1-x\le e^{-x}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaksamaan $1-x\le e^{-x}$ untuk semua $x\in\mathbb{R}$ memastikan $1-e^{-\binom{n}{2}/D}$ menjadi batas bawah dari nilai eksak (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih $\Delta = P_{\text{eksak}} - P_{\text{eksp}}$ pada tiap $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $n=10$, selisih $+0{,}09$ poin persen ($11{,}69\%$ vs $11{,}60\%$); untuk $n=20$, $+0{,}56$ poin persen; untuk $n=30$, $+1{,}00$ poin persen ($70{,}63\%$ vs $69{,}63\%$); untuk $n=50$, $+0{,}53$ poin persen ($97{,}04\%$ vs $96{,}51\%$). Latihan: jelaskan mengapa selisih mengecil lagi saat $n=50$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi numerik dasar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan akurasi rumus cepat Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aproksimasi eksponensial melebih-lebihkan peluang bentrokan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa asumsi tersembunyi (tanggal tidak merata &amp; saudara kembar)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan arah perubahan peluang bila asumsi seragam dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ketidakmerataan tanggal lahir justru <em>menaikkan</em> peluang kesamaan.</p>
  <h4>Poin bahasan</h4><p>Sebaran tak seragam menaikkan peluang bentrokan (prinsip Schur-konveksitas secara intuitif); kehadiran kembar juga menaikkannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi seragam meminimalkan peluang tabrakan dua pilihan acak independen dibanding distribusi miring mana pun (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kasus ekstrem: jika semua orang lahir di bulan Januari ($D=31$), peluang bentrokan jauh lebih tinggi dibanding $D=365$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ruangan berisi $23$ orang yang sebagian merupakan saudara kembar, peluang kesamaan langsung mendekati $100\%$; pada sebaran musiman nyata, peluang sedikit lebih tinggi daripada $50{,}73\%$. Latihan: beri alasan singkat mengapa $P(\text{cocok})$ dengan PIN pilihan manusia melampaui $50\%$ jauh sebelum $118$ orang.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan intuitif tanpa teori majorisasi formal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum studi kasus tes diagnostik Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketidakmerataan tanggal lahir akan menurunkan peluang bentrokan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita hasil tes positif</h2></summary>

<p><strong>Catatan:</strong> Menerapkan tabel $2\times 2$ dan Teorema Bayes pada berbagai variasi angka prevalensi, sensitivitas, dan tes berulang.</p>

  <details>
  <summary><h3>A. Membaca data prevalensi $0{,}5\%$</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak tiga parameter kunci dari paragraf soal cerita sebelum berhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi soal cerita skrining ($P(S)=0{,}5\%$, sens $=98\%$, spec $=96\%$) ke tabel $2\times 2$.</p>
  <h4>Poin bahasan</h4><p>Populasi $N=100.000$; sakit $=500$, sehat $=99.500$; TP $=490$, FP $=3.980$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ekstraksi data memerlukan identifikasi tiga besaran terpisah: prevalensi $P(S)$, sensitivitas $P(+\mid S)$, dan spesifisitas $P(-\mid S^c)$ (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai ketiga angka di teks soal, lalu bangun tabel $2\times 2$ dengan basis $N=100.000$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TP $=0{,}98\times 500=490$, FN $=10$, FP $=0{,}04\times 99.500=3.980$, TN $=95.520$. Latihan: tulis ulang soal serupa dalam bentuk kalimat bebas tanpa istilah sensitivitas/spesifisitas.</p>
  <h4>Batas Cakupan</h4><p>Hanya satu ronde skrining.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode Bab 9 ke soal cerita penuh.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara laju positif palsu ($4\%$) dan spesifisitas ($96\%$).</p>
  </details>

  <details>
  <summary><h3>B. Menelusuri penalaran dengan rasio positif sejati vs palsu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang benar-benar sakit dari tabel Bab 15.A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung PPV dan NPV secara berdampingan dan menafsirkan artinya.</p>
  <h4>Poin bahasan</h4><p>Total positif $=490+3.980=4.470$; PPV $=490/4.470\approx 10{,}96\%$; NPV $=95.520/95.530\approx 99{,}99\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai duga positif (PPV) adalah $\text{TP}/(\text{TP}+\text{FP})$, sedangkan nilai duga negatif (NPV) adalah $\text{TN}/(\text{TN}+\text{FN})$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi sel TP dengan jumlah kolom positif; bagi sel TN dengan jumlah kolom negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $4.470$ hasil positif hanya $490$ ($10{,}96\%$) yang benar-benar sakit — hampir $9$ dari $10$ hasil positif adalah alarm palsu; sebaliknya, hasil negatif sangat meyakinkan ($99{,}99\%$ sehat). Latihan: hitung ulang rasio TP:FP ($490:3.980\approx 1:8{,}12$).</p>
  <h4>Batas Cakupan</h4><p>Bukan rekomendasi pemeriksaan kesehatan.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung perhitungan Bab 15.A.</p>
  <h4>Kesalahan umum</h4><p>Membagi TP dengan total populasi $100.000$ alih-alih total positif $4.470$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan dampak tes kedua yang independen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana konfirmasi tes kedua yang independen mengubah nilai PPV secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan PPV tes pertama sebagai <em>prior</em> baru untuk tes kedua dengan karakteristik sama.</p>
  <h4>Poin bahasan</h4><p>Prior baru $=10{,}96\%$; sens $=98\%$, spec $=96\%$; lonjakan PPV menembus $75\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembaruan Bayesian sekuensial menjadikan posterior tahap pertama sebagai prior tahap kedua bila kedua uji bersyarat saling bebas (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>odds form</em>: kalikan <em>odds</em> positif pertama ($490/3.980$) dengan <em>likelihood ratio</em> positif ($0{,}98/0{,}04=24{,}5$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>odds</em> akhir $= (490/3.980)\times 24{,}5 \approx 3{,}0163$, setara PPV kedua $= 3{,}0163/4{,}0163 \approx 75{,}10\%$. Latihan: jelaskan secara kualitatif mengapa tes kedua tetap tidak efektif jika kesalahannya berasal dari sumber bias yang sama (tidak independen).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan independensi bersyarat antar kedua tes.</p>
  <h4>Keterkaitan</h4><p>Memakai <em>odds form</em> Bayes dari Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kali tes positif otomatis berpeluang $99{,}9\%$ tanpa memeriksa korelasi kesalahan.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kelompok berisiko tinggi (prevalensi $5\%$)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan skrining massal lawan pengujian terarah pada kelompok bergejala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung PPV saat prevalensi naik ke $5\%$ dengan tes lebih sederhana (sens $90\%$, spec $95\%$).</p>
  <h4>Poin bahasan</h4><p>Populasi $10.000$; sakit $=500$, sehat $=9.500$; TP $=450$, FP $=475$; PPV $=48{,}65\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada prevalensi tinggi, bahkan alat uji dengan sensitivitas dan spesifisitas lebih rendah dapat menghasilkan PPV jauh lebih tinggi daripada uji mahal di populasi umum (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun tabel $2\times 2$ untuk $N=10.000$ dan hitung TP/(TP+FP).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TP $=0{,}90\times 500=450$, FP $=0{,}05\times 9.500=475$, total positif $=925$, sehingga PPV $=450/925\approx 48{,}65\%$. Latihan: hitung NPV untuk kasus ini ($9.025/9.075\approx 99{,}45\%$).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual laju dasar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pesan inti Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan mutu dua alat tes dari nilai PPV mentah tanpa menyamakan prevalensi populasinya.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dalam lembar audit Bayes tiga baris</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format kerja ringkas yang mudah disalin untuk soal lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan ringkasan tiga baris: prior, likelihood, dan posterior.</p>
  <h4>Poin bahasan</h4><p>Baris sakit, baris sehat, baris jumlah; kolom prior, $P(+\mid\text{baris})$, bobot, posterior.</p>
  <h4>Definisi &amp; notasi</h4><p>Format tiga baris memastikan pembilang dan penyebut Bayes selalu sejajar dalam satu blok audit (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin nilai desimal hingga minimal 4 angka di belakang koma sebelum pembulatan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Bab 15.D: sakit $(0{,}05; 0{,}90; 0{,}0450; 0{,}4865)$, sehat $(0{,}95; 0{,}05; 0{,}0475; 0{,}5135)$, jumlah $(1{,}00; -; 0{,}0925; 1{,}0000)$. Latihan: isi lembar tiga baris untuk soal deteksi spam dengan prior spam $20\%$, sens $95\%$, dan FPR $2\%$.</p>
  <h4>Batas Cakupan</h4><p>Catatan prosedur hitungan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok studi kasus tes positif Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan angka antara terlalu kasar sehingga galat akhir melampaui $1$ poin persen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir peluang yang menipu intuisi</h2></summary>

<p><strong>Catatan:</strong> Melatih kemampuan memperkirakan orde besar peluang secara cepat lewat jangkar pembanding sebelum menghitung eksak.</p>

  <details>
  <summary><h3>A. Contoh pembanding pertumbuhan faktorial vs eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan seberapa cepat bilangan susunan meledak melampaui tebakan manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jumlah urutan kartu $52!$ terhadap $10^{67}$ dan jumlah susunan $10$ buku.</p>
  <h4>Poin bahasan</h4><p>Pengacakan $10$ buku $=3.628.800$ cara; $20$ buku $\approx 2{,}43\times 10^{18}$ cara; intuisi linear gagal total.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi faktorial $n!$ tumbuh jauh melampaui fungsi eksponensial $c^n$ untuk $n$ besar menurut aproksimasi Stirling $n!\approx\sqrt{2\pi n}(n/e)^n$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan jangkar hafalan sederhana: $5!=120$, $10!\approx 3{,}6\times 10^6$, $20!\approx 2{,}4\times 10^{18}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengacak $10$ buku di rak menghasilkan lebih dari $3{,}6$ juta susunan berbeda, sehingga peluang dua pengacakan acak menghasilkan susunan identik adalah $1/3.628.800\approx 2{,}76\times 10^{-7}$. Latihan: hitung rasio $11!/10!$ dan bandingkan dengan tebakan Anda.</p>
  <h4>Batas Cakupan</h4><p>Tanpa pembuktian rumus Stirling formal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan intuisi skala dengan Bab 6 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menaksir $10!$ hanya beberapa ribu karena terbiasa dengan pertumbuhan $10^2$ atau $2^{10}$.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran dengan batas atas dan bawah</h3></summary>
  <p><strong>Catatan:</strong> Mengapit jawaban sulit menggunakan dua estimasi mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang $[L, U]$ yang pasti memuat peluang sesungguhnya sebelum memakai kalkulator.</p>
  <h4>Poin bahasan</h4><p>Batas bawah/atas sederhana (misalnya <em>union bound</em> $P(\cup A_i)\le\sum P(A_i)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pertidaksamaan Boole (<em>union bound</em>) menjamin $P\!\left(\bigcup_{i=1}^k A_i\right) \le \sum_{i=1}^k P(A_i)$ tanpa memerlukan asumsi independensi (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\max_i P(A_i)$ sebagai batas bawah kasar dan $\sum_i P(A_i)$ sebagai batas atas kasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang minimal satu dari $3$ alarm masing-masing berpeluang $0{,}05$ berbunyi pasti berada di antara $0{,}05$ dan $0{,}15$ (nilai eksak bila independen $1-0{,}95^3\approx 0{,}1426$). Latihan: cari rentang batas untuk $4$ kejadian masing-masing berpeluang $0{,}08$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ketidaksamaan Bonferroni tingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi rem cepat terhadap jawaban mustahil seperti $P=1{,}4$ atau $P=0{,}001$ yang salah koma.</p>
  <h4>Kesalahan umum</h4><p>Lupa memotong batas atas <em>union bound</em> di angka $1$ ketika jumlahnya melebihi $1$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan jangkar mental peluang sehari-hari</h3></summary>
  <p><strong>Catatan:</strong> Membangun peta kasar dari $10^{-1}$ hingga $10^{-6}$ agar pembaca punya rasa skala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan lima orde besaran peluang dengan contoh fisik yang akrab.</p>
  <h4>Poin bahasan</h4><p>Skala: $10^{-1}$ (menebak $1$ digit acak dari $0$–$9$, $1/10 = 10\%$), $10^{-2}$ ($1\%$), $10^{-3}$ ($3$ dadu mata 6 hampir $0{,}0046$), $10^{-6}$ ($20$ koin angka semua $1/1.048.576$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi skala logaritmik membantu mencegah penyamarataan semua peluang kecil menjadi "sama-sama mustahil" (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi setiap peluang kecil ke bentuk "$1$ dalam $M$" dengan $M=1/p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $20$ lemparan koin berturut-turut angka memiliki peluang $1/2^{20}=1/1.048.576$ (skala $1$ dalam sejuta), jauh lebih besar dari $30$ lemparan berturut-turut angka ($1$ dalam semiliar). Latihan: ubah $p=0{,}0004$ menjadi bentuk "$1$ dalam $M$".</p>
  <h4>Batas Cakupan</h4><p>Referensi cepat nonformal.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca mengevaluasi berita Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peluang $1$ banding $1.000$ dengan $1$ banding $1.000.000$ karena keduanya "sangat kecil".</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil teknik estimasi Fermi peluang</h3></summary>
  <p><strong>Catatan:</strong> Memecah peluang kejadian rumit menjadi perkalian 2–3 faktor taksiran masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir orde besaran peluang dengan menuliskan asumsi tiap faktor secara transparan.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi faktor; pencatatan rentang bawah–atas; uji sensitivitas faktor paling lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi orde besaran (metode Fermi) menghasilkan perkiraan transparan yang mudah dikoreksi ketika satu faktor berubah (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah kejadian menjadi irisan faktor independen aproksimatif, lalu kalikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang satu lampu meja rusak tahun ini ($0{,}1$) dan stok toko terdekat habis ($0{,}2$) berada pada orde $0{,}1\times 0{,}2=0{,}02$ ($2\%$). Latihan: rancang dekomposisi dua faktor untuk kejadian keterlambatan perjalanan Anda sendiri.</p>
  <h4>Batas Cakupan</h4><p>Taksiran kasar; bukan inferensi statistik dari sampel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan penaksiran Bab 16.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan asumsi perkalian sehingga pembaca mengira angka tersebut hasil survei pasti.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menelusuri penalaran "efek kelalaian pembilang"</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan <em>denominator neglect</em> saat membandingkan dua rasio dengan ukuran wadah berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan $1$ dari $10$ ($10\%$) lawan $8$ dari $100$ ($8\%$) secara benar.</p>
  <h4>Poin bahasan</h4><p>Otak terpaku pada jumlah bola merah ($8\gt 1$) dan melupakan ukuran wadah ($100\gt 10$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Denominator neglect</em> terjadi ketika pengambil keputusan membandingkan pembilang absolut ($k_1$ vs $k_2$) alih-alih rasio ($k_1/n_1$ vs $k_2/n_2$) (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan penyebut atau konversi kedua pecahan ke persen sebelum membandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: wadah A berisi $1$ bola merah dari $10$ ($10\%$), wadah B berisi $8$ bola merah dari $100$ ($8\%$); peluang menang lebih besar di wadah A meski wadah B punya bola merah $8$ kali lebih banyak. Latihan: bandingkan $3/25$ dengan $11/100$.</p>
  <h4>Batas Cakupan</h4><p>Kasus perbandingan dua proporsi elementer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke bobot penyebut pada paradoks Simpson Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memilih wadah dengan jumlah pemenang terbanyak tanpa membagi dengan total peserta.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi tersembunyi (independen vs berkorelasi)</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahwa perkalian $P(A)P(B)$ gagal bila kedua kejadian berbagi penyebab sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah perkalian peluang meremehkan atau melebih-lebihkan peluang gabungan.</p>
  <h4>Poin bahasan</h4><p>Korelasi positif (dua komponen di gedung sama saat mati listrik) menaikkan $P(A\cap B)$ jauh di atas $P(A)P(B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $A$ dan $B$ berkorelasi positif ($P(B\mid A)\gt P(B)$), maka $P(A\cap B)\gt P(A)P(B)$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah ada faktor bersama (<em>common cause</em>) yang dapat memicu keduanya sekaligus?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua mesin cadangan yang masing-masing gagal $1\%$ namun bergantung pada satu jalur listrik utama yang mati $0{,}5\%$ memiliki peluang gagal bersama minimal $0{,}5\%$, bukan $0{,}01\times 0{,}01=0{,}01\%$ (50 kali lebih besar). Latihan: beri satu contoh korelasi negatif yang membuat $P(A\cap B)\lt P(A)P(B)$.</p>
  <h4>Batas Cakupan</h4><p>Konsep kualitatif; kovarians/korelasi formal berada di Cabang 03.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum masuk ke pedagogi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan peluang dua sistem cadangan yang memakai sumber daya sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Paradoks dan pengajaran peluang</h2></summary>

<p><strong>Catatan:</strong> Menyusun cara menjelaskan paradoks peluang secara jelas agar miskonsepsi benar-benar terhapus, bukan sekadar dihafal.</p>

  <details>
  <summary><h3>A. Contoh kasus urutan pengajaran Monty Hall</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efektivitas urutan penjelasan: rumus dulu vs simulasi 100 pintu dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang alur 3 tahap penjelasan untuk pemula (intuisi $\to$ tabel $\to$ Bayes).</p>
  <h4>Poin bahasan</h4><p>Menghindari lompatan langsung ke aljabar; memulai dengan analogi $100$ pintu lalu turun ke tabel $3$ kasus.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan konkret–visual–simbolik mengurangi beban kognitif dan memperbaiki retensi penalaran bersyarat (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun sesi 10 menit: 3 menit tebakan awal, 4 menit enumerasi tabel/100 pintu, 3 menit verifikasi Bayes.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah kelas menjawab "bertukar $50:50$", fasilitator mengubah aturan ke $100$ pintu sehingga siswa segera sadar bertahan hanya $1/100$, baru kemudian diturunkan ke $3$ pintu. Latihan: susun alur serupa untuk mengajarkan paradoks ulang tahun.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada desain materi buku/kelas, bukan teori pedagogi umum.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali materi Bab 2–3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menunjukkan rumus Bayes di menit pertama tanpa membangun kebutuhan akan rumus tersebut.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil lewat eksperimen meja sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan alat peraga fisik murah (3 gelas, 2 koin, kartu) untuk memvalidasi teori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol pencatatan $20$ putaran percobaan langsung.</p>
  <h4>Poin bahasan</h4><p>Pembagian peran (pembawa acara vs pemain); tabel turus menang bertahan vs menang bertukar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengumpulan frekuensi empiris skala kecil menjembatani kesenjangan antara model formal dan keyakinan intuitif siswa (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan minimal $20$–$30$ ronde tiap strategi dan bandingkan proporsi empiris dengan nilai teoretis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam $30$ percobaan 3 gelas, strategi bertukar diharapkan menang sekitar $20$ kali ($\approx 67\%$) dan bertahan sekitar $10$ kali ($\approx 33\%$), meski variasi acak beberapa poin adalah wajar. Latihan: jelaskan kepada siswa mengapa memperoleh $17/30$ tetap konsisten dengan teori $2/3$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa uji chi-square formal (cabang Statistika).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17.A dengan verifikasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan eksperimen di 3 ronde lalu menyimpulkan teori salah bila kebetulan bertahan menang 2 kali.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan penggunaan kontras kasus</h3></summary>
  <p><strong>Catatan:</strong> Memasang dua soal yang tampak mirip berdampingan agar siswa melihat variabel pembeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pasangan kontras (<em>minimal pairs</em>) untuk tiga paradoks utama.</p>
  <h4>Poin bahasan</h4><p>Monty Hall vs Monty Fall; dua anak "minimal satu L" vs "anak tertua L"; ulang tahun "sesama" vs "dengan saya".</p>
  <h4>Definisi &amp; notasi</h4><p>Pembelajaran berbasis pasangan kontras menajamkan pembedaan syarat ruang sampel dan protokol pengamatan (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah tepat <em>satu</em> kalimat kunci antara Soal A dan Soal B, lalu minta siswa memprediksi apakah peluangnya ikut berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pasangan kontras ulang tahun: (A) "23 orang, dua orang mana saja cocok" ($50{,}73\%$) lawan (B) "23 orang, ada yang cocok dengan tanggal Anda" ($1-(364/365)^{22}\approx 5{,}86\%$). Latihan: buat satu pasangan kontras untuk falasi konjungsi Linda.</p>
  <h4>Batas Cakupan</h4><p>Contoh materi ajar ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Bab 2, 4, dan 6 ke format ajar.</p>
  <h4>Kesalahan umum</h4><p>Memberi satu soal tunggal saja sehingga siswa hanya menghafal angka tanpa memahami syaratnya.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil miskonsepsi yang sering muncul ulang</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui titik tahan (<em>stubborn misconceptions</em>) meski sudah dijelaskan sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat daftar 3 pertanyaan cek cepat untuk memastikan pemahaman benar-benar mantap.</p>
  <h4>Poin bahasan</h4><p>Tebakan ulang pada konteks baru (<em>transfer check</em>); kehati-hatian terhadap hafalan angka tanpa mekanisme.</p>
  <h4>Definisi &amp; notasi</h4><p>Transfer pemahaman probabilistik teruji ketika siswa mampu menerapkan prinsip sama pada latar belakang berbeda (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan variasi konteks (amplop, pintu, kartu, ujian) untuk menguji apakah siswa benar-benar mengerti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah memahami Monty Hall dengan 3 pintu, uji dengan soal "4 pintu, buka 2 kambing"; siswa yang paham langsung menjawab $3/4$, sementara yang hanya menghafal tetap menjawab $2/3$. Latihan: buat 1 soal transfer untuk <em>base-rate fallacy</em>.</p>
  <h4>Batas Cakupan</h4><p>Daftar cek evaluasi konseptual.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis pedagogi sebelum kajian berita Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jawaban benar pada soal yang persis sama menjamin pemahaman konsep.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa asumsi tersembunyi (perbedaan bahasa sehari-hari vs matematika)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar kalimat soal tidak menjebak siswa karena ambiguitas linguistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit kalimat soal untuk menghapus kata-kata ganda makna ("bisa jadi", "acak", "salah satu").</p>
  <h4>Poin bahasan</h4><p>Menyatakan secara eksplisit mekanisme pemilihan acak, pengembalian, dan pengetahuan informan.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak kontroversi paradoks populer berawal dari terjemahan kabur antara bahasa alami dan model matematis formal (Tversky &amp; Kahneman, 1983).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan klausa operasional singkat di akhir soal agar ruang sampel tunggal dan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ganti "salah satu anak laki-laki" dengan "kita bertanya apakah keluarga itu memiliki setidaknya satu anak laki-laki, dan jawabannya ya". Latihan: perbaiki satu kalimat soal "dua dadu" agar jelas membedakan urutan.</p>
  <h4>Batas Cakupan</h4><p>Penyuntingan redaksi soal peluang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum masuk ke kajian berita Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan logika siswa atas soal yang memang ditulis secara ambigu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus salah tafsir berita peluang</h2></summary>

<p><strong>Catatan:</strong> Menganalisis klaim angka peluang yang sering menyesatkan dalam judul berita, kampanye produk, dan laporan publik.</p>

  <details>
  <summary><h3>A. Membaca berita "risiko naik dua kali lipat"</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kenaikan <em>risiko relatif</em> ($+100\%$) dari kenaikan <em>risiko absolut</em> (poin persen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung risiko absolut ketika berita hanya menyebut "risiko naik $100\%$ dari kejadian sangat langka".</p>
  <h4>Poin bahasan</h4><p>Contoh: dari $0{,}2\%$ menjadi $0{,}4\%$; relatif $+100\%$, absolut hanya $+0{,}2$ poin persen ($+2$ per $1.000$).</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan risiko relatif ialah $(r_2-r_1)/r_1$, sedangkan perubahan risiko absolut ialah $r_2-r_1$ (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari angka laju dasar ($r_1$) sebelum menafsirkan klaim persentase kenaikan pada judul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tes prevalensi $0{,}2\%$ dengan sens $99\%$ dan spec $99\%$, PPV ialah $16{,}56\%$; berita yang hanya menulis "tes $99\%$ akurat" menyembunyikan $83{,}44\%$ alarm palsu. Demikian pula risiko naik dari $0{,}1\%$ ke $0{,}2\%$ adalah naik $100\%$ relatif tetapi hanya $1$ kasus tambahan per $1.000$ orang. Latihan: ubah "risiko turun $50\%$" dari dasar $0{,}4\%$ menjadi risiko absolut dan jumlah per $10.000$ orang.</p>
  <h4>Batas Cakupan</h4><p>Analisis numerik teks berita; bukan saran kesehatan/kebijakan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali <em>base-rate</em> Bab 9 ke bacaan publik.</p>
  <h4>Kesalahan umum</h4><p>Merasa panik atau sangat yakin pada judul "naik $100\%$" tanpa menanyakan basis awalnya.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis klaim rata-rata tanpa konteks sebaran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana berita memakai rata-rata ketika terdapat nilai ekstrem (<em>outlier</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan informasi yang hilang ketika laporan hanya menyebut satu angka rata-rata.</p>
  <h4>Poin bahasan</h4><p>Contoh $9$ orang berpenghasilan Rp5 juta dan $1$ orang Rp55 juta: rata-rata Rp10 juta, median Rp5 juta.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata aritmetika sangat peka terhadap nilai ekstrem sehingga pada distribusi miring jauh berbeda dari median (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah laporan menyebut median, rentang, atau jumlah sampel di samping rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari $10$ rumah tangga ($9$ berpenghasilan Rp5 juta, $1$ berpenghasilan Rp55 juta), rata-rata ialah $(45+55)/10=$ Rp10 juta padahal $90\%$ berada tepat di Rp5 juta. Latihan: hitung rata-rata dan median jika nilai tertinggi turun menjadi Rp25 juta.</p>
  <h4>Batas Cakupan</h4><p>Konsep deskriptif sederhana; inferensi statistik ada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kehati-hatian membaca angka Bab 18.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira sebagian besar orang dalam kelompok selalu berada dekat dengan nilai rata-rata.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan bias sampel dan <em>survivorship bias</em></h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan kekeliruan menyimpulkan peluang hanya dari pihak yang selamat atau terlihat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi data yang "hilang" dari laporan berita atau kisah sukses.</p>
  <h4>Poin bahasan</h4><p>Hanya pemenang yang diwawancara; kegagalan tidak masuk penyebut; rasio keberhasilan tampak semu.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Survivorship bias</em> terjadi ketika ruang sampel secara tak sengaja dibatasi hanya pada elemen yang lolos penyaringan, menghilangkan elemen gagal dari penyebut (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: "berapa banyak yang mencoba tetapi tidak tercatat dalam artikel ini?"</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah artikel menyoroti $5$ pendiri usaha yang sukses dari $100\%$ sampel yang diwawancara; tanpa mengetahui bahwa mungkin ada $500$ usaha serupa yang tutup, peluang sukses tidak dapat disimpulkan. Latihan: beri satu contoh <em>survivorship bias</em> pada informasi perbaikan mesin atau produk.</p>
  <h4>Batas Cakupan</h4><p>Analisis konseptual kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11.E (bias seleksi pelapor) ke kajian kasus berita.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tingkat keberhasilan hanya dari kisah yang dipublikasikan.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan koreksi empat bagian</h3></summary>
  <p><strong>Catatan:</strong> Memberi templat penulisan ulang judul berita menjadi ringkasan faktual berimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis koreksi singkat berisi: klaim awal, angka hilang, hitung ulang, dan kalimat baru yang akurat.</p>
  <h4>Poin bahasan</h4><p>Struktur: Klaim $\to$ Data hilang $\to$ Perhitungan $\to$ Rumusan berimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Komunikasi risiko yang jernih wajib menyertakan laju dasar, periode waktu, dan format frekuensi alami (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ulang judul berita dengan mencantumkan penyebut (misalnya "dari 1.000 orang").</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ganti judul "Efek Samping Naik $100\%$!" menjadi "Dari $1.000$ pengguna, kasus efek samping meningkat dari $1$ menjadi $2$ orang ($0{,}1\%$ ke $0{,}2\%$)". Latihan: tulis koreksi empat bagian untuk klaim "produk A $90\%$ lebih kuat dari pesaing".</p>
  <h4>Batas Cakupan</h4><p>Panduan komunikasi numerik ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi praktik langsung literasi peluang.</p>
  <h4>Kesalahan umum</h4><p>Menulis bantahan emosional tanpa memaparkan basis penyebut dan frekuensi alami.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil audit sumber berita</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar periksa 5 detik sebelum mempercayai angka statistik di media.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi 5 pertanyaan dasar pada sebuah grafik atau klaim persentase.</p>
  <h4>Poin bahasan</h4><p>1. Penyebutnya apa? 2. Periode waktunya? 3. Relatif atau absolut? 4. Ada bias seleksi? 5. Ukuran sampel cukup?</p>
  <h4>Definisi &amp; notasi</h4><p>Audit lima butir mengunci disiplin evaluasi probabilistik dalam konsumsi informasi harian (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri tanda cek untuk tiap pertanyaan yang terjawab jelas oleh artikel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah poster iklan hanya menulis "8 dari 10 setuju" tanpa menyebut ukuran sampel (mungkin hanya 10 responden internal) atau siapa sampelnya, butir 1 dan 5 langsung gagal. Latihan: audit satu paragraf laporan angka pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa praktis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 sebelum masuk ke Paradoks Simpson di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka persentase mentah karena dicetak tebal pada infografik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Paradoks Simpson pada tabel gabungan</h2></summary>

<p><strong>Catatan:</strong> Membongkar bagaimana tren positif di setiap kelompok bisa berbalik menjadi negatif ketika tabel digabung akibat bobot yang tidak seimbang.</p>

  <details>
  <summary><h3>A. Tabel dua kelompok dengan bobot berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tabel kontingensi $2\times 2\times 2$ yang menjadi panggung paradoks Simpson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dua tabel subkelompok terpisah sebelum menjumlahkannya menjadi satu tabel gabungan.</p>
  <h4>Poin bahasan</h4><p>Subkelompok Ringan dan Berat; perlakuan T (baru) vs C (lama); ukuran sampel $n_1, m_1$ dan $n_2, m_2$ yang timpang.</p>
  <h4>Definisi &amp; notasi</h4><p>Paradoks Simpson terjadi ketika arah asosiasi antara dua variabel berbalik saat data diagregasi melewati variabel ketiga (pembaur/<em>confounder</em>) (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat keberhasilan/total untuk T dan C secara terpisah di tiap kelompok, lalu jumlahkan pembilang dan penyebut masing-masing untuk tabel gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kondisi <em>Ringan</em>, T unggul $90/100=90\%$ lawan C $420/500=84\%$; pada kondisi <em>Berat</em>, T tetap unggul $160/400=40\%$ lawan C $30/100=30\%$. Latihan: hitung total jumlah pasien T ($500$) dan C ($600$) serta persentase pasien <em>Berat</em> pada masing-masing kelompok ($80\%$ vs $16{,}67\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai dua subkelompok diskrit tanpa regresi logistik.</p>
  <h4>Keterkaitan</h4><p>Memuncak dari kesalahan penyebut Bab 16.E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menggabungkan kedua kelompok tanpa mencatat perbedaan komposisi kasus ringan dan berat.</p>
  </details>

  <details>
  <summary><h3>B. Contoh arah yang berbalik saat digabung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tabel gabungan dari Bab 19.A untuk menyaksikan pembalikan arah secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara aritmetis bahwa T menang di kedua subkelompok namun kalah secara gabungan.</p>
  <h4>Poin bahasan</h4><p>Gabungan T: $(90+160)/(100+400)=250/500=50\%$; Gabungan C: $(420+30)/(500+100)=450/600=75\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara aljabar, dimungkinkan berlaku $\frac{a_1}{b_1}\gt\frac{c_1}{d_1}$ dan $\frac{a_2}{b_2}\gt\frac{c_2}{d_2}$ sekaligus $\frac{a_1+a_2}{b_1+b_2}\lt\frac{c_1+c_2}{d_1+d_2}$ (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga rasio berdampingan: Ringan, Berat, dan Gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: secara gabungan C tampak menang besar ($75\%$ vs $50\%$), padahal T menang di kelompok Ringan ($+6$ poin persen) dan menang di kelompok Berat ($+10$ poin persen)! Latihan: uji tabel lain: G1 ($48/80=60\%$ vs $160/320=50\%$) dan G2 ($150/300=50\%$ vs $40/100=40\%$), apakah terbalik saat digabung? (Tidak: $52{,}11\%$ vs $47{,}62\%$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan murni aritmetika rasio.</p>
  <h4>Keterkaitan</h4><p>Pembuktian numerik langsung dari Bab 19.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira tidak mungkin dua pecahan yang masing-masing lebih besar menghasilkan jumlah mediant lebih kecil.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa bobot kelompok (<em>rata-rata tertimbang</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pembalikan lewat rumus rata-rata tertimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis laju gabungan sebagai kombinasi cembung dari laju subkelompok.</p>
  <h4>Poin bahasan</h4><p>Bobot T: $20\%$ ringan, $80\%$ berat; Bobot C: $83{,}33\%$ ringan, $16{,}67\%$ berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju keberhasilan gabungan adalah rata-rata tertimbang: $R_{\text{gab}}=w_1 R_1 + w_2 R_2$ dengan $w_1=n_1/(n_1+n_2)$ dan $w_2=1-w_1$ (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung bobot $(w_1, w_2)$ untuk T dan C lalu bandingkan titik beratnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T $= 0{,}20(90\%) + 0{,}80(40\%) = 18\% + 32\% = 50\%$, sedangkan C $= (5/6)(84\%) + (1/6)(30\%) = 70\% + 5\% = 75\%$; T terseret turun karena $80\%$ kasusnya berat. Latihan: hitung ulang laju T jika bobotnya disamakan dengan C ($5/6$ ringan, $1/6$ berat) $\to 80\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya dua kelompok.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan akar matematis pembalikan Bab 19.B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata sederhana $(90\%+40\%)/2=65\%$ saat ukuran kelompok tidak sama.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan jebakan gabungan dan peran konteks kausal</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa keputusan memilih tabel subkelompok vs tabel gabungan bergantung pada struktur sebab-akibat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pada contoh keparahan penyakit kita harus memakai angka subkelompok.</p>
  <h4>Poin bahasan</h4><p>Jika tingkat keparahan memengaruhi <em>baik</em> pemilihan terapi maupun kesembuhan, keparahan ialah <em>confounder</em> yang wajib dikendalikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penentuan apakah analisis terpisah atau gabungan yang sah tidak dapat diputuskan dari tabel angka semata, melainkan membutuhkan pemahaman hubungan sebab-akibat (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan: apakah variabel pemisah (Ringan/Berat) ditentukan <em>sebelum</em> perlakuan diberikan?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena dokter cenderung memberikan terapi T pada pasien Berat, membandingkan total mentah tidak adil; pasien baru wajib melihat peluang sesuai tingkat keparahannya sendiri. Latihan: jelaskan kasus sebaliknya ketika data justru perlu digabung (variabel pemisah merupakan <em>akibat</em> dari perlakuan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram kausal <em>do-calculus</em> formal (cabang Statistika/Kausal).</p>
  <h4>Keterkaitan</h4><p>Meluruskan salah kaprah "tabel terpisah selalu benar".</p>
  <h4>Kesalahan umum</h4><p>Selalu memilih tabel gabungan hanya karena ukuran sampelnya lebih besar.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat arah tiap kelompok dalam tabel ringkasan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan format audit cepat untuk mendeteksi pembalikan Simpson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat tanda selisih ($+$ / $-$) untuk tiap subkelompok dan total gabungan.</p>
  <h4>Poin bahasan</h4><p>Pola peringatan: $(+, +)$ berubah menjadi $(-)$, atau $(-,-)$ berubah menjadi $(+)$, ditambah perbedaan bobot tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan konsistensi tanda selisih $R_{T,i}-R_{C,i}$ lintas stratum mendeteksi potensi paradoks agregasi secara cepat (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri kolom tanda selisih $(T-C)$ pada baris tiap subkelompok dan baris total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baris Ringan ($+6$ pp), baris Berat ($+10$ pp), baris Total ($-25$ pp) — perubahan tanda dari $(+,+)$ ke $(-)$ langsung memicu peninjauan bobot. Latihan: isi kolom bobot dan tanda untuk sebuah contoh penerimaan jurusan kampus.</p>
  <h4>Batas Cakupan</h4><p>Template audit manual.</p>
  <h4>Keterkaitan</h4><p>Menjadi pegangan ringkas saat membaca laporan multi-kelompok.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan baris Total ketika menyajikan data dari beberapa cabang atau divisi.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa asumsi tersembunyi (penyatuan kategori)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pengelompokan yang terlalu kasar atau tidak relevan juga dapat menyembunyikan pola nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah dua kelompok yang digabung memang memiliki mekanisme sebanding.</p>
  <h4>Poin bahasan</h4><p>Heterogenitas antar-kelompok; larangan menggabung angka dari populasi berbeda tanpa catatan bobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Agregasi data dari stratum heterogen tanpa pembobotan standar berisiko memunculkan bias komposisi (<em>composition bias</em>) (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa rasio ukuran kelompok $w_i$ sebelum menyimpulkan perbandingan antar-unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan tingkat kelulusan dua cabang sekolah tanpa memisahkan kelas reguler dan kelas akselerasi dapat mengacaukan peringkat jika proporsi kelasnya jauh berbeda. Latihan: sebutkan satu variabel pembaur tersembunyi yang mungkin muncul saat membandingkan tingkat keterlambatan dua rute transportasi.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 sebelum bab penutup tentang nilai harapan (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa jumlah kasus yang lebih besar otomatis menghilangkan bias komposisi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Harapan bukan jaminan</h2></summary>

<p><strong>Catatan:</strong> Membedakan nilai harapan jangka panjang $E[X]$ dari hasil satu kali main agar pembaca tidak menyalahartikan rata-rata sebagai kepastian.</p>

  <details>
  <summary><h3>A. Harapan jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan nilai harapan sebagai pusat massa distribusi peluang pada banyak pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $E[X]=\sum x_i p_i$ untuk permainan diskrit sederhana.</p>
  <h4>Poin bahasan</h4><p>Rata-rata tertimbang seluruh nilai mungkin; makna "jangka panjang" pada banyak pengulangan independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harapan peubah acak diskrit $X$ ialah $E[X]=\sum_i x_i P(X=x_i)$, yang mungkin tidak pernah muncul sebagai satu nilai hasil pun (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan setiap kemungkinan nilai uang/skor dengan peluangnya, lalu jumlahkan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dadu adil, $E[X]=(1+2+3+4+5+6)/6=3{,}5$, padahal mata $3{,}5$ tidak pernah muncul pada satu lemparan pun; pada permainan berbiaya Rp5.000 yang memberi keuntungan bersih +Rp30.000 bila keluar mata $6$ dan rugi $-$Rp5.000 selainnya, $E[\text{bersih}]=(1/6)(30.000)-(5/6)(5.000)\approx +$Rp833,33 per main. Latihan: hitung ulang jika hadiah Rp30.000 bersifat kotor (untung bersih +Rp25.000), yang menghasilkan tepat Rp0 (permainan adil).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada makna konseptual; varians dan momen lanjut dipelajari di Cabang 02.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh kajian salah tafsir ke pengambilan keputusan finansial/risiko dasar.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan "berarti sekali main pasti mendapat tepat nilai $E[X]$".</p>
  </details>

  <details>
  <summary><h3>B. Contoh undian berhadiah dan asuransi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai harapan negatif bagi pembeli tiket undian dan positif bagi perusahaan asuransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan $E[X]$ bersih pembeli tiket undian terhadap premi asuransi.</p>
  <h4>Poin bahasan</h4><p>Undian: tiket Rp10.000, $10.000$ tiket, 1 hadiah Rp50 juta + 10 hadiah Rp500 ribu; $E[\text{bersih}]=-$Rp4.500. Asuransi: premi Rp1,2 juta, rugi Rp100 juta peluang $0{,}8\%$; $E[\text{perusahaan}]=+$Rp400 ribu.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai harapan bersih permainan ialah $E[\text{hadiah}]-\text{biaya tiket}$; jika bernilai negatif, rata-rata hasil jangka panjang merugi (Ross, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan (nilai hadiah $\times$ jumlah hadiah) lalu bagi total tiket untuk memperoleh nilai harapan kotor, kemudian kurangkan harga tiket.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: total hadiah undian $=50.000.000 + 5.000.000 =$ Rp55.000.000 untuk $10.000$ tiket, sehingga harapan kotor Rp5.500 dan harapan bersih $-$Rp4.500 per tiket. Pada sisi asuransi, klaim harapan $=0{,}008\times 100.000.000=$ Rp800.000 sehingga premi Rp1.200.000 memberi laba harapan Rp400.000 per polis. Latihan: hitung berapa harga tiket maksimum agar undian bersifat adil ($E=0$).</p>
  <h4>Batas Cakupan</h4><p>Contoh ilustratif; bukan produk keuangan nyata.</p>
  <h4>Keterkaitan</h4><p>Memakai perhitungan nilai harapan Bab 20.A dalam dua konteks sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan biaya tiket saat menghitung keuntungan bersih undian.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa harapan satu kali main (risiko kebangkrutan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pemain tidak selalu rasional mengambil taruhan bernilai harapan positif bila risikonya terlalu besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua opsi dengan $E[X]$ sama atau lebih tinggi tetapi konsekuensi gagal berbeda.</p>
  <h4>Poin bahasan</h4><p>Asimetri antara rata-rata dan risiko hancur (<em>ruin</em>); ketimpangan peluang menang sangat kecil lawan kalah hampir pasti.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan tunggal yang tidak dapat diulang tidak hanya bergantung pada $E[X]$, melainkan juga pada penyebaran hasil dan kemampuan menanggung rugi terbesar (Kahneman, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga angka bersama-sama: $E[X]$, peluang rugi ($P(X\lt 0)$), dan kerugian terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: taruhan "peluang $90\%$ untung Rp100 juta, peluang $10\%$ rugi Rp800 juta" memiliki $E[X]=90-80=+$Rp10 juta (positif!), tetapi satu kali gagal langsung menghapus aset Rp800 juta. Latihan: bandingkan dua permainan dengan $E[X]=+$Rp100 ribu: (A) pasti dapat Rp100 ribu, (B) $50\%$ dapat Rp1,2 juta dan $50\%$ rugi Rp1 juta.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; teori utilitas von Neumann–Morgenstern di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa orang tetap membeli asuransi meskipun $E[X]$ bersihnya negatif bagi pembeli.</p>
  <h4>Kesalahan umum</h4><p>Menilai semua taruhan dengan $E[X]\gt 0$ selalu aman diikuti dalam satu kali percobaan.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan batas tafsiran (paradoks St. Petersburg singkat)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan contoh klasik ketika $E[X]=\infty$ namun tak seorang pun mau membayar besar untuk ikut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa rata-rata tak hingga tetap tidak sepadan dengan modal besar pada permainan koin berlipat ganda.</p>
  <h4>Poin bahasan</h4><p>Hadiah $2^k$ pada gambar pertama di lemparan ke-$k$; setiap suku $(1/2^k)(2^k)=1$; jumlah tak hingga namun peluang hadiah besar sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Paradoks St. Petersburg menunjukkan bahwa nilai harapan teoretis $\sum_{k=1}^\infty 1 = \infty$ gagal mencerminkan nilai praktis akibat keterbatasan dana kasino dan utilitas marjinal menurun (Grinstead &amp; Snell, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai harapan bila permainan dibatasi maksimal $M=10$ lemparan (masing-masing suku bernilai $1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hadiah dibatasi hingga lemparan ke-$10$ (maksimal $2^{10}=1.024$), nilai harapan terpotong turun drastis dari $\infty$ menjadi tepat $10$ satuan (karena $10$ suku masing-masing bernilai $1$). Latihan: hitung nilai harapan terpotong untuk batas $M=20$ lemparan ($20$ satuan).</p>
  <h4>Batas Cakupan</h4><p>Versi singkat tanpa fungsi utilitas logaritmik Daniel Bernoulli.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian paradoks klasik dengan contoh paling terkenal mengenai nilai harapan.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai harapan tak hingga berarti pemain pasti menang sangat besar dalam beberapa kali main.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat nilai harapan beserta tiga pendamping wajib</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar pelaporan risiko agar tidak menyesatkan pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan $E[X]$, peluang hasil negatif, nilai median/modus, dan skenario terburuk dalam satu catatan ringkas.</p>
  <h4>Poin bahasan</h4><p>Empat serangkai ringkas: harapan, peluang rugi, nilai tengah, batas bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan keputusan probabilistik yang lengkap mendampingi $E[X]$ dengan ukuran sebaran dan ekor distribusi guna menghindari ilusi kepastian (Blitzstein &amp; Hwang, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat keempat indikator secara berdampingan pada setiap analisis undian, proyek, atau keputusan risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: catatan lengkap untuk undian Bab 20.B: $E[\text{bersih}]=-$Rp4.500; peluang rugi penuh $=99{,}89\%$ ($9.989/10.000$); median $= -$Rp10.000; hasil terburuk $= -$Rp10.000. Latihan: lengkapi empat serangkai tersebut untuk permainan dadu Bab 20.A.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 20 bab Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan Buku 06 sebelum berlanjut ke Cabang 02 (Variabel Acak Diskrit, Buku 07).</p>
  <h4>Kesalahan umum</h4><p>Mengutip satu angka nilai harapan saja saat melaporkan peluang proyek atau undian.</p>
  </details>

</details>

<h2>Daftar Rujukan</h2>

<ol>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC.</li>
  <li>Grinstead, C. M., &amp; Snell, J. L. (2012). <em>Introduction to Probability</em> (2nd rev. ed.). American Mathematical Society.</li>
  <li>Kahneman, D. (2011). <em>Thinking, Fast and Slow</em>. Farrar, Straus and Giroux.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (10th ed.). Pearson.</li>
  <li>Tversky, A., &amp; Kahneman, D. (1983). Extensional versus intuitive reasoning: The conjunction fallacy in probability judgment. <em>Psychological Review</em>, 90(4), 293–315.</li>
</ol>
