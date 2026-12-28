<h1>Studi Kasus Mutu: Dari 8% Cacat ke Hampir Nol</h1>

<h2>Daftar Bab Buku 61</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menyajikan studi kasus terintegrasi penurunan cacat produk stamping otomotif dari 8% (80.000 PPM) menuju hampir nol (0,42% / 4.200 PPM) melalui kombinasi pengendalian mutu pemasok (audit IATF 16949 Tier 2), validasi alat ukur (MSA), pemantauan kestabilan proses (SPC), eksperimen faktorial penuh ($2^3$ DOE), perbaikan mekanis dan <em>poka-yoke</em>, penerapan budaya <em>zero defect mindset</em> di lini perakitan, perhitungan penghematan numerik (COPQ &amp; ROI), pembakuan <em>Control Plan</em> serta <em>Layered Process Audit</em>, replikasi sistemik (<em>yokoten</em>), dan pembedahan peran <em>Quality Engineer</em> versus <em>Quality Inspector</em>. TIDAK membahas studi kasus kegagalan mekanis/kerusakan mesin (milik Buku 19 pada rumpun Rekayasa Terapan dan Keandalan), TIDAK membahas simulasi proses manufaktur penuh berbasis elemen hingga (di luar cakupan seri ini), serta TIDAK membahas manajemen proyek korporat penuh (di luar cakupan seri ini).</p>

<details>
<summary><h2>Bab 1: Profil Kasus Utama: Lini Stamping dengan Tingkat Cacat 8%</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka menyajikan latar belakang teknis, finansial, dan operasional kasus komponen stamping otomotif sebelum intervensi dimulai.</p>

  <details>
  <summary><h3>A. Konteks Pabrik, Produk, dan Tekanan Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan profil lini stamping komponen braket sasis beserta urgensi bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan spesifikasi komponen, volume produksi bulanan, dan konsekuensi komersial dari tingkat cacat 8%.</p>
  <h4>Poin bahasan</h4>
  <p>Volume 100.000 pcs/bulan; material baja lembar JIS G 3131 SPHC tebal 2,0 mm; 3 jenis cacat dominan (retak/sobek sudut, dimensi lubang meleset, dan <em>burr</em> tajam); ancaman pencabutan kontrak dari Tier 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Scrap rate</em>: persentase unit produksi yang tidak memenuhi spesifikasi dan tidak dapat diperbaiki sehingga harus dibuang sebagai limbah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah orientasi kasus: (1) catat volume keluaran bulanan dan harga pokok produksi per unit; (2) petakan keluhan pelanggan 6 bulan terakhir; (3) identifikasi batas toleransi kritis pada gambar teknik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh data awal: dari 100.000 unit yang dipres setiap bulan, rata-rata 8.000 unit gagal lolos inspeksi akhir ($\text{defect rate} = 8{,}0\%$). Latihan: sebutkan 3 risiko bisnis di luar biaya bahan baku akibat cacat 8% pada pemasok otomotif.</p>
  <h4>Batas Cakupan</h4>
  <p>Angka kasus adalah simulasi edukatif realistis yang merepresentasikan masalah umum industri komponen logam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi kuantitatif untuk seluruh investigasi Bab 2–17. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah pengaturan mesin tekan pada hari pertama sebelum memahami pola data cacat selama beberapa bulan terakhir.</p>
  </details>


  <details>
  <summary><h3>B. Menghitung Baseline Biaya Mutu Buruk (COPQ)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persentase cacat 8% ke dalam angka rupiah kerugian bulanan agar mendapat dukungan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Cost of Poor Quality (COPQ)</em> internal dan eksternal dari data kasus stamping.</p>
  <h4>Poin bahasan</h4>
  <p>Kategori COQ menurut ASQ (Pencegahan, Penilaian, Kegagalan Internal, Kegagalan Eksternal); pemisahan COPQ = kegagalan internal + eksternal; larangan memasukkan biaya pencegahan ke dalam COPQ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>COPQ (Cost of Poor Quality)</em>: total biaya kerugian yang timbul akibat menghasilkan produk yang gagal memenuhi persyaratan pelanggan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\text{COPQ} = C_{\text{internal}} + C_{\text{eksternal}}$, meliputi scrap bahan baku, jam lembur sortir, pengerjaan ulang, klaim pengembalian, dan ekspedisi darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 8.000 unit scrap @ Rp15.000 = Rp120.000.000/bulan + biaya sortir lembur Rp18.000.000 + klaim logistik pengembalian Rp12.000.000 → total $\text{COPQ} = \text{Rp150.000.000/bulan}$ (Rp1,8 miliar/tahun). Latihan: hitung penghematan bulanan jika cacat turun dari 8% menjadi 0,8%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembukuan pajak PPN atau akuntansi biaya overhead pabrik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan ROI pada Bab 12. Sumber: [S1] ASQ Cost of Quality; [S2] Axion (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur biaya gaji tim QC rutin (<em>appraisal cost</em>) ke dalam kerugian COPQ sehingga estimasi penghematan menjadi bias.</p>
  </details>


  <details>
  <summary><h3>C. Piagam Proyek (Project Charter) dan Sasaran Kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas ruang lingkup, anggota tim lintas fungsi, tenggat waktu, dan definisi sukses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun <em>Project Charter</em> terukur untuk proyek penurunan cacat dari 8% ke &lt; 1% dalam 6 bulan.</p>
  <h4>Poin bahasan</h4>
  <p>Pernyataan masalah, tujuan SMART, batas cakupan (<em>in-scope / out-of-scope</em>), struktur tim (Sponsor, Quality Engineer, Teknisi Die, Supervisor Produksi, Perwakilan Purchasing), dan tonggak jadwal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Project Charter</em>: dokumen mandat resmi manajemen yang menyelaraskan sasaran, wewenang, dan batas waktu proyek perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula target SMART: 'Menurunkan tingkat cacat lini Stamping Press-03 (Braket S-24) dari rata-rata 8,0% (80.000 PPM) menjadi &lt; 0,8% (8.000 PPM) dalam 24 minggu tanpa menambah waktu siklus mesin.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang lingkup proyek dibatasi pada lini Press-03 untuk komponen Braket S-24; modifikasi desain produk OEM dinyatakan <em>out-of-scope</em> tanpa persetujuan ECN. Latihan: identifikasi siapa yang wajib menjadi <em>Project Sponsor</em> dan mengapa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen portofolio proyek korporat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fase <em>Define</em> ke pengumpulan data di Bab 2. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek perbaikan tanpa menetapkan satu definisi 'unit cacat' yang sama antara Produksi, QC, dan Gudang.</p>
  </details>


  <details>
  <summary><h3>D. Integrasi Tiga Pilar Solusi: SPC, DOE, dan Mutu Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu alat saja tidak cukup untuk menekan cacat dari 8% ke hampir nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan peran saling melengkapi antara SPC (pemantauan kestabilan), DOE (optimasi parameter), dan kontrol pemasok (kualitas input baja).</p>
  <h4>Poin bahasan</h4>
  <p>Rantai sebab-akibat: material masuk bervariasi (pemasok) + parameter press tidak optimal (proses) + ketiadaan sinyal dini (SPC) + budaya inspeksi akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Integrated improvement</em>: penggabungan kendali input pemasok, optimasi ilmiah proses, dan disiplin pemantauan harian untuk hasil berkelanjutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta kerja terpadu: (1) Kunci bahan baku baja &amp; audit Tier 2; (2) Validasi alat ukur (MSA); (3) Stabilkan &amp; pantau proses dengan SPC; (4) Optimalkan faktor kunci dengan DOE; (5) Permanenkan dengan poka-yoke &amp; Control Plan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melakukan DOE saat ketebalan gulungan baja dari pemasok berfluktuasi liar hanya akan menghasilkan data bising yang tidak dapat dipercaya. Latihan: urutkan 4 langkah perbaikan mulai dari yang paling mendasar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori panjang masing-masing alat statistik yang sudah dibahas di buku sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan seluruh Bab 2–14. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke eksperimen DOE yang mahal sebelum menstabilkan variabilitas bahan baku dan alat ukur.</p>
  </details>


  <details>
  <summary><h3>E. Peran Quality Engineer vs Quality Inspector dalam Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kontribusi strategis insinyur mutu dari eksekusi verifikasi harian inspektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi tugas operasional dan analitis secara tepat di sepanjang proyek perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Peran <em>Inspector</em> (eksekusi cek, pemisahan OK/NG, pencatatan checksheet, eskalasi cepat); peran <em>Quality Engineer</em> (analisis MSA/SPC, perancangan DOE, audit Tier 2, kalkulasi COPQ, fasilitasi 8D).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quality Engineer</em>: insinyur yang merancang sistem pencegahan dan memimpin pemecahan masalah berbasis data. <em>Quality Inspector</em>: petugas yang menjalankan verifikasi kesesuaian produk terhadap standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pembagian jadwal: 80% waktu Inspector berada di stasiun kerja untuk verifikasi konsisten; 70% waktu Quality Engineer dialokasikan pada analisis data, perbaikan proses, dan pencegahan akar masalah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat ditemukan retak di Press-03, Inspector menahan lot dan mencatat nomor coil; Quality Engineer menganalisis korelasi retak terhadap kekerasan coil dan celah die. Latihan: sebutkan 3 tugas kunci yang tidak boleh hanya dibebankan kepada Inspector.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur penggajian SDM pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi benang merah kolaborasi lintas peran yang diperdalam kembali pada Bab 15. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah fungsi Quality Engineer menjadi sekadar petugas sortir darurat ketika terjadi keluhan pelanggan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 2: Fase Define &amp; Containment Cepat (30 Hari Pertama)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendokumentasikan langkah penyelamatan segera untuk menghentikan pengiriman barang cacat ke pelanggan selama investigasi berjalan.</p>

  <details>
  <summary><h3>A. Membangun Stasiun Containment 100% Sementara</h3></summary>
  <p><strong>Catatan:</strong> Melindungi pelanggan secara fisik dalam 24 jam pertama setelah eskalasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang stasiun sortir sementara dengan kriteria visual/dimensi jelas dan catatan jumlah harian.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan area merah-kuning-hijau; instruksi sortir singkat satu halaman; penggunaan <em>boundary sample</em> retak &amp; <em>burr</em>; tanda titik hijau pada setiap kotak terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Clean point / Break point</em>: identitas nomor lot atau tanggal pertama saat barang yang dikirim sudah melewati pemeriksaan penyaringan 100% tanpa cacat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur containment D3: (1) isolasi stok gudang barang jadi; (2) periksa barang di truk transit; (3) sortir 100% keluaran Press-03 setiap jam; (4) laporkan hitungan OK/NG harian ke Tier 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada hari ke-1 disortir 12.000 unit stok gudang, ditemukan 940 unit cacat (7,8%); seluruh stok bersih ditempel stiker hijau <code>VERIFIED D3</code>. Latihan: sebutkan 3 risiko jika stasiun sortir darurat diletakkan di area bising tanpa pencahayaan cukup.</p>
  <h4>Batas Cakupan</h4>
  <p>Containment bersifat sementara (bukan solusi permanen).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan prinsip D3 dari metode 8D. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan penyaringan sementara selama berbulan-bulan sehingga tim merasa krisis sudah selesai padahal scrap 8% tetap terjadi.</p>
  </details>


  <details>
  <summary><h3>B. Memverifikasi Definisi Cacat dan Menyamakan Persepsi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan semua inspektur mengukur dan menilai retak, penyok, dan burr dengan standar tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelenggarakan uji kesepahaman inspeksi (<em>attribute agreement</em> sederhana) bagi seluruh tim sortir.</p>
  <h4>Poin bahasan</h4>
  <p>Standar batas terima/tolak untuk 3 modus cacat; foto makro batas; pengujian 20 sampel campuran antar-shift.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Operational definition</em>: deskripsi jelas dan terukur tentang apa yang disebut cacat sehingga dua pengamat berbeda selalu mengambil keputusan sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lulus cepat: minta 3 inspektur menilai 20 sampel sama secara tersembunyi; jika kesepakatan antar-penilai &lt; 90%, perjelas foto batas dan ulangi kalibrasi visual sebelum sortir dilanjutkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: shift pagi menganggap <em>burr</em> halus 0,12 mm 'OK', shift malam menolaknya; setelah <em>boundary sample</em> 0,10 mm ditetapkan, tingkat ketidaksepakatan turun dari 25% ke 0%. Latihan: tulis definisi operasional untuk cacat 'retak rambut sudut'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kappa Fleiss statistik mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah data Pareto Bab 3 terdistorsi oleh bias penilai. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata subjektif seperti 'tidak terlalu tajam' atau 'sedikit retak' pada instruksi pemeriksaan operator.</p>
  </details>


  <details>
  <summary><h3>C. Pemetaan Aliran Proses (SIPOC &amp; Process Flow)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh langkah dari kedatangan gulungan baja hingga pengepakan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel SIPOC yang menghubungkan input pemasok dengan potensi sumber cacat stamping.</p>
  <h4>Poin bahasan</h4>
  <p>Supplier (pabrik baja/slitting Tier 2); Input (coil SPHC, oli stamping, die); Process (uncoiling, straightening, blanking, piercing, bending); Output (Braket S-24); Customer (Tier 1 assembly).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>SIPOC</em>: diagram tingkat tinggi (Suppliers–Inputs–Process–Outputs–Customers) yang menyamakan pandangan tim tentang batas proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat: batasi proses inti menjadi 5–7 kotak besar; tandai variabel input yang dapat berubah antar-batch (ketebalan, kekerasan, lebar slit, kekentalan oli).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada langkah <em>Uncoiling</em> terungkap tidak ada pemeriksaan ketebalan aktual coil; tim langsung menandainya sebagai kandidat variabel penyebab untuk diukur di Bab 3. Latihan: sebutkan 3 variabel input penting pada langkah <em>Bending</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan Process Flow Diagram rinci di APQP.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan rencana pengumpulan data terstruktur pada Bab 3. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat diagram alir terlalu rinci hingga 50 kotak di pertemuan awal sehingga tim kehilangan fokus pada titik kritis.</p>
  </details>


  <details>
  <summary><h3>D. Menetapkan Komunikasi Harian War Room dan Eskalasi</h3></summary>
  <p><strong>Catatan:</strong> Membangun disiplin tinjauan 15 menit setiap pagi selama masa pemulihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memimpin rapat singkat harian berbasis data aktual tanpa saling menyalahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Papan visual (tren cacat harian, Pareto mingguan, daftar tugas terbuka, pemilik &amp; tenggat); aturan 15 menit; mekanisme eskalasi cepat ke Manajer Pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>War room board</em>: papan kendali visual terpusat yang menampilkan kondisi cacat terbaru dan status tindakan korektif tim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Agenda 15 menit: (1) 3 menit tinjau angka OK/NG kemarin; (2) 5 menit bahas 1 masalah terbesar; (3) 5 menit konfirmasi progres tugas; (4) 2 menit eskalasi hambatan yang butuh izin manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rapat pagi hari ke-6 mengungkap lonjakan cacat terjadi selalu setelah pergantian gulungan baja dari pemasok B, langsung memicu audit material pada minggu kedua. Latihan: sebutkan 3 metrik wajib yang harus tertempel di papan <em>war room</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak BI korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga momentum disiplin selama seluruh fase investigasi Bab 3–10. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah rapat pagi 15 menit menjadi diskusi 2 jam penuh debat opini tanpa bukti angka.</p>
  </details>


  <details>
  <summary><h3>E. Laporan Status Awal D3 ke Pelanggan Tier 1</h3></summary>
  <p><strong>Catatan:</strong> Membangun kepercayaan pelanggan melalui transparansi data penyaringan dan rencana jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan status awal D1–D3 yang meyakinkan bagi SQE pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti jumlah stok terisolasi; identitas nomor lot <em>clean point</em>; jadwal langkah analisis lanjutan (MSA, SPC, DOE, audit Tier 2); komitmen pembaruan mingguan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Customer confidence bridge</em>: komunikasi berbasis angka yang membuktikan pemasok mengendalikan risiko sementara akar masalah sedang dicari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format 1 halaman: cantumkan tanggal mulai containment, total unit diperiksa, total cacat ditemukan, metode identifikasi lot bersih, dan tanggal target laporan D4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tier 1 membatalkan ancaman penghentian pasokan setelah menerima bukti harian penyaringan bersih selama 14 hari berturut-turut beserta jadwal kunjungan audit Tier 2. Latihan: sebutkan 4 angka wajib dalam laporan D3 pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klaim asuransi komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fase penyelamatan darurat sebelum masuk ke validasi data Bab 3. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim email samar 'masalah sedang kami tangani' tanpa melampirkan bukti data jumlah sortir dan batas pengiriman aman.</p>
  </details>


</details>


<details>
<summary><h2>Bab 3: Fase Measure: Validasi Alat Ukur dan Stratifikasi Cacat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memastikan data pengukuran layak dipercaya sebelum digunakan untuk menghitung Pareto, SPC, dan eksperimen DOE.</p>

  <details>
  <summary><h3>A. Validasi Sistem Pengukuran (Ringkasan Gage R&amp;R)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan variasi angka ukur berasal dari produk, bukan dari ketidakstabilan alat atau operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil studi MSA pada alat ukur diameter lubang dan tinggi tekukan braket.</p>
  <h4>Poin bahasan</h4>
  <p>Studi Gage R&amp;R 3 operator × 10 bagian × 3 ulangan; ambang batas %GRR (&lt; 10% baik, 10–30% kondisional, &gt; 30% ditolak); perbaikan dengan <em>pin gauge</em>/fixture pemegang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>%GRR</em>: persentase total variasi pengukuran yang disebabkan oleh pengulangan alat (<em>repeatability</em>) dan perbedaan antar-operator (<em>reproducibility</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria kelulusan: wajib %GRR &lt; 10% untuk karakteristik kritis sebelum melanjutkan ke pemodelan DOE. Bila &gt; 30%, perbaiki metode pegang atau ganti alat ukur terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengukuran tinggi tekukan memakai jangka sorong manual menghasilkan %GRR = 34% karena sudut miring rahang; setelah diganti <em>height gauge</em> dengan dudukan khusus (fixture), %GRR turun menjadi 6,8%. Latihan: tentukan apakah data dengan %GRR = 28% aman dipakai untuk keputusan optimasi DOE tipis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tabel ANOVA Gage R&amp;R lengkap (milik buku MSA).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan seluruh data SPC Bab 4 dan DOE Bab 7–8. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu menganalisis grafik SPC yang ternyata hanya menggambarkan perbedaan tekanan tangan operator saat memakai kaliper.</p>
  </details>


  <details>
  <summary><h3>B. Diagram Pareto Modus Cacat Awal (Baseline 8%)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan 'yang sedikit namun vital' dari keluhan minor agar usaha fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel dan grafik Pareto dari 8.000 unit cacat bulanan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengumpulan data 1 bulan penuh (8.000 cacat): Retak/sobek sudut tekuk (4.480 unit / 56%), Dimensi lubang meleset (2.160 unit / 27%), <em>Burr</em> tepi tajam (1.040 unit / 13%), Lain-lain/gores (320 unit / 4%).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Pareto Principle (80/20)</em>: kecenderungan sebagian besar kerugian (~80%) berasal dari segelintir modus cacat utama (~20%).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penyusunan: urutkan modus cacat dari jumlah terbesar ke terkecil → hitung persentase masing-masing → hitung persentase kumulatif → fokuskan investigasi pada dua penyumbang terbesar (56% + 27% = 83%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua modus cacat teratas (retak sudut &amp; lubang meleset) menyumbang 6.640 dari 8.000 unit cacat (83%). Menyelesaikan keduanya memangkas scrap dari 8% menjadi sekitar 1,36%. Latihan: hitung nilai rupiah kerugian masing-masing modus cacat jika scrap per unit Rp15.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis multi-variasi statistik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan target fokus investigasi Bab 5–8. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur semua jenis cacat dalam satu grafik tunggal 'total cacat' sehingga tim bingung masalah mana yang harus diselesaikan lebih dulu.</p>
  </details>


  <details>
  <summary><h3>C. Stratifikasi Berdasarkan Waktu, Shift, Mesin, dan Lot Baja</h3></summary>
  <p><strong>Catatan:</strong> Membongkar pola tersembunyi di balik rata-rata 8% dengan memecah data berdasarkan kelompok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca perbandingan tingkat cacat lintas shift, waktu jalan, dan pemasok gulungan baja.</p>
  <h4>Poin bahasan</h4>
  <p>Stratifikasi 3 shift (Pagi 7,2%, Sore 8,5%, Malam 8,3% — hampir rata → bukan masalah shift); stratifikasi 2 pemasok coil (Pemasok A 3,1% vs Pemasok B 13,4% → petunjuk besar!); stratifikasi jumlah pukulan pasca-servis die.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Stratification</em>: pemisahan data gabungan menjadi lapisan-lapisan subkelompok berdasarkan sumber potensial variasi (bahan, waktu, mesin, operator).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pola cepat: bandingkan tingkat cacat antar-kategori; jika selisih ekstrem muncul pada satu faktor (misal antar-pemasok baja), tandai sebagai tersangka utama untuk pembuktian statistik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika data retak dipecah menurut pemasok gulungan baja, lot dari Pemasok B menyumbang tingkat cacat 4,3 kali lipat lebih tinggi dibanding Pemasok A. Latihan: sebutkan 3 dimensi stratifikasi tambahan yang relevan pada lini stamping.</p>
  <h4>Batas Cakupan</h4>
  <p>Stratifikasi menunjukkan korelasi awal, bukan bukti kausal mutlak sebelum diuji.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis mendalam pemasok di Bab 6 dan eksperimen DOE di Bab 7. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan akhir 'pasti salah operator shift malam' hanya dari pengamatan satu hari tanpa membandingkan data satu bulan.</p>
  </details>


  <details>
  <summary><h3>D. Menghitung Kapabilitas Awal Proses ($P_{pk}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa jauh kinerja proses awal dari batas spesifikasi gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menginterpretasikan indeks $P_{pk}$ pada dimensi lubang kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran 100 unit sampel berurutan; rata-rata $\bar{x}$, simpangan baku $s$, batas USL/LSL; ambang industri $P_{pk} &lt; 1{,}00$ (tidak mampu), $1{,}33$ (standar), $1{,}67$ (kritis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>$P_{pk}$</em>: indeks kapabilitas keseluruhan proses yang mempertimbangkan baik sebaran data maupun posisi rata-rata terhadap batas toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $P_{pk} = \min\left(\frac{\text{USL} - \bar{x}}{3s},\; \frac{\bar{x} - \text{LSL}}{3s}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: toleransi diameter lubang $10{,}00 \pm 0{,}15\,\text{mm}$ (LSL 9,85; USL 10,15); hasil awal $\bar{x} = 10{,}06\,\text{mm}$, $s = 0{,}04\,\text{mm}$ → $P_{pu} = 0{,}75$, $P_{pl} = 1{,}75$ → $P_{pk} = 0{,}75$ (kurang mampu dan bergeser ke atas). Latihan: berapa $P_{pk}$ baru jika rata-rata berhasil digeser tepat ke $10{,}00\,\text{mm}$ dengan $s$ tetap sama?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji normalitas Anderson-Darling secara teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi angka tolok ukur (before) yang dibandingkan kembali di Bab 11 (after). Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $C_p$ atau $P_p$ saja untuk mengklaim proses baik padahal nilai rata-rata sudah menempel di tepi batas toleransi.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Rencana Pengukuran Fase Measure</h3></summary>
  <p><strong>Catatan:</strong> Mengunci kelengkapan data dasar sebelum berpindah ke fase analisis akar masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan bukti sebelum menutup gerbang Fase Measure.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist: MSA %GRR &lt; 10% tercapai; Pareto 83% cacat teridentifikasi; stratifikasi mengarah ke pemasok baja &amp; kondisi proses; baseline $P_{pk} = 0{,}75$ dan COPQ Rp150 juta/bulan terdokumentasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Measure Gate</em>: titik periksa manajemen untuk memastikan keputusan fase analisis bertumpu pada data sahih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pindah fase: jangan mengizinkan tim mengajukan perubahan desain die sebelum hasil stratifikasi dan validasi alat ukur ditandatangani Quality Engineer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tinjauan minggu ke-4, sponsor proyek menyetujui fokus paralel: (1) pemantauan SPC di Press-03; (2) audit proses ke Pemasok Baja B; (3) persiapan DOE retak tekuk. Latihan: sebutkan 3 risiko jika tim melewati validasi alat ukur (MSA).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang manajemen proyek umum.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka gerbang Fase Analyze di Bab 4–6. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai eksperimen di lantai produksi saat data dasar masih mengandung satuan berbeda atau catatan jam rusak.</p>
  </details>


</details>


<details>
<summary><h2>Bab 4: Penerapan SPC di Lini Stamping (Stabilitas Sebelum Optimasi)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan penggunaan bagan kendali SPC secara praktis untuk membedakan variasi alami dengan penyebab khusus.</p>

  <details>
  <summary><h3>A. Memilih Bagan Kendali: p-Chart untuk Cacat dan X-bar/R untuk Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memilih diagram SPC yang tepat berdasarkan jenis data atribut vs variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bagan kendali yang cocok untuk memantau tingkat retak (atribut) dan diameter lubang (variabel).</p>
  <h4>Poin bahasan</h4>
  <p><em>p-chart</em> untuk proporsi unit cacat per batch/hari; <em>X-bar &amp; R chart</em> untuk subgrup $n=5$ dimensi lubang setiap jam; mengapa data tidak boleh dicampur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Special cause variation</em>: penyimpangan tak terduga di luar pola alami yang memiliki pemicu spesifik (misal coil baru, die aus, baut longgar). <em>Common cause</em>: variasi acak bawaan proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih cepat: jika output adalah hitung jumlah/persen cacat (OK/NG) gunakan <em>p-chart</em> (atau <em>u-chart</em>); jika output adalah angka ukur kontinu (mm) gunakan <em>X-bar/R</em> (subgrup 4–5 pcs) atau <em>I-MR</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inspeksi visual retak di Press-03 dicatat per 1.000 pcs dalam <em>p-chart</em> harian; diameter lubang SC diukur 5 sampel tiap jam memakai <em>pin/bore gauge</em> dan diplot pada <em>X-bar/R</em>. Latihan: pilih jenis bagan kendali untuk memantau jumlah goresan per unit panel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus konstanta $A_2, D_3, D_4$ secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah pengukuran pasif menjadi sinyal peringatan dini real-time. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh garis batas spesifikasi gambar (USL/LSL) pada bagan kendali X-bar alih-alih batas kendali statistik (UCL/LCL).</p>
  </details>


  <details>
  <summary><h3>B. Membaca Sinyal Out-of-Control di Press-03</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola peringatan dini sebelum cacat massal sempat terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali 3 pola sinyal penyebab khusus paling umum di lini stamping.</p>
  <h4>Poin bahasan</h4>
  <p>Titik melampaui UCL/LCL; tren naik terus-menerus 6–7 titik (tanda keausan <em>punch/die</em>); lompatan tingkat tiba-tiba (tanda pergantian gulungan baja atau penyetelan operator).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Western Electric / Nelson rules (ringkas)</em>: seperangkat aturan visual untuk mendeteksi perilaku tidak acak pada bagan kendali statistik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tindakan cepat di lapangan: ketika 1 titik jatuh di luar batas atau tren naik 6 jam beruntun, operator tidak boleh sekadar 'menandai merah' — wajib beri catatan kejadian (ganti coil, asah die, ubah oli) di lembar log.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik X-bar diameter lubang menunjukkan kenaikan lambat $+0{,}01\,\text{mm}$ setiap 4 jam dan melampaui UCL tepat di jam ke-28 — berkorelasi langsung dengan keausan pin punch yang belum diganti. Latihan: sebutkan penyebab fisik yang mungkin jika grafik R tiba-tiba melonjak tinggi sementara X-bar tetap di tengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan Nelson lengkap 8 butir secara teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti pemantauan saat verifikasi hasil Bab 11. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar bagan kendali di komputer kantor seminggu sekali sehingga kehilangan fungsi peringatan dini di mesin.</p>
  </details>


  <details>
  <summary><h3>C. Mengaitkan Lompatan Grafik SPC dengan Pergantian Coil Baja</h3></summary>
  <p><strong>Catatan:</strong> Menemukan bukti visual penyebab khusus dari bahan baku masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai peristiwa <em>change point</em> bahan baku langsung di sumbu waktu grafik SPC.</p>
  <h4>Poin bahasan</h4>
  <p>Penandaan garis vertikal saat ganti coil/pemasok; pembandingan lonjakan tingkat cacat dari ~3% saat memakai coil A menjadi ~14% saat coil B masuk mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Annotated control chart</em>: bagan kendali yang dilengkapi catatan kronologis (ganti bahan, perbaikan die, ganti shift) agar korelasi langsung terlihat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis visual: setiap kali lonjakan terjadi, tarik garis lurus ke bawah menuju catatan perubahan; jika 4 dari 5 lonjakan bertepatan dengan pergantian coil Pemasok B, jadwalkan uji tarik dan kekerasan bahan baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada tanggal 10, 14, dan 19, setiap kali gulungan baja Pemasok B dipasang pukul 13.00, proporsi retak pada <em>p-chart</em> melonjak tajam dalam waktu kurang dari 30 menit. Latihan: sebutkan 3 peristiwa lantai pabrik yang wajib diberi tanda vertikal pada bagan kendali.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis korelasi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memicu audit proses dan evaluasi mutu langsung ke Pemasok Baja B (Bab 6). Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan grafik SPC bersih tanpa catatan kejadian sehingga analis bingung menebak penyebab lompatan dua minggu kemudian.</p>
  </details>


  <details>
  <summary><h3>D. Menghitung Ulang Batas Kendali Setelah Penyebab Khusus Hilang</h3></summary>
  <p><strong>Catatan:</strong> Menghindari batas kendali terlalu lebar akibat data masa krisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kapan batas kendali statistik wajib dihitung ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya memasukkan data krisis 14% ke dalam rumus batas kendali baru; fase stabilisasi awal sebelum penguncian UCL/LCL permanen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Baseline recalibration</em>: pembaruan batas kendali statistik setelah perubahan proses besar (seperti perbaikan pemasok atau modifikasi die) berhasil diimplementasikan dan terbukti stabil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: kumpulkan minimal 20–25 subgrup baru dari kondisi stabil pasca-perbaikan → hitung ulang $\bar{\bar{x}}$, $\bar{R}$, UCL, dan LCL → kunci sebagai batas operasional baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah gulungan baja Pemasok B dihentikan sementara dan punch diganti, rata-rata cacat turun menjadi 2,8%; batas kendali lama dihitung ulang agar lonjakan kecil ke 5% kini langsung memicu alarm peringatan. Latihan: jelaskan risiko jika tim terus memakai batas kendali lama yang masih mencakup lonjakan krisis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas EWMA atau CUSUM chart.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemantauan berkelanjutan untuk Fase Control Bab 11. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang batas kendali setiap minggu meski tidak ada perbaikan proses sehingga sinyal masalah ikut tersamar.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Pelajaran SPC di Stasiun Stamping</h3></summary>
  <p><strong>Catatan:</strong> Mendorong penerimaan operator terhadap bagan kendali sebagai alat bantu, bukan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan praktik pengisian SPC yang ringkas dan bebas gesekan di lantai produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Batas 5 menit per siklus cek; umpan balik jelas apa yang harus dilakukan saat keluar batas; kepemimpinan supervisor di depan papan SPC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Actionable SPC</em>: penggunaan bagan kendali di mana setiap titik abnormal terhubung langsung ke prosedur reaksi tertulis (<em>Reaction Plan</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga syarat agar SPC hidup: (1) operator paham arti garis merah; (2) ada tindakan spesifik saat garis dilewati; (3) supervisor benar-benar meninjau dan merespons catatan operator di shift tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat operator mencatat tren lubang membesar dan supervisor langsung menjadwalkan pemeriksaan die pada jam istirahat, operator merasa pencatatan SPC benar-benar mempermudah pekerjaannya. Latihan: sebutkan 2 penyebab utama bagan kendali sering berhenti diisi setelah 1 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem MES otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab SPC dan melanjutkan ke analisis akar masalah di Bab 5. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta operator mengisi 10 bagan kendali berbeda per mesin tanpa pernah ada satu pun tanggapan dari teknisi atau supervisor.</p>
  </details>


</details>


<details>
<summary><h2>Bab 5: Fase Analyze: Investigasi Akar Masalah (5-Why, Fishbone, &amp; Is/Is-Not)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara sistematis seluruh dugaan penyebab retak sudut dan lubang meleset sebelum diuji secara ilmiah.</p>

  <details>
  <summary><h3>A. Matriks Is / Is-Not untuk Mempersempit Masalah Retak Sudut</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan fakta tempat, waktu, dan jenis barang yang mengalami cacat dari yang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi tabel <em>Is/Is-Not</em> untuk menajamkan hipotesis penyebab retak tekuk.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan WHO, WHAT, WHERE, WHEN, HOW MANY; contoh fakta: terjadi pada sisi tekuk luar (BUKAN sisi dalam), terjadi saat memakai coil Pemasok B (BUKAN selalu di Pemasok A), meningkat setelah 15.000 pukulan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Is / Is-Not analysis</em>: teknik investigasi terstruktur untuk membandingkan kondisi ketika masalah muncul dengan kondisi serupa ketika masalah tidak muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji teori: setiap hipotesis penyebab yang diusulkan tim harus sanggup menjelaskan <strong>mengapa</strong> masalah terjadi pada kolom 'Is' <strong>dan tidak</strong> terjadi pada kolom 'Is-Not'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dugaan 'suhu ruangan pabrik terlalu dingin' gugur karena masalah hanya menonjol pada coil B dan sudut tekuk luar, sementara coil A di ruangan yang sama tetap normal. Latihan: uji hipotesis 'ketebalan oli kurang' menggunakan tabel Is/Is-Not.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inferensi kausal statistik formal.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertajam arah diagram Fishbone di Subbab B. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan rapat panjang membahas dugaan umum yang sebenarnya langsung terbantahkan oleh fakta kolom Is-Not.</p>
  </details>


  <details>
  <summary><h3>B. Diagram Fishbone (6M) Berfokus pada Dua Cacat Teratas</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun kandidat faktor dari tim teknis lintas fungsi secara terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar faktor kandidat 6M (Man, Machine, Material, Method, Measurement, Environment) khusus untuk retak sudut stamping.</p>
  <h4>Poin bahasan</h4>
  <p>Material (kekerasan baja, arah serat/grain direction, variasi tebal); Machine (gaya tekan/tonase, kerataan ram); Method (pelumasan, radius tekuk die, kecepatan stroke, celah punch/die); Man (setting awal); Measurement (validasi awal sudah tuntas di Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Ishikawa (Fishbone) diagram</em>: alat visual pengelompokan kemungkinan sebab-akibat guna memastikan tidak ada dimensi proses penting yang terlewat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan saring: beri lingkaran merah pada 4–5 faktor paling potensial berdasarkan data stratifikasi dan pengalaman teknis; faktor yang terpilih diteruskan ke pengujian verifikasi nyata atau eksperimen DOE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 faktor kandidat utama dipilih untuk investigasi: (1) kekerasan &amp; arah serat coil baja; (2) radius ujung tekuk die ($R$); (3) celah (<em>clearance</em>) die; (4) jenis/jumlah pelumas stamping. Latihan: sebutkan 2 kandidat faktor khusus untuk cacat 'diameter lubang meleset'.</p>
  <h4>Batas Cakupan</h4>
  <p>Diagram Fishbone hanya menghasilkan hipotesis, bukan pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input pemilihan faktor eksperimen DOE pada Bab 7. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di diagram Fishbone dan menganggap faktor yang paling banyak ditulis di papan adalah akar masalah pasti tanpa uji data.</p>
  </details>


  <details>
  <summary><h3>C. Uji Laboratorium Material: Kekerasan, Ketebalan, dan Arah Serat</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi langsung dugaan perbedaan sifat mekanis antara coil Pemasok A dan B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan hasil uji tarik/kekerasan serta uji tekuk sederhana terhadap gulungan baja.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil uji kekerasan Rockwell HRB (Pemasok A: 58–62 HRB sesuai spek; Pemasok B: 68–74 HRB — terlalu keras/getas!); variasi ketebalan tepi vs tengah; orientasi arah gulungan (<em>rolling grain direction</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Work hardening / grain direction</em>: sifat logam lembaran yang lebih mudah retak bila ditekuk sejajar arah serat gulungan dibanding tegak lurus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi material: potong 5 sampel kupon dari coil A dan 5 dari coil B → kirim ke lab terakreditasi untuk uji komposisi kimia, kekerasan HRB, dan elongasi → bandingkan terhadap standar JIS G 3131 SPHC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji lab mengungkap coil Pemasok B memiliki nilai elongasi 24% (jauh di bawah standar kelenturan optimal 32%+) dan angka kekerasan 10 poin HRB di atas Pemasok A, memicu keretakan saat ditekuk tajam. Latihan: sebutkan 2 akibat langsung jika arah tekukan produk dibuat sejajar arah serat gulungan baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metalurgi fasa mikro baja secara mendalam (milik rumpun Material dan Metalurgi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti objektif kunci dalam audit Tier 2 Bab 6. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka yang tercetak di dokumen CoA pemasok lama tanpa melakukan uji laboratorium independen pada batch bermasalah.</p>
  </details>


  <details>
  <summary><h3>D. Pemeriksaan Fisik Kondisi Die (Tooling Audit)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kontribusi geometri alat dan pemeliharaan terhadap cacat retak dan lubang meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa parameter kritis cetakan stamping (celah, radius, pin penentu posisi).</p>
  <h4>Poin bahasan</h4>
  <p>Audit celah potong (<em>die clearance</em> ideal ~8–10% tebal pelat); pengukuran radius tekuk die ($R$ aus menajam atau terlalu kecil); kelonggaran <em>guide post/bushing</em>; keausan <em>pilot pin</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Die clearance</em>: jarak celah horizontal antara sisi punch dan lubang die yang memengaruhi kualitas potongan dan tinggi <em>burr</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhitungan cepat celah: untuk baja lunak tebal $t = 2{,}0\,\text{mm}$, celah total per sisi yang umum adalah $0{,}16–0{,}20\,\text{mm}$ ($8–10\% \times t$). Jika aktual $0{,}35\,\text{mm}$, risiko <em>burr</em> tajam dan tarikan tepi meningkat tajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemeriksaan optik menemukan <em>pilot pin</em> pengarah strip sudah aus 0,25 mm sehingga posisi lubang meleset tiap kali strip berhenti cepat, dan radius tekuk lokal mengecil tajam akibat goresan. Latihan: hitung rentang celah die per sisi yang sesuai untuk pelat SPHC tebal $t = 3{,}0\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan CAD cetakan progresif dari nol.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi input teknis sebelum pengaturan eksperimen DOE di Bab 7. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Fokus hanya menyalahkan bahan baku pemasok padahal cetakan stamping di pabrik sendiri sudah aus melewati batas pemeliharaan.</p>
  </details>


  <details>
  <summary><h3>E. Rantai 3-Legged 5-Why untuk Cacat Retak dan Lubang Meleset</h3></summary>
  <p><strong>Catatan:</strong> Merangkai akar masalah terjadinya cacat, lolosnya deteksi, dan kelemahan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rantai 5-Why tiga jalur yang didukung bukti fisik dan data uji.</p>
  <h4>Poin bahasan</h4>
  <p>Occurrence (mengapa retak terjadi: kekerasan baja B terlalu tinggi + radius die kecil + pelumasan kurang); Escape (mengapa lolos ke pelanggan: IQC hanya cek dimensi tebal, tidak cek kekerasan/CoA); Systemic (mengapa dibiarkan: syarat kekerasan tidak diuji berkala dan jadwal ganti pilot pin reaktif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Root cause chain</em>: alur kausal yang dapat dibaca balik dengan kata 'oleh karena itu' tanpa lompatan logika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji balik: baca rantai dari bawah ke atas; setiap pernyataan wajib terbukti secara fisik atau melalui eksperimen terkendali (bukan opini).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tidak ada jadwal penggantian preventif <em>pilot pin</em> berbasis jumlah pukulan → <em>pilot pin</em> aus 0,25 mm → strip bergeser saat langkah piercing → diameter lubang meleset 0,18 mm.' Latihan: tulis jalur <em>Escape</em> untuk menjelaskan mengapa lot baja keras Pemasok B bisa lolos masuk gudang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan dasar 8D dari Buku 60.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke audit Pemasok Tier 2 di Bab 6 dan optimasi DOE di Bab 7. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di alasan permukaan seperti 'baja kualitas jelek' tanpa mengecek mengapa barang itu bisa diterima dan mengapa cetakan ikut memperparah kondisi.</p>
  </details>


</details>


<details>
<summary><h2>Bab 6: Audit IATF 16949 di Pemasok Tier 2 (Sumber Variasi Baja)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendokumentasikan kunjungan audit pihak kedua di pemasok slitting/baja Tier 2 untuk memutus akar masalah variasi material masuk.</p>

  <details>
  <summary><h3>A. Persiapan Audit Darurat Berbasis Bukti Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Membawa hasil uji independen agar diskusi audit fokus pada fakta, bukan saling menyalahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan paket bukti pra-audit dan rencana telusur khusus pemasok Tier 2.</p>
  <h4>Poin bahasan</h4>
  <p>Lampirkan hasil uji HRB &amp; elongasi lot bermasalah; nomor heat/coil spesifik; daftar klausa relevan IATF 16949 (8.4 kontrol eksternal, 8.5.1 kontrol produksi, 8.7 ketidaksesuaian); agenda audit setengah hari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>For-cause audit</em>: audit mendadak atau khusus yang dipicu oleh kejadian ketidaksesuaian berat atau lonjakan cacat berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur paket pra-audit: (1) ringkasan data kerugian &amp; <em>p-chart</em>; (2) hasil uji lab resmi; (3) fokus area audit (gudang coil induk, proses slitting, laboratorium verifikasi, sistem pelabelan lot).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim SQE mengirim agenda dan hasil uji HRB 3 hari sebelum kunjungan sehingga pimpinan teknis Pemasok B tidak dapat mengelak dan sudah menyiapkan arsip MTC gulungan baja induk. Latihan: sebutkan 3 bukti wajib yang harus dibawa saat <em>for-cause audit</em> material.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit sertifikasi pihak ketiga ISO 9001 penuh (milik Buku 59).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung temuan stratifikasi Bab 3 dan uji lab Bab 5. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan audit darurat tanpa membawa nomor lot dan hasil uji fisik sehingga pertemuan hanya berisi debat lisan.</p>
  </details>


  <details>
  <summary><h3>B. Temuan Lapangan Kunci di Pemasok Tier 2</h3></summary>
  <p><strong>Catatan:</strong> Menemukan bagaimana baja berkarakteristik terlalu keras bisa lolos dikirim sebagai spesifikasi SPHC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pola kegagalan pengendalian mutu material pada rantai sub-pemasok.</p>
  <h4>Poin bahasan</h4>
  <p>Temuan 1 (Major): pencampuran stok gulungan baja dari dua grade berbeda di rak yang sama akibat label lepas; Temuan 2 (Major): pemotongan slitting tidak mencatat balik nomor heat ke label gulungan kecil; Temuan 3 (Minor): laporan MTC yang dilampirkan merupakan salinan batch bulan lalu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Grade mix-up</em>: tercampurnya bahan baku bermutu/sifat mekanis berbeda akibat lemahnya identitas lot dan pemisahan penyimpanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip penelusuran (<em>traceability drill</em>): pilih satu gulungan kecil siap kirim → minta ditunjukkan nomor heat baja induknya → cocokkan dengan laporan MTC asli. Jika terputus atau salinan tidak cocok, catat sebagai Major NC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit mengungkap pekerja gudang Pemasok B menumpuk sisa coil SPCC keras di area SPHC lunak karena papan nama rak jatuh 2 bulan lalu — menjelaskan mengapa retak muncul mendadak pada pengiriman tertentu! Latihan: tulis satu pernyataan temuan P-B-K untuk kasus salinan MTC usang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur hukum pemutusan kontrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab secara langsung misteri lompatan pada grafik SPC Bab 4. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya duduk di kantor pemasok memeriksa sertifikat ISO 9001 tanpa pernah mengecek label fisik pada gulungan baja di gudang belakang.</p>
  </details>


  <details>
  <summary><h3>C. Mengunci Tindakan Korektif Pemasok Tier 2 (CAP &amp; Containment)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemasok Tier 2 segera menertibkan stok dan memulihkan ketertelusuran lot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan persyaratan verifikasi wajib sebelum Pemasok B diizinkan mengirim kembali.</p>
  <h4>Poin bahasan</h4>
  <p>Sortir &amp; uji ulang seluruh stok gulungan di gudang Pemasok B (hardness check 100% per coil induk); pemasangan kode warna cat di tepi gulungan; pencetakan ulang barcode nomor heat pada setiap gulungan hasil slitting; pengiriman wajib disertai MTC asli tercocokkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Mistake-proofing identification</em>: penggunaan penandaan fisik jelas (kode warna atau pemindai barcode) untuk mencegah salah ambil grade bahan baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gerbang rilis kembali: (1) setiap coil masuk dari Pemasok B wajib diverifikasi angka HRB aktual di MTC; (2) 3 pengiriman pertama diperiksa uji kekerasan acak di IQC pabrik stamping; (3) status pengiriman dipantau ketat pada <em>p-chart</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok B menerapkan kode warna hijau (SPHC lunak) vs kuning (SPCC keras) di sisi gulungan dan sistem scan barcode sebelum muat truk; kasus salah grade langsung turun menjadi nol. Latihan: sebutkan 3 bukti yang wajib diminta untuk menutup temuan <em>grade mix-up</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penagihan penalti komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup jalur variasi eksternal sehingga eksperimen DOE di Bab 7 menjadi bersih. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima janji lisan pemasok 'nanti gudang kami rapikan' tanpa memverifikasi bukti foto dan uji coba pada 3 pengiriman berikutnya.</p>
  </details>


  <details>
  <summary><h3>D. Memperbarui Gerbang IQC Bahan Baku Baja di Pabrik Stamping</h3></summary>
  <p><strong>Catatan:</strong> Menambah lapis pengaman ringan namun efektif pada saat penerimaan coil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang pengecekan cepat CoA dan kekerasan baja di pos IQC.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi nomor heat fisik = MTC; pencatatan nilai HRB &amp; ketebalan tepi-tengah-tepi ke spreadsheet tren; penolakan otomatis jika nilai HRB di atas batas kesepakatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Incoming material gate</em>: saringan cepat guna mencegah variasi bahan baku kembali masuk ke lini produksi setelah proyek selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 5 menit per coil: cocokkan label fisik dengan MTC asli → catat angka ketebalan di 3 titik lebar coil → periksa kesesuaian HRB dengan batas kontrak → beri stiker hijau lulus sebelum diletakkan di rak Press-03.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penambahan cek cepat MTC 5 menit berhasil menolak 1 coil dengan HRB 69 sebelum pernah naik ke mesin Press-03, mencegah potensi kerugian scrap Rp25.000.000. Latihan: jelaskan mengapa cek HRB di awal lebih murah dibanding menyortir 10.000 braket jadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur uji tarik lab eksternal ISO/IEC 17025 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan perbaikan pemasok dengan sistem harian dari Buku 60. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan nomor heat fisik hanya karena surat jalan tampak cocok secara jumlah berat kilogram.</p>
  </details>


  <details>
  <summary><h3>E. Dampak Terukur Pasca-Audit Tier 2 Sebelum DOE Dimulai</h3></summary>
  <p><strong>Catatan:</strong> Mencatat hasil antara (interim result) setelah sumber variasi material terkunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan seberapa besar penurunan cacat yang disumbang oleh perbaikan pemasok vs optimasi proses.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi 2 minggu pasca-penguncian coil: tingkat cacat total turun drastis dari <strong>8,0% menjadi 3,2%</strong>! Retak akibat salah grade hilang, menyisakan retak tekuk marginal akibat radius/pelumasan dan lubang meleset akibat ausnya pin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Staged improvement tracking</em>: pengukuran bertahap dampak setiap intervensi agar tim tahu kontribusi nyata tiap solusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pencatatan berjenjang: Baseline 8,0% → Setelah perbaikan material Tier 2: <strong>3,2%</strong> (turun 4,8 poin persentase / 60% dari total masalah!). Sisa 3,2% inilah sasaran utama perbaikan proses &amp; DOE di Bab 7–8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik <em>p-chart</em> memperlihatkan penurunan tangga nyata dari 8,0% ke 3,2% tepat di minggu ke-8, jauh lebih stabil sehingga kini aman untuk menjalankan eksperimen DOE. Latihan: hitung penghematan bulanan sementara dari penurunan cacat 8,0% → 3,2% pada volume 100.000 pcs @ Rp15.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan 8,0% → 3,2% belum mencapai target akhir &lt; 1%.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan sempurna untuk eksperimen faktorial DOE di Bab 7. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan proyek perbaikan saat cacat sudah turun ke 3,2% dan lupa bahwa target awal adalah &lt; 1% (hampir nol).</p>
  </details>


</details>


<details>
<summary><h2>Bab 7: Fase Improve: Merancang Eksperimen DOE Faktorial 2³</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan desain eksperimen (DOE) menurut panduan resmi NIST untuk menemukan kombinasi parameter stamping optimal yang menekan sisa cacat retak tekuk.</p>

  <details>
  <summary><h3>A. Mengapa Tidak Memakai Uji Satu Faktor (OFAT)?</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunggulan DOE dibanding coba-coba mengubah satu variabel secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kelemahan pendekatan <em>One-Factor-at-a-Time (OFAT)</em> dibanding desain faktorial $2^k$.</p>
  <h4>Poin bahasan</h4>
  <p>OFAT gagal mendeteksi <strong>interaksi</strong> antar-faktor (misal pengaruh pelumasan bergantung pada radius tekuk die); pemborosan jumlah sampel; risiko jatuh di optimum palsu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Interaction effect</em>: kondisi ketika pengaruh satu faktor terhadap output (retak/burr) berbeda besarnya tergantung pada pengaturan faktor lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan cepat: desain faktorial penuh $2^3$ hanya membutuhkan 8 kombinasi dasar (16 percobaan jika direplikasi 2×) untuk mengestimasi seluruh 3 efek utama, 3 interaksi dua arah, dan 1 interaksi tiga arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah oli stamping mungkin hanya memberi sedikit hasil saat radius die tajam, tetapi menghasilkan lompatan kualitas besar ketika dipasangkan dengan radius die yang diperbesar. Latihan: berapa jumlah kombinasi dasar untuk desain faktorial penuh $2^4$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan fraksional kompleks atau Response Surface lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan panduan resmi NIST untuk perbaikan proses. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah-ubah tiga setelan mesin sekaligus secara acak lalu kebingungan menentukan setelan mana yang benar-benar memperbaiki produk.</p>
  </details>


  <details>
  <summary><h3>B. Memilih 3 Faktor, Level Rendah (-1) / Tinggi (+1), dan Variabel Respons</h3></summary>
  <p><strong>Catatan:</strong> Merancang matriks eksperimen $2^3$ yang aman dijalankan pada mesin produksi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan level faktor (-1/+1) dan variabel respons kontinu yang akurat untuk eksperimen stamping.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor A: Radius Tekuk Die ($-1$: $2{,}0\,\text{mm}$; $+1$: $3{,}5\,\text{mm}$). Faktor B: Jenis/Aplikasi Pelumas ($-1$: semprot tipis; $+1$: roller oli merata). Faktor C: Kecepatan Tekan ($-1$: 25 spm; $+1$: 40 spm). Respons $Y$: nilai skor keparahan retak/penipisan dinding (%) terukur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Coded variables (-1, +1)</em>: pengkodean level rendah dan tinggi agar efek tiap faktor dapat dibandingkan secara adil pada skala seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat respons DOE: gunakan variabel <strong>kontinu</strong> (misal persentase penipisan dinding di sudut tekuk atau gaya tarik maksimum sebelum retak), bukan hanya 'OK/NG', agar eksperimen 16 run sudah memiliki daya statistik tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengukur penipisan dinding pelat (%) di sudut tekuk memakai mikrometer ujung bola jauh lebih informatif daripada sekadar menghitung jumlah barang yang patah. Latihan: sebutkan batas fisik agar pemilihan level $+1$ pada kecepatan tekan tetap aman bagi mesin.</p>
  <h4>Batas Cakupan</h4>
  <p>Radius $3{,}5\,\text{mm}$ harus dipastikan terlebih dahulu masih diizinkan oleh toleransi fungsi gambar produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rancangan matriks pelaksanaan di Subbab C. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih rentang level terlalu sempit (misal 25 vs 26 spm) sehingga efek perbaikan tenggelam di dalam derau alami mesin.</p>
  </details>


  <details>
  <summary><h3>C. Prinsip Randomisasi, Replikasi, dan Eksekusi Percobaan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari gangguan luar (mesin makin panas, coil menipis) yang dapat merusak hasil DOE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan fungsi pengacakan urutan jalan (<em>randomization</em>) dan pengulangan (<em>replication</em>) pada $2^3$.</p>
  <h4>Poin bahasan</h4>
  <p>Standard order vs Random run order; replikasi 2× (total 16 run); penambahan <em>center point</em> opsional bila ingin mendeteksi kelengkungan; pencatatan teliti setiap percobaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Randomization</em>: mengacak urutan pelaksanaan kombinasi faktor agar faktor pengganggu luar tersebar merata dan tidak mengotori satu faktor tertentu saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur eksekusi 16 run: (1) kunci 1 coil SPHC terverifikasi untuk seluruh eksperimen; (2) cetak tabel urutan acak; (3) pada setiap run, buang 5 unit pemanasan awal, lalu ambil 5 unit sampel untuk diukur respons $Y$; (4) catat bila ada anomali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika semua run berkecepatan rendah dijalankan pagi hari saat mesin dingin dan kecepatan tinggi dijalankan siang saat mesin panas, pengaruh kecepatan akan tercampur dengan suhu mesin; pengacakan menghilangkan bias tersebut. Latihan: jelaskan mengapa wajib memakai 1 gulungan baja yang sama selama DOE.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rancangan split-plot kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan data bersih untuk analisis efek di Bab 8. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan eksperimen berurutan dari baris 1 ke baris 8 tanpa pengacakan demi menghemat waktu ganti pengaturan die.</p>
  </details>


  <details>
  <summary><h3>D. Menyiapkan Lembar Pengumpulan Data DOE yang Rapi</h3></summary>
  <p><strong>Catatan:</strong> Meminimalkan salah tulis saat tim berada di sekitar suara bising mesin stamping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel rekaman percobaan dengan kolom lengkap sebelum tombol Start ditekan.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: Run Order, Std Order, Faktor A, B, C, Tanggal/Jam, ID Operator, Hasil Ukur 1–5, Rata-rata $Y$, Catatan Anomali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Data integrity during DOE</em>: ketertiban mencatat hasil aktual sesuai nomor urut percobaan agar tidak tertukar saat dimasukkan ke perangkat lunak statistik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat pra-uji: pastikan seluruh tim (teknisi die, operator, QC) membaca baris yang sama, alat ukur sudah terkalibrasi, dan setiap sampel fisik diberi spidol nomor urut <code>R01</code> hingga <code>R16</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat 16 set sampel disimpan berlabel <code>R01</code>–<code>R16</code>, analisis ulang dapat dilakukan jika ditemukan satu angka ketik yang terlihat janggal. Latihan: sebutkan 3 risiko jika sampel tidak diberi nomor urut segera setelah keluar dari die.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman perangkat lunak statistik R/Python/Minitab.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kelancaran analisis statistik di Bab 8. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti urutan jalan diam-diam di tengah eksperimen tanpa memperbarui label catatan sampel.</p>
  </details>


  <details>
  <summary><h3>E. Keselamatan Kerja Saat Penggantian Pengaturan Die Eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pengujian eksperimen cepat tidak pernah mengorbankan prosedur K3 mesin tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan verifikasi pengamanan sebelum menjalankan setiap kombinasi eksperimen baru.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan LOTO (<em>Lockout/Tagout</em>) saat menyetel atau mengganti insert radius die; pemeriksaan ulang sensor pengaman cahaya (<em>light curtain</em>); verifikasi tinggi tutup mesin (<em>shut height</em>) agar die tidak pecah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Zero-harm DOE</em>: kewajiban menjaga keselamatan operator dan keutuhan cetakan selama siklus eksperimen berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist setiap ganti setting: (1) kunci saklar utama/LOTO; (2) bersihkan pelat tekan; (3) uji <em>dry run</em> satu siklus pelan; (4) verifikasi sensor pengaman aktif; (5) baru jalankan pengambilan sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengecekan ulang <em>shut height</em> saat memasang insert radius baru $3{,}5\,\text{mm}$ mencegah benturan berlebih yang bisa merusak die utama. Latihan: sebutkan 3 pemeriksaan keselamatan wajib saat berganti dari run kecepatan 25 ke 40 spm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan SOP K3 spesifik mesin press pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup persiapan eksperimen sebelum membaca hasil analisis di Bab 8. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Melepas sementara pengaman tangan mesin press agar operator lebih cepat mengambil sampel uji coba.</p>
  </details>


</details>


<details>
<summary><h2>Bab 8: Analisis Hasil DOE dan Uji Konfirmasi (Confirm Run)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan angka eksperimen $2^3$ menjadi setelan proses terbaik yang terbukti secara statistik dan lapangan.</p>

  <details>
  <summary><h3>A. Membaca Efek Utama (Main Effects) dan Diagram Pareto Efek</h3></summary>
  <p><strong>Catatan:</strong> Menentukan faktor mana yang paling kuat menggerakkan nilai respons penipisan dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menginterpretasikan efek utama Faktor A, B, dan C dari tabel $2^3$.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus efek utama $\text{Effect} = \bar{Y}_{(+1)} - \bar{Y}_{(-1)}$; perbandingan besar efek A (Radius Die = besar sekali), B (Pelumasan roller = sedang-kuat), C (Kecepatan tekan = kecil/tidak signifikan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Main effect</em>: rata-rata perubahan respons output ketika satu faktor digeser dari level rendah (-1) ke level tinggi (+1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah interpretasi: hitung rata-rata semua run bernilai $+1$ dan $-1$ untuk tiap faktor → selisih terbesar menandakan pengungkit utama. Plot ke grafik Pareto efek untuk membedakan faktor signifikan dari derau acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata penipisan dinding turun dari 22% pada radius $2{,}0\,\text{mm}$ menjadi 11% pada radius $3{,}5\,\text{mm}$ (efek besar $-11\%$!); kecepatan tekan 25 vs 40 spm hanya berubah 0,8% (tidak signifikan!). Latihan: jika kecepatan tekan tidak berpengaruh buruk terhadap mutu, level mana yang sebaiknya dipilih demi produktivitas?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan tabel ANOVA/p-value secara manual penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar memilih kombinasi optimal pada Subbab C. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa menurunkan kecepatan mesin ke 25 spm (mengorbankan output pabrik 37%) padahal data DOE membuktikan kecepatan tidak memengaruhi retak.</p>
  </details>


  <details>
  <summary><h3>B. Membaca Grafik Interaksi Dua Arah (A × B)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan sinergi tersembunyi antara radius die dan metode pelumasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dua garis tidak sejajar pada grafik interaksi untuk memilih kombinasi paling tangguh.</p>
  <h4>Poin bahasan</h4>
  <p>Arti garis sejajar (tidak ada interaksi) vs garis berpotongan/menyebar (ada interaksi kuat); kasus nyata: pelumasan roller merata bekerja paling dramatis ketika dipasangkan dengan radius $3{,}5\,\text{mm}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Two-factor interaction (AB)</em>: sinergi atau konflik ketika pengaruh kombinasi dua faktor bersama berbeda dari penjumlahan masing-masing faktor secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara baca cepat: tarik dua garis rata-rata respons pada level B (-1 dan +1) melintasi sumbu A (-1 dan +1). Pilih sudut kombinasi yang memberi rata-rata respons <strong>paling rendah dan paling stabil</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kombinasi Radius $3{,}5\,\text{mm}$ + Roller Oli menghasilkan penipisan hanya 9% (jauh di bawah ambang retak 18%), sedangkan kombinasi Radius $2{,}0\,\text{mm}$ + Semprot Tipis mencapai 26% (rawan retak). Latihan: sebutkan mengapa kombinasi terbaik terkadang tidak terlihat bila hanya memakai eksperimen OFAT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interaksi tiga arah tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci pilihan resep parameter terbaik di Subbab C. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus pertimbangan biaya hanya karena satu faktor terlihat sedikit lebih baik secara angka tanpa mengecek signifikansi praktisnya.</p>
  </details>


  <details>
  <summary><h3>C. Menetapkan Pengaturan Optimal (Sweet Spot) yang Ekonomis</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan performa mutu, kapasitas produksi, dan biaya operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun spesifikasi parameter kerja final hasil DOE.</p>
  <h4>Poin bahasan</h4>
  <p>Pilihan final: Faktor A = <strong>Radius $3{,}5\,\text{mm}$</strong>; Faktor B = <strong>Roller Oli Otomatis</strong> (merata dan hemat oli); Faktor C = <strong>Kecepatan 40 spm</strong> (kapasitas penuh dipertahankan karena efek terhadap retak tidak signifikan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Optimal operating window</em>: kombinasi parameter proses yang menghasilkan mutu terbaik dengan produktivitas tinggi dan biaya wajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kelayakan: pastikan seluruh parameter terpilih berada di dalam jendela kemampuan mesin, disetujui bagian Engineering (gambar revisi radius jika perlu), dan mudah dijalankan operator setiap shift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keputusan akhir justru mempertahankan kecepatan produksi penuh 40 spm sambil mengubah radius dan pelumasan, sehingga output pabrik tidak berkurang sedikit pun saat mutu meningkat drastis. Latihan: sebutkan 2 alasan mengapa uji coba awal tidak langsung memodifikasi seluruh cetakan sebelum konfirmasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penganggaran modal penggantian mesin press baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju langkah wajib uji konfirmasi pada Subbab D. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan proyek selesai begitu grafik DOE muncul tanpa menjalankan produksi konfirmasi (<em>confirmation run</em>).</p>
  </details>


  <details>
  <summary><h3>D. Uji Konfirmasi (Confirmation Run) pada Skala Produksi Nyata</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa prediksi matematis DOE benar-benar terwujud di lantai pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dan mengevaluasi hasil <em>confirmation run</em> pada minimal 1.000 unit berturut-turut.</p>
  <h4>Poin bahasan</h4>
  <p>Menjalankan setelan optimal pada kondisi harian nyata (shift berbeda, kecepatan 40 spm); membandingkan hasil aktual vs prediksi model; pemantauan penipisan dinding dan jumlah retak aktual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Confirmation run</em>: percobaan verifikasi independen setelah analisis DOE selesai untuk memastikan perbaikan dapat diulang (<em>reproducible</em>) di produksi rutin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lulus: jika rata-rata hasil aktual berada di dalam rentang prediksi model dan persentase cacat retak turun tajam (target &lt; 0,5%), setelan siap dibakukan permanen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji konfirmasi 5.000 unit pada kombinasi final ($R=3{,}5\,\text{mm}$, roller oli, 40 spm) menghasilkan <strong>penipisan rata-rata 9,4%</strong> dan <strong>0 unit retak sudut</strong>! Latihan: apa tindakan tim jika hasil <em>confirmation run</em> ternyata melenceng jauh dari prediksi DOE?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji validasi ketahanan lelah komponen jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti kuat untuk mengunci standar di Control Plan Bab 9. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil rata-rata 16 run eksperimen singkat sudah cukup membuktikan stabilitas jangka panjang untuk ratusan ribu unit.</p>
  </details>


  <details>
  <summary><h3>E. Penurunan Cacat Tahap Kedua: Dari 3,2% Menjadi 0,7%</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan hasil kumulatif intervensi pemasok + perbaikan die + optimasi DOE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum kontribusi terukur masing-masing perbaikan pada grafik air terjun (<em>waterfall chart</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Baseline: <strong>8,0%</strong> → Perbaikan Baja Tier 2: <strong>3,2%</strong> (−4,8%) → Optimasi DOE &amp; Radius/Roller Oli: <strong>1,1%</strong> (−2,1%) → Penggantian Preventif Pilot Pin: <strong>0,7%</strong> (−0,4%) → Total penurunan <strong>91%</strong>!</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Defect waterfall bridge</em>: grafik bertingkat yang menunjukkan persentase pengurangan cacat dari setiap solusi spesifik secara transparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit angka: pastikan setiap penurunan dapat ditautkan ke tanggal implementasi nyata di grafik tren harian dan tidak ada penghitungan ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 8.000 cacat/bulan menjadi tinggal ~700 cacat/bulan (0,7% — melampaui target &lt; 1%!). Langkah selanjutnya (Bab 9–10) berfokus menekan 0,7% lebih dekat ke nol dan mencegah cacat kembali naik. Latihan: hitung nilai rupiah penghematan bulanan pada tingkat cacat 0,7% dibanding 8,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Masih ada sisa 0,7% (terutama <em>burr</em> ringan dan gores penanganan) yang dikunci melalui poka-yoke di Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fase <em>Improve</em> utama sebelum pembakuan <em>Zero Defect Mindset</em>. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan klaim sukses 'cacat turun 91%' kepada direksi tanpa memisahkan kontribusi tiap proyek perbaikan.</p>
  </details>


</details>


<details>
<summary><h2>Bab 9: Perbaikan Mekanis &amp; Poka-Yoke di Lini Stamping dan Perakitan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan perangkat anti-salah untuk memberantas sisa cacat posisi lubang, orientasi terbalik, dan kelalaian perawatan die.</p>

  <details>
  <summary><h3>A. Penggantian Preventif Pilot Pin Berbasis Jumlah Pukulan (Stroke)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah keausan perlahan menjadi cacat dimensi lubang meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan interval servis cetakan berbasis hitungan pukulan aktual, bukan keluhan rusak.</p>
  <h4>Poin bahasan</h4>
  <p>Pemasangan penghitung <em>stroke</em> mekanis/digital di Press-03; batas pengasahan pisau tiap 25.000 pukulan dan penggantian <em>pilot pin</em> tiap 100.000 pukulan; integrasi ke jadwal pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Stroke-based preventive maintenance</em>: jadwal servis alat cetak berdasarkan beban kerja aktual (jumlah siklus tekan) alih-alih kalender atau kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur transisi: catat jumlah pukulan hingga ukuran lubang mulai menyimpang (misal 120.000 pukulan) → tetapkan interval servis aman ~80% dari batas tersebut (100.000 pukulan) → kunci jadwal otomatis di papan pemeliharaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sejak jadwal ganti <em>pilot pin</em> tiap 100.000 pukulan dijalankan, cacat lubang meleset turun drastis dari 0,4% menjadi &lt; 0,05%. Latihan: jelaskan mengapa servis berbasis kalender (misal tiap 1 bulan) kurang akurat untuk cetakan yang volumenya naik-turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metodologi RCM menyeluruh (milik rumpun Manajemen Perawatan).</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci perbaikan dimensi lubang hasil audit Bab 5. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda penggantian pin aus sampai produk cacat ditemukan oleh lini perakitan karena mengejar target output harian.</p>
  </details>


  <details>
  <summary><h3>B. Memasang Sensor Anti-Salah (Poka-Yoke) pada Lini Stamping</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan mesin otomatis seketika jika strip baja bergeser atau terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perangkat <em>poka-yoke</em> tipe penghentian (<em>control</em>) dari sekadar peringatan lampu (<em>warning</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Sensor <em>misfeed</em> pada pilot pin; sensor keberadaan oli pada roller otomatis; sensor posisi komponen pada jig perakitan akhir; keunggulan penghentian otomatis dibanding alarm suara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Poka-yoke</em>: mekanisme rancangan sederhana dan berbiaya rendah yang mencegah kesalahan manusia terjadi atau langsung mendeteksi sebelum produk cacat berpindah ke proses berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hierarki keandalan: (1) Buat tidak mungkin dipasang salah secara fisik (pin asimetris); (2) Hentikan mesin otomatis jika salah; (3) Peringatan lampu/suara (paling lemah karena bisa diabaikan operator).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor level oli di tangki roller otomatis menghentikan Press-03 sebelum pelumas habis, mencegah terulangnya kejadian retak mendadak akibat kering oli. Latihan: rancang satu ide <em>poka-yoke</em> fisik sederhana agar braket tidak dapat masuk ke kotak perakitan dalam posisi terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman PLC atau desain rangkaian elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah regresi pada lini Press-03 dan perakitan di Bab 10. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lampu peringatan kecil yang bunyinya akhirnya dimatikan operator karena dianggap mengganggu.</p>
  </details>


  <details>
  <summary><h3>C. Pencegahan Gores dan Penyok Saat Penanganan Material (Handling)</h3></summary>
  <p><strong>Catatan:</strong> Menangani sisa cacat kosmetik minor dari kotak penampung dan perpindahan barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi keranjang dan jalur luncur (<em>chute</em>) agar komponen tidak saling bentur saat jatuh dari mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Pelapisan karet/poliuretan pada jalur luncur; penggunaan sekat partisi kotak plastik (<em>returnable dunnage</em>) menggantikan penumpukan bebas dalam drum besi; aturan tinggi tumpukan maksimum.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Handling damage prevention</em>: perlindungan fisik komponen selama pemindahan antar-stasiun guna menekan cacat gores dan deformasi tepi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit 10 menit: ikuti perjalanan 1 komponen sejak jatuh keluar mesin → masuk kotak → diangkut troli → diambil operator rakitan; tandai setiap titik jatuh bebas &gt; 15 cm atau kontak logam-ke-logam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melapisi jalur luncur besi dengan strip karet tipis dan menambahkan partisi karton menurunkan cacat penyok tepi dari 0,3% menjadi 0,04% dengan biaya investasi hanya Rp1.500.000. Latihan: sebutkan 3 titik rawan gores saat pemindahan braket dari stamping ke perakitan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain tata letak gudang logistik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah cacat minor yang tersisa setelah optimasi DOE. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginvestasikan ratusan juta memperbaiki akurasi cetakan lalu membiarkan braket jadi jatuh saling menghantam ke dalam bak besi kosong.</p>
  </details>


  <details>
  <summary><h3>D. Standardisasi Penyetelan Awal (First-Piece Verification)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap pergantian gulungan baja atau pemasangan ulang die dimulai dalam kondisi tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur pemeriksaan 5 unit pertama (<em>first-piece approval</em>) sebelum produksi massal diizinkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecekan tebal, radius, dimensi lubang, tinggi tekuk, dan <em>burr</em> pada 5 pcs pertama; tanda tangan persetujuan bersama operator dan inspektur; aturan larangan produksi sebelum lulus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>First-piece inspection</em>: gerbang verifikasi wajib setelah setiap penyetelan mesin, perbaikan die, atau pergantian batch bahan baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat: tekan 5 unit awal → ukur seluruh titik SC/CC → cek visual sudut tekuk dan <em>burr</em> → tempel label tanda lulus di papan mesin → baru tekan tombol mode otomatis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu kali verifikasi awal shift menangkap posisi <em>die</em> yang kurang rapat $0{,}15\,\text{mm}$ pada pukulan ke-3, menyelamatkan 12.000 unit produksi berikutnya dari cacat beruntun. Latihan: sebutkan 3 kejadian pemicu wajib ulang <em>first-piece verification</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan sampling lot datang (milik Buku 60).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas awal shift dengan disiplin <em>Control Plan</em> Bab 11. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandatangani formulir verifikasi unit pertama secara formalitas di akhir shift setelah ribuan unit sudah selesai diproduksi.</p>
  </details>


  <details>
  <summary><h3>E. Evaluasi Efektivitas Poka-Yoke dengan Uji Sengaja (Red Rabbit Test)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sensor anti-salah benar-benar bekerja dan tidak sekadar menempel di mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaksanakan pengujian harian menggunakan sampel cacat yang sengaja dibuat (<em>red rabbit</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Membuat sampel cacat referensi bercat merah (retak buatan, lubang terlewat, posisi miring); memasukkan sampel tersebut di awal setiap shift untuk menguji apakah sensor benar-benar menghentikan mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Red rabbit test (challenge part)</em>: sampel uji berstatus cacat yang digunakan khusus untuk memverifikasi keandalan perangkat <em>poka-yoke</em> atau kamera inspeksi otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan wajib: setiap awal shift jalankan <em>red rabbit</em> melewati sensor. Jika sensor <strong>gagal</strong> menangkap sampel merah, hentikan produksi dan perbaiki sensor sebelum satu unit pun diproduksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat uji awal shift, sampel merah lolos tanpa menghentikan Press-03 karena debu oli menutupi lensa sensor optik; lensa segera dibersihkan dan diverifikasi ulang lulus. Latihan: jelaskan bahaya menyimpan sampel <em>red rabbit</em> di kotak yang sama dengan produk baik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validasi perangkat lunak penglihatan komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kesiapan lini menuju budaya <em>Zero Defect</em> di Bab 10. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan sensor otomatis yang terpasang setahun lalu masih 100% akurat tanpa pernah diuji menggunakan sampel cacat.</p>
  </details>


</details>


<details>
<summary><h2>Bab 10: Lini Perakitan dengan Budaya Zero Defect Mindset</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas hasil dari mesin stamping ke lini perakitan akhir dengan membangun disiplin berhenti-panggil-tunggu (Jidoka).</p>

  <details>
  <summary><h3>A. Arti Praktis Zero Defect: Bukan Manusia Sempurna, melainkan Sistem Peduli</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan mitos bahwa nol cacat dicapai dengan memarahi operator agar tidak pernah salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip <em>Do Not Accept, Do Not Make, Do Not Pass</em> dalam bahasa operasional harian.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga aturan emas stasiun kerja: jangan terima komponen cacat dari stasiun sebelumnya; jangan buat cacat di stasiun sendiri; jangan teruskan cacat ke stasiun berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Zero defect mindset</em>: keyakinan operasional bahwa setiap cacat dapat dicegah melalui perbaikan sistem, standar jelas, dan keberanian menghentikan proses saat anomali terjadi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji budaya di lantai kerja: tanyakan kepada operator secara acak, 'Jika melihat komponen sedikit retak atau baut kurang kencang, apa yang terjadi kalau Anda menekan tombol berhenti?' Jika jawabannya 'takut dimarahi karena target kurang', budaya nol cacat belum lahir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator perakitan menemukan braket dari stamping sedikit bergeser lubangnya, langsung menghentikan tali perakitan selama 3 menit untuk memanggil supervisor alih-alih memaksa baut masuk memakai palu. Latihan: terjemahkan tiga aturan emas ke dalam kalimat instruksi sederhana untuk operator baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori psikologi organisasi akademik (milik Bidang 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan perbaikan teknis Bab 9 dengan keberlanjutan manusia. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan slogan 'Zero Defect' hanya sebagai spanduk dinding sementara supervisor tetap menghukum operator yang menghentikan lini demi mutu.</p>
  </details>


  <details>
  <summary><h3>B. Menerapkan Sistem Berhenti-Panggil-Tunggu (Andon &amp; Stop Rule)</h3></summary>
  <p><strong>Catatan:</strong> Memberi wewenang dan alat jelas bagi operator untuk meminta bantuan seketika saat anomali muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang aturan respons cepat (<em>Stop–Call–Wait</em>) di lini perakitan komponen otomotif.</p>
  <h4>Poin bahasan</h4>
  <p>Tombol/lampu Andon (Hijau normal, Kuning butuh bantuan, Merah lini berhenti); target waktu datang supervisor (&lt; 2 menit); larangan menyembunyikan barang cacat di laci meja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Stop–Call–Wait (Jidoka)</em>: protokol yang memberdayakan operator menghentikan proses abnormal dan segera memanggil penanggung jawab tanpa menunggu akhir shift.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan respons: lampu kuning menyala → leader datang dalam 60–120 detik untuk membantu; jika masalah tak selesai dalam 1 siklus waktu (<em>takt time</em>) → lini berhenti penuh (merah) hingga penyebab aman ditangani.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah aturan <em>Stop–Call–Wait</em> diterapkan, waktu deteksi awal baut macet turun dari 4 jam (di akhir shift) menjadi 2 menit, menekan jumlah unit bongkar ulang hingga 95%. Latihan: sebutkan 3 dukungan yang wajib disiapkan manajemen agar operator berani menekan tombol Andon.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem kabel/nirkabel Andon perangkat keras tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengamanan mekanis <em>poka-yoke</em> Bab 9. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lampu Andon yang hanya menyala tetapi tidak ada leader yang datang menolong dalam waktu 10 menit.</p>
  </details>


  <details>
  <summary><h3>C. Standard Work dan Visual Management di Meja Perakitan</h3></summary>
  <p><strong>Catatan:</strong> Membuat cara kerja benar menjadi cara kerja paling mudah dan cepat dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kejelasan urutan kerja, pencahayaan, dan penandaan batas lulus di stasiun perakitan.</p>
  <h4>Poin bahasan</h4>
  <p>Lembar <em>Standard Work</em> satu halaman bergambar; penandaan titik torsi baut (<em>torque mark</em>) memakai spidol cat; tata letak wadah teratur (kiri-ke-kanan) guna mencegah langkah terlewat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Torque stripe / witness mark</em>: garis cat warna yang digoreskan melintasi kepala baut dan permukaan logam setelah pengencangan torsi untuk bukti visual cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan visual 3 detik: supervisor berdiri di belakang meja perakitan; tanpa bertanya, apakah langsung terlihat (1) di mana wadah komponen OK/NG; (2) urutan pemasangan baut; (3) status kalibrasi kunci torsi?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penerapan spidol tanda torsi setelah kunci torsi elektrik berbunyi hijau mengeliminasi keluhan baut kendor di pelanggan Tier 1 selama 12 bulan penuh. Latihan: rancang 3 penandaan visual sederhana pada meja perakitan braket sasis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas studi waktu ergonomi MTM penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan stabilitas perakitan dengan penutupan kasus di Bab 11. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempelkan SOP tertulis 6 halaman huruf kecil di papan belakang sehingga tidak pernah terbaca operator saat merakit.</p>
  </details>


  <details>
  <summary><h3>D. Pertemuan Tinjauan Cepat Pergantian Shift (Handover Quality)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah informasi masalah teknis hilang ketika regu pagi pulang dan regu sore masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memimpin serah terima shift 5 menit berfokus risiko mutu dan anomali terbaru.</p>
  <h4>Poin bahasan</h4>
  <p>Buku log kejadian khusus (ganti coil, bunyi mesin aneh, perbaikan die sementara, sampel ditahan); verifikasi fisik status kotak merah/kuning bersama kedua kepala regu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quality shift handover</em>: transfer terstruktur kondisi proses dan peringatan mutu antar-regu kerja yang bergantian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist 5 menit: (1) status kualitas saat ini (aman/peringatan); (2) nomor coil aktif yang terpasang; (3) kejadian abnormal shift lalu; (4) jumlah barang di kotak karantina merah; (5) fokus pemeriksaan jam pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepala regu pagi mengabarkan secara tertulis bahwa roller oli baru diisi ulang dan <em>red rabbit</em> lulus pukul 07.00; regu sore langsung siaga memeriksa ketepatan posisi gulungan baja cadangan. Latihan: sebutkan 3 akibat buruk jika serah terima shift hanya dilakukan lewat obrolan sambil lalu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan lembur karyawan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin harian tetap konsisten lintas tiga shift. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengosongkan buku serah terima dengan tulisan 'OK semua' padahal tadi siang sempat terjadi dua kali henti mesin karena die macet.</p>
  </details>


  <details>
  <summary><h3>E. Merayakan Pencegahan Masalah (Positive Reinforcement)</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat kebiasaan melapor masalah dini tanpa rasa takut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser pola penghargaan dari sekadar memuji volume output menjadi menghargai ketajaman deteksi mutu.</p>
  <h4>Poin bahasan</h4>
  <p>Penghargaan operator yang menghentikan lini sebelum cacat menyebar; berbagi kisah sukses temuan dini di apel pagi; menjaga transparansi papan tren menuju &lt; 0,5% cacat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Psychological safety in quality</em>: iklim kerja yang aman bagi siapa pun untuk menyuarakan penyimpangan proses secara jujur lebih awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah budaya mingguan: pilih minimal 1 kejadian deteksi dini setiap minggu → tampilkan foto &amp; perhitungan kerugian yang berhasil dicegah di papan informasi → ucapkan terima kasih langsung oleh manajer di depan tim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator yang segera menghentikan mesin saat mendengar suara ketukan ganjil (yang ternyata baut pengunci kendor) diberi penghargaan 'Penyelamat Mutu Bulan Ini' karena mencegah kerusakan die Rp50.000.000. Latihan: sebutkan 1 kalimat yang sebaiknya dikatakan supervisor saat operator menghentikan lini akibat kecurigaan cacat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema bonus finansial perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek manusia dan budaya sebelum pembakuan sistem di Bab 11. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memuji regu dengan angka output tertinggi walaupun regu tersebut ternyata menghasilkan tingkat scrap tertinggi pula.</p>
  </details>


</details>


<details>
<summary><h2>Bab 11: Fase Control: Membakukan Hasil di Control Plan dan SPC</h2></summary>

<p><strong>Catatan:</strong> Bab ini memastikan pencapaian penurunan cacat dari 8% ke hampir nol tidak kembali memburuk tiga bulan setelah proyek berakhir.</p>

  <details>
  <summary><h3>A. Memperbarui PFMEA dan Control Plan Menjadi Versi Permanen</h3></summary>
  <p><strong>Catatan:</strong> Mengubah seluruh penemuan proyek menjadi dokumen kerja wajib yang terpantau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan setiap tindakan korektif (baja, radius, roller oli, stroke maintenance, poka-yoke) ke dalam baris <em>Control Plan</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Pembaruan nomor revisi PFD, PFMEA (menurunkan nilai risiko), dan <em>Control Plan</em>; pembaruan instruksi kerja operator; sosialisasi resmi ke ketiga shift.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Standardization (SDCA)</em>: fase mengunci metode baru terbaik agar menjadi rutinitas harian yang seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist sinkronisasi: periksa bahwa (1) radius $3{,}5\,\text{mm}$ tercantum di gambar &amp; PFMEA; (2) cek HRB/MTC masuk ke IQC <em>Control Plan</em>; (3) jadwal servis 25k/100k stroke tertulis di <em>Control Plan</em>; (4) uji <em>red rabbit</em> harian tertulis jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Control Plan Rev.3 diterbitkan dengan menambahkan frekuensi verifikasi roller oli per 2 jam dan cek <em>red rabbit</em> tiap awal shift, menggantikan versi lama yang hanya mengukur dimensi sekali sehari. Latihan: sebutkan 2 baris PFMEA yang skor <em>Occurrence</em>-nya turun pasca-proyek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang format lengkap Control Plan AIAG 2024 (dibahas di Buku 60).</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci hasil DOE Bab 8 dan <em>poka-yoke</em> Bab 9. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan dokumen Control Plan di rak tetap menggunakan revisi lama meski di lantai pabrik sudah berubah cara kerja.</p>
  </details>


  <details>
  <summary><h3>B. Evaluasi Kapabilitas Akhir ($C_{pk}$) vs Baseline Awal ($P_{pk}$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara statistik peningkatan daya tahan proses terhadap batas toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan sebaran data sebelum dan sesudah proyek dengan angka yang objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Baseline awal diameter lubang: $\bar{x}=10{,}06$, $s=0{,}04$, $P_{pk}=0{,}75$ (cacat tinggi) → Pasca-perbaikan (center + pilot pin baru): $\bar{x}=10{,}00$, $s=0{,}02$, $C_{pk}=2{,}50$ (proses sangat mampu!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Before-after capability comparison</em>: bukti kuantitatif bahwa variasi menyusut dan posisi rata-rata tepat di tengah toleransi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang: $C_{pk} = \min\left(\frac{10{,}15 - 10{,}00}{3\times 0{,}02},\; \frac{10{,}00 - 9{,}85}{3\times 0{,}02}\right) = \frac{0{,}15}{0{,}06} = 2{,}50$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik histogram sebelum proyek tampak melebar menyentuh batas USL; histogram sesudah proyek berbentuk lonceng ramping tepat di angka nominal $10{,}00\,\text{mm}$ dengan ruang aman sangat lebar. Latihan: hitung nilai $C_{pk}$ jika $s$ naik sedikit menjadi $0{,}03\,\text{mm}$ pada nilai rata-rata $10{,}00\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Data akhir harus diambil saat proses dalam keadaan stabil (terkendali statistik).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti utama penutupan laporan D6–D8 ke pelanggan. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya 10 sampel pilihan terbaik saat menghitung $C_{pk}$ akhir agar terlihat sangat tinggi di atas kertas.</p>
  </details>


  <details>
  <summary><h3>C. Pemantauan Tren 90 Hari (Sustainment Period)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan angka cacat di bawah 1% bertahan melampaui euforia akhir proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau grafik tren mingguan dan menentukan kapan proyek benar-benar siap diserahterimakan.</p>
  <h4>Poin bahasan</h4>
  <p>Rekam tren 12 minggu berturut-turut (Target &lt; 0,8%, aktual stabil di 0,4%–0,6% lalu menuju 0,2%); tidak ada lonjakan besar; verifikasi kepatuhan <em>stroke maintenance</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sustainment period</em>: masa pemantauan wajib (lazimnya 60–90 hari) setelah solusi permanen aktif guna membuktikan tidak ada kemunduran kinerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria lepas proyek: apabila selama 12 minggu penuh tingkat cacat tetap &lt; 0,8%, tidak ada komplain baru dari Tier 1, dan seluruh audit lapis (<em>layered process audit</em>) lulus &gt; 95%, proyek resmi diserahkan ke operasi rutin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minggu ke-1 hingga ke-12 pasca-implementasi menunjukkan rata-rata cacat <strong>0,42%</strong> (4.200 PPM — turun dari 80.000 PPM awal!), tanpa satu pun pengiriman ditolak oleh Tier 1. Latihan: apa tindakan yang tepat jika di minggu ke-6 cacat tiba-tiba naik ke 1,9%?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas statistik run-test jangka panjang bertahun-tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penutupan proyek dan audit internal Bab 12. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membubarkan tim proyek pada hari uji konfirmasi pertama sehingga saat masalah kecil muncul bulan depan tidak ada yang mengawal.</p>
  </details>


  <details>
  <summary><h3>D. Layered Process Audit (LPA) untuk Mencegah Kemunduran Kebiasaan</h3></summary>
  <p><strong>Catatan:</strong> Mengawasi konsistensi disiplin kerja secara ringan namun rutin oleh berbagai level pimpinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 5 pertanyaan cek cepat LPA mingguan bagi supervisor dan manajer produksi.</p>
  <h4>Poin bahasan</h4>
  <p>Pertanyaan ya/tidak spesifik (1. Apakah <em>red rabbit</em> dicek pagi ini? 2. Apakah label MTC coil cocok? 3. Apakah jumlah <em>stroke</em> die belum melewati batas servis? 4. Apakah <em>boundary sample</em> terpasang bersih? 5. Apakah kotak merah terkunci rapi?).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Layered Process Audit (LPA)</em>: audit singkat 5–10 menit yang dilakukan berulang oleh lapisan manajemen berbeda untuk memastikan standar proses tidak luntur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadwal ringkas: Supervisor mengecek harian (5 menit); Kepala Produksi mingguan (10 menit); Manajer Pabrik bulanan (15 menit). Setiap jawaban 'Tidak' wajib diperbaiki langsung hari itu juga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit LPA mingguan memergoki selang oli roller sedikit tertekuk sehingga distribusi oli tidak merata; teknisi langsung meluruskannya sebelum cacat retak kembali muncul. Latihan: tulis 2 pertanyaan LPA khusus untuk meja perakitan braket.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit sistem mutu tahunan ISO 9001.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol lantai kerja dengan penutupan 8D di Bab 12. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi daftar periksa LPA dari balik meja kantor tanpa benar-benar turun memeriksa mesin di lapangan.</p>
  </details>


  <details>
  <summary><h3>E. Menyusun Laporan Penutupan 8D Lengkap untuk Tier 1</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh perjalanan kasus dari krisis 8% menuju kontrol stabil hampir nol dalam satu dokumen profesional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan bukti seluruh disiplin D1 hingga D8 sebelum diajukan ke pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>D1 Tim; D2 Masalah; D3 Containment &amp; clean point; D4 Bukti uji lab &amp; audit Tier 2; D5 Pilihan DOE &amp; poka-yoke; D6 Bukti <em>confirmation run</em> &amp; tren 90 hari; D7 Revisi Control Plan &amp; replikasi; D8 Penghargaan tim.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Closure package</em>: bundel bukti lengkap yang menutup tiket SCAR pelanggan secara definitif dan memulihkan skor mutu pemasok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan akhir: pastikan setiap klaim angka memiliki lampiran bukti (grafik Pareto, hasil lab HRB, matriks DOE, foto <em>poka-yoke</em>, dan grafik tren 12 minggu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah menerima paket penutupan 8D lengkap, Tier 1 resmi mencabut status <em>Controlled Shipping</em> dan memulihkan pemasok kembali ke status Normal pada scorecard triwulan berikutnya. Latihan: sebutkan 3 lampiran wajib pada bagian D6–D7 laporan penutupan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi kontrak bisnis baru secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus inti kasus teknis sebelum membahas kalkulasi finansial di Bab 12. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim formulir 8D berisi teks panjang tanpa satu pun lampiran grafik bukti atau foto sebelum-sesudah.</p>
  </details>


</details>


<details>
<summary><h2>Bab 12: Perhitungan Penghematan Numerik dan ROI Proyek</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah dampak finansial nyata proyek penurunan cacat agar bahasa teknik dapat dipahami langsung oleh direksi dan bagian keuangan.</p>

  <details>
  <summary><h3>A. Rekapitulasi Penghematan Scrap dan Pengerjaan Ulang Bulanan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghematan biaya langsung berdasarkan data produksi sebelum vs sesudah proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel selisih kerugian COPQ bulanan dan tahunan secara jujur dan dapat diverifikasi bagian keuangan.</p>
  <h4>Poin bahasan</h4>
  <p>Baseline 8,0% (8.000 unit × Rp15.000 = Rp120.000.000 scrap) vs Akhir 0,42% (420 unit × Rp15.000 = Rp6.300.000 scrap) → penghematan scrap <strong>Rp113.700.000/bulan</strong>; penghematan sortir lembur &amp; retur (Rp30.000.000 → Rp2.000.000 = Rp28.000.000/bulan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Hard savings</em>: penghematan kas nyata yang langsung terlihat di laporan laba rugi pabrik akibat turunnya pembelian bahan baku limbah, lembur, dan denda retur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus total penghematan bulanan: $\Delta \text{COPQ} = \text{COPQ}_{\text{awal}} - \text{COPQ}_{\text{akhir}}$. Total = Rp150.000.000 − Rp8.300.000 = <strong>Rp141.700.000/bulan</strong> (~<strong>Rp1,70 miliar/tahun</strong>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selain penghematan langsung Rp141,7 juta/bulan, pabrik tidak lagi harus menyewa truk ekspedisi darurat untuk mengganti kekurangan kirim ke Tier 1. Latihan: hitung ulang penghematan tahunan jika biaya scrap rata-rata per unit ternyata Rp12.500 (bukan Rp15.000).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka diverifikasi sebagai simulasi keuangan edukatif; dalam praktik wajib divalidasi departemen Finance.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan baseline Bab 1 dengan perhitungan pengembalian modal di Subbab B. Sumber: [S1] ASQ Cost of Quality; [S2] Axion (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan estimasi kasar 'peningkatan citra merek' sebagai penghematan kas pasti di dalam laporan ROI.</p>
  </details>


  <details>
  <summary><h3>B. Menghitung Biaya Investasi (COI) dan Masa Balik Modal (Payback Period)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan besar biaya perbaikan terhadap manfaat finansial tahunan yang diraih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Cost of Investment (COI)</em>, <em>Payback Period</em>, dan rasio <em>ROI</em> tahun pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Rincian investasi: modifikasi radius die Rp28.000.000; sistem roller oli otomatis Rp22.000.000; penghitung stroke &amp; sensor poka-yoke Rp18.000.000; uji lab eksternal &amp; audit Tier 2 Rp12.000.000; pelapisan chute &amp; partisi Rp10.000.000; total COI = <strong>Rp90.000.000</strong>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Payback Period</em>: lamanya waktu yang diperlukan agar total penghematan kumulatif menutup seluruh biaya investasi perbaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus: $\text{Payback} = \frac{\text{COI}}{\Delta \text{COPQ}_{\text{bulanan}}} = \frac{\text{Rp90.000.000}}{\text{Rp141.700.000/bulan}} \approx 0{,}64\,\text{bulan}$ (~19 hari kerja!). $\text{ROI}_{\text{tahun 1}} = \frac{1.700.400.000 - 90.000.000}{90.000.000} \times 100\% \approx 1.789\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan bila dihitung secara sangat konservatif (misal hanya mengambil 50% penghematan), masa balik modal tetap di bawah 6 minggu! Latihan: hitung <em>payback period</em> jika modifikasi cetakan membutuhkan investasi Rp200.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan nilai waktu uang (NPV/IRR) untuk investasi jangka panjang multi-tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan kelayakan bisnis proyek perbaikan mutu di hadapan direksi. Sumber: [S2] Axion (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya uji laboratorium eksternal dan perjalanan audit Tier 2 saat menjumlahkan total biaya investasi proyek.</p>
  </details>


  <details>
  <summary><h3>C. Manfaat Tak Terhitung Langsung (Soft Savings &amp; Kapasitas Bebas)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan manfaat tambahan operasional tanpa mencampurnya ke angka penghematan kas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kapasitas mesin dan jam kerja staf yang terbebaskan setelah cacat turun.</p>
  <h4>Poin bahasan</h4>
  <p>Kapasitas Press-03 bebas (7.580 unit/bulan tidak perlu dicetak ulang); pengurangan stres supervisor dan lembur akhir pekan; pemulihan skor kepercayaan pelanggan Tier 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Soft savings</em>: manfaat strategis dan kapasitas operasional tambahan yang baru berubah menjadi kas jika dimanfaatkan untuk menerima pesanan baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pelaporan ganda: sajikan selalu angka <em>Hard Savings</em> (Rp1,70 miliar/tahun) dan daftar <em>Soft Savings</em> dalam dua kotak terpisah agar laporan tetap kredibel saat ditinjau Finance.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terbebasnya 7.580 pukulan/bulan setara ~3,2 jam waktu mesin Press-03 per bulan ditambah penghematan ~120 jam kerja lembur sortir yang dapat dialihkan ke proyek produk baru. Latihan: sebutkan 2 contoh <em>soft savings</em> yang relevan untuk proyek stamping.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menggabungkan nilai jam kerja bebas ke dalam penghematan tunai tanpa pengurangan jam kerja aktual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek finansial sebelum memperluas pelajaran ke produk lain. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim penghematan ganda dengan menghitung sekaligus nilai scrap unit dan nilai harga jual penuh unit yang sama.</p>
  </details>


  <details>
  <summary><h3>D. Validasi Finance dan Pelaporan Eksekutif Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil proyek diakui secara resmi oleh manajemen puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun ringkasan eksekutif satu halaman yang jelas, jujur, dan ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur 1 halaman: Masalah awal (8% / Rp150 jt/bln) → Intervensi utama (Tier 2, DOE, Poka-Yoke) → Hasil akhir (0,42% / Rp8,3 jt/bln) → Investasi vs Penghematan → Rekomendasi replikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Executive summary sign-off</em>: pengesahan bersama antara Pimpinan Produksi, Quality Manager, dan Finance Manager atas keberhasilan proyek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penyajian: letakkan grafik sebelum-sesudah (<em>waterfall</em>) di tengah halaman dengan maksimum 3 angka besar yang dicetak tebal agar mudah dipindai direksi dalam 30 detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah laporan satu halaman disahkan Finance, manajemen langsung menyetujui anggaran Rp180.000.000 untuk menerapkan sensor <em>poka-yoke</em> dan roller oli serupa ke lini Press-01 dan Press-02. Latihan: rangkum seluruh pencapaian kasus Buku 61 dalam 3 kalimat padat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelaporan keuangan audit tahunan perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi replikasi sistemik (Yokoten) di Bab 13. Sumber: [S2] Axion (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim presentasi 60 slide penuh angka statistik mentah kepada direktur yang hanya memiliki waktu 5 menit.</p>
  </details>


  <details>
  <summary><h3>E. Replikasi Investasi Efisien: Memilih Proyek Berikutnya</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan keberhasilan Braket S-24 sebagai mesin perbaikan berkelanjutan di pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih lini atau komponen kedua dengan potensi COPQ terbesar berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemeringkatan COPQ lintas semua lini stamping dan perakitan; prioritas lini bervolume besar dengan cacat berulang serupa (retak, <em>burr</em>, salah grade).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Project funnel</em>: daftar terurut kandidat proyek perbaikan berikutnya berdasarkan estimasi penghematan rupiah dan kemudahan pelaksanaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemilihan: rekap 5 part dengan scrap terbesar tahunan → periksa apakah memiliki pola masalah mirip Braket S-24 → mulai proyek gelombang 2 menggunakan templat yang sudah terbukti berhasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen Braket S-29 di Press-01 memiliki pola retak 4,5% (Rp65 jt/bln) dan menggunakan pemasok baja yang sama → langsung menjadi proyek replikasi nomor 1 dengan waktu penyelesaian dipangkas dari 24 minggu menjadi hanya 8 minggu! Latihan: sebutkan 3 alasan proyek kedua biasanya berjalan jauh lebih cepat dari proyek pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan anggaran strategis 5 tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke bahasan <em>Horizontal Deployment</em> di Bab 13. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih proyek perbaikan kedua hanya karena keluhan kecil yang baru terjadi kemarin tanpa mengecek daftar COPQ terbesar.</p>
  </details>


</details>


<details>
<summary><h2>Bab 13: Replikasi Sistemik (Yokoten) ke Seluruh Lini &amp; Pemasok</h2></summary>

<p><strong>Catatan:</strong> Bab ini mencegah masalah serupa muncul di tempat lain dengan menyalin solusi berhasil secara terstruktur.</p>

  <details>
  <summary><h3>A. Matriks Replikasi Solusi Lintas Lini Stamping</h3></summary>
  <p><strong>Catatan:</strong> Memetakan solusi mana yang langsung berlaku untuk mesin tekan lain di pabrik yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel <em>yokoten</em> untuk memeriksa penerapan 5 solusi utama di seluruh lini stamping.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom lini (Press-01 s.d. Press-05) vs Baris solusi (verifikasi MTC/HRB, kode warna coil, penghitung <em>stroke</em> die, roller oli otomatis, <em>red rabbit test</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Yokoten (horizontal deployment)</em>: penyebaran terencana pelajaran dan perbaikan yang berhasil dari satu titik kerja ke seluruh proses serupa lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri status kotak: <code>DONE</code> (terpasang &amp; terverifikasi), <code>IN PROGRESS</code> (dikerjakan + tenggat), atau <code>N/A</code> (tidak relevan + alasan teknis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemetaan menemukan 2 dari 4 mesin press lain belum memiliki penghitung <em>stroke</em> otomatis sehingga langsung masuk daftar pemasangan prioritas bulan berikutnya. Latihan: susun satu contoh baris matriks <em>yokoten</em> untuk pelapisan jalur luncur karet.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyek lintas negara antar-pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil Braket S-24 ke standar pabrik menyeluruh. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbaikan selesai begitu satu mesin Press-03 membaik padahal mesin sebelahnya masih memakai metode lama yang rawan retak.</p>
  </details>


  <details>
  <summary><h3>B. Memperbarui Standar Desain Cetakan (Die Design Guideline)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kesalahan radius tekuk kecil tidak terulang saat memesan cetakan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan temuan DOE ke dalam pedoman desain cetakan dan daftar periksa DFM.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan minimum rasio radius tekuk terhadap ketebalan pelat ($R/t \ge 1{,}5$ untuk SPHC pada kondisi kasus ini); standar pencantuman arah serat baja di gambar kerja; kewajiban akses cepat penggantian <em>pilot pin</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Design standard update</em>: pembakuan batas aman teknis ke dalam pedoman rekayasa agar mencegah terulangnya kesalahan sejak tahap gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penguncian: terbitkan revisi pedoman desain die internal → wajibkan vendor pembuat cetakan menandatangani checklist DFM tersebut sebelum tahap permesinan baja dimulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan memasukkan standar minimum radius dan orientasi arah serat ke lembar DFM baru, seluruh 3 cetakan model baru tahun berikutnya lulus uji coba pertama tanpa masalah retak. Latihan: sebutkan 2 pelajaran dari kasus Buku 61 yang wajib masuk ke pedoman desain cetakan baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas rasio $R/t$ spesifik wajib selalu disesuaikan terhadap grade material dan standar pemasok baja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fase akhir perbaikan ke APQP produk baru (Buku 60). Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan umpan balik ke tim Engineering sehingga cetakan model baru tetap dirancang memakai radius terlalu tajam.</p>
  </details>


  <details>
  <summary><h3>C. Menerapkan Pelajaran Audit Tier 2 ke Seluruh Pemasok Bahan Baku</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan kode warna dan kesesuaian MTC asli ke seluruh pemasok logam lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun surat edaran standar penerimaan bahan baku baru bagi seluruh pemasok serupa.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat label nomor heat induk tidak boleh terputus; larangan memakai salinan MTC bulan lalu; verifikasi kekerasan HRB di setiap pengiriman; evaluasi berkala pemasok berisiko tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Supply chain rollout</em>: penyamaan standar pencegahan cacat ke seluruh vendor sejenis agar risiko tidak berpindah ke komponen lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cepat: identifikasi seluruh pemasok gulungan baja, aluminium, atau tembaga → kirim edaran standar pelabelan dan MTC → beri waktu transisi 30 hari → periksa kepatuhan pada audit atau kunjungan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: audit ringan pada pemasok aluminium menemukan praktik pencampuran sisa gulungan yang sama persis dengan Pemasok B; segera ditertibkan sebelum sempat menimbulkan cacat di lini produksi. Latihan: sebutkan 3 persyaratan minimum dalam surat edaran standar material ke pemasok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi harga kontrak pemasok lain.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan studi kasus dengan tata kelola rantai pasok Buku 60. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membenahi satu pemasok yang pernah bermasalah besar sementara pemasok serupa lainnya dibiarkan tanpa pemeriksaan.</p>
  </details>


  <details>
  <summary><h3>D. Membangun Pustaka Lessons Learned yang Mudah Dicari</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pengetahuan tim hilang ketika insinyur utama berpindah tugas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum kasus dalam format satu lembar <em>A3 Lessons Learned</em> yang mudah dibaca ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Format ringkas: Masalah → Akar Masalah → Bukti Data → Solusi Permanen → Pemicu Penggunaan Ulang (misal 'buka lembar ini setiap meluncurkan produk stamping baru').</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Institutional memory</em>: penyimpanan terorganisir atas pembelajaran proyek agar organisasi tidak mengulang kesalahan yang sudah pernah dibayar mahal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan dan tag berdasarkan proses (<code>#stamping</code>, <code>#retak_tekuk</code>, <code>#grade_mixup</code>, <code>#DOE_2^3</code>) di folder bersama dan wajibkan tinjauan lembar terkait saat rapat pembukaan APQP baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: insinyur baru yang bergabung setahun kemudian langsung menghindari risiko salah grade dengan membuka arsip kasus <code>LL-2026-04</code> saat menyiapkan proyek braket baru. Latihan: sebutkan 4 kata kunci pencarian yang cocok untuk menyimpan arsip studi kasus ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi sistem manajemen pengetahuan korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek keberlanjutan organisasi sebelum membahas hambatan nyata di lapangan pada Bab 14 dan peran profesi di Bab 15. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan ratusan file mentah proyek di komputer pribadi satu orang sehingga hilang total saat karyawan tersebut mengundurkan diri.</p>
  </details>


  <details>
  <summary><h3>E. Mengukur Keberhasilan Yokoten Pasca-6 Bulan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan salinan perbaikan benar-benar diterapkan, bukan sekadar didaftar di spreadsheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan verifikasi silang lapangan atas daftar replikasi lintas lini.</p>
  <h4>Poin bahasan</h4>
  <p>Uji sampling lapangan 3 pertanyaan; perbandingan tren tingkat cacat keseluruhan pabrik stamping sebelum vs 6 bulan sesudah replikasi; pengakuan tim lini yang patuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Yokoten effectiveness check</em>: verifikasi fisik bahwa penyebaran solusi benar-benar terpasang dan menghasilkan penurunan cacat di lokasi target baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target: 100% baris kritis terverifikasi dengan foto bukti lapangan dan penurunan minimal 50% pada cacat serupa di lini penerima replikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 6 bulan pasca-replikasi, tingkat cacat rata-rata seluruh 5 lini stamping pabrik turun dari 4,1% menjadi 0,9%, menghemat tambahan Rp1,2 miliar per tahun di luar proyek awal. Latihan: sebutkan 2 bukti fisik yang menunjukkan bahwa replikasi <em>red rabbit</em> benar-benar dijalankan di Press-02.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit keuangan eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab replikasi sebelum membahas pelajaran penting di Bab 14–15. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai status replikasi 'SELESAI' hanya karena email instruksi sudah dikirim ke kepala lini lain.</p>
  </details>


</details>


<details>
<summary><h2>Bab 14: Hambatan Nyata di Lapangan dan Cara Mengatasinya</h2></summary>

<p><strong>Catatan:</strong> Bab ini jujur membedah kesalahan dan gesekan yang sering terjadi selama proyek penurunan cacat di pabrik nyata beserta solusinya.</p>

  <details>
  <summary><h3>A. Resistensi Operator dan Teknisi Die Senior</h3></summary>
  <p><strong>Catatan:</strong> Menangani sikap skeptis 'dari dulu juga begini tidak apa-apa'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun keterlibatan aktif teknisi senior agar menjadi sekutu, bukan penghambat perubahan.</p>
  <h4>Poin bahasan</h4>
  <p>Akar resistensi (takut disalahkan, merasa pengalaman diabaikan, beban pencatatan bertambah); teknik pelibatan sejak diskusi Fishbone; menghargai intuisi teknis lalu mengujinya bersama lewat data.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Change resistance</em>: penolakan manusiawi terhadap metode baru ketika manfaat pribadinya belum dirasakan atau perubahan terasa dipaksakan dari atas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan 3 langkah: (1) minta pendapat mereka lebih dulu di depan mesin; (2) jadikan mereka penentu uji coba <em>pilot</em>; (3) tunjukkan bagaimana solusi baru justru mengurangi lembur dan pekerjaan perbaikan ulang mereka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teknisi die senior yang awalnya menolak radius $3{,}5\,\text{mm}$ justru menjadi pendukung utama setelah diajak melihat sendiri hasil uji konfirmasi tanpa satu pun retak sehingga ia tidak lagi dipanggil lembur tiap akhir pekan. Latihan: sebutkan 1 kalimat kolaboratif saat menghadapi teknisi yang menolak ide eksperimen DOE.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen perubahan organisasi skala merger perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan aspek kepemimpinan praktis dari Bab 10. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan perubahan prosedur secara sepihak lewat memo resmi tanpa mengajak bicara pelaku langsung di lantai kerja.</p>
  </details>


  <details>
  <summary><h3>B. Godaaan Memotong Jalan Saat Jadwal Produksi Padat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga integritas proyek ketika target pengiriman menekan tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menimbang keputusan saat produksi meminta menunda penggantian pin atau melewatkan uji DOE.</p>
  <h4>Poin bahasan</h4>
  <p>Mengukur risiko biaya henti darurat &amp; keluhan pelanggan vs waktu henti terencana 30 menit untuk ganti pin; strategi menggunakan jadwal pergantian shift atau jeda makan siang untuk eksperimen singkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Trade-off discipline</em>: keberanian mempertahankan kualitas eksekusi berbasis data di tengah tekanan output harian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bahasa biaya: 'Menunda perbaikan 30 menit hari ini menyelamatkan output 100 unit, tetapi berisiko memicu scrap 1.500 unit senilai Rp22.500.000 jika pin patah di tengah jalan.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim sepakat menjalankan 16 run eksperimen DOE selama jeda pergantian cetakan akhir pekan selama 3 jam sehingga target pengiriman harian pabrik tetap tercapai 100%. Latihan: buat argumen berbasis biaya untuk mempertahankan verifikasi <em>first-piece</em> 10 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hukum ketenagakerjaan kerja lembur.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi disiplin eksekusi Bab 7–9. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tim melompati langkah validasi alat ukur dan uji konfirmasi demi mengejar tenggat presentasi laporan ke bos.</p>
  </details>


  <details>
  <summary><h3>C. Ketegangan Antar-Departemen (Produksi vs QC vs Purchasing)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan budaya saling lempar tanggung jawab antara pemakai mesin, pemeriksa, dan pembeli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfasilitasi kerja sama berbasis satu tujuan angka bersama (COPQ &amp; kepuasan pelanggan).</p>
  <h4>Poin bahasan</h4>
  <p>Konflik klasik: Purchasing membela harga murah pemasok B, Produksi menyalahkan QC terlalu ketat, QC menyalahkan Produksi tidak rapi; penyelesaian lewat data objektif bersama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cross-functional alignment</em>: penyatuan metrik keberhasilan agar seluruh departemen untung saat cacat turun dan rugi saat cacat naik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rapat netral: fokus pada 'apa yang dikatakan data dan fakta', bukan 'siapa yang salah'. Wajibkan ketiga pihak meninjau sampel cacat dan hasil uji lab yang sama di meja kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika Purchasing melihat langsung angka kerugian Rp150 juta/bulan jauh melampaui selisih harga Rp200/unit antara Pemasok B dan A, mereka segera mendukung audit ketat dan penertiban Pemasok B. Latihan: sebutkan 1 insentif bersama yang menyatukan Produksi, QC, dan Purchasing.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur bonus eksekutif lintas divisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sinergi antar-fungsi dengan tata kelola Buku 60. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengadakan rapat penyelidikan cacat secara terpisah dengan tiap departemen sehingga melahirkan cerita yang saling bertentangan.</p>
  </details>


  <details>
  <summary><h3>D. Jebakan Data: Sampel Terlalu Sedikit atau Masalah Terlalu Luas</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesimpulan palsu akibat kesalahan rancangan pengumpulan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali 3 jebakan data paling sering ditemui dalam proyek peningkatan mutu pemula.</p>
  <h4>Poin bahasan</h4>
  <p>Jebakan 1 (mencoba memperbaiki semua cacat pabrik sekaligus); Jebakan 2 (mengubah level faktor DOE hanya berdasarkan tebakan); Jebakan 3 (menganggap 1 hari bebas cacat berarti masalah sudah hilang).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Scope creep</em>: perluasan cakupan proyek tak terkendali yang menguras tenaga tim hingga proyek gagal selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rem: pertahankan fokus tajam pada satu produk dan dua modus cacat teratas (Pareto 83%) sampai tercapai tren stabil 90 hari; simpan ide perbaikan lain ke daftar tunggu gelombang berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat proyek Braket S-24 baru berjalan 3 minggu, ada usulan menggabungkan 4 jenis komponen lain ke dalam ruang lingkup; Quality Engineer menolaknya secara sopan dan memasukkannya ke daftar proyek gelombang 2. Latihan: sebutkan bahaya menyimpulkan keberhasilan permanen dari uji coba hanya 50 unit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekeliruan statistik tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketajaman metode dari Bab 1–8. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar kesempurnaan analisis statistik akademis selama berbulan-bulan sementara lini produksi masih membuang ratusan juta rupiah setiap bulan.</p>
  </details>


  <details>
  <summary><h3>E. Merangkum Daftar Kesalahan yang Wajib Dihindari Tim Baru</h3></summary>
  <p><strong>Catatan:</strong> Menjadi panduan pencegahan singkat sebelum pembaca menjalankan proyek sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah proyek mutu di tempat kerjanya sedang jatuh ke dalam jebakan klasik.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan 5 tanda bahaya: tanpa baseline COPQ; tanpa validasi alat ukur; tanpa audit bahan baku masuk; tanpa <em>confirmation run</em>; tanpa <em>Control Plan</em> &amp; LPA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Project health check</em>: uji cepat 5 titik untuk menilai peluang keberhasilan sebuah proyek penurunan cacat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit mandiri cepat: beri centang pada kelima fondasi di atas. Jika ada ≥ 2 kotak kosong, hentikan sementara penulisan solusi dan segera lengkapi fondasi yang bolong terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyek pemula yang melewati uji alat ukur dan audit bahan baku hampir selalu mendapati tingkat cacat memantul kembali ke angka lama dalam waktu kurang dari 2 bulan. Latihan: evaluasi satu proyek perbaikan di lingkungan Anda memakai 5 tanda bahaya ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen proyek perangkat lunak Agile.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan peran profesi di Bab 15. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kegagalan proyek perbaikan selalu disebabkan kurang canggihnya rumus statistik padahal masalah utamanya ada pada disiplin dasar.</p>
  </details>


</details>


<details>
<summary><h2>Bab 15: Pendalaman Peran: Quality Engineer vs Quality Inspector</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjawab tuntas bagaimana membagi jalur kerja, kompetensi, dan kontribusi keduanya agar pabrik bergerak efektif dari sekadar menyortir menjadi mencegah.</p>

  <details>
  <summary><h3>A. Matriks Tugas Harian, Mingguan, dan Bulanan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara konkret aktivitas di meja inspeksi dari aktivitas rekayasa mutu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tanggung jawab operasional Inspector dan tanggung jawab sistemik Quality Engineer.</p>
  <h4>Poin bahasan</h4>
  <p>Inspector: cek unit pertama, inspeksi patroli/sampling, pemisahan OK/NG, verifikasi <em>red rabbit</em>, pengisian data akurat. Quality Engineer: validasi MSA, analisis SPC/Pareto, desain DOE, audit Tier 2, kalkulasi COPQ, fasilitasi 8D &amp; pembaruan Control Plan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Prevention vs Detection roles</em>: pembagian kerja jelas antara penjaga gerbang lini harian (deteksi) dan perancang ketangguhan sistem (pencegahan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji batas peran: jika lebih dari 60% waktu seorang Quality Engineer habis hanya untuk menyortir kotak barang cacat, artinya pabrik kehilangan fungsi rekayasa pencegahan dan masalah akan terus berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selama krisis Braket S-24, Inspector mengeksekusi penyaringan 100% dan mencatat lot coil sementara Quality Engineer memimpin lab uji HRB, kunjungan audit Tier 2, serta analisis eksperimen DOE. Latihan: kelompokkan 6 tugas mutu ke dalam kolom Inspector atau Quality Engineer.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada pabrik berskala kecil, satu orang mungkin merangkap sementara, tetapi alokasi waktunya tetap harus dipisahkan secara sadar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pengantar peran dari Bab 1. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membebankan tanggung jawab menemukan akar masalah DOE dan membuat laporan 8D penuh kepada inspektur harian tanpa pelatihan atau waktu khusus.</p>
  </details>


  <details>
  <summary><h3>B. Kompetensi Inti yang Perlu Dikembangkan di Masing-Masing Peran</h3></summary>
  <p><strong>Catatan:</strong> Memberi peta belajar jelas bagi pembaca yang ingin naik kelas dari Inspector menjadi Quality Engineer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi keterampilan teknis dan nonteknis kunci pada kedua jenjang profesi.</p>
  <h4>Poin bahasan</h4>
  <p>Kompetensi Inspector: ketelitian alat ukur dasar, pembacaan gambar teknik dasar, disiplin SOP &amp; kejujuran data. Kompetensi Quality Engineer: Core Tools (APQP/PPAP/PFMEA/CP/MSA/SPC), dasar DOE, pemecahan masalah 8D, komunikasi lintas fungsi, dan kalkulasi bisnis (COPQ/ROI).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quality career ladder</em>: jalur perkembangan kompetensi dari keahlian verifikasi produk menuju keahlian rekayasa proses dan sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah naik kelas 12 bulan: (1) kuasai alat ukur &amp; MSA; (2) pelajari cara membuat Pareto &amp; bagan kendali SPC di spreadsheet; (3) latih memimpin 1 proyek 8D kecil; (4) pelajari dasar DOE faktorial sederhana dan cara menghitung COPQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang inspektur senior yang aktif mencatat anomali coil dan belajar membuat grafik Pareto di spreadsheet berhasil memimpin proyek perbaikan lokal lalu dipromosikan menjadi Junior Quality Engineer. Latihan: pilih 2 keterampilan teknis yang paling mendesak Anda pelajari 3 bulan ke depan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat sertifikasi resmi ASQ CQE/CQI secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan studi kasus nyata dengan pengembangan karier pembaca. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menjadi Quality Engineer cukup dengan menghafal nomor klausul standar tanpa sanggup membaca data dan memecahkan masalah nyata di mesin.</p>
  </details>


  <details>
  <summary><h3>C. Bagaimana Keduanya Saling Membutuhkan dalam Tim Pemenang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kesuksesan kasus Buku 61 mustahil tercapai tanpa kolaborasi erat keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan ketergantungan timbal balik antara akurasi data lapangan Inspector dan kekuatan analisis Quality Engineer.</p>
  <h4>Poin bahasan</h4>
  <p>Inspector sebagai 'mata dan telinga' paling jujur di depan mesin; Quality Engineer sebagai 'penerjemah data' menjadi keputusan rekayasa; umpan balik cepat dua arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Closed-loop feedback</em>: aliran informasi dua arah ketika laporan kecil dari inspektur langsung dianalisis insinyur dan menghasilkan perbaikan fisik yang mempermudah pekerjaan inspektur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kebiasaan mingguan: setiap Jumat, Quality Engineer meluangkan 15 menit menjelaskan kepada para inspektur mengapa data catatan mereka minggu ini berhasil mencegah masalah besar (membangun rasa memiliki).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: catatan kecil seorang inspektur tentang getaran halus saat mengganti gulungan baja menjadi petunjuk awal bagi insinyur untuk menemukan pin pengarah yang mulai longgar sebelum cacat muncul. Latihan: sebutkan 1 dampak negatif jika Quality Engineer hanya duduk di kantor dan jarang bicara dengan inspektur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem evaluasi KPI HR individu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek manusiawi sebelum memetakan kerangka adopsi proyek mandiri di Bab 16–18. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan staf inspeksi seolah lebih rendah kedudukannya sehingga mereka enggan melaporkan temuan aneh secara jujur.</p>
  </details>


  <details>
  <summary><h3>D. Menghindari Perangkap 'Polisi Mutu'</h3></summary>
  <p><strong>Catatan:</strong> Menggeser posisi departemen mutu dari penghukum kesalahan menjadi mitra pemecah masalah produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan gaya komunikasi yang tegas pada standar namun suportif pada pencarian solusi.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri polisi mutu (datang hanya saat ada salah, menyalahkan orang, menahan barang tanpa solusi); ciri mitra mutu (menjelaskan dampak risiko dengan data, membantu mencari akar masalah, merayakan pencapaian).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quality partnership</em>: sikap profesional yang memisahkan ketegasan pada standar produk dari rasa hormat kepada rekan kerja di produksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan kalimat: hindari 'Kenapa mesin Anda jelek terus?'; gunakan 'Data menunjukkan lubang meleset sejak pukulan ke-90.000 — mari kita periksa bersama kondisi pin agar output shift Anda aman.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika supervisor produksi melihat tim mutu justru membantu mereka mempercepat proses perbaikan mesin daripada menyalahkan, mereka mulai menelepon tim mutu lebih dini saat gejala masih kecil. Latihan: ubah satu kalimat bernada menyalahkan menjadi kalimat kolaboratif berbasis data.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketegasan standar keselamatan tetap mutlak tidak boleh ditawar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga harmoni lintas departemen pasca-krisis. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ketegasan palsu dengan marah-marah di lantai kerja yang justru mendorong operator menyembunyikan produk cacat.</p>
  </details>


  <details>
  <summary><h3>E. Ringkasan Nilai Tambah Profesi Mutu bagi Bisnis</h3></summary>
  <p><strong>Catatan:</strong> Menutup bahasan profesi dengan menegaskan dampak nyata fungsi mutu pada keberlangsungan pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengartikulasikan bagaimana pencegahan cacat melindungi keuntungan, lapangan kerja, dan reputasi pelanggan.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran citra QC dari <em>cost center</em> (beban biaya sortir) menjadi <em>profit protector &amp; enabler</em> (penghemat Rp1,70 miliar/tahun dan penjaga kontrak OEM).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Value-adding quality</em>: fungsi mutu yang terbukti secara numerik menurunkan kerugian dan memperluas daya saing manufaktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran keberhasilan akhir: bukan berapa banyak barang cacat yang berhasil ditolak di pintu akhir, melainkan seberapa sedikit barang cacat yang diproduksi sejak awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah proyek Braket S-24 menurunkan COPQ Rp1,70 miliar/tahun, departemen mutu mendapatkan kepercayaan penuh manajemen untuk memimpin proyek perbaikan lintas lini berikutnya. Latihan: tulis 2 bukti yang membedakan departemen mutu sebagai beban biaya vs pelindung keuntungan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen finansial tingkat direksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghantar langsung ke panduan praktik proyek mandiri di Bab 16–18. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur prestasi departemen mutu dari jumlah lembar NCR yang berhasil diterbitkan alih-alih penurunan kerugian COPQ.</p>
  </details>


</details>


<details>
<summary><h2>Bab 16: Panduan Menjalankan Studi Kasus Serupa di Pabrik Anda (Langkah 1–6)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum alur kerja terpadu Buku 61 menjadi cetakan biru praktis yang dapat langsung diadaptasi untuk berbagai proses manufaktur lain.</p>

  <details>
  <summary><h3>A. Tahap Persiapan: Memilih Masalah yang Tepat dan Menghitung COPQ</h3></summary>
  <p><strong>Catatan:</strong> Memastikan proyek pertama Anda memiliki dampak jelas dan dukungan sponsor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring satu kandidat masalah prioritas di tempat kerjanya menggunakan matriks dampak rupiah dan kejelasan data.</p>
  <h4>Poin bahasan</h4>
  <p>Kumpulkan data scrap/rework 3–6 bulan; hitung COPQ kasar; tulis piagam proyek 1 halaman dengan target terukur dan tenggat 90–180 hari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Quick-start scoping</em>: pembatasan awal agar proyek pertama dapat diselesaikan tuntas tanpa kehabisan tenaga di tengah jalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas proyek pertama: pilih <strong>1 lini atau 1 produk</strong> yang memiliki data cacat tinggi, volume stabil, dan berisiko tinggi pada pelanggan — jangan langsung mencoba membenahi seluruh pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pabrik injeksi plastik, pilih 1 cetakan rumah lampu dengan tingkat cacat penyusutan 6% (bukan sekaligus 40 jenis cetakan). Latihan: tulis satu kalimat pernyataan masalah untuk kandidat proyek di lingkungan kerja Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas seleksi proyek Six Sigma korporat skala global.</p>
  <h4>Keterkaitan</h4>
  <p>Mengadaptasi Bab 1–2 untuk konteks pembaca. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih masalah terlalu abstrak seperti 'meningkatkan disiplin mutu pabrik secara umum' yang tidak bisa diukur berhasil atau gagalnya.</p>
  </details>


  <details>
  <summary><h3>B. Tahap Pengamanan &amp; Validasi: Containment, MSA, dan Pareto</h3></summary>
  <p><strong>Catatan:</strong> Mengunci perlindungan pelanggan dan menjamin kejujuran data sebelum melangkah lebih jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan kerja 30 hari pertama yang menjaga pelanggan sekaligus menghasilkan data bersih.</p>
  <h4>Poin bahasan</h4>
  <p>Aktifkan containment sementara; samakan batas cacat dengan <em>boundary sample</em>; jalankan uji cepat MSA (%GRR &lt; 10%); susun Pareto dan stratifikasi awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Trustworthy data base</em>: kepastian bahwa seluruh keputusan analisis berikutnya berpijak pada bukti lapangan yang akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist gerbang 30 hari: pelanggan terlindungi dari barang cacat, alat ukur telah lolos validasi, dan 1–2 modus cacat penyumbang ~80% kerugian telah teridentifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lini pengelasan, sebelum menguji arus dan tegangan, pastikan alat uji tarik dan kaliper pengukur dimensi las bebas bias antar-operator. Latihan: sebutkan 3 data stratifikasi yang penting untuk lini pengisian botol minuman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang prosedur statistik ANOVA lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mengadaptasi Bab 2–3 ke bidang produksi lain. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah <em>containment</em> saat pelanggan masih menerima produk cacat karena terlalu asyik menganalisis grafik di ruang rapat.</p>
  </details>


  <details>
  <summary><h3>C. Tahap Diagnosis: SPC, Audit Pemasok, dan Analisis Akar Masalah</h3></summary>
  <p><strong>Catatan:</strong> Mencari penyebab khusus eksternal dan internal secara berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan masalah dari bahan baku masuk (pemasok) dan masalah parameter proses mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Plot data ke bagan kendali SPC dengan catatan perubahan (<em>annotated chart</em>); audit proses pemasok bila terindikasi lonjakan akibat bahan; jalankan <em>Is/Is-Not</em> &amp; 3-legged 5-Why.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sequential elimination</em>: metode menyingkirkan sumber variasi terbesar satu per satu (biasanya bahan baku dan alat ukur lebih dulu) sebelum mengoptimalkan mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan berurutan: (1) apakah bahan baku masuk stabil sesuai spek? (2) apakah peralatan/cetakan masih dalam batas pemeliharaan? (3) baru uji parameter operasi mesin dengan DOE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lini pengecatan oven, sebelum mengutak-atik suhu oven, pastikan dulu viskositas cat masuk dan kebersihan permukaan logam dari pemasok benar-benar konsisten. Latihan: jelaskan mengapa mengunci bahan baku lebih dahulu menghemat waktu eksperimen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rincian audit IATF 16949 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengadaptasi Bab 4–6 ke konteks pembaca. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah pengaturan mesin secara coba-coba saat masalah sebenarnya berasal dari bahan baku yang tercampur di gudang.</p>
  </details>


  <details>
  <summary><h3>D. Tahap Optimasi: Eksperimen Terstruktur (DOE) &amp; Confirmation Run</h3></summary>
  <p><strong>Catatan:</strong> Menemukan resep parameter terbaik secara ilmiah tanpa menebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengadaptasi kerangka faktorial $2^3$ ke proses non-stamping seperti injeksi plastik, las, atau pelapisan.</p>
  <h4>Poin bahasan</h4>
  <p>Pilih 2–4 faktor paling potensial; ukur respons kontinu; acak urutan &amp; replikasi; cari interaksi; wajibkan uji konfirmasi skala produksi nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Cross-process DOE transfer</em>: fleksibilitas metode faktorial $2^k$ untuk digunakan hampir di semua proses manufaktur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh padanan faktor: untuk injeksi plastik gunakan (A) suhu cetakan, (B) tekanan tahan, (C) waktu pendinginan dengan respons dimensi penyusutan; untuk pengelasan gunakan (A) arus, (B) kecepatan gerak, (C) aliran gas dengan respons penetrasi las.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan 16 run teracak, teknisi injeksi plastik menemukan interaksi kuat antara suhu cetakan dan tekanan tahan yang memangkas cacat lengkung dari 5% ke 0,3%. Latihan: pilih 3 faktor level rendah/tinggi untuk satu proses yang Anda kenal baik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain eksperimen campuran kimia atau RSM lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengadaptasi Bab 7–8 ke proses lain. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil terbaik dari 1 kali uji cepat sudah cukup tanpa menjalankan uji konfirmasi skala ratusan/ribuan unit.</p>
  </details>


  <details>
  <summary><h3>E. Tahap Penguncian: Poka-Yoke, Control Plan, &amp; LPA</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perbaikan bertahan panjang dan tidak bergantung pada ingatan satu orang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasang tiga pagar pengaman (teknis, dokumen, dan audit rutin) untuk mempertahankan hasil.</p>
  <h4>Poin bahasan</h4>
  <p>Pemasangan alat anti-salah &amp; uji <em>red rabbit</em>; pemutakhiran PFMEA &amp; <em>Control Plan</em>; pemantauan tren 90 hari; pelaksanaan <em>Layered Process Audit</em> mingguan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Triple-lock sustainment</em>: kombinasi pengamanan fisik (poka-yoke), standar tertulis (Control Plan), dan pengecekan berkala (LPA).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan 3 pertanyaan penutup: 'Jika operator terbaik kita pindah kerja besok, apakah proses tetap menghasilkan barang baik? Apakah sensor menghentikan kesalahan? Apakah revisi dokumen sudah cocok dengan lantai pabrik?'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah ketiga pagar terpasang, sebuah pabrik elektronik mempertahankan cacat solder di bawah 0,2% selama lebih dari 2 tahun meski terjadi pergantian operator reguler. Latihan: sebutkan 1 ide <em>poka-yoke</em> untuk mengunci perbaikan pada proyek Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas software QMS otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengadaptasi Bab 9–11 untuk keberlanjutan nyata. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membubarkan proyek segera setelah angka cacat turun satu minggu tanpa mengunci pembaruan dokumen dan audit rutin.</p>
  </details>


  <details>
  <summary><h3>F. Tahap Pembuktian Bisnis &amp; Replikasi (ROI &amp; Yokoten)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah keberhasilan teknis menjadi dukungan investasi manajemen untuk proyek berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan satu halaman berdampak rupiah dan peta replikasi ke lini lain.</p>
  <h4>Poin bahasan</h4>
  <p>Validasi penghematan kas (<em>hard savings</em>) bersama Finance; hitung COI dan <em>payback period</em>; salin pelajaran ke lini serupa (<em>yokoten</em>); dokumentasikan <em>lessons learned</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Continuous improvement flywheel</em>: siklus di mana penghematan satu proyek mendanai dan mempercepat proyek perbaikan berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rencana akhir: jadwalkan tinjauan 10 menit dengan manajemen puncak → peroleh pengesahan angka penghematan → usulkan 1 proyek gelombang 2 berdasar COPQ tertinggi berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu laporan satu halaman yang jujur dan diverifikasi Finance sering jauh lebih efektif membuka anggaran perbaikan dibanding sepuluh presentasi teori mutu. Latihan: hitung proyeksi masa balik modal untuk ide perbaikan kecil di lingkungan kerja Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit keuangan formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup buku studi kasus terintegrasi Buku 61 secara utuh. Sumber: [S1] ASQ Cost of Quality; [S2] Axion (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pencatatan <em>lessons learned</em> sehingga proyek gelombang 2 mengulang seluruh kesalahan awal dari nol.</p>
  </details>


</details>


<details>
<summary><h2>Bab 17: Ringkasan Pelajaran Utama (Lessons Learned) Lintas Kasus</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadatkan seluruh kebijaksanaan praktis dari perjalanan 8% ke hampir nol menjadi prinsip ringkas yang mudah diingat di lantai pabrik.</p>

  <details>
  <summary><h3>A. Jangan Pernah Memisahkan Data dari Fisik di Lantai Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pentingnya Genchi Genbutsu (turun langsung melihat fakta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan kekuatan analisis statistik dengan pengamatan langsung atas barang dan mesin nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Kombinasi 'Go and See' + data valid; contoh bagaimana lonjakan SPC akhirnya terpecahkan lewat pemeriksaan gulungan baja dan warna rak di gudang Tier 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Genchi Genbutsu + Data</em>: disiplin memverifikasi hipotesis angka langsung terhadap kondisi fisik produk, alat cetak, dan perilaku proses.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan seimbang: 50% waktu di depan layar menganalisis tren, 50% waktu di depan mesin dan gudang memegang sampel cacat serta berbicara dengan operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak ada regresi statistik sehebat apa pun yang dapat menebak adanya papan label rak jatuh di gudang Tier 2 tanpa tim turun mengaudit langsung. Latihan: sebutkan 1 temuan kasus Buku 61 yang hanya bisa didapat dengan turun ke lapangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filosofi manajemen Jepang secara akademik panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh temuan Bab 5–6. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Berusaha memecahkan masalah produksi yang rumit hanya lewat rapat jarak jauh dan pembacaan laporan spreadsheet tanpa menyentuh produk fisik.</p>
  </details>


  <details>
  <summary><h3>B. Stabilitas Input Selalu Mengalahkan Kecanggihan Optimasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa eksperimen terbaik pun gagal bila bahan baku dan alat ukur tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprioritaskan urutan perbaikan yang paling hemat tenaga dan waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan logis: Validasi alat ukur (MSA) → Kendali bahan baku (Tier 2/IQC) → Stabilitas mesin (SPC &amp; perawatan preventif) → Optimasi proses (DOE) → Anti-salah (Poka-Yoke).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Foundation-first principle</em>: prinsip membangun kualitas mulai dari keandalan data dan material sebelum mengutak-atik parameter optimal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesiapan: tanyakan sebelum memulai DOE, 'Apakah %GRR sudah di bawah 10%? Apakah semua gulungan bahan baku yang dipakai memiliki nomor heat yang sama?'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: urutan yang tepat dalam kasus Braket S-24 sudah memangkas 60% cacat (8,0% → 3,2%) <strong>bahkan sebelum</strong> satu eksperimen DOE pun dijalankan! Latihan: jelaskan kerugian jika tim terbalik memulai dari DOE di minggu pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori statistika lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat erat peran Buku 60 (pemasok) dengan Buku 61 (studi kasus). Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru memakai metode statistik paling canggih demi terlihat keren padahal masalah dasarnya adalah bahan baku yang belum dikontrol.</p>
  </details>


  <details>
  <summary><h3>C. Kemenangan Sejati Terlihat Saat Proyek Sudah Berakhir</h3></summary>
  <p><strong>Catatan:</strong> Menekankan nilai keberlanjutan (sustainment) dibanding lonjakan perbaikan sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan proyek perbaikan kosmetik dari transformasi sistem kerja yang tahan lama.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya fenomena 'gergaji' (turun saat diawasi lalu naik kembali saat proyek bubar); peran Control Plan hidup, pemeliharaan berbasis stroke, dan LPA.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Sustainment mindset</em>: fokus pada mengubah kebiasaan dan sistem fisik sehingga mustahil bagi cacat lama untuk diam-diam kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolok ukur sejati: periksa angka cacat 6 dan 12 bulan setelah tim proyek resmi bubar. Jika tetap rendah (&lt; 0,5%) tanpa pengawasan khusus, perbaikan telah berhasil sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penghitung <em>stroke</em> otomatis dan <em>red rabbit</em> harian terus melindungi Press-03 bertahun-tahun setelah presentasi penutupan proyek selesai. Latihan: sebutkan 2 mekanisme yang membuat hasil Braket S-24 tidak kembali memburuk ke 8%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas program audit korporat multi-tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pesan utama Bab 11 dan 13. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan pesta penutupan proyek pada hari pertama angka cacat turun tanpa memikirkan siapa yang menjaga standar bulan depan.</p>
  </details>


  <details>
  <summary><h3>D. Komunikasi Berbasis Uang &amp; Data Membuka Pintu Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur mutu berbicara dalam bahasa yang langsung dipahami pimpinan bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengemas temuan teknis menjadi usulan investasi yang rasional dan cepat disetujui.</p>
  <h4>Poin bahasan</h4>
  <p>Ubah 'cacat 8%' menjadi 'kerugian Rp150 juta/bulan'; ubah 'biaya beli roller oli' menjadi 'investasi balik modal 19 hari kerja'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Business-fluent quality</em>: kemampuan menerjemahkan masalah teknis lantai pabrik ke dalam ukuran finansial yang terukur dan terverifikasi Finance.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format usulan 3 baris: (1) Kerugian saat ini (Rp/bln); (2) Biaya solusi (Rp); (3) Estimasi balik modal (minggu/bulan) dan bukti teknis pendukung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengajuan modifikasi die Rp28 juta yang semula ditunda langsung disetujui saat disertai bukti ROI 19 hari kerja dari perhitungan COPQ bersama Finance. Latihan: terjemahkan temuan 'cacat lubang 0,4%' menjadi argumen finansial satu kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan studi kelayakan investasi belanja modal besar.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum kekuatan praktis Bab 12. Sumber: [S1] ASQ Cost of Quality; [S2] Axion (2026).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluhkan 'manajemen tidak peduli mutu' padahal tim mutu sendiri tidak pernah menyajikan angka biaya kerugian akibat cacat tersebut.</p>
  </details>


  <details>
  <summary><h3>E. Penghormatan terhadap Operator adalah Kunci Budaya Zero Defect</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa teknologi terbaik tidak pernah menggantikan kepedulian manusia di depan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hubungan antara sistem tangguh, rasa aman psikologis, dan kecepatan deteksi masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Peran operator sebagai pahlawan pencegah masalah; tombol Andon yang dihargai; serah terima shift yang jujur; transparansi data harian.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>People-centered quality</em>: keyakinan bahwa sistem mutu dirancang untuk mempermudah orang bekerja benar dan mempercepat bantuan saat terjadi hambatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kebiasaan harian pemimpin: turun menyapa operator tanpa membawa sikap menghukum; tanyakan 'ada kesulitan alat atau bahan hari ini?' — dengarkan dan tindak lanjuti dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat operator dihargai atas keberaniannya menghentikan lini karena baut kendor, pabrik memperoleh ribuan 'penjaga mutu' aktif yang siaga setiap detik. Latihan: sebutkan 1 langkah kecil yang dapat Anda terapkan besok pagi untuk membangun kepercayaan operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kepemimpinan umum secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup buku secara inspiratif dan membumi pada Bab 18. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap operator hanya sebagai 'sumber human error' sehingga terus mengganti orang tanpa pernah membenahi sistem kerjanya.</p>
  </details>


</details>


<details>
<summary><h2>Bab 18: Penutup: Peta Jalan Pribadi dan Rujukan Silang Seri</h2></summary>

<p><strong>Catatan:</strong> Bab penutup merangkum seluruh perjalanan Buku 61, menempatkan batas akhir terhadap buku tetangga, dan memberi tantangan aksi praktis pertama.</p>

  <details>
  <summary><h3>A. Ringkasan Transformasi: Dari Krisis 8% Menuju Hampir Nol</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kembali garis besar pencapaian teknis, finansial, dan budaya dalam satu tabel alur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau ulang urutan langkah lengkap beserta dampak angka masing-masing tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 0 (8,0% / Rp150 jt/bln) → Containment D3 (pelanggan aman) → Validasi MSA (%GRR 6,8%) &amp; Pareto (83%) → Audit Tier 2 &amp; kunci baja (<strong>3,2%</strong>) → DOE $2^3$ &amp; Confirm Run (<strong>1,1%</strong>) → Stroke PM &amp; Poka-Yoke (<strong>0,7%</strong>) → Sustainment 90 hari (<strong>0,42% / Rp8,3 jt/bln</strong>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>End-to-end transformation map</em>: potret utuh sinergi antar-metode dari awal krisis hingga stabilisasi permanen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sebagai poster meja: setiap kali menghadapi krisis mutu berat baru di pabrik, periksa tahap mana yang belum dilewati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu komponen braket menyelamatkan Rp1,70 miliar/tahun hanya dalam 24 minggu melalui disiplin dasar yang benar. Latihan: tandai 1 tahap yang menurut Anda paling sering dilewati pabrik di Indonesia.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat data kasus baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat utuh Bab 1 hingga Bab 17. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyalin angka hasil kasus ini mentah-mentah tanpa menjalankan validasi data sendiri di mesin masing-masing.</p>
  </details>


  <details>
  <summary><h3>B. Daftar Periksa Kesiapan Memulai Proyek Pertama Anda</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca meninggalkan buku dengan rencana aksi konkret minggu depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan 5 langkah awal proyek peningkatan mutu mandiri dalam 7 hari kerja.</p>
  <h4>Poin bahasan</h4>
  <p>Hari 1–2: pilih 1 masalah terbesar &amp; hitung COPQ kasar; Hari 3: pastikan containment berjalan; Hari 4–5: validasi batas cacat &amp; alat ukur; Hari 6: tarik data Pareto 1 bulan; Hari 7: ajukan piagam 1 halaman ke sponsor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>First-week action plan</em>: jadwal ringkas anti-menunda untuk mengubah pengetahuan membaca menjadi proyek nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menunggu perangkat lunak statistik mahal — mulailah dengan spreadsheet sederhana, penggaris/mikrometer terkalibrasi, dan keberanian turun langsung ke mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: banyak proyek penurunan cacat terbesar dimulai dari satu lembar kertas Pareto yang digambar tangan di sebelah mesin setelah shift berakhir. Latihan: tentukan tanggal mulai untuk Hari 1 proyek Anda sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengajuan anggaran IT.</p>
  <h4>Keterkaitan</h4>
  <p>Mendorong penerapan langsung ke tempat kerja. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda memulai perbaikan nyata dengan alasan 'menunggu tim lengkap atau menunggu ikut kursus sertifikasi dulu'.</p>
  </details>


  <details>
  <summary><h3>C. Rujukan Silang Seri Pengendalian Mutu dan Rumpun Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan Buku 61 di dalam arsitektur seri Teknik Produksi dan Manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan buku rujukan lanjutan yang tepat tanpa mengulang isi Buku 61.</p>
  <h4>Poin bahasan</h4>
  <p>Rujukan ke <strong>Buku 60</strong> (tata kelola pemasok, SQA, APQP/PPAP, ANSI/ASQ Z1.4); <strong>Buku 59</strong> (audit sertifikasi ISO 9001 &amp; IATF 16949 penuh); <strong>Buku 19</strong> di Rekayasa Terapan dan Keandalan (studi kasus kegagalan mesin/mekanis); <strong>Sistem Produksi dan Penanganan Material (Buku 62+)</strong> untuk penataan aliran pabrik dan pengurangan WIP.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Series boundary</em>: pemetaan jelas agar pembaca melompat mulus ke topik lanjutan lintas rumpun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur baca lanjutan: bila Anda ingin memperbaiki arsitektur aliran produksi (jobbing, batch, aliran kontinu) setelah mutu stabil, lanjutkan langsung ke <strong>Buku 62</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembaca yang membutuhkan prosedur sampling ANSI/ASQ Z1.4 lengkap merujuk ke Buku 60, sedangkan penataan sistem aliran produksi merujuk ke Buku 62. Latihan: sebutkan buku pasangan yang tepat jika Anda sedang menginvestigasi kegagalan poros pompa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ulang isi detail buku-buku tetangga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketegasan batas cakupan seri. Sumber: [S4] NIST Engineering Statistics Handbook.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan buku studi kasus mutu ini sebagai pengganti panduan lengkap teori statistika DOE atau manajemen proyek penuh.</p>
  </details>


  <details>
  <summary><h3>D. Menjaga Etika Kejujuran Data dalam Setiap Studi Kasus Mutu</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa reputasi insinyur mutu bergantung penuh pada kejujuran angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak tekanan memanipulasi grafik, menyembunyikan lot cacat, atau memalsukan hasil uji konfirmasi.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya menyembunyikan scrap (masalah tidak pernah selesai); transparansi melaporkan hasil negatif eksperimen; integritas tanda tangan laporan 8D ke pelanggan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Data integrity ethics</em>: komitmen mutlak untuk melaporkan kondisi proses apa adanya berdasarkan bukti terukur, bukan keinginan atasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip keputusan: 'Angka buruk yang jujur dapat diperbaiki bersama. Angka bagus yang dipalsukan suatu hari pasti meledak di tangan pelanggan.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat <em>confirmation run</em> pertama gagal di tengah jalan karena oli habis, tim melaporkannya jujur dalam laporan proyek lalu menambahkan sensor level oli sebagai perbaikan tambahan. Latihan: sebutkan 1 langkah perlindungan agar operator merasa aman melaporkan data cacat jujur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek pidana penipuan dokumen komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup moral profesi bagi seluruh pembaca. Sumber: [S3] ASQ 8D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus 2 titik paling jelek (<em>outlier</em>) dari grafik SPC tanpa menyelidiki penyebab fisiknya semata agar laporan terlihat mulus.</p>
  </details>


  <details>
  <summary><h3>E. Penutup: Kualitas Adalah Disiplin yang Dapat Dipelajari</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kembali pesan utama buku bahwa hampir nol cacat bukan keberuntungan, melainkan hasil urutan kerja yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membawa pulang satu prinsip kerja praktis dan terukur dari keseluruhan buku.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan akhir: amankan pelanggan, percaya data yang tervalidasi, kunci input pemasok, uji ilmiah lewat DOE, lindungi proses dengan <em>poka-yoke</em>, dan rawat orang-orang di lantai produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Disciplined craftsmanship</em>: perpaduan kerendahan hati ilmiah, ketegasan standar, dan penghormatan pada pekerja nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji akhir pribadi: pilih satu kebiasaan terbaik dari Buku 61 dan jalankan konsisten selama 30 hari ke depan sebelum beralih ke perbaikan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pabrik komponen menengah lokal yang konsisten menerapkan urutan sederhana ini mampu bersaing sejajar dengan pemasok global dalam mutu maupun efisiensi biaya. Latihan: tuliskan 1 komitmen perbaikan pribadi terbesar Anda setelah membaca Buku 61.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada tambahan teknis baru di subbab penutup ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup penuh rumpun Pengendalian Mutu dan Six Sigma. Sumber: [S1] ASQ Cost of Quality.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pabrik kelas dunia terlahir sempurna sejak hari pertama tanpa pernah melewati krisis cacat dan perbaikan bertahap.</p>
  </details>


</details>


<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber primer di bawah ini mendukung konsep COPQ, 8D, dan desain eksperimen faktorial DOE pada Bab 1–18.</p>
<ol>
<li><strong>[S1]</strong> American Society for Quality (ASQ). <em>What is Cost of Quality (COQ)?</em> <a href="https://asq.org/quality-resources/cost-of-quality">https://asq.org/quality-resources/cost-of-quality</a></li>
<li><strong>[S2]</strong> Axion. (2026, 16 Desember). <em>Cost of Poor Quality (COPQ) in Manufacturing: How to Measure and Reduce It</em>. <a href="https://www.axion.com/blog/cost-of-poor-quality-copq-in-manufacturing-how-to-measure-and-reduce-it">https://www.axion.com/blog/cost-of-poor-quality-copq-in-manufacturing-how-to-measure-and-reduce-it</a></li>
<li><strong>[S3]</strong> American Society for Quality (ASQ). <em>What is 8D? Eight Disciplines Problem Solving Process</em>. <a href="https://asq.org/quality-resources/eight-disciplines-8d">https://asq.org/quality-resources/eight-disciplines-8d</a></li>
<li><strong>[S4]</strong> National Institute of Standards and Technology (NIST). <em>Engineering Statistics Handbook — Section 5.3.3.3: Full Factorial Designs</em>. <a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri333.htm">https://www.itl.nist.gov/div898/handbook/pri/section3/pri333.htm</a></li>
</ol>
</details>
