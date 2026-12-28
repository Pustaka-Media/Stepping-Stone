<h1>Studi Kasus Pemesinan: Cetakan dan Komponen Presisi</h1>

<h2>Daftar Bab Buku 82</h2>

<p><strong>Batas Cakupan:</strong> Studi kasus terintegrasi: pembuatan cetakan injeksi sederhana (cor cavity → CNC finishing → EDM → fitting → trial); komponen presisi (spool valve, jig, gauge); rantai outsourcing di Indonesia (die shop, job shop CNC); metrologi produk (→ Buku 28 (Teknik Produksi dan Manufaktur) di cabang ini); biaya dan waktu versus pola luar negeri; lessons learned; penutup cabang Teknik Produksi dan Manufaktur. TIDAK membahas desain cetakan penuh (milik Buku 40 — Studi Kasus Pengecoran dan Pembentukan: Komponen Otomotif (Teknik Produksi dan Manufaktur)), tidak membahas bisnis jasa machining (di luar 12 bidang: manajemen dan ekonomi industri), dan tidak membahas mikro-machining dan nano (belum dialokasikan — kandidat buku baru)</p>

<p><strong>Catatan Umum:</strong> Blueprint ini disusun dengan 19 bab dan 97 subbab terverifikasi, menggunakan angka perhitungan teruji Python serta 6 rujukan primer/standar internasional ([S-1]–[S-6]). Seluruh subbab mengikuti urutan delapan label Brief standar.</p>

<details>
<summary><h2>Bab 1: Kerangka Studi Kasus dan Peta Rantai Pembuatan Cetakan &amp; Komponen Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan alur kerja terintegrasi dari desain menuju trial untuk tiga objek utama—cetakan injeksi sederhana, spool valve, serta jig dan gauge—sekaligus menegaskan posisi buku sebagai penutup cabang Teknik Produksi dan Manufaktur dan batasannya terhadap Buku 40 serta bisnis jasa machining.</p>
  <details>
  <summary><h3>A. Posisi Buku sebagai Penutup Cabang Teknik Produksi dan Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan seluruh kompetensi pemesinan konvensional, CNC, dan non-tradisional ke dalam proyek rekayasa nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keterkaitan lintas buku di cabang Teknik Produksi dan Manufaktur serta merumuskan alur keputusan proyek pemesinan terintegrasi.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi Buku 82 sebagai penutup cabang; integrasi pemesinan CNC, gerinda presisi, Sinker EDM, dan metrologi produk; pembedaan objek cetakan injeksi versus komponen otomotif Buku 40; alur serah-terima teknis dari gambar kerja ke laporan uji fungsi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai produksi (process chain), cetakan injeksi (injection mold), komponen presisi, DFM (Design for Manufacturing), KPI teknis (mutu, biaya, waktu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemetaan dilakukan melalui diagram blok urutan operasi: pra-proses (gambar dan DFM) → roughing CNC → perlakuan panas → finishing CNC → EDM → fitting/polishing → inspeksi CMM → trial T0/T1 [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek housing ABS 120,00 × 80,00 mm membutuhkan 7 tahapan utama dengan 3 titik inspeksi wajib sebelum perakitan uji. Latihan: susun diagram alir proses serupa untuk sebuah insert inti baja P20 berdimensi 60 × 40 × 30 mm lengkap dengan titik inspeksi WIP.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada integrasi proses pemesinan; tidak mengulang teori dasar pemotongan logam dari buku awal cabang dan tidak membahas desain cetakan penuh (milik Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk menuju Bab 2 (spesifikasi produk & susut) serta terhubung ke Buku 81 (EDM) dan Buku 28 (metrologi produk).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pemrograman CAM sebelum menuntaskan tinjauan DFM dan kesepakatan datum lintas operasi.</p>
  </details>
  <details>
  <summary><h3>B. Alur Terintegrasi Pembuatan Cetakan Injeksi Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan urutan teknis cor cavity hingga uji coba cetak T0/T1 secara realistis di bengkel perkakas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan masukan, keluaran, dan kriteria lolos setiap tahap pada alur cor cavity → CNC finishing → EDM → fitting → trial.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap pra-pemesinan blok baja dan datum WCS; roughing CNC stok seragam; heat treatment dan pelepasan tegangan; hard milling finishing; Sinker EDM sudut tajam; fitting, spotting, polishing, dan trial T0/T1 [S-1][S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Core, cavity, parting line (PL), stok finishing ($a_s$), overcut EDM ($g$), T0/T1 (trial awal dan verifikasi perbaikan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lolos berurutan: (1) deviasi stok pra-HT $\pm 0{,}20\text{ mm}$; (2) deviasi datum pasca-HT $< 0{,}03\text{ mm}$; (3) scallop finishing $h \le 2{,}0\ \mu\text{m}$; (4) kontak spotting PL $> 90\%$ [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rongga housing 120,720 mm dipotong roughing menyisakan stok 0,25 mm/sisi sebelum hardening, lalu difinishing ke ukuran akhir dikompensasi susut. Latihan: tentukan gerbang kualitas dan dokumen serah-terima untuk transisi tahap CNC finishing ke Sinker EDM.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup cetakan injeksi rongga tunggal sederhana; tidak membahas sistem hot runner multi-kavitas kompleks atau analisis reologi CFD lanjutan (Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan urutan bab teknis Bab 2 sampai Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan tahap verifikasi stok sisa setelah roughing sehingga pahat finishing patah akibat beban potong berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Pemilahan Batas Cakupan terhadap Buku 40 dan Bisnis Jasa Machining</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan demarkasi tegas agar buku ini tidak tumpang tindih dengan desain cetakan penuh maupun ekonomi industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan analisis biaya teknis dan rekayasa proses dari manajemen bisnis jasa machining serta desain cetakan penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang lingkup desain penuh vs eksekusi pemesinan; pembedaan kalkulasi jam mesin/TCO teknis dari strategi pemasaran job shop; identifikasi topik mikro/nano-machining sebagai kandidat buku terpisah; peta serah-terima ke Buku 28 untuk metrologi lanjut (berdasarkan batas [S-1], [S-2], dan [S-4]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan (scope boundary), TCO teknis (Total Cost of Ownership), biaya langsung jam mesin, out-of-scope.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks triase keputusan: (a) bila menyangkut geometri/kekuatan cetakan injeksi penuh → Buku 40; (b) bila menyangkut tarif jual, pemasaran, atau arus kas bisnis → di luar 12 bidang; (c) bila menyangkut fitur $< 10\ \mu\text{m}$ atau nano → di luar cakupan buku ini [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhitungan biaya langsung CNC 5,25 menit roughing termasuk dalam buku ini, sedangkan strategi diskon kontrak tahunan job shop tidak dibahas. Latihan: klasifikasikan 6 aktivitas proyek cetakan ke dalam kategori dalam-cakupan atau luar-cakupan beserta alasan teknisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen komersial bengkel, negosiasi kontrak hukum, maupun mikro-machining presisi ultra.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan bersama Bab 14 (biaya teknis) dan Bab 19 (sintesis cakupan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan estimasi jam mesin teknis dengan margin laba penjualan jasa tanpa pemisahan yang jelas.</p>
  </details>
  <details>
  <summary><h3>D. Definisi KPI Mutu, Biaya Teknis, dan Waktu Siklus Proyek</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan indikator terukur untuk mengevaluasi keberhasilan proyek cetakan dan komponen presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan target KPI numerik yang dapat diaudit pada fase pemesinan hingga trial pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Metrik mutu dimensi ($C_p$, $C_{pk}$, tingkat lolos FAI); metrik waktu siklus (lead time total, proporsi antrean WIP vs waktu potong aktual); metrik biaya teknis (jam mesin, elektroda, rework); target keandalan serah-terima T1 [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FAI (First Article Inspection), WIP (Work In Process), $t_{\text{lead}}$ (minggu), rasio rework $R_{\text{rw}}$ (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan rasio nilai tambah waktu: $\eta_t = \frac{\sum t_{\text{cut}} + t_{\text{fit}}}{t_{\text{lead}}} \times 100\%$. Evaluasi rework: $R_{\text{rw}} = \frac{C_{\text{rw}}}{C_{\text{total}}} \times 100\%$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek cetakan lokal berdurasi 6 minggu (1.008 jam kalender) dengan waktu pemesinan + fitting aktual 145 jam memiliki $\eta_t = 14{,}4\%$, sisanya didominasi antrean dan heat treatment. Latihan: hitung dampak keterlambatan rework 10 jam EDM terhadap persentase rework bila biaya dasar Rp 95 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada KPI rekayasa proyek tunggal; tidak membahas akuntansi biaya korporat atau Balanced Scorecard.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi perbandingan lokal vs impor pada Bab 14 dan lessons learned pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau tanggal kirim akhir tanpa melacak penundaan antar-operasi WIP seperti heat treatment atau antrean EDM.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi DFM, BOM Teknis, dan Struktur Kode Revisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan fondasi paket data teknik yang bersih sebelum pemesanan baja dan pemrograman CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar periksa DFM dan BOM teknis lengkap untuk cetakan injeksi sederhana dan komponen presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi model 3D STEP/IGES dan gambar 2D GD&T; BOM blok baja, mold base, pin ejektor, bushing, elektroda; skema penomoran revisi (Rev 00, Rev 01); penunjukan datum utama A-B-C untuk semua bengkel [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DFM, BOM (Bill of Materials), datum primer (A-B-C), Rev (revisi gambar), steel-safe.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rilis paket awal: (1) kunci nomor revisi gambar; (2) periksa sudut draft minimum $\ge 1^{\circ}$ untuk permukaan tekstur; (3) cantumkan toleransi umum ISO 2768-1; (4) terbitkan BOM terpisah untuk baja inti-rongga dan komponen standar [S-1][S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing ABS dengan dinding 2,5 mm dan rusuk dalam 1,5 mm diberi tanda khusus steel-safe agar rongga dapat ditambah sedikit baja bila trial menunjukkan dimensi kurang. Latihan: lengkapi tabel BOM untuk 1 set core-cavity P20 dan 2 elektroda tembaga.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesiapan data manufaktur; tidak mencakup simulasi pengisian plastik penuh (Milik Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan pengendalian ECN pada Bab 15 dan paket RFQ vendor lokal pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim file CAD mentah tanpa gambar 2D bertoleransi dan tanpa penandaan revisi resmi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Spesifikasi Produk, Material Baja Cetakan, dan Kompensasi Susut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan persyaratan fungsional housing ABS 120,00 × 80,00 mm menjadi dimensi rongga baja terkompensasi susut, memilih baja perkakas yang tepat, serta menghitung gaya cekam cetakan awal sebelum proses pemesinan dimulai.</p>
  <details>
  <summary><h3>A. Interpretasi Gambar Produk ABS Menurut ISO 20457 / DIN 16742</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan toleransi fungsional komponen plastik dengan batas manufaktur yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kelas toleransi yang relevan untuk dimensi produk ABS berdasarkan standar ISO 20457 / DIN 16742.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik kekakuan polimer dan pengaruh penyusutan anisotropik; konversi toleransi asimetris menjadi titik tengah simetris; kondisi pengkondisian uji ($23\ ^\circ\text{C} \pm 2\text{ K}$, RH $50\% \pm 10\%$); pembedaan toleransi langsung dan tidak langsung [S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO 20457 / DIN 16742, $C$ (tolerance center), $T$ (lebar toleransi), dimensi DP (distance dimension).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi toleransi asimetris $L_{-a}^{+b}$ ke bentuk simetris: $C = L + \frac{b-a}{2}$ dan $T_{\pm} = \pm \frac{b+a}{2}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ukuran luar $120{,}00_{-0{,}40}^{+0{,}00}\text{ mm}$ diubah menjadi target tengah $119{,}80 \pm 0{,}20\text{ mm}$ agar margin penyusutan optimal. Latihan: konversikan dimensi lebar $80{,}00_{-0{,}00}^{+0{,}30}\text{ mm}$ ke format simetris pusat toleransi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan standar toleransi part plastik untuk penetapan target dimensi cetakan; tidak membahas kimia polimerisasi ABS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan susut pada Subbab 2.C dan evaluasi T0 pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan toleransi pemesinan logam ISO 2768-f secara mentah pada gambar komponen plastik tanpa memperhitungkan susut dan warpage.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Baja Perkakas P20, H13, dan S136 serta Kondisi Awal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan material baja cetakan berdasarkan volume produksi, korosivitas resin, dan target poles.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih baja perkakas yang sesuai antara P20, H13, dan S136 berdasarkan kekerasan, kemampuan poles, dan kestabilan perlakuan panas.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan baja pra-keras P20 (28–32 HRC), baja kerja panas/ketangguhan tinggi H13 (48–52 HRC), dan baja tahan karat poles cermin S136 (48–52 HRC); pertimbangan mampu mesin dan mampu EDM; spesifikasi sertifikat uji material (mill certificate) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P20, H13, S136, kekerasan Rockwell C (HRC), mampu poles (polishability), koefisien muai termal $\alpha$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi 4 langkah: (1) periksa korosivitas resin (PVC/flame-retardant → S136); (2) periksa target volume dan umur pakai (tinggi → H13/S136 hardening); (3) periksa tingkat poles kosmetik; (4) verifikasi ketersediaan ukuran blok standar di pemasok lokal [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing ABS volume menengah tanpa aditif korosif dapat menggunakan P20 untuk prototipe/seri awal atau S136/H13 untuk produksi panjang poles tinggi. Latihan: pilih baja paling tepat untuk insert inti rusuk tipis yang membutuhkan ketahanan aus tinggi dan permukaan halus.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi baja cetakan injeksi sederhana; tidak membahas metalurgi pengecoran baja atau pembuatan baja di pabrik peleburan.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari parameter roughing (Bab 3) dan perlakuan panas stabilisasi (Bab 4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih baja P20 untuk produksi tinggi dengan resin berisi serat kaca sehingga dinding rongga cepat tererosi.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Kompensasi Susut dan Ekspansi Termal Baja Cetakan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran rongga baja aktual yang akurat dengan mempertimbangkan susut plastik dan suhu operasi cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi rongga baja terkompensasi susut serta memeriksa pergeseran dimensi akibat kenaikan suhu kerja cetakan.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor susut linier ABS ($S = 0{,}006\text{ mm/mm}$); perbedaan susut arah aliran dan melintang; ekspansi termal baja cetakan ($\alpha = 11{,}5 \times 10^{-6}\text{ /K}$) pada $\Delta T = 40\text{ K}$ ($60\ ^\circ\text{C}$ vs $20\ ^\circ\text{C}$); pemeriksaan keamanan steel-safe [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L_{\text{part}}$ (mm), $S$ (mm/mm), $L_{\text{cav}}$ (mm), $\alpha$ ($\text{K}^{-1}$), $\Delta L_{\text{mold}}$ (mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kompensasi susut: $L_{\text{cav}} = L_{\text{part}}(1 + S)$. Cek muai baja: $\Delta L_{\text{mold}} = L_{\text{cav}}\,\alpha\,\Delta T$ [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: untuk $L_{\text{part}} = 120{,}00\text{ mm}$ dan $S = 0{,}006$, diperoleh $L_{\text{cav}} = 120{,}720\text{ mm}$. Pada $\Delta T = 40\text{ K}$, $\Delta L_{\text{mold}} = 120{,}720 \times 11{,}5\times 10^{-6} \times 40 = 0{,}0555\text{ mm}$. Latihan: hitung $L_{\text{cav}}$ dan $\Delta L_{\text{mold}}$ untuk dimensi lebar $80{,}00\text{ mm}$ dengan parameter sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan susut linier isotropik untuk estimasi awal cetakan sederhana; tidak menggantikan simulasi warpage anisotropik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Angka $120{,}720\text{ mm}$ menjadi acuan pemrograman CAM pada Bab 3–5 dan inspeksi CMM pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $L_{\text{cav}} = L_{\text{part}}/(1 - S)$ tanpa konsistensi referensi pemasok resin, atau lupa memeriksa efek muai termal blok baja saat operasi.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Gaya Cekam Cetakan dan Kekakuan Pelat Pendukung</h3></summary>
  <p><strong>Catatan:</strong> Memastikan cetakan sesuai dengan kapasitas tonase mesin injeksi yang direncanakan untuk trial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya cekam minimum berdasarkan luas proyeksi rongga dan tekanan kavitas tipikal.</p>
  <h4>Poin bahasan</h4>
  <p>Luas proyeksi housing $120 \times 80\text{ mm}$; tekanan kavitas rata-rata $P_{\text{cav}} = 45\text{ MPa}$; faktor keamanan mesin 1,15–1,25; risiko defleksi pelat dan flash pada parting line [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A_{\text{proj}}$ ($\text{m}^2$), $P_{\text{cav}}$ (MPa), $F_{\text{clamp}}$ (kN / tonf).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gaya cekam teoretis: $F_{\text{clamp}} = A_{\text{proj}} \cdot P_{\text{cav}}$ [S-1]. Konversi ke tonf: $F_{\text{tonf}} = F_{\text{kN}} / 9{,}81$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: $A_{\text{proj}} = 0{,}120 \times 0{,}080 = 0{,}0096\text{ m}^2$ dan $P_{\text{cav}} = 45\text{ MPa}$ menghasilkan $F_{\text{clamp}} = 432{,}0\text{ kN}$ ($44{,}0\text{ tonf}$). Dengan faktor keamanan 1,2, pilih mesin minimal ~55–60 tonf. Latihan: hitung ulang gaya cekam bila area runner menambah proyeksi sebesar $800\text{ mm}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi awal untuk verifikasi kompatibilitas mesin trial; tidak mencakup analisis elemen hingga (FEA) defleksi pelat mold base (Milik Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kesiapan trial T0 pada Bab 8 dan penentuan ketebalan blok baja pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih mesin injeksi tepat di batas gaya cekam teoretis tanpa faktor keamanan sehingga timbul cacat flash pada T0.</p>
  </details>
  <details>
  <summary><h3>E. Klasifikasi Permukaan Kritis Kosmetik, Fungsional, dan Shut-Off</h3></summary>
  <p><strong>Catatan:</strong> Memetakan prioritas mutu permukaan agar alokasi jam CNC finishing, EDM, dan polishing efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan setiap wajah rongga cetakan ke kategori kosmetik, fungsional, atau non-kritis beserta target kekasarannya.</p>
  <h4>Poin bahasan</h4>
  <p>Permukaan kosmetik luar (SPI A/B atau VDI tertentu); permukaan fungsional dudukan/snap-fit; bidang shut-off kritis terhadap flash; penentuan area bebas CNC yang dialihkan ke Sinker EDM [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grade SPI, standar tekstur VDI 3400, shut-off, $R_a$ ($\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks alokasi: (1) area optik/kilap → CNC finishing $h \le 2\ \mu\text{m}$ + polishing bertahap; (2) rusuk dalam rasio aspek tinggi → Sinker EDM halus + polishing ringan; (3) permukaan luar tersembunyi → bekas pahat finishing teratur atau VDI 24–27.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan atas housing ABS diklasifikasikan kosmetik tinggi ($R_a < 0{,}1\ \mu\text{m}$ pasca-poles), sedangkan sisi dalam bawah cukup hasil CNC/EDM ($R_a \approx 0{,}8\text{–}1{,}6\ \mu\text{m}$). Latihan: buat peta zona kekasaran untuk 4 sisi insert cavity dengan 1 rusuk dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menetapkan target permukaan untuk operasi pemesinan dan fitting; tidak mencakup proses pelapisan PVD/krom dekoratif lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan pemilihan ball-nose pada Bab 5 dan spesifikasi elektroda EDM pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memoles seluruh permukaan cetakan hingga grade cermin padahal bagian tersebut tersembunyi, sehingga memboroskan biaya dan jam kerja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pembuatan Blok Inti-Rongga Awal dan Strategi Roughing CNC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan persiapan blok baja mentah, penetapan datum WCS yang tahan terhadap pemindahan antar-mesin, serta eksekusi roughing CNC pocket berproduktivitas tinggi dengan kalkulasi MRR dan pengendalian chip.</p>
  <details>
  <summary><h3>A. Penyiapan Datum WCS dan Penjangkaran Nol-Titik (Zero-Point)</h3></summary>
  <p><strong>Catatan:</strong> Membangun sistem referensi koordinat tunggal yang dapat direproduksi antara mesin CNC, EDM, dan CMM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan datum A-B-C blok baja dan menggunakan sistem klem nol-titik untuk menjaga pengulangan posisi.</p>
  <h4>Poin bahasan</h4>
  <p>Squaring keenam sisi blok baja (tegak lurus dan sejajar); penentuan sudut datum atau lubang dowel referensi; penggunaan zero-point pallet agar waktu set-up turun dan akurasi terjaga antar-mesin [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WCS (Work Coordinate System), G54–G59, pengulangan posisi (repeatability, $\pm\ \mu\text{m}$), squaring.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) face milling dan penggerindaan referensi bawah serta dua sisi tegak lurus; (2) ukur tegak lurus dengan dial indicator ($\le 0{,}015\text{ mm/100 mm}$); (3) tandai sisi datum dengan stamp permanen di area non-kritis; (4) kunci offset pada pallet zero-point [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: blok cavity 200 × 160 × 70 mm di-square hingga ketegaklurusan 0,012 mm/100 mm dan dipasang pada pallet nol-titik berakurasi pengulangan 0,005 mm. Latihan: identifikasi potensi pergeseran sumbu bila hanya memakai ragum standar tanpa stop-pin.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penjangkaran blok cetakan; tidak membahas perancangan fixture komponen produksi (dibahas di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi datum pasca-heat treatment (Bab 4) dan verifikasi CMM (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan tepi blok kasar gergaji sebagai datum pemrograman G54 sehingga posisi rongga miring terhadap mold base.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Pahat Karbida dan Lintasan Roughing Pocket Adaptif</h3></summary>
  <p><strong>Catatan:</strong> Menentukan geometri end mill dan strategi CAM untuk membuang volume material besar secara stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pahat karbida yang sesuai serta merancang jalur pahat adaptive clearing untuk pocket 120 × 80 × 35 mm.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan pahat flat end mill, bull-nose bertadius sudut, dan insert indexable; konsep sudut libat konstan (constant engagement) untuk mencegah kejut termal dan getaran chatter; pembuangan material bertingkat (step-down) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$D$ (mm), $a_p$ (kedalaman aksial, mm), $a_e$ (kedalaman radial, mm), radius sudut $r_\varepsilon$, chatter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis roughing baja perkakas lunak: $a_e = 0{,}5\text{–}0{,}65 D$ (slotting penuh dihindari pada adaptive), $a_p = 0{,}25\text{–}1{,}0 D$ tergantung stabilitas spindle, stok sisa seragam $a_s = 0{,}25\text{–}0{,}40\text{ mm}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pocket $120 \times 80 \times 35\text{ mm}$ dikerjakan dengan end mill karbida $D = 16\text{ mm}$ ($a_p = 4\text{ mm}$, $a_e = 10\text{ mm}$), menyisakan stok finishing 0,30 mm pada dinding dan lantai. Latihan: tentukan penyesuaian parameter bila sudut dalam pocket memiliki radius $R = 6\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada roughing 3-sumbu baja cetakan; tidak mencakup pemrograman makro CNC khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan stok seragam untuk tahap semi-finishing pasca-hardening di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan end mill sudut tajam untuk roughing berat sehingga ujung mata potong langsung gompal (chipping).</p>
  </details>
  <details>
  <summary><h3>C. Kalkulasi MRR dan Estimasi Waktu Siklus Roughing CNC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju pembuangan material dan waktu potong aktual sebagai basis penjadwalan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MRR ($\text{cm}^3/\text{min}$) dan waktu potong bersih pocket berdasarkan parameter pemotongan terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan volume rongga dengan parameter $a_p$, $a_e$, dan gerak makan $v_f$; perbedaan waktu potong bersih vs waktu siklus total termasuk rapid traverse dan penggantian pahat [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V_{\text{pocket}}$ ($\text{cm}^3$), MRR ($\text{cm}^3/\text{min}$), $v_f$ (mm/min), $t_{\text{rough}}$ (menit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus dasar: $\text{MRR} = \frac{a_p \cdot a_e \cdot v_f}{1000}$ dan $t_{\text{rough}} = \frac{V_{\text{pocket}}}{\text{MRR}}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: $V_{\text{pocket}} = \frac{120 \times 80 \times 35}{1000} = 336{,}0\text{ cm}^3$. Dengan $a_p = 4\text{ mm}$, $a_e = 10\text{ mm}$, $v_f = 1600\text{ mm/min}$: $\text{MRR} = 64{,}0\text{ cm}^3/\text{min}$, sehingga $t_{\text{rough}} = \frac{336{,}0}{64{,}0} = 5{,}25\text{ menit}$ (belum termasuk rapid/air-cut ~20–30%). Latihan: hitung $t_{\text{rough}}$ bila $v_f$ diturunkan menjadi 1200 mm/min akibat baja lebih keras.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan waktu pemotongan bersih analitis; estimasi biaya total proyek dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding produktivitas terhadap laju erosi lambat Sinker EDM di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu potong teoretis $t_{\text{rough}}$ dengan total waktu mesin di lantai pabrik tanpa menambahkan waktu set-up dan tool change.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan Chip, Pendingin, dan Defleksi Pahat Panjang</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemotongan ulang chip (recutting) dan penyimpangan dinding akibat defleksi lentur pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batasan defleksi ujung pahat serta memilih media pendingin yang tepat untuk rongga dalam.</p>
  <h4>Poin bahasan</h4>
  <p>Pendingin udara bertekanan/mist vs emulsi banjir (flood coolant) untuk menghindari thermal shock pada karbida; hubungan rasio penjangkaran $L/D$ terhadap defleksi $\delta \propto (L/D)^3$; strategi pembersihan chip [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L/D$ (rasio panjang-diameter), $F_r$ (gaya radial, N), $E$ (modulus elastisitas karbida $\approx 600\text{ GPa}$), $\delta$ (defleksi, mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aproksimasi defleksi balok kantilever: $\delta = \frac{F_r \cdot L^3}{3 E I}$ dengan $I = \frac{\pi D^4}{64}$ [S-3]. Pertahankan $L/D \le 4$ untuk roughing berat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memanjangkan overhang $L$ dari 48 mm menjadi 64 mm pada pahat $D = 16\text{ mm}$ meningkatkan defleksi sebesar $(64/48)^3 = 2{,}37$ kali lipat pada gaya potong sama. Latihan: evaluasi dua opsi holder (collet ER vs shrink-fit) untuk kedalaman rongga 55 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada stabilitas mekanis roughing; tidak mencakup analisis modal getaran detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan apakah suatu sudut dalam harus diselesaikan dengan CNC atau dialihkan ke Sinker EDM (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyemprotkan pendingin banjir intermiten pada baja panas sehingga insert karbida mengalami retak termal (thermal cracking).</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi Stok Sisa dan Pelepasan Tegangan Pra-Perlakuan Panas</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi akurasi kasar dan memastikan tidak ada area kekurangan material sebelum blok masuk tungku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan inspeksi stok sisa pra-HT dan memverifikasi kesiapan blok baja menuju proses pengerasan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran ketebalan stok sisa dengan mikrometer/dial indicator atau probe mesin; pemeriksaan lubang pendingin (waterline) agar tidak tembus atau menyisakan dinding terlalu tipis; pencatatan kondisi awal sebelum HT [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stok pra-HT ($a_s$), ketebalan dinding minimum saluran pendingin, tag WIP pra-HT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 4 titik: (1) pastikan stok minimum $\ge 0{,}25\text{ mm}$ pada seluruh permukaan kritis; (2) bersihkan geram dan minyak potong; (3) lindungi lubang ulir presisi jika diperlukan; (4) lampirkan kartu instruksi target kekerasan HRC [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengecekan probe di 8 titik dinding cavity 120,720 mm menunjukkan stok antara 0,27–0,33 mm—aman untuk mengompensasi distorsi HT ~0,10 mm. Latihan: tentukan tindakan korektif bila satu sisi dinding hanya tersisa stok 0,08 mm sebelum hardening.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kesiapan di bengkel CNC; detail siklus tungku metalurgi dibahas sebatas antarmuka di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kualitas wajib menuju Bab 4 (perlakuan panas).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengirim blok ke vendor heat treatment tanpa verifikasi stok sisa sehingga distorsi menghasilkan permukaan kurang bahan (under-size).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Perlakuan Panas, Stabilisasi Termal, dan Semi-Finishing Baja Cetakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani proses roughing dan finishing dengan mengendalikan distorsi perlakuan panas, pemetaan ulang datum setelah hardening, serta eksekusi semi-finishing baja keras untuk mendapatkan stok seragam.</p>
  <details>
  <summary><h3>A. Pelepasan Tegangan Sisa (Stress Relief) Sebelum Finishing</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi potensi pelengkungan bertahap akibat tegangan sisa hasil pemesinan berat dan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan waktu pelaksanaan stress relief dalam urutan pembuatan blok cetakan dan dampak teknisnya.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber tegangan sisa dari roughing CNC berat; pemanasan terkendali di bawah suhu temper (mis. 500–600 °C untuk baja perkakas tertentu sesuai datasheet); pendinginan lambat di tungku [S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sisa (residual stress), suhu temper, laju pendinginan, warpage blok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman: roughing berat → stress relief → semi-roughing (jika distorsi besar) → hardening & double tempering → pemetaan datum → finishing [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: blok H13 besar yang mengalami pembuangan volume >40% diberi stress relief sebelum pengerasan akhir untuk menjaga kelurusan bidang parting line. Latihan: susun dokumen instruksi kerja vendor HT yang mencakup target kekerasan dan permintaan sertifikat hasil uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi teknis di rantai pemesinan cetakan; tidak membahas diagram transformasi fasa CCT secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga stabilitas geometri sebelum masuk ke pemetaan ulang datum (Subbab 4.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan proses tempering ganda sehingga fasa austenit sisa bertransformasi perlahan dan mengubah ukuran cetakan setelah dipakai.</p>
  </details>
  <details>
  <summary><h3>B. Kontrol Distorsi dan Verifikasi Kekerasan HRC 48–52</h3></summary>
  <p><strong>Catatan:</strong> Memastikan blok hasil pengerasan memenuhi spesifikasi kekerasan tanpa retak maupun distorsi melampaui stok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca laporan uji kekerasan Rockwell C dan menilai kelayakan blok hasil heat treatment.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kekerasan minimal di 3–5 titik (permukaan luar dan dekat inti bila relevan); pemeriksaan visual retak sudut tajam; pengukuran kebengkokan bidang belakang menggunakan feeler gauge di atas meja granit [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>HRC (Rockwell C), distorsi linier ($\Delta d$), meja granit (surface plate), feeler gauge.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria penerimaan pasca-HT: kekerasan berada di pita spesifikasi (mis. 48–52 HRC untuk H13/S136), selisih antar-titik $\le 2\text{ HRC}$, dan distorsi bidang $\le 50\%$ dari stok finishing tersedia ($a_s$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: blok cavity kembali dengan kekerasan 49,5; 50,0; 50,2 HRC dan kelengkungan bidang belakang 0,08 mm—masih aman diatasi dengan penggerindaan permukaan (surface grinding) datum bawah. Latihan: evaluasi keputusan terima/tolak bila ditemukan kekerasan 44 HRC di satu sisi blok.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi penerimaan material hasil vendor; tidak membahas desain tungku vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan seleksi vendor heat treatment di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjepit blok yang melengkung ke mesin CNC finishing tanpa surface grinding bidang datum bawah terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Ulang Datum dan Penggerindaan Bidang Referensi</h3></summary>
  <p><strong>Catatan:</strong> Memulihkan referensi datum yang bergeser akibat perlakuan panas sebelum pemotongan baja keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan surface grinding dan probing ulang agar sumbu CNC selaras dengan blok yang telah dikeraskan.</p>
  <h4>Poin bahasan</h4>
  <p>Penggerindaan bidang dasar dan dua sisi tegak lurus; probing sudut/lubang dowel untuk memperbarui WCS; pengecekan pergeseran sumbu dibanding model CAD [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Surface grinding, kerataan (flatness), ketegaklurusan (perpendicularity), offset WCS pasca-HT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemulihan datum: (1) gerinda bidang dasar hingga kerataan $\le 0{,}01\text{ mm}$; (2) gerinda dua sisi datum tegak lurus; (3) pasang ulang pada zero-point pallet; (4) lakukan probing 3D minimal 6 titik dalam rongga untuk verifikasi keseragaman stok [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah surface grinding 0,05 mm pada bidang dasar, koordinat Z0 diperbarui dan hasil probing menunjukkan stok dinding rongga berada pada rentang 0,22–0,29 mm. Latihan: jelaskan konsekuensi jika operator memakai nilai Z0 lama sebelum penggerindaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pemulihan datum blok cetakan; tidak membahas konstruksi mesin surface grinder.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak sebelum semi-finishing (Subbab 4.D) dan hard milling (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai semi-finishing hanya dengan menyentuhkan pahat di satu sudut tanpa memverifikasi kedataran keseluruhan blok.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Semi-Finishing Stok Seragam 0,15–0,25 mm</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan variasi ketebalan stok akibat distorsi HT agar gaya potong finishing konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan parameter semi-finishing pada baja keras untuk menyiapkan permukaan seragam bagi hard milling.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan beban kejut pada pahat ball-nose finishing; pemakaian rest machining pada sudut dalam yang tidak terjangkau pahat roughing; menjaga stok seragam 0,05–0,10 mm sebelum finishing akhir [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rest machining, stok semi-finishing ($a_{sf}$), ketidakteraturan stok ($\Delta a_s$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan bertahap: setelah roughing ($a_s \approx 0{,}30\text{ mm}$), jalankan semi-finishing hingga menyisakan $a_{sf} = 0{,}05\text{–}0{,}10\text{ mm}$ seragam di semua dinding dan radius [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: variasi stok pasca-HT 0,22–0,31 mm diratakan oleh end mill bull-nose $D=10\text{ mm}$ $R=1{,}0\text{ mm}$ menjadi stok seragam 0,08 mm untuk finishing ball-nose. Latihan: hitung pengurangan rasio beban potong maksimum bila lonjakan stok lokal turun dari 0,31 mm ke 0,08 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup operasi semi-finishing CNC 3-sumbu; tidak mencakup pemesinan ultra-presisi sub-mikron.</p>
  <h4>Keterkaitan</h4>
  <p>Berfungsi langsung sebagai penyangga kestabilan untuk Bab 5 (Hard Milling Finishing).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat dari roughing pra-HT ke finishing akhir ball-nose pada baja 50 HRC sehingga terjadi defleksi tidak merata dan pahat cepat patah.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan Keausan Pahat Karbida Bersalut TiAlN pada Baja Keras</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan umur pahat dan mencegah kerusakan mendadak selama pemesinan baja 48–52 HRC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali indikator keausan pahat flank wear serta menetapkan batas penggantian preventif.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan pelapis TiAlN/AlTiN terhadap oksidasi suhu tinggi; tanda keausan melalui perubahan suara potong, beban spindle (%), dan kekasaran visual; batas keausan tepi flank wear $VB$ [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TiAlN/AlTiN, flank wear ($VB$, mm), beban spindle, umur pahat ($T_{\text{tool}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria penggantian preventif: ganti pahat finishing bila $VB \ge 0{,}15\text{–}0{,}20\text{ mm}$ atau sebelum melewati panjang lintasan kritis yang menghasilkan kenaikan beban spindle $> 15\%$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada semi-finishing H13 50 HRC, umur pahat dipantau melalui log jam potong dan beban spindle naik dari 22% ke 27% setelah 90 menit pemotongan—pahat diganti sebelum masuk zona finishing. Latihan: buat jadwal pergantian pahat preventif untuk siklus 4 jam tanpa mengganggu permukaan kosmetik.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada praktik lantai bengkel; tidak menurunkan ulang persamaan Taylor lengkap (Milik buku dasar pemotongan logam).</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan kualitas akhir Bab 5 dan estimasi biaya habis pakai di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu pahat pecah di dalam rongga baru menggantinya, yang sering meninggalkan bekas goresan dalam pada baja yang sudah dikeraskan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hard Milling / CNC Finishing Permukaan Kontur dan Scallop Height</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik penyelesaian akhir (hard milling) pada permukaan baja cetakan berkeras tinggi menggunakan ball-nose end mill, perhitungan scallop height, pemilihan pola lintasan CAM, dan kesiapan permukaan menuju polishing atau EDM.</p>
  <details>
  <summary><h3>A. Pemilihan Ball-Nose End Mill dan Strategi Sudut Kemiringan (Tilt)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kecepatan potong nol di pusat ujung pahat ball-nose agar kualitas permukaan tetap baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan penurunan kualitas di ujung pusat ball-nose serta menghitung diameter efektif saat sudut kemiringan diterapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme rubbing/plowing saat sudut kontak $0^{\circ}$; peningkatan umur pahat dan kualitas permukaan menggunakan tilt $10^{\circ}\text{–}15^{\circ}$ (pada mesin 5-sumbu) atau mengutamakan pemotongan dinding miring [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ball-nose $R$ (mm), diameter efektif ($D_{\text{eff}}$), sudut kemiringan $\beta$, rubbing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diameter efektif pada kedalaman aksial $a_p$: $D_{\text{eff}} = 2\sqrt{R^2 - (R - a_p)^2}$ (untuk permukaan datar) [S-2]. Kecepatan potong aktual: $v_c = \frac{\pi D_{\text{eff}} n}{1000}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ball-nose $R=4{,}0\text{ mm}$ ($D=8\text{ mm}$) pada $a_p=0{,}20\text{ mm}$ memiliki $D_{\text{eff}} = 2\sqrt{16 - 14{,}44} = 2{,}50\text{ mm}$ saja—jauh lebih kecil dari diameter nominal 8 mm! Latihan: hitung kenaikan rpm yang dibutuhkan agar $v_c$ tetap $150\text{ m/min}$ pada $D_{\text{eff}} = 2{,}50\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada finishing permukaan cetakan; tidak membahas kinematika transformasi RTCP mesin 5-sumbu secara matematis mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan scallop height pada Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan diameter nominal 8 mm saat menghitung rpm ball-nose pada finishing lantai datar sehingga kecepatan potong aktual sangat rendah dan menggesek baja.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan Scallop Height pada Ball-Nose Finishing</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jarak langkah samping (step-over $a_e$) dengan tinggi puncak sisa pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tinggi scallop ($h$) secara eksak dan aproksimasi untuk menetapkan step-over optimal terhadap target polishing.</p>
  <h4>Poin bahasan</h4>
  <p>Geometri irisan bola berdampingan; kompromi antara kehalusan permukaan ($h$ kecil) dan durasi pemesinan ($a_e$ kecil memperpanjang waktu); keterkaitan $h$ dengan beban kerja manual polishing [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Scallop height ($h$, $\mu\text{m}$), radius bola ($R$, mm), step-over ($a_e$, mm).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus eksak: $h = R - \sqrt{R^2 - (a_e/2)^2}$. Aproksimasi valid untuk $a_e \ll R$: $h \approx \frac{a_e^2}{8R}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: dengan $R = 4{,}0\text{ mm}$ dan $a_e = 0{,}25\text{ mm}$, nilai eksak $h = 4{,}0 - \sqrt{16 - 0{,}015625} = 0{,}00195\text{ mm} = 1{,}95\ \mu\text{m}$ (aproksimasi $0{,}25^2 / 32 = 1{,}95\ \mu\text{m}$). Latihan: hitung $a_e$ maksimum agar $h \le 1{,}0\ \mu\text{m}$ pada pahat yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi permukaan datar tanpa defleksi atau runout spindle; runout aktual akan memperbesar $h$ terukur.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter langsung waktu finishing dan durasi polishing di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbesar step-over menjadi 0,80 mm untuk menghemat waktu CNC, namun memicu kenaikan jam kerja polishing manual hingga tiga kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Pola Lintasan CAM: Kontur Konstan vs Paralel</h3></summary>
  <p><strong>Catatan:</strong> Memilih pola toolpath yang menjaga jarak scallop konsisten di seluruh kemiringan dinding dan bidang datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi lintasan Z-level (waterline) dan paralel/raster sesuai kemiringan geometri rongga.</p>
  <h4>Poin bahasan</h4>
  <p>Dinding curam ($> 45^{\circ}$) cocok untuk Z-level konstan; bidang landai ($< 45^{\circ}$) cocok untuk paralel/scallop 3D konstan; transisi mulus tanpa dwell mark (bekas diam pahat) [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z-level (waterline), raster/paralel, sudut transisi $\theta_t$, dwell mark, arc lead-in/out.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemisahan CAM: bagi geometri pada sudut batas $\theta_t = 40^{\circ}\text{–}45^{\circ}$: zona curam memakai constant-Z dengan step-down kecil; zona landai memakai 3D constant scallop agar waktu optimal [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rongga housing dengan sudut draft dinding $2^{\circ}$ (curam) dikerjakan constant-Z hingga dasar, sedangkan dasar datar dikerjakan 3D raster $a_e=0{,}25\text{ mm}$. Latihan: identifikasi cacat visual yang muncul jika Z-level dipaksakan pada bidang datar bersudut $5^{\circ}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan strategi CAM untuk cetakan; tidak membahas algoritma interpolasi B-spline internal perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan permukaan homogen yang siap masuk proses polishing (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan lead-in vertikal langsung (plunge) pada dinding kosmetik sehingga meninggalkan bekas lekukan permanen.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian Kekasaran Permukaan dan Gaya Potong Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menjaga integritas permukaan akhir melalui kontrol runout holder, getaran, dan arah makan (climb milling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meminimalkan deviasi antara kekasaran teoretis (scallop) dan kekasaran aktual terukur ($R_a$ / $R_z$).</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh runout total alat (TIR $< 5\ \mu\text{m}$) melalui holder shrink-fit/hidraulik; perbandingan climb vs conventional milling; pendinginan udara kering/MQL untuk stabilitas termal mata potong [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TIR (Total Indicator Runout), $R_a$, $R_z$, climb milling, MQL (Minimum Quantity Lubrication).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan praktis: jika TIR $> 10\ \mu\text{m}$, hanya satu sisi mata potong yang bekerja penuh, mempercepat keausan dan menaikkan $R_a$ aktual di atas nilai scallop teoretis. Periksa TIR dengan dial indicator presisi sebelum finishing [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggantian chuck ER standar (TIR 18 $\mu$m) ke holder shrink-fit (TIR 3 $\mu$m) menurunkan $R_a$ rata-rata permukaan dinding dari 0,85 $\mu$m ke 0,38 $\mu$m tanpa mengubah program CAM. Latihan: buat daftar verifikasi pra-finishing 5 butir untuk operator CNC.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrol operasional pemesinan presisi; inspeksi metrologi terkalibrasi dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan kestabilan dimensi rongga menuju tahap inspeksi CMM.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan residu udara lembap atau emulsi kotor menyembur ke pahat karbida yang berputar pada 20.000 rpm.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi Area Tersembunyi dan Batas Serah-Terima ke Sinker EDM</h3></summary>
  <p><strong>Catatan:</strong> Menandai sudut tajam dan rusuk dalam yang tidak mungkin dicapai pahat silindris/bola CNC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fitur tersisa (rest material) pasca-CNC finishing dan menyiapkan data CAD elektroda untuk Sinker EDM.</p>
  <h4>Poin bahasan</h4>
  <p>Batas radius sudut minimum berdasarkan rasio overhang pahat ($R_{\text{min}} \ge L/8$ praktis); definisi area bebas potong berlebih (no-gouge); penandaan datum yang sama agar perpindahan ke mesin EDM cepat [S-1][S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rest material, sudut dalam tajam, rasio aspek rusuk ($h_{\text{rib}}/w_{\text{rib}}$), serah-terima datum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi: (1) jalankan simulasi rest material CAM; (2) ekspor volume sisa sebagai batas desain elektroda tembaga/grafit; (3) cantumkan kedalaman target Z dari datum blok yang sama [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rusuk pengaku ABS tebal 1,5 mm dengan kedalaman 12 mm (rasio aspek 8:1) dan sudut bawah tajam $R < 0{,}2\text{ mm}$ tidak efisien di-CNC sehingga langsung dialihkan ke Sinker EDM. Latihan: periksa satu model cavity dan tandai tiga fitur yang harus dikerjakan EDM.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan antarmuka CNC→EDM; rincian desain elektroda dan flushing dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 langsung ke Bab 6 (Sinker EDM).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan end mill mikro $D = 0{,}5\text{ mm}$ dengan overhang panjang pada baja 50 HRC yang berisiko patah dan merusak permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sinker EDM untuk Rusuk Dalam, Sudut Tajam, dan Tekstur Rongga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teknologi Electrical Discharge Machining (EDM) untuk menyelesaikan fitur rongga cetakan yang mustahil dicapai pahat CNC, mulai dari pemilihan material elektroda, kompensasi undersize/overcut, strategi orbiting, hingga pemeriksaan lapisan recast.</p>
  <details>
  <summary><h3>A. Identifikasi Fitur Cetakan yang Membutuhkan Sinker EDM</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara objektif kapan Sinker EDM lebih ekonomis dan akurat dibanding hard milling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih proses antara CNC finishing dan Sinker EDM berdasarkan geometri sudut dalam, rasio aspek, dan tekstur permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria sudut dalam tajam ($R < 0{,}3\text{ mm}$); rusuk dalam sempit; permukaan VDI seragam melalui erosi akhir; beban waktu dan risiko patah pahat pada rasio $L/D > 6$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinker EDM (die-sinking), rasio aspek rusuk, sudut tajam, VDI (Verein Deutscher Ingenieure).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan triase proses: gunakan Sinker EDM bila (a) sudut dalam $R \le 0{,}3\text{ mm}$, (b) rasio kedalaman terhadap lebar slot $> 5:1$, atau (c) tekstur permukaan VDI non-arah dibutuhkan tanpa sandblasting manual [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: slot rusuk housing 20,00 mm panjang dengan lebar 2,00 mm dan kedalaman 14 mm (rasio 7:1) ditetapkan memakai elektroda tembaga daripada pahat mikro CNC. Latihan: evaluasi 4 fitur cetakan sederhana dan berikan alasan pemilihan CNC vs EDM.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis EDM pada studi kasus cetakan; teori fisika plasma percikan dibahas pada Buku 81.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan pemetaan rest material dari Subbab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan EDM untuk membuang seluruh volume kantong utama padahal roughing CNC jauh lebih cepat.</p>
  </details>
  <details>
  <summary><h3>B. Desain Elektroda Tembaga vs Grafit dan Perhitungan Undersize</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dimensi elektroda dengan memperhitungkan celah percikan (overcut) kasar dan halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih material elektroda serta menghitung ukuran elektroda rough dan finish berdasarkan nilai overcut.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan tembaga elektrolitik (poles halus, stabil untuk sudut tajam) vs grafit (laju buang cepat, keausan rendah, ringan untuk blok besar); kompensasi dua kali nilai overcut ($2g$) pada lebar rongga [S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Overcut/spark gap ($g$, mm/sisi), $w_{\text{cav}}$ (mm), $w_{\text{elec}}$ (mm), elektroda rough vs finish.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus undersize simetris dua sisi: $w_{\text{elec}} = w_{\text{cav}} - 2g$ [S-6]. Untuk operasi orbiting, kurangi lagi sebesar radius orbit $r_{\text{orb}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: untuk rongga target $w_{\text{cav}} = 20{,}00\text{ mm}$ dengan $g_{\text{rough}} = 0{,}045\text{ mm}$ dan $g_{\text{finish}} = 0{,}015\text{ mm}$, ukuran elektroda adalah $w_{\text{elec,rough}} = 20{,}00 - 2(0{,}045) = 19{,}910\text{ mm}$ dan $w_{\text{elec,finish}} = 20{,}00 - 2(0{,}015) = 19{,}970\text{ mm}$. Latihan: hitung ukuran elektroda jika ditambahkan radius orbit finish 0,030 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan dimensi elektroda tunggal; tidak mencakup pemodelan kinematika CNC pembuat elektroda.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengaturan parameter orbiting pada Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan nilai overcut dengan faktor 2 pada dimensi lebar atau diameter sehingga hasil rongga terlalu besar (oversize).</p>
  </details>
  <details>
  <summary><h3>C. Strategi Rough-Finish-Orbiting dan Flushing Rongga Dalam</h3></summary>
  <p><strong>Catatan:</strong> Mengatur siklus erosi bertahap dan sirkulasi dielektrik agar debris keluar stabil tanpa arcing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan tahap roughing→semi-finishing→finishing EDM serta memilih metode flushing untuk rusuk dalam.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan orbiting (sirkular/persegi) untuk menyeragamkan keausan dan memperbaiki evakuasi debris; pilihan jet flushing samping, flushing hisap, atau jumping (gerakan naik-turun elektroda periodik) [S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orbiting, jump flushing, dielektrik minyak hidrokarbon, arcing, keausan elektroda (electrode wear ratio).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bertahap: (1) roughing arus tinggi untuk efisiensi waktu; (2) aktifkan jump flushing tiap beberapa detik pada rasio aspek tinggi; (3) lanjutkan finishing arus rendah dengan orbit terukur guna meratakan permukaan dan mengurangi recast layer [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada slot dalam 14 mm, jet flushing eksternal tidak cukup mencapai dasar; siklus jump 3 mm/detik ditambahkan agar gelembung gas dan karbon terbuang tiap siklus. Latihan: identifikasi gejala arcing pada monitor tegangan celah EDM dan langkah penanganannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengoperasian praktis Sinker EDM; aspek K3 uap dan risiko kebakaran dielektrik dibahas khusus di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat kualitas permukaan sebelum proses polishing (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mematikan fitur jump pada slot dalam sehingga karbon menumpuk, memicu busur api stabil (DC arcing), dan merusak baja cetakan.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian Lapisan Recast (White Layer) dan Integritas Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menekan ketebalan lapisan leleh ulang yang getas agar permukaan rongga tahan lelah dan mudah dipoles.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme terbentuknya recast layer dan strategi meminimalkannya pada tahap finishing EDM.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur white layer/recast layer dan zona terpengaruh panas (HAZ); risiko retak mikro saat pemolesan atau beban injeksi siklik; pengurangan energi pulsa ($I_p$, $t_{\text{on}}$) pada pass akhir [S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Recast layer (white layer), HAZ (Heat Affected Zone), energi pulsa $E = V I t_{\text{on}}$, $R_a$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi: selesaikan 2–3 pass skimming/finishing arus rendah ($t_{\text{on}}$ pendek) agar ketebalan recast turun ke kisaran beberapa mikrometer ($< 5\ \mu\text{m}$), lalu hilangkan sisa tipis dengan batu asah halus (stoning) saat fitting [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika pass roughing meninggalkan recast ~25–35 $\mu$m yang sangat keras dan getas, pass finishing halus akan mengikisnya ke lapisan tipis yang aman dipoles manual. Latihan: jelaskan mengapa operator polishing tidak boleh langsung menggunakan kertas amplas grit sangat halus di atas lapisan recast rough.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada integritas permukaan baja cetakan; tidak membahas metalografi SEM tingkat riset.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke prosedur stoning dan polishing pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyudahi EDM hanya dengan satu tahap arus sedang sehingga permukaan menyisakan recast tebal yang mudah retak.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Dimensi dan Tekstur Fitur EDM Sebelum Fitting</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh fitur hasil erosi berada dalam toleransi sebelum blok dikirim ke meja fitting dan polishing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan inspeksi pra-pelepasan (in-machine probing / pin gauge / CMM) pada fitur EDM.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran lebar slot dengan pin gauge/block gauge; verifikasi kedalaman dari datum Z yang sama; perbandingan visual dan ukur tekstur terhadap sampel VDI 3400; tanda tangan rilis ke bagian fitting [S-4][S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pin gauge, pelat pembanding VDI 3400, kedalaman fitur Z, toleransi slot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) bersihkan residu minyak dielektrik; (2) ukur lebar rongga sebelum melepas blok dari klem EDM agar koreksi mudah bila undersize; (3) periksa kesesuaian tekstur dengan pelat standar VDI [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: slot rusuk 20,00 mm diukur 19,98 mm saat masih terkunci di meja EDM; dilakukan satu siklus finishing tambahan 0,010 mm/sisi sehingga mencapai 20,00 mm tepat. Latihan: susun lembar cek 4 parameter wajib sebelum blok dikeluarkan dari tangki EDM.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi dasar antar-operasi; protokol FAI dan CMM penuh dijelaskan di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fase pemesinan aktif dan menyerahkan komponen ke Bab 7 (Fitting & Polishing).</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas blok baja dari mesin EDM sebelum mengukur dimensi fitur dalam sehingga kehilangan referensi jika perlu burn ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fitting, Spotting, Polishing, dan Perakitan Uji Cetakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu tahap akhir pengerjaan mekanis cetakan sebelum uji injeksi, meliputi perakitan mold base, spotting parting line, penyetelan venting dan ejektor, polishing bertahap, verifikasi guide pin, serta daftar periksa pra-trial.</p>
  <details>
  <summary><h3>A. Perakitan Komponen Standar Mold Base dan Insert</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan blok core dan cavity hasil CNC/EDM ke dalam kerangka mold base secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kesesuaian kantong mold base (pocket) dan memasang insert dengan kelonggaran serta penguncian tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen standar mold base (pelat A/B, spacer block, pelat ejektor); toleransi dudukan insert agar mudah dirakit namun bebas goyang; pengencangan baut berpola silang dengan torsi bertahap [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mold base, pocket insert, spacer block, torsi pengencangan (N·m), datum dudukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan perakitan: (1) bersihkan seluruh bidang kontak dan deburring tepi; (2) uji masuk insert ke pocket; (3) kencangkan baut pengikat bertahap dalam pola silang sesuai torsi spesifikasi baja; (4) verifikasi ketinggian muka parting line dengan dial indicator [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbedaan tinggi muka insert terhadap pelat mold base dijaga $< 0{,}01\text{ mm}$ untuk mencegah kebocoran lelehan plastik pada sisi samping. Latihan: uraikan dampak negatif bila insert duduk miring 0,05 mm akibat geram tertinggal di bawah pelat.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perakitan mekanis cetakan sederhana; tidak membahas desain katalog mold base penuh (Milik Buku 40).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari proses spotting parting line pada Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengencangkan baut satu sisi penuh sekaligus tanpa pola silang sehingga pelat insert terpuntir.</p>
  </details>
  <details>
  <summary><h3>B. Uji Spotting Parting Line dengan Tinta Biru (Blueing)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kontak rapat merata di seluruh garis belah dan bidang shut-off guna mencegah flash.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur spotting tinta biru dan menafsirkan pola transfer warna untuk koreksi pengikiran/grinding lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Aplikasi lapisan tipis Prussian blue/red lead; penutupan cetakan pada spotting press atau secara terkendali; identifikasi titik tinggi (high spot) yang mencegah bidang lain menyentuh [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spotting, parting line (PL), Prussian blue, high spot, kontak efektif (%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur spotting: (1) oleskan tinta sangat tipis merata pada satu sisi; (2) tutup perlahan kedua belah cetakan; (3) buka dan periksa jejak tinta pada sisi lawan; (4) lakukan stoning ringan hanya pada titik sangat tebal; (5) ulangi hingga transfer merata $> 85\text{–}90\%$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jejak tinta awal hanya terkumpul di dua sudut depan insert akibat sisa beban jepitan; setelah stoning selektif, kontak meluas merata ke seluruh keliling parting line. Latihan: tafsirkan kondisi di mana tinta biru sama sekali tidak menempel pada bidang tengah shut-off.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyetelan manual cetakan injeksi sederhana; tidak mencakup perbaikan las laser (laser welding) kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pencegahan cacat flash saat trial T0 (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoleskan tinta biru terlalu tebal sehingga memberikan kesan palsu bahwa seluruh permukaan sudah kontak rapat.</p>
  </details>
  <details>
  <summary><h3>C. Penyetelan Venting Udara dan Toleransi Pin Ejektor</h3></summary>
  <p><strong>Catatan:</strong> Mengizinkan udara terperangkap keluar tanpa membiarkan plastik leleh merembes (flash).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kedalaman saluran venting tipikal untuk ABS dan memeriksa kelancaran gerak pin ejektor.</p>
  <h4>Poin bahasan</h4>
  <p>Kedalaman venting ABS sekitar 0,02–0,03 mm menuju saluran relief yang lebih dalam; penempatan vent di ujung aliran pengisian terakhir; pemeriksaan jarak bebas pin ejektor terhadap lubang agar bebas macet namun tanpa flash [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Venting (mm), relief channel, pin ejektor, weld line, burn mark (dieseling).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis ABS: kedalaman land venting $d_v = 0{,}020\text{–}0{,}030\text{ mm}$ dengan panjang land 1,5–2,0 mm, dilanjutkan saluran pembuangan dalam $0{,}5\text{–}1{,}0\text{ mm}$ ke tepi luar pelat [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua titik akhir pengisian housing ABS diberi saluran venting selebar 6 mm dan dalam 0,025 mm untuk mencegah hangus (diesel burn). Latihan: jelaskan gejala pada sampel T0 jika venting dibuat terlalu dalam (0,10 mm).</p>
  <h4>Batas Cakupan</h4>
  <p>Penyetelan venting mekanis standar; analisis lokasi trap udara berbasis simulasi penuh dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Memengaruhi hasil pengisian short-shot dan burn mark saat T0 (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat venting terlalu dalam seperti saluran runner sehingga menghasilkan sirip plastik tipis (flash) pada tepi produk.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Polishing Bertahap Hingga Grade SPI / VDI</h3></summary>
  <p><strong>Catatan:</strong> Menghapus bekas scallop CNC atau lapisan tipis EDM secara bertahap tanpa merusak bentuk geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan grit batu asah (stoning) dan pasta berlian (diamond paste) menuju target permukaan SPI/VDI.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap penghapusan bekas mesin (grit #220–#400); tahap penghalusan menengah (#600–#1200); tahap pemolesan akhir dengan pasta berlian (3 $\mu$m → 1 $\mu$m); menjaga arah poles sejajar arah ejeksi pada dinding draft [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grade SPI (A/B/C), VDI, grit batu asah, pasta berlian ($\mu\text{m}$), arah poles (draw polish).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan transisi grit: ubah arah gosok $45^{\circ}\text{–}90^{\circ}$ setiap naik ke grit lebih halus agar mudah memantau apakah seluruh goresan grit sebelumnya telah terhapus sempurna [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan kosmetik housing ABS berawal dari scallop CNC 1,95 $\mu$m, dilanjutkan batu #400→#800→#1200, dan diakhiri pasta berlian 3 $\mu$m (grade SPI B-2). Latihan: tentukan risiko jika dinding tegak lurus arah ejeksi dipoles melintang (cross-polish).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan kerja polishing cetakan baja; tidak membahas electro-polishing atau laser texturing.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan hasil finishing Bab 5 dan pengendalian recast Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati grit menengah (mis. dari #320 langsung ke pasta berlian) sehingga permukaan mengilap namun masih menyisakan goresan dalam.</p>
  </details>
  <details>
  <summary><h3>E. Pengecekan Kesejajaran Guide Pin, Return Pin, dan Shut-Off</h3></summary>
  <p><strong>Catatan:</strong> Menjamin penutupan dan pembukaan cetakan berjalan lurus bebas gesekan berlebih (galling).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelancaran luncur guide pin/bushing serta memastikan tidak ada interferensi pada pelat ejektor.</p>
  <h4>Poin bahasan</h4>
  <p>Uji geser manual pelat ejektor dan pelat inti-rongga; verifikasi kekerasan dan pelumasan ringan guide pin; pengecekan celah return pin agar sejajar permukaan parting line saat tertutup [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Guide pin, guide bushing, return pin, galling (aus lekat), kesejajaran sumbu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji fungsi kering: (1) geser pelat ejektor maju-mundur penuh; (2) pastikan semua return pin rata dengan PL saat ditutup; (3) periksa kebebasan interferensi antara sisi samping inti/rongga dan ejektor; (4) aplikasikan pelumas cetakan tipis pada pin luncur [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji dorong pelat ejektor mendeteksi sedikit seret di salah satu pin; ditemukan geram mikro pada lubang return pin dan langsung dibersihkan. Latihan: uraikan kerusakan fatal yang terjadi jika pelat ejektor gagal kembali sebelum cetakan menutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan mekanis perakitan; desain mekanisme slider kompleks dibahas di Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan bagian akhir sebelum checklist pra-trial pada Subbab 7.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan uji pengembalian pelat ejektor sehingga pin ejektor bertabrakan dengan dinding rongga saat T0.</p>
  </details>
  <details>
  <summary><h3>F. Checklist Kesiapan Pra-Trial dan Pemasangan Koneksi Pendingin</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh aspek keamanan, hidrolik, pendingin, dan mekanis lolos uji sebelum dinaikkan ke mesin injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan uji tekan sirkuit pendingin (leak test) dan melengkapi lembar verifikasi pra-trial.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kebocoran saluran pendingin (waterline) menggunakan tekanan air/udara; verifikasi kecocokan ring locating dan radius nozzle; penandaan masuk/keluar selang pendingin (IN/OUT); kesiapan eyebolt untuk pengangkatan crane [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Leak test, waterline IN/OUT, locating ring, sprue bushing radius, eyebolt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 5 poin: (1) uji tekanan air 0,5 MPa selama 15 menit tanpa drop; (2) verifikasi radius sprue bushing $\ge$ radius nozzle mesin; (3) cek ulir baut angkat (eyebolt) masuk penuh; (4) labeli saluran IN/OUT; (5) kunci mold safety strap saat pengangkutan [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji tekan menemukan rembesan kecil di salah satu O-ring saluran pendingin insert; diganti sebelum naik ke mesin sehingga menghemat waktu henti trial. Latihan: buat tabel checklist pra-trial singkat untuk operator bengkel perkakas.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesiapan pemasangan mekanis; aspek keselamatan angkat crane dibahas terpisah di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang menuju pelaksanaan trial injeksi T0 pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan cetakan ke mesin tanpa uji kebocoran air pendingin sehingga air bocor membasahi rongga saat pemanasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Trial Injeksi T0/T1, Evaluasi Sampel, dan Siklus Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu eksekusi pengujian cetak perdana (T0), pengamatan cacat tipikal, pengukuran perubahan dimensi sampel terhadap ISO 20457, serta keputusan koreksi proses versus koreksi baja (steel-safe) menuju persetujuan T1.</p>
  <details>
  <summary><h3>A. Rencana Pengujian Short-Shot dan Penetapan Parameter Awal</h3></summary>
  <p><strong>Catatan:</strong> Mengisi rongga secara bertahap untuk memahami pola aliran lelehan dan mencegah kerusakan cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang urutan uji short-shot (25%, 50%, 75%, 95%, 100%) dan mencatat jendela proses awal.</p>
  <h4>Poin bahasan</h4>
  <p>Pengeringan resin ABS pra-cetak; setting suhu barel dan suhu cetakan sesuai lembar data resin; pengamatan titik pertemuan aliran (weld line) dan keseimbangan pengisian sebelum menerapkan packing pressure penuh [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Short-shot, switchover V/P (kecepatan ke tekanan), packing pressure, waktu pendinginan, cushion.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan aman T0: (1) mulai dari volume injeksi rendah tanpa packing (0 MPa); (2) naikkan volume bertahap hingga 95% terisi penuh; (3) aktifkan switchover V/P dan packing secukupnya hingga bentuk terisi penuh tanpa flash [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji short-shot pada housing ABS 120 × 80 mm memperlihatkan udara sempat melambat di sudut rusuk terjauh pada pengisian 85%, mengonfirmasi pentingnya saluran venting 0,025 mm. Latihan: catat 6 parameter wajib yang harus direkam pada lembar data T0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian fungsional awal cetakan; optimasi ilmiah molding jangka panjang untuk produksi massal di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kesiapan mekanis Bab 7 dengan analisis cacat Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menembak 100% volume dengan tekanan packing maksimum pada shot pertama yang berisiko merusak cetakan jika ada komponen nyangkut.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi Cacat Flash, Sink Mark, Warpage, dan Short-Shot</h3></summary>
  <p><strong>Catatan:</strong> Mengenali akar penyebab visual cacat sampel T0 untuk memisahkan masalah proses dari masalah baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis cacat cetak utama pada sampel T0 dan memetakan kemungkinan perbaikan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Cacat flash (gaya cekam kurang / parting line kurang rapat); sink mark (packing kurang / dinding rusuk terlalu tebal); warpage (pendinginan tidak merata / tegangan sisa); short-shot (suhu rendah / venting tersumbat) [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Flash, sink mark, warpage, short-shot, burn mark.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks diagnosis cepat: (1) flash lokal → cek spotting PL & gaya cekam 432 kN; (2) sink di belakang rusuk → cek packing atau rasio tebal rusuk/dinding; (3) burn mark di ujung aliran → cek kedalaman venting 0,02–0,03 mm [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ditemukan sink mark halus di atas rusuk dalam housing; menaikkan packing pressure sebesar 10% dan memperpanjang hold time 2 detik menghilangkan cacat tanpa perlu mengubah baja. Latihan: bedakan antara flash akibat baja miring versus flash akibat tekanan injeksi berlebihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagnosis tingkat rekayasa perkakas untuk evaluasi T0/T1; tidak menggantikan studi eksperimen DOE penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pengambilan keputusan koreksi pada Subbab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membongkar cetakan untuk menggerinda ulang baja padahal cacat hanya dipicu pengaturan suhu atau tekanan packing yang belum tepat.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Dimensi Sampel T0 terhadap ISO 20457</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil cetak nyata setelah stabilisasi suhu ruang terhadap target toleransi gambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur pengkondisian dan pengukuran dimensi sampel T0 secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu tunggu stabilisasi termal sampel (16–72 jam sesuai ISO 20457) pada suhu ruang $23\ ^\circ\text{C} \pm 2\text{ K}$; pengukuran dimensi kritis panjang 120 mm, lebar 80 mm, ketebalan dinding, dan kerataan [S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stabilisasi pasca-cetak, deviasi rata-rata ($\bar{x} - L_{\text{nom}}$), susut aktual ($S_{\text{act}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung susut aktual teramati: $S_{\text{act}} = \frac{L_{\text{cav}} - \bar{x}_{\text{part}}}{L_{\text{cav}}}$ [S-1][S-4]. Bandingkan dengan asumsi awal $S = 0{,}006\text{ mm/mm}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $L_{\text{cav}} = 120{,}720\text{ mm}$ menghasilkan sampel $\bar{x} = 119{,}92\text{ mm}$, maka $S_{\text{act}} = \frac{120{,}720 - 119{,}92}{120{,}720} = 0{,}00663\text{ mm/mm}$—sedikit lebih besar dari asumsi awal sehingga ukuran rongga perlu dievaluasi. Latihan: hitung selisih ukuran produk yang perlu dikoreksi bila target tengah adalah 120,00 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran sampel dasar; metodologi metrologi CMM detail berada pada Bab 13 dan Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukur kebenaran asumsi kompensasi susut Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur sampel plastik yang masih hangat langsung dari mesin sehingga ukuran tampak lebih besar akibat ekspansi termal.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan Koreksi Baja vs Koreksi Proses (Prinsip Steel-Safe)</h3></summary>
  <p><strong>Catatan:</strong> Memilih intervensi paling murah, cepat, dan aman untuk membawa dimensi masuk ke pusat toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan prinsip steel-safe dalam menentukan modifikasi CNC/EDM lokal dibanding penyesuaian parameter injeksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pembedaan perbaikan tanpa las (steel-safe: hanya mengikis baja berlebih) vs perbaikan berisiko tinggi (las laser dan pemesinan ulang); pencatatan alasan teknis setiap perubahan dimensi [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Steel-safe, koreksi lokal, las laser (laser welding), margin toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon keputusan: (1) jika deviasi masih bisa ditutup dengan rentang proses stabil → koreksi proses; (2) jika dimensi plastik terlalu kecil karena baja berlebih → kikis baja (aman); (3) jika baja kurang → evaluasi apakah masih masuk toleransi atau perlu pengelasan lokal dan EDM ulang [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dimensi luar housing 119,92 mm (kurang 0,08 mm) mudah dikoreksi dengan mengikis dinding cavity sebesar 0,04 mm/sisi karena sesuai prinsip steel-safe (baja dikurangi). Latihan: berikan contoh fitur inti (core) agar bersifat steel-safe terhadap diameter lubang dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Menitikberatkan koreksi cetakan injeksi sederhana; pengelolaan revisi dokumen ECN dijelaskan pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan pengendalian mutu proses di Bab 15 dan lessons learned Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan prinsip steel-safe di awal sehingga koreksi kecil memaksa pengelasan baja yang merusak kekerasan lokal.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Trial Report dan Berita Acara Persetujuan T1</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh bukti objektif hasil perbaikan T1 sebagai syarat serah-terima proyek cetakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan T1 lengkap yang mengikat hasil dimensi, parameter mesin, dan daftar perbaikan tersisa.</p>
  <h4>Poin bahasan</h4>
  <p>Rekaman parameter proses T1 stabil; ringkasan hasil pengukuran sampel (CMM/kaliper) dan status OK/NG per fitur; foto sampel cacat sebelum dan sesudah perbaikan; penandatanganan persetujuan produksi awal [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Trial report T1, golden sample, status rilis bersyarat vs penuh, punch list.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur laporan: (1) identitas cetakan dan revisi; (2) ringkasan parameter mesin; (3) tabel komparasi ukuran T0 vs T1 vs target; (4) kesimpulan rilis; (5) daftar tindakan minor jika rilis bersyarat [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah koreksi cavity 0,04 mm/sisi dan optimasi packing, seluruh 12 dimensi kritis housing masuk ke pita $\pm 0{,}20\text{ mm}$ sehingga status T1 disetujui sebagai golden sample. Latihan: rancang daftar 5 butir minimum untuk berita acara penerimaan T1.</p>
  <h4>Batas Cakupan</h4>
  <p>Dokumen teknis hasil rekayasa; kontrak finansial serah-terima berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup studi kasus pertama (cetakan) sebelum berpindah ke studi kasus komponen presisi (Bab 9–11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui rilis cetakan hanya dari penilaian visual cepat tanpa melampirkan data ukur dimensi T1 yang stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus Komponen Presisi I — Spool Valve Hidraulik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah manufaktur komponen presisi berakurasi tinggi berbentuk silindris—spool valve hidraulik—yang mengandalkan celah radial mikrometer, pembubutan presisi, cylindrical grinding, honing/lapping, serta perhitungan kebocoran laminar.</p>
  <details>
  <summary><h3>A. Fungsi Segel Celah Radial dan Spesifikasi Geometrik GD&amp;T</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan toleransi silindrisitas dan konsentrisitas dengan kinerja segel hidraulik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca spesifikasi GD&T kunci pada spool valve dan menjelaskan konsekuensi deviasi bentuk.</p>
  <h4>Poin bahasan</h4>
  <p>Peran spool dalam mengatur aliran fluida bertekanan tinggi; celah radial tipikal 3–10 $\mu$m tanpa seal karet; pentingnya toleransi silindrisitas, kebulatan, dan konsentrisitas antar-land [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Spool valve, land, metering edge, silindrisitas, konsentrisitas, celah radial ($c$, $\mu$m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengendalian geometrik: toleransi bentuk (silindrisitas) harus lebih ketat dari seperdua lebar toleransi ukuran (mis. celah radial target $6 \pm 1{,}5\ \mu\text{m}$ menuntut silindrisitas $\le 1{,}0\text{–}1{,}5\ \mu\text{m}$) [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spool berdiameter nominal $D = 16{,}000\text{ mm}$ membutuhkan kecocokan pasangan (match-fit) dengan sleeve berlubang $16{,}012\text{ mm}$ sehingga menghasilkan celah radial nominal $6\ \mu\text{m}$. Latihan: hitung rentang celah radial terburuk jika batas ukuran spool dan sleeve saling menyimpang maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada manufaktur presisi mekanis; dinamika sistem kontrol proporsional hidraulik di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pengukuran presisi di Bab 13 dan kontrol termal gauge di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa diameter dengan mikrometer dua titik tanpa mengontrol silindrisitas atau bentuk oval (lobing).</p>
  </details>
  <details>
  <summary><h3>B. Urutan Pemesinan: Bubut Presisi → Hardening → Cylindrical Grinding → Lapping</h3></summary>
  <p><strong>Catatan:</strong> Merangkai operasi pengerjaan silindris untuk mencapai kekerasan tinggi dan toleransi mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan pengerjaan spool valve lengkap dengan stok sisa tiap tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Pembubutan CNC menyisakan stok gerinda 0,15–0,25 mm/sisi; perlindungan lubang senter (center hole) sebagai datum permanen; case hardening/nitriding untuk ketahanan aus; cylindrical grinding di antara senter (between centers); finishing honing/lapping [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lubang senter, between centers, cylindrical grinding, honing/lapping, case hardening.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan datum senter: lubang senter yang telah dilap/digerinda ulang (center lapping) setelah heat treatment menjadi referensi konsentrisitas terbaik untuk menjaga seluruh land sepusat [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spool baja paduan 20MnCr5 dibubut ke Ø 16,35 mm, dikeraskan ke 58–62 HRC, center-lapped, digerinda silindris ke Ø 16,006 mm, lalu dilapping halus hingga Ø 16,000 mm. Latihan: jelaskan mengapa menggerinda seluruh land dalam satu pencekaman senter lebih akurat daripada membalik benda kerja.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada alur proses manufaktur; parameter kimia perlakuan panas karburasi dibahas sebatas referensi material.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan kontrol cacat dan kualitas proses pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembersihan dan lapping lubang senter pasca-hardening sehingga kesalahan bentuk senter berpindah ke silindrisitas land.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Kebocoran Laminar (Aliran Annular Poiseuille)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur sensitivitas ekstrem antara celah radial mikrometer dan laju kebocoran fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju kebocoran laminar internal spool valve menggunakan persamaan annular Poiseuille.</p>
  <h4>Poin bahasan</h4>
  <p>Ketergantungan kebocoran pada pangkat tiga celah radial ($c^3$); pengaruh viskositas fluida ISO VG 32 pada 40 °C ($\mu = 0{,}032\text{ Pa}\cdot\text{s}$), beda tekanan $\Delta P$, dan panjang land $L$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Q_{\text{leak}}$ ($\text{m}^3/\text{s}$ atau mL/min), $D$ (m), $c$ (m), $\Delta P$ (Pa), $\mu$ ($\text{Pa}\cdot\text{s}$), $L$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan aliran laminar celah melingkar konsentris: $Q_{\text{leak}} = \frac{\pi D c^3 \Delta P}{12 \mu L}$ [S-3]. Catatan: jika spool eksentrik penuh, kebocoran naik hingga 2,5× nilai konsentris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: $D = 0{,}016\text{ m}$, $c = 6\times 10^{-6}\text{ m}$, $L = 0{,}012\text{ m}$, $\Delta P = 14\times 10^6\text{ Pa}$, $\mu = 0{,}032\text{ Pa}\cdot\text{s}$ menghasilkan $Q_{\text{leak}} = 1{,}979\text{ mL/min}$. Jika $c$ melebar dua kali menjadi $12\ \mu\text{m}$, kebocoran melonjak $2^3 = 8\times$ menjadi $15{,}83\text{ mL/min}$! Latihan: hitung $Q_{\text{leak}}$ pada $c = 5\ \mu\text{m}$ dengan parameter lain tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Model laminar isotermal konsentris untuk spesifikasi manufaktur; tidak memodelkan kavitasi atau gaya aliran transien.</p>
  <h4>Keterkaitan</h4>
  <p>Menjustifikasi biaya proses cylindrical grinding dan lapping pada analisis Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan selisih $2\text{–}3\ \mu\text{m}$ pada hasil gerinda tanpa menyadari efek pangkat tiga ($c^3$) terhadap kebocoran.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Ketajaman Metering Edge dan Pencegahan Burr</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tepi pengatur aliran tajam, konsisten, dan bebas geram mikro yang dapat menggores sleeve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih prosedur deburring ringan dan verifikasi visual mikroskop pada metering edge spool.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya burr sekecil beberapa mikrometer terhadap kemacetan (spool sticking); pembedaan deburring halus vs pemotongan chamfer berlebihan yang mengacaukan deadband katup; inspeksi mikroskop optik 20–50× [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Metering edge, burr, spool sticking, deadband, mikroskop optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kontrol: (1) lakukan dressing roda gerinda halus untuk meminimalkan dorongan burr; (2) bersihkan tepi dengan sikat abrasif halus terkendali atau proses non-mekanis sesuai spesifikasi; (3) periksa keliling penuh di bawah mikroskop 30× [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspeksi mikroskop pada tepi land menemukan sisa burr 8 $\mu$m yang tidak terasa jari namun cukup memicu goresan saat dirakit dengan celah 6 $\mu$m. Latihan: tentukan batas toleransi radius tepi bila katup menuntut respons bukaan tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada inspeksi dan deburring mekanis; tidak mencakup elektro-deburring industri besar.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan prosedur kebersihan dan keselamatan kerja pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan burr secara kasar menggunakan kikir manual sehingga merusak presisi radius metering edge.</p>
  </details>
  <details>
  <summary><h3>E. Uji Fungsi Tekanan, Kebocoran Aktual, dan Pencatatan Match-Fit</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kinerja rakitan spool-sleeve dalam kondisi tekanan kerja nyata dan memelihara status pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang protokol uji bangku hidraulik dan pelabelan pasangan spool-sleeve (selective assembly).</p>
  <h4>Poin bahasan</h4>
  <p>Penyetelan suhu oli uji standar (40 °C); pengujian kebocoran statis pada $\Delta P = 14\text{ MPa}$; pemastian gerak halus tanpa macet akibat distorsi perakitan; pemberian nomor seri pasangan agar tidak tertukar [S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Test bench hidraulik, selective assembly (match-fit), hysteresis gerak, nomor seri pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan uji: (1) bilas dan saring fluida uji (ISO 4406 sesuai kebutuhan); (2) stabilkan suhu oli pada $40\ ^\circ\text{C}$; (3) beri tekanan nominal dan catat laju tetes selama 1 menit; (4) bandingkan hasil dengan batas desain dan nilai teoretis $1{,}979\text{ mL/min}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rakitan bernomor seri SV-014 mencatat kebocoran aktual 2,4 mL/min (sedikit di atas nilai konsentris 1,979 mL/min akibat eksentrisitas kecil) dan lolos batas maksimal 4,0 mL/min. Latihan: identifikasi alasan mengapa spool SV-014 tidak boleh dipasangkan sembarang dengan sleeve SV-019.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji penerimaan manufaktur dasar; sertifikasi komponen kedirgantaraan/medis di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi studi kasus komponen presisi pertama sebelum masuk ke jig & fixture (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kebocoran dengan oli dingin ruang (~25 °C) sehingga viskositas jauh lebih tinggi dan hasil uji tampak lebih baik dari operasi nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Studi Kasus Komponen Presisi II — Jig Pemesinan dan Fixture Perakitan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rekayasa praktis jig pemesinan dan fixture perakitan sebagai komponen presisi pendukung produksi, dengan fokus pada prinsip penempatan 3-2-1, bushing bor dan pin locator, toleransi posisi ISO 2768-1, serta pencegahan deformasi klem.</p>
  <details>
  <summary><h3>A. Prinsip Penempatan 3-2-1 dan Klem Anti-Distorsi</h3></summary>
  <p><strong>Catatan:</strong> Membatasi enam derajat kebebasan benda kerja secara deterministik tanpa mengunci berlebih (over-constraint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 6 titik penahan (3-2-1) dan mengarahkan gaya klem tepat menuju titik tumpuan.</p>
  <h4>Poin bahasan</h4>
  <p>Enam derajat kebebasan (3 translasi, 3 rotasi); 3 titik bidang primer, 2 titik bidang sekunder, 1 titik bidang tersier; penempatan klem langsung di atas support pad agar benda tidak melendut [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DoF (Degrees of Freedom), prinsip 3-2-1, support pad, over-constraint, gaya klem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kinematis: bidang utama (datum A) ditopang 3 titik membentuk segitiga terluas; bidang tepi (datum B) 2 titik sejajar sejauh mungkin; bidang ujung (datum C) 1 titik. Arahkan gaya klem selalu menembus titik tumpuan [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat rumah transmisi ditopang 3 rest pad bawah, 2 pin tepi panjang, dan 1 stop ujung pendek; klem tekan ditempatkan tepat di atas masing-masing rest pad. Latihan: identifikasi potensi goyang atau tekuk jika 4 pad kaku digunakan bersama di bawah pelat tipis tanpa penyetel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip mekanis jig dan fixture manual/mekanis; desain pneumatik/hidraulik otomatis lanjutan berada di luar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan toleransi posisi lubang locator pada Subbab 10.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan klem di antara dua tumpuan pada benda tipis sehingga benda melengkung saat diklem dan kembali memegas setelah dilepas.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Bushing Bor, Pin Locator, dan Perlakuan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan komponen standar tahan aus agar jig tetap akurat selama ribuan siklus bongkar-pasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi round pin dan diamond pin untuk mencegah kemacetan saat pemuatan benda kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan fungsi press-fit vs renewable drill bushing; pasangan satu pin silindris penuh (round pin) dan satu pin belah ketupat (diamond pin) guna mengakomodasi variasi jarak antar-lubang benda kerja [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Round pin, diamond pin, drill bushing, kelonggaran luncur, pengerasan permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan perakitan dua lubang: round pin menahan translasi X dan Y; diamond pin diposisikan sedemikian rupa sehingga hanya menahan rotasi sekitar round pin dan memberi kebebasan pada arah sumbu penghubung kedua lubang [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila jarak dua lubang locator benda kerja memiliki toleransi $\pm 0{,}05\text{ mm}$, pemakaian dua round pin presisi akan memicu kemacetan; penggantian satu pin dengan diamond pin menjamin kelancaran muat tanpa mengorbankan orientasi. Latihan: gambar arah orientasi sisi datar diamond pin relatif terhadap sumbu X.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi komponen standar perkakas; tidak mencakup desain metalurgi pelapisan.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan verifikasi dimensi menggunakan gauge pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang dua pin locator silindris ketat sekaligus sehingga operator harus memukul benda kerja dengan palu untuk memasukkannya.</p>
  </details>
  <details>
  <summary><h3>C. Toleransi Posisi Sesuai ISO 2768-1 Kelas f/m dan GD&amp;T</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan toleransi pemesinan badan fixture secara ekonomis tanpa over-tolerancing pada area non-kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan ISO 2768-1 kelas f/m untuk dimensi umum serta GD&T ketat khusus pada lubang pin dan bushing.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan 1/3 hingga 1/5 (tolerance budgeting): akurasi jig harus jauh lebih ketat dari toleransi benda kerja; contoh penerapan ISO 2768-m ($\pm 0{,}3\text{ mm}$ untuk 30–120 mm) pada sisi luar non-fungsional, dan posisi presisi ($\pm 0{,}01\text{–}0{,}02\text{ mm}$) pada pin locator [S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO 2768-1 (kelas f, m, c), true position (TP), aturan budget toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Budget sederhana: bila toleransi posisi lubang benda kerja adalah $\pm 0{,}15\text{ mm}$, maka toleransi posisi bushing pada jig idealnya dijaga $\le \pm 0{,}03\text{ mm}$ (seperlima toleransi produk) [S-3][S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat dasar fixture 200 × 150 mm diberi toleransi luar ISO 2768-m ($\pm 0{,}5\text{ mm}$ untuk >120–400 mm), namun jarak antar dua lubang bushing utama diberi toleransi khusus $\pm 0{,}015\text{ mm}$. Latihan: tentukan toleransi ISO 2768-f dan m untuk dimensi nominal 50 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis ISO 2768-1 pada perkakas bantu; tidak membahas analisis tumpukan statistik Monte Carlo penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke prinsip penghematan biaya pemesinan di Bab 14 dan lessons learned Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan toleransi $\pm 0{,}02\text{ mm}$ pada semua dimensi luar pelat dasar jig yang tidak bersentuhan dengan benda kerja.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Deformasi Elastis Akibat Gaya Klem dan Gaya Potong</h3></summary>
  <p><strong>Catatan:</strong> Menjamin kekakuan pelat dasar dan lengan klem agar tidak melendut melewati batas toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi lendutan sederhana pelat/braket penahan fixture saat menerima beban pemotongan dan penjepitan.</p>
  <h4>Poin bahasan</h4>
  <p>Sumber gaya: gaya potong spindel, torsi pengeboran, dan gaya klem operator; pengaruh ketebalan pelat ($I \propto t^3$); penggunaan gusset pengaku untuk meningkatkan kekakuan tanpa menaikkan berat drastis [S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Defleksi ($\delta$), modulus elastisitas baja ($E \approx 200\text{ GPa}$), momen inersia $I$, gusset.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konsep perbandingan kekakuan lentur: menggandakan ketebalan pelat dasar dari $t$ ke $2t$ meningkatkan kekakuan sebesar $2^3 = 8\times$ lipat [S-3]. Evaluasi gaya horizontal diarahkan ke pin stop kaku, bukan hanya mengandalkan gesekan klem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: braket L tipis tanpa gusset melendut 0,08 mm saat pengeboran berat—melebihi toleransi produk 0,05 mm; penambahan satu pelat gusset segitiga menurunkan defleksi ke $< 0{,}01\text{ mm}$. Latihan: usulkan perbaikan desain pada clamp arm yang terlalu panjang agar lendutan berkurang minimal setengahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi analitis kekakuan dasar; pemodelan FEA non-linier berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan akurasi produk yang dihasilkan dan diverifikasi di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan gaya gesek klem atas untuk menahan seluruh gaya dorong pemotongan horizontal alih-alih menyediakan pin penahan (stop).</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi Pengulangan Pemasangan (Repeatability) Fixture</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara empiris bahwa fixture menghasilkan posisi konsisten setiap kali benda kerja dilepas dan dipasang ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji repeatability 5–10 siklus bongkar-pasang menggunakan dial indicator atau CMM.</p>
  <h4>Poin bahasan</h4>
  <p>Uji pasang-lepas benda kerja referensi yang sama; pengukuran sebaran posisi X, Y, Z; evaluasi kebersihan alas rest pad dari geram; penandaan nomor identitas dan jadwal kalibrasi berkala [S-3][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Repeatability, sebaran rentang ($R_{\text{rep}}$), benda uji referensi, checklist perawatan fixture.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) bersihkan alas rest pad; (2) pasang benda uji referensi dan klem dengan torsi sama; (3) ukur 3 titik koordinat kritis; (4) lepas dan ulangi sebanyak 5–10 kali; (5) pastikan rentang maksimum $R_{\text{rep}} \le 10\%$ dari toleransi produk [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji 10 kali pasang-lepas pada jig bor menunjukkan rentang posisi lubang maksimum 0,014 mm terhadap toleransi produk 0,20 mm (7%), dinyatakan lulus untuk produksi. Latihan: identifikasi penyebab utama bila pengukuran pertama hingga ke-10 mulai bergeser searah secara bertahap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian fungsional fixture di bengkel; konsep statistik Gauge R&R lengkap dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 menuju alat ukur fungsional gauge pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fixture otomatis akurat setelah selesai dimesin tanpa pernah menguji pengulangan posisi dengan benda kerja nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus Komponen Presisi III — Gauge Go/No-Go dan Alat Ukur Fungsional</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah pembuatan alat ukur atribut (Go/No-Go) sebagai komponen presisi berakurasi tinggi, mencakup alokasi zona toleransi, pemilihan material tahan aus, analisis ekspansi termal terhadap perubahan suhu ruang, dan prosedur kalibrasi awal.</p>
  <details>
  <summary><h3>A. Perbedaan Plug, Ring, dan Snap Gauge dengan Alat Ukur Variabel</h3></summary>
  <p><strong>Catatan:</strong> Memilih metode inspeksi atribut yang cepat untuk produksi dibanding pengukuran variabel kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi Go/No-Go gauge untuk verifikasi batas ekstrem dan keterbatasannya dalam analisis tren proses.</p>
  <h4>Poin bahasan</h4>
  <p>Plug gauge untuk lubang, ring gauge untuk poros, snap gauge untuk tebal/diameter luar cepat; prinsip Taylor tentang pengecekan envelope batas maksimum material (MMC) oleh sisi Go dan batas minimum material (LMC) oleh sisi No-Go [S-2][S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Plug gauge, ring gauge, snap gauge, MMC (Maximum Material Condition), LMC (Least Material Condition).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan operasional inspeksi atribut: sisi Go harus masuk mulus tanpa dipaksa pada seluruh panjang lubang; sisi No-Go tidak boleh masuk (atau hanya menggigit tepi chamfer sangat dangkal sesuai standar) [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lini produksi sleeve Ø 16,012 ± 0,006 mm, plug gauge Go Ø 16,006 mm memeriksa sekaligus ukuran minimum dan kelurusan lubang (envelope). Latihan: jelaskan mengapa Go/No-Go gauge tidak dapat digunakan sendiri untuk menghitung indeks $C_{pk}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pembuatan dan pemakaian gauge sederhana; perancangan alat ukur optik otomatis berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan inspeksi cepat bagi spool valve (Bab 9) dan dirujuk ke teori metrologi Buku 28.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai sisi Go sebagai alat meluruskan lubang dengan memukulnya masuk, yang merusak baik produk maupun gauge.</p>
  </details>
  <details>
  <summary><h3>B. Alokasi Zona Toleransi Pembuatan dan Batas Keausan Gauge</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran pembuatan gauge agar cukup aman secara statistik tanpa menolak terlalu banyak produk bagus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung zona toleransi pembuatan sisi Go dan No-Go beserta batas keausannya (wear allowance).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep aturan 10% (toleransi pembuatan gauge jauh lebih ketat dari toleransi benda kerja); penambahan wear allowance pada sisi Go karena lebih sering bergesekan; pengecekan batas penolakan saat gauge menua [S-3][S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi pembuatan gauge ($T_g$), wear allowance ($w$), pita pengaman batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasi praktis sederhana (konsep ISO 1938): $T_g \approx 0{,}10\,T_{\text{part}}$ pada masing-masing sisi, dengan tambahan keausan $w \approx 0{,}05\,T_{\text{part}}$ ke arah dalam material untuk sisi Go [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk lubang $20{,}000 \pm 0{,}050\text{ mm}$ ($T_{\text{part}} = 0{,}100\text{ mm}$), sisi Go dimulai di atas batas 19,950 mm dengan toleransi pembuatan $0{,}010\text{ mm}$ sehingga berumur pakai lebih panjang sebelum aus melewati batas bawah. Latihan: tentukan batas dimensi sisi No-Go untuk lubang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ilustratif prinsip alokasi; tabel kode IT lengkap ISO 1938 dirujuk ke Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan target penggerindaan dan lapping pada Subbab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat sisi Go tepat pada batas bawah tanpa wear allowance sehingga gauge langsung tidak valid setelah beberapa kali pemakaian.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Baja Perkakas Stabil dan Pelapisan Tahan Aus</h3></summary>
  <p><strong>Catatan:</strong> Memastikan gauge mempertahankan akurasi mikrometer dari keausan gesek maupun perubahan dimensi mikrostruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih material baja gauge (mis. O1/D2/SKD11 atau karbida) dan perlakuan stabilisasi kriogenik ringan.</p>
  <h4>Poin bahasan</h4>
  <p>Kekerasan tinggi 60–64 HRC untuk ketahanan gores; siklus stabilisasi termal guna menekan transformasi austenit sisa yang memicu pembengkakan ukuran jangka panjang; opsi pelapisan hard chrome atau TiN untuk produksi volume besar [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baja perkakas O1/D2, stabilisasi dimensi, hard chrome, karbida tungsten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan manufaktur gauge: bubut/frais kasar → hardening & tempering ganda → stabilisasi suhu rendah (bila diperlukan presisi ultra) → cylindrical/surface grinding → lapping akhir → penandaan laser non-destruktif [S-3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: snap gauge baja O1 yang dikeraskan ke 62 HRC diberi lapping halus hingga $R_a < 0{,}1\ \mu\text{m}$ agar gesekan saat pengukuran rendah dan tidak meninggalkan goresan pada produk aluminium. Latihan: bandingkan keunggulan plug gauge karbida dibanding baja D2 untuk memeriksa ribuan lubang cor besi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan material dan alur pemesinan gauge; proses elektrokimia pelapisan industri di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan kestabilan ukuran saat uji kalibrasi di Subbab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan baja karbon biasa dengan case hardening tipis yang cepat menipis dan berubah ukuran saat re-lapping.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Ekspansi Termal pada Pengukuran Presisi dan Gauge</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kesalahan sistematis panjang akibat selisih suhu bengkel terhadap suhu referensi standar 20 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran panjang baja ($\Delta L_{\text{th}}$) dan menetapkan waktu tunggu stabilisasi termal.</p>
  <h4>Poin bahasan</h4>
  <p>Suhu referensi metrologi standar ISO 1 ($20\ ^\circ\text{C}$); perbedaan suhu bengkel tropis di Indonesia (25–30 °C) tanpa AC; koefisien muai termal baja $\alpha = 11{,}5 \times 10^{-6}\text{ /K}$; pemakaian sarung tangan atau pegangan insulator agar panas tangan tidak memuai gauge [S-3][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu referensi ($20\ ^\circ\text{C}$), $\Delta T$ (K), $\alpha$ ($\text{K}^{-1}$), $\Delta L_{\text{th}}$ ($\mu$m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan ekspansi termal linier: $\Delta L_{\text{th}} = L \cdot \alpha \cdot \Delta T$ [S-3]. Bila bahan benda uji berbeda (mis. aluminium $\alpha \approx 23\times 10^{-6}\text{ /K}$), perhitungkan selisih muai kedua bahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: baja sepanjang $L = 100\text{ mm}$ mengalami perubahan suhu $\Delta T = 5\text{ K}$ (25 °C dibanding 20 °C) akan memuai $\Delta L_{\text{th}} = 100 \times 11{,}5\times 10^{-6} \times 5 = 0{,}00575\text{ mm} = 5{,}75\ \mu\text{m}$. Pada komponen bertoleransi $\pm 5\ \mu\text{m}$, kesalahan suhu saja sudah melampaui toleransi! Latihan: hitung $\Delta L_{\text{th}}$ untuk gauge aluminium sepanjang 100 mm pada $\Delta T = 5\text{ K}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan termal satu dimensi linier; pemodelan distribusi suhu 3D di dalam blok cetakan tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar prosedur perendaman termal 20 °C pada ruang CMM di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memegang bodi baja snap gauge secara langsung dengan telapak tangan telanjang selama beberapa menit sebelum mengukur komponen presisi.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Kalibrasi Awal, Sertifikasi Internal, dan Penandaan Status</h3></summary>
  <p><strong>Catatan:</strong> Menjamin ketertelusuran ukuran gauge sejak diterima dari bengkel hingga keluar dari masa pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun catatan identifikasi, hasil kalibrasi awal, dan aturan penandaan warna/tag status gauge.</p>
  <h4>Poin bahasan</h4>
  <p>Penomoran seri unik yang diukir pada gagang (bukan bidang ukur); verifikasi dengan mikrometer kalibrasi atau CMM di ruang terkendali 20 °C; penetapan interval re-kalibrasi berdasarkan frekuensi pakai; karantina segera bagi gauge yang jatuh atau lewat batas aus [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketertelusuran (traceability), nomor seri, interval kalibrasi, status OK/KARANTINA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rilis gauge: (1) bersihkan dengan pelarut dan lap bebas serat; (2) rendam termal minimal 2 jam di ruang 20 °C; (3) ukur minimal 2 bidang tegak lurus dan 3 posisi aksial; (4) simpan laporan ukur dan tempel label tanggal kalibrasi berikutnya [S-5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: plug gauge PG-021 terukur $\varnothing 19{,}954\text{ mm}$ pada depan, tengah, belakang (variasi $0{,}5\ \mu\text{m}$) dan diberi label hijau berlaku 6 bulan untuk pemakaian harian. Latihan: tentukan tindakan yang wajib diambil jika operator tidak sengaja menjatuhkan ring gauge master ke lantai beton.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan status teknis gauge; akreditasi laboratorium ISO/IEC 17025 lengkap di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok studi kasus komponen presisi (Bab 9–11) dan membuka pembahasan rantai vendor (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memakai gauge produksi hingga bertahun-tahun tanpa kalibrasi berkala atau tetap memakai gauge yang pernah terbentur keras.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Rantai Outsourcing Manufaktur di Indonesia</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan praktik mengelola rantai pasok teknis antara die shop, job shop CNC, jasa EDM, dan heat treatment di Indonesia, mulai dari paket RFQ yang jelas hingga audit teknis, kontrol WIP, dan perlindungan kekayaan intelektual.</p>
  <details>
  <summary><h3>A. Pemetaan Ekosistem Die Shop, Job Shop CNC, EDM, dan Heat Treatment</h3></summary>
  <p><strong>Catatan:</strong> Memahami pembagian spesialisasi vendor lokal di klaster industri untuk menyusun rantai produksi efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kapabilitas inti tiap jenis vendor dan merancang alur outsourcing antar-bengkel yang realistis.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik klaster industri perkakas (mis. Cikarang, Karawang, Bandung, Surabaya, Batam); pembagian kerja antara die shop terintegrasi vs job shop CNC murni vs bengkel jasa EDM/wire-cut vs vendor heat treatment vakum; pertimbangan waktu transit antar-vendor [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Die shop, job shop CNC, jasa EDM, vendor heat treatment, transit WIP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi pemecahan paket: hindari memecah operasi mikro ke terlalu banyak vendor bila toleransi datum ketat; satukan roughing-finishing-EDM pada satu fasilitas terintegrasi atau pastikan sistem pallet datum seragam [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek cetakan ABS sederhana dapat dikerjakan oleh satu die shop utama untuk CNC/EDM/fitting, sementara pengerasan baja (heat treatment) dan pelapisan diserahkan ke vendor khusus terdekat. Latihan: petakan risiko keterlambatan jika roughing, hardening, finishing, dan EDM dilakukan di 4 kota berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan teknis rantai manufaktur; strategi bisnis penjualan jasa machining berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konteks langsung perbandingan biaya dan waktu lokal vs impor pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih vendor berdasarkan tarif per jam termurah tanpa memverifikasi ketersediaan mesin heat treatment atau alat inspeksi CMM di sekitarnya.</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi Paket RFQ dan Gambar Kerja 2D/3D yang Tidak Ambigu</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan celah interpretasi teknis saat meminta penawaran dari beberapa vendor lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun paket RFQ (Request for Quotation) lengkap agar perbandingan harga dan waktu antar-vendor sebanding.</p>
  <h4>Poin bahasan</h4>
  <p>Isi wajib RFQ: file 3D netral (STEP) dengan nomor revisi terkunci, gambar 2D bertoleransi GD&T dan kelas ISO 2768-1, spesifikasi material + sertifikat baja, volume produksi/target umur cetakan, target tanggal T0, serta persyaratan laporan FAI [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RFQ (Request for Quotation), file STEP, mill certificate, ISO 2768-1, FAI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip apple-to-apple: setiap pemasok menerima paket gambar revisi yang sama persis beserta format rincian biaya (material baja, mold base, CNC, EDM, HT, fitting, trial) dan jadwal mingguan [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu vendor menawar Rp 80 juta namun mengecualikan biaya uji T0 dan sertifikat baja, sedangkan vendor lain menawar Rp 95 juta sudah termasuk semuanya—paket RFQ terstruktur mengungkap perbedaan lingkup ini sejak awal. Latihan: susun daftar 8 lampiran wajib dalam satu folder RFQ cetakan injeksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Spesifikasi teknis RFQ; klausul hukum pengadaan korporat dibahas di luar 12 bidang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dokumentasi awal Bab 1.E dengan audit teknis vendor di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim tangkapan layar foto CAD via aplikasi pesan singkat untuk meminta estimasi harga komponen presisi.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Audit Kapabilitas Teknis Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesiapan nyata bengkel secara langsung sebelum menyerahkan blok baja mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa audit teknis cepat terhadap mesin, alat ukur, dan sistem pemeliharaan vendor.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi fisik dan kebersihan mesin CNC/EDM; ketersediaan alat ukur terkalibrasi (CMM, kaliper, dial indicator, surface roughness tester); keteraturan penandaan WIP dan revisi gambar; kompetensi operator CAM dan fitter berpengalaman [S-1][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit kapabilitas, kalibrasi aktif, WIP tagging, kemampuan mesin (toleransi aktual).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penilaian 4 pilar: (1) akurasi & perawatan mesin; (2) kendali alat ukur & kalibrasi (cek stiker tanggal kalibrasi); (3) disiplin gambar kerja/revisi di lantai produksi; (4) bukti rekam jejak proyek sejenis yang pernah lulus T1 [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah bengkel memiliki mesin CNC baru namun seluruh mikrometernya tidak memiliki stiker kalibrasi dan gambar kerja masih memakai revisi lama tercoret pena—risiko tinggi untuk spool valve presisi. Latihan: susun 6 pertanyaan teknis kunci yang harus diajukan saat kunjungan audit ke die shop.</p>
  <h4>Batas Cakupan</h4>
  <p>Penilaian teknis operasional; audit keuangan atau kepatuhan pajak pemasok berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi risiko kegagalan kualitas dan keterlambatan jadwal pada Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui pemasok hanya berdasarkan foto brosur mesin tanpa memeriksa keberadaan alat ukur dan disiplin ruang inspeksi.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Serah-Terima WIP dan Manajemen Risiko Keterlambatan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga jadwal 6 minggu tetap terkendali melalui pemantauan tonggak (milestone) teknis, bukan sekadar janji tanggal kirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan jadwal milestone mingguan dan bukti foto/laporan progres untuk proyek outsourcing.</p>
  <h4>Poin bahasan</h4>
  <p>Tonggak wajib: (M1) kedatangan baja & sertifikat; (M2) selesai roughing & inspeksi pra-HT; (M3) hasil HRC pasca-HT; (M4) selesai CNC finishing & EDM; (M5) spotting & perakitan; (M6) uji T0 & laporan dimensi [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Milestone (M1–M6), buffer waktu, inspeksi pra-kirim, bottleneck.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemantauan: minta foto fisik aktual beserta laporan ukur singkat di setiap akhir milestone. Jika M2 atau M3 molor $> 3\text{ hari}$, segera aktifkan jadwal lembur terkendali atau alihkan operasi sekunder ke vendor cadangan [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: verifikasi M3 mendeteksi vendor HT terlambat 4 hari akibat antrean tungku; penyesuaian jadwal shift malam pada CNC finishing menyelamatkan target T0 minggu ke-6. Latihan: buat tabel pelacakan milestone M1–M6 dengan kolom bukti wajib untuk proyek spool valve.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi teknis proyek; manajemen logistik ekspor-impor kontainer penuh berada di luar cakupan inti buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keakuratan estimasi lead time pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Baru menghubungi pemasok satu hari sebelum tanggal pengiriman yang dijanjikan dan menemukan blok baja bahkan belum di-finishing.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Perlindungan Kekayaan Intelektual Desain Cetakan</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan file CAD dan gambar produk dari penyalinan atau kebocoran selama proses outsourcing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan langkah teknis minimisasi risiko kebocoran data CAD saat berkolaborasi dengan vendor.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan data (hanya mengirim file fitur rongga yang dibutuhkan vendor tertentu, bukan seluruh perakitan produk); pemberian watermark nomor revisi dan nama penerima pada gambar PDF; perjanjian kerahasiaan (NDA) sebelum pengiriman data inti; pembatasan akses unduhan tautan cloud [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>NDA (Non-Disclosure Agreement), watermark teknis, prinsip need-to-know, file CAD terisolasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur berbagi aman: (1) pastikan NDA aktif sebelum file 3D dikirim; (2) hapus fitur perakitan internal yang tidak relevan dari model STEP untuk vendor EDM; (3) cantumkan identitas vendor pada header gambar PDF; (4) arsipkan bukti serah-terima dan pengembalian file [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: vendor jasa wire-cut hanya menerima kontur 2D profil insert tanpa seluruh perakitan housing elektronik sehingga kerahasiaan produk terjaga. Latihan: identifikasi bagian data mana yang boleh dan tidak boleh dikirim ke vendor heat treatment.</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah pencegahan teknis dasar di lantai rekayasa; litigasi sengketa hak kekayaan intelektual di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi panduan outsourcing Indonesia sebelum masuk ke metrologi produk di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim file perakitan master lengkap melalui grup chat umum tanpa watermark atau kesepakatan kerahasiaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Metrologi Produk untuk Verifikasi Cetakan dan Komponen Presisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan penerapan praktis metrologi produk untuk memvalidasi dimensi cetakan, spool valve, jig, dan gauge menggunakan standar ISO 10360-2 dan FAI, sambil menegaskan batasnya agar tidak mengulang teori metrologi dasar dari Buku 28.</p>
  <details>
  <summary><h3>A. Batas Rujukan ke Buku 28 dan Pemilihan Strategi Pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi pembagian cakupan antara teori metrologi (Buku 28) dan verifikasi praktis proyek di buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tingkat instrumen yang sesuai dengan rasio toleransi tanpa mengulang materi dasar metrologi.</p>
  <h4>Poin bahasan</h4>
  <p>Rujukan teori ketidakpastian pengukuran (GUM), kalibrasi interferometer, dan klasifikasi alat ukur lanjut ke Buku 28; fokus bab ini pada eksekusi verifikasi cetakan dan komponen presisi di bengkel [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio toleransi-akurasi (TUR / aturan 1:10), verifikasi praktis, Buku 28.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis pemilihan alat (1:10 rule): resolusi dan akurasi alat ukur idealnya $\le \frac{1}{10}$ (atau minimal $\frac{1}{5}$ untuk bengkel) dari lebar toleransi fitur yang diperiksa [S-3][S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kaliper digital (resolusi 0,01 mm, akurasi ~0,02–0,03 mm) memadai untuk toleransi umum $\pm 0{,}20\text{ mm}$, namun TIDAK memadai untuk spool valve $\pm 0{,}003\text{ mm}$ yang menuntut CMM/air gauge/mikrometer khusus. Latihan: pilih alat ukur yang paling tepat untuk toleransi $\pm 0{,}05\text{ mm}$ dan $\pm 0{,}005\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis pada tiga studi kasus buku ini; penurunan statistik ketidakpastian pengukuran lengkap berada di Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil pemesinan Bab 5–11 dengan keputusan penerimaan FAI pada Subbab 13.E–F.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kaliper digital biasa untuk memvalidasi fitur presisi bertoleransi $\pm 0{,}01\text{ mm}$.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Kaliper, Mikrometer, Bore Gauge, dan CMM Berdasarkan Toleransi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kemampuan nyata setiap instrumen ukur bengkel agar hasil validasi dapat dipercaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan instrumen ukur yang tepat bagi setiap fitur cetakan injeksi, spool valve, jig, dan gauge.</p>
  <h4>Poin bahasan</h4>
  <p>Kaliper (dimensi eksterior/interior kasar, step, kedalaman); mikrometer luar (poros/tebal presisi); dial bore gauge (lubang/kebulatan); surface roughness tester ($R_a$/$R_z$); CMM (profil bebas 3D, true position, datum A-B-C) [S-3][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kaliper, mikrometer, bore gauge, roughness tester, CMM (Coordinate Measuring Machine).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan efisiensi inspeksi: gunakan alat ukur tangan terkalibrasi untuk cek cepat di mesin (in-process), lalu lakukan pengukuran geometri kompleks 3D dan datum A-B-C di CMM untuk laporan akhir [S-5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada housing ABS, tebal dinding diukur mikrometer bola, sudut draft dan posisi boss diukur CMM, dan kekasaran kosmetik dicek dengan stylus roughness tester. Latihan: buat tabel pemilihan alat ukur untuk 5 fitur berbeda pada spool valve hidraulik.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan operasional alat ukur; prinsip konstruksi optik dan sensor internal dijelaskan pada Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari anggaran kesalahan CMM pada Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan mikrometer untuk memeriksa permukaan lembut/lentur plastik dengan gaya putar berlebihan sehingga terjadi deformasi tekan.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi ISO 10360-2 dan Anggaran Kesalahan CMM (MPE_E0)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas kesalahan maksimum yang diizinkan pada CMM untuk menentukan kelayakan pengukuran fitur presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai $\text{MPE}_{E0}$ CMM sesuai spesifikasi ISO 10360-2 pada panjang ukur tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi uji penerimaan dan verifikasi ulang CMM menurut ISO 10360-2 (pengukuran 5 panjang gauge block pada 7 lokasi ruang, total 105 pengukuran); interpretasi rumus pabrikan $\text{MPE}_{E0} = A + L/K$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ISO 10360-2, $\text{MPE}_{E0}$ ($\mu$m), panjang ukur $L$ (mm), probe stylus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus kesalahan maksimum pengukuran panjang: $\text{MPE}_{E0} = A + \frac{L}{K}$ (dalam $\mu$m, dengan $L$ dalam mm) [S-5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terverifikasi: CMM kelas bengkel presisi dengan $\text{MPE}_{E0} = 2{,}0 + L/350\ \mu\text{m}$ memiliki batas kesalahan $\text{MPE}_{E0} = 2{,}0 + 120/350 = 2{,}34\ \mu\text{m}$ pada $L = 120\text{ mm}$ dan $2{,}0 + 300/350 = 2{,}86\ \mu\text{m}$ pada $L = 300\text{ mm}$. Latihan: evaluasi apakah CMM tersebut layak untuk memeriksa toleransi panjang $\pm 5\ \mu\text{m}$ pada benda 300 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan spesifikasi standar ISO 10360-2 untuk seleksi alat ukur; prosedur pengujian kalibrasi internal lengkap berada di Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait erat dengan keandalan laporan FAI di Subbab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angka resolusi layar CMM (0,1 $\mu$m) sama dengan akurasi volumetrik mesin tanpa mengecek nilai $\text{MPE}_{E0}$.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur Perendaman Termal 20 °C dan Pencegahan Bias Penjepitan</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan kesalahan sistematis lingkungan ruang ukur sebelum mengambil data CMM atau gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun prosedur stabilisasi suhu benda uji serta mencegah distorsi akibat gaya klem terlalu kuat.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang ukur terkendali $20\ ^\circ\text{C} \pm 1\text{ K}$ (untuk presisi tinggi); waktu perendaman termal (thermal soaking) sesuai massa blok baja; bahaya aliran angin AC langsung pada benda uji; teknik penjepitan ringan bebas distorsi pada meja granit CMM [S-3][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Thermal soaking, bias penjepitan, meja granit, suhu standar $20\ ^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis perendaman: blok baja cetakan tebal 50–100 mm membutuhkan waktu stabilisasi beberapa jam (lazimnya 4–12 jam tergantung selisih suhu awal) di dalam ruang CMM sebelum pengukuran resmi dilakukan [S-5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: blok baja 100 mm yang baru keluar dari proses EDM hangat (25 °C) langsung diukur di ruang 20 °C menghasilkan kesalahan $\Delta L_{\text{th}} = 5{,}75\ \mu\text{m}$ (sesuai perhitungan Bab 11.D). Latihan: rancang tata letak penopang 3 titik untuk meletakkan pelat tipis agar tidak melengkung di atas meja CMM.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur kontrol lingkungan operasional; tidak membahas rekayasa sistem HVAC ruang bersih.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perhitungan termal Bab 11.D dengan validasi FAI Subbab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan komponen langsung di depan hembusan AC agar cepat dingin sehingga suhu permukaan luar dingin namun inti baja masih hangat.</p>
  </details>
  <details>
  <summary><h3>E. Penyusunan Laporan Inspeksi Artikel Pertama (FAI)</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan seluruh dimensi kritis dan GD&T dalam satu laporan terverifikasi sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel FAI (First Article Inspection) dengan penomoran balon (ballooned drawing) yang dapat dilacak.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan setiap dimensi pada gambar 2D dengan nomor balon unik; pencatatan nominal, batas atas/bawah, nilai aktual, deviasi, alat ukur yang dipakai, dan status OK/NG; lampiran sertifikat baja dan uji kekerasan [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FAI (First Article Inspection), ballooned drawing, batas atas/bawah (USL/LSL), deviasi aktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format wajib baris FAI: [No. Balon] | [Karakteristik] | [Nominal & Toleransi] | [Hasil Ukur] | [Deviasi] | [Alat Ukur & No. Seri] | [Status: OK / NG] [S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fitur No. 3 panjang rongga housing memiliki target $120{,}720 \pm 0{,}020\text{ mm}$, terukur CMM $120{,}712\text{ mm}$ (deviasi $-0{,}008\text{ mm}$, status OK). Latihan: tandai 5 nomor balon pada sketsa blok cavity dan susun format tabel FAI-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Dokumentasi teknis penerimaan sampel pertama; manajemen SPC produksi massal di luar cakupan inti bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat penutupan milestone M6 di Bab 12 dan laporan T1 di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hasil 'OK' tanpa mencantumkan angka pengukuran aktual dan nomor seri alat ukur yang dipakai.</p>
  </details>
  <details>
  <summary><h3>F. Keputusan Terima, Tolak, atau Rework Berbasis Data Metrologi</h3></summary>
  <p><strong>Catatan:</strong> Mengambil keputusan disposisi teknis yang objektif ketika hasil pengukuran berada dekat batas toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan zona penjagaan (guard band) sederhana untuk menentukan keputusan terima, rework, atau scrap.</p>
  <h4>Poin bahasan</h4>
  <p>Pertimbangan ketidakpastian alat ukur saat nilai aktual berada tepat di tepi batas toleransi; kategori disposisi: Use-As-Is (dengan persetujuan teknik/MRB), Rework (dapat diperbaiki), Scrap (ditolak permanen) [S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Guard band, disposisi (Accept / Rework / Scrap / Use-As-Is), zona abu-abu (marginal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keputusan sederhana: bila nilai terukur jatuh di dalam pita $\text{USL} - \text{MPE}_{E0}$ s.d. $\text{LSL} + \text{MPE}_{E0}$, aman diterima. Bila jatuh sangat dekat batas (di dalam zona ketidakpastian), ulangi pengukuran atau ajukan evaluasi fungsi MRB [S-5].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang spool terukur 0,002 mm di bawah batas namun masih memiliki efek kebocoran di bawah batas maksimum—tim teknik mengevaluasi apakah dapat diterima bersyarat atau harus di-scrap. Latihan: tentukan disposisi untuk blok cavity dengan satu sudut oversize 0,03 mm di area shut-off.</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka pengambilan keputusan rekayasa; aturan audit kepatuhan hukum medis/aviasi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri bab metrologi dan menghubungkan ke analisis biaya rework pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa operator terus mengukur ulang bagian yang jelas gagal hingga kebetulan muncul satu angka di dalam toleransi (measurement shopping).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Analisis Biaya Teknis dan Waktu Siklus Pemesinan Lokal vs Luar Negeri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan struktur biaya teknis langsung dan waktu siklus total (TCO ilustratif) antara pembuatan cetakan di rantai outsourcing Indonesia melawan impor luar negeri, tanpa membahas strategi bisnis komersial jasa machining.</p>
  <details>
  <summary><h3>A. Struktur Biaya Langsung Jam Mesin CNC, EDM, Grinding, dan Material</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan komponen biaya teknik yang dapat dihitung dari faktor produksi aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci elemen biaya teknis langsung untuk sebuah proyek cetakan injeksi sederhana atau komponen presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya material baja perkakas dan mold base standar; biaya jam mesin CNC roughing/finishing (depresiasi, listrik, operator, pahat habis pakai); biaya jam mesin EDM dan pembuatan elektroda; biaya jasa heat treatment, fitting/polishing, dan uji CMM [S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya langsung teknis, tarif jam mesin ($R_m$), biaya habis pakai (consumables), elektroda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model biaya teknis dasar: $C_{\text{total}} = C_{\text{mat}} + \sum (t_i \cdot R_{m,i}) + C_{\text{HT}} + C_{\text{fit}} + C_{\text{insp}} + C_{\text{rw}}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila waktu CNC aktual meningkat akibat salah pilih step-over terlalu kecil, biaya langsung langsung melonjak secara linier terhadap tarif jam mesin $R_m$. Latihan: identifikasi tiga elemen biaya terbesar pada proyek spool valve dibanding proyek cetakan injeksi sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kalkulasi biaya teknik produksi; tidak membahas penetapan harga jual, margin laba, atau perpajakan perusahaan jasa machining.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi angka pada perbandingan lokal vs impor Subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung biaya material baja tanpa memasukkan biaya pembuatan elektroda tembaga/grafit dan jam kerja polishing manual.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Ilustratif TCO Lokal Indonesia vs Impor Luar Negeri</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa harga dasar impor yang tampak lebih murah dapat menyamai atau melampaui biaya total lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan Total Cost of Ownership (TCO) ilustratif serta waktu kirim antara pemesanan lokal dan impor.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen biaya tersembunyi impor: ongkos kirim udara/laut, bea masuk dan kepabeanan, biaya kunjungan atau komunikasi trial jarak jauh, risiko dan waktu kirim ulang saat revisi T0; keunggulan respons cepat vendor lokal [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>TCO ilustratif, biaya dasar (base price), freight & duty, biaya revisi/kunjungan, lead time.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penjumlahan TCO ilustratif: $C_{\text{TCO}} = C_{\text{base}} + C_{\text{logistik/bea}} + C_{\text{kunjungan/rework}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh ilustratif terverifikasi: opsi lokal Indonesia = Rp 95 jt (cetakan) + Rp 8 jt (kirim & trial) = **Rp 103 jt** dengan lead time **6 minggu**. Opsi impor = Rp 72 jt (harga dasar) + Rp 18 jt (freight/bea) + Rp 14 jt (rework/kunjungan) = **Rp 104 jt** dengan lead time **10 minggu**. Catatan: angka bersifat ilustratif untuk kerangka keputusan rekayasa. Latihan: hitung ulang selisih TCO bila proyek tidak membutuhkan kunjungan trial.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus ilustratif berbasis kerangka rekayasa; bukan kutipan penawaran harga pasar tetap yang berlaku universal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan vendor Bab 12 dengan evaluasi waktu pada Subbab 14.C–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan harga dasar cetakan impor (Rp 72 jt) langsung dengan harga terima jadi lokal (Rp 103 jt) tanpa memasukkan ongkir, bea, dan biaya revisi.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Tersembunyi Rework, Ongkir Darurat, dan Kunjungan Trial</h3></summary>
  <p><strong>Catatan:</strong> Mengukur dampak finansial dan jadwal dari kesalahan teknis kecil saat tahap T0/T1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan biaya risiko rework dan ongkos pengiriman ulang lintas negara ketika revisi baja diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Dampak pengiriman udara darurat untuk blok baja berat; biaya waktu henti peluncuran produk (delayed time-to-market); beban komunikasi beda zona waktu dan bahasa; biaya modifikasi darurat di bengkel lokal untuk cetakan impor [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Time-to-market, freight darurat, biaya koordinasi, biaya modifikasi darurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai ekspektasi biaya risiko: $E[C_{\text{risiko}}] = p_{\text{rw}} \times C_{\text{rw}}$, dengan $p_{\text{rw}}$ probabilitas perlunya perbaikan baja pasca-T0 dan $C_{\text{rw}}$ biaya kirim/rework [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila probabilitas revisi baja T0 adalah 40% dengan biaya perbaikan impor + kirim ulang Rp 25 juta, maka biaya risiko yang diharapkan adalah Rp 10 juta. Latihan: identifikasi kondisi produk mana yang memiliki risiko revisi T0 tinggi sehingga lebih aman dikerjakan lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis risiko teknis proyek tunggal; asuransi kargo internasional di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya prinsip steel-safe (Bab 8.D) dan inspeksi pra-kirim (Bab 12.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan cetakan impor akan langsung 100% sempurna pada T0 tanpa mencadangkan waktu maupun biaya untuk iterasi perbaikan.</p>
  </details>
  <details>
  <summary><h3>D. Model Break-Even dan Penentuan Lead Time Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik keseimbangan antara efisiensi biaya proyek multi-cetakan dan urgensi jadwal peluncuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan skenario kapan opsi lokal lebih unggul dan kapan opsi impor menjadi masuk akal secara teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh kompleksitas dan jumlah set cetakan (multi-mold) terhadap skala ekonomi impor; batasan lead time kritis saat peluncuran produk musiman; kesiapan infrastruktur bengkel lokal untuk mendukung perawatan purnajual [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik impas (break-even), lead time kritis, skala ekonomi, dukungan purnajual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka keputusan 2 sumbu: (1) tingkat urgensi waktu + frekuensi revisi desain (tinggi → lokal); (2) jumlah cetakan identik + desain beku stabil (tinggi → pertimbangkan impor setelah audit teknis) [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cetakan tunggal untuk produk baru yang belum stabil desainnya hampir selalu lebih efisien lokal (6 minggu, mudah revisi), sedangkan paket 4 cetakan desain beku bisa dievaluasi lintas vendor. Latihan: posisikan proyek spool valve prototipe 10 unit pada matriks keputusan lokal vs impor.</p>
  <h4>Batas Cakupan</h4>
  <p>Kerangka keputusan rekayasa manufaktur; tidak mencakup strategi ekspansi perusahaan atau kebijakan makroekonomi perdagangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahan refleksi pada sintesis keputusan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu aturan kaku ('selalu impor' atau 'selalu lokal') tanpa mengevaluasi stabilitas desain dan tenggat waktu.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Sensitivitas Kurs dan Tarif Lembur Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan estimasi TCO terhadap perubahan nilai tukar mata uang asing maupun biaya lembur lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan uji sensitivitas satu variabel (±10% kurs dan lembur) pada tabel TCO proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Sensitivitas biaya impor terhadap pelemahan kurs mata uang asing; sensitivitas biaya lokal terhadap lembur akhir pekan untuk mengejar keterlambatan; pembaruan asumsi sebelum persetujuan anggaran akhir [S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas, fluktuasi kurs, tarif lembur, batas pembalikan keputusan (crossover point).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan biaya total relatif terhadap pergeseran variabel $x$: $\Delta C = S_x \cdot \Delta x$, mis. jika biaya impor dalam valuta asing naik 10%, porsi berbasis valas ikut naik 10% [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kurs melemah 10% pada contoh ilustratif impor (porsi valas Rp 72 jt + Rp 10 jt = Rp 82 jt), maka TCO impor naik +Rp 8,2 jt menjadi Rp 112,2 jt—semakin memperlebar keunggulan opsi lokal (Rp 103 jt). Latihan: hitung kenaikan biaya lokal jika diperlukan 20 jam lembur seharga Rp 250.000/jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji sensitivitas linier sederhana untuk perencanaan teknis; lindung nilai keuangan (hedging) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis biaya teknis dan beralih ke pengendalian mutu proses di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka TCO tunggal tanpa mengecek seberapa cepat keputusan berubah bila kurs atau jam lembur bergeser 10%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengendalian Mutu Proses, Pencegahan Cacat, dan Manajemen Perubahan Teknik (ECN)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan disiplin pencegahan cacat sepanjang rantai produksi melalui titik inspeksi WIP, penerapan prinsip steel-safe, tata kelola Engineering Change Notice (ECN), analisis akar masalah, dan riwayat cetakan (mold passport).</p>
  <details>
  <summary><h3>A. Titik Kendali Inspeksi Antar-Operasi (WIP Gates)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap penyimpangan dimensi sejak dini sebelum nilai tambah pemesinan berikutnya menumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan gerbang inspeksi WIP wajib pada setiap peralihan operasi utama.</p>
  <h4>Poin bahasan</h4>
  <p>Lokasi gerbang inspeksi: pasca-squaring, pasca-roughing, pasca-HT, pasca-CNC finishing, pasca-EDM, pasca-fitting; pencegahan perpindahan blok cacat ke tahap mahal berikutnya [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>WIP gate, stop-point, traveler sheet (kartu jalan proses), hold tag.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penahanan kualitas: setiap operator memeriksa dimensi kunci yang baru saja ia kerjakan lalu menandatangani traveler sheet sebelum blok boleh dipindahkan ke mesin selanjutnya [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memeriksa kedataran bidang bawah dan kekerasan 49 HRC tepat saat blok tiba dari vendor HT mencegah kerusakan pahat CNC finishing senilai jutaan rupiah. Latihan: tentukan satu parameter wajib cek di tiap gerbang WIP untuk produksi spool valve.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kontrol kualitas bengkel perkakas; sistem ERP manufaktur korporat di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat eksekusi milestone M1–M6 dari Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunggu seluruh tahap pemesinan dan perakitan selesai baru melakukan inspeksi pertama di ruang CMM.</p>
  </details>
  <details>
  <summary><h3>B. Penerapan Prinsip Steel-Safe pada Area Kritis Pemesinan</h3></summary>
  <p><strong>Catatan:</strong> Merancang toleransi kerja bengkel agar kesalahan kecil selalu dapat diperbaiki dengan pengurangan baja, bukan pengelasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan offset steel-safe pada dimensi rongga, rusuk, dan ketebalan dinding sebelum pemrograman CAM.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian steel-safe untuk produk plastik (mengurangi baja cavity membuat part lebih besar, mengurangi baja core membuat lubang lebih kecil); area yang sering diberi cadangan steel-safe (snap-fit, rusuk penahan, parting line) [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Steel-safe, offset CAM, pengelasan perbaikan (weld repair), area kritis snap-fit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: bila ketidakpastian susut tinggi pada fitur kritis, geser batas awal baja sebesar $0{,}05\text{–}0{,}10\text{ mm}$ ke arah 'lebih banyak baja' sehingga pasca-T0 mudah dikikis tepat sasaran tanpa las [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lebar slot snap-fit pada produk plastik dibuat sedikit lebih sempit di cetakan awal (baja core ditambah 0,05 mm) agar dapat disetel ulang setelah uji klik T0. Latihan: tentukan arah offset steel-safe untuk diameter luar boss bulat plastik.</p>
  <h4>Batas Cakupan</h4>
  <p>Penerapan praktis pada pemesinan cetakan; detail pengelasan perbaikan tidak dibahas panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan keputusan perbaikan T0 pada Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengikis batas maksimum rongga di tahap CNC awal tanpa menyisakan ruang penyesuaian pasca-trial.</p>
  </details>
  <details>
  <summary><h3>C. Alur Engineering Change Notice (ECN) dan Pelacakan Revisi CAD/CAM</h3></summary>
  <p><strong>Catatan:</strong> Mencegah bentrok versi file saat pelanggan meminta perubahan desain di tengah proses pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur ECN sederhana dari permintaan perubahan hingga pembaruan program CNC dan elektroda.</p>
  <h4>Poin bahasan</h4>
  <p>Pengajuan perubahan formal; evaluasi dampak teknis terhadap baja yang sudah dipotong, elektroda, biaya, dan jadwal; pengarsipan file lama ke folder 'OBSOLETE'; rilis nomor revisi baru ke seluruh lantai produksi [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ECN (Engineering Change Notice), obsolete, kontrol revisi, impact assessment.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan wajib ECN: (1) hentikan sementara operasi fitur terdampak; (2) perbarui model 3D & gambar 2D dengan nomor revisi baru; (3) perbarui program CAM/elektroda; (4) tarik semua cetakan kertas revisi lama dari bengkel [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelanggan mengubah ketebalan rusuk dari 1,5 mm ke 1,8 mm saat tahap semi-finishing; ECN Rev 02 langsung menahan pembuatan elektroda lama agar tidak terbuang sia-sia. Latihan: buat daftar 4 pihak di bengkel yang wajib diberi tahu saat ECN diterbitkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tata kelola perubahan teknis proyek tunggal; sistem PLM skala enterprise di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pencegahan ambiguitas RFQ Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengizinkan perubahan dimensi secara lisan di lantai bengkel tanpa memperbarui file CAD/CAM dan gambar referensi.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Akar Masalah (5-Why / Fishbone) pada Cacat Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menggali penyebab sistemik di balik cacat pemesinan agar tidak terulang pada blok atau batch berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun analisis 5-Why dan diagram tulang ikan (Fishbone/6M) untuk cacat dimensi pemesinan nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori 6M (Man, Machine, Material, Method, Measurement, Mother Nature/Environment); pembedaan tindakan koreksi sementara (containment) vs tindakan pencegahan permanen (corrective action) [S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>5-Why, Fishbone (Ishikawa), 6M, containment, CAPA (Corrective and Preventive Action).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 5-Why: mulai dari gejala terukur (mis. 'lubang oversize 0,04 mm') dan tanyakan 'mengapa' secara faktual berulang hingga menemukan akar proses (mis. 'offset overcut EDM finish belum diperbarui di lembar kerja') [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cacat ukuran cavity melebar 0,06 mm ditelusuri lewat 5-Why: overcut elektroda salah → menggunakan nilai rough pada pass finish → lembar set-up tidak mencantumkan diameter elektroda finish → tindakan permanen menambah kolom wajib cek warna/label elektroda. Latihan: buat diagram 5-Why untuk kasus spool valve yang macet saat uji suhu 40 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Alat analisis rekayasa kualitas dasar; sertifikasi Six Sigma lengkap berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung kompilasi lessons learned pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kelalaian operator sebagai akar masalah terakhir tanpa memperbaiki sistem lembar kerja atau poka-yoke proses.</p>
  </details>
  <details>
  <summary><h3>E. Pencatatan Riwayat Cetakan dan Komponen (Mold Passport)</h3></summary>
  <p><strong>Catatan:</strong> Membangun buku riwayat hidup teknis cetakan yang memudahkan pemeliharaan dan perbaikan di masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun isi minimum mold passport yang diserahkan bersama cetakan saat rilis T1.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas cetakan, berat, ukuran pelat, tonase minimum mesin; sertifikat baja dan kekerasan HRC; peta saluran pendingin; daftar komponen standar (pin ejektor, guide pin, O-ring); log perubahan ECN, perbaikan, dan jumlah shot [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mold passport, daftar suku cadang kritis, log perbaikan, jumlah shot.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur arsip: simpan satu salinan fisik tahan minyak di dekat cetakan (atau QR code terhubung) dan satu salinan digital lengkap bersama file CAD/CAM akhir serta laporan T1 [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika sebuah pin ejektor patah setelah 50.000 shot di pabrik injeksi, mold passport langsung menunjukkan kode diameter, panjang, dan pemasok pengganti tanpa harus membongkar seluruh cetakan untuk mengukur ulang. Latihan: susun daftar 7 item wajib di halaman ringkasan mold passport.</p>
  <h4>Batas Cakupan</h4>
  <p>Dokumentasi serah-terima teknis; manajemen CMMS pabrik penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan serah-terima menuju pemeliharaan produksi massal di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan cetakan jadi ke pabrik injeksi tanpa catatan ukuran komponen pengganti dan parameter T1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Keselamatan Kerja, Ergonomi Bengkel Presisi, dan Pengelolaan Limbah Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kontrol keselamatan operasional wajib di lingkungan pemesinan cetakan dan komponen presisi, termasuk pengangkatan beban berat, uap dielektrik EDM, kabut pendingin CNC, ergonomi meja fitting, limbah B3, serta prosedur LOTO.</p>
  <details>
  <summary><h3>A. Keselamatan Pengangkatan Blok Baja Cetakan dengan Crane/Hoist</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kecelakaan terjatuhnya blok baja berat selama bongkar-pasang di mesin CNC, EDM, dan meja fitting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prosedur rigging dasar dan pemeriksaan eyebolt sebelum mengangkat cetakan.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas beban aman (SWL / WLL); pemilihan eyebolt bahu (shoulder eyebolt) yang terpasang masuk penuh; bahaya sudut angkat sling terlalu landai; larangan berdiri di bawah beban menggantung; pemakaian mold safety strap saat memindahkan cetakan utuh [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SWL/WLL, eyebolt, sling sudut angkat, safety strap, zona bahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan pra-angkat: (1) pastikan ulir lubang angkat bersih dan eyebolt masuk rata hingga bahu; (2) periksa kondisi sling bebas robek/serabut putus; (3) uji angkat 10 cm terlebih dahulu untuk memastikan keseimbangan pusat gravitasi sebelum memindahkannya [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memindahkan blok mold base seberat 250 kg wajib menggunakan dua eyebolt sesuai rating sudut angkat dan jalur lantai dibersihkan dari rintangan. Latihan: sebutkan 3 risiko jika baut biasa digunakan menggantikan eyebolt bersertifikat.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktik keselamatan lantai bengkel perkakas; sertifikasi operator rigger resmi mengikuti regulasi K3 nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan pemasangan mesin pada Bab 7.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengangkat blok cetakan dengan sudut sling sangat datar (< 45°) yang melipatgandakan tegangan tarik pada baut angkat.</p>
  </details>
  <details>
  <summary><h3>B. Pengendalian Percikan, Uap Dielektrik EDM, dan Kabut Pendingin CNC</h3></summary>
  <p><strong>Catatan:</strong> Melindungi kesehatan pernapasan dan mencegah bahaya kebakaran di sekitar mesin pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi risiko kebakaran dielektrik EDM dan paparan kabut oli CNC beserta mitigasi dasarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya titik nyala (flash point) minyak dielektrik EDM dan pentingnya tinggi cairan penutup benda kerja; sistem pemadam otomatis (CO₂/clean agent) pada mesin EDM; ekstraktor kabut oli (mist collector) pada mesin CNC berpenutup; ventilasi lokal [S-2][S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Flash point, mist collector, pemadam otomatis, ventilasi lokal (LEV), APD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan operasi aman EDM: jaga level cairan dielektrik selalu minimal 30–50 mm di atas titik percikan tertinggi, pastikan alarm suhu dan level cairan aktif, serta larang pengoperasian tanpa pengawasan jika proteksi kebakaran tidak berfungsi [S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin Sinker EDM dilengkapi sensor suhu minyak dan tabung pemadam otomatis; operator juga memastikan filter mist collector CNC dibersihkan terjadwal agar uap coolant tidak menyebar ke ruang inspeksi. Latihan: susun 4 langkah tanggap darurat pertama bila terjadi percikan api kecil di permukaan tangki dielektrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Mitigasi risiko operasional bengkel; tidak menggantikan standar hukum K3 industri spesifik atau lembar SDS bahan kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bab Sinker EDM (Bab 6) dan roughing/finishing CNC (Bab 3–5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan Sinker EDM dengan level cairan dielektrik terlalu rendah sehingga percikan terbuka langsung menyulut uap hidrokarbon.</p>
  </details>
  <details>
  <summary><h3>C. Ergonomi Meja Fitting, Polishing, dan Ruang Inspeksi Presisi</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi kelelahan fisik dan risiko cedera otot rangka pada pekerjaan manual yang menuntut ketelitian tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata ketinggian meja kerja, pencahayaan lokal, dan perlindungan debu halus pada area fitting.</p>
  <h4>Poin bahasan</h4>
  <p>Ketinggian meja kerja sesuai posisi berdiri/duduk ergonomis; pencahayaan merata bebas silau untuk mendeteksi goresan poles; penyangga pergelangan tangan; masker partikulat untuk debu batu asah/grafit dan kacamata pelindung [S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ergonomi kerja, pencahayaan tugas (lux), masker debu, penyangga kerja, kelelahan visual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penataan area polishing: (1) gunakan meja putar/clamp yang kokoh agar kedua tangan bebas mengontrol batu asah; (2) sediakan lampu tugas LED terarah tanpa bayangan tajam; (3) sediakan ekstraktor debu lokal saat menggerinda atau memoles kering [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemasangan meja putar berlapis karet di ruang fitting mencegah pekerja membungkuk ekstrem ke satu sisi selama 4 jam proses stoning rongga. Latihan: identifikasi dua potensi gangguan ergonomi di ruang inspeksi manual yang harus segera diperbaiki.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan ergonomi praktis bengkel perkakas; penilaian medis kerja berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung konsistensi kualitas kerja manual pada Bab 7 (Fitting & Polishing).</p>
  <h4>Kesalahan umum</h4>
  <p>Memoles insert logam berat yang tidak dijepit aman di atas pangkuan atau meja licin tanpa penerangan memadai.</p>
  </details>
  <details>
  <summary><h3>D. Pengelolaan Limbah Geram Logam, Minyak Potong, dan Filter Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menangani limbah produksi secara terpilah agar bengkel tetap bersih dan aman bagi lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan limbah logam dapat didaur ulang dari limbah B3 (oli bekas, lumpur EDM, filter).</p>
  <h4>Poin bahasan</h4>
  <p>Pemilahan geram baja vs tembaga/grafit untuk nilai daur ulang; penirisan minyak potong dari geram sebelum masuk wadah; penyimpanan minyak dielektrik bekas, lumpur karbon EDM, dan filter kotor dalam wadah tertutup berlabel B3 di area tahan tumpahan (secondary containment) [S-2][S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Limbah B3, secondary containment, lumpur EDM (sludge), pemilahan geram, SDS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur penanganan limbah: (1) pisahkan geram per jenis logam; (2) tampung oli bekas dan filter dielektrik dalam drum tertutup berlabel jelas; (3) sediakan spill kit di dekat mesin; (4) serahkan limbah B3 hanya ke pengumpul/pengolah berizin [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lumpur karbon halus dari tangki EDM yang mengandung logam berat dikeringkan dari sisa minyak, dikemas dalam drum tertutup, dan dicatat beratnya pada log limbah bulanan. Latihan: bedakan 3 limbah bengkel presisi yang masuk kategori daur ulang vs 3 limbah kategori B3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengelolaan teknis internal bengkel; perizinan regulasi lingkungan hidup nasional merujuk otoritas resmi setempat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga lingkungan kerja bersih yang juga berdampak langsung pada akurasi metrologi (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang sisa cairan pendingin CNC bekas atau lumpur minyak EDM langsung ke saluran drainase air hujan.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur Penguncian dan Pelabelan (LOTO) Saat Penyetelan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Mencegah mesin aktif secara tidak sengaja saat operator melakukan perbaikan, pembersihan, atau penggantian komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan urutan dasar LOTO (Lockout/Tagout) pada mesin CNC, gerinda, dan EDM.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi sumber energi berbahaya (listrik, hidrolik, pneumatik); mematikan saklar utama; pemasangan gembok pribadi dan tag identifikasi oleh pekerja terkait; verifikasi nol energi (try-out) sebelum menyentuh area berbahaya [S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LOTO (Lockout/Tagout), sumber energi tersimpan, zero energy state, gembok pribadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan 5 langkah dasar LOTO: (1) beri tahu operator sekitar; (2) hentikan mesin secara normal dan isolasi sumber energi; (3) pasang gembok & tag nama pribadi; (4) lepaskan energi tersimpan (mis. tekanan udara sisa); (5) uji tombol start untuk memastikan mesin benar-benar mati [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat teknisi mengganti belt spindle CNC atau membersihkan sensor tangki EDM bagian dalam, gembok pribadi wajib terpasang di saklar utama hingga seluruh alat kerja dan tubuh keluar dari mesin. Latihan: sebutkan mengapa tombol 'Emergency Stop' saja tidak cukup menggantikan prosedur LOTO.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip dasar pencegahan kecelakaan pemeliharaan mesin; SOP detail mengikuti spesifikasi pabrikan tiap mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok kendali operasional sebelum masuk ke lessons learned (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan tombol pintu interlock atau emergency stop saat masuk sepenuhnya ke dalam area kerja mesin untuk perbaikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Lessons Learned Rekayasa Pemesinan dan Kesalahan Kritis Studi Kasus</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pelajaran rekayasa paling bernilai dari tiga studi kasus buku—cetakan injeksi, spool valve, serta jig dan gauge—berupa pola kesalahan klasik, kegagalan komunikasi vendor, dan kompromi akurasi versus waktu.</p>
  <details>
  <summary><h3>A. Kompilasi Pelajaran Nyata dari Tahap Desain Menuju Trial T1</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pengalaman proyek selesai menjadi pedoman praktis yang mencegah kesalahan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menarik pelajaran rekayasa terukur dari setiap fase utama proyek cetakan dan komponen presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Kesimpulan kritis dari proyek cetakan ABS 120×80 mm (validasi susut & venting sejak DFM); spool valve (sensitivitas $c^3$ kebocoran & kebersihan burr); jig & gauge (aturan 1:5 toleransi & kontrol termal 20 °C) [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lessons learned, post-mortem teknis, pencegahan berulang, catatan risiko.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format dokumentasi pelajaran: [Fase] | [Gejala/Masalah] | [Akar Penyebab] | [Dampak Waktu/Biaya] | [Aturan Pencegahan Baru] [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelajaran kunci proyek spool valve adalah biaya tambahan 30 menit lapping dan pemeriksaan mikroskop menyelamatkan rakitan dari gagal uji tekanan senilai jutaan rupiah. Latihan: tuliskan 3 lessons learned paling penting dari studi kasus cetakan ABS yang dibahas di Bab 2–8.</p>
  <h4>Batas Cakupan</h4>
  <p>Refleksi teknis rekayasa manufaktur; tidak membahas politik internal organisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh temuan Bab 2–15 menuju kerangka integrasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan catatan kegagalan hanya di kepala teknisi senior sehingga kesalahan yang sama terulang saat personel berganti.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Klasik Kompensasi Susut dan Orientasi Datum yang Hilang</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti dua sumber kesalahan paling mahal dalam proyek cetakan injeksi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala dan cara mencegah salah arah faktor susut serta hilangnya datum pasca-HT.</p>
  <h4>Poin bahasan</h4>
  <p>Salah arah pembagian vs perkalian susut atau lupa menerapkan susut pada salah satu sumbu (X/Y/Z); tidak menggerinda ulang bidang datum setelah heat treatment sehingga fitur EDM meleset dari rongga CNC [S-1][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor susut ($S$), pergeseran datum, referensi ganda, kesalahan sistematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pencegahan ganda: lakukan pengecekan silang ukuran model cavity terhadap ukuran nominal × $(1+S)$ oleh orang kedua sebelum CAM dirilis, dan selalu gunakan pallet zero-point dengan penandaan permanen sudut datum [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu insert cavity diprogram memakai faktor susut 1,006 sementara pasangannya (core) lupa diskalakan, selisih 0,72 mm pada panjang 120 mm akan langsung menghasilkan tabrakan cetakan atau dinding timpang. Latihan: buat aturan pengecekan 2 menit untuk memverifikasi kesamaan skala core dan cavity.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kesalahan geometrik dasar pemesinan cetakan.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali materi Bab 2.C dan Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan ingatan programmer CAM mengenai bagian mana yang sudah diberi faktor susut tanpa mencantumkannya di nama file/dokumen.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan Komunikasi Toleransi Antar-Vendor Die Shop dan Job Shop CNC</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi miskomunikasi gambar kerja yang paling sering memicu scrap saat outsourcing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi titik rawan salah paham antara pemesan, die shop, job shop CNC, dan vendor EDM.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan interpretasi toleransi umum ISO 2768-m vs f; tidak dicantumkannya datum acuan untuk fitur lubang pin; pengiriman file 3D tanpa gambar 2D yang menjelaskan kekerasan, tekstur VDI, atau area poles [S-1][S-4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Miskomunikasi gambar, ambiguitas datum, spesifikasi tersirat, kickoff teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kickoff 15 menit: sebelum vendor mulai memotong baja, lakukan tinjauan singkat bersama gambar 2D untuk mengonfirmasi 3 hal: datum A-B-C, permukaan kritis (ketat/kosmetik), dan metode inspeksi akhir [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang operator CNC lokal melihat sudut dalam tanpa keterangan radius pada gambar 2D lalu memotongnya dengan pahat besar $R=5\text{ mm}$, sehingga insert tidak bisa masuk ke pocket mold base. Latihan: tulis catatan teknis tambahan pada gambar 2D untuk mencegah ambiguitas sudut dalam.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinasi teknis antar-vendor manufaktur; tidak membahas negosiasi hukum kontrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan standar RFQ pada Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan vendor otomatis memahami 'kerjakan yang bagus dan rapi' tanpa mendefinisikan nilai $R_a$, VDI, dan kelas toleransi secara tertulis.</p>
  </details>
  <details>
  <summary><h3>D. Trade-Off Antara Akurasi Berlebih (Over-Tolerancing) dan Waktu Pengerjaan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keseimbangan ekonomis antara ketelitian fungsional dan biaya/waktu siklus mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas toleransi ketat yang tidak perlu untuk mempercepat lead time dan menekan biaya.</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan biaya eksponensial saat toleransi diperketat dari $\pm 0{,}05\text{ mm}$ ke $\pm 0{,}005\text{ mm}$; kapan presisi ultra mutlak diperlukan (land spool valve, pin locator, sisi Go gauge) vs kapan toleransi umum memadai (sisi luar mold base, badan fixture) [S-2][S-3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Over-tolerancing, kurva biaya-toleransi, presisi fungsional, ISO 2768-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai toleransi: untuk setiap toleransi ketat ($< \pm 0{,}02\text{ mm}$), tanyakan 'fungsi mekanis apa yang gagal bila deviasi sebesar $\pm 0{,}05\text{ mm}$?' Bila tidak ada fungsi terganggu, longgarkan ke ISO 2768-f/m [S-3][S-4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melonggarkan toleransi ukuran luar pelat fixture non-kontak dari $\pm 0{,}01\text{ mm}$ ke ISO 2768-m mengeliminasi proses surface grinding mahal tanpa memengaruhi keakuratan posisi lubang bushing sedikit pun. Latihan: periksa 4 dimensi pada gambar jig dan tentukan mana yang wajib ketat vs boleh dilonggarkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip DFM/ekonomi teknik praktis; bukan optimasi biaya akuntansi korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penyeimbang langsung bagi kalkulasi TCO Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan toleransi ketat seragam di seluruh blok judul gambar kerja demi 'berjaga-jaga' padahal justru memicu lonjakan biaya dan penolakan semu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Retrospektif Pascaproyek untuk Standarisasi Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Membakukan evaluasi singkat di akhir setiap proyek untuk memperbarui pustaka standar internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memimpin sesi retrospektif teknis 30 menit pasca-T1 dan memperbarui SOP/template DFM.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan jam mesin aktual vs estimasi awal; daftar revisi yang sebenarnya bisa dicegah sebelum roughing; pembaruan nilai overcut EDM atau faktor susut empiris resin; pengarsipan rapi template CAM dan checklist FAI [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Retrospektif teknis, baseline jam aktual, pustaka empiris, standardisasi template.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penutupan: (1) kumpulkan data jam aktual, scrap/rework, dan laporan T1; (2) diskusikan 3 hal berjalan baik dan 3 hal perlu diperbaiki; (3) perbarui tabel empiris bengkel (mis. susut aktual ABS $0{,}0066$ vs asumsi $0{,}0060$); (4) arsipkan di pustaka proyek [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: catatan retrospektif proyek housing ABS menyimpan nilai susut aktual $0{,}0066\text{ mm/mm}$ pada mesin injeksi spesifik sehingga proyek cetakan ABS serupa berikutnya lebih akurat sejak T0. Latihan: rancang formulir retrospektif satu halaman dengan 5 metrik utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembelajaran rekayasa internal bengkel perkakas; manajemen pengetahuan korporat luas di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelajaran proyek menuju bab integrasi penutup cabang (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung berpindah ke proyek baru tanpa mengevaluasi selisih waktu estimasi versus aktual proyek yang baru selesai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Lintas Disiplin dan Jembatan Menuju Produksi Massal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup cabang Teknik Produksi dan Manufaktur dengan menjelaskan serah-terima cetakan ke lini produksi massal, kebutuhan pemeliharaan preventif, pemetaan antarmuka ke buku tetangga (Buku 28 & Buku 40), serta kesiapan digital manufaktur.</p>
  <details>
  <summary><h3>A. Serah-Terima Mold Passport dari Bengkel Perkakas ke Lini Injeksi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pabrik pengguna menerima seluruh informasi teknis untuk mengoperasikan cetakan secara aman dan stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan paket serah-terima lengkap (cetakan, golden sample, parameter T1, mold passport).</p>
  <h4>Poin bahasan</h4>
  <p>Kelengkapan fisik (pelat, komponen cadangan pin ejektor/O-ring, eyebolt) dan kelengkapan digital (file CAD akhir, laporan FAI/T1, parameter mesin stabil); uji jalan verifikasi singkat (run-at-rate awal) di pabrik pengguna [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paket serah-terima, golden sample, run-at-rate, suku cadang kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur serah-terima: periksa silang daftar fisik dan digital bersama tim maintenance dan produksi injeksi; pastikan parameter proses T1 terdokumentasi sebagai jendela awal operasi [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penyerahan cetakan housing ABS menyertakan 2 unit golden sample terlabel, daftar 6 O-ring waterline, dan buku mold passport. Latihan: susun daftar tanda terima 6 dokumen wajib saat serah-terima komponen presisi ke lini perakitan.</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi teknis bengkel ke produksi; pelatihan operator lini produksi skala pabrik di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan dokumen mold passport dari Bab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim cetakan jadi hanya dengan satu buah produk contoh tanpa melampirkan data parameter T1 dan gambar suku cadang.</p>
  </details>
  <details>
  <summary><h3>B. Pemeliharaan Preventif Cetakan dan Komponen Presisi</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi dan umur pakai cetakan serta gauge selama ratusan ribu siklus produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jadwal pembersihan, pelumasan, dan inspeksi berkala berbasis jumlah shot atau jam pakai.</p>
  <h4>Poin bahasan</h4>
  <p>Pembersihan rutin venting dari endapan gas plastik (gas buildup); inspeksi kebocoran O-ring waterline; pelumasan ulang guide pin/ejektor; pengecekan keausan permukaan shut-off dan kalibrasi ulang gauge produksi [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeliharaan preventif (PM), gas buildup, jadwal berbasis shot, pelumasan kering/ringan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tingkatan PM sederhana: (1) pembersihan harian/tiap shift pada PL dan venting; (2) inspeksi berkala tiap 10.000–25.000 shot (cek guide pin, ejektor, O-ring); (3) overhaul terencana saat penurunan mutu visual mulai terdeteksi [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembersihan saluran venting 0,025 mm secara terjadwal mencegah munculnya burn mark dan flash tipis akibat penumpukan residu ABS. Latihan: buat jadwal PM sederhana untuk cetakan injeksi yang berproduksi 5.000 shot/minggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip perawatan dasar cetakan; manajemen reliabilitas mesin pabrik skala besar di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan jangka panjang komponen yang telah lolos validasi Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan cetakan tanpa pernah membersihkan venting hingga timbul cacat serius yang memaksa penggerindaan ulang darurat.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Antarmuka dengan Buku 28 (Metrologi) dan Buku 40 (Cetakan Penuh)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi integratif buku ini terhadap pustaka tetangga dalam cabang Teknik Produksi dan Manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan kebutuhan mendalam ke buku rujukan yang tepat tanpa menciptakan duplikasi cakupan.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan merujuk ke **Buku 28** (ketidakpastian GUM, kalibrasi CMM lanjut, analisis Gauge R&R statistik); kapan merujuk ke **Buku 40** (perancangan sistem runner, pendinginan konformal, FEA kekuatan cetakan penuh, pembentukan otomotif); kapan merujuk ke **Buku 81** (teori mendalam EDM, laser, AWJ, USM) [S-1][S-5][S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Antarmuka pustaka, Buku 28, Buku 40, Buku 81, peta cakupan cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks navigasi cabang: gunakan Buku 82 untuk mengeksekusi studi kasus pemesinan terintegrasi, lalu lompat ke Buku 28/40/81 bila membutuhkan penurunan teori atau perancangan sistem penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila seorang insinyur perlu menurunkan anggaran ketidakpastian gabungan $u_c$ pengukuran CMM secara formal, ia langsung diarahkan ke Buku 28. Latihan: tentukan buku rujukan paling tepat untuk 4 pertanyaan teknis mendalam terkait cetakan dan pemesinan.</p>
  <h4>Batas Cakupan</h4>
  <p>Peta navigasi lintas buku; tidak mengulang isi bab dari buku tetangga tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi batas cakupan sejak Bab 1.C hingga sintesis Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu buku studi kasus pemesinan harus menggantikan seluruh teori metalurgi, metrologi, dan desain cetakan penuh.</p>
  </details>
  <details>
  <summary><h3>D. Kesiapan Otomasi CAM/CMM dan Jejak Digital Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Mempersiapkan alur kerja bengkel konvensional menuju efisiensi digital yang realistis dan bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi langkah digitalisasi bernilai tambah tinggi tanpa investasi otomasi prematur.</p>
  <h4>Poin bahasan</h4>
  <p>Pustaka template CAM standar untuk fitur berulang; otomasi pelaporan hasil CMM langsung ke format CSV/FAI; pemakaian QR code pada mold base dan fixture untuk akses cepat mold passport; integrasi penjadwalan WIP digital sederhana [S-2][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Template CAM, pelaporan digital CMM, QR code mold passport, traceability digital.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan adopsi bertahap: (1) standarisasi penamaan file & revisi CAD; (2) bangun template strategi CAM teruji; (3) hubungkan output CMM ke laporan FAI otomatis; (4) terapkan label QR fisik untuk riwayat cetakan [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menempelkan label QR tahan minyak pada samping mold base memungkinkan teknisi langsung membuka file PDF mold passport dan jadwal PM dari ponsel. Latihan: usulkan satu perbaikan digitalisasi berbiaya rendah untuk mempercepat penyiapan dokumen FAI di bengkel kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesiapan digital dasar tingkat bengkel; arsitektur IIoT/AI pabrik penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pelajaran retrospektif Bab 17.E ke pengembangan kapabilitas masa depan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli perangkat lunak otomasi mahal sebelum menertibkan struktur penamaan file dan disiplin revisi gambar kerja dasar.</p>
  </details>
  <details>
  <summary><h3>E. Penutup Cabang Teknik Produksi dan Manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan benang merah kompetensi cabang: dari spesifikasi gambar hingga produk terukur dan teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum keterpaduan keterampilan teknis, disiplin proses, keselamatan, dan integritas data sebagai ciri insinyur manufaktur kompeten.</p>
  <h4>Poin bahasan</h4>
  <p>Rekapitulasi evolusi pembelajaran cabang (gambar & toleransi → pemesinan konvensional & CNC → non-tradisional → metrologi → studi kasus terintegrasi); etika profesi teknik terkait akurasi data ukur dan keselamatan kerja; pesan penutup cabang [S-1][S-2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Integrasi cabang, etika data ukur, kompetensi manufaktur, kesiapan praktik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Refleksi 4 pilar insinyur manufaktur: (1) pahami fisika proses & material; (2) ukur dengan alat yang terkalibrasi dan tepat; (3) dokumentasikan revisi & pelajaran secara jujur; (4) utamakan keselamatan di atas kecepatan semata [S-2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keberhasilan proyek cetakan 6 minggu bukan hanya soal memotong baja cepat, melainkan perpaduan keputusan DFM yang cerdas, komunikasi vendor bersih, dan disiplin metrologi T1. Latihan: buat peta kompetensi pribadi terhadap 10 kemampuan kunci cabang Teknik Produksi dan Manufaktur.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup cabang; tidak membuka topik teknis baru di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarah langsung ke Bab 19 (Sintesis Akhir, Checklist Audit, dan Daftar Pustaka Primer).</p>
  <h4>Kesalahan umum</h4>
  <p>Memfokuskan keberhasilan produksi hanya pada kecepatan spindle CNC tanpa menjaga disiplin metrologi dan keselamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Studi Kasus, Checklist Audit Eksekusi, dan Peta Rujukan Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan rangkuman terpadu ketiga objek studi kasus, checklist audit ujung-ke-ujung, matriks keputusan pemilihan proses, penegasan batas akhir cakupan siap produksi, dan daftar pustaka primer terverifikasi.</p>
  <details>
  <summary><h3>A. Rangkuman Terpadu Tiga Objek Studi Kasus Buku 82</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan kembali parameter kunci dari cetakan injeksi, spool valve, serta jig dan gauge dalam satu pandangan utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan karakteristik geometri, material, proses dominan, toleransi, dan risiko utama dari ketiga studi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan cetakan ABS (P20/H13/S136, $L_{\text{cav}} = 120{,}720\text{ mm}$, $F_{\text{clamp}} = 432{,}0\text{ kN}$, scallop $1{,}95\ \mu\text{m}$, TCO Rp 103 jt/6 mg); spool valve (20MnCr5, celah radial $6\ \mu\text{m}$, $Q_{\text{leak}} = 1{,}979\text{ mL/min}$); jig & gauge (3-2-1, ISO 2768-1, $\Delta L_{\text{th}} = 5{,}75\ \mu\text{m}$) [S-1]–[S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks komparasi studi kasus, toleransi kunci, proses dominan, metrik lulus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ringkasan 5 kolom (Objek | Material & Kekerasan | Proses Dominan | Toleransi / KPI Utama | Uji Penerimaan) untuk meninjau keterpaduan isi seluruh buku [S-1]–[S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketiga objek memperlihatkan prinsip sama—akurasi ditentukan oleh pengendalian datum, kestabilan termal, dan pemilihan proses paling ekonomis per fitur. Latihan: tambahkan satu objek studi kasus keempat milik Anda sendiri (mis. die blanking sederhana) ke dalam format matriks yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan konseptual terverifikasi; tidak menambahkan angka kasus baru di luar bab sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh substansi Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan prosedur kerja cetakan rongga besar dengan prosedur kerja spool valve berakurasi mikrometer.</p>
  </details>
  <details>
  <summary><h3>B. Checklist Verifikasi Ujung-ke-Ujung dari Pra-Potong hingga T1</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat audit praktis satu halaman agar setiap proyek pemesinan melewati seluruh gerbang kualitas penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan checklist terstruktur untuk mengaudit kesiapan teknis sebelum rilis tiap tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Gerbang 1 (DFM, BOM, revisi terkunci, steel-safe); Gerbang 2 (stok pra-HT & sertifikat material); Gerbang 3 (verifikasi HRC & datum pasca-HT); Gerbang 4 (dimensi CNC/EDM & scallop); Gerbang 5 (spotting, venting, leak test); Gerbang 6 (FAI, CMM 20 °C, T1, mold passport) [S-1][S-4][S-5].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist audit ujung-ke-ujung, gerbang kualitas, bukti objektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan eksekusi: tidak ada proyek yang boleh melanjutkan ke gerbang berikutnya jika terdapat butir kritis berstatus 'Belum Terverifikasi' tanpa persetujuan tertulis penanggung jawab teknik [S-1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada proyek cetakan ABS, status 'T1 Lulus' hanya diberikan setelah keenam gerbang bertanda lengkap beserta tautan laporan CMM dan foto golden sample. Latihan: adaptasi checklist ini menjadi daftar periksa ringkas untuk pemesanan komponen presisi melalui vendor CNC.</p>
  <h4>Batas Cakupan</h4>
  <p>Checklist operasional proyek; audit sistem manajemen mutu ISO 9001 penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan gerbang kualitas Bab 1, 3, 4, 6, 7, 8, 13, dan 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi checklist sekaligus di akhir proyek setelah barang dikirim (formalitas pascakejadian).</p>
  </details>
  <details>
  <summary><h3>C. Matriks Keputusan Pemilihan Proses: CNC vs EDM vs Grinding</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kriteria praktis kapan setiap teknologi pemesinan digunakan dalam satu proyek terintegrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih proses paling tepat untuk fitur baru berdasarkan geometri, kekerasan material, toleransi, dan kekasaran.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan kecepatan buang material (MRR), kemampuan sudut tajam/rasio aspek tinggi, jangkauan toleransi dimensi, kekasaran permukaan akhir, dan dampak termal/recast layer [S-2][S-3][S-6].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan proses, hard milling, Sinker EDM, cylindrical/surface grinding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan cepat: (1) volume besar & kontur terbuka → CNC roughing/finishing; (2) rusuk dalam sempit/sudut tajam $R < 0{,}3\text{ mm}$ → Sinker EDM; (3) permukaan datar/silindris presisi sangat ketat ($\pm 2\text{–}5\ \mu\text{m}$) → grinding + lapping [S-2][S-6].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu blok spool valve membutuhkan bubut CNC untuk geometri awal, grinding untuk presisi diameter dan konsentrisitas, lalu lapping untuk celah radial $6\ \mu\text{m}$. Latihan: pilih kombinasi proses paling efisien untuk membuat insert cetakan berisi logo timbul tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan pemilihan proses dalam cakupan cabang pemesinan; proses laser/waterjet/USM dirujuk ke Buku 81.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3–6 (cetakan), Bab 9 (spool valve), dan Buku 81.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu jenis mesin untuk menyelesaikan seluruh fitur komponen presisi meskipun secara teknis tidak ekonomis.</p>
  </details>
  <details>
  <summary><h3>D. Peta Batas Akhir Cakupan dan Kesiapan Produksi Naskah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh janji ruang lingkup terpenuhi tanpa melebar ke wilayah terlarang sebelum tahap penulisan naskah penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dan editor naskah mampu memverifikasi kelengkapan 19 bab beserta batas tegasnya sebelum produksi ebook.</p>
  <h4>Poin bahasan</h4>
  <p>Audit kesesuaian dengan Batas Cakupan awal: seluruh topik wajib tergarap (cetakan injeksi sederhana, spool valve, jig & gauge, outsourcing Indonesia, metrologi rujuk Buku 28, biaya/waktu vs impor, lessons learned, penutup cabang) dan seluruh topik terlarang bersih (tidak ada desain cetakan penuh Buku 40, bisnis jasa machining, mikro/nano-machining) [S-1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit kesiapan produksi, konsistensi batas cakupan, verifikasi angka Python.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit pra-penulisan: periksa konsistensi angka referensi ($120{,}720\text{ mm}$; $432{,}0\text{ kN}$; $64{,}0\text{ cm}^3/\text{min}$; $5{,}25\text{ min}$; $1{,}95\ \mu\text{m}$; $19{,}910/19{,}970\text{ mm}$; $1{,}979\text{ mL/min}$; $5{,}75\ \mu\text{m}$; $2{,}34/2{,}86\ \mu\text{m}$; TCO Rp 103 jt vs Rp 104 jt) agar selaras di seluruh naskah jadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim penulis naskah menggunakan blueprint ini sebagai acuan langsung tanpa perlu menebak kedalaman rumus atau batas pembahasan per bab. Latihan: tinjau ulang apakah terdapat potensi pengulangan pembahasan teori dasar antara Bab 13 dan Buku 28.</p>
  <h4>Batas Cakupan</h4>
  <p>Penegasan kesiapan blueprint untuk produksi naskah; tidak memuat isi naskah jadi.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan daftar pustaka primer terverifikasi pada Subbab 19.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan bab bisnis pemasaran atau teori mikro-machining saat penulisan naskah yang melanggar batas cakupan blueprint.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer dan Pemetaan Sumber</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan bibliografi otoritatif yang dapat dilacak untuk setiap standar, rumus, dan prosedur di dalam blueprint ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dan auditor mampu menelusuri seluruh rujukan utama `[S-1]` sampai `[S-6]` ke sumber penerbit atau standar resmi yang terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar sumber primer: **[S-1]** Kazmer, D. O. (2022), *Injection Mold Design Engineering* (3rd ed., Hanser Publications, ISBN `978-1-56990-891-4`, https://www.hanserpublications.com/Injection-Mold-Design-Engineering/978-1-56990-891-4) — digunakan pada Bab 1, 2, 7, 8, 12, 14, 15, 17, 18, 19; **[S-2]** Kalpakjian, S., & Schmid, S. R. (2020/2023), *Manufacturing Engineering and Technology* (8th ed. in SI Units, Pearson, ISBN `978-1-292-42224-4`, https://api.pageplace.de/preview/DT0400.9781292422299_A42937630/preview-9781292422299_A42937630.pdf) — digunakan pada Bab 1–5, 9–11, 14–19; **[S-3]** Boothroyd, G., & Knight, W. A. (1989), *Fundamentals of Machining and Machine Tools* (2nd ed., Marcel Dekker, ISBN `0-8247-7852-9`) & Slocum, A. H. (1992), *Precision Machine Design* (Prentice Hall, ISBN `0-13-690918-3`, https://aspe.net/resources/recommended-readings/) — digunakan pada Bab 3–5, 9–11, 13, 17, 19; **[S-4]** ISO 20457:2018 / DIN 16742:2013 (*Plastics moulded parts — Tolerances and acceptance conditions*) & ISO 2768-1:1989 (*General tolerances — Linear and angular dimensions*, https://skolarium.com/wp-content/uploads/2024/01/ISO-2768-1-1989-General-tolerances-Tolerances-for-linear-and-angular-dimensions-without-individual-tolerance-indications.pdf) — digunakan pada Bab 1, 2, 8, 10–13, 17, 19; **[S-5]** ISO 10360-2 (*Acceptance and reverification tests for CMMs used for measuring linear sizes*, https://hexagon.com/-/media/project/one-web/master-site/mi/products-mi/leitz-infinity/iso_10360_en.pdf) — digunakan pada Bab 10–13, 18, 19; **[S-6]** Jameson, E. C. (2001), *Electrical Discharge Machining* (SME, ISBN `978-0-87263-521-0`, https://books.google.com/books/about/Electrical_Discharge_Machining.html?id=FJbdIKGmfSgC) — digunakan pada Bab 1, 5, 6, 16, 18, 19.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kode rujukan `[S-1]`–`[S-6]`, ISBN, standar ISO/DIN, URL resmi terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penelusuran: setiap angka, rumus empiris, dan batas toleransi standar pada Bab 1–19 harus dirujuk ke kode sumber primer yang sesuai; dilarang menyisipkan sitasi tanpa verifikasi edisi atau URL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim `ISO 10360-2` untuk $\text{MPE}_{E0}$ pada Bab 13.C dipetakan langsung ke `[S-5]`. Latihan: cocokkan rujukan perhitungan kebocoran spool valve Bab 9.C dan kompensasi overcut EDM Bab 6.B terhadap daftar pustaka ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup sumber primer utama blueprint; daftar bacaan tambahan industri dapat diperluas saat penulisan naskah penuh tanpa mengubah rujukan inti.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian Blueprint Buku 82.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan tahun terbit atau nomor standar yang tidak sesuai dengan edisi aktual yang dirujuk di dalam teks.</p>
  </details>
</details>
