<h1>Kerangka Keputusan dan Kriteria Risiko</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Buku 37 membahas kerangka keputusan dan kriteria risiko di bawah ketidakpastian: matriks hasil (<em>payoff</em>), dominasi alternatif, kriteria tanpa peluang (maksimin, maksimaks, Hurwicz, minimaks penyesalan, Laplace), kriteria berpeluang (EMV, EOL, EVPI), kepekaan terhadap peluang, pengantar fungsi utilitas serta ekuivalen kepastian (CE), dan sintesis alur kerja keputusan. Pembahasan posterior Bayes secara lengkap menjadi milik cabang Statistika (Buku 28–32), pohon keputusan bertahap dan nilai informasi sampel (EVSI) menjadi milik Buku 38, sedangkan teori permainan strategis menjadi milik buku lanjutan pada rumpun yang sama.</p>

<ol>
  <li>Bab 1: Gagasan keputusan dalam ketakpastian</li>
  <li>Bab 2: Unsur tabel keputusan</li>
  <li>Bab 3: Aturan maksimin</li>
  <li>Bab 4: Aturan maksimaks</li>
  <li>Bab 5: Aturan Hurwicz</li>
  <li>Bab 6: Aturan penyesalan minimaks</li>
  <li>Bab 7: Aturan Laplace</li>
  <li>Bab 8: Membandingkan kelima aturan</li>
  <li>Bab 9: Peluang keadaan dan nilai harapan</li>
  <li>Bab 10: Keputusan dengan peluang</li>
  <li>Bab 11: Sikap terhadap risiko</li>
  <li>Bab 12: Nilai setara pasti</li>
  <li>Bab 13: Tabel keputusan lengkap</li>
  <li>Bab 14: Kesalahan umum analisis keputusan</li>
  <li>Bab 15: Latihan aturan tanpa peluang</li>
  <li>Bab 16: Latihan aturan dengan peluang</li>
  <li>Bab 17: Soal cerita memilih pemasok</li>
  <li>Bab 18: Kajian kasus pembukaan gerai baru</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan keputusan dalam ketakpastian</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka buku Kerangka Keputusan dan Kriteria Risiko (Bidang Matematika, cabang Matematika Terapan, rumpun 06. Analisis Keputusan dan Permainan). Bab ini meletakkan fondasi pembedaan alternatif kendali, keadaan alami tak pasti, verifikasi kelengkapan tabel awal, dan peta pemilihan kriteria sebelum memasuki perhitungan aturan pada bab-bab berikutnya.</p>

  <details>
  <summary><h3>A. Anatomi pilihan, kendala waktu, dan keadaan tak pasti</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perbedaan tegas antara keputusan yang sepenuhnya berada di bawah kendali pengambil keputusan dan faktor lingkungan eksternal yang tidak dapat dipaksakan hasilnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan variabel kendali ($A$) dari keadaan alami ($S$) dalam masalah produksi, logistik, dan investasi.</li>
    <li>Mengidentifikasi tiga lingkungan keputusan: kepastian ($p_j=1$), risiko ($p_j$ diketahui), dan ketidakpastian murni ($p_j$ tidak diketahui).</li>
    <li>Menilai relevansi horizon waktu terhadap kejelasan himpunan skenario masa depan.</li>
    <li>Merumuskan batasan keputusan tunggal satu tahap yang menjadi fokus Buku 37.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan alternatif tindakan dilambangkan $\mathcal{A}=\{a_1, a_2, \dots, a_m\}$, sedangkan himpunan keadaan alami yang saling lepas dan tuntas (<em>mutually exclusive and collectively exhaustive</em>, MECE) dilambangkan $\mathcal{S}=\{s_1, s_2, \dots, s_n\}$. Setiap pasangan $(a_i, s_j)$ memetakan satu nilai hasil bayaran (<em>payoff</em>) $v_{ij}\in\mathbb{R}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemetaan awal: (1) tulis tujuan tunggal terukur (laba, biaya, atau waktu), (2) daftar semua tindakan layak $a_i$, (3) daftar skenario eksternal $s_j$ yang tidak dipengaruhi tindakan, (4) pastikan $\mathcal{S}$ memenuhi syarat saling lepas dan tuntas, lalu (5) tentukan apakah distribusi peluang $P(s_j)$ tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Usaha katering menentukan jumlah paket harian: alternatif $\mathcal{A}=\{100, 150, 200\}$ paket; keadaan $\mathcal{S}=\{\text{permintaan rendah}, \text{sedang}, \text{tinggi}\}$. Cuaca hujan yang menurunkan tamu termasuk $s_j$, bukan $a_i$.</li>
    <li>Latihan klasifikasi: tentukan lingkungan keputusan untuk (i) memilih rute tol saat tarif tetap, (ii) melempar dadu adil dengan taruhan Rp50.000, dan (iii) meluncurkan produk baru tanpa data survei pasar sama sekali.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membangun pembeda struktural alternatif, keadaan, dan tiga kelas lingkungan keputusan. Tidak mencakup pembaruan peluang bersyarat Bayes (milik Statistika Buku 28–32) ataupun diagram cabang bertahap (Buku 38).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik masuk utama seluruh buku; notasi $\mathcal{A}, \mathcal{S}, v_{ij}$ akan dipakai ulang di Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling sering adalah memasukkan tindakan pesaing atau cuaca ke dalam daftar alternatif $a_i$, atau menganggap keputusan terbaik selalu menghasilkan dampak tertinggi di semua skenario (mengacaukan kualitas keputusan dengan kualitas hasil).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>B. Membuka cabang skenario dari masalah nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan narasi masalah operasional menjadi kerangka bercabang awal agar semua kombinasi tindakan dan peristiwa eksternal terlihat utuh tanpa ada satu pun skenario penting yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah kalimat bersyarat seperti &ldquo;jika musim kemarau berkepanjangan&rdquo; menjadi label keadaan $s_j$ yang operasional.</li>
    <li>Membatasi jumlah alternatif agar hanya memuat opsi yang benar-benar berbeda secara ekonomis dan layak dilaksanakan.</li>
    <li>Menghindari penggabungan dua peristiwa independen menjadi satu label keadaan kabur.</li>
    <li>Mengonversi cabang awal tersebut menjadi format matriks baris-kolom untuk analisis kriteria.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tahap perumusan masalah satu tahap, simpul keputusan (<em>decision node</em>) merepresentasikan pilihan $a_i\in\mathcal{A}$, sedangkan simpul kejadian (<em>chance node</em>) merepresentasikan terwujudnya $s_j\in\mathcal{S}$ setelah $a_i$ dijalankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $m$ alternatif dan $n$ keadaan, jumlah lintasan hasil tunggal adalah $m\times n$. Bila terdapat dua faktor eksternal bebas dengan $n_1$ dan $n_2$ taraf, ruang keadaan gabungan berjumlah $n=n_1\times n_2$ pasangan skenario $(e_1, e_2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pabrik keramik memilih kapasitas tungku kecil ($a_1$) atau besar ($a_2$). Faktor eksternal: harga gas (normal, naik) dan permintaan ekspor (lesu, kuat). Total keadaan gabungan adalah $2\times 2 = 4$, sehingga matriks memiliki $2\times 4 = 8$ sel bayaran.</li>
    <li>Latihan perumusan: susun $n_1\times n_2$ keadaan gabungan untuk keputusan menanam padi varietas tahan banjir vs. varietas unggul dengan faktor curah hujan (normal, ekstrem) dan harga gabah (turun, stabil, naik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggambaran cabang di sini sebatas inventarisasi kombinasi satu tahap; perhitungan <em>rollback</em> pohon keputusan multi-tahap beserta nilai informasi sampel (EVSI) dibahas di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan mentah untuk matriks formal pada Bab 2 dan contoh perbandingan aturan di Bab 3–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan faktor yang dapat dikendalikan dari yang tidak terkendali menghasilkan cabang tidak realistis, misalnya &ldquo;memilih permintaan tinggi&rdquo; sebagai keputusan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>C. Memverifikasi kelengkapan dan mutu hasil awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah daftar alternatif, keadaan, dan satuan hasil bayaran sudah konsisten, bebas tumpang tindih, dan bebas bias informasi sebelum kriteria apa pun diterapkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek syarat MECE pada himpunan $\mathcal{S}$ agar tidak ada celah skenario ekstrem.</li>
    <li>Memastikan tidak ada duplikasi satuan antara laba bersih, pendapatan kotor, dan arus kas.</li>
    <li>Menghapus biaya tertanam (<em>sunk cost</em>) dari perhitungan sel $v_{ij}$.</li>
    <li>Memastikan seluruh alternatif dibandingkan pada periode waktu yang sama persis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tertanam $C_{\text{sunk}}$ adalah pengeluaran masa lalu yang nilainya konstan untuk seluruh $a_i\in\mathcal{A}$ sehingga memenuhi $v'_{ij}=v_{ij}-C_{\text{sunk}}$, tidak mengubah peringkat keputusan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 4 langkah: (1) uji $\bigcup s_j = \Omega$ dan $s_j\cap s_k = \emptyset$, (2) uji keseragaman satuan (misalnya seluruh sel dalam juta Rp per tahun), (3) uji ketiadaan <em>sunk cost</em>, (4) uji kesetaraan horizon evaluasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika riset awal seharga Rp25 juta sudah dibayar sebelum rapat direksi, memasukkan $-25$ hanya pada alternatif &ldquo;buka pabrik&rdquo; tetapi tidak pada &ldquo;tunda&rdquo; akan membiaskan pilihan. Hapus $-25$ dari kedua baris.</li>
    <li>Latihan audit: temukan dua cacat dalam matriks yang mencantumkan baris &ldquo;ekspansi tahun ke-1&rdquo; dalam pendapatan kotor dan baris &ldquo;sewa gudang 3 tahun&rdquo; dalam laba bersih.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada audit mutu rumusan satu tahap; analisis sensitivitas lanjutan atas nilai peluang dilakukan setelah Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi benteng pertama sebelum membandingkan sel secara matematis pada Bab 2C dan mendeteksi kesalahan struktural di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur laba akuntansi dengan pendapatan kotor atau mempertahankan <em>sunk cost</em> di salah satu baris akan membuat aturan maksimin dan EMV memilih opsi yang keliru.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Menarik simpulan awal yang bebas jebakan retrospeksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keputusan baik (<em>good decision</em>) dari hasil baik (<em>good outcome</em>) agar pengambil keputusan mengevaluasi proses analitis secara adil dan rasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan bias retrospeksi (<em>hindsight bias</em>) saat menilai keputusan setelah keadaan $s_j$ terwujud.</li>
    <li>Menyusun format kalimat rekomendasi keputusan yang menyertakan syarat asumsi dan batas risiko.</li>
    <li>Memisahkan kriteria pemilihan matematis dari preferensi subyektif pemangku kepentingan.</li>
    <li>Mendokumentasikan alternatif cadangan (<em>fallback</em>) bila skenario terburuk mulai tampak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas keputusan dinilai <em>ex ante</em> berdasarkan informasi yang tersedia sebelum $s_j$ teramati, sedangkan kualitas hasil dinilai <em>ex post</em> berdasarkan nilai aktual $v_{ij^*}$ sesudah $s_j^*$ terjadi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format simpulan 3 kalimat baku: (1) pilihan terbaik menurut aturan $K$, (2) rentang hasil terburuk hingga terbaik bagi pilihan tersebut, dan (3) kondisi skenario/parameter yang dapat membalik peringkat keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Menolak membeli asuransi kebakaran untuk gudang beton lalu gudang tetap aman bukan bukti bahwa menolak asuransi selalu keputusan terbaik; evaluasi harus membandingkan ekspektasi kerugian terhadap premi.</li>
    <li>Latihan penulisan: tulis simpulan 3 kalimat untuk pilihan &ldquo;beli generator cadangan&rdquo; bila biaya beli Rp40 juta dan potensi kerugian padam listrik mencapai Rp300 juta.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi kinerja portofolio multi-periode atau ukuran Sharpe (milik Matematika Keuangan).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan standar narasi kesimpulan yang akan dipakai ulang di Bab 3D, 4D, 5D, 6D, 7D, 17D, dan 18D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan analis ketika kejadian berpeluang 5% benar-benar terjadi membuat organisasi menghindari keputusan rasional dan beralih ke tebak-tebakan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpandu menyusun matriks keputusan perdana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan mengonversi dua paragraf studi kasus operasional sederhana menjadi tabel keputusan bersih yang siap diolah dengan berbagai kriteria risiko.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengekstrak angka biaya tetap, biaya variabel, dan harga jual dari teks narasi.</li>
    <li>Menghitung sel hasil bersih $v_{ij}$ untuk setiap pasangan $(a_i, s_j)$.</li>
    <li>Memastikan tanda positif (laba) dan negatif (rugi) konsisten di seluruh tabel.</li>
    <li>Menambahkan keterangan satuan dan horizon waktu langsung di judul tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk masalah stok barang dagang: jika stok $Q$ unit, permintaan $D$ unit, harga jual $p$, dan biaya beli $c$ (tanpa nilai sisa), maka laba adalah $v(Q, D) = p\cdot\min(Q, D) - c\cdot Q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengisian matriks $3\times 3$: (1) hitung $\min(Q_i, D_j)$ pada tiap sel, (2) kalikan dengan $p$, (3) kurangi biaya pengadaan $c Q_i$, (4) periksa ulang batas diagonal ketika $Q_i = D_j$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Penjual roti membeli dengan $c=\text{Rp}6.000$/buah dan menjual dengan $p=\text{Rp}10.000$/buah. Untuk $Q, D\in\{10, 20, 30\}$ (dalam ribu Rp): jika $Q=20, D=10$, laba $10(10)-6(20) = -20$; jika $Q=20, D=20$, laba $10(20)-6(20) = 80$; jika $Q=20, D=30$, laba $10(20)-6(20) = 80$.</li>
    <li>Latihan mandiri: tambahkan nilai sisa $s=\text{Rp}2.000$ untuk roti tak terjual sehingga rumus menjadi $p\min(Q,D) + s\max(Q-D,0) - cQ$, lalu hitung ulang kesembilan selnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyusunan tabel <em>newsvendor</em> diskret 3 titik; optimasi inventori kontinu EOQ/ROP berada di rumpun 05 (Buku 29–36).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani kerangka konseptual Bab 1 dengan formalisasi unsur tabel keputusan pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung pendapatan dari seluruh permintaan $D_j$ padahal stok tersedia $Q_i &lt; D_j$ merupakan kekeliruan hitung paling umum pada soal stok barang.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>F. Uji kesesuaian kriteria sebelum perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah suatu situasi nyata layak dianalisis memakai aturan ketidakpastian murni, kriteria berbasis peluang, atau cukup diselesaikan dengan optimasi deterministik biasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi kapan tidak ada cukup bukti historis untuk menetapkan $P(s_j)$ secara sah.</li>
    <li>Membedakan keputusan berulang (frekuensi tinggi) dari keputusan tunggal (<em>one-shot</em>).</li>
    <li>Menentukan kapan nilai moneter langsung memadai versus saat utilitas risiko diperlukan.</li>
    <li>Menyusun alasan tertulis pemilihan kelompok aturan yang tepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kelayakan kriteria menguji dua sumbu biner: (1) ketersediaan peluang objektif/subjektif terkalibrasi, dan (2) besaran dampak relatif terhadap total kekayaan pengambil keputusan $W_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan seleksi cepat: (a) peluang tidak ada $\Rightarrow$ gunakan Bab 3–7; (b) peluang ada dan dampak kecil terhadap $W_0$ $\Rightarrow$ gunakan EMV/EOL (Bab 9–10); (c) peluang ada dan dampak besar terhadap $W_0$ $\Rightarrow$ gunakan utilitas dan CE (Bab 11–12).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Perusahaan rintisan dengan kas Rp200 juta menghadapi taruhan proyek bernilai $\pm\text{Rp}180$ juta: meskipun peluang 50/50 diketahui, dampak sangat besar relatif terhadap $W_0$ sehingga netralitas risiko EMV tidak memadai.</li>
    <li>Latihan seleksi: tentukan kelompok kriteria paling pantas untuk (i) memilih premi asuransi pabrik tunggal bernilai 80% aset dan (ii) menaksir stok mingguan kedai kopi yang berulang 52 kali setahun.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik elisitasi peluang subjektif yang mendalam (dibahas lebih rinci di buku teori keputusan lanjutan / Statistika).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 sekaligus memberi peta navigasi langsung ke Bab 3–7, Bab 9–10, dan Bab 11–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan angka peluang karangan pribadi tanpa dasar data agar bisa menghitung EMV hanya menyamarkan ketidakpastian murni dengan presisi palsu.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 2: Unsur tabel keputusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan komponen inti sebuah matriks keputusan: alternatif yang saling terpisah, partisi keadaan alami yang MECE, perhitungan sel hasil bayaran, serta eliminasi alternatif terdominasi. Ketelitian pada bab ini mencegah bias struktural saat memasuki Bab 3–12.</p>

  <details>
  <summary><h3>A. Merumuskan himpunan alternatif yang saling terpisah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun baris matriks keputusan agar setiap alternatif tindakan bersifat saling eksklusif, layak secara sumber daya, dan bebas redundansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjamin opsi &ldquo;tidak bertindak&rdquo; (<em>status quo</em>) ikut diuji bila secara operasional dimungkinkan.</li>
    <li>Menghapus alternatif yang melanggar anggaran, regulasi, atau kapasitas sebelum masuk ke tabel.</li>
    <li>Membedakan alternatif dasar dari alternatif kombinasi (<em>bundling</em>).</li>
    <li>Menyusun label baris yang ringkas, terukur, dan tidak ambigu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan alternatif layak $\mathcal{A}=\{a_1, \dots, a_m\}$ memenuhi syarat saling eksklusif: tepat satu tindakan $a_i$ dipilih dan dijalankan pada satu periode keputusan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyaringan kelayakan: untuk setiap kandidat $a$, uji $g_k(a)\le b_k$ (anggaran, kapasitas, hukum). Jika satu saja kendala dilanggar, keluarkan $a$ dari matriks keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika dana investasi maksimum Rp500 juta, maka proyek pembangunan gedung senilai Rp800 juta bukan alternatif layak kecuali digabungkan dengan opsi kemitraan pendanaan yang jelas biayanya.</li>
    <li>Latihan: dari lima ide lokasi gudang, saring opsi yang melanggar syarat jarak maksimum 15 km dari pelabuhan dan sisakan himpunan $\mathcal{A}$ yang sah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penyelesaian masalah alokasi kontinu dengan banyak kendala linear merupakan wilayah Program Linear (Buku 15–22), bukan tabel keputusan diskret.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi notasi $\mathcal{A}$ dari Bab 1A dan menjadi syarat kolom kiri matriks pada Bab 13A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan opsi <em>status quo</em> sering membuat manajemen merasa wajib memilih satu proyek berisiko padahal menunda investasi menghasilkan nilai lebih baik.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>B. Merancang keadaan alami yang tuntas dan tak bertumpang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun kolom skenario eksternal ($s_1, \dots, s_n$) dengan batas interval kuantitatif yang rapat agar tidak ada hasil lapangan yang jatuh di antara dua kategori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti label kualitatif kabur (&ldquo;pasar bagus&rdquo;) dengan interval numerik tegas (misalnya pertumbuhan $&gt;5\%$).</li>
    <li>Menentukan titik wakil (<em>representative midpoint</em>) ketika keadaan kontinu didiskretisasi.</li>
    <li>Memeriksa kelengkapan gabungan interval dari batas bawah hingga batas atas.</li>
    <li>Menjaga agar jumlah keadaan tetap ringkas namun cukup mewakili sebaran risiko.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partisi ruang skenario $\Omega$ menjadi $\{s_1,\dots,s_n\}$ sah apabila $s_j\cap s_k = \emptyset$ untuk semua $j\ne k$ dan $\bigcup_{j=1}^n s_j = \Omega$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diskretisasi baku 3 titik dari variabel kontinu permintaan $D$: $s_1$ (rendah: $D &lt; Q_1$), $s_2$ (sedang: $Q_1 \le D \le Q_2$), dan $s_3$ (tinggi: $D &gt; Q_2$), sehingga batas tidak saling tumpang.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pertumbuhan penjualan ritel dibagi menjadi: $s_1$ (kontraksi: $g &lt; 0\%$), $s_2$ (stagnan: $0\% \le g \le 4\%$), dan $s_3$ (ekspansi: $g &gt; 4\%$). Angka tepat $4{,}0\%$ masuk ke $s_2$, tidak ambigu.</li>
    <li>Latihan: perbaiki partisi cacat $\{g \le 5\%,\; 5\% \le g \le 10\%,\; g &gt; 12\%\}$ agar memenuhi syarat saling lepas dan tuntas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Estimasi sebaran peluang kontinu dari data sampel berada pada ranah Statistika (Buku 28–32).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan struktur kolom matriks yang dipakai oleh seluruh aturan di Bab 3–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Celah seperti melompati rentang $10\%$–$12\%$ atau tumpang tindih pada titik $5\%$ membuat pencocokan data aktual dan jumlah peluang $\sum p_j = 1$ gagal.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Mengonstruksi sel hasil bayaran dan uji dominansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai moneter atau biaya pada setiap sel $v_{ij}$ secara seragam serta memangkas alternatif yang didominasi secara mutlak sebelum menjalankan aturan keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan arah orientasi matriks: tabel laba (<em>payoff</em>, semakin besar semakin baik) atau tabel biaya (<em>cost</em>, semakin kecil semakin baik).</li>
    <li>Menerapkan prinsip dominansi ketat dan dominansi lemah antarbaris.</li>
    <li>Memeriksa konsekuensi pemangkasan baris terdominasi terhadap hasil semua aturan keputusan.</li>
    <li>Mengonversi tabel biaya menjadi tabel negatif keuntungan bila diperlukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel keuntungan, alternatif $a_p$ <em>mendominasi lemah</em> $a_q$ jika $v_{pj}\ge v_{qj}$ untuk seluruh $j\in\{1,\dots,n\}$ dan terdapat minimal satu $k$ dengan $v_{pk}&gt;v_{qk}$. Jika $v_{pj}&gt;v_{qj}$ untuk semua $j$, disebut <em>dominansi ketat</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dominansi berpasangan: bandingkan baris $i$ dan $k$ kolom demi kolom. Jika semua selisih $v_{ij}-v_{kj}\ge 0$ dan tidak semuanya nol, coret baris $k$ karena tidak akan pernah rasional dipilih oleh kriteria maksimisasi standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Bandingkan tiga paket iklan (juta Rp) pada keadaan lesu/normal/ramai: $a_1=[10, 20, 40]$, $a_2=[5, 18, 35]$, $a_3=[15, 25, 30]$. Karena $a_1$ lebih besar di ketiga kolom daripada $a_2$ ($10&gt;5, 20&gt;18, 40&gt;35$), $a_2$ terdominasi ketat dan dihapus.</li>
    <li>Latihan: periksa apakah $a_1$ dan $a_3$ saling mendominasi. Tidak! Pada keadaan ramai $40&gt;30$, tetapi pada lesu $10&lt;15$ dan normal $20&lt;25$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dominansi stokastik (CDF) untuk distribusi kontinu tingkat lanjut berada di luar ruang lingkup matriks diskret Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Mengurangi ukuran matriks secara sah sebelum menerapkan maksimin (Bab 3), maksimaks (Bab 4), Hurwicz (Bab 5), Savage (Bab 6), dan Laplace (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Pada tabel biaya, arah ketidaksamaan berbalik ($c_{pj}\le c_{qj}$); mengaplikasikan aturan &ldquo;nilai lebih besar mendominasi&rdquo; pada matriks biaya menyebabkan penghapusan alternatif paling hemat.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Studi matriks penyewaan mesin pengemasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan seluruh unsur Bab 2A–2C pada satu kasus menyeluruh untuk menghitung sel keuntungan bersih dan mengeliminasi alternatif yang terdominasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tiga opsi kapasitas sewa mesin dengan biaya tetap berbeda.</li>
    <li>Menghitung kontribusi margin di bawah tiga skenario permintaan pasar.</li>
    <li>Menyajikan tabel hasil bayaran lengkap dalam format HTML yang rapi.</li>
    <li>Melakukan uji dominansi penuh pada ketiga baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laba operasi tahunan: $v_{ij} = (p - c_v)\cdot\min(Q_i, D_j) - F_i$, dengan $p$ harga jual, $c_v$ biaya variabel per unit, $Q_i$ kapasitas mesin, $D_j$ permintaan, dan $F_i$ sewa tetap tahunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan margin kontribusi $p-c_v = \text{Rp}20.000$/unit, $D\in\{1.000, 2.000, 3.000\}$ unit, serta opsi: Kecil ($Q=1.000, F=\text{Rp}10\text{ juta}$), Sedang ($Q=2.000, F=\text{Rp}25\text{ juta}$), dan Besar ($Q=3.000, F=\text{Rp}45\text{ juta}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Kecil: $20(1)-10=10$ juta pada semua keadaan $\Rightarrow [10, 10, 10]$. Sedang: $[20(1)-25, 20(2)-25, 20(2)-25] = [-5, 15, 15]$. Besar: $[20(1)-45, 20(2)-45, 20(3)-45] = [-25, -5, 15]$.</li>
    <li>Uji dominansi: perhatikan Besar vs. Sedang. Pada $D=1.000$: $-25&lt;-5$; pada $D=2.000$: $-5&lt;15$; pada $D=3.000$: $15=15$. Maka <strong>Besar terdominasi lemah oleh Sedang</strong> dan dapat dicoret!</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus dibatasi pada sewa satu tahun tanpa opsi pembaruan kapasitas di pertengahan tahun (pohon keputusan Buku 38).</p>

  <h4>Keterkaitan</h4>
  <p>Tabel bersih hasil studi ini ($[10,10,10]$ vs. $[-5,15,15]$) menjadi bukti nyata betapa dominansi memangkas pekerjaan sebelum evaluasi aturan.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan batas kapasitas $\min(Q_i, D_j)$ pada opsi Kecil saat permintaan $3.000$ unit akan memberi hasil palsu $20(3)-10=50$ juta yang secara fisik mustahil.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Audit tanda, skala, dan kelayakan matriks final</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kesiapan matriks keputusan sebelum diumpankan ke seluruh aturan optimasi ketidakpastian maupun nilai harapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek konsistensi tanda rugi ($-$) dan untung ($+$) untuk matriks laba.</li>
    <li>Mengecek bahwa seluruh nilai berada dalam satuan moneter yang seragam (misalnya juta Rp).</li>
    <li>Mengonfirmasi bahwa setiap baris terdominasi telah diberi alasan eliminasi yang jelas.</li>
    <li>Mencatat apakah ada potensi nilai ekuivalen (seri) antarkolom.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi linear positif $v'_{ij}=a\cdot v_{ij}+b$ dengan $a&gt;0$ mempertahankan urutan peringkat pada seluruh lima aturan ketidakpastian dan EMV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: (1) pastikan tidak ada sel kosong, (2) bandingkan nilai minimum dan maksimum tiap baris untuk kewajaran bisnis, (3) pastikan konversi biaya ke laba memakai $v_{ij}=-c_{ij}$ bila menggunakan rumus maksimisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Mengubah satuan dari Rupiah ke juta Rupiah ($a=10^{-6}, b=0$) mempermudah bacaan matriks tanpa mengubah alternatif pemenang pada maksimin, maksimaks, Hurwicz, Savage, maupun Laplace.</li>
    <li>Latihan verifikasi: konversikan tabel biaya pengangkutan $c=[[40, 60], [50, 45]]$ (juta Rp) menjadi tabel laba negatif dan periksa apakah peringkat opsi terbaik berubah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan penyesuaian inflasi antar-tahun (<em>NPV</em>) karena semua kasus Buku 37 berada dalam satu horizon ekuivalen.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan menyiapkan matriks terverifikasi untuk seluruh aturan pada Bab 3 hingga Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan matriks laba dengan $-1$ tetapi lupa mengubah arah pilihan dari maksimum ke minimum akan membalik seluruh rekomendasi menjadi pilihan terburuk.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

</details>


<details>
<summary><h2>Bab 3: Aturan maksimin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas aturan maksimin Wald sebagai tolok ukur keputusan paling konservatif di bawah ketidakpastian murni. Melalui matriks investasi dan biaya logistik, pembaca berlatih mencari lantai hasil terbaik, memecahkan seri dengan leximin, dan mencatat biaya peluang yang dikorbankan.</p>

  <details>
  <summary><h3>A. Prinsip maksimin Wald: memaksimalkan lantai hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami logika konservatif di balik aturan maksimin (Wald) yang memilih alternatif dengan hasil terburuk paling baik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan interpretasi pesimistis penuh terhadap alam ($s_j$ selalu menghasilkan skenario terburuk bagi pemilih).</li>
    <li>Menuliskan rumus formal maksimin untuk matriks keuntungan dan versi minimaks untuk matriks biaya.</li>
    <li>Mengidentifikasi konteks bisnis yang wajar memakai aturan ini (dana darurat, keselamatan struktur, kepatuhan hukum).</li>
    <li>Mencatat batas sifat terlalu defensif ketika selisih potensi keuntungan sangat besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel keuntungan $v_{ij}$, skor maksimin (Wald) alternatif $a_i$ adalah $M_i = \min_{j} v_{ij}$, dan keputusan optimal adalah $a^* = \arg\max_{i} M_i$. Untuk tabel biaya $c_{ij}$, gunakan minimaks biaya: $a^* = \arg\min_{i} \max_{j} c_{ij}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 3 langkah: (1) cari nilai terkecil di tiap baris $i$, (2) catat sebagai kolom &ldquo;Minimum Baris&rdquo;, (3) pilih baris dengan nilai maksimum di kolom tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika pilihan A menjamin minimal Rp50 juta di semua kondisi dan pilihan B bisa merugi Rp5 juta meskipun berpotensi untung Rp400 juta, maksimin memilih A karena lantai $50 &gt; -5$.</li>
    <li>Latihan konsep: jelaskan mengapa aturan maksimin ekuivalen dengan keputusan di bawah asumsi seorang lawan cerdas ingin merugikan kita semaksimal mungkin (<em>zero-sum game</em>).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi campuran <em>maximin</em> dua pemain dalam teori permainan (dibahas pada Buku 39–40).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur pesimistis ($lpha=0$) yang kelak dipadukan dengan maksimaks (Bab 4) di dalam aturan Hurwicz (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling umum adalah mencari maksimum per kolom alih-alih minimum per baris, atau memakai maksimin pada tabel biaya tanpa membalik tanda.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Penerapan maksimin pada alokasi dana investasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur tiga langkah maksimin secara penuh pada matriks tiga instrumen investasi di bawah tiga kondisi ekonomi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel keuntungan tahunan dalam juta Rp untuk modal Rp300 juta.</li>
    <li>Menghitung nilai minimum setiap baris dan menandai skenario terburuknya.</li>
    <li>Menentukan pilihan pemenang maksimin secara eksplisit.</li>
    <li>Membandingkan potensi yang dikorbankan saat skenario ekspansi terjadi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor baris yang dievaluasi: $M_i = \min(v_{i,1}, v_{i,2}, v_{i,3})$ untuk $i=1,2,3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks bayaran (juta Rp) untuk Resesi, Stabil, Ekspansi:
Obligasi Negara $[18, 22, 24]\Rightarrow\min=18$; Reksa Dana Campuran $[-10, 35, 65]\Rightarrow\min=-10$; Saham Pertumbuhan $[-45, 25, 110]\Rightarrow\min=-45$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Langkah perbandingan lantai hasil: $\max(18, -10, -45) = 18$. Pemenang maksimin adalah <strong>Obligasi Negara</strong> dengan lantai hasil <strong>18 juta Rp</strong>.</li>
    <li>Latihan variasi: jika subsidi darurat mengurangi kerugian Saham Pertumbuhan saat Resesi dari $-45$ menjadi $+20$ juta Rp, hitung ulang apakah pemenang maksimin berubah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus hanya menilai satu periode tahunan tanpa <em>rebalancing</em> portofolio atau perhitungan variansi Markowitz.</p>

  <h4>Keterkaitan</h4>
  <p>Matriks investasi yang sama akan diuji ulang menggunakan maksimaks (Bab 4), Hurwicz (Bab 5), Savage (Bab 6), dan Laplace (Bab 7) agar pembaca melihat perbedaan pilihan secara tajam.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca angka $110$ juta pada kolom Ekspansi lalu ragu meninggalkan lantai aman sering terjadi bila pengambil keputusan mencampur aturan di tengah perhitungan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Menguji kepekaan maksimin dan penanganan nilai seri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah keputusan maksimin peka terhadap perubahan kecil pada sel terburuk dan cara menangani dua alternatif yang memiliki lantai identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari ambang perubahan pada sel minimum yang dapat menggeser pemenang.</li>
    <li>Menerapkan aturan pemecah seri sekunder (misalnya nilai rata-rata atau maksimum baris tertinggi).</li>
    <li>Menguji pengaruh penambahan keadaan baru yang lebih ekstrem.</li>
    <li>Mengecek kestabilan urutan bila tabel diuji sebagai masalah biaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua alternatif $a_p$ dan $a_q$ seri di bawah maksimin bila $\min_j v_{pj} = \min_j v_{qj} = M^*$. Pemecah seri <em>leximin</em> membandingkan nilai terkecil kedua di kedua baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji ambang sel terburuk pesaing $a_k$, selesaikan pertidaksamaan $\min_j v_{kj} + \Delta &gt; M^*$ agar $a_k$ menyalip pemenang $a^*$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada matriks Bab 3B, Reksa Dana Campuran memiliki lantai $-10$ sedangkan Obligasi Negara $18$. Diperlukan kenaikan lantai minimal $\Delta &gt; 18 - (-10) = 28$ juta Rp agar Reksa Dana menyalip Obligasi.</li>
    <li>Latihan <em>leximin</em>: antara $a_A=[5, 10, 50]$ dan $a_B=[5, 15, 30]$, keduanya memiliki lantai $5$. Berdasarkan <em>leximin</em>, nilai terkecil kedua $15 &gt; 10$, sehingga $a_B$ unggul.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengujian <em>leximin</em> terbatas pada matriks berhingga tanpa peluang.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kelemahan utama maksimin: aturan ini buta terhadap semua angka non-minimum di baris yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perubahan pada sel <em>terbaik</em> baris pemenang akan mengubah skor maksimin—padahal selama sel itu masih di atas lantai, skor maksimin tidak bergerak sama sekali.</p>

  <p><em>Rujukan subbab:</em> [S3] (Taha, 2017) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Merumuskan rekomendasi konservatif yang dapat dipertanggungjawabkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun justifikasi eksekutif untuk keputusan berbasis maksimin lengkap dengan batas keamanan dan biaya peluang maksimalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan pilihan maksimin dengan mandat menjaga kelangsungan usaha (<em>survival constraint</em>).</li>
    <li>Menyatakan secara jujur berapa selisih keuntungan yang tidak dikejar pada skenario optimistis.</li>
    <li>Menetapkan pemicu peninjauan ulang jika indikator makro membaik.</li>
    <li>Menyajikan perbandingan ringkas sebelum-sesudah penerapan aturan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya peluang maksimum terukur (<em>worst-case sacrifice</em>) pada alternatif maksimin $a^*$ saat skenario terbaik terwujud adalah $\max_j (\max_i v_{ij} - v_{a^*, j})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kasus Bab 3B, untuk Obligasi Negara ($[18, 22, 24]$), pengorbanan terbesar dibanding opsi terbaik di tiap kolom adalah: Resesi $18-18=0$, Stabil $35-22=13$, Ekspansi $110-24=86$ juta Rp.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Simpulan baku: &ldquo;Dengan kriteria maksimin untuk menjaga modal pokok dari kerugian, pilih Obligasi Negara (lantai Rp18 juta), dengan kesadaran potensi terlewat hingga Rp86 juta jika ekspansi terjadi.&rdquo;</li>
    <li>Latihan komunikasi: tulis satu paragraf alasan memilih kontrak harga tetap dibanding harga mengambang bagi pabrik roti dengan margin kas tipis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis penyesalan penuh (<em>minimax regret</em>) diperlakukan sebagai aturan tersendiri pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan konseptual ke aturan Savage (Bab 6) melalui gagasan biaya peluang yang dikorbankan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan angka kerugian peluang sebesar Rp86 juta dari pemangku kepentingan menimbulkan kejutan ketika pasar ternyata melonjak kuat.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>E. Dokumentasi lembar kerja maksimin dan minimaks biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun format lembar kerja ringkas yang mencatat orientasi tabel, minimum baris, dan keputusan final agar dapat diaudit ulang tanpa ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencatat orientasi (laba vs. biaya) secara eksplisit pada kepala lembar kerja.</li>
    <li>Menyediakan kolom bukti asal nilai ekstrem (nama keadaan $s_{j^*}$).</li>
    <li>Menambahkan baris cek ulang untuk memastikan tidak ada salah salin tanda minus.</li>
    <li>Mengarsipkan keputusan pada skenario biaya darurat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks biaya $c_{ij}$ (misalnya biaya penundaan logistik), fungsi objektif adalah $\min_i \max_j c_{ij}$, yang identik dengan $\max_i \min_j (-c_{ij})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format kolom baku lembar audit: <code>[Alternatif | s1 | s2 | s3 | Ekstrem Baris | Skenario Pemicu | Status]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh biaya sewa genset (juta Rp) pada pemadaman singkat/sedang/panjang: Kontrak A $[20, 35, 50]\Rightarrow\max=50$; Kontrak B $[10, 30, 80]\Rightarrow\max=80$. Karena minimaks biaya memilih $\min(50, 80)=50$, pilih <strong>Kontrak A</strong>.</li>
    <li>Latihan audit: ubah kedua baris di atas menjadi tabel laba negatif $[-20,-35,-50]$ dan $[-10,-30,-80]$, lalu buktikan maksimin kembali menunjuk Kontrak A.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Template lembar kerja dibuat manual berbasis tabel HTML/spreadsheet tanpa skrip makro.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi paket aturan konservatif Bab 3 sebelum berbalik ke kutub optimistis pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencatat nilai ekstrem tanpa menulis nama kolom skenario pemicunya menyulitkan manajemen memahami risiko spesifik yang harus dipantau.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 4: Aturan maksimaks</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kutub optimistis dari keputusan di bawah ketidakpastian murni: aturan maksimaks untuk keuntungan dan minimin untuk biaya. Pembaca membandingkan hasil terhadap maksimin Bab 3, menguji kerapuhan terhadap satu skenario ekstrem, dan menerapkan uji kelayakan risiko kehancuran.</p>

  <details>
  <summary><h3>A. Prinsip maksimaks: mengejar puncak hasil terbaik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami logika optimistis penuh di balik aturan maksimaks yang memilih alternatif dengan potensi imbal hasil tertinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan asumsi ekstrem bahwa keadaan paling menguntungkan bagi pilihan kita yang akan terjadi.</li>
    <li>Menuliskan rumus maksimaks untuk tabel keuntungan dan minimin untuk tabel biaya.</li>
    <li>Mengidentifikasi situasi yang mendorong orientasi agresif (eksplorasi pasar baru, riset terobosan terbatas).</li>
    <li>Menjelaskan alasan aturan ini sering dikritik karena mengabaikan risiko kebangkrutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks keuntungan $v_{ij}$, skor maksimaks alternatif $a_i$ adalah $X_i = \max_j v_{ij}$, dan keputusan optimal adalah $a^* = \arg\max_i X_i$. Untuk tabel biaya $c_{ij}$, padanannya adalah minimin: $a^* = \arg\min_i \min_j c_{ij}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 3 langkah: (1) temukan nilai terbesar di setiap baris $i$, (2) catat pada kolom &ldquo;Maksimum Baris&rdquo;, (3) pilih baris dengan nilai paling besar di kolom tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Dalam riset obat baru dengan kerugian kecil jika gagal tetapi pendapatan miliaran jika berhasil, maksimaks menyorot opsi berpotensi puncak—meskipun di praktik tetap perlu batas toleransi kerugian.</li>
    <li>Latihan: identifikasi apakah semboyan &ldquo;biaya termurah yang mungkin tercapai&rdquo; cocok dengan rumus minimin biaya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran <em>Value-at-Risk</em> atau distribusi ekor gemuk keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai kutub optimistis ($lpha=1$) yang menjadi pasangan maksimin ($lpha=0$) pada aturan Hurwicz (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pemenang maksimaks otomatis memiliki rata-rata atau nilai harapan tertinggi padahal bisa saja gagal besar pada hampir semua skenario lain.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Penerapan maksimaks pada matriks investasi Bab 3</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skor maksimaks pada matriks tiga instrumen investasi yang sama untuk memperlihatkan kontras ekstrem terhadap pilihan maksimin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menarik nilai puncak tiap baris tanpa memperhatikan kolom Resesi.</li>
    <li>Menentukan pemenang maksimaks dan besar potensi imbal hasilnya.</li>
    <li>Mengukur selisih risiko bawah (<em>downside gap</em>) dibanding pemenang maksimin.</li>
    <li>Membandingkan keduanya dalam satu tabel ringkasan dua kutub.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan matriks Bab 3B ($v_{ij}$ dalam juta Rp), kita menghitung $X_i = \max(v_{i,1}, v_{i,2}, v_{i,3})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Obligasi Negara $[18, 22, 24]\Rightarrow\max=24$; Reksa Dana Campuran $[-10, 35, 65]\Rightarrow\max=65$; Saham Pertumbuhan $[-45, 25, 110]\Rightarrow\max=110$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pemenang maksimaks adalah <strong>Saham Pertumbuhan</strong> dengan puncak <strong>110 juta Rp</strong> (naik Rp86 juta di atas puncak Obligasi Negara, tetapi menanggung risiko turun hingga $-45$ juta Rp saat Resesi).</li>
    <li>Latihan: hitung berapa jarak total antara puncak terbaik dan dasar terburuk (<em>range</em>) pada ketiga instrumen ($24-18=6$, $65-(-10)=75$, $110-(-45)=155$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan data hipotetis yang sama dengan Bab 3B agar perbandingan tetap adil dan bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan langsung untuk memahami mengapa pengambil keputusan moderat membutuhkan koefisien $lpha$ di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan angka kerugian terburuk $-45$ juta Rp saat memaparkan potensi $+110$ juta Rp kepada pemilik modal.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Menguji kerapuhan maksimaks terhadap satu skenario tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa aturan maksimaks sangat sensitif terhadap satu angka ekstrem (<em>outlier</em>) dan tidak peka pada semua kolom lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melihat perubahan peringkat ketika satu sel puncak dikoreksi ke bawah.</li>
    <li>Menjelaskan konsep <em>lottery ticket bias</em> dalam keputusan manajerial.</li>
    <li>Menguji dampak penambahan kondisi ekstrem negatif terhadap pilihan maksimaks.</li>
    <li>Merumuskan pemeriksaan kewajaran (<em>sanity check</em>) pada sel puncak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu sel $v_{ik}$ disebut <em>dominan penentu maksimaks</em> apabila menurunkan nilainya di bawah $\max_{r\ne i} X_r$ langsung membatalkan pilihan $a_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih penyangga puncak: $\delta = X^* - X_{(2)}$, dengan $X_{(2)}$ adalah nilai maksimum baris terbaik kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada matriks Bab 4B, penyangga Saham Pertumbuhan terhadap Reksa Dana Campuran adalah $\delta = 110 - 65 = 45$ juta Rp. Menurunkan sel Ekspansi Saham menjadi $60$ juta Rp langsung memindahkan kemenangan ke Reksa Dana.</li>
    <li>Latihan: pada contoh biaya minimin, hitung seberapa besar kenaikan satu sel termurah dapat membalik peringkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan <em>robust optimization</em> multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji sensitivitas Bab 3C sehingga kedua kutub ekstrem sama-sama dipetakan batas rapuhnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan estimasi pendapatan skenario terbaik yang tidak terverifikasi mendominasi keputusan tanpa pengujian batas bawah.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Menyusun simpulan keputusan agresif beserta syarat pengaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan narasi rekomendasi maksimaks yang bertanggung jawab dengan menetapkan batas kerugian (<em>stop-loss</em>) operasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan syarat kapasitas finansial untuk menanggung skenario terburuk.</li>
    <li>Membedakan optimisme terkelola dari perjudian tanpa pengaman.</li>
    <li>Menentukan indikator peringatan dini ketika skenario optimistis meleset.</li>
    <li>Menyusun kalimat kesimpulan yang transparan tentang rentang hasil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kelayakan eksekusi opsi maksimaks $a^*$ terhadap cadangan kas likuid $C_0$ mensyaratkan $\min_j v_{a^*, j} \ge -C_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Template rekomendasi 3 lapis: (1) pemenang maksimaks dan puncaknya, (2) skenario terburuk beserta kecukupan kas penyangga $C_0$, dan (3) batas waktu evaluasi ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Memilih Saham Pertumbuhan ($[-45, 25, 110]$) hanya layak bagi investor dengan cadangan likuid $C_0 &gt; 45$ juta Rp yang tidak perlu mencairkan modal saat resesi.</li>
    <li>Latihan: tulis satu kalimat pengaman kas jika sebuah startup ingin meluncurkan kampanye pemasaran agresif berisiko rugi Rp60 juta.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instrumen lindung nilai derivatif (opsi/futures berada di cabang Matematika Keuangan).</p>

  <h4>Keterkaitan</h4>
  <p>Menyeimbangkan simpulan defensif Bab 3D dan menyiapkan titik tengah moderat pada Bab 5D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa karena peluang resesi tidak diketahui maka kerugian $-45$ juta Rp boleh dianggap mustahil terjadi.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>E. Latihan membangun tabel dua kutub: maksimin versus maksimaks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan menghitung kedua aturan ekstrem berdampingan pada satu matriks keputusan baru untuk kasus kapasitas produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel bayaran $3\times 3$ untuk pilihan kontrak pabrik kecil, sedang, dan besar.</li>
    <li>Mengisi kolom Minimum Baris dan Maksimum Baris sekaligus.</li>
    <li>Menandai pemenang masing-masing aturan dan menjelaskan sebab perbedaannya.</li>
    <li>Menguji apakah salah satu alternatif tidak menang di kedua kutub.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alternatif tengah (<em>compromise option</em>) sering kali tidak menjadi pemenang di maksimin maupun maksimaks, tetapi unggul di aturan moderat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan matriks kontrak pabrik (juta Rp) untuk permintaan Rendah/Sedang/Tinggi: Kecil $[20, 25, 30]$, Sedang $[5, 40, 55]$, Besar $[-15, 30, 80]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Minimum baris: Kecil $20$, Sedang $5$, Besar $-15 \Rightarrow$ <strong>Maksimin memilih Kecil ($20$)</strong>.</li>
    <li>Maksimum baris: Kecil $30$, Sedang $55$, Besar $80 \Rightarrow$ <strong>Maksimaks memilih Besar ($80$)</strong>. Opsi Sedang tidak menang di kedua kutub, namun tetap penting untuk diuji dengan Hurwicz dan Laplace.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus dibatasi pada tiga skenario diskret tanpa biaya pembatalan kontrak bertahap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi data latihan berkesinambungan yang dapat langsung dipakai ulang pada Bab 5E dan Bab 7E.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus opsi tengah (<em>Sedang</em>) hanya karena kalah di maksimin dan maksimaks padahal baris itu <strong>tidak terdominasi</strong>!</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>F. Audit kelayakan penggunaan kriteria maksimaks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kapan kriteria maksimaks boleh diajukan sebagai rekomendasi utama dan kapan harus ditolak karena mengabaikan kelangsungan usaha.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji kriteria &ldquo;kehancuran total&rdquo; (<em>ruin test</em>) pada baris pemenang maksimaks.</li>
    <li>Menilai kesesuaian selera risiko pemilik keputusan dengan sifat optimistis penuh.</li>
    <li>Membandingkan maksimaks terhadap kriteria konservatif dan penyesalan.</li>
    <li>Mendokumentasikan alasan penerimaan atau penolakan maksimaks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji <em>ruin</em>: jika $v_{a^*, j} \le -W_{\text{kritis}}$ untuk suatu $j$, alternatif maksimaks berpotensi memicu kebangkrutan sehingga ditolak pada aturan kehati-hatian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 3 pertanyaan: (1) apakah kerugian terburuk dapat diserap? (2) apakah angka puncak berasal dari sumber tepercaya? (3) apakah alternatif berperingkat kedua jauh lebih aman dengan puncak hampir sama?</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika alternatif A memiliki $[-5, 30, 100]$ dan B memiliki $[-50, 20, 102]$, maksimaks memilih B hanya demi selisih puncak Rp2 juta sambil menambah risiko rugi Rp45 juta. Pemeriksaan ini wajib menolak rekomendasi naif tersebut.</li>
    <li>Latihan: putuskan apakah opsi Besar pada Bab 4E ($[-15, 30, 80]$) lolos uji <em>ruin</em> jika batas rugi maksimal perusahaan adalah Rp20 juta.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran utilitas formal atas sikap menyukai risiko ditunda ke Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan membuka jalan langsung ke aturan kompromi terbobot Hurwicz pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan besar kerugian selisih puncak tipis (contoh $102$ vs. $100$) sering memicu keputusan yang secara bisnis tidak masuk akal.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Aturan Hurwicz</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan aturan Hurwicz yang menjembatani maksimin dan maksimaks lewat koefisien optimisme $\alpha\in[0,1]$. Pembaca berlatih menyusun persamaan linear skor, memetakan titik potong interval optimalitas, dan mengenali kritik ketidakpekaan Hurwicz terhadap kolom tengah.</p>

  <details>
  <summary><h3>A. Menimbang optimisme dan pesimisme dengan koefisien Hurwicz</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformulasikan indeks Hurwicz ($\alpha$) sebagai kombinasi linear tertimbang antara hasil terbaik dan terburuk di tiap baris alternatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami arti parameter realisme $\alpha\in[0, 1]$ sebagai bobot optimisme.</li>
    <li>Membuktikan maksimin ($\alpha=0$) dan maksimaks ($\alpha=1$) sebagai kasus khusus Hurwicz.</li>
    <li>Menuliskan rumus Hurwicz yang benar untuk matriks keuntungan maupun matriks biaya.</li>
    <li>Membedakan bobot Hurwicz dari peluang matematis suatu keadaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks keuntungan $v_{ij}$ dan koefisien optimisme $\alpha\in[0,1]$, nilai Hurwicz adalah $H_i(\alpha) = \alpha\cdot\max_j v_{ij} + (1-\alpha)\cdot\min_j v_{ij}$. Untuk matriks biaya $c_{ij}$: $H_i^{\text{biaya}}(\alpha) = \alpha\cdot\min_j c_{ij} + (1-\alpha)\cdot\max_j c_{ij}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) tetapkan $\alpha$ sesuai sikap risiko, (2) ambil $\max_j v_{ij}$ dan $\min_j v_{ij}$ tiap baris, (3) hitung $H_i(\alpha)$, (4) pilih alternatif dengan $H_i(\alpha)$ tertinggi (atau terendah untuk biaya).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika $\alpha=0{,}4$, pengambil keputusan memberi bobot $40\%$ pada hasil terbaik dan $60\%$ pada hasil terburuk di setiap alternatif.</li>
    <li>Latihan verifikasi: substitusikan $\alpha=0$ dan $\alpha=1$ ke rumus $H_i^{\text{biaya}}(\alpha)$ dan buktikan hasilnya masing-masing adalah minimaks biaya dan minimin biaya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Parameter $\alpha$ adalah ukuran psikologis optimisme, bukan probabilitas $P(s_j)$ dan tidak membutuhkan syarat $\sum p_j=1$ atas banyak keadaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3 ($\alpha=0$) dan Bab 4 ($\alpha=1$) ke dalam satu garis parameter kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar koefisien sehingga $\alpha$ dikalikan nilai <em>terburuk</em> pada tabel keuntungan, atau tetap mengalikan $\alpha$ dengan nilai <em>terbesar</em> pada tabel biaya.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung indeks Hurwicz pada matriks investasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus Hurwicz pada matriks tiga instrumen investasi Bab 3B untuk dua tingkat optimisme berbeda ($\alpha=0{,}3$ dan $\alpha=0{,}6$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung $H_i(0{,}3)$ dan $H_i(0{,}6)$ dengan presisi desimal koma Indonesia.</li>
    <li>Mengamati bagaimana pemenang bergeser ketika sikap optimisme meningkat.</li>
    <li>Menyajikan persamaan garis $H_i(\alpha)$ sebagai fungsi linear dari $\alpha$.</li>
    <li>Memeriksa konsistensi hasil pada kedua kutub ($0$ dan $1$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan garis untuk masing-masing baris (juta Rp): Obligasi $H_1(\alpha)=24\alpha+18(1-\alpha)=18+6\alpha$; Reksa Dana $H_2(\alpha)=65\alpha-10(1-\alpha)=-10+75\alpha$; Saham $H_3(\alpha)=110\alpha-45(1-\alpha)=-45+155\alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $\alpha=0{,}3$: $H_1=19,80$, $H_2=12,50$, $H_3=1,50$. Pada $\alpha=0{,}6$: $H_1=21,60$, $H_2=35,00$, $H_3=48,00$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Dengan $\alpha=0{,}3$ (cenderung hati-hati), pemenang adalah <strong>Obligasi Negara</strong> (19,80 juta Rp). Dengan $\alpha=0{,}6$ (agak optimistis), pemenang bergeser ke <strong>Saham Pertumbuhan</strong> (48,00 juta Rp).</li>
    <li>Latihan: hitung nilai $H_i(0{,}5)$ untuk ketiga instrumen ($21{,}0$; $27{,}5$; $32{,}5$) dan periksa instrumen mana yang menang tepat di titik tengah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Semua garis bersifat satu dimensi terhadap $\alpha$; interaksi terhadap $P(s_j)$ masuk di Bab 9–10.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan secara konkret pergeseran pilihan dari Bab 3 ke Bab 4 saat $\alpha$ digerakkan dari $0$ ke $1$.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif pada $-10$ atau $-45$ saat menghitung $(1-\alpha)\min_j v_{ij}$ akan menggelembungkan skor alternatif berisiko tinggi.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Menemukan titik potong dan interval optimalitas alfa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ambang peralihan (<em>crossover point</em>) $\alpha^*$ tempat dua alternatif memiliki indeks Hurwicz sama persis sehingga seluruh interval $[0,1]$ terpetakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyelesaikan persamaan linear $H_p(\alpha)=H_q(\alpha)$ untuk mendapatkan titik potong $\alpha^*$.</li>
    <li>Memetakan rentang $\alpha$ di mana setiap alternatif unggul (amplop atas fungsi piecewise linear).</li>
    <li>Mengidentifikasi apakah ada alternatif yang tidak pernah optimal untuk nilai $\alpha$ mana pun.</li>
    <li>Menerjemahkan interval optimalitas menjadi panduan rapat manajemen.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong antara dua garis $H_p(\alpha)=m_p+k_p\alpha$ dan $H_q(\alpha)=m_q+k_q\alpha$ adalah $\alpha^* = \frac{m_q - m_p}{k_p - k_q}$ selama $k_p\ne k_q$ dan $\alpha^*\in[0,1]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) hitung semua titik potong berpasangan di $[0,1]$, (2) urutkan titik potong, (3) uji satu titik tengah tiap subinterval untuk menentukan pemenang amplop atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Untuk matriks Bab 5B: potong Obligasi vs. Reksa Dana: $18+6\alpha=-10+75\alpha\Rightarrow 69\alpha=28\Rightarrow\alpha^*\approx 0{,}4058$. Potong Reksa Dana vs. Saham: $-10+75\alpha=-45+155\alpha\Rightarrow 80\alpha=35\Rightarrow\alpha^*=0{,}4375$. Potong Obligasi vs. Saham: $18+6\alpha=-45+155\alpha\Rightarrow 149\alpha=63\Rightarrow\alpha^*\approx 0{,}4228$.</li>
    <li>Hasil pemetaan amplop atas: untuk $0\le\alpha&lt;0{,}4058$ menang Obligasi; untuk $0{,}4058&lt;\alpha&lt;0{,}4375$ menang Reksa Dana; untuk $0{,}4375&lt;\alpha\le 1$ menang Saham! Perhatikan sempitnya zona Reksa Dana ($0{,}0317$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis potong-lintang terbatas pada parameter tunggal $\alpha$ di ruang keputusan tanpa peluang.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi teknik grafik aljabar yang lebih informatif dibanding menebak satu nilai $\alpha$ saja.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung percaya bahwa opsi tengah pasti memiliki rentang $\alpha$ lebar; pada contoh ini rentang Reksa Dana hanya sekitar 3,2% dari sumbu $[0,1]$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Merumuskan simpulan berbasis rentang optimisme</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengomunikasikan hasil Hurwicz bukan hanya lewat satu angka tunggal, melainkan melalui ambang batas $\alpha^*$ agar pengambil keputusan dapat mencerminkan toleransinya sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyajikan tabel ambang $\alpha$ sebagai alat diskusi bagi dewan direksi.</li>
    <li>Menghindari manipulasi pemilihan $\alpha$ setelah melihat pemenang yang disukai (<em>post-hoc tuning</em>).</li>
    <li>Menyertakan perbandingan nilai terbaik dan terburuk di samping skor Hurwicz.</li>
    <li>Mengidentifikasi kelemahan Hurwicz saat dua baris memiliki ekstrem sama tetapi kolom tengah berbeda jauh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kritik klasik Hurwicz: dua alternatif $a_A=[0, 1, 100]$ dan $a_B=[0, 99, 100]$ menghasilkan skor $H_A(\alpha)=H_B(\alpha)=100\alpha$ yang identik untuk semua $\alpha$, meskipun $a_B$ jauh lebih unggul di skenario tengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah laporan: laporkan $\alpha$ yang dikunci <em>sebelum</em> menghitung, pemenang pada $\alpha$ tersebut, dan titik potong $\alpha^*$ terdekat menuju alternatif pesaing.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh pernyataan: &ldquo;Jika dewan menilai tingkat optimisme pasar berada di atas $0{,}44$, Saham Pertumbuhan unggul; di bawah $0{,}41$, Obligasi Negara unggul.&rdquo;</li>
    <li>Latihan kritis: jelaskan mengapa alternatif $[0, 99, 100]$ seharusnya lebih disukai daripada $[0, 1, 100]$ meski skor Hurwicz keduanya selalu sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kritik ketidakpekaan kolom tengah dijawab oleh Laplace (Bab 7) dan nilai harapan (Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan evaluatif menuju Bab 6 (Savage) dan Bab 7 (Laplace) yang memanfaatkan seluruh sel kolom tengah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah-ubah angka $\alpha$ sesudah perhitungan agar opsi favorit menang adalah bentuk rasionalisasi semu yang merusak integritas analisis.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Menguji konsistensi Hurwicz pada contoh kontrak pabrik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan metode titik potong Hurwicz pada tabel kontrak pabrik Bab 4E serta memeriksa validitas pemetaan interval untuk kasus biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan tiga persamaan linear $H_i(\alpha)$ untuk Kecil, Sedang, dan Besar.</li>
    <li>Mencari titik potong yang membagi $[0,1]$ menjadi tiga zona pemenang.</li>
    <li>Membandingkan apakah opsi Sedang muncul sebagai pemenang di zona tengah.</li>
    <li>Mengecek konsistensi pemetaan bila tabel diubah menjadi biaya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari Bab 4E: Kecil $[20, 25, 30]$, Sedang $[5, 40, 55]$, Besar $[-15, 30, 80]$. Garis Hurwicz: $H_K=20+10\alpha$, $H_S=5+50\alpha$, $H_B=-15+95\alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik potong: Kecil vs. Sedang: $20+10\alpha=5+50\alpha\Rightarrow 40\alpha=15\Rightarrow\alpha=0{,}375$. Sedang vs. Besar: $5+50\alpha=-15+95\alpha\Rightarrow 45\alpha=20\Rightarrow\alpha\approx 0{,}4444$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pemetaan final: $0\le\alpha&lt;0{,}375$ memilih <strong>Kecil</strong>; $0{,}375&lt;\alpha&lt;0{,}4444$ memilih <strong>Sedang</strong>; $0{,}4444&lt;\alpha\le 1$ memilih <strong>Besar</strong>.</li>
    <li>Latihan verifikasi: hitung skor ketiga opsi tepat di $\alpha=0{,}40$ ($H_K=24{,}0$, $H_S=25{,}0$, $H_B=23{,}0$) dan konfirmasi Sedang benar-benar unggul di zona tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Uji difokuskan pada sensitivitas satu dimensi terhadap $\alpha$; evaluasi penyesalan kolom penuh dibahas di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara langsung bahwa opsi tengah yang kalah di Bab 3 dan Bab 4 tetap dapat menjadi pemenang sah di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan $\alpha^*$ terlalu kasar (misalnya $0{,}375$ dan $0{,}444$ menjadi sama-sama $0{,}4$) dapat menghilangkan seluruh zona pemenang opsi tengah.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Aturan penyesalan minimaks</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas aturan penyesalan minimaks (Savage) yang meminimalkan biaya peluang maksimum akibat ketidaktepatan memilih saat suatu keadaan terjadi. Pembaca menyusun tabel penyesalan baik untuk laba maupun biaya, serta memahami fenomena ketidakbebasan alternatif tak relevan (IIA).</p>

  <details>
  <summary><h3>A. Menyusun matriks penyesalan (biaya peluang)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun tabel penyesalan Savage (<em>opportunity loss</em>) kolom demi kolom sebagai selisih terhadap keputusan terbaik yang mungkin diambil seandainya keadaan $s_j$ diketahui lebih dulu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami arti penyesalan $r_{ij}\ge 0$ sebagai harga yang dibayar karena tidak memilih opsi terbaik di skenario $s_j$.</li>
    <li>Menuliskan rumus penyesalan untuk tabel keuntungan dan tabel biaya.</li>
    <li>Membuktikan setiap kolom tabel penyesalan pasti memiliki minimal satu angka nol.</li>
    <li>Menjelaskan prinsip minimaks penyesalan: memilih alternatif dengan penyesalan maksimum terkecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel keuntungan $v_{ij}$, sel penyesalan didefinisikan $r_{ij} = (\max_{k} v_{kj}) - v_{ij} \ge 0$. Untuk tabel biaya $c_{ij}$, sel penyesalan adalah $r_{ij} = c_{ij} - (\min_{k} c_{kj}) \ge 0$. Skor Savage: $R_i = \max_j r_{ij}$, dan pemenang $a^* = \arg\min_i R_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) untuk tiap kolom $j$, cari nilai terbaik (terbesar untuk laba, terkecil untuk biaya), (2) hitung $r_{ij}$ tiap sel, (3) cari maksimum per baris $R_i$, (4) pilih baris dengan $R_i$ terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika saat pasar ramai opsi terbaik menghasilkan Rp100 juta dan pilihan kita hanya Rp70 juta, maka penyesalan kita adalah $100-70 = 30$ juta Rp. Nilai penyesalan tidak pernah negatif.</li>
    <li>Latihan tanda: jelaskan mengapa nilai terbaik di setiap kolom selalu memiliki penyesalan tepat $0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penyesalan di sini bersifat deterministik tanpa bobot peluang; nilai ekspektasi kehilangan peluang (EOL) dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sudut pandang kolom yang tidak diperhatikan oleh maksimin (Bab 3), maksimaks (Bab 4), dan Hurwicz (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung penyesalan terhadap maksimum <em>baris</em> alih-alih maksimum <em>kolom</em> adalah kekeliruan konsep paling fatal pada aturan Savage.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Penerapan Savage pada matriks investasi tiga instrumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan matriks penyesalan penuh dari kasus investasi Bab 3B dan menentukan pilihan dengan penyesalan terburuk terkecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi maksimum setiap kolom pada tabel keuntungan Bab 3B.</li>
    <li>Menyusun sembilan sel matriks penyesalan dan memverifikasi keberadaan nol di setiap kolom.</li>
    <li>Menghitung penyesalan maksimum tiap baris.</li>
    <li>Membandingkan pemenang Savage terhadap pemenang maksimin dan maksimaks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maksimum kolom (juta Rp) untuk Resesi, Stabil, Ekspansi: 18, 35, 110.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel penyesalan: Obligasi $[0, 13, 86]$; Reksa Dana Campuran $[28, 0, 45]$; Saham Pertumbuhan $[63, 10, 0]$. Penyesalan maksimum baris: Obligasi 86, Reksa Dana 45, Saham 63.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Karena $\min(86, 45, 63) = 45$, aturan minimaks penyesalan memilih <strong>Reksa Dana Campuran</strong> dengan penyesalan maksimum <strong>45 juta Rp</strong>.</li>
    <li>Lihat perbedaannya: maksimin memilih Obligasi, maksimaks memilih Saham, sedangkan Savage memilih opsi moderat <strong>Reksa Dana Campuran</strong> karena ia menghindari penyesalan ekstrem baik saat resesi ($63$) maupun saat ekspansi ($86$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan bobot peluang pada tiap kolom (pembobotan EOL muncul di Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti nyata bagaimana sudut pandang biaya peluang mengangkat opsi tengah yang sebelumnya terlewat oleh aturan ekstrem.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih angka <em>terbesar</em> di kolom &ldquo;Penyesalan Maksimum&rdquo; ($86$) akan memilih alternatif terburuk alih-alih terbaik ($45$).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Menguji paradoks ketidakbebasan alternatif tak relevan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa sifat unik aturan Savage: penambahan alternatif baru yang bahkan tidak terpilih ternyata dapat membalik pemenang lama (<em>IIA violation</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan konsep <em>independence of irrelevant alternatives</em> (IIA).</li>
    <li>Menunjukkan secara numerik bagaimana satu kolom maksimum baru mengubah seluruh angka penyesalan kolom tersebut.</li>
    <li>Menilai implikasi praktis saat melakukan saringan alternatif di awal rapat.</li>
    <li>Memeriksa bahwa baris terdominasi tetap tidak boleh menggeser pemenang Savage.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ditambah alternatif baru $a_{m+1}$ sehingga $\max_{k\le m+1} v_{kj} &gt; \max_{k\le m} v_{kj}$ untuk suatu kolom $j$, maka seluruh penyesalan $r_{ij}$ di kolom $j$ naik sebesar selisih tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kestabilan IIA: tambahkan alternatif hipotesis yang sangat tinggi di satu skenario lalu hitung ulang $R_i$ untuk melihat apakah urutan pemenang lama berbalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada matriks $2\times 2$: $a_1=[10, 10]$ dan $a_2=[0, 20]$ menghasilkan $R_1=10, R_2=10$ (seri). Jika ditambah $a_3=[0, 30]$, maksimum kolom kedua menjadi $30$, sehingga $R_1=20, R_2=10, R_3=10$—kini $a_1$ kalah jelas dari $a_2$!</li>
    <li>Latihan: jelaskan mengapa alternatif terdominasi tidak akan pernah menaikkan maksimum kolom mana pun sehingga aman dibuang di awal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis aksiomatik teori pilihan sosial Arrow berada di luar cakupan Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kesadaran teoretis mengapa pemenang Savage harus selalu diuji ulang jika ada opsi baru masuk ke daftar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bahwa menambah opsi gagal/kalah tidak mungkin mengubah perbandingan antara dua opsi lama.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Merumuskan simpulan minimaks penyesalan yang mudah dipahami</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis narasi rekomendasi Savage menggunakan bahasa biaya peluang nyata sehingga manajemen memahami risiko &ldquo;salah langkah relatif&rdquo;.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan selisih antara rugi akuntansi mutlak dan rugi peluang relatif.</li>
    <li>Menyatakan skenario pemicu penyesalan terbesar bagi opsi pemenang.</li>
    <li>Menyandingkan penyesalan pemenang terhadap penyesalan maksimum alternatif lain.</li>
    <li>Menetapkan syarat ketika bahasa penyesalan lebih relevan daripada lantai kas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan komparatif penghematan penyesalan: $\Delta R = R_{\text{pesaing}} - R^*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format 3 kalimat: (1) pilihan Savage dan batas penyesalan maksimum $R^*$, (2) keadaan yang memicu $R^*$, (3) berapa besar penyesalan ekstra jika memilih alternatif lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada kasus Bab 6B: &ldquo;Memilih Reksa Dana Campuran membatasi penyesalan maksimum sebesar Rp45 juta (terjadi saat ekspansi), memangkas penyesalan ekstrem hingga Rp41 juta dibanding Obligasi Negara ($86$ juta) dan Rp18 juta dibanding Saham ($63$ juta).&rdquo;</li>
    <li>Latihan komunikasi: terjemahkan penyesalan pada contoh kontrak pabrik Bab 4E ke dalam narasi singkat untuk direktur operasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran <em>loss aversion</em> psikologis Kahneman-Tversky secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan lintas-lima-aturan yang utuh di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penyesalan Rp45 juta dengan kerugian kas Rp45 juta—padahal pada saat ekspansi, Reksa Dana Campuran tetap menghasilkan <em>laba</em> Rp65 juta.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Lembar kerja Savage untuk matriks biaya dan pengadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempraktikkan pembangunan matriks penyesalan khusus untuk kasus biaya agar bebas kesalahan tanda saat mengurangkan biaya minimum kolom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun kasus biaya total pengadaan barang dalam tiga kondisi pasokan.</li>
    <li>Menggunakan rumus $r_{ij}=c_{ij}-\min_k c_{kj}$ secara konsisten.</li>
    <li>Memeriksa bahwa seluruh sel penyesalan bernilai tak negatif.</li>
    <li>Mencatat keputusan final dalam format lembar audit baku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks biaya $c_{ij}$: nilai terbaik kolom adalah $c_j^{\min}=\min_k c_{kj}$, sehingga sel penyesalan adalah $r_{ij}=c_{ij}-c_j^{\min}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan biaya sewa gudang (juta Rp) pada tiga kondisi permintaan (Rendah, Sedang, Tinggi): Kontrak Kecil $[40, 75, 120]$, Sedang $[60, 65, 95]$, Besar $[90, 80, 80]$. Minimum kolom: $40, 65, 80$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Tabel penyesalan: Kecil $[0, 10, 40]\Rightarrow R=40$; Sedang $[20, 0, 15]\Rightarrow R=20$; Besar $[50, 15, 0]\Rightarrow R=50$.</li>
    <li>Karena $\min(40, 20, 50)=20$, <strong>Kontrak Sedang</strong> menang dengan penyesalan biaya maksimum hanya Rp20 juta. Latihan: periksa apakah ada kolom tanpa angka nol.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada biaya satu periode tanpa diskon waktu atau penalti pembatalan kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian aturan non-probabilistik keempat sebelum aturan Laplace pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pengurangan terbalik ($\min_k c_{kj} - c_{ij}$) sehingga tabel penyesalan penuh dengan angka negatif.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 7: Aturan Laplace</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup rangkaian lima aturan tanpa peluang dengan membahas kriteria Laplace (sama mungkin). Pembaca mempelajari asas ketakcukupalasan, menguji kasus seri pada matriks investasi, membuktikan bahaya pemecahan ulang keadaan, dan membandingkan hasil terhadap aturan lain.</p>

  <details>
  <summary><h3>A. Asas ketakcukupalasan Laplace: semua keadaan sama mungkin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dasar filosofis aturan Laplace yang menetapkan bobot peluang seragam $1/n$ pada setiap keadaan ketika tidak ada bukti untuk membedakan kemungkinan antar-skenario.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan <em>principle of insufficient reason</em> yang mendasari pembobotan sama rata.</li>
    <li>Menuliskan rumus rata-rata aritmetika baris $L_i$ untuk matriks keuntungan dan biaya.</li>
    <li>Membandingkan keunggulan Laplace yang memakai seluruh kolom terhadap maksimin/maksimaks/Hurwicz.</li>
    <li>Mengenali kelemahan utama Laplace ketika cara pemecahan keadaan memengaruhi skor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $n$ keadaan alami saling lepas dan tuntas, aturan Laplace memberi peluang seragam $p_j = 1/n$ sehingga skor alternatif adalah $L_i = \frac{1}{n}\sum_{j=1}^n v_{ij}$. Untuk tabel keuntungan pilih $\max_i L_i$; untuk tabel biaya pilih $\min_i L_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 3 langkah: (1) pastikan jumlah keadaan $n$ sudah terpartisi adil, (2) hitung rata-rata tiap baris, (3) pilih baris dengan rata-rata tertinggi (laba) atau terendah (biaya).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Berbeda dari Hurwicz yang buta terhadap kolom tengah, untuk $[0, 99, 100]$ vs. $[0, 1, 100]$, Laplace langsung memberi skor $66{,}33$ vs. $33{,}67$ dan memilih alternatif pertama secara tegas.</li>
    <li>Latihan konsep: jelaskan mengapa Laplace bisa dianggap jembatan paling dekat antara ketidakpastian murni dan nilai harapan (EMV).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembenaran probabilitas objektif dan subjektif tak seragam dibahas mulai Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi aturan kelima sekaligus terakhir dalam kelompok ketidakpastian murni sebelum sintesis Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memecah satu skenario &ldquo;pasar lesu&rdquo; menjadi dua sub-skenario tanpa sadar (menjadikan bobot lesu efektif $2/4=50\%$) akan mendistorsi hasil Laplace secara diam-diam.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Penerapan Laplace pada matriks investasi tiga instrumen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata baris Laplace pada matriks investasi Bab 3B agar seluruh lima aturan diuji pada data yang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjumlahkan ketiga skenario (Resesi, Stabil, Ekspansi) tiap instrumen.</li>
    <li>Membagi masing-masing jumlah dengan $n=3$ secara presisi.</li>
    <li>Menentukan pemenang Laplace dan menyorot selisih skornya.</li>
    <li>Menilai sensitivitas hasil bila jumlah skenario dipecah tidak simetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan $L_i = (v_{i,1} + v_{i,2} + v_{i,3})/3$ untuk masing-masing baris (juta Rp).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Obligasi Negara: $(18+22+24)/3 = 64/3 \approx 21,33$; Reksa Dana Campuran: $(-10+35+65)/3 = 90/3 = 30,00$; Saham Pertumbuhan: $(-45+25+110)/3 = 90/3 = 30,00$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Terjadi <strong>seri tepat</strong> antara <strong>Reksa Dana Campuran</strong> (30,00 juta Rp) dan <strong>Saham Pertumbuhan</strong> (30,00 juta Rp), keduanya mengungguli Obligasi Negara (21,33 juta Rp).</li>
    <li>Pemecahan seri rasional: karena keduanya memiliki rata-rata sama $30{,}00$ juta Rp, pengambil keputusan yang menghindari risiko akan memilih Reksa Dana Campuran (rentang $-10$ hingga $65$ jauh lebih sempit daripada $-45$ hingga $110$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan korelasi atau variansi sebagai penalti formal (dibahas lewat utilitas di Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa Laplace dapat menghasilkan seri sehingga selalu memerlukan aturan pemecah seri berbasis risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan nilai negatif saat menjumlahkan baris ($-45+25+110=90$, bukan $180$) adalah kesalahan aritmetika yang paling sering terjadi.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Menguji kerentanan Laplace terhadap pembagian ulang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan secara numerik bagaimana pemecahan satu keadaan menjadi beberapa sub-skenario mengubah bobot implisit Laplace.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan efek splitting pada satu kolom skenario (misalnya memecah &ldquo;Ekspansi&rdquo; menjadi moderat dan kuat).</li>
    <li>Menghitung ulang rata-rata baris sesudah pemecahan kolom.</li>
    <li>Merumuskan aturan kehati-hatian agar partisi $\mathcal{S}$ setara secara informasi.</li>
    <li>Memeriksa apakah dua skenario identik sebaiknya digabung kembali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu keadaan $s_k$ dipecah menjadi $r$ sub-keadaan dengan bayaran serupa, maka bobot efektif $s_k$ melompat dari $1/n$ menjadi $r/(n+r-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kasus Bab 7B, pecah keadaan &ldquo;Resesi&rdquo; menjadi &ldquo;Resesi ringan&rdquo; dan &ldquo;Resesi berat&rdquo; (kini $n=4$): misalkan Obligasi $[16, 20, 22, 24]$, Reksa Dana $[-15, -5, 35, 65]$, Saham $[-60, -30, 25, 110]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Rata-rata baru ($n=4$): Obligasi $82/4 = 20{,}50$; Reksa Dana $80/4 = 20{,}00$; Saham $45/4 = 11{,}25$! Hanya dengan memecah kolom Resesi, <strong>Obligasi mendadak menang</strong> dan Saham jatuh ke posisi terakhir.</li>
    <li>Latihan: simpulkan prinsip &ldquo;kesetaraan semantik keadaan&rdquo; yang wajib diperiksa sebelum memakai aturan Laplace.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak masuk ke prior tak informatif Bayes kontinu (Jeffrey/entropi maksimum).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat partisi MECE (Bab 2B) dengan keabsahan aturan Laplace.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah banyak skenario buruk hanya karena lebih mudah membayangkan rincian krisis akan memberi bias pesimistis tersembunyi pada rata-rata Laplace.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Merumuskan simpulan Laplace yang transparan atas asumsi seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kalimat rekomendasi Laplace yang secara jujur menyebutkan ketergantungannya pada asumsi peluang sama rata dan pemecahan seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menuliskan skor rata-rata tiap alternatif berdampingan dengan rentang ekstremnya.</li>
    <li>Menjelaskan secara eksplisit bahwa bobot $1/n$ dipakai karena ketiadaan data historis.</li>
    <li>Menetapkan syarat penggantian ke EMV segera setelah data empiris tersedia.</li>
    <li>Mencatat kriteria sekunder yang dipakai bila terjadi seri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi keputusan Laplace terhadap ukuran sebaran (<em>range</em> $= \max_j v_{ij}-\min_j v_{ij}$) membantu memilih saat skor $L_i$ identik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format simpulan: (1) pemenang Laplace beserta nilai $L^*$, (2) aturan pemecah seri bila ada, (3) catatan bahwa hasil sah <em>hanya jika</em> seluruh $n$ keadaan dinilai setara kemungkinannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Simpulan Bab 7B: &ldquo;Dengan bobot sama mungkin $1/3$ per skenario, Reksa Dana Campuran dan Saham Pertumbuhan seri di Rp30,00 juta. Mempertimbangkan risiko lebih rendah (lantai $-10$ vs. $-45$ juta), Reksa Dana Campuran direkomendasikan.&rdquo;</li>
    <li>Latihan: tuliskan pernyataan serupa untuk kasus kontrak biaya gudang Bab 6E.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan portofolio risiko-return (variansi vs. ekspektasi) tidak diperluas ke model Markowitz.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar template simpulan yang akan dirangkum lintas-aturan di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan skor rata-rata Laplace sebagai &ldquo;keuntungan pasti yang akan diterima tahun depan&rdquo; padahal itu hanya rata-rata tak berbobot dari tiga skenario.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Latihan Laplace pada matriks kontrak pabrik dan tabel biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji keterampilan menghitung Laplace pada dua kasus berbeda: keuntungan kontrak pabrik (Bab 4E) dan biaya logistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung rata-rata baris untuk matriks kontrak pabrik Bab 4E.</li>
    <li>Menghitung rata-rata baris untuk tabel biaya dengan orientasi minimisasi.</li>
    <li>Membandingkan apakah pemenang Laplace sama dengan pemenang Hurwicz $\alpha=0{,}5$.</li>
    <li>Memverifikasi akurasi perhitungan tanpa kesalahan tanda.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kontrak pabrik Bab 4E: Kecil $[20, 25, 30]$, Sedang $[5, 40, 55]$, Besar $[-15, 30, 80]$ (juta Rp).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rata-rata Laplace ($n=3$): Kecil $=75/3 = 25{,}00$; Sedang $=100/3 \approx 33{,}33$; Besar $=95/3 \approx 31{,}67$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada matriks laba tersebut, <strong>Sedang</strong> menang mutlak di bawah Laplace ($33{,}33$ juta Rp), berbeda dari Hurwicz $\alpha=0{,}5$ yang memilih Besar ($32{,}50$ juta Rp vs. $30{,}00$ juta Rp untuk Sedang).</li>
    <li>Latihan biaya: hitung Laplace untuk biaya gudang Bab 6E — Kecil $[40,75,120]\Rightarrow 78{,}33$; Sedang $[60,65,95]\Rightarrow 73{,}33$; Besar $[90,80,80]\Rightarrow 83{,}33$. Pemenang minimisasi adalah <strong>Sedang</strong>.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Semua latihan bersifat satu tahap diskret dengan jumlah keadaan sama $n=3$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya variasi contoh matriks agar pembaca melihat langsung bagaimana Laplace dapat menyorot opsi tengah.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa pada tabel biaya pemenangnya adalah rata-rata <em>terkecil</em> ($73{,}33$), bukan terbesar ($83{,}33$).</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>F. Audit syarat keabsahan pemakaian aturan Laplace</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan asumsi ketakcukupalasan Laplace dapat dipertanggungjawabkan secara metodologis dan kapan harus dihindari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji simetri informasi antar-keadaan yang didefinisikan.</li>
    <li>Mengecek apakah ada informasi kualitatif kuat yang membuat suatu skenario jauh lebih mungkin.</li>
    <li>Membandingkan pemenang Laplace terhadap pemenang Savage dan maksimin.</li>
    <li>Mencatat alasan bila Laplace diganti dengan distribusi peluang subjektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Laplace sah dipakai apabila tidak ada bukti empiris ataupun struktur fisik yang menunjukkan $P(s_j) \ne P(s_k)$ untuk setiap pasangan $j, k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 3 butir: (1) seluruh keadaan setara secara tingkat rincian, (2) tidak ada pengetahuan dominan yang diabaikan, (3) tidak ada alternatif terdominasi tertinggal (tidak berpengaruh ke pemenang, tetapi memperbersih tabel).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Menilai peluang &ldquo;terjadi badai petir ekstrem&rdquo; dan &ldquo;cuaca cerah&rdquo; masing-masing $50\%$ dengan Laplace melanggar pengetahuan iklim umum—pada kasus itu gunakan data frekuensi historis untuk masuk ke EMV (Bab 9).</li>
    <li>Latihan audit: beri satu contoh situasi bisnis yang benar-benar layak memakai bobot sama mungkin dan satu contoh yang melanggar syarat tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik elisitasi peluang pakar (metode Delphi atau kuantil).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sekaligus mengakhiri seluruh kelompok lima aturan ketidakpastian murni.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Laplace sebagai jalan pintas malas hanya karena enggan mencari data frekuensi historis yang sebenarnya mudah diperoleh.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 8: Membandingkan kelima aturan</h2></summary>

<p><strong>Catatan:</strong> Bab sintesis ini menyandingkan maksimin, maksimaks, Hurwicz, Savage, dan Laplace secara serempak, menguji konsistensi aksiomatik masing-masing, serta memberikan protokol pra-komputasi untuk memutuskan saat aturan saling bertentangan.</p>

  <details>
  <summary><h3>A. Tabel pembanding serempak lima kriteria tanpa peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh hasil perhitungan Bab 3 hingga Bab 7 dalam satu matriks komparatif agar pembaca dapat melihat langsung mengapa kelima aturan dapat menghasilkan keputusan berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjajarkan skor maksimin, maksimaks, Hurwicz ($\alpha=0{,}3$ dan $0{,}6$), minimaks penyesalan, dan Laplace.</li>
    <li>Menyorot perbedaan asumsi sikap terhadap risiko dan pemakaian kolom data.</li>
    <li>Menyajikan hasil lengkap untuk kasus investasi dan kasus kontrak pabrik.</li>
    <li>Mengidentifikasi kapan beberapa aturan bersepakat (<em>robust winner</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsensus lintas-aturan terjadi ketika suatu alternatif memenangkan mayoritas atau seluruh kriteria di bawah ketidakpastian murni.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan pemenang pada matriks investasi Bab 3B–7B (Obligasi / Reksa Dana / Saham): Maksimin = Obligasi ($18$), Maksimaks = Saham ($110$), Hurwicz $0{,}3$ = Obligasi ($19{,}80$), Hurwicz $0{,}6$ = Saham ($48{,}00$), Savage = Reksa Dana ($45$), Laplace = Seri Reksa Dana &amp; Saham ($30{,}00$).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Tidak ada pemenang tunggal di kasus investasi karena tiga instrumen mewakili tiga profil risiko yang benar-benar bertolak belakang (konservatif, moderat, agresif).</li>
    <li>Latihan: susun tabel pembanding serupa untuk matriks kontrak pabrik Bab 4E (Maksimin: Kecil; Maksimaks: Besar; Hurwicz $0{,}4$: Sedang; Laplace: Sedang) dan hitung pemenang Savage-nya (Kecil $R=50$, Sedang $R=25$, Besar $R=35\Rightarrow$ <strong>Sedang</strong>!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan di sini masih tanpa bobot peluang; penyandingan dengan EMV/EOL dimulai di Bab 9–10.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, 4, 5, 6, dan 7 menjadi satu peta keputusan utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan pemenang lewat &ldquo;suara terbanyak&rdquo; tanpa memahami profil risiko perusahaan—misalnya memaksa memilih opsi agresif hanya karena menang di dua aturan optimistis.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa konsistensi sifat aksiomatik antar-aturan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kelima aturan terhadap tiga uji konsistensi baku: invariansi skala linear, ketahanan terhadap dominansi, dan independensi terhadap alternatif tak relevan (IIA).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji invariansi transformasi linear positif $v'_{ij}=a v_{ij}+b$ ($a&gt;0$) pada kelima aturan.</li>
    <li>Memastikan seluruh lima aturan konsisten dengan pemangkasan baris terdominasi ketat.</li>
    <li>Mencatat mana aturan yang rentan terhadap IIA (Savage) dan pemecahan kolom (Laplace).</li>
    <li>Merangkum tabel uji aksioma sebagai panduan pemilihan berbasis sifat matematis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji sifat matematis standar pada keputusan tanpa peluang: (1) Dominansi ketat, (2) Transformasi linear positif, (3) Pemecahan kolom ekuivalen, (4) IIA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan sifat: Maksimin, Maksimaks, dan Hurwicz lulus (1), (2), (4) tetapi mengabaikan kolom tengah; Savage lulus (1) dan (2) tetapi melanggar (4) IIA; Laplace lulus (1), (2), (4) tetapi melanggar (3) pemecahan kolom.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh pelanggaran khas: tidak ada satu pun aturan ketidakpastian murni yang lulus <em>semua</em> uji aksioma sekaligus—inilah alasan teoretis mengapa pemilih keputusan wajib mencocokkan aturan dengan konteks masalah.</li>
    <li>Latihan verifikasi: kalikan matriks Bab 3B dengan $2$ dan tambah $10$, lalu konfirmasi kelima pemenang tidak berubah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bukti teorema ketakmungkinan penuh (Milnor) hanya dirangkum secara intuitif, bukan dibuktikan aksiomatik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan temuan sifat Bab 3C, 4C, 5C, 6C, dan 7C ke dalam satu matriks evaluasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira terdapat satu aturan &ldquo;paling ilmiah&rdquo; yang selalu unggul dalam segala situasi tanpa pengorbanan aksiomatik.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>C. Menyusun kesimpulan sintesis saat aturan saling bertentangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan protokol praktis untuk memutuskan ketika maksimin, maksimaks, Hurwicz, Savage, dan Laplace menunjuk alternatif yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan pilihan akhir dengan tiga pertanyaan tata kelola: batas rugi (<em>survival</em>), mandat organisasi, dan biaya peluang.</li>
    <li>Memilih satu aturan utama <em>sebelum</em> menghitung untuk mencegah bias konfirmasi.</li>
    <li>Menggunakan aturan lain sebagai <em>uji stres</em> (<em>stress test</em>) terhadap pilihan utama.</li>
    <li>Mendokumentasikan alternatif pemenang kedua sebagai rencana kontingensi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol seleksi pra-komputasi: tetapkan pasangan <code>(Mandat, Aturan Utama)</code> terlebih dahulu, baru jalankan seluruh lima aturan sebagai pembanding transparansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan cepat: menjaga kelangsungan hidup/kepatuhan $\Rightarrow$ Maksimin; ekspansi riset terbatas dengan kas kuat $\Rightarrow$ Maksimaks; mandat seimbang berbasis toleransi $\Rightarrow$ Hurwicz; menghindari penyesalan relatif di pasar kompetitif $\Rightarrow$ Savage; semua skenario setara tanpa data $\Rightarrow$ Laplace.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada matriks kontrak pabrik Bab 8A, opsi <strong>Sedang</strong> menang di tiga aturan penting (Hurwicz zona tengah, Savage, dan Laplace) sehingga layak menjadi kandidat kompromi kuat selama batas rugi minimumnya ($+5$ juta Rp) diterima.</li>
    <li>Latihan: jelaskan aturan utama yang paling selaras untuk (i) memilih vendor server layanan darurat rumah sakit dan (ii) memilih produk unggulan toko daring saat tidak ada survei.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penentuan bobot peluang subjektif untuk memecah kebuntuan dimulai pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan pengambilan keputusan nyata dari seluruh kelompok Bab 3–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih aturan <em>setelah</em> melihat hasil perhitungan demi membenarkan intuisi awal (<em>rule shopping</em>) menghilangkan fungsi objektif analisis.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>D. Mencatat matriks perbandingan eksekutif dalam satu halaman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang lembar ringkasan eksekutif yang menampilkan matriks bayaran, hasil lima aturan, dan uji ketahanan dalam satu tampilan ringkas untuk rapat keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun struktur tabel satu halaman berisi bagian data, skor aturan, dan kesimpulan.</li>
    <li>Menambahkan catatan kaki asumsi satuan, horizon waktu, dan keterbatasan data.</li>
    <li>Memastikan pembaca non-teknis dapat memahami arti setiap kolom tanpa rumus rumit.</li>
    <li>Menyertakan kolom pemicu pengumpulan data lanjutan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lembar ringkasan eksekutif menyatukan lima skor aturan ($M_i, X_i, H_i(\alpha), R_i, L_i$) sebagai kolom di sebelah kanan matriks bayaran asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kolom baku: <code>[Alternatif | s1 | ... | sn | Min (Wald) | Max | Hurwicz | Max Regret | Laplace]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh baris ringkasan untuk Obligasi Negara: <code>[Obligasi | 18 | 22 | 24 | 18 | 24 | 19,8 | 86 | 21,33]</code> (dengan $\alpha=0{,}3$). Satu baris saja merangkum profil lantai, puncak, penyesalan, dan rata-rata.</li>
    <li>Latihan penyusunan: lengkapi baris serupa untuk Reksa Dana Campuran dan Saham Pertumbuhan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan dasbor visual interaktif berbasis perangkat lunak BI.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan format tabel yang kelak diperluas dengan kolom EMV, EOL, dan utilitas pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan skor mentah tanpa memberi label arah (&ldquo;tertinggi menang&rdquo; vs. &ldquo;terendah menang&rdquo; pada Savage) membuat eksekutif salah membaca tabel.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Audit akhir kelayakan sebelum beralih ke analisis probabilistik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan analisis tanpa peluang sudah cukup untuk memutuskan dan kapan organisasi wajib menginvestasikan waktu mengumpulkan estimasi peluang $P(s_j)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengidentifikasi tanda perlunya beralih ke Bab 9 (perbedaan hasil antar-aturan sangat tajam dan dampak finansial besar).</li>
    <li>Menilai apakah data historis internal atau publik tersedia untuk menaksir $P(s_j)$.</li>
    <li>Membedakan keputusan berisiko rendah yang cukup selesai di Bab 8 dari keputusan bernilai tinggi.</li>
    <li>Merumuskan rencana pengumpulan data sederhana untuk Bab 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikator kebutuhan peluang: bila rentang pemenang antar-aturan memiliki selisih hasil besar dan tidak ada konsensus, estimasi $P(s_j)$ menjadi bernilai strategis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa transisi: (1) apakah tersedia data historis minimal untuk membedakan skenario? (2) apakah biaya pengumpulan data jauh lebih kecil daripada risiko salah pilih? Jika keduanya &ldquo;ya&rdquo;, lanjutkan ke Bab 9.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada kasus investasi Bab 8A, selisih lantai antara Obligasi ($+18$) dan Saham ($-45$) sebesar Rp63 juta, sementara selisih puncaknya Rp86 juta—ketidaksepakatan aturan begitu lebar sehingga estimasi peluang makroekonomi sangat dibutuhkan.</li>
    <li>Latihan refleksi: sebutkan satu kasus di mana mengumpulkan data peluang tidak sepadan dengan biayanya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan nilai ekonomi maksimal informasi sempurna (EVPI) secara formal dibahas pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bagian I buku (Keputusan Tanpa Peluang) dan membuka Bagian II (Keputusan Berbasis Peluang).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada aturan tanpa peluang ketika data historis frekuensi penjualan bertahun-tahun sebenarnya sudah tersimpan di arsip perusahaan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 9: Peluang keadaan dan nilai harapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membawa analisis dari ketidakpastian murni ke lingkungan risiko berbasis peluang. Pembaca belajar menghitung nilai harapan moneter (EMV), mengecek kewajaran distribusi peluang, mengukur simpangan baku sebagai indikator risiko, dan mendokumentasikan sumber peluang secara transparan.</p>

  <details>
  <summary><h3>A. Peluang keadaan dan perhitungan nilai harapan (EMV)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan distribusi peluang $P(s_j)$ atas keadaan alami serta menghitung <em>Expected Monetary Value</em> (EMV) pada matriks investasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan aksioma peluang terpenuhi: $p_j\ge 0$ dan $\sum_{j=1}^n p_j = 1$.</li>
    <li>Membedakan sumber peluang objektif (frekuensi historis) dari subjektif (penilaian ahli terkalibrasi).</li>
    <li>Menghitung EMV untuk setiap alternatif pada matriks investasi Bab 3B dengan $P=[0{,}2;\; 0{,}5;\; 0{,}3]$.</li>
    <li>Memahami arti EMV sebagai rata-rata jangka panjang jika keputusan diulang banyak kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan peluang keadaan $p_j = P(s_j)$ yang memenuhi $p_j\ge 0$ dan $\sum_{j=1}^n p_j = 1$, nilai harapan moneter alternatif $a_i$ adalah $\text{EMV}(a_i) = \sum_{j=1}^n p_j \cdot v_{ij}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $P=[0{,}2;\; 0{,}5;\; 0{,}3]$ (juta Rp): Obligasi $=0{,}2(18)+0{,}5(22)+0{,}3(24)=21,80$; Reksa Dana $=0{,}2(-10)+0{,}5(35)+0{,}3(65)=35,00$; Saham $=0{,}2(-45)+0{,}5(25)+0{,}3(110)=36,50$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Nilai harapan tertinggi adalah <strong>Saham Pertumbuhan</strong> dengan $\text{EMV}=36,50$ juta Rp, tipis di atas Saham Pertumbuhan (36,50 juta Rp) dan jauh di atas Obligasi (21,80 juta Rp).</li>
    <li>Latihan verifikasi: periksa apakah jumlah peluang $0{,}2+0{,}5+0{,}3=1{,}00$ dan hitung ulang EMV bila peluang berubah menjadi $P=[0{,}1;\; 0{,}3;\; 0{,}6]$ (Obligasi $22{,}8$, Reksa Dana $48{,}5$, Saham $69{,}0$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembaruan peluang menggunakan teorema Bayes berdasarkan hasil survei baru berada di cabang Statistika (Buku 28–32) dan pohon keputusan (Buku 38).</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi aturan Laplace (Bab 7) dari bobot seragam $1/n$ menjadi bobot umum $p_j$.</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan paling fatal adalah menghitung EMV saat $\sum p_j \ne 1$, atau mengharapkan hasil aktual satu kali lemparan tepat sama dengan nilai EMV.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran distribusi peluang dan variansi hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah distribusi peluang yang dimasukkan masuk akal dan mengukur sebaran risiko di sekitar EMV memakai simpangan baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek bias optimisme berlebihan saat menaksir peluang skenario baik.</li>
    <li>Menghitung variansi $\sigma_i^2$ dan simpangan baku $\sigma_i$ sebagai indikator sebaran hasil.</li>
    <li>Membandingkan dua alternatif yang memiliki EMV hampir sama tetapi sebaran jauh berbeda.</li>
    <li>Memahami keterbatasan EMV yang buta terhadap sebaran (<em>variance-blind</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variansi hasil alternatif $a_i$ adalah $\sigma_i^2 = \sum_{j=1}^n p_j (v_{ij} - \text{EMV}_i)^2$, dengan simpangan baku $\sigma_i = \sqrt{\sigma_i^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Bab 9A, $\text{EMV}$ Reksa Dana $=35{,}00$ dan Saham $=36{,}50$ (hanya terpaut $1{,}50$ juta Rp). Mari hitung simpangan baku keduanya untuk melihat risiko tersembunyinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Reksa Dana: $\sigma^2 = 0{,}2(-45)^2+0{,}5(0)^2+0{,}3(30)^2 = 405+0+270 = 675 \Rightarrow \sigma \approx 25{,}98$ juta Rp. Saham: $\sigma^2 = 0{,}2(-81{,}5)^2+0{,}5(-11{,}5)^2+0{,}3(73{,}5)^2 = 1.328{,}45+66{,}125+1.620{,}675 = 3.015{,}25 \Rightarrow \sigma \approx 54{,}91$ juta Rp!</li>
    <li>Hanya demi tambahan EMV $1{,}50$ juta Rp, Saham memiliki simpangan baku lebih dari <strong>dua kali lipat</strong> Reksa Dana. Inilah pemeriksaan wajib sebelum mempercayai EMV secara membabi buta.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis <em>mean-variance</em> lanjutan untuk kombinasi aset kontinu milik cabang Matematika Keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi landasan kuantitatif mengapa Bab 11–12 memperkenalkan sikap terhadap risiko dan nilai setara pasti.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih Saham hanya karena $36{,}50 &gt; 35{,}00$ tanpa memeriksa lonjakan risiko dari $\sigma=25{,}98$ menjadi $\sigma=54{,}91$ juta Rp.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Menarik simpulan berbasis nilai harapan dan profil risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan kalimat kesimpulan EMV yang jelas dengan menyertakan informasi variansi/simpangan baku dan kondisi keberlakuan (netralitas risiko).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyatakan pilihan EMV beserta angka ekspektasi dan selisihnya terhadap runner-up.</li>
    <li>Mencantumkan syarat bahwa keputusan mengasumsikan netralitas risiko atau pengulangan tinggi.</li>
    <li>Menyarankan pengecekan ulang lewat fungsi utilitas bila selisih EMV tipis namun risiko tinggi.</li>
    <li>Menyajikan distribusi hasil terburuk hingga terbaik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interpretasi EMV sah apabila total dampak $v_{ij}$ relatif kecil dibandingkan kekayaan bersih pengambil keputusan $W_0$ (misalnya $|v_{ij}| \ll W_0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Template 3 kalimat: (1) pemenang EMV beserta nilainya, (2) perbandingan simpangan baku terhadap pesaing terdekat, (3) syarat keberlakuan asumsi netralitas risiko.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Simpulan kasus Bab 9A–9B: &ldquo;Secara EMV, Saham Pertumbuhan tertinggi ($36{,}50$ juta Rp), unggul tipis $1{,}50$ juta Rp dari Reksa Dana ($35{,}00$ juta Rp). Namun karena risikonya lebih dari dua kali lipat ($\sigma=54{,}91$ vs. $25{,}98$), investor yang menolak risiko perlu menguji utilitas pada Bab 11–12.&rdquo;</li>
    <li>Latihan: tulis kalimat simpulan serupa untuk alternatif proyek dengan EMV Rp12 juta dan potensi rugi $-\text{Rp}200$ juta bagi usaha kecil bermodal Rp250 juta.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Belum menghitung nilai setara pasti (CE) karena diperkenalkan secara khusus di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung evaluasi EMV Bab 9 dengan keputusan berbasis peluang Bab 10 dan teori utilitas Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap EMV $=36{,}50$ juta Rp sebagai nilai yang &ldquo;paling mungkin terjadi&rdquo; padahal angka itu bahkan tidak muncul di satu pun sel tabel Saham ($-45, 25, 110$).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Format dokumentasi asumsi peluang dan audit jumlah satu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel kerja yang mencatat sumber angka setiap $p_j$, tanggal estimasi, dan pemeriksaan otomatis $\sum p_j = 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan baris khusus &ldquo;Peluang ($p_j$)&rdquo; di bawah kepala kolom skenario.</li>
    <li>Mencatat asal sumber setiap peluang (data 5 tahun terakhir, estimasi pakar, atau laporan lembaga).</li>
    <li>Mencantumkan sel total $\sum p_j$ untuk verifikasi visual instan.</li>
    <li>Mengarsipkan versi alternatif distribusi peluang (<em>base/downside/upside</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan wajib setiap tabel probabilistik: $\left|\sum_{j=1}^n p_j - 1\right| = 0$ (atau toleransi pembulatan maksimal $0{,}001$ bila memakai tiga desimal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format baris tambahan: <code>[Sumber Peluang | p1 (asal) | p2 (asal) | p3 (asal) | Total = 1,00]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika peluang hasil pembulatan adalah $0{,}33 + 0{,}33 + 0{,}33 = 0{,}99$, bias $-1\%$ akan menurunkan EMV semua opsi secara tidak konsisten. Gunakan pecahan eksak $1/3$ atau sesuaikan pembulatan terbesar secara transparan.</li>
    <li>Latihan audit: deteksi kesalahan pada baris peluang $[0{,}25;\; 0{,}45;\; 0{,}35]$ yang berjumlah $1{,}05$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode pengumpulan data primer atau desain survei lapangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar baris peluang untuk tabel lengkap Bab 13 dan latihan Bab 16–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka peluang tanpa mencatat sumbernya membuat audit ulang mustahil dilakukan saat kondisi ekonomi berubah.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Latihan menyusun tabel EMV untuk pengadaan musiman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan mengonversi soal narasi stok barang musiman menjadi tabel bayaran plus baris peluang lalu menghitung EMV tiap pilihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung sel laba bersih untuk tiga tingkat stok dan tiga tingkat permintaan.</li>
    <li>Menempelkan distribusi peluang permintaan $P=[0{,}25;\; 0{,}50;\; 0{,}25]$.</li>
    <li>Menghitung EMV untuk setiap tingkat stok.</li>
    <li>Menentukan jumlah stok optimal menurut kriteria EMV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laba barang musiman: $v(Q,D) = p\min(Q,D) + s\max(Q-D,0) - cQ$, dengan harga jual $p=100$, biaya beli $c=60$, nilai sisa $s=20$ (ribu Rp/unit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $Q, D \in \{10, 20, 30\}$ unit (dalam ribu Rp): $Q=10\Rightarrow[400, 400, 400]$; $Q=20\Rightarrow[0, 800, 800]$; $Q=30\Rightarrow[-400, 400, 1.200]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Dengan $P=[0{,}25;\; 0{,}50;\; 0{,}25]$: $\text{EMV}(10)=400$; $\text{EMV}(20)=0{,}25(0)+0{,}5(800)+0{,}25(800)=600$; $\text{EMV}(30)=0{,}25(-400)+0{,}5(400)+0{,}25(1.200)=400$.</li>
    <li>Pilihan optimal EMV adalah <strong>$Q=20$ unit</strong> ($\text{EMV}=\text{Rp}600.000$). Latihan: periksa apakah ada perubahan jika nilai sisa turun menjadi $s=0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan <em>critical fractile</em> kontinu (<em>newsvendor</em>) tidak diperdalam karena menjadi porsi rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan latihan <em>newsvendor</em> diskret Bab 1E dengan memasukkan distribusi peluang.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan nilai sisa $s=20$ untuk unit tak terjual akan mengurangi EMV opsi stok besar secara tidak adil.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 10: Keputusan dengan peluang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperdalam keputusan berbasis risiko dengan menggabungkan matriks penyesalan dan peluang melalui EOL, menghitung batas atas biaya informasi (EVPI), melakukan analisis sensitivitas titik impas peluang $p^*$, serta memeriksa kapan EMV perlu dilengkapi dengan teori utilitas.</p>

  <details>
  <summary><h3>A. Expected Opportunity Loss (EOL) dan ekuivalensinya dengan EMV</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai ekspektasi kehilangan peluang (EOL) dari matriks penyesalan berbobot peluang serta membuktikan pemenang EOL selalu identik dengan pemenang EMV.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan tabel penyesalan Savage (Bab 6) dengan distribusi peluang $p_j$ (Bab 9).</li>
    <li>Membuktikan secara aljabar hubungan $\text{EOL}(a_i) = \text{EVwPI} - \text{EMV}(a_i)$.</li>
    <li>Menerapkan perhitungan EOL pada matriks investasi Bab 9A.</li>
    <li>Memverifikasi bahwa selisih antar-EOL persis sama dengan selisih antar-EMV.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk matriks penyesalan $r_{ij} = (\max_k v_{kj}) - v_{ij}$, nilai harapan kehilangan peluang adalah $\text{EOL}(a_i) = \sum_{j=1}^n p_j r_{ij}$. Karena $\text{EVwPI} = \sum_j p_j (\max_k v_{kj})$ konstan terhadap $i$, meminimalkan EOL ekuivalen dengan memaksimalkan EMV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan $P=[0{,}2;\; 0{,}5;\; 0{,}3]$ dan tabel penyesalan Bab 6B:
Obligasi: $0{,}2(0)+0{,}5(13)+0{,}3(86)=32,30$; Reksa Dana: $0{,}2(28)+0{,}5(0)+0{,}3(45)=19,10$; Saham: $0{,}2(63)+0{,}5(10)+0{,}3(0)=17,60$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pemenang EOL minimum adalah <strong>Saham Pertumbuhan</strong> (17,60 juta Rp)—identik dengan pemenang EMV Bab 9A!</li>
    <li>Cek identitas: $\text{EVwPI} = 0{,}2(18)+0{,}5(35)+0{,}3(110) = 54,10$ juta Rp. Periksa: $\text{EVwPI} - \text{EMV}(\text{Saham}) = 54,10 - 36,50 = 17,60$ juta Rp, tepat sama dengan $\text{EOL}^*$!</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan EOL tidak menggantikan utilitas ketika pengambil keputusan menolak risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan matriks penyesalan Bab 6 dengan probabilitas Bab 9 menjadi ukuran kerugian peluang berbobot.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih <em>EOL maksimum</em> alih-alih <em>EOL minimum</em> atau lupa mengonfirmasi bahwa $\text{EOL}^* = \text{EVwPI} - \text{EMV}^*$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Nilai informasi sempurna (EVPI) sebagai batas atas biaya riset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung <em>Expected Value of Perfect Information</em> (EVPI) sebagai batas maksimum yang masuk akal untuk dibayarkan guna mengetahui keadaan masa depan secara pasti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan <em>Expected Value with Perfect Information</em> (EVwPI) dari EVPI.</li>
    <li>Menghitung EVPI menggunakan dua cara (selisih EVwPI minus EMV terbaik, dan sama dengan EOL minimum).</li>
    <li>Menafsirkan EVPI sebagai plafon biaya survei/riset pasar sebelum riset dijalankan.</li>
    <li>Menghubungkan EVPI dengan keputusan apakah perlu membeli informasi tambahan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai informasi sempurna: $\text{EVPI} = \text{EVwPI} - \max_i \text{EMV}(a_i) = \min_i \text{EOL}(a_i)$, dengan $\text{EVwPI} = \sum_{j=1}^n p_j (\max_i v_{ij})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan biaya riset: jika biaya jasa riset pasar atau konsultan $C_{\text{riset}} &gt; \text{EVPI}$, tolak penawaran tersebut seberapa pun akuratnya hasil riset itu dijanjikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada kasus investasi Bab 10A, $\text{EVPI} = 17,60$ juta Rp. Jika konsultan ekonomi meminta bayaran Rp20 juta untuk meramal siklus pasar, tawaran itu harus <strong>ditolak</strong> karena biaya Rp20 juta melampaui batas maksimum manfaat informasi sempurna (17,60 juta Rp).</li>
    <li>Latihan: hitung EVPI untuk kasus pengadaan musiman Bab 9E ($P=[0{,}25; 0{,}50; 0{,}25]$, maksimum kolom $[400, 800, 1.200]$ $\Rightarrow \text{EVwPI}=800$, $\text{EMV}^*=600$, maka $\text{EVPI}=\text{Rp}200.000$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan <em>Expected Value of Sample Information</em> (EVSI) untuk informasi tidak sempurna beserta pohon keputusan penuh berada di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan praktis Bab 8E mengenai kapan pengumpulan data tambahan benar-benar sepadan secara ekonomi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan EVPI dengan EVwPI (misalnya mengatakan batas atas biaya riset adalah Rp54,10 juta alih-alih Rp17,60 juta) adalah kesalahan klasik yang sangat mahal.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Analisis sensitivitas peluang dan titik impas keputusan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari ambang batas probabilitas $p^*$ tempat dua alternatif memiliki EMV sama persis sehingga ketahanan pemenang EMV terhadap kesalahan estimasi peluang dapat diukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menurunkan persamaan linear $\text{EMV}_i(p)$ untuk kasus dua keadaan $(p, 1-p)$.</li>
    <li>Menghitung probabilitas impas (<em>crossover probability</em>) $p^*$ tempat dua alternatif seri.</li>
    <li>Memetakan rentang peluang di mana setiap alternatif tetap optimal.</li>
    <li>Mengukur margin keamanan estimasi peluang dibandingkan angka $p_0$ yang dipakai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua keadaan dengan peluang $p$ dan $1-p$: $\text{EMV}_i(p) = p v_{i,1} + (1-p) v_{i,2}$. Titik impas antara $a_1$ dan $a_2$ adalah $p^* = \frac{v_{2,2}-v_{1,2}}{(v_{1,1}-v_{1,2})-(v_{2,1}-v_{2,2})}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketahanan: hitung jarak $|p_0 - p^*|$. Semakin kecil jarak itu, semakin rentan keputusan terhadap ketidakakuratan estimasi peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Proyek A: $[100, 20]$ dan Proyek B: $[160, -10]$ (juta Rp) untuk keadaan Sukses ($p$) dan Gagal ($1-p$). Persamaan: $\text{EMV}_A = 20+80p$, $\text{EMV}_B = -10+170p$. Titik impas: $20+80p=-10+170p\Rightarrow 90p=30\Rightarrow p^*=1/3\approx 0{,}333$.</li>
    <li>Interpretasi: jika peluang Sukses $p &lt; 0{,}333$, pilih <strong>A</strong>; jika $p &gt; 0{,}333$, pilih <strong>B</strong>. Bila estimasi saat ini $p_0=0{,}35$, keputusan sangat rapuh (margin hanya $0{,}017$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sensitivitas tiga keadaan menggunakan segitiga probabilitas (<em>simplex</em>) hanya disinggung singkat tanpa perangkat lunak khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sensitivitas Hurwicz (Bab 5C) dengan versi probabilistik yang jauh lebih operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan pemenang untuk satu nilai $p_0$ tunggal tanpa memberi tahu seberapa dekat $p_0$ ke titik balik $p^*$.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi ringkasan keputusan probabilistik EMV–EOL–EVPI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun blok pelaporan terpadu yang memuat pemenang EMV, bukti ekuivalensi EOL, batas EVPI, serta ambang sensitivitas peluang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan keempat metrik (EMV, EOL, EVwPI, EVPI) tercatat konsisten tanpa selisih pembulatan.</li>
    <li>Mencantumkan alasan keputusan apakah akan membeli riset tambahan atau langsung mengeksekusi.</li>
    <li>Menuliskan rentang peluang stabil bagi pemenang.</li>
    <li>Menandai apakah variansi cukup besar untuk diteruskan ke evaluasi utilitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat audit aritmetika blok terpadu: $\max_i \text{EMV}_i + \min_i \text{EOL}_i = \text{EVwPI}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format ringkasan 4 baris: <code>[EMV Terbaik | EOL Terkecil | EVwPI | EVPI (= Plafon Riset)]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada Bab 10A–10B: Saham ($36{,}50$) + EOL Saham ($17{,}60$) $= 54{,}10 = \text{EVwPI}$. Seluruh angka saling mengunci tanpa celah.</li>
    <li>Latihan verifikasi: periksa identitas $\text{EMV}^* + \text{EOL}^* = \text{EVwPI}$ pada kasus pengadaan musiman Bab 9E ($600+200=800$ ribu Rp).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format laporan tidak mencakup skenario multi-periode dengan diskon arus kas (<em>NPV</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pelaporan hasil probabilistik yang dipakai ulang di Bab 13, 16, 17, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka EVPI melebihi nilai bayaran maksimum yang pernah mungkin terwujud (sebagai tanda salah hitung bobot peluang).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu tabel EMV, EOL, dan batas biaya survei</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyelesaian lengkap satu soal keputusan probabilistik baru mulai dari tabel bayaran hingga penolakan/penerimaan proposal konsultan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun matriks bayaran dan matriks penyesalan dari soal peluncuran menu baru.</li>
    <li>Menghitung EMV, EOL, EVwPI, dan EVPI pada peluang $P=[0{,}3;\; 0{,}4;\; 0{,}3]$.</li>
    <li>Menilai apakah proposal survei seharga Rp15 juta layak dibiayai.</li>
    <li>Memeriksa identitas penjumlahannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laba peluncuran menu (juta Rp) untuk sambutan Lesu/Sedang/Antusias ($P=[0{,}3; 0{,}4; 0{,}3]$): Lokal $[15, 25, 35]$, Regional $[-5, 30, 70]$, Nasional $[-40, 20, 120]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>EMV: Lokal $0{,}3(15)+0{,}4(25)+0{,}3(35)=25{,}0$; Regional $0{,}3(-5)+0{,}4(30)+0{,}3(70)=31{,}5$; Nasional $0{,}3(-40)+0{,}4(20)+0{,}3(120)=32{,}0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Maksimum kolom: $[15, 30, 120]\Rightarrow \text{EVwPI} = 0{,}3(15)+0{,}4(30)+0{,}3(120) = 52{,}5$ juta Rp. Maka $\text{EVPI} = 52{,}5 - 32{,}0 = 20{,}5$ juta Rp.</li>
    <li>Keputusan survei: proposal Rp15 juta <strong>layak dipertimbangkan</strong> karena biaya $15 &lt; \text{EVPI}=20{,}5$ juta Rp (dengan catatan informasi survei tidak sempurna nilainya pasti lebih kecil dari Rp20,5 juta; evaluasi rincinya di Buku 38).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi akurasi survei parsial (sensitivitas/spesifisitas) dibahas lengkap di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan kalkulasi langsung sebelum memasuki kurva utilitas dan sikap terhadap risiko di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membeli survei Rp15 juta tanpa memeriksa apakah nilai informasi <em>aktual</em> survei (EVSI) melampaui Rp15 juta—EVPI hanya syarat <em>perlu</em>, bukan syarat cukup.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>F. Audit syarat penggunaan kriteria keputusan berbasis peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kapan rekomendasi EMV/EOL dapat langsung dieksekusi dan kapan harus ditahan untuk analisis sikap terhadap risiko (utilitas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji besarnya kerugian terburuk terhadap kapasitas likuiditas pengambil keputusan.</li>
    <li>Memeriksa selisih tipis antar-EMV yang disertai perbedaan ekstrem simpangan baku.</li>
    <li>Mengonfirmasi mutu sumber peluang (objektif vs. subjektif).</li>
    <li>Menentukan perlunya lanjut ke Bab 11–12.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji lanjut utilitas: wajib dilanjutkan ke Bab 11 bila terdapat alternatif dengan kerugian ekstrem $\min_j v_{ij}$ yang mengancam stabilitas keuangan atau bila selisih EMV lebih kecil dari $10\%$ rentang risiko.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 3 butir: (1) validitas $\sum p_j=1$ dan sumbernya, (2) jarak ke titik balik $p^*$, (3) kecukupan modal menyerap skenario terburuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada latihan Bab 10E, Nasional unggul tipis atas Regional ($32{,}0$ vs. $31{,}5$ juta Rp), namun rugi terburuk Nasional ($-40$ juta) delapan kali lipat Regional ($-5$ juta). Ini contoh klasik wajib lanjut ke uji utilitas.</li>
    <li>Latihan: jelaskan mengapa bank ritel saat menilai kredit mikro berjumlah ribuan rekening boleh memakai EMV, tetapi individu yang mempertaruhkan satu-satunya rumah wajib memakai utilitas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keputusan satu tahap; optimasi batas kredit massal tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan membuka alasan kuat mengapa Bab 11 mempelajari sikap terhadap risiko.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap EMV sebagai hukum mutlak yang berlaku untuk semua orang tanpa peduli ukuran modal dan rasa aman pengambil keputusan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 11: Sikap terhadap risiko</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan teori utilitas yang membedakan pengambil keputusan menolak risiko (kurva cekung), netral risiko (kurva linear/EMV), dan menyukai risiko (kurva cembung). Melalui fungsi utilitas eksponensial, pembaca menyaksikan bagaimana peringkat investasi Bab 9 berbalik secara rasional akibat penalti kerugian ekstrem.</p>

  <details>
  <summary><h3>A. Menolak risiko (risk aversion) dan fungsi utilitas cekung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa pengambil keputusan yang menolak risiko lebih memilih hasil pasti dibanding taruhan adil (<em>fair gamble</em>) dengan nilai harapan sama, beserta bentuk kurva utilitas cekungnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan konsep utilitas marjinal yang menurun (<em>diminishing marginal utility</em>).</li>
    <li>Membuktikan ketidaksamaan Jensen $u(E[X]) &gt; E[u(X)]$ bagi fungsi utilitas cekung.</li>
    <li>Mengenal fungsi utilitas logaritmik $u(x)=\ln(x+W_0)$ dan eksponensial $u(x)=1-e^{-x/R}$.</li>
    <li>Menjelaskan mengapa bisnis asuransi dapat tumbuh subur karena sifat <em>risk aversion</em>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi utilitas $u(x)$ bersifat <strong>menolak risiko</strong> apabila menaik ($u'(x)&gt;0$) dan <strong>cekung</strong> ($u''(x)&lt;0$). Untuk taruhan $X$ yang tak degenerasi, berlaku $E[u(X)] &lt; u(E[X])$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji <em>fair gamble</em>: tawarkan pilihan pasti $E[X]$ vs. taruhan berpeluang $0{,}5$ mendapat $E[X]+h$ dan $0{,}5$ mendapat $E[X]-h$. Jika pihak itu memilih hasil pasti, ia menolak risiko.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Dengan $u(x)=\sqrt{x}$ untuk modal awal positif: taruhan 50/50 mendapat $0$ atau $100$ juta memiliki $\text{EMV}=50$, namun $E[u]=0{,}5(0)+0{,}5(10)=5$, sedangkan $u(50)=\sqrt{50}\approx 7{,}07 &gt; 5$. Maka ia lebih suka uang pasti Rp50 juta (bahkan masih mau menerima kurang dari Rp50 juta!).</li>
    <li>Latihan: hitung apakah $u(x)=\ln(x)$ memenuhi $u'(x)&gt;0$ dan $u''(x)&lt;0$ untuk semua $x&gt;0$ ($u'=1/x&gt;0$, $u''=-1/x^2&lt;0$, benar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Teorema pembuktian lengkap von Neumann–Morgenstern tentang aksioma utilitas hanya dirangkum secara konseptual.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan paradoks mengapa banyak manajer menolak pilihan EMV tertinggi ketika risikonya besar (Bab 9B dan 10F).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai utilitas memiliki satuan Rupiah—padahal utilitas hanya bermakna ordinal/interval positif ($a\cdot u(x)+b$ dengan $a&gt;0$ menghasilkan peringkat persis sama).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>B. Netral terhadap risiko dan fungsi utilitas linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri pengambil keputusan netral risiko yang acuh tak acuh antara hasil pasti dan taruhan ber-EMV sama, serta ekuivalensinya dengan aturan nilai harapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan bahwa fungsi utilitas linear $u(x)=a x + b$ ($a&gt;0$) menghasilkan peringkat identik dengan EMV.</li>
    <li>Membuktikan kesamaan $E[u(X)] = u(E[X])$ pada kurva linear.</li>
    <li>Mengidentifikasi kondisi nyata yang mendekati sikap netral risiko (keputusan bernilai kecil dibanding kas besar, frekuensi ulangan tinggi).</li>
    <li>Menghitung koefisien penghindaran risiko absolut Arrow–Pratt untuk sikap netral.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi utilitas <strong>netral risiko</strong> memiliki bentuk linear $u(x) = a x + b$ ($a&gt;0$), sehingga $u''(x)=0$ dan koefisien penghindaran risiko absolut $r(x) = -u''(x)/u'(x) = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $u(x)=0{,}01x + 0{,}2$: jika $\text{EMV}(A)=40$ dan $\text{EMV}(B)=35$, maka $E[u(A)]=0{,}60 &gt; E[u(B)]=0{,}55$, selalu konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Perusahaan logistik dengan laba tahunan Rp500 miliar menghadapi pilihan klaim kerusakan paket bernilai Rp10 juta per kejadian: karena ukuran dampak hanya $0{,}002\%$ dari laba tahunan, sikap netral risiko (EMV) sangat rasional.</li>
    <li>Latihan: tunjukkan secara singkat bahwa jika $u(x)=3x-5$, maka $E[u(X)]=3E[X]-5=u(E[X])$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas netralitas risiko dalam penetapan harga derivatif keuangan (<em>risk-neutral pricing</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Bab 9–10 (EMV) sebagai kasus khusus netral risiko di dalam kerangka utilitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pemilik usaha kecil bersikap netral risiko hanya karena analisis spreadsheet mudah dikerjakan memakai rumus EMV.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Menyukai risiko (risk seeking) dan fungsi utilitas cembung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa pengambil keputusan yang menyukai risiko bersedia memilih taruhan dibanding uang pasti sebesar EMV-nya, serta mengenali konteks kemunculannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjelaskan kurva utilitas cembung ($u''(x)&gt;0$) dan implikasi utilitas marjinal yang meningkat.</li>
    <li>Membuktikan $E[u(X)] &gt; u(E[X])$ bagi kurva cembung.</li>
    <li>Membedakan perilaku menyukai risiko karena kebutuhan mendesak (ambang hidup-mati) dari spekulasi.</li>
    <li>Membandingkan ketiga kurva (cekung, linear, cembung) secara berdampingan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi utilitas <strong>menyukai risiko</strong> memenuhi $u'(x)&gt;0$ dan $u''(x)&gt;0$, sehingga $r(x) = -u''(x)/u'(x) &lt; 0$. Untuk setiap taruhan tak degenerasi $X$, berlaku $E[u(X)] &gt; u(E[X])$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh fungsi cembung sederhana pada domain $x\ge 0$: $u(x) = x^2$. Bandingkan $E[u(X)]$ terhadap $u(E[X])$ untuk taruhan 50/50 mendapat $0$ atau $100$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Dengan $u(x)=x^2$: $E[u] = 0{,}5(0^2)+0{,}5(100^2) = 5.000$, sedangkan $u(E[X]) = 50^2 = 2.500$. Karena $5.000 &gt; 2.500$, ia menolak uang pasti Rp50 juta demi peluang mengejar Rp100 juta.</li>
    <li>Contoh dunia nyata: orang yang memiliki utang jatuh tempo Rp100 juta tetapi hanya memegang Rp50 juta kadang berperilaku menyukai risiko karena nilai pasti Rp50 juta tetap tidak cukup menyelamatkan asetnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori prospek Kahneman–Tversky (kurva berbentuk S asimetris) secara matematis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum tiga sikap risiko sebelum kuantifikasi premi risiko di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perilaku menyukai risiko selalu &ldquo;tidak rasional&rdquo;; dalam kondisi ambang hidup-mati, kurva cembung kadang mencerminkan kendala nyata.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan utilitas eksponensial pada kasus investasi Bab 9</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji bagaimana pengambil keputusan yang menolak risiko menggunakan fungsi utilitas eksponensial $u(x)=1-e^{-x/R}$ untuk memeringkat ulang tiga instrumen investasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memahami arti parameter toleransi risiko $R&gt;0$ pada utilitas eksponensial.</li>
    <li>Menghitung $E[u(a_i)]$ untuk ketiga instrumen pada $R=50$ juta Rp.</li>
    <li>Mengamati pembalikan peringkat dari Saham Pertumbuhan (menang di EMV) ke opsi lebih aman.</li>
    <li>Memverifikasi sifat <em>Constant Absolute Risk Aversion</em> (CARA).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Utilitas eksponensial: $u(x) = 1 - e^{-x/R}$ dengan toleransi risiko $R&gt;0$ (semakin besar $R$, semakin mendekati netral risiko). Nilai harapan utilitas: $E[u(a_i)] = \sum_j p_j (1 - e^{-v_{ij}/R})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dengan $R=50$ juta Rp dan $P=[0{,}2;\; 0{,}5;\; 0{,}3]$ pada matriks Bab 9A (Obligasi $[18,22,24]$, Reksa Dana $[-10,35,65]$, Saham $[-45,25,110]$).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Obligasi: $1-(0{,}2e^{-0{,}36}+0{,}5e^{-0{,}44}+0{,}3e^{-0{,}48})\approx 0,3528$. Reksa Dana: $1-(0{,}2e^{0{,}20}+0{,}5e^{-0{,}70}+0{,}3e^{-1{,}30})\approx 0,4257$. Saham: $1-(0{,}2e^{0{,}90}+0{,}5e^{-0{,}50}+0{,}3e^{-2{,}20})\approx 0,1716$.</li>
    <li>Hasil luar biasa: meskipun Saham menang di EMV ($36{,}50$ vs. $35{,}00$), investor bertoleransi $R=50$ juta Rp <strong>memilih Reksa Dana Campuran</strong> (0,4257 &gt; 0,3528 &gt; 0,1716 — Saham bahkan kalah dari Obligasi karena penalti rugi $-45$ juta!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan nilai $R$ secara empiris dilakukan melalui metode kuesioner lotre di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan pembuktian matematis langsung atas peringatan risiko Bab 9B dan Bab 10F.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus di eksponen ketika $v_{ij}$ negatif (untuk $v=-45$, $-(-45)/50 = +0{,}90$, sehingga $e^{+0{,}90} \approx 2{,}4596$ yang memberi penalti besar!).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>E. Audit konsistensi skala utilitas dan transformasi afin</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah dua analis yang menggunakan skala utilitas berbeda (misalnya $0$–$1$ vs. $0$–$100$) tetap memperoleh keputusan optimal yang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membuktikan invariansi peringkat di bawah transformasi afin positif $w(x) = \alpha u(x) + \beta$ ($\alpha&gt;0$).</li>
    <li>Mengenali kesalahan saat menerapkan transformasi non-linear (misalnya mengkuadratkan skor utilitas).</li>
    <li>Menjaga konsistensi parameter $R$ ketika satuan uang diubah dari Rupiah ke juta Rupiah.</li>
    <li>Mencatat batas perbandingan utilitas antar-individu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\alpha&gt;0$ dan $\beta\in\mathbb{R}$, $E[w(X)] = \alpha E[u(X)] + \beta$, sehingga $E[u(A)] &gt; E[u(B)] \iff E[w(A)] &gt; E[w(B)]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penskalaan satuan: jika $x$ diubah dari juta Rp ke ribu Rp ($\times 1.000$), maka toleransi risiko $R$ di $u(x)=1-e^{-x/R}$ wajib ikut dikali $1.000$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Mengubah utilitas Bab 11D menjadi skala $w(x) = 100 u(x)$ memberikan nilai 35,28, 42,57, dan 17,16—peringkat tetap <strong>Reksa Dana &gt; Obligasi &gt; Saham</strong>.</li>
    <li>Latihan: periksa apakah mengubah $u$ menjadi $-u$ (yaitu $\alpha=-1&lt;0$) mempertahankan peringkat. Tidak! Membalik tanda membalik seluruh pilihan menjadi opsi terburuk.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjumlahan utilitas lintas-orang (<em>interpersonal utility comparison</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan menyediakan alat ukur moneterisasi utilitas (CE dan premi risiko) pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai utilitas mentah dua orang berbeda seolah-olah utilitas dapat ditambahkan seperti uang kas.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 12: Nilai setara pasti</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah skor utilitas menjadi nilai uang nyata melalui nilai setara pasti (CE) dan premi risiko (RP). Pembaca menguji aproksimasi Arrow–Pratt, menetapkan batas premi asuransi maksimum, menaksir toleransi risiko $R$ secara praktis, dan membandingkan peringkat EMV terhadap CE.</p>

  <details>
  <summary><h3>A. Menghitung nilai setara pasti (certainty equivalent) dan premi risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan skor utilitas abstrak kembali ke satuan uang nyata melalui nilai setara pasti (CE) dan menghitung premi risiko (<em>risk premium</em>, RP).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendefinisikan CE sebagai jumlah uang pasti yang memberikan utilitas sama dengan suatu taruhan.</li>
    <li>Menurunkan rumus invers CE untuk utilitas eksponensial $u(x)=1-e^{-x/R}$.</li>
    <li>Menghitung CE dan RP untuk ketiga instrumen investasi Bab 11D.</li>
    <li>Menafsirkan tanda RP ($&gt;0$ menolak risiko, $=0$ netral, $&lt;0$ menyukai risiko).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai setara pasti memenuhi $u(\text{CE}) = E[u(X)]$, sehingga $\text{CE} = u^{-1}(E[u(X)])$. Untuk $u(x)=1-e^{-x/R}$, diperoleh $\text{CE} = -R\ln\!\left(\sum_j p_j e^{-v_{ij}/R}\right)$. Premi risiko adalah $\text{RP} = \text{EMV} - \text{CE}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan $R=50$ juta Rp (dari Bab 11D): Obligasi: $\text{CE}=21,76$ juta, $\text{RP}=21{,}80-21,76=0,04$ juta; Reksa Dana: $\text{CE}=27,73$ juta, $\text{RP}=35{,}00-27,73=7,27$ juta; Saham: $\text{CE}=9,41$ juta, $\text{RP}=36{,}50-9,41=27,09$ juta.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Investor dengan $R=50$ juta Rp menilai <strong>Reksa Dana Campuran</strong> setara dengan uang pasti <strong>27,73 juta Rp</strong> (rela membayar premi risiko 7,27 juta Rp demi bebas ketidakpastian), sedangkan Saham hanya setara <strong>9,41 juta Rp</strong> (premi risiko melonjak hingga 27,09 juta Rp!).</li>
    <li>Latihan verifikasi: perhatikan bahwa urutan CE (27,73 &gt; 21,76 &gt; 9,41) persis sama dengan urutan $E[u]$ Bab 11D, namun jauh lebih mudah dijelaskan dalam rapat direksi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Aproksimasi Arrow–Pratt untuk taruhan kecil ($\text{RP}\approx \frac{1}{2} r \sigma^2$) dipakai sebagai cek cepat, bukan pengganti rumus eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah hasil utilitas abstrak Bab 11 menjadi angka Rupiah yang setara untuk perbandingan langsung dengan EMV Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung premi risiko dengan rumus terbalik $\text{CE}-\text{EMV}$ akan memberi tanda negatif bagi pihak yang menolak risiko.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa akurasi CE lewat aproksimasi Arrow–Pratt</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah rumus cepat $\text{RP} \approx \frac{\sigma^2}{2R}$ mendekati premi risiko eksak pada opsi berisiko rendah dan kapan ia mulai meleset jauh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung aproksimasi $\text{RP}_{\text{AP}} = \sigma^2/(2R)$ untuk ketiga instrumen.</li>
    <li>Membandingkan $\text{RP}_{\text{AP}}$ terhadap nilai eksak $\text{RP}$ Bab 12A.</li>
    <li>Menjelaskan penyebab penyimpangan ketika variansi sangat besar relatif terhadap $R$.</li>
    <li>Menggunakan uji ini sebagai pemeriksaan kewajaran aritmetika.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk utilitas eksponensial bertoleransi $R$, koefisien penghindaran risiko absolut konstan $r = 1/R$, sehingga aproksimasi lokal Arrow–Pratt memberikan $\text{RP}_{\text{AP}} \approx \frac{\sigma^2}{2R}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai eksak vs. aproksimasi untuk $R=50$ juta Rp: Reksa Dana ($\sigma^2=675$) $\Rightarrow \text{RP}_{\text{AP}}=675/100=6{,}75$ vs. eksak $7{,}20$ juta Rp; Saham ($\sigma^2=3.015{,}25$) $\Rightarrow \text{RP}_{\text{AP}}=30{,}15$ vs. eksak $26{,}93$ juta Rp.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Pada Reksa Dana (risiko sedang), selisih aproksimasi hanya $0{,}45$ juta Rp. Pada Saham (risiko tinggi), selisihnya melebar menjadi $3{,}22$ juta Rp karena momen kemencengan (<em>skewness</em>) distribusi mulai berpengaruh.</li>
    <li>Latihan: hitung $\text{RP}_{\text{AP}}$ untuk Obligasi ($\sigma^2 = 0{,}2(-3{,}8)^2+0{,}5(0{,}2)^2+0{,}3(2{,}2)^2 = 4{,}36$) dan buktikan nilainya sangat dekat dengan $\text{RP}$ eksak ($0{,}044$ juta Rp).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ekspansi Taylor orde tinggi di atas variansi tidak diperlukan pada level terapan Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simpangan baku (Bab 9B) secara langsung ke nilai uang premi risiko (Bab 12A).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aproksimasi Arrow–Pratt sebagai pengganti perhitungan eksak untuk taruhan dengan rugi sangat besar.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>C. Menarik simpulan pembelian asuransi dan batas harga taruhan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan konsep CE untuk menjawab keputusan nyata: berapa premi asuransi maksimum yang masuk akal untuk dibayar guna menghapus suatu risiko.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung harga jual minimum suatu aset berisiko (<em>minimum selling price</em>).</li>
    <li>Menghitung premi asuransi maksimum (<em>maximum willingness to pay</em>).</li>
    <li>Membandingkan premi pasar terhadap $\text{EMV}(\text{kerugian}) + \text{RP}$.</li>
    <li>Menyusun kalimat rekomendasi beli/tolak polis asuransi secara kuantitatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Premi asuransi maksimum yang bersedia dibayar untuk melindungi dari kerugian acak $L\ge 0$ memenuhi $P_{\max} = -\text{CE}(-L) = E[L] + \text{RP}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika perusahaan asuransi menawarkan premi $P_{\text{polis}}$, beli polis bila $P_{\text{polis}} \le P_{\max}$ dan tanggung risiko sendiri (<em>self-insure</em>) bila $P_{\text{polis}} &gt; P_{\max}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Gudang senilai Rp100 juta menghadapi peluang kebakaran $2\%$ (rugi $-100$) dan aman $98\%$ ($0$). Ekspektasi rugi adalah $E[L]=2{,}00$ juta Rp. Bagi pemilik bertoleransi $R=80$ juta Rp: $\text{CE}(-L) = -80\ln(0{,}98 + 0{,}02 e^{100/80}) = -80\ln(0{,}98+0{,}0698) = -80\ln(1{,}0498) \approx -3{,}89$ juta Rp.</li>
    <li>Artinya, pemilik bersedia membayar premi hingga <strong>$P_{\max}=\text{Rp}3{,}89$ juta</strong> (terdiri dari ekspektasi rugi Rp2,00 juta + premi risiko Rp1,89 juta). Bila premi asuransi Rp3,20 juta, <strong>beli polis</strong>!</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penetapan tarif aktuaria multi-tahun atau deduktibel bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan penerapan bisnis paling ikonik dari CE dan premi risiko yang mengakhiri teori utilitas Buku 37.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak polis asuransi Rp3,20 juta hanya karena lebih tinggi dari ekspektasi rugi Rp2,00 juta—mengabaikan premi risiko Rp1,89 juta yang sebenarnya nilainya lebih besar.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Mengestimasi parameter toleransi risiko R secara praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan cara menaksir parameter $R$ milik seseorang atau perusahaan lewat satu pertanyaan taruhan 50/50 sederhana agar perhitungan CE tidak memakai angka tebakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun pertanyaan uji: &ldquo;berapa nilai $R$ terbesar di mana Anda masih impas antara $0$ pasti dan taruhan 50/50 menang $R$ atau kalah $R/2$?&rdquo;</li>
    <li>Menjelaskan akar aproksimasi matematis $0{,}5(1-e^{-1})+0{,}5(1-e^{0{,}5}) \approx 0$.</li>
    <li>Menyajikan panduan praktis <em>rule of thumb</em> korporat (misalnya fraksi dari ekuitas/kas).</li>
    <li>Mencatat batas bahwa $R$ dapat berubah seiring kondisi kas perusahaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada taruhan 50/50 mendapat $+R$ atau $-R/2$, persamaan impas $0{,}5 e^{-1} + 0{,}5 e^{0{,}5} = 0{,}5(0{,}3679 + 1{,}6487) = 1{,}0083 \approx 1$, sehingga nilai impas $R$ langsung menaksir toleransi risiko eksponensial (Howard, dalam Clemen &amp; Reilly, 2014).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 3 langkah: (1) ajukan pasangan hadiah $+X$ dan rugi $-X/2$ berpeluang 50/50, (2) naikkan atau turunkan $X$ hingga responden tepat merasa impas dengan $0$ pasti, (3) tetapkan $R \approx X$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika manajer proyek merasa tepat impas pada taruhan 50/50 untung Rp60 juta atau rugi Rp30 juta, maka taksiran awal toleransi risikonya adalah $R \approx 60$ juta Rp.</li>
    <li>Latihan sensitivitas: pada contoh Bab 12A, uji bagaimana CE Saham berubah bila $R$ dinaikkan dari $50$ menjadi $200$ juta Rp (mendekati netral risiko).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengujian konsistensi kuesioner utilitas penuh multi-titik tidak diperluas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah praktis mengenai dari mana asal angka $R$ pada Bab 11D dan Bab 12A–12C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka $R$ sembarangan (misalnya $R=1$ saat hasil bernilai ratusan juta) menyebabkan <em>overflow</em> eksponensial $e^{100}$ dan merekomendasikan ketakutan berlebihan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu menghitung CE dan premi risiko pada dua pilihan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih keterampilan menghitung EMV, $E[u]$, CE, dan RP secara berurutan pada dua pilihan proyek baru dengan risiko kontras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung EMV kedua proyek pada peluang $P=[0{,}4;\; 0{,}6]$.</li>
    <li>Menghitung CE memakai utilitas eksponensial dengan $R=40$ juta Rp.</li>
    <li>Menghitung premi risiko masing-masing proyek.</li>
    <li>Menarik simpulan akhir perbandingan EMV versus CE.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua proyek (juta Rp) pada Gagal ($0{,}4$) dan Sukses ($0{,}6$): Proyek Stabil $[10, 30]$; Proyek Agresif $[-20, 60]$. Parameter $R=40$ juta Rp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>EMV Stabil $=0{,}4(10)+0{,}6(30)=22{,}0$; EMV Agresif $=0{,}4(-20)+0{,}6(60)=28{,}0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Stabil: $\text{CE} = -40\ln(0{,}4e^{-0{,}25}+0{,}6e^{-0{,}75}) \approx 20,77$ juta Rp ($\text{RP}\approx 1,23$ juta).</li>
    <li>Agresif: $\text{CE} = -40\ln(0{,}4e^{0{,}50}+0{,}6e^{-1{,}50}) \approx 9,26$ juta Rp ($\text{RP}\approx 18,74$ juta). Meskipun Agresif unggul EMV $6{,}0$ juta, <strong>Stabil menang tegas pada CE</strong>!</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan biaya pendanaan bunga bank pada salah satu proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bagian II buku (Peluang &amp; Utilitas) dan menyiapkan perakitan tabel keputusan lengkap pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pemenang CE selalu sama dengan pemenang EMV saat toleransi risiko $R$ jauh lebih kecil daripada rentang hasil taruhan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 13: Tabel keputusan lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu perakitan satu tabel keputusan paripurna yang menyatukan alternatif terindeks, keadaan MECE, baris peluang, seluruh lima kriteria tanpa peluang, EMV, EOL, dan CE. Termasuk pula audit identitas silang untuk menangkap salah hitung secara otomatis.</p>

  <details>
  <summary><h3>A. Merancang kolom alternatif yang terverifikasi dan terindeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur kolom identitas alternatif pada tabel keputusan lengkap lengkap dengan kode indeks, ringkasan biaya tetap, dan status kelayakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memberi kode unik (<code>A1</code>, <code>A2</code>, ...) agar mudah dirujuk silang dari teks ke tabel.</li>
    <li>Mencantumkan status dominansi bila ada alternatif yang sudah dicoret.</li>
    <li>Menyertakan opsi <em>status quo</em> atau penundaan bila relevan secara bisnis.</li>
    <li>Menjaga keterbacaan kolom agar tetap muat dalam satu halaman cetak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks baris baku $\mathcal{A}=\{A_1, A_2, \dots, A_m\}$ memetakan setiap alternatif ke deskripsi tindakan tunggal yang saling eksklusif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Header kolom kiri: <code>&lt;th&gt;Kode &amp;amp; Alternatif&lt;/th&gt;</code> diikuti catatan singkat parameter kapasitas atau biaya tetap dalam tanda kurung.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh label baik: <code>A2 — Sewa Gudang Sedang (2.000 m&sup2;, Rp65 juta/th)</code> jauh lebih informatif daripada sekadar menulis <code>Opsi B</code>.</li>
    <li>Latihan: ubah tiga label kabur (&ldquo;murah&rdquo;, &ldquo;standar&rdquo;, &ldquo;mahal&rdquo;) menjadi label terindeks yang menyertakan parameter pembeda utama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan formulir input otomatis atau basis data relasional.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan perwujudan lengkap dari aturan himpunan alternatif Bab 2A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan singkatan internal yang tidak dijelaskan sehingga pembaca luar gagal memahami tindakan fisik apa yang dibandingkan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>B. Menata kolom hasil tiap keadaan beserta baris peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengorganisasi kolom skenario eksternal agar batas interval, satuan moneter, dan baris peluang (jika tersedia) tersaji sejajar dan mudah diverifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menempatkan label keadaan dan definisi interval kuantitatif langsung di kepala kolom.</li>
    <li>Menyisipkan baris khusus &ldquo;Peluang ($p_j$)&rdquo; beserta jumlah $\sum p_j = 1{,}00$.</li>
    <li>Menyelaraskan perataan angka ke kanan dan format desimal koma seragam.</li>
    <li>Menandai kolom paling ekstrem dengan keterangan ringkas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kolom keadaan $S_j$ memuat definisi partisi, nilai hasil bayaran $v_{ij}$ dalam satuan tunggal, dan bobot $p_j\in[0,1]$ bila masalah berada di lingkungan risiko.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur kepala tabel: <code>[Alternatif | S1 (definisi) | S2 (definisi) | ... | Sn (definisi)]</code> diikuti satu baris sub-header peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Untuk tiga skenario permintaan: <code>S1: Rendah (&lt;1.000 unit, p=0,25)</code>, <code>S2: Sedang (1.000–2.500 unit, p=0,50)</code>, <code>S3: Tinggi (&gt;2.500 unit, p=0,25)</code>.</li>
    <li>Latihan: susun kepala kolom lengkap untuk kasus perubahan kurs dolar tiga tingkat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kolom tambahan untuk hasil uji diagnostik bersyarat (<em>likelihood</em> Bayes) termasuk ruang lingkup Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan syarat partisi MECE Bab 2B dan baris dokumentasi peluang Bab 9D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan satuan (misalnya mencampur ribu Rp dan juta Rp dalam satu tabel) tanpa label eksplisit.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Mengisi tabel keputusan lengkap dari data mentah hingga skor akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merakit satu tabel keputusan paripurna yang memuat data bayaran, lima skor tanpa peluang, serta skor EMV, EOL, dan CE dalam satu tampilan terpadu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung sel bayaran untuk tiga opsi pengemasan produk minuman.</li>
    <li>Mengisi kolom Maksimin, Maksimaks, Hurwicz ($\alpha=0{,}4$), Savage ($R_i$), dan Laplace.</li>
    <li>Mengisi kolom EMV, EOL, dan CE ($R=60$ juta Rp) pada peluang $P=[0{,}2;\; 0{,}5;\; 0{,}3]$.</li>
    <li>Menandai pemenang tiap kolom dengan tegas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks lengkap menyatukan sub-blok data $\mathbf{V}_{m\times n}$, sub-blok tanpa peluang $(M_i, X_i, H_i, R_i, L_i)$, dan sub-blok risiko $(\text{EMV}_i, \text{EOL}_i, \text{CE}_i)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data (juta Rp) untuk permintaan Lesu ($0{,}2$), Normal ($0{,}5$), Kuat ($0{,}3$): A1 Manual $[25, 30, 32]$; A2 Semi-Otomatis $[5, 45, 70]$; A3 Otomatis $[-30, 35, 115]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Hasil hitung terverifikasi: A1 — Min $25$, Max $32$, $H_{0,4}=27{,}8$, $R=83$, Lap $29{,}0$, EMV $29{,}6$, EOL $29{,}9$. A2 — Min $5$, Max $70$, $H_{0,4}=31{,}0$, $R=45$, Lap $40{,}0$, EMV $44{,}5$, EOL $15{,}0$. A3 — Min $-30$, Max $115$, $H_{0,4}=28{,}0$, $R=55$, Lap $40{,}0$, EMV $46{,}0$, EOL $13{,}5$.</li>
    <li>CE ($R=60$ juta Rp): A1 $=29{,}56$, A2 $=40{,}94$, A3 $=29{,}74$! Perhatikan: meski A3 unggul tipis EMV ($46{,}0$ vs. $44{,}5$), <strong>A2 Semi-Otomatis</strong> menang di Hurwicz, Savage, Laplace (seri), dan CE!</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tabel disajikan untuk satu horizon tahunan tanpa arus kas multi-tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh puncak arsitektur tabel yang langsung direplikasi pada studi kasus Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan baris yang harus dimaksimalkan dari baris penyesalan/EOL yang harus diminimalkan saat menandai pemenang.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa ulang konsistensi silang antarkolom tabel lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan protokol audit aritmetika empat titik untuk menangkap salah ketik atau salah rumus sebelum tabel keputusan dibagikan kepada pengambil keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa identitas $\text{EMV}^* + \text{EOL}^* = \text{EVwPI}$ di setiap tabel lengkap.</li>
    <li>Memastikan selalu berlaku $\min_j v_{ij} \le \text{CE}_i \le \text{EMV}_i \le \max_j v_{ij}$ (untuk penolak risiko).</li>
    <li>Memastikan $\min_j v_{ij} \le H_i(\alpha) \le \max_j v_{ij}$ dan $\min_j v_{ij} \le L_i \le \max_j v_{ij}$.</li>
    <li>Memverifikasi adanya minimal satu angka nol di setiap kolom tabel penyesalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai ketidaksamaan batas wajib bagi setiap baris penolak risiko: $M_i \le \text{CE}_i \le \text{EMV}_i \le X_i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada contoh Bab 13C, EVwPI $=0{,}2(25)+0{,}5(45)+0{,}3(115)=62{,}0$? Mari cek ulang: $5+22{,}5+34{,}5 = 62{,}0$! Sedangkan EMV A3 $= -6+17{,}5+34{,}5 = 46{,}0$, dan EOL A3 $=0{,}2(55)+0{,}5(10)+0{,}3(0)=16{,}0$. Cek: $46{,}0+16{,}0=62{,}0$! *(Bagus: uji identitas langsung menangkap salah salin $13{,}5$ menjadi $16{,}0$!)*</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Uji batas untuk A2: $5 \le 40{,}94 \le 44{,}5 \le 70$ (sah). Uji batas untuk A3: $-30 \le 29{,}74 \le 46{,}0 \le 115$ (sah).</li>
    <li>Verifikasi ulang EOL A1: $0{,}2(0)+0{,}5(15)+0{,}3(83)=32{,}4$ ($29{,}6+32{,}4=62{,}0$, tepat!). EOL A2: $0{,}2(20)+0{,}5(0)+0{,}3(45)=17{,}5$ ($44{,}5+17{,}5=62{,}0$, tepat!). EOL A3: $0{,}2(55)+0{,}5(10)+0{,}3(0)=16{,}0$ ($46{,}0+16{,}0=62{,}0$, tepat!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk fungsi utilitas cekung (<em>risk averse</em>); bagi penyukai risiko berlaku $\text{EMV}_i \le \text{CE}_i$.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara nyata bagaimana uji identitas menangkap kesalahan hitung kecil secara otomatis.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah cek identitas $\text{EMV}+\text{EOL}=\text{EVwPI}$ menyebabkan salah hitung EOL lolos ke laporan final.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>E. Latihan merakit tabel lengkap empat alternatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketelitian menyusun dan mengisi tabel keputusan lengkap berukuran $4\times 3$ termasuk penghapusan baris terdominasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek dominansi pada keempat baris sebelum menghitung skor aturan.</li>
    <li>Mengisi seluruh kolom kriteria pada tiga baris tersisa.</li>
    <li>Memeriksa identitas $\text{EMV}_i + \text{EOL}_i = \text{EVwPI}$ pada tiap baris.</li>
    <li>Menuliskan alasan mengapa alternatif terdominasi tidak perlu dihitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alternatif (juta Rp) untuk Lesu ($0{,}3$), Normal ($0{,}4$), Ramai ($0{,}3$): B1 $[20, 20, 20]$, B2 $[10, 35, 50]$, B3 $[5, 30, 45]$, B4 $[-10, 40, 85]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan B2 dan B3: $10&gt;5, 35&gt;30, 50&gt;45\Rightarrow$ <strong>B3 terdominasi ketat oleh B2</strong> dan dihapus.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Untuk B1/B2/B4: EMV B1 $=20{,}0$; B2 $=3+14+15=32{,}0$; B4 $=-3+16+25{,}5=38{,}5$. Maks kolom $[20, 40, 85]\Rightarrow\text{EVwPI}=6+16+25{,}5=47{,}5$.</li>
    <li>Cek EOL: B1 $=27{,}5$ ($20+27{,}5=47{,}5$), B2 $=15{,}5$ ($32+15{,}5=47{,}5$), B4 $=9{,}0$ ($38{,}5+9{,}0=47{,}5$). Seluruh baris terkunci rapi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan perhitungan utilitas logaritmik untuk B3 karena baris itu sudah terdominasi ketat.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kecepatan dan ketepatan perakitan tabel sebelum masuk ke latihan bab 15–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menghabiskan waktu menghitung seluruh 8 kriteria untuk baris B3 yang sudah jelas kalah di semua skenario.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>F. Audit keterbacaan dan kelengkapan tabel untuk laporan manajemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai mutu akhir tabel keputusan lengkap menggunakan daftar periksa presentasi agar mudah dipahami pembaca teknis maupun non-teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan judul tabel mencantumkan tujuan keputusan, satuan, dan horizon waktu.</li>
    <li>Mengecek kejelasan pemisahan antara kolom data mentah dan kolom hasil aturan.</li>
    <li>Menyertakan catatan kaki sumber data peluang dan nilai toleransi risiko $R$.</li>
    <li>Menambahkan satu baris teks rekomendasi utama tepat di bawah tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar penyajian: setiap tabel keputusan lengkap harus bisa dipahami secara mandiri (<em>self-contained</em>) tanpa memaksa pembaca kembali mencari definisi di paragraf lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 4 butir: (1) judul+satuan+periode, (2) arah optimal (&ldquo;maks&rdquo; atau &ldquo;min&rdquo;) di tiap kolom skor, (3) $\sum p_j=1$ tertera, (4) nilai $R$ atau $\alpha$ tertera eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh catatan kaki baik: &ldquo;Seluruh angka dalam juta Rp laba bersih tahunan; $\alpha=0{,}4$ (Hurwicz); $R=60$ juta Rp (CE); peluang berdasarkan data penjualan 2022–2025.&rdquo;</li>
    <li>Latihan: sempurnakan tabel keputusan mentah yang tidak memiliki satuan maupun tanda arah optimal pada kolom Savage.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembuatan grafik <em>tornado</em> sensitivitas lanjutan dibahas di panduan visualisasi keputusan atau Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar ke katalog kesalahan umum pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh angka mentah tanpa satu pun penjelasan arah kriteria membuat direksi keliru memilih angka terbesar di kolom penyesalan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

</details>


<details>
<summary><h2>Bab 14: Kesalahan umum analisis keputusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas jebakan yang paling sering merusak analisis keputusan: skenario ekstrem yang terlupa, salah tafsir EMV/penyesalan/utilitas, pencampuran aturan (<em>double counting</em>), serta protokol diagnostik empat tahap dan daftar periksa akhir.</p>

  <details>
  <summary><h3>A. Kesalahan lupa mencantumkan satu keadaan ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bahaya hilangnya satu skenario penting (terutama <em>tail risk</em> seperti gangguan pasokan atau krisis) terhadap keabsahan semua kriteria keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menunjukkan dampak <em>omitted state</em> terhadap maksimin, Savage, dan EMV.</li>
    <li>Menerapkan teknik <em>pre-mortem</em> untuk menggali skenario terburuk yang terlewat.</li>
    <li>Menambahkan kategori penutup &ldquo;skenario lain di luar rentang&rdquo; agar partisi tetap tuntas.</li>
    <li>Memeriksa konsekuensi $\sum p_j &lt; 1$ ketika satu skenario dibuang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghilangkan keadaan $s_k$ dengan peluang aktual $p_k&gt;0$ memicu normalisasi palsu $p'_j = p_j/(1-p_k)$ yang memperbesar peluang skenario tersisa secara tidak sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji <em>pre-mortem</em>: bayangkan satu tahun ke depan proyek mengalami kerugian besar, lalu tulis 3 penyebab eksternal paling masuk akal; pastikan ketiganya terwakili dalam $\mathcal{S}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Rantai pasok hanya memodelkan &ldquo;tepat waktu&rdquo; dan &ldquo;terlambat 3 hari&rdquo;, melupakan &ldquo;pelabuhan tutup 2 minggu&rdquo; ($p=0{,}05$, rugi $-100$ juta). Memasukkan skenario itu menurunkan EMV opsi jalur tunggal sebesar $5$ juta dan membalik pilihan ke pemasok ganda.</li>
    <li>Latihan deteksi: cari satu keadaan yang sering terlupa pada keputusan membuka toko di tepi jalan raya (misalnya pelebaran jalan/pengalihan arus lalu lintas).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan risiko ekstrem (<em>fat tail</em> kontinu) berada di statistika lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam audit kelengkapan Bab 1C dan Bab 2B dengan fokus pada skenario <em>blind spot</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus skenario berpeluang kecil ($2\%$) hanya karena dianggap &ldquo;tidak mungkin terjadi tahun ini&rdquo; padahal dampaknya mampu menutup usaha.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan menafsirkan EMV, penyesalan, dan nilai utilitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan memperbaiki tiga salah tafsir paling populer: mengira EMV pasti terjadi, mengira penyesalan adalah rugi kas, dan mengira utilitas bersatuan Rupiah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan ekspektasi matematis dari nilai modus (<em>most likely outcome</em>).</li>
    <li>Menjelaskan kembali beda rugi akuntansi vs. biaya peluang relatif.</li>
    <li>Membedakan fungsi utilitas ordinal/interval dari satuan moneter.</li>
    <li>Menulis ulang kalimat laporan yang menyesatkan menjadi kalimat yang akurat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>EMV $= E[X]$ adalah titik berat rata-rata jangka panjang, <strong>bukan</strong> median ataupun nilai yang dijamin muncul pada satu kali percobaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji bahasa cepat: ganti frasa &ldquo;keuntungan pasti&rdquo; menjadi &ldquo;nilai harapan rata-rata&rdquo;; ganti &ldquo;kerugian Savage&rdquo; menjadi &ldquo;selisih peluang terhadap pilihan terbaik ex post&rdquo;.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Klaim keliru: &ldquo;Proyek ini pasti untung Rp36,5 juta.&rdquo; Koreksi tepat: &ldquo;Dengan peluang $[0{,}2; 0{,}5; 0{,}3]$, nilai harapan proyek adalah Rp36,5 juta, tetapi hasil aktual satu kali jalan bisa $-45$, $+25$, atau $+110$ juta.&rdquo;</li>
    <li>Latihan koreksi: perbaiki kalimat &ldquo;utilitas Opsi A adalah 0,42 juta Rupiah&rdquo; menjadi pernyataan yang sah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan interpretasi nilai-<em>p</em> statistik (milik Statistika).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga agar simpulan Bab 9C, 6D, dan 11A tetap akurat saat disampaikan kepada pembaca awam.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyampaikan angka EVwPI sebagai batas biaya konsultan riset padahal plafon sesungguhnya adalah EVPI ($\text{EVwPI} - \text{EMV}^*$).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan mencampur aturan di tengah perhitungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah praktik <em>cherry-picking</em> ketika analis mengambil nilai minimum dari satu aturan, memakai peluang pada aturan lain, atau mengubah $\alpha$ agar opsi favorit menang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali pencampuran ilegal antara koefisien Hurwicz $\alpha$ dan peluang keadaan $p_j$.</li>
    <li>Menemukan kesalahan <em>double counting</em> risiko (memakai utilitas cekung sekaligus memakai peluang yang sudah di-pesimiskan).</li>
    <li>Menjelaskan mengapa orientasi laba dan biaya tidak boleh dicampur dalam satu kolom.</li>
    <li>Menegakkan aturan penguncian kriteria sebelum perhitungan dijalankan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Double counting</em> risiko terjadi bila analis menurunkan peluang skenario baik secara buatan <em>sekaligus</em> menerapkan fungsi utilitas menolak risiko $R$ kecil—efek penalti menjadi ganda dan terlalu konservatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencegahan: pisahkan tegas (1) taksiran peluang murni berbasis bukti (<em>belief</em>), dan (2) preferensi risiko berbasis $\alpha$ atau $R$ (<em>preference</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh <em>double counting</em>: peluang sukses menurut data historis adalah $0{,}6$, namun karena takut rugi analis memotongnya menjadi $0{,}3$ <em>lalu</em> tetap memakai utilitas cekung $R=40$ juta Rp. Akibatnya proyek bernilai baik ditolak mentah-mentah.</li>
    <li>Latihan: jelaskan perbedaan antara koefisien $\alpha=0{,}4$ pada Hurwicz dan peluang sukses $p=0{,}4$ pada EMV.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Diskusi psikologis <em>ambiguity aversion</em> (paradoks Ellsberg) hanya disinggung sebagai bacaan lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga batas tegas antara Bab 3–7 (tanpa peluang), Bab 9–10 (netral risiko), dan Bab 11–12 (sikap risiko).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan bobot peluang $p_j$ ke dalam rumus Hurwicz sehingga tidak lagi mengikuti definisi Hurwicz maupun EMV.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Protokol perbaikan langkah demi langkah untuk tabel cacat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan alur kerja diagnostik empat tahap untuk menyelamatkan tabel keputusan yang sudah terlanjur salah susun atau menghasilkan simpulan aneh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: bersihkan struktur ($\mathcal{A}$ saling eksklusif, $\mathcal{S}$ MECE, hapus <em>sunk cost</em>, seragamkan satuan).</li>
    <li>Tahap 2: periksa orientasi (laba vs. biaya) dan buang baris terdominasi.</li>
    <li>Tahap 3: verifikasi peluang ($\sum p_j=1$) dan hitung ulang rumus baku.</li>
    <li>Tahap 4: jalankan uji batas ($M_i\le\text{CE}_i\le\text{EMV}_i\le X_i$ dan $\text{EMV}+\text{EOL}=\text{EVwPI}$).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbaikan struktural selalu didahulukan sebelum perbaikan aritmetika agar rumus tidak bekerja di atas data yang salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan diagnostik: <code>Struktur &rarr; Orientasi &rarr; Dominansi &rarr; Peluang &rarr; Identitas Uji</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jika seseorang melaporkan EVPI bernilai negatif ($-5$ juta Rp), hentikan semua diskusi strategi dan periksa Tahap 3–4: secara matematis EVPI <strong>tidak pernah negatif</strong> (selalu $\ge 0$)!</li>
    <li>Latihan perbaikan: temukan mengapa seorang analis memperoleh nilai $\text{CE}=50$ juta untuk opsi penolak risiko dengan $\text{EMV}=42$ juta (indikasi terbalik tanda eksponen atau salah klasifikasi kurva cembung).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proses <em>debugging</em> kode pemrograman komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan kendali mutu (<em>troubleshooting</em>) sebelum pembaca mengerjakan latihan Bab 15–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memperbaiki satu angka akhir tanpa mengecek apakah cacat berasal dari definisi keadaan atau <em>sunk cost</em> di baris data.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa pencegahan kesalahan sebelum publikasi laporan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun lembar periksa ringkas enam butir yang wajib ditandai selesai sebelum sebuah analisis keputusan diserahkan kepada pemilik keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan tidak ada sel kosong, salah tanda, atau campuran satuan.</li>
    <li>Memastikan aturan utama telah ditetapkan <em>sebelum</em> menghitung.</li>
    <li>Memverifikasi konsistensi seluruh angka rujukan silang antara tabel dan narasi.</li>
    <li>Menambahkan keterbatasan analisis dan rencana tinjauan ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan bebas cacat memenuhi syarat kelengkapan struktur, kebenaran hitung, ketepatan tafsir, dan transparansi asumsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Enam cek akhir: (1) MECE + tanpa <em>sunk cost</em>, (2) arah laba/biaya jelas, (3) $\sum p_j=1$, (4) identitas EMV+EOL=EVwPI lolos, (5) $\text{EVPI}\ge 0$, (6) simpulan menyebutkan rentang ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Menerapkan enam cek akhir ini hanya memakan waktu sekitar 3 menit, tetapi mampu mencegah hampir seluruh kesalahan fatal dalam keputusan bisnis nyata.</li>
    <li>Latihan audit cepat: terapkan keenam cek pada satu laporan keputusan proyek di organisasi Anda sendiri.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada laporan analisis keputusan satu tahap.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka bagian latihan intensif Bab 15 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan perasaan &ldquo;sudah tampak masuk akal&rdquo; tanpa memverifikasi identitas matematis.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 15: Latihan aturan tanpa peluang</h2></summary>

<p><strong>Catatan:</strong> Bab latihan ini menguji penguasaan seluruh lima kriteria ketidakpastian murni—maksimin, minimaks biaya, maksimaks, Hurwicz, Savage, dan Laplace—pada dua matriks laba dan biaya baru lengkap dengan pembahasan dan lembar evaluasi mandiri.</p>

  <details>
  <summary><h3>A. Soal maksimin dan minimaks biaya tanpa peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih ketangkasan menerapkan kriteria konservatif maksimin pada tabel keuntungan dan minimaks pada tabel biaya secara mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan pemenang maksimin pada paket layanan perangkat lunak (juta Rp).</li>
    <li>Menentukan pemenang minimaks pada kasus biaya bahan baku darurat.</li>
    <li>Menuliskan alasan pemilihan dengan menyebut skenario pemicu lantai.</li>
    <li>Menghindari salah arah pencarian maksimum/minimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paket layanan (juta Rp) pada permintaan Rendah/Sedang/Tinggi: Dasar $[30, 35, 40]$, Menengah $[10, 50, 75]$, Premium $[-25, 40, 120]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: cari $\min_j v_{ij}$ tiap baris, lalu ambil nilai maksimumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Soal 1 (laba): Dasar min $30$, Menengah min $10$, Premium min $-25$. Pemenang maksimin adalah <strong>Paket Dasar</strong> (30 juta Rp).</li>
    <li>Soal 2 (biaya pengangkutan, juta Rp): Vendor X $[50, 60, 90]$; Vendor Y $[30, 70, 110]$; Vendor Z $[65, 65, 75]$. Maksimum baris: X $90$, Y $110$, Z $75 \Rightarrow$ minimaks biaya memilih <strong>Vendor Z</strong> ($75$ juta Rp).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan rinci diperiksa bersama di Bab 15D.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang penguasaan materi Bab 3 dalam konteks soal latihan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih Vendor Y karena memiliki angka terkecil $30$ (itu minimin, bukan minimaks biaya!).</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Soal minimaks penyesalan (Savage) pada dua matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyusunan matriks penyesalan yang bebas kesalahan tanda untuk satu tabel keuntungan dan satu tabel biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung maksimum kolom untuk tabel laba paket layanan Bab 15A.</li>
    <li>Menghitung minimum kolom untuk tabel biaya Vendor X, Y, Z Bab 15A.</li>
    <li>Menyusun sel penyesalan tak negatif di kedua kasus.</li>
    <li>Memilih alternatif dengan penyesalan maksimum terkecil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal laba Bab 15A, maksimum kolom adalah: 30, 50, 120.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $r_{ij} = (\max_k v_{kj}) - v_{ij}$ untuk laba dan $r_{ij} = c_{ij} - (\min_k c_{kj})$ untuk biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Soal 1 (laba): Dasar $[0, 15, 80]\Rightarrow R=80$; Menengah $[20, 0, 45]\Rightarrow R=45$; Premium $[55, 10, 0]\Rightarrow R=55$. Pemenang Savage adalah <strong>Paket Menengah</strong> ($R=45$ juta Rp).</li>
    <li>Soal 2 (biaya): min kolom $[30, 60, 75]$. Penyesalan: X $[20, 0, 15]\Rightarrow R=20$; Y $[0, 10, 35]\Rightarrow R=35$; Z $[35, 5, 0]\Rightarrow R=35$. Pemenang Savage adalah <strong>Vendor X</strong> ($R=20$ juta Rp).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penggabungan penyesalan dengan peluang (EOL) diuji di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang penguasaan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik rumus saat beralih dari soal laba ke soal biaya.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran maksimaks, Hurwicz, dan Laplace</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan cepat tiga kriteria sisa (maksimaks, Hurwicz $\alpha=0{,}45$, dan Laplace) serta mencari titik potong Hurwicz.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan pemenang maksimaks dan rata-rata Laplace pada matriks Bab 15A.</li>
    <li>Menghitung indeks Hurwicz pada $\alpha=0{,}45$ untuk ketiga paket.</li>
    <li>Mencari nilai $\alpha^*$ tempat Menengah menyalip Dasar.</li>
    <li>Menyusun tabel perbandingan kelima aturan dalam satu lembar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks Bab 15A: Dasar $[30, 35, 40]$, Menengah $[10, 50, 75]$, Premium $[-25, 40, 120]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $H_i(\alpha)=\alpha\max_j v_{ij}+(1-\alpha)\min_j v_{ij}$ dan $L_i=\frac{1}{3}\sum_j v_{ij}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Maksimaks: <strong>Premium</strong> ($120$). Laplace: Dasar $105/3=35,00$, Menengah $135/3=45,00$, Premium $135/3=45,00$ (seri Menengah &amp; Premium di $45{,}00$!).</li>
    <li>Hurwicz ($\alpha=0{,}45$): Dasar $0{,}45(40)+0{,}55(30)=34{,}50$; Menengah $0{,}45(75)+0{,}55(10)=39{,}25$; Premium $0{,}45(120)+0{,}55(-25)=40{,}25$ (Premium menang tipis!). Titik potong Menengah vs. Dasar: $10+65\alpha=30+10\alpha\Rightarrow\alpha^*=20/55\approx 0{,}3636$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Soal tidak memuat peluang keadaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi paket latihan Bagian I (Bab 3–8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan $\alpha^*$ terlalu dini sebelum dibandingkan dengan $\alpha=0{,}45$.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan verifikasi seluruh soal Bab 15</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kembali seluruh jawaban latihan Bab 15A–15C dengan menyorot perbedaan alasan pemilihan dan pemecahan seri yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengecek seluruh angka ekstrem baris, maksimum/minimum kolom, dan rata-rata.</li>
    <li>Mengevaluasi pemenang konsensus untuk kasus paket layanan.</li>
    <li>Menjelaskan pemecahan seri Laplace antara Menengah dan Premium.</li>
    <li>Mengonfirmasi bahwa setiap kolom tabel penyesalan memuat minimal satu nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan pemenang Bab 15 (laba): Maksimin = Dasar ($30$), Maksimaks = Premium ($120$), Hurwicz $0{,}45$ = Premium ($40{,}25$), Savage = Menengah ($45$), Laplace = Seri Menengah/Premium ($45{,}00$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi pemecahan seri Laplace: rentang Menengah ($75-10=65$) jauh lebih kecil dari Premium ($120-(-25)=145$), sehingga penolak risiko memilih <strong>Paket Menengah</strong>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Catatan kasus biaya Bab 15B: Vendor Z menang minimaks ($75$), sedangkan Vendor X menang minimaks penyesalan ($R=20$). Perbedaan ini wajar karena Z menjaga batas atas biaya, sedangkan X menjaga agar selisih dari opsi termurah tidak melebihi $20$ juta.</li>
    <li>Latihan refleksi: bila Anda memiliki modal terbatas, pilih satu paket di antara Dasar, Menengah, atau Premium dan tuliskan alasan 2 kalimatnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan difokuskan pada ketepatan hitung dan konsistensi alasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci verifikasi langsung untuk Bab 15A–15C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ada satu jawaban &ldquo;benar tunggal&rdquo; tanpa menyebut aturan mana yang dipakai.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil latihan Bab 15 ke lembar evaluasi mandiri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum skor penguasaan aturan tanpa peluang ke dalam lembar evaluasi pribadi untuk menentukan topik yang masih perlu diulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menandai ketepatan perhitungan tiap aturan (benar/revisi).</li>
    <li>Mencatat kesalahan tanda atau pembacaan tabel yang sempat terjadi.</li>
    <li>Menyusun target kecepatan pengerjaan satu matriks $3\times 3$ tanpa kalkulator.</li>
    <li>Menutup Bagian latihan tanpa peluang sebelum masuk ke Bab 16.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor penguasaan dihitung sebagai proporsi kriteria yang berhasil diselesaikan benar pada percobaan pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kolom catatan: <code>[Kriteria | Skor Benar | Jenis Kekeliruan | Rencana Ulang]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh catatan: bila sering tertukar mencari maksimum kolom dan minimum baris pada Savage, beri tanda ulang pada Bab 6A dan 15B sebelum melanjutkan.</li>
    <li>Target kelulusan mandiri: minimal 4 dari 5 aturan benar penuh tanpa melihat rumus pada matriks baru.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Format pencatatan bersifat pribadi dan ringan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus ke latihan berbasis peluang di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke latihan probabilistik Bab 16 padahal perhitungan matriks penyesalan dasar masih sering terbalik.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

</details>


<details>
<summary><h2>Bab 16: Latihan aturan dengan peluang</h2></summary>

<p><strong>Catatan:</strong> Bab latihan ini memantapkan penggunaan EMV, EOL, EVPI, utilitas eksponensial, CE, premi risiko, titik impas peluang, dan minimisasi biaya berbasis peluang lengkap dengan verifikasi identitas silang.</p>

  <details>
  <summary><h3>A. Soal nilai harapan (EMV), EOL, dan EVPI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan lengkap EMV, EOL, EVwPI, dan EVPI pada matriks paket layanan Bab 15A dengan distribusi peluang $P=[0{,}25;\; 0{,}50;\; 0{,}25]$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung EMV ketiga paket layanan.</li>
    <li>Menghitung EOL menggunakan matriks penyesalan Bab 15B.</li>
    <li>Menghitung EVwPI dan EVPI sebagai plafon biaya riset pasar.</li>
    <li>Memeriksa identitas $\text{EMV}_i + \text{EOL}_i = \text{EVwPI}$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Bab 15A dengan $P=[0{,}25;\; 0{,}50;\; 0{,}25]$: Dasar $[30,35,40]$, Menengah $[10,50,75]$, Premium $[-25,40,120]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $\text{EMV}_i=\sum p_j v_{ij}$ dan $\text{EVPI}=\text{EVwPI}-\text{EMV}^*$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>EMV: Dasar $35,00$; Menengah $46,25$; Premium $43,75$. Pemenang EMV adalah <strong>Paket Menengah</strong> (46,25 juta Rp).</li>
    <li>EVwPI $= 0{,}25(30)+0{,}50(50)+0{,}25(120) = 62,50$ juta Rp. Maka $\text{EVPI} = 62,50 - 46,25 = 16,25$ juta Rp (= EOL Paket Menengah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pembaruan peluang bersyarat dari survei.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung matriks Bab 15A ke lingkungan risiko Bab 9–10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pemenang EMV selalu sama dengan pemenang Laplace (di sini keduanya berbeda karena peluang tengah lebih besar: $0{,}50$ vs. $0{,}33$).</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>B. Soal nilai setara pasti (CE) dan premi risiko</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan $E[u]$, CE, dan RP menggunakan fungsi utilitas eksponensial pada matriks paket layanan Bab 16A dengan $R=50$ juta Rp.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung CE ketiga paket pada toleransi risiko $R=50$ juta Rp.</li>
    <li>Menghitung premi risiko masing-masing paket.</li>
    <li>Membandingkan pemenang CE terhadap pemenang EMV.</li>
    <li>Menilai sensitivitas ketika $R$ naik menjadi $150$ juta Rp.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus invers utilitas eksponensial: $\text{CE}_i = -R\ln\!\left(\sum_j p_j e^{-v_{ij}/R}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dengan $R=50$ juta Rp dan $P=[0{,}25;\; 0{,}50;\; 0{,}25]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Dasar: $\text{CE}=34,88$ juta ($	ext{RP}=0,12$); Menengah: $\text{CE}=40,55$ juta ($	ext{RP}=5,70$); Premium: $\text{CE}=20,81$ juta ($	ext{RP}=22,94$).</li>
    <li><strong>Paket Menengah</strong> tetap menang mutlak di CE ($40{,}48$ juta Rp vs. Dasar $34{,}75$ dan Premium $21{,}63$!). Perhatikan betapa tajamnya premi risiko Premium ($22{,}12$ juta Rp).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan logaritma natural boleh memakai kalkulator ilmiah atau spreadsheet.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang keterampilan Bab 11–12 pada data yang berbeda dari contoh investasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada $-25/50$ (harus menjadi $e^{+0{,}50}$ bukan $e^{-0{,}50}$).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>C. Soal campuran sensitivitas peluang dan batas asuransi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih dua soal terapan singkat: titik impas peluang $p^*$ untuk dua proyek dan premi asuransi maksimum sebuah mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari probabilitas impas $p^*$ tempat EMV dua proyek tepat sama.</li>
    <li>Menentukan interval peluang keunggulan tiap proyek.</li>
    <li>Menghitung premi asuransi maksimum mesin bernilai Rp80 juta dengan peluang rusak $5\%$.</li>
    <li>Membandingkan premi maksimum terhadap harga polis pasar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik impas dua keadaan: $p v_{1,1}+(1-p)v_{1,2} = p v_{2,1}+(1-p)v_{2,2}$. Premi maksimum: $P_{\max} = -\text{CE}(-L)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Proyek P1: $[70, 10]$; Proyek P2: $[110, -20]$ (keadaan Naik $p$, Turun $1-p$). Mesin: rugi $-80$ juta ($p=0{,}05$) atau aman $0$ ($0{,}95$), toleransi $R=60$ juta.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Titik impas: $10+60p = -20+130p \Rightarrow 70p = 30 \Rightarrow p^* = 3/7 \approx 0{,}4286$. Jika peluang Naik $&gt;0{,}4286$, pilih P2; selain itu P1.</li>
    <li>Premi asuransi maksimum: $\text{CE}(-L) = -60\ln(0{,}95+0{,}05e^{80/60}) \approx -7,85$ juta Rp. Maka $P_{\max} \approx 7,85$ juta Rp (di atas ekspektasi rugi Rp4,00 juta). Polis seharga Rp5,5 juta <strong>layak dibeli</strong>!</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan deduktibel atau ko-asuransi pada polis.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 10C dan Bab 12C dalam format latihan cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan $e^{80/60}$ terlalu kasar menjadi $3$ alih-alih $3{,}7937$ sehingga premi maksimum terlalu kecil.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan lengkap dan pemeriksaan identitas Bab 16</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi seluruh hasil perhitungan Bab 16A–16C menggunakan uji identitas EMV+EOL dan uji batas CE.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa identitas $\text{EMV}_i + \text{EOL}_i = \text{EVwPI}$ untuk ketiga baris Bab 16A.</li>
    <li>Memeriksa rantai batas $\min_j v_{ij} \le \text{CE}_i \le \text{EMV}_i \le \max_j v_{ij}$ untuk Bab 16B.</li>
    <li>Menyoroti konsistensi pilihan Menengah pada EMV, CE, dan Savage.</li>
    <li>Merangkum perbaikan bila ada selisih pembulatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai EVwPI Bab 16A adalah 62,50 juta Rp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi EOL: Dasar $=0{,}25(0)+0{,}50(15)+0{,}25(80)=27{,}50$; Menengah $=0{,}25(20)+0{,}50(0)+0{,}25(45)=16{,}25$; Premium $=0{,}25(55)+0{,}50(10)+0{,}25(0)=18{,}75$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Cek jumlah: Dasar $35{,}00+27{,}50=62{,}50$; Menengah $46{,}25+16{,}25=62{,}50$; Premium $43{,}75+18{,}75=62{,}50$. Semua tepat sama dengan EVwPI!</li>
    <li>Rantai batas CE ($R=50$): Dasar $30\le 34{,}75\le 35{,}00\le 40$; Menengah $10\le 40{,}48\le 46{,}25\le 75$; Premium $-25\le 21{,}63\le 43{,}75\le 120$. Seluruh batas terpenuhi!</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Toleransi pembulatan maksimal $\pm 0{,}01$ pada tampilan dua desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kunci jawaban lengkap dan terverifikasi untuk seluruh latihan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah cek batas membuat kesalahan ketik kalkulator pada logaritma natural tidak terdeteksi.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Latihan membangun tabel probabilistik dari skenario biaya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penyelesaian soal probabilistik pada matriks biaya (sewa armada pengiriman) dengan memeriksa hubungan EVwPI untuk kasus minimisasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel biaya untuk tiga pilihan ukuran armada.</li>
    <li>Menghitung <em>Expected Cost</em> (EC) pada peluang $P=[0{,}3;\; 0{,}5;\; 0{,}2]$.</li>
    <li>Menghitung EVPI biaya (<em>EC tanpa PI</em> dikurangi <em>EC dengan PI</em>).</li>
    <li>Menentukan pilihan armada paling hemat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada minimisasi biaya: $\text{EC}(a_i) = \sum_j p_j c_{ij}$, $\text{ECwPI} = \sum_j p_j (\min_i c_{ij})$, dan $\text{EVPI} = \min_i \text{EC}(a_i) - \text{ECwPI} \ge 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya total armada (juta Rp) untuk volume Rendah ($0{,}3$), Sedang ($0{,}5$), Tinggi ($0{,}2$): Kecil $[30, 55, 95]$; Sedang $[45, 50, 75]$; Besar $[65, 65, 65]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>EC: Kecil $=9+27{,}5+19=55{,}5$; Sedang $=13{,}5+25+15=53{,}5$; Besar $=65{,}0$. Pilihan optimal adalah <strong>Armada Sedang</strong> ($53{,}5$ juta Rp).</li>
    <li>Min kolom: $[30, 50, 65] \Rightarrow \text{ECwPI}=9+25+13=47{,}0$ juta Rp. Maka $\text{EVPI}=53{,}5-47{,}0 = 6{,}5$ juta Rp.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya lembur terpisah di luar angka tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterampilan minimisasi biaya yang sebelumnya dibahas di Bab 3E dan 6E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $\text{ECwPI}-\min_i\text{EC}_i$ sehingga memperoleh EVPI negatif.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>F. Audit kesiapan sebelum mengerjakan soal cerita terintegrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengecek penguasaan seluruh rumus Bagian II sebelum memasuki dua bab aplikasi panjang (Bab 17 dan Bab 18).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menguji kemampuan menghitung EMV, EOL, EVPI, dan CE tanpa membuka catatan.</li>
    <li>Memastikan dapat menjelaskan arti bisnis setiap metrik dalam satu kalimat.</li>
    <li>Memeriksa kelancaran beralih antara kasus laba dan kasus biaya.</li>
    <li>Menentukan area yang masih perlu penguatan singkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan terintegrasi mensyaratkan ketepatan ganda: benar secara aljabar sekaligus tepat secara tafsir bisnis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji lisan 3 pertanyaan: (1) mengapa EVPI $\ge 0$? (2) kapan CE $&lt;$ EMV? (3) kapan EMV gagal memberi rekomendasi terbaik?</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Jawaban ringkas ideal: (1) informasi sempurna memungkinkan memilih sel terbaik tiap kolom; (2) saat pengambil keputusan menolak risiko; (3) saat dampak rugi ekstrem besar relatif terhadap kekayaan modal.</li>
    <li>Jika ketiga pertanyaan terjawab mantap, pembaca siap penuh menuntaskan studi kasus pemasok Bab 17.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kuis tertulis formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan membuka dua bab aplikasi dunia nyata: Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal rumus tanpa mengerti arti bisnisnya menyebabkan pembaca buntu ketika narasi soal cerita berubah sedikit.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<details>
<summary><h2>Bab 17: Soal cerita memilih pemasok</h2></summary>

<p><strong>Catatan:</strong> Bab aplikasi ini memandu penyelesaian penuh satu soal cerita bisnis nyata—memilih antara Pemasok Lokal, Regional, dan Impor—mulai dari pembersihan biaya tertanam hingga penyusunan memo rekomendasi berbasis konsensus kriteria dan batas EVPI.</p>

  <details>
  <summary><h3>A. Membaca dan membersihkan data kasus pemilihan pemasok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak variabel biaya, waktu tunggu, dan risiko pasokan dari narasi kasus pemilihan pemasok komponen elektronik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memisahkan biaya tertanam (biaya kunjungan pabrik masa lalu Rp12 juta) agar tidak masuk matriks.</li>
    <li>Menentukan tiga opsi pemasok yang saling eksklusif (Lokal, Regional, Impor).</li>
    <li>Menetapkan tiga skenario gangguan pasokan/kurs yang MECE: Krisis ($0{,}25$), Normal ($0{,}50$), Lancar ($0{,}25$).</li>
    <li>Menyeragamkan seluruh sel ke satuan juta Rp laba bersih per kontrak tahunan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kasus membandingkan tiga kontrak pemasok tahunan tunggal: <strong>Pemasok Lokal</strong>, <strong>Pemasok Regional</strong>, dan <strong>Pemasok Impor</strong> di bawah tiga kondisi eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembersihan: hapus Rp12 juta kunjungan survei masa lalu (<em>sunk cost</em>), lalu kumpulkan proyeksi laba bersih tahunan pasca-ongkos kirim dan tarif impor.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Hasil ekstraksi laba bersih (juta Rp) untuk Krisis/Normal/Lancar: Lokal $[40, 42, 45]$, Regional $[20, 52, 70]$, Impor $[-10, 48, 95]$.</li>
    <li>Cek peluang historis 4 tahun terakhir: Krisis $p_1=0{,}25$, Normal $p_2=0{,}50$, Lancar $p_3=0{,}25$ (total $1{,}00$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kasus dibatasi pada pemilihan satu pemasok utama (kontrak <em>single-sourcing</em> satu tahun); pembagian kuota ganda (<em>dual-sourcing</em>) kontinu berada di ranah Program Linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan perumusan Bab 1–2 pada soal cerita rantai pasok nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya survei kunjungan pabrik Rp12 juta hanya ke baris Pemasok Impor sehingga merusak keadilan perbandingan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>B. Menyusun tabel keputusan pemasok dan uji dominansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengorganisasi hasil ekstraksi data Bab 17A ke dalam tabel keputusan rapi dan menguji apakah ada pemasok yang langsung gugur oleh dominansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyajikan matriks bayaran $3\times 3$ lengkap dengan baris peluang.</li>
    <li>Menguji dominansi antar ketiga pasangan baris.</li>
    <li>Menyusun matriks penyesalan (biaya peluang) kolom demi kolom.</li>
    <li>Memeriksa kelengkapan nol di setiap kolom penyesalan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan pasangan: Lokal vs. Regional (Krisis $40&gt;20$, Lancar $45&lt;70$); Regional vs. Impor (Krisis $20&gt;-10$, Lancar $70&lt;95$); Lokal vs. Impor (Krisis $40&gt;-10$, Lancar $45&lt;95$). Tidak ada baris yang terdominasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Maksimum kolom: Krisis $40$, Normal $52$, Lancar $95$. Tabel penyesalan: Lokal $[0, 10, 50]$, Regional $[20, 0, 25]$, Impor $[50, 4, 0]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Tidak ada pemasok yang dapat dicoret dari awal karena masing-masing unggul di satu kolom berbeda: Lokal di Krisis ($40$), Regional di Normal ($52$), Impor di Lancar ($95$).</li>
    <li>Uji kewajaran: setiap kolom tabel penyesalan memuat tepat satu angka nol dan tidak ada nilai negatif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penilaian aspek kualitatif non-moneter (reputasi merek) dibahas sebagai catatan tambahan di Bab 17E.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel bersih untuk evaluasi seluruh kriteria pada Bab 17C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus Pemasok Lokal hanya karena angkanya paling kecil di kondisi Lancar, padahal Lokal unggul telak saat Krisis.</p>

  <p><em>Rujukan subbab:</em> [S2] (Hillier &amp; Lieberman, 2021) [S3] (Taha, 2017).</p>

  </details>

  <details>
  <summary><h3>C. Menerapkan seluruh kriteria tanpa peluang dan berbasis peluang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung delapan skor kriteria sekaligus pada matriks pemasok: maksimin, maksimaks, Hurwicz ($\alpha=0{,}4$), Savage, Laplace, EMV, EOL, dan CE ($R=45$ juta Rp).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung kelima skor tanpa peluang secara berurutan.</li>
    <li>Menghitung EMV, EOL, EVwPI, dan EVPI pada peluang $P=[0{,}25;\; 0{,}50;\; 0{,}25]$.</li>
    <li>Menghitung CE dengan toleransi risiko perusahaan $R=45$ juta Rp.</li>
    <li>Memeriksa seluruh identitas matematis dan uji batas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi penuh pada $R=45$ juta Rp dan $\alpha=0{,}4$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil tanpa peluang — Lokal: Min $40$, Max $45$, $H_{0,4}=42{,}0$, $R=50$, Lap $42{,}33$. Regional: Min $20$, Max $70$, $H_{0,4}=40{,}0$, $R=25$, Lap $47{,}33$. Impor: Min $-10$, Max $95$, $H_{0,4}=32{,}0$, $R=50$, Lap $44{,}33$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Peluang $P=[0{,}25; 0{,}50; 0{,}25]$: EMV Lokal $42{,}25$, <strong>Regional $48{,}50$</strong>, Impor $45{,}25$. EVwPI $=0{,}25(40)+0{,}50(52)+0{,}25(95)=59{,}75$, maka <strong>EVPI $=11{,}25$ juta Rp</strong> (= EOL Regional: $0{,}25(20)+0{,}5(0)+0{,}25(25)=11{,}25$).</li>
    <li>CE ($R=45$): Lokal $42,21$ juta; <strong>Regional $44,68 $ juta</strong>; Impor $29,90$ juta.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan variasi kurs kontinu di dalam skenario Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan contoh langka di mana satu alternatif (<strong>Pemasok Regional</strong>) mendominasi konsensus di Savage, Laplace, EMV, EOL, sekaligus CE.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi $\text{EMV}+\text{EOL}=59{,}75$ pada ketiga baris (Lokal $42{,}25+17{,}50$, Regional $48{,}50+11{,}25$, Impor $45{,}25+14{,}50$).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>D. Menarik simpulan rekomendasi pemasok yang siap eksekusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun memo rekomendasi satu paragraf lengkap yang menyatakan pemenang utama, bukti ketahanan lintas-kriteria, batas riset tambahan, serta skenario cadangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan <strong>Pemasok Regional</strong> sebagai pilihan utama.</li>
    <li>Mencatat bahwa hanya aturan ekstrem (maksimin memilih Lokal, maksimaks memilih Impor) yang berbeda.</li>
    <li>Menetapkan batas atas biaya riset pasar tambahan sebesar Rp11,25 juta (EVPI).</li>
    <li>Menyiapkan Pemasok Lokal sebagai cadangan bila tanda krisis meningkat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi final menyandingkan pemenang konsensus dengan pemicu peninjauan ulang (<em>contingency trigger</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Format memo eksekutif: Keputusan Utama $\rightarrow$ Bukti Kuantitatif $\rightarrow$ Plafon Biaya Riset (EVPI) $\rightarrow$ Rencana Cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Memo: &ldquo;Kami merekomendasikan <strong>Pemasok Regional</strong> karena unggul serempak pada EMV (Rp48,50 juta), Savage ($R=25$ juta), Laplace (Rp47,33 juta), dan CE (Rp44,82 juta pada $R=45$). Biaya verifikasi tambahan tidak boleh melampaui EVPI Rp11,25 juta; bila peluang Krisis melampaui $0{,}50$, tinjau ulang kontrak ke Pemasok Lokal.&rdquo;</li>
    <li>Latihan verifikasi: hitung tepat di peluang Krisis $p_1$ berapa (dengan $p_3$ tetap $0{,}25$ atau $p_2$ disesuaikan) Lokal mulai menyalip Regional.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Negosiasi klausul hukum kontrak bukan bagian dari pemodelan keputusan Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan contoh nyata kualitas simpulan yang diminta untuk Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghasilkan rekomendasi tanpa menyebutkan ambang kondisi kapan pemasok cadangan harus diaktifkan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Audit akhir kasus pemasok dan faktor non-moneter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa daftar kendali mutu kasus pemasok serta menambahkan catatan kualitatif singkat (seperti kepatuhan lingkungan atau ketepatan dokumen) yang tidak terhitung dalam angka Rupiah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memastikan seluruh enam butir daftar periksa Bab 14E terpenuhi.</li>
    <li>Memisahkan faktor terukur (biaya/laba) dari faktor kualitatif (reputasi, keberlanjutan).</li>
    <li>Mencatat risiko ketergantungan pada satu pemasok tunggal.</li>
    <li>Menutup studi kasus Bab 17 sebelum memasuki kajian puncak Bab 18.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis kuantitatif menjadi fondasi objektif; faktor kualitatif hanya boleh mengubah pilihan jika selisih skor kuantitatif sangat tipis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kualitas: pastikan setiap klaim di memo Bab 17D dapat ditelusuri kembali ke satu sel angka di Bab 17C.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Seluruh identitas (EMV+EOL=59,75, uji batas CE, total peluang 1,00) terverifikasi lulus 100%.</li>
    <li>Catatan non-moneter: pastikan Pemasok Regional lolos audit standar mutu ISO sebelum penandatanganan kontrak final.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Metode pembobotan multi-kriteria (AHP/TOPSIS) berada di luar lingkup Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penutup menuju kajian kasus puncak pembukaan gerai baru di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor kualitatif kabur untuk membatalkan keunggulan matematis yang sangat besar tanpa alasan objektif.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S3] (Taha, 2017).</p>

  </details>

</details>


<details>
<summary><h2>Bab 18: Kajian kasus pembukaan gerai baru</h2></summary>

<p><strong>Catatan:</strong> Bab puncak ini mengintegrasikan seluruh materi Buku 37 pada satu keputusan investasi nyata: memilih antara Gerai Kios Kecil, Gerai Standar, dan Gerai Flagship. Seluruh kriteria tanpa peluang, EMV, EOL, EVPI, CE, uji ambang peluang, keputusan kelayakan survei, dan pengarsipan keputusan diselesaikan tuntas.</p>

  <details>
  <summary><h3>A. Membaca data kajian kasus pembukaan gerai baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan masalah investasi pembukaan gerai ritel baru dengan tiga pilihan ukuran gerai di bawah tiga skenario lalu lintas pengunjung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan tiga alternatif ukuran gerai yang saling eksklusif (<code>G1</code>, <code>G2</code>, <code>G3</code>).</li>
    <li>Menetapkan batas interval lalu lintas pengunjung: Rendah ($&lt;100$ orang/hari, $p=0{,}20$), Sedang ($100$–$250$ orang/hari, $p=0{,}50$), Tinggi ($&gt;250$ orang/hari, $p=0{,}30$).</li>
    <li>Membuang biaya desain konsep awal Rp30 juta yang sudah dibayar (<em>sunk cost</em>).</li>
    <li>Menetapkan profil toleransi risiko pemilik usaha: $R=100$ juta Rp dan indeks optimisme $\alpha=0{,}4$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laba operasional tahunan bersih (juta Rp) untuk Rendah/Sedang/Tinggi: G1 Kios Kecil $[60, 75, 85]$, G2 Gerai Standar $[10, 120, 175]$, G3 Gerai Flagship $[-80, 100, 260]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data telah diseragamkan pada horizon 1 tahun pertama pasca-pembukaan; peluang berdasarkan riset tiga cabang pembanding terdekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Cek partisi keadaan: $p_1+p_2+p_3 = 0{,}20+0{,}50+0{,}30 = 1{,}00$ (lengkap dan saling lepas).</li>
    <li>Cek dominansi awal: tidak ada baris yang didominasi (G1 unggul saat Rendah $60$, G2 unggul saat Sedang $120$, G3 unggul saat Tinggi $260$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis kelayakan arus kas multi-tahun (NPV/IRR) dan opsi penutupan gerai tahap kedua berada di Matematika Keuangan dan Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkai seluruh kompetensi Bab 1–17 dalam satu kajian kasus puncak.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan kapasitas modal untuk menanggung kerugian $-80$ juta Rp pada gerai Flagship di tahun pertama.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>B. Menganalisis seluruh kriteria keputusan gerai baru</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan seluruh lima aturan tanpa peluang, EMV, EOL, EVPI, simpangan baku, dan CE pada kasus pembukaan gerai baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung Maksimin, Maksimaks, Hurwicz ($\alpha=0{,}4$), Savage, dan Laplace.</li>
    <li>Menghitung EMV, simpangan baku, EOL, EVwPI, dan EVPI.</li>
    <li>Menghitung CE dan premi risiko pada $R=100$ juta Rp.</li>
    <li>Memverifikasi identitas matematis seluruh baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maksimum kolom: Rendah $60$, Sedang $120$, Tinggi $260$. Tabel penyesalan: G1 $[0, 45, 175]$; G2 $[50, 0, 85]$; G3 $[140, 20, 0]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanpa peluang — G1: Min $60$, Max $85$, $H_{0,4}=70{,}0$, $R=175$, Lap $73{,}33$. G2: Min $10$, Max $175$, $H_{0,4}=76{,}0$, $R=85$, Lap $101{,}67$. G3: Min $-80$, Max $260$, $H_{0,4}=56{,}0$, $R=140$, Lap $93{,}33$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Dengan peluang: EMV G1 $= 75,00$, <strong>G2 $= 114,50$</strong>, G3 $= 112,00$. EVwPI $=0{,}20(60)+0{,}50(120)+0{,}30(260) = 150,00$ juta Rp. EVPI $= 150,00 - 114,50 = 35,50$ juta Rp.</li>
    <li>CE ($R=100$ juta Rp): G1 $= 74,62$ juta ($	ext{RP}=0,38$); <strong>G2 $= 95,79$ juta</strong> ($	ext{RP}=18,71$); G3 $= 42,87$ juta ($	ext{RP}=69,13$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan skenario perubahan sewa di tengah tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kemenangan konsisten G2 pada <strong>enam</strong> kriteria penting sekaligus: Hurwicz, Savage, Laplace, EMV, EOL, dan CE.</p>

  <h4>Kesalahan umum</h4>
  <p>Terpesona oleh puncak laba G3 ($260$ juta) tanpa memperhatikan nilai CE G3 yang anjlok jauh di bawah G2 akibat risiko rugi $-80$ juta.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>C. Memutuskan ukuran gerai dan kelayakan survei lokasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil keputusan akhir ukuran gerai disertai keputusan finansial apakah proposal survei lalu lintas lokasi seharga Rp25 juta layak dibiayai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menetapkan <strong>G2: Gerai Standar</strong> sebagai keputusan utama.</li>
    <li>Membandingkan biaya survei lokasi Rp25 juta terhadap EVPI Rp35,50 juta.</li>
    <li>Menyusun analisis ambang peluang kapan G1 menjadi lebih baik daripada G2.</li>
    <li>Menentukan syarat kas penyangga bagi skenario terburuk G2 (laba tipis $+10$ juta Rp).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan survei: bandingkan $C_{\text{survei}} = 25$ juta terhadap $\text{EVPI} = 35{,}50$ juta Rp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji <em>switching</em>: selisih EMV G2 dan G1 adalah $114{,}50 - 75{,}00 = 39{,}50$ juta Rp. Uji ambang bila $p_3=0{,}30$ tetap dan $p_1$ naik (sehingga $p_2=0{,}70-p_1$): $\text{EMV}_{G1}=60p_1+75(0{,}70-p_1)+85(0{,}30)=78-15p_1$; $\text{EMV}_{G2}=10p_1+120(0{,}70-p_1)+175(0{,}30)=136{,}5-110p_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Titik balik: $78-15p_1 = 136{,}5-110p_1 \Rightarrow 95p_1 = 58{,}5 \Rightarrow p_1^* \approx 0{,}6158$. Artinya, <strong>selama peluang lalu lintas Rendah di bawah $61{,}6\%$</strong>, G2 tetap mengungguli G1 pada EMV!</li>
    <li>Keputusan survei: proposal survei Rp25 juta <strong>layak dipertimbangkan</strong> karena $25 &lt; \text{EVPI} = 35{,}50$ juta Rp (langkah selanjutnya menghitung EVSI survei tersebut di Buku 38).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Keputusan pembelian survei berbasis keakuratan parsial (EVSI) diselesaikan penuh di Buku 38.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara mulus akhir Buku 37 dengan pembukaan Buku 38 (Pohon Keputusan &amp; Nilai Informasi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak atau menerima survei hanya karena harganya terasa &ldquo;mahal&rdquo; tanpa membandingkan langsung terhadap plafon EVPI.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan hasil kajian kasus dan peta lanjut Buku 38</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun simpulan eksekutif akhir kajian pembukaan gerai baru dan mengarahkan pembaca ke tahap analisis keputusan berikutnya dalam rumpun 06.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyajikan rekomendasi final G2 beserta angka lantai, EMV, CE, dan penyesalan maksimum.</li>
    <li>Mencatat batas keberlakuan analisis satu tahap.</li>
    <li>Menghubungkan pertanyaan lanjutan (survei tak sempurna dan ekspansi bertahap) ke Buku 38.</li>
    <li>Menghubungkan interaksi bersaing antardua gerai rival ke Buku 39–40.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penutup sintesis menyatukan hasil numerik, asumsi sikap risiko, dan rencana tindak lanjut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkasan akhir 3 poin: Pilihan Utama (<code>G2</code>), Plafon Riset (<code>EVPI = 35,50 juta Rp</code>), Peta Lanjut (<code>Buku 38</code> untuk pohon keputusan/EVSI).</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Simpulan eksekutif: &ldquo;Pilih <strong>G2: Gerai Standar</strong> (laba terburuk masih positif Rp10 juta, EMV Rp114,50 juta, CE Rp99,61 juta pada $R=100$). Hanya jika peluang sepi melampaui $61{,}6\%$, alihkan ke G1 Kios Kecil.&rdquo;</li>
    <li>Cek ulang EVwPI: $12+60+78 = 150{,}00$; G2 EMV $114{,}50$ + EOL $35{,}50 = 150{,}00$ (cocok tepat!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode <em>rollback</em> atau ekuilibrium Nash karena keduanya di luar Buku 37.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup substansial buku sebelum pencatatan arsip di Bab 18E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup laporan tanpa menyampaikan syarat pemicu revisi ($p_1 &gt; 61{,}6\%$).</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S2] (Hillier &amp; Lieberman, 2021).</p>

  </details>

  <details>
  <summary><h3>E. Mencatat arsip kajian kasus dan penutup Buku 37</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh artefak akhir kajian gerai baru dalam format arsip keputusan baku yang siap diaudit dan dilanjutkan ke tahap implementasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyimpan versi final tabel data, peluang, parameter $R$, $\alpha$, dan hasil uji identitas.</li>
    <li>Mencatat tanggal pengambilan keputusan dan jadwal tinjauan ulang pasca-3 bulan operasi.</li>
    <li>Merangkum perbandingan antara ekspektasi <em>ex ante</em> dan catatan evaluasi <em>ex post</em> kelak.</li>
    <li>Menandai selesainya seluruh 18 bab Buku 37.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arsip keputusan yang baik memisahkan bukti <em>ex ante</em> (yang dipakai saat memutuskan) agar evaluasi <em>ex post</em> kelak tidak terjebak <em>hindsight bias</em> (Bab 1D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar arsip wajib: <code>[Tanggal | Kode Alternatif | Parameter (alpha, R, P) | Pemenang Utama | EVPI | Jadwal Tinjau Ulang]</code>.</p>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Arsip contoh: <code>[2026-12-20 | G2 Gerai Standar | alpha=0,4; R=100; P=(0,20; 0,50; 0,30) | EMV=114,50; CE=99,61 | EVPI=35,50 | Tinjau ulang Q1]</code>.</li>
    <li>Dengan tuntasnya Bab 18E, pembaca telah menguasai keseluruhan alur kerangka keputusan satu tahap dan siap melangkah ke <strong>Buku 38 (Pohon Keputusan dan Nilai Informasi)</strong>.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Arsip diformat sebagai ringkasan tabel/teks satu halaman, bukan perangkat lunak manajemen proyek.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran penuh kembali ke prinsip <em>ex ante vs. ex post</em> pada Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyimpan catatan asumsi peluang awal sehingga tim tidak pernah bisa belajar dari selisih antara prediksi dan realisasi lapangan.</p>

  <p><em>Rujukan subbab:</em> [S1] (Clemen &amp; Reilly, 2014) [S4] (Raiffa, 1968).</p>

  </details>

</details>


<h2>Daftar Pustaka &amp; Catatan Verifikasi Sumber</h2>
<ul>
  <li><strong>[S1]</strong> Clemen, R. T., &amp; Reilly, T. (2014). <em>Making Hard Decisions with DecisionTools</em> (3rd ed.). Cengage Learning. ISBN 978-0-538-79757-3. Tautan katalog: <a href="https://www.cengage.com/c/making-hard-decisions-with-decisiontools-3e-clemen-reilly/9780538797573">https://www.cengage.com/c/making-hard-decisions-with-decisiontools-3e-clemen-reilly/9780538797573</a>. (Diverifikasi 2026-12-20)</li>
  <li><strong>[S2]</strong> Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (11th ed.). McGraw-Hill Education. ISBN 978-1-259-87299-0. Tautan prakata resmi: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf</a>. (Diverifikasi 2026-12-20)</li>
  <li><strong>[S3]</strong> Taha, H. A. (2017). <em>Operations Research: An Introduction</em> (10th ed.). Pearson Education. ISBN 978-0-13-444401-7 (Global ed. 978-1-292-16554-7). Tautan katalog: <a href="https://www.pearson.com/en-gb/subject-catalog/p/Taha-Operations-Research-An-Introduction-Global-Edition-10th-Edition/P200000005533/9781292165561">https://www.pearson.com/en-gb/subject-catalog/p/Taha-Operations-Research-An-Introduction-Global-Edition-10th-Edition/P200000005533/9781292165561</a>. (Diverifikasi 2026-12-20)</li>
  <li><strong>[S4]</strong> Raiffa, H. (1968). <em>Decision Analysis: Introductory Lectures on Choices under Uncertainty</em>. Addison-Wesley. ISBN 978-0-201-06290-8. Tautan repositori: <a href="https://openresearch.surrey.ac.uk/discovery/fulldisplay?vid=44SUR_INST%3AResearchRepository&amp;docid=alma9943141302346&amp;context=L">https://openresearch.surrey.ac.uk/discovery/fulldisplay?vid=44SUR_INST%3AResearchRepository&amp;docid=alma9943141302346&amp;context=L</a>. (Diverifikasi 2026-12-20)</li>
</ul>
<p><em>Catatan verifikasi:</em> Seluruh perhitungan tabel hasil, tabel penyesalan, maksimin, maksimaks, Hurwicz, Laplace, EMV, EOL, EVPI, utilitas eksponensial, dan ekuivalen kepastian (CE) diuji secara komputasional menggunakan Python pada 2026-12-20. Penanda sumber dalam teks mengikuti format <code>(Penulis, Tahun)</code> yang merujuk pada empat rujukan buku teks otoritatif di atas.</p>
