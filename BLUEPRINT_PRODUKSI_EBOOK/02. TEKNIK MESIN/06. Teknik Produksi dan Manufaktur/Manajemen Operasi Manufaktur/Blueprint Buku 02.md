<h1>Blueprint Buku 02: Kapasitas dan Beban: Menghitung yang Masuk dan yang Keluar</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membedah perencanaan dan pengukuran kapasitas pabrik: kapasitas terpasang vs efektif, beban kerja per pusat kerja, <em>load report</em>, <em>Rough-Cut Capacity Planning</em> (<em>RCCP</em>), <em>bottleneck</em> dan pengantar <em>Theory of Constraints</em> (<em>TOC</em>), kapasitas taktis jangka pendek vs perencanaan kapasitas jangka panjang, serta contoh perhitungan numerik lengkap. Alur dasar <em>O2D</em> dibahas di Buku 01, <em>lean manufacturing</em> di Buku 03, dan penjadwalan rinci tingkat jam/mesin tidak dibahas di sini.</p>

<p><strong>Daftar Rujukan Utama:</strong></p>
<ul>
  <li>Hopp, W. J., & Spearman, M. L. (2008). <em>Factory Physics</em> (ed. ke-3). New York, NY: McGraw-Hill/Irwin. ISBN 978-0-07-282403-2.</li>
  <li>Groover, M. P. (2019). <em>Automation, Production Systems, and Computer-Integrated Manufacturing</em> (ed. ke-5). Pearson Education.</li>
  <li>Liker, J. K. (2021). <em>The Toyota Way</em> (ed. ke-2). New York, NY: McGraw-Hill. ISBN 978-1-260-46851-9.</li>
</ul>

<ol>
  <li>Bab 1: Peta Besar Kapasitas dan Beban di Pabrik (6 subbab)</li>
  <li>Bab 2: Mengukur Kapasitas Terpasang, Tersedia, dan Efektif (5 subbab)</li>
  <li>Bab 3: Waktu Standar, Rating, dan Kelonggaran Kerja (5 subbab)</li>
  <li>Bab 4: Variabilitas dan Penyangga Kapasitas (Capacity Cushion) (5 subbab)</li>
  <li>Bab 5: Menghitung Beban Kerja (Load) per Pusat Kerja (5 subbab)</li>
  <li>Bab 6: Load Report dan Rough-Cut Capacity Planning (RCCP) (5 subbab)</li>
  <li>Bab 7: Kapasitas Tenaga Kerja dan Keseimbangan Lini (5 subbab)</li>
  <li>Bab 8: Mengenali Bottleneck dan Kendala Sistem (5 subbab)</li>
  <li>Bab 9: Pengantar Theory of Constraints (TOC), Lima Langkah Fokus (5 subbab)</li>
  <li>Bab 10: Kapasitas Taktis Jangka Pendek (Hari hingga Minggu) (5 subbab)</li>
  <li>Bab 11: Dampak Lot Sizing dan Frekuensi Changeover pada Kapasitas (5 subbab)</li>
  <li>Bab 12: Dasar Antrean dan Alat Bantu Perencanaan Kapasitas (5 subbab)</li>
  <li>Bab 13: Perencanaan Kapasitas Jangka Panjang (Strategis) (5 subbab)</li>
  <li>Bab 14: Analisis Biaya Kapasitas dan Titik Impas (Breakeven) (5 subbab)</li>
  <li>Bab 15: Perencanaan Kapasitas pada Industri Jasa dan Proses (5 subbab)</li>
  <li>Bab 16: Studi Kasus Numerik Lengkap: Menyusun Load Report & RCCP (5 subbab)</li>
  <li>Bab 17: Integrasi Perencanaan Kapasitas dengan Operasi dan Lean (5 subbab)</li>
  <li>Bab 18: Sintesis Kapasitas dan Daftar Periksa Akhir (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Besar Kapasitas dan Beban di Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab 1 membedah topik <em>Peta Besar Kapasitas dan Beban di Pabrik</em> dalam 6 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Mengapa Pabrik Wajib Menghitung yang Masuk dan yang Keluar</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.A menjelaskan hubungan dasar antara janji penjualan (<em>load</em>) dan kemampuan nyata pabrik (<em>capacity</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan dasar antara janji penjualan (<em>load</em>) dan kemampuan nyata pabrik (<em>capacity</em>).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kelebihan beban memicu antrean panjang, lembur tak berujung, dan keterlambatan <em>OTIF</em>.</li>
  <li>Kekurangan beban membuat mesin menganggur dan biaya tetap per unit membengkak.</li>
  <li>Keseimbangan sehat: beban kerja mendekati kapasitas efektif tanpa mendorong antrean meledak.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rasio utilisasi ($u$): $$u = \frac{\text{Beban (Load)}}{\text{Kapasitas Efektif}}$$ dengan <em>Kapasitas Efektif</em> $&gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Konversikan seluruh pesanan menjadi jam mesin atau jam orang. (2) Bandingkan terhadap jam bersih tersedia. (3) Ambil tindakan lebih awal bila $u &gt; 90\%$ atau $&lt; 60\%$.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah pusat kerja menerima beban <code>360 jam/bulan</code> dengan kapasitas efektif <code>400 jam/bulan</code>. Utilisasinya adalah <code>360 / 400 = 90,0%</code> (menyisakan ruang penyangga <code>40 jam</code>). Latihan: Berapa utilisasi jika beban naik ke <code>440 jam/bulan</code>? Jawaban: <code>440 / 400 = 110,0%</code> (<em>overload</em>!).</p>

<h4>Batas Cakupan</h4>
<p>Pengantar konsep keseimbangan beban dan kapasitas pabrik.</p>

<h4>Keterkaitan</h4>
<p>Membuka rangkaian Buku 02 dan mengarah ke Subbab 1.B. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menyetujui target penjualan tahunan sebelum mengecek jam mesin tersedia.</p>

</details>

<details>
<summary><h3>B. Tiga Lapisan Kapasitas: Desain, Terpasang, dan Efektif</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.B membedakan angka kapasitas brosur pabrik dari kemampuan riil yang aman dijanjikan ke pelanggan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan angka kapasitas brosur pabrik dari kemampuan riil yang aman dijanjikan ke pelanggan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Design capacity</em>: batas teoretis <code>100%</code> kondisi ideal tanpa henti.</li>
  <li><em>Installed / Available capacity</em>: setelah dikurangi hari libur, istirahat, dan <em>PM</em> terjadwal.</li>
  <li><em>Effective / Rated capacity</em>: setelah dikalikan efisiensi historis dan faktor <em>scrap/changeover</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hubungan berurutan: $$C_{\text{efektif}} = C_{\text{tersedia}} \times \text{Utilisasi Rencana} \times \text{Efisiensi}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Mulai dari total jam kalender. (2) Kurangi libur, istirahat, dan <em>PM</em> terencana. (3) Kalikan dengan efisiensi aktual historis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin beroperasi <code>2 shift</code> (<code>16 jam/hari</code>) × <code>25 hari = 400 jam</code> kotor. Potong istirahat/PM (<code>40 jam</code>) -> <code>360 jam</code> tersedia. Dengan efisiensi aktual <code>85%</code>, kapasitas efektif adalah <code>360 × 0,85 = 306 jam/bulan</code>. Latihan: Berapa persen kapasitas efektif terhadap jam kotor <code>400 jam</code>? Jawaban: <code>306 / 400 = 76,5%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pembeda tiga tingkat definisi kapasitas produksi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.A dan menyiapkan dasar menuju Subbab 1.C. Merujuk Groover (2019) Bab 2 dan Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan angka kapasitas desain <code>24/7</code> sebagai dasar janji pengiriman ke pelanggan.</p>

</details>

<details>
<summary><h3>C. Satuan Kapasitas yang Tepat: Unit, Ton, Jam Mesin, atau Jam Orang</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.C memilih ukuran kapasitas agar perhitungan adil saat pabrik memproduksi banyak variasi barang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih ukuran kapasitas agar perhitungan adil saat pabrik memproduksi banyak variasi barang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pabrik <code>1</code> produk (semen/gula): cukup memakai <code>ton/hari</code> atau <code>unit/jam</code>.</li>
  <li>Pabrik multi-produk (<em>job shop/batch</em>): wajib memakai <strong>jam mesin</strong> atau <strong>jam tenaga kerja standar</strong> karena waktu per unit berbeda.</li>
  <li>Gunakan satu satuan seragam di sisi beban dan sisi kapasitas.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Konversi unit ke jam standar: $$\text{Beban (jam)} = \sum \left(t_{\text{setup}, i} + Q_i \cdot t_{\text{unit}, i}\right)$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tentukan apakah pabrik terbatas oleh mesin atau oleh operator. (2) Ubah seluruh <em>MPS</em> menjadi jam standar. (3) Jumlahkan per pusat kerja.</p>

<h4>Contoh &amp; latihan</h4>
<p>Produk A butuh <code>0,5 jam/unit</code> dan Produk B butuh <code>2,0 jam/unit</code>. Pesanan <code>100</code> A + <code>50</code> B memberi beban <code>100(0,5) + 50(2,0) = 150 jam standar</code> (bukan sekadar <code>150 unit</code>). Latihan: Berapa jam beban bila <code>80</code> A + <code>60</code> B? Jawaban: <code>40 + 120 = 160 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pemilihan satuan ukur kapasitas untuk pabrik tunggal vs multi-produk.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.B dan menyiapkan dasar menuju Subbab 1.D. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menjumlahkan <code>100</code> unit produk kecil dan <code>100</code> unit produk raksasa sebagai beban <code>200</code> unit yang setara.</p>

</details>

<details>
<summary><h3>D. Hubungan Kapasitas dengan Antrean (Hukum Raja / Kingman)</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.D menjelaskan secara intuitif mengapa pabrik yang dipaksa berjalan di <code>99%</code> utilisasi justru macet total.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan secara intuitif mengapa pabrik yang dipaksa berjalan di <code>99%</code> utilisasi justru macet total.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Dalam dunia nyata selalu ada variabilitas (mesin rusak sesaat, bahan telat, ukuran <em>batch</em> beda).</li>
  <li>Saat utilisasi mendekati <code>100%</code>, waktu antrean melonjak secara eksponensial ($u / (1 - u)$).</li>
  <li>Menyisakan <code>10–15%</code> ruang penyangga (<em>capacity cushion</em>) menjaga pabrik tetap lincah dan tepat waktu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Faktor utilisasi antrean (dengan $0 \le u &lt; 1$): $$\frac{u}{1 - u}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pantau titik bahaya saat utilisasi melewati <code>85–90%</code>. (2) Turunkan variabilitas (<em>PM</em>, <em>setup</em> konsisten) untuk menaikkan utilisasi aman. (3) Jangan menjanjikan <code>100%</code> kapasitas terisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada <code>u = 0,80</code>, faktor antrean <code>0,80 / 0,20 = 4,0</code>. Saat naik ke <code>u = 0,90</code>, faktor antrean melonjak menjadi <code>0,90 / 0,10 = 9,0</code> (<code>2,25×</code> lebih lama!). Pada <code>u = 0,95</code>, angkanya <code>19,0</code>. Latihan: Hitung nilai faktor antrean pada <code>u = 0,50</code>! Jawaban: <code>0,50 / 0,50 = 1,0</code>.</p>

<h4>Batas Cakupan</h4>
<p>Efek non-linear utilisasi tinggi terhadap waktu tunggu.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.C dan menyiapkan dasar menuju Subbab 1.E. Merujuk Hopp & Spearman (2008) Bab 8 & 9.</p>

<h4>Kesalahan umum</h4>
<p>Mengejar target utilisasi mesin <code>100%</code> sepanjang minggu lalu heran mengapa seluruh pesanan terlambat.</p>

</details>

<details>
<summary><h3>E. Tiga Horizon Perencanaan: Jangka Panjang, Menengah, dan Pendek</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.E memetakan keputusan kapasitas berbeda sesuai jarak waktu ke depan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan keputusan kapasitas berbeda sesuai jarak waktu ke depan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jangka panjang (<code>1–5 tahun</code>): bangun pabrik baru, beli mesin besar (<em>CapEx</em>).</li>
  <li>Jangka menengah (<code>1–12 bulan</code>): tambah <em>shift</em>, kontrak subkontrak, latih operator (<em>RCCP/S&OP</em>).</li>
  <li>Jangka pendek (<code>hari–minggu</code>): lembur terarah, geser operator antar lini, atur urutan beban.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan keselarasan: masalah jangka panjang tidak boleh terus-menerus ditambal dengan lembur mingguan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa jarak waktu pengadaan mesin/rekrutmen sebelum memilih solusi. (2) Gunakan <em>RCCP</em> untuk menangkap defisit <code>2–6 bulan</code> lebih awal. (3) Evaluasi biaya total tiap horizon.</p>

<h4>Contoh &amp; latihan</h4>
<p>Membeli mesin CNC baru memakan waktu <code>9 bulan</code> (<em>jangka panjang</em>), sedangkan menambah <code>shift</code> malam cukup <code>6 minggu</code> (<em>menengah</em>) dan lembur Sabtu cukup <code>2 hari</code> (<em>pendek</em>). Latihan: Opsi mana yang tepat untuk mengatasi lonjakan pesanan musiman <code>1 bulan</code>? Jawaban: lembur atau subkontrak sementara.</p>

<h4>Batas Cakupan</h4>
<p>Pengelompokan horizon keputusan kapasitas pabrik.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.D dan menyiapkan dasar menuju Subbab 1.F. Merujuk Hopp & Spearman (2008) Bab 16 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Membeli mesin mahal hanya untuk mengatasi lonjakan permintaan sementara <code>1</code> bulan.</p>

</details>

<details>
<summary><h3>F. Peta Jalur Baca Buku 02 (Bab 2 hingga Bab 18)</h3></summary>
<p><strong>Catatan:</strong> Subbab 1.F menjelaskan susunan sistematis buku dari pengukuran kapasitas dasar hingga optimasi <em>bottleneck</em>, antrean, dan perencanaan jangka panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan susunan sistematis buku dari pengukuran kapasitas dasar hingga optimasi <em>bottleneck</em>, antrean, dan perencanaan jangka panjang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Blok 1 (<code>Bab 2–4</code>): <em>Mengukur Kapasitas Terpasang, Tersedia, dan Efektif</em>; <em>Waktu Standar, Rating, dan Kelonggaran Kerja</em>; serta <em>Variabilitas dan Penyangga Kapasitas (Capacity Cushion)</em>.</li>
  <li>Blok 2 (<code>Bab 5–7</code>): <em>Menghitung Beban Kerja (Load) per Pusat Kerja</em>; <em>Load Report dan Rough-Cut Capacity Planning (RCCP)</em>; serta <em>Kapasitas Tenaga Kerja dan Keseimbangan Lini</em>.</li>
  <li>Blok 3 (<code>Bab 8–11</code>): <em>Mengenali Bottleneck dan Kendala Sistem</em>; <em>Pengantar Theory of Constraints (TOC)</em>; <em>Kapasitas Taktis Jangka Pendek</em>; serta <em>Dampak Lot Sizing dan Frekuensi Changeover pada Kapasitas</em>.</li>
  <li>Blok 4 (<code>Bab 12–15</code>): <em>Dasar Antrean dan Alat Bantu Perencanaan Kapasitas</em>; <em>Perencanaan Kapasitas Jangka Panjang (Strategis)</em>; <em>Analisis Biaya Kapasitas dan Titik Impas (Breakeven)</em>; serta <em>Perencanaan Kapasitas pada Industri Jasa dan Proses</em>.</li>
  <li>Blok 5 (<code>Bab 16–18</code>): <em>Studi Kasus Numerik Lengkap: Menyusun Load Report & RCCP</em>; <em>Integrasi Perencanaan Kapasitas dengan Operasi dan Lean</em>; serta <em>Sintesis Kapasitas dan Daftar Periksa Akhir</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Struktur buku: <code>18 bab</code> dan <code>91 subbab</code> (<code>6</code> subbab pada Bab 1; <code>5</code> subbab pada Bab 2–18).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kuasai Blok 1–2 untuk membangun <em>load report</em> dan <em>RCCP</em> yang akurat. (2) Pelajari Blok 3 untuk mengelola <em>bottleneck</em>, <em>TOC</em>, dan taktis jangka pendek. (3) Gunakan Blok 4–5 guna memahami antrean, keputusan investasi, dan sintesis akhir.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>17</code> bab lanjutan (Bab 2–18), Blok 1 memuat <code>3</code> bab (<code>17,6%</code>), Blok 2 memuat <code>3</code> bab (<code>17,6%</code>), Blok 3 memuat <code>4</code> bab (<code>23,5%</code>), Blok 4 memuat <code>4</code> bab (<code>23,5%</code>), dan Blok 5 memuat <code>3</code> bab (<code>17,6%</code>). Latihan: Berapa total bab pada Blok 1–2 (<code>3 + 3</code>)? Jawaban: <code>6</code> bab (<code>35,3%</code>).</p>

<h4>Batas Cakupan</h4>
<p>Peta navigasi struktur aktual Bab 2 hingga Bab 18.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.E dan menyiapkan dasar menuju Subbab 2.A. Merujuk Hopp & Spearman (2008) Bab 2 & Bab 7 serta Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Membeli mesin baru (Bab 13) sebelum menghitung <em>load report</em> aktual dan menemukan <em>bottleneck</em> sejati (Bab 6 & Bab 8).</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Mengukur Kapasitas Terpasang, Tersedia, dan Efektif</h2></summary>
<p><strong>Catatan:</strong> Bab 2 membedah topik <em>Mengukur Kapasitas Terpasang, Tersedia, dan Efektif</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Menghitung Kapasitas Kalender dan Jam Operasi Tersedia</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.A memulai perhitungan kapasitas dengan memotong seluruh waktu tidak beroperasi resmi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memulai perhitungan kapasitas dengan memotong seluruh waktu tidak beroperasi resmi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mulai dari total hari kalender × <code>24 jam</code> (teoretis penuh).</li>
  <li>Potong hari libur akhir pekan/nasional, <em>shift</em> tidak berjalan, jam istirahat makan, <em>briefing</em>, dan <em>PM</em> terjadwal.</li>
  <li>Hasilnya adalah <strong>jam tersedia bersih</strong> (<em>available time</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus jam tersedia bulanan: $$T_{\text{tersedia}} = D_{\text{kerja}} \times S \times h_{\text{bersih}} - T_{\text{PM}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cek kalender resmi pabrik tahun berjalan. (2) Kurangi waktu istirahat dan <em>5S</em> di setiap <em>shift</em>. (3) Tambahkan jadwal <em>PM</em> mesin dari tim pemeliharaan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik bekerja <code>22 hari/bulan</code>, <code>2 shift</code>, durasi bersih <code>7,25 jam/shift</code> (setelah potong istirahat <code>30 mnt</code> & <em>briefing</em> <code>15 mnt</code>), dengan jadwal <em>PM</em> <code>9 jam/bulan</code>. Maka <code>T_tersedia = 22 × 2 × 7,25 - 9 = 319 - 9 = 310 jam/bulan</code>. Latihan: Jika ada <code>3</code> mesin identik, berapa total jam tersedia? Jawaban: <code>3 × 310 = 930 jam-mesin/bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Langkah awal penurunan kapasitas tersedia per pusat kerja.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 1.F dan menyiapkan dasar menuju Subbab 2.B. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Lupa memotong jadwal <em>PM</em> bulanan sehingga angka kapasitas selalu meleset saat hari perawatan tiba.</p>

</details>

<details>
<summary><h3>B. Memasukkan Faktor Utilisasi, Efisiensi, dan Yield (Scrap)</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.B menyesuaikan jam tersedia dengan kenyataan kecepatan aktual dan cacat proses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyesuaikan jam tersedia dengan kenyataan kecepatan aktual dan cacat proses.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Availability</em> (<code>A</code>): porsi jam jalan nyata pasca <em>breakdown</em> dan <em>changeover</em>.</li>
  <li><em>Efficiency/Performance</em> (<code>E</code>): rasio jam standar hasil vs jam kerja aktual.</li>
  <li><em>Yield</em> (<code>Y = 1 - scrap</code>): porsi output baik yang benar-benar bisa dijual.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kapasitas efektif bersih: $$C_{\text{eff}} = T_{\text{tersedia}} \times A \times E \times Y$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil rata-rata historis <code>3–6 bulan</code> terakhir (jangan memakai angka <code>1</code> hari terbaik). (2) Pastikan tidak memotong kerugian yang sama dua kali (<em>double counting</em>). (3) Perbarui tiap kuartal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <code>T_tersedia = 310 jam</code>, <code>A = 0,88</code>, <code>E = 0,92</code>, dan <code>Y = 0,97</code>, kapasitas efektif produk baik adalah <code>310 × 0,88 × 0,92 × 0,97 = 243,5 jam standar/bulan</code>. Latihan: Berapa persen faktor gabungan <code>A × E × Y</code>? Jawaban: <code>0,88 × 0,92 × 0,97 = 78,5%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Rumus kapasitas efektif berjenjang tanpa <em>double counting</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.A dan menyiapkan dasar menuju Subbab 2.C. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Memotong <em>scrap</em> dan <em>breakdown</em> dua kali dalam rumus yang berbeda sehingga kapasitas tampak terlalu kecil.</p>

</details>

<details>
<summary><h3>C. Kapasitas Satu Mesin vs Kelompok Mesin Identik (Work Center)</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.C menggabungkan beberapa mesin sejenis ke dalam satu pusat kerja untuk mempermudah perencanaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan beberapa mesin sejenis ke dalam satu pusat kerja untuk mempermudah perencanaan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pusat kerja (<em>work center</em>): sekelompok mesin identik/setara (mis. <code>4</code> mesin bubut CNC ukuran sama).</li>
  <li>Kapasitas total pusat kerja = jumlah jam efektif seluruh mesin aktif di dalamnya.</li>
  <li>Perhatikan apakah <em>1</em> operator mengawasi <em>2</em> mesin sekaligus (<em>multi-machine tending</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Jika <code>1</code> operator memegang <code>2</code> mesin tetapi hanya tersedia <code>3</code> operator untuk <code>6</code> mesin, batas kapasitas tetap mengikuti faktor paling ketat (mesin atau operator).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kelompokkan hanya mesin yang benar-benar dapat saling menggantikan. (2) Cek apakah ada mesin sedang rusak jangka panjang. (3) Jumlahkan kapasitas mesin <strong>dan</strong> operator secara terpisah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah <em>work center</em> punya <code>4</code> mesin bubut CNC (masing-masing <code>150 jam/bulan</code> = <code>600 jam-mesin</code>). Bila <code>1</code> mesin sedang turun mesin (<code>overhaul</code>) sepanjang bulan, kapasitas aktif turun menjadi <code>3 × 150 = 450 jam-mesin</code>. Latihan: Berapa persen penurunan kapasitas sementara tersebut? Jawaban: <code>150 / 600 = 25,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Agregasi kapasitas pada tingkat <em>work center</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.B dan menyiapkan dasar menuju Subbab 2.D. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Menggabungkan mesin pres <code>20 ton</code> dan <code>200 ton</code> dalam satu kapasitas total padahal produk besar tak bisa pindah.</p>

</details>

<details>
<summary><h3>D. Kapasitas Lini Serial vs Jalur Paralel</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.D menjelaskan mengapa kapasitas jalur berurutan ditentukan oleh mata rantai paling lambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa kapasitas jalur berurutan ditentukan oleh mata rantai paling lambat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jalur serial (<code>A -&gt; B -&gt; C</code>): kapasitas sistem = <strong>nilai minimum</strong> (<code>min(C_A, C_B, C_C)</code>).</li>
  <li>Jalur paralel (<code>A1 || A2</code>): kapasitas sistem = <strong>penjumlahan</strong> (<code>C_A1 + C_A2</code>).</li>
  <li>Menambah kecepatan stasiun yang sudah cepat tidak menaikkan output jalur serial.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip dasar aliran: $$C_{\text{serial}} = \min(C_1, C_2, \dots, C_k), \quad C_{\text{paralel}} = \sum C_i$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gambar diagram blok sederhana stasiun. (2) Tuliskan kapasitas efektif tiap blok dalam satuan sama (<code>unit/jam</code>). (3) Cari nilai minimum pada jalur serial.</p>

<h4>Contoh &amp; latihan</h4>
<p>Tiga stasiun berurutan: Potong <code>40 unit/jam</code>, Las <code>25 unit/jam</code>, Cat <code>35 unit/jam</code>. Kapasitas seluruh lini adalah <code>min(40, 25, 35) = 25 unit/jam</code> (Las adalah pembatas). Latihan: Jika ditambah <code>1</code> stasiun Las paralel (<code>25 + 25 = 50</code>), berapa kapasitas lini baru? Jawaban: <code>min(40, 50, 35) = 35 unit/jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan kapasitas sistem seri dan paralel.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.C dan menyiapkan dasar menuju Subbab 2.E. Merujuk Hopp & Spearman (2008) Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Menjumlahkan atau merata-ratakan kapasitas stasiun berurutan seolah semua bekerja paralel.</p>

</details>

<details>
<summary><h3>E. Mendemonstrasikan Pengaruh Setup pada Kapasitas Efektif Batch</h3></summary>
<p><strong>Catatan:</strong> Subbab 2.E menunjukkan bagaimana jumlah pergantian model (<em>batch</em>) memakan kapasitas produksi nyata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana jumlah pergantian model (<em>batch</em>) memakan kapasitas produksi nyata.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Semakin banyak <em>batch</em> kecil dalam sebulan, semakin besar total jam <em>setup</em>.</li>
  <li>Total jam <em>setup</em> mengurangi langsung jam tersedia untuk menghasilkan produk.</li>
  <li>Memangkas waktu <em>setup</em> adalah cara paling murah untuk 'melahirkan' kapasitas tambahan tanpa beli mesin.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kapasitas unit bersih dengan $K$ kali <em>setup</em>: $$Q_{\max} = \frac{T_{\text{tersedia}} - K \cdot t_{\text{setup}}}{t_{\text{unit}}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Catat jumlah pergantian model rata-rata sebulan (<code>K</code>). (2) Kalikan <code>K × t_setup</code>. (3) Kurangkan dari jam tersedia sebelum membagi dengan <code>t_unit</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin punya <code>160 jam/bulan</code>, <code>t_unit = 0,1 jam</code>, <code>t_setup = 2 jam</code>. Dengan <code>10</code> <em>batch</em>/bulan, output maks <code>(160 - 20) / 0,1 = 1.400</code> unit. Bila <em>batch</em> naik menjadi <code>25</code>/bulan, output jatuh ke <code>(160 - 50) / 0,1 = 1.100</code> unit (<code>-300</code> unit). Latihan: Jika <code>t_setup</code> dipangkas jadi <code>1 jam</code> pada <code>25</code> <em>batch</em>, berapa output barunya? Jawaban: <code>(160 - 25) / 0,1 = 1.350</code> unit.</p>

<h4>Batas Cakupan</h4>
<p>Kaitan langsung ukuran <em>batch</em>, frekuensi <em>setup</em>, dan kapasitas keluar.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.D dan menyiapkan dasar menuju Subbab 3.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung kapasitas bulanan tanpa memasukkan frekuensi <em>changeover</em> pesanan kecil.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Waktu Standar, Rating, dan Kelonggaran Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab 3 membedah topik <em>Waktu Standar, Rating, dan Kelonggaran Kerja</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Pengukuran Waktu Sederhana (Stopwatch Time Study)</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.A menyusun cara jujur mengukur waktu pengerjaan nyata satu siklus di lantai produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun cara jujur mengukur waktu pengerjaan nyata satu siklus di lantai produksi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pecah pekerjaan menjadi elemen-elemen singkat jelas (ambil -> pasang -> proses -> lepas).</li>
  <li>Amati minimal <code>10–15</code> siklus representatif pada operator normal berpengalaman.</li>
  <li>Buang data anomali ekstrem (mis. operator tersandung atau berhenti mengobrol).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Waktu pengamatan rata-rata (<em>Observed Time/OT</em>): $$OT = \frac{\sum t_i}{n}$$ dengan $n &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jelaskan kepada operator bahwa pengukuran bertujuan merencanakan beban adil, bukan menekan individu. (2) Rekam <code>10+</code> siklus. (3) Hitung rata-rata dan sebarannya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Lima siklus normal menghasilkan: <code>48, 50, 52, 49, 51 detik</code>. Maka <code>OT = 250 / 5 = 50,0 detik/unit</code>. Latihan: Jika satu siklus terganggu listrik mati tercatat <code>180 detik</code>, haruskah dimasukkan ke rata-rata waktu siklus normal? Jawaban: tidak, pisahkan sebagai catatan gangguan <em>downtime</em>.</p>

<h4>Batas Cakupan</h4>
<p>Dasar pengukuran waktu kerja (<em>time study</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 2.E dan menyiapkan dasar menuju Subbab 3.B. Merujuk Groover (2019) dan teknik industri klasik.</p>

<h4>Kesalahan umum</h4>
<p>Mengukur waktu hanya dari <code>1</code> siklus operator paling senior yang bekerja terburu-buru.</p>

</details>

<details>
<summary><h3>B. Normal Time dan Performance Rating Factor</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.B menyesuaikan waktu pengamatan terhadap kecepatan kerja standar wajar (<em>100%</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyesuaikan waktu pengamatan terhadap kecepatan kerja standar wajar (<em>100%</em>).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jika operator bekerja lebih cepat dari standar (<code>110%</code>), <em>normal time</em> lebih panjang dari <em>OT</em>.</li>
  <li>Jika lebih lambat (<code>90%</code>), <em>normal time</em> lebih pendek dari <em>OT</em>.</li>
  <li>Membantu menjaga standar beban kerja tetap adil antar operator berbeda pengalaman.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Waktu normal (<em>Normal Time</em>): $$NT = OT \times RF$$ (<em>RF</em> dalam desimal, mis. <code>1,05</code>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Evaluasi kecepatan gerak dan kelancaran teknik operator terhadap patokan normal (<code>1,00</code>). (2) Jaga rentang penilaian masuk akal (<code>0,85–1,15</code>). (3) Kalikan dengan <em>OT</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>OT = 50 detik</code> diukur dari operator sangat terampil dengan <em>rating</em> <code>110%</code> (<code>1,10</code>), maka <code>NT = 50 × 1,10 = 55,0 detik</code>. Latihan: Berapa <em>NT</em> jika <code>OT = 60 detik</code> pada <em>rating</em> <code>90%</code> (<code>0,90</code>)? Jawaban: <code>60 × 0,90 = 54,0 detik</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penyesuaian waktu pengamatan menjadi waktu normal.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.A dan menyiapkan dasar menuju Subbab 3.C. Merujuk Groover (2019) bagian Work Measurement.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap waktu operator magang yang lambat sebagai standar permanen kapasitas pabrik.</p>

</details>

<details>
<summary><h3>C. Standard Time dan Faktor Kelonggaran (Allowance)</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.C menambahkan ruang istirahat wajar, kebutuhan pribadi, dan kelelahan fisik agar target manusiawi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menambahkan ruang istirahat wajar, kebutuhan pribadi, dan kelelahan fisik agar target manusiawi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kelonggaran standar umum (<code>PFD</code>: <em>Personal, Fatigue, Delay</em>): sekitar <code>12–15%</code> untuk pekerjaan ringan–sedang.</li>
  <li>Pekerjaan panas, berdiri lama, atau angkat berat dapat memakai <code>18–25%</code>.</li>
  <li>Menjaga operator tidak kelelahan di akhir <em>shift</em> dan mempertahankan mutu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Waktu standar (<em>Standard Time</em>): $$ST = NT \times (1 + A_{\text{allow}})$$ (atau $NT / (1 - A_{\text{allow}})$ sesuai konvensi perusahaan).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tetapkan kebijakan <em>allowance</em> resmi seragam per kategori kerja. (2) Jangan mengubah <em>allowance</em> diam-diam untuk mengejar target. (3) Gunakan <code>ST</code> konsisten dalam <em>routing</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <code>NT = 55 detik</code> dan kelonggaran <code>15%</code> (<code>0,15</code>): <code>ST = 55 × 1,15 = 63,25 detik/unit</code> (<code>1,054 menit/unit</code>). Dalam <code>1</code> jam (<code>3.600 detik</code>), standar output adalah <code>3.600 / 63,25 ≈ 56,9 unit/jam</code>. Latihan: Jika <code>ST = 60 detik</code>, berapa output standar per jam? Jawaban: <code>3.600 / 60 = 60 unit/jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penentuan waktu standar realistis dengan kelonggaran manusiawi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.B dan menyiapkan dasar menuju Subbab 3.D. Merujuk Groover (2019) bagian Work Measurement.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung kapasitas manusia <code>8 jam</code> penuh tanpa memberi waktu ke kamar mandi, minum, atau lelah.</p>

</details>

<details>
<summary><h3>D. Kurva Belajar (Learning Curve) untuk Produk Baru</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.D memahami bahwa output produk baru di bulan pertama jauh lebih lambat dibanding setelah stabil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami bahwa output produk baru di bulan pertama jauh lebih lambat dibanding setelah stabil.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap kali jumlah produksi kumulatif berlipat ganda, waktu per unit turun sebesar persentase tertentu (mis. <em>kurva 85%</em>).</li>
  <li>Sangat penting bagi pabrik <em>batch/MTO</em> dan peluncuran model baru.</li>
  <li>Mencegah panik ketika target kecepatan minggu pertama belum tercapai.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus sederhana: $$T_{2n} = T_n \times b$$ (mis. $b = 0,85$).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan waktu awal lebih longgar pada <code>batch</code> pertama–kedua. (2) Ukur ulang <code>ST</code> setelah tim melewati fase stabil (<em>steady state</em>). (3) Catat perbaikan kurva belajar untuk penawaran proyek berikutnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada kurva <code>85%</code>, jika unit ke-10 butuh <code>100 menit</code>, unit ke-20 turun ke <code>85 menit</code>, dan unit ke-40 turun ke <code>85 × 0,85 = 72,25 menit</code>. Latihan: Berapa waktu perkiraan unit ke-80 pada kurva sama? Jawaban: <code>72,25 × 0,85 = 61,4 menit</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dampak kurva belajar pada kapasitas peluncuran produk baru.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.C dan menyiapkan dasar menuju Subbab 3.E. Merujuk Hopp & Spearman (2008).</p>

<h4>Kesalahan umum</h4>
<p>Memakai target waktu standar lini lama yang sudah matang untuk memaksa operator di minggu pertama produk baru.</p>

</details>

<details>
<summary><h3>E. Memvalidasi Routing Sheet Agar Tidak Terjadi Kapasitas Hantu</h3></summary>
<p><strong>Catatan:</strong> Subbab 3.E mengaudit selisih antara jam standar di komputer dan jam kerja aktual di lantai produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaudit selisih antara jam standar di komputer dan jam kerja aktual di lantai produksi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rasio kinerja (<em>efficiency variance</em>) = <code>Jam Standar Dihasilkan / Jam Aktual Dipakai</code>.</li>
  <li>Bila rasio konsisten <code>&gt; 125%</code>, angka <em>ST</em> di komputer terlalu longgar (<em>kapasitas tersembunyi</em>).</li>
  <li>Bila konsisten <code>&lt; 70%</code>, <em>ST</em> terlalu ketat atau ada gangguan proses tersembunyi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pita sehat <em>routing</em>: rata-rata rasio aktual berada di kisaran <code>85–110%</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bandingkan laporan jam <em>WO</em> aktual vs <em>routing</em> tiap kuartal. (2) Lakukan <em>time study</em> ulang untuk <code>5</code> produk dengan selisih terbesar. (3) Perbarui <em>routing</em> di <em>ERP</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah mesin mencatat <code>120 jam</code> standar output tetapi hanya berjalan <code>90 jam</code> aktual (<code>120 / 90 = 133%</code>). Artinya <em>ST</em> terlalu longgar dan jadwal pabrik selama ini menyisakan waktu menganggur tersembunyi. Latihan: Jika <code>ST</code> lama <code>12 mnt/unit</code> diperketat <code>25%</code>, berapa <code>ST</code> baru? Jawaban: <code>12 × 0,75 = 9 mnt/unit</code>.</p>

<h4>Batas Cakupan</h4>
<p>Audit akurasi waktu standar terhadap realisasi lapangan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.D dan menyiapkan dasar menuju Subbab 4.A. Merujuk Groover (2019) dan Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Tidak pernah memperbarui <em>ST</em> setelah mesin lama diganti mesin CNC baru yang <code>2×</code> lebih cepat.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Variabilitas dan Penyangga Kapasitas (Capacity Cushion)</h2></summary>
<p><strong>Catatan:</strong> Bab 4 membedah topik <em>Variabilitas dan Penyangga Kapasitas (Capacity Cushion)</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Sumber Utama Variabilitas: Kedatangan, Proses, dan Breakdown</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.A mengidentifikasi tiga sumber ketidakpastian yang merusak kelancaran aliran dan menggerogoti kapasitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi tiga sumber ketidakpastian yang merusak kelancaran aliran dan menggerogoti kapasitas.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Variabilitas kedatangan: pesanan pelanggan melonjak atau bahan baku pemasok telat.</li>
  <li>Variabilitas proses: operator berbeda kecepatan, kualitas bahan mentah berubah, <em>rework</em>.</li>
  <li>Variabilitas mesin: <em>breakdown</em> mendadak (<em>MTBF/MTTR</em>) dan waktu <em>setup</em> tak konsisten.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Koefisien variasi ($CV = \sigma / \mu$): rendah <code>&lt; 0,75</code>; sedang <code>0,75–1,33</code>; tinggi <code>&gt; 1,33</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ukur rata-rata ($\mu$) dan simpangan baku ($\sigma$) waktu proses. (2) Klasifikasikan tingkat variabilitas tiap pusat kerja. (3) Targetkan pengurangan $\sigma$ pada stasiun terliar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua mesin sama-sama rata-rata <code>10 mnt/unit</code>, tetapi Mesin A punya <code>σ = 1 mnt</code> (<code>CV = 0,10</code>), sedangkan Mesin B sering macet hingga <code>σ = 8 mnt</code> (<code>CV = 0,80</code>). Antrean di depan Mesin B akan jauh lebih panjang meski rata-ratanya sama! Latihan: Hitung <em>CV</em> bila <code>μ = 20 mnt</code> dan <code>σ = 6 mnt</code>! Jawaban: <code>6 / 20 = 0,30</code>.</p>

<h4>Batas Cakupan</h4>
<p>Konsep dasar variabilitas dalam <em>Factory Physics</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 3.E dan menyiapkan dasar menuju Subbab 4.B. Merujuk Hopp & Spearman (2008) Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Hanya merencanakan pabrik menggunakan angka rata-rata sambil mengabaikan simpangan bakunya.</p>

</details>

<details>
<summary><h3>B. Menentukan Capacity Cushion yang Proporsional</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.B menetapkan besar ruang cadangan kapasitas berdasarkan risiko variabilitas dan biaya mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan besar ruang cadangan kapasitas berdasarkan risiko variabilitas dan biaya mesin.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Capacity Cushion</em> = <code>100% - Target Utilisasi</code>.</li>
  <li>Pabrik padat modal (<em>continuous/semen/baja</em>): <em>cushion</em> kecil (<code>5–10%</code>) karena biaya mesin sangat mahal.</li>
  <li>Pabrik <em>job shop/MTO</em> bervariasi tinggi: <em>cushion</em> lebih besar (<code>15–30%</code>) untuk menjaga janji <em>OTIF</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus sederhana: $$\text{Cushion} = \frac{C_{\text{eff}} - \text{Load}}{C_{\text{eff}}} \times 100\%$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ukur volatilitas permintaan bulanan. (2) Tentukan <em>cushion</em> sasaran per kelompok mesin. (3) Hindari mengisi ruang cadangan dengan pesanan margin tipis saat musim puncak.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bila kapasitas efektif <code>400 jam/bulan</code> dan target <em>cushion</em> <code>15%</code>, maka beban maksimum yang boleh dijadwalkan normal adalah <code>400 × 0,85 = 340 jam/bulan</code> (menyisakan <code>60 jam</code> penyangga). Latihan: Berapa persen <em>cushion</em> aktual bila beban <code>300 jam</code>? Jawaban: <code>(400 - 300) / 400 = 25,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penetapan <em>capacity cushion</em> sesuai karakter proses dan biaya.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.A dan menyiapkan dasar menuju Subbab 4.C. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menetapkan <em>cushion</em> <code>0%</code> karena mengira setiap ruang kosong adalah pemborosan mutlak.</p>

</details>

<details>
<summary><h3>C. Tiga Penyangga Utama Factory Physics: Inventory, Capacity, Time</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.C menunjukkan hukum keseimbangan bahwa variabilitas selalu dibayar oleh salah satu dari tiga penyangga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan hukum keseimbangan bahwa variabilitas selalu dibayar oleh salah satu dari tiga penyangga.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Inventory buffer</em>: menyimpan stok pengaman barang jadi atau <em>WIP</em>.</li>
  <li><em>Capacity buffer</em>: menyediakan mesin/operator cadangan lebih.</li>
  <li><em>Time buffer</em>: memberi janji tanggal kirim (<em>lead time</em>) yang lebih panjang kepada pelanggan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Hukum <em>Hopp & Spearman</em>: variabilitas dalam sistem produksi akan selalu dibuffering oleh kombinasi <strong>stok, kapasitas, dan/atau waktu</strong>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bila pelanggan menuntut kirim cepat (<em>time buffer</em> kecil) dan kas terbatas (<em>inventory</em> kecil), wajib sediakan <em>capacity buffer</em> lebih. (2) Cara terbaik mengurangi ketiganya sekaligus: <strong>pangkas sumber variabilitasnya</strong>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah bengkel <em>MTO</em> tidak menyimpan stok barang jadi (<em>inventory = 0</em>). Untuk tetap tepat waktu di musim sibuk, ia wajib memilih antara menambah kapasitas lembur (<em>capacity</em>) atau memperpanjang janji kirim dari <code>5</code> menjadi <code>8 hari</code> (<em>time</em>). Latihan: Penyangga mana yang tidak mungkin dipakai oleh <em>ETO</em> murni? Jawaban: stok barang jadi (<em>inventory buffer</em>).</p>

<h4>Batas Cakupan</h4>
<p>Prinsip pertukaran tiga <em>buffer</em> utama menghadapi ketidakpastian.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.B dan menyiapkan dasar menuju Subbab 4.D. Merujuk Hopp & Spearman (2008) Bab 9.</p>

<h4>Kesalahan umum</h4>
<p>Menuntut stok nol, kapasitas penuh <code>100%</code>, sekaligus janji kirim instan pada permintaan yang sangat fluktuatif.</p>

</details>

<details>
<summary><h3>D. Efek Breakdown Panjang (Low Freq, High MTTR) vs Sering Singkat</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.D membandingkan dampak berbeda antara mesin rusak singkat tapi sering vs rusak jarang tapi berhari-hari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan dampak berbeda antara mesin rusak singkat tapi sering vs rusak jarang tapi berhari-hari.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Keduanya bisa memberi <em>Availability</em> rata-rata sama (mis. <code>90%</code>).</li>
  <li>Namun rusak jarang tapi panjang (<code>MTTR = 40 jam</code>) menciptakan variabilitas (<code>CV</code>) jauh lebih besar dan antrean jauh lebih parah.</li>
  <li>Menurunkan <em>MTTR</em> sering memberi dampak pemulihan aliran lebih besar daripada sekadar menaikkan <em>Availability</em> kecil.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kaitan dengan keandalan: pemeliharaan preventif dan stok suku cadang kritis langsung memangkas variabilitas kapasitas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pantau baik <em>Availability</em> maupun maksimum durasi <em>downtime</em> tunggal. (2) Sediakan suku cadang vital agar <em>MTTR</em> tak meledak. (3) Gunakan cadangan lintas mesin bila tersedia.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dalam <code>100 jam</code>, <code>10</code> henti singkat <code>1 jam</code> (<code>total 10 jam</code>) jauh lebih mudah diserap <em>WIP buffer</em> kecil dibanding <code>1</code> henti tunggal <code>10 jam</code> yang langsung mengosongkan seluruh jalur hilir. Latihan: Berapa nilai <em>availability</em> kedua skenario tersebut? Jawaban: keduanya sama, <code>90 / 100 = 90,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perbedaan dampak pola kegagalan terhadap kestabilan kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.C dan menyiapkan dasar menuju Subbab 4.E. Merujuk Hopp & Spearman (2008) Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mengevaluasi mesin hanya dari rata-rata <em>availability</em> bulanan tanpa memperhatikan kejadian <em>stop</em> terpanjang.</p>

</details>

<details>
<summary><h3>E. Menggunakan Simulasi Sederhana atau Tabel Sensitivitas Kapasitas</h3></summary>
<p><strong>Catatan:</strong> Subbab 4.E menguji ketahanan rencana kapasitas terhadap skenario lonjakan beban <code>+10%</code> atau <code>+20%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji ketahanan rencana kapasitas terhadap skenario lonjakan beban <code>+10%</code> atau <code>+20%</code>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jangan hanya menyajikan <code>1</code> angka kapasitas statis.</li>
  <li>Buat tabel 3 skenario: <em>Normal</em> (<code>100%</code>), <em>Sibuk</em> (<code>+15%</code>), dan <em>Gangguan Mesin</em> (<code>-1</code> unit aktif).</li>
  <li>Identifikasi di skenario mana batas <code>90%</code> utilisasi mulai tertembus.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Nilai rencana tangguh: pimpinan tahu persis tombol mitigasi mana yang harus ditekan pada tiap tingkat lonjakan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung beban di tiga skenario pada <code>spreadsheet</code>. (2) Tandai warna merah sel yang melewati <code>95%</code>. (3) Siapkan rencana kontingensi (<em>lembur/subkontrak</em>) untuk zona merah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan kapasitas <code>400 jam</code>, beban normal <code>320 jam</code> (<code>80%</code>, aman). Skenario sibuk <code>+15%</code> -> <code>368 jam</code> (<code>92%</code>, kuning). Skenario <code>1</code> mesin rusak (<code>-100 jam</code>) -> beban normal jadi <code>320 / 300 = 106,7%</code> (merah!). Latihan: Berapa jam lembur minimum diperlukan pada skenario gangguan agar kembali ke <code>&lt;= 95%</code>? Jawaban: <code>320 / 0,95 - 300 ≈ 36,8 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Uji stres sederhana rencana kapasitas pabrik.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.D dan menyiapkan dasar menuju Subbab 5.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menyusun rencana tahunan yang langsung lumpuh saat <code>1</code> mesin utama harus diperbaiki selama seminggu.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Menghitung Beban Kerja (Load) per Pusat Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab 5 membedah topik <em>Menghitung Beban Kerja (Load) per Pusat Kerja</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Menerjemahkan Jadwal Produksi (MPS) Menjadi Jam Beban</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.A melakukan konversi langkah demi langkah dari daftar jumlah pesanan ke kebutuhan jam di setiap mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melakukan konversi langkah demi langkah dari daftar jumlah pesanan ke kebutuhan jam di setiap mesin.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Input: daftar produk <code>i</code>, jumlah <code>Q_i</code> dari <em>MPS</em>, dan lembar <em>routing</em> (<code>t_setup, t_unit</code>).</li>
  <li>Hitung beban per operasi di tiap pusat kerja secara terpisah.</li>
  <li>Jumlahkan seluruh produk yang melewati pusat kerja yang sama pada minggu/bulan itu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus beban pusat kerja $w$: $$L_w = \sum_{i \in w} \left(K_i \cdot t_{\text{setup}, iw} + Q_i \cdot t_{\text{unit}, iw}\right)$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Buat tabel matriks <code>Produk × Pusat Kerja</code>. (2) Masukkan waktu <code>setup</code> + waktu jalan tiap <em>batch</em>. (3) Jumlahkan ke bawah per kolom pusat kerja.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pusat kerja Las dilewati <code>2</code> produk minggu ini: Produk X (<code>1 batch</code>, <code>setup 1 jam</code>, <code>100 unit × 0,2 jam = 20 jam</code>) -> <code>21 jam</code>; Produk Y (<code>2 batch</code>, <code>setup 0,5 jam</code>, <code>50 unit × 0,4 jam = 20 jam</code>) -> <code>21 jam</code>. Total beban Las <code>42 jam</code>. Latihan: Jika kapasitas efektif Las <code>40 jam/minggu</code>, berapa utilisasinya? Jawaban: <code>42 / 40 = 105,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Prosedur dasar perhitungan beban kerja (<em>load</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 4.E dan menyiapkan dasar menuju Subbab 5.B. Merujuk Hopp & Spearman (2008) Bab 3 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Lupa menambahkan jam <em>setup</em> saat menghitung beban dari pesanan ber-ukuran <em>lot</em> kecil.</p>

</details>

<details>
<summary><h3>B. Memasukkan Faktor Scrap dan Rework ke Beban Aktual</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.B mencegah kekurangan kapasitas tersembunyi karena tidak menghitung unit yang harus dibuat ulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah kekurangan kapasitas tersembunyi karena tidak menghitung unit yang harus dibuat ulang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap unit <em>scrap</em> tetap memakan jam mesin di stasiun sebelumnya.</li>
  <li><em>Rework</em> memakan jam mesin dan operator <strong>tambahan</strong> yang sering tidak tercatat di <em>routing</em>.</li>
  <li>Beban sesungguhnya selalu lebih tinggi daripada beban teoretis <em>100%</em> baik.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Faktor pengali beban akibat <em>scrap</em> ($0 \le s &lt; 1$): $$L_{\text{aktual}} = \frac{L_{\text{teoretis}}}{1 - s}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bagi kebutuhan unit baik dengan <code>(1 - s)</code> sebelum mengalikan <code>t_unit</code>. (2) Tambahkan estimasi jam <em>rework</em> historis (<code>3–5%</code>) sebagai baris terpisah di <em>load report</em>. (3) Pantau penurunan beban ini saat mutu membaik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika beban teoretis <code>190 jam</code> tetapi tingkat <em>scrap</em> <code>5%</code> (<code>0,05</code>), beban mesin aktual yang terpakai adalah <code>190 / 0,95 = 200 jam</code> (<code>+10 jam</code>). Latihan: Berapa jam terbebaskan jika <em>scrap</em> ditekan dari <code>5%</code> ke <code>1%</code>? Jawaban: <code>200 - (190 / 0,99) ≈ 8,1 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Koreksi beban kerja terhadap <em>scrap</em> dan <em>rework</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.A dan menyiapkan dasar menuju Subbab 5.C. Merujuk Hopp & Spearman (2008) Bab 12 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Menyalahkan kurangnya jumlah mesin ketika <code>10%</code> kapasitas habis memproses barang <em>rework</em>.</p>

</details>

<details>
<summary><h3>C. Memisahkan Beban Pesanan Pasti vs Beban Ramalan</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.C memberi visibilitas seberapa pasti angka <em>overload</em> yang muncul pada bulan-bulan mendatang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberi visibilitas seberapa pasti angka <em>overload</em> yang muncul pada bulan-bulan mendatang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Minggu <code>1–2</code>: didominasi <em>firm order</em> (kepastian <code>~95–100%</code>).</li>
  <li>Minggu <code>3–8</code>: campuran <em>firm order</em> + <em>forecast</em>.</li>
  <li>Tampilkan dalam grafik batang bertumpuk (<em>stacked bar</em>) dua warna berbeda.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kegunaan manajerial: <em>overload</em> pada <em>firm order</em> butuh tindakan segera (lembur); <em>overload</em> pada <em>forecast</em> butuh verifikasi penjualan dulu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tandai sumber beban tiap baris pesanan. (2) Bedakan warna batang pasti vs ramalan di grafik beban. (3) Tinjau ulang tiap minggu saat ramalan berubah menjadi pesanan nyata.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada <code>Minggu 6</code>, total beban <code>110%</code> terdiri dari <code>60%</code> <em>firm order</em> dan <code>50%</code> <em>forecast</em>. Manajemen tidak langsung menyewa kontraktor permanen, melainkan mengonfirmasi dulu akurasi <em>forecast</em> dengan tim penjualan. Latihan: Jika realisasi <em>forecast</em> hanya <code>70%</code> (<code>35%</code> beban), berapa total beban aktual Minggu 6? Jawaban: <code>60% + 35% = 95%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Visualisasi tingkat kepastian beban kerja di masa depan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.B dan menyiapkan dasar menuju Subbab 5.D. Merujuk Hopp & Spearman (2008) Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menyewa pekerja kontrak mahal hanya berdasarkan ramalan yang belum terkonfirmasi.</p>

</details>

<details>
<summary><h3>D. Beban Berbasis Kalender (Offsetting Lead Time)</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.D menempatkan beban operasi pada minggu saat mesin benar-benar bekerja, bukan pada minggu barang dikirim.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menempatkan beban operasi pada minggu saat mesin benar-benar bekerja, bukan pada minggu barang dikirim.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jika barang dikirim <code>Minggu 6</code>, perakitan mungkin bekerja di <code>Minggu 5</code>, dan pemotongan di <code>Minggu 4</code>.</li>
  <li>Tanpa <em>lead time offsetting</em>, semua beban menumpuk palsu di <code>Minggu 6</code>.</li>
  <li>Sangat penting bagi produk ber-proses panjang (<em>multi-week</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan geser waktu: $$\text{Minggu Kerja}_j = \text{Minggu Kirim} - LT_{\text{hilir}, j}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Mulai dari tanggal jatuh tempo produk jadi. (2) Mundurkan tiap tahapan proses sesuai lama antre & kerja standar. (3) Baru jumlahkan per pusat kerja per minggu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pesanan <code>100</code> unit jatuh tempo <code>Minggu 8</code>. Uji & rakit butuh <code>1 minggu</code> (<code>Minggu 7</code>), pemesinan butuh <code>1 minggu</code> (<code>Minggu 6</code>), dan potong bahan butuh <code>1 minggu</code> (<code>Minggu 5</code>). Latihan: Pada minggu berapa beban mesin potong sebenarnya terjadi? Jawaban: <code>Minggu 5</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penempatan waktu beban kerja (<em>time-phased load</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.C dan menyiapkan dasar menuju Subbab 5.E. Merujuk Hopp & Spearman (2008) Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Memasukkan beban pemotongan bahan ke minggu pengiriman sehingga grafik beban selalu terlambat dibaca.</p>

</details>

<details>
<summary><h3>E. Mengidentifikasi Beban Tersembunyi: Sampel, Uji, dan Perbaikan</h3></summary>
<p><strong>Catatan:</strong> Subbab 5.E memastikan kapasitas nyata tidak habis dipakai aktivitas kecil tak tercatat di <em>MPS</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan kapasitas nyata tidak habis dipakai aktivitas kecil tak tercatat di <em>MPS</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Contoh beban tersembunyi: pembuatan prototipe R&D, sampel uji mutu pelanggan, pemeliharaan korektif, dan <em>trial</em> alat baru.</li>
  <li>Di banyak pabrik, beban ini menyedot <code>5–15%</code> jam mesin <em>CNC</em> atau lini perakitan.</li>
  <li>Wajib dibuatkan nomor <em>work order</em> non-produksi agar terlihat di <em>load report</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Transparansi kapasitas: bila <code>10%</code> mesin dipakai sampel R&D, alokasikan langsung <code>10%</code> dalam anggaran beban bulanan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Catat semua jam <em>non-MPS</em> selama <code>1 bulan</code>. (2) Tambahkan baris khusus 'Cadangan Sampel/Trial' pada <em>load report</em>. (3) Batasi slot waktu khusus agar tidak mengganggu produksi utama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik heran mengapa beban <em>MPS</em> <code>85%</code> selalu terasa penuh sesak. Pelacakan mengungkap <code>12%</code> jam mesin terpakai untuk sampel pelanggan baru yang tak pernah masuk <em>MPS</em> (<code>85% + 12% = 97%</code>!). Latihan: Berapa jam ekstra pada kapasitas <code>400 jam</code>? Jawaban: <code>0,12 × 400 = 48 jam/bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Akuntansi penuh beban non-produksi di pusat kerja.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.D dan menyiapkan dasar menuju Subbab 6.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengizinkan tim teknik meminjam mesin <em>bottleneck</em> kapan saja tanpa mencatat jam pemakaiannya.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Load Report dan Rough-Cut Capacity Planning (RCCP)</h2></summary>
<p><strong>Catatan:</strong> Bab 6 membedah topik <em>Load Report dan Rough-Cut Capacity Planning (RCCP)</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Membaca Load Profile Report (Grafik Batang Beban vs Garis Kapasitas)</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.A menerjemahkan tabel angka jam kerja menjadi visual cepat yang langsung menunjukkan minggu <em>overload</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan tabel angka jam kerja menjadi visual cepat yang langsung menunjukkan minggu <em>overload</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Sumbu horizontal: periode waktu (<code>Minggu 1, 2, ..., 8</code>).</li>
  <li>Batang vertikal: total jam beban (<code>Load</code>) pada pusat kerja tersebut.</li>
  <li>Garis horizontal: batas kapasitas efektif (<code>100%</code> normal dan batas dengan lembur maks).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ciri masalah: batang yang konsisten menjulang di atas garis kapasitas berarti defisit struktural; batang sesekali naik-turun berarti masalah pemerataan (<em>leveling</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cek seluruh pusat kerja kritis tiap minggu. (2) Tandai total <em>overload</em> kumulatif. (3) Geser pesanan lebih awal (<em>pull ahead</em>) dari minggu merah ke minggu hijau bila mungkin.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pusat kerja CNC (kapasitas <code>160 jam/minggu</code>) memiliki beban: M1=<code>180</code>, M2=<code>140</code>, M3=<code>190</code>, M4=<code>130</code>. Total <code>4 minggu</code> adalah <code>640 jam</code> vs kapasitas <code>640 jam</code> (<code>100%</code> rata-rata!). Cukup meratakan (<code>pull ahead</code>) <code>20</code> dan <code>30 jam</code>, tidak ada lembur yang diperlukan. Latihan: Berapa kelebihan jam pada M1 dan M3 sebelum diratakan? Jawaban: <code>20 + 30 = 50 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Interpretasi visual dan perataan <em>load report</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 5.E dan menyiapkan dasar menuju Subbab 6.B. Merujuk Hopp & Spearman (2008) Bab 3 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Langsung membuka lembur di minggu padat padahal minggu berikutnya mesin tersebut menganggur <code>30%</code>.</p>

</details>

<details>
<summary><h3>B. Konsep Rough-Cut Capacity Planning (RCCP) Tingkat MPS</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.B menjelaskan pemeriksaan kapasitas cepat untuk menguji apakah jadwal <em>MPS</em> realistis sebelum rilis <em>MRP</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pemeriksaan kapasitas cepat untuk menguji apakah jadwal <em>MPS</em> realistis sebelum rilis <em>MRP</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>RCCP</em> berfokus <strong>hanya</strong> pada sumber daya kritis/mahal (<em>critical resources / bottleneck</em>), bukan semua mesin kecil.</li>
  <li>Lebih cepat dan cukup akurat untuk keputusan cakrawala <code>2–12 bulan</code>.</li>
  <li>Menghindari pembuatan ratusan <em>PO</em> bahan baku untuk jadwal yang ternyata mustahil diproduksi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Perbedaan utama: <em>RCCP</em> berada di tingkat <em>MPS</em> (cepat, makro); <em>CRP</em> (<em>Capacity Requirements Planning</em>) berada di tingkat <em>MRP</em> (rinci, semua mesin).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pilih <code>5–8</code> pusat kerja paling kritis di pabrik. (2) Gunakan <em>bill of resources</em> (<code>jam per unit produk jadi</code>). (3) Uji kelayakan <em>MPS</em> baru setiap kali ada revisi bulanan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>1</code> produk jadi membutuhkan <code>0,8 jam</code> di mesin CNC kritis dan <em>MPS</em> meminta <code>500</code> unit bulan depan, <em>RCCP</em> langsung menghitung kebutuhan <code>400 jam</code>, bila kapasitas hanya <code>320 jam</code>, <em>MPS</em> wajib direvisi hari itu juga (<code>-80 jam</code> defisit). Latihan: Berapa unit maksimum yang sanggup diproduksi pada <code>320 jam</code>? Jawaban: <code>320 / 0,8 = 400</code> unit.</p>

<h4>Batas Cakupan</h4>
<p>Metode <em>RCCP</em> menggunakan <em>bill of resources</em> untuk validasi <em>MPS</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.A dan menyiapkan dasar menuju Subbab 6.C. Merujuk Hopp & Spearman (2008) Bab 3 & 16.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan <em>MRP</em> penuh dan membeli bahan untuk <code>500</code> unit ketika kapasitas kritis hanya sanggup <code>400</code>.</p>

</details>

<details>
<summary><h3>C. Tiga Metode Praktis RCCP: CPOF, Bill of Resources, Resource Profiles</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.C memilih tingkat ketelitian <em>RCCP</em> sesuai ketersediaan data pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih tingkat ketelitian <em>RCCP</em> sesuai ketersediaan data pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>CPOF</em> (<em>Capacity Planning Using Overall Factors</em>): paling sederhana, memakai rasio jam historis rata-rata.</li>
  <li><em>Bill of Resources (BOR)</em>: memakai total jam tiap produk jadi di sumber daya kritis (paling seimbang).</li>
  <li><em>Resource Profiles</em>: seperti <em>BOR</em>, tetapi dilengkapi <em>lead time offsetting</em> per minggu.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rekomendasi praktis: pabrik menengah cukup memulai dari <em>BOR</em>, lalu naik ke <em>Resource Profiles</em> bila <em>lead time</em> lintas minggu panjang.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa kelengkapan data <em>routing</em>. (2) Mulai dari metode sederhana di Excel. (3) Perbaiki akurasi tiap kuartal seiring matangnya data.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada metode <em>BOR</em>, <code>2</code> produk (<code>A: 0,5 jam</code>, <code>B: 1,2 jam</code>) masing-masing <code>200</code> dan <code>150</code> unit memberi total beban <code>100 + 180 = 280 jam</code>. Dibanding <em>CPOF</em> yang mengabaikan bauran (<em>mix</em>) produk, <em>BOR</em> menangkap lonjakan jam ketika Produk B lebih banyak terjual. Latihan: Jika bauran berubah jadi <code>150</code> A + <code>200</code> B, berapa jam beban baru? Jawaban: <code>75 + 240 = 315 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan tiga teknik <em>RCCP</em> standar industri.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.B dan menyiapkan dasar menuju Subbab 6.D. Merujuk Hopp & Spearman (2008) Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menggunakan <em>CPOF</em> rata-rata sederhana padahal proporsi produk mudah dan sulit berubah drastis setiap bulan.</p>

</details>

<details>
<summary><h3>D. Strategi Menyeimbangkan Overload Jangka Pendek</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.D menyusun urutan opsi tindakan paling murah dan cepat saat grafik <em>load report</em> berwarna merah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun urutan opsi tindakan paling murah dan cepat saat grafik <em>load report</em> berwarna merah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Opsi 1 (<em>Gratis</em>): ratakan beban (<em>pull ahead/push out</em>) ke minggu yang masih kosong.</li>
  <li>Opsi 2 (<em>Murah</em>): alihkan ke mesin alternatif yang setara (<em>alternate routing</em>).</li>
  <li>Opsi 3 (<em>Sedang</em>): tambah lembur terbatas atau <em>shift</em> akhir pekan.</li>
  <li>Opsi 4 (<em>Lebih mahal</em>): subkontrak ke vendor tepercaya atau negosiasi ulang jadwal kirim.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan ekonomi: selalu selesaikan opsi dari biaya tambahan terkecil ke terbesar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung biaya per jam ekstra tiap opsi. (2) Cek dampak ke kualitas (subkontrak baru butuh <em>IQC</em> ekstra). (3) Dokumentasikan batas waktu berakhirnya tindakan sementara.</p>

<h4>Contoh &amp; latihan</h4>
<p>Defisit <code>60 jam</code> dapat ditutup dengan lembur (<code>+Rp50.000/jam</code> = <code>Rp3 juta</code>) dibanding subkontrak luar (<code>+Rp120.000/jam</code> = <code>Rp7,2 juta</code>). Penghematan bersih <code>Rp4,2 juta</code> bila tidak melanggar batas jam kerja aman. Latihan: Jika hanya <code>40 jam</code> bisa dilemburkan dan sisanya <code>20 jam</code> disubkontrak, berapa total biaya ekstra? Jawaban: <code>(40 × 50.000) + (20 × 120.000) = Rp4,4 juta</code>.</p>

<h4>Batas Cakupan</h4>
<p>Hierarki solusi taktis penutup defisit <em>load report</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.C dan menyiapkan dasar menuju Subbab 6.E. Merujuk Hopp & Spearman (2008) Bab 16 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengandalkan lembur berlebih terus-menerus hingga kelelahan operator meningkatkan angka <em>scrap</em> dan cedera.</p>

</details>

<details>
<summary><h3>E. Menangani Underload: Mengisi Kapasitas Kosong Secara Cerdas</h3></summary>
<p><strong>Catatan:</strong> Subbab 6.E menunjukkan tindakan produktif ketika utilisasi suatu pusat kerja jatuh di bawah <code>65%</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan tindakan produktif ketika utilisasi suatu pusat kerja jatuh di bawah <code>65%</code>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Majukan jadwal <em>PM</em> dan pelatihan <em>multi-skill</em> operator ke minggu sepi.</li>
  <li>Lakukan <em>cross-training</em> operator untuk membantu pusat kerja lain yang sedang penuh.</li>
  <li>Gunakan untuk membuat <em>stock</em> pengaman produk <em>MTS</em> terlaris (bukan barang lambat laku!).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan disiplin: <strong>jangan</strong> memproduksi barang tanpa pembeli hanya agar mesin terlihat berjalan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Evaluasi penyebab <em>underload</em> (musiman vs tren penurunan permanen). (2) Alihkan tenaga kerja lebih ke pembersihan, <em>PM</em>, atau perbaikan <em>5S/SMED</em>. (3) Tinjau ulang kapasitas bila sepi berkepanjangan <code>&gt; 6 bulan</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada bulan sepi (<code>beban 220 jam</code> vs kapasitas <code>360 jam</code>, tersisa <code>140 jam</code>), pabrik memakai <code>40 jam</code> untuk <em>PM</em> mendalam dan <code>30 jam</code> pelatihan <em>SMED</em> yang memangkas waktu <em>setup</em> bulan depan sebesar <code>20%</code>. Latihan: Berapa sisa jam ruang untuk membangun stok produk <em>MTS</em> terlaris jika dibatasi maks <code>50 jam</code>? Jawaban: <code>50 jam</code> (sisa <code>20 jam</code> penyangga).</p>

<h4>Batas Cakupan</h4>
<p>Pemanfaatan bijak periode beban rendah (<em>underload</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.D dan menyiapkan dasar menuju Subbab 7.A. Merujuk Liker (2021) Prinsip 4 & 10.</p>

<h4>Kesalahan umum</h4>
<p>Memproduksi barang lambat laku saat mesin sepi hingga gudang penuh sesak dan kas mengering.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Kapasitas Tenaga Kerja dan Keseimbangan Lini</h2></summary>
<p><strong>Catatan:</strong> Bab 7 membedah topik <em>Kapasitas Tenaga Kerja dan Keseimbangan Lini</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Menghitung Kebutuhan Operator dari Takt Time</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.A mengaitkan laju permintaan pelanggan langsung dengan jumlah minimum operator pada jalur perakitan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengaitkan laju permintaan pelanggan langsung dengan jumlah minimum operator pada jalur perakitan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Takt time</em>: irama waktu maksimum per unit yang tersedia agar sesuai permintaan pelanggan.</li>
  <li>Jumlah operator teoretis = total isi kerja (<em>total work content</em>) ÷ <em>takt time</em>.</li>
  <li>Pembulatan selalu dilakukan <strong>ke atas</strong> (<em>ceiling</em>) agar permintaan terpenuhi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus <em>Takt Time</em> (dengan permintaan $D &gt; 0$): $$TT = \frac{T_{\text{tersedia}}}{D}, \quad N_{\min} = \left\lceil \frac{\sum t_i}{TT} \right\rceil$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung jam bersih tersedia per <em>shift</em>. (2) Bagi dengan permintaan pelanggan per <em>shift</em>. (3) Bagi total waktu kerja produk dengan <em>takt time</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Waktu bersih <code>450 menit/shift</code>, permintaan <code>150 unit/shift</code> -> <code>TT = 450 / 150 = 3,0 menit/unit</code>. Jika total isi kerja <code>13,5 menit</code>, maka <code>N_min = ceil(13,5 / 3,0) = ceil(4,5) = 5</code> operator. Latihan: Jika permintaan naik jadi <code>225 unit/shift</code>, berapa <em>takt time</em> baru? Jawaban: <code>450 / 225 = 2,0 menit/unit</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan <em>takt time</em> dan kebutuhan tenaga kerja minimum.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 6.E dan menyiapkan dasar menuju Subbab 7.B. Merujuk Liker (2021) Prinsip 4 dan Groover (2019).</p>

<h4>Kesalahan umum</h4>
<p>Memaksa <code>4</code> operator mengerjakan <code>13,5 menit</code> beban pada <em>takt</em> <code>3 menit</code> (hanya tersedia <code>12 menit</code>!).</p>

</details>

<details>
<summary><h3>B. Efisiensi Keseimbangan Lini (Line Balancing Efficiency)</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.B mengukur seberapa merata beban kerja dibagi di antara seluruh operator dalam satu lini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur seberapa merata beban kerja dibagi di antara seluruh operator dalam satu lini.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Operator dengan waktu siklus paling panjang menentukan kecepatan seluruh lini (<em>cycle time</em> aktual).</li>
  <li>Selisih terhadap operator lain adalah waktu tunggu (<em>balance loss/idle time</em>).</li>
  <li>Target keseimbangan sehat umumnya <code>&gt;= 85%</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Efisiensi lini ($N$ operator, $CT_{\max} &gt; 0$): $$E_{\text{line}} = \frac{\sum t_i}{N \times CT_{\max}} \times 100\%$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ukur waktu tiap stasiun kerja. (2) Pindahkan elemen kerja kecil dari stasiun terberat ke stasiun teringan. (3) Hitung ulang <em>line efficiency</em> dan gambarkan grafik <em>Yamazumi</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <code>5</code> operator dan total isi kerja <code>13,5 menit</code>, jika stasiun terberat adalah <code>3,0 menit</code>, maka <code>E_line = 13,5 / (5 × 3,0) = 90,0%</code> (<code>balance loss = 10%</code>). Latihan: Jika salah bagi sehingga <code>CT_max = 3,6 menit</code>, berapa efisiensi lini barunya? Jawaban: <code>13,5 / (5 × 3,6) = 75,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengukuran dan perbaikan <em>line balancing</em> dasar.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.A dan menyiapkan dasar menuju Subbab 7.C. Merujuk Groover (2019) Bab 15 dan Liker (2021).</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan <code>1</code> stasiun kewalahan di <code>110%</code> beban sementara stasiun sebelah menunggu santai di <code>60%</code>.</p>

</details>

<details>
<summary><h3>C. Mengatur Multi-Machine Tending (1 Operator Beberapa Mesin)</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.C menghitung berapa banyak mesin otomatis yang sanggup dipegang aman oleh <code>1</code> operator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung berapa banyak mesin otomatis yang sanggup dipegang aman oleh <code>1</code> operator.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Saat mesin CNC bekerja otomatis (<em>run time</em>), operator bebas berjalan memuat mesin sebelahnya (<em>load/unload</em>).</li>
  <li>Jumlah mesin maksimum dibatasi oleh <code>rasio total siklus / waktu manual operator</code>.</li>
  <li>Menambahkan terlalu banyak mesin justru memicu mesin sering menunggu operator (<em>interference loss</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Batas praktis sederhana ($t_{\text{manual}} + t_{\text{jalan}} &gt; 0$): $$M_{\max} = \left\lfloor \frac{t_{\text{mesin}} + t_{\text{manual}}}{t_{\text{manual}} + t_{\text{jalan}}} \right\rfloor$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pisahkan waktu kerja manual, jalan kaki, dan waktu mesin jalan otomatis. (2) Hitung jumlah mesin optimal. (3) Uji coba di lantai kerja untuk mengecek stres operator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Waktu mesin otomatis <code>6 menit</code>, kerja manual <code>1,5 menit</code>, dan jalan antar mesin <code>0,5 menit</code>. Maka <code>M_max = floor((6 + 1,5) / (1,5 + 0,5)) = floor(3,75) = 3</code> mesin per operator. Latihan: Jika <code>t_mesin</code> naik menjadi <code>8,5 menit</code>, berapa mesin yang sanggup ditangani <code>1</code> operator? Jawaban: <code>floor(10 / 2) = 5</code> mesin.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan rasio <em>man-machine</em> untuk pusat kerja otomatis.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.B dan menyiapkan dasar menuju Subbab 7.D. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Menugaskan <code>1</code> operator mengawasi terlalu banyak mesin hingga semua mesin sering berhenti menunggu dibongkar.</p>

</details>

<details>
<summary><h3>D. Pengaruh Absensi, Cuti, dan Operator Baru Terhadap Kapasitas</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.D memastikan rencana kapasitas tenaga kerja tidak hancur ketika beberapa pekerja tidak hadir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan rencana kapasitas tenaga kerja tidak hancur ketika beberapa pekerja tidak hadir.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Rata-rata tingkat absensi industri (sakit/cuti/izin) berkisar <code>3–6%</code>.</li>
  <li>Operator baru (Level <code>1</code>) biasanya baru mencapai kecepatan <code>60–75%</code> standar.</li>
  <li>Gunakan <em>float pool</em> (operator <em>multi-skill</em>) untuk menutup bolong harian.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kapasitas tenaga kerja bersih: $$L_{\text{eff}} = N_{\text{terdaftar}} \times (1 - r_{\text{absen}}) \times h_{\text{bersih}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Lacak angka absensi aktual per departemen selama <code>12 bulan</code>. (2) Masukkan ke perhitungan <em>RCCP</em> tenaga kerja. (3) Perluas <em>skill matrix</em> untuk mencegah stasiun kritis kosong.</p>

<h4>Contoh &amp; latihan</h4>
<p>Tim memiliki <code>20</code> operator terdaftar, <code>absensi 5%</code> (<code>1</code> orang/hari rata-rata), dan <code>7,25 jam</code> bersih/hari. Kapasitas efektif harian adalah <code>20 × 0,95 × 7,25 = 137,75 jam-orang</code> (bukan <code>145 jam</code>). Latihan: Berapa jam kurang per minggu (<code>5 hari</code>) bila absensi melonjak ke <code>10%</code>? Jawaban: <code>(145 - 130,5) × 5 = 72,5 jam/minggu</code>.</p>

<h4>Batas Cakupan</h4>
<p>Koreksi kapasitas tenaga kerja akibat ketidakhadiran dan <em>skill</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.C dan menyiapkan dasar menuju Subbab 7.E. Merujuk Hopp & Spearman (2008) Bab 11 & 16.</p>

<h4>Kesalahan umum</h4>
<p>Menyusun rencana produksi dengan asumsi seluruh <code>100%</code> operator selalu hadir sehat sepanjang tahun.</p>

</details>

<details>
<summary><h3>E. Strategi Tenaga Kerja: Chase, Level, dan Hybrid</h3></summary>
<p><strong>Catatan:</strong> Subbab 7.E membandingkan tiga cara mengatur jumlah orang menghadapi permintaan musiman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan tiga cara mengatur jumlah orang menghadapi permintaan musiman.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Chase strategy</em>: jumlah orang naik-turun mengikuti pesanan (stok rendah, biaya rekrut/latih tinggi).</li>
  <li><em>Level strategy</em>: jumlah orang tetap stabil sepanjang tahun (stok menumpuk di bulan sepi untuk dipakai saat puncak).</li>
  <li><em>Hybrid</em>: tim inti tetap + lembur atau tenaga kontrak terlatih khusus musim puncak.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pertimbangan utama: <em>chase</em> cocok untuk kerja berketrampilan rendah; <em>level/hybrid</em> lebih baik untuk kerja presisi tinggi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Plot permintaan bulanan <code>12 bulan</code>. (2) Bandingkan biaya lembur vs biaya simpan stok vs biaya rekrutmen. (3) Pilih kombinasi yang menjaga mutu dan moral tim.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika permintaan <code>1.000</code> unit di bulan normal dan <code>1.400</code> di musim puncak, memakai <code>level</code> stabil <code>1.100</code> unit memerlukan penyimpanan stok awal sebelum puncak, sedangkan <code>hybrid</code> memakai <code>1.000</code> tetap + lembur <code>400</code> unit di puncak. Latihan: Berapa persen kenaikan puncak terhadap bulan normal? Jawaban: <code>(1.400 - 1.000) / 1.000 = 40,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pilihan strategi agregat kapasitas tenaga kerja tahunan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.D dan menyiapkan dasar menuju Subbab 8.A. Merujuk Hopp & Spearman (2008) Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Memecat operator terampil saat bulan sepi lalu kesulitan merekrut ulang saat musim puncak datang.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Mengenali Bottleneck dan Kendala Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab 8 membedah topik <em>Mengenali Bottleneck dan Kendala Sistem</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Definisi Bottleneck Sejati vs Stasiun yang Sekadar Sibuk</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.A membedakan kendala nyata pembatas output pabrik dari mesin yang sibuk karena manajemen buruk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kendala nyata pembatas output pabrik dari mesin yang sibuk karena manajemen buruk.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Bottleneck</em> (kendala kapasitas): sumber daya yang kapasitasnya paling kecil dibanding beban permintaan total (<code>Load &gt;= Capacity</code>).</li>
  <li>Ciri visual di lantai pabrik: tumpukan <em>WIP</em> <strong>paling besar selalu menumpuk di depannya</strong>, sementara stasiun di belakangnya sering menganggur menunggu.</li>
  <li>Menambah kecepatan stasiun non-<em>bottleneck</em> tidak menambah hasil akhir pabrik satu unit pun.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip emas: output seluruh pabrik sama persis dengan output <em>bottleneck</em>-nya.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa <code>load report</code> untuk utilisasi tertinggi. (2) Turun ke lantai pabrik melihat lokasi antrean <em>WIP</em> terpanjang. (3) Verifikasi keduanya cocok sebelum bertindak.</p>

<h4>Contoh &amp; latihan</h4>
<p>Empat proses: Potong (<code>120 unit/hari</code>), Bubut (<code>80 unit/hari</code>), Cat (<code>100 unit/hari</code>), Rakit (<code>110 unit/hari</code>). Meskipun Bubut sibuk <code>100%</code>, output pabrik tetap tertahan di <code>80 unit/hari</code>. Latihan: Jika Cat dipercepat jadi <code>150 unit/hari</code>, berapa output pabrik baru? Jawaban: tetap <code>80 unit/hari</code>.</p>

<h4>Batas Cakupan</h4>
<p>Identifikasi akurat <em>bottleneck</em> fisik dari data dan lapangan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.E dan menyiapkan dasar menuju Subbab 8.B. Merujuk Hopp & Spearman (2008) Bab 7 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Membeli mesin baru pada stasiun awal yang bukan <em>bottleneck</em> sehingga tumpukan <em>WIP</em> di depan <em>bottleneck</em> makin tinggi.</p>

</details>

<details>
<summary><h3>B. Floating Bottleneck: Kendala yang Berpindah Akibat Bauran Produk</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.B menjelaskan mengapa bulan ini mesin A menjadi kendala, tetapi bulan depan berpindah ke mesin B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa bulan ini mesin A menjadi kendala, tetapi bulan depan berpindah ke mesin B.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Produk berbeda memakai jam mesin berbeda di tiap stasiun.</li>
  <li>Perubahan <em>product mix</em> (mis. pesanan model besar naik) menggeser utilisasi tertinggi ke mesin lain.</li>
  <li>Pabrik <em>batch/job shop</em> sangat sering mengalami <em>floating bottleneck</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Risiko salah fokus: perbaikan hanya pada satu mesin statis bisa jadi tidak relevan saat bauran pesanan berganti.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jalankan <em>load report</em> mingguan berbasis bauran <em>MPS</em> terkini. (2) Pantau <code>2–3</code> mesin paling dekat batas <code>85–95%</code> (<em>near-bottleneck</em>). (3) Siapkan fleksibilitas operator di antara ketiganya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bulan 1 (dominan Produk A): CNC <code>98%</code>, Las <code>70%</code> (<em>bottleneck</em>: CNC). Bulan 2 (dominan Produk B): CNC <code>72%</code>, Las <code>96%</code> (<em>bottleneck</em> berpindah ke Las!). Latihan: Mesin mana saja yang wajib dipantau ketat setiap minggu? Jawaban: baik CNC maupun Las (<em>top 2 constraints</em>).</p>

<h4>Batas Cakupan</h4>
<p>Fenomena perpindahan kendala akibat perubahan <em>product mix</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.A dan menyiapkan dasar menuju Subbab 8.C. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menganggap satu mesin tertentu sebagai <em>bottleneck</em> abadi tanpa pernah mengecek ulang bauran pesanan.</p>

</details>

<details>
<summary><h3>C. Nilai Waktu di Bottleneck vs Non-Bottleneck</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.C menjelaskan konsep terkenal bahwa <code>1 jam</code> hilang di <em>bottleneck</em> sama dengan <code>1 jam</code> hilang di seluruh pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan konsep terkenal bahwa <code>1 jam</code> hilang di <em>bottleneck</em> sama dengan <code>1 jam</code> hilang di seluruh pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kehilangan <code>1 jam</code> di non-<em>bottleneck</em> bisa dikejar dari ruang cadangannya (dampak = <code>Rp0</code>).</li>
  <li>Kehilangan <code>1 jam</code> di <em>bottleneck</em> secara permanen memotong penjualan/output pabrik hari itu.</li>
  <li>Karena itu, <em>PM</em>, inspeksi mutu, dan <em>setup</em> di <em>bottleneck</em> harus mendapat prioritas tertinggi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Nilai ekonomi jam <em>bottleneck</em>: setara total <strong>margin kontribusi per jam</strong> seluruh pabrik (bukan sekadar upah operator mesin itu).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung margin kontribusi (<code>Harga - Biaya Bahan</code>) per jam <em>bottleneck</em>. (2) Pastikan bahan baku yang masuk <em>bottleneck</em> sudah lolos cek mutu (<em>jangan buang waktu memproses barang cacat!</em>). (3) Lindungi jam istirahat <em>bottleneck</em> dengan operator pengganti (<em>relief operator</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Lini pabrik menghasilkan margin <code>Rp10 juta/jam</code> lewat mesin <em>bottleneck</em>. Jika <code>1</code> operator istirahat makan <code>30 menit</code> tanpa pengganti sehingga mesin mati, kerugian output hari itu adalah <code>0,5 × 10 = Rp5 juta</code> (berulang <code>Rp100 juta/bulan</code>!). Latihan: Jika biaya gaji <code>1</code> operator pengganti hanya <code>Rp5 juta/bulan</code>, apakah layak? Jawaban: sangat layak (<code>20×</code> rasio manfaat).</p>

<h4>Batas Cakupan</h4>
<p>Valuasi ekonomi waktu pada stasiun kendala.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.B dan menyiapkan dasar menuju Subbab 8.D. Merujuk Hopp & Spearman (2008) Bab 7 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Menempatkan inspeksi mutu <strong>setelah</strong> mesin <em>bottleneck</em> sehingga mesin berharga itu membuang waktu mengerjakan bahan cacat.</p>

</details>

<details>
<summary><h3>D. Mendeteksi Bottleneck Tersembunyi: Non-Fisik & Kebijakan</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.D menyadari bahwa kendala terbesar pabrik terkadang bukan mesin, melainkan aturan kerja lambat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyadari bahwa kendala terbesar pabrik terkadang bukan mesin, melainkan aturan kerja lambat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Contoh kendala kebijakan: antrean tanda tangan persetujuan desain <code>5 hari</code>, aturan ukuran <em>batch</em> terlalu kaku, atau jadwal pengadaan lambat.</li>
  <li>Contoh kendala tenaga kerja: hanya <code>1</code> inspektur berlisensi untuk menyetujui seluruh <em>lot</em>.</li>
  <li>Membuka kendala kebijakan sering berbiaya <strong>nol rupiah</strong>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan perbaikan: cari kendala non-fisik terlebih dahulu sebelum mengajukan anggaran pembelian mesin.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Lacak perjalanan penuh <em>order-to-delivery</em> (Buku 01). (2) Tandai antrean terlama di area kantor/gudang/QC. (3) Sederhanakan batas otorisasi dan aturan <em>batch</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pesanan sering tertahan <code>4 hari</code> di depan meja QC bukan karena lama menguji (<code>15 menit</code>), melainkan karena prosedur mewajibkan tanda tangan <code>1</code> manajer yang sering dinas luar. Mendelegasikan ke supervisor QC langsung menghapus <code>4 hari</code> tunggu. Latihan: Berapa persen waktu proses nyata (<code>0,25 jam</code>) dibanding total tunggu (<code>96 jam</code>)? Jawaban: <code>0,25 / 96 = 0,26%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Identifikasi <em>policy bottleneck</em> di luar mesin fisik.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.C dan menyiapkan dasar menuju Subbab 8.E. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menumpuk aturan birokrasi persetujuan di jalur kritis produksi.</p>

</details>

<details>
<summary><h3>E. Mengukur Dampak Satu Perbaikan di Bottleneck</h3></summary>
<p><strong>Catatan:</strong> Subbab 8.E menghitung peningkatan output pabrik penuh hanya dari tambahan kecil kecepatan di stasiun kendala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung peningkatan output pabrik penuh hanya dari tambahan kecil kecepatan di stasiun kendala.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jika <em>bottleneck</em> dipercepat <code>10%</code>, seluruh output pabrik ikut naik <code>10%</code> hingga menyentuh kendala berikutnya.</li>
  <li>Gunakan peningkatan throughput × margin kontribusi untuk membuktikan <em>ROI</em> proyek perbaikan.</li>
  <li>Selalu cek di mana kendala baru akan muncul setelah kendala pertama dinaikkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Batas kenaikan: $$TH_{\text{baru}} = \min(C_{\text{bottleneck baru}}, C_{\text{terdekat berikutnya}})$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung selisih output per hari. (2) Kalikan dengan hari kerja dan margin per unit. (3) Bandingkan dengan biaya alat/perbaikan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin <em>bottleneck</em> naik dari <code>80</code> menjadi <code>92 unit/hari</code> (<code>+12 unit</code>, <code>+15%</code>), sementara stasiun berikutnya berkapasitas <code>100 unit/hari</code>. Output pabrik langsung naik <code>12 unit/hari</code> penuh! Dengan margin <code>Rp100.000/unit</code>, tambahan laba kotor mencapai <code>Rp1,2 juta/hari</code> (<code>Rp300 juta/tahun</code>). Latihan: Bagaimana jika kapasitas <em>bottleneck</em> dinaikkan jadi <code>110 unit/hari</code>? Jawaban: output pabrik tertahan pada <code>100 unit/hari</code> (kendala berpindah!).</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan nilai bisnis peningkatan kapasitas <em>bottleneck</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.D dan menyiapkan dasar menuju Subbab 9.A. Merujuk Hopp & Spearman (2008) Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung proyeksi keuntungan tanpa memperhatikan kapasitas stasiun terdekat berikutnya.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Pengantar Theory of Constraints (TOC), Lima Langkah Fokus</h2></summary>
<p><strong>Catatan:</strong> Bab 9 membedah topik <em>Pengantar Theory of Constraints (TOC), Lima Langkah Fokus</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Lima Langkah Fokus TOC untuk Mengelola Kendala</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.A memperkenalkan kerangka sistematis Goldratt untuk terus menaikkan output pabrik secara berurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan kerangka sistematis Goldratt untuk terus menaikkan output pabrik secara berurutan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>(1) <em>Identify</em>: temukan kendala utama sistem.</li>
  <li>(2) <em>Exploit</em>: peras seluruh kapasitas kendala yang ada sekarang tanpa buang waktu (<code>no idle, no defect</code>).</li>
  <li>(3) <em>Subordinate</em>: selaraskan seluruh stasiun lain agar melayani irama kendala (jangan membanjiri).</li>
  <li>(4) <em>Elevate</em>: bila masih kurang, tambah kapasitas kendala (beli mesin/shift baru).</li>
  <li>(5) <em>Repeat</em>: jika kendala berpindah, ulangi dari Langkah 1 (hindari inersia).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip hemat modal: Langkah 2 (<em>Exploit</em>) dan 3 (<em>Subordinate</em>) hampir selalu jauh lebih murah daripada Langkah 4 (<em>Elevate</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Urutkan rencana kerja mengikuti 5 langkah baku. (2) Jangan melompat ke pembelian mesin (Langkah 4) sebelum Langkah 2 & 3 tuntas. (3) Evaluasi ulang setelah kendala teratasi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Melalui Langkah 2 (<em>relief operator</em> + <em>QC</em> di depan kendala), kapasitas naik <code>15%</code> dengan biaya <code>Rp15 juta</code>, menghindari pembelian mesin baru <code>Rp800 juta</code> (Langkah 4). Latihan: Berapa rasio penghematan modal (<code>800 / 15</code>)? Jawaban: <code>53,3×</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penerapan lima langkah fokus <em>Theory of Constraints</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 8.E dan menyiapkan dasar menuju Subbab 9.B. Merujuk Hopp & Spearman (2008) Bab 7 & 14.</p>

<h4>Kesalahan umum</h4>
<p>Langsung melompat membeli mesin tambahan setiap kali ada antrean tanpa membersihkan pemborosan di kendala.</p>

</details>

<details>
<summary><h3>B. Exploit Bottleneck: Maksimalkan Setiap Menit Berharga</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.B menerapkan taktik praktis agar mesin kendala tidak pernah menganggur, menunggu, atau membuat barang cacat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan taktik praktis agar mesin kendala tidak pernah menganggur, menunggu, atau membuat barang cacat.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jangan biarkan <em>bottleneck</em> berhenti saat istirahat makan (<em>staggered breaks</em>).</li>
  <li>Siapkan bahan baku dan perkakas <em>setup</em> di samping mesin sebelum <em>batch</em> lama selesai.</li>
  <li>Pastikan inspeksi mutu <em>IQC/IPQC</em> dilakukan <strong>sebelum</strong> barang masuk <em>bottleneck</em>.</li>
  <li>Prioritaskan <em>PM</em> dan perbaikan tercepat (<em>pit-stop mentality</em>) untuk kendala.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ukuran keberhasilan <em>Exploit</em>: <code>OEE</code> pada <em>bottleneck</em> naik tajam menuju <code>&gt;= 80–85%</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Catat semua menit berhenti <em>bottleneck</em> selama <code>1 minggu</code>. (2) Tutup <code>3</code> alasan henti terbesar satu per satu. (3) Pantau kenaikan output harian langsung.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebelumnya <em>bottleneck</em> kehilangan <code>45 mnt</code> istirahat, <code>20 mnt</code> mencari alat <em>setup</em>, dan <code>15 mnt</code> menunggu bahan (<code>total 80 mnt/shift</code>). Menutup ketiganya memulihkan <code>80 mnt</code> dari <code>450 mnt</code> (<code>+17,8%</code> output!). Latihan: Jika laju mesin <code>10 unit/jam</code>, berapa tambahan output per <em>shift</em>? Jawaban: <code>(80 / 60) × 10 ≈ 13,3 unit/shift</code>.</p>

<h4>Batas Cakupan</h4>
<p>Taktik operasional langkah kedua <em>TOC</em> (<em>Exploit</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.A dan menyiapkan dasar menuju Subbab 9.C. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Membiarkan operator <em>bottleneck</em> berjalan jauh ke gudang mengambil bahan baku sendiri.</p>

</details>

<details>
<summary><h3>C. Subordinate: Menahan Stasiun Awal Agar Tidak Membanjiri Lantai</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.C menjelaskan mengapa stasiun cepat di hulu sengaja harus berhenti saat penyangga <em>bottleneck</em> sudah penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa stasiun cepat di hulu sengaja harus berhenti saat penyangga <em>bottleneck</em> sudah penuh.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memaksa stasiun awal jalan terus hanya menumpuk <em>WIP</em> tanpa menaikkan penjualan.</li>
  <li>Penumpukan <em>WIP</em> membuat jadwal kacau, ruang sempit, dan waktu tunggu membengkak.</li>
  <li>Seluruh pabrik wajib bernapas mengikuti kecepatan <em>bottleneck</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan kendali: jika <em>buffer</em> di depan kendala sudah <code>100%</code>, hentikan pelepasan material baru di hulu (<em>tie the rope</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tetapkan ukuran maksimum <em>WIP</em> di depan <em>bottleneck</em> (mis. <code>2 hari</code> kerja). (2) Gunakan waktu senggang stasiun hulu untuk <em>PM</em>, <em>5S</em>, atau membantu <em>bottleneck</em>. (3) Jelaskan alasannya agar manajer tak panik melihat mesin non-<em>bottleneck</em> diam.</p>

<h4>Contoh &amp; latihan</h4>
<p>Stasiun Potong mampu <code>120 unit/hari</code>, sedangkan <em>bottleneck</em> Las hanya <code>80 unit/hari</code>. Jika Potong dipaksa jalan penuh selama <code>5 hari</code>, menumpuk <code>200 unit</code> <em>WIP</em> berlebih (<code>(120-80) × 5</code>). Latihan: Berapa hari kerja <em>WIP</em> berlebih tersebut bagi Las? Jawaban: <code>200 / 80 = 2,5 hari</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penerapan prinsip <em>Subordinate</em> pada sistem non-kendala.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.B dan menyiapkan dasar menuju Subbab 9.D. Merujuk Hopp & Spearman (2008) Bab 10 & 14.</p>

<h4>Kesalahan umum</h4>
<p>Memberi bonus efisiensi tinggi kepada operator stasiun awal yang justru membanjiri <em>bottleneck</em> dengan stok.</p>

</details>

<details>
<summary><h3>D. Konsep Drum-Buffer-Rope (DBR) Secara Sederhana</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.D memahami mekanisme pengatur irama produksi berbasis kendala yang sangat ringkas dan visual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami mekanisme pengatur irama produksi berbasis kendala yang sangat ringkas dan visual.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Drum</em> (genderang): jadwal irama <em>bottleneck</em> yang menentukan tempo seluruh pabrik.</li>
  <li><em>Buffer</em> (penyangga waktu): stok pengaman kecil tepat di depan <em>bottleneck</em> agar tak pernah kelaparan bahan akibat gangguan kecil di hulu.</li>
  <li><em>Rope</em> (tali): sinyal pelepasan bahan baku di pintu masuk awal agar tepat seirama dengan <em>Drum</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Perbedaan dengan <em>MRP</em> dorong penuh: <em>DBR</em> membatasi jumlah <em>WIP</em> di lantai secara fisik sehingga <em>lead time</em> pendek dan stabil.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tetapkan jadwal harian pada <em>Drum</em>. (2) Ukur <em>buffer</em> dalam satuan jam/hari (mis. <code>8 jam</code> stok di depan <em>Drum</em>). (3) Lepaskan bahan di hulu tepat <code>buffer time</code> sebelum jadwal <em>Drum</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <em>buffer</em> <code>8 jam</code> di depan <em>bottleneck</em> (<code>10 unit/jam</code> = <code>80 unit</code>), jika mesin potong di hulu rusak <code>3 jam</code>, <em>bottleneck</em> tetap berjalan mulus <code>100%</code> memakai stok penyangga. Latihan: Berapa jam sisa penyangga saat mesin potong kembali menyala? Jawaban: <code>8 - 3 = 5 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penjelasan intuitif metode kendali <em>Drum-Buffer-Rope</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.C dan menyiapkan dasar menuju Subbab 9.E. Merujuk Hopp & Spearman (2008) Bab 14.</p>

<h4>Kesalahan umum</h4>
<p>Membangun <em>buffer</em> raksasa di depan setiap stasiun alih-alih hanya di depan <em>bottleneck</em> dan area kirim.</p>

</details>

<details>
<summary><h3>E. Elevate: Kapan Saatnya Benar-Benar Membeli Mesin Baru</h3></summary>
<p><strong>Catatan:</strong> Subbab 9.E menetapkan syarat obyektif sebelum mengeluarkan belanja modal besar untuk memperbesar kendala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan syarat obyektif sebelum mengeluarkan belanja modal besar untuk memperbesar kendala.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Syarat 1: <em>OEE bottleneck</em> sudah dioptimalkan (<code>Exploit</code> & <code>Subordinate</code> sudah berjalan).</li>
  <li>Syarat 2: permintaan jangka panjang terbukti konsisten melebihi kapasitas (<code>&gt; 12 bulan</code>).</li>
  <li>Syarat 3: opsi lembur/subkontrak tidak lagi ekonomis dibanding pembelian mesin.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Analisis <em>payback</em>: bandingkan harga mesin terhadap kenaikan margin bersih tahunan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan <em>bottleneck</em> baru berikutnya siap menampung kenaikan aliran. (2) Hitung biaya penuh (instalasi, listrik, operator, perawatan). (3) Ajukan persetujuan bertahap.</p>

<h4>Contoh &amp; latihan</h4>
<p>Setelah Langkah 2 menaikkan output ke <code>92 unit/hari</code>, permintaan tetap <code>120 unit/hari</code>. Menambah <code>1</code> mesin bekas terawat (<code>Rp900 juta</code>) menghasilkan tambahan <code>28 unit/hari</code> × <code>Rp150.000</code> margin = <code>Rp4,2 juta/hari</code> (<code>~Rp1,05 miliar/tahun</code>). Latihan: Berapa bulan <em>payback</em> mesin tersebut? Jawaban: <code>(900 / 1.050) × 12 ≈ 10,3 bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Kriteria keputusan investasi <em>Elevate</em> dalam <em>TOC</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.D dan menyiapkan dasar menuju Subbab 10.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Membeli mesin baru termahal di katalog padahal <em>bottleneck</em> lama masih memiliki <code>OEE</code> <code>55%</code>.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Kapasitas Taktis Jangka Pendek (Hari hingga Minggu)</h2></summary>
<p><strong>Catatan:</strong> Bab 10 membedah topik <em>Kapasitas Taktis Jangka Pendek (Hari hingga Minggu)</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Pengaturan Lembur Terarah Tanpa Kelelahan Kronis</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.A menggunakan lembur secara efektif untuk lonjakan pendek tanpa menjatuhkan mutu dan keselamatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan lembur secara efektif untuk lonjakan pendek tanpa menjatuhkan mutu dan keselamatan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Fokuskan lembur <strong>hanya pada stasiun</strong> <strong><em>bottleneck</strong></em> (bukan seluruh pabrik).</li>
  <li>Batasi jam lembur sesuai regulasi ketenagakerjaan dan batas aman kelelahan.</li>
  <li>Pantau tren <em>scrap</em> dan absensi: bila naik drastis, lembur sudah melewati titik efektif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Batas produktivitas: riset operasional menunjukkan lembur berulang <code>&gt; 10–15 jam/minggu</code> menurunkan kecepatan kerja dan menaikkan cacat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jadwalkan lembur minimal <code>3 hari</code> sebelumnya agar operator bisa mengatur keluarga. (2) Beri istirahat cukup sebelum sesi lembur. (3) Catat biaya premi lembur terpisah per <em>WO</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Daripada melemburkan <code>40</code> orang pabrik (<code>Rp16 juta/hari</code>), melemburkan hanya <code>6</code> operator <em>bottleneck</em> dan <code>2</code> logistik (<code>Rp3,2 juta/hari</code>) sudah menaikkan output akhir sama besarnya! Latihan: Berapa persen penghematan biaya lembur? Jawaban: <code>(16 - 3,2) / 16 = 80,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penggunaan lembur terfokus pada kendala produksi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 9.E dan menyiapkan dasar menuju Subbab 10.B. Merujuk Hopp & Spearman (2008) Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Membuka lembur merata untuk seluruh departemen padahal hanya <code>1</code> mesin yang penuh.</p>

</details>

<details>
<summary><h3>B. Menambah Shift Malam atau Shift Akhir Pekan</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.B membandingkan keuntungan penambahan <em>shift</em> vs lembur terus-menerus saat permintaan bertahan tinggi <code>2–6 bulan</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan keuntungan penambahan <em>shift</em> vs lembur terus-menerus saat permintaan bertahan tinggi <code>2–6 bulan</code>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Menambah <em>shift</em> menurunkan biaya premi per jam dibanding lembur kronis.</li>
  <li>Memanfaatkan mesin mahal secara penuh (<em>fixed cost</em> tersebar ke lebih banyak unit).</li>
  <li>Tantangan: butuh pengawas tambahan, logistik gudang, dan <em>handover</em> rapi antar <em>shift</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Titik pindah: bila lembur terus-menerus melampaui <code>~25–30%</code> kapasitas <code>1 shift</code>, <em>shift</em> kedua sering lebih murah dan sehat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung biaya tetap tambahan (tunjangan <em>shift</em>, listrik, pengawas). (2) Pastikan pasokan bahan baku mampu mengimbangi. (3) Siapkan operator <em>multi-skill</em> sebagai inti <em>shift</em> baru.</p>

<h4>Contoh &amp; latihan</h4>
<p>Operasi <code>1 shift</code> = <code>160 jam/bulan</code> (maks lembur <code>+40 jam</code> = <code>200 jam</code>). Menambah <code>shift 2</code> langsung membuka kapasitas bersih hingga <code>320 jam/bulan</code> (<code>+60%</code> di atas kapasitas maksimum lembur <code>1 shift</code>). Latihan: Berapa persen kenaikan dari <code>160</code> ke <code>320 jam</code>? Jawaban: <code>+100,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perbandingan ekonomi lembur vs penambahan <em>shift</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.A dan menyiapkan dasar menuju Subbab 10.C. Merujuk Groover (2019) dan Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Membuka <em>shift</em> kedua tanpa menyiapkan <em>shift</em> pemeliharaan dan pengawas berpengalaman.</p>

</details>

<details>
<summary><h3>C. Subkontrak Sementara (Outsourcing Kapasitas)</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.C memakai pemasok luar sebagai katup pelepas saat beban melebihi kemampuan seluruh <em>shift</em> internal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai pemasok luar sebagai katup pelepas saat beban melebihi kemampuan seluruh <em>shift</em> internal.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Prioritaskan memindahkan produk ber-nilai tambah rendah atau standar ke subkontraktor.</li>
  <li>Jaga produk rahasia desain/toleransi sangat ketat tetap dikerjakan di dalam pabrik.</li>
  <li>Wajib siapkan inspeksi masuk (<em>IQC</em>) ekstra ketat pada <em>lot</em> awal vendor.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan kendali: selalu ikat kontrak dengan <em>SLA</em> mutu, jadwal kirim, dan kepemilikan <em>tooling</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Verifikasi kapasitas dan mutu vendor sebelum puncak datang. (2) Kirim gambar rilis terbaru lengkap. (3) Evaluasi biaya total (<em>harga vendor + ongkos kirim + IQC</em>).</p>

<h4>Contoh &amp; latihan</h4>
<p>Biaya internal <code>Rp40.000</code>/unit; subkontrak <code>Rp48.000</code>/unit (lebih mahal <code>+Rp8.000</code>). Namun bila margin produk <code>Rp35.000</code>/unit, subkontrak tetap memberi laba bersih <code>Rp27.000</code>/unit dibanding menolak pesanan (<code>Rp0</code>). Latihan: Berapa total laba tambahan untuk <code>500</code> unit yang disubkontrakkan? Jawaban: <code>500 × 27.000 = Rp13,5 juta</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penggunaan subkontrak kapasitas jangka pendek secara menguntungkan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.B dan menyiapkan dasar menuju Subbab 10.D. Merujuk Hopp & Spearman (2008) Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Mengirim pekerjaan kritis ke subkontraktor tanpa pernah mengaudit kemampuan pengukurannya.</p>

</details>

<details>
<summary><h3>D. Alternate Routing dan Split Batch Saat Darurat</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.D memanfaatkan fleksibilitas rute alternatif untuk memecah antrean panjang di satu mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan fleksibilitas rute alternatif untuk memecah antrean panjang di satu mesin.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Alternate routing</em>: memindahkan pekerjaan ke mesin generasi lama atau ukuran sedikit lebih besar yang sedang kosong.</li>
  <li><em>Split batch</em>: memecah <em>batch</em> <code>1.000</code> unit menjadi <code>2 × 500</code> agar sebagian bisa segera lanjut ke perakitan.</li>
  <li>Catat perbedaan waktu siklus dan biaya di <em>routing</em> alternatif.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Trade-off <em>split batch</em>: menambah <code>1</code> kali <em>setup</em>, namun memangkas waktu tunggu pengiriman pertama secara drastis.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Dokumentasikan daftar mesin cadangan yang sah secara mutu. (2) Evaluasi apakah tambahan biaya <em>setup</em> sepadan dengan penghematan denda telat. (3) Validasi <em>first-piece</em> saat pindah mesin.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pesanan <code>600</code> unit (<code>0,2 jam/unit</code> = <code>120 jam</code>) bila dipecah ke <code>2</code> mesin paralel (<code>masing-masing 300 unit = 60 jam</code> + <code>setup 2 jam</code>) selesai dalam <code>62 jam</code>, bukan <code>120 jam</code>. Latihan: Berapa jam lebih cepat selesai pesanan tersebut? Jawaban: <code>120 - 62 = 58 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Teknik taktis pemecahan <em>batch</em> dan pengalihan rute.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.C dan menyiapkan dasar menuju Subbab 10.E. Merujuk Hopp & Spearman (2008) Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Memindahkan produk presisi ke mesin tua yang longgar tanpa memeriksa kemampuan toleransinya.</p>

</details>

<details>
<summary><h3>E. Mengelola Prioritas Perubahan Jadwal Mendadak</h3></summary>
<p><strong>Catatan:</strong> Subbab 10.E menjaga stabilitas lantai pabrik sambil tetap responsif pada kebutuhan pelanggan yang sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjaga stabilitas lantai pabrik sambil tetap responsif pada kebutuhan pelanggan yang sah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bedakan pesanan pelanggan kunci darurat dari sekadar kurang disiplin tim penjualan.</li>
  <li>Sediakan <code>1</code> slot kapasitas cadangan kecil (<code>~5–10%</code>) pada minggu berjalan bila permintaan sangat tidak stabil.</li>
  <li>Catat biaya <em>expediting</em> untuk bahan evaluasi triwulanan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Disiplin <em>time fence</em>: perubahan di <code>7 hari</code> pertama wajib ditukar dengan pesanan lain agar beban total tidak meledak.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan aturan tukar (<em>swap rule</em>: masuk <code>1</code> -> keluar <code>1</code>). (2) Umumkan perubahan hanya sekali per hari pada jam tetap. (3) Hindari mengganti <em>batch</em> yang sudah <code>&gt; 80%</code> selesai.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>1</code> pesanan <code>100</code> unit sudah <code>85%</code> selesai di mesin, membongkarnya demi pesanan lain membuang <code>2</code> kali <em>setup</em> tambahan. Menyelesaikan sisa <code>15%</code> (<code>15</code> unit) jauh lebih cepat dan hemat. Latihan: Berapa persen pekerjaan yang tersisa? Jawaban: <code>15%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengendalian perubahan jadwal taktis jangka pendek.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.D dan menyiapkan dasar menuju Subbab 11.A. Merujuk Hopp & Spearman (2008) Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Mengganti urutan prioritas tiga kali dalam satu <em>shift</em> hingga operator habis waktu hanya untuk <em>setup</em>.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Dampak Lot Sizing dan Frekuensi Changeover pada Kapasitas</h2></summary>
<p><strong>Catatan:</strong> Bab 11 membedah topik <em>Dampak Lot Sizing dan Frekuensi Changeover pada Kapasitas</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Kompromi Ukuran Batch Kecil vs Batch Besar</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.A menunjukkan bagaimana ukuran <em>batch</em> menggeser keseimbangan antara beban <em>setup</em> dan tumpukan <em>WIP</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana ukuran <em>batch</em> menggeser keseimbangan antara beban <em>setup</em> dan tumpukan <em>WIP</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Batch</em> besar mengurangi frekuensi <em>setup</em>, namun memperpanjang waktu tunggu antrean dan <em>WIP</em>.</li>
  <li><em>Batch</em> kecil mempercepat aliran dan <em>lead time</em>, namun memakan kapasitas bila <em>setup</em> masih lama.</li>
  <li>Jalan keluar terbaik: pangkas waktu <em>setup</em> agar <em>batch</em> kecil tetap efisien.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan ekonomi: ukuran <em>lot</em> optimal bukan yang paling besar, melainkan yang meminimalkan <strong>total biaya setup + biaya simpan</strong>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung jumlah pergantian model per bulan untuk beberapa skenario ukuran <em>batch</em>. (2) Evaluasi jam kapasitas terserap oleh <em>setup</em>. (3) Uji apakah kapasitas tersisa masih <code>&gt;= 10%</code> penyangga.</p>

<h4>Contoh &amp; latihan</h4>
<p>Permintaan <code>2.400</code> unit/bulan: <em>batch</em> <code>1.200</code> butuh <code>2</code> <em>setup</em> (<code>@3 jam = 6 jam</code>), tetapi <em>WIP</em> rata-rata tinggi (<code>~600 unit</code>). <em>Batch</em> <code>400</code> butuh <code>6</code> <em>setup</em> (<code>18 jam</code>), memangkas <em>WIP</em> menjadi <code>~200 unit</code> (<code>-66,7%</code>). Latihan: Berapa tambahan jam <em>setup</em> untuk memangkas <em>WIP</em> tersebut? Jawaban: <code>18 - 6 = +12 jam/bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dampak langsung ukuran <em>lot</em> terhadap beban <em>setup</em> dan <em>WIP</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.E dan menyiapkan dasar menuju Subbab 11.B. Merujuk Hopp & Spearman (2008) Bab 2 & 9.</p>

<h4>Kesalahan umum</h4>
<p>Mengejar <em>batch</em> raksasa demi efisiensi lokal mesin sambil menenggelamkan gudang dengan stok berlebih.</p>

</details>

<details>
<summary><h3>B. Menghitung Economic Production Quantity (EPQ) Dasar</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.B mengenalkan rumus klasik untuk menentukan ukuran produksi optimal saat <em>setup</em> berbiaya tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenalkan rumus klasik untuk menentukan ukuran produksi optimal saat <em>setup</em> berbiaya tetap.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Parameter: permintaan tahunan ($D$), biaya <em>setup</em> ($S$), biaya simpan per unit/tahun ($H$), laju produksi ($p$), laju pakai ($d$).</li>
  <li>Berlaku saat laju produksi lebih cepat dari pemakaian ($p &gt; d$).</li>
  <li>Digunakan sebagai acuan awal sebelum disesuaikan ke kapasitas aktual.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan $H &gt; 0$ dan $p &gt; d$: $$EPQ = \sqrt{\frac{2 D S}{H \cdot (1 - d/p)}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan satuan waktu $D, H, p, d$ seragam (tahunan atau harian). (2) Hitung $EPQ$ teoretis. (3) Cek apakah ruang gudang dan jam mesin mencukupi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>D = 12.000 unit/tahun</code>, <code>S = Rp500.000/setup</code>, <code>H = Rp10.000/unit/tahun</code>, <code>d/p = 0,4</code>, maka <code>EPQ = sqrt((2 × 12.000 × 500.000) / (10.000 × 0,6)) = sqrt(2.000.000) ≈ 1.414 unit</code>. Latihan: Berapa kali <em>setup</em> per tahun pada <em>EPQ</em> <code>1.414</code>? Jawaban: <code>12.000 / 1.414 ≈ 8,5</code> kali/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan <em>lot sizing</em> produksi sederhana (<em>EPQ</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.A dan menyiapkan dasar menuju Subbab 11.C. Merujuk Hopp & Spearman (2008) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Memakai rumus <em>EPQ</em> tanpa pernah berusaha menurunkan nilai biaya/waktu <em>setup</em> ($S$).</p>

</details>

<details>
<summary><h3>C. Sequence-Dependent Setup (Mengelompokkan Produk Serupa)</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.C menghemat jam kapasitas gratis hanya dengan mengatur urutan kerja pintar (mis. warna terang ke gelap).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghemat jam kapasitas gratis hanya dengan mengatur urutan kerja pintar (mis. warna terang ke gelap).</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pada banyak proses (cat, plastik, makanan), membersihkan warna hitam ke putih jauh lebih lama daripada putih ke hitam.</li>
  <li>Mengelompokkan keluarga produk serupa (<em>campaign scheduling</em>) memangkas jam <em>setup</em> total tanpa biaya alat.</li>
  <li>Dapat langsung dipraktikkan pada <em>work center</em> ber-beban tinggi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Contoh penghematan: mengubah urutan acak menjadi urut terang -> gelap dapat memangkas <code>30–50%</code> waktu bersih mesin.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Buat matriks waktu <em>setup</em> dari produk A ke produk B. (2) Cari urutan dengan total waktu <em>changeover</em> terpendek. (3) Komunikasikan urutan standar kepada operator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Empat <em>batch</em> acak memakan total <em>setup</em> <code>10 jam</code>. Dengan mengelompokkan berdasarkan diameter material serupa, total <em>setup</em> turun menjadi <code>6 jam</code> (<code>+4 jam</code> kapasitas gratis hari itu). Latihan: Hitung persentase kapasitas <em>setup</em> yang dihemat! Jawaban: <code>(10 - 6) / 10 = 40,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Penghematan kapasitas melalui urutan pergantian model cerdas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.B dan menyiapkan dasar menuju Subbab 11.D. Merujuk Hopp & Spearman (2008) Bab 15.</p>

<h4>Kesalahan umum</h4>
<p>Mengerjakan jadwal murni mengikuti urutan nomor <em>PO</em> masuk tanpa melihat kesamaan <em>setting</em> mesin.</p>

</details>

<details>
<summary><h3>D. Lot Transfer vs Lot Proses untuk Mempercepat Aliran</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.D membedakan jumlah unit yang dibuat satu <em>setup</em> (<em>process batch</em>) dari jumlah unit yang dipindahkan antar mesin (<em>transfer batch</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan jumlah unit yang dibuat satu <em>setup</em> (<em>process batch</em>) dari jumlah unit yang dipindahkan antar mesin (<em>transfer batch</em>).</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Process batch</em>: jumlah total dalam satu <em>setup</em> (mis. <code>200</code> unit).</li>
  <li><em>Transfer batch</em>: jumlah per kotak yang digeser ke mesin sebelah (mis. <code>20</code> unit).</li>
  <li>Memperkecil <em>transfer batch</em> memotong drastis waktu tunggu tanpa menambah satu pun <em>setup</em> baru.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keunggulan praktis: stasiun kedua mulai bekerja jauh lebih awal sebelum seluruh <code>200</code> unit selesai di stasiun pertama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan troli/kotak standar berukuran lebih kecil. (2) Serahkan tiap kotak penuh segera ke stasiun sebelah. (3) Pertahankan <em>job traveler</em> induk terkelola rapi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin 1 (<code>3 mnt/unit</code>) dan Mesin 2 (<code>3 mnt/unit</code>) untuk <code>100</code> unit: jika dipindah sekaligus (<code>transfer = 100</code>), total waktu <code>300 + 300 = 600 menit</code>. Jika dipindah per <code>20</code> unit, Mesin 2 mulai di menit ke-<code>60</code>, sehingga total selesai di menit ke-<code>360</code>! Latihan: Berapa menit penghematan waktu selesai? Jawaban: <code>600 - 360 = 240 menit</code> (<code>-40%</code>).</p>

<h4>Batas Cakupan</h4>
<p>Pemisahan konsep <em>process batch</em> dan <em>transfer batch</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.C dan menyiapkan dasar menuju Subbab 11.E. Merujuk Hopp & Spearman (2008) Bab 9 & 14.</p>

<h4>Kesalahan umum</h4>
<p>Menahan <code>100</code> unit di samping Mesin 1 hanya karena menunggu keranjang besar penuh.</p>

</details>

<details>
<summary><h3>E. Efek Pengurangan Waktu Setup (Target SMED) Terhadap Kapasitas</h3></summary>
<p><strong>Catatan:</strong> Subbab 11.E menghitung secara konkret berapa jam kapasitas baru lahir ketika waktu <em>setup</em> dipotong separuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung secara konkret berapa jam kapasitas baru lahir ketika waktu <em>setup</em> dipotong separuh.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap menit <em>setup</em> yang hilang berubah langsung menjadi menit produksi yang bisa dijual.</li>
  <li>Makin sering pabrik berganti model (<em>high-mix</em>), makin besar efek pengungkit pemangkasan <em>setup</em>.</li>
  <li>Metode teknis pemangkasan dibahas mendalam di Buku 03 (<em>Lean Manufacturing</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tambahan jam produksi bulanan: $$\Delta T = K \times (t_{\text{lama}} - t_{\text{baru}})$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ambil <code>3</code> mesin ber-beban tinggi dengan waktu <em>setup</em> terbesar. (2) Hitung nilai jam yang terbebaskan bila waktu <em>setup</em> dipangkas <code>50%</code>. (3) Jadikan sasaran proyek kolaborasi dengan tim <em>lean</em>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin cetak mengalami <code>40</code> <em>changeover</em>/bulan dengan waktu awal <code>90 menit</code> (<code>60 jam/bulan</code>). Memangkas <em>setup</em> menjadi <code>45 menit</code> membebaskan <code>30 jam/bulan</code> (<code>360 jam/tahun</code>) kapasitas bersih tanpa beli mesin baru! Latihan: Jika mesin menghasilkan <code>100</code> unit/jam, berapa tambahan unit potensi per tahun? Jawaban: <code>360 × 100 = 36.000</code> unit/tahun.</p>

<h4>Batas Cakupan</h4>
<p>Penghitungan nilai kapasitas dari program percepatan <em>setup</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.D dan menyiapkan dasar menuju Subbab 12.A. Merujuk Groover (2019) dan Liker (2021).</p>

<h4>Kesalahan umum</h4>
<p>Memandang <em>setup</em> lama sebagai takdir mesin yang tidak bisa dipercepat.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Dasar Antrean dan Alat Bantu Perencanaan Kapasitas</h2></summary>
<p><strong>Catatan:</strong> Bab 12 membedah topik <em>Dasar Antrean dan Alat Bantu Perencanaan Kapasitas</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Memahami Sistem Antrean M/M/1 dan M/M/c Secara Intuitif</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.A memperkenalkan gambaran sederhana mengapa menambah <code>1</code> mesin bersama (<em>pool</em>) lebih efisien daripada <code>2</code> antrean terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memperkenalkan gambaran sederhana mengapa menambah <code>1</code> mesin bersama (<em>pool</em>) lebih efisien daripada <code>2</code> antrean terpisah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Notasi <em>Kendall</em>: pola datang / pola proses / jumlah mesin (server).</li>
  <li>Satu antrean bersama menuju <code>2</code> mesin (<em>pooled queue</em>) hampir selalu memiliki waktu tunggu lebih singkat dibanding <code>2</code> antrean terpisah.</li>
  <li>Prinsip ini juga berlaku di meja <em>QC</em>, <em>forklift</em>, dan operator <em>multi-skill</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Keuntungan <em>pooling</em>: mengurangi peluang satu mesin menganggur sementara mesin sebelah memiliki antrean panjang.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Satukan antrean pekerjaan serupa ke <code>1</code> rak <em>FIFO</em> bersama. (2) Latih operator agar dapat menangani beberapa jenis produk. (3) Ukur penurunan waktu tunggu aktual.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dua mesin identik masing-masing berkapasitas <code>10 unit/jam</code> (total <code>20 unit/jam</code>). Bila memakai <code>2</code> antrean terpisah dengan kedatangan tidak merata (<code>12 unit/jam</code> di Mesin 1 dan <code>4 unit/jam</code> di Mesin 2), Mesin 1 mengalami <em>overload</em> (<code>12 / 10 = 120%</code>) sementara Mesin 2 hanya terpakai <code>4 / 10 = 40%</code>. Jika disatukan menjadi <code>1</code> antrean gabungan (<em>pooled queue</em>), beban total <code>16 unit/jam</code> terbagi rata pada utilisasi <code>16 / 20 = 80%</code>. Latihan: Jika kedatangan di Mesin 1 naik menjadi <code>13 unit/jam</code> dan Mesin 2 tetap <code>4 unit/jam</code>, berapa utilisasi rata-rata pada antrean gabungan? Jawaban: <code>(13 + 4) / 20 = 85%</code> (kedua mesin tetap di bawah <code>100%</code>).</p>

<h4>Batas Cakupan</h4>
<p>Intuisi dasar <em>queueing theory</em> untuk desain <em>work center</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 11.E dan menyiapkan dasar menuju Subbab 12.B. Merujuk Hopp & Spearman (2008) Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mendedikasikan satu mesin khusus untuk satu pelanggan kecil padahal mesin lain sedang kewalahan.</p>

</details>

<details>
<summary><h3>B. Menghitung Waktu Tunggu Perkiraan Menggunakan Rumus Kingman</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.B menyediakan rumus praktis satu baris untuk memprediksi lonjakan antrean akibat utilisasi dan variabilitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan rumus praktis satu baris untuk memprediksi lonjakan antrean akibat utilisasi dan variabilitas.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tiga pengali independen: faktor variabilitas (<code>V</code>), faktor utilisasi (<code>U</code>), dan waktu proses rata-rata (<code>T</code>).</li>
  <li>Menurunkan <code>CV</code> kedatangan (<code>c_a</code>) atau <code>CV</code> proses (<code>c_e</code>) langsung memotong antrean secara kuadratik.</li>
  <li>Sangat berguna untuk menjelaskan kepada manajemen mengapa pabrik butuh <em>capacity cushion</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Persamaan Kingman (dengan $0 \le u &lt; 1$): $$CT_q \approx \left(\frac{c_a^2 + c_e^2}{2}\right) \left(\frac{u}{1 - u}\right) t_e$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ukur <em>CV</em> kedatangan dan proses serta rata-rata waktu proses <code>t_e</code>. (2) Masukkan nilai utilisasi <code>u</code>. (3) Bandingkan waktu antre pada <code>u = 0,80</code> vs <code>u = 0,92</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan <code>c_a = 1,0</code>, <code>c_e = 1,0</code>, dan <code>t_e = 1 jam</code>: pada <code>u = 0,80</code>, waktu tunggu antre <code>CT_q = 1,0 × (0,8/0,2) × 1 = 4,0 jam</code>. Jika <code>u</code> naik ke <code>0,90</code>, waktu antre melonjak menjadi <strong><code>9,0 jam</code></strong> (<code>+125%</code>). Latihan: Jika variabilitas diperkecil hingga <code>c_a = c_e = 0,5</code> pada <code>u = 0,80</code>, berapa <code>CT_q</code> baru? Jawaban: <code>0,25 × 4,0 × 1 = 1,0 jam</code> (<code>-75%</code>!).</p>

<h4>Batas Cakupan</h4>
<p>Aplikasi praktis pendekatan Kingman pada lantai pabrik.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.A dan menyiapkan dasar menuju Subbab 12.C. Merujuk Hopp & Spearman (2008) Bab 8.</p>

<h4>Kesalahan umum</h4>
<p>Mengira menaikkan beban dari <code>80%</code> ke <code>90%</code> hanya menambah waktu tunggu sebesar <code>10%</code>.</p>

</details>

<details>
<summary><h3>C. Membangun Kalkulator Kapasitas Sederhana di Spreadsheet</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.C memastikan alat bantu perencanaan mudah dirawat oleh tim <em>PPIC</em> tanpa bergantung pada konsultan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan alat bantu perencanaan mudah dirawat oleh tim <em>PPIC</em> tanpa bergantung pada konsultan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Pisahkan <code>4</code> tab rapi: <code>1. Master Data Mesin</code>, <code>2. Routing/BOR</code>, <code>3. Jadwal MPS</code>, <code>4. Load Report &amp; Grafik</code>.</li>
  <li>Gunakan warna sel berbeda untuk <em>input manual</em> vs <em>rumus otomatis</em> (terkunci).</li>
  <li>Tambahkan <em>conditional formatting</em> otomatis: Hijau (<code>&lt;85%</code>), Kuning (<code>85–95%</code>), Merah (<code>&gt;95%</code>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan keandalan file: pastikan tidak ada angka <em>hardcoded</em> tersembunyi di dalam rumus.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Validasi rumus dengan contoh hitung manual (seperti Bab 16). (2) Simpan cadangan mingguan di server bersama. (3) Buat catatan petunjuk pemakaian <code>1</code> halaman di tab depan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Satu <em>spreadsheet</em> kapasitas 4-tab yang terstruktur dapat diperbarui setiap minggu hanya dalam <code>20 menit</code> (turun dari <code>3 jam</code> mengolah file acak). Latihan: Berapa menit waktu yang dihemat dalam <code>1 bulan</code> (<code>4 minggu</code>)? Jawaban: <code>4 × 160 = 640 menit</code> (<code>~10,7 jam/bulan</code>).</p>

<h4>Batas Cakupan</h4>
<p>Praktik terbaik perancangan alat <em>spreadsheet</em> kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.B dan menyiapkan dasar menuju Subbab 12.D. Merujuk Hopp & Spearman (2008) Bab 3 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Menulis rumus kapasitas langsung di dalam file tanpa dokumentasi asumsi libur, <em>PM</em>, dan efisiensi.</p>

</details>

<details>
<summary><h3>D. Peran Capacity Requirements Planning (CRP) di ERP</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.D membedakan alat cek cepat makro (<em>RCCP</em>) dengan pengecekan rinci seluruh mesin hasil <em>MRP</em> (<em>CRP</em>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan alat cek cepat makro (<em>RCCP</em>) dengan pengecekan rinci seluruh mesin hasil <em>MRP</em> (<em>CRP</em>).</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>CRP</em> membaca seluruh <em>planned order</em> dan <em>open work order</em> dari <em>MRP</em> di semua pusat kerja.</li>
  <li>Sangat akurat untuk horizon jangka pendek–menengah (<code>1–8 minggu</code>).</li>
  <li>Kelemahan: membutuhkan akurasi tinggi pada <em>routing</em>, <em>WIP</em>, dan <em>lead time</em>, bila data kotor, grafik <em>CRP</em> menyesatkan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Alur berjenjang: gunakan <strong>RCCP</strong> di rapat bulanan <em>S&OP</em>; gunakan <strong>CRP</strong> di rapat mingguan <em>PPIC–Produksi</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan seluruh <em>WO</em> selesai segera ditutup di sistem agar tidak menjadi 'beban hantu' di <em>CRP</em>. (2) Tinjau <code>past-due</code> order tiap Senin pagi. (3) Kombinasikan angka <em>CRP</em> dengan pengamatan fisik lantai pabrik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>15</code> <em>work order</em> lama (<code>total 60 jam</code>) sudah selesai fisik tetapi belum ditutup admin di <em>ERP</em>, <em>CRP</em> akan memunculkan peringatan <em>overload</em> palsu sebesar <code>60 jam</code>. Latihan: Pada kapasitas <code>300 jam</code>, berapa persen kesalahan pembacaan utilisasi? Jawaban: <code>60 / 300 = 20,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Hubungan <em>MRP, CRP,</em> dan kebersihan data penutupan <em>WO</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.C dan menyiapkan dasar menuju Subbab 12.E. Merujuk Hopp & Spearman (2008) Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menjalankan laporan <em>CRP</em> tanpa membersihkan <em>work order</em> lama yang sudah selesai.</p>

</details>

<details>
<summary><h3>E. Simulasi Diskrit (DES) untuk Keputusan Investasi Kompleks</h3></summary>
<p><strong>Catatan:</strong> Subbab 12.E menjelaskan kapan masalah pabrik terlalu dinamis untuk Excel statis dan butuh simulasi komputer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kapan masalah pabrik terlalu dinamis untuk Excel statis dan butuh simulasi komputer.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Excel rata-rata sangat baik untuk cek makro, tetapi tidak melihat interaksi antrean <em>AGV</em>, <em>shift</em>, <em>breakdown</em> acak, dan <em>buffer</em> terbatas.</li>
  <li><em>Discrete-Event Simulation (DES)</em> menguji skenario 'bagaimana jika' selama ribuan jam simulasi dalam hitungan menit.</li>
  <li>Cocok sebelum belanja modal pabrik baru atau lini otomasi bernilai miliaran rupiah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip proporsionalitas: gunakan <em>spreadsheet</em> untuk masalah kecil–menengah; gunakan <em>DES</em> bila nilai investasi dan kompleksitas interaksi sangat tinggi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Mulai dari model paling sederhana yang menangkap <em>bottleneck</em> utama. (2) Validasi model dengan membandingkan output simulasi terhadap data historis aktual. (3) Jalankan beberapa replikasi statistik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebelum membeli <code>2</code> robot pengangkut senilai <code>Rp1,5 miliar</code>, model simulasi membuktikan <code>1</code> robot ditambah <em>buffer</em> <code>10</code> palet sudah mencapai <code>98%</code> dari target throughput, menghemat <code>Rp700 juta</code>. Latihan: Berapa persen pengurangan belanja modal tersebut (<code>700 / 1.500</code>)? Jawaban: <code>46,7%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pengenalan kapan simulasi <em>DES</em> bernilai tambah tinggi.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.D dan menyiapkan dasar menuju Subbab 13.A. Merujuk Groover (2019) dan Hopp & Spearman (2008).</p>

<h4>Kesalahan umum</h4>
<p>Langsung membangun simulasi 3D rumit berbulan-bulan sebelum memahami angka kapasitas dasar di Excel.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Perencanaan Kapasitas Jangka Panjang (Strategis)</h2></summary>
<p><strong>Catatan:</strong> Bab 13 membedah topik <em>Perencanaan Kapasitas Jangka Panjang (Strategis)</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Strategi Ekspansi: Lead, Lag, dan Tracking Capacity</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.A membandingkan tiga waktu penambahan mesin/pabrik besar relatif terhadap kurva pertumbuhan pasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan tiga waktu penambahan mesin/pabrik besar relatif terhadap kurva pertumbuhan pasar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Lead strategy</em>: bangun kapasitas <strong>sebelum</strong> permintaan tiba (selalu siap, risiko ruang menganggur bila meleset).</li>
  <li><em>Lag strategy</em>: baru bangun <strong>setelah</strong> permintaan terbukti penuh (aman investasi, risiko kehilangan pelanggan saat puncak).</li>
  <li><em>Tracking/Match strategy</em>: tambah bertahap dalam langkah kecil mengikuti pertumbuhan nyata.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pertimbangan risiko: produk ber-margin tinggi memilih <em>lead</em>; produk ber-biaya modal raksasa memilih <em>lag/tracking</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Proyeksikan pertumbuhan permintaan <code>3–5 tahun</code>. (2) Bandingkan ukuran modul mesin terkecil yang tersedia. (3) Pilih kombinasi yang seimbang antara kas dan pangsa pasar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik tumbuh <code>20%/tahun</code> dari <code>1.000</code> unit/bulan. Opsi <em>lead</em> menambah <code>+500</code> unit di Tahun 1 (utilisasi awal <code>67%</code>), sedangkan <em>tracking</em> menambah <code>+250</code> unit di Tahun 1 dan <code>+250</code> unit di Tahun 2. Latihan: Berapa utilisasi di Tahun 1 pada opsi <em>tracking</em> (<code>1.000 / 1.250</code>)? Jawaban: <code>80,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pilihan waktu investasi penambahan kapasitas jangka panjang.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 12.E dan menyiapkan dasar menuju Subbab 13.B. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Membangun gedung pabrik <code>3×</code> lebih besar dari kebutuhan tanpa rencana cadangan bila pertumbuhan melambat.</p>

</details>

<details>
<summary><h3>B. Menghitung Kebutuhan Jumlah Mesin (Machine Fraction)</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.B menentukan secara matematis berapa banyak unit mesin yang wajib dibeli untuk target produksi tahunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan secara matematis berapa banyak unit mesin yang wajib dibeli untuk target produksi tahunan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Input: target output baik tahunan ($D$), waktu siklus ($t$), <em>yield</em> ($Y$), jam tersedia per mesin ($T$), dan efisiensi ($E$).</li>
  <li>Hitung kebutuhan mesin pecahan (<em>machine fraction</em>), lalu bulatkan ke atas.</li>
  <li>Periksa <em>capacity cushion</em> hasil pembulatan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan $T, E, Y &gt; 0$: $$M = \frac{D \cdot t}{T \cdot E \cdot Y}, \quad M_{\text{beli}} = \left\lceil M \right\rceil$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan satuan konsisten (jam/tahun). (2) Tambahkan estimasi jam <em>setup</em> ke pembilang. (3) Bulatkan ke bilangan bulat atas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Target <code>D = 20.000 unit/tahun</code>, <code>t = 0,25 jam/unit</code> (<code>5.000 jam</code> murni). Per mesin: <code>T = 2.000 jam/tahun</code>, <code>E = 0,85</code>, <code>Y = 0,96</code> (<code>efektif = 1.632 jam/mesin</code>). Maka <code>M = 5.000 / 1.632 = 3,06</code> -> wajib beli <strong><code>4</code> mesin</strong> (dengan <em>cushion</em> sehat <code>23,5%</code>!). Latihan: Berapa persen utilisasi rata-rata jika hanya <code>4</code> mesin? Jawaban: <code>3,06 / 4 = 76,5%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Rumus baku perhitungan jumlah mesin baru (<em>machine sizing</em>).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.A dan menyiapkan dasar menuju Subbab 13.C. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Membulatkan <code>3,06</code> mesin turun menjadi <code>3</code> mesin lalu memaksa lembur sepanjang tahun.</p>

</details>

<details>
<summary><h3>C. Skala Ekonomi dan Disekonomi Ukuran Pabrik</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.C menjelaskan mengapa memperbesar pabrik menurunkan biaya per unit hingga titik tertentu lalu berbalik naik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa memperbesar pabrik menurunkan biaya per unit hingga titik tertentu lalu berbalik naik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Skala ekonomi: biaya tetap (sewa, utilitas, manajemen) terbagi ke lebih banyak unit.</li>
  <li>Disekonomi skala: pabrik terlalu raksasa memicu birokrasi lambat, jarak angkut jauh, dan sulit dikendalikan.</li>
  <li>Titik optimum (<em>Best Operating Level</em>): ukuran dengan biaya rata-rata per unit terendah.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Pertimbangan desain: banyak perusahaan modern lebih memilih membangun <code>2</code> pabrik fokus (<code>@250.000</code> unit) daripada <code>1</code> pabrik raksasa kacau (<code>500.000</code> unit).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung kurva biaya rata-rata per unit pada beberapa ukuran kapasitas. (2) Sertakan biaya logistik pengiriman ke pasar lokal. (3) Cari ukuran paling lincah dan ekonomis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika biaya tetap <code>Rp10 miliar/tahun</code> dibagi <code>100.000</code> unit = <code>Rp100.000/unit</code>. Saat kapasitas naik ke <code>250.000</code> unit, beban tetap per unit jatuh ke <code>Rp40.000/unit</code> (<code>-60%</code>). Latihan: Berapa beban tetap per unit bila kapasitas <code>500.000</code> unit? Jawaban: <code>Rp20.000/unit</code>.</p>

<h4>Batas Cakupan</h4>
<p>Keseimbangan skala ekonomi terhadap kerumitan operasional.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.B dan menyiapkan dasar menuju Subbab 13.D. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mengejar satu mega-pabrik terbesar tanpa memperhitungkan kerumitan koordinasi dan ongkos kirim ke pelanggan.</p>

</details>

<details>
<summary><h3>D. Analisis Make-or-Buy (Buat Sendiri vs Beli di Luar)</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.D menilai apakah menambah kapasitas internal lebih menguntungkan daripada membeli komponen jadi dari pemasok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai apakah menambah kapasitas internal lebih menguntungkan daripada membeli komponen jadi dari pemasok.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Make</em>: kendali mutu & jadwal penuh, namun butuh modal mesin (<em>CapEx</em>) dan biaya tetap.</li>
  <li><em>Buy</em>: tanpa biaya modal awal dan fleksibel, namun margin terbagi dan bergantung pada vendor.</li>
  <li>Bandingkan total biaya tahunan pada volume rencana.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Titik impas <em>Make vs Buy</em> (dengan $v_{\text{beli}} &gt; v_{\text{buat}}$): $$Q_{\text{BEP}} = \frac{FC_{\text{buat}}}{v_{\text{beli}} - v_{\text{buat}}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung biaya tetap tambahan jika membuat sendiri. (2) Hitung biaya variabel per unit internal vs harga beli. (3) Bandingkan volume tahunan terhadap <code>Q_BEP</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Membuat sendiri: <code>FC = Rp600 juta/tahun</code>, <code>v_buat = Rp20.000/unit</code>. Membeli luar: <code>v_beli = Rp35.000/unit</code>. Titik impasnya adalah <code>600.000.000 / (35.000 - 20.000) = 40.000 unit/tahun</code>. Di atas <code>40.000</code>, membuat sendiri lebih hemat! Latihan: Jika volume hanya <code>25.000 unit/tahun</code>, opsi mana lebih murah? Jawaban: <em>Buy</em> (<code>Rp875 juta</code> vs <code>Rp1.100 juta</code>).</p>

<h4>Batas Cakupan</h4>
<p>Model kuantitatif keputusan kapasitas <em>make-or-buy</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.C dan menyiapkan dasar menuju Subbab 13.E. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Memutuskan membuat semua komponen kecil di dalam pabrik demi gengsi meski volumenya di bawah titik impas.</p>

</details>

<details>
<summary><h3>E. Fleksibilitas Kapasitas: Mesin Serbaguna vs Mesin Khusus</h3></summary>
<p><strong>Catatan:</strong> Subbab 13.E memilih jenis investasi mesin berdasarkan kepastian umur produk di pasar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih jenis investasi mesin berdasarkan kepastian umur produk di pasar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mesin khusus (<em>dedicated</em>): biaya per unit sangat murah, tetapi tidak berguna bila desain produk mati <code>2 tahun</code> lagi.</li>
  <li>Mesin serbaguna (<em>CNC/flexible</em>): biaya per unit sedikit lebih tinggi, namun dapat langsung dialihkan ke model baru.</li>
  <li>Semakin tidak pasti masa depan produk, semakin bernilai fleksibilitas mesin.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan perlindungan investasi: hindari mengikat modal ke mesin khusus jika siklus hidup produk <code>&lt; 3 tahun</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Estimasi umur komersial lini produk. (2) Nilai risiko perubahan teknologi/selera. (3) Sertakan nilai jual kembali mesin bekas pada perbandingan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin khusus seharga <code>Rp2 miliar</code> hanya cocok <code>1</code> model; bila model berhenti di tahun ke-2, sisa nilai rendah. Mesin CNC fleksibel <code>Rp2,4 miliar</code> bisa dipakai <code>10</code> tahun lintas <code>5</code> generasi produk. Latihan: Berapa rata-rata penyusutan per tahun jika mesin fleksibel dipakai <code>10</code> tahun? Jawaban: <code>Rp240 juta/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pertimbangan strategis fleksibilitas saat merencanakan belanja modal kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.D dan menyiapkan dasar menuju Subbab 14.A. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Membeli lini otomatis kaku tanpa rencana cadangan bila spesifikasi produk berubah tahun depan.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Analisis Biaya Kapasitas dan Titik Impas (Breakeven)</h2></summary>
<p><strong>Catatan:</strong> Bab 14 membedah topik <em>Analisis Biaya Kapasitas dan Titik Impas (Breakeven)</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Biaya Tetap, Biaya Variabel, dan Margin Kontribusi</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.A memisahkan biaya yang tidak berubah terhadap volume dari biaya yang bergerak mengikuti jumlah unit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan biaya yang tidak berubah terhadap volume dari biaya yang bergerak mengikuti jumlah unit.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Biaya tetap (<em>Fixed Cost/FC</em>): sewa gedung, depresiasi mesin, gaji manajemen tetap.</li>
  <li>Biaya variabel (<em>Variable Cost/VC</em>): bahan baku langsung, listrik proses per unit, kemasan.</li>
  <li>Margin kontribusi (<em>CM</em>): selisih harga jual terhadap biaya variabel per unit (<code>P - v</code>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus margin kontribusi: $$CM = P - v, \quad CM\% = \frac{P - v}{P} \times 100\%$$ dengan $P &gt; 0$.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kelompokkan seluruh pos biaya pabrik secara jujur. (2) Hitung <code>CM</code> per produk dan per <strong>jam bottleneck</strong>. (3) Utamakan produk ber-<code>CM</code>/jam tertinggi saat kapasitas penuh.</p>

<h4>Contoh &amp; latihan</h4>
<p>Produk dijual <code>P = Rp200.000</code>, <code>v = Rp120.000</code> -> <code>CM = Rp80.000/unit</code> (<code>40%</code>). Bila memakan <code>2 jam</code> di <em>bottleneck</em>, maka <code>CM/jam = Rp40.000/jam</code>. Latihan: Jika produk lain punya <code>CM = Rp60.000</code> tetapi hanya butuh <code>1 jam</code> di <em>bottleneck</em>, mana lebih menguntungkan saat penuh? Jawaban: produk kedua (<code>Rp60.000/jam &gt; Rp40.000/jam</code>).</p>

<h4>Batas Cakupan</h4>
<p>Dasar akuntansi manajerial untuk keputusan kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 13.E dan menyiapkan dasar menuju Subbab 14.B. Merujuk Hopp & Spearman (2008) Bab 7.</p>

<h4>Kesalahan umum</h4>
<p>Memprioritaskan produk berdasarkan persentase margin per unit tanpa mengecek waktu yang disedot di <em>bottleneck</em>.</p>

</details>

<details>
<summary><h3>B. Menghitung Titik Impas (Breakeven Point) Produksi</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.B menentukan volume minimum penjualan agar pabrik mulai menghasilkan laba bersih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan volume minimum penjualan agar pabrik mulai menghasilkan laba bersih.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Di bawah titik impas: rugi karena margin belum menutup biaya tetap.</li>
  <li>Tepat di titik impas: laba = <code>Rp0</code>.</li>
  <li>Di atas titik impas: setiap unit tambahan menyumbang laba sebesar <code>CM</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan $P - v &gt; 0$: $$Q_{\text{BEP}} = \frac{FC}{P - v}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Pastikan seluruh biaya tetap kapasitas (termasuk cicilan/depresiasi mesin baru) masuk <code>FC</code>. (2) Bagi dengan <code>CM</code> per unit. (3) Bandingkan <code>Q_BEP</code> terhadap kapasitas efektif pabrik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Sebuah lini baru memiliki <code>FC = Rp1,6 miliar/tahun</code>, harga jual <code>P = Rp200.000</code>, dan <code>v = Rp120.000</code> (<code>CM = Rp80.000</code>). Maka <code>Q_BEP = 1.600.000.000 / 80.000 = 20.000 unit/tahun</code>. Bila kapasitas efektif <code>40.000 unit/tahun</code>, lini impas pada utilisasi <code>50,0%</code>! Latihan: Berapa laba bila terjual <code>30.000</code> unit? Jawaban: <code>(30.000 - 20.000) × 80.000 = Rp800 juta</code>.</p>

<h4>Batas Cakupan</h4>
<p>Analisis titik impas volume dan utilisasi kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.A dan menyiapkan dasar menuju Subbab 14.C. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Membangun kapasitas baru dengan titik impas di <code>92%</code> utilisasi sehingga sedikit penurunan pasar langsung membuat rugi.</p>

</details>

<details>
<summary><h3>C. Biaya Kapasitas Menganggur (Cost of Idle Capacity)</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.C menghitung beban finansial tersembunyi ketika mesin mahal hanya berjalan separuh waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung beban finansial tersembunyi ketika mesin mahal hanya berjalan separuh waktu.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Mesin mahal tetap menyusut nilainya meski sedang diam.</li>
  <li>Mengukur biaya per jam terpasang vs jam terpakai membantu melihat peluang berbagi beban atau penjualan tambahan.</li>
  <li>Waspada: memaksa produksi tanpa pembeli justru lebih mahal lagi (biaya bahan + simpan).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Biaya tetap per jam terpakai: $$c_{\text{idle}} = FC_{\text{mesin}} \times \left(1 - u\right)$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung beban depresiasi & sewa ruang mesin per bulan. (2) Kalikan dengan porsi waktu menganggur <code>(1 - u)</code>. (3) Cari peluang kontrak jangka menengah untuk mengisi ruang sehat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Mesin bernilai beban tetap <code>Rp100 juta/bulan</code> hanya terpakai <code>u = 0,60</code> (<code>60%</code>). Beban kapasitas menganggurnya adalah <code>100 × (1 - 0,60) = Rp40 juta/bulan</code>. Latihan: Jika utilisasi naik ke <code>0,85</code> melalui pesanan baru, berapa beban <em>idle</em> tersisa? Jawaban: <code>Rp15 juta/bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Kuantifikasi ekonomi utilisasi mesin yang terlalu rendah.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.B dan menyiapkan dasar menuju Subbab 14.D. Merujuk Groover (2019).</p>

<h4>Kesalahan umum</h4>
<p>Menutupi rendahnya utilisasi dengan memproduksi stok barang jadi yang tidak laku terjual.</p>

</details>

<details>
<summary><h3>D. Menilai Kelayakan Investasi Peningkatan Kapasitas (Payback & NPV)</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.D menyajikan analisis keuangan sederhana yang dapat langsung dinilai direksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan analisis keuangan sederhana yang dapat langsung dinilai direksi.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><em>Simple Payback</em>: berapa tahun investasi kembali dari arus kas bersih tambahan.</li>
  <li>Bandingkan skenario penuh vs skenario konservatif (<code>-15%</code> permintaan).</li>
  <li>Selalu cantumkan biaya modal kerja tambahan (<em>stok bahan baku baru</em>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Dengan arus kas bersih tahunan $CF &gt; 0$: $$\text{Payback} = \frac{I_0}{CF}\text{ tahun}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung kenaikan output terverifikasi. (2) Kurangi seluruh biaya operasional baru (listrik, tenaga, <em>PM</em>). (3) Tampilkan waktu balik modal dan risiko utama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Investasi mesin Rp<code>1,2 miliar</code> menghasilkan tambahan arus kas bersih <code>Rp400 juta/tahun</code>. Waktu balik modal sederhana adalah <code>1,2 / 0,4 = 3,0 tahun</code>. Latihan: Jika pada skenario konservatif arus kas hanya <code>Rp300 juta/tahun</code>, berapa <em>payback</em>-nya? Jawaban: <code>1,2 / 0,3 = 4,0 tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Evaluasi finansial dasar belanja modal kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.C dan menyiapkan dasar menuju Subbab 14.E. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menghitung balik modal hanya dari kenaikan omzet kotor tanpa memotong biaya bahan dan tenaga kerja.</p>

</details>

<details>
<summary><h3>E. Peran Capacity Costing dalam Penentuan Harga Pesanan</h3></summary>
<p><strong>Catatan:</strong> Subbab 14.E mencegah pabrik menerima pesanan besar ber-margin tipis yang justru memakan habis jam <em>bottleneck</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah pabrik menerima pesanan besar ber-margin tipis yang justru memakan habis jam <em>bottleneck</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Saat kapasitas penuh, pesanan baru harus dibandingkan dengan pesanan yang tergantikan (<em>opportunity cost</em>).</li>
  <li>Pesanan <em>low-margin</em> hanya layak diterima bila memakai <strong>kapasitas kosong</strong> di luar <em>bottleneck</em>.</li>
  <li>Hitung harga minimum berdasarkan tarif penuh jam <em>bottleneck</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan emas harga: pada saat penuh, jangan terima pesanan jika <code>CM / jam_bottleneck</code> di bawah rata-rata pesanan lain.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Periksa status <code>load report</code> saat penjualan meminta diskon khusus. (2) Bandingkan <code>CM/jam</code> pesanan diskon vs antrean normal. (3) Setujui hanya bila bulan tersebut masih longgar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada bulan penuh, <em>bottleneck</em> menghasilkan rata-rata <code>Rp500.000/jam</code>. Pesanan diskon menawarkan <code>CM = Rp300.000/jam</code> selama <code>100 jam</code>. Menerimanya justru <strong>menurunkan laba</strong> pabrik sebesar <code>100 × 200.000 = Rp20 juta</code>! Latihan: Kapan pesanan <code>Rp300.000/jam</code> itu boleh diterima? Jawaban: saat <em>bottleneck</em> masih memiliki <code>100 jam</code> ruang kosong menganggur.</p>

<h4>Batas Cakupan</h4>
<p>Penggunaan informasi kapasitas untuk mendukung penetapan harga.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.D dan menyiapkan dasar menuju Subbab 15.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Menerima semua pesanan diskon demi mengejar volume penjualan tinggi meski kapasitas sudah macet.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Perencanaan Kapasitas pada Industri Jasa dan Proses</h2></summary>
<p><strong>Catatan:</strong> Bab 15 membedah topik <em>Perencanaan Kapasitas pada Industri Jasa dan Proses</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Penerapan Konsep Kapasitas pada Industri Proses Kontinu</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.A menyesuaikan rumus kapasitas diskrit untuk pabrik kimia, makanan cair, dan pembangkit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyesuaikan rumus kapasitas diskrit untuk pabrik kimia, makanan cair, dan pembangkit.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kapasitas diukur dari laju alir (<code>ton/jam</code>, <code>m³/jam</code>, <code>MW</code>).</li>
  <li>Konsep <em>stream factor</em> / <em>on-stream hours</em>: porsi waktu pabrik benar-benar berproduksi dalam setahun.</li>
  <li>Pembatas utama sering berupa ukuran reaktor, kolom distilasi, atau pasokan uap/listrik.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kapasitas tahunan industri proses: $$C_{\text{tahun}} = r_{\text{laju}} \times 8.760 \times SF$$ (<em>SF</em> = <em>stream factor</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Identifikasi laju operasi desain dan <em>turndown ratio</em> minimum. (2) Potong jadwal <em>turnaround</em> tahunan. (3) Pantau penyumbatan (<em>fouling</em>) yang menurunkan kapasitas perlahan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik kimia berlaju <code>50 ton/jam</code> beroperasi dengan <em>stream factor</em> <code>0,90</code> (<code>7.884 jam/tahun</code>). Output tahunannya adalah <code>50 × 7.884 = 394.200 ton/tahun</code>. Latihan: Jika <em>turnaround</em> diperpendek sehingga <em>SF</em> naik ke <code>0,92</code>, berapa tambahan ton/tahun? Jawaban: <code>50 × 8.760 × 0,02 = +8.760 ton/tahun</code>.</p>

<h4>Batas Cakupan</h4>
<p>Adaptasi metrik kapasitas untuk pabrik proses kontinu.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 14.E dan menyiapkan dasar menuju Subbab 15.B. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Mengabaikan penurunan kapasitas bertahap akibat kerak (<em>fouling</em>) pada penukar panas sepanjang siklus.</p>

</details>

<details>
<summary><h3>B. Debottlenecking Ringkas pada Pabrik Berkelanjutan</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.B menunjukkan bagaimana mengganti <code>1</code> pompa kecil atau pipa sempit mengangkat output seluruh kilang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana mengganti <code>1</code> pompa kecil atau pipa sempit mengangkat output seluruh kilang.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Proses kontinu sangat sensitif pada kapasitas tiap tangki dan pompa penghubung.</li>
  <li>Terkadang menaikkan kapasitas <em>1</em> katup kendali atau pompa kecil (<code>Rp200 juta</code>) membuka potensi <code>+10%</code> output pabrik miliaran rupiah.</li>
  <li>Selalu periksa batas keselamatan tekanan dan pendinginan setelah <em>debottlenecking</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan kehati-hatian: setiap proyek peningkatan laju alir wajib melewati kajian <em>MOC</em> (<em>Management of Change</em>).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Petakan laju maksimum tiap peralatan berurutan. (2) Cari titik tercekik pertama. (3) Uji apakah penukar panas dan utilitas mampu menahan beban baru.</p>

<h4>Contoh &amp; latihan</h4>
<p>Empat unit seri berkapasitas: Reaktor <code>100</code>, Pompa <code>85</code>, Filter <code>105</code>, Pengering <code>110 ton/jam</code>. Menaikkan kapasitas pompa menjadi <code>105 ton/jam</code> langsung mengangkat output seluruh pabrik dari <code>85</code> ke <code>100 ton/jam</code> (<code>+17,6%</code>!). Latihan: Alat mana yang menjadi <em>bottleneck</em> baru? Jawaban: Reaktor (<code>100 ton/jam</code>).</p>

<h4>Batas Cakupan</h4>
<p>Konsep <em>debottlenecking</em> pada lini proses kontinu.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.A dan menyiapkan dasar menuju Subbab 15.C. Merujuk prinsip teknik proses dan Hopp & Spearman (2008).</p>

<h4>Kesalahan umum</h4>
<p>Memperbesar laju umpan reaktor tanpa memeriksa apakah sistem pendingin masih sanggup membuang panasnya.</p>

</details>

<details>
<summary><h3>C. Kapasitas Gudang, Palet, dan Area Bongkar Muat (Dock)</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.C menyadari bahwa kapasitas pabrik sering kali tercekik oleh penuhnya gudang, bukan lambatnya mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyadari bahwa kapasitas pabrik sering kali tercekik oleh penuhnya gudang, bukan lambatnya mesin.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kapasitas gudang diukur dalam <em>pallet positions</em> (bukan hanya <code>m²</code> lantai).</li>
  <li>Sisakan ruang gerak <em>forklift</em> dan lorong (<em>honeycombing loss</em> ~<code>15–20%</code>).</li>
  <li>Batas sehat kepenuhan gudang: <code>80–85%</code> (di atas <code>90%</code>, waktu cari barang melonjak drastis).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Utilisasi palet efektif: $$u_{\text{gudang}} = \frac{\text{Palet Terisi}}{\text{Total Posisi Palet}}$$</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung jumlah <em>pallet positions</em> aktif. (2) Ukur waktu tunggu truk di dermaga muat. (3) Gunakan rak vertikal (<em>selective/drive-in</em>) bila luas tanah terbatas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Gudang dengan <code>1.000</code> posisi palet saat terisi <code>950</code> (<code>95%</code>) hanya menyisakan <code>50</code> ruang acak, memaksa <em>forklift</em> memindahkan palet berkali-kali (<em>double handling</em>). Menurunkan stok lambat laku menjadi <code>800</code> palet (<code>80%</code>) memulihkan kecepatan muat truk. Latihan: Berapa posisi kosong yang disarankan pada batas sehat <code>85%</code>? Jawaban: <code>150</code> posisi palet.</p>

<h4>Batas Cakupan</h4>
<p>Pengukuran kapasitas penyimpanan dan kelancaran logistik pabrik.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.B dan menyiapkan dasar menuju Subbab 15.D. Merujuk Hopp & Spearman (2008) Bab 2 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Menumpuk palet menutupi lorong jalur darurat ketika gudang melewati <code>95%</code> penuh.</p>

</details>

<details>
<summary><h3>D. Kapasitas Utilitas Pabrik: Listrik, Udara Tekan, Uap, dan Chiller</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.D memastikan energi pendukung mencukupi sebelum menambahkan mesin produksi baru.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan energi pendukung mencukupi sebelum menambahkan mesin produksi baru.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Setiap mesin baru menarik daya listrik (<code>kW</code>), udara tekan (<code>CFM/m³/mnt</code>), dan air dingin (<code>TR</code>).</li>
  <li>Jika trafo atau kompresor sudah di <code>90%</code>, mesin produksi baru akan memicu <em>trip</em> massal.</li>
  <li>Perluasan utilitas sering memiliki <em>lead time</em> pengadaan panjang (<code>6–12 bulan</code>).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan beban aman trafo/kompresor: sisakan margin <code>15–20%</code> dari kapasitas puncak untuk lonjakan <em>start-up</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Ukur beban puncak aktual seluruh utilitas sebelum membeli mesin baru. (2) Tambahkan beban mesin baru ke total puncak. (3) Cek apakah kapasitas utilitas perlu ikut ditingkatkan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Trafo pabrik berkapasitas efektif <code>1.000 kVA</code> saat ini mencatat beban puncak <code>850 kVA</code> (<code>85%</code>). Rencana penambahan <code>2</code> mesin pres (<code>@90 kVA</code> = <code>180 kVA</code>) akan mendorong total menjadi <code>1.030 kVA</code> (<code>103%</code>, <strong>bahaya trip</strong>!). Latihan: Berapa margin kekurangan yang harus diatasi? Jawaban: <code>30 kVA</code> di atas batas nominal (bahkan lebih bila menjaga margin <code>15%</code>).</p>

<h4>Batas Cakupan</h4>
<p>Verifikasi kecukupan utilitas pendukung dalam rencana kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.C dan menyiapkan dasar menuju Subbab 15.E. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Membeli mesin produksi baru tanpa mengecek kapasitas tersisa pada panel listrik dan kompresor udara.</p>

</details>

<details>
<summary><h3>E. Kapasitas Sistem Pendukung: QC, Pengemasan, dan Pengiriman</h3></summary>
<p><strong>Catatan:</strong> Subbab 15.E mencegah produk yang sudah selesai diproduksi menumpuk di dermaga karena leher botol akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah produk yang sudah selesai diproduksi menumpuk di dermaga karena leher botol akhir.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Lini pengujian akhir (<em>EOL/QC</em>) dan pengemasan sering diabaikan dalam perhitungan kapasitas.</li>
  <li>Penumpukan di area akhir langsung memukul skor <em>OTIF</em> meskipun lantai produksi sudah <code>100%</code>.</li>
  <li>Masukkan seluruh stasiun pasca-produksi ke dalam <em>load report</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip ujung-ke-ujung: kapasitas yang dapat ditagih ke pelanggan adalah kapasitas yang <strong>lolos uji dan berhasil dikirim</strong>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cantumkan uji tekan/uji fungsi dan area kemas di dalam <em>BOR</em> <em>RCCP</em>. (2) Pastikan jumlah truk pengangkut cukup pada akhir bulan (<em>end-of-month rush</em>). (3) Ratakan pengiriman sepanjang bulan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik mampu merakit <code>100</code> unit/hari, tetapi meja uji tekan hanya sanggup <code>70</code> unit/hari -> <code>30</code> unit menumpuk setiap hari di lantai. Menambah <code>1</code> meja uji kedua membuka seluruh potensi <code>100</code> unit/hari. Latihan: Berapa hari untuk menumpuk <code>150</code> unit di depan uji tekan? Jawaban: <code>150 / 30 = 5 hari</code>.</p>

<h4>Batas Cakupan</h4>
<p>Pencegahan <em>bottleneck</em> di area inspeksi dan pengemasan akhir.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.D dan menyiapkan dasar menuju Subbab 16.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mendorong seluruh target pengiriman bulanan menumpuk di <code>3</code> hari terakhir bulan.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Numerik Lengkap: Menyusun Load Report & RCCP</h2></summary>
<p><strong>Catatan:</strong> Bab 16 membedah topik <em>Studi Kasus Numerik Lengkap: Menyusun Load Report & RCCP</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Profil Kasus: Tiga Produk, Empat Pusat Kerja</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.A menyajikan satu dataset angka sederhana dan utuh untuk latihan perhitungan lengkap kapasitas dan beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyajikan satu dataset angka sederhana dan utuh untuk latihan perhitungan lengkap kapasitas dan beban.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Tiga produk: <code>P1</code> (<code>200 unit</code>), <code>P2</code> (<code>150 unit</code>), <code>P3</code> (<code>100 unit</code>) per bulan.</li>
  <li>Empat pusat kerja: Potong (<em>A</em>), CNC (<em>B</em>), Las (<em>C</em>), Rakit (<em>D</em>).</li>
  <li>Setiap pusat kerja memiliki waktu <em>setup</em>, waktu siklus standar, dan kapasitas efektif bulanan.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan latihan: gunakan satu dataset konsisten di seluruh Subbab <code>16.A–16.E</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Catat kebutuhan unit dari <em>MPS</em>. (2) Siapkan tabel jam <em>setup</em> dan <code>t_unit</code> per pusat kerja. (3) Hitung beban satu per satu secara teliti.</p>

<h4>Contoh &amp; latihan</h4>
<p>Total jumlah pesanan bulanan adalah <code>200 + 150 + 100 = 450 unit</code>. Untuk <code>P1</code>: <code>A=0,2</code>, <code>B=0,5</code>, <code>C=0,3</code>, <code>D=0,4 jam/unit</code>. Latihan: Berapa jam murni (<em>tanpa setup</em>) yang dibutuhkan <code>P1</code> di pusat kerja <code>B</code> (CNC)? Jawaban: <code>200 × 0,5 = 100 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Dataset awal studi kasus perhitungan <em>load report</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 15.E dan menyiapkan dasar menuju Subbab 16.B. Merujuk Hopp & Spearman (2008) Bab 3 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Mencampurkan satuan menit dan jam di dalam satu tabel <em>load report</em> tanpa konversi.</p>

</details>

<details>
<summary><h3>B. Langkah 1: Menghitung Kapasitas Efektif Tiap Pusat Kerja</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.B menghitung kapasitas bersih tersedia keempat pusat kerja dari jam kerja kalender.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kapasitas bersih tersedia keempat pusat kerja dari jam kerja kalender.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Semua pusat kerja berjalan <code>20 hari/bulan</code>, <code>1 shift</code> bersih <code>7,5 jam/hari</code> (<code>150 jam/mesin</code>).</li>
  <li><code>A</code> (<code>2</code> mesin, <code>E×Y=0,90</code>): <code>270 jam</code>. <code>B</code> (<code>3</code> mesin, <code>E×Y=0,85</code>): <code>382,5 jam</code>.</li>
  <li><code>C</code> (<code>2</code> mesin, <code>E×Y=0,80</code>): <code>240 jam</code>. <code>D</code> (<code>3</code> meja, <code>E×Y=0,90</code>): <code>405 jam</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Total kapasitas terpasang: <code>1.500 jam</code> kotor; total kapasitas efektif: <code>1.297,5 jam</code> bersih.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Kalikan <code>hari × jam/shift × jumlah mesin</code>. (2) Kalikan faktor efisiensi & <em>yield</em>. (3) Bulatkan rapi <code>1</code> desimal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pemeriksaan untuk <code>B</code> (CNC): <code>20 × 7,5 × 3 × 0,85 = 450 × 0,85 = 382,5 jam/bulan</code>. Latihan: Cek total kapasitas efektif keempat pusat kerja! Jawaban: <code>270 + 382,5 + 240 + 405 = 1.297,5 jam</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan kapasitas efektif kasus terpadu.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.A dan menyiapkan dasar menuju Subbab 16.C. Merujuk Groover (2019) Bab 2.</p>

<h4>Kesalahan umum</h4>
<p>Melupakan perbedaan jumlah mesin maupun efisiensi antar pusat kerja.</p>

</details>

<details>
<summary><h3>C. Langkah 2: Menghitung Beban Total (Setup + Jalan)</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.C menjumlahkan seluruh beban <em>P1, P2,</em> dan <em>P3</em> di masing-masing pusat kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjumlahkan seluruh beban <em>P1, P2,</em> dan <em>P3</em> di masing-masing pusat kerja.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Beban <code>P1 (200)</code>, <code>P2 (150)</code>, <code>P3 (100)</code> + <em>setup</em> menghasilkan:</li>
  <li><code>A</code> (Potong): <code>180 jam</code> | <code>B</code> (CNC): <code>395 jam</code>.</li>
  <li><code>C</code> (Las): <code>216 jam</code> | <code>D</code> (Rakit): <code>305 jam</code>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Total beban bulanan seluruh pabrik: <code>180 + 395 + 216 + 305 = 1.096 jam</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jumlahkan jam jalan tiap produk di masing-masing mesin. (2) Tambahkan jam <em>setup</em> bulanan. (3) Cek apakah ada yang melampaui kapasitas efektif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada <code>B</code> (CNC), beban <code>395 jam</code> terdiri dari <code>P1=100</code>, <code>P2=165</code>, <code>P3=110</code>, dan <em>setup</em> <code>20 jam</code>. Latihan: Cek apakah <code>B</code> (CNC) sanggup memenuhi <code>395 jam</code> pada kapasitas <code>382,5 jam</code>? Jawaban: tidak, kurang <code>12,5 jam</code> (<code>overload</code>!).</p>

<h4>Batas Cakupan</h4>
<p>Penyusunan angka beban akhir per pusat kerja.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.B dan menyiapkan dasar menuju Subbab 16.D. Merujuk Hopp & Spearman (2008) Bab 3.</p>

<h4>Kesalahan umum</h4>
<p>Menyimpulkan pabrik 'cukup kapasitas' hanya karena total beban <code>1.096 &lt; 1.297,5 jam</code> padahal <em>B</em> kelebihan beban!</p>

</details>

<details>
<summary><h3>D. Langkah 3: Menghitung Utilisasi dan Menemukan Bottleneck</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.D menghitung persentase beban terhadap kapasitas efektif untuk menandai titik merah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung persentase beban terhadap kapasitas efektif untuk menandai titik merah.</p>

<h4>Poin bahasan</h4>
<ul>
  <li><code>A</code>: <code>180 / 270 = 66,7%</code> (Hijau / longgar).</li>
  <li><code>B</code>: <code>395 / 382,5 = 103,3%</code> (<strong>Merah / Bottleneck!</strong>).</li>
  <li><code>C</code>: <code>216 / 240 = 90,0%</code> (Kuning / <em>near-bottleneck</em>).</li>
  <li><code>D</code>: <code>305 / 405 = 75,3%</code> (Hijau / aman).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Temuan kritis: rata-rata pabrik tampak <code>84,5%</code> sehat, namun <strong>CNC (B)</strong> terkunci di <code>103,3%</code> dan <strong>Las (C)</strong> sudah waspada di <code>90,0%</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Hitung rasio <code>Load / Capacity</code> tiap baris. (2) Tandai <code>&lt; 85%</code> Hijau, <code>85–95%</code> Kuning, <code>&gt; 95%</code> Merah. (3) Buat rencana tindakan khusus untuk <code>B</code> dan pengawasan untuk <code>C</code>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Selisih defisit aktual di <code>B</code> (CNC) adalah <code>395 - 382,5 = 12,5 jam/bulan</code>. Latihan: Berapa jam ruang bebas yang dimiliki pusat kerja <code>A</code> (Potong)? Jawaban: <code>270 - 180 = 90 jam/bulan</code>.</p>

<h4>Batas Cakupan</h4>
<p>Identifikasi <em>bottleneck</em> dan <em>near-bottleneck</em> dari <em>load report</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.C dan menyiapkan dasar menuju Subbab 16.E. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Melihat angka rata-rata utilisasi <code>84,5%</code> lalu menutup rapat tanpa memeriksa per pusat kerja.</p>

</details>

<details>
<summary><h3>E. Langkah 4: Memilih Solusi Penyeimbangan Paling Hemat</h3></summary>
<p><strong>Catatan:</strong> Subbab 16.E menutup defisit <code>12,5 jam</code> di CNC (<code>B</code>) tanpa mengeluarkan biaya belanja modal besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menutup defisit <code>12,5 jam</code> di CNC (<code>B</code>) tanpa mengeluarkan biaya belanja modal besar.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Opsi 1 (<em>Exploit</em>): kurangi <em>setup</em> CNC dari <code>20 jam</code> ke <code>10 jam</code> (<code>+10 jam</code> hemat!).</li>
  <li>Opsi 2 (<em>Lembur ringan</em>): lembur <code>1</code> mesin CNC selama <code>10 jam</code> (bukan <code>1</code> pabrik penuh).</li>
  <li>Hasil: beban CNC turun menjadi <code>385 jam</code> vs kapasitas dengan lembur <code>392,5 jam</code> -> utilisasi <code>98%</code> atau cukup tambah lembur <code>15 jam</code> untuk kembali ke <strong><code>&lt;= 94%</code></strong>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Bukti hemat: mengatasi defisit <code>12,5 jam</code> dengan <em>SMED</em> + lembur terfokus jauh lebih murah dibanding membeli CNC baru <code>Rp1,2 miliar</code>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Prioritaskan pangkas <em>setup</em> dan <em>scrap</em> lebih dulu. (2) Tutup sisanya dengan lembur terfokus pada <code>B</code>. (3) Pastikan <code>C</code> (Las) tetap dipantau agar tidak ikut meluap.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan memangkas <em>setup</em> <code>10 jam</code>, beban bersih menjadi <code>385 jam</code>. Agar utilisasi aman di <code>&lt;= 95%</code> (<code>385 / 0,95 ≈ 405,3 jam</code>), tambahan kapasitas lembur yang disarankan adalah <code>405,3 - 382,5 ≈ 22,8 jam</code> (<code>~23 jam</code> lembur terfokus 1 mesin). Latihan: Jika tarif lembur <code>Rp100.000/jam</code>, berapa total biaya solusinya? Jawaban: <code>23 × 100.000 = Rp2,3 juta</code>.</p>

<h4>Batas Cakupan</h4>
<p>Keputusan penyeimbangan kapasitas kuantitatif dari kasus terpadu.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.D dan menyiapkan dasar menuju Subbab 17.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Langsung mengajukan pembelian mesin CNC keempat ketika masalah bulan itu hanya defisit <code>12,5 jam</code>.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Integrasi Perencanaan Kapasitas dengan Operasi dan Lean</h2></summary>
<p><strong>Catatan:</strong> Bab 17 membedah topik <em>Integrasi Perencanaan Kapasitas dengan Operasi dan Lean</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Siklus S&OP Bulanan: Menyamakan Suara Penjualan dan Pabrik</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.A menjelaskan rapat tingkat pimpinan yang mengikat ramalan penjualan dengan rencana kapasitas <code>3–12 bulan</code>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan rapat tingkat pimpinan yang mengikat ramalan penjualan dengan rencana kapasitas <code>3–12 bulan</code>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Langkah <em>S&OP</em>: kumpulkan data -> susun ramalan -> uji <em>RCCP</em> kapasitas -> rekonsiliasi selisih -> sahkan eksekutif.</li>
  <li>Menghindari kejutan 'penjualan meledak tapi pabrik tidak punya operator'.</li>
  <li>Berfokus pada keluarga produk (bukan ribuan <em>SKU</em> rinci).</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Output wajib <em>S&OP</em>: satu angka rencana produksi dan anggaran lembur/stok yang disetujui bersama seluruh direktur.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Laksanakan pada minggu ke-2 setiap bulan. (2) Bawa <code>2–3</code> opsi solusi jika <em>RCCP</em> merah. (3) Rekam keputusan resmi dan pantau realisasi bulan berikutnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pabrik yang rutin menjalankan <em>S&OP</em> bulanan memangkas lembur darurat sebesar <code>35%</code> dan menaikkan <em>OTIF</em> dari <code>86%</code> ke <code>95%</code> dalam <code>6 bulan</code>. Latihan: Berapa poin persen kenaikan <em>OTIF</em> tersebut? Jawaban: <code>95% - 86% = +9 poin persen</code>.</p>

<h4>Batas Cakupan</h4>
<p>Integrasi <em>RCCP</em> ke dalam tata kelola <em>S&OP</em>.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 16.E dan menyiapkan dasar menuju Subbab 17.B. Merujuk Hopp & Spearman (2008) Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Menjadikan rapat <em>S&OP</em> sekadar laporan sejarah penjualan bulan lalu tanpa membahas kapasitas bulan depan.</p>

</details>

<details>
<summary><h3>B. Menghubungkan Buku 02 dengan Pemangkasan Pemborosan (Buku 03)</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.B menunjukkan bagaimana <em>lean manufacturing</em> menciptakan 'kapasitas gratis' di pabrik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menunjukkan bagaimana <em>lean manufacturing</em> menciptakan 'kapasitas gratis' di pabrik.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Memangkas <em>setup</em> (<em>SMED</em>) mengembalikan jam produktif mesin.</li>
  <li>Memangkas <em>scrap</em> dan <em>rework</em> membebaskan jam terbuang.</li>
  <li>Menghilangkan <em>minor stops</em> menaikkan <em>OEE</em> tanpa menambah satu pun karyawan baru.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Rumus kapasitas gratis: setiap kenaikan <code>10%</code> <em>OEE</em> pada <em>bottleneck</em> memberi efek setara menambah <code>10%</code> mesin baru secara gratis!</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Gunakan <em>load report</em> Buku 02 untuk memilih mesin target <em>lean</em> di Buku 03. (2) Ukur ulang <code>C_eff</code> setelah proyek <em>SMED</em> selesai. (3) Hindari menaikkan <em>WIP</em> saat kapasitas baru terbuka.</p>

<h4>Contoh &amp; latihan</h4>
<p>Pada <em>bottleneck</em> <code>400 jam</code>, menaikkan <em>OEE</em> dari <code>65%</code> (<code>260 jam</code>) ke <code>78%</code> (<code>312 jam</code>) melahirkan <code>+52 jam</code> kapasitas gratis setiap bulan (<code>+624 jam/tahun</code>). Latihan: Berapa persen kenaikan output bersih dari <code>260</code> ke <code>312</code> jam? Jawaban: <code>(312 - 260) / 260 = +20,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Sinergi pengukuran kapasitas (Buku 02) dan <em>lean</em> (Buku 03).</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.A dan menyiapkan dasar menuju Subbab 17.C. Merujuk Liker (2021) dan Hopp & Spearman (2008).</p>

<h4>Kesalahan umum</h4>
<p>Memisahkan proyek <em>lean</em> dari masalah nyata yang ditunjukkan oleh <em>load report</em>.</p>

</details>

<details>
<summary><h3>C. Menggunakan Data Pemeliharaan (OEE & MTBF) dalam RCCP</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.C memastikan tim <em>PPIC</em> dan <em>Maintenance</em> memakai satu angka keandalan mesin yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memastikan tim <em>PPIC</em> dan <em>Maintenance</em> memakai satu angka keandalan mesin yang sama.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jadwal <em>PM</em> tahunan wajib dipotongkan dari kapasitas tersedia.</li>
  <li>Tren penurunan <em>MTBF</em> mesin kritis menjadi peringatan dini penurunan kapasitas efektif.</li>
  <li>Ketersediaan suku cadang vital menjaga <em>MTTR</em> tidak meledak di musim sibuk.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Aturan konsistensi: <code>Availability</code> di rumus kapasitas efektif wajib bersumber dari catatan riil <em>CMMS</em>.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Rapat bulanan sinkronisasi jadwal <em>PM</em> vs beban <em>MPS</em>. (2) Geser <em>PM</em> besar ke minggu <em>underload</em>. (3) Perbarui faktor <code>A</code> pada <em>RCCP</em> setiap kuartal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <em>PM</em> besar <code>16 jam</code> dijadwalkan tepat pada minggu berbeban <code>102%</code>, <em>overload</em> melonjak parah. Menggesernya <code>1 minggu</code> lebih awal saat beban hanya <code>75%</code> menyelesaikan keduanya tanpa lembur. Latihan: Berapa jam ruang bebas minggu <code>75%</code> pada kapasitas <code>160 jam</code>? Jawaban: <code>0,25 × 160 = 40 jam</code> (cukup menampung <code>16 jam</code> <em>PM</em>).</p>

<h4>Batas Cakupan</h4>
<p>Penyelarasan kalender <em>PM</em> dengan perencanaan kapasitas.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.B dan menyiapkan dasar menuju Subbab 17.D. Merujuk Hopp & Spearman (2008) dan Groover (2019).</p>

<h4>Kesalahan umum</h4>
<p>Merencanakan kapasitas <code>100%</code> di minggu <em>shutdown</em> atau jadwal <em>PM</em> besar.</p>

</details>

<details>
<summary><h3>D. Menjaga Disiplin Pengukuran Kapasitas Saat Permintaan Fluktuatif</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.D menangani siklus musiman ekstrem (mis. menjelang Lebaran/Natal) tanpa kekacauan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani siklus musiman ekstrem (mis. menjelang Lebaran/Natal) tanpa kekacauan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Bangun rencana <code>12 bulan</code> bergulir (<em>rolling forecast</em>).</li>
  <li>Gunakan kombinasi <em>pre-build</em> stok barang <em>MTS</em> terlaris + lembur terfokus.</li>
  <li>Kunci pesanan lebih awal dari pelanggan utama menggunakan insentif jadwal.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Kunci sukses musiman: siapkan kapasitas puncak <strong>minimal <code>2–3 bulan</code> sebelumnya</strong>, bukan <code>2 minggu</code> sebelum tenggat.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Identifikasi pola musiman dari <code>2–3 tahun</code> data lalu. (2) Rencanakan pelatihan operator cadangan lebih awal. (3) Jaga disiplin <em>time fence</em> di puncak musim.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika permintaan naik <code>50%</code> selama <code>2 bulan</code> puncak, membangun stok <code>20%</code> di bulan sebelumnya (<em>pre-build</em>) memangkas kebutuhan lembur puncak menjadi hanya <code>+30%</code>. Latihan: Berapa persen pengurangan beban lonjakan puncak tersebut? Jawaban: <code>20 / 50 = 40,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Perencanaan kapasitas menghadapi musiman tahunan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.C dan menyiapkan dasar menuju Subbab 17.E. Merujuk Hopp & Spearman (2008) Bab 16.</p>

<h4>Kesalahan umum</h4>
<p>Baru membuka lowongan pekerja musiman ketika pesanan puncak sudah menumpuk di meja.</p>

</details>

<details>
<summary><h3>E. Ringkasan KPI Pengendalian Kapasitas Bulanan</h3></summary>
<p><strong>Catatan:</strong> Subbab 17.E menetapkan <code>5</code> indikator ringkas untuk memantau kesehatan keseimbangan beban dan kapasitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan <code>5</code> indikator ringkas untuk memantau kesehatan keseimbangan beban dan kapasitas.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>(1) <em>Planned vs Actual Utilization</em> per pusat kerja kritis.</li>
  <li>(2) <em>Bottleneck OEE</em> (target <code>&gt;= 80%</code>).</li>
  <li>(3) <em>Schedule Attainment</em> (rencana mingguan yang tercapai, target <code>&gt;= 90%</code>).</li>
  <li>(4) <em>Overtime %</em> (target <code>&lt;= 10%</code> jam normal).</li>
  <li>(5) <em>Capacity Cushion</em> aktual vs sasaran.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Tanda sehat: <em>Schedule Attainment</em> tinggi disertai <em>Overtime</em> rendah dan antrean <em>WIP</em> stabil.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Tampilkan kelima metrik dalam <code>1</code> halaman <em>scorecard</em> bulanan. (2) Tinjau tren <code>6 bulan</code> terakhir. (3) Picu tindakan perbaikan bila <code>2</code> bulan berturut-turut keluar pita target.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dari <code>200</code> jadwal <em>work order</em> mingguan, <code>184</code> selesai tepat sesuai minggu rencana (<code>Schedule Attainment = 92,0%</code>) dengan porsi lembur <code>6,5%</code>. Latihan: Berapa <em>WO</em> yang meleset dari rencana minggu itu? Jawaban: <code>200 - 184 = 16</code> <em>WO</em>.</p>

<h4>Batas Cakupan</h4>
<p>Daftar <em>KPI</em> utama tata kelola kapasitas bulanan.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.D dan menyiapkan dasar menuju Subbab 18.A. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Hanya memantau angka output total bulanan sambil mengabaikan lonjakan lembur untuk mencapainya.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Kapasitas dan Daftar Periksa Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab 18 membedah topik <em>Sintesis Kapasitas dan Daftar Periksa Akhir</em> dalam 5 subbab terstruktur beserta contoh terhitung dan batas cakupan.</p>

<details>
<summary><h3>A. Tujuh Prinsip Emas Perencanaan Kapasitas Pabrik</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.A merangkum seluruh pelajaran terpenting buku ke dalam tujuh kalimat yang mudah diingat di lapangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum seluruh pelajaran terpenting buku ke dalam tujuh kalimat yang mudah diingat di lapangan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>(1) Jangan pernah berjanji pakai kapasitas desain; pakai kapasitas efektif.</li>
  <li>(2) <code>1 jam</code> hilang di <em>bottleneck</em> = <code>1 jam</code> hilang di seluruh pabrik.</li>
  <li>(3) Utilisasi <code>100%</code> selalu menghasilkan antrean dan keterlambatan.</li>
  <li>(4) Eksploitasi dan pangkas variabilitas dulu sebelum membeli mesin baru.</li>
  <li>(5) <em>Load</em> wajib mencakup <em>setup, scrap, rework</em>, dan sampel R&D.</li>
  <li>(6) Kendala kebijakan sering lebih mudah dibuka daripada kendala mesin.</li>
  <li>(7) Selaraskan selalu dengan <em>S&OP</em> dan kalender <em>PM</em>.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip inti: kapasitas bukan sekadar jumlah besi di lantai, melainkan hasil bersih dari aliran, mutu, keandalan, dan disiplin jadwal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Cetak ketujuh prinsip ini di ruang rapat <em>PPIC</em>. (2) Gunakan untuk menguji setiap proposal pembelian mesin baru. (3) Tinjau ulang bersama supervisor tiap semester.</p>

<h4>Contoh &amp; latihan</h4>
<p>Menerapkan prinsip (4) dan (5) pada satu pabrik menengah sering membebaskan <code>10–20%</code> kapasitas tersembunyi tanpa biaya <em>CapEx</em> baru. Latihan: Prinsip nomor berapa yang mencegah pembelian mesin baru saat <em>OEE</em> masih rendah? Jawaban: prinsip nomor <code>(4)</code>.</p>

<h4>Batas Cakupan</h4>
<p>Sintesis filosofi inti Buku 02.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 17.E dan menyiapkan dasar menuju Subbab 18.B. Merujuk Hopp & Spearman (2008) dan Groover (2019).</p>

<h4>Kesalahan umum</h4>
<p>Melupakan bahwa variabilitas selalu harus dibayar oleh stok, kapasitas, atau waktu tunggu.</p>

</details>

<details>
<summary><h3>B. Lima Jebakan Klasik Saat Menghitung Load Report</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.B memberi peringatan dini agar lembar perhitungan <em>spreadsheet</em> tidak menyesatkan pimpinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberi peringatan dini agar lembar perhitungan <em>spreadsheet</em> tidak menyesatkan pimpinan.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Jebakan 1: lupa memotong istirahat, <em>PM</em>, dan hari libur.</li>
  <li>Jebakan 2: lupa memasukkan jam <em>setup</em> dan <em>scrap</em>.</li>
  <li>Jebakan 3: menggabungkan semua mesin berbeda jadi <code>1</code> angka total rata-rata.</li>
  <li>Jebakan 4: mengabaikan beban <em>sample/R&D</em> dan <em>rework</em>.</li>
  <li>Jebakan 5: memakai <em>ST</em> lama dari <em>routing</em> yang sudah bertahun-tahun tidak diaudit.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Uji kewajaran cepat: bandingkan hasil <em>load report</em> terhadap realisasi lembur dan antrean nyata di lantai pabrik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Jalankan uji cek <code>5</code> jebakan ini tiap kali menyusun laporan tahunan. (2) Lakukan <em>walkdown</em> fisik mencocokkan prediksi merah dengan antrean asli. (3) Perbaiki sumber data seketika bila tidak cocok.</p>

<h4>Contoh &amp; latihan</h4>
<p>Bila laporan komputer berkata CNC hanya terpakai <code>70%</code> tetapi di lantai pabrik antreannya penuh dan lembur terus, hampir pasti ada <code>1</code> dari <code>5</code> jebakan ini yang sedang terjadi! Latihan: Jika ada <code>48 jam</code> sampel R&D tak tercatat pada mesin <code>300 jam</code>, berapa persen utilisasi tersembunyi tersebut? Jawaban: <code>48 / 300 = 16,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Daftar kesalahan perhitungan paling sering dijumpai.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.A dan menyiapkan dasar menuju Subbab 18.C. Merujuk Hopp & Spearman (2008) Bab 18.</p>

<h4>Kesalahan umum</h4>
<p>Mempercayai angka <em>spreadsheet</em> seratus persen tanpa turun mengecek tinggi tumpukan <em>WIP</em> di lapangan.</p>

</details>

<details>
<summary><h3>C. Panduan Singkat 30 Hari Membangun Load Report Pertama</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.C menyediakan langkah konkret bagi pabrik yang belum pernah memiliki <em>RCCP</em> atau <em>load report</em>.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan langkah konkret bagi pabrik yang belum pernah memiliki <em>RCCP</em> atau <em>load report</em>.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Hari <code>1–10</code>: pilih <code>5</code> pusat kerja tersibuk, ukur jam tersedia bersih, dan ambil <em>OEE/scrap</em> <code>3 bulan</code> terakhir.</li>
  <li>Hari <code>11–20</code>: verifikasi waktu <em>setup</em> & siklus aktual <code>10</code> produk terlaris (<code>Pareto</code>).</li>
  <li>Hari <code>21–30</code>: bangun lembar <em>load report</em> Excel mingguan (<code>8 minggu</code> ke depan) dan uji dalam rapat <em>S&OP</em> pertama.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Prinsip awal: cukup <code>80–85%</code> akurat namun konsisten dipakai tiap minggu, daripada menunggu data <code>100%</code> sempurna yang tak pernah selesai.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Fokus pada <code>5</code> mesin paling kritis dulu. (2) Tandai warna Hijau/Kuning/Merah otomatis. (3) Sempurnakan akurasi seiring berjalannya waktu.</p>

<h4>Contoh &amp; latihan</h4>
<p>Dengan hanya <code>10</code> produk terlaris mewakili <code>80%</code> volume pabrik, tim cukup memverifikasi <code>10 × 5 = 50</code> baris waktu proses untuk membangun laporan pertama yang langsung berguna. Latihan: Berapa baris bila ditambah <code>2</code> produk musiman lagi? Jawaban: <code>12 × 5 = 60</code> baris.</p>

<h4>Batas Cakupan</h4>
<p>Peta aksi praktis <code>30 hari</code> membangun laporan beban perdana.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.B dan menyiapkan dasar menuju Subbab 18.D. Merujuk Hopp & Spearman (2008) Bab 3 & 18.</p>

<h4>Kesalahan umum</h4>
<p>Menunggu proyek <em>ERP</em> raksasa selesai tahun depan baru mulai menghitung kapasitas minggu depan.</p>

</details>

<details>
<summary><h3>D. Jembatan Menuju Buku 03: Lean Manufacturing</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.D menyiapkan pembaca beralih dari menghitung beban/kapasitas menuju pemangkasan pemborosan sistematis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyiapkan pembaca beralih dari menghitung beban/kapasitas menuju pemangkasan pemborosan sistematis.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Di Buku 02 kita tahu <strong>berapa besar</strong> beban dan di mana <em>bottleneck</em> berada.</li>
  <li>Di Buku 03 kita belajar <strong>bagaimana membuang</strong> pemborosan (<code>8 wastes</code>), merapikan <em>5S</em>, memetakan <em>Value Stream Map (VSM)</em>, dan memahami <em>push vs pull</em>.</li>
  <li>Hasil <em>VSM</em> dan <em>SMED</em> di Buku 03 akan langsung mengembalikan ruang kapasitas baru di <em>load report</em> Buku 02.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Alur belajar seri: Alur <em>O2D</em> (Buku 01) -> Kapasitas & Beban (Buku 02) -> <em>Lean Manufacturing</em> (Buku 03).</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Bawa data <em>bottleneck</em>, <em>setup</em>, dan <em>scrap</em> dari Buku 02. (2) Gunakan sebagai input awal pemetaan <em>VSM</em> di Buku 03. (3) Pantau penghematan waktu tunggu nyata.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <em>lead time</em> di Buku 02 didominasi antrean <em>WIP</em> <code>5 hari</code> dan <em>setup</em> <code>4 jam</code>, metode <em>VSM</em> dan <em>5S</em> di Buku 03 menyasar langsung kedua pemborosan tersebut. Latihan: Jika waktu proses murni hanya <code>15 menit</code> (<code>0,25 jam</code>) di dalam <em>lead time</em> <code>5 hari</code> (<code>120 jam</code>), berapa persen rasio nilai tambah awal? Jawaban: <code>0,25 / 120 ≈ 0,21%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Transisi konseptual dari Buku 02 menuju Buku 03.</p>

<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 18.C dan menyiapkan dasar menuju Subbab 18.E. Merujuk Hopp & Spearman (2008) dan Liker (2021).</p>

<h4>Kesalahan umum</h4>
<p>Memulai perbaikan <em>lean</em> secara acak di area sepi tanpa melihat <em>bottleneck</em> hasil Buku 02.</p>

</details>

<details>
<summary><h3>E. Daftar Periksa Akhir Kesiapan Sistem Kapasitas dan Beban</h3></summary>
<p><strong>Catatan:</strong> Subbab 18.E menyediakan alat verifikasi <code>1</code> halaman untuk memastikan seluruh fondasi Buku 02 siap operasional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyediakan alat verifikasi <code>1</code> halaman untuk memastikan seluruh fondasi Buku 02 siap operasional.</p>

<h4>Poin bahasan</h4>
<ul>
  <li>Kapasitas efektif bersih (sudah memotong libur, istirahat, <em>PM</em>, <em>OEE</em>, dan <em>scrap</em>) terdokumentasi per pusat kerja.</li>
  <li><em>Routing sheet</em> dan waktu <em>setup</em> <code>Pareto</code> produk teratas tervalidasi pengukuran aktual.</li>
  <li><em>Load report</em> dan <em>RCCP</em> mingguan berjalan rutin membedakan <em>firm order</em> vs <em>forecast</em>.</li>
  <li><em>Bottleneck</em> dan <em>near-bottleneck</em> diketahui jelas serta menerapkan <em>Exploit</em> dan <em>Subordinate</em>.</li>
  <li>Utilitas gudang, listrik/utilitas, dan <em>QC/pengiriman</em> sudah diperiksa terhadap rencana ekspansi.</li>
</ul>

<h4>Definisi &amp; notasi</h4>
<p>Ambang siap: seluruh <code>5</code> pilar berstatus <code>Terlaksana</code> sebelum menyetujui anggaran investasi mesin baru.</p>

<h4>Rumus &amp; prosedur</h4>
<p>(1) Evaluasi tiap pilar (<code>Ya / Parsial / Belum</code>). (2) Selesaikan celah data paling berpengaruh. (3) Lanjutkan ke <strong>Buku 03: Lean Manufacturing</strong>.</p>

<h4>Contoh &amp; latihan</h4>
<p>Jika <code>4</code> pilar sudah <code>Ya</code> (<code>80%</code>) dan <code>1</code> pilar (<em>cek kapasitas listrik & utilitas</em>) masih <code>Belum</code>, lakukan audit daya listrik terlebih dahulu sebelum membeli mesin baru agar tidak terjadi <em>trip</em> saat pemasangan. Latihan: Berapa persen kesiapan awal sebelum pilar ke-5 selesai? Jawaban: <code>4 / 5 = 80,0%</code>.</p>

<h4>Batas Cakupan</h4>
<p>Daftar periksa penutup kesiapan perencanaan kapasitas Buku 02.</p>

<h4>Keterkaitan</h4>
<p>Menutup rangkaian Buku 02 setelah seluruh bahasan sejak Subbab 18.D. Merujuk Hopp & Spearman (2008), Groover (2019), dan Liker (2021).</p>

<h4>Kesalahan umum</h4>
<p>Menandatangani pembelian mesin besar tanpa melengkapi satu pun daftar periksa kapasitas dan utilitas di atas.</p>

</details>

</details>
