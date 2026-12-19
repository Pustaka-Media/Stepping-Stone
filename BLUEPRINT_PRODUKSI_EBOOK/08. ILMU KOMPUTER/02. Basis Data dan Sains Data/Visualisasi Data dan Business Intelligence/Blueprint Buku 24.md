<h1>Visualisasi: Tableau hingga Power BI</h1>
<h2>Daftar Bab Buku 24</h2>
<p><strong>Batas Cakupan:</strong> Visualisasi data dan Business Intelligence praktis (grafik batang, garis, scatter, heatmap, peta, arsitektur dashboard, interaktivitas, model data star schema, Tableau, Power BI, Looker Studio, sorotan visual di dalam alat BI, publikasi &amp; RLS dasar, serta studi kasus industri Indonesia). TIDAK membahas teori statistik (Buku 18–23), SQL BI lanjutan (Buku 25), narasi/UX data storytelling mendalam (Buku 26), dashboard operasional SRE/Grafana (Buku 27), maupun tata kelola data enterprise dan UU PDP (Buku 28).</p>
<details>
<summary><h2>Bab 1: Peran Visualisasi Data dan Peta Ekosistem BI Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi visualisasi data dalam alur kerja Business Intelligence (BI), membedakan eksplorasi cepat dari pelaporan berkala, dan membandingkan arsitektur dasar Tableau, Power BI, serta Looker Studio untuk organisasi di Indonesia.</p>
<details>
<summary><h3>A. Eksplorasi analitis versus pelaporan eksekutif di BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kebutuhan visual eksplorasi dari laporan eksekutif serta memilih keluaran BI yang sesuai dengan audiens.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan tujuan, audiens, kecepatan pembaruan, dan tingkat interaksi antara eksplorasi dan pelaporan.</li><li>Posisi dashboard ringkasan bulanan versus lembar kerja investigasi kasus khusus.</li><li>Transisi dari lembar analisis sementara ke artefak produksi yang diaudit metriknya.</li><li>Kebutuhan dokumentasi singkat di setiap halaman laporan eksekutif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Eksplorasi visual adalah penggunaan grafik interaktif untuk menemukan pola tak terduga; pelaporan eksekutif adalah tampilan KPI terkurasi yang stabil dan cepat dibaca dalam waktu kurang dari 30 detik. Business Intelligence (BI) merujuk pada ekosistem penghubung data gudang hingga layar keputusan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Catat pertanyaan keputusan dan frekuensi pembacaan (harian, mingguan, bulanan). 2) Tentukan apakah pengguna hanya memantau status atau menyelidiki akar masalah. 3) Tetapkan batas maksimal 5–7 visual pada laporan eksekutif, sementara lembar eksplorasi boleh memakai panel filter berlapis. 4) Pisahkan tab eksplorasi dari tab ringkasan agar pembaca tidak tersesat.</p>
<h4>Contoh &amp; latihan</h4><p>Tim penjualan distributor minuman memiliki 48 SKU di 12 kota. Untuk rapat direksi Senin pagi (15 menit), analis menampilkan 1 kartu omzet Rp14,2 miliar, 1 tren 12 bulan, dan 1 grafik batang varian per wilayah. Untuk rapat operasional, analis membuka lembar eksplorasi dengan filter SKU, toko, dan kanal distribusi. Latihan: susun dua spesifikasi keluaran berbeda dari data absensi cabang 600 karyawan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori statistik deskriptif atau inferensial (dirujuk ke Buku 18 rumpun Sains Data dan Statistika Terapan) serta tidak membahas rekayasa pipeline ETL (dirujuk ke Buku 13–17).</p>
<h4>Keterkaitan</h4><p>Menjadi landasan pemilihan jenis grafik pada Bab 3–6 dan arsitektur dashboard pada Bab 7. Sumber: Few (2013); Knaflic (2015); Microsoft Learn (Power BI Star Schema).</p>
<h4>Kesalahan umum</h4><p>Mengirim lembar kerja eksplorasi penuh 18 grafik dan 14 filter langsung ke jajaran direksi sehingga pesan utama hilang.</p>
</details>
<details>
<summary><h3>B. Peta perbandingan Tableau, Power BI, dan Looker Studio</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan keunggulan fungsional Tableau, Power BI, dan Looker Studio tanpa bias merek.</p>
<h4>Poin bahasan</h4><ul><li>Kekuatan Tableau pada fleksibilitas kanvas visual, Marks card, dan ekspresi LOD.</li><li>Kekuatan Power BI pada model semantik star schema, Power Query, DAX, dan integrasi Microsoft 365.</li><li>Kekuatan Looker Studio pada kemudahan berbagi berbasis web, konektor Google Workspace/BigQuery, dan biaya awal rendah.</li><li>Kecocokan masing-masing alat untuk UKM, perusahaan menengah, dan korporasi besar Indonesia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Marks card (Tableau) mengatur atribut visual data; model semantik (Power BI) menyimpan relasi dan rumus DAX terpusat; data blending (Looker Studio) menggabungkan sumber di sisi laporan. Referensi resmi: Microsoft Learn (power-bi) dan Tableau Help.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Audit ekosistem kantor yang sudah aktif (Microsoft 365, Google Workspace, atau multi-cloud). 2) Inventarisasi volume baris bulanan (di bawah 100 ribu, 1–10 juta, atau di atas 50 juta). 3) Nilai ketersediaan staf TI untuk mengelola gateway dan pemodelan. 4) Buat matriks skor bobot 1–5 untuk kecocokan fitur, biaya lisensi per pengguna, dan kurva belajar.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah jaringan kafe 25 cabang memakai Google Sheets dan GA4 untuk promosi digital; Looker Studio paling cepat diterapkan tanpa biaya lisensi dasar. Sebaliknya, bank daerah dengan 30 juta baris transaksi per kuartal dan Microsoft 365 lebih diuntungkan oleh Power BI Pro/Premium. Latihan: evaluasi dua kandidat alat untuk rumah sakit tipe B yang memiliki rekam kunjungan agregat di PostgreSQL.</p>
<h4>Batas Cakupan</h4><p>Perbandingan biaya rinci dan studi kasus keputusan pengadaan akhir ditempatkan pada Bab 18D agar subbab ini fokus pada peta kemampuan arsitektural.</p>
<h4>Keterkaitan</h4><p>Memandu pembaca sebelum mempelajari implementasi praktis Tableau (Bab 11–12), Power BI (Bab 13–14), dan Looker Studio (Bab 15). Sumber: Few (2013); Knaflic (2015); Microsoft Learn (Power BI Star Schema).</p>
<h4>Kesalahan umum</h4><p>Memilih alat hanya karena tren lowongan kerja tanpa memeriksa ekosistem penyimpanan data dan jumlah pembaca laporan.</p>
</details>
<details>
<summary><h3>C. Alur data dari sumber mentah hingga layar keputusan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menelusuri jalur angka dari sumber transaksi hingga elemen visual di dashboard.</p>
<h4>Poin bahasan</h4><ul><li>Lima lapisan: sumber transaksi/spreadsheet, penarikan/transformasi, model semantik, lapisan visual, dan distribusi.</li><li>Titik rawan perbedaan angka (filter tersembunyi, zona waktu UTC vs WIB, tipe data teks vs numerik).</li><li>Kontrak definisi KPI tunggal (single source of truth) antara tim data dan tim bisnis.</li><li>Peran rekonsiliasi saldo sebelum laporan diterbitkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lapisan semantik (semantic layer) adalah katalog metrik dan relasi tabel yang menjaga agar definisi 'Pendapatan Bersih' bernilai identik di semua visual. Zona waktu operasional Indonesia meliputi WIB (UTC+7), WITA (UTC+8), dan WIT (UTC+9).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Verifikasi total baris dan total nilai di sumber awal (misalnya SQL atau Excel sumber). 2) Periksa hasil setelah pembersihan tanggal dan penghapusan duplikat. 3) Bandingkan angka kartu KPI dashboard dengan angka sumber dengan toleransi Rp0 atau 0,01% akibat pembulatan. 4) Catat stempel waktu pembaruan terakhir di sudut header dashboard.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard penjualan e-commerce menampilkan total transaksi harian Rp2,48 miliar, sedangkan laporan keuangan ERP mencatat Rp2,61 miliar. Pemeriksaan lapisan menunjukkan perbedaan Rp130 juta (4,98%) berasal dari transaksi pukul 17.00–23.59 UTC yang bergeser hari ke esoknya akibat belum dikonversi ke WIB. Latihan: petakan tiga titik rekonsiliasi untuk data pengiriman kurir dari gudang Jakarta ke Makassar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas orkestrasi Airflow/dbt maupun tata kelola data enterprise (lineage dan UU PDP dirujuk ke Buku 28).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk Bab 9 (Model Data BI) dan Bab 10 (Mode Penyimpanan & Refresh). Sumber: Few (2013); Knaflic (2015); Microsoft Learn (Power BI Star Schema).</p>
<h4>Kesalahan umum</h4><p>Membuat perhitungan omzet bersih berbeda-beda di setiap halaman laporan sehingga dua manajer membawa angka rapat yang saling bertentangan.</p>
</details>
<details>
<summary><h3>D. Membaca spesifikasi kebutuhan pengguna bisnis (PRD BI)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun lembar kebutuhan dashboard satu halaman yang memuat audiens, KPI, filter, dan frekuensi refresh.</p>
<h4>Poin bahasan</h4><ul><li>Daftar pertanyaan bisnis prioritas (maksimal 5 pertanyaan per halaman dashboard).</li><li>Definisi operasional tiap metrik: pembilang, penyebut, satuan, dan pengecualian.</li><li>Daftar dimensi irisan (waktu, wilayah, kanal, segmen pelanggan) dan tingkat akses.</li><li>Kesepakatan tingkat layanan kesegaran data (SLA refresh) dan target waktu muat layar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dokumen Kebutuhan Dashboard (Dashboard Brief) berisi kontrak metrik, sumber data, frekuensi pembaruan, daftar peran pengguna, dan kriteria penerimaan sebelum pengembang membuka perangkat BI.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Wawancarai pemilik bisnis selama 20 menit untuk mencatat keputusan konkret yang dipicu dashboard. 2) Ubah setiap permintaan menjadi rumus metrik jelas, misalnya Rasio Retur = Unit Retur / Unit Terkirim × 100%. 3) Gambar sketsa kotak kasar (wireframe) di kertas sebelum membangun visual. 4) Minta persetujuan tertulis pada definisi metrik dan batas tanggal data.</p>
<h4>Contoh &amp; latihan</h4><p>Manajer operasional meminta 'dashboard performa kurir'. Setelah wawancara, kebutuhan dipecah menjadi 4 KPI: persentase pengiriman tepat waktu (SLA 2 hari), rata-rata biaya per paket (Rp), jumlah paket gagal antar, dan rasio klaim rusak, dengan filter cabang serta kurir dan refresh harian pukul 07.00 WIB. Latihan: susun Dashboard Brief satu halaman untuk unit SDM yang ingin memantau lembur dan turnover.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas metode riset pengguna UX mendalam seperti usability lab atau empathy map (dirujuk ke Buku 26).</p>
<h4>Keterkaitan</h4><p>Menjembatani awal proyek dengan tata letak Bab 7 dan daftar periksa rilis Bab 18E. Sumber: Few (2013); Knaflic (2015); Microsoft Learn (Power BI Star Schema).</p>
<h4>Kesalahan umum</h4><p>Langsung membuat grafik di Power BI/Tableau sebelum ada kesepakatan definisi pembilang dan penyebut KPI.</p>
</details>
<details>
<summary><h3>E. Membentuk kebiasaan kualitas data minimum di hilir BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi nilai hilang, duplikasi kunci, dan lonjakan format tidak konsisten sebelum menerbitkan grafik.</p>
<h4>Poin bahasan</h4><ul><li>Pemeriksaan nilai kosong (null/blank), nilai nol palsu, dan spasi tersembunyi pada teks kategori.</li><li>Deteksi duplikat ID transaksi yang menggandakan penjumlahan omzet.</li><li>Penyeragaman ejaan wilayah Indonesia (mis. 'DKI Jakarta', 'Jakarta', 'JKT').</li><li>Penggunaan peringatan visual ringan saat data sumber terlambat diperbarui.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Profil kualitas data dasar di sisi BI mencakup kelengkapan (% baris tidak kosong), keunikan (% kunci utama tidak ganda), dan konsistensi format tanggal/mata uang sebelum agregasi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek kolom tanggal untuk format campuran DD/MM/YYYY vs MM/DD/YYYY. 2) Hitung jumlah baris total dibandingkan COUNTD(ID_Transaksi). 3) Standarkan kapitalisasi dan hapus spasi tepi (TRIM). 4) Tampilkan label 'Data s.d. HH/BB/TTTT JJ:MM WIB' di header setiap laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel penjualan memiliki 10.250 baris namun hanya 10.000 ID pesanan unik karena 250 baris tercatat ganda akibat ekspor ulang. Jika langsung dijumlahkan, omzet Rp5,0 miliar membengkak semu sekitar Rp125 juta (+2,5%). Latihan: tuliskan 4 aturan pengecekan awal untuk file CSV laporan stok cabang bulanan sebelum diimpor ke Tableau atau Power BI.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan kerangka tata kelola kualitas data perusahaan dan katalog metadata (dibahas di Buku 28).</p>
<h4>Keterkaitan</h4><p>Menyiapkan input bersih untuk pemodelan data Bab 9 dan pemetaan geospasial Bab 6E. Sumber: Few (2013); Knaflic (2015); Microsoft Learn (Power BI Star Schema).</p>
<h4>Kesalahan umum</h4><p>Memperlakukan nilai kosong sebagai nol pada perhitungan rata-rata sehingga metrik waktu layanan tampak lebih cepat dari kondisi nyata.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Persepsi Visual, Saluran Pengodean, dan Prinsip Tinta Proporsional</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar persepsi visual praktis menurut riset klasik (Munzner, Wilke, Few) untuk memastikan setiap warna, panjang, posisi, dan sumbu membantu pembaca menilai angka dengan akurat.</p>
<details>
<summary><h3>A. Hierarki saluran pengodean visual: posisi hingga warna</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan variabel kuantitatif dan kategorikal ke saluran visual paling akurat sesuai tugas pembacaan.</p>
<h4>Poin bahasan</h4><ul><li>Urutan ketepatan kuantitatif: posisi pada skala sama, panjang, sudut/kemiringan, luas, lalu kecerahan warna.</li><li>Saluran ideal untuk kategori: posisi spasial, hue warna berbeda (maksimal 6–8 warna), dan bentuk penanda.</li><li>Risiko mengode angka penting hanya dengan luas lingkaran atau sudut irisan.</li><li>Rujukan: Visualization Analysis and Design (Tamara Munzner, 2014) dan Fundamentals of Data Visualization (Claus Wilke, 2019).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mark adalah elemen geometri dasar (titik, garis, batang, area); channel (saluran) adalah atribut mark yang diubah sesuai nilai data (posisi x/y, panjang, warna, ukuran). Referensi: clauswilke.com/dataviz.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Urutkan variabel berdasarkan kepentingan keputusan (primer vs sekunder). 2) Berikan variabel primer saluran posisi sumbu sama (batang atau titik). 3) Berikan variabel sekunder saluran panjang atau warna berurutan. 4) Batasi kategori berwarna terang maksimal 5–7 agar legenda mudah diingat.</p>
<h4>Contoh &amp; latihan</h4><p>Membandingkan pangsa penjualan 8 merek kopi: dengan sudut pie chart, selisih antara 14% dan 12% sulit dibedakan. Ketika dipindahkan ke grafik batang horizontal yang diurutkan (posisi/panjang pada sumbu sama), perbedaan 2 poin persentase terlihat jelas seketika. Latihan: pilih saluran visual primer dan sekunder untuk menampilkan omzet, margin %, dan wilayah pada satu layar.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulas teori psikofisika penglihatan mendalam atau studi eksperimen persepsi di luar aplikasi desain dashboard BI.</p>
<h4>Keterkaitan</h4><p>Menjadi prinsip utama yang dipakai di Bab 3 (Batang & Komposisi), Bab 4 (Tren), dan Bab 5 (Hubungan). Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai ukuran luas gelembung (bubble) untuk mewakili perbedaan gaji atau anggaran yang harus dibaca dengan presisi tinggi.</p>
</details>
<details>
<summary><h3>B. Atribut pra-atentif untuk memandu fokus dalam 2 detik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menonjolkan satu data kritis di tengah banyak nilai menggunakan atribut pra-atentif secara hemat.</p>
<h4>Poin bahasan</h4><ul><li>Jenis atribut pra-atentif: warna aksen tunggal, intensitas kontras, ketebalan garis, ukuran, dan orientasi.</li><li>Aturan satu aksen: jika semua batang berwarna merah-hijau-kuning, tidak ada satu pun yang menonjol.</li><li>Meredupkan data konteks ke abu-abu netral (#B0B7C3 atau setara).</li><li>Penggunaan penandaan langsung (direct label) ketimbang memaksa bolak-balik ke legenda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Atribut pra-atentif adalah sinyal visual yang diproses otak sebelum pembaca mulai membaca teks sumbu atau tabel secara sadar (misalnya satu batang biru tua di antara tujuh batang abu-abu). Referensi: Cole Nussbaumer Knaflic (2015).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gambar grafik dalam warna abu-abu netral terlebih dahulu. 2) Tentukan satu temuan atau target paling penting yang perlu diperhatikan. 3) Berikan tepat satu warna aksen kuat hanya pada seri atau titik tersebut. 4) Hapus legenda terpisah bila label dapat diletakkan langsung di ujung garis atau batang.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik garis 10 cabang menampilkan 9 cabang dalam abu-abu tipis (1 px) dan 1 cabang dengan penurunan tajam dalam oranye tua (2,5 px) berlabel langsung 'Cabang Surabaya: -18%'. Waktu pembacaan temuan turun drastis dibanding 10 garis warna pelangi. Latihan: rancang ulang tabel KPI 6 baris dengan hanya 1 indikator visual untuk item yang melewati ambang risiko.</p>
<h4>Batas Cakupan</h4><p>Strategi narasi presentasi lengkap (alur konteks-konflik-aksi) dibahas terpisah pada Buku 26.</p>
<h4>Keterkaitan</h4><p>Diterapkan langsung saat membangun sorotan visual di Bab 16A. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memberi warna aksen mencolok pada lebih dari empat kelompok berbeda serta menebalkan seluruh teks sehingga layar tampak ramai.</p>
</details>
<details>
<summary><h3>C. Rasio data-tinta dan pengurangan kekacauan visual (decluttering)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membersihkan grafik standar bawaan alat BI hingga rasio informasi terhadap hiasan optimal.</p>
<h4>Poin bahasan</h4><ul><li>Konsep memaksimalkan informasi data per unit tinta/piksel layar (Stephen Few, 2013).</li><li>Elemen pengganggu yang wajib dirapikan: border kotak tebal, gridline hitam pekat, latar gradasi, dan efek 3D.</li><li>Kapan mempertahankan gridline halus atau label angka langsung tanpa sumbu y.</li><li>Menghilangkan pengulangan unit (misalnya menulis 'Rp' di setiap baris sumbu alih-alih di subjudul).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Decluttering adalah penghapusan elemen non-data yang membebani memori kerja pembaca tanpa mengurangi ketepatan baca angka maupun konteks satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Mulai dari grafik bawaan alat BI. 2) Hapus latar belakang berpola, bayangan, dan efek 3D. 3) Ubah warna gridline menjadi abu-abu sangat tipis atau hapus jika label nilai sudah ditampilkan di tiap batang. 4) Pindahkan keterangan satuan ke subjudul grafik, misalnya 'Penjualan Bulanan (Rp miliar)'.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik batang bawaan memiliki 6 garis kisi hitam, kotak bingkai ganda, legenda bawah, dan label 'Rp 1.200.000.000'. Setelah dibersihkan: gridline dihapus, bingkai dilepas, sumbu y disingkat atau dihapus dengan label langsung '1,2 M', dan judul menjadi 'Penjualan Q3 2026 (Rp miliar)'. Latihan: catat minimal 5 elemen non-data yang harus dihapus dari tangkapan layar laporan Excel lama.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas prinsip tata letak situs web umum atau sistem desain UI aplikasi (dirujuk ke rumpun Desain UX).</p>
<h4>Keterkaitan</h4><p>Menjadi dasar kerapian tata letak kisi dashboard di Bab 7B dan templat tema JSON Power BI di Bab 14D. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Menghapus terlalu banyak konteks (seperti satuan mata uang, periode waktu, atau baseline nol) atas nama minimalisme.</p>
</details>
<details>
<summary><h3>D. Kejujuran skala sumbu, baseline nol, dan prinsip tinta proporsional</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan sumbu nol pada grafik batang serta membedakan kapan pemotongan sumbu diizinkan pada grafik garis.</p>
<h4>Poin bahasan</h4><ul><li>Aturan wajib baseline nol untuk grafik batang dan area (prinsip tinta proporsional Claus Wilke, 2019).</li><li>Perbedaan aturan pada grafik garis: sumbu y boleh tidak mulai dari nol bila diberi tanda jelas untuk melihat fluktuasi kecil (mis. suhu tubuh atau kurs).</li><li>Bahaya sumbu y ganda (dual axis) dengan skala acak yang memicu ilusi korelasi.</li><li>Bahaya skala logaritmik tanpa label eksplisit bagi audiens non-teknis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip tinta proporsional (proportional ink) menyatakan bahwa luas atau panjang area berwarna yang mewakili suatu angka harus berbanding lurus dengan nilai angka tersebut dari titik nol.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan properti sumbu y pada grafik batang selalu menyertakan angka 0 (Include Zero). 2) Jika dua angka sangat dekat namun penting (mis. 98,1% dan 98,8%), gunakan grafik titik (dot plot) atau grafik garis dengan label sumbu jelas. 3) Hindari menumpuk dua skala berbeda kecuali untuk metrik berpasangan yang diberi warna sumbu identik dan catatan eksplisit.</p>
<h4>Contoh &amp; latihan</h4><p>Tingkat kepuasan cabang A sebesar 82% dan cabang B sebesar 84%. Jika sumbu y grafik batang dipotong mulai 80%, panjang batang B (4 unit) terlihat 2× lebih besar dari batang A (2 unit), padahal selisih aslinya hanya 2 poin persentase (+2,4% relatif). Latihan: hitung rasio distorsi visual bila pendapatan Rp95 miliar dan Rp100 miliar diplot dengan batas bawah sumbu Rp90 miliar.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mendalam tentang teknik manipulasi narasi dan etika persuasi data dibahas di Buku 26.</p>
<h4>Keterkaitan</h4><p>Menjadi gerbang validasi skala untuk seluruh grafik di Bab 3–5 dan daftar periksa rilis Bab 18E. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Membiarkan fitur auto-scale memotong nol pada grafik batang demi membuat grafik tampak lebih 'dinamis'.</p>
</details>
<details>
<summary><h3>E. Aksesibilitas warna, buta warna, dan kontras keterbacaan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih palet sekuensial, divergen, dan kategorikal yang ramah buta warna serta memenuhi kontras teks memadai.</p>
<h4>Poin bahasan</h4><ul><li>Tiga jenis palet data: kategorikal (berbeda), sekuensial (rendah ke tinggi), dan divergen (negatif–netral–positif).</li><li>Mengapa kombinasi merah–hijau murni menyulitkan penyandang deuteranopia/protanopia (±8% pria).</li><li>Alternatif aman: pasangan biru–oranye atau ungu–hijau muda serta pengodean ganda (warna + ikon/teks).</li><li>Pemeriksaan kontras teks label terhadap latar belakang (minimal rasio 4,5:1 untuk teks kecil) dan proyektor redup.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Palet ramah buta warna (mis. Viridis, ColorBrewer, atau biru–oranye Tableau) menjaga agar urutan nilai tetap dapat dibedakan meski saluran merah-hijau disimulasikan menjadi abu-abu. Pengodean ganda (redundant coding) memadukan warna dengan bentuk atau simbol panah ▲/▼.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan warna sekuensial satu rona (mis. biru muda ke biru tua) untuk heatmap besaran positif. 2) Gunakan warna divergen (biru–abu terang–oranye) hanya saat ada titik tengah bermakna seperti 0% atau target. 3) Tambahkan panah ▲/▼ dan tanda +/- pada kartu KPI. 4) Uji layar dengan simulasi grayscale sebelum rilis.</p>
<h4>Contoh &amp; latihan</h4><p>Kartu kinerja cabang yang sebelumnya hanya memakai titik merah dan hijau diperbaiki menjadi '▲ +4,2% (Biru)' dan '▼ -3,1% (Oranye Tua)'. Saat dicetak hitam-putih untuk berkas rapat direksi, arah kinerja tetap terbaca akurat tanpa kehilangan makna. Latihan: pilih satu palet divergen 5 tingkat untuk selisih anggaran −20% hingga +20%.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas standar aksesibilitas aplikasi web ARIA/screen-reader lengkap (dirujuk ke rumpun Rekayasa Frontend & Desain UX).</p>
<h4>Keterkaitan</h4><p>Menjadi acuan warna pada heatmap Bab 5C, peta Bab 6B, dan tema korporat JSON Power BI Bab 14D. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai gradasi pelangi (rainbow/jet) untuk nilai kontinu karena perubahan kecerahan tidak monotonik dan memunculkan batas palsu.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Pemetaan Tipe Data ke Grafik Perbandingan dan Komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pemilihan dan konfigurasi grafik untuk membandingkan besaran antar-kategori serta menunjukkan komposisi bagian terhadap keseluruhan di Tableau, Power BI, dan Looker Studio.</p>
<details>
<summary><h3>A. Grafik batang vertikal, horizontal, dan aturan pengurutan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan kapan memakai batang horizontal vs vertikal serta menerapkan pengurutan berdasarkan nilai atau urutan alami.</p>
<h4>Poin bahasan</h4><ul><li>Batang horizontal untuk nama kategori panjang (nama kota, cabang, produk) agar label tidak miring.</li><li>Batang vertikal hanya untuk kategori singkat atau berurutan secara kronologis/ordinal (kuartal, kelompok usia).</li><li>Pengurutan menurun (descending) untuk menemukan kontributor terbesar/terkecil seketika.</li><li>Pengaturan lebar batang dan celah (gap width) agar proporsional di berbagai ukuran layar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kategori nominal (nama produk, cabang) tidak memiliki urutan bawaan sehingga ideal diurutkan menurut besaran metrik; kategori ordinal (Rendah–Sedang–Tinggi, Jan–Des) wajib menjaga urutan alaminya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung panjang rata-rata label kategori; jika lebih dari 10 karakter atau jumlah kategori lebih dari 6, pilih batang horizontal. 2) Urutkan batang nominal dari terbesar ke terkecil, atau kelompokkan sisa kecil menjadi 'Lainnya'. 3) Pastikan sumbu nilai mulai dari 0. 4) Atur spasi antar-batang sekitar 30–50% dari lebar batang.</p>
<h4>Contoh &amp; latihan</h4><p>12 nama cabang di Indonesia seperti 'Bandar Lampung', 'Palembang', dan 'Balikpapan' sebelumnya diplot vertikal sehingga teks miring 45°. Diubah menjadi batang horizontal terurut dari Jakarta Selatan (Rp8,4 miliar) hingga Kupang (Rp1,1 miliar), semua label terbaca datar dalam satu sapuan mata. Latihan: tentukan orientasi dan urutan terbaik untuk grafik pendapatan per kelompok umur 18–24, 25–34, 35–44, dan 45+ tahun.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengujian signifikansi statistik perbedaan antar-kelompok (lihat Buku 18–21).</p>
<h4>Keterkaitan</h4><p>Menjadi pilihan utama grafik perbandingan yang digunakan pada dashboard Bab 7 dan studi kasus Bab 18. Sumber: Wilke (2019, clauswilke.com/dataviz); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Membiarkan urutan abjad bawaan (A–Z) pada daftar cabang atau produk sehingga pembaca harus memindai naik-turun untuk mencari peringkat pertama.</p>
</details>
<details>
<summary><h3>B. Batang berkelompok versus batang bertumpuk (100% dan absolut)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih antara batang berkelompok (clustered) dan batang bertumpuk (stacked) sesuai pertanyaan perbandingan yang diajukan.</p>
<h4>Poin bahasan</h4><ul><li>Batang berkelompok ideal untuk membandingkan subkategori antar-grup kecil (maksimal 2–3 seri).</li><li>Batang bertumpuk absolut menunjukkan total dan kontribusi, tetapi hanya seri dasar (paling bawah) yang memiliki baseline datar.</li><li>Batang bertumpuk 100% untuk membandingkan perubahan proporsi komposisi meski total absolutnya berbeda jauh.</li><li>Kapan memecah menjadi small multiples lebih jelas dibanding menumpuk 5 seri ke atas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Baseline bersama adalah garis awal sejajar yang memudahkan perbandingan panjang akurat. Pada batang bertumpuk, hanya segmen pertama yang bertumpu pada nol; segmen tengah memiliki titik awal yang bergeser.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika pertanyaan utama ialah 'mana yang totalnya terbesar sekaligus porsi kanal dominannya?', gunakan stacked bar dengan kanal utama di posisi paling bawah. 2) Jika pertanyaan ialah 'bagaimana komposisi persen berubah antar-wilayah?', gunakan 100% stacked bar dengan total absolut ditulis di luar batang. 3) Jika jumlah seri lebih dari 4, pecah menjadi small multiples (Bab 5E).</p>
<h4>Contoh &amp; latihan</h4><p>Total penjualan Kuartal 1 sebesar Rp20 miliar (Online 30%, Ritel 70%) dan Kuartal 4 sebesar Rp40 miliar (Online 45%, Ritel 55%). Grafik 100% stacked menonjolkan pergeseran porsi Online (+15 poin persentase), tetapi harus didampingi label total ('Rp20 M' dan 'Rp40 M') agar kenaikan nominal 2× lipat tidak tersembunyi. Latihan: pilih jenis grafik untuk membandingkan biaya iklan 4 platform pada 5 wilayah.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas diagram Sankey kompleks atau aliran jaringan multi-tahap.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 3A dan melengkapi pembahasan proporsi bersarang pada Bab 3D. Sumber: Wilke (2019, clauswilke.com/dataviz); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Menumpuk 8 kategori produk dalam satu batang setinggi 100% dengan warna serupa sehingga segmen tengah mustahil dibandingkan antar-bulan.</p>
</details>
<details>
<summary><h3>C. Bullet chart versus gauge untuk memantau pencapaian target</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun dan membaca bullet chart beserta rentang performa kualitatif di Tableau dan Power BI.</p>
<h4>Poin bahasan</h4><ul><li>Anatomi bullet chart (Stephen Few): batang nilai aktual, garis vertikal target, dan pita latar rentang (kurang/cukup/baik).</li><li>Perbandingan efisiensi ruang: 6 bullet chart muat di ruang yang hanya cukup untuk 1 speedometer gauge.</li><li>Penerapan reference line dan distribution band di Tableau serta visual kustom/built-in di Power BI.</li><li>Menampilkan status pencapaian (% target) dan selisih absolut secara berdampingan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bullet chart adalah variasi batang linear yang dirancang khusus untuk menampilkan satu metrik utama terhadap satu nilai target dan 2–3 pita ambang performa kualitatif tanpa dekorasi jarum melingkar.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan metrik aktual, target rencana, dan ambang pita (mis. 0–70% merah pucat, 70–95% abu muda, >95% abu lebih terang atau putih). 2) Letakkan aktual sebagai batang solid di tengah dan target sebagai garis tegak tipis hitam. 3) Tambahkan label angka '88,5% dari target Rp10 M (-Rp1,15 M)'. 4) Susun vertikal agar seluruh cabang dapat dibandingkan serentak.</p>
<h4>Contoh &amp; latihan</h4><p>Tim penjualan memiliki target Rp10,0 miliar di 4 area: Jawa Barat Rp9,6 miliar (96%), Jawa Tengah Rp7,2 miliar (72%), Sumatera Rp6,4 miliar (80% dari target Rp8 M), dan Sulawesi Rp5,1 miliar (102% dari target Rp5 M). Dalam format bullet chart 4 baris setinggi 240 px, eksekutif langsung melihat dua area di atas/mendekati target dan satu area yang perlu intervensi. Latihan: rancang spesifikasi pita performa untuk SLA penyelesaian tiket CS (target 95%).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kuota penjualan atau penetapan KPI strategis organisasi.</p>
<h4>Keterkaitan</h4><p>Menjadi komponen utama pada kartu KPI Bab 7C dan studi kasus bank daerah Bab 18B. Sumber: Wilke (2019, clauswilke.com/dataviz); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai 6 speedometer gauge besar berwarna mencolok di bagian atas dashboard sehingga 60% layar habis tanpa menampilkan tren maupun detail.</p>
</details>
<details>
<summary><h3>D. Treemap untuk proporsi bersarang dan banyak kategori</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan treemap secara tepat untuk struktur hierarki proporsi positif dan memahami keterbatasan pembacaan luasnya.</p>
<h4>Poin bahasan</h4><ul><li>Kapan treemap unggul: >15 kategori positif atau hierarki dua tingkat (Kategori → Subkategori).</li><li>Penggunaan warna pada treemap: memetakan variabel kedua seperti pertumbuhan % atau margin.</li><li>Keterbatasan utama: nilai nol/negatif tidak dapat digambar dan perbedaan kecil antar-kotak sulit diukur.</li><li>Label langsung pada kotak besar dan tooltip lengkap pada kotak kecil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Treemap membagi bidang persegi panjang menjadi sub-persegi yang luasnya sebanding dengan nilai metrik positif, memungkinkan gambaran struktur Pareto (80/20) dalam ruang terbatas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan seluruh nilai ukuran bernilai positif (saring atau pisahkan nilai negatif/retur ke grafik terpisah). 2) Batasi kedalaman tampilan awal pada 1–2 tingkat hierarki. 3) Gunakan warna divergen untuk menyorot metrik kedua (mis. margin laba). 4) Tampilkan nama dan persentase kontribusi hanya pada kotak yang muat secara visual.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah marketplace lokal memantau 65 subkategori barang dengan total GMV Rp50 miliar. Treemap 2 tingkat memperlihatkan 'Elektronik → Ponsel' menyumbang 28% (Rp14 miliar) berwarna biru muda (margin 4%), sementara 'Rumah Tangga → Peralatan Dapur' hanya 9% namun berwarna biru tua (margin 18%). Latihan: tentukan metrik mana yang diletakkan pada ukuran dan warna untuk analisis portofolio 40 obat di apotek.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas diagram Sunburst bertingkat tiga atau visualisasi jaringan graf.</p>
<h4>Keterkaitan</h4><p>Melengkapi alternatif komposisi selain stacked bar (Bab 3B) dan dapat menjadi filter klik ke detail di Bab 8. Sumber: Wilke (2019, clauswilke.com/dataviz); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memasukkan metrik laba bersih (yang memiliki nilai negatif) sebagai ukuran luas kotak treemap sehingga data merugi terpotong atau gagal tampil.</p>
</details>
<details>
<summary><h3>E. Kapan pie atau donut chart layak dipakai versus dihindari</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memutuskan secara tegas kapan pie/donut chart dapat diterima dan bagaimana menyederhanakannya bila tetap digunakan.</p>
<h4>Poin bahasan</h4><ul><li>Syarat ketat pemakaian: maksimal 2–3 irisan, jumlah wajib tepat 100%, dan pesan berupa perbandingan sederhana (mis. 70% vs 30%).</li><li>Variasi donut chart dengan angka total atau metrik utama diletakkan di tengah lingkaran.</li><li>Aturan mulai dari sudut jam 12 dan urutan irisan terbesar searah jarum jam.</li><li>Alternatif langsung ke batang horizontal ketika irisan >4 atau perbedaannya tipis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pie chart dan donut chart mengode proporsi bagian-ke-keseluruhan menggunakan sudut dan panjang busur. Keduanya hanya efektif ketika mata membandingkan fraksi besar yang mudah dikenali seperti setengah atau seperempat lingkaran.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek apakah irisan merupakan bagian saling lepas yang berjumlah tepat 100%. 2) Hitung jumlah kategori; jika lebih dari 3–4, ubah ke grafik batang horizontal. 3) Mulai irisan terbesar tepat di posisi jam 12 searah jarum jam. 4) Beri label nama dan persen langsung di sisi irisan tanpa legenda warna terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Menampilkan status pembayaran invoice bulan ini: 'Lunas 82%' dan 'Belum Lunas 18%' dalam satu donut chart berlubang dengan teks tengah 'Rp4,5 M' sangat cepat dipahami. Sebaliknya, memplot 11 provinsi dalam satu pie chart membuat 6 irisan kecil tumpang tindih dan gagal dibaca. Latihan: sebutkan 3 perbaikan konkret untuk pie chart 6 kategori dengan total 112% (hasil pilihan ganda survei).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas grafik radar/spider atau diagram 3D karena berisiko mendistorsi pembacaan di BI bisnis.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan perbandingan/komposisi sebelum beralih ke tren waktu pada Bab 4. Sumber: Wilke (2019, clauswilke.com/dataviz); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai pie chart untuk data pilihan ganda yang jumlah persennya melebihi 100% atau menambahkan efek 3D miring yang melebih-lebihkan irisan depan.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Grafik Deret Waktu, Tren, dan Perbandingan Periode</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada visualisasi data berbasis waktu di alat BI, mulai dari grafik garis hingga perhitungan perbandingan YoY/MoM/YTD dan anotasi peristiwa bisnis.</p>
<details>
<summary><h3>A. Grafik garis tunggal, multi-seri, dan rasio aspek waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun grafik garis yang menjaga keterbacaan tren harian, mingguan, dan bulanan tanpa efek spageti.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan sumbu tanggal kontinu vs diskrit (menjaga jarak celah saat ada bulan kosong).</li><li>Batas sehat 3–5 garis pada satu grafik sebelum berubah menjadi spaghetti chart.</li><li>Rasio aspek horizontal yang wajar agar kemiringan tren tidak tampak curam palsu.</li><li>Pemisahan data aktual (garis solid) dengan proyeksi/target (garis putus-putus).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Spaghetti chart terjadi saat terlalu banyak garis berwarna saling silang dalam satu panel. Sumbu waktu kontinu menjaga agar jeda waktu tanpa transaksi tetap tampil sebagai rentang proporsional.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan kolom tanggal bertipe Date/Datetime, bukan teks bulan acak. 2) Plot seri utama dengan garis solid 2–2,5 px. 3) Bila seri melebihi 5, sorot maksimal 2 seri kunci dan ubah sisanya ke abu-abu tipis atau pecah ke small multiples. 4) Bedakan proyeksi masa depan dengan garis putus-putus dan arsiran ringan.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik transaksi harian aplikasi selama 90 hari sempat menumpuk 8 kota dalam satu bingkai sehingga garis saling menutupi. Dengan memfilter ke 3 kota utama (Jakarta, Surabaya, Medan) dan menambahkan garis putus-putus rata-rata 7 hari, pola lonjakan akhir pekan langsung jelas. Latihan: identifikasi alasan mengapa rasio aspek terlalu tinggi dan sempit dapat menyesatkan pembaca tren inflasi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan deret waktu ARIMA, Prophet, atau peramalan statistik (dirujuk ke rumpun Pembelajaran Mesin/Statistika).</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi perbandingan periode (Bab 4C) dan visualisasi tren pada studi kasus Bab 18. Sumber: Wilke (2019, clauswilke.com/dataviz); Knaflic (2015).</p>
<h4>Kesalahan umum</h4><p>Memakai grafik garis untuk sumbu kategori non-waktu (seperti nama departemen) sehingga kemiringan garis memberi kesan hubungan urutan palsu.</p>
</details>
<details>
<summary><h3>B. Slope chart untuk perbandingan tajam dua periode</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun slope chart untuk memperlihatkan perubahan nilai dan urutan antar-entitas di dua periode.</p>
<h4>Poin bahasan</h4><ul><li>Anatomi slope chart: dua sumbu vertikal paralel (mis. 2025 dan 2026) yang dihubungkan garis lurus.</li><li>Menonjolkan entitas yang naik drastis atau turun melawan tren umum.</li><li>Penanganan tabrakan label di kanan dan kiri saat nilai sangat berdekatan.</li><li>Penggunaan di Tableau (dual-column line) dan Power BI (line chart 2 kategori tahun).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Slope chart hanya membandingkan tepat dua titik waktu atau dua kondisi (mis. Pra vs Pasca-kebijakan); kemiringan garis langsung mewakili besar perubahan absolut atau poin persentase.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Saring data hanya pada dua periode kunci (mis. FY2025 dan FY2026). 2) Letakkan nama entitas + nilai di kedua sisi garis. 3) Warnai garis yang mengalami penurunan signifikan atau kenaikan tertinggi, dan biarkan lainnya abu-abu tipis. 4) Batasi hingga 8–10 garis agar label tidak bertumpuk.</p>
<h4>Contoh &amp; latihan</h4><p>Tingkat konversi 6 kanal pemasaran pada Q1 vs Q4 menunjukkan kanal Email naik dari 2,1% ke 4,6% (+2,5 poin), sedangkan Iklan Display turun dari 1,8% ke 1,2% (-0,6 poin). Slope chart membuat perubahan arah kedua kanal jauh lebih cepat terbaca daripada 12 batang berjajar. Latihan: rancang slope chart perbandingan pangsa pasar 5 merek smartphone sebelum dan sesudah peluncuran seri baru.</p>
<h4>Batas Cakupan</h4><p>Tidak sesuai untuk melihat fluktuasi bulanan di antara kedua titik waktu (gunakan grafik garis Bab 4A).</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 4A dan menjadi alternatif ringkas pada slide eksekutif Bab 16D. Sumber: Wilke (2019, clauswilke.com/dataviz); Knaflic (2015).</p>
<h4>Kesalahan umum</h4><p>Memasukkan 20 baris dengan nilai yang hampir sama ke dalam slope chart sehingga label saling menimpa dan garis menjadi kusut.</p>
</details>
<details>
<summary><h3>C. Menampilkan metrik YoY, MoM, QoQ, dan YTD secara jujur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung dan memvisualisasikan perbandingan YoY, MoM, QoQ, dan YTD dengan penanda periode belum lengkap.</p>
<h4>Poin bahasan</h4><ul><li>Definisi dan kegunaan Year-over-Year (YoY) untuk menghilangkan efek musiman (mis. Ramadan & Lebaran).</li><li>Month-over-Month (MoM) dan Quarter-over-Quarter (QoQ) beserta risiko perbandingan bulan belum genap (MTD).</li><li>Akumulasi Year-to-Date (YTD) dibandingkan periode sama tahun lalu (PYTD).</li><li>Trik visual membandingkan dua garis kalender pada satu sumbu Januari–Desember.</li></ul>
<h4>Definisi &amp; notasi</h4><p>YoY = ((Nilai_t − Nilai_{t−12}) / Nilai_{t−12}) × 100%; MoM = ((Nilai_t − Nilai_{t−1}) / Nilai_{t−1}) × 100%. YTD menjumlahkan metrik dari 1 Januari (atau awal tahun fiskal) hingga tanggal data terakhir.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk bisnis musiman Indonesia (ritel, perjalanan, FMCG), utamakan YoY alih-alih MoM. 2) Saat membandingkan bulan berjalan yang baru sampai tanggal 15, bandingkan dengan 15 hari pertama bulan/tahun sebelumnya (apple-to-apple). 3) Tampilkan keduanya: persentase perubahan dan selisih absolut (mis. '+12% | +Rp1,8 M'). 4) Beri tanda '(parsial)' bila periode belum tutup buku.</p>
<h4>Contoh &amp; latihan</h4><p>Omzet ritel pakaian pada Maret Rp12 miliar dan April (bertepatan Lebaran) Rp21 miliar (+75% MoM). Namun dibandingkan April tahun lalu (Rp22 miliar), pertumbuhan sebenarnya justru turun −4,5% YoY. Menyajikan MoM saja dapat menyesatkan evaluasi performa. Latihan: hitung MoM, YoY, dan selisih absolut untuk penjualan Mei sebesar Rp15,6 M bila April Rp14,0 M dan Mei tahun lalu Rp13,0 M.</p>
<h4>Batas Cakupan</h4><p>Implementasi rumus DAX time intelligence (SAMEPERIODLASTYEAR, TOTALYTD) dirinci pada Bab 14A.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk perhitungan DAX Bab 14A dan Table Calculation Tableau Bab 11D. Sumber: Wilke (2019, clauswilke.com/dataviz); Knaflic (2015).</p>
<h4>Kesalahan umum</h4><p>Membandingkan angka bulan berjalan yang baru berjalan 10 hari langsung dengan bulan sebelumnya yang penuh 30 hari sehingga grafik tampak anjlok −67%.</p>
</details>
<details>
<summary><h3>D. Running total dan rata-rata bergerak visual di BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan seri harian tipis dengan kurva rata-rata bergerak 7/30 hari atau akumulasi berjalan.</p>
<h4>Poin bahasan</h4><ul><li>Kapan memakai running total (target tahunan kumulatif, akumulasi pendaftar kampanye).</li><li>Rata-rata bergerak 7 hari (MA-7) untuk menghilangkan pola musiman Senin–Minggu.</li><li>Menempatkan titik harian asli sebagai latar abu tipis di belakang garis MA-7 tebal.</li><li>Peringatan jeda respons (lag) pada rata-rata bergerak jendela lebar (MA-30).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Moving Average jendela k hari (MA-k) merata-ratakan nilai k hari terakhir pada tiap titik tanggal. Running total menjumlahkan nilai secara kumulatif sejak awal periode analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Plot data harian asli dengan ketebalan 1 px atau opasitas 35%. 2) Tambahkan garis kedua MA-7 (untuk data harian berpola mingguan) atau MA-3 (untuk data bulanan) dengan warna aksen solid. 3) Cantumkan label eksplisit di legenda: 'Harian' dan 'Rata-rata 7 Hari'. 4) Pastikan jendela awal tidak menampilkan angka menyesatkan bila hari belum mencukupi.</p>
<h4>Contoh &amp; latihan</h4><p>Kunjungan harian portal layanan pelanggan selalu memuncak pada Senin (4.200 tiket) dan merendah pada Minggu (900 tiket). Dengan menambahkan garis MA-7 di atas batang harian transparan, terlihat bahwa rata-rata mingguan stabil naik dari 2.400 ke 2.850 tiket/hari (+18,8%) selama dua bulan. Latihan: pilih ukuran jendela moving average untuk data curah hujan harian dan data penjualan rumah bulanan beserta alasannya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penghalusan eksponensial (Holt-Winters) atau filter sinyal Kalman.</p>
<h4>Keterkaitan</h4><p>Diterapkan menggunakan WINDOW_AVG di Tableau (Bab 11D) dan pola DAX bergulir di Power BI (Bab 14A). Sumber: Wilke (2019, clauswilke.com/dataviz); Knaflic (2015).</p>
<h4>Kesalahan umum</h4><p>Menghapus sama sekali seri data harian di balik MA-7 sehingga lonjakan insiden satu hari besar ikut tersamar dan terlambat disadari.</p>
</details>
<details>
<summary><h3>E. Anotasi peristiwa bisnis pada sumbu waktu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menambahkan penanda peristiwa terukur (kampanye, gangguan sistem, kebijakan) langsung pada grafik garis.</p>
<h4>Poin bahasan</h4><ul><li>Jenis anotasi: garis vertikal bertanggal (reference line), pita rentang waktu (band), dan keterangan titik (callout).</li><li>Mengapa setiap anomali lebih dari ±20% pada grafik eksekutif sebaiknya diberi catatan penyebab.</li><li>Menyimpan tabel peristiwa bisnis terpisah agar anotasi dapat tampil otomatis dan dinamis.</li><li>Menjaga agar teks anotasi singkat (maksimal 6–8 kata) dan tidak menutupi garis data.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anotasi kontekstual adalah lapisan teks atau garis tipis yang mengaitkan perubahan data dengan peristiwa dunia nyata (misalnya 'Promo 11.11', 'Gangguan Gateway 3 Jam', atau 'Tarif Baru Berlaku').</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi 2–4 lonjakan/penurunan paling menonjol dalam rentang waktu. 2) Tempatkan garis vertikal putus-putus abu-abu dengan teks pendek di bagian atas grafik. 3) Hindari menumpuk lebih dari 5 anotasi dalam satu panel waktu. 4) Bila peristiwa bersifat berulang (libur nasional/maintenance), hubungkan ke tabel kalender khusus.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik pesanan makanan online menunjukkan dua lonjakan tajam pada Juni (+42%) dan Desember (+55%) serta satu penurunan tajam pada Agustus (−28%). Menambahkan tiga anotasi singkat ('Libur Sekolah', 'Perawatan Server 14 Agt', 'Promo Akhir Tahun') langsung menjawab pertanyaan direksi tanpa perlu membuka email terpisah. Latihan: siapkan kolom skema sederhana (Tanggal, Kategori_Event, Label_Singkat) untuk tabel anotasi pemasaran.</p>
<h4>Batas Cakupan</h4><p>Penataan visual anotasi sebagai bagian dari paparan cerita eksekutif dilanjutkan secara menyeluruh pada Bab 16C.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan deret waktu sebelum beralih ke hubungan dan distribusi pada Bab 5. Sumber: Wilke (2019, clauswilke.com/dataviz); Knaflic (2015).</p>
<h4>Kesalahan umum</h4><p>Menulis paragraf panjang tiga baris di tengah grafik yang justru menghalangi lintasan tren utama.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Visualisasi Hubungan, Distribusi, dan Matriks Kepadatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menampilkan korelasi dua atau lebih variabel, menangani ribuan titik tumpang tindih, membaca distribusi dengan box plot/histogram, serta menggunakan heatmap dan small multiples.</p>
<details>
<summary><h3>A. Scatter plot dan bubble chart untuk hubungan antar-variabel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun scatter plot berkuadran dan memahami batas aman penambahan ukuran/warna pada bubble chart.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan sumbu X (variabel pendorong/independen) dan Y (hasil/dependen).</li><li>Pembagian 4 kuadran memakai garis referensi rata-rata atau median.</li><li>Penskalaan ukuran gelembung berdasarkan luas (area), bukan jari-jari, agar tidak menipu.</li><li>Menandai 2–3 pencilan penting dengan label langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Scatter plot menempatkan setiap entitas sebagai satu titik pada koordinat Kartesius (x, y). Bubble chart menambahkan variabel ketiga lewat luas lingkaran dan opsional variabel keempat lewat warna kategori.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan tingkat detail (granularity) titik jelas, misalnya satu titik = satu cabang atau satu SKU. 2) Tambahkan garis referensi median/rata-rata untuk membentuk 4 kuadran bisnis (mis. 'Tinggi Volume – Margin Rendah'). 3) Bila mengode ukuran, verifikasi opsi scale by area. 4) Batasi jumlah gelembung berlabel pada maksimal 5 titik ekstrem.</p>
<h4>Contoh &amp; latihan</h4><p>120 SKU ritel diplot dengan sumbu X = Diskon Rata-rata (%) dan Y = Margin Bersih (%). Garis kuadran pada Diskon 15% dan Margin 20% langsung menyingkap 14 SKU yang masuk kuadran 'Diskon Tinggi – Margin Minus' untuk segera dievaluasi. Latihan: tentukan sumbu X, Y, ukuran, dan warna untuk mengevaluasi kinerja 40 agen penjual properti.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas regresi linear, korelasi Pearson/Spearman, atau uji p-value (dirujuk ke Buku 19–20).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat penanganan overplotting di Bab 5B dan aksi filter klik kuadran di Bab 12C. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Membiarkan kedua sumbu di-agregasi menjadi satu titik tunggal di Tableau/Power BI akibat lupa mematikan agregasi atau tidak memasukkan dimensi entitas ke detail.</p>
</details>
<details>
<summary><h3>B. Mengatasi overplotting: transparansi, jitter, dan binning</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi opasitas, jittering, atau agregasi bin saat scatter plot menjadi gumpalan pekat.</p>
<h4>Poin bahasan</h4><ul><li>Mengatur opasitas titik (mis. 15–30%) agar area padat otomatis tampak lebih gelap.</li><li>Menggunakan jittering ringan pada sumbu diskrit (mis. skor survei 1–5).</li><li>Mengubah ribuan titik menjadi matriks kepadatan 2D (density mark / hexagonal binning).</li><li>Menghindari lingkaran penuh besar dengan beralih ke bentuk titik kecil atau hollow circle.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Overplotting terjadi saat banyak titik menempati koordinat layar yang sama atau saling bertumpuk sehingga kepadatan sejati tidak terlihat. Jitter adalah pergeseran acak kecil untuk memisahkan titik identik.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Di bawah 200 titik: gunakan titik padat kecil ukuran 4–6 px. 2) Antara 200–2.000 titik: turunkan opasitas ke 20–40% atau pakai lingkaran berongga (outline saja). 3) Di atas 5.000 titik: aktifkan fitur Density/Heatmap mark atau agregasi bin 2D agar browser tetap cepat dan pola kepadatan jelas.</p>
<h4>Contoh &amp; latihan</h4><p>Plot 8.500 titik antara Lama Langganan (bulan) dan Jumlah Tiket Keluhan awalnya tampak seperti blok biru solid yang tidak informatif. Setelah opasitas diturunkan menjadi 15% dan ukuran titik diperkecil, terlihat konsentrasi pekat pada bulan ke-1 hingga ke-3 dengan 0–1 tiket, serta ekor panjang di atas 12 bulan. Latihan: pilih metode perbaikan untuk plot 25.000 data rating aplikasi (nilai bulat 1–5) terhadap waktu muat halaman.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teknik reduksi dimensi PCA/t-SNE atau algoritma clustering Python.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 5A dan langsung mengarah ke matriks kepadatan Bab 5C. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Menambahkan jitter terlalu besar sehingga nilai integer 3 terlihat berada lebih dekat ke 4 dan mengaburkan akurasi bacaan.</p>
</details>
<details>
<summary><h3>C. Heatmap dan highlight table untuk matriks padat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun matriks warna (heatmap/highlight table) dengan palet sekuensial yang jujur dan mudah dipindai.</p>
<h4>Poin bahasan</h4><ul><li>Struktur matriks 2 dimensi: contoh klasik Hari (Senin–Minggu) × Jam (00–23).</li><li>Perbedaan highlight table (angka + warna latar sel) vs heatmap murni (fokus pola warna).</li><li>Pemilihan palet satu rona sekuensial agar intensitas mencerminkan besaran nilai.</li><li>Pembersihan border sel agar blok klaster menonjol alami.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Heatmap mengode nilai numerik pada perpotongan dua dimensi kategorikal menggunakan kecerahan warna sel. Highlight table menambahkan angka tepat di dalam sel agar dapat dipakai untuk pengecekan nilai eksak.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan kedua sumbu memiliki urutan logis (hari berurutan atau kategori diurutkan menurut total). 2) Gunakan satu warna dasar dari putih/abu pucat (nilai rendah) ke biru tua (nilai tinggi). 3) Jika sel berisi nilai negatif dan positif, gunakan skala divergen berpusat pada 0. 4) Atur warna teks otomatis (hitam di sel terang, putih di sel gelap).</p>
<h4>Contoh &amp; latihan</h4><p>Tim customer service memetakan volume panggilan selama 7 hari × 24 jam (168 sel). Highlight table langsung memperlihatkan dua puncak sibuk: Senin pukul 09.00–11.00 (rata-rata 420 panggilan/jam) dan Rabu pukul 13.00–15.00 (380 panggilan/jam), menjadi dasar penjadwalan ulang shift staf. Latihan: sebutkan dua dimensi baris/kolom dan jenis palet warna untuk memantau rasio retur 12 kategori barang selama 12 bulan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas korelogram statistik matriks kovarians untuk pemodelan ML.</p>
<h4>Keterkaitan</h4><p>Menggunakan aturan palet aksesibel Bab 2E dan dapat diintegrasikan sebagai visual tooltip di Bab 8E. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Memakai teks hitam di atas latar biru tua atau merah gelap sehingga angka di sel puncak justru tidak terbaca.</p>
</details>
<details>
<summary><h3>D. Histogram dan box plot sebagai ringkasan sebaran di BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun histogram dengan lebar bin wajar dan box plot perbandingan antar-kelompok di perangkat BI.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa angka rata-rata saja dapat menipu pada data timpang (waktu kirim, nilai belanja, waktu tunggu).</li><li>Memilih lebar bin histogram agar tidak terlalu kasar atau terlalu bergerigi.</li><li>Anatomi box plot: median (Q2), rentang interkuartil (Q1–Q3), whisker, dan titik pencilan.</li><li>Menambahkan keterangan bahasa bisnis untuk pembaca eksekutif yang jarang membaca box plot.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Histogram mengelompokkan nilai kontinu ke dalam interval sama lebar (bin) dan menghitung frekuensinya. Box plot merangkum sebaran memakai lima angka (min/whisker bawah, Q1, median, Q3, maks/whisker atas).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Saat menampilkan waktu proses atau nominal transaksi, dampingi angka rata-rata dengan median atau histogram. 2) Coba beberapa ukuran bin (mis. lebar Rp50 ribu vs Rp100 ribu atau 10–20 bin total) hingga pola puncak utama stabil. 3) Pada box plot, beri label tooltip yang menyebutkan nilai Q1, Median, Q3, dan jumlah pencilan.</p>
<h4>Contoh &amp; latihan</h4><p>Rata-rata waktu pengiriman paket tercatat 2,9 hari, seolah memenuhi SLA 3 hari. Ketika ditampilkan dengan histogram bin 1 hari, terungkap 70% paket tiba dalam 1–2 hari, namun 14% paket meleset hingga 7–14 hari ke wilayah terpencil. Latihan: pilih lebar bin yang pas untuk menampilkan distribusi umur 4.000 pelanggan (rentang 18–68 tahun).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas uji normalitas, Q-Q plot, maupun rumus pendugaan densitas kernel (dirujuk ke Buku 18 dan Buku 22).</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 5C dan membantu verifikasi anomali pada studi kasus logistik Bab 18C. Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Memakai bin histogram terlalu lebar (mis. hanya 3 batang) sehingga pola bimodal (dua puncak kelompok pelanggan berbeda) tertutup rapat.</p>
</details>
<details>
<summary><h3>E. Small multiples untuk membandingkan banyak panel secara adil</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti spaghetti chart atau batang bertumpuk padat dengan small multiples bersumbu seragam.</p>
<h4>Poin bahasan</h4><ul><li>Konsep lattice/trellis: satu grafik sederhana diulang untuk setiap kategori (wilayah, produk, cabang).</li><li>Aturan kunci wajib: skala sumbu X dan Y harus terkunci sama (synchronized/fixed) antar-panel.</li><li>Posisi urutan panel berdasarkan total nilai atau tingkat pertumbuhan.</li><li>Menambahkan garis pembanding rata-rata global tipis di tiap panel mini.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Small multiples adalah rangkaian panel grafik berukuran sama yang memakai sumbu dan skala identik sehingga mata membandingkan pola lintas kategori secara paralel tanpa dibingungkan legenda panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Di Tableau, letakkan dimensi kategori pada baris/kolom (atau buat kisi baris-kolom dengan fungsi indeks INDEX()). 2) Di Power BI, gunakan properti Small multiples langsung pada visual garis/batang. 3) Matikan opsi sumbu independen kecuali tujuannya murni membandingkan bentuk internal. 4) Atur jumlah kolom kisi maksimal 3–4 agar muat di layar desktop.</p>
<h4>Contoh &amp; latihan</h4><p>Tren penjualan 9 provinsi selama 24 bulan sebelumnya sulit dibaca dalam satu grafik 9 garis. Diubah menjadi kisi 3×3 small multiples berskala 0–Rp5 miliar dengan garis rata-rata nasional abu-abu putus-putus, langsung terlihat 2 provinsi yang melampaui rata-rata dan 1 provinsi dengan penurunan musiman ganda. Latihan: rancang susunan kisi 2×3 untuk memantau konversi bulanan 6 kategori produk.</p>
<h4>Batas Cakupan</h4><p>Tidak cocok ketika jumlah kategori lebih dari 12–16 pada satu layar (gunakan filter Top N atau halaman terpisah).</p>
<h4>Keterkaitan</h4><p>Menyelesaikan kelemahan spaghetti chart (Bab 4A) dan stacked bar padat (Bab 3B). Sumber: Wilke (2019, clauswilke.com/dataviz); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan sumbu Y otomatis independen di tiap panel sehingga provinsi berpenjualan Rp200 juta tampak sama tingginya dengan provinsi Rp4 miliar.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Visualisasi Geospasial dan Peta Wilayah Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memetakan data spasial di perangkat BI secara jujur, khususnya menangani keragaman luas wilayah dan kepadatan penduduk antar-provinsi/kabupaten di Indonesia.</p>
<details>
<summary><h3>A. Kapan memakai peta versus grafik batang wilayah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menilai apakah informasi lokasi membantu pemahaman atau justru sebaiknya diganti dengan grafik batang horizontal terurut.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan peta hanya jika kedekatan spasial, koridor pengiriman, atau klaster pulau memberi makna baru.</li><li>Masalah klasik: ukuran pulau/provinsi besar (Papua, Kalimantan Tengah) mendominasi mata meski nilainya kecil.</li><li>Posisi DKI Jakarta dan DI Yogyakarta yang terlalu kecil di peta nasional sehingga sulit diklik.</li><li>Kombinasi efektif: peta ringkas sebagai filter interaktif yang didampingi grafik batang peringkat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bias luas geografis terjadi ketika mata mengira provinsi berarea darat besar memiliki kontribusi lebih besar dari provinsi padat berarea kecil seperti DKI Jakarta.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ajukan pertanyaan: apakah posisi lintang-bujur antar-wilayah memengaruhi keputusan? 2) Jika tujuannya hanya mencari Top 10 kota penjualan tertinggi, gunakan batang horizontal. 3) Jika tujuannya memantau sebaran cabang dan area kosong layanan, pakai peta berdampingan dengan batang peringkat. 4) Sediakan kontrol zoom/preset pulau (Sumatera, Jawa-Bali, dll.).</p>
<h4>Contoh &amp; latihan</h4><p>Pada peta Indonesia tanpa pendamping, penjualan DKI Jakarta Rp40 miliar tampak hanya sebagai titik kecil, sedangkan Kalimantan Utara Rp800 juta tampak sangat luas. Dengan menempatkan batang Top 10 di samping kiri peta, pembaca langsung mendapat peringkat presisi sekaligus sebaran kepulauan. Latihan: pilih peta atau batang untuk laporan peringkat skor kepuasan 38 provinsi di Indonesia.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas sistem informasi geografis profesional (ArcGIS/QGIS), proyeksi geodesi tingkat lanjut, atau pemetaan vektor satelit.</p>
<h4>Keterkaitan</h4><p>Menjadi gerbang pemilihan visual sebelum membahas choropleth (Bab 6B) dan normalisasi densitas (Bab 6C). Sumber: Wilke (2019, Bab 15: Geospatial Data, clauswilke.com/dataviz).</p>
<h4>Kesalahan umum</h4><p>Memasang peta dunia/Indonesia penuh layar sebagai pajangan visual padahal pengguna hanya ingin membaca angka 5 kota terbesar.</p>
</details>
<details>
<summary><h3>B. Choropleth map versus proportional symbol map</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan data yang tepat untuk peta choropleth (rasio/persentase) dari peta simbol proporsional (nilai absolut).</p>
<h4>Poin bahasan</h4><ul><li>Choropleth map: mewarnai poligon provinsi/kabupaten, wajib menggunakan nilai ternormalisasi (rasio, persen, per kapita).</li><li>Proportional symbol map: lingkaran dengan luas proporsional di titik kota/cabang, ideal untuk jumlah absolut (omzet, total cabang).</li><li>Batas jumlah kelas warna choropleth (4–6 tingkat atau kontinu halus).</li><li>Penggunaan tepi batas (border) putih tipis dan latar peta abu lembut (muted basemap).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Choropleth map mengode metrik lewat warna poligon wilayah; proportional symbol map mengode besaran lewat luas lingkaran di koordinat titik tengah wilayah atau lokasi gerai.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Cek satuan metrik: bila berupa hitungan mentah (Rp atau unit), pilih proportional symbol map. 2) Bila berupa tingkat/persentase (%, rasio per 1.000 penduduk), pilih choropleth map. 3) Redupkan latar peta (matikan nama jalan/ikon wisata yang tidak relevan). 4) Pastikan lingkaran besar diberi transparansi agar tidak menutupi kota tetangga di Jawa.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk memetakan total pasien rawat jalan (angka absolut), provinsi berpenduduk besar selalu berwarna paling gelap pada choropleth. Ketika diubah menjadi 'kunjungan per 1.000 penduduk' (rasio) di choropleth atau memakai lingkaran proporsional untuk angka absolut, pola pelayanan yang sebenarnya langsung tampak. Latihan: tentukan jenis peta untuk menampilkan (a) total gerai aktif dan (b) tingkat adopsi aplikasi per pengguna terdaftar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kartogram terdistorsi atau peta 3D ekstrusi poligon.</p>
<h4>Keterkaitan</h4><p>Berhubungan langsung dengan aturan normalisasi Bab 6C dan palet warna aksesibel Bab 2E. Sumber: Wilke (2019, Bab 15: Geospatial Data, clauswilke.com/dataviz).</p>
<h4>Kesalahan umum</h4><p>Memakai peta choropleth untuk nilai absolut penjualan sehingga hakikatnya hanya menampilkan ulang peta kepadatan penduduk Indonesia.</p>
</details>
<details>
<summary><h3>C. Normalisasi densitas dan skala perbandingan wilayah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menormalisasi metrik wilayah menggunakan pembagi yang relevan serta menangani pencilan nasional agar gradasi warna tetap informatif.</p>
<h4>Poin bahasan</h4><ul><li>Pembagi normalisasi umum: jumlah penduduk (per 1.000/100.000 jiwa), jumlah pelanggan aktif, atau jumlah cabang.</li><li>Penanganan skew ekstrem (DKI Jakarta sering 5×–10× lipat provinsi lain) dengan batas atas skala warna atau pengelompokan kuantil.</li><li>Menampilkan nilai absolut mentah di dalam tooltip meskipun peta diwarnai berdasarkan rasio.</li><li>Menjaga transparansi metode skala di legenda agar pembaca tidak keliru menafsirkan batas warna.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Normalisasi adalah pembagian nilai absolut suatu wilayah terhadap ukuran basis (populasi, luas, atau total target) agar wilayah kecil dan besar dapat dibandingkan secara setara.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung metrik rasio, misalnya Penetrasi = (Pelanggan Aktif / Total Penduduk Dewasa) × 100%. 2) Cek distribusi rasio di semua wilayah; bila satu wilayah membuat semua wilayah lain tampak seragam pucat, pertimbangkan skala persentil/kuantil atau pisahkan label pencilan. 3) Cantumkan rumus rasio di subjudul peta dan nilai mentahnya di tooltip.</p>
<h4>Contoh &amp; latihan</h4><p>Penjualan produk asuransi mikro di Jawa Barat mencapai 180.000 polis dan di Bali 35.000 polis. Setelah dinormalisasi per 10.000 penduduk dewasa, penetrasi Bali ternyata jauh lebih tinggi dibanding Jawa Barat. Normalisasi mengubah arah strategi ekspansi pemasaran. Latihan: usulkan penyebut normalisasi yang tepat untuk membandingkan tingkat kecelakaan kerja antar-cabang konstruksi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan spasial ekonometrika atau autokorelasi Moran's I.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 6B dan mencegah bias perbandingan pada studi kasus ritel Bab 18A. Sumber: Wilke (2019, Bab 15: Geospatial Data, clauswilke.com/dataviz).</p>
<h4>Kesalahan umum</h4><p>Memotong nilai maksimum legenda secara diam-diam tanpa mencantumkan tanda '+' (mis. '>20%') sehingga pembaca mengira nilainya seragam.</p>
</details>
<details>
<summary><h3>D. Lapisan peta ganda dan koordinat lintang-bujur presisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memadukan lapisan poligon dan titik koordinat (latitude/longitude) dalam satu peta BI tanpa membuat peta terlalu penuh.</p>
<h4>Poin bahasan</h4><ul><li>Format koordinat desimal (DD): contoh Jakarta −6,2088; 106,8456 (tanda minus untuk lintang selatan).</li><li>Pemanfaatan Map Layers di Tableau dan Azure Maps / Shapemap di Power BI.</li><li>Membedakan warna lapisan bawah (poligon pastel pucat) dan lapisan atas (titik tegas kecil).</li><li>Menghindari penumpukan lebih dari 2 lapisan aktif tanpa tombol nyala/mati.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Lapisan peta ganda (multi-layer map) menumpuk beberapa sumber geometri pada satu kanvas koordinat, misalnya poligon provinsi di bawah dan titik koordinat gudang/gerai di atas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Konversi koordinat derajat-menit-detik ke angka desimal bertipe numerik. 2) Validasi tanda negatif lintang Indonesia (sebagian besar berada di selatan khatulistiwa, sekitar −11° hingga +6° LU dan 95° hingga 141° BT). 3) Bangun lapisan poligon sebagai latar beropasitas 40–60%. 4) Tambahkan lapisan titik lokasi dengan batas warna kontras.</p>
<h4>Contoh &amp; latihan</h4><p>Tim logistik menumpuk lapisan poligon target volume per provinsi dengan lapisan 22 titik pusat sortir (hub) berukuran proporsional terhadap kapasitas harian. Peta memperlihatkan bahwa wilayah Sulawesi Tengah memiliki volume tinggi namun belum memiliki hub dalam radius 150 km. Latihan: periksa 4 baris koordinat salah input yang menempatkan gerai di Samudra Hindia atau di belahan bumi utara.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perhitungan routing jalan raya real-time atau integrasi Google Maps Directions API.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 6E untuk pemetaan nama wilayah administratif Indonesia. Sumber: Wilke (2019, Bab 15: Geospatial Data, clauswilke.com/dataviz).</p>
<h4>Kesalahan umum</h4><p>Lupa menambahkan tanda minus pada nilai latitude pulau Jawa/Bali/Nusa Tenggara sehingga titik gerai terlempar ke Filipina atau Laut Cina Selatan.</p>
</details>
<details>
<summary><h3>E. Standarisasi geocoding dan nama daerah Indonesia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatasi wilayah yang tidak terpetakan (unrecognized locations) dengan kode standar atau berkas GeoJSON/TopoJSON.</p>
<h4>Poin bahasan</h4><ul><li>Penyebab gagal geocoding: singkatan ('Jabar', 'Sumsel', 'DIY'), pemekaran provinsi baru (Papua Selatan/Tengah/Pegunungan/Barat Daya), dan perbedaan ejaan Bahasa Indonesia vs Inggris.</li><li>Pemanfaatan kode wilayah Kemendagri/BPS atau tabel pemetaan (lookup table) kanonis.</li><li>Penggunaan berkas GeoJSON/Shapefile kustom untuk batas kecamatan atau kelurahan.</li><li>Pengecekan jumlah 'unknown' di pojok kanan bawah Tableau atau log lokasi Power BI.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Geocoding adalah proses menerjemahkan nama lokasi teks menjadi koordinat atau poligon peta. Tabel lookup kanonis memetakan variasi penulisan internal ke satu nama/kode resmi yang dikenali perangkat BI.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ekspor daftar unik nama wilayah dari data transaksi. 2) Buat tabel pemetaan: [Nama_Mentah] → [Nama_Resmi_BPS] → [Kode_ISO/Kemendagri] → [Lat, Lon]. 3) Gabungkan tabel pemetaan ini pada model data (Bab 9). 4) Untuk tingkat kabupaten/kecamatan atau provinsi hasil pemekaran baru, gunakan berkas TopoJSON/GeoJSON ringan (<2 MB agar tidak membebani browser).</p>
<h4>Contoh &amp; latihan</h4><p>Saat memuat penjualan 38 provinsi, 6 wilayah gagal tampil di peta karena tertulis 'DKI', 'DI. Yogyakarta', 'Kep. Riau', 'Babel', 'Sumut', dan 'Sulsel'. Setelah dihubungkan ke tabel lookup standar plus koordinat 4 provinsi baru di Papua, tingkat keterpetakan naik dari 84% menjadi 100%. Latihan: tulis tabel pemetaan sederhana untuk 5 variasi ejaan kota/kabupaten yang sering tertukar (mis. Kota Bandung vs Kabupaten Bandung).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemeliharaan basis data spasial PostGIS berskala besar.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan arsitektur dashboard lengkap pada Bab 7. Sumber: Wilke (2019, Bab 15: Geospatial Data, clauswilke.com/dataviz).</p>
<h4>Kesalahan umum</h4><p>Membiarkan peringatan '6 unknown locations' terabaikan sehingga kota besar seperti Medan atau Bandung hilang diam-diam dari peta nasional.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Arsitektur Dashboard Eksekutif, Taktis, dan Analitis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengatur cara menyusun beberapa grafik dan KPI menjadi satu halaman dashboard yang runtut, hemat ruang, dan selaras dengan tingkat keputusan penggunanya.</p>
<details>
<summary><h3>A. Klasifikasi dashboard eksekutif, taktis, dan analitis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan arsitektur layar untuk jajaran direksi, manajer lini, dan analis data tanpa mencampurkan ketiganya.</p>
<h4>Poin bahasan</h4><ul><li>Dashboard eksekutif: 1 layar, 3–5 KPI strategis, tren agregat bulanan/kuartalan, filter minimal.</li><li>Dashboard taktis/manajerial: pemantauan harian/mingguan, perbandingan antar-cabang/tim, dan celah target.</li><li>Dashboard analitis: eksplorasi mandiri dengan filter lintas dimensi, tabel detail, dan drill-through.</li><li>Pembedaan dari dashboard pemantauan server real-time (Grafana/Datadog) yang dibahas pada Buku 27.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dashboard strategis/eksekutif berfokus pada kesehatan bisnis jangka menengah tanpa interaksi rumit; dashboard analitis menyediakan kontrol parameter dan rincian baris untuk penyelidikan akar masalah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan satu tipe utama untuk setiap halaman tab. 2) Jika satu audiens membutuhkan ringkasan dan detail, pisahkan ke Halaman 1 (Ringkasan) dan Halaman 2 (Rincian). 3) Sesuaikan ukuran font dan jumlah visual agar muat di resolusi standar 1366×768 atau 1920×1080 tanpa scroll berlebih.</p>
<h4>Contoh &amp; latihan</h4><p>Direktur Keuangan cukup membuka halaman Eksekutif berisi Laba Bersih, Arus Kas Operasi, dan Rasio Biaya terhadap Pendapatan (refresh mingguan). Manajer Cabang membuka halaman Taktis dengan perbandingan pencapaian harian 18 toko. Latihan: klasifikasikan 5 kebutuhan laporan perusahaan ritel ke dalam tiga kategori dashboard ini.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas dashboard operasional SRE, alert rule, SLO, atau status page (dibahas pada Buku 27).</p>
<h4>Keterkaitan</h4><p>Mengembangkan pembedaan awal di Bab 1A ke tata letak kisi Bab 7B. Sumber: Few (2013, Information Dashboard Design); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Menjejalkan tampilan eksekutif, daftar transaksi harian 500 baris, dan 12 slicer di satu halaman panjang yang harus digulir 4 layar ke bawah.</p>
</details>
<details>
<summary><h3>B. Pola pandang Z dan F serta tata letak kisi (grid)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun tata letak dashboard berbasis kisi konsisten yang mengikuti alur baca kiri-atas ke kanan-bawah.</p>
<h4>Poin bahasan</h4><ul><li>Titik berat kiri-atas untuk kartu KPI utama atau kesimpulan periode berjalan.</li><li>Pola F untuk daftar/laporan berbasis teks dan tabel; pola Z untuk ringkasan visual dengan 4 zona.</li><li>Sistem kisi 12 kolom dengan margin seragam (16–24 px) dan jarak antar-kartu konsisten (12–16 px).</li><li>Penempatan bilah filter di sisi atas horizontal (ringkas) atau panel kiri yang dapat disembunyikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pola baca Z/F menggambarkan lintasan mata pengguna berbahasa kiri-ke-kanan saat memindai layar baru. Tata letak kisi (grid) menyelaraskan tepi kiri, kanan, atas, dan bawah semua elemen visual agar layar tampak rapi dan terpercaya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bagi kanvas 1280×720 px menjadi 3 baris utama: Header + Filter (90 px), Baris Kartu KPI (110 px), serta Zona Visual Utama + Detail (520 px). 2) Letakkan KPI terpenting di kuadran kiri atas. 3) Tempatkan grafik tren utama di tengah/atas dan rincian pemecahan kategori di baris bawah. 4) Sejajarkan seluruh tepi kotak menggunakan fitur grid/snap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kanvas 1280×720 px, baris atas memuat 4 kartu KPI masing-masing selebar 290 px (celah 16 px). Baris tengah memuat tren penjualan 12 bulan (lebar 60%) dan grafik batang wilayah (lebar 40%). Seluruh elemen terbaca dalam satu bingkai laptop tanpa gulir vertikal. Latihan: gambar sketsa wireframe 3 baris untuk dashboard pemantauan rekrutmen HR.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas prinsip desain aplikasi mobile native atau tata letak responsif CSS/HTML kompleks.</p>
<h4>Keterkaitan</h4><p>Menyambung prinsip kerapian Bab 2C dan menjadi acuan pembuatan kontainer Tableau Bab 12D. Sumber: Few (2013, Information Dashboard Design); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Membuat ukuran kotak grafik acak tidak sejajar dengan celah pinggir berbeda-beda sehingga layar terasa miring dan kurang profesional.</p>
</details>
<details>
<summary><h3>C. Hierarki kartu KPI: nilai, delta, sparkline, dan target</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun kartu KPI informatif yang menggabungkan nilai utama, pembanding periode, sparkline tren mini, dan status target.</p>
<h4>Poin bahasan</h4><ul><li>Anatomi 4 elemen kartu KPI: judul singkat + satuan, angka besar (bold), delta pembanding (YoY/target), dan tren mini.</li><li>Skala tipografi: angka utama 2,5–3× lebih besar dari teks label dan catatan delta.</li><li>Penggunaan panah ▲/▼ dan teks 'vs target' agar tidak bergantung pada warna saja.</li><li>Membatasi satu baris maksimal 4–5 kartu KPI agar tidak memenuhi separuh layar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Delta adalah selisih absolut atau persentase antara nilai aktual dan pembanding (target atau periode sebelumnya). Sparkline adalah grafik garis mini tanpa sumbu yang menunjukkan arah pergerakan terkini.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tampilkan label ringkas dengan satuan jelas (mis. 'Pendapatan Bersih (Rp)'). 2) Cetak angka aktual dengan format mudah baca (mis. 'Rp14,2 M', bukan 'Rp14.238.912.400'). 3) Di bawahnya, tampilkan satu baris konteks ('▲ +8,4% YoY | Target: 96%'). 4) Opsional: tambahkan sparkline 12 minggu terakhir.</p>
<h4>Contoh &amp; latihan</h4><p>Kartu KPI 'Total Pesanan' yang hanya menulis '18.420' memaksa penonton bertanya apakah angka itu naik atau turun. Setelah ditingkatkan menjadi '18.420 pesanan | ▲ +12,6% vs bulan lalu (16.360) | 102% target', status kinerja terbaca dalam satu detik. Latihan: rancang teks isi 4 kartu KPI untuk layanan pengiriman paket ekspres.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas metode penetapan Balanced Scorecard atau OKR tingkat korporat.</p>
<h4>Keterkaitan</h4><p>Melengkapi bullet chart (Bab 3C) dan aturan perbandingan periode (Bab 4C). Sumber: Few (2013, Information Dashboard Design); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Menampilkan 10 digit angka penuh tanpa pembulatan ribuan/jutaan/miliaran sehingga teks terpotong titik-titik (...) di layar laptop kecil.</p>
</details>
<details>
<summary><h3>D. Manajemen ruang kosong dan kepadatan informasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengelola margin, padding dalam kartu, dan batas jumlah visual agar pengguna tidak kelelahan visual.</p>
<h4>Poin bahasan</h4><ul><li>Ruang kosong (whitespace) sebagai pemisah logis tanpa perlu menambahkan garis batas hitam di setiap kotak.</li><li>Aturan praktis: 5–7 visual per halaman ringkasan dengan minimal 20–30% area napas visual.</li><li>Menghindari penumpukan teks catatan panjang di bawah setiap grafik.</li><li>Penggunaan kontras warna latar kanvas abu sangat muda (#F5F7FA) dan kartu putih (#FFFFFF).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kepadatan informasi (information density) mengukur seberapa banyak metrik berbeda ditampilkan per area layar. Padding adalah jarak kosong antara isi grafik/teks dan tepi kartunya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan warna latar belakang kanvas lembut dan letakkan tiap grafik di dalam kartu putih tanpa border gelap. 2) Beri padding internal 12–16 px di semua sisi kartu. 3) Bila grafik terasa sempit atau judul sumbu terpotong, pindahkan satu visual ke halaman kedua daripada mengecilkan ukuran huruf di bawah 9–10 pt.</p>
<h4>Contoh &amp; latihan</h4><p>Satu halaman Power BI berisi 11 visual ukuran kecil dengan huruf sumbu 7 pt membuat pengguna Zoom kerap salah membaca angka. Setelah dipecah menjadi Halaman 1 (Ringkasan: 4 KPI + 2 grafik besar) dan Halaman 2 (Rincian Produk: 3 visual), keterbacaan meningkat nyata. Latihan: lakukan evaluasi tiga elemen yang paling layak dipindah ke tab rincian pada dashboard penuh 10 grafik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perancangan tipografi cetak majalah atau desain infografis poster statis.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan tata letak kisi Bab 7B dan mendasari navigasi bertahap Bab 7E. Sumber: Few (2013, Information Dashboard Design); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Mengecilkan seluruh margin ke 0 px dan memenuhi 100% piksel kanvas karena mengira ruang kosong adalah 'pemborosan layar'.</p>
</details>
<details>
<summary><h3>E. Prinsip progressive disclosure: ringkasan menuju detail</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang alur klik bertahap dari KPI nasional ke wilayah, cabang, hingga baris transaksi.</p>
<h4>Poin bahasan</h4><ul><li>Tiga lapisan standar: Ikhtisar (Ringkasan Eksekutif) → Diagnostik (Tren & Perbandingan) → Operasional (Tabel Detail).</li><li>Mekanisme pengungkapan bertahap: drill-down hierarki, drill-through halaman, panel tooltip visual, dan tab navigasi.</li><li>Menempatkan tombol panduan singkat 'Klik batang untuk melihat detail cabang' tanpa memenuhi layar.</li><li>Memastikan selalu ada tombol 'Kembali / Reset Filter' yang mudah ditemukan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Progressive disclosure adalah strategi desain antarmuka analitis yang menunda penyajian rincian kompleks ke interaksi berikutnya sehingga tampilan pembuka tetap ringan dan fokus.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun navigasi 3 tab dengan nama jelas: '1. Ringkasan', '2. Analisis Tren', '3. Daftar Detail'. 2) Kunci tab pertama bebas dari tabel mentah lebih dari 10 baris. 3) Aktifkan klik silang atau drill-through dari visual utama ke tab rincian. 4) Sediakan tombol reset filter di pojok kanan atas.</p>
<h4>Contoh &amp; latihan</h4><p>Manajer regional melihat penurunan omzet di Jawa Tengah (−14%) pada Tab 1, lalu mengklik kanan bar Jawa Tengah → Drill-through ke Tab 3 untuk melihat daftar 12 toko yang mengalami kekosongan stok serta tombol kembali ke Ringkasan. Latihan: rancang alur 3 langkah progressive disclosure untuk memantau keluhan pelanggan aplikasi bank digital.</p>
<h4>Batas Cakupan</h4><p>Detail teknis pembangunan tombol dan Bookmark Power BI dibahas di Bab 14C dan Dashboard Actions Tableau di Bab 12C.</p>
<h4>Keterkaitan</h4><p>Menjembatani struktur dashboard Bab 7 dengan teknik interaktivitas Bab 8. Sumber: Few (2013, Information Dashboard Design); Munzner (2014).</p>
<h4>Kesalahan umum</h4><p>Memasang interaksi tersembunyi tanpa petunjuk apa pun sehingga pengguna baru tidak sadar bahwa grafik bisa diklik.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Desain Interaktivitas, Filter, Parameter, dan Aksi Dashboard</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah komponen kontrol pengguna agar eksplorasi data di dashboard terasa responsif, konsisten, dan tidak menjebak pembaca dalam status filter membingungkan.</p>
<details>
<summary><h3>A. Filter konteks, global, lokal, dan hierarki lingkup</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan cakupan filter halaman, filter satu visual, dan filter global serta menampilkannya secara jelas.</p>
<h4>Poin bahasan</h4><ul><li>Lingkup filter: satu visual, satu halaman, seluruh workbook/laporan, dan filter konteks (sebelum perhitungan Top N/LOD).</li><li>Mengapa filter tersembunyi yang terlupa sering memicu salah paham angka di rapat.</li><li>Opsi pengurutan filter: rentang tanggal, pilihan tunggal (radio) vs pilihan ganda (dropdown checkbox).</li><li>Menampilkan ringkasan filter aktif di header (mis. 'Menampilkan: Q3 2026 | Semua Wilayah').</li></ul>
<h4>Definisi &amp; notasi</h4><p>Filter global berlaku lintas seluruh halaman laporan; filter lokal hanya menyaring satu grafik tertentu; filter konteks (Tableau) dievaluasi lebih awal untuk membatasi himpunan data sebelum filter Top N atau ekspresi FIXED dijalankan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Batasi filter aktif yang terlihat di layar maksimal 3–5 kontrol utama (Tanggal, Wilayah, Kanal). 2) Gunakan mode dropdown untuk kategori >5 item dan tombol/radio untuk 2–4 item. 3) Tambahkan label dinamis yang memperlihatkan nilai filter saat ini. 4) Sinkronkan hanya filter yang memang logis berlaku di halaman tujuan.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik Top 10 Produk di bulan Agustus hanya menampilkan 4 produk karena filter Wilayah diterapkan sebagai dimension filter biasa setelah Top 10 global dihitung. Mengubah filter Wilayah menjadi Context Filter memastikan Tableau selalu menghitung 10 produk teratas khusus di wilayah terpilih. Latihan: tentukan lingkup filter (global vs lokal) untuk dashboard penjualan berisi tab Ringkasan Nasional dan tab Perbandingan Cabang.</p>
<h4>Batas Cakupan</h4><p>Urutan eksekusi internal Tableau (Order of Operations) dirinci secara teknis pada Bab 12B.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 7E dan langsung mendukung sinkronisasi slicer Bab 8B. Sumber: Munzner (2014); Tableau Help (Calculated Fields).</p>
<h4>Kesalahan umum</h4><p>Membiarkan filter 'Hanya Cabang Jakarta' aktif secara diam-diam saat ekspor PDF laporan nasional sehingga angka nasional tampak jauh di bawah target.</p>
</details>
<details>
<summary><h3>B. Slicer, sinkronisasi antar-halaman, dan panel filter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menata slicer yang rapi, menyinkronkan pilihan antar-halaman, dan membangun panel filter lipat untuk menghemat ruang.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan bilah slicer horizontal atas, panel kiri tetap, dan panel filter pop-up (collapsible).</li><li>Sinkronisasi slicer lintas halaman di Power BI (Sync slicers) dan Apply to Worksheets di Tableau.</li><li>Pencegahan slicer terlalu banyak yang memperlambat waktu muat kueri (mis. slicer pencarian teks panjang).</li><li>Menambahkan fitur 'Tombol Apply' agar kueri berat tidak berjalan setiap kali satu kotak dicentang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Slicer adalah komponen visual kontrol filter di atas kanvas. Sinkronisasi slicer memastikan pilihan 'Tahun = 2026' di Halaman 1 otomatis berlaku ketika pengguna berpindah ke Halaman 2.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Kelompokkan semua slicer dalam satu zona warna latar berbeda (mis. abu lembut). 2) Aktifkan opsi Search pada dropdown >10 item. 3) Sinkronkan hanya filter dimensi utama (Tahun, Wilayah, Unit Bisnis). 4) Untuk sumber DirectQuery lambat, aktifkan tombol Apply all slicers agar seluruh pilihan dikirim dalam satu kueri.</p>
<h4>Contoh &amp; latihan</h4><p>Pada laporan eksekutif 4 halaman, pilihan 'Kuartal = Q2 2026' disinkronkan di seluruh halaman, sementara filter 'Tipe Keluhan' dibiarkan lokal khusus di Halaman 4 (Layanan Pelanggan). Pengambilan keputusan berjalan mulus tanpa menyaring habis halaman Keuangan. Latihan: pilih jenis kontrol (dropdown, tile, date range) untuk 4 kolom filter dengan kardinalitas 2, 5, 38, dan 365 nilai unik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuatan visual kustom berbasis React/TypeScript di Power BI.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 8A dan dilengkapi aksi Bookmark Power BI pada Bab 14C. Sumber: Munzner (2014); Tableau Help (Calculated Fields).</p>
<h4>Kesalahan umum</h4><p>Menampilkan 8 kotak daftar panjang secara terbuka yang memakan 35% lebar layar sehingga grafik utama terjepit kecil.</p>
</details>
<details>
<summary><h3>C. Parameter dinamis: skenario what-if dan Top N</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang parameter interaktif untuk pemilih Top N, pengganti metrik (Omzet/Unit/Margin), dan simulasi kenaikan persen sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan parameter (input tunggal skalar dari pengguna) dengan filter (pemilihan baris data).</li><li>Tiga kasus pakai paling populer: Top N dinamis (5/10/20), pengganti metrik pada satu grafik, dan slider simulasi what-if.</li><li>Menghubungkan parameter ke Calculated Field (Tableau) atau Measure DAX (Power BI).</li><li>Menjaga rentang input slider masuk akal beserta nilai default aman.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameter adalah variabel input independen yang dapat diubah pengguna di layar (angka, daftar teks, tanggal) untuk mengubah logika perhitungan atau tampilan grafik tanpa memodifikasi struktur data sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buat parameter (mis. p_TopN bernilai bulat 5, 10, 15, 20 dengan default 10). 2) Buat perhitungan filter atau rank yang membandingkan RANK <= p_TopN. 3) Untuk what-if harga/diskon, buat parameter persen −20% hingga +20% (kenaikan 1%) dan kalikan pada metrik proyeksi: Omzet_Simulasi = Omzet * (1 + p_Kenaikan). 4) Tampilkan kontrol parameter di dekat grafik yang dikendalikannya.</p>
<h4>Contoh &amp; latihan</h4><p>Manajer pemasaran dapat menggeser slider simulasi diskon dari 0% ke 15% pada dashboard ritel untuk langsung melihat estimasi perubahan margin kotor dari Rp3,2 miliar menjadi Rp2,72 miliar sebelum promo disetujui. Latihan: rancang daftar parameter untuk beralih antara metrik 'Jumlah Pesanan', 'Omzet Bersih', dan 'Rata-rata Nilai Keranjang'.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas simulasi Monte Carlo probabilistik (dirujuk ke Buku 23) atau optimasi riset operasi.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar implementasi parameter Tableau (Bab 11E) dan Field Parameters Power BI (Bab 14B). Sumber: Munzner (2014); Tableau Help (Calculated Fields).</p>
<h4>Kesalahan umum</h4><p>Membuat parameter baru lalu lupa memasukkannya ke satu pun rumus atau filter sehingga mengubah nilainya tidak memberi efek apa pun pada layar.</p>
</details>
<details>
<summary><h3>D. Drill-down hierarki dan drill-through lintas halaman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun hierarki waktu/lokasi/produk yang intuitif serta halaman drill-through khusus profil entitas.</p>
<h4>Poin bahasan</h4><ul><li>Hierarki umum: Tahun → Kuartal → Bulan → Tanggal; Nasional → Pulau → Provinsi → Kota; Divisi → Kategori → SKU.</li><li>Perbedaan drill-down (memperdalam di visual yang sama) dengan drill-through (pindah ke tab detail membawa konteks baris).</li><li>Penanganan konteks tanggal saat pengguna menekan tombol Expand all down.</li><li>Menambahkan tombol 'Kembali' otomatis di sudut kiri atas halaman drill-through.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Drill-down memperdalam tingkat agregasi di dalam satu grafik; drill-through memindahkan pengguna ke halaman terpisah yang sudah tersaring khusus untuk satu nilai entitas (misalnya satu ID cabang atau pelanggan).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun urutan hierarki dari tingkat paling umum ke paling rinci di panel model data. 2) Untuk Power BI, tambahkan bidang penghubung (mis. Kode_Cabang) ke kotak Drill through di halaman tujuan. 3) Tambahkan judul dinamis di halaman tujuan: 'Profil Kinerja: ' &amp; SELECTEDVALUE(Cabang). 4) Uji navigasi bolak-balik sebagai pengguna biasa.</p>
<h4>Contoh &amp; latihan</h4><p>Pada halaman Ringkasan, pengguna melihat 12 cabang. Klik kanan 'Cabang Medan' → Drill-through → membuka halaman 'Detail Cabang' berisi histori 12 bulan Medan, 5 produk terlaris di Medan, dan daftar target tenaga jualnya. Latihan: definisikan dua hierarki 4 tingkat untuk data klaim asuransi kesehatan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penulisan SQL CTE/window function untuk query drill-down (dirujuk ke Buku 25).</p>
<h4>Keterkaitan</h4><p>Menyambung prinsip progressive disclosure Bab 7E dan fitur tindakan Tableau Bab 12C. Sumber: Munzner (2014); Tableau Help (Calculated Fields).</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan halaman drill-through tanpa menyediakan tombol 'Kembali' atau petunjuk bahwa klik kanan diperlukan.</p>
</details>
<details>
<summary><h3>E. Tooltip kustom dan visual di dalam tooltip (viz in tooltip)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun tooltip naratif yang rapi dan menyisipkan grafik mini (viz in tooltip) yang cepat dimuat.</p>
<h4>Poin bahasan</h4><ul><li>Membersihkan tooltip bawaan dari nama kolom teknis seperti SUM(rev_net_idr).</li><li>Menulis teks tooltip natural: 'Pada Maret 2026, Jakarta menyumbang Rp4,2 M (28% total)'.</li><li>Menyisipkan grafik mini (mis. tren 6 bulan atau komposisi 3 kanal) di dalam tooltip.</li><li>Menjaga batas ukuran dan kecepatan kueri tooltip agar tidak terasa macet saat menggeser kursor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tooltip adalah kotak informasi melayang yang muncul saat kursor diarahkan (hover) ke mark grafik. Viz in tooltip menyematkan lembar visual mini yang otomatis tersaring ke titik yang disentuh kursor.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hapus kolom teknis duplikat dari tooltip bawaan dan perbaiki format satuan (Rp, %, koma desimal). 2) Atur teks kunci dalam huruf tebal dan konteks pendukung dalam abu gelap. 3) Bila menambahkan grafik mini di tooltip, batasi pada 1 visual sederhana tanpa filter rumit. 4) Ingat: pengguna ponsel/cetak PDF tidak bisa melihat hover sehingga info kritis tetap wajib tampak di kanvas.</p>
<h4>Contoh &amp; latihan</h4><p>Saat mengarahkan kursor ke titik kota Surabaya pada peta Indonesia, tooltip menampilkan: 'Surabaya — Omzet Rp3,1 M (+14% YoY)', diikuti grafik batang mini 4 kategori produk teratas Surabaya. Latihan: tulis ulang tooltip mentah bawaan (Region: JBT; SUM(Sales): 4250000000; AVG(Discount): 0.124) menjadi kalimat bersih berbahasa Indonesia.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas animasi tooltip kustom CSS/JavaScript.</p>
<h4>Keterkaitan</h4><p>Melengkapi peta Bab 6 dan scatter plot Bab 5A untuk menampilkan rincian tanpa memadati kanvas. Sumber: Munzner (2014); Tableau Help (Calculated Fields).</p>
<h4>Kesalahan umum</h4><p>Menyembunyikan angka utama satu-satunya hanya di dalam tooltip sehingga saat laporan diekspor ke PDF untuk rapat direksi, angka itu hilang.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Model Data untuk BI: Skema Bintang dan Relasi di Layar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa pemodelan tabel yang rapi (star schema) adalah fondasi kecepatan, kesederhanaan rumus, dan keakuratan angka pada Tableau serta Power BI.</p>
<details>
<summary><h3>A. Memisahkan tabel fakta dan tabel dimensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan kolom sumber menjadi tabel fakta (transaksi/ukuran) dan tabel dimensi (atribut filter/deskripsi).</p>
<h4>Poin bahasan</h4><ul><li>Ciri tabel fakta: baris berjumlah jutaan, berisi angka metrik (jumlah, nilai Rp, durasi) dan kunci asing.</li><li>Ciri tabel dimensi: baris jauh lebih sedikit, berisi atribut teks penjelas (nama produk, kota, segmen, tanggal).</li><li>Mengapa satu tabel datar raksasa boros memori dan memperlambat penyaringan teks berulang.</li><li>Aturan: gunakan kolom dari tabel dimensi untuk filter/sumbu, dan ukuran dari tabel fakta untuk agregasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel fakta mencatat kejadian bisnis terukur pada suatu tingkat detail (grain), misalnya satu baris = satu item pesanan. Tabel dimensi menyimpan konteks deskriptif seperti Produk, Pelanggan, Cabang, dan Tanggal. Referensi resmi: Microsoft Learn Star Schema.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Nyatakan grain tabel fakta dalam satu kalimat tegas (mis. '1 baris = 1 transaksi kasir per SKU'). 2) Pindahkan atribut yang berulang (nama kategori, nama daerah, manajer wilayah) ke tabel dimensi terpisah dengan kunci unik. 3) Sembunyikan kolom kunci asing di sisi tabel fakta agar pengguna bisnis tidak salah menyeretnya ke grafik.</p>
<h4>Contoh &amp; latihan</h4><p>Satu file CSV penjualan berisi 5 juta baris dengan kolom teks Nama_Cabang, Kota, Provinsi, dan Nama_Manajer yang diulang jutaan kali (ukuran 820 MB). Setelah dipecah menjadi Fakta_Penjualan (hanya ID_Cabang + angka) dan Dim_Cabang (40 baris), ukuran model menyusut drastis dan filter menjadi jauh lebih cepat. Latihan: kelompokkan 10 kolom data pengiriman paket ke dalam tabel fakta dan dimensi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perancangan skema OLTP ternormalisasi 3NF atau desain partisi fisik Data Warehouse (dirujuk ke Buku 01–06 dan Buku 15).</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat langsung skema bintang Bab 9B dan penulisan DAX Bab 13. Sumber: Microsoft Learn (Understand star schema for Power BI).</p>
<h4>Kesalahan umum</h4><p>Menumpuk transaksi penjualan dan data target bulanan dalam satu tabel sehingga nilai target terduplikasi pada setiap baris transaksi.</p>
</details>
<details>
<summary><h3>B. Skema bintang (star schema) versus snowflake</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun skema bintang di lapisan semantik BI dan memahami kapan rantai snowflake perlu diratakan.</p>
<h4>Poin bahasan</h4><ul><li>Anatomi star schema: satu tabel fakta di tengah dikelilingi tabel dimensi datar satu lompatan (1-hop).</li><li>Mengapa snowflake (Dim_Produk → Dim_Subkategori → Dim_Kategori) menambah beban join dan memperpanjang rumus.</li><li>Pengecualian praktis: skema galaksi (dua tabel fakta berbagi dimensi yang sama, mis. Penjualan dan Target).</li><li>Penggunaan Relationships di Tableau (noodle) vs Physical Joins.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Star schema menghubungkan tabel dimensi langsung ke tabel fakta tanpa rantai dimensi berlapis. Snowflake memecah tabel dimensi menjadi beberapa tabel berantai yang lebih efisien di OLTP namun kurang optimal untuk performa pelaporan BI.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pada Power Query/Tableau Prep, gabungkan (flatten) tabel Subkategori dan Kategori ke dalam satu Dim_Produk. 2) Hubungkan setiap Dim_* langsung ke Fakta_* dengan tepat satu relasi. 3) Bila memiliki dua tabel fakta (Fakta_Jual dan Fakta_Target), hubungkan keduanya ke dimensi bersama (Dim_Tanggal, Dim_Cabang) agar tidak pernah menjalin relasi langsung antar-tabel fakta.</p>
<h4>Contoh &amp; latihan</h4><p>Tim BI menggabungkan 3 tabel berantai (Produk → Merek → Kategori) menjadi satu Dim_Produk datar berisi 1.200 baris. Jumlah join turun dari 3 menjadi 1 dan rumus DAX menjadi lebih singkat serta cepat dirender. Latihan: gambar skema bintang sederhana untuk menggabungkan Fakta_Transaksi dan Fakta_Retur yang berbagi Dim_Tanggal dan Dim_Toko.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan Data Vault untuk gudang data enterprise berskala petabyte.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 9A dan menjadi fondasi kardinalitas relasi Bab 9C. Sumber: Microsoft Learn (Understand star schema for Power BI).</p>
<h4>Kesalahan umum</h4><p>Membuat relasi langsung many-to-many antara dua tabel transaksi harian sehingga total omzet dan retur saling berlipat ganda.</p>
</details>
<details>
<summary><h3>C. Kardinalitas satu-ke-banyak dan arah filter silang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kardinalitas 1:* serta menjaga arah filter satu arah (single direction) dari dimensi ke fakta.</p>
<h4>Poin bahasan</h4><ul><li>Arti kardinalitas 1:* (satu kunci unik di dimensi cocok ke banyak baris di fakta).</li><li>Bahaya duplikasi kunci di sisi dimensi (fan-out/join explosion) dan celah nilai tak cocok (orphaned keys).</li><li>Mengapa arah filter tunggal (Dimensi → Fakta) adalah standar aman dan cepat dibanding dua arah (both directions).</li><li>Penanganan ambiguitas jalur ganda (ambiguous path) dalam model dengan banyak tabel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kardinalitas menentukan rasio pencocokan baris antar-tabel. Cross-filter direction menentukan apakah pilihan filter pada satu tabel ikut menyaring tabel pasangannya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Verifikasi keunikan kunci di tabel dimensi sebelum membuat relasi (jumlah baris = jumlah nilai unik kunci). 2) Atur relasi Dim[ID] (1) → Fakta[ID] (*) dengan arah filter Single. 3) Hindari mengaktifkan Both secara global kecuali untuk skenario spesifik teruji (mis. jembatan RLS di Bab 17B). 4) Uji total SUM metrik sebelum dan sesudah relasi dihubungkan.</p>
<h4>Contoh &amp; latihan</h4><p>Setelah relasi Dim_Produk dihubungkan ke Fakta_Penjualan, total omzet tiba-tiba naik dari Rp10 M menjadi Rp11,2 M. Audit menemukan 18 kode produk ganda di Dim_Produk (karena perubahan nama kategori). Menghapus duplikat mengembalikan angka tepat ke Rp10 M. Latihan: jelaskan risiko jika Dim_Pelanggan dan Dim_Cabang keduanya dihubungkan dua arah ke Fakta_Penjualan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori aljabar relasional tingkat lanjut.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 9B dan sangat menentukan akurasi perhitungan CALCULATE Bab 13C serta RLS Bab 17B. Sumber: Microsoft Learn (Understand star schema for Power BI).</p>
<h4>Kesalahan umum</h4><p>Mengaktifkan filter dua arah (Both) di semua relasi sebagai jalan pintas ketika suatu slicer tidak bereaksi, sehingga muncul jalur ambigu dan penurunan performa.</p>
</details>
<details>
<summary><h3>D. Tabel tanggal kanonis (date dimension) dan role-playing</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun tabel tanggal kontinu beserta atribut kalender Indonesia dan menangani dua kolom tanggal berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Atribut wajib Dim_Tanggal: Tanggal, Tahun, Kuartal, Nomor Bulan, Nama Bulan, Hari dalam Minggu, dan penanda Akhir Pekan/Libur Nasional.</li><li>Mengapa tabel tanggal tidak boleh memiliki celah hari libur meski tidak ada transaksi.</li><li>Masalah role-playing dimension: Tanggal_Pesan vs Tanggal_Kirim pada satu tabel fakta.</li><li>Solusi: satu relasi aktif (Tanggal_Pesan) dan relasi tidak aktif (Tanggal_Kirim) yang dipanggil lewat USERELATIONSHIP (DAX) atau duplikasi tabel kalender.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel tanggal kanonis memuat tepat satu baris untuk setiap hari kalender tanpa bolong sepanjang rentang analisis. Role-playing dimension adalah satu tabel dimensi yang dipakai dalam beberapa peran berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buat Dim_Tanggal dari 1 Jan tahun data paling awal hingga 31 Des tahun berjalan penuh. 2) Urutkan Nama_Bulan berdasarkan Nomor_Bulan agar Januari–Desember tidak diurutkan menurut abjad. 3) Tandai sebagai Date Table resmi di Power BI. 4) Tambahkan kolom penanda hari libur nasional/Ramadan jika bisnis bersifat musiman.</p>
<h4>Contoh &amp; latihan</h4><p>Data pesanan e-commerce memiliki Tgl_Order dan Tgl_Tiba. Relasi aktif dipasang ke Tgl_Order untuk laporan penjualan, sedangkan analisis pengiriman menggunakan relasi tidak aktif ke Tgl_Tiba via CALCULATE([Total Paket], USERELATIONSHIP(Fakta[Tgl_Tiba], Dim_Tanggal[Tanggal])). Latihan: sebutkan 3 alasan mengapa fungsi time intelligence gagal bila memakai tanggal langsung dari tabel transaksi yang bolong di hari Minggu.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan tahun fiskal multinasional yang berbeda-beda antar-negara.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat wajib sebelum menjalankan Bab 14A (Time Intelligence DAX). Sumber: Microsoft Learn (Understand star schema for Power BI).</p>
<h4>Kesalahan umum</h4><p>Lupa mengatur Sort by Column sehingga grafik batang bulanan tampil dalam urutan abjad: Agustus, April, Desember, Februari.</p>
</details>
<details>
<summary><h3>E. Pembersihan ringan dan unpivot tabel laporan di hilir BI</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan unpivot kolom bulan/cabang, membuang baris subtotal ganda, dan menyeragamkan tipe data di Power Query atau Tableau Prep.</p>
<h4>Poin bahasan</h4><ul><li>Mengubah format lebar (Jan | Feb | Mar) menjadi format panjang (Bulan | Nilai) lewat Unpivot/Pivot Columns to Rows.</li><li>Menghapus baris header tambahan, catatan kaki, dan baris 'TOTAL' yang sering ikut terimpor dari file Excel kantor.</li><li>Mengisi nilai ke bawah (Fill Down) untuk sel hasil merged cells.</li><li>Mengatur tipe data eksplisit (Decimal/Currency, Whole Number, Date, Text) di langkah akhir transformasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data rapi (tidy data) meletakkan satu variabel per kolom dan satu observasi per baris. Unpivot mengubah beberapa kolom bernilai sama (mis. kolom Jan–Des) menjadi pasangan dua kolom Atribut–Nilai.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hapus baris kosong atas/bawah dan baris 'Grand Total' dari tabel Excel sumber. 2) Terapkan Fill Down pada kolom grup yang selnya digabung (merged). 3) Pilih kolom identitas (Cabang, Produk), lalu jalankan Unpivot Other Columns. 4) Ganti nama kolom hasil menjadi Bulan dan Nilai, lalu konversi tipe datanya.</p>
<h4>Contoh &amp; latihan</h4><p>File anggaran Excel memiliki 12 kolom (Jan–Des) untuk 20 cabang (20 baris). Setelah di-unpivot menjadi 240 baris dengan kolom Cabang, Bulan, Anggaran, satu relasi tunggal ke Dim_Tanggal langsung memungkinkan grafik garis tren dan perbandingan otomatis dengan realisasi. Latihan: sebutkan dampak yang terjadi jika baris 'Grand Total' di bagian bawah spreadsheet Excel lupa difilter keluar saat impor.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas rekayasa data berskala besar dengan Spark/dbt (dirujuk ke Buku 14–16).</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 1E dan menjadi tahap persiapan sebelum transformasi Power Query Bab 13A. Sumber: Microsoft Learn (Understand star schema for Power BI).</p>
<h4>Kesalahan umum</h4><p>Membiarkan 12 kolom bulan tetap melebar di model BI sehingga harus membuat 12 rumus manual dan gagal memakai slicer rentang tanggal.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Koneksi Data, Mode Penyimpanan, dan Kesegaran Laporan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah trade-off antara menyimpan salinan data di memori BI (Import/Extract) versus menarik data langsung dari gudang (DirectQuery/Live), serta mengatur refresh yang andal.</p>
<details>
<summary><h3>A. Mode Import/Extract versus DirectQuery/Live Connection</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan keunggulan dan batas mode Import/Extract terhadap DirectQuery/Live serta menentukan pilihan terbaik.</p>
<h4>Poin bahasan</h4><ul><li>Import (Power BI) / Extract (Tableau): data dikompresi di memori; kueri visual sangat cepat (&lt;1 detik), mendukung penuh DAX/LOD, namun butuh jadwal refresh.</li><li>DirectQuery (Power BI) / Live (Tableau): kueri dikirim real-time ke basis data sumber setiap pengguna mengklik filter; data selalu segar, tetapi lambat jika DWH kurang optimal.</li><li>Dampak beban konkuren: 50 pengguna bersamaan memicu puluhan kueri SQL sekaligus pada mode DirectQuery.</li><li>Kesesuaian umum: &gt;80% dashboard bisnis cukup dengan Import/Extract terjadwal per jam atau harian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Extract/Import menyalin dan mengompresi data ke mesin kolom lokal BI (Hyper di Tableau, VertiPaq di Power BI). DirectQuery/Live hanya menyimpan metadata lalu menerjemahkan setiap klik pengguna menjadi kueri SQL ke sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Periksa kebutuhan kesegaran aktual: apakah angka benar-benar berubah setiap detik atau cukup diperbarui tiap jam/pagi? 2) Jika volume tabel di bawah ~50 juta baris dan refresh harian/jam memadai, prioritaskan Import/Extract. 3) Pilih DirectQuery hanya jika kebijakan keamanan melarang penyimpanan salinan data atau volume mencapai ratusan juta baris dengan DWH terindeks baik.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah perusahaan e-commerce memakai DirectQuery ke database produksi PostgreSQL untuk dashboard laporan bulanan direksi. Akibatnya, setiap pembukaan halaman memerlukan 14 detik dan membebani transaksi checkout. Memindahkannya ke mode Extract yang di-refresh setiap jam memangkas waktu muat menjadi 0,8 detik. Latihan: pilih mode penyimpanan untuk dashboard antrean loket rumah sakit real-time vs laporan keuangan kuartalan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyetelan indeks/partisi database gudang data seperti Snowflake/BigQuery (dirujuk ke Buku 15).</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 9 dan mengarahkan ke mode hybrid Bab 10B. Sumber: Microsoft Learn (Power BI Guidance); Tableau Help (LOD Overview).</p>
<h4>Kesalahan umum</h4><p>Memilih DirectQuery secara default hanya karena kata 'real-time' terdengar canggih tanpa menyadari keterlambatan layar dan batasan fungsi DAX.</p>
</details>
<details>
<summary><h3>B. Mode komposit dan tabel agregasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memahami arsitektur Composite Model yang memadukan ringkasan cepat di memori dengan detail ratusan juta baris di sumber.</p>
<h4>Poin bahasan</h4><ul><li>Konsep tabel ganda: Fakta_Agregat_Harian (Import) + Fakta_Transaksi_Rinci (DirectQuery).</li><li>Dimensi mode Dual di Power BI agar dapat bergabung cepat dengan keduanya.</li><li>Memenuhi 95% interaksi pengguna dari memori tanpa menyentuh DWH sumber.</li><li>Menghindari kueri lintas-sumber yang memicu transfer data besar (limited relationships).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Composite model mengizinkan satu file laporan memuat campuran tabel Import dan DirectQuery secara bersamaan. Tabel agregasi menyimpan ringkasan pra-hitung (mis. per hari × cabang × kategori).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Identifikasi tingkat agregasi yang menjawab sebagian besar halaman Ringkasan (mis. harian/cabang). 2) Muat tabel ringkasan tersebut dalam mode Import. 3) Biarkan tabel transaksi baris-per-baris dalam DirectQuery hanya untuk halaman drill-through terakhir. 4) Uji kueri menggunakan Performance Analyzer untuk memastikan halaman utama membaca tabel Import.</p>
<h4>Contoh &amp; latihan</h4><p>Telco nasional memiliki 400 juta baris catatan panggilan bulanan. Tabel agregat harian per provinsi hanya berjumlah 150.000 baris (mode Import, waktu muat 0,6 detik). Saat analis melakukan drill-through ke detail nomor pelanggan tertentu, barulah sistem menjalankan kueri DirectQuery terfilter. Latihan: usulkan tingkat grain tabel agregasi untuk dataset 100 juta baris transaksi ritel.</p>
<h4>Batas Cakupan</h4><p>Implementasi user-defined aggregations lanjutan skala enterprise berada di luar ruang lingkup pengenalan ini.</p>
<h4>Keterkaitan</h4><p>Menjembatani pilihan biner Bab 10A dan pengelolaan biaya cloud Bab 10D. Sumber: Microsoft Learn (Power BI Guidance); Tableau Help (LOD Overview).</p>
<h4>Kesalahan umum</h4><p>Memuat tabel detail ratusan juta baris tanpa agregasi dan tanpa filter tanggal awal sehingga halaman pembuka selalu timeout.</p>
</details>
<details>
<summary><h3>C. Penjadwalan refresh inkremental dan gateway lokal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang jadwal refresh otomatis, memahami konsep incremental refresh, dan peran on-premises data gateway.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa full refresh 5 tahun sejarah tiap pagi boros waktu dan kuota sumber.</li><li>Mekanisme incremental refresh: simpan partisi sejarah lama (mis. 3 tahun), tarik ulang hanya 7–30 hari terakhir.</li><li>Peran On-premises Data Gateway (Power BI) dan Tableau Bridge untuk database lokal di balik firewall kantor.</li><li>Notifikasi email otomatis ke pemilik laporan saat refresh gagal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Incremental refresh membagi tabel fakta berdasarkan kolom tanggal sehingga hanya partisi data terbaru yang diperbarui setiap jadwal. Data gateway adalah agen perantara aman yang menjembatani layanan cloud BI dengan server database internal kantor.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan tabel sumber memiliki kolom Tanggal_Transaksi atau Updated_At bertipe Date/Datetime yang tidak pernah null. 2) Atur jendela arsip (mis. 3 tahun) dan jendela refresh harian (mis. 14 hari terakhir untuk menangkap revisi/retur). 3) Jadwalkan refresh di luar jam sibuk (mis. pukul 05.30 WIB). 4) Aktifkan peringatan email kegagalan ke grup tim data.</p>
<h4>Contoh &amp; latihan</h4><p>Full refresh 24 juta baris transaksi memakan 42 menit tiap pagi dan sering gagal timeout. Setelah diaktifkan incremental refresh (simpan 3 tahun, tarik ulang 7 hari terakhir ≈ 150 ribu baris), durasi refresh turun menjadi 2,5 menit. Latihan: tentukan jendela refresh optimal untuk laporan klaim asuransi yang masih bisa mengalami revisi status selama 30 hari.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi jaringan firewall/VPN infrastruktur server gateway secara mendalam.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 10A dan menjadi prasyarat operasional stabil sebelum rilis di Bab 17. Sumber: Microsoft Learn (Power BI Guidance); Tableau Help (LOD Overview).</p>
<h4>Kesalahan umum</h4><p>Memasang jadwal refresh hanya mengandalkan PC lokal analis yang mati saat cuti atau akhir pekan.</p>
</details>
<details>
<summary><h3>D. Estimasi ukuran model, memori, dan biaya kueri cloud</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memangkas kolom/baris tak terpakai sebelum dimuat untuk menekan ukuran file dan biaya pemindaian cloud.</p>
<h4>Poin bahasan</h4><ul><li>Membuang kolom kardinalitas tinggi yang tidak dipakai visual (UUID unik, catatan teks bebas panjang, timestamp milidetik).</li><li>Memisahkan kolom Datetime menjadi dua kolom (Tanggal dan Jam) untuk rasio kompresi tinggi.</li><li>Menghitung estimasi biaya kueri BigQuery jika dashboard memakai mode Live/DirectQuery tanpa cache.</li><li>Mematikan Auto Date/Time bawaan Power BI yang diam-diam membuat tabel kalender tersembunyi untuk setiap kolom tanggal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kardinalitas kolom adalah jumlah nilai unik di dalam kolom. Kolom teks panjang berkardinalitas tinggi sangat sulit dikompresi mesin kolom seperti VertiPaq dan menghabiskan sebagian besar RAM model.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hapus semua kolom yang tidak dipakai di visual, filter, maupun relasi. 2) Potong data sejarah ke rentang yang relevan (mis. 2–3 tahun terakhir). 3) Ganti tipe Float berlebihan dengan Fixed Decimal untuk uang atau Integer. 4) Gunakan partisi tanggal di sumber cloud saat menjalankan DirectQuery.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah file .pbix membengkak hingga 480 MB padahal hanya memiliki 4 juta baris. Pemeriksaan menemukan satu kolom JSON_Payload dan Order_Timestamp_ms menyumbang 82% ukuran model. Setelah keduanya dihapus dan Auto Date/Time dimatikan, ukuran file turun menjadi 38 MB. Latihan: identifikasi 3 jenis kolom yang paling aman dibuang dari tabel log kunjungan situs web sebelum diimpor ke BI.</p>
<h4>Batas Cakupan</h4><p>Harga per TB pemindaian cloud dapat berubah mengikuti tarif vendor terbaru.</p>
<h4>Keterkaitan</h4><p>Menyambung optimasi DAX di Bab 14E dan pemeliharaan berkas di Bab 17D. Sumber: Microsoft Learn (Power BI Guidance); Tableau Help (LOD Overview).</p>
<h4>Kesalahan umum</h4><p>Menjalankan SELECT * dari tabel gudang data 100 kolom padahal dashboard hanya memakai 12 kolom.</p>
</details>
<details>
<summary><h3>E. Diagnosa konektor spreadsheet, API, dan DWH yang lambat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melacak dan memperbaiki gangguan konektor sumber data paling umum di lingkungan kerja Indonesia.</p>
<h4>Poin bahasan</h4><ul><li>Error kolom berganti nama atau terhapus pada sumber Excel/Google Sheets yang diedit manual.</li><li>Token OAuth / kredensial API kedaluwarsa dan perbedaan izin akses akun pribadi vs akun layanan (service account).</li><li>Masalah locale (titik vs koma desimal, DD/MM/YYYY vs MM/DD/YYYY).</li><li>Solusi darurat: staging tabel perantara bersih dan kunci template kolom.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kegagalan perubahan skema (schema drift) terjadi ketika pengelola file sumber mengganti nama kolom, menambah baris judul, atau mengubah tipe teks menjadi angka sehingga langkah transformasi BI berhenti.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Gunakan service account atau akun tim khusus, bukan akun email pribadi staf, untuk koneksi cloud. 2) Pada Excel/Sheets, kunci baris header dan pisahkan sheet 'Input' dari sheet 'Presentasi'. 3) Selalu tentukan locale secara eksplisit (mis. id-ID atau en-US) saat mengurai tanggal dan desimal. 4) Catat log waktu refresh terakhir di dalam laporan.</p>
<h4>Contoh &amp; latihan</h4><p>Refresh bulanan gagal setiap awal bulan karena tim admin mengganti nama file menjadi Laporan_Penjualan_Oktober.xlsx dan mengubah kolom Total menjadi Total (Rp). Solusi: simpan file dengan nama tetap dalam satu folder otomatis atau arahkan konektor ke tabel Google Sheets/database terstandar. Latihan: sebutkan dua penyebab mengapa angka 1.250 di CSV lokal terbaca sebagai 1,25 saat diimpor ke server berbahasa Inggris.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembangunan konektor API kustom penuh dengan Python/OAuth2 backend.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dan menyiapkan pembaca masuk ke praktik perangkat Tableau di Bab 11. Sumber: Microsoft Learn (Power BI Guidance); Tableau Help (LOD Overview).</p>
<h4>Kesalahan umum</h4><p>Menautkan dashboard perusahaan langsung ke file Excel di drive laptop pribadi yang jalurnya tidak dapat diakses server.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Tableau Desktop: Dasar Canvas, Pill, dan Calculated Field</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan cara kerja inti Tableau Desktop: dimensi vs ukuran, pill biru vs hijau, Marks card, sumbu ganda, perhitungan dasar, table calculation, dan parameter/sets.</p>
<details>
<summary><h3>A. Dimensi, ukuran, dan pill biru (diskrit) vs hijau (kontinu)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pasangan Dimensi/Ukuran serta Diskrit/Kontinu saat menyeret bidang ke rak Rows dan Columns.</p>
<h4>Poin bahasan</h4><ul><li>Dimensi (pemecah/pengelompok kategori) vs Ukuran (nilai numerik yang diagregasi).</li><li>Pill biru (diskrit): menghasilkan label header terpisah dan dapat diurutkan bebas.</li><li>Pill hijau (kontinu): menghasilkan sumbu angka/waktu menerus tanpa celah hilang.</li><li>Contoh klasik: MONTH(Order Date) biru (Jan–Des digabung semua tahun) vs hijau (kronologis lintas tahun).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Di Tableau, warna pill menunjukkan sifat diskrit (biru) atau kontinu (hijau), bukan sekadar membedakan dimensi dan ukuran. Diskrit membentuk header terbatas; kontinu membentuk sumbu skala kontinu.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Seret kategori (Wilayah, Produk) ke rak Rows/Columns sebagai pill biru. 2) Seret ukuran (Sales, Profit) sebagai pill hijau beragregasi (SUM). 3) Untuk deret waktu lintas 3 tahun, pastikan MONTH(Tanggal) memakai pilihan bawah (hijau kontinu) agar Jan 2024 tidak tercampur dengan Jan 2025.</p>
<h4>Contoh &amp; latihan</h4><p>Saat analis memilih MONTH biru untuk data 2024–2026, grafik garis hanya menampilkan 12 titik (menjumlahkan ketiga tahun jadi satu). Menggantinya menjadi MONTH hijau kontinu menampilkan 36 titik berurutan dari Jan 2024 hingga Des 2026. Latihan: jelaskan perbedaan hasil visual antara YEAR biru vs YEAR hijau pada grafik batang penjualan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup manajemen administrasi Tableau Server/Cloud tingkat infrastruktur.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat untuk Marks card Bab 11B dan LOD Bab 12A. Sumber: Tableau Help (Get Started with Calculations in Tableau).</p>
<h4>Kesalahan umum</h4><p>Mengira warna biru selalu berarti dimensi dan hijau selalu berarti ukuran, lalu bingung ketika angka kontinu berubah menjadi warna biru saat dijadikan sumbu header.</p>
</details>
<details>
<summary><h3>B. Marks card, kombinasi grafik, dan dual axis tersinkronisasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan atribut Color/Size/Label/Detail di Marks card serta menyinkronkan dual axis dengan jujur.</p>
<h4>Poin bahasan</h4><ul><li>Atribut Marks card: Color, Size, Label, Detail (memecah tingkat detail tanpa mengubah header), dan Tooltip.</li><li>Membuat combo chart (batang untuk aktual, garis/titik untuk target atau tahun lalu).</li><li>Aturan wajib saat kedua ukuran memiliki satuan sama: klik kanan sumbu kedua → Synchronize Axis.</li><li>Menyembunyikan sumbu ganda yang identik setelah disinkronkan agar ruang bersih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dual axis menumpuk dua ukuran di atas satu sumbu bersama di Tableau. Setiap ukuran memiliki tab Marks card sendiri sehingga pengguna dapat menggabungkan mark Bar dengan mark Line atau Gantt.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Taruh dua ukuran (SUM(Aktual) dan SUM(Target)) bersebelahan di rak Rows. 2) Klik kanan pill kedua → Dual Axis. 3) Klik kanan sumbu kanan → Synchronize Axis (bila satuannya sama, sama-sama Rp), lalu sembunyikan Show Header. 4) Atur ukuran pertama sebagai Bar dan ukuran kedua sebagai Gantt Bar tipis atau garis.</p>
<h4>Contoh &amp; latihan</h4><p>Menampilkan aktual penjualan bulanan (batang biru Rp1–10 M) dan target bulanan (garis/tick hitam Rp2–9 M). Tanpa Synchronize Axis, target Rp8 M bisa tampak sejajar dengan batang Rp6 M dan menyesatkan pembaca. Setelah disinkronkan, selisih di atas/bawah target tampak akurat. Latihan: sebutkan konfigurasi Marks card untuk menampilkan grafik donut chart sederhana di Tableau.</p>
<h4>Batas Cakupan</h4><p>Pembahasan risiko sumbu ganda beda satuan merujuk kembali pada Bab 2D.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 11A dan dipakai untuk anotasi target pada Bab 16C. Sumber: Tableau Help (Get Started with Calculations in Tableau).</p>
<h4>Kesalahan umum</h4><p>Memakai Dual Axis untuk dua metrik bersatuan sama tanpa menekan Synchronize Axis sehingga skala kiri dan kanan berbeda.</p>
</details>
<details>
<summary><h3>C. Calculated Field: logika tingkat baris versus agregasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan perhitungan tingkat baris ([Profit]/[Sales]) dari perhitungan agregasi (SUM([Profit])/SUM([Sales])) serta mencegah error pencampuran agregasi.</p>
<h4>Poin bahasan</h4><ul><li>Sintaks dasar Calculated Field: IF ... THEN ... ELSE ... END, IIF(), CASE, dan fungsi string/tanggal.</li><li>Kesalahan rasio klasik: SUM([Profit]/[Sales]) vs rumus benar SUM([Profit])/SUM([Sales]).</li><li>Menangani pembagian nol menggunakan ZN() dan IF SUM([Sales]) != 0 THEN ... END.</li><li>Memahami pesan error klasik: 'Cannot mix aggregate and non-aggregate arguments'.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Perhitungan tingkat baris (row-level) dievaluasi pada setiap baris tabel sumber sebelum dijumlahkan. Perhitungan agregasi (aggregate) meringkas kolom terlebih dahulu baru membagi atau menghitung rasio.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buka Analysis → Create Calculated Field. 2) Untuk metrik rasio (Margin %, Rasio Diskon, Konversi %), selalu bungkus pembilang dan penyebut dengan SUM(...) atau COUNTD(...). 3) Untuk melindungi pembagian nol, tulis: IIF(SUM([Sales]) != 0, SUM([Profit]) / SUM([Sales]), 0). 4) Beri tanda format persentase/mata uang melalui Default Properties → Number Format.</p>
<h4>Contoh &amp; latihan</h4><p>Transaksi A memiliki Penjualan Rp100 ribu dan Laba Rp10 ribu (margin 10%); Transaksi B memiliki Penjualan Rp10 juta dan Laba Rp4 juta (margin 40%). Agregasi rasio benar: SUM(Profit)/SUM(Sales) = 4,01 jt / 10,1 jt = 39,7%. Jika dihitung tingkat baris lalu dirata-rata, hasilnya meleset jauh menjadi (10% + 40%)/2 = 25%. Latihan: perbaiki rumus IF [Wilayah] = 'Jawa' THEN SUM([Sales]) END agar bebas error pencampuran agregasi.</p>
<h4>Batas Cakupan</h4><p>Ekspresi LOD (FIXED/INCLUDE/EXCLUDE) dibahas tersendiri pada Bab 12A.</p>
<h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Table Calculations (Bab 11D) dan LOD (Bab 12A). Sumber: Tableau Help (Get Started with Calculations in Tableau).</p>
<h4>Kesalahan umum</h4><p>Menghitung margin total seluruh perusahaan dengan merata-ratakan kolom persentase margin tiap transaksi tanpa pembobotan nilai penjualan.</p>
</details>
<details>
<summary><h3>D. Table Calculations: RUNNING_SUM, INDEX, dan LOOKUP</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan Table Calculations beserta arah Compute Using (Table across/down, Specific Dimensions) dengan tepat.</p>
<h4>Poin bahasan</h4><ul><li>Cara kerja Table Calc: dihitung terakhir di atas sel tabel visual yang sudah diringkas.</li><li>Fungsi inti: RUNNING_SUM(), INDEX(), RANK(), WINDOW_AVG(), dan LOOKUP(SUM([Sales]), -1).</li><li>Perbedaan hasil Table (across), Table (down), dan Specific Dimensions (pengaturan Restarting every).</li><li>Memfilter tanpa merusak perhitungan sebelumnya (memakai Table Calc filter seperti LOOKUP(MIN([Year]),0)).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Table Calculation adalah perhitungan lokal yang hanya beroperasi pada sel agregasi yang saat ini ada di dalam tampilan grafik, bukan di seluruh baris database mentah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bangun grafik dasar terlebih dahulu (mis. SUM(Sales) per bulan dan wilayah). 2) Gunakan Quick Table Calculation (mis. Percent of Total atau Year over Year Growth) untuk melihat sintaks cepat. 3) Klik kanan pill berikon segitiga (Δ) → Edit Table Calculation untuk mengunci dimensi mana yang dihitung (Addressing) dan mana yang direset (Partitioning). 4) Verifikasi satu angka manual dengan kalkulator.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tabel kontribusi penjualan 4 produk di 3 kota, Percent of Total dengan Table (down) menjumlahkan ke 100% per kota (menjawab 'produk apa dominan di tiap kota?'), sedangkan Table (across) menjumlahkan ke 100% per produk (menjawab 'kota mana penyumbang terbesar produk A?'). Latihan: tulis rumus moving average 3 bulan di Tableau memakai WINDOW_AVG.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembandingan performa SQL WINDOW backend (dirujuk ke Buku 25).</p>
<h4>Keterkaitan</h4><p>Menyambung perhitungan tren Bab 4D dan melengkapi pemahaman urutan filter Bab 12B. Sumber: Tableau Help (Get Started with Calculations in Tableau).</p>
<h4>Kesalahan umum</h4><p>Memfilter tahun 2025 keluar menggunakan dimension filter biasa sehingga perhitungan YoY 2026 via LOOKUP(-1) berubah menjadi kosong.</p>
</details>
<details>
<summary><h3>E. Parameter, Sets, dan segmentasi interaktif Tableau</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun dynamic Set, gabungan Set (In/Out), dan parameter pengalih dimensi atau metrik.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan Group (manual statis), Filter (membuang baris), dan Set (membagi anggota menjadi In / Out).</li><li>Top N Set dinamis yang terhubung ke parameter integer.</li><li>Pola Top 10 vs Others: menggabungkan 10 produk teratas dengan satu batang agregat 'Lainnya'.</li><li>Penggunaan Set Action dasar untuk menyorot kelompok pilihan pengguna.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Set di Tableau adalah himpunan biner (IN atau OUT) yang dapat dihitung secara kondisional atau berdasarkan peringkat dinamis tanpa menghapus anggota OUT dari perhitungan total.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Klik kanan dimensi Produk → Create → Set, pilih tab Top, isi By field: Top [p_TopN] by SUM(Sales). 2) Buat Calculated Field label: IF [Set Top Produk] THEN [Produk] ELSE 'Lainnya' END. 3) Taruh field Set sebelum nama label agar kelompok 'Lainnya' selalu muncul di paling bawah. 4) Uji perubahan parameter dari 5 ke 10.</p>
<h4>Contoh &amp; latihan</h4><p>Menampilkan 85 nama produk membuat batang tidak muat di layar. Dengan Set Top 10 + 'Lainnya', direksi melihat 10 penyumbang utama (mis. 64% omzet) serta satu batang abu-abu 'Lainnya (75 produk)' sebesar 36%, menjaga total 100% tetap utuh. Latihan: rancang Combined Set untuk menemukan pelanggan yang membeli pada 2025 (Set_2025) namun berhenti membeli pada 2026 (NOT Set_2026).</p>
<h4>Batas Cakupan</h4><p>Dashboard Actions kompleks dengan Set Action lanjutan dibahas pada Bab 12C.</p>
<h4>Keterkaitan</h4><p>Menyambung konsep parameter Bab 8C dan memperkaya interaktivitas Bab 12. Sumber: Tableau Help (Get Started with Calculations in Tableau).</p>
<h4>Kesalahan umum</h4><p>Menggunakan Group manual untuk Top 10 sehingga saat data bulan depan diperbarui dan peringkat berubah, daftar Top 10 menjadi usang.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Tableau Lanjutan: Ekspresi LOD, Order of Operations, dan Dashboard Actions</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kemampuan tingkat lanjut Tableau yang paling sering dibutuhkan dalam analitik bisnis nyata, termasuk ekspresi LOD, urutan eksekusi filter, tata letak kontainer, optimasi performa, dan publikasi Story Points.</p>
<details>
<summary><h3>A. Ekspresi LOD: FIXED, INCLUDE, dan EXCLUDE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis ekspresi FIXED, INCLUDE, dan EXCLUDE untuk kasus bisnis nyata seperti analisis kohort akuisisi dan rasio terhadap total wilayah.</p>
<h4>Poin bahasan</h4><ul><li>Sintaks resmi: { FIXED | INCLUDE | EXCLUDE [Dimensi] : AGREGASI([Ukuran]) }.</li><li>FIXED: menghitung persis pada dimensi yang tertulis, tidak terpengaruh dimensi layar dan dievaluasi sebelum dimension filter.</li><li>INCLUDE: menambahkan dimensi yang belum ada di layar ke dalam tingkat agregasi (mis. rata-rata total belanja per pelanggan di dalam tampilan wilayah).</li><li>EXCLUDE: mengabaikan satu dimensi yang sedang ada di layar (mis. menampilkan total regional di samping tiap cabang).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Level of Detail (LOD) expressions memungkinkan analis memisahkan granularitas perhitungan dari granularitas visual.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Nyatakan pertanyaan: 'Pada tingkat apa angka ini harus diringkas?' 2) Untuk mencari tanggal pembelian pertama tiap pelanggan (kohort), gunakan { FIXED [ID_Pelanggan] : MIN([Tgl_Order]) }. 3) Untuk rata-rata belanja per pelanggan saat layar hanya menampilkan Wilayah, gunakan AVG({ INCLUDE [ID_Pelanggan] : SUM([Sales]) }). 4) Periksa apakah hasil FIXED ikut terduplikasi jika tidak dibungkus agregasi yang tepat.</p>
<h4>Contoh &amp; latihan</h4><p>Layar menampilkan 4 wilayah dengan total penjualan Rp40 M. Analis ingin rata-rata nilai pesanan per pelanggan di tiap wilayah tanpa menampilkan ribuan nama pelanggan. Rumus AVG({ INCLUDE [ID_Pelanggan] : SUM([Sales]) }) menghitung total tiap pelanggan dulu, baru merata-ratakannya per wilayah. Latihan: tulis ekspresi FIXED untuk menghitung jumlah pelanggan unik yang hanya melakukan tepat 1 kali pembelian.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas optimalisasi query engine SQL internal Tableau Hyper.</p>
<h4>Keterkaitan</h4><p>Sangat bergantung pada urutan eksekusi filter di Bab 12B. Sumber: Tableau Help (Level of Detail Expressions &amp; Overview).</p>
<h4>Kesalahan umum</h4><p>Memakai FIXED untuk metrik sederhana yang bisa diselesaikan SUM() biasa sehingga memperlambat kueri dashboard akibat subquery berulang.</p>
</details>
<details>
<summary><h3>B. Order of Operations filter Tableau</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menelusuri urutan eksekusi filter Tableau dan menempatkan setiap filter pada posisi yang benar.</p>
<h4>Poin bahasan</h4><ul><li>Urutan utama dari atas ke bawah: Extract Filter → Data Source Filter → Context Filter → Set / FIXED LOD / Top N → Dimension Filter → INCLUDE/EXCLUDE LOD → Measure Filter → Table Calc Filter.</li><li>Alasan klasik FIXED mengabaikan filter dimensi biasa dan bagaimana mempromosikannya ke Context Filter (warna abu-abu).</li><li>Mengapa Dimension Filter memengaruhi INCLUDE/EXCLUDE tetapi tidak memengaruhi FIXED.</li><li>Penggunaan LOOKUP(MIN([Dim]),0) sebagai filter akhir tanpa memotong perhitungan persentase total.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Order of Operations adalah alur kueri tetap Tableau yang menentukan operasi mana yang dijalankan lebih dulu oleh mesin data sebelum operasi berikutnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bila perhitungan FIXED atau Top N harus mengikuti pilihan filter Wilayah/Tahun, klik kanan filter tersebut → Add to Context. 2) Pastikan pill Context Filter berubah warna menjadi abu-abu di posisi paling atas rak Filters. 3) Hindari menjadikan semua filter sebagai Context Filter pada Extract raksasa karena akan membuat ulang tabel sementara setiap kali nilai diubah.</p>
<h4>Contoh &amp; latihan</h4><p>Tim analisis menampilkan Top 5 SKU untuk kategori 'Minuman'. Tanpa Context Filter, Tableau mengambil Top 5 SKU seluruh toko dulu, lalu menyaring kategori Minuman sehingga yang tersisa hanya 2 SKU. Memasukkan filter Kategori = Minuman sebagai Context Filter langsung mengembalikan tepat 5 SKU teratas Minuman. Latihan: urutkan posisi eksekusi dari yang paling awal ke paling akhir untuk Context Filter, Table Calc Filter, FIXED LOD, dan Dimension Filter.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas urutan evaluasi filter DAX Power BI (dibahas pada Bab 13C).</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 12A dan mencegah bug perhitungan filter Bab 8A. Sumber: Tableau Help (Level of Detail Expressions &amp; Overview).</p>
<h4>Kesalahan umum</h4><p>Menambahkan semua 8 filter ke Context tanpa kebutuhan sehingga interaksi klik pengguna terasa tersendat.</p>
</details>
<details>
<summary><h3>C. Dashboard Actions: Filter, Highlight, URL, dan Parameter</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi Filter, Highlight, Go to Sheet, URL, dan Parameter Actions dengan perilaku pembersihan yang intuitif.</p>
<h4>Poin bahasan</h4><ul><li>Filter Action: mengklik satu batang wilayah untuk menyaring semua grafik lain; opsi Show all values vs Exclude all values saat dilepas.</li><li>Highlight Action: menyorot satu seri di seluruh grafik tanpa menghilangkan konteks seri lain.</li><li>URL Action: membuka tautan dinamis (mis. halaman detail tiket di sistem internal memakai ID tiket).</li><li>Parameter Action: mengisi nilai parameter langsung dari titik grafik yang diklik pengguna.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dashboard Action menghubungkan peristiwa pengguna (Hover, Select, atau Menu) pada lembar sumber ke perubahan tampilan pada lembar target atau tautan eksternal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buka Dashboard → Actions → Add Action. 2) Pilih pemicu Select (klik) untuk Filter Action agar grafik tidak melompat-lompat liar saat kursor lewat (Hover). 3) Pilih Clearing the selection will: Show all values kecuali untuk tabel detail besar (Exclude all values demi kecepatan). 4) Beri nama tindakan yang deskriptif agar mudah dirawat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada dashboard ritel, mengklik provinsi Jawa Barat pada peta langsung memfilter grafik tren bulanan dan tabel Top 10 toko ke Jawa Barat, sementara URL Action bertipe Menu di tabel toko membuka halaman tiket operasional cabang. Latihan: rancang kombinasi dua aksi (Filter dan Parameter) agar klik pada nama bulan menampilkan perbandingan bulan tersebut terhadap rata-rata 3 bulan sebelumnya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penulisan ekstensi web JavaScript Tableau Extensions API.</p>
<h4>Keterkaitan</h4><p>Menyambung interaktivitas Bab 8 dan memperkaya Story Points di Bab 12F. Sumber: Tableau Help (Level of Detail Expressions &amp; Overview).</p>
<h4>Kesalahan umum</h4><p>Memakai pemicu Hover pada Filter Action berat sehingga setiap kali pengguna menggerakkan kursor melintasi peta, seluruh dashboard memuat ulang tanpa henti.</p>
</details>
<details>
<summary><h3>D. Kontainer tata letak tiled vs floating dan Device Designer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun tata letak kontainer horizontal/vertical yang terstruktur (tiled) dan menyiapkan tampilan ponsel lewat Device Designer.</p>
<h4>Poin bahasan</h4><ul><li>Keunggulan kontainer tiled (berisi Horizontal &amp; Vertical containers) untuk penyelarasan otomatis dan kemudahan sheet swapping.</li><li>Pemakaian floating terbatas untuk elemen tombol bantuan kecil atau legenda khusus.</li><li>Mengatur outer/inner padding dan Distribute Contents Evenly pada baris kartu KPI.</li><li>Menyiapkan ukuran kanvas Fixed (mis. 1280×720) dan layout Phone ringkas di Device Designer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kontainer tiled membagi layar seperti kotak kisi yang tidak saling tumpang tindih; objek floating diletakkan pada koordinat piksel bebas di atas lapisan lain.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Mulailah dengan satu kontainer Vertical utama, lalu bagi ke tiga baris: Header (Horizontal), Baris KPI (Horizontal + Distribute Evenly), dan Zona Visual. 2) Cek panel Item Hierarchy untuk memastikan tidak ada kontainer kosong bersarang berlebihan. 3) Buat layout Phone berisi hanya 2–3 KPI dan 1 tren utama tanpa peta lebar.</p>
<h4>Contoh &amp; latihan</h4><p>Dashboard yang seluruhnya dibangun memakai floating 24 elemen tampak rapi di monitor 27 inci analis, tetapi terpotong dan saling menimpa saat dibuka di laptop direksi 14 inci. Memindahkannya ke kontainer tiled dengan ukuran Fixed Desktop 1280×720 membuat tata letak selalu terkunci rapi. Latihan: sebutkan hierarki kontainer untuk 1 judul + 4 kartu KPI + 2 grafik sejajar.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pembuatan aplikasi web responsif HTML/CSS.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip tata letak kisi Bab 7B langsung ke kanvas Tableau. Sumber: Tableau Help (Level of Detail Expressions &amp; Overview).</p>
<h4>Kesalahan umum</h4><p>Memakai opsi Automatic sizing pada dashboard kompleks sehingga grafik menciut terlalu sempit di layar kecil atau melar tidak proporsional di TV ruang rapat.</p>
</details>
<details>
<summary><h3>E. Performance Recorder untuk diagnosa lembar lambat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merekam jejak waktu muat menggunakan Performance Recorder serta mengoptimalkan kueri, tata letak, dan filter lambat.</p>
<h4>Poin bahasan</h4><ul><li>Cara mengaktifkan Help → Settings and Performance → Start Performance Recording.</li><li>Membaca 4 event utama: Executing Query, Computing Layout, Geocoding, dan Blending Data.</li><li>Target sehat: waktu muat awal dashboard di bawah 3–5 detik.</li><li>Tiga perbaikan tercepat: ubah ke Extract, kurangi Quick Filter 'Only Relevant Values' berlebihan, dan sederhanakan LOD bersarang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Performance Recorder adalah alat diagnostik bawaan Tableau yang memisahkan durasi pemuatan dashboard menjadi waktu tunggu kueri database, waktu kalkulasi rumus, dan waktu gambar layar.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bersihkan cache atau buka workbook baru. 2) Mulai perekaman, buka tab dashboard lambat, lalu hentikan perekaman. 3) Urutkan batang kronologi dari durasi terpanjang. 4) Bila Executing Query dominan, tinjau SQL atau ubah ke Extract; bila Computing Layout dominan, kurangi jumlah mark/sheet di satu layar.</p>
<h4>Contoh &amp; latihan</h4><p>Satu dashboard membutuhkan 18 detik untuk terbuka. Performance Recorder mengungkap 13 detik habis pada 6 kueri Quick Filter yang semuanya memakai opsi Only Relevant Values di atas 2 juta baris. Mengubah 5 filter ke All Values in Database memangkas waktu muat menjadi 3,2 detik. Latihan: sebutkan tindakan perbaikan bila event Executing Query hanya 0,5 detik namun Computing Layout mencapai 9 detik.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup optimasi klaster hardware Tableau Server multi-node.</p>
<h4>Keterkaitan</h4><p>Sejajar dengan Performance Analyzer Power BI di Bab 14E. Sumber: Tableau Help (Level of Detail Expressions &amp; Overview).</p>
<h4>Kesalahan umum</h4><p>Menambah kompleksitas kueri SQL sumber tanpa mengecek apakah keterlambatan sebenarnya datang dari 40.000 mark titik yang digambar di kanvas.</p>
</details>
<details>
<summary><h3>F. Publikasi ke Tableau Cloud/Server dan Story Points</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memublikasikan workbook dengan konfigurasi kredensial aman serta menyusun Story Points berurutan untuk paparan eksekutif.</p>
<h4>Poin bahasan</h4><ul><li>Membedakan format berkas .twb (tanpa data) vs .twbx (paket data tersemat).</li><li>Pilihan Embed password vs Prompt user saat menerbitkan ke Tableau Cloud/Server.</li><li>Menyusun Story Points (titik cerita berurutan) dengan caption singkat yang mengunci kondisi filter tertentu.</li><li>Pemisahan lembar kerja pengembangan (hidden sheets) sebelum publikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Story Point di Tableau adalah rangkaian papan presentasi yang menggabungkan snapshot dashboard atau worksheet tertentu lengkap dengan status filter dan kotak teks narasi singkat.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Sembunyikan worksheet pembantu (Hide All Sheets) yang tidak perlu tampil sebagai tab terpisah. 2) Simpan salinan arsip .twbx atau terbitkan langsung ke proyek tujuan (Server → Publish Workbook). 3) Atur hak akses viewer dan jadwal refresh extract. 4) Bangun 3–5 Story Points (Ikhtisar → Temuan Utama → Akar Masalah → Rekomendasi).</p>
<h4>Contoh &amp; latihan</h4><p>Tim analis merangkum evaluasi penjualan tahunan menjadi 4 Story Points: (1) Total tumbuh 11% YoY, (2) Penurunan tajam terjadi di Sumatera Utara Q3, (3) Penyebab utama adalah kehabisan stok 3 SKU inti, (4) Dampak finansial proyeksi bila stok dipulihkan. Setiap poin tetap dapat diklik untuk eksplorasi lanjut saat rapat. Latihan: sebutkan dua risiko membagikan berkas .twbx lewat lampiran email dibanding menerbitkannya di Tableau Cloud.</p>
<h4>Batas Cakupan</h4><p>Aturan hak akses baris (RLS) dan tata kelola arsip dibahas terpadu pada Bab 17.</p>
<h4>Keterkaitan</h4><p>Menutup bagian Tableau sebelum beralih ke ekosistem Power BI pada Bab 13. Sumber: Tableau Help (Level of Detail Expressions &amp; Overview).</p>
<h4>Kesalahan umum</h4><p>Menerbitkan 22 tab worksheet mentah tanpa menyembunyikan lembar pendukung sehingga pengguna bingung mencari halaman utama.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Power BI Desktop: Power Query, Model Semantik, dan Dasar DAX</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah alur kerja inti Power BI Desktop dari pembersihan data di Power Query, penyusunan relasi model semantik, hingga penulisan ukuran eksplisit dengan DAX dasar.</p>
<details>
<summary><h3>A. Transformasi Power Query, tipe data, dan query folding</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun langkah transformasi Power Query (M) yang rapi, menggabungkan tabel (Merge/Append), dan menjaga query folding.</p>
<h4>Poin bahasan</h4><ul><li>Operasi inti Power Query: hapus kolom tak perlu, filter baris awal, ubah tipe data, Merge (join), dan Append (union).</li><li>Konsep query folding: mendorong langkah filter/agregasi kembali ke SQL server sumber.</li><li>Pengecekan cepat via klik kanan langkah → View Native Query (aktif = folding berjalan).</li><li>Mengelompokkan kueri staging dan menonaktifkan Enable load untuk kueri perantara.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Power Query adalah mesin ETL ringan bawaan Power BI menggunakan bahasa M. Query folding adalah kemampuan Power Query menerjemahkan langkah transformasi menjadi satu kueri SQL yang dieksekusi di database sumber.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Terapkan filter baris dan hapus kolom yang tidak terpakai pada langkah paling awal agar query folding tetap menyala. 2) Gunakan Append untuk menyatukan file bulanan berskema sama. 3) Gunakan Merge hanya bila belum bisa dihubungkan sebagai relasi star schema (Bab 9B). 4) Matikan Enable load pada kueri pembantu agar tidak membebani memori model.</p>
<h4>Contoh &amp; latihan</h4><p>Tim keuangan mengimpor 12 file CSV bulanan dari satu folder (From Folder). Dengan menggabungkannya lewat Append otomatis, setiap awal bulan cukup meletakkan file baru di folder tersebut dan menekan Refresh tanpa menyalin rumus manual. Latihan: sebutkan dua langkah transformasi yang paling sering mematahkan query folding pada sumber SQL Server.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman bahasa M tingkat lanjut atau orkestrasi pipeline cloud di luar Power BI.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 9E dan memberi tabel bersih ke model semantik Bab 13B. Sumber: Microsoft Learn (Learn DAX basics in Power BI Desktop).</p>
<h4>Kesalahan umum</h4><p>Menambahkan kolom indeks atau mengubah tipe data ke teks di awal langkah sehingga query folding putus dan Power BI mengunduh jutaan baris mentah.</p>
</details>
<details>
<summary><h3>B. Measure eksplisit versus implisit dan tabel khusus ukuran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat explicit measure DAX terpusat, menyembunyikan kolom angka mentah, dan memformat satuan dengan benar.</p>
<h4>Poin bahasan</h4><ul><li>Mengapa implicit measure (seret langsung kolom Sales) rapuh dan tidak dapat dipakai ulang antar-rumus.</li><li>Pembuatan explicit measure: Total Penjualan = SUM(Fakta_Jual[Nilai]).</li><li>Menyimpan semua ukuran di satu tabel kosong khusus (_Measures) lengkap dengan Display Folder.</li><li>Mengatur format angka standar Indonesia (pemisah ribuan titik/koma sesuai locale, satuan Rp dan %).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Measure eksplisit adalah rumus DAX bernama yang disimpan dalam model semantik dan dihitung saat kueri visual dijalankan (query time), tidak menghabiskan ruang penyimpanan baris tabel. Referensi: Microsoft Learn Star Schema.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buat tabel kosong bernama _Measures (Enter Data). 2) Buat measure dasar untuk setiap metrik penting (Total Omzet, Total Unit, Jumlah Pesanan). 3) Kelompokkan ke dalam Display Folder seperti 01. Penjualan, 02. Margin, 03. Pelanggan. 4) Sembunyikan kolom angka mentah di tabel fakta agar pembuat laporan memakai measure resmi.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah laporan memiliki 15 visual yang membutuhkan total penjualan. Saat manajemen sepakat mengecualikan transaksi batal (Status &lt;&gt; 'Batal'), pengembang cukup memperbarui 1 measure eksplisit [Total Penjualan] dan seluruh 15 visual otomatis berubah konsisten. Latihan: rancang struktur folder dan 6 nama measure eksplisit untuk dataset toko daring.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengelolaan model semantik XMLA endpoint tingkat Fabric/Premium.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 9A dan menjadi fondasi penulisan CALCULATE Bab 13C. Sumber: Microsoft Learn (Learn DAX basics in Power BI Desktop).</p>
<h4>Kesalahan umum</h4><p>Membuat Calculated Column untuk menyimpan persentase margin tiap baris lalu menjumlahkannya di visual sehingga hasilnya keliru.</p>
</details>
<details>
<summary><h3>C. Konteks baris, konteks filter, dan fungsi CALCULATE</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan row context dari filter context serta memodifikasi filter menggunakan CALCULATE.</p>
<h4>Poin bahasan</h4><ul><li>Filter context: himpunan saringan aktif dari sumbu grafik, slicer, baris matriks, dan filter halaman.</li><li>Row context: evaluasi satu baris pada calculated column atau fungsi iterator.</li><li>Peran CALCULATE(ekspresi, filter1, filter2) untuk mengubah atau menghapus filter aktif (ALL(), KEEPFILTERS()).</li><li>Pola klasik persentase terhadap total: DIVIDE([Total], CALCULATE([Total], ALL(Dim_Cabang))).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Filter context adalah irisan tabel yang aktif saat suatu sel dihitung. CALCULATE adalah satu-satunya fungsi DAX yang dapat memodifikasi filter context sebelum mengevaluasi sebuah ekspresi.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tuliskan measure dasar terlebih dahulu (mis. [Total Omzet]). 2) Gunakan CALCULATE([Total Omzet], Dim_Produk[Kategori] = 'Elektronik') untuk irisan terkunci. 3) Gunakan ALL(Dim_Wilayah) untuk menghapus filter wilayah saat menghitung penyebut persentase kontribusi. 4) Uji hasil di visual Table/Matrix bersama beberapa slicer aktif.</p>
<h4>Contoh &amp; latihan</h4><p>Total penjualan nasional Rp50 miliar dan Jakarta Rp15 miliar. Dengan Pangsa Wilayah = DIVIDE([Total Omzet], CALCULATE([Total Omzet], ALL(Dim_Wilayah))), baris Jakarta menampilkan 30,0% (15 M / 50 M), bukan 100% seperti ketika penyebut ikut tersaring menjadi Rp15 miliar. Latihan: tulis ekspresi DAX untuk menghitung total omzet khusus kanal Online yang tidak berubah walau pengguna memfilter kanal lain.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas transisi konteks mendalam (context transition) untuk pemodelan DAX tingkat ahli.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 13B dan langsung diterapkan pada Time Intelligence Bab 14A. Sumber: Microsoft Learn (Learn DAX basics in Power BI Desktop).</p>
<h4>Kesalahan umum</h4><p>Memakai ALL(Fakta_Jual) untuk menghitung penyebut ketika sebenarnya hanya ingin mengabaikan satu kolom slicer wilayah, sehingga slicer tanggal pun ikut mati.</p>
</details>
<details>
<summary><h3>D. Fungsi iterator (SUMX, AVERAGEX) versus agregasi langsung</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih antara SUM() cepat dan SUMX()/AVERAGEX() saat perlu menghitung ekspresi per baris tanpa membuat kolom fisik.</p>
<h4>Poin bahasan</h4><ul><li>Agregasi langsung: SUM(Kolom) sangat cepat karena membaca satu kolom terkompresi.</li><li>Iterator SUMX(Tabel, Harga * Kuantitas): mengalikan dulu di tiap baris, baru menjumlahkan hasilnya.</li><li>Perbedaan hasil fatal antara SUM(Qty) * SUM(Harga) vs SUMX(Fakta, Qty * Harga).</li><li>Menghindari penggunaan SUMX di atas fungsi FILTER(Seluruh_Tabel_Fakta, ...) yang boros memori.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi iterator (berakhiran X seperti SUMX, AVERAGEX, COUNTX) membuat row context sementara untuk mengevaluasi ekspresi baris demi baris, lalu menggabungkan hasilnya menjadi satu nilai skalar.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Jika kolom total baris (LineTotal) sudah tersedia di sumber, pakai SUM(Fakta[LineTotal]). 2) Jika hanya ada Qty dan Harga_Satuan, pakai SUMX(Fakta, Fakta[Qty] * Fakta[Harga_Satuan]) alih-alih menambah kolom terhitung besar. 3) Untuk memfilter baris sebelum SUMX, arahkan FILTER ke tabel dimensi kecil jika memungkinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Transaksi 1: Qty 2 × Rp100.000 = Rp200.000. Transaksi 2: Qty 5 × Rp20.000 = Rp100.000. Hasil benar SUMX: Rp300.000. Jika keliru menulis SUM(Qty) * SUM(Harga), hasilnya menjadi 7 × Rp120.000 = Rp840.000 (meleset +180%). Latihan: tulis rumus AVERAGEX untuk menghitung rata-rata pendapatan harian per tanggal dari tabel transaksi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas variabel DAX lanjutan dengan ADDCOLUMNS/SUMMARIZECOLUMNS.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 13C dan menjadi bagian optimasi Bab 14E. Sumber: Microsoft Learn (Learn DAX basics in Power BI Desktop).</p>
<h4>Kesalahan umum</h4><p>Membuat kolom fisik baru di tabel 20 juta baris hanya untuk menyimpan Qty * Harga ketika SUMX sudah lebih hemat RAM.</p>
</details>
<details>
<summary><h3>E. Fungsi DIVIDE, penanganan blank, dan variabel VAR/RETURN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti operator / dengan DIVIDE() serta merapikan logika bertingkat memakai blok VAR ... RETURN.</p>
<h4>Poin bahasan</h4><ul><li>Keunggulan DIVIDE(pembilang, penyebut, alternatif): aman terhadap pembagian nol dan lebih rapi daripada IF(den=0, ...).</li><li>Menghindari pengubahan BLANK() menjadi 0 secara paksa agar baris kategori kosong tidak membanjiri matriks.</li><li>Menggunakan VAR untuk menyimpan hasil perantara dan mencegah mesin menghitung ekspresi yang sama dua kali.</li><li>Konvensi penamaan variabel jelas dan komentar singkat (// atau --).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Blok VAR ... RETURN mendefinisikan variabel lokal yang hanya dievaluasi satu kali di konteks filter saat itu, meningkatkan keterbacaan sekaligus performa rumus DAX.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Selalu tulis rasio dengan DIVIDE(A, B) (default mengembalikan BLANK() bila B = 0, atau 0 jika konteks bisnis mewajibkan). 2) Pecah rumus lebih dari 2 baris ke dalam blok VAR _Aktual = ..., VAR _Target = ..., lalu RETURN DIVIDE(_Aktual - _Target, _Target). 3) Uji nilai kosong/nol pada kartu KPI agar tidak muncul Infinity atau NaN.</p>
<h4>Contoh &amp; latihan</h4><p>Menghitung pertumbuhan YoY yang bersih: VAR _Kini = [Total Omzet]; VAR _Lalu = [Omzet Tahun Lalu]; RETURN IF(NOT ISBLANK(_Lalu), DIVIDE(_Kini - _Lalu, _Lalu)). Jika cabang baru buka tahun ini (_Lalu kosong), grafik menampilkan blank bersih, bukan lonjakan palsu +∞%. Latihan: tulis ulang rumus margin kotor dengan VAR dan DIVIDE.</p>
<h4>Batas Cakupan</h4><p>Pembahasan fungsi time intelligence lanjutan dipusatkan pada Bab 14A.</p>
<h4>Keterkaitan</h4><p>Menutup dasar DAX dan mempersiapkan teknik lanjutan di Bab 14. Sumber: Microsoft Learn (Learn DAX basics in Power BI Desktop).</p>
<h4>Kesalahan umum</h4><p>Menambahkan + 0 di ujung semua measure sehingga 500 produk yang tidak terjual ikut muncul sebagai baris nol panjang di tabel.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Power BI Lanjutan: Time Intelligence, Bookmarks, dan Optimasi DAX</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fitur lanjutan Power BI untuk perbandingan kalender otomatis, navigasi interaktif seperti aplikasi, tema desain JSON korporat, dan optimasi kecepatan layar.</p>
<details>
<summary><h3>A. Time intelligence: TOTALYTD, SAMEPERIODLASTYEAR, dan DATEADD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun measure YTD, YoY, MoM, dan rata-rata bergulir menggunakan fungsi time intelligence DAX.</p>
<h4>Poin bahasan</h4><ul><li>Syarat mutlak: relasi ke Dim_Tanggal kontinu yang ditandai Mark as date table (Bab 9D).</li><li>Rumus inti: TOTALYTD([Total Omzet], Dim_Tanggal[Tanggal]) untuk akumulasi tahun berjalan.</li><li>SAMEPERIODLASTYEAR(Dim_Tanggal[Tanggal]) dan DATEADD(..., -1, MONTH) untuk pembanding periode lalu.</li><li>Rolling 12 bulan / 30 hari menggunakan DATESINPERIOD(Dim_Tanggal[Tanggal], MAX(Dim_Tanggal[Tanggal]), -30, DAY).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi time intelligence di DAX memanipulasi himpunan tanggal pada filter context untuk mengambil rentang periode sebelumnya, akumulasi tahunan, atau jendela bergulir secara dinamis.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan Dim_Tanggal bebas celah hari dan ditandai sebagai Date Table. 2) Buat measure dasar [Omzet LY] = CALCULATE([Total Omzet], SAMEPERIODLASTYEAR(Dim_Tanggal[Tanggal])). 3) Bangun [YoY %] = DIVIDE([Total Omzet] - [Omzet LY], [Omzet LY]). 4) Untuk bulan belum selesai, batasi pembanding agar apple-to-apple terhadap hari berjalan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 15 Juli 2026, jika total omzet dari 1–15 Juli 2026 sebesar Rp4,8 M dan 1–15 Juli 2025 sebesar Rp4,2 M, fungsi SAMEPERIODLASTYEAR di atas tabel terfilter tepat hingga 15 Juli menghasilkan +14,3% YoY. Latihan: tulis ekspresi DAX untuk menghitung Rolling 3-Month Sales di Power BI.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas kalender 4-4-5 ritel khusus kustom tanpa pustaka tanggal tambahan.</p>
<h4>Keterkaitan</h4><p>Menyambung aturan YoY/MoM di Bab 4C dan Dim_Tanggal di Bab 9D. Sumber: Microsoft Learn (DAX Basics &amp; Power BI Modeling Guidance).</p>
<h4>Kesalahan umum</h4><p>Memakai kolom tanggal dari tabel transaksi langsung di SAMEPERIODLASTYEAR sehingga hasil periode lalu tidak cocok akibat hari libur tanpa transaksi.</p>
</details>
<details>
<summary><h3>B. Field Parameters untuk mengganti metrik dan dimensi dinamis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun Field Parameter bawaan Power BI untuk memangkas jumlah halaman laporan yang duplikat.</p>
<h4>Poin bahasan</h4><ul><li>Cara kerja Modeling → New parameter → Fields.</li><li>Satu grafik utama yang dapat diganti sumbu kategori (Wilayah, Kanal, Kategori Produk) dengan satu klik.</li><li>Satu grafik yang dapat beralih antar-measure (Total Omzet, Total Margin, Jumlah Unit).</li><li>Opsi mengatur format label dinamis agar satuan Rp dan % tampil sesuai pilihan aktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Field Parameter adalah tabel parameter DAX otomatis yang menyimpan referensi ke beberapa kolom dimensi atau measure sehingga pengguna dapat mengganti struktur visual langsung dari slicer.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buka Modeling → New parameter → Fields. 2) Pilih 3–4 metrik atau dimensi yang ingin dibandingkan. 3) Centang Add slicer to this page lalu ubah slicer menjadi gaya tombol horizontal (Tile). 4) Tarik field parameter tersebut ke rak sumbu Y atau X grafik utama.</p>
<h4>Contoh &amp; latihan</h4><p>Alih-alih membuat 3 halaman terpisah untuk grafik tren Omzet, tren Profit, dan tren Unit, satu grafik tunggal berbekal Field Parameter menghemat 66% pekerjaan pemeliharaan sekaligus memudahkan eksekutif membandingkan ketiga metrik di tempat yang sama. Latihan: sebutkan 3 dimensi yang cocok digabung dalam satu Field Parameter untuk dashboard layanan pelanggan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas Calculation Groups tingkat lanjut via Tabular Editor.</p>
<h4>Keterkaitan</h4><p>Menjadi padanan native Power BI untuk teknik parameter pengalih Tableau (Bab 8C dan Bab 11E). Sumber: Microsoft Learn (DAX Basics &amp; Power BI Modeling Guidance).</p>
<h4>Kesalahan umum</h4><p>Memasukkan 15 metrik berbeda satuan (persen, rupiah, hari, rasio) ke dalam satu slicer tanpa penjelasan label satuan yang jelas.</p>
</details>
<details>
<summary><h3>C. Bookmarks, tombol navigasi, dan Selection Pane</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan kombinasi Selection Pane, Bookmarks, dan Buttons untuk tombol Reset Filter, panel filter lipat, dan peralihan tampilan.</p>
<h4>Poin bahasan</h4><ul><li>Tiga opsi kunci Bookmark: Data (simpan status filter), Display (sembunyikan/tampilkan objek), dan Current page.</li><li>Membangun panel filter lipat (collapsible filter drawer) untuk melegakan ruang grafik.</li><li>Membuat tombol Reset All Filters sekali klik.</li><li>Menggunakan Page Navigator otomatis agar tidak memelihara tombol halaman satu per satu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bookmark menyimpan snapshot status tampilan halaman (kondisi filter dan visibilitas objek). Selection Pane mengendalikan urutan tumpukan dan status tampil/sembunyi tiap elemen visual.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Beri nama jelas setiap objek di Selection Pane (mis. Panel_Filter, Btn_Tutup). 2) Untuk membuat panel filter lipat, buat Bookmark Filter_Tampil dan Filter_Tutup dengan opsi Data dimatikan (hanya Display aktif agar pilihan slicer tidak ikut tereset). 3) Tautkan tombol ikon corong dan tombol X ke kedua Bookmark tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Halaman ringkasan awalnya dipenuhi 5 slicer di sisi kiri (memakan 240 px). Setelah dipindah ke collapsible filter drawer via Bookmark, ruang grafik melebar +22% dan filter tetap tersedia kapan pun diklik. Latihan: sebutkan opsi Bookmark mana yang harus dicentang vs dimatikan untuk membuat tombol Reset Filters.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas embedding Power BI JavaScript SDK pada portal web eksternal.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 7E dan dipakai pada paparan eksekutif Bab 16D. Sumber: Microsoft Learn (DAX Basics &amp; Power BI Modeling Guidance).</p>
<h4>Kesalahan umum</h4><p>Membiarkan opsi Data tetap tercentang pada bookmark peralihan tampilan grafik sehingga filter tahun pengguna mendadak kembali ke tahun lama.</p>
</details>
<details>
<summary><h3>D. Format bersyarat dan tema JSON korporat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan conditional formatting berbasis measure DAX serta menyusun berkas tema JSON sederhana untuk konsistensi merek.</p>
<h4>Poin bahasan</h4><ul><li>Tiga bentuk conditional formatting: warna batang/teks dinamis via measure warna hex ('#0F766E'), data bar dalam tabel, dan ikon ▲/▼.</li><li>Struktur minimal tema JSON Power BI: name, dataColors, background, foreground, dan textClasses.</li><li>Memastikan warna tema tetap ramah buta warna sesuai Bab 2E.</li><li>Memanfaatkan tema bersama di seluruh proyek tim BI agar gaya seragam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tema JSON adalah berkas konfigurasi teks ringan yang mengatur palet warna bawaan, font, dan properti visual default untuk seluruh halaman dalam file .pbix sekaligus.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pilih 6–8 kode warna hex resmi korporat yang telah diuji kontrasnya. 2) Simpan konfigurasi dasar dalam berkas tema_korporat.json. 3) Impor melalui View → Themes → Browse for themes. 4) Untuk sorotan kondisional, buat measure [Warna_Status] = IF([YoY %] &gt;= 0, '#1D4ED8', '#C2410C') lalu tautkan pada opsi Field value.</p>
<h4>Contoh &amp; latihan</h4><p>Tim analis mengelola 8 laporan departemen berbeda. Dengan menyepakati satu file tema JSON (Segoe UI, latar #F8FAFC, aksen biru #1D4ED8 dan oranye #EA580C), seluruh laporan langsung terasa sebagai satu kesatuan produk resmi. Latihan: tuliskan potongan JSON sederhana yang hanya mendefinisikan name dan 4 warna dataColors.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian penuh setiap kelas visual SVG di skema JSON 2.0.</p>
<h4>Keterkaitan</h4><p>Menyambung prinsip aksesibilitas Bab 2E dan konsistensi kartu KPI Bab 7C. Sumber: Microsoft Learn (DAX Basics &amp; Power BI Modeling Guidance).</p>
<h4>Kesalahan umum</h4><p>Mewarnai manual 40 visual satu per satu di kanvas sehingga saat warna merek berubah, seluruh laporan harus disunting ulang berjam-jam.</p>
</details>
<details>
<summary><h3>E. Performance Analyzer dan prinsip optimasi tabel besar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Performance Analyzer, membaca rincian durasi tiap visual, dan menerapkan 4 teknik optimasi DAX paling berdampak.</p>
<h4>Poin bahasan</h4><ul><li>Tiga kolom durasi di Performance Analyzer: DAX query, Visual display, dan Other.</li><li>Mendeteksi visual paling lambat dan menyalin kuerinya untuk diperiksa.</li><li>Optimasi cepat: kurangi jumlah visual per halaman, hindari tabel mentah ribuan baris tanpa filter, simpan kalkulasi perantara di VAR.</li><li>Memahami bahwa durasi Other besar menandakan terlalu banyak visual mengantre di satu halaman.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Performance Analyzer adalah panel bawaan Power BI Desktop (Optimize → Performance analyzer) yang mencatat waktu milidetik setiap visual dari eksekusi kueri hingga selesai digambar di layar.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buka halaman kosong terlebih dahulu, nyalakan Start recording, lalu pindah ke halaman target. 2) Klik Refresh visuals dan urutkan dari total milidetik terbesar. 3) Jika DAX query &gt; 1.500 ms, periksa rumus iterator/filter atau ukuran kolom model (Bab 10D). 4) Jika Other besar, kurangi visual yang tidak esensial atau pecah ke tab kedua.</p>
<h4>Contoh &amp; latihan</h4><p>Satu halaman Power BI memiliki 16 visual (termasuk 3 tabel rincian) dan butuh 8,4 detik untuk dimuat. Setelah memindahkan 2 tabel rincian ke halaman Drill-through dan mengganti FILTER(Fakta, ...) dengan KEEPFILTERS, waktu muat turun menjadi 1,9 detik. Latihan: tafsirkan apa yang harus diperbaiki jika suatu visual menunjukkan DAX query: 80 ms, Visual display: 220 ms, Other: 3.400 ms.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrofilan lanjutan menggunakan DAX Studio server traces tingkat arsitek.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 10D (Ukuran Model) dan sejajar dengan Performance Recorder Tableau Bab 12E. Sumber: Microsoft Learn (DAX Basics &amp; Power BI Modeling Guidance).</p>
<h4>Kesalahan umum</h4><p>Memasang 10 visual kartu KPI terpisah satu per satu padahal New Card Visual dapat menampilkan 5 KPI dalam satu kueri gabungan.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Looker Studio: Laporan Ringan Berbasis Cloud dan Data Blending</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas peran Looker Studio sebagai alat visualisasi web ringan dan cepat untuk tim digital, pemasaran, serta UKM yang berbasis ekosistem Google Workspace dan BigQuery.</p>
<details>
<summary><h3>A. Konektor native Google Sheets, BigQuery, dan GA4</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih konektor Looker Studio yang tepat, memahami data freshness, dan memisahkan sumber embedded dari reusable.</p>
<h4>Poin bahasan</h4><ul><li>Konektor native gratis: Google Sheets, BigQuery, Google Analytics 4 (GA4), Google Ads, dan unggah CSV.</li><li>Perbedaan Embedded data source (hanya di satu laporan) vs Reusable data source (dipakai lintas laporan).</li><li>Pengaturan Data freshness (15 menit, 1 jam, 4 jam, atau 12 jam) untuk menekan konsumsi kuota API.</li><li>Penggunaan BigQuery BI Engine / tabel agregat ketika data melebihi ratusan ribu baris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Looker Studio adalah platform pelaporan cloud berbasis peramban dari Google. Reusable data source adalah aset sumber data bersama yang dapat ditautkan ke beberapa laporan sekaligus.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Untuk data di bawah 50 ribu baris (tim kecil/operasional), hubungkan Google Sheets bertabel bersih. 2) Untuk ratusan ribu hingga jutaan baris, pindahkan ke BigQuery lalu hubungkan Looker Studio ke tabel ringkasan/partisi. 3) Gunakan Reusable data source untuk proyek tim agar perubahan rumus berlaku terpusat. 4) Atur Data freshness ke 12 jam bila data hanya berubah harian.</p>
<h4>Contoh &amp; latihan</h4><p>Agensi digital mengelola 12 laporan klien bulanan yang memadukan GA4 dan Google Ads. Dengan membuat koneksi standar dan menyetel data freshness 12 jam, laporan terbuka lancar tanpa terbentur batas kuota harian API GA4. Latihan: tentukan pilihan konektor dan data freshness untuk dashboard kampanye media sosial mingguan sebuah brand lokal.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan LookML pada platform enterprise Google Cloud Looker penuh.</p>
<h4>Keterkaitan</h4><p>Melengkapi peta perbandingan alat pada Bab 1B dan Bab 18D. Sumber: Looker Studio Help (Blended data calculated fields).</p>
<h4>Kesalahan umum</h4><p>Menghubungkan Looker Studio langsung ke kueri kustom BigQuery berat tanpa partisi tanggal sehingga biaya pemindaian naik setiap kali pengguna membuka laporan.</p>
</details>
<details>
<summary><h3>B. Calculated field, CASE WHEN, dan fungsi regex dasar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat calculated field berbasis CASE WHEN, REGEXP_MATCH, dan agregasi rasio aman di Looker Studio.</p>
<h4>Poin bahasan</h4><ul><li>Sintaks dasar: SUM(Revenue) / SUM(Sessions) untuk metrik rasio (hindari rata-rata dari kolom persen).</li><li>Pengelompokan saluran menggunakan CASE WHEN REGEXP_MATCH(Source, 'ig|instagram') THEN 'Instagram' ELSE 'Lainnya' END.</li><li>Membersihkan parameter URL/UTM menggunakan REGEXP_EXTRACT.</li><li>Perbedaan field tingkat sumber data (dapat dipakai ulang) vs tingkat grafik (khusus satu visual).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Calculated field di Looker Studio memakai sintaks mirip SQL ringan dengan dukungan fungsi regex RE2 untuk mengelompokkan string kampanye dan membersihkan label secara otomatis.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buka Resource → Manage added data sources → Edit → Add a field. 2) Beri nama field deskriptif (mis. Rasio Konversi). 3) Untuk kategori kompleks, susun CASE WHEN ... THEN ... ELSE ... END berurutan dari pola paling spesifik ke paling umum. 4) Pastikan tipe data akhir (Currency, Percent, Duration) sudah benar.</p>
<h4>Contoh &amp; latihan</h4><p>Data UTM pemasaran menulis 'fb', 'facebook', 'FB_Ads', dan 'meta_fb'. Satu calculated field memakai REGEXP_MATCH(LOWER(Source), 'fb|facebook|meta') menyatukan keempatnya menjadi 'Meta/Facebook' sehingga grafik batang tidak terpecah menjadi 4 baris. Latihan: tulis rumus CASE WHEN untuk mengelompokkan nilai keranjang belanja menjadi 'Kecil (&lt;Rp100rb)', 'Menengah (Rp100rb–Rp500rb)', dan 'Besar (&gt;Rp500rb)'.</p>
<h4>Batas Cakupan</h4><p>Tidak mendukung ekspresi LOD kompleks selevel Tableau atau iterator DAX.</p>
<h4>Keterkaitan</h4><p>Menyambung dasar calculated field lintas alat pada Bab 11C dan Bab 13B. Sumber: Looker Studio Help (Blended data calculated fields).</p>
<h4>Kesalahan umum</h4><p>Membuat perhitungan di tingkat satu grafik saja lalu harus mengetik ulang rumus yang sama pada 7 grafik lain.</p>
</details>
<details>
<summary><h3>C. Data blending: jenis join dan batas performa</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonfigurasi data blending (Left/Inner/Outer Join) dan membuat calculated field pasca-blend dengan benar.</p>
<h4>Poin bahasan</h4><ul><li>Anatomi data blending: memilih tabel kiri utama, tabel kanan, kunci join (join condition), dan dimensi/metrik yang dibawa.</li><li>Paling aman: Left Outer Join dengan tabel tanggal atau tabel transaksi penuh di sisi kiri.</li><li>Pembuatan calculated field pada tabel hasil blend, misalnya ROAS = Revenue / Ad Spend.</li><li>Batas praktis: maksimal 5 sumber; lambat bila dijalankan di atas data besar tanpa pra-agregasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Data blending di Looker Studio adalah penggabungan di sisi laporan (client/report-level join) yang menggabungkan tabel hasil agregasi dari dua atau lebih sumber berdasarkan kunci bersama seperti Tanggal atau Nama_Kampanye.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan kedua sumber memakai format kunci identik (mis. keduanya bertipe Date YYYYMMDD, bukan teks campuran). 2) Pilih Left Outer agar baris tanggal utama tidak hilang saat satu platform tidak memiliki data. 3) Untuk rasio gabungan (mis. biaya per konversi), buat calculated field pada hasil blend menggunakan SUM(Biaya) / SUM(Konversi). 4) Bila join sering dipakai di banyak laporan, pindahkan join ke SQL/BigQuery.</p>
<h4>Contoh &amp; latihan</h4><p>Tim pemasaran menggabungkan data biaya iklan dari Google Ads (Rp40 juta) dengan transaksi aktual dari Google Sheets (Rp180 juta) melalui kunci Tanggal untuk menghitung ROAS harian = 4,5x. Nilai kosong di sisi biaya (hari tanpa iklan) ditangani dengan IFNULL(Cost, 0). Latihan: tentukan tabel mana yang harus ditaruh di sisi kiri saat menggabungkan tabel Semua Transaksi dan tabel Biaya Iklan.</p>
<h4>Batas Cakupan</h4><p>Tidak menggantikan transformasi ETL SQL JOIN di gudang data (dirujuk ke Buku 15 dan Buku 25).</p>
<h4>Keterkaitan</h4><p>Menyambung model data Bab 9 dan memberi gambaran batas Looker Studio untuk Bab 18D. Sumber: Looker Studio Help (Blended data calculated fields).</p>
<h4>Kesalahan umum</h4><p>Melakukan blending pada tabel transaksi 100 ribu baris dengan kunci teks bebas yang tidak konsisten sehingga grafik gagal memuat (system error).</p>
</details>
<details>
<summary><h3>D. Kontrol filter, rentang tanggal, dan scorecard perbandingan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan Date range control, Scorecard dengan delta otomatis, dan kontrol filter dropdown di Looker Studio.</p>
<h4>Poin bahasan</h4><ul><li>Meletakkan Date range control di pojok kanan atas sebagai komponen Report-level agar berlaku di semua halaman.</li><li>Pengaturan Comparison date range pada Scorecard: Previous period vs Previous year.</li><li>Penerapan Control (Drop-down list, Fixed-size list, Slider) yang selaras dengan tata letak header.</li><li>Penggunaan Reference line dan Cross-filtering bawaan grafik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Komponen Report-level di Looker Studio otomatis muncul dan terhubung pada posisi identik di seluruh halaman laporan, menghemat waktu duplikasi elemen header.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Atur judul laporan, logo, dan Date range control menjadi Make report-level. 2) Pilih rentang default seperti Last 30 days atau This year to date. 3) Pada setiap Scorecard, aktifkan Comparison date range = Previous year (atau Previous period) dan periksa warna naik/turun (balikkan warna untuk metrik biaya/keluhan). 4) Uji cross-filtering pada grafik batang.</p>
<h4>Contoh &amp; latihan</h4><p>Kartu Scorecard 'Biaya Pengiriman per Paket' naik dari Rp14.200 ke Rp15.800 (+11,3%). Warna bawaan menampilkan hijau karena dianggap 'naik'. Mengubah setelan warna naik menjadi oranye/merah memastikan kenaikan biaya terbaca sebagai peringatan, bukan pencapaian. Latihan: sebutkan 3 metrik bisnis yang arti positif/negatif warnanya wajib dibalik.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemrograman Visualisasi Komunitas berbasis JavaScript.</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip kartu KPI Bab 7C dan warna aksesibel Bab 2E di Looker Studio. Sumber: Looker Studio Help (Blended data calculated fields).</p>
<h4>Kesalahan umum</h4><p>Memasang filter dengan Report-level untuk dimensi yang ternyata tidak dimiliki oleh sumber data di Halaman 3 sehingga Halaman 3 menampilkan pesan error.</p>
</details>
<details>
<summary><h3>E. Templat berbagi, pengiriman email terjadwal, dan batas kuota</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengatur hak berbagi, menjadwalkan pengiriman PDF berkala, serta mewaspadai batas kuota API konektor cloud.</p>
<h4>Poin bahasan</h4><ul><li>Opsi berbagi: Viewer (hanya baca), Editor, serta tautan domain kantor (hindari Anyone with the link untuk data internal).</li><li>Penggunaan Viewer's credentials vs Owner's credentials (agar pembaca tidak perlu akses langsung ke file Sheets mentah).</li><li>Jadwal pengiriman email otomatis (harian/mingguan) berisi tangkapan PDF dan tautan laporan.</li><li>Kendala kuota GA4 API dan keterbatasan performa untuk organisasi dengan kebutuhan RLS kompleks.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Owner's credentials memungkinkan pembaca melihat grafik yang sudah diringkas tanpa diberi akses membaca seluruh tabel mentah sumber. Penjadwalan email mengirimkan salinan PDF berkala langsung ke kotak masuk stakeholder.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Verifikasi setelan kredensial data sebelum berbagi. 2) Batasi akses ke email spesifik atau domain organisasi. 3) Atur Schedule delivery misalnya setiap Senin pukul 08.00 WIB dengan filter halaman yang relevan. 4) Cantumkan tautan kembali ke laporan interaktif di badan email.</p>
<h4>Contoh &amp; latihan</h4><p>Manajer pemasaran menerima ringkasan PDF 2 halaman setiap Senin pukul 08.00 WIB yang memperlihatkan biaya iklan, jumlah prospek, dan ROAS mingguan tanpa perlu mengingat tautan bookmark baru. Latihan: jelaskan risiko keamanan jika sebuah laporan keuangan internal dibagikan dengan opsi Public on the web.</p>
<h4>Batas Cakupan</h4><p>Pembahasan regulasi privasi data UU PDP dan tata kelola enterprise dirujuk ke Buku 28.</p>
<h4>Keterkaitan</h4><p>Menutup bagian Looker Studio dan mengarahkan ke teknik cerita visual Bab 16. Sumber: Looker Studio Help (Blended data calculated fields).</p>
<h4>Kesalahan umum</h4><p>Memakai Viewer's credentials saat membagikan laporan ke direksi yang tidak memiliki akses BigQuery sehingga layar direksi dipenuhi pesan 'Configuration error'.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Cerita Visual di Dalam Alat BI: Anotasi, Sorotan, dan Ekspor Eksekutif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan storytelling secara teknis langsung di dalam antarmuka Tableau, Power BI, dan Looker Studio—menggunakan sorotan warna, judul temuan, anotasi, dan ekspor presentasi rapi. (Teori narasi dan UX dibahas terpisah di Buku 26.)</p>
<details>
<summary><h3>A. Menyorot satu batang berwarna dan meredupkan konteks</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis logika warna sederhana untuk menyorot satu entitas fokus (target/tertinggi/terendah/pilihan filter) dan meredupkan sisanya.</p>
<h4>Poin bahasan</h4><ul><li>Membuat calculated field / measure warna: IF [Cabang] = 'Bandung' THEN 'Fokus' ELSE 'Lainnya' END.</li><li>Penerapan dinamis dengan Parameter: sorot cabang yang dipilih pengguna tanpa menyembunyikan pembandingnya.</li><li>Penggunaan warna abu-abu lembut (#CBD5E1) untuk seri latar dan satu aksen tegas (#1D4ED8 atau #D97706) untuk seri fokus.</li><li>Mengunci konsistensi warna seri fokus yang sama di seluruh grafik pada satu halaman.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sorotan selektif (selective highlighting) mempertahankan konteks penuh di latar abu-abu sambil mengarahkan perhatian langsung ke satu item melalui kontras warna tunggal.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buat kolom/measure klasifikasi dua nilai: 'Fokus' dan 'Konteks'. 2) Seret field tersebut ke Color (Tableau) atau gunakan Conditional formatting (Power BI). 3) Berikan warna aksen kuat untuk 'Fokus' dan abu netral untuk 'Konteks'. 4) Matikan legenda bila judul grafik sudah menyebut entitas fokusnya.</p>
<h4>Contoh &amp; latihan</h4><p>Grafik batang penjualan 10 wilayah menampilkan 9 wilayah abu-abu lembut dan 1 wilayah pilihan ('Makassar') biru tua dengan label nilai tebal di ujung batang. Pembaca langsung melihat posisi peringkat Makassar relatif terhadap seluruh wilayah lain. Latihan: tulis logika warna DAX untuk menyorot hanya 3 cabang dengan pencapaian di bawah 80% target.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas struktur alur cerita narasi UX (context-insight-action) yang dibahas mendalam di Buku 26.</p>
<h4>Keterkaitan</h4><p>Mengoperasionalkan prinsip atribut pra-atentif Bab 2B langsung di dalam perangkat BI. Sumber: Knaflic (2015, Storytelling with Data); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memakai 10 warna terang berbeda pada satu grafik batang sehingga teknik penonjolan kehilangan seluruh dayanya.</p>
</details>
<details>
<summary><h3>B. Judul dinamis berbasis temuan (bukan label generik)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis judul statis maupun dinamis berbasis rumus yang merangkum inti temuan visual beserta periode dan satuannya.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan judul label ('Grafik Omzet 2026') vs judul temuan ('Omzet Tumbuh 14% YoY, Dipimpin Jawa Barat').</li><li>Membuat judul dinamis Power BI ('Kinerja ' &amp; SELECTEDVALUE(Dim_Wilayah[Nama], 'Nasional') &amp; ' — ' &amp; FORMAT([YoY %], '+0,0%;-0,0%')).</li><li>Memasukkan parameter/filter aktif ke dalam judul Tableau menggunakan menu Insert.</li><li>Menempatkan satuan dan rentang tanggal di subjudul abu gelap agar judul utama tetap tajam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Judul berbasis temuan (action title) menyatakan kesimpulan utama yang terbaca dari grafik dalam satu kalimat padat (maksimal 12–15 kata), didampingi subjudul teknis berisi metrik, satuan, dan periode.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Ajukan pertanyaan: 'Jika pembaca hanya sempat membaca judul grafik ini, apa satu fakta yang wajib mereka tahu?'. 2) Untuk laporan statis/ekspor bulanan, tulis kesimpulan + angka pendukung di judul. 3) Untuk dashboard interaktif, gunakan judul dinamis yang berubah sesuai pilihan slicer. 4) Selalu cantumkan satuan di subjudul.</p>
<h4>Contoh &amp; latihan</h4><p>Judul lama: 'Grafik SLA Pengiriman'. Judul baru: 'Keterlambatan Antar-Pulau Naik ke 18% pada Agustus 2026' dengan subjudul 'Persentase paket tiba &gt;3 hari | Sumber: Sistem Logistik, n = 42.100 paket'. Latihan: ubah 3 judul generik ('Tren Churn', 'Sebaran Skor', 'Biaya vs Target') menjadi judul berbasis temuan lengkap.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penulisan laporan naratif eksekutif panjang atau copywriting presentasi.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 16A dan mempercepat pemahaman pada ekspor PDF Bab 16E. Sumber: Knaflic (2015, Storytelling with Data); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Memasang judul temuan statis ('Penjualan Tertinggi di Jakarta') pada dashboard interaktif yang saat difilter ke kuartal lain justru salah fakta.</p>
</details>
<details>
<summary><h3>C. Anotasi titik, area, dan garis referensi target</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memasang reference line, reference band, dan annotation yang tahan perubahan skala filter.</p>
<h4>Poin bahasan</h4><ul><li>Memakai Reference Line (rata-rata, median, target tetap) di Tableau dan Analytics pane di Power BI.</li><li>Memakai Reference Band untuk menandai zona normal atau kuartal musiman (mis. periode Ramadan).</li><li>Memilih jenis anotasi Tableau: Mark (melekat ke titik data) vs Area (mengambang di posisi layar).</li><li>Menghindari penumpukan kotak teks yang memotong garis grafik saat rentang tanggal berubah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reference line adalah garis bantu horisontal atau vertikal berbasis nilai konstan maupun agregasi (rata-rata/median). Anotasi Mark bergerak mengikuti titik data saat filter berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tambahkan garis target putus-putus abu gelap dan beri label langsung di ujung garis ('Target: 95%'). 2) Gunakan Reference Band transparan lembut untuk periode promosi besar. 3) Tambahkan maksimal 2–3 anotasi singkat pada puncak/lembah terpenting. 4) Uji pergeseran posisi teks saat filter tanggal diubah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada grafik batang tingkat kehadiran harian 12 cabang, garis referensi vertikal di angka 95% (Target Perusahaan) dan rata-rata 91,4% langsung memisahkan cabang yang sudah memenuhi standar dari yang membutuhkan tindak lanjut. Latihan: tentukan apakah penjelasan 'Migrasi Sistem 12 Mei' lebih aman memakai anotasi Mark atau Area.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas penyuntingan vektor ilustrasi di Adobe Illustrator atau Figma.</p>
<h4>Keterkaitan</h4><p>Mengimplementasikan konsep anotasi deret waktu Bab 4E secara teknis di perangkat BI. Sumber: Knaflic (2015, Storytelling with Data); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Menempelkan kotak teks bebas (floating text) sebagai anotasi titik tertentu sehingga ketika filter berubah, panah penunjuk malah mengarah ke ruang kosong.</p>
</details>
<details>
<summary><h3>D. Menata alur baca paparan direksi dengan halaman dan bookmark</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun urutan tampilan meeting-ready di dalam Tableau (Story Points) atau Power BI (Bookmarks) tanpa memindah tangkapan layar manual.</p>
<h4>Poin bahasan</h4><ul><li>Urutan standar 4 bingkai rapat direksi: (1) Ringkasan KPI, (2) Tren &amp; Anomali, (3) Akar Masalah per Segmen, (4) Prioritas Tindak Lanjut.</li><li>Menyimpan kondisi filter yang siap dipresentasikan dalam Bookmark bernama jelas.</li><li>Menjaga agar ukuran teks cukup besar (minimal 12–14 pt) saat dibagikan lewat layar Zoom/proyektor.</li><li>Menyediakan satu tautan kembali ke mode eksplorasi bebas setelah sesi rapat selesai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Alur presentasi terkurasi (guided analytics flow) mengunci urutan tampilan dan status filter agar rapat berjalan fokus tanpa menghabiskan waktu mengutak-atik dropdown di depan audiens.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Susun 4 skenario tampilan dari pertanyaan paling luas ke paling spesifik. 2) Simpan tiap tampilan sebagai Bookmark (Power BI) atau Story Point (Tableau). 3) Sembunyikan panel filter berat selama mode paparan. 4) Uji navigasi penuh dalam mode Full Screen di resolusi proyektor 1280×720 atau 1920×1080.</p>
<h4>Contoh &amp; latihan</h4><p>Sebelumnya analis menghabiskan 5 menit rapat direksi untuk mengganti filter tahun, wilayah, dan produk secara manual. Dengan 4 Story Points siap klik, paparan utama selesai dalam 6 menit dan sisa waktu dipakai untuk membahas keputusan bisnis. Latihan: susun daftar 4 tampilan berurutan untuk evaluasi rapat kinerja cabang kuartalan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teknik berbicara di depan umum atau struktur slide PowerPoint korporat (dirujuk ke Buku 26).</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 12F (Story Points) dan Bab 14C (Bookmarks). Sumber: Knaflic (2015, Storytelling with Data); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Mempresentasikan dashboard langsung dengan font 8 pt dan filter belum diatur sehingga audiens sulit membaca angka dari jarak 3 meter.</p>
</details>
<details>
<summary><h3>E. Ekspor PDF, PPTX, dan cetak rapat tanpa terpotong</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengekspor dashboard Tableau, Power BI, dan Looker Studio ke PDF/PowerPoint/PNG tanpa elemen terpotong atau kehilangan angka.</p>
<h4>Poin bahasan</h4><ul><li>Menyelaraskan rasio halaman dashboard dengan rasio slide/kertas (16:9 untuk PPTX/PDF lanskap; A4 lanskap untuk cetak).</li><li>Menghindari scrollbar tersembunyi di tabel/grafik karena PDF hanya menangkap bagian yang terlihat.</li><li>Memastikan informasi penting tidak bergantung pada hover tooltip.</li><li>Menyertakan tanggal cetak/pembaruan data dan nama pemilik laporan di footer halaman.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekspor statis membekukan tampilan visual saat itu menjadi dokumen PDF, PPTX, atau gambar PNG sehingga seluruh konteks filter, satuan, dan tanggal wajib terlihat di atas kanvas.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Atur ukuran kanvas laporan dalam rasio 16:9 (1280×720) atau A4 lanskap. 2) Periksa tidak ada tabel yang terpotong dengan scrollbar vertikal sebelum diekspor. 3) Gunakan opsi ekspor Current Values (bukan Default) jika sedang mengirim irisan cabang tertentu. 4) Buka hasil PDF dan periksa ketajaman font serta margin pinggir.</p>
<h4>Contoh &amp; latihan</h4><p>Laporan keuangan 12 bulan diekspor ke PDF dalam kondisi tabel memiliki scrollbar kanan; kolom Oktober–Desember pun hilang dari cetakan direksi. Mengubah lebar kolom agar semua 12 bulan muat tanpa scrollbar menyelesaikan masalah permanen. Latihan: sebutkan 4 item pengecekan cepat sebelum mengirim lampiran PDF dashboard via email ke manajemen.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas otomasi distribusi laporan API kustom skala ribuan penerima.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dan menjadi salah satu gerbang mutu pra-rilis Bab 18E. Sumber: Knaflic (2015, Storytelling with Data); Few (2013).</p>
<h4>Kesalahan umum</h4><p>Mengekspor tangkapan layar beresolusi rendah dengan screenshot OS buram alih-alih memakai fitur ekspor PDF/PPTX asli resolusi tinggi.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Publikasi, Keamanan Akses Dasar (RLS), dan Pemeliharaan Dashboard</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas langkah aman membagikan laporan ke banyak divisi melalui workspace, membatasi baris data per pengguna (Row-Level Security), serta menjaga agar dashboard tetap terawat dan relevan.</p>
<details>
<summary><h3>A. Arsitektur workspace dan pembagian peran Viewer, Explorer, Creator</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang struktur folder/workspace dan menetapkan hak akses prinsip hak minimum (least privilege).</p>
<h4>Poin bahasan</h4><ul><li>Pemisahan lingkungan minimal: Development/Staging (tim BI) vs Production (pengguna bisnis).</li><li>Peran pengguna: Viewer (hanya baca), Contributor/Explorer (eksplorasi terbatas), Admin/Creator (edit &amp; terbitkan).</li><li>Menggunakan Power BI Apps atau proyek resmi Tableau untuk distribusi bersih tanpa menampilkan dataset mentah.</li><li>Menghindari berbagi tautan edit ke banyak orang yang berisiko merusak rumus bersama.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Workspace (Power BI) atau Project (Tableau) adalah wadah kolaborasi dan pengaturan akses terpusat. Prinsip hak minimum berarti setiap pengguna hanya menerima izin paling rendah yang cukup untuk tugasnya.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buat minimal dua ruang: [Divisi] - Dev untuk pengembangan dan [Divisi] - Prod untuk konsumsi akhir. 2) Berikan akses Viewer kepada mayoritas pembaca bisnis. 3) Kelola keanggotaan menggunakan grup keamanan perusahaan (Azure AD/Google Group), bukan mengetik email individu satu per satu. 4) Tinjau ulang daftar akses setiap kuartal.</p>
<h4>Contoh &amp; latihan</h4><p>Satu workspace menampung 35 laporan campur aduk antara draf lama dan laporan resmi dengan 12 staf memiliki akses Admin. Setelah dirapikan menjadi workspace Prod (akses Viewer lewat App) dan Dev (khusus 3 analis), risiko penghapusan tak sengaja dan salah baca versi lama langsung hilang. Latihan: tentukan hak akses yang tepat untuk Direktur, Analis Data, Staf Cabang, dan Auditor Internal.</p>
<h4>Batas Cakupan</h4><p>Tata kelola akses enterprise menyeluruh, katalog DataHub, lineage, dan kepatuhan UU PDP dibahas khusus pada Buku 28.</p>
<h4>Keterkaitan</h4><p>Menyambung publikasi Tableau Bab 12F dan mendahului pengamanan baris RLS Bab 17B. Sumber: Microsoft Learn (Row-level security guidance in Power BI).</p>
<h4>Kesalahan umum</h4><p>Memberikan peran Member/Admin kepada semua penonton bisnis padahal peran itu membuat aturan RLS tidak berlaku sama sekali.</p>
</details>
<details>
<summary><h3>B. Row-Level Security (RLS) statis dan dinamis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun aturan Row-Level Security (RLS) statis maupun dinamis (USERPRINCIPALNAME() / USERNAME()) di Power BI dan Tableau.</p>
<h4>Poin bahasan</h4><ul><li>RLS statis: satu peran per wilayah (mis. peran Jawa_Barat: [Wilayah] = 'Jawa Barat').</li><li>RLS dinamis: satu aturan fleksibel berbasis tabel pemetaan [Email_Pengguna] → [Kode_Cabang] memakai USERPRINCIPALNAME() di Power BI atau USERNAME() di Tableau.</li><li>Menghindari aturan negasi longgar (selalu cocokkan nilai yang diizinkan secara eksplisit).</li><li>Peringatan penting: RLS di Power BI hanya membatasi peran Viewer (bukan Admin/Member/Contributor).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Row-Level Security (RLS) menyaring baris tabel secara otomatis berdasarkan identitas akun yang sedang login sehingga satu dashboard produksi dapat melayani ratusan kepala cabang tanpa perlu menduplikasi file.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Siapkan tabel keamanan Sec_Akses(Email, Kode_Cabang) tersembunyi. 2) Hubungkan ke Dim_Cabang (periksa penyebaran filter keamanan di relasi). 3) Di Power BI (Modeling → Manage Roles), tulis [Email] = USERPRINCIPALNAME(). 4) Di Power BI Service, petakan grup pengguna ke peran tersebut.</p>
<h4>Contoh &amp; latihan</h4><p>Bank daerah memiliki 28 kepala cabang yang masing-masing hanya boleh melihat portofolio cabangnya sendiri. Dengan RLS dinamis berbasis tabel Sec_Akses, satu file dashboard otomatis menampilkan cabang Surabaya bagi kepala cabang Surabaya dan tidak mengembalikan satu baris pun jika email baru belum terdaftar. Latihan: jelaskan kapan RLS statis sudah cukup dibanding wajib memakai RLS dinamis.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas enkripsi database atau kontrol akses kriptografi (dirujuk ke rumpun Keamanan Data).</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 17A dan wajib diuji melalui prosedur Bab 17C. Sumber: Microsoft Learn (Row-level security guidance in Power BI).</p>
<h4>Kesalahan umum</h4><p>Memakai pola IF(Role = 'Manager', TRUE(), [Tipe] = 'Internal') yang jika salah ketik nama peran justru membuka seluruh baris rahasia.</p>
</details>
<details>
<summary><h3>C. Uji peran (View as) dan jebakan multi-peran pada RLS</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji aturan RLS menggunakan fitur View as dan mengenali perilaku gabungan (union/permissive) ketika pengguna masuk ke dua peran.</p>
<h4>Poin bahasan</h4><ul><li>Menguji minimal 3 skenario di Power BI (View as) atau Tableau (Filter as User): pengguna normal, pengguna multi-cabang, dan email tidak terdaftar (harus tampil kosong/0 baris).</li><li>Prinsip gabungan permisif di Power BI: jika pengguna terdaftar di Peran A (Cabang 1) dan Peran B (Cabang 2), ia melihat Cabang 1 dan Cabang 2.</li><li>Memeriksa apakah kolom nilai Percent of Total atau Total Nasional ikut bocor lewat ALL().</li><li>Mengukur selisih durasi muat layar sebelum dan sesudah RLS diaktifkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prinsip permisif (union) pada RLS berarti izin lebih luas selalu menang: tidak berlaku konsep 'once denied always denied' ketika satu akun terdaftar pada dua peran berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Buka Modeling → View as, centang peran yang diuji dan masukkan email uji coba. 2) Pastikan angka KPI, grafik batang, dan tabel detail semuanya ikut tersaring. 3) Verifikasi pengguna tak terdaftar melihat layar kosong tanpa error. 4) Uji langsung dengan akun Viewer nyata di layanan cloud setelah publikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Seorang analis menguji dashboard RLS menggunakan akun Admin sendiri dan mengira semua berjalan aman. Saat diuji memakai View as dengan akun Viewer, terungkap relasi Apply security filter in both directions belum aktif sehingga grafik daftar produk masih menampilkan penjualan nasional. Latihan: tuliskan daftar 3 akun uji untuk memverifikasi RLS di perusahaan asuransi 5 regional.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pengujian penetrasi keamanan jaringan profesional.</p>
<h4>Keterkaitan</h4><p>Menyambung Bab 17B dan wajib lulus sebelum mencentang daftar periksa Bab 18E. Sumber: Microsoft Learn (Row-level security guidance in Power BI).</p>
<h4>Kesalahan umum</h4><p>Hanya menguji tampilan menggunakan akun pembuat (Owner/Admin) di Desktop tanpa pernah mensimulasikan akun Viewer di cloud.</p>
</details>
<details>
<summary><h3>D. Versioning berkas .twbx/.pbix dan dokumentasi metrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan penamaan versi berkas terstandar dan menyusun kamus metrik ringkas di dalam laporan.</p>
<h4>Poin bahasan</h4><ul><li>Konvensi nama file jelas: Dashboard_Penjualan_v2.3_2026-12.pbix (hindari Final_Banget_Fix2.pbix).</li><li>Menyimpan riwayat perubahan (changelog singkat: tanggal, pengubah, isi perubahan rumus).</li><li>Menambahkan tab tersembunyi atau panel info Catatan &amp; Definisi KPI di dalam laporan.</li><li>Pencadangan berkas produksi ke penyimpanan tim (Git/SharePoint/Drive) terpisah dari laptop individu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kamus metrik mini (metric dictionary) mencatat nama KPI, rumus bisnis, sumber tabel, frekuensi pembaruan, pemilik bisnis, dan tanggal revisi terakhir tepat di dalam atau mendampingi dashboard.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan skema nomor versi sederhana (vMayor.Minor). 2) Sebelum memodifikasi laporan produksi, salin versi sebelumnya ke folder /Arsip/. 3) Tambahkan ikon informasi (i) di header dashboard yang mengarah ke halaman Definisi Metrik. 4) Catat perubahan rumus yang memengaruhi angka historis.</p>
<h4>Contoh &amp; latihan</h4><p>Definisi 'Pelanggan Aktif' diubah dari 'transaksi 90 hari terakhir' menjadi 'transaksi 60 hari terakhir'. Karena tercatat di tab Changelog (v2.1 — 10 Nov 2026), tim direksi langsung memahami alasan angka pelanggan aktif bergeser turun tanpa panik. Latihan: buat tabel kamus metrik 4 baris untuk KPI Gross Merchandise Value (GMV) dan Net Retention Rate.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas CI/CD Git penuh dengan format PBIP/TMDL untuk tim rekayasa perangkat lunak besar.</p>
<h4>Keterkaitan</h4><p>Menyambung kontrak metrik awal Bab 1D dan mendukung pemeliharaan Bab 17E. Sumber: Microsoft Learn (Row-level security guidance in Power BI).</p>
<h4>Kesalahan umum</h4><p>Menimpa terus satu berkas produksi tanpa arsip sehingga tidak bisa kembali ke versi stabil saat perubahan rumus memicu bug angka.</p>
</details>
<details>
<summary><h3>E. Evaluasi adopsi pengguna dan pengarsipan dashboard usang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memantau metrik pemakaian (usage metrics) dan menjalankan siklus review serta pengarsipan laporan tidak aktif.</p>
<h4>Poin bahasan</h4><ul><li>Memeriksa laporan pemakaian bawaan (Power BI Usage Metrics, Tableau Traffic to Views).</li><li>Tanda dashboard mati: 0 kunjungan dalam 90 hari terakhir atau selalu diganti ekspor Excel manual.</li><li>Menjalankan wawancara singkat 10 menit bila adopsi rendah (apakah angka kurang dipercaya atau tampilan membingungkan?).</li><li>Siklus pengarsipan: beri label [ARSIP] → matikan jadwal refresh → pindahkan dari workspace produksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Utang analitis (dashboard bloat) terjadi ketika organisasi menumpuk puluhan laporan duplikat atau usang yang terus menguras kuota refresh meski tidak lagi dipakai mengambil keputusan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tinjau statistik kunjungan unik per laporan setiap akhir kuartal. 2) Kirim pemberitahuan 14 hari sebelum menonaktifkan laporan berpemakai nol. 3) Matikan jadwal refresh terlebih dahulu agar tidak membuang beban server. 4) Simpan cadangan file sumber di folder arsip berpenanda tahun.</p>
<h4>Contoh &amp; latihan</h4><p>Audit kuartalan di perusahaan distribusi menemukan 42 dashboard aktif, namun 17 di antaranya (40%) tidak dibuka sama sekali selama 4 bulan. Menonaktifkan jadwal refresh 17 laporan tersebut menghemat 35% waktu antrean gateway pagi hari. Latihan: susun 3 kriteria objektif untuk menentukan kapan sebuah dashboard harus direvisi versus diarsipkan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas strategi manajemen perubahan budaya data tingkat eksekutif.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dan mempersiapkan studi kasus terpadu Bab 18. Sumber: Microsoft Learn (Row-level security guidance in Power BI).</p>
<h4>Kesalahan umum</h4><p>Terus membangun dashboard baru setiap kali ada permintaan tanpa pernah memeriksa apakah laporan serupa sudah ada atau meninjau laporan lama yang mati.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Studi Kasus Terpadu Industri Indonesia dan Perbandingan Akhir Alat BI</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh keterampilan buku ke dalam tiga cetak biru studi kasus industri Indonesia, matriks pemilihan akhir tiga platform BI, dan daftar periksa rilis produksi.</p>
<details>
<summary><h3>A. Studi kasus: dashboard penjualan ritel FMCG multi-wilayah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang arsitektur halaman, model skema bintang, dan set KPI lengkap untuk bisnis ritel FMCG Indonesia.</p>
<h4>Poin bahasan</h4><ul><li>Model data: Fakta_Penjualan, Fakta_Target, Dim_Tanggal (penanda Ramadan/Lebaran), Dim_Produk, dan Dim_Wilayah (kode Kemendagri).</li><li>Tata letak 3 tab: (1) Ringkasan Nasional (4 KPI + bullet chart + tren YoY), (2) Peta &amp; Wilayah (proportional symbol map + batang Top 10), (3) Produk &amp; Margin (scatter diskon vs margin).</li><li>Perbandingan utama: YoY untuk menghindari bias musiman hari raya.</li><li>Distribusi: RLS dinamis per Regional Sales Manager.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kasus ritel FMCG nasional mencakup karakteristik data frekuensi tinggi, margin tipis, distribusi geografis luas kepulauan, serta lonjakan musiman tajam menjelang hari raya keagamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Bangun skema bintang dengan dua tabel fakta berbagi Dim_Tanggal dan Dim_Wilayah. 2) Normalisasi peta rasio pertumbuhan atau gunakan lingkaran proporsional untuk omzet absolut. 3) Gunakan FIXED (Tableau) atau CALCULATE (Power BI) untuk pangsa kontribusi terhadap nasional. 4) Uji navigasi drill-through dari provinsi ke rincian distributor.</p>
<h4>Contoh &amp; latihan</h4><p>Total penjualan kuartal mencapai Rp120 M (+8,2% YoY). Grafik scatter Diskon vs Margin menyingkap 6 SKU minuman ringan dengan diskon rata-rata 18% yang menghasilkan margin bersih hanya 2%, memicu penyesuaian kebijakan promo kuartal berikutnya. Latihan: tambahkan satu kartu KPI stok aman (days of inventory) beserta ambang warna peringatan.</p>
<h4>Batas Cakupan</h4><p>Seluruh angka studi kasus bersifat ilustratif agregat dan bukan data rahasia perusahaan tertentu.</p>
<h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3C, Bab 4C, Bab 6B–E, Bab 9B, dan Bab 17B. Sumber: Few (2013); Wilke (2019); Microsoft Learn; Tableau Help.</p>
<h4>Kesalahan umum</h4><p>Membandingkan omzet bulan pasca-Lebaran langsung secara MoM dengan bulan Lebaran lalu mengira penjualan anjlok secara struktural.</p>
</details>
<details>
<summary><h3>B. Studi kasus: kinerja kredit dan NPL cabang bank daerah (agregat)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun dashboard keuangan perbankan yang menjaga akurasi rasio tertimbang, akses RLS per cabang, dan transparansi batas kualitas.</p>
<h4>Poin bahasan</h4><ul><li>KPI inti: Baki Debet / Outstanding (Rp), Pertumbuhan YoY (%), Rasio NPL (%), dan Realisasi vs Target (%).</li><li>Rumus rasio wajib agregasi tertimbang: NPL (%) = SUM(Kredit_Macet) / SUM(Total_Kredit) × 100% (bukan rata-rata NPL cabang).</li><li>Visual utama: bullet chart pencapaian per cabang, tren NPL 12 bulan dengan garis ambang peringatan 3% &amp; batas 5%, dan tabel matriks kolektibilitas (Kol 1–5).</li><li>Keamanan: pemisahan ketat via RLS dinamis dan ekspor PDF terkunci per kepala cabang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>NPL (Non-Performing Loan) adalah rasio kredit bermasalah (kolektibilitas 3, 4, dan 5) terhadap total portofolio kredit. Data dalam contoh ini murni agregat cabang tanpa informasi pribadi nasabah.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Pastikan kolom pembilang (Kol 3–5) dan penyebut (Total Baki Debet) tersedia terpisah di Fakta_Portofolio. 2) Bangun garis referensi target NPL pada 3% (peringatan) dan 5% (batas ketat). 3) Balik warna delta KPI NPL (turun = biru/positif, naik = oranye/negatif). 4) Terapkan RLS dinamis berdasarkan Kode_Cabang dan uji dengan akun Viewer.</p>
<h4>Contoh &amp; latihan</h4><p>Cabang A memiliki portofolio Rp400 M dengan NPL 2,0% (Rp8 M); Cabang B memiliki portofolio Rp100 M dengan NPL 6,0% (Rp6 M). Rasio NPL gabungan benar = Rp14 M / Rp500 M = 2,8%, bukan rata-rata sederhana (2% + 6%)/2 = 4,0%. Latihan: rancang bullet chart untuk membandingkan realisasi kredit mikro 5 cabang terhadap rencana kuartal.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemodelan risiko kredit machine learning atau kepatuhan pelaporan regulasi OJK secara lengkap.</p>
<h4>Keterkaitan</h4><p>Menerapkan agregasi rasio Bab 11C/13E, warna terbalik Bab 15D, dan RLS Bab 17B–C. Sumber: Few (2013); Wilke (2019); Microsoft Learn; Tableau Help.</p>
<h4>Kesalahan umum</h4><p>Menampilkan rata-rata sederhana persentase NPL antar-cabang yang menyamarkan bobot besar portofolio cabang utama.</p>
</details>
<details>
<summary><h3>C. Studi kasus: dashboard SLA pengiriman logistik antarpulau</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memadukan histogram/box plot keterlambatan, peta koridor/titik hub, dan matriks rute untuk evaluasi operasional logistik.</p>
<h4>Poin bahasan</h4><ul><li>KPI inti: On-Time Delivery / OTD (%), Rata-rata &amp; Median Waktu Transit (hari), Volume Paket (unit), dan Rasio Klaim Rusak (%).</li><li>Histogram durasi kirim (bin 1 hari) + box plot perbandingan antar-vendor kurir untuk menangkap ekor panjang keterlambatan.</li><li>Peta titik hub sortir dengan koordinat desimal Indonesia terverifikasi dan batang rute paling sering terlambat.</li><li>Anotasi peristiwa cuaca ekstrem atau gangguan penyeberangan laut pada garis tren mingguan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SLA (Service Level Agreement) OTD mengukur persentase pengiriman yang tiba di penerima kurang dari atau sama dengan janji waktu layanan (mis. ≤3 hari untuk antarpulau utama).</p>
<h4>Rumus &amp; prosedur</h4><p>1) Hitung selisih hari kerja/kalender antara Tgl_PickUp dan Tgl_Terima (konversi zona waktu WIB/WITA/WIT). 2) Dampingi rata-rata dengan median serta persentil ke-90 agar keterlambatan ekstrem tidak tersembunyi. 3) Gunakan Highlight Table (Rute × Bulan) untuk mendeteksi koridor bermasalah kronis. 4) Beri anotasi pada puncak libur panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Rata-rata transit rute Jakarta–Makassar tampak aman di 3,1 hari, tetapi box plot mengungkap nilai median 2 hari dan 10% paket (ekor atas) tiba dalam 7–11 hari akibat penumpukan kargo di pelabuhan akhir pekan. Latihan: tentukan metrik mana yang lebih jujur untuk dilaporkan ke manajemen puncak pada data waktu kirim miring ke kanan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas pemantauan GPS armada real-time atau alert otomatis berbasis Prometheus/Grafana (dirujuk ke Buku 27).</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 5D (Histogram/Box Plot), Bab 5C (Highlight Table), dan Bab 6D (Koordinat Hub). Sumber: Few (2013); Wilke (2019); Microsoft Learn; Tableau Help.</p>
<h4>Kesalahan umum</h4><p>Menghitung SLA pengiriman dari WIB ke WIT tanpa memperhatikan selisih zona waktu +2 jam sehingga paket ekspres pagi tampak melewati batas jam kirim.</p>
</details>
<details>
<summary><h3>D. Matriks keputusan akhir: Tableau vs Power BI vs Looker Studio</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun rekomendasi pemilihan platform BI yang objektif dan dapat dipertanggungjawabkan ke manajemen.</p>
<h4>Poin bahasan</h4><ul><li>Power BI: nilai biaya terbaik bila sudah memakai Microsoft 365, unggul di Power Query &amp; DAX star schema, terkunci kuat di ekosistem Microsoft/Windows untuk Desktop authoring.</li><li>Tableau: fleksibilitas visual/kanvas tertinggi, lintas OS (macOS/Windows), komunitas visualisasi kuat, biaya lisensi Creator/Explorer umumnya lebih tinggi untuk skala besar.</li><li>Looker Studio: biaya awal gratis, kolaborasi web instan, sangat cocok untuk ekosistem Google Workspace/GA4/BigQuery ringan, namun terbatas untuk pemodelan semantik kompleks dan RLS enterprise.</li><li>Strategi hibrida yang realistis untuk perusahaan Indonesia yang bertumbuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan pengadaan platform BI menimbang biaya kepemilikan total (TCO: lisensi + infrastruktur gateway/cloud + pelatihan tim) terhadap kompleksitas analitik dan jumlah pengguna pembaca.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Tetapkan 5 bobot prioritas bisnis (Biaya Lisensi 25%, Ekosistem Cloud 25%, Kompleksitas Model 20%, Keindahan Visual 15%, Kurva Belajar 15%). 2) Skor setiap kandidat 1–5 berdasarkan bukti uji coba (proof of concept 2 minggu memakai 1 dataset nyata perusahaan). 3) Pilih satu alat standar utama untuk mengurangi fragmentasi pengetahuan tim.</p>
<h4>Contoh &amp; latihan</h4><p>Start-up 15 orang di ekosistem Google Workspace/BigQuery memilih Looker Studio pada Tahun 1 (Rp0 biaya lisensi tambahan), lalu mengevaluasi migrasi ke Power BI atau Tableau saat tim data membesar di atas 100 pengguna dan membutuhkan RLS kompleks. Latihan: beri skor berbobot untuk kasus perusahaan manufaktur 500 karyawan dengan SQL Server dan Microsoft 365 aktif.</p>
<h4>Batas Cakupan</h4><p>Harga lisensi resmi vendor dapat berubah mengikuti pembaruan tahunan dan kurs USD/IDR; selalu cek laman harga resmi vendor saat pengadaan.</p>
<h4>Keterkaitan</h4><p>Menuntaskan perbandingan awal Bab 1B setelah pembaca menguasai detail praktis Bab 11–15. Sumber: Few (2013); Wilke (2019); Microsoft Learn; Tableau Help.</p>
<h4>Kesalahan umum</h4><p>Menghabiskan biaya besar membeli lisensi dua platform BI sekaligus untuk fungsi yang tumpang tindih tanpa alasan arsitektur jelas.</p>
</details>
<details>
<summary><h3>E. Daftar periksa pra-rilis produksi 12 butir</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit sendiri kelayakan visual, akurasi angka, keamanan, dan performa sebuah dashboard sebelum rilis produksi.</p>
<h4>Poin bahasan</h4><ul><li>Kualitas data &amp; angka (butir 1–4): total rekonsiliasi cocok dengan sumber, zona waktu WIB/WITA/WIT benar, tidak ada duplikat kunci atau nilai unknown peta, pembagian nol ditangani bersih.</li><li>Kejujuran &amp; keterbacaan visual (butir 5–8): grafik batang mulai dari nol, satuan &amp; periode tercantum di subjudul, warna aman buta warna dengan pengodean ganda ▲/▼, rasio/judul tidak terpotong saat ekspor PDF.</li><li>Interaktivitas &amp; operasional (butir 9–12): filter default &amp; tombol reset bersih, durasi muat &lt;3–5 detik, aturan RLS teruji via View as akun Viewer, serta kamus metrik &amp; tanggal refresh terakhir tertulis di layar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Daftar periksa pra-rilis (pre-flight checklist) adalah prosedur inspeksi standar 12 poin yang memastikan dashboard bebas cacat fatal sebelum digunakan untuk mengambil keputusan bisnis nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>1) Uji seluruh 12 butir pada lingkungan Staging menggunakan satu pembaca rekan kerja (peer review). 2) Tulis tanda selesai untuk tiap butir dan perbaiki setiap kegagalan di Dev sebelum dipromosikan ke Prod. 3) Kirim tautan resmi disertai 3 kalimat panduan baca bagi penerima baru.</p>
<h4>Contoh &amp; latihan</h4><p>Saat melakukan peer review 12 butir sebelum rapat direksi, analis menemukan dua kesalahan kecil: sumbu batang satu halaman mulai dari 50% (diperbaiki ke 0%) dan satu tooltip menampilkan SUM(rev_idr) mentah (dirapikan ke Rp miliar). Laporan rilis mulus tanpa koreksi di ruang rapat. Latihan: gunakan ke-12 butir ini untuk mengaudit satu dashboard lama yang paling sering dipakai tim Anda.</p>
<h4>Batas Cakupan</h4><p>Menutup keseluruhan cakupan Buku 24; pengembangan SQL BI lanjutan dilanjutkan ke Buku 25, data storytelling &amp; UX ke Buku 26, dashboard operasional SRE ke Buku 27, dan tata kelola data/UU PDP ke Buku 28.</p>
<h4>Keterkaitan</h4><p>Menyintesis seluruh prinsip teknis dari Bab 1 hingga Bab 17 menjadi satu gerbang kendali mutu operasional. Sumber: Few (2013); Wilke (2019); Microsoft Learn; Tableau Help.</p>
<h4>Kesalahan umum</h4><p>Langsung mengirim tautan dashboard baru ke grup eksekutif lima menit setelah selesai dibuat tanpa rekonsiliasi angka maupun uji ekspor PDF.</p>
</details>
</details>
<h2>Sumber Utama &amp; Referensi</h2>
<ul><li>Tableau Help — Get Started with Calculations in Tableau: https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_create.htm</li><li>Tableau Help — Level of Detail Expressions: https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod.htm</li><li>Tableau Help — Overview: Level of Detail Expressions: https://help.tableau.com/current/pro/desktop/en-us/calculations_calculatedfields_lod_overview.htm</li><li>Microsoft Learn — Understand star schema and the importance for Power BI: https://learn.microsoft.com/en-us/power-bi/guidance/star-schema</li><li>Microsoft Learn — Learn DAX basics in Power BI Desktop: https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-quickstart-learn-dax-basics</li><li>Microsoft Learn — Row-level security (RLS) guidance in Power BI Desktop: https://learn.microsoft.com/en-us/power-bi/guidance/rls-guidance</li><li>Looker Studio Help — Blended data calculated fields (release notes): https://support.google.com/looker-studio/answer/10331528?hl=en</li><li>Claus O. Wilke (2019), <em>Fundamentals of Data Visualization: A Primer on Making Informative and Compelling Figures</em>, O'Reilly Media: https://clauswilke.com/dataviz/</li><li>Stephen Few (2013), <em>Information Dashboard Design: Displaying Data for At-a-Glance Monitoring</em>, edisi ke-2, Analytics Press.</li><li>Cole Nussbaumer Knaflic (2015), <em>Storytelling with Data: A Data Visualization Guide for Business Professionals</em>, Wiley.</li><li>Tamara Munzner (2014), <em>Visualization Analysis and Design</em>, CRC Press.</li></ul>
