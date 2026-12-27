<h1>Studi Kasus AM: Jig, Spare Part, dan Produk Akhir</h1>

<h2>Daftar Bab Buku 20</h2>
<ol>
  <li>Bab 1: Taksonomi Aplikasi Industri AM: Jig, Suku Cadang, dan Produk Akhir</li>
  <li>Bab 2: Model Biaya Aktivitas AM: Hopkinson-Dickens dan Ruffo et al.</li>
  <li>Bab 3: Analisis Titik Impas (Break-Even Volume) AM vs CNC dan Injeksi</li>
  <li>Bab 4: Kurva Belajar, Utilisasi Mesin, dan Sensitivitas Biaya Unit</li>
  <li>Bab 5: Pengantar Desain Jig dan Fixture Cetak 3D (Alat Bantu Produksi)</li>
  <li>Bab 6: Pemilihan Material Polimer, Komposit Serat, dan Logam untuk Tooling</li>
  <li>Bab 7: Ergonomi, Pengurangan Massa, dan Fitur Keamanan Shop-Floor Tooling</li>
  <li>Bab 8: Studi Kasus Terintegrasi: Jig Pengeboran dan Fixture Pemindaian 3D</li>
  <li>Bab 9: Manajemen Suku Cadang (Spare Part) dan Strategi Inventaris Digital</li>
  <li>Bab 10: Rekayasa Balik (Reverse Engineering) dari Pemindaian 3D ke Model CAD</li>
  <li>Bab 11: Validasi Dimensi dan Re-desain Suku Cadang Mesin Tua</li>
  <li>Bab 12: Evaluasi Ekonomi Last-Time Buy dan Penggantian Safety Stock dengan AM</li>
  <li>Bab 13: Prinsip Produk Akhir (End-Use Parts) dan Kualifikasi Situs ISO/ASTM 52920</li>
  <li>Bab 14: Studi Kasus Produk Akhir Medis Kustom dan Panduan FDA (2017)</li>
  <li>Bab 15: Studi Kasus Komponen Otomotif Kustom dan Seri Kecil</li>
  <li>Bab 16: Integrasi Rantai Pasok, Lisensi Digital, dan Perlindungan Kekayaan Intelektual</li>
  <li>Bab 17: Manajemen Risiko Mutu, Keterlacakan Batch, dan Analisis ROI Total</li>
  <li>Bab 18: Peta Jalan Adopsi Bertahap dari Tooling ke Produk Akhir Terkualifikasi</li>
</ol>

<p><strong>Identitas Blueprint:</strong> Bidang 02 Teknik Mesin, Cabang Teknik Produksi dan Manufaktur, Rumpun Manufaktur Aditif dan Pencetakan 3D. Jumlah bab: 18 bab (92 subbab terstruktur).</p>

<p><strong>Cakupan dan Peta Pembaca:</strong> Blueprint ini dirancang bagi insinyur manufaktur, manajer produksi, tim pemeliharaan pabrik, dan pelaku industri yang ingin menerapkan manufaktur aditif secara ekonomis pada tiga ranah bernilai tambah nyata: alat bantu produksi (jig dan fixture), suku cadang purnajual (spare part dan inventaris digital), serta produk akhir seri kecil atau kustom (medis dan otomotif). Pembahasan mengacu pada laporan biaya NIST SP 1176 (2014), tinjauan model biaya IJIEC (2016), studi fixture pemindaian 3D Krznar et al. (2016), riset rantai pasok suku cadang TU/e / Philips Healthcare, standar kualifikasi situs ISO/ASTM 52920:2023, serta panduan perangkat medis FDA (2017).</p>

<details>
<summary><h2>Bab 1: Taksonomi Aplikasi Industri AM: Jig, Suku Cadang, dan Produk Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tiga kelas aplikasi bernilai tinggi dalam manufaktur aditif industri beserta perbedaan beban regulasi, volume, dan tolok ukur ROI masing-masing.</p>
  <details>
  <summary><h3>A. Matriks Posisi Strategis: Tooling, Spare Part, dan End-Use Part</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan karakteristik risiko, volume, dan kecepatan balik modal ketiga kategori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan kandidat proyek AM ke dalam kategori tooling internal, suku cadang purnajual, atau produk akhir eksternal sesuai profil risikonya.</p>
  <h4>Poin bahasan</h4><p>Alat bantu produksi (jig/fixture) tetap di dalam pabrik dengan beban sertifikasi ringan; suku cadang (spare part) mengatasi kelangkaan dan waktu henti mesin; produk akhir (end-use) langsung ke pelanggan dengan persyaratan mutu serta regulasi paling ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat risiko aplikasi ($R_a$); volume tahunan ($N$, unit/tahun); waktu tunggu konvensional ($LT_{\text{conv}}$, hari); waktu tunggu AM ($LT_{\text{AM}}$, hari).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga sumbu keputusan: (1) dampak kegagalan pada keselamatan pelanggan, (2) jumlah unit per desain unik, dan (3) selisih waktu tunggu $\Delta LT = LT_{\text{conv}} - LT_{\text{AM}}$. Mulai adopsi dari kuadran risiko rendah dan $\Delta LT$ tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah jig bor lokal ($N=1$, risiko internal rendah, $LT_{\text{conv}}=21$ hari vs $LT_{\text{AM}}=2$ hari) memiliki $\Delta LT = 19$ hari sehingga jauh lebih cepat memberi ROI dibanding implan ortopedi yang memerlukan sertifikasi panjang. Latihan: Tempatkan lima item (cover kabel, jig las, roda gigi mesin tua, implan lutut, braket balap) pada matriks risiko versus volume.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prototipe visual non-fungsional untuk rapat pemasaran. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi seluruh Bab 5-15 dan dasar peta jalan adopsi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung menargetkan produk akhir berisiko keselamatan tinggi sebagai proyek perdana sebelum tim menguasai kestabilan proses pada alat bantu pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Profil Nilai Bisnis Alat Bantu Produksi (Jig dan Fixture)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa tooling cetak 3D sering menjadi titik masuk tercepat bagi bengkel dan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi komponen nilai utama penghematan tooling cetak 3D selain selisih harga material.</p>
  <h4>Poin bahasan</h4><p>Volume satu unit (quantity of one); revisi desain berulang dalam hitungan hari; penurunan waktu henti lini perakitan dan pengurangan beban ergonomis operator.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya tooling konvensional ($C_{\text{tool,conv}}$); biaya cetak in-house ($C_{\text{tool,AM}}$); penghematan tenaga kerja per shift.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio penghematan langsung $S_{\text{tool}} = (C_{\text{tool,conv}} - C_{\text{tool,AM}})/C_{\text{tool,conv}} \times 100\%$ dan tambahkan nilai pengurangan waktu pasang operator ($t_{\text{setup}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah fixture posisi plastik yang dipesan keluar berbiaya $\text{Rp12.000.000}$ dengan tunggu 3 minggu diganti cetak FDM komposit seharga $\text{Rp1.800.000}$ dalam 2 hari ($S_{\text{tool}} = 85\%$). Latihan: Hitung penghematan tahunan bila pabrik memproduksi 15 fixture unik serupa dengan rata-rata selisih biaya $\text{Rp8.500.000}$ per unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup fixture pemesinan CNC berat dengan gaya jepit potong tinggi yang tetap menuntut baja pejal. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi perancangan teknis tooling pada Bab 5-8.</p>
  </details>
  <details>
  <summary><h3>C. Profil Nilai Bisnis Suku Cadang (Spare Part) dan Pengurangan Downtime</h3></summary>
  <p><strong>Catatan:</strong> Mengukur nilai ekonomi AM ketika sebuah mesin produksi berhenti menunggu komponen langka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan biaya cetak suku cadang darurat terhadap kerugian akibat waktu henti lini (line downtime).</p>
  <h4>Poin bahasan</h4><p>Komponen usang (obsolete parts) tanpa cetakan asli; penggantian stok penyangga fisik menjadi berkas digital; pencegahan kerugian produksi harian saat pemasok berhenti beroperasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya downtime per jam ($C_{\text{dt}}$, $\text{Rp/jam}$); durasi tunggu suku cadang ($t_{\text{wait}}$, jam); total biaya kegagalan ($C_{\text{total}} = C_{\text{part}} + C_{\text{dt}} \cdot t_{\text{wait}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $C_{\text{total,conv}}$ terhadap $C_{\text{total,AM}}$. Meskipun $C_{\text{part,AM}}$ bisa dua kali lipat lebih mahal dari suku cadang standar, AM tetap menguntungkan bila penghematan $C_{\text{dt}} \cdot \Delta t_{\text{wait}}$ jauh melampauinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mesin kemasan bernilai produksi $\text{Rp15.000.000/jam}$ mati karena tuas plastik patah. Pengiriman impor memakan $120\text{ jam}$ ($C_{\text{dt}} = \text{Rp1,8 miliar}$), sedangkan cetak lokal sementara selesai dalam $8\text{ jam}$ ($\text{Rp120 juta}$ downtime + $\text{Rp2 juta}$ cetak). Latihan: Hitung batas harga cetak AM maksimum yang masih menguntungkan bila selisih waktu tunggu adalah $48\text{ jam}$ dan $C_{\text{dt}} = \text{Rp5.000.000/jam}$.</p>
  <h4>Batas Cakupan</h4><p>Solusi cetak darurat wajib diperlakukan sebagai pengganti terkontrol sampai lolos validasi kekuatan pada Bab 11. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke strategi inventaris digital dan last-time buy di Bab 9-12.</p>
  </details>
  <details>
  <summary><h3>D. Profil Nilai Bisnis Produk Akhir (End-Use Parts)</h3></summary>
  <p><strong>Catatan:</strong> Menilai pendorong adopsi AM untuk barang yang langsung dijual atau dipakai di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan syarat agar produk akhir AM layak secara ekonomi dan teknis dibandingkan metode konvensional.</p>
  <h4>Poin bahasan</h4><p>Kustomisasi massal (mass customization, mis. alat bantu medis sesuai anatomi pasien); konsolidasi rakitan dan pengurangan massa pada otomotif/dirgantara; ketiadaan biaya cetakan untuk seri sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin nilai tambah fungsional ($\Delta V_f$); biaya kualifikasi per produk ($C_q$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Produk akhir AM layak apabila memenuhi: biaya unit $+$ amortisasi kualifikasi $\le$ harga jual wajar pasar, ATAU kinerja tambah (massa ringan/bentuk kustom) menciptakan nilai pelanggan yang tidak dapat ditiru cetakan konvensional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panduan potong tulang bedah kustom dicetak untuk satu pasien tunggal ($N=1$); tidak ada biaya cetakan yang dapat diamortisasi, sehingga AM menjadi satu-satunya rute produksi ekonomis. Latihan: Identifikasi dua contoh produk otomotif seri kecil ($N &lt; 200$ unit) yang cocok menggunakan AM sebagai produk akhir.</p>
  <h4>Batas Cakupan</h4><p>Kewajiban regulasi khusus perangkat medis dan kualifikasi situs dirinci di Bab 13 dan Bab 14. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Membuka pembahasan produk akhir pada Bab 13-15.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Awal Seleksi Kasus Studi Lintas Unit Bisnis</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode pemeringkatan cepat terhadap puluhan kandidat komponen di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar pendek (shortlist) 5 kandidat proyek AM terbaik dari inventaris komponen perusahaan.</p>
  <h4>Poin bahasan</h4><p>Pemisahan saringan teknis (dimensi, suhu, beban, material) dari saringan bisnis (frekuensi pesan, lead time, biaya stok, potensi konsolidasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Skor prioritas ($P_s = \sum w_i s_i$); ambang batas lolos saringan teknis (biner 0 atau 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gugurkan segera kandidat yang melebihi suhu kerja material AM tersedia atau melampaui ruang bangun tanpa opsi modular. Untuk kandidat lolos teknis, urutkan berdasarkan skor bisnis tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 40 suku cadang mesin, 22 gugur karena material baja keras bantalan atau ukuran $> 1\text{ m}$, 12 bervolume terlalu tinggi, sehingga 6 kandidat utama diprioritaskan ke analisis biaya rinci. Latihan: Terapkan saringan teknis dan bisnis pada tiga kandidat (baut M10 standar, nozel vakum aus cepat, dudukan sensor miring).</p>
  <h4>Batas Cakupan</h4><p>Belum menghitung arus kas bersih (NPV/IRR) yang dibahas pada Bab 17. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung bagi permodelan biaya pada Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Biaya Aktivitas AM: Hopkinson-Dickens dan Ruffo et al.</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur biaya penuh (full-burdened cost) pada produksi AM berdasarkan literatur klasik Hopkinson-Dickens dan penyempurnaan Ruffo et al. (2006) dalam ulasan IJIEC (2016).</p>
  <details>
  <summary><h3>A. Anatomi Biaya Manufaktur Aditif: Langsung dan Tidak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan komponen biaya yang proporsional terhadap massa dari komponen yang proporsional terhadap jam mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memisahkan biaya pra-proses, material, operasional mesin, pascaproses, dan overhead pada setiap build job AM.</p>
  <h4>Poin bahasan</h4><p>Biaya langsung (material part, material support, kehilangan serbuk, listrik khusus); biaya tidak langsung (depresiasi mesin, pemeliharaan, sewa ruang, operator pengawasan, perangkat lunak CAD/slicer).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya langsung ($C_{\text{dir}}$); biaya tidak langsung per jam ($c_{\text{ind}}$, $\text{Rp/jam}$); waktu bangun ($t_b$, jam); harga bahan baku ($p_m$, $\text{Rp/kg}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Model ringkas build job tunggal: $C_{\text{build}} = c_{\text{ind}} \cdot t_b + m_{\text{total}} \cdot p_m + C_{\text{pre}} + C_{\text{post}} + C_{\text{QA}}$. Pastikan waktu pemanasan awal (preheat) dan pendinginan ikut dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah build job memakan $t_b = 12\text{ jam}$ ($c_{\text{ind}} = \text{Rp250.000/jam}$), massa total $0{,}8\text{ kg}$ ($p_m = \text{Rp1.200.000/kg}$), serta biaya pascaproses/QC $\text{Rp440.000}$. Total $C_{\text{build}} = \text{Rp3.000.000} + \text{Rp960.000} + \text{Rp440.000} = \text{Rp4.400.000}$. Latihan: Hitung biaya total build job jika waktu bangun naik menjadi $16\text{ jam}$ dengan parameter lainnya tetap.</p>
  <h4>Batas Cakupan</h4><p>Angka kurs dan tarif jam mesin bersifat ilustratif; analisis riil wajib memakai tarif akuntansi lokal pabrik. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan break-even volume di Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Asumsi Model Hopkinson-Dickens vs Ruffo et al.</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa utilisasi mesin dan daur ulang serbuk mengubah drastis estimasi biaya unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perbaikan akurasi model Ruffo et al. dibandingkan pendekatan awal Hopkinson-Dickens.</p>
  <h4>Poin bahasan</h4><p>Asumsi utilisasi mesin optimis $90\%$ (Hopkinson-Dickens) versus realistis $57\%$ (Ruffo et al.); perlakuan daur ulang serbuk tidak terpakai (powder reuse vs scrap); efek pengisian pelat penuh versus cetak satu unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio utilisasi mesin ($U \in (0, 1]$); rasio daur ulang serbuk ($r_p$); jumlah part per pelat ($n_b$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila jam operasional tahunan efektif turun dari $U_1$ ke $U_2$, biaya depresiasi per jam melonjak proporsional dengan $U_1 / U_2$. Selalu masukkan waktu setup, ganti material, dan perawatan terjadwal dalam perhitungan $U$ realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika depresiasi tahunan mesin adalah $\text{Rp450 juta}$ pada kapasitas nominal $8.760\text{ jam}$, tarif pada $U = 90\%$ ($7.884\text{ jam}$) adalah $\text{Rp57.078/jam}$, namun pada $U = 57\%$ ($4.993\text{ jam}$) naik menjadi $\text{Rp90.126/jam}$ ($+57{,}9\%$). Latihan: Hitung tarif depresiasi per jam pada $U = 40\%$ (shift kerja tunggal dengan jeda malam).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup depresiasi pajak dipercepat atau skema leasing finansial. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan efek lonjakan biaya tak langsung saat volume kecil pada Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan utilisasi $90\%$ di proposal investasi sehingga biaya aktual per unit meleset jauh di atas anggaran.</p>
  </details>
  <details>
  <summary><h3>C. Alokasi Biaya Multi-Part dalam Satu Pelat Bangun (Mixed Build)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan harga pokok yang adil ketika berbagai komponen berbeda ukuran dicetak bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengalokasikan biaya build bersama secara proporsional berdasarkan volume, tinggi Z, atau proyeksi luas.</p>
  <h4>Poin bahasan</h4><p>Pendekatan sederhana berdasarkan rasio volume part; metode Rickenbacher et al. yang memperhitungkan porsi tinggi Z serta biaya persiapan/pemotongan spesifik tiap part.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume part ke-$i$ ($V_i$); total volume part dalam pelat ($\sum V_j$); fraksi alokasi biaya ($\alpha_i = V_i / \sum V_j$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alokasi dasar: $C_i = \alpha_i \cdot C_{\text{shared}} + C_{\text{mat},i} + C_{\text{post},i}$. Bila satu part sangat tinggi dan memaksa waktu lapis panjang bagi part pendek lain, tambahkan bobot waktu tinggi Z pada part tinggi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua part berbagi biaya ruang mesin $\text{Rp6.000.000}$: Part A bervolume $120\text{ cm}^3$ dan Part B bervolume $80\text{ cm}^3$ ($\sum V = 200\text{ cm}^3$). Alokasi ruang Part A $= 0{,}60 \times \text{Rp6.000.000} = \text{Rp3.600.000}$, Part B $= \text{Rp2.400.000}$. Latihan: Hitung alokasi ruang bila ditambahkan Part C bervolume $100\text{ cm}^3$ ke pelat yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan regresi waktu laser per lapis untuk geometri berbeda. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Mendukung efisiensi nesting produksi seri kecil di Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Pascaproses, Pengujian Mutu, dan Risiko Cacat (Yield)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah jebakan hanya menghitung biaya cetak mentah sementara finishing memakan porsi terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasukkan biaya pelepasan support, perlakuan panas, CNC datum, inspeksi, dan faktor tingkat keberhasilan cetak (yield) ke harga pokok akhir.</p>
  <h4>Poin bahasan</h4><p>Dominasi biaya pascaproses pada PBF-LB/M logam (bisa mencapai $30\%\text{--}60\%$ total biaya); koreksi biaya akibat tingkat cacat cetak ($Y \in (0, 1]$).</p>
  <h4>Definisi &amp; notasi</h4><p>Yield proses cetak ($Y$); biaya unit efektif ($C_{\text{eff}} = C_{\text{unit}} / Y$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C_{\text{unit}}$ utuh termasuk finishing, lalu bagi dengan tingkat keberhasilan historis $Y$ untuk memperoleh biaya efektif produk lulus inspeksi (good part cost).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika biaya satu bracket logam cetak $+$ finishing adalah $\text{Rp2.400.000}$ dan yield produksi $Y = 0{,}80$ ($20\%$ gagal cetak/inspeksi), maka biaya efektif per unit baik adalah $C_{\text{eff}} = \text{Rp2.400.000} / 0{,}80 = \text{Rp3.000.000}$. Latihan: Berapa penghematan biaya efektif per unit jika yield dinaikkan dari $0{,}80$ ke $0{,}95$?</p>
  <h4>Batas Cakupan</h4><p>Rumus mengasumsikan unit gagal tidak memiliki nilai jual sisa (scrap salvage bernilai nol). Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung manajemen risiko kualitas pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Komponen Biaya Tidak Terlihat (Ill-Structured Costs) Menurut NIST</h3></summary>
  <p><strong>Catatan:</strong> Mengingat faktor ekonomi sistemik yang diabaikan pada perhitungan harga satuan sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi biaya tersembunyi (ill-structured costs) dan manfaat rantai pasok sesuai kerangka NIST SP 1176 (2014).</p>
  <h4>Poin bahasan</h4><p>Biaya modal tertahan dalam inventaris suku cadang; biaya gudang, transportasi, dan risiko usang (obsolescence); penghematan bahan bakar/energi akibat pengurangan massa produk selama siklus pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya terstruktur baik (well-structured) vs biaya terstruktur lemah (ill-structured); biaya simpan tahunan ($h_c$, $\%$ nilai barang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menyusun perbandingan bisnis menyeluruh, pisahkan lembar biaya produksi langsung dari lembar biaya logistik & siklus pakai agar pengambil keputusan melihat nilai strategis utuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyimpan 500 suku cadang plastik senilai $\text{Rp200 juta}$ dengan biaya simpan $h_c = 20\%$/tahun memakan biaya $\text{Rp40 juta/tahun}$ belum termasuk risiko kadaluarsa desain. Latihan: Sebutkan tiga biaya tersembunyi yang dapat dihemat perusahaan saat beralih dari stok fisik ke produksi on-demand.</p>
  <h4>Batas Cakupan</h4><p>Kuantifikasi nilai lingkungan/karbon penuh memerlukan studi LCA (Life Cycle Assessment) terpisah. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi analisis ekonomi last-time buy di Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Analisis Titik Impas (Break-Even Volume) AM vs CNC dan Injeksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode perhitungan volume titik impas ($N_{BE}$) untuk memilih secara rasional antara AM, pemesinan CNC, dan cetak injeksi/pengecoran.</p>
  <details>
  <summary><h3>A. Persamaan Dasar Titik Impas AM versus Cetak Injeksi</h3></summary>
  <p><strong>Catatan:</strong> Menemukan jumlah produksi di mana investasi cetakan (tooling) mulai terbayar oleh biaya unit injeksi yang murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung volume titik impas $N_{BE}$ antara AM dan injection molding serta melakukan uji sensitivitas harga cetakan.</p>
  <h4>Poin bahasan</h4><p>Model biaya total injeksi $TC_{\text{IM}}(N) = C_{\text{mold}} + c_{\text{IM}} \cdot N$; model AM $TC_{\text{AM}}(N) = C_{\text{setup,AM}} + c_{\text{AM}} \cdot N$ (dengan biaya cetakan nol).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya cetakan injeksi ($C_{\text{mold}}$); biaya variabel per unit injeksi ($c_{\text{IM}}$); biaya per unit AM ($c_{\text{AM}}$); volume titik impas ($N_{BE}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan kedua biaya total: $N_{BE} = \frac{C_{\text{mold}} - C_{\text{setup,AM}}}{c_{\text{AM}} - c_{\text{IM}}}$ (berlaku bila $c_{\text{AM}} &gt; c_{\text{IM}}$). Untuk $N &lt; N_{BE}$, AM lebih murah; untuk $N &gt; N_{BE}$, injeksi lebih unggul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tutup rumah sensor membutuhkan $C_{\text{mold}} = \text{Rp150 juta}$, $c_{\text{IM}} = \text{Rp15.000/unit}$, sedangkan AM memiliki $C_{\text{setup,AM}} = \text{Rp1 juta}$ dan $c_{\text{AM}} = \text{Rp164.000/unit}$. Maka $N_{BE} = (150.000.000 - 1.000.000)/(164.000 - 15.000) = 1.000$ unit. Latihan: Hitung $N_{BE}$ bila biaya cetak AM dapat ditekan ke $\text{Rp114.000/unit}$ melalui optimasi nesting.</p>
  <h4>Batas Cakupan</h4><p>Rumus mengabaikan nilai waktu uang (diskonto) dan asumsi kapasitas mesin tidak terbatas. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung model biaya Bab 2 dan digunakan ulang dalam kasus produk seri kecil di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $N_{BE}$ statis padahal desain produk masih berubah 3 kali sehingga cetakan injeksi harus dimodifikasi ulang.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Titik Impas AM versus Pemesinan CNC</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan proses berbiaya setup sedang terhadap AM yang unggul pada kompleksitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kapan sebuah komponen logam atau polimer lebih ekonomis dikerjakan oleh CNC versus AM.</p>
  <h4>Poin bahasan</h4><p>Pengaruh rasio beli-ke-terbang ($BTF$) dan waktu pemrograman CAM pada CNC; pergeseran titik impas saat geometri memiliki rongga internal rumit.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya setup/fixture CNC ($C_{\text{setup,CNC}}$); biaya unit CNC ($c_{\text{CNC}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan serupa $N_{BE} = (C_{\text{setup,CNC}} - C_{\text{setup,AM}})/(c_{\text{AM}} - c_{\text{CNC}})$. Bila kompleksitas membuat $c_{\text{CNC}} \ge c_{\text{AM}}$ (misalnya banyak pencekaman 5-axis), AM menang di seluruh volume kecil-menengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen aluminium sederhana memerlukan setup CNC $\text{Rp4 juta}$ dan biaya unit $\text{Rp300.000}$, sedangkan cetak PBF-LB/M tanpa setup awal besar berbiaya $\text{Rp1.100.000/unit}$. Titik impas hanya $N_{BE} = 4.000.000 / 800.000 = 5$ unit, sehingga di atas 5 unit CNC jauh lebih murah. Latihan: Jelaskan kondisi geometri yang membalik kasus tersebut sehingga AM tetap menang pada $N = 100$ unit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya alat potong karbida khusus yang aus cepat pada paduan titanium. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan pemilihan proses fixture di Bab 5 dan Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Frekuensi Revisi Desain terhadap Break-Even Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Mengukur nilai fleksibilitas iterasi AM ketika desain produk belum stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasukkan biaya perubahan cetakan (engineering change order / ECO) ke dalam perhitungan titik impas realistis.</p>
  <h4>Poin bahasan</h4><p>Setiap revisi pada cetakan injeksi membutuhkan pengerjaan ulang EDM/las atau cetakan baru; pada AM, revisi cukup mengganti berkas digital 3MF.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah revisi desain yang diharapkan ($k_r$); biaya modifikasi cetakan per revisi ($C_{\text{rework}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti $C_{\text{mold}}$ dengan biaya efektif $C_{\text{mold,eff}} = C_{\text{mold}} + k_r \cdot C_{\text{rework}}$. Bandingkan nilai $N_{BE}$ baru terhadap target penjualan tahun pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika diperkirakan terjadi $k_r = 2$ revisi pasca-peluncuran dengan biaya ubah cetakan $\text{Rp35 juta}$ per revisi, maka $C_{\text{mold,eff}}$ melonjak dari $\text{Rp150 juta}$ menjadi $\text{Rp220 juta}$, menggeser $N_{BE}$ ke atas secara tajam. Latihan: Hitung persentase kenaikan $N_{BE}$ pada contoh 3A akibat 2 revisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan revisi AM tidak memerlukan pengulangan sertifikasi uji klinik atau uji tabrak penuh. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Kritis bagi startup perangkat keras dan komponen otomotif custom di Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Jembatan Produksi (Bridge Manufacturing)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan AM sementara selama cetakan injeksi sedang dibuat untuk mempercepat waktu ke pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi secara finansial keputusan menggunakan AM sebagai produksi jembatan untuk mengejar peluncuran produk lebih dini.</p>
  <h4>Poin bahasan</h4><p>Waktu pembuatan cetakan injeksi ($8\text{--}16$ minggu) vs cetak batch pertama AM ($1\text{--}2$ minggu); perbandingan biaya tambahan AM sementara terhadap pendapatan margin awal yang berhasil ditangkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Margin kotor per unit ($M_u$); tambahan biaya AM jembatan per unit ($\Delta c = c_{\text{AM}} - c_{\text{IM}}$); volume jembatan ($N_{\text{bridge}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi bridge manufacturing layak jika margin laba dari penjualan lebih cepat ($N_{\text{bridge}} \cdot M_u$) dan keunggulan pangsa pasar melebihi selisih biaya cetak sementara ($N_{\text{bridge}} \cdot \Delta c$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjual $N_{\text{bridge}} = 300$ unit dua bulan lebih awal memberi margin $\text{Rp500.000/unit}$ ($\text{Rp150 juta}$), sementara selisih biaya AM terhadap injeksi adalah $\text{Rp150.000/unit}$ ($\text{Rp45 juta}$). Selisih keuntungan bersih mencapai $\text{Rp105 juta}$. Latihan: Hitung nilai impas margin kotor minimum per unit agar strategi jembatan tetap untung.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kualitas dan tampilan permukaan AM jembatan dapat diterima pelanggan batch awal. Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Digunakan pada peta jalan adopsi produk akhir di Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Peta Keputusan Biaya Multi-Proses</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan AM, CNC, pengecoran vakum, dan injeksi pada satu kurva log-volume untuk keputusan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca dan menyusun grafik biaya unit terhadap volume produksi $N$ untuk empat proses manufaktur.</p>
  <h4>Poin bahasan</h4><p>Skala sumbu horizontal logaritmik ($N = 1, 10, 100, 1.000, 10.000$); zona dominasi AM ($1\text{--}50$ atau hingga ratusan untuk komponen kompleks), vacuum casting/urethane ($20\text{--}200$), CNC, dan injeksi massal ($> 1.000\text{--}10.000$).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang peralihan proses ($N_{1}, N_{2}, N_{3}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot fungsi biaya unit $c(N) = C_{\text{fixed}}/N + c_{\text{var}}$ untuk setiap kandidat proses pada satu bagan yang sama, lalu tandai batas perpindahan proses paling murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk casing polimer kecil tanpa fitur dalam rumit, AM paling hemat di $N = 1\text{--}40$, vacuum casting di $N = 41\text{--}250$, dan injeksi di atas $N = 250$. Latihan: Susun tabel biaya unit pada $N = 1, 10, 100, 1000$ untuk dua proses yang dipilih sendiri.</p>
  <h4>Batas Cakupan</h4><p>Angka batas volume sangat sensitif terhadap ukuran fisik komponen (semakin kecil part, semakin banyak part muat satu build AM). Rujukan utama: IJIEC Cost Models Review (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan titik impas dan membuka analisis sensitivitas operasional di Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Kurva Belajar, Utilisasi Mesin, dan Sensitivitas Biaya Unit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas faktor operasional lantai pabrik yang mendorong naik-turunnya harga pokok AM dalam jangka menengah hingga panjang.</p>
  <details>
  <summary><h3>A. Pengaruh Kepadatan Pelat Bangun (Nesting Factor) terhadap Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mencetak satu unit terpisah bisa jauh lebih mahal daripada mencetak pelat penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penurunan biaya unit saat beberapa komponen dikemas rapat dalam satu ruang bangun (3D nesting SLS/MJF atau 2D pelat PBF-LB/M).</p>
  <h4>Poin bahasan</h4><p>Penyebaran biaya pemanasan awal, pendinginan, dan setup ke lebih banyak unit; kepadatan pengemasan (packing density) serbuk SLS/MJF vs logam PBF-LB/M.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah part per build ($n_b$); biaya tetap per siklus build ($C_{\text{cycle}}$); biaya per unit pada pelat ($c_{\text{unit}}(n_b) = C_{\text{cycle}}/n_b + c_{\text{var}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $c_{\text{unit}}$ untuk $n_b = 1$, $n_b = 5$, dan kapasitas penuh $n_{b,\max}$. Perhatikan bahwa pada PBF-LB/M, pemotongan dan finishing bertambah linier terhadap $n_b$, sedangkan setup dan gas purging dibagi bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika biaya tetap satu siklus SLS (pemanasan $+$ pendinginan $+$ bongkar) adalah $\text{Rp2.400.000}$ dan biaya variabel serbuk per part $\text{Rp80.000}$, mencetak 1 unit berbiaya $\text{Rp2.480.000}$, sedangkan mencetak 24 unit sekaligus menekan biaya menjadi $\text{Rp180.000/unit}$. Latihan: Hitung biaya per unit untuk $n_b = 6$ dan $n_b = 12$ pada siklus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Menyusun part terlalu rapat pada SLS/MJF dapat memicu penumpukan panas lokal dan distorsi warna/dimensi. Rujukan utama: NIST SP 1176 (2014); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan model biaya Bab 2C.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Tornado Sensitivitas Pemicu Biaya (Cost Drivers)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi parameter mana yang paling besar pengaruhnya saat perusahaan ingin menekan harga pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan uji sensitivitas $\pm 20\%$ pada lima parameter biaya utama dan mengurutkan prioritas penghematan.</p>
  <h4>Poin bahasan</h4><p>Variabel kunci: harga serbuk/filamen, laju bangun mesin ($\text{cm}^3/\text{jam}$), tarif jam mesin (utilisasi), biaya tenaga kerja finishing, dan yield cetak.</p>
  <h4>Definisi &amp; notasi</h4><p>Elastisitas biaya terhadap parameter $x$ ($E_x = \frac{\Delta C / C}{\Delta x / x}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah satu parameter sebesar $-20\%$ dan $+20\%$ sambil menahan lainnya konstan, catat rentang perubahan biaya unit $\Delta C$, lalu urutkan dari rentang terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila biaya unit terbagi $50\%$ waktu mesin, $25\%$ material, dan $25\%$ finishing, mempercepat waktu mesin $20\%$ memangkas total biaya $10\%$, dua kali lebih berdampak dibanding diskon material $20\%$ ($-5\%$). Latihan: Hitung elastisitas biaya unit jika harga serbuk mewakili $40\%$ harga pokok.</p>
  <h4>Batas Cakupan</h4><p>Analisis mengasumsikan parameter saling independen (mengabaikan efek perubahan laju laser terhadap yield). Rujukan utama: NIST SP 1176 (2014); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Membantu penentuan target optimasi desain di Bab 5-8.</p>
  </details>
  <details>
  <summary><h3>C. Efek Kurva Belajar (Learning Curve) dalam Adopsi Internal</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi penurunan waktu desain, setup, dan tingkat kegagalan seiring bertambahnya pengalaman tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan rumus kurva belajar Wright secara sederhana untuk proyeksi jam kerja pascaproses tahun pertama.</p>
  <h4>Poin bahasan</h4><p>Rumus $T_N = T_1 \cdot N^b$ dengan $b = \ln(LR)/\ln(2)$; laju belajar industri manufaktur manual (umumnya $LR \approx 80\%\text{--}90\%$); penurunan rework dan waktu iterasi fixture.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu unit ke-$1$ ($T_1$); waktu unit ke-$N$ ($T_N$); rasio belajar ($LR$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali jumlah siklus kumulatif berlipat dua, waktu pengerjaan turun menjadi $LR$ kali sebelumnya. Gunakan proyeksi ini untuk tenaga kerja manusia (CAD, pembersihan, QC), bukan untuk kecepatan fisik laser mesin yang tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pembersihan dan perakitan fixture pertama butuh $T_1 = 4{,}0\text{ jam}$ dengan $LR = 0{,}85$, maka pada unit ke-2 turun menjadi $3{,}40\text{ jam}$, dan pada unit ke-4 menjadi $2{,}89\text{ jam}$. Latihan: Hitung estimasi waktu pada unit ke-8 dengan parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Efek belajar melandai setelah beberapa puluh siklus ketika prosedur SOP sudah optimal. Rujukan utama: NIST SP 1176 (2014); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari perhitungan ROI realistis pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Ekonomi: In-House Printer versus Service Bureau</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ambang belanja cetak tahunan di mana pembelian mesin sendiri lebih hemat dibanding menyewa jasa luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung titik impas kepemilikan mesin AM internal berdasarkan biaya modal, pemeliharaan, dan volume penggunaan.</p>
  <h4>Poin bahasan</h4><p>Biaya kepemilikan tahunan (depresiasi + kontrak perawatan + operator + ruang + listrik); fleksibilitas pengiriman same-day internal vs akses puluhan material canggih pada biro jasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Belanja outsource tahunan ($S_{\text{out}}$); biaya tetap tahunan in-house ($F_{\text{in}}$); biaya variabel internal per job ($v_{\text{in}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $F_{\text{in}} + N \cdot v_{\text{in}}$ terhadap $N \cdot p_{\text{vendor}}$. Tambah nilai strategis kerahasiaan IP dan pengurangan waktu tunggu sebelum memutuskan membeli mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Printer komposit meja industri berbiaya tetap tahunan $F_{\text{in}} = \text{Rp45 juta}$ dengan biaya bahan $\text{Rp250.000/fixture}$. Jika harga vendor $\text{Rp1.750.000/fixture}$, titik impas beli mesin adalah $N_{BE} = 45.000.000 / 1.500.000 = 30$ fixture per tahun. Latihan: Tentukan apakah perusahaan dengan kebutuhan 12 fixture/tahun sebaiknya membeli atau memakai jasa vendor.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup evaluasi fasilitas ruang bersih/gas inert khusus untuk logam PBF-LB/M yang memerlukan CAPEX infrastruktur tinggi. Rujukan utama: NIST SP 1176 (2014); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Menunjang rencana investasi bertahap di Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Model Keputusan Biaya untuk Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan indikator biaya, break-even, utilisasi, dan in-house vs outsource ke dalam satu kerangka lembar kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun ringkasan kelayakan ekonomi satu halaman untuk proposal proyek jig, spare part, atau produk akhir.</p>
  <h4>Poin bahasan</h4><p>Tujuh angka wajib dalam business case: biaya unit baseline, biaya unit AM efektif (termasuk yield), $N_{BE}$, penghematan waktu tunggu, biaya investasi awal, periode balik modal (payback), dan sensitivitas utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode balik modal ($PP = \text{Investasi} / \text{Penghematan Tahunan Bersih}$, bulan/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh asumsi (utilisasi $U$, yield $Y$, dan biaya pascaproses) tertulis eksplisit di samping setiap angka hasil hitung agar tinjauan manajemen transparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proposal 5 printer FDM internal berinvestasi $\text{Rp300 juta}$ menghemat $\text{Rp1,2 miliar/tahun}$ dari outsourcing jig, menghasilkan $PP = 3\text{ bulan}$ dengan utilisasi $55\%$. Latihan: Susun daftar 7 baris ringkasan ekonomi untuk satu proyek spare part pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan audit akuntansi keuangan perusahaan. Rujukan utama: NIST SP 1176 (2014); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun ekonomi biaya (Bab 2-4) dan membuka studi mendalam jig & fixture di Bab 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengantar Desain Jig dan Fixture Cetak 3D (Alat Bantu Produksi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip dasar perancangan jig (pemandu alat) dan fixture (penahan benda kerja) dengan pendekatan AM agar presisi, awet, dan mudah dipakai di lantai pabrik.</p>
  <details>
  <summary><h3>A. Perbedaan Fungsional Jig, Fixture, dan Gauge Inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menghindari salah kaprah terminologi dan tujuan desain pada tiga jenis alat bantu utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan fungsi teknis, toleransi, dan kebutuhan keausan permukaan antara jig, fixture, dan gauge.</p>
  <h4>Poin bahasan</h4><p>Jig memandu alat kerja (mis. bushing bor); fixture memegang benda kerja diam saat perakitan, pengelasan, atau pemindaian optik; gauge memeriksa lolos/tidak lolos dimensi (go/no-go).</p>
  <h4>Definisi &amp; notasi</h4><p>Repeatability posisi ($\pm \delta_p$, $\text{mm}$); beban jepit ($F_c$, $\text{N}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bushing baja standar (press-fit drill bushing) pada jig polimer agar mata bor tidak merusak lubang cetak. Pada gauge go/no-go, cetak hanya sebagai pembanding visual cepat kecuali dikalibrasi CMM rutin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jig bor lubang bodi plastik dibuat dari PA12-CF namun dilengkapi 4 bushing baja keras DIN 179 agar tetap presisi setelah ribuan kali pengeboran. Latihan: Klasifikasikan alat berikut ke jig, fixture, atau gauge: (a) sarang pemegang PCB saat penyolderan, (b) templat garis potong pipa, (c) blok cek lebar celah pintu mobil.</p>
  <h4>Batas Cakupan</h4><p>Alat ukur master tersertifikasi ISO 17025 tidak dibuat dari polimer cetak langsung. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Dasar aplikasi langsung pada studi kasus Bab 8 dan referensi Krznar et al. (2016).</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Penempatan 3-2-1 untuk Benda Kerja Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan kinematika untuk mengunci enam derajat kebebasan (6 DOF) benda kerja tanpa penguncian berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menempatkan titik kontak (locators) pada fixture AM mengikuti prinsip 3-2-1 guna mencegah goyang atau distorsi benda kerja tipis.</p>
  <h4>Poin bahasan</h4><p>Tiga titik pada bidang datum primer (menahan 1 translasi + 2 rotasi), dua titik pada datum sekunder (1 translasi + 1 rotasi), dan satu titik pada datum tersier (1 translasi terakhir).</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat kebebasan (6 DOF: $X, Y, Z, \theta_x, \theta_y, \theta_z$); titik tumpu kontak kecil (point/pad locator).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti bantalan rata lebar (yang peka terhadap kerataan permukaan cetak) dengan tiga tonjolan pad bulat kecil yang dapat diratakan atau diberi pin baja terkalibrasi. Terapkan gaya jepit tepat menghadap titik tumpu agar tidak melenturkan benda kerja tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fixture pemegang tutup plastik berdinding tipis untuk pemindaian 3D hanya memakai tiga bantalan bawah lembut dan dua pin penyelarasan samping agar bodi plastik tidak tertekan melengkung (selaras temuan Krznar et al., 2016). Latihan: Gambar skema posisi 3-2-1 untuk pelat persegi panjang berukuran $150 \times 80\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika getaran pemotongan CNC berat. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menerapkan toleransi dan datum perakitan yang selaras dengan ISO/ASTM 52910 (2018).</p>
  </details>
  <details>
  <summary><h3>C. Desain Permukaan Aus yang Dapat Diganti (Replaceable Wear Inserts)</h3></summary>
  <p><strong>Catatan:</strong> Memperpanjang umur fixture polimer dengan menempatkan sisipan baja atau blok kecil yang mudah dicetak ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memisahkan badan struktural utama fixture dari zona kontak cepat aus agar perawatan murah.</p>
  <h4>Poin bahasan</h4><p>Strategi modularitas insert; penggunaan pin dowel baja, bantalan kuningan, atau pelat aus polimer bertukar-cepat pada area geser tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Umur pakai zona aus ($N_{\text{cycles}}$); waktu penggantian insert ($t_{\text{swap}}$, menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi seluruh permukaan yang bergesekan setiap kali benda kerja dipasang/dilepas. Rancang kantung snap-in atau sekrup M4 untuk memasang sisipan aus terpisah sehingga ketika aus hanya insert kecil yang diganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian insert kontak seharga $\text{Rp120.000}$ setiap 2 bulan jauh lebih ekonomis dibanding membuang dan mencetak ulang badan fixture besar seharga $\text{Rp3.500.000}$. Latihan: Tentukan tiga lokasi wajib sisipan aus pada fixture perakitan casing logam bertajuk siku tajam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlakuan pengerasan permukaan baja (nitridasi/karburasi). Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menekan biaya siklus hidup tooling pada analisis ROI Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Pengikat Sisipan Ulir dan Perangkat Keras Standar</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan bodi AM dengan toggle clamp, pegas, magnet, dan baut katalog industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang dudukan kuat untuk perangkat keras jepit standar tanpa mengandalkan ulir cetak polimer.</p>
  <h4>Poin bahasan</h4><p>Heat-set brass insert, captive hex nut, dan through-bolt; jarak tepi aman untuk lubang sekrup pada polimer komposit; penempatan slot magnet neodymium tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak tepi minimum ($e \ge 1{,}5\,d$); diameter bos luar insert ($D_{\text{boss}} \ge 1{,}8\,d_{\text{insert}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pengencangan berulang lebih dari 5 kali pada fixture plastik, wajibkan insert kuningan atau mur tertanam. Sediakan bidang rata tegak lurus sumbu baut untuk dudukan toggle clamp komersial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fixture perakitan menggunakan toggle clamp horizontal yang dibaut ke empat insert M5 dengan bos berdiameter $13\text{ mm}$ ($D_{\text{boss}}/d_{\text{insert}} \approx 1{,}86$) agar tahan gaya tarik ratusan newton. Latihan: Tentukan dimensi lubang dan bos untuk pemasangan baut pengikat M6 ber-captive nut pada fixture nilon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kekuatan geser sambungan baut logam tinggi sesuai VDI 2230. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Diterapkan penuh pada studi kasus jig pengeboran Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi Permanen: Embossing Nomor Alat dan Revisi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah alat bantu usang tetap terpakai di lini perakitan melalui penandaan fisik langsung di model CAD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menambahkan penandaan teks timbul/tenggelam terbaca (part number, revisi, kode warna, dan arah panah) pada setiap desain tooling AM.</p>
  <h4>Poin bahasan</h4><p>Tinggi teks dan kedalaman emboss minimum agar jelas terbaca pascacatak; pencantuman tanggal cetak, nomor aset, dan label orientasi 'ATAS / SISI OPERATOR'; integrasi kode QR atau tag RFID.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman/ketinggian huruf ($h_t \approx 0{,}6\text{--}1{,}0\text{ mm}$); tebal garis huruf ($w_t \ge 0{,}8\text{ mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih teks cekung (debossed) pada permukaan atas atau samping agar tidak mengganggu datum rata dan tidak tersenggol benda kerja. Gunakan kode revisi berurutan (`REV-A`, `REV-B`) yang selaras dengan sistem dokumen mutu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat revisi B menggeser lubang baut $2\text{ mm}$, emboss besar `REV-B` pada permukaan pegangan operator langsung membedakan jig aktif dari jig lama di rak bengkel. Latihan: Susun 4 informasi wajib yang harus di-emboss pada fixture perakitan lini elektronik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data ERP/MES pengelola aset tooling. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menyambung protokol keterlacakan mutu pada Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemilihan Material Polimer, Komposit Serat, dan Logam untuk Tooling</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan panduan pemilihan material tooling cetak 3D berdasarkan kekakuan, suhu layanan, ketahanan kimia/cairan potong, dan keamanan elektrostatik (ESD).</p>
  <details>
  <summary><h3>A. Perbandingan Polimer Dasar: PLA, PETG, ABS, ASA, dan PA12</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui batas operasional polimer standar untuk mencegah kegagalan getas atau meleleh di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih polimer cetak 3D dasar yang sesuai suhu kerja, beban benturan, dan paparan pelarut workshop.</p>
  <h4>Poin bahasan</h4><p>PLA kaku namun getas dan melunak dekat $55\text{--}60^\circ\text{C}$; PETG tahan kimia ringan; ABS/ASA tahan panas lebih tinggi ($\sim 95\text{--}100^\circ\text{C}$) dan cocok untuk jig las ringan/ruang luar; PA12 (nylon) ulet, tahan lelah geser, dan populer pada SLS/MJF.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu defleksi panas ($HDT$, $^\circ\text{C}$); kekuatan tarik ($\sigma_u$, $\text{MPa}$); regangan putus ($\varepsilon_b$, $\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan margin termal $T_{\text{kerja,max}} \le HDT - 15^\circ\text{C}$ agar fixture tidak melunak di bawah tekanan jepit saat terpapar panas lampu atau mesin sekitar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jig pengeringan oven bersuhu $70^\circ\text{C}$ akan melengkung bila dicetak dari PLA ($HDT \approx 55^\circ\text{C}$), sehingga wajib beralih ke ABS/ASA ($HDT \approx 95\text{--}100^\circ\text{C}$) atau PC. Latihan: Pilih material polimer dasar terbaik untuk sarang pemegang komponen yang dibersihkan rutin dengan isopropil alkohol (IPA).</p>
  <h4>Batas Cakupan</h4><p>Nilai HDT spesifik harus selalu diverifikasi pada lembar data teknis (TDS) pemasok filamen/serbuk aktual. Rujukan utama: ISO/ASTM 52910 (2018); Krznar et al. (2016).</p>
  <h4>Keterkaitan</h4><p>Menjadi pilihan dasar sebelum beralih ke komposit serat pada Subbab 6B.</p>
  </details>
  <details>
  <summary><h3>B. Komposit Serat Karbon (CF) dan Serat Kaca (GF) untuk Kekakuan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan modulus lentur alat bantu berlengan panjang tanpa beralih ke logam berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kapan komposit serat pendek (chopped CF/GF) atau serat kontinu (CFF) diperlukan untuk menggantikan aluminium.</p>
  <h4>Poin bahasan</h4><p>Lonjakan modulus elastisitas dan stabilitas dimensi PA-CF dibanding PA murni; sifat abrasif terhadap nosel biasa (memerlukan nosel baja keras); penguatan serat kontinu lokal di lengan panjang fixture.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus lentur ($E_f$, $\text{GPa}$); defleksi maksimum kantilever ($\delta = FL^3 / (3 E_f I)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika defleksi ujung fixture di bawah beban jepit melampaui toleransi rakit, tingkatkan kekakuan terlebih dahulu melalui momen inersia penampang ($I$, mis. profil I/rusuk) lalu beralih ke PA-CF atau serat karbon kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lengan pemegang end-of-arm tooling robot sepanjang $250\text{ mm}$ yang berdefleksi $1{,}8\text{ mm}$ pada PA12 murni turun menjadi sekitar $0{,}6\text{ mm}$ ketika beralih ke PA12-CF bermodulus 3 kali lipat. Latihan: Hitung pengurangan defleksi relatif bila modulus elastisitas naik dari $1{,}8\text{ GPa}$ ke $6{,}3\text{ GPa}$ pada geometri identik.</p>
  <h4>Batas Cakupan</h4><p>Komposit serat pendek tetap memiliki sifat antar-lapis (arah Z) lebih lemah dibandingkan bidang cetak XY. Rujukan utama: ISO/ASTM 52910 (2018); Krznar et al. (2016).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada desain jig pengeboran presisi di Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Material Khusus: ESD-Safe, Flame-Retardant, dan Elastomer TPU</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi kebutuhan lini elektronik, penerbangan, dan pelindung gores benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kebutuhan sifat fungsional khusus seperti disipasi listrik statis, tahan api, dan permukaan lunak pelindung.</p>
  <h4>Poin bahasan</h4><p>Polimer ESD-safe (PETG-ESD, ABS-ESD, PA-ESD) untuk jig PCB agar mencegah kerusakan komponen sensitif; polimer UL94 V-0 tahan api; sisipan bantalan lunak TPU (Shore 85A-95A) untuk menjepit permukaan cat atau kaca.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistivitas permukaan ESD ($R_s$, rentang disipatif umumnya $10^5\text{--}10^{11}\,\Omega/\text{sq}$); kekerasan Shore A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi resistivitas permukaan pascacatak pada minimal tiga titik kontak (termasuk jalur pentanahan fixture ke meja kerja). Untuk pelindung gores, buat bantalan TPU bertekstur tipis yang dapat diselipkan ke badan fixture kaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fixture perakitan papan sirkuit mikro wajib memakai material ESD-safe terverifikasi agar muatan statis dari gesekan operator tidak merusak chip semikonduktor. Latihan: Pilih kombinasi material dua bagian untuk fixture penjepit lensa kamera optik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar uji sertifikasi ESD lengkap ANSI/ESD S20.20. Rujukan utama: ISO/ASTM 52910 (2018); Krznar et al. (2016).</p>
  <h4>Keterkaitan</h4><p>Menyambung pertimbangan keselamatan kerja di Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Tooling Wajib Menggunakan Logam AM atau Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas kapan polimer tidak lagi memadai dan logam harus dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi kondisi operasi (suhu tinggi, gaya jepit besar, keausan ekstrem) yang mengharuskan tooling logam atau rangka baja dengan insert AM.</p>
  <h4>Poin bahasan</h4><p>Jig pengelasan suhu tinggi, fixture mesin potong berbeban berat, dan die penekan lembaran logam; solusi hibrida hemat biaya (pelat dasar baja murah + sisipan panduan cetak AM).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan izin kerja; suhu layanan kontinu ($T_c$, $^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya cetak logam penuh terhadap desain hibrida pelat baja standar berlubang yang dipadukan komponen bentuk bebas AM. Pilih hibrida bila lebih dari $60\%$ volume fixture hanyalah alas datar sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fixture pengelasan knalpot memakai rangka baja las datar sebagai penahan panas dan rangka penguat, sedangkan dua penjepit lengkung presisi dicetak lokal sehingga total biaya turun $45\%$. Latihan: Berikan alasan pemilihan hibrida versus PBF-LB/M penuh untuk jig penyangga pipa berat sepanjang $600\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan las struktur rangka baja standar. Rujukan utama: ISO/ASTM 52910 (2018); Krznar et al. (2016).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan material dengan studi kasus Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Ketahanan Kimia dan Lingkungan Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Mencegah degradasi dini alat bantu akibat cairan pendingin, oli hidrolik, dan pelarut pembersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengecek kecocokan material tooling terhadap paparan cairan industri sebelum dirilis ke lantai pabrik.</p>
  <h4>Poin bahasan</h4><p>Degradasi hidrolitik PLA di kelembapan tinggi; kerentanan ABS terhadap aseton; ketahanan baik PA12 terhadap banyak oli dan bahan bakar; risiko pelapisan permukaan tipis (sealing) pada komponen berpori.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa kompatibilitas kimia (baik / terbatas / tidak disarankan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji perendaman kupon kecil selama $24\text{--}72\text{ jam}$ dalam cairan bengkel aktual bila data pemasok belum jelas, lalu ukur perubahan massa dan dimensi sebelum mencetak fixture penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fixture pencuci komponen yang terpapar cairan pelarut aseton cepat melunak bila dibuat dari ABS; menggantinya ke PP atau PA12 mempertahankan stabilitas dimensi. Latihan: Tentukan tiga parameter uji cepat kelayakan kimia bagi fixture ruang oli transmisi.</p>
  <h4>Batas Cakupan</h4><p>Paparan asam kuat atau pelarut industri ekstrem memerlukan pengujian laboratorium material khusus. Rujukan utama: ISO/ASTM 52910 (2018); Krznar et al. (2016).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan membuka aspek ergonomi serta keselamatan operator di Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Ergonomi, Pengurangan Massa, dan Fitur Keamanan Shop-Floor Tooling</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perancangan alat bantu produksi AM yang aman, ringan, dan mudah dipakai operator selama shift kerja penuh tanpa menimbulkan kelelahan otot.</p>
  <details>
  <summary><h3>A. Pengurangan Massa Tooling dan Batas Beban Angkat Operator</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak peralihan dari blok baja/aluminium ke polimer komposit berongga terhadap kesehatan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan pengurangan massa tooling dan memeriksa kepatuhannya terhadap batas angkat berulang ergonomis.</p>
  <h4>Poin bahasan</h4><p>Massa jenis polimer ($\sim 1{,}0\text{--}1{,}2\text{ g/cm}^3$) dibandingkan aluminium ($\sim 2{,}7\text{ g/cm}^3$) dan baja ($\sim 7{,}85\text{ g/cm}^3$); pengosongan inti (infill $20\%\text{--}40\%$) dengan kulit padat tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa jenis ($\rho$, $\text{g/cm}^3$); fraksi pengurangan massa ($\eta_m = (m_0 - m_1)/m_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan massa alat bantu baja/aluminium padat terhadap badan cetak PA12-CF berongga (infill $30\%$ gyroid + 4 dinding luar) sambil tetap mempertahankan kekakuan lentur dengan rusuk terarah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah jig pemeriksa aluminium padat bermassa $4{,}2\text{ kg}$ yang diangkat operator 150 kali per shift diubah ke PA12-CF berongga bermassa $1{,}1\text{ kg}$ ($\eta_m = 73{,}8\%$), memangkas beban kumulatif dari $630\text{ kg}$ menjadi $165\text{ kg}$ per shift. Latihan: Hitung penurunan massa bila fixture baja $800\text{ cm}^3$ diganti polimer infill efektif $45\%$ ($\rho_{\text{eff}} \approx 0{,}55\text{ g/cm}^3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar biomekanika NIOSH lifting equation penuh. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menyambung keuntungan alat bantu pada Bab 1B dan pemilihan material Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Desain Pegangan Ergonomis dan Radius Tepi Aman Operator</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan sudut tajam yang sering melukai tangan atau merobek sarung tangan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membentuk pegangan alami (contoured grip) dan fillet tepi aman pada permukaan sentuh tooling.</p>
  <h4>Poin bahasan</h4><p>Radius fillet pegangan dan tepi luar ($r_f \ge 2\text{--}3\text{ mm}$); diameter pegangan silinder/oval nyaman untuk genggaman tangan dewasa ($30\text{--}40\text{ mm}$); tekstur anti-selip ringan (knurling cetak).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter genggaman efektif ($d_g$, $\text{mm}$); radius tepi aman ($r_e$, $\text{mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit seluruh permukaan luar yang dipegang atau dilewati tangan operator: pastikan bebas tepi tipis atau sudut siku tajam dan sediakan lubang jari/pegangan seimbang di dekat pusat massa alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan pegangan lengkung berdiameter $34\text{ mm}$ dengan alur jari lembut langsung di badan cetak tidak menambah biaya CNC seperti pada logam pejal namun meningkatkan kenyamanan genggaman operator. Latihan: Identifikasi tiga bagian yang perlu diberi fillet besar pada jig pasang stiker pintu kendaraan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi alat pelindung diri (APD). Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menerapkan keunggulan kompleksitas bebas AM pada produk internal.</p>
  </details>
  <details>
  <summary><h3>C. Pencegahan Salah Pasang (Poka-Yoke) Terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Merancang geometri fisik yang mustahil dipasang terbalik oleh operator di bawah tekanan lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyematkan fitur asimetris fisik (poka-yoke) agar benda kerja hanya dapat masuk pada satu orientasi benar.</p>
  <h4>Poin bahasan</h4><p>Pin kunci berdiameter berbeda; pasak pemandu tidak simetris; jendela inspeksi visual langsung pada area kontak kritis; kode warna filamen berbeda untuk sisi kiri vs kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme poka-yoke (error-proofing); celah pencegah terbalik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji coba terbalik: putar model benda kerja $180^\circ$ di CAD dan cek apakah masih bisa duduk rata di fixture. Tambahkan rusuk penghalang fisik sehingga orientasi salah langsung bertabrakan jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dudukan perakitan sensor kiri dan kanan terlihat hampir identik; mencetak fixture kiri berwarna biru dengan pin kunci offset $+3\text{ mm}$ dan kanan berwarna oranye dengan pin $-3\text{ mm}$ menghilangkan salah pasang di lini. Latihan: Usulkan dua ide poka-yoke fisik untuk fixture pemasangan konektor kabel simetris.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sensor elektronik/kamera visi otomatis pada stasiun kerja. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Mendukung penurunan tingkat cacat perakitan pada ROI Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Kekuatan Jepit, Gaya Balik, dan Pencegahan Patah Antar-Lapis</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar beban pengungkit toggle clamp tidak menarik lapisan FDM secara tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyelaraskan orientasi cetak fixture terhadap arah gaya jepit dan gaya reaksi utama.</p>
  <h4>Poin bahasan</h4><p>Sumbu tegangan tarik maksimum selalu harus sejajar bidang XY; penghindaran sudut dalam tajam tanpa fillet di pangkal lengan jepit; penambahan penguat rusuk segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya jepit ($F_c$, $\text{N}$); kekuatan antar-lapis arah-Z ($\sigma_{y,Z}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan panah gaya kerja saat operator menekan tuas clamp. Orientasikan fixture pada pelat bangun sehingga vektor gaya tarik/lentur tidak bertumpu pada bidang belah antar-lapis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kait penahan pada jig las FDM yang dicetak berdiri patah saat menerima hentakan $120\text{ N}$. Memutar orientasi cetak tidur $90^\circ$ dan menambah rusuk belakang membuat komponen menahan lebih dari $300\text{ N}$ tanpa retak. Latihan: Tentukan orientasi cetak paling aman untuk braket siku penopang toggle clamp.</p>
  <h4>Batas Cakupan</h4><p>Analisis kegagalan kejut jangka panjang tetap menuntut uji siklus buka-tutup lapangan. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung prinsip keselamatan mekanis sebelum studi kasus Bab 8.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validasi Lantai Pabrik (Shop-Floor Acceptance)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol uji coba singkat bersama operator sebelum fixture dipakai penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan uji terima lapangan satu shift untuk menangkap kekurangan praktis sebelum produksi permanen.</p>
  <h4>Poin bahasan</h4><p>Uji kemudahan masuk-lepas benda kerja (cycle time); uji kekokohan jepit dan tidak ada goyangan; pengecekan kemudahan pembersihan serpihan/debu; tanda tangan persetujuan leader lini.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu siklus pasang-lepas ($t_c$, detik); catatan umpan balik revisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji 20 siklus berurutan dengan operator asli lini, catat waktu rata-rata serta hambatan fisik apa pun, lalu cetak revisi `REV-B` bila ditemukan gesekan atau gangguan akses tangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji 20 siklus jig bor, operator mengeluhkan serpihan plastik menumpuk di pojok cekung; revisi cepat dalam 1 hari membuka saluran pembuangan serbuk di dasar jig sehingga pembersihan tak lagi menghambat lini. Latihan: Susun 5 poin checklist uji terima operator untuk fixture pemindaian 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji kalibrasi CMM bila alat digunakan sebagai referensi dimensi. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menutup persiapan teknis menuju studi kasus lengkap di Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus Terintegrasi: Jig Pengeboran dan Fixture Pemindaian 3D</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan dua kasus nyata lengkap: (1) jig pengeboran komponen panel bodi dan (2) fixture otomatis pemindaian 3D benda kerja berdinding tipis merujuk Krznar et al. (2016).</p>
  <details>
  <summary><h3>A. Kasus 1: Masalah Awal dan Target Re-desain Jig Pengeboran</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi dasar jig aluminium lama serta sasaran perbaikan waktu, biaya, dan bobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan ruang lingkup teknis dan tolok ukur ROI untuk proyek jig pengeboran komposit cetak 3D.</p>
  <h4>Poin bahasan</h4><p>Jig lama berupa blok aluminium CNC seharga $\text{Rp11.500.000}$, waktu tunggu 18 hari, bobot $3{,}8\text{ kg}$, untuk mengebor 4 lubang $\varnothing 6{,}5\text{ mm}$ pada panel plastik melengkung.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi posisi lubang ($\pm 0{,}25\text{ mm}$); jumlah lubang per panel ($4$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat seluruh parameter dasar: biaya, lead time, bobot, waktu pasang operator, dan potensi kerusakan permukaan panel selama pengeboran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Target re-desain menetapkan biaya cetak $+$ bushing $\le \text{Rp2.200.000}$ ($-80\%$), lead time $\le 3$ hari, dan bobot $\le 1{,}2\text{ kg}$ dengan repeatability posisi lubang tetap masuk $\pm 0{,}25\text{ mm}$. Latihan: Identifikasi tiga risiko utama jika jig dicetak tanpa bushing baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup jig pengeboran presisi dirgantara ($\pm 0{,}02\text{ mm}$). Rujukan utama: Krznar et al. (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menerapkan seluruh panduan Bab 5-7.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 1: Desain Jig Komposit, Bushing Baja, dan Poka-Yoke</h3></summary>
  <p><strong>Catatan:</strong> Menyusun arsitektur jig agar kaku, tahan aus, dan bebas salah pasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang kombinasi bodi cetak PA12-CF, empat bushing baja keras, dan dua fitur poka-yoke fisik.</p>
  <h4>Poin bahasan</h4><p>Permukaan kontak mengikuti kontur panel plastik (offset $+0{,}3\text{ mm}$ di area non-datum); 4 lubang pra-cetak untuk press-fit bushing baja; rusuk pengaku di punggung jig; saluran buang tatal bor di sekitar lubang.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter luar bushing ($D_b = 10\text{ mm}$); lubang press-fit desain ($d_{\text{fit}}$, dikalibrasi kupon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cetak kupon kalibrasi 3 diameter ($9{,}90$, $9{,}95$, $10{,}00\text{ mm}$) untuk mendapatkan sesuaian tekan (press-fit) pas tanpa memecahkan dinding bos polimer. Tambah chamfer $1\text{ mm}$ untuk memandu pemasangan awal bushing.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan lubang kalibrasi $9{,}92\text{ mm}$ dan penebalan bos luar $D_{\text{boss}} = 18\text{ mm}$, keempat bushing masuk kokoh dan tidak berputar saat mata bor bekerja. Latihan: Tentukan posisi dua lubang buang tatal agar serpihan tidak menjepit benda kerja.</p>
  <h4>Batas Cakupan</h4><p>Bushing baja dibeli sebagai komponen standar katalog. Rujukan utama: Krznar et al. (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan prinsip insert aus Bab 5C dan pengikat Bab 5D.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 1: Perhitungan Penghematan Biaya, Waktu, dan Evaluasi Umur Pakai</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan analisis ekonomi dan hasil uji lapangan setelah ribuan siklus pengeboran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung ROI riil dan titik balik modal satu proyek jig pengeboran cetak 3D.</p>
  <h4>Poin bahasan</h4><p>Rincian biaya: filamen/serbuk PA12-CF $\text{Rp950.000}$, 4 bushing baja $+$ insert $+$ toggle clamp $\text{Rp450.000}$, jam mesin/operator $\text{Rp500.000}$ (total $\text{Rp1.900.000}$). Lead time turun dari 18 hari ke 2 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan langsung per unit ($\Delta C$); bobot final ($1{,}05\text{ kg}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Delta C = \text{Rp11.500.000} - \text{Rp1.900.000} = \text{Rp9.600.000}$ ($83{,}5\%$ lebih murah) dan penurunan bobot $(3{,}8 - 1{,}05)/3{,}8 = 72{,}4\%$. Catat waktu uji akurasi lubang pada panel ke-1, ke-100, dan ke-500.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penghematan 4 jig serupa pada lini perakitan berjumlah $\text{Rp38.400.000}$, cukup untuk menutup investasi satu printer industri ringan dalam satu kuartal. Latihan: Hitung kembali persentase penghematan jika badan jig perlu dicetak ulang satu kali setelah 1.000 siklus.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan penghematan tak langsung akibat produksi dimulai 16 hari lebih cepat. Rujukan utama: Krznar et al. (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menerapkan model biaya Bab 2 dan kerangka bisnis Bab 4E.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 2: Tantangan Pemegangan Komponen Tipis untuk Pemindaian 3D</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari studi kasus Krznar et al. (2016) mengenai fixture meja putar otomatis pada sel pengukuran optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang fixture yang memegang benda plastik berdinding tipis tanpa menimbulkan deformasi maupun menghalangi sinar pemindai.</p>
  <h4>Poin bahasan</h4><p>Masalah utama: komponen tipis melengkung bila dijepit terlalu kuat atau terjatuh saat meja putar berakselerasi; syarat bebas bayangan optik (line-of-sight occlusion) selama pemindaian $360^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Oklusi optik; kekakuan penopang pilar berlubang; repeatability posisi pada meja putar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan area kontak benda kerja dengan menggunakan pilar tipis berongga (hemat material dan waktu cetak) yang dilengkapi klip/snap-fit pelepas lembut dan base kunci ke meja putar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam studi Krznar et al. (2016), fixture tutup bor dicetak dengan pilar berlubang melalui teknologi PolyJet sehingga tidak bergeser selama putaran otomatis sambil memangkas konsumsi material. Latihan: Jelaskan mengapa warna gelap mate lebih disukai daripada putih mengilap untuk fixture pemindai optik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip desain fixture optik, bukan kalibrasi algoritma kamera stereo pemindai. Rujukan utama: Krznar et al. (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menjembatani bab tooling langsung ke proses rekayasa balik di Bab 10.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 2: Optimasi Pilar Berlubang dan Fitur Snap-Fit Pengunci</h3></summary>
  <p><strong>Catatan:</strong> Merinci penyesuaian geometri fixture pemindaian agar cepat dicetak dan cepat dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggabungkan fitur berongga pengurang massa dengan snap-fit pemegang ringan untuk mempercepat pemindaian seri.</p>
  <h4>Poin bahasan</h4><p>Pilar penyangga berpenampang berlubang; toleransi dudukan klip agar komponen mudah dilepas operator tanpa merusak permukaan; tanda orientasi tetap pada dasar fixture.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pasang ke fixture ($t_{\text{load}}$, detik); jumlah sudut oklusi tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi di CAD sudut pandang kamera pemindai dari minimal 6 arah azimuth. Pangkas lebar tiang fixture di luar jalur beban gravitasi hingga menyisakan kekakuan cukup untuk rotasi meja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membuka lubang jendela elips pada tiang fixture mengurangi volume cetak sebesar $38\%$ sekaligus menurunkan risiko pantulan cahaya liar saat pemindaian. Latihan: Rancang dua fitur penahan lembut untuk menahan pipa plastik berdiameter $40\text{ mm}$ pada meja putar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan elemen hingga nonlinier pada elastisitas klip snap-fit. Rujukan utama: Krznar et al. (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kembali prinsip pengurangan massa Bab 7A.</p>
  </details>
  <details>
  <summary><h3>F. Pelajaran Lintas Kasus dan Template Standar Permintaan Tooling</h3></summary>
  <p><strong>Catatan:</strong> Menyusun formulir standar agar tim produksi dapat meminta tooling cetak 3D secara cepat dan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang formulir brief 1 halaman (Tooling Request Sheet) bagi kolaborasi operator produksi dan desainer AM.</p>
  <h4>Poin bahasan</h4><p>Data wajib permintaan: foto/CAD benda kerja, proses kerja (bor/rakit/ukur), gaya/suhu/kimia lingkungan, toleransi kritis, target jumlah siklus, dan tenggat pemakaian.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar Formulir Tooling Request; kategori prioritas (darurat lini / perbaikan mutu / ergonomi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci aturan bahwa tidak ada permintaan fixture yang langsung dicetak tanpa mencantumkan minimal suhu kerja, paparan cairan kimia, dan satu datum utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Template satu halaman memotong bolak-balik klarifikasi email dari 5 hari menjadi 1 rapat 15 menit bersama kepala lini. Latihan: Lengkapi lima kolom formulir permintaan untuk alat bantu pemasangan stiker label botol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada tata kelola permintaan tooling internal skala bengkel atau pabrik. Rujukan utama: Krznar et al. (2016); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun Tooling (Bab 5-8) dan membuka rumpun Spare Part (Bab 9-12).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Manajemen Suku Cadang (Spare Part) dan Strategi Inventaris Digital</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas transisi dari gudang suku cadang fisik berukuran besar ke perpustakaan digital tervalidasi (digital inventory) untuk mesin berumur panjang.</p>
  <details>
  <summary><h3>A. Segmentasi Inventaris Suku Cadang (ABC-XYZ) untuk Kandidat AM</h3></summary>
  <p><strong>Catatan:</strong> Memilah ribuan SKU gudang agar fokus AM tertuju pada barang lambat bergerak (slow-moving) dan mahal disimpan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengklasifikasikan SKU suku cadang untuk menemukan kandidat paling ideal diproduksi sesuai permintaan (print-on-demand).</p>
  <h4>Poin bahasan</h4><p>Kelas C-Z (permintaan jarang, tidak terduga, berisiko usang) dan suku cadang fase akhir umur mesin (end-of-life) adalah target utama AM; barang kelas A-X bervolume tinggi tetap lebih murah dengan stok konvensional.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi permintaan tahunan ($D$, unit/tahun); biaya simpan tahunan ($h_c$); status SKU (fisik vs digital).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik data riwayat permintaan 3 tahun terakhir dari ERP. Saring barang dengan $D \le 10$ unit/tahun, waktu tunggu lama ($LT &gt; 4$ minggu), dan dimensi sesuai ruang bangun AM sebagai daftar prioritas digitalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 2.000 SKU suku cadang pabrik, 180 barang memiliki $D \le 5$ unit/tahun dan sering tidak tersedia saat darurat; 45 di antaranya memenuhi batas material dan ukuran AM untuk dipindahkan ke inventaris digital. Latihan: Klasifikasikan tiga suku cadang (filter oli harian, tuas pengatur tua $D=1$/tahun, bantalan bola 6205) ke strategi stok fisik atau digital.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi model peramalan stok stokastik multi-eselon penuh. Rujukan utama: TU/e Philips Healthcare Study; ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung kerangka nilai ekonomi TU/e Philips Healthcare pada Bab 12.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Gudang Digital (Digital Inventory) dan Tata Kelola Berkas</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan resep produksi tervalidasi, bukan sekadar berkas CAD mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan isi minimum satu 'paket data digital suku cadang' (Digital Part Package) agar dapat dicetak ulang secara konsisten bertahun-tahun kemudian.</p>
  <h4>Poin bahasan</h4><p>Komponen paket: CAD/3MF terkunci revisi, spesifikasi material dan lot, profil orientasi/support slicer, instruksi pascaproses, rencana inspeksi, dan bukti persetujuan kualifikasi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Digital Part Package (DPP); kontrol revisi (configuration management); checksum integritas berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pengendalian versi ketat sesuai semangat ISO/ASTM 52920 (2023): hanya berkas berstatus `RELEASED` yang boleh dikirim ke printer produksi; arsip lama dipindahkan ke folder tidak aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tutup roda gigi plastik dicetak ulang setelah 4 tahun menggunakan DPP yang sama persis, menjamin ukuran, orientasi, dan kekuatan identik tanpa perlu eksperimen ulang. Latihan: Sebutkan lima dokumen wajib di dalam satu folder DPP suku cadang industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem enkripsi siber tingkat perusahaan atau blockchain. Rujukan utama: TU/e Philips Healthcare Study; ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat keamanan hukum lisensi digital di Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Desentralisasi Produksi versus Hub Manufaktur Terpusat</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara menaruh printer di tiap pabrik cabang atau mengirim pesanan digital ke pusat cetak bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan biaya, kecepatan pengiriman, dan konsistensi mutu antara model produksi tersentralisasi dan terdistribusi.</p>
  <h4>Poin bahasan</h4><p>Model terpusat (utilisasi mesin tinggi, kualitas terawasi ketat di satu lokasi sesuai NIST SP 1176) versus model terdistribusi (nol waktu kirim kargo fisik, namun beban kualifikasi tiap situs tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu kirim lokal ($LT_{\text{lokal}}$); biaya logistik hub ($C_{\text{log}}$); jumlah situs cetak ($S$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih hub terpusat untuk suku cadang logam kritis yang menuntut kualifikasi mahal ISO/ASTM 52920. Pilih cetak lokal terdistribusi untuk suku cadang polimer sederhana atau kondisi wilayah terpencil berbiaya kargo ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perusahaan alat berat dengan 8 tambang terpencil menempatkan printer polimer lokal untuk klip/cover darurat sambil memusatkan produksi suku cadang logam PBF-LB/M di 1 hub utama terkualifikasi. Latihan: Tentukan arsitektur produksi paling tepat untuk suku cadang jaringan rumah sakit di 12 kota.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regulasi bea cukai lintas negara atas pengiriman file digital. Rujukan utama: TU/e Philips Healthcare Study; ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan konsep qualified production site pada Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Aspek Kepatuhan Material dan Penggantian Setara (Equivalent Replacement)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika material asli suku cadang (mis. nilon cetak injeksi) diganti material AM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun matriks kesetaraan sifat material (form, fit, function) saat memindahkan suku cadang ke AM.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kekuatan tarik, suhu defleksi panas, ketahanan lelah, dan ketahanan kimia antara material asli dan kandidat AM; penyesuaian ketebalan dinding bila kekuatan AM sedikit lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kesetaraan F3 (Form, Fit, Function); batas penurunan sifat izin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pencocokan minimal pada empat metrik: beban kerja puncak, suhu lingkungan, media kimia, dan umur pakai target. Jangan mengganti tanpa dokumentasi persetujuan teknik (Engineering Change Notice).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi kecil acetal (POM) yang sudah tidak dijual diganti dengan PA12 cetak SLS bertebalan gigi ditambah $+0{,}2\text{ mm}$ atau material PA12-GF setelah melewati uji putar bangku selama 100 jam. Latihan: Bandingkan risiko penggantian tutup tangki solar dari PP injeksi ke ABS cetak FDM.</p>
  <h4>Batas Cakupan</h4><p>Penggantian komponen berkeselamatan tinggi (mis. sistem rem) dilarang tanpa sertifikasi pabrikan resmi. Rujukan utama: TU/e Philips Healthcare Study; ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung validasi suku cadang mesin tua pada Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Penilaian Awal Kelayakan Ekonomi Digitalisasi per SKU</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemborosan biaya rekayasa balik untuk suku cadang yang jarang rusak dan mudah dibeli murah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung titik impas biaya pemindaian/CAD suku cadang terhadap nilai risiko downtime yang dihilangkan.</p>
  <h4>Poin bahasan</h4><p>Biaya sekali jalan (one-time engineering cost): pembongkaran sampel, pemindaian 3D, pemodelan ulang CAD, dan validasi pertama; pembandingnya adalah biaya pesan ulang dan risiko mati mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya rekayasa awal ($C_{\text{NRE}}$); ekspektasi penghematan per kejadian ($\Delta C_{\text{event}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Digitalisasi SKU layak apabila $C_{\text{NRE}}$ lebih kecil dari ekspektasi kerugian akibat satu kali kejadian kelangkaan stok atau penghematan biaya simpan gudang selama $2\text{--}3$ tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Biaya rekayasa balik satu tuas sensor usang adalah $\text{Rp6 juta}$. Karena waktu henti mesin saat tuas patah bernilai $\text{Rp25 juta/hari}$, mendigitalisasi suku cadang ini sudah balik modal sejak kejadian darurat pertama. Latihan: Putuskan apakah engsel pintu lemari kantor standar seharga $\text{Rp15.000}$ layak didigitalisasi dengan biaya NRE $\text{Rp4 juta}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup biaya audit hukum hak cipta suku cadang OEM pihak ketiga. Rujukan utama: TU/e Philips Healthcare Study; ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar inventaris digital sebelum masuk ke teknis reverse engineering di Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rekayasa Balik (Reverse Engineering) dari Pemindaian 3D ke Model CAD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan alur kerja teknis mengubah benda fisik usang tanpa gambar kerja menjadi model CAD parametrik yang bersih dan siap cetak AM.</p>
  <details>
  <summary><h3>A. Pemilihan Teknologi Pengukuran: Kaliper, CMM, dan Pemindai 3D</h3></summary>
  <p><strong>Catatan:</strong> Memilih alat ukur paling cepat dan akurat sesuai tingkat kerumitan permukaan suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan apakah sebuah suku cadang cukup diukur manual (kaliper/mikrometer), CMM, atau pemindai 3D optik/laser.</p>
  <h4>Poin bahasan</h4><p>Geometri prismatik sederhana (pelat, poros, lubang, flens) jauh lebih cepat dan akurat diukur kaliper/CMM; permukaan organik lengkung bebas (impeller, gagang, casing) memerlukan pemindai 3D terstruktur atau laser; kebutuhan CT-scan untuk rongga internal tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Akurasi pemindaian ($\pm \delta_{\text{scan}}$, $\text{mm}$); kerapatan titik (point cloud density).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan praktis: bila seluruh fitur utama dapat didefinisikan dengan $< 15$ ukuran silinder/bidang datar, gunakan pengukuran langsung + CAD. Gunakan pemindai 3D bila terdapat kurva 3D kompleks atau bentuk aus tak simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah flens penyambung pipa dengan 6 lubang baut diukur lebih presisi memakai kaliper digital dan gauge ulir dalam 15 menit dibanding pemindaian laser 2 jam yang masih memerlukan pembersihan noise. Latihan: Pilih alat ukur paling tepat untuk (a) baling-baling pompa air lengkung, (b) braket siku pelat berlubang, dan (c) saluran pendingin dalam blok cor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi internal kamera pemindai cahaya terstruktur. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan desain fixture pemindaian 3D pada Bab 8D-8E.</p>
  </details>
  <details>
  <summary><h3>B. Persiapan Sampel, Target Marker, dan Pemindaian Komponen Aus</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan kesalahan optik dari permukaan mengilap/hitam dan mengenali bagian yang telah aus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyiapkan komponen fisik sebelum dipindai agar data awan titik (point cloud) bersih dan utuh.</p>
  <h4>Poin bahasan</h4><p>Semprotan bedak tipis (scanning spray) untuk permukaan logam mengilap atau plastik bening/hitam; penempatan target marker untuk penggabungan beberapa sudut; pemotretan bagian patah atau aus sebelum rekonstruksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Noise optik; penyelarasan multi-sudut (registration); area referensi belum aus (unworn datum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan oli dan karat tebal sebelum pemindaian. Bila benda kerja patah menjadi dua bagian, rekatkan sementara secara presisi memakai perekat tipis pada bidang non-fungsional atau pindai terpisah lalu sejajarkan secara digital di CAD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi nilon yang kehilangan dua gigi tetap dapat direkonstruksi penuh dengan memindai gigi sebelahnya yang masih utuh lalu menerapkan pola sirkular simetris. Latihan: Sebutkan tiga langkah persiapan fisik sebelum memindai braket aluminium dipoles mengilap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrosesan gambar CT-scan medis DICOM. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data mentah untuk pembersihan mesh di Subbab 10C.</p>
  </details>
  <details>
  <summary><h3>C. Pembersihan Mesh, Penyelarasan Sistem Koordinat, dan Pemetaan Deviasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah jutaan titik pindai menjadi mesh tertutup yang sejajar dengan sumbu X-Y-Z teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan alur pembersihan awan titik, penutup lubang (hole filling), dan penyelarasan datum utama.</p>
  <h4>Poin bahasan</h4><p>Penghapusan titik liar (outliers); penggabungan irisan pindai (merging); penentuan bidang XY, sumbu Z, dan titik asal (origin) pada fitur fungsional asli yang masih bagus.</p>
  <h4>Definisi &amp; notasi</h4><p>Mesh segitiga (polygonal mesh); galat penyelarasan (RMS alignment error, $\text{mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sejajarkan model pada bidang datum fungsional (bukan orientasi acak meja pindai) sebelum memulai pemodelan ulang CAD agar simetri, lubang sejajar, dan tinggi total mudah diverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah dua sisi pemindaian digabung, galat RMS penyelarasan dijaga di bawah $0{,}03\text{ mm}$ sebelum diekspor ke perangkat lunak rekonstruksi CAD. Latihan: Jelaskan mengapa penentuan sumbu pusat poros yang tidak akurat akan merusak seluruh konsentrisitas roda gigi hasil cetak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Mathematical ICP (Iterative Closest Point) secara detail. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Langkah antara wajib menuju rekonstruksi parametrik Subbab 10D.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi CAD Parametrik versus Auto-Surfacing</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa tidak boleh langsung mencetak mesh pindai mentah untuk suku cadang mekanis presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih antara pemodelan ulang parametrik (feature-based CAD) dan auto-surfacing NURBS berdasarkan fungsi suku cadang.</p>
  <h4>Poin bahasan</h4><p>Mesh pindai merekam cacat gores, keausan, dan kebulatan tidak sempurna; rekonstruksi parametrik mengembalikan dimensi nominal bulat (mis. lubang $\varnothing 19{,}92\text{ mm}$ aus dikembalikan ke $\varnothing 20{,}00\text{ mm}$ sesuai desain pabrik).</p>
  <h4>Definisi &amp; notasi</h4><p>Rekonstruksi parametrik (fitur silinder, bidang, ekstrusi); deviasi CAD terhadap scan ($\Delta_{\text{fit}}$, $\text{mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan rekonstruksi parametrik untuk seluruh fitur sambungan mekanis (lubang bantalan, alur pasak, jarak antar-baut). Periksa peta warna deviasi (color map) antara model CAD baru dan mesh pindai untuk memastikan tidak ada fitur hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemindaian menunjukkan jarak antar-dua lubang baut sebesar $49{,}88\text{ mm}$; insinyur mengenali ini sebagai ukuran nominal metrik $50{,}00\text{ mm}$ sehingga model CAD dibangun eksak $50{,}00\text{ mm}$. Latihan: Tentukan fitur mana yang harus dikembalikan ke ukuran nominal eksak pada dudukan bantalan patah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelatihan antarmuka perangkat lunak reverse engineering tertentu. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke perbaikan desain dan validasi dimensi pada Bab 11.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi Profil Roda Gigi, Ulir, dan Fitur Katalog Standar</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan rumus standar teknik agar komponen kawin (mating parts) bekerja mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi modul, jumlah gigi, serta jenis ulir dari sampel aus lalu menggambarnya memakai standar eksak.</p>
  <h4>Poin bahasan</h4><p>Pengukuran diameter luar roda gigi untuk mencari modul metrik ($m = d_a / (z + 2)$ pada gigi standar); identifikasi pitch ulir dengan thread pitch gauge; verifikasi toleransi backlash agar tidak macet.</p>
  <h4>Definisi &amp; notasi</h4><p>Modul roda gigi ($m$, $\text{mm}$); jumlah gigi ($z$); diameter puncak ($d_a$, $\text{mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung estimasi modul $m \approx d_a / (z + 2)$, bulatkan ke nilai modul standar ISO (mis. $1{,}0; 1{,}25; 1{,}5; 2{,}0$), lalu gambar profil involute murni dari standar (bukan menjiplak profil aus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi lurus memiliki $z = 28$ gigi dan diameter puncak terukur $d_a = 59{,}8\text{ mm}$. Maka $m \approx 59{,}8 / 30 = 1{,}993 \to$ modul standar $m = 2{,}0\text{ mm}$. Latihan: Hitung modul standar untuk roda gigi $z = 20$ dengan diameter puncak terukur $32{,}9\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Roda gigi modifikasi profil (profile shift/addendum modification) memerlukan pengukuran jarak pusat dan ketebalan gigi khusus. Rujukan utama: Krznar et al. (2016); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat kelayakan operasional pada studi kasus mesin tua di Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Validasi Dimensi dan Re-desain Suku Cadang Mesin Tua</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana memanfaatkan kesempatan rekayasa balik untuk tidak sekadar menyalin komponen lama yang lemah, tetapi memperbaikinya agar cocok dicetak AM dan lebih awet.</p>
  <details>
  <summary><h3>A. Analisis Akar Masalah Kegagalan Sebelum Menyalin Desain Lama</h3></summary>
  <p><strong>Catatan:</strong> Mencegah menyalin cacat desain asli yang justru menyebabkan suku cadang tersebut patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu melakukan inspeksi visual singkat pola patah (lelah vs getas vs aus) dan memodifikasi zona kritis sebelum cetak ulang.</p>
  <h4>Poin bahasan</h4><p>Identifikasi garis konsentrasi tegangan pada sudut siku tajam $90^\circ$; penebalan rusuk lokal pada bagian yang retak; penghapusan fitur peninggalan cetakan injeksi/cor lama yang tidak diperlukan AM.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor konsentrasi tegangan ($K_t$); radius fillet penguat ($r_f$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menyalin sudut dalam tajam bila komponen lama patah tepat di titik tersebut. Tambah radius fillet minimal $r_f \ge 1{,}5\text{--}2{,}0\text{ mm}$ atau rusuk gusset sepanjang ruang rakit mengizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tuas pelepas mesin pengemasan lama patah dua kali di pangkal siku tanpa fillet. Saat direkonstruksi untuk cetak AM, ditambahkan gusset segitiga $3\text{ mm}$ dan fillet $2{,}5\text{ mm}$ sehingga umur pakai naik drastis tanpa mengganggu ruang gerak. Latihan: Sebutkan dua perbaikan geometri sederhana yang dapat dilakukan saat menyalin braket plastik yang retak di lubang baut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis metalografi laboratorium mikroskopis SEM. Rujukan utama: ISO/ASTM 52920 (2023); TU/e Philips Healthcare Study.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil reverse engineering Bab 10 dengan aturan mutu produksi.</p>
  </details>
  <details>
  <summary><h3>B. Penyesuaian Toleransi Cetak dan Pemeriksaan Fit pada Pasangan Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi perbedaan penyusutan dan kekasaran AM dibanding komponen asli cetakan/bubut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan nilai kompensasi lubang dan pasak agar suku cadang cetak ulang langsung cocok (drop-in fit).</p>
  <h4>Poin bahasan</h4><p>Fenomena lubang cetak AM cenderung sedikit lebih kecil ($0{,}1\text{--}0{,}3\text{ mm}$) akibat efek penyusutan/tali busur poligon; penggunaan uji cetak potongan kecil (test fit coupons) sebelum mencetak seluruh badan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompensasi ukuran fitur ($\Delta d_{\text{comp}}$); celah pasang (clearance fit vs transition fit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk suku cadang besar yang mahal waktu cetaknya, potong dan cetak terlebih dahulu hanya segmen antarmuka (mis. dudukan bantalan atau profil kunci poros) untuk memastikan fit presisi dalam 1-2 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji cincin dudukan bantalan $D = 32\text{ mm}$ berbiaya $\text{Rp25.000}$ mencegah kegagalan cetak ulang seluruh rumah pompa seharga $\text{Rp4.000.000}$. Latihan: Tentukan fitur antarmuka apa yang sebaiknya diuji potong terlebih dahulu pada tutup girboks tua.</p>
  <h4>Batas Cakupan</h4><p>Nilai kompensasi harus dikalibrasi per pasangan mesin-material. Rujukan utama: ISO/ASTM 52920 (2023); TU/e Philips Healthcare Study.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip verifikasi pra-rilis ISO/ASTM 52920 (2023).</p>
  </details>
  <details>
  <summary><h3>C. Pemindaian Deviasi Pasca-Cetak (Compare-to-CAD Inspection)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan suku cadang AM hasil produksi ulang memenuhi toleransi geometris sebelum dipasang ke mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca peta warna deviasi hasil pemindaian suku cadang cetak terhadap model CAD nominal.</p>
  <h4>Poin bahasan</h4><p>Zona hijau (masuk toleransi, mis. $\pm 0{,}2\text{ mm}$), merah (material berlebih), dan biru (material kurang/penyusutan); fokus evaluasi pada area fungsional datum.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi maksimum positif/negatif ($\delta_+ / \delta_-$); persentase area dalam toleransi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai sampel suku cadang pertama (First Article), sejajarkan dengan CAD datum, lalu periksa apakah seluruh zona fungsional berwarna hijau. Bila terdapat penyimpangan sistematis (mis. lengkungan $0{,}4\text{ mm}$), sesuaikan skala atau orientasi cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil peta warna pada penutup kipas menunjukkan sisi kanan menyusut $-0{,}35\text{ mm}$ (biru); pemberian faktor skala kompensasi $+0{,}3\%$ pada sumbu tersebut mengembalikan seluruh permukaan ke zona hijau $\pm 0{,}15\text{ mm}$. Latihan: Identifikasi area deviasi mana yang boleh ditoleransi vs yang wajib diperbaiki pada tuas mesin cetak ulang.</p>
  <h4>Batas Cakupan</h4><p>Pemindaian optik tidak mendeteksi porositas atau retak internal. Rujukan utama: ISO/ASTM 52920 (2023); TU/e Philips Healthcare Study.</p>
  <h4>Keterkaitan</h4><p>Menyambung proses inspeksi artikel pertama pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Uji Coba Terkontrol (Pilot Run) di Mesin Tua</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi risiko kerusakan berantai pada mesin produksi ketika suku cadang AM pertama kali dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun protokol uji jalan bertahap untuk suku cadang pengganti non-kritis dan semi-kritis.</p>
  <h4>Poin bahasan</h4><p>Uji putar manual tanpa beban; uji beban rendah selama $1\text{--}2$ jam sambil memantau suhu permukaan (termometer IR), bunyi, dan getaran; jadwal inspeksi visual berkala pasca-pemasangan (hari ke-1, minggu ke-1, bulan ke-1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jadwal pantau berkala (inspection interval); kriteria penghentian darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan langsung menjalankan lini pada kecepatan penuh $100\%$ dengan suku cadang pengganti baru. Naikkan beban bertahap ($25\% \to 50\% \to 100\%$) dan simpan dokumentasi foto kondisi awal untuk pembanding keausan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Roda gigi AM pengganti dipantau suhu puncaknya setiap 15 menit pada jam pertama; kestabilan suhu di $42^\circ\text{C}$ tanpa serbuk aus menandakan keselarasan gigi baik. Latihan: Susun daftar 4 pemeriksaan cepat pada inspeksi minggu pertama pemasangan tuas cetak 3D.</p>
  <h4>Batas Cakupan</h4><p>Komponen keselamatan bertekanan tinggi atau penahan beban angkat wajib melalui uji beban tersertifikasi terpisah. Rujukan utama: ISO/ASTM 52920 (2023); TU/e Philips Healthcare Study.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan suku cadang sebelum masuk ke status produksi on-demand Bab 12.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Persetujuan dan Katalogisasi Revisi Pengganti</h3></summary>
  <p><strong>Catatan:</strong> Mencatat perubahan desain agar teknisi perawatan masa depan mengetahui asal-usul dan batas pakai komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuat kartu identitas komponen pengganti AM lengkap di dalam sistem pemeliharaan pabrik (CMMS).</p>
  <h4>Poin bahasan</h4><p>Pencatatan kode part asli, tautan ke Digital Part Package AM, catatan modifikasi geometri, batas umur pakai terestimasi, serta perintah cetak ulang saat stok menipis.</p>
  <h4>Definisi &amp; notasi</h4><p>Computerized Maintenance Management System (CMMS); umur pakai terjadwal (scheduled replacement life).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan penanda `-AM` atau kode revisi khusus pada nomor part CMMS agar tidak tercampur dengan stok lama pabrikan asli dan memudahkan pelacakan riwayat kegagalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nomor part `PMP-402-OLD` yang sudah diskontinu diganti entri baru `PMP-402-AM-R1` dengan tautan langsung ke berkas cetak SLS tervalidasi dan catatan jadwal ganti tiap 12 bulan. Latihan: Sebutkan empat atribut data utama yang wajib dicatat di CMMS untuk suku cadang cetak 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi API perangkat lunak CMMS. Rujukan utama: ISO/ASTM 52920 (2023); TU/e Philips Healthcare Study.</p>
  <h4>Keterkaitan</h4><p>Menyambung manajemen inventaris digital Bab 9B dan analisis last-time buy Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Evaluasi Ekonomi Last-Time Buy dan Penggantian Safety Stock dengan AM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengadaptasi temuan studi rantai pasok suku cadang TU/e / Philips Healthcare untuk menghitung penghematan modal kerja ketika AM menggantikan stok pengaman akhir masa pakai.</p>
  <details>
  <summary><h3>A. Masalah Last-Time Buy (LTB) pada Akhir Siklus Hidup Mesin</h3></summary>
  <p><strong>Catatan:</strong> Memahami dilema mahal antara membeli terlalu banyak stok sisa (overstock/usang) versus kehabisan stok (stockout).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan risiko biaya finansial ketika pemasok mengumumkan penghentian produksi suku cadang.</p>
  <h4>Poin bahasan</h4><p>Kewajiban membeli stok sekali pesan untuk sisa masa layanan $5\text{--}10$ tahun; ketidakpastian permintaan memicu pembelian berlebih (safety stock besar) yang akhirnya dibuang sebagai barang usang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantitas pesan akhir ($Q_{\text{LTB}}$); ekspektasi permintaan sisa masa pakai ($\mu_D$); stok pengaman ($SS$); nilai buang akhir (disposal cost).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan total ekspektasi biaya LTB konvensional ($TC_{\text{LTB}} = C_{\text{beli}} + C_{\text{simpan}} + C_{\text{stockout}} + C_{\text{buang}}$) terhadap skenario hibrida (stok kecil konvensional + resupply AM bila stok menipis).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah rumah sakit harus memutuskan pembelian akhir 200 unit tutup plastik ($\mu_D = 120$, $SS = 80$) seharga $\text{Rp500.000/unit}$ ($\text{Rp100 juta}$ modal tertahan). Dengan opsi AM sebagai cadangan, pesanan LTB dapat dipangkas menjadi 110 unit. Latihan: Jelaskan dua jenis kerugian bila perusahaan memesan terlalu sedikit vs terlalu banyak saat pengumuman LTB.</p>
  <h4>Batas Cakupan</h4><p>Analisis matematis lanjutan distribusi permintaan Poisson dibahas secara konseptual sederhana. Rujukan utama: TU/e Philips Healthcare Study; NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep ill-structured costs NIST Bab 2E.</p>
  </details>
  <details>
  <summary><h3>B. Model Penggantian Safety Stock dengan AM On-Demand</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kemampuan cetak cepat AM untuk menghilangkan kewajiban menimbun stok penyangga bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung penghematan modal dan biaya simpan gudang saat safety stock digantikan oleh kemampuan cetak AM.</p>
  <h4>Poin bahasan</h4><p>Sesuai kesimpulan studi TU/e Philips Healthcare, AM sering kali belum mampu mengalahkan harga massal untuk permintaan dasar, namun sangat efektif menggantikan safety stock berisiko tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya simpan tahunan ($h_c$, $\%$ nilai stok/tahun); penghematan modal kerja ($\Delta WC$); selisih harga resupply AM ($c_{\text{AM}} - c_{\text{conv}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penghematan simpan tahunan $S_{\text{inv}} = SS_{\text{reduksi}} \cdot c_{\text{conv}} \cdot h_c$ ditambah pengurangan biaya buang barang usang. Bandingkan dengan ekspektasi biaya cetak ulang AM hanya pada skenario stok habis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengurangi safety stock 80 unit senilai $\text{Rp40 juta}$ (dengan $h_c = 25\%$/tahun) menghemat $\text{Rp10 juta/tahun}$ ditambah $\text{Rp40 juta}$ kas langsung bebas. Bila kemungkinan butuh cetak AM di akhir periode kecil ($15\%$), AM jauh lebih menguntungkan. Latihan: Hitung penghematan biaya simpan 5 tahun bila 150 SKU serupa menurunkan safety stock rata-rata $\text{Rp3 juta}$ per SKU pada $h_c = 20\%$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kualitas dan waktu cetak AM tervalidasi sehingga tidak menimbulkan waktu henti baru. Rujukan utama: TU/e Philips Healthcare Study; NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penetapan kebijakan stok ganda pada Subbab 12C.</p>
  </details>
  <details>
  <summary><h3>C. Kebijakan Hibrida Dual-Sourcing: Stok Fisik Tipis + AM</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan keamanan stok cepat untuk permintaan awal dengan fleksibilitas AM di ekor masa layanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan ambang pemesanan ulang (reorder point) untuk memicu kualifikasi dan pencetakan suku cadang AM.</p>
  <h4>Poin bahasan</h4><p>Stok fisik minimal cukup menutupi kebutuhan $1\text{--}2$ siklus waktu tunggu cetak AM; verifikasi berkala Digital Part Package sebelum stok menyentuh nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik pemicu cetak AM ($ROP_{\text{AM}}$); waktu tunggu pemenuhan AM ($LT_{\text{AM}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur $ROP_{\text{AM}} = \bar{d} \cdot LT_{\text{AM}} + z \sigma_d \sqrt{LT_{\text{AM}}}$ menggunakan lead time AM yang jauh lebih singkat dari pemasok konvensional sehingga stok penyangga menyusut drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemasok luar membutuhkan $LT = 12$ minggu sedangkan AM lokal $LT_{\text{AM}} = 1$ minggu. Dengan rata-rata permintaan $\bar{d} = 1$ unit/minggu, stok pemicu turun dari minimal 12 unit menjadi cukup 2 unit. Latihan: Hitung penurunan rasio modal stok antara lead time 16 minggu versus 2 minggu pada permintaan konstan 2 unit/minggu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya negosiasi kontrak jangka panjang dengan vendor cetak. Rujukan utama: TU/e Philips Healthcare Study; NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Mengakhiri bahasan suku cadang dan membuka bagian produk akhir (Bab 13).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas terhadap Penurunan Harga Mesin dan Material AM</h3></summary>
  <p><strong>Catatan:</strong> Menilai bagaimana tren penurunan biaya AM meningkatkan jumlah SKU yang berpindah ke on-demand.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi titik balik kelayakan suku cadang bila harga cetak AM turun $20\%\text{--}40\%$.</p>
  <h4>Poin bahasan</h4><p>Temuan NIST SP 1176 (2014) menunjukkan tren historis penurunan harga sistem AM; pengaruh penurunan biaya unit terhadap pemotongan tambahan jumlah $Q_{\text{LTB}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Harga cetak proyeksi ($c_{\text{AM}}(t)$); laju penurunan biaya tahunan ($g_c$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ulang tabel SKU kelas B dan C menggunakan skenario harga AM $-20\%$ dan $-35\%$ untuk memetakan gelombang digitalisasi suku cadang berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila harga cetak sebuah casing turun dari $\text{Rp1.200.000}$ ke $\text{Rp840.000}$ ($-30\%$), jumlah pesanan LTB awal yang sebelumnya 150 unit bisa dipangkas lagi menjadi 90 unit. Latihan: Jelaskan mengapa perubahan biaya serbuk berdampak lebih besar pada komponen besar dibanding komponen mikro.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi masa depan bersifat skenario perencanaan, bukan jaminan harga pasar. Rujukan utama: TU/e Philips Healthcare Study; NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung tren biaya pada Bab 4B.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kasus Bisnis Manajemen Suku Cadang AM</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh manfaat finansial dan risiko suku cadang digital ke dalam format keputusan eksekutif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun ringkasan ROI program digitalisasi suku cadang lintas puluhan SKU.</p>
  <h4>Poin bahasan</h4><p>Metrik gabungan: pengurangan modal inventaris, penurunan biaya simpan tahunan, pengurangan waktu tunggu darurat, dan biaya rekayasa balik (NRE) awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai modal kerja terbebaskan; rasio manfaat terhadap biaya NRE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan penghematan simpan tahunan dan nilai penghindaran downtime terukur, lalu bandingkan dengan total investasi pemindaian dan validasi artikel pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Digitalisasi 20 SKU kritis memakan NRE $\text{Rp120 juta}$ namun membebaskan modal gudang $\text{Rp300 juta}$ dan menghemat biaya simpan $\text{Rp60 juta/tahun}$ di luar perlindungan downtime. Latihan: Susun tiga indikator kinerja utama (KPI) untuk memantau keberhasilan program inventaris digital tahun pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pajak penghapusan buku persediaan usang. Rujukan utama: TU/e Philips Healthcare Study; NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menutup rumpun Spare Part (Bab 9-12) dan membuka rumpun Produk Akhir (Bab 13-15).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Prinsip Produk Akhir (End-Use Parts) dan Kualifikasi Situs ISO/ASTM 52920</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peralihan dari alat bantu internal ke produk akhir yang langsung dijual ke pelanggan dengan mengacu pada persyaratan kualifikasi situs dan proses ISO/ASTM 52920:2023.</p>
  <details>
  <summary><h3>A. Lingkup dan Tujuan ISO/ASTM 52920:2023 untuk Produksi Industri</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana standar global mengatur konsistensi mutu proses AM tanpa bergantung satu jenis teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan elemen utama kualifikasi situs produksi AM industri sesuai ISO/ASTM 52920:2023.</p>
  <h4>Poin bahasan</h4><p>Pendekatan berorientasi proses (process-oriented); pengendalian lingkungan ruang produksi (suhu, kelembapan, kebersihan, pencegahan kontaminasi silang serbuk/FOD); dokumentasi prosedur untuk suku cadang dan produksi seri.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO/ASTM 52920:2023; FOD (Foreign Object Debris); proses produksi terkualifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit kesenjangan (gap analysis) situs produksi terhadap persyaratan inti: (1) infrastruktur ruang & media kerja, (2) pengendalian bahan baku, (3) kualifikasi parameter mesin, dan (4) keterlacakan penuh catatan produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah biro jasa cetak yang ingin memasok komponen seri otomotif diwajibkan menyimpan log suhu/kelembapan ruang serbuk dan memisahkan alat pengayak untuk menghindari kontaminasi silang paduan. Latihan: Sebutkan tiga persyaratan lingkungan ruang cetak yang ditekankan ISO/ASTM 52920:2023.</p>
  <h4>Batas Cakupan</h4><p>ISO/ASTM 52920 tidak menggantikan standar sistem mutu sektor khusus seperti IATF 16949 atau AS9100. Rujukan utama: ISO/ASTM 52920 (2023); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan mutu bagi studi kasus medis (Bab 14) dan otomotif (Bab 15).</p>
  </details>
  <details>
  <summary><h3>B. Tahapan Kualifikasi Peralatan dan Proses: IQ, OQ, dan PQ</h3></summary>
  <p><strong>Catatan:</strong> Memahami alur pembuktian sistematis bahwa sebuah printer siap membuat produk akhir secara berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan tujuan pengujian pada tahap Installation Qualification (IQ), Operational Qualification (OQ), dan Performance Qualification (PQ).</p>
  <h4>Poin bahasan</h4><p>IQ memastikan mesin terpasang sesuai spesifikasi pabrikan; OQ memverifikasi kestabilan parameter operasional dan variasi dalam ruang bangun (mengacu prinsip ISO/ASTM/TS 52930 untuk PBF-LB); PQ membuktikan lini dapat menghasilkan produk spesifik secara berulang sesuai batas statistik.</p>
  <h4>Definisi &amp; notasi</h4><p>IQ, OQ, PQ; kemampuan proses ($C_p / C_{pk}$); artefak uji geometris (ISO/ASTM 52902).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan secara berurutan: IQ $\to$ OQ $\to$ PQ. Jangan melompat ke produksi seri pelanggan sebelum PQ menghasilkan konsistensi dimensi dan sifat mekanis pada minimal tiga siklus bangun terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tahap OQ, sembilan kupon tarik dan artefak tangga dicetak tersebar di tengah serta empat sudut pelat bangun untuk memastikan tidak ada penyimpangan daya laser antar-zona. Latihan: Tentukan apakah pengecekan level pelat dan sambungan gas argon termasuk IQ, OQ, atau PQ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formula statistik uji hipotesis penuh untuk penentuan ukuran sampel PQ dirgantara. Rujukan utama: ISO/ASTM 52920 (2023); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menopang validasi batch produksi akhir pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>C. Pengendalian Bahan Baku (Feedstock) dan Pencegahan Kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kestabilan sifat mekanis produk akhir melalui manajemen ketat lot serbuk, resin, dan filamen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang prosedur penyimpanan, pencampuran, daur ulang, dan penyaringan bahan baku AM.</p>
  <h4>Poin bahasan</h4><p>Pengendalian kelembapan filamen higroskopis (nilon/PC/PETG); penyaringan (sieving) serbuk logam dan batas jumlah siklus pakai ulang; pencatatan tanggal kedaluwarsa resin fotopolimer dan sertifikat analisis (CoA) pemasok.</p>
  <h4>Definisi &amp; notasi</h4><p>Certificate of Analysis (CoA); siklus daur ulang serbuk; rasio serbuk baru vs daur ulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nomor lot masuk, simpan dalam wadah kedap lembap terkendali, saring setiap selesai bangun, dan lakukan uji berkala sifat alir/kadar oksigen serbuk logam bila produk termasuk kelas kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filamen PA12-CF yang dibiarkan terbuka di ruang lembap $75\%$ RH selama seminggu menghasilkan permukaan bergelembung dan penurunan kekuatan tarik; pengeringan ulang dan penyimpanan dry-box mengembalikan mutu cetak. Latihan: Susun 4 aturan penyimpanan bahan baku resin atau serbuk logam pada situs produksi akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode karakterisasi laboratorium PSD (Particle Size Distribution) difraksi laser. Rujukan utama: ISO/ASTM 52920 (2023); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menyambung risiko cacat/yield pada Bab 2D.</p>
  </details>
  <details>
  <summary><h3>D. Rencana Kontrol Proses dan Pemantauan In-Situ</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi anomali selama proses cetak berlangsung sebelum membuang seluruh pelat produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan parameter kritis yang wajib dipantau secara otomatis maupun manual selama satu siklus bangun produk akhir.</p>
  <h4>Poin bahasan</h4><p>Log kadar oksigen ruang inert, suhu pelat bangun, pergerakan bilah recoater (kamera lapis), serta data sensor lelehan (melt-pool monitoring); aturan penghentian dan karantina batch bila ambang batas terlampaui.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik pantau kritis (Critical Process Parameter / CPP); tindakan korektif batch (non-conformance report).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan rentang batas alarm untuk setiap CPP (mis. kadar $\text{O}_2$ ruang PBF-LB/M dijaga di bawah ambang paduan). Arsipkan log sensor tersebut bersama nomor seri batch produk akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Foto kamera lapis menunjukkan goresan panjang akibat percikan serbuk mengeras pada lapis ke-412; sistem menandai posisi part terdampak untuk inspeksi X-ray CT tambahan atau pemisahan karantina. Latihan: Pilih tiga CPP paling krusial untuk dicatat dalam log produksi otomatis printer FDM atau PBF-LB/M.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan citra kecerdasan buatan real-time untuk koreksi parameter laser. Rujukan utama: ISO/ASTM 52920 (2023); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti audit mutu di Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kesiapan Produk Akhir (Production Readiness Review)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kesiapan desain, proses, pemasok, dan inspeksi sebelum menjual unit pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan tinjauan kesiapan produksi (PRR) lintas fungsi untuk produk akhir AM.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa PRR: desain terkunci (design freeze), proses terkualifikasi, instruksi kerja operator terbit, alat inspeksi terkalibrasi, rencana kemasan anti-rusak, serta perjanjian batas tanggung jawab dengan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Production Readiness Review (PRR); First Article Inspection (FAI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan persetujuan tertulis tiga pihak (Desain, Produksi/Mutu, dan Bisnis) pada akhir tahap PQ/FAI sebelum menandatangani jadwal pengiriman massal seri kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Produk akhir cover sensor lolos uji dimensi dan estetika pada sampel FAI, sehingga tim menandatangani PRR untuk rilis batch awal 150 unit. Latihan: Sebutkan tiga pertanyaan gerbang kritis yang wajib terjawab lulus pada rapat PRR.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pendaftaran merek dagang atau perizinan distribusi perdagangan umum. Rujukan utama: ISO/ASTM 52920 (2023); ISO/ASTM 52910 (2018).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kualifikasi dengan studi kasus nyata medis (Bab 14) dan otomotif (Bab 15).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Produk Akhir Medis Kustom dan Panduan FDA (2017)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji tantangan teknis, integritas data pencitraan pasien, pembersihan, sterilisasi, dan validasi untuk alat bantu medis kustom berdasarkan panduan FDA (2017).</p>
  <details>
  <summary><h3>A. Klasifikasi Alat Bantu Medis AM dan Pendekatan Berbasis Risiko</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana tingkat kontak tubuh dan beban menentukan kedalaman validasi regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan tingkat risiko regulasi antara model anatomi peraga, panduan bedah sekali pakai, ortotik eksternal, dan implan penahan beban.</p>
  <h4>Poin bahasan</h4><p>Pedoman FDA (2017) *Technical Considerations for Additive Manufactured Medical Devices*; perangkat sesuai anatomi pasien (patient-matched devices) vs ukuran standar; perbedaan kebutuhan uji untuk implan permanen dibanding instrumen luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Patient-Matched Device (PMD); biokompatibilitas (ISO 10993); manajemen risiko medis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pendekatan berbasis risiko: semakin lama durasi kontak tubuh dan semakin invasif fungsi alat, semakin ketat persyaratan validasi proses, pengujian mekanis beban terburuk (worst-case), serta dokumentasi keterlacakan pasien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panduan potong tulang bedah sekali pakai (surgical guide) menuntut akurasi anatomi, biokompatibilitas kontak singkat, dan validasi sterilisasi, tetapi tidak memerlukan uji kelelahan beban jutaan siklus seperti implan sendi pinggul. Latihan: Urutkan empat produk (ortosis kaki luar, model jantung pra-bedah, panduan bor gigi, implan pelat tengkorak) dari risiko terendah ke tertinggi.</p>
  <h4>Batas Cakupan</h4><p>Bab ini bersifat edukasi teknik dan bukan nasihat hukum regulasi atau pengganti pengajuan resmi ke otoritas kesehatan (FDA/Kemenkes/BPOM). Rujukan utama: FDA AM Medical Devices Guidance (2017); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung kerangka mutu ISO/ASTM 52920 dari Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Integritas Data Digital dari Pencitraan Pasien (DICOM) ke Berkas Cetak</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan kecocokan anatomi akibat kehilangan akurasi saat konversi berkas kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan potensi galat pada alur CT/MRI pasien $\to$ segmentasi $\to$ CAD PMD $\to$ mesh cetak dan langkah verifikasinya.</p>
  <h4>Poin bahasan</h4><p>Efek kualitas citra pasien (resolusi irisan, artefak logam, pergerakan jaringan lunak); risiko galat konversi berkas kurva anatomi kompleks (peringatan khusus panduan FDA 2017); privasi dan keamanan data identitas pasien.</p>
  <h4>Definisi &amp; notasi</h4><p>DICOM (Digital Imaging and Communications in Medicine); galat segmentasi; batas dimensi desain (design envelope).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan rentang dimensi aman maksimum dan minimum (design envelope) serta lakukan verifikasi otomatis integritas geometri setelah setiap konversi format berkas sebelum dikirim ke printer. Lindungi seluruh berkas anatomi yang memuat data pribadi pasien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perubahan ketebalan irisan CT dari $0{,}6\text{ mm}$ ke $2{,}5\text{ mm}$ menyebabkan detail tepi rahang kabur dan panduan bor gigi meleset; karena itu SOP menetapkan syarat irisan maksimum $\le 1{,}0\text{ mm}$. Latihan: Identifikasi dua titik paling rawan kesalahan manusia pada konversi citra CT menjadi model panduan bedah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pelatihan teknis perangkat lunak segmentasi medis khusus. Rujukan utama: FDA AM Medical Devices Guidance (2017); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menerapkan kewaspadaan digital thread dari Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Material Biokompatibel, Pembersihan, dan Residu Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi risiko sisa serbuk, monomer resin belum sembuh, dan bahan kimia pascaproses di dalam pori/kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi risiko residu proses AM pada alat medis dan langkah pembersihan tervalidasi.</p>
  <h4>Poin bahasan</h4><p>Risiko resin fotopolimer belum terpolimerisasi penuh (memerlukan pencucian dan post-curing sesuai spesifikasi pemasok); pembersihan serbuk sisa pada struktur berpori logam implan; validasi kebersihan residu pasca-penghalusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Post-curing UV/termal; uji sitotoksisitas dan residu pembersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan secara tepat pelarut pencuci, durasi, suhu, dan siklus pengeringan/curing; periksa rongga sempit agar tidak menjebak serbuk atau cairan yang berisiko terlepas di dalam tubuh pasien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Komponen cetak SLA yang tampak kering di luar masih dapat mengandung monomer bebas bila durasi UV post-curing kurang, sehingga dapat memicu iritasi jaringan; mengunci waktu cuci dan curing tervalidasi mencegah cacat ini. Latihan: Sebutkan tiga sumber potensi residu manufaktur yang wajib diperiksa sebelum sterilisasi alat medis cetak 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji laboratorium biokompatibilitas resmi ISO 10993. Rujukan utama: FDA AM Medical Devices Guidance (2017); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung persyaratan kebersihan rongga internal Bab 13D.</p>
  </details>
  <details>
  <summary><h3>D. Pertimbangan Sterilisasi dan Stabilitas Dimensi Pasca-Sterilisasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan metode sterilisasi (autoklaf uap, EtO, radiasi gamma) tidak merusak bentuk maupun kekuatan polimer/logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencocokkan kompatibilitas material cetak 3D medis terhadap metode sterilisasi standar rumah sakit.</p>
  <h4>Poin bahasan</h4><p>Suhu autoklaf uap ($121\text{--}134^\circ\text{C}$) dapat melengkungkan banyak polimer standar; alternatif suhu rendah (gas Ethylene Oxide / EtO atau plasma hidrogen peroksida) untuk polimer sensitif panas; uji perubahan dimensi dan kekuatan pasca-sterilisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sterilitas (SAL $10^{-6}$); stabilitas termal autoklaf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji banding dimensi dan sifat mekanis sebelum serta sesudah siklus sterilisasi sesuai jumlah penggunaan ulang (single-use vs reusable) yang tertera pada label produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panduan bor bedah berbahan resin bedah kelas suhu tinggi dirancang lulus siklus autoklaf uap $134^\circ\text{C}$ tanpa melengkung melewati batas toleransi kecocokan rahang pasien. Latihan: Jelaskan mengapa bahan PLA standar tidak boleh disterilkan dengan autoklaf uap.</p>
  <h4>Batas Cakupan</h4><p>Validasi mikrobiologi siklus sterilisasi penuh dilakukan oleh laboratorium terakreditasi. Rujukan utama: FDA AM Medical Devices Guidance (2017); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung persyaratan margin suhu material Bab 6A.</p>
  </details>
  <details>
  <summary><h3>E. Studi Kasus Ortosis Eksternal Kustom dan Evaluasi Nilai Pasien</h3></summary>
  <p><strong>Catatan:</strong> Menilai contoh penerapan praktis alat bantu luar (risiko rendah-menengah) yang memiliki dampak klinis dan ekonomi kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi keunggulan AM dibanding gips atau fabrikasi manual untuk ortosis/prostetik kustom.</p>
  <h4>Poin bahasan</h4><p>Pemindaian 3D tungkai pasien; desain ventilasi berlubang ringan (mengurangi keringat/iritasi kulit); waktu pengerjaan terpangkas dan konsistensi digital mudah dicetak ulang saat pasien tumbuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Ventilated custom orthosis; siklus pesan ulang (digital re-print).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu kerja klinisi, kenyamanan berat alat (reduksi massa), serta total biaya pembuatan ortosis manual gips terhadap alur pemindaian 3D + cetak SLS/MJF PA12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelindung tangan ortotik kustom bermassa ringan dengan pola kisi terbuka meningkatkan kepatuhan pemakaian pasien sekaligus memangkas jam kerja manual terapis dibanding pencetakan termoplastik tangan. Latihan: Susun 4 kriteria penerimaan akhir sebelum sebuah ortosis eksternal kustom diserahkan ke pasien.</p>
  <h4>Batas Cakupan</h4><p>Alat bantu tetap harus dievaluasi kesesuaiannya oleh tenaga medis/ortotis berwenang. Rujukan utama: FDA AM Medical Devices Guidance (2017); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus medis dan beralih ke otomotif seri kecil pada Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Komponen Otomotif Kustom dan Seri Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan AM untuk komponen otomotif performa tinggi, mobil edisi terbatas, dan restorasi kendaraan klasik.</p>
  <details>
  <summary><h3>A. Peta Aplikasi Otomotif: Prototipe, Restorasi, dan Produksi Seri Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan segmen otomotif di mana AM menghasilkan nilai kompetitif tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan peluang AM pada produksi massal (umumnya hanya tooling) versus seri terbatas, motorsport, dan suku cadang klasik.</p>
  <h4>Poin bahasan</h4><p>Kendaraan edisi khusus ($N = 10\text{--}500$ unit); komponen balap (intake, ducting rem, braket ringan); restorasi komponen trim/emblem/rumah lampu mobil klasik yang cetakannya sudah musnah.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume seri terbatas ($N_{\text{lim}}$); pengurangan massa tak terpegas (unsprung mass).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring komponen otomotif berdasarkan tiga pemicu: (1) tidak ada cetakan tersedia (restorasi), (2) volume terlalu kecil untuk amortisasi mold injeksi, atau (3) geometri saluran fluida/ringan mendongkrak performa balap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saluran pendingin rem serat karbon atau PA12-CF untuk 50 unit mobil balap jauh lebih cepat dan murah dibuat dengan AM dibanding membuat cetakan lay-up aluminium mahal. Latihan: Identifikasi dua komponen mobil klasik yang sangat cocok diproduksi ulang dengan AM dan satu komponen yang tidak cocok.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup produksi massal ribuan unit/hari pada bodi baja stamping. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis volume break-even Bab 3A.</p>
  </details>
  <details>
  <summary><h3>B. Ketahanan Lingkungan Otomotif: Suhu Ruang Mesin, Getaran, dan UV</h3></summary>
  <p><strong>Catatan:</strong> Memilih material dan pengujian ketahanan terhadap kondisi kerja keras kendaraan bermotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan syarat lingkungan dasar untuk komponen eksterior, interior kabin, dan ruang mesin.</p>
  <h4>Poin bahasan</h4><p>Suhu kabin parkir terik ($\sim 80\text{--}90^\circ\text{C}$); suhu ruang mesin dekat manifold ($>120^\circ\text{C}$); paparan sinar UV, oli, bahan bakar, dan getaran jalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketahanan UV eksterior; siklus kejut termal (thermal shock); ketahanan getaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan zona pemasangan: gunakan ASA/PA12 terlapis UV untuk eksterior, ABS/PA12 untuk interior tahan panas, dan PA-CF/PEEK/aluminium PBF-LB/M untuk ruang mesin suhu tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klip konsol dasbor yang dicetak PLA melengkung pada hari pertama parkir di bawah matahari terik; menggantinya ke ASA atau MJF PA12 menjaga bentuk tetap stabil di atas $85^\circ\text{C}$. Latihan: Pilih material cetak 3D yang aman untuk rumah saringan udara dekat blok mesin ($105^\circ\text{C}$, paparan kabut oli).</p>
  <h4>Batas Cakupan</h4><p>Pengujian homologasi jalan raya resmi mengikuti standar otomotif nasional/regional. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel ketahanan kimia dan termal Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Finishing Estetika untuk Komponen Konsumen (Class-A Surface)</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani celah antara tekstur berbutir cetak 3D dengan ekspektasi kualitas visual pembeli mobil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih teknik pascaproses permukaan untuk mencapai tampilan akhir setara cetak injeksi.</p>
  <h4>Poin bahasan</h4><p>Vapor smoothing untuk polimer SLS/MJF (menutup pori mikro dan membuat permukaan halus tahan kotor); pengamplasan, primer filler, dan pengecatan otomotif; pelapisan hidro-dipping atau tekstur kulit.</p>
  <h4>Definisi &amp; notasi</h4><p>Vapor smoothing; kekasaran permukaan ($R_a$); biaya finishing per unit ($C_{\text{fin}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan selalu biaya dan waktu finishing estetika ke kalkulasi biaya unit akhir karena untuk komponen trim interior, proses pengecatan dan pengamplasan sering kali memakan $40\%\text{--}60\%$ dari harga jual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Emblem krom dan bezel lampu restorasi klasik dicetak SLA halus lalu diamplas dan dilapisi chrome spray untuk menyamai kilau suku cadang asli pabrik. Latihan: Bandingkan trade-off antara vapor smoothing otomatis batch versus pengamplasan manual untuk 200 buah cover spion.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formula kimia pelarut vapor smoothing milik vendor mesin. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung model biaya pascaproses Bab 2D.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus Bracket Kustom & Intake Udara Seri Kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hitungan perbandingan biaya lengkap untuk produksi 120 unit komponen otomotif custom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung keputusan pemilihan AM versus cetak injeksi untuk komponen performa seri terbatas $N = 120$ unit.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dua opsi untuk pipa intake udara bermotif kompleks: cetakan injeksi/blow molding ($\text{Rp180 juta}$ tooling + $\text{Rp150.000/unit}$) versus cetak MJF/SLS ($\text{Rp5 juta}$ setup + $\text{Rp950.000/unit}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya batch ($TC$); titik impas ($N_{BE}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $TC_{\text{IM}}(120) = 180 + 120(0{,}15) = \text{Rp198 juta}$ dibandingkan $TC_{\text{AM}}(120) = 5 + 120(0{,}95) = \text{Rp119 juta}$ ($N_{BE} \approx 219$ unit). Pada $N = 120$, AM menghemat $\text{Rp79 juta}$ ($39{,}9\%$) dan siap dijual 10 minggu lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila pelanggan kemudian memesan seri lanjutan hingga total 400 unit stabil tanpa perubahan desain, tim beralih ke pembuatan cetakan injeksi dengan memanfaatkan data penjualan batch awal AM. Latihan: Hitung penghematan AM pada contoh di atas bila volume pesanan awal hanya $N = 60$ unit.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan uji kebocoran dan aliran udara kedua proses setara. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan penuh strategi bridge manufacturing Bab 3D.</p>
  </details>
  <details>
  <summary><h3>E. Manajemen Garansi, Suku Cadang Purnajual, dan Kepatuhan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tanggung jawab hukum saat memasarkan komponen otomotif produksi AM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali komponen keselamatan kritis yang memerlukan pengujian ketat dan dokumentasi keterlacakan batch.</p>
  <h4>Poin bahasan</h4><p>Perbedaan tanggung jawab komponen aksesori/kosmetik dibanding komponen sistem rem, kemudi, dan suspensi; penyimpanan arsip nomor batch produksi selama bertahun-tahun; dukungan ketersediaan suku cadang purnajual berbasis inventaris digital.</p>
  <h4>Definisi &amp; notasi</h4><p>Safety-critical part; retensi arsip batch (record retention period).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan merilis komponen struktural penahan beban jalan raya tanpa uji bangku beban statis-siklik independen dan catatan keterlacakan material lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setiap braket lampu tambahan custom diberi kode batch ter-emboss agar bila ditemukan cacat material pada satu lot serbuk, penarikan kembali (recall) cukup dilakukan spesifik pada lot tersebut. Latihan: Sebutkan dua perbedaan perlakuan mutu antara menjual trim interior AM dan menjual kaliper rem AM.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti konsultasi hukum tanggung jawab produk (product liability). Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung manajemen risiko rantai pasok di Bab 16 dan Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Integrasi Rantai Pasok, Lisensi Digital, dan Perlindungan Kekayaan Intelektual</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model bisnis distribusi berkas digital, perlindungan hak cipta CAD, dan kontrak SLA dengan biro jasa cetak eksternal.</p>
  <details>
  <summary><h3>A. Model Distribusi Digital: Menjual File versus Menjual Part Jadi</h3></summary>
  <p><strong>Catatan:</strong> Memahami opsi monetisasi baru ketika pelanggan dapat mencetak suku cadang di lokasi mereka sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengevaluasi keunggulan dan risiko bisnis menjual lisensi cetak sekali pakai dibandingkan mengirim barang fisik.</p>
  <h4>Poin bahasan</h4><p>Risiko kebocoran file STL/3MF tak terbatas; kontrol mutu ketika pihak ketiga yang mengoperasikan mesin; peran platform distribusi terenkripsi dengan kuota jumlah cetak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pay-per-print licensing; Digital Rights Management (DRM) AM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk komponen bermutu kritis, pertahankan kendali produksi di hub tersertifikasi atau mitra berlisensi yang lulus audit ISO/ASTM 52920. Gunakan penjualan lisensi digital hanya jika mekanisme kontrol jumlah cetak dan verifikasi mutu jelas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrikan mesin kemasan memberikan token cetak tunggal terenkripsi kepada mitra lokalnya agar pelanggan dapat mencetak satu tutup konveyor pengganti dalam sehari tanpa memiliki file CAD terbuka. Latihan: Bandingkan satu keuntungan dan satu risiko model penjualan file digital dibanding pengiriman barang fisik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi kriptografi DRM perangkat lunak. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan hub terpusat vs terdistribusi Bab 9C.</p>
  </details>
  <details>
  <summary><h3>B. Perlindungan Kekayaan Intelektual (IP) pada Rekayasa Balik</h3></summary>
  <p><strong>Catatan:</strong> Menghindari pelanggaran hak paten, hak cipta, dan merek dagang saat memproduksi suku cadang pengganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kapan suku cadang mesin tua aman direkonstruksi secara legal dari kapan memerlukan izin pemegang merek.</p>
  <h4>Poin bahasan</h4><p>Periksa status paten aktif (umumnya berlaku terbatas waktu) vs komponen sudah domain publik; larangan menyalin logo/merek dagang OEM (trademark); perlindungan rahasia dagang dalam kontrak dengan vendor cetak.</p>
  <h4>Definisi &amp; notasi</h4><p>Non-Disclosure Agreement (NDA); kebebasan beroperasi (freedom to operate).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajibkan penandatanganan NDA sebelum mengunggah berkas desain produk akhir ke vendor cetak luar. Pada proyek reverse engineering suku cadang pihak ketiga, verifikasi status kepemilikan dan jangan pernah mencetak ulang logo pabrikan asli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bengkel mencetak tuas pengganti generik untuk mesin pabrik berusia 25 tahun tanpa logo OEM sebagai perbaikan internal, namun meninjau aspek hukum terlebih dulu bila hendak menjualnya secara komersial. Latihan: Sebutkan dua langkah perlindungan IP praktis sebelum mengirim file produk baru ke service bureau.</p>
  <h4>Batas Cakupan</h4><p>Uraian bersifat kesadaran teknik bisnis dan bukan nasihat hukum paten resmi. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung proses reverse engineering Bab 10.</p>
  </details>
  <details>
  <summary><h3>C. Seleksi dan Audit Vendor Biro Jasa Cetak (Service Bureau)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapabilitas teknis, konsistensi mutu, dan ketepatan waktu mitra produksi AM eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun kriteria penilaian objektif (vendor scorecard) untuk memilih mitra cetak AM.</p>
  <h4>Poin bahasan</h4><p>Ketersediaan sertifikasi mutu (ISO 9001, ISO/ASTM 52920, ISO 13485); transparansi laporan material dan yield; kejelasan kapasitas mesin, keamanan data, dan peralatan inspeksi internal (CMM/CT).</p>
  <h4>Definisi &amp; notasi</h4><p>Service Level Agreement (SLA); On-Time In-Full (OTIF, $\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji vendor baru dengan pesanan sampel kecil berisiko rendah (benchmark test artifact + 1 komponen nyata) untuk memverifikasi ketepatan dimensi, kebersihan permukaan, dan kecepatan pengiriman sebelum memberi kontrak seri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vendor A menawarkan harga $10\%$ lebih murah tetapi tidak memiliki prosedur penyaringan serbuk terdokumentasi dan tidak mau menandatangani NDA; vendor B dipilih karena transparan terhadap log lot material dan konsisten OTIF $96\%$. Latihan: Beri bobot persentase pada lima kriteria seleksi vendor cetak untuk proyek produk akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup manajemen lelang pengadaan korporat. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menunjang keputusan in-house vs outsource pada Bab 4D.</p>
  </details>
  <details>
  <summary><h3>D. Kontrak Spesifikasi Teknis dan Klausul Penolakan (Acceptance Criteria)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perselisihan dengan vendor mengenai perbedaan tekstur, toleransi, atau bekas support.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyertakan syarat penerimaan teknis eksplisit dalam setiap Purchase Order (PO) pekerjaan AM.</p>
  <h4>Poin bahasan</h4><p>Penetapan standar toleransi (mis. ISO 2768-m atau batas gambar GD&T spesifik); larangan mengubah orientasi cetak/material tanpa izin tertulis; syarat laporan uji kupon saksi atau foto inspeksi sebelum kirim.</p>
  <h4>Definisi &amp; notasi</h4><p>Acceptance Criteria; Deviation Permit / Concession.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan hanya mengirim file STL kosong. Selalu lampirkan gambar teknik PDF berdimensi kritis, lembar persyaratan material/orientasi, dan aturan pengepakan tahan bentur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PO mencantumkan larangan mengirim komponen dengan sisa support di lubang saluran dan mewajibkan sertifikat lot bahan baku dilampirkan pada pengiriman. Latihan: Sebutkan empat dokumen atau aturan yang wajib dilampirkan pada setiap PO cetak logam eksternal.</p>
  <h4>Batas Cakupan</h4><p>Klausul hukum komersial final ditinjau oleh tim legal perusahaan. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung protokol mutu Bab 13 dan Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Ketahanan Rantai Pasok dan Dual-Sourcing Global</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan AM untuk meredam gangguan logistik dan keterlambatan kapal atau pemasok tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang rencana darurat (contingency plan) berbasis pemasok AM cadangan untuk SKU kritis.</p>
  <h4>Poin bahasan</h4><p>Bahaya pemasok tunggal (single-source supplier); menjaga satu mitra cetak lokal terkualifikasi sebagai pemasok cadangan darurat saat jalur impor terhambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko gangguan pasokan; waktu pemulihan (time-to-recover, minggu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi 10 komponen paling kritis di pabrik, siapkan Digital Part Package yang teruji pada satu vendor lokal cadangan minimal satu kali setahun agar jalur darurat selalu siap aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat keterlambatan pengiriman laut 8 minggu menghentikan lini pengisian, vendor AM lokal yang sudah lulus uji sampel tahun lalu mampu mencetak pengganti darurat dalam 3 hari. Latihan: Rancang skenario singkat uji tahunan kesiapan vendor cadangan AM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi makroekonomi gangguan pelabuhan global. Rujukan utama: NIST SP 1176 (2014); ISO/ASTM 52920 (2023).</p>
  <h4>Keterkaitan</h4><p>Menyambung bahasan manajemen risiko mutu pada Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Manajemen Risiko Mutu, Keterlacakan Batch, dan Analisis ROI Total</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pengendalian risiko teknis (PFMEA AM), sistem keterlacakan lot, dan evaluasi finansial menyeluruh (ROI, NPV, dan payback) untuk portofolio proyek AM.</p>
  <details>
  <summary><h3>A. Identifikasi Risiko Khusus AM dengan PFMEA</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kegagalan produk akhir melalui analisis mode kegagalan khusus proses cetak lapis-demi-lapis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun tiga hingga lima baris PFMEA spesifik proses AM beserta tindakan pencegahannya.</p>
  <h4>Poin bahasan</h4><p>Mode kegagalan khas AM: kontaminasi serbuk/kelembapan filamen, kurang fusi antar-lapis (delamination/lack of fusion), sisa serbuk terperangkap di rongga, distorsi pelepasan pelat, dan kekeliruan revisi berkas digital.</p>
  <h4>Definisi &amp; notasi</h4><p>PFMEA (Process Failure Mode and Effects Analysis); Risk Priority Number ($RPN = S \times O \times D$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai Severity ($S$), Occurrence ($O$), dan Detection ($D$) pada skala 1-10. Fokuskan perbaikan otomatis (kontrol deteksi sensor/in-situ atau poka-yoke) pada setiap baris dengan nilai $RPN$ tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Risiko tertinggalnya sisa serbuk di dalam saluran ($S=8, O=4, D=6 \to RPN=192$) diturunkan drastis dengan mewajibkan penimbangan massa bersih $+$ pemeriksaan endoskopi sehingga deteksi membaik ($D=2 \to RPN=64$). Latihan: Hitung $RPN$ awal dan usulkan tindakan mitigasi untuk risiko salah memilih revisi file STL.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen FMEA penuh standar AIAG-VDA. Rujukan utama: ISO/ASTM 52920 (2023); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Menyambung protokol CPP dan pengendalian lot Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Keterlacakan End-to-End dari Lot Bahan hingga Nomor Seri Produk</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perusahaan dapat melacak akar masalah secara presisi bila terjadi keluhan pelanggan di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang diagram alur keterlacakan data (traceability chain) satu produk akhir AM.</p>
  <h4>Poin bahasan</h4><p>Kaitan lima simpul data: lot bahan baku $\to$ ID mesin & versi firmware $\to$ file build/orientasi $\to$ log perlakuan panas/finishing $\to$ laporan inspeksi & nomor seri unit jadi.</p>
  <h4>Definisi &amp; notasi</h4><p>Traceability chain; nomor ID job cetak (build job ID); penandaan serial permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berikan satu kode unik untuk setiap job cetak (mis. `AM2026-12-001`) dan simpan tautannya di lembar kerja digital bersama hasil uji kupon saksi dan daftar unit pelanggan penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat satu braket retak di lapangan, penelusuran kode serial menunjukkan ia berasal dari `AM2026-08-014` di mana catatan suhu ruang cetak mengalami anomali sesaat, sehingga investigasi fokus hanya pada 12 unit di batch tersebut. Latihan: Sebutkan tiga keuntungan bisnis memiliki sistem keterlacakan batch yang rapi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain skema tabel SQL sistem MES pabrik. Rujukan utama: ISO/ASTM 52920 (2023); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Memenuhi tuntutan ISO/ASTM 52920 (2023).</p>
  </details>
  <details>
  <summary><h3>C. Manajemen Perubahan Rekayasa (Change Control) untuk Proses AM</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan perubahan kecil (merek filamen, versi slicer, pembaruan firmware) agar tidak merusak mutu tanpa disadari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan kapan sebuah perubahan proses AM menuntut kualifikasi ulang parsial atau penuh.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi perubahan minor (penggantian nozel identik) versus mayor (ganti pemasok serbuk, ubah ketebalan lapis, ganti orientasi, pindah lokasi mesin).</p>
  <h4>Definisi &amp; notasi</h4><p>Engineering Change Notice (ECN); re-kualifikasi proses.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengizinkan operator mengubah parameter slicer atau merek bahan secara sepihak pada produk akhir yang sudah terkualifikasi. Wajibkan uji banding kupon tarik dan dimensi sebelum ECN mayor diberlakukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggantian pemasok resin SLA untuk produk medis otomatis memicu ECN mayor dan uji ulang curing/biokompatibilitas sebelum dipakai produksi. Latihan: Klasifikasikan empat perubahan berikut ke minor atau mayor: ganti warna filamen casing, perbarui versi slicer, pindah printer ke ruangan ber-AC baru, ganti bilah karet recoater baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alur persetujuan manajemen mutu korporat multi-negara. Rujukan utama: ISO/ASTM 52920 (2023); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan konfigurasi Digital Part Package Bab 9B.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan ROI Portofolio Gabungan (Jig + Spare Part + Produk Akhir)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kasus bisnis finansial lengkap yang menyatukan penghematan modal kerja, biaya langsung, dan investasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung Return on Investment (ROI) dan periode balik modal (payback period) untuk program adopsi AM tahunan.</p>
  <h4>Poin bahasan</h4><p>Penggabungan manfaat dari tiga kategori: penghematan tooling eksternal, penghindaran downtime suku cadang + pelepasan modal gudang, dan margin penjualan produk akhir kustom.</p>
  <h4>Definisi &amp; notasi</h4><p>Total Investasi ($I_0$, termasuk mesin, pelatihan, instalasi, fasilitas); Manfaat Bersih Tahunan ($B_{\text{net}}$); $ROI = \frac{B_{\text{net}} - I_0}{I_0} \times 100\%$; Payback Period ($PP = I_0 / B_{\text{net}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus kas tahunan konservatif dengan memperhitungkan biaya operasional berjalan (bahan, listrik, maintenance, tenaga kerja, dan scrap/rework). Laporkan juga skenario pesimis apabila utilisasi mesin hanya mencapai $40\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Investasi awal sel cetak industri sebesar $I_0 = \text{Rp500 juta}$ menghasilkan penghematan tooling $\text{Rp280 juta}$, pengurangan biaya suku cadang/gudang $\text{Rp150 juta}$, dan margin produk custom $\text{Rp170 juta}$ ($B_{\text{net}} = \text{Rp600 juta/tahun}$ setelah biaya operasi). Maka $PP = 500/600 = 0{,}83\text{ tahun}$ ($\sim 10\text{ bulan}$) dan $ROI$ tahun pertama $= (600-500)/500 = 20\%$. Latihan: Hitung $PP$ dan $ROI$ tahun pertama jika investasi $I_0 = \text{Rp600 juta}$ dengan manfaat bersih $\text{Rp450 juta/tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis sederhana belum menyertakan diskon pajak penghasilan atau inflasi multi-tahun. Rujukan utama: ISO/ASTM 52920 (2023); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh analisis biaya dari Bab 1 sampai Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi NPV Sederhana dan Nilai Risiko Terhindar</h3></summary>
  <p><strong>Catatan:</strong> Menimbang proyek AM jangka menengah (3-5 tahun) dengan memperhitungkan nilai waktu uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung Net Present Value (NPV) sederhana selama 3 tahun untuk membandingkan opsi beli mesin versus sewa/outsource.</p>
  <h4>Poin bahasan</h4><p>Rumus $NPV = -I_0 + \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t}$; pemilihan tingkat diskonto perusahaan ($r$); uji skenario sensitivitas terhadap arus kas turun $25\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus kas bersih tahun ke-$t$ ($CF_t$); tingkat diskonto ($r$); Net Present Value ($NPV$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan durasi umur ekonomis mesin konservatif $3\text{--}5$ tahun agar keputusan pembelian aman terhadap cepatnya perkembangan teknologi AM baru. Proyek diterima bila $NPV &gt; 0$ pada skenario dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $I_0 = \text{Rp400 juta}$, $CF_t = \text{Rp200 juta/tahun}$ selama 3 tahun, dan $r = 10\%$: faktor nilai sekarang adalah $(1/1{,}1 + 1/1{,}21 + 1/1{,}331) = 2{,}4869$, sehingga $NPV = -400 + 200(2{,}4869) = +\text{Rp97{,}4 juta}$ (layak). Latihan: Hitung $NPV$ jika arus kas tahunan turun menjadi $\text{Rp150 juta/tahun}$ pada tingkat diskonto $10\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup struktur pembiayaan utang-ekuitas kompleks. Rujukan utama: ISO/ASTM 52920 (2023); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Melengkapi indikator payback period pada Subbab 17D.</p>
  </details>
  <details>
  <summary><h3>F. Pelaporan Kinerja Berkelanjutan dan KPI Pusat AM</h3></summary>
  <p><strong>Catatan:</strong> Menentukan indikator operasional bulanan agar mesin cetak terus memberi nilai ekonomi tinggi setelah pembelian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun dashboard KPI 5 metrik utama bagi pengelola laboratorium/lini AM internal.</p>
  <h4>Poin bahasan</h4><p>Lima KPI inti: utilisasi mesin ($U\%$), first-pass yield ($Y\%$), rata-rata lead time penyelesaian job, rasio penghematan biaya terhadap opsi konvensional, dan jumlah jam kerja operator per build.</p>
  <h4>Definisi &amp; notasi</h4><p>First-Pass Yield ($FPY$, $\%$); utilisasi mesin ($U$, $\%$); OTIF internal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau kelima KPI setiap akhir bulan. Bila $U$ terus berada di bawah $30\%$, perluas sosialisasi kasus penggunaan ke divisi perawatan dan QC. Bila $FPY$ turun di bawah $85\%$, hentikan job baru dan lakukan audit pemeliharaan/kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah dashboard melacak bahwa 40% kegagalan cetak berasal dari satu printer lama yang jarang dikalibrasi, penjadwalan pemeliharaan preventif menaikkan $FPY$ dari $78\%$ ke $92\%$ dalam dua bulan. Latihan: Tetapkan target angka realistis untuk keempat KPI utama pada 6 bulan pertama operasi printer internal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada KPI operasional internal unit AM. Rujukan utama: ISO/ASTM 52920 (2023); IJIEC Cost Models Review (2016).</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi manajemen risiko sebelum menyusun peta jalan implementasi akhir di Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peta Jalan Adopsi Bertahap dari Tooling ke Produk Akhir Terkualifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan urutan implementasi realistis bagi industri selama 18-24 bulan agar adopsi AM berjalan aman, terukur, dan menghasilkan ROI positif sejak fase awal.</p>
  <details>
  <summary><h3>A. Fase 1 (Bulan 1-6): Quick Wins melalui Jig, Fixture, dan Prototipe Fungsional</h3></summary>
  <p><strong>Catatan:</strong> Membangun kompetensi tim dan memanen penghematan cepat dengan risiko bisnis paling rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang rencana kerja enam bulan pertama dengan sasaran kemenangan cepat (quick wins) yang terukur.</p>
  <h4>Poin bahasan</h4><p>Identifikasi 10-15 alat bantu pabrik paling merepotkan/lama dipesan keluar; pelatihan CAD dasar & pengoperasian mesin; pendokumentasian penghematan biaya dan lead time nyata untuk membangun dukungan manajemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase Pilot Tooling; target bukti ROI fase awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan langsung membeli mesin logam berbiaya miliaran pada Fase 1. Mulai dengan 1-2 printer polimer/komposit industri atau kemitraan biro jasa lokal sambil mencatat seluruh jam kerja, yield, dan penghematan aktual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bengkel perakitan menargetkan 10 fixture pada 6 bulan pertama dan mencapai penghematan $\text{Rp80 juta}$ serta waktu revisi turun dari 3 minggu ke 2 hari, menjadi bukti kuat untuk pendanaan Fase 2. Latihan: Pilih 3 kandidat quick win tooling paling menjanjikan di lingkungan pabrik Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengadaan gedung khusus atau instalasi gas inert industri. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh pelajaran Bab 5-8.</p>
  </details>
  <details>
  <summary><h3>B. Fase 2 (Bulan 7-12): Ekspansi ke Suku Cadang dan Gudang Digital</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kematangan tim untuk melindungi mesin produksi dari downtime suku cadang langka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun rencana pilot inventaris digital 15-25 SKU lambat bergerak (C-Z) dan prosedur rekayasa balik standar.</p>
  <h4>Poin bahasan</h4><p>Penyaringan inventaris ABC-XYZ di ERP; pengadaan atau penyewaan jasa pemindaian 3D; pembentukan Digital Part Package pertama dan perjanjian SLA dengan vendor logam cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase Inventaris Digital; target reduksi safety stock dan lead time darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih minimal 5 SKU kritis yang sudah terbukti lama waktu tunggunya, jalankan alur reverse engineering + uji coba terbatas (Bab 10-11), lalu kunci statusnya di CMMS.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada akhir bulan ke-12, 20 SKU mesin tua telah terdigitalisasi dan satu kali kejadian patah mendadak terselesaikan dalam 24 jam tanpa menghentikan produksi sepekan. Latihan: Sebutkan tiga prasyarat tim yang harus tercapai di Fase 1 sebelum masuk Fase 2.</p>
  <h4>Batas Cakupan</h4><p>Belum menargetkan komponen bertekanan ekstrem atau bersertifikasi dirgantara. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh pelajaran Bab 9-12.</p>
  </details>
  <details>
  <summary><h3>C. Fase 3 (Bulan 13-24): Kualifikasi Produk Akhir dan Integrasi Mutu</h3></summary>
  <p><strong>Catatan:</strong> Melompat secara terkendali ke pembuatan komponen yang langsung dijual ke pelanggan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang langkah persiapan kualifikasi situs/pemasok sesuai ISO/ASTM 52920 sebelum rilis produk akhir seri kecil.</p>
  <h4>Poin bahasan</h4><p>Penguncian standar mutu dan keterlacakan batch (Bab 13 & 17); uji IQ/OQ/PQ dan FAI; pengajuan persetujuan regulasi/pelanggan bila masuk sektor medis atau otomotif kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase Kualifikasi Produk Akhir; Production Readiness Review (PRR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan strategi bridge manufacturing (Bab 3D) untuk meluncurkan produk seri terbatas terlebih dahulu sambil mengumpulkan umpan balik pelanggan dan menyempurnakan biaya unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Produsen mesin khusus berhasil mengintegrasikan 1 manifold distribusi cetak logam seri kecil terkualifikasi pada lini produk andalannya setelah melewati uji PQ 3 batch berturut-turut. Latihan: Tentukan tiga dokumen mutu utama yang wajib tersedia sebelum menjual produk akhir pertama.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi spesifik negara/sektor memerlukan konsultan akreditasi resmi. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh pelajaran Bab 13-15.</p>
  </details>
  <details>
  <summary><h3>D. Pengembangan Kompetensi Tim Lintas Fungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi hambatan manusia karena teknologi AM jarang gagal akibat mesin, melainkan kurangnya literasi desain dan mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan kebutuhan pelatihan spesifik untuk peran desainer, operator produksi, teknisi perawatan, dan tim pembelian.</p>
  <h4>Poin bahasan</h4><p>Desainer butuh DFAM, toleransi, dan reverse engineering; operator butuh persiapan file, keselamatan serbuk/resin, dan pemeliharaan; manajemen/pembelian butuh model biaya break-even dan SLA vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks kompetensi AM; juara internal (AM champion).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjuk minimal satu AM champion lintas disiplin untuk menjaga konsistensi standar internal, mengoordinasikan permintaan antar-divisi, dan mendokumentasikan pelajaran kegagalan cetak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelatihan 1 hari tentang aturan desain tooling (insert kuningan, arah gaya XY, emboss revisi) langsung memangkas jumlah fixture patah hingga lebih dari setengahnya. Latihan: Susun daftar topik pelatihan singkat untuk tiga peran berbeda di pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup silabus sertifikasi profesi nasional. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Menunjang pencapaian KPI pusat AM pada Bab 17F.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Keputusan Eksekutif dan Langkah Tindak Lanjut</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh kerangka buku ini menjadi panduan praktis evaluasi satu halaman sebelum memulai proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menutup siklus belajar dengan kemampuan memilih, mendesain, menghitung kelayakan, dan memvalidasi satu kasus AM lengkap dari awal hingga akhir.</p>
  <h4>Poin bahasan</h4><p>Lima pertanyaan emas penentu keberhasilan: (1) apakah masalah bisnisnya nyata (lead time/downtime/kustomisasi/konsolidasi)?, (2) apakah ekonomis terhadap alternatif CNC/injeksi?, (3) apakah material dan proses cocok dengan lingkungan kerja?, (4) bagaimana strategi validasi dan mutu?, dan (5) apakah ada jalur keterlacakan revisi?</p>
  <h4>Definisi &amp; notasi</h4><p>Gerbang keputusan proyek AM (go / modify / reject).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan lima pertanyaan emas sebelum menyetujui anggaran proyek baru. Bila satu jawaban kunci masih kabur atau berisiko tinggi tanpa rencana uji, tahan eksekusi ke tahap analisis awal atau cetak kupon uji terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tim menggunakan lima pertanyaan emas untuk menyaring 12 proposal internal: 4 langsung disetujui sebagai proyek tooling Fase 1, 3 diarahkan ke jasa CNC karena volume besar, dan 5 disimpan untuk studi lanjutan. Latihan: Evaluasi satu ide komponen AM di tempat kerja Anda menggunakan kelima pertanyaan emas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menutup keseluruhan cakupan Blueprint Buku 20 dan mengarahkan pembaca ke buku spesifik DFAM/Topologi serta kualifikasi logam lanjutan dalam rumpun Manufaktur Aditif. Rujukan utama: ISO/ASTM 52920 (2023); NIST SP 1176 (2014).</p>
  <h4>Keterkaitan</h4><p>Sintesis penutup seluruh Bab 1 sampai Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka dan Sumber Kunci</h2></summary>
<ol>
  <li>Thomas, D., &amp; Gilbert, S. (2014). <em>Costs and Cost Effectiveness of Additive Manufacturing</em>. NIST Special Publication 1176. National Institute of Standards and Technology. Tersedia di: https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.1176.pdf</li>
  <li>ISO/ASTM 52920:2023. <em>Additive manufacturing: Qualification principles: Requirements for industrial additive manufacturing processes and production sites</em>. iTeh Standards. Tersedia di: https://cdn.standards.iteh.ai/samples/76911/b4f1e090abe14897b513a9e07ce11bd6/ISO-ASTM-52920-2023.pdf</li>
  <li>U.S. Food and Drug Administration (2017). <em>Technical Considerations for Additive Manufactured Medical Devices: Guidance for Industry and Food and Drug Administration Staff</em>. Docket No. FDA-2016-D-1210. Tersedia di: https://www.fda.gov/files/medical%20devices/published/Technical-Considerations-for-Additive-Manufactured-Medical-Devices---Guidance-for-Industry-and-Food-and-Drug-Administration-Staff.pdf</li>
  <li>Cost Models Review (2016). <em>Cost models of additive manufacturing: A literature review</em> (Hopkinson &amp; Dickens, Ruffo et al., Rickenbacher et al.). International Journal of Industrial Engineering Computations, 8, 263-274. Tersedia di: https://www.growingscience.com/ijiec/Vol8/IJIEC_2016_26.pdf</li>
  <li>Krznar, N., Pilipović, A., &amp; Šercer, M. (2016). <em>Additive Manufacturing of Fixture for Automated 3D Scanning: Case Study</em>. Procedia Engineering, 149, 197-202. Tersedia di: https://www.researchgate.net/publication/305337563_Additive_Manufacturing_of_Fixture_for_Automated_3D_Scanning_-_Case_Study</li>
  <li>Eindhoven University of Technology / Philips Healthcare. <em>Additive manufacturing in the spare parts supply chain</em> (Master thesis, last-time buy &amp; safety stock replacement). Tersedia di: https://pure.tue.nl/ws/files/46978682/781710-1.pdf</li>
  <li>ISO/ASTM 52910:2018. <em>Additive manufacturing: Design: Requirements, guidelines and recommendations</em> (versi adopsi EN ISO/ASTM 52910:2019). Tersedia di: https://standards.iteh.ai/catalog/standards/cen/aac179cc-9d70-4788-93ec-9e6cfd1965f1/en-iso-astm-52910-2019</li>
  <li>ISO/ASTM 52902:2019. <em>Additive manufacturing: Test artifacts: Geometric capability assessment of additive manufacturing systems</em> (referensi katalog standar EVS/ISO). Tersedia di: https://www.evs.ee/en/pren-iso-astm-52920</li>
</ol>
</details>
