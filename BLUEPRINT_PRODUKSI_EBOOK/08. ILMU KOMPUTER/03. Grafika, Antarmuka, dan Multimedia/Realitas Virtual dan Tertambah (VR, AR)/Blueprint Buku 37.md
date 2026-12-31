<h1>Blueprint Buku 37 — Metaverse: Konsep dan Realitas</h1>

<h2>Daftar Bab Buku 37</h2>

<p><strong>Batas Cakupan:</strong> Metaverse (konsep, platform: VRChat, Horizon Worlds; interoperabilitas; digital twin; NFT sekilas); aplikasi (industri, sosial); aplikasi di Indonesia (startup). TIDAK membahas NFT detail (dibahas di Buku 18, rumpun Kriptografi Terapan dan Keamanan Data (Blockchain: Hash dan Konsensus Dasar)). Materi optik dan perangkat keras VR (Buku 33), algoritma SLAM dan ArUco internal (Buku 34), pemrograman WebXR di peramban (Buku 35), serta aplikasi VR/AR operasional medis, pendidikan, dan pabrik (Buku 36) tidak diulang di buku ini.</p>

<details open>
<summary><h2>Bab 1: Definisi, Sejarah, dan Empat Pilar Metaverse</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah evolusi konsep metaverse dari fiksi spekulatif hingga definisi ilmiah mutakhir beserta empat pilar pembentuknya agar pembaca memisahkan realitas teknis dari sensasi pemasaran.</p>

  <details open>
  <summary><h3>A. Etimologi dan Evolusi Historis Dunia Virtual 3D</h3></summary>

  <p><em>Dari literatur fiksi hingga konvergensi internet spasial (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelusuri perubahan makna metaverse dari novel fiksi tahun 1992 hingga era platform multi-pengguna waktu nyata. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal kata Yunani meta (melampaui) dan universe (alam semesta)</li>
    <li>Tonggak dunia virtual teks, 2D grafis, hingga 3D persisten</li>
    <li>Perbedaan dunia virtual terisolasi dan internet spasial terhubung</li>
    <li>Faktor pendorong adopsi komputasi awan dan XR modern</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metaverse didefinisikan sebagai alam semesta pascarealitas yang persisten dan multi-pengguna, memadukan realitas fisik dengan virtualitas digital (Mystakidis, 2022). Notasi indeks evolusi generasi virtual ditulis G_v dengan rentang 1 sampai 4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan tahun peluncuran platform pembanding. 2. Identifikasi dimensi visual (teks, 2D, 3D). 3. Nilai status persistensi dunia saat pengguna keluar. 4. Hitung indeks pertumbuhan pengguna tahunan CAGR = (U_t / U_0)^(1/n) - 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah platform dunia virtual mencatat 2.000.000 pengguna aktif pada 2020 dan meningkat menjadi 6.750.000 pada 2023 (n = 3). CAGR = (6.750.000 / 2.000.000)^(1/3) - 1 = 3,375^(1/3) - 1 = 1,5 - 1 = 0,50 atau 50,0% per tahun. Latihan: Hitung CAGR jika jumlah pengguna naik dari 1.200.000 menjadi 2.073.600 dalam 3 tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas sejarah konseptual dan metrik pertumbuhan; rincian optik perangkat keras VR berada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan konseptual bagi Bab 2 (arsitektur ekosistem) dan Bab 18 (evaluasi realitas vs hype).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan setiap gim daring multipemain dengan metaverse penuh tanpa syarat persistensi dan kontinuitas identitas.</p>
  </details>

  <details open>
  <summary><h3>B. Empat Pilar Metaverse: Realisme, Ubikuitas, Interoperabilitas, dan Skalabilitas</h3></summary>

  <p><em>Kerangka evaluatif untuk membedakan dunia virtual biasa dari metaverse sejati (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tingkat kematangan sebuah platform berdasarkan empat pilar ilmiah utama. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Realisme imersif pada tingkat visual, audio, dan interaksi fisik</li>
    <li>Ubikuitas akses lintas perangkat dan kontinuitas identitas avatar</li>
    <li>Interoperabilitas data, aset, serta status lintas platform</li>
    <li>Skalabilitas server untuk menangani pengguna konkuren masif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kematangan empat pilar dinyatakan sebagai M_4 = (w_1 R + w_2 U + w_3 I + w_4 S) / 100 dengan tiap komponen bernilai 0 sampai 100 dan jumlah bobot w_1 + w_2 + w_3 + w_4 = 100 (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan bobot sesuai tujuan penggunaan (standar masing-masing 25). 2. Beri nilai 0–100 tiap pilar berbasis bukti teknis. 3. Hitung rata-rata berbobot M_4. 4. Klasifikasikan: di bawah 50 (awal), 50–74 (transisi), 75–100 (matang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Platform X memperoleh nilai realisme R = 80, ubikuitas U = 70, interoperabilitas I = 30, dan skalabilitas S = 60 dengan bobot merata 25. Skor M_4 = (25 x 80 + 25 x 70 + 25 x 30 + 25 x 60) / 100 = (2.000 + 1.750 + 750 + 1.500) / 100 = 60,0 (kategori transisi). Latihan: Hitung skor M_4 jika interoperabilitas dinaikkan menjadi 70 dengan bobot tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada taksonomi kematangan tingkat platform; standar teknis interoperabilitas dibedah di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan rubrik penilaian yang digunakan kembali pada Bab 3, Bab 4, dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi bobot nol pada interoperabilitas sehingga platform tertutup tampak sudah matang sebagai metaverse.</p>
  </details>

  <details open>
  <summary><h3>C. Tujuh Karakteristik Inti Menurut Perspektif Industri</h3></summary>

  <p><em>Menelaah sifat sinkron, persisten, dan ekonomi berfungsi penuh (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan tujuh syarat industri metaverse menjadi indikator operasional yang dapat diuji. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat persisten tanpa tombol reset atau jeda global</li>
    <li>Pengalaman sinkron bagi pengguna dalam waktu nyata</li>
    <li>Ketiadaan batas kaku jumlah pengguna konkuren secara prinsip</li>
    <li>Ekonomi berfungsi penuh dengan penciptaan nilai oleh kreator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kesiapan sinkronisasi K_s = N_berhasil / N_target dikalikan 100%, dengan N_berhasil menyatakan jumlah pengguna konkuren yang bertahan di bawah ambang latensi 150 ms (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan target kapasitas sesi N_target. 2. Lakukan uji beban bertahap. 3. Catat jumlah klien dengan latensi di bawah 150 ms. 4. Hitung K_s dan bandingkan terhadap SLA minimal 95,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah konser virtual menargetkan N_target = 4.000 pengguna konkuren dalam satu ruang logis. Saat uji beban, 3.680 klien menerima latensi di bawah 150 ms. Maka K_s = (3.680 / 4.000) x 100% = 92,0%, masih di bawah SLA 95,0%. Latihan: Berapa tambahan klien yang harus memenuhi ambang latensi agar K_s mencapai tepat 97,5%?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur blockchain untuk transaksi ekonomi secara rinci (dirujuk ke Buku 18).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi empat pilar akademik pada Subbab 1.B dengan tolok ukur produk industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang obrolan sementara yang terhapus seusai sesi sudah memenuhi kriteria persistensi.</p>
  </details>

  <details open>
  <summary><h3>D. Taksonomi Tiga Komponen dan Tiga Pendekatan Metaverse</h3></summary>

  <p><em>Memetakan perangkat keras, perangkat lunak, konten, interaksi, implementasi, dan aplikasi (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan studi kasus metaverse ke dalam matriks tiga komponen dan tiga pendekatan rekayasa. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen perangkat keras, perangkat lunak, dan konten digital</li>
    <li>Pendekatan interaksi pengguna, implementasi sistem, dan aplikasi</li>
    <li>Keterkaitan lapisan infrastruktur terhadap pengalaman sosial</li>
    <li>Identifikasi celah riset dan hambatan implementasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks cakupan arsitektur C_3x3 berisi sembilan sel bernilai biner 1 (terpenuhi) atau 0 (belum terpenuhi), sehingga indeks kelengkapan arsitektur adalah I_a = (jumlah sel bernilai 1) / 9 x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel 3 baris komponen dan 3 kolom pendekatan. 2. Periksa dokumentasi sistem untuk setiap sel. 3. Jumlahkan sel yang sudah memiliki implementasi teruji. 4. Bagi dengan 9 untuk memperoleh persentase kelengkapan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah prototipe kampus virtual telah memenuhi 6 dari 9 sel matriks (kurang pada perangkat keras interaksi, implementasi skalabilitas konten, dan aplikasi konten lintas prodi). Indeks kelengkapan I_a = (6 / 9) x 100% = 66,67%. Latihan: Tentukan berapa sel tambahan yang harus dipenuhi agar I_a melampaui 85,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan perangkat keras pada peran sistemik; detail sensor HMD ada di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke pemetaan ekosistem berlapis pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memfokuskan anggaran hanya pada pembuatan konten 3D tanpa membangun lapisan perangkat lunak dan interaksi.</p>
  </details>

  <details open>
  <summary><h3>E. Membedakan Metaverse, Gim Video, dan Internet Web 2.0</h3></summary>

  <p><em>Garis batas konseptual yang mencegah klaim berlebihan pada produk digital (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan metaverse terhadap gim daring konvensional dan jejaring sosial Web 2.0 berdasarkan dimensi teknis dan sosial. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi spasialitas 2D datar versus 3D terwujud</li>
    <li>Kontinuitas aset dan identitas antar-pengalaman</li>
    <li>Keterbukaan kreasi konten buatan pengguna (UGC)</li>
    <li>Batas ekonomi tertutup penerbit versus ekonomi lintas platform</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor diferensiasi D_m dihitung dari selisih rata-rata lima indikator (skala 1–5) antara kandidat metaverse dan rata-rata pembanding Web 2.0: D_m = rata-rata kandidat - rata-rata pembanding (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nilai lima indikator (spasial, persistensi, identitas, UGC, interoperabilitas) pada kandidat. 2. Nilai indikator sama pada pembanding. 3. Hitung rata-rata masing-masing. 4. Evaluasi selisih D_m; nilai di atas 1,50 menunjukkan lompatan generasi nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kandidat memperoleh skor [4, 4, 3, 4, 2] dengan rata-rata 17 / 5 = 3,40. Platform Web 2.0 pembanding memperoleh [1, 3, 2, 3, 1] dengan rata-rata 10 / 5 = 2,00. Maka D_m = 3,40 - 2,00 = 1,40, belum mencapai ambang 1,50. Latihan: Jika skor interoperabilitas kandidat meningkat dari 2 menjadi 4, hitung ulang nilai D_m.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembedaan konseptual; perancangan mekanika gim hiburan dibahas pada Buku 18–22.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar kritis sebelum memasuki analisis platform spesifik pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyematkan label metaverse pada situs web 3D statis hanya demi daya tarik pemasaran.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 2: Arsitektur Ekosistem dan Kontinum Digital Twin–Native</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan tahapan dualitas fisik-digital serta arsitektur tujuh lapisan yang menopang operasional ekosistem metaverse skala besar.</p>

  <details open>
  <summary><h3>A. Tahap I: Digital Twin sebagai Fondasi Representasi Fisik</h3></summary>

  <p><em>Memindahkan atribut dunia nyata ke ruang komputasi secara akurat (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran tahap pertama kontinum dualitas fisik-digital dalam membentuk dasar lingkungan metaverse. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Digitalisasi geometri, tekstur, dan perilaku objek fisik</li>
    <li>Sinkronisasi data berkala dari sensor ke replika maya</li>
    <li>Pemisahan antara model 3D statis dan kembaran dinamis</li>
    <li>Contoh pemanfaatan awal pada pabrik dan gedung pintar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi spasial model digital twin dinyatakan dengan galat rata-rata posisi e_p = (jumlah jarak absolut titik ukur ke model) / n dalam satuan sentimeter (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih n titik kontrol terukur di lokasi fisik. 2. Ukur deviasi koordinat terhadap model 3D. 3. Hitung rata-rata e_p. 4. Bandingkan terhadap toleransi aplikasi (gedung: di bawah 5 cm; mesin presisi: di bawah 0,5 cm).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran 5 titik kontrol pada ruang server menghasilkan deviasi 2,4 cm, 3,1 cm, 1,8 cm, 2,9 cm, dan 2,3 cm. Nilai e_p = (2,4 + 3,1 + 1,8 + 2,9 + 2,3) / 5 = 12,5 / 5 = 2,50 cm, memenuhi toleransi gedung. Latihan: Jika satu titik kontrol memiliki deviasi 6,0 cm menggantikan 2,3 cm, hitung ulang e_p.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada posisi digital twin dalam peta besar metaverse; rincian pemodelan siklus hidup ada di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Mengawali rangkaian kontinum menuju Subbab 2.B (digital native) dan Subbab 2.C (surealitas).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap foto panorama 360 derajat sudah setara dengan digital twin yang memiliki status objek dinamis.</p>
  </details>

  <details open>
  <summary><h3>B. Tahap II: Digital Native dan Lahirnya Konten Buatan Pengguna</h3></summary>

  <p><em>Saat penghuni maya menciptakan objek tanpa padanan fisik (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan transisi dari sekadar meniru dunia nyata menuju penciptaan artefak dan ekosistem budaya asli digital. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran avatar sebagai warga asli ruang maya</li>
    <li>Pertumbuhan ekonomi kreator berbasis aset buatan pengguna</li>
    <li>Kemunculan aturan fisika dan arsitektur non-Euklides</li>
    <li>Masalah awal berupa silo informasi antar-dunia digital</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kontribusi UGC dinyatakan dengan R_ugc = (A_pengguna / A_total) x 100%, di mana A_pengguna adalah jumlah aset buatan komunitas dan A_total adalah total aset aktif di platform (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan inventaris aset resmi pengembang dan aset komunitas. 2. Hitung total aset aktif A_total. 3. Hitung persentase R_ugc. 4. Pantau perubahan kuartalan untuk menilai vitalitas ekosistem kreator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu platform memiliki 18.000 aset resmi pengembang dan 72.000 aset buatan komunitas sehingga A_total = 90.000. Nilai R_ugc = (72.000 / 90.000) x 100% = 80,0%. Latihan: Jika aset resmi bertambah 2.000 dan aset komunitas bertambah 10.000, berapa nilai R_ugc yang baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas dinamika ekosistem konten; panduan pemodelan aset 3D teknis berada di rumpun grafika sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fondasi Tahap I (Subbab 2.A) dengan visi akhir surealitas (Subbab 2.C).</p>

  <h4>Kesalahan umum</h4>
  <p>Membatasi seluruh pembuatan dunia hanya pada tim internal sehingga biaya produksi membengkak dan variasi rendah.</p>
  </details>

  <details open>
  <summary><h3>C. Tahap III: Surealitas dan Koeksistensi Fisik–Virtual</h3></summary>

  <p><em>Menyatukan tindakan di ruang maya dengan dampak nyata di dunia fisik (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan tahap tertinggi kontinum saat dunia fisik dan virtual saling memengaruhi secara berkesinambungan. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep umpan balik dua arah fisik-ke-virtual dan virtual-ke-fisik</li>
    <li>Contoh orkestrasi logistik dan tata kota kolaboratif</li>
    <li>Prasyarat keandalan jaringan berlatensi sangat rendah</li>
    <li>Risiko ketergantungan sistemik bila koneksi terputus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total latensi siklus umpan balik dua arah T_rt = T_sensor + T_jaringan_naik + T_komputasi + T_jaringan_turun + T_aktuator dalam milidetik (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur setiap segmen penundaan secara terpisah. 2. Jumlahkan kelima komponen menjadi T_rt. 3. Bandingkan dengan batas operasi aman (misalnya 100 ms untuk kendali jarak jauh ringan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pengendalian katup virtual mencatat T_sensor = 12 ms, T_jaringan_naik = 24 ms, T_komputasi = 18 ms, T_jaringan_turun = 22 ms, dan T_aktuator = 14 ms. Total T_rt = 90 ms, masih aman di bawah 100 ms. Latihan: Jika latensi jaringan naik bertambah 15 ms akibat kemacetan, apakah sistem masih di bawah batas 100 ms?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol keamanan fisik PLC secara mendetail (dirujuk ke bidang Kelistrikan/Jaringan).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan target kualitas pada Bab 10 (integrasi IoT) dan Bab 12 (aplikasi industri).</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang kendali kritis real-time tanpa mekanisme pengaman lokal (fail-safe) saat koneksi awan putus.</p>
  </details>

  <details open>
  <summary><h3>D. Arsitektur Tujuh Lapisan Ekosistem Metaverse</h3></summary>

  <p><em>Pemetaan dari infrastruktur dasar hingga pengalaman pengguna akhir (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan struktur tujuh lapisan ekosistem metaverse untuk memandu strategi produk dan alokasi anggaran. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lapisan pengalaman, penemuan (discovery), dan ekonomi kreator</li>
    <li>Lapisan komputasi spasial dan desentralisasi</li>
    <li>Lapisan antarmuka manusia dan infrastruktur jaringan dasar</li>
    <li>Ketergantungan vertikal antar-lapisan saat merilis produk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi alokasi investasi antar-lapisan diukur dari indeks keseimbangan B_l = min(p_i) / max(p_i), di mana p_i adalah persentase anggaran terhadap rencana ideal pada tiap lapisan (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan rasio anggaran ideal tujuh lapisan. 2. Bandingkan dengan realisasi p_i. 3. Cari nilai p_i terkecil dan terbesar. 4. Hitung B_l; nilai di bawah 0,40 menandakan ketimpangan serius.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi realisasi anggaran terhadap target menunjukkan empat lapisan utama berada di rasio 85%, 90%, 100%, dan 45%. Indeks keseimbangan B_l = 45 / 100 = 0,45, cukup namun lapisan terlemah perlu segera ditambah. Latihan: Jika lapisan 45% dinaikkan menjadi 65%, hitung ulang indeks keseimbangan B_l.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kerangka bisnis-teknis makro; pemrograman WebXR spesifik telah dibahas di Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas posisi VRChat (Bab 3) dan Horizon Worlds (Bab 4) dalam rantai nilai industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lapisan penemuan (discovery) sehingga konten berkualitas tidak pernah ditemukan pengguna.</p>
  </details>

  <details open>
  <summary><h3>E. Enam Faktor Berpusat Pengguna dalam Desain Ekosistem</h3></summary>

  <p><em>Menyeimbangkan teknologi dengan avatar, ekonomi, privasi, dan akuntabilitas (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa desain berpusat pengguna agar ekosistem metaverse bertahan dalam jangka panjang. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Avatar dan representasi diri yang inklusif</li>
    <li>Kemudahan pembuatan konten oleh pengguna awam</li>
    <li>Keberlanjutan ekonomi virtual dan keterterimaan sosial</li>
    <li>Keamanan, privasi, kepercayaan, serta akuntabilitas pengelola</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor penerimaan pengguna U_a = (jumlah pengguna bertahan hari ke-30 / jumlah pendaftar baru) x 100% sebagai indikator retensi nyata ekosistem (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam kohort pendaftar baru pada minggu ke-1. 2. Lacak berapa yang kembali aktif pada hari ke-30. 3. Hitung U_a. 4. Bandingkan dengan target retensi minimal 20,0% untuk platform sosial 3D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 1.500 pengguna mendaftar pada pekan pertama, dan 345 orang masih aktif pada hari ke-30. Retensi U_a = (345 / 1.500) x 100% = 23,0%, melampaui target 20,0%. Latihan: Jika retensi turun menjadi 18,0% pada kohort 2.000 pengguna, berapa jumlah pengguna yang bertahan?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada indikator produk; regulasi privasi biometrik dikupas tuntas pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju pembahasan komunitas dan pengalaman sosial pada Bab 3, 4, dan 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kesuksesan platform hanya dari angka pendaftaran awal tanpa memantau retensi hari ke-30.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 3: Platform Sosial VR: VRChat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah VRChat sebagai contoh matang platform sosial 3D berbasis konten komunitas dengan penekanan pada metrik performa, jaringan, dan moderasi.</p>

  <details open>
  <summary><h3>A. Arsitektur Instansiasi dan Model Akses Lintas Perangkat</h3></summary>

  <p><em>Bagaimana VRChat memisahkan dunia logis dari ruang pertemuan aktif (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep dunia (world) dan instans (instance) dalam menjaga kapasitas ruang sosial multi-pengguna. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan berkas dunia induk dan sesi instans berjalan</li>
    <li>Jenis akses publik, teman, undangan, dan grup tertutup</li>
    <li>Dukungan lintas perangkat PC, headset mandiri, dan layar datar</li>
    <li>Pengaruh jumlah instans terhadap beban peladen perutean</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total kapasitas pengguna konkuren sebuah dunia dihitung K_w = jumlah instans x kapasitas per instans (dengan batas keras platform untuk menjaga stabilitas frame rate) (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kapasitas maksimum aman per instans (misalnya 32 pengguna). 2. Hitung jumlah instans aktif. 3. Kalikan untuk memperoleh K_w. 4. Tambahkan cadangan penyangga 15% saat acara puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Acara komunitas VRChat menjalankan 18 instans dengan kapasitas masing-masing 32 pengguna. Total kapasitas K_w = 18 x 32 = 576 pengguna konkuren. Latihan: Berapa instans minimum yang diperlukan untuk menampung 800 peserta dengan kapasitas aman 32 pengguna per instans?</p>

  <h4>Batas Cakupan</h4>
  <p>Meninjau konsep arsitektur platform; penulisan shader GPU detail tidak diulang di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung bagi arsitektur Horizon Worlds pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan kapasitas instans maksimal tanpa menguji beban jaringan dan memori pada headset mandiri.</p>
  </details>

  <details open>
  <summary><h3>B. Peringkat Performa Avatar dan Anggaran Rendering</h3></summary>

  <p><em>Mengendalikan poligon, draw call, dan tekstur agar sesi tetap nyaman (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan anggaran performa avatar berbasis perangkat target agar penurunan frame rate tidak memicu kelelahan visual. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi peringkat performa avatar dari sangat baik hingga sangat buruk</li>
    <li>Pengaruh jumlah segitiga, material, dan tulang dinamis</li>
    <li>Perbedaan batas anggaran PC VR dibanding headset mandiri</li>
    <li>Strategi fallback avatar otomatis untuk perangkat lemah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban segitiga total satu instans S_tot = N_avatar x segitiga rata-rata + S_lingkungan, yang harus dijaga di bawah anggaran target perangkat P_max (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan batas segitiga lingkungan S_lingkungan. 2. Tentukan jumlah avatar N_avatar. 3. Hitung rata-rata segitiga per avatar. 4. Pastikan S_tot tidak melebihi P_max perangkat target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu ruang kelas virtual memuat lingkungan 120.000 segitiga dan 20 avatar masing-masing 15.000 segitiga. Total S_tot = 120.000 + (20 x 15.000) = 420.000 segitiga, masih aman di bawah anggaran 500.000 segitiga. Latihan: Jika jumlah avatar naik menjadi 30 dengan lingkungan tetap, berapa batas segitiga maksimum per avatar?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pengelolaan performa tingkat platform; dasar optik dan cybersickness telah dibahas di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 5 (avatar & identitas) serta Bab 6 (standar aset portabel).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan seluruh peserta memakai avatar tanpa batas poligon sehingga perangkat mandiri mengalami stutter.</p>
  </details>

  <details open>
  <summary><h3>C. Pemrograman Interaksi Aman Berbasis Sandbox Dunia</h3></summary>

  <p><em>Menjalankan logika interaktif buatan pengguna tanpa merusak keamanan klien (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip eksekusi kode terisolasi (sandbox) pada dunia buatan pengguna untuk mencegah eksploitasi keamanan. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan akses sistem berkas dan jaringan lokal pada skrip dunia</li>
    <li>Sinkronisasi variabel status ringan antar-klien</li>
    <li>Validasi kepemilikan objek sebelum perubahan status</li>
    <li>Penanganan latensi paket dan pemulihan keadaan saat pengguna masuk belakangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju data sinkronisasi dunia L_d = jumlah variabel x ukuran byte x frekuensi pembaruan (Hz) x jumlah pengguna penerima dalam byte per detik (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inventarisasi variabel yang disinkronkan. 2. Tentukan frekuensi pembaruan yang paling rendah namun responsif. 3. Kalikan untuk mendapatkan L_d per instans. 4. Pastikan tetap di bawah plafon bandwidth server.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Papan skor mini memperbarui 4 variabel (masing-masing 8 byte) pada frekuensi 5 Hz untuk 25 pengguna. L_d = 4 x 8 x 5 x 25 = 4.000 byte/detik (4,0 kB/detik atau 32,0 kbps). Latihan: Jika frekuensi dinaikkan menjadi 20 Hz untuk 25 pengguna, berapa laju data L_d dalam kbps?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis bahasa pemrograman spesifik secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian sinkronisasi jaringan skala besar pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyinkronkan variabel tiap frame tanpa jeda sehingga bandwidth instans cepat habis.</p>
  </details>

  <details open>
  <summary><h3>D. Dinamika Komunitas dan Subkultur di Ekosistem Sosial VR</h3></summary>

  <p><em>Mengapa ruang yang fleksibel melahirkan komunitas jangka panjang (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pola pembentukan komunitas, acara rutin, dan loyalitas kreator pada platform sosial VR terbuka. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran ruang pertemuan tematik untuk hobi, bahasa, dan musik</li>
    <li>Kolaborasi antara pembuat dunia, perancang avatar, dan penyelenggara acara</li>
    <li>Hubungan antara kebebasan ekspresi dan tingkat keterlibatan</li>
    <li>Tantangan moderasi pada ruang publik berkecepatan tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat keterlibatan acara E_r = (total menit kehadiran aktual / (jumlah peserta terdaftar x durasi acara)) x 100% (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat durasi acara resmi. 2. Jumlahkan durasi hadir seluruh peserta. 3. Bagi dengan kapasitas durasi penuh. 4. Evaluasi apakah program komunitas mempertahankan perhatian di atas 60,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lokakarya komunitas berdurasi 90 menit dihadiri 40 peserta dengan total kehadiran 2.880 menit-orang. Nilai E_r = (2.880 / (40 x 90)) x 100% = (2.880 / 3.600) x 100% = 80,0%. Latihan: Berapa menit rata-rata kehadiran tiap peserta jika E_r hanya 55,0% pada acara 120 menit?</p>

  <h4>Batas Cakupan</h4>
  <p>Menelaah aspek sosial platform; topik etika dan kesehatan digital dirinci di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding perilaku sosial terhadap aplikasi publik pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan acara komunitas hanya dari puncak pengunjung sesaat tanpa memantau durasi tinggal.</p>
  </details>

  <details open>
  <summary><h3>E. Sistem Kepercayaan, Keselamatan, dan Monetisasi Kreator</h3></summary>

  <p><em>Menyeimbangkan keterbukaan komunitas dengan perlindungan pengguna (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur efektivitas tingkat kepercayaan akun dan mekanisme pembagian pendapatan bagi kreator platform. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peringkat kepercayaan akun untuk membatasi perilaku merusak</li>
    <li>Kontrol suara, jarak aman, dan penyembunyian avatar lokal</li>
    <li>Skema langganan platform dan ekonomi kreator</li>
    <li>Perhitungan pendapatan bersih kreator setelah potongan platform</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendapatan bersih kreator P_b = P_kotor x (1 - f_platform - f_pembayaran), di mana f_platform dan f_pembayaran adalah proporsi biaya potongan dalam bentuk desimal (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung pendapatan kotor penjualan item atau akses. 2. Identifikasi potongan biaya gerbang pembayaran dan komisi platform. 3. Kurangi secara proporsional. 4. Bandingkan dengan biaya produksi bulanan kreator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang kreator mencatat penjualan kotor Rp12.000.000 per bulan. Jika potongan platform 30% (0,30) dan biaya pembayaran 5% (0,05), pendapatan bersih P_b = 12.000.000 x (1 - 0,30 - 0,05) = 12.000.000 x 0,65 = Rp7.800.000. Latihan: Jika biaya platform naik menjadi 40% dan biaya pembayaran tetap 5%, berapa pendapatan bersih kreator?</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep komisi dasar; perbandingan model bisnis ekonomi virtual dibahas lebih luas di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian VRChat sebelum berpindah ke Horizon Worlds pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kelayakan finansial kreator dari angka pendapatan kotor sebelum dipotong biaya distribusi.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 4: Platform Sosial VR: Horizon Worlds dan Alternatif Terbuka</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan ekosistem terkurasi seperti Horizon Worlds dengan pendekatan platform alternatif terbuka untuk menilai kompromi kemudahan pakai dan kebebasan kreator.</p>

  <details open>
  <summary><h3>A. Model Ekosistem Terkurasi Horizon Worlds</h3></summary>

  <p><em>Pengalaman terintegrasi berbasis pembuatan objek langsung di dalam VR (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kelebihan dan keterbatasan pendekatan tertutup yang mengutamakan kemudahan akses bagi pemula. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi langsung dengan akun dan perangkat keras headset produsen</li>
    <li>Alat penciptaan dunia terpadu tanpa instalasi perangkat lunak eksternal</li>
    <li>Standarisasi gaya visual untuk menjaga keseragaman performa</li>
    <li>Keterbatasan kustomisasi mendalam dibanding mesin gim umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konversi pembuat konten K_p = (jumlah kreator aktif bulanan / total pengguna aktif bulanan) x 100% digunakan untuk mengukur keberhasilan alat pembuatan internal (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jumlah pengguna aktif bulanan (MAU). 2. Hitung pengguna yang memublikasikan atau memperbarui dunia pada bulan sama. 3. Hitung K_p. 4. Bandingkan efektivitas antar-versi alat kreator.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu bulan tercatat 250.000 MAU dan 12.500 kreator aktif menerbitkan dunia baru atau pembaruan. Nilai K_p = (12.500 / 250.000) x 100% = 5,0%. Latihan: Jika alat pembuatan disederhanakan sehingga K_p naik ke 6,8% pada MAU tetap, berapa jumlah kreator aktif?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada model ekosistem produk; optimasi grafika web dibahas pada Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Membandingkan secara langsung arsitektur terbuka VRChat pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai platform tertutup selalu lebih buruk tanpa mempertimbangkan rendahnya hambatan masuk bagi pengguna baru.</p>
  </details>

  <details open>
  <summary><h3>B. Perbandingan Terukur: VRChat vs Horizon Worlds</h3></summary>

  <p><em>Menilai perbedaan arsitektur, demografi, dan fleksibilitas teknis (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun matriks evaluasi kuantitatif antara platform berbasis komunitas terbuka dan platform korporasi terkurasi. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fleksibilitas unggah aset eksternal vs pustaka komponen bawaan</li>
    <li>Kualitas lintas perangkat dan keterbukaan distribusi</li>
    <li>Struktur keamanan, verifikasi usia, dan moderasi terpusat</li>
    <li>Risiko ketergantungan pada kebijakan tunggal penyedia platform</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih nilai kebergantungan vendor V_d = skor keterikatan aset + skor keterikatan akun + skor keterikatan distribusi (masing-masing 1–10; total 3–30, makin tinggi makin berisiko) (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri skor 1–10 pada tiap dimensi keterikatan berdasarkan syarat ekspor data. 2. Jumlahkan menjadi V_d. 3. Evaluasi strategi mitigasi jika V_d di atas 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Platform tertutup memperoleh keterikatan aset 8, keterikatan akun 9, dan keterikatan distribusi 8 sehingga V_d = 25 (risiko tinggi). Platform alternatif terbuka mencatat 4, 5, dan 4 sehingga V_d = 13 (risiko sedang). Latihan: Hitung persentase pengurangan skor risiko vendor dari 25 menjadi 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan promosi merek; analisis murni berdasar kriteria teknis dan operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan pengambilan keputusan sebelum membahas standar interoperabilitas di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih platform bisnis semata karena iklan populer tanpa menghitung risiko keterikatan vendor (vendor lock-in).</p>
  </details>

  <details open>
  <summary><h3>C. Platform Alternatif Terbuka dan Mandiri</h3></summary>

  <p><em>Mengenal pendekatan swakelola untuk institusi pendidikan dan riset (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi alasan organisasi memilih platform sumber terbuka yang dapat dipasang di peladen sendiri. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedaulatan penuh atas data pengguna dan rekaman sesi</li>
    <li>Kesesuaian dengan kebijakan privasi kampus atau instansi pemerintah</li>
    <li>Keleluasaan memodifikasi fitur interaksi sesuai kurikulum</li>
    <li>Beban pemeliharaan teknis, keamanan peladen, dan pembaruan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya kepemilikan tahunan swakelola TCO_sw = biaya sewa peladen + biaya staf pemeliharaan + biaya keamanan (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kapasitas peladen awan atau lokal. 2. Hitung jam kerja staf pengelola per tahun. 3. Tambahkan anggaran audit keamanan. 4. Bandingkan TCO_sw terhadap biaya lisensi platform komersial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kampus mengelola peladen virtual sendiri dengan biaya awan Rp36.000.000, pemeliharaan Rp60.000.000, dan keamanan Rp14.000.000 per tahun. Total TCO_sw = Rp110.000.000. Jika lisensi komersial untuk 200 pengguna berbiaya Rp600.000 per pengguna/tahun, total komersial Rp120.000.000. Latihan: Pada jumlah pengguna berapa biaya kedua model menjadi impas?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pilihan arsitektur; konfigurasi peladen WebXR dibahas di Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk penerapan universitas di Indonesia yang dibahas pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perangkat lunak sumber terbuka berarti tanpa biaya sama sekali dengan melupakan biaya staf dan peladen.</p>
  </details>

  <details open>
  <summary><h3>D. Ekosistem Gim-Sosial Skala Masif sebagai Proto-Metaverse</h3></summary>

  <p><em>Pelajaran skalabilitas dari platform sandbox lintas perangkat (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil pelajaran desain, distribusi, dan retensi dari platform gim-sosial besar yang menjangkau jutaan pengguna. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akses utama melalui ponsel pintar dan komputer sebelum headset VR</li>
    <li>Integrasi acara musik, merek, dan ruang bermain dalam satu akun</li>
    <li>Skema pendapatan mikro dan mata uang virtual internal</li>
    <li>Pelajaran bahwa kompatibilitas perangkat rendah mendorong adopsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio adopsi lintas perangkat R_lp = (pengguna non-VR / total pengguna aktif) x 100%, menunjukkan seberapa besar ketergantungan platform pada perangkat mahal (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan log sesi dari headset VR, PC, dan ponsel. 2. Jumlahkan pengguna non-VR. 3. Hitung persentase R_lp. 4. Gunakan hasil untuk menentukan prioritas antarmuka input.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah acara virtual dihadiri 48.000 pengguna: 6.000 lewat headset VR, 18.000 lewat PC, dan 24.000 lewat ponsel. Pengguna non-VR = 42.000, sehingga R_lp = (42.000 / 48.000) x 100% = 87,5%. Latihan: Berapa jumlah pengguna headset VR jika total peserta tetap 48.000 dan R_lp ditargetkan turun ke 75,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip adopsi platform; tidak membedah rancangan mekanika gim hiburan (Buku 18–22).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat argumen inklusivitas perangkat pada Bab 13 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang acara sosial berskala besar hanya untuk headset VR mahal sehingga menyingkirkan mayoritas audiens.</p>
  </details>

  <details open>
  <summary><h3>E. Strategi Memilih Platform untuk Proyek Organisasi</h3></summary>

  <p><em>Menggunakan matriks keputusan berbobot berdasarkan kebutuhan nyata (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan prosedur objektif untuk memilih antara platform terbuka, terkurasi, atau swakelola. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria biaya, privasi, kapasitas peserta, dan kemudahan pakai</li>
    <li>Bobot prioritas berbeda antara ritel, pendidikan, dan industri</li>
    <li>Uji coba terbatas (pilot) sebelum kontrak jangka panjang</li>
    <li>Rencana migrasi aset jika penyedia platform menutup layanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai total kandidat S_k = jumlah (bobot_i x skor_i) dengan jumlah seluruh bobot sama dengan 1,00 dan skor tiap kriteria 1 sampai 5 (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan 4–5 kriteria utama beserta bobotnya. 2. Skor setiap kandidat platform secara independen. 3. Hitung S_k. 4. Pilih kandidat dengan skor tertinggi yang juga lolos batas syarat privasi wajib.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk proyek pelatihan korporasi, bobot ditetapkan: privasi 0,35, biaya 0,25, kemudahan 0,25, dan kustomisasi 0,15. Kandidat A mendapat skor [4, 3, 5, 2], sehingga S_k = 0,35(4) + 0,25(3) + 0,25(5) + 0,15(2) = 1,40 + 0,75 + 1,25 + 0,30 = 3,70. Latihan: Hitung S_k untuk kandidat B dengan skor [5, 3, 3, 4].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada seleksi platform tingkat proyek; ROI dan tata kelola bisnis dibedah pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis praktis dari Bab 3 dan Bab 4 sebelum masuk ke desain identitas di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan platform hanya dari demo pemasaran berdurasi lima menit tanpa menguji skenario penggunaan penuh.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 5: Avatar, Identitas Digital, dan Kehadiran Sosial</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana tubuh digital dan isyarat nonverbal membangun rasa kehadiran sosial, sekaligus mengelola risiko psikologis dan keamanan identitas.</p>

  <details open>
  <summary><h3>A. Anatomi Avatar dan Representasi Diri Lintas Gaya</h3></summary>

  <p><em>Dari avatar kartun sederhana hingga kembaran fotorealistis (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pilihan gaya visual avatar serta dampaknya pada persepsi pengguna dan efisiensi komputasi. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spektrum representasi abstrak, kartun bergaya, hingga fotorealistis</li>
    <li>Fenomena lembah ganjil (uncanny valley) pada ekspresi wajah hampir nyata</li>
    <li>Perbedaan kompleksitas rig tulang dan blendshape ekspresi</li>
    <li>Inklusivitas bentuk tubuh, busana, dan aksesori budaya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban penyimpanan satu avatar terkompresi M_av = ukuran geometri + ukuran tekstur + ukuran animasi dalam megabita (MB) (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur setiap berkas pembentuk avatar. 2. Jumlahkan menjadi M_av. 3. Kalikan dengan jumlah pengguna maksimum dalam satu ruang untuk memperkirakan konsumsi memori video.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu avatar memiliki geometri 3,2 MB, tekstur terkompresi 6,5 MB, dan data rig/animasi 1,3 MB sehingga M_av = 11,0 MB. Untuk 24 pengguna sekaligus, total memori avatar = 24 x 11,0 MB = 264,0 MB. Latihan: Jika tekstur dioptimalkan menjadi 4,0 MB, berapa penghematan memori total untuk 24 pengguna?</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan konsep desain representasi; rincian teknis shader kulit dan rambut tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan performa avatar VRChat (Bab 3.B) dan portabilitas format VRM (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa gaya fotorealistis pada perangkat keras terbatas sehingga wajah tampak kaku dan tidak meyakinkan.</p>
  </details>

  <details open>
  <summary><h3>B. Efek Proteus dan Pengaruh Avatar terhadap Perilaku Sosial</h3></summary>

  <p><em>Bagaimana wujud digital memengaruhi kepercayaan diri dan interaksi (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan timbal balik antara ciri visual avatar yang dipakai seseorang dengan cara ia berperilaku di ruang maya. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh tinggi badan dan tampilan formal terhadap sikap dalam diskusi</li>
    <li>Potensi positif untuk melatih keberanian bicara di depan umum</li>
    <li>Risiko bias stereotip akibat pilihan tampilan tertentu</li>
    <li>Pentingnya pedoman desain avatar untuk lingkungan profesional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan skor kepercayaan diri pasca-sesi diukur dengan selisih D_pd = skor sesudah - skor sebelum (skala 1–10) serta persentase perubahan relatif ((sesudah - sebelum) / sebelum) x 100% (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam skor persepsi diri sebelum menggunakan avatar. 2. Jalankan simulasi interaksi berdurasi tetap. 3. Ukur ulang skor sesudah sesi. 4. Hitung D_pd dan rata-rata kelompok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peserta simulasi wawancara mencatat rata-rata skor kepercayaan diri sebelum sesi 5,60 dan sesudah memakai avatar profesional menjadi 7,00. Selisih D_pd = 1,40 poin dengan kenaikan relatif (1,40 / 5,60) x 100% = 25,0%. Latihan: Hitung kenaikan relatif jika skor awal 6,25 naik menjadi 7,50.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dampak perilaku dalam ruang virtual; terapi klinis mendalam berada di rumpun Psikologi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perancangan pengalaman rapat dan pendidikan imersif pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konteks pakaian dan proporsi avatar sehingga komunikasi formal menjadi tidak efektif.</p>
  </details>

  <details open>
  <summary><h3>C. Isyarat Nonverbal dan Audio Spasial untuk Kehadiran Sosial</h3></summary>

  <p><em>Membangun kedekatan interaksi tanpa kehilangan kejelasan percakapan (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang perpaduan gerak tangan, kontak mata, dan pelemahan suara berbasis jarak agar percakapan kelompok terasa alami. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelacakan gerak kepala, tangan, dan perkiraan postur tubuh</li>
    <li>Aturan pelemahan volume audio spasial sesuai jarak antar-avatar</li>
    <li>Isyarat giliran bicara untuk mengurangi tumpang tindih suara</li>
    <li>Keterbatasan bandwidth pada pelacakan ekspresi wajah real-time</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model pelemahan suara linier sederhana V(d) = V_0 x (1 - d / d_max) untuk jarak d di antara 0 dan d_max, dan bernilai 0 jika d melebihi atau sama dengan d_max (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan volume dasar V_0 = 1,00 dan jarak dengar maksimum d_max. 2. Ukur jarak Euclidean antar-avatar d. 3. Terapkan rumus V(d). 4. Uji apakah dua kelompok yang berjarak cukup jauh tidak saling mengganggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruang pameran menetapkan d_max = 12,0 m. Dua peserta berdiri terpisah d = 4,5 m dengan V_0 = 1,00. Volume relatif yang terdengar V(4,5) = 1,00 x (1 - 4,5 / 12,0) = 1 - 0,375 = 0,625 (62,5%). Latihan: Pada jarak berapa volume relatif tepat mencapai 25,0% jika d_max = 16,0 m?</p>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan model atenuasi logis aplikasi; akustik fisik ruangan dibahas pada buku Fisika Gelombang.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang dinamika interaksi sosial pada Bab 13 dan kelas virtual pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan volume seragam tanpa batas jarak sehingga 30 orang dalam satu aula saling menutupi suara.</p>
  </details>

  <details open>
  <summary><h3>D. Identitas Persisten, Reputasi, dan Autentikasi Lintas Dunia</h3></summary>

  <p><em>Menjaga kepemilikan identitas pengguna di luar satu platform tunggal (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi mekanisme pengelolaan identitas terpusat, masuk tunggal (SSO), dan identitas terdesentralisasi. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan akun terkunci platform dan identitas portabel</li>
    <li>Perlindungan terhadap pencurian akun dengan autentikasi ganda</li>
    <li>Keseimbangan antara anonimitas kreatif dan akuntabilitas hukum</li>
    <li>Pemetaan reputasi lintas ruang tanpa melanggar privasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risiko pengambilalihan akun relatif R_a = (jumlah insiden kompromi / total akun aktif) x 10.000 untuk membandingkan keamanan metode autentikasi (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan jumlah insiden akun diretas dalam satu kuartal. 2. Bagi dengan total akun aktif. 3. Kalikan 10.000. 4. Bandingkan metrik sebelum dan sesudah penerapan autentikasi multifaktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 40.000 akun aktif, tercatat 18 kompromi sebelum MFA sehingga R_a = (18 / 40.000) x 10.000 = 4,50 per 10.000 akun. Setelah MFA diterapkan, insiden turun menjadi 3 sehingga R_a = 0,75. Latihan: Hitung persentase penurunan nilai R_a tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol kriptografi tanda tangan digital secara mendalam (dirujuk ke bidang Keamanan Siber).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pembahasan portabilitas profil pada Bab 6 dan privasi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan akses ke ruang transaksi virtual bernilai tinggi tanpa autentikasi multifaktor.</p>
  </details>

  <details open>
  <summary><h3>E. Perlindungan Ruang Pribadi dan Batas Keamanan Avatar</h3></summary>

  <p><em>Menerapkan gelembung jarak aman untuk mencegah pelecehan virtual (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang mekanisme ruang pribadi otomatis dan perlindungan terhadap interaksi yang tidak diinginkan. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi zona aman (personal boundary bubble) di sekitar avatar</li>
    <li>Pengaruh visual saat pengguna lain mendekat terlalu rapat</li>
    <li>Mekanisme blokir cepat, bisu instan, dan laporan kejadian</li>
    <li>Pencatatan bukti sementara yang menghormati privasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu respons tindakan perlindungan T_p = T_akses_menu + T_konfirmasi dalam detik, yang harus dijaga di bawah 3,0 detik pada situasi darurat (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur langkah klik dari kondisi aktif hingga fitur blokir/bisu bekerja. 2. Uji pada pengguna baru tanpa panduan. 3. Hitung rata-rata T_p. 4. Sederhanakan menu bila melebihi 3,0 detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengujian 10 pengguna menunjukkan rata-rata waktu membuka menu pengaman 1,8 detik dan memilih tombol blokir 0,9 detik, sehingga T_p = 2,7 detik (memenuhi ambang 3,0 detik). Latihan: Jika ada langkah konfirmasi tambahan berdurasi 0,8 detik, apakah desain masih memenuhi ambang aman?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada desain kontrol pengguna; kerangka kebijakan moderasi dibahas di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sistem keselamatan sosial pada Bab 3.E dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan tombol bisu dan blokir di lapisan menu keempat sehingga korban sulit bereaksi cepat.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 6: Interoperabilitas, Standar Terbuka, dan Portabilitas Aset</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah bagaimana aset 3D, avatar, dan status interaksi dapat berpindah lintas platform tanpa membangun ulang seluruh konten dari nol.</p>

  <details open>
  <summary><h3>A. Mengapa Interoperabilitas Menentukan Umur Ekosistem Metaverse</h3></summary>

  <p><em>Mengatasi fragmentasi silo antar-dunia virtual (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dampak ekonomi dan teknis dari ketiadaan standar pertukaran aset lintas platform. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya duplikasi ketika aset harus dibuat ulang untuk tiap platform</li>
    <li>Hambatan migrasi pengguna akibat hilangnya koleksi digital</li>
    <li>Perbedaan interoperabilitas sintaksis dan interoperabilitas semantik</li>
    <li>Peran konsorsium terbuka dalam menyepakati spesifikasi bersama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks penghematan biaya lintas platform H_i = ((N x B_buat - (B_buat + (N - 1) x B_konversi)) / (N x B_buat)) x 100%, dengan N jumlah platform tujuan (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan biaya pembuatan aset asli B_buat. 2. Ukur biaya konversi B_konversi per platform tambahan. 3. Hitung total biaya tanpa dan dengan standar terbuka. 4. Hitung persentase penghematan H_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu model 3D memerlukan B_buat = Rp10.000.000 dan N = 4 platform. Dengan standar terbuka, B_konversi = Rp1.500.000 per platform tambahan. Tanpa standar biaya Rp40.000.000; dengan standar Rp10.000.000 + 3 x Rp1.500.000 = Rp14.500.000. H_i = (25.500.000 / 40.000.000) x 100% = 63,75%. Latihan: Hitung H_i jika N = 5 dan B_konversi = Rp2.000.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis interoperabilitas; protokol WebXR tidak dibahas ulang (lihat Buku 35).</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab kelemahan keterikatan vendor yang diukur pada Bab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ekspor file 3D yang sama sudah otomatis mempertahankan seluruh animasi dan perilaku fisika.</p>
  </details>

  <details open>
  <summary><h3>B. Format Pertukaran Aset 3D Modern: glTF dan USD</h3></summary>

  <p><em>Membandingkan efisiensi pengiriman web dengan kekuatan perakitan adegan besar (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih format pertukaran aset terbuka yang paling tepat untuk distribusi waktu nyata maupun perakitan digital twin besar. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran glTF sebagai format pengiriman ringan dan efisien</li>
    <li>Peran Universal Scene Description (USD) untuk komposisi adegan berlapis</li>
    <li>Dukungan material PBR (Physically Based Rendering) lintas mesin</li>
    <li>Kompresi geometri dan tekstur untuk mempercepat waktu muat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kompresi berkas R_k = ((U_asli - U_kompresi) / U_asli) x 100% dalam ukuran megabita (MB) (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat ukuran aset sumber U_asli. 2. Terapkan kompresi geometri dan tekstur standar. 3. Ukur berkas hasil U_kompresi. 4. Hitung R_k dan verifikasi tidak ada cacat visual mengganggu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model pabrik sumber berukuran U_asli = 84,0 MB. Setelah dikonversi ke glTF terkompresi, ukurannya menjadi U_kompresi = 21,0 MB. Rasio kompresi R_k = ((84,0 - 21,0) / 84,0) x 100% = 75,0%. Latihan: Jika kompresi lanjutan memangkas ukuran menjadi 12,6 MB, berapa total rasio kompresi R_k dari berkas asli?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan struktur biner internal file format secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pengiriman aset pada jaringan terbatas di Bab 7 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim berkas sumber desain CAD mentah langsung ke klien VR tanpa optimasi poligon dan tekstur.</p>
  </details>

  <details open>
  <summary><h3>C. Portabilitas Avatar Menggunakan Spesifikasi VRM</h3></summary>

  <p><em>Standar avatar humanoid lintas aplikasi sosial dan siaran virtual (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan spesifikasi avatar humanoid standar agar satu karakter dapat dipakai di berbagai ruang virtual. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan tulang humanoid baku dan orientasi hadap standar</li>
    <li>Standar nama ekspresi wajah (blink, joy, lip sync)</li>
    <li>Metadata lisensi kreator yang tertanam pada berkas avatar</li>
    <li>Verifikasi perilaku pegas rambut dan pakaian di platform tujuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan avatar K_v = (atribut wajib lolos / total atribut wajib) x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji berkas avatar menggunakan daftar periksa 12 atribut wajib (tulang, ekspresi, lisensi, shader). 2. Catat jumlah atribut yang lulus. 3. Hitung K_v. 4. Perbaiki atribut yang gagal sebelum distribusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan satu berkas avatar menghasilkan 10 dari 12 atribut wajib lolos (kurang lisensi dan nama ekspresi mata berkedip). Nilai K_v = (10 / 12) x 100% = 83,33%. Latihan: Jika setelah revisi satu atribut lagi lolos, berapa nilai K_v terbaru?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada standar portabilitas; teknik rigging manual dibahas di rumpun grafika dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep representasi avatar (Bab 5.A) dengan ekosistem lintas platform.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan metadata lisensi di dalam berkas sehingga hak penggunaan komersial kreator menjadi kabur.</p>
  </details>

  <details open>
  <summary><h3>D. Interoperabilitas Semantik dan Skema Data Objek</h3></summary>

  <p><em>Memastikan kursi virtual tetap dikenali sebagai tempat duduk di platform lain (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pentingnya deskripsi makna (semantik) di luar sekadar bentuk segitiga 3D. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan geometri visual dan metadata fungsi objek</li>
    <li>Contoh atribut fisika massa, gesekan, dan kapasitas pakai</li>
    <li>Ontologi sederhana untuk menyamakan istilah antar-vendor</li>
    <li>Kendala penerjemahan logika perilaku antar-mesin gim</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kesesuaian semantik T_s = (jumlah atribut metadata cocok / total atribut objek asal) x 100% (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan atribut semantik pada platform asal (misal 8 atribut). 2. Petakan ke skema platform tujuan. 3. Hitung yang berhasil diterjemahkan utuh tanpa kehilangan makna. 4. Hitung T_s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah meja laboratorium digital memiliki 8 atribut semantik; 5 atribut (nama, dimensi, massa, material, izin interaksi) cocok di platform tujuan. Maka T_s = (5 / 8) x 100% = 62,5%. Latihan: Berapa atribut tambahan yang harus dipetakan agar T_s mencapai 87,5%?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas interoperabilitas semantik tingkat konsep; desain basis data graf ada di rumpun sistem informasi.</p>

  <h4>Keterkaitan</h4>
  <p>Krits untuk integrasi digital twin lintas pemasok pada Bab 9 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bentuk visual yang sama berarti skrip interaksi dan batasan fisika otomatis ikut berfungsi.</p>
  </details>

  <details open>
  <summary><h3>E. Standar Runtime Terbuka seperti OpenXR</h3></summary>

  <p><em>Mengurangi biaya pemeliharaan kode untuk berbagai merek perangkat keras (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana lapisan abstraksi runtime terbuka memungkinkan satu aplikasi berjalan di banyak headset. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah fragmentasi SDK spesifik vendor di masa lalu</li>
    <li>Posisi lapisan abstraksi runtime antara aplikasi dan driver perangkat</li>
    <li>Pemanfaatan profil interaksi generik lintas pengontrol</li>
    <li>Dampak pada waktu uji kualitas dan jadwal rilis produk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan jam kerja integrasi perangkat W_h = (N_sdk x J_sdk) - (J_openxr + N_sdk x J_uji), dengan J jam kerja (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jam kerja bila menulis integrasi terpisah untuk N_sdk perangkat. 2. Bandingkan dengan jam kerja satu jalur standar ditambah uji kompatibilitas tiap perangkat. 3. Hitung selisih W_h.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim mendukung N_sdk = 4 merek headset. Jalur terpisah membutuhkan 60 jam per perangkat (total 240 jam). Jalur standar butuh 80 jam integrasi awal dan 15 jam uji per perangkat (total 140 jam). Penghematan W_h = 240 - 140 = 100 jam. Latihan: Berapa penghematan jika tim menambah dukungan menjadi 6 merek headset?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas manfaat arsitektural lapisan terbuka; pemanggilan API teknis di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pilar ubikuitas dan interoperabilitas dari Bab 1.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lapisan runtime standar menghapus seluruh kebutuhan uji coba fisik pada tiap model headset.</p>
  </details>

  <details open>
  <summary><h3>F. Batas Nyata Interoperabilitas dan Kompromi Bisnis</h3></summary>

  <p><em>Mengapa platform besar sering menahan keterbukaan penuh (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai faktor ekonomi, hukum, dan desain seni yang membatasi interoperabilitas mutlak antar-platform. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Insentif bisnis penguncian pengguna pada ekosistem tertutup</li>
    <li>Ketidaksesuaian gaya visual kartun vs realistis saat memindah busana</li>
    <li>Tantangan moderasi konten ketika aset bebas masuk dari luar</li>
    <li>Pendekatan bertahap melalui interoperabilitas terbatas antar-mitra</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konversi ekosistem K_e = (total pendapatan lisensi keluar / total pendapatan item internal) x 100% sebagai indikator kelayakan membuka pasar aset (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi pendapatan dari item eksklusif internal. 2. Estimasi potensi biaya lisensi saat aset diekspor ke mitra. 3. Hitung K_e. 4. Evaluasi apakah keterbukaan memperluas basis pelanggan keseluruhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah penerbit memperoleh Rp500.000.000 dari item internal dan memproyeksikan Rp90.000.000 tambahan dari lisensi lintas mitra. Nilai K_e = (90.000.000 / 500.000.000) x 100% = 18,0%. Latihan: Jika pendapatan mitra mencapai Rp125.000.000 pada basis internal tetap, hitung ulang K_e.</p>

  <h4>Batas Cakupan</h4>
  <p>Meninjau aspek strategi ekosistem; rincian kontrak hak cipta dibahas di luar ranah teknis buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan perspektif realistis sebelum masuk ke infrastruktur jaringan di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan interoperabilitas 100% instan antar-semua platform di dunia tanpa memverifikasi model bisnis penyedia.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 7: Infrastruktur Jaringan, Sinkronisasi Real-Time, dan Skalabilitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kebutuhan bandwidth, latensi, serta teknik pengelompokan ruang agar ribuan pengguna dapat hadir bersama secara stabil.</p>

  <details open>
  <summary><h3>A. Anggaran Bandwidth untuk Ruang Sosial Multi-Pengguna</h3></summary>

  <p><em>Menghitung konsumsi data per klien dan beban keluar peladen (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan kebutuhan bandwidth suara, posisi avatar, dan interaksi pada berbagai skala jumlah peserta. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan lalu lintas posisi transformasi, audio suara, dan event</li>
    <li>Pertumbuhan beban kuadratik pada siaran naif ke semua pengguna</li>
    <li>Optimasi penyaringan paket berdasarkan jarak pandang</li>
    <li>Kapasitas tautan keluar peladen (egress) pada acara puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban keluar total tanpa penyaringan B_tot = N x (N - 1) x r_u dalam kbps, di mana N adalah jumlah pengguna dan r_u laju data satu pengguna (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan laju kirim data tiap pengguna r_u. 2. Hitung beban siaran naif B_tot = N(N-1)r_u. 3. Bandingkan dengan kondisi setelah dibatasi M tetangga terdekat: B_opt = N x M x r_u. 4. Hitung faktor penghematan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruang berisi N = 50 pengguna dengan r_u = 16 kbps. Tanpa penyaringan, B_tot = 50 x 49 x 16 = 39.200 kbps (39,2 Mbps). Jika tiap klien hanya menerima M = 10 tetangga terdekat, B_opt = 50 x 10 x 16 = 8.000 kbps (8,0 Mbps). Latihan: Berapa Mbps penghematan bandwidth yang diperoleh dari penyaringan tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perencanaan kapasitas jaringan aplikasi; perutean BGP inti dibahas pada rumpun Jaringan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari strategi partisi ruang pada Subbab 7.C dan biaya awan pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang perhitungan bandwidth secara linier tanpa menyadari lonjakan kuadratik saat ruang padat.</p>
  </details>

  <details open>
  <summary><h3>B. Manajemen Latensi, Jitter, dan Interpolasi Gerakan</h3></summary>

  <p><em>Menjaga pergerakan avatar tetap halus meski koneksi pengguna naik-turun (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penyangga interpolasi dan kompensasi keterlambatan agar ketidaksempurnaan jaringan tidak merusak kenyamanan. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan latensi rata-rata, jitter (variasi jeda), dan packet loss</li>
    <li>Teknik interpolasi linier antar-paket posisi yang diterima</li>
    <li>Dampak kehilangan paket UDP terhadap gerak avatar vs audio</li>
    <li>Batas toleransi latensi untuk percakapan wajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Besar jeda penyangga interpolasi disarankan T_buf = RTT_rata / 2 + 2 x jitter dalam milidetik (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur waktu bolak-balik rata-rata (RTT_rata) dan variasi jitter. 2. Hitung nilai T_buf. 3. Pastikan T_buf tidak terlalu besar hingga membuat gerak terasa tertinggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan pengguna menunjukkan RTT_rata = 64 ms dan jitter = 12 ms. Maka T_buf = (64 / 2) + (2 x 12) = 32 + 24 = 56 ms. Latihan: Hitung T_buf jika RTT_rata = 90 ms dan jitter = 18 ms.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kontrol kemacetan TCP secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung syarat pengalaman sinkron pada Bab 1.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan penyangga interpolasi sehingga avatar tampak berpindah patah-patah saat jitter naik.</p>
  </details>

  <details open>
  <summary><h3>C. Manajemen Minat (Interest Management) dan Partisi Ruang</h3></summary>

  <p><em>Membagi dunia raksasa menjadi sel logis agar peladen tidak kewalahan (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan grid spasial dan radius pandang untuk membatasi pengiriman pembaruan hanya pada objek relevan. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian dunia ke dalam grid heksagonal atau persegi seragam</li>
    <li>Perhitungan sel tetangga saat avatar melintasi batas</li>
    <li>Penanganan kepadatan ekstrem (hot-spot) dengan instans dinamis</li>
    <li>Pengurangan paket keluar untuk objek di luar jarak pandang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah paket dikirim per detik P_opt = N x k_sel, dengan k_sel rata-rata pengguna lain dalam radius pandang aktif (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan ukuran sisi sel grid berdasarkan jarak pandang efektif. 2. Hitung rata-rata pengguna per sel. 3. Tentukan ambang batas pemecahan sel bila kepadatan melonjak. 4. Evaluasi penurunan jumlah paket dibanding siaran global.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah peta besar menampung 400 pengguna terbagi rata dalam 20 sel grid (20 pengguna per sel). Dengan radius hanya 1 sel aktif, tiap pengguna menerima info dari 19 pengguna lain (bukan 399). Penurunan lalu lintas = ((399 - 19) / 399) x 100% = 95,24%. Latihan: Hitung persentase penurunan jika pengguna berkumpul dalam 10 sel rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip partisi spasial tingkat sistem; struktur data pohon kuadran dasar ada di rumpun Algoritma.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci agar platform memenuhi pilar skalabilitas (Bab 1.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu peladen tunggal untuk menyiarkan seluruh koordinat dunia saat acara besar berlangsung.</p>
  </details>

  <details open>
  <summary><h3>D. Konsistensi Status dan Pemulihan Sesi Persisten</h3></summary>

  <p><em>Memastikan dunia tetap utuh saat terjadi gangguan simpul peladen (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun mekanisme penyimpanan berkala (checkpoint) agar perubahan objek di ruang persisten tidak hilang. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan status sementara (posisi gerak) dan status persisten (properti)</li>
    <li>Interval penyimpanan checkpoint ke basis data tahan gagal</li>
    <li>Metrik Recovery Point Objective (RPO) dan Recovery Time Objective (RTO)</li>
    <li>Strategi pemulihan klien otomatis tanpa keluar aplikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kehilangan data maksimum teoretis setara RPO = interval pencadangan (detik), sedangkan ketersediaan layanan A = (waktu total - waktu henti) / waktu total x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan status mana yang wajib persisten. 2. Tetapkan RPO sesuai nilai bisnis (misal 30 detik). 3. Rekam total waktu henti per bulan. 4. Hitung ketersediaan A terhadap target 99,9%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam satu bulan (43.200 menit), layanan dunia virtual mengalami henti tak terencana selama 27 menit. Ketersediaan A = ((43.200 - 27) / 43.200) x 100% = 99,9375%, melampaui target 99,9%. Latihan: Berapa menit maksimum waktu henti yang diizinkan dalam 30 hari agar A tetap minimal 99,95%?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas replikasi konsensus terdistribusi secara matematis (dirujuk ke bidang Sistem Terdistribusi).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung karakteristik persistensi Bab 1.C dan arsitektur awan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh perubahan posisi frame-demi-frame ke disk sehingga basis data langsung macet.</p>
  </details>

  <details open>
  <summary><h3>E. Strategi Uji Beban dan Kesiapan Acara Skala Besar</h3></summary>

  <p><em>Mensimulasikan lonjakan pengunjung sebelum konser atau pameran dibuka (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun skenario uji beban menggunakan klien tiruan (bot) untuk menemukan titik jenuh infrastruktur. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan pola kedatangan serentak (flash crowd)</li>
    <li>Pemantauan penggunaan CPU, memori, dan latensi p95 serta p99</li>
    <li>Penggunaan batas ruang antre virtual untuk mencegah tumbangnya server</li>
    <li>Rencana cadangan pengalihan arus ke siaran video 2D jika kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin keamanan kapasitas M_k = ((K_uji - K_prediksi) / K_prediksi) x 100%, dengan ambang minimal 30% sebelum peluncuran acara (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasikan puncak pengunjung K_prediksi. 2. Lakukan uji bot bertahap hingga latensi p95 melewati batas untuk menemukan K_uji. 3. Hitung M_k. 4. Tambah kapasitas bila M_k di bawah 30%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pameran memprediksi puncak K_prediksi = 2.000 pengunjung serentak. Uji beban berhasil menjaga SLA hingga K_uji = 2.700 bot. Margin M_k = ((2.700 - 2.000) / 2.000) x 100% = 35,0% (aman). Latihan: Jika K_prediksi direvisi naik menjadi 2.500, berapa K_uji minimum yang wajib dicapai?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perencanaan uji beban; skrip otomatisasi bot berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan penyelenggaraan konser virtual pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kesiapan peladen hanya dari rata-rata latensi tanpa memantau ekor latensi persentil ke-99 (p99).</p>
  </details>

</details>

<details open>
<summary><h2>Bab 8: Komputasi Awan, Edge Rendering, dan Efisiensi Biaya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana rendering jarak jauh dan edge computing mengatasi keterbatasan daya perangkat pengguna sekaligus menjaga biaya operasional tetap masuk akal.</p>

  <details open>
  <summary><h3>A. Arsitektur Cloud Rendering vs Rendering Lokal</h3></summary>

  <p><em>Memilih lokasi komputasi grafis berdasarkan kompleksitas adegan dan jaringan (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kualitas visual, konsumsi baterai, dan biaya antara pemrosesan di headset dan di peladen GPU awan. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rendering lokal hemat latensi namun terbatas baterai dan suhu</li>
    <li>Cloud rendering memungkinkan adegan sangat padat pada perangkat ringan</li>
    <li>Tantangan kompresi video real-time untuk mempertahankan ketajaman</li>
    <li>Pendekatan hibrida: antarmuka lokal dan dunia kompleks dari awan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latensi total cloud rendering L_cloud = L_input + L_jaringan_naik + L_render + L_encode + L_jaringan_turun + L_decode dalam milidetik (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur enam komponen latensi pada jalur uji. 2. Jumlahkan menjadi L_cloud. 3. Bandingkan dengan batas kenyamanan (umumnya di bawah 35–40 ms untuk headset VR, lebih longgar untuk layar datar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Layanan cloud rendering mencatat L_input = 3 ms, naik = 7 ms, render = 9 ms, encode = 4 ms, turun = 7 ms, dan decode = 4 ms. Total L_cloud = 34 ms, cukup untuk layar interaktif dan batas atas VR ringan. Latihan: Jika jarak server bertambah sehingga naik dan turun masing-masing naik 4 ms, berapa L_cloud baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan arsitektur komputasi; algoritma kompresi video dibahas di rumpun Multimedia.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian jaringan pada Bab 7 dan optimasi biaya pada Subbab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan cloud rendering penuh melalui jaringan nirkabel tidak stabil sehingga pengguna cepat mual.</p>
  </details>

  <details open>
  <summary><h3>B. Peran Edge Computing dalam Menurunkan Jarak Geografis</h3></summary>

  <p><em>Menempatkan simpul komputasi lebih dekat ke kota pengguna (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dampak penempatan server di tepi jaringan terhadap latensi bolak-balik dan keandalan sesi. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas kecepatan cahaya dalam serat optik sebagai hambatan fisik</li>
    <li>Perbedaan pusat data regional tunggal vs simpul edge tersebar</li>
    <li>Penjadwalan sesi ke simpul terdekat berdasarkan lokasi IP</li>
    <li>Tantangan manajemen pembaruan versi pada banyak simpul edge</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi latensi propagasi minimum satu arah t_prop = jarak (km) / 200 (km/ms), dengan asumsi kecepatan efektif di serat optik sekitar 200.000 km/detik (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak jalur serat optik ke pusat data. 2. Bagi jarak dengan 200 untuk memperoleh t_prop satu arah. 3. Kalikan dua untuk estimasi RTT fisik murni. 4. Bandingkan selisih antar-opsi lokasi server.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengguna di Surabaya mengakses server di Singapura (jarak sekitar 1.400 km): t_prop satu arah = 1.400 / 200 = 7,0 ms (RTT murni 14,0 ms). Jika memakai simpul edge di Jakarta (780 km), t_prop = 3,9 ms (RTT murni 7,8 ms). Latihan: Berapa ms penghematan RTT murni bagi pengguna Makassar jika pindah dari server 2.200 km ke edge 900 km?</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan aproksimasi fisik propagasi; perutean paket penyedia internet dibahas pada bidang Jaringan.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk penerapan nasional lintas pulau di Indonesia (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung latensi hanya dari kapasitas bandwidth besar sambil mengabaikan jarak geografis ke server.</p>
  </details>

  <details open>
  <summary><h3>C. Penskalaan Otomatis GPU dan Pengurangan Waktu Menganggur</h3></summary>

  <p><em>Menyesuaikan jumlah simpul aktif dengan pola kunjungan harian (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekan biaya sewa GPU awan dengan mematikan kapasitas berlebih di luar jam sibuk. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola trafik puncak siang/malam dan akhir pekan</li>
    <li>Kebijakan scale-up proaktif sebelum acara terjadwal</li>
    <li>Waktu pemanasan (cold start) instans GPU baru</li>
    <li>Rasio utilisasi optimal agar layanan tetap responsif namun hemat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Utilisasi rata-rata armada GPU U_gpu = (total jam GPU terpakai / total jam GPU disewa) x 100% (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan jam pemakaian aktif pengguna per hari. 2. Catat jam GPU yang menyala dan ditagih. 3. Hitung U_gpu. 4. Atur ambang penskalaan jika U_gpu berada di bawah 55%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 10 simpul GPU menyala penuh 24 jam (240 jam sewa/hari), tetapi pemakaian aktif hanya 108 jam/hari. Nilai U_gpu = (108 / 240) x 100% = 45,0%. Jika auto-scaling memangkas sewa menjadi 150 jam/hari, U_gpu naik ke (108 / 150) x 100% = 72,0%. Latihan: Berapa persen pengurangan jam sewa GPU tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kebijakan kapasitas bisnis; sintaks konfigurasi orkestrator kontainer di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perhitungan biaya unit pada Subbab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan seluruh kapasitas GPU puncak menyala selama 24 jam penuh sepanjang bulan.</p>
  </details>

  <details open>
  <summary><h3>D. Ekonomi Unit Biaya per Jam Pengguna di Metaverse</h3></summary>

  <p><em>Mengukur apakah pendapatan per pengguna mampu menutup biaya komputasi (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung margin kotor operasional layanan dunia virtual per jam sesi aktif. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya GPU, bandwidth keluar (egress), dan penyimpanan</li>
    <li>Perbandingan biaya per jam ruang sosial ringan vs cloud rendering berat</li>
    <li>Ambang batas pendapatan rata-rata per pengguna (ARPU)</li>
    <li>Strategi pengelompokan pengguna agar beberapa klien berbagi satu peladen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya komputasi per jam pengguna C_jam = (biaya GPU per jam / pengguna per GPU) + (bandwidth GB per jam x tarif egress per GB) (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan tarif sewa GPU per jam dan jumlah pengguna konkuren yang dilayani per GPU. 2. Tambahkan biaya egress data per jam. 3. Bandingkan C_jam terhadap pendapatan iklan atau langganan per jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu GPU berbiaya Rp15.000/jam melayani 6 pengguna konkuren. Tiap pengguna mengonsumsi 0,5 GB/jam dengan tarif egress Rp1.200/GB. Maka C_jam = (15.000 / 6) + (0,5 x 1.200) = 2.500 + 600 = Rp3.100/jam. Latihan: Jika optimasi memungkinkan 10 pengguna berbagi satu GPU, berapa nilai C_jam yang baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada analisis biaya unit teknis; proyeksi keuangan makro dibahas di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kelayakan komersial aplikasi ritel dan konser (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan harga langganan tetap tanpa menghitung batas biaya GPU untuk pengguna sangat aktif.</p>
  </details>

  <details open>
  <summary><h3>E. Efisiensi Energi dan Pendinginan Beban Kerja Virtual</h3></summary>

  <p><em>Menilai jejak daya komputasi saat merancang ekosistem jangka panjang (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan keputusan optimasi poligon dan kompresi dengan efisiensi konsumsi listrik pusat data. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep Power Usage Effectiveness (PUE) pusat data</li>
    <li>Dampak penurunan kompleksitas adegan terhadap daya GPU</li>
    <li>Pemilihan pusat data yang menggunakan energi terbarukan</li>
    <li>Pelaporan metrik emisi komputasi per 1.000 jam sesi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total konsumsi energi fasilitas E_tot = E_ti x PUE dalam kilowatt-jam (kWh), dengan E_ti daya murni perangkat komputasi (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya perangkat keras aktif dikali durasi (E_ti). 2. Kalikan dengan PUE penyedia pusat data (umumnya 1,15–1,60). 3. Bandingkan opsi pusat data hijau terhadap opsi konvensional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Layanan menggunakan E_ti = 400 kWh per hari di pusat data ber-PUE 1,50, menghasilkan E_tot = 600 kWh/hari. Jika pindah ke pusat data efisien ber-PUE 1,20, E_tot turun menjadi 480 kWh/hari. Latihan: Berapa kWh energi yang dihemat selama 30 hari?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas kesadaran energi komputasi; isu keberlanjutan menyeluruh dirinci kembali di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan efisiensi teknis Bab 8 dengan tanggung jawab lingkungan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap aktivitas digital sepenuhnya bebas jejak energi fisik di dunia nyata.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 9: Konsep Digital Twin dan Pemodelan Berbasis Siklus Hidup</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dasar ilmiah kembaran digital dari representasi prototipe hingga instans operasional yang menyertai aset fisik sepanjang umurnya.</p>

  <details open>
  <summary><h3>A. Definisi Digital Twin: Ruang Fisik, Ruang Virtual, dan Aliran Data</h3></summary>

  <p><em>Tiga unsur pembentuk sistem kembaran digital sejati (Grieves & Vickers, 2017)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan model digital, bayangan digital, dan kembaran digital berdasarkan arah aliran datanya. (Grieves & Vickers, 2017)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang produk fisik beserta sensor pengukurannya</li>
    <li>Ruang produk virtual berisi model bentuk dan perilaku</li>
    <li>Koneksi data fisik-ke-virtual dan informasi virtual-ke-fisik</li>
    <li>Perbedaan digital model (manual), shadow (satu arah), dan twin (dua arah)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kematangan integrasi digital twin I_dt diberi skor 1 (model manual), 2 (shadow satu arah), 3 (twin dua arah), 4 (prediktif), hingga 5 (otonom) (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah pembaruan data otomatis atau manual. 2. Verifikasi apakah rekomendasi virtual memengaruhi operasi fisik secara otomatis. 3. Tentukan level I_dt yang sesuai dengan kesiapan pabrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gedung perkantoran menerima data suhu otomatis tiap 1 menit ke model 3D, namun penyesuaian AC masih dilakukan teknisi secara manual. Sistem ini berada pada level bayangan digital (I_dt = 2), bukan twin otonom. Latihan: Tentukan syarat teknis yang harus ditambahkan agar gedung naik ke level I_dt = 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada taksonomi digital twin; detail sensor IoT dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam Tahap I kontinum metaverse dari Bab 2.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut file CAD statis sebagai digital twin padahal tidak terhubung dengan aliran data real-time.</p>
  </details>

  <details open>
  <summary><h3>B. Digital Twin Prototype (DTP) dan Digital Twin Instance (DTI)</h3></summary>

  <p><em>Memisahkan cetak biru desain dari riwayat hidup tiap unit mesin (Grieves & Vickers, 2017)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana satu prototipe desain menurunkan ribuan instans kembaran yang mencatat sejarah berbeda. (Grieves & Vickers, 2017)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi DTP: geometri 3D, daftar bahan, dan aturan manufaktur</li>
    <li>Isi DTI: nomor seri, riwayat servis, hasil uji, dan sensor aktif</li>
    <li>Kumpulan agregat (Digital Twin Aggregate) untuk analisis armada</li>
    <li>Manfaat pelacakan anomali per unit dibanding rata-rata global</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih efisiensi antar-unit D_e = e_unit - e_prototipe digunakan untuk mendeteksi degradasi performa lebih dini (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simpan nilai efisiensi acuan dari DTP. 2. Bandingkan dengan bacaan aktual masing-masing DTI bernomor seri unik. 3. Tandai unit dengan penurunan D_e melebihi ambang 8% untuk inspeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>DTP pompa industri menetapkan efisiensi acuan 85,0%. DTI unit P-104 mencatat efisiensi 76,5%. Nilai D_e = 76,5 - 85,0 = -8,5% (melewati ambang peringatan 8%). Latihan: Jika unit P-108 mencatat 79,9%, apakah sudah memicu peringatan inspeksi?</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan arsitektur data siklus hidup; kalkulasi mekanika fluida pompa ada di bidang Teknik Mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemantauan armada industri pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan semua data perawatan unit berbeda ke dalam satu model umum sehingga riwayat rusak per mesin hilang.</p>
  </details>

  <details open>
  <summary><h3>C. Model Lima Dimensi Digital Twin dalam Industri</h3></summary>

  <p><em>Memadukan entitas fisik, model virtual, data, layanan, dan koneksi (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kerangka lima dimensi untuk merancang arsitektur digital twin yang lengkap dan mudah dirawat. (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi fisik (PE) dan dimensi virtual (VE)</li>
    <li>Dimensi layanan (Ss) untuk optimasi dan pemeliharaan</li>
    <li>Dimensi data fusi (DD) yang menggabungkan histori dan real-time</li>
    <li>Dimensi koneksi (CN) antar-keempat komponen lain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pasangan jalur koneksi antar-komponen pada arsitektur lengkap dihitung dengan kombinasi K_c = n(n - 1) / 2, dengan n = 4 komponen utama (PE, VE, DD, Ss) (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan 4 komponen inti sistem. 2. Hitung K_c = 6 jalur komunikasi logis. 3. Verifikasi protokol dan penanggung jawab tiap jalur. 4. Pastikan tidak ada jalur yang terputus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada perancangan lini pengemasan berbasis 4 komponen inti, harus ada K_c = 4 x 3 / 2 = 6 jalur koneksi dua arah yang terdefinisi jelas. Jika baru 4 jalur yang aktif (kurang PE-Ss dan VE-Ss), cakupan koneksi = (4 / 6) x 100% = 66,67%. Latihan: Hitung K_c jika komponen tambahan keamanan siber (SC) dihitung sebagai komponen ke-5.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada metodologi pemetaan sistem; implementasi layanan mikro awan dibahas pada rumpun Rekayasa Perangkat Lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan konseptual (Subbab 9.A) dengan implementasi telemetri (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun dimensi virtual megah tetapi melupakan dimensi layanan (Ss) yang memberi manfaat bisnis.</p>
  </details>

  <details open>
  <summary><h3>D. Simulasi Prediktif dan Analisis Skenario What-If</h3></summary>

  <p><em>Menguji perubahan beban kerja secara aman di dunia maya sebelum dieksekusi (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan replika digital untuk memperkirakan kegagalan alat dan membandingkan beberapa keputusan operasional. (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memanfaatkan histori sensor untuk memprediksi waktu sisa pakai (RUL)</li>
    <li>Menjalankan simulasi perubahan jadwal produksi tanpa menghentikan pabrik</li>
    <li>Memvalidasi prediksi model terhadap kejadian nyata secara berkala</li>
    <li>Batasan ketidakpastian model saat kondisi ekstrem belum pernah terjadi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat prediksi waktu henti rata-rata MAE = (jumlah |T_prediksi - T_aktual|) / m dalam satuan jam operasi (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan m kejadian perawatan masa lalu. 2. Bandingkan waktu prediksi sistem terhadap kejadian aktual. 3. Hitung MAE. 4. Kalibrasi ulang model jika MAE melebihi batas toleransi jadwal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4 kejadian keausan bantalan, selisih absolut antara prediksi dan aktual adalah 6 jam, 10 jam, 4 jam, dan 8 jam. MAE = (6 + 10 + 4 + 8) / 4 = 28 / 4 = 7,0 jam. Latihan: Jika model baru menghasilkan selisih 3, 5, 4, dan 4 jam, berapa persen penurunan MAE?</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan evaluasi akurasi prediksi; teori regresi dan pembelajaran mesin mendalam berada di rumpun AI.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aplikasi manufaktur dan energi pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memercayai keluaran simulasi what-if secara mutlak tanpa memvalidasi kesesuaian model dengan data lapangan.</p>
  </details>

  <details open>
  <summary><h3>E. Sinkronisasi Multi-Skala dan Pemeliharaan Akurasi Model</h3></summary>

  <p><em>Mencegah penyimpangan antara aset fisik yang menua dan model digitalnya (Grieves & Vickers, 2017)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga agar kembaran digital tetap akurat seiring modifikasi perangkat keras dan keausan fisik. (Grieves & Vickers, 2017)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah model drift saat komponen fisik diganti tanpa memperbarui model</li>
    <li>Prosedur kalibrasi berkala dan pencatatan perubahan konfigurasi</li>
    <li>Pemilihan tingkat kedetailan (LOD) sesuai peran pengguna</li>
    <li>Audit tahunan kesesuaian fisik-virtual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio deviasi model R_d = (|y_aktual - y_model| / y_aktual) x 100%, dengan ambang kalibrasi ulang jika R_d melebihi 5,0% (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan pengukuran acuan di lapangan y_aktual. 2. Ambil bacaan serupa dari model y_model. 3. Hitung R_d. 4. Jadwalkan kalibrasi ulang parameter jika R_d lebih besar dari 5,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsumsi daya terukur aktual pada chiller adalah y_aktual = 120,0 kW, sementara simulasi model memperkirakan y_model = 111,6 kW. Nilai R_d = (8,4 / 120,0) x 100% = 7,0%, memicu kalibrasi ulang. Latihan: Hitung batas atas dan bawah nilai y_model yang aman agar R_d tidak melebihi 5,0%.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola akurasi model; standar inspeksi fisik mengikuti regulasi masing-masing industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum membahas aliran data IoT pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan parameter model digital tidak pernah diperbarui bertahun-tahun pasca-renovasi pabrik.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 10: Integrasi IoT, Telemetri, dan Pembaruan Digital Twin</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas saluran pipa data dari sensor lapangan menuju model 3D metaverse agar status visual selalu mencerminkan kenyataan.</p>

  <details open>
  <summary><h3>A. Pemilihan Protokol Telemetri Ringan untuk Kembaran Digital</h3></summary>

  <p><em>Menentukan kapan memakai MQTT, HTTP, atau aliran WebSocket (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih protokol pengiriman data sensor yang efisien sesuai frekuensi bacaan dan kondisi jaringan. (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola publish-subscribe hemat daya menggunakan MQTT</li>
    <li>Keunggulan WebSocket untuk pembaruan dua arah ke klien visual</li>
    <li>Perbandingan ukuran header protokol terhadap beban data sensor</li>
    <li>Pengamanan saluran menggunakan enkripsi TLS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Overhead relatif protokol O_p = (ukuran header / (ukuran header + ukuran muatan)) x 100% (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ukuran muatan data sensor (misalnya JSON 40 byte). 2. Catat ukuran header protokol. 3. Hitung O_p. 4. Pilih protokol dengan O_p terendah untuk jaringan berkuota terbatas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor suhu mengirim muatan 20 byte. Jika memakai header 180 byte, O_p = (180 / 200) x 100% = 90,0% (sangat boros). Jika memakai protokol ringan ber-header 10 byte, O_p = (10 / 30) x 100% = 33,33%. Latihan: Hitung O_p untuk muatan 50 byte dengan header 25 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan pemilihan protokol dari sisi sistem; detail rangkaian elektronika sensor ada di bidang Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung arsitektur data lima dimensi dari Bab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim seluruh bacaan sensor tekanan menggunakan HTTP polling berulang tiap 100 ms tanpa caching.</p>
  </details>

  <details open>
  <summary><h3>B. Laju Sampling, Agregasi Tepi, dan Pengurangan Beban Data</h3></summary>

  <p><em>Menghindari membanjiri ruang metaverse dengan jutaan titik data mentah (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola volume telemetri harian melalui penyaringan dan peringkasan data di gerbang tepi (edge gateway). (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan volume penyimpanan harian berdasarkan jumlah sensor</li>
    <li>Penerapan kompresi perubahan nilai (deadband filtering)</li>
    <li>Agregasi rata-rata, minimum, dan maksimum tiap menit</li>
    <li>Penyimpanan data mentah untuk audit terpisah dari umpan visual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Volume data harian V_h = N_sensor x f_sample x 86.400 x B_pesan dalam satuan byte, dengan f_sample frekuensi per detik (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total pesan per detik (N_sensor x f_sample). 2. Kalikan 86.400 detik/hari dan ukuran rata-rata pesan B_pesan. 3. Terapkan faktor pengurangan agregasi jika melebihi anggaran penyimpanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 100 sensor mengirim data 1 kali/detik (1 Hz) dengan ukuran 100 byte per pesan. Volume harian V_h = 100 x 1 x 86.400 x 100 = 864.000.000 byte (864,0 MB/hari). Jika diringkas menjadi 1 kali tiap 10 detik (0,1 Hz), V_h turun menjadi 86,4 MB/hari. Latihan: Hitung V_h per hari dalam GB untuk 250 sensor pada 0,5 Hz dengan ukuran 80 byte.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perencanaan beban data; konfigurasi perangkat keras gateway di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menekan biaya penyimpanan awan yang telah dibahas pada Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim seluruh data mentah berfrekuensi tinggi langsung ke setiap headset VR pengguna.</p>
  </details>

  <details open>
  <summary><h3>C. Penanganan Data Hilang, Anomali, dan Stempel Waktu</h3></summary>

  <p><em>Mencegah tampilan digital twin menipu akibat bacaan sensor rusak (Grieves & Vickers, 2017)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga keandalan tampilan status dengan validasi data otomatis dan sinkronisasi waktu antar-sensor. (Grieves & Vickers, 2017)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinkronisasi jam perangkat menggunakan protokol waktu standar (NTP)</li>
    <li>Deteksi nilai lonjakan tidak masuk akal (outlier)</li>
    <li>Indikator visual abu-abu bila sensor kehilangan kontak terlalu lama</li>
    <li>Perbedaan nilai nol aktual dan data belum masuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kelengkapan telemetri C_t = (jumlah pesan valid diterima / jumlah pesan seharusnya diterima) x 100% dalam jendela 1 jam (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah pesan yang semestinya tiba (frekuensi x 3.600 detik). 2. Hitung pesan valid lolos pemeriksaan rentang. 3. Hitung C_t. 4. Beri tanda peringatan jika C_t turun di bawah 98,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor getaran diharapkan mengirim 3.600 pesan per jam (1 Hz). Dalam satu jam diterima 3.492 pesan valid (108 hilang/tidak valid). Nilai C_t = (3.492 / 3.600) x 100% = 97,0%, memicu tanda peringatan mutu data. Latihan: Berapa pesan valid minimum agar C_t minimal 99,0% pada jendela 1 jam?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip kualitas data operasional; metode statistik deteksi anomali mendalam ada di rumpun Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat sebelum menjalankan visualisasi keputusan pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan angka suhu terakhir seolah masih hidup meski sensor sebenarnya sudah putus dua jam lalu.</p>
  </details>

  <details open>
  <summary><h3>D. Pemetaan Data Sensor ke Representasi Visual 3D</h3></summary>

  <p><em>Menerjemahkan angka mentah menjadi warna, gerak, dan peringatan yang cepat dipahami (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang kode visual intuitif agar operator tidak tenggelam dalam lautan teks angka di ruang maya. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta panas warna (heatmap) suhu dengan skala kontras ramah buta warna</li>
    <li>Animasi kecepatan putaran komponen sesuai RPM sebenarnya</li>
    <li>Hierarki peringatan: normal, waspada, dan kritis</li>
    <li>Panel grafik tren hanya muncul saat objek dipilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu identifikasi masalah R_w = (waktu deteksi pada dasbor 3D / waktu deteksi pada tabel teks) digunakan untuk mengukur keefektifan visualisasi (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan skenario uji 5 anomali tersembunyi. 2. Ukur rata-rata waktu temuan pada tabel teks vs model 3D. 3. Hitung R_w; nilai di bawah 1,0 menunjukkan visualisasi 3D lebih cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Operator menemukan anomali suhu panas dalam 28 detik lewat tabel teks, dan hanya 14 detik lewat peta panas 3D. Nilai R_w = 14 / 28 = 0,50 (50% lebih cepat). Latihan: Jika waktu deteksi 3D mencapai 21 detik dibanding 30 detik pada tabel teks, berapa persen penghematan waktunya?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang dasar psikologi warna dan ergonomi antarmuka web umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aliran data IoT ke pengalaman pengguna akhir pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menampilkan seluruh 200 label angka sekaligus melayang di udara hingga menutupi bentuk mesin itu sendiri.</p>
  </details>

  <details open>
  <summary><h3>E. Keamanan Aliran Data Telemetri dan Pemisahan Jaringan</h3></summary>

  <p><em>Melindungi kendali pabrik dari celah akses lewat antarmuka visual (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan pemisahan hak akses baca dan tulis agar pengguna metaverse biasa tidak dapat mengirim perintah ke mesin fisik. (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan zona jaringan operasional (OT) dan jaringan TI visual</li>
    <li>Penggunaan akun baca-saja (read-only) untuk mayoritas pengamat virtual</li>
    <li>Pencatatan log audit untuk setiap perintah perubahan parameter</li>
    <li>Verifikasi dua lapis sebelum perintah virtual diteruskan ke aktuator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio akun berhak istimewa R_priv = (akun dengan akses tulis kendali / total akun pengamat digital twin) x 100%, idealnya dijaga serendah mungkin (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit seluruh akun yang terhubung ke antarmuka digital twin. 2. Kelompokkan akun baca-saja dan akun kendali tulis. 3. Hitung R_priv. 4. Cabut izin tulis dari pengguna yang tidak membutuhkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 80 akun pengamat ruang kontrol virtual, hanya 4 insinyur bersertifikat yang diberi hak tulis perintah. Nilai R_priv = (4 / 80) x 100% = 5,0%. Latihan: Jika 6 akun magang tidak sengaja mendapat akses tulis, berapa nilai R_priv baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata kelola keamanan akses; uji penetrasi jaringan SCADA dibahas di bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aspek keamanan dan tata kelola Bab 16 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan akun tampilan pameran publik dengan kredensial kendali produksi di pabrik.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 11: Ekonomi Virtual, Monetisasi Kreator, dan Peran Sekilas NFT</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas aliran nilai ekonomi di dalam dunia virtual serta meninjau peran konseptual kepemilikan aset digital (NFT sekilas) tanpa membahas rincian kriptografi blockchain (Buku 18).</p>

  <details open>
  <summary><h3>A. Model Ekonomi Tertutup vs Ekonomi Kreator Terbuka</h3></summary>

  <p><em>Bagaimana nilai uang beredar di antara pengguna, kreator, dan pengembang (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan model ekonomi satu arah penerbit terhadap pasar dua arah yang memberdayakan kreator. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendapatan penjualan item resmi (skin, ruang, layanan)</li>
    <li>Pembagian nilai pada pasar kreator ke pengguna akhir</li>
    <li>Risiko inflasi mata uang virtual akibat suplai berlebih</li>
    <li>Pengaruh nilai tukar keluar terhadap stabilitas ekonomi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks sirkulasi nilai kreator S_k = (total pembayaran ke kreator / total belanja pengguna) x 100% (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat total belanja pengguna pada suatu kuartal. 2. Hitung total pencairan royalti dan penjualan kreator. 3. Hitung S_k. 4. Pantau apakah ekosistem tetap sehat menarik kreator baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Total belanja pengguna mencapai Rp2.000.000.000 dan pembayaran bersih ke kreator sebesar Rp760.000.000. Nilai S_k = (760.000.000 / 2.000.000.000) x 100% = 38,0%. Latihan: Berapa pembayaran kreator bila S_k ditingkatkan menjadi 45,0% pada total belanja yang sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip ekonomi platform; perhitungan akuntansi pajak spesifik di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kajian monetisasi kreator VRChat pada Bab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak mata uang hadiah tanpa batas hingga harga barang digital kehilangan keseimbangan nilai.</p>
  </details>

  <details open>
  <summary><h3>B. Ekonomi Barang Virtual dan Kelangkaan Digital Buatan</h3></summary>

  <p><em>Mengapa pengguna rela membayar untuk objek tanpa wujud fisik (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pendorong nilai barang virtual seperti ekspresi identitas, status sosial, dan fungsi akses ruang. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan nilai guna (akses ruang) dan nilai simbolis (estetika)</li>
    <li>Ketersediaan terbatas untuk koleksi musiman</li>
    <li>Risiko spekulasi berlebihan ketika harga lepas dari fungsi</li>
    <li>Perlindungan konsumen terhadap pembelian impulsif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Harga rata-rata per pembeli ARPPU = total pendapatan penjualan item / jumlah pembeli unik dalam satu periode (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan pengguna aktif dari pengguna yang melakukan transaksi. 2. Bagi total pendapatan dengan jumlah pembeli unik. 3. Bandingkan ARPPU terhadap biaya akuisisi pelanggan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10.000 pengunjung pameran virtual, 400 orang membeli item dengan total penjualan Rp48.000.000. Maka tingkat konversi = 4,0% dan ARPPU = Rp48.000.000 / 400 = Rp120.000. Latihan: Jika jumlah pembeli naik menjadi 500 dengan ARPPU turun menjadi Rp105.000, berapa total pendapatan baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi psikologis skema kotak acak (loot box) untuk gim hiburan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemodelan pendapatan pada konser dan pameran (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pengunjung akan membeli barang virtual padahal tingkat konversi wajar sering berada di 2%–5%.</p>
  </details>

  <details open>
  <summary><h3>C. Peran Sekilas NFT sebagai Bukti Kepemilikan Digital</h3></summary>

  <p><em>Gambaran tingkat tinggi tanpa membedah protokol kriptografi (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas gagasan tanda bukti kepemilikan unik dan batasannya pada ekosistem metaverse. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep penanda unik untuk membedakan aset asli dan salinan</li>
    <li>Pemisahan antara catatan kepemilikan dan berkas visual 3D</li>
    <li>Risiko tautan aset mati apabila peladen penyimpanan berhenti</li>
    <li>Catatan cakupan: rincian hash, kontrak pintar, dan konsensus dibahas di Buku 18</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya bersih transaksi minting relatif terhadap harga jual R_tx = (biaya jaringan / harga jual item) x 100%, harus dijaga rendah agar ekonomi mikro masuk akal (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total biaya penerbitan dan transaksi pada jaringan uji. 2. Bandingkan terhadap harga jual rata-rata aset. 3. Hitung R_tx. 4. Evaluasi kelayakan jika R_tx di atas 10,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Item busana virtual dijual seharga Rp50.000 dengan biaya pencatatan jaringan Rp12.500. Nilai R_tx = (12.500 / 50.000) x 100% = 25,0% (tidak layak untuk transaksi mikro). Latihan: Berapa batas harga jual minimum agar biaya transaksi Rp5.000 tidak melampaui 5,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Sengaja dibatasi pada tingkat konsep sekilas; TIDAK membahas NFT detail, smart contract, hash, atau konsensus blockchain (Buku 18, Kriptografi Terapan).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan isu portabilitas lisensi aset (Bab 6.C) dengan pembahasan ekonomi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kepemilikan bukti digital otomatis memberikan hak cipta penuh atau menjamin aset dapat tampil di semua gim.</p>
  </details>

  <details open>
  <summary><h3>D. Model Monetisasi B2B: Sewa Ruang, Lisensi, dan Pelatihan</h3></summary>

  <p><em>Sumber pendapatan paling stabil dibandingkan spekulasi aset digital (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menelaah model bisnis korporasi berbasis langganan ruang virtual, biaya persiapan acara, dan lisensi tahunan. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket langganan bulanan berdasarkan jumlah kursi pengguna</li>
    <li>Jasa pembuatan ruang pameran atau kembaran digital khusus</li>
    <li>Pendapatan tambahan dari analitik kunjungan dan dukungan teknis</li>
    <li>Keunggulan arus kas terprediksi dibanding penjualan item tunggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendapatan berulang tahunan ARR = jumlah klien aktif x rata-rata biaya langganan bulanan x 12 (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah klien korporat aktif pada kontrak berulang. 2. Kalikan rata-rata nilai kontrak per bulan. 3. Setahunkan dengan faktor 12. 4. Bandingkan ARR terhadap beban operasional tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penyedia layanan ruang virtual memiliki 15 klien korporat dengan rata-rata langganan Rp8.000.000/bulan. Maka ARR = 15 x 8.000.000 x 12 = Rp1.440.000.000. Latihan: Berapa tambahan klien yang dibutuhkan agar ARR menembus Rp2.000.000.000?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model monetisasi layanan metaverse; akuntansi keuangan lanjutan di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke evaluasi kelayakan bisnis pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai proyek jasa pembuatan satu kali seolah merupakan pendapatan berulang tahunan.</p>
  </details>

  <details open>
  <summary><h3>E. Perlindungan Kreator, Hak Cipta, dan Royalti Berkelanjutan</h3></summary>

  <p><em>Menjaga insentif inovasi di dalam ruang virtual kolaboratif (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang mekanisme pengakuan karya dan distribusi royalti otomatis pada aset yang dipakai ulang. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Klasifikasi lisensi pribadi, komersial, dan boleh dimodifikasi</li>
    <li>Prosedur penghapusan cepat bila terjadi penjiplakan aset 3D</li>
    <li>Pembagian royalti antara pembuat model, animator, dan pengembang ruang</li>
    <li>Transparansi laporan penjualan bagi kreator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Porsi royalti masing-masing kontributor R_c = P_bersih x (porsi persen / 100), dengan jumlah seluruh porsi persen sama dengan 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan persentase hak bagi tiap kontributor sebelum proyek rilis. 2. Hitung pendapatan bersih pasca potongan platform. 3. Alokasikan sesuai persentase. 4. Arsipkan bukti persetujuan bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu paket ruang virtual terjual bersih Rp10.000.000 dengan kesepakatan 50% pembuat 3D, 30% pemrogram interaksi, dan 20% desainer suara. Masing-masing menerima Rp5.000.000, Rp3.000.000, dan Rp2.000.000. Latihan: Jika ada 4 kontributor dengan bobot 40%, 25%, 20%, dan 15%, hitung pembagian dari Rp16.000.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan prinsip teknis pembagian hasil; sengketa hukum kekayaan intelektual ditangani ahli hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metadata lisensi portabel pada Bab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memulai kolaborasi pembuatan aset bersama tanpa kesepakatan tertulis mengenai pembagian persentase royalti.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 12: Aplikasi Industri: Manufaktur, Kota Cerdas, dan Energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah kasus penggunaan bernilai tinggi pada sektor industri berat yang memanfaatkan konvergensi metaverse dan digital twin untuk efisiensi nyata.</p>

  <details open>
  <summary><h3>A. Pabrik Virtual dan Perencanaan Tata Letak Lini Produksi</h3></summary>

  <p><em>Mengoptimalkan alur kerja mesin sebelum pemasangan fisik dilakukan (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi tata letak pabrik dalam ruang virtual kolaboratif untuk menekan waktu tempuh material dan risiko tabrakan. (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi jalur kendaraan pemindah barang dan operator</li>
    <li>Pengujian ergonomis jarak jangkau sebelum membeli peralatan</li>
    <li>Rapat lintas disiplin antara teknisi, arsitek, dan manajemen di ruang 3D</li>
    <li>Pemangkasan biaya bongkar ulang akibat salah desain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase perbaikan jarak tempuh P_j = ((J_lama - J_baru) / J_lama) x 100% dalam satuan meter per siklus (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak rata-rata perpindahan material pada denah lama. 2. Rancang ulang posisi stasiun kerja di pabrik virtual. 3. Ukur jarak baru J_baru. 4. Hitung P_j dan estimasi waktu yang dihemat per shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Denah lama memerlukan jarak tempuh material J_lama = 120 m per siklus. Setelah penataan ulang virtual, jarak turun menjadi J_baru = 84 m. Perbaikan P_j = ((120 - 84) / 120) x 100% = 30,0%. Latihan: Jika ada 250 siklus per hari, berapa kilometer jarak tempuh yang dihemat tiap hari?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perencanaan kolaboratif ruang virtual; rincian pelatihan AR lini pabrik dibahas di Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan arsitektur digital twin lima dimensi dari Bab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli mesin produksi bernilai miliaran rupiah sebelum memverifikasi ruang gerak perawatan di model virtual.</p>
  </details>

  <details open>
  <summary><h3>B. Pemantauan Gedung Pintar dan Manajemen Energi Fasilitas</h3></summary>

  <p><em>Memadukan sensor suhu, cahaya, dan okupansi dalam tampilan 3D gedung (Grieves & Vickers, 2017)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kembaran digital gedung untuk mengidentifikasi zona pemborosan pendingin udara dan penerangan. (Grieves & Vickers, 2017)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan zona suhu per lantai secara waktu nyata</li>
    <li>Deteksi otomatis ruangan kosong yang masih menyalakan AC</li>
    <li>Pengujian jadwal nyala-mati peralatan untuk menekan beban puncak</li>
    <li>Pelaporan penghematan energi tahunan ke pengelola gedung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan konsumsi energi tahunan H_e = (E_awal - E_akhir) x tarif per kWh (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat baseline konsumsi listrik tahunan E_awal. 2. Jalankan kendali berbasis pemantauan digital twin. 3. Ukur konsumsi tahun berikutnya E_akhir. 4. Kalikan selisih dengan tarif listrik rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gedung kantor mengonsumsi 1.200.000 kWh per tahun. Setelah optimasi jadwal HVAC melalui digital twin, konsumsi turun menjadi 1.056.000 kWh (turun 12,0%). Dengan tarif Rp1.500/kWh, H_e = 144.000 x 1.500 = Rp216.000.000/tahun. Latihan: Hitung H_e jika penurunan hanya 8,5% pada tarif yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan listrik tegangan tinggi gedung (dirujuk ke bidang Kelistrikan).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan pipeline telemetri dan peta panas 3D dari Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang puluhan sensor gedung tanpa mengintegrasikan datanya ke keputusan pengoperasian AC harian.</p>
  </details>

  <details open>
  <summary><h3>C. Digital Twin Kota Cerdas untuk Lalu Lintas dan Tata Ruang</h3></summary>

  <p><em>Mensimulasikan dampak pembangunan baru terhadap kemacetan dan drainase (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pemerintah kota memakai replika kota 3D untuk menguji skenario transportasi dan kebijakan publik. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan aliran kendaraan berdasarkan data kamera lalu lintas</li>
    <li>Visualisasi dampak ketinggian gedung baru terhadap angin dan bayangan</li>
    <li>Partisipasi warga melihat maket digital secara interaktif sebelum proyek disetujui</li>
    <li>Simulasi genangan banjir dari data curah hujan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kelancaran lalu lintas I_l = (kecepatan rata-rata aktual / kecepatan batas wajar) x 100% (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil data kecepatan koridor jalan dari sensor atau GPS. 2. Bandingkan dengan kecepatan batas wajar. 3. Uji perubahan durasi lampu lalu lintas pada model kota virtual. 4. Evaluasi kenaikan I_l.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Koridor jalan dengan batas wajar 40 km/jam mencatat kecepatan rata-rata aktual 18 km/jam (I_l = 45,0%). Setelah penyesuaian simulasi lampu hijau, kecepatan naik menjadi 26 km/jam sehingga I_l = 65,0%. Latihan: Berapa peningkatan persentase kecepatan aktual dari 18 menjadi 26 km/jam?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemanfaatan digital twin untuk tata ruang; rekayasa struktur jalan berada di bidang Teknik Sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks penerapan kota pintar di Indonesia pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun maket kota 3D indah tanpa terhubung dengan data lalu lintas atau masukan kebijakan publik.</p>
  </details>

  <details open>
  <summary><h3>D. Inspeksi Jarak Jauh Infrastruktur Energi dan Utilitas</h3></summary>

  <p><em>Memantau gardu listrik, turbin, dan jaringan pipa tanpa selalu turun ke lokasi (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi frekuensi perjalanan inspeksi berbahaya dengan kolaborasi insinyur di replika digital fasilitas. (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi hasil pemindaian laser dan foto drone berkala</li>
    <li>Penandaan titik korosi atau retakan langsung pada koordinat 3D</li>
    <li>Kolaborasi jarak jauh antara pakar pusat dan teknisi lapangan</li>
    <li>Pengurangan paparan risiko keselamatan di area terpencil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan biaya perjalanan inspeksi B_insp = (jumlah perjalanan berkurang x biaya rata-rata per perjalanan) (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah kunjungan inspeksi tahunan sebelumnya. 2. Identifikasi kunjungan yang cukup digantikan pemeriksaan virtual. 3. Kalikan penghematan kunjungan dengan biaya rata-rata tiket, akomodasi, dan uang harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah operator meninjau 40 kunjungan inspeksi tahunan ke gardu terpencil dengan biaya Rp6.500.000 per kunjungan. Sebanyak 16 kunjungan berhasil digantikan oleh inspeksi virtual terpadu. Penghematan B_insp = 16 x Rp6.500.000 = Rp104.000.000/tahun. Latihan: Berapa persen pengurangan total biaya perjalanan tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada efisiensi inspeksi berbasis replika digital; keselamatan kerja listrik tegangan tinggi di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan data sensor jarak jauh Bab 10 dengan keputusan operasional lapangan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus total seluruh inspeksi fisik tanpa menyisakan pemeriksaan wajib untuk komponen kritis.</p>
  </details>

  <details open>
  <summary><h3>E. Rantai Pasok Global dan Visibilitas Logistik End-to-End</h3></summary>

  <p><em>Memantau pergerakan armada, kapasitas gudang, dan potensi sumbatan (Grieves & Vickers, 2017)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ruang kolaborasi virtual untuk merespons gangguan keterlambatan pasokan secara cepat. (Grieves & Vickers, 2017)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi kapasitas rak gudang dan jalur pengiriman dalam satu tampilan</li>
    <li>Simulasi dampak penutupan satu pelabuhan terhadap stok pabrik</li>
    <li>Koordinasi tim pengadaan lintas negara dengan visual yang sama</li>
    <li>Pengurangan biaya kelebihan stok pengaman (safety stock)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio ketepatan pengiriman OTIF = (jumlah pesanan tepat waktu dan lengkap / total pesanan) x 100% (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam jumlah pesanan terpenuhi lengkap tepat waktu sebelum implementasi. 2. Pantau perubahannya sesudah simulasi risiko diterapkan. 3. Hitung selisih kenaikan OTIF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 500 pengiriman bulanan, awalnya hanya 440 yang tepat waktu dan lengkap (OTIF = 88,0%). Setelah pemantauan dan simulasi jalur alternatif digital twin, naik menjadi 475 pengiriman (OTIF = 95,0%). Latihan: Jika total pesanan bulan depan 640 dan target OTIF 96,25%, berapa pesanan yang wajib tepat waktu dan lengkap?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas visibilitas logistik tingkat sistem; rumus optimasi transportasi detail berada di Teknik Industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai bisnis nyata metaverse industri di luar hiburan.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan animasi truk bergerak tanpa indikator keterlambatan dan tindakan alternatif yang dapat diambil.</p>
  </details>

  <details open>
  <summary><h3>F. Validasi Keamanan Kerja dan Simulasi Tanggap Darurat Kolektif</h3></summary>

  <p><em>Melatih banyak tim sekaligus menghadapi skenario berbahaya tanpa risiko fisik (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan latihan evakuasi dan koordinasi krisis lintas tim dalam replika fasilitas nyata. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simulasi penyebaran asap dan jalur evakuasi pada denah gedung</li>
    <li>Evaluasi komunikasi radio antar-tim penyelamat di ruang virtual</li>
    <li>Pencatatan waktu keluar dari zona bahaya per individu</li>
    <li>Pengulangan skenario dengan variasi titik hambatan berbeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu evakuasi rata-rata T_ev = (jumlah waktu keluar seluruh peserta / jumlah peserta) dalam satuan detik (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai pencatat waktu saat alarm virtual berbunyi. 2. Hentikan saat setiap avatar mencapai titik kumpul aman. 3. Hitung rata-rata T_ev dan nilai terlama. 4. Perbaiki penempatan rambu bila T_ev melewati batas aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan evakuasi virtual melibatkan 6 peserta dengan waktu keluar 95, 110, 105, 120, 90, dan 110 detik. Rata-rata T_ev = 630 / 6 = 105,0 detik (1 menit 45 detik). Latihan: Jika target maksimal adalah 95,0 detik, berapa detik rata-rata pengurangan yang harus dicapai?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas latihan tanggap darurat kolektif berbasis digital twin; prosedur medis darurat berada di Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum masuk ke aplikasi sosial dan hiburan publik pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelenggarakan latihan darurat sekali saja tanpa debriefing pencatatan hambatan jalur keluar.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 13: Aplikasi Sosial: Komunitas, Konser Virtual, dan Ruang Publik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana ruang virtual menghadirkan pengalaman budaya, hiburan kolektif, dan interaksi lintas jarak yang melampaui panggilan video biasa.</p>

  <details open>
  <summary><h3>A. Arsitektur Konser Virtual dan Pengalaman Musik Kolektif</h3></summary>

  <p><em>Menghadirkan rasa kebersamaan penonton pada skala ribuan hingga jutaan (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tata panggung, pencahayaan, dan interaksi penonton untuk pertunjukan musik di dunia virtual. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penciptaan efek visual dinamis yang tidak mungkin di panggung fisik</li>
    <li>Sinkronisasi audio musik dengan gerakan cahaya dan animasi avatar</li>
    <li>Pembagian kerumunan ke instans kecil agar tiap ruangan tetap terasa ramai</li>
    <li>Opsi menonton ulang melalui rekaman spasial</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendapatan rata-rata per penonton konser R_k = (penjualan tiket + merchandise virtual) / jumlah penonton unik (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan pemasukan tiket dan item kenangan virtual. 2. Bagi dengan jumlah penonton unik. 3. Bandingkan dengan biaya produksi panggung virtual dan biaya peladen Bab 8.D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konser virtual menarik 20.000 penonton dengan penjualan tiket Rp600.000.000 dan item virtual Rp300.000.000. Total Rp900.000.000, sehingga R_k = Rp900.000.000 / 20.000 = Rp45.000 per penonton. Latihan: Jika biaya produksi total Rp540.000.000, berapa persen margin keuntungan acara?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyelenggaraan sosial virtual; teknik produksi audio musik di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penerapan strategi skalabilitas jaringan Bab 7 dalam skenario nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan ribuan avatar ke satu instans tanpa pencahayaan terukur sehingga frame rate jatuh drastis.</p>
  </details>

  <details open>
  <summary><h3>B. Pameran Seni, Museum Virtual, dan Aksesibilitas Budaya</h3></summary>

  <p><em>Membuka koleksi bersejarah bagi pengunjung lintas daerah dan penyandang disabilitas (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kurasi ruang pamer digital yang menghargai skala karya dan kenyamanan navigasi pengunjung. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penataan alur pandang pengunjung dari pintu masuk ke ruang utama</li>
    <li>Pemilihan mode navigasi ramah pengguna pemula dan pengguna kursi roda</li>
    <li>Penjelasan kurator berupa audio spasial saat mendekati karya</li>
    <li>Preservasi artefak langka dalam format digital resolusi tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat penyelesaian kunjungan T_k = (jumlah pengunjung melihat minimal 70% ruang / total pengunjung masuk) x 100% (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan zona wajib museum (misal 10 ruang). 2. Lacak berapa pengunjung melewati minimal 7 zona. 3. Hitung T_k. 4. Sederhanakan peta arah jika T_k di bawah 40,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 800 orang memasuki museum virtual, dan 420 orang mengunjungi minimal 7 dari 10 galeri yang tersedia. Tingkat penyelesaian T_k = (420 / 800) x 100% = 52,5%. Latihan: Berapa pengunjung yang harus menyelesaikan kunjungan agar T_k mencapai 60,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fotografi fotogrametri detail untuk pemindaian artefak (Buku 34).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelestarian budaya lokal yang juga relevan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin ruang galeri fisik terlalu luas hingga pengunjung lelah berjalan melintasi ruang kosong.</p>
  </details>

  <details open>
  <summary><h3>C. Pariwisata Virtual sebagai Pelengkap Destinasi Fisik</h3></summary>

  <p><em>Menggunakan pratinjau imersif untuk memicu minat kunjungan nyata (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi peran ruang pratinjau destinasi wisata dalam membantu calon wisatawan merencanakan perjalanan. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eksplorasi jarak pandang dari kamar hotel dan lingkungan pantai</li>
    <li>Pemandu wisata lokal yang menemani kelompok kecil secara interaktif</li>
    <li>Pemasaran kuliner dan kerajinan daerah secara langsung</li>
    <li>Pengukuran konversi dari kunjungan virtual ke pemesanan fisik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konversi wisata K_w = (jumlah pemesanan paket wisata fisik pasca-tur virtual / jumlah peserta tur virtual) x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri kode promo unik pada akhir sesi tur virtual. 2. Lacak penukaran kode saat pemesanan paket nyata. 3. Hitung K_w. 4. Bandingkan nilai transaksi terhadap biaya pembuatan tur virtual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tur virtual menarik 3.000 peserta dan menghasilkan 135 pemesanan paket wisata nyata menggunakan kode unik. Nilai K_w = (135 / 3.000) x 100% = 4,50%. Latihan: Jika laba bersih rata-rata per paket Rp1.000.000, hitung total laba yang dihasilkan dari konversi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsep pratinjau sosial; manajemen perhotelan di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peluang komersial menarik bagi pelaku pariwisata Indonesia (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap wisata virtual menggantikan total kebutuhan manusia untuk bepergian secara fisik.</p>
  </details>

  <details open>
  <summary><h3>D. Ruang Komunitas Ramah Lansia dan Dukungan Sosial</h3></summary>

  <p><em>Mengurangi isolasi sosial melalui pertemuan rutin lintas kota (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang ruang sosial berkecepatan rendah dengan antarmuka sederhana bagi kelompok usia lanjut. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontras warna jelas, ukuran teks besar, dan minim gangguan visual</li>
    <li>Opsi kontrol duduk sehingga pengguna tidak perlu berdiri lama</li>
    <li>Kegiatan bersama sederhana seperti bernyanyi, catur, dan bercerita</li>
    <li>Pendampingan awal oleh relawan atau anggota keluarga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keteraturan kehadiran R_h = (rata-rata sesi dihadiri per bulan / total sesi terjadwal per bulan) x 100% (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jadwalkan sesi mingguan tetap (4 sesi/bulan). 2. Catat rata-rata kehadiran tiap peserta. 3. Hitung R_h. 4. Evaluasi hambatan teknis apabila R_h turun di bawah 65,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komunitas lansia menjadwalkan 4 pertemuan sebulan. Dari 12 anggota, rata-rata tiap anggota hadir 3 kali sebulan sehingga R_h = (3 / 4) x 100% = 75,0%. Latihan: Jika 2 sesi terkendala teknis sehingga rata-rata turun menjadi 2,2 sesi dari 4, berapa nilai R_h?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas desain ruang sosial inklusif; layanan terapi klinis lansia dibahas di rumpun Kesehatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan sisi kemanusiaan aplikasi sosial di luar hiburan remaja.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai menu rumit penuh ikon kecil dan istilah asing yang membingungkan pengguna non-teknis.</p>
  </details>

  <details open>
  <summary><h3>E. Pengelolaan Acara Sosial Besar: Moderator dan Etika Tamu</h3></summary>

  <p><em>Menjaga ketertiban ruang publik ketika puluhan komunitas bertemu (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rasio ideal moderator terhadap peserta agar acara sosial tetap nyaman dan bebas gangguan. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan moderator di tiap instans utama dan cadangan di pintu masuk</li>
    <li>Panduan tata tertib singkat saat layar pemuatan muncul</li>
    <li>Sistem peringatan bertingkat sebelum sanksi pengeluaran dari ruang</li>
    <li>Laporan evaluasi pasca-acara untuk perbaikan pengamanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengawasan R_mod = jumlah peserta / jumlah moderator aktif (direkomendasikan maksimal 25–40 peserta per moderator untuk acara terbuka) (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan estimasi peserta per instans. 2. Bagi dengan batas aman 30 peserta per moderator. 3. Bulatkan ke atas untuk menentukan jumlah minimal relawan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah festival komunitas mengantisipasi 260 peserta publik aktif. Dengan standar 1 moderator untuk maksimal 30 peserta, dibutuhkan 260 / 30 = 8,67, dibulatkan ke atas menjadi 9 moderator aktif. Latihan: Berapa moderator minimal jika kapasitas naik menjadi 400 peserta dengan batas 25 peserta per moderator?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada operasi acara; kebijakan hukum kejahatan siber dibahas pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keselamatan ruang pribadi Bab 5.E dengan manajemen acara nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka akses publik tanpa satu pun moderator bertugas hingga perusak suasana menghentikan acara.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 14: Aplikasi Pendidikan, Rapat Imersif, dan Kolaborasi Kerja</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji kapan ruang virtual kolaboratif memberi keunggulan nyata atas panggilan video 2D dalam belajar dan bekerja bersama.</p>

  <details open>
  <summary><h3>A. Kapan Rapat Imersif Lebih Efektif daripada Video Conference 2D</h3></summary>

  <p><em>Mencegah pemaksaan headset pada rapat laporan rutin singkat (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih media pertemuan secara tepat berdasarkan tujuan diskusi, kebutuhan spasial, dan durasi. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat tinjauan data tabular lebih cepat di layar datar 2D</li>
    <li>Rapat desain produk 3D dan curah gagasan spasial unggul di VR</li>
    <li>Beban persiapan perangkat dan kelelahan mata pada sesi panjang</li>
    <li>Panduan batas durasi sesi rapat VR maksimal 45–60 menit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesesuaian media K_m = skor manfaat spasial (1–5) + skor kebutuhan kolaborasi aktif (1–5) - skor hambatan teknis (1–5) (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri skor tiga aspek tersebut sebelum menjadwalkan rapat. 2. Jika K_m bernilai 6 ke atas, pilih ruang virtual 3D. 3. Jika di bawah 6, gunakan panggilan video 2D biasa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rapat tinjauan arsitektur gedung memiliki manfaat spasial 5, kolaborasi aktif 4, dan hambatan teknis 2 sehingga K_m = 5 + 4 - 2 = 7 (cocok di ruang 3D). Rapat status mingguan mencatat 1, 2, dan 2 sehingga K_m = 1 (cukup 2D). Latihan: Tentukan K_m untuk lokakarya perancangan mesin dengan skor 4, 4, dan 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemilihan media rapat; teori pedagogi VR mendalam telah dibahas di Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian produktivitas kerja pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh karyawan mengenakan headset VR untuk rapat pembacaan tabel angka selama dua jam.</p>
  </details>

  <details open>
  <summary><h3>B. Ruang Kelas Virtual dan Aktivitas Belajar Berbasis Proyek</h3></summary>

  <p><em>Memaksimalkan interaksi antar-siswa dibanding ceramah satu arah (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur sesi kelas virtual yang mengutamakan diskusi kelompok kecil dan manipulasi objek bersama. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian kelompok ke meja diskusi dengan audio spasial terpisah</li>
    <li>Penggunaan papan tulis 3D dan model peraga yang bisa diputar bersama</li>
    <li>Sesi refleksi bersama setelah kerja kelompok selesai</li>
    <li>Akses cadangan lewat laptop bagi siswa tanpa headset</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu aktif siswa R_a = (durasi interaksi dan diskusi siswa / total durasi kelas) x 100%, idealnya di atas 50,0% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung durasi ceramah pengajar dan durasi praktik aktif siswa. 2. Hitung R_a. 3. Revisi rencana pelajaran jika waktu pasif mendominasi lebih dari separuh sesi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sesi kelas virtual 60 menit, pengajar menjelaskan 18 menit, diskusi kelompok 30 menit, dan presentasi siswa 12 menit. Total waktu aktif siswa = 42 menit sehingga R_a = (42 / 60) x 100% = 70,0%. Latihan: Berapa menit maksimum ceramah pengajar agar R_a minimal 60,0% dalam sesi 90 menit?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas struktur kelas kolaboratif; desain kurikulum medis dan sains spesifik dibahas di Buku 36.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan mekanisme atenuasi audio jarak jauh dari Bab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun replika ruang kelas dengan kursi berjajar hanya untuk menayangkan salindia datar seperti Zoom.</p>
  </details>

  <details open>
  <summary><h3>C. Kantor Virtual dan Budaya Kerja Hibrida Lintas Kota</h3></summary>

  <p><em>Menjaga rasa kebersamaan tim jarak jauh tanpa kelelahan pengawasan (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun etika kehadiran, zona kerja hening, dan obrolan santai dalam kantor digital. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan zona fokus tenang dan ruang diskusi terbuka</li>
    <li>Indikator status ketersediaan agar rekan tidak mengganggu sembarangan</li>
    <li>Pencegahan mikromanajemen berbasis pantauan posisi avatar</li>
    <li>Jadwal kumpul ringan lintas divisi untuk menjaga kekompakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keterhubungan tim diukur dari rata-rata skor survei kebersamaan (skala 1–5) dibandingkan sebelum adopsi: D_k = skor sesudah - skor sebelum (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kirim survei singkat anonim sebelum kantor virtual dipakai. 2. Jalankan selama 3 bulan. 3. Lakukan survei ulang dengan pertanyaan identik. 4. Hitung D_k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim hibrida beranggotakan 25 orang mencatat skor kebersamaan awal 3,10 dan setelah 3 bulan menggunakan kantor virtual naik menjadi 3,85. Nilai D_k = 0,75 poin (naik 24,19%). Latihan: Jika skor awal 3,40 dan target kenaikan 15,0%, berapa skor sesudah yang ditargetkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada desain ruang kerja maya; hukum ketenagakerjaan di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi opsi praktis bagi perusahaan teknologi dan startup di Indonesia (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengawasi setiap menit pergerakan avatar karyawan sehingga merusak kepercayaan dan memicu stres.</p>
  </details>

  <details open>
  <summary><h3>D. Perancangan Papan Tulis Kolaboratif dan Alat Anotasi 3D</h3></summary>

  <p><em>Memudahkan tim menandai langsung objek saat berdiskusi (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan alat coret, catatan tempel, dan penunjuk laser mudah digunakan lintas perangkat. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan warna penanda berbeda untuk tiap anggota tim</li>
    <li>Fitur simpan hasil coretan ke berkas gambar atau PDF</li>
    <li>Kemampuan undo/redo per pengguna tanpa menghapus kerja orang lain</li>
    <li>Pembersihan cepat setelah sesi selesai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi waktu dokumentasi hasil rapat E_d = ((W_manual - W_ekspor) / W_manual) x 100% dalam satuan menit (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur waktu yang dibutuhkan untuk mengetik ulang catatan papan tulis biasa. 2. Bandingkan dengan waktu ekspor otomatis hasil papan virtual. 3. Hitung E_d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencatat ulang hasil curah gagasan biasanya memakan waktu W_manual = 40 menit. Dengan fitur ekspor otomatis papan virtual, waktu perapian turun menjadi W_ekspor = 10 menit. Nilai E_d = ((40 - 10) / 40) x 100% = 75,0%. Latihan: Berapa menit dihemat per tahun jika tim mengadakan 4 rapat sejenis setiap bulan?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas manfaat fitur kolaborasi; teknik grafika garis 3D di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung alur kerja tinjauan desain pabrik virtual (Bab 12.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menyediakan fitur ekspor catatan sehingga hasil diskusi penting hilang saat sesi ditutup.</p>
  </details>

  <details open>
  <summary><h3>E. Pengukuran Efektivitas Pembelajaran dan Retensi Pengetahuan</h3></summary>

  <p><em>Menilai hasil belajar secara objektif tanpa bias efek kebaruan (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antusiasme sesaat terhadap teknologi baru dari peningkatan kompetensi nyata peserta. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Desain evaluasi pre-test dan post-test yang setara tingkat kesulitannya</li>
    <li>Pengukuran retensi tertunda 2–4 minggu setelah sesi</li>
    <li>Pembandingan hasil dengan kelompok kontrol memakai media konvensional</li>
    <li>Pengendalian efek kebaruan (novelty effect) melalui sesi pengenalan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan relatif skor belajar N_g = (S_post - S_pre) / (100 - S_pre), mengukur proporsi celah belajar yang berhasil ditutup (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Berikan pengenalan kontrol perangkat sebelum tes dimulai. 2. Catat rata-rata S_pre dan S_post (skala 0–100). 3. Hitung N_g. 4. Nilai rendah (di bawah 0,30), sedang (0,30–0,70), atau tinggi (di atas 0,70).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mahasiswa mencatat rata-rata nilai awal S_pre = 50,0 dan nilai akhir S_post = 78,0 setelah proyek kolaborasi virtual. Nilai N_g = (78,0 - 50,0) / (100,0 - 50,0) = 28,0 / 50,0 = 0,56 (kategori sedang). Latihan: Hitung N_g jika S_pre = 40,0 dan S_post = 76,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas metrik evaluasi sederhana; uji statistik inferensial mendalam ada di rumpun Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan evaluasi ROI pelatihan pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan metode belajar efektif semata-mata karena siswa mengatakan sesi terasa seru.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 15: Ekosistem Metaverse di Indonesia: Startup, Kampus, dan Korporasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyoroti lanskap nyata adopsi metaverse di Indonesia meliputi pelaku startup, perguruan tinggi, tantangan infrastruktur, dan peluang sektor lokal.</p>

  <details open>
  <summary><h3>A. Peta Pelaku dan Startup Metaverse di Indonesia</h3></summary>

  <p><em>Mengenal fokus usaha dari ruang virtual korporasi hingga pemberdayaan kreator (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan segmen bisnis utama pengembang ekosistem metaverse di Indonesia berdasarkan layanan yang ditawarkan. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengembang platform ruang pameran dan acara virtual korporasi</li>
    <li>Studio produksi aset 3D, avatar lokal, dan digital twin</li>
    <li>Startup edukasi imersif dan kolaborasi kampus</li>
    <li>Pergeseran fokus dari tren spekulatif ke solusi B2B terukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi segmen usaha P_seg = (jumlah pelaku di segmen / total pelaku terdata) x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan sampel direktori startup lokal ke empat segmen utama. 2. Hitung frekuensi tiap segmen. 3. Hitung P_seg. 4. Identifikasi celah pasar yang masih minim pemain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari sampel 40 studio dan startup lokal terdata, 18 fokus di jasa B2B acara/ruang korporasi, 12 di produksi aset 3D, 6 di edukasi, dan 4 di digital twin industri. Porsi digital twin P_seg = (4 / 40) x 100% = 10,0% (peluang tinggi). Latihan: Hitung persentase gabungan segmen B2B dan produksi aset 3D.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemetaan kategori bisnis lokal secara umum tanpa mengklaim peringkat valuasi tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks pasar nyata bagi evaluasi proyek pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kesehatan industri lokal hanya dari ramai tidaknya pemberitaan media pada satu kuartal.</p>
  </details>

  <details open>
  <summary><h3>B. Tantangan Infrastruktur Jaringan dan Akses Perangkat di Indonesia</h3></summary>

  <p><em>Menyesuaikan desain produk agar menjangkau kota di luar pulau utama (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kesenjangan kecepatan internet dan keterjangkauan headset VR sebagai faktor desain utama. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi latensi jaringan antar-wilayah barat, tengah, dan timur</li>
    <li>Harga headset VR yang masih tinggi bagi konsumen pelajar umum</li>
    <li>Pentingnya dukungan ponsel menengah dan peramban web ringan</li>
    <li>Strategi pengunduhan aset bertahap dan mode grafis rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keterjangkauan perangkat I_k = (harga headset standar / upah rata-rata bulanan lokal), makin tinggi makin berat diadopsi mandiri (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat harga perangkat standar di pasar lokal. 2. Bandingkan dengan tolok ukur penghasilan bulanan target audiens. 3. Hitung rasio I_k. 4. Jika I_k melebihi 1,0, wajib sediakan jalur akses ponsel/PC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika headset mandiri berharga Rp5.600.000 dan tolok ukur upah bulanan kota sasaran Rp3.500.000, maka I_k = 5.600.000 / 3.500.000 = 1,60 (1,6 bulan penghasilan). Latihan: Hitung I_k apabila harga perangkat turun ke Rp2.800.000 pada kota yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan parameter ilustrasi perencanaan produk; data statistik resmi upah mengikuti rilis BPS.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya optimasi ukuran aset glTF (Bab 6.B) dan simpul edge lokal (Bab 8.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang layanan publik di Indonesia yang hanya dapat dibuka oleh headset VR kelas atas berjaringan serat optik.</p>
  </details>

  <details open>
  <summary><h3>C. Inisiatif Kampus, Riset, dan Pengembangan Talenta Digital</h3></summary>

  <p><em>Membangun kesiapan tenaga ahli 3D, jaringan, dan interaksi spasial (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang program laboratorium dan kolaborasi lintas jurusan untuk mencetak talenta metaverse lokal. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolaborasi teknik informatika, desain produk, dan ilmu komunikasi</li>
    <li>Pemanfaatan platform terbuka swakelola (Bab 4.C) untuk riset murah</li>
    <li>Proyek tugas akhir berbasis studi kasus UMKM atau cagar budaya</li>
    <li>Jalur sertifikasi keterampilan produksi aset 3D real-time</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penyerapan proyek terapan R_pt = (jumlah proyek mahasiswa diuji pengguna nyata / total proyek semester) x 100% (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh proyek laboratorium pada satu semester. 2. Tandai yang diuji langsung pada pengguna luar kelas. 3. Hitung R_pt. 4. Dorong target minimal 50,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu laboratorium menghasilkan 16 proyek dunia virtual dalam setahun, dan 10 di antaranya diuji bersama mitra sekolah atau industri. Nilai R_pt = (10 / 16) x 100% = 62,5%. Latihan: Berapa proyek minimal yang harus diuji mitra jika total proyek naik menjadi 24 dengan target 75,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pengelolaan ekosistem talenta; detail silabus perkuliahan di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keberlanjutan ekosistem kreator lokal pada Bab 15.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh karya riset kampus di komputer lokal tanpa pernah diujikan kepada pengguna nyata.</p>
  </details>

  <details open>
  <summary><h3>D. Peluang Sektor Prioritas Lokal: Pariwisata, UMKM, dan Budaya</h3></summary>

  <p><em>Menyesuaikan aplikasi dengan kekuatan ekonomi dan warisan Indonesia (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai sektor lokal yang memperoleh manfaat terbesar dari ruang pamer digital dan visualisasi 3D. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pameran virtual produk UMKM kerajinan dan fesyen daerah</li>
    <li>Pelestarian arsitektur rumah adat, candi, dan tradisi lisan dalam 3D</li>
    <li>Dukungan promosi destinasi wisata unggulan lintas kepulauan</li>
    <li>Kolaborasi antara pemerintah daerah, komunitas kreatif, dan operator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi biaya pameran B_ef = ((B_pameran_fisik - B_pameran_virtual) / B_pameran_fisik) x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan biaya sewa tempat, logistik, dan dekorasi pameran fisik. 2. Bandingkan dengan biaya pembangunan dan hosting ruang virtual. 3. Hitung B_ef. 4. Nilai jangkauan pengunjung dari luar kota.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pameran UMKM fisik memerlukan biaya Rp150.000.000, sedangkan pameran virtual hibrida menghabiskan Rp54.000.000. Efisiensi B_ef = ((150.000.000 - 54.000.000) / 150.000.000) x 100% = 64,0%. Latihan: Jika pengunjung pameran fisik 1.200 dan pameran virtual 3.600, hitung rasio biaya per pengunjung keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Meninjau peluang komersial sektor riil; strategi pemasaran media sosial detail di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep pameran dan pariwisata virtual dari Bab 13.B dan 13.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Meniru mentah-mentah tema kota futuristik asing tanpa mengangkat keunggulan budaya dan produk lokal.</p>
  </details>

  <details open>
  <summary><h3>E. Kepatuhan Regulasi Digital dan Perlindungan Data di Indonesia</h3></summary>

  <p><em>Menyelaraskan proyek metaverse lokal dengan kewajiban perlindungan data pribadi (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan kepatuhan dasar pengumpulan data akun, suara, dan perilaku pengguna di ruang virtual. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip persetujuan sadar sebelum merekam suara atau gerak pengguna</li>
    <li>Minimasi pengumpulan data sensitif yang tidak diperlukan aplikasi</li>
    <li>Kewajiban kejelasan lokasi penyimpanan dan masa retensi data</li>
    <li>Prosedur penanganan permintaan penghapusan akun pengguna</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase kelengkapan kepatuhan data K_pdp = (butir wajib terpenuhi / total butir pemeriksaan) x 100% (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun daftar periksa 10 butir dasar privasi (persetujuan, tujuan, retensi, enkripsi, hak hapus, dan lain-lain). 2. Periksa kondisi aktual sistem. 3. Hitung K_pdp dan lengkapi butir yang kosong sebelum peluncuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit awal sebuah aplikasi komunitas lokal memenuhi 7 dari 10 butir wajib privasi. Nilai K_pdp = 70,0%. Tim wajib melengkapi 3 butir tersisa (kebijakan retensi, fitur hapus akun mandiri, dan notifikasi perekaman suara) sebelum rilis publik. Latihan: Berapa butir wajib minimal agar K_pdp mencapai 90,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan nasihat hukum formal; analisis pasal UU spesifik wajib dikonsultasikan kepada konsultan hukum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke pembahasan keamanan dan privasi biometrik pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Meluncurkan ruang virtual dengan perekaman suara otomatis tanpa memberi tahu atau meminta izin peserta.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 16: Keamanan, Privasi Data Biometrik, dan Moderasi Ruang Virtual</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah risiko data pelacakan mata, wajah, dan suara dalam ekosistem imersif serta merancang sistem moderasi yang adil dan responsif.</p>

  <details open>
  <summary><h3>A. Karakter Sensitif Data Biometrik Spasial dan Pelacakan Tubuh</h3></summary>

  <p><em>Mengapa gerak kepala, mata, dan suara lebih sensitif dari riwayat klik (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kategori data pelacakan XR yang dapat mengungkap identitas, emosi, dan kondisi fisik pengguna. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data pelacakan mata (eye tracking) dan pola perhatian visual</li>
    <li>Pola gerak kepala dan gaya berjalan sebagai penanda identitas unik</li>
    <li>Rekaman suara asli dan risiko pemalsuan suara (deepfake audio)</li>
    <li>Prinsip pemrosesan lokal di perangkat (on-device) bila memungkinkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks eksposur data sensitif I_ex = (jumlah jenis data biometrik dikirim ke awan / total jenis data sensor aktif) x 100% (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh data sensor aktif (suara, tangan, mata, wajah, lokasi). 2. Pisahkan mana yang diproses lokal vs dikirim ke peladen. 3. Hitung I_ex. 4. Usahakan menekan I_ex serendah mungkin melalui anonimisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Headset mengaktifkan 5 jenis sensor: posisi kepala, tangan, suara, mata, dan ekspresi wajah. Jika hanya 2 (posisi kepala dan tangan terenkripsi) yang keluar ke awan, nilai I_ex = (2 / 5) x 100% = 40,0%. Latihan: Berapa nilai I_ex jika semua 5 sensor dikirim mentah tanpa pemrosesan lokal?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas prinsip perlindungan data; detail kriptografi enkripsi ujung-ke-ujung ada di bidang Keamanan Siber.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kepatuhan regulasi umum dari Bab 15.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim data pelacakan mata mentah ke server iklan tanpa persetujuan eksplisit pengguna.</p>
  </details>

  <details open>
  <summary><h3>B. Ancaman Keamanan Khas Ruang Virtual: Spoofing dan Pencurian Aset</h3></summary>

  <p><em>Melindungi pengguna dari peniruan avatar dan tautan berbahaya (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali modus penipuan umum di dunia virtual serta merancang pencegahan praktis bagi pengguna dan pengelola. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peniruan tampilan dan suara moderator resmi (avatar spoofing)</li>
    <li>Tautan phising yang disematkan pada papan informasi ruang publik</li>
    <li>Unggahan aset berbahaya yang membebani memori klien (crasher avatar)</li>
    <li>Verifikasi lencana resmi untuk akun penyelenggara dan dukungan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio insiden serangan berhasil R_ser = (jumlah laporan berhasil menipu / total upaya dilaporkan) x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh laporan upaya penipuan atau crasher dalam sebulan. 2. Identifikasi berapa yang berdampak merugikan akun pengguna. 3. Hitung R_ser. 4. Evaluasi penurunan setelah verifikasi lencana aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 50 laporan upaya peniruan moderator, 6 pengguna sempat menyerahkan kode masuk (R_ser = 12,0%). Setelah peringatan lencana resmi dipasang, hanya 1 dari 40 upaya berhasil (R_ser = 2,5%). Latihan: Hitung persentase penurunan relatif nilai R_ser tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teknik eksploitasi ofensif perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan akun identitas lintas dunia pada Bab 5.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna bebas memakai nama tampilan identik dengan staf resmi tanpa tanda verifikasi.</p>
  </details>

  <details open>
  <summary><h3>C. Arsitektur Moderasi Hibrida: Otomatisasi dan Tinjauan Manusia</h3></summary>

  <p><em>Menangani pelanggaran suara dan perilaku dalam skala ribuan sesi (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang alur moderasi yang memadukan penyaringan otomatis cepat dengan penilaian konteks oleh moderator manusia. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantangan moderasi suara real-time dibandingkan teks statis</li>
    <li>Penyaringan awal otomatis untuk kata kasar dan spam suara</li>
    <li>Eskalasi kasus bernuansa budaya atau konteks humor ke tim manusia</li>
    <li>Perlindungan kesehatan mental bagi tim moderator yang meninjau bukti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat akurasi penyaringan awal presisi P = TP / (TP + FP), dengan TP pelanggaran benar dan FP salah tuduh (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sampel 100 bendera pelanggaran otomatis. 2. Periksa ulang oleh moderator manusia untuk memisahkan TP dan FP. 3. Hitung P. 4. Atur ulang ambang sensitivitas jika FP terlalu tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem otomatis menandai 100 kejadian suara. Setelah ditinjau manusia, 84 benar melanggar (TP = 84) dan 16 salah tuduh (FP = 16). Presisi P = 84 / (84 + 16) = 0,84 (84,0%). Latihan: Jika sistem baru menghasilkan TP = 92 dan FP = 8, berapa nilai presisi P?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada desain operasi moderasi; algoritma pemrosesan bahasa alami mendalam ada di rumpun AI.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang standar acara publik dan etika komunitas Bab 13.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyerahkan sanksi pemblokiran permanen akun sepenuhnya kepada deteksi otomatis tanpa hak banding manusia.</p>
  </details>

  <details open>
  <summary><h3>D. Perlindungan Pengguna Anak dan Verifikasi Usia yang Bijak</h3></summary>

  <p><em>Menciptakan ruang aman bagi pengguna remaja tanpa mengumpulkan KTP berlebihan (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeimbangkan keselamatan anak di ruang sosial virtual dengan prinsip minimasi data identitas. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan zona bermain anak dari ruang dewasa secara tegas</li>
    <li>Pembatasan komunikasi suara dengan orang asing secara bawaan</li>
    <li>Penerapan mekanisme verifikasi usia berbasis estimasi atau izin orang tua</li>
    <li>Dasbor kontrol orang tua untuk memantau durasi dan daftar teman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat kepatuhan zona usia K_u = (jumlah ruang berlabel usia sesuai / total ruang publik aktif) x 100% (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa sampel acak ruang publik yang baru diterbitkan. 2. Pastikan tiap ruang memiliki label rating usia dan fitur pengaman suara sesuai. 3. Hitung K_u. 4. Tunda tayang bagi ruang yang belum berlabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan terhadap 120 ruang publik menunjukkan 108 sudah berlabel usia dan terverifikasi aturan interaksinya. Nilai K_u = (108 / 120) x 100% = 90,0%. Latihan: Berapa ruang sisa yang perlu diaudit agar K_u mencapai minimal 97,5%?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan keselamatan produk; ketentuan hukum perlindungan anak mengikuti regulasi setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan prinsip privasi pada Bab 15.E dan etika Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengguna anak dan dewasa tak dikenal bergabung tanpa batas dalam ruang suara terbuka.</p>
  </details>

  <details open>
  <summary><h3>E. Transparansi Kebijakan, Audit Log, dan Hak Banding Pengguna</h3></summary>

  <p><em>Membangun kepercayaan komunitas melalui aturan yang jelas dan konsisten (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur pencatatan pelanggaran, waktu respons banding, dan laporan transparansi berkala. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kejelasan alasan sanksi dan durasi pembatasan akun</li>
    <li>Jendela waktu banding yang wajar dan mudah diakses</li>
    <li>Pencatatan log tindakan moderator untuk mencegah penyalahgunaan wewenang</li>
    <li>Laporan statistik moderasi berkala bagi publik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu rata-rata penyelesaian banding MTTR_b = (jumlah jam penanganan seluruh tiket banding / jumlah tiket selesai) dalam jam kerja (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat stempel waktu saat pengguna mengajukan banding hingga keputusan akhir dikirim. 2. Hitung rata-rata MTTR_b. 3. Pastikan berada di bawah target SLA 48 jam kerja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama satu bulan, 20 tiket banding diselesaikan dengan total waktu 720 jam kerja. Nilai MTTR_b = 720 / 20 = 36,0 jam kerja (memenuhi SLA 48 jam). Latihan: Jika jumlah tiket naik menjadi 30 dengan total waktu 1.620 jam, berapa jam kelebihan di atas SLA?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas tata kelola komunitas; aspek litigasi pengadilan berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum masuk ke dampak etika dan keberlanjutan di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menangguhkan akun pengguna secara tiba-tiba tanpa penjelasan aturan mana yang dilanggar.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 17: Etika, Kesehatan Digital, dan Keberlanjutan Energi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dampak jangka panjang penggunaan ruang imersif terhadap kesehatan fisik-mental, keadilan akses, dan tanggung jawab lingkungan.</p>

  <details open>
  <summary><h3>A. Pencegahan Kelelahan Digital dan Kecanduan Ruang Maya</h3></summary>

  <p><em>Menjaga keseimbangan sehat antara aktivitas virtual dan kehidupan fisik (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun fitur pengingat waktu layar sehat agar pengguna tetap bugar dan tidak terisolasi dari dunia nyata. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengingat istirahat otomatis setiap 30–45 menit pemakaian</li>
    <li>Batas kesehatan mata dan jeda tidur sebelum menggunakan headset</li>
    <li>Pencegahan desain manipulatif yang memaksa login harian berlebih</li>
    <li>Indikator kebugaran dan hidrasi dalam sesi panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sesi sehat R_ss = (jumlah sesi berdurasi di bawah 60 menit / total sesi selesai) x 100% (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan log durasi sesi pengguna. 2. Hitung proporsi sesi yang berakhir dalam batas sehat di bawah 60 menit. 3. Evaluasi efektivitas pengingat jeda terhadap pergeseran R_ss.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari 5.000 sesi mingguan, 3.800 sesi berdurasi di bawah 60 menit. Nilai R_ss = (3.800 / 5.000) x 100% = 76,0%. Latihan: Setelah pengingat istirahat aktif, 4.150 dari 5.000 sesi berakhir di bawah 60 menit. Berapa persen kenaikan R_ss?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas etika desain aplikasi; aspek fisiologis mata dan cybersickness telah dibahas rinci di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pedoman durasi rapat virtual yang disarankan pada Bab 14.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan produk semata dari memaksimalkan durasi duduk tanpa henti hingga merugikan kesehatan pengguna.</p>
  </details>

  <details open>
  <summary><h3>B. Keadilan Akses dan Pencegahan Kesenjangan Digital Baru</h3></summary>

  <p><em>Memastikan metaverse tidak hanya melayani kelompok bermodal besar (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi hambatan ekonomi dan disabilitas yang dapat memisahkan masyarakat dari peluang baru ruang virtual. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dukungan perangkat murah dan mode web ringan lintas platform</li>
    <li>Fitur aksesibilitas teks takarir langsung (live caption) untuk teman tuli</li>
    <li>Kompatibilitas pembaca layar dan kontras warna bagi penyandang gangguan penglihatan</li>
    <li>Opsi navigasi tanpa pengontrol dua tangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor inklusivitas akses S_inc = (jumlah fitur aksesibilitas aktif / 8 fitur standar prioritas) x 100% (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan 8 fitur dasar (mode 2D, takarir suara, kontras tinggi, tombol besar, mode duduk, satu tangan, bantuan audio, dan teks ukuran bebas). 2. Audit status penerapan. 3. Hitung S_inc.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah platform pendidikan virtual menerapkan 6 dari 8 fitur prioritas (belum memiliki takarir suara otomatis dan mode satu tangan). Skor S_inc = (6 / 8) x 100% = 75,0%. Latihan: Berapa skor S_inc jika 1 fitur tambahan selesai diterapkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesetaraan akses digital; rekayasa perangkat bantu medis khusus di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat argumen perangkat terjangkau di Indonesia pada Bab 15.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan ruang publik bersifat terbuka bagi semua orang padahal hanya bisa diakses headset mahal.</p>
  </details>

  <details open>
  <summary><h3>C. Dampak Lingkungan Komputasi dan Perangkat Keras</h3></summary>

  <p><em>Menghitung jejak karbon dari pusat data dan daur ulang perangkat (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai konsekuensi lingkungan dari pertumbuhan penggunaan GPU awan dan siklus ganti headset yang cepat. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsumsi listrik produksi aset 3D, penyimpanan, dan rendering waktu nyata</li>
    <li>Faktor emisi listrik jaringan lokal (kg CO2 per kWh)</li>
    <li>Umur pakai perangkat keras dan program perpanjangan usia baterai</li>
    <li>Tanggung jawab pengembang untuk mengoptimalkan kode agar hemat daya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi emisi karbon bulanan C_bln = E_total_kWh x faktor emisi (kg CO2/kWh) (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total kWh konsumsi layanan sebulan (Bab 8.E). 2. Kalikan dengan faktor emisi rata-rata wilayah (misal 0,70 kg CO2/kWh untuk jaringan dominan bahan bakar fosil). 3. Bandingkan pengurangan setelah optimasi energi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Platform mengonsumsi E_total = 12.000 kWh per bulan dengan faktor emisi 0,70 kg CO2/kWh. Emisi C_bln = 12.000 x 0,70 = 8.400 kg CO2 (8,4 ton CO2/bulan). Jika beralih ke penyedia energi bersih berfaktor 0,25 kg CO2/kWh, emisi turun ke 3.000 kg CO2. Latihan: Berapa ton CO2 yang dihemat selama satu tahun?</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan faktor emisi ilustrasi perencanaan; audit karbon resmi mengacu standar pelaporan industri.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan perhitungan efisiensi daya fasilitas pada Bab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan limbah elektronik headset dan baterai bekas saat merancang program pengadaan massal.</p>
  </details>

  <details open>
  <summary><h3>D. Etika Manipulasi Perilaku dan Iklan Spasial Tersembunyi</h3></summary>

  <p><em>Menjaga ruang virtual dari iklan yang memanfaatkan perhatian bawah sadar (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas etis penggunaan data interaksi spasial untuk penempatan iklan atau dorongan keputusan belanja. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan jelas antara elemen dunia asli dan konten sponsor berbayar</li>
    <li>Larangan memanfaatkan pelacakan emosi atau tatapan mata untuk iklan impulsif</li>
    <li>Transparansi alasan mengapa suatu produk direkomendasikan</li>
    <li>Opsi mematikan iklan terpersonalisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio ruang bebas iklan R_bi = (luas area visual tanpa pesan sponsor / total area pandang utama) x 100% (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur proporsi papan reklame dan spanduk pada koridor utama ruang virtual. 2. Hitung R_bi. 3. Pastikan ruang publik edukasi tetap mempertahankan R_bi di atas 85,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam aula belajar virtual, elemen spanduk sponsor menempati 12% dari bidang pandang utama pengguna. Maka R_bi = 100% - 12% = 88,0% (memenuhi batas etis). Latihan: Jika jumlah spanduk ditambah sehingga menutupi 24% bidang pandang, berapa nilai R_bi baru?</p>

  <h4>Batas Cakupan</h4>
  <p>Meninjau etika desain ruang; aturan periklanan konsumen mengikuti regulasi perdagangan setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan perlindungan data biometrik (Bab 16.A) dengan model monetisasi (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup pemandangan ruang belajar dengan papan iklan mengambang di setiap sudut pandang pengguna.</p>
  </details>

  <details open>
  <summary><h3>E. Transparansi Dampak Sosial dan Tanggung Jawab Penyelenggara</h3></summary>

  <p><em>Menilai manfaat bersih ekosistem bagi komunitas lokal (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pelaporan keseimbangan antara nilai ekonomi, keamanan pengguna, dan kesehatan ekosistem. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran keluhan keselamatan dibandingkan pertumbuhan pengguna</li>
    <li>Komitmen perbaikan aksesibilitas dan efisiensi energi tahunan</li>
    <li>Keterlibatan perwakilan komunitas dalam perumusan kebijakan baru</li>
    <li>Akuntabilitas manajemen jika terjadi kebocoran data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks keseimbangan dampak sosial I_ds = (skor kepuasan + skor keamanan + skor aksesibilitas) / 3 pada skala 1–5 (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan survei tahunan independen kepada perwakilan komunitas. 2. Hitung rata-rata tiga dimensi utama. 3. Terbitkan hasil beserta rencana perbaikan untuk nilai di bawah 3,8.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei tahunan menghasilkan kepuasan 4,10, keamanan 3,90, dan aksesibilitas 3,40. Nilai I_ds = (4,10 + 3,90 + 3,40) / 3 = 11,40 / 3 = 3,80. Dimensi aksesibilitas menjadi prioritas perbaikan tahun depan. Latihan: Berapa skor aksesibilitas yang diperlukan agar I_ds mencapai 4,00 jika dua skor lain tetap?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi tanggung jawab tingkat platform; audit CSR keuangan formal di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penyeimbang keputusan komersial pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memublikasikan jumlah unduhan tinggi sambil menyembunyikan statistik laporan gangguan dan keluhan pengguna.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 18: Tata Kelola, Evaluasi Realitas vs Hype, dan Studi Kelayakan Bisnis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali pemimpin organisasi dengan perangkat analisis dingin untuk menilai apakah sebuah proyek metaverse benar-benar layak didanai.</p>

  <details open>
  <summary><h3>A. Memisahkan Nilai Nyata dari Siklus Hype Metaverse</h3></summary>

  <p><em>Mengapa banyak proyek gagal bukan karena teknologi, melainkan salah masalah (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tanda proyek sekadar mengikuti tren dibandingkan proyek yang memecahkan masalah terukur. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri proyek tren: tidak ada metrik keberhasilan selain berita peluncuran</li>
    <li>Ciri proyek sehat: ada penghematan biaya, waktu, atau peningkatan jangkauan jelas</li>
    <li>Belajar dari kebangkitan dan pendinginan investasi global</li>
    <li>Fokus pada masalah nyata yang tidak bisa diselesaikan oleh web 2D biasa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan masalah S_m = jumlah kriteria nyata terpenuhi (masalah terukur, audiens siap, anggaran berkelanjutan, alternatif 2D tidak cukup) dari skala 0 sampai 4 (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji ide proyek terhadap 4 pertanyaan kritis sebelum menulis kode. 2. Hitung S_m. 3. Hanya lanjutkan ke tahap prototipe bila S_m bernilai minimal 3 dari 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah gagasan membangun bank virtual 3D hanya untuk membaca saldo memenuhi 1 dari 4 kriteria (anggaran ada, namun 2D jauh lebih cepat). Nilai S_m = 1 (rekomendasi: batal). Sementara simulasi pabrik baru memenuhi 4 dari 4 kriteria (rekomendasi: lanjut). Latihan: Nilai S_m proyek pameran UMKM lintas pulau jika 3 kriteria terpenuhi dan jelaskan langkah selanjutnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Meninjau evaluasi strategis proyek; tidak membahas prediksi harga saham perusahaan teknologi.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum prinsip kritis dari Bab 1.E untuk pengambilan keputusan investasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan ratusan juta rupiah membuat kantor virtual kosong hanya karena pesaing baru merilis siaran pers.</p>
  </details>

  <details open>
  <summary><h3>B. Menghitung Total Biaya Kepemilikan (TCO) Proyek Metaverse</h3></summary>

  <p><em>Mengungkap biaya tersembunyi di luar pengembangan awal (Tao et al., 2019)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rincian biaya tiga tahun mencakup pengembangan, perangkat keras, jaringan awan, dan pembaruan konten. (Tao et al., 2019)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya modal awal (CapEx): perangkat headset, pemindaian 3D, pembangunan awal</li>
    <li>Biaya operasional (OpEx): sewa awan, lisensi, dukungan teknis, moderasi</li>
    <li>Biaya penyegaran konten agar pengguna mau kembali</li>
    <li>Dana cadangan risiko sebesar 15% untuk perubahan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TCO tiga tahun = CapEx awal + 3 x (OpEx tahunan + biaya pembaruan konten tahunan) + cadangan risiko (Tao et al., 2019).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan semua biaya satu kali dan biaya tahunan. 2. Kalikan biaya tahunan dengan 3 tahun. 3. Tambahkan cadangan 15% dari total dasar. 4. Bandingkan terhadap manfaat finansial tiga tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek memiliki CapEx Rp200.000.000, OpEx tahunan Rp80.000.000, dan pembaruan konten Rp40.000.000/tahun. Subtotal dasar 3 tahun = 200.000.000 + 3 x 120.000.000 = Rp560.000.000. Ditambah cadangan 15% (Rp84.000.000), TCO = Rp644.000.000. Latihan: Hitung TCO 3 tahun jika OpEx tahunan ditekan menjadi Rp60.000.000 dengan komponen lain tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas struktur anggaran proyek; perhitungan pajak korporat mengikuti aturan akuntansi setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan biaya sewa awan Bab 8.D dan platform Bab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengajukan anggaran proyek hanya berdasarkan harga pembuatan awal tanpa memasukkan biaya pemeliharaan tahun ke-2 dan ke-3.</p>
  </details>

  <details open>
  <summary><h3>C. Menghitung ROI dan Periode Balik Modal (Payback Period)</h3></summary>

  <p><em>Mengukur pengembalian nyata proyek terhadap investasi total (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi kelayakan finansial menggunakan metrik ROI dan lama waktu balik modal sebelum ekspansi skala penuh. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi manfaat langsung: penghematan perjalanan, energi, dan bahan</li>
    <li>Identifikasi manfaat pendapatan baru: tiket, lisensi, atau efisiensi penjualan</li>
    <li>Perhitungan ROI persentase dan periode balik modal dalam bulan</li>
    <li>Analisis skenario pesimistis, dasar, dan optimistis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ROI = ((Total Manfaat - Total Biaya) / Total Biaya) x 100%, sedangkan Payback Period (bulan) = CapEx Awal / (Manfaat Bersih Tahunan / 12) (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi total biaya dan total manfaat terverifikasi selama 2 atau 3 tahun. 2. Hitung ROI. 3. Hitung berapa bulan dibutuhkan untuk menutup biaya awal. 4. Uji sensitivitas bila manfaat turun 20%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek digital twin berbiaya total Rp500.000.000 dalam 2 tahun dan menghasilkan penghematan energi plus perjalanan sebesar Rp700.000.000 (bersih Rp350.000.000/tahun). ROI = ((700 - 500) / 500) x 100% = 40,0%. Jika CapEx awal Rp280.000.000, Payback = 280 / (350 / 12) = 9,6 bulan. Latihan: Hitung ROI jika total manfaat turun menjadi Rp575.000.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi bisnis praktis; perhitungan DCF tingkat lanjut ada di rumpun Manajemen Keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar keputusan ekspansi pasca uji coba terbatas pada Subbab 18.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka penghematan tak terukur tanpa bukti dasar yang dapat diverifikasi oleh bagian keuangan.</p>
  </details>

  <details open>
  <summary><h3>D. Pelaksanaan Proyek Percontohan (Pilot) Terukur 90 Hari</h3></summary>

  <p><em>Membuktikan asumsi teknis dan minat pengguna dengan risiko terkendali (Grieves & Vickers, 2017)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jadwal pilot singkat untuk menguji kesiapan tim, kualitas jaringan, dan reaksi nyata pengguna. (Grieves & Vickers, 2017)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Minggu 1–3: perumusan sasaran spesifik dan penyiapan ruang inti minimal</li>
    <li>Minggu 4–8: uji lapangan terbatas bersama 20–50 pengguna sasaran</li>
    <li>Minggu 9–12: evaluasi data retensi, keluhan teknis, dan hitung ulang ROI</li>
    <li>Kriteria keputusan tegas: lanjut skala penuh, revisi, atau hentikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks pencapaian KPI pilot I_kpi = (jumlah KPI tercapai sesuai target / total KPI ditetapkan) x 100% (Grieves & Vickers, 2017).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan 4 KPI terukur sebelum pilot dimulai (misal retensi, latensi, penghematan, kepuasan). 2. Ukur aktual di hari ke-90. 3. Hitung I_kpi. 4. Teruskan ke skala penuh hanya bila I_kpi minimal 75,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pilot kolaborasi pabrik menetapkan 4 KPI: latensi di bawah 100 ms (tercapai), retensi mingguan di atas 60% (tercapai), kepuasan di atas 4,0 (tercapai), dan pengurangan biaya 15% (baru 11%, gagal). Maka I_kpi = (3 / 4) x 100% = 75,0% (lanjut bersyarat dengan perbaikan efisiensi). Latihan: Berapa nilai I_kpi jika dari 5 KPI, 3 tercapai?</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada manajemen eksekusi proyek metaverse; metodologi agile umum di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Meminimalkan risiko kerugian modal yang dihitung pada Subbab 18.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menandatangani kontrak perangkat keras ratusan unit tanpa pernah melakukan pilot 90 hari.</p>
  </details>

  <details open>
  <summary><h3>E. Struktur Tata Kelola Lintas Fungsi dan Peran Tim</h3></summary>

  <p><em>Menghindari tumpang tindih tanggung jawab antara TI, operasional, dan hukum (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan peran yang jelas agar ruang virtual tetap aman, terawat, dan relevan sesudah peluncuran. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilik produk (product owner) untuk mengawal nilai bisnis</li>
    <li>Tim rekayasa 3D/jaringan dan pengelola keamanan informasi</li>
    <li>Tim moderasi komunitas dan kepatuhan privasi data</li>
    <li>Jadwal tinjauan tata kelola triwulanan oleh pimpinan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kelengkapan peran R_p = (jumlah peran kunci memiliki penanggung jawab tertulis / total peran kunci wajib) x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun daftar 6 peran inti operasional (pemilik produk, teknis 3D, infrastruktur, keamanan, moderasi, privasi). 2. Verifikasi nama penanggung jawab masing-masing. 3. Hitung R_p sebelum operasi resmi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Organisasi baru menunjuk 4 dari 6 peran inti (belum menetapkan moderator dan penanggung jawab privasi). Nilai R_p = (4 / 6) x 100% = 66,67%. Latihan: Tentukan risiko operasional terbesar jika layanan diluncurkan sebelum dua peran tersisa terisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan tata kelola organisasi praktis; struktur HRD umum di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keberlanjutan operasi pasca-pilot (Subbab 18.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat ruang virtual dikelola oleh satu tim magang tanpa penanggung jawab keamanan dan privasi tetap.</p>
  </details>

  <details open>
  <summary><h3>F. Manajemen Risiko Kegagalan dan Rencana Keluar (Exit Strategy)</h3></summary>

  <p><em>Melindungi data dan aset organisasi bila vendor platform tutup (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur pencadangan berkala dan jalur migrasi agar organisasi tidak terjebak pada platform yang mati. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban klausul ekspor aset dalam format terbuka (glTF/USD)</li>
    <li>Salinan cadangan berkala data pengguna dan riwayat operasi di penyimpanan sendiri</li>
    <li>Rencana komunikasi transisi bagi komunitas bila ruang ditutup</li>
    <li>Pengujian pemulihan dari cadangan setidaknya sekali setahun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor kesiapan keluar K_ex = (jumlah syarat portabilitas terpenuhi / 5 syarat inti) x 100% (Dionisio et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kontrak vendor terhadap 5 syarat: ekspor 3D terbuka, ekspor data pengguna, pemberitahuan penutupan minimal 90 hari, penghapusan data aman, dan salinan lokal tersedia. 2. Hitung K_ex.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kontrak vendor memenuhi 3 dari 5 syarat inti (tanpa jaminan ekspor format terbuka dan tanpa pemberitahuan 90 hari). Nilai K_ex = (3 / 5) x 100% = 60,0%. Latihan: Berapa nilai K_ex jika 1 syarat tambahan berhasil dinegosiasikan?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas mitigasi risiko vendor; penyusunan pasal hukum final ditangani tim legal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis ketergantungan vendor dari Bab 4.B dan standar terbuka Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan seluruh aset dan histori bisnis eksklusif di peladen vendor tanpa satu pun salinan format terbuka.</p>
  </details>

</details>

<details open>
<summary><h2>Bab 19: Peta Jalan Masa Depan, Standar Terbuka, dan Daftar Pustaka</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum arah perkembangan realistis metaverse lima tahun ke depan serta menyajikan daftar lengkap tujuh pustaka primer terverifikasi yang menopang seluruh buku.</p>

  <details open>
  <summary><h3>A. Konvergensi AI Generatif dan Ruang Virtual 3D</h3></summary>

  <p><em>Mempercepat pembuatan aset, NPC cerdas, dan terjemahan bahasa waktu nyata (Lee et al., 2021)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana kecerdasan buatan menurunkan biaya pembuatan dunia digital dan memperkaya interaksi lintas bahasa. (Lee et al., 2021)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penciptaan cepat tekstur dan bentuk objek awal dari deskripsi teks</li>
    <li>Karakter asisten virtual untuk memandu pengunjung museum atau pabrik</li>
    <li>Terjemahan suara waktu nyata antar-peserta beda negara</li>
    <li>Kebutuhan validasi hak cipta dan pemeriksaan kualitas atas keluaran AI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio percepatan produksi aset P_a = waktu pembuatan manual / waktu pembuatan berbantuan AI dalam satuan jam (Lee et al., 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat rata-rata waktu pembuatan aset standar secara manual. 2. Bandingkan dengan waktu pembuatan draf awal berbantuan AI ditambah perapian manual. 3. Hitung faktor percepatan P_a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membuat 10 properti meja dan kursi secara manual membutuhkan 40 jam. Dengan bantuan AI untuk draf awal lalu dirapikan manusia, total waktu menjadi 16 jam. Faktor percepatan P_a = 40 / 16 = 2,50 kali lebih cepat. Latihan: Berapa jam waktu yang dihemat untuk produksi 50 properti serupa?</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas dampak sistemik AI pada pembuatan ruang virtual; arsitektur model difusi/LLM berada di rumpun AI.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab masalah tingginya biaya pembuatan konten pada Bab 6.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan aset mentah keluaran AI langsung ke ruang produksi tanpa memeriksa jumlah poligon dan lisensi.</p>
  </details>

  <details open>
  <summary><h3>B. Menuju Perangkat Ringan, Kacamata Pintar, dan Antarmuka Alami</h3></summary>

  <p><em>Mengurangi hambatan fisik menuju adopsi harian masyarakat luas (Mystakidis, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai evolusi ergonomi perangkat keras menuju kacamata ringan berdaya baterai tahan lama. (Mystakidis, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan bobot perangkat dari headset tebal menuju kacamata tipis</li>
    <li>Transisi dari pengontrol genggam ke pelacakan tangan dan perintah suara alami</li>
    <li>Integrasi mulus dengan lingkungan nyata melalui mode tembus pandang</li>
    <li>Tantangan termal dan kapasitas baterai di bingkai kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks peningkatan kenyamanan bobot W_inc = ((W_lama - W_baru) / W_lama) x 100% dalam satuan gram (Mystakidis, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat bobot perangkat generasi lama W_lama dan generasi baru W_baru. 2. Hitung persentase penurunan bobot. 3. Korelasikan dengan kenaikan durasi nyaman pemakaian harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Headset generasi lama berbobot W_lama = 520 gram. Perangkat baru yang lebih ringkas berbobot W_baru = 312 gram. Penurunan bobot W_inc = ((520 - 312) / 520) x 100% = 40,0%. Latihan: Berapa bobot maksimum perangkat generasi berikutnya jika menargetkan penurunan tambahan 25,0% dari 312 gram?</p>

  <h4>Batas Cakupan</h4>
  <p>Meninjau tren arah produk jangka panjang; rekayasa optik lensa dibahas rinci di Buku 33.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab kendala aksesibilitas dan kelelahan fisik pada Bab 17.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang layanan jangka panjang hanya dengan asumsi pengguna selalu mau memakai headset berat berjam-jam.</p>
  </details>

  <details open>
  <summary><h3>C. Konsolidasi Standar Terbuka dan Kolaborasi Industri</h3></summary>

  <p><em>Langkah realistis membangun jembatan interoperabilitas bertahap (Ball, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas peran forum standar bersama dalam menyatukan format aset, runtime, dan protokol identitas. (Ball, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemajuan adopsi glTF, USD, VRM, dan OpenXR oleh banyak vendor</li>
    <li>Tantangan menyepakati standar moderasi dan keamanan lintas batas</li>
    <li>Peluang bisnis bagi penyedia jembatan konversi antar-ekosistem</li>
    <li>Peran organisasi publik dan kampus mendorong spesifikasi terbuka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase adopsi standar S_ad = (jumlah vendor utama mendukung standar / total vendor utama disurvei) x 100% (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan daftar 10 penyedia platform utama yang relevan bagi bisnis Anda. 2. Periksa dukungan resmi untuk format standar tertentu. 3. Hitung S_ad. 4. Prioritaskan format dengan S_ad minimal 70,0%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei terhadap 10 mesin dan platform menemukan 8 telah mendukung ekspor-impor glTF secara bawaan (S_ad = 80,0%) dan 5 mendukung format khusus tertentu (S_ad = 50,0%). Maka glTF lebih aman sebagai arsip utama. Latihan: Berapa dukungan minimal yang dibutuhkan agar suatu standar mencapai S_ad 75,0% dari 12 vendor?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arah adopsi standar industri; detail spesifikasi konsorsium di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup tema interoperabilitas yang dimulai sejak Bab 1.B dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci seluruh aset organisasi pada satu format tertutup baru yang baru didukung satu startup kecil.</p>
  </details>

  <details open>
  <summary><h3>D. Peta Jalan Pembelajaran dan Eksekusi Pembaca 12 Bulan</h3></summary>

  <p><em>Langkah praktis bagi mahasiswa, praktisi, dan pengambil keputusan (Park & Kim, 2022)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tahapan belajar dan berkarya dari pemahaman konsep hingga peluncuran pilot nyata. (Park & Kim, 2022)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuartal 1: fondasi konsep, uji platform sosial VR, dan optimasi aset glTF/VRM</li>
    <li>Kuartal 2: eksperimen sinkronisasi jaringan dan purwarupa ruang kolaborasi</li>
    <li>Kuartal 3: integrasi aliran telemetri dasar menuju visualisasi digital twin</li>
    <li>Kuartal 4: penyusunan pilot 90 hari, kepatuhan privasi, dan evaluasi ROI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penyelesaian tonggak belajar P_t = (jumlah tonggak tercapai / 12 tonggak bulanan) x 100% (Park & Kim, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu hasil konkret setiap bulan selama 12 bulan. 2. Evaluasi kemajuan di akhir tiap kuartal. 3. Hitung P_t dan sesuaikan beban waktu jika tertinggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 6 bulan berjalan, seorang praktisi telah menuntaskan 5 tonggak bulanan (kuartal 1 penuh dan 2 tonggak kuartal 2). Nilai P_t = (5 / 12) x 100% = 41,67% dibanding target 50,0%. Latihan: Berapa tonggak per bulan yang harus dikejar pada sisa 6 bulan untuk tetap mencapai 100,0%?</p>

  <h4>Batas Cakupan</h4>
  <p>Menyediakan rencana tindak lanjut mandiri lintas peran; rincian teknis WebXR dilanjutkan ke Buku 35.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh rangkaian Bab 1 sampai Bab 18 menjadi langkah nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke integrasi digital twin industri tanpa memahami dasar optimasi aset dan batasan jaringan.</p>
  </details>

  <details open>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>

  <p><em>Tujuh rujukan ilmiah dan industri utama yang mendasari seluruh isi buku (Dionisio et al., 2013)</em></p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghimpun seluruh rujukan primer yang disitasi sepanjang Bab 1 sampai Bab 19 beserta identitas DOI atau ISBN resmi. (Dionisio et al., 2013)</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Dionisio, J. D. N., Burns III, W. G., & Gilbert, R. (2013). 3D Virtual Worlds and the Metaverse: Current Status and Future Possibilities. ACM Computing Surveys, 45(3), Article 34, 38 halaman. DOI: 10.1145/2480741.2480751.</li>
    <li>2. Grieves, M., & Vickers, J. (2017). Digital Twin: Mitigating Unpredictable, Undesirable Emergent Behavior in Complex Systems. Dalam Transdisciplinary Perspectives on Complex Systems, Springer, Cham, hlm. 85–113. DOI: 10.1007/978-3-319-38756-7_4.</li>
    <li>3. Tao, F., Zhang, H., Liu, A., & Nee, A. Y. C. (2019). Digital Twin in Industry: State-of-the-Art. IEEE Transactions on Industrial Informatics, 15(4), 2405–2415. DOI: 10.1109/TII.2018.2873186.</li>
    <li>4. Lee, L.-H., Braud, T., Zhou, P., et al. (2021). All One Needs to Know about Metaverse: A Complete Survey on Technological Singularity, Virtual Ecosystem, and Research Agenda. arXiv:2110.05352. DOI: 10.48550/arXiv.2110.05352.</li>
    <li>5. Mystakidis, S. (2022). Metaverse. Encyclopedia, 2(1), 486–497. DOI: 10.3390/encyclopedia2010031.</li>
    <li>6. Park, S.-M., & Kim, Y.-G. (2022). A Metaverse: Taxonomy, Components, Applications, and Open Challenges. IEEE Access, 10, 4209–4251. DOI: 10.1109/ACCESS.2021.3140175.</li>
    <li>7. Ball, M. (2022). The Metaverse: And How It Will Revolutionize Everything. Liveright Publishing Corporation, 352 halaman. ISBN: 978-1324092032.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh sitasi dalam teks berbentuk (Penulis, Tahun) pada Bab 1 hingga Bab 19 merujuk satu-ke-satu ke tujuh entri pustaka primer di atas. Notasi cakupan pustaka ditulis N_ref = 7 (Ball, 2022).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan setiap penanda (Penulis, Tahun) pada naskah terhadap entri daftar pustaka. 2. Pastikan tidak ada sumber yatim atau sitasi tanpa entri. 3. Periksa kebenaran DOI dan ISBN sebelum proses produksi akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi keterlacakan pustaka: 7 sumber primer dirujuk pada 98 subbab dengan cakupan 100% (rasio 7 / 7 = 1,00). Jika ditemukan 1 sitasi tambahan yang belum terdaftar, rasio kelengkapan turun menjadi 7 / 8 = 0,875 (87,5%). Latihan: Hitung persentase sitasi terverifikasi jika terdapat 96 dari 98 subbab yang tepat mencantumkan DOI atau referensi sesuai daftar.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menghimpun sumber primer yang dikutip langsung dalam teks; bacaan pengayaan lanjutan di luar cakupan inti buku dicatat terpisah oleh editor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan verifikasi fakta bagi seluruh Bab 1 sampai Bab 19 dan pemeriksaan Auditor AI.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan daftar referensi panjang yang tidak pernah disitasi di dalam isi bab atau mencantumkan DOI yang tidak terverifikasi.</p>
  </details>

</details>
