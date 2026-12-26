<h1>Menghitung ROI PDM: Program Monitoring dari Nol</h1>

<h2>Daftar Bab Buku 41</h2>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 05. Rekayasa Terapan dan Keandalan | Rumpun Perawatan Prediktif dan Condition Monitoring | Blueprint Buku 41.md</p>
<p><strong>Batas Cakupan:</strong> Business case PDM: justifikasi ekonomi (avoided downtime, secondary damage avoided, spare optimization); pemilihan pilot; KPI program (alarm-to-accident ratio, P–F interval); staffing dan training; contoh pabrik semen/kertas/pupuk; scaling plant-wide; integrasi ke program reliability (→ Buku 09). Biaya kegagalan ada di Buku 17, LCC/TCO di Buku 43, dan kelayakan proyek energi di Buku 59; di sini business case program PDM. TIDAK membahas analisis keuangan mendetail (milik bidang 01 MATEMATIKA — rumpun Matematika Keuangan), tidak membahas manajemen program RCM/keandalan (milik Buku 22 dan rumpun Teknik Keandalan), dan tidak membahas audit K3 (milik rumpun K3 dan Ergonomi Industri).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> ISO 17359:2018. <em>Condition monitoring and diagnostics of machines &mdash; General guidelines</em> (analisis biaya&ndash;manfaat, audit kekritisan, dan pemilihan metode monitoring).</li>
  <li><strong>[S2]</strong> Mobley, R. K. (2002). <em>An Introduction to Predictive Maintenance</em> (2nd ed.). Butterworth-Heinemann, ISBN <code>978-0-7506-7531-4</code> (manfaat ekonomi, *secondary damage*, dan dampak program PdM).</li>
  <li><strong>[S3]</strong> Society for Maintenance &amp; Reliability Professionals (SMRP). (2024). <em>SMRP Best Practices Metrics &amp; Body of Knowledge (BoK) &mdash; Pilar 5: Work Management</em> (<code>smrp.org</code>).</li>
  <li><strong>[S4]</strong> ISO 13374-1:2003 &amp; ISO 20816-3:2022 (kerangka pemrosesan data dan evaluasi mesin industri sebagai pijakan teknis *business case* program CM).</li>
</ul>

<details>
<summary><h2>Bab 1: Mengapa Program PdM Membutuhkan Business Case yang Jujur</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan manfaat teknis keandalan ke bahasa anggaran yang dipercaya direksi.</p>
  <details>
  <summary><h3>A. Menjembatani Bahasa Engineer dan Bahasa Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah istilah vibrasi dan <em>P–F</em> menjadi <em>downtime</em>, kas keluar, dan risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 1 persamaan ROI sederhana program PdM untuk rapat manajemen [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Proposal pengadaan sensor sering ditolak bukan karena teknologinya lemah, melainkan karena proposal hanya menyebut 'fitur FFT' tanpa menghitung pengembalian dana [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{ROI\%} = (B_{\text{bersih}} / C_{\text{investasi}}) \times 100\%$; $B_{\text{bersih}} = B_{\text{total}} - C_{\text{OPEX}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan angka <em>downtime</em> konservatif dari log 12 bulan terakhir, bukan klaim brosur vendor [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investasi awal Rp 400 juta dengan manfaat bersih tahunan Rp 600 juta menghasilkan $\text{ROI} = (600/400) \times 100\% = 150\%$ [S4]. Latihan: hitung ROI bila investasi Rp 500 juta dan manfaat bersih Rp 350 juta/tahun (jawaban: $70\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas akuntansi korporat atau matematika keuangan lanjutan (Bidang 01 Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan TCO instrumen Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip angka penghematan brosur 'hingga 50%' tanpa data <em>baseline</em> pabrik sendiri.</p>
  </details>
  <details>
  <summary><h3>B. Memetakan Empat Sumber Nilai Ekonomi PdM</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan manfaat ke dalam pos keras (<em>hard savings</em>) dan lunak (<em>soft savings</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan penghematan kas langsung dari efisiensi tidak langsung [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Empat sumber nilai: (1) <strong>Avoided downtime</strong> (output terjaga), (2) <strong>Secondary damage avoided</strong> (kerusakan berantai dicegah), (3) <strong>Labor &amp; PM efficiency</strong> (pangkas lembur/PM berlebih), dan (4) <strong>Spare parts optimization</strong> [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi <em>hard savings</em> $= (B_{\text{keras}} / B_{\text{total}}) \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan <em>hard savings</em> yang mudah diaudit keuangan agar proposal sulit dibantah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Total manfaat Rp 800 juta terdiri dari <em>downtime</em> dicegah Rp 500 juta, kerusakan sekunder Rp 150 juta, lembur Rp 100 juta, dan stok Rp 50 juta (seluruhnya terukur; porsi <em>downtime</em> $= 62{,}5\%$) [S4]. Latihan: hitung porsi kerusakan sekunder terhadap total Rp 800 juta (jawaban: $18{,}75\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menghitung biaya modal (WACC) penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar penyusunan Bab 2–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggelembungkan nilai ROI dengan memasukkan klaim moral kerja tanpa angka pendukung.</p>
  </details>
  <details>
  <summary><h3>C. Menyiapkan Baseline 12 Bulan Sebelum Menghitung ROI</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan bukti kerugian reaktif sebelum program monitoring dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio biaya darurat terhadap total biaya perawatan tahunan [S2, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sesuai ISO 17359:2018, langkah awal program CM adalah audit kekritisan dan biaya kegagalan masa lalu [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio reaktif $= C_{\text{CM-EMG}} / C_{\text{total\_maint}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil minimal 12 bulan riwayat WO darurat agar variasi musiman tertangkap penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari anggaran perawatan Rp 2,0 miliar, sebanyak Rp 1,1 miliar habis untuk perbaikan darurat ($55\%$) [S3]. Latihan: bila Rp 900 juta dari Rp 1,8 miliar adalah biaya darurat, hitung rasio reaktifnya (jawaban: $50\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Rincian analisis biaya kegagalan per mode merujuk pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai proyek tanpa pernah mengunci angka <em>baseline</em> sehingga hasil tahun depan tak bisa dibuktikan.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Minimal Program PdM yang Layak Secara Ekonomi</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui kapan aset cukup <em>Run-to-Failure</em> ketimbang dipantau mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio nilai aset/risiko terhadap biaya monitoring tahunan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Monitoring prediktif hanya masuk akal bila kerugian tahunan yang berisiko dicegah jauh melampaui biaya rutin pengumpulan dan analisis data [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kelayakan dasar: $\text{Risiko Dicegah} \ge 2 \times C_{\text{PdM\_tahunan}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kecualikan aset murah dengan cadangan melimpah dari daftar <em>business case</em> awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pompa pendingin utama berisiko Rp 300 juta/tahun dipantau dengan biaya Rp 50 juta/tahun (rasio $6{,}0\times$, sangat layak) [S1]. Latihan: apakah motor kipas kecil berisiko Rp 15 juta/tahun layak dipantau seharga Rp 20 juta/tahun? (jawaban: rasio $0{,}75\times$; tidak layak, cukup RTF/PM ringan).</p>
  <h4>Batas cakupan</h4>
  <p>Aset K3/lingkungan tunduk pada aturan keselamatan wajib, bukan rasio biaya murni.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan prinsip ISO 17359 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh pompa air toilet dan kipas ruang arsip ke proposal PdM.</p>
  </details>
  <details>
  <summary><h3>E. Menangani Ketidakpastian Estimasi dengan Skenario Konservatif</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 3 skenario (Pesimis, Dasar, Optimis) agar manajemen yakin terhadap batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>payback period</em> pada skenario konservatif (<em>downside</em>) [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Jika proyek tetap untung pada skenario Pesimis (hanya 50% target manfaat tercapai), persetujuan anggaran jauh lebih mudah didapat [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Payback (bulan)} = (C_{\text{CAPEX}} / B_{\text{bersih/tahun}}) \times 12$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skenario <strong>Dasar</strong> atau <strong>Konservatif</strong> sebagai angka utama di halaman depan proposal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>CAPEX Rp 360 juta; skenario Dasar (Rp 360 juta/thn $\to 12$ bulan), Konservatif (Rp 180 juta/thn $\to 24$ bulan), Optimis (Rp 540 juta/thn $\to 8$ bulan) [S4]. Latihan: hitung <em>payback</em> dalam bulan bila CAPEX Rp 300 juta dan manfaat konservatif Rp 200 juta/tahun (jawaban: $18$ bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan pemodelan Monte Carlo penuh (di luar cakupan buku).</p>
  <h4>Keterkaitan</h4>
  <p>Panduan presentasi direksi Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan skenario terbaik (<em>best-case</em>) sehingga kredibilitas tim jatuh saat realisasi meleset sedikit.</p>
  </details>
  <details>
  <summary><h3>F. Peta Buku 41 dan Batas Cakupan terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 41 sebagai penutup bisnis dari rumpun <em>Condition Monitoring</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fokus Buku 41 terhadap Buku 17, 22, 40, 43, dan 59.</p>
  <h4>Poin bahasan</h4>
  <p>Buku 41 fokus pada <strong>business case program PdM</strong> (<em>pilot</em>, ROI, KPI, <em>staffing</em>, <em>scaling</em>); biaya kegagalan rinci ada di Buku 17, LCC/TCO aset di Buku 43, efisiensi energi di Buku 59, dan instrumen di Buku 40.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi porsi: 4 pilar analisis (<em>ekonomi, pilot, organisasi, scaling</em>) masing-masing $25\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk Buku 39 untuk data kualitas alarm dan Buku 40 untuk angka biaya pengadaan sensor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari total 18 bab Buku 41, 4 bab fokus hitung ekonomi ($22{,}2\%$), 4 bab <em>pilot</em> &amp; KPI, 5 bab <em>staffing</em>/kasus industri, dan 5 bab <em>scaling</em>/templat [S1]. Latihan: jika 1 tim menyiapkan proposal dalam 12 hari dan memberi porsi $25\%$ ke hitungan ekonomi, berapa hari dialokasikan? (jawaban: $3$ hari).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas audit K3 (rumpun K3) atau RCM teoretis (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kohesi seluruh seri Teknik Mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh rumus vibrasi atau spesifikasi sensor di dalam dokumen <em>business case</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menghitung Biaya Downtime dan Kerusakan Sekunder</h2></summary>
<p><strong>Catatan:</strong> Menghitung angka kerugian riil per jam henti mesin dengan formula konservatif yang dapat diaudit.</p>
  <details>
  <summary><h3>A. Menghitung Nilai Kerugian Downtime per Jam (Lost Margin)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kehilangan <em>revenue</em> kotor dari <em>lost contribution margin</em> bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kerugian produksi per jam secara jujur dan konservatif [S2, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan memakai harga jual kotor tanpa dikurangi biaya bahan baku yang tidak terpakai saat mesin berhenti. Keuangan hanya menerima <strong>lost margin</strong> (margin kontribusi hilang) [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{dt/jam}} = Q_{\text{jam}} \times (P_{\text{jual}} - C_{\text{variabel}})$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan langsung angka margin per ton/unit kepada tim keuangan/akuntansi biaya pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lini memproduksi 10 ton/jam, harga Rp 5 juta/ton, biaya variabel Rp 3 juta/ton $\to C_{\text{dt/jam}} = 10 \times 2 = \text{Rp } 20\text{ juta/jam}$ [S3]. Latihan: hitung kerugian 4 jam henti jika produksi 5 ton/jam dengan margin Rp 3 juta/ton (jawaban: Rp 60 juta).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup <em>penalty</em> kontrak pelanggan bila ada di klausul komersial khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan perhitungan <em>avoided downtime</em> Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung biaya <em>downtime</em> memakai omzet kotor sehingga angka terlalu tinggi dan ditolak CFO.</p>
  </details>
  <details>
  <summary><h3>B. Memperhitungkan Peluang Terjadi dan Faktor Penangkapan PdM</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi kerugian per kejadian menjadi penghematan tahunan yang realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Avoided Downtime Value</em> menggunakan peluang sukses deteksi [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tidak 100% <em>trip</em> bisa dicegah oleh PdM. Kalikan kerugian tahunan dengan <strong>faktor penangkapan (<em>capture rate</em>)</strong> yang realistis (misal $60\text{–}80\%$ untuk mode yang cocok dipantau).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{dt}} = H_{\text{dt\_tahunan}} \times C_{\text{dt/jam}} \times f_{\text{tangkap}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hanya mode kegagalan yang benar-benar terpantau sensor (misal bantalan/kopling), bukan mati listrik PLN.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Riwayat henti mekanis $40\text{ jam/tahun}$ @Rp 15 juta/jam dengan $f_{\text{tangkap}} = 60\%$ $\to B_{\text{dt}} = 40 \times 15 \times 0{,}60 = \text{Rp } 360\text{ juta/tahun}$ [S4]. Latihan: hitung $B_{\text{dt}}$ untuk $30\text{ jam}$ @Rp 20 juta/jam dan $f_{\text{tangkap}} = 50\%$ (jawaban: Rp 300 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak berlaku pada aset yang punya cadangan <em>standby</em> sehat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi komponen utama ROI Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim PdM mampu menghapus $100\%$ seluruh <em>downtime</em> pabrik.</p>
  </details>
  <details>
  <summary><h3>C. Secondary Damage Avoided (Mencegah Kerusakan Berantai)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih biaya perbaikan terencana dini dibanding <em>overhaul</em> parah saat macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>multiplier</em> penghematan perbaikan dini vs darurat [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Bantalan pompa seharga Rp 5 juta yang terdeteksi dini cukup diganti pada stop terencana; jika dibiarkan macet, poros patah, <em>impeler</em> hancur, dan <em>casing</em> retak hingga menelan biaya Rp 60 juta [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{sekunder}} = N_{\text{cegah}} \times (C_{\text{darurat}} - C_{\text{terencana}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik contoh biaya 3 WO perbaikan parah tahun lalu sebagai bukti nyata di lampiran proposal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 4 kejadian bantalan dicegah per tahun dengan biaya darurat Rp 50 juta vs terencana Rp 10 juta $\to B_{\text{sekunder}} = 4 \times 40 = \text{Rp } 160\text{ juta/tahun}$ [S4]. Latihan: hitung $B_{\text{sekunder}}$ untuk 5 kejadian @darurat Rp 35 juta dan terencana Rp 15 juta (jawaban: Rp 100 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup biaya klaim asuransi.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah kekuatan <em>business case</em> pada aset dengan cadangan <em>standby</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penghematan kerusakan sekunder ketika aset memiliki pompa cadangan.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Efisiensi Tenaga Kerja dan Pemangkasan PM Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Menilai penghematan lembur darurat serta penghapusan bongkar-pasang terjadwal yang tak perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai rupiah penghematan jam lembur dan <em>wrench time</em> [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Kerja darurat malam hari biasanya menelan tarif lembur $1{,}5\text{–}2{,}0\times$ tarif reguler dan waktu tunggu suku cadang yang panjang [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{kerja}} = (H_{\text{lembur\_lama}} - H_{\text{lembur\_baru}}) \times C_{\text{lembur/jam}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tarif aktual biaya tenaga kerja internal termasuk lembur dari bagian SDM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lembur darurat turun dari $400$ menjadi $150\text{ jam/tahun}$ @Rp 200.000/jam $\to B_{\text{kerja}} = 250 \times 200.000 = \text{Rp } 50\text{ juta/tahun}$ [S4]. Latihan: hitung penghematan jika jam lembur turun 180 jam @Rp 150.000/jam (jawaban: Rp 27 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas PHK; penghematan berfokus pada lembur &amp; produktivitas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan hasil RCM Buku 31 ke Buku 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim gaji pokok teknisi tetap sebagai 'penghematan kas' padahal orangnya tetap bekerja.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Dampak Kualitas Produk dan Energi (Tambahan)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan kerugian produk cacat (<em>scrap</em>) akibat getaran berlebih atau kebocoran energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya <em>scrap</em> atau energi terbuang yang dapat ditekan [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Mesin giling atau <em>blower</em> bergetar buruk dapat menurunkan mutu produk atau memboroskan daya listrik akibat gesekan bantalan dan kebocoran udara tekan [S2].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{energi}} = \Delta P_{\text{kW}} \times H_{\text{thn}} \times C_{\text{kWh}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan hanya jika terukur nyata di area <em>pilot</em> agar tidak dianggap spekulasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menurunkan daya terbuang akibat kebocoran &amp; <em>misalignment</em> sebesar $5\text{ kW}$ selama $8.000\text{ jam}$ @Rp 1.500/kWh menghemat Rp 60 juta/tahun [S4]. Latihan: hitung penghematan jika <em>scrap</em> turun 2 ton/bulan @Rp 4 juta/ton dalam setahun (jawaban: Rp 96 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Kelayakan proyek energi penuh berada di Buku 59.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta manfaat total Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim penghematan energi listrik 20% tanpa alat ukur daya <em>baseline</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Optimalisasi Suku Cadang dan Biaya Inventaris</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan peringatan dini PdM dengan penurunan pembelian ekspres (<em>expedite</em>) dan penumpukan stok mati.</p>
  <details>
  <summary><h3>A. Menekan Biaya Pembelian Ekspres (Air Freight / Emergency)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti pengiriman kilat mahal dengan pengadaan normal terencana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan selisih ongkos kirim dan harga beli darurat [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Ketika bantalan terdeteksi 4 minggu sebelum gagal, tim logistik cukup memesan lewat pengiriman reguler tanpa membayar biaya <em>air freight</em> atau premi pemasok darurat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{ekspres}} = N_{\text{kasus}} \times (C_{\text{kirim\_kilat}} - C_{\text{normal}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik data PO darurat 12 bulan terakhir dari sistem ERP gudang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Enam pesanan impor kilat/tahun @Rp 18 juta dibanding reguler Rp 3 juta menghemat $6 \times 15 = \text{Rp } 90\text{ juta/tahun}$ [S4]. Latihan: hitung penghematan untuk 4 pesanan darurat dengan selisih Rp 12 juta/pesanan (jawaban: Rp 48 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>supply chain</em> global penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi manfaat Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan selisih harga <em>rush order</em> pada perhitungan ROI.</p>
  </details>
  <details>
  <summary><h3>B. Mengurangi Safety Stock Berlebih pada Aset Terpantau</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tingkat modal tertahan di gudang saat <em>P–F interval</em> melebihi <em>lead time</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan <em>carrying cost</em> persediaan gudang tahunan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Bila <em>P–F interval</em> 8 minggu sedangkan <em>lead time</em> lokal hanya 2 minggu, gudang tidak perlu menyimpan stok ganda untuk setiap mesin kembar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{stok}} = \Delta\text{Nilai Stok} \times r_{\text{carrying}}$ (umumnya $r = 15\text{–}25\%$/tahun) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan stok secara bertahap setelah 6–12 bulan akurasi deteksi PdM terbukti stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengurangi stok mati Rp 400 juta dengan <em>carrying cost</em> $20\%$/tahun membebaskan Rp 80 juta/tahun [S3]. Latihan: hitung penghematan tahunan jika stok turun Rp 250 juta pada <em>carrying cost</em> $18\%$ (jawaban: Rp 45 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Aturan stok suku cadang rinci berada di Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keseimbangan kas dan risiko <em>stock-out</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengosongkan seluruh stok bantalan kritis di bulan pertama program PdM.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Rasio Perputaran Suku Cadang Kritis</h3></summary>
  <p><strong>Catatan:</strong> Memantau kesehatan modal gudang setelah program PdM berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>inventory turnover</em> suku cadang perawatan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pergerakan suku cadang yang terprediksi meningkatkan rasio perputaran (<em>turnover</em>) dan menekan risiko barang kedaluwarsa (misal gemuk &amp; segel karet).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Turnover} = \text{Pemakaian Tahunan} / \text{Rata-rata Nilai Stok}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak terpisah antara stok asuransi (<em>insurance spares</em>) dan stok habis pakai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemakaian Rp 600 juta/tahun pada stok rata-rata Rp 300 juta memberi <em>turnover</em> $2{,}0\times$/tahun [S3]. Latihan: hitung <em>turnover</em> jika pemakaian Rp 450 juta dan stok rata-rata Rp 300 juta (jawaban: $1{,}5\times$/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan audit akuntansi fisik gudang.</p>
  <h4>Keterkaitan</h4>
  <p>KPI pendukung di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur <em>insurance spares</em> turbin dengan baut habis pakai dalam satu rata-rata.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Risiko Stock-Out vs Biaya Simpan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penghematan gudang tidak berujung henti pabrik lebih mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ekspektasi biaya <em>stock-out</em> terhadap biaya simpan tahunan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Satu unit bantalan impor <em>lead time</em> 12 minggu dengan <em>P–F</em> 4 minggu tetap wajib disimpan minimal 1 set di gudang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji simpan: $C_{\text{simpan}} &lt; P_{\text{gagal}} \times C_{\text{dt\_tunggu}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>lead time</em> riil aktual (bukan janji katalog vendor) dalam perhitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya simpan bantalan Rp 10 juta/tahun vs risiko henti menunggu impor Rp 120 juta ($P=0{,}3 \to$ risiko Rp 36 juta): tetap wajib simpan [S3]. Latihan: hitung risiko jika $P=0{,}1$ dan kerugian Rp 200 juta (jawaban: Rp 20 juta).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan prinsip <em>safety stock</em> Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Pengaman agar efisiensi tidak merusak keandalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan target potong stok 30% rata tanpa melihat <em>lead time</em> tiap item.</p>
  </details>
  <details>
  <summary><h3>E. Merekap Total Manfaat Ekonomi Sisi Gudang</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan penghematan <em>expedite</em> dan <em>carrying cost</em> ke lembar <em>business case</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan total manfaat inventaris tanpa <em>double counting</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pastikan tidak menghitung dua kali antara penghematan harga beli suku cadang darurat (Bab 2.C) dan premi <em>expedite</em> (Bab 3.A).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{inv}} = B_{\text{ekspres}} + B_{\text{stok}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang seluruh baris manfaat bersama staf pengadaan &amp; keuangan sebelum presentasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $B_{\text{ekspres}} =$ Rp 90 juta dan $B_{\text{stok}} =$ Rp 80 juta, total manfaat inventaris $=$ Rp 170 juta/tahun [S4]. Latihan: hitung total jika $B_{\text{ekspres}} =$ Rp 60 juta dan $B_{\text{stok}} =$ Rp 30 juta (jawaban: Rp 90 juta/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>discount factor</em> masa kini (dibahas di Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung model finansial Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan penghematan <em>downtime</em> dan <em>revenue</em> sekaligus secara ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menyusun Struktur Biaya Program PdM (CAPEX &amp; OPEX)</h2></summary>
<p><strong>Catatan:</strong> Menghitung seluruh komponen biaya secara lengkap agar ROI bebas kejutan tersembunyi.</p>
  <details>
  <summary><h3>A. Biaya Awal (CAPEX): Instrumen, Software, dan Instalasi</h3></summary>
  <p><strong>Catatan:</strong> Mencatat belanja modal tahun ke-0 dengan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar belanja modal awal beserta porsi masing-masing [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Komponen CAPEX meliputi: alat ukur/sensor (Buku 40), lisensi/server perangkat lunak CM, biaya <em>mounting</em>/kabel/kotak sambung, serta instalasi dan <em>commissioning</em> awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{CAPEX}} = C_{\text{alat}} + C_{\text{software}} + C_{\text{pasang}} + C_{\text{latih\_awal}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisipkan cadangan tak terduga (<em>contingency</em>) sebesar $10\%$ pada estimasi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alat Rp 200 jt + <em>software</em> Rp 80 jt + pasang Rp 70 jt + latih Rp 50 jt = Rp 400 jt; ditambah <em>contingency</em> $10\%$ menjadi Rp 440 jt [S4]. Latihan: hitung total CAPEX dengan <em>contingency</em> $10\%$ bila jumlah awal Rp 300 jt (jawaban: Rp 330 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Harga pasar bervariasi; gunakan penawaran tertulis terbaru vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan TCO Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan biaya pemasangan kabel dan pelatihan awal dalam proposal anggaran.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Operasional Tahunan (OPEX): Staf, Kalibrasi, dan Kontrak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya berulang tahunan yang menjaga program tetap hidup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total OPEX tahunan program PdM [S4].</p>
  <h4>Poin bahasan</h4>
  <p>OPEX mencakup: alokasi waktu analis/teknisi rute, biaya kalibrasi berkala, pemeliharaan perangkat lunak tahunan, suku cadang kabel/baterai, serta biaya uji lab oli.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{OPEX}} = C_{\text{staf}} + C_{\text{kal}} + C_{\text{lisensi}} + C_{\text{lab}} + C_{\text{habis\_pakai}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan alokasi jam staf internal yang sudah digaji (<em>opportunity cost</em>) vs pengeluaran kas eksternal baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Staf (0,5 FTE) Rp 90 jt + kalibrasi Rp 20 jt + lisensi Rp 30 jt + lab oli Rp 40 jt = Rp 180 jt/tahun [S4]. Latihan: hitung total OPEX tahunan bila staf Rp 120 jt, kalibrasi Rp 15 jt, lisensi Rp 25 jt, dan lab Rp 20 jt (jawaban: Rp 180 jt/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>overhead</em> umum gedung pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Pengurang manfaat kotor di rumus ROI Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perangkat lunak CM dan kalibrasi gratis selamanya sesudah tahun pertama.</p>
  </details>
  <details>
  <summary><h3>C. Opsi Build In-House vs Outsource Kontrak Jasa PdM</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya membentuk tim internal terhadap menyewa konsultan rute bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung titik impas jumlah aset (<em>break-even</em>) antara <em>in-house</em> vs <em>outsource</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik kecil dengan sedikit mesin kritis sering lebih hemat menyewa jasa survei bulanan; pabrik besar dengan $&gt;50$ mesin kritis lebih efisien membangun tim internal sendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{impas}} = C_{\text{tetap\_inhouse}} / (c_{\text{outsource/unit}} - c_{\text{var\_inhouse/unit}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skema <em>hybrid</em>: <em>in-house</em> untuk rute dasar dan <em>outsource</em> untuk diagnostik spesialis tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila biaya tetap <em>in-house</em> Rp 240 jt/thn, biaya variabel Rp 1 jt/aset, dan jasa luar Rp 5 jt/aset $\to N_{\text{impas}} = 240/(5-1) = 60$ aset [S4]. Latihan: hitung $N_{\text{impas}}$ bila biaya tetap Rp 180 jt, variabel Rp 2 jt, dan jasa luar Rp 5 jt/aset (jawaban: $60$ aset).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas kontrak tenaga kerja alih daya hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Pertimbangan <em>staffing</em> Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membentuk tim 4 orang penuh untuk memantau hanya 15 pompa kecil.</p>
  </details>
  <details>
  <summary><h3>D. Biaya Pelatihan Berkelanjutan dan Sertifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menganggarkan peningkatan kompetensi agar alat tidak menganggur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase anggaran pelatihan terhadap total investasi awal [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Program PdM yang sukses biasanya menyisihkan <strong>10–15% dari CAPEX</strong> di tahun pertama untuk pelatihan praktik, sertifikasi analis dasar, dan pendampingan lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi latih $= C_{\text{latih}} / C_{\text{CAPEX}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan klausul pelatihan praktis langsung di atas mesin pabrik sendiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada CAPEX Rp 500 jt, anggaran pelatihan Rp 60 jt setara $12\%$ (dalam rentang sehat 10–15%) [S4]. Latihan: berapa rupiah anggaran latih ideal ($10\%$) untuk proyek CAPEX Rp 350 jt? (jawaban: Rp 35 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas sertifikasi profesi ISO 18436 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang kualitas personel Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus pos pelatihan saat penghematan anggaran akhir tahun.</p>
  </details>
  <details>
  <summary><h3>E. Menghindari Biaya Tersembunyi (Data Migration &amp; TI)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan waktu tim TI internal untuk integrasi jaringan dan server.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jam kerja integrasi TI dan biayanya pada tahap awal [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pengaturan <em>firewall</em>, integrasi <em>read-only</em> ke <em>historian</em>, dan <em>setup</em> CMMS membutuhkan koordinasi TI/otomasi selama puluhan jam kerja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{TI}} = H_{\text{TI}} \times c_{\text{jam\_TI}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Libatkan tim TI sejak rapat <em>kick-off</em> proyek agar jadwal tidak tertunda 2 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Integrasi memerlukan $60$ jam tim TI @Rp 250.000/jam $=$ Rp 15 jt [S4]. Latihan: hitung biaya bila butuh $80$ jam @Rp 200.000/jam (jawaban: Rp 16 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Aspek teknis keamanan siber dibahas di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap CAPEX Bab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sensor <em>wireless</em> langsung tampil di ERP tanpa konfigurasi TI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kalkulasi ROI, Payback, NPV, dan IRR Sederhana</h2></summary>
<p><strong>Catatan:</strong> Mengubah arus manfaat dan biaya menjadi metrik keputusan investasi standar manajemen.</p>
  <details>
  <summary><h3>A. Menghitung Arus Kas Bersih Tahunan (Net Annual Benefit)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel arus kas 5 tahun dari Tahun 0 hingga Tahun 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Net Annual Benefit</em> dan arus kas kumulatif [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pada Tahun 1, manfaat penuh jarang langsung tercapai $100\%$ (<em>ramp-up</em> biasanya $50\text{–}70\%$). Mulai Tahun 2–5 manfaat stabil $100\%$ setelah rute berjalan matang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{NCF}_t = B_t - C_{\text{OPEX},t}$ (dengan $\text{NCF}_0 = -C_{\text{CAPEX}}$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan tabel 5 tahun sederhana agar eksekutif melihat masa <em>ramp-up</em> yang realistis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $B_{\text{stabil}} =$ Rp 500 jt dan OPEX $=$ Rp 150 jt, maka $\text{NCF}_{2\text{–}5} =$ Rp 350 jt/thn; pada Tahun 1 (<em>ramp-up</em> $60\%$), $\text{NCF}_1 = 300 - 150 =$ Rp 150 jt [S4]. Latihan: hitung $\text{NCF}_1$ bila $B_{\text{stabil}} =$ Rp 400 jt, <em>ramp-up</em> $50\%$, dan OPEX Rp 120 jt (jawaban: Rp 80 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Mengabaikan pajak penghasilan badan untuk penyederhanaan awal rekayasa.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan NPV/Payback Bab 5.B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan 100% manfaat penuh langsung cair sejak hari ke-1.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Payback Period Kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui di bulan atau tahun keberapa modal awal kembali sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Simple Payback</em> dan <em>Cumulative Payback</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Banyak pabrik menetapkan ambang kelayakan <em>payback</em> proyek keandalan di kisaran <strong>12–24 bulan</strong> [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Payback} = \text{Tahun lengkap} + (|\text{Sisa negatif}| / \text{NCF}_{\text{berikutnya}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan <em>payback</em> kumulatif agar efek <em>ramp-up</em> Tahun 1 terhitung jujur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>CAPEX Rp 400 jt; NCF Tahun 1 = Rp 150 jt (sisa $-250$), Tahun 2 = Rp 350 jt $\to$ kembali di $1 + 250/350 \approx 1{,}71$ tahun ($20{,}6$ bulan) [S4]. Latihan: hitung <em>payback</em> jika CAPEX Rp 300 jt, NCF Thn 1 = Rp 100 jt, Thn 2 = Rp 250 jt (jawaban: $1 + 200/250 = 1{,}8$ tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan NPV bila arus kas melampaui 5 tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Angka terpenting pada slide ringkasan direksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>payback</em> tanpa mengurangkan biaya OPEX tahunan.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Net Present Value (NPV) Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan nilai waktu uang menggunakan tingkat diskonto (<em>discount rate</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung NPV 3–5 tahun untuk proyek PdM [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Uang Rp 100 juta 5 tahun lagi nilainya lebih kecil dari Rp 100 juta hari ini. Proyek layak secara ekonomi bila <strong>NPV &gt; 0</strong> [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{NPV} = -C_0 + \sum_{t=1}^{n} \text{NCF}_t / (1+r)^t$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tingkat diskonto acuan perusahaan (misal $r = 10\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>CAPEX Rp 300 jt, NCF Rp 150 jt/thn selama 3 tahun, $r = 10\%$: $\text{PV} = 136{,}4 + 124{,}0 + 112{,}7 = 373{,}1$ jt $\to \text{NPV} = +73{,}1$ jt ($&gt;0$, layak) [S4]. Latihan: hitung PV dari Rp 121 jt yang diterima pada akhir Tahun 2 pada $r = 10\%$ (jawaban: Rp 100 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Pemodelan keuangan pajak/inflasi rinci merujuk Bidang 01 Matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan validitas proposal pada CFO.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan arus kas 5 tahun mentah tanpa mendiskontonya.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan IRR dan Benefit-Cost Ratio (BCR)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metrik pembanding saat bersaing dengan proyek divisi lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung BCR sederhana dan menafsirkan ambang kelayakan [S4].</p>
  <h4>Poin bahasan</h4>
  <p><strong>BCR</strong> membandingkan total nilai kini manfaat terhadap total nilai kini biaya; <strong>BCR &gt; 1,0</strong> berarti menguntungkan (semakin tinggi semakin diprioritaskan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{BCR} = \text{PV}(\text{Manfaat}) / \text{PV}(\text{Biaya})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sandingkan NPV dan BCR saat membandingkan dua ukuran paket investasi berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika PV manfaat Rp 900 jt dan PV biaya total Rp 600 jt, maka $\text{BCR} = 900/600 = 1{,}50$ ($&gt;1{,}0$, layak) [S4]. Latihan: hitung BCR bila PV manfaat Rp 750 jt dan PV biaya Rp 500 jt (jawaban: $1{,}50$).</p>
  <h4>Batas cakupan</h4>
  <p>Untuk IRR eksak, gunakan fungsi spreadsheet `IRR()`.</p>
  <h4>Keterkaitan</h4>
  <p>Alat pembanding antar-proposal pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan persen ROI besar pada proyek kecil tanpa menyebut nilai rupiah NPV-nya.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Sensitivitas Tornado (Parameter Paling Berpengaruh)</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa kuat ROI bertahan bila asumsi meleset $\pm 20\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan manfaat bersih bila <em>capture rate</em> turun $20\%$ [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Keuangan hampir selalu bertanya: 'Bagaimana jika penghematan meleset turun 20%?' Tampilkan tabel uji sensitivitas 3 baris: biaya CAPEX, <em>downtime/jam</em>, dan <em>capture rate</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B = B_{\text{dasar}} \times (1 - s)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan mitigasi pelaksanaan pada variabel yang paling sensitif terhadap NPV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Manfaat Rp 500 jt turun $20\%$ menjadi Rp 400 jt; dikurangi OPEX Rp 150 jt masih tersisa Rp 250 jt/thn (tetap positif) [S4]. Latihan: jika manfaat Rp 300 jt turun $30\%$ lalu dikurangi OPEX Rp 150 jt, berapa sisa manfaat bersihnya? (jawaban: Rp 60 jt/thn).</p>
  <h4>Batas cakupan</h4>
  <p>Analisis stokastik kompleks di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan skeptis direksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka estimasi seakan-akan 100% pasti tanpa uji sensitivitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pemilihan dan Eksekusi Program Pilot PdM</h2></summary>
<p><strong>Catatan:</strong> Membuktikan ROI nyata pada satu area terbatas dalam 6 bulan sebelum belanja besar.</p>
  <details>
  <summary><h3>A. Menentukan Ukuran dan Kriteria Sistem Pilot</h3></summary>
  <p><strong>Catatan:</strong> Memilih 10–25 aset kritis agar hasil terasa namun risiko terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kandidat area <em>pilot</em> memakai skor 4 kriteria [S1, S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pilih area yang memiliki: (1) masalah <em>downtime</em> nyata, (2) akses aman, (3) dukungan penuh supervisor produksi, dan (4) batas jelas untuk pengukuran sebelum–sesudah [S1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total skor = Dampak + Dukungan + Akses + Keterukuran (maks 20) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari memilih aset Kelas C yang jarang rusak atau mesin tunggal yang mustahil diakses.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Area pompa utilitas + kompresor udara ($5+5+4+4 = 18/20$) unggul atas gudang pengemasan ($2+3+4+3 = 12/20$) [S1]. Latihan: hitung skor unit penggilingan semen (5, 4, 3, 5) (jawaban: $17/20$).</p>
  <h4>Batas cakupan</h4>
  <p>Integrasi studi kasus RCM penuh merujuk pada Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Tahap pembuktian sebelum <em>scaling</em> Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membeli ratusan sensor untuk seluruh pabrik tanpa proyek <em>pilot</em>.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Target Keberhasilan Pilot (Go / No-Go)</h3></summary>
  <p><strong>Catatan:</strong> Mengunci angka target terukur sebelum proyek dimulai agar evaluasi objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun 4 gerbang evaluasi numerik proyek <em>pilot</em> 6 bulan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Empat gerbang <em>Go/No-Go</em>: (1) kepatuhan jadwal rute $\ge 85\%$, (2) minimal 2 temuan kerusakan dini terverifikasi (<em>early win</em>), (3) <em>Precision</em> alarm $\ge 75\%$, dan (4) <em>downtime</em> tak terencana turun $\ge 20\%$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor <em>Go</em> $= N_{\text{gerbang\_lulus}} / 4 \times 100\%$ (lanjut ekspansi bila $\ge 75\%$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda tangani piagam <em>pilot</em> bersama Manajer Produksi dan Manajer Perawatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di akhir bulan ke-6, 4/4 gerbang lulus ($100\%$) $\to$ keputusan <strong>GO</strong> untuk ekspansi gelombang 2 [S3]. Latihan: bila baru 2 dari 4 gerbang lulus, berapa skornya dan apa keputusannya? (jawaban: $50\%$; perbaiki eksekusi sebelum ekspansi).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>project charter</em> umum korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin evaluasi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai sukses <em>pilot</em> hanya dari jumlah presentasi bulanan.</p>
  </details>
  <details>
  <summary><h3>C. Mendokumentasikan 'Early Win' Secara Terukur (Save Sheet)</h3></summary>
  <p><strong>Catatan:</strong> Mencatat setiap penyelamatan mesin sebagai bukti kas nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai rupiah satu lembar <em>Save Sheet</em> temuan dini [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setiap kali analisis menangkap bantalan/komponen bermasalah sebelum <em>breakdown</em>, buat 1 halaman <strong>Save Sheet</strong> berisi: foto sebelum/sesudah, tren/spektrum, biaya perbaikan aktual vs estimasi biaya darurat, dan jam <em>downtime</em> dicegah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai <em>Save</em> $= (H_{\text{cegah}} \times C_{\text{dt/jam}}) + (C_{\text{darurat}} - C_{\text{aktual}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minta tanda tangan verifikasi dari Supervisor Produksi agar angka dipercaya bagian keuangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penangkapan bantalan kipas menyelamatkan 12 jam (@Rp 15 jt) + selisih perbaikan Rp 25 jt $\to$ total <em>Save</em> $= 180 + 25 = \text{Rp } 205$ jt [S4]. Latihan: hitung nilai <em>Save</em> untuk 8 jam henti (@Rp 10 jt) dan selisih perbaikan Rp 15 jt (jawaban: Rp 95 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengklaim insiden tanpa bukti fisik komponen rusak.</p>
  <h4>Keterkaitan</h4>
  <p>Bahan utama laporan direksi Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbaiki bantalan yang terdeteksi dini tanpa pernah memotret atau mencatat nilainya.</p>
  </details>
  <details>
  <summary><h3>D. Jadwal 6 Bulan Pelaksanaan Pilot</h3></summary>
  <p><strong>Catatan:</strong> Membagi langkah <em>pilot</em> dari persiapan hingga tinjauan ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio alokasi waktu fase persiapan vs pengamatan lapangan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bulan 1: <em>baseline</em>, inventaris, <em>mounting pad</em>; Bulan 2: rute awal &amp; setel ambang (Buku 39); Bulan 3–5: eksekusi rutin, tindak lanjut WO &amp; <em>Save Sheet</em>; Bulan 6: audit hasil &amp; keputusan ekspansi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi pengamatan stabil $= 3/6 = 50\%$ total durasi <em>pilot</em> [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan menilai angka MTBF terlalu dini pada minggu ke-4 sebelum tren matang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 26 minggu <em>pilot</em>, 4 minggu persiapan ($15{,}4\%$), 4 minggu penalaan ($15{,}4\%$), 14 minggu operasi stabil ($53{,}8\%$), dan 4 minggu audit/laporan ($15{,}4\%$) [S1]. Latihan: pada <em>pilot</em> 20 minggu, jika 12 minggu adalah operasi stabil, berapa persen porsinya? (jawaban: $60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Manajemen proyek konstruksi berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Alur kerja praktis sebelum Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan pengembalian modal penuh hanya dalam 30 hari pertama.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Umum Kegagalan Pilot dan Cara Menghindarinya</h3></summary>
  <p><strong>Catatan:</strong> Mencegah proyek mati suri akibat lambatnya tindak lanjut <em>work order</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat konversi temuan <em>pilot</em> menjadi tindakan nyata [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Alasan terbesar gagalnya <em>pilot</em> bukan alat yang kurang canggih, melainkan <strong>temuan bagus yang tidak pernah dikerjakan</strong> oleh tim eksekusi karena <em>backlog</em> menumpuk [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio eksekusi temuan $= N_{\text{temuan\_selesai}} / N_{\text{temuan\_terbit}} \times 100\%$ (target $\ge 90\%$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci kesepakatan jadwal pelepasan mesin bersama operasi sebelum rute pertama dimulai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama <em>pilot</em>, 12 temuan diterbitkan namun hanya 6 ditindaklanjuti ($50\%$ eksekusi) $\to$ risiko mesin tetap rusak meski sudah dipantau [S3]. Latihan: bila 14 dari 15 temuan tuntas diperbaiki, berapa persen rasio eksekusinya? (jawaban: $93{,}3\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Pembahasan <em>change fatigue</em> umum dirujuk ke Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin <em>pilot</em> berujung hasil kas nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur keberhasilan <em>pilot</em> dari banyaknya laporan anomali tanpa memantau penyelesaiannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: KPI Program PdM (Efektivitas, Efisiensi, dan Dampak)</h2></summary>
<p><strong>Catatan:</strong> Menetapkan seperangkat indikator kinerja seimbang untuk mengawal kesehatan program jangka panjang.</p>
  <details>
  <summary><h3>A. P–F Interval Compliance dan Catch Rate</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa baik program menangkap kerusakan sebelum terjadi henti mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Catch Rate</em> dan rasio kepatuhan <em>P–F</em> [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Dua KPI paling jujur: <strong>Catch Rate</strong> (persen kegagalan pada aset terpantau yang tertangkap dini) dan <strong>Schedule Compliance</strong> rute PdM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Catch Rate} = N_{\text{dini}} / (N_{\text{dini}} + N_{\text{breakdown}}) \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan target awal Catch Rate $\ge 75\%$ pada Tahun 1 dan $\ge 85\text{–}90\%$ pada Tahun 2+.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 16 kegagalan tertangkap dini dan 4 terjadi mendadak (<em>breakdown</em>), maka Catch Rate $= 16/20 = 80\%$ [S4]. Latihan: bila 18 dini dan 2 mendadak, hitung Catch Rate-nya (jawaban: $90\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan metrik <em>Post-Mortem</em> Buku 39 Bab 16.C.</p>
  <h4>Keterkaitan</h4>
  <p>Mengukur efektivitas teknis program.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan jumlah 'alarm aktif' tanpa menghitung mesin yang tetap meledak mendadak.</p>
  </details>
  <details>
  <summary><h3>B. Rasio Alarm-to-Accident dan Rasio Temuan Valid</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketajaman peringatan agar tidak bising maupun buta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio deteksi terkonfirmasi dibanding kejadian kecelakaan/henti [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Semakin tinggi rasio temuan dini terverifikasi terhadap jumlah insiden/kecelakaan mekanis (<em>alarm-to-accident ratio</em>), semakin proaktif budaya pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $= N_{\text{temuan\_dini\_valid}} / N_{\text{insiden\_gagal}}$ (penyebut $\ge 1$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan dengan <em>Precision</em> (Buku 39) agar rasio tidak dinaikkan secara semu lewat <em>false positive</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 1 tahun terdapat 24 temuan dini tervalidasi dan hanya 3 insiden gagal mendadak $\to$ rasio $= 24/3 = 8:1$ [S3]. Latihan: hitung rasio bila terdapat 30 temuan dini valid dan 5 insiden (jawaban: $6:1$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan pelaporan insiden K3 resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas alarm Buku 39 ke nilai bisnis.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka alarm mentah palsu terhadap kecelakaan.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran Rasio Kerja: Darurat (EMG) vs Terencana (PdM)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan transformasi pabrik dari 'pemadam kebakaran' ke 'pengendali keandalan'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan porsi jam kerja terencana hasil temuan PdM [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Indikator utama kesehatan organisasi adalah naiknya pekerjaan perbaikan dari temuan PdM terjadwal dan turunnya kerja darurat tak terencana [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi Proaktif $= (H_{\text{PM}} + H_{\text{CM-PdM}}) / H_{\text{total}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan tren kuartalan dalam grafik batang bertumpuk agar pergeseran terlihat jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Awal proyek: darurat $60\%$, PM $30\%$, CM-PdM $10\%$. Tahun ke-2: darurat $20\%$, PM $35\%$, CM-PdM $45\%$ (proaktif naik dari $40\%$ ke $80\%$) [S3]. Latihan: hitung porsi proaktif bila darurat $25\%$, PM $40\%$, dan CM-PdM $35\%$ (jawaban: $75\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Definisi kode WO mengacu Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Selaras dengan metrik SMRP Pilar 5 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah label WO darurat menjadi 'terencana' agar grafik tampak rapi.</p>
  </details>
  <details>
  <summary><h3>D. Kepatuhan Jadwal Rute (Route Compliance) dan Waktu Unggah</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin pengumpulan data agar tidak ada celah pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase titik ukur selesai tepat waktu [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Kepatuhan rute diukur berdasarkan persentase <strong>titik ukur yang berhasil direkam</strong>, bukan sekadar apakah teknisi sempat berjalan ke area tersebut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Route Compliance} = N_{\text{titik\_terekam}} / N_{\text{titik\_jadwal}} \times 100\%$ (target $\ge 90\%$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan alasan 'mesin sedang mati (<em>shutdown</em>)' agar kepatuhan tidak terhukum secara tidak adil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 200 titik wajib bulan ini, 184 terekam, 6 dilewati karena lupa, dan 10 mesin sedang mati $\to$ kepatuhan terhadap mesin berjalan $= 184/190 = 96{,}8\%$ [S3]. Latihan: bila 170 dari 200 titik aktif terekam, hitung kepatuhannya (jawaban: $85\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan cek kualitas data Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Indikator operasional harian supervisor.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rute sebagai selesai 100% walau 20% mesin tidak sempat diukur.</p>
  </details>
  <details>
  <summary><h3>E. Realisasi Penghematan Aktual vs Target Business Case</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi apakah nilai rupiah di <em>Save Sheet</em> benar-benar sejalan dengan proposal awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio pencapaian manfaat finansial (<em>Value Realization</em>) [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tinjau tiap kuartal bersama bagian keuangan: apakah penghematan aktual mendekati proyeksi tahun pertama di <em>business case</em>?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Realisasi\%} = B_{\text{aktual\_terverifikasi}} / B_{\text{target\_proposal}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Publikasikan angka terverifikasi untuk mempermudah pengajuan gelombang anggaran berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target Tahun 1 sebesar Rp 400 jt; realisasi <em>Save Sheet</em> terverifikasi Rp 360 jt $\to$ pencapaian $360/400 = 90\%$ [S4]. Latihan: bila target Rp 500 jt dan realisasi Rp 575 jt, hitung persentase pencapaiannya (jawaban: $115\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Audit keuangan penuh mengikuti SOP korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju <em>scaling</em> Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti membandingkan realisasi terhadap janji proposal setelah dana cair.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Staffing, Struktur Tim, dan Pelatihan PdM</h2></summary>
<p><strong>Catatan:</strong> Menghitung kebutuhan tenaga analis, pembagian peran, dan jalur pengembangan kompetensi.</p>
  <details>
  <summary><h3>A. Menghitung Rasio Aset/Titik per Analis PdM</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tim tidak kelebihan beban sehingga analisis dangkal dan rute terlewat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi kebutuhan jumlah teknisi/analis untuk populasi mesin tertentu [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sebagai acuan praktis rute bulanan portabel, 1 teknisi/analis penuh waktu mampu menangani sekitar <strong>100–200 mesin</strong> (atau $300\text{–}600$ titik ukur) termasuk analisis, laporan, dan tindak lanjut CMMS.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{FTE}} = \lceil (N_{\text{titik}} \times t_{\text{menit/titik}}) / (H_{\text{efektif/bln}} \times 60) \rceil$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasikan sekitar $60\%$ waktu untuk lapangan/data, $30\%$ analisis &amp; CMMS, dan $10\%$ rapat/peningkatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 600 titik membutuhkan 15 menit/titik (pengambilan + olah data) $= 150\text{ jam/bulan}$, dengan $130\text{ jam efektif/FTE}$ maka butuh $150/130 \approx 1{,}15$ FTE (2 orang atau 1 FTE + dukungan rute) [S4]. Latihan: hitung jam kerja bulanan untuk 400 titik @12 menit/titik (jawaban: $80$ jam/bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Struktur organisasi perawatan pabrik penuh berada di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait OPEX tenaga kerja Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk 1.000 mesin ke 1 analis tunggal lalu mengeluh tidak ada temuan dini.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Peran: Teknisi Rute, Analis, dan Planner</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pengumpulan data dari analisis mendalam dan penjadwalan perbaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi biaya saat tugas rutin didelegasikan sesuai tingkat keahlian [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan menugaskan <em>Vibration Analyst</em> senior berkeliling mengambil 300 titik data rutin setiap hari bila teknisi rute terlatih bisa melakukannya lebih hemat biaya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan tahunan $= H_{\text{rutin}} \times (c_{\text{senior}} - c_{\text{rute}})$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetap lakukan rotasi pengamatan agar analis senior tidak kehilangan konteks fisik lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mendelegasikan $800\text{ jam/thn}$ pengumpulan data dari analis senior (Rp 200 rb/jam) ke teknisi rute (Rp 100 rb/jam) menghemat Rp 80 jt/tahun [S4]. Latihan: hitung penghematan untuk $500\text{ jam/thn}$ dengan selisih tarif Rp 80 rb/jam (jawaban: Rp 40 jt/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>job grading</em> HR korporat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga produktivitas tim Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta analis senior membuat <em>kitting</em> baut sendiri.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Kompetensi Berjenjang (Dasar hingga Mahir)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta jalan kemampuan mulai dari pengambilan data hingga diagnostik multi-teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kesiapan kompetensi tim dari matriks 4 keterampilan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Empat keterampilan inti: (1) <em>mounting</em> &amp; rute (Buku 40), (2) analisis spektrum dasar (Buku 33), (3) kualitas data &amp; alarm (Buku 39), dan (4) komunikasi nilai bisnis &amp; CMMS (Buku 41).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kompetensi $= (\sum \text{Level aktual} / \sum \text{Target}) \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Latih minimal 1 cadangan (<em>cross-training</em>) untuk setiap peran kunci agar program tidak macet saat staf cuti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim 3 orang memiliki total level aktual 24 dari target 30 $\to$ kesiapan kompetensi $24/30 = 80\%$ [S4]. Latihan: bila total level aktual 27 dari 36, hitung persen kesiapannya (jawaban: $75\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Sertifikasi resmi merujuk pada skema ISO 18436.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi anggaran pelatihan Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim seluruh tim ke kursus vibrasi lanjut padahal belum bisa mengunggah rute dengan benar.</p>
  </details>
  <details>
  <summary><h3>D. Risiko Ketergantungan pada Satu Orang (Bus Factor)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi kelangsungan program ketika analis andalan pindah atau pensiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kerentanan tim berdasarkan jumlah staf tersertifikasi ganda [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jika hanya 1 orang di seluruh pabrik yang mengerti perangkat lunak CM dan aturan alarm, program berisiko berhenti total dalam seminggu saat ia keluar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks ketahanan $= N_{\text{peran\_memiliki\_cadangan}} / N_{\text{total\_peran\_kunci}} \times 100\%$ (target $100\%$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajibkan SOP tertulis dan berbagi <em>dashboard</em> untuk seluruh tugas kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4 peran kunci, 3 sudah memiliki cadangan dan 1 (admin CM) belum $\to 3/4 = 75\%$ ketahanan [S3]. Latihan: bila 5 dari 5 peran kunci memiliki cadangan, berapa persen ketahanannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan keberlanjutan organisasi Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Mitigasi risiko operasional Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpan <em>password</em> dan template analisis hanya di laptop pribadi seorang analis.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur Nilai Tambah Pelatihan terhadap Penurunan False Alarm</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan anggaran pelatihan kembali lewat naiknya ketepatan diagnosis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>ROI pelatihan</em> sederhana dari berkurangnya <em>false positive</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Setelah pelatihan terarah, analis lebih jeli membedakan sinyal <em>mounting</em> longgar dari kerusakan bantalan sehingga biaya inspeksi semu turun drastis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{ROI latih} = (\text{Penghematan FP} - C_{\text{latih}}) / C_{\text{latih}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai <em>Precision</em> tim 3 bulan sebelum dan 3 bulan sesudah pelatihan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelatihan Rp 25 jt memangkas <em>false alarm</em> dari 100 ke 40/tahun (hemat 60×Rp 750 rb = Rp 45 jt) $\to$ ROI $= (45-25)/25 = 80\%$ [S4]. Latihan: hitung ROI pelatihan Rp 20 jt yang menghemat Rp 50 jt/tahun (jawaban: $150\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup evaluasi kepuasan peserta pelatihan.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti efisiensi OPEX Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengadakan pelatihan tanpa menetapkan target perbaikan KPI yang jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus Industri A — Pabrik Semen</h2></summary>
<p><strong>Catatan:</strong> Menerapkan model <em>business case</em> pada lini produksi berbeban berat, berdebu, dan berbiaya stop sangat mahal.</p>
  <details>
  <summary><h3>A. Profil Aset Kritis Pabrik Semen (Kiln, Mill, ID Fan)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan potensi kerugian <em>downtime</em> pada mesin penggerak utama pabrik semen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung risiko kerugian tahunan 3 aset <em>bottleneck</em> semen [S2, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik semen beroperasi 24/7; berhentinya <em>kiln</em>, <em>raw/cement mill</em>, atau <em>ID fan</em> langsung menghentikan produksi ribuan ton klinker per hari dengan biaya pemanasan ulang besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{risiko}} = H_{\text{dt}} \times C_{\text{dt/jam}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan sensor <em>online</em> pada penggerak <em>kiln</em> dan <em>ID fan</em> karena lokasi panas/berdebu dan <em>downtime</em> ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas 150 ton/jam, margin Rp 200 rb/ton $\to$ henti <em>kiln</em> Rp 30 jt/jam. Henti 20 jam/thn $= \text{Rp } 600\text{ jt/thn}$ [S4]. Latihan: hitung kerugian 12 jam henti bila kerugian per jam Rp 40 jt (jawaban: Rp 480 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Studi kasus ilustratif berpola industri umum.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh penerapan Bab 1–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memantau kipas kantor sebelum melindungi <em>gearbox kiln</em> utama.</p>
  </details>
  <details>
  <summary><h3>B. Paket Teknologi dan Anggaran pada Kasus Semen</h3></summary>
  <p><strong>Catatan:</strong> Menentukan bauran <em>online</em> getaran, <em>oil debris</em>, termografi, dan ultrasonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total CAPEX dan OPEX skenario pabrik semen [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Lingkungan berdebu berat menuntut sensor `IP67/IP68`, <em>mounting</em> permanen (<em>stud</em>), dan analisis oli rutin untuk <em>gearbox</em> putaran lambat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{total\_thn1}} = C_{\text{CAPEX}} + C_{\text{OPEX}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisihkan cadangan kabel tahan panas dan pelindung debu pada instalasi <em>kiln</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>CAPEX Rp 900 jt (<em>online</em> + portabel + IR) + OPEX Rp 250 jt/thn = kebutuhan Tahun 1 Rp 1,15 miliar [S4]. Latihan: hitung porsi OPEX terhadap total Tahun 1 tersebut (jawaban: $250/1.150 \approx 21{,}7\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>kiln shell scanner</em> termal khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan pemilihan paket Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sensor magnet lepas biasa di zona debu klinker $90\,^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi ROI dan Payback Kasus Pabrik Semen</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus kas bersih konservatif dari pencegahan 1–2 henti besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>payback</em> dan ROI Tahun 2 kasus semen [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Dengan <em>downtime</em> dicegah ($15$ jam $\times$ Rp 30 jt = Rp 450 jt) ditambah kerusakan sekunder <em>gearbox</em> Rp 400 jt dan efisiensi Rp 100 jt, total manfaat mencapai Rp 950 jt/tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat bersih $= 950 - 250 = \text{Rp } 700\text{ jt/thn}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dengan skenario pesimis ($50\%$ manfaat) untuk meyakinkan dewan direksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada manfaat bersih Rp 700 jt/thn dan CAPEX Rp 900 jt, <em>payback</em> $= (900/700) \times 12 \approx 15{,}4$ bulan [S4]. Latihan: hitung <em>payback</em> dalam bulan pada skenario pesimis (manfaat Rp 475 jt $-$ OPEX Rp 250 jt = Rp 225 jt/thn) (jawaban: $48$ bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Angka ilustrasi bukan laporan keuangan pabrik tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Penggunaan nyata Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan penghematan 1 kerusakan raksasa per 10 tahun sebagai satu-satunya alasan.</p>
  </details>
  <details>
  <summary><h3>D. KPI Fokus Utama pada Kasus Semen</h3></summary>
  <p><strong>Catatan:</strong> Memilih indikator yang paling sensitif terhadap keausan debu dan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kepatuhan analisis oli dan <em>catch rate</em> area <em>mill</em> [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pada pabrik semen, <em>Catch Rate</em> pada <em>gearbox</em> dan <em>ID fan</em> serta kepatuhan jadwal ambil sampel oli bulanan adalah KPI penentu utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan oli $= N_{\text{sampel\_tepat}} / N_{\text{jadwal}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan pemeriksaan kebersihan <em>breather</em> bersamaan dengan rute ambil sampel oli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 24 jadwal sampel oli <em>gearbox</em> kuartalan, 23 tepat waktu ($95{,}8\%$ kepatuhan) [S3]. Latihan: bila 18 dari 20 tepat waktu, berapa persen kepatuhannya? (jawaban: $90\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Terhubung dengan disiplin sampel Buku 40 Bab 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi KPI Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai getaran tanpa pemantauan partikel oli pada <em>gearbox</em> lambat.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Ekspansi Antar-Pabrik (Multi-Plant Semen)</h3></summary>
  <p><strong>Catatan:</strong> Menyalin cetak biru <em>business case</em> dari Plant 1 ke Plant 2 dan 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan biaya <em>setup</em> saat ekspansi ke pabrik kedua [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Template <em>alarm</em>, daftar <em>BOM</em> sensor, dan format <em>Save Sheet</em> dari Plant 1 menurunkan biaya perencanaan dan waktu <em>commissioning</em> Plant 2 secara signifikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hemat <em>engineering</em> $= (C_1 - C_2) / C_1 \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bawa analis terbaik dari Plant 1 sebagai mentor saat <em>kick-off</em> Plant 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya rekayasa &amp; pelatihan turun dari Rp 200 jt (Plant 1) menjadi Rp 120 jt (Plant 2) $\to$ hemat $40\%$ [S4]. Latihan: hitung total biaya rekayasa untuk 3 pabrik lanjutan @Rp 120 jt dibanding harga awal Rp 200 jt (jawaban: Rp 360 jt vs Rp 600 jt; hemat Rp 240 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Terkait tata kelola <em>scaling</em> Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Inspirasi ekspansi grup industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap pabrik membeli merek perangkat lunak CM berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Studi Kasus Industri B — Pabrik Kertas &amp; Pulp</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan perhitungan ROI untuk lini kontinu berkecepatan tinggi dengan ratusan rol dan pompa.</p>
  <details>
  <summary><h3>A. Profil Tantangan Pabrik Kertas (Populasi Rol &amp; Bearing)</h3></summary>
  <p><strong>Catatan:</strong> Menangani jumlah titik ukur sangat besar di sepanjang <em>paper machine</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beban rute tahunan untuk ratusan bantalan rol [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Satu mesin kertas dapat memiliki $&gt;300$ bantalan rol berkecepatan tinggi di area lembap/uap panas (<em>wet end</em> &amp; <em>dryer section</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{ukur/tahun}} = N_{\text{titik}} \times f_{\text{rute/thn}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>switch box</em> / kabel ekstensi keluar <em>hood</em> agar pengukuran area panas aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 300 bantalan diukur bulanan (12×/tahun), terdapat $3.600$ kunjungan titik/tahun [S4]. Latihan: bila 1 titik butuh 3 menit, berapa jam lapangan per tahun? (jawaban: $180$ jam/tahun).</p>
  <h4>Batas cakupan</h4>
  <p>Studi kasus ilustratif.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi <em>staffing</em> Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyuruh teknisi masuk ke dalam <em>dryer hood</em> panas untuk menempel magnet.</p>
  </details>
  <details>
  <summary><h3>B. Nilai Downtime dan Risiko Putus Lembaran (Sheet Break)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kerugian stop lini kertas yang langsung kehilangan margin tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan mencegah 1 <em>bearing failure</em> saat produksi penuh [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Satu rol macet dapat memicu <em>sheet break</em>, kerusakan <em>felt/wire</em> mahal, serta waktu <em>re-threading</em> berjam-jam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{cegah}} = (H_{\text{stop}} \times C_{\text{dt/jam}}) + C_{\text{felt\_rusak}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan biaya penggantian <em>felt/wire</em> bila ada riwayat kerusakan akibat bantalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Henti 10 jam @Rp 25 jt/jam + ganti <em>felt</em> rusak Rp 150 jt $= \text{Rp } 400$ jt/kejadian [S4]. Latihan: hitung kerugian 6 jam henti @Rp 20 jt + <em>wire</em> Rp 100 jt (jawaban: Rp 220 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas optimasi kimia bubur kertas.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung harga bantalan Rp 8 jt tanpa mencatat kerugian <em>felt</em> dan produksi.</p>
  </details>
  <details>
  <summary><h3>C. Strategi Sensor Permanen Area Basah/Panas + Rute Pompa</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan <em>online</em> untuk <em>dryer section</em> dan rute portabel untuk pompa pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi biaya <em>online</em> terhadap total investasi kasus kertas [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sensor <em>online</em> dipasang permanen pada rol <em>dryer</em> yang tertutup pelindung panas, sementara puluhan pompa <em>stock</em> tetap memakai rute portabel ekonomis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi <em>online</em> $= C_{\text{online}} / C_{\text{total}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sensor dan konektor `IP68` tahan uap panas untuk area <em>wet end</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Total CAPEX Rp 1,0 miliar terdiri dari Rp 700 jt sensor <em>online</em> area panas ($70\%$) dan Rp 300 jt peralatan portabel ($30\%$) [S4]. Latihan: bila CAPEX Rp 800 jt dan porsi <em>online</em> $65\%$, berapa rupiah untuk <em>online</em>? (jawaban: Rp 520 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Spesifikasi teknis sensor mengacu Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Keseimbangan CAPEX optimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang sensor <em>online</em> di semua pompa air kecil yang mudah dijangkau.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan ROI Kasus Pabrik Kertas</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arus kas tahunan dari pencegahan <em>sheet break</em> dan kerusakan rol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>payback</em> dan ROI Tahun 2 kasus pabrik kertas [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Mencegah 2 kejadian <em>sheet break/bearing</em> besar (@Rp 400 jt = Rp 800 jt) dikurangi OPEX Rp 200 jt menghasilkan manfaat bersih Rp 600 jt/tahun.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{ROI} = (600 / 1.000) \times 100\% = 60\%$/tahun; <em>payback</em> $= 20$ bulan [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi angka realisasi bersama manajer produksi tiap kuartal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada CAPEX Rp 1,0 miliar dan manfaat bersih Rp 600 jt/thn, <em>payback</em> $= (1.000/600) \times 12 = 20$ bulan [S4]. Latihan: hitung <em>payback</em> bila manfaat bersih naik ke Rp 800 jt/thn (jawaban: $15$ bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Angka ilustrasi bukan data pabrik spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Validasi metode Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memperhitungkan biaya perawatan konektor uap panas dalam OPEX.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran Penting: Disiplin Jendela Stop Terencana</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan alarm <em>dryer</em> dengan jadwal ganti <em>felt/wire</em> bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat penangkapan perbaikan yang berhasil masuk jadwal stop [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pada pabrik kertas, keunggulan utama PdM adalah kemampuan merencanakan penggantian rol tepat pada jadwal <em>clothing change</em> sehingga tidak memerlukan stop tambahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio <em>planned-window hit</em> $= N_{\text{ganti\_di\_jadwal}} / N_{\text{total\_ganti}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kirim daftar prioritas rol ke <em>planner</em> minimal 2 minggu sebelum <em>planned shutdown</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 penggantian bantalan rol setahun, 9 berhasil masuk jendela stop bulanan ($90\%$) [S3]. Latihan: bila 7 dari 10 masuk jendela stop, berapa persen yang memicu stop mendadak? (jawaban: $30\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Terhubung dengan perencanaan CMMS Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti nyata manfaat koordinasi operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan kerusakan bantalan 1 jam sebelum mesin dijadwalkan <em>start-up</em>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus Industri C — Pabrik Pupuk / Kimia</h2></summary>
<p><strong>Catatan:</strong> Menyesuaikan <em>business case</em> pada mesin putar berkecepatan tinggi di zona berbahaya (Ex) dan berisiko K3.</p>
  <details>
  <summary><h3>A. Kekhususan Area Berbahaya (Ex) dan Mesin Turbomachinery</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak regulasi <em>Ex-rated</em> terhadap biaya pengadaan instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih biaya sensor standar vs <em>Ex-rated</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pabrik pupuk/amonia memiliki kompresor sentrifugal, pompa bertekanan tinggi, dan gas mudah meledak sehingga menuntut sertifikasi `Ex ia/Ex d` yang menaikkan biaya instrumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Premi Ex $= (C_{\text{Ex}} - C_{\text{std}}) / C_{\text{std}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah mengorbankan sertifikasi Ex demi menghemat CAPEX.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor standar Rp 5 jt dan sensor <em>Ex-rated</em> Rp 8 jt, premi Ex $= (8-5)/5 = +60\%$ [S4]. Latihan: hitung total tambahan biaya Ex untuk 50 titik sensor (jawaban: Rp 150 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Persyaratan hukum instalasi Ex berada di Bidang 04 &amp; K3.</p>
  <h4>Keterkaitan</h4>
  <p>Kepatuhan keselamatan wajib.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan harga sensor non-Ex dalam proposal area produksi amonia.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Nilai Pencegahan Insiden Proses &amp; K3</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan dimensi perlindungan lingkungan dan kontinuitas suplai uap/gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya <em>turnaround</em> darurat vs terencana pada kompresor utama [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Pada pabrik pupuk, <em>trip</em> kompresor <em>synthesis gas</em> dapat memicu penghentian seluruh rantai produksi dan pembuangan gas (<em>flaring</em>) bernilai tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{kimia}} = H_{\text{stop}} \times C_{\text{dt/jam}} + C_{\text{flare/restart}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan pengawasan <em>proximity probe</em> dan vibrasi <em>online</em> pada aset turbomachinery utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Henti 24 jam @Rp 50 jt/jam + biaya <em>start-up/flaring</em> Rp 300 jt $= \text{Rp } 1{,}5$ miliar/kejadian [S4]. Latihan: hitung nilai kejadian untuk stop 12 jam @Rp 40 jt + <em>restart</em> Rp 200 jt (jawaban: Rp 680 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan kajian HAZOP/SIL.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi Bab 2 pada industri kimia.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai risiko hanya sebatas biaya perbaikan bantalan.</p>
  </details>
  <details>
  <summary><h3>C. Peran Oil Debris &amp; Thermography pada Unit Kompresor &amp; Panel</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan perlindungan mekanis dan listrik gardu utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung cakupan gabungan lintas 3 teknologi PdM [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Di pabrik kimia, gangguan listrik gardu sama bahayanya dengan <em>trip</em> kompresor; integrasikan termografi IR/ultrasonik panel bersama vibrasi dan oli.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan risiko $= N_{\text{mode\_tercakup}} / N_{\text{total\_mode\_kritis}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan pemindaian panel tanpa membuka pintu menggunakan jendela IR (<em>IR window</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 30 mode kritis pabrik pupuk, vibrasi menangkap 15, oli 8, dan IR/ultrasonik 6 $\to$ total 29/30 $= 96{,}7\%$ [S4]. Latihan: bila masing-masing menangkap 12, 6, dan 6 dari 30 mode, berapa persen cakupannya? (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Operasional alat mengacu Buku 40.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi lintas parameter Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memantau pompa dan melupakan panel listrik daya utama.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan ROI Kasus Pabrik Pupuk</h3></summary>
  <p><strong>Catatan:</strong> Memastikan investasi sistem <em>Ex-rated</em> tinggi tetap kembali cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>payback</em> proyek ber-CAPEX tinggi di industri pupuk [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Walau CAPEX lebih tinggi (Rp 1,5 miliar akibat sertifikasi Ex &amp; <em>online</em>), besarnya nilai kerugian <em>trip</em> tunggal membuat <em>payback</em> tetap sangat cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Payback} = (C_{\text{CAPEX}} / B_{\text{bersih}}) \times 12$ bulan [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan probabilitas konservatif (misal mencegah 1 kejadian per tahun).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Manfaat konservatif Rp 1,5 miliar/thn $-$ OPEX Rp 300 jt = Rp 1,2 miliar/thn $\to$ <em>payback</em> $= (1{,}5/1{,}2) \times 12 = 15$ bulan [S4]. Latihan: hitung <em>payback</em> bila manfaat bersih turun menjadi Rp 900 jt/thn (jawaban: $20$ bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Angka ilustrasi bukan laporan perusahaan nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Perbandingan lintas industri Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan biaya sertifikasi Ex dan <em>barrier</em> intrinsik pada perhitungan CAPEX.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Singkat: Semen vs Kertas vs Pupuk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana bobot manfaat berubah antar-sektor industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi penggerak ROI dominan di ketiga industri [S4].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Semen:</strong> <em>gearbox</em>, debu, &amp; <em>downtime kiln</em>; <strong>Kertas:</strong> populasi rol besar &amp; <em>sheet break</em>; <strong>Pupuk/Kimia:</strong> sertifikasi Ex, <em>flaring/restart</em>, &amp; keandalan kontinu turbomachinery.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata <em>payback</em> lintas 3 kasus $= (15{,}4 + 20 + 15) / 3 \approx 16{,}8$ bulan [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan <em>template</em> KPI dan pemilihan sensor menurut penggerak risiko utama sektor Anda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ketiga kasus, <em>payback</em> berada pada rentang sehat $15\text{–}20$ bulan (di bawah batas umum $24$ bulan) [S4]. Latihan: hitung selisih <em>payback</em> tercepat dan terlambat lintas 3 kasus (jawaban: $5$ bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mencakup seluruh sektor manufaktur diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis praktis Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin bulat-bulat proposal pabrik semen untuk pabrik makanan tanpa penyesuaian risiko.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menangani Kegagalan Program &amp; Turnaround ROI</h2></summary>
<p><strong>Catatan:</strong> Mendiagnosis mengapa program PdM yang sudah berjalan gagal menghasilkan pengembalian modal.</p>
  <details>
  <summary><h3>A. Empat Gejala Program PdM 'Mati Suri' (Zombie Program)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tanda awal sebelum anggaran dipotong manajemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor risiko kegagalan program PdM [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Gejala utama: (1) laporan tidak dibaca/ditindaklanjuti, (2) <em>false positive</em> tinggi (<em>alarm fatigue</em> Buku 39), (3) <em>breakdown</em> tetap tinggi, dan (4) <em>Save Sheet</em> tidak pernah ditulis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor risiko $= N_{\text{gejala\_muncul}} / 4 \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit jujur bila 2 atau lebih gejala muncul berturut-turut dalam 1 kuartal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Program dengan 3 dari 4 gejala ($75\%$ risiko) butuh <em>turnaround</em> segera sebelum penganggaran tahun depan [S4]. Latihan: bila 1 gejala muncul, berapa skor risikonya? (jawaban: $25\%$; segera koreksi dini).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>audit</em> SDM umum.</p>
  <h4>Keterkaitan</h4>
  <p>Pencegahan sebelum kehilangan sponsor.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus meminta tambah sensor saat laporan sensor lama belum pernah dibaca.</p>
  </details>
  <details>
  <summary><h3>B. Mengaudit Kembali Celah Deteksi hingga Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Menemukan titik putus di antara pengumpulan data, analisis, dan eksekusi <em>work order</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tingkat kehilangan nilai (<em>value leakage</em>) di tiap tahap [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Jika 100% data terkumpul, 80% dianalisis, namun hanya 30% temuan yang benar-benar dikerjakan di jadwal stop, terjadi kebocoran nilai sebesar $70\%$ di tahap eksekusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai efektif $= R_{\text{kumpul}} \times R_{\text{analisis}} \times R_{\text{eksekusi}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbaiki mata rantai terlemah terlebih dahulu alih-alih mengganti perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan kumpul $90\%$, analisis $90\%$, dan eksekusi $50\%$, efektivitas ujung-ke-ujung hanya $0{,}9 \times 0{,}9 \times 0{,}5 = 40{,}5\%$ [S3]. Latihan: hitung efektivitas bila eksekusi naik menjadi $85\%$ (jawaban: $68{,}85\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Terkait tata kelola CMMS Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Diagnosis cepat Bab 12.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan keakuratan sensor padahal masalahnya di <em>kitting</em> suku cadang gudang.</p>
  </details>
  <details>
  <summary><h3>C. Rencana Pemulihan 90 Hari (Program Reset)</h3></summary>
  <p><strong>Catatan:</strong> Menghidupkan kembali kepercayaan produksi dengan fokus sempit 10 aset kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pemulihan rasio eksekusi dalam 90 hari [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Alih-alih memaksa memantau 300 mesin yang terbengkalai, fokuskan 90 hari hanya pada <strong>10–15 aset paling bermasalah</strong>, rapikan alarmnya, dan cetak 2–3 <em>Save Sheet</em> nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan produktivitas $= (\text{Save}_{\text{baru}} - \text{Save}_{\text{lama}}) / \text{Save}_{\text{lama}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan hasil pemulihan secara terbuka pada rapat direksi hari ke-90.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan rasio eksekusi temuan dari $35\%$ menjadi $80\%$ ($+45$ poin persen) memulihkan kepercayaan operasi [S4]. Latihan: bila <em>Save Sheet</em> naik dari 1 ke 4 buah/kuartal, hitung kenaikan persennya (jawaban: $+300\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan disiplin <em>pilot</em> Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Penyelamatan investasi lama.</p>
  <h4>Kesalahan umum</h4>
  <p>Membubarkan program sepenuhnya padahal perangkat kerasnya masih bagus.</p>
  </details>
  <details>
  <summary><h3>D. Menilai Ulang Investasi Sensor yang Salah Sasaran</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan sensor dari aset kurang kritis ke <em>bad actors</em> nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung potensi perbaikan nilai dengan relokasi sensor [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Memasang sensor mahal di pompa yang sudah punya 2 cadangan lalu membiarkan <em>fan</em> utama tanpa sensor adalah alokasi modal keliru. Relokasi mengembalikan ROI tanpa beli baru.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan risiko tercakup $= \text{Risiko}_{\text{tujuan}} - \text{Risiko}_{\text{asal}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit tahunan penempatan sensor terhadap daftar <em>Top 10 Bad Actors</em> terbaru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memindahkan 4 sensor dari pompa cadangan (risiko Rp 20 jt) ke kipas <em>bottleneck</em> (risiko Rp 200 jt) menambah nilai proteksi Rp 180 jt/thn [S4]. Latihan: hitung kenaikan proteksi bila pindah dari Rp 30 jt ke Rp 150 jt (jawaban: Rp 120 jt/thn).</p>
  <h4>Batas cakupan</h4>
  <p>Biaya bongkar-pasang tetap dicatat ke OPEX.</p>
  <h4>Keterkaitan</h4>
  <p>Optimasi portofolio tanpa CAPEX baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan sensor terpasang selamanya di aset yang sudah tidak kritis.</p>
  </details>
  <details>
  <summary><h3>E. Mengembalikan Dukungan Sponsor Manajemen</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui komitmen dengan kesepakatan target realistis dan jadwal review tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase pemenuhan komitmen rapat tinjauan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Sponsor eksekutif tetap mendukung bila menerima laporan 1 halaman rutin yang jujur (baik sukses maupun kendala).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan review $= N_{\text{review\_terlaksana}} / N_{\text{jadwal}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga durasi rapat review singkat (15–30 menit) dengan fokus pada angka dan hambatan keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 rapat bulanan yang dijadwalkan, 11 terlaksana tepat waktu ($91{,}7\%$) [S3]. Latihan: bila 8 dari 12 terlaksana, berapa persen kepatuhannya? (jawaban: $66{,}7\%$; perlu penguatan komitmen).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan strategi komunikasi korporasi umum.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup pemulihan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya datang menemui manajer ketika meminta uang tambahan tanpa melaporkan progres sebelumnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Scaling Plant-Wide dari Pilot ke Seluruh Pabrik</h2></summary>
<p><strong>Catatan:</strong> Mengembangkan program yang terbukti sukses di satu area menjadi standar seluruh fasilitas.</p>
  <details>
  <summary><h3>A. Prasyarat Sebelum Memutuskan Scaling</h3></summary>
  <p><strong>Catatan:</strong> Mastikan fondasi <em>pilot</em> kokoh agar kesalahan tidak berlipat ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi 4 gerbang kesiapan <em>scaling</em> [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tunggu hingga area <em>pilot</em> memenuhi: (1) <em>Catch Rate</em> $\ge 80\%$, (2) <em>Precision</em> $\ge 80\%$, (3) <em>Route Compliance</em> $\ge 90\%$, dan (4) minimal 1 laporan <em>Save Sheet</em> terverifikasi keuangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan $= N_{\text{lulus}} / 4 \times 100\%$ (wajib $100\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika salah satu belum lulus, tahan ekspansi selama 30–60 hari hingga beres.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Area <em>pilot</em> dengan 4/4 gerbang lulus ($100\%$) siap memasuki gelombang 2 [S4]. Latihan: jika baru 3/4 lulus, berapa persen kesiapannya? (jawaban: $75\%$; tahan ekspansi sebentar).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan gerbang <em>Go/No-Go</em> Bab 6.B.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pemborosan modal <em>scaling</em> dini.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggulirkan proyek ke 5 pabrik sekaligus saat <em>pilot</em> saja belum stabil.</p>
  </details>
  <details>
  <summary><h3>B. Memprioritaskan Gelombang Ekspansi Berdasarkan Nilai/Biaya</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan area berikutnya dari rasio pengembalian tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeringkat 3 area kandidat ekspansi berdasarkan <em>BCR</em> [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Urutkan area berdasarkan <strong>BCR</strong> (manfaat tahunan / biaya ekspansi) sehingga arus kas penghematan gelombang 1 membantu membiayai gelombang 2 (<em>self-funding expansion</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{BCR}_i = B_i / C_i$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi 1–2 area baru per semester agar kapasitas tim <em>planner</em> tidak kewalahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Area X ($B=400, C=200 \to \text{BCR}=2{,}0$), Area Y ($B=300, C=100 \to \text{BCR}=3{,}0$), Area Z ($B=250, C=250 \to \text{BCR}=1{,}0$). Urutan tepat: Y $\to$ X $\to$ Z [S4]. Latihan: hitung BCR Area W bila $B=360$ dan $C=150$ (jawaban: $2{,}4$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>capital rationing</em> keuangan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ROI Bab 5 ke peta jalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih urutan ekspansi berdasarkan area yang manajernya paling keras meminta.</p>
  </details>
  <details>
  <summary><h3>C. Model Pendanaan Mandiri (Self-Funding Roadmap)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan penghematan riil tahun lalu untuk membiayai tahap berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus kas kumulatif ekspansi 3 gelombang [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Dengan strategi <em>self-funding</em>, manajemen tidak perlu mengeluarkan anggaran baru raksasa di Tahun 1 — cukup investasi <em>pilot</em> kecil lalu gulirkan hasil hematnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa dana ekspansi $= B_{\text{bersih\_gel1}} - C_{\text{CAPEX\_gel2}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Negosiasikan kesepakatan alokasi kembali (<em>reinvestment</em>) sebagian <em>hard savings</em> ke tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gelombang 1 menghemat Rp 450 jt bersih; dipakai membiayai Gelombang 2 (Rp 300 jt) dan masih menyisakan surplus kas Rp 150 jt [S4]. Latihan: bila hemat Rp 600 jt dan biaya Gelombang 2 Rp 420 jt, berapa surplus kasnya? (jawaban: Rp 180 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Tergantung kebijakan anggaran perusahaan masing-masing.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan persetujuan CFO.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengajukan anggaran 3 tahun sekaligus tanpa bukti bertahap.</p>
  </details>
  <details>
  <summary><h3>D. Standarisasi Template, SOP, dan Pustaka Antar-Area</h3></summary>
  <p><strong>Catatan:</strong> Mencegah munculnya pulau-pulau sistem berbeda saat ekspansi membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan waktu <em>onboarding</em> area baru berkat standar baku [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Seragamkan penamaan <em>tag</em> (Buku 39), spesifikasi <em>mounting</em> (Buku 40), format <em>Save Sheet</em>, dan kategori kode WO CMMS di seluruh area pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi waktu $= (t_{\text{baru\_tanpa\_tpl}} - t_{\text{dengan\_tpl}}) / t_{\text{baru\_tanpa\_tpl}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan standar tunggal setiap 12 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu <em>setup</em> area baru turun dari 8 minggu menjadi 3 minggu berkat <em>template</em> ($62{,}5\%$ lebih cepat) [S4]. Latihan: berapa minggu dihemat saat menggelar 4 area baru? (jawaban: $20$ minggu).</p>
  <h4>Batas cakupan</h4>
  <p>Mencegah duplikasi administrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menopang konsolidasi laporan pabrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan setiap area membuat definisi KPI dan format laporan berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jalan 24 Bulan Plant-Wide</h3></summary>
  <p><strong>Catatan:</strong> Menyusun jadwal realistis dari <em>pilot</em> hingga cakupan penuh aset Kelas A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase cakupan aset Kelas A per semester [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Target bertahap 24 bulan: Bulan 1–6 (<em>Pilot</em> 20% aset A), Bulan 7–12 (Gelombang 2: 50%), Bulan 13–18 (Gelombang 3: 80%), Bulan 19–24 (Penuntasan: 100% + <em>living review</em>).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan $= N_{\text{tercakup}} / N_{\text{total\_A}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sediakan jeda stabilisasi 2–4 minggu di antara gelombang besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 100 aset Kelas A, cakupan akhir Tahun 1 adalah 50 aset ($50\%$), naik menjadi 100 aset ($100\%$) di bulan ke-24 [S4]. Latihan: bila terdapat 80 aset Kelas A dan $75\%$ sudah tercakup, berapa aset yang tersisa? (jawaban: $20$ aset).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan peta jalan RCM Buku 31.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencanangkan cakupan 100% seluruh pabrik dalam waktu 3 bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Integrasi Program PdM ke Program Keandalan Terpadu</h2></summary>
<p><strong>Catatan:</strong> Menyatukan pemantauan kondisi ke dalam RCM, FMEA, perencanaan kerja, dan manajemen aset (→ Buku 09).</p>
  <details>
  <summary><h3>A. Hubungan PdM dengan RCM dan Pembaruan Strategi PM</h3></summary>
  <p><strong>Catatan:</strong> Mengubah jadwal <em>time-based PM</em> usang menjadi <em>condition-based</em> berbasis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jam PM tahunan yang berhasil digeser atau dihapus [S1, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Program PdM tidak berdiri sendiri; hasilnya menjadi bahan utama memperbarui tugas <em>Decision Worksheet</em> RCM (Buku 22 &amp; 31) serta memangkas bongkar-pasang rutin berlebihan [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan PM $= H_{\text{PM\_lama}} - H_{\text{PM\_baru}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau daftar PM lama setiap kali 1 aset kritis memiliki histori PdM 12 bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti bongkar bantalan tahunan 12 pompa (24 jam/thn) ke inspeksi vibrasi bulanan (12 jam/thn) menghemat 12 jam/thn bersih [S3]. Latihan: bila 20 jam PM lama diubah menjadi 8 jam tugas PdM, hitung persen penghematannya (jawaban: $60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Metodologi RCM teoretis berada di Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Sinergi menuju keandalan menyeluruh (Buku 09).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan inspeksi PdM baru di atas jadwal PM lama tanpa pernah merasionalisasinya.</p>
  </details>
  <details>
  <summary><h3>B. Memasukkan Temuan PdM ke Siklus FMEA dan RCA</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan bukti keausan nyata untuk memvalidasi <em>RPN</em> dan mencegah terulangnya masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persen kegagalan berulang yang ditutup lewat perbaikan akar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika sebuah pompa terus memicu alarm bantalan setiap 4 bulan, jangan sekadar mengganti bantalan terus-menerus — naikkan kasusnya ke <em>Root Cause Analysis</em> (RCA) untuk mengobati penyebab dasarnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat eliminasi <em>bad actor</em> $= N_{\text{selesai\_akar}} / N_{\text{total\_bad\_actor}} \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan pemicu: $\ge 3$ alarm sejenis dalam 12 bulan pada aset yang sama wajib masuk RCA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 10 <em>bad actor</em> pompa, 8 tuntas diperbaiki akar penyebabnya (seperti <em>pipe strain</em>/alignment) $\to 80\%$ selesai [S1]. Latihan: bila 9 dari 12 tuntas, berapa persen tingkat penyelesaiannya? (jawaban: $75\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Metode FMEA penuh merujuk pada rumpun FMEA (Buku 09/12).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah perbaikan berulang (<em>repeat failures</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tim PdM hebat karena berhasil menangkap kerusakan yang sama 5 kali setahun.</p>
  </details>
  <details>
  <summary><h3>C. Menyelaraskan Anggaran PdM dengan Manajemen Aset ISO 55001</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kontribusi PdM terhadap perpanjangan umur aset dan penundaan <em>CAPEX</em> pengganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai penundaan belanja pengganti aset (<em>CAPEX deferral</em>) [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Bila mesin yang tadinya dijadwalkan ganti baru di tahun ke-10 dapat dioperasikan andal hingga tahun ke-13 berkat pemantauan kondisi ketat, perusahaan menikmati penghematan nilai waktu uang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai tunda $\approx C_{\text{ganti}} - C_{\text{ganti}} / (1+r)^{\Delta t}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan data kesehatan jangka panjang PdM untuk menyusun prioritas penggantian aset 5 tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menunda ganti <em>chiller</em> Rp 1 miliar selama 3 tahun pada diskonto $10\%$ memberi nilai kini penghematan $1.000 - 1.000/1{,}331 \approx \text{Rp } 248{,}7$ jt [S4]. Latihan: hitung nilai tunda Rp 500 jt selama 2 tahun pada $r = 10\%$ (jawaban: $500 - 413{,}2 \approx \text{Rp } 86{,}8$ jt).</p>
  <h4>Batas cakupan</h4>
  <p>LCC/TCO aset penuh dibahas di Buku 43.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan PdM dengan strategi aset jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengukur hasil PdM dalam jangka 1 bulan ke depan.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Alur Kerja PdM ke Rapat Penjadwalan Mingguan</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan temuan prediktif sebagai input utama rencana kerja minggu depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persen temuan P2 PdM yang berhasil masuk jadwal mingguan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Pastikan analis PdM mengirim daftar rekomendasi setiap Rabu sebelum jadwal minggu depan dikunci (<em>frozen schedule</em>) pada Kamis siang [S3].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan masuk jadwal $= N_{\text{terjadwal}} / N_{\text{rekomendasi\_P2}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bahas hanya item prioritas dan butuh <em>kitting</em> suku cadang selama 10 menit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 15 rekomendasi P2 bulan ini, 14 langsung masuk jadwal mingguan terkunci ($93{,}3\%$) [S3]. Latihan: bila 12 dari 16 masuk jadwal, berapa persen kepatuhannya? (jawaban: $75\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tata kelola <em>planning/scheduling</em> penuh merujuk pada Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke eksekusi lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim laporan PdM pada hari Jumat sore setelah seluruh jadwal minggu depan terkunci.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman Arsitektur Keandalan Terpadu (→ Buku 09)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan peran Buku 33, 39, 40, dan 41 ke dalam payung besar rekayasa keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan alur nilai lengkap dari sensor hingga strategi pabrik.</p>
  <h4>Poin bahasan</h4>
  <p>Alur utuh: <strong>Instrumen (Buku 40)</strong> $\to$ <strong>Analisis Sinyal (Buku 33)</strong> $\to$ <strong>Alarm &amp; Data (Buku 39)</strong> $\to$ <strong>ROI &amp; Program (Buku 41)</strong> $\to$ <strong>Integrasi Keandalan (Buku 09)</strong>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima pilar terpadu: $100\%$ keterkaitan rantai nilai teknis hingga bisnis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta arsitektur ini untuk menyelaraskan KPI antar-departemen pemeliharaan dan produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 4 dari 5 pilar sudah berjalan sehat, tingkat integrasi program mencapai $80\%$ [S3, S4]. Latihan: bila 3 pilar baru terpasang, berapa persen celah integrasi yang tersisa? (jawaban: $40\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak mengulang teori reliabilitas Weibull (rumpun Teknik Keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Navigasi utama ke Buku 09.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan departemen PdM sebagai menara gading terisolasi dari <em>planner</em> dan RCM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Tata Kelola, Audit Keuangan, dan Transparansi Angka</h2></summary>
<p><strong>Catatan:</strong> Menjaga kredibilitas klaim penghematan agar lolos tinjauan ketat departemen keuangan.</p>
  <details>
  <summary><h3>A. Prinsip Audit Penghematan Bersama Tim Keuangan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap klaim <em>Save Sheet</em> memiliki verifikasi independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio klaim penghematan yang disetujui keuangan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Keuangan lebih mudah menyetujui ekspansi jika mereka sendiri yang menandatangani metode perhitungan <em>hard savings</em> dan memverifikasi bukti <em>PO/WO</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio validasi keuangan $= B_{\text{disetujui}} / B_{\text{diklaim}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan aturan klasifikasi tertulis (apa yang sah dihitung sebagai <em>avoided downtime</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari klaim Rp 500 jt, tim keuangan menyetujui Rp 450 jt ($90\%$ tervalidasi sah) setelah mengoreksi asumsi margin [S4]. Latihan: bila disetujui Rp 320 jt dari Rp 400 jt, hitung rasio validasinya (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas standar audit akuntansi eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kredibilitas jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan laporan ROI internal tanpa pernah mengundang perwakilan keuangan.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Hard Savings, Cost Avoidance, dan Soft Benefits</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perdebatan definisi dengan memberi label jelas di setiap baris laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan 3 kategori manfaat dalam satu tabel proposal [S4].</p>
  <h4>Poin bahasan</h4>
  <p><strong>Hard savings:</strong> penurunan anggaran kas riil (misal lembur &amp; ekspres turun); <strong>Cost avoidance:</strong> kerugian besar yang dicegah (misal <em>downtime</em> dicegah); <strong>Soft benefits:</strong> peningkatan moral &amp; keamanan kerja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Porsi <em>Hard + Avoidance</em> $= (B_{\text{hard}} + B_{\text{avoid}}) / B_{\text{total}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan proyek tetap layak (<em>payback</em> $&lt;24$ bulan) hanya dari kombinasi <em>Hard + Avoidance</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proposal Rp 600 jt terdiri dari Rp 180 jt <em>hard</em> ($30\%$), Rp 360 jt <em>avoidance</em> ($60\%$), dan Rp 60 jt <em>soft</em> ($10\%$) [S4]. Latihan: hitung total rupiah untuk porsi <em>Hard + Avoidance</em> (jawaban: Rp 540 jt $= 90\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Kebijakan pembukuan laba/rugi berada di ranah keuangan perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Standar transparansi Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur manfaat <em>soft</em> sebagai kas tunai dalam rumus NPV.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari Double Counting Antar-Inisiatif Pabrik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan satu penurunan <em>downtime</em> tidak diklaim ganda oleh tim PdM, RCM, dan Produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi atribusi penghematan secara adil saat dua program bekerja bersama [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Jika sebuah pompa diselamatkan lewat kolaborasi analisis PdM (Buku 41) dan penjadwalan <em>kitting</em> baru (Buku 31), sepakati bobot atribusi (misal 50/50) agar total laporan pabrik tetap jujur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total atribusi $= \sum w_i = 100\%$ (tidak boleh melebihi $100\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan 1 <em>master savings register</em> bersama seluruh departemen operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada penghematan Rp 200 jt hasil kolaborasi PdM ($60\%$) dan <em>planning</em> ($40\%$), PdM mencatat Rp 120 jt dan <em>planning</em> Rp 80 jt [S4]. Latihan: hitung jatah masing-masing jika bobotnya $50\%$ / $50\%$ pada nilai Rp 300 jt (jawaban: masing-masing Rp 150 jt).</p>
  <h4>Batas cakupan</h4>
  <p>Mencegah inflasi klaim di tingkat korporasi.</p>
  <h4>Keterkaitan</h4>
  <p>Kredibilitas laporan tahunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan klaim tiga tim berbeda hingga melampaui total anggaran perawatan pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Audit Tahunan Asumsi Ekonomi (Margin, Tarif Listrik, Lembur)</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui parameter rupiah tiap tahun agar model ROI tetap akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ulang nilai <em>downtime</em> saat margin produk berubah [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Saat harga komoditas atau tarif listrik berubah tajam, rumus <em>baseline</em> tahun lalu menjadi usang. Lakukan penyegaran asumsi setiap awal siklus anggaran tahunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan nilai $= (C_{\text{baru}} - C_{\text{lama}}) / C_{\text{lama}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tanggal berlaku asumsi di pojok kanan atas <em>spreadsheet</em> ROI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Margin kontribusi naik dari Rp 15 jt/jam ke Rp 18 jt/jam ($+20\%$) sehingga seluruh nilai <em>Save Sheet</em> ikut terkalibrasi [S4]. Latihan: bila tarif listrik naik dari Rp 1.400 ke Rp 1.540/kWh, hitung persen kenaikannya (jawaban: $+10\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas prediksi makroekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketepatan laporan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tarif lembur 5 tahun lalu dalam proposal hari ini.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan Tahunan ke Dewan Direksi (Nilai Strategis)</h3></summary>
  <p><strong>Catatan:</strong> Mengemas hasil 12 bulan ke dalam 1 ringkasan eksekutif tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum 4 angka penutup tahun bagi pimpinan puncak [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Empat angka wajib: (1) total investasi &amp; OPEX riil, (2) total penghematan terverifikasi, (3) ROI/Payback aktual, dan (4) rencana gelombang ekspansi tahun depan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pengembalian aktual $= B_{\text{verifikasi}} / C_{\text{total}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan 1–2 foto <em>Save Sheet</em> paling ikonik untuk memperkuat daya ingat visual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Investasi + OPEX Rp 600 jt menghasilkan penghematan terverifikasi Rp 1,05 miliar $\to$ rasio $1{,}75\times$ [S4]. Latihan: hitung rasio pengembalian aktual bila biaya Rp 500 jt dan hasil terverifikasi Rp 900 jt (jawaban: $1{,}80\times$).</p>
  <h4>Batas cakupan</h4>
  <p>Format dokumen korporat mengikuti panduan internal.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak akuntabilitas program.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan laporan tahunan setebal 80 halaman tanpa ringkasan 1 halaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Templat Praktis Business Case &amp; Save Sheet</h2></summary>
<p><strong>Catatan:</strong> Menyediakan 5 templat siap pakai untuk mempercepat penyusunan proposal dan pelacakan manfaat.</p>
  <details>
  <summary><h3>A. Templat Kalkulator ROI 1 Halaman (Input–Output)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan blok input asumsi dari blok output finansial otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan 6 input dasar kalkulator ROI [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Enam input: `CAPEX`, `OPEX/thn`, `Jam Downtime/thn`, `Margin/jam`, `Capture Rate %`, dan `Diskonto %`. Output: `Net Benefit`, `Payback`, `NPV`, `BCR`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan model $= N_{\text{input\_terisi}} / 6 \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kunci sel rumus output dan tandai sel input dengan warna berbeda agar aman diedit tim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 6 input terisi pada lembar kasus pompa $\to 6/6 = 100\%$ siap dihitung [S4]. Latihan: bila 1 baris (`Capture Rate`) masih kosong, berapa persen kelengkapannya? (jawaban: $83{,}3\%$; belum valid).</p>
  <h4>Batas cakupan</h4>
  <p>Bukan perangkat lunak ERP akuntansi.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur angka rumus dan input <em>hardcoded</em> dalam satu sel.</p>
  </details>
  <details>
  <summary><h3>B. Templat Save Sheet Penangkapan Kerusakan Dini</h3></summary>
  <p><strong>Catatan:</strong> Formulir 1 halaman untuk membuktikan nilai setiap temuan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total <em>Save</em> dan memverifikasi tanda tangan silang [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Blok wajib: Identitas Aset, Tanggal Temuan &amp; Bukti Spektrum/Foto, Estimasi Biaya Darurat vs Aktual Terencana, Jam Henti Dicegah, Total Rp, dan Tanda Tangan Verifikasi Produksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat verifikasi $= N_{\text{SaveSheet\_ttd}} / N_{\text{total}} \times 100\%$ (target $100\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsipkan secara digital berdasarkan nomor WO CMMS agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 12 <em>Save Sheet</em> tahun ini, 11 sudah ditandatangani produksi &amp; keuangan ($91{,}7\%$) [S4]. Latihan: bila 8 dari 8 ditandatangani lengkap, berapa persen kepatuhannya? (jawaban: $100\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Selaras dengan Bab 6.C.</p>
  <h4>Keterkaitan</h4>
  <p>Bukti fisik tak terbantahkan bagi CFO.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis <em>Save Sheet</em> tanpa foto kerusakan fisik.</p>
  </details>
  <details>
  <summary><h3>C. Templat Piagam Program Pilot PdM (1 Halaman)</h3></summary>
  <p><strong>Catatan:</strong> Mengunci cakupan, jadwal 6 bulan, sumber daya, dan syarat <em>Go/No-Go</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelengkapan 5 blok wajib piagam <em>pilot</em> [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lima blok: Latar Belakang &amp; Baseline, Daftar Aset Pilot, Jadwal &amp; Tim, Target KPI <em>Go/No-Go</em>, dan Tanda Tangan Sponsor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan $= N_{\text{blok}} / 5 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagikan piagam kepada seluruh operator area <em>pilot</em> saat <em>kick-off</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Piagam lengkap berisi 5/5 blok ($100\%$) dengan 15 aset target jelas [S1]. Latihan: jika baru 4 blok terisi, berapa persen kelengkapannya? (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak menggantikan kontrak vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Alat pembuka Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai <em>pilot</em> tanpa daftar tertulis kriteria keberhasilan.</p>
  </details>
  <details>
  <summary><h3>D. Templat Proposal Eksekutif 5 Slide</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur presentasi singkat yang langsung menjawab kekhawatiran direksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan urutan 5 slide keputusan investasi [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Slide 1: Masalah &amp; Biaya Reaktif; Slide 2: Solusi &amp; Cakupan Pilot; Slide 3: Struktur CAPEX/OPEX; Slide 4: ROI, Payback, &amp; Sensitivitas; Slide 5: Jadwal &amp; Keputusan yang Diminta.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Durasi ideal presentasi: $10\text{–}15$ menit ($2\text{–}3$ menit per slide) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Taruh detail teknis spektrum dan spesifikasi sensor di slide lampiran (<em>appendix</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima slide padat @2 menit $= 10$ menit paparan, menyisakan 20 menit tanya-jawab dari rapat 30 menit ($66{,}7\%$ waktu diskusi) [S4]. Latihan: berapa menit diskusi tersisa pada rapat 45 menit bila paparan 15 menit? (jawaban: $30$ menit).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas teknik desain visual slide penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan presentasi Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka presentasi direksi dengan 20 slide sejarah teori getaran.</p>
  </details>
  <details>
  <summary><h3>E. Templat Scorecard Kematangan Program PdM Kuartalan</h3></summary>
  <p><strong>Catatan:</strong> Alat ukur 10 butir untuk mengecek apakah program terus bertumbuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skor kematangan program dari 10 parameter [S3, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Sepuluh butir: <em>Baseline</em>, <em>Route Compliance</em>, <em>DQI</em>, <em>Precision</em>, <em>Catch Rate</em>, <em>Execution Rate</em>, <em>Save Sheet</em>, <em>Staffing Backup</em>, <em>Calibration</em>, dan <em>Executive Review</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor $= (\sum \text{Butir Lulus} / 10) \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan skor antar-kuartal untuk memastikan tren naik konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kuartal 1 lulus 5/10 ($50\%$); Kuartal 4 lulus 9/10 ($90\%$, naik $+40$ poin persen) [S4]. Latihan: bila 8/10 lulus, berapa persen skornya? (jawaban: $80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Rangkuman audit Bab 7 &amp; 15.</p>
  <h4>Keterkaitan</h4>
  <p>Pengawal keberlanjutan jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai program sudah matang hanya karena sudah berjalan lebih dari setahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menyiapkan Presentasi &amp; Menjawab Keberatan Direksi</h2></summary>
<p><strong>Catatan:</strong> Panduan praktis menghadapi pertanyaan kritis CFO dan Manajer Operasi.</p>
  <details>
  <summary><h3>A. Menjawab: 'Mengapa Tidak Cukup Mengandalkan PM Lama?'</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bukti kegagalan acak (<em>random failures</em>) yang tidak tertangkap jadwal kalender.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih biaya PM lama vs deteksi dini [S2, S3].</p>
  <h4>Poin bahasan</h4>
  <p>Tunjukkan data <em>baseline</em>: berapa persen <em>breakdown</em> tahun lalu terjadi pada mesin yang sebenarnya <em>sudah</em> memiliki jadwal PM rutin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangsa gagal meski di-PM $= N_{\text{gagal\_PM}} / N_{\text{total\_gagal}} \times 100\%$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bawa 2 contoh kasus riil WO pabrik sendiri sebagai pembuktian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 20 <em>breakdown</em> tahun lalu, 14 terjadi pada mesin yang patuh PM kalender ($70\%$) [S3]. Latihan: bila 9 dari 15 gagal pada mesin ber-PM, hitung persennya (jawaban: $60\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Rincian teori pola kegagalan RCM dirujuk ke Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab keberatan umum operasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Berdebat teoritis tanpa menunjukkan riwayat kegagalan aktual pabrik.</p>
  </details>
  <details>
  <summary><h3>B. Menjawab: 'Bagaimana Jika Penghematannya Meleset 50%?'</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan skenario konservatif untuk membuktikan margin keamanan investasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>payback</em> pada skenario ekstrem $50\%$ manfaat [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Jika proyek tetap memiliki <em>payback</em> wajar pada skenario $50\%$ (atau NPV $&gt;0$), risiko kerugian perusahaan sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Payback}_{50\%} = C_{\text{CAPEX}} / (0{,}5 B_{\text{kotor}} - C_{\text{OPEX}}) \times 12$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan baris uji sensitivitas $50\%$ secara proaktif di Slide 4 sebelum ditanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>CAPEX Rp 300 jt, manfaat dasar Rp 500 jt, OPEX Rp 100 jt: pada $50\%$ manfaat (Rp 250 jt), bersih $= 150$ jt/thn $\to$ <em>payback</em> $= 24$ bulan (masih aman) [S4]. Latihan: hitung <em>payback</em> bila CAPEX Rp 240 jt, $50\%$ manfaat Rp 200 jt, OPEX Rp 80 jt (jawaban: $24$ bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Pelengkap analisis sensitivitas Bab 5.E.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab keberatan utama CFO.</p>
  <h4>Kesalahan umum</h4>
  <p>Bersikap defensif ketika keuangan menguji asumsi bawah.</p>
  </details>
  <details>
  <summary><h3>C. Menjawab: 'Kami Tidak Punya Waktu dan Orang Tambahan'</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan opsi mulai kecil atau <em>hybrid outsource</em> untuk mengurangi beban awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jam kerja bersih yang dihemat setelah lembur darurat turun [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Program PdM justru <em>membebaskan</em> jam kerja tim dalam jangka menengah dengan memangkas lembur darurat akhir pekan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Neraca jam $= H_{\text{hemat\_lembur}} - H_{\text{rute\_baru}}$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tawarkan opsi kontrak jasa 6 bulan selama masa <em>pilot</em> bila staf internal sangat penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rute baru butuh $20\text{ jam/bln}$, namun lembur darurat turun $35\text{ jam/bln}$ $\to$ surplus bersih $+15\text{ jam/bln}$ [S4]. Latihan: hitung neraca jam bila rute butuh 16 jam/bln dan lembur turun 28 jam/bln (jawaban: $+12$ jam/bln).</p>
  <h4>Batas cakupan</h4>
  <p>Terhubung dengan opsi <em>in-house/outsource</em> Bab 4.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab keberatan supervisor lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa tim sibuk menambah beban 40 jam/minggu tanpa melepas tugas lama.</p>
  </details>
  <details>
  <summary><h3>D. Menjawab: 'Teknisi Kami Tidak Memahami Analisis Getaran'</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurikulum bertahap dan dukungan perangkat lunak modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu yang dibutuhkan untuk mencapai kemandirian rute dasar [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Untuk tahap awal, teknisi cukup belajar cara <em>mounting</em> benar dan mengambil rute (pelatihan 2–3 hari), sementara analisis spektrum kompleks dapat dibantu vendor atau mentor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio waktu mandiri $= t_{\text{latih\_awal}} / t_{\text{pilot\_total}} \times 100\%$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekankan bahwa teknologi saat ini sudah menyediakan peringatan warna sederhana bagi operator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelatihan dasar 3 hari ($0{,}6$ minggu) dari <em>pilot</em> 24 minggu hanya $2{,}5\%$ total jadwal [S4]. Latihan: berapa persen porsi pelatihan 5 hari terhadap proyek 20 minggu (100 hari kerja)? (jawaban: $5\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Terkait matriks kompetensi Bab 8.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menurunkan kecemasan perubahan teknologi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan seluruh kru menjadi spesialis FFT dalam satu minggu.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah 'Ya' Menjadi Tanggal Mulai Konkret</h3></summary>
  <p><strong>Catatan:</strong> Menutup rapat dengan 3 tindakan langsung minggu pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar 3 langkah <em>kick-off</em> ber-PIC dan bertenggat [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Jangan meninggalkan ruang rapat hanya dengan ucapan 'nanti kita kaji': sepakati (1) tanggal penunjukan PIC <em>pilot</em>, (2) batas waktu tarik data <em>baseline</em>, dan (3) tanggal rapat tinjauan pertama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan <em>kick-off</em> $= N_{\text{tindak\_jelas}} / 3 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kirim ringkasan keputusan rapat dalam waktu 24 jam ke seluruh peserta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ketiga keputusan memiliki tanggal dan nama PIC resmi ($3/3 = 100\%$), proyek langsung berjalan [S1]. Latihan: bila baru 2 dari 3 ditetapkan tanggalnya, berapa persen kesiapannya? (jawaban: $66{,}7\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas <em>meeting facilitation</em> umum.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah penutup pengajuan anggaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakhiri presentasi tanpa meminta keputusan jadwal konkret.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Jalan 12 Bulan, dan Rujukan Kunci</h2></summary>
<p><strong>Catatan:</strong> Merangkum langkah membangun program PdM bernilai tinggi dari nol hingga mapan.</p>
  <details>
  <summary><h3>A. Checklist 7 Langkah Membangun Program dari Nol</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan urutan seluruh buku dalam satu panduan saku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau kemajuan program dari langkah 1 hingga 7 [S1, S4].</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh langkah: (1) kunci <em>baseline</em> &amp; biaya <em>downtime</em>, (2) pilih <em>pilot</em> 10–25 aset, (3) susun <em>business case</em> konservatif, (4) pilih alat tepat (Buku 40), (5) atur alarm sehat (Buku 39), (6) eksekusi &amp; catat <em>Save Sheet</em>, (7) evaluasi <em>Go/No-Go</em> &amp; <em>scaling</em>.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Progres program $= N_{\text{langkah\_tuntas}} / 7 \times 100\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan melompati langkah 1 dan 2 walau didesak segera membeli sensor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim yang sudah menuntaskan 5 langkah pertama berada di progres $5/7 \approx 71{,}4\%$ [S1]. Latihan: bila 6 langkah selesai, berapa persen progresnya? (jawaban: $85{,}7\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Rangkuman eksekutif seluruh buku.</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung praktis lintas buku CM.</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai dari langkah 4 (beli alat) sebelum langkah 1 (ukur <em>baseline</em>).</p>
  </details>
  <details>
  <summary><h3>B. Mengawal Disiplin Nilai Jangka Panjang (Tahun 2+)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga program tetap menghasilkan ROI tinggi setelah antusiasme awal mereda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio retensi manfaat pada Tahun 2 dibanding Tahun 1 [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Lanjutkan audit kuartalan <em>scorecard</em>, pembaruan <em>baseline</em> pasca-<em>overhaul</em>, dan <em>training</em> kader baru agar program tidak jatuh ke fase <em>zombie program</em> (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Retensi nilai $= B_{\text{Tahun2}} / B_{\text{Tahun1}} \times 100\%$ (target $\ge 100\%$) [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan target KPI keandalan pada evaluasi kinerja tahunan manajer terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila manfaat terverifikasi naik dari Rp 400 jt (Thn 1) ke Rp 520 jt (Thn 2), retensi nilai $= 130\%$ [S4]. Latihan: hitung retensi nilai jika turun dari Rp 500 jt menjadi Rp 400 jt (jawaban: $80\%$; perlu audit Bab 12).</p>
  <h4>Batas cakupan</h4>
  <p>Tidak membahas insentif bonus HR.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kelanggengan program.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti membuat <em>Save Sheet</em> setelah proyek <em>pilot</em> disetujui.</p>
  </details>
  <details>
  <summary><h3>C. Menyiapkan Langkah Berikutnya dalam Ekosistem Seri</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke buku lanjutan sesuai tantangan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan lanjutan ke Buku 09, 17, 22, 33, 39, 40, dan 43.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah program PdM berjalan stabil: dalami <strong>Buku 09</strong> untuk integrasi keandalan penuh, <strong>Buku 17</strong> untuk biaya kegagalan rinci, <strong>Buku 43</strong> untuk LCC/TCO aset, dan <strong>Buku 59</strong> untuk efisiensi energi pabrik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterhubungan seri: 7 buku tetangga saling melengkapi ($100\%$ cakupan teknis–ekonomis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta ini saat menyusun rencana belajar tahunan tim keandalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membagi anggaran belajar Rp 20 jt merata ke 4 topik utama (<em>Buku 33, 39, 40, 41</em>) memberi Rp 5 jt/topik ($25\%$) [S4]. Latihan: bila Rp 24 jt dibagi ke 6 buku, berapa jatah per buku? (jawaban: Rp 4 jt/buku).</p>
  <h4>Batas cakupan</h4>
  <p>Menjaga batas cakupan tetap tegas.</p>
  <h4>Keterkaitan</h4>
  <p>Navigasi penutup seri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari rumus analisis LCC 20 tahun penuh di buku bisnis <em>pilot</em> PdM.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Penutup: Draf Business Case 15 Menit</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka angka awal untuk satu sistem terburuk di pabrik Anda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>payback</em> kasar untuk 1 sistem nyata secara instan [S4].</p>
  <h4>Poin bahasan</h4>
  <p>Ambil 1 mesin terburuk: estimasikan jam henti setahun, margin/jam, <em>capture rate</em> $50\%$, serta estimasi CAPEX/OPEX sederhana untuk melihat kelayakan awal sebelum riset mendalam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Payback}_{\text{kasar}} = C_{\text{CAPEX}} / (0{,}5 H_{\text{dt}} C_{\text{dt/jam}} - C_{\text{OPEX}}) \times 12$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diskusikan draf kasar ini dengan supervisor produksi sebelum mengajukan proposal resmi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin henti 40 jam/thn @Rp 15 jt/jam ($50\% \to$ Rp 300 jt), OPEX Rp 60 jt, CAPEX Rp 360 jt $\to$ bersih Rp 240 jt/thn $\to$ <em>payback</em> $= 18$ bulan [S4]. Latihan: hitung <em>payback</em> kasar bila CAPEX Rp 240 jt, henti 30 jam @Rp 20 jt ($50\%$), dan OPEX Rp 140 jt (jawaban: Rp 160 jt bersih; <em>payback</em> $= 18$ bulan).</p>
  <h4>Batas cakupan</h4>
  <p>Wajib divalidasi keuangan sebelum pengajuan anggaran final.</p>
  <h4>Keterkaitan</h4>
  <p>Aksi langsung pasca-membaca buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menunda hitungan awal berbulan-bulan sambil menunggu data sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Rujukan Kunci dan Penutup</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keempat standar dan buku pegangan primer Buku 41.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi edisi, tahun, dan peran tiap pustaka utama [S1–S4].</p>
  <h4>Poin bahasan</h4>
  <p>Empat rujukan utama: `[S1]` <strong>ISO 17359:2018</strong> (panduan umum penetapan program CM &amp; analisis biaya–manfaat), `[S2]` <strong>Mobley, R. K. (2002)</strong> (<em>An Introduction to Predictive Maintenance</em>, ed. 2, ISBN `978-0-7506-7531-4`), `[S3]` <strong>SMRP Best Practices Metrics &amp; BoK — Pilar 5</strong> (2024, `smrp.org`), dan `[S4]` <strong>ISO 13374-1:2003 / ISO 20816-3:2022</strong> (kerangka data &amp; kriteria evaluasi mesin industri).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Validitas pustaka primer $= 4/4 = 100\%$ terverifikasi relevan dan aktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar pustaka ini sebagai lampiran resmi pada <em>business case</em> manajemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari 4 rujukan primer, 2 adalah standar internasional ISO ($50\%$), 1 buku pegangan klasik ($25\%$), dan 1 kerangka metrik asosiasi ($25\%$) [S1–S4]. Latihan: bila ditambahkan 1 laporan keuangan internal pabrik, berapa persen proporsi sumber eksternal dari total 5 sumber? (jawaban: $4/5 = 80\%$).</p>
  <h4>Batas cakupan</h4>
  <p>Penyesuaian aturan pajak &amp; akuntansi merujuk kebijakan negara/perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 41.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan klaim angka ROI tanpa mencantumkan sumber standar atau asumsi dasarnya.</p>
  </details>
</details>
