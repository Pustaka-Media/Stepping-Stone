<h1>Pohon Keputusan dan Nilai Harap Keputusan</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 08. Matematika Terapan | Rumpun 06. Analisis Keputusan dan Permainan | Buku 38.</p>
<p><strong>Batas Cakupan:</strong> Buku 38 membahas pohon keputusan, simbol dan tata letak grafis, nilai harap moneter (EMV), penelusuran balik (<em>backward induction</em>), pohon keputusan multitahap, nilai informasi sempurna (EVPI) dan informasi sampel (EVSI), pembaruan Bayes operasional dalam pohon, opsi menunggu dengan diskonto, serta kajian kasus terpadu. Kriteria keputusan risiko satu tahap dan utilitas umum berada di Buku 37; konsep strategi dan nilai permainan dua pemain berada di Buku 39; strategi campuran maximin–minimax berada di Buku 40; serta teori peluang dan inferensi statistika Bayesian umum dirujuk ke cabang Probabilitas dan Statistika (Buku 28–32).</p>
<p><strong>Prasyarat &amp; Pembaca Sasaran:</strong> Mahasiswa sarjana matematika, teknik industri, manajemen, statistika terapan, serta analis keputusan yang telah mengenal peluang dasar, peluang bersyarat, dan aljabar linear sederhana.</p>

<h2>Daftar Bab Buku 38</h2>

<details>
<summary><h2>Bab 1: Gagasan Dasar Pohon Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan kerangka konseptual pohon keputusan sebagai representasi grafis masalah keputusan berurutan di bawah ketidakpastian, terpisah dari kriteria risiko satu tahap (Buku 37).</p>
  <details>
  <summary><h3>A. Hakikat keputusan berurutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ciri keputusan multitahap yang saling bergantung sepanjang waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi apakah suatu masalah nyata memerlukan pohon keputusan berurutan atau cukup diselesaikan dengan tabel satu tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keputusan statis satu tahap dan keputusan dinamis bertahap</li>
    <li>Ketergantungan antara pilihan awal, informasi baru, dan tindakan lanjutan</li>
    <li>Peran waktu dalam mengurutkan keputusan serta kejadian acak dari kiri ke kanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan berurutan adalah rangkaian pilihan ($d_1, d_2, \dots, d_k$) yang dipisahkan oleh kejadian acak ($\theta_1, \theta_2, \dots, \theta_k$) sehingga pilihan berikutnya bergantung pada hasil sebelumnya (Raiffa, 1968).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi struktur: (1) daftar semua titik pilihan beserta waktunya; (2) petakan kejadian acak yang terungkap di antara pilihan; (3) periksa apakah keputusan $d_2$ dapat berubah setelah $\theta_1$ diketahui. Jika ya, masalah bersifat berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan memutuskan membangun pabrik kecil ($d_1$), mengamati permintaan tahun pertama ($\theta_1$: tinggi/rendah), lalu memutuskan ekspansi ($d_2$). Dengan 2 pilihan awal, 2 keadaan pasar, dan 2 pilihan lanjutan pada permintaan tinggi (1 pada rendah), terbentuk 3 lintasan keputusan–kejadian. Latihan: tuliskan apakah pembelian satu kali polis asuransi tanpa opsi perpanjangan tergolong berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya mengklasifikasikan struktur waktu masalah keputusan; konversi simbol grafis dibahas di Bab 2 dan perhitungan nilai harap dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh Buku 38; membedakan ranah Buku 38 dari tabel keputusan statis pada Buku 37. <strong>Sumber:</strong> Raiffa (1968), Bab 1; Clemen &amp; Reilly (2014), Bab 1–2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan keputusan lanjutan yang sebenarnya tetap tidak berubah terlepas dari hasil acak sehingga pohon membengkak tanpa guna.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan pohon keputusan dan tabel hasil</h3></summary>
  <p><strong>Catatan:</strong> Menimbang kapan diagram pohon lebih informatif dibanding matriks payoff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih representasi model yang paling ringkas dan akurat untuk struktur masalah keputusan yang dihadapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas matriks satu tahap ketika jumlah tahap lebih dari satu</li>
    <li>Keterbacaan alur kronologis pada diagram bercabang</li>
    <li>Kelebihan tabel untuk masalah simetris berdimensi besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel hasil (<em>payoff table</em>) memetakan fungsi $V(a_i, s_j)$ untuk satu himpunan tindakan $A$ dan satu himpunan keadaan $S$. Pohon keputusan memperluasnya menjadi graf berarah tak bersiklus (<em>directed acyclic graph</em>) berbentuk pohon berakar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria pemilihan: gunakan tabel jika $|T| = 1$ (satu tahap) dan daftar aksi simetris; gunakan pohon jika $|T| \ge 2$ atau jika aksi yang tersedia di tahap kedua bergantung pada keadaan alam yang terjadi (struktur asimetris).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Masalah 1 tahap dengan 3 pilihan investasi dan 4 skenario ekonomi menghasilkan tabel $3 \times 4 = 12$ sel (ringkas). Masalah 2 tahap di mana skenario 'resesi' memunculkan opsi 'tutup cabang' sementara 'ekspansi' memunculkan opsi 'tambah shift' lebih jelas digambarkan dalam pohon dengan 9 simpul akhir. Latihan: buat daftar 2 kelebihan pohon dan 2 kelebihan tabel untuk masalah tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi numerik lengkap dari tabel ke pohon baru dikerjakan di Bab 12; subbab ini berfokus pada keputusan pemilihan representasi.</p>
  <h4>Keterkaitan</h4>
  <p>Berpijak pada konsep keputusan berurutan (1A) dan menyiapkan pembaca untuk konvensi simbol (Bab 2). <strong>Sumber:</strong> Raiffa (1968), Bab 1; Clemen &amp; Reilly (2014), Bab 1–2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa masalah tiga tahap ke dalam satu matriks datar raksasa yang menyembunyikan hubungan sebab-akibat waktu.</p>
  </details>
  <details>
  <summary><h3>C. Tiga unsur inti pembentuk model</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alternatif tindakan, keadaan alam, dan hasil akhir dalam satu kesatuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar lengkap tindakan yang dapat dikontrol, kejadian di luar kendali, serta ukuran hasil yang relevan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alternatif tindakan sebagai variabel terkendali pengambil keputusan</li>
    <li>Keadaan alam (<em>states of nature</em>) sebagai ketidakpastian eksternal</li>
    <li>Hasil akhir (<em>payoff</em>) sebagai konsekuensi bersih dari kombinasi keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model keputusan didefinisikan oleh tripel $(A, S, V)$ dengan $A = \{a_1, \dots, a_m\}$ himpunan alternatif, $S = \{s_1, \dots, s_n\}$ himpunan keadaan alam, dan $V: A \times S \to \mathbb{R}$ fungsi konsekuensi (Clemen &amp; Reilly, 2014).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah inventarisasi: (1) pastikan alternatif saling meniadakan (<em>mutually exclusive</em>) dan mencakup opsi 'tidak melakukan apa-apa'; (2) pastikan keadaan alam saling lepas dan lengkap secara kolektif (<em>MECE</em>); (3) ukur setiap hasil dalam satuan tunggal yang konsisten (mis. juta rupiah nilai kini).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus sewa kios bazar: $A = \{\text{sewa besar, sewa kecil, batal}\}$, $S = \{\text{ramai, sedang, sepi}\}$, dan $V$ adalah laba bersih dalam juta rupiah (mis. sewa besar saat ramai = $+18$, saat sepi = $-10$; batal di semua keadaan = $0$). Latihan: lengkapi unsur $(A, S, V)$ untuk keputusan membawa payung atau tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penentuan bobot utilitas subjektif (milik Buku 37) ataupun penaksiran peluang dari data sampel (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 1A–1B dan menjadi bahan baku langsung bagi penggambaran simpul di Bab 2. <strong>Sumber:</strong> Raiffa (1968), Bab 1; Clemen &amp; Reilly (2014), Bab 1–2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan hasil yang diinginkan (mis. 'untung besar') ke dalam himpunan alternatif tindakan $A$, padahal pengambil keputusan hanya mengendalikan aksinya.</p>
  </details>
  <details>
  <summary><h3>D. Asumsi rasionalitas dan kriteria nilai harap</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konteks mengapa nilai harap dipakai sebagai ukuran pembanding utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan syarat berlakunya kriteria nilai harap moneter sebagai panduan pilihan di dalam pohon keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna netralitas risiko (<em>risk neutrality</em>) pada skala proyek relatif kecil</li>
    <li>Prinsip pilihan berdasarkan ekspektasi dibandingkan skenario tunggal</li>
    <li>Indikator kapan kriteria EMV mulai perlu didampingi ukuran risiko lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria <em>Expected Monetary Value</em> (EMV) mengasumsikan pengambil keputusan bersikap netral risiko, yaitu fungsi utilitas $u(x) = \alpha x + \beta$ dengan $\alpha &gt; 0$ sehingga $\arg\max E[u(X)] = \arg\max E[X]$ (Hillier &amp; Lieberman, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan EMV: (1) cek apakah kerugian terburuk mengancam kelangsungan finansial; (2) cek apakah keputusan bersifat berulang atau portofolio; (3) bila kerugian terburuk dapat menyebabkan kebangkrutan, catat bahwa EMV harus dilengkapi batas risiko atau analisis sensitivitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Taruhan A memberi $+100$ juta (peluang $0,5$) atau $-80$ juta ($0,5$) sehingga $\text{EMV}(A) = +10$ juta. Bagi perusahaan beraset Rp50 miliar, taruhan ini layak diuji dengan EMV. Bagi usaha bermodal Rp60 juta, rugi Rp80 juta menyebabkan insolvensi meski EMV positif. Latihan: jelaskan apakah keputusan membeli tiket lotre seharga Rp10.000 dengan EMV Rp4.000 rasional menurut EMV.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan penuh teori utilitas von Neumann–Morgenstern dan koefisien penghindaran risiko berada di luar Buku 38 (dirujuk ke Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar interpretasi perhitungan EMV di Bab 3 dan diskusi keterbatasan di Bab 17. <strong>Sumber:</strong> Raiffa (1968), Bab 1; Clemen &amp; Reilly (2014), Bab 1–2; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai harap selalu aman hanya karena angkanya positif, tanpa memeriksa dampak skenario kerugian terburuk terhadap kapasitas modal.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja lima langkah pemodelan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta jalan kerja terstruktur dari rumusan masalah hingga rekomendasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan siklus lengkap pembangunan dan evaluasi pohon keputusan secara sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan masalah dan batasan horizon waktu</li>
    <li>Strukturisasi pohon serta pengisian peluang dan payoff</li>
    <li>Evaluasi induksi mundur, uji sensitivitas, dan dokumentasi keputusan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus analisis keputusan Raiffa (1968): (1) Strukturisasi masalah $\to$ (2) Pengisian ketidakpastian &amp; peluang $\to$ (3) Penilaian konsekuensi $\to$ (4) Optimisasi/induksi mundur $\to$ (5) Analisis sensitivitas &amp; nilai informasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa alur kerja: pastikan setiap cabang berlabel jelas, satuan mata uang seragam, jumlah peluang di setiap simpul peluang tepat $1,00$, dan rekomendasi akhir menyertakan rencana kontingensi tahap berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk proyek renovasi toko senilai Rp300 juta, tahap (1) menetapkan 2 opsi (renovasi/tunda), tahap (2) memasukkan peluang permintaan tinggi $0,6$ dan rendah $0,4$, tahap (3) mengisi laba bersih 1 tahun, tahap (4) memilih EMV terbesar, dan tahap (5) menguji apakah keputusan berubah jika peluang turun menjadi $0,45$. Latihan: urutkan 5 aktivitas acak analisis survei lokasi sesuai siklus di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail matematis masing-masing langkah akan diurai bertahap pada Bab 2–17; subbab ini adalah panduan navigasi keseluruhan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantarkan langsung ke konvensi simbol grafis pada Bab 2. <strong>Sumber:</strong> Raiffa (1968), Bab 1; Clemen &amp; Reilly (2014), Bab 1–2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat menghitung angka pada pohon sebelum memastikan definisi masalah dan opsi alternatif sudah lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Simbol, Konvensi, dan Tata Letak Pohon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan notasi visual pohon keputusan—simpul kotak, lingkaran, segitiga, cabang, dan aturan kelengkapan peluang—agar diagram dapat dibaca dan diaudit tanpa salah tafsir.</p>
  <details>
  <summary><h3>A. Simpul keputusan dan cabang alternatif</h3></summary>
  <p><strong>Catatan:</strong> Mengunci makna grafis simpul kotak dan aturan pelabelan tindakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar simpul keputusan yang mewakili pilihan sepenuhnya berada di bawah kendali pengambil keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol persegi ($□$) sebagai penanda simpul keputusan</li>
    <li>Pencantuman label tindakan dan biaya langsung pada cabang keluar</li>
    <li>Prinsip bahwa pengambil keputusan hanya memilih satu cabang keluar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul keputusan $D_k$ dilambangkan persegi ($□$). Setiap busur keluar $(D_k, v_i)$ merepresentasikan satu alternatif tindakan $a_i \in A(D_k)$ dengan biaya awal $c(a_i) \ge 0$ dicantumkan tepat di atas atau di bawah cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan gambar: (1) beri nomor unik ($D_1, D_2, \dots$) pada setiap simpul persegi; (2) tempatkan biaya eksekusi di dekat pangkal cabang; (3) pastikan tidak ada peluang yang ditulis pada cabang keluar simpul persegi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpul $D_1$ bercabang tiga: 'Sewa penuh (Rp120 juta)', 'Sewa bagi hasil (Rp40 juta)', dan 'Tidak menyewa (Rp0)'. Ketiganya saling meniadakan dan tidak memiliki angka peluang. Latihan: perbaiki diagram yang menempatkan peluang $0,7$ pada cabang 'Buka cabang baru'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengatur tata letak dan makna simpul keputusan; perhitungan eliminasi cabang dibahas di Bab 4–5.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada unsur alternatif (1C) dan menjadi prasyarat penomoran simpul pada Bab 4 dan Bab 6. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 3; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan peluang pada cabang keluar simpul keputusan karena keliru menganggap pilihan sendiri bersifat acak.</p>
  </details>
  <details>
  <summary><h3>B. Simpul peluang dan cabang kejadian alam</h3></summary>
  <p><strong>Catatan:</strong> Mengunci makna grafis simpul lingkaran dan penulisan bobot peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar simpul peluang dengan kejadian yang jelas, saling lepas, dan lengkap secara kolektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol lingkaran ($\bigcirc$) sebagai penanda simpul peluang</li>
    <li>Penulisan label kejadian beserta peluang $P(s_j)$ pada setiap cabang</li>
    <li>Syarat normalisasi $\sum_j P(s_j) = 1$ pada setiap simpul peluang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul peluang $C_k$ dilambangkan lingkaran ($\bigcirc$). Busur keluar mewakili kejadian $s_j$ dengan peluang bersyarat $p_j = P(s_j \mid \text{riwayat lintasan})$ yang memenuhi $p_j \ge 0$ dan $\sum_{j=1}^{n} p_j = 1$ (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan simpul peluang: (1) jumlahkan seluruh peluang pada cabang keluar simpul $C_k$; (2) pastikan toleransi pembulatan tidak lebih dari $\pm 0,001$ dan disesuaikan agar tepat $1,00$; (3) verifikasi bahwa kejadian tidak mungkin terjadi bersamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpul peluang $C_1$ (Permintaan pasar) memiliki cabang 'Tinggi ($p = 0,35$)', 'Sedang ($p = 0,45$)', dan 'Rendah ($p = 0,20$)'. Jumlah peluang: $0,35 + 0,45 + 0,20 = 1,00$. Latihan: jika tersedia kategori 'Tinggi ($0,40$)' dan 'Normal ($0,35$)', tentukan peluang cabang 'Rendah' agar memenuhi syarat normalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik statistika untuk mengestimasi $p_j$ dari regresi atau deret waktu; fokus pada konsistensi grafis dan peluang di pohon.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2A dan langsung dipakai pada rumus EMV di Bab 3. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 3; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kejadian yang saling tumpang tindih (mis. 'Hujan' dan 'Berangin') ke satu simpul tanpa membuat kategori gabungan.</p>
  </details>
  <details>
  <summary><h3>C. Simpul akhir dan pencatatan nilai payoff bersih</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi segitiga ujung serta cara mencatat arus kas bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menuliskan nilai hasil akhir (<em>terminal payoff</em>) secara konsisten pada setiap daun pohon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simbol segitiga ($\triangle$) sebagai simpul akhir (<em>terminal node</em>)</li>
    <li>Pemisahan antara pendapatan kotor, biaya sepanjang lintasan, dan hasil bersih</li>
    <li>Konsistensi tanda positif/negatif dan satuan (mis. juta rupiah)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul akhir $T_r$ dilambangkan segitiga ($\triangle$). Jika lintasan dari akar ke $T_r$ melewati biaya cabang $c_1, c_2, \dots, c_t$ dan menghasilkan penerimaan $R_r$, maka payoff bersih adalah $V_r = R_r - \sum_{i=1}^{t} c_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencatatan: (1) telusuri setiap lintasan dari akar ke daun; (2) kurangi semua biaya tambahan yang <strong>belum</strong> dihitung sebelumnya; (3) cantumkan satu angka bersih di kanan segitiga beserta tanda ($+$ atau $-$). Hindari pencampuran <em>cash flow</em> bruto dan neto.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya survei Rp15 juta + biaya konstruksi Rp200 juta + penerimaan pasar tinggi Rp340 juta menghasilkan $V = 340 - (15 + 200) = +125$ juta. Bila pasar rendah memberi Rp140 juta, maka $V = 140 - 215 = -75$ juta. Latihan: hitung $V$ untuk jalur tanpa survei dengan konstruksi Rp200 juta dan penerimaan Rp140 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode diskonto arus kas (NPV) multitahun yang baru diperkenalkan singkat pada opsi menunggu di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup trinitas simbol pohon ($\square, \bigcirc, \triangle$) bersama 2A–2B dan mendukung perhitungan <em>rollback</em> (Bab 4). <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 3; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi biaya konstruksi dua kali—sekali pada cabang awal dan sekali lagi di angka payoff akhir.</p>
  </details>
  <details>
  <summary><h3>D. Aturan MECE dan pencegahan cabang tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan struktur percabangan tidak menyisakan celah maupun duplikasi logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi bahwa setiap simpul keputusan dan peluang memenuhi prinsip <em>Mutually Exclusive and Collectively Exhaustive</em> (MECE).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji saling meniadakan (<em>mutually exclusive</em>) antar cabang sejajar</li>
    <li>Uji kelengkapan kolektif (<em>collectively exhaustive</em>) terhadap seluruh skenario</li>
    <li>Menangani kategori residual ('Lainnya') secara terukur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan cabang $\{E_1, \dots, E_n\}$ bersifat MECE bila $E_i \cap E_j = \emptyset$ untuk semua $i \neq j$ dan $\bigcup_{i=1}^{n} E_i = \Omega$ (ruang sampel lokal di simpul tersebut).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit cepat: (1) tanyakan 'dapatkah dua cabang terjadi bersamaan?'—bila ya, pecah menjadi kombinasi; (2) tanyakan 'adakah hasil masuk akal yang tidak tertampung?'—bila ya, tambahkan cabang residual dan perbaiki peluang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Klasifikasi kenaikan penjualan 'Naik $&gt; 10\%$', 'Naik $5\text{–}15\%$', dan 'Turun' melanggar MECE karena rentang $10\text{–}15\%$ tumpang tindih dan rentang $0\text{–}5\%$ hilang. Perbaikan: '$&gt; 10\%$', '$0\text{–}10\%$', dan '$&lt; 0\%$'. Latihan: perbaiki rentang suhu '$&lt; 25^\circ$C', '$25\text{–}30^\circ$C', '$&gt; 32^\circ$C'.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kelengkapan logika cabang pada pohon diskret; pemodelan variabel kontinu tidak dibahas di Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat 2B dan mencegah kesalahan struktur sebelum analisis dua tahap (Bab 6 dan Bab 13). <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 3; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan rentang angka bertabrakan pada label cabang sehingga peluang total dapat melebihi $100\%$.</p>
  </details>
  <details>
  <summary><h3>E. Kronologi waktu dan pohon asimetris</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan kiri ke kanan sesuai aliran waktu informasi yang sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar pohon asimetris dengan rapi ketika kejadian atau opsi berbeda antar lintasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan kiri ke kanan mengikuti urutan terungkapnya informasi</li>
    <li>Mengapa pohon tidak harus memiliki cabang simetris di semua sisi</li>
    <li>Penandaan cabang berhenti lebih awal (<em>early termination</em>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pohon keputusan valid, lintasan dari akar ke daun bersifat monoton terhadap waktu: $t(u) \le t(v)$ untuk setiap busur berarah $(u, v)$. Cabang tidak seragam disebut <em>asymmetric decision tree</em> (Clemen &amp; Reilly, 2014).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tata letak: (1) bagi bidang gambar menjadi kolom tahap waktu ($t=0, t=1, t=2$); (2) tempatkan simpul sesuai kolom saat informasi baru tersedia; (3) biarkan cabang yang selesai lebih awal berhenti di segitiga tanpa dipaksa bercabang palsu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Opsi 'Tidak investasi' langsung berakhir di $t=0$ dengan payoff Rp0, sedangkan opsi 'Investasi' berlanjut ke simpul peluang permintaan ($t=1$) dan opsi ekspansi ($t=2$). Ini pohon asimetris yang sah. Latihan: gambar urutan kolom waktu untuk keputusan tes darah sebelum terapi vs terapi langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keteraturan kronologis dan estetika graf; konversi informasi bersyarat Bayes untuk membalik pohon dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh simbol Bab 2 dengan pohon tiga tahap (Bab 6) dan deteksi urutan terbalik (Bab 13). <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 3; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan simpul peluang hasil akhir sebelum simpul keputusan ketika secara nyata keputusan diambil sebelum hasil diketahui.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Nilai Harap Moneter (EMV) pada Simpul Peluang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan perhitungan nilai harap moneter (EMV) pada satu simpul peluang, termasuk verifikasi bobot peluang, sifat linearitas, serta perbedaannya terhadap median dan modus.</p>
  <details>
  <summary><h3>A. Definisi matematis EMV pada simpul peluang</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ekspektasi diskret sebagai nilai wakil simpul lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung EMV untuk setiap simpul peluang dengan jumlah cabang berhingga secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus rata-rata tertimbang peluang untuk variabel diskret</li>
    <li>Makna fisik dan finansial angka EMV</li>
    <li>Penerapan pada kombinasi untung dan rugi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk simpul peluang $C$ dengan cabang $s_1, \dots, s_n$, peluang $p_j = P(s_j)$, dan nilai hasil $v_j$: $\text{EMV}(C) = \sum_{j=1}^{n} p_j v_j$ dengan $\sum_{j=1}^{n} p_j = 1$ (Hillier &amp; Lieberman, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) periksa satuan seluruh $v_j$ sama; (2) kalikan tiap $p_j$ dengan $v_j$ (pertahankan tanda minus); (3) jumlahkan hasil kali dan bulatkan hanya pada pelaporan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpul peluang $C$ memiliki hasil $+120$ juta ($p=0,30$), $+40$ juta ($p=0,50$), dan $-60$ juta ($p=0,20$). Maka $\text{EMV}(C) = 0,30(120) + 0,50(40) + 0,20(-60) = 36 + 20 - 12 = +44$ juta. Latihan: hitung ulang EMV bila peluang berubah menjadi $0,20; 0,50; 0,30$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup variabel acak kontinu atau integral ekspektasi; teori peluang umum dirujuk ke cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan notasi simpul peluang (2B) dan menjadi operasi inti penelusuran balik di Bab 4. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata sederhana $(120 + 40 - 60)/3$ tanpa mengalikan dengan bobot peluangnya.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi bobot peluang dan konsistensi skala</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keakuratan input peluang serta keseragaman unit mata uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan pembulatan peluang dan ketidakcocokan satuan sebelum menghitung EMV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak penyimpangan jumlah peluang terhadap bias EMV</li>
    <li>Penyelarasan satuan (ribuan, jutaan, persen) dan tanda arus kas</li>
    <li>Prosedur normalisasi bila peluang sumber berupa frekuensi mentah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tersedia bobot frekuensi non-negatif $w_1, \dots, w_n$ dengan $W = \sum w_j &gt; 0$, maka peluang ternormalisasi adalah $p_j = w_j / W$, dan $\text{EMV} = \frac{1}{W} \sum w_j v_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: (1) jumlahkan $\sum p_j$; jika $\neq 1$, periksa apakah ada cabang hilang; (2) konversi semua hasil ke satu satuan (mis. seluruhnya dalam Rp juta); (3) pastikan nilai rugi ditulis negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data historis 40 bulan mencatat permintaan tinggi 12 bulan, sedang 20 bulan, rendah 8 bulan. Peluangnya $p = [12/40, 20/40, 8/40] = [0,30; 0,50; 0,20]$. Bila payoff dalam Rp juta adalah $[100, 30, -20]$, $\text{EMV} = 0,30(100)+0,50(30)+0,20(-20) = 41$ juta. Latihan: hitung EMV jika salah satu nilai tercatat dalam Rp ribu (mis. $30.000$) dan koreksi satuannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik <em>smoothing</em> statistik atau estimasi Bayesian untuk sampel kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat 3A dan mencegah galat sistematis saat menghitung pohon besar di Bab 6 dan Bab 18. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur Rp50 juta dengan Rp500.000 pada satu rumus sebagai $50$ dan $500$ sehingga EMV melenceng jauh.</p>
  </details>
  <details>
  <summary><h3>C. Payoff bersih vs biaya cabang (pergeseran konstan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana biaya awal dapat diletakkan di cabang atau di daun dengan hasil identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaplikasikan sifat translasi ekspektasi untuk menyederhanakan perhitungan EMV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat $E[X - c] = E[X] - c$ untuk biaya tetap cabang $c$</li>
    <li>Pemisahan arus kas yang pasti (sebelum simpul peluang) dan arus kas acak</li>
    <li>Verifikasi bahwa kedua metode penempatan biaya memberi EMV sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap cabang keluar simpul peluang menanggung biaya awal yang sama sebesar $c$, maka $\sum_{j=1}^{n} p_j (R_j - c) = \left(\sum_{j=1}^{n} p_j R_j\right) - c$ karena $\sum p_j = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih salah satu metode saja per simpul: (a) kurangi $c$ di setiap daun, atau (b) hitung ekspektasi penerimaan $E[R]$ di simpul peluang lalu kurangi $c$ saat melewati cabang keluar simpul keputusan. Jangan lakukan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya ikut lelang $c = 15$ juta; hadiah bila menang $R_1 = 100$ juta ($p=0,4$), gagal $R_2 = 0$ ($p=0,6$). Cara 1: $0,4(85)+0,6(-15) = 34-9 = +25$ juta. Cara 2: $0,4(100)+0,6(0)-15 = 40-15 = +25$ juta. Latihan: buktikan kesetaraan kedua cara untuk $c=25$, $R=[90, 20, 0]$, $p=[0,3; 0,4; 0,3]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya ketika $c$ konstan terhadap semua kejadian pada simpul peluang tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 2C dan langsung mencegah kesalahan hitung ganda yang diulas di Bab 13. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi biaya $c$ di ujung daun <strong>dan</strong> menguranginya lagi setelah menghitung EMV di simpul lingkaran.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi frekuensi jangka panjang EMV</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa EMV sering kali tidak muncul sebagai satu hasil nyata pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan EMV dengan tepat saat menyampaikan rekomendasi kepada pengambil keputusan non-teknis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti EMV sebagai rata-rata jika situasi diulang sangat banyak kali</li>
    <li>Mengapa hasil tunggal hampir tidak pernah sama persis dengan EMV</li>
    <li>Cara mengomunikasikan rentang hasil bersamaan dengan EMV</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut hukum bilangan besar, untuk percobaan independen identik $X_1, X_2, \dots, X_N$, rata-rata sampel $\bar{X}_N = \frac{1}{N}\sum_{i=1}^{N} X_i$ konvergen dalam peluang menuju $\text{EMV} = E[X]$ saat $N \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat melaporkan EMV satu kali kejadian, sertakan selalu tiga angka: (1) $\text{EMV}$; (2) hasil terbaik dan peluangnya; (3) hasil terburuk dan peluangnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Opsi investasi memberikan $+100$ juta ($p=0,5$) atau $-20$ juta ($p=0,5$), sehingga $\text{EMV} = +40$ juta. Angka $+40$ juta tidak mungkin benar-benar terjadi dalam 1 kali eksekusi; pelanggan akan menerima $+100$ atau $-20$. Latihan: rumuskan 2 kalimat komunikasi risiko yang akurat untuk proyek tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuktian formal hukum bilangan besar ataupun simulasi Monte Carlo.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani 3A dengan penilaian keputusan satu kali (1D) dan analisis sensitivitas (Bab 17). <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjanjikan kepada pemangku kepentingan bahwa keuntungan pasti akan sebesar angka EMV pada satu proyek tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Linearitas ekspektasi untuk gabungan hasil</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat aditif ekspektasi saat hasil total berasal dari beberapa komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyederhanakan perhitungan EMV dari penjualan dikurangi biaya variabel acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $E[aX + bY + c] = aE[X] + bE[Y] + c$</li>
    <li>Mengapa linearitas berlaku bahkan tanpa asumsi kebebasan stokastik</li>
    <li>Keterbatasan linearitas pada rasio atau perkalian dua variabel acak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang konstanta $a, b, c \in \mathbb{R}$ dan variabel acak berhingga $X, Y$: $E[aX + bY + c] = aE[X] + bE[Y] + c$, sedangkan $E[XY] \neq E[X]E[Y]$ kecuali keduanya tidak berkorelasi (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah payoff kompleks menjadi penjumlahan komponen linear (pendapatan + subsidi − biaya) sebelum merata-ratakan; jangan mengganti $E[X/Y]$ dengan $E[X]/E[Y]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan rata-rata $E[Q] = 1.200$ unit dengan harga tetap Rp50 ribu/unit dan biaya variabel rata-rata $E[v] = 30$ ribu/unit, biaya tetap Rp15 juta. Jika $v$ independen dari $Q$, maka $E[\text{Laba}] = (50-30)(1.200) - 15.000 = 9.000$ ribu (Rp9 juta). Latihan: hitung dampak terhadap EMV jika biaya tetap naik Rp2 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada fungsi linear; tidak berlaku untuk fungsi utilitas cekung (penghindar risiko).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan efisiensi biaya pada Bab 9 dan studi kasus perluasan pabrik di Bab 18. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung perkalian dua rata-rata ($E[P] \cdot E[Q]$) ketika harga jual $P$ berkorelasi negatif kuat dengan jumlah permintaan $Q$.</p>
  </details>
  <details>
  <summary><h3>F. EMV dibandingkan median, modus, dan variansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan informasi tambahan di luar EMV untuk distribusi payoff yang miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung variansi dan simpangan baku payoff sebagai pelengkap evaluasi simpul peluang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa dua proyek ber-EMV sama dapat memiliki tingkat risiko jauh berbeda</li>
    <li>Perhitungan variansi $\text{Var}(X) = \sum p_j (v_j - \text{EMV})^2$</li>
    <li>Kapan median atau modus perlu dicatat berdampingan dengan EMV</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku payoff adalah $\sigma = \sqrt{\sum_{j=1}^{n} p_j (v_j - \text{EMV})^2}$. Ukuran sebaran ini tidak menggantikan EMV dalam <em>rollback</em>, melainkan melengkapi profil risiko (Clemen &amp; Reilly, 2014).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua cabang memiliki EMV sama atau hampir sama (selisih $&lt; 5\%$), hitung $\sigma$ dan peluang rugi $P(V &lt; 0)$ untuk memberikan perbandingan risiko yang jujur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek A: $+50$ juta ($p=1,0$), sehingga $\text{EMV}_A = 50$ dan $\sigma_A = 0$. Proyek B: $+150$ juta ($p=0,5$) dan $-50$ juta ($p=0,5$), sehingga $\text{EMV}_B = 50$ tetapi $\sigma_B = 100$ juta. Latihan: hitung $\text{EMV}$ dan $\sigma$ untuk Proyek C: $+80$ ($0,6$), $+20$ ($0,3$), $-40$ ($0,1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Optimisasi portofolio rata-rata–variansi Markowitz berada di luar cakupan Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 3A–3E dan mempersiapkan pembaca menilai profil risiko di Bab 6 serta Bab 17. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13; Clemen &amp; Reilly (2014), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai dua alternatif identik hanya karena EMV-nya sama tanpa melihat bahwa satu alternatif bebas risiko dan lainnya berpotensi rugi besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penelusuran Balik (Backward Induction / Rollback)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan algoritma inti evaluasi pohon keputusan dari simpul paling kanan kembali ke akar sehingga setiap pilihan lokal selalu optimal berdasarkan konsekuensi ke depan.</p>
  <details>
  <summary><h3>A. Prinsip optimalitas pada pohon berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan logika mengapa keputusan tahap akhir harus diselesaikan terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prinsip bahwa strategi optimal dari awal mengandung pilihan optimal di setiap subpohon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep induksi mundur (<em>backward induction</em>) pada graf pohon hingga</li>
    <li>Alasan tidak dapat memilih cabang tahap 1 sebelum nilai tahap 2 diketahui</li>
    <li>Kesesuaian dengan prinsip optimalitas Bellman versi diskret</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap simpul keputusan $D$, nilai optimalnya adalah $V^*(D) = \max_{a \in A(D)} V(\text{ujung } a)$ (maksimasi laba) atau $\min$ (minimasi biaya), dihitung secara rekursif dari daun menuju akar (Raiffa, 1968).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan urut evaluasi: suatu simpul hanya boleh dinilai setelah <strong>seluruh</strong> simpul anaknya memiliki nilai tunggal (baik dari $\triangle$, maupun hasil evaluasi simpul lebih kanan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pohon dua tahap memiliki simpul $D_2$ (ekspansi/bertahan) dengan nilai cabang ekspansi $= 80$ dan bertahan $= 55$. Karena $V^*(D_2) = \max(80, 55) = 80$, maka seluruh subpohon $D_2$ digantikan oleh angka $80$ saat menilai simpul $C_1$ di kirinya. Latihan: jelaskan mengapa memilih $D_1$ dari payoff rata-rata tanpa menyingkirkan cabang suboptimal $D_2$ menghasilkan estimasi terlalu rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pohon berhingga (<em>finite horizon</em>); pemrograman dinamis kontinu atau <em>infinite horizon</em> tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun di atas nilai EMV (Bab 3) dan mengarah langsung ke algoritma <em>rollback</em> lengkap (4B–4E). <strong>Sumber:</strong> Raiffa (1968), Bab 2; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan pohon dari kiri ke kanan padahal nilai hasil dari cabang kiri masih bergantung pada pilihan masa depan.</p>
  </details>
  <details>
  <summary><h3>B. Langkah sistematis algoritma rollback</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan kerja baku untuk mengevaluasi setiap jenis simpul dari kanan ke kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan perhitungan <em>rollback</em> tanpa melewatkan satu pun simpul pada pohon multitahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi simpul peluang dengan penjumlahan tertimbang (EMV)</li>
    <li>Evaluasi simpul keputusan dengan nilai maksimum (atau minimum biaya)</li>
    <li>Penulisan nilai antara tepat di atas atau samping tiap simpul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator <em>rollback</em>: $V(C) = \sum_{j} p_j V(\text{anak}_j)$ untuk simpul peluang $C$; $V(D) = \max_{i} V(\text{anak}_i)$ untuk simpul keputusan $D$ (laba), atau $\min_i$ (biaya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baku: (1) tandai semua kolom tahap dari kanan ($k$) ke kiri ($0$); (2) selesaikan seluruh simpul di kolom $k$ terlebih dahulu; (3) tuliskan nilai di dalam kotak/di atas simbol; (4) coret cabang kalah (<code>//</code>); (5) lanjutkan ke kolom $k-1$ hingga akar tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon $D_1 \to \{\text{A}: C_1(100@0,6; 20@0,4), \text{B}: 65\}$: langkah 1 hitung $V(C_1) = 0,6(100)+0,4(20) = 68$; langkah 2 hitung $V(D_1) = \max(68, 65) = 68$ (pilih A, coret B). Latihan: lakukan <em>rollback</em> bila cabang B bercabang ke $C_2(90@0,5; 50@0,5)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemotongan <em>alpha–beta</em> untuk permainan adversarial dua pemain (milik Buku 39–40).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan operasionalisasi langsung 4A; digunakan berulang pada Bab 6, 9, 14, 16, dan 18. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai cabang pada simpul keputusan (diperlakukan seperti simpul peluang) atau mencari nilai maksimum pada simpul peluang.</p>
  </details>
  <details>
  <summary><h3>C. Menandai pemangkasan cabang dengan garis ganda</h3></summary>
  <p><strong>Catatan:</strong> Membakukan dokumentasi visual cabang yang kalah agar peta keputusan mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memangkas cabang suboptimal pada diagram pohon sehingga hanya strategi terbaik yang tersisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi tanda potong ganda (<code>||</code> atau <code>//</code>) pada cabang kalah</li>
    <li>Alasan cabang yang dipangkas tetap dipertahankan di gambar (tidak dihapus)</li>
    <li>Kemudahan membaca ulang bila parameter berubah pada uji sensitivitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pada simpul keputusan $D$, cabang $a^*$ mencapai $V^*(D)$, maka setiap cabang $a \neq a^*$ dengan $V(a) &lt; V^*(D)$ diberi tanda eliminasi (<code>//</code>). Jika terjadi seri ($V(a) = V^*(D)$), keduanya dibiarkan terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menandai: (1) jangan menghapus cabang kalah dari diagram agar nilai pembanding tetap tampak; (2) cantumkan selisih nilai $\Delta = V^* - V(a)$ bila bermanfaat untuk menilai seberapa tipis keunggulan cabang pemenang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di simpul $D_2$ diperoleh cabang 'Sewa mesin baru' $= 92$ juta, 'Lembur' $= 84$ juta, dan 'Tolak pesanan' $= 70$ juta. Cabang Lembur diberi <code>//</code> ($\Delta = 8$ juta) dan Tolak pesanan diberi <code>//</code> ($\Delta = 22$ juta). Latihan: identifikasi cabang mana yang paling rentan berbalik jika biaya sewa naik Rp10 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemangkasan karena kalah dalam ekspektasi berbeda dari dominasi absolut; pembedaan keduanya dijelaskan di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pencatatan hasil 4B dan mempermudah pembacaan strategi di Bab 5. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus permanen cabang yang kalah sehingga pihak peninjau tidak dapat memeriksa berapa dekat alternatif kedua.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi silang penelusuran balik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur pengecekan mandiri agar kesalahan hitung pada pohon besar cepat tertangkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi akurasi nilai akhir <em>rollback</em> melalui metode hitung ulang dan uji batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji batas bawah–atas: nilai simpul peluang wajib berada di antara min dan maks anaknya</li>
    <li>Verifikasi peluang lintasan total (<em>path probabilities</em>) berjumlah 1 di setiap strategi murni</li>
    <li>Hitung ulang terpisah untuk strategi pemenang dari akar ke daun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat pengapit ekspektasi: $\min_j v_j \le \text{EMV}(C) \le \max_j v_j$. Selain itu, untuk strategi terpilih $\pi^*$, total peluang semua daun yang dapat dicapai memenuhi $\sum_{r \in \text{daun}(\pi^*)} P(r) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga cek wajib usai <em>rollback</em>: (1) cek pengapit di setiap lingkaran; (2) cek tanda positif/negatif payoff; (3) tulis ulang satu strategi pemenang dan hitung nilai harapnya langsung dari daftar daun × peluang lintasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpul $C_1$ memiliki anak $+120$ ($p=0,4$) dan $+30$ ($p=0,6$). Jika hasil hitungan tertulis $+132$, uji pengapit langsung menggugurkannya karena $132 &gt; 120$. Nilai benar: $48 + 18 = 66 \in [30, 120]$. Latihan: lakukan uji peluang lintasan pada pohon dua tahap pemenang untuk memastikan totalnya tepat $1,00$.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit perangkat lunak <em>spreadsheet</em> otomatis dibahas sekilas di Bab 12; fokus di sini adalah pemeriksaan matematis manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan hasil 4B sebelum pengambilan keputusan di Bab 5 dan kasus Bab 14–18. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memercayai hasil akhir tanpa memeriksa apakah angka di simpul peluang berada di luar rentang anak-anaknya.</p>
  </details>
  <details>
  <summary><h3>E. Konsistensi biaya bertahap dalam induksi mundur</h3></summary>
  <p><strong>Catatan:</strong> Menjamin biaya yang timbul di tahap awal maupun tengah tidak hilang atau dihitung ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih satu dari dua konvensi pencatatan biaya (kumulatif di daun atau per cabang) secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi A: seluruh biaya diakumulasikan ke nilai terminal $\triangle$</li>
    <li>Konvensi B: biaya dikurangkan tepat saat melintasi cabang ke kiri</li>
    <li>Larangan keras mencampur Konvensi A dan B dalam satu pohon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan lintasan mengandung biaya cabang $c_1$ (tahap 1), $c_2$ (tahap 2), dan hasil akhir $R$. Konvensi A: $V_r = R - c_1 - c_2$ di daun, lalu tidak mengurangi lagi saat <em>rollback</em>. Konvensi B: $V_r = R$ di daun, lalu $V(u) = \text{nilai anak} - c_u$ saat mundur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu konvensi di catatan kaki diagram. Dalam buku ini, Konvensi A (akumulasi bersih di daun) menjadi default untuk pemula, sedangkan Konvensi B dipakai untuk analisis biaya informasi (Bab 9) bila ditandai eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Riset pasar $c_1 = 10$, pembangunan pabrik $c_2 = 100$, penerimaan sukses $R = 250$ ($p=0,7$), gagal $R = 80$ ($p=0,3$). Konvensi A: daun $= [140, -30]$, $E = 0,7(140)+0,3(-30) = 89$. Konvensi B: daun $= [250, 80]$, $E = 0,7(250)+0,3(80) = 199$, lalu kurangi $100$ dan $10$ $= 89$. Latihan: hitung hasil salah jika $c_1$ dikurangi di kedua tahap.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada nilai waktu uang (<em>discount rate</em> = 0); faktor diskonto diperkenalkan di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan aturan biaya 3C dengan algoritma 4B agar siap dipakai pada pohon tiga tahap (Bab 6). <strong>Sumber:</strong> Raiffa (1968), Bab 2; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Konvensi A di cabang kanan dan Konvensi B di cabang kiri sehingga perbandingan strategi menjadi timpang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Memilih Strategi dan Cabang Terbaik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan angka hasil rollback menjadi strategi keputusan lengkap, termasuk kasus biaya minimum, seri nilai, dominasi stokastik awal, dan format rekomendasi.</p>
  <details>
  <summary><h3>A. Kriteria maksimasi EMV vs minimasi biaya (EMC)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan optimisasi laba dan optimisasi biaya agar arah seleksi tidak terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan aturan seleksi yang benar pada simpul keputusan baik untuk kasus keuntungan maupun biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Maksimasi EMV untuk masalah pendapatan/laba bersih</li>
    <li>Minimasi <em>Expected Monetary Cost</em> (EMC) untuk masalah biaya/kerugian</li>
    <li>Konversi masalah biaya menjadi payoff negatif sebagai cek silang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk laba: $V^*(D) = \max_a \text{EMV}(a)$. Untuk biaya positif $K$: $C^*(D) = \min_a \text{EMC}(a)$, yang setara dengan $-\max_a \text{EMV}(-K)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan eksplisit di judul diagram: <code>(Maksimasi Laba)</code> atau <code>(Minimasi Biaya)</code>. Bila memilih biaya minimum, coret cabang dengan angka <strong>lebih besar</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Masalah pemeliharaan mesin: opsi 'Servis rutin' memiliki EMC $= 18$ juta; opsi 'Tunggu rusak' memiliki EMC $= 29$ juta. Keputusan optimal adalah 'Servis rutin' (minimum biaya), bukan 'Tunggu rusak'. Latihan: ubah kedua angka menjadi payoff negatif dan verifikasi bahwa $\max(-18, -29) = -18$ memilih opsi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimisasi multi-objektif (mis. biaya sekaligus emisi karbon tanpa bobot monetisasi).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan <em>rollback</em> (4B) untuk kasus biaya seperti asuransi atau perawatan (Bab 14). <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 4; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Secara otomatis memilih angka terbesar di simpul keputusan karena lupa bahwa satuan kasus tersebut adalah biaya pengeluaran.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan nilai seri (tie-breaking) dan kriteria sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan objektif ketika dua cabang menghasilkan EMV sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih secara rasional di antara dua alternatif yang seri tanpa mengandalkan tebakan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa seri dalam EMV menandakan indiferen bagi pengambil keputusan netral risiko</li>
    <li>Kriteria pemecah seri: simpangan baku lebih kecil, rugi terburuk lebih ringan, atau fleksibilitas lebih tinggi</li>
    <li>Pendokumentasian bahwa kedua opsi sah secara EMV</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\text{EMV}(a_1) = \text{EMV}(a_2) = V^*$, maka himpunan solusi optimal $A^* = \{a_1, a_2\}$. Pemilihan akhir menggunakan aturan leksikografis: $\min_{a \in A^*} \sigma(a)$ atau $\max_{a \in A^*} \min_s V(a, s)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan tidak ada salah pembulatan sebelum menyatakan seri; (2) bila benar-benar seri, bandingkan $\sigma$ dan skenario terburuk; (3) cantumkan alasan pemecah seri secara transparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua proyek sama-sama memiliki EMV $= +40$ juta. Proyek X memberi hasil $+40$ pasti ($\sigma = 0$), sedangkan Proyek Y memberi $+100$ ($0,5$) atau $-20$ ($0,5$) ($\sigma = 60$). Kriteria sekunder memilih Proyek X karena lebih stabil. Latihan: tentukan pemenang jika seri pada EMV $= 30$ juta dan kedua proyek punya peluang rugi masing-masing $10\%$ (rugi $-5$) vs $30\%$ (rugi $-10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan koefisien penghindaran risiko eksponensial (ranah teori utilitas pada Buku 37).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan ukuran sebaran (3F) sebagai pemecah seri dari hasil 4C. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 4; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih pembulatan Rp0,01 juta sebagai keunggulan mutlak tanpa menguji kestabilan angka.</p>
  </details>
  <details>
  <summary><h3>C. Rencana kontingensi sebagai definisi strategi utuh</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa keluaran pohon keputusan bukanlah satu aksi awal, melainkan aturan jika–maka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis strategi keputusan optimal lengkap yang mencakup seluruh titik keputusan yang mungkin terjangkau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara keputusan awal (<em>initial action</em>) dan strategi (<em>decision rule</em>)</li>
    <li>Format penulisan strategi berbentuk aturan bersyarat (JIKA–MAKA)</li>
    <li>Mencantumkan hanya simpul keputusan yang berada pada lintasan pemenang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi $\pi^*$ adalah fungsi yang memetakan setiap simpul keputusan terjangkau $D_k$ ke satu tindakan $\pi^*(D_k) \in A(D_k)$. Simpul keputusan di balik cabang awal yang telah dipangkas tidak masuk dalam $\pi^*$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Template penulisan: 'Pada tahap 1 pilih $[a_1^*]$. Jika terjadi $[s_1]$, maka pada tahap 2 pilih $[a_{21}^*]$; jika terjadi $[s_2]$, maka pilih $[a_{22}^*]$.' Nilai harap strategi total $= V^*(\text{akar})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Strategi optimal ekspansi: 'Tahap 1: lakukan survei pasar. Jika hasil survei positif, bangun pabrik besar; jika hasil survei negatif, jangan membangun.' Jangan menulis rekomendasi untuk cabang 'langsung bangun tanpa survei' karena sudah kalah di $D_1$. Latihan: susun kalimat strategi utuh dari pohon 2 tahap dengan 3 hasil survei.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan penulisan strategi di sini berlaku untuk satu pengambil keputusan; strategi pasangan pemain dibahas di Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format pelaporan baku pada Bab 14, 15, 16, dan 18. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 4; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan 'pilih pabrik besar' tanpa menyebut syarat hasil survei yang harus dipenuhi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Dominasi dan pemangkasan awal sebelum menghitung EMV</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan pohon besar dengan menyingkirkan alternatif yang pasti kalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali dominasi deterministik (ketat/lemah) untuk memangkas cabang tanpa membutuhkan angka peluang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dominasi ketat (<em>strict dominance</em>) dan dominasi lemah (<em>weak dominance</em>)</li>
    <li>Mengapa alternatif terdominasi tidak mungkin optimal untuk distribusi peluang apa pun</li>
    <li>Batas pemangkasan: kehati-hatian pada struktur bertahap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alternatif $a_1$ mendominasi ketat $a_2$ bila $V(a_1, s) &gt; V(a_2, s)$ untuk setiap keadaan alam $s \in S$. Dominasi lemah: $V(a_1, s) \ge V(a_2, s)$ untuk semua $s$ dengan minimal satu ketaksamaan ketat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dominasi baris/cabang sebelum menaksir peluang mahal: jika opsi $a_2$ selalu lebih buruk dari $a_1$ di semua keadaan, pangkas $a_2$ lebih awal sehingga riset peluang fokus pada opsi yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi pasar (tinggi, sedang, rendah), Opsi A memberi $[80, 40, 10]$, Opsi B memberi $[70, 35, 5]$, dan Opsi C memberi $[120, 30, -20]$. Opsi A mendominasi ketat Opsi B di seluruh keadaan sehingga B dapat langsung dipangkas tanpa perlu peluang. Opsi C tidak terdominasi karena unggul di pasar tinggi. Latihan: periksa apakah Opsi D $[80, 40, 0]$ terdominasi lemah oleh Opsi A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas dominasi deterministik; dominasi stokastik orde pertama/kedua dibahas lanjut di cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat tahap strukturisasi (1E) dan mengurangi beban <em>rollback</em> pada Bab 6 dan Bab 12. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 4; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap suatu opsi terdominasi hanya karena rata-ratanya lebih rendah, padahal di satu keadaan tertentu ia justru unggul.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun ringkasan rekomendasi keputusan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil pohon menjadi memo ringkas yang siap dipakai manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan rekomendasi beserta angka EMV, alasan, risiko utama, dan langkah kontingensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur 4 bagian memo: Rekomendasi, Nilai &amp; Alternatif, Risiko Utama, Syarat Berubah</li>
    <li>Pentingnya menyertakan margin keunggulan ($\Delta \text{EMV}$) terhadap opsi kedua</li>
    <li>Transparansi asumsi peluang dan sumber data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin keunggulan didefinisikan sebagai $\Delta = V^* - V_{\text{kedua}}$. Nilai $\Delta$ kecil memberi sinyal perlunya analisis sensitivitas (Bab 17) sebelum berkomitmen penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu paragraf padat memuat: (1) strategi $\pi^*$; (2) $V^*$ dan pembanding terdekat ($\Delta$); (3) skenario rugi terburuk; (4) satu faktor pemicu yang dapat membalik keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh memo singkat: 'Rekomendasi: pilih opsi peluncuran terbatas (EMV Rp42 juta, unggul Rp5 juta dari peluncuran penuh). Risiko terburuk adalah rugi Rp18 juta (peluang 20%). Keputusan akan berbalik jika peluang permintaan tinggi turun di bawah 52%.' Latihan: sunting kalimat memo yang hanya berbunyi 'Pilih Opsi A karena EMV-nya terbesar' agar lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain visual presentasi bisnis; fokus pada substansi analitis keputusan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok dasar Bab 1–5 sebelum naik ke pohon tiga tahap (Bab 6). <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 4; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan asumsi peluang di lampiran sehingga pengambil keputusan mengira angka EMV bersifat pasti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pohon Keputusan Tiga Tahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas penerapan rollback dari dua tahap ke struktur tiga tahap yang lebih realistis, lengkap dengan cabang asimetris dan pengelolaan kompleksitas simpul.</p>
  <details>
  <summary><h3>A. Anatomi dan pengodean simpul tiga tahap</h3></summary>
  <p><strong>Catatan:</strong> Menata penomoran hierarkis agar pohon bertingkat tiga tetap rapi dan dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang sistem pengodean simpul ($D_{t,i}$, $C_{t,i}$) untuk mencegah salah baca antar tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan tiga tahap tipikal: Keputusan awal $\to$ Uji/Info $\to$ Ekspansi/Penyesuaian</li>
    <li>Konvensi penomoran berlapis menurut tahap dan cabang</li>
    <li>Estimasi pertumbuhan jumlah daun ($\prod$ jumlah cabang per tahap)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap tahap memiliki $m$ pilihan dan $n$ keadaan alam, jumlah lintasan maksimum pada pohon simetris $T$ tahap tumbuh eksponensial sebesar $(mn)^T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan skema kode <code>Tahap.Urutan</code> (mis. <code>D1</code>, <code>C2.1</code>, <code>D3.2</code>) dan buat tabel pemetaan samping bila jumlah daun melebihi 16 agar setiap baris terhubung ke tepat satu segitiga akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pohon tiga tahap dengan $m=2, n=2$ penuh dapat mencapai $(2\times 2)^3 = 64$ daun jika simetris. Namun bila cabang 'Tolak di tahap 1' berhenti lebih awal dan hanya jalur 'Lanjut' yang berkembang, pohon asimetris praktis biasanya hanya memiliki 8–14 daun. Latihan: hitung jumlah daun maksimum untuk pohon 3 tahap dengan opsi [2, 2, 3] dan peluang [2, 2, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemangkasan otomatis berbasis komputer (<em>decision tree software</em>) tidak dibahas secara teknis; fokus pada keterbacaan analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konvensi simbol Bab 2 ke skala lebih dalam untuk kasus industri (Bab 18). <strong>Sumber:</strong> Raiffa (1968), Bab 3; Clemen &amp; Reilly (2014), Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar pohon tiga tahap tanpa kode simpul sehingga nilai <em>rollback</em> tertukar antar cabang sejajar.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung akumulasi payoff lintasan bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian penjumlahan arus kas melalui tiga tahap waktu berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuat tabel audit lintasan untuk memverifikasi setiap nilai terminal segitiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelacakan biaya tahap 1, biaya/hasil tahap 2, dan hasil akhir tahap 3</li>
    <li>Pencegahan kelupaan memasukkan biaya pengujian di tahap awal</li>
    <li>Format tabel audit lintasan agar mudah dicek silang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai terminal lintasan $r$ adalah $V_r = \sum_{t=1}^{3} \left(R_{r,t} - c_{r,t}\right)$ dengan $R_{r,t}$ penerimaan dan $c_{r,t}$ biaya pada tahap $t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel dengan kolom: <code>ID Daun | Aksi T1 | Hasil T1 | Aksi T2 | Hasil T2 | Aksi T3 | Hasil T3 | Total Payoff | Peluang Lintasan</code>. Verifikasi setiap baris sebelum memindahkannya ke diagram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lintasan <code>T4</code>: Uji pilot ($-10$), hasil positif ($0$), bangun modul kecil ($-40$), permintaan tinggi ($0$), ekspansi ($-50$), penerimaan total ($+180$). Maka $V_{T4} = 180 - 10 - 40 - 50 = +80$ juta. Latihan: hitung $V_{T5}$ jika pada lintasan sama biaya ekspansi naik menjadi $65$ dan penerimaan turun menjadi $160$.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan semua angka sudah dalam nilai mata uang setara (nilai kini); penyesuaian diskonto dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Konvensi A (4E) dalam format tabel yang lebih tahan salah hitung. <strong>Sumber:</strong> Raiffa (1968), Bab 3; Clemen &amp; Reilly (2014), Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung pendapatan dan biaya tahap 3 di segitiga akhir lalu melupakan biaya uji pilot tahap 1.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola pohon asimetris tiga tahap</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menyajikan lintasan dengan panjang tahap tidak sama secara elegan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan situasi nyata di mana sebagian keputusan mengakhiri risiko sementara lainnya memperpanjangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh keputusan penghentian dini (<em>abandonment</em>) di tahap 2</li>
    <li>Contoh opsi hanya tersedia setelah kejadian tertentu terjadi</li>
    <li>Aturan penulisan peluang bersyarat pada cabang lanjutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pohon asimetris, setiap simpul peluang tetap wajib memenuhi $\sum_{j} P(s_j \mid \text{lintasan ke simpul}) = 1$, meskipun jumlah cabang keluarnya berbeda antar cabang sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menambahkan cabang kosong tiruan demi tampilan rata. Sejajarkan segitiga terminal di kolom paling kanan (opsional) atau biarkan di akhir masing-masing tahap dengan label tahap yang jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tahap 1: Survei ($-8$). Jika gagal, proyek dihentikan (berakhir di tahap 1, payoff $-8$). Jika lolos, masuk Tahap 2: Bangun versi beta ($-30$). Jika minat tinggi, Tahap 3: Ekspansi nasional vs regional. Total daun hanya 5–7 alih-alih puluhan. Latihan: sebutkan 1 keuntungan analitis membiarkan cabang gagal berhenti dini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup diagram pengaruh (<em>influence diagram</em>); dibatasi pada representasi pohon keputusan.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 2E ke kompleksitas tiga tahap dan sangat relevan untuk kasus Bab 16 dan Bab 18. <strong>Sumber:</strong> Raiffa (1968), Bab 3; Clemen &amp; Reilly (2014), Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa penghentian proyek ikut melewati simpul peluang tahap 3 dengan peluang fiktif yang membingungkan.</p>
  </details>
  <details>
  <summary><h3>D. Rollback bertahap kolom demi kolom</h3></summary>
  <p><strong>Catatan:</strong> Menekankan disiplin penyelesaian dari tahap 3 ke tahap 2 lalu tahap 1 tanpa melompat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengeksekusi <em>rollback</em> penuh pada pohon tiga tahap dan menyimpan catatan setiap pemangkasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi subpohon tahap 3 dan reduksi menjadi satu nilai per simpul</li>
    <li>Substitusi nilai reduksi ke tahap 2 dan eksekusi ulang <em>rollback</em></li>
    <li>Penentuan keputusan terbaik di akar tahap 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema rekursif 3 tahap: $V_3(C_3) \to V_3^*(D_3) \to V_2(C_2) \to V_2^*(D_2) \to V_1(C_1) \to V_1^*(D_1)$ dengan menyimpan keputusan optimal $\pi^*(D_t)$ di setiap simpul persegi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar kerja bertahap: tulis daftar seluruh hasil tahap 3 dahulu, beri tanda centang selesai, baru pindah ke tahap 2. Dengan cara ini, kesalahan di tahap 3 mudah dilacak sebelum merembet ke akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal di tahap 3: $V(D_{3.1}) = \max(80, 55) = 80$ (pilih ekspansi). Di tahap 2, $C_{2.1}$ mengombinasikan hasil tinggi $80$ ($p=0,6$) dan rendah $20$ ($p=0,4$), memberi $V(C_{2.1}) = 56$. Angka $56$ kemudian dibandingkan dengan opsi alternatif di $D_{2.1}$. Latihan: jika opsi tunda di $D_{2.1}$ bernilai $60$, tentukan cabang mana yang dipangkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komputasi manual yang transparan; pemrograman pohon dinamis bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan algoritma 4B secara berulang dalam tiga lapisan waktu. <strong>Sumber:</strong> Raiffa (1968), Bab 3; Clemen &amp; Reilly (2014), Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat menghitung ekspektasi di tahap 1 memakai angka rata-rata tahap 3 sebelum cabang tahap 3 yang kalah dipangkas.</p>
  </details>
  <details>
  <summary><h3>E. Profil risiko dan sebaran hasil lintasan optimal</h3></summary>
  <p><strong>Catatan:</strong> Menilai tidak hanya EMV akar, tetapi distribusi peluang seluruh daun yang masih hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengekstrak sebaran hasil (terbaik, terburuk, peluang rugi) khusus untuk strategi pemenang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung peluang lintasan dengan aturan perkalian berantai</li>
    <li>Mengekstrak hanya daun yang terjangkau setelah pemangkasan (<code>//</code>)</li>
    <li>Menghitung peluang terjadinya kerugian $P(V &lt; 0)$ pada strategi optimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk strategi $\pi^*$ terpilih, peluang lintasan menuju daun $r$ adalah $P(r) = \prod_{C \in \text{lintasan}(r)} P(s_{C,r})$, dan peluang rugi adalah $P_{\text{rugi}} = \sum_{r : V_r &lt; 0} P(r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tandai hanya daun yang dapat dicapai mengikuti cabang pemenang; (2) kalikan peluang sepanjang setiap jalur tersebut; (3) pastikan jumlah peluang $= 1$; (4) kelompokkan hasil negatif untuk memperoleh $P_{\text{rugi}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Strategi pemenang punya 3 daun terjangkau: $+90$ juta ($0,5\times 0,8 = 0,40$), $+10$ juta ($0,5\times 0,2 = 0,10$), dan $-25$ juta ($0,50$). Jumlah peluang: $0,40+0,10+0,50 = 1,00$. EMV $= 36+1-12,5 = +24,5$ juta, namun $P_{\text{rugi}} = 50\%$. Latihan: hitung simpangan baku $\sigma$ dari strategi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan <em>Value at Risk</em> (VaR) atau <em>Conditional VaR</em> secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 3F dan 5C dalam skala pohon tiga tahap untuk evaluasi manajerial (Bab 16 dan 18). <strong>Sumber:</strong> Raiffa (1968), Bab 3; Clemen &amp; Reilly (2014), Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang rugi dari <strong>semua</strong> daun di pohon termasuk daun yang berada di balik cabang yang sudah ditolak.</p>
  </details>
  <details>
  <summary><h3>F. Uji keutuhan struktur dan audit pohon kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa final sebelum pohon tiga tahap dijadikan dasar keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan audit teknis terhadap kelengkapan, peluang, biaya, dan konsistensi satuan pohon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan seluruh simpul peluang berjumlah 1,00</li>
    <li>Pengecekan konsistensi pemotongan cabang di setiap simpul keputusan</li>
    <li>Pengecekan keselarasan strategi naratif dengan diagram visual</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit 5 titik: (1) Normalisasi $\sum p = 1$; (2) Pengapit $\min \le \text{EMV} \le \max$; (3) Validitas MECE; (4) Akumulasi biaya tanpa hitung ganda; (5) Peluang strategi pemenang $= 1,00$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan audit 5 titik sebagai daftar periksa biner (Ya/Tidak) pada draf akhir. Satu jawaban 'Tidak' mewajibkan perbaikan sebelum memo rekomendasi dikirim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada draf pohon 3 tahap ditemukan satu simpul peluang tahap 3 dengan peluang $[0,4; 0,4]$ (jumlah $0,8$) serta biaya survei tertulis di dua cabang. Keduanya melanggar titik (1) dan (4), sehingga hasil <em>rollback</em> wajib dihitung ulang setelah diperbaiki. Latihan: buat checklist verifikasi untuk satu pohon 3 tahap dengan 6 daun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar dokumentasi perangkat lunak tertentu; berfokus pada validitas matematis model.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian pohon murni (Bab 1–6) dan membuka transisi menuju analisis nilai informasi (Bab 7–10). <strong>Sumber:</strong> Raiffa (1968), Bab 3; Clemen &amp; Reilly (2014), Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan audit peluang tahap 3 karena merasa angkanya kecil dan tidak akan mengubah keputusan tahap 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Nilai Informasi Tambahan dalam Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan bahwa informasi memiliki nilai ekonomi hanya jika mampu mengubah pilihan keputusan dan meningkatkan nilai harap dibanding keputusan tanpa informasi.</p>
  <details>
  <summary><h3>A. Konsep dasar informasi sebagai pengurang ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan data baru secara matematis memberi nilai tambah bagi keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan informasi yang relevan bagi pilihan keputusan dari informasi yang sekadar menarik diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara ketidakpastian, pilihan fleksibel, dan nilai informasi</li>
    <li>Syarat mutlak agar informasi bernilai positif: potensi mengubah keputusan</li>
    <li>Konsep kerangka <em>preposterior analysis</em> sebelum membeli riset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai informasi $I$ secara umum adalah selisih nilai harap strategi optimal <strong>dengan</strong> informasi sebelum dikurangi biaya $c_I$, dikurangi nilai harap optimal <strong>tanpa</strong> informasi: $\text{VI} = \text{EMV}_{\text{info}} - \text{EMV}_{\text{tanpa}}$ (Howard, 1966).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kualitatif awal sebelum menghitung: (1) apakah Anda masih punya hak memilih tindakan <em>setelah</em> laporan datang? (2) adakah hasil laporan yang mungkin membuat Anda memilih aksi berbeda dari aksi awal? Bila tidak, nilai informasi $= 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang manajer sudah menandatangani kontrak sewa pabrik yang tidak dapat dibatalkan. Tawaran membeli survei permintaan seharga Rp5 juta memiliki nilai keputusan Rp0 karena informasi itu tidak lagi dapat mengubah tindakan apa pun. Latihan: sebutkan dua kondisi agar survei tersebut bernilai $&gt; 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori informasi Shannon (entropi/bit) berada di luar cakupan Buku 38; fokus kita adalah nilai ekonomi keputusan (<em>decision-theoretic value</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka rangkaian Bab 7–10 berdasarkan fondasi <em>rollback</em> Bab 4–6. <strong>Sumber:</strong> Howard (1966), hlm. 22–26; Raiffa &amp; Schlaifer (1961), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli data mahal karena merasa 'lebih banyak data selalu lebih baik', padahal tidak ada opsi keputusan yang terpengaruh.</p>
  </details>
  <details>
  <summary><h3>B. Informasi sempurna vs informasi tak sempurna</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan dua tolok ukur utama informasi dalam analisis keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kondisi peramal ideal (tanpa salah) dari survei/pengujian nyata yang memiliki galat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi informasi sempurna (<em>perfect information</em>): reliabilitas $100\%$</li>
    <li>Definisi informasi sampel/tak sempurna (<em>imperfect/sample information</em>)</li>
    <li>Hubungan ketaksamaan $0 \le \text{EVSI} \le \text{EVPI}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Informasi sempurna mengungkapkan keadaan alam $s_j$ yang pasti terjadi ($P(\text{lapor } s_j \mid s_j) = 1$). Informasi sampel $z_k$ hanya mengubah peluang melalui reliabilitas $P(z_k \mid s_j) &lt; 1$ (Raiffa &amp; Schlaifer, 1961).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan informasi sempurna lebih dahulu untuk memperoleh <strong>plafon harga</strong> maksimum (EVPI). Jika biaya survei sudah melebihi plafon tersebut, hentikan analisis—survei tidak mungkin layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika EVPI sebuah keputusan investasi bernilai Rp20 juta, maka survei pasar yang menawarkan biaya Rp25 juta otomatis ditolak tanpa perlu menghitung akurasi maupun pembaruan Bayes-nya. Latihan: urutkan mana yang lebih tinggi antara nilai konsultan akurat $80\%$, akurat $95\%$, dan akurat $100\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik EVPI dikhususkan di Bab 8 dan EVSI di Bab 9; subbab ini menetapkan kerangka konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke Bab 8 (EVPI) dan Bab 9 (EVSI). <strong>Sumber:</strong> Howard (1966), hlm. 22–26; Raiffa &amp; Schlaifer (1961), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan akurasi tes $90\%$ dengan informasi sempurna dan membayar harga setinggi EVPI.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur biaya total perolehan informasi</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan biaya moneter maupun biaya tidak langsung saat mengevaluasi informasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung biaya informasi relevan sebelum membandingkannya dengan manfaat ekspektasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya eksplisit: tarif lembaga survei, uji laboratorium, lisensi data</li>
    <li>Biaya peluang waktu: penundaan peluncuran atau kehilangan keunggulan awal</li>
    <li>Pemisahan biaya riset dari <em>sunk cost</em> yang sudah keluar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya total informasi adalah $c_{\text{total}} = c_{\text{eksplisit}} + c_{\text{tunda}}$ dengan $c_{\text{tunda}}$ mencerminkan penurunan payoff akibat menunggu hasil riset (bila ada).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan dua hal: (1) berapa tagihan langsung riset? (2) apakah kompetitor atau tren musiman mengurangi nilai pasar selama waktu tunggu riset? Masukkan keduanya ke evaluasi layak/tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei konsumen bertarif Rp12 juta membutuhkan waktu 2 bulan. Selama penundaan, potensi laba turun Rp6 juta karena momentum musiman. Maka biaya total relevan adalah $12 + 6 = 18$ juta, sehingga EVSI minimal harus melebihi Rp18 juta agar layak. Latihan: jika riset dapat selesai paralel tanpa menunda jadwal, tentukan nilai $c_{\text{total}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan lengkap nilai waktu tunggu dengan diskonto dibahas khusus pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat evaluasi pembelian informasi di Bab 9 dan studi kasus Bab 16. <strong>Sumber:</strong> Howard (1966), hlm. 22–26; Raiffa &amp; Schlaifer (1961), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan EVSI dengan honor konsultan tanpa memperhitungkan kerugian akibat proyek tertunda.</p>
  </details>
  <details>
  <summary><h3>D. Kapan nilai informasi bernilai tepat nol</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi matematis di mana riset apa pun tidak mampu memperbaiki EMV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi dominasi atau keputusan tak fleksibel yang membuat $\text{VI} = 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu alternatif mendominasi seluruh keadaan alam ($V(a^*, s) \ge V(a, s)$)</li>
    <li>Seluruh alternatif berkinerja seragam atau biaya survei tak mengubah pilihan</li>
    <li>Tidak adanya fleksibilitas tindakan setelah laporan diterima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika terdapat satu tindakan $a^*$ sehingga $a^* = \arg\max_a V(a, s_j)$ untuk <strong>semua</strong> $s_j \in S$, maka $\text{EVPI} = 0$ dan akibatnya $\text{EVSI} = 0$ untuk setiap eksperimen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum membayar riset: buat tabel cepat payoff tiap opsi. Jika satu opsi selalu menang di baris tertinggi mana pun, nilai informasi pasti nol—simpan anggaran riset tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pilihan pemasok A memberi laba $[50, 30, 15]$ juta dan pemasok B memberi $[45, 25, 10]$ juta pada permintaan [tinggi, sedang, rendah]. Meski Anda tahu pasti permintaan bulan depan, pemasok A tetap menang di ketiga keadaan. Maka $\text{EVPI} = 0$. Latihan: beri satu perubahan angka pada pemasok B agar informasi mulai bernilai positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk keputusan tunggal dengan himpunan opsi tetap; tidak membahas nilai informasi untuk negosiasi strategis (Buku 39).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep dominasi (5D) langsung dengan sifat batas bawah nilai informasi (Bab 8). <strong>Sumber:</strong> Howard (1966), hlm. 22–26; Raiffa &amp; Schlaifer (1961), Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menjalankan survei akurasi tinggi karena mengira ketidakpastian pasar otomatis berarti informasi itu bernilai.</p>
  </details>
  <details>
  <summary><h3>E. Posisi keputusan informasi dalam struktur pohon</h3></summary>
  <p><strong>Catatan:</strong> Memastikan urutan simpul 'uji atau tidak' ditempatkan sebelum pilihan operasional utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun struktur makro pohon keputusan yang membandingkan cabang 'dengan info' dan 'tanpa info'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar pohon sebagai pilihan membeli informasi vs langsung memutuskan</li>
    <li>Cabang 'dengan info' menempatkan simpul hasil survei <strong>sebelum</strong> simpul keputusan aksi</li>
    <li>Cabang 'tanpa info' langsung menuju simpul keputusan aksi memakai peluang prior</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur kanonik analisis informasi memiliki akar $D_0$: (1) <code>Beli Info</code> $\to$ $C_{\text{hasil survei}}$ $\to$ $D_{\text{aksi}}$ $\to$ $C_{\text{alam}}$; (2) <code>Tanpa Info</code> $\to$ $D_{\text{aksi}}$ $\to$ $C_{\text{alam}}$ (Clemen &amp; Reilly, 2014).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh peluang pada cabang <code>Tanpa Info</code> adalah peluang prior $P(s_j)$, sedangkan pada cabang <code>Beli Info</code> peluang di $C_{\text{alam}}$ sudah merupakan peluang posterior $P(s_j \mid z_k)$ (dibahas di Bab 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk proyek properti, akar $D_0$ bercabang 'Sewa konsultan tanah ($-15$ juta)' dan 'Tanpa konsultan (Rp0)'. Di cabang konsultan, hasil 'stabil/labil' muncul lebih dahulu, baru diikuti keputusan 'bangun gedung besar/kecil'. Latihan: jelaskan mengapa urutan 'bangun dulu baru tes tanah' melanggar logika informasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail pembaruan peluang posterior dibahas mendalam pada Bab 10; subbab ini hanya memetakan urutan kronologis makro.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cetak biru struktur bagi Bab 8, Bab 9, Bab 10, Bab 15, dan Bab 16. <strong>Sumber:</strong> Howard (1966), hlm. 22–26; Raiffa &amp; Schlaifer (1961), Bab 1; Clemen &amp; Reilly (2014), Bab 3–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan biaya survei di dalam pohon <strong>setelah</strong> keputusan konstruksi utama sehingga pohon tidak mencerminkan manfaat informasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Nilai Informasi Sempurna yang Diharapkan (EVPI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penurunan, perhitungan, dan interpretasi Expected Value of Perfect Information (EVPI) sebagai batas atas absolut yang layak dibayarkan untuk informasi tambahan.</p>
  <details>
  <summary><h3>A. Definisi dan penurunan EVwPI</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai harap terbaik apabila keadaan alam diketahui sebelum bertindak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperoleh nilai <em>Expected Value with Perfect Information</em> (EVwPI) dari tabel hasil dan peluang prior.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara $\max_a E[V(a, S)]$ dan $E[\max_a V(a, S)]$</li>
    <li>Memilih aksi terbaik khusus untuk tiap skenario yang terungkap</li>
    <li>Mengapa $\text{EVwPI} \ge \text{EMV}^*$ selalu berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EVwPI} = \sum_{j=1}^{n} P(s_j) \cdot \left(\max_{a \in A} V(a, s_j)\right)$, sedangkan $\text{EMV}^* = \max_{a \in A} \sum_{j=1}^{n} P(s_j) V(a, s_j)$. Sesuai ketaksamaan Jensen untuk fungsi $\max$ (cembung), $\text{EVwPI} \ge \text{EMV}^*$ (Raiffa, 1968).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) untuk setiap kolom keadaan $s_j$, lingkari nilai payoff <strong>terbesar</strong> (maksimasi laba); (2) kalikan tiap nilai terbesar dengan peluang $P(s_j)$; (3) jumlahkan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga aksi (A, B, C) dengan permintaan tinggi ($p=0,4$) memberi $[200, 140, 60]$ dan permintaan rendah ($p=0,6$) memberi $[-40, 20, 50]$. Tanpa info: $\text{EMV} = [56, 68, 54]$, sehingga $\text{EMV}^* = 68$ (pilih B). Dengan info sempurna: pilih A saat tinggi ($200$) dan C saat rendah ($50$), jadi $\text{EVwPI} = 0,4(200)+0,6(50) = 110$. Latihan: hitung ulang EVwPI bila $p(\text{tinggi}) = 0,5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan biaya pengungkapan informasi sempurna bernilai nol saat menghitung EVwPI.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan 7B ke perhitungan inti EVPI pada 8B. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Berger (1985), Bab 1; Howard (1966).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara urutan operasi sehingga mengambil nilai maksimum dari seluruh baris lalu baru dijumlahkan.</p>
  </details>
  <details>
  <summary><h3>B. Rumus dan interpretasi EVPI sebagai batas atas harga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih antara EVwPI dan EMV tanpa informasi sebagai plafon pembelian riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan batas harga maksimum yang rasional untuk segala bentuk informasi tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\text{EVPI} = \text{EVwPI} - \text{EMV}^*$</li>
    <li>Arti praktis: tidak ada informasi nyata yang layak dibeli di atas EVPI</li>
    <li>Interpretasi satuan mata uang EVPI</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EVPI} = \text{EVwPI} - \text{EMV}^* \ge 0$ dalam satuan yang sama dengan payoff (mis. juta rupiah). Untuk setiap jenis riset nyata dengan biaya $c$, syarat perlu kelayakan adalah $c \le \text{EVPI}$ (Howard, 1966).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $\text{EMV}^*$; (2) hitung $\text{EVwPI}$; (3) kurangkan; (4) gunakan hasilnya sebagai saringan pertama terhadap semua penawaran konsultan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan angka 8A: $\text{EVwPI} = 110$ juta dan $\text{EMV}^* = 68$ juta, sehingga $\text{EVPI} = 110 - 68 = 42$ juta. Maka biaya riset pasar apa pun yang melebihi Rp42 juta otomatis tidak ekonomis. Latihan: jika peluang permintaan tinggi menjadi $0,2$ (rendah $0,8$), hitung EVPI baru dan jelaskan apakah nilainya turun atau naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada asumsi netral risiko (EMV); untuk pengambil keputusan penghindar risiko, nilai informasi utilitas dapat berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 8A langsung ke evaluasi EVSI dan efisiensi informasi pada Bab 9. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Berger (1985), Bab 1; Howard (1966).</p>
  <h4>Kesalahan umum</h4>
  <p>Membayar biaya survei tepat sebesar EVPI padahal survei dunia nyata hampir tidak pernah $100\%$ akurat.</p>
  </details>
  <details>
  <summary><h3>C. Kesetaraan matematis EVPI dengan EOL minimum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dan memanfaatkan hubungan simetris antara EVPI dan <em>Expected Opportunity Loss</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tabel penyesalan (<em>opportunity loss / regret</em>) untuk memverifikasi nilai EVPI secara independen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>opportunity loss</em> $L(a, s_j) = \max_{a'} V(a', s_j) - V(a, s_j)$</li>
    <li>Rumus $\text{EOL}(a) = \sum_j P(s_j) L(a, s_j)$</li>
    <li>Bukti ringkas identitas $\min_a \text{EOL}(a) = \text{EVPI}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $a$: $\text{EOL}(a) = \sum_j P(s_j) V^*(s_j) - \sum_j P(s_j) V(a, s_j) = \text{EVwPI} - \text{EMV}(a)$. Dengan mengambil minimum atas $a$: $\text{EOL}^* = \text{EVwPI} - \text{EMV}^* = \text{EVPI}$ (Berger, 1985).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode EOL sebagai uji silang wajib: (1) di tiap kolom $s_j$, kurangi nilai maksimum kolom dengan tiap elemen; (2) kalikan tiap kolom dengan $P(s_j)$ dan jumlahkan per baris; (3) nilai terkecil harus sama persis dengan EVPI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh 8A: kolom tinggi (maks 200) memberi penyesalan $[0, 60, 140]$; kolom rendah (maks 50) memberi $[90, 30, 0]$. Dengan $p=[0,4; 0,6]$: $\text{EOL}(A)=54$, $\text{EOL}(B)=42$, $\text{EOL}(C)=56$. Nilai minimumnya $\text{EOL}^* = 42$ (sama persis dengan EVPI = 42). Latihan: lakukan verifikasi EOL untuk satu matriks $2 \times 2$ pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria minimax regret satu tahap tanpa peluang dibahas pada Buku 37, bukan di subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan metode verifikasi kedua bagi 8B dan dipakai kembali dalam latihan Bab 15. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Berger (1985), Bab 1; Howard (1966).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda pada <em>regret</em> sehingga nilai <em>opportunity loss</em> menjadi negatif.</p>
  </details>
  <details>
  <summary><h3>D. EVPI pada masalah minimasi biaya</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan rumus EVPI untuk keputusan pengeluaran seperti perawatan, garansi, atau pengadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung <em>Expected Value with Perfect Information</em> dalam konteks biaya tanpa salah tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan $\text{ECwPI}$ (biaya minimum bersyarat) dan $\text{EMC}^*$</li>
    <li>Rumus $\text{EVPI} = \text{EMC}^* - \text{ECwPI} \ge 0$</li>
    <li>Cara menjaga EVPI tetap bernilai positif sebagai penghematan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah biaya $K(a, s_j)$: $\text{ECwPI} = \sum_{j=1}^{n} P(s_j) \min_{a \in A} K(a, s_j)$, sehingga $\text{EVPI} = \text{EMC}^* - \text{ECwPI} \ge 0$ (penghematan biaya maksimum yang diharapkan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di tiap kolom keadaan, pilih angka biaya <strong>terkecil</strong> untuk membentuk $\text{ECwPI}$, lalu kurangkan dari biaya optimal tanpa informasi $\text{EMC}^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Opsi kontrak perbaikan: Tetap (biaya Rp30 juta baik rusak ringan/berat), Variabel (ringan Rp12 juta, berat Rp55 juta). Peluang ringan $0,6$, berat $0,4$. $\text{EMC} = [30; 29,2]$, jadi $\text{EMC}^* = 29,2$. Dengan info sempurna: pilih Variabel saat ringan ($12$) dan Tetap saat berat ($30$), $\text{ECwPI} = 0,6(12)+0,4(30) = 19,2$. Maka $\text{EVPI} = 29,2 - 19,2 = 10,0$ juta. Latihan: cek dengan tabel penyesalan biaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada biaya moneter langsung; tidak memodelkan penalti reputasi non-moneter.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembedaan arah optimisasi (5A) di dalam analisis nilai informasi. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Berger (1985), Bab 1; Howard (1966).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $\text{ECwPI} - \text{EMC}^*$ sehingga memperoleh EVPI negatif lalu menyimpulkan informasi merugikan.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi EVPI pada diagram pohon</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan percabangan informasi sempurna agar kontras dengan urutan keputusan biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan pohon informasi sempurna dengan memindahkan simpul peluang ke depan simpul keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon normal: keputusan ($\square$) diikuti peluang ($\bigcirc$)</li>
    <li>Pohon informasi sempurna: peluang ($\bigcirc$) diikuti keputusan ($\square$)</li>
    <li>Perbandingan visual nilai akar kedua pohon</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pohon informasi sempurna, urutan simpul dibalik menjadi $C_{\text{alam}} \to D_{\text{aksi}} \to T$, sehingga pengambil keputusan memilih $a^*(s_j)$ setelah cabang $s_j$ terjadi. Nilai di akar adalah $\text{EVwPI}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar kedua pohon berdampingan dalam satu satuan skala agar perbedaan $\text{EVwPI} - \text{EMV}^*$ tampak langsung sebagai jarak vertikal atau selisih angka akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk contoh 8A: di pohon informasi sempurna, cabang 'Tinggi ($0,4$)' menuju kotak $D$ dengan pilihan terbaik A ($200$), sedangkan cabang 'Rendah ($0,6$)' menuju kotak $D$ dengan pilihan terbaik C ($50$). Nilai akar $0,4(200)+0,6(50) = 110$, dibanding akar pohon normal $68$. Latihan: sketsakan pohon informasi sempurna untuk kasus 3 keadaan alam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pohon yang dibalik di sini adalah informasi sempurna; pembalikan memakai Bayes untuk info sampel dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 7E dan 8A menjadi ilustrasi visual yang memperjelas konsep inversi pohon di Bab 10. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Berger (1985), Bab 1; Howard (1966).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan peluang di simpul awal menjadi tidak konsisten dengan cabang prior sebelumnya.</p>
  </details>
  <details>
  <summary><h3>F. Sensitivitas EVPI terhadap peluang prior</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana perubahan keyakinan awal menggeser besar kecilnya EVPI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pada titik peluang mana nilai informasi mencapai puncaknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa EVPI mendekati nol ketika peluang sudah sangat pasti ($p \to 0$ atau $p \to 1$)</li>
    <li>Bentuk grafik segitiga/kurva sepotong-linear $\text{EVPI}(p)$ terhadap $p$</li>
    <li>Puncak EVPI terjadi tepat di titik impas (<em>indifference point</em>) antar dua opsi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua keadaan alam ($p$ dan $1-p$), $\text{EVPI}(p)$ adalah fungsi cekung sepotong-linear yang bernilai $0$ pada $p=0$ dan $p=1$, dan mencapai nilai maksimum di titik $p^*$ tempat dua opsi optimal saling berganti (Clemen &amp; Reilly, 2014).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik impas $p^*$ dengan menyamakan $\text{EMV}(a_1) = \text{EMV}(a_2)$. Hitung $\text{EVPI}(p^*)$ untuk mengetahui plafon tertinggi bila ketidakpastian berada pada kondisi paling membingungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Opsi A: $200p - 40(1-p)$; Opsi C: $60p + 50(1-p)$. Titik impas $A=C$: $240p - 40 = 10p + 50 \Rightarrow 230p = 90 \Rightarrow p^* \approx 0,391$. Di sekitar puncak ketidakpastian inilah tambahan informasi memberi lompatan terbesar. Latihan: hitung $\text{EVPI}(0,05)$ dan bandingkan dengan $\text{EVPI}(0,40)$ dari 8B.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada variasi satu parameter peluang ($p$); sensitivitas multiparameter dibahas terbatas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan mempersiapkan dasar uji sensitivitas Bab 17. <strong>Sumber:</strong> Raiffa (1968), Bab 2; Berger (1985), Bab 1; Howard (1966), hlm. 22–26; Clemen &amp; Reilly (2014), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa semakin besar $p$ selalu memperbesar nilai informasi, padahal $p=0,99$ justru membuat informasi hampir tak berguna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Keputusan Membeli Informasi dan EVSI</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan analisis nilai informasi sampel (EVSI), keuntungan bersih riset (ENGS), dan efisiensi informasi untuk memutuskan secara rasional apakah suatu survei atau pengujian layak dibeli.</p>
  <details>
  <summary><h3>A. Definisi EVSI dan pohon informasi sampel</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kenaikan nilai harap yang benar-benar diperoleh dari tes tidak sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung <em>Expected Value of Sample Information</em> (EVSI) sebelum biaya riset dikurangkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan $\text{EMV}_{\text{sampel}}$ (sebelum biaya tes) dan $\text{EMV}^*$ (tanpa tes)</li>
    <li>Posisi EVSI sebagai batas atas harga wajar untuk tes <em>tertentu</em></li>
    <li>Hubungan $0 \le \text{EVSI} \le \text{EVPI}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EVSI} = \text{EMV}_{\text{sampel (bruto)}} - \text{EMV}^*$, di mana $\text{EMV}_{\text{sampel (bruto)}} = \sum_{k} P(z_k) \cdot \max_{a \in A} \sum_{j} P(s_j \mid z_k) V(a, s_j)$ (Raiffa &amp; Schlaifer, 1961).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) lakukan <em>rollback</em> penuh pada cabang <code>Beli Info</code> <strong>tanpa</strong> mengurangi biaya survei $c_s$; (2) ambil nilai EMV tanpa info ($\text{EMV}^*$); (3) kurangkan untuk memperoleh EVSI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari suatu pohon survei dua hasil (positif/negatif): jika positif ($P(z_1)=0,52$) aksi terbaik bernilai $115$ juta; jika negatif ($P(z_2)=0,48$) aksi terbaik bernilai $50$ juta. Maka $\text{EMV}_{\text{sampel}} = 0,52(115)+0,48(50) = 59,8+24 = 83,8$ juta. Jika $\text{EMV}^* = 68$ juta, maka $\text{EVSI} = 83,8 - 68 = 15,8$ juta. Latihan: cek apakah nilai tersebut memenuhi $0 \le \text{EVSI} \le \text{EVPI}$ bila $\text{EVPI} = 42$ juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Peluang marginal $P(z_k)$ dan posterior $P(s_j \mid z_k)$ digunakan sebagai input; penurunan lengkapnya dibahas khusus di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan 8B dari plafon ideal (EVPI) ke tes nyata di lapangan. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 1–2; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Sudah mengurangi biaya riset $c_s$ sebelum menghitung EVSI sehingga biaya itu terhitung dua kali saat menguji kelayakan.</p>
  </details>
  <details>
  <summary><h3>B. Keuntungan bersih pengambilan sampel (ENGS)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan keputusan akhir membeli atau menolak riset setelah memasukkan biayanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung <em>Expected Net Gain of Sampling</em> (ENGS) dan menafsirkan kriteria tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\text{ENGS} = \text{EVSI} - c_s$</li>
    <li>Aturan keputusan: beli jika $\text{ENGS} &gt; 0$, tolak jika $\text{ENGS} &lt; 0$</li>
    <li>Makna titik impas biaya survei ($c_s = \text{EVSI}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{ENGS} = \text{EVSI} - c_s$, dengan $c_s$ biaya total riset (termasuk biaya tunda bila relevan). Kriteria pemilihan: $\text{beli} \iff \text{ENGS} &gt; 0$ (Winston, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan langsung EVSI dengan $c_s$: (1) bila $\text{EVSI} &gt; c_s$, catat penghematan/keuntungan tambahan sebesar ENGS; (2) bila $\text{EVSI} &lt; c_s$, pilih cabang <code>Tanpa Info</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan 9A dengan $\text{EVSI} = 15,8$ juta. Jika tarif konsultan $c_s = 12$ juta, maka $\text{ENGS} = 15,8 - 12 = +3,8$ juta (layak dibeli). Jika tarifnya $c_s = 20$ juta, maka $\text{ENGS} = -4,2$ juta (tolak, langsung putuskan tanpa survei). Latihan: tentukan tarif maksimum yang masih membuat proyek impas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup diskon volume atau kontrak jangka panjang beberapa pengujian sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan biaya riset (7C) dengan manfaat sampel (9A). <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 1–2; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih survei termurah yang memiliki $\text{ENGS} &gt; 0$ padahal ada alternatif survei lain dengan ENGS lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi informasi dan perbandingan kualitas tes</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa dekat kualitas suatu riset nyata terhadap informasi sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio efisiensi informasi ($\eta$) untuk memeringkat mutu teknis berbagai tes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus efisiensi informasi $\eta = (\text{EVSI} / \text{EVPI}) \times 100\%$</li>
    <li>Batas nilai $0\% \le \eta \le 100\%$ (bila $\text{EVPI} &gt; 0$)</li>
    <li>Peringatan: efisiensi tinggi belum tentu berarti ENGS tertinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\text{EVPI} &gt; 0$, efisiensi informasi didefinisikan sebagai $\eta = \frac{\text{EVSI}}{\text{EVPI}} \times 100\%$. Tes tak informatif ($P(z_k \mid s_j) = P(z_k)$) menghasilkan $\eta = 0\%$, sedangkan tes sempurna memberi $\eta = 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $\eta$ sebagai indikator kualitas relatif (persen dari potensi ideal), tetapi selalu gunakan <strong>ENGS</strong> (bukan $\eta$) sebagai penentu akhir pemilihan vendor riset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\text{EVPI} = 42$ juta, tes di 9A ($\text{EVSI} = 15,8$ juta) memiliki efisiensi $\eta = (15,8/42)\times 100\% \approx 37,6\%$. Jika ada Tes B dengan $\text{EVSI} = 21$ juta ($\eta = 50\%$) tetapi biayanya Rp19 juta ($\text{ENGS}_B = 2$ juta), maka Tes A ($\text{ENGS}_A = 3,8$ juta) tetap lebih unggul secara finansial. Latihan: hitung $\eta$ bila $\text{EVSI} = 31,5$ juta dan $\text{EVPI} = 42$ juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi tidak terdefinisi ketika $\text{EVPI} = 0$ (tidak ada nilai informasi sejak awal).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 dan Bab 9 menjadi metrik perbandingan standar. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 1–2; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tes dengan $\eta = 80\%$ tanpa memeriksa bahwa tarifnya menghabiskan hampir seluruh tambahan EMV.</p>
  </details>
  <details>
  <summary><h3>D. Memilih di antara dua atau lebih penyedia informasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan beberapa opsi riset dengan kombinasi akurasi dan biaya yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun evaluasi cabang paralel untuk menentukan penyedia riset terbaik atau memilih tanpa riset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memasukkan beberapa vendor sebagai cabang sejajar di simpul akar $D_0$</li>
    <li>Perbandingan seragam menggunakan $\text{EMV}_{\text{bersih}} = \text{EMV}^* + \text{ENGS}$</li>
    <li>Menghindari pemilihan berdasar akurasi saja tanpa biaya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada simpul akar $D_0$ dengan opsi tanpa riset ($a_0$) dan vendor $v_1, \dots, v_K$: pilih $v^* = \arg\max_{v \in \{0, 1, \dots, K\}} \text{ENGS}(v)$ dengan $\text{ENGS}(0) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel perbandingan 4 kolom: <code>Vendor | EVSI | Biaya c | ENGS = EVSI - c</code>. Pilih baris dengan ENGS terbesar yang bernilai positif; jika semua negatif, pilih <code>Tanpa Riset</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Vendor 1 (cepat): EVSI $= 12$, biaya $= 8$, ENGS $= +4$. Vendor 2 (mendalam): EVSI $= 24$, biaya $= 17$, ENGS $= +7$. Vendor 3 (eksklusif): EVSI $= 30$, biaya $= 26$, ENGS $= +4$. Pemenangnya adalah Vendor 2 ($\text{ENGS} = +7$ juta). Latihan: jika Vendor 1 memotong harga menjadi Rp4 juta, siapa pemenang baru?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pengambil keputusan hanya dapat membeli satu laporan riset (saling meniadakan).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan 9B pada kompetisi vendor dan mendasari latihan terpadu Bab 15. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 1–2; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dari EVSI kedua vendor atau menjumlahkan ENGS keduanya padahal hanya satu vendor yang dipakai.</p>
  </details>
  <details>
  <summary><h3>E. Syarat agar informasi sampel benar-benar mengubah pilihan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara aljabar mengapa laporan yang akuratnya terlalu rendah dapat bernilai $\text{EVSI} = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah laporan positif atau negatif sanggup membalik aksi optimal dibandingkan prior.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan aksi terbaik pada posterior $P(s \mid z_1)$ dan $P(s \mid z_2)$ terhadap aksi prior</li>
    <li>Jika aksi optimal tetap sama di seluruh hasil tes, maka $\text{EVSI} = 0$</li>
    <li>Ambang akurasi minimum agar sebuah tes mulai bernilai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan aksi prior adalah $a^*$. Jika $\arg\max_a E[V(a, S) \mid z_k] = a^*$ untuk setiap hasil sampel $z_k$, maka $\sum_k P(z_k) E[V(a^*, S) \mid z_k] = E[V(a^*, S)] = \text{EMV}^*$, sehingga $\text{EVSI} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat setelah menghitung posterior: jika kolom pemenang di cabang 'Positif' dan cabang 'Negatif' sama-sama memilih aksi awal, langsung simpulkan $\text{EVSI} = 0$ dan tolak riset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tes mengklaim reliabilitas $55\%$. Pada prior sangat kuat ($0,80$ permintaan tinggi), setelah pembaruan Bayes kedua hasil tes masih tetap merekomendasikan 'Bangun Besar'. Karena keputusan tidak pernah berubah, $\text{EVSI} = 0$ sehingga biaya riset berapa pun pasti merugi. Latihan: jelaskan secara intuitif mengapa tes yang nyaris acak ($50\text{–}55\%$) kalah oleh prior kuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada batas bawah efektivitas tes; metode mencari akurasi ambang tepat dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat 7D dan memberi uji kewarasan (<em>sanity check</em>) sebelum menyelesaikan kasus Bab 16. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 1–2; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa selama akurasi tes di atas $50\%$, maka EVSI pasti bernilai positif.</p>
  </details>
  <details>
  <summary><h3>F. Batas nilai informasi dan verifikasi akhir pohon sampel</h3></summary>
  <p><strong>Catatan:</strong> Mengunci validitas hitungan pohon riset melalui pengecekan pengapit dan peluang marginal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan verifikasi menyeluruh sebelum menerima keputusan membeli survei.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pengapit wajib: $0 \le \text{EVSI} \le \text{EVPI}$</li>
    <li>Uji kesetaraan: $\text{EMV}_{\text{info bersih}} = \text{EMV}^* + \text{ENGS}$</li>
    <li>Uji kewarasan peluang total: $\sum_k P(z_k) = 1$ dan $\sum_j P(s_j \mid z_k) = 1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketaksamaan verifikasi wajib: $\text{EMV}^* \le \text{EMV}_{\text{sampel (bruto)}} \le \text{EVwPI}$, atau setara dengan $0 \le \text{EVSI} \le \text{EVPI}$ (Hillier &amp; Lieberman, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila hasil hitungan menghasilkan $\text{EVSI} &gt; \text{EVPI}$ atau $\text{EVSI} &lt; 0$, <strong>pasti</strong> ada galat perhitungan peluang Bayes atau salah tanda biaya. Hentikan pelaporan dan periksa ulang tabel peluang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika diketahui $\text{EVPI} = 18$ juta tetapi hasil hitungan seorang analis menyatakan $\text{EVSI} = 21$ juta, otomatis terdapat kesalahan (biasanya peluang posterior tidak berjumlah 1 atau aksi prior salah pilih). Latihan: sebutkan 3 kemungkinan sumber galat jika hitungan memberi $\text{EVSI} = -3$ juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Validasi mekanisme pembaruan Bayes dibahas terperinci pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar langsung ke teknik perhitungan peluang posterior (Bab 10). <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 1–2; Winston (2004), Bab 13; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hasil $\text{EVSI} &lt; 0$ sebagai argumen bahwa survei 'merusak informasi' padahal seharusnya minimal $0$ sebelum biaya dikurangkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peluang Hasil Survei dan Pembaruan Bayes</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penerapan operasional teorema Bayes di dalam pohon keputusan untuk mengubah peluang prior dan reliabilitas survei menjadi peluang hasil tes serta peluang posterior.</p>
  <details>
  <summary><h3>A. Tabel reliabilitas dan peluang bersyarat tes</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks keakuratan alat uji/survei dalam bentuk peluang $P(z_k \mid s_j)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan memeriksa validitas tabel keakuratan (<em>likelihood</em>) sebelum melakukan pembaruan Bayes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keakuratan deteksi positif (<em>sensitivity</em>) dan negatif (<em>specificity</em>)</li>
    <li>Syarat normalisasi baris/kolom: $\sum_k P(z_k \mid s_j) = 1$ untuk setiap $s_j$</li>
    <li>Peringatan tidak tertukar antara $P(z \mid s)$ dan $P(s \mid z)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiap keadaan alam $s_j$, jumlah peluang seluruh kemungkinan laporan survei $z_1, \dots, z_m$ wajib bernilai 1: $\sum_{k=1}^{m} P(z_k \mid s_j) = 1$ (Berger, 1985).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel dengan baris = keadaan alam $s_j$ dan kolom = hasil tes $z_k$. Periksa bahwa <strong>jumlah setiap baris</strong> sama dengan $1,00$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei pasar mendeteksi permintaan tinggi dengan benar $80\%$ ($P(+ \mid T) = 0,80$, jadi $P(- \mid T) = 0,20$) dan mendeteksi permintaan rendah dengan benar $70\%$ ($P(- \mid R) = 0,70$, jadi $P(+ \mid R) = 0,30$). Kedua baris tepat berjumlah $1,00$. Latihan: susun tabel serupa jika survei punya akurasi simetris $75\%$ pada kedua kondisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi praktis di pohon keputusan; landasan teori Bayesian umum dirujuk ke cabang Statistika (Buku 28–32).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi peluang total (10B) dan pembaruan posterior (10C). <strong>Sumber:</strong> Berger (1985), Bab 4; Raiffa &amp; Schlaifer (1961), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan $P(\text{permintaan tinggi} \mid \text{tes positif}) = 0,80$ langsung dari akurasi tes (<em>base-rate fallacy</em>).</p>
  </details>
  <details>
  <summary><h3>B. Hukum peluang total dan peluang marginal hasil tes</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang masing-masing laporan survei sebelum laporan itu diterima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperoleh $P(z_k)$ yang dipakai langsung pada cabang simpul hasil survei di pohon keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus peluang gabungan $P(s_j \cap z_k) = P(s_j) \cdot P(z_k \mid s_j)$</li>
    <li>Penjumlahan marginal $P(z_k) = \sum_j P(s_j \cap z_k)$</li>
    <li>Uji konsistensi $\sum_k P(z_k) = 1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan peluang prior $P(s_j)$ dan <em>likelihood</em> $P(z_k \mid s_j)$: $P(z_k) = \sum_{j=1}^{n} P(s_j) P(z_k \mid s_j)$ (Raiffa &amp; Schlaifer, 1961).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan tiap baris tabel <em>likelihood</em> dengan prior $P(s_j)$ untuk membentuk tabel peluang gabungan (<em>joint table</em>), lalu jumlahkan setiap <strong>kolom</strong> untuk memperoleh $P(z_k)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Prior $P(T)=0,40$, $P(R)=0,60$, <em>likelihood</em> dari 10A. Peluang gabungan: $P(T,+) = 0,40(0,80)=0,32$; $P(R,+) = 0,60(0,30)=0,18$; $P(T,-) = 0,40(0,20)=0,08$; $P(R,-) = 0,60(0,70)=0,42$. Marginal: $P(+)=0,32+0,18=0,50$ dan $P(-)=0,08+0,42=0,50$ (jumlah $= 1,00$). Latihan: hitung ulang $P(+)$ dan $P(-)$ jika prior berubah menjadi $P(T)=0,30$ dan $P(R)=0,70$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup ruang keadaan dan hasil survei diskret berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan 10A ke 10C dan memasok bobot cabang $C_{\text{survei}}$ pada pohon Bab 9. <strong>Sumber:</strong> Berger (1985), Bab 4; Raiffa &amp; Schlaifer (1961), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peluang mendapat laporan positif sama dengan peluang prior permintaan tinggi ($0,40$) tanpa memasukkan peluang positif palsu.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Bayes untuk peluang posterior di pohon</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluang terbaru setiap keadaan alam setelah laporan survei diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membentuk $P(s_j \mid z_k)$ sebagai bobot cabang akhir di balik setiap hasil survei.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $P(s_j \mid z_k) = P(s_j \cap z_k) / P(z_k)$</li>
    <li>Pola intuisi bagaimana prior kuat menahan perubahan dari tes berakurasi sedang</li>
    <li>Pemeriksaan $\sum_j P(s_j \mid z_k) = 1$ untuk setiap $z_k$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$P(s_j \mid z_k) = \frac{P(s_j) P(z_k \mid s_j)}{\sum_{i} P(s_i) P(z_k \mid s_i)}$ dengan syarat $P(z_k) &gt; 0$ (Berger, 1985).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi setiap sel peluang gabungan di kolom $z_k$ dengan total kolom $P(z_k)$. Verifikasi bahwa jumlah setiap kolom posterior tepat bernilai $1,00$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan tabel gabungan 10B: saat laporan positif ($P(+)=0,50$), $P(T \mid +) = 0,32/0,50 = 0,64$ dan $P(R \mid +) = 0,18/0,50 = 0,36$. Saat laporan negatif ($P(-)=0,50$), $P(T \mid -) = 0,08/0,50 = 0,16$ dan $P(R \mid -) = 0,42/0,50 = 0,84$. Latihan: hitung posterior saat $P(T)=0,30$ (dari latihan 10B).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembaruan distribusi kontinu (mis. konjugasi Beta–Binomial atau Normal–Gamma).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung utama bagi cabang <code>Beli Info</code> pada Bab 9, 15, dan 16. <strong>Sumber:</strong> Berger (1985), Bab 4; Raiffa &amp; Schlaifer (1961), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi peluang gabungan dengan prior $P(s_j)$ alih-alih marginal $P(z_k)$ sehingga hanya mengembalikan angka <em>likelihood</em>.</p>
  </details>
  <details>
  <summary><h3>D. Inversi pohon (tree flipping) untuk analisis survei</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pembalikan urutan simpul peluang menjaga kesamaan peluang gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan pohon probabilitas sebab-akibat ($S \to Z$) menjadi pohon keputusan kronologis ($Z \to D \to S$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan kronologis mengapa $Z$ mendahului $S$ pada pohon keputusan</li>
    <li>Pemetaan visual dari pohon $S \to Z$ ke pohon terbalik $Z \to S$</li>
    <li>Verifikasi bahwa keempat lintasan daun memiliki peluang gabungan identik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat simetri perkalian peluang: $P(s_j) \cdot P(z_k \mid s_j) = P(z_k) \cdot P(s_j \mid z_k) = P(s_j \cap z_k)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah balik pohon: (1) bangun pohon kecil $S \to Z$ dari data mentah; (2) kalikan semua lintasan ke kanan; (3) kelompokkan berdasarkan $Z$ untuk memperoleh $P(z_k)$; (4) susun ulang pohon $Z \to S$ lalu bagi tiap lintasan dengan $P(z_k)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon asli, jalur <code>T -&gt; +</code> memiliki peluang $0,40\times 0,80 = 0,32$. Setelah dibalik menjadi <code>+ -&gt; T</code>, peluang lintasannya tetap $0,50\times 0,64 = 0,32$. Demikian pula jalur <code>R -&gt; -</code> tetap $0,42$ dan <code>T -&gt; -</code> tetap $0,08$. Latihan: verifikasi keempat lintasan pada tabel gabungan latihan 10B.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku ketika tidak ada kausalitas balik (tindakan keputusan tidak memengaruhi keadaan alam $S$).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan representasi grafis Bab 2 dan aljabar Bayes 10B–10C. <strong>Sumber:</strong> Berger (1985), Bab 4; Raiffa &amp; Schlaifer (1961), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin peluang cabang pohon asli langsung ke pohon terbalik tanpa menormalisasi ulang per simpul.</p>
  </details>
  <details>
  <summary><h3>E. Kasus survei dengan tiga hasil (positif, netral, negatif)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas matriks peluang dari $2 \times 2$ ke $2 \times 3$ yang lebih dekat dengan riset pasar nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung marginal dan posterior tiga kolom laporan termasuk makna hasil 'ragu/netral'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tabel $2 \times 3$ (atau $3 \times 3$) dengan hasil inkonklusif</li>
    <li>Perlakuan hasil 'netral' yang sering mengembalikan peluang mendekati prior</li>
    <li>Mengapa hasil netral pun masih dapat memengaruhi nilai EVSI</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $z \in \{+, 0, -\}$: $P(z_k) = \sum_{j} P(s_j) P(z_k \mid s_j)$ dan tetap berlaku $\sum_{k=1}^{3} P(z_k) = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun lembar kerja 3 kolom untuk tabel gabungan dan 3 kolom untuk posterior; verifikasi setiap kolom posterior berjumlah tepat $1,00$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Prior $P(T)=0,4, P(R)=0,6$. <em>Likelihood</em> untuk $[+, 0, -]$: jika $T$ adalah $[0,60; 0,25; 0,15]$; jika $R$ adalah $[0,15; 0,30; 0,55]$. Peluang marginal: $P(+)=0,24+0,09=0,33$; $P(0)=0,10+0,18=0,28$; $P(-)=0,06+0,33=0,39$ (jumlah $= 1,00$). Posterior saat $z=0$: $P(T\mid 0)=0,10/0,28\approx 0,357$. Latihan: hitung $P(T\mid +)$ dan $P(T\mid -)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu putaran survei tiga hasil; survei berulang dua kali berturutan tidak dikembangkan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 10C dan digunakan sebagai struktur studi kasus Bab 16. <strong>Sumber:</strong> Berger (1985), Bab 4; Raiffa &amp; Schlaifer (1961), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang hasil survei 'netral' dari pohon dan membagi ulang hanya dua kolom positif/negatif.</p>
  </details>
  <details>
  <summary><h3>F. Audit kewarasan peluang dan bias prior</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan input peluang subjektif maupun galat pembulatan tabel Bayes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan pengecekan numerik dan uji batas ekstrem terhadap tabel Bayes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji batas ekstrem: bila <em>likelihood</em> sama di semua baris, posterior wajib kembali ke prior</li>
    <li>Uji arah pembaruan: bukti positif ($P(+ \mid T) &gt; P(+ \mid R)$) wajib menaikkan $P(T \mid +) &gt; P(T)$</li>
    <li>Penanganan pembulatan 4 angka desimal pada langkah antara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat rasio <em>likelihood</em> (<em>Bayes factor</em>): $\frac{P(T\mid +)}{P(R\mid +)} = \frac{P(T)}{P(R)} \cdot \frac{P(+\mid T)}{P(+\mid R)}$. Bila $P(+\mid T) &gt; P(+\mid R)$, maka wajib $P(T\mid +) &gt; P(T)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum <em>rollback</em>, lakukan 2 cek cepat: (1) pastikan tidak ada angka posterior $&gt; 1$ atau $&lt; 0$; (2) pastikan bukti yang mendukung $T$ memang menaikkan peluang $T$ dari priornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Prior $P(T)=0,40$. Jika sebuah hitungan memberi $P(T\mid +)=0,35$ padahal $P(+\mid T)=0,80 &gt; P(+\mid R)=0,30$, uji arah langsung menyatakan tabel salah (kemungkinan baris tertukar). Latihan: gunakan <em>Bayes factor</em> untuk mengecek $P(T\mid +)/P(R\mid +)$ dari angka 10C ($0,64/0,36$ vs $(0,4/0,6)\times(0,8/0,3)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik elisitasi psikologis untuk mengurangi bias jangkar (<em>anchoring</em>) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menyiapkan input bersih bagi Bab 11–18. <strong>Sumber:</strong> Berger (1985), Bab 4; Raiffa &amp; Schlaifer (1961), Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan peluang marginal $P(z_k)$ terlalu kasar (mis. $0,333 \to 0,3$) sebelum membagi peluang gabungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pohon Keputusan dengan Opsi Menunggu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pemodelan fleksibilitas waktu—pilihan menunda eksekusi untuk mengamati informasi pasar—termasuk pengaruh diskonto nilai kini dan biaya penundaan.</p>
  <details>
  <summary><h3>A. Nilai fleksibilitas dalam opsi menunda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menunggu dapat menciptakan nilai walau tidak membeli survei berbayar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan pilihan 'tunda satu periode' sebagai cabang sejajar terhadap 'eksekusi sekarang'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keputusan segera yang tak dapat dibatalkan vs keputusan tertunda</li>
    <li>Menunggu sebagai cara pasif memperoleh informasi pasar aktual</li>
    <li>Situasi ketika nilai fleksibilitas melebihi biaya menunggu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai opsi menunggu adalah $\text{VO} = \text{EMV}_{\text{tunda}} - \text{EMV}_{\text{segera}}$ (bila positif, menunda lebih baik secara ekspektasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan cabang ketiga <code>Tunda 1 periode</code> di simpul keputusan awal $D_1$, diikuti simpul peluang pengamatan pasar periode 1, lalu simpul keputusan <code>Eksekusi</code> atau <code>Batal</code> di periode 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Eksekusi segera memberi $+120$ juta ($p=0,5$) atau $-60$ juta ($p=0,5$), $\text{EMV} = +30$ juta. Jika Anda dapat menunggu 1 tahun untuk melihat tren (tanpa biaya tunda/diskonto) lalu membatalkan bila buruk, payoff menjadi $+120$ ($0,5$) atau $0$ ($0,5$), $\text{EMV} = +60$ juta. Nilai fleksibilitas $= 30$ juta. Latihan: sebutkan 1 alasan mengapa dalam dunia nyata skenario buruk jarang persis Rp0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan <em>Black–Scholes</em> kontinu untuk opsi riil (<em>real options</em>) berada di luar cakupan Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas struktur pohon tiga tahap (Bab 6) dan menjadi inti kasus Bab 16 dan 18. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan risiko hilangnya pasar selama waktu tunggu sehingga seolah-olah menunggu selalu gratis.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung nilai kini (diskonto) pada payoff tertunda</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kesetaraan nilai uang antar waktu saat membandingkan cabang $t=0$ dan $t=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan faktor diskonto sederhana $(1 + i)^{-t}$ pada arus kas yang bergeser ke masa depan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan Rp100 juta tahun depan lebih kecil nilainya dari Rp100 juta hari ini</li>
    <li>Rumus nilai kini (<em>present value</em>) $\text{PV} = V_t / (1 + i)^t$</li>
    <li>Penerapan diskonto seragam pada seluruh lintasan yang tertunda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan tingkat diskonto $i &gt; 0$ per periode, nilai kini arus kas $V_t$ yang diterima pada akhir periode $t$ adalah $\text{PV}(V_t) = \frac{V_t}{(1+i)^t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi setiap payoff tertunda ke nilai kini $t=0$ <strong>sebelum</strong> menjalankan <em>rollback</em> agar seluruh simpul dibandingkan pada satuan waktu yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $i = 10\%$ per tahun, payoff $+120$ juta di $t=1$ memiliki nilai kini $120 / 1,10 \approx 109,09$ juta. Dengan peluang $0,5$ (dan batal $= 0$), $\text{EMV}_{\text{tunda}} = 0,5(109,09) = 54,55$ juta (masih di atas $+30$ juta eksekusi segera). Latihan: hitung ulang nilai kini bila $i = 20\%$ dan periksa apakah menunggu masih unggul.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada tingkat diskonto konstan tunggal; struktur suku bunga bertingkat bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konvensi pencatatan biaya (4E) ketika horizon waktu melibatkan jeda signifikan. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung nominal rupiah tahun ke-2 dengan rupiah tahun ke-0 tanpa faktor diskonto.</p>
  </details>
  <details>
  <summary><h3>C. Biaya memegang opsi dan risiko masuknya pesaing</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan erosi nilai akibat penundaan seperti biaya sewa lahan atau pangsa pasar yang direbut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodifikasi payoff cabang menunggu dengan biaya menahan (<em>carrying cost</em>) dan peluang masuknya pesaing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya eksplisit menahan proyek (izin, sewa cadangan, perawatan)</li>
    <li>Peluang turunnya payoff saat pesaing masuk lebih dulu</li>
    <li>Titik balik saat erosi pasar melampaui manfaat informasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika biaya menahan opsi adalah $c_h$ dan peluang pesaing mengambil alih pasar adalah $q$ (menurunkan hasil sukses dari $R$ ke $R_{\text{turun}}$), maka nilai sukses yang diharapkan adalah $(1-q)R + q R_{\text{turun}} - c_h$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan simpul peluang 'Pesaing masuk' di cabang menunggu atau kurangi nilai sukses dengan bobot risikonya sebelum melakukan diskonto.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menunda 1 tahun menanggung biaya izin $c_h = 8$ juta dan risiko $q = 0,30$ pesaing menurunkan nilai sukses dari $120$ ke $60$ juta. Maka nilai harapan cabang sukses (sebelum diskonto) turun menjadi $0,7(120)+0,3(60) = 102$ juta. Dengan peluang pasar bagus $0,5$ dan $c_h = 8$, EMV turun dari $60$ menjadi $0,5(102) - 8 = 43$ juta. Latihan: pada $c_h = 8$, berapa batas maksimum $q$ agar menunggu masih menyamai eksekusi segera ($30$ juta)?</p>
  <h4>Batas Cakupan</h4>
  <p>Model reaksi strategis pesaing sebagai pemain rasional dibahas dalam Teori Permainan (Buku 39–40).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 11A–11B dengan faktor realisme bisnis sebelum kasus Bab 16. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan ukuran pasar tetap sama besar setelah ditunda dua tahun padahal kompetitor bergerak agresif.</p>
  </details>
  <details>
  <summary><h3>D. Menunggu tanpa biaya vs membeli survei cepat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua strategi perolehan informasi: survei instan berbayar dan observasi bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menempatkan opsi 'riset cepat', 'tunda gratis', dan 'eksekusi langsung' dalam satu pohon terpadu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komparasi waktu, biaya, dan akurasi ketiga jalur</li>
    <li>Pengambilan keputusan ketika informasi gratis lambat sedangkan riset berbayar cepat</li>
    <li>Penggunaan EVSI untuk menentukan plafon harga riset cepat vs tunda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih $a^* = \arg\max \{\text{EMV}_{\text{segera}},\ \text{EMV}_{\text{riset}} - c_s,\ \text{PV}(\text{EMV}_{\text{tunda}}) - c_h\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun ketiga opsi sebagai tiga cabang utama dari simpul $D_0$. Evaluasi masing-masing secara independen pada satuan nilai kini ($t=0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Eksekusi segera: EMV $= 30$. Survei cepat ($t=0$, biaya $10$): EMV bruto $= 46$, bersih $= 36$. Tunda 1 tahun (tanpa biaya $c_h$, PV diskonto): EMV $= 43$. Pemenang di $t=0$ adalah <code>Tunda 1 tahun</code> ($43 &gt; 36 &gt; 30$). Latihan: jika biaya penundaan membuat PV turun $9$ juta, siapa pemenang baru?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas opsi hibrida (survei sekaligus tunda paralel).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 9 (EVSI) dengan Bab 11 (opsi menunggu) untuk Bab 16. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai dua strategi hanya dari nilai nominal akhir tanpa memperhitungkan biaya modal yang tertahan.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria penghentian dini dan fleksibilitas keluar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis nilai opsi membatalkan atau menjual aset (<em>abandonment option</em>) saat kondisi memburuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengganti payoff skenario gagal dengan nilai sisa bersih (<em>salvage value</em>) yang lebih tinggi dari terus merugi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep nilai sisa aset (<em>salvage value</em>) sebagai batas bawah kerugian</li>
    <li>Pemangkasan kerugian ekor kiri dalam pohon keputusan</li>
    <li>Dampak opsi keluar terhadap kenaikan EMV proyek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan nilai sisa $L_{\text{sisa}}$, simpul keputusan keluar di skenario buruk memberikan $\max(V_{\text{lanjut}}, L_{\text{sisa}})$ sehingga kerugian ekstrem terbatasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap cabang skenario buruk, periksa apakah menjual peralatan atau menghentikan operasi memberi nilai bersih lebih tinggi daripada melanjutkan operasional.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa opsi keluar, cabang gagal merugi $-60$ juta ($p=0,4$), cabang sukses $+120$ juta ($p=0,6$), $\text{EMV} = 48$ juta. Jika tersedia opsi jual mesin dengan nilai sisa bersih $-20$ juta saat gagal, maka $\text{EMV} = 0,6(120)+0,4(-20) = 64$ juta (naik $+16$ juta). Latihan: hitung kenaikan EMV jika peluang gagal hanya $0,25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek hukum pemutusan kontrak dan penalti regulasi hanya disebut sebagai pengurang nilai sisa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan melengkapi perangkat opsi untuk kasus perluasan pabrik di Bab 18. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nilai jual kembali peralatan saat kondisi pasar buruk sehingga kerugian tampak jauh lebih ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Transformasi Tabel Hasil ke Pohon Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali teknik mengonversi matriks hasil (payoff table) dan data biaya operasional ke dalam diagram pohon keputusan yang setara secara matematis.</p>
  <details>
  <summary><h3>A. Pemetaan baris dan kolom matriks ke cabang pohon</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tabel dua dimensi menjadi pohon dua lapis secara cepat dan bebas galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi sembarang tabel payoff berukuran $m \times n$ ke struktur $\square \to \bigcirc \to \triangle$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris alternatif menjadi cabang keluar simpul keputusan akar</li>
    <li>Kolom keadaan alam menjadi cabang keluar identik di tiap simpul peluang</li>
    <li>Isi sel $V(a_i, s_j)$ menjadi nilai segitiga terminal yang bersangkutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel $m \times n$ dengan tindakan $a_1, \dots, a_m$ dan keadaan $s_1, \dots, s_n$ setara dengan pohon berakar $D_0$ yang memiliki $m$ simpul peluang $C_1, \dots, C_m$ dan tepat $m \cdot n$ simpul akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi: (1) gambar $m$ cabang dari kotak $D_0$; (2) tambahkan satu lingkaran di ujung setiap cabang; (3) replikasi $n$ cabang peluang identik di tiap lingkaran; (4) salin sel $(i, j)$ secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel $3 \times 2$ (Aksi: Kecil/Sedang/Besar; Pasar: Naik $0,6$/Turun $0,4$) menghasilkan 3 cabang keputusan, 3 lingkaran peluang, dan $3 \times 2 = 6$ segitiga akhir. Baris <code>Sedang</code> dengan $[70, 10]$ dipetakan ke lingkaran $C_2$ dengan cabang Naik ($0,6$) $\to 70$ dan Turun ($0,4$) $\to 10$. Latihan: hitung total simpul peluang dan daun untuk tabel $4 \times 5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi balik pohon tiga tahap asimetris ke satu tabel datar tidak dianjurkan karena rentan memunculkan sel kosong yang menyesatkan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 1B dan memudahkan jembatan dari soal tabel di Buku 37 menuju pohon Buku 38. <strong>Sumber:</strong> Winston (2004), Bab 13; Clemen &amp; Reilly (2014), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar baris dan kolom secara tak sengaja sehingga simpul peluang terletak di akar padahal belum ada informasi.</p>
  </details>
  <details>
  <summary><h3>B. Konversi tabel peluang bersama menjadi cabang bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tabel frekuensi silang dua variabel acak menjadi struktur peluang berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan faktorisasi $P(X, Y) = P(X) \cdot P(Y \mid X)$ untuk mengisi cabang berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi peluang marginal dari penjumlahan baris/kolom</li>
    <li>Pembagian setiap sel dengan marginal untuk mendapatkan cabang bersyarat</li>
    <li>Verifikasi perkalian kembali menghasilkan frekuensi awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk variabel $X$ (muncul lebih dulu) dan $Y$ (muncul kemudian): $P(x_i) = \sum_j P(x_i, y_j)$ dan $P(y_j \mid x_i) = P(x_i, y_j) / P(x_i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan urutan variabel di pohon ($X$ lalu $Y$) mengikuti kronologi waktu kejadian di dunia nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel peluang bersama cuaca ($X$: Cerah/Hujan) dan permintaan ($Y$: Tinggi/Rendah): Cerah–Tinggi $0,45$, Cerah–Rendah $0,15$, Hujan–Tinggi $0,10$, Hujan–Rendah $0,30$. Marginal: $P(\text{Cerah}) = 0,60$, $P(\text{Hujan}) = 0,40$. Cabang bersyarat: $P(\text{Tinggi} \mid \text{Cerah}) = 0,45/0,60 = 0,75$. Latihan: hitung ketiga peluang bersyarat sisanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian kebebasan statistik $\chi^2$ terhadap tabel kontingensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelaraskan prinsip peluang bersama (10B–10C) dengan data survei lapangan. <strong>Sumber:</strong> Winston (2004), Bab 13; Clemen &amp; Reilly (2014), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka sel peluang bersama ($0,45$) langsung sebagai cabang bersyarat sehingga jumlah cabang lingkaran jauh di bawah $1,00$.</p>
  </details>
  <details>
  <summary><h3>C. Mengeluarkan sunk cost sebelum memetakan payoff</h3></summary>
  <p><strong>Catatan:</strong> Membersihkan tabel data akuntansi dari biaya masa lalu yang tak dapat ditarik kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan mengecualikan <em>sunk cost</em> agar keputusan masa depan tidak terdistorsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>sunk cost</em> vs biaya inkremental masa depan</li>
    <li>Alasan <em>sunk cost</em> identik di semua opsi sehingga tidak mengubah selisih EMV</li>
    <li>Dampak psikologis dan matematis bila <em>sunk cost</em> keliru disisipkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika biaya masa lalu $S_0$ harus tetap dibayar untuk semua alternatif $a_i \in A$, maka $\arg\max_a (\text{EMV}(a) - S_0) = \arg\max_a \text{EMV}(a)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan satu pertanyaan uji: 'Apakah uang ini tetap hilang walau saya memilih berhenti hari ini?' Jika ya, tandai sebagai <em>sunk cost</em> dan keluarkan dari payoff inkremental (atau laporkan terpisah sebagai catatan akuntansi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan sudah menghabiskan Rp25 juta untuk studi awal yang tak bisa dikembalikan. Melanjutkan proyek menghasilkan $\text{EMV} = +15$ juta (bersih inkremental), membatalkan memberi Rp0. Secara keputusan tetap <code>Lanjutkan</code> karena $+15 &gt; 0$, meski total buku menjadi $-10$ juta dibanding $-25$ juta bila berhenti. Latihan: sebutkan mengapa keputusan tetap sama bila Rp25 juta dimasukkan ke kedua baris.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian biaya terbenam terkait pajak atau amortisasi khusus berada di luar cakupan Buku 38.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pencegahan kesalahan umum yang diulas tajam di Bab 13. <strong>Sumber:</strong> Winston (2004), Bab 13; Clemen &amp; Reilly (2014), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak proyek ber-EMV inkremental positif hanya karena total kumulatif dengan <em>sunk cost</em> masih tampak minus.</p>
  </details>
  <details>
  <summary><h3>D. Memisahkan biaya tetap dan biaya variabel ke daun</h3></summary>
  <p><strong>Catatan:</strong> Membangun angka terminal payoff secara transparan dari komponen harga, biaya, dan volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan rumus laba kontribusi bersih untuk mengisi nilai setiap segitiga terminal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $V(a_i, s_j) = (P - v) \cdot \min(Q_j, K_i) - F_i$</li>
    <li>Penerapan batas kapasitas ($K_i$) saat permintaan melebihi produksi</li>
    <li>Penambahan nilai sisa untuk stok tak terjual (<em>salvage</em>) bila ada</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah kapasitas/persediaan: $V(K_i, Q_j) = P \cdot \min(Q_j, K_i) + s_v \cdot \max(K_i - Q_j, 0) - v \cdot K_i - F_i$, dengan $P$ harga jual, $v$ biaya variabel per unit, $s_v$ nilai sisa, $F_i$ biaya tetap kapasitas $K_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun tabel komponen per kombinasi $(K_i, Q_j)$ agar peninjau dapat menelusuri apakah kerugian berasal dari kelebihan stok atau kekurangan kapasitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Harga $P = 100$ ribu, $v = 60$ ribu, nilai sisa $s_v = 20$ ribu, $F = 0$. Pesan $K = 200$ unit saat permintaan $Q = 150$ unit: terjual $150$ ($15.000$), sisa $50$ ($1.000$), biaya $200\times 60 = 12.000$. Payoff $V = 15.000 + 1.000 - 12.000 = +4.000$ ribu (Rp4 juta). Latihan: hitung $V$ saat $Q = 240$ unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Masalah persediaan <em>newsvendor</em> kontinu analitik dibahas di cabang Riset Operasi lanjutan, bukan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan payoff realistis pada studi kasus produk (Bab 16) dan pabrik (Bab 18). <strong>Sumber:</strong> Winston (2004), Bab 13; Clemen &amp; Reilly (2014), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan harga jual dengan permintaan penuh $Q_j$ padahal stok yang disiapkan $K_i$ tidak mencukupi.</p>
  </details>
  <details>
  <summary><h3>E. Audit kesetaraan EMV tabel vs pohon</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada perbedaan angka akibat kesalahan penyalinan selama transformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan uji silang nilai harap dari kedua format (matriks dan pohon) sebelum pelaporan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan vektor EMV dengan perkalian matriks $V \cdot p$</li>
    <li>Pencocokan satu per satu setiap simpul peluang terhadap baris matriks</li>
    <li>Rekonsiliasi selisih pembulatan desimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan formal: $\text{EMV}_{\text{tabel}}(a_i) = (V p)_i = \sum_{j=1}^{n} V_{ij} p_j = V(C_i)_{\text{pohon}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>spreadsheet</em> sederhana (<code>SUMPRODUCT</code>) untuk kolom matriks dan bandingkan dengan penjumlahan cabang pohon; selisih absolut wajib $\le 0,01$ satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Vektor peluang $p = [0,3; 0,5; 0,2]^T$ dan baris tabel aksi B $[100, 40, -50]$ memberi $(V p)_B = 30 + 20 - 10 = 40$. Pohon cabang B wajib memunculkan angka tepat $40$ di atas lingkaran $C_B$. Latihan: buat contoh satu kesalahan ketik pada penyalinan sel yang menyebabkan selisih $12$ satuan dan cara mendeteksinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman makro Excel atau perangkat lunak <em>add-in</em> komersial tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan memperkuat reliabilitas sebelum audit kesalahan (Bab 13). <strong>Sumber:</strong> Winston (2004), Bab 13; Clemen &amp; Reilly (2014), Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus dengan referensi sel relatif yang bergeser saat menggandakan blok peluang antar baris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dalam Pohon Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima kelas kesalahan paling sering terjadi pada analisis pohon keputusan beserta prosedur koreksi dan contoh tandingannya.</p>
  <details>
  <summary><h3>A. Jebakan memasukkan biaya terbenam (sunk cost)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas mengapa mencampur biaya masa lalu dapat memicu keputusan irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit setiap komponen biaya di cabang dan membuang item yang tak dapat dihindari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh klasik proyek gagal (<em>escalation of commitment</em>)</li>
    <li>Perbedaan perspektif akuntansi historis vs ekonomi ke depan</li>
    <li>Cara mengoreksi payoff pohon yang tercemar <em>sunk cost</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya relevan hanya biaya masa depan yang berbeda antar alternatif: $\Delta c(a_1, a_2) = c(a_1) - c(a_2)$ untuk biaya setelah $t=0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji: ubah keputusan dari <code>Lanjut</code> ke <code>Batal</code>. Komponen biaya yang angkanya tidak berubah sedikit pun harus dikeluarkan dari perbandingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Analisis keliru mencatat investasi lama Rp50 juta sebagai penalti hanya di cabang <code>Berhenti</code> ($-50$), sementara cabang <code>Lanjut</code> hanya dikurangi biaya tambahan Rp20 juta. Perbaikan: keluarkan Rp50 juta dari kedua cabang; bandingkan hanya arus kas bersih masa depan. Latihan: identifikasi mana <em>sunk cost</em> antara 'biaya izin tahun lalu' dan 'sewa gudang bulan depan'.</p>
  <h4>Batas Cakupan</h4>
  <p>Bias psikologis <em>sunk cost fallacy</em> secara eksperimental dibahas di Bidang Psikologi (Bidang 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti prinsip pemisahan biaya (12C) dengan contoh diagnosis kesalahan nyata. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 2–4; Raiffa (1968), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan biaya masa depan yang <em>sebenarnya</em> masih dapat dibatalkan karena mengiranya sebagai <em>sunk cost</em>.</p>
  </details>
  <details>
  <summary><h3>B. Urutan kronologis dan cabang informasi terbalik</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan logika ketika hasil acak ditulis di tempat yang belum dapat diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi dan membalik simpul yang melanggar kausalitas waktu informasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan menaruh pilihan keputusan <em>sesudah</em> kejadian acak yang belum teramati</li>
    <li>Dampak: menghasilkan estimasi EMV optimistis palsu (setara info sempurna)</li>
    <li>Prosedur pembalikan posisi simpul ke urutan sebenarnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan urutan menghasilkan $\sum_j P(s_j) \max_a V(a, s_j) = \text{EVwPI}$ alih-alih $\max_a \sum_j P(s_j) V(a, s_j) = \text{EMV}^*$, melebih-lebihkan proyek sebesar tepat $\text{EVPI}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan pada setiap simpul keputusan: 'Saat saya berada di kotak ini di dunia nyata, apakah informasi dari cabang di sebelah kiri saya <em>sudah</em> tertulis di tangan saya?' Jika belum, geser kotak ke kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang analis menggambar lingkaran <code>Permintaan Pasar</code> di akar lalu baru diikuti kotak <code>Jumlah Stok</code> sehingga memperoleh EMV Rp95 juta. Kenyataannya, stok ditentukan sebelum permintaan terjadi; setelah dibalik, EMV sejati turun menjadi Rp68 juta (terjadi inflasi semu Rp27 juta). Latihan: sebutkan mengapa kasus ini selalu memicu <em>overconfidence</em> pada proyek baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk kasus yang memang membeli akses informasi sempurna hipotetis (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan yang bertentangan dengan aturan kronologi (2E dan 7E). <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 2–4; Raiffa (1968), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil laporan survei (<em>imperfect info</em>) sama dengan keadaan alam sebenarnya sehingga melompati tahap pembaruan Bayes.</p>
  </details>
  <details>
  <summary><h3>C. Peluang cabang tidak berjumlah satu atau keliru normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi galat normalisasi yang menyebabkan angka EMV membesar atau menyusut secara palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi apakah peluang hilang, bertumpuk, atau salah dibagi saat inversi Bayes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak langsung galat $\sum p_j = 1 + \varepsilon$ terhadap skala EMV</li>
    <li>Gejala umum: menyalin <em>likelihood</em> mentah ke pohon keputusan</li>
    <li>Audit otomatis jumlah peluang tiap lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\sum_{j} p_j = 1 + \varepsilon$ dengan semua payoff bernilai positif konstan $V$, maka EMV bergeser secara palsu sebesar $\varepsilon \cdot V$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan catatan angka $\Sigma p$ di bawah setiap lingkaran selama tahap draf; angka selain <code>1,00</code> menghentikan <em>rollback</em> seketika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lingkaran berisi tiga cabang berpeluang $[0,5; 0,4; 0,2]$ ($\Sigma p = 1,10$) dengan payoff $[100, 100, 100]$. EMV terhitung $110$—jelas mustahil karena melampaui payoff maksimum $100$. Latihan: cek penyebab paling sering terjadinya $\sum p &lt; 1$ pada survei 3 kategori.</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi pembulatan kecil ($\pm 0,001$) dari tiga desimal dapat disesuaikan pada cabang terbesar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan disiplin normalisasi (2B, 3B, dan 10F) sebelum pengerjaan latihan terpadu. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 2–4; Raiffa (1968), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan semua peluang dengan konstanta asal tanpa menelusuri cabang mana yang sebenarnya kurang atau berlebih.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung ganda biaya cabang (double counting)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kesalahan pengurangan biaya di dua titik berbeda dalam satu lintasan pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan setiap rupiah biaya muncul tepat satu kali dari akar sampai segitiga terminal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola kesalahan umum: mengurangi biaya riset di cabang sekaligus di daun</li>
    <li>Pola kesalahan kedua: memasukkan pajak dan bunga pada payoff bersih setelah pajak</li>
    <li>Metode <em>highlight</em> warna atau kolom audit terpisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika biaya $c$ dikurangi dua kali pada lintasan, nilai akhir menjadi $V_{\text{salah}} = V_{\text{benar}} - c$, sehingga secara keliru merugikan cabang berbiaya awal (seperti riset atau ekspansi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda centang merah tepat di sebelah biaya yang telah disatukan ke angka daun; jangan pernah melakukan pengurangan lanjutan di simpul keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya survei Rp15 juta dikurangi di cabang <code>Beli Survei</code> dan dikurangi lagi di dalam angka payoff daun sehingga cabang survei tampak rugi Rp15 juta lebih besar dari kenyataan, menyebabkan penolakan survei yang sebenarnya layak ($\text{ENGS}$ asli $= +8$ juta tampak menjadi $-7$ juta). Latihan: rancang tabel rekonsiliasi 4 kolom untuk mencegah hitung ganda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pelaporan pajak penghasilan badan secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci pemahaman 3C dan 4E terhadap kasus survei Bab 9. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 2–4; Raiffa (1968), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai laba kotor untuk cabang <code>Tanpa Survei</code> dan nilai laba bersih setelah biaya tetap untuk cabang <code>Survei</code>.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan risiko ekor (tail risk) dan dominasi semu</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahaya memutlakkan angka EMV tanpa mengecek kelangsungan finansial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kasus ketika strategi ber-EMV tertinggi menyimpan kerugian fatal atau dominasi palsu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 'EMV positif tetapi peluang bangkrut signifikan'</li>
    <li>Membedakan dominasi penuh vs keunggulan rata-rata</li>
    <li>Prosedur menambahkan catatan pengaman batas kerugian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria kelayakan ganda: $\text{EMV}(a) \ge 0$ <strong>dan</strong> $P(V(a, S) &lt; -M_{\text{toleransi}}) \le \alpha$, di mana $M_{\text{toleransi}}$ batas rugi yang mampu ditanggung modal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tampilkan nilai minimum (rugi terburuk) dan peluangnya di bawah angka EMV pemenang. Jika rugi terburuk melebihi modal bersih, beri peringatan keras di memo rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Opsi spekulatif punya EMV $= +25$ juta ($+50$ juta pada $0,9$; $-200$ juta pada $0,1$). Opsi konservatif punya EMV $= +15$ juta pasti. Bagi unit usaha bermodal Rp100 juta, opsi spekulatif berisiko $10\%$ menyebabkan kebangkrutan meski EMV lebih tinggi Rp10 juta. Latihan: hitung peluang rugi maksimum $\alpha$ yang membuat kedua opsi tampak seimbang bagi pembuat keputusan.</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi utilitas eksponensial dan <em>certainty equivalent</em> lengkap dirujuk ke Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan memberi kewaspadaan praktis sebelum masuk ke latihan Bab 14–18. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 2–4; Raiffa (1968), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan strategi 'bebas masalah' semata karena EMV positif tanpa membeberkan potensi skenario terburuknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Pohon Dua Tahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi lima latihan kasus dua tahap bernilai angka utuh untuk melatih konstruksi pohon, rollback, pemangkasan, dan perumusan strategi kontingensi.</p>
  <details>
  <summary><h3>A. Kasus investasi kapasitas pabrik dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan pohon ekspansi bertahap dibandingkan pembangunan penuh langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun diagram, menghitung <em>rollback</em>, dan menulis strategi optimal dua tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: bangun pabrik kecil ($-80$ juta) vs pabrik besar ($-180$ juta)</li>
    <li>Tahap 2: jika pabrik kecil dan permintaan tinggi ($p=0,6$), pilih ekspansi ($-110$) vs bertahan</li>
    <li>Evaluasi arus kas dan penentuan pemenang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payoff bersih tahun 1–2 (Rp juta): Besar+Tinggi $= +320 - 180 = 140$; Besar+Rendah $= +100 - 180 = -80$; Kecil+Tinggi+Ekspansi $= +280 - 80 - 110 = 90$; Kecil+Tinggi+Tahan $= +190 - 80 = 110$; Kecil+Rendah $= +120 - 80 = 40$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) selesaikan $D_2$ di jalur Kecil+Tinggi; (2) hitung $C_1$ (Kecil) dan $C_1$ (Besar); (3) pilih cabang akar maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $D_2$: $\max(90, 110) = 110$ (pangkas Ekspansi). $C_{\text{Kecil}} = 0,6(110)+0,4(40) = 66+16 = 82$. $C_{\text{Besar}} = 0,6(140)+0,4(-80) = 84-32 = 52$. Pemenang: <code>Pabrik Kecil</code> lalu <code>Bertahan</code> (EMV $= +82$ juta). Latihan: pada nilai berapa biaya ekspansi harus turun agar opsi Ekspansi mengalahkan Bertahan?</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai waktu uang diasumsikan nol untuk memusatkan fokus pada mekanika <em>rollback</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2–5 ke satu kasus utuh. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan biaya pabrik kecil dua kali saat mengevaluasi cabang ekspansi.</p>
  </details>
  <details>
  <summary><h3>B. Kasus pemilihan pemasok dengan uji sampel</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan minimasi biaya (EMC) dalam pohon dua tahap rantai pasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah kontrak langsung atau uji sampel awal menghasilkan biaya harap terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Opsi 1: kontrak pemasok A (mahal pasti, biaya Rp50 juta)</li>
    <li>Opsi 2: kontrak pemasok B (murah Rp30 juta, peluang cacat $0,35$ dengan denda Rp45 juta)</li>
    <li>Opsi 3: uji sampel pemasok B dahulu (biaya Rp4 juta) sebelum kontrak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah biaya: $C^* = \min\{\text{EMC}_A,\ \text{EMC}_B,\ \text{EMC}_{\text{uji}}\text{ bersih}\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{EMC}$ tiap opsi terlebih dahulu, lalu coret cabang dengan biaya lebih besar di setiap simpul keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa uji: $\text{EMC}_A = 50$; $\text{EMC}_B = 30 + 0,35(45) = 30 + 15,75 = 45,75$ juta. Jadi pemasok B sudah unggul $4,25$ juta. Jika tersedia uji sampel sempurna (hanya untuk latihan awal) berbiaya $4$ juta: saat bagus pilih B ($30$), saat cacat pilih A ($50$), $\text{EMC}_{\text{uji}} = 4 + 0,65(30)+0,35(50) = 4 + 19,5 + 17,5 = 41,0$ juta (menang, hemat $4,75$ juta). Latihan: hitung biaya uji maksimum agar opsi uji tetap mengalahkan kontrak langsung B.</p>
  <h4>Batas Cakupan</h4>
  <p>Reliabilitas sampel tidak sempurna dibahas di latihan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep minimasi biaya (5A dan 8D) ke konteks logistik. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih angka terbesar ($50$) karena lupa bahwa seluruh nilai merepresentasikan biaya pengeluaran.</p>
  </details>
  <details>
  <summary><h3>C. Kasus proyek konstruksi dengan opsi asuransi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan menanggung risiko penuh vs membeli polis asuransi sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung EMV setelah memasukkan premi dan batas tanggungan (<em>deductible</em>) asuransi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur biaya risiko gangguan cuaca ($p=0,25$, kerugian Rp120 juta)</li>
    <li>Polis asuransi: premi Rp22 juta dengan <em>deductible</em> Rp16 juta</li>
    <li>Evaluasi apakah asuransi layak secara EMV vs alasan ketahanan modal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payoff bersih bila membeli asuransi saat terjadi gangguan: $-(\text{premi} + \text{deductible})$; saat aman: $-\text{premi}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun cabang <code>Tanpa Asuransi</code> dan <code>Beli Asuransi</code>, lalu bandingkan biaya harap keduanya dan risiko terburuknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa asuransi: $\text{EMC} = 0,25(120)+0,75(0) = 30$ juta (rugi terburuk $-120$). Dengan asuransi: $\text{EMC} = 22 + 0,25(16) = 26$ juta (rugi terburuk $-38$). Asuransi unggul Rp4 juta secara EMC sekaligus memotong rugi terburuk dari $-120$ ke $-38$. Latihan: hitung batas maksimum premi agar asuransi tetap menguntungkan secara EMC.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis pajak atas premi asuransi atau klausul pengecualian polis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat 5A dan pertimbangan risiko ekor (13E). <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan <em>deductible</em> Rp16 juta sehingga kerugian dengan asuransi dihitung hanya sebesar premi Rp22 juta.</p>
  </details>
  <details>
  <summary><h3>D. Analisis titik impas peluang (p*) dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Melatih pencarian ambang peluang di mana strategi optimal berganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan linear $p^*$ secara aljabar dan menafsirkan rentang keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun ekspresi $\text{EMV}(a_1; p)$ dan $\text{EMV}(a_2; p)$</li>
    <li>Menyelesaikan persamaan $\text{EMV}(a_1; p^*) = \text{EMV}(a_2; p^*)$</li>
    <li>Menentukan rentang $p$ yang mendukung masing-masing aksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua alternatif dengan fungsi linear $\text{EMV}_1(p) = \alpha_1 p + \beta_1$ dan $\text{EMV}_2(p) = \alpha_2 p + \beta_2$, titik impasnya $p^* = \frac{\beta_2 - \beta_1}{\alpha_1 - \alpha_2}$ (sah bila $0 \le p^* \le 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu nilai di kiri $p^*$ dan satu di kanan $p^*$ untuk memastikan tidak ada salah arah pertidaksamaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 14A: $\text{EMV}_{\text{Kecil}}(p) = 110p + 40(1-p) = 70p + 40$; $\text{EMV}_{\text{Besar}}(p) = 140p - 80(1-p) = 220p - 80$. Titik impas: $70p + 40 = 220p - 80 \Rightarrow 150p = 120 \Rightarrow p^* = 0,80$. Jadi Pabrik Kecil optimal untuk $p &lt; 0,80$, dan Pabrik Besar baru menang bila $p &gt; 0,80$. Latihan: verifikasi angka pada $p = 0,80$ dan $p = 0,85$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk satu parameter peluang yang berubah sementara semua payoff tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani 8F menuju analisis sensitivitas penuh Bab 17. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Pabrik Besar menang pada $p &lt; 0,80$ karena terbalik membaca arah kemiringan garis.</p>
  </details>
  <details>
  <summary><h3>E. Penulisan memo rekomendasi dari hasil latihan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan seluruh angka latihan 14A–14D ke laporan ringkas yang siap diambil keputusannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rekomendasi lengkap dengan EMV, margin, risiko terburuk, dan ambang $p^*$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi antara rekomendasi naratif dan diagram</li>
    <li>Mencantumkan alasan memilih opsi pertama beserta pemicu perubahannya</li>
    <li>Kejelasan bahasa keputusan untuk pembaca eksekutif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen memo wajib: (1) pilihan $\pi^*$, (2) $V^*$ dan $\Delta$, (3) $P_{\text{rugi}}$ / skenario terburuk, (4) ambang $p^*$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan maksimal satu paragraf utama atau empat butir pendek agar mudah dipindai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh untuk 14A: 'Bangun Pabrik Kecil tanpa ekspansi lanjutan (EMV Rp82 juta, unggul Rp30 juta dari Pabrik Besar). Skenario terburuk tetap memberi laba Rp40 juta. Keputusan baru berbalik ke Pabrik Besar bila peluang permintaan tinggi melampaui $80\%$.' Latihan: tulis memo serupa untuk kasus asuransi 14C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata letak slide presentasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan mengantar ke latihan nilai informasi (Bab 15). <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Winston (2004), Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan angka EMV tanpa menyebut titik impas $p^*$ yang sangat menentukan keyakinan manajemen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Terpadu Nilai Informasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji penguasaan lengkap perhitungan EVPI, EOL, EVSI, ENGS, pembaruan Bayes, serta efisiensi informasi pada lima kasus terukur.</p>
  <details>
  <summary><h3>A. Latihan EVPI dan verifikasi EOL manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Melatih konsistensi ganda perhitungan batas atas informasi sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{EMV}^*$, $\text{EVwPI}$, EVPI, serta memeriksa hasilnya melalui $\text{EOL}^*$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga alternatif produksi (Kecil, Sedang, Besar) dan tiga keadaan permintaan</li>
    <li>Pembentukan tabel <em>opportunity loss</em> per kolom</li>
    <li>Verifikasi identitas $\text{EVPI} = \text{EOL}^*$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payoff (Rp juta) pada permintaan [Rendah $0,25$; Sedang $0,50$; Tinggi $0,25$]: Kecil $[40, 40, 40]$; Sedang $[10, 70, 70]$; Besar $[-40, 50, 120]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $\text{EMV}$ tiap baris; (2) lingkari maks kolom untuk $\text{EVwPI}$; (3) hitung EVPI; (4) bentuk matriks <em>regret</em> dan cek $\text{EOL}^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>EMV: Kecil $= 40$; Sedang $= 2,5+35+17,5 = 55$; Besar $= -10+25+30 = 45$ $\Rightarrow \text{EMV}^* = 55$ (Sedang). Maks kolom: $[40, 70, 120]$ $\Rightarrow \text{EVwPI} = 0,25(40)+0,50(70)+0,25(120) = 10+35+30 = 75$. Jadi $\text{EVPI} = 75-55 = 20$ juta. Cek EOL: baris Sedang punya <em>regret</em> $[30, 0, 50]$, $\text{EOL}(\text{Sedang}) = 0,25(30)+0+0,25(50) = 20$ (cocok). Latihan: hitung $\text{EOL}$ untuk baris Kecil dan Besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan biaya informasi sempurna nol sebagai acuan plafon.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 secara utuh sebagai prasyarat kasus EVSI (15B). <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 2; Howard (1966), hlm. 22–26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai maksimum per baris alih-alih per kolom saat mencari EVwPI.</p>
  </details>
  <details>
  <summary><h3>B. Latihan EVSI uji pasar dengan akurasi asimetris</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan pembaruan Bayes dan <em>rollback</em> untuk menghitung nilai uji pasar nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan tabel gabungan, posterior, $\text{EMV}_{\text{sampel}}$, EVSI, dan ENGS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prior pasar: Sukses $0,40$, Gagal $0,60$; Opsi: Luncurkan vs Batal ($0$)</li>
    <li>Payoff Luncurkan: Sukses $+150$ juta, Gagal $-60$ juta</li>
    <li>Uji pasar: $P(+ \mid \text{Sukses}) = 0,80$, $P(- \mid \text{Gagal}) = 0,75$, biaya $c_s = 12$ juta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EVSI} = \text{EMV}_{\text{sampel (bruto)}} - \text{EMV}^*$; $\text{ENGS} = \text{EVSI} - c_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung $\text{EMV}^*$; (2) hitung $P(+)$ dan $P(-)$; (3) hitung posterior; (4) cari keputusan terbaik di cabang <code>+</code> dan <code>-</code>; (5) hitung EVSI dan ENGS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa tes: $\text{EMV}(\text{Luncurkan}) = 0,4(150)+0,6(-60) = 60-36 = +24$ juta (menang vs Batal $0$). Uji pasar: $P(+) = 0,4(0,8)+0,6(0,25) = 0,32+0,15 = 0,47$; $P(-) = 0,08+0,45 = 0,53$. Posterior <code>+</code>: $P(S\mid +)=0,32/0,47$, $P(G\mid +)=0,15/0,47$ $\Rightarrow \text{EMV}(\text{Luncurkan}\mid +) = (48-9)/0,47 = 39/0,47 \approx 82,98$ (pilih Luncurkan). Posterior <code>-</code>: $P(S\mid -)=0,08/0,53$, $P(G\mid -)=0,45/0,53$ $\Rightarrow \text{EMV}(\text{Luncurkan}\mid -) = (12-27)/0,53 = -15/0,53 \approx -28,30$ (pilih Batal $= 0$). Maka $\text{EMV}_{\text{bruto}} = 0,47(39/0,47) + 0,53(0) = 39,0$ juta! Sehingga $\text{EVSI} = 39 - 24 = 15,0$ juta dan $\text{ENGS} = 15 - 12 = +3,0$ juta (layak). Latihan: hitung $\text{EVPI}$ dan efisiensi $\eta$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu tes tunggal dua hasil; tes berlapis ganda tidak diulas di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 9 dan Bab 10 dalam satu perhitungan eksak. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 2; Howard (1966), hlm. 22–26.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $P(S\mid +)$ menjadi $0,68$ di tengah perhitungan lalu kehilangan ketepatan angka Rp39 juta yang sebenarnya eksak.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan dua lembaga survei berbeda</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengambilan keputusan pemilihan vendor berdasarkan ENGS dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara Lembaga X, Lembaga Y, dan tanpa survei secara kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lembaga X (data 15B): EVSI $= 15,0$ juta, biaya $= 12,0$ juta</li>
    <li>Lembaga Y (lebih akurat): EVSI $= 24,0$ juta, biaya $= 19,5$ juta</li>
    <li>Perhitungan $\text{EVPI} = 0,4(150) - 24 = 36,0$ juta sebagai pembanding efisiensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih $v^* = \arg\max\{0,\ \text{ENGS}_X,\ \text{ENGS}_Y\}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ENGS serta efisiensi $\eta = \text{EVSI}/\text{EVPI}$ di dalam satu tabel 4 kolom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lembaga X: $\eta = 15/36 \approx 41,7\%$, $\text{ENGS}_X = 15 - 12 = +3,0$ juta. Lembaga Y: $\eta = 24/36 \approx 66,7\%$, $\text{ENGS}_Y = 24 - 19,5 = +4,5$ juta. Pemenang: <strong>Lembaga Y</strong> (EMV bersih $= 24 + 4,5 = 28,5$ juta). Latihan: berapa harga maksimum Lembaga Y agar masih mengalahkan Lembaga X?</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan perbedaan durasi pengerjaan kecuali dinyatakan sebagai biaya tunda.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan 9C–9D dengan melanjutkan hasil eksak 15B. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 2; Howard (1966), hlm. 22–26.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Lembaga X semata karena tarif awalnya Rp7,5 juta lebih murah.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung batas bayar maksimum dan efisiensi tes</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan plafon harga negosiasi untuk layanan riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan harga impas, margin aman, dan persentase efisiensi informasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti negosiasi harga berdasarkan $\text{EVSI}$ bukan $\text{EVPI}$</li>
    <li>Margin pengaman ketika reliabilitas tes berisiko lebih rendah dari klaim</li>
    <li>Penyajian rentang harga wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang harga layak: $0 &lt; c_s \le \text{EVSI} = \eta \cdot \text{EVPI}$. Jika reliabilitas sebenarnya lebih rendah dari klaim, EVSI ikut turun sehingga batas aman negosiasi biasanya $&lt; 0,7\cdot \text{EVSI}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu nilai eksak $\text{EVSI}$, lalu siapkan tabel penurunan margin jika $\text{EVSI}$ meleset $20\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\text{EVSI} = 15$ juta (15B), batas mutlak adalah Rp15 juta. Bila manajemen menginginkan penyangga aman $20\%$, tawaran maksimum negosiasi adalah $0,80 \times 15 = 12$ juta. Latihan: bila vendor meminta Rp14 juta dan akurasi tes turun sehingga $\text{EVSI}$ menjadi Rp11 juta, hitung ENGS aktualnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan teori tawar-menawar permainan (<em>bargaining game</em> pada Buku 39).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi 15B–15C untuk kebutuhan praktis negosiasi riset. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 2; Howard (1966), hlm. 22–26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan EVPI ($36$ juta) sebagai plafon penawaran untuk survei berakurasi sedang.</p>
  </details>
  <details>
  <summary><h3>E. Latihan deteksi kasus informasi bernilai nol</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jebakan tes yang kelihatannya layak tetapi secara matematis menghasilkan $\text{EVSI} = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara cepat kapan sebuah laporan tidak mengubah aksi optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prior sangat kuat ($P(S) = 0,85, P(G) = 0,15$) dengan tes akurasi $60\%$</li>
    <li>Perhitungan posterior kedua hasil tes (<code>+</code> dan <code>-</code>)</li>
    <li>Verifikasi bahwa aksi <code>Luncurkan</code> tetap menang di kedua cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\text{EMV}(\text{Luncurkan} \mid +) &gt; 0$ <strong>dan</strong> $\text{EMV}(\text{Luncurkan} \mid -) &gt; 0$ (dengan aksi awal <code>Luncurkan</code>), maka $\text{EVSI} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup cek cabang yang paling menentang prior (hasil <code>-</code>). Jika hasil <code>-</code> pun masih memberi $\text{EMV} &gt; 0$, tidak perlu repot menghitung cabang <code>+</code>—tes pasti tidak bernilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memakai payoff 15B ($+150$ / $-60$), prior $P(S)=0,85$, tes $P(-\mid G)=0,60$, $P(-\mid S)=0,40$. Saat laporan <code>-</code>: $P(S,-)=0,34$; $P(G,-)=0,09$. Nilai numerator $\text{EMV}(\text{Luncurkan}\mid -)$ adalah $0,34(150)+0,09(-60) = 51 - 5,4 = +45,6 &gt; 0$. Jadi bahkan saat laporan negatif, keputusan tetap <code>Luncurkan</code>! Akibatnya $\text{EVSI} = 0$. Latihan: hitung ulang jika akurasi tes dinaikkan menjadi $90\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada opsi biner <code>Luncurkan/Batal</code>; bila ada opsi <code>Kecil</code>, hasil <code>-</code> bisa jadi bernilai.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan teorema 9E ke soal numerik nyata. <strong>Sumber:</strong> Raiffa &amp; Schlaifer (1961), Bab 2; Howard (1966), hlm. 22–26.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli survei berbiaya kecil ($2$ juta) karena 'lumayan murah', padahal manfaatnya tepat Rp0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Peluncuran Produk Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan seluruh perangkat pohon keputusan—prior, survei pasar, pembaruan Bayes, opsi peluncuran terbatas, dan uji ketahanan—pada satu kasus peluncuran produk.</p>
  <details>
  <summary><h3>A. Perumusan alternatif dan skenario permintaan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas masalah, biaya pengembangan, serta tiga skenario penerimaan pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun struktur $(A, S, V)$ lengkap untuk kasus peluncuran produk konsumen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alternatif awal: Luncurkan Nasional, Uji Pasar Dulu, atau Batal</li>
    <li>Keadaan permintaan: Kuat ($0,35$), Sedang ($0,40$), Lemah ($0,25$)</li>
    <li>Payoff bersih (Rp juta) setelah dikurangi biaya produksi &amp; distribusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payoff Nasional (Rp juta): Kuat $+240$, Sedang $+60$, Lemah $-140$. Payoff Batal: $0$ pada seluruh keadaan. Biaya uji pasar regional ($c_u$): Rp18 juta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi jumlah prior $0,35+0,40+0,25 = 1,00$ dan pastikan biaya pengembangan masa lalu sudah dikeluarkan sebagai <em>sunk cost</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Skenario terburuk Nasional adalah $-140$ juta (rugi besar). Jika perusahaan memiliki modal cadangan Rp200 juta, risiko ini besar sehingga opsi uji pasar layak diuji. Latihan: identifikasi satu contoh <em>sunk cost</em> dalam proyek peluncuran produk baru ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan harga dinamis ataupun bauran pemasaran kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kerangka 1C dan 12C ke kasus menyeluruh. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kembali biaya R&amp;D yang sudah habis tahun lalu ke dalam cabang <code>Luncurkan</code> maupun <code>Batal</code>.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi baseline tanpa riset pasar dan EVPI</h3></summary>
  <p><strong>Catatan:</strong> Membangun angka pembanding awal sebelum menambahkan opsi survei.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\text{EMV}^*$, $\text{EVwPI}$, dan $\text{EVPI}$ untuk menetapkan batas harga riset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi cabang <code>Luncurkan Nasional</code> vs <code>Batal</code></li>
    <li>Perhitungan plafon atas EVPI</li>
    <li>Saringan cepat kelayakan biaya survei Rp18 juta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EMV}_{\text{Nas}} = 0,35(240) + 0,40(60) + 0,25(-140)$; $\text{EVwPI} = 0,35(240) + 0,40(60) + 0,25(0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\text{EMV}^*$, cek apakah $c_u \le \text{EVPI}$. Bila tidak, hentikan pemodelan riset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\text{EMV}_{\text{Nas}} = 84 + 24 - 35 = +73$ juta (menang vs Batal $0$). $\text{EVwPI} = 84 + 24 + 0 = 108$ juta. Maka $\text{EVPI} = 108 - 73 = 35$ juta. Karena biaya uji pasar Rp18 juta $&lt; 35$ juta, opsi ini lolos saringan pertama dan layak dianalisis Bayes-nya. Latihan: hitung ulang EVPI bila peluang Lemah naik menjadi $0,35$ (Sedang $0,30$, Kuat $0,35$).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka payoff diasumsikan sudah dalam nilai kini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan prosedur Bab 8 langsung pada kasus utama. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa pada permintaan Lemah, informasi sempurna menyarankan <code>Batal</code> ($0$), bukan <code>Luncurkan</code> ($-140$).</p>
  </details>
  <details>
  <summary><h3>C. Integrasi hasil uji pasar dan pembaruan Bayes</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan matriks keakuratan uji pasar tiga hasil untuk memperoleh posterior.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang marginal laporan (<code>Baik</code>, <code>Netral</code>, <code>Buruk</code>) dan nilai EMV tiap cabang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reliabilitas uji pasar $P(z_k \mid s_j)$ berbentuk $3 \times 3$</li>
    <li>Perhitungan tabel peluang gabungan $3 \times 3$</li>
    <li>Keputusan bersyarat (<code>Luncurkan</code> vs <code>Batal</code>) pada setiap hasil laporan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks <em>likelihood</em> <code>[Baik, Netral, Buruk]</code>: Kuat $[0,70; 0,20; 0,10]$; Sedang $[0,30; 0,50; 0,20]$; Lemah $[0,10; 0,20; 0,70]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sel gabungan dengan mengalikan prior, jumlahkan per kolom untuk $P(z_k)$, lalu evaluasi numerator $\text{EMV}(\text{Nas} \mid z_k)$ (bandingkan dengan $0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil <code>Baik</code> ($P = 0,245+0,12+0,025 = 0,39$): num $= 0,245(240)+0,12(60)+0,025(-140) = 58,8+7,2-3,5 = +62,5$ (pilih Nas). Hasil <code>Netral</code> ($P = 0,07+0,20+0,05 = 0,32$): num $= 16,8+12-7 = +21,8$ (pilih Nas). Hasil <code>Buruk</code> ($P = 0,035+0,08+0,175 = 0,29$): num $= 8,4+4,8-24,5 = -11,3$ (pilih Batal $= 0$). Maka $\text{EMV}_{\text{bruto}} = 62,5+21,8+0 = 84,3$ juta! Latihan: hitung EVSI dan ENGS (dengan $c_u = 18$ juta).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada uji pasar tunggal; tidak memasukkan modifikasi desain produk di tengah jalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan 10E dan 9A secara presisi menggunakan numerator eksak tanpa pembulatan antara. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil survei Rp18 juta langsung layak karena EVPI = 35 juta, padahal setelah dihitung $\text{EVSI} = 84,3 - 73 = 11,3 &lt; 18$ sehingga $\text{ENGS} = -6,7$ juta!</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi opsi peluncuran bertahap (soft launch)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana menambah alternatif baru dapat mengalahkan survei tradisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan <em>soft launch</em> (biaya terbatas dengan hak ekspansi/batal) dalam pohon yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Soft launch</em> berbiaya Rp20 juta, tetapi langsung menghentikan rugi besar saat permintaan Lemah</li>
    <li>Bila Kuat/Sedang, lanjut ekspansi nasional (hasil bersih $+210$ / $+35$)</li>
    <li>Bila Lemah, langsung dihentikan (rugi terbatas $-20$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Payoff <em>soft launch</em> (sudah bersih biaya awal): Kuat $+210$, Sedang $+35$, Lemah $-20$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan langsung EMV ketiga cabang akar: <code>Luncurkan Nasional</code>, <code>Uji Pasar + Nasional</code>, dan <code>Soft Launch</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\text{EMV}_{\text{soft}} = 0,35(210)+0,40(35)+0,25(-20) = 73,5 + 14 - 5 = +82,5$ juta! Angka ini mengalahkan Nasional ($73,0$) maupun Uji Pasar bersih ($84,3 - 18 = 66,3$), sekaligus memangkas rugi terburuk dari $-140$ ke $-20$. Latihan: hitung selisih keuntungan $\Delta$ antara <em>Soft Launch</em> dan <code>Luncurkan Nasional</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan <em>soft launch</em> tidak memicu peniruan cepat oleh pesaing besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip opsi keluar (11E) dengan desain kreatif alternatif (1C). <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Terpaku hanya pada dua opsi awal (<code>Uji</code> vs <code>Nasional</code>) dan melewatkan desain alternatif bertahap yang jauh lebih unggul.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi akhir dan uji ketahanan kasus</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh temuan kasus peluncuran produk menjadi keputusan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan strategi terpilih, nilai harap, batas rugi, dan uji sensitivitas singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan final 4 strategi (Batal, Uji Pasar, Nasional, Soft Launch)</li>
    <li>Uji sensitivitas singkat terhadap biaya <em>soft launch</em></li>
    <li>Penegasan aturan penghentian pada skenario Lemah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ringkas: <code>Batal</code> ($0$); <code>Uji Pasar</code> ($66,3$, $\text{ENGS}=-6,7$); <code>Nasional</code> ($73,0$, min $-140$); <code>Soft Launch</code> ($82,5$, min $-20$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan rekomendasi akhir memuat kriteria terukur kapan harus berhenti setelah <em>soft launch</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rekomendasi: pilih <strong>Soft Launch</strong> (EMV $+82,5$ juta, unggul Rp9,5 juta dari Nasional dan Rp16,2 juta dari Uji Pasar; rugi terburuk hanya $-20$ juta). Keunggulan bertahan selama biaya tambahan <em>soft launch</em> tidak membengkak lebih dari Rp9,5 juta di atas skenario ini. Latihan: tuliskan 3 indikator pasar yang dipakai untuk memutus <code>lanjut</code> vs <code>henti</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek operasional distribusi fisik berada di luar cakupan cetak biru analitis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebagai aplikasi bisnis nyata sebelum membahas sensitivitas umum di Bab 17. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5; Hillier &amp; Lieberman (2021), Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan survei pasar ber-ENGS negatif ($-6,7$) semata karena merasa prosedur formal mewajibkan survei.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir Manfaat dan Sensitivitas Informasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik menguji ketangguhan rekomendasi pohon keputusan dan nilai informasi ketika akurasi tes, biaya riset, payoff, atau prior bergeser dari nilai awal.</p>
  <details>
  <summary><h3>A. Sensitivitas satu arah terhadap akurasi survei</h3></summary>
  <p><strong>Catatan:</strong> Menentukan seberapa tajam akurasi tes dapat turun sebelum nilai EVSI jatuh di bawah biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan $\text{EVSI}(a)$ untuk tingkat reliabilitas simetris $a$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi akurasi $a = P(+ \mid T) = P(- \mid R)$ dari $0,50$ hingga $1,00$</li>
    <li>Mengapa pada $a = 0,50$, $\text{EVSI} = 0$, dan pada $a = 1,00$, $\text{EVSI} = \text{EVPI}$</li>
    <li>Menemukan akurasi minimum $a^*$ agar survei tetap impas ($\text{EVSI}(a^*) = c_s$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tes simetris dengan akurasi $a \in [0,5; 1,0]$, fungsi $\text{EVSI}(a)$ bersifat monoton naik dan sepotong-linear (mendatar bernilai $0$ hingga ambang perubahan keputusan, lalu naik lurus ke EVPI di $a = 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi di 3 titik ($a = 0,6; 0,75; 0,9$) untuk memetakan lereng kenaikan $\text{EVSI}$, lalu lakukan interpolasi linear tepat pada ruas yang melewati garis biaya $c_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus biner 15B (Luncurkan $+150/-60$, prior $P(S)=0,4$), jika tes simetris berakurasi $a$: saat laporan <code>-</code>, numerator $= 0,4(1-a)(150)+0,6a(-60) = 60 - 96a$. Batal dipilih saat $a &gt; 60/96 = 0,625$. Saat $a=0,70$: penghematan dibanding tanpa tes $= 96(0,70)-60 = 7,2$ juta. Saat $a=0,80$: $\text{EVSI} = 16,8$ juta. Maka biaya $c_s = 12$ juta butuh $a^* = (60+12)/96 = 0,75$ ($75\%$). Latihan: hitung $a^*$ bila biaya survei $c_s = 16,8$ juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada variasi satu parameter akurasi ($a$); variasi simultan dibahas secara konseptual di 17B.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas hasil 15B menjadi alat negosiasi jaminan mutu vendor. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5–6; Raiffa (1968), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan akurasi dari $50\%$ ke $60\%$ langsung memberi $20\%$ dari EVPI, padahal di bawah $a=0,625$ nilainya masih nol.</p>
  </details>
  <details>
  <summary><h3>B. Peta keputusan ambang (threshold map) dua parameter</h3></summary>
  <p><strong>Catatan:</strong> Memetakan wilayah pilihan optimal pada bidang biaya riset ($c_s$) dan akurasi ($a$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca dan membuat grafik batas pemisah antara <code>Beli Riset</code> dan <code>Tanpa Riset</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal akurasi ($a$) dan sumbu vertikal biaya ($c_s$)</li>
    <li>Kurva batas $c_s = \text{EVSI}(a)$ yang membagi bidang menjadi dua zona</li>
    <li>Interpretasi titik koordinat aktual $(a_0, c_0)$ dan jarak amannya ke garis batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zona <code>Beli Riset</code> adalah himpunan $\{(a, c_s) : c_s &lt; \text{EVSI}(a)\}$; zona <code>Tanpa Riset</code> adalah $\{(a, c_s) : c_s &gt; \text{EVSI}(a)\}$ (Clemen &amp; Reilly, 2014).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot kurva $\text{EVSI}(a)$ menggunakan 3–4 titik hitung, lalu tandai penawaran vendor; jarak vertikal ke kurva adalah ENGS, sedangkan jarak horizontal ke kanan batas adalah cadangan akurasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan 17A: titik batas berada pada $(0,625; 0)$, $(0,75; 12)$, dan $(1,0; 36)$ (garis lurus dengan kemiringan $96$). Sebuah vendor menawarkan $(a=0,85, c=15)$. Karena pada $a=0,85$, nilai batas $\text{EVSI} = 96(0,85)-60 = 21,6 &gt; 15$, titik berada aman di zona <code>Beli Riset</code> dengan ENGS $+6,6$ juta. Latihan: klasifikasikan titik $(0,70; 10)$ dan $(0,90; 22)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup plot kontur tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi 17A menjadi alat visualisasi keputusan bagi manajemen. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5–6; Raiffa (1968), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menempatkan titik di atas garis kurva sebagai zona layak beli padahal di atas garis artinya biaya melebihi manfaat.</p>
  </details>
  <details>
  <summary><h3>C. Analisis tornado sederhana untuk sensitivitas payoff</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan parameter mana yang paling besar mengguncang EMV saat berubah $\pm 20\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel dan diagram batang <em>tornado</em> untuk memprioritaskan fokus pengumpulan data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah satu input payoff pada satu waktu (lainnya tetap)</li>
    <li>Menghitung rentang dampak $\Delta \text{EMV} = \text{EMV}_{\text{tinggi}} - \text{EMV}_{\text{rendah}}$</li>
    <li>Mengurutkan batang dari rentang terlebar (paling sensitif) di paling atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas satu parameter $x$: rentang $W(x) = \left|\text{EMV}(x_{\text{maks}}) - \text{EMV}(x_{\text{min}})\right|$, biasanya diuji pada pergeseran $\pm 10\%$ atau $\pm 20\%$ dari nilai dasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kunci $\text{EMV}_{\text{dasar}}$; (2) uji tiap variabel harga, biaya tetap, dan biaya variabel; (3) catat selisih dan apakah pilihan optimal sempat berganti; (4) urutkan menurun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada suatu proyek (EMV dasar $= 60$ juta), variasi $\pm 20\%$ menghasilkan rentang: Harga jual $[36, 84]$ ($W=48$); Biaya variabel $[46, 74]$ ($W=28$); Biaya tetap $[54, 66]$ ($W=12$). Maka prioritas riset akurasi data harus diarahkan terlebih dahulu ke <strong>Harga jual</strong>, bukan Biaya tetap. Latihan: hitung ulang urutan bila biaya tetap membengkak dua kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis <em>tornado</em> tidak menangkap interaksi silang dua parameter yang berubah bersamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke validasi ketahanan model pada kasus Bab 18. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5–6; Raiffa (1968), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu berbulan-bulan menyempurnakan taksiran biaya tetap padahal batang <em>tornado</em>-nya paling pendek.</p>
  </details>
  <details>
  <summary><h3>D. Dampak ketidakpastian prior terhadap EVPI</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi stabilitas rekomendasi ketika tim berbeda pendapat tentang peluang awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ulang $\text{EMV}^*$ dan $\text{EVPI}$ pada skenario prior pesimistis, dasar, dan optimistis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan tiga skenario keyakinan (<em>low, base, high prior</em>)</li>
    <li>Mencari apakah keputusan terbaik konsisten di ketiga skenario</li>
    <li>Peran konsensus prior ketika dua pengambil keputusan berdebat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang keputusan robust adalah himpunan $P_{\text{rob}} = [p_{\min}, p_{\max}]$ di mana $\arg\max_a \text{EMV}(a; p)$ tidak berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alih-alih berdebat tanpa akhir soal apakah $p = 0,40$ atau $0,45$, hitung dulu $p^*$ (14D). Jika seluruh rentang perbedaan tim berada di sisi yang sama dari $p^*$, akhiri debat—keputusannya tetap identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim pemasaran yakin $P(\text{tinggi}) = 0,55$, tim keuangan yakin $0,45$. Titik impas model adalah $p^* = 0,30$. Karena baik $0,45$ maupun $0,55$ jauh di atas $0,30$, keputusan tidak berubah sehingga perbedaan pendapat $10\%$ tersebut tidak menghalangi eksekusi. Latihan: bagaimana tindakan Anda bila tim keuangan yakin $0,25$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan ketidakpastian tingkat kedua (<em>hierarchical Bayes</em>) bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan 8F dan 14D sebagai pemecah kebuntuan diskusi tim. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5–6; Raiffa (1968), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak memutuskan sebelum semua pihak sepakat pada satu angka peluang eksak sampai dua desimal.</p>
  </details>
  <details>
  <summary><h3>E. Kapan EMV perlu didampingi kriteria risiko lain</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas jujur penerapan seluruh metode nilai harap di Buku 38.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali situasi yang mewajibkan tambahan batas rugi atau peralihan ke teori utilitas (Buku 37).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyek tunggal bernilai sangat besar dibanding total ekuitas</li>
    <li>Ketidakmampuan mengukur probabilitas objektif (<em>ambiguity</em>)</li>
    <li>Konflik antara EMV tinggi dan preferensi pemangku kepentingan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\text{Rugi Terburuk} / \text{Ekuitas} &gt; \theta_{\text{aman}}$ (mis. $&gt; 20\text{–}30\%$), asumsi netralitas risiko $u(x) = x$ mulai tidak sah dan perlu diperhalus dengan fungsi utilitas cekung (Buku 37).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu paragraf 'Catatan Keterbatasan EMV' pada setiap laporan proyek bernilai material agar pembaca memahami batas model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perusahaan beraset Rp500 juta menilai proyek dengan peluang $80\%$ untung Rp200 juta dan $20\%$ rugi Rp400 juta ($\text{EMV} = +80$ juta). Meski EMV sangat menarik, rugi Rp400 juta memangkas $80\%$ aset perusahaan sehingga EMV saja tidak memadai. Latihan: sarankan 2 mitigasi agar eksposur risiko proyek turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail matematis konstruksi kurva utilitas diserahkan sepenuhnya ke Buku 37.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kohesi batas cakupan antara Buku 38 dan Buku 37 sebelum studi kasus puncak Bab 18. <strong>Sumber:</strong> Clemen &amp; Reilly (2014), Bab 5–6; Raiffa (1968), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rekomendasi EMV murni pada proyek yang sekali gagal dapat menutup usaha.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Perluasan Pabrik Bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu satu kajian kasus puncak terpadu: perluasan kapasitas pabrik bertahap dengan survei permintaan, faktor diskonto dua periode, rollback lengkap, nilai informasi, dan audit model.</p>
  <details>
  <summary><h3>A. Pemodelan struktur kapasitas dan alternatif tahap 1</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan seluruh pilihan awal serta opsi ekspansi lanjutan pada kasus manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun struktur pohon asimetris dua periode dengan kode simpul baku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alternatif $D_0$: Langsung Besar ($-200$), Bertahap Kecil ($-90$), atau Tunda/Survei ($-15$)</li>
    <li>Opsi tahap 2 (khusus jalur Kecil saat permintaan tinggi): Ekspansi ($-100$) vs Bertahan</li>
    <li>Keadaan permintaan: Tinggi ($p=0,55$), Rendah ($p=0,45$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kini arus kas operasi bersih (Rp juta, sebelum biaya investasi): Besar+Tinggi $= 440$, Besar+Rendah $= 110$; Kecil+Tinggi+Ekspansi $= 360$, Kecil+Tinggi+Tahan $= 260$, Kecil+Rendah $= 145$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Konvensi A (akumulasi seluruh biaya investasi ke daun) dan beri kode unik <code>D1</code>, <code>C1.1</code>, <code>D2.1</code>, dst.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Payoff bersih: Besar+Tinggi $= 240$; Besar+Rendah $= -90$; Kecil+Tinggi+Ekspansi $= 360-90-100 = 170$; Kecil+Tinggi+Tahan $= 260-90 = 170$; Kecil+Rendah $= 145-90 = 55$. Latihan: identifikasi cabang mana yang seri di $D_{2.1}$ dan kriteria sekunder apa yang dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan depresiasi pajak non-tunai agar fokus tetap pada arus kas keputusan.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum desain struktur dari Bab 2, 6, dan 12. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Clemen &amp; Reilly (2014), Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan biaya investasi tahap 1 ($90$) dan tahap 2 ($100$) saat menghitung jalur ekspansi.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian arus kas diskonto dua periode</h3></summary>
  <p><strong>Catatan:</strong> Memastikan biaya ekspansi tahap 2 dibandingkan secara adil pada nilai kini $t=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendiskontokan arus kas tahap 2 dengan faktor $(1+i)^{-1}$ untuk menguji perubahan peringkat opsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh tingkat diskonto $i = 10\%$ terhadap biaya ekspansi tertunda</li>
    <li>Perbandingan PV biaya investasi bertahap ($90 + 100/1,1$) vs sekaligus ($200$)</li>
    <li>Alasan penundaan belanja modal memperbaiki profil arus kas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kini biaya ekspansi $t=1$: $\text{PV}(100) = 100 / 1,10 \approx 90,91$ juta. Total PV investasi bertahap jika ekspansi dilakukan $= 90 + 90,91 = 180,91$ juta (hemat $\approx 19,09$ juta dibanding $-200$ di $t=0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan angka setelah diskonto secara seragam pada seluruh cabang $t=1$ sebelum menjalankan <em>rollback</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah penyesuaian PV biaya ekspansi ($90,91$), payoff Kecil+Tinggi+Ekspansi naik dari $170$ menjadi $360 - 180,91 \approx 179,09$ juta (mengalahkan Bertahan $170,00$). Latihan: hitung ulang payoff tersebut bila tingkat diskonto naik menjadi $15\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi arus kas operasi $360, 260, 145$ telah dinyatakan dalam nilai kini setara.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung konsep diskonto (11B) ke kasus manufaktur. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Clemen &amp; Reilly (2014), Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendiskontokan pendapatan tetapi membiarkan biaya konstruksi tahap 2 pada nilai nominal tanpa diskonto.</p>
  </details>
  <details>
  <summary><h3>C. Pembangunan pohon keputusan terpadu dengan survei</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan cabang survei permintaan ($c_s = 15$ juta) sebelum keputusan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung peluang marginal laporan survei dan peluang posteriornya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reliabilitas survei: $P(+ \mid \text{Tinggi}) = 0,80$, $P(- \mid \text{Rendah}) = 0,75$</li>
    <li>Prior dari 18A: $P(T) = 0,55$, $P(R) = 0,45$</li>
    <li>Integrasi pohon <code>Beli Survei</code> di simpul akar $D_0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peluang gabungan: $P(T,+) = 0,55(0,80)=0,44$; $P(R,+) = 0,45(0,25)=0,1125$; $P(T,-) = 0,55(0,20)=0,11$; $P(R,-) = 0,45(0,75)=0,3375$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan per kolom untuk memperoleh $P(+)$ dan $P(-)$, lalu gunakan rasio untuk menghitung peluang posterior.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Marginal: $P(+) = 0,44 + 0,1125 = 0,5525$; $P(-) = 0,11 + 0,3375 = 0,4475$ (jumlah $= 1,0000$). Posterior <code>+</code>: $P(T\mid +) = 0,44/0,5525 \approx 0,7964$; $P(R\mid +) \approx 0,2036$. Posterior <code>-</code>: $P(T\mid -) = 0,11/0,4475 \approx 0,2458$; $P(R\mid -) \approx 0,7542$. Latihan: cek kewarasan <em>Bayes factor</em> untuk cabang <code>+</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Memfokuskan pada satu kali survei sebelum konstruksi; tidak memasukkan survei kedua.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik Bab 10 langsung pada kasus puncak. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Clemen &amp; Reilly (2014), Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas angka posterior terlalu dini menjadi $0,80$ dan $0,20$ sehingga memunculkan bias pada evaluasi <em>rollback</em>.</p>
  </details>
  <details>
  <summary><h3>D. Penelusuran balik penuh dan strategi kontingensi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan seluruh cabang pohon tanpa survei dan dengan survei secara berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pemenang di $D_0$ serta merumuskan aturan keputusan jika–maka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi <code>Tanpa Survei</code>: Kecil (pakai angka 18B: $179,09$ saat Tinggi, $55$ saat Rendah) vs Besar ($240$ / $-90$)</li>
    <li>Evaluasi <code>Dengan Survei</code>: hitung EMV Besar &amp; Kecil di cabang <code>+</code> dan <code>-</code></li>
    <li>Penentuan strategi akhir optimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan angka eksak 18B &amp; 18C untuk menghitung seluruh EMV cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan cabang <code>Tanpa Survei</code> lebih dahulu untuk $\text{EMV}^*$, lalu cabang <code>Dengan Survei</code> (bruto lalu kurangi $c_s = 15$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa survei: $\text{EMV}(\text{Besar}) = 0,55(240)+0,45(-90) = 132-40,5 = 91,50$; $\text{EMV}(\text{Kecil}) = 0,55(179,09)+0,45(55) = 98,50+24,75 = 123,25$ (menang). Dengan survei cabang <code>+</code>: $\text{EMV}(\text{Besar}\mid +) = 0,7964(240)+0,2036(-90) \approx 172,81$; $\text{EMV}(\text{Kecil}\mid +) = 0,7964(179,09)+0,2036(55) \approx 153,82$ (pilih Besar). Cabang <code>-</code>: $\text{EMV}(\text{Besar}\mid -) \approx -8,89$; $\text{EMV}(\text{Kecil}\mid -) \approx 85,50$ (pilih Kecil). Bruto survei $= 0,5525(172,81)+0,4475(85,50) \approx 95,48+38,26 = 133,74$. Bersih ($-15$) $= 118,74 &lt; 123,25$. <strong>Pemenang: <code>Bertahap Kecil Tanpa Survei</code> ($123,25$ juta)!</strong> Latihan: tulis kalimat strategi kontingensi JIKA–MAKA.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka akhir dibulatkan ke dua desimal juta rupiah.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak integrasi Bab 4, 5, 6, 9, 10, dan 11. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Clemen &amp; Reilly (2014), Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih <code>Beli Survei</code> karena nilai bruto ($133,74$) mengalahkan <code>Tanpa Survei</code> ($123,25$) tanpa mengurangi biaya $15$ juta.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi EVPI, EVSI, dan efisiensi riset kasus</h3></summary>
  <p><strong>Catatan:</strong> Mengukur nilai informasi secara utuh agar alasan penolakan survei terjelaskan jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung plafon informasi sempurna, nilai sampel, ENGS, serta efisiensi survei.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan $\text{EVwPI}$ dan $\text{EVPI}$ dari payoff 18B</li>
    <li>Perhitungan $\text{EVSI} = 133,74 - 123,25$ dan $\text{ENGS}$</li>
    <li>Interpretasi negosiasi tarif maksimum survei</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{EVwPI} = 0,55(240) + 0,45(55) = 132 + 24,75 = 156,75$; $\text{EVPI} = 156,75 - 123,25 = 33,50$ juta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga metrik: <code>EVPI</code>, <code>EVSI</code>, dan <code>Biaya Survei</code> untuk rekomendasi negosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>$\text{EVSI} = 133,74 - 123,25 = 10,49$ juta; efisiensi $\eta = (10,49/33,50)\times 100\% \approx 31,3\%$. Karena tarif Rp15 juta $&gt; 10,49$ juta, maka $\text{ENGS} = -4,51$ juta. Survei baru layak dibeli jika vendor menurunkan tarif di bawah <strong>Rp10,49 juta</strong>. Latihan: hitung ulang $\text{ENGS}$ bila tarif berhasil dinegosiasikan menjadi Rp8 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup negosiasi pembagian risiko biaya riset.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali seluruh metrik Bab 8–9 pada kasus puncak. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Clemen &amp; Reilly (2014), Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan EVPI ($33,50$) sebagai alasan bahwa survei seharga Rp15 juta seharusnya dibeli.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan audit model dan batasan implementasi</h3></summary>
  <p><strong>Catatan:</strong> Melakukan pengecekan akhir lima titik audit sebelum menutup Blueprint dan rekomendasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan kelengkapan audit, sensitivitas akhir, dan batasan praktis implementasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit 5 titik (normalisasi, pengapit, MECE, biaya tunggal, peluang strategi = 1)</li>
    <li>Ringkasan profil risiko opsi pemenang (rugi terburuk = $+55$, bebas rugi)</li>
    <li>Batasan asumsi: tingkat diskonto, kapasitas tetap, tanpa reaksi pesaing</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi pengapit akhir: $0 \le \text{EVSI} (10,49) \le \text{EVPI} (33,50)$; $\text{EMV}_{\text{bersih survei}} (118,74) = \text{EMV}^* (123,25) + \text{ENGS} (-4,51)$ (cocok).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup kajian kasus dengan satu tabel ringkas 4 baris (<code>Opsi | EMV | Rugi Terburuk | Status</code>) beserta daftar 3 asumsi utama yang perlu dipantau saat proyek berjalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Opsi pemenang <code>Bertahap Kecil Tanpa Survei</code> memiliki EMV $+123,25$ juta dan skenario terburuk tetap memberi laba bersih $+55,00$ juta (peluang rugi $0\%$). Tidak ada alasan rasional membeli survei seharga Rp15 juta atau menanggung risiko $-90$ juta dari pabrik besar langsung. Latihan: susun satu paragraf penutup berisi kondisi pasar spesifik yang akan memicu peninjauan ulang keputusan di bulan ke-6.</p>
  <h4>Batas Cakupan</h4>
  <p>Menandai berakhirnya cakupan Buku 38; topik strategi kompetitif dua pemain dilanjutkan di Buku 39 dan Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 38 dan menghubungkan kembali ke peta cabang Analisis Keputusan dan Permainan. <strong>Sumber:</strong> Hillier &amp; Lieberman (2021), Bab 16; Clemen &amp; Reilly (2014), Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan hasil model sebagai kepastian mutlak tanpa mencantumkan asumsi tingkat diskonto dan stabilitas harga bahan baku.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
<li>Berger, J. O. (1985). <em>Statistical Decision Theory and Bayesian Analysis</em> (2nd ed.). Springer-Verlag. ISBN 978-1-4419-3074-3; DOI: 10.1007/978-1-4757-4286-2.</li>
<li>Clemen, R. T., &amp; Reilly, T. (2014). <em>Making Hard Decisions with DecisionTools</em> (3rd ed.). Cengage Learning. ISBN 978-0-538-79757-3.</li>
<li>Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed.). McGraw-Hill Education. ISBN 978-1-259-87299-0.</li>
<li>Howard, R. A. (1966). Information Value Theory. <em>IEEE Transactions on Systems Science and Cybernetics</em>, 2(1), 22–26. DOI: 10.1109/TSSC.1966.300074.</li>
<li>Raiffa, H. (1968). <em>Decision Analysis: Introductory Lectures on Choices Under Uncertainty</em>. Addison-Wesley. ISBN 978-0-201-06290-8.</li>
<li>Raiffa, H., &amp; Schlaifer, R. (1961; repr. 2000). <em>Applied Statistical Decision Theory</em>. Harvard University Press / Wiley Classics Library. ISBN 978-0-471-38349-9.</li>
<li>Winston, W. L. (2004). <em>Operations Research: Applications and Algorithms</em> (4th ed.). Cengage Learning. ISBN 0-534-42362-0.</li>
</ol>
