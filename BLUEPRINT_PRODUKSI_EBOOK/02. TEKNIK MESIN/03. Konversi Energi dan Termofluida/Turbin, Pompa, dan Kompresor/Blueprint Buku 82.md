<h1>Blueprint Buku 82: Memilih dan Mengganti: Studi Kasus Seleksi dan Retrofit</h1>

<p><strong>Bidang:</strong> 02. Teknik Mesin | <strong>Cabang:</strong> Konversi Energi dan Termofluida | <strong>Rumpun:</strong> Turbin, Pompa, dan Kompresor</p>
<p><strong>Versi:</strong> v2 (Upgrade Substantif &amp; Verifikasi Perhitungan Python) | <strong>Tanggal:</strong> 2026-12-25</p>
<p><strong>Cakupan:</strong> 19 bab, 97 subbab. Fokus pada kerangka seleksi, analisis Life Cycle Cost (LCC), retrofit/trimming/VFD, re-rating dan anti-surge, evaluasi lembar data pemasok, empat studi kasus industri (BFP PLTU, kompresor gas pipa, LNG, dan air pendingin), serta komisioning dan audit energi.</p>
<p><strong>Pengecualian &amp; Batas Cakupan Buku:</strong> Analisis dasar kurva karakteristik pompa dan penentuan titik operasi/BEP dibahas pada Buku 78 sehingga tidak diturunkan ulang di sini. Buku ini tidak membahas manajemen pengadaan atau kontrak EPC secara menyeluruh, tidak mereproduksi pasal standar API/ASME penuh, serta menyerahkan desain sistem kelistrikan (sizing kabel, harmonik VFD, proteksi relai) ke Bidang 04 (Kelistrikan).</p>

<details>
<summary><h2>Peta Sumber Primer &amp; Daftar Pustaka</h2></summary>
<ul>
<li><strong>Karassik, I. J., Messina, J. P., Cooper, P., &amp; Heald, C. C. (2008).</strong> <em>Pump Handbook</em> (4th ed.). New York: McGraw-Hill. ISBN 978-0-07-146044-6 (eBook 978-0-07-159335-9). Digunakan untuk seleksi praktis pompa, trimming, wear ring, NPSH, FAT/SAT, dan metodologi Life Cycle Cost (LCC).</li>
<li><strong>Dixon, S. L., &amp; Hall, C. A. (2013).</strong> <em>Fluid Mechanics and Thermodynamics of Turbomachinery</em> (7th ed.). Butterworth-Heinemann / Elsevier. ISBN 978-0-12-415954-9. Digunakan untuk termodinamika turbomachinery, head politropik kompresor, batas surge/choke, rasio tekanan, dan kesebangunan kinerja.</li>
<li><strong>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018).</strong> <em>Materials Science and Engineering: An Introduction</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-32159-0. Digunakan sebagai jembatan ke rumpun Material dan Metalurgi (Bab 19D).</li>
<li><strong>Gülich, J. F. (2020).</strong> <em>Centrifugal Pumps</em> (4th ed.). Cham: Springer. ISBN 978-3-030-14787-7 (softcover 978-3-030-14790-7). Digunakan untuk kecepatan spesifik, desain hidrolik multi-tingkat, kavitasi, gaya aksial, dan efisiensi volumetrik.</li>
</ul>
</details>

<h2>Daftar Bab Buku 82</h2>

<details>
<summary><h2>Bab 1: Kerangka Kerja Seleksi dan Retrofit Turbomachinery</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan metodologi pemilihan awal dan evaluasi retrofit pompa, kompresor, serta turbin berdasarkan data kebutuhan proses tanpa mengulang penurunan teori titik operasi pompa.</p>
  <details>
  <summary><h3>A. Posisi Buku dalam Rumpun Turbin, Pompa, dan Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan hubungan antara analisis kurva pompa dan keputusan seleksi atau penggantian peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan antara analisis kurva pompa dan keputusan seleksi atau penggantian peralatan.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan analisis titik operasi dan BEP dari Buku 78 serta dasar fluida/termodinamika untuk menilai proyek seleksi, re-rating, dan retrofit.</p>
  <h4>Definisi &amp; notasi</h4><p>BEP = Best Efficiency Point; LCC = Life Cycle Cost; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan data kebutuhan proses (Q, H atau PR, sifat fluida), 2) rujuk kurva dasar pompa/kompresor dari Buku 78, 3) tentukan apakah kasus berupa seleksi baru, revamping, atau penggantian penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah proyek pembaruan pompa air umpan PLTU tidak menurunkan ulang kurva H–Q dari nol, melainkan memakai titik operasi Buku 78 untuk mengevaluasi opsi penggantian impeller vs penggantian unit. Latihan: sebutkan tiga perbedaan utama antara keputusan seleksi baru dan keputusan retrofit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen pengadaan penuh maupun standar API/ASME secara pasal demi pasal.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan metodologis seluruh studi kasus Bab 2–19.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu memilih merek mesin sebelum mengunci spesifikasi kebutuhan proses Q dan H.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan Kebutuhan Proses: Head, Flow, dan Pressure Ratio</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan kondisi operasi minimum, normal, dan maksimum menjadi rentang desain peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kondisi operasi minimum, normal, dan maksimum menjadi rentang desain peralatan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan margin operasi yang sehat agar peralatan tidak terlalu besar (oversizing) sehingga jatuh jauh di kiri BEP.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_norm, Q_min, Q_max; PR = P_2 / P_1 (absolut); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan data beban harian dan musiman, 2) tetapkan titik normal sebagai prioritas efisiensi tertinggi, 3) verifikasi rentang aman Q_min hingga Q_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan aliran normal 0,10 m^3/s dan puncak 0,12 m^3/s seharusnya memiliki BEP di dekat 0,10–0,11 m^3/s, bukan 0,16 m^3/s yang memboroskan daya listrik. Latihan: jelaskan risiko getaran dan resirkulasi bila pompa beroperasi kontinu jauh di bawah Q_min.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kehilangan gesekan jaringan pipa kompleks (lihat rumpun Mekanika Fluida).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data masukan untuk perhitungan kecepatan spesifik pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk faktor keamanan berlapis-lapis pada Q dan H hingga unit akhir berukuran jauh melebihi kebutuhan.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Keputusan: Retrofit vs Revamping vs Replacement</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan perbaikan komponen lokal, modifikasi kinerja kapasitas/head, dan penggantian seluruh unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perbaikan komponen lokal, modifikasi kinerja kapasitas/head, dan penggantian seluruh unit.</p>
  <h4>Poin bahasan</h4><p>Definisi retrofit (penggantian bagian seperti impeller, seal, atau penambahan VFD), revamping (perubahan konfigurasi/kapasitas proses), dan replacement (ganti casing dan penggerak).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔLCC = LCC_lama − LCC_baru; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) inspeksi kesehatan mekanis casing dan fondasi yang ada, 2) nilai apakah kapasitas proses baru masih masuk amplop hidrolik casing, 3) bandingkan biaya dan waktu henti tiap opsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika casing pompa berumur 8 tahun masih utuh tetapi efisiensi turun akibat segel bocor dan kebutuhan aliran berubah musiman, retrofit mechanical seal cartridge serta penambahan VFD jauh lebih ekonomis daripada mengganti seluruh pompa dan pondasi. Latihan: sebutkan kondisi teknis yang memaksa opsi penggantian penuh (replacement).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur hukum lelang maupun kontrak konstruksi EPC.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca menuju analisis ekonomi LCC (Bab 4–5).</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh unit pompa baru padahal masalah efisiensi hanya disebabkan impeller aus atau katup throttle berlebih.</p>
  </details>
  <details>
  <summary><h3>D. Keandalan Data Operasi Eksisting (Baseline)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan data historis tekanan, aliran, getaran, dan arus listrik benar sebelum menyusun kasus retrofit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan data historis tekanan, aliran, getaran, dan arus listrik benar sebelum menyusun kasus retrofit.</p>
  <h4>Poin bahasan</h4><p>Kewajiban memverifikasi umur sensor, kondisi fouling pipa, serta jam operasi tahunan riil.</p>
  <h4>Definisi &amp; notasi</h4><p>P_el = √3 · V · I · cos φ; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat minimal data operasi stabil selama satu minggu beban normal, 2) bandingkan dengan data uji pabrik (factory test), 3) pisahkan kerugian akibat pipa kotor dari kerugian pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan aliran yang dikira akibat impeler aus sering kali ternyata disebabkan katup hisap terbuka sebagian atau saringan (strainer) tersumbat. Latihan: sebutkan dua alasan mengapa data nameplate motor tidak boleh dipakai sebagai beban aktual.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci protokol kalibrasi sensor metrologi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjamin keakuratan baseline perhitungan LCC pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Merancang proyek retrofit mahal berdasarkan angka tagihan listrik tahunan global tanpa mengukur titik operasi aktual.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Batas Cakupan Teknis dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan batas kompetensi disiplin mekanikal versus kelistrikan dan kontrol proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas kompetensi disiplin mekanikal versus kelistrikan dan kontrol proses.</p>
  <h4>Poin bahasan</h4><p>Identifikasi kebutuhan koordinasi lintas bidang saat memilih penggerak kecepatan variabel (VFD), motor tegangan menengah, atau sistem proteksi anti-surge.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinasi disiplin: Mekanikal vs Kelistrikan (Bidang 04); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan lingkup mekanikal dan hidrolik mesin, 2) tandai antarmuka kelistrikan (sizing kabel, VFD, harmonik) untuk diteruskan ke insinyur listrik, 3) verifikasi syarat K3 area berbahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: retrofit pompa berdaya 110 kW menjadi penggerak VFD memerlukan tinjauan sistem isolasi lilitan motor dan harmonik jaringan oleh insinyur kelistrikan. Latihan: sebutkan dua batas teknis yang berada di luar kewenangan insinyur hidrolik pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan panel listrik, inverter, maupun proteksi arus lebih (milik Bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menutup kerangka kerja awal sebelum masuk ke kriteria hidrolik (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan VFD pada motor tua tanpa memeriksa kompatibilitas pendinginan motor pada putaran rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kriteria Pemilihan Berdasarkan Kecepatan Spesifik (Specific Speed)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan bilangan tak berdimensi atau metrik kecepatan spesifik untuk menyaring tipe pompa, kompresor, dan turbin yang paling efisien.</p>
  <details>
  <summary><h3>A. Definisi Kecepatan Spesifik Pompa (N_s)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan putaran poros, kapasitas aliran, dan head per tingkat ke geometri optimal impeler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan putaran poros, kapasitas aliran, dan head per tingkat ke geometri optimal impeler.</p>
  <h4>Poin bahasan</h4><p>Rumus N_s metrik (rpm, m^3/s, m), transisi bentuk radial, aliran campur (mixed-flow), hingga aksial seiring kenaikan N_s.</p>
  <h4>Definisi &amp; notasi</h4><p>N_s = N · √Q / H^(3/4) (dengan H lebih besar dari 0 dan Q tidak negatif); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan Q adalah aliran per mata hisap dan H adalah head per tingkat, 2) masukkan putaran N (rpm), 3) cocokkan nilai N_s ke peta tipe impeler optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa air umpan boiler (3.000 rpm, Q = 0,15 m^3/s, total H = 1.800 m) memberi N_s = 4,2 bila dianggap satu tingkat (tidak realistis!), tetapi dengan 10 tingkat (H = 180 m/tingkat) menjadi N_s = 23,6 (radial multi-tingkat yang ideal). Latihan: hitung N_s pompa air pendingin (980 rpm, Q = 2,5 m^3/s, H = 18 m) (kunci: 177,3 — tipe aliran campur/aksial).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan dimensi impeler rinci atau sudut sudu bilah.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat penyaring pertama untuk studi kasus pompa PLTU dan cooling tower (Bab 12 dan 15).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan head total seluruh tingkat pada pompa multi-stage ke dalam rumus N_s.</p>
  </details>
  <details>
  <summary><h3>B. Konversi Satuan N_s Metrik, Eropa, dan US Customary</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencegah kesalahan seleksi tipe pompa akibat perbedaan satuan buku ajar dan katalog vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan seleksi tipe pompa akibat perbedaan satuan buku ajar dan katalog vendor.</p>
  <h4>Poin bahasan</h4><p>Faktor konversi antara N_s metrik (rpm, m^3/s, m), N_q, dan N_s US (rpm, gpm, ft) agar perbandingan lintas katalog akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>N_s(US) ≈ 51,64 × N_s(m^3/s, m); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa satuan Q dan H di judul grafik atau katalog vendor, 2) konversi ke satu sistem baku sebelum membaca peta efisiensi, 3) catat label satuan pada tabel perbandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai N_s = 23,6 dalam satuan (rpm, m^3/s, m) setara dengan sekitar 1.219 dalam satuan US (rpm, gpm, ft) — kedua angka menunjuk impeler radial yang sama. Latihan: sebutkan bahaya membaca grafik US memakai nilai N_s metrik tanpa konversi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi kode historis pompa di luar metrik umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab 2A agar bebas salah baca lintas sumber.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka N_s katalog Eropa langsung dengan ambang batas dari buku pegangan Amerika Serikat.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan Spesifik Kompresor dan Rasio Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan batas pemilihan antara kompresor sentrifugal, aksial, dan perpindahan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas pemilihan antara kompresor sentrifugal, aksial, dan perpindahan positif.</p>
  <h4>Poin bahasan</h4><p>Penggunaan aliran tinggi vs rasio tekanan tinggi untuk memilih kompresor aksial (aliran sangat besar, PR rendah/tahap), sentrifugal (menengah), atau piston/ulir (aliran kecil, PR tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>ψ_head = Δh_s / u^2; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi laju massa ke aliran volume masuk aktual (ACFM atau m^3/h), 2) hitung rasio tekanan PR total, 3) petakan ke zona kompresor piston, ulir, sentrifugal, atau aksial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor pipa gas alam dengan aliran volume besar dan rasio tekanan sedang (1,3–1,8 per tingkat) paling cocok memakai kompresor sentrifugal yang kompak dan minim perawatan. Latihan: jelaskan mengapa kompresor piston kurang ekonomis untuk aliran gas sangat besar pada PR rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain geometri diffuser sudu kompresor sentrifugal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemilihan mesin pada studi kasus pipa gas dan LNG (Bab 13–14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aliran volume standar (SCFM) alih-alih aliran volume aktual isapan (ACFM) saat memilih ukuran impeller.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Pemilihan Turbin Uap, Gas, dan Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan head jatuh air atau ekspansi gas dengan konfigurasi turbin yang paling sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan head jatuh air atau ekspansi gas dengan konfigurasi turbin yang paling sesuai.</p>
  <h4>Poin bahasan</h4><p>Peta aplikasi turbin Pelton (head sangat tinggi), Francis (head menengah), Kaplan (head rendah, debit besar), serta turbin uap aksi vs reaksi.</p>
  <h4>Definisi &amp; notasi</h4><p>P = η · ρ · g · Q · H (hidrolik); rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) evaluasi energi spesifik tersedia per kilogram fluida, 2) nilai laju aliran dan variasi beban, 3) pilih tipe turbin dengan kurva efisiensi paling datar pada rentang operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Q = 0,8 m^3/s, H = 120 m, η = 0,88, dan ρ = 1.000 kg/m^3, daya turbin hidrolik P = 0,88 × 1.000 × 9,81 × 0,8 × 120 / 1.000 = 828,7 kW; untuk head tinggi dan debit musiman berubah drastis, turbin Pelton unggul dalam efisiensi beban parsial. Latihan: hitung daya turbin jika Q = 0,5 m^3/s, H = 90 m, dan η = 0,85 (kunci: 375,2 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain struktur sipil bendungan atau penstock baja.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta seleksi pompa dan kompresor (2A–2C).</p>
  <h4>Kesalahan umum</h4><p>Memilih turbin efisiensi puncak tertinggi tanpa memperhatikan penurunan tajam efisiensi pada beban parsial.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Berdasarkan Sifat Fluida dan Risiko Kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan tipe mesin terhadap viskositas tinggi, kandungan padatan (slurry), cairan korosif, atau kriogenik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan tipe mesin terhadap viskositas tinggi, kandungan padatan (slurry), cairan korosif, atau kriogenik.</p>
  <h4>Poin bahasan</h4><p>Alasan fluida kental dan slurry memindahkan pilihan ke pompa perpindahan positif atau pompa impeler terbuka; syarat NPSH_A terhadap NPSH_R.</p>
  <h4>Definisi &amp; notasi</h4><p>NPSH_A lebih besar dari NPSH_R + margin; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat viskositas, densitas, suhu operasi, dan tekanan uap fluida, 2) cek margin NPSH di titik Q_max, 3) sesuaikan material basah (wetted parts) terhadap risiko korosi/erosi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa LNG kriogenik (−162 °C), pemilihan jenis seal dan material tahan getas suhu rendah menjadi syarat mutlak di atas sekadar harga awal rendah. Latihan: jelaskan mengapa pompa sentrifugal mengalami penurunan tajam efisiensi saat memompa minyak berviskositas tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perincian paduan metalurgi tahan korosi asam kuat.</p>
  <h4>Keterkaitan</h4><p>Menutup kriteria pemilihan teknis sebelum beralih ke ekonomi biaya siklus hidup (Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Memakai kurva kinerja air bersih dari katalog langsung untuk cairan kental tanpa faktor koreksi viskositas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Konsep Dasar Life Cycle Cost (LCC) pada Turbomachinery</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan delapan komponen biaya siklus hidup (LCC) agar keputusan pemilihan tidak terjebak pada harga beli awal semurah mungkin.</p>
  <details>
  <summary><h3>A. Struktur Delapan Komponen Rumus LCC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjabarkan seluruh elemen biaya sejak pembelian hingga pembuangan akhir peralatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan seluruh elemen biaya sejak pembelian hingga pembuangan akhir peralatan.</p>
  <h4>Poin bahasan</h4><p>Persamaan LCC standar industri: biaya awal (C_ic), instalasi (C_in), energi (C_e), operasi (C_o), pemeliharaan (C_m), downtime (C_s), lingkungan (C_env), dan dekomisioning (C_d).</p>
  <h4>Definisi &amp; notasi</h4><p>LCC = C_ic + C_in + C_e + C_o + C_m + C_s + C_env + C_d; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan seluruh pos biaya selama umur proyek (lazimnya 10–20 tahun), 2) pisahkan biaya satu kali di tahun ke-0 dari biaya berulang tahunan, 3) jumlahkan dengan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pompa industri kontinu 6.000 jam/tahun selama 10 tahun, porsi energi C_e dapat mencapai 85%–90% dari total LCC, sedangkan harga beli C_ic sering kali di bawah 5%–10%. Latihan: sebutkan dua komponen LCC yang paling sering diabaikan dalam tender berbasis harga terendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail akuntansi pajak penyusutan aset korporasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus utama untuk perbandingan numerik pada Bab 4 dan studi kasus Bab 12–15.</p>
  <h4>Kesalahan umum</h4><p>Memilih pompa berharga beli lebih murah 30% padahal efisiensinya 10 poin persentase lebih rendah.</p>
  </details>
  <details>
  <summary><h3>B. Dominasi Biaya Energi (C_e) pada Operasi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung biaya listrik tahunan dari daya hidrolik, efisiensi pompa, jam operasi, dan tarif listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya listrik tahunan dari daya hidrolik, efisiensi pompa, jam operasi, dan tarif listrik.</p>
  <h4>Poin bahasan</h4><p>Hubungan langsung kenaikan efisiensi 1%–10% terhadap penghematan biaya tahunan pada mesin berjam operasi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>P_shaft = (ρ · g · Q · H) / (1.000 · η); C_e,tahun = P_shaft × jam × tarif; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya hidrolik fluida, 2) bagi dengan efisiensi pompa (dan motor bila menghitung listrik panel), 3) kalikan jam operasi tahunan dan tarif per kWh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Q = 0,10 m^3/s dan H = 80 m (P_hyd = 78,48 kW), pompa A (η = 72%) menyerap 109,00 kW ($65.400/tahun pada 6.000 jam dan $0,10/kWh), sedangkan pompa B (η = 82%) hanya 95,71 kW ($57.424/tahun) — menghemat $7.976/tahun! Latihan: hitung selisih biaya energi bila jam operasi hanya 1.000 jam/tahun (kunci: $1.329/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur tarif listrik beban puncak (TOU) kompleks.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa investasi efisiensi tinggi jauh lebih menguntungkan pada peralatan operasi kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan efisiensi titik BEP katalog padahal pompa sebenarnya beroperasi jauh di luar BEP.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Pemeliharaan (C_m) dan Waktu Henti (C_s)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai dampak finansial keandalan mesin dan kerugian produksi akibat kerusakan tak terduga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak finansial keandalan mesin dan kerugian produksi akibat kerusakan tak terduga.</p>
  <h4>Poin bahasan</h4><p>Pengeluaran suku cadang (mechanical seal, bantalan), tenaga teknisi, serta nilai produksi yang hilang selama mesin berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>C_s = jam_downtime × nilai_rugi_produksi/jam; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan catatan MTBF dan MTTR mesin sejenis, 2) hitung biaya perbaikan rata-rata per kejadian, 3) masukkan nilai kehilangan produksi bila tidak ada unit cadangan (standby).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kilang atau PLTU, satu hari downtime pompa utama dapat merugikan ratusan ribu dolar — jauh melampaui harga beli pompa baru itu sendiri. Latihan: sebutkan mengapa desain pompa cadangan (redundancy) memengaruhi besaran C_s dalam perhitungan LCC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pemodelan Monte Carlo keandalan jaringan pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi komponen energi (3B) dalam model LCC utuh.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan biaya pemeliharaan mesin berdesain tugas berat (heavy duty) dengan mesin tugas ringan.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Lingkungan (C_env) dan Dekomisioning (C_d)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperhitungkan kepatuhan emisi, kebisingan, pembuangan oli/fluida bekas, dan pembongkaran akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperhitungkan kepatuhan emisi, kebisingan, pembuangan oli/fluida bekas, dan pembongkaran akhir.</p>
  <h4>Poin bahasan</h4><p>Perbedaan biaya pengelolaan seal bocor pada fluida beracun (penggunaan pompa sealless/magnetic drive) dan biaya daur ulang logam akhir masa pakai.</p>
  <h4>Definisi &amp; notasi</h4><p>LCC_total = LCC_op + C_env + C_d; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi apakah fluida berbahaya atau mudah menguap (VOC), 2) estimasi biaya penanganan limbah atau pemantauan emisi, 3) masukkan biaya pembongkaran dan nilai sisa (salvage value) di akhir umur pakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cairan kimia beracun, pompa dengan mechanical seal ganda atau desain magnetic drive memiliki C_env lebih rendah karena meminimalkan risiko tumpahan dan denda lingkungan. Latihan: sebutkan alasan nilai sisa (salvage value) diperlakukan sebagai pengurang C_d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail audit dampak lingkungan AMDAL.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan seluruh delapan komponen LCC.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan biaya pembuangan akhir refrigeran atau minyak pelumas berbahaya dalam evaluasi umur panjang.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Langsung LCC Pompa A vs Pompa B</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengintegrasikan seluruh komponen ke dalam satu tabel keputusan kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan seluruh komponen ke dalam satu tabel keputusan kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Data kasus 10 tahun (6.000 jam/tahun, tarif $0,10/kWh): Pompa A (CAPEX $25.000, η = 72%, C_m = $2.000/thn) vs Pompa B (CAPEX $38.000, η = 82%, C_m = $1.500/thn).</p>
  <h4>Definisi &amp; notasi</h4><p>LCC_10thn = CAPEX + 10 × (C_e + C_m); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) susun dua kolom berdampingan untuk Pompa A dan B, 2) jumlahkan biaya awal dan operasional 10 tahun, 3) hitung selisih bersih dan waktu balik modal sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: total LCC tak terdiskonto 10 tahun Pompa A mencapai $699.000, sedangkan Pompa B hanya $627.244 — Pompa B menghemat $71.756 meskipun harga belinya $13.000 lebih mahal! Latihan: hitung selisih LCC jika pompa B hanya butuh $13.000 tambahan CAPEX tanpa penghematan biaya perawatan (kunci: hemat $66.756).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan nilai waktu uang (diskonto/NPV), yang akan dibahas tuntas pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan numerik langsung menuju analisis NPV dan sensitivitas Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua penawaran hanya dari baris harga pembelian di halaman pertama penawaran vendor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Analisis Kelayakan Ekonomi Pengantar untuk Seleksi dan Retrofit</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi perbandingan LCC sederhana dengan memperhitungkan nilai waktu uang melalui NPV, payback period, dan uji sensitivitas.</p>
  <details>
  <summary><h3>A. Simple Payback Period (SPP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung berapa tahun yang diperlukan agar penghematan energi menutup selisih biaya investasi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa tahun yang diperlukan agar penghematan energi menutup selisih biaya investasi awal.</p>
  <h4>Poin bahasan</h4><p>Rumus cepat penyaring awal proyek retrofit sebelum masuk ke analisis arus kas terdiskonto.</p>
  <h4>Definisi &amp; notasi</h4><p>SPP = ΔCAPEX / Penghematan_tahunan; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung tambahan modal awal (ΔCAPEX), 2) hitung penghematan energi dan perawatan per tahun, 3) bagi ΔCAPEX dengan penghematan tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada perbandingan Pompa B terhadap Pompa A (Bab 3E), ΔCAPEX = $13.000 dan penghematan tahunan total = $7.976 + $500 = $8.476/tahun, menghasilkan SPP = 1,53 tahun (sekitar 18 bulan). Latihan: berapa tahun SPP bila proyek hanya dijalankan 3.000 jam/tahun dengan ΔCAPEX tetap (kunci: 2,90 tahun, karena hemat energi menjadi $3.988 + hemat rawat $500 = $4.488/tahun)?</p>
  <h4>Batas Cakupan</h4><p>SPP tidak memperhitungkan arus kas setelah masa balik modal maupun nilai waktu uang.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan data Pompa A vs B dari Bab 3E ke metrik finansial standar.</p>
  <h4>Kesalahan umum</h4><p>Menolak proyek berumur 15 tahun yang memiliki payback 3 tahun padahal setelah itu menghasilkan penghematan 12 tahun bersih.</p>
  </details>
  <details>
  <summary><h3>B. Net Present Value (NPV) dan Faktor Anuitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur nilai bersih penghematan selama 10 tahun dalam nilai uang hari ini pada tingkat diskonto tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur nilai bersih penghematan selama 10 tahun dalam nilai uang hari ini pada tingkat diskonto tertentu.</p>
  <h4>Poin bahasan</h4><p>Penggunaan faktor nilai sekarang anuitas PVAF pada tingkat diskonto i = 8% dan umur n = 10 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>PVAF = [1 − (1 + i)^(-n)] / i; NPV = −ΔCAPEX + A · PVAF; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan tingkat diskonto (biaya modal perusahaan), 2) hitung PVAF untuk umur proyek, 3) kurangi ΔCAPEX dari nilai sekarang total penghematan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada i = 8% dan n = 10 tahun (PVAF = 6,710), penghematan $8.476/tahun memberi NPV = −$13.000 + ($8.475,61 × 6,7101) = +$43.872 (sangat layak!). Latihan: sebutkan arti keputusan apabila nilai NPV suatu opsi retrofit bernilai negatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan laporan arus kas pajak korporat penuh.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis SPP (4A) dengan prinsip nilai waktu uang.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan arus kas penghematan selama 20 tahun tanpa mendiskontokan nilai uang masa depan.</p>
  </details>
  <details>
  <summary><h3>C. Uji Sensitivitas Tarif Listrik dan Jam Operasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji ketahanan keputusan retrofit apabila asumsi harga energi atau jadwal pabrik berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketahanan keputusan retrofit apabila asumsi harga energi atau jadwal pabrik berubah.</p>
  <h4>Poin bahasan</h4><p>Pembuatan skenario pesimis, dasar, dan optimis terhadap tiga variabel utama: tarif kWh, jam operasi, dan biaya modal.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram spider atau tornado sensitivitas NPV; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) variasikan satu parameter sebesar ±20% saat parameter lain tetap, 2) hitung ulang NPV atau SPP, 3) kenali parameter yang paling mengubah keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek Pompa B tetap layak bahkan jika tarif listrik turun 20% (penghematan energi turun jadi $6.381/thn + $500 = $6.881/thn, sehingga NPV masih positif sekitar +$33.172). Latihan: sebutkan risiko terbesar bila pabrik beroperasi musiman bukan kontinu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi probabilistik stokastik harga minyak dunia.</p>
  <h4>Keterkaitan</h4><p>Melindungi keputusan investasi dari ketidakpastian masa depan.</p>
  <h4>Kesalahan umum</h4><p>Mengajukan proposal retrofit berbasis satu skenario tunggal yang terlalu optimis.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Biaya Kesempatan dan Anggaran Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun peringkat beberapa kandidat retrofit ketika anggaran modal tahunan perusahaan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peringkat beberapa kandidat retrofit ketika anggaran modal tahunan perusahaan terbatas.</p>
  <h4>Poin bahasan</h4><p>Penggunaan Profitability Index (rasio NPV terhadap modal) untuk memaksimalkan total penghematan per dolar investasi.</p>
  <h4>Definisi &amp; notasi</h4><p>PI = (NPV + CAPEX) / CAPEX; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) daftar seluruh peluang retrofit pompa/kompresor beserta NPV dan biaya modalnya, 2) hitung rasio penghematan per unit biaya modal, 3) prioritaskan proyek tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika anggaran hanya $40.000, melaksanakan tiga proyek pemangkasan impeller dan VFD ber-PI tinggi bisa menghemat lebih banyak kWh dibanding membelanjakan seluruh dana pada satu penggantian unit raksasa. Latihan: sebutkan kriteria non-finansial yang tetap dapat mengalahkan peringkat PI (mis. keselamatan kerja).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman integer optimasi portofolio modal korporat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan evaluasi satu mesin (4B) ke keputusan seluruh pabrik.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan proyek hanya berdasarkan besar penghematan kW absolut tanpa memperhitungkan biaya modalnya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kelayakan untuk Presentasi Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengemas data teknis hidrolik dan hitungan LCC/NPV menjadi argumen ringkas satu halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas data teknis hidrolik dan hitungan LCC/NPV menjadi argumen ringkas satu halaman.</p>
  <h4>Poin bahasan</h4><p>Pola komunikasi efektif: masalah efisiensi saat ini, opsi solusi, kebutuhan modal, payback, NPV, dan mitigasi risiko downtime.</p>
  <h4>Definisi &amp; notasi</h4><p>Format ringkasan 1 halaman: CAPEX, OpEx, SPP, NPV, Risiko; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) letakkan angka SPP dan NPV di paragraf pembuka, 2) lampirkan tabel perbandingan asumsi secara transparan, 3) tutup dengan jadwal eksekusi saat turnaround.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menonjolkan bahwa mengganti pompa boros selama jadwal perawatan rutin (scheduled shutdown) menghindari kehilangan produksi C_s sangat mempercepat persetujuan manajemen. Latihan: sebutkan dua pertanyaan kritis yang biasanya diajukan direktur keuangan terkait proyek retrofit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur persetujuan CAPEX internal perusahaan tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian ekonomi pengantar sebelum masuk ke teknik retrofit fisik (Bab 5–8).</p>
  <h4>Kesalahan umum</h4><p>Memenuhi proposal investasi dengan grafik kecepatan spesifik tanpa mencantumkan dampak finansialnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Retrofit Hidrolik: Pemangkasan dan Penggantian Impeller</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis cara paling cepat dan hemat biaya untuk menyesuaikan kapasitas dan head pompa eksisting melalui modifikasi impeller.</p>
  <details>
  <summary><h3>A. Hukum Afinitas pada Pemangkasan Diameter Impeller (Trimming)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung perubahan aliran, head, dan daya poros saat diameter luar impeller dibubut lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan aliran, head, dan daya poros saat diameter luar impeller dibubut lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Pemakaian hubungan proporsional D_2/D_1 untuk memangkas kelebihan head tanpa harus mengganti casing atau motor.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_2/Q_1 = D_2/D_1; H_2/H_1 = (D_2/D_1)^2; P_2/P_1 = (D_2/D_1)^3; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan head baru yang diinginkan dibanding head eksisting, 2) hitung rasio pemangkasan diameter yang diperlukan, 3) periksa batas maksimum trimming pabrikan (lazimnya 80%–85% diameter penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memangkas diameter impeller ke 90% (D_2/D_1 = 0,90) menurunkan aliran relatif menjadi 0,90, head menjadi 0,81 (turun 19%), dan daya poros menjadi 0,729 (hemat 27,1%). Latihan: sebutkan konsekuensi efisiensi bila impeller dipangkas terlalu ekstrem di bawah batas pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik bubut CNC maupun keseimbangan dinamis (balancing ISO 1940) secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan hukum afinitas pada studi kasus penghematan energi pompa (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hukum afinitas trimming berlaku akurat sempurna bahkan saat diameter dipotong hingga 60%.</p>
  </details>
  <details>
  <summary><h3>B. Batas Teknis Pemangkasan Impeller dan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami mengapa celah antara ujung impeller dan lidah volute membesar saat diameter dikecilkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa celah antara ujung impeller dan lidah volute membesar saat diameter dikecilkan.</p>
  <h4>Poin bahasan</h4><p>Fenomena kenaikan kerugian resirkulasi internal, penurunan efisiensi pompa 1–4 poin, serta perlunya koreksi kurva empiris.</p>
  <h4>Definisi &amp; notasi</h4><p>Δη_trim akibat kenaikan celah volute; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konsultasikan kurva trim resmi pabrikan, 2) perhatikan penurunan efisiensi dan pergeseran BEP, 3) pastikan motor tetap berada di luar zona beban berlebih saat katup dibuka penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan head berlebih tinggi yang sebelumnya dicekik katup kontrol tetap jauh lebih hemat setelah trimming meskipun efisiensi hidrolik pompa turun sedikit 2 poin, karena daya hilang di katup lenyap seluruhnya. Latihan: jelaskan mengapa impeller jenis aliran aksial tidak cocok di-trim seperti impeller radial.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan CFD kerugian celah ujung sudu (tip clearance).</p>
  <h4>Keterkaitan</h4><p>Memberi peringatan batas realistis atas perhitungan ideal subbab 5A.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pemangkasan impeller pompa tanpa menghitung ulang kurva sistem dengan katup terbuka penuh.</p>
  </details>
  <details>
  <summary><h3>C. Penggantian Impeller ke Desain Geometri Baru (Rerating Impeller)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kapan lebih baik membeli impeller baru berprofil berbeda daripada membubut impeller lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan lebih baik membeli impeller baru berprofil berbeda daripada membubut impeller lama.</p>
  <h4>Poin bahasan</h4><p>Opsi impeller aliran rendah (low-flow impeller), perbaikan sudut masuk untuk menekan NPSH_R, atau peningkatan material tahan erosi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan biaya impeller baru vs penggantian pompa utuh; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek ketersediaan ruang di dalam casing lama, 2) bandingkan biaya impeller baru + seal terhadap penggantian total unit, 3) verifikasi kecocokan poros dan bantalan terhadap gaya aksial baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah pabrik menurunkan kapasitas produksinya sebesar 30% permanen, memasang impeller baru berkapasitas kecil di dalam casing lama mengembalikan titik kerja mendekati BEP tanpa membongkar pondasi pipa. Latihan: sebutkan syarat kekuatan poros saat memasang impeller berdiameter lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sudut sudu 3D baru pada perangkat lunak CAD.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan trimming (5A) dengan revamping casing penuh (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memasang impeller baru berdaya lebih tinggi tanpa memeriksa kemampuan torsi poros dan kapasitas arus motor.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Gaya Aksial, Radial, dan Kebutuhan NPSH Pasca-Retrofit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa dampak perubahan geometri impeller terhadap umur bantalan dan risiko kavitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa dampak perubahan geometri impeller terhadap umur bantalan dan risiko kavitasi.</p>
  <h4>Poin bahasan</h4><p>Pergeseran distribusi tekanan di depan dan belakang shroud impeller serta pergeseran kurva NPSH_R saat aliran meningkat.</p>
  <h4>Definisi &amp; notasi</h4><p>F_aksial dan NPSH_R = f(Q, D); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa kurva NPSH_R untuk impeller baru pada titik Q_max, 2) verifikasi kapasitas beban bantalan dorong (thrust bearing), 3) pastikan lubang penyeimbang (balance holes) tidak tersumbat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong diameter impeller terkadang dapat sedikit menaikkan NPSH_R pada titik aliran tertentu sehingga margin NPSH wajib dicek ulang sebelum pompa dioperasikan kembali. Latihan: jelaskan fungsi cincin aus (wear ring) dan lubang penyeimbang pada impeler tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis elemen hingga (FEA) tegangan poros.</p>
  <h4>Keterkaitan</h4><p>Menjamin keselamatan mekanis setelah modifikasi hidrolik (5A–5C).</p>
  <h4>Kesalahan umum</h4><p>Mengubah ukuran impeller berulang kali tanpa memeriksa kenaikan beban bantalan dorong.</p>
  </details>
  <details>
  <summary><h3>E. Studi Mini: Mengganti Throttling Katup dengan Trimming Impeller</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan secara langsung konsumsi daya tahunan pompa tercekik katup vs pompa hasil trimming.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara langsung konsumsi daya tahunan pompa tercekik katup vs pompa hasil trimming.</p>
  <h4>Poin bahasan</h4><p>Contoh sistem dengan beban head tetap berlebih 19%: membandingkan rugi gesek katup kontrol terhadap penghematan daya 27,1% dari trimming 90%.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP_hemat = P_awal × (1 − 0,88^3); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur beda tekanan melintasi katup kontrol (ΔP_valve), 2) pastikan kebutuhan margin kendali minimum katup, 3) hitung penghematan kW bila kelebihan head dibuang lewat trimming.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pompa 100 kW yang membuang kelebihan head sekitar 22,6% di katup kontrol, trimming impeller ke 88% menghasilkan rasio head 0,88^2 = 0,774 dan menurunkan daya menjadi sekitar 68,1 kW (hemat 31,9 kW atau 191.100 kWh/tahun pada 6.000 jam). Latihan: sebutkan satu alasan mengapa pabrik dengan aliran sangat fluktuatif lebih memilih VFD daripada trimming permanen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika stabilitas kendali PID katup kontrol.</p>
  <h4>Keterkaitan</h4><p>Menutup bab retrofit impeller dan mengantar ke re-rating &amp; anti-surge (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Melakukan trimming permanen pada pompa yang sesekali masih harus memenuhi puncak head darurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Re-rating dan Modifikasi Anti-Surge Kompresor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas evaluasi re-rating kompresor sentrifugal, pergeseran batas surge dan choke, serta modifikasi sistem kendali anti-surge pada perubahan komposisi gas atau tekanan operasi.</p>
  <details>
  <summary><h3>A. Pemicu Re-rating: Perubahan Berat Molekul dan Kondisi Gas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi kapan perubahan komposisi gas atau tekanan hisap menuntut re-rating bundel rotor kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan perubahan komposisi gas atau tekanan hisap menuntut re-rating bundel rotor kompresor.</p>
  <h4>Poin bahasan</h4><p>Dampak penurunan berat molekul gas (MW) terhadap kepala politropik dan rasio tekanan aktual kompresor.</p>
  <h4>Definisi &amp; notasi</h4><p>H_p = (Z·R·T_1 / MW) · (n_p / (n_p−1)) · [(P_2/P_1)^((n_p−1)/n_p) − 1]; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan komposisi gas desain awal dan gas aktual (MW, k, Z), 2) hitung ulang rasio tekanan yang dapat dicapai pada head politropik sama, 3) putuskan apakah cukup menaikkan putaran atau harus mengganti impeller.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada T_1, Z, n_p = 1,4 dan H_p konstan (rasio tekanan awal PR = 1,50 pada MW = 22 kg/kmol), penurunan berat molekul gas menjadi 18 kg/kmol menurunkan rasio tekanan tercapai menjadi PR_baru = [1 + (1,50^0,2857 − 1)×(18/22)]^3,5 = 1,40 sehingga kompresor gagal mencapai tekanan keluar tanpa kenaikan putaran. Latihan: jelaskan mengapa gas yang lebih ringan membutuhkan head politropik lebih tinggi untuk rasio tekanan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan termodinamika fluida nyata multi-komponen (pengembangan perangkat lunak simulasi proses).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti evaluasi kapasitas dasar dari Bab 1 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengubah set-point tekanan kompresor tanpa memeriksa ulang pengaruh berat molekul dan temperatur hisap aktual.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Batas Surge dan Choke pada Kondisi Baru</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan kembali jarak aman (surge margin) dan batas stonewall setelah terjadi perubahan operasi atau modifikasi impeller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan kembali jarak aman (surge margin) dan batas stonewall setelah terjadi perubahan operasi atau modifikasi impeller.</p>
  <h4>Poin bahasan</h4><p>Hubungan kecepatan suara dalam gas terhadap titik choke serta pergeseran garis surge pada variasi putaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Surge margin = (Q_op − Q_surge) / Q_op × 100%; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot titik operasi minimum aliran pada peta kinerja kompresor baru, 2) hitung margin surge minimum pada putaran operasi terendah, 3) verifikasi batas aliran maksimum agar tidak masuk zona choke.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: operasi beban rendah yang menghasilkan aliran 11.200 m^3/h dengan garis surge pada 10.500 m^3/h hanya menyisakan margin 6,25%, di bawah praktik aman umum 10%. Latihan: hitung margin surge jika titik operasi dinaikkan menjadi 12.000 m^3/h (kunci: 12,5%).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain bilah diffuser berlubang atau geometri volute 3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengaturan katup daur ulang anti-surge pada subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan garis surge tetap konstan ketika kecepatan putar atau temperatur masuk berubah drastis.</p>
  </details>
  <details>
  <summary><h3>C. Retrofit Sistem Kendali dan Katup Anti-Surge</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan kebutuhan penggantian ukuran katup recycle, aktuator, dan logika pelindung ketika terjadi re-rating kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan penggantian ukuran katup recycle, aktuator, dan logika pelindung ketika terjadi re-rating kompresor.</p>
  <h4>Poin bahasan</h4><p>Waktu respon bukaan katup, kapasitas CV katup recycle, serta peletakan cooler daur ulang untuk mencegah panas berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>C_v = kapasitas alir katup; waktu bukaan penuh (stroke time) tipikal 1–2 detik; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung laju aliran daur ulang minimum saat trip beban, 2) cek apakah katup eksisting mampu melewati aliran tersebut pada ΔP minimum, 3) pastikan pendingin recycle membuang panas kompresi agar gas hisap tidak memanas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup anti-surge lama yang memiliki stroke time 5 detik gagal mencegah gelombang surge saat kehilangan beban mendadak sehingga harus di-retrofit dengan booster pneumatik cepat. Latihan: sebutkan dampak membiarkan katup anti-surge terus terbuka sebagian pada efisiensi tahunan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman kode PLC atau DCS secara rinci (lihat ranah otomasi/kelistrikan).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas aerodinamika (6B) dengan keselamatan operasional unit kompresor (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai katup kontrol proses biasa yang lambat sebagai pengganti katup proteksi anti-surge.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Kecepatan Putar dan Kecocokan Motor/Turbin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa kelayakan menaikkan atau menurunkan RPM kompresor terhadap daya penggerak dan frekuensi kritis rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan menaikkan atau menurunkan RPM kompresor terhadap daya penggerak dan frekuensi kritis rotor.</p>
  <h4>Poin bahasan</h4><p>Kaitan hukum kesebangunan kompresor dengan torsi poros dan rentang putaran kritis lateral/torsional.</p>
  <h4>Definisi &amp; notasi</h4><p>P ∝ N^3; margin frekuensi kritis minimal tipikal 15–20%; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung daya baru akibat kenaikan RPM menggunakan perbandingan kubik, 2) pastikan daya motor atau turbin masih memiliki cadangan, 3) periksa diagram Campbell bersama pabrikan untuk menghindari resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan putaran kompresor 5% dari 10.000 rpm ke 10.500 rpm menaikkan kebutuhan daya sekitar 15,8%, sehingga kapasitas motor dan gearbox wajib diverifikasi ulang. Latihan: hitung kenaikan persentase daya bila putaran dinaikkan 8% (kunci: 26,0%).</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis rotordinamika elemen hingga lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data kebutuhan penggerak untuk review vendor (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menaikkan putaran melewati batas desain hanya berdasarkan cadangan arus sesaat motor.</p>
  </details>
  <details>
  <summary><h3>E. Kompromi Aerodinamika: Restaging vs Ganti Rotor Penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai apakah cukup mengganti beberapa tingkat (stage) impeller atau harus melakukan penggantian seluruh rotor dan diafragma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah cukup mengganti beberapa tingkat (stage) impeller atau harus melakukan penggantian seluruh rotor dan diafragma.</p>
  <h4>Poin bahasan</h4><p>Perbandingan biaya manufaktur, waktu henti (turnaround), dan potensi efisiensi antara restaging sebagian dan bundel rotor baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Δη_p = peningkatan efisiensi politropik; waktu henti = hari outage; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) inventarisasi komponen casing yang masih baik, 2) minta kurva kinerja untuk opsi restaging parsial dan opsi rotor penuh, 3) bandingkan NPV penghematan daya terhadap selisih biaya dan jadwal pengiriman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kompresor lima tingkat yang hanya kehilangan head akibat dua tingkat pertama aus, penggantian bundel parsial memangkas biaya 40% dibanding unit baru dengan waktu tunggu 4 bulan lebih cepat. Latihan: sebutkan dua kendala ruang fisik yang menghambat restaging di dalam casing lama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur pengelasan impeller maupun pengujian balancing laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menutup opsi modifikasi kompresor sebelum membandingkan revamping vs replacement secara umum (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Memilih restaging parsial murah padahal efisiensi politropik jatuh 6 poin dan memicu kenaikan biaya listrik bertahun-tahun.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Sistem Pelumas dan Dry Gas Seal Pasca Re-rating</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan kenaikan tekanan buang dan kecepatan keliling tidak melampaui batas operasi segel gas kering serta bantalan jurnal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kenaikan tekanan buang dan kecepatan keliling tidak melampaui batas operasi segel gas kering serta bantalan jurnal.</p>
  <h4>Poin bahasan</h4><p>Evaluasi laju aliran gas segel (buffer gas), sistem filtrasi, serta kapasitas pembuangan panas pada tangki minyak pelumas.</p>
  <h4>Definisi &amp; notasi</h4><p>P_seal dan v_tip = π · D · N / 60; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa tekanan diferensial maksimum yang diizinkan dry gas seal, 2) verifikasi kapasitas aliran pendingin oli pada beban bantalan baru, 3) konfirmasi kebutuhan gas nitrogen purge saat shutdown.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada diameter segel D = 0,15 m dan putaran naik menjadi N = 10.500 rpm, kecepatan keliling mencapai v_tip = π × 0,15 × 10.500 / 60 = 82,5 m/s; selain itu kenaikan tekanan buang dari 45 bar ke 55 bar menuntut penyesuaian regulator tekanan primer dry gas seal agar kebocoran sekunder tetap aman. Latihan: sebutkan risiko kegagalan dry gas seal jika gas buang kotor masuk tanpa filtrasi memadai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimiawi formulasi oli pelumas sintetik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prasyarat keselamatan mekanis sebelum pembahasan revamping vs replacement (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Berfokus hanya pada kurva performa gas sambil melupakan batas tekanan dan temperatur segel poros.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Revamping vs Replacement: Matriks Keputusan Teknis-Ekonomis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun kerangka perbandingan terstruktur antara meremajakan unit lama (revamping) dan memasang mesin baru penuh (replacement) dengan mempertimbangkan risiko waktu henti serta umur sisa aset.</p>
  <details>
  <summary><h3>A. Kriteria Kelayakan Struktural dan Umur Sisa Aset</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai apakah casing, pondasi beton, dan pipa induk masih layak dipertahankan untuk satu siklus operasi berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah casing, pondasi beton, dan pipa induk masih layak dipertahankan untuk satu siklus operasi berikutnya.</p>
  <h4>Poin bahasan</h4><p>Evaluasi korosi erosi, riwayat retak las, ketersediaan suku cadang asli (OEM), dan batas tekanan kerja izin (MAWP).</p>
  <h4>Definisi &amp; notasi</h4><p>Umur sisa = t_desain − t_pakai (diperbarui dengan laju penipisan ultrasonik); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tinjau laporan inspeksi NDT dinding casing dan baut fondasi, 2) konfirmasi ketersediaan suku cadang selama 10 tahun ke depan, 3) tetapkan status layak revamp atau wajib replacement.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa proses berumur 28 tahun yang telah mengalami penipisan dinding casing hingga mendekati batas minimum korosi tidak lagi ekonomis untuk di-revamp karena berisiko bocor. Latihan: sebutkan tiga bukti fisik yang langsung menggugurkan opsi revamping.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode metalografi destruktif maupun standar uji tekan hidrostatik penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi saringan awal sebelum menghitung biaya modal dan LCC (Bab 4–5 dan 7B).</p>
  <h4>Kesalahan umum</h4><p>Menghitung penghematan energi revamping pada casing tua yang sudah berstatus usang (obsolete) tanpa suku cadang.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Tersembunyi Penggantian Penuh: Pipa, Pondasi, dan Alignment</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memasukkan seluruh biaya sipil, modifikasi pipa, dan waktu henti yang sering terlupakan saat menawar mesin baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan seluruh biaya sipil, modifikasi pipa, dan waktu henti yang sering terlupakan saat menawar mesin baru.</p>
  <h4>Poin bahasan</h4><p>Struktur biaya total proyek terpasang (TIC — Total Installed Cost) dibanding harga beli unit kosong (equipment price).</p>
  <h4>Definisi &amp; notasi</h4><p>TIC = C_unit + C_pipa + C_sipil + C_listrik + C_downtime; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa kesesuaian dimensi jarak flensa (face-to-face) antara unit lama dan baru, 2) estimasi biaya bongkar-pasang pondasi dan grout, 3) tambahkan nilai kehilangan produksi selama mesin mati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa pengganti baru seharga $35.000 terlihat menarik, tetapi modifikasi pipa baja tahan karat dan pengecoran ulang pondasi menambah $40.000 sehingga TIC melonjak menjadi $75.000. Latihan: mengapa pompa konfigurasi drop-in replacement bernilai tinggi meski harga unitnya lebih mahal 15%?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan akuntansi depresiasi pajak.</p>
  <h4>Keterkaitan</h4><p>Memperkaya perhitungan LCC dari Bab 4 menjadi penilaian proyek menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga katalog pompa baru secara langsung terhadap biaya suku cadang revamping tanpa biaya instalasi.</p>
  </details>
  <details>
  <summary><h3>C. Analisis Risiko Jadwal Pengiriman dan Waktu Henti (Outage)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai keselarasan waktu tunggu manufaktur mesin terhadap jendela pemeliharaan tahunan pabrik (turnaround).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keselarasan waktu tunggu manufaktur mesin terhadap jendela pemeliharaan tahunan pabrik (turnaround).</p>
  <h4>Poin bahasan</h4><p>Trade-off antara waktu tunggu panjang unit baru (lead time 24–48 minggu) versus kecepatan pengerjaan retrofit lokal (6–12 minggu).</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko biaya = peluang keterlambatan × kerugian produksi per hari; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) dapatkan konfirmasi lead time realistis dari pemasok, 2) cocokkan dengan jadwal shutdown pabrik yang sudah dikunci, 3) siapkan skema kontinjensi jika pengiriman molor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kehilangan produksi kilang $20.000 per hari membuat keterlambatan pengiriman unit baru selama 10 hari langsung menghapus keuntungan efisiensi listrik selama dua tahun penuh. Latihan: sebutkan strategi mitigasi agar proyek penggantian tidak memperpanjang durasi turnaround.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode jalur kritis (CPM) manajemen proyek secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data pemasok (Bab 8) dengan realitas eksekusi lapangan (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menyusun jadwal instalasi pompa baru tanpa menyisakan buffer waktu pengiriman dan uji coba di pabrik vendor.</p>
  </details>
  <details>
  <summary><h3>D. Pembobotan Multi-Kriteria untuk Keputusan Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah pertimbangan teknis, ekonomi, keselamatan, dan keandalan menjadi skor keputusan yang transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah pertimbangan teknis, ekonomi, keselamatan, dan keandalan menjadi skor keputusan yang transparan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan matriks keputusan berbobot (weighted scoring matrix) untuk membandingkan opsi tanpa perbaikan, revamp, dan replacement.</p>
  <h4>Definisi &amp; notasi</h4><p>Skor = Σ (bobot_i × nilai_i) dengan Σ bobot_i = 100%; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) sepakati bobot tiap kriteria bersama tim operasi, pemeliharaan, dan keuangan, 2) beri nilai 1–5 berdasarkan data terukur, 3) uji apakah perubahan bobot 10% mengubah peringkat pemenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan bobot LCC 35%, keandalan 25%, jadwal 20%, keselamatan 15%, dan perawatan 5%, opsi revamp memperoleh skor 0,35(4) + 0,25(4) + 0,20(5) + 0,15(4) + 0,05(4) = 4,20 vs replacement 0,35(3) + 0,25(4) + 0,20(3) + 0,15(4) + 0,05(5) = 3,50. Latihan: susun ulang peringkat jika kriteria keandalan dinaikkan menjadi 45% akibat riwayat kegagalan berulang.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori utilitas multi-atribut statistik lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi template pengambilan keputusan untuk seluruh studi kasus Bab 9–12.</p>
  <h4>Kesalahan umum</h4><p>Mengisi bobot matriks secara subjektif hanya untuk membenarkan merek mesin yang sudah disukai sebelumnya.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Standardisasi Suku Cadang di Dalam Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mempertimbangkan penghematan inventaris gudang bila unit pengganti disamakan dengan populasi mesin yang sudah ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertimbangkan penghematan inventaris gudang bila unit pengganti disamakan dengan populasi mesin yang sudah ada.</p>
  <h4>Poin bahasan</h4><p>Konsep interoperabilitas bantalan, mechanical seal, dan kopling dalam satu keluarga pompa di pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan stok penyangga (spare parts pooling); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan merek dan ukuran segel mekanis dari pompa sejenis di area pabrik, 2) hitung penghematan modal kerja bila tidak perlu menambah kode suku cadang baru, 3) nilai juga risiko ketergantungan pada satu vendor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyeragamkan mechanical seal ukuran cartridge pada 8 pompa pendingin memangkas biaya simpan suku cadang gudang sekitar 30% dan mempercepat pelatihan teknisi lapangan. Latihan: sebutkan satu risiko utama jika seluruh mesin kritis pabrik bergantung pada satu pemasok tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen logistik pergudangan ERP.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis biaya kepemilikan total (TCO) pada studi kasus pabrik.</p>
  <h4>Kesalahan umum</h4><p>Membeli unit termurah dari vendor asing yang belum memiliki jaringan suku cadang dan layanan purna jual lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Membaca dan Meninjau Vendor Data Sheet secara Kritis</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca memverifikasi klaim performa, toleransi uji, dan kelengkapan batas operasi yang tertulis pada lembar data pemasok sebelum menerbitkan pesanan pembelian.</p>
  <details>
  <summary><h3>A. Verifikasi Titik Jaminan (Guaranteed Point) dan Toleransi Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan titik garansi kinerja sesuai beban normal aktual serta memahami toleransi uji yang diizinkan vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan titik garansi kinerja sesuai beban normal aktual serta memahami toleransi uji yang diizinkan vendor.</p>
  <h4>Poin bahasan</h4><p>Interpretasi nilai efisiensi, head, aliran, dan daya poros pada kurva penawaran terhadap toleransi uji penerimaan pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔH, ΔQ, Δη toleransi uji penerimaan (umumnya kelas 1B/2B mengacu pada panduan uji hidrolik industri); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cocokkan titik jaminan vendor terhadap beban normal proses, 2) cek apakah efisiensi yang dikutip berlaku pada titik normal atau hanya titik BEP, 3) periksa batas toleransi negatif efisiensi yang diperbolehkan kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penawaran vendor yang menampilkan efisiensi puncak 84% pada 120 m^3/h ternyata hanya memberikan 76% pada beban normal pabrik sebesar 85 m^3/h sehingga memboroskan daya listrik. Latihan: jelaskan perbedaan antara garansi daya poros maksimum dan garansi efisiensi hidrolik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pasal hukum denda keterlambatan kontrak maupun rincian standar uji API/ASME penuh.</p>
  <h4>Keterkaitan</h4><p>Menggunakan persyaratan kebutuhan proses (Bab 1B) untuk menyaring penawaran teknis vendor.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka efisiensi tertinggi di brosur tanpa memeriksa apakah angka tersebut berada pada titik operasi harian pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa Kurva H–Q, Daya, NPSH_R, dan Zona Operasi Minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi bentuk kurva yang stabil serta batas operasi aliran rendah (MCSF) pada data pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bentuk kurva yang stabil serta batas operasi aliran rendah (MCSF) pada data pemasok.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kurva stabil (turun monotonik dari shut-off ke run-out) versus kurva melandai/punuk (drooping curve) yang rawan osilasi paralel.</p>
  <h4>Definisi &amp; notasi</h4><p>MCSF = Minimum Continuous Stable Flow; Margin NPSH = NPSH_A − NPSH_R; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan head shut-off selalu lebih tinggi daripada head pada titik BEP, 2) periksa margin NPSH_A terhadap NPSH_R pada titik run-out (bukan hanya BEP), 3) pastikan beban normal berada jauh di atas nilai MCSF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan kurva drooping berisiko berosilasi parah ketika dioperasikan paralel pada head tinggi karena satu titik head memiliki dua nilai debit berbeda. Latihan: mengapa margin NPSH wajib dicek pada aliran maksimum, bukan sekadar aliran normal?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori stabilitas dinamika fluida transien.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan prinsip seleksi kurva (Bab 1–2) dengan evaluasi tender nyata.</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca tabel satu baris titik desain tanpa memplot atau memeriksa keseluruhan bentuk kurva performa.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Material Bagian Basah (Wetted Parts) dan Segel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan ketahanan korosi dan erosi material casing, impeller, poros, serta elastomer segel terhadap fluida proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ketahanan korosi dan erosi material casing, impeller, poros, serta elastomer segel terhadap fluida proses.</p>
  <h4>Poin bahasan</h4><p>Pencocokan kode material standar terhadap temperatur, pH, kadar klorida, dan partikel abrasif fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Korosi sumuran (pitting), erosi partikulat, batas temperatur elastomer O-ring; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konfirmasi keberadaan kontaminan minor fluida (H_2S, Cl^−, pasir), 2) cocokkan kompatibilitas elastomer seal dengan zat kimia pembersih (CIP), 3) pastikan tidak ada pasangan logam yang memicu korosi galvanik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa air laut yang diberi poros baja karbon biasa dengan impeller perunggu mengalami korosi galvanik cepat sehingga harus diganti menjadi baja tahan karat dupleks. Latihan: sebutkan dua informasi fluida yang paling sering terlewat saat mengirim permintaan penawaran ke vendor.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci struktur mikro metalurgi maupun uji korosi laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju studi kasus fluida agresif dan kriogenik (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyalin spesifikasi material air bersih untuk fluida air payau, kondensat asam, atau larutan berpartikel.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan Daya Motor, Batas Poros, dan Kondisi Non-Overloading</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memverifikasi kecukupan ukuran motor penggerak pada seluruh rentang aliran, termasuk kondisi start-up fluida dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kecukupan ukuran motor penggerak pada seluruh rentang aliran, termasuk kondisi start-up fluida dingin.</p>
  <h4>Poin bahasan</h4><p>Prinsip daya non-overloading untuk impeller sentrifugal dan margin torsi start pada fluida berviskositas tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>P_motor ≥ SF_margin × P_maks (dengan SF tipikal 1,10–1,25 sesuai kelas daya); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) baca puncak kurva daya hingga titik run-out, 2) tambahkan koreksi densitas fluida terdingin (misal saat start-up pagi), 3) pastikan kapasitas daya motor tidak terlampaui bila katup terbuka penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa dengan daya normal 80 kW yang menarik 105 kW pada aliran run-out akan memicu trip beban lebih jika dipasangi motor 90 kW saat proses flushing pipa terbuka penuh. Latihan: jelaskan mengapa pompa aliran aksial (Ns tinggi) wajib menghindari start-up dengan katup keluar tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan jatuh tegangan kabel maupun koordinasi relai proteksi motor (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menjamin kesiapan penggerak sebelum uji penerimaan (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran motor hanya berdasarkan daya pada titik normal tanpa memeriksa puncak daya sepanjang kurva.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Klarifikasi Teknis (Technical Query) Sebelum Pembelian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun pertanyaan tertulis terstruktur untuk menutup informasi ambigu pada dokumen penawaran vendor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pertanyaan tertulis terstruktur untuk menutup informasi ambigu pada dokumen penawaran vendor.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kelengkapan aksesori wajib: kopling pengaman, pelat dasar (baseplate), ventilasi, saluran kuras, dan buku manual operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>TQ = Technical Query; TBE = Technical Bid Evaluation; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan semua penyimpangan vendor terhadap spesifikasi proyek, 2) susun tabel klarifikasi tertulis yang meminta jawaban tegas Ya/Tidak beserta bukti gambar, 3) arsipkan seluruh balasan sebagai bagian dari kontrak pembelian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penawaran vendor yang berharga paling murah ternyata mengecualikan biaya pelat dasar baja cor, baut angkur, dan uji performa pabrik (witness test) sehingga harga aslinya melampaui pesaing. Latihan: tulis tiga pertanyaan klarifikasi wajib terkait masa garansi dan ketersediaan suku cadang dua tahun pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas negosiasi komersial harga maupun ketentuan pembayaran letter of credit.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap seleksi dokumen sebelum memasuki studi kasus industri (Bab 9–12).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan janji lisan tenaga penjual tanpa mencantumkan pengecualian lingkup pada lembar klarifikasi tertulis.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Setara (Apples-to-Apples) Antar Penawaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyelaraskan asumsi efisiensi, densitas fluida, dan lingkup aksesori dari beberapa vendor agar perbandingan adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan asumsi efisiensi, densitas fluida, dan lingkup aksesori dari beberapa vendor agar perbandingan adil.</p>
  <h4>Poin bahasan</h4><p>Normalisasi daya poros menggunakan densitas dan titik operasi identik serta penyertaan biaya barang yang dikecualikan.</p>
  <h4>Definisi &amp; notasi</h4><p>P_norm = Q · ρ_ref · g · H / η_vendor; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) koreksi angka daya vendor yang memakai densitas air bersih menjadi densitas fluida proses sesungguhnya, 2) tambahkan nilai pasar barang aksesori yang tidak dicantumkan salah satu vendor, 3) susun tabel LCC 10 tahun berdampingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Vendor X mencantumkan daya 92 kW pada fluida densitas 1.000 kg/m^3 sedangkan Vendor Y mencantumkan 98 kW pada densitas 1.080 kg/m^3; setelah dinormalisasi ke 1.080 kg/m^3, daya Vendor X justru lebih tinggi sebesar 99,4 kW. Latihan: hitung ulang daya poros Vendor X bila efisiensi aslinya 0,78 pada Q=0,10 m^3/s, H=72 m, dan air bersih ρ=1.000 kg/m^3 (kunci: 90,6 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur lelang elektronik instansi pemerintah.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode LCC (Bab 4) pada evaluasi penawaran vendor nyata.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung angka daya mentah pada tabel penawaran tanpa menyamakan asumsi densitas atau titik aliran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus 1: Pompa Air Umpan Boiler (Boiler Feed Pump) PLTU</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep kecepatan spesifik, NPSH, efisiensi multi-tingkat, dan retrofit penggerak pada pompa air umpan bertekanan tinggi di pembangkit listrik tenaga uap.</p>
  <details>
  <summary><h3>A. Karakteristik Proses dan Tantangan Tekanan Tinggi PLTU</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami kondisi air umpan bersuhu tinggi dan risiko kavitasi kilat (flashing) pada pompa umpan boiler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kondisi air umpan bersuhu tinggi dan risiko kavitasi kilat (flashing) pada pompa umpan boiler.</p>
  <h4>Poin bahasan</h4><p>Hubungan temperatur deaerator terhadap tekanan uap jenuh air serta kebutuhan head total sangat tinggi yang menuntut desain multi-tingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Q = 0,15 m^3/s, H_tot = 1.800 m (10 tingkat, 180 m/tingkat), N = 3.000 rpm; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan tekanan dan temperatur air keluar deaerator, 2) verifikasi kecepatan spesifik per tingkat (N_s = 23,6) versus satu tingkat (4,2), 3) pastikan jenis pompa barel ganda (double-case) dipilih untuk keamanan tekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena tekanan total 1.800 m mustahil dilayani efisien oleh satu tingkat (N_s = 4,2), desain 10 tingkat membagi beban menjadi 180 m per tingkat dengan N_s = 23,6 yang berada pada rentang optimal pompa sentrifugal radial. Latihan: hitung N_s per tingkat bila perancang mengubah konfigurasi menjadi 12 tingkat (kunci: 27,1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas siklus Rankine termodinamika boiler dan turbin uap secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus N_s dari Bab 2 pada studi kasus nyata bertekanan tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan margin tekanan hisap saat terjadi penurunan beban mendadak di deaerator (pressure decay).</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi Kehilangan Efisiensi dan Kerusakan Internal BFP</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mendiagnosis penurunan head dan kenaikan arus akibat pelebaran celah cincin aus (wear ring) dan kebocoran pipa penyeimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis penurunan head dan kenaikan arus akibat pelebaran celah cincin aus (wear ring) dan kebocoran pipa penyeimbang.</p>
  <h4>Poin bahasan</h4><p>Dampak kebocoran resirkulasi internal pada tekanan 180 bar terhadap penurunan efisiensi volumetrik pompa multi-tingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_bocor ∝ A_celah · √(2·ΔP/ρ); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur kenaikan aliran pada saluran balance line, 2) bandingkan kurva H–Q aktual terhadap kurva uji komisioning, 3) rencanakan pemulihan celah wear ring dan pemeriksaan balance drum saat overhaul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keausan celah cincin aus menjadi dua kali lipat ukuran desain dapat melambungkan rugi resirkulasi internal hingga menurunkan efisiensi pompa sekitar 4–6 poin persen. Latihan: jelaskan mengapa laju getaran aksial dapat membesar saat balance drum mulai aus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pengelasan pelapisan ulang krom/karbida pada komponen rotor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda kerusakan operasi dengan keputusan retrofit internal (Bab 5 dan 7).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan peningkatan aliran balance line tanpa evaluasi hingga bantalan dorong mengalami panas berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Opsi Penggerak: Penggantian Kopling Fluida dengan VFD atau Turbin Uap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan efisiensi pengaturan aliran pompa umpan memakai katup, kopling fluida (hydraulic coupling), dan VFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi pengaturan aliran pompa umpan memakai katup, kopling fluida (hydraulic coupling), dan VFD.</p>
  <h4>Poin bahasan</h4><p>Rugi slip pada kopling fluida saat beban parsial PLTU dibanding efisiensi tinggi VFD pada mode operasi pengikut beban (load following).</p>
  <h4>Definisi &amp; notasi</h4><p>η_kopling ≈ N_out / N_in; P_VFD pada 75% aliran ≈ 0,422 × P_desain; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) susun profil jam kerja tahunan PLTU pada beban 100%, 75%, dan 50%, 2) hitung konsumsi listrik masing-masing opsi penggerak, 3) bandingkan waktu balik modal retrofit terhadap sisa umur operasi PLTU.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembangkit yang sering beroperasi di beban 75%, mengganti pengaturan katup throttling dengan VFD mampu menurunkan konsumsi daya hidrolik relatif ke 0,422 (hemat 57,8% sebelum rugi motor/VFD). Latihan: sebutkan satu tantangan ruang dan pendinginan saat menambah kabinet VFD tegangan menengah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain harmonik listrik atau transformator pemisah VFD (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis beban parsial VFD dari Bab 4 pada pembangkit listrik.</p>
  <h4>Kesalahan umum</h4><p>Memilih opsi VFD mahal pada unit PLTU beban dasar (baseload) yang hampir selalu berjalan 98–100% beban sepanjang tahun.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Aliran Minimum (ARC Valve) saat Start-Up</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan pompa umpan terlindung dari penguapan air akibat pemanasan fluida selama periode aliran rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pompa umpan terlindung dari penguapan air akibat pemanasan fluida selama periode aliran rendah.</p>
  <h4>Poin bahasan</h4><p>Fungsi Automatic Recirculation Control (ARC) valve yang mengembalikan sebagian air ke deaerator bila aliran boiler turun di bawah MCSF.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔT = P_rugi / (m_dot · c_p); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung batas kenaikan temperatur air yang aman di dalam casing, 2) tentukan aliran minimum kontinu (biasanya 25–30% BEP), 3) uji mekanisme pembukaan otomatis katup resirkulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada daya rugi 200 kW tanpa aliran keluar dan massa air tertahan m = 250 kg (c_p = 4,18 kJ/(kg·K)), laju kenaikan temperatur mencapai ΔT/menit = (200 × 60) / (250 × 4,18) = 11,5 °C/menit sehingga cepat mengalami flashing. Latihan: sebutkan tanda kavitasi awal yang dapat didengar atau diukur pada pompa umpan bertekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spesifikasi pelat orifice multi-tingkat penurun tekanan secara mekanik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keselamatan operasional pompa multi-tingkat pada Bab 9A–9C.</p>
  <h4>Kesalahan umum</h4><p>Menutup atau mengecilkan setting aliran resirkulasi minimum demi mengejar angka efisiensi semu.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Keputusan Kasus dan Pelajaran Lintas Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyimpulkan kriteria pemilihan antara overhaul pemulihan celah, retrofit penggerak, dan penggantian bundel rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan kriteria pemilihan antara overhaul pemulihan celah, retrofit penggerak, dan penggantian bundel rotor.</p>
  <h4>Poin bahasan</h4><p>Sintesis indikator performa utama (KPI): efisiensi aktual, tekanan balance line, margin NPSH, dan durasi overhaul.</p>
  <h4>Definisi &amp; notasi</h4><p>LCC 10 tahun dan SPP retrofit BFP; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konsolidasikan data getaran, suhu bantalan, dan uji kurva pasca-overhaul, 2) dokumentasikan kurva kinerja baru sebagai baseline siklus berikutnya, 3) bagikan temuan ke tim perencanaan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi pemulihan celah wear ring dan peningkatan kontrol beban parsial mampu memangkas biaya listrik jutaan dolar AS selama sisa umur pembangkit tanpa mengganti casing barel luar. Latihan: sebutkan tiga parameter utama yang wajib dicatat mingguan pasca-retrofit BFP.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan manual OEM pabrikan pompa air umpan tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur analisis pompa bertekanan tinggi sebelum berpindah ke studi kasus gas (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Melakukan perbaikan mekanis BFP tanpa memperbarui dokumen baseline performa untuk pemantauan jangka panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Studi Kasus 2: Kompresor Gas Pipa Transmisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi seleksi konfigurasi seri vs paralel, penyesuaian efisiensi penggerak turbin gas, serta dampak penurunan tekanan lapangan sumur gas terhadap operasi kompresor.</p>
  <details>
  <summary><h3>A. Dinamika Penurunan Tekanan Sumur Gas (Reservoir Depletion)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang strategi bertahap agar kompresor pipa tetap bekerja efisien saat tekanan hisap turun perlahan selama bertahun-tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang strategi bertahap agar kompresor pipa tetap bekerja efisien saat tekanan hisap turun perlahan selama bertahun-tahun.</p>
  <h4>Poin bahasan</h4><p>Perbedaan profil operasi tahun ke-1 (tekanan hisap tinggi, rasio tekanan rendah) dibanding tahun ke-10 (tekanan hisap rendah, rasio tekanan tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>PR = P_buang / P_hisap; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot skenario tekanan pipa setiap 2 tahun sepanjang umur proyek, 2) tentukan apakah satu bundel rotor dapat menjangkau seluruh rentang, 3) rencanakan jadwal penggantian rotor masa depan (planned restaging).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sumur gas dengan tekanan hisap yang turun dari 50 bar ke 30 bar pada tekanan saluran tetap 60 bar mengalami lonjakan rasio tekanan dari 1,2 menjadi 2,0 sehingga melampaui kapasitas satu tingkat kompresor awal. Latihan: jelaskan mengapa mengunci satu desain impeller untuk 15 tahun sering berujung inefisiensi di awal maupun akhir masa pakai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa reservoir perminyakan atau pemodelan geologi bawah tanah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep re-rating dari Bab 6 pada perencanaan investasi pipa transmisi.</p>
  <h4>Kesalahan umum</h4><p>Memilih kompresor berdasarkan hanya satu titik tekanan hari pertama tanpa memproyeksikan penurunan tekanan sumber gas.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Seri vs Paralel untuk Stasiun Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan apakah penambahan unit baru harus disusun seri (mengejar tekanan) atau paralel (mengejar kapasitas aliran).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah penambahan unit baru harus disusun seri (mengejar tekanan) atau paralel (mengejar kapasitas aliran).</p>
  <h4>Poin bahasan</h4><p>Pengaruh susunan pipa dan efisiensi keseluruhan terhadap fleksibilitas pemeliharaan serta cadangan unit (N+1).</p>
  <h4>Definisi &amp; notasi</h4><p>Seri: PR_tot = PR_1 × PR_2; Paralel: Q_tot = Q_1 + Q_2; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan hambatan utama adalah kekurangan kapasitas debit atau kekurangan dorongan tekanan, 2) hitung konsumsi bahan bakar kedua opsi pada kondisi beban tahunan, 3) evaluasi keandalan jika satu unit mengalami trip.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang dua kompresor identik secara seri saat kebutuhan utama adalah menaikkan debit harian akan cepat mendorong kedua unit mendekati batas choke tanpa mencapai peningkatan kapasitas yang diinginkan. Latihan: sebutkan satu keunggulan keandalan konfigurasi paralel 2×60% dibanding 1×100%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain jaringan perpipaan transmisi lintas kota maupun katup isolasi utama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi strategi ekspansi kapasitas pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rugi tekanan pada scrubber dan pendingin antar-tingkat (intercooler) saat menyusun kompresor secara seri.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Penggerak: Turbin Gas vs Motor Listrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan efisiensi, biaya energi bahan bakar gas sendiri, emisi, dan ketersediaan jaringan listrik di lokasi terpencil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi, biaya energi bahan bakar gas sendiri, emisi, dan ketersediaan jaringan listrik di lokasi terpencil.</p>
  <h4>Poin bahasan</h4><p>Trade-off kepraktisan turbin gas yang memanfaatkan gas pipa sebagai bahan bakar terhadap efisiensi motor listrik bertenaga jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Heat rate turbin gas (kJ/kWh) vs tarif listrik ($/kWh); rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa keandalan dan biaya tarik jaringan listrik ke stasiun kompresor, 2) nilai harga kesempatan (opportunity cost) gas pipa yang dibakar turbin, 3) masukkan kewajiban batasan emisi gas buang setempat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lokasi terpencil jauh dari gardu induk, turbin gas tetap unggul meski efisiensinya sekitar 32–38% karena menghindari biaya investasi saluran transmisi listrik tegangan tinggi yang sangat mahal. Latihan: sebutkan dua keunggulan operasional motor listrik dibanding turbin gas di daerah dekat pusat industri.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail regulasi perdagangan karbon maupun desain ruang bakar turbin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan LCC energi (Bab 4) dengan faktor lokasi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan harga beli penggerak tanpa memasukkan biaya kehilangan bahan bakar dan perawatan berkala hot gas path.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Efisiensi Pendinginan Antar-Tingkat dan Kebersihan Pipa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi peran air-cooled heat exchanger dan filter scrubber dalam menekan daya poros kompresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran air-cooled heat exchanger dan filter scrubber dalam menekan daya poros kompresor.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kenaikan temperatur hisap gas terhadap kerja kompresi spesifik dan risiko korosi atau erosi sudu akibat cairan terbawa.</p>
  <h4>Definisi &amp; notasi</h4><p>W_c ∝ T_1 (temperatur absolut Kelvin); rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur kenaikan temperatur keluar pendingin selama puncak musim kemarau, 2) hitung tambahan daya poros tiap kenaikan 10 K temperatur masuk, 3) periksa beda tekan (ΔP) pada filter pemisah cairan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kenaikan temperatur gas hisap dari 300 K menjadi 330 K (naik 10%) secara langsung menaikkan kebutuhan kerja kompresi politropik sekitar 10% untuk rasio tekanan yang sama. Latihan: sebutkan dampak penumpukan kotoran pada sirip kipas cooler selama musim kemarau.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan perpindahan panas detail Sirip-Tabung (lihat rumpun Perpindahan Kalor).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara menekan biaya operasi kompresor tanpa membongkar bundel rotor.</p>
  <h4>Kesalahan umum</h4><p>Merencanakan retrofit impeller mahal padahal pemborosan daya dipicu oleh pendingin gas kotor dan filter tersumbat.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Pemeliharaan dan Kesiapan Suku Cadang Stasiun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun rencana perawatan berbasis kondisi agar waktu henti pipa transmisi nasional tetap minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana perawatan berbasis kondisi agar waktu henti pipa transmisi nasional tetap minimal.</p>
  <h4>Poin bahasan</h4><p>Integrasi pemantauan getaran poros, kebocoran dry gas seal, dan efisiensi politropik secara berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan unit (availability) dan MTBF; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tentukan jadwal pengambilan tren efisiensi politropik bulanan, 2) siapkan kontrak pemeliharaan jangka panjang dengan bengkel resmi, 3) simpan satu bundel rotor cadangan siap pasang untuk stasiun vital.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memiliki satu bundel rotor cadangan (spare cartridge) memangkas waktu henti overhaul besar dari empat minggu menjadi sekitar lima hari kerja saja. Latihan: sebutkan alasan mengapa penurunan efisiensi 3% sudah cukup membenarkan pembersihan atau pencucian offline kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode penjadwalan ERP pemeliharaan perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prinsip operasional menuju studi kasus kompresi suhu sangat rendah (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kompresor pipa tanpa pemantauan tren degradasi efisiensi sehingga kerusakan diketahui setelah terjadi trip mendadak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus 3: Pompa dan Kompresor pada Fasilitas LNG</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan pemilihan dan modifikasi mesin pada suhu kriogenik sekitar minus 162 °C, bahaya boil-off gas, serta pemilihan material yang tetap tangguh pada suhu ekstrem.</p>
  <details>
  <summary><h3>A. Sifat Fluida Kriogenik dan Risiko Boil-Off Gas (BOG)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami pengaruh densitas rendah LNG dan titik didih sangat rendah terhadap margin NPSH serta kehilangan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pengaruh densitas rendah LNG dan titik didih sangat rendah terhadap margin NPSH serta kehilangan panas.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan fasa gas-cair di tangki penyimpanan dan beban panas dari daya poros pompa terendam (submerged motor pump).</p>
  <h4>Definisi &amp; notasi</h4><p>T_LNG ≈ −162 °C; ρ_LNG ≈ 430–470 kg/m^3; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan densitas LNG sesuai komposisi aktual (bukan densitas air), 2) perhitungkan panas motor terendam yang menguapkan sebagian cairan menjadi BOG, 3) pastikan margin tekanan cukup agar cairan tidak mendidih di mata impeller.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena densitas LNG kurang dari setengah air, pompa dengan head sama membutuhkan daya poros kurang dari separuh daya pompa air, tetapi rentan menguapkan fluida bila terjadi gesekan mekanis berlebih. Latihan: jelaskan mengapa pompa LNG umumnya tidak menggunakan mechanical seal poros yang menembus dinding tangki.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses pencairan gas alam skala kilang (siklus refrigerasi campuran).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip margin NPSH (Bab 2 dan 8) pada kondisi suhu ekstrem.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai densitas air 1.000 kg/m^3 atau mengabaikan laju penguapan panas motor saat mengevaluasi performa pompa LNG.</p>
  </details>
  <details>
  <summary><h3>B. Seleksi Material Tahan Getas Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan casing, impeller, dan bantalan tidak mengalami patah getas (brittle fracture) saat didinginkan hingga minus 162 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan casing, impeller, dan bantalan tidak mengalami patah getas (brittle fracture) saat didinginkan hingga minus 162 °C.</p>
  <h4>Poin bahasan</h4><p>Pemilihan baja tahan karat austenitik (seri 304/316) atau paduan aluminium kriogenik dibanding baja karbon biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ketangguhan impak suhu rendah (Charpy V-notch pada −196 °C); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) larang pemakaian baja karbon standar pada jalur basah LNG, 2) cek kecocokan koefisien muai termal antara poros, casing, dan rumah bantalan, 3) verifikasi sertifikat uji impak material dari pemasok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baut pengikat biasa yang digunakan tanpa sengaja pada flensa pompa kriogenik dapat retak tiba-tiba saat proses pendinginan awal (cool-down) berlangsung. Latihan: sebutkan perbedaan perubahan celah (clearance) saat pompa didinginkan jika casing dan impeller berbeda koefisien muai termalnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kimiawi paduan logam tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti verifikasi material vendor data sheet (Bab 8C).</p>
  <h4>Kesalahan umum</h4><p>Mengganti suku cadang kecil seperti baut atau ring dengan material umum tanpa memeriksa sertifikat layanan kriogenik.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur Pendinginan Awal (Cool-Down) dan Risiko Kejutan Termal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari deformasi poros, kebocoran flensa, dan macetnya impeller akibat perubahan suhu terlalu cepat saat start-up.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari deformasi poros, kebocoran flensa, dan macetnya impeller akibat perubahan suhu terlalu cepat saat start-up.</p>
  <h4>Poin bahasan</h4><p>Pengaturan laju penurunan temperatur terkendali dan verifikasi putaran poros bebas sebelum motor dijalankan penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pendinginan tipikal terukur bertahap (misal 1–2 °C/menit atau sesuai panduan OEM); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) alirkan uap dingin atau LNG laju rendah ke dalam kolom pompa, 2) pantau suhu atas dan bawah casing agar perbedaan tetap minimal, 3) pastikan tidak ada pembentukan es dari kelembaban sisa sebelum diisi LNG.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjalankan pompa LNG sebelum casing mencapai suhu kerja seragam menyebabkan impeller bagian bawah menyusut lebih cepat dibanding bagian atas sehingga memicu gesekan parah pada cincin aus. Latihan: sebutkan akibat fatal jika uap air sisa pemeliharaan tertinggal di dalam pompa sebelum diisi LNG.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur purging nitrogen skala seluruh jaringan tangki kilang.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan syarat teknis menuju prosedur komisioning dan uji coba lapangan (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mempercepat tahap pendinginan awal demi mengejar jadwal produksi kapal pengangkut LNG.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Retrofit Kompresor Boil-Off Gas (BOG)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangani beban uap dingin yang berubah drastis antara kondisi penampungan normal dan saat bongkar muat kapal (unloading).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani beban uap dingin yang berubah drastis antara kondisi penampungan normal dan saat bongkar muat kapal (unloading).</p>
  <h4>Poin bahasan</h4><p>Penggunaan panduan baling-baling masuk (inlet guide vane/IGV) dan kontrol putaran untuk menjaga efisiensi pada aliran BOG rendah hingga tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>P_BOG = fungsi rasio tekanan dan temperatur hisap (−150 °C hingga −100 °C); rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan profil lonjakan aliran BOG saat operasi kapal sandar, 2) bandingkan opsi IGV vs VFD untuk mengendalikan beban variabel, 3) periksa batas temperatur minimum pelumas dan segel gas kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kompresor BOG yang awalnya dioperasikan dengan throttling katup hisap saat penampungan normal menghemat daya signifikan setelah dipasangi IGV yang menyesuaikan sudut masuk gas secara otomatis. Latihan: mengapa kompresor BOG berpotensi mengalami lonjakan arus motor saat temperatur gas masuk mendadak menjadi lebih dingin?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kapal pengangkut LNG maupun lengan pemuatan dermaga.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep re-rating kompresor (Bab 6) dengan karakteristik fluida kriogenik.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa gas yang semakin dingin memiliki densitas jauh lebih tinggi sehingga daya poros melonjak.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Fasilitas Kriogenik dan Manajemen Risiko Kebocoran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi langkah mitigasi utama terkait risiko kebakaran gas alam dan luka beku (frostbite) saat retrofit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi langkah mitigasi utama terkait risiko kebakaran gas alam dan luka beku (frostbite) saat retrofit.</p>
  <h4>Poin bahasan</h4><p>Persyaratan pembuangan gas (venting/flaring), klasifikasi zona berbahaya, dan isolasi penuh sebelum pembongkaran.</p>
  <h4>Definisi &amp; notasi</h4><p>LFL (Lower Flammability Limit) metana sekitar 5% volume di udara; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan sistem bebas LNG dan sudah dibilas nitrogen hingga kadar oksigen dan hidrokarbon aman, 2) terapkan prosedur LOTO ganda pada motor terendam, 3) siapkan pemantauan detektor gas portabel selama perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuka casing pompa yang tampak kering tanpa verifikasi pembilasan nitrogen masih menyisakan kantong gas mudah terbakar di ruang kabel terminal motor. Latihan: sebutkan dua bahaya utama dari cairan kriogenik bila mengenai kulit atau struktur baja pendukung.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen HAZOP atau standar keselamatan kilang resmi.</p>
  <h4>Keterkaitan</h4><p>Menekankan kehati-hatian keselamatan sebelum studi kasus sistem pendingin menara (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu luar pipa yang sudah tidak berembun sebagai bukti bahwa tidak ada gas sisa di dalam mesin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus 4: Pompa Air Pendingin dan Kipas Menara Pendingin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep kecepatan spesifik tinggi, pemanfaatan VFD pada beban musiman, serta evaluasi kehilangan efisiensi jaringan distribusi air pendingin skala besar.</p>
  <details>
  <summary><h3>A. Karakteristik Aliran Besar–Head Rendah pada Sirkulasi Air Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih konfigurasi pompa aliran campuran atau aksial (Ns tinggi) untuk kebutuhan sirkulasi volume sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi pompa aliran campuran atau aksial (Ns tinggi) untuk kebutuhan sirkulasi volume sangat besar.</p>
  <h4>Poin bahasan</h4><p>Evaluasi kecepatan spesifik pompa sirkulasi (CW pump) pada PLTU atau pabrik kimia dibanding pompa sentrifugal radial biasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Q = 2,5 m^3/s, H = 18 m, N = 980 rpm, N_s = 177,3 (aliran campuran/aksial); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung nilai kecepatan spesifik N_s dari data Q, H, dan putaran motor, 2) pilih tipe pompa vertikal turbin aliran campuran/aksial bila N_s melampaui rentang radial, 3) verifikasi ruang kedalaman sumur hisap (sump).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa CW berkapasitas 2,5 m^3/s pada head 18 m menghasilkan N_s = 177,3 sehingga konstruksi vertikal aliran campuran jauh lebih ringkas dan efisien dibanding pompa radial volute raksasa. Latihan: mengapa pompa CW besar umumnya tidak pernah dijalankan dengan katup buang tertutup rapat?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekayasa sipil konstruksi beton sumur hisap dan layar saringan ikan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan klasifikasi kecepatan spesifik (Bab 2) pada ekstrem debit besar.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pompa sentrifugal radial standar pada head rendah–debit raksasa sehingga ukuran rumah pompa membengkak dan efisiensi jatuh.</p>
  </details>
  <details>
  <summary><h3>B. Retrofit Pengaturan Kecepatan Kipas Menara Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan daya kipas menara pendingin terhadap perubahan suhu udara ambien siang-malam dan beban pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan daya kipas menara pendingin terhadap perubahan suhu udara ambien siang-malam dan beban pabrik.</p>
  <h4>Poin bahasan</h4><p>Penghematan daya kubik melalui VFD dibandingkan operasi hidup-mati (on-off) atau pengaturan sudut sudu manual (pitch).</p>
  <h4>Definisi &amp; notasi</h4><p>P_fan ∝ N^3; pada 80% kecepatan daya turun menjadi 0,80^3 = 0,512 (hemat 48,8%); rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan data suhu bola basah (wet-bulb temperature) harian selama setahun, 2) simulasikan jam kerja kecepatan rendah pada malam hari dan musim dingin, 3) hitung penghematan kWh tahunan dan payback period VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan kecepatan kipas 100 kW menjadi 80% saat malam hari memangkas daya menjadi 51,2 kW (hemat 48,8 kW per sel kipas) sambil tetap menjaga suhu air keluar menara. Latihan: sebutkan dampak akustik positif dari penurunan kecepatan kipas menara pendingin di malam hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan keseimbangan termal evaporasi air (lihat rumpun Refrigerasi &amp; Tata Udara).</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi hukum kesebangunan daya kubik (Bab 4–5) pada peralatan udara.</p>
  <h4>Kesalahan umum</h4><p>Memilih kipas kecepatan tunggal tanpa kontrol kecepatan di pabrik yang suhu malam dan siangnya berbeda lebih dari 10 °C.</p>
  </details>
  <details>
  <summary><h3>C. Mengatasi Fouling, Korosi, dan Kenaikan Head Sistem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan penurunan kinerja akibat pompa kotor versus hambatan kerak pipa dan nosel semprot menara pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penurunan kinerja akibat pompa kotor versus hambatan kerak pipa dan nosel semprot menara pendingin.</p>
  <h4>Poin bahasan</h4><p>Dampak pertumbuhan lumut dan kerak kalsium terhadap kenaikan kurva gesekan sistem yang menggeser titik kerja pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔH_sistem = K_fouling · Q^2; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur tekanan di flensa keluar pompa dan ujung terjauh pipa, 2) cek apakah penurunan debit disertai kenaikan atau penurunan tekanan pompa, 3) jadwalkan pembersihan pipa dan nosel sebelum memutuskan penggantian impeller.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apabila debit air pendingin turun 15% tetapi tekanan keluar pompa justru naik, hambatan terletak di jaringan pipa yang berkerak atau katup tertutup sebagian, bukan karena impeller aus. Latihan: sebutkan dua bahan kimia atau metode mekanis untuk menekan fouling sistem air terbuka.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengolahan kimia air menara pendingin (cooling water treatment) secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan diagnostik baseline (Bab 1D) pada kasus operasional air pendingin.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti pompa atau menaikkan diameter impeller padahal masalah utama adalah nosel distribusi menara yang tersumbat.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Jaringan Paralel Multi-Pompa Saat Beban Turun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memutuskan kapan mematikan satu pompa paralel untuk menghemat listrik dibanding membiarkan semua pompa tercekik katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan mematikan satu pompa paralel untuk menghemat listrik dibanding membiarkan semua pompa tercekik katup.</p>
  <h4>Poin bahasan</h4><p>Interaksi kurva gabungan dua atau tiga pompa paralel dengan kurva sistem serta syarat keseimbangan pembagian beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_tot(H) = Q_1(H) + Q_2(H); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gambar kurva gabungan 1 pompa vs 2 pompa paralel bersama kurva sistem, 2) cek titik operasi bila 1 pompa dimatikan saat beban pabrik turun 40%, 3) pastikan pompa yang menyala tidak lari ke kanan melampaui batas run-out dan NPSH_R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjalankan satu pompa pada 85% efisiensi saat beban malam turun jauh lebih hemat daripada membiarkan dua pompa berjalan masing-masing pada beban 45% dengan efisiensi anjlok. Latihan: sebutkan bahaya utama yang dapat terjadi jika katup searah (check valve) pompa yang dimatikan mengalami kebocoran balik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kontrol penjadwalan PLC otomatis.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian studi kasus industri (Bab 9–12) sebelum masuk ke tahap komisioning lapangan (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan semua pompa paralel menyala sepanjang tahun demi alasan 'jaga-jaga' meski debit total hanya separuh kapasitas desain.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan KPI Penghematan Energi Sistem Pendingin Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggabungkan indikator performa pompa CW dan kipas menara untuk menilai efisiensi energi total sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan indikator performa pompa CW dan kipas menara untuk menilai efisiensi energi total sistem.</p>
  <h4>Poin bahasan</h4><p>Pendekatan sistem utuh (kW total sistem per MW panas terbuang) agar penghematan kipas tidak menaikkan beban pompa.</p>
  <h4>Definisi &amp; notasi</h4><p>E_spesifik = (P_pompa + P_kipas) / Q_panas; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur daya pompa CW dan daya semua kipas pada beberapa titik suhu ambien, 2) cari kombinasi kecepatan pompa dan kipas dengan total kW terendah, 3) pantau konsistensi nilai setiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada beban panas Q_panas = 20 MW_th, kondisi awal memakai P_pompa = 180 kW dan P_kipas = 120 kW sehingga E_spesifik = 15,0 kW/MW_th; mematikan satu kipas menghemat 30 kW namun bila air naik 3 °C dan memicu tambahan rugi kondensor 55 kW, konsumsi efektif justru naik menjadi 16,25 kW/MW_th. Latihan: jelaskan mengapa optimasi lokal satu mesin harus selalu diverifikasi pada total energi sistem.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan keseluruhan siklus PLTU.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pelajaran kasus sistem pendingin menuju tahap uji terima dan komisioning (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengukur keberhasilan retrofit kipas hanya dari penurunan meteran listrik kipas tanpa memantau suhu balik ke proses utama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Komisioning, Uji Penerimaan Pabrik, dan Validasi Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur verifikasi performa setelah proses seleksi atau retrofit selesai, mulai dari Factory Acceptance Test (FAT) hingga uji performa stabil di lokasi pabrik.</p>
  <details>
  <summary><h3>A. Persiapan dan Skenario Factory Acceptance Test (FAT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun rencana uji pabrik untuk membuktikan kurva H–Q, daya, NPSH_R, dan getaran memenuhi spesifikasi sebelum barang dikirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana uji pabrik untuk membuktikan kurva H–Q, daya, NPSH_R, dan getaran memenuhi spesifikasi sebelum barang dikirim.</p>
  <h4>Poin bahasan</h4><p>Perbedaan uji performa hidrolik (cold water test) versus uji mekanis kecepatan penuh (mechanical run test).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji multi-titik minimal 5 titik dari shut-off hingga run-out; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) sepakati daftar titik uji dan batas toleransi tertulis sebelum hari uji, 2) verifikasi sertifikat kalibrasi flowmeter, sensor tekanan, dan pengukur torsi, 3) hadir langsung (witness) atau periksa rekaman video uji untuk mesin kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji FAT pompa baru yang ternyata memicu getaran tinggi pada beban 110% BEP, vendor wajib memperbaiki keseimbangan rotor di bengkelnya sebelum unit diberangkatkan ke lokasi proyek. Latihan: sebutkan dua alasan mengapa uji pabrik tetap tidak bisa menggantikan uji keselarasan pipa di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci klausul lengkap standar uji penerimaan API/ISO per paragraf.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti titik jaminan pada lembar data pemasok (Bab 8A).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji saksi (witness test) untuk mesin kritis demi menghemat biaya perjalanan sehingga cacat ditemukan terlambat saat outage.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Pemasangan: Grouting, Pipe Strain, dan Alignment</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan kesalahan sipil atau tegangan pipa tidak merusak bantalan serta segel mekanis mesin baru atau hasil retrofit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kesalahan sipil atau tegangan pipa tidak merusak bantalan serta segel mekanis mesin baru atau hasil retrofit.</p>
  <h4>Poin bahasan</h4><p>Pengukuran kelurusan kopling laser (laser shaft alignment), pengecekan kaki pincang (soft foot), dan batas gaya flensa pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas soft foot tipikal kurang dari 0,05 mm; alignment paralel/angular sesuai toleransi kopling; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa kerataan baseplate setelah grouting mengering sempurna, 2) lepas baut flensa pipa dan pastikan flensa tidak bergeser (bebas pipe strain), 3) lakukan laser alignment dan dokumentasikan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pipa baja berat yang dipaksa sejajar ke flensa pompa menggunakan baut pengencang akan menekuk casing secara halus sehingga memicu kebocoran seal dan panas bantalan hanya dalam hitungan minggu. Latihan: jelaskan prosedur koreksi jika ditemukan kaki pincang 0,12 mm di bawah kaki motor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik desain penyangga pegas (spring hanger) jaringan pipa.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat wajib sebelum penyalaan awal motor penggerak (13C).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan alignment sebelum pipa induk tersambung penuh dan baut pondasi dikencangkan dengan torsi final.</p>
  </details>
  <details>
  <summary><h3>C. Uji Coba Awal (Start-Up), Flushing, dan Arah Putaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjalankan pemeriksaan keselamatan awal untuk mencegah kerusakan fatal saat pompa atau kompresor pertama kali diputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pemeriksaan keselamatan awal untuk mencegah kerusakan fatal saat pompa atau kompresor pertama kali diputar.</p>
  <h4>Poin bahasan</h4><p>Pembersihan sisa kerak las menggunakan saringan sementara (start-up strainer), pembuangan udara (venting), dan uji putaran motor lepas kopling.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔP start-up strainer; verifikasi arah rotasi panah casing; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan motor berputar sesuai arah panah saat kopling masih terlepas, 2) isi penuh casing cairan (priming) dan buka katup buang udara, 3) pantau beda tekan saringan sementara selama 24 jam pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa yang dijalankan kering selama kurang dari dua menit karena lupa melakukan venting langsung menghanguskan permukaan karbon-silikon karbida pada mechanical seal baru. Latihan: sebutkan kapan start-up strainer harus dilepas setelah komisioning berhasil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian tahanan isolasi gulungan motor listrik (megger test, Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan instalasi mekanis (13B) dengan pengambilan data kinerja akhir (13D).</p>
  <h4>Kesalahan umum</h4><p>Memasang kopling langsung dan menyalakan pompa tanpa menguji arah putaran motor terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Site Acceptance Test (SAT) dan Rekonsiliasi Kurva Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur kinerja aktual mesin di lokasi kerja untuk membandingkan capaian nyata terhadap janji LCC dan kurva FAT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kinerja aktual mesin di lokasi kerja untuk membandingkan capaian nyata terhadap janji LCC dan kurva FAT.</p>
  <h4>Poin bahasan</h4><p>Prosedur pengujian tunak (steady-state) minimal beberapa jam pada beban normal serta koreksi densitas fluida aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>P_aktual vs P_garansi; η_aktual = (Q·ρ·g·H) / P_poros; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) stabilkan suhu dan aliran proses minimal 1 jam sebelum pencatatan, 2) rekam tekanan hisap, tekanan buang, debit, arus, tegangan, dan getaran secara serentak, 3) plot hasilnya di atas kurva FAT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika SAT menunjukkan daya listrik aktual 104 kW sementara janji efisiensi menargetkan 96 kW, lakukan pengecekan ulang pada celah katup bypass, kerak pipa, dan akurasi meter aliran sebelum menerima serah terima proyek. Latihan: sebutkan perbedaan paling umum yang menyebabkan efisiensi SAT sedikit di bawah efisiensi FAT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode uji termodinamika fluida kompleks multi-fasa.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti kuantitatif penutupan proyek seleksi atau retrofit.</p>
  <h4>Kesalahan umum</h4><p>Menandatangani berita acara serah terima proyek hanya karena mesin berhasil menyala tanpa menguji efisiensi riil.</p>
  </details>
  <details>
  <summary><h3>E. Penyerahan Dokumentasi Final (As-Built) dan Pelatihan Operator</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjamin tim operasi dan pemeliharaan memiliki informasi lengkap untuk menjaga hasil retrofit dalam jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin tim operasi dan pemeliharaan memiliki informasi lengkap untuk menjaga hasil retrofit dalam jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Isi paket serah terima: gambar as-built, daftar suku cadang dengan nomor seri baru, kurva performa baru, dan SOP start-up revisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline getaran, suhu bantalan, dan kurva H–Q revisi; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) perbarui papan nama (nameplate) atau tag perubahan bila diameter impeller dipotong atau motor diganti, 2) latih operator mengenai rentang kerja baru (Q_min hingga Q_max), 3) arsipkan seluruh data uji di sistem manajemen aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kegagalan memperbarui catatan pemotongan impeller membuat teknisi pemeliharaan memesan impeller ukuran penuh asli pada overhaul 5 tahun berikutnya sehingga konsumsi listrik kembali melonjak. Latihan: sebutkan tiga dokumen paling penting yang wajib ada di ruang kontrol setelah retrofit VFD selesai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan kurikulum pelatihan sumber daya manusia perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap lapangan dan mengantar ke analisis jebakan kegagalan (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan laporan retrofit hanya di komputer pribadi insinyur proyek tanpa menyerahkannya ke tim pemeliharaan pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Jebakan Umum dan Analisis Kegagalan Proyek Retrofit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kasus kegagalan nyata pada proyek modifikasi pompa dan kompresor agar pembaca dapat mengenali gejala peringatan dini serta mencegah pengulangan kesalahan yang mahal.</p>
  <details>
  <summary><h3>A. Jebakan Over-Engineering dan Margin Ganda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bagaimana penambahan faktor keamanan berlapis dari proses, vendor, dan pembeli menghancurkan efisiensi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana penambahan faktor keamanan berlapis dari proses, vendor, dan pembeli menghancurkan efisiensi energi.</p>
  <h4>Poin bahasan</h4><p>Efek bola salju (stacking margins) antara insinyur proses (+10% Q, +10% H), tim mekanik (+10% H), dan standar vendor (+5% head).</p>
  <h4>Definisi &amp; notasi</h4><p>P_boros ≈ (1,10 × 1,21 × 1,05) ≈ 1,40× daya yang dibutuhkan; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) minta tiap disiplin menyebutkan margin keamanan secara terbuka dalam satu tabel, 2) batasi margin hanya di satu lapisan akhir yang disepakati, 3) evaluasi apakah beban puncak jarang terjadi bisa dilayani oleh margin efisiensi motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan tiga lapisan margin terpisah menyebabkan pompa berdaya desain 140 kW dijalankan terus-menerus pada beban aktual 80 kW dengan katup keluar tercekik setengah, membuang puluhan ribu dolar listrik per tahun. Latihan: sebutkan cara terbaik memisahkan kebutuhan normal dan kebutuhan darurat saat menyusun spesifikasi pompa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika politik organisasi di dalam tim proyek.</p>
  <h4>Keterkaitan</h4><p>Menyoroti sisi risiko dari pembahasan penentuan margin (Bab 1B).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan faktor keamanan pribadi di dalam angka permintaan data proses tanpa diketahui anggota tim lain.</p>
  </details>
  <details>
  <summary><h3>B. Resonansi Getaran Pasca-Pemasangan VFD</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi kemunculan frekuensi resonansi struktur atau poros akibat variasi kecepatan putar yang tidak diperiksa sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kemunculan frekuensi resonansi struktur atau poros akibat variasi kecepatan putar yang tidak diperiksa sebelumnya.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan memetakan pita frekuensi terlarang (skip frequencies / critical bands) saat mengubah mesin kecepatan tetap menjadi variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>f_op = N / 60 (Hz); hindari tumpang tindih dengan frekuensi pribadi struktur f_n; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) lakukan uji bump test atau pemindaian kecepatan perlahan (coast-down / ramp-up test) saat komisioning VFD, 2) catat setiap puncak getaran di rentang 50–100% putaran, 3) program fitur skip frequency pada penggerak bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa vertikal yang mulus di 1.480 rpm tiba-tiba bergetar hebat ketika VFD menurunkannya ke 1.150 rpm karena bertepatan dengan frekuensi pribadi alami penyangga pipa; masalah teratasi dengan memasang pengaku pipa dan melewati pita 1.100–1.200 rpm. Latihan: mengapa kipas dan pompa kecepatan tunggal jarang memicu masalah ini?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan getaran elemen hingga lengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi retrofit VFD pada Bab 4, 9, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengizinkan VFD beroperasi bebas di seluruh rentang 20–100% putaran tanpa pemindaian getaran.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan Pelumasan dan Pendinginan Motor pada Putaran Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencegah panas berlebih pada motor berpendingin kipas internal (TEFC) atau bantalan oli saat kecepatan diturunkan drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah panas berlebih pada motor berpendingin kipas internal (TEFC) atau bantalan oli saat kecepatan diturunkan drastis.</p>
  <h4>Poin bahasan</h4><p>Penurunan laju aliran udara pendingin sebanding dengan penurunan putaran poros motor dan penurunan tekanan pompa oli poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang aman motor TEFC standar biasanya di atas 50% RPM (tergantung torsi beban); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) periksa kurva kenaikan temperatur motor dari pabrikan pada kecepatan rendah, 2) gunakan pendingin paksa (forced blower) bila mesin sering berjalan sangat pelan, 3) cek apakah tekanan minyak pelumas mencukupi pada putaran minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pompa minyak pelumas mekanis yang digerakkan langsung poros utama kehilangan tekanan di bawah 60% putaran sehingga memicu kerusakan bantalan jurnal ketika VFD diturunkan terlalu rendah. Latihan: sebutkan mengapa beban sentrifugal (torsi kuadratik) lebih ramah terhadap suhu motor di putaran rendah dibanding beban torsi konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kelas isolasi lilitan motor listrik (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Mengingatkan batas keselamatan mekanis selama operasi hemat energi.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan motor standar di 30% kecepatan selama berjam-jam tanpa memeriksa kenaikan temperatur lilitan.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakcocokan Kurva Sistem Setelah Perubahan Beban Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis kegagalan penghematan energi akibat perbedaan signifikan antara profil operasi proyeksi dengan realitas produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kegagalan penghematan energi akibat perbedaan signifikan antara profil operasi proyeksi dengan realitas produksi.</p>
  <h4>Poin bahasan</h4><p>Dampak perubahan jadwal operasi (misal dari 3 shift menjadi 2 shift atau perubahan viskositas bahan baku) terhadap masa balik modal.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis sensitivitas SPP terhadap jam operasi tahunan (H_yr) dan tarif energi; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung ulang payback period pada skenario pesimis (jam operasi −25%), 2) pastikan proyek tetap layak tanpa mengandalkan asumsi beban puncak sepanjang tahun, 3) tinjau ulang parameter VFD jika profil beban berubah permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: proyek retrofit pompa senilai $50.000 yang menjanjikan balik modal 2 tahun pada 7.000 jam operasi per tahun membengkak menjadi hampir 5 tahun ketika pabrik turun produksi menjadi 3.000 jam per tahun. Latihan: susun dua skenario uji sensitivitas paling penting sebelum mengajukan anggaran retrofit ke manajemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik peramalan penjualan bisnis makro.</p>
  <h4>Keterkaitan</h4><p>Memperkuat disiplin validasi asumsi ekonomi dari Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kelayakan investasi memakai data satu bulan produksi tertinggi sepanjang tahun lalu.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Modifikasi Suku Cadang Lokal Tanpa Uji Ulang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai risiko pemotongan impeller, pelapisan ulang, atau penggantian bahan seal oleh bengkel lokal tanpa kendali mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko pemotongan impeller, pelapisan ulang, atau penggantian bahan seal oleh bengkel lokal tanpa kendali mutu.</p>
  <h4>Poin bahasan</h4><p>Pentingnya balancing dinamis pasca-trimming, kehalusan ujung sudu (chamfering/filing), dan verifikasi kesebangunan jarak shroud.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas balancing rotor (misal G2,5 untuk mesin putaran menengah-tinggi); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) pastikan gambar kerja trimming mencantumkan sudut potong dan kehalusan tepi keluar sudu, 2) wajibkan sertifikat dynamic balancing setelah pemotongan impeller, 3) periksa konsentrisitas cincin aus sebelum pemasangan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotongan diameter impeller sebesar 10% di bengkel umum tanpa balancing ulang memicu getaran tinggi 2× kecepatan putar dan menghancurkan mechanical seal dalam dua minggu operasi. Latihan: sebutkan perbedaan hasil hidrolik antara pemotongan shroud lurus vs pemotongan serong (oblique trim) pada impeller tertentu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pemesinan bubut atau CNC.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan praktis bagi pembaca yang mengelola perbaikan pompa di lapangan (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memasang kembali impeller hasil potongan langsung ke poros tanpa melalui mesin penyeimbang dinamis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Audit Energi Ringkas dan Identifikasi Peluang Retrofit Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu tim rekayasa melakukan pemetaan awal (walk-through audit) di seluruh area pabrik untuk menyaring daftar pompa dan kompresor paling boros sebelum studi rinci.</p>
  <details>
  <summary><h3>A. Pemilihan Daftar Mesin Prioritas Berdasarkan Konsumsi Daya (Pareto)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memusatkan waktu audit pada 20% mesin berdaya terbesar yang umumnya menyumbang sekitar 80% tagihan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memusatkan waktu audit pada 20% mesin berdaya terbesar yang umumnya menyumbang sekitar 80% tagihan listrik.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan pompa, kompresor, dan kipas berdasarkan peringkat daya motor, jam kerja tahunan, dan tanda kehilangan energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi ≈ P_terukur × Jam/tahun; prioritas Pareto 80/20; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tarik daftar seluruh motor di atas 30 kW dari inventaris pabrik, 2) urutkan berdasarkan perkiraan jam kerja tahunan kali arus operasi, 3) pilih 5–10 mesin teratas untuk pemeriksaan lapangan mendetail.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di satu fasilitas pabrik kimia berisi 120 pompa, 12 pompa air pendingin dan air umpan yang berjalan 8.000 jam per tahun menyumbang lebih dari 72% total listrik pemompaan pabrik. Latihan: mengapa pompa kecil berdaya 2 kW yang berjalan sebentar jarang menjadi prioritas studi retrofit energi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metodologi audit energi gedung ISO 50002 secara menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk praktis sebelum menerapkan alat perhitungan LCC Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membuang waktu memeriksa puluhan pompa cadangan (standby) sementara pompa utama berdaya besar dibiarkan tercekik katup.</p>
  </details>
  <details>
  <summary><h3>B. Indikator Lapangan Cepat Pemborosan Daya Pompa dan Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali gejala visual, akustik, dan pembacaan alat ukur sederhana yang menandakan mesin tidak efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala visual, akustik, dan pembacaan alat ukur sederhana yang menandakan mesin tidak efisien.</p>
  <h4>Poin bahasan</h4><p>Deteksi penurunan tekanan besar melintasi katup kontrol (ΔP berlebih), katup bypass terbuka permanen, dan kebisingan kavitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukaan katup kontrol tipikal kurang dari 50% atau ΔP katup lebih besar dari 25% head pompa; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat persentase bukaan katup kontrol saat beban normal, 2) periksa apakah ada katup daur ulang (recirculation) yang terbuka sebagian terus-menerus, 3) dengarkan suara kerikil halus (kavitasi) dan raba getaran pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pompa sirkulasi berdaya 75 kW memiliki katup kontrol yang hanya terbuka 35% sepanjang hari dengan rugi beda tekan 3 bar; ini adalah kandidat utama untuk trimming impeller atau pemasangan VFD. Latihan: sebutkan tiga petunjuk cepat bahwa sebuah kompresor udara atau gas mengalami kebocoran atau daur ulang berlebih.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik inspeksi termografi inframerah tegangan tinggi (Bidang 04).</p>
  <h4>Keterkaitan</h4><p>Menyediakan saringan lapangan menuju diagnostik baseline (Bab 1D).</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca layar SCADA ruang kontrol tanpa melakukan pengamatan langsung ke katup dan pipa di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Cepat Potensi Penghematan Energi (Screening Level)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung perkiraan kasar penghematan kW dan dolar AS per tahun untuk menentukan kelayakan studi teknik lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perkiraan kasar penghematan kW dan dolar AS per tahun untuk menentukan kelayakan studi teknik lebih lanjut.</p>
  <h4>Poin bahasan</h4><p>Penggunaan rumus hidrolik cepat dari selisih tekanan katup berlebih atau penurunan efisiensi dibanding tolok ukur kelas mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>P_terbuang ≈ (Q · ΔP_katup) / η_total; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) ukur aliran Q dan beda tekanan katup kontrol ΔP_katup yang benar-benar bisa dihilangkan, 2) hitung daya listrik terbuang dengan asumsi efisiensi tipikal, 3) bandingkan dengan estimasi awal biaya trimming atau VFD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aliran 0,08 m^3/s yang melewati katup dengan rugi berlebih 200 kPa (2 bar) pada efisiensi total 0,70 membuang sekitar 22,9 kW atau sekitar $13.700 per tahun pada 6.000 jam dan $0,10/kWh. Latihan: hitung daya yang masih terbuang jika ΔP_katup tersebut dipangkas menjadi 50 kPa (kunci: 5,7 kW atau $3.429/tahun pada 6.000 jam).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian rekayasa detail (FEED) untuk persetujuan modal akhir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan skrining awal dengan perhitungan resmi LCC dan NPV (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan angka penghematan 100% dari hasil skrining kasar ke manajemen tanpa menyisakan rentang ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Peringkat Proyek (Quick Wins vs Proyek Modal Besar)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan langkah berbiaya rendah (pembersihan, setel ulang katup, trimming) dari investasi besar (ganti unit, VFD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan langkah berbiaya rendah (pembersihan, setel ulang katup, trimming) dari investasi besar (ganti unit, VFD).</p>
  <h4>Poin bahasan</h4><p>Pengelompokan ke dalam tiga kategori: tanpa biaya/biaya rendah, investasi sedang (SPP kurang dari 2 tahun), dan proyek jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks prioritas = NPV / CAPEX atau SPP (tahun); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) daftarkan seluruh peluang dari audit lapangan, 2) kelompokkan berdasarkan kebutuhan jadwal outage dan ketersediaan anggaran, 3) jalankan kategori quick wins terlebih dahulu untuk membangun kepercayaan manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membersihkan strainer tersumbat dan menutup katup bypass yang lupa dibuka mampu menghemat 5% listrik seketika tanpa biaya modal, jauh lebih mudah disetujui daripada proyek penggantian motor $100.000. Latihan: sebutkan satu alasan mengapa proyek perbaikan cepat sebaiknya dievaluasi dan dipublikasikan hasilnya terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pembiayaan kontrak penghematan energi pihak ketiga (ESCO).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik teknis dan strategi prioritas anggaran pabrik.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengajukan proyek penggantian mesin besar saat perbaikan murah berbiaya nol belum dilakukan.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan Temuan Audit yang Mudah Dipahami Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah data getaran, head, dan efisiensi menjadi ringkasan satu halaman berisi biaya, penghematan, risiko, dan jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data getaran, head, dan efisiensi menjadi ringkasan satu halaman berisi biaya, penghematan, risiko, dan jadwal.</p>
  <h4>Poin bahasan</h4><p>Struktur laporan ringkas: situasi saat ini, akar masalah, rekomendasi terpilih, estimasi investasi, SPP/NPV, serta dampak risiko jika ditunda.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan eksekutif teknis-ekonomis multi-aset; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tampilkan angka pemborosan tahunan dalam satuan mata uang (bukan hanya kW atau bar), 2) berikan dua opsi perbandingan (perbaikan minimal vs rekomendasi terbaik), 3) tutup dengan langkah tindakan jelas dan jadwal keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menulis 'pompa 104 memboroskan $18.000 listrik per tahun akibat katup tercekik' jauh lebih cepat dipahami pimpinan pabrik dibandingkan hanya menulis 'ΔP katup 2,4 bar dan efisiensi turun 8 poin'. Latihan: ubah pernyataan teknis tentang rugi NPSH menjadi satu kalimat risiko bisnis yang akurat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pelaporan temuan audit energi multi-aset seluruh pabrik (daftar prioritas), berbeda dari Bab 4E yang membahas proposal persetujuan modal satu proyek spesifik. Tidak membahas desain presentasi grafis pemasaran.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus audit energi menuju review antar-sejawat teknis (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan berkas spreadsheet berisi puluhan lembar data mentah tanpa satu halaman ringkasan rekomendasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Prosedur Tinjauan Sejawat (Peer Review) dan Validasi Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan protokol pemeriksaan independen sebelum dokumen keputusan seleksi atau retrofit dikirimkan ke pemasok maupun manajemen puncak.</p>
  <details>
  <summary><h3>A. Pembentukan Tim Tinjauan Lintas Disiplin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan sudut pandang operasi, keandalan, keselamatan, dan listrik ikut memeriksa sebelum desain dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sudut pandang operasi, keandalan, keselamatan, dan listrik ikut memeriksa sebelum desain dikunci.</p>
  <h4>Poin bahasan</h4><p>Peran masing-masing peninjau: insinyur proses (data fluida), mekanikal (kurva/material), keandalan (riwayat rusak), dan listrik (daya motor/VFD).</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat Tinjauan Desain (Design Review Gate); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) distribusikan dokumen dasar desain minimal 3 hari kerja sebelum rapat, 2) minta tiap peninjau menyerahkan pertanyaan tertulis sebelumnya, 3) pastikan tidak ada satu pun disiplin yang melewatkan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: keterlibatan teknisi pemeliharaan dalam rapat tinjauan berhasil mengungkap bahwa posisi pompa baru akan menghalangi jalur angkat kerek (monorail) sehingga tata letak pipa diubah sebelum pekerjaan konstruksi dimulai. Latihan: sebutkan mengapa insinyur listrik wajib hadir saat mengevaluasi opsi VFD pada pompa besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur manajemen kualitas ISO 9001 perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas cakupan lintas bidang (Bab 1E) dengan kendali mutu nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengunci keputusan pembelian mesin besar hanya dari diskusi satu insinyur proyek tanpa melibatkan pengguna harian.</p>
  </details>
  <details>
  <summary><h3>B. Daftar Periksa Audit Perhitungan Hidrolik dan LCC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mendeteksi kesalahan satuan, asumsi densitas, serta kekeliruan rumus ekonomi pada berkas kalkulasi seleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan satuan, asumsi densitas, serta kekeliruan rumus ekonomi pada berkas kalkulasi seleksi.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan konsistensi satuan SI (m^3/s vs m^3/h, bar vs Pa, kW vs MW), diskon bunga NPV, dan tahun umur proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi ulang: P_hyd = ρ·g·Q·H / 1.000 (kW); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) lakukan uji kewajaran angka (sanity check) dengan hitungan kasar di luar lembar kerja, 2) periksa apakah rumus referensi mengarah ke sel yang tepat, 3) pastikan tarif listrik dan jam operasi sama untuk semua opsi yang dibandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kesalahan satu angka konversi dari m^3/h ke m^3/s pernah membuat perhitungan daya salah hingga 3.600 kali lipat pada draf awal sebelum tertangkap saat peer review. Latihan: lakukan pemeriksaan kewajaran daya hidrolik untuk Q=0,15 m^3/s, H=65 m, dan fluida hidrokarbon ρ=850 kg/m^3 (kunci: 81,3 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas audit keuangan akuntansi eksternal.</p>
  <h4>Keterkaitan</h4><p>Memastikan seluruh rumus Bab 2–4 bebas salah hitung sebelum diteruskan ke vendor.</p>
  <h4>Kesalahan umum</h4><p>Menyalin lembar kerja Excel proyek lama tanpa memeriksa apakah angka densitas dan jam kerja masih tersisa dari kasus sebelumnya.</p>
  </details>
  <details>
  <summary><h3>C. Uji Ketahanan (Stress-Test) Terhadap Skenario Ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa apakah pompa atau kompresor hasil seleksi masih aman jika terjadi start-up dingin, aliran rendah, atau trip satu unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah pompa atau kompresor hasil seleksi masih aman jika terjadi start-up dingin, aliran rendah, atau trip satu unit.</p>
  <h4>Poin bahasan</h4><p>Evaluasi tiga kondisi pinggir: beban minimum kontinu, beban puncak run-out, dan kondisi fluida terberat atau paling encer.</p>
  <h4>Definisi &amp; notasi</h4><p>Q_min ≤ Q_op ≤ Q_max; P_motor ≥ P_runout; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) plot titik skenario terdingin, terpanas, dan aliran terendah di atas kurva vendor, 2) periksa suhu kenaikan cairan pada MCSF dan risiko kavitasi pada Q_max, 3) catat setiap peringatan yang wajib masuk SOP operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa minyak berat yang lancar pada suhu normal 60 °C dapat membuat motor trip seketika saat start-up dingin 25 °C akibat lonjakan viskositas dan torsi poros. Latihan: sebutkan dampak penurunan level tangki hisap hingga batas terendah terhadap margin NPSH.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamika transien lonjakan air (water hammer) skala jaringan penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi verifikasi lembar data vendor (Bab 8B dan 8D).</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi satu titik beban normal dan mengabaikan kondisi gangguan sementara atau start-up.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Catatan Keputusan (Decision Log)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyimpan alasan teknis dan bisnis di balik setiap pemilihan maupun penolakan opsi agar dapat ditelusuri di masa mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan alasan teknis dan bisnis di balik setiap pemilihan maupun penolakan opsi agar dapat ditelusuri di masa mendatang.</p>
  <h4>Poin bahasan</h4><p>Format catatan singkat: opsi yang dievaluasi, asumsi kunci, risiko yang diterima, nama pemberi persetujuan, dan tanggal keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan keputusan teknik (engineering traceability); rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) catat setiap alasan teknis mengapa opsi termurah ditolak, 2) lampirkan bukti perhitungan LCC dan surat balasan klarifikasi vendor, 3) simpan di repositori proyek yang mudah diakses oleh generasi insinyur berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga tahun setelah retrofit, ketika auditor perusahaan mempertanyakan mengapa Pompa B dibeli lebih mahal $13.000 dibanding Pompa A, catatan keputusan langsung membuktikan penghematan LCC sebesar $71.756 dalam 10 tahun. Latihan: sebutkan tiga hal yang wajib tertulis bila tim memilih opsi revamp darurat alih-alih replacement.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum penyimpanan arsip korporat.</p>
  <h4>Keterkaitan</h4><p>Menutup tahap validasi desain sebelum menuju pedoman seleksi standar praktis (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan penolakan vendor kalah tender sehingga sulit menjawab pertanyaan audit internal di kemudian hari.</p>
  </details>
  <details>
  <summary><h3>E. Penutupan Gerbang (Gate Sign-Off) Menuju Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan tidak ada item terbuka kritis sebelum kontrak pembelian ditandatangani atau peralatan lama dibongkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada item terbuka kritis sebelum kontrak pembelian ditandatangani atau peralatan lama dibongkar.</p>
  <h4>Poin bahasan</h4><p>Kriteria lulus gerbang: data proses final, klarifikasi vendor selesai, LCC disetujui, ruang fisik terverifikasi, dan rencana uji FAT/SAT siap.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist Go / No-Go proyek seleksi dan retrofit; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan seluruh tanda tangan persetujuan teknis dari pimpinan disiplin, 2) beri tenggat jelas untuk item minor non-kritis yang masih tersisa, 3) terbitkan perintah kerja eksekusi atau pesanan pembelian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menahan persetujuan pembelian selama dua hari untuk menyelesaikan pertanyaan margin NPSH menyelamatkan proyek dari risiko kavitasi permanen yang nilainya ratusan kali lipat lebih mahal. Latihan: sebutkan satu item kritis yang mutlak harus menunda penerbitan pesanan pembelian jika belum terjawab vendor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas otorisasi batas nilai finansial dewan direksi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi menuju standar alur kerja lengkap di Bab 17–19.</p>
  <h4>Kesalahan umum</h4><p>Menekan tim teknis menyetujui pembelian dengan catatan 'bisa diperbaiki sambil jalan' untuk parameter hidrolik inti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Panduan Praktis Memilih Kelas Mesin dari Data Cepat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pohon keputusan ringkas untuk memetakan parameter debit, head, rasio tekanan, dan sifat fluida ke kandidat jenis pompa atau kompresor yang tepat.</p>
  <details>
  <summary><h3>A. Peta Pemilihan Pompa Sentrifugal Berdasarkan Kecepatan Spesifik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengarahkan pemilihan tipe radial, aliran campuran, atau aksial hanya dari perhitungan cepat N_s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pemilihan tipe radial, aliran campuran, atau aksial hanya dari perhitungan cepat N_s.</p>
  <h4>Poin bahasan</h4><p>Hubungan langsung angka N_s terhadap bentuk geometri impeller, bentuk kurva daya, dan prosedur start-up katup.</p>
  <h4>Definisi &amp; notasi</h4><p>N_s = N · √Q / H^0,75 (rpm, m^3/s, m; dengan H lebih besar dari 0 dan Q tidak negatif); rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) hitung nilai N_s dari Q, H, dan kecepatan putar standar motor listrik (misal 1.480 atau 2.980 rpm pada 50 Hz), 2) jika N_s di bawah 10 pertimbangkan pompa perpindahan positif atau multi-tingkat, 3) pilih radial, mixed, atau aksial sesuai rentang N_s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa proses kilang dengan Q = 0,04 m^3/s, H = 55 m, dan N = 2.950 rpm menghasilkan N_s = 29,2 (tipe sentrifugal radial satu tingkat). Latihan: hitung N_s untuk pompa air bersih Q=0,05 m^3/s, H=40 m, dan N=2.950 rpm (kunci: 41,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pompa jet, pompa vakum cincin cair, maupun pompa elektromagnetik khusus.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan konsep N_s dari Bab 2 menjadi alat bantu meja kerja.</p>
  <h4>Kesalahan umum</h4><p>Memilih jumlah tingkat pompa hanya berdasarkan tebakan katalog tanpa memeriksa apakah N_s per tingkat berada di pita efisiensi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Kapan Memilih Pompa Perpindahan Positif (PD) vs Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan batas aliran kecil, head sangat tinggi, atau viskositas pekat di mana pompa sentrifugal menjadi tidak efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas aliran kecil, head sangat tinggi, atau viskositas pekat di mana pompa sentrifugal menjadi tidak efisien.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pompa roda gigi/ulir/piston terhadap pompa sentrifugal pada fluida kental, kebutuhan dosis akurat, dan head berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi viskositas ν (cSt) pada pompa sentrifugal; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) cek nilai viskositas fluida pada suhu operasi terdingin, 2) periksa apakah tekanan sistem sering berubah namun debit wajib tetap konstan, 3) bila debit sangat kecil dan head tinggi, pertimbangkan pompa PD dengan katup pelepas tekanan (relief valve).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memompa oli pelumas berat berviskositas 300 cSt dengan pompa sentrifugal biasa membuat efisiensi merosot di bawah 30%, sedangkan pompa sekrup (screw pump) mempertahankan aliran stabil dan efisiensi jauh lebih tinggi. Latihan: sebutkan satu perangkat keselamatan wajib yang harus dipasang pada saluran buang pompa PD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain katup check bola dan diafragma pompa dosis mikro.</p>
  <h4>Keterkaitan</h4><p>Melengkapi cabang alternatif seleksi dari Bab 1 dan Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Memasang pompa perpindahan positif tanpa katup pengaman tekanan berlebih sehingga pipa pecah saat katup keluar tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Kompresor: Sentrifugal vs Aksial vs Torak (Reciprocating)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih keluarga kompresor gas berdasarkan rasio tekanan, laju aliran volumetrik, dan variasi berat molekul gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih keluarga kompresor gas berdasarkan rasio tekanan, laju aliran volumetrik, dan variasi berat molekul gas.</p>
  <h4>Poin bahasan</h4><p>Kelebihan kompresor sentrifugal untuk aliran menengah–besar kontinu, aksial untuk debit raksasa rasio rendah, serta torak untuk debit kecil tekanan ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Q volumetrik aktual (ACFM/m^3/h) dan rasio tekanan PR; rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) konversi laju aliran massa menjadi laju aliran volumetrik pada kondisi masuk aktual, 2) tentukan rasio tekanan total yang dibutuhkan, 3) evaluasi apakah komposisi gas sering berubah drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aplikasi pengisian gas CNG bertekanan 250 bar pada debit rendah mutlak lebih cocok menggunakan kompresor torak multi-tingkat dibanding sentrifugal, sedangkan pipa gas alam aliran sangat besar memilih kompresor sentrifugal. Latihan: sebutkan mengapa kompresor aksial jarang dipakai bila pabrik menghadapi variasi aliran harian yang sangat lebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompresor gulir (scroll) atau pendingin domestik skala kecil.</p>
  <h4>Keterkaitan</h4><p>Menyajikan panduan cepat yang melengkapi studi kasus gas Bab 6 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan laju aliran standar (Nm^3/h) secara mentah alih-alih debit aktual pada kondisi tekanan masuk saat memilih kompresor.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Pertimbangan Khusus: Turbin Uap dan Turbin Gas Retrofit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali batasan dasar saat mengevaluasi peningkatan efisiensi penggerak mekanis atau penggantian turbin penggerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali batasan dasar saat mengevaluasi peningkatan efisiensi penggerak mekanis atau penggantian turbin penggerak.</p>
  <h4>Poin bahasan</h4><p>Evaluasi ketersediaan uap sisa proses (back-pressure vs condensing turbine) serta kesesuaian putaran keluar dengan mesin yang digerakkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Steam rate (kg/kWh) dan heat rate (kJ/kWh); rujukan Dixon &amp; Hall (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) identifikasi apakah pabrik memiliki uap berlebih yang dibuang melalui katup penurun tekanan (PRV), 2) nilai peluang mengganti PRV dengan turbin uap penggerak pompa kritis, 3) periksa kebutuhan gearbox dan keandalan pasokan uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti katup penurun tekanan uap jenuh 15 bar ke 4 bar dengan turbin uap back-pressure mampu menghasilkan daya poros untuk pompa proses sambil tetap memenuhi kebutuhan panas uap pabrik. Latihan: sebutkan satu risiko utama jika pasokan uap proses sering terganggu saat start-up pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ruang bakar, material sudu kristal tunggal, maupun pendinginan film turbin gas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan opsi penggerak pada Bab 9–10 dengan peluang integrasi energi pabrik.</p>
  <h4>Kesalahan umum</h4><p>Memasang turbin uap penggerak tunggal tanpa pompa cadangan bermotor listrik saat pasokan boiler sedang pemeliharaan.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Referensi Cepat Dokumen dan Data Minimum Sebelum Tender</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum satu daftar isian standar agar permintaan penawaran (RFQ) ke vendor lengkap sejak pengiriman pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum satu daftar isian standar agar permintaan penawaran (RFQ) ke vendor lengkap sejak pengiriman pertama.</p>
  <h4>Poin bahasan</h4><p>Kelengkapan parameter wajib: fluida, T, P_in, P_out, Q_min/norm/max, NPSH_A, klasifikasi area bahaya, utilitas listrik, dan target umur.</p>
  <h4>Definisi &amp; notasi</h4><p>RFQ = Request for Quotation; daftar periksa pra-tender; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) isi setiap baris lembar spesifikasi dengan angka berbasis data aktual, 2) tandai dengan jelas bagian mana yang wajib diisi vendor, 3) lampirkan sketsa tata letak ruang dan titik sambung pipa yang ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyertakan informasi ketinggian permukaan laut lokasi proyek mencegah vendor salah menghitung tekanan atmosfer lokal saat memeriksa margin NPSH dan rasio tekanan kompresor. Latihan: tambahkan dua parameter lingkungan lokal Indonesia yang wajib diinformasikan kepada vendor luar negeri.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan format standar lembaran data API/ISO resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup sebelum pembahasan manajemen proyek retrofit (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengirim permintaan penawaran dengan informasi suhu ambien default 20 °C untuk pabrik tropis yang suhu siangnya mencapai 36 °C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Perencanaan Eksekusi Lapangan dan Manajemen Transisi Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan langkah taktis menyiapkan pembongkaran unit lama, pemasangan peralatan hasil retrofit, serta menjaga kontinuitas produksi selama masa transisi.</p>
  <details>
  <summary><h3>A. Pengukuran Lapangan Presisi (As-Built Survey) Sebelum Fabrikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan dimensi fondasi, ketinggian poros, dan posisi flensa aktual sesuai gambar proyek sebelum pipa dan baseplate dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan dimensi fondasi, ketinggian poros, dan posisi flensa aktual sesuai gambar proyek sebelum pipa dan baseplate dibuat.</p>
  <h4>Poin bahasan</h4><p>Penggunaan pengukuran ulang lapangan (laser scan atau pita ukur presisi) untuk mencegah ketidakcocokan dimensi saat hari shutdown.</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi jarak flensa (face-to-face) dan centerline pompa; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) bandingkan gambar lama arsip pabrik dengan kondisi fisik aktual, 2) ukur ulang posisi baut angkur, jarak antar flensa, dan ruang bebas di atas pompa, 3) kirim hasil verifikasi final ke bengkel fabrikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: modifikasi pipa kecil bertahun-tahun lalu yang tidak tercatat di gambar lama pernah membuat flensa pompa baru meleset 45 mm sehingga jadwal turnaround molor dua hari penuh. Latihan: sebutkan tiga hal di sekitar mesin yang wajib difoto dan diukur sebelum proyek penggantian dimulai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik survei geodetik atau pemindaian laser 3D tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan persiapan keputusan (Bab 16) dengan eksekusi komisioning (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai gambar konstruksi awal berusia 20 tahun tanpa melakukan pengukuran langsung di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Rencana Kerja Selama Shutdown (Turnaround Execution Plan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun urutan aktivitas harian mulai dari isolasi energi, pembongkaran, pemasangan, pengelasan pipa, hingga pengujian akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan aktivitas harian mulai dari isolasi energi, pembongkaran, pemasangan, pengelasan pipa, hingga pengujian akhir.</p>
  <h4>Poin bahasan</h4><p>Pemisahan aktivitas persiapan awal (pre-turnaround work) dari aktivitas jalur kritis yang hanya bisa dilakukan saat pabrik mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar tugas kritis: LOTO, drain, lift, grout, alignment, flushing, start-up; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) selesaikan sebanyak mungkin perakitan dan fabrikasi pipa jauh sebelum hari shutdown, 2) pastikan alat angkat (crane/hoist) dan tenaga las terverifikasi siap di lokasi, 3) jadwalkan pergantian shift siang-malam untuk pekerjaan jalur kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyambung dan menguji kebocoran spool pipa pengganti di luar lokasi sebelum shutdown memangkas waktu kerja di jalur kritis dari 48 jam menjadi hanya 10 jam. Latihan: sebutkan satu risiko utama jika pengecoran grouting baseplate dijadwalkan terlalu dekat dengan jam start-up pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengelolaan kontrak tenaga kerja pihak ketiga maupun jadwal anggaran shutdown keseluruhan.</p>
  <h4>Keterkaitan</h4><p>Menghindari penundaan outage yang dianalisis secara finansial pada Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk seluruh pekerjaan pembongkaran, pemeriksaan, dan pengelasan baru di dalam hari pertama shutdown tanpa persiapan pra-kerja.</p>
  </details>
  <details>
  <summary><h3>C. Isolasi Keselamatan (LOTO), Pengurasan, dan Pembuangan Fluida</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melindungi pekerja selama pembongkaran pompa atau kompresor dari energi mekanis, listrik, tekanan, serta fluida berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi pekerja selama pembongkaran pompa atau kompresor dari energi mekanis, listrik, tekanan, serta fluida berbahaya.</p>
  <h4>Poin bahasan</h4><p>Verifikasi isolasi nol energi (zero energy state) pada katup proses, saluran uap/oli bantu, dan pemutus arus listrik motor.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = Lockout/Tagout; uji bebas tekanan dan suhu aman; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tutup dan kunci seluruh katup hisap/buang serta pasang pelat buta (blind flange/spade) bila perlu, 2) kuras dan bilas fluida panas, korosif, atau mudah terbakar, 3) verifikasi pelepasan daya motor di panel listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup isolasi tua yang bocor halus dapat kembali mengisi tekanan casing saat pekerja sedang melepas baut penutup; pemasangan pelat buta memastikan isolasi fisik mutlak. Latihan: sebutkan dua jenis energi tersimpan selain listrik yang wajib dikendalikan sebelum melepas kopling kompresor.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan SOP K3 dan izin kerja resmi (Permit to Work) masing-masing pabrik.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan aspek keselamatan lapangan dari Bab 11E dan Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hanya pada tombol berhenti di panel kendali lokal sebagai bukti aman untuk membongkar mesin.</p>
  </details>
  <details>
  <summary><h3>D. Rencana Kontinjensi Jika Peralatan Baru Terlambat atau Gagal Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyiapkan skema cadangan agar produksi tetap berjalan apabila unit retrofit menemui hambatan tak terduga saat pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan skema cadangan agar produksi tetap berjalan apabila unit retrofit menemui hambatan tak terduga saat pemasangan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan unit lama sebagai cadangan darurat, pompa sewa sementara, atau mode operasi kapasitas parsial sementara.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pemulihan darurat (fallback time) vs biaya kehilangan produksi; rujukan Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) jangan membongkar total unit lama sebelum unit pengganti lolos pemeriksaan kedatangan dan kelengkapan, 2) identifikasi batas waktu (point of no return) untuk kembali ke mesin lama bila terjadi kendala, 3) simpan nomor kontak darurat teknisi OEM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjaga pompa lama tetap terpasang dan hanya melepas sambungan saat pompa baru sudah berada tepat di sebelah pondasi memungkinkan pengembalian cepat bila ditemukan kerusakan segel akibat pengiriman. Latihan: sebutkan kriteria jelas yang membuat tim memutuskan membatalkan penggantian sementara selama shutdown.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perlindungan asuransi kerusakan proyek konstruksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi mitigasi risiko jadwal (Bab 7C) dengan tindakan operasional lapangan.</p>
  <h4>Kesalahan umum</h4><p>Memotong pipa dan membuang pompa lama sebelum barang baru tiba dan diperiksa kondisinya di gudang proyek.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Pasca-Proyek (Lessons Learned) dan Audit Manfaat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan biaya aktual, jadwal, serta penghematan listrik nyata beberapa bulan setelah proyek selesai beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya aktual, jadwal, serta penghematan listrik nyata beberapa bulan setelah proyek selesai beroperasi.</p>
  <h4>Poin bahasan</h4><p>Dokumentasi selisih antara estimasi LCC awal terhadap kenyataan operasi 6–12 bulan pertama untuk memperbaiki standar proyek berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Realisasi SPP dan efisiensi aktual vs baseline pra-retrofit; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) kumpulkan data meteran listrik, tagihan perawatan, dan catatan downtime setelah 6 bulan operasi stabil, 2) bandingkan dengan target proposal awal, 3) adakan rapat evaluasi singkat untuk mencatat hal yang berhasil dan yang harus diperbaiki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: evaluasi pasca-proyek pada retrofit VFD menara pendingin mengungkap penghematan aktual 12% lebih tinggi dari perkiraan awal karena suhu malam rata-rata lebih rendah; data ini memperkuat persetujuan anggaran retrofit serupa di unit pabrik lain. Latihan: sebutkan dua keuntungan mempublikasikan laporan keberhasilan proyek efisiensi energi kepada manajemen.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses audit pajak insentif energi pemerintah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil lapangan dengan sintesis akhir buku pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengukuran verifikasi penghematan setelah proyek selesai sehingga manfaat ekonomi tidak pernah terbukti di pembukuan pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Akhir, Peta Kompetensi, dan Arah Pengembangan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh alur kerja seleksi dan retrofit turbomachinery dari evaluasi kebutuhan awal hingga pembuktian manfaat pasca-proyek.</p>
  <details>
  <summary><h3>A. Integrasi Menyeluruh: Dari Data Proses hingga Keputusan LCC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatukan seluruh langkah metodologi dari Bab 1 sampai Bab 18 menjadi satu siklus rekayasa terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh langkah metodologi dari Bab 1 sampai Bab 18 menjadi satu siklus rekayasa terpadu.</p>
  <h4>Poin bahasan</h4><p>Urutan terpadu: validasi baseline → N_s &amp; pemilihan kelas → evaluasi opsi revamp/trim/VFD/replace → LCC &amp; NPV → review vendor → komisioning → audit manfaat.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus penuh manajemen aset turbomachinery; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan diagram alur seleksi di setiap proyek baru agar tidak ada tahap yang terlewat, 2) pastikan setiap langkah didukung bukti terukur bukan opini, 3) simpan seluruh berkas perhitungan dan hasil uji secara terpusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang insinyur dapat menelusuri proyek pompa air umpan mulai dari penetapan kebutuhan debit, perhitungan N_s = 23,6, evaluasi VFD pada beban 75%, review kurva vendor, hingga uji SAT yang mengonfirmasi penghematan energi. Latihan: susun kembali urutan lima keputusan terpenting dalam proyek retrofit pompa berdaya besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambahkan studi kasus baru atau perhitungan baru di luar lingkup Bab 1–18.</p>
  <h4>Keterkaitan</h4><p>Merangkum benang merah seluruh buku tanpa mengulang derivasi rinci.</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke negosiasi harga pemasok tanpa melewati validasi baseline dan evaluasi LCC.</p>
  </details>
  <details>
  <summary><h3>B. Ringkasan Perbandingan Kunci Empat Studi Kasus Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan pelajaran utama dari kasus BFP PLTU, kompresor gas pipa, fasilitas LNG, dan sirkulasi air pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pelajaran utama dari kasus BFP PLTU, kompresor gas pipa, fasilitas LNG, dan sirkulasi air pendingin.</p>
  <h4>Poin bahasan</h4><p>Persamaan dan perbedaan penekanan teknis: tekanan tinggi &amp; wear ring (BFP), penurunan tekanan sumur (gas), ketangguhan material kriogenik (LNG), dan optimasi VFD sistem (CW).</p>
  <h4>Definisi &amp; notasi</h4><p>Pola umum pemilihan mesin lintas sektor; rujukan Dixon &amp; Hall (2013) &amp; Gülich (2020).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) petakan risiko nomor satu dari setiap sektor industri, 2) tandai metode hemat energi paling efektif di masing-masing aplikasi, 3) cocokkan strategi tersebut dengan jenis pabrik tempat pembaca bekerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meski sektornya sangat berbeda, keempat studi kasus membuktikan satu pola sama—biaya energi dan keandalan jangka panjang selalu jauh melampaui selisih harga beli awal unit. Latihan: sebutkan perbedaan prioritas desain terbesar antara pompa air umpan PLTU dan pompa air pendingin CW.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aplikasi turbomachinery dirgantara atau turbin angin skala besar.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil pembelajaran Bab 9–12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan solusi sukses satu industri secara membabi buta ke industri lain tanpa menyesuaikan sifat fluida dan profil beban.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Referensi Inti dan Panduan Pendalaman Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan peta rujukan tepercaya bagi pembaca yang ingin mendalami hidrolik lanjut, rotordinamika, atau standar uji industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan peta rujukan tepercaya bagi pembaca yang ingin mendalami hidrolik lanjut, rotordinamika, atau standar uji industri.</p>
  <h4>Poin bahasan</h4><p>Peran masing-masing buku rujukan utama: Karassik et al. (2008) untuk praktik pompa dan LCC, Dixon &amp; Hall (2013) untuk termodinamika turbomachinery, serta Gülich (2020) untuk hidrolik pompa sentrifugal.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar pustaka terverifikasi (edisi dan ISBN); lihat bagian Peta Sumber Primer &amp; Daftar Pustaka di awal berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) gunakan Karassik et al. (2008) saat memerlukan panduan praktis instalasi dan operasi pompa, 2) rujuk Dixon &amp; Hall (2013) untuk penurunan head politropik kompresor dan turbin, 3) rujuk Gülich (2020) untuk detail kavitasi dan gaya aksial impeller.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika harus memeriksa rumus koreksi viskositas atau batas keausan celah cincin aus secara mendetail, pembaca dapat langsung merujuk bab relevan pada Gülich (2020) atau Karassik et al. (2008). Latihan: tentukan buku rujukan mana yang paling tepat bila Anda ingin menghitung efisiensi politropik kompresor gas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan dokumen standar resmi berbayar terbaru dari organisasi API, ASME, atau ISO.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembaca ke sumber primer otoritatif yang dipakai di seluruh blueprint.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan brosur promosi pemasok tunggal sebagai satu-satunya referensi desain rekayasa.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Rumpun Ilmu Berikutnya: Material dan Metalurgi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengarahkan pembaca menuju pemahaman lebih dalam tentang perilaku korosi, ketangguhan impak, dan paduan logam yang muncul pada studi kasus mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca menuju pemahaman lebih dalam tentang perilaku korosi, ketangguhan impak, dan paduan logam yang muncul pada studi kasus mesin.</p>
  <h4>Poin bahasan</h4><p>Kaitan langsung kebutuhan material bagian basah pompa dan baja kriogenik LNG terhadap kajian dasar struktur kristal, korosi, dan seleksi material di bidang teknik mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi rumpun: Turbin, Pompa, dan Kompresor → Material dan Metalurgi; rujukan Callister &amp; Rethwisch (2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) tinjau ulang temuan korosi galvanik (Bab 8C) dan patah getas kriogenik (Bab 11B), 2) lanjutkan pembacaan ke seri buku Ilmu dan Rekayasa Material untuk memahami mekanisme mikro di balik seleksi logam, 3) integrasikan pengetahuan material ke dalam keputusan keandalan aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memahami diagram fase dan mekanisme pengerasan logam membantu insinyur mesin menilai mengapa baja tahan karat dupleks atau paduan austenitik jauh lebih andal pada air laut maupun LNG dibanding baja karbon standar. Latihan: sebutkan dua sifat mekanik material yang paling sering menentukan keamanan casing pompa bertekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori struktur atom atau pengujian korosi laboratorium secara rinci di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan penutup rumpun Turbin, Pompa, dan Kompresor dengan rumpun berikutnya pada Master Tracker Bidang 02.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan tabel kode material sebagai daftar hafalan tanpa memahami kondisi lingkungan yang dapat memicu kegagalan logam.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Diri Pembaca dan Rencana Tindakan 30 Hari</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mendorong penerapan langsung metode seleksi dan audit energi pada satu aset nyata di tempat kerja atau proyek studi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendorong penerapan langsung metode seleksi dan audit energi pada satu aset nyata di tempat kerja atau proyek studi.</p>
  <h4>Poin bahasan</h4><p>Langkah konkret mingguan: inventarisasi motor besar, pengambilan baseline tekanan/arus, perhitungan LCC sederhana, dan penyusunan memo satu halaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Rencana aksi 30 hari insinyur turbomachinery; rujukan Karassik et al. (2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1) minggu 1: pilih 1 pompa atau kipas berdaya besar yang tampak tercekik katup, 2) minggu 2: rekam data Q, P, arus, dan jam kerja, 3) minggu 3: hitung potensi trimming atau VFD dan LCC 10 tahun, 4) minggu 4: susun ringkasan rekomendasi satu halaman untuk tinjauan sejawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menerapkan proyek percontohan kecil pada satu pompa 75 kW di minggu pertama jauh lebih efektif membangun kompetensi rekayasa dibanding sekadar membaca teori tanpa menyentuh data operasi nyata. Latihan: identifikasi satu mesin di lingkungan sekitar Anda yang paling berpotensi hemat listrik bila ditinjau ulang titik operasinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjadi syarat sertifikasi profesi resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan belajar dari Bab 1 sampai Bab 19 dengan tindakan terukur.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada pemahaman konseptual di atas kertas tanpa pernah mempraktikkan audit data operasi dan perhitungan LCC secara nyata.</p>
  </details>
</details>
