<h1>Blueprint Buku 24 — Blok Ukur dan Interferometri: Jejak Ketelitian Panjang</h1>

<p><strong>Bidang:</strong> 02 — Teknik Mesin<br>
<strong>Cabang:</strong> Teknik Produksi dan Manufaktur<br>
<strong>Rumpun:</strong> Metrologi dan Inspeksi Teknik<br>
<strong>Nomor / Berkas:</strong> Buku 24 — <code>Blueprint Buku 24.md</code><br>
<strong>Judul:</strong> Blok Ukur dan Interferometri: Jejak Ketelitian Panjang<br>
<strong>Target Pembaca:</strong> Teknisi kalibrasi laboratorium, insinyur metrologi, inspektur mutu senior, pengelola ruang inspeksi iklim terkontrol, dan mahasiswa teknik mesin.<br>
<strong>Ringkasan Struktur:</strong> 18 bab, 91 subbab (variasi 5–6 subbab per bab; masing-masing memuat 7 label Brief wajib dan 1 label opsional <em>Kesalahan umum</em> berurutan).</p>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas standar panjang blok ukur (<em>gauge block / slip gauge</em>) sesuai ISO 3650:1998 (dikonfirmasi 2025) dan perbandingannya terhadap ASME B89.1.9-2023, teknik <em>wringing</em> dan uji <em>optical flat</em>, komparator mekanik/LVDT, perawatan dan stabilitas artefak, kalibrasi pembanding 5 titik beserta anggaran ketidakpastiannya, dasar interferometri optik (metode fraksi berlebih, koreksi fasa, indeks bias udara), laser interferometer untuk kalibrasi mesin CNC, tata ruang iklim terkontrol, keterlacakan nasional Indonesia (SNSU-BSN/KAN), serta artefak khusus (<em>ring gauge</em>, <em>length bar</em>, <em>step gauge</em>). TIDAK membahas alat ukur bengkel harian (milik Buku 22), TIDAK membahas teori ketidakpastian umum mendalam (milik Buku 23), TIDAK membahas kekasaran permukaan (milik Buku 25), serta TIDAK membahas perancangan optik teoretis.</p>

<details>
<summary><h2>Bab 1: Kedudukan Blok Ukur dalam Rantai Keterlacakan Panjang</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan peran artefak blok ukur sebagai jembatan utama antara definisi meter SI dan alat ukur bengkel.</p>
  <details>
  <summary><h3>A. Definisi Panjang Blok Ukur Menurut ISO 3650:1998</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan definisi resmi panjang pusat dan penyertaan satu lapisan film wringing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan definisi panjang blok ukur sesuai ISO 3650:1998 beserta kondisi acuannya.</p>
  <h4>Poin bahasan</h4><p>Panjang pusat ($l_c$); penyertaan satu film <em>wringing</em>; rentang nominal $0{,}5$–$1.000\,\text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Blok ukur (gauge block / slip gauge)</em>: standar panjang material berbentuk prisma persegi panjang dengan dua muka ukur datar sejajar yang dapat ditempelkan (<em>wrung</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisi ISO 3650: panjang diukur tegak lurus dari titik pada muka bebas ke pelat bantu datar sejenis yang di-<em>wring</em> pada muka lawannya, pada $20\,^{\circ}\text{C}$ dan $101.325\,\text{Pa}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lima blok ukur yang disusun saling <em>wring</em> menghasilkan panjang gabungan sama dengan jumlah nominalnya tanpa koreksi tebal film. Latihan: sebutkan dua alasan mengapa definisi ini menyertakan satu lapisan <em>wringing</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alat ukur bengkel harian seperti kaliper dan mikrometer (milik Buku 22).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi seluruh Bab 2–18 dan prasyarat kalibrasi pembanding Bab 8. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang blok ukur hanya jarak bebas antara dua muka tanpa memperhitungkan film <em>wringing</em>.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi Acuan Standar: Suhu 20 °C dan Tekanan 101.325 Pa</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan alasan standar ISO 1 menetapkan suhu referensi dimensi $20\,^{\circ}\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dampak deviasi suhu $1\,^{\circ}\text{C}$ terhadap blok baja panjang $100\,\text{mm}$.</p>
  <h4>Poin bahasan</h4><p>Suhu acuan ISO 1 ($20\,^{\circ}\text{C}$); tekanan atmosfer standar ($101.325\,\text{Pa}$); koefisien muai baja ($\approx 11{,}5\,\mu\text{m}/(\text{m}\cdot^{\circ}\text{C})$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Suhu acuan metrologi</em>: suhu standar tunggal tempat panjang nominal dan nilai sertifikat blok ukur berlaku sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung deviasi: $\Delta L = L \cdot \alpha \cdot (T - 20)$. Pada $L=100\,\text{mm}$ dan $T=21\,^{\circ}\text{C}$, $\Delta L = 1{,}15\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selisih $1{,}15\,\mu\text{m}$ sudah hampir empat kali batas penyimpangan Grade 0 untuk blok $100\,\text{mm}$. Latihan: hitung deviasi untuk blok baja $50\,\text{mm}$ pada $22\,^{\circ}\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi tekanan atmosfer untuk blok padat umumnya dapat diabaikan pada kondisi ruang normal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat ruang kalibrasi Bab 14 dengan ketidakpastian suhu Buku 23. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengalibrasi blok Grade 0 di ruangan bengkel bersuhu $26\,^{\circ}\text{C}$ tanpa koreksi termal.</p>
  </details>
  <details>
  <summary><h3>C. Piramida Keterlacakan: Interferometri ke Lantai Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana panjang diwariskan dari cahaya laser ke kaliper produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan hierarki Grade K → Grade 0 → Grade 1 → Grade 2.</p>
  <h4>Poin bahasan</h4><p>Standar primer panjang (interferometri laser); kalibrasi Grade K; transfer komparator mekanik ke Grade 0, 1, dan 2.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Rantai transfer panjang</em>: urutan kalibrasi berjenjang dari pengukuran interferometri langsung menuju pembandingan mekanik rutin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip transfer: blok acuan harus memiliki kelas ketelitian sama atau lebih tinggi dari blok yang dikalibrasi (misal K mengkalibrasi 0; 0/K mengkalibrasi 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laboratorium nasional mengkalibrasi Grade K dengan interferometer laser, lalu pabrik mengkalibrasi set Grade 1 terhadap Grade 0 memakai komparator. Latihan: gambarkan 4 tingkat piramida panjang di pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Teori umum rantai keterlacakan dan sertifikat dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan kelas akurasi Bab 2 dan metode interferometri Bab 10. Sumber: [S1] ISO 3650:1998 (Axiospec 2026); [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu set blok ukur Grade 2 sebagai standar acuan untuk mengkalibrasi set Grade 1.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Panjang Pusat ($l_c$) dan Variasi Panjang ($v$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ukuran nominal titik tengah dari ketidaksejajaran muka ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan penyimpangan batas ($t_e$) dan toleransi variasi panjang ($t_v$) sesuai ISO 3650.</p>
  <h4>Poin bahasan</h4><p>Limit deviasi $t_e$ (penyimpangan di titik mana pun); toleransi variasi $t_v = l_{\max} - l_{\min}$ pada muka ukur.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Limit deviation</em> ($t_e$): batas maksimum selisih panjang blok terhadap nilai nominalnya. <em>Variation in length</em> ($t_v$): selisih antara panjang terbesar dan terkecil hasil ukur lima titik pada muka ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 5 titik (tengah + empat sudut): hitung $v = l_{\max} - l_{\min}$; pastikan setiap titik masih berada di dalam $\pm t_e$ dan $v \le t_v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok $25\,\text{mm}$ dengan bacaan lima titik $25{,}00010; 25{,}00012; 25{,}00008; 25{,}00015; 25{,}00011\,\text{mm}$ memiliki $v=0{,}07\,\mu\text{m}$. Latihan: tentukan $l_c$ dan $v$ untuk seri lima titik yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengukuran kekasaran mikroskopis permukaan (milik Buku 25).</p>
  <h4>Keterkaitan</h4><p>Dasar evaluasi lulus-tolak blok ukur pada Bab 8. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur satu titik tengah blok lalu mengabaikan kemiringan/keausan di keempat sudutnya.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 24 dalam Rumpun Metrologi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan terhadap buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan cakupan Buku 24 dari Buku 22, 23, 25, dan 28.</p>
  <h4>Poin bahasan</h4><p>Fokus Buku 24: blok ukur, <em>wringing</em>, komparator mekanik, dan pengantar interferometri optik panjang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Batas disiplin</em>: pemetaan jelas agar tidak terjadi tumpang tindih dengan teori ketidakpastian umum (Buku 23) maupun optik geometris teoretis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Buku 22 untuk alat bengkel harian, Buku 23 untuk GUM, Buku 24 untuk standar panjang &amp; interferometri, dan Buku 25 untuk kekasaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mengkalibrasi <em>dial bore gauge</em> dengan blok ukur dalam <em>holder</em>, prosedur penumpukan blok ada di Buku 24 sementara perhitungan $U$ merujuk Buku 23. Latihan: klasifikasikan tiga aktivitas ruang ukur ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain laser atau pembuatan cermin interferometrik.</p>
  <h4>Keterkaitan</h4><p>Membuka struktur 18 bab Buku 24. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan buku ini sebagai panduan perancangan optik presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kelas Ketelitian Blok Ukur: ISO 3650 dan ASME B89.1.9</h2></summary>
<p><strong>Catatan:</strong> Mengenali kode penandaan, material, serta tabel perbandingan batas toleransi antar-standar internasional.</p>
  <details>
  <summary><h3>A. Empat Kelas ISO 3650: Grade K, 0, 1, dan 2</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peruntukan praktis setiap kelas dari laboratorium primer hingga bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kelas blok ukur yang sesuai untuk fungsi laboratorium, ruang inspeksi, dan bengkel.</p>
  <h4>Poin bahasan</h4><p>Grade K (kalibrasi/referensi interferometri); Grade 0 (inspeksi presisi/acuan lab); Grade 1 (ruang inspeksi &amp; penyetelan); Grade 2 (penggunaan bengkel umum).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Penandaan grade ISO 3650</em>: huruf <code>K</code> untuk kalibrasi, <code>0</code> untuk Grade 0, strip tunggal <code>-</code> untuk Grade 1, dan strip ganda <code>=</code> untuk Grade 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: pilih Grade K untuk acuan interferometri; Grade 0 untuk mengkalibrasi mikrometer/komparator presisi; Grade 1/2 untuk menyetel <em>bore gauge</em> dan verifikasi rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik komponen otomotif menggunakan Grade 0 sebagai master ruang kalibrasi dan Grade 1 sebagai blok kerja harian. Latihan: tentukan grade tepat untuk tiga kebutuhan pabrik berbeda.</p>
  <h4>Batas Cakupan</h4><p>Nilai numerik penuh untuk seluruh rentang 0,5–1.000 mm wajib dirujuk pada tabel resmi ISO 3650.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta piramida keterlacakan Bab 1C. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai blok ukur Grade K yang mahal langsung untuk menyetel mesin bubut di bengkel kotor.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan dengan Standar ASME B89.1.9-2023</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kesetaraan dan perbedaan penamaan antara ISO dan Amerika Serikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kelas ASME (<code>K, 00, 0, AS-1, AS-2</code>) terhadap standar ISO.</p>
  <h4>Poin bahasan</h4><p>Istilah AS <em>gage block</em> vs ISO <em>gauge block</em>; perbedaan batas deviasi dan keberadaan Grade 00 pada ASME.</p>
  <h4>Definisi &amp; notasi</h4><p><em>ASME B89.1.9-2023</em>: standar AS untuk blok ukur yang memakai lima kelas ketelitian (<code>K, 00, 0, AS-1, AS-2</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Padanan praktis: ISO K $\approx$ ASME K; ISO 0 $\approx$ ASME 0 (atau 00 untuk tuntutan lebih ketat); ISO 1 $\approx$ ASME AS-1; ISO 2 $\approx$ ASME AS-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gambar teknik dari pemasok AS menyebut 'AS-1 gage block' — setara kelas kerja inspeksi presisi seperti ISO Grade 1. Latihan: periksa apakah pemasok Anda menyertakan sertifikat berdasarkan ISO 3650 atau ASME B89.1.9.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi angka limit eksak di sertifikat bila ada sengketa lintas standar.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah beli set blok ukur impor. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap 'Grade 0' di semua brosur di seluruh dunia memiliki tabel toleransi yang persis identik.</p>
  </details>
  <details>
  <summary><h3>C. Material Blok Ukur: Baja Paduan, Karbida, dan Keramik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketahanan aus, koefisien muai, dan karakteristik wringing tiga material utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih material blok ukur berdasarkan frekuensi pakai dan jenis benda kerja.</p>
  <h4>Poin bahasan</h4><p>Baja karbon tinggi/paduan ($\alpha\approx 11{,}5\times 10^{-6}\,^{\circ}\text{C}^{-1}$); tungsten karbida (sangat tahan aus, $\alpha\approx 4{,}5$–$5{,}5\times 10^{-6}$); keramik zirkonia (bebas karat, non-magnetik).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Stabilitas dimensi</em>: kemampuan material blok ukur mempertahankan panjangnya dalam jangka panjang tanpa perubahan fasa metalurgi atau korosi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Trade-off: baja paling ekonomis &amp; cocok dengan benda baja (efek muai sama); karbida &amp; keramik ideal sebagai blok pelindung (<em>wear block</em>) untuk pemakaian intensif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gunakan sepasang <em>wear block</em> karbida $1\,\text{mm}$ di kedua ujung susunan blok baja agar muka blok baja mahal tidak cepat tergores. Latihan: pilih material optimal untuk ruang lembap dekat proses kimia.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi perlakuan panas pembuatan blok (Bidang Material).</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung pada koreksi suhu diferensial Bab 9. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengoreksi perbedaan koefisien muai saat memakai blok karbida untuk mengkalibrasi alat baja di luar suhu $20\,^{\circ}\text{C}$.</p>
  </details>
  <details>
  <summary><h3>D. Ukuran Set Standar (M-47, M-87, M-112) dan Seri Nominal</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kombinasi langkah 0,001 mm hingga 100 mm dibentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kombinasi blok paling sedikit untuk membentuk panjang target tertentu.</p>
  <h4>Poin bahasan</h4><p>Set metrik umum: 47 buah, 87 buah, dan 112 buah; blok pelindung ($1$ atau $2\,\text{mm}$); langkah $1{,}001$–$1{,}009\,\text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Susunan minimum</em>: prinsip memakai jumlah blok sesedikit mungkin untuk mengurangi akumulasi ketidakpastian dan kesalahan <em>wringing</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma rakit dari digit paling kanan: hapus angka desimal paling kecil dulu (misal $0{,}003\to 1{,}003\,\text{mm}$), lalu $0{,}04\to 1{,}04\,\text{mm}$, lalu $0{,}5$, lalu sisa bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyusun $47{,}643\,\text{mm}$ dari set M-112: ambil $1{,}003$ (sisa $46{,}64$) → $1{,}14$ (sisa $45{,}5$) → $15{,}5$ (sisa $30{,}0$) → $30{,}0$ (sisa $0$). Total hanya 4 blok! Latihan: susun $63{,}278\,\text{mm}$ dengan sesedikit mungkin blok.</p>
  <h4>Batas Cakupan</h4><p>Ketersediaan seri pecahan bergantung isi aktual kotak set.</p>
  <h4>Keterkaitan</h4><p>Langkah wajib sebelum teknik <em>wringing</em> Bab 3. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 8 blok kecil untuk membuat panjang yang sebenarnya bisa dicapai dengan 3 blok.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Penandaan dan Posisi Tumpuan Airy/Bessel (>100 mm)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penandaan wajib pada blok ukur berukuran panjang agar tidak melendut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan penopang di posisi $0{,}211\,L$ dari ujung pada blok ukur $>100\,\text{mm}$.</p>
  <h4>Poin bahasan</h4><p>Blok $\le 100\,\text{mm}$ (diukur vertikal); blok $>100\,\text{mm}$ (diukur horizontal di sisi sempit, ditopang $0{,}211\,L$ dari kedua muka ukur).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Titik tumpuan Airy</em> ($0{,}211\,L$): dua posisi simetris di sepanjang batang yang membuat kedua muka ujung tetap sejajar satu sama lain akibat lenturan berat sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak tumpuan dari tiap ujung: $x = 0{,}211 \times L$. Pada blok panjang, tanda posisi ini sudah terukir permanen di sisi samping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk blok ukur $500\,\text{mm}$, posisi tumpuan berada pada $0{,}211\times 500 = 105{,}5\,\text{mm}$ dari masing-masing ujung. Latihan: hitung posisi tumpuan untuk blok $250\,\text{mm}$ dan $1.000\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi elastisitas balok berada di Mekanika Bahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penyiapan alat di Bab 8. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan blok ukur panjang $500\,\text{mm}$ hanya di tengah atau di kedua ujung ekstremnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Seni dan Fisika Teknik Wringing Blok Ukur</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan gaya adhesi molekuler, prosedur penempelan yang aman, dan pemeriksaan kualitas permukaan dengan optical flat.</p>
  <details>
  <summary><h3>A. Mekanisme Gaya Adhesi pada Wringing</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua muka ultra-halus saling menempel erat tanpa lem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut peran gaya molekuler dan lapisan film minyak tipis.</p>
  <h4>Poin bahasan</h4><p>Gaya van der Waals, tegangan permukaan lapisan film nanometer, dan kehalusan muka.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Wringing</em>: sifat muka ukur blok yang saling melekat akibat gaya molekuler dan film ultra-tipis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: permukaan kering sempurna yang terlalu kasar tidak akan melekat; terlalu basah menggelembungkan film.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua blok baja yang di-<em>wring</em> baik mampu menahan berat beberapa kilogram dalam posisi menggantung. Latihan: jelaskan mengapa goresan kecil (<em>burr</em>) mencegah <em>wringing</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika kuantum gaya van der Waals.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung praktik Bab 3B–C. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap blok yang 'lengket karena kotoran kental' sudah mengalami wringing benar.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Langkah demi Langkah Wringing yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan teknik silang-putar sesuai panduan NPL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan <em>wringing</em> tanpa menggores muka ukur.</p>
  <h4>Poin bahasan</h4><p>Bersihkan dengan pelarut → keringkan → silangkan $90^{\circ}$ → tekan ringan → putar sejajar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Prosedur silang-putar</em>: metode menggeser dan memutar blok hingga terasa cengkeraman merata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan selalu di atas kain bersih/bantalan rendah agar jika terjatuh tidak membentur meja granit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jangan menekan lurus dari atas ke bawah karena udara terjebak. Latihan: praktikkan <em>wringing</em> dua blok baja $10\,\text{mm}$ dan $20\,\text{mm}$ di atas kain lembut.</p>
  <h4>Batas Cakupan</h4><p>Jangan memaksa bila terasa hambatan kasar/pasir.</p>
  <h4>Keterkaitan</h4><p>Diterapkan di seluruh perakitan blok Bab 4–8. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menggeser blok lurus memanjang dengan tenaga besar sehingga menimbulkan goresan sejajar.</p>
  </details>
  <details>
  <summary><h3>C. Uji Wringing dengan Optical Flat</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kerataan kontak melalui pola warna dan abu-abu seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kontak baik (abu-abu merata) dari celah udara (warna pelangi/fringe).</p>
  <h4>Poin bahasan</h4><p>Kaca datar optik (<em>optical flat</em>); warna abu-abu merata vs garis terang berwarna.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Optical flat</em>: kaca kuarsa datar berketelitian sepersekian panjang gelombang cahaya untuk inspeksi visual kerataan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilan wringing sempurna: seluruh bidang kontak tampak abu-abu merata tanpa bercak warna terang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bercak kuning/biru di sudut menandakan adanya geram atau keausan lokal sehingga blok harus dibersihkan atau diasah (<em>stoning</em>). Latihan: jelaskan arti 3 garis fringe lengkung di tepi blok.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan panjang gelombang interferensi dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang pemeriksaan awal sebelum kalibrasi. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan blok dengan bercak pelangi terang untuk mengkalibrasi komparator presisi.</p>
  </details>
  <details>
  <summary><h3>D. Batas Waktu Penyimpanan Susunan Wringing</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pengelasan dingin (<em>cold welding</em>) dan korosi kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa susunan blok wajib dipisahkan seusai sesi ukur.</p>
  <h4>Poin bahasan</h4><p>Risiko korosi celah dan pelekatan permanen bila dibiarkan lebih dari beberapa jam.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Batas durasi wring</em>: aturan melepas seluruh blok setelah pekerjaan selesai (maksimal 1 hari kerja).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah dipisahkan, bersihkan dengan pelarut dan lapisi tipis minyak anti-karat sebelum masuk kotak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: susunan blok baja yang dibiarkan menempel dua minggu di ruang lembap dapat berkarat menyatu dan rusak permanen. Latihan: buat SOP penyimpanan akhir shift.</p>
  <h4>Batas Cakupan</h4><p>Blok keramik tahan korosi namun tetap disarankan dipisahkan.</p>
  <h4>Keterkaitan</h4><p>Menjaga umur pakai aset kalibrasi (Bab 5). Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tumpukan blok ukur dalam keadaan masih menempel di lemari selama berbulan-bulan.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Geram dan Kerusakan Tepi dengan Batu Halus</h3></summary>
  <p><strong>Catatan:</strong> Menangani cacat kecil tepi agar tidak menggores blok lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas perbaikan mandiri (<em>deburring stone</em>) vs afkir blok.</p>
  <h4>Poin bahasan</h4><p>Penggunaan batu Arkansas/keramik ultra-halus hanya pada tepi kasar, bukan untuk mengasah rata seluruh muka.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Deburring stone</em>: batu datar khusus untuk meratakan tonjolan mikroskopis akibat benturan kecil di tepi blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser blok di atas batu yang sedikit berpelumas dengan gerakan memutar lembut tanpa tenaga tekan berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tonjolan setinggi $0{,}5\,\mu\text{m}$ di tepi blok langsung membuat wringing gagal; setelah dihilangkan hati-hati blok kembali menempel halus. Latihan: sebutkan kapan blok harus dipensiunkan bukan di-<em>stone</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan proses <em>lapping</em> pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemeliharaan blok ukur Bab 5. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menggosok muka ukur blok secara agresif sehingga mengubah panjang nominalnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Komparator Mekanik dan Dial Indicator sebagai Pembanding</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan cara memindahkan panjang dari blok ukur standar ke benda kerja menggunakan metode perbandingan.</p>
  <details>
  <summary><h3>A. Prinsip Pengukuran Komparatif (Differential Measurement)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa selisih kecil lebih akurat daripada pengukuran langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan panjang benda $L_w = L_s + \Delta L$.</p>
  <h4>Poin bahasan</h4><p>Blok acuan $L_s$; pembacaan komparator $\Delta L$; peniadaan kesalahan skala besar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pengukuran perbandingan</em>: menentukan panjang benda dengan membaca selisih kecil terhadap standar acuan yang nilainya hampir sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Set nol pada blok acuan $L_s$ → ganti dengan benda uji → baca selisih bertanda $\Delta L$ → hitung $L_w = L_s + \Delta L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: acuan $L_s=50{,}0002\,\text{mm}$, komparator membaca $-0{,}0035\,\text{mm}$, maka $L_w=49{,}9967\,\text{mm}$. Latihan: hitung $L_w$ jika $L_s=25{,}0001\,\text{mm}$ dan $\Delta L=+1{,}8\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Alat harus memiliki rentang linear kecil untuk $\Delta L$.</p>
  <h4>Keterkaitan</h4><p>Dasar kalibrasi pembanding blok ukur Bab 8. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai komparator untuk mengukur selisih besar ($>5\,\text{mm}$) di luar rentang presisinya.</p>
  </details>
  <details>
  <summary><h3>B. Jenis Komparator: Dial, LVDT, dan Pneumatik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan dan resolusi tiga teknologi pembanding utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis komparator untuk resolusi $1\,\mu\text{m}$ hingga $0{,}01\,\mu\text{m}$.</p>
  <h4>Poin bahasan</h4><p>Dial indicator ($1$–$10\,\mu\text{m}$); LVDT elektronik ($0{,}01$–$0{,}1\,\mu\text{m}$); air gauge (tanpa kontak).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Komparator blok ukur</em>: instrumen dual-probe atau single-probe bermeja kaku yang dirancang khusus untuk kalibrasi pembanding blok ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Trade-off: dial ekonomis untuk bengkel; LVDT dual-probe menghilangkan ketidakrataan meja saat kalibrasi Grade 0–1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laboratorium mengkalibrasi blok Grade 0 dengan komparator LVDT dual-probe resolusi $0{,}01\,\mu\text{m}$. Latihan: pilih jenis komparator untuk penyetelan toleransi $\pm 0{,}005\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Rancangan rangkaian elektronik pengkondisi sinyal LVDT berada di Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori perbandingan Bab 4A ke instrumen nyata. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai dial test indicator biasa untuk mengkalibrasi blok ukur Grade 0.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Kesalahan Cosine Error pada Dial Test Indicator</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penyimpangan pembacaan akibat sudut kontak jarum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi $\cos\theta$ saat sumbu probe miring.</p>
  <h4>Poin bahasan</h4><p>Sudut kemiringan probe $\theta$; pembacaan semu $L_{\text{baca}} = L_{\text{nyata}}/\cos\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cosine error</em>: kesalahan sistematis proporsional terhadap $(1-\cos\theta)$ ketika arah gerak jarum tidak sejajar arah dimensi yang diukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Usahakan $\theta \le 10^{\circ}$ (galat $\approx 1{,}5\%$); bila $\theta=30^{\circ}$ bacaan meleset $15{,}5\%$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: probe miring $20^{\circ}$ pada selisih nyata $100\,\mu\text{m}$ terbaca $106{,}4\,\mu\text{m}$. Latihan: hitung persen kesalahan untuk sudut kemiringan $15^{\circ}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dial jenis tuas (<em>lever-type</em>).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesalahan Abbe (Buku 23). Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memasang jarum dial miring $45^{\circ}$ lalu menyalin angkanya tanpa koreksi sudut.</p>
  </details>
  <details>
  <summary><h3>D. Kekakuan Meja Granit dan Pengaruh Debu Kontak</h3></summary>
  <p><strong>Catatan:</strong> Memastikan stabilitas mekanis sistem pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kebersihan dan kerataan meja granit sebelum men-nolkan indikator.</p>
  <h4>Poin bahasan</h4><p>Meja granit Grade 00/0; alur pembersih debu; efek defleksi lengan tiang pemegang (<em>stand</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Anvil datar ber-alur</em>: meja ukur berulir/beralur yang memudahkan pembuangan partikel debu mikro agar blok duduk stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: bersihkan meja granit → geser perlahan blok acuan → biarkan jarum stabil → baru tekan tombol <em>zero</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu serat kain mikro setebal $3\,\mu\text{m}$ di bawah blok ukur menggeser seluruh bacaan komparator. Latihan: sebutkan dua tanda kekakuan tiang komparator yang lemah.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengkalibrasian meja granit berada di standar ISO 8512.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keterulangan kalibrasi Bab 8. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menyetel nol komparator sambil menekan meja stand dengan tangan.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi Cepat Dial Indicator dengan Blok Ukur</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi linearitas dan histeresis indikator di beberapa titik rentang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat tabel uji naik–turun (<em>approach/return</em>) dial indicator.</p>
  <h4>Poin bahasan</h4><p>Pengujian arah maju (naik) dan arah mundur (turun); deteksi selisih <em>backlash</em>/histeresis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Histeresis indikator</em>: selisih pembacaan pada titik yang sama antara gerakan jarum menekan naik dan melepaskan turun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji 5 titik (0, 2, 5, 8, 10 mm) → catat error naik dan turun → pastikan keduanya dalam batas MPE.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada titik $5\,\text{mm}$, bacaan naik $5{,}002\,\text{mm}$ dan turun $4{,}997\,\text{mm}$ menandakan histeresis $5\,\mu\text{m}$. Latihan: susun lembar uji 5 titik untuk dial $0$–$10\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi resmi ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung blok ukur kerja di bengkel. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek titik nol dan titik penuh tanpa pernah mengecek tengah rentang dan arah balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perawatan, Penyimpanan, dan Stabilitas Jangka Panjang Blok Ukur</h2></summary>
<p><strong>Catatan:</strong> Menjaga keutuhan permukaan dan ketelitian panjang artefak standar selama puluhan tahun.</p>
  <details>
  <summary><h3>A. Pengendalian Korosi dan Pelapisan Minyak Tipis</h3></summary>
  <p><strong>Catatan:</strong> Mencegah karat mikroskopis akibat keringat tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan prosedur pembersihan dan pelapisan pasca-pakai.</p>
  <h4>Poin bahasan</h4><p>Sarung tangan bebas serat; pelarut pembersih cepat menguap; minyak anti-karat viskositas rendah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Sidik jari asam</em>: kontaminasi asam lemak keringat yang dapat mengikis permukaan blok baja dalam hitungan jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah memegang muka ukur blok dengan jari telanjang; bersihkan segera bila tersentuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu jejak jari di blok baja tanpa dibersihkan meninggalkan noda karat permanen keesokan pagi. Latihan: sebutkan 3 perlengkapan wajib di meja penanganan blok ukur.</p>
  <h4>Batas Cakupan</h4><p>Blok keramik tidak berkarat tetapi tetap wajib dijaga bebas minyak lengket.</p>
  <h4>Keterkaitan</h4><p>Memperpanjang masa pakai set kalibrasi. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menaruh kembali blok ke kotak beludru lembap dalam keadaan kering tanpa lapisan proteksi.</p>
  </details>
  <details>
  <summary><h3>B. Aklimatisasi Suhu (Thermal Soaking Time)</h3></summary>
  <p><strong>Catatan:</strong> Menunggu benda dan blok mencapai kesetimbangan termal $20\,^{\circ}\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan waktu tunggu (<em>soaking time</em>) untuk berbagai ketebalan blok.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal baja/keramik; pelat pembuang panas aluminium (<em>soaking plate</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Soaking time</em>: waktu istirahat blok di dalam ruang iklim terkontrol agar suhu intinya setimbang dengan $20\,^{\circ}\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan blok langsung di atas meja granit/pelat aluminium ber-AC selama 30 menit (blok kecil) hingga 2–4 jam (blok $>100\,\text{mm}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok baja $100\,\text{mm}$ yang baru dibuka dari kurir bersuhu $30\,^{\circ}\text{C}$ membutuhkan waktu berjam-jam sebelum akurat diukur. Latihan: susun tabel waktu tunggu untuk ukuran 10, 50, dan 200 mm.</p>
  <h4>Batas Cakupan</h4><p>Hitung transien termal presisi berada di Perpindahan Kalor.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat suhu tersembunyi di Bab 8–9. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung mengukur blok ukur yang baru datang dari pengiriman siang hari.</p>
  </details>
  <details>
  <summary><h3>C. Melacak Laju Keausan dan Perubahan Panjang Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis riwayat sertifikat untuk mendeteksi blok yang mulai aus atau memuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca grafik tren deviasi panjang tiap blok dari 3 kali kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Tren memendek (keausan mekanis) vs tren berubah tak menentu (ketidakstabilan material/korosi).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Plot riwayat blok</em>: grafik waktu terhadap penyimpangan $l_c$ yang memprediksi kapan sebuah blok keluar kelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai blok dengan tren penurunan mendekati $-t_e$ sebagai prioritas penggantian pada pemesanan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok $1{,}000\,\text{mm}$ yang paling sering dipakai menyusut $-0{,}05\,\mu\text{m}/\text{tahun}$ sementara blok $80\,\text{mm}$ tetap stabil. Latihan: identifikasi blok mana dalam satu set yang paling cepat aus.</p>
  <h4>Batas Cakupan</h4><p>Hanya blok aus yang perlu diganti satuan, bukan seluruh set.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perawatan dengan interval kalibrasi (Buku 23). Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menunggu seluruh set gagal kalibrasi sebelum mengganti 1–2 blok yang aus.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Karantina dan Penggantian Blok Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mengelola blok yang gagal memenuhi kelas tanpa membuang seluruh kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan blok Grade 0 yang turun menjadi Grade 1 atau afkir.</p>
  <h4>Poin bahasan</h4><p>Label warna status; penandaan ulang kelas (<em>downgrading</em>); dokumentasi riwayat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Downgrading terkendali</em>: menurunkan fungsi blok ukur bekas Grade 0 yang sudah sedikit aus namun masih sah sebagai Grade 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan: hanya lakukan jika masih memenuhi $t_e$ dan $t_v$ kelas bawah dan permukaan tetap bisa di-<em>wring</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok $25\,\text{mm}$ aus melewati batas Grade 0 namun masih bersih untuk Grade 1 dipindahkan ke set bengkel dengan label baru. Latihan: tulis prosedur pemisahan blok cacat.</p>
  <h4>Batas Cakupan</h4><p>Blok yang gagal wringing tidak boleh diturunkan kelasnya; harus diperbaiki atau diafkir.</p>
  <h4>Keterkaitan</h4><p>Praktik efisiensi aset laboratorium. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mencampur blok dari dua set berbeda tanpa pencatatan nomor seri.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Kotak Blok Ukur</h3></summary>
  <p><strong>Catatan:</strong> Melakukan inspeksi berkala 10 menit terhadap seluruh isi set.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kelengkapan buah, kondisi visual, label kalibrasi, dan kebersihan kotak.</p>
  <h4>Poin bahasan</h4><p>Hitung jumlah buah, cek karat/goresan, cek tanggal berlaku sertifikat, cek kondisi busa kotak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Audit kotak set</em>: tinjauan triwulan cepat untuk memastikan tidak ada blok hilang atau berkarat di sudut tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan formulir centang jumlah dan tanggal inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit menemukan 1 blok $1{,}005\,\text{mm}$ hilang dan 2 blok mulai buram di sudut. Latihan: siapkan checklist audit 5 baris untuk laboratorium Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menutup blok manajemen fisik artefak panjang. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan busa kotak lapuk menempelkan serbuk asam ke muka blok baja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kalibrasi Blok Ukur dengan Metode Pembandingan Mekanik</h2></summary>
<p><strong>Catatan:</strong> Memandu pelaksanaan kalibrasi blok Grade 0, 1, dan 2 menggunakan komparator presisi dan master Grade K/0.</p>
  <details>
  <summary><h3>A. Pemilihan Master Referensi dan Persiapan Komparator</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan pasangan blok acuan dan blok uji berukuran nominal sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelayakan kelas master dan stabilitas nol komparator.</p>
  <h4>Poin bahasan</h4><p>Master sama atau lebih tinggi (K untuk 0; 0/K untuk 1); penyesuaian gaya ukur probe.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pasangan kalibrasi</em>: pasangan blok acuan ($L_s$) dan blok uji ($L_u$) bernilai nominal identik yang diaklimatisasi berdampingan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan kedua blok, tata berdampingan di pelat aluminium minimal 1 jam sebelum pengukuran dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengkalibrasi blok Grade 1 $50\,\text{mm}$ menggunakan master Grade 0 bersertifikat interferometri. Latihan: cek apakah perbedaan material memerlukan koreksi deformasi elastis kontak.</p>
  <h4>Batas Cakupan</h4><p>Metode interferometri langsung dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2 dan Bab 4. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Memakai blok acuan yang selisih materialnya diabaikan saat menghitung koreksi indentasi.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Pengukuran 5 Titik Sesuai DKD-R 4-3 / CEM</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pola pengukuran standar di tengah dan empat sudut muka ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencatat posisi 1 (pusat) dan posisi 2–5 (sudut) untuk menghitung $l_c$ dan $v$.</p>
  <h4>Poin bahasan</h4><p>Pola 5 titik baku; urutan pengukuran acuan–uji–acuan untuk mengompensasi drift termal linear.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Siklus R–U–R</em>: pengukuran berurutan Referensi → Uji → Referensi untuk memverifikasi dan menghilangkan pergeseran nol selama pengambilan data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tiap titik hitung selisih terhadap acuan; ambil nilai rata-rata dari minimal 2–3 siklus ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik pusat membaca $0{,}00\,\mu\text{m}$ (R1), $+0{,}12\,\mu\text{m}$ (U), $+0{,}02\,\mu\text{m}$ (R2) → koreksi drift memberi selisih $+0{,}11\,\mu\text{m}$. Latihan: hitung selisih terkoreksi untuk satu set data 5 titik.</p>
  <h4>Batas Cakupan</h4><p>Blok panjang $>100\,\text{mm}$ diletakkan horizontal di titik Airy.</p>
  <h4>Keterkaitan</h4><p>Prosedur inti standar laboratorium kalibrasi. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengukur seluruh 5 titik sekali jalan tanpa pernah kembali mengecek titik acuan.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Suhu dan Beda Koefisien Muai</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koreksi panjang blok uji pada $20\,^{\circ}\text{C}$ dari suhu ruang aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus koreksi diferensial $\Delta L_T$.</p>
  <h4>Poin bahasan</h4><p>Suhu blok acuan $T_s$; suhu blok uji $T_u$; koefisien $\alpha_s$ dan $\alpha_u$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Persamaan perbandingan termal</em>: $l_{u,20} = l_{s,20} + \Delta L + l_s[\alpha_s(T_s-20) - \alpha_u(T_u-20)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur suhu kedua blok menggunakan sensor kontak beresolusi $0{,}01\,^{\circ}\text{C}$ — jangan hanya membaca termometer dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila keduanya baja ($lpha=11{,}5\times 10^{-6}$) dan $T_s=T_u=20{,}5\,^{\circ}\text{C}$, suku suhu saling meniadakan; namun jika beda suhu $0{,}2\,^{\circ}\text{C}$ pada $100\,\text{mm}$, timbul galat $0{,}23\,\mu\text{m}$! Latihan: hitung koreksi untuk acuan baja dan uji keramik pada $21\,^{\circ}\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk beda material juga diperlukan koreksi penetrasi probe.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan anggaran ketidakpastian Bab 7. Sumber: [S1] ISO 3650:1998 (Axiospec 2026); [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan suhu $0{,}3\,^{\circ}\text{C}$ antar-blok pada kalibrasi Grade 0.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Penetrasi Elastis Probe (Material Berbeda)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efek cekungan mikro saat ujung bola komparator menekan blok baja vs karbida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arah koreksi indentasi Hertz saat acuan dan uji berbeda material.</p>
  <h4>Poin bahasan</h4><p>Modulus elastisitas $E$: baja ($\sim 210\,\text{GPa}$), keramik ($\sim 200\text{–}210\,\text{GPa}$), karbida ($\sim 600\,\text{GPa}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Koreksi indentasi elastis</em>: kompensasi selisih kedalaman tekan probe antara dua material berbeda kekerasan/modulus elastisitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila acuan lebih lunak (baja) dan uji lebih keras (karbida), bola probe masuk lebih dalam ke acuan sehingga blok uji terbaca tampak lebih panjang dari seharusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: koreksi penetrasi untuk probe karbida radius $3\,\text{mm}$ gaya $1\,\text{N}$ antara baja dan karbida dapat mencapai sekitar $0{,}05$–$0{,}10\,\mu\text{m}$. Latihan: tentukan tanda koreksi saat acuan karbida dan uji baja.</p>
  <h4>Batas Cakupan</h4><p>Hitung eksak memakai persamaan kontak Hertz.</p>
  <h4>Keterkaitan</h4><p>Kritis pada kalibrasi campuran material Grade 0/K. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi blok karbida terhadap acuan baja tanpa memasukkan faktor koreksi elastis.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Laporan Hasil dan Verifikasi Kelas ISO 3650</h3></summary>
  <p><strong>Catatan:</strong> Menarik kesimpulan lulus-tolak tiap blok sesuai batas $t_e$ dan $t_v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah blok masih memenuhi kelasnya dengan mempertimbangkan $U$.</p>
  <h4>Poin bahasan</h4><p>Tabel hasil: nominal, $l_c$, deviasi ($l_c - L_{\text{nom}}$), variasi $v$, $U$, dan status ISO 14253-1.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pernyataan kelas teruji</em>: verifikasi apakah $|l_c-L_{\text{nom}}| + U \le t_e$ dan $v \le t_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan data mentah deviasi serta variasi agar pengguna berikutnya dapat memakai koreksi sertifikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok $10\,\text{mm}$ dengan deviasi $+0{,}05\,\mu\text{m}$, $v=0{,}04\,\mu\text{m}$, dan $U=0{,}06\,\mu\text{m}$ lulus aman Grade 0 (batas $t_e$ lebih besar). Latihan: evaluasi satu blok dengan deviasi mendekati batas $t_e$.</p>
  <h4>Batas Cakupan</h4><p>Keputusan hukum akhir mengacu ISO 14253-1 (Buku 23).</p>
  <h4>Keterkaitan</h4><p>Menutup prosedur kalibrasi pembanding. Sumber: [S1] ISO 3650:1998 (Axiospec 2026); [S3] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Meluluskan blok hanya melihat titik tengah tanpa memeriksa batas variasi $v$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Anggaran Ketidakpastian Kalibrasi Blok Ukur</h2></summary>
<p><strong>Catatan:</strong> Menyusun anggaran ketidakpastian spesifik kalibrasi pembanding sesuai JCGM 100:2008 dalam satuan nanometer/mikrometer.</p>
  <details>
  <summary><h3>A. Model Matematika Kalibrasi Pembanding</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan seluruh input ke dalam satu persamaan output $l_u$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan model pengukuran $l_u = l_s + \Delta L + \delta_{\text{temp}} + \delta_{\text{comp}} + \delta_{\text{geo}}$.</p>
  <h4>Poin bahasan</h4><p>Suku acuan $l_s$, selisih baca $\Delta L$, koreksi suhu, koreksi indentasi, dan ketidakpastian kontak.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Model GUM kalibrasi blok</em>: persamaan yang mengisolasi setiap kontribusi fisik dalam skala sub-mikrometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap suku koreksi berharga nol tetap tercantum agar ketidakpastiannya tidak terlupakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model suhu memisahkan ketidakpastian suhu rata-rata dan ketidakpastian beda suhu $(T_s - T_u)$. Latihan: identifikasi tiga suku $\delta$ dengan nilai ekspektasi nol.</p>
  <h4>Batas Cakupan</h4><p>Teori umum GUM dirujuk ke Buku 23.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada Bab 7B–E. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyalin template anggaran kaliper untuk kalibrasi blok ukur Grade 0.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Komponen Acuan, Resolusi, dan Pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Mengisi tiga baris pertama anggaran dalam satuan $\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $u(l_s)$, $u_{\text{res}}$, dan $u_A$ secara tepat.</p>
  <h4>Poin bahasan</h4><p>Sertifikat master $U_s/k$; resolusi LVDT $0{,}01\,\mu\text{m}$; simpangan baku pengulangan 5 titik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Komponen dasar pembanding</em>: tiga kontribusi awal yang selalu ada pada setiap ukuran blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh angka blok $50\,\text{mm}$: $u(l_s)=0{,}030\,\mu\text{m}$, $u_{\text{res}}=0{,}003\,\mu\text{m}$, $u_A=0{,}015\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: hitung kontribusi kuadrat ketiganya dalam satuan $\mu\text{m}^2$.</p>
  <h4>Batas Cakupan</h4><p>Abaikan kontribusi resolusi bila $<1/10$ dari komponen terbesar hanya setelah didokumentasikan.</p>
  <h4>Keterkaitan</h4><p>Dasar penjumlahan varians di Subbab D. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memakai $U_s$ langsung tanpa membagi $k=2$.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Komponen Suhu dan Koefisien Muai ($\alpha$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komponen bergantung panjang $L$ yang mendominasi blok $>50\,\text{mm}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa $U$ blok ukur memiliki rumus linear $U = \sqrt{a^2 + (b\cdot L)^2}$.</p>
  <h4>Poin bahasan</h4><p>Suku konstan $a$ (tidak tergantung panjang); suku proporsional $b\cdot L$ (berasal dari suhu dan $\alpha$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Persamaan CMC panjang</em>: format baku pengungkapan kemampuan kalibrasi laboratorium panjang, misal $\sqrt{(0{,}05)^2 + (0{,}5\,L)^2}\,\mu\text{m}$ dengan $L$ dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada blok $100\,\text{mm}$ ($0{,}1\,\text{m}$), ketidakpastian beda suhu $\pm 0{,}05\,^{\circ}\text{C}$ memberi $u_{\Delta T}=0{,}1\times 11{,}5\times 0{,}05/\sqrt{3}=0{,}033\,\mu\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semakin panjang blok ukur ($L$ membesar), porsi suku suhu mendominasi hampir seluruh anggaran! Latihan: hitung $u_{\Delta T}$ untuk blok $500\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi Monte Carlo.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan format sertifikat laboratorium terakreditasi. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan satu angka $U$ konstan untuk blok $1\,\text{mm}$ hingga $1.000\,\text{mm}$.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan Seluruh Komponen dan Menghitung $U$ Final</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $u_c$, $\nu_{\text{eff}}$, dan $U$ ($k=2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum tabel 7 komponen menjadi satu nilai $U$ dalam $\mu\text{m}$ atau $\text{nm}$.</p>
  <h4>Poin bahasan</h4><p>Jumlah kuadrat seluruh komponen; cek dominansi varians.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Ketidakpastian akhir pembanding</em>: parameter mutu utama yang dicetak pada sertifikat kalibrasi blok ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh blok $50\,\text{mm}$: $u_c=\sqrt{0{,}030^2+0{,}003^2+0{,}015^2+0{,}020^2+0{,}017^2}=0{,}043\,\mu\text{m} \Rightarrow U=0{,}086\,\mu\text{m}\approx 0{,}09\,\mu\text{m}$ ($k=2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: evaluasi apakah $U=0{,}09\,\mu\text{m}$ cukup memadai untuk mengkalibrasi blok Grade 1 ukuran $50\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Bulatkan ke 2 angka signifikan sesuai GUM.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke pengujian konformitas Bab 6E. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan semua nilai secara linier alih-alih akar jumlah kuadrat.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan CMC Laboratorium Terhadap Kebutuhan Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan kalibrasi dapat dilakukan internal vs dikirim ke lab nasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah $U_{\text{internal}}$ cukup kecil dibanding batas kelas blok.</p>
  <h4>Poin bahasan</h4><p>Rasio $U$ terhadap $t_e$; kebutuhan Grade K vs Grade 1.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Keputusan make-or-buy kalibrasi</em>: memilih kalibrasi mandiri untuk Grade 1/2 dan mengirim Grade K ke lab primer interferometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $U_{\text{internal}}$ memakan lebih dari $30\%$–$50\%$ batas $t_e$, kirimkan blok ke laboratorium eksternal ber-CMC lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laboratorium pabrik sanggup mengkalibrasi Grade 2 internal, namun tetap mengirim master Grade 0 ke SNSU-BSN/lab KAN tiap 2 tahun. Latihan: tentukan strategi kalibrasi untuk 3 set blok berbeda.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ROI penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok kalibrasi mekanik sebelum masuk optik &amp; interferometri. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengkalibrasi master Grade K dengan komparator bengkel berketelitian kasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Prinsip Dasar Cahaya dan Interferensi Optik</h2></summary>
<p><strong>Catatan:</strong> Pengantar gelombang cahaya koheren sebagai penggaris alam untuk mengukur panjang dalam skala nanometer.</p>
  <details>
  <summary><h3>A. Definisi Meter SI Berdasarkan Kecepatan Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan standar panjang modern dengan konstanta fisika universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan definisi meter SI dan peran panjang gelombang laser.</p>
  <h4>Poin bahasan</h4><p>Kecepatan cahaya $c=299.792.458\,\text{m/s}$; hubungan $\lambda = c / (n\cdot f)$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Panjang gelombang vakum</em> ($\lambda_0$): jarak satu siklus gelombang cahaya di ruang hampa; di udara nilainya dibagi indeks bias udara $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\lambda_{\text{udara}} = \lambda_0 / n$. Untuk laser He-Ne merah ($\lambda_0\approx 632{,}991\,\text{nm}$) pada $n\approx 1{,}000271$, $\lambda\approx 632{,}82\,\text{nm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perubahan indeks bias udara sebesar $1\,\text{ppm}$ langsung menggeser pembacaan interferometer laser sebesar $1\,\mu\text{m}/\text{m}$! Latihan: hitung $\lambda_{\text{udara}}$ bila $n=1{,}000265$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas elektrodinamika Maxwell (Bidang Fisika).</p>
  <h4>Keterkaitan</h4><p>Fondasi Bab 9–12. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap panjang gelombang laser di udara selalu persis sama dengan nilai vakumnya.</p>
  </details>
  <details>
  <summary><h3>B. Interferensi Konstruktif, Destruktif, dan Frinji</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana dua berkas cahaya membentuk pola gelap–terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan satu pergeseran frinji (<em>fringe</em>) dengan perubahan jarak setengah panjang gelombang.</p>
  <h4>Poin bahasan</h4><p>Beda lintasan optik $\Delta = 2d$; syarat terang ($m\lambda$) dan gelap ($(m+\frac{1}{2})\lambda$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Frinji interferensi</em>: pita terang dan gelap yang muncul akibat superposisi dua gelombang cahaya koheren.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan jarak fisik sebesar $\lambda/2 \approx 0{,}316\,\mu\text{m}$ (laser He-Ne) menggeser pola tepat 1 frinji penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran 10 frinji cahaya hijau ($\lambda=546\,\text{nm}$) menandakan perubahan celah udara sebesar $10\times 0{,}273=2{,}73\,\mu\text{m}$. Latihan: hitung perubahan jarak untuk 4 frinji laser merah He-Ne.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk cahaya monokromatik koheren.</p>
  <h4>Keterkaitan</h4><p>Inti pembacaan optical flat dan interferometer. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 (lintasan bolak-balik cahaya) saat menghitung jarak dari jumlah frinji.</p>
  </details>
  <details>
  <summary><h3>C. Koherensi Temporal dan Sumber Cahaya Metrologi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lampu uap kadmium/kripton klasik terhadap laser He-Ne stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa sumber cahaya harus sangat monokromatik untuk mengukur blok panjang.</p>
  <h4>Poin bahasan</h4><p>Panjang koherensi; kestabilan frekuensi laser (orde $10^{-8}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Laser He-Ne terstabilisasi</em>: sumber cahaya merah ($633\,\text{nm}$) standar industri yang mampu menjaga frinji tetap tajam hingga jarak puluhan meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih lampu multi-panjang-gelombang untuk metode fraksi berlebih pada blok ukur, dan laser stabil untuk interferometer pergeseran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lampu pijar biasa hanya menghasilkan beberapa frinji di jarak nol karena panjang koherensinya sangat pendek. Latihan: sebutkan dua keunggulan laser stabil dibanding lampu gas lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rongga laser.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 10 tentang interferometer blok ukur. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua laser penunjuk merah murah dapat dipakai sebagai acuan metrologi.</p>
  </details>
  <details>
  <summary><h3>D. Indeks Bias Udara dan Persamaan Edlén</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengaruh suhu, tekanan, dan kelembapan udara terhadap cahaya laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut kepekaan indeks bias udara terhadap $1\,^{\circ}\text{C}$, $1\,\text{hPa}$, dan $10\%$ RH.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas kira-kira: $-0{,}93\,\text{ppm}/^{\circ}\text{C}$; $+0{,}27\,\text{ppm}/\text{hPa}$; $-0{,}09\,\text{ppm}/10\%$ RH.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kompensasi lingkungan</em>: koreksi otomatis yang menghitung indeks bias udara aktual $n(T,P,RH)$ sebelum mengubah hitungan frinji menjadi milimeter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu pasang sensor suhu udara, barometer, dan higrometer di dekat jalur sinar laser (bukan jauh di dinding).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turunnya tekanan atmosfer $10\,\text{hPa}$ akibat cuaca menggeser panjang gelombang efektif sekitar $2{,}7\,\text{ppm}$ ($2{,}7\,\mu\text{m}/\text{m}$). Latihan: hitung galat pada jarak $1\,\text{m}$ bila suhu udara salah ukur $2\,^{\circ}\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus penuh Edlén/Ciddor berada di pustaka fisika optik.</p>
  <h4>Keterkaitan</h4><p>Sumber ketidakpastian dominan pada interferometri panjang. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu logam saja lalu lupa mengoreksi tekanan barometer udara.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Peta Kerataan Muka dari Optical Flat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah bentuk garis frinji menjadi ukuran ketidakdataran dalam $\mu\text{m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola garis lurus sejajar (datar), melengkung (cembung/cekung), dan cincin (sferis).</p>
  <h4>Poin bahasan</h4><p>Jarak antar-garis $p$; kelengkungan $h$; rumus ketidakdataran $F = (h/p)\cdot(\lambda/2)$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Rasio kelengkungan frinji</em>: perbandingan antara besar lengkungan garis terhadap jarak antar-dua garis frinji bersebelahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika garis lurus sejajar → permukaan datar sempurna. Bila melengkung sebesar setengah jarak antar-garis → ketidakdataran sebesar $\lambda/4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cahaya natrium ($\lambda/2=0{,}295\,\mu\text{m}$) dengan kelengkungan $0{,}5$ jarak garis menandakan permukaan tidak datar sebesar $0{,}15\,\mu\text{m}$. Latihan: hitung ketidakdataran untuk rasio $1{,}2$ jarak garis.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengukur kerataan relatif, bukan panjang mutlak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C dengan interferometri mutlak Bab 9. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengira banyaknya garis lurus rapat berarti permukaan sangat kasar (padahal hanya sudut baji udara).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interferometer Pengukur Blok Ukur (Koesters &amp; Michelson)</h2></summary>
<p><strong>Catatan:</strong> Memahami cara kerja alat primer yang mengukur panjang blok Grade K langsung dari panjang gelombang cahaya.</p>
  <details>
  <summary><h3>A. Arsitektur Dasar Interferometer Michelson untuk Blok</h3></summary>
  <p><strong>Catatan:</strong> Memetakan jalur sinar pembagi berkas, cermin referensi, dan pelat bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar skema sederhana pembagi berkas (<em>beam splitter</em>) dan dua lengan optik.</p>
  <h4>Poin bahasan</h4><p>Sumber cahaya → kolimator → <em>beam splitter</em> → pelat bantu + blok ukur → detektor/kamera.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Beda lintasan optik</em>: selisih jarak tempuh cahaya antara permukaan atas blok ukur dan permukaan pelat bantu tempat blok di-<em>wring</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan frinji di atas muka blok terhadap frinji di pelat bantu menghasilkan fraksi frinji $f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran garis frinji sebesar setengah jarak antar-garis berarti fraksi $f=0{,}50$. Latihan: sebutkan fungsi utama pelat bantu (<em>reference platen</em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alignment optik mikrometer laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode fraksi berlebih di Subbab B. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Lupa membersihkan debu pada pelat bantu sebelum blok ukur di-<em>wring</em>.</p>
  </details>
  <details>
  <summary><h3>B. Metode Fraksi Berlebih (Method of Exact Fractions)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bilangan bulat frinji yang tidak diketahui menggunakan beberapa panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konsep mencari satu panjang $L$ yang cocok dengan semua fraksi warna.</p>
  <h4>Poin bahasan</h4><p>Minimal 2–3 panjang gelombang berbeda (misal merah, hijau, biru); pencarian konsistensi bilangan bulat $m_i + f_i$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Exact fractions</em>: teknik pemecahan ambiguitas panjang menggunakan panjang gelombang sintetis yang jauh lebih besar daripada ketidakpastian estimasi awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur blok secara kasar dulu (dengan komparator, ketelitian $\pm 0{,}5\,\mu\text{m}$) → cocokkan nilai fraksi tiap warna di dalam rentang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu blok sekitar $10{,}0000\,\text{mm}$ hanya memiliki satu nilai $L$ eksak yang simultan menghasilkan $f_{\text{merah}}=0{,}21$, $f_{\text{hijau}}=0{,}74$, dan $f_{\text{biru}}=0{,}15$. Latihan: jelaskan mengapa satu warna saja tidak cukup untuk menentukan panjang mutlak.</p>
  <h4>Batas Cakupan</h4><p>Algoritma numerik dikerjakan otomatis oleh perangkat lunak interferometer.</p>
  <h4>Keterkaitan</h4><p>Kunci pemahaman pengukuran primer blok Grade K. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan interferometri tanpa estimasi panjang awal yang memadai.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Pergeseran Fasa Permukaan dan Kekasaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih pantulan cahaya antara permukaan logam blok dan pelat bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa perbedaan material blok dan pelat memerlukan koreksi fasa.</p>
  <h4>Poin bahasan</h4><p>Pergeseran fasa pantulan ($\Delta\phi$); kedalaman penetrasi efektif gelombang ke logam; perbedaan baja vs keramik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Koreksi fasa optik</em>: penyesuaian orde beberapa puluh nanometer karena gelombang cahaya memantul sedikit berbeda pada material konduktor berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai pelat bantu bermaterial sama bila memungkinkan; bila berbeda, terapkan nilai koreksi fasa tersertifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beda fasa antara blok baja dan pelat kaca kuarsa dapat menggeser panjang ukur sekitar $20$–$40\,\text{nm}$. Latihan: sebutkan cara paling sederhana meniadakan efek beda fasa material.</p>
  <h4>Batas Cakupan</h4><p>Fisika pantulan Fresnel dibahas di Optik Fisik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koreksi fisik pada kalibrasi primer. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi fasa saat memakai pelat kuarsa untuk blok ukur baja.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Obliquity dan Apertur Sumber Cahaya</h3></summary>
  <p><strong>Catatan:</strong> Memahami dampak sudut berkas non-kolimasi penuh terhadap panjang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa lubang apertur sumber cahaya dibuat kecil.</p>
  <h4>Poin bahasan</h4><p>Diameter lubang apertur $d$; panjang fokus kolimator $f$; suku koreksi $d^2/(16f^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Koreksi apertur (obliquity)</em>: penyesuaian kecil terhadap efek berkas cahaya yang sedikit menyebar dari sumbu optik utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semakin besar fokus kolimator dan semakin kecil lubang apertur, semakin kecil koreksi apertur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang yang terlalu lebar membuat frinji kabur dan menggeser hasil beberapa nanometer. Latihan: identifikasi parameter alat yang menentukan besar koreksi obliquity.</p>
  <h4>Batas Cakupan</h4><p>Perancangan lensa kolimator berada di Teknik Optik.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian nanometer di laboratorium primer. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar lubang sumber cahaya sekadar untuk membuat gambar kamera lebih terang.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Sumber Ketidakpastian Interferometer Blok</h3></summary>
  <p><strong>Catatan:</strong> Memetakan penyumbang utama CMC interferometri (orde $20$–$50\,\text{nm}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendaftar 5 sumber utama ketidakpastian interferometer blok.</p>
  <h4>Poin bahasan</h4><p>Indeks bias udara, suhu blok, koreksi fasa, fraksi frinji, dan apertur/alignmen.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Profil ketidakpastian primer</em>: anggaran sangat ketat tempat suhu blok harus diketahui hingga ketelitian milikelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada blok pendek dominan fasa &amp; fraksi; pada blok panjang dominan suhu blok &amp; indeks bias udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada blok $100\,\text{mm}$, ketidakpastian suhu $0{,}01\,^{\circ}\text{C}$ sudah menyumbang $11{,}5\,\text{nm}$. Latihan: urutkan prioritas kontrol untuk blok $500\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail perhitungan lengkap ISO/IEC 17025 primer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke piramida Bab 1C. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengira interferometer laser bebas dari ketidakpastian lingkungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Laser Interferometer untuk Kalibrasi Mesin CNC</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan aplikasi praktis interferometri laser di luar lab untuk memverifikasi sumbu gerak mesin perkakas.</p>
  <details>
  <summary><h3>A. Pengukuran Akurasi Posisi Linier Sumbu X/Y/Z</h3></summary>
  <p><strong>Catatan:</strong> Mengukur beda antara posisi yang diperintahkan CNC dan jarak aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang retroreflektor dan mengukur kesalahan posisi per langkah.</p>
  <h4>Poin bahasan</h4><p>Laser head, <em>linear interferometer</em>, retroreflektor, dan sensor suhu benda/udara.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Linear positioning calibration</em>: pemetaan galat gerak sumbu mesin perkakas di sepanjang langkah penuhnya (biasanya ISO 230-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur sinar laser segaris penuh dengan arah gerak sumbu (<em>beam alignment</em>) sebelum memulai siklus maju–mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumbu X sepanjang $1.000\,\text{mm}$ diukur tiap $100\,\text{mm}$ dalam 5 siklus maju–mundur untuk mendapatkan akurasi, <em>repeatability</em>, dan <em>backlash</em>. Latihan: sebutkan dua bahaya jika sinar laser tidak sejajar sumbu.</p>
  <h4>Batas Cakupan</h4><p>Prosedur penuh ISO 230-2 dibahas di Metrologi Mesin Perkakas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan interferometri lab ke lantai manufaktur. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kompensasi CNC saat mesin masih dingin belum pemanasan.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Deadpath Error pada Penyetelan Laser</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan jarak udara tak terkompensasi antara interferometer dan titik nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menempatkan optik referensi sedekat mungkin dengan posisi awal sumbu.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>deadpath</em>; pengaruh perubahan tekanan/suhu udara selama pengukuran panjang.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Deadpath error</em>: galat posisi akibat perubahan indeks bias udara di ruang kosong antara pembagi berkas dan retroreflektor pada titik nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus: $e_{\text{dp}} = L_{\text{dp}} \cdot \Delta n$. Buat $L_{\text{dp}}$ sekecil mungkin (misal $<100\,\text{mm}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $L_{\text{dp}}=500\,\text{mm}$ dan indeks bias udara berubah $2\,\text{ppm}$ saat kalibrasi, timbul pergeseran nol palsu $1\,\mu\text{m}$. Latihan: usulkan posisi optik terbaik untuk mengurangi deadpath.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat dihilangkan nol mutlak namun dapat ditekan minimal.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung kompensasi Bab 8D. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menaruh kepala laser dan optik referensi sejauh $2\,\text{m}$ dari ujung meja mesin.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur Kesalahan Sudut (Pitch dan Yaw) &amp; Kelurusan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bahwa kesalahan posisi saja belum cukup tanpa cek geometri gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan optik pengukur linier, sudut, dan kelurusan.</p>
  <h4>Poin bahasan</h4><p>Optik sudut ganda; efek perkalian jarak Abbe oleh sudut <em>pitch</em>.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kompensasi Abbe mesin</em>: mengapa sudut pitch kecil $5''$ pada jarak offset $300\,\text{mm}$ menimbulkan galat posisi $7{,}3\,\mu\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur linier di ketinggian kerja benda, lalu evaluasi sudut bila terdapat perbedaan besar antar-ketinggian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin frais dengan rel aus sering menunjukkan posisi bagus di permukaan meja namun meleset di ketinggian benda $250\,\text{mm}$. Latihan: hitung galat Abbe untuk $10''$ pada offset $200\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi sumbu putar/ballbar penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan interferometri dengan akurasi pemesinan nyata. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sumbu CNC lurus sempurna hanya karena hasil uji linier terlihat bagus.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Tabel Kompensasi (Pitch Error Compensation)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan hasil kalibrasi laser ke kontroler CNC secara aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan perbaikan mekanis (backlash/gib) vs kompensasi perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Tabel kompensasi tiap titik; verifikasi ulang pasca-kompensasi wajib.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Verifikasi pasca-kompensasi</em>: pengambilan ulang minimal 1 siklus laser untuk memastikan tanda positif/negatif tabel tidak terbalik!</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbaiki mekanik yang longgar terlebih dahulu; jangan menutupi rel aus parah dengan kompensasi perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan tanda pada tabel kompensasi justru menggandakan galat mesin dari $+20\,\mu\text{m}$ menjadi $+40\,\mu\text{m}$. Latihan: sebutkan satu parameter mekanis yang tidak boleh disembunyikan kompensasi.</p>
  <h4>Batas Cakupan</h4><p>Panduan menu spesifik tiap merek kontroler berada di manual OEM.</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi CNC dengan verifikasi ketat. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tabel kompensasi tanpa pernah melakukan uji ulang laser sesudahnya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Keselamatan Laser dan Lingkungan Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keselamatan mata dan stabilitas optik di area produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas aman laser Kelas 2 He-Ne dan mencegah getaran lantai.</p>
  <h4>Poin bahasan</h4><p>Laser Kelas 2 ($<1\,\text{mW}$); hindari pandangan langsung; matikan kipas/AC yang meniup langsung lintasan sinar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Turbulensi udara</em>: aliran angin panas/dingin melintasi berkas laser yang menyebabkan angka pembacaan melompat-lompat tak stabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang tirai pelindung di sekitar lintasan sinar bila dekat pintu bengkel terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kipas mesin bubut di sebelah menyebabkan fluktuasi bacaan $\pm 3\,\mu\text{m}$ yang langsung hilang saat kipas dialihkan. Latihan: buat daftar 4 pemeriksaan sebelum menyalakan laser di bengkel.</p>
  <h4>Batas Cakupan</h4><p>Prosedur K3 laser berdaya tinggi (pemotongan) berada di K3 Industri.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan aman. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan pantulan sinar laser ke arah lalu lintas mata operator di bengkel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ruang Inspeksi Iklim Terkontrol dan Tata Letak Lab</h2></summary>
<p><strong>Catatan:</strong> Merancang kondisi suhu, kelembapan, getaran, dan kebersihan yang mendukung ketelitian blok ukur dan interferometri.</p>
  <details>
  <summary><h3>A. Persyaratan Suhu dan Gradien Termal Ruang Lab</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas suhu $20\pm 1\,^{\circ}\text{C}$ untuk kalibrasi primer dan $20\pm 2\,^{\circ}\text{C}$ untuk ruang inspeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah suatu ruangan memenuhi syarat stabilitas suhu per jam.</p>
  <h4>Poin bahasan</h4><p>Suhu absolut, gradien vertikal/horizontal, dan laju perubahan suhu ($^{\circ}\text{C}/\text{jam}$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gradien suhu vertikal</em>: perbedaan suhu antara lantai dan meja ukur akibat aliran udara AC yang tidak merata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Letakkan sensor logging suhu di 3 ketinggian dekat meja ukur selama 24 jam sebelum ruangan disertifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruangan ber-AC rumah bisa rata-rata $20\,^{\circ}\text{C}$ tetapi berosilasi $\pm 3\,^{\circ}\text{C}$ tiap 15 menit (tidak ideal untuk Grade 0). Latihan: rancang titik pasang logger suhu.</p>
  <h4>Batas Cakupan</h4><p>Desain sistem HVAC berada di Tata Udara.</p>
  <h4>Keterkaitan</h4><p>Dasar kontrol lingkungan Bab 1B &amp; 5B. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menaruh meja kalibrasi tepat di bawah hembusan langsung lubang angin AC.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol Kelembapan Relatif (RH) untuk Mencegah Karat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga rentang RH optimal $40\%$–$55\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahaya RH terlalu tinggi (korosi) vs terlalu rendah (listrik statis).</p>
  <h4>Poin bahasan</h4><p>Rentang target $45\pm 10\%$ RH; peran dehumidifier di iklim tropis.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Batas aman korosi</em>: menjaga kelembapan di bawah $55\%$–$60\%$ RH agar blok baja tidak mudah berkarat selama pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau RH harian bersamaan dengan suhu; pasang alarm jika melewati $60\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang lab di Indonesia tanpa dehumidifier saat musim hujan mudah naik ke $75\%$ RH meski suhu $20\,^{\circ}\text{C}$. Latihan: sebutkan dampak praktis RH $30\%$ dan RH $75\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar ruang bersih (<em>cleanroom</em>) semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Mendukung pencegahan korosi Bab 5A. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap AC dingin otomatis membuat kelembapan selalu aman.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Getaran Lantai untuk Meja Granit &amp; Interferometer</h3></summary>
  <p><strong>Catatan:</strong> Mencegah getaran forklift atau mesin stamping mengganggu bacaan nanometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih lokasi ruang dan bantalan isolator getaran sederhana.</p>
  <h4>Poin bahasan</h4><p>Jauhkan dari mesin berat; bantalan elastomer/pneumatik; fondasi terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Isolasi getaran pasif</em>: pemutusan jalur rambatan getaran mekanis dari lantai bangunan menuju meja ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sederhana: amati kestabilan angka komparator LVDT $0{,}01\,\mu\text{m}$ saat truk/forklift melintas di dekat ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: getaran mesin pres di sebelahnya membuat frinji interferometer buram sehingga tidak dapat dibaca. Latihan: usulkan dua cara meredam getaran lantai pabrik lama.</p>
  <h4>Batas Cakupan</h4><p>Analisis modal dinamis lanjut berada di Getaran Mekanis.</p>
  <h4>Keterkaitan</h4><p>Melindungi keakuratan interferometri Bab 9. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Membangun ruang kalibrasi presisi persis menempel pada dinding mesin stamping.</p>
  </details>
  <details>
  <summary><h3>D. Pencahayaan, Tata Letak Bersih, dan Akses Masuk</h3></summary>
  <p><strong>Catatan:</strong> Mencegah debu masuk serta panas lampu memengaruhi meja ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menata ruang ganti alas kaki, lampu LED dingin, dan zona penerimaan benda kotor.</p>
  <h4>Poin bahasan</h4><p>Pintu ganda (<em>airlock</em> sederhana); lampu LED rendah panas; meja penerimaan terpisah dari meja ukur.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Zona aklimatisasi terpisah</em>: area transisi tempat benda kerja dibersihkan dan didiamkan sebelum masuk ke meja utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Larang makanan/minuman, kertas berdebu, dan penyimpanan kardus di dalam ruang kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti lampu halogen tua dengan LED menurunkan panas radiasi di atas meja granit sebesar beberapa derajat. Latihan: sketsa tata letak 3 zona ruang lab kecil.</p>
  <h4>Batas Cakupan</h4><p>Standar arsitektur gedung di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi dan kebersihan kerja. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Membuka kardus pengiriman langsung di sebelah meja granit.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Lingkungan dan Pencatatan Audit</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan kondisi ruang setiap saat kalibrasi berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang log suhu/RH otomatis untuk lampiran sertifikat.</p>
  <h4>Poin bahasan</h4><p>Data logger digital terkalibrasi; batas peringatan dini; arsip digital.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Jejak lingkungan terverifikasi</em>: bukti rekaman suhu dan kelembapan yang wajib ditunjukkan kepada auditor ISO/IEC 17025.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi juga termohigrometer ruang secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila listrik AC padam semalam, grafik logger menunjukkan kapan suhu kembali stabil sebelum kalibrasi dilanjutkan. Latihan: tentukan interval perekaman data logger optimal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak BMS gedung.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas sertifikat yang dihasilkan lab. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mencatat angka suhu '20,0 °C' sama persis setiap hari di buku tulis tanpa membaca alat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Standar Panjang Nasional Indonesia dan Layanan Kalibrasi</h2></summary>
<p><strong>Catatan:</strong> Memetakan lembaga metrologi nasional (SNSU-BSN) serta peran laboratorium terakreditasi KAN dalam rantai keterlacakan di Indonesia.</p>
  <details>
  <summary><h3>A. Peran SNSU-BSN sebagai Pengelola Standar Nasional Satuan Ukuran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kedudukan Indonesia dalam sistem metrologi internasional BIPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri jalur keterlacakan pabrik di Indonesia ke standar nasional.</p>
  <h4>Poin bahasan</h4><p>SNSU-BSN (sebelumnya LIPI Metrologi); partisipasi pada perbandingan kunci internasional (<em>key comparison</em>).</p>
  <h4>Definisi &amp; notasi</h4><p><em>NMI (National Metrology Institute)</em>: lembaga tertinggi di suatu negara yang memelihara standar primer dan menyalurkan keterlacakan SI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan SNSU-BSN untuk kalibrasi master tingkat puncak (Grade K) bila CMC tertinggi dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik otomotif nasional mengkalibrasi blok acuan puncak ke SNSU-BSN lalu menurunkan ke seluruh pabrik. Latihan: jelaskan perbedaan peran SNSU-BSN dan KAN.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi metrologi legal timbangan pasar.</p>
  <h4>Keterkaitan</h4><p>Menempatkan rantai keterlacakan dalam konteks Indonesia. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sertifikat berlabel lokal pasti tertelusur ke SI tanpa mengecek status KAN.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Laboratorium Kalibrasi Terakreditasi KAN</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kompetensi teknis vendor melalui lampiran lingkup akreditasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca nomor akreditasi, lingkup rentang ukur, dan nilai CMC vendor.</p>
  <h4>Poin bahasan</h4><p>Pencarian direktori KAN; kecocokan parameter (blok ukur Grade 0 vs 1 vs interferometri).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lampiran lingkup akreditasi</em>: dokumen resmi KAN yang merinci alat apa saja yang boleh dikalibrasi laboratorium tersebut beserta CMC terbaiknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi tanggal masa berlaku akreditasi sebelum menerbitkan PO kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua vendor sama-sama berakreditasi KAN, tetapi hanya satu yang memiliki CMC cukup kecil untuk Grade 0. Latihan: buat daftar 4 pertanyaan seleksi vendor kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak merekomendasikan merek/vendor komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kepatuhan audit pelanggan. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Memilih vendor kalibrasi semata-mata karena harga termurah tanpa mengecek nilai CMC.</p>
  </details>
  <details>
  <summary><h3>C. Memahami Perbandingan Antar-Laboratorium (ILC)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur konsistensi laboratorium internal terhadap rekan sejawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan skor $E_n$ untuk mengevaluasi hasil uji banding blok ukur.</p>
  <h4>Poin bahasan</h4><p>Uji banding artefak beredar; perhitungan $E_n = |x_{\text{lab}} - x_{\text{ref}}|/\sqrt{U_{\text{lab}}^2+U_{\text{ref}}^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Uji banding (proficiency testing)</em>: pembuktian independen bahwa ketidakpastian yang diklaim laboratorium benar-benar realistis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $|E_n| \le 1$, hasil memuaskan; bila $|E_n|>1$, lakukan investigasi akar masalah suhu, acuan, atau komparator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil lab internal berbeda $+0{,}08\,\mu\text{m}$ dari referensi dengan $U$ gabungan $0{,}10\,\mu\text{m}$ ($E_n=0{,}80$, memuaskan). Latihan: hitung $E_n$ jika selisih menjadi $+0{,}14\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Prosedur statistik lanjutan ISO/IEC 17043 di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mendukung akreditasi ISO/IEC 17025. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Tidak pernah mengikuti uji banding namun mengklaim CMC sangat kecil.</p>
  </details>
  <details>
  <summary><h3>D. Menyiapkan Pengiriman Blok Ukur ke Laboratorium Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerusakan mekanis dan kehilangan selama perjalanan kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengemas kotak blok ukur dengan aman dan mencatat kondisi awal.</p>
  <h4>Poin bahasan</h4><p>Foto kondisi awal; busa penahan rapat; segel anti-buka; permintaan data <em>as-found</em> eksplisit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Instruksi PO kalibrasi</em>: pernyataan tertulis agar lab mencetak data <em>as-found</em>, <em>as-left</em>, koreksi, $U$, serta aturan keputusan yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari pengiriman bertepatan dengan lonjakan suhu/kelembapan ekstrem tanpa pelindung kantong kedap udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyertakan silika gel baru di dalam kotak pengiriman mengurangi risiko korosi selama transit laut. Latihan: susun daftar periksa 4 langkah pra-kirim.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup asuransi logistik.</p>
  <h4>Keterkaitan</h4><p>Menjaga keselamatan aset selama kalibrasi. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengirim blok ukur tanpa pernah meminta data <em>as-found</em> di pesanan pembelian.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kepatuhan Regulasi dan Audit Mutu</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan dokumentasi blok ukur agar siap diaudit setiap saat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun satu folder digital lengkap berisi sertifikat, CMC, log suhu, dan ILC.</p>
  <h4>Poin bahasan</h4><p>Struktur folder: Sertifikat → Ekstraksi → Riwayat Drift → Log Lingkungan → Laporan ILC.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kesiapan audit</em>: kemampuan menyajikan bukti keterlacakan blok ukur dalam waktu kurang dari 5 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui folder segera setelah sertifikat baru diterima dan ditinjau teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: auditor IATF 16949 memeriksa jejak kalibrasi blok $25\,\text{mm}$ dan langsung puas melihat grafik drift 3 tahun. Latihan: susun struktur folder standar untuk lab Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup klausul audit manajemen umum.</p>
  <h4>Keterkaitan</h4><p>Menutup blok kelembagaan Bab 12. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan seluruh sertifikat bertumpuk di laci tanpa pernah dievaluasi kecocokannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Praktis Blok Ukur untuk Kalibrasi Alat Bengkel</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan cara memakai blok ukur kerja (Grade 1/2) untuk memverifikasi kaliper, mikrometer, dan bore gauge.</p>
  <details>
  <summary><h3>A. Verifikasi Kaliper Digital di 4 Titik Rentang</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kesalahan linearitas dan keausan rahang kaliper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kombinasi blok 10, 50, 100, dan 150 mm untuk cek kaliper.</p>
  <h4>Poin bahasan</h4><p>Cek rahang luar, rahang dalam (dengan cincin/aksesoris), dan batang kedalaman.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Uji multi-titik</em>: verifikasi sepanjang rentang kerja untuk memastikan skala tidak meleset di ujung atas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek posisi di pangkal, tengah, dan ujung rahang luar untuk mendeteksi rahang yang mulai terbuka/aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaliper akurat di ujung $10\,\text{mm}$ tetapi meleset $+0{,}04\,\text{mm}$ di $150\,\text{mm}$ akibat kotoran skala. Latihan: pilih 4 ukuran blok untuk kaliper $0$–$200\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian pemakaian kaliper ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan artefak lab kembali ke bengkel. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek angka nol tanpa pernah menguji kaliper dengan blok ukur.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Mikrometer Luar dan Paralelisme Anvil</h3></summary>
  <p><strong>Catatan:</strong> Menguji kesalahan nol, akurasi sekrup, dan kerataan anvil memakai blok ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai seri blok berbeda sudut fasa ulir untuk menguji kesalahan periodik sekrup.</p>
  <h4>Poin bahasan</h4><p>Kombinasi langkah $2{,}5; 5{,}1; 7{,}7; 10{,}3; 15; 25\,\text{mm}$ (memutar posisi sudut drum).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Uji fasa ulir</em>: memilih ukuran blok kelipatan ganjil/pecahan agar pengecekan tidak selalu jatuh pada sudut putar thimble yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>optical parallel</em> jika perlu memeriksa kerataan dan paralelisme dua muka anvil secara visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mikrometer $0$–$25\,\text{mm}$ dicek pada minimal 5–10 titik menggunakan <em>ratchet stop</em> konsisten. Latihan: jelaskan mengapa deret $5; 10; 15; 20; 25$ kurang baik dibanding deret pecahan.</p>
  <h4>Batas Cakupan</h4><p>Mikrometer dalam memakai ring gauge/holder khusus.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kualitas data kalibrasi mikrometer (Buku 23 Bab 9). Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menguji mikrometer hanya di $0$ dan $25\,\text{mm}$.</p>
  </details>
  <details>
  <summary><h3>C. Menyetel Dial Bore Gauge dengan Blok Ukur &amp; Holder</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rahang bantu (<em>jaws</em>) untuk mengubah blok ukur menjadi standar ukuran dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merakit susunan blok ukur dalam <em>holder</em> dengan rahang dalam secara akurat.</p>
  <h4>Poin bahasan</h4><p><em>Gauge block holder</em>; sepasang <em>jaws</em> lengkung; koreksi suhu tangan saat merakit.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Rakit rahang dalam</em>: penggunaan blok ukur sebagai pengatur nol <em>bore gauge</em> bila <em>setting ring</em> ukuran khusus belum tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kencangkan holder secukupnya (jangan sampai membengkokkan blok) lalu diamkan agar suhu stabil sebelum dipakai menyetel nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang diameter $62{,}45\,\text{mm}$ dapat disetel tepat menggunakan susunan blok ukur + jaw saat ring gauge $62{,}45$ tidak tersedia. Latihan: sebutkan dua kesalahan umum saat mengencangkan holder blok ukur.</p>
  <h4>Batas Cakupan</h4><p>Untuk produksi massal tetap utamakan setting ring master.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 2D dan Bab 3B. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut holder sekuat tenaga sehingga merusak kesejajaran blok.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Height Gauge dan Meja Granit</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan blok bertingkat atau susunan blok untuk memeriksa ketegaklurusan kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi titik nol dan tinggi referensi $100$–$300\,\text{mm}$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan blok persegi panjang vertikal; pengecekan ulang pasca-benturan ringan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Cek ketegaklurusan</em>: memastikan gerak vertikal <em>height gauge</em> tidak miring sehingga menambah kesalahan kosinus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan dasar kaki <em>height gauge</em> dan meja granit dari debu sebelum setiap verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: goresan kecil di bawah kaki <em>height gauge</em> menimbulkan goyangan dan kesalahan tinggi $0{,}03\,\text{mm}$. Latihan: susun prosedur cek 3 titik untuk <em>height gauge</em> $300\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan <em>step gauge</em> panjang untuk CMM dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian alat ukur bengkel utama. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menggeser <em>height gauge</em> kasar di atas debu logam meja granit.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Emas Pemakaian Blok Ukur di Lantai Produksi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin pemisahan blok master dan blok kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan protokol akses kotak blok kerja vs kotak blok master.</p>
  <h4>Poin bahasan</h4><p>Master Grade 0 terkunci di lab AC; blok kerja Grade 1/2 untuk bengkel.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Segregasi artefak</em>: aturan keras agar artefak acuan tidak pernah keluar dari ruang iklim terkontrol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat setiap peminjaman blok kerja pada buku log (nama, tanggal, alat yang dicek, status pengembalian).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memisahkan kotak biru (master lab) dan kotak merah (kerja bengkel) langsung menekan risiko blok master tergores. Latihan: tulis 3 aturan peminjaman blok kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit fisik triwulan (Bab 5E).</p>
  <h4>Keterkaitan</h4><p>Menjaga rantai keterlacakan tetap utuh. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan semua operator mengambil blok Grade 0 untuk mengganjal benda kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Blok Ukur Silindris, Step Gauge, dan Artefak Khusus</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan artefak panjang turunan di luar blok persegi panjang ISO 3650 untuk kebutuhan inspeksi modern.</p>
  <details>
  <summary><h3>A. Pin Gauge dan Ring Gauge sebagai Standar Cepat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fungsi artefak silindris Go/No-Go dari blok ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pin/ring gauge untuk inspeksi lubang/poros massal.</p>
  <h4>Poin bahasan</h4><p>Pin gauge (cek lubang); ring gauge (acuan bore gauge/air gauge).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Master ring gauge</em>: cincin baja/karbida presisi dengan diameter dalam tersertifikasi untuk penyetelan cepat tanpa merakit blok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebih cepat dan tahan salah rakit dibanding blok+holder untuk ukuran berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lini mesin CNC memakai master ring gauge $50{,}000\,\text{mm}$ setiap pergantian shift untuk men-nolkan air gauge. Latihan: bandingkan kecepatan setting ring vs blok+holder.</p>
  <h4>Batas Cakupan</h4><p>Rincian Go/No-Go bengkel ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran artefak standar panjang. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pin gauge memiliki ketelitian kelas Grade K.</p>
  </details>
  <details>
  <summary><h3>B. Length Bar dan End Standard untuk Ukuran >1.000 mm</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi keterbatasan berat dan biaya blok persegi panjang di atas 1 meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi batang panjang silindris bertumpuan Airy.</p>
  <h4>Poin bahasan</h4><p>Penampang bundar berlubang/pejal untuk rasio kekakuan terhadap berat yang tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Length bar</em>: standar panjang hingga beberapa meter yang umumnya disambung dengan ulir presisi internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib ditopang di titik Airy ($0{,}211\,L$) dan diaklimatisasi lama sebelum pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: verifikasi mesin bubut panjang atau CMM besar memakai <em>length bar</em> karbon atau baja khusus. Latihan: hitung panjang total dua bar $500\,\text{mm}$ tersambung dengan koreksi masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas survei geodetik jarak jauh.</p>
  <h4>Keterkaitan</h4><p>Memperluas jangkauan di atas batas $1.000\,\text{mm}$ ISO 3650. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengangkat length bar panjang hanya dengan memegang satu ujungnya.</p>
  </details>
  <details>
  <summary><h3>C. Step Gauge untuk Verifikasi CMM dan Mesin Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan deret langkah berjarak tetap tanpa proses wringing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan cara probe CMM mengukur tiap langkah step gauge.</p>
  <h4>Poin bahasan</h4><p>Deret blok keramik/baja terpasang kokoh di rel berkoefisien muai rendah (Invar/karbon).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Step gauge</em>: artefak multi-panjang yang memungkinkan verifikasi akurasi skala CMM dari $0$ hingga $1.000\,\text{mm}$ dalam satu tarikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran dilakukan secara bolak-balik (<em>bi-directional</em>) guna memisahkan kesalahan diameter probe dari kesalahan skala.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CMM diuji dengan step gauge $600\,\text{mm}$ setiap bulan sebagai cek antara kinerja. Latihan: sebutkan satu keunggulan step gauge dibanding menyusun 5 blok ukur terpisah.</p>
  <h4>Batas Cakupan</h4><p>Pengoperasian lengkap CMM dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 24 dengan Buku 28. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan step gauge berdiri miring tanpa kotak penopang kaku.</p>
  </details>
  <details>
  <summary><h3>D. Blok Sudut (Angle Gauge Block) sebagai Turunan Wringing</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan artefak pengukur sudut dengan prinsip tempel yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan dua blok sudut dengan menjumlahkan atau mengurangkan sudutnya.</p>
  <h4>Poin bahasan</h4><p>Prinsip penjumlahan (searah) dan pengurangan (berlawanan arah) blok sudut.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Angle gauge</em>: balok baja miring presisi yang dapat di-<em>wring</em> bersama membentuk sudut dari detik busur hingga $90^{\circ}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bersama <em>autocollimator</em> atau dial indikator di meja granit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggabungkan blok $30^{\circ}$ dan $5^{\circ}$ searah menghasilkan $35^{\circ}$; berlawanan arah menghasilkan $25^{\circ}$. Latihan: susun $27^{\circ}$ dari set yang memiliki $30^{\circ}$ dan $3^{\circ}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas trigonometri navigasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep wringing ke dimensi sudut. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Memasang dua blok sudut terbalik tanpa memeriksa tanda arah lancipnya.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Artefak yang Tepat untuk Kebutuhan Industri</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan perbandingan seluruh artefak Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat keputusan pemilihan antara blok ukur, ring gauge, length bar, dan step gauge.</p>
  <h4>Poin bahasan</h4><p>Matriks: rentang panjang, kecepatan pakai, biaya, dan aplikasi utama.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Portfolio artefak standar</em>: kombinasi minimal alat standar yang mencakup seluruh kebutuhan verifikasi pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokus pada fitur paling sering dipakai dan paling kritis toleransinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik komponen silinder ukuran tetap lebih baik berinvestasi pada 5 ring gauge daripada satu set Grade 0 ekstra. Latihan: pilih artefak optimal untuk 3 skenario pabrik berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi depresiasi aset.</p>
  <h4>Keterkaitan</h4><p>Menutup blok artefak khusus sebelum studi kasus terpadu. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Membeli artefak mahal yang jarang dipakai sepanjang tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pemecahan Masalah (Troubleshooting) di Ruang Kalibrasi</h2></summary>
<p><strong>Catatan:</strong> Mendiagnosis kegagalan umum saat merakit blok, membaca komparator, dan menjalankan laser interferometer.</p>
  <details>
  <summary><h3>A. Diagnosis Blok Ukur Gagal Wringing</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi 4 penyebab utama blok tidak mau menempel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan cek dari yang paling sering terjadi (debu → minyak → geram → keausan).</p>
  <h4>Poin bahasan</h4><p>Uji visual, uji usap kain mikro, uji <em>optical flat</em>, dan pemeriksaan tepi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pohon masalah wringing</em>: langkah sistematis mencegah pemaksaan geser yang justru merusak permukaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berhenti begitu terasa hambatan kasar — bersihkan ulang dan periksa cahaya miring untuk melihat geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 80% kasus gagal wringing di ruang lembap ternyata akibat sisa lapisan minyak pelindung yang terlalu tebal. Latihan: urutkan tindakan saat dua blok tiba-tiba macet.</p>
  <h4>Batas Cakupan</h4><p>Jangan pernah memukul blok untuk memisahkannya.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 3. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Memaksa menekan dan memutar lebih keras ketika terasa ada pasir di antara dua blok.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Angka Komparator Melompat atau Drift</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyebab termal, getaran, dan elektronika indikator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran satu arah (suhu) dari osilasi acak (getaran/debu).</p>
  <h4>Poin bahasan</h4><p>Amati tren 5 menit tanpa menyentuh blok; cek sensor suhu; cek kabel LVDT.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Pola drift komparator</em>: pergeseran linier lambat umumnya menandakan belum tercapainya kesetimbangan termal blok/tangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup jendela/kipas → beri waktu diam 15 menit → uji ulang kestabilan nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bacaan bergeser $-0{,}15\,\mu\text{m}$ dalam 10 menit tepat setelah operator meletakkan blok tanpa pinset. Latihan: diagnosis penyebab bila bacaan melompat $\pm 0{,}5\,\mu\text{m}$ secara teratur tiap 3 detik.</p>
  <h4>Batas Cakupan</h4><p>Kerusakan sensor internal LVDT perlu diservis OEM.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketangguhan kerja Bab 6. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mencatat angka komparator secepat mungkin sebelum jarum berhenti bergerak.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Sinyal Laser Interferometer Lemah/Putus</h3></summary>
  <p><strong>Catatan:</strong> Menangani peringatan <em>beam strength low</em> saat kalibrasi mesin panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kesegarisan sinar (<em>beam alignment</em>) dan kebersihan optik.</p>
  <h4>Poin bahasan</h4><p>Uji target kartu di ujung jauh vs ujung dekat; bersihkan lensa dengan kertas optik.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Beam alignment</em>: penyetelan posisi dan sudut kepala laser agar berkas pantul kembali tepat ke lubang penerima di sepanjang langkah penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila sinyal putus di satu titik tetap, cek apakah ada kabel/debu menghalangi atau sudut rel melengkung tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sinyal laser stabil hingga $400\,\text{mm}$ lalu hilang di $800\,\text{mm}$ menandakan sudut kepala laser sedikit miring dari sumbu gerak. Latihan: sebutkan dua langkah awal memeriksa sinyal lemah.</p>
  <h4>Batas Cakupan</h4><p>Jangan menyentuh permukaan cermin optik dengan jari.</p>
  <h4>Keterkaitan</h4><p>Mendukung kelancaran Bab 10. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan kekuatan sinyal rendah saat merekam data.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Selisih Besar Terhadap Sertifikat Tahun Lalu</h3></summary>
  <p><strong>Catatan:</strong> Menginvestigasi lonjakan penyimpangan mendadak pada satu blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah selisih berasal dari salah baca nominal, suhu, atau kerusakan nyata.</p>
  <h4>Poin bahasan</h4><p>Periksa ulang identitas/nomor seri blok, koreksi suhu, dan status komparator.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Verifikasi ulang independen</em>: selalu ulangi pengukuran dengan acuan lain sebelum menyatakan blok gagal/rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila terbukti bergeser nyata, lakukan prosedur OOT (Buku 23 Bab 10E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok $25\,\text{mm}$ tampak meleset $+1{,}2\,\mu\text{m}$ ternyata akibat sensor suhu menempel pada kabel lampu panas. Latihan: susun daftar 4 cek sebelum menerbitkan laporan OOT blok ukur.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan investigasi laboratorium eksternal.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah tuduh terhadap aset bagus. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Langsung membuang blok mahal pada bacaan anomali pertama.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Solusi Cepat 5 Masalah Paling Sering</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kartu referensi cepat di meja laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk solusi awal dalam waktu kurang dari 1 menit.</p>
  <h4>Poin bahasan</h4><p>5 masalah: gagal wring, drift nol, sinyal laser hilang, beda hasil lab lain, dan noda karat awal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Kartu troubleshooting meja</em>: panduan ringkas satu halaman yang mengurangi waktu henti kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempelkan salinan laminasi di dekat meja komparator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operator baru dapat segera mengatasi drift termal dengan menunggu aklimatisasi alih-alih mengubah tombol kalibrasi. Latihan: lengkapi satu baris masalah lokal yang pernah terjadi di lab Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbaikan mekanik presisi pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan alat bantu praktis. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mengubah penyetelan perangkat lunak komparator tanpa mendiagnosis penyebab fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi Kasus Terpadu: Kalibrasi Set Blok Ukur Grade 1</h2></summary>
<p><strong>Catatan:</strong> Menjalankan simulasi penuh mulai dari penerimaan kotak hingga keputusan lulus-tolak dan terbit laporan.</p>
  <details>
  <summary><h3>A. Tahap 1: Pemeriksaan Awal dan Persiapan Lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menerima set blok M-47 Grade 1 dan memeriksa kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi 4 syarat pra-kalibrasi sebelum menyentuh tombol komparator.</p>
  <h4>Poin bahasan</h4><p>Hitung 47 blok, bersihkan, cek optical flat, aklimatisasi di pelat aluminium pada $20{,}2\,^{\circ}\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gerbang pra-kalibrasi</em>: seluruh blok wajib lolos inspeksi visual dan wringing sebelum diukur panjangnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat suhu, RH ($48\%$), dan tekanan barometer; pastikan master Grade 0 bersertifikat aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu blok $1{,}005\,\text{mm}$ menunjukkan goresan ringan di tepi — ditangani hati-hati dengan batu halus lalu lolos uji optical flat. Latihan: tulis catatan penerimaan awal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan verifikasi kontrak.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 3 dan Bab 11. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan tahap aklimatisasi karena jadwal audit mendesak.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 2: Pengukuran 5 Titik Blok Nominal 50 mm</h3></summary>
  <p><strong>Catatan:</strong> Mengolah data siklus R–U–R nyata pada satu blok contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $l_c$ dan $v$ dari lembar pencatatan simulasi.</p>
  <h4>Poin bahasan</h4><p>Data 5 titik (tengah + 4 sudut); rata-rata selisih terhadap acuan Grade 0.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lembar kerja 5 titik</em>: pencatatan transparan agar auditor dapat memverifikasi ulang setiap titik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $l_c$ (titik pusat) dan $v = l_{\max} - l_{\min}$; terapkan koreksi suhu diferensial bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: master $l_{s,20}=50{,}00004\,\text{mm}$, selisih titik tengah $+0{,}10\,\mu\text{m}$, variasi sudut $0{,}09\,\mu\text{m}$ memberi $l_c=50{,}00014\,\text{mm}$. Latihan: hitung deviasi terhadap nominal $50\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Gunakan presisi penuh selama menghitung.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6B–C. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mencampur data sebelum dan sesudah pembersihan.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 3: Evaluasi Ketidakpastian dan Putusan Grade 1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan deviasi dan variasi terhadap batas ISO 3650.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan LULUS, ZONA RAGU, atau TOLAK berdasarkan ISO 14253-1.</p>
  <h4>Poin bahasan</h4><p>Deviasi $+0{,}14\,\mu\text{m}$, variasi $0{,}09\,\mu\text{m}$, ketidakpastian diperluas $U=0{,}09\,\mu\text{m}$ ($k=2$).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Verifikasi guard band</em>: memeriksa apakah $|\text{deviasi}| + U \le t_e$ dan $v \le t_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan hasil ke tabel laporan akhir beserta status masing-masing blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seluruh nilai berada jauh di dalam batas Grade 1 sehingga blok dinyatakan lulus penuh. Latihan: tentukan status jika deviasi ternyata mendekati batas atas $t_e$.</p>
  <h4>Batas Cakupan</h4><p>Bila masuk zona ragu, lakukan pengukuran ulang atau kirim ke lab primer.</p>
  <h4>Keterkaitan</h4><p>Integrasi penuh Bab 7 dan ISO 14253-1 (Buku 23). Sumber: [S3] ISO 14253-1:2017.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan lulus tanpa mencantumkan $U$.</p>
  </details>
  <details>
  <summary><h3>D. Tahap 4: Penulisan Sertifikat Internal &amp; Pembaruan Tren</h3></summary>
  <p><strong>Catatan:</strong> Mengarsipkan hasil untuk pemantauan drift tahun berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum data ke dalam tabel sertifikat ringkas.</p>
  <h4>Poin bahasan</h4><p>Muat identitas set, tanggal, acuan master Grade 0, suhu/RH, deviasi, variasi, $U$, $k$, dan tanda tangan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Sertifikat lengkap siap audit</em>: satu dokumen ringkas yang menjadi acuan bengkel selama 12 bulan ke depan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan nilai deviasi ke grafik riwayat tahunan untuk melacak laju keausan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbandingan terhadap tahun lalu menunjukkan blok $50\,\text{mm}$ hanya bergeser $-0{,}02\,\mu\text{m}$ (sangat stabil). Latihan: buat catatan kaki rekomendasi interval tahun depan.</p>
  <h4>Batas Cakupan</h4><p>Sertifikat internal berbeda status hukum dari sertifikat KAN.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus kalibrasi satu blok penuh. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tabel hanya sebagai file sementara tanpa tanda tangan penanggung jawab.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Utama dari Studi Kasus Grade 1</h3></summary>
  <p><strong>Catatan:</strong> Merangkum disiplin kerja terpenting bagi teknisi lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tiga titik paling rawan kesalahan selama proses kalibrasi blok.</p>
  <h4>Poin bahasan</h4><p>Tiga titik rawan: kebersihan/wringing, stabilitas suhu $20\,^{\circ}\text{C}$, dan konsistensi koreksi acuan.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Budaya disiplin laboratorium</em>: ketelitian sub-mikrometer hanya tercapai dari kebiasaan kecil yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan peninjauan silang oleh rekan kedua pada 10% blok secara acak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu lupa mencatat suhu $+1\,^{\circ}\text{C}$ sudah jauh lebih merusak hasil daripada semua kesalahan bulat desimal. Latihan: tetapkan satu perbaikan kecil di lab Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambahkan rumus baru.</p>
  <h4>Keterkaitan</h4><p>Menuju evaluasi biaya lab di Bab 17. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Tergesa-gesa menyelesaikan 47 blok dalam satu jam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Perencanaan Investasi Laboratorium Panjang Industri</h2></summary>
<p><strong>Catatan:</strong> Membantu manajer memutuskan cakupan kapabilitas lab internal dibanding mengandalkan layanan kalibrasi eksternal.</p>
  <details>
  <summary><h3>A. Menghitung Beban Kalibrasi Tahunan Perusahaan</h3></summary>
  <p><strong>Catatan:</strong> Menilai berapa banyak kaliper, mikrometer, dan set blok yang dimiliki pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi biaya kalibrasi eksternal tahunan vs biaya operasional lab internal.</p>
  <h4>Poin bahasan</h4><p>Jumlah alat × frekuensi kalibrasi × biaya rata-rata; waktu henti alat saat dikirim keluar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Titik impas lab internal</em>: jumlah minimum alat ukur yang membuat pembelian komparator dan ruang iklim AC menjadi ekonomis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan juga biaya pemeliharaan ruang AC 24 jam, gaji teknisi, dan kalibrasi master Grade 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pabrik dengan $>150$ alat ukur umumnya balik modal membangun lab verifikasi internal dalam 2–3 tahun. Latihan: hitung total tagihan kalibrasi tahunan pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Analisis NPV lengkap berada di Ekonomi Teknik.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7E ke skala pabrik. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung harga beli komparator tanpa menghitung biaya kontrol AC 24 jam.</p>
  </details>
  <details>
  <summary><h3>B. Memilih Tahapan Pembangunan: Ruang Inspeksi → Lab Internal → Akreditasi KAN</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pembangunan fasilitas berlebihan sejak hari pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tingkat kematangan yang tepat sesuai kebutuhan audit pelanggan.</p>
  <h4>Poin bahasan</h4><p>Tahap 1 (cek antara); Tahap 2 (kalibrasi internal tertelusur); Tahap 3 (akreditasi ISO/IEC 17025).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Strategi bertahap</em>: membangun kompetensi dasar dan kestabilan suhu sebelum mengejar akreditasi eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mendaftar akreditasi KAN sebelum data kestabilan lingkungan dan hasil ILC memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: UKM manufaktur cukup di Tahap 2 untuk menghemat biaya sementara tetap mengirim master ke lab KAN. Latihan: tentukan tahap ideal bagi perusahaan Anda saat ini.</p>
  <h4>Batas Cakupan</h4><p>Biaya asesmen akreditasi bervariasi tiap tahun.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pertumbuhan jangka panjang lab. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Langsung membeli interferometer primer saat baru memiliki 20 kaliper.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur Anggaran Pengadaan Set Blok dan Komparator</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kualitas merek, ketersediaan suku cadang, dan dukungan servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun spesifikasi teknis minimum RFQ (<em>Request for Quotation</em>).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi: rentang ukur, resolusi LVDT, standar sertifikat awal, garansi, dan ketersediaan servis lokal.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Spesifikasi pengadaan netral</em>: daftar parameter kinerja objektif tanpa mengunci satu merek dagang tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu minta sertifikat kalibrasi pabrik atau terakreditasi ISO/IEC 17025 disertakan pada pengiriman pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komparator LVDT dengan resolusi $0{,}01\,\mu\text{m}$ sudah mencukupi sebagian besar pabrik Grade 0/1. Latihan: tulis 5 baris spesifikasi teknis untuk pembelian set blok M-87.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbandingan harga vendor komersial.</p>
  <h4>Keterkaitan</h4><p>Melindungi anggaran modal perusahaan. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Membeli blok ukur tanpa sertifikat keterlacakan demi menghemat sedikit biaya.</p>
  </details>
  <details>
  <summary><h3>D. Pelatihan dan Sertifikasi Kompetensi Teknisi Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan operator mampu menjaga disiplin suhu, wringing, dan pengolahan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang silabus pelatihan dasar 3 hari untuk teknisi baru.</p>
  <h4>Poin bahasan</h4><p>Materi: prinsip ISO 3650, praktik wringing, pengoperasian komparator, dan anggaran GUM dasar.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Uji kompetensi praktik</em>: penilaian kemampuan langsung teknisi mengkalibrasi 3 blok acak dan membandingkannya terhadap nilai master.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ulang kompetensi setahun sekali melalui uji banding internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: investasi pelatihan singkat sering menurunkan variasi operator lebih besar daripada mengganti alat. Latihan: susun agenda pelatihan hari pertama.</p>
  <h4>Batas Cakupan</h4><p>Program sertifikasi resmi mengacu lembaga pelatihan terakreditasi.</p>
  <h4>Keterkaitan</h4><p>Mengurangi ketergantungan pada satu orang teknisi senior. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan instrumen sub-mikrometer ke teknisi baru tanpa pendampingan.</p>
  </details>
  <details>
  <summary><h3>E. Indikator Kinerja (KPI) Laboratorium Panjang</h3></summary>
  <p><strong>Catatan:</strong> Memantau kesehatan operasional lab secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak 4 KPI inti lab: ketepatan waktu, % OOT, waktu henti alat, dan hasil ILC.</p>
  <h4>Poin bahasan</h4><p>Turn-around time (hari), tingkat temuan OOT (%), hasil $E_n$ ILC, dan % kepatuhan jadwal kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Dasbor lab internal</em>: ringkasan 1 halaman bulanan agar manajemen melihat nilai nyata lab.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga agar % OOT yang rendah diikuti tinjauan interval kalibrasi yang sehat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keberhasilan lab internal memangkas waktu kalibrasi alat bengkel dari 14 hari kirim keluar menjadi 1 hari selesai. Latihan: pilih 2 target KPI realistis tahun pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas KPI perawatan mesin umum (rumpun RCM).</p>
  <h4>Keterkaitan</h4><p>Menutup aspek manajerial Bab 17. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur jumlah sertifikat tercetak tanpa memantau mutu hasil ukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Penguasaan dan Transisi ke Buku Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup yang merangkum langkah aksi 90 hari serta transisi ke profilometri permukaan (Buku 25) dan toleransi ISO (Buku 26).</p>
  <details>
  <summary><h3>A. Bulan 1: Inventarisasi dan Audit Fisik Seluruh Blok Ukur</h3></summary>
  <p><strong>Catatan:</strong> Memastikan semua artefak panjang yang dimiliki terdata, bersih, dan tersegregasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan audit fisik kotak blok dan memisahkan master vs kerja.</p>
  <h4>Poin bahasan</h4><p>Daftar nomor seri, kelas ISO/ASME, tanggal berlaku sertifikat, dan hasil uji optical flat.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Baseline artefak panjang</em>: catatan bersih status fisik seluruh set blok yang menjadi titik tolak perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan blok rusak/gagal wringing segera dan jadwalkan penggantian satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit sering menemukan 2 kotak berbeda yang tercampur sehingga perlu ditata ulang. Latihan: lakukan audit cepat 1 kotak blok minggu ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kalibrasi resmi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 dan Bab 5E. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan kalibrasi tanpa memeriksa kelengkapan set.</p>
  </details>
  <details>
  <summary><h3>B. Bulan 2: Standardisasi Prosedur Suhu dan Kalibrasi Pembanding</h3></summary>
  <p><strong>Catatan:</strong> Mengaktifkan log suhu/RH dan template anggaran pembanding di spreadsheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan kalibrasi pembanding internal 5 titik lengkap dengan koreksi suhu.</p>
  <h4>Poin bahasan</h4><p>Logger suhu aktif; SOP wringing laminasi; template spreadsheet Bab 7 tervalidasi.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Operasionalisasi lab tertelusur</em>: peralihan dari kalibrasi informal menjadi prosedur baku terdokumentasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan tinjauan sejawat pada 1 laporan perdana sebelum digunakan resmi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tim lab mulai mencetak label kalibrasi dengan tanggal dan nilai koreksi utama. Latihan: jalankan simulasi kalibrasi 1 blok $25\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Komparator dan master harus dalam status aktif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6, 7, dan 11. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus tanpa melakukan uji nol.</p>
  </details>
  <details>
  <summary><h3>C. Bulan 3: Uji Banding Internal dan Audit Kesiapan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil pengukuran lab konsisten terhadap acuan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan satu siklus uji banding $E_n$ sederhana.</p>
  <h4>Poin bahasan</h4><p>Bandingkan hasil internal pada 1 blok bersertifikat eksternal baru; hitung $|E_n|$.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Verifikasi akhir 90 hari</em>: bukti objektif bahwa proses kalibrasi panjang perusahaan sudah handal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan seluruh hasil ke folder audit terstruktur (Bab 12E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil $|E_n| = 0{,}65$ membuktikan prosedur internal berjalan konsisten dan siap diaudit pelanggan. Latihan: susun laporan ringkas pencapaian 90 hari.</p>
  <h4>Batas Cakupan</h4><p>Uji banding resmi akreditasi mengikuti skema penyelenggara.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran mutu Bab 12C. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan evaluasi ulang dengan acuan luar.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan Formula dan Konstanta Cepat Buku 24</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh rumus inti dalam satu halaman pegangan meja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengingat kembali 5 konstanta utama (suhu $20\,^{\circ}\text{C}$, $\alpha$ baja, Airy $0{,}211\,L$, $\lambda_{\text{He-Ne}}$, dan $\lambda/2$).</p>
  <h4>Poin bahasan</h4><p>Tabel saku konstanta panjang, wringing, dan interferometri.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Lembar rujukan saku</em>: ringkasan formula harian untuk teknisi laboratorium.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu satuan homogen (mm/$\mu$m) saat menghitung koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk blok baja $100\,\text{mm}$, $1\,^{\circ}\text{C} \approx 1{,}15\,\mu\text{m}$; 1 frinji He-Ne $\approx 0{,}316\,\mu\text{m}$. Latihan: cetak kartu saku 5 baris untuk ditaruh di meja lab.</p>
  <h4>Batas Cakupan</h4><p>Jangan menggantikan standar resmi ISO 3650.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali seluruh Bab 1–16. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Menghafal angka konstanta tanpa mengingat satuannya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Sebelum Membeli atau Mengirim Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemborosan biaya akibat spesifikasi yang kurang lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meninjau 5 syarat utama sebelum menandatangani PO kalibrasi blok ukur.</p>
  <h4>Poin bahasan</h4><p>Cek standar (ISO 3650/ASME), kelas, CMC vendor, permintaan <em>as-found</em>, dan kondisi pengiriman.</p>
  <h4>Definisi &amp; notasi</h4><p><em>Gerbang PO kalibrasi</em>: memastikan data yang pulang dari vendor siap langsung dipakai dalam anggaran GUM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan vendor memahami keharusan mencantumkan $U$ dan $k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghematan waktu koordinasi saat sertifikat datang lengkap sejak pengiriman pertama. Latihan: tinjau satu draf PO kalibrasi lama Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup syarat kontrak hukum pembayaran.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek operasional pengadaan. Sumber: [S2] JCGM 100:2008.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan PO hanya menulis 'Kalibrasi blok ukur 1 set'.</p>
  </details>
  <details>
  <summary><h3>F. Transisi ke Buku 25 (Roughness), Buku 26 (Toleransi), dan Buku 28 (CMM)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jalur pengembangan kompetensi berikutnya di rumpun Metrologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan buku berikutnya sesuai tantangan pekerjaan mereka.</p>
  <h4>Poin bahasan</h4><p>Buku 25 (kekasaran permukaan $R_a/R_z$ &amp; profilometri); Buku 26 (toleransi &amp; fit ISO 286); Buku 28 (CMM).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Peta jalan rumpun</em>: panduan pemilihan materi lanjutan agar pembaca tetap fokus dan terarah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lanjutkan ke Buku 25 bila berurusan dengan kualitas muka ukur/finishing, atau ke Buku 26 untuk menetapkan toleransi gambar perakitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur QA yang sudah menguasai keterlacakan panjang kini siap mengevaluasi kekasaran permukaan komponen presisi di Buku 25. Latihan: pilih satu topik lanjutan untuk dipelajari bulan depan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang bahasan buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkup Buku 24 secara rapi. Sumber: [S1] ISO 3650:1998 (Axiospec 2026).</p>
  <h4>Kesalahan umum</h4><p>Mencari tabel fit lubang-poros ISO 286 di dalam buku standar blok ukur.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> Axiospec (2026) — <em>Gauge Block Calibration: Grades, Methods and Intervals</em>, merujuk ISO 3650:1998 (dikonfirmasi 2025), ASME B89.1.9-2023, DKD-R 4-3 Blatt 3.1 (PTB), dan panduan NPL/CEM (<a href="https://axiospec.com/guides/gauge-block-calibration">https://axiospec.com/guides/gauge-block-calibration</a>).</li>
<li><strong>[S2]</strong> JCGM / BIPM (2008, koreksi minor 2010) — <em>JCGM 100:2008: Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM)</em> (<a href="https://www.bipm.org/en/doi/10.59161/jcgm100-2008e">DOI: 10.59161/JCGM100-2008E</a>; <a href="https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf">PDF BIPM</a>).</li>
<li><strong>[S3]</strong> ISO (2017) — <em>ISO 14253-1:2017: Geometrical product specifications (GPS) — Inspection by measurement — Decision rules for verifying conformity or nonconformity with specifications</em> (<a href="https://cdn.standards.iteh.ai/samples/70137/31920dd05e78484d92aa4c03f205469b/ISO-14253-1-2017.pdf">Cuplikan resmi ISO 14253-1:2017</a>).</li>
</ol>
