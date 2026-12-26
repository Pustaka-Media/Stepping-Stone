<h1>Biaya Kegagalan: Menghitung Kerugian dan Prioritas</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN<br>
<strong>Cabang:</strong> 05. Rekayasa Terapan dan Keandalan<br>
<strong>Rumpun:</strong> Analisis Kegagalan Mesin dan FMEA<br>
<strong>Buku:</strong> 17</p>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Ekonomi kegagalan: biaya langsung (perbaikan, suku cadang, lembur) dan biaya tidak langsung (downtime, kualitas, reputasi); criticality ranking (potensi x konsekuensi); prioritas tindakan berdasar biaya-manfaat; dasar keputusan antara perbaiki dan ganti; pengantar risk-based prioritization (merujuk rumpun Manajemen Aset dan Rekayasa Pabrik). <strong>TIDAK</strong> membahas akuntansi biaya penuh dan ERP (di luar cakupan seri ini), tidak membahas LCC pembelian aset baru (milik Buku 43 Rekayasa Terapan dan Keandalan), dan tidak membahas analisis keandalan statistik (milik rumpun Teknik Keandalan).</p>

<p><strong>Rujukan Utama:</strong><br>
1. Miller, B. A., Shipley, R. J., Parrington, R. J., &amp; Dennies, D. P. (Eds.). (2021). <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em>. Materials Park, OH: ASM International. ISBN 978-1-62708-295-2.<br>
2. Wulpi, D. J., &amp; Miller, B. A. (Ed.). (2013). <em>Understanding How Components Fail</em> (ed. ke-3). ASM International. ISBN 978-1-62708-014-9.</p>
<details>
<summary><h2>Bab 1: Fondasi Ekonomi Kegagalan Mesin</h2></summary>
<p><strong>Catatan:</strong> Mengapa angka rupiah dan jam henti menentukan arah prioritas pemeliharaan.</p>
  <details>
  <summary><h3>A. Tujuan Menghitung Biaya Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kejadian teknis menjadi bahasa keputusan manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi estimasi kerugian dalam menggalang persetujuan perbaikan.</p>
  <h4>Poin bahasan</h4><p>Biaya langsung vs tersembunyi; gunung es kegagalan; fokus pada dampak bisnis.</p>
  <h4>Definisi &amp; notasi</h4><p>C_total = C_langsung + C_tidak_langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya total sebelum memutuskan seberapa dalam investigasi dilakukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu perbaikan bantalan Rp 3 juta dapat menyembunyikan kerugian downtime Rp 60 juta (rasio 1:20). Latihan: hitung C_total bila C_langsung = Rp 5 juta dan C_tidak_langsung = Rp 45 juta (kunci: Rp 50 juta).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembukuan akuntansi penuh atau ERP.</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh rangkaian Buku 17. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Gunung Es Kerugian Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa biaya suku cadang dan upah perbaikan hanya puncak permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kategori biaya tidak langsung yang paling sering terlupakan.</p>
  <h4>Poin bahasan</h4><p>Puncak: suku cadang/tenaga kerja. Bawah air: downtime, scrap, denda kirim, reputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya tidak langsung terhadap langsung kerap mencapai 3x hingga 10x pada lini bottleneck.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa 6 komponen agar tak ada kerugian besar terlewat.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila C_langsung = Rp 10 juta dan faktor bawah air 4x, total dampak ekonomi mencapai Rp 50 juta. Latihan: komponen biaya terbesar di lini produksi kontinu (kunci: kehilangan produksi/downtime).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kegagalan operasional mesin.</p>
  <h4>Keterkaitan</h4><p>Kerangka dasar Bab 2 sampai Bab 5. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>C. Satuan, Mata Uang, dan Periode Acuan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi perbandingan antar kejadian di satu tahun buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan dasar waktu tahunan dan mata uang tunggal dalam perhitungan.</p>
  <h4>Poin bahasan</h4><p>Rp/kejadian, Rp/jam henti, kejadian/tahun, Rp/tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya kegagalan tahunan A_fail = f_kejadian x C_total per kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah semua estimasi ke basis Rp/tahun sebelum memeringkat proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Kegagalan kecil bernilai Rp 8 juta yang terjadi 6 kali/tahun menelan Rp 48 juta/tahun. Latihan: hitung A_fail untuk C_total = Rp 12 juta, f = 4 kali/tahun (kunci: Rp 48 juta/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas inflasi/akuntansi pajak kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input untuk analisis biaya-manfaat Bab 9. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Batas Estimasi Cepat vs Data Akurat</h3></summary>
  <p><strong>Catatan:</strong> Kapan perkiraan kasar cukup untuk mengambil keputusan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketelitian estimasi awal (±25%) dari proposal anggaran.</p>
  <h4>Poin bahasan</h4><p>Estimasi saringan (cepat) vs proposal belanja modal (terverifikasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Tandai setiap angka sebagai data aktual atau asumsi estimasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan rentang konservatif dan optimis untuk menghindari angka semu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kerugian downtime antara Rp 20-30 juta/jam sudah cukup jelas untuk memprioritaskan stok suku cadang Rp 15 juta. Latihan: mengapa label asumsi wajib ditulis (kunci: menjaga transparansi keputusan).</p>
  <h4>Batas Cakupan</h4><p>Audit keuangan formal di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Disiplin analisis objektif sejak Bab 1. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Data Teknis Buku 15 dan 16</h3></summary>
  <p><strong>Catatan:</strong> Menarik catatan jam henti dan komponen rusak ke lembar ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laporan kegagalan lapangan dengan nilai finansial.</p>
  <h4>Poin bahasan</h4><p>Jam henti total, daftar suku cadang, jam kerja teknisi, mutu scrap.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil data aktual dari tiket CMMS atau catatan shift.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satu kejadian gagal tidak dihitung ganda di dua tiket berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Data 18 jam henti gearbox dari kasus Buku 16 menjadi input utama perhitungan downtime di Bab 3. Latihan: sumber data jam henti terbaik di pabrik (kunci: log produksi/CMMS).</p>
  <h4>Batas Cakupan</h4><p>Kelanjutan langsung satu rumpun.</p>
  <h4>Keterkaitan</h4><p>Jembatan dari Buku 15 dan 16. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 17 terhadap LCC Buku 43</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan biaya kegagalan operasional dari biaya siklus hidup pembelian aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih buku rujukan tepat saat mengevaluasi mesin baru vs mesin rusak.</p>
  <h4>Poin bahasan</h4><p>Buku 17: kerugian kegagalan dan prioritas; Buku 43: LCC pembelian aset baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus Buku 17 pada perbaikan, pencegahan, dan penggantian akibat gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan LCC Buku 43 bila proyeknya pengadaan pabrik atau lini baru penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Keputusan mengganti pompa sering rusak berdasar biaya gagal tahunan masuk Buku 17. Latihan: buku pembahas LCC pembelian aset baru (kunci: Buku 43).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan resmi.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian seri buku. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menghitung Biaya Langsung Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Komponen biaya yang langsung terlihat di nota perbaikan dan lembur bengkel.</p>
  <details>
  <summary><h3>A. Biaya Suku Cadang dan Bahan Habis Pakai</h3></summary>
  <p><strong>Catatan:</strong> Menghitung harga komponen pengganti, seal, oli, dan kawat las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar bahan aktual yang terpakai akibat kegagalan.</p>
  <h4>Poin bahasan</h4><p>Harga suku cadang utama, komponen ikutan, pelumas, dan biaya kirim ekspres.</p>
  <h4>Definisi &amp; notasi</h4><p>C_parts = sum(q_i x harga_i) + ongkos kirim kilat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan pula suku cadang kecil seperti baut dan gasket yang ikut dibuang.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian poros Rp 8 juta, dua bantalan Rp 2 juta, seal dan oli Rp 1 juta, kirim kilat Rp 0,5 juta memberi C_parts = Rp 11,5 juta. Latihan: hitung total bila kirim biasa Rp 0,1 juta (kunci: Rp 11,1 juta).</p>
  <h4>Batas Cakupan</h4><p>Pencatatan inventaris gudang ada di ERP.</p>
  <h4>Keterkaitan</h4><p>Komponen pertama biaya langsung. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Tenaga Kerja Internal dan Lembur</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jam kerja teknisi aktual termasuk tarif lembur darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tarif reguler dari lembur akhir pekan atau malam.</p>
  <h4>Poin bahasan</h4><p>Jam teknisi, jumlah kru, tarif per jam, faktor lembur (1,5x atau 2x).</p>
  <h4>Definisi &amp; notasi</h4><p>C_labor = n_kru x jam_kerja x tarif_jam x f_lembur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat pula waktu tunggu dan waktu persiapan/LOTO.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua teknisi bekerja 6 jam lembur (tarif Rp 100.000/jam, faktor 1,5x) memberi C_labor = Rp 1,8 juta. Latihan: hitung untuk 3 teknisi x 4 jam tarif normal Rp 100.000 (kunci: Rp 1,2 juta).</p>
  <h4>Batas Cakupan</h4><p>Penggajian HRD di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengukur beban sumber daya bengkel. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Biaya Jasa Kontraktor dan Sewa Alat</h3></summary>
  <p><strong>Catatan:</strong> Pengeluaran pihak ketiga untuk crane, las khusus, bubut, atau uji lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan seluruh tagihan eksternal yang dipicu kegagalan.</p>
  <h4>Poin bahasan</h4><p>Sewa crane/forklift, jasa machining, balancing, uji SEM/lab (Buku 15/52).</p>
  <h4>Definisi &amp; notasi</h4><p>C_ext = total tagihan jasa dan sewa alat darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan biaya panggilan darurat (emergency call-out fee).</p>
  <h4>Contoh &amp; latihan</h4><p>Sewa crane Rp 4 juta dan jasa bubut poros Rp 3 juta menambah C_ext = Rp 7 juta. Latihan: apakah biaya analisis lab pihak ketiga termasuk C_ext (kunci: ya).</p>
  <h4>Batas Cakupan</h4><p>Negosiasi kontrak vendor di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi nota pengeluaran langsung. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Biaya Pembersihan, Limbah, dan Energi Startup</h3></summary>
  <p><strong>Catatan:</strong> Pengeluaran kecil yang kerap tercecer setelah insiden kebocoran atau macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat biaya penanganan oli tumpah, pembuangan part rusak, dan pemanasan ulang.</p>
  <h4>Poin bahasan</h4><p>Material penyerap, ongkos limbah B3, energi start ulang tungku.</p>
  <h4>Definisi &amp; notasi</h4><p>C_misc = C_bersih + C_limbah + C_startup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi kasar cukup bila nilainya kecil (<5% total).</p>
  <h4>Contoh &amp; latihan</h4><p>Pembersihan oli bocor dan pembuangan limbah B3 senilai Rp 1,5 juta wajib dimasukkan bila terkait insiden. Latihan: contoh energi startup mahal (kunci: memanaskan ulang oven/boiler dari dingin).</p>
  <h4>Batas Cakupan</h4><p>Desain WWTP di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kelengkapan biaya langsung. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Rekap Biaya Langsung Satu Kejadian</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan keempat sub-komponen menjadi C_langsung bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkas biaya langsung siap presentasi.</p>
  <h4>Poin bahasan</h4><p>C_langsung = C_parts + C_labor + C_ext + C_misc.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi agar tidak ada pos tertulis ganda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil dengan anggaran pemeliharaan bulanan aset.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh 2A sampai 2D: Rp 11,5 jt + Rp 1,8 jt + Rp 7,0 jt + Rp 1,5 jt = Rp 21,8 juta. Latihan: hitung ulang bila tanpa kontraktor eksternal (kunci: Rp 14,8 juta).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2.</p>
  <h4>Keterkaitan</h4><p>Input pertama rumus C_total Bab 1A. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Menghitung Biaya Tidak Langsung: Downtime</h2></summary>
<p><strong>Catatan:</strong> Nilai kehilangan margin produksi saat mesin berhenti di lini bottleneck.</p>
  <details>
  <summary><h3>A. Membedakan Mesin Bottleneck vs Non-Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Kapan berhenti 2 jam langsung memotong penjualan vs dapat dikejar ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah mesin memiliki kapasitas cadangan atau stok penyangga.</p>
  <h4>Poin bahasan</h4><p>Bottleneck (100% beban, tak ada cadangan) vs redundant/standby.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerugian downtime riil ditentukan oleh ada tidaknya margin hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan selalu apakah unit hilang bisa diproduksi lagi tanpa lembur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa utama tanpa cadangan langsung rugi produksi per jam, sedangkan pompa paralel hanya rugi biaya perbaikan. Latihan: dampak downtime mesin dengan unit cadangan siap pakai (kunci: kerugian produksi mendekati nol).</p>
  <h4>Batas Cakupan</h4><p>Penjadwalan produksi penuh ada di Teknik Industri.</p>
  <h4>Keterkaitan</h4><p>Syarat agar angka downtime realistis. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Kerugian Margin Produksi per Jam</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan margin kontribusi, bukan omzet kotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan menghitung biaya downtime terlalu tinggi.</p>
  <h4>Poin bahasan</h4><p>m_unit = harga jual - biaya variabel; r_prod = laju produksi (unit/jam).</p>
  <h4>Definisi &amp; notasi</h4><p>C_downtime = t_down x r_prod x m_unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan biaya lembur pemulihan bila produksi hilang bisa dikejar.</p>
  <h4>Contoh &amp; latihan</h4><p>Lini 100 unit/jam dengan margin Rp 50.000/unit berhenti 8 jam memberi C_downtime = Rp 40 juta. Latihan: hitung untuk henti 3 jam dengan tarif sama (kunci: Rp 15 juta).</p>
  <h4>Batas Cakupan</h4><p>Akuntansi biaya variabel penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Rumus inti kerugian downtime. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Henti Total (TTR) vs Waktu Perbaikan Teknis</h3></summary>
  <p><strong>Catatan:</strong> Mengapa 2 jam ganti bantalan sering menyebabkan 10 jam kehilangan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah durasi henti dari deteksi hingga produk kembali bermutu.</p>
  <h4>Poin bahasan</h4><p>t_down = t_deteksi + t_logistik + t_perbaikan + t_startup + t_stabilisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan t_down penuh, bukan sekadar waktu pegang kunci pas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat komponen waktu terbesar untuk menemukan peluang pemangkasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbaikan fisik 2 jam, tunggu suku cadang 5 jam, startup 3 jam memberi t_down = 10 jam. Latihan: komponen termudah ditekan dengan stok kritis (kunci: t_logistik).</p>
  <h4>Batas Cakupan</h4><p>Teori MTTR statistik ada di Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Panduan membaca lamanya downtime. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Efek Domino pada Lini Hulu dan Hilir</h3></summary>
  <p><strong>Catatan:</strong> Dampak berhenti satu stasiun pada mesin sebelum dan sesudahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi apakah stasiun lain ikut menganggur.</p>
  <h4>Poin bahasan</h4><p>Buffer stok antara stasiun; biaya tenaga kerja menganggur.</p>
  <h4>Definisi &amp; notasi</h4><p>C_idle = n_operator_menganggur x t_down x upah_jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur lama buffer bertahan sebelum seluruh pabrik berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila buffer cukup 1 jam dan henti 4 jam, lini hilir ikut rugi produksi 3 jam. Latihan: kapan buffer menghentikan domino (kunci: bila t_down <= waktu buffer).</p>
  <h4>Batas Cakupan</h4><p>Simulasi pabrik di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kelengkapan estimasi pabrik. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Perhitungan Downtime Satu Shift Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan margin hilang dan upah menganggur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung C_downtime total yang realistis.</p>
  <h4>Poin bahasan</h4><p>t_down = 6 jam (1 jam buffer terpakai), margin Rp 8 juta/jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Total kerugian = 5 jam x Rp 8 juta + biaya operator menganggur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan rincian jam agar mudah diverifikasi manajer produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan 5 jam produksi hilang (Rp 40 juta) dan upah menganggur Rp 2 juta, C_downtime = Rp 42 juta. Latihan: rugi bila t_down sama dengan buffer 1 jam (kunci: tanpa margin hilang).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3.</p>
  <h4>Keterkaitan</h4><p>Komponen terbesar C_tidak_langsung. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Biaya Kualitas, Scrap, Denda, dan Reputasi</h2></summary>
<p><strong>Catatan:</strong> Kerugian tersembunyi akibat produk cacat dan keterlambatan kirim.</p>
  <details>
  <summary><h3>A. Biaya Produk Cacat (Scrap) dan Pengerjaan Ulang</h3></summary>
  <p><strong>Catatan:</strong> Produk rusak saat mesin mulai goyah atau startup ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai bahan dan tenaga terbuang akibat gagal mesin.</p>
  <h4>Poin bahasan</h4><p>C_scrap = n_cacat x biaya_pokok_unit; C_rework = n_rework x biaya_ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurangi nilai jual kembali rongsokan bila ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa log mutu beberapa jam sebelum mesin berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebanyak 40 unit cacat senilai Rp 150.000/unit memberi C_scrap = Rp 6 juta. Latihan: nilai bersih bila rongsokan laku Rp 500.000 (kunci: Rp 5,5 juta).</p>
  <h4>Batas Cakupan</h4><p>SPC kualitas ada di Teknik Industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi biaya tidak langsung mutu. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Penalti Keterlambatan dan Biaya Kirim Darurat</h3></summary>
  <p><strong>Catatan:</strong> Denda kontrak dan selisih ongkos kirim udara mengejar tenggat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan biaya logistik darurat akibat jadwal molor.</p>
  <h4>Poin bahasan</h4><p>C_denda sesuai kontrak; C_ekspres = ongkos_kilat - ongkos_normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa klausul keterlambatan pelanggan utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai apakah kejadian memicu pengiriman kilat.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti truk Rp 3 juta ke udara Rp 18 juta memberi tambahan Rp 15 juta. Latihan: nilai C_ekspres pada kasus tersebut (kunci: Rp 15 juta).</p>
  <h4>Batas Cakupan</h4><p>Hukum kontrak komersial di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi industri berorientasi tenggat. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Reputasi dan Risiko Kehilangan Pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Estimasi konservatif hilangnya pesanan akibat gagal pasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani biaya tak berwujud secara jujur tanpa angka tanpa dasar.</p>
  <h4>Poin bahasan</h4><p>Tingkat kepercayaan pelanggan; risiko pindah ke pesaing.</p>
  <h4>Definisi &amp; notasi</h4><p>Beri label kualitatif (Tinggi/Sedang/Rendah) bila sulit dirupiahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan membuat angka besar tanpa dasar historis kontrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila menunda lini pelanggan utama, catat risiko reputasi Tinggi di samping rupiah aktual. Latihan: kapan reputasi diberi skor kualitatif (kunci: saat tak ada data historis rupiah).</p>
  <h4>Batas Cakupan</h4><p>Pemasaran bisnis di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kredibilitas presentasi manajemen. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Biaya Keselamatan, Lingkungan, dan Sanksi</h3></summary>
  <p><strong>Catatan:</strong> Konsekuensi ekstrem bila kegagalan memicu cedera atau tumpahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan aspek K3 dan lingkungan selalu berbobot tertinggi.</p>
  <h4>Poin bahasan</h4><p>Biaya medis, investigasi, pembersihan tumpahan, denda lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensi cedera fatal otomatis berprioritas teratas tanpa menunggu BCR.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai insiden keselamatan terpisah dari biaya perbaikan biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran uap panas memprioritaskan pencegahan di atas hitung modal biasa. Latihan: bolehkah BCR menunda perbaikan risiko fatal (kunci: tidak boleh).</p>
  <h4>Batas Cakupan</h4><p>Hukum K3 penuh ada di K3 Industri.</p>
  <h4>Keterkaitan</h4><p>Pengingat etis rekayasa keandalan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Rekap Total C_total Satu Insiden</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan biaya langsung, downtime, mutu, dan denda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan angka tunggal akhir yang mudah diaudit.</p>
  <h4>Poin bahasan</h4><p>C_total = C_langsung + C_downtime + C_scrap + C_denda.</p>
  <h4>Definisi &amp; notasi</h4><p>Tampilkan persentase porsi tiap komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan diagram batang sederhana memvisualkan pos dominan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh Bab 2E, 3E, 4A, 4B: Rp 21,8 jt + Rp 42,0 jt + Rp 5,5 jt + Rp 15,0 jt = Rp 84,3 juta (downtime 49,8%, langsung 25,9%). Latihan: porsi biaya langsung (kunci: ~25,9%).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok perhitungan biaya.</p>
  <h4>Keterkaitan</h4><p>Input utama matriks kekritisan Bab 5. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Criticality Ranking: Potensi x Konsekuensi</h2></summary>
<p><strong>Catatan:</strong> Menilai dan mengurutkan aset menggunakan skor risiko terukur.</p>
  <details>
  <summary><h3>A. Arsitektur Matriks Kekritisan (Risk Matrix)</h3></summary>
  <p><strong>Catatan:</strong> Perkalian skor kemungkinan terjadi (P) dan konsekuensi (K).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peringkat agar sumber daya fokus ke risiko tertinggi.</p>
  <h4>Poin bahasan</h4><p>Skala 1-5 untuk P dan K; Skor C = P x K (1-25).</p>
  <h4>Definisi &amp; notasi</h4><p>C = P x K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan kriteria angka tertulis agar skor seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Aset P = 4 dan K = 5 memperoleh skor C = 20 (Kritis). Latihan: hitung skor untuk P = 2, K = 3 (kunci: 6, rendah-sedang).</p>
  <h4>Batas Cakupan</h4><p>FMEA RPN lengkap ada di buku awal rumpun.</p>
  <h4>Keterkaitan</h4><p>Alat inti penyaringan prioritas. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria Skor Potensi (Likelihood)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan angka 1-5 dengan frekuensi kegagalan per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari skor subjektif tanpa dasar data.</p>
  <h4>Poin bahasan</h4><p>1 (<0,1x/th), 2 (0,1-0,5x/th), 3 (0,5-2x/th), 4 (2-6x/th), 5 (>6x/th).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan riwayat CMMS 2-3 tahun terakhir bila ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai data yang masih berupa perkiraan ahli.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa gagal 3 kali setahun masuk skor P = 4. Latihan: skor P gagal sekali tiap 5 tahun (kunci: P = 2).</p>
  <h4>Batas Cakupan</h4><p>Weibull statistik ada di Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Objektivitas penilaian potensi. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Skor Konsekuensi (Impact)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan K3, lingkungan, biaya, dan downtime dalam satu skala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan dampak terparah sebagai penentu skor K.</p>
  <h4>Poin bahasan</h4><p>K = maks(K_K3, K_lingkungan, K_biaya, K_downtime).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya: 1 (<5 jt), 2 (5-25 jt), 3 (25-100 jt), 4 (100-500 jt), 5 (>500 jt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keselamatan fatal otomatis diberi K = 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Kegagalan Rp 84,3 juta tanpa cedera masuk K = 3. Latihan: skor K bila biaya Rp 15 jt namun berisiko fatal (kunci: K = 5).</p>
  <h4>Batas Cakupan</h4><p>Ambang rupiah disesuaikan ukuran pabrik.</p>
  <h4>Keterkaitan</h4><p>Melindungi prioritas K3 di atas biaya. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Nilai Risiko Tahunan (Risk Exposure)</h3></summary>
  <p><strong>Catatan:</strong> Perkalian frekuensi dan kerugian rupiah untuk peringkat objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari anomali dua kejadian berskor sama beda rupiah.</p>
  <h4>Poin bahasan</h4><p>R_tahunan = f_kejadian (kali/th) x C_total (Rp/kejadian).</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan langsung R_tahunan antar mode kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan finansial setelah menyaring isu K3.</p>
  <h4>Contoh &amp; latihan</h4><p>Mode A (4 x 15 jt = Rp 60 jt/th) lebih mendesak dari Mode B (0,2 x 100 jt = Rp 20 jt/th). Latihan: R_tahunan Mode B bila f = 1/th (kunci: Rp 100 jt/th).</p>
  <h4>Batas Cakupan</h4><p>Jembatan kuantitatif ke Bab 6.</p>
  <h4>Keterkaitan</h4><p>Lebih tajam dari matriks ordinal murni. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Zona Hijau, Kuning, Merah dan Tindakan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan skor 1-25 menjadi tingkat respon operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan standar waktu tanggap tiap kelas kekritisan.</p>
  <h4>Poin bahasan</h4><p>Hijau (1-6: rutin/RTF), Kuning (8-12: PdM/PM), Merah (15-25: segera).</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjau ulang peringkat setahun sekali atau pascainsiden besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan 80% anggaran ke kelompok Merah lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan skor 20 ke 6 jauh lebih berdampak daripada memperbaiki 10 aset skor 2. Latihan: zona untuk P=3, K=4 (kunci: 12, Kuning).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5.</p>
  <h4>Keterkaitan</h4><p>Dasar daftar prioritas Bab 6. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Prioritas Tindakan Berbasis Biaya-Manfaat</h2></summary>
<p><strong>Catatan:</strong> Memilih solusi paling efektif dengan anggaran terbatas.</p>
  <details>
  <summary><h3>A. Menghitung Penghematan Tahunan (Manfaat)</h3></summary>
  <p><strong>Catatan:</strong> Selisih risiko tahunan sebelum dan sesudah perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur dampak ekonomi nyata dari modifikasi atau inspeksi.</p>
  <h4>Poin bahasan</h4><p>Delta_R = R_sebelum - R_sesudah (Rp/tahun).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurangi biaya operasi tambahan tahunan untuk manfaat bersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung manfaat baik dari turunnya frekuensi maupun downtime.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbaikan breather memangkas risiko Rp 60 jt jadi Rp 10 jt/th -> manfaat Rp 50 jt/th. Latihan: manfaat bersih bila filter Rp 2 jt/th (kunci: Rp 48 jt/th).</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas tidak rumit.</p>
  <h4>Keterkaitan</h4><p>Dasar rumus BCR dan Payback. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Biaya-Manfaat (BCR)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan total manfaat terhadap total biaya solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring opsi menguntungkan vs boros.</p>
  <h4>Poin bahasan</h4><p>BCR = Manfaat_tahunan / Biaya_investasi_atau_tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>BCR > 1 berarti manfaat melampaui biaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan BCR membandingkan proyek beda skala anggaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi Rp 10 jt menghemat Rp 40 jt/th memberi BCR = 4,0. Latihan: pilih Opsi X (biaya 5 jt, hemat 20 jt) vs Y (biaya 50 jt, hemat 75 jt) (kunci: X, BCR 4,0 > 1,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan NPV multi-tahun besar.</p>
  <h4>Keterkaitan</h4><p>Metrik keputusan cepat manajer. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Pengembalian Modal (Payback)</h3></summary>
  <p><strong>Catatan:</strong> Berapa bulan atau tahun hingga penghematan menutup biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kelayakan proyek bagi manajemen non-keuangan.</p>
  <h4>Poin bahasan</h4><p>Payback = Biaya_investasi / Penghematan_bersih_tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Proyek keandalan sering diprioritaskan bila payback < 1 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke bulan dengan mengalikan tahun x 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Modifikasi seal Rp 12 jt menghemat Rp 36 jt/th balik modal 0,33 tahun (4 bulan). Latihan: payback biaya Rp 30 jt, hemat Rp 20 jt/th (kunci: 1,5 tahun / 18 bulan).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan nilai waktu uang.</p>
  <h4>Keterkaitan</h4><p>Bahasa favorit rapat anggaran. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Over-Engineering</h3></summary>
  <p><strong>Catatan:</strong> Mengenali saat biaya modifikasi melampaui potensi kerugian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga rasionalitas teknis agar setiap rupiah sepadan.</p>
  <h4>Poin bahasan</h4><p>Tolak solusi BCR < 1 kecuali terkait K3 atau regulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan opsi murah, sedang, dan mahal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih opsi paling sederhana yang menurunkan risiko ke zona aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor online Rp 150 jt untuk pompa berisiko Rp 5 jt/th menghasilkan payback 30 tahun. Latihan: alternatif wajar untuk pompa tersebut (kunci: inspeksi manual atau RTF).</p>
  <h4>Batas Cakupan</h4><p>Terkait Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Disiplin ekonomi insinyur mesin. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>E. Urutan Proyek Berbatas Anggaran</h3></summary>
  <p><strong>Catatan:</strong> Teknik peringkat BCR di bawah plafon dana perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih paket proyek terbaik saat dana terbatas.</p>
  <h4>Poin bahasan</h4><p>Dahulukan K3 wajib, lalu urutkan BCR tertinggi sampai plafon habis.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat proyek tertunda untuk anggaran berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan dana pada proyek cepat balik modal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana Rp 50 jt pada 3 proyek kecil BCR 5, 4, 3 jauh lebih menguntungkan dari 1 proyek BCR 1,5. Latihan: urutan dasar alokasi dana (kunci: K3 wajib dulu, lalu BCR tertinggi).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6.</p>
  <h4>Keterkaitan</h4><p>Keterampilan manajemen praktis. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Keputusan Perbaiki versus Ganti</h2></summary>
<p><strong>Catatan:</strong> Membandingkan biaya memulihkan komponen vs mengganti baru.</p>
  <details>
  <summary><h3>A. Empat Faktor Perbaiki vs Ganti</h3></summary>
  <p><strong>Catatan:</strong> Biaya perbaikan, sisa umur, keandalan, dan waktu tunggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tidak semata memilih opsi dengan harga nota termurah.</p>
  <h4>Poin bahasan</h4><p>Bandingkan total biaya tahunan (Biaya / tahun umur pakai).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek apakah unit lama mendekati akhir umur ekonomis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan risiko gagal ulang dan ketersediaan garansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperbaiki poros Rp 8 jt (umur 1 th) kalah menarik dari baru Rp 15 jt (umur 5 th). Latihan: biaya/th masing-masing opsi (kunci: Rp 8 jt/th vs Rp 3 jt/th).</p>
  <h4>Batas Cakupan</h4><p>LCC penuh ada di Buku 43.</p>
  <h4>Keterkaitan</h4><p>Inti keputusan bengkel. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Praktis Rasio 60-70% Harga Baru</h3></summary>
  <p><strong>Catatan:</strong> Ambang saringan awal ketika biaya overhaul mendekati baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali batas ekonomis perbaikan komponen mekanikal.</p>
  <h4>Poin bahasan</h4><p>Jika biaya perbaikan >= 60-70% harga baru, pertimbangkan kuat ganti baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Turunkan ambang bila unit lama boros energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungkan downtime ekstra jika waktu perbaikan lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor harga baru Rp 20 jt butuh rewind Rp 14 jt (70%) lebih layak diganti baru. Latihan: rasio pada kasus tersebut (kunci: 70%).</p>
  <h4>Batas Cakupan</h4><p>Bergantung ketersediaan stok baru.</p>
  <h4>Keterkaitan</h4><p>Saringan cepat sehari-hari. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>C. Dampak Waktu Tunggu (Lead Time)</h3></summary>
  <p><strong>Catatan:</strong> Saat opsi lebih mahal yang cepat lebih hemat secara total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan nilai downtime selama menunggu barang datang.</p>
  <h4>Poin bahasan</h4><p>Total = Harga opsi + (t_tunggu x r_downtime).</p>
  <h4>Definisi &amp; notasi</h4><p>Opsi darurat sering menyelamatkan margin produksi besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minta estimasi waktu pengiriman tertulis sebelum memilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Reparasi lokal Rp 25 jt (1 hari) vs impor Rp 15 jt (10 hari, rugi Rp 5 jt/hari) -> impor total Rp 65 jt. Latihan: penghematan reparasi lokal (kunci: Rp 35 jt).</p>
  <h4>Batas Cakupan</h4><p>Mengaitkan Bab 3 dan 7.</p>
  <h4>Keterkaitan</h4><p>Keputusan cerdas berorientasi lini. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Risiko Sunk Cost (Biaya Masa Lalu)</h3></summary>
  <p><strong>Catatan:</strong> Biaya perbaikan lama tak boleh memaksa terus membuang uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil keputusan berbasis biaya dan manfaat ke depan saja.</p>
  <h4>Poin bahasan</h4><p>Sunk cost = uang masa lalu yang tak bisa kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus pada biaya mendatang vs umur mendatang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan pengeluaran tahun lalu saat memilih hari ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin yang sudah menyedot Rp 40 jt tahun lalu tetap dibandingkan apa adanya bila rusak lagi Rp 30 jt. Latihan: definisi ringkas sunk cost (kunci: biaya masa lalu yang diabaikan untuk pilihan masa depan).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan psikologis manajemen umum.</p>
  <h4>Keterkaitan</h4><p>Menjaga objektivitas keputusan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Tabel Keputusan Ringkas Repair vs Replace</h3></summary>
  <p><strong>Catatan:</strong> Template perbandingan dua kolom berisi 5 baris kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat persetujuan pembelian saat mendesak.</p>
  <h4>Poin bahasan</h4><p>Harga awal, lead time + downtime, umur, efisiensi/risiko, keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sertakan rekomendasi tegas dan satu alternatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan bukti foto fisik dari Buku 15/16.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel 5 baris cukup meyakinkan manajer menyetujui penggantian gearbox baru. Latihan: 2 komponen wajib tabel (kunci: total biaya termasuk downtime dan sisa umur).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Persiapan masuk Bab 8. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengantar Risk-Based Prioritization</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan peringkat risiko ke strategi perawatan dan stok.</p>
  <details>
  <summary><h3>A. Konsep Perawatan Berbasis Risiko (RBM)</h3></summary>
  <p><strong>Catatan:</strong> Mengalokasikan sumber daya sebanding dengan risiko aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan PM, PdM, dan RTF sesuai skor kekritisan.</p>
  <h4>Poin bahasan</h4><p>Merah: PdM+PM+stok kritis. Hijau: RTF.</p>
  <h4>Definisi &amp; notasi</h4><p>RTF sah secara ekonomi untuk aset murah tak berisiko.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan terapkan PM ketat sama rata di semua mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengurangi cek manual pompa non-kritis membebaskan 20% jam kru untuk bottleneck. Latihan: kapan RTF layak dipilih (kunci: murah, aman K3, tak ganggu produksi).</p>
  <h4>Batas Cakupan</h4><p>Rincian penuh di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Pengantar konsep modern pabrik. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Kebutuhan Stok Suku Cadang Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan downtime per jam dan lead time ke stok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan simpan stok lebih murah dari risiko menunggu.</p>
  <h4>Poin bahasan</h4><p>Aset Merah ber-lead time panjang wajib punya insurance spare.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi ulang stok tiap tahun mengikuti tren gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya simpan tahunan vs risiko henti.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu bantalan Rp 10 jt ber-lead time 3 minggu mencegah risiko henti Rp 300 jt. Latihan: 2 pemicu insurance spare (kunci: aset kritis dan lead time panjang).</p>
  <h4>Batas Cakupan</h4><p>Optimasi EOQ ada di Manajemen Aset.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata ekonomi kegagalan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Menekan Frekuensi vs Menekan Konsekuensi</h3></summary>
  <p><strong>Catatan:</strong> Dua tuas utama menurunkan skor C = P x K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tuas intervensi paling murah dan efektif.</p>
  <h4>Poin bahasan</h4><p>Tekan P (PM/PdM/desain). Tekan K (standby/buffer/bypass).</p>
  <h4>Definisi &amp; notasi</h4><p>Terkadang menekan K jauh lebih murah daripada nol kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua tuas sebelum memilih proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa cadangan (tekan K dari 5 ke 1) lebih murah dari pompa super tanpa gagal. Latihan: contoh penekan K (kunci: unit standby/buffer stok).</p>
  <h4>Batas Cakupan</h4><p>Strategi ganda risiko.</p>
  <h4>Keterkaitan</h4><p>Integrasi ke Bab 5A. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Komunikasi Risiko ke Manajemen Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan Top 5 Bad Actors dalam bahasa bisnis singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendapat dukungan anggaran dengan data risiko terkuantifikasi.</p>
  <h4>Poin bahasan</h4><p>Nama aset, R_tahunan, penyebab utama, opsi dan payback.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbarui daftar tiap kuartal agar kemajuan tampak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan penurunan risiko dari proyek sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Top 5 aset penyedot 65% downtime langsung memusatkan fokus rapat. Latihan: jumlah tipikal aset Bad Actors utama (kunci: 5-10 teratas).</p>
  <h4>Batas Cakupan</h4><p>Mendukung tata kelola keandalan.</p>
  <h4>Keterkaitan</h4><p>Pengaruh nyata insinyur mesin. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Batas ke Manajemen Aset dan Rekayasa Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Peta topik lanjutan di luar cakupan Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kelanjutan standar ISO 55000.</p>
  <h4>Poin bahasan</h4><p>Buku 17: pengantar prioritas risiko; Manajemen Aset: sistem aset penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rujuk Buku 43 untuk LCC pengadaan aset baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai keluaran Buku 17 sebagai masukan program pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Daftar risiko Buku 17 menjadi fondasi awal keandalan jangka panjang. Latihan: apakah buku ini membahas ISO 55000 penuh (kunci: tidak).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan resmi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Analisis Pareto dan Identifikasi Bad Actors</h2></summary>
<p><strong>Catatan:</strong> Aturan 80/20 menemukan sedikit masalah penyumbang rugi terbesar.</p>
  <details>
  <summary><h3>A. Prinsip Pareto 80/20 Kerugian Mesin</h3></summary>
  <p><strong>Catatan:</strong> Sedikit mode gagal menyumbang porsi terbesar downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai diagram Pareto untuk fokus perbaikan pertama.</p>
  <h4>Poin bahasan</h4><p>Urutkan biaya dari terbesar ke terkecil dan hitung kumulatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Buat Pareto berbasis rupiah, bukan hanya jumlah kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan tim pada 2-3 penyebab teratas (vital few).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua masalah gearbox (Rp 240 jt, 75%) lebih penting dari 20 baut putus (Rp 10 jt). Latihan: keunggulan Pareto biaya vs frekuensi (kunci: menghindari fokus masalah kecil yang sering).</p>
  <h4>Batas Cakupan</h4><p>Alat grafis ada di Teknik Industri.</p>
  <h4>Keterkaitan</h4><p>Metode visual rapat pabrik. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Kategori Terlalu Kabur</h3></summary>
  <p><strong>Catatan:</strong> Pentingnya kategori spesifik agar solusi langsung jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah batang 'lain-lain' terlalu besar.</p>
  <h4>Poin bahasan</h4><p>Gunakan kode spesifik ISO dari Buku 16.</p>
  <h4>Definisi &amp; notasi</h4><p>Batasi kategori 'lain-lain' di bawah 10% total rugi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah kategori terbesar satu tingkat lebih dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Memecah 'gagal pompa' menjadi seal bocor, bantalan spalling, impeler aus memperjelas obatnya. Latihan: batas wajar 'lain-lain' (kunci: <10%).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Buku 16 ke Pareto.</p>
  <h4>Keterkaitan</h4><p>Kualitas data menentukan hasil. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan Pareto Biaya dan Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Melihat masalah kronis kecil vs sporadis raksasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan beban kru vs pelumpuh produksi.</p>
  <h4>Poin bahasan</h4><p>Pareto biaya (anggaran) vs Pareto jam kerja (beban kru).</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan 3 besar pada kedua grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan temuan ke matriks kekritisan Bab 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut kendor nomor 1 frekuensi, patah poros nomor 1 biaya. Latihan: manfaat melihat kedua grafik bersama (kunci: menyeimbangkan beban kru dan kerugian finansial).</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan kerja bengkel.</p>
  <h4>Keterkaitan</h4><p>Wawasan praktis harian. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Potensi Penghematan Kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Estimasi dampak jika 20% masalah teratas dipangkas separuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan target penghematan tahunan realistis.</p>
  <h4>Poin bahasan</h4><p>Potensi hemat = 0,5 x total 2-3 kategori teratas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tinjau pencapaian tiap kuartal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai target bertahap agar kredibel.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kategori rugi Rp 300 jt/th dengan target turun 50% memberi potensi Rp 150 jt/th. Latihan: potensi hemat 40% dari Rp 200 jt (kunci: Rp 80 jt).</p>
  <h4>Batas Cakupan</h4><p>Dasar KPI tahunan.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis historis. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Tabel Rekap Pareto</h3></summary>
  <p><strong>Catatan:</strong> Menyusun 4-5 baris data hingga persen kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan Pareto manual.</p>
  <h4>Poin bahasan</h4><p>Kolom: Penyebab, Biaya, %, Kumulatif (%).</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan total persen mencapai 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan menurun sebelum menjumlah kumulatif.</p>
  <h4>Contoh &amp; latihan</h4><p>A 120 jt (60%), B 50 jt (25%, kum 85%), C 20 jt (10%, kum 95%), D 10 jt (5%, kum 100%). Latihan: kategori vital few (kunci: A dan B, 85%).</p>
  <h4>Batas Cakupan</h4><p>Latihan cepat berbasis tabel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Keterbatasan Data dan Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Menjaga ketangguhan keputusan meski catatan pabrik belum sempurna.</p>
  <details>
  <summary><h3>A. Masalah Umum Data CMMS Kosong</h3></summary>
  <p><strong>Catatan:</strong> Cara bekerja dengan data terbatas tanpa berhenti menganalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan bukti pembanding cepat di lapangan.</p>
  <h4>Poin bahasan</h4><p>Wawancara operator, log arus/produksi, estimasi rentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan menunda aksi kritis demi menunggu data 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat keterbatasan data sebagai catatan kaki.</p>
  <h4>Contoh &amp; latihan</h4><p>Estimasi konservatif scrap sudah cukup kuat memulai perbaikan. Latihan: tindakan saat data henti kosong (kunci: triangulasi log produksi/wawancara).</p>
  <h4>Batas Cakupan</h4><p>Manajemen CMMS di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Realitas industri lapangan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Uji Sensitivitas Sederhana ±30%</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah proyek tetap layak saat asumsi berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi keyakinan tinggi bagi pengambil keputusan.</p>
  <h4>Poin bahasan</h4><p>Tiga skenario: Rendah (-30%), Dasar, Tinggi (+30%).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tetap BCR > 1 di skenario rendah, keputusan sangat kokoh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan uji pada variabel terbesar (biasanya downtime).</p>
  <h4>Contoh &amp; latihan</h4><p>Tarif downtime turun 30% hanya menggeser payback 4 bulan jadi ~5,7 bulan. Latihan: kapan analisis tambahan perlu dilakukan (kunci: bila keputusan berbalik pada ±30%).</p>
  <h4>Batas Cakupan</h4><p>Monte Carlo di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Uji ketangguhan sederhana. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari False Precision</h3></summary>
  <p><strong>Catatan:</strong> Menulis angka terlalu rinci dari estimasi kasar menurunkan kredibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membulatkan sesuai ketelitian data masukan.</p>
  <h4>Poin bahasan</h4><p>Bulatkan estimasi kasar ke juta terdekat atau rentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pakai angka eksak hanya dari faktur aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan transparansi ketelitian di awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Laporkan sekitar Rp 40-45 juta daripada Rp 43.218.540 hasil perkiraan. Latihan: pembulatan tepat Rp 43.218.540 estimasi kasar (kunci: ~Rp 43 juta).</p>
  <h4>Batas Cakupan</h4><p>Etika pelaporan teknik.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan kepercayaan manajemen. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Disiplin Pencatatan Biaya ke Depan</h3></summary>
  <p><strong>Catatan:</strong> Empat kolom tambahan ringan di tiket kerja CMMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperbaiki data masa depan tanpa membebani teknisi.</p>
  <h4>Poin bahasan</h4><p>Jam henti total, suku cadang, kode mode ISO, dugaan pemicu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan waktu isi < 2 menit per tiket.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau kepatuhan data tiap bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kolom wajib Total Jam Henti mengubah mutu Pareto dalam 6 bulan. Latihan: kolom terpenting untuk analisis downtime (kunci: total jam henti produksi).</p>
  <h4>Batas Cakupan</h4><p>Implementasi IT ERP di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Investasi kecil berdampak besar. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kelola Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Tiga prinsip: konservatif, transparan, dan terus diperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kelumpuhan analisis karena data tak lengkap.</p>
  <h4>Poin bahasan</h4><p>Estimasi konservatif -> sensitivitas -> catat sumber -> perbaiki.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan cukup akurat tepat waktu mengalahkan laporan terlambat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pendekatan bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Sambil mengeksekusi proyek payback 4 bulan, rapikan log untuk tahun depan. Latihan: 2 prinsip melapor estimasi (kunci: transparan asumsi dan bulatkan wajar).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10.</p>
  <h4>Keterkaitan</h4><p>Persiapan masuk Bab 11-18. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Biaya Pencegahan vs Biaya Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Keseimbangan biaya perawatan preventif dan kerugian rusak mendadak.</p>
  <details>
  <summary><h3>A. Empat Kelompok Biaya Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan, deteksi, kegagalan internal, dan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pergeseran dari reaktif ke proaktif.</p>
  <h4>Poin bahasan</h4><p>C_total_rel = C_cegah + C_deteksi + C_gagal_int + C_gagal_eks.</p>
  <h4>Definisi &amp; notasi</h4><p>Rp 1 pencegahan sering menekan beberapa rupiah biaya gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau porsi pengeluaran reaktif vs terencana.</p>
  <h4>Contoh &amp; latihan</h4><p>Turunnya lembur darurat sambil naik uji oli menandakan pabrik makin sehat. Latihan: contoh biaya deteksi (kunci: uji oli, termografi, getaran).</p>
  <h4>Batas Cakupan</h4><p>Akuntansi biaya mutu penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Perspektif strategis buku ini. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Titik Optimal Biaya Pencegahan</h3></summary>
  <p><strong>Catatan:</strong> Nol perawatan mahal dan perawatan berlebihan juga boros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva U biaya total keandalan.</p>
  <h4>Poin bahasan</h4><p>Terlalu sedikit PM -> gagal tinggi. Terlalu banyak PM -> biaya PM tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Berhenti menambah PM saat biaya tambahan melampaui penghematan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ulang frekuensi PM jika tak pernah ada temuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ganti oli bersih tiap bulan memboroskan biaya pencegahan. Latihan: tanda over-maintenance (kunci: biaya PM tinggi, temuan mendekati nol).</p>
  <h4>Batas Cakupan</h4><p>Optimasi PM statistik ada di Teknik Keandalan.</p>
  <h4>Keterkaitan</h4><p>Konsep ekonomi dasar perawatan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Tambah Deteksi Dini</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan harga perbaikan terencana vs darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penghematan mencegah kerusakan sekunder.</p>
  <h4>Poin bahasan</h4><p>Rasio biaya darurat vs terencana umumnya 2x hingga 5x.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat kejadian tertangkap dini sebagai bukti nilai PdM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbaikan terencana memangkas lembur dan kirim ekspres.</p>
  <h4>Contoh &amp; latihan</h4><p>Spalling dini yang ditangkap menghindari rusak poros Rp 15 jt dan lembur Rp 10 jt. Latihan: 2 biaya yang hilang saat terencana (kunci: lembur darurat dan kirim ekspres).</p>
  <h4>Batas Cakupan</h4><p>Teknik PdM ada di Perawatan Prediktif.</p>
  <h4>Keterkaitan</h4><p>Justifikasi anggaran inspeksi. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Menilai Biaya Investigasi RCA</h3></summary>
  <p><strong>Catatan:</strong> Kapan uji lab dan rapat tim sepadan dengan nilai masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan kedalaman RCA terhadap risiko.</p>
  <h4>Poin bahasan</h4><p>Uji lab layak bila R_tahunan jauh di atas biaya uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan panduan cepat untuk kasus tunggal murah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan penghematan berulang hasil RCA.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji lab Rp 10 jt mencegah patah poros Rp 120 jt/th (BCR = 12). Latihan: hitung BCR tersebut (kunci: 12).</p>
  <h4>Batas Cakupan</h4><p>Kaitan ke Buku 15 dan 16.</p>
  <h4>Keterkaitan</h4><p>Pengambilan keputusan proporsional. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. KPI Ekonomi Keandalan Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Tiga indikator ringkas memantau penurunan biaya gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak hasil program di papan manajemen.</p>
  <h4>Poin bahasan</h4><p>Rasio biaya darurat/total; jam henti tak terencana; % aksi RCA selesai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih KPI sedikit namun terkait langsung ke rupiah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau tren 6-12 bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya darurat turun 45% ke 20% dalam setahun membuktikan perbaikan nyata. Latihan: 1 KPI persentase biaya gagal (kunci: porsi biaya darurat terhadap total perawatan).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11.</p>
  <h4>Keterkaitan</h4><p>Transisi ke studi kasus Bab 12-16. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menyusun Proposal Bisnis Perbaikan</h2></summary>
<p><strong>Catatan:</strong> Format singkat agar rekomendasi teknis disetujui anggaran.</p>
  <details>
  <summary><h3>A. Struktur Proposal Satu Halaman</h3></summary>
  <p><strong>Catatan:</strong> Lima blok: Masalah, Dampak Rupiah, Opsi, Rekomendasi, Jadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan argumen jernih bagi direktur pabrik.</p>
  <h4>Poin bahasan</h4><p>Ringkasan 1 halaman tanpa jargon metalurgi berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Buka dengan angka kerugian tahunan dan payback.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan rincian teknis dan foto di halaman terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Proposal langsung menampilkan rugi Rp 96 jt/th, solusi Rp 16 jt, payback 2 bln. Latihan: info utama baris atas proposal (kunci: kerugian tahunan dan payback/BCR).</p>
  <h4>Batas Cakupan</h4><p>Format presentasi korporat.</p>
  <h4>Keterkaitan</h4><p>Jembatan insinyur ke manajemen. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Menyajikan Tiga Opsi Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Tidak Berbuat Apa-Apa, Perbaikan Sedang, Perbaikan Penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu manajemen menimbang risiko dan dana.</p>
  <h4>Poin bahasan</h4><p>Opsi 0 (status quo), Opsi 1 (hemat), Opsi 2 (upgrade penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Tunjukkan biaya dan sisa risiko tiap opsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai opsi rekomendasi disertai alasan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Opsi 0 (Rp 0, risiko Rp 96 jt/th) memperjelas harga menunda. Latihan: fungsi menampilkan Opsi status quo (kunci: menunjukkan kerugian jika menunda).</p>
  <h4>Batas Cakupan</h4><p>Disiplin proposal investasi.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan persetujuan anggaran. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>C. Mengantisipasi Pertanyaan Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Menjawab keraguan soal asumsi downtime dan alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan data pendukung rapat anggaran.</p>
  <h4>Poin bahasan</h4><p>Sumber jam henti, margin per unit, dan penawaran vendor.</p>
  <h4>Definisi &amp; notasi</h4><p>Sajikan uji sensitivitas ±30% secara jujur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari melebih-lebihkan manfaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Siapkan pembanding biaya lembur kejar produksi vs downtime penuh. Latihan: jawaban aman saat angka masih estimasi (kunci: sebutkan sumber asumsi dan rentangnya).</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian persuasif bisnis.</p>
  <h4>Keterkaitan</h4><p>Kesiapan rapat manajemen. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan Teknis dan Keselamatan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan bukti fisik (Buku 15/16) dengan K3 dan rupiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan narasi utuh dari akar teknis ke dampak bisnis.</p>
  <h4>Poin bahasan</h4><p>Satu kalimat teknis -> satu foto -> satu dampak K3/rupiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji baca pada rekan non-teknik sebelum diajukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan tenggelamkan pembaca dalam kode teknis.</p>
  <h4>Contoh &amp; latihan</h4><p>Menulis risiko henti 12 jam senilai Rp 60 jt lebih kuat daripada kode teknis semata. Latihan: ubah 'pitting parah' ke bahasa bisnis (kunci: 'risiko patah gigi dan henti lini X jam senilai Rp Y').</p>
  <h4>Batas Cakupan</h4><p>Terkait Bab 1 dan 4.</p>
  <h4>Keterkaitan</h4><p>Komunikasi lintas fungsi. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Pasca-Implementasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penghematan nyata 6-12 bulan setelah selesai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meningkatkan akurasi estimasi di proyek berikutnya.</p>
  <h4>Poin bahasan</h4><p>Realisasi biaya vs anggaran; jam henti aktual vs target.</p>
  <h4>Definisi &amp; notasi</h4><p>Catat pelajaran bila hasil meleset dari rencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan perbandingan sebagai referensi masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti hemat Rp 48 jt/th membangun kepercayaan untuk anggaran berikutnya. Latihan: kapan tinjauan pasca-implementasi dilakukan (kunci: 6-12 bulan sesudah selesai).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12.</p>
  <h4>Keterkaitan</h4><p>Siklus belajar organisasi. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum Hitung Biaya Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Jebakan umum yang membuat angka kerugian menyesatkan.</p>
  <details>
  <summary><h3>A. Menyamakan Omzet Kotor dengan Margin</h3></summary>
  <p><strong>Catatan:</strong> Membesar-besarkan downtime hingga ditolak tim keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai margin kontribusi (harga dikurangi biaya variabel).</p>
  <h4>Poin bahasan</h4><p>Omzet = harga jual; Margin = harga jual - variabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinasikan margin per unit dengan bagian keuangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai margin kontribusi untuk produksi hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Harga Rp 100 rb dikurangi bahan Rp 70 rb memberi margin Rp 30 rb. Latihan: margin bila variabel Rp 60 rb (kunci: Rp 40 rb).</p>
  <h4>Batas Cakupan</h4><p>Koreksi dari Bab 3B.</p>
  <h4>Keterkaitan</h4><p>Menjaga kredibilitas angka. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Downtime Penuh pada Non-Bottleneck</h3></summary>
  <p><strong>Catatan:</strong> Menganggap semua berhenti otomatis merugikan produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa selalu kapasitas cadangan dan buffer.</p>
  <h4>Poin bahasan</h4><p>Jika unit standby jalan, rugi produksi mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Masukkan hanya kerugian aktual yang benar-benar hilang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah henti bisa dikejar tanpa rugi besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasukkan Rp 50 jt downtime pada pompa ber-standby langsung ditolak. Latihan: rugi utama pompa ber-standby gagal (kunci: hanya biaya perbaikan dan lembur).</p>
  <h4>Batas Cakupan</h4><p>Koreksi dari Bab 3A.</p>
  <h4>Keterkaitan</h4><p>Prinsip kejujuran estimasi. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>C. Melupakan Lembur, Ekspres, dan Scrap</h3></summary>
  <p><strong>Catatan:</strong> Hanya menjumlah harga suku cadang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyertakan seluruh biaya nyata di luar nota spare part.</p>
  <h4>Poin bahasan</h4><p>Cek kirim kilat, lembur, dan scrap startup.</p>
  <h4>Definisi &amp; notasi</h4><p>Pakai daftar periksa Bab 2-4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil dengan rata-rata historis.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut Rp 200 rb yang memicu 4 jam henti Rp 32 jt bukanlah masalah murah. Latihan: 3 biaya tersembunyi di luar spare part (kunci: downtime, scrap, kirim ekspres/lembur).</p>
  <h4>Batas Cakupan</h4><p>Koreksi dari Bab 1B.</p>
  <h4>Keterkaitan</h4><p>Melihat gunung es utuh. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Ganda Biaya (Double Counting)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan biaya sama ke langsung sekaligus downtime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tiap pos rupiah dihitung tepat satu kali.</p>
  <h4>Poin bahasan</h4><p>Pisahkan upah perbaikan dari upah operator menganggur.</p>
  <h4>Definisi &amp; notasi</h4><p>Beri definisi singkat di tiap baris tabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau tabel bersama satu rekan sebelum rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jangan masukkan upah penuh ke kolom menganggur bila sudah di tarif margin. Latihan: cara mencegah double counting (kunci: beri definisi rinci dan pisahkan pos).</p>
  <h4>Batas Cakupan</h4><p>Disiplin akurasi analisis.</p>
  <h4>Keterkaitan</h4><p>Menjaga kerapian laporan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Terjebak Sunk Cost pada Mesin Tua</h3></summary>
  <p><strong>Catatan:</strong> Menolak mengganti aset rewel karena biaya masa lalu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutus berbasis biaya dan umur ke depan saja.</p>
  <h4>Poin bahasan</h4><p>Abaikan uang yang sudah keluar di masa lalu.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan hanya opsi ke depan: perbaiki vs ganti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tren frekuensi gagal tiap tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya tahun lalu tak bisa kembali meski mesin dipertahankan. Latihan: apa yang dibandingkan saat dilema sunk cost (kunci: biaya mendatang vs manfaat mendatang).</p>
  <h4>Batas Cakupan</h4><p>Koreksi dari Bab 7D.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan menjaga rasionalitas bisnis. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Ekonomi Kegagalan Terpadu</h2></summary>
<p><strong>Catatan:</strong> Kasus lengkap C_total, risiko tahunan, BCR, dan payback.</p>
  <details>
  <summary><h3>A. Kasus 1: Gearbox Konveyor Utama</h3></summary>
  <p><strong>Catatan:</strong> Biaya tahunan debu abrasif dan ROI upgrade seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Bab 2-6 pada aset bottleneck.</p>
  <h4>Poin bahasan</h4><p>f=2/th; langsung Rp 20 jt; downtime Rp 60 jt; scrap Rp 5 jt.</p>
  <h4>Definisi &amp; notasi</h4><p>C_total = Rp 85 jt -> R_tahunan = Rp 170 jt/th.</p>
  <h4>Rumus &amp; prosedur</h4><p>Upgrade Rp 17 jt memangkas f jadi 0,2/th (R_baru Rp 17 jt/th).</p>
  <h4>Contoh &amp; latihan</h4><p>Manfaat Rp 153 jt/th; BCR = 9,0; payback 1,3 bulan. Latihan: payback bila biaya Rp 51 jt (kunci: 0,33 tahun / 4 bulan).</p>
  <h4>Batas Cakupan</h4><p>Integrasi kasus Buku 16-17.</p>
  <h4>Keterkaitan</h4><p>Bukti kuat ROI keandalan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: Motor VFD Fluting Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi sikat grounding vs ganti bantalan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perbaikan berulang terhadap solusi akar.</p>
  <h4>Poin bahasan</h4><p>f=1,5/th; C_total Rp 24 jt -> R = Rp 36 jt/th.</p>
  <h4>Definisi &amp; notasi</h4><p>Sikat grounding + bantalan isolasi Rp 18 jt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Asumsi f turun jadi 0,2/th memberi manfaat bersih Rp 31,2 jt/th.</p>
  <h4>Contoh &amp; latihan</h4><p>Payback 0,58 tahun (~6,9 bln) dan BCR = 1,73 tahun pertama. Latihan: hemat tahun ke-2 (kunci: Rp 31,2 jt).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Buku 16 Bab 8.</p>
  <h4>Keterkaitan</h4><p>Keputusan jelas berbasis angka. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Perbaiki vs Ganti Pompa Kimia Tua</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lead time dan aturan 60-70% harga baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih opsi optimal saat mesin tua rusak berat.</p>
  <h4>Poin bahasan</h4><p>Lokal Rp 16 jt (5 hari, 1,5 th); Baru Rp 24 jt (2 hari, 6 th); henti Rp 4 jt/hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Total awal lokal Rp 36 jt vs baru Rp 32 jt.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti baru menang dari total awal maupun biaya tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa baru langsung hemat Rp 4 jt dan berumur 4x lebih lama. Latihan: rasio perbaikan terhadap harga baru (kunci: 66,7%).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 7.</p>
  <h4>Keterkaitan</h4><p>Kekuatan faktor lead time. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Prioritas Tiga Kasus dalam Anggaran Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan berdasar K3, R_tahunan, dan payback.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alokasi anggaran Bab 6E.</p>
  <h4>Poin bahasan</h4><p>Urutan: 1) Kasus 1, 2) Kasus 3, 3) Kasus 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh tiga proyek ber-payback < 1 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eksekusi dana Rp 45 jt pada Kasus 1 dan 3 lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Tersisa Rp 4 jt setelah Kasus 1 (17 jt) dan Kasus 3 (24 jt). Latihan: total investasi ketiga kasus (kunci: Rp 59 jt).</p>
  <h4>Batas Cakupan</h4><p>Integrasi Bab 5-7.</p>
  <h4>Keterkaitan</h4><p>Latihan alokasi nyata. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Validasi Angka</h3></summary>
  <p><strong>Catatan:</strong> Lima cek terakhir sebelum proposal diuji keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah salah satuan, margin, atau hitung ganda.</p>
  <h4>Poin bahasan</h4><p>Margin, bottleneck, sunk cost, double counting, K3.</p>
  <h4>Definisi &amp; notasi</h4><p>Lulus bila 5/5 verifikasi selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minta rekan memeriksa perkalian utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 5 menit mencegah kesalahan memalukan di rapat direksi. Latihan: 2 cek terpenting (kunci: margin kontribusi dan status bottleneck).</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus.</p>
  <h4>Keterkaitan</h4><p>Persiapan latihan Bab 15. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Evaluasi Ekonomi Kegagalan</h2></summary>
<p><strong>Catatan:</strong> Seri latihan perhitungan mandiri rumus inti Buku 17.</p>
  <details>
  <summary><h3>A. Latihan 1: C_total dari Data Mentah</h3></summary>
  <p><strong>Catatan:</strong> Menjumlah suku cadang, lembur, downtime, dan scrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih klasifikasi biaya langsung vs tidak langsung.</p>
  <h4>Poin bahasan</h4><p>Parts 6 jt; 2x5x80 rb x 1,5; 4x50x20 rb; scrap 1 jt.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung tiap pos lalu jumlahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa satuan ribuan dan jutaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Labor Rp 1,2 jt; downtime Rp 4,0 jt; C_total Rp 12,2 jt. Latihan: porsi downtime (kunci: ~32,8%).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 2-4.</p>
  <h4>Keterkaitan</h4><p>Latihan dasar wajib. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Skor Kekritisan & Risiko Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan 3 aset berdasar R_tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengurutan prioritas objektif.</p>
  <h4>Poin bahasan</h4><p>A (4x10 jt), B (1x80 jt), C (0,5x40 jt).</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung R_tahunan = f x C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>R(B)=80 > R(A)=40 > R(C)=20 jt/th. Latihan: urutan prioritas finansial (kunci: B, A, C).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 5.</p>
  <h4>Keterkaitan</h4><p>Penguatan peringkat risiko. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: BCR dan Payback</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua opsi proyek peningkatan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih proyek paling efisien modal.</p>
  <h4>Poin bahasan</h4><p>Opsi 1: biaya 15, hemat 60. Opsi 2: biaya 40, hemat 80.</p>
  <h4>Definisi &amp; notasi</h4><p>BCR = Manfaat/Biaya; Payback = Biaya/Manfaat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi payback ke bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Opsi 1: BCR 4,0, payback 3 bln. Opsi 2: BCR 2,0, payback 6 bln. Latihan: opsi lebih efisien (kunci: Opsi 1).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 6.</p>
  <h4>Keterkaitan</h4><p>Keputusan cepat anggaran. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Repair vs Replace & Lead Time</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pilihan termurah termasuk waktu tunggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan memasukkan biaya tunggu.</p>
  <h4>Poin bahasan</h4><p>Perbaiki 10 jt (6 hr); Baru 22 jt (1 hr); henti 3 jt/hr.</p>
  <h4>Definisi &amp; notasi</h4><p>Total = harga + (hr x 3 jt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan langsung kedua total.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbaiki Rp 28 jt vs Baru Rp 25 jt. Latihan: opsi lebih hemat (kunci: ganti baru, hemat Rp 3 jt).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 7.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata procurement. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Uji Sensitivitas ±30%</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelayakan saat asumsi downtime turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengujian ketangguhan keputusan.</p>
  <h4>Poin bahasan</h4><p>Biaya 20 jt, hemat dasar 50 jt/th.</p>
  <h4>Definisi &amp; notasi</h4><p>Skenario rendah 70% x 50 = Rp 35 jt/th.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek BCR dan payback skenario rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>BCR 1,75 dan payback 6,9 bln (tetap layak). Latihan: hemat minimum agar payback 1 th (kunci: Rp 20 jt/th).</p>
  <h4>Batas Cakupan</h4><p>Menguji Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Menutup blok latihan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Template Praktis Lembar Kerja</h2></summary>
<p><strong>Catatan:</strong> Struktur tabel siap pakai di spreadsheet pabrik.</p>
  <details>
  <summary><h3>A. Template 1: Biaya Satu Kejadian</h3></summary>
  <p><strong>Catatan:</strong> Kolom input baku langsung, downtime, mutu, denda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempercepat rekap di bawah 10 menit.</p>
  <h4>Poin bahasan</h4><p>Sel input warna jelas dan rumus terkunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris otomatis menjumlah C_total dan %.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan bersama kode ISO Buku 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Template 10 baris cukup untuk pompa, motor, dan gearbox. Latihan: 2 angka wajib per baris (kunci: rupiah dan label estimasi).</p>
  <h4>Batas Cakupan</h4><p>Format digital di luar ERP.</p>
  <h4>Keterkaitan</h4><p>Alat bantu praktis. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Template 2: Matriks Kekritisan Bad Actors</h3></summary>
  <p><strong>Catatan:</strong> Tabel daftar aset urut otomatis berdasarkan R_tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga daftar prioritas mutakhir tiap bulan.</p>
  <h4>Poin bahasan</h4><p>Aset, f/th, C_total, R_tahunan, P, K, zona.</p>
  <h4>Definisi &amp; notasi</h4><p>Sorot otomatis zona Merah (C >= 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau 5 baris teratas di rapat bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu lembar menggantikan puluhan laporan terpisah. Latihan: indikator otomatis zona Merah (kunci: P x K >= 15).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Bab 5 dan 9.</p>
  <h4>Keterkaitan</h4><p>Alat kelola rapat keandalan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Template 3: Evaluasi Biaya-Manfaat</h3></summary>
  <p><strong>Catatan:</strong> Formulir perbandingan Opsi 0, 1, dan 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menstandarkan proposal anggaran perawatan.</p>
  <h4>Poin bahasan</h4><p>Investasi, manfaat/th, BCR, payback (bln), K3.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan satu angka payback terhitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan ruang catatan asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Format seragam mempercepat tinjauan direksi. Latihan: kolom kunci kelayakan cepat (kunci: BCR dan payback).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Bab 6 dan 12.</p>
  <h4>Keterkaitan</h4><p>Standar presentasi rapi. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Template 4: Keputusan Repair vs Replace</h3></summary>
  <p><strong>Catatan:</strong> Matriks dua kolom termasuk lead time dan umur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengambil keputusan cepat saat rusak mendadak.</p>
  <h4>Poin bahasan</h4><p>Harga, lead time, downtime, total awal, umur, biaya/th.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan biaya/th dan total awal bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan untuk evaluasi kinerja komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Memungkinkan supervisor membuat keputusan rasional akhir pekan. Latihan: fungsi kolom umur pakai (kunci: membandingkan nilai jangka panjang secara adil).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan lapangan. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>E. Perawatan Berkala Database Biaya</h3></summary>
  <p><strong>Catatan:</strong> Menjaga template tetap akurat sepanjang tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari tarif usang upah atau margin lama.</p>
  <h4>Poin bahasan</h4><p>Perbarui upah, margin, dan harga spare part tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tandai tanggal revisi di atas lembar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan cadangan bulanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tarif mutakhir menjaga proyeksi penghematan tetap realistis. Latihan: frekuensi segar tarif margin (kunci: minimal setahun sekali).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16.</p>
  <h4>Keterkaitan</h4><p>Disiplin jangka panjang. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Peran Ekonomi dalam Budaya Keandalan</h2></summary>
<p><strong>Catatan:</strong> Mengubah perawatan dari pusat biaya menjadi penjaga nilai.</p>
  <details>
  <summary><h3>A. Pergeseran ke Value Driver</h3></summary>
  <p><strong>Catatan:</strong> Penghematan downtime mengangkat nilai tim teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan nilai pemeliharaan dengan angka.</p>
  <h4>Poin bahasan</h4><p>Tiap jam henti dicegah adalah margin diselamatkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rekam penghematan kuartalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagikan keberhasilan kecil dalam rupiah.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti hemat Rp 300 jt/th memudahkan pengajuan alat ukur PdM. Latihan: cara terbaik menunjukkan nilai perawatan (kunci: laporkan margin downtime dicegah).</p>
  <h4>Batas Cakupan</h4><p>Perspektif strategis buku ini.</p>
  <h4>Keterkaitan</h4><p>Pemberdayaan insinyur keandalan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Menyatukan Teknik, Produksi, dan Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Bahasa angka yang sama dalam rapat lintas tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan gesekan target produksi vs PM.</p>
  <h4>Poin bahasan</h4><p>Produksi paham PM; teknik paham margin; keuangan paham BCR.</p>
  <h4>Definisi &amp; notasi</h4><p>Pakai satu sumber data log bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat Bad Actors bersama tiap bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kolaborasi memangkas waktu persetujuan proyek dari 2 bulan ke 1 minggu. Latihan: bahasa bersama ketiga tim (kunci: risiko tahunan dan payback/BCR).</p>
  <h4>Batas Cakupan</h4><p>Manajemen perubahan organisasi.</p>
  <h4>Keterkaitan</h4><p>Kunci eksekusi sukses. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>C. Tolok Ukur Keberhasilan 12 Bulan</h3></summary>
  <p><strong>Catatan:</strong> Tiga tolok ukur memantau penurunan biaya gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi tren secara jujur.</p>
  <h4>Poin bahasan</h4><p>Jam henti tak terencana, lembur darurat, realisasi payback.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan terhadap baseline 12 bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui Bad Actors saat masalah #1 tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Fokus bergeser ke masalah berikutnya agar perbaikan kontinu. Latihan: kapan fokus pindah dari aset lama (kunci: saat risiko stabil di zona aman).</p>
  <h4>Batas Cakupan</h4><p>Kaitkan ke Bab 11E.</p>
  <h4>Keterkaitan</h4><p>Penguatan siklus PDCA. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>D. Keseimbangan K3, Kualitas, dan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Rupiah bukan satu-satunya penentu keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegakkan etika bahwa keselamatan selalu pertama.</p>
  <h4>Poin bahasan</h4><p>Risiko fatal dan pencemaran berat tidak ditawar BCR.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan skor K = 5 wajib untuk bahaya serius.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan alasan bila proyek dipilih demi K3.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbaikan pelindung poros wajib segera meski tanpa payback terukur. Latihan: prioritas tertinggi bila K3 bentrok BCR (kunci: keselamatan/K3).</p>
  <h4>Batas Cakupan</h4><p>Etika rekayasa dasar.</p>
  <h4>Keterkaitan</h4><p>Penegasan Bab 4D. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>E. Tiga Langkah Pertama Besok Pagi</h3></summary>
  <p><strong>Catatan:</strong> Aksi langsung pembaca di pabrik masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendorong penerapan nyata pasca Buku 17.</p>
  <h4>Poin bahasan</h4><p>1) Hitung C_total 1 insiden; 2) Urutkan Top 5; 3) Ajukan 1 proposal 1 halaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai kecil dari data hari ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai template Bab 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Proposal kecil ber-payback 2 bln membangun momentum budaya keandalan. Latihan: aksi pertama paling praktis (kunci: hitung C_total satu kejadian gagal terbaru).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok strategis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sintesis Bab 18. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis dan Transisi Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Merangkum Buku 17 dan memetakan jalan ke Buku 43.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu Ekonomi Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Alur lengkap dari insiden hingga keputusan perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat benang merah Bab 1 sampai Bab 17.</p>
  <h4>Poin bahasan</h4><p>C_total -> Risiko -> Pareto -> BCR/Payback -> Repair vs Replace -> Proposal.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpan alur ringkas bersama template Bab 16.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh alat mengarah ke keputusan paling tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Data fisik Buku 15-16 diubah menjadi prioritas anggaran terukur. Latihan: urutan 3 langkah utama (kunci: hitung C_total, peringkat risiko, BCR/payback).</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah teori baru.</p>
  <h4>Keterkaitan</h4><p>Sintesis Buku 17. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Buku 43: Life-Cycle Cost</h3></summary>
  <p><strong>Catatan:</strong> Kapan biaya gagal berkembang jadi evaluasi pembelian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami batas terhadap siklus hidup penuh.</p>
  <h4>Poin bahasan</h4><p>Buku 17: kegagalan aset ada; Buku 43: pengadaan dan pensiun aset baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai rugi gagal menjadi salah satu input LCC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk Buku 43 saat merencanakan mesin baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Memilih merek pompa awet dan hemat listrik memakai LCC Buku 43. Latihan: buku pembahas LCC aset baru (kunci: Buku 43).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Integrasi cabang Rekayasa Terapan. Sumber: Miller dkk. (2021), ASM Handbook Vol. 11.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Rumpun Teknik Keandalan</h3></summary>
  <p><strong>Catatan:</strong> Analisis statistik umur dan sistem di atas data biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kelanjutan studi Weibull dan RCM.</p>
  <h4>Poin bahasan</h4><p>Buku 17: frekuensi sederhana; Teknik Keandalan: distribusi statistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungkan peluang dengan C_total untuk optimasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat rapi tanggal gagal untuk analisis Weibull.</p>
  <h4>Contoh &amp; latihan</h4><p>Template Buku 17 menjadi bahan baku siap pakai bagi Teknik Keandalan. Latihan: rumpun pembahas statistik keandalan (kunci: Teknik Keandalan).</p>
  <h4>Batas Cakupan</h4><p>Sesuai Batas Cakupan.</p>
  <h4>Keterkaitan</h4><p>Peta belajar lintas rumpun. Sumber: Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Rangkaian Buku 15, 16, dan 17</h3></summary>
  <p><strong>Catatan:</strong> Tiga buku saling mengunci dalam praktik analisis kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kesatuan bukti fisik sampai keputusan.</p>
  <h4>Poin bahasan</h4><p>Buku 15: bukti patah. Buku 16: diagnosis. Buku 17: biaya & prioritas.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga langkah berjalan berurutan di tiap insiden.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadikan standar kerja tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Gearbox patah: jaga bukti (15), diagnosis ISO (16), prioritas BCR (17). Latihan: urutan peran ketiga buku (kunci: bukti -> diagnosis -> prioritas ekonomi).</p>
  <h4>Batas Cakupan</h4><p>Menutup estafet tiga buku.</p>
  <h4>Keterkaitan</h4><p>Sintesis lintas putaran 1-3. Sumber: Miller dkk. (2021); Wulpi &amp; Miller (2013).</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kesiapan Pembaca Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi akhir penguasaan ekonomi kegagalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan siap menyusun proposal perbaikan.</p>
  <h4>Poin bahasan</h4><p>Kuasai C_total, margin, kekritisan, BCR/payback, repair vs replace.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaga kejujuran asumsi, margin, dan prioritas K3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Praktikkan segera pada satu insiden nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembaca mampu mempresentasikan kasus satu halaman lengkap payback. Latihan: 2 kesalahan wajib dihindari (kunci: omzet kotor dan sunk cost).</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 17 secara tuntas.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Buku 17. Sumber: Miller dkk. (2021); Wulpi &amp; Miller (2013).</p>
  </details>
</details>


<h2>Daftar Pustaka Utama</h2>
<ol>
  <li><strong>Miller, B. A., Shipley, R. J., Parrington, R. J., &amp; Dennies, D. P. (Eds.). (2021).</strong> <em>ASM Handbook, Volume 11: Failure Analysis and Prevention</em>. Materials Park, OH: ASM International. ISBN <code>978-1-62708-295-2</code>. <a href="https://dl.asminternational.org/handbooks/edited-volume/139/chapter/2413488/Preface">https://dl.asminternational.org/handbooks/edited-volume/139/chapter/2413488/Preface</a></li>
  <li><strong>Wulpi, D. J., &amp; Miller, B. A. (Ed.). (2013).</strong> <em>Understanding How Components Fail</em> (3rd ed.). Materials Park, OH: ASM International. ISBN <code>978-1-62708-014-9</code>. <a href="https://dl.asminternational.org/technical-books/monograph/98/Understanding-How-Components-Fail">https://dl.asminternational.org/technical-books/monograph/98/Understanding-How-Components-Fail</a></li>
</ol>
