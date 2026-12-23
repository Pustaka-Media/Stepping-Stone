<h1>Menguji Sebelum Gagal: Validasi, Verifikasi, dan Pengujian Produk</h1>

<p><strong>Bidang:</strong> 02. TEKNIK MESIN &nbsp;|&nbsp; <strong>Cabang:</strong> Konstruksi dan Perancangan Mekanikal &nbsp;|&nbsp; <strong>Rumpun:</strong> Metodologi Perancangan Produk &nbsp;|&nbsp; <strong>Nomor Buku:</strong> 67</p>

<p><strong>Batas Cakupan:</strong> Perbedaan verifikasi (produk sesuai spesifikasi) dan validasi (produk sesuai kebutuhan); jenis pengujian produk tingkat pengantar (fungsional, lingkungan, ketahanan, keamanan); Design Verification Plan and Report (DVP&amp;R); rencana pengujian berbasis standar; acceptance criteria dan ketertelusuran kebutuhan ke hasil uji; uji lapangan dan pengguna beta; manajemen kegagalan dan perubahan desain; uji ulang berbasis risiko; matriks hidup verifikasi; serta batas verifikasi dokumen tanpa uji fisik. TIDAK membahas design of experiment (DoE) dan statistika inferensial lanjutan (domain Matematika/Statistika), tidak membahas sertifikasi hukum rinci per negara secara menyeluruh, serta tidak menduplikasi agenda manajemen proyek rapat gerbang (milik Buku 69).</p>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[S1]</strong> Ulrich, K. T., Eppinger, S. D., &amp; Yang, M. C. (2020). <em>Product Design and Development</em> (ed. 7). McGraw-Hill Education. ISBN 978-1-260-04365-5.</li>
<li><strong>[S2]</strong> Pahl, G., Beitz, W., Feldhusen, J., &amp; Grote, K. H. (2007). <em>Engineering Design: A Systematic Approach</em> (ed. 3). Springer. ISBN 978-1-84628-318-5.</li>
<li><strong>[S3]</strong> Ullman, D. G. (2018). <em>The Mechanical Design Process</em> (ed. 6). David G. Ullman LLC / McGraw-Hill. ISBN 978-0-9993578-0-4.</li>
<li><strong>[S4]</strong> Dieter, G. E., &amp; Schmidt, L. C. (2013). <em>Engineering Design</em> (ed. 5). McGraw-Hill Education. ISBN 978-0-07-339814-3.</li>
<li><strong>[S5]</strong> ISO 9001:2015. <em>Quality management systems — Requirements</em> (klausa 8.3.4 pengendalian desain dan pengembangan). International Organization for Standardization.</li>
<li><strong>[S6]</strong> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (ed. 5). Wiley. ISBN 978-0-470-97981-5.</li>
</ol>

<h2>Daftar Bab Buku 67</h2>

<details>
<summary><h2>Bab 1: Perbedaan Verifikasi Sesuai Spesifikasi dan Validasi Sesuai Kebutuhan Pengguna</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan batas definisi fundamental antara verifikasi desain dan validasi produk menurut standar ISO 9001:2015 dan literatur rekayasa desain [S1][S5].</p>
  <details>
  <summary><h3>A. Definisi Verifikasi: Membangun Produk Sesuai Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Definisi Verifikasi: Membangun Produk Sesuai Spesifikasi&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendefinisikan verifikasi desain sebagai pembuktian objektif bahwa keluaran desain memenuhi seluruh persyaratan masukan.</p>
  <h4>Poin bahasan</h4><p>Pengertian verifikasi ('did we build the product right?'); bukti verifikasi berupa pengukuran dimensi, uji laboratorium, dan kalkulasi; rujukan ISO 9001:2015 klausa 8.3.4 [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi adalah perbandingan terukur antara nilai uji aktual $x_{\text{uji}}$ dan spesifikasi teknis $x_{\text{spek}}$ pada kondisi terkendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) ambil satu baris spesifikasi terukur; (2) tetapkan metode inspeksi atau pengujian; (3) catat hasil pengukuran objektif beserta ketidakpastian alat; (4) nyatakan LULUS jika masuk rentang izin [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spesifikasi pompa menyebut tinggi dorong minimum $H \ge 11.4\text{ m}$ pada debit $30\text{ L/menit}$. Uji bangku laboratorium mencatat $H = 12{,}1\text{ m}$, sehingga baris spesifikasi tersebut terverifikasi LULUS. Latihan: Tentukan apakah pemeriksaan diameter poros dengan mikrometer termasuk verifikasi atau validasi.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi tidak membuktikan bahwa spesifikasi itu sendiri sudah memuaskan kebutuhan pelanggan di lapangan.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan penyusunan dokumen DVP&amp;R pada Bab 2 dan matriks ketertelusuran pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap produk otomatis laku dan nyaman dipakai hanya karena semua dimensi gambar kerja lolos inspeksi.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Validasi: Memastikan Produk Memenuhi Kebutuhan Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Definisi Validasi: Memastikan Produk Memenuhi Kebutuhan Nyata&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan perbedaan validasi ('did we build the right product?') yang menguji kesesuaian produk terhadap skenario pakai pengguna sebenarnya.</p>
  <h4>Poin bahasan</h4><p>Pengertian validasi berdasarkan kebutuhan pengguna (voice of customer); contoh produk yang lolos verifikasi laboratorium namun gagal validasi lapangan; kaitan dengan uji pengguna beta [S1][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi menguji apakah tujuan penggunaan akhir tercapai di lingkungan nyata, termasuk faktor ergonomi, kebisingan, dan kemudahan perawatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi: (1) definisikan profil pengguna dan lingkungan kerja aktual; (2) rancang skenario pemakaian realistis; (3) amati interaksi pengguna dan kinerja produk; (4) kumpulkan bukti bahwa kebutuhan utama terpenuhi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bor tangan lolos uji verifikasi daya motor $500\text{ W}$ dan putaran $2800\text{ rpm}$, tetapi saat validasi di bengkel kayu pegangannya terlalu licin dan memicu kelelahan tangan setelah 10 menit. Latihan: Jelaskan perbedaan bukti yang dikumpulkan pada verifikasi versus validasi sebuah kursi kantor.</p>
  <h4>Batas Cakupan</h4><p>Uji pasar komersial dan riset pemasaran luas berada di luar fokus teknis Buku 67.</p>
  <h4>Keterkaitan</h4><p>Diperdalam secara praktis pada Bab 7 (uji lapangan terbatas) dan Bab 19 (pengguna beta).</p>
  <h4>Kesalahan umum</h4><p>Menyebut uji bangku internal oleh insinyur desain sendiri sebagai bukti validasi lengkap tanpa melibatkan pengguna sasaran.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Celah antara Spesifikasi Tertulis dan Konteks Pakai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengenali Celah antara Spesifikasi Tertulis dan Konteks Pakai&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi kasus ketika spesifikasi lolos 100% tetapi produk tetap ditolak pengguna akibat kebutuhan tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan implisit yang sering lupa ditulis (bising, getaran di tangan, panas lokal, berat saat diangkat); efek akumulasi variasi lingkungan lapangan [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Celah V&amp;V muncul ketika himpunan kebutuhan pengguna $\mathcal{N}$ tidak sepenuhnya tercakup oleh himpunan spesifikasi terukur $\mathcal{S}$ ($\mathcal{N} \not\subseteq \mathcal{S}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit celah: (1) sandingkan daftar keluhan produk terdahulu terhadap dokumen spesifikasi baru; (2) periksa kondisi ekstrem (panas, debu, tangan basah, pengguna pemula); (3) tambahkan spesifikasi yang terlewat sebelum pembekuan desain [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spesifikasi kotak alat hanya menulis 'tahan jatuh $1\text{ m}$' namun tidak menyebut 'tetap tertutup rapat saat jatuh'; akibatnya kotak tidak pecah (lulus spek) tetapi seluruh isinya tumpah (gagal validasi). Latihan: Sebutkan 2 kebutuhan implisit untuk sebuah pemanas air rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik wawancara etnografi pelanggan tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan penetapan kriteria penerimaan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menutup telinga terhadap keluhan pengguna hanya karena 'tidak ada di daftar spesifikasi awal'.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Model-V Sederhana untuk Produk Mekanikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Model-V Sederhana untuk Produk Mekanikal&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan pasangan langsung antara tahap perancangan di sisi kiri Model-V dan tahap pengujian di sisi kanan.</p>
  <h4>Poin bahasan</h4><p>Pasangan Kebutuhan Pengguna $\leftrightarrow$ Validasi Lapangan; Spesifikasi Produk $\leftrightarrow$ Verifikasi Sistem; Desain Detail Komponen $\leftrightarrow$ Uji Komponen [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri Model-V menjamin setiap tingkat keputusan desain memiliki mekanisme pembuktian uji yang sepadan sebelum rilis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) tulis kebutuhan pengguna di puncak kiri; (2) turunkan menjadi spesifikasi sistem dan spesifikasi komponen; (3) rencanakan uji komponen, uji sistem, dan validasi pengguna pada level yang sejajar di sisi kanan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pompa air, kebutuhan 'air mengalir deras di lantai dua' (validasi pengguna) diturunkan ke spek sistem 'head $12\text{ m}$ pada $30\text{ L/min}$' (verifikasi bangku uji) lalu ke spek komponen 'seal tahan $2\text{ bar}$' (uji tekan komponen). Latihan: Gambarkan pasangan 3 lapis Model-V untuk sebuah lampu meja lipat.</p>
  <h4>Batas Cakupan</h4><p>Versi pengantar hanya mencakup 3 tingkat dasar; manajemen sistem rekayasa dirgantara penuh berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka pikir keseluruhan matriks hidup pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memulai pengujian baru di akhir proyek secara acak tanpa mengaitkannya dengan tingkat spesifikasi yang diuji.</p>
  </details>
  <details>
  <summary><h3>E. Peran Pengujian Berjenjang dalam Menghemat Biaya Perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Peran Pengujian Berjenjang dalam Menghemat Biaya Perbaikan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan kegagalan yang tertangkap di uji komponen jauh lebih murah diperbaiki daripada kegagalan saat validasi akhir.</p>
  <h4>Poin bahasan</h4><p>Prinsip eskalasi biaya perubahan desain (aturan 1:10:100 secara kualitatif); pengujian sub-sistem sebelum merakit unit produksi penuh [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin lambat cacat ditemukan dalam siklus pengembangan, semakin besar biaya pengerjaan ulang alat, cetakan, dan penarikan produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi bertahap: (1) uji komponen berisiko tinggi lebih dulu (mis. seal, pegas, engsel); (2) lanjutkan ke uji rakitan subsistem; (3) selesaikan uji sistem utuh setelah risiko utama terkendali [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menemukan seal poros bocor pada uji bangku awal hanya menuntut ganti ukuran O-ring; menemukannya setelah 1.000 pompa dirakit menuntut pembongkaran total massal. Latihan: Tentukan komponen mana yang wajib diuji pertama kali pada sebuah mesin pencacah kecil.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan biaya finansial rinci berada pada Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sebelum masuk ke struktur dokumen DVP&amp;R pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menunggu seluruh bagian produk selesai dicetak sempurna baru mulai menguji fungsi paling berisiko.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Rencana Verifikasi dan Laporan Desain (DVP&R) sebagai Dokumen Uji Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan struktur baku dokumen Design Verification Plan and Report (DVP&R) yang menghubungkan rencana pengujian dengan bukti hasil aktual dalam satu lembar kerja terkendali [S4][S6].</p>
  <details>
  <summary><h3>A. Anatomi Kolom Wajib pada Tabel DVP&amp;R</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Anatomi Kolom Wajib pada Tabel DVP&amp;R&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali dan menyusun kolom inti dokumen DVP&amp;R sehingga dapat digunakan oleh tim desain maupun laboratorium uji.</p>
  <h4>Poin bahasan</h4><p>Kolom rencana (ID Uji, Deskripsi Uji, Spesifikasi Terkait, Metode/Standar, Kriteria Lulus, Jumlah Sampel, Penanggung Jawab) dan kolom laporan (Hasil Aktual, Tanggal, Status LULUS/GAGAL, Catatan Deviasi) [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>DVP&amp;R adalah dokumen hidup dua-bagian: sisi kiri diisi **sebelum** pengujian dimulai (rencana), sisi kanan diisi **setelah** pengujian selesai (laporan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) buat header identitas produk, versi, dan tanggal; (2) isi seluruh kolom rencana untuk tiap spesifikasi penting; (3) kunci kriteria lulus bersama penanggung jawab desain; (4) isi kolom hasil aktual lengkap dengan rujukan lampiran foto/data [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu baris DVP&amp;R pompa: `T-01 | Uji Head-Debit | Spec S-02 | ISO 9906 | H >= 11,4 m @ 30 L/min | n=3 | Aktual: 12,1; 11,9; 12,0 m | LULUS`. Latihan: Rancang 1 baris DVP&amp;R lengkap untuk uji ketahanan tombol sakelar.</p>
  <h4>Batas Cakupan</h4><p>Format tabel netral industri; templat internal otomotif tertentu mungkin menambah kolom nomor biaya atau fasilitas uji.</p>
  <h4>Keterkaitan</h4><p>Diterapkan penuh pada studi pompa air Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan kolom kriteria penerimaan saat membuat rencana sehingga hasil uji nanti ditafsirkan secara subjektif.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan Peran Plan (DVP) dan Report (DVR) pada Siklus Revisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Membedakan Peran Plan (DVP) dan Report (DVR) pada Siklus Revisi&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelola revisi DVP&amp;R agar hasil uji versi lama tidak pernah tercampur dengan hasil uji desain yang sudah diubah.</p>
  <h4>Poin bahasan</h4><p>Penandaan nomor revisi desain pada setiap baris hasil uji; pengarsipan baris gagal (jangan dihapus!) saat dilakukan uji ulang; tanda tangan persetujuan penutupan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan ketertelusuran DVP&amp;R: satu baris gagal (`GAGAL`) harus tetap tercatat dan dirujuk oleh baris uji ulang baru (`T-01-R1`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengelolaan revisi: (1) saat sampel gagal uji, ubah status baris menjadi `GAGAL` dan catat penyebabnya; (2) setelah desain diperbaiki, tambahkan baris uji ulang dengan kode sampel dan versi desain baru; (3) jangan menimpa data uji lama [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila uji `T-04` (uji jatuh) gagal pada sampel revisi A karena retak sudut, baris `T-04` tetap berstatus `GAGAL` dan uji setelah penambahan rusuk pengaku dicatat sebagai `T-04-R1 (Rev B) — LULUS`. Latihan: Jelaskan mengapa menghapus baris gagal merusak proses audit mutu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen persyaratan PLM skala besar.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan Bab 17 (mengelola perubahan akibat gagal uji).</p>
  <h4>Kesalahan umum</h4><p>Menimpa hasil gagal lama dengan angka lulus baru sehingga jejak sejarah kegagalan desain hilang.</p>
  </details>
  <details>
  <summary><h3>C. Menetapkan Urutan Eksekusi Uji untuk Menghemat Sampel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menetapkan Urutan Eksekusi Uji untuk Menghemat Sampel&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengurutkan pengujian dari non-destruktif menuju destruktif agar satu set sampel dapat dimanfaatkan secara maksimal.</p>
  <h4>Poin bahasan</h4><p>Pemisahan uji non-destruktif (dimensi, fungsional, kebisingan) dari uji destruktif (uji jatuh, uji beban patah, uji umur ekstrem); penyusunan matriks alokasi sampel [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan standar: $\text{Inspeksi Awal} \to \text{Uji Fungsional} \to \text{Uji Lingkungan Ringan} \to \text{Uji Ketahanan/Destruktif}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penjadwalan: (1) kelompokkan uji berdasarkan sifat merusak sampel; (2) jadwalkan semua uji tidak merusak terlebih dahulu; (3) pisahkan sampel khusus untuk uji yang merusak atau mengubah kondisi material (seperti uji semprot garam) [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 5 sampel pompa, semua 5 unit menjalani uji dimensi dan uji head-debit lebih dulu; setelah itu 3 unit dialihkan ke uji ketahanan 500 jam dan 2 unit ke uji beban listrik abnormal/destruktif. Latihan: Tentukan urutan yang benar antara uji tarik putus, inspeksi dimensi, dan uji beban elastis.</p>
  <h4>Batas Cakupan</h4><p>Pada uji tertentu yang sensitif terhadap riwayat stres, tetap diperlukan sampel baru tak terpakai.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan efisiensi biaya pengujian pada rencana uji berbasis standar (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji jatuh di hari pertama sehingga seluruh sampel penyok dan tidak bisa lagi dipakai mengukur kinerja dasar.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Penanggung Jawab, Fasilitas, dan Bukti Lampiran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan Penanggung Jawab, Fasilitas, dan Bukti Lampiran&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan setiap baris DVP&amp;R memiliki pemilik tugas tunggal, metode alat yang jelas, serta tautan bukti mentah.</p>
  <h4>Poin bahasan</h4><p>Daftar alat ukur terkalibrasi; peran insinyur desain vs teknisi lab; format penyimpanan foto, grafik log data, dan berita acara uji [S5][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti objektif uji minimum memuat: nomor seri sampel, tanggal uji, nama penguji, ID alat ukur, dan berkas data mentah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kelengkapan: (1) tulis nama individu (bukan nama tim umum) pada kolom PIC; (2) pastikan rentang alat ukur cocok dengan nilai spesifikasi; (3) simpan foto kondisi sebelum dan sesudah uji [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji arus puncak pompa mencatat `Alat: Clamp Meter ID CM-04 (Kalibrasi s.d. 2027-06) | PIC: Teknisi Lab | Lampiran: log_T02_S1.csv`. Latihan: Sebutkan risiko jika laporan hanya menulis kata 'OK' tanpa angka terukur dan foto.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi laboratorium formal ISO/IEC 17025 hanya disinggung sebagai standar rujukan lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mendukung verifikasi dokumen pada gerbang tinjauan Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Menunjuk 'Semua Tim' sebagai penanggung jawab sehingga baris uji penting tidak pernah dikerjakan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Status Kemajuan DVP&amp;R untuk Rapat Tinjauan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Ringkasan Status Kemajuan DVP&amp;R untuk Rapat Tinjauan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung indikator ringkas kesiapan pengujian (persen teruji, persen lulus, jumlah masalah terbuka) dari tabel DVP&amp;R.</p>
  <h4>Poin bahasan</h4><p>Indikator cakupan uji ($C_{\text{uji}}$), rasio kelulusan ($P_{\text{lulus}}$), dan pengelompokan temuan terbuka berdasarkan tingkat keparahan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan total $N = 24$ uji, teruji $N_t = 24$, dan lulus $N_p = 22$: cakupan $C_{\text{uji}} = 100.0\%$, tingkat kelulusan $P_{\text{lulus}} = 91.7\%$, dan terdapat $2$ temuan terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaporan: (1) hitung jumlah baris per status (`Belum`, `Berjalan`, `LULUS`, `GAGAL`); (2) pisahkan kegagalan keselamatan (kritis) dari deviasi kosmetik (minor); (3) sampaikan ringkasan 1 slide pada rapat tinjauan desain [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melaporkan `24/24 uji selesai (100%), 22 LULUS (91,7%), 2 GAGAL minor` jauh lebih jujur dan informatif dibanding sekadar berkata 'hampir siap'. Latihan: Tentukan apakah produk boleh dirilis bila terdapat 1 status GAGAL pada uji keselamatan listrik meski tingkat kelulusan 96%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan keputusan manajemen risiko rilis pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi antarmuka pelaporan menuju Bab 10 (hubungan V&amp;V dengan Buku 69).</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan baris yang belum selesai dari perhitungan persentase kelulusan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Jenis Pengujian Produk: Fungsional, Lingkungan, Ketahanan, dan Keamanan Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan empat keluarga pengujian produk mekanikal utama beserta tujuan dan contoh praktisnya pada tingkat pengantar [S1][S4][S6].</p>
  <details>
  <summary><h3>A. Pengujian Fungsional: Kinerja Inti pada Kondisi Normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengujian Fungsional: Kinerja Inti pada Kondisi Normal&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang uji fungsional untuk membuktikan fungsi kerja utama produk pada suhu ruang dan beban nominal.</p>
  <h4>Poin bahasan</h4><p>Uji kinerja pokok (aliran, gaya, torsi, kecepatan, konsumsi daya, efisiensi); verifikasi mode kerja dan batas kontrol; kondisi suhu laboratorium normal [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji fungsional membandingkan keluaran terukur $y$ terhadap spesifikasi nominal $y_0 \pm \Delta y$ pada lingkungan standar ($20$–$25^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) identifikasi fungsi utama produk; (2) tetapkan input kerja normal (tegangan, tekanan, kecepatan); (3) ukur seluruh parameter keluaran utama; (4) catat perilaku anomali seperti suara aneh atau getaran berlebih [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji fungsional pompa air mengukur debit ($\text{L/menit}$), tinggi dorong ($\text{m}$), dan arus listrik ($\text{A}$) pada tegangan nominal $220\text{ V}$. Latihan: Tulis 2 parameter uji fungsional untuk sebuah bor meja mini.</p>
  <h4>Batas Cakupan</h4><p>Uji kondisi ekstrem panas/dingin masuk kelompok lingkungan (subbab 3B).</p>
  <h4>Keterkaitan</h4><p>Menjadi lapis pengujian pertama pada urutan non-destruktif Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah mesin menyala ('hidup/mati') tanpa mengukur angka kinerja terhadap spesifikasi.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Lingkungan: Suhu, Kelembapan, Debu, dan Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengujian Lingkungan: Suhu, Kelembapan, Debu, dan Air&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali paparan lingkungan yang berpotensi menurunkan kinerja mekanis, elastomer, maupun kelistrikan produk.</p>
  <h4>Poin bahasan</h4><p>Suhu tinggi/rendah dan siklus termal; kelembapan dan korosi ringan; masuknya debu dan percikan air (konsep kode IP); getaran transportasi [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kode perlindungan IP (Ingress Protection) menggunakan dua angka: digit pertama untuk benda padat/debu (0–6), digit kedua untuk cairan (0–8) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemilihan uji: (1) petakan tempat penyimpanan, pengiriman, dan penggunaan produk (indoor kering vs outdoor basah); (2) pilih paparan lingkungan yang relevan saja; (3) periksa kinerja fungsional sebelum, selama, dan sesudah paparan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa taman luar ruangan minimal memerlukan perlindungan cipratan air (mis. IPX4) dan uji penyimpanan suhu panas $50^\circ\text{C}$ agar seal karet tidak mengeras atau bocor. Latihan: Tentukan paparan lingkungan apa yang paling relevan untuk timbangan dapur elektronik.</p>
  <h4>Batas Cakupan</h4><p>Pengujian lingkungan skala laboratorium tersertifikasi (thermal shock chamber penuh) hanya diulas sekilas.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas klaim produk pada lembar spesifikasi dan manual pengguna.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji semprot garam laut selama 1.000 jam untuk produk interior kering sehingga membuang biaya tanpa manfaat.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Ketahanan (Endurance/Durability): Beban Berulang dan Keausan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengujian Ketahanan (Endurance/Durability): Beban Berulang dan Keausan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merencanakan uji durabilitas sederhana untuk menilai apakah komponen aus, kendor, atau patah sebelum umur desain tercapai.</p>
  <h4>Poin bahasan</h4><p>Uji siklus buka-tutup (engsel, sakelar, kait); uji jalan kontinu (motor, pompa, bantalan); deteksi keausan, kebocoran, dan penurunan performa seiring waktu [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi uji siklus kontinu: $t = \frac{N_{\text{siklus}}}{f_{\text{siklus}} \times 3600}$ jam. Untuk $100,000$ siklus pada frekuensi $2\text{ Hz}$, lama uji adalah $13.89$ jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dasar: (1) tentukan estimasi jumlah siklus pakai selama masa garansi; (2) tetapkan frekuensi uji yang masih realistis (tidak memicu panas tak wajar); (3) jadwalkan pengukuran berkala di awal, tengah, dan akhir uji [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engsel pintu lemari yang ditargetkan bertahan 10 tahun ($\sim 50.000$ siklus buka-tutup) diuji dengan aktuator pada kecepatan $0{,}5\text{ Hz}$ ($\approx 27{,}8\text{ jam}$) untuk mengecek apakah kelonggaran atau patah lelah muncul. Latihan: Hitung lama uji jika frekuensi dinaikkan menjadi $1{,}0\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan statistik Weibull dan ekstrapolasi uji dipercepat penuh diulas sekilas pada Bab 13 dan di luar cakupan mendalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan kriteria henti uji ketahanan pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mempercepat frekuensi uji siklus plastik $10\times$ lipat hingga sampel meleleh akibat panas gesekan yang tak pernah terjadi di pemakaian nyata.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Keamanan: Beban Abnormal, Panas, dan Risiko Cedera</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengujian Keamanan: Beban Abnormal, Panas, dan Risiko Cedera&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan skenario kegagalan berbahaya yang harus diuji agar produk tidak melukai pengguna meskipun disalahgunakan secara ringan.</p>
  <h4>Poin bahasan</h4><p>Uji beban lebih statik (overload); uji rotor terkunci (locked-rotor) pada motor; suhu permukaan sentuh maksimum; uji kestabilan guling dan pelindung jari [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas keselamatan umumnya mewajibkan tidak adanya bahaya api, sengatan listrik, atau lontaran serpihan tajam saat kondisi abnormal terjadi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan: (1) tinjau daftar bahaya mekanis/listrik (selaras dengan DfS Buku 65); (2) rancang uji kondisi terburuk yang masuk akal (mis. saluran pompa tersumbat); (3) pastikan mekanisme pengaman (sekring termal, katup pelepas) bekerja [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji rotor terkunci pompa menahan putaran impeller selama durasi standar untuk memastikan pemutus termal memutus listrik sebelum gulungan motor terbakar. Latihan: Sebutkan 2 uji keamanan penting untuk sebuah gergaji meja bengkel.</p>
  <h4>Batas Cakupan</h4><p>Pengujian keselamatan wajib bersertifikasi resmi dibahas lebih lanjut pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan prinsip fail-safe pada Blueprint Buku 65.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji produk pada kondisi pemakaian ideal dan mengabaikan potensi salah pakai umum oleh pengguna awam.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Kombinasi Uji yang Proporsional dengan Risiko Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Memilih Kombinasi Uji yang Proporsional dengan Risiko Produk&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyeleksi subset pengujian yang paling bernilai dari keempat kategori sesuai tingkat risiko dan biaya proyek.</p>
  <h4>Poin bahasan</h4><p>Prioritas uji berbasis dampak kegagalan (keselamatan tertinggi, lalu fungsi inti, lalu durabilitas dan lingkungan); pembuatan matriks uji ringkas [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat risiko kualitatif = $\text{Dampak Kegagalan} \times \text{Kemungkinan Terjadi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyaringan: (1) identifikasi 3 mode kegagalan paling berbahaya atau paling mahal klaim garansinya; (2) pastikan ketiganya memiliki uji langsung di DVP&amp;R; (3) pangkas uji kosmetik berlebihan pada proyek anggaran ketat [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk produk mainan plastik sederhana tanpa motor, uji keamanan tepi tajam dan uji jatuh menduduki prioritas tertinggi; uji termal motor tentu tidak berlaku. Latihan: Urutkan prioritas 4 kategori uji untuk sebuah helm keselamatan sepeda.</p>
  <h4>Batas Cakupan</h4><p>Panduan pemilihan tingkat pengantar; bukan pengganti standar uji wajib pemerintah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebelum membahas standar produk resmi di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyalin seluruh daftar uji dari proyek produk lain yang berbeda risiko dan fungsi tanpa penyaringan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Rencana Pengujian berbasis Standar Produk yang Berlaku</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu cara mengidentifikasi, membaca ruang lingkup, dan menerjemahkan standar nasional/internasional (SNI, ISO, IEC, ASTM) ke dalam baris pengujian DVP&R [S4][S5].</p>
  <details>
  <summary><h3>A. Mengenal Hierarki Standar: Wajib Regulasi vs Sukarela Industri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengenal Hierarki Standar: Wajib Regulasi vs Sukarela Industri&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan standar wajib (diatur undang-undang/pemerintah) dari standar konsensus sukarela yang dipakai sebagai rujukan mutu.</p>
  <h4>Poin bahasan</h4><p>Contoh lembaga: BSN (SNI), ISO, IEC, ASTM, ASME; perbedaan regulasi keselamatan wajib (SNI wajib/CE/UL) dibanding standar kinerja komersial [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan standar wajib bersifat mutlak sebelum produk boleh dipasarkan secara legal di yurisdiksi terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan awal: (1) tentukan negara/wilayah pasar tujuan; (2) identifikasi kategori produk (elektronik, bejana tekan, mainan, pompa); (3) periksa daftar standar wajib berlaku; (4) tambahkan standar kinerja sukarela untuk keunggulan bersaing [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setrika listrik yang dijual di Indonesia harus memenuhi ketentuan SNI keselamatan peralatan listrik rumah tangga (berbasis seri IEC 60335), sedangkan efisiensi uapnya dapat mengacu ke standar kinerja sukarela. Latihan: Sebutkan satu lembaga standar internasional untuk pengujian sifat material logam.</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak menerjemahkan klausul hukum negara tertentu secara penuh; selalu verifikasi edisi aktif terbaru dari lembaga resmi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengujian keamanan wajib pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan edisi standar kedaluwarsa (mis. versi 15 tahun lalu) yang telah dicabut atau diperbarui.</p>
  </details>
  <details>
  <summary><h3>B. Menerjemahkan Klausul Standar menjadi Prosedur Uji Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menerjemahkan Klausul Standar menjadi Prosedur Uji Laboratorium&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengubah teks persyaratan abstrak pada dokumen standar menjadi instruksi kerja langkah demi langkah untuk teknisi.</p>
  <h4>Poin bahasan</h4><p>Membaca bagian Scope, Normative References, Test Apparatus, Test Procedure, dan Acceptance Criteria; menghindari salah tafsir satuan dan kondisi prapengondisian [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap klausul standar yang dirujuk wajib dipetakan menjadi `(Nomor Klausul, Alat, Langkah, Kriteria Lulus)` di DVP&amp;R.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerjemahan: (1) salin nomor klausul dan tahun edisi standar persis; (2) daftar alat khusus yang disyaratkan (mis. palu impak standar); (3) catat suhu/kelembapan prapengondisian sebelum uji; (4) tulis langkah uji yang tidak ambigu [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klausul uji perlindungan jari standar diterjemahkan menjadi: 'Tekan probe jari uji standar (jointed test finger) dengan gaya $10\text{ N}$ ke seluruh celah ventilasi; probe tidak boleh menyentuh bagian bertegangan atau komponen berputar'. Latihan: Ubah kalimat 'tahan getaran jalan raya' menjadi deskripsi prosedur uji yang terukur.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan jasa akreditasi laboratorium uji pihak ketiga.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kejelasan kolom Metode pada DVP&amp;R Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'Uji sesuai standar ISO/SNI' di tabel DVP&amp;R tanpa menyebut nomor klausul atau versi tahunnya.</p>
  </details>
  <details>
  <summary><h3>C. Uji Pendahuluan Internal (Pre-Compliance) Sebelum Lab Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji Pendahuluan Internal (Pre-Compliance) Sebelum Lab Eksternal&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan uji saringan internal berbiaya murah agar produk tidak gagal berulang kali di laboratorium sertifikasi berbayar mahal.</p>
  <h4>Poin bahasan</h4><p>Peran pre-compliance test untuk menangkap kegagalan mencolok lebih dini; perbandingan biaya uji internal versus uji ulang resmi pihak ketiga; persiapan sampel dan dokumen [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Keberhasilan uji pre-compliance menekan risiko penundaan jadwal rilis akibat iterasi gagal di lab eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan: (1) tandai klausul standar yang paling sering memicu kegagalan (suhu naik berlebih, jarak rambat listrik, uji jatuh); (2) buat uji tiruan sederhana di bengkel sendiri; (3) perbaiki kekurangan sebelum mengirim unit resmi ke lab eksternal [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mengirim pompa ke laboratorium sertifikasi IPX4, tim menyemprot sampel dengan nozel air sederhana selama 10 menit dan membuka casing untuk memeriksa rembesan air. Latihan: Sebutkan 2 kelemahan produk yang paling mudah dicek secara internal sebelum uji resmi.</p>
  <h4>Batas Cakupan</h4><p>Hasil uji internal tidak pernah menggantikan sertifikat uji resmi yang diminta regulator.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip deteksi dini Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Mengirim prototipe pertama langsung ke lab sertifikasi tanpa pernah diuji sendiri sehingga biaya uji hangus karena cacat sepele.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Rencana Uji Bila Tidak Ada Standar Khusus Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Rencana Uji Bila Tidak Ada Standar Khusus Produk&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu meminjam logika standar terdekat yang relevan (analogous standard) dan mendokumentasikan dasar pemilihannya untuk produk baru inovatif.</p>
  <h4>Poin bahasan</h4><p>Mengadaptasi metode uji dari produk sejenis atau komponen penyusunnya; memisahkan standar uji internal perusahaan dari standar eksternal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Standar uji internal harus mencantumkan justifikasi rasional dari lingkungan pakai nyata (mis. profil getaran, beban maksimum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah adaptasi: (1) cari kategori produk paling dekat yang sudah memiliki standar; (2) ambil metode uji mekanis yang relevan (mis. uji jatuh atau siklus suhu); (3) sesuaikan angka beban agar cocok dengan kondisi pakai produk baru; (4) dokumentasikan sebagai 'Internal Test Spec' [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk alat penyiram tanaman otomatis inovatif tanpa standar spesifik, tim meminjam uji percikan air IPX4 dari peralatan listrik luar ruang dan uji tekanan selang dari standar katup air rumah tangga. Latihan: Tentukan standar analog untuk menguji kekuatan braket gantung panel surya mini.</p>
  <h4>Batas Cakupan</h4><p>Tetap wajib mengecek regulasi keselamatan listrik/bahan berbahaya umum bila berlaku.</p>
  <h4>Keterkaitan</h4><p>Mendukung penetapan kriteria penerimaan pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menolak membuat rencana pengujian sama sekali dengan alasan 'produk ini baru dan belum ada SNI-nya'.</p>
  </details>
  <details>
  <summary><h3>E. Mendokumentasikan Versi dan Pengecualian Standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mendokumentasikan Versi dan Pengecualian Standar&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencatat secara transparan edisi standar yang dipakai beserta setiap penyimpangan atau pengecualian prosedur uji.</p>
  <h4>Poin bahasan</h4><p>Pencatatan tahun rilis standar, klausul yang dikecualikan ('not applicable'), dan alasan teknis pengecualian (mis. produk tanpa baterai) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Penulisan rujukan baku wajib menyertakan kode dan tahun, misalnya `ISO 9906:2012` (bukan sekadar `ISO 9906`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist dokumentasi: (1) cantumkan nomor, tahun, dan judul singkat standar di halaman depan DVP&amp;R; (2) tandai klausul `N/A` beserta alasannya; (3) perbarui bila standar mengalami revisi sebelum produksi massal [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada DVP&amp;R pompa manual tanpa motor listrik, seluruh klausul uji isolasi listrik diberi status `N/A — Produk digerakkan tangan tanpa sumber listrik`. Latihan: Mengapa penting mencatat tanggal pemeriksaan edisi standar pada dokumen proyek?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata cara pengajuan sertifikasi impor/ekspor.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membahas kriteria penerimaan terukur pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kolom klausul kosong begitu saja tanpa membedakan antara 'tidak berlaku' dan 'belum diuji'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kriteria Penerimaan (Acceptance Criteria) Terukur untuk Tiap Kebutuhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik merumuskan batas lulus/gagal yang tajam, objektif, dan bebas ambiguitas sehingga dua penguji berbeda akan mengambil putusan yang identik [S1][S3].</p>
  <details>
  <summary><h3>A. Ciri Kriteria Penerimaan yang Baik (Terukur, Objektif, Terikat Kondisi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Ciri Kriteria Penerimaan yang Baik (Terukur, Objektif, Terikat Kondisi)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengubah pernyataan kebutuhan kabur ('kuat', 'awet', 'tidak bising') menjadi angka terukur lengkap dengan satuan dan kondisi uji.</p>
  <h4>Poin bahasan</h4><p>Menghindari kata sifat subjektif; mencantumkan nilai ambang, rentang toleransi, satuan SI, dan kondisi pengukuran (jarak, suhu, beban) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur baku kriteria: `[Parameter] [Operator ≤/≥/=] [Nilai + Satuan] pada [Kondisi Uji Spesifik]`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penulisan: (1) hapus kata sifat kabur; (2) pilih besaran fisik yang dapat diukur alat; (3) tetapkan batas angka dan satuannya; (4) sebutkan kondisi uji dan jumlah sampel yang harus memenuhi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Pompa tidak bising' diubah menjadi 'Tingkat tekanan suara $\le 62\text{ dBA}$ diukur pada jarak $1{,}0\text{ m}$ di ruang terbuka saat beroperasi pada titik nominal $30\text{ L/min}$'. Latihan: Ubah kebutuhan 'pegangan alat harus kuat dan tidak mudah patah' menjadi kriteria penerimaan terukur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik penerimaan lot produksi massal (AQL sampling).</p>
  <h4>Keterkaitan</h4><p>Menghindari jebakan penetapan kriteria terlambat yang dibahas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'performa memuaskan' atau 'tidak panas saat dipegang' di kolom kriteria lulus DVP&amp;R.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan Batas Nilai Target, Toleransi, dan Batas Kritis (Hard vs Soft)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menetapkan Batas Nilai Target, Toleransi, dan Batas Kritis (Hard vs Soft)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan ambang wajib yang tidak boleh ditawar (must-pass/hard limit) dari target ideal yang masih bisa dinegosiasikan (target/soft limit).</p>
  <h4>Poin bahasan</h4><p>Konsep nilai marginal (batas minimum diterima) versus nilai ideal (target unggulan) seperti pada matriks spesifikasi Ulrich-Eppinger [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh rentang: Target ideal $H \ge 12{,}5\text{ m}$; batas wajib minimum (marginal) $H \ge 11{,}4\text{ m}$; di bawah $11{,}4\text{ m}$ dinyatakan GAGAL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) beri label `Kritis / Wajib` untuk syarat keselamatan, legal, dan antarmuka fisik; (2) beri label `Target` untuk keunggulan performa sekunder; (3) komunikasikan klasifikasi ini sebelum uji dimulai [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada bor tangan, suhu pegangan $\le 45^\circ\text{C}$ adalah batas wajib keamanan, sedangkan bobot $\le 1{,}4\text{ kg}$ adalah target ergonomi yang masih dapat diterima di $1{,}5\text{ kg}$ bila daya meningkat. Latihan: Klasifikasikan kriteria warna cat dan kriteria tahan bocor pada sebuah tangki air.</p>
  <h4>Batas Cakupan</h4><p>Pengambilan keputusan deviasi batas lunak tetap melibatkan tinjauan desain Buku 69.</p>
  <h4>Keterkaitan</h4><p>Membantu penentuan keputusan rilis bersisa risiko pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan setiap kriteria kosmetik minor sama kaku seperti kriteria keselamatan hingga menahan peluncuran produk tanpa alasan.</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Kuantitatif untuk Uji Kualitatif (Skala Penilaian &amp; Rubrik)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kriteria Kuantitatif untuk Uji Kualitatif (Skala Penilaian &amp; Rubrik)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun rubrik pengamatan terstruktur untuk hal-hal yang sulit diukur langsung dengan sensor, seperti kenyamanan pegangan atau kemudahan buka tutup.</p>
  <h4>Poin bahasan</h4><p>Penggunaan skala terdefinisi jelas (mis. skor 1–5 dengan deskripsi perilaku per angka); definisi batas cacat kosmetik (goresan terlihat dari jarak $50\text{ cm}$ selama $5\text{ detik}$) [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan rubrik: setiap skor harus memiliki contoh kondisi fisik nyata agar tidak bergantung selera pribadi penguji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) definisikan apa arti skor terendah, tengah, dan tertinggi secara fisik; (2) tetapkan skor rata-rata minimum (mis. $\ge 4/5$) dan skor minimum tak boleh ada (mis. tidak boleh ada skor $1$); (3) uji coba rubrik oleh dua penguji [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kriteria kehalusan tutup klip: 'Skor 5 = terbuka satu tangan mulus; Skor 3 = butuh dorongan agak kuat tapi tidak sakit; Skor 1 = macet/tajam melukai jari. Lulus jika $\ge 4$ oleh minimal 4 dari 5 penguji'. Latihan: Buat rubrik 3 tingkat untuk menilai keterbacaan label peringatan.</p>
  <h4>Batas Cakupan</h4><p>Rubrik bukan pengganti instrumen ukur bila parameter sebenarnya bisa diukur (seperti gaya tekan dalam Newton).</p>
  <h4>Keterkaitan</h4><p>Sangat berguna pada uji validasi pengguna Bab 7 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai skala 1–5 kosong tanpa penjelasan tertulis apa beda antara angka 3 dan angka 4.</p>
  </details>
  <details>
  <summary><h3>D. Mempertimbangkan Ketidakpastian Alat Ukur di Sekitar Batas Lulus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mempertimbangkan Ketidakpastian Alat Ukur di Sekitar Batas Lulus&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mewaspadai hasil pengukuran yang jatuh sangat dekat dengan garis batas lulus/gagal akibat ketidakpastian alat ukur.</p>
  <h4>Poin bahasan</h4><p>Konsep zona abu-abu (guard band) di dekat batas spesifikasi; pentingnya resolusi alat ukur lebih halus minimal $10\times$ dari toleransi (aturan 10:1 secara praktis) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika batas maksimum adalah $L_{\text{max}}$ dan ketidakpastian alat ukur $\pm U$, hasil $x$ berada di zona aman bila $x + U \le L_{\text{max}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kehati-hatian: (1) ketahui ketelitian alat ukur yang dipakai; (2) hindari memakai penggaris $1\text{ mm}$ untuk memverifikasi toleransi $\pm 0{,}2\text{ mm}$; (3) bila hasil tepat di garis batas, ulangi dengan alat lebih presisi atau perbanyak sampel [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batas kebisingan adalah $\le 62{,}0\text{ dBA}$. Jika sound level meter memiliki ketidakpastian $\pm 1{,}0\text{ dBA}$ dan layar menunjukkan $61{,}8\text{ dBA}$, status sebenarnya belum aman karena nilai asli bisa mencapai $62{,}8\text{ dBA}$. Latihan: Pilih alat ukur paling tepat (penggaris, jangka sorong, atau mikrometer) untuk memeriksa diameter $20{,}00 \pm 0{,}02\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi ketidakpastian GUM penuh (ISO/IEC Guide 98-3).</p>
  <h4>Keterkaitan</h4><p>Menjamin kejujuran laporan hasil aktual pada DVP&amp;R Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka batas lulus persis tanpa mengecek apakah alat ukur memiliki resolusi yang layak.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Berbasis Kriteria Henti &amp; Zero-Failure pada Uji Sampel Kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kriteria Berbasis Kriteria Henti &amp; Zero-Failure pada Uji Sampel Kecil&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan secara sederhana arti 'semua 5 sampel lulus tanpa gagal' dari sudut pandang keyakinan keandalan konsep.</p>
  <h4>Poin bahasan</h4><p>Rumus tingkat keyakinan tanpa kegagalan (zero-failure confidence): $C = 1 - R^n$; keterbatasan sampel sangat kecil ($n=1$ atau $n=2$) dalam menjamin mutu produksi massal [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $n = 5$ sampel lulus semua tanpa gagal pada target keandalan $R = 0{,}80$, tingkat keyakinan statistiknya adalah $C = 1 - 0{,}80^5 = 67.2\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah interpretasi: (1) catat berapa jumlah sampel $n$ yang diuji; (2) hitung atau periksa berapa besar keyakinan yang sebenarnya diperoleh; (3) nyatakan jujur di laporan bila $n$ masih terlalu kecil untuk klaim keandalan $99\%$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji hanya $n = 1$ sampel yang kebetulan lulus uji 100 jam tidak membuktikan keandalan populasi $95\%$ (keyakinan untuk $R=0{,}95, n=1$ hanya $5\%$!). Latihan: Hitung tingkat keyakinan untuk $R = 0{,}90$ apabila $n = 10$ sampel semuanya lulus tanpa gagal.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pengenalan intuisi statistik dasar; perhitungan sampel Weibull/binomial penuh merujuk ke bidang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan perbedaan sampel prototipe vs produksi awal pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim produk '100% bebas gagal seumur hidup' hanya karena 2 unit prototipe lulus uji laboratorium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ketertelusuran Kebutuhan ke Hasil Uji dalam Matriks Verifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membangun Requirements Verification Matrix (RVM) yang memastikan tidak ada satu pun kebutuhan pengguna atau spesifikasi teknis yang terlewat tanpa bukti uji [S2][S4].</p>
  <details>
  <summary><h3>A. Konsep Matriks Ketertelusuran Dua Arah (Bidirectional Traceability)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konsep Matriks Ketertelusuran Dua Arah (Bidirectional Traceability)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menelusuri maju dari kebutuhan menuju hasil uji, serta mundur dari sebuah uji kembali ke alasan kebutuhannya.</p>
  <h4>Poin bahasan</h4><p>Ketertelusuran maju (forward: mencegah kebutuhan tanpa uji) dan mundur (backward: mencegah uji sia-sia tanpa kebutuhan jelas); tautan ID unik tiap baris [S2][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai ID baku: `REQ-01` (Kebutuhan) $\to$ `SPEC-01` (Spesifikasi) $\to$ `TEST-01` (Baris DVP&amp;R) $\to$ `EVD-01` (Bukti Hasil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit dua arah: (1) periksa setiap `REQ` memiliki minimal satu `SPEC` dan `TEST`; (2) periksa setiap `TEST` merujuk ke minimal satu `SPEC` atau regulasi wajib; (3) lengkapi celah yang ditemukan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penelusuran maju menemukan bahwa `REQ-07` ('mudah dibawa satu tangan') belum memiliki `SPEC` maupun `TEST`, sehingga ditambahkan `SPEC-07` ('bobot $\le 3{,}5\text{ kg}$') dan `TEST-07` ('penimbangan digital'). Latihan: Temukan potensi uji mubazir jika sebuah `TEST` tidak merujuk ke satu pun kebutuhan atau standar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada spreadsheet matriks sederhana untuk proyek rekayasa skala kecil–menengah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Model-V Bab 1D dengan matriks hidup Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Membuat daftar kebutuhan di Word dan tabel uji di Excel tanpa kode ID penghubung antar keduanya.</p>
  </details>
  <details>
  <summary><h3>B. Empat Metode Verifikasi: Uji (Test), Analisis, Inspeksi, dan Demonstrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Empat Metode Verifikasi: Uji (Test), Analisis, Inspeksi, dan Demonstrasi&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih metode pembuktian paling efisien untuk setiap baris matriks tanpa memaksa semua hal masuk ke laboratorium uji fisik.</p>
  <h4>Poin bahasan</h4><p>T (Test: pengukuran di bawah beban), A (Analysis: hitungan tangan/simulasi), I (Inspection: cek visual/gambar/dokumen), D (Demonstration: peragaan fungsi sederhana tanpa alat ukur rumit) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Metode `I-A-D-T` digunakan sesuai sifat parameter: pilih metode paling murah yang tetap cukup meyakinkan dan sah menurut standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penetapan metode: (1) untuk geometri/label/material sertifikat $\to$ Inspection; (2) untuk dimensi/berat/nyala tombol $\to$ Inspection/Demonstration; (3) untuk beban/umur/keamanan kritis $\to$ Test (didukung Analysis awal) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pompa air, warna bodi dicek lewat `Inspection`, sakelar hidup/mati lewat `Demonstration`, estimasi awal tegangan poros lewat `Analysis`, dan tinggi dorong air serta uji bocor wajib lewat `Test`. Latihan: Tentukan metode paling tepat untuk memverifikasi kelengkapan isi kotak buku panduan.</p>
  <h4>Batas Cakupan</h4><p>Batas klaim verifikasi dokumen/analisis tanpa uji fisik dibahas khusus pada Bab 20F.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perencanaan sumber daya pengujian pada Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi komputer (`Analysis`) otomatis menggantikan uji fisik (`Test`) untuk klaim kekuatan atau keselamatan.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Baris Yatim (Orphan Requirements) dan Celah Pengujian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengenali Baris Yatim (Orphan Requirements) dan Celah Pengujian&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menemukan baris kebutuhan tanpa pasangan uji serta segera menetapkannya sebagai item tindakan terbuka.</p>
  <h4>Poin bahasan</h4><p>Kategori celah: kebutuhan tanpa spesifikasi terukur, spesifikasi tanpa rencana uji, dan uji lulus tanpa tautan bukti file [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Target sebelum rilis produksi: jumlah kebutuhan kritis yatim (orphan) $= 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembersihan: (1) filter kolom `ID Uji` yang masih kosong di spreadsheet; (2) untuk setiap baris kosong, pilih: buat rencana uji, tetapkan metode `I/D`, atau hapus kebutuhan jika sudah tidak relevan melalui persetujuan; (3) ulangi filter untuk kolom `Bukti File` [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat audit matriks sebelum rilis, 2 dari 24 baris masih kosong di kolom bukti file (`EVD`); tim segera melampirkan berita acara timbangan dan foto label agar audit selesai bersih. Latihan: Apa risiko jika sebuah kebutuhan keselamatan masuk kategori yatim saat produk diluncurkan?</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan alat audit otomatis berbayar.</p>
  <h4>Keterkaitan</h4><p>Menjadi agenda utama tinjauan desain pada Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Menghapus baris kebutuhan sulit dari matriks agar skor penyelesaian tampak 100%.</p>
  </details>
  <details>
  <summary><h3>D. Mengelola Hubungan Satu-ke-Banyak antara Uji dan Spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengelola Hubungan Satu-ke-Banyak antara Uji dan Spesifikasi&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan satu pengujian gabungan untuk membuktikan beberapa baris spesifikasi sekaligus tanpa menggandakan biaya.</p>
  <h4>Poin bahasan</h4><p>Efisiensi uji gabungan (mis. satu uji fungsional pompa sekaligus mengukur head, debit, daya listrik, dan kebisingan); kejelasan pencatatan hasil parsial bila salah satu gagal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi `1 TEST : k SPEC` sah selama setiap `SPEC` dicatat angka aktual dan status lulus/gagalnya masing-masing secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah efisiensi: (1) kelompokkan spesifikasi yang dapat diukur pada setup alat yang sama; (2) beri ID `TEST` gabungan namun pecah kolom pelaporan menjadi per-spesifikasi; (3) pastikan kegagalan satu metrik tidak menyembunyikan metrik lain [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Satu setup uji bangku pompa (`TEST-01`) dapat sekaligus memverifikasi `SPEC-02` (head), `SPEC-03` (debit), `SPEC-04` (arus maksimum), dan `SPEC-05` (suara $\le 62\text{ dBA}$). Latihan: Sebutkan 3 spesifikasi bor tangan yang bisa diuji dalam satu setup uji yang sama.</p>
  <h4>Batas Cakupan</h4><p>Untuk uji keselamatan wajib terpisah, ikuti pemisahan yang diminta standar.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu dan biaya sampel dibandingkan daftar Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan 4 metrik ke satu status 'LULUS/GAGAL' tanpa menulis angka masing-masing sehingga saat gagal tidak jelas metrik mana yang bermasalah.</p>
  </details>
  <details>
  <summary><h3>E. Pemeliharaan Matriks Selama Perubahan Desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pemeliharaan Matriks Selama Perubahan Desain&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjaga matriks tetap akurat setiap kali spesifikasi berubah di tengah proyek.</p>
  <h4>Poin bahasan</h4><p>Penandaan status `Perlu Uji Ulang` (Invalidated) otomatis untuk baris yang parameternya bergeser; pengelolaan perubahan versi matriks [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perubahan `SPEC` wajib memicu pemeriksaan ulang terhadap status `TEST` dan `EVD` yang terhubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembaruan: (1) saat satu spesifikasi direvisi, beri warna penanda pada baris tersebut; (2) reset status `LULUS` lama menjadi `Perlu Evaluasi/Uji Ulang`; (3) putuskan apakah uji lama masih sah atau perlu diulang terbatas (Bab 18) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika daya motor pompa dinaikkan dari $125\text{ W}$ ke $200\text{ W}$, seluruh uji arus, panas gulungan, dan kebisingan otomatis direset menjadi `Perlu Uji Ulang`, sedangkan uji korosi bodi luar tetap sah. Latihan: Tentukan baris uji mana yang terpengaruh bila bahan pegangan alat diubah dari karet ke plastik keras.</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji ulang berbasis risiko dijelaskan rinci pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dengan Bab 17–18 dan matriks hidup Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengubah angka spesifikasi di gambar kerja tanpa memperbarui matriks verifikasi dan hasil uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Uji Lapangan Terbatas dan Uji Pengguna sebagai Bagian Validasi Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara melaksanakan uji validasi di lingkungan sebenarnya dengan sekelompok kecil pengguna nyata untuk menangkap masalah yang tak pernah muncul di laboratorium [S1][S3].</p>
  <details>
  <summary><h3>A. Merencanakan Tujuan dan Skenario Uji Lapangan Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Merencanakan Tujuan dan Skenario Uji Lapangan Terbatas&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan pertanyaan validasi konkret sebelum mengirim produk ke luar laboratorium.</p>
  <h4>Poin bahasan</h4><p>Pemilihan lokasi dan kondisi pakai representatif; penentuan durasi uji dan ukuran kelompok awal (tipikal 3–10 pengguna); pencatatan lingkungan aktual [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji lapangan terbatas berfokus menjawab: 'Apakah produk berfungsi baik, nyaman, dan tahan terhadap kebiasaan nyata pengguna?'</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perencanaan: (1) tulis 3 pertanyaan validasi utama; (2) pilih pengguna yang benar-benar mewakili target pasar (bukan rekan satu tim desain); (3) susun protokol keselamatan dan formulir catatan harian singkat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum produksi massal pompa air rumah tangga, 5 unit dipasang di rumah dengan tekanan sumber dan tegangan listrik bervariasi selama 30 hari untuk memantau kebocoran dan bunyi di malam hari. Latihan: Rancang 2 pertanyaan validasi untuk uji lapangan sebuah keranjang angkut beroda.</p>
  <h4>Batas Cakupan</h4><p>Uji pasar skala besar (beta rilis publik) dibahas lebih lanjut pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan definisi validasi Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Memberikan produk hanya kepada teman sesama insinyur yang cenderung 'tahu cara memperlakukan alat dengan halus'.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Observasi Tanpa Mengarahkan Pengguna</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Teknik Observasi Tanpa Mengarahkan Pengguna&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengamati bagaimana pengguna berinteraksi secara alami dengan produk tanpa membocorkan instruksi atau membantu terlalu cepat.</p>
  <h4>Poin bahasan</h4><p>Prinsip diam dan mencatat (think-aloud protocol); membedakan kesalahan desain (user stumble) dari salah baca sepele; menangkap jalan pintas atau improvisasi aneh pengguna [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator masalah antarmuka: bila $\ge 2$ dari 5 pengguna melakukan kesalahan yang sama saat pertama kali memakai produk, penyebabnya kemungkinan besar ada pada desain, bukan kebodohan pengguna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur observasi: (1) berikan produk dan tugas akhir saja (jangan ceramahi langkahnya); (2) minta pengguna bicara keras tentang apa yang dipikirkan; (3) catat jeda kebingungan, salah pegang, dan komentar spontan; (4) tanya klarifikasi setelah tugas selesai [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga dari lima pengguna mencoba menarik tutup saringan ke arah samping padahal seharusnya diputar; temuan ini memicu penambahan tanda panah timbul dan alur jari yang jelas. Latihan: Jelaskan mengapa instruksi lisan dari perancang saat uji merusak objektivitas hasil validasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik riset UX aplikasi digital secara khusus.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan uji pakai prototipe bukan perancang pada Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan pengguna ('mereka tidak baca buku manual') setiap kali terjadi salah pasang.</p>
  </details>
  <details>
  <summary><h3>C. Mengumpulkan Umpan Balik Terstruktur dan Mengukur Kepuasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengumpulkan Umpan Balik Terstruktur dan Mengukur Kepuasan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggabungkan catatan observasi fisik dengan kuesioner singkat yang dapat dibandingkan antar-pengguna.</p>
  <h4>Poin bahasan</h4><p>Penggunaan campuran pertanyaan tertutup (skala 1–5) dan terbuka ('apa bagian paling menjengkelkan?'); waktu pengisian segera setelah pemakaian; menghindari pertanyaan mengarahkan (leading questions) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh pertanyaan netral: 'Bagaimana pengalaman Anda saat memasang ulang penutup?' (hindari: 'Bukankah tutup ini sangat mudah dipasang?').</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) batasi kuesioner maksimal 1 halaman agar responden jujur dan tidak lelah; (2) pisahkan penilaian fungsi, ergonomi, kebisingan, dan kemudahan perawatan; (3) rangkum frekuensi keluhan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil kuesioner dari 6 rumah beta menunjukkan rata-rata kinerja aliran $4{,}8/5$, kemudahan pasang $4{,}2/5$, namun kebisingan malam hanya $2{,}5/5$, memicu prioritas peredaman getaran kaki pompa. Latihan: Ubah satu pertanyaan mengarahkan menjadi pertanyaan netral yang baik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis regresi statistik kuesioner skala besar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rubrik kualitatif Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Membuat kuesioner 40 pertanyaan panjang yang membuat penguji menjawab asal sama semua.</p>
  </details>
  <details>
  <summary><h3>D. Protokol Keselamatan dan Pemantauan Selama Uji Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Protokol Keselamatan dan Pemantauan Selama Uji Lapangan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyiapkan langkah pengaman agar uji coba di rumah atau bengkel pengguna tidak menimbulkan cedera maupun kerusakan properti.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan uji keamanan dasar sebelum unit keluar lab; instruksi penghentian darurat; saluran pelaporan cepat bila terjadi anomali; asuransi/persetujuan tertulis sederhana [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan mutlak: tidak ada produk yang boleh dikirim ke pengguna luar sebelum uji keamanan kritis (Bab 3D) dinyatakan lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pelepasan lapangan: (1) selesaikan inspeksi keselamatan listrik/mekanis tiap unit; (2) beri label nomor seri dan penanda `Unit Uji — Bukan Produk Final`; (3) sediakan kontak telepon PIC teknis; (4) jadwalkan cek rutin mingguan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setiap pompa uji lapangan dilengkapi sekring pengaman tambahan dan instruksi berhenti pakai segera bila tercium bau panas atau muncul tetesan air dekat terminal listrik. Latihan: Sebutkan 2 syarat keselamatan sebelum meminjamkan prototipe alat pemanas kepada pengguna uji.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan perjanjian hukum NDA/kontrak komersial.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pengujian keamanan Bab 3D dengan uji beta Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melepas produk yang belum lolos uji keselamatan dasar ke lapangan dengan alasan 'cuma dipinjam sebentar'.</p>
  </details>
  <details>
  <summary><h3>E. Menyaring Umpan Balik Lapangan Menjadi Tindakan Desain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyaring Umpan Balik Lapangan Menjadi Tindakan Desain&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengelompokkan temuan lapangan ke dalam perbaikan wajib, perbaikan opsional, atau saran fitur generasi berikutnya.</p>
  <h4>Poin bahasan</h4><p>Pembedaan keluhan nyata berbasis frekuensi/dampak dari selera unik satu orang; pemetaan langsung ke pembaruan spesifikasi atau instruksi manual [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Prioritas tindak lanjut: `Kritis (Keamanan/Gagal Fungsi)` $\to$ `Tinggi (Hambatan Pakai Berulang)` $\to$ `Rendah (Preferensi Kosmetik)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sintesis: (1) kumpulkan seluruh catatan dan foto dari lapangan; (2) kelompokkan masalah serupa; (3) beri skor prioritas berdasarkan dampak dan jumlah kejadian; (4) ubah item `Kritis` dan `Tinggi` menjadi tugas perubahan desain (Bab 17) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 8 keluhan uji lapangan, 1 laporan kebocoran sambungan (`Kritis`) wajib diperbaiki sebelum rilis, 3 permintaan 'tutup lebih mudah dibuka' (`Tinggi`) direvisi, dan 1 saran 'minta warna biru metalik' (`Rendah`) ditunda ke revisi masa depan. Latihan: Kategorikan temuan 'stiker logo mudah terkelupas saat terkena air'.</p>
  <h4>Batas Cakupan</h4><p>Menjaga fokus pada kesiapan rilis generasi pertama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan Bab 8 (kegagalan sebagai temuan rancangan).</p>
  <h4>Kesalahan umum</h4><p>Langsung merombak seluruh desain produk hanya mengikuti permintaan satu pengguna yang paling vokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kegagalan Uji sebagai Temuan Rancangan, Bukan Sekadar Kegagalan Sampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun budaya rekayasa yang memperlakukan setiap kegagalan uji sebagai informasi berharga untuk memperbaiki rancangan, bukan sesuatu yang harus disembunyikan atau disalahkan pada sampel tunggal [S4][S6].</p>
  <details>
  <summary><h3>A. Pola Pikir Akar Masalah: Hindari Menyalahkan 'Sampel Kebetulan Jelek'</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pola Pikir Akar Masalah: Hindari Menyalahkan 'Sampel Kebetulan Jelek'&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menolak kesimpulan terburu-buru bahwa kegagalan uji hanyalah cacat sampel tunggal tanpa bukti investigasi.</p>
  <h4>Poin bahasan</h4><p>Bahaya bias konfirmasi ('coba lagi dengan unit baru sampai lulus'); pembedaan cacat pengerjaan produksi versus kelemahan margin desain [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip rekayasa: anggap setiap kegagalan uji sebagai gejala cacat desain atau proses sampai terbukti sebaliknya dengan bukti fisik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal saat gagal: (1) hentikan pengujian lebih lanjut jika membahayakan sampel bukti; (2) foto dan dokumentasikan kondisi kerusakan persis saat ditemukan; (3) simpan komponen rusak untuk analisis akar masalah (jangan dibuang!); (4) catat semua parameter saat gagal [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika poros penggerak patah di uji kelelahan, mengganti poros lalu mengulang uji tanpa memeriksa permukaan patahan akan menyembunyikan konsentrasi tegangan akibat radius bahu terlalu tajam. Latihan: Sebutkan 2 bukti fisik yang wajib difoto sebelum sampel gagal dibongkar.</p>
  <h4>Batas Cakupan</h4><p>Teknik metalurgi fraktografi laboratorium penuh tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pengelolaan perubahan akibat kegagalan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji ulang diam-diam dengan sampel kedua hingga lulus lalu hanya melaporkan hasil sampel kedua.</p>
  </details>
  <details>
  <summary><h3>B. Analisis Akar Masalah Sederhana dengan Metode 5-Why dan Tulang Ikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Analisis Akar Masalah Sederhana dengan Metode 5-Why dan Tulang Ikan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menelusuri rantai sebab-akibat dari gejala kegagalan menuju keputusan desain atau proses yang mendasarinya.</p>
  <h4>Poin bahasan</h4><p>Teknik 5-Why untuk kasus linier sederhana; diagram Ishikawa (Manusia, Mesin, Material, Metode, Lingkungan, Pengukuran) untuk kasus majemuk; verifikasi bukti pada tiap cabang [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Akar masalah sejati adalah penyebab yang jika diperbaiki akan **mencegah** kegagalan yang sama terulang kembali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penelusuran: (1) tulis pernyataan gagal secara faktual; (2) tanyakan 'mengapa?' berulang hingga menyentuh keputusan desain/toleransi/proses; (3) pastikan tiap jawaban didukung bukti fisik; (4) rancang tindakan koreksi tepat di akar masalah [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gejala = pompa bocor di jam ke-80. Why 1: O-ring robek. Why 2: O-ring terjepit saat tutup dikencangkan. Why 3: tidak ada chamfer pengarah di bibir rumah pompa. Akar masalah = absennya fitur DFM chamfer pengarah pada alur segel. Latihan: Lakukan 5-Why untuk kegagalan baut engsel kendor setelah uji getar.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan lengkap metodologi investigasi kecelakaan kerja formal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kegagalan uji kembali ke perbaikan DFM Buku 64.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada 'Why 1' lalu hanya mengeluarkan peringatan lisan 'operator harus lebih hati-hati'.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan Kegagalan Validitas Setup Uji dari Kegagalan Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Membedakan Kegagalan Validitas Setup Uji dari Kegagalan Produk&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memeriksa apakah kegagalan disebabkan oleh kesalahan pemasangan alat uji (false failure) tanpa langsung merusak jadwal desain.</p>
  <h4>Poin bahasan</h4><p>Daftar cek validitas setup: beban uji sesuai spesifikasi, baut dudukan uji tidak miring, suhu ruang sesuai, alat ukur masih dalam kalibrasi [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Klaim 'kesalahan setup uji' hanya sah jika dibuktikan secara tertulis melalui inspeksi ulang rig uji (mis. beban terkalibrasi meleset $30\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi setup: (1) ukur ulang tegangan/beban/kecepatan rig uji aktual; (2) periksa posisi jepit sampel apakah menciptakan momen lentur tak sengaja; (3) bila setup terbukti salah, perbaiki rig dan catat alasan pengulangan uji secara terbuka di DVP&amp;R [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji tekan wadah plastik, alat uji menekan miring $5^\circ$ akibat dudukan longgar sehingga wadah pecah pada beban $60\%$ dari spek. Setelah dudukan diselaraskan, pengujian diulang dan dicatat transparan. Latihan: Sebutkan 2 tanda yang mengisyaratkan bahwa kegagalan berasal dari alat ukur, bukan produk.</p>
  <h4>Batas Cakupan</h4><p>Jangan jadikan alasan setup sebagai tameng untuk mengabaikan kegagalan berulang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi akurasi bukti lampiran Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Membuang data gagal dengan alasan 'kayaknya mesin ujinya error' tanpa pernah memeriksa kebenaran mesin uji.</p>
  </details>
  <details>
  <summary><h3>D. Mengubah Temuan Gagal menjadi Tindakan Korektif &amp; Preventif (CAPA)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengubah Temuan Gagal menjadi Tindakan Korektif &amp; Preventif (CAPA)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendokumentasikan perbaikan dalam format ringkas yang memastikan masalah serupa tidak terulang pada proyek mendatang.</p>
  <h4>Poin bahasan</h4><p>Perbedaan perbaikan sementara (containment) versus tindakan korektif permanen dan preventif; pembaruan standar desain internal perusahaan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan perbaikan lengkap memuat: `(Gejala, Akar Masalah, Tindakan Permanen, Bukti Uji Ulang, Pemilik, Target Tanggal)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan temuan: (1) amankan unit terdampak; (2) terapkan revisi desain; (3) jalankan uji ulang terbatas untuk membuktikan kegagalan hilang; (4) perbarui checklist desain internal agar proyek berikutnya bebas masalah sama [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah kegagalan O-ring terjepit teratasi lewat penambahan chamfer, aturan 'wajib chamfer pengarah $0{,}5\text{ mm}$ di setiap mulut alur O-ring' ditambahkan ke checklist tinjauan desain perusahaan. Latihan: Tulis satu kalimat aturan preventif dari kasus baut kendor akibat getaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem perangkat lunak e-QMS korporat.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan langsung dengan pengendalian perubahan desain pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya memperbaiki satu gambar komponen yang gagal tanpa memperbarui checklist umum tim desain.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat Batas Margin Aman dari Kegagalan Terkontrol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mencatat Batas Margin Aman dari Kegagalan Terkontrol&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan data saat komponen akhirnya gagal (test-to-failure) untuk mengetahui seberapa besar cadangan keamanan produk.</p>
  <h4>Poin bahasan</h4><p>Konsep uji sampai rusak (destructive margin testing) untuk melihat mode gagal sebenarnya; perbandingan beban gagal aktual ($F_{\text{gagal}}$) terhadap beban desain ($F_{\text{desain}}$) [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Margin keamanan uji empiris: $SF_{\text{uji}} = F_{\text{gagal}} / F_{\text{desain}}$. Jika $SF_{\text{uji}} \approx 1{,}05$, margin terlalu tipis meski uji batas normal 'lulus'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi margin: (1) setelah sampel lulus batas spek, pertimbangkan menaikkan beban hingga gagal untuk mengetahui batas sesungguhnya; (2) perhatikan apakah mode gagalnya aman (melengkung perlahan) atau berbahaya (pecah mendadak); (3) gunakan angka tersebut untuk menyempurnakan faktor keamanan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Braket dengan beban spek $200\text{ N}$ lulus uji $200\text{ N}$, lalu dilanjutkan hingga patah di $380\text{ N}$ ($SF_{\text{uji}} = 1{,}9$). Nilai ini jauh lebih informatif daripada sekadar tahu 'lulus $200\text{ N}$'. Latihan: Berapa $SF_{\text{uji}}$ bila wadah bertekanan spek $2\text{ bar}$ pecah di $2{,}1\text{ bar}$, dan apakah itu cukup aman?</p>
  <h4>Batas Cakupan</h4><p>Uji sampai gagal hanya dilakukan pada sampel destruktif yang memang dialokasikan untuk itu.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan margin keandalan konsep pada Buku 65.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua desain yang sama-sama 'lulus batas' memiliki keamanan setara padahal yang satu gagal tepat $1\%$ di atas batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kesalahan Menetapkan Kriteria Penerimaan setelah Melihat Hasil Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas jebakan etika dan metodologis klasik dalam pengujian rekayasa: melonggarkan atau menggeser tiang gawang kriteria lulus setelah data hasil uji sudah keluar [S4][S6].</p>
  <details>
  <summary><h3>A. Anatomi Fenomena 'Menggeser Tiang Gawang' (Moving the Goalposts)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Anatomi Fenomena 'Menggeser Tiang Gawang' (Moving the Goalposts)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali contoh halus manipulasi batas lulus pasca-uji yang melemahkan integritas validasi produk.</p>
  <h4>Poin bahasan</h4><p>Contoh: spek awal $H \ge 12\text{ m}$, hasil uji $11{,}2\text{ m}$, lalu spek diam-diam diubah menjadi '$\ge 11\text{ m}$ sudah cukup'; risiko tersembunyi di pasar dan hukum [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran integritas uji terjadi ketika kriteria `DVP` dimodifikasi **setelah** kolom `Aktual` terisi demi mengubah status `GAGAL` menjadi `LULUS`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) kunci dokumen DVP sebelum pengujian dimulai; (2) minta persetujuan formal pimpinan teknis sebelum menguji; (3) pisahkan dokumen izin deviasi (waiver) dari dokumen spesifikasi asli [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila pompa hanya mencapai $11{,}2\text{ m}$ dibanding spek $12{,}0\text{ m}$, status baris uji wajib tetap tertulis `GAGAL`. Jika pasar tetap mau menerima produk $11{,}2\text{ m}$, ubah spesifikasi produk secara terbuka melalui rapat tinjauan desain dengan alasan jelas. Latihan: Mengapa mengubah batas dari $12{,}0$ menjadi $11{,}0$ di tabel lama membahayakan tim hukum?</p>
  <h4>Batas Cakupan</h4><p>Tidak melarang perubahan spesifikasi yang sah bila kebutuhan pasar benar-benar berubah dan disetujui resmi.</p>
  <h4>Keterkaitan</h4><p>Menjaga kredibilitas dokumen DVP&amp;R Bab 2 dan kriteria Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerima tekanan jadwal rilis untuk menurunkan angka kriteria lulus tanpa analisis dampak pada pelanggan.</p>
  </details>
  <details>
  <summary><h3>B. Menangani Hasil yang Sedikit Melenceng Secara Transparan (Waiver/Deviation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menangani Hasil yang Sedikit Melenceng Secara Transparan (Waiver/Deviation)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan mekanisme deviasi resmi ketika suatu hasil sedikit meleset namun masih aman dan berguna untuk dirilis terbatas.</p>
  <h4>Poin bahasan</h4><p>Pengertian engineering waiver/concession; persyaratan pencatatan masa berlaku, batas jumlah unit, penilaian risiko, dan tanda tangan persetujuan manajemen [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Format deviasi jujur: status uji tetap `GAGAL (terhadap spek awal)` disertai referensi nomor dokumen `DEV-XXX: Diterima bersyarat untuk batch awal`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur deviasi: (1) laporkan angka gagal apa adanya; (2) evaluasi dampak terhadap keselamatan dan kepuasan pengguna; (3) jika dampak sangat kecil dan tidak melanggar regulasi, ajukan waiver tertulis terbatas waktu; (4) jadwalkan perbaikan di revisi berikutnya [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tingkat suara sampel produksi awal tercatat $63{,}2\text{ dBA}$ dibanding target internal $62{,}0\text{ dBA}$. Tim tidak mengubah angka spek, melainkan mencatat status `GAGAL — Deviasi Disetujui Sementara untuk Batch 1 (50 unit)` sambil menyiapkan peredam karet di Batch 2. Latihan: Tentukan apakah kegagalan uji kebocoran listrik boleh diberi waiver sementara.</p>
  <h4>Batas Cakupan</h4><p>Regulasi keselamatan wajib pemerintah tidak pernah boleh diabaikan dengan waiver internal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan rilis bersisa risiko pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waiver berulang kali untuk semua masalah serius sehingga kehilangan fungsi pengaman mutu.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari Pemilahan Data (Cherry-Picking) dalam Laporan Uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghindari Pemilahan Data (Cherry-Picking) dalam Laporan Uji&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyajikan seluruh populasi data uji termasuk data pencilan (outlier) secara jujur tanpa membuang angka buruk diam-diam.</p>
  <h4>Poin bahasan</h4><p>Larangan membuang sampel terlemah tanpa bukti fisik cacat setup alat; pentingnya melaporkan rentang minimum-maksimum dan nilai rata-rata [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan jujur untuk $n$ sampel mencantumkan `(min, rata-rata, max)` atau seluruh daftar angka mentah bila $n \le 10$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaporan: (1) tampilkan semua data mentah pada lampiran DVP&amp;R; (2) jika ada satu angka aneh, investigasi penyebabnya terlebih dahulu; (3) tandai dan jelaskan secara tertulis jika data benar-benar tidak valid karena kerusakan alat uji [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 5 sampel yang diuji daya tahannya (120, 480, 510, 520, 530 jam), melaporkan rata-rata $432$ jam tanpa menyebut adanya satu unit mati dini di $120$ jam menyembunyikan potensi cacat serius. Latihan: Apa pertanyaan pertama yang harus diajukan saat melihat satu sampel gagal jauh lebih cepat dari 4 lainnya?</p>
  <h4>Batas Cakupan</h4><p>Uji statistik outlier formal dibahas pada bidang Statistika.</p>
  <h4>Keterkaitan</h4><p>Memperkuat etika pelaporan hasil pada Bab 8A dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil 3 angka tertinggi dari 5 sampel uji lalu memasukkannya ke brosur spesifikasi produk.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Independensi Peran antara Perancang dan Penguji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menjaga Independensi Peran antara Perancang dan Penguji&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membangun pemisahan tugas sederhana agar penguji dapat melaporkan kegagalan secara objektif tanpa konflik kepentingan.</p>
  <h4>Poin bahasan</h4><p>Konflik kepentingan bila pembuat desain juga menjadi satu-satunya penilai lulus/gagal; peran peninjau silang (peer tester) pada tim kecil [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat independensi dasar: minimal satu orang berbeda dari perancang utama turut menyaksikan atau memverifikasi pengujian kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah praktis tim kecil: (1) tukar peran uji antar-rekan dalam satu tim; (2) kunci lembar kriteria sebelum uji diserahkan; (3) hargai penguji yang menemukan cacat sebelum produk jatuh ke tangan pelanggan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di bengkel kecil berisi 3 insinyur, insinyur A merancang braket, insinyur B yang menjalankan uji beban dan mengisi kolom hasil DVP&amp;R. Latihan: Sebutkan 1 keuntungan budaya bagi perusahaan bila penemu kegagalan uji diberi apresiasi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada praktik praktis tim kecil–menengah.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan objektivitas tinjauan desain Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan tekanan target peluncuran membungkam laporan risiko dari teknisi laboratorium.</p>
  </details>
  <details>
  <summary><h3>E. Checklist Etika dan Integritas Penetapan Kriteria</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Checklist Etika dan Integritas Penetapan Kriteria&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengaudit kembali seluruh dokumen DVP&amp;R sebelum dikirim ke gerbang rilis untuk memastikan tidak ada manipulasi kriteria.</p>
  <h4>Poin bahasan</h4><p>Lima cek cepat: tanggal penguncian spek sebelum tanggal uji, keutuhan riwayat gagal, kelengkapan semua sampel, keterbukaan waiver, dan persetujuan independen [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat integritas terpenuhi bila seluruh tanggal rencana mendahului tanggal pelaksanaan aktual pada catatan proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit singkat: (1) bandingkan tanggal revisi kolom rencana versus tanggal kolom hasil; (2) periksa apakah ada angka spek yang turun mendekati angka hasil; (3) pastikan tanda tangan penguji dan penanggung jawab desain lengkap [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit menemukan perubahan batas suara dari $60$ ke $65\text{ dBA}$ bertanggal dua hari **setelah** uji dilakukan; temuan tersebut segera diminta justifikasi tertulis dan ditandai dalam laporan risiko. Latihan: Susun 1 aturan internal sederhana untuk mengunci kriteria penerimaan di awal proyek.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum beralih ke keterkaitan V&amp;V dengan Buku 69 (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjaga profesionalisme keputusan rilis Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerima file PDF laporan uji akhir tanpa memverifikasi keutuhan sejarah perubahan kriterianya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Hubungan Metode V&V Buku Ini dengan Gerbang Tinjauan Buku 69</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan bagaimana bukti verifikasi dan validasi dari Buku 67 menjadi syarat wajib keluarnya persetujuan pada setiap gerbang tinjauan desain (Design Review / Stage-Gate) pada Buku 69 [S1][S2].</p>
  <details>
  <summary><h3>A. Peta Bukti V&amp;V pada Setiap Gerbang Pengembangan Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Peta Bukti V&amp;V pada Setiap Gerbang Pengembangan Produk&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan jenis bukti uji yang wajib ada pada gerbang konsep, prototipe detail, pra-produksi, dan rilis akhir.</p>
  <h4>Poin bahasan</h4><p>Pemasokan dokumen: Gerbang Konsep (daftar spesifikasi awal), Gerbang Desain Detail (rencana DVP terkunci), Gerbang Pra-Produksi (hasil uji fungsional &amp; keamanan awal), Gerbang Rilis (DVP&amp;R lengkap &amp; validasi beta) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Alur integrasi: $\text{Buku 66 (prototipe)} \to \text{Buku 67 (bukti V\&V)} \to \text{Buku 69 (putusan gerbang rilis)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) periksa agenda gerbang yang akan dihadapi; (2) siapkan tepat bukti V&amp;V yang diminta gerbang tersebut; (3) jangan melompati gerbang saat uji keselamatan wajib masih terbuka [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Gerbang Desain Detail (DDR), tim tidak dituntut sudah lulus uji 1.000 jam, namun **wajib** menyerahkan tabel DVP terkunci dan daftar pengalokasian sampel uji. Latihan: Tentukan bukti V&amp;V minimum yang wajib dibawa ke rapat Gerbang Rilis Produksi.</p>
  <h4>Batas Cakupan</h4><p>Format agenda dan teknik fasilitasi rapat tinjauan desain dibahas penuh pada Buku 69.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 67 secara eksplisit dengan Buku 66 dan Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Menghadiri rapat gerbang rilis hanya dengan tampilan gambar CAD indah tanpa satu pun hasil uji terukur.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Paket Ringkasan Bukti V&amp;V Satu Halaman untuk Rapat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Paket Ringkasan Bukti V&amp;V Satu Halaman untuk Rapat&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merangkum ratusan baris data mentah uji ke dalam satu lembar eksekutif yang mudah dibaca pimpinan tinjauan.</p>
  <h4>Poin bahasan</h4><p>Komponen ringkasan: persentase kelengkapan RVM/DVP&amp;R, daftar temuan gagal kritis (jika ada), daftar waiver aktif, status uji keamanan wajib, dan rekomendasi Go / Hold / No-Go [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan komunikasi gerbang: pisahkan ringkasan status 1 halaman di depan dari lampiran data grafik mentah di belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuatan: (1) tarik angka ringkasan dari Bab 2E; (2) soroti setiap risiko sisa yang belum nol; (3) tulis satu rekomendasi tegas (lanjut, tahan bersyarat, atau hentikan untuk revisi) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ringkasan menampilkan: `Cakupan DVP&R: 24/24 (100%) | Lulus: 23 | Deviasi Minor: 1 (Suara +0,8 dBA) | Keamanan Wajib: LULUS | Rekomendasi: GO bersyarat Batch 1`. Latihan: Tentukan apakah rekomendasi tepat bila status uji keamanan masih `Berjalan`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyusunan konten teknis, bukan gaya desain slide.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan langsung dengan keputusan rilis Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan 50 tabel angka mentah tanpa satu pun simpulan status lulus/gagal yang jelas.</p>
  </details>
  <details>
  <summary><h3>C. Mengelola Keputusan Tindak Lanjut (Action Items) Pasca Gerbang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengelola Keputusan Tindak Lanjut (Action Items) Pasca Gerbang&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan catatan pertanyaan dan syarat gerbang menjadi daftar tugas uji lanjutan yang terukur.</p>
  <h4>Poin bahasan</h4><p>Syarat kelulusan bersyarat (Conditional Pass); penetapan tenggat penutupan tiap uji susulan; pelacakan verifikasi penutupan sebelum gerbang berikutnya [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap syarat gerbang dicatat dengan `(ID, Pertanyaan/Uji Kurang, PIC, Tenggat, Kriteria Tutup)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelacakan: (1) catat setiap syarat yang muncul dalam rapat gerbang; (2) tambahkan sebagai baris baru di DVP&amp;R; (3) laporkan status penutupannya pada tinjauan berikutnya [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rapat gerbang menyetujui `Conditional Pass` dengan syarat uji jatuh tambahan pada suhu $0^\circ\text{C}$ selesai dalam 14 hari sebelum cetakan disetujui penuh. Latihan: Mengapa keputusan `Conditional Pass` tanpa tenggat tanggal sering berubah menjadi kelulusan permanen tanpa uji?</p>
  <h4>Batas Cakupan</h4><p>Manajemen jadwal proyek Gantt secara penuh berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjaga akuntabilitas lintas tim menuju rilis akhir.</p>
  <h4>Kesalahan umum</h4><p>Menganggap putusan `Lulus Bersyarat` sama dengan `Lulus Penuh` lalu mengabaikan uji susulan yang dijanjikan.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Bottleneck Pengujian di Akhir Jadwal Proyek</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghindari Bottleneck Pengujian di Akhir Jadwal Proyek&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengamankan waktu tunggu laboratorium dan jadwal pembuatan sampel sejak jauh hari di dalam tinjauan gerbang awal.</p>
  <h4>Poin bahasan</h4><p>Perhitungan lead time uji panjang (mis. uji ketahanan 500 jam = $\approx 21$ hari nonstop); pemesanan slot lab eksternal lebih awal; pemisahan jalur paralel pengujian [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu kritis pengujian = durasi pembuatan sampel + waktu tunggu lab + durasi eksekusi uji + margin ulang bila gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perencanaan awal: (1) identifikasi uji dengan durasi terpanjang di DVP&amp;R; (2) hitung mundur dari tanggal rilis target; (3) kunci jadwal lab dan alokasikan cadangan waktu bila perlu perbaikan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjadwalkan uji ketahanan 500 jam ($21$ hari) hanya $10$ hari sebelum tanggal pameran peluncuran produk mustahil terkejar tanpa memperkecil target atau memajukan pengiriman sampel. Latihan: Hitung minimal berapa hari kerja yang dibutuhkan untuk uji jalan 168 jam ditambah 3 hari inspeksi dan pelaporan.</p>
  <h4>Batas Cakupan</h4><p>Bukan manual manajemen proyek CPM/PERT lanjutan.</p>
  <h4>Keterkaitan</h4><p>Membantu penjadwalan urutan uji Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Baru mencari laboratorium pengujian resmi pada minggu terakhir ketika produk sudah siap dipasarkan.</p>
  </details>
  <details>
  <summary><h3>E. Arsip Bukti V&amp;V sebagai Aset Perusahaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Arsip Bukti V&amp;V sebagai Aset Perusahaan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun folder arsip permanen dari seluruh laporan uji agar mudah dipanggil kembali saat audit eksternal atau klaim garansi.</p>
  <h4>Poin bahasan</h4><p>Struktur arsip baku: `01_DVP_Terkunci`, `02_Data_Mentah`, `03_Foto_Bukti`, `04_Laporan_Lab_Resmi`, `05_Waiver_dan_CAPA`; penamaan konsisten nomor versi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Retensi arsip: seluruh dokumen bukti keselamatan dan hasil DVP&amp;R final harus disimpan minimal sepanjang masa pakai desain ditambah masa kewajiban regulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengarsipan: (1) ekspor tabel DVP&amp;R final ke format PDF terkunci (bertanda tangan); (2) simpan file CSV mentah dan foto tanpa kompresi merusak; (3) simpan cadangan ganda di server perusahaan [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika terjadi satu klaim garansi dua tahun setelah rilis, tim dengan cepat membuka arsip `PUMP_DVPR_v2.0_FINAL.pdf` untuk memverifikasi kondisi uji dan rentang batas aman komponen tersebut. Latihan: Daftar 3 file terpenting yang wajib diarsipkan dari pengujian pompa air.</p>
  <h4>Batas Cakupan</h4><p>Standar kepatuhan dokumen hukum internasional tertentu tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum studi kasus pompa air lengkap pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan data uji penting hanya di laptop pribadi salah satu teknisi tanpa pencadangan tim.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Penutup: DVP&R Lengkap untuk Pompa Air Rumah Tangga Sekilas Produk Bermotor Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan studi aplikasi terpadu penyusunan DVP&R untuk sebuah pompa air listrik rumah tangga berdaya kecil sebagai contoh konkret produk bermotor fluida [S1][S4].</p>
  <details>
  <summary><h3>A. Profil Produk dan Daftar Spesifikasi Kunci Pompa Air</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Profil Produk dan Daftar Spesifikasi Kunci Pompa Air&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun 6 spesifikasi inti pompa air rumah tangga yang mencakup kinerja fluida, kelistrikan, suara, keandalan, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Contoh parameter pompa: tinggi dorong (head) &amp; debit nominal, daya/arus maksimum, tingkat kebisingan, suhu gulungan motor, ketahanan kebocoran seal, dan perlindungan IP [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Target nominal: Head $H = 12.0\text{ m}$ ($\pm 5\%$, rentang $11.4$–$12.6\text{ m}$) pada debit $Q = 30\text{ L/menit}$, tegangan $220\text{ V AC}$ / $50\text{ Hz}$, suara $\le 62\text{ dBA}$ @ $1\text{ m}$, proteksi minimal IPX4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah definisi: (1) pisahkan spesifikasi fungsi fluida dari spesifikasi keselamatan listrik; (2) pastikan tiap baris punya satuan dan ambang jelas; (3) beri ID `S-01` s.d. `S-06` [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `S-01: Head >= 11,4 m @ 30 L/min | S-02: Arus <= 1,8 A | S-03: Suara <= 62 dBA @ 1 m | S-04: Nol bocor pada uji tekan 2,5 bar | S-05: Tahan 500 jam siklus | S-06: Lolos IPX4 & rotor terkunci`. Latihan: Tambahkan 1 spesifikasi ergonomi terkait kemudahan pemasangan pipa input/output.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus bersifat ilustratif tingkat pengantar; spesifikasi komersial pompa mengacu ke standar ISO 9906 dan IEC 60335-2-41.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengisian tabel DVP&amp;R pada subbab 11B–11D.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan 'daya sedot kuat' di daftar spesifikasi tanpa menyebutkan angka kedalaman hisap maupun debit.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Rencana Pengujian Fungsional dan Kebocoran (Non-Destruktif)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Rencana Pengujian Fungsional dan Kebocoran (Non-Destruktif)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun prosedur uji bangku hidrolik untuk memverifikasi kurva head-debit, arus listrik, kebisingan, dan uji tekan statik kebocoran.</p>
  <h4>Poin bahasan</h4><p>Setup bak sirkulasi tertutup, manometer tekanan, flowmeter, clamp meter, sound level meter; uji tekan hidrostatik $2{,}5\text{ bar}$ selama 10 menit tanpa rembesan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran fungsional minimal mencatat 3 titik kurva: katup tertutup (shut-off head), titik nominal ($30\text{ L/min}$), dan aliran terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaksanaan: (1) isi air penuh untuk priming; (2) jalankan uji tekan statik lebih dulu untuk mengecek kebocoran rumah &amp; O-ring; (3) ukur head, debit, arus, dan dBA di ruang tenang pada 3 sampel; (4) simpan grafik kurva [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran tiga sampel pada $Q = 30\text{ L/min}$ menghasilkan $H = [12{,}1;\; 11{,}9;\; 12{,}0]\text{ m}$, arus $[1{,}62;\; 1{,}65;\; 1{,}60]\text{ A}$, dan suara $[60{,}4;\; 61{,}1;\; 60{,}8]\text{ dBA}$ (seluruhnya LULUS). Latihan: Mengapa pengujian suara pompa tidak boleh dilakukan di sebelah kompresor bengkel yang menyala?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian kavitasi NPSHr laboratorium kompleks.</p>
  <h4>Keterkaitan</h4><p>Menerapkan urutan uji non-destruktif dari Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Memasang flowmeter tanpa memastikan pipa bebas gelembung udara sehingga pembacaan debit melonjak-lonjak.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun Uji Ketahanan 500 Jam dan Uji Lingkungan IPX4</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Uji Ketahanan 500 Jam dan Uji Lingkungan IPX4&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merencanakan pengujian keausan seal/bantalan serta uji ketahanan cipratan air pada rumah motor listrik.</p>
  <h4>Poin bahasan</h4><p>Uji jalan kontinu/siklus hidup-mati (mis. 50 menit ON / 10 menit OFF selama 500 jam akumulasi) untuk meniru pemakaian tangki otomatis; uji semprot air IPX4 selama 10 menit diikuti uji tahan isolasi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus ketahanan: tidak ada kebocoran seal mekanis, penurunan head $\le 5\%$, dan tidak ada kenaikan kebisingan abnormal $\gt 3\text{ dBA}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaksanaan: (1) alokasikan 2 unit khusus untuk uji ketahanan 500 jam dan 1 unit untuk IPX4; (2) pantau suhu air agar tidak melebihi batas kerja; (3) catat performa pada jam ke-0, 250, dan 500; (4) bongkar dan foto kondisi seal di akhir uji [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jam ke-250, satu unit menunjukkan tetesan kecil dari lubang drainase bawah; uji dihentikan sementara untuk analisis akar masalah (Bab 8B) dan ditemukan kotoran geram tersisa di dudukan seal keramik. Latihan: Mengapa uji siklus hidup-mati jauh lebih realistis daripada menyalakan pompa nonstop tanpa pernah mati?</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai skema pengantar uji durabilitas pompa rumah tangga.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip uji lingkungan dan ketahanan Bab 3B–3C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji ketahanan 500 jam di bak kecil tertutup tanpa pendinginan sehingga air mendidih dan merusak seal akibat suhu abnormal.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Uji Keamanan Listrik dan Rotor Terkunci</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Uji Keamanan Listrik dan Rotor Terkunci&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merencanakan uji abnormal utama pada pompa bermotor listrik untuk memastikan proteksi termal bekerja aman.</p>
  <h4>Poin bahasan</h4><p>Uji locked-rotor (impeller ditahan tidak berputar saat dialiri $220\text{ V}$); pengukuran suhu gulungan dan casing luar; verifikasi pemutus arus termal (thermal overload protector) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria aman wajib: pemutus termal harus bekerja memutus listrik sebelum suhu melampaui batas kelas isolasi, tanpa asap, api, atau kegagalan isolasi listrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keselamatan lab: (1) jalankan uji di ruang terawasi dengan alat pemadam api ringan siap pakai; (2) pasang termokopel di bodi motor dan lilitan; (3) pantau siklus trip-reset protektor termal; (4) lakukan uji hipot/tahanan isolasi setelah dingin [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika impeller dijepit diam, arus melonjak ke $4{,}2\text{ A}$ dan thermal protector memutus daya dalam $18\text{ detik}$ pada suhu permukaan bodi hanya $46^\circ\text{C}$ (AMAN). Latihan: Sebutkan bahaya utama jika produsen menghilangkan komponen thermal protector demi memangkas biaya Rp15.000.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi listrik resmi wajib dilakukan di laboratorium terakreditasi sesuai regulasi nasional.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan pengujian keamanan Bab 3D dengan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji rotor terkunci tanpa menggunakan alat pelindung listrik dan pengawasan langsung teknisi.</p>
  </details>
  <details>
  <summary><h3>E. Rekapitulasi Ringkas DVP&amp;R Pompa Air dan Keputusan Rilis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Rekapitulasi Ringkas DVP&amp;R Pompa Air dan Keputusan Rilis&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyimpulkan kesiapan pompa air dari hasil gabungan seluruh pengujian menuju keputusan gerbang rilis.</p>
  <h4>Poin bahasan</h4><p>Tabel status 6 baris DVP&amp;R; tindak lanjut 1 temuan geram produksi pada jam ke-250; penambahan langkah pembilasan sebelum perakitan akhir [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Status akhir proyek: semua 6 baris uji kritis mencapai `LULUS` setelah perbaikan kebersihan proses dan uji ulang terbatas (`T-05-R1`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan studi: (1) periksa keutuhan seluruh bukti foto dan CSV; (2) pastikan temuan geram ditindaklanjuti di SOP bengkel; (3) tandatangani lembar rilis untuk melanjutkan ke produksi awal (pilot run) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ringkasan eksekutif pompa menyimpulkan: `6/6 Spesifikasi Utama Terverifikasi LULUS | 1 CAPA Proses (pembilasan dudukan seal) Tuntas | Siap Pilot Run 50 Unit`. Latihan: Sebutkan satu uji tambahan yang sebaiknya ditambahkan bila pompa versi baru akan memakai bahan casing plastik.</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus utama Buku 67.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh template langsung bagi latihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uji pompa selesai tanpa menambahkan langkah pencegahan kotoran geram yang ditemukan selama uji ketahanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Menyusun Tiga Uji Verifikasi dari Tiga Baris Spesifikasi Produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan praktik terpandu mengubah tiga baris spesifikasi teknis menjadi rencana uji verifikasi lengkap yang siap dipakai di laboratorium [S1][S3].</p>
  <details>
  <summary><h3>A. Latihan 1: Spesifikasi Gaya Tekan dan Kekuatan Braket</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan 1: Spesifikasi Gaya Tekan dan Kekuatan Braket&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerjemahkan spesifikasi beban mekanis statik menjadi prosedur uji pembebanan lengkap beserta kriteria deformasi.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi contoh: 'Braket penopang dinding wajib menahan beban vertikal $500\text{ N}$ selama $10\text{ menit}$ tanpa deformasi permanen $\gt 0{,}5\text{ mm}$'; pemilihan alat uji beban mati/aktuator dan dial indicator [S3][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus ganda: integritas struktur (tidak retak/patah) dan deformasi permanen sisa $\delta_{\text{sisa}} = |h_{\text{akhir}} - h_{\text{awal}}| \le 0{,}5\text{ mm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja latihan: (1) ukur posisi awal ujung braket dengan dial indicator tanpa beban; (2) pasang beban $500\text{ N}$ perlahan dan tahan $10\text{ menit}$; (3) lepas beban dan tunggu $1\text{ menit}$ untuk pemulihan elastis; (4) ukur ulang posisi sisa dan catat $\delta_{\text{sisa}}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pembacaan awal $0{,}00\text{ mm}$, saat berbeban $2{,}80\text{ mm}$, dan setelah beban dilepas kembali ke $0{,}15\text{ mm}$, maka $\delta_{\text{sisa}} = 0{,}15\text{ mm} \le 0{,}5\text{ mm}$ (LULUS). Latihan: Rancang langkah tambahan bila beban ingin dinaikkan untuk mengetahui faktor keamanan aktual.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian beban kejut atau getaran dinamis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penulisan kriteria objektif Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur lendutan saat beban terpasang tanpa melepas beban untuk memeriksa ada tidaknya deformasi permanen.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Spesifikasi Umur Siklus Pengait/Engsel Plastik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan 2: Spesifikasi Umur Siklus Pengait/Engsel Plastik&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun protokol uji siklus buka-tutup untuk sebuah pengait tutup kotak peralatan.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi contoh: 'Klip snap-fit tutup harus tetap mengunci dengan gaya lepas $\ge 15\text{ N}$ setelah $5.000$ siklus buka-tutup'; penentuan frekuensi uji dan pengukuran awal-tengah-akhir [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan gaya penguncian dihitung sebagai $\Delta F = (F_0 - F_{5000}) / F_0 \times 100\%$; batas lulus mutlak adalah $F_{5000} \ge 15\text{ N}$ tanpa retak putih di pangkal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja latihan: (1) ukur gaya buka awal $F_0$ memakai force gauge; (2) jalankan uji siklus dengan kecepatan $0{,}5\text{ Hz}$ ($\approx 2{,}8\text{ jam}$) agar plastik tidak panas; (3) periksa visual retak pada siklus ke-2.500 dan 5.000; (4) ukur ulang gaya buka akhir $F_{5000}$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gaya awal tercatat $22{,}4\text{ N}$, siklus ke-2.500 sebesar $19{,}8\text{ N}$, dan siklus ke-5.000 sebesar $17{,}6\text{ N}$ ($\Delta F = 21{,}4\%$, namun masih $\ge 15\text{ N}$, LULUS). Latihan: Jelaskan mengapa suhu ruang pengujian harus dicatat untuk uji klip plastik.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada uji siklus mekanis sederhana pada suhu ruang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas ketahanan snap-fit Buku 64 dengan uji verifikasi Buku 67.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji siklus klip plastik pada kecepatan terlalu tinggi hingga gesekan melunakkan material dan memberi hasil tak realistis.</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Spesifikasi Perlindungan Debu dan Percikan Air Casing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan 3: Spesifikasi Perlindungan Debu dan Percikan Air Casing&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun uji verifikasi praktis untuk memastikan penutup panel kontrol melindungi papan sirkuit dari debu dan cipratan air ringan.</p>
  <h4>Poin bahasan</h4><p>Spesifikasi contoh: 'Casing harus mencegah masuknya air saat disemprot dari segala arah atas selama $5\text{ menit}$ tanpa tetesan menyentuh papan elektronik dalam'; persiapan kertas indikator kelembapan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus biner dan visual: tidak ada tetesan air di area elektronik bagian dalam dan kertas indikator tetap kering sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja latihan: (1) pasang kertas tisu kering atau indikator air di bagian dalam casing di sekitar papan sirkuit; (2) tutup rapat sesuai torsi baut desain; (3) semprot air bertekanan ringan dari sudut $0^\circ$–$60^\circ$ vertikal selama $5\text{ menit}$; (4) keringkan bagian luar sebelum membuka casing untuk inspeksi [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembukaan casing menunjukkan sedikit rembesan air di sudut bawah dekat kabel masuk (gasket terjepit); papan sirkuit aman namun jalur kabel perlu dilengkapi rubber grommet atau drip loop. Latihan: Mengapa sangat penting mengeringkan bagian luar casing terlebih dahulu sebelum membuka sekrup inspeksi?</p>
  <h4>Batas Cakupan</h4><p>Uji ini merupakan pre-compliance internal; bukan pengganti uji resmi ruang IP tersertifikasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep uji lingkungan Bab 3B dan pre-compliance Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Membuka tutup casing saat masih basah kuyup sehingga air luar menetes ke dalam dan disalahartikan sebagai kegagalan segel.</p>
  </details>
  <details>
  <summary><h3>D. Menggabungkan Ketiga Uji ke Format Tabel DVP&amp;R Mini</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menggabungkan Ketiga Uji ke Format Tabel DVP&amp;R Mini&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memasukkan hasil ketiga latihan ke dalam satu lembar kerja DVP&amp;R terpadu yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Pengisian seluruh kolom wajib (`ID`, `Spec`, `Metode`, `Kriteria`, `Sampel`, `Aktual`, `Status`); penautan nomor foto bukti [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi dokumen: setiap angka yang ditulis di berita acara harus sama persis dengan yang tercatat di kolom `Aktual`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penggabungan: (1) susun 3 baris berurutan `T-01`, `T-02`, `T-03`; (2) periksa apakah urutan sudah dari non-destruktif ke destruktif (Bab 2C); (3) tambahkan kolom PIC dan tanggal; (4) verifikasi ulang semua satuan SI [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baris 1–3 menampilkan status lengkap dengan satuan `mm`, `N`, dan `kering/basah`, masing-masing bertautan ke file `foto_T01.jpg`, `log_T02.csv`, dan `foto_T03.jpg`. Latihan: Urutkan ketiga uji ini jika hanya tersedia 1 buah sampel kotak lengkap untuk seluruh pengujian.</p>
  <h4>Batas Cakupan</h4><p>Format mini sebagai latihan dasar sebelum membangun DVP&amp;R puluhan baris.</p>
  <h4>Keterkaitan</h4><p>Memperkuat penguasaan dokumen Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan `kgf` pada satu baris dan `N` pada baris lain tanpa keterangan konversi.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Silang Teman Sejawat atas Rencana Uji yang Dibuat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Evaluasi Silang Teman Sejawat atas Rencana Uji yang Dibuat&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguji kejelasan instruksi kerja rencana uji sendiri dengan memintanya dibaca rekan yang tidak terlibat perancangan.</p>
  <h4>Poin bahasan</h4><p>Uji keterbacaan: dapatkah rekan tersebut menyiapkan alat dan menyimpulkan LULUS/GAGAL tanpa bertanya balik kepada penulis?; revisi bagian yang ambigu [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria instruksi siap pakai: nol pertanyaan klarifikasi mengenai nilai batas, durasi tahan, atau posisi pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist review sebaya: (1) apakah alat ukur disebut jelas? (2) apakah kondisi uji (suhu, beban, arah) spesifik? (3) apakah batas angka lulus tidak ambigu? (4) apakah syarat keselamatan penguji sudah ditulis? [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat rekan membaca Latihan 1, ia bertanya 'beban $500\text{ N}$ digantung di ujung luar atau di tengah braket?'; pertanyaan ini langsung memperbaiki prosedur menjadi 'digantung tepat pada garis sumbu lubang baut terluar'. Latihan: Tukarkan 1 baris DVP&amp;R Anda dengan rekan dan catat 2 kalimat yang masih ambigu.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan audit eksternal.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok latihan praktis Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menulis instruksi uji singkat bergaya catatan pribadi yang hanya dipahami oleh penulisnya sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Uji Ketahanan Dipercepat dan Batas Ekstrapolasinya ke Umur Nyata Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan dasar pengujian umur dipercepat (Accelerated Life Testing / ALT) untuk memadatkan uji bertahun-tahun ke dalam hitungan minggu, disertai peringatan ketat atas batas ekstrapolasinya [S6].</p>
  <details>
  <summary><h3>A. Prinsip Kerja Uji Dipercepat: Menaikkan Stres tanpa Mengubah Mode Gagal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Prinsip Kerja Uji Dipercepat: Menaikkan Stres tanpa Mengubah Mode Gagal&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan alasan peningkatan suhu, beban, atau frekuensi dapat mempercepat keausan dan risiko terbesar jika stres dinaikkan kelewat tinggi.</p>
  <h4>Poin bahasan</h4><p>Pengertian faktor percepatan (Acceleration Factor, AF); syarat mutlak bahwa mode kegagalan pada stres tinggi harus sama persis dengan mode kegagalan di lapangan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan dasar: $t_{\text{normal}} = AF \times t_{\text{dipercepat}}$, dengan $AF \gt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kehati-hatian: (1) identifikasi mekanisme gagal dominan (mis. getas elastomer karena panas, kelelahan logam, keausan gesek); (2) naikkan hanya variabel pemicu mekanisme tersebut dalam batas wajar; (3) periksa secara visual sampel yang gagal apakah kerusakannya sama seperti kerusakan lapangan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji ketahanan selang karet pada suhu $75^\circ\text{C}$ untuk mempercepat penuaan termal masih masuk akal, namun memanaskannya ke $180^\circ\text{C}$ akan langsung melelehkan karet — mode gagalnya berubah total dan tak lagi mewakili umur nyata. Latihan: Sebutkan 1 risiko jika mempercepat uji beban baja melampaui batas luluh materialnya.</p>
  <h4>Batas Cakupan</h4><p>Bukan manual pemodelan statistik ALT Weibull/Arrhenius lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pendalaman sekilas atas uji ketahanan Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu dan tegangan setinggi mungkin agar pengujian selesai dalam 1 jam lalu mengklaim setara 10 tahun pakai.</p>
  </details>
  <details>
  <summary><h3>B. Model Arrhenius Sederhana untuk Penuaan Termal Sekilas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Model Arrhenius Sederhana untuk Penuaan Termal Sekilas&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami konsep faktor percepatan suhu Arrhenius pada material polimer, isolator listrik, dan pelumas.</p>
  <h4>Poin bahasan</h4><p>Peran energi aktivasi ($E_a$), konstanta Boltzmann ($k_B$), suhu pakai ($T_{\text{use}}$), dan suhu uji ($T_{\text{test}}$) dalam satuan Kelvin absolut [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Arrhenius: $AF = \exp\left[\frac{E_a}{k_B}\left(\frac{1}{T_{\text{use}}} - \frac{1}{T_{\text{test}}}\right)\right]$, dengan $k_B = 8{,}617 \times 10^{-5}\text{ eV/K}$ dan $T$ wajib dalam Kelvin ($\text{K} = ^\circ\text{C} + 273{,}15$) [S6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi awal: (1) konversikan suhu ke Kelvin; (2) pakai nilai $E_a$ tipikal dari literatur material (mis. $0{,}7\text{ eV}$ sebagai contoh ilustratif); (3) hitung $AF$; (4) ingat bahwa ketepatan $AF$ sangat sensitif terhadap nilai $E_a$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $E_a = 0.7\text{ eV}$, suhu pakai $25^\circ\text{C}$ ($298{,}15\text{ K}$), dan suhu uji $75^\circ\text{C}$ ($348{,}15\text{ K}$), diperoleh $AF = 50.0$. Artinya $100$ jam uji panas kira-kira sebanding dengan $5005$ jam penuaan termal (sekilas!). Latihan: Jelaskan mengapa kesalahan kecil pada asumsi $E_a$ bisa mengubah hasil $AF$ secara drastis.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai contoh konseptual orde besar; nilai $E_a$ nyata wajib diukur dari uji multi-suhu khusus atau merujuk standar material.</p>
  <h4>Keterkaitan</h4><p>Membantu penentuan batas klaim umur pakai pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka suhu dalam derajat Celsius langsung ke rumus Arrhenius sehingga menghasilkan pembagian dan angka eksponensial keliru.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali Efek Panas Mandiri saat Mempercepat Frekuensi Siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengenali Efek Panas Mandiri saat Mempercepat Frekuensi Siklus&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghentikan percepatan frekuensi mekanis bila mulai timbul panas gesekan buatan (self-heating) yang tak terjadi di lapangan.</p>
  <h4>Poin bahasan</h4><p>Pemanasan viskoelastik pada karet/plastik dan gesekan bantalan pada laju tinggi; pemantauan suhu permukaan dengan kamera termal/termokopel selama uji [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat percepatan siklus aman: kenaikan suhu permukaan sampel akibat frekuensi tinggi harus tetap di bawah batas transisi material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kontrol: (1) jalankan uji awal selama 30 menit pada frekuensi dipercepat; (2) ukur suhu permukaan titik gesek/tekuk; (3) jika suhu melonjak abnormal dibanding kondisi normal, turunkan frekuensi atau tambah waktu jeda pendinginan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Engsel plastik yang ditekuk $5\times$ per detik terasa panas dan patah di siklus ke-800; ketika diberi jeda dingin agar kembali ke suhu ruang, engsel sanggup melewati $5.000$ siklus normal. Latihan: Tentukan cara sederhana mendinginkan ruang uji saat mempercepat siklus motor kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan perpindahan panas transien.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan peringatan frekuensi uji Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan patah akibat leleh panas gesekan dengan kegagalan kelelahan murni.</p>
  </details>
  <details>
  <summary><h3>D. Batas Ekstrapolasi dan Kewajiban Menyatakan Asumsi di Laporan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Batas Ekstrapolasi dan Kewajiban Menyatakan Asumsi di Laporan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menulis batas ketidakpastian saat mempresentasikan hasil uji dipercepat kepada manajemen atau pelanggan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara uji kualifikasi komparatif (A lebih awet dari B) versus klaim garansi absolut (pasti tahan tepat 10 tahun); larangan klaim berlebih [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji dipercepat paling andal untuk membandingkan dua desain (A vs B), bukan meramal tanggal tepat kerusakan unit lapangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaporan jujur: (1) tulis faktor percepatan yang diasumsikan beserta sumbernya; (2) nyatakan bahwa hasil merupakan estimasi indikatif; (3) lanjutkan pemantauan lapangan nyata pada produk Batch 1 untuk kalibrasi ulang [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan mencatat: 'Hasil uji 200 jam pada $75^\circ\text{C}$ menunjukkan Desain B bertahan $2{,}5\times$ lebih lama dari Desain A; ekstrapolasi ke umur 5 tahun di suhu ruang masih perlu dikonfirmasi data lapangan'. Latihan: Ubah kalimat iklan 'terbukti tahan 15 tahun!' menjadi kalimat teknis yang akurat.</p>
  <h4>Batas Cakupan</h4><p>Menutup peringatan batas ekstrapolasi.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan klaim rilis Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tebakan faktor percepatan menjadi janji garansi tertulis tanpa dukungan data kegagalan lapangan.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Uji Dipercepat: Uji Komparatif dengan Produk Pesaing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Alternatif Uji Dipercepat: Uji Komparatif dengan Produk Pesaing&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memanfaatkan uji ketahanan stres tinggi yang sama terhadap produk acuan (benchmark) yang sudah terbukti awet di pasar.</p>
  <h4>Poin bahasan</h4><p>Prinsip perbandingan berdampingan (side-by-side benchmark test); menghilangkan sebagian besar kebutuhan menebak angka $E_a$ absolut [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria praktis sederhana: bila produk baru bertahan $\ge$ umur uji produk benchmark teruji pada stres yang sama, keyakinan desain meningkat tajam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaksanaan: (1) beli 1–2 unit produk pesaing atau generasi lama yang rekam jejaknya sudah diketahui; (2) uji bersamaan di rig yang sama pada stres tinggi; (3) bandingkan waktu dan mode kegagalan keduanya [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah desain pompa baru diuji berdampingan dengan pompa generasi lama yang terbukti jarang rusak selama 5 tahun; keduanya mengalami kondisi air kotor dan suhu tinggi identik, dan pompa baru bertahan $30\%$ lebih lama. Latihan: Sebutkan 1 kelemahan jika produk benchmark memakai mekanisme kegagalan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tetap tidak menggantikan uji keselamatan wajib.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum membahas sampel produksi awal (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rekam jejak keandalan produk generasi sebelumnya saat menentukan durasi uji produk baru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sampel Uji dari Produksi Awal versus Sampel Prototipe Bengkel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan kualitas keterwakilan hasil pengujian antara prototipe buatan bengkel/cetak 3D terhadap unit produksi awal (pilot run) yang keluar dari cetakan dan lini pabrik sesungguhnya [S1][S4].</p>
  <details>
  <summary><h3>A. Perbedaan Fisik antara Prototipe Bengkel dan Unit Produksi Massal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Perbedaan Fisik antara Prototipe Bengkel dan Unit Produksi Massal&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi perbedaan sifat material, tegangan sisa, kekasaran permukaan, dan toleransi yang membuat prototipe berperilaku berbeda dari produk massal.</p>
  <h4>Poin bahasan</h4><p>Cetak 3D FDM/SLA (anisotropis, ikatan antar-lapis lebih lemah) versus cetak injeksi (isotropis relatif, tegangan sisa, garis las lelehan); permesinan CNC versus pengecoran [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perbedaan proses manufaktur berpotensi mengubah mode kegagalan maupun kekuatan puncak secara signifikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) catat proses pembuatan sampel uji pada kolom DVP&amp;R; (2) tandai bila material atau proses berbeda dari desain produksi massal; (3) rencanakan uji ulang wajib saat unit cetakan produksi pertama (T1/pilot run) tersedia [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klip casing hasil cetak 3D PLA terasa kaku dan mudah patah setelah 20 tekukan, sedangkan versi cetak injeksi ABS/PP jauh lebih ulet. Sebaliknya, blok hasil frais CNC pejal jauh lebih kuat daripada hasil die casting yang bisa berpori. Latihan: Jelaskan mengapa hasil uji tahan jatuh prototipe SLA tidak dapat dijadikan bukti rilis akhir.</p>
  <h4>Batas Cakupan</h4><p>Fidelitas prototipe cetak 3D dibahas lebih dalam pada Blueprint Buku 66.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 66 dengan keabsahan bukti rilis pada Buku 67.</p>
  <h4>Kesalahan umum</h4><p>Mengirim hasil uji kekuatan dari sampel bubut tunggal untuk meloloskan desain komponen yang akan dicor pasir massal.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Pilot Run (Produksi Awal) untuk Validasi Proses</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konsep Pilot Run (Produksi Awal) untuk Validasi Proses&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami tujuan menjalankan batch produksi kecil (mis. 20–100 unit) menggunakan perkakas dan operator pabrik sesungguhnya.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi cetakan produksi (T0/T1/T2), kecepatan perakitan operator nyata, konsistensi torsi, serta variasi antar-unit (piece-to-piece variation) [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pilot run membuktikan tidak hanya 'apakah 1 unit desain bagus', melainkan 'apakah pabrik mampu membuatnya secara konsisten'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah eksekusi: (1) jalankan lini produksi memakai SOP dan perkakas final; (2) catat semua hambatan perakitan atau cacat cetakan yang muncul; (3) ambil sampel acak dari awal, tengah, dan akhir batch untuk masuk uji ulang DVP&amp;R [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat pilot run 50 unit pompa, ditemukan 4 unit bocor tipis karena operator mengencangkan baut penutup terlalu kencang tanpa kunci torsi — masalah yang tak pernah muncul saat prototipe dirakit perlahan oleh insinyur. Latihan: Sebutkan 2 perbedaan kondisi kerja saat insinyur merakit prototipe versus saat lini pabrik merakit pilot run.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendalian proses statistik SPC massal penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting sebelum keputusan rilis penuh Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung memesan produksi massal 10.000 unit setelah lulus uji 2 sampel buatan tangan tanpa menjalankan pilot run.</p>
  </details>
  <details>
  <summary><h3>C. Pelabelan Status Sampel agar Tidak Tertukar di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pelabelan Status Sampel agar Tidak Tertukar di Laboratorium&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menerapkan sistem penandaan fisik jelas pada setiap sampel uji agar hasil prototipe lama tidak tercampur dengan hasil pilot run.</p>
  <h4>Poin bahasan</h4><p>Format kode label: `[Proyek]-[Tahap: PROTO/T1/PILOT]-[Rev]-[No. Seri]`; penggunaan stiker warna berbeda tiap tahap; larangan menguji sampel tanpa label identitas [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh label: `PMP-PILOT-RevB-007` (pompa tahap pilot run, revisi desain B, unit nomor 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penertiban: (1) tempelkan label permanen tahan air pada setiap sampel begitu selesai dibuat; (2) tulis nomor seri sampel pada setiap baris hasil uji di DVP&amp;R; (3) simpan sampel uji lama di rak terpisah [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua casing berwarna hitam persis sama berada di meja lab—satu dari cetakan T0 gagal dan satu dari cetakan T1 sudah direvisi. Tanpa label nomor seri, teknisi bisa keliru menguji ulang cetakan T0. Latihan: Buat format kode label sederhana untuk prototipe revisi 2 unit ke-3.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan sistem pelacakan barcode ERP pabrik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keteraturan arsip bukti Bab 2D dan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan lima sampel revisi berbeda di satu kotak tanpa satu pun tanda pengenal.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan Uji Mana yang Wajib Diulang dengan Sampel Produksi Awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan Uji Mana yang Wajib Diulang dengan Sampel Produksi Awal&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun daftar pendek uji kritis yang harus dijalankan ulang pada unit pilot run meski sudah pernah lulus di prototipe.</p>
  <h4>Poin bahasan</h4><p>Prioritas uji ulang: uji keselamatan wajib, uji dimensi antarmuka/toleransi, uji kebocoran/kekuatan yang sensitif terhadap proses cetak, serta uji kebisingan rakitan akhir [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip utama: setiap uji yang hasilnya dipengaruhi oleh **variasi proses produksi** wajib diverifikasi ulang pada unit pilot run.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) tinjau seluruh baris DVP&amp;R yang lulus pada tahap prototipe; (2) tandai uji yang peka terhadap cetakan, pengelasan, atau torsi perakitan; (3) jadwalkan uji ulang sampel pilot run sebelum tanda tangan rilis [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pompa air, uji kurva head-debit, uji tekan kebocoran, dan uji keselamatan listrik wajib diulang dengan unit pilot run; uji kestabilan kemasan dus mungkin cukup sekali jika dus tidak berubah. Latihan: Tentukan apakah uji tahan jatuh casing plastik wajib diulang setelah beralih dari cetak 3D ke cetak injeksi.</p>
  <h4>Batas Cakupan</h4><p>Menjadi dasar penghematan uji ulang terbatas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14 dengan Bab 15 (keputusan rilis) dan Bab 16 (sertifikasi wajib).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh baris DVP&amp;R sudah 'final selesai' hanya karena pernah lulus pada prototipe bengkel.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung Variasi Antar-Unit pada Sampel Pilot Run</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung Variasi Antar-Unit pada Sampel Pilot Run&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mencatat sebaran sederhana (min, rata-rata, max, rentang) dari sampel pilot run untuk mendeteksi masalah konsistensi pabrik.</p>
  <h4>Poin bahasan</h4><p>Perbandingan rentang hasil aktual terhadap lebar toleransi spesifikasi; identifikasi unit ekstrem (pencilan) yang mendekati batas gagal [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang sampel $R = x_{\max} - x_{\min}$; bila $R$ sudah mendekati atau melampaui setengah lebar toleransi, proses produksi berisiko menghasilkan cacat massal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) ukur minimal 5–10 unit acak dari batch pilot run; (2) plot semua titik nilai di antara garis batas bawah dan atas spesifikasi; (3) periksa apakah titik mengumpul di tengah atau meleset ke salah satu sisi batas [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 5 unit pompa pilot run, tinggi dorong tercatat $[11{,}5;\; 11{,}6;\; 11{,}5;\; 11{,}7;\; 11{,}5]\text{ m}$ terhadap batas minimum $11{,}4\text{ m}$ — sangat rapat (konsisten), namun terlalu dekat batas bawah sehingga margin kecil. Latihan: Apa tindakan yang lebih baik: memperlebar batas spek atau menyelidiki kenapa rata-rata turun dari $12{,}0\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Analisis kapabilitas proses $C_p/C_{pk}$ mendalam berada pada rumpun Statistika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman zona abu-abu pengukuran Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur 1 unit 'terbaik' dari batch pilot run lalu mengabaikan konsistensi 49 unit sisanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Keputusan Rilis berdasarkan Bukti Uji dan Sisa Risiko yang Dinyatakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu cara mengambil keputusan Go / Conditional Go / Hold / No-Go secara objektif berdasarkan bukti pengujian serta menyatakan sisa risiko (residual risk) secara transparan [S2][S4][S5].</p>
  <details>
  <summary><h3>A. Empat Kategori Keputusan Rilis Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Empat Kategori Keputusan Rilis Produk&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan syarat tegas untuk masing-masing opsi putusan rilis di gerbang akhir proyek.</p>
  <h4>Poin bahasan</h4><p>Definisi `GO` (semua uji kritis lulus, siap produksi penuh), `Conditional GO` (hanya ada deviasi minor non-keselamatan dengan rencana tutup jelas), `HOLD` (menunggu hasil uji penting/perbaikan), dan `NO-GO` (kegagalan keselamatan atau fungsi pokok tak terselesaikan) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada kategori `GO` bila masih terdapat satu pun status `GAGAL` atau `BELUM` pada pengujian keselamatan wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur putusan: (1) periksa syarat penghenti mutlak (keselamatan &amp; legal); (2) periksa seluruh baris kritis DVP&amp;R; (3) periksa status waiver minor; (4) pilih satu putusan tegas dan dokumentasikan tanda tangan penanggung jawab [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pompa lulus seluruh uji kinerja, kebocoran, dan keselamatan listrik namun ada deviasi minor suara $+0{,}5\text{ dBA}$, putusan paling profesional adalah `Conditional GO` untuk batch awal sambil menyiapkan peredam karet di batch kedua. Latihan: Tentukan putusan tepat jika uji rotor terkunci belum selesai karena lab sibuk.</p>
  <h4>Batas Cakupan</h4><p>Keputusan bisnis/pemasaran waktu peluncuran tetap berada di luar lingkup teknis buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak keputusan dari rangkaian gerbang Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan putusan `GO` karena alasan 'tanggal pameran sudah besok' meski uji keselamatan kritis belum selesai.</p>
  </details>
  <details>
  <summary><h3>B. Menyatakan Sisa Risiko (Residual Risk) Secara Tertulis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyatakan Sisa Risiko (Residual Risk) Secara Tertulis&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merumuskan sisa risiko yang tetap ada setelah perbaikan dan pengujian selesai tanpa menyembunyikannya.</p>
  <h4>Poin bahasan</h4><p>Tidak ada produk fisik dengan risiko nol mutlak; penulisan daftar sisa risiko (mis. 'belum diuji di suhu di bawah $-10^\circ\text{C}$' atau 'sensitif terhadap pasir kasar'); pencantuman di buku manual pengguna [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Format pernyataan sisa risiko: `(Kondisi Sisa Risiko, Potensi Dampak, Tindakan Mitigasi/Peringatan Manual, Penyetuju)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dokumentasi: (1) kumpulkan semua skenario yang sengaja tidak diuji atau memiliki margin tipis; (2) tulis secara spesifik dan jujur; (3) pastikan pengguna akhir mendapat peringatan jelas pada label atau buku petunjuk [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sisa risiko pompa air: 'Pompa hanya diuji dengan air bersih hingga $40^\circ\text{C}$; pemakaian dengan air berlumpur pekat dapat mempercepat keausan seal'. Mitigasi: wajib cantumkan saringan input dan batasan suhu di buku manual. Latihan: Tulis 1 pernyataan sisa risiko untuk sebuah kursi lipat aluminium yang diuji sampai beban $100\text{ kg}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian hukum pertanggungjawaban produk (product liability).</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan batas klaim uji dipercepat Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'tidak ada risiko sama sekali' di lembar pengesahan rilis produk.</p>
  </details>
  <details>
  <summary><h3>C. Rencana Pemantauan Pasca-Rilis pada Batch Pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Rencana Pemantauan Pasca-Rilis pada Batch Pertama&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan mekanisme umpan balik cepat dari keluhan pelanggan atau klaim garansi awal setelah produk dijual.</p>
  <h4>Poin bahasan</h4><p>Pemantauan 90 hari pertama (early warning); pelacakan jenis kerusakan dominan pada unit kembali; jalur cepat untuk menghentikan pengiriman bila cacat serius terdeteksi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator peringatan dini: apabila tingkat kegagalan lapangan awal melampaui ambang yang ditetapkan (mis. $\gt 1\text{–}2\%$ dalam 90 hari), aktifkan investigasi segera.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pasca-rilis: (1) hubungkan tim layanan purna jual/garansi dengan tim desain; (2) minta setiap unit rusak awal dikirim utuh untuk dianalisis (Bab 8B); (3) cocokkan kegagalan lapangan dengan prediksi DVP&amp;R [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika 3 dari 100 unit pompa Batch 1 dikembalikan karena bocor setelah 2 bulan pemakaian nyata padahal lulus uji bangku, tim segera membandingkan air lapangan (mengandung pasir halus) dengan air bersih laboratorium. Latihan: Sebutkan 2 data terpenting yang harus dicatat saat pelanggan mengembalikan produk rusak.</p>
  <h4>Batas Cakupan</h4><p>Bukan sistem CRM atau layanan pelanggan penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus umpan balik dari dunia nyata kembali ke validasi Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Membubarkan tim penguji sepenuhnya begitu produk dikirim ke gudang tanpa memantau keluhan 3 bulan pertama.</p>
  </details>
  <details>
  <summary><h3>D. Menghindari Keputusan Rilis Berbasis Tekanan Jadwal Semata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghindari Keputusan Rilis Berbasis Tekanan Jadwal Semata&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyajikan argumen teknis berbasis risiko dan biaya penarikan produk untuk menahan rilis prematur secara profesional.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kualitatif biaya penundaan 2 minggu untuk perbaikan kecil versus biaya penarikan massal (recall), kerusakan reputasi, dan risiko cedera [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip manajemen risiko: menunda rilis untuk menutup risiko keselamatan selalu jauh lebih murah dibandingkan merilis lalu menarik produk dari pasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah komunikasi: (1) tunjukkan fakta angka gagal dengan tenang tanpa menyalahkan; (2) jelaskan dampak konkret bila dirilis sekarang; (3) tawarkan opsi solusi tercepat (mis. perbaikan sementara atau uji paralel) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjelaskan kepada manajemen bahwa penundaan 1 minggu untuk mengganti kabel berinsulasi tipis mencegah risiko terbakar dan potensi penarikan seluruh batch 1.000 unit membuat keputusan `HOLD` mudah dipahami. Latihan: Rumuskan 1 kalimat argumen profesional untuk menolak rilis saat uji beban keselamatan gagal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komunikasi teknis berbasis bukti.</p>
  <h4>Keterkaitan</h4><p>Memperkuat etika rekayasa Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memilih diam dan menandatangani persetujuan rilis meski mengetahui adanya risiko keselamatan serius.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pengesahan Akhir Dokumen Rilis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Daftar Pengesahan Akhir Dokumen Rilis&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun blok tanda tangan persetujuan lintas fungsi agar tanggung jawab keputusan rilis terdokumentasi jelas.</p>
  <h4>Poin bahasan</h4><p>Peran minimal penanda tangan: Penanggung Jawab Desain, Penanggung Jawab Uji/Mutu, dan Pemilik Produk/Operasi; pencatatan tanggal serta nomor revisi produk [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti rilis sah memuat: `Status Putusan + Nomor Revisi + Daftar Sisa Risiko + Tanda Tangan Lengkap`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pengesahan: (1) pastikan tidak ada halaman DVP&amp;R yang hilang; (2) pastikan semua waiver aktif telah terlampir; (3) arsipkan salinan bertanda tangan ke folder permanen (Bab 10E) [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lembar rilis `PMP-REL-RevB` mencantumkan tanda tangan desainer, teknisi lab, dan manajer produksi dengan putusan `GO — Batch 1 (50 unit)` bertanggal jelas. Latihan: Siapa saja 3 peran minimal yang harus menyetujui rilis sebuah alat listrik bengkel?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas format akreditasi regulasi pemerintah khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok keputusan rilis sebelum masuk ke pengujian keamanan wajib Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merilis gambar ke pabrik hanya lewat pesan chat singkat tanpa arsip tanda tangan pengesahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Keamanan Wajib dan Dokumentasinya sebelum Produk Dijual</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pentingnya pengujian keselamatan wajib yang diatur regulasi, kelengkapan berkas teknis (technical file), serta konsekuensi hukum bila melewatkannya [S4][S5].</p>
  <details>
  <summary><h3>A. Memisahkan Uji Kinerja Komersial dari Uji Keselamatan Wajib</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Memisahkan Uji Kinerja Komersial dari Uji Keselamatan Wajib&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan bahwa pengujian keselamatan wajib mendapat prioritas absolut dan tidak pernah dikompromikan oleh efisiensi biaya.</p>
  <h4>Poin bahasan</h4><p>Perbedaan dampak: gagal kinerja membuat pelanggan kecewa, gagal keselamatan dapat melukai/membunuh pengguna dan berujung sanksi hukum; contoh kategori wajib (listrik, bejana tekan, mainan anak) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan nol toleransi: seluruh uji keselamatan wajib memiliki status biner (`LULUS` atau `BLOKIR RILIS`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemisahan: (1) tandai semua baris DVP&amp;R yang bersumber dari regulasi wajib dengan label `SAFETY-CRITICAL`; (2) alokasikan laboratorium tersertifikasi bila diwajibkan regulasi; (3) jangan beri izin waiver pada baris ini [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pompa air listrik, uji ketahanan isolasi tegangan tinggi dan uji proteksi arus bocor berstatus `SAFETY-CRITICAL` dan wajib lulus 100% di lab sebelum produk dipasarkan. Latihan: Tentukan 2 parameter `SAFETY-CRITICAL` pada sebuah kompor gas portabel.</p>
  <h4>Batas Cakupan</h4><p>Rincian teknis undang-undang spesifik per negara tetap wajib diperiksa ke regulator setempat.</p>
  <h4>Keterkaitan</h4><p>Memperdalam pembahasan uji keamanan Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan risiko gagal uji keselamatan dengan gagal uji estetika warna casing.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Berkas Teknis Kepatuhan (Technical Compliance File)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Berkas Teknis Kepatuhan (Technical Compliance File)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengumpulkan dokumen inti yang diminta otoritas pengawas pasar untuk membuktikan bahwa produk aman secara desain maupun pengujian.</p>
  <h4>Poin bahasan</h4><p>Isi berkas: deskripsi produk &amp; gambar kerja, daftar material kritis (BOM komponen pengaman), laporan hasil uji lab resmi, salinan label peringatan, dan buku panduan keselamatan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Berkas teknis harus selaras **100%** dengan versi produk yang benar-benar dijual di pasaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist kelengkapan: (1) simpan sertifikat uji pihak ketiga; (2) lampirkan lembar spesifikasi komponen keamanan (seperti thermal protector atau kabel bersertifikat); (3) lampirkan contoh label permanen dan buku manual bahasa lokal [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkas kepatuhan pompa memuat sertifikat motor/kabel, laporan uji IPX4 &amp; locked-rotor, gambar rakitan final `Rev B`, serta salinan PDF buku panduan berbahasa Indonesia yang memuat peringatan keselamatan air/listrik. Latihan: Sebutkan akibat bila pabrikan mengganti pemasok kabel pengaman tanpa memperbarui berkas teknis.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan pendaftaran merek dagang atau paten.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian dari arsip permanen Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Tidak menyimpan salinan sertifikat komponen pengaman yang dibeli dari pemasok.</p>
  </details>
  <details>
  <summary><h3>C. Kesesuaian Label Peringatan dan Penandaan Permanen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kesesuaian Label Peringatan dan Penandaan Permanen&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memverifikasi bahwa label rating teknis (tegangan, arus, tekanan maks) dan peringatan bahaya terpasang permanen serta terbaca jelas.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan isi label wajib (rating, model, nomor seri, simbol bahaya/IP); uji gosok ringan agar tulisan tidak mudah luntur terkena air, oli, atau gesekan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Label keselamatan dianggap gagal bila mudah mengelupas atau teksnya hilang setelah terpapar lingkungan kerja normal produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) periksa kesesuaian angka rating di label terhadap hasil uji terukur; (2) periksa ukuran huruf dan kontras warna; (3) lakukan uji gosok dengan kain basah/alkohol ringan sesuai panduan standar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Label spesifikasi pompa mencantumkan `220V~ 50Hz | 1,8 A | IPX4 | Suhu Air Maks 40°C` dicetak pada stiker vinil tahan air di bagian samping motor yang mudah terlihat. Latihan: Mengapa label peringatan bahaya tidak cukup hanya ditempel di kotak kardus kemasan?</p>
  <h4>Batas Cakupan</h4><p>Selaras dengan prinsip label sebagai pelengkap terakhir pada Blueprint Buku 65.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dokumentasi keselamatan rilis Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menempel stiker kertas biasa yang langsung hancur pada pemakaian minggu pertama.</p>
  </details>
  <details>
  <summary><h3>D. Peran Pengujian Laboratorium Pihak Ketiga yang Terakreditasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Peran Pengujian Laboratorium Pihak Ketiga yang Terakreditasi&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memahami kapan laporan uji internal tidak cukup dan dibutuhkan laporan resmi dari laboratorium independen terakreditasi.</p>
  <h4>Poin bahasan</h4><p>Perbedaan laporan uji internal versus sertifikat laboratorium pihak ketiga (mis. standar ISO/IEC 17025); persiapan sampel utuh dan biaya/jadwal kirim [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Sertifikasi resmi memverifikasi bahwa pengujian dilakukan tanpa konflik kepentingan dengan peralatan terkalibrasi sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan pengiriman: (1) jalankan pre-compliance internal dulu (Bab 4C); (2) kirim sampel yang dibuat dari proses produksi final (bukan cetak 3D); (3) sertakan gambar rakitan dan daftar komponen kritis [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencantumkan tanda SNI wajib pada peralatan listrik rumah tangga, sampel wajib diuji oleh laboratorium terakreditasi yang ditunjuk regulator. Latihan: Daftar 2 risiko bila sampel yang dikirim ke lab eksternal belum pernah dicek secara internal.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci prosedur administratif pengajuan sertifikasi instansi tertentu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan hierarki standar Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mengirim sampel revisi berbeda ke lab sertifikasi dari desain yang nanti diproduksi massal.</p>
  </details>
  <details>
  <summary><h3>E. Menjaga Kepatuhan Setelah Perubahan Komponen atau Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menjaga Kepatuhan Setelah Perubahan Komponen atau Pemasok&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendeteksi kapan pergantian satu komponen murah dari pemasok baru dapat membatalkan sertifikasi keselamatan produk.</p>
  <h4>Poin bahasan</h4><p>Komponen kritis keselamatan (sakelar, sekring termal, plastik tahan api, segel tekanan); kewajiban memberi tahu lab/menguji ulang bila komponen kritis berubah [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip perubahan aman: mengganti komponen bertanda `SAFETY-CRITICAL` menuntut evaluasi ulang kepatuhan sebelum produk boleh dijual kembali.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kendali perubahan: (1) beri tanda pada BOM untuk semua komponen kritis keselamatan; (2) larang tim pembelian mengganti pemasok komponen tersebut tanpa izin tim teknik; (3) dokumentasikan hasil uji verifikasi pengganti [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengganti bahan casing motor dari plastik tahan api (UL94 V-0) menjadi plastik daur ulang biasa untuk menghemat biaya membatalkan kelulusan uji api dan membahayakan pengguna. Latihan: Sebutkan 2 komponen kritis pada setrika listrik yang tidak boleh diganti sembarangan oleh bagian pembelian.</p>
  <h4>Batas Cakupan</h4><p>Terhubung erat dengan pengendalian perubahan desain pada Bab 17–18.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan keselamatan wajib sebelum manajemen perubahan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan bagian pembelian mengganti merek thermal protector tanpa memberi tahu insinyur desain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Mengelola Perubahan Rancangan yang Dipicu Kegagalan Satu Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alur sistematis mengubah rancangan akibat temuan gagal uji agar perbaikan menyelesaikan masalah tanpa menciptakan cacat baru di area lain (efek samping) [S2][S4].</p>
  <details>
  <summary><h3>A. Menganalisis Efek Samping sebelum Memutuskan Revisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menganalisis Efek Samping sebelum Memutuskan Revisi&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memetakan dampak berantai (ripple effect) satu perubahan dimensi atau material terhadap komponen tetangga, berat, biaya, dan perkakas.</p>
  <h4>Poin bahasan</h4><p>Contoh: menebalkan dinding plastik untuk lolos uji jatuh dapat mengubah ruang komponen dalam, memperlambat pendinginan cetakan, dan menaikkan berat; analisis dampak lintas aspek [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perubahan desain harus diperiksa dampaknya terhadap `(Fungsi, Antarmuka Fisik, Biaya/Cetakan, Keselamatan, Uji Lain)`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi dampak: (1) tulis usulan perubahan spesifik; (2) identifikasi seluruh komponen yang bersentuhan dengannya; (3) periksa apakah cetakan atau jig ikut berubah; (4) daftarkan baris DVP&amp;R mana yang terdampak [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambah ketebalan rusuk dudukan motor pompa dari $2{,}0$ menjadi $4{,}0\text{ mm}$ mencegah patah saat uji jatuh, tetapi memicu cekungan susut (DFM Bab 15 Buku 64) dan menyentuh kaki kapasitor di sebelahnya. Latihan: Sebutkan 2 efek samping yang harus dicek bila panjang baut diperpanjang $5\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen perubahan PLM enterprise.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan penemuan akar masalah Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengubah satu bagian CAD di hari yang sama tanpa memberi tahu tim perkakas maupun tim pengujian.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun Permintaan Perubahan Rekayasa (ECR/ECO) Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Permintaan Perubahan Rekayasa (ECR/ECO) Ringkas&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendokumentasikan setiap revisi desain pasca-uji dalam format satu lembar agar seluruh tim memakai gambar versi terbaru.</p>
  <h4>Poin bahasan</h4><p>Isi minimum ECR/ECO: nomor revisi (`Rev A -> Rev B`), pemicu (ID uji gagal), deskripsi sebelum vs sesudah, komponen terdampak, status stok lama, dan tanggal efektif [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan satu sumber kebenaran: gambar lama langsung ditandai `USANG / OBSOLETE` begitu `Rev B` diterbitkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) isi formulir perubahan singkat lengkap dengan referensi baris DVP&amp;R gagal; (2) tinjau bersama tim produksi dan mutu; (3) naikkan kode revisi pada gambar dan BOM; (4) bagikan ke bengkel dan lab uji [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: `ECO-014 | Pemicu: Gagal T-05 (seal bocor jam 250) | Revisi: Tambah chamfer 0,5x45° di mulut alur O-ring (Rev A -> B) | Stok lama: Perlu inspeksi/rework | Tanggal: 2026-12-23`. Latihan: Tulis satu baris ECO untuk perbaikan retak sudut casing hasil uji jatuh.</p>
  <h4>Batas Cakupan</h4><p>Versi ringkas untuk tim rekayasa kecil–menengah.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketertelusuran DVP&amp;R Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan bengkel tetap memegang cetakan gambar lama `Rev A` sementara laboratorium menguji gambar baru `Rev B`.</p>
  </details>
  <details>
  <summary><h3>C. Menguji Solusi Alternatif Minimal Sebelum Mengubah Cetakan Mahal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menguji Solusi Alternatif Minimal Sebelum Mengubah Cetakan Mahal&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membuat modifikasi sementara terarah (patched sample) untuk membuktikan ide perbaikan benar-benar ampuh sebelum memotong baja cetakan.</p>
  <h4>Poin bahasan</h4><p>Contoh: menempel rusuk pengaku tambahan, mengamplas chamfer manual, atau memasang pegas berbeda untuk memverifikasi hipotesis akar masalah secara cepat dan murah [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan hemat biaya: buktikan dulu bahwa perubahan memang menghilangkan akar masalah sebelum mengeluarkan biaya modifikasi perkakas produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji cepat: (1) modifikasi sampel gagal atau sampel identik sesuai ide perubahan; (2) jalankan uji yang sebelumnya gagal; (3) pastikan gejalanya hilang meyakinkan; (4) baru sahkan ECO modifikasi cetakan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebelum mengubah cetakan casing pompa seharga puluhan juta rupiah untuk meredam getaran, tim menempelkan lembaran karet tipis $2\text{ mm}$ di kaki sampel uji; setelah kebisingan turun $3{,}5\text{ dBA}$, barulah dudukan karet permanen dimasukkan ke desain. Latihan: Usulkan uji cepat murah sebelum mempertebal cetakan braket yang melengkung.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan tempel sementara hanya untuk membuktikan hipotesis, bukan untuk menggantikan uji final sampel revisi resmi.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan prinsip prototipe terfokus Buku 66.</p>
  <h4>Kesalahan umum</h4><p>Langsung merevisi cetakan baja mahal tanpa terlebih dahulu menguji apakah perubahan itu benar-benar menyelesaikan masalah.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Kesinambungan Revisi Dokumen Uji dan Manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menjaga Kesinambungan Revisi Dokumen Uji dan Manual&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperbarui dokumen pendukung (DVP&amp;R, buku panduan, label rating, daftar suku cadang) serentak dengan gambar komponen.</p>
  <h4>Poin bahasan</h4><p>Risiko ketidakcocokan antara unit yang telah direvisi dengan panduan servis atau tabel suku cadang lama; daftar periksa dokumen terdampak [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Revisi desain belum dianggap tuntas sebelum seluruh dokumen hilir yang terdampak ikut naik versi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist sinkronisasi: (1) perbarui BOM dan daftar suku cadang; (2) perbarui instruksi perakitan operator; (3) perbarui baris uji ulang DVP&amp;R; (4) pastikan perubahan tercermin di buku panduan pengguna [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika ukuran baut penutup pompa diubah dari M6 menjadi M8 untuk mencegah patah torsi, panduan perawatan dan gambar exploded view langsung ikut diperbarui agar teknisi lapangan membawa kunci yang benar. Latihan: Sebutkan 2 dokumen selain gambar CAD yang harus diperbarui saat ukuran O-ring diubah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem manajemen konten dokumentasi otomatis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keteraturan dokumen Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Hanya memperbarui model CAD sementara instruksi perakitan pabrik masih menulis spesifikasi torsi baut lama.</p>
  </details>
  <details>
  <summary><h3>E. Memverifikasi Keefektifan Perbaikan di Garis Akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Memverifikasi Keefektifan Perbaikan di Garis Akhir&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menutup status kegagalan hanya setelah bukti uji ulang menunjukkan masalah benar-benar hilang pada sampel hasil revisi.</p>
  <h4>Poin bahasan</h4><p>Uji ulang spesifik (regression/re-test); membandingkan angka sebelum vs sesudah revisi; menutup baris CAPA dengan tautan bukti baru [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Status penutupan: baris gagal lama (`T-05`) ditautkan ke baris lulus baru (`T-05-R1`) sebagai pasangan bukti tuntas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) uji sampel revisi baru pada kondisi yang identik atau lebih ketat dari saat gagal; (2) catat kenaikan margin keamanan; (3) ubah status CAPA menjadi `Closed`; (4) arsipkan bukti foto baru [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah chamfer ditambahkan (`Rev B`), uji kebocoran dan pemasangan ulang O-ring dilakukan pada 5 sampel berturut-turut tanpa satu pun O-ring terjepit (`T-05-R1 LULUS`). Latihan: Berapa sampel minimal yang masuk akal untuk memastikan cacat pemasangan acak telah hilang?</p>
  <h4>Batas Cakupan</h4><p>Pemilihan luas cakupan uji ulang untuk produk diubah sebagian dijelaskan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus perbaikan Bab 8 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menutup tiket kegagalan begitu gambar revisi selesai dibuat tanpa menunggu hasil uji ulang fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Rencana Uji untuk Produk yang Diubah Sebagian: Uji Ulang Terbatas berbasis Risiko</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu tim menentukan secara rasional uji mana saja yang wajib diulang (dan mana yang aman tidak diulang) ketika sebuah produk yang sudah teruji hanya mengalami perubahan sebagian [S4][S6].</p>
  <details>
  <summary><h3>A. Prinsip Uji Regresi Berbasis Risiko (Risk-Based Re-Testing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Prinsip Uji Regresi Berbasis Risiko (Risk-Based Re-Testing)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghindari dua ekstrem buruk: mengulang seluruh 100% uji secara boros atau tidak mengulang sama sekali secara sembrono.</p>
  <h4>Poin bahasan</h4><p>Pemetaan zona terdampak langsung (harus diuji ulang), terdampak tidak langsung (evaluasi/uji singkat), dan tidak terdampak (bisa pakai data lama dengan justifikasi) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan uji ulang didasarkan pada interaksi fisik (beban, panas, listrik, getaran, kimia) antara bagian yang berubah dengan bagian lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) gambarkan diagram blok subsistem produk; (2) warnai blok yang mengalami perubahan; (3) telusuri garis antarmuka (listrik, panas, mekanis) ke blok tetangga; (4) jadwalkan uji ulang untuk semua spesifikasi yang menyentuh blok dan garis antarmuka berwarna [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah hanya warna pigmen cat luar gagang alat tidak mengubah kekuatan struktur inti (tidak perlu uji tarik ulang), namun perlu uji ketahanan gosok warna dan uji bau/alergi kulit bila relevan. Latihan: Tentukan uji mana yang terdampak saat tebal pelat tutup atas pompa diubah dari $1{,}0$ ke $1{,}5\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Perubahan pada komponen keselamatan wajib tetap mengikuti ketentuan lembaga sertifikasi (Bab 16E).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kontrol perubahan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan kecil ('cuma ganti merek lem') mustahil menyebabkan kegagalan fungsi besar tanpa uji singkat.</p>
  </details>
  <details>
  <summary><h3>B. Membuat Matriks Dampak Perubahan terhadap Baris DVP&amp;R Lama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Membuat Matriks Dampak Perubahan terhadap Baris DVP&amp;R Lama&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengisi kolom status uji ulang (`Wajib Ulang`, `Inspeksi/Cek Ringkas`, `Sah Pakai Data Lama`) lengkap dengan alasan teknis tertulis.</p>
  <h4>Poin bahasan</h4><p>Format tabel 4 kolom: `ID Uji DVP&R`, `Terkait Perubahan?`, `Putusan`, dan `Justifikasi Teknis Singkat` [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap keputusan `Sah Pakai Data Lama` wajib memiliki satu kalimat alasan fisik yang dapat diaudit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian: (1) buka DVP&amp;R versi sebelumnya; (2) evaluasi satu per satu baris uji terhadap ECO terbaru; (3) beri label tegas; (4) minta persetujuan penanggung jawab mutu [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perubahan diameter poros dari $12$ ke $14\text{ mm}$: `Uji Torsi: Wajib Ulang | Uji Bocor Seal: Wajib Ulang | Uji Kebisingan: Wajib Ulang | Uji Warna Stiker: Sah Pakai Data Lama (tidak bersentuhan)`. Latihan: Isi matriks dampak untuk perubahan jenis sekrup penutup belakang casing.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila perubahan menyentuh sebagian besar arsitektur produk (harus kualifikasi penuh).</p>
  <h4>Keterkaitan</h4><p>Memperkuat akuntabilitas matriks verifikasi Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Menulis alasan malas seperti 'kelihatannya aman saja' pada kolom justifikasi.</p>
  </details>
  <details>
  <summary><h3>C. Kewaspadaan terhadap Perubahan Material 'Setara' dari Pemasok</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kewaspadaan terhadap Perubahan Material 'Setara' dari Pemasok&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali risiko tersembunyi ketika pemasok menawarkan material 'ekivalen' dengan harga lebih murah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat non-utama (ketahanan UV, sifat tahan api, kelenturan suhu dingin, ketahanan korosi/kimia) meski kekuatan tarik tampak sama di lembar data [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip hati-hati: klaim pemasok 'setara' tidak menggantikan uji verifikasi pada lingkungan kerja nyata produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi pemasok baru: (1) bandingkan lembar data teknis (datasheet) secara menyeluruh, bukan satu angka saja; (2) minta sampel uji dari batch produksi pemasok baru; (3) jalankan uji lingkungan/umur kritis secara terbatas [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Plastik ABS pemasok baru memiliki kekuatan tarik sama, namun ketahanan impaknya di suhu dingin $30\%$ lebih rendah sehingga wadah retak saat uji jatuh pengiriman musim dingin. Latihan: Sebutkan 2 uji penting sebelum menyetujui penggantian merek pelumas bantalan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi komponen teknis, bukan audit finansial pemasok.</p>
  <h4>Keterkaitan</h4><p>Mendukung aturan perubahan komponen keselamatan Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui penggantian pemasok material hanya berdasarkan kesamaan harga dan warna sampel.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun Laporan Uji Ulang Terbatas (Delta Test Report)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun Laporan Uji Ulang Terbatas (Delta Test Report)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggabungkan laporan uji penuh lama dengan laporan uji ulang singkat (delta report) tanpa harus mengetik ulang seluruh laporan tebal.</p>
  <h4>Poin bahasan</h4><p>Struktur delta report: ringkasan ECO pemicu, matriks dampak uji, hasil angka uji ulang baru, serta tautan resmi ke laporan dasar versi sebelumnya [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan produk final `Rev B` = `Laporan Dasar Rev A` + `Delta Report Rev B`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan: (1) beri kode versi jelas pada sampul delta report; (2) lampirkan bukti foto dan data mentah baru; (3) perbarui ringkasan status akhir di lembar depan DVP&amp;R; (4) arsipkan bersama di folder revisi baru [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Delta report `PMP-DVP-DELTA-RevB` (4 halaman) hanya memuat data uji ulang kebocoran dan uji pemasangan O-ring baru, sementara merujuk laporan dasar 25 halaman `Rev A` untuk hasil uji lain yang tidak terdampak. Latihan: Sebutkan 1 syarat wajib agar delta report tetap sah saat diaudit.</p>
  <h4>Batas Cakupan</h4><p>Untuk sertifikasi ulang resmi pihak ketiga, ikuti format yang diminta lab eksternal.</p>
  <h4>Keterkaitan</h4><p>Menghemat waktu pelaporan sambil menjaga ketertelusuran Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan delta report tanpa mencantumkan nomor dokumen laporan dasar yang dirujuk.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kapan Perubahan Parsial Berubah Menjadi Uji Ulang Penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kriteria Kapan Perubahan Parsial Berubah Menjadi Uji Ulang Penuh&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengenali batas akumulasi perubahan kecil ('death by a thousand cuts') yang akhirnya menuntut kualifikasi penuh dari nol.</p>
  <h4>Poin bahasan</h4><p>Akumulasi 3–4 revisi parsial berturut-turut; perubahan menyentuh struktur utama/motor/kontrol; ketidakcocokan data lama dengan desain baru yang sudah jauh bergeser [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator batas: bila lebih dari $30\text{–}40\%$ baris uji sudah terdampak atau sudah terjadi beberapa delta report berlapis, lakukan pengujian ulang penuh satu siklus bersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah tinjauan: (1) hitung berapa persen komponen produk yang sudah berubah sejak kualifikasi penuh terakhir; (2) periksa apakah masih ada interaksi tersembunyi antar-revisi; (3) jadwalkan satu putaran uji penuh bersih pada sampel terbaru bila ambang terlewati [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah 4 revisi terpisah (ganti motor, ubah tebal casing, ganti seal, ubah kaki karet), pompa secara efektif sudah menjadi produk baru sehingga wajib menjalani satu kali uji DVP&amp;R penuh bersih. Latihan: Berikan satu contoh perubahan tunggal yang langsung menuntut uji ulang penuh.</p>
  <h4>Batas Cakupan</h4><p>Menutup panduan pengujian ulang berbasis risiko.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan validasi pengguna beta pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Terus menumpuk 10 delta report kecil selama lima tahun tanpa pernah menguji kesatuan produk utuh terbaru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Uji Validasi di Rumah Pengguna Beta dan Pencatatan Cara Pakai Sebenarnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pelaksanaan program uji beta skala terbatas di rumah atau bengkel pengguna nyata guna menangkap perilaku pemakaian aktual yang tidak pernah terduga di laboratorium [S1][S3].</p>
  <details>
  <summary><h3>A. Memilih Peserta Uji Beta yang Mewakili Keragaman Nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Memilih Peserta Uji Beta yang Mewakili Keragaman Nyata&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih peserta uji beta yang mencakup variasi kondisi lingkungan, tingkat keterampilan, dan intensitas pemakaian.</p>
  <h4>Poin bahasan</h4><p>Kombinasi pengguna pemula dan berpengalaman; variasi kondisi listrik/air/suhu/permukaan lantai; jumlah ideal program beta awal (tipikal 5–20 unit) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Keragaman peserta jauh lebih penting daripada jumlah besar peserta yang seluruhnya memiliki kebiasaan identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) tulis profil 3 jenis pengguna utama; (2) alokasikan minimal 2 unit per profil; (3) hindari hanya memilih teman dekat atau penggemar setia yang cenderung sungkan memberi kritik jujur [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji beta pompa air menyertakan 3 rumah dengan air sumur jernih, 2 rumah dengan tegangan listrik sering turun ($195\text{ V}$), dan 2 bengkel kecil yang menyalakan pompa lebih sering sepanjang hari. Latihan: Rancang 3 profil peserta beta untuk sebuah meja kerja lipat portabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kampanye beta pemasaran publik massal.</p>
  <h4>Keterkaitan</h4><p>Memperluas uji lapangan awal Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Memberikan semua 10 unit beta ke karyawan kantor perusahaan sendiri di kota yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Mencatat Cara Pakai Sebenarnya dan Penyalahgunaan Ringan (Misuse)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mencatat Cara Pakai Sebenarnya dan Penyalahgunaan Ringan (Misuse)&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendokumentasikan cara kreatif maupun ceroboh pengguna dalam memperlakukan produk tanpa menghakimi mereka.</p>
  <h4>Poin bahasan</h4><p>Contoh perilaku nyata: mengangkat pompa dengan menarik kabel listrik, memakai gagang obeng sebagai palu, menaruh beban di atas tutup plastik; pembedaan salah pakai umum dari perusakan sengaja [S1][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika beberapa pengguna memakai produk dengan cara 'salah' yang sama, desain perlu dibuat lebih tahan salah pakai atau dilengkapi peringatan/pegangan jelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencatatan: (1) jadwalkan kunjungan singkat atau panggilan video setelah 2 minggu pemakaian; (2) minta pengguna memperagakan cara mereka memindahkan, memakai, dan membersihkan produk; (3) foto tanda aus atau goresan tak biasa pada unit kembali [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kunjungan beta, teramati pengguna mengangkat pompa dari bak air dengan menarik selang keluar karena belum ada pegangan atas yang nyaman; temuan ini memicu penambahan alur pegangan tangan integral. Latihan: Sebutkan 2 penyalahgunaan ringan yang sering dialami sebuah kursi plastik rumah tangga.</p>
  <h4>Batas Cakupan</h4><p>Kerusakan disengaja ekstrem berada di luar ekspektasi desain normal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan poka-yoke Buku 64 dengan validasi lapangan Buku 67.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengirim angket teks tanpa pernah melihat langsung kondisi fisik unit setelah dipakai pengguna.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan Log Harian Singkat atau Pencatat Data Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menggunakan Log Harian Singkat atau Pencatat Data Sederhana&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengumpulkan data durasi dan frekuensi pakai nyata secara mudah tanpa membebani peserta uji beta.</p>
  <h4>Poin bahasan</h4><p>Format kartu log 1 halaman (tanggal, lama pakai kasar, masalah/bunyi aneh); penggunaan penghitung jam kerja sederhana (hour meter) bila memungkinkan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Data pemakaian nyata membantu memvalidasi asumsi jumlah siklus dan durasi pada uji ketahanan laboratorium (Bab 3C &amp; Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) sediakan kartu log terlampir di samping produk atau tautan pesan singkat mingguan; (2) ajukan pertanyaan singkat maksimal 3 butir; (3) tarik kembali seluruh unit beta beserta catatannya di akhir periode uji [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari kartu log 10 rumah beta selama 30 hari, rata-rata pompa menyala $1{,}4$ jam/hari (bukan $4$ jam/hari seperti asumsi awal) namun jumlah start-stop mencapai $28$ kali/hari ($2\times$ lebih tinggi dari asumsi lab). Latihan: Ubah skenario uji ketahanan pompa agar mencerminkan temuan start-stop baru tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan perangkat telemetri IoT mahal untuk produk mekanik sederhana.</p>
  <h4>Keterkaitan</h4><p>Memberi data kalibrasi balik bagi uji dipercepat Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan peserta beta akan rajin menulis catatan teknis panjang setiap hari.</p>
  </details>
  <details>
  <summary><h3>D. Inspeksi Bongkar Akhir (Teardown) pada Unit Kembali Beta</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Inspeksi Bongkar Akhir (Teardown) pada Unit Kembali Beta&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membongkar unit yang kembali dari rumah pengguna beta untuk memeriksa gejala keausan dini sebelum sempat menjadi kegagalan penuh.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan karat tersembunyi, endapan kotoran/kerak, keausan bantalan/seal, kekencangan baut, retak rambut di sudut plastik, serta kondisi kabel listrik [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Satu unit yang tampak 'normal di luar' sering menyimpan gejala awal kegagalan yang jelas terlihat begitu dibongkar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist teardown: (1) foto kondisi luar saat diterima; (2) jalankan uji fungsional ulang dan bandingkan dengan data awal sebelum dikirim; (3) bongkar bertahap sambil memfoto setiap komponen dalam; (4) catat baut mana yang mengendor atau permukaan yang tergesek [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teardown unit beta pompa menunjukkan meski belum bocor, permukaan dudukan baut pelat kaki mulai berkarat tipis karena cipratan air — memicu peningkatan lapisan pelindung sebelum produksi massal. Latihan: Daftar 3 bagian dalam yang wajib difoto saat membongkar kembali bor tangan uji beta.</p>
  <h4>Batas Cakupan</h4><p>Jangan membuang unit beta kotor sebelum foto dan inspeksi teardown tuntas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan validasi pengguna dengan pencegahan kegagalan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melihat unit beta masih menyala saat dikembalikan lalu langsung menganggap tidak ada masalah di bagian dalamnya.</p>
  </details>
  <details>
  <summary><h3>E. Mengubah Temuan Beta Menjadi Pembaruan Akhir Desain &amp; Manual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengubah Temuan Beta Menjadi Pembaruan Akhir Desain &amp; Manual&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menutup program beta dengan satu daftar tindakan ringkas: perbaikan desain wajib, perbaikan manual/label, dan catatan ke generasi berikutnya.</p>
  <h4>Poin bahasan</h4><p>Sintesis laporan akhir beta; memastikan instruksi pemasangan dan pembersihan benar-benar dipahami orang awam; konfirmasi kesiapan peluncuran penuh [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Program beta tuntas saat setiap masalah frekuensi tinggi telah memiliki putusan teknis tertulis (`Perbaiki Desain`, `Perbaiki Manual`, atau `Terima Risiko`).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penutupan: (1) kumpulkan seluruh laporan kunjungan dan foto teardown; (2) kelompokkan berdasarkan keparahan dan frekuensi; (3) selesaikan perbaikan wajib beserta uji ulang terbatas (Bab 18); (4) kirim ringkasan ke rapat rilis akhir Buku 69 [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tiga temuan beta pompa menghasilkan: (1) tambahan alur pegangan di casing, (2) peningkatan ketahanan karat kaki baut, dan (3) gambar ilustrasi priming air lebih jelas di halaman 1 buku panduan. Latihan: Tentukan temuan mana yang cukup diselesaikan lewat revisi buku manual saja.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok validasi lapangan sebelum bab penutup matriks hidup dan batas verifikasi dokumen (Bab 20).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh pembelajaran Bab 7 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji beta hanya sebagai formalitas pemasaran tanpa menyisakan jadwal waktu untuk menindaklanjuti temuannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Kriteria Penghentian Uji, Matriks Hidup, dan Batas Verifikasi Dokumen</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum tiga prinsip kedewasaan pengujian produk: tahu kapan menghentikan uji ketahanan yang sudah menjawab pertanyaan, menjaga satu matriks hidup verifikasi, serta mengakui batas tegas verifikasi dokumen tanpa uji fisik [S4][S5][S6].</p>
  <details>
  <summary><h3>A. Kriteria Penghentian Uji Ketahanan saat Kegagalan Sudah Menjawab Pertanyaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kriteria Penghentian Uji Ketahanan saat Kegagalan Sudah Menjawab Pertanyaan&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghentikan uji ketahanan lebih awal secara rasional ketika mode kegagalan kritis telah terbukti dan melanjutkan uji tidak lagi menambah wawasan.</p>
  <h4>Poin bahasan</h4><p>Menghindari biaya listrik, waktu lab, dan kejenuhan rig yang terbuang; pengamanan bukti fisik sebelum kerusakan total merusak jejak akar masalah [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan berhenti cepat: jika tujuan uji adalah memverifikasi lulus batas minimum $N_{\text{target}}$ dan sampel sudah gagal total jauh di bawah batas ($N \ll N_{\text{target}}$) dengan mode gagal jelas, hentikan uji tersebut dan segera mulai analisis akar masalah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penghentian: (1) periksa apakah pertanyaan pengujian sudah terjawab tegas; (2) amankan sampel rusak untuk inspeksi (jangan dibiarkan hancur tak berbentuk); (3) catat siklus/jam berhenti beserta alasan; (4) gunakan waktu sisa lab untuk menguji desain perbaikan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji ketahanan engsel target $50.000$ siklus, jika 3 sampel berturut-turut patah di sekitar $4.000$ siklus akibat retak sudut tajam, tidak ada gunanya memaksa uji berjalan terus; hentikan segera dan perbaiki fillet sudutnya. Latihan: Sebutkan 1 pengecualian ketika uji tetap boleh diteruskan meski satu sampel gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk uji resmi standar wajib yang mengharuskan seluruh durasi diselesaikan demi sertifikat.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan isi asli tentang penghentian uji ketahanan dengan disiplin akar masalah Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rig uji tetap menggerus komponen patah sepanjang malam hingga sumber awal patahan hancur tak dapat dianalisis.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan Kapan Uji Perlu Dilanjutkan untuk Pemetaan Margin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan Kapan Uji Perlu Dilanjutkan untuk Pemetaan Margin&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan kegagalan dini yang harus dihentikan dari uji sukses yang sengaja diteruskan melampaui target untuk melihat cadangan umur.</p>
  <h4>Poin bahasan</h4><p>Uji melampaui batas (over-test / suspension vs failure); manfaat mengetahui apakah komponen gagal tepat di $101\%$ target atau sanggup mencapai $250\%$ target [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan hasil dibedakan jelas antara `Gagal (Failure)` dan `Dihentikan Tanpa Gagal (Suspended/Right-Censored)` pada jam/siklus tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keputusan: (1) saat target lulus telah tercapai, evaluasi biaya tambahan waktu lab; (2) jika jadwal dan anggaran longgar, teruskan 1 sampel hingga gagal untuk memetakan margin; (3) jika rig sangat antre, hentikan dan catat sebagai `Suspended — LULUS batas target` [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pompa yang lulus target $500$ jam dihentikan pada jam ke-$500$ (`LULUS`) untuk memberi giliran uji produk lain, namun 1 sampel cadangan diteruskan hingga $850$ jam untuk memetakan komponen mana yang paling dulu aus. Latihan: Jelaskan perbedaan status `Gagal di 500 jam` versus `Suspended di 500 jam`.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan statistik right-censored Weibull berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman margin empiris Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan unit yang sengaja dimatikan tanpa rusak pada jam ke-500 seolah-olah rusak di jam ke-500.</p>
  </details>
  <details>
  <summary><h3>C. Menghubungkan Hasil Uji ke Baris Spesifikasi dalam Satu Matriks Hidup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghubungkan Hasil Uji ke Baris Spesifikasi dalam Satu Matriks Hidup&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merawat satu berkas matriks hidup (Single Source of Truth) yang menyatukan spesifikasi, DVP&amp;R, status revisi, dan tautan bukti sejak konsep hingga purna jual.</p>
  <h4>Poin bahasan</h4><p>Mencegah duplikasi file spreadsheet yang saling bertentangan antar-insinyur; penerapan kode warna status otomatis (`LULUS`, `GAGAL`, `UJI ULANG`, `WAIVER`) [S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Satu matriks hidup menggantikan puluhan email terpisah dengan satu tampilan status produk yang selalu mutakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengelolaan: (1) simpan satu file induk di folder proyek bersama (hanya satu editor utama/terkontrol versi); (2) setiap kali uji selesai, perbarui barisnya hari itu juga; (3) kunci versi snapshot PDF pada setiap gerbang tinjauan Buku 69 [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat direktur menanyakan kesiapan rilis pompa, tim membuka satu halaman `Matriks Hidup V&V Rev B` dan dalam 30 detik seluruh angka spesifikasi, uji, foto, dan deviasi langsung terverifikasi. Latihan: Daftar 2 masalah klasik yang muncul bila tim memiliki tiga file Excel DVP&amp;R berbeda versi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan pembelian sistem ALM/PLM mahal untuk tim kecil.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2 dan Bab 6 ke dalam satu sistem kerja harian.</p>
  <h4>Kesalahan umum</h4><p>Menyalin tabel DVP&amp;R ke dalam lima berkas berbeda per teknisi lalu lupa menggabungkannya kembali.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga Kebersihan Data dan Reproducibility dalam Matriks Hidup</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menjaga Kebersihan Data dan Reproducibility dalam Matriks Hidup&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memastikan bahwa setiap angka pada matriks hidup tetap dapat ditelusuri kembali ke data mentah, nomor seri sampel, dan alat ukur bertahun-tahun kemudian.</p>
  <h4>Poin bahasan</h4><p>Tautan relatif ke folder bukti lokal; pencatatan unit ukur, tanggal, dan nama penguji pada tiap perubahan status; cadangan arsip terkunci [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat keutuhan data: tidak boleh ada status `LULUS` tanpa tautan bukti terukur atau referensi dokumen inspeksi yang bisa dibuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit bulanan: (1) klik acak 3 tautan bukti di matriks untuk memastikan file tidak rusak/hilang; (2) periksa baris yang masih berstatus `Berjalan` terlalu lama; (3) lakukan pencadangan folder bukti [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Audit cepat menemukan dua foto bukti masih mengarah ke folder desktop pribadi teknisi; file segera dipindah ke folder server bersama `03_Foto_Bukti` agar tidak hilang. Latihan: Sebutkan 3 metadata paling penting untuk menjaga keabsahan file CSV hasil uji.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketertiban data rekayasa praktis.</p>
  <h4>Keterkaitan</h4><p>Mendukung kepatuhan arsip Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka manual ke matriks tanpa menyimpan file hasil ekspor mentah dari alat ukur.</p>
  </details>
  <details>
  <summary><h3>E. Batas Verifikasi Dokumen tanpa Uji Fisik untuk Klaim Kekuatan Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Batas Verifikasi Dokumen tanpa Uji Fisik untuk Klaim Kekuatan Produk&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menetapkan batas tegas kapan tinjauan dokumen, perhitungan tangan, atau simulasi komputer **tidak boleh** dipakai sendirian untuk mengklaim kekuatan atau keamanan produk.</p>
  <h4>Poin bahasan</h4><p>Perbedaan model ideal di komputer versus benda nyata (cacat pori cor, distorsi las, variasi material, kelonggaran perakitan, kesalahan pakai); risiko klaim kekuatan murni dari kertas [S4][S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip rekayasa bertanggung jawab: simulasi dan perhitungan tangan mengurangi jumlah uji gagal, **bukan** meniadakan uji fisik untuk klaim kekuatan kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pengecualian: (1) untuk struktur non-kritis berfaktor keamanan sangat besar ($\ge 5$) dengan rekam jejak sama, analisis mungkin cukup; (2) untuk komponen baru, beban dinamis/lelah, proses cor/cetak 3D, atau risiko cedera manusia, uji fisik **wajib** dilakukan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah braket hasil las yang terlihat 'aman' di simulasi FEA statik (faktor keamanan $2{,}0$) tetap wajib diuji beban fisik karena simulasi mengasumsikan las sempurna tanpa retak mikro atau kurang penetrasi. Latihan: Berikan 1 contoh komponen lain yang tidak sah diklaim kuat hanya lewat perhitungan kertas.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas verifikasi dokumen terhadap kekuatan fisik produk.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman empat metode verifikasi Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Mengesahkan klaim 'tahan beban $200\text{ kg}$' di kotak produk hanya berdasarkan gambar simulasi warna hijau tanpa pernah meletakkan beban $200\text{ kg}$ di unit nyata.</p>
  </details>
  <details>
  <summary><h3>F. Penutup Buku 67: Checklist Kesiapan V&amp;V Sebelum Rilis Produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penutup Buku 67: Checklist Kesiapan V&amp;V Sebelum Rilis Produk&rdquo; dalam kerangka verifikasi, validasi, dan pengujian produk mekanikal (V&amp;V) sebelum rilis produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memakai checklist akhir 6 butir untuk memastikan kesiapan pembuktian produk sebelum diserahkan ke gerbang akhir Buku 69.</p>
  <h4>Poin bahasan</h4><p>Enam pilar V&amp;V: kejelasan verifikasi vs validasi, kelengkapan DVP&amp;R terkunci, integritas kriteria awal, pengujian sampel produksi awal, penyelesaian uji keselamatan wajib, serta keterbukaan sisa risiko [S1][S4][S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Produk dinyatakan siap melangkah ke keputusan rilis penuh apabila keenam pilar terpenuhi dan terdokumentasi di matriks hidup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tutup buku: (1) periksa seluruh 6 pilar secara jujur bersama tim desain, lab, dan mutu; (2) pastikan semua temuan kritis tertutup bukti uji ulang; (3) serahkan paket ringkasan V&amp;V ke tinjauan desain Buku 69 [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada studi pompa air (Bab 11), seluruh 6 pilar terpenuhi setelah pembaruan proses bilas seal, lulus uji pilot run, dan pernyataan sisa risiko suhu air $40^\circ\text{C}$ tercantum di buku panduan. Latihan: Gunakan 6 pilar ini untuk menilai kesiapan satu produk mekanik sederhana yang sedang Anda kerjakan.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh alur pembelajaran Buku 67 secara utuh dan terukur.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang serah terima resmi menuju Gerbang Tinjauan Buku 69.</p>
  <h4>Kesalahan umum</h4><p>Melakukan rilis produk berdasarkan semangat optimisme tim tanpa checklist bukti pengujian yang jujur.</p>
  </details>
</details>
