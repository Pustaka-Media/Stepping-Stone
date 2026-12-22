<h1>Hukum Sinus: Kasus Ambigu dan Penyelesaian Segitiga</h1>

<p><strong>Identitas Buku:</strong> Bidang 01 (Matematika) | Cabang: 14. Trigonometri | Rumpun: 04. Segitiga dan Aplikasi Bidang | Nomor: Buku 16 | Level: Menengah–Lanjut (SMA Akhir / Tahun Pertama Universitas) | Bahasa: Indonesia baku.</p>
<p><strong>Batas Cakupan Buku:</strong> Mencakup pembuktian hukum sinus pada segitiga bidang Euclidean (lancip, siku-siku, tumpul), konfigurasi AAS dan ASA, analisis penuh kasus ambigu SSA (0, 1, dan 2 solusi), hukum sinus diperluas ($2R$), strategi pemecahan soal cerita navigasi serta pengukuran lahan miring, dan protokol verifikasi hasil. Hukum kosinus, rumus luas segitiga ($\frac{1}{2}ab\sin C$ dan Heron) dibahas di Buku 17; vektor bidang dan produk titik dibahas di Buku 18; perbandingan segitiga siku-siku dasar merujuk Buku 02; trigonometri bola dibahas di kelompok 05.</p>

<h2>Daftar Bab Buku 16</h2>
<ol>
<li>Bab 1: Gagasan Hukum Sinus dan Kesebandingan Sisi–Sudut</li>
<li>Bab 2: Pembuktian Formal Hukum Sinus</li>
<li>Bab 3: Hubungan Urutan Sisi, Sudut, dan Ketaksamaan</li>
<li>Bab 4: Penyelesaian Segitiga AAS (Sudut–Sudut–Sisi)</li>
<li>Bab 5: Penyelesaian Segitiga ASA (Sudut–Sisi–Sudut)</li>
<li>Bab 6: Pengenalan Kasus Ambigu SSA</li>
<li>Bab 7: Menguji Banyak Solusi pada Kasus Ambigu</li>
<li>Bab 8: Jari-Jari Lingkaran Luar dan Hukum Sinus Diperluas</li>
<li>Bab 9: Tabel Keputusan dan Strategi Kasus Penyelesaian</li>
<li>Bab 10: Kesalahan Umum dalam Penerapan Hukum Sinus</li>
<li>Bab 11: Latihan Terstruktur Susunan Sudut–Sisi–Sudut</li>
<li>Bab 12: Latihan Terstruktur Kasus Ambigu SSA</li>
<li>Bab 13: Soal Cerita Navigasi dan Jarak Dua Kapal</li>
<li>Bab 14: Menaksir Banyak Segitiga yang Mungkin</li>
<li>Bab 15: Hukum Sinus dan Pengukuran Lapangan</li>
<li>Bab 16: Gabungan Hukum Sinus dan Teorema Pythagoras</li>
<li>Bab 17: Protokol Pemeriksaan dan Verifikasi Hasil</li>
<li>Bab 18: Segitiga Sembarang, Skala, dan Perancangan Model</li>
<li>Bab 19: Kajian Kasus Komprehensif Pengukuran Lahan Miring</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Hukum Sinus dan Kesebandingan Sisi–Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi geometris bahwa panjang sisi segitiga berbanding lurus dengan sinus sudut di hadapannya melalui observasi numerik, uji kelayakan sudut, dan pembingkaian ruang lingkup segitiga bidang.</p>
  <details>
  <summary><h3>A. Intuisi kesebandingan sisi terhadap sinus sudut lawan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah intuisi kesebandingan sisi terhadap sinus sudut lawan dalam rangkaian gagasan hukum sinus dan kesebandingan sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan pembesaran sudut dalam segitiga lancip dengan pertambahan panjang sisi di hadapannya secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Uji numerik $\sin A$, $\sin B$, $\sin C$ terhadap $a,b,c$ pada segitiga bukan siku-siku; kegagalan anggapan kesebandingan linear sisi terhadap besar sudut derajat; motivasi munculnya fungsi sinus sebagai pengukur buka sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga $ABC$ dengan sudut $A,B,C \in (0^\circ, 180^\circ)$ dan sisi $a=BC$, $b=CA$, $c=AB$ dalam satuan panjang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nisbah $a/\sin A$, $b/\sin B$, $c/\sin C$; bandingkan terhadap nisbah palsu $a/A$ menggunakan tiga sudut $30^\circ, 60^\circ, 90^\circ$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga $30^\circ\text{--}60^\circ\text{--}90^\circ$ dengan $a=5$, $b=5\sqrt{3}\approx 8{,}660$, $c=10$: peroleh $a/\sin 30^\circ = b/\sin 60^\circ = c/\sin 90^\circ = 10$, sedangkan $a/30=0{,}167 \neq c/90=0{,}111$. Latihan: ulangi pada segitiga $45^\circ\text{--}45^\circ\text{--}90^\circ$ dengan kaki $7\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya intuisi awal segitiga bidang Euclidean; pembuktian formal ditangguhkan ke Bab 2 dan perbandingan siku-siku dasar merujuk Buku 02.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: fungsi sinus pada lingkaran satuan dan sudut segitiga (Buku 02, Buku 05); menopang derivasi formal pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan besar sudut dari $30^\circ$ ke $60^\circ$ otomatis menggandakan panjang sisi di hadapannya.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi pelabelan titik sudut dan sisi lawan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konvensi pelabelan titik sudut dan sisi lawan dalam rangkaian gagasan hukum sinus dan kesebandingan sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan notasi baku segitiga $ABC$ sehingga pasangan $(a,A)$, $(b,B)$, dan $(c,C)$ selalu konsisten saat menyusun proporsi.</p>
  <h4>Poin bahasan</h4><p>Aturan huruf kapital untuk sudut dan huruf kecil di hadapannya; orientasi berlawanan arah jarum jam pada diagram teknik; identifikasi sisi apit versus sisi lawan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul $A,B,C$; sudut interior $\alpha=\angle BAC$, $\beta=\angle ABC$, $\gamma=\angle ACB$; ruas $a=\overline{BC}$, $b=\overline{CA}$, $c=\overline{AB}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan tabel pasangan: tulis tiga pasangan berindeks $(a,A),(b,B),(c,C)$, cek jumlah $A+B+C=180^\circ$, tandai nilai diketahui vs dicari [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $\triangle PQR$ dengan $PQ=14\text{ m}$, $\angle P=42^\circ$, $\angle R=67^\circ$; petakan $r=14$, $q$ berhadapan dengan $Q=71^\circ$, $p$ berhadapan dengan $P=42^\circ$. Latihan: labeli $\triangle KLM$ jika $KM=9{,}2$, $\angle L=112^\circ$, $\angle K=29^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada segitiga tak-merosot ($a,b,c \gt 0$ dan setiap sudut positif murni ($A,B,C \gt 0^\circ$)); segitiga sferis dibahas di kelompok 05.</p>
  <h4>Keterkaitan</h4><p>Menopang semua penurunan dan sketsa dari Bab 2 sampai Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang $PQ$ sebagai sisi lawan $\angle P$ padahal $PQ$ berhadapan dengan $\angle R$.</p>
  </details>
  <details>
  <summary><h3>C. Uji numerik pada segitiga Pythagoras 6–8–10</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji numerik pada segitiga pythagoras 6–8–10 dalam rangkaian gagasan hukum sinus dan kesebandingan sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesetaraan tiga nisbah sinus secara eksplisit pada segitiga siku-siku berskala 6–8–10.</p>
  <h4>Poin bahasan</h4><p>Menghitung $\sin A=6/10$, $\sin B=8/10$, $\sin C=1$; mengamati munculnya konstanta nisbah sebesar sisi miring $10$.</p>
  <h4>Definisi &amp; notasi</h4><p>Triple Pythagoras $(6,8,10)$ dengan $C=90^\circ$, $\sin A=0{,}6$, $\sin B=0{,}8$, $\sin 90^\circ=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $a/\sin A = 6/0{,}6$, $b/\sin B = 8/0{,}8$, $c/\sin C = 10/1$; pastikan ketiga hasil identik sebesar $10$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segitiga $5\text{--}12\text{--}13$: hitung $\sin A=5/13$, $\sin B=12/13$, sehingga $a/\sin A=b/\sin B=c/\sin C=13$. Latihan: buktikan pola sama pada segitiga $9\text{--}12\text{--}15$.</p>
  <h4>Batas Cakupan</h4><p>Hanya verifikasi khusus segitiga siku-siku; tidak membuktikan keberlakuan untuk segitiga tumpul.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasio siku-siku Buku 02 dengan konstanta $2R$ pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\sin A$ terlalu awal menjadi $0{,}6$ setelah mengambil $\arcsin$ lalu membandingkan $6{,}02$ dengan $6{,}00$.</p>
  </details>
  <details>
  <summary><h3>D. Validasi sudut tumpul dan sifat suplemen sinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah validasi sudut tumpul dan sifat suplemen sinus dalam rangkaian gagasan hukum sinus dan kesebandingan sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca memakai identitas $\sin(180^\circ-\theta)=\sin\theta$ saat salah satu sudut segitiga melebihi $90^\circ$.</p>
  <h4>Poin bahasan</h4><p>Tanda positif sinus di kuadran II; keterbatasan $\arcsin$ yang hanya mengembalikan kuadran I; potensi dua sudut bagi nilai sinus yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi balikan utama $\arcsin: [-1,1] \to [-90^\circ, 90^\circ]$; sudut lancip $\theta$ dan suplemennya $180^\circ-\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat $\sin\theta=k \in (0,1)$, daftar kedua kandidat $\theta_1=\arcsin(k)$ dan $\theta_2=180^\circ-\theta_1$, lalu saring dengan batas jumlah sudut segitiga [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\sin B=0{,}7660$, maka $B_1\approx 50^\circ$ dan $B_2\approx 130^\circ$. Jika $A=35^\circ$, keduanya memenuhi $A+B \lt 180^\circ$. Latihan: uji kedua kandidat untuk $\sin B=0{,}8192$ bila $A=115^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyelesaikan seluruh algoritma SSA; fokus pada sifat sinus kuadran II sebagai fondasi Bab 6–7.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke kasus ambigu pada Bab 6 dan pemeriksaan hasil Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyangka keluaran kalkulator $\arcsin(k)$ adalah satu-satunya sudut segitiga yang mungkin.</p>
  </details>
  <details>
  <summary><h3>E. Merumuskan batas pemakaian dan peta buku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan batas pemakaian dan peta buku dalam rangkaian gagasan hukum sinus dan kesebandingan sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria kapan hukum sinus merupakan alat paling langsung dibanding hukum kosinus atau Pythagoras.</p>
  <h4>Poin bahasan</h4><p>Identifikasi konfigurasi data diketahui: ASA, AAS, SSA (domain buku ini) vs SAS dan SSS (Buku 17); ringkasan struktur 19 bab.</p>
  <h4>Definisi &amp; notasi</h4><p>Singkatan konfigurasi: A (sudut/angle), S (sisi/side); tiga nilai bebas dengan minimal satu sisi agar ukuran segitiga unik secara skala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagram keputusan awal: apakah ada satu pasangan $(sisi, sudut lawan)$ diketahui? Jika ya, pilih hukum sinus; jika tidak, cek apakah data SAS/SSS [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=40^\circ, B=65^\circ, c=12$: sudut $C=75^\circ$ memberi pasangan $(c,C)$, cocok untuk hukum sinus. Latihan: klasifikasikan 5 kombinasi data segitiga ke dalam kelompok hukum sinus vs Buku 17.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan hukum kosinus atau rumus luas Heron; keduanya dialihkan penuh ke Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan strategi pada Bab 9 (tabel kasus) dan Bab 15–19.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menerapkan hukum sinus langsung pada data tiga sisi $(7,8,9)$ tanpa mencari satu sudut terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pembuktian Formal Hukum Sinus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pembuktian deduktif hukum sinus pada segitiga lancip, siku-siku, maupun tumpul menggunakan garis tinggi, sekaligus menegaskan syarat penyebut tak nol.</p>
  <details>
  <summary><h3>A. Penurunan garis tinggi pada segitiga lancip</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penurunan garis tinggi pada segitiga lancip dalam rangkaian pembuktian formal hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $\frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c}$ pada segitiga dengan seluruh sudut kurang dari $90^\circ$.</p>
  <h4>Poin bahasan</h4><p>Konstruksi garis tinggi $h_c$ dari $C$ tegak lurus ke sisi $AB$; dua segitiga siku-siku internal; penyamaan dua ekspresi $h_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaki tinggi $D$ berada pada ruas terbuka $\overline{AB}$; panjang $h_c=CD$, $h_c=b\sin A=a\sin B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $b\sin A=a\sin B$, bagi kedua ruas dengan $ab$ (sah karena $a,b \gt 0$) hingga diperoleh $\frac{\sin A}{a}=\frac{\sin B}{b}$; ulangi untuk tinggi $h_a$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pada segitiga lancip $A=50^\circ, B=62^\circ, C=68^\circ, c=15$: $a\approx 12{,}393$, $b\approx 14{,}284$, tinggi $h_c\approx 10{,}942$ dari kedua rumus. Latihan: tulis langkah serupa untuk tinggi $h_b$ dari titik $B$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup segitiga lancip; kaki tinggi di luar sisi ditangani pada Subbab B.</p>
  <h4>Keterkaitan</h4><p>Memperluas verifikasi numerik Bab 1 menjadi teorema umum segitiga lancip.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $h_c$ selalu membagi sisi $c$ menjadi dua bagian sama panjang.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan garis tinggi pada segitiga tumpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penurunan garis tinggi pada segitiga tumpul dalam rangkaian pembuktian formal hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hukum sinus tetap sah ketika salah satu sudut melebihi $90^\circ$ dan kaki tinggi jatuh di perpanjangan sisi.</p>
  <h4>Poin bahasan</h4><p>Perpanjangan ruas $AB$ melampaui $A$; sudut luar pelurus $\angle CAD=180^\circ-A$; identitas $\sin(180^\circ-A)=\sin A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik proyeksi $D$ pada garis $\overleftrightarrow{AB}$ di luar segmen $\overline{AB}$; $h_c=b\sin(180^\circ-A)=b\sin A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan $h_c=b\sin(180^\circ-A)=b\sin A$ dan $h_c=a\sin B$; simpulkan $a/\sin A=b/\sin B$ tetap berlaku tanpa tanda negatif [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga tumpul dengan $A=122^\circ, b=10, B=28^\circ$: $h_c=10\sin 58^\circ\approx 8{,}480=10\sin 122^\circ$, menghasilkan $a=h_c/\sin 28^\circ\approx 18{,}063$. Latihan: ulangi pembuktian dengan memanjangkan sisi $BC$.</p>
  <h4>Batas Cakupan</h4><p>Khusus kasus sudut tumpul di bidang Euclidean; tidak membahas geometri hiperbolik atau bola.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembuktian Subbab A sehingga mencakup seluruh segitiga tak-merosot.</p>
  <h4>Kesalahan umum</h4><p>Menaruh tanda minus pada $\sin(180^\circ-A)$ seperti kekeliruan yang terjadi pada fungsi kosinus.</p>
  </details>
  <details>
  <summary><h3>C. Konsolidasi tiga kasus segitiga dalam satu teorema</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konsolidasi tiga kasus segitiga dalam satu teorema dalam rangkaian pembuktian formal hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pembuktian lancip, siku-siku, dan tumpul menjadi satu pernyataan teorema yang lengkap dan presisi.</p>
  <h4>Poin bahasan</h4><p>Trikotomi sudut $A \lt 90^\circ$, $A=90^\circ$, $A \gt 90^\circ$; kesetaraan bentuk rasio langsung dan bentuk terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Hukum Sinus: $\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C} \iff \frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun bukti terpadu tiga kasus, pastikan penyebut $\sin A,\sin B,\sin C \gt 0$ dan $a,b,c \gt 0$ tercantum sebagai hipotesis wajib [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga $(A,B,C)=(110^\circ,30^\circ,40^\circ)$ dengan $b=8$: diperoleh $2R=8/\sin 30^\circ=16$, $a=16\sin 110^\circ\approx 15{,}035$, $c=16\sin 40^\circ\approx 10{,}285$, sehingga $\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}=16$ dan bentuk terbalik $\frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c}=0{,}0625$. Latihan: buktikan kesetaraan bentuk $\frac{a}{b}=\frac{\sin A}{\sin B}$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa membahas pembuktian melalui determinan atau produk silang vektor (ranah Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan teorema tunggal untuk semua bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat $0^\circ \lt A,B,C \lt 180^\circ$ sehingga pembagian oleh $\sin 0^\circ$ atau $\sin 180^\circ$ tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>D. Bukti alternatif melalui luas berbingkai sinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bukti alternatif melalui luas berbingkai sinus dalam rangkaian pembuktian formal hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara ringkas memperoleh hukum sinus dengan menyamakan tiga bentuk luas segitiga tanpa memonopoli topik luas Buku 17.</p>
  <h4>Poin bahasan</h4><p>Menggunakan luas yang sama $L$ dari tiga pasangan sisi-sudut apit; pembagian oleh $\frac{1}{2}abc$.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi bantu $\frac{1}{2}bc\sin A=\frac{1}{2}ca\sin B=\frac{1}{2}ab\sin C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi ketiga ekspresi oleh $\frac{1}{2}abc$ ($a,b,c \gt 0$) hingga langsung diperoleh $\frac{\sin A}{a}=\frac{\sin B}{b}=\frac{\sin C}{c}$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a=7,b=9,c=11$, tunjukkan pembagi $\frac{1}{2}(7)(9)(11)=346{,}5$ mereduksi kesamaan tinggi menjadi hukum sinus dalam dua baris. Latihan: turunkan kembali bentuk terbalik $a/\sin A=b/\sin B$.</p>
  <h4>Batas Cakupan</h4><p>Rumus luas segitiga hanya dipakai sebagai jembatan pembuktian; aplikasi perhitungan luas disimpan di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan aljabar rasional Buku 14 dengan sifat tinggi Subbab A–B.</p>
  <h4>Kesalahan umum</h4><p>Membagi oleh $abc$ tanpa memastikan segitiga tidak merosot ($a,b,c \neq 0$).</p>
  </details>
  <details>
  <summary><h3>E. Memilih bentuk pecahan untuk meminimalkan galat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih bentuk pecahan untuk meminimalkan galat dalam rangkaian pembuktian formal hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pemilihan bentuk hukum sinus yang menempatkan besaran tak diketahui di pembilang.</p>
  <h4>Poin bahasan</h4><p>Efisiensi aljabar: gunakan $a/\sin A$ saat mencari sisi, dan $\sin A/a$ saat mencari sudut; kontrol galat pembulatan kalkulator.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk sisi: $x=k\sin\theta$; bentuk sudut: $\sin\theta=x/k$ dengan $k=a/\sin A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan aturan dua langkah: simpan konstanta $k$ penuh di memori kalkulator, kalikan atau bagi tanpa membulatkan antara [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $b=12{,}4$, $B=48^\circ$, $C=63^\circ$: hitung $c=12{,}4\cdot\frac{\sin 63^\circ}{\sin 48^\circ}\approx 14{,}866$ (memakai memori penuh vs pembulatan $k\approx 16{,}69$ yang memberi $14{,}87$). Latihan: bandingkan galat absolut pada $a=85, A=32^\circ, B=118^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya presisi komputasi skalar dasar; analisis galat propagasi diferensial tidak diuraikan mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penulisan perhitungan pada Bab 4, 5, 11, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\sin 48^\circ$ ke dua desimal ($0{,}74$) sebelum melakukan pembagian sehingga hasil meleset lebih dari $0{,}5\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Hubungan Urutan Sisi, Sudut, dan Ketaksamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan hukum sinus dengan sifat ketaksamaan segitiga serta monotonisitas fungsi sinus untuk memvalidasi kelayakan data sebelum perhitungan dimulai.</p>
  <details>
  <summary><h3>A. Monotonisitas urutan sisi lawan terhadap besar sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah monotonisitas urutan sisi lawan terhadap besar sudut dalam rangkaian hubungan urutan sisi, sudut, dan ketaksamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa sisi terpanjang selalu berhadapan dengan sudut terbesar dan sisi terpendek berhadapan dengan sudut terkecil.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian urutan $A \lt B \lt C \iff a \lt b \lt c$; hati-hati karena $\sin$ tidak monoton naik di seluruh $(0^\circ,180^\circ)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Implikasi: jika $C \gt 90^\circ$ maka $A+B \lt 90^\circ$, sehingga $A \lt 90^\circ \lt C$ dan $A \lt 180^\circ-C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kasus tumpul dengan membandingkan $A$ terhadap $180^\circ-C$: karena $A+B+C=180^\circ$ dan $B \gt 0$, maka $A \lt 180^\circ-C$, sehingga $\sin A \lt \sin(180^\circ-C)=\sin C$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga $(A,B,C)=(25^\circ,35^\circ,120^\circ)$ memiliki $\sin 25^\circ\approx 0{,}423 \lt \sin 35^\circ\approx 0{,}574 \lt \sin 120^\circ\approx 0{,}866$, konsisten dengan $a \lt b \lt c$. Latihan: buktikan urutan jika $A=15^\circ, B=40^\circ, C=125^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian aksiomatik ketaksamaan sudut luar dari geometri Euclid; memakai hukum sinus sebagai alat pembuktian ringkas.</p>
  <h4>Keterkaitan</h4><p>Menjadi filter logika wajib pada Bab 10 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan $A \lt C \implies \sin A \lt \sin C$ tanpa memeriksa kemungkinan $A+C \ge 180^\circ$.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir rasio panjang sisi dari rasio sinus sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menaksir rasio panjang sisi dari rasio sinus sudut dalam rangkaian hubungan urutan sisi, sudut, dan ketaksamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan $a:b:c$ langsung dari $\sin A:\sin B:\sin C$ tanpa mengetahui panjang aktual satu pun sisi.</p>
  <h4>Poin bahasan</h4><p>Kelas kesebangunan AAA; invariansi rasio sisi terhadap penskalaan; konversi bentuk eksak sudut istimewa.</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi rangkap $a:b:c = \sin A:\sin B:\sin C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai sinus eksak atau desimal 5 angka lalu sederhanakan dengan faktor persekutuan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segitiga $30^\circ\text{--}45^\circ\text{--}105^\circ$: $a:b:c = \frac{1}{2}:\frac{\sqrt{2}}{2}:\frac{\sqrt{6}+\sqrt{2}}{4} = 2:2\sqrt{2}:\sqrt{6}+\sqrt{2}$. Latihan: tentukan rasio sisi segitiga $45^\circ\text{--}60^\circ\text{--}75^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghasilkan perbandingan ukuran, bukan nilai mutlak panjang tanpa satu sisi referensi.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada Bab 18 untuk desain model skala dan pemetaan.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan $a:b:c$ menjadi rasio derajat $30:45:105 = 2:3:7$.</p>
  </details>
  <details>
  <summary><h3>C. Hukum sinus dan ketaksamaan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah hukum sinus dan ketaksamaan segitiga dalam rangkaian hubungan urutan sisi, sudut, dan ketaksamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan syarat $a+b \gt c$ ke dalam bentuk trigonometri $\sin A+\sin B \gt \sin C$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $a=2R\sin A$; identifikasi data mustahil dari sudut atau sisi yang melanggar ketaksamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketaksamaan sinus: $\sin A+\sin B \gt \sin C$ untuk $A+B+C=180^\circ$ dengan $A,B,C \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan dari $a+b \gt c$ dengan membagi oleh konstanta positif $k=a/\sin A$; terapkan sebagai uji pra-perhitungan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $A=10^\circ, B=20^\circ, C=150^\circ$: $\sin 10^\circ+\sin 20^\circ\approx 0{,}5157 \gt \sin 150^\circ=0{,}5000$ (sah tipis). Latihan: uji ketaksamaan sinus untuk $A=5^\circ, B=15^\circ, C=160^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketaksamaan segitiga umum pada ruang metrik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kasus tanpa solusi pada Bab 6–7 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua tiga bilangan positif selalu bisa menjadi panjang sisi segitiga hanya karena $A+B+C=180^\circ$.</p>
  </details>
  <details>
  <summary><h3>D. Batas nilai konstanta nisbah dan domain arcsin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah batas nilai konstanta nisbah dan domain arcsin dalam rangkaian hubungan urutan sisi, sudut, dan ketaksamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas atas dan bawah sisi terhadap konstanta $k=a/\sin A$ agar nilai $\sin B$ tetap di interval $(0,1]$.</p>
  <h4>Poin bahasan</h4><p>Syarat $\frac{b\sin A}{a} \le 1$; makna geometris saat rasio tepat sama dengan $1$ (sudut siku-siku).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta $k=a/\sin A \ge \max(a,b,c)$ untuk setiap segitiga bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $s=\frac{b\sin A}{a}$: jika $s \gt 1$ tolak data; jika $s=1$ tetapkan $B=90^\circ$; jika $0 \lt s \lt 1$ lanjutkan ke uji suplemen [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $a=10, A=30^\circ$ maka $k=20$. Sisi $b$ tak mungkin melebihi $20$; jika $b=20$ maka $B=90^\circ$, jika $b=21$ maka $\sin B=1{,}05 \gt 1$ (mustahil). Latihan: tentukan batas maksimum $c$ jika $a=14, A=42^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas aljabar sinus; klasifikasi jumlah segitiga lengkap diberikan pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus saringan inti dalam algoritma kasus ambigu Bab 6 dan 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pesan Math Error kalkulator saat $\sin B \gt 1$ lalu mengganti angka mendekati $1$.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi cepat data segitiga tak-valid</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah identifikasi cepat data segitiga tak-valid dalam rangkaian hubungan urutan sisi, sudut, dan ketaksamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai daftar periksa 4 langkah guna menolak soal segitiga cacat sebelum menjalankan hukum sinus.</p>
  <h4>Poin bahasan</h4><p>Uji jumlah sudut $\lt 180^\circ$; uji ketaksamaan sisi; uji pasangan tumpul; uji rasio sinus $\le 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat syarat validitas: (i) $A,B,C \gt 0$; (ii) $A+B+C=180^\circ$; (iii) $a+b \gt c$; (iv) $b\sin A \le a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan uji berurutan dari langkah tercepat hingga numerik; catat syarat pertama yang dilanggar sebagai alasan penolakan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Data $A=95^\circ, a=8, b=11$: langsung ditolak di langkah (iii) karena sudut tumpul harus menghadap sisi terbesar ($a \gt b$). Latihan: audit 4 set data cacat untuk menentukan syarat yang gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus batas merosot (kolinear) dalam perhitungan praktis survei.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai gerbang pembuka pada Bab 9, 10, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan hukum sinus pada $A=110^\circ, B=80^\circ, a=5$ tanpa menyadari $A+B=190^\circ \gt 180^\circ$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penyelesaian Segitiga AAS (Sudut–Sudut–Sisi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur standar menyelesaikan segitiga ketika dua sudut dan satu sisi di luar apitan kedua sudut tersebut diketahui.</p>
  <details>
  <summary><h3>A. Pengenalan struktur data AAS dan keunikan solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengenalan struktur data AAS dan keunikan solusi dalam rangkaian penyelesaian segitiga AAS (sudut–sudut–sisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi AAS dari ASA dan membuktikan mengapa AAS selalu menghasilkan tepat satu segitiga (bila jumlah dua sudut $\lt 180^\circ$).</p>
  <h4>Poin bahasan</h4><p>Urutan elemen berputar pada keliling segitiga; penentuan otomatis sudut ketiga $C=180^\circ-(A+B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi AAS: diketahui $(A,B,a)$ atau $(A,B,b)$; syarat eksistensi $A+B \lt 180^\circ$ dan $a \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: cek $A+B \lt 180^\circ$. Langkah 2: hitung $C$. Langkah 3: pakai pasangan $(a,A)$ untuk $b$ dan $c$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga $A=38^\circ, B=74^\circ, a=18\text{ cm}$: $C=68^\circ$; $b=18\sin 74^\circ/\sin 38^\circ\approx 28{,}104\text{ cm}$; $c=18\sin 68^\circ/\sin 38^\circ\approx 27{,}108\text{ cm}$. Latihan: selesaikan $A=52^\circ, C=61^\circ, c=24\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya segitiga dengan dua sudut dalam derajat/radian dan satu sisi non-apit; ASA diuraikan terpisah di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kerangka keputusan Bab 1/E menuju penerapan langsung pertama.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira sisi diketahui diapit kedua sudut sehingga memakai sudut ketiga sebagai lawan sisi awal.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma perhitungan sisi kedua dan ketiga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah algoritma perhitungan sisi kedua dan ketiga dalam rangkaian penyelesaian segitiga AAS (sudut–sudut–sisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan bentuk sisi hukum sinus secara berurutan tanpa bergantung pada hasil pembulatan sisi antara.</p>
  <h4>Poin bahasan</h4><p>Menghitung $b$ dan $c$ masing-masing dari pasangan asli $(a,A)$ agar tidak terjadi akumulasi galat.</p>
  <h4>Definisi &amp; notasi</h4><p>$b = \frac{a\sin B}{\sin A}$ dan $c = \frac{a\sin(180^\circ-A-B)}{\sin A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan konstanta asli $a/\sin A$ untuk kedua sisi; hindari mencari $c$ melalui $b/\sin B$ bila $b$ sudah dibulatkan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $B=26^\circ, C=112^\circ, b=14{,}5\text{ m}$: $A=42^\circ$, $a=14{,}5\sin 42^\circ/\sin 26^\circ\approx 22{,}133\text{ m}$, $c=14{,}5\sin 112^\circ/\sin 26^\circ\approx 30{,}668\text{ m}$. Latihan: hitung $a,b$ untuk $A=118^\circ, B=34^\circ, c=9{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komputasi bidang Euclidean; satuan derajat/radian wajib konsisten.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan verifikasi silang terhadap proyeksi Pythagoras pada Bab 16 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai mode radian pada kalkulator saat memasukkan angka derajat seperti $38^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. AAS dengan sudut tumpul diketahui</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah AAS dengan sudut tumpul diketahui dalam rangkaian penyelesaian segitiga AAS (sudut–sudut–sisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan segitiga AAS yang salah satu sudutnya melebihi $90^\circ$ serta memeriksa urutan sisi lawan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $\sin$ sudut tumpul pada kalkulator; verifikasi sisi di hadapan sudut tumpul wajib terpanjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $B \gt 90^\circ$, maka $A+C \lt 90^\circ$ dan $b \gt \max(a,c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C=180^\circ-A-B$; evaluasi kedua sisi dari pasangan asli; konfirmasi sisi terbesar menghadap sudut tumpul [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=22^\circ, B=134^\circ, a=11\text{ km}$: $C=24^\circ$, $b=11\sin 134^\circ/\sin 22^\circ\approx 21{,}123\text{ km}$, $c=11\sin 24^\circ/\sin 22^\circ\approx 11{,}943\text{ km}$. Latihan: selesaikan $A=127^\circ, C=19^\circ, c=6{,}4\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus SSA bersudut tumpul (Bab 6).</p>
  <h4>Keterkaitan</h4><p>Memperluas keterampilan Subbab B dengan sifat kuadran II dari Bab 2/B.</p>
  <h4>Kesalahan umum</h4><p>Keliru mengubah tanda negatif pada $\sin 134^\circ$ akibat mencampurkannya dengan sifat $\cos 134^\circ$.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk eksak menggunakan sudut istimewa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bentuk eksak menggunakan sudut istimewa dalam rangkaian penyelesaian segitiga AAS (sudut–sudut–sisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan segitiga AAS tanpa kalkulator dengan memanipulasi bentuk akar dan rasionalisasi penyebut.</p>
  <h4>Poin bahasan</h4><p>Identitas penjumlahan sudut untuk $75^\circ$, $105^\circ$, dan $15^\circ$; rasionalisasi pecahan akar.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sin 15^\circ=\frac{\sqrt{6}-\sqrt{2}}{4}$, $\sin 75^\circ=\sin 105^\circ=\frac{\sqrt{6}+\sqrt{2}}{4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai eksak ke proporsi; rasionalkan penyebut sebelum membandingkan dengan aproksimasi desimal [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=45^\circ, B=60^\circ, a=6$: $C=75^\circ$, $b=6\frac{\sqrt{3}/2}{\sqrt{2}/2}=3\sqrt{6}\approx 7{,}348$, $c=6\frac{(\sqrt{6}+\sqrt{2})/4}{\sqrt{2}/2}=3(\sqrt{3}+1)\approx 8{,}196$. Latihan: selesaikan secara eksak $A=30^\circ, B=45^\circ, b=8$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sudut kelipatan $15^\circ$ yang mempunyai bentuk radikal elementer sederhana.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal aljabar tepat bagi latihan analitik Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Salah merasionalkan $\frac{6}{\sqrt{2}}$ menjadi $6\sqrt{2}$ alih-alih $3\sqrt{2}$.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir melalui proyeksi dan urutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi akhir melalui proyeksi dan urutan dalam rangkaian penyelesaian segitiga AAS (sudut–sudut–sisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kebenaran numerik hasil AAS menggunakan persamaan proyeksi sisi $a\cos B + b\cos A = c$.</p>
  <h4>Poin bahasan</h4><p>Uji konsistensi independen di luar hukum sinus; cek batas ketaksamaan segitiga dan toleransi pembulatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas proyeksi: $c = a\cos B + b\cos A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $(a,b,A,B)$ hasil akhir ke $a\cos B + b\cos A$; terima jawaban bila selisih terhadap $c$ kurang dari $0{,}01$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Subbab A ($A=38^\circ, B=74^\circ, a=18, b=28{,}104, c=27{,}108$): $18\cos 74^\circ + 28{,}104\cos 38^\circ \approx 4{,}961 + 22{,}146 = 27{,}108$ (cocok!). Latihan: verifikasi hasil Subbab C dengan identitas proyeksi.</p>
  <h4>Batas Cakupan</h4><p>Identitas proyeksi dipakai sebagai pemeriksa numerik, bukan sebagai pengganti hukum kosinus di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kerangka pemeriksaan hasil komprehensif di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa ulang memakai hukum sinus yang sama sehingga kesalahan input awal tidak terdeteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Penyelesaian Segitiga ASA (Sudut–Sisi–Sudut)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konfigurasi dua sudut dengan satu sisi terjepit di antara keduanya, mulai dari pencarian sudut apit lawan hingga aplikasi pengukuran jarak dua titik pengamat.</p>
  <details>
  <summary><h3>A. Karakteristik konfigurasi ASA dan strategi awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah karakteristik konfigurasi ASA dan strategi awal dalam rangkaian penyelesaian segitiga ASA (sudut–sisi–sudut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola sisi apit pada ASA dan membuktikan kebutuhan menghitung sudut ketiga sebelum memakai hukum sinus.</p>
  <h4>Poin bahasan</h4><p>Tidak adanya pasangan $(sisi, sudut lawan)$ secara langsung pada data awal; keunikan solusi saat $A+B \lt 180^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfigurasi ASA: diketahui $(A, c, B)$; sudut lawan sisi diketahui adalah $C=180^\circ-(A+B)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C$ terlebih dahulu; pastikan $C \gt 0^\circ$; bentuk pasangan utama $(c, C)$ lalu cari $a$ dan $b$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=46^\circ, c=32\text{ m}, B=71^\circ$: $C=63^\circ$, $a=32\sin 46^\circ/\sin 63^\circ\approx 25{,}835\text{ m}$, $b=32\sin 71^\circ/\sin 63^\circ\approx 33{,}958\text{ m}$. Latihan: selesaikan $A=35^\circ, b=40\text{ cm}, C=82^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada data sudut bidang datar; koreksi kelengkungan bumi dikecualikan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Bab 4 sebagai dua kasus unik non-ambigu.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasangkan sisi apit $c$ dengan sudut $A$ atau $B$ tanpa menghitung $C$.</p>
  </details>
  <details>
  <summary><h3>B. Substitusi bentuk $\sin(A+B)$ untuk sisi apit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah substitusi bentuk $\sin(a+b)$ untuk sisi apit dalam rangkaian penyelesaian segitiga ASA (sudut–sisi–sudut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai identitas $\sin(180^\circ-(A+B))=\sin(A+B)$ untuk merumuskan sisi-sisi ASA secara ringkas.</p>
  <h4>Poin bahasan</h4><p>Penulisan rumus tertutup $a=\frac{c\sin A}{\sin(A+B)}$ dan $b=\frac{c\sin B}{\sin(A+B)}$; manfaatnya pada pemrograman kalkulator.</p>
  <h4>Definisi &amp; notasi</h4><p>$a=\frac{c\sin A}{\sin(A+B)}$, $b=\frac{c\sin B}{\sin(A+B)}$ dengan $0^\circ \lt A+B \lt 180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $A+B$ sekali, simpan $\sin(A+B)$, lalu hitung kedua sisi [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A=28^\circ, B=114^\circ, c=50\text{ m}$: $A+B=142^\circ$, $\sin 142^\circ\approx 0{,}61566$; $a\approx 38{,}127\text{ m}$, $b\approx 74{,}192\text{ m}$. Latihan: buktikan $a\cos B+b\cos A=c$ secara aljabar dari rumus tertutup tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya bentuk aljabar alternatif; tidak menggantikan identitas penjumlahan trigonometri Buku 11.</p>
  <h4>Keterkaitan</h4><p>Berguna pada Bab 13 (jarak kapal) dan Bab 15 (survei lapangan).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sin(A+B)$ sebagai $\sin A + \sin B$.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi penentuan jarak titik tak terjangkau</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah aplikasi penentuan jarak titik tak terjangkau dalam rangkaian penyelesaian segitiga ASA (sudut–sisi–sudut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan garis basis survei di tepi sungai atau jurang sebagai sisi apit ASA untuk menghitung jarak ke titik seberang.</p>
  <h4>Poin bahasan</h4><p>Mengubah deskripsi arah pandang menjadi sudut interior segitiga; mengidentifikasi galat akibat sudut sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis basis $c=\overline{AB}$; sudut pandang $\alpha, \beta$ di titik $A$ dan $B$ ke sasaran $C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar sketsa segitiga, tentukan $\gamma=180^\circ-\alpha-\beta$, hitung $AC$ dan $BC$ dengan hukum sinus, lalu cek tinggi tegak lurus jika diminta [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua stasiun pantai $A,B$ berjarak $120\text{ m}$ mengamati pelampung $C$ dengan sudut $54^\circ$ dan $68^\circ$: $\gamma=58^\circ$, $AC=120\sin 68^\circ/\sin 58^\circ\approx 131{,}198\text{ m}$, $BC\approx 114{,}475\text{ m}$. Latihan: hitung jarak pelampung jika basis $200\text{ m}$ dengan sudut $41^\circ$ dan $77^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Menganggap kedua stasiun dan sasaran berada pada satu bidang datar horizontal.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka konkret bagi Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sudut bearing langsung sebagai sudut interior tanpa mengurangkannya terhadap arah garis basis.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas sudut puncak kecil terhadap galat ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah sensitivitas sudut puncak kecil terhadap galat ukur dalam rangkaian penyelesaian segitiga ASA (sudut–sisi–sudut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa garis basis terlalu pendek menghasilkan sudut puncak $C$ sangat kecil yang memperbesar galat jarak.</p>
  <h4>Poin bahasan</h4><p>Konsep geometri baseline sempit; perubahan $\Delta C=\pm 1^\circ$ terhadap fluktuasi jarak hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas relatif kira-kira proporsional dengan $|\cot C|\,\Delta C_{\text{rad}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak pada $C$, $C+1^\circ$, dan $C-1^\circ$; bandingkan rentang galat persennya untuk dua pilihan panjang basis [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $A=84^\circ, B=86^\circ, c=10\text{ m}$ ($C=10^\circ$): $b\approx 57{,}446\text{ m}$. Jika $C$ meleset menjadi $9^\circ$, $b$ melonjak menjadi $63{,}772\text{ m}$ (galat $+11\%$). Latihan: bandingkan galat untuk $C=60^\circ$ dengan pergeseran $\pm 1^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi numerik sederhana tanpa turunan kalkulus penuh.</p>
  <h4>Keterkaitan</h4><p>Memberi peringatan praktis bagi kajian kasus survei Bab 15 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai garis basis pendek untuk mengukur puncak gunung jauh tanpa memeriksa besarnya sudut puncak.</p>
  </details>
  <details>
  <summary><h3>E. Latihan komparatif AAS vs ASA dalam satu lembar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan komparatif AAS vs ASA dalam satu lembar dalam rangkaian penyelesaian segitiga ASA (sudut–sisi–sudut).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca mampu berpindah mulus antara kedua konfigurasi unik tanpa salah memasangkan sisi awal.</p>
  <h4>Poin bahasan</h4><p>Peta pasangan sudut–sisi pada 4 bentuk diagram berbeda; verifikasi silang memakai proyeksi sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>AAS: satu sudut diberikan sudah berhadapan dengan sisi. ASA: sudut ketiga wajib dicari lebih dulu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Labeli diagram, lingkari pasangan lengkap $(sisi, sudut)$ bila ada, atau tandai sudut ketiga jika sisi diapit [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan (1) $A=40^\circ, B=75^\circ, a=12$ (AAS) dan (2) $A=40^\circ, B=75^\circ, c=12$ (ASA): pada (1) $c\approx 16{,}916$, pada (2) $a\approx 8{,}513$. Latihan: susun dan selesaikan pasangan kontras untuk sudut $32^\circ$ dan $88^\circ$ dengan sisi $15\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan SSA yang bersifat ambigu (dimulai pada Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian kasus unik sebelum memasuki Bab 6–7 (kasus ambigu).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $b$ dari kasus AAS langsung ke rumus ASA karena kedua sudut kebetulan sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengenalan Kasus Ambigu SSA</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konfigurasi dua sisi dan satu sudut non-apit (SSA), menjelaskan secara geometris mengapa lengkungan busur dapat memotong garis dasar di nol, satu, atau dua titik.</p>
  <details>
  <summary><h3>A. Konstruksi busur lingkaran pada konfigurasi SSA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konstruksi busur lingkaran pada konfigurasi SSA dalam rangkaian pengenalan kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami asal-usul keambiguan SSA secara visual dengan mengayunkan sisi $a$ dari puncak $C$ ke arah sinar dasar $AB$.</p>
  <h4>Poin bahasan</h4><p>Konstruksi kompas: sudut $A$ dan sisi $b$ tetap, tinggi $h=b\sin A$, lalu busur berjari-jari $a$ diayunkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kendali: sudut $A$, sisi apit $b$, sisi lawan $a$, tinggi tegak lurus $h=b\sin A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar sinar dasar dari $A$, letakkan $C$ sejauh $b$, tarik garis tinggi $h=b\sin A$, lalu bandingkan panjang $a$ terhadap $h$ dan $b$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $A=30^\circ, b=10$, maka $h=10\sin 30^\circ=5$. Jika $a=4$ tak memotong; $a=5$ menyinggung di satu titik; $a=7$ memotong di dua titik; $a=12$ memotong di satu titik di sisi kanan $A$. Latihan: sketsakan keempat nilai $a$ untuk $A=40^\circ, b=8$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada intuisi konstruksi bidang; tabel klasifikasi aljabar lengkap disusun di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar visual seluruh Bab 7, 12, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap soal dua sisi dan satu sudut pasti memiliki tepat satu segitiga seperti SAS.</p>
  </details>
  <details>
  <summary><h3>B. Peran sisi $a$ terhadap tinggi $h$ dan sisi $b$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah peran sisi $a$ terhadap tinggi $h$ dan sisi $b$ dalam rangkaian pengenalan kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi makna geometris ketaksamaan $a \lt h$, $a=h$, $h \lt a \lt b$, dan $a \ge b$ saat $A$ lancip.</p>
  <h4>Poin bahasan</h4><p>Analisis perpotongan lingkaran $(C, a)$ terhadap sinar $\overrightarrow{AB}$; mengapa titik potong di belakang $A$ tidak valid.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A \lt 90^\circ$: $h=b\sin A$; dua segitiga terbentuk tepat ketika $b\sin A \lt a \lt b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan tiga bilangan $(h, a, b)$ dari terkecil hingga terbesar lalu cocokkan posisinya pada sumbu bilangan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $A=35^\circ, b=14$: $h\approx 8{,}030$. Maka $a=9$ memberi dua solusi ($8{,}030 \lt 9 \lt 14$), sedangkan $a=15$ hanya satu karena titik kedua jatuh di belakang $A$. Latihan: tentukan rentang $a$ untuk dua solusi jika $A=48^\circ, b=12$.</p>
  <h4>Batas Cakupan</h4><p>Khusus sudut $A$ lancip; sudut siku-siku dan tumpul dibahas di Subbab C.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan rumus uji diskriminan segitiga pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $a=b$ sebagai dua solusi padahal satu segitiga merosot menjadi titik $B=A$.</p>
  </details>
  <details>
  <summary><h3>C. SSA ketika sudut diketahui siku-siku atau tumpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah SSA ketika sudut diketahui siku-siku atau tumpul dalam rangkaian pengenalan kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kasus ambigu tidak mungkin muncul saat $A \ge 90^\circ$.</p>
  <h4>Poin bahasan</h4><p>Jika $A$ tumpul atau siku-siku, sudut $B$ dan $C$ wajib lancip; akibatnya $a$ harus menjadi sisi terpanjang ($a \gt b$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $A \ge 90^\circ$: jika $a \le b$ maka $0$ solusi; jika $a \gt b$ maka tepat $1$ solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa besar sudut $A$ paling awal sebelum menghitung tinggi $h=b\sin A$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A=112^\circ, b=9$: jika $a=9$ tidak ada segitiga; jika $a=13$ tepat satu segitiga karena $\sin B=9\sin 112^\circ/13\approx 0{,}642$ dan hanya $B_1\approx 39{,}93^\circ$ yang memenuhi $A+B \lt 180^\circ$. Latihan: klasifikasikan $(A=105^\circ, b=11, a=10)$ dan $(A=90^\circ, b=6, a=10)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus $A$ lancip.</p>
  <h4>Keterkaitan</h4><p>Melengkapi seluruh partisi sudut $(0^\circ, 180^\circ)$ bersama Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mencari sudut suplemen $B_2=180^\circ-B_1$ saat $A$ sudah tumpul.</p>
  </details>
  <details>
  <summary><h3>D. Dual sudut $B_1$ dan $B_2$ melalui $\arcsin$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah dual sudut $B_1$ dan $B_2$ melalui $\arcsin$ dalam rangkaian pengenalan kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara aljabar bagaimana satu nilai $\sin B = \frac{b\sin A}{a}$ melahirkan dua sudut kandidat.</p>
  <h4>Poin bahasan</h4><p>Sifat simetri $\sin B_2 = \sin(180^\circ-B_1)$; hubungan segitiga sama kaki $CB_1B_2$ pada diagram.</p>
  <h4>Definisi &amp; notasi</h4><p>$B_1 = \arcsin\!\left(\frac{b\sin A}{a}\right)$, $B_2 = 180^\circ - B_1$, dengan $C_i = 180^\circ - A - B_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring $B_2$ melalui uji sederhana $A+B_2 \lt 180^\circ$ (setara dengan $B_1 \gt A$, yaitu $b \gt a$) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=30^\circ, b=10, a=7$: $\sin B = 5/7 \approx 0{,}7143$, sehingga $B_1\approx 45{,}58^\circ$ ($C_1\approx 104{,}42^\circ$) dan $B_2\approx 134{,}42^\circ$ ($C_2\approx 15{,}58^\circ$). Latihan: temukan dua pasang $(B_i, C_i)$ untuk $A=40^\circ, b=12, a=9$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perolehan sudut; perhitungan lengkap sisi ketiga dilakukan di Bab 7 dan 12.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep suplemen sinus Bab 1/D ke prosedur aljabar penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira segitiga kedua memakai sudut $C_2=180^\circ-C_1$ alih-alih $C_2=180^\circ-A-B_2$.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa SSA berbeda dari kekongruenan SAS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengapa SSA berbeda dari kekongruenan SAS dalam rangkaian pengenalan kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan diagram SSA dan SAS untuk mencegah kekeliruan klasifikasi saat membaca soal.</p>
  <h4>Poin bahasan</h4><p>Posisi sudut apit (di antara dua sisi) vs sudut non-apit; alasan buku ini tidak membahas SAS langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>SAS: $(b, A, c)$ selalu unik. SSA: $(a, b, A)$ dapat 0, 1, atau 2 solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai apakah sudut yang diketahui diapit kedua sisi diketahui; jika ya alihkan ke hukum kosinus (Buku 17) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan $(b=10, c=7, A=30^\circ)$ (SAS unik) dengan $(a=7, b=10, A=30^\circ)$ (SSA dua solusi). Latihan: pisahkan 6 daftar data menjadi SAS vs SSA.</p>
  <h4>Batas Cakupan</h4><p>Hanya pembeda konsep; tidak memecahkan SAS di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menopang pengambilan keputusan di Bab 9 (tabel kasus).</p>
  <h4>Kesalahan umum</h4><p>Membaca urutan huruf secara alfabetis alih-alih urutan keliling segitiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Menguji Banyak Solusi pada Kasus Ambigu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan pohon keputusan aljabar untuk menentukan secara pasti apakah konfigurasi SSA menghasilkan 0, 1, atau 2 segitiga valid.</p>
  <details>
  <summary><h3>A. Matriks uji enam kondisi SSA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah matriks uji enam kondisi SSA dalam rangkaian menguji banyak solusi pada kasus ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghafalkan dan menurunkan logika keenam cabang klasifikasi SSA untuk $A$ lancip, siku-siku, maupun tumpul.</p>
  <h4>Poin bahasan</h4><p>Empat kasus untuk $A \lt 90^\circ$ ($a \lt h$, $a=h$, $h \lt a \lt b$, $a \ge b$) dan dua kasus untuk $A \ge 90^\circ$ ($a \le b$, $a \gt b$).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai ambang $h = b\sin A$; jumlah solusi $N \in \{0, 1, 2\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $A$, lalu bila $A \lt 90^\circ$ hitung $h=b\sin A$; ikuti cabang kondisi hingga memperoleh $N$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 6 contoh pada $A=30^\circ, b=16$ ($h=8$): $a=5\to 0$; $a=8\to 1$; $a=12\to 2$; $a=16\to 1$; $a=20\to 1$; lalu $A=110^\circ, b=16, a=15\to 0$. Latihan: lengkapi tabel $N$ untuk $A=45^\circ, b=10$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan seluruh pengukuran eksak tanpa toleransi ketidakpastian alat.</p>
  <h4>Keterkaitan</h4><p>Inti operasional dari intuisi visual Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kondisi batas $a = b$ dan memasukkannya ke kasus dua solusi.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan lengkap kasus dua solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyelesaikan lengkap kasus dua solusi dalam rangkaian menguji banyak solusi pada kasus ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan dua tabel penyelesaian terpisah yang utuh untuk segitiga lancip-tumpul pada cabang $h \lt a \lt b$.</p>
  <h4>Poin bahasan</h4><p>Pasangan $(B_1, C_1, c_1)$ dan $(B_2, C_2, c_2)$; hubungan $c_1 - c_2 = 2a\cos B_1$ sebagai pemeriksa cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>$c_i = \frac{a\sin C_i}{\sin A}$ untuk $i=1,2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan tuntas cabang $B_1$ dulu, kemudian cabang $B_2=180^\circ-B_1$, dan cek selisih $c_1-c_2$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A=32^\circ, b=15, a=10$ ($h\approx 7{,}949$): $\sin B\approx 0{,}7949$. Solusi 1: $B_1\approx 52{,}64^\circ, C_1\approx 95{,}36^\circ, c_1\approx 18{,}788$. Solusi 2: $B_2\approx 127{,}36^\circ, C_2\approx 20{,}64^\circ, c_2\approx 6{,}651$. Cek: $18{,}788-6{,}651=12{,}137 \approx 2(10)\cos 52{,}64^\circ=12{,}137$. Latihan: selesaikan kedua segitiga untuk $A=42^\circ, b=20, a=16$.</p>
  <h4>Batas Cakupan</h4><p>Solusi disajikan sebagai dua segitiga bidang independen; konteks cerita menyaring salah satunya di Bab 13–15.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi latihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai sudut $C_1$ untuk menghitung $c_2$ sehingga panjang kedua sisi tertukar.</p>
  </details>
  <details>
  <summary><h3>C. Menangani kasus batas tepat satu segitiga siku-siku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangani kasus batas tepat satu segitiga siku-siku dalam rangkaian menguji banyak solusi pada kasus ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi $a = b\sin A$ dan menyederhanakan perhitungan memakai perbandingan siku-siku.</p>
  <h4>Poin bahasan</h4><p>Saat $\sin B=1$, $B=90^\circ$, $C=90^\circ-A$, dan $c=b\cos A$; kehati-hatian terhadap galat pembulatan $a$ mendekati $h$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi singgung: $a=h=b\sin A \implies B=90^\circ, c=\sqrt{b^2-a^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila hasil $\sin B$ antara $0{,}9999$ dan $1{,}0001$ akibat pembulatan soal, nyatakan secara eksplisit segitiga hampir siku-siku [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=30^\circ, b=12, a=6$: $h=6$, maka $B=90^\circ, C=60^\circ, c=6\sqrt{3}\approx 10{,}392$. Latihan: uji apakah $A=36{,}87^\circ, b=10, a=6$ termasuk kasus singgung siku-siku.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji analisis ketidakpastian instrumen survei.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kasus batas SSA ke Bab 16 (gabungan Pythagoras).</p>
  <h4>Kesalahan umum</h4><p>Mendapati $\sin B = 1{,}0002$ karena $h$ dibulatkan lalu langsung menyatakan tidak ada solusi.</p>
  </details>
  <details>
  <summary><h3>D. Bukti aljabar relasi $c_1 + c_2 = 2b\cos A$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah bukti aljabar relasi $c_1 + c_2 = 2b\cos A$ dalam rangkaian menguji banyak solusi pada kasus ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan jumlah kedua sisi ketiga pada kasus dua solusi sama dengan dua kali proyeksi sisi $b$ ke alas.</p>
  <h4>Poin bahasan</h4><p>Persamaan kuadrat dalam $c$ dari hukum kosinus dibahas secara terbatas hanya untuk menunjukkan jumlah dan hasil kali akar.</p>
  <h4>Definisi &amp; notasi</h4><p>$c_1 + c_2 = 2b\cos A$ dan $c_1 c_2 = b^2 - a^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan proyeksi titik $C$ pada alas $AB$: kaki $D$ membagi segmen $B_2 B_1$ sama panjang sehingga $(c_1+c_2)/2 = b\cos A$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab B ($A=32^\circ, b=15, a=10$): $c_1+c_2=18{,}788+6{,}651=25{,}439 \approx 2(15)\cos 32^\circ=25{,}441$; $c_1 c_2\approx 124{,}96 \approx 15^2-10^2=125$. Latihan: verifikasi identitas jumlah dan hasil kali untuk $A=40^\circ, b=14, a=10$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan identitas Vieta untuk verifikasi hasil SSA; derivasi hukum kosinus ada di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menambah metode verifikasi cepat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $c_1+c_2=2a\cos B$ yang salah karena jarak titik $D$ diukur dari $A$ sejauh $b\cos A$.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan solusi fisik berdasarkan informasi tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemilihan solusi fisik berdasarkan informasi tambahan dalam rangkaian menguji banyak solusi pada kasus ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana kendala tambahan (seperti sudut tumpul, jarak minimum, atau tinggi tertentu) menyaring satu jawaban fisik dari dua solusi matematis.</p>
  <h4>Poin bahasan</h4><p>Kriteria pemotongan: sudut $B$ diketahui lancip/tumpul, sisi $c$ melebihi ambang, atau arah navigasi tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Saring $S = \{(B_1,C_1,c_1), (B_2,C_2,c_2)\}$ dengan predikat konteks $P$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu hitung kedua solusi matematis terlebih dahulu, baru terapkan syarat soal secara tertulis [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab B, bila dinyatakan jarak $AB \gt 12\text{ km}$, hanya Solusi 1 ($c_1\approx 18{,}788$) yang dipilih. Latihan: tentukan solusi valid jika syaratnya adalah sudut $B$ tumpul.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah kasus dua solusi tanpa kendala menjadi satu solusi sembarangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju soal cerita Bab 13 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menyingkirkan solusi tumpul $B_2$ hanya karena dianggap tidak biasa pada gambar sketsa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Jari-Jari Lingkaran Luar dan Hukum Sinus Diperluas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan konstanta nisbah $k$ menjadi diameter lingkaran luar $2R$, sekaligus membedakan fokusnya dari rumus luas segitiga yang dikaji terpisah pada Buku 17.</p>
  <details>
  <summary><h3>A. Pembuktian hukum sinus diperluas $a/\sin A = 2R$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembuktian hukum sinus diperluas $a/\sin a = 2R$ dalam rangkaian jari-jari lingkaran luar dan hukum sinus diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa konstanta bersama pada hukum sinus persis sama dengan diameter lingkaran luar $\triangle ABC$.</p>
  <h4>Poin bahasan</h4><p>Konstruksi diameter $BD$ melalui pusat lingkaran luar $O$; sudut keliling sama busur $\angle BDC=\angle BAC$; segitiga siku-siku $BCD$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R$ adalah jari-jari lingkaran luar (circumradius); $D=2R$ adalah diameter; $\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}=2R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik diameter $BD$, gunakan sudut hadap diameter $\angle BCD=90^\circ$, sehingga $\sin D=a/2R$; samakan $\sin D=\sin A$ (atau $\sin(180^\circ-A)$ jika $A$ tumpul) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga $A=30^\circ, a=7\text{ cm}$ memiliki diameter lingkaran luar $2R=7/0{,}5=14\text{ cm}$, sehingga $R=7\text{ cm}$. Latihan: hitung $R$ jika $b=15\text{ m}$ dan $B=120^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Membahas jari-jari lingkaran luar ($R$), bukan jari-jari lingkaran dalam ($r$) atau rumus luas $\frac{1}{2}ab\sin C$ (Buku 17).</p>
  <h4>Keterkaitan</h4><p>Memberikan makna geometris penuh bagi konstanta $k$ di Bab 1–3.</p>
  <h4>Kesalahan umum</h4><p>Mengira $R$ selalu terletak di dalam segitiga; pada segitiga tumpul pusat $O$ berada di luar.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan jarak pusat lingkaran luar ke sisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan jarak pusat lingkaran luar ke sisi dalam rangkaian jari-jari lingkaran luar dan hukum sinus diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang apotema $d_a$ dari pusat $O$ ke sisi $a$ memakai sudut pusat $2A$ dan nilai $R$.</p>
  <h4>Poin bahasan</h4><p>Sudut pusat menghadap busur $BC$ bernilai $2A$; segitiga sama kaki $OBC$ dibagi dua menjadi siku-siku.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_a = R|\cos A|$, dengan catatan $O$ di sisi yang sama/berlawanan bergantung $A$ lancip atau tumpul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $R=a/(2\sin A)$, lalu evaluasi $d_a = R|\cos A|$; periksa posisi relatif $O$ terhadap garis $BC$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $a=12\text{ cm}, A=60^\circ$: $R=12/(2\cdot\frac{\sqrt{3}}{2})=4\sqrt{3}\approx 6{,}928\text{ cm}$, maka $d_a=4\sqrt{3}\cdot\frac{1}{2}=2\sqrt{3}\approx 3{,}464\text{ cm}$. Latihan: hitung $d_a$ untuk $a=10, A=135^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji lingkaran sembilan titik atau garis Euler.</p>
  <h4>Keterkaitan</h4><p>Menguatkan penguasaan sudut keliling dan rasio siku-siku Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil nilai mutlak saat $A \gt 90^\circ$ sehingga melaporkan jarak $d_a$ bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan keliling segitiga dengan $R$ dan sinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah hubungan keliling segitiga dengan $r$ dan sinus dalam rangkaian jari-jari lingkaran luar dan hukum sinus diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan keliling $P=a+b+c$ sebagai fungsi simetris jari-jari lingkaran luar dan sinus ketiga sudut.</p>
  <h4>Poin bahasan</h4><p>Substitusi $a=2R\sin A, b=2R\sin B, c=2R\sin C$; maksimisasi keliling untuk $R$ tetap pada segitiga sama sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>$P = 2R(\sin A + \sin B + \sin C)$; batas atas $P \le 3\sqrt{3}\,R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga sudut, jumlahkan nilai sinus, kalikan dengan $2R$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R=10\text{ cm}$ dan segitiga sama sisi ($60^\circ$): $P=20(3\cdot\frac{\sqrt{3}}{2})=30\sqrt{3}\approx 51{,}962\text{ cm}$. Bandingkan dengan $30^\circ\text{--}60^\circ\text{--}90^\circ$: $P=20(0{,}5+0{,}866+1)=47{,}321\text{ cm}$. Latihan: hitung keliling untuk $R=8\text{ cm}$ dan sudut $45^\circ\text{--}45^\circ\text{--}90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Batas atas dibuktikan lewat kesamaan numerik/simetri; tidak memakai kalkulus multivariabel.</p>
  <h4>Keterkaitan</h4><p>Menjadi sarana optimasi geometri ringan di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan keliling sebagai $R(\sin A+\sin B+\sin C)$ tanpa faktor $2$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung tinggi segitiga melalui $R$ dan dua sinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tinggi segitiga melalui $r$ dan dua sinus dalam rangkaian jari-jari lingkaran luar dan hukum sinus diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi panjang garis tinggi $h_c=2R\sin A\sin B$ tanpa perlu mencari sisi $a$ dan $b$ lebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Gabungan $h_c=b\sin A$ dan $b=2R\sin B$; kegunaan pada perancangan struktur lengkung atau kubah.</p>
  <h4>Definisi &amp; notasi</h4><p>$h_c = 2R\sin A\sin B$, analog untuk $h_a$ dan $h_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari diameter $2R$ dan dua sudut alas, hitung langsung $h_c$ dalam satu perkalian [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $R=12\text{ m}, A=40^\circ, B=65^\circ$: $h_c = 24\sin 40^\circ\sin 65^\circ\approx 13{,}981\text{ m}$. Latihan: hitung ketiga garis tinggi segitiga dengan $R=5\text{ m}$ dan sudut $30^\circ, 75^\circ, 75^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada panjang tinggi geometris; pengaitan tinggi ke luas $\frac{1}{2}ch_c$ dibahas penuh di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan tinggi segitiga pada Bab 2 dan pemodelan menara Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $\sin A\sin B$ dengan $R$ saja sehingga tinggi tepat setengah dari nilai benar.</p>
  </details>
  <details>
  <summary><h3>E. Rekap batas pemisahan terhadap Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah rekap batas pemisahan terhadap buku 17 dalam rangkaian jari-jari lingkaran luar dan hukum sinus diperluas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas yang jelas antara hukum sinus diperluas ($2R$) di buku ini dengan rumus luas Heron dan $\frac{1}{2}ab\sin C$ di Buku 17.</p>
  <h4>Poin bahasan</h4><p>Pemetaan parameter: $R$ vs $r$ vs $L$; kapan cukup menggunakan $2R$ dalam pemecahan desain melingkar.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 16: $a/\sin A=2R$, $h_c=2R\sin A\sin B$, $P=2R\sum\sin A$. Buku 17: $L=\frac{1}{2}ab\sin C$, Heron, dan hukum kosinus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pertanyaan akhir soal: jika meminta jarak, sudut, atau diameter lingkaran luar gunakan Buku 16; jika meminta luas permukaan gunakan Buku 17 [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung radius panggung bundar yang memuat tiga kamera di titik sudut segitiga ($R$) termasuk Buku 16, sedangkan menghitung luas karpet panggung ($L$) termasuk Buku 17. Latihan: klasifikasikan 4 masalah aplikasi ke Buku 16 vs Buku 17.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi rumus luas trigonometri atau Heron.</p>
  <h4>Keterkaitan</h4><p>Menjaga kepatuhan cakupan terhadap Buku 17 dan menghindari duplikasi rumpun.</p>
  <h4>Kesalahan umum</h4><p>Menganggap diameter $2R$ selalu sama dengan sisi terpanjang padahal hanya terjadi pada segitiga siku-siku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tabel Keputusan dan Strategi Kasus Penyelesaian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh konfigurasi segitiga bidang ke dalam satu matriks keputusan yang praktis dan cepat digunakan saat menghadapi soal campuran.</p>
  <details>
  <summary><h3>A. Matriks lengkap lima konfigurasi tiga elemen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah matriks lengkap lima konfigurasi tiga elemen dalam rangkaian tabel keputusan dan strategi kasus penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan AAS, ASA, SSA, SAS, dan SSS lengkap dengan alat penyelesaian, jumlah solusi, dan buku rujukan.</p>
  <h4>Poin bahasan</h4><p>Kolom matriks: konfigurasi, syarat awal, alat utama, kemungkinan $N$, serta risiko jebakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain 3 elemen: minimal 1 sisi wajib ada (AAA hanya menentukan bentuk/kesebangunan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi huruf elemen secara berputar; baca baris matriks untuk memilih strategi bebas keraguan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pemetaan: $(A=30^\circ, B=60^\circ, C=90^\circ)$ (AAA $\to$ tak hingga solusi sebangun); $(a=7,b=9,C=50^\circ)$ (SAS $\to$ Buku 17); $(a=7,b=9,A=50^\circ)$ (SSA $\to$ Bab 7). Latihan: lengkapi klasifikasi 8 set data acak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus poligon bersegi banyak sebelum diuraikan menjadi segitiga.</p>
  <h4>Keterkaitan</h4><p>Sintesis dari Bab 1, 4, 5, 6, 7, dan pembatas Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai hukum sinus langsung pada AAA tanpa mengetahui satu pun ukuran panjang.</p>
  </details>
  <details>
  <summary><h3>B. Diagram alir keputusan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah diagram alir keputusan bertingkat dalam rangkaian tabel keputusan dan strategi kasus penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah tabel kasus menjadi langkah uji biner berurutan agar dapat diterapkan cepat di bawah tekanan ujian.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan 1: ada sisi? Pertanyaan 2: siku-siku? Pertanyaan 3: ada pasangan $(sisi, sudut)$?</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan uji biner: AAA $\to$ siku-siku $\to$ (AAS/ASA) $\to$ SSA $\to$ (SAS/SSS).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri pohon dari akar hingga daun; hentikan pada metode paling ringan secara hitung [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $B=90^\circ, a=6, b=10$: berhenti di cabang siku-siku (Pythagoras memberi $c=8$, lebih cepat dari hukum sinus). Latihan: telusuri pohon keputusan untuk 5 set data campuran.</p>
  <h4>Batas Cakupan</h4><p>Algoritma disusun untuk segitiga bidang Euclidean saja.</p>
  <h4>Keterkaitan</h4><p>Mendukung pengerjaan cepat latihan campuran Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Tetap menghitung dua kasus SSA padahal sudut yang diketahui sudah bernilai $90^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali soal tersembunyi melalui informasi paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali soal tersembunyi melalui informasi paralel dalam rangkaian tabel keputusan dan strategi kasus penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih identifikasi konfigurasi ASA/AAS pada diagram gabungan dua segitiga atau garis sejajar.</p>
  <h4>Poin bahasan</h4><p>Sudut dalam berseberangan, sudut berpelurus, dan tinggi bersama antar dua segitiga berdampingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi indeks ganda: $h$ bersama menghubungkan $\triangle ABC$ dan $\triangle ABD$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindahkan semua sudut yang dapat diturunkan secara geometri sebelum mengklasifikasikan konfigurasi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua garis sejajar membentuk $\angle A=37^\circ$ dan sudut berseberangan $63^\circ$ di puncak; langsung terbaca sebagai AAS/ASA. Latihan: uraikan informasi tersirat dari diagram trapesium bersudut alas $50^\circ$ dan $70^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji geometri koordinat atau pembuktian kesebangunan lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 15 dan Bab 16 (bangun gabungan).</p>
  <h4>Kesalahan umum</h4><p>Menyerah menganggap data kurang padahal sudut ketiga tersirat dari sifat garis sejajar.</p>
  </details>
  <details>
  <summary><h3>D. Prioritas akurasi vs kecepatan dalam urutan hitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah prioritas akurasi vs kecepatan dalam urutan hitung dalam rangkaian tabel keputusan dan strategi kasus penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan urutan perhitungan elemen supaya kesalahan satu langkah tidak menjalar ke langkah lain.</p>
  <h4>Poin bahasan</h4><p>Menghitung sudut sisa secara eksak terlebih dahulu; memakai konstanta awal untuk tiap sisi; menghindari $\arcsin$ pada sudut terbesar bila ragu tumpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip akar data: setiap variabel dicari langsung dari masukan asli soal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar tabel dua kolom: [Data asli] dan [Hasil turunan + rumus dari data asli] [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=28^\circ, B=119^\circ, c=44$: cari $C=180^\circ-28^\circ-119^\circ=33^\circ$, lalu hitung langsung dari data asli $a=44\sin 28^\circ/\sin 33^\circ\approx 37{,}93$ dan $b=44\sin 119^\circ/\sin 33^\circ\approx 70{,}66$. Verifikasi proyeksi: $37{,}93\cos 119^\circ+70{,}66\cos 28^\circ\approx -18{,}39+62{,}39=44{,}00$ (cocok!). Latihan: susun jadwal hitung aman untuk konfigurasi $A=28^\circ, B=119^\circ, c=44$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kalkulator ilmiah standar, bukan analisis galat IEEE-754.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman kerja di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisi $c$ memakai nilai $b$ hasil pembulatan satu desimal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa singkat untuk soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar periksa singkat untuk soal cerita dalam rangkaian tabel keputusan dan strategi kasus penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan cepat mengubah narasi panjang menjadi konfigurasi tabel kasus yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pemetaan kata kunci: sudut elevasi, sudut depresi, arah kompas (azimuth), jarak pandang, dan tinggi tegak.</p>
  <h4>Definisi &amp; notasi</h4><p>Elevasi/depresi diukur terhadap garis horizontal; azimuth diukur searah jarum jam dari Utara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: ekstrak kata kunci posisi $\to$ gambar horizontal/Utara $\to$ tandai panjang/sudut $\to$ cocokkan dengan matriks Subbab A [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Frasa 'kapal berlayar $12\text{ km}$ arah $040^\circ$ lalu ke $130^\circ$' membentuk sudut $90^\circ$ di titik belok. Latihan: gambar sketsa dari dua paragraf narasi pengamatan mercusuar.</p>
  <h4>Batas Cakupan</h4><p>Hanya kerangka terjemahan; kasus jarak kapal penuh dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung dari Bab 9 menuju Bab 13 dan 15.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sudut azimuth berlawanan arah jarum jam dari sumbu-$x$ positif seperti sudut baku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Kesalahan Umum dalam Penerapan Hukum Sinus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan paling sering muncul dalam pemecahan segitiga menggunakan hukum sinus, lengkap dengan contoh tandingan dan metode perbaikannya.</p>
  <details>
  <summary><h3>A. Salah memasangkan sisi dengan sudut yang berseberangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah salah memasangkan sisi dengan sudut yang berseberangan dalam rangkaian kesalahan umum dalam penerapan hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi kekeliruan fatal menulis $a/\sin B = b/\sin A$ atau tertukar nama simpul pada diagram miring.</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan numerik; teknik penandaan warna/panah dari sudut menuju sisi tepat di hadapannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan sah hanya yang memiliki huruf sama: $(a,A)$, $(b,B)$, $(c,C)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis bantu dari setiap simpul menuju sisi yang tidak memuat huruf simpul tersebut sebelum menulis pecahan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $A=30^\circ, B=90^\circ, a=5, b=10$: pasangan benar memberi $5/0{,}5=10/1=10$, sedangkan tertukar memberi $5/1 \neq 10/0{,}5$. Latihan: identifikasi dan perbaiki 3 persamaan hukum sinus yang tertukar hurufnya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada notasi segitiga bidang standar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti konvensi Bab 1/B dalam konteks audit kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Mengira sisi terpanjang dalam gambar sketsa bebas pasti sesuai ukuran aktual.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan solusi sudut tumpul pada SSA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengabaikan solusi sudut tumpul pada SSA dalam rangkaian kesalahan umum dalam penerapan hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan dampak kehilangan separuh jawaban sah ketika pembaca hanya mengutip keluaran $\arcsin$.</p>
  <h4>Poin bahasan</h4><p>Analisis contoh nyata di mana segitiga tumpul adalah jawaban yang benar; pengecekan otomatis $A+B_2 \lt 180^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran kalkulator selalu $B_1 \in (0^\circ, 90^\circ]$ untuk masukan positif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali mencari sudut dengan $\arcsin$ pada kasus SSA, wajib tulis cabang $B_2=180^\circ-B_1$ lalu uji jumlah sudutnya [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=25^\circ, b=18, a=11$: mengabaikan $B_2\approx 136{,}25^\circ$ menghilangkan solusi segitiga ramping berjarak $c_2\approx 8{,}37$ dari total dua solusi ($c_1\approx 24{,}26$, dengan $B_1\approx 43{,}75^\circ$). Latihan: perbaiki jawaban cacat dari soal $A=34^\circ, b=15, a=10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila sudut diketahui sudah siku-siku atau tumpul.</p>
  <h4>Keterkaitan</h4><p>Mengkonsolidasikan kewaspadaan dari Bab 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya 'tidak ada solusi lain' tanpa menguji ketaksamaan $A+B_2 \lt 180^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Kekeliruan mode sudut radian vs derajat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kekeliruan mode sudut radian vs derajat dalam rangkaian kesalahan umum dalam penerapan hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi keluaran tidak masuk akal akibat pengaturan satuan sudut kalkulator yang keliru.</p>
  <h4>Poin bahasan</h4><p>Ciri khas nilai negatif tak terduga pada sinus sudut lancip (misalnya $\sin 30\text{ rad}\approx -0{,}988$); konversi $\pi\text{ rad}=180^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi: $\theta_{\text{rad}}=\theta_{\text{deg}}\cdot\frac{\pi}{180}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji cepat $\sin 30^\circ=0{,}5$ sebelum memulai sesi hitungan; segera curiga bila panjang sisi bernilai negatif [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung $c=10\sin 45/\sin 30$ dalam mode radian menghasilkan $10(0{,}8509)/(-0{,}9880)\approx -8{,}612$ (jelas salah!). Latihan: deteksi 2 hasil perhitungan panjang yang tercemar mode radian.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satuan sudut datar; tidak mencakup satuan grad (gon) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan teknis di seluruh perhitungan Bab 11–19.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai mutlak dari hasil negatif tanpa menyadari kalkulator masih bermode radian.</p>
  </details>
  <details>
  <summary><h3>D. Galat akumulasi akibat pembulatan dini</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah galat akumulasi akibat pembulatan dini dalam rangkaian kesalahan umum dalam penerapan hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penyimpangan akhir saat nilai sinus atau panjang antara dibulatkan menjadi 1–2 desimal.</p>
  <h4>Poin bahasan</h4><p>Perbandingan presisi 2 desimal vs memori penuh pada sudut kecil dan sudut mendekati $90^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan kerja: simpan minimal 5–6 angka penting di tengah perhitungan, bulatkan hanya di baris jawaban akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dua jalur: pembulatan dini 2 desimal vs memori penuh, lalu hitung persen galat relatifnya [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $a=100, A=12^\circ, B=75^\circ$: nilai tepat $b\approx 464{,}58\text{ m}$. Jika $\sin 12^\circ$ dibulatkan ke $0{,}21$ dan $\sin 75^\circ$ ke $0{,}97$, diperoleh $461{,}90\text{ m}$ (meleset $2{,}68\text{ m}$). Latihan: ukur galat serupa pada $a=80, A=8^\circ, B=82^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji pembulatan angka penting laboratorium fisika secara umum.</p>
  <h4>Keterkaitan</h4><p>Menegakkan standar presisi yang diperkenalkan di Bab 2/E.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan sudut $B_1=45{,}58^\circ$ ke $46^\circ$ lalu memakai $46^\circ$ untuk menghitung $c_1$ dan $C_1$.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan aljabar dan tanda pada hukum sinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesalahan aljabar dan tanda pada hukum sinus dalam rangkaian kesalahan umum dalam penerapan hukum sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi manipulasi pecahan keliru seperti memindahkan penyebut tanpa membalik atau memakai $\sin$ linear.</p>
  <h4>Poin bahasan</h4><p>Pola salah: $\sin(A+B)=\sin A+\sin B$; $a/\sin A = b/\sin B \implies a=\sin A/(b\sin B)$; mencampurkan hukum sinus dengan rasio derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi benar: $a = \frac{b\sin A}{\sin B}$, $\sin B = \frac{b\sin A}{a}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi satuan ruas kiri dan kanan (panjang = panjang; tak berdimensi = tak berdimensi) [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\frac{a}{\sin 40^\circ}=\frac{12}{\sin 65^\circ}$, kalikan silang menjadi $a=12\sin 40^\circ/\sin 65^\circ\approx 8{,}510$ (perhatikan $40^\circ \lt 65^\circ \implies a \lt 12$). Latihan: perbaiki 3 langkah isolasi aljabar yang melanggar dimensi satuan.</p>
  <h4>Batas Cakupan</h4><p>Hanya audit aljabar proporsi dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketelitian penuh memasuki rangkaian latihan Bab 11–14.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil $a=16{,}92$ untuk sudut $40^\circ$ padahal sisi lawan $65^\circ$ hanya $12$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Latihan Terstruktur Susunan Sudut–Sisi–Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan berjenjang khusus konfigurasi ASA mulai dari data lancip eksak, sudut tumpul, data desimal survei, hingga soal parameter aljabar.</p>
  <details>
  <summary><h3>A. Latihan ASA sudut lancip dan rasio bulat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan ASA sudut lancip dan rasio bulat dalam rangkaian latihan terstruktur susunan sudut–sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguatkan kelancaran langkah hitung sudut sisa dan kedua sisi pada segitiga lancip berangka rapi.</p>
  <h4>Poin bahasan</h4><p>Pola tiga langkah baku; pembulatan dua tempat desimal konsisten; verifikasi silang $a\cos B+b\cos A=c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diketahui $(A, c, B)$ dengan $A, B, C \lt 90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari $C=180^\circ-A-B$, lalu hitung $a$ dan $b$ dari $c/\sin C$ tanpa membulatkan tengah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Paket latihan: (1) $A=50^\circ, c=20, B=65^\circ$ ($C=65^\circ, a\approx 16{,}90, b=20$); (2) $A=42^\circ, c=18, B=58^\circ$ ($C=80^\circ, a\approx 12{,}23, b\approx 15{,}50$). Latihan mandiri: selesaikan $A=55^\circ, b=24, C=70^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya segitiga lancip tunggal tanpa kasus ambigu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 5/A ke soal latihan berpola.</p>
  <h4>Kesalahan umum</h4><p>Menukar nilai $b$ dan $c$ karena keliru menandai sudut sisa di hadapan sisi apit.</p>
  </details>
  <details>
  <summary><h3>B. Latihan ASA dengan satu sudut tumpul</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan ASA dengan satu sudut tumpul dalam rangkaian latihan terstruktur susunan sudut–sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih akurasi ketika sudut apit atau sudut lawan melebihi $90^\circ$ dan memastikan sisi lawan sudut tumpul paling panjang.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $\sin$ kuadran II tanpa tanda negatif; pengecekan otomatis urutan panjang sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Salah satu dari $A, B,$ atau $C$ berada di interval $(90^\circ, 180^\circ)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sudut sisa positif, hitung kedua sisi, lalu urutkan $(a,b,c)$ untuk dibandingkan dengan $(A,B,C)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=115^\circ, c=14, B=28^\circ$: $C=37^\circ$, $a=14\sin 115^\circ/\sin 37^\circ\approx 21{,}08$, $b=14\sin 28^\circ/\sin 37^\circ\approx 10{,}92$. Cek: $a \gt c \gt b$ cocok dengan $A \gt C \gt B$. Latihan: selesaikan $A=24^\circ, c=30, B=128^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Khusus konfigurasi ASA; tidak mencakup SSA sudut tumpul.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab A dengan kesadaran kuadran II dari Bab 2/B.</p>
  <h4>Kesalahan umum</h4><p>Menulis panjang $a$ lebih pendek daripada $c$ akibat kesalahan tombol $\sin$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan ASA menggunakan bentuk eksak akar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan ASA menggunakan bentuk eksak akar dalam rangkaian latihan terstruktur susunan sudut–sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih manipulasi aljabar eksak untuk pasangan sudut $15^\circ, 30^\circ, 45^\circ, 60^\circ, 75^\circ, 105^\circ, 120^\circ$.</p>
  <h4>Poin bahasan</h4><p>Identitas radikal sudut istimewa; penyederhanaan pecahan tanpa desimal hingga langkah uji akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sin 105^\circ=\sin 75^\circ=\frac{\sqrt{6}+\sqrt{2}}{4}$, $\sin 120^\circ=\frac{\sqrt{3}}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis nilai sinus dalam pecahan akar, selesaikan proporsi dengan merasionalkan penyebut, lalu cek secara desimal [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=30^\circ, c=10, B=45^\circ$: $C=105^\circ$, $a=10\cdot\frac{1/2}{(\sqrt{6}+\sqrt{2})/4}=5(\sqrt{6}-\sqrt{2})\approx 5{,}176$, $b=10(\sqrt{3}-1)\approx 7{,}321$. Latihan: selesaikan secara eksak $A=45^\circ, c=12, B=60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada sudut kelipatan $15^\circ$.</p>
  <h4>Keterkaitan</h4><p>Menguatkan keterampilan eksak yang dirintis di Bab 4/D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sekawan $(\sqrt{6}-\sqrt{2})$ saat merasionalkan $\sqrt{6}+\sqrt{2}$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan ASA berdata desimal dan satuan majemuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan ASA berdata desimal dan satuan majemuk dalam rangkaian latihan terstruktur susunan sudut–sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelola data sudut dalam format derajat–menit–detik (DMS) serta konversi satuan panjang meter–kilometer.</p>
  <h4>Poin bahasan</h4><p>Konversi $d^\circ m' s'' = d + m/60 + s/3600$; keseragaman satuan panjang sebelum substitusi.</p>
  <h4>Definisi &amp; notasi</h4><p>$1^\circ = 60'$, $1' = 60''$; misalnya $42^\circ 30' = 42{,}5^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah seluruh sudut ke derajat desimal minimal 4 desimal, samakan satuan panjang, lalu terapkan hukum sinus [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Basis $c=1{,}45\text{ km}$, $A=48^\circ 18'=48{,}3^\circ$, $B=62^\circ 42'=62{,}7^\circ$: $C=69^\circ$, $a\approx 1{,}159\text{ km}$, $b\approx 1{,}380\text{ km}$. Latihan: selesaikan $c=850\text{ m}, A=37^\circ 15', B=54^\circ 45'$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji koreksi refraksi atmosfer maupun proyeksi peta UTM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pengolahan data lapangan nyata di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis $48^\circ 30'$ sebagai $48{,}3^\circ$ alih-alih $48{,}5^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan ASA dengan variabel simbolik dan perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan ASA dengan variabel simbolik dan perbandingan dalam rangkaian latihan terstruktur susunan sudut–sisi–sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan panjang sisi yang dicari sebagai ekspresi trigonometri dalam parameter $d, \alpha, \beta$ tanpa angka.</p>
  <h4>Poin bahasan</h4><p>Pemodelan simbolik; penyederhanaan menggunakan $\sin(180^\circ-\alpha-\beta)=\sin(\alpha+\beta)$; uji dimensi satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Misal $x = d\frac{\sin\alpha}{\sin(\alpha+\beta)}$ atau tinggi gabungan $h = d\frac{\sin\alpha\sin\beta}{\sin(\alpha+\beta)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun persamaan dalam variabel simbolik terlebih dahulu, baru masukkan uji angka khusus untuk memverifikasi rumus [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga dengan alas $d$ dan sudut alas $\alpha, \beta$, buktikan tinggi ke alas memenuhi $h=d\frac{\sin\alpha\sin\beta}{\sin(\alpha+\beta)}$. Uji dengan $d=10, \alpha=45^\circ, \beta=45^\circ$: $h=5$ (cocok!). Latihan: turunkan ekspresi keliling segitiga dalam $d,\alpha,\beta$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan diferensiasi atau optimasi kalkulus.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aljabar trigonometri menuju desain model umum Bab 16 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Meninggalkan $\sin(180^\circ-\alpha-\beta)$ tanpa menyederhanakannya saat soal meminta bentuk paling ringkas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur Kasus Ambigu SSA</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih ketajaman klasifikasi dan penyelesaian tuntas untuk soal tanpa solusi, solusi tunggal, maupun dua solusi sekaligus.</p>
  <details>
  <summary><h3>A. Paket klasifikasi cepat 0, 1, atau 2 solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah paket klasifikasi cepat 0, 1, atau 2 solusi dalam rangkaian latihan terstruktur kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penentuan jumlah solusi SSA tanpa langsung menyelesaikan seluruh segitiga.</p>
  <h4>Poin bahasan</h4><p>Uji sudut tumpul dulu, lalu bandingkan $a$ dengan $h=b\sin A$ dan $b$ untuk sudut lancip.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria cepat $N=0$ ($a \lt h$), $N=1$ ($a=h$ atau $a \ge b$), $N=2$ ($h \lt a \lt b$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 4 kolom: Data | Nilai $h$ | Ketaksamaan | $N$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 4 soal: (1) $A=38^\circ, b=14, a=8$ ($h\approx 8{,}62 \to N=0$); (2) $A=30^\circ, b=18, a=9$ ($h=9 \to N=1$); (3) $A=40^\circ, b=15, a=12$ ($h\approx 9{,}64 \to N=2$); (4) $A=110^\circ, b=12, a=10$ ($N=0$). Latihan: klasifikasikan 6 set data tambahan.</p>
  <h4>Batas Cakupan</h4><p>Hanya penentuan nilai $N$; perhitungan penuh unsur dikerjakan di Subbab B–D.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung bagi pohon keputusan Bab 7/A.</p>
  <h4>Kesalahan umum</h4><p>Mengira $a=15, b=15, A=40^\circ$ mempunyai dua segitiga berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Latihan penyelesaian tuntas kasus dua solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan penyelesaian tuntas kasus dua solusi dalam rangkaian latihan terstruktur kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan jawaban kembar lengkap beserta verifikasi jumlah dan hasil kali akar sisi ketiga.</p>
  <h4>Poin bahasan</h4><p>Pemisahan blok Solusi 1 (lancip) dan Solusi 2 (tumpul); pengecekan $c_1+c_2=2b\cos A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keduanya memakai $A, a, b$ yang sama dengan $B_1+B_2=180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $(B_1, C_1, c_1)$, lalu $(B_2, C_2, c_2)$, kemudian konfirmasi identitas $c_1+c_2=2b\cos A$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=28^\circ, b=20, a=13$ ($h\approx 9{,}39$): Solusi 1 memberi $B_1\approx 46{,}25^\circ, C_1\approx 105{,}75^\circ, c_1\approx 26{,}65$; Solusi 2 memberi $B_2\approx 133{,}75^\circ, C_2\approx 18{,}25^\circ, c_2\approx 8{,}68$. Cek: $26{,}65+8{,}68=35{,}33 \approx 2(20)\cos 28^\circ=35{,}32$. Latihan: selesaikan kedua cabang untuk $A=36^\circ, b=25, a=18$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa kendala fisik tambahan.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan identitas Bab 7/D.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan $B_1$ dengan $C_2$ saat menghitung panjang $c_1$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan mendeteksi soal mustahil tanpa solusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan mendeteksi soal mustahil tanpa solusi dalam rangkaian latihan terstruktur kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca berani dan tepat menyatakan 'tidak ada segitiga memenuhi' disertai alasan aljabar dan geometris.</p>
  <h4>Poin bahasan</h4><p>Bukti penolakan: $\sin B \gt 1$ untuk $A$ lancip, atau sisi lawan sudut tumpul tidak terpanjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Alasan formal: $\sin B = \frac{b\sin A}{a} \gt 1$ melanggar rentang $[-1,1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan baik ketaksamaan $a \lt h$ maupun nilai rasio $\sin B \gt 1$ sebagai dua bukti saling menguatkan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=54^\circ, b=16, a=11$: $h=16\sin 54^\circ\approx 12{,}94 \gt 11$, dan $\sin B\approx 1{,}177 \gt 1$. Kesimpulan: tidak ada segitiga. Latihan: tuliskan alasan penolakan formal untuk $(A=125^\circ, b=14, a=14)$ dan $(A=62^\circ, b=20, a=15)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah angka soal agar menjadi valid kecuali diminta.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti saringan awal Bab 3/E.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengambil $\arcsin(1/1{,}177)$ untuk memaksa keluarnya sebuah sudut.</p>
  </details>
  <details>
  <summary><h3>D. Latihan kasus tunggal ($a=h$ dan $a \ge b$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan kasus tunggal ($a=h$ dan $a \ge b$) dalam rangkaian latihan terstruktur kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan segitiga SSA tunggal baik yang membentuk sudut siku-siku maupun segitiga miring biasa.</p>
  <h4>Poin bahasan</h4><p>Pengenalan cepat bahwa $a \ge b$ menjamin sudut $B \le A$ sehingga suplemen $B_2$ mustahil memenuhi $A+B_2 \lt 180^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $a \ge b$, maka $\sin B \le \sin A$ dan $B$ dipaksa lancip.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari $B_1=\arcsin(b\sin A/a)$, tunjukkan $A+B_2 \ge 180^\circ$ secara singkat, lalu selesaikan $C$ dan $c$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi $A=44^\circ, b=11, a=17$: karena $17 \gt 11$, hanya 1 solusi. $\sin B\approx 0{,}4495$, $B\approx 26{,}71^\circ$, $C\approx 109{,}29^\circ$, $c\approx 23{,}10$. Latihan: selesaikan $(A=30^\circ, b=24, a=12)$ dan $(A=52^\circ, b=9, a=14)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan metode vektor untuk segitiga tunggal.</p>
  <h4>Keterkaitan</h4><p>Membedakan cabang $N=1$ dari cabang $N=2$ di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mencatat $B_2=153{,}29^\circ$ sebagai solusi kedua tanpa menjumlahkan $44^\circ+153{,}29^\circ=197{,}29^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menentukan selang parameter $a$ dan $b$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan menentukan selang parameter $a$ dan $b$ dalam rangkaian latihan terstruktur kasus ambigu ssa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan masalah balik: diberikan $A$ dan satu sisi, tentukan interval panjang sisi kedua agar muncul tepat 0, 1, atau 2 segitiga.</p>
  <h4>Poin bahasan</h4><p>Penerjemahan ketaksamaan $b\sin A \lt a \lt b$ menjadi selang terbuka dan titik ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $b$ tetap: $a \in (b\sin A, b)$ memberi 2 solusi. Jika $a$ tetap: $b \in (a, a/\sin A)$ memberi 2 solusi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pertidaksamaan majemuk dan periksa kedua titik ujung ($a=b\sin A$ dan $a=b$) secara terpisah [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $A=30^\circ, a=10$, tentukan semua $b$ agar terbentuk tepat dua segitiga: syarat $b\sin 30^\circ \lt 10 \lt b \iff 10 \lt b \lt 20$. Latihan: tentukan interval $a$ untuk 0, 1, dan 2 segitiga saat $A=60^\circ, b=18$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada satu variabel bebas dengan $A \in (0^\circ, 90^\circ)$.</p>
  <h4>Keterkaitan</h4><p>Melatih pemahaman struktural mendalam menuju Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda pertidaksamaan tertutup $[10, 20]$ alih-alih selang terbuka $(10, 20)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Soal Cerita Navigasi dan Jarak Dua Kapal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum sinus pada skenario maritim, navigasi udara, dan penentuan posisi mercusuar dengan bahasa arah kompas (azimuth).</p>
  <details>
  <summary><h3>A. Konversi arah kompas dan sudut haluan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konversi arah kompas dan sudut haluan dalam rangkaian soal cerita navigasi dan jarak dua kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah keterangan bearing tiga digit (misalnya $065^\circ$ atau $\text{U }25^\circ\text{ T}$) menjadi sudut interior segitiga.</p>
  <h4>Poin bahasan</h4><p>Arah Utara sejajar pada dua titik berbeda (sudut dalam sepihak berjumlah $180^\circ$); perbedaan azimuth terhadap sudut dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Azimuth $\theta \in [000^\circ, 360^\circ)$ diukur searah jarum jam dari arah Utara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar garis vertikal Utara di setiap titik pengamat/kapal, tuliskan semua sudut terhadap Utara, lalu hitung sudut interior segitiga [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pelabuhan $B$ berada pada bearing $070^\circ$ dari $A$; maka bearing $A$ dari $B$ adalah $070^\circ+180^\circ=250^\circ$. Jika kapal $C$ berbearing $120^\circ$ dari $A$ dan $210^\circ$ dari $B$, maka $\angle A=50^\circ, \angle B=40^\circ, \angle C=90^\circ$. Latihan: cari sudut interior dari bearing $035^\circ$, $110^\circ$, dan $235^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi bidang datar lokal (jarak $\lt 50\text{ km}$); navigasi bola/ortodromik ada di kelompok 05.</p>
  <h4>Keterkaitan</h4><p>Memperluas panduan kata kunci Bab 9/E.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $180^\circ$ secara keliru sehingga sudut interior melebihi $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung jarak dua kapal dari satu titik pantau</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung jarak dua kapal dari satu titik pantau dalam rangkaian soal cerita navigasi dan jarak dua kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan segitiga posisi kapal yang dipantau oleh dua stasiun pantai (konfigurasi ASA).</p>
  <h4>Poin bahasan</h4><p>Garis pantai sebagai sisi apit $c$; sudut pandang kedua stasiun; jarak langsung tiap kapal ke stasiun.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis $AB=d$, sudut interior $\alpha, \beta$, jarak $AC=d\sin\beta/\sin(\alpha+\beta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan koordinat arah terlebih dahulu pada sketsa kasar agar posisi relatif kiri/kanan kapal tidak tertukar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua mercusuar $A,B$ terpisah $18\text{ km}$ ke arah timur-barat mengamati kapal $C$ di utara garis $AB$ pada bearing $042^\circ$ dari $A$ dan $310^\circ$ dari $B$: sudut interior $\angle A=48^\circ, \angle B=40^\circ, \angle C=92^\circ$, sehingga $AC\approx 11{,}58\text{ km}$ dan $BC\approx 13{,}38\text{ km}$. Latihan: hitung ulang jika bearing dari $B$ berubah menjadi $295^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa memperhitungkan arus laut atau kecepatan kapal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus tertutup ASA Bab 5/B dalam konteks maritim.</p>
  <h4>Kesalahan umum</h4><p>Menukar sudut $42^\circ$ langsung sebagai sudut dalam segitiga tanpa mengurangkannya dari $90^\circ$ (arah Timur).</p>
  </details>
  <details>
  <summary><h3>C. Kasus navigasi ambigu pada jangkauan radar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kasus navigasi ambigu pada jangkauan radar dalam rangkaian soal cerita navigasi dan jarak dua kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan dua posisi kapal yang mungkin saat jarak dari kapal ke stasiun diketahui tetapi sudut hadapnya menghasilkan SSA.</p>
  <h4>Poin bahasan</h4><p>Visualisasi lingkaran jangkauan radar memotong garis haluan kapal; interpretasi kedua titik temu.</p>
  <h4>Definisi &amp; notasi</h4><p>Haluan lurus membentuk sinar $AB$; jarak tetap $r$ dari titik $C$ memotong sinar di dua titik $B_1, B_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kondisi $h=b\sin A \lt r \lt b$; sajikan kedua jarak tempuh beserta waktu tiba masing-masing [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Kapal meninggalkan pelabuhan $A$ pada sudut $30^\circ$ dari arah mercusuar $C$ ($AC=12\text{ km}$). Kapal mencapai jarak $8\text{ km}$ dari $C$: karena $h=6 \lt 8 \lt 12$, terdapat dua posisi yaitu $B_1\approx 15{,}69\text{ km}$ dan $B_2\approx 5{,}10\text{ km}$ dari $A$. Latihan: cari dua waktu tempuh jika laju kapal $10\text{ knot}$ ($18{,}52\text{ km/jam}$).</p>
  <h4>Batas Cakupan</h4><p>Menganggap kapal melaju dengan haluan dan kecepatan konstan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata paling langsung dari Bab 7/B.</p>
  <h4>Kesalahan umum</h4><p>Menyebut hanya posisi pertama $5{,}10\text{ km}$ dan melewatkan posisi kedua saat kapal terus berlayar menjauh.</p>
  </details>
  <details>
  <summary><h3>D. Jarak terdekat kapal terhadap garis pantai atau terumbu batu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah jarak terdekat kapal terhadap garis pantai atau terumbu batu dalam rangkaian soal cerita navigasi dan jarak dua kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai tinggi tegak lurus $h=b\sin A$ untuk menentukan jarak aman minimum suatu rute pelayaran.</p>
  <h4>Poin bahasan</h4><p>Perhitungan titik pendekatan terdekat (CPA); perbandingan jarak aman terhadap radius bahaya terumbu batu.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\min} = b\sin A$, tercapai saat $\angle B=90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sudut antara haluan kapal dan garis ke rintangan; bila $d_{\min} \lt r_{\text{bahaya}}$, rute wajib dikoreksi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Kapal berlayar lurus melewati terumbu batu sejauh $15\text{ km}$ pada sudut awal $28^\circ$ dari haluan: jarak terdekat $d_{\min}=15\sin 28^\circ\approx 7{,}04\text{ km}$. Jika zona terlarang berjari-jari $5\text{ km}$, kapal aman. Latihan: tentukan sudut belok minimum agar jarak terdekat minimal $9\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya objek diam (terumbu batu/mercusuar); pertemuan dua kapal bergerak memakai vektor (Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan nilai ambang tinggi $h$ pada Bab 6 dengan keselamatan navigasi.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan jarak awal $15\text{ km}$ terhadap radius bahaya $5\text{ km}$ dan langsung menyatakan aman.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi rute patah dua segmen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah rekonstruksi rute patah dua segmen dalam rangkaian soal cerita navigasi dan jarak dua kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang lintasan saat kapal berbelok dan kembali menuju titik pantau menggunakan kombinasi sudut berpelurus.</p>
  <h4>Poin bahasan</h4><p>Penguraian informasi 'berlayar ke arah $X$ lalu berbelok ke $Y$' menjadi sudut dalam segitiga tempuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut interior di titik belok dihitung dari selisih arah balik segmen 1 dan arah maju segmen 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat sudut dalam berseberangan untuk memperoleh sudut belok, lalu periksa apakah terbentuk AAS/ASA atau SSA [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $A$, kapal menuju $B$ pada bearing $060^\circ$, lalu ke $C$ pada bearing $160^\circ$. Bearing balik $B\to A$ adalah $240^\circ$, sehingga sudut dalam $\angle ABC=240^\circ-160^\circ=80^\circ$. Jika $AC$ terlihat pada bearing $110^\circ$ dari $A$ dan $AB=10\text{ km}$, maka $\angle A=50^\circ, \angle C=50^\circ$, sehingga $BC=10\text{ km}$. Latihan: selesaikan bila bearing $A\to C$ adalah $125^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi bahan bakar atau efek arus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis jalur gabungan pada Bab 15 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut belok luar $100^\circ$ adalah sudut interior segitiga tanpa mengurangkannya dari $180^\circ$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Menaksir Banyak Segitiga yang Mungkin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji pertanyaan eksistensi dan pencacahan segitiga secara analitik, termasuk variasi geometri saat satu parameter sudut atau sisi digeser terus-menerus.</p>
  <details>
  <summary><h3>A. Diagram fase jumlah solusi pada bidang $(a/b, A)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah diagram fase jumlah solusi pada bidang $(a/b, A)$ dalam rangkaian menaksir banyak segitiga yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan daerah $N=0, 1, 2$ dalam satu grafik kurva batas $a/b = \sin A$ dan garis horizontal $a/b = 1$.</p>
  <h4>Poin bahasan</h4><p>Normalisasi tanpa dimensi $r = a/b$; wilayah di bawah kurva $\sin A$ ($N=0$), di antara $\sin A$ dan $1$ untuk $A \lt 90^\circ$ ($N=2$), serta di atas $1$ ($N=1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tak berdimensi $r=a/b$; kurva batas $r=\sin A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $r=a/b$ dan plot pasangan titik $(A, r)$ terhadap kurva $\sin A$ serta garis $r=1$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $A=45^\circ$, $\sin 45^\circ\approx 0{,}707$: titik $(45^\circ, 0{,}6)$ ada di wilayah $N=0$; $(45^\circ, 0{,}85)$ di $N=2$; $(45^\circ, 1{,}2)$ di $N=1$. Latihan: plot 5 pasangan $(A,r)$ pada sketsa sumbu $0^\circ \lt A \lt 180^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya peta konseptual 2D tanpa membuktikan kekontinuan diferensial.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh matriks Bab 7 ke dalam satu gambar utuh.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik di atas garis $r=1$ saat $A \gt 90^\circ$ ke wilayah $N=2$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung segitiga bulat dengan syarat sudut tetap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung segitiga bulat dengan syarat sudut tetap dalam rangkaian menaksir banyak segitiga yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencacah banyaknya nilai bilangan bulat $a$ yang memenuhi kasus dua solusi saat $A$ dan $b$ diketahui.</p>
  <h4>Poin bahasan</h4><p>Ubah $b\sin A \lt a \lt b$ menjadi batas bawah $\lfloor b\sin A \rfloor + 1$ dan batas atas $b-1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{\text{bulat}} = (b-1) - \lfloor b\sin A \rfloor$ untuk $b$ bulat positif dan $A \lt 90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $h=b\sin A$ hingga 3 desimal, tentukan bilangan bulat terkecil $\gt h$ dan terbesar $\lt b$, lalu cacah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $A=30^\circ, b=17$: $h=8{,}5$, sehingga $a \in \{9,10,\dots,16\}$ memberikan 8 segitiga ganda (masing-masing menghasilkan 2 segitiga, total 16). Latihan: hitung banyak $a$ bulat yang menghasilkan dua segitiga untuk $A=45^\circ, b=14$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung kelayakan $a$ bulat; tidak mensyaratkan $c$ bulat (triplet Heronian).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pertidaksamaan kontinu Bab 12/E dengan pencacahan diskrit.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik ujung $a=17$ ke dalam pencacahan kasus dua solusi.</p>
  </details>
  <details>
  <summary><h3>C. Uji eksistensi bila sudut $A$ yang menjadi parameter</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji eksistensi bila sudut $a$ yang menjadi parameter dalam rangkaian menaksir banyak segitiga yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas sudut maksimum $A_{\max}$ agar pasangan sisi $(a,b)$ dengan $a \lt b$ masih dapat membentuk segitiga.</p>
  <h4>Poin bahasan</h4><p>Dari $\sin A \le a/b$, diperoleh sudut kritis $A_{\max}=\arcsin(a/b)$ di mana segitiga tepat siku-siku.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $a \lt b$: $0^\circ \lt A \lt \arcsin(a/b)$ memberi $N=2$; $A=\arcsin(a/b)$ memberi $N=1$; $A \gt \arcsin(a/b)$ memberi $N=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio $a/b$, periksa bila $a \ge b$ maka $A$ bebas di $(0^\circ,180^\circ)$ dengan $N=1$, sebaliknya hitung $\arcsin(a/b)$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $a=9, b=15$: $a/b=0{,}6$, sehingga $A_{\max}=\arcsin(0{,}6)\approx 36{,}87^\circ$. Sudut $A=40^\circ$ tidak dapat membentuk segitiga. Latihan: tentukan $A_{\max}$ untuk pasangan $(a=7, b=14)$ dan $(a=12, b=10)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada variasi satu sudut bebas dengan dua sisi tetap.</p>
  <h4>Keterkaitan</h4><p>Membalik sudut pandang dari Bab 7 yang biasanya memvariasikan $a$.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $b/a$ di dalam $\arcsin$ lalu mendapat Math Error.</p>
  </details>
  <details>
  <summary><h3>D. Analisis transisi ketika sudut $B$ digerakkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah analisis transisi ketika sudut $b$ digerakkan dalam rangkaian menaksir banyak segitiga yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak perubahan panjang $c$ dan sudut $C$ ketika sisi $a$ membesar perlahan dari $h$ ke $b$ lalu melewati $b$.</p>
  <h4>Poin bahasan</h4><p>Perilaku cabang $c_2 \to 0$ saat $a \to b^-$, dan peleburan $B_1=B_2=90^\circ$ saat $a \to h^+$.</p>
  <h4>Definisi &amp; notasi</h4><p>Limit kasus batas: $\lim_{a\to h^+} (c_1-c_2)=0$; $\lim_{a\to b^-} c_2=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel 4 baris nilai $a$ meningkat dan amati konvergensi $c_1, c_2, B_1, B_2$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=30^\circ, b=10$ ($h=5$): saat $a=5{,}1$, $c_1\approx 9{,}67, c_2\approx 7{,}66$ (selisih mengecil); saat $a=9{,}9$, $c_2\approx 0{,}12$ hampir lenyap! Latihan: susun tabel serupa untuk $A=40^\circ, b=10$ dengan $a=6{,}5; 7{,}5; 9{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Eksplorasi numerik tanpa teknik limit formal kalkulus.</p>
  <h4>Keterkaitan</h4><p>Menguatkan intuisi geometris untuk stabilitas solusi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua solusi menghilang secara mendadak tanpa melalui peleburan atau penyusutan ke nol.</p>
  </details>
  <details>
  <summary><h3>E. Masalah terbuka seleksi segitiga berpersyaratan ganda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah masalah terbuka seleksi segitiga berpersyaratan ganda dalam rangkaian menaksir banyak segitiga yang mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring keluarga segitiga valid berdasarkan kendala tambahan seperti keliling minimum atau sudut lancip seluruhnya.</p>
  <h4>Poin bahasan</h4><p>Syarat segitiga lancip: ketiga sudut $\lt 90^\circ$; uji otomatis cabang $B_1$ pada SSA.</p>
  <h4>Definisi &amp; notasi</h4><p>Cabang 2 pada SSA ($B_2 \gt 90^\circ$) selalu tumpul; hanya Cabang 1 yang berpeluang lancip ($C_1 \lt 90^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua cabang, periksa apakah $\max(A, B_i, C_i) \lt 90^\circ$ untuk menyaring segitiga lancip [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $A=50^\circ, b=10, a=8$: Solusi 1 memberi $B_1\approx 73{,}25^\circ, C_1\approx 56{,}75^\circ$ (lancip!); Solusi 2 memberi $B_2\approx 106{,}75^\circ$ (tumpul, ditolak). Latihan: uji apakah $A=30^\circ, b=10, a=7$ memiliki solusi segitiga lancip.</p>
  <h4>Batas Cakupan</h4><p>Hanya kendala sudut sederhana, bukan optimasi linear.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan filter keputusan praktis pada Bab 15 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menyangka Solusi 1 pada kasus dua solusi pasti selalu segitiga lancip (padahal $C_1$ bisa tumpul jika $A+B_1 \lt 90^\circ$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Hukum Sinus dan Pengukuran Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode triangulasi sederhana, penentuan tinggi menara tak terjangkau alasnya, dan evaluasi toleransi pengukuran sudut teodolit.</p>
  <details>
  <summary><h3>A. Pengukuran tinggi objek dengan alas tak terjangkau</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pengukuran tinggi objek dengan alas tak terjangkau dalam rangkaian hukum sinus dan pengukuran lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tinggi gedung atau pohon ketika pengamat tidak dapat mengukur jarak horizontal langsung ke kaki objek.</p>
  <h4>Poin bahasan</h4><p>Dua pengukuran elevasi $\alpha, \beta$ pada garis lurus berjarak $d$; triangulasi awal memakai hukum sinus lalu sinus siku-siku.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi $H = d\frac{\sin\alpha\sin\beta}{\sin(\beta-\alpha)}$ dengan $\beta \gt \alpha$ dan pengamat searah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: tentukan sudut puncak $\gamma=\beta-\alpha$. Langkah 2: cari jarak miring $s=d\sin\alpha/\sin(\beta-\alpha)$. Langkah 3: hitung $H=s\sin\beta$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamat bergerak maju $d=30\text{ m}$ menuju menara sehingga sudut elevasi naik dari $32^\circ$ menjadi $49^\circ$: $\gamma=17^\circ$, $s=30\sin 32^\circ/\sin 17^\circ\approx 54{,}38\text{ m}$, $H=s\sin 49^\circ\approx 41{,}04\text{ m}$. Latihan: hitung tinggi menara bila $d=50\text{ m}$, $\alpha=25^\circ$, $\beta=40^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tinggi mata pengamat sama pada kedua titik berdiri dan tanah datar horizontal.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode ASA Bab 5 dan rasio siku-siku Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Memakai sudut $\beta$ sebagai sudut interior segitiga alih-alih pelurusnya $180^\circ-\beta$.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan jarak antar dua puncak di seberang lembah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penentuan jarak antar dua puncak di seberang lembah dalam rangkaian hukum sinus dan pengukuran lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur jarak antara dua titik tak terjangkau $P, Q$ dari dua stasiun dasar $A, B$ di satu sisi lembah.</p>
  <h4>Poin bahasan</h4><p>Dua segitiga terhubung berbagi sisi basis $AB$: hitung $AP$ dan $AQ$ dengan hukum sinus.</p>
  <h4>Definisi &amp; notasi</h4><p>Geometri segiempat planar $ABQP$; penguraian sudut bertingkat di $A$ dan $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $\triangle ABP$ untuk $AP$, selesaikan $\triangle ABQ$ untuk $AQ$; jika sudut apit $\angle PAQ$ diketahui, serahkan ke Buku 17 untuk $PQ$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Basis $AB=100\text{ m}$: di $A$, sudut ke $P$ adalah $78^\circ$ dan ke $Q$ adalah $42^\circ$; di $B$, sudut ke $P$ adalah $60^\circ$ dan ke $Q$ adalah $85^\circ$. Diperoleh $AP\approx 129{,}43\text{ m}$ dan $AQ\approx 124{,}74\text{ m}$. Latihan: hitung pula panjang $BP$ dan $BQ$ memakai hukum sinus.</p>
  <h4>Batas Cakupan</h4><p>Langkah terakhir mencari $PQ$ melalui SAS dialihkan ke Buku 17 sesuai batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara kerja triangulasi survei profesional.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan sudut ke $P$ dan $Q$ di satu titik tanpa memperhatikan apakah keduanya sepihak atau berlawanan pihak.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi tinggi instrumen dan pengamat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah koreksi tinggi instrumen dan pengamat dalam rangkaian hukum sinus dan pengukuran lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rumus triangulasi dasar dengan tinggi tripod teodolit atau tinggi mata pengamat.</p>
  <h4>Poin bahasan</h4><p>Pemisahan segitiga optik di atas garis bidik horizontal dari jarak vertikal tanah ke lensa alat.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_{\text{total}} = H_{\text{optik}} + h_{\text{alat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan seluruh perhitungan hukum sinus pada bidang sejajar mata, baru tambahkan $h_{\text{alat}}$ satu kali di akhir [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada hasil Subbab A ($H_{\text{optik}}\approx 41{,}04\text{ m}$), bila tinggi tripod teodolit $1{,}65\text{ m}$, tinggi aktual menara adalah $42{,}69\text{ m}$. Latihan: hitung tinggi puncak jika kedua titik berdiri memiliki selisih tinggi tanah $0{,}8\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya koreksi tinggi konstan; beda elevasi miring dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menambahkan realisme lapangan terhadap model ideal Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan tinggi alat $1{,}65\text{ m}$ di dalam rumus sinus sebelum mengalikan jarak.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur tinggi objek di atas bukit berlereng</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur tinggi objek di atas bukit berlereng dalam rangkaian hukum sinus dan pengukuran lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum sinus saat pengamat berdiri pada tanah miring bersudut $\theta$ terhadap horizontal.</p>
  <h4>Poin bahasan</h4><p>Segitiga miring tidak lagi siku-siku di kaki menara; semua sudut dikoreksi terhadap sudut lereng $\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut antara lereng dan tiang vertikal adalah $90^\circ-\theta$ (saat pengamat di bawah lereng).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sudut puncak $\gamma=90^\circ-\beta$ dan sudut dasar $\alpha-\theta$, lalu langsung terapkan hukum sinus [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Lereng miring $\theta=15^\circ$, jarak miring dari kaki menara sepanjang lereng $d=40\text{ m}$, elevasi puncak $\beta=52^\circ$: sudut dalam bawah $52^\circ-15^\circ=37^\circ$, sudut puncak $90^\circ-52^\circ=38^\circ$, tinggi menara $h=40\sin 37^\circ/\sin 38^\circ\approx 39{,}10\text{ m}$. Latihan: hitung tinggi bila pengamat berdiri di atas lereng.</p>
  <h4>Batas Cakupan</h4><p>Hanya lereng bidang lurus dengan sudut $\theta$ seragam.</p>
  <h4>Keterkaitan</h4><p>Transisi langsung menuju kajian kasus lahan miring pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus tangen $h=d\tan\beta$ pada tanah miring tanpa memperhitungkan sudut lereng $\theta$.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi ketidakpastian sudut teodolit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah evaluasi ketidakpastian sudut teodolit dalam rangkaian hukum sinus dan pengukuran lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir rentang batas bawah dan atas tinggi objek bila sudut elevasi memiliki toleransi baca $\pm 0{,}5^\circ$.</p>
  <h4>Poin bahasan</h4><p>Analisis batas ekstrem: hitung $H_{\min}$ dan $H_{\max}$ pada sudut baca terjauh yang masih konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar selang ketidakpastian $\Delta H = (H_{\max}-H_{\min})/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ulang pada $(\alpha+\delta, \beta-\delta)$ dan $(\alpha-\delta, \beta+\delta)$ untuk melihat skenario terburuk [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab A ($d=30\text{ m}, \alpha=32^\circ, \beta=49^\circ$), pasangan sudut ekstrem $(\alpha=32{,}5^\circ, \beta=48{,}5^\circ)$ memperkecil selisih baca ke $16^\circ$ sehingga $H=30\frac{\sin 32{,}5^\circ\sin 48{,}5^\circ}{\sin 16^\circ}\approx 43{,}80\text{ m}$ ($+6{,}7\%$ dari $41{,}04\text{ m}$). Latihan: ukur sensitivitas bila jarak geser $d$ diperbesar menjadi $60\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan batas skenario, bukan propagasi varians statistik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan analisis sensitivitas Bab 5/D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan galat sudut $\pm 0{,}5^\circ$ hanya berdampak $\pm 0{,}5\%$ pada jarak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Gabungan Hukum Sinus dan Teorema Pythagoras</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pemecahan bangun kompleks dengan memadukan segitiga sembarang (hukum sinus) dan segitiga siku-siku (Pythagoras) dalam satu alur berurutan.</p>
  <details>
  <summary><h3>A. Penguraian segitiga sembarang menjadi dua siku-siku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penguraian segitiga sembarang menjadi dua siku-siku dalam rangkaian gabungan hukum sinus dan teorema pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan segitiga menggunakan garis tinggi internal sehingga dapat diverifikasi bersamaan lewat hukum sinus dan Pythagoras.</p>
  <h4>Poin bahasan</h4><p>Pembagian alas $c = c_1 + c_2$; tinggi bersama $h$ sebagai penghubung kedua segitiga siku-siku.</p>
  <h4>Definisi &amp; notasi</h4><p>$h = b\sin A$, $c_1 = b\cos A$, $a^2 = h^2 + (c-c_1)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hukum sinus untuk mencari elemen pertama, lalu gunakan Pythagoras pada segitiga tinggi untuk verifikasi independen [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Segitiga $A=40^\circ, c=20, B=65^\circ$ ($C=75^\circ$): hukum sinus memberi $a\approx 13{,}31, b\approx 18{,}77$. Proyeksi memberi $h\approx 12{,}07, c_1\approx 14{,}38, c_2\approx 5{,}62$, dan $\sqrt{12{,}07^2+5{,}62^2}\approx 13{,}31$ (cocok!). Latihan: terapkan dekomposisi sama pada segitiga tumpul.</p>
  <h4>Batas Cakupan</h4><p>Garis tinggi dipakai untuk dekomposisi bangun datar; bukan pengganti hukum kosinus Buku 17.</p>
  <h4>Keterkaitan</h4><p>Memadukan rasio Buku 02 dengan Bab 2 dan 4.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $c_1$ dari $c$ tanpa menyadari kaki tinggi berada di luar ruas saat sudut $A$ tumpul.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung diagonal dan tinggi rangka jembatan truss</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung diagonal dan tinggi rangka jembatan truss dalam rangkaian gabungan hukum sinus dan teorema pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis panjang batang penyangga pada segmen rangka segitiga asimetris yang berbagi simpul vertikal.</p>
  <h4>Poin bahasan</h4><p>Transmisi panjang dari segmen siku-siku pertama menuju segmen sembarang kedua memakai hukum sinus.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang batang miring $L_i$ dan sudut sambungan $\phi_i$ antar batang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sisi tegak/miring memakai Pythagoras terlebih dahulu, lalu pakai sebagai sisi diketahui pada segitiga sebelahnya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Bentang bawah $6\text{ m}$ dengan tiang tegak $4\text{ m}$ memberi rusuk miring $s=\sqrt{6^2+4^2}=2\sqrt{13}\approx 7{,}211\text{ m}$. Segitiga bersebelahan bertumpu pada $s$ dengan sudut $38^\circ$ dan $64^\circ$ menghasilkan batang lanjut $7{,}211\sin 38^\circ/\sin 78^\circ\approx 4{,}539\text{ m}$. Latihan: hitung batang kedua dalam segitiga lanjutan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Analisis geometri panjang saja; gaya tarik/tekan struktural dibahas di bidang Teknik Mesin/Sipil.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan praktis koordinasi dua teorema di bidang konstruksi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut di simpul antara dua batang selalu membentuk $90^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung jarak tiga dimensi sederhana lewat dua bidang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung jarak tiga dimensi sederhana lewat dua bidang dalam rangkaian gabungan hukum sinus dan teorema pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang kabel atau tali penahan tiang vertikal menggunakan kombinasi bidang datar horizontal dan bidang vertikal siku-siku.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: hukum sinus pada alas datar untuk jarak kaki jangkar. Tahap 2: Pythagoras di bidang vertikal untuk panjang kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{kabel}} = \sqrt{H_{\text{tiang}}^2 + d_{\text{alas}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan sketsa menjadi tampak atas (planar hukum sinus) dan tampak samping (siku-siku Pythagoras) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua jangkar $A,B$ berjarak $18\text{ m}$ melihat kaki tiang $C$ dengan $\angle A=50^\circ, \angle B=62^\circ$: $AC\approx 17{,}14\text{ m}, BC\approx 14{,}87\text{ m}$. Jika tinggi tiang $20\text{ m}$, kabel dari $A$ sepanjang $\sqrt{20^2+17{,}14^2}\approx 26{,}34\text{ m}$. Latihan: hitung panjang kabel dari $B$.</p>
  <h4>Batas Cakupan</h4><p>Hanya objek vertikal tegak lurus bidang datar; tiang miring memerlukan trigonometri ruang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri bidang Bab 15 dengan konsep awal 3D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan jarak datar dan tinggi secara langsung atau memasukkan $20\text{ m}$ ke hukum sinus alas.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan jarak garis singgung dan jari-jari lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan jarak garis singgung dan jari-jari lingkaran dalam rangkaian gabungan hukum sinus dan teorema pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengombinasikan sifat sudut siku-siku garis singgung lingkaran dengan hukum sinus untuk mencari jarak titik luar.</p>
  <h4>Poin bahasan</h4><p>Segitiga $OAP$ siku-siku di $A$ (titik singgung) bersama segitiga luar $PAB$ yang sembarang.</p>
  <h4>Definisi &amp; notasi</h4><p>$PO = \sqrt{R^2 + PA^2}$, dikaitkan dengan sisi bersama pada $\triangle PAB$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai seluruh sudut $90^\circ$ antara jari-jari dan garis singgung sebelum menyusun proporsi sinus [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Lingkaran berjari-jari $9\text{ cm}$, panjang garis singgung $PA=12\text{ cm}$: Pythagoras memberi $PO=15\text{ cm}$. Dari sudut $\angle APB=40^\circ$, hukum sinus pada segitiga luar menentukan jarak ke titik pengamat $B$. Latihan: susun langkah menghitung jarak $PB$ jika $\angle PAB=75^\circ$ dan $\angle PBA=50^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada garis singgung tunggal terhadap satu lingkaran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi lingkaran luar Bab 8 dengan geometri garis singgung.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis dari pusat ke titik tengah tali busur sama panjang dengan jarak ke titik luar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan integrasi bangun segiempat tak beraturan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan integrasi bangun segiempat tak beraturan dalam rangkaian gabungan hukum sinus dan teorema pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecahkan seluruh sisi dan diagonal segiempat yang terbelah menjadi satu segitiga siku-siku dan satu segitiga sembarang.</p>
  <h4>Poin bahasan</h4><p>Alur kerja dua tahap: kunci sisi persekutuan (diagonal) sebagai penghubung kedua bangun.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagonal $d=\overline{BD}$ membagi $ABCD$ menjadi $\triangle ABD$ (siku-siku) dan $\triangle BCD$ (sembarang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $\triangle ABD$ tuntas dengan Pythagoras/tangen, catat $d$ presisi penuh, lalu masuk ke $\triangle BCD$ dengan hukum sinus [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segiempat $ABCD$ dengan $\angle A=90^\circ, AB=8\text{ m}, AD=15\text{ m}$, diperoleh $d=17\text{ m}$. Jika pada $\triangle BCD$, $\angle C=55^\circ$ dan $\angle CBD=48^\circ$, maka $CD=17\sin 48^\circ/\sin 55^\circ\approx 15{,}42\text{ m}$ dan $BC\approx 20{,}23\text{ m}$. Latihan: hitung keliling total segiempat $ABCD$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa membahas luas segiempat siklik (Brahmagupta).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dekomposisi poligon bidang miring Bab 18 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan diagonal penghubung terlalu kasar sebelum memasukkannya ke perhitungan segitiga kedua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Protokol Pemeriksaan dan Verifikasi Hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan prosedur pemeriksaan independen 5 langkah untuk memastikan tidak ada kesalahan logika, tanda, pembulatan, maupun kasus terlewat dalam penyelesaian akhir.</p>
  <details>
  <summary><h3>A. Pemeriksaan jumlah sudut dan konsistensi domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan jumlah sudut dan konsistensi domain dalam rangkaian protokol pemeriksaan dan verifikasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh sudut hasil berada di $(0^\circ, 180^\circ)$ dan berjumlah tepat $180^\circ$ dalam batas toleransi pembulatan.</p>
  <h4>Poin bahasan</h4><p>Uji $A+B+C=180^\circ \pm 0{,}02^\circ$; uji tidak ada sisi nol atau negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat wajib: $a,b,c \gt 0$ dan $|(A+B+C)-180^\circ| \le 0{,}02^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tulis baris 'Cek sudut:' tepat di bawah jawaban akhir sebelum melanjutkan ke uji sisi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil sudut $38{,}42^\circ + 74{,}18^\circ + 67{,}41^\circ = 180{,}01^\circ$ (lolos toleransi pembulatan 2 desimal). Latihan: temukan galat pada tiga set sudut hasil siswa.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji ketaksamaan sisi.</p>
  <h4>Keterkaitan</h4><p>Langkah 1 dari protokol verifikasi menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan hasil $A+B+C=181{,}2^\circ$ dengan dalih sekadar pembulatan.</p>
  </details>
  <details>
  <summary><h3>B. Uji kesesuaian urutan sisi terhadap sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji kesesuaian urutan sisi terhadap sudut dalam rangkaian protokol pemeriksaan dan verifikasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa urutan naik ketiga sisi identik dengan urutan naik ketiga sudut di hadapannya.</p>
  <h4>Poin bahasan</h4><p>Pembandingan peringkat $(a,b,c)$ dan $(A,B,C)$; deteksi cepat kesalahan tertukar pasangan huruf.</p>
  <h4>Definisi &amp; notasi</h4><p>$A \lt B \lt C \iff a \lt b \lt c$; jika dua sudut sama maka dua sisi juga sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kedua urutan secara sejajar menggunakan tanda $\lt$ atau $=$; gagal bila ada satu saja inversi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga $A=32^\circ, B=58^\circ, C=90^\circ$: urutan sudut $A \lt B \lt C$ wajib cocok dengan $a=5{,}30 \lt b=8{,}48 \lt c=10{,}00$. Latihan: identifikasi inversi pada 4 hasil segitiga lengkap.</p>
  <h4>Batas Cakupan</h4><p>Uji kualitatif cepat; tidak mendeteksi kesalahan penskalaan merata.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teorema monotonisitas Bab 3/A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda sama dengan saat dua sudut identik tetapi hasil sisi berbeda jauh akibat pembulatan salah.</p>
  </details>
  <details>
  <summary><h3>C. Uji ulang memakai persamaan proyeksi independen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji ulang memakai persamaan proyeksi independen dalam rangkaian protokol pemeriksaan dan verifikasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebenaran panjang dan sudut menggunakan identitas $a=b\cos C+c\cos B$ yang tidak berasal langsung dari hukum sinus.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fungsi trigonometri (kosinus vs sinus) mampu menangkap kekeliruan input atau sudut tumpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga persamaan proyeksi: $a=b\cos C+c\cos B$, $b=c\cos A+a\cos C$, $c=a\cos B+b\cos A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan lima besaran ke salah satu persamaan proyeksi dan hitung residu $|a - (b\cos C+c\cos B)|$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil $A=115^\circ, B=28^\circ, C=37^\circ, a=21{,}08, b=10{,}92, c=14{,}00$: uji $b\cos A+a\cos B = 10{,}92(-0{,}4226)+21{,}08(0{,}8829) \approx -4{,}615+18{,}612=13{,}997 \approx 14{,}00$ (lulus!). Latihan: verifikasi ulang dua soal dari Bab 11.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan pembuktian hukum kosinus Buku 17.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan teknik verifikasi Bab 4/E ke standar wajib seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\cos 115^\circ$ bernilai positif sehingga persamaan proyeksi gagal dicocokkan.</p>
  </details>
  <details>
  <summary><h3>D. Uji konsistensi diameter lingkaran luar $2R$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah uji konsistensi diameter lingkaran luar $2R$ dalam rangkaian protokol pemeriksaan dan verifikasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ketiga nisbah $a/\sin A$, $b/\sin B$, dan $c/\sin C$ menghasilkan angka yang sama dalam batas $0{,}05\%$.</p>
  <h4>Poin bahasan</h4><p>Komparasi ketiga nilai $2R$ dari hasil akhir; sensitif terhadap kesalahan penyalinan angka digit.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta_{\text{rel}} = \frac{\max(k_i)-\min(k_i)}{\text{rata-rata}(k_i)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $k_1=a/\sin A, k_2=b/\sin B, k_3=c/\sin C$; periksa galat relatif $\lt 0{,}001$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada segitiga $a=14{,}87, A=63^\circ, b=12{,}40, B=48^\circ, c=15{,}60, C=69^\circ$: peroleh $k_1=16{,}689, k_2=16{,}686, k_3=16{,}710$; residu maksimum $0{,}14\%$ (akibat pembulatan 2 desimal pada $c$). Latihan: uji $k_i$ pada satu hasil SSA Bab 12.</p>
  <h4>Batas Cakupan</h4><p>Hanya konsistensi internal terhadap hukum sinus; tetap harus dipasangkan dengan Subbab C.</p>
  <h4>Keterkaitan</h4><p>Menggunakan makna diameter Bab 8/A sebagai alat audit cepat.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan jawaban sudah benar hanya karena ketiga $k_i$ sama, padahal sudut awal salah disalin.</p>
  </details>
  <details>
  <summary><h3>E. Audit khusus cabang ganda dan satuan akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah audit khusus cabang ganda dan satuan akhir dalam rangkaian protokol pemeriksaan dan verifikasi hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa penutup sebelum menyerahkan solusi soal SSA atau soal cerita.</p>
  <h4>Poin bahasan</h4><p>Pastikan: cabang kedua sudah diuji; satuan meter/km/derajat tertulis; hasil masuk akal secara fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar 5 centang: (1) Domain, (2) Urutan, (3) Proyeksi, (4) Cabang SSA, (5) Satuan fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri tanda centang tertulis untuk tiap tahap; tolak jawaban jika satu poin belum diperiksa [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit pada soal Bab 13/C: dua posisi kapal $5{,}10\text{ km}$ dan $15{,}69\text{ km}$ sama-sama lolos proyeksi, cek satuan km, dan cek kedua cabang positif. Latihan: audit lengkap satu pekerjaan soal cerita Bab 15.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan laporan statistik formal.</p>
  <h4>Keterkaitan</h4><p>Pintu mutu akhir sebelum penerapan sintesis Bab 18 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Melupakan satuan panjang pada soal cerita berskala campuran meter dan kilometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Segitiga Sembarang, Skala, dan Perancangan Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum sinus pada transformasi kesebangunan, pembacaan skala peta arsitektur, dan perancangan rangka model fisik proporsional.</p>
  <details>
  <summary><h3>A. Invariansi sudut dan penskalaan linier</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah invariansi sudut dan penskalaan linier dalam rangkaian segitiga sembarang, skala, dan perancangan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa memperbesar seluruh sisi segitiga dengan faktor $s$ mempertahankan sudut sekaligus menggandakan $2R$ sebesar $s$.</p>
  <h4>Poin bahasan</h4><p>Hukum kesebangunan AAA; dampak faktor skala $s$ pada sisi, keliling, dan diameter lingkaran luar.</p>
  <h4>Definisi &amp; notasi</h4><p>$a'=sa, b'=sb, c'=sc \implies R'=sR$ dan $A'=A, B'=B, C'=C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut dari model kecil sekali saja, lalu kalikan seluruh panjang sisi dengan faktor skala $s$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Model jembatan berskala $1:250$ memiliki sisi segitiga $8\text{ cm}, 11\text{ cm}$ dengan sudut $A=42^\circ, B=63^\circ$. Panjang sebenarnya adalah $20\text{ m}, 27{,}5\text{ m}$, sedangkan sudut tetap $42^\circ, 63^\circ, 75^\circ$. Latihan: hitung sisi ketiga nyata dan diameter lingkaran luar nyata.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skala luas ($s^2$) atau volume ($s^3$) secara ekstensif.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kembali konsep rasio sinus Bab 3/B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan besar sudut dalam derajat dengan faktor skala $s$.</p>
  </details>
  <details>
  <summary><h3>B. Konversi skala peta topografi dan jarak lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konversi skala peta topografi dan jarak lapangan dalam rangkaian segitiga sembarang, skala, dan perancangan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah ukuran segitiga yang diukur memakai penggaris dan busur pada peta berskala menjadi jarak lapangan aktual.</p>
  <h4>Poin bahasan</h4><p>Arti notasi $1:N$ dalam satuan sentimeter; toleransi pembacaan busur derajat pada peta cetak.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{nyata}} = d_{\text{peta}} \times N / 100$ (dalam meter bila $d_{\text{peta}}$ dalam cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur garis basis dan dua sudut di peta, selesaikan segitiga di satuan peta dulu, baru konversi ke meter/km di baris akhir [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peta $1:50{,}000$, dua titik dasar berjarak $4{,}2\text{ cm}$ ($2{,}1\text{ km}$). Sudut pandang ke puncak bukit terbaca $54^\circ$ dan $67^\circ$: jarak di peta $4{,}2\sin 67^\circ/\sin 59^\circ\approx 4{,}51\text{ cm}$, setara $2{,}26\text{ km}$ di lapangan. Latihan: hitung jarak sisi kedua dalam kilometer.</p>
  <h4>Batas Cakupan</h4><p>Abaikan distorsi proyeksi peta lengkung untuk wilayah kecil.</p>
  <h4>Keterkaitan</h4><p>Menyokong latihan lapangan Bab 15 dan kasus lahan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi skala $1:50{,}000$ menjadi $5\text{ km/cm}$ alih-alih $0{,}5\text{ km/cm}$.</p>
  </details>
  <details>
  <summary><h3>C. Desain kuda-kuda atap asimetris proporsional</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah desain kuda-kuda atap asimetris proporsional dalam rangkaian segitiga sembarang, skala, dan perancangan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan panjang kaso dan balok tarik pada struktur atap miring tidak simetris memakai sudut kemiringan berbeda.</p>
  <h4>Poin bahasan</h4><p>Sudut kemiringan kiri $\alpha$ dan kanan $\beta$ terhadap bentang horizontal $L$; panjang kedua sisi miring atap.</p>
  <h4>Definisi &amp; notasi</h4><p>$s_{\text{kiri}}=L\frac{\sin\beta}{\sin(\alpha+\beta)}$, $s_{\text{kanan}}=L\frac{\sin\alpha}{\sin(\alpha+\beta)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan sudut puncak $\gamma=180^\circ-\alpha-\beta$, hitung kedua sisi miring, lalu hitung tinggi bubungan $h=s_{\text{kiri}}\sin\alpha$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Atap berbentang $12\text{ m}$ dengan kemiringan kiri $25^\circ$ dan kanan $35^\circ$: $\gamma=120^\circ$, $s_{\text{kiri}}=12\sin 35^\circ/\sin 120^\circ\approx 7{,}95\text{ m}$, $s_{\text{kanan}}\approx 5{,}86\text{ m}$, tinggi $h\approx 3{,}36\text{ m}$. Latihan: hitung kebutuhan panjang kayu jika diberi tritisan (overhang) $0{,}8\text{ m}$ di kedua sisi.</p>
  <h4>Batas Cakupan</h4><p>Hanya panjang geometris penampang; perhitungan beban angin dan ketebalan profil baja di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung formula ASA Bab 5/B.</p>
  <h4>Kesalahan umum</h4><p>Memakai kemiringan rata-rata $30^\circ$ sehingga posisi bubungan dan panjang kaso tidak akurat.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi pemilihan posisi patok penentu $2R$ minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah optimasi pemilihan posisi patok penentu $2R$ minimum dalam rangkaian segitiga sembarang, skala, dan perancangan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi desain segitiga rangka paling ringkas yang memuat dua titik tetap dengan sudut puncak sebesar mungkin.</p>
  <h4>Poin bahasan</h4><p>Karena $2R = c/\sin C$, diameter luar terkecil untuk basis tetap $c$ tercapai saat $\sin C=1$ ($C=90^\circ$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\min} = c/2$ tepat ketika sudut hadap $C$ siku-siku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $R$ pada $C=60^\circ, 75^\circ, 90^\circ, 105^\circ$ untuk menunjukkan puncak efisiensi di $90^\circ$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jarak dua sensor tetap $c=20\text{ m}$, diameter lingkaran luar $2R$ sebesar $23{,}09\text{ m}$ pada $C=60^\circ$, turun ke minimum $20\text{ m}$ pada $C=90^\circ$, lalu naik lagi ke $20{,}71\text{ m}$ pada $C=105^\circ$. Latihan: tentukan $R_{\min}$ dan posisi titik $C$ jika $c=14\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis nilai maksimum fungsi sinus sederhana tanpa turunan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali hukum sinus diperluas Bab 8 dengan keputusan desain.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar sudut $C$ menjadi tumpul terus memperkecil jari-jari lingkaran luar.</p>
  </details>
  <details>
  <summary><h3>E. Latihan duplikasi skala dengan kesalahan cetak sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan duplikasi skala dengan kesalahan cetak sudut dalam rangkaian segitiga sembarang, skala, dan perancangan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah gambar blueprint teknik yang hanya memuat tiga sisi dan satu sudut masih konsisten secara skala.</p>
  <h4>Poin bahasan</h4><p>Uji kesebangunan melalui kesamaan rasio $a/\sin A, b/\sin B, c/\sin C$ terhadap ukuran tercatat pada gambar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika dua nilai $a/\sin A$ berbeda $\gt 2\%$, gambar mengandung salah cetak label atau sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konstanta $k$ tiap pasangan tertulis pada gambar, deteksi pasangan ganjil yang melanggar rasio [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gambar teknik memuat $a=12\text{ cm}, A=35^\circ$ ($k\approx 20{,}92$), $b=15\text{ cm}, B=46^\circ$ ($k\approx 20{,}85$), dan $c=18\text{ cm}, C=99^\circ$ ($k\approx 18{,}22$ — salah cetak!). Latihan: cari nilai panjang $c$ yang benar agar konsisten dengan $(a,A)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya audit konsistensi gambar 2D segitiga tunggal.</p>
  <h4>Keterkaitan</h4><p>Penerapan praktis uji $2R$ Bab 17/D.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sudut $C$ tanpa memeriksa terlebih dahulu apakah jumlah $A+B+C$ sudah $180^\circ$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Komprehensif Pengukuran Lahan Miring</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memadukan seluruh keterampilan hukum sinus—mulai dari konversi sudut lereng, triangulasi dua tahap, penyaringan kasus ambigu, validasi proyeksi, hingga audit ketelitian—dalam satu studi kasus lahan miring yang utuh.</p>
  <details>
  <summary><h3>A. Deskripsi tapak miring dan pengumpulan data survei</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah deskripsi tapak miring dan pengumpulan data survei dalam rangkaian kajian kasus komprehensif pengukuran lahan miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan model skematik sebidang lahan berbentuk segitiga pada lereng bukit dengan data terbatas dari dua titik patok bawah.</p>
  <h4>Poin bahasan</h4><p>Data awal: garis batas bawah $AB=85{,}0\text{ m}$, kemiringan lereng, serta bacaan sudut horizontal dan elevasi teodolit.</p>
  <h4>Definisi &amp; notasi</h4><p>Patok $A, B$ pada kontur bawah; patok puncak $C$ lebih tinggi; sudut bidang miring vs sudut proyeksi horizontal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar tampak atas dan potongan samping secara berdampingan, pisahkan besaran bidang miring dari proyeksi datar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Diberi data survei: $AB=85{,}0\text{ m}$, sudut bidang $\angle CAB=58^\circ 30'$, $\angle CBA=64^\circ 15'$, sudut elevasi sepanjang $AC$ sebesar $14^\circ$. Catat seluruh satuan secara konsisten. Latihan: susun daftar parameter mana yang diketahui dan mana yang wajib dihitung.</p>
  <h4>Batas Cakupan</h4><p>Lahan dimodelkan sebagai satu bidang miring planar; kontur bergelombang majemuk berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memulai kajian sintesis akhir menggunakan standar pemetaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan bacaan jarak miring $AC$ dengan jarak horizontal peta tanpa memisahkan kedua bidang.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan panjang batas lahan melalui triangulasi ASA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penentuan panjang batas lahan melalui triangulasi ASA dalam rangkaian kajian kasus komprehensif pengukuran lahan miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang kedua batas miring $AC$ dan $BC$ pada bidang lahan menggunakan hukum sinus.</p>
  <h4>Poin bahasan</h4><p>Perhitungan sudut puncak $\angle ACB$; evaluasi sisi menggunakan konstanta memori penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>$\angle C = 180^\circ - 58{,}5^\circ - 64{,}25^\circ = 57{,}25^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $AC = 85\sin 64{,}25^\circ/\sin 57{,}25^\circ$ dan $BC = 85\sin 58{,}5^\circ/\sin 57{,}25^\circ$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: $AC\approx 91{,}03\text{ m}$ dan $BC\approx 86{,}17\text{ m}$. Nilai keliling pagar miring total $P = 85{,}0+91{,}03+86{,}17=262{,}20\text{ m}$. Latihan: hitung ulang jika patok $B$ bergeser sehingga $\angle CBA$ menjadi $66^\circ 15'$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menentukan keliling dan panjang batas; perhitungan luas lahan dialihkan ke Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5 dan 11 pada kasus batas tanah nyata.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\angle C$ ke $57^\circ$ sehingga keliling batas bergeser lebih dari $1\text{ m}$.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi horizontal batas lahan dan beda elevasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah proyeksi horizontal batas lahan dan beda elevasi dalam rangkaian kajian kasus komprehensif pengukuran lahan miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah panjang batas miring $AC$ menjadi proyeksi datar pada peta kadaster serta menentukan beda tinggi patok $C$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan komponen horizontal $d_h = AC\cos\theta$ dan komponen vertikal $\Delta z = AC\sin\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut kemiringan garis $AC$ adalah $\theta=14^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan rasio siku-siku pada potongan samping untuk memperoleh proyeksi peta dan tinggi $C$ di atas $A$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $AC\approx 91{,}03\text{ m}$ dan $\theta=14^\circ$: proyeksi datar $d_h\approx 88{,}33\text{ m}$, beda tinggi $\Delta z\approx 22{,}02\text{ m}$. Cek Pythagoras: $\sqrt{88{,}33^2+22{,}02^2}\approx 91{,}03\text{ m}$. Latihan: cari sudut kemiringan garis $BC$ bila $B$ lebih tinggi $4\text{ m}$ dari $A$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kemiringan linier seragam sepanjang garis batas.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 16/C (bidang horizontal vs vertikal).</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak miring $91{,}03\text{ m}$ langsung sebagai jarak pada peta datar.</p>
  </details>
  <details>
  <summary><h3>D. Analisis potensi ambiguitas saat data batas hilang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah analisis potensi ambiguitas saat data batas hilang dalam rangkaian kajian kasus komprehensif pengukuran lahan miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mensimulasikan kondisi ketika patok $C$ terhalang sehingga hanya diketahui $AB=85\text{ m}$, sudut $A=38^\circ$, dan jarak pita ukur $BC=60\text{ m}$.</p>
  <h4>Poin bahasan</h4><p>Munculnya konfigurasi SSA pada sengketa batas tanah; penentuan dua lokasi kandidat patok $C_1$ dan $C_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$h = 85\sin 38^\circ\approx 52{,}33\text{ m} \lt 60 \lt 85 \implies N=2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua lokasi patok $(C_1, AC_1)$ dan $(C_2, AC_2)$ lengkap dengan sudutnya, lalu tandai perlu patok tambahan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Diperoleh $\sin C\approx 0{,}8722$: Solusi 1 ($C_1\approx 60{,}71^\circ, B_1\approx 81{,}29^\circ, AC_1\approx 96{,}33\text{ m}$) dan Solusi 2 ($C_2\approx 119{,}29^\circ, B_2\approx 22{,}71^\circ, AC_2\approx 37{,}63\text{ m}$). Latihan: tentukan nilai minimum panjang pita $BC$ agar solusi terhindar dari kasus tanpa segitiga.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum sertifikasi agraria; hanya pemodelan geometris posisi patok.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan risiko nyata kasus ambigu Bab 6–7 di bidang pertanahan.</p>
  <h4>Kesalahan umum</h4><p>Memasang patok di $AC_1=96{,}33\text{ m}$ tanpa menyadari adanya posisi sah kedua di $AC_2=37{,}63\text{ m}$.</p>
  </details>
  <details>
  <summary><h3>E. Validasi silang menyeluruh data kajian kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah validasi silang menyeluruh data kajian kasus dalam rangkaian kajian kasus komprehensif pengukuran lahan miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan kelima gerbang pemeriksaan Bab 17 pada seluruh angka hasil triangulasi lahan miring.</p>
  <h4>Poin bahasan</h4><p>Cek jumlah sudut, urutan sisi-sudut, persamaan proyeksi $b\cos C+c\cos B=a$, kesamaan $2R$, dan toleransi alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar verifikasi residu proyeksi $\lt 0{,}05\text{ m}$ dan kesamaan $2R$ dalam $0{,}1\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel verifikasi satu halaman berisi nilai uji, hasil perhitungan, dan status Lulus/Ulang [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Subbab B ($a=BC=86{,}17, b=AC=91{,}03, c=AB=85{,}00$): cek $b\cos A+a\cos B = 91{,}03\cos 58{,}5^\circ+86{,}17\cos 64{,}25^\circ \approx 47{,}56+37{,}44=85{,}00\text{ m}$ (residu $0{,}00\text{ m}$!). Latihan: lakukan uji kesamaan $2R$ untuk ketiga sisi pada Solusi 1 dan 2 Subbab D.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi matematis internal, bukan kalibrasi pabrikan teodolit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh protokol mutu Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek ulang salah satu persamaan hukum sinus yang dipakai saat mencari hasil.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan laporan teknis dan transisi ke Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah ringkasan laporan teknis dan transisi ke buku 17 dalam rangkaian kajian kasus komprehensif pengukuran lahan miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan angka final lahan miring siap serah terima beserta catatan kebutuhan alat lanjutan dari Buku 17.</p>
  <h4>Poin bahasan</h4><p>Format ringkasan eksekutif teknis: batas pagar, elevasi, peta datar, dan batas ketidakpastian $\pm 0{,}5^\circ$; kebutuhan perhitungan luas.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar serah terima: panjang sisi $(AB,AC,BC)$, sudut dalam, proyeksi datar, $\Delta z$, dan catatan batas $2R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan semua angka final dengan satuan baku, tandai masalah yang memerlukan rumus luas atau hukum kosinus (SAS/SSS) untuk dirujuk ke Buku 17 [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Kesimpulan lahan: keliling pagar $262{,}20\text{ m}$, beda tinggi puncak $22{,}02\text{ m}$, diameter lingkaran luar bidang $2R\approx 101{,}07\text{ m}$; untuk menentukan luas permukaan miring guna perhitungan kebutuhan bibit/rumput, rujuk rumus luas segitiga di Buku 17. Latihan akhir: susun laporan ringkas serupa untuk data tapak segitiga tumpul pilihan sendiri.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh ruang lingkup Buku 16; hukum kosinus, rumus luas $\frac{1}{2}ab\sin C$, dan Heron dibahas penuh di Buku 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara rapi akhir Buku 16 dengan pembuka Buku 17 dan aplikasi vektor Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan estimasi luas menggunakan rumus $\frac{1}{2}\times\text{alas}\times\text{sisi miring}$ sebagai pengganti tinggi tegak lurus.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
<li><strong>[S1]</strong> Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (ed. 7). Cengage Learning. ISBN 978-1-305-07175-9.</li>
<li><strong>[S2]</strong> Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021). <em>Trigonometry</em> (ed. 12). Pearson. ISBN 978-0-13-592418-1.</li>
<li><strong>[S3]</strong> Sullivan, M. (2019). <em>Algebra and Trigonometry</em> (ed. 11). Pearson. ISBN 978-0-13-516307-8.</li>
<li><strong>[S4]</strong> Abramson, J., Falduto, V., Gross, R., Lippman, D., Rasmussen, M., dkk. (2021). <em>Precalculus</em> (ed. 2). OpenStax, Rice University. ISBN 978-1-71149-400-5.</li>
<li><strong>[S5]</strong> Gelfand, I. M., &amp; Saul, M. (2001). <em>Trigonometry</em> (Gelfand Mathematical Seminar). Birkh&auml;user Boston. ISBN 978-0-8176-3914-3.</li>
<li><strong>[S6]</strong> Axler, S. (2016). <em>Precalculus: A Prelude to Calculus</em> (ed. 3). John Wiley &amp; Sons. ISBN 978-1-119-32151-4.</li>
</ol>
