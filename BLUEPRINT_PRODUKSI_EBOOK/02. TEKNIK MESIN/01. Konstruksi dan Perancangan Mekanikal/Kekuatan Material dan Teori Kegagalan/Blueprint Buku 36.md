<h1>Otot dan Tulang Mesin: Tegangan, Regangan, dan Hukum Hooke</h1>
<h2>Daftar Bab Buku 36</h2>
<p><strong>Batas Cakupan:</strong> Konsep tegangan (aksial, geser, lentur, torsi) dan regangan; hukum Hooke; diagram tegangan-regangan (elastis, titik luluh, ultimate, keuletan); modulus elastisitas Young, modulus geser, modulus bulk, dan angka Poisson sebagai definisi kerja analisis; tegangan termal pengantar. Sifat material dan prosedur uji tarik dirujuk ke Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh (Material dan Metalurgi), di sini hanya definisi kerja yang diperlukan analisis. Pembagian peran: buku ini pemerinci yang menyempit; acuan utamanya Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh (Material dan Metalurgi). TIDAK membahas transformasi tegangan dan lingkaran Mohr (milik Buku 37 (Konstruksi dan Perancangan Mekanikal)), energi regangan secara mendalam, dan teori kegagalan (milik Buku 38 (Konstruksi dan Perancangan Mekanikal)).</p>
<details>
<summary><h2>Bab 1: Konsep Tegangan sebagai Gaya per Satuan Luas Penampang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun cara membaca gaya dan luas penampang sebagai dasar pemeriksaan komponen, bukan sebagai pengganti penilaian sifat material. Setiap keputusan perlu menyatakan jenis pembebanan, asumsi geometri, satuan, serta batas penggunaan hasil hitungan.</p>
<details>
<summary><h3>A. Konsep Tegangan sebagai Gaya per Satuan Luas Penampang: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pembaca memakai luas efektif dan data katalog yang sesuai ketika menyeleksi komponen untuk menerima beban aksial.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan normal rata-rata untuk gaya aksial sentris dihitung pada luas penampang yang benar-benar menahan beban.</li><li>Bedakan luas bruto, luas bersih setelah lubang, dan luas efektif menurut bentuk sambungan.</li><li>Pastikan katalog menyebut jenis material, kondisi produk, dimensi, serta satuan kapasitas yang dapat dibandingkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan normal rata-rata, σ, adalah gaya aksial P dibagi luas penampang A, sehingga σ = P/A. Model ini mengandaikan distribusi tegangan cukup seragam; konsentrasi di sudut, ulir, atau lubang tidak tercakup.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = P/A; untuk penampang bersih, A_net = A_bruto − jumlah luas bukaan yang memotong bidang tarik. Gunakan N dan mm² agar hasil σ dalam MPa, sebab 1 MPa = 1 N/mm².</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja memiliki A_net = 240 mm² dan menerima P = 36 kN. σ = 36.000/240 = 150 MPa. Nilai itu di bawah sy baja A36 sebesar 250 MPa, tetapi pemeriksaan sederhana ini belum membuktikan keamanan sambungan atau komponen. Latihan: bila P = 48 kN dan A_net = 320 mm², berapa σ? (kunci: 150 MPa).</p>
<h4>Batas Cakupan</h4><p>Katalog yang hanya memberi beban kerja tidak otomatis menyatakan tegangan luluh. Jangan menyamakan kapasitas produk dengan nilai kekuatan material tanpa memahami faktor keselamatan dan kondisi pemasangan.</p>
<h4>Keterkaitan</h4><p>Pemilihan berbasis tegangan menjadi masukan bagi pembahasan regangan dan hukum Hooke pada bab berikutnya; penilaian sifat material terperinci dirujuk ke Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, pembahasan tegangan normal; Shigley, Mechanical Engineering Design, pemilihan komponen; data katalog pabrikan wajib diverifikasi terhadap spesifikasi produk.</p>
</details>
<details>
<summary><h3>B. Konsep Tegangan sebagai Gaya per Satuan Luas Penampang: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pemeriksaan sederhana yang dapat mengungkap salah satuan, kesalahan luas, atau ketidakcocokan antara hasil perangkat lunak dan model mekanika.</p>
<h4>Poin bahasan</h4><ul><li>Uraikan gaya luar menjadi resultan pada bidang potong yang ditinjau.</li><li>Hitung luas penampang dengan dimensi aktual, bukan angka nominal yang belum diperiksa.</li><li>Bandingkan hasil manual dengan keluaran simulasi pada lokasi dan jenis tegangan yang sepadan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser rata-rata, τ, menyatakan gaya tangensial V yang dibagi luas bidang A_s yang menyalurkan gaya tersebut. Nilainya merupakan rerata pada bidang, bukan gambaran puncak lokal di sekitar takik atau kontak.</p>
<h4>Rumus &amp; prosedur</h4><p>τ_avg = V/A_s. Untuk batang bulat pejal yang menerima torsi, tegangan geser elastis berubah terhadap jari-jari dan maksimum pada permukaan: τ_max = Tc/J; rumus ini tidak sama dengan pembagian gaya geser langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Pin dengan luas geser satu bidang 180 mm² menahan V = 12 kN. τ_avg = 12.000/180 = 66,7 MPa. Jika pin bekerja pada dua bidang geser setara, luas total ideal 360 mm² dan reratanya 33,3 MPa. Latihan: gaya 9 kN bekerja pada satu bidang seluas 150 mm². (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Hitungan tangan menjadi pemeriksaan kewajaran, bukan validasi otomatis terhadap model numerik. Kondisi tumpuan, kontak, pembebanan eksentrik, dan konsentrasi tegangan dapat mengubah distribusi lokal.</p>
<h4>Keterkaitan</h4><p>Perbandingan yang sah mensyaratkan definisi tegangan keluaran yang sama. Transformasi tegangan dan lingkaran Mohr berada di luar cakupan bab ini.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, tegangan geser; Gere dan Goodno, Mechanics of Materials, torsi dan distribusi tegangan.</p>
</details>
<details>
<summary><h3>C. Konsep Tegangan sebagai Gaya per Satuan Luas Penampang: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan saat pekerja atau pemeriksa menerapkan angka tegangan pada komponen yang dibebani lentur atau dipasang dalam kondisi terkekang.</p>
<h4>Poin bahasan</h4><ul><li>Gaya lentur menghasilkan tegangan normal yang bervariasi melintasi tinggi penampang, bukan seragam seperti model tarik sentris.</li><li>Eksentrisitas pada pemasangan dapat menambahkan momen terhadap gaya aksial.</li><li>Perubahan temperatur pada komponen terkekang dapat menimbulkan tegangan termal meski tidak ada gaya luar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan lentur elastis pada balok lurus dinyatakan sebagai σ = My/I, dengan M momen lentur, y jarak dari sumbu netral, dan I momen kedua luas. Persamaan ini memberi nilai lokal berdasarkan asumsi teori balok elastis.</p>
<h4>Rumus &amp; prosedur</h4><p>σ_max = Mc/I. Untuk perubahan temperatur yang tertahan penuh pada batang lurus, model elastis satu dimensi memberi σ_th = EαΔT; tanda tegangan bergantung pada pemanasan atau pendinginan dan kondisi pengekangan.</p>
<h4>Contoh &amp; latihan</h4><p>Balok mengalami M = 0,60 kN·m, c = 20 mm, dan I = 8,0 × 10⁴ mm⁴. Setelah M diubah menjadi 600.000 N·mm, σ_max = 600.000 × 20/(8,0 × 10⁴) = 150 MPa. Latihan: jika M = 0,30 kN·m dengan c dan I sama, tentukan tegangan lentur maksimum. (kunci: 75 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan lentur tidak mewakili tegangan dekat takikan, beban titik, atau sambungan kompleks. Tegangan termal tersebut juga mengandaikan pengekangan sempurna serta perilaku elastis linear.</p>
<h4>Keterkaitan</h4><p>Bentuk diagram tegangan-regangan dan sifat luluh material menentukan apakah respons tetap elastis; pembahasan sifat uji terperinci mengikuti Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials, lentur; Callister, Materials Science and Engineering, respons material; Shigley, desain komponen mekanis.</p>
</details>
<details>
<summary><h3>D. Konsep Tegangan sebagai Gaya per Satuan Luas Penampang: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membentuk keputusan desain yang menyebutkan dasar penerimaan komponen, ketidakpastian model, serta pemeriksaan lanjutan yang belum tercakup oleh tegangan rata-rata.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan tegangan hitung dengan batas material yang relevan untuk kondisi produk, bukan dengan angka katalog yang tidak sejenis.</li><li>Nyatakan faktor keselamatan dan konsekuensi bila komponen gagal.</li><li>Periksa mode pembebanan lain sebelum mengesahkan rancangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Angka Poisson, ν, adalah negatif perbandingan regangan lateral terhadap regangan longitudinal pada bahan isotropik dalam daerah elastis. Bersama E, parameter ini membantu menghubungkan respons aksial dan lateral, tetapi bukan kriteria kekuatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tarik uniaaksial elastis, ε = σ/E dan regangan lateral ε_lat = −νε. Untuk baja A36, E = 200 GPa dan ν = 0,30; untuk aluminium 6061-T6, E = 69 GPa dan ν = 0,33.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 mengalami tegangan elastis 120 MPa. ε = 120/200.000 = 0,00060; regangan lateral idealnya −0,30 × 0,00060 = −0,00018. Tegangan tersebut juga menghasilkan rasio sy/σ = 250/120 = 2,08 terhadap luluh nominal. Latihan: hitung ε untuk aluminium 6061-T6 pada 138 MPa. (kunci: 0,002).</p>
<h4>Batas Cakupan</h4><p>Rasio terhadap luluh bukan pengganti pemeriksaan kelelahan, tekuk, sambungan, korosi, atau kriteria regulasi. Modulus tidak menyatakan kekuatan, dan sifat aktual dapat bervariasi menurut produk.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir harus menyebut asumsi elastis, kondisi beban, serta kebutuhan verifikasi. Teori kegagalan dan perancangan rinci dibahas dalam Buku 38.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials, hubungan elastis; ASTM E8/E8M untuk uji tarik; angka material perlu dicocokkan dengan spesifikasi produk.</p>
</details>
<details>
<summary><h3>E. Konsep Tegangan sebagai Gaya per Satuan Luas Penampang: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan notasi konsisten agar pembaca dapat menafsirkan persamaan, tabel hasil, dan diagram tanpa mencampurkan besaran tegangan, regangan, atau modulus.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σ untuk tegangan normal dan τ untuk tegangan geser; indeks dapat menandai arah atau lokasi.</li><li>Tulis regangan tanpa satuan dan modulus dengan satuan tekanan.</li><li>Cantumkan satuan gaya dan luas sebelum operasi hitung.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan normal ε adalah perubahan panjang ΔL dibagi panjang awal L₀. Regangan geser γ menyatakan perubahan sudut, lazim dinyatakan dalam radian. Keduanya tak berdimensi, meski regangan sering ditulis sebagai mm/mm atau persen.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = ΔL/L₀; γ ≈ Δx/h untuk deformasi kecil. Hukum Hooke uniaaksial: σ = Eε. Modulus geser G = τ/γ; modulus bulk K = −p/(ΔV/V), dengan p tekanan hidrostatik dan ΔV/V perubahan volume relatif.</p>
<h4>Contoh &amp; latihan</h4><p>Panjang ukur 50 mm bertambah 0,025 mm. ε = 0,025/50 = 0,0005 atau 0,05%. Pada baja dengan E = 200 GPa, σ = 200.000 MPa × 0,0005 = 100 MPa. Latihan: ΔL = 0,04 mm pada L₀ = 80 mm; nyatakan regangan dalam persen. (kunci: 0,05%).</p>
<h4>Batas Cakupan</h4><p>Hukum Hooke berlaku pada rentang elastis linear dan tidak mendeskripsikan respons setelah luluh. Jangan menuliskan modulus dalam satuan regangan atau menghilangkan faktor konversi GPa ke MPa.</p>
<h4>Keterkaitan</h4><p>Kurva tegangan-regangan menghubungkan notasi ini dengan kekakuan, luluh, kekuatan ultimate, dan keuletan. Prosedur uji serta interpretasi sifat lengkap dirujuk kepada Buku 05.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials, notasi deformasi; Hibbeler, hubungan tegangan-regangan; ASTM E8/E8M, istilah pengujian tarik.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Tegangan Aksial Tarik dan Tekan pada Batang Prismatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada batang prismatik yang menerima gaya sepanjang sumbu memanjangnya, dengan perhatian pada besaran, asumsi, dan keputusan desain. Untuk karakteristik material lebih luas serta prosedur uji tarik, gunakan Buku 05 sebagai acuan utama.</p>
<details>
<summary><h3>A. Tegangan Aksial Tarik dan Tekan pada Batang Prismatik: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pilihan penampang berdasarkan respons batang terhadap gaya tarik atau tekan, lalu menyatakan alasan teknis keputusan tersebut.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan tarikan yang memanjangkan batang dari tekanan yang memendekkannya.</li><li>Periksa apakah luas penampang cukup untuk membatasi tegangan nominal.</li><li>Untuk batang tekan, jangan menyamakan pemeriksaan tegangan dengan pemeriksaan tekuk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Batang prismatik memiliki penampang dan orientasi sumbu yang tetap sepanjang bagian yang dianalisis. Tegangan aksial nominal mewakili gaya normal yang dibagi luas penampang, bukan distribusi lokal di dekat sambungan atau perubahan bentuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Sebagai ukuran keputusan, bandingkan besar tegangan nominal |σ| dengan batas desain yang ditetapkan; tanda positif lazim dipakai untuk tarik dan negatif untuk tekan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 berluas 500 mm² menerima tarik 80 kN. Tegangan nominalnya 80.000/500 = 160 MPa, di bawah sy = 250 MPa; keputusan awal dapat menerima penampang ini terhadap luluh aksial. Latihan: luas 400 mm² menahan 60 kN tarik. Hitung tegangan (kunci: 150 MPa).</p>
<h4>Batas Cakupan</h4><p>Kesimpulan di atas belum memeriksa tekuk, konsentrasi tegangan, kelelahan, sambungan, ataupun faktor beban. Nilai luluh bukan tegangan izin otomatis.</p>
<h4>Keterkaitan</h4><p>Gunakan keputusan ini sebagai penyaringan awal sebelum pemeriksaan stabilitas tekan pada analisis komponen mekanikal.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>B. Tegangan Aksial Tarik dan Tekan pada Batang Prismatik: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membakukan simbol dan satuan agar data gaya, geometri, serta respons material dapat dibaca konsisten dalam perhitungan.</p>
<h4>Poin bahasan</h4><ul><li>P atau N menyatakan resultan gaya normal, lazimnya dalam newton.</li><li>A adalah luas penampang tegak lurus sumbu batang, dalam mm² atau m².</li><li>σ menyatakan tegangan normal; MPa setara dengan N/mm².</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan normal ε ialah perubahan panjang dibagi panjang awal dan tidak berdimensi. Modulus Young E menghubungkan tegangan dengan regangan pada daerah elastis linear. Notasi tarik positif dan tekan negatif merupakan konvensi tanda; laporan harus menyebutkan konvensi yang digunakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk perubahan panjang, gunakan ε = δ/L₀, dengan δ dalam satuan panjang yang sama seperti L₀. Hubungan elastis linear dapat ditulis E = σ/ε.</p>
<h4>Contoh &amp; latihan</h4><p>Batang kuningan dengan E = 105 GPa memanjang 0,30 mm dari panjang ukur 600 mm. Regangannya 0,30/600 = 0,0005; tegangan elastis terkait ialah 105 GPa × 0,0005 = 52,5 MPa. Latihan: panjang 400 mm bertambah 0,20 mm. Tentukan ε (kunci: 0,0005).</p>
<h4>Batas Cakupan</h4><p>E hanya digunakan sebagai kemiringan respons elastis linear; angka ini bukan ukuran langsung kekuatan luluh. Hindari mencampur mm dengan m dalam satu operasi.</p>
<h4>Keterkaitan</h4><p>Penyeragaman notasi memudahkan pemindahan hasil pengukuran ke persamaan analisis tanpa mengubah makna fisiknya.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Callister, Materials Science and Engineering; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>C. Tegangan Aksial Tarik dan Tekan pada Batang Prismatik: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan persamaan yang sesuai untuk hubungan gaya, penampang, deformasi aksial, dan respons elastis batang.</p>
<h4>Poin bahasan</h4><ul><li>Model tegangan rata-rata berlaku ketika gaya aksial bekerja sentris.</li><li>Perubahan panjang elastis dipengaruhi panjang, kekakuan bahan, dan luas penampang.</li><li>Keseimbangan gaya mengharuskan resultan internal menahan beban luar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk batang lurus dengan material homogen dan penampang seragam, tegangan nominal diperoleh dari σ = N/A. Jika material elastis linear, perubahan panjang aksial dapat dihitung dengan δ = NL/(AE), sepanjang gaya normal N, luas A, dan modulus E tetap pada segmen yang ditinjau.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan σ = N/A untuk tegangan nominal; gunakan δ = NL/(AE) untuk deformasi elastis pada batang prismatik dengan beban konstan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6, A = 300 mm², L = 500 mm, N = 30 kN tarik, E = 69.000 MPa. Tegangan = 100 MPa; pertambahan panjang = 30.000 × 500/(300 × 69.000) = 0,725 mm. Latihan: untuk N = 20 kN dan A = 250 mm², cari σ (kunci: 80 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan deformasi tidak berlaku setelah respons keluar dari elastisitas linear. Beban eksentris, penampang berubah, atau gaya terdistribusi memerlukan pemodelan berbeda.</p>
<h4>Keterkaitan</h4><p>Persamaan ini menjadi model kerja, bukan pengganti pemeriksaan kondisi batas dan stabilitas struktur.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk konteks pengujian tarik.</p>
</details>
<details>
<summary><h3>D. Tegangan Aksial Tarik dan Tekan pada Batang Prismatik: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan hitung yang dapat ditelusuri dari skema beban hingga pemeriksaan respons batang.</p>
<h4>Poin bahasan</h4><ul><li>Gambar benda bebas dan tetapkan arah gaya normal.</li><li>Tentukan luas penampang terkecil yang relevan.</li><li>Periksa satuan sebelum menghitung tegangan dan deformasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian operasi yang mempertahankan hubungan antara model, data, dan hasil. Untuk segmen berpenampang seragam, mulai dengan keseimbangan, lanjutkan ke tegangan rata-rata, lalu hitung deformasi bila sifat elastis dan panjang tersedia.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutannya: tentukan N dari keseimbangan, hitung σ = N/A, lalu bila dibutuhkan gunakan δ = NL/(AE). Gunakan tanda gaya untuk membedakan tarik dan tekan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 berdiameter 20 mm memikul tekan 25 kN. Luas lingkaran = π(20²)/4 = 314,16 mm²; besar tegangan = 25.000/314,16 = 79,6 MPa, bertanda tekan menurut konvensi yang dipilih. Latihan: diameter 10 mm menerima tarik 5 kN. Hitung tegangan (kunci: 63,7 MPa).</p>
<h4>Batas Cakupan</h4><p>Perhitungan di atas memakai luas bruto dan mengabaikan lubang, ulir, takik, serta ketidakpusatan beban. Pada batang tekan, lanjutkan pemeriksaan tekuk bila kondisi memungkinkan.</p>
<h4>Keterkaitan</h4><p>Penyajian langkah dan satuan memungkinkan pemeriksa menemukan kesalahan konversi atau pemilihan luas.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>E. Tegangan Aksial Tarik dan Tekan pada Batang Prismatik: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data material dan grafik tegangan-regangan sebagai masukan analisis, tanpa menafsirkan kurva melampaui cakupan bab.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel menyebut paduan, kondisi perlakuan, serta satuan.</li><li>Baca kemiringan bagian elastis untuk memperoleh E bila data mendukung.</li><li>Bedakan tegangan luluh dan kekuatan tarik maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel sifat mekanis menyediakan nilai rujukan yang bergantung pada jenis material dan kondisinya. Grafik tegangan-regangan menunjukkan respons spesimen dalam uji; nilai luluh dan ultimate yang dibaca darinya bukan nilai izin desain universal.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada bagian elastis linear grafik, kemiringannya ialah E = Δσ/Δε. Untuk analisis batang, tegangan dari beban tetap dihitung terpisah sebagai σ = N/A.</p>
<h4>Contoh &amp; latihan</h4><p>Pada grafik tarik baja A36, segmen linear antara ε₁ = 0,0002 (σ₁ = 40 MPa) dan ε₂ = 0,0007 (σ₂ = 140 MPa) memberi E = (140 - 40)/(0,0007 - 0,0002) = 200 GPa. Latihan: jika Δσ = 69 MPa dan Δε = 0,0010 pada Al 6061-T6, hitung E (kunci: 69 GPa).</p>
<h4>Batas Cakupan</h4><p>Grafik uji tarik tidak otomatis mewakili komponen jadi; arah produk, temperatur, dan standar pengujian memengaruhi data. Jangan menyimpulkan sifat tekan dari grafik tarik tanpa dasar.</p>
<h4>Keterkaitan</h4><p>Untuk metode uji serta makna menyeluruh sifat material, ikuti pembahasan Buku 05.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Callister, Materials Science and Engineering; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>F. Tegangan Aksial Tarik dan Tekan pada Batang Prismatik: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah tegangan kerja berada di bawah batas desain yang dipilih dan menjelaskan peran faktor keamanan.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan mode batas yang relevan sebelum memilih nilai pembanding.</li><li>Faktor keamanan menghubungkan kapasitas acuan dengan tuntutan kerja.</li><li>Batang tekan memerlukan perhatian terpisah terhadap kehilangan stabilitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah rasio kapasitas acuan terhadap tuntutan yang sebanding. Untuk pemeriksaan sederhana terhadap luluh tarik, n = sy/σkerja. Kriteria desain yang dipakai harus sesuai aturan proyek dan ketidakpastian beban maupun material.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat penyaringan luluh dapat ditulis |σkerja| ≤ sy/n; nilai n tidak ditentukan hanya dari jenis material, melainkan dari standar dan konteks rekayasa.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk aluminium 6061-T6 dengan sy = 276 MPa, tegangan kerja tarik 92 MPa menghasilkan n = 276/92 = 3,00 terhadap luluh. Ini belum membuktikan semua mode aman. Latihan: bila sy = 250 MPa dan tegangan kerja 100 MPa, hitung n (kunci: 2,50).</p>
<h4>Batas Cakupan</h4><p>Kriteria luluh sederhana tidak mencakup kelelahan, patah, korosi, sambungan, atau tekuk. Jangan menerapkan batas luluh tarik sebagai satu-satunya syarat batang tekan panjang.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir perlu diselaraskan dengan standar desain, kombinasi beban, serta pemeriksaan stabilitas komponen.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Tegangan Geser pada Penampang dan Sambungan Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara memperkirakan tegangan geser rata-rata pada penampang dan sambungan sederhana, lalu memeriksa kesesuaiannya dengan batas desain yang dinyatakan secara jelas. Perhitungan tidak menggantikan pemeriksaan rinci terhadap geometri, mutu komponen, dan ketentuan pabrikan.</p>
<details>
<summary><h3>A. Tegangan Geser pada Penampang dan Sambungan Sederhana: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan hitung tegangan geser rata-rata pada batang, pin, dan baut yang menerima beban melintang.</p>
<h4>Poin bahasan</h4><ul><li>Gambarkan benda bebas dan tentukan gaya yang benar-benar diteruskan sambungan.</li><li>Hitung luas penampang yang memikul geser; bedakan satu bidang geser dari dua bidang geser.</li><li>Bagi gaya dengan luas total bidang yang bekerja.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser rata-rata, τ_avg, adalah gaya sejajar bidang dibagi luas bidang tersebut. Anggapan distribusi seragam berguna untuk pemeriksaan awal, bukan gambaran rinci tegangan lokal.</p>
<h4>Rumus &amp; prosedur</h4><p>τ_avg = V/A_s; untuk n bidang geser identik, τ_avg = V/(nA_s). Gunakan N dan mm² agar hasilnya MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Pin berdiameter 10 mm menerima 3.000 N pada satu bidang. A_s = π(10 mm)²/4 = 78,54 mm², sehingga τ_avg = 3.000/78,54 = 38,2 MPa. Latihan: gaya 4.000 N bekerja pada dua bidang pin berdiameter 8 mm; hitung τ_avg (kunci: 39,8 MPa).</p>
<h4>Batas Cakupan</h4><p>Periksa pula tumpu, sobek tepi, lentur pin, dan konsentrasi tegangan; rumus ini tidak menyelesaikan semuanya.</p>
<h4>Keterkaitan</h4><p>Notasi gaya dan luas konsisten dengan definisi tegangan pada bab-bab sebelumnya.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer & Johnston, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>B. Tegangan Geser pada Penampang dan Sambungan Sederhana: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data standar sebagai masukan yang dapat dilacak, bukan sebagai pengganti pemeriksaan sambungan.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel mencantumkan jenis material, kondisi, satuan, dan dasar nilai yang dipakai.</li><li>Bedakan nilai kekuatan material dari tegangan izin yang telah ditetapkan untuk aplikasi.</li><li>Catat nomor dokumen serta revisi grafik atau tabel.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser izin adalah batas desain yang ditetapkan oleh standar, spesifikasi, atau pihak berwenang untuk kondisi tertentu. Nilainya tidak boleh disimpulkan hanya dari nama paduan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pemeriksaan dasar: τ_avg ≤ τ_izin. Jika tabel menyatakan beban izin langsung, bandingkan beban kerja dengan beban tersebut tanpa mengubah satuan atau basisnya.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah tabel proyek menetapkan τ_izin = 80 MPa untuk pin tertentu. Gaya 5.000 N pada pin berdiameter 10 mm menghasilkan 5.000/78,54 = 63,7 MPa; rasio pemakaian 63,7/80 = 0,796, sehingga lolos pemeriksaan geser rata-rata. Latihan: τ_avg = 45 MPa dan τ_izin = 60 MPa; tentukan rasio (kunci: 0,75).</p>
<h4>Batas Cakupan</h4><p>Nilai dari tabel tidak otomatis berlaku pada temperatur, korosi, beban berulang, atau konfigurasi berbeda.</p>
<h4>Keterkaitan</h4><p>Untuk makna keuletan dan kekuatan material, gunakan Buku 05; prosedur uji tarik berada di luar bab ini.</p>
<p><strong>Sumber:</strong> Spesifikasi proyek dan standar komponen yang berlaku; ASTM E8/E8M membahas uji tarik, bukan tabel izin sambungan universal.</p>
</details>
<details>
<summary><h3>C. Tegangan Geser pada Penampang dan Sambungan Sederhana: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai cadangan terhadap batas izin yang sah untuk kondisi komponen dan pembebanan yang ditentukan.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan tegangan izin dari standar atau spesifikasi yang berlaku.</li><li>Gunakan beban desain yang mencakup kombinasi dan faktor beban sesuai ketentuan proyek.</li><li>Laporkan rasio pemakaian agar keputusan dapat ditinjau.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap batas yang dipilih adalah perbandingan batas kapasitas terhadap tuntutan kerja pada basis yang sama. Istilah ini tidak bermakna tanpa menyebut batas dan kondisi acuannya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batas tegangan geser izin: FS = τ_izin/τ_avg. Syarat praktis pemeriksaan ialah FS ≥ 1, setara dengan τ_avg ≤ τ_izin.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan memikul 6.000 N melalui dua bidang, masing-masing 60 mm². τ_avg = 6.000/(2×60) = 50 MPa. Jika dokumen menetapkan τ_izin = 75 MPa, FS = 75/50 = 1,50. Latihan: τ_avg 40 MPa dan τ_izin 100 MPa; hitung FS (kunci: 2,50).</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur beban nominal dengan batas izin yang sudah memuat faktor beban, atau menerapkan faktor dua kali.</p>
<h4>Keterkaitan</h4><p>Batas izin berasal dari ketentuan desain; teori kegagalan dan pemilihan kriteria material dibahas di Buku 38.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; standar desain sambungan yang berlaku untuk aplikasi terkait.</p>
</details>
<details>
<summary><h3>D. Tegangan Geser pada Penampang dan Sambungan Sederhana: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali jalur kerusakan yang dapat terjadi selain geser rata-rata pada badan pin atau baut.</p>
<h4>Poin bahasan</h4><ul><li>Periksa sobek tepi pelat akibat jarak lubang ke tepi yang tidak memadai.</li><li>Tinjau deformasi tekan lokal antara pengikat dan dinding lubang.</li><li>Pastikan konfigurasi sambungan tidak menimbulkan pembebanan eksentris yang luput dari model.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk kerusakan yang membatasi fungsi, misalnya pin terpotong, pelat sobek, atau lubang mengalami deformasi tumpu. Setiap mode memiliki ukuran dan pemeriksaan tersendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk penyaringan tumpu nominal, p_b = P/(td), dengan P gaya pada satu bidang kontak, t tebal pelat, dan d diameter pengikat. Ini bukan rumus kapasitas universal.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat tebal 6 mm dengan pin 10 mm meneruskan 3.600 N; p_b = 3.600/(6×10) = 60 MPa. Nilai itu harus dibandingkan dengan batas tumpu yang sah. Latihan: P = 2.400 N, t = 4 mm, d = 8 mm (kunci: p_b = 75 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus tumpu nominal tidak menilai sobek tepi, lelah, retak, atau distribusi kontak setempat.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi hitung geser, bukan menggantikannya; sifat material dirujuk ke Buku 05.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials; detail kapasitas harus mengikuti spesifikasi sambungan yang relevan.</p>
</details>
<details>
<summary><h3>E. Tegangan Geser pada Penampang dan Sambungan Sederhana: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan hasil hitung dengan spesifikasi komponen komersial tanpa mengasumsikan kesetaraan antarproduk.</p>
<h4>Poin bahasan</h4><ul><li>Periksa diameter nominal dan diameter efektif pada bidang geser.</li><li>Telusuri mutu, perlakuan, standar dimensi, serta batas beban yang dinyatakan.</li><li>Cocokkan jumlah bidang geser dan konfigurasi pemasangan dengan petunjuk produk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Katalog pabrikan adalah sumber data produk tertentu; angka kapasitas hanya berlaku pada definisi pemasangan, material, dan kondisi yang dinyatakan di sana.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika katalog memberikan kapasitas geser izin P_izin, pemeriksaan langsungnya P_kerja ≤ P_izin. Jika hanya memberi τ_izin, hitung τ_avg = P/(nA_s) dengan luas efektif yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog pin menyatakan kapasitas izin 7,5 kN untuk konfigurasi tertentu. Beban kerja 5,0 kN memberi pemakaian 5,0/7,5 = 0,667 dan memenuhi batas katalog. Latihan: kapasitas izin 9 kN, beban 6 kN; hitung rasio pemakaian (kunci: 0,667).</p>
<h4>Batas Cakupan</h4><p>Jangan memindahkan rating satu konfigurasi ke sambungan lain, atau menganggap diameter ulir sebagai diameter batang polos.</p>
<h4>Keterkaitan</h4><p>Jika rating katalog tidak tersedia, minta data teknis pemasok; jangan membuat-buat nilai izin dari kekuatan tarik saja.</p>
<p><strong>Sumber:</strong> Katalog dan lembar data resmi pabrikan; ASTM E8/E8M bukan katalog kapasitas pin atau baut.</p>
</details>
<details>
<summary><h3>F. Tegangan Geser pada Penampang dan Sambungan Sederhana: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi kesalahan aritmetika, satuan, dan pemodelan melalui pendekatan independen yang sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Ulangi hitung dengan satuan konsisten dan luas dalam mm².</li><li>Bandingkan jumlah gaya pada benda bebas dengan gaya yang diteruskan sambungan.</li><li>Periksa orde besaran serta pengaruh perubahan diameter.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah pengujian hasil menggunakan cara kedua yang independen, misalnya estimasi kapasitas dari tegangan izin atau perhitungan luas dengan satuan alternatif.</p>
<h4>Rumus &amp; prosedur</h4><p>Kapasitas nominal berbasis batas izin dapat diperkirakan P_izin = nA_sτ_izin. Untuk penampang bulat, A_s = πd²/4.</p>
<h4>Contoh &amp; latihan</h4><p>Pin 12 mm, dua bidang, τ_izin 50 MPa: A_s = 113,10 mm² dan P_izin = 2×113,10×50 = 11.310 N, atau 11,3 kN. Cek balik pada 8 kN memberi τ = 8.000/(2×113,10) = 35,4 MPa. Latihan: d = 10 mm, satu bidang, τ_izin = 40 MPa (kunci: P_izin = 3,14 kN).</p>
<h4>Batas Cakupan</h4><p>Kecocokan dua hitungan tidak membuktikan model benar apabila keduanya memakai asumsi yang sama-sama keliru.</p>
<h4>Keterkaitan</h4><p>Gunakan keseimbangan statika untuk memastikan gaya internal; analisis tegangan rinci memerlukan model lebih lanjut.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials; Hibbeler, Engineering Mechanics: Statics.</p>
</details>
<details>
<summary><h3>G. Tegangan Geser pada Penampang dan Sambungan Sederhana: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kekeliruan ukur dan pemasangan yang membuat hitungan ideal tidak mewakili komponen terpasang.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menghitung dua bidang geser bila susunan fisik hanya menyediakan satu bidang.</li><li>Ukur diameter pada bagian yang benar-benar melintasi bidang geser.</li><li>Catat kelonggaran, kondisi lubang, dan ketidaksejajaran sebelum menetapkan model.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika rumus yang benar digunakan pada geometri, luas efektif, atau jalur beban yang keliru. Akibatnya, nilai hitung dapat tampak meyakinkan tetapi tidak menggambarkan sambungan nyata.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk n bidang yang benar-benar aktif, τ_avg = V/(nA_s). Jangan menaikkan n berdasarkan jumlah pelat semata; telusuri setiap antarmuka geser pada gambar rakitan.</p>
<h4>Contoh &amp; latihan</h4><p>Baut berdiameter 8 mm membawa 2.000 N. Satu bidang memberi τ = 2.000/50,27 = 39,8 MPa; menganggap dua bidang tanpa dasar menghasilkan 19,9 MPa dan meremehkan tegangan. Latihan: beban 1.500 N, d = 6 mm, satu bidang (kunci: 53,1 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan visual bengkel tidak menggantikan inspeksi, pengukuran presisi, atau persetujuan teknis untuk komponen kritis.</p>
<h4>Keterkaitan</h4><p>Dokumentasikan kondisi aktual dan bandingkan dengan gambar kerja serta persyaratan pabrikan sebelum menerima hasil hitung.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; gambar kerja dan petunjuk pemasangan resmi komponen.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Tegangan Lentur dan Torsi sebagai Tegangan Kerja Komponen Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan tegangan lentur dan torsi dengan pemeriksaan komponen serta keputusan desain praktis. Angka tegangan dipakai sebagai besaran kerja; penilaian rinci sifat material dan teori kegagalan berada di luar cakupan bab ini.</p>
<details>
<summary><h3>A. Tegangan Lentur dan Torsi sebagai Tegangan Kerja Komponen Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali akibat lentur dan torsi pada komponen sebelum menetapkan batas kerja dan langkah pencegahan.</p>
<h4>Poin bahasan</h4><ul><li>Momen lentur menimbulkan tegangan normal yang berubah sepanjang penampang; serat terluar menerima nilai terbesar.</li><li>Torsi menghasilkan tegangan geser, dengan nilai maksimum pada permukaan poros bulat pejal.</li><li>Retak lelah, luluh lokal, dan deformasi berlebihan merupakan gejala yang harus dibedakan saat inspeksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk poros bulat pejal, tegangan lentur maksimum dapat diperkirakan dengan σ = 32M/(πd³), sedangkan tegangan geser akibat torsi maksimum ialah τ = 16T/(πd³). Keduanya adalah besaran kerja elastis, bukan kriteria kegagalan gabungan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = Mc/I; τ = Tr/J. Untuk poros bulat pejal, I = πd⁴/64 dan J = πd⁴/32.</p>
<h4>Contoh &amp; latihan</h4><p>Poros baja berdiameter 20 mm menerima M = 120 N·m dan T = 40 N·m. Tegangan lentur = 32(120.000)/(π·20³) = 152,8 MPa; tegangan geser = 16(40.000)/(π·20³) = 25,5 MPa. Nilai ini belum menggabungkan pengaruh beban. Latihan: jika M menjadi 150 N·m pada poros sama, berapa σ? (kunci: 191,0 MPa).</p>
<h4>Batas Cakupan</h4><p>Angka tersebut tidak menetapkan umur lelah atau faktor keamanan; pembebanan berulang dan takik perlu dianalisis terpisah.</p>
<h4>Keterkaitan</h4><p>Pembahasan ini memakai definisi tegangan dari bab sebelumnya dan menyiapkan pemeriksaan komponen pada subbab berikutnya.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>B. Tegangan Lentur dan Torsi sebagai Tegangan Kerja Komponen Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerjemahkan kebutuhan mekanis menjadi parameter katalog yang dapat dibandingkan secara konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan satuan, jenis beban, putaran, dan kondisi pemasangan sama dengan asumsi pabrikan.</li><li>Periksa kapasitas momen atau torsi, diameter poros, serta batas lendutan bila dicantumkan.</li><li>Gunakan data material katalog sebagai acuan awal, bukan pengganti verifikasi kondisi layanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan katalog adalah pencocokan kapasitas terukur komponen terhadap tuntutan desain dalam kondisi yang dinyatakan produsennya. Untuk baja A36, E = 200 GPa dan tegangan luluh acuan sy = 250 MPa; angka ini tidak otomatis menjadi rating komponen katalog.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sambungan atau poros yang dibatasi torsi, rasio pemanfaatan sederhana ialah U = Tkerja/Tizin. Nilai U di bawah satu diperlukan, dengan cadangan sesuai standar dan layanan.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog kopling mencantumkan torsi izin 80 N·m pada kondisi rujukan. Jika mesin menuntut 52 N·m, U = 52/80 = 0,65, sehingga kapasitas nominal mencukupi sebelum koreksi layanan. Latihan: beban 68 N·m dengan rating 80 N·m menghasilkan U berapa? (kunci: 0,85).</p>
<h4>Batas Cakupan</h4><p>Rating katalog dapat berubah akibat temperatur, kejut, keselarasan, pelumasan, atau siklus kerja; gunakan faktor koreksi yang benar-benar diberikan pabrikan.</p>
<h4>Keterkaitan</h4><p>Hasil penyaringan katalog perlu diperiksa secara independen dengan model mekanika dan dimensi aktual komponen.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; katalog teknis produsen komponen yang dipilih.</p>
</details>
<details>
<summary><h3>C. Tegangan Lentur dan Torsi sebagai Tegangan Kerja Komponen Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memastikan hasil perangkat lunak atau katalog selaras dengan perhitungan sederhana yang dapat ditelusuri.</p>
<h4>Poin bahasan</h4><ul><li>Gambar diagram benda bebas untuk memperoleh reaksi dan momen internal.</li><li>Periksa lokasi penampang kritis, geometri, serta konsistensi unit sebelum menghitung.</li><li>Bandingkan hasil analitis dengan keluaran numerik dan telusuri selisih yang berarti.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah perhitungan independen berbasis keseimbangan dan hubungan tegangan elastis untuk menguji kewajaran hasil desain, bukan sertifikasi kekuatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk balok persegi panjang, σmaks = Mc/I = 6M/(bh²). Untuk poros bulat, gunakan τmaks = 16T/(πd³).</p>
<h4>Contoh &amp; latihan</h4><p>Balok berukuran b = 30 mm dan h = 50 mm menerima momen 0,45 kN·m. Dengan M = 450.000 N·mm, σmaks = 6(450.000)/(30·50²) = 36 MPa. Jika simulasi melaporkan 360 MPa, periksa masukan satuan atau orientasi penampang. Latihan: untuk M = 0,60 kN·m pada geometri sama, tentukan tegangan. (kunci: 48 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus balok mengandaikan perilaku elastis dan geometri prismatik; kondisi tumpuan serta konsentrasi tegangan lokal tidak tercakup.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi pembacaan katalog dengan jejak hitung yang mudah diaudit.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>D. Tegangan Lentur dan Torsi sebagai Tegangan Kerja Komponen Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan pengukuran dan interpretasi yang dapat membuat estimasi tegangan menyimpang dari kondisi nyata.</p>
<h4>Poin bahasan</h4><ul><li>Mengukur diameter pada bagian aus, bukan pada bidang yang mewakili penampang kerja.</li><li>Mencampur N·m dengan N·mm sehingga hasil tegangan berubah seribu kali.</li><li>Mengabaikan alur pasak, bahu poros, dan tanda retak saat pemeriksaan visual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika asumsi hitungan tidak sesuai dengan geometri atau pembebanan komponen terpasang. Pada poros bulat, kapasitas tegangan berbanding terbalik dengan pangkat tiga diameter.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = 32M/(πd³). Karena ketergantungan kubik, perubahan kecil pada d dapat memberi perubahan besar pada hasil hitung.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk M = 100 N·m, d = 20 mm menghasilkan σ = 32(100.000)/(π·20³) = 127,3 MPa. Jika diameter aktual hanya 18 mm, σ menjadi 174,6 MPa. Latihan: hitung tegangan pada M sama dan d = 25 mm. (kunci: 65,2 MPa).</p>
<h4>Batas Cakupan</h4><p>Contoh mengabaikan takik dan beban berulang; jangan menyimpulkan aman hanya dari tegangan nominal hasil ukur.</p>
<h4>Keterkaitan</h4><p>Temuan bengkel harus dikembalikan ke hitungan dan batas komponen sebelum keputusan akhir ditetapkan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>E. Tegangan Lentur dan Torsi sebagai Tegangan Kerja Komponen Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan desain yang dapat dijelaskan melalui tuntutan beban, kapasitas, dan batas analisis.</p>
<h4>Poin bahasan</h4><ul><li>Dokumentasikan beban puncak, geometri terpilih, material, serta sumber data katalog.</li><li>Pilih dimensi yang memberi cadangan memadai tanpa mengklaim keamanan dari satu tegangan saja.</li><li>Tentukan kebutuhan uji, inspeksi, atau analisis lanjutan berdasarkan ketidakpastian layanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah penetapan konfigurasi kerja beserta alasan teknis dan kondisi berlakunya. Modulus elastisitas Young baja A36 sebesar 200 GPa membantu menghitung respons elastis, tetapi tidak sendirian menentukan kelayakan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk poros bulat pejal, d minimum dari batas lentur nominal dapat diperkirakan dengan d = [32M/(πσizin)]^(1/3). Persamaan ini tidak menggabungkan torsi.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan M = 100 N·m dan σizin kerja yang ditetapkan 100 MPa, d minimum = [32(100.000)/(π·100)]^(1/3) = 21,7 mm; pilih ukuran praktis 24 mm, lalu evaluasi torsi dan detail geometri. Latihan: untuk M = 150 N·m pada batas sama, cari d minimum. (kunci: 24,8 mm).</p>
<h4>Batas Cakupan</h4><p>Nilai σizin harus berasal dari kriteria proyek yang sah; rumus tidak menilai lelah, luluh gabungan, atau konsentrasi tegangan.</p>
<h4>Keterkaitan</h4><p>Keputusan ini merangkum pembacaan mode gagal, seleksi katalog, hitungan silang, dan hasil inspeksi.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Regangan Aksial dan Regangan Geser serta Satuannya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan cara menyatakan perubahan bentuk aksial dan geser, memeriksa satuannya, lalu menggunakan hasil tersebut untuk keputusan teknik. Nilai sifat material dipakai sebagai data kerja; pembahasan karakterisasi dan prosedur uji tarik mengikuti Buku 05.</p>
<details>
<summary><h3>A. Regangan Aksial dan Regangan Geser serta Satuannya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan pengukuran deformasi yang dapat mengubah penilaian komponen, meskipun angka tegangan telah dihitung dengan benar.</p>
<h4>Poin bahasan</h4><ul><li>Regangan aksial membandingkan pertambahan panjang dengan panjang ukur awal, bukan dengan panjang sesudah dibebani.</li><li>Regangan geser menyatakan perubahan sudut antara dua garis yang semula saling tegak lurus; untuk sudut kecil, nilainya dalam radian.</li><li>Regangan tidak berdimensi, tetapi pelaporan mikroregangan membantu membedakan perubahan kecil dari resolusi alat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk batang, ε adalah perubahan panjang dibagi panjang awal. Untuk geser kecil, γ adalah perubahan sudut dalam radian, bukan derajat tanpa konversi.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = ΔL/L₀; γ ≈ tan θ ≈ θ, dengan θ dalam radian. 1 mε = 10⁻³ dan 1 με = 10⁻⁶.</p>
<h4>Contoh &amp; latihan</h4><p>Batang ukur 500 mm bertambah 0,25 mm: ε = 0,25/500 = 0,0005 = 500 με. Sudut geser 0,002 rad setara 0,002. Kekeliruan memakai 0,25/500,25 memberi hasil sedikit berbeda dan tidak mengikuti definisi panjang awal. Latihan: pelat mengalami pergeseran 0,6 mm pada tinggi 300 mm; tentukan γ kecil (kunci: 0,002 rad).</p>
<h4>Batas Cakupan</h4><p>Pendekatan sudut kecil tidak tepat untuk rotasi besar; deformasi plastis dan konsentrasi lokal memerlukan penilaian tambahan.</p>
<h4>Keterkaitan</h4><p>Kesalahan membaca dial indikator atau memasukkan panjang ukur aktual dapat merambat ke perhitungan modulus dan kelonggaran rakitan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk istilah panjang ukur uji tarik.</p>
</details>
<details>
<summary><h3>B. Regangan Aksial dan Regangan Geser serta Satuannya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan besaran regangan sebagai dasar keputusan akhir ketika batas deformasi layanan lebih menentukan daripada kapasitas kekuatan.</p>
<h4>Poin bahasan</h4><ul><li>Keputusan harus membandingkan deformasi hasil analisis dengan batas fungsi, misalnya kelurusan poros atau kesesuaian sambungan.</li><li>Pilih satuan konsisten sebelum membandingkan nilai; mikroregangan tidak boleh dibaca seolah-olah regangan biasa.</li><li>Periksa apakah model elastis berlaku pada beban puncak yang ditetapkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan layanan adalah perubahan bentuk relatif pada kondisi operasi yang dinilai, bukan sifat tunggal material yang menjamin kelayakan rancangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk aksial elastis linier: ε = σ/E. Untuk geser elastis: γ = τ/G. Hubungan ini memerlukan tegangan di wilayah elastis.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 pada σ = 120 MPa memberi ε = 120/200 000 = 0,0006, atau 600 με. Jika batas proyek 700 με, hasil memenuhi kriteria regangan tersebut; pemeriksaan kekuatan dan sambungan tetap diperlukan. Latihan: aluminium 6061-T6 menerima σ = 69 MPa; cari ε dengan E = 69 GPa (kunci: 0,001 atau 1 000 με).</p>
<h4>Batas Cakupan</h4><p>Nilai ambang layanan berasal dari fungsi dan spesifikasi proyek; angka contoh bukan batas umum bagi semua mesin.</p>
<h4>Keterkaitan</h4><p>Keputusan berbasis deformasi melengkapi pemeriksaan tegangan, tetapi tidak menggantikan analisis kelelahan atau teori kegagalan.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>C. Regangan Aksial dan Regangan Geser serta Satuannya: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi agar catatan perhitungan, gambar teknik, dan data pengukuran dapat ditafsirkan tanpa pertukaran besaran.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan ε untuk regangan normal dan γ untuk regangan geser; keduanya merupakan besaran tanpa dimensi.</li><li>Tulis subskrip bila arah perlu dibedakan, seperti εₓ atau γₓᵧ.</li><li>Nyatakan skala pelaporan secara eksplisit, terutama saat memakai με.</li></ul>
<h4>Definisi &amp; notasi</h4><p>εₓ menandai perubahan relatif pada arah x; γₓᵧ menunjukkan distorsi sudut pada bidang yang dibentuk arah x dan y.</p>
<h4>Rumus &amp; prosedur</h4><p>εₓ = ΔLₓ/Lₓ₀; γₓᵧ ≈ Δuᵧ/Δx untuk perpindahan kecil dan geometri geser sederhana. Satuan SI formalnya 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pita ukur pada arah x menunjukkan panjang awal 80 mm dan pertambahan 0,016 mm. Maka εₓ = 0,0002 = 200 με. Menulis hanya “200” tanpa skala berisiko dibaca sebagai angka tak berdimensi 200. Latihan: spesimen 40 mm memanjang 0,008 mm; laporkan ε dan με (kunci: 0,0002; 200 με).</p>
<h4>Batas Cakupan</h4><p>Notasi tensor regangan penuh tidak dikembangkan di sini; untuk keadaan multiaxial rujuk pembahasan mekanika lanjutan yang sesuai.</p>
<h4>Keterkaitan</h4><p>Indeks arah menjadi penting saat regangan diukur dengan roset; interpretasi keadaan tegangan berada di luar cakupan bab ini.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>D. Regangan Aksial dan Regangan Geser serta Satuannya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan persamaan kerja yang sesuai dengan jenis perubahan bentuk serta mengenali syarat pemakaiannya sebelum melakukan substitusi angka.</p>
<h4>Poin bahasan</h4><ul><li>Regangan normal teknik memakai perubahan panjang terhadap ukuran mula-mula.</li><li>Hubungan regangan dengan tegangan melalui modulus hanya berlaku dalam rentang elastis linier dan untuk kondisi material yang sesuai.</li><li>Regangan geser dihitung dari geometri deformasi atau dari τ/G pada respons elastis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan teknik mengukur perubahan relatif dimensi awal, sedangkan regangan geser mengukur perubahan sudut; keduanya tidak memiliki satuan panjang.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = (L − L₀)/L₀; γ ≈ δ/h untuk geser sederhana; ε = σ/E dan γ = τ/G bila elastis linier.</p>
<h4>Contoh &amp; latihan</h4><p>Sambungan berlapis setebal 12 mm bergeser 0,018 mm. γ ≈ δ/h = 0,018/12 = 0,0015 rad. Hasil geometri tidak memerlukan nilai G, tetapi tegangan geser elastis dapat dicari sebagai τ = Gγ jika modulus diketahui dan asumsi terpenuhi. Latihan: blok 25 mm bergeser 0,025 mm; tentukan γ (kunci: 0,001).</p>
<h4>Batas Cakupan</h4><p>Rumus sederhana mengabaikan variasi regangan sepanjang penampang, efek ujung, dan perilaku nonlinier; bentuk besar memerlukan ukuran regangan yang lebih sesuai.</p>
<h4>Keterkaitan</h4><p>Modulus Young dan modulus geser menghubungkan respons elastis dengan tegangan, bukan mendefinisikan regangan itu sendiri.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Regangan Aksial dan Regangan Geser serta Satuannya: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan urutan hitung yang dapat diaudit dari pengumpulan data sampai pemeriksaan kewajaran hasil.</p>
<h4>Poin bahasan</h4><ul><li>Catat dimensi awal dan jenis perubahan yang hendak dinilai.</li><li>Samakan satuan panjang sebelum membagi, kemudian pertahankan angka penting yang sepadan dengan alat.</li><li>Konversikan ke mikroregangan hanya setelah memperoleh nilai tanpa dimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan terhitung adalah rasio perubahan geometri terhadap ukuran acuan sebelum pembebanan; tanda positif umumnya menyatakan pemanjangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan aksial: ΔL = L − L₀, lalu ε = ΔL/L₀. Untuk geser kecil, gunakan γ ≈ δ/h.</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah batang panjang awal 1,2 m menjadi 1,2009 m. Langkah pertama, ΔL = 0,0009 m; berikutnya ε = 0,0009/1,2 = 0,00075 = 750 με. Pastikan kedua panjang memakai meter sebelum pembagian. Latihan: L₀ = 250 mm, L = 250,05 mm; hitung ε (kunci: 0,0002 atau 200 με).</p>
<h4>Batas Cakupan</h4><p>Urutan ini mengasumsikan pengukuran mewakili bagian yang dianalisis; kelonggaran alat dan suhu dapat memengaruhi pembacaan.</p>
<h4>Keterkaitan</h4><p>Nilai ε dapat diteruskan ke hukum Hooke hanya sesudah pemeriksaan rentang elastis dan modulus material.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>F. Regangan Aksial dan Regangan Geser serta Satuannya: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca informasi regangan pada tabel atau grafik tanpa menyamakan skala, jenis sumbu, maupun konteks pengujiannya.</p>
<h4>Poin bahasan</h4><ul><li>Periksa label sumbu, awalan satuan, serta apakah skala regangan ditulis sebagai pecahan, persen, atau mikroregangan.</li><li>Pada diagram tegangan-regangan, kemiringan bagian elastis berkaitan dengan modulus Young; regangan pada titik tertentu harus dibaca dari skala horizontal.</li><li>Nilai grafik spesimen tidak otomatis mewakili komponen dengan geometri atau kondisi berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembacaan regangan grafik adalah koordinat deformasi relatif pada keadaan yang ditandai, sedangkan tabel dapat menyajikan nilai nominal atau hasil pengujian tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Konversi persen ke bentuk pecahan: ε = ε(%) / 100. Konversi mikroregangan: ε = ε(με) × 10⁻⁶.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel mencantumkan 0,12% untuk regangan aksial. Bentuk pecahannya 0,12/100 = 0,0012, setara 1 200 με. Jangan menafsirkan 0,12% sebagai 0,12. Latihan: grafik memberi γ = 350 με; ubah menjadi desimal (kunci: 0,00035).</p>
<h4>Batas Cakupan</h4><p>Resolusi pembacaan grafik terbatas oleh ketebalan garis dan skala; prosedur uji tarik serta sifat material dirujuk ke Buku 05.</p>
<h4>Keterkaitan</h4><p>Interpretasi titik luluh, kekuatan ultimit, dan keuletan merupakan konteks diagram material, bukan pengganti definisi regangan kerja.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Buku 05, Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi penggunaan Hukum Hooke pada respons elastis linier, lalu menghubungkan persamaan dengan pembacaan data, pemilihan komponen, dan pemeriksaan hasil. Nilai sifat material dipakai sebagai data kerja; pembahasan lengkap sifat material serta prosedur uji tarik mengacu pada Buku 05.</p>
<details>
<summary><h3>A. Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan hubungan tegangan, regangan, dan perubahan panjang untuk analisis elastis linier.</p>
<h4>Poin bahasan</h4><ul><li>Untuk beban aksial, tegangan normal rata-rata ialah σ = P/A dan regangan aksial ε = δ/L.</li><li>Dalam daerah elastis garis lurus, σ = Eε; batang prismatis berpenampang seragam memberi δ = PL/(AE).</li><li>Asumsi kerja mencakup material homogen, respons elastis linier, deformasi kecil, dan beban aksial sentris.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus Young E adalah kemiringan segmen linier awal diagram tegangan-regangan, bukan batas kekuatan material. Bila beban dilepas dalam daerah elastis, bentuk awal dipulihkan dalam kerangka model ini.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = Eε; δ = PL/(AE). Tegangan dinyatakan dalam Pa, regangan tanpa satuan, dan E dalam Pa.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 dengan L = 2 m, A = 100 mm², P = 10 kN, E = 200 GPa mengalami σ = 100 MPa, ε = 0,0005, dan δ = 0,10 mm. Ketiganya konsisten dengan persamaan kerja. Latihan: jika panjang batang 1 m dengan data lain sama, berapa pertambahannya? (kunci: 0,05 mm).</p>
<h4>Batas Cakupan</h4><p>Jangan menerapkan kemiringan awal setelah luluh, pada beban eksentris, atau saat perubahan geometri besar. Tegangan lokal di takik tidak terwakili oleh tegangan rata-rata.</p>
<h4>Keterkaitan</h4><p>Pembahasan ini menyediakan model untuk subbab perhitungan, tetapi bukan pengganti analisis lentur, torsi, atau keadaan tegangan gabungan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>B. Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan perhitungan yang dapat ditelusuri dari data geometri dan beban hingga deformasi.</p>
<h4>Poin bahasan</h4><ul><li>Samakan satuan sebelum substitusi; gunakan N, mm, dan MPa karena 1 MPa = 1 N/mm².</li><li>Tentukan luas penampang yang menahan gaya, lalu hitung σ = P/A dan bandingkan dengan batas elastis yang tersedia.</li><li>Hitung ε = σ/E, kemudian δ = εL; periksa apakah hasil masih sesuai asumsi model.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur berantai berarti setiap besaran antara dicatat, sehingga kesalahan konversi atau pemilihan luas efektif dapat ditemukan sebelum hasil akhir dipakai.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang bersegmen, δ total = Σ(PᵢLᵢ/AᵢEᵢ), bila gaya aksial tiap segmen dan modulusnya diketahui.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6 memiliki P = 8 kN, A = 80 mm², L = 500 mm, E = 69.000 MPa. Maka σ = 8.000/80 = 100 MPa; ε = 100/69.000 = 0,001449; δ = 0,7246 mm. Nilai tegangan berada di bawah sy = 276 MPa, tetapi pemeriksaan desain lain tetap diperlukan. Latihan: berapa δ bila panjang menjadi 750 mm? (kunci: 1,087 mm).</p>
<h4>Batas Cakupan</h4><p>Jangan membulatkan hasil antara terlalu dini. Bila gaya atau luas berubah sepanjang batang, pecah model menjadi segmen dan hitung kontribusi masing-masing.</p>
<h4>Keterkaitan</h4><p>Urutan ini mengubah persamaan pada subbab A menjadi alur hitung praktis; pemilihan batas kekuatan dibahas terpisah pada subbab D.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>C. Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca data elastis dari tabel atau diagram tanpa menyamakan modulus dengan kekuatan tarik.</p>
<h4>Poin bahasan</h4><ul><li>Pada diagram tegangan-regangan, kemiringan bagian linier adalah E; sumbu dan satuan harus diperiksa sebelum membaca nilai.</li><li>Tabel dapat mencantumkan modulus, rasio Poisson, tegangan luluh, dan kekuatan tarik sebagai properti berbeda.</li><li>Nilai tabel merupakan acuan material tertentu; kondisi produk, arah, dan standar pengujian dapat memengaruhi penerapannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Titik luluh menandai awal deformasi plastis menurut kriteria yang digunakan, sedangkan kekuatan tarik maksimum adalah tegangan teknik puncak. Keduanya bukan kemiringan elastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari dua titik linier, E ≈ (σ₂ − σ₁)/(ε₂ − ε₁). Pastikan regangan berupa bilangan desimal, bukan persen tanpa konversi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kuningan dengan E = 105 GPa, data linier ε₁ = 0,0002 dan ε₂ = 0,0006 memberi perubahan tegangan 42 MPa. Kemiringannya 42/0,0004 = 105.000 MPa = 105 GPa. Latihan: jika Δσ = 21 MPa dan Δε = 0,0002, tentukan E. (kunci: 105 GPa).</p>
<h4>Batas Cakupan</h4><p>Data pada buku ini tidak menetapkan prosedur uji tarik atau variasi mutu produk. Rujuk Buku 05 dan dokumen material yang berlaku sebelum menetapkan nilai desain.</p>
<h4>Keterkaitan</h4><p>Pembacaan kemiringan melengkapi perhitungan regangan, sementara interpretasi luluh dan keuletan dirujuk, bukan dikembangkan, di sini.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; ASTM E8/E8M; Buku 05, Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>D. Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah tegangan kerja berada di bawah batas yang ditetapkan dengan faktor keamanan yang sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Untuk pemeriksaan luluh sederhana, tegangan izin dapat ditetapkan sebagai sy/n, dengan sy kekuatan luluh dan n faktor keamanan.</li><li>Syarat σkerja ≤ σizin hanya berlaku bila kriteria luluh tepat untuk kasus dan pembebanan yang dinilai.</li><li>Faktor keamanan harus mengikuti standar, konsekuensi kegagalan, ketidakpastian beban, serta ketentuan proyek.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah rasio batas kekuatan terpilih terhadap tuntutan kerja menurut definisi desain yang dipakai; nilainya bukan pengganti penilaian risiko.</p>
<h4>Rumus &amp; prosedur</h4><p>n = sy/σkerja untuk pemeriksaan luluh aksial sederhana. Luas minimum ideal: Amin = nP/sy.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 menahan P = 12 kN pada A = 100 mm², sehingga σkerja = 120 MPa. Dengan sy = 250 MPa, n aktual = 250/120 = 2,08. Untuk n sasaran 2, luas minimum ideal ialah 2(12.000)/250 = 96 mm². Latihan: pada A = 120 mm², cari n aktual. (kunci: 2,50).</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini tidak menguji tekuk, sambungan, kelelahan, konsentrasi tegangan, ataupun teori kegagalan untuk tegangan gabungan.</p>
<h4>Keterkaitan</h4><p>Hasilnya memberi saringan awal sebelum komponen dipilih; kasus multiaxial dan kriteria kegagalan berada di Buku 38.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kegagalan yang dapat muncul ketika respons elastis linier dianggap berlaku tanpa pemeriksaan pendamping.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan melewati luluh menyebabkan deformasi permanen, sehingga prediksi pemulihan penuh tidak lagi sah.</li><li>Patah dapat terjadi sebelum atau sesudah deformasi besar, bergantung material dan kondisi pembebanan.</li><li>Batang tekan ramping dapat kehilangan kestabilan meskipun tegangan rata-ratanya belum mencapai luluh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah cara komponen kehilangan fungsi, misalnya deformasi permanen, retak, patah, atau ketidakstabilan. Perhitungan Hooke sendiri hanya menggambarkan respons elastis ideal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tarik aksial, σ = P/A menjadi indikator awal; untuk batang tekan panjang, kapasitas tekuk Euler ideal Pcr = π²EI/(KL)² memerlukan pemeriksaan tersendiri.</p>
<h4>Contoh &amp; latihan</h4><p>Batang tarik baja dengan P = 15 kN dan A = 50 mm² memiliki σ = 300 MPa, melebihi sy A36 = 250 MPa; prediksi elastis tidak layak dipakai sebagai keadaan aman. Latihan: berapa tegangan bila gaya turun menjadi 10 kN? (kunci: 200 MPa).</p>
<h4>Batas Cakupan</h4><p>Contoh hanya menyaring luluh aksial; tidak menetapkan umur lelah, ketangguhan retak, atau kapasitas tekuk nyata. Efek sambungan dan cacat perlu dinilai terpisah.</p>
<h4>Keterkaitan</h4><p>Penyaringan ini menjelaskan mengapa hasil subbab A sampai D bukan sertifikasi keselamatan menyeluruh.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Buku 05, Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>F. Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengubah kebutuhan analisis menjadi kriteria penyaringan katalog yang dapat diverifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Catat beban, panjang, ruang tersedia, lingkungan, jenis sambungan, dan batas deformasi sebelum membandingkan produk.</li><li>Periksa apakah katalog menyatakan mutu, kondisi pasokan, satuan, toleransi, dan nilai minimum atau tipikal.</li><li>Gunakan dimensi aktual komponen, bukan hanya ukuran nominal, ketika menghitung luas penahan beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penyaringan katalog adalah seleksi awal terhadap kandidat berdasar tuntutan mekanis dan data terdokumentasi; persetujuan akhir tetap mengikuti spesifikasi serta penilaian rekayasa.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang tarik elastis, A ≥ P/σizin dan δ = PL/(AE); kedua syarat harus diperiksa secara bersamaan.</p>
<h4>Contoh &amp; latihan</h4><p>Kebutuhan batang A36: P = 20 kN, L = 1.000 mm, n = 2. Dengan sy = 250 MPa, σizin = 125 MPa dan A minimum = 160 mm². Bila katalog menawarkan batang dengan luas efektif 180 mm², σ = 111,1 MPa; δ = 20.000(1.000)/(180×200.000) = 0,556 mm. Latihan: berapa δ untuk luas 200 mm²? (kunci: 0,500 mm).</p>
<h4>Batas Cakupan</h4><p>Angka katalog ilustratif bukan klaim produk pabrikan. Verifikasi sertifikat, toleransi, korosi, ulir, sambungan, dan faktor desain yang diwajibkan.</p>
<h4>Keterkaitan</h4><p>Metode ini menerapkan persamaan elastis sebagai alat memilih, bukan sebagai pengganti pemeriksaan teknis pemasok.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; katalog dan sertifikat pabrikan yang berlaku.</p>
</details>
<details>
<summary><h3>G. Hukum Hooke dan Daerah Elastis Garis Lurus Diagram Uji: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendeteksi kekeliruan aritmetika, satuan, maupun interpretasi melalui pemeriksaan independen sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Lakukan pemeriksaan dimensi: PL/(AE) harus menghasilkan panjang.</li><li>Bandingkan hasil dengan perkiraan orde besaran dan hubungan proporsional terhadap beban, panjang, luas, serta modulus.</li><li>Gunakan jalur alternatif, misalnya menghitung regangan lebih dahulu lalu mengalikannya dengan panjang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi hasil melalui hubungan atau pendekatan kedua yang tidak sekadar menyalin urutan hitung awal.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = P/(AE); δ = εL. Untuk beban tetap, penggandaan A atau E membagi δ menjadi setengah dalam model linier.</p>
<h4>Contoh &amp; latihan</h4><p>Batang kuningan, P = 5 kN, A = 50 mm², L = 600 mm, E = 105.000 MPa: σ = 100 MPa; ε = 100/105.000 = 0,0009524; δ = 0,571 mm. Jalur langsung memberi 5.000×600/(50×105.000) = 0,571 mm. Latihan: jika luas menjadi 100 mm², hitung δ. (kunci: 0,286 mm).</p>
<h4>Batas Cakupan</h4><p>Kesamaan dua hitungan tidak membuktikan data masukan benar. Validasi beban, geometri, kondisi tumpuan, dan sifat material secara terpisah.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan independen menutup alur bab dan menyiapkan hasil untuk telaah desain yang lebih luas.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Diagram Tegangan Regangan: Titik Luluh, Kuat Maksimum, dan Putus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan bentuk diagram tegangan-regangan dengan keputusan praktis tentang batas kerja, pemilihan komponen, dan pemeriksaan di bengkel. Nilai sifat material dipakai sebagai data kerja; pembahasan prosedur uji tarik dan teori kegagalan berada di luar cakupan bab.</p>
<details>
<summary><h3>A. Diagram Tegangan Regangan: Titik Luluh, Kuat Maksimum, dan Putus: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas tegangan kerja dengan membedakan awal deformasi permanen dari kekuatan tarik maksimum.</p>
<h4>Poin bahasan</h4><ul><li>Untuk pembebanan statik pada bahan ulet, titik luluh sering dijadikan batas desain agar perubahan bentuk permanen tidak terjadi.</li><li>Faktor keamanan membandingkan kapasitas acuan dengan tegangan kerja, bukan menjamin keselamatan untuk semua kondisi.</li><li>Kuat maksimum dan putus tetap perlu diperiksa ketika konsekuensi patah atau beban berubah menjadi penentu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap luluh ialah n = sy/σkerja, dengan sy sebagai tegangan luluh dan σkerja sebagai tegangan normal akibat beban. Batas desain terkait ialah σkerja ≤ sy/n.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = P/A; n_y = sy/σ; untuk baja A36, sy = 250 MPa. Gunakan luas penampang yang sesuai dengan geometri dan arah gaya.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 berluas 100 mm² menerima 10 kN: σ = 10.000/100 = 100 MPa, sehingga n_y = 250/100 = 2,50. Jika sasaran n = 2, luas minimum dari kriteria luluh ialah 2 × 10.000/250 = 80 mm². Latihan: berapa n_y bila gaya 15 kN bekerja pada luas 100 mm²? (kunci: 1,67).</p>
<h4>Batas Cakupan</h4><p>Perhitungan mengasumsikan tegangan aksial merata, beban statik, dan data material representatif; konsentrasi tegangan maupun kelelahan memerlukan analisis lain.</p>
<h4>Keterkaitan</h4><p>Gunakan diagram tegangan-regangan untuk mengenali sy dan su; definisi karakteristik material serta pengujian dirujuk ke Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer & Johnston, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>B. Diagram Tegangan Regangan: Titik Luluh, Kuat Maksimum, dan Putus: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi mekanisme kerusakan yang berkaitan dengan luluh, kekuatan maksimum, dan putus.</p>
<h4>Poin bahasan</h4><ul><li>Luluh berarti regangan permanen mulai berkembang; komponen mungkin belum patah, tetapi ketepatan bentuk atau fungsinya dapat hilang.</li><li>Patah tarik terjadi ketika kapasitas tarik terlampaui, sedangkan patah getas dapat muncul dengan deformasi plastis terbatas.</li><li>Penyempitan lokal pada uji tarik membuat tegangan teknik tidak lagi menggambarkan keadaan lokal setelah beban maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan teknik dihitung dari gaya dibagi luas awal. Regangan teknik ialah pertambahan panjang dibagi panjang ukur awal. Keduanya membentuk kurva yang lazim dipakai untuk membaca sy, su, dan regangan saat putus.</p>
<h4>Rumus &amp; prosedur</h4><p>σt = P/A₀; εt = ΔL/L₀. Untuk bahan ulet, su = Pmaks/A₀ merupakan tegangan teknik maksimum, bukan tegangan lokal tepat di leher.</p>
<h4>Contoh &amp; latihan</h4><p>Spesimen memiliki A₀ = 50 mm² dan Pmaks = 20 kN, sehingga su = 20.000/50 = 400 MPa. Jika panjang ukur awal 50 mm bertambah 12 mm saat putus, regangan teknik putus = 12/50 = 0,24 atau 24%. Latihan: Pmaks 18 kN pada A₀ 60 mm² menghasilkan su berapa? (kunci: 300 MPa).</p>
<h4>Batas Cakupan</h4><p>Angka tersebut tidak menetapkan ketangguhan maupun perilaku retak; interpretasi kurva uji rinci dan prosedur spesimen berada pada Buku 05.</p>
<h4>Keterkaitan</h4><p>Hubungkan bentuk kurva dengan fungsi komponen: deformasi berlebih dan patah adalah konsekuensi berbeda yang sama-sama harus dinilai.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; ASTM E8/E8M, Standard Test Methods for Tension Testing of Metallic Materials.</p>
</details>
<details>
<summary><h3>C. Diagram Tegangan Regangan: Titik Luluh, Kuat Maksimum, dan Putus: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan data katalog secara konsisten dengan keadaan beban dan kriteria tegangan yang relevan.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan grade, kondisi perlakuan, ukuran, dan satuan pada katalog cocok dengan komponen yang dibeli.</li><li>Nilai minimum yang dijamin tidak selalu sama dengan nilai tipikal; dasar desain harus mengikuti spesifikasi proyek.</li><li>Periksa apakah beban menimbulkan tarik, geser, lentur, atau torsi sebelum membandingkan hasil hitung dengan data kekuatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai luluh katalog adalah acuan material yang dinyatakan pabrikan atau standar untuk kondisi tertentu. Tegangan izin diperoleh dengan membagi nilai acuan yang dipilih oleh faktor keamanan yang ditetapkan.</p>
<h4>Rumus &amp; prosedur</h4><p>σizin = sy/n. Untuk tarik aksial, syarat awal ialah P/A ≤ σizin; periksa pula dimensi aktual dan toleransi produk.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat A36 tebal 4 mm dan lebar 25 mm memiliki luas nominal 100 mm². Pada n = 2, σizin = 250/2 = 125 MPa, sehingga beban tarik nominal yang sesuai batas itu 125 × 100 = 12.500 N. Latihan: berapa beban izin untuk luas 80 mm² pada n = 2? (kunci: 10.000 N).</p>
<h4>Batas Cakupan</h4><p>Contoh mengabaikan lubang, sambungan, korosi, variasi dimensi, serta pembebanan berulang; jangan menganggap nilai katalog berlaku tanpa memeriksa catatan produk.</p>
<h4>Keterkaitan</h4><p>Untuk sifat material dan konteks pengujian, gunakan Buku 05; tegangan gabungan dan rancangan detail berada di Buku 37 dan Buku 38.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Shigley, Mechanical Engineering Design; lembar data pabrikan sesuai grade dan kondisi produk.</p>
</details>
<details>
<summary><h3>D. Diagram Tegangan Regangan: Titik Luluh, Kuat Maksimum, dan Putus: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kewajaran hasil analisis dengan estimasi manual dan pemeriksaan satuan.</p>
<h4>Poin bahasan</h4><ul><li>Hitung gaya dalam, luas penampang, lalu tegangan; urutan ini membantu menemukan faktor konversi yang keliru.</li><li>Bandingkan hasil dengan nilai luluh atau kuat tarik material yang benar, bukan dengan angka tanpa identitas grade.</li><li>Periksa skala: gaya dalam newton dan luas dalam mm² menghasilkan N/mm², setara dengan MPa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah evaluasi independen atas besaran dan satuan untuk menemukan kesalahan input atau aritmetika; hasilnya bukan pengganti analisis rinci.</p>
<h4>Rumus &amp; prosedur</h4><p>1 MPa = 1 N/mm²; σ = P/A. Dalam daerah elastis linier, ε = σ/E, selama tegangan masih dalam rentang proporsional.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6 dengan A = 200 mm² menahan 8 kN. Tegangan = 8.000/200 = 40 MPa. Dengan E = 69.000 MPa, regangan elastis perkiraan = 40/69.000 = 0,000580, atau 0,0580%. Nilai 40 MPa berada di bawah sy = 276 MPa. Latihan: untuk σ = 69 MPa, hitung ε elastis. (kunci: 0,001 atau 0,10%).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini memakai tarik aksial sentris dan respons elastis; tidak mencakup tekuk, eksentrisitas, atau perubahan luas.</p>
<h4>Keterkaitan</h4><p>Hukum Hooke memberi pemeriksaan regangan, sementara penetapan sifat material tetap mengikuti acuan Buku 05.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Diagram Tegangan Regangan: Titik Luluh, Kuat Maksimum, dan Putus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan penggunaan nilai kekuatan dan pengukuran sederhana saat pengerjaan komponen.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan tegangan luluh dengan kuat tarik maksimum; keduanya menandai keadaan berbeda pada kurva.</li><li>Luas awal dan luas minimum setelah pemesinan tidak dapat dipertukarkan tanpa menyatakan dasar perhitungan.</li><li>Mengabaikan tanda satuan atau membulatkan dimensi terlalu dini dapat mengubah keputusan ukuran komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan teknik memakai panjang ukur awal, sedangkan perubahan panjang aktual dibaca terhadap panjang tersebut. Modulus Young menghubungkan tegangan dan regangan hanya pada wilayah elastis linier.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = ΔL/L₀; σ = Eε. Untuk kuningan dengan E = 105 GPa, gunakan E = 105.000 MPa bila tegangan dinyatakan dalam MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Batang kuningan sepanjang 500 mm memanjang 0,25 mm. Regangannya 0,25/500 = 0,0005. Estimasi elastis memberi σ = 105.000 × 0,0005 = 52,5 MPa. Latihan: bila batang 400 mm memanjang 0,20 mm, berapa regangannya? (kunci: 0,0005).</p>
<h4>Batas Cakupan</h4><p>Estimasi tegangan hanya sah bila bahan tetap elastis linier dan beban aksial; bila timbul tekukan, retak, atau deformasi permanen, model ini tidak memadai.</p>
<h4>Keterkaitan</h4><p>Catat grade dan kondisi material sebelum menghitung; uraian sifat mekanis serta prosedur uji tarik tersedia di Buku 05.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials; Callister, Materials Science and Engineering; ASTM E8/E8M.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Modulus Elastisitas Young, Modulus Geser, dan Modulus Bulk sebagai Definisi Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan modulus elastisitas sebagai besaran kerja untuk menghubungkan respons material dengan deformasi yang dihitung. Pembahasan menekankan pemeriksaan angka, pemilihan model, dan batas penerapan; pengujian serta uraian sifat material lebih luas mengacu pada Buku 05.</p>
<details>
<summary><h3>A. Modulus Elastisitas Young, Modulus Geser, dan Modulus Bulk sebagai Definisi Kerja: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pembaca menguji kewajaran hasil hitung modulus dengan hubungan elastis isotropik dan perhitungan independen sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan kekakuan aksial, geser, dan volumetrik melalui respons yang diukur.</li><li>Periksa kesesuaian nilai E, G, K, dan angka Poisson untuk bahan isotropik.</li><li>Gunakan satuan seragam sebelum membandingkan hasil kalkulator dengan hitungan manual.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus adalah rasio tegangan terhadap regangan pada rentang elastis linear, dengan jenis tegangan dan regangan yang bersesuaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk bahan isotropik: G=E/[2(1+ν)] dan K=E/[3(1−2ν)]. Nilai hasil harus memakai satuan tegangan seragam.</p>
<h4>Contoh &amp; latihan</h4><p>Baja dengan E=200 GPa dan ν=0,30 memberi G=200/2,60=76,9 GPa serta K=200/2,10=166,7 GPa. Nilai K ini berbeda dari 166,7 GPa yang tercantum pada data acuan; pemeriksaan silang menemukan ketidakselarasan data, bukan alasan mengganti persamaan. Latihan: hitung G untuk E=105 GPa dan ν=0,34 (kunci: 39,2 GPa).</p>
<h4>Batas Cakupan</h4><p>Relasi tersebut berlaku pada elastisitas linear isotropik; bahan anisotropik memerlukan konstanta arah dan model tersendiri.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ini menjadi gerbang sebelum modulus dipakai menghitung lendutan, perubahan bentuk, atau respons tekanan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials; data acuan buku.</p>
</details>
<details>
<summary><h3>B. Modulus Elastisitas Young, Modulus Geser, dan Modulus Bulk sebagai Definisi Kerja: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kesalahan praktis saat nilai modulus dari tabel atau catatan bengkel diterapkan pada komponen nyata.</p>
<h4>Poin bahasan</h4><ul><li>Periksa apakah nilai tabel memakai MPa, GPa, atau satuan lain.</li><li>Jangan menyamakan kekuatan luluh dengan modulus elastisitas.</li><li>Kenali pengaruh kondisi pengekangan terhadap perubahan dimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E mengukur kekakuan aksial elastis, G mengaitkan tegangan geser dengan regangan geser, sedangkan K mengaitkan tekanan hidrostatik dengan perubahan volume relatif.</p>
<h4>Rumus &amp; prosedur</h4><p>ε=σ/E, γ=τ/G, dan ΔV/V=−p/K untuk tekanan hidrostatik p positif dalam konvensi tekan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja ber-E=200 GPa menerima 100 MPa secara aksial: ε=100/200.000=0,0005. Memasukkan 200 alih-alih 200.000 MPa menghasilkan ε=0,5, seribu kali terlalu besar. Latihan: untuk τ=30 MPa dan G=25.900 MPa, cari γ (kunci: 0,00116).</p>
<h4>Batas Cakupan</h4><p>Rumus sederhana mengandaikan respons linear dan deformasi kecil; sambungan, celah, suhu, serta plastisitas dapat mengubah respons rakitan.</p>
<h4>Keterkaitan</h4><p>Sebelum pemesinan atau inspeksi, cocokkan satuan, jenis pembebanan, temperatur, dan identitas paduan dengan lembar material.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Callister, Materials Science and Engineering; ASTM E8/E8M untuk konteks uji tarik.</p>
</details>
<details>
<summary><h3>C. Modulus Elastisitas Young, Modulus Geser, dan Modulus Bulk sebagai Definisi Kerja: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun alasan pemilihan parameter kekakuan berdasarkan fungsi komponen dan keadaan pembebanan dominan.</p>
<h4>Poin bahasan</h4><ul><li>Pilih E untuk batas deformasi aksial atau lentur dalam model yang sesuai.</li><li>Gunakan G ketika puntiran atau distorsi geser menentukan kinerja.</li><li>Pertimbangkan K untuk perubahan volume akibat tekanan yang hampir seragam.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain berbasis modulus membatasi deformasi layanan; pemeriksaan kekuatan terhadap luluh atau patah merupakan penilaian berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kawat puntir elastis, sudut putar θ=TL/(JG), dengan T torsi, L panjang, dan J momen inersia kutub.</p>
<h4>Contoh &amp; latihan</h4><p>Poros padat berjari-jari 10 mm dan panjang 0,50 m menerima T=20 N·m. Dengan G=25,9 GPa, J=π(0,01)^4/2=1,571×10⁻⁸ m⁴; θ=0,0246 rad atau 1,41°. Latihan: jika panjang menjadi 0,25 m, tentukan putaran (kunci: 0,0123 rad).</p>
<h4>Batas Cakupan</h4><p>Persamaan poros menganggap penampang bulat seragam, torsi Saint-Venant, dan material elastis; geometri berongga memerlukan J yang berbeda.</p>
<h4>Keterkaitan</h4><p>Jika putaran berlebih, perubahan desain dapat berupa diameter lebih besar, panjang lebih pendek, atau material dengan G lebih tinggi, lalu kekuatan diverifikasi terpisah.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>D. Modulus Elastisitas Young, Modulus Geser, dan Modulus Bulk sebagai Definisi Kerja: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan simbol agar persamaan, tabel material, dan gambar kerja dapat dibaca tanpa salah tafsir.</p>
<h4>Poin bahasan</h4><ul><li>Tuliskan E untuk modulus Young, G untuk modulus geser, dan K untuk modulus bulk.</li><li>Gunakan ν bagi angka Poisson, tanpa satuan.</li><li>Nyatakan tegangan dan modulus dalam satuan konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus Young menghubungkan tegangan normal dan regangan normal; modulus geser memasangkan tegangan geser dengan regangan sudut; modulus bulk menyatakan respons terhadap tekanan seragam.</p>
<h4>Rumus &amp; prosedur</h4><p>E=σ/ε, G=τ/γ, K=−p/(ΔV/V). Dalam SI, modulus dinyatakan pascal; 1 GPa=1.000 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kuningan, E=105 GPa berarti 105.000 MPa. Jika ε=0,0004, tegangan elastis tersirat σ=105.000×0,0004=42 MPa. Latihan: ubah 25,9 GPa menjadi MPa (kunci: 25.900 MPa).</p>
<h4>Batas Cakupan</h4><p>Simbol K kadang dipakai untuk kekakuan pegas pada bidang lain; di sini K khusus bermakna modulus bulk. Regangan dan ν tidak berdimensi.</p>
<h4>Keterkaitan</h4><p>Cantumkan subskrip atau deskripsi ketika satu simbol berpotensi bertabrakan, terutama pada lembar perhitungan lintas disiplin.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Callister, Materials Science and Engineering; konvensi SI.</p>
</details>
<details>
<summary><h3>E. Modulus Elastisitas Young, Modulus Geser, dan Modulus Bulk sebagai Definisi Kerja: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan konstitutif yang sepadan dengan jenis deformasi dan asumsi model yang sedang dianalisis.</p>
<h4>Poin bahasan</h4><ul><li>Hubungkan tegangan normal dengan regangan memanjang melalui E.</li><li>Untuk isotropi linear, kaitkan deformasi lateral dengan angka Poisson.</li><li>Gunakan relasi antara modulus hanya jika hipotesis bahan sesuai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Angka Poisson ν adalah negatif rasio regangan lateral terhadap regangan aksial dalam pembebanan satu arah pada rentang elastis.</p>
<h4>Rumus &amp; prosedur</h4><p>εx=σx/E; εy=εz=−νσx/E. Untuk isotropik linear, G=E/[2(1+ν)] dan K=E/[3(1−2ν)].</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6 diberi σx=69 MPa. Dengan E=69 GPa dan ν=0,33, εx=0,001 serta εy=−0,00033. Ini prediksi elastis, bukan ukuran kekuatan. Latihan: cari regangan lateral saat εx=0,0008 (kunci: −0,000264).</p>
<h4>Batas Cakupan</h4><p>Asumsi mencakup homogenitas, isotropi, regangan kecil, dan daerah elastis; dekat luluh, hubungan linear tersebut tidak memadai. Data K acuan dapat tidak konsisten dengan E dan ν, sehingga jangan memaksakan semua nilai sekaligus.</p>
<h4>Keterkaitan</h4><p>Untuk material berarah, temperatur berubah, atau respons nonlinier, gunakan data dan persamaan yang mewakili kondisi aktual, bukan relasi isotropik secara otomatis.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Callister; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>F. Modulus Elastisitas Young, Modulus Geser, dan Modulus Bulk sebagai Definisi Kerja: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan kerja yang dapat ditelusuri dari identifikasi data sampai pemeriksaan kewajaran hasil deformasi.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan mode pembebanan serta besaran keluaran yang diminta.</li><li>Konversi geometri, gaya, dan modulus ke sistem satuan seragam.</li><li>Hitung respons, lalu uji asumsi dan tanda hasil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus yang dipakai dalam hitungan harus sesuai dengan komponen tegangan dan bentuk regangan pada model, bukan sekadar nilai bahan yang tersedia.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang aksial prismatis: δ=PL/(AE), dengan gaya P, panjang L, luas A, dan modulus E.</p>
<h4>Contoh &amp; latihan</h4><p>Batang kuningan luas 100 mm², panjang 500 mm, menerima 4.200 N. Dengan E=105.000 N/mm², δ=4.200×500/(100×105.000)=0,200 mm. Tegangan 42 MPa; regangan 0,0004, konsisten dengan δ/L. Latihan: gandakan luas, dengan data lain tetap (kunci: δ=0,100 mm).</p>
<h4>Batas Cakupan</h4><p>Anggapan berupa beban aksial sentris, luas tetap, material seragam, dan perilaku elastis. Untuk batang bertingkat, jumlahkan perubahan panjang tiap segmen.</p>
<h4>Keterkaitan</h4><p>Simpan data masukan, satuan, persamaan, dan pemeriksaan silang bersama hasil agar keputusan dapat diaudit sebelum komponen dibuat.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan angka Poisson untuk menghubungkan perubahan ukuran melintang dengan pemanjangan atau pemendekan aksial pada bahan elastis. Pembahasan dibatasi pada analisis regangan normal dan pemakaian praktis; karakterisasi material serta teori kegagalan dirujuk ke buku yang menjadi acuan utama.</p>
<details>
<summary><h3>A. Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali besaran dan tanda yang dipakai untuk menghitung perubahan dimensi transversal akibat beban aksial.</p>
<h4>Poin bahasan</h4><ul><li>Regangan aksial ditulis εₐ, sedangkan regangan melintang ditulis εₜ; keduanya merupakan perubahan panjang dibagi panjang awal.</li><li>Angka Poisson dilambangkan ν (nu) dan didefinisikan sebagai negatif rasio regangan melintang terhadap regangan aksial.</li><li>Regangan dan ν tidak berdimensi; panjang awal maupun perubahan panjang harus memakai satuan konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk batang tarik elastis, εₐ bernilai positif dan regangan melintang biasanya negatif karena lebar serta tebal menyusut. Pada tekan, tanda keduanya berbalik. Nilai ν bahan isotropik yang lazim berada di bawah 0,5; angka bahan tertentu bergantung pada kondisi dan rujukan datanya.</p>
<h4>Rumus &amp; prosedur</h4><p>εₐ=ΔL/L₀; εₜ=Δd/d₀; ν=−εₜ/εₐ, sehingga εₜ=−νεₐ. L₀ dan d₀ ialah ukuran awal searah aksial dan melintang.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 mengalami εₐ=0,001. Dengan ν=0,30, diperoleh εₜ=−0,30(0,001)=−0,00030. Jika lebar awal 20 mm, Δd=εₜd₀=−0,006 mm. Latihan: aluminium dengan ν=0,33 mengalami εₐ=0,002; tentukan εₜ (kunci: −0,00066).</p>
<h4>Batas Cakupan</h4><p>Hubungan ini mengandaikan deformasi kecil, elastis, dan perilaku isotropik; jangan menyamakan regangan dengan perubahan panjang berdimensi.</p>
<h4>Keterkaitan</h4><p>Definisi regangan dan perilaku elastis menghubungkan bab ini dengan hukum Hooke serta pembacaan diagram tegangan-regangan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>B. Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan yang mengubah regangan aksial terukur menjadi perubahan regangan pada dua arah transversal.</p>
<h4>Poin bahasan</h4><ul><li>Dalam elastisitas linier isotropik, regangan melintang pada dua sumbu tegak lurus sama jika keadaan dan geometri simetris.</li><li>Untuk tegangan aksial satu arah, modulus Young mengaitkan tegangan normal dengan regangan aksial.</li><li>Rasio Poisson tidak menetapkan tegangan transversal bila terdapat kekangan atau pembebanan multiaksial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja menyatakan regangan melintang sebagai respons lateral terhadap deformasi aksial. Bentuk sederhana berlaku pada bahan homogen, isotropik, elastis linier, dengan deformasi kecil dan tegangan pada arah transversal bebas. Apabila permukaan ditahan, tegangan transversal dapat muncul sehingga rumus satu arah tidak cukup; gunakan hubungan elastisitas tiga dimensi yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>εₓ=σₓ/E bila hanya σₓ bekerja dan σᵧ=σ_z=0; εᵧ=−νσₓ/E serta ε_z=−νσₓ/E. Secara umum, εᵧ=[σᵧ−ν(σₓ+σ_z)]/E untuk bahan isotropik linier.</p>
<h4>Contoh &amp; latihan</h4><p>Pada aluminium 6061-T6, σₓ=69 MPa dan E=69 GPa memberi εₓ=0,001. Dengan ν=0,33 dan sisi lateral bebas, εᵧ=−0,00033. Untuk lebar 40 mm, perubahan lebarnya −0,0132 mm. Latihan: jika σₓ=35 MPa dengan nilai E dan ν sama, hitung εᵧ (kunci: −0,000167).</p>
<h4>Batas Cakupan</h4><p>Gunakan satu sistem satuan; 69 GPa harus dikonversi menjadi 69.000 MPa ketika tegangan dinyatakan dalam MPa. Bahan anisotropik memerlukan konstanta arah.</p>
<h4>Keterkaitan</h4><p>Persamaan ini melengkapi hukum Hooke aksial, tetapi tidak menggantikan analisis tegangan gabungan atau transformasi tegangan.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>C. Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun urutan perhitungan dari data dimensi atau beban hingga perubahan ukuran lateral yang diperkirakan.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan arah aksial dan arah melintang berdasarkan orientasi komponen, bukan berdasarkan tampak gambar semata.</li><li>Peroleh regangan aksial dari pengukuran langsung atau dari tegangan dan modulus Young.</li><li>Periksa tanda hasil serta konsistensi satuan sebelum mengubah regangan menjadi perubahan dimensi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung dimulai dengan memilih model: regangan aksial terukur atau tegangan aksial pada kondisi elastis. Selanjutnya tentukan ν yang sesuai dengan bahan dan arah pengujian. Hasil εₜ kemudian dikalikan ukuran melintang awal untuk mendapatkan perubahan dimensi. Tanda negatif menunjukkan kontraksi lateral saat batang ditarik; besar perubahan dimensi saja tidak menyatakan apakah komponen aman.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika beban diketahui: σₐ=P/A; εₐ=σₐ/E; εₜ=−νεₐ; Δd=εₜd₀. Jika regangan aksial terukur, lewati langkah σₐ/E.</p>
<h4>Contoh &amp; latihan</h4><p>Batang kuningan memiliki d₀=12 mm, A=100 mm², P=4.000 N, E=105 GPa, dan ν=0,34. Tegangan 40 MPa; εₐ=40/105.000=0,000381. Maka εₜ=−0,0001295 dan Δd=−0,00155 mm. Latihan: untuk P=2.000 N dengan data sama, cari Δd (kunci: −0,000776 mm).</p>
<h4>Batas Cakupan</h4><p>Asumsi gaya aksial merata dan deformasi elastis perlu dipastikan; dekat takikan, sambungan, atau titik beban, regangan setempat dapat berbeda.</p>
<h4>Keterkaitan</h4><p>Urutan ini menerapkan definisi Bab 9A dan persamaan kondisi bebas lateral dari Bab 9B.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>D. Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengambil nilai ν dan batas elastis dari sumber material dengan mengenali satuan, kondisi, serta kualifikasi data.</p>
<h4>Poin bahasan</h4><ul><li>Tabel sifat material biasanya mencantumkan ν tanpa satuan, bersama E dan kondisi perlakuan atau temper.</li><li>Grafik tegangan-regangan membantu memastikan bahwa pemakaian persamaan elastis linier masih layak.</li><li>Nilai katalog merupakan data rujukan; toleransi produk dan arah pengujian dapat memengaruhi penerapannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembacaan tabel dimulai dengan mencocokkan nama paduan, kondisi, dan standar produk, bukan hanya kategori umum seperti baja atau aluminium. Pada grafik tegangan-regangan, rentang linier awal mendukung penggunaan modulus Young; kemiringan kurva setelah luluh tidak boleh dipakai sebagai E elastis. ASTM E8/E8M mengatur metode uji tarik logam, tetapi hasil ν perlu diperoleh melalui pengukuran regangan transversal atau sumber yang secara eksplisit menyediakannya.</p>
<h4>Rumus &amp; prosedur</h4><p>ν=−εₜ/εₐ; kemiringan elastis E≈Δσ/Δεₐ pada bagian linier. Interpolasi tabel hanya dilakukan bila sumber mengizinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel baja A36 memberi ν=0,30. Pada grafik, titik kerja σ=100 MPa masih di bawah sy=250 MPa; pendekatan εₐ=σ/E=100/200.000=0,00050 memberi εₜ=−0,00015. Latihan: untuk ν=0,33 dan εₐ=0,00060, tentukan εₜ (kunci: −0,000198).</p>
<h4>Batas Cakupan</h4><p>Jangan membaca ν dari kemiringan kurva aksial saja, sebab rasio itu membutuhkan regangan lateral. Nilai standar bukan jaminan untuk semua lot.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan grafik mengaitkan rasio lateral dengan batas hukum Hooke dan data kekuatan yang dibahas lebih rinci dalam Buku 05.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>E. Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah perubahan dimensi lateral memenuhi batas rancangan tanpa menganggap ν sebagai ukuran kekuatan.</p>
<h4>Poin bahasan</h4><ul><li>Angka Poisson memprediksi respons geometris, bukan kapasitas beban atau ketahanan patah.</li><li>Batas regangan kerja ditentukan oleh persyaratan fungsi, toleransi dimensi, dan rentang elastis bahan.</li><li>Faktor keamanan berbasis luluh membandingkan tegangan izin dengan tegangan aktual sesuai kebijakan rancangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan keamanan perlu memisahkan dua pertanyaan: apakah deformasi lateral mengganggu fungsi, dan apakah tegangan melampaui batas yang diizinkan. Untuk bahan ulet, pemeriksaan sederhana dapat membandingkan tegangan nominal dengan tegangan luluh menggunakan faktor keamanan yang ditetapkan proyek. Perhitungan regangan Poisson tidak menggantikan pemeriksaan sambungan, konsentrasi tegangan, stabilitas, maupun persyaratan standar.</p>
<h4>Rumus &amp; prosedur</h4><p>εₜ=−νσₐ/E; |Δd|=ν|σₐ|d₀/E. Sebagai pemeriksaan nominal terhadap luluh, n=sy/|σₐ| dan sy,izin=sy/n_d.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 berdiameter 25 mm menerima 100 MPa. Perubahan diameter elastis diperkirakan −0,30(100/200.000)(25)=−0,00375 mm. Faktor terhadap luluh nominal n=250/100=2,50. Latihan: jika tegangan 125 MPa, hitung n (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Faktor keamanan minimum tidak universal; gunakan ketentuan proyek. Nilai nominal tidak mencakup konsentrasi tegangan atau beban dinamis.</p>
<h4>Keterkaitan</h4><p>Prediksi dimensi memakai hubungan Bab 9B, sedangkan nilai luluh dan pertimbangan ketangguhan dirujuk ke Buku 05.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>F. Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kegagalan analisis dan kerusakan komponen yang dapat timbul ketika respons lateral diabaikan.</p>
<h4>Poin bahasan</h4><ul><li>Kekangan lateral dapat menghasilkan tegangan tambahan yang tidak tercakup dalam model batang bebas.</li><li>Kelebihan deformasi dapat menyebabkan komponen bergesekan, kehilangan celah, atau gagal memenuhi toleransi rakitan.</li><li>Pemakaian ν yang keliru dapat menghasilkan prediksi dimensi yang salah meskipun tegangan aksial dihitung benar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal dalam konteks ini mencakup bukan hanya patah bahan, tetapi juga kegagalan fungsi akibat perubahan lebar atau diameter. Misalnya, batang yang mengembang saat ditekan dapat menekan selongsong atau mengurangi celah. Jika deformasi melintang tertahan, keadaan tegangan menjadi multiaaksial; tekanan kontak dan tegangan lokal harus dianalisis terpisah. Penyebutan mode tersebut tidak menggantikan kajian teori kegagalan dalam buku yang khusus membahasnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk arah lateral bebas, εₜ=−νεₐ. Estimasi celah tersisa: c_akhir≈c₀+Δd_bagian−Δd_pasangan, dengan tanda perubahan mengikuti arah dimensi.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium berdiameter 30 mm ditekan sehingga εₐ=−0,001; ν=0,33 memberi Δd=30(0,00033)=0,0099 mm. Celah awal 0,008 mm berpotensi tertutup. Latihan: jika εₐ=−0,0005, hitung pertambahan diameter (kunci: 0,00495 mm).</p>
<h4>Batas Cakupan</h4><p>Estimasi seragam tidak menangkap kontak, tekuk, retak, atau plastisitas; geometri dan kondisi tumpuan memerlukan pemeriksaan tersendiri.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan fungsi melengkapi batas tegangan pada Bab 9E tanpa masuk ke teori kegagalan Buku 38.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Shigley, Mechanical Engineering Design; Buku 38, Konstruksi dan Perancangan Mekanikal.</p>
</details>
<details>
<summary><h3>G. Angka Poisson dan Hubungan Regangan Melintang terhadap Regangan Aksial: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan data ν dalam pemilihan komponen katalog sambil memeriksa kondisi produk, toleransi, dan kecocokan fungsi.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan identitas paduan, temper, bentuk produk, dan arah material cocok dengan kebutuhan komponen.</li><li>Gunakan nilai dimensi nominal untuk estimasi awal, lalu bandingkan perubahan prediksi dengan toleransi katalog.</li><li>Konfirmasi data teknis kritis kepada pabrikan bila katalog tidak menyebut nilai Poisson atau kondisi pengujian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Katalog pabrikan dapat menyediakan modulus elastisitas dan angka Poisson, tetapi kelengkapan data berbeda antarproduk. Pemilihan tidak cukup dengan mencocokkan ν: kapasitas beban, batas luluh, suhu kerja, korosi, dan metode pemasangan juga menentukan kesesuaian. Untuk produk anisotropik atau komposit, nilai transversal dapat bergantung pada orientasi; angka tunggal isotropik tidak boleh diasumsikan tanpa dukungan data.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan perubahan lebar: Δw≈−ν(σₐ/E)w₀ untuk tarik aksial elastis dengan sisi bebas. Bandingkan |Δw| dengan toleransi dimensi yang diizinkan.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog aluminium 6061-T6 mencantumkan E=69 GPa dan ν=0,33. Pada σₐ=50 MPa, εₐ=0,000725; lebar 20 mm menyusut 0,33(0,000725)(20)=0,00479 mm. Jika batas perubahan 0,010 mm, estimasi memenuhi. Latihan: untuk lebar 15 mm dan tegangan sama, hitung kontraksi (kunci: 0,00359 mm).</p>
<h4>Batas Cakupan</h4><p>Hasil merupakan estimasi elastis nominal, bukan sertifikasi komponen; ikuti lembar data, toleransi, dan faktor rancangan pabrikan.</p>
<h4>Keterkaitan</h4><p>Pemilihan menggunakan konsep regangan Bab 9A dan pemeriksaan fungsi Bab 9E; sifat material lanjutan berada dalam Buku 05.</p>
<p><strong>Sumber:</strong> Lembar data teknis pabrikan; Callister, Materials Science and Engineering; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Keuletan, Persen Perpanjangan, dan Reduksi Penampang Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan keuletan sebagai ukuran perilaku deformasi yang melengkapi pemeriksaan tegangan, bukan sebagai pengganti kekuatan material. Nilai hasil uji, batas desain, mode kegagalan, data katalog, dan hitungan sederhana dibandingkan dengan tetap merujuk penetapan sifat material ke Buku 05.</p>
<details>
<summary><h3>A. Keuletan, Persen Perpanjangan, dan Reduksi Penampang Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca indikator keuletan pada tabel atau kurva tanpa menyamakan deformasi hingga patah dengan tegangan izin. Hasil uji harus ditafsirkan bersama jenis material, geometri spesimen, dan kondisi pengujian.</p>
<h4>Poin bahasan</h4><ul><li>Persen perpanjangan membandingkan pertambahan panjang ukur setelah patah terhadap panjang ukur awal; hasilnya bergantung pada panjang ukur dan prosedur uji.</li><li>Reduksi penampang menilai penyusutan luas minimum setelah patah relatif terhadap luas awal, sehingga menangkap deformasi lokal leheran.</li><li>Kurva tegangan-regangan teknik memperlihatkan respons hingga patah, tetapi parameter uji dan definisi tegangan perlu diperiksa sebelum membandingkan lembar data.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keuletan adalah kemampuan material mengalami deformasi plastis sebelum patah. Persen perpanjangan A = 100(L_f − L_0)/L_0, sedangkan reduksi luas Z = 100(A_0 − A_f)/A_0; keduanya merupakan hasil uji, bukan konstanta universal material.</p>
<h4>Rumus &amp; prosedur</h4><p>A = 100(L_f − L_0)/L_0; Z = 100(A_0 − A_f)/A_0.</p>
<h4>Contoh &amp; latihan</h4><p>Spesimen dengan L_0 = 50 mm dan L_f = 62 mm memberi A = 100(12/50) = 24%. Jika A_0 = 78,5 mm² dan A_f = 31,4 mm², Z = 100(47,1/78,5) = 60%. Latihan: untuk L_0 = 50 mm dan L_f = 57,5 mm, tentukan A (kunci: 15%).</p>
<h4>Batas Cakupan</h4><p>Angka tersebut tidak langsung menentukan beban aman; jangan membandingkan hasil dengan panjang ukur atau metode uji berbeda tanpa verifikasi. Prosedur uji tarik dirujuk ke ASTM E8/E8M dan Buku 05.</p>
<h4>Keterkaitan</h4><p>Data keuletan melengkapi pembacaan titik luluh dan kekuatan tarik maksimum pada diagram tegangan-regangan, tetapi analisis tegangan komponen tetap memerlukan geometri dan kondisi pembebanan.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Callister, Materials Science and Engineering; Buku 05, Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>B. Keuletan, Persen Perpanjangan, dan Reduksi Penampang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan pemeriksaan sederhana agar batas tegangan desain tidak tertukar dengan nilai keuletan. Pemilihan kriteria harus mempertimbangkan fungsi komponen, konsekuensi deformasi, serta ketidakpastian beban dan data material.</p>
<h4>Poin bahasan</h4><ul><li>Untuk komponen yang tidak boleh mengalami deformasi permanen, tegangan kerja lazim dibandingkan dengan tegangan luluh, sesuai asumsi desain yang dinyatakan.</li><li>Faktor keamanan berbasis luluh tidak menjamin tercapainya perpanjangan tertentu; persyaratan daktilitas perlu ditetapkan terpisah jika fungsi memerlukannya.</li><li>Data katalog atau sertifikat harus cocok dengan paduan, kondisi perlakuan, bentuk produk, dan standar yang dipakai dalam perhitungan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap luluh dalam pemeriksaan tarik sederhana ialah n = S_y/σ_kerja. Nilai S_y merupakan data material yang sesuai kondisi produk; n bukan ukuran langsung persen perpanjangan maupun reduksi luas.</p>
<h4>Rumus &amp; prosedur</h4><p>n = S_y/σ_kerja; untuk batang aksial, σ_kerja = P/A.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 dengan luas 200 mm² menerima P = 20 kN. Tegangan kerja = 20.000/200 = 100 MPa; memakai S_y = 250 MPa, n = 2,50. Latihan: jika bebannya 25 kN pada luas sama, hitung n (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini hanya meliputi luluh tarik nominal. Konsentrasi tegangan, tekuk, beban lelah, sambungan, dan keadaan multiaaksial memerlukan analisis tersendiri; teori kegagalan berada di luar cakupan bab ini.</p>
<h4>Keterkaitan</h4><p>Keuletan memberi konteks tentang deformasi sebelum patah, sedangkan kriteria batas aman di sini membandingkan tegangan kerja dengan kekuatan luluh. Jangan menjadikan satu ukuran sebagai substitusi ukuran lainnya.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; Buku 05, Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>C. Keuletan, Persen Perpanjangan, dan Reduksi Penampang Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kondisi ketika deformasi lokal atau patah mengancam fungsi komponen. Pemeriksaan diarahkan pada beban dan penampang yang nyata, bukan hanya angka keuletan yang tercantum dalam tabel material.</p>
<h4>Poin bahasan</h4><ul><li>Batang tarik dapat mengalami luluh menyeluruh atau leheran lokal sebelum putus; penyempitan penampang memperbesar tegangan aktual setempat.</li><li>Pada poros, beban torsi menghasilkan tegangan geser; pada balok, lentur menimbulkan tegangan normal yang berubah sepanjang tinggi penampang.</li><li>Retak, takik, sambungan, serta perubahan geometri dapat memicu konsentrasi tegangan yang tidak tercakup oleh hitungan penampang nominal sederhana.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme yang menyebabkan komponen tidak lagi memenuhi fungsi, misalnya deformasi permanen berlebih, patah tarik, atau kerusakan pada lokasi konsentrasi tegangan. Keuletan dapat memberi deformasi teramati, tetapi tidak mencegah semua mekanisme tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk poros bulat pejal elastis, τ_max = Tc/J dan J = πd⁴/32; rumus ini mengasumsikan geometri serta pembebanan torsi yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Poros pejal berdiameter 20 mm menerima torsi 100 N·m. J = π(0,020)⁴/32 = 1,571 × 10⁻⁸ m⁴; τ_max = 100(0,010)/J = 63,7 MPa. Latihan: jika torsi menjadi 50 N·m, tentukan τ_max (kunci: 31,8 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai nominal tersebut tidak menilai retak, kelelahan, plastisitas, atau tegangan gabungan. Transformasi tegangan dan lingkaran Mohr dibahas dalam Buku 37, sedangkan teori kegagalan berada pada Buku 38.</p>
<h4>Keterkaitan</h4><p>Persen perpanjangan dan reduksi penampang membantu menafsirkan respons spesimen, sedangkan pencegahan gagal komponen menuntut identifikasi jenis beban, lokasi kritis, dan kecocokan model tegangan.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Shigley, Mechanical Engineering Design; Buku 37 dan Buku 38, Konstruksi dan Perancangan Mekanikal.</p>
</details>
<details>
<summary><h3>D. Keuletan, Persen Perpanjangan, dan Reduksi Penampang Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data katalog secara tertib untuk menyaring pilihan material atau komponen, sambil memisahkan nilai kekuatan, kekakuan, dan keuletan. Angka yang tercetak harus ditelusuri pada kondisi produk yang benar.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan identitas paduan, temper atau kondisi perlakuan, dimensi, standar, dan satuan sebelum memasukkan nilai katalog ke perhitungan.</li><li>Gunakan modulus elastisitas untuk perkiraan deformasi elastis; gunakan kekuatan luluh untuk pemeriksaan batas tegangan yang dipilih.</li><li>Persen perpanjangan katalog hanya dapat dibandingkan dengan syarat proyek jika metode uji dan panjang ukur sebanding.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penyaringan katalog ialah pencocokan spesifikasi produk dan data terbitan dengan kebutuhan analisis. Nilai katalog bukan otomatis nilai desain terjamin; toleransi, sertifikasi, kondisi pasokan, serta ketentuan pemasok perlu diperiksa.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tarik aksial elastis, δ = PL/(AE), dengan panjang L, luas A, beban P, dan modulus Young E.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6, panjang 500 mm, luas 100 mm², menerima 5 kN. Dengan E = 69 GPa, δ = 5.000(0,5)/(0,0001 × 69 × 10⁹) = 0,362 mm. Latihan: untuk P = 2,5 kN dengan ukuran sama, cari δ (kunci: 0,181 mm).</p>
<h4>Batas Cakupan</h4><p>Perhitungan menganggap tarik aksial, material homogen, serta respons elastis linier. Nilai E tidak menyatakan batas luluh; konfirmasi data kekuatan dan keuletan pada kondisi produk yang dipilih.</p>
<h4>Keterkaitan</h4><p>Pemilihan berdasarkan katalog menghubungkan angka uji material dengan respons komponen, tetapi tidak menggantikan verifikasi beban, geometri, faktor keamanan, dan persyaratan deformasi.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; Shigley, Mechanical Engineering Design; lembar data pabrikan; Buku 05, Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>E. Keuletan, Persen Perpanjangan, dan Reduksi Penampang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa konsistensi hasil analitis melalui satuan, orde besaran, asumsi, dan hitungan alternatif sederhana. Langkah ini membantu menemukan salah konversi luas atau penggunaan parameter material yang tidak cocok.</p>
<h4>Poin bahasan</h4><ul><li>Hitung tegangan nominal dari beban dan luas, lalu bandingkan hasil dengan kisaran kekuatan material yang dirujuk.</li><li>Periksa apakah prediksi deformasi kecil dan elastis; jika tegangan melampaui luluh, rumus elastis linier tidak memadai.</li><li>Cocokkan keluaran perhitungan dengan satuan, kondisi ujung, arah beban, serta definisi panjang dan luas yang digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah pengujian kewajaran hasil dengan cara hitung independen atau batas sederhana. Persetujuan dua hitungan tidak membuktikan seluruh asumsi benar, tetapi selisih besar menandakan perlunya penelusuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang prismatis yang ditarik elastis, σ = P/A dan ε = σ/E; pertambahan panjangnya δ = εL.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 memiliki A = 100 mm², L = 1.000 mm, dan P = 10 kN. σ = 100 MPa; ε = 100/200.000 = 0,0005, sehingga δ = 0,5 mm. Karena 100 MPa < S_y = 250 MPa, asumsi elastis masih konsisten. Latihan: untuk P = 15 kN dengan ukuran sama, hitung δ (kunci: 0,75 mm; σ = 150 MPa).</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan ini tidak mencakup lentur, geser, torsi, tegangan termal, ketidaklinieran, atau ketidakpastian dimensi. Hasil tetap harus diuji terhadap batas rancangan dan kondisi layanan.</p>
<h4>Keterkaitan</h4><p>Pembacaan keuletan memberi informasi perilaku sampai patah, sedangkan hitungan tangan di sini memeriksa respons elastis komponen. Keduanya menjawab pertanyaan mekanika yang berbeda.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Hibbeler, Mechanics of Materials; ASTM E8/E8M; Buku 05, Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Tegangan Termal Pengantar akibat Pemuaian yang Tertahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada tegangan yang timbul ketika pemuaian akibat perubahan suhu terhalang, dengan model elastis linear sebagai pendekatan awal. Nilai bahan dan rekomendasi katalog harus diverifikasi untuk kondisi layanan nyata; pembahasan sifat mekanis dan pengujian material dirujuk ke Buku 05.</p>
<details>
<summary><h3>A. Tegangan Termal Pengantar akibat Pemuaian yang Tertahan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyaring komponen katalog yang dapat menahan beban termal awal tanpa menganggap nilai katalog sebagai jaminan kelayakan untuk semua kondisi operasi.</p>
<h4>Poin bahasan</h4><ul><li>Catat bahan, dimensi, rentang suhu, kondisi pengekangan, serta batas tegangan yang dinyatakan pabrikan.</li><li>Periksa apakah data berlaku untuk suhu operasi dan kondisi pemasangan, bukan hanya suhu ruang.</li><li>Gunakan koefisien muai dari lembar data bahan yang sesuai; jangan menyimpulkannya dari angka modulus elastisitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan termal adalah tegangan internal akibat perubahan suhu ketika gerak bebas yang seharusnya menyertai pemuaian atau penyusutan dibatasi. Untuk penapisan, pendekatan batang homogen dan elastis dapat dibandingkan dengan tegangan izin yang ditetapkan bagi komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang yang tertahan sempurna dan seragam, besar tegangan elastis diperkirakan sebagai Eα|ΔT|. Tanda tekan berlaku saat pemanasan; pendinginan menghasilkan tarik. Model ini mengandaikan pengekangan aksial penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 dengan E=200 GPa, α=12×10⁻⁶/°C, dan kenaikan suhu 40°C memberi perkiraan 96 MPa tekan. Angka tersebut di bawah sy=250 MPa, tetapi belum mencakup konsentrasi tegangan. Latihan: untuk ΔT=25°C, hitung besar tegangan dengan data sama (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Jangan memilih berdasarkan satu angka kekuatan saja. Sambungan, kelonggaran, panjang bebas, korosi, dan variasi suhu dapat mengubah respons aktual.</p>
<h4>Keterkaitan</h4><p>Rujuk Buku 05 untuk makna batas luluh serta perbedaan kekuatan tarik dan keuletan; katalog produsen menjadi sumber dimensi dan kondisi layanan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk konteks pengujian tarik, bukan sebagai sumber koefisien muai katalog.</p>
</details>
<details>
<summary><h3>B. Tegangan Termal Pengantar akibat Pemuaian yang Tertahan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun pemeriksaan independen atas hasil analisis dengan model batang sederhana, satuan konsisten, serta tanda tegangan yang masuk akal secara fisik.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan perubahan suhu dari keadaan bebas tegangan, bukan otomatis dari suhu lingkungan saat ini.</li><li>Bandingkan panjang pemuaian bebas dengan perpindahan yang diizinkan oleh tumpuan.</li><li>Uji hasil dengan batas ekstrem: tanpa pengekangan tegangan termal aksial idealnya nol.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang ialah perbandingan hasil perhitungan utama dengan estimasi terpisah yang memakai keseimbangan dan hubungan deformasi. Ia membantu menemukan kekeliruan satuan atau asumsi, tetapi tidak menggantikan evaluasi sambungan dan kondisi batas.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada batang elastis aksial, kompatibilitas menyatakan pemuaian termal ditambah deformasi mekanis sama dengan perubahan panjang yang diizinkan. Bila kedua ujung tidak bergeser, jumlah tersebut nol; hubungan tegangan-regangan linear memberi estimasi tertahan penuh.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6 sepanjang 1,2 m, α=23×10⁻⁶/°C, dipanaskan 30°C. Pemuaian bebasnya 1,2×23×10⁻⁶×30=0,000828 m, atau 0,828 mm. Jika tertahan sempurna, perkiraan tegangannya 69 GPa×23×10⁻⁶×30=47,6 MPa tekan. Latihan: berapa pemuaian bebas untuk 2 m pada 20°C (kunci: 0,92 mm).</p>
<h4>Batas Cakupan</h4><p>Angka ini mengandaikan suhu seragam, penampang konstan, bahan isotropik, dan respons elastis. Tumpuan lentur atau geser memerlukan model yang berbeda.</p>
<h4>Keterkaitan</h4><p>Konsep regangan termal dan elastis menjadi jembatan ke persamaan kerja pada subbab F; detail transformasi tegangan berada di Buku 37.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials; Gere & Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>C. Tegangan Termal Pengantar akibat Pemuaian yang Tertahan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali praktik pemasangan dan penalaran yang dapat membuat estimasi tegangan termal tidak mewakili keadaan komponen sebenarnya.</p>
<h4>Poin bahasan</h4><ul><li>Mengencangkan kedua ujung batang saat panas dapat mengunci panjang yang berbeda dari panjang bebas pada suhu acuan.</li><li>Menyamakan suhu udara dengan suhu seluruh komponen mengabaikan gradien temperatur selama pemanasan.</li><li>Menggunakan tegangan luluh suhu ruang tanpa memeriksa perubahan sifat bahan pada temperatur kerja berisiko menyesatkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika model matematis digunakan dengan data atau kondisi batas yang tidak sesuai. Dalam bengkel, celah, gesekan, kelenturan rangka, dan urutan perakitan menentukan seberapa jauh pemuaian benar-benar tertahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk penilaian awal, bedakan perubahan panjang termal bebas dari gerak yang diserap celah atau tumpuan. Sisa gerak yang tidak terakomodasi menjadi sumber deformasi mekanis; jangan memasukkan panjang total sebagai regangan tanpa memastikan kondisi pengekangan.</p>
<h4>Contoh &amp; latihan</h4><p>Pipa baja sepanjang 3 m mengalami kenaikan 50°C dengan α=12×10⁻⁶/°C. Muai bebasnya 1,8 mm. Mengabaikan celah 1 mm akan melebihkan gerak yang tertahan sebesar 1 mm. Jika seluruh 0,8 mm sisa dipaksakan elastis pada panjang itu, estimasi tegangan sekitar 53,3 MPa. Latihan: bila celah 2 mm, apakah pemuaian bebas 1,8 mm tertahan (kunci: tidak, celah mencukupi dalam model ideal).</p>
<h4>Batas Cakupan</h4><p>Contoh mengabaikan gesekan, perubahan suhu tak seragam, dan kelenturan penyangga. Jangan menafsirkan estimasi sebagai persetujuan keselamatan kerja atau instruksi pembongkaran.</p>
<h4>Keterkaitan</h4><p>Penilaian sifat bahan pada temperatur aktual memerlukan rujukan data material, sedangkan prosedur uji tarik dijelaskan dalam Buku 05.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>D. Tegangan Termal Pengantar akibat Pemuaian yang Tertahan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan keputusan desain yang mempertimbangkan tegangan termal awal, gerak yang tersedia, dan ketidakpastian data sebelum komponen ditetapkan.</p>
<h4>Poin bahasan</h4><ul><li>Utamakan geometri atau sambungan yang menyediakan gerak pemuaian bila fungsi sistem memungkinkan.</li><li>Jika pengekangan diperlukan, pastikan kapasitas komponen dan tumpuan dinilai pada suhu layanan.</li><li>Dokumentasikan suhu acuan, asumsi tumpuan, sumber data, serta margin yang dipakai dalam keputusan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir ialah pemilihan konfigurasi yang memenuhi fungsi dan batas teknis berdasarkan model, data, serta kondisi operasi yang dinyatakan. Model batang tertahan penuh merupakan kasus konservatif untuk tegangan aksial hanya bila asumsi terkait memang berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang terkekang sebagian, gaya reaksi ditentukan oleh kompatibilitas antara muai termal, deformasi batang, kelenturan tumpuan, dan gerak bebas. Karena kekakuan sistem turut menentukan hasil, tegangan tertahan penuh tidak otomatis menjadi jawaban desain.</p>
<h4>Contoh &amp; latihan</h4><p>Batang kuningan dengan E=105 GPa, α=19×10⁻⁶/°C, dan ΔT=35°C akan memiliki estimasi tertahan penuh 69,8 MPa tekan. Nilai di bawah sy=200 MPa yang diasumsikan dari lembar data tertentu belum cukup untuk menyetujui desain tanpa verifikasi mutu dan suhu. Latihan: hitung estimasi untuk 20°C (kunci: 39,9 MPa).</p>
<h4>Batas Cakupan</h4><p>Tidak membahas teori kegagalan, umur lelah, atau interaksi tegangan multiaxial. Analisis komponen kompleks membutuhkan model desain yang sesuai dan pemeriksaan profesional.</p>
<h4>Keterkaitan</h4><p>Untuk keputusan yang melibatkan luluh dan keuletan, gunakan definisi kerja Buku 05; teori kegagalan merupakan cakupan Buku 38.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>E. Tegangan Termal Pengantar akibat Pemuaian yang Tertahan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan simbol dan satuan agar perhitungan temperatur, regangan, serta tegangan dapat ditelusuri dan diperiksa secara konsisten.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan ΔT untuk perubahan suhu dalam °C atau K; selisih satu derajat Celsius setara dengan satu kelvin.</li><li>Nyatakan α dalam 1/°C atau 1/K, E dalam Pa atau GPa, dan tegangan dalam Pa atau MPa.</li><li>Bedakan panjang awal L₀ dari perubahan panjang ΔL agar regangan tidak tertukar dengan perpindahan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien muai linear α menyatakan perubahan panjang relatif per perubahan suhu. Regangan termal bebas tidak berdimensi; tegangan normal σ menyatakan gaya aksial per luas penampang. Tanda positif lazim dipakai untuk tarik dan negatif untuk tekan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungan simbolik muai bebas adalah εT=αΔT, dengan εT sebagai regangan termal. Perubahan panjang terkait melalui ΔL=αL₀ΔT. Kedua hubungan berlaku untuk rentang temperatur yang koefisiennya dapat dianggap konstan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang sepanjang 800 mm dengan α=17×10⁻⁶/K dan ΔT=60 K mengalami ΔL=17×10⁻⁶×800×60=0,816 mm. Memakai ΔT=60°C memberi hasil identik karena yang digunakan adalah selisih suhu. Latihan: tentukan regangan termal pada 25 K dengan α=12×10⁻⁶/K (kunci: 0,000300).</p>
<h4>Batas Cakupan</h4><p>Untuk rentang temperatur luas, α dapat berubah dan perlu data terintegrasi atau nilai rata-rata yang dinyatakan jelas. Hindari mencampur mm dengan m pada satu persamaan.</p>
<h4>Keterkaitan</h4><p>Notasi ini dipakai pada model kompatibilitas subbab F dan tidak mendefinisikan prosedur pengujian bahan.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>F. Tegangan Termal Pengantar akibat Pemuaian yang Tertahan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan persamaan analisis awal untuk batang yang pemuaiannya dibatasi penuh, sekaligus menyatakan secara eksplisit kapan hasilnya tidak berlaku.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan perubahan suhu relatif terhadap kondisi bebas tegangan dan koefisien muai bahan.</li><li>Terapkan keseimbangan serta kompatibilitas perpindahan sebelum menghitung gaya reaksi.</li><li>Periksa tegangan hasil terhadap batas elastis yang relevan pada temperatur operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model kerja menganggap batang lurus, homogen, isotropik, berpenampang tetap, mengalami perubahan suhu seragam, dan berperilaku elastis linear. Kedua ujung dianggap kaku sehingga panjang total tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan konvensi tarik positif, tegangan aksial untuk pengekangan penuh adalah σ=−EαΔT. Regangan total memenuhi εtotal=σ/E+αΔT=0. Persamaan ini menghasilkan tekanan saat ΔT positif dan tarikan saat suhu turun di bawah acuan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk baja A36, E=200 GPa, α=12×10⁻⁶/K, dan pendinginan 20 K, σ=−200×10⁹×12×10⁻⁶×(−20)=48 MPa tarik. Latihan: pemanasan 15 K pada batang sama menghasilkan berapa tegangan (kunci: −36 MPa, tekan).</p>
<h4>Batas Cakupan</h4><p>Model tidak mewakili tumpuan lentur, celah, plastisitas, gradien suhu, atau relaksasi. Jika hasil mendekati batas luluh, pendekatan elastis tidak cukup untuk keputusan akhir.</p>
<h4>Keterkaitan</h4><p>Modulus Young di sini berfungsi sebagai kemiringan elastis kerja; teori kegagalan dan analisis sistem kompleks dirujuk ke Buku 38.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Energi Regangan Elastis per Satuan Volume Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan energi yang tersimpan secara elastis per satuan volume sebagai ukuran lokal kerja internal, bukan sebagai pembahasan energi regangan menyeluruh. Pembaca memakai hubungan elastis linear untuk estimasi awal, lalu memeriksa batas penerapannya dan membedakan hasil hitung dari kriteria desain lengkap.</p>
<details>
<summary><h3>A. Energi Regangan Elastis per Satuan Volume Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara memakai energi elastis volumetrik sebagai pemeriksaan pendukung, bukan satu-satunya dasar pemilihan dimensi atau material.</p>
<h4>Poin bahasan</h4><ul><li>Besaran ini menyatakan kerja elastis yang tersimpan dalam setiap satuan volume selama pembebanan berlangsung.</li><li>Nilainya membantu membandingkan respons elastis lokal, tetapi tidak menggantikan pemeriksaan tegangan, deformasi, maupun kestabilan komponen.</li><li>Keputusan desain akhir perlu mempertimbangkan geometri, kondisi tumpuan, beban, lingkungan, dan ketidakpastian data.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Energi regangan elastis per satuan volume, u, adalah kerja elastis tersimpan dibagi volume yang mengalami deformasi; satuannya joule per meter kubik, setara pascal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tarik satu arah linear-elastis, u = σε/2 = σ²/(2E) = Eε²/2. Hubungan itu berlaku pada respons elastis proporsional.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 dengan σ = 100 MPa dan E = 200 GPa memiliki u = (100 × 10⁶)²/(2 × 200 × 10⁹) = 25.000 J/m³. Latihan: hitung u pada σ = 80 MPa dengan E sama (kunci: 16.000 J/m³).</p>
<h4>Batas Cakupan</h4><p>Estimasi tidak menyatakan ketangguhan hingga patah; energi plastis dan rambatan retak tidak tercakup.</p>
<h4>Keterkaitan</h4><p>Gunakan hasil sebagai pemeriksaan tambahan sesudah analisis tegangan dan regangan; sifat material lanjutan dirujuk ke Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>B. Energi Regangan Elastis per Satuan Volume Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah kekeliruan notasi saat menghitung energi lokal pada keadaan tegangan sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Simbol u digunakan untuk kepadatan energi, sedangkan U menyatakan energi total dalam joule.</li><li>Tegangan normal σ dan regangan normal ε dipasangkan untuk pembebanan aksial; τ dan γ mewakili geser.</li><li>Modulus E, G, dan K masing-masing merujuk modulus Young, geser, dan bulk dalam pascal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan ε dan γ tidak berdimensi; u memiliki dimensi tekanan karena J/m³ = N/m². Indeks pada simbol dapat menunjukkan arah atau lokasi pengamatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk geser elastis, u_s = τγ/2 = τ²/(2G). Untuk kompresi hidrostatik dengan tekanan p, u_v = p²/(2K), bila p adalah besar tekanan positif.</p>
<h4>Contoh &amp; latihan</h4><p>Pada aluminium 6061-T6, τ = 30 MPa dan G = 25,9 GPa memberi γ = τ/G = 0,001158; u_s = τ²/(2G) ≈ 17.375 J/m³. Latihan: gunakan τ = 20 MPa dan G sama (kunci: sekitar 7.722 J/m³).</p>
<h4>Batas Cakupan</h4><p>Tanda tekanan dan regangan volumetrik bergantung konvensi; persamaan energi memakai pasangan besaran konsisten dan hasil energi nonnegatif.</p>
<h4>Keterkaitan</h4><p>Angka Poisson menghubungkan respons lateral dan aksial, tetapi tidak diperlukan langsung dalam rumus geser di atas.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>C. Energi Regangan Elastis per Satuan Volume Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan persamaan yang sesuai dengan jenis deformasi dan asumsi yang mendasari integrasi kerja.</p>
<h4>Poin bahasan</h4><ul><li>Kerja elastis diperoleh dengan mengintegralkan tegangan terhadap regangan dari keadaan tanpa beban.</li><li>Untuk bahan linear, grafik tegangan-regangan berupa garis lurus sehingga luas di bawah kurva berbentuk segitiga.</li><li>Komponen tegangan majemuk memerlukan formulasi energi tiga dimensi yang berada di luar pengantar ini.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam pembebanan bertahap kuasistatik, kerja internal per volume sama dengan integral tegangan terhadap pertambahan regangan elastis.</p>
<h4>Rumus &amp; prosedur</h4><p>u = ∫₀^ε σ dε. Jika σ = Eε, integral menghasilkan u = Eε²/2. Untuk lentur atau torsi, bentuk lokal aksial atau geser dapat dipakai pada elemen volume yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Kuningan dengan E = 105 GPa pada ε = 0,00040 mempunyai σ = Eε = 42 MPa dan u = Eε²/2 = 8.400 J/m³. Latihan: tentukan u pada ε = 0,00020 (kunci: 2.100 J/m³).</p>
<h4>Batas Cakupan</h4><p>Asumsi mencakup deformasi kecil, elastisitas linear, pembebanan kuasistatik, serta tidak adanya histeresis atau deformasi permanen.</p>
<h4>Keterkaitan</h4><p>Bila kurva material melengkung atau terjadi luluh, gunakan kurva aktual dan jangan menerapkan bentuk kuadrat secara otomatis.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>D. Energi Regangan Elastis per Satuan Volume Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan urutan kerja ringkas agar satuan dan model mekanika diperiksa sebelum hasil ditafsirkan.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi apakah keadaan dominan berupa tarik, tekan, geser, atau tekanan hidrostatik.</li><li>Pilih sifat elastis yang cocok, lalu ubah semua besaran ke satuan SI konsisten.</li><li>Hitung energi volumetrik dan dokumentasikan lokasi serta asumsi model.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian pemilihan model, substitusi data, evaluasi persamaan, dan pemeriksaan kewajaran hasil.</p>
<h4>Rumus &amp; prosedur</h4><p>Tarik: u = σ²/(2E). Geser: u_s = τ²/(2G). Tekanan hidrostatik: u_v = p²/(2K).</p>
<h4>Contoh &amp; latihan</h4><p>Baja A36 menerima τ = 40 MPa. Dengan G = 76,9 GPa, u_s = (40 × 10⁶)²/(2 × 76,9 × 10⁹) ≈ 10.403 J/m³. Latihan: untuk τ = 10 MPa, cari u_s (kunci: sekitar 650 J/m³).</p>
<h4>Batas Cakupan</h4><p>Pilih hanya satu bentuk jika kondisi yang dianalisis memang didominasi mode tersebut; penggabungan kontribusi memerlukan formulasi lebih lengkap.</p>
<h4>Keterkaitan</h4><p>Hasil yang janggal sering berasal dari penggunaan MPa bersama GPa tanpa konversi atau dari pemilihan modulus yang keliru.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Energi Regangan Elastis per Satuan Volume Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan data modulus dan kurva elastis dengan estimasi kepadatan energi tanpa menganggap grafik sebagai kriteria gagal.</p>
<h4>Poin bahasan</h4><ul><li>Tabel material menyediakan modulus elastis yang digunakan sebagai kemiringan awal kurva tegangan-regangan.</li><li>Grafik tegangan-regangan menunjukkan luas elastis hingga tegangan kerja sebagai estimasi energi tersimpan.</li><li>Periksa kondisi material, temperatur, arah pengujian, serta satuan sebelum memakai angka acuan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kemiringan bagian linear awal grafik adalah modulus Young pada tarik; luas di bawah bagian elastis hingga titik kerja menyatakan energi elastis per volume.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika grafik linear sampai σ, luas segitiga memberi u = σ ε/2. Untuk baja A36, E acuan 200 GPa; angka tabel harus cocok dengan kondisi penggunaan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada grafik linear baja A36 di σ = 150 MPa, ε = σ/E = 0,00075; luas segitiga menjadi 56.250 J/m³. Latihan: baca nilai pada σ = 50 MPa (kunci: 6.250 J/m³).</p>
<h4>Batas Cakupan</h4><p>ASTM E8/E8M mengatur pengujian tarik logam, tetapi prosedur dan interpretasi lengkapnya bukan cakupan bab ini; rujuk Buku 05.</p>
<h4>Keterkaitan</h4><p>Jangan menyimpulkan ketangguhan hanya dari luas bagian elastis; kurva hingga patah menjawab pertanyaan material yang lebih luas.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Callister, Materials Science and Engineering; Buku 05.</p>
</details>
<details>
<summary><h3>F. Energi Regangan Elastis per Satuan Volume Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan penggunaan batas elastis sebagai saringan awal serta kedudukan faktor keamanan dalam evaluasi desain.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan tegangan kerja dengan batas proporsional atau luluh yang sesuai dengan data material.</li><li>Faktor keamanan terhadap luluh dapat dinyatakan sebagai rasio tegangan luluh terhadap tegangan kerja pada kasus sederhana.</li><li>Energi elastis tidak menetapkan faktor keamanan universal karena geometri dan konsekuensi kegagalan berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah rasio kapasitas acuan terhadap tuntutan desain menurut kriteria yang telah dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tarik satu arah sederhana, n_y = S_y/σ. Pada rentang linear, u kerja berbanding kuadrat tegangan, sehingga u_y/u_kerja = (S_y/σ)².</p>
<h4>Contoh &amp; latihan</h4><p>A36 dengan S_y = 250 MPa pada σ = 125 MPa memberi n_y = 2; rasio energi terhadap batas elastis linear adalah 4. Latihan: pada σ = 100 MPa, hitung n_y (kunci: 2,5).</p>
<h4>Batas Cakupan</h4><p>Rasio energi bukan pengganti pemeriksaan tegangan lokal, konsentrasi tegangan, kelelahan, atau ketentuan standar yang berlaku.</p>
<h4>Keterkaitan</h4><p>Nilai luluh A36 adalah data acuan; pastikan spesifikasi produk dan kondisi aktual sebelum menetapkan batas desain.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>G. Energi Regangan Elastis per Satuan Volume Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi keadaan ketika asumsi penyimpanan energi elastis tidak lagi menggambarkan perilaku komponen secara memadai.</p>
<h4>Poin bahasan</h4><ul><li>Luluh menimbulkan deformasi permanen sehingga model elastis linear tidak lagi mewakili seluruh kerja material.</li><li>Retak atau cacat dapat menyebabkan kerusakan lokal meskipun energi rata-rata komponen tampak kecil.</li><li>Kelebihan deformasi, sambungan longgar, dan beban berulang dapat menuntut pemeriksaan terpisah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme yang membuat komponen tidak memenuhi fungsi atau batas keselamatan yang ditetapkan; energi elastis hanyalah satu keluaran analisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada tarik linear, u = σ²/(2E) hanya sah selama respons tetap elastis. Nilai u yang kecil tidak membuktikan bebas retak atau bebas kegagalan lelah.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6 dengan σ = 200 MPa dan E = 69 GPa memberi u ≈ 289.855 J/m³, tetapi σ masih harus dibandingkan dengan S_y = 276 MPa. Latihan: jika σ = 300 MPa, apakah rumus elastis berlaku? (kunci: tidak, tegangan melampaui S_y).</p>
<h4>Batas Cakupan</h4><p>Analisis retak, kelelahan, tekuk, dan teori kegagalan tidak dikembangkan di sini; materi terkait berada pada buku rujukan khusus.</p>
<h4>Keterkaitan</h4><p>Untuk sifat ketangguhan dan pengujian material, gunakan Buku 05; bahasan kegagalan desain dirujuk ke Buku 38.</p>
<p><strong>Sumber:</strong> Buku 05, Sifat Mekanis Material; Buku 38, Konstruksi dan Perancangan Mekanikal.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kesalahan Satuan Megapascal dan Kilogram Gaya yang Lazim Terjadi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri kekeliruan konversi antara satuan tegangan SI dan kilogram-gaya, lalu menunjukkan dampaknya pada pemeriksaan dan pemilihan komponen. Gunakan kilogram-gaya sebagai satuan gaya, bukan satuan massa, dan nyatakan sistem satuan pada setiap tahap perhitungan.</p>
<details>
<summary><h3>A. Kesalahan Satuan Megapascal dan Kilogram Gaya yang Lazim Terjadi: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun urutan hitung yang menjaga konsistensi satuan gaya, luas, dan tegangan ketika beban dinyatakan dalam kilogram-gaya.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan kg sebagai massa dari kgf sebagai gaya; 1 kgf = 9,80665 N.</li><li>Konversikan luas penampang ke mm² bila gaya akhir dinyatakan dalam N dan tegangan dicari dalam MPa.</li><li>Periksa satuan setiap baris sebelum membandingkan hasil dengan tegangan luluh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Megapascal adalah N/mm²; kgf/mm² bukan MPa dan nilainya sekitar 9,80665 MPa.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = F/A; jika F dalam kgf dan A dalam mm², σ(MPa) = 9,80665F/A.</p>
<h4>Contoh &amp; latihan</h4><p>Batang berluas 50 mm² menerima 2.000 kgf. F = 19.613,3 N, sehingga σ = 19.613,3/50 = 392,3 MPa. Untuk baja A36, nilai itu melampaui sy = 250 MPa. Latihan: hitung tegangan pada 1.500 kgf dan 75 mm² (kunci: 196,1 MPa).</p>
<h4>Batas Cakupan</h4><p>Hitungan aksial ini menganggap beban sentris dan penampang seragam; konsentrasi tegangan atau tekuk memerlukan pemeriksaan lain.</p>
<h4>Keterkaitan</h4><p>Hukum Hooke hanya berlaku pada rentang elastis; prosedur uji tarik dan klasifikasi sifat material dirujuk ke Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk konteks pengujian tarik, bukan sebagai sumber konversi satuan.</p>
</details>
<details>
<summary><h3>B. Kesalahan Satuan Megapascal dan Kilogram Gaya yang Lazim Terjadi: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah salah tafsir angka pada tabel sifat material dan diagram tegangan-regangan akibat satuan atau skala sumbu yang berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Baca judul kolom, satuan, kondisi material, dan catatan kaki sebelum memakai nilai.</li><li>Periksa apakah grafik memakai MPa, N/mm², ksi, atau kgf/mm².</li><li>Jangan menyamakan titik luluh dengan kekuatan tarik maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan luluh sy menandai awal deformasi plastis menurut kriteria material yang digunakan; su adalah tegangan maksimum rekayasa pada uji tarik.</p>
<h4>Rumus &amp; prosedur</h4><p>1 MPa = 1 N/mm²; 1 kgf/mm² = 9,80665 MPa; 1 ksi = 6,89476 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Tabel mencantumkan sy baja A36 sebesar 250 MPa. Pembacaan pada grafik berunit kgf/mm² setara 250/9,80665 = 25,49 kgf/mm². Nilai 250 kgf/mm² justru setara 2.451,7 MPa, sehingga jelas bukan angka yang sama. Latihan: ubah 40 kgf/mm² menjadi MPa (kunci: 392,3 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai nominal katalog atau buku tidak menggantikan sertifikat material dan tidak selalu mewakili kondisi komponen aktual.</p>
<h4>Keterkaitan</h4><p>Buku 05 membahas sifat mekanis dan prosedur uji tarik; bab ini menggunakan sy serta su hanya sebagai data kerja untuk analisis.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; Gere dan Goodno, Mechanics of Materials; ASTM E8/E8M.</p>
</details>
<details>
<summary><h3>C. Kesalahan Satuan Megapascal dan Kilogram Gaya yang Lazim Terjadi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan cara membandingkan tegangan kerja dengan batas material tanpa mencampur satuan atau menganggap faktor keamanan sebagai pengganti desain yang benar.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan terlebih dahulu apakah pemeriksaan dibatasi luluh atau patah.</li><li>Pakai tegangan dan kekuatan dalam satuan yang sama.</li><li>Nyatakan dasar faktor keamanan dan jenis beban yang diperhitungkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap luluh adalah rasio sy terhadap tegangan kerja untuk pemeriksaan sederhana; nilainya bukan izin universal bagi semua kondisi desain.</p>
<h4>Rumus &amp; prosedur</h4><p>n = sy/σkerja; sy dan σkerja wajib memakai satuan identik. Batas sederhana: σkerja ≤ sy/n.</p>
<h4>Contoh &amp; latihan</h4><p>Baja A36 dengan sy = 250 MPa menahan tegangan aksial 100 MPa, maka n = 250/100 = 2,50. Bila tegangan yang tertulis 10,2 kgf/mm², konversinya sekitar 100,0 MPa, bukan 10,2 MPa. Latihan: untuk n target 2 dan sy 250 MPa, berapa tegangan izin sederhana? (kunci: 125 MPa).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini tidak mencakup tekuk, lelah, sambungan, dampak, korosi, atau ketidakpastian beban; standar desain yang berlaku tetap menentukan.</p>
<h4>Keterkaitan</h4><p>Analisis tegangan normal memakai σ = F/A; pembahasan teori kegagalan berada di Buku 38, bukan dalam bab ini.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>D. Kesalahan Satuan Megapascal dan Kilogram Gaya yang Lazim Terjadi: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan salah konversi beban dengan risiko kegagalan tarik, geser, puntir, atau deformasi termal pada komponen.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan geser rata-rata pada pin berbeda dari tegangan normal tarik pada batang.</li><li>Torsi menghasilkan tegangan geser yang bergantung pada geometri penampang.</li><li>Perubahan suhu pada pemuaian terkekang dapat menimbulkan tegangan termal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser rata-rata adalah gaya sejajar bidang dibagi luas bidang; tegangan termal muncul ketika pemuaian atau penyusutan akibat suhu dibatasi.</p>
<h4>Rumus &amp; prosedur</h4><p>τ = V/A; poros bulat pejal: τmaks = Tc/J; untuk batang terkekang penuh, |σtermal| = Eα|ΔT| dalam asumsi elastis linier.</p>
<h4>Contoh &amp; latihan</h4><p>Pin berdiameter 10 mm menahan gaya geser tunggal 1.000 kgf. Luasnya 78,54 mm²; τ = 9.806,65/78,54 = 124,9 MPa. Kesalahan memakai 1.000 N memberi hasil terlalu rendah. Latihan: berapa τ jika gaya 500 kgf pada luas 40 mm²? (kunci: 122,6 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus pin mengasumsikan pembebanan seragam; lentur, konsentrasi tegangan, kelonggaran, dan konfigurasi geser ganda harus dinilai terpisah.</p>
<h4>Keterkaitan</h4><p>Tegangan lentur dan torsi memakai model mekanika bahan; transformasi tegangan serta lingkaran Mohr tidak dibahas di sini.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Kesalahan Satuan Megapascal dan Kilogram Gaya yang Lazim Terjadi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca kapasitas katalog secara cermat agar rating beban komponen tidak tertukar dengan tegangan material atau ukuran massa.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan rating menyatakan gaya, massa, torsi, tekanan, atau kapasitas kerja.</li><li>Periksa satuan, kondisi pemasangan, arah beban, dan faktor layanan pada katalog.</li><li>Bandingkan beban terhitung dengan rating yang berlaku, bukan angka serupa pada kolom lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Beban kerja maksimum katalog adalah batas pabrikan untuk konfigurasi dan kondisi yang ditetapkan; angka itu tidak otomatis sama dengan sy material.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika katalog memberi kapasitas C dalam kgf dan beban desain F dalam N, syarat sederhana ialah F ≤ 9,80665C, dengan faktor layanan mengikuti spesifikasi pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Katalog pin mencantumkan kapasitas 3.000 kgf, setara 29,42 kN. Beban 25 kN berada di bawah rating tersebut; rasio kapasitas terhadap beban adalah 29,42/25 = 1,18. Latihan: ubah rating 750 kgf ke kN (kunci: 7,355 kN).</p>
<h4>Batas Cakupan</h4><p>Rating tidak boleh diekstrapolasi ke suhu, siklus, arah, atau pemasangan yang tidak tercakup dalam dokumen pabrikan.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan komponen melengkapi perhitungan tegangan; pemilihan detail desain dan teori kegagalan dirujuk ke Buku 38.</p>
<p><strong>Sumber:</strong> Katalog teknis pabrikan komponen terkait; Shigley, Mechanical Engineering Design.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Hubungan Definisi Kerja Buku Ini dengan Uji Material Buku Rujukan Metalurgi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani besaran mekanika yang dipakai dalam perhitungan komponen dengan data uji material yang dibahas lebih luas dalam Buku 05. Setiap keputusan di sini dibatasi pada pemeriksaan tegangan, regangan, respons elastis, dan kecocokan data; evaluasi kegagalan lanjutan dirujuk ke buku yang sesuai.</p>
<details>
<summary><h3>A. Hubungan Definisi Kerja Buku Ini dengan Uji Material Buku Rujukan Metalurgi: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan data tarik material dengan pemeriksaan awal terhadap mode gagal komponen, tanpa menggantikan evaluasi desain lengkap.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan apakah beban dominan berupa tarik aksial, geser, lentur, torsi, atau gabungan yang masih dapat dipisahkan untuk pemeriksaan awal.</li><li>Gunakan tegangan nominal dan batas luluh sebagai penyaring; konsentrasi tegangan, kelelahan, dan teori kegagalan memerlukan rujukan desain khusus.</li><li>Bedakan deformasi elastis yang pulih dari luluh yang meninggalkan perubahan bentuk permanen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk batang tarik prismatis, tegangan normal nominal adalah gaya aksial dibagi luas penampang. Batas luluh dari data material menjadi pembanding awal, bukan jaminan keselamatan untuk semua kondisi.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = P/A; untuk pemeriksaan awal baja A36, σ < Sy = 250 MPa. Regangan elastis aksial ε = σ/E, dengan E = 200 GPa.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 berluas 400 mm² menerima 60 kN: σ = 60.000/400 = 150 MPa, di bawah Sy; ε = 150/200.000 = 0,00075. Ini hanya pemeriksaan nominal. Latihan: berapa tegangan jika P = 80 kN dan A = 500 mm²? (kunci: 160 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai luluh dan tarik harus sesuai kondisi material serta bentuk produk; data A36 di sini ialah nilai kerja yang diberikan, bukan sertifikasi lot.</p>
<h4>Keterkaitan</h4><p>Prosedur uji tarik dan makna rinci hasilnya mengikuti Buku 05. Transformasi tegangan serta teori kegagalan berada di Buku 37 dan Buku 38.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk uji tarik logam.</p>
</details>
<details>
<summary><h3>B. Hubungan Definisi Kerja Buku Ini dengan Uji Material Buku Rujukan Metalurgi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memakai parameter elastis dan kekuatan yang tercantum pada katalog secara konsisten saat menyaring komponen tersedia.</p>
<h4>Poin bahasan</h4><ul><li>Cocokkan jenis material, kondisi perlakuan, ukuran, temperatur, dan satuan katalog dengan kebutuhan kerja.</li><li>Gunakan modulus untuk memperkirakan kekakuan; jangan menafsirkan modulus tinggi sebagai bukti kekuatan luluh tinggi.</li><li>Periksa apakah katalog menyatakan nilai minimum, tipikal, atau hasil pengujian tertentu sebelum membandingkan angka.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus Young E menyatakan kemiringan bagian elastis hubungan tegangan normal terhadap regangan normal. Angka Poisson ν menghubungkan regangan lateral dengan regangan aksial pada kondisi elastis isotropik.</p>
<h4>Rumus &amp; prosedur</h4><p>ε = σ/E; ν = −ε_lateral/ε_aksial. Untuk bahan isotropik elastis, G = E/[2(1+ν)] dan K = E/[3(1−2ν)].</p>
<h4>Contoh &amp; latihan</h4><p>Katalog aluminium 6061-T6 menyatakan E = 69 GPa dan ν = 0,33. Maka G = 69/[2(1,33)] = 25,94 GPa, sejalan dengan nilai kerja 25,9 GPa. Latihan: hitung G untuk kuningan dengan E = 105 GPa dan ν = 0,34. (kunci: 39,18 GPa).</p>
<h4>Batas Cakupan</h4><p>Hubungan isotropik tersebut tidak berlaku otomatis untuk laminat, material berarah, atau respons plastis; gunakan spesifikasi produsen untuk kondisi aktual.</p>
<h4>Keterkaitan</h4><p>Buku 05 menjadi acuan pembacaan sifat material dan variasi hasil uji; katalog pabrikan melengkapi, bukan menggantikan, ketertelusuran material.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Callister, Materials Science and Engineering.</p>
</details>
<details>
<summary><h3>C. Hubungan Definisi Kerja Buku Ini dengan Uji Material Buku Rujukan Metalurgi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyediakan pemeriksaan kewajaran sederhana untuk menemukan kesalahan hitung sebelum hasil digunakan dalam penilaian komponen.</p>
<h4>Poin bahasan</h4><ul><li>Periksa dimensi, konversi satuan, serta apakah luas penampang memakai satuan yang selaras dengan gaya.</li><li>Bandingkan prediksi regangan dengan orde besarnya; regangan elastis logam pada tegangan kerja biasanya jauh di bawah satu persen.</li><li>Untuk torsi poros bulat, pastikan radius luar dipakai saat menghitung tegangan geser maksimum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan geser nominal pada poros bulat pejal yang menerima torsi T berubah linier terhadap radius; nilai maksimum terjadi di permukaan luar.</p>
<h4>Rumus &amp; prosedur</h4><p>τ_max = Tc/J, dengan J = πd⁴/32 dan c = d/2; sehingga τ_max = 16T/(πd³). Dalam elastisitas, γ = τ/G.</p>
<h4>Contoh &amp; latihan</h4><p>Poros baja A36 berdiameter 20 mm menerima T = 100 N·m. τ_max = 16(100.000 N·mm)/[π(20 mm)³] = 63,7 MPa. Dengan G = 76.900 MPa, γ = 0,000828. Latihan: untuk T = 50 N·m pada diameter sama, tentukan τ_max. (kunci: 31,8 MPa).</p>
<h4>Batas Cakupan</h4><p>Rumus mengasumsikan poros bulat pejal, torsi murni, dan respons elastis; alur pasak atau perubahan diameter menuntut pemeriksaan tambahan.</p>
<h4>Keterkaitan</h4><p>Jika hitungan tangan berbeda dari perangkat lunak, verifikasi masukan material, geometri, dan kondisi batas; hasil uji tarik sendiri tidak mengukur kapasitas torsi langsung.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>D. Hubungan Definisi Kerja Buku Ini dengan Uji Material Buku Rujukan Metalurgi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan praktis ketika angka hasil uji atau nilai katalog dipindahkan ke perhitungan sambungan dan struktur bengkel.</p>
<h4>Poin bahasan</h4><ul><li>Jangan menyamakan tegangan lentur dengan gaya dibagi luas; distribusi lentur bergantung pada momen dan jarak dari sumbu netral.</li><li>Hindari mencampur MPa, N, dan mm tanpa konversi yang konsisten.</li><li>Jangan memakai kekuatan tarik maksimum sebagai batas tegangan kerja elastis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada balok elastis lurus, tegangan normal lentur nominal sebanding dengan momen lentur dan jarak serat dari sumbu netral, serta berbanding terbalik dengan momen inersia luas.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = My/I. Untuk penampang persegi panjang, I = bh³/12 dan tegangan permukaan maksimum dapat ditulis σ_max = 6M/(bh²).</p>
<h4>Contoh &amp; latihan</h4><p>Balok baja A36 berukuran b = 30 mm, h = 60 mm, dengan M = 0,30 kN·m: σ_max = 6(300.000 N·mm)/(30 × 60² mm³) = 16,7 MPa. Memasukkan luas bh sebagai pengganti I akan menghasilkan model yang keliru. Latihan: hitung σ_max saat M = 0,60 kN·m. (kunci: 33,3 MPa).</p>
<h4>Batas Cakupan</h4><p>Model mengandaikan balok prismatis, lentur sederhana, dan bahan elastis; sambungan, beban setempat, serta tekuk perlu dianalisis terpisah.</p>
<h4>Keterkaitan</h4><p>Data uji dari Buku 05 hanya dapat dipakai setelah dipastikan mewakili bahan komponen. Bekas retak atau deformasi bengkok tidak dapat dinilai dari tegangan nominal saja.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Hubungan Definisi Kerja Buku Ini dengan Uji Material Buku Rujukan Metalurgi: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan pilihan awal berdasarkan batas tegangan, kekakuan, dan perubahan dimensi akibat temperatur, disertai pernyataan tentang keterbatasan keputusan.</p>
<h4>Poin bahasan</h4><ul><li>Pilih geometri atau bahan dengan mempertimbangkan kekuatan dan kekakuan sebagai kebutuhan yang berbeda.</li><li>Untuk komponen terkekang, perkirakan tegangan termal elastis sebelum mengabaikan perubahan temperatur.</li><li>Catat asumsi serta data yang belum terverifikasi agar keputusan dapat ditinjau kembali.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan termal muncul ketika pemuaian atau penyusutan bebas akibat perubahan temperatur dibatasi. Untuk batang elastis yang sepenuhnya terkekang, besar tegangan ideal bergantung pada modulus, koefisien muai, dan perubahan temperatur.</p>
<h4>Rumus &amp; prosedur</h4><p>σ_th = EαΔT untuk pengekangan penuh satu dimensi; tanda tegangan bergantung pada pemanasan atau pendinginan dan arah batasan. Pemuaian bebas: ΔL = αLΔT.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 dengan α = 12 × 10⁻⁶/°C mengalami kenaikan 40°C dan terkekang penuh: σ_th = 200.000 MPa × 12 × 10⁻⁶/°C × 40°C = 96 MPa. Latihan: tentukan besar tegangan untuk ΔT = 25°C. (kunci: 60 MPa).</p>
<h4>Batas Cakupan</h4><p>Nilai ideal mengabaikan kelenturan penyangga, gradien temperatur, plastisitas, dan relaksasi; koefisien muai harus diambil dari data yang sesuai.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir memerlukan pencocokan hasil dengan mutu material aktual dari Buku 05 serta pemeriksaan desain lanjutan yang berada di luar cakupan buku ini.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>F. Hubungan Definisi Kerja Buku Ini dengan Uji Material Buku Rujukan Metalurgi: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan notasi operasional agar angka analisis, katalog, dan laporan uji dapat dibandingkan tanpa ambiguitas.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan σ untuk tegangan normal, τ untuk tegangan geser, ε untuk regangan normal, dan γ untuk regangan geser.</li><li>Nyatakan modulus dalam satuan tekanan dan rasio Poisson sebagai bilangan tanpa dimensi.</li><li>Tuliskan kondisi data, misalnya temperatur dan keadaan material, bersama angka yang dipakai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus bulk K mengukur respons tekanan hidrostatik terhadap perubahan regangan volumetrik elastis. Pada bahan isotropik, nilainya berkaitan dengan E dan ν; tanda tekanan dan perubahan volume harus mengikuti konvensi yang dinyatakan.</p>
<h4>Rumus &amp; prosedur</h4><p>K = E/[3(1−2ν)]. Untuk baja A36 dengan E = 200 GPa dan ν = 0,30, K = 200/[3(0,40)] = 166,7 GPa.</p>
<h4>Contoh &amp; latihan</h4><p>Pada spesimen aluminium 6061-T6, E = 69 GPa dan ν = 0,33 memberi K = 69/[3(1−0,66)] = 67,65 GPa, dibulatkan menjadi 67,6 GPa. Latihan: hitung K bila E = 100 GPa dan ν = 0,25. (kunci: 66,7 GPa).</p>
<h4>Batas Cakupan</h4><p>Pembulatan angka tidak menghapus variasi material; jangan menyalin satuan panjang atau gaya ke besaran modulus tanpa pemeriksaan dimensi.</p>
<h4>Keterkaitan</h4><p>ASTM E8/E8M mengatur metode uji tarik spesimen logam, sedangkan interpretasi laporan dan sifat material dibahas pada Buku 05.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; ASTM E8/E8M; Gere dan Goodno, Mechanics of Materials.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menggabungkan tarik, geser, dan puntir dalam satu rakitan hipotetis untuk memperlihatkan bagaimana model mekanika bahan membantu pemeriksaan awal komponen. Angka contoh bersifat ilustratif; keputusan produksi tetap memerlukan data material, geometri, sambungan, dan kondisi layanan yang sesuai.</p>
<details>
<summary><h3>A. Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali kekeliruan yang membuat hasil hitung rakitan tidak mewakili keadaan komponen sebenarnya, terutama dalam penentuan luas efektif dan pembebanan.</p>
<h4>Poin bahasan</h4><ul><li>Luas batang dihitung dari penampang bersih bila terdapat lubang atau takikan.</li><li>Bidang geser baut ditentukan dari letak bidang sambungan terhadap bagian berulir.</li><li>Diameter poros harus merupakan diameter pada penampang kritis, bukan ukuran nominal kopling.</li><li>Satuan gaya, panjang, torsi, dan tegangan harus konsisten.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan nominal adalah gaya dalam dibagi luas acuan penampang; nilainya tidak otomatis menggambarkan konsentrasi tegangan lokal pada sudut tajam, ulir, atau perubahan diameter.</p>
<h4>Rumus &amp; prosedur</h4><p>Batang: σ=F/A. Baut: τ=V/(nA). Poros bulat pejal: τmaks=Tr/J, dengan J=πd⁴/32.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja berluas 80 mm² menerima 12 kN, sehingga σ=12.000/80=150 MPa. Baut berdiameter 8 mm menahan 6 kN dalam geser ganda: A=50,27 mm² per bidang dan τ=6.000/(2×50,27)=59,7 MPa. Poros pejal berdiameter 20 mm menerima 120 N·m: τmaks=120.000×10/(π×20⁴/32)=76,4 MPa. Latihan: hitung tegangan batang 10 kN dengan luas 100 mm² (kunci: 100 MPa).</p>
<h4>Batas Cakupan</h4><p>Perhitungan nominal ini tidak memeriksa kelelahan, kontak lubang, kelonggaran, prategang baut, konsentrasi tegangan, ataupun kapasitas sambungan secara lengkap.</p>
<h4>Keterkaitan</h4><p>Kesalahan bengkel kerap berawal dari menganggap tegangan nominal sebagai satu-satunya ukuran aman; pemeriksaan geometri dan lintasan beban tetap diperlukan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Shigley, Mechanical Engineering Design; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>B. Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun keputusan desain awal berdasarkan beban kerja, geometri, sifat elastis, dan kebutuhan pemeriksaan komponen yang berbeda.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan luas minimum batang dari gaya aksial dan batas tegangan kerja yang dipilih.</li><li>Pilih jumlah serta diameter baut berdasarkan jumlah bidang geser yang benar-benar bekerja.</li><li>Periksa modulus penampang puntir poros terhadap torsi layanan.</li><li>Tentukan margin desain menurut ketidakpastian beban dan konsekuensi kegagalan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan kerja adalah taksiran tegangan akibat beban layanan pada model yang ditetapkan; ia bukan nilai luluh material maupun izin universal untuk semua aplikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batas kerja σizin, Amin=F/σizin. Untuk puntir pejal, τmaks=16T/(πd³). Elastisitas isotropik memberi G=E/[2(1+ν)].</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 membawa 20 kN dengan batas kerja ilustratif 125 MPa: Amin=20.000/125=160 mm². Jika dipilih 180 mm², σ=111,1 MPa. Untuk A36, G=200/[2(1+0,30)]=76,9 GPa, konsisten dengan data acuan. Latihan: luas minimum pada 15 kN dan 100 MPa? (kunci: 150 mm²).</p>
<h4>Batas Cakupan</h4><p>Nilai 125 MPa hanya asumsi contoh, bukan tegangan izin yang ditetapkan kode. Baut juga perlu pemeriksaan tarik, tumpu, tepi pelat, dan pengencangan.</p>
<h4>Keterkaitan</h4><p>Keputusan akhir harus menyatukan kekuatan nominal, kekakuan yang dibutuhkan, ruang pemasangan, serta akses inspeksi, bukan sekadar memilih komponen dengan tegangan terkecil.</p>
<p><strong>Sumber:</strong> Beer & Johnston, Mechanics of Materials; Gere & Goodno, Mechanics of Materials; data A36 sesuai cakupan buku.</p>
</details>
<details>
<summary><h3>C. Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan notasi seragam agar lembar hitung, gambar kerja, dan komunikasi teknis tidak mencampur besaran atau satuan.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan gaya aksial F, gaya geser V, dan torsi T.</li><li>Nyatakan dimensi panjang dalam milimeter bila tegangan dihitung dalam MPa.</li><li>Cantumkan jumlah bidang geser n serta arti luas yang digunakan.</li><li>Gunakan indeks untuk membedakan nilai nominal, maksimum, dan izin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Satu MPa sama dengan satu N/mm²; satu GPa sama dengan 1.000 MPa. Simbol ν menyatakan angka Poisson, sedangkan E dan G masing-masing modulus Young dan modulus geser.</p>
<h4>Rumus &amp; prosedur</h4><p>Regangan aksial ε=δ/L; regangan geser γ≈rφ/L untuk puntiran kecil. Dalam elastis linier, σ=Eε dan τ=Gγ.</p>
<h4>Contoh &amp; latihan</h4><p>Batang sepanjang 500 mm bertambah 0,25 mm, sehingga ε=0,25/500=0,0005. Dengan E baja 200.000 MPa, σ=200.000×0,0005=100 MPa. Latihan: poros dengan rφ/L=0,001 memiliki γ berapa? (kunci: 0,001, tanpa satuan).</p>
<h4>Batas Cakupan</h4><p>Radian diperlakukan sebagai bilangan tak berdimensi pada pendekatan regangan kecil. Konversi torsi wajib: 1 N·m=1.000 N·mm.</p>
<h4>Keterkaitan</h4><p>Notasi yang konsisten mencegah kesalahan faktor seribu, khususnya saat nilai torsi dalam N·m dipasangkan dengan diameter milimeter.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Callister, Materials Science and Engineering; standar satuan SI.</p>
</details>
<details>
<summary><h3>D. Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih persamaan yang sesuai untuk tiga jenis pembebanan pada model rakitan, sekaligus menyatakan prasyarat penggunaannya.</p>
<h4>Poin bahasan</h4><ul><li>Tarik aksial memakai tegangan rata-rata pada penampang yang ditentukan.</li><li>Geser baut memakai pembagian beban ideal antarb idang geser.</li><li>Puntir poros bulat memakai teori elastis untuk penampang dan material yang sesuai.</li><li>Regangan menghubungkan deformasi terukur dengan respons elastis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Model kerja adalah penyederhanaan analitis yang menganggap material homogen, isotropik, dan elastis linier dalam rentang pemakaian persamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ=F/A; δ=FL/(AE); τ=V/(nA); τ=Tr/J; φ=TL/(JG). Untuk silinder pejal, J=πd⁴/32.</p>
<h4>Contoh &amp; latihan</h4><p>Batang aluminium 6061-T6, A=150 mm², L=400 mm, menerima 9 kN. σ=60 MPa dan δ=FL/(AE)=9.000×400/(150×69.000)=0,348 mm. Latihan: jika luasnya 100 mm², berapa σ? (kunci: 90 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan tidak menangani plastisitas, distribusi kontak rumit, lentur gabungan, sambungan fleksibel, ataupun transformasi tegangan. Untuk kasus demikian diperlukan analisis lanjutan di luar cakupan bab.</p>
<h4>Keterkaitan</h4><p>Persamaan ini menyediakan pemeriksaan awal komponen; kondisi batas dan lintasan gaya harus diperiksa sebelum hasilnya dipakai untuk keputusan desain.</p>
<p><strong>Sumber:</strong> Gere & Goodno, Mechanics of Materials; Beer & Johnston, Mechanics of Materials; Buku 37: Konstruksi dan Perancangan Mekanikal untuk transformasi tegangan.</p>
</details>
<details>
<summary><h3>E. Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan analisis yang dapat diterapkan pada rakitan tanpa kehilangan jejak asumsi maupun satuan.</p>
<h4>Poin bahasan</h4><ul><li>Buat sketsa komponen dan tandai gaya, torsi, tumpuan, serta penampang kritis.</li><li>Tentukan luas bersih, jumlah bidang geser, diameter, dan panjang ukur.</li><li>Hitung tegangan serta deformasi tiap komponen secara terpisah.</li><li>Bandingkan hasil dengan batas material atau kriteria desain yang ditetapkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penampang kritis ialah lokasi yang dipilih untuk evaluasi karena memiliki gaya dalam besar, luas efektif kecil, atau perubahan geometri yang relevan.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan kerja: keseimbangan gaya dan momen; hitung σ=F/A, τ=V/(nA) atau Tr/J; lalu ε=σ/E dan δ=εL bila asumsi elastis berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Poros pejal d=16 mm membawa T=80 N·m. Dengan T=80.000 N·mm, τmaks=16T/(πd³)=99,5 MPa. Jika G=76.900 MPa dan L=300 mm, φ=TL/(JG), dengan J=π16⁴/32=6.434 mm⁴, menghasilkan φ=0,0485 rad. Latihan: hitung τ untuk T=40 N·m pada d=20 mm (kunci: 25,5 MPa).</p>
<h4>Batas Cakupan</h4><p>Langkah ini belum mencakup distribusi tegangan pada alur pasak, sambungan bertingkat, atau beban dinamis; lokasi konsentrasi perlu ditangani terpisah.</p>
<h4>Keterkaitan</h4><p>Mencatat unit setiap tahap memungkinkan pemeriksa lain mengulang hitungan dan menemukan kesalahan sebelum gambar dilepas ke produksi.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>F. Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data material dan grafik secara tepat tanpa menyamakan nilai acuan dengan jaminan kinerja rakitan.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel menyebut paduan, kondisi perlakuan, bentuk produk, dan satuan.</li><li>Bedakan modulus elastisitas dari kekuatan luluh serta kekuatan tarik maksimum.</li><li>Baca diagram tegangan-regangan berdasarkan definisi uji dan arah pembebanan.</li><li>Gunakan tabel dimensi baut atau poros sesuai standar yang dirujuk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus Young adalah kemiringan bagian elastis linier diagram σ-ε; titik luluh menandai awal deformasi plastis menurut definisi material atau metode uji yang berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Kemiringan elastis E=Δσ/Δε. Untuk material isotropik, K=E/[3(1−2ν)] dan G=E/[2(1+ν)].</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A36 dengan E=200 GPa dan ν=0,30, K=200/[3(1−0,60)]=166,7 GPa. Nilai ini konsisten dengan hubungan elastis isotropik. Latihan: hitung G untuk kuningan E=105 GPa, ν=0,34 (kunci: 39,2 GPa).</p>
<h4>Batas Cakupan</h4><p>Grafik uji tarik tidak otomatis mewakili semua arah, temperatur, ketebalan, atau kondisi permukaan komponen. Prosedur uji tarik dirujuk, bukan diulang, di sini.</p>
<h4>Keterkaitan</h4><p>Untuk definisi sifat mekanis, prosedur uji, keuletan, dan ketangguhan, gunakan Buku 05 sebagai acuan utama; grafik hanya dibaca sesuai spesifikasi sampel.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M; Callister, Materials Science and Engineering; Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh.</p>
</details>
<details>
<summary><h3>G. Studi Penutup: Batang Tarik, Baut Geser, dan Poros Puntir dalam Satu Rakitan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara membandingkan respons hitung dengan batas yang dipilih serta mengungkap keterbatasan faktor keamanan tunggal.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan dahulu apakah pembandingnya tegangan luluh, kekuatan tarik, atau batas izin kode.</li><li>Gunakan nilai material yang cocok dengan bentuk produk dan kondisi layanan.</li><li>Evaluasi batang, baut, dan poros terhadap mode kegagalannya masing-masing.</li><li>Dokumentasikan ketidakpastian beban, toleransi, dan konsekuensi kerusakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap luluh dalam tarik sederhana dapat didefinisikan sebagai n=Sy/σnom; definisi tersebut hanya berlaku untuk pembandingan yang dinyatakan, bukan seluruh rakitan.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat pemeriksaan ilustratif: σnom≤Sy/n. Untuk A36, Sy=250 MPa; untuk 6061-T6, Sy=276 MPa. Nilai batas desain nyata mengikuti standar dan kondisi layanan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 bertegangan 100 MPa memberi n=250/100=2,50 terhadap luluh nominal. Ini belum menyatakan aman terhadap sambungan atau beban berulang. Latihan: jika tegangan 125 MPa, berapa n? (kunci: 2,00).</p>
<h4>Batas Cakupan</h4><p>Faktor ini tidak menggantikan pemeriksaan geser baut, tumpu, kelelahan, tekuk, patah, atau ketentuan regulasi. Teori kegagalan dibahas di Buku 38.</p>
<h4>Keterkaitan</h4><p>Rakitan diterima hanya setelah tiap mode relevan diperiksa dengan kriteria yang sesuai; tegangan terendah pada satu komponen tidak menjamin komponen lain aman.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials; Buku 38: Konstruksi dan Perancangan Mekanikal.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Latihan Menghitung Regangan dari Tegangan pada Tiga Material Berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan regangan normal dari tegangan pada baja, aluminium, dan kuningan dengan model elastis linear. Nilai hasil hitung berlaku hanya ketika asumsi dan batas penggunaan data material dinyatakan dengan jelas.</p>
<details>
<summary><h3>A. Latihan Menghitung Regangan dari Tegangan pada Tiga Material Berbeda: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan hubungan kerja antara tegangan normal dan regangan aksial sebelum nilai numerik dibandingkan pada tiga material.</p>
<h4>Poin bahasan</h4><ul><li>Untuk batang berpenampang seragam dengan beban aksial sentris, tegangan nominal dihitung dari gaya dibagi luas penampang.</li><li>Regangan normal adalah perubahan panjang relatif terhadap panjang awal, sehingga tidak memiliki satuan.</li><li>Hubungan linear hanya digunakan pada respons elastis dan dengan modulus Young yang sesuai untuk material serta kondisi pengujian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam latihan ini, regangan aksial ε didefinisikan sebagai ΔL/L₀, sedangkan tegangan nominal σ adalah P/A. Tanda positif menunjukkan tarik; tanda negatif menunjukkan tekan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = P/A; ε = σ/E. Untuk baja A36 digunakan E = 200 GPa, aluminium 6061-T6 E = 69 GPa, dan kuningan E = 105 GPa.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 menerima σ = 120 MPa. Karena 200 GPa = 200.000 MPa, ε = 120/200.000 = 0,000600, atau 600 με. Latihan: berapa regangan aluminium 6061-T6 pada 138 MPa? (kunci: 0,00200 atau 2.000 με).</p>
<h4>Batas Cakupan</h4><p>Persamaan tidak menggambarkan regangan plastis setelah luluh. Tegangan lokal akibat takik, sambungan, atau perubahan luas juga tidak terwakili oleh tegangan nominal sederhana.</p>
<h4>Keterkaitan</h4><p>Nilai E adalah definisi kerja untuk analisis, bukan pengganti pembahasan sifat material. Dasar karakterisasi mekanis dirujuk ke Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>B. Latihan Menghitung Regangan dari Tegangan pada Tiga Material Berbeda: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membiasakan urutan penghitungan yang mengurangi kesalahan satuan saat tegangan diketahui dan regangan dicari.</p>
<h4>Poin bahasan</h4><ul><li>Catat material dan modulus Young yang dipasangkan dengannya; jangan mengambil modulus geser untuk regangan aksial.</li><li>Samakan satuan tegangan dan modulus, misalnya keduanya dalam MPa, sebelum pembagian dilakukan.</li><li>Periksa tanda beban dan apakah tegangan yang diberikan masih berada dalam kawasan elastis.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regangan hasil hitung merupakan respons aksial satu dimensi berdasarkan hubungan konstitutif linear. Besaran ini tidak sama dengan pertambahan panjang, yang baru diperoleh setelah dikalikan panjang awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun ε = σ/E, ubah E dari GPa ke MPa dengan faktor 1.000, lalu nyatakan hasil sebagai bilangan tanpa satuan atau dalam mikroregangan, με = ε × 10⁶.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kuningan dengan σ = 42 MPa dan E = 105 GPa = 105.000 MPa, ε = 42/105.000 = 0,000400, setara 400 με. Jika panjang ukur 250 mm, ΔL = εL₀ = 0,100 mm. Latihan: baja A36 diberi 80 MPa; tentukan ε. (kunci: 0,000400 atau 400 με).</p>
<h4>Batas Cakupan</h4><p>Langkah ini menganggap beban statis dan distribusi tegangan aksial merata. Beban dinamis, suhu berubah, atau deformasi besar memerlukan pemeriksaan tambahan.</p>
<h4>Keterkaitan</h4><p>Prosedur uji tarik yang menghasilkan data tegangan dan regangan tidak diuraikan di sini; rujuk ASTM E8/E8M serta Buku 05 untuk konteks pengujian.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; ASTM E8/E8M, Standard Test Methods for Tension Testing of Metallic Materials.</p>
</details>
<details>
<summary><h3>C. Latihan Menghitung Regangan dari Tegangan pada Tiga Material Berbeda: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan nilai modulus dari tabel dengan posisi tegangan pada kurva tegangan-regangan, tanpa memperlakukan grafik sebagai sumber data universal.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan tabel menyebut paduan, kondisi perlakuan, temperatur, serta satuan modulus yang dipakai.</li><li>Pada kurva elastis linear, kemiringan awal berkaitan dengan modulus Young; titik luluh menandai batas penting bagi perhitungan elastis sederhana.</li><li>Baca tegangan pada sumbu yang benar dan jangan menyamakan kekuatan tarik ultimit dengan tegangan izin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus Young adalah kemiringan respons tegangan normal terhadap regangan normal dalam wilayah linear. Grafik standar mengilustrasikan perilaku, tetapi angka desain harus berasal dari data material yang cocok.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pembacaan linear, gunakan ε = σ/E. Sebagai pemeriksaan, bandingkan σ dengan tegangan luluh yang tersedia; kurva aktual dapat menyimpang dari garis lurus menjelang luluh.</p>
<h4>Contoh &amp; latihan</h4><p>Aluminium 6061-T6 pada σ = 207 MPa dengan E = 69.000 MPa memberi ε = 207/69.000 = 0,00300 atau 3.000 με. Nilai itu di bawah sy = 276 MPa yang diberikan, tetapi penilaian desain tetap memerlukan kondisi layanan. Latihan: kuningan dengan σ = 21 MPa dan E = 105 GPa, berapa ε? (kunci: 0,000200 atau 200 με).</p>
<h4>Batas Cakupan</h4><p>Nilai tabel dapat berbeda antarproduk dan kondisi. Jangan memperpanjang garis elastis melampaui rentang yang didukung kurva atau data pengujian.</p>
<h4>Keterkaitan</h4><p>Untuk definisi luluh, kekuatan tarik, dan prosedur penarikan kurva, gunakan Buku 05; pembacaan di sini dibatasi pada kebutuhan perhitungan regangan.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; Hibbeler, Mechanics of Materials; ASTM E8/E8M.</p>
</details>
<details>
<summary><h3>D. Latihan Menghitung Regangan dari Tegangan pada Tiga Material Berbeda: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai apakah tegangan kerja menghasilkan regangan elastis yang dapat diterima, dengan faktor keamanan terhadap luluh sebagai pemeriksaan sederhana.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan kriteria terlebih dahulu, misalnya tegangan kerja tidak melampaui tegangan luluh dibagi faktor keamanan yang disyaratkan.</li><li>Gunakan kekuatan luluh yang relevan bagi material dan kondisinya; jangan menganggap nilai ultimit sebagai batas elastis.</li><li>Sesudah lolos pemeriksaan tegangan, hitung regangan dan bandingkan dengan batas deformasi fungsi komponen bila tersedia.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap luluh n didefinisikan sebagai sy dibagi tegangan kerja untuk kasus tarik sederhana. Nilainya bukan jaminan keselamatan untuk semua mode pembebanan.</p>
<h4>Rumus &amp; prosedur</h4><p>n = sy/σ kerja; ekuivalen dengan σ kerja ≤ sy/n target. Untuk baja A36 pada data yang ditetapkan, sy = 250 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Baja A36 (Sy = 250 MPa, E = 200 GPa) menerima σ = 125 MPa, sehingga n = 250/125 = 2,00 dan ε = 125/200.000 = 0,000625 (625 με). Latihan: Al 6061-T6 (Sy = 276 MPa, E = 69 GPa) pada σ = 138 MPa; hitung n dan ε (kunci: n = 2,00; ε = 2.000 με).</p>
<h4>Batas Cakupan</h4><p>Kriteria ini hanya pemeriksaan tarik aksial elastis. Nilai faktor yang diperlukan bergantung pada standar, ketidakpastian, konsekuensi kegagalan, dan kondisi operasi.</p>
<h4>Keterkaitan</h4><p>Perhitungan tidak menggantikan rancangan komponen atau evaluasi teori kegagalan. Pembahasan lanjutan tentang teori kegagalan berada di Buku 38.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Beer dan Johnston, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Latihan Menghitung Regangan dari Tegangan pada Tiga Material Berbeda: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan hitungan regangan sebagai penyaring awal terhadap deformasi berlebih, sambil mengenali kegagalan yang tidak terwakili oleh model aksial elastis.</p>
<h4>Poin bahasan</h4><ul><li>Luluh menimbulkan deformasi permanen; cegah dengan membatasi tegangan kerja menurut kriteria desain yang berlaku.</li><li>Patah dapat terjadi setelah retak berkembang, sehingga regangan elastis kecil saja tidak membuktikan komponen bebas cacat.</li><li>Kelelahan, korosi, konsentrasi tegangan, dan ketidakstabilan tekan membutuhkan penilaian tersendiri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme yang membuat fungsi atau integritas komponen tidak terpenuhi. Regangan dari σ/E hanya menggambarkan respons elastis nominal pada model yang dipilih.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan awal batang tarik, ε = σ/E dan ΔL = εL₀. Persamaan tersebut tidak menghitung umur lelah, pertumbuhan retak, atau tekuk kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Kuningan pada tegangan nominal 60 MPa dengan E = 105.000 MPa menghasilkan ε = 60/105.000 = 0,000571, sekitar 571 με. Hitungan ini tidak membuktikan ketahanan terhadap retak atau beban berulang. Latihan: batang baja A36 pada 150 MPa, tentukan regangan elastis. (kunci: 0,000750 atau 750 με).</p>
<h4>Batas Cakupan</h4><p>Data luluh dan ultimit kuningan tidak ditetapkan dalam spesifikasi bab ini; jangan menyimpulkan faktor keamanan atau margin patah tanpa data yang sesuai.</p>
<h4>Keterkaitan</h4><p>Gunakan Buku 05 untuk konteks keuletan dan ketangguhan. Analisis tegangan gabungan serta teori kegagalan berada di Buku 37 dan Buku 38.</p>
<p><strong>Sumber:</strong> Callister, Materials Science and Engineering; Shigley, Mechanical Engineering Design; Gere dan Goodno, Mechanics of Materials.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Tegangan Izin Kerja Pengantar sebelum Masuk Kriteria Kegagalan Buku 38</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tegangan izin sebagai alat penyaringan awal untuk menilai apakah beban kerja dan pilihan komponen layak ditelaah lebih lanjut. Pemeriksaan yang dibahas bukan pengganti kriteria kegagalan terperinci, yang menjadi ranah Buku 38.</p>
<details>
<summary><h3>A. Tegangan Izin Kerja Pengantar sebelum Masuk Kriteria Kegagalan Buku 38: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan batas pembanding awal antara tegangan akibat beban kerja dan kekuatan acuan material.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan izin lazimnya diturunkan dari kekuatan acuan dibagi faktor keamanan.</li><li>Untuk bahan ulet, luluh dapat dipakai sebagai acuan awal pada pembebanan sederhana.</li><li>Nilai faktor keamanan mempertimbangkan ketidakpastian beban, material, geometri, dan konsekuensi kerusakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan n adalah rasio kekuatan acuan terhadap tegangan kerja yang dibandingkan dengannya. Tegangan izin bukan jaminan bebas gagal untuk semua keadaan pembebanan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ_izin = S_y/n; syarat awal: σ_kerja ≤ σ_izin. Persamaan ini tidak mencakup pemeriksaan multiaxial atau kriteria kegagalan.</p>
<h4>Contoh &amp; latihan</h4><p>Batang A36 berluas 200 mm² menerima 20 kN. σ_kerja = 20.000/200 = 100 MPa. Dengan n = 2 dan S_y = 250 MPa, σ_izin = 125 MPa, sehingga pemeriksaan awal lolos. Latihan: Jika gaya menjadi 28 kN dengan data sama, apakah lolos? (kunci: 140 MPa > 125 MPa, tidak lolos.)</p>
<h4>Batas Cakupan</h4><p>Jangan menetapkan n secara sembarang; ikuti standar, ketentuan proyek, dan konsekuensi layanan.</p>
<h4>Keterkaitan</h4><p>Penetapan nilai kekuatan material dan makna luluh dirujuk ke Buku 05; kriteria kegagalan lanjutan dibahas di Buku 38.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Beer dan Johnston, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>B. Tegangan Izin Kerja Pengantar sebelum Masuk Kriteria Kegagalan Buku 38: Mode Gagal yang Harus Dicegah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pemeriksaan kepada bentuk kerusakan yang mungkin muncul pada komponen, bukan sekadar satu nilai tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Tarikan dapat memicu luluh atau putus; tekanan dapat menyebabkan luluh maupun tekuk.</li><li>Geser pada sambungan bisa mengakibatkan pergeseran, sedangkan torsi dapat memuntir poros berlebihan.</li><li>Kelelahan, keausan, korosi, dan kerusakan sambungan mungkin memerlukan pemeriksaan tersendiri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mode gagal adalah cara komponen kehilangan fungsi atau integritas. Tegangan izin hanya menyaring respons tegangan tertentu dan tidak otomatis mencakup seluruh mekanisme kerusakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk geser rata-rata pada penampang: τ = V/A. Pemeriksaan awal membandingkan τ kerja dengan nilai izin geser yang ditetapkan sesuai acuan desain.</p>
<h4>Contoh &amp; latihan</h4><p>Pin berdiameter 10 mm menahan gaya geser tunggal 1,2 kN. A = π(10²)/4 = 78,54 mm², sehingga τ = 1.200/78,54 = 15,3 MPa. Jika batas izin proyek 40 MPa, pemeriksaan geser rata-rata lolos, tetapi belum menilai tekanan tumpu atau kelelahan. Latihan: Berapa τ untuk gaya 2,0 kN pada pin yang sama? (kunci: 25,5 MPa.)</p>
<h4>Batas Cakupan</h4><p>Distribusi tegangan lokal, takik, tekuk, serta beban berulang tidak terselesaikan oleh hitungan rata-rata ini.</p>
<h4>Keterkaitan</h4><p>Pemilihan mode pemeriksaan membantu menentukan apakah analisis Buku 38 diperlukan sebelum desain disahkan.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Shigley, Mechanical Engineering Design.</p>
</details>
<details>
<summary><h3>C. Tegangan Izin Kerja Pengantar sebelum Masuk Kriteria Kegagalan Buku 38: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan data katalog secara kritis ketika memilih komponen standar untuk kebutuhan beban tertentu.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan satuan, kondisi pemasangan, ukuran nominal, serta jenis pembebanan sesuai.</li><li>Bedakan kapasitas kerja yang dinyatakan pabrikan dari kekuatan material mentah.</li><li>Periksa batas temperatur, lingkungan, umur layanan, dan ketentuan pemasangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitas katalog adalah nilai yang dinyatakan untuk produk dan kondisi tertentu. Nilai tersebut tidak boleh dianggap setara dengan tegangan luluh bahan tanpa keterangan pabrikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk beban aksial, σ = F/A; pemenuhan awal mensyaratkan tegangan hasil hitung tidak melebihi batas izin yang berlaku bagi komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Batang katalog dengan luas efektif 150 mm² menerima 12 kN. Tegangan hitungnya 12.000/150 = 80 MPa. Jika lembar data menyatakan kapasitas setara tegangan izin 95 MPa untuk kondisi tersebut, selisihnya 15 MPa dan pemilihan awal memenuhi syarat. Latihan: Dengan luas sama dan beban 15 kN, apakah masih di bawah 95 MPa? (kunci: 100 MPa, tidak.)</p>
<h4>Batas Cakupan</h4><p>Jangan mengubah rating katalog menjadi sifat bahan apabila basis pengujiannya tidak dijelaskan.</p>
<h4>Keterkaitan</h4><p>Ketidakpastian spesifikasi dapat memengaruhi faktor keamanan yang dipakai pada tahap desain berikutnya.</p>
<p><strong>Sumber:</strong> Data teknis pabrikan yang berlaku; ASTM E8/E8M untuk konteks pengujian tarik logam, bukan pengganti rating produk.</p>
</details>
<details>
<summary><h3>D. Tegangan Izin Kerja Pengantar sebelum Masuk Kriteria Kegagalan Buku 38: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kewajaran hasil analisis dengan pendekatan pembanding sederhana dan konsistensi satuan.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan gaya, luas penampang, serta tegangan yang diperoleh dari dua cara hitung.</li><li>Gunakan estimasi orde besaran untuk menangkap kesalahan konversi atau salah memasukkan diameter.</li><li>Catat asumsi tumpuan dan pembagian beban agar hasil dapat ditelusuri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah verifikasi independen terhadap hasil utama, misalnya memakai luas penampang nominal lalu membandingkan dengan perhitungan rinci.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang bulat pejal: A = πd²/4 dan σ = F/A. Jika F dinyatakan dalam newton dan A dalam mm², hasil σ langsung dalam MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Batang berdiameter 8 mm menahan 6 kN. Luasnya 50,27 mm² dan tegangan aksial 6.000/50,27 = 119,4 MPa. Estimasi dengan A ≈ 50 mm² memberi 120 MPa, selisih sekitar 0,5%, sehingga hasil konsisten. Latihan: Hitung tegangan untuk gaya 4 kN pada diameter sama. (kunci: 79,6 MPa.)</p>
<h4>Batas Cakupan</h4><p>Kecocokan dua hitungan tidak membuktikan asumsi model atau kondisi batas sudah benar.</p>
<h4>Keterkaitan</h4><p>Jika hasil mendekati atau melampaui tegangan izin, dokumentasikan kasus untuk analisis kriteria yang lebih lengkap.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>E. Tegangan Izin Kerja Pengantar sebelum Masuk Kriteria Kegagalan Buku 38: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mencegah keputusan lapangan yang keliru akibat pengukuran, satuan, atau penerapan nilai material yang tidak sesuai.</p>
<h4>Poin bahasan</h4><ul><li>Diameter aktual yang lebih kecil menaikkan tegangan dibandingkan ukuran nominal.</li><li>Salah mengubah N menjadi kN atau mm² menjadi m² dapat mengubah hasil berkali lipat.</li><li>Bekas las, korosi, dan lubang dapat mengurangi luas efektif atau menimbulkan konsentrasi tegangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi ketika data atau model hitung tidak mewakili komponen terpasang, termasuk penggunaan kekuatan bahan yang tidak cocok dengan kondisi produk.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk gaya tetap, σ berbanding terbalik dengan luas: σ = F/A. Pada batang bundar, A = πd²/4, sehingga pengurangan diameter berdampak kuadrat pada luas.</p>
<h4>Contoh &amp; latihan</h4><p>Diameter terukur turun dari 10 mm menjadi 9 mm pada batang yang memikul 10 kN. Luas baru 63,62 mm², maka σ = 157,2 MPa; memakai diameter nominal menghasilkan 127,3 MPa. Latihan: Berapa luas penampang untuk diameter 8 mm? (kunci: 50,27 mm².)</p>
<h4>Batas Cakupan</h4><p>Hitungan nominal tidak menggantikan inspeksi cacat, pemeriksaan sambungan, atau pengukuran kondisi aktual.</p>
<h4>Keterkaitan</h4><p>Catatan bengkel yang akurat memperbaiki masukan bagi evaluasi desain dan peninjauan keselamatan.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk prosedur uji tarik spesimen logam.</p>
</details>
<details>
<summary><h3>F. Tegangan Izin Kerja Pengantar sebelum Masuk Kriteria Kegagalan Buku 38: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merangkum bukti hitung dan batas penerapannya sebelum komponen dipilih, direvisi, atau diteruskan untuk evaluasi lanjut.</p>
<h4>Poin bahasan</h4><ul><li>Nyatakan beban, geometri, material, tegangan hasil, serta acuan batas secara terbuka.</li><li>Pilih ukuran lebih besar atau ubah konfigurasi bila pemeriksaan awal tidak memenuhi.</li><li>Tunda persetujuan jika data beban atau spesifikasi material belum memadai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain awal adalah rekomendasi berbasis pemeriksaan yang terdokumentasi, bukan sertifikasi bahwa seluruh mode kegagalan telah disingkirkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio pemanfaatan awal r = σ_kerja/σ_izin. Nilai r ≤ 1 memenuhi penyaringan tersebut, sedangkan r > 1 menuntut perubahan atau analisis lanjutan.</p>
<h4>Contoh &amp; latihan</h4><p>Plat A36 memiliki luas tarik 300 mm² dan menerima 30 kN. σ_kerja = 100 MPa. Dengan n = 2, σ_izin = 125 MPa, sehingga r = 100/125 = 0,80. Rekomendasi awal: dapat diteruskan, dengan verifikasi sambungan dan beban layanan. Latihan: Jika gaya naik menjadi 42 kN, hitung r. (kunci: σ = 140 MPa; r = 1,12.)</p>
<h4>Batas Cakupan</h4><p>Rasio di bawah satu tidak menilai tekuk, kelelahan, korosi, atau interaksi tegangan kompleks.</p>
<h4>Keterkaitan</h4><p>Untuk pemeriksaan kriteria kegagalan dan keputusan desain definitif, lanjutkan ke Buku 38.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design; Hibbeler, Mechanics of Materials.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan perilaku tegangan-regangan besi cor dan beton sebagai bahan yang umumnya menunjukkan respons rapuh, dengan perhatian pada perbedaan tarik dan tekan. Angka sifat material harus diambil dari spesifikasi atau hasil uji yang sesuai, bukan dianggap universal.</p>
<details>
<summary><h3>A. Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa apakah hasil hitungan sederhana selaras dengan bentuk respons bahan rapuh yang diperkirakan pada diagram tegangan-regangan. Perbandingan ini menekankan bahwa perilaku tarik besi cor kelabu dan beton tidak dapat disamakan dengan perilaku tekan masing-masing.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan nominal aksial dihitung dari beban dibagi luas awal penampang.</li><li>Besi cor kelabu umumnya patah pada regangan kecil tanpa daerah luluh yang jelas.</li><li>Beton memiliki respons tekan nonlinear; kuat tariknya jauh lebih rendah daripada kuat tekannya.</li><li>Nilai grafik bergantung pada mutu, kondisi, arah pembebanan, dan metode pengujian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tegangan nominal, σ = P/A₀, memakai beban P dan luas awal A₀. Regangan normal, ε = ΔL/L₀, menyatakan perubahan panjang relatif terhadap panjang ukur awal. Diagram bahan rapuh dapat berakhir pada patah tanpa plateau luluh yang tegas.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = P/A₀; ε = ΔL/L₀; pada bagian linear, σ = Eε. Gunakan hubungan linear hanya dalam rentang elastis yang layak.</p>
<h4>Contoh &amp; latihan</h4><p>Batang besi cor dengan A₀ = 500 mm² menerima P = 30 kN. Tegangan nominalnya 30.000/500 = 60 MPa. Jika E terukur 100 GPa dan respons masih linear, ε = 60/100.000 = 0,00060. Latihan: beton menerima tarik 12 kN pada luas 600 mm²; hitung σ (kunci: 20 MPa).</p>
<h4>Batas Cakupan</h4><p>Hitungan ini tidak menentukan kapasitas aman ataupun memprediksi retak kompleks. Jangan memakai modulus baja A36 untuk besi cor atau beton.</p>
<h4>Keterkaitan</h4><p>Gunakan pemeriksaan silang ini sebelum menafsirkan grafik di Subbab G; rujukan sifat material dan uji tersedia pada Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk uji tarik logam; Buku 05, Sifat Mekanis Material.</p>
</details>
<details>
<summary><h3>B. Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengurangi kesalahan ketika angka uji atau gambar diagram dipakai untuk pekerjaan fabrikasi, pengecoran, maupun pemeriksaan komponen. Fokusnya ialah kekeliruan membaca sumbu, memilih luas, dan menyamakan respons tarik dengan tekan.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan satuan beban dan luas serasi sebelum menghitung tegangan.</li><li>Bedakan kuat tekan beton dari kuat tarik belah atau tarik langsung.</li><li>Jangan menyimpulkan titik luluh besi cor dari kurva yang tidak memperlihatkannya.</li><li>Periksa apakah grafik menggunakan tegangan rekayasa atau tegangan sejati.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah penggunaan hasil atau model di luar kondisi pengujian yang mendasarinya, misalnya mengalihkan kuat tekan silinder beton ke kapasitas tarik elemen tanpa model yang sah.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk tegangan rekayasa, σₑ = P/A₀. Konversi 1 MPa = 1 N/mm²; kesalahan faktor 1.000 kerap timbul bila kN dan mm² dicampur tanpa konversi.</p>
<h4>Contoh &amp; latihan</h4><p>Gaya 18 kN pada luas 300 mm² memberi σₑ = 18.000/300 = 60 N/mm² = 60 MPa. Menulis 18/300 = 0,06 MPa keliru karena kN belum diubah menjadi N. Latihan: 24 kN pada 800 mm² menghasilkan berapa MPa? (kunci: 30 MPa).</p>
<h4>Batas Cakupan</h4><p>Contoh satuan tidak menetapkan tegangan izin. Retak, cacat cor, ukuran benda, dan kondisi tumpuan memengaruhi kesesuaian hasil uji.</p>
<h4>Keterkaitan</h4><p>Sebelum keputusan desain, verifikasi lembar data, orientasi pembebanan, dan metode pengujian sebagaimana dibahas pada Buku 05.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; ASTM E8/E8M; Buku 05, Sifat Mekanis Material.</p>
</details>
<details>
<summary><h3>C. Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun dasar keputusan awal untuk memilih pendekatan analisis berdasarkan jenis bahan serta arah gaya dominan. Diagram diperlakukan sebagai bukti perilaku, bukan sebagai satu-satunya dasar penentuan ukuran komponen.</p>
<h4>Poin bahasan</h4><ul><li>Besi cor dapat sesuai untuk bentuk kompleks, tetapi kerentanannya terhadap tarik dan cacat perlu diperhitungkan.</li><li>Beton lazim dimanfaatkan untuk tekan; pengaruh tulangan pada tarik harus dianalisis terpisah.</li><li>Kapasitas desain memerlukan data mutu terverifikasi dan faktor keselamatan yang berlaku.</li><li>Konsentrasi tegangan, sambungan, serta beban dinamis dapat mengubah risiko patah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Keputusan desain awal adalah pemilihan model dan data yang konsisten dengan bahan, bentuk, serta jenis beban, sebelum pemeriksaan rinci menurut standar dan ketentuan proyek.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang prismatik dengan beban aksial, σₙ = P/A₀. Jika pemeriksaan elastis berlaku, ε = σₙ/E; persamaan itu tidak menggantikan aturan desain bahan rapuh.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat besi cor berluas efektif 1.200 mm² memikul tarik 24 kN, sehingga σₙ = 24.000/1.200 = 20 MPa. Angka ini hanya tegangan kerja nominal; kelayakan belum dapat diputuskan tanpa mutu, cacat, geometri, dan kriteria desain. Latihan: bila P = 15 kN dan A₀ = 750 mm², tentukan σₙ (kunci: 20 MPa).</p>
<h4>Batas Cakupan</h4><p>Tidak disediakan nilai kekuatan universal untuk besi cor maupun beton. Keputusan akhir wajib memakai standar desain yang berlaku dan penelaahan profesional.</p>
<h4>Keterkaitan</h4><p>Pembedaan sifat bahan merujuk Buku 05; teori kegagalan dan rancangan komponen berada di Buku 38.</p>
<p><strong>Sumber:</strong> Gere dan Goodno, Mechanics of Materials; Shigley, Mechanical Engineering Design; Buku 05.</p>
</details>
<details>
<summary><h3>D. Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyeragamkan notasi agar pembaca dapat membandingkan kurva besi cor dan beton tanpa tertukar antara nilai tegangan, regangan, maupun modulus. Simbol harus disertai jenis pengujian dan kondisi bahan saat dicatat.</p>
<h4>Poin bahasan</h4><ul><li>σ menyatakan tegangan normal, sedangkan τ dipakai untuk tegangan geser.</li><li>ε adalah regangan normal tak berdimensi; dapat ditulis mm/mm atau persen.</li><li>E menyatakan modulus Young pada respons elastis yang didefinisikan.</li><li>Subskrip t dan c dapat menandai tarik dan tekan, asalkan dijelaskan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus elastisitas E ialah kemiringan bagian linear kurva σ terhadap ε, dengan satuan Pa atau MPa. Untuk bahan rapuh, nilai dan rentang linear yang dipakai harus sesuai metode uji dan arah pembebanan.</p>
<h4>Rumus &amp; prosedur</h4><p>E = Δσ/Δε pada daerah linear. Karena ε tidak berdimensi, satuan E sama dengan satuan σ; 1 GPa = 1.000 MPa.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tegangan naik dari 10 menjadi 30 MPa sementara regangan berubah dari 0,0001 menjadi 0,0003, E = (30−10)/(0,0003−0,0001) = 100.000 MPa = 100 GPa. Latihan: Δσ = 12 MPa dan Δε = 0,00012; cari E (kunci: 100 GPa).</p>
<h4>Batas Cakupan</h4><p>Notasi ε saja tidak menunjukkan tarik atau tekan; tetapkan konvensi tanda. Modulus beton dapat berupa modulus tangen, sekan, atau nilai lain yang ditetapkan metode.</p>
<h4>Keterkaitan</h4><p>Daftar sifat bahan dan cara pengujiannya ada di Buku 05; simbol tegangan umum digunakan kembali dalam bab-bab analisis mekanika.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Callister, Materials Science and Engineering; ASTM E8/E8M.</p>
</details>
<details>
<summary><h3>E. Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan persamaan yang cukup untuk membaca respons elastis awal tanpa memperluas pembahasan menjadi teori kegagalan. Pemakai harus mengenali batas pendekatan linear, khususnya pada beton yang dapat menunjukkan kurva tekan melengkung.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan Hooke satu dimensi mengaitkan tegangan normal dan regangan dalam daerah elastis linear.</li><li>Modulus harus berasal dari bahan dan kondisi yang cocok dengan komponen.</li><li>Regangan aksial sederhana mengasumsikan deformasi seragam pada panjang ukur.</li><li>Respons setelah retak atau patah tidak dijelaskan oleh persamaan linear tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah model hitung terbatas yang dipakai ketika asumsi material dan pembebanan mendekati kondisi aktual. Untuk tegangan aksial seragam, model mengabaikan variasi lokal di sekitar takik atau sambungan.</p>
<h4>Rumus &amp; prosedur</h4><p>σ = Eε; δ = PL/(AE) untuk batang prismatik, homogen, elastis linear, dengan P dan A seragam serta deformasi kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Batang uji sepanjang 200 mm, berluas 400 mm², menerima 16 kN. Dengan E hasil uji 80 GPa, δ = PL/(AE) = 16.000×200/(400×80.000) = 0,10 mm. Latihan: untuk L = 100 mm, P = 8 kN, A = 200 mm², E = 80 GPa, cari δ (kunci: 0,05 mm).</p>
<h4>Batas Cakupan</h4><p>Jangan meneruskan prediksi linear melewati retak, luluh lokal, atau patah. Rumus tidak mencakup susut beton, rangkak, maupun efek suhu.</p>
<h4>Keterkaitan</h4><p>Penjelasan sifat elastis dan prosedur mendapatkan data bahan dirujuk ke Buku 05, bukan diulang sebagai prosedur uji di sini.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials; Buku 05.</p>
</details>
<details>
<summary><h3>F. Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memberikan urutan perhitungan yang dapat diaudit ketika beban aksial diketahui dan respons elastis awal dianggap memadai. Langkahnya memisahkan konversi data, penentuan tegangan, serta estimasi regangan agar sumber salah hitung mudah ditemukan.</p>
<h4>Poin bahasan</h4><ul><li>Catat jenis bahan, arah gaya, satuan, dan luas penampang yang relevan.</li><li>Ubah seluruh besaran ke satu sistem satuan sebelum substitusi.</li><li>Hitung tegangan nominal, lalu bandingkan dengan rentang model yang dipilih.</li><li>Tafsirkan hasil sebagai estimasi, bukan sertifikasi kapasitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur hitung ialah urutan operasi yang menjaga keterlacakan masukan dan hasil, termasuk pencantuman sumber modulus serta asumsi elastisitas.</p>
<h4>Rumus &amp; prosedur</h4><p>σₙ = P/A₀, kemudian ε = σₙ/E dan ΔL = εL₀, jika respons linear dan deformasi aksial seragam.</p>
<h4>Contoh &amp; latihan</h4><p>Spesimen beton berpanjang ukur 150 mm dan luas 500 mm² diberi tekan 25 kN. Tegangan nominal = 25.000/500 = 50 MPa. Jika modulus sekan yang sah untuk kondisi itu 25 GPa, regangan perkiraan = 50/25.000 = 0,002, sehingga pemendekan = 0,002×150 = 0,30 mm. Latihan: σ = 40 MPa, E = 20 GPa, L = 100 mm; cari pemendekan (kunci: 0,20 mm).</p>
<h4>Batas Cakupan</h4><p>Modulus sekan harus ditentukan dengan definisi yang konsisten. Beton yang retak atau responsnya nonlinear memerlukan model lain; tanda tekan perlu dinyatakan.</p>
<h4>Keterkaitan</h4><p>Data material tidak boleh diasumsikan dari contoh; ambil nilai dari dokumen proyek atau acuan Buku 05.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials.</p>
</details>
<details>
<summary><h3>G. Diagram Tegangan Regangan Material Rapuh Besi Cor dan Beton Sekilas Perbandingan: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca grafik atau tabel material secara kritis, terutama ketika kurva bahan rapuh tidak memiliki titik luluh yang tajam. Perhatian diarahkan pada label sumbu, jenis spesimen, dan definisi modulus yang dilaporkan.</p>
<h4>Poin bahasan</h4><ul><li>Periksa apakah sumbu tegangan memakai MPa atau satuan lain dan regangan berupa pecahan atau persen.</li><li>Cari keterangan tarik, tekan, temperatur, laju pembebanan, serta ukuran spesimen.</li><li>Untuk kurva nonlinear, bedakan modulus tangen dari modulus sekan.</li><li>Tabel kuat tekan beton tidak otomatis memberikan kuat tariknya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Modulus sekan adalah kemiringan garis dari titik acuan kurva ke titik tertentu, sedangkan modulus tangen merupakan kemiringan lokal pada titik yang dipilih. Keduanya tidak selalu sama pada bahan nonlinear.</p>
<h4>Rumus &amp; prosedur</h4><p>Eₛ = σ/ε untuk garis sekan dari titik asal; Eₜ = dσ/dε pada titik kurva. Pastikan definisi pelaporan sebelum memakai angka.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kurva tekan beton, titik σ = 20 MPa berpasangan dengan ε = 0,001. Modulus sekan dari asal ialah 20/0,001 = 20.000 MPa = 20 GPa. Latihan: σ = 15 MPa pada ε = 0,00075; tentukan Eₛ (kunci: 20 GPa).</p>
<h4>Batas Cakupan</h4><p>Pembacaan grafik terbatas oleh skala, ketebalan garis, dan resolusi gambar; angka hasil digitalisasi merupakan taksiran. Jangan mengekstrapolasi melewati rentang data.</p>
<h4>Keterkaitan</h4><p>Untuk metode pengujian logam, lihat ASTM E8/E8M; sifat dan prosedur uji material dibahas lebih luas pada Buku 05.</p>
<p><strong>Sumber:</strong> ASTM E8/E8M, Standard Test Methods for Tension Testing of Metallic Materials; Callister, Materials Science and Engineering.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Batas Model Elastis Linear untuk Komponen yang Sudah Luluh Setempat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan kapan persamaan elastis linear tidak lagi menggambarkan seluruh keadaan komponen akibat luluh setempat, meskipun sebagian besar volumenya masih elastis. Pembahasan membedakan estimasi awal dari penilaian yang memerlukan analisis elastoplastik atau acuan desain khusus.</p>
<details>
<summary><h3>A. Batas Model Elastis Linear untuk Komponen yang Sudah Luluh Setempat: Notasi, Simbol, dan Satuannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyamakan notasi untuk mengenali wilayah yang mulai luluh dan besaran yang masih dapat dipakai dalam pemeriksaan awal. Nilai kekuatan luluh harus diambil dari spesifikasi material dan kondisi produk yang sesuai, bukan dianggap sebagai konstanta universal bagi suatu nama paduan.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan nominal aksial ditulis σnom = P/A; konsentrasinya dapat dinyatakan dengan Kt = σmaks,el/σnom.</li><li>Gunakan σy untuk kekuatan luluh, E untuk modulus Young, dan ε untuk regangan normal; satuan SI masing-masing Pa, Pa, dan tanpa dimensi.</li><li>Huruf Kt adalah faktor konsentrasi elastis, bukan faktor keamanan atau ukuran langsung luas zona luluh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Luluh setempat ialah kondisi ketika tegangan pada sebagian kecil wilayah mencapai kriteria luluh material, sementara wilayah lain belum tentu mengalami deformasi plastis. Model elastis linear tetap berguna untuk memperkirakan lokasi pemicu, tetapi tidak lagi memprediksi tegangan puncak lokal secara andal setelah redistribusi plastis berlangsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk batang tarik seragam, σnom = P/A dan εnom = δ/L. Prediksi elastis lokal awal ialah σmaks,el = Ktσnom; indikator awal luluh setempat terjadi bila Ktσnom ≥ σy. Semua tegangan harus memakai satuan konsisten.</p>
<h4>Contoh &amp; latihan</h4><p>Batang baja A36 berdiameter 20 mm menerima P = 50 kN. A = π(0,020 m)²/4 = 3,142 × 10⁻⁴ m², sehingga σnom = 50.000/A = 159,2 MPa. Bila Kt = 1,8, perkiraan elastis puncak 286,6 MPa, melampaui σy = 250 MPa; ini menandai pemicu potensial, bukan tegangan pascaluluh terverifikasi. Latihan: Jika σnom = 120 MPa dan Kt = 2,2, berapa σmaks,el? (kunci: 253,3 MPa).</p>
<h4>Batas Cakupan</h4><p>Kt berasal dari geometri dan kondisi pembebanan yang cocok; cacat, kontak, tegangan sisa, atau plastisitas dapat mengubah distribusi. Jangan menafsirkan nilai elastis puncak sebagai tegangan nyata setelah luluh.</p>
<h4>Keterkaitan</h4><p>Pembaca yang memerlukan definisi umum keuletan, kekuatan luluh, serta hasil uji tarik dirujuk ke Buku 05: Sifat Mekanis Material: Kuat, Liat, dan Tangguh (Material dan Metalurgi).</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; ASTM E8/E8M untuk konteks pengujian tarik. Angka baja A36: E = 200 GPa, ν = 0,30, σy = 250 MPa, σu = 400 MPa.</p>
</details>
<details>
<summary><h3>B. Batas Model Elastis Linear untuk Komponen yang Sudah Luluh Setempat: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan persamaan kerja yang masih sah untuk menaksir awal respons komponen dengan daerah luluh kecil, serta mengungkap asumsi yang membuat taksiran tersebut tidak layak sebagai prediksi penuh.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan σ = Eε berlaku pada respons elastis linear, bukan pada titik yang telah mengalami regangan plastis.</li><li>Konsentrasi tegangan elastis membantu menyaring lokasi kritis sebelum analisis lebih lanjut.</li><li>Keseimbangan gaya tetap berlaku, tetapi distribusi tegangan lokal dapat berubah ketika sebagian penampang luluh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kerja elastis adalah alat pemeriksaan awal untuk komponen yang dianggap homogen, isotropik, dan mengalami deformasi kecil. Ketika luluh terbatas muncul di sekitar takik atau perubahan penampang, tegangan elastis terhitung dapat mengindikasikan lokasi masalah, tetapi hubungan tegangan-regangan linear tidak dapat diterapkan pada material yang sudah plastis.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam daerah elastis, σ = Eε. Untuk batang aksial prategang termal yang tertahan penuh, σth = EαΔT, dengan tanda mengikuti konvensi tarik positif; persamaan ini mengandaikan seluruh respons tetap elastis. Pada komponen bertakik, Ktσnom hanya nilai puncak dari solusi elastis.</p>
<h4>Contoh &amp; latihan</h4><p>Pelat aluminium 6061-T6 dengan E = 69 GPa dan regangan elastis terukur ε = 0,002 memberi σ = 69 × 10⁹ × 0,002 = 138 MPa, masih di bawah σy = 276 MPa. Jika analisis elastis pada akar takik justru memberi 310 MPa, penerapan σ = Eε secara lokal memprediksi ε = 0,00449, tetapi hasil itu melampaui batas luluh dan tidak boleh dianggap regangan nyata. Latihan: Untuk ε elastis 0,001 pada bahan yang sama, hitung σ. (kunci: 69 MPa).</p>
<h4>Batas Cakupan</h4><p>Persamaan tersebut tidak memasukkan pengerasan regangan, urutan pembebanan, tegangan sisa, maupun pelepasan beban. Hindari menyimpulkan keselamatan hanya karena wilayah luluh diperkirakan kecil; evaluasi plastisitas yang relevan mungkin diperlukan.</p>
<h4>Keterkaitan</h4><p>Jika diperlukan nilai E atau σy, gunakan data material yang cocok dengan produk dan temper. Teori transformasi tegangan serta lingkaran Mohr berada di luar cakupan bab ini.</p>
<p><strong>Sumber:</strong> Beer dan Johnston, Mechanics of Materials; Gere dan Goodno, Mechanics of Materials. Nilai kerja Al 6061-T6: E = 69 GPa dan σy = 276 MPa.</p>
</details>
<details>
<summary><h3>C. Batas Model Elastis Linear untuk Komponen yang Sudah Luluh Setempat: Prosedur Hitung Langkah demi Langkah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyajikan urutan pemeriksaan yang dapat diulang untuk mengidentifikasi indikasi luluh setempat tanpa menyamakan hasil elastis dengan solusi elastoplastik.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan geometri, beban, tumpuan, bahan, dan lokasi perubahan bentuk yang berpotensi menaikkan tegangan.</li><li>Hitung respons nominal, lalu peroleh faktor konsentrasi yang sesuai dari analisis elastis atau sumber geometri tepercaya.</li><li>Bandingkan hasil dengan batas luluh dan tentukan kebutuhan pemeriksaan lanjutan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Prosedur saring adalah rangkaian hitung untuk menentukan apakah asumsi elastis linear masih memadai sebagai pendekatan awal. Hasilnya berupa keputusan untuk mempertahankan model, memperbaiki desain, atau beralih ke analisis yang mewakili plastisitas; prosedur ini bukan pengganti validasi komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) tentukan σnom = P/A; (2) hitung σmaks,el = Ktσnom; (3) bentuk rasio r = σmaks,el/σy; (4) jika r ≥ 1, tandai potensi luluh setempat dan hentikan penafsiran elastis lokal. Jika r < 1, periksa pula beban lain dan ketidakpastian.</p>
<h4>Contoh &amp; latihan</h4><p>Poros kuningan berdiameter 12 mm menerima beban aksial 12 kN pada bahu dengan Kt = 2,0. Luas = π(0,012)²/4 = 1,131 × 10⁻⁴ m²; σnom = 106,1 MPa dan σmaks,el = 212,2 MPa. Rasio terhadap kekuatan luluh 150 MPa yang dinyatakan pada sertifikat bahan adalah r = 1,41, sehingga perlu evaluasi lanjutan. Nilai E kuningan 105 GPa tidak mengubah perbandingan tersebut. Latihan: Jika beban turun menjadi 6 kN dengan geometri sama, hitung r. (kunci: 0,71).</p>
<h4>Batas Cakupan</h4><p>Kekuatan luluh kuningan bergantung komposisi dan kondisi pengerjaan; 150 MPa pada contoh hanya data sertifikat hipotetis. Jangan menggantinya dengan angka generik. Faktor konsentrasi juga berubah jika geometri atau pembebanan berubah.</p>
<h4>Keterkaitan</h4><p>Bila r mencapai atau melampaui satu, pertimbangkan model elastoplastik dengan hukum material yang terukur, atau revisi geometri dan beban. Pertimbangan energi regangan mendalam dan teori kegagalan tidak dibahas di sini.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, untuk faktor konsentrasi tegangan; Callister untuk konteks perilaku material. Gunakan data geometri dan sifat bahan yang terdokumentasi.</p>
</details>
<details>
<summary><h3>D. Batas Model Elastis Linear untuk Komponen yang Sudah Luluh Setempat: Pembacaan Tabel dan Grafik Standar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengarahkan pembaca mengekstrak faktor konsentrasi dari tabel atau grafik tanpa mengabaikan syarat geometri dan definisi besaran yang menyertainya.</p>
<h4>Poin bahasan</h4><ul><li>Pastikan rasio geometri, jenis takik, dan mode pembebanan cocok dengan komponen yang dihitung.</li><li>Baca Kt untuk tegangan elastis nominal yang didefinisikan sumber, bukan untuk tegangan lokal pascaluluh.</li><li>Catat rentang interpolasi, satuan, serta ketidakpastian pembacaan grafik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tabel dan grafik konsentrasi tegangan menyajikan hasil solusi elastis untuk bentuk ideal tertentu. Nilai yang dibaca merupakan pengali tegangan nominal menurut konvensi sumber; kecocokan bentuk dan definisi nominal menentukan apakah pengali itu dapat diterapkan pada pemeriksaan komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pelat dengan lubang bundar tarik, gunakan Kt = σmaks,el/σnom hanya jika σnom didefinisikan sesuai sumber yang dirujuk. Interpolasi linear antara titik (x₁,K₁) dan (x₂,K₂) ialah K(x) = K₁ + (K₂−K₁)(x−x₁)/(x₂−x₁).</p>
<h4>Contoh &amp; latihan</h4><p>Grafik hipotetis untuk pelat berlubang memberi Kt = 2,7 pada rasio lebar terhadap diameter w/d = 4, dan Kt = 2,5 saat w/d = 6. Pada w/d = 5, interpolasi menghasilkan Kt = 2,6. Jika σnom = 90 MPa, puncak elastis taksiran ialah 234 MPa. Untuk baja A36, angka itu sedikit di bawah σy = 250 MPa, tetapi toleransi geometri dapat mengubah kesimpulan. Latihan: Pada w/d = 5,5, tentukan Kt dan σmaks,el untuk σnom = 80 MPa. (kunci: Kt = 2,55; 204 MPa).</p>
<h4>Batas Cakupan</h4><p>Data grafik contoh bersifat ilustratif, bukan nilai desain terbitan. Nilai nyata harus dibaca dari sumber yang memuat geometri identik. Di dekat luluh, hasil grafik tidak memberi distribusi tegangan setelah redistribusi plastis.</p>
<h4>Keterkaitan</h4><p>Rujuk tabel faktor konsentrasi pada buku desain mekanikal atau solusi elastis yang terdokumentasi; jangan mencampur Kt dengan faktor konsentrasi kelelahan Kf.</p>
<p><strong>Sumber:</strong> Shigley, Mechanical Engineering Design, bagian konsentrasi tegangan. Pastikan edisi, gambar, definisi tegangan nominal, dan batas rasio geometri dicatat dalam lembar hitung.</p>
</details>
<details>
<summary><h3>E. Batas Model Elastis Linear untuk Komponen yang Sudah Luluh Setempat: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membatasi penggunaan faktor keamanan ketika hasil elastis menunjukkan tegangan lokal mencapai luluh, serta menyarankan jalur keputusan yang proporsional dengan risiko komponen.</p>
<h4>Poin bahasan</h4><ul><li>Faktor keamanan terhadap luluh harus memakai tegangan acuan dan kekuatan luluh yang terdefinisi konsisten.</li><li>Pemeriksaan elastis nominal tidak membuktikan bahwa tegangan lokal pascaluluh aman.</li><li>Keputusan akhir mempertimbangkan konsekuensi kegagalan, ketidakpastian, siklus beban, dan ketentuan desain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah perbandingan kapasitas rujukan terhadap tuntutan menurut kriteria yang ditetapkan. Untuk saringan elastis sederhana, kapasitas dapat berupa σy dan tuntutan berupa tegangan elastis terhitung; apabila tuntutan lokal melampaui luluh, rasio itu menandai kegagalan asumsi, bukan ukuran lengkap umur atau keselamatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Saringan elastis: n_el = σy/σmaks,el. Nilai n_el > 1 menunjukkan prediksi lokal berada di bawah luluh menurut model elastis, sedangkan n_el ≤ 1 memicu evaluasi lebih lanjut. Untuk tegangan nominal, σy/σnom hanya pemeriksaan nominal dan tidak menggantikan penilaian konsentrasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada komponen Al 6061-T6, analisis elastis memberi σmaks,el = 230 MPa. Dengan σy = 276 MPa, n_el = 276/230 = 1,20; saringan ini lolos terhadap luluh elastis lokal dengan asumsi data dan model tepat. Jika perubahan geometri menaikkan puncak menjadi 300 MPa, n_el = 0,92 dan model tidak dapat mengesahkan kondisi tersebut. Latihan: Untuk baja A36 dengan σmaks,el = 200 MPa, hitung n_el memakai σy = 250 MPa. (kunci: 1,25).</p>
<h4>Batas Cakupan</h4><p>Ambang faktor yang dapat diterima bergantung standar, konsekuensi, dan ketidakpastian; tidak ada satu angka universal. Jika indikasi luluh muncul, gunakan analisis elastoplastik tervalidasi atau ubah desain, lalu periksa beban berulang dan deformasi permanen sesuai kebutuhan.</p>
<h4>Keterkaitan</h4><p>Bab ini tidak menetapkan teori kegagalan multiaxial atau kriteria desain seluruh mesin. Persyaratan proyek, kode, dan penanggung jawab rekayasa tetap mengatur penerimaan komponen.</p>
<p><strong>Sumber:</strong> Hibbeler, Mechanics of Materials; Shigley, Mechanical Engineering Design. Gunakan σy sesuai sertifikat dan kondisi material, bukan angka tabel yang tidak mewakili komponen.</p>
</details>
</details>